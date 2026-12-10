"""MIHA, T20, table B : mini-interpréteur Power Fx (sous-ensemble en-US) pour exécuter les formules générées.

Sert à l'essai (simulation : lecture de « MIHA - Paramètres », saisie, enregistrement, erreurs) et aux maquettes (rendu du YAML
réel). Il lit App.Formulas (formules nommées et fonctions) et le YAML d'un écran, et évalue les propriétés à la demande.
Strict par construction : un nom inconnu, une fonction non prise en charge ou un champ absent lèvent une erreur (pas de valeur
supposée). Sémantique reprise de Power Fx pour ce qui sert ici : vide (None) et "" pour IsBlank et Coalesce, & qui convertit,
comparaisons de texte sensibles à la casse, StartsWith insensible, Trim qui réduit les espaces, Round à l'arrondi commercial.
Limites connues : pas de délégation, pas de types stricts, pas de minuteur ; les écarts éventuels avec Power Apps sont ceux d'un
modèle, pas d'une exécution réelle (voir PROPOSITION.md)."""
import copy
import math
import re
import urllib.parse
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP, ROUND_DOWN, ROUND_UP

import yaml


class Err(Exception):
    """Erreur Power Fx (capturée par IfError)."""


class Col(str):
    """Couleur (texte CSS)."""


class Enum(str):
    pass


class Ecran(str):
    pass


ENUMS = {'Align', 'VerticalAlign', 'FontWeight', 'DisplayMode', 'ScreenTransition', 'ImagePosition', 'TextRole', 'Live', 'SortOrder',
         'BorderStyle', 'TimeUnit', 'MatchOptions', 'Font', 'TextFormat', 'Transition', 'Overflow', 'TextMode'}

# ====================================================================== lecture
TOK = re.compile(r"""\s+|//[^\n]*|(?P<str>"(?:[^"]|"")*")|(?P<qid>'(?:[^']|'')*')|(?P<num>\d+\.\d+|\d+|\.\d+)|"""
                 r"""(?P<id>[A-Za-z_À-ɏ][A-Za-z0-9_À-ɏ]*)|(?P<op><>|<=|>=|&&|\|\||[=<>&+\-*/!.,;:(){}\[\]%])""")


def jetons(src):
    out, i = [], 0
    while i < len(src):
        m = TOK.match(src, i)
        if not m:
            raise SyntaxError(f'caractère inattendu {src[i:i + 20]!r}')
        i = m.end()
        k = m.lastgroup
        if not k:
            continue
        v = m.group(k)
        if k == 'str':
            out.append(('str', v[1:-1].replace('""', '"')))
        elif k == 'qid':
            out.append(('id', v[1:-1].replace("''", "'")))
        elif k == 'num':
            out.append(('num', float(v)))
        else:
            out.append((k, v))
    out.append(('fin', None))
    return out


