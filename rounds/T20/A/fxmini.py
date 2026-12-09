"""MIHA, T20, table A : interprète partiel de Power Fx (syntaxe en-US), pour simuler et dessiner les écrans générés.

Pourquoi : l'essai et les maquettes lisent les formules telles qu'elles sont dans le YAML et dans App.Formulas (UDF ParamErreur,
ParamSto, LargeurTexte, Ico2C, BasculeSvg…), au lieu de réécrire leur logique en Python. Un écart entre la maquette et le code
est donc un écart du code.
Limites (assumées) : sous-ensemble des fonctions (celles des écrans T20, de l'en-tête et du rail) ; le vide est None ; « = » sur
du texte est sensible à la casse ; pas de délégation ni de types stricts ; EncodeUrl rend le texte tel quel (dessin).
"""
import copy
import math
import re
import urllib.parse
from datetime import datetime


class FxErreur(Exception):
    """Erreur Power Fx (rattrapée par IfError, message dans FirstError.Message)."""


class Inconnu(Exception):
    """Nom ou fonction hors du sous-ensemble : l'essai le signale."""


# ====================================================================== lexique
OPS = ['&&', '||', '<>', '<=', '>=', '=', '<', '>', '&', '!', '+', '-', '*', '/', '(', ')', '{', '}', '[', ']', ',', ';', ':', '.']


def lexemes(src):
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c.isspace():
            i += 1
            continue
        if src.startswith('//', i):
            j = src.find('\n', i)
            i = n if j < 0 else j
            continue
        if c == '"':
            j, buf = i + 1, []
            while True:
                if j >= n:
                    raise SyntaxError('chaîne non fermée')
                if src[j] == '"':
                    if j + 1 < n and src[j + 1] == '"':
                        buf.append('"')
                        j += 2
                        continue
                    break
                buf.append(src[j])
                j += 1
            out.append(('str', ''.join(buf)))
            i = j + 1
            continue
        if c == "'":
            j, buf = i + 1, []
            while True:
                if src[j] == "'":
                    if j + 1 < n and src[j + 1] == "'":
                        buf.append("'")
                        j += 2
                        continue
                    break
                buf.append(src[j])
                j += 1
            out.append(('id', ''.join(buf)))
            i = j + 1
            continue
        if c.isdigit() or (c == '.' and i + 1 < n and src[i + 1].isdigit() and (not out or out[-1][0] == 'op' and out[-1][1] != ')')):
            m = re.match(r'\d*\.?\d+(?:[eE][-+]?\d+)?', src[i:])
            out.append(('num', float(m.group(0))))
            i += len(m.group(0))
            continue
        if c.isalpha() or c == '_':
            j = i
            while j < n and (src[j].isalnum() or src[j] == '_'):
                j += 1
            out.append(('id', src[i:j]))
            i = j
            continue
        for op in OPS:
            if src.startswith(op, i):
                out.append(('op', op))
                i += len(op)
                break
        else:
            raise SyntaxError(f'caractère inattendu {c!r} à {i}')
    out.append(('fin', None))
    return out


# ====================================================================== syntaxe (précédence de Power Fx)
BIN = {'||': 1, 'Or': 1, '&&': 2, 'And': 2, '=': 3, '<>': 3, '<': 3, '>': 3, '<=': 3, '>=': 3, 'in': 3, 'exactin': 3,
       '&': 4, '+': 5, '-': 5, '*': 6, '/': 6}