class Lecteur:
    def __init__(s, src):
        s.t, s.i = jetons(src), 0

    def vu(s, k=None, v=None):
        t = s.t[s.i]
        return (k is None or t[0] == k) and (v is None or t[1] == v)

    def pris(s, k=None, v=None):
        if s.vu(k, v):
            s.i += 1
            return True
        return False

    def doit(s, k, v=None):
        if not s.vu(k, v):
            raise SyntaxError(f'attendu {v or k}, lu {s.t[s.i]}')
        s.i += 1
        return s.t[s.i - 1][1]

    def tout(s):
        n = s.chaine()
        if not s.vu('fin'):
            raise SyntaxError(f'reste {s.t[s.i:s.i + 5]}')
        return n

    def chaine(s):
        l = [s.ou()]
        while s.pris('op', ';'):
            if s.vu('op', ')') or s.vu('fin') or s.vu('op', ','):
                break
            l.append(s.ou())
        return l[0] if len(l) == 1 else ('chain', l)

    def ou(s):
        n = s.et()
        while s.vu('op', '||') or s.vu('id', 'Or'):
            s.i += 1
            n = ('or', n, s.et())
        return n

    def et(s):
        n = s.cmp()
        while s.vu('op', '&&') or s.vu('id', 'And'):
            s.i += 1
            n = ('and', n, s.cmp())
        return n

    def cmp(s):
        n = s.cat()
        while True:
            t = s.t[s.i]
            if t[0] == 'op' and t[1] in ('=', '<>', '<', '>', '<=', '>='):
                s.i += 1
                n = ('bin', t[1], n, s.cat())
            elif t[0] == 'id' and t[1] in ('in', 'exactin'):
                s.i += 1
                n = ('bin', t[1], n, s.cat())
            else:
                return n

    def cat(s):
        n = s.add()
        while s.pris('op', '&'):
            n = ('bin', '&', n, s.add())
        return n

    def add(s):
        n = s.mul()
        while s.vu('op', '+') or s.vu('op', '-'):
            op = s.t[s.i][1]
            s.i += 1
            n = ('bin', op, n, s.mul())
        return n

    def mul(s):
        n = s.un()
        while s.vu('op', '*') or s.vu('op', '/'):
            op = s.t[s.i][1]
            s.i += 1
            n = ('bin', op, n, s.un())
        return n

    def un(s):
        if s.pris('op', '!') or s.pris('id', 'Not'):
            return ('not', s.un())
        if s.pris('op', '-'):
            return ('neg', s.un())
        return s.post()

    def post(s):
        n = s.prim()
        while True:
            if s.pris('op', '.'):
                n = ('dot', n, s.doit('id'))
            elif s.vu('op', '%'):
                s.i += 1
                n = ('bin', '/', n, ('num', 100.0))
            else:
                return n

    def prim(s):
        t = s.t[s.i]
        if t[0] == 'num':
            s.i += 1
            return ('num', t[1])
        if t[0] == 'str':
            s.i += 1
            return ('str', t[1])
        if s.pris('op', '('):
            n = s.chaine()
            s.doit('op', ')')
            return n
        if s.pris('op', '{'):
            champs = []
            while not s.pris('op', '}'):
                k = s.doit('id')
                s.doit('op', ':')
                champs.append((k, s.ou()))
                s.pris('op', ',')
            return ('rec', champs)
        if s.pris('op', '['):
            el = []
            while not s.pris('op', ']'):
                el.append(s.ou())
                s.pris('op', ',')
            return ('tab', el)
        if t[0] == 'id':
            s.i += 1
            if t[1] in ('true', 'false'):
                return ('val', t[1] == 'true')
            if s.pris('op', '('):
                args = []
                while not s.pris('op', ')'):
                    a = s.chaine()
                    if s.pris('id', 'As'):
                        a = ('as', a, s.doit('id'))
                    args.append(a)
                    s.pris('op', ',')
                return ('call', t[1], args)
            return ('id', t[1])
        raise SyntaxError(f'inattendu {t}')


_CACHE = {}


def analyse(src):
    if src not in _CACHE:
        _CACHE[src] = Lecteur(src).tout()
    return _CACHE[src]


# ====================================================================== valeurs
def vide(v):
    return v is None or v == ''


def texte(v):
    if v is None:
        return ''
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return nb_txt(v)
    if isinstance(v, datetime):
        return v.strftime('%d/%m/%Y %H:%M')
    if isinstance(v, (dict, list)):
        raise Err(f'texte attendu, lu {type(v).__name__}')
    return str(v)


def nb_txt(x):
    if x == int(x) and abs(x) < 1e15:
        return str(int(x))
    return format(x, '.15g')


def nombre(v):
    if v is None or v == '':
        return 0.0
    if isinstance(v, bool):
        return 1.0 if v else 0.0
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            raise Err(f'nombre attendu, lu {v!r}')
    raise Err(f'nombre attendu, lu {type(v).__name__}')


def vrai(v):
    if v is None:
        return False
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    if isinstance(v, str):
        if v.lower() in ('true', 'false'):
            return v.lower() == 'true'
        if v == '':
            return False
    raise Err(f'booléen attendu, lu {v!r}')


def egal(a, b):
    if a is None or b is None:
        return (a is None or a == '') and (b is None or b == '')
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return float(a) == float(b)
    return a == b


def arrondi(x, d, mode):
    q = Decimal(1).scaleb(-int(d))
    v = Decimal(repr(float(x))).quantize(q, rounding=mode)
    return float(v)


def col_valeurs(t):
    return [r for r in t]


def table_de(v):
    if v is None:
        return []
    if isinstance(v, list):
        return v
    raise Err(f'table attendue, lu {type(v).__name__}')