class Analyse:
    def __init__(self, src):
        self.t = lexemes(src)
        self.i = 0

    def vu(self, k=0):
        return self.t[self.i + k]

    def prend(self, typ=None, val=None):
        tok = self.t[self.i]
        if (typ and tok[0] != typ) or (val is not None and tok[1] != val):
            raise SyntaxError(f'attendu {val or typ}, trouvé {tok}')
        self.i += 1
        return tok

    def est(self, val):
        return self.t[self.i][0] in ('op', 'id') and self.t[self.i][1] == val

    def chaine(self):
        es = [self.expr()]
        while self.est(';'):
            self.prend()
            if self.vu()[0] == 'fin' or self.est(')'):
                break
            es.append(self.expr())
        return es[0] if len(es) == 1 else ('seq', es)

    def expr(self, prec=0):
        g = self.unaire()
        while True:
            tok = self.vu()
            op = tok[1] if tok[0] in ('op', 'id') else None
            if op not in BIN or BIN[op] <= prec:
                return g
            self.prend()
            d = self.expr(BIN[op])
            g = ('bin', op, g, d)

    def unaire(self):
        if self.est('!') or self.est('Not') and not (self.vu(1) == ('op', '(')):
            self.prend()
            return ('non', self.unaire())
        if self.est('-'):
            self.prend()
            return ('neg', self.unaire())
        return self.postfixe(self.primaire())

    def postfixe(self, e):
        while self.est('.'):
            self.prend()
            e = ('point', e, self.prend('id')[1])
        return e

    def primaire(self):
        tok = self.prend()
        if tok[0] == 'num':
            return ('val', tok[1])
        if tok[0] == 'str':
            return ('val', tok[1])
        if tok == ('op', '('):
            e = self.chaine()
            self.prend('op', ')')
            return e
        if tok == ('op', '{'):
            champs = []
            while not self.est('}'):
                k = self.prend('id')[1]
                self.prend('op', ':')
                champs.append((k, self.expr()))
                if self.est(','):
                    self.prend()
            self.prend('op', '}')
            return ('rec', champs)
        if tok == ('op', '['):
            elems = []
            while not self.est(']'):
                elems.append(self.expr())
                if self.est(','):
                    self.prend()
            self.prend('op', ']')
            return ('tab1', elems)
        if tok[0] == 'id':
            if tok[1] in ('true', 'false'):
                return ('val', tok[1] == 'true')
            if self.est('('):
                self.prend()
                args = []
                while not self.est(')'):
                    a = self.chaine()
                    if self.est('As'):
                        self.prend()
                        a = ('as', a, self.prend('id')[1])
                    args.append(a)
                    if self.est(','):
                        self.prend()
                self.prend('op', ')')
                return ('appel', tok[1], args)
            return ('nom', tok[1])
        raise SyntaxError(f'inattendu {tok}')


CACHE = {}


def analyse(src):
    if src not in CACHE:
        a = Analyse(src)
        e = a.chaine()
        if a.vu()[0] != 'fin':
            raise SyntaxError(f'reste : {a.t[a.i:a.i + 5]}')
        CACHE[src] = e
    return CACHE[src]


# ====================================================================== valeurs
def vide(v):
    return v is None or v == ''


def texte(v):
    if v is None:
        return ''
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, float):
        if v == int(v) and abs(v) < 1e15:
            return str(int(v))
        return repr(round(v, 10)).rstrip('0').rstrip('.')
    if isinstance(v, datetime):
        return v.strftime('%d/%m/%Y %H:%M')
    return str(v)


def nombre(v):
    if v is None or v == '':
        return 0.0
    if isinstance(v, bool):
        return 1.0 if v else 0.0
    if isinstance(v, (int, float)):
        return float(v)
    raise FxErreur(f'nombre attendu : {v!r}')


def vrai(v):
    return bool(v) if v is not None else False


def egal(a, b):
    if vide(a) and vide(b):
        return True
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return abs(a - b) < 1e-12
    return a == b


def format_nombre(x, fmt):
    m = re.fullmatch(r'([#0, ]*0|#)(?:\.(0*)(#*))?', fmt)
    if not m:
        raise Inconnu(f'format {fmt}')
    mini, extra = len(m.group(2) or ''), len(m.group(3) or '')
    s = f'{round(x + 0.0, mini + extra):.{mini + extra}f}'
    if extra:
        entier, dec = s.split('.')
        dec = dec[:mini] + dec[mini:].rstrip('0')
        s = entier + '.' + dec          # comme Power Apps : « 40. » si aucune décimale ne reste (voir Nb dans miha.py)
    if m.group(2) is None and m.group(3) is None:
        s = str(int(round(x)))
    return s


def format_date(d, fmt):
    out, i = [], 0
    vu_h = False
    while i < len(fmt):
        for tok in ('yyyy', 'dd', 'hh', 'mm', 'ss'):
            if fmt.startswith(tok, i):
                if tok == 'yyyy':
                    out.append(f'{d.year:04d}')
                elif tok == 'dd':
                    out.append(f'{d.day:02d}')
                elif tok == 'hh':
                    out.append(f'{d.hour:02d}')
                    vu_h = True
                elif tok == 'mm':
                    out.append(f'{d.minute:02d}' if vu_h else f'{d.month:02d}')
                else:
                    out.append(f'{d.second:02d}')
                i += len(tok)
                break
        else:
            out.append(fmt[i])
            i += 1
    return ''.join(out)


# ====================================================================== environnement
ENUMS = {
    'FontWeight': {k: k for k in ('Semibold', 'Normal', 'Bold', 'Lighter')}, 'Align': {k: k for k in ('Left', 'Center', 'Right', 'Justify')},
    'VerticalAlign': {k: k for k in ('Top', 'Middle', 'Bottom')}, 'TextRole': {k: k for k in ('Default', 'Heading1', 'Heading2', 'Heading3', 'Heading4')},
    'DisplayMode': {k: k for k in ('Edit', 'View', 'Disabled')}, 'ScreenTransition': {k: k for k in ('None', 'Fade', 'Cover')},
    'Live': {k: k for k in ('Off', 'Polite', 'Assertive')}, 'ImagePosition': {k: k for k in ('Fit', 'Fill', 'Stretch', 'Tile', 'Center')},
    'BorderStyle': {k: k for k in ('Solid', 'Dashed', 'Dotted', 'None')}, 'SortOrder': {k: k for k in ('Ascending', 'Descending')},
    'DataSourceInfo': {'EditPermission': 'EditPermission', 'CreatePermission': 'CreatePermission'},
    'MatchOptions': {k: k for k in ('Complete', 'Contains', 'IgnoreCase', 'BeginsWith')}, 'Font': {'Segoe UI': 'Segoe UI'},
    'TimeUnit': {k: k for k in ('Milliseconds', 'Seconds', 'Minutes', 'Hours', 'Days')},
}