def fmt_nombre(x, f):
    f = f.replace('#,##0', '0').replace('# ##0', '0')
    ent, _, dec = f.partition('.')
    nd = len(dec)
    v = arrondi(x, nd, ROUND_HALF_UP)
    s = f'{abs(v):.{nd}f}'
    i, _, d = s.partition('.')
    i = i.zfill(len(ent))
    out = i + ('.' + d if nd else '')
    return ('-' if v < 0 else '') + out


def fmt_date(d, f):
    out, i = '', 0
    apres_h = False
    while i < len(f):
        for jeton, code in (('yyyy', '%Y'), ('dd', '%d'), ('hh', '%H'), ('mm', None), ('ss', '%S')):
            if f.startswith(jeton, i):
                if jeton == 'mm':
                    out += d.strftime('%M' if apres_h else '%m')
                else:
                    out += d.strftime(code)
                    apres_h = jeton == 'hh'
                i += len(jeton)
                break
        else:
            out += f[i]
            i += 1
    return out


def encode_url(t):
    return urllib.parse.quote(t, safe='-_.~')


# ====================================================================== contrôles
class Ctl:
    def __init__(s, nom, spec, parent=None):
        s.nom, s.parent = nom, parent
        s.type = spec.get('Control', '')
        s.variant = spec.get('Variant', '')
        s.props = {k: v for k, v in (spec.get('Properties') or {}).items()}
        s.enfants = [Ctl(n, c, s) for it in (spec.get('Children') or []) for n, c in it.items()]

    @property
    def galerie(s):
        return s.type.startswith('Gallery@')

    def tous(s):
        yield s
        for e in s.enfants:
            yield from e.tous()

    def gal_parente(s):
        p = s.parent
        while p is not None and not p.galerie:
            p = p.parent
        return p


class Proxy:
    """Référence à un contrôle dans une formule (nom.Propriété), avec le contexte de ligne de galerie si besoin."""

    def __init__(s, rt, ctl, item):
        s.rt, s.ctl, s.item = rt, ctl, item

    def get(s, prop):
        return s.rt.prop(s.ctl, prop, s.item)


# ====================================================================== exécution
class Ctx:
    def __init__(s, rt, item=None, ctl=None, portees=None, comport=False):
        s.rt, s.item, s.ctl, s.portees, s.comport = rt, item, ctl, portees or [], comport

    def avec(s, portee):
        return Ctx(s.rt, s.item, s.ctl, s.portees + [portee], s.comport)


class Liste:
    """Liste SharePoint factice : lignes, droits, pannes injectées, trace des écritures."""

    def __init__(s, nom, lignes, qui='Anand Reckem'):
        s.nom, s.lignes, s.qui = nom, lignes, qui
        s.panne_lecture = s.panne_ecriture = None
        s.ecritures = []
        s.lectures = 0

    def lire(s):
        s.lectures += 1
        if s.panne_lecture:
            raise Err(s.panne_lecture)
        return copy.deepcopy(s.lignes)

    def patch(s, base, chg, quand):
        if s.panne_ecriture:
            raise Err(s.panne_ecriture)
        (ligne,) = [l for l in s.lignes if l['ID'] == base['ID']]
        for k, v in chg.items():
            if k not in ligne:
                raise Err(f'colonne inconnue {k}')
            ligne[k] = v
        ligne['Modifié'] = quand
        ligne['Modifié par'] = {'DisplayName': s.qui, 'Email': ''}
        s.ecritures.append((base['ID'], dict(chg)))
        return copy.deepcopy(ligne)


class Runtime:
    def __init__(s, formules_en, ecrans_yaml=(), listes=(), maintenant=None, droit=True):
        s.blocs = {}
        s.udf = {}
        for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', formules_en):
            b = '\n'.join(l for l in b.split('\n') if not l.lstrip().startswith('//')).strip()
            if not b or ':=' in b.split('=')[0] + '=':
                continue
            m = re.match(r'^([A-Za-z]\w*)\(([^)]*)\)\s*:\s*\w+\s*=\s*(.*?);?$', b, re.S)
            if m:
                params = [p.split(':')[0].strip() for p in m.group(2).split(',') if p.strip()]
                s.udf[m.group(1)] = (params, m.group(3))
                continue
            m = re.match(r'^([A-Za-z]\w*)\s*=\s*(.*?);?$', b, re.S)
            if m:
                s.blocs[m.group(1)] = m.group(2)
        s.nommees = {}
        s.glob, s.loc, s.cols = {}, {}, {}
        s.listes = {l.nom: l for l in listes}
        s.ctls = {}
        s.ecrans = {}
        for y in ecrans_yaml:
            for nom, spec in yaml.safe_load(y)['Screens'].items():
                e = Ctl(nom, spec)
                s.ecrans[nom] = e
                for c in e.tous():
                    s.ctls[c.nom] = c
        s.saisies = {}
        s.nav, s.lances = [], []
        s.maintenant = maintenant or datetime(2026, 12, 9, 21, 30)
        s.droit = droit
        s.user = {'FullName': 'Anand Reckem', 'Email': 'anand.reckem@helora.be'}

    # ---------------------------------------------------------------- évaluation des propriétés
    def prop(s, ctl, prop, item=None):
        if prop == 'AllItems' and ctl.galerie:
            return s.items(ctl, item)
        if prop == 'AllItemsCount' and ctl.galerie:
            return float(len(s.items(ctl, item)))
        if prop == 'Text' and ctl.type.startswith('Classic/TextInput'):
            cle = s._cle(ctl, item)
            if cle in s.saisies:
                return s.saisies[cle]
            return texte(s.prop(ctl, 'Default', item)) if 'Default' in ctl.props else ''
        if prop not in ctl.props:
            raise Err(f'{ctl.nom}.{prop} : propriété non définie')
        f = ctl.props[prop]
        if not isinstance(f, str) or not f.startswith('='):
            raise Err(f'{ctl.nom}.{prop} : formule attendue')
        return s.eval(analyse(f[1:]), Ctx(s, item, ctl))

    def items(s, gal, item=None):
        v = s.eval(analyse(gal.props['Items'][1:]), Ctx(s, item, gal))
        return [r if isinstance(r, dict) else {'Value': r} for r in table_de(v)]

    def _cle(s, ctl, item):
        return (ctl.nom, (item or {}).get('Id', (item or {}).get('Value')) if isinstance(item, dict) else None)

    def execute(s, ctl, prop='OnSelect', item=None):
        f = ctl.props[prop]
        return s.eval(analyse(f[1:]), Ctx(s, item, ctl, comport=True))

    def formule(s, src, item=None, comport=False):
        return s.eval(analyse(src), Ctx(s, item, None, comport=comport))

    def nommee(s, nom):
        if nom not in s.nommees:
            s.nommees[nom] = s.eval(analyse(s.blocs[nom]), Ctx(s))
        return s.nommees[nom]

    # ---------------------------------------------------------------- noms
    def nom(s, n, cx):
        for p in reversed(cx.portees):
            if n in p:
                return p[n]
        if n == 'ThisItem':
            if cx.item is None:
                raise Err('ThisItem hors galerie')
            return cx.item
        if n == 'ThisRecord':
            for p in reversed(cx.portees):
                if '__rec__' in p:
                    return p['__rec__']
            raise Err('ThisRecord hors portée')
        if n == 'Self':
            return Proxy(s, cx.ctl, cx.item)
        if n == 'Parent':
            return Proxy(s, cx.ctl.parent, None) if cx.ctl and cx.ctl.parent else Proxy(s, None, None)
        if n in s.loc:
            return s.loc[n]
        if n in s.glob:
            return s.glob[n]
        if n in s.cols:
            return s.cols[n]
        if n in s.blocs:
            return s.nommees.get(n) if n in s.nommees else s.nommee(n)
        if n in s.ecrans:
            return Ecran(n)
        if n in s.ctls:
            c = s.ctls[n]
            item = cx.item if c.gal_parente() is not None else None
            return Proxy(s, c, item)
        if n in s.listes:
            return s.listes[n]
        if n in ENUMS or n == 'DataSourceInfo':
            return Enum(n)
        if n.startswith('Scr_'):
            return Ecran(n)
        if n.startswith('loc') or n.startswith('g') and n[1:2].isupper() or n.startswith('col'):
            return None                                                    # variable jamais posée : vide, comme Power Apps
        raise Err(f'nom inconnu : {n}')

    # ---------------------------------------------------------------- évaluateur
    def eval(s, n, cx):
        k = n[0]
        if k == 'num':
            return n[1]
        if k == 'str':
            return n[1]
        if k == 'val':
            return n[1]
        if k == 'id':
            return s.nom(n[1], cx)
        if k == 'chain':
            v = None
            for e in n[1]:
                v = s.eval(e, cx)
            return v
        if k == 'rec':
            return {c: s.eval(e, cx) for c, e in n[1]}
        if k == 'tab':
            out = []
            for e in n[1]:
                v = s.eval(e, cx)
                out.append(v if isinstance(v, dict) else {'Value': v})
            return out
        if k == 'not':
            return not vrai(s.eval(n[1], cx))
        if k == 'neg':
            return -nombre(s.eval(n[1], cx))
        if k == 'or':
            return vrai(s.eval(n[1], cx)) or vrai(s.eval(n[2], cx))
        if k == 'and':
            return vrai(s.eval(n[1], cx)) and vrai(s.eval(n[2], cx))
        if k == 'bin':
            return s.binaire(n[1], s.eval(n[2], cx), s.eval(n[3], cx))
        if k == 'dot':
            o = s.eval(n[1], cx)
            return s.membre(o, n[2])
        if k == 'call':
            return s.appel(n[1], n[2], cx)
        raise Err(f'nœud {k}')

    def membre(s, o, m):
        if isinstance(o, Enum):
            return Enum(f'{o}.{m}')
        if isinstance(o, Proxy):
            if o.ctl is None:
                raise Err(f'Parent absent pour {m}')
            if m == 'TemplateWidth' and o.ctl.galerie:
                return s.prop(o.ctl, 'Width', o.item)
            if m == 'TemplateHeight' and o.ctl.galerie:
                return s.prop(o.ctl, 'TemplateSize', o.item)
            return o.get(m)
        if o is None:
            return None
        if isinstance(o, dict):
            if m not in o:
                raise Err(f'champ absent : {m} (champs : {sorted(o)[:12]})')
            return o[m]
        if isinstance(o, list):
            return [{'Value': r.get(m)} for r in o]
        raise Err(f'.{m} sur {type(o).__name__}')

    def binaire(s, op, a, b):
        if op == '&':
            return texte(a) + texte(b)
        if op == '=':
            return egal(a, b)
        if op == '<>':
            return not egal(a, b)
        if op in ('<', '>', '<=', '>='):
            if isinstance(a, datetime) and isinstance(b, datetime):
                x, y = a, b
            else:
                x, y = nombre(a), nombre(b)
            return {'<': x < y, '>': x > y, '<=': x <= y, '>=': x >= y}[op]
        if op in ('in', 'exactin'):
            if isinstance(b, list):
                vals = [list(r.values())[0] if isinstance(r, dict) and len(r) == 1 else r for r in b]
                return any(egal(a, v) if op == 'exactin' else (texte(a).lower() == texte(v).lower()) for v in vals)
            return (texte(a) in texte(b)) if op == 'exactin' else (texte(a).lower() in texte(b).lower())
        x, y = nombre(a), nombre(b)
        if op == '+':
            return x + y
        if op == '-':
            return x - y
        if op == '*':
            return x * y
        if op == '/':
            if y == 0:
                raise Err('division par zéro')
            return x / y
        raise Err(op)

    # ---------------------------------------------------------------- fonctions
    def _rec_portee(s, r):
        p = dict(r) if isinstance(r, dict) else {'Value': r}
        p['__rec__'] = r
        return p

    def _src_as(s, a, cx):
        if a[0] == 'as':
            return table_de(s.eval(a[1], cx)), a[2]
        v = s.eval(a, cx)
        if isinstance(v, Liste):
            return v.lire(), None
        return table_de(v), None

    def _par_ligne(s, src, nom, cx):
        for r in src:
            yield r, cx.avec({nom: r} if nom else s._rec_portee(r))

    def appel(s, f, args, cx):
        E = lambda a, c=cx: s.eval(a, c)  # noqa: E731
        if f in s.udf:
            params, corps = s.udf[f]
            vals = [E(a) for a in args]
            return s.eval(analyse(corps), Ctx(s, None, None, [dict(zip(params, vals))], False))
        if f == 'If':
            i = 0
            while i + 1 < len(args):
                if vrai(E(args[i])):
                    return E(args[i + 1])
                i += 2
            return E(args[i]) if i < len(args) else None
        if f == 'Switch':
            x = E(args[0])
            i = 1
            while i + 1 < len(args):
                if egal(x, E(args[i])):
                    return E(args[i + 1])
                i += 2
            return E(args[i]) if i < len(args) else None
        if f == 'With':
            r = E(args[0])
            return E(args[1], cx.avec(dict(r)))
        if f == 'IfError':
            try:
                return E(args[0])
            except Err as e:
                c2 = cx.avec({'FirstError': {'Message': str(e)}, 'AllErrors': [{'Message': str(e)}]})
                i = 1
                return E(args[i], c2) if i < len(args) else None
        if f == 'IsError':
            try:
                E(args[0])
                return False
            except Err:
                return True
        if f == 'Coalesce':
            for a in args:
                v = E(a)
                if not vide(v):
                    return v
            return None
        if f in ('Filter', 'LookUp', 'CountIf', 'ForAll', 'Sum', 'Concat', 'Sort', 'AddColumns', 'UpdateIf', 'RemoveIf', 'Distinct'):
            return s.fn_table(f, args, cx)
        if f in ('Set', 'UpdateContext', 'Navigate', 'Select', 'Reset', 'ClearCollect', 'Collect', 'Clear', 'Patch', 'Launch', 'Back', 'Print', 'Notify'):
            return s.fn_comport(f, args, cx)
        v = [E(a) for a in args]
        return s.fn_simple(f, v)

    def fn_table(s, f, args, cx):
        if f in ('UpdateIf', 'RemoveIf'):
            if not cx.comport:
                raise Err(f'{f} hors comportement')
            nom = args[0][1]
            t = s.cols.setdefault(nom, [])
            for i, r in reversed(list(enumerate(t))):
                c2 = cx.avec(s._rec_portee(r))
                if all(vrai(s.eval(a, c2)) for a in (args[1:2] if f == 'UpdateIf' else args[1:])):
                    if f == 'RemoveIf':
                        del t[i]
                    else:
                        chg = s.eval(args[2], c2)
                        for k in chg:
                            if k not in r:
                                raise Err(f'UpdateIf : champ absent {k}')
                        t[i] = {**r, **chg}          # un enregistrement est une valeur : ceux déjà lus (With) ne changent pas
            return t
        src, nom = s._src_as(args[0], cx)
        if f == 'Filter':
            return [r for r, c2 in s._par_ligne(src, nom, cx) if all(vrai(s.eval(a, c2)) for a in args[1:])]
        if f == 'LookUp':
            for r, c2 in s._par_ligne(src, nom, cx):
                if vrai(s.eval(args[1], c2)):
                    return s.eval(args[2], c2) if len(args) > 2 else r
            return None
        if f == 'CountIf':
            return float(sum(1 for r, c2 in s._par_ligne(src, nom, cx) if vrai(s.eval(args[1], c2))))
        if f == 'ForAll':
            out = []
            for r, c2 in s._par_ligne(src, nom, cx):
                v = s.eval(args[1], c2)
                out.append(v if isinstance(v, dict) else {'Value': v})
            return out
        if f == 'Sum':
            return float(sum(nombre(s.eval(args[1], c2)) for r, c2 in s._par_ligne(src, nom, cx)))
        if f == 'Concat':
            sep = texte(s.eval(args[2], cx)) if len(args) > 2 else ''
            return sep.join(texte(s.eval(args[1], c2)) for r, c2 in s._par_ligne(src, nom, cx))
        if f == 'Distinct':
            vus, out = [], []
            for r, c2 in s._par_ligne(src, nom, cx):
                v = s.eval(args[1], c2)
                if not any(egal(v, w) and type(v) is type(w) for w in vus):
                    vus.append(v)
                    out.append({'Value': v})
            return out
        if f == 'Sort':
            cles = [(s.eval(args[1], c2), r) for r, c2 in s._par_ligne(src, nom, cx)]
            desc = len(args) > 2 and 'Descending' in s.eval(args[2], cx)
            return [r for k, r in sorted(cles, key=lambda kr: _cle_tri(kr[0]), reverse=desc)]
        if f == 'AddColumns':
            out = []
            for r, c2 in s._par_ligne(src, nom, cx):
                r2 = dict(r)
                for i in range(1, len(args), 2):
                    k = args[i][1]
                    r2[k] = s.eval(args[i + 1], c2)
                out.append(r2)
            return out
        raise Err(f)

    def fn_comport(s, f, args, cx):
        if f in ('Set', 'UpdateContext', 'Navigate', 'Select', 'Reset', 'ClearCollect', 'Collect', 'Clear', 'Patch', 'Launch') \
                and not cx.comport and not (f == 'Patch' and len(args) == 2):
            raise Err(f'{f} hors comportement')
        E = lambda a: s.eval(a, cx)  # noqa: E731
        if f == 'Set':
            s.glob[args[0][1]] = E(args[1])
            return True
        if f == 'UpdateContext':
            s.loc.update(E(args[0]))
            return True
        if f == 'Navigate':
            s.nav.append(str(E(args[0])))
            return True
        if f == 'Launch':
            s.lances.append(texte(E(args[0])))
            return True
        if f in ('Back', 'Print', 'Notify'):
            return True
        if f == 'Select':
            c = s.ctls[args[0][1]]
            return s.execute(c, 'OnSelect', cx.item if c.gal_parente() is not None else None)
        if f == 'Reset':
            c = s.ctls[args[0][1]]
            s.saisies.pop(s._cle(c, cx.item if c.gal_parente() is not None else None), None)
            return True
        if f in ('ClearCollect', 'Collect', 'Clear'):
            nom = args[0][1]
            if f != 'Collect':
                s.cols[nom] = []
            t = s.cols.setdefault(nom, [])
            for a in args[1:]:
                v = E(a)
                if isinstance(v, Liste):
                    v = v.lire()
                t.extend(copy.deepcopy(r) for r in (v if isinstance(v, list) else [v]))
            return t
        if f == 'Patch':
            cible = E(args[0])
            if isinstance(cible, Liste):
                base, chg = E(args[1]), E(args[2])
                return cible.patch(base, chg, s.maintenant)
            if isinstance(cible, dict) and len(args) == 2:
                r = dict(cible)
                r.update(E(args[1]))
                return r
            raise Err('Patch : seules les listes sont simulées')
        raise Err(f)

    def fn_simple(s, f, v):
        if f == 'Blank':
            return None
        if f == 'IsBlank':
            return vide(v[0])
        if f == 'IsEmpty':
            return len(table_de(v[0])) == 0
        if f == 'CountRows':
            return float(len(table_de(v[0])))
        if f == 'First':
            t = table_de(v[0])
            return t[0] if t else None
        if f == 'Last':
            t = table_de(v[0])
            return t[-1] if t else None
        if f == 'FirstN':
            return table_de(v[0])[:int(nombre(v[1]))]
        if f == 'LastN':
            n = int(nombre(v[1]))
            return table_de(v[0])[-n:] if n else []
        if f == 'Index':
            t = table_de(v[0])
            i = int(nombre(v[1]))
            if not 1 <= i <= len(t):
                raise Err('Index hors limites')
            return t[i - 1]
        if f == 'Table':
            return [dict(r) for r in v]
        if f == 'Sequence':
            return [{'Value': float(i)} for i in range(1, int(nombre(v[0])) + 1)]
        if f == 'SortByColumns':
            t = list(table_de(v[0]))
            paires = [(texte(v[i]), 'Descending' in str(v[i + 1]) if i + 1 < len(v) else False) for i in range(1, len(v), 2)]
            for col, desc in reversed(paires):
                t.sort(key=lambda r: _cle_tri(r.get(col)), reverse=desc)
            return t
        if f == 'Split':
            t, sep = texte(v[0]), texte(v[1])
            return [{'Value': c} for c in (list(t) if sep == '' else t.split(sep))]
        if f in ('Min', 'Max'):
            xs = [nombre(x) for x in v if x is not None]
            return (min if f == 'Min' else max)(xs) if xs else None
        if f == 'Abs':
            return abs(nombre(v[0]))
        if f in ('Round', 'RoundDown', 'RoundUp'):
            if v[0] is None:
                return 0.0
            x = nombre(v[0])
            mode = {'Round': ROUND_HALF_UP, 'RoundDown': ROUND_DOWN, 'RoundUp': ROUND_UP}[f]
            return arrondi(x, nombre(v[1]), mode)
        if f == 'Mod':
            a, b = nombre(v[0]), nombre(v[1])
            if b == 0:
                raise Err('Mod par zéro')
            return a - b * math.floor(a / b)
        if f == 'Value':
            x = v[0]
            if x is None or x == '':
                return None
            if isinstance(x, (int, float)):
                return float(x)
            t = texte(x).strip().replace(' ', '')
            pc = t.endswith('%')
            t = t.rstrip('%')
            if len(v) > 1 and texte(v[1]).lower().startswith('fr'):
                t = t.replace('.', '').replace(',', '.')
            else:
                t = t.replace(',', '')
            try:
                n = float(t)
            except ValueError:
                raise Err(f'Value : « {x} » n\'est pas un nombre')
            if not math.isfinite(n):
                raise Err('Value : nombre non fini')
            return n / 100 if pc else n
        if f == 'Text':
            x = v[0]
            if len(v) == 1:
                return texte(x)
            if x is None:
                return ''
            if isinstance(x, datetime):
                return fmt_date(x, texte(v[1]))
            return fmt_nombre(nombre(x), texte(v[1]))
        if f == 'Len':
            return float(len(texte(v[0])))
        if f == 'Left':
            return texte(v[0])[:max(0, int(nombre(v[1])))]
        if f == 'Right':
            n = int(nombre(v[1]))
            return texte(v[0])[-n:] if n else ''
        if f == 'Mid':
            t, d = texte(v[0]), int(nombre(v[1]))
            return t[d - 1:] if len(v) < 3 else t[d - 1:d - 1 + int(nombre(v[2]))]
        if f == 'Find':
            i = texte(v[1]).find(texte(v[0]), int(nombre(v[2])) - 1 if len(v) > 2 else 0)
            return None if i < 0 else float(i + 1)
        if f == 'Substitute':
            return texte(v[0]).replace(texte(v[1]), texte(v[2])) if texte(v[1]) else texte(v[0])
        if f == 'Trim':
            return re.sub(' +', ' ', texte(v[0])).strip(' ')
        if f == 'Upper':
            return texte(v[0]).upper()
        if f == 'Lower':
            return texte(v[0]).lower()
        if f == 'StartsWith':
            return texte(v[0]).lower().startswith(texte(v[1]).lower())
        if f == 'EndsWith':
            return texte(v[0]).lower().endswith(texte(v[1]).lower())
        if f == 'Char':
            n = int(nombre(v[0]))
            if not 1 <= n <= 255:
                raise Err(f'Char({n}) : Power Fx exige 1 à 255 (UniChar pour les autres)')
            return chr(n)
        if f == 'UniChar':
            return chr(int(nombre(v[0])))
        if f == 'EncodeUrl':
            return encode_url(texte(v[0]))
        if f == 'Concatenate':
            return ''.join(texte(x) for x in v)
        if f in ('IsMatch', 'Match'):
            pat = texte(v[1]).replace('(?<', '(?P<')
            m = re.fullmatch(pat, texte(v[0])) if f == 'IsMatch' else re.search(pat, texte(v[0]))
            if f == 'IsMatch':
                return m is not None
            return None if m is None else {**m.groupdict(), 'FullMatch': m.group(0)}
        if f == 'RGBA':
            r, g, b, a = (nombre(x) for x in v)
            return Col(f'rgba({int(r)},{int(g)},{int(b)},{a})')
        if f == 'ColorValue':
            return Col(texte(v[0]))
        if f == 'Now':
            return s.maintenant
        if f == 'User':
            return dict(s.user)
        if f == 'DataSourceInfo':
            if not isinstance(v[0], Liste) or str(v[1]) != 'DataSourceInfo.EditPermission':
                raise Err('DataSourceInfo : seul EditPermission sur une liste est simulé')
            return s.droit
        if f == 'Not':
            return not vrai(v[0])
        if f == 'Int':
            return float(math.floor(nombre(v[0])))
        raise Err(f'fonction non simulée : {f}')


def _cle_tri(v):
    if v is None:
        return (0, 0, '')
    if isinstance(v, (int, float)):
        return (1, float(v), '')
    return (2, 0, texte(v))


def fonctions_appelees(src):
    """Noms appelés dans une formule (pour vérifier qu'ils sont connus de l'interpréteur ou d'App.Formulas)."""
    noms = set()

    def parc(n):
        if isinstance(n, tuple):
            if n and n[0] == 'call':
                noms.add(n[1])
            for x in n[1:]:
                parc(x)
        elif isinstance(n, list):
            for x in n:
                parc(x)
    parc(analyse(src))
    return noms