class Env:
    def __init__(self, formules=None, ecrans=(), maintenant=None, utilisateur='Anand Reckem'):
        self.nommees, self.udf = {}, {}
        self.cache_nom = {}
        self.glob, self.ctx, self.portees = {}, {}, []
        self.sources = {}
        self.ecrans = set(ecrans)
        self.this_item, self.self_, self.parent = None, None, None
        self.controles = None                     # fonction nom -> objet avec .prop(nom)
        self.maintenant = maintenant or datetime(2026, 12, 9, 21, 30)
        self.utilisateur = utilisateur
        self.premiere_erreur = None
        self.journal = []                         # effets : ('Navigate', écran), ('Launch', url), ('Reset', ctl), ('Patch', liste, champs)
        self.droit_edition = True
        self.echec_ecriture = None                # message d'erreur simulé pour Patch sur une source
        self.non_evalue = set()
        if formules:
            self.charge_formules(formules)

    # -------------------------------------------------------------- App.Formulas
    def charge_formules(self, en):
        for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', '\n' + en):
            b = b.strip()
            if not b or b.startswith('//'):
                continue
            b = b.split('\n//')[0].strip()
            m = re.match(r'([A-Za-z][A-Za-z0-9_]*)\(([^)]*)\)\s*:\s*[A-Za-z]+\s*=\s*(.*);\s*$', b, re.S)
            if m:
                params = [p.split(':')[0].strip() for p in m.group(2).split(',') if p.strip()]
                self.udf[m.group(1)] = (params, m.group(3))
                continue
            m = re.match(r'([A-Za-z][A-Za-z0-9_]*)\s*=\s*(.*);\s*$', b, re.S)
            if m:
                self.nommees[m.group(1)] = m.group(2)

    # -------------------------------------------------------------- noms
    def nom(self, n):
        for p in reversed(self.portees):
            if n in p:
                return p[n]
        if n == 'ThisItem':
            return self.this_item
        if n == 'ThisRecord':
            for p in reversed(self.portees):
                if '__rec__' in p:
                    return p['__rec__']
            raise Inconnu('ThisRecord')
        if n == 'Self':
            return self.self_
        if n == 'Parent':
            return self.parent
        if n in self.ctx:
            return self.ctx[n]
        if n in self.glob:
            return self.glob[n]
        if n in self.nommees:
            if n not in self.cache_nom:
                sauve, self.portees = self.portees, []
                try:
                    self.cache_nom[n] = self.eval(self.nommees[n])
                finally:
                    self.portees = sauve
            return self.cache_nom[n]
        if n in ENUMS:
            return ENUMS[n]
        if n in self.sources:
            return self.sources[n]
        if n in self.ecrans:
            return ('ecran', n)
        if n == 'FirstError':
            return {'Message': self.premiere_erreur}
        if self.controles:
            c = self.controles(n)
            if c is not None:
                return c
        if re.match(r'^(g|loc|col)[A-Z]', n):
            return None                            # variable jamais posée : vide, comme Power Apps
        raise Inconnu(f'nom inconnu : {n}')

    # -------------------------------------------------------------- évaluation
    def eval(self, src_ou_arbre, **portee):
        arbre = analyse(src_ou_arbre) if isinstance(src_ou_arbre, str) else src_ou_arbre
        if portee:
            self.portees.append(portee)
            try:
                return self.ev(arbre)
            finally:
                self.portees.pop()
        return self.ev(arbre)

    def ev(self, a):
        k = a[0]
        if k == 'val':
            return a[1]
        if k == 'nom':
            return self.nom(a[1])
        if k == 'seq':
            v = None
            for e in a[1]:
                v = self.ev(e)
            return v
        if k == 'rec':
            return {c: self.ev(e) for c, e in a[1]}
        if k == 'tab1':
            return [{'Value': self.ev(e)} for e in a[1]]
        if k == 'point':
            base = self.ev(a[1])
            if base is None:
                return None
            if isinstance(base, dict):
                return base.get(a[2])
            if hasattr(base, 'prop'):
                return base.prop(a[2])
            raise Inconnu(f'.{a[2]} sur {type(base).__name__}')
        if k == 'non':
            return not vrai(self.ev(a[1]))
        if k == 'neg':
            return -nombre(self.ev(a[1]))
        if k == 'bin':
            return self.binaire(a[1], a[2], a[3])
        if k == 'appel':
            return self.appel(a[1], a[2])
        if k == 'as':
            return self.ev(a[1])
        raise Inconnu(k)

    def binaire(self, op, g, d):
        if op in ('&&', 'And'):
            return vrai(self.ev(g)) and vrai(self.ev(d))
        if op in ('||', 'Or'):
            return vrai(self.ev(g)) or vrai(self.ev(d))
        x, y = self.ev(g), self.ev(d)
        if op == '&':
            return texte(x) + texte(y)
        if op == '=':
            return egal(x, y)
        if op == '<>':
            return not egal(x, y)
        if op in ('in', 'exactin'):
            if isinstance(y, list):
                return any(egal(x, next(iter(r.values()))) if op == 'exactin' else texte(x).lower() == texte(next(iter(r.values()))).lower() for r in y)
            return texte(x) in texte(y) if op == 'exactin' else texte(x).lower() in texte(y).lower()
        if op in ('<', '>', '<=', '>='):
            if isinstance(x, datetime) or isinstance(y, datetime):
                a, b = x, y
            else:
                a, b = nombre(x), nombre(y)
            return {'<': a < b, '>': a > b, '<=': a <= b, '>=': a >= b}[op]
        a, b = nombre(x), nombre(y)
        if op == '+':
            return a + b
        if op == '-':
            return a - b
        if op == '*':
            return a * b
        if op == '/':
            if b == 0:
                raise FxErreur('division par zéro')
            return a / b
        raise Inconnu(op)

    # -------------------------------------------------------------- tables
    def table(self, a):
        """Argument de table, éventuellement « X As nom » : (lignes, nom ou None)."""
        v = self.ev(a[1] if a[0] == 'as' else a)
        return (v if v is not None else []), (a[2] if a[0] == 'as' else None)

    def par_ligne(self, lignes, alias, expr):
        out = []
        for r in lignes:
            p = {alias: r} if alias else dict(r if isinstance(r, dict) else {'Value': r}, __rec__=r)
            self.portees.append(p)
            try:
                out.append((r, self.ev(expr)))
            finally:
                self.portees.pop()
        return out

    # -------------------------------------------------------------- fonctions
    def appel(self, f, args):
        ev = self.ev
        if f in self.udf:                          # portée lexicale : le corps ne voit que ses paramètres
            params, corps = self.udf[f]
            vals = {p: ev(x) for p, x in zip(params, args)}
            sauve, self.portees = self.portees, [vals]
            try:
                return self.eval(corps)
            finally:
                self.portees = sauve
        if f == 'If':
            i = 0
            while i + 1 < len(args):
                if vrai(ev(args[i])):
                    return ev(args[i + 1])
                i += 2
            return ev(args[i]) if i < len(args) else None
        if f == 'Switch':
            x = ev(args[0])
            i = 1
            while i + 1 < len(args):
                if egal(x, ev(args[i])):
                    return ev(args[i + 1])
                i += 2
            return ev(args[i]) if i < len(args) else None
        if f == 'IfError':
            prof = len(self.portees)
            try:
                return ev(args[0])
            except FxErreur as e:
                assert len(self.portees) == prof
                self.premiere_erreur = str(e)
                if len(args) < 2:
                    return None
                self.portees.append({'FirstError': {'Message': str(e)}})   # FirstError propre à ce IfError (pas écrasé par
                try:                                                     # un IfError imbriqué, dans une UDF par exemple)
                    return ev(args[1])
                finally:
                    self.portees.pop()
        if f == 'With':
            rec = ev(args[0])
            self.portees.append(dict(rec))
            try:
                return ev(args[1])
            finally:
                self.portees.pop()
        if f in ('Max', 'Min', 'Sum'):
            premier = self.table(args[0])
            if not (len(args) == 2 and isinstance(premier[0], list)):
                return self.simple(f, [premier[0]] + [ev(a) for a in args[1:]])
        if f in ('ForAll', 'Filter', 'LookUp', 'CountIf', 'Sort', 'Distinct', 'Concat', 'Sum', 'Max', 'Min'):
            lignes, alias = premier if f in ('Max', 'Min', 'Sum') else self.table(args[0])
            if f == 'ForAll':
                res = [v for _, v in self.par_ligne(lignes, alias, args[1])]
                return [x if isinstance(x, dict) else {'Value': x} for x in res]
            if f == 'Filter':
                garde = lignes
                for cond in args[1:]:
                    garde = [r for r, v in self.par_ligne(garde, alias, cond) if vrai(v)]
                return garde
            if f == 'LookUp':
                for r, v in self.par_ligne(lignes, alias, args[1]):
                    if vrai(v):
                        if len(args) > 2:
                            return self.par_ligne([r], alias, args[2])[0][1]
                        return r
                return None
            if f == 'CountIf':
                return float(sum(1 for _, v in self.par_ligne(lignes, alias, args[1]) if vrai(v)))
            if f == 'Sort':
                cles = self.par_ligne(lignes, alias, args[1])
                desc = len(args) > 2 and ev(args[2]) == 'Descending'
                return [r for r, _ in sorted(cles, key=lambda t: (t[1] is None, t[1] if not isinstance(t[1], str) else t[1].lower()), reverse=desc)]
            if f == 'Distinct':
                vus = []
                for _, v in self.par_ligne(lignes, alias, args[1]):
                    if not any(egal(v, w) for w in vus):
                        vus.append(v)
                return [{'Value': v} for v in vus]
            if f == 'Concat':
                sep = texte(ev(args[2])) if len(args) > 2 else ''
                return sep.join(texte(v) for _, v in self.par_ligne(lignes, alias, args[1]))
            vals = [nombre(v) for _, v in self.par_ligne(lignes, alias, args[1]) if v is not None]
            if f == 'Sum':
                return float(sum(vals))
            return (max if f == 'Max' else min)(vals) if vals else None
        if f == 'UpdateIf':
            lignes = ev(args[0])
            for r in lignes:
                p = dict(r, __rec__=r)
                self.portees.append(p)
                try:
                    ok = vrai(ev(args[1]))
                    if ok:
                        ch = ev(args[2])
                finally:
                    self.portees.pop()
                if ok:
                    r.update(ch)
            return lignes
        if f == 'And':
            return all(vrai(ev(x)) for x in args)
        if f == 'Or':
            return any(vrai(ev(x)) for x in args)
        if f in ('Set', 'ClearCollect', 'Collect', 'Clear'):
            assert args[0][0] == 'nom', f
            n = args[0][1]
            if f == 'Set':
                self.glob[n] = ev(args[1])
                return True
            if f == 'Clear':
                self.glob[n] = []
                return []
            val = ev(args[1])
            rows = copy.deepcopy(val if isinstance(val, list) else [val])
            self.glob[n] = rows if f == 'ClearCollect' else (self.glob.get(n) or []) + rows
            return self.glob[n]
        if f == 'UpdateContext':
            self.ctx.update(ev(args[0]))
            return True
        x = [ev(a) for a in args]
        return self.simple(f, x)

    def simple(self, f, x):
        if f == 'IsBlank':
            return vide(x[0])
        if f == 'IsEmpty':
            return not x[0]
        if f == 'Coalesce':
            return next((v for v in x if not vide(v)), None)
        if f == 'Blank':
            return None
        if f == 'Not':
            return not vrai(x[0])
        if f == 'CountRows':
            return float(len(x[0] or []))
        if f == 'First':
            return (x[0] or [None])[0]
        if f == 'Last':
            return (x[0] or [None])[-1]
        if f == 'Index':
            return x[0][int(nombre(x[1])) - 1]
        if f == 'Table':
            return [dict(r) for r in x]
        if f == 'Sequence':
            return [{'Value': float(i + 1)} for i in range(int(nombre(x[0])))]
        if f == 'Split':
            t, s = texte(x[0]), texte(x[1])
            return [{'Value': c} for c in (list(t) if s == '' else t.split(s))]
        if f == 'Len':
            return float(len(texte(x[0])))
        if f == 'Trim':
            return ' '.join(texte(x[0]).split(' ')).strip() if x[0] is not None else ''
        if f == 'Substitute':
            return texte(x[0]).replace(texte(x[1]), texte(x[2]))
        if f in ('Lower', 'Upper'):
            return texte(x[0]).lower() if f == 'Lower' else texte(x[0]).upper()
        if f == 'Left':
            return texte(x[0])[:int(nombre(x[1]))]
        if f == 'Right':
            n = int(nombre(x[1]))
            return texte(x[0])[-n:] if n else ''
        if f == 'Mid':
            s, d = texte(x[0]), int(nombre(x[1])) - 1
            return s[d:] if len(x) < 3 else s[d:d + int(nombre(x[2]))]
        if f == 'Find':
            p = texte(x[1]).find(texte(x[0]))
            return None if p < 0 else float(p + 1)
        if f == 'StartsWith':
            return texte(x[0]).lower().startswith(texte(x[1]).lower())
        if f == 'EndsWith':
            return texte(x[0]).lower().endswith(texte(x[1]).lower())
        if f == 'Char':
            return chr(int(nombre(x[0])))
        if f == 'EncodeUrl':
            return texte(x[0])
        if f == 'Value':
            if vide(x[0]):
                return None
            s = texte(x[0]).strip()
            if not re.fullmatch(r'[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?', s):
                raise FxErreur(f"La valeur « {s} » n'est pas un nombre")
            return float(s)
        if f == 'Text':
            v = x[0]
            if len(x) == 1:
                return texte(v)
            if v is None:
                return ''
            if isinstance(v, datetime):
                return format_date(v, texte(x[1]))
            return format_nombre(nombre(v), texte(x[1]))
        if f == 'IsMatch':
            opt = x[2] if len(x) > 2 else 'Complete'
            fl = re.I if 'IgnoreCase' in texte(opt) else 0
            return bool((re.search if 'Contains' in texte(opt) else re.fullmatch)(texte(x[1]), texte(x[0]), fl))
        if f in ('Round', 'RoundUp', 'RoundDown'):
            v, n = nombre(x[0]), int(nombre(x[1]))
            m = 10 ** n
            if f == 'Round':
                return math.floor(v * m + 0.5) / m if v >= 0 else -math.floor(-v * m + 0.5) / m
            return (math.ceil if f == 'RoundUp' else math.floor)(v * m - (1e-9 if f == 'RoundUp' else -1e-9)) / m
        if f == 'Abs':
            return abs(nombre(x[0]))
        if f == 'Mod':
            return nombre(x[0]) % nombre(x[1])
        if f in ('Max', 'Min', 'Sum'):
            vals = [nombre(v) for v in x if v is not None]
            return float(sum(vals)) if f == 'Sum' else ((max if f == 'Max' else min)(vals) if vals else None)
        if f == 'Now':
            return self.maintenant
        if f == 'ColorValue':
            return texte(x[0])
        if f == 'RGBA':
            return f'rgba({int(nombre(x[0]))},{int(nombre(x[1]))},{int(nombre(x[2]))},{nombre(x[3])})'
        if f == 'DataSourceInfo':
            return self.droit_edition
        if f == 'Patch':
            return self.patch(*x)
        if f == 'Navigate':
            assert isinstance(x[0], tuple) and x[0][0] == 'ecran', f'Navigate vers {x[0]!r}'
            self.journal.append(('Navigate', x[0][1]))
            return True
        if f in ('Reset', 'SetFocus'):
            self.journal.append((f, getattr(x[0], 'nom', x[0])))
            if hasattr(x[0], 'reset'):
                x[0].reset()
            return True
        if f == 'Launch':
            self.journal.append(('Launch', texte(x[0])))
            return True
        if f == 'Select':
            self.journal.append(('Select', getattr(x[0], 'nom', x[0])))
            if hasattr(x[0], 'selectionne'):
                x[0].selectionne()
            return True
        if f == 'User':
            return {'FullName': self.utilisateur}
        raise Inconnu(f'fonction inconnue : {f}')

    def patch(self, source, base, changes=None):
        if changes is None:                       # Patch(enregistrement, changements) : fusion, sans écriture
            return dict(source or {}, **base)
        nom_src = next((k for k, v in self.sources.items() if v is source), None)
        if nom_src:
            self.journal.append(('Patch', nom_src, dict(changes)))
            if self.echec_ecriture:
                raise FxErreur(self.echec_ecriture)
            cible = next(r for r in source if r['ID'] == base['ID'])
            cible.update(changes)
            cible['Modifié'] = self.maintenant
            cible['Modifié par'] = {'DisplayName': self.utilisateur}
            return copy.deepcopy(cible)
        base.update(changes)
        return base


def data_uri_svg(v):
    """Texte SVG d'une image « data:image/svg+xml;utf8,… » (encodée ou non)."""
    if not isinstance(v, str) or not v.startswith('data:image/svg+xml'):
        return None
    s = v.split(',', 1)[1]
    return urllib.parse.unquote(s) if '%3C' in s[:20] or '%3c' in s[:20] else s
