# -*- coding: utf-8 -*-
"""Outils d'analyse statique Power Fx (syntaxe en-US) pour l'expert SP de T25.
Lecture seule : lit rounds/T25/app/ et rounds/T25/data/, n'écrit rien ailleurs que dans rounds/T25/SP/.
- charge les formules (App.Formulas.en.pfx et screens/*.yaml) avec leur numéro de ligne ;
- découpe en jetons (chaînes, identifiants entre apostrophes, commentaires) ;
- retrouve les appels de fonctions et leurs arguments.
"""
import os
import re
import yaml

RACINE = '/home/claude/miha/rounds/T25'
APP = os.path.join(RACINE, 'app')
DATA = os.path.join(RACINE, 'data')


# ---------------------------------------------------------------- jetons
class Jeton:
    __slots__ = ('t', 'v', 'l', 'p')

    def __init__(self, t, v, l, p):
        self.t, self.v, self.l, self.p = t, v, l, p  # type, valeur, ligne (fichier), position dans la formule

    def __repr__(self):
        return f'{self.t}:{self.v}@{self.l}'


_RE_ID = re.compile(r'[^\W\d][\w]*', re.UNICODE)
_RE_NUM = re.compile(r'\d+(\.\d+)?([eE][+-]?\d+)?')
_OPS = ['<>', '<=', '>=', '&&', '||', '=', '<', '>', '+', '-', '*', '/', '^', '&', '!', '%', '(', ')', '[', ']',
        '{', '}', ',', ';', '.', ':', '@']


def jetons(src, ligne0=1):
    """Découpe une formule en jetons. ligne0 = numéro (fichier) de la première ligne de src."""
    out = []
    i, n, ligne = 0, len(src), ligne0
    while i < n:
        c = src[i]
        if c == '\n':
            ligne += 1
            i += 1
            continue
        if c.isspace():
            i += 1
            continue
        if src.startswith('//', i):
            j = src.find('\n', i)
            i = n if j < 0 else j
            continue
        if src.startswith('/*', i):
            j = src.find('*/', i + 2)
            j = n if j < 0 else j + 2
            ligne += src.count('\n', i, j)
            i = j
            continue
        if c == '"' or (c == '$' and i + 1 < n and src[i + 1] == '"'):
            interp = c == '$'
            j = i + (2 if interp else 1)
            buf = []
            while j < n:
                if src[j] == '"':
                    if j + 1 < n and src[j + 1] == '"':
                        buf.append('"')
                        j += 2
                        continue
                    break
                buf.append(src[j])
                j += 1
            out.append(Jeton('str', ''.join(buf), ligne, i))
            ligne += src.count('\n', i, j)
            i = j + 1
            continue
        if c == "'":
            j = i + 1
            buf = []
            while j < n:
                if src[j] == "'":
                    if j + 1 < n and src[j + 1] == "'":
                        buf.append("'")
                        j += 2
                        continue
                    break
                buf.append(src[j])
                j += 1
            out.append(Jeton('qid', ''.join(buf), ligne, i))
            i = j + 1
            continue
        m = _RE_NUM.match(src, i)
        if m and (c.isdigit()):
            out.append(Jeton('num', m.group(0), ligne, i))
            i = m.end()
            continue
        m = _RE_ID.match(src, i)
        if m:
            out.append(Jeton('id', m.group(0), ligne, i))
            i = m.end()
            continue
        for op in _OPS:
            if src.startswith(op, i):
                out.append(Jeton('op', op, ligne, i))
                i += len(op)
                break
        else:
            out.append(Jeton('op', c, ligne, i))
            i += 1
    return out


def nom(j):
    """Nom d'un identifiant (avec ou sans apostrophes), None sinon."""
    return j.v if j.t in ('id', 'qid') else None


# ---------------------------------------------------------------- appels
class Appel:
    __slots__ = ('f', 'args', 'i0', 'i1', 'l')

    def __init__(self, f, args, i0, i1, l):
        self.f, self.args, self.i0, self.i1, self.l = f, args, i0, i1, l  # args : listes de jetons


def appels(tk):
    """Tous les appels f(...) d'une liste de jetons, avec leurs arguments (séparés par ',' au niveau 0)."""
    res = []
    for k in range(len(tk) - 1):
        if tk[k].t in ('id', 'qid') and tk[k + 1].t == 'op' and tk[k + 1].v == '(':
            if k > 0 and tk[k - 1].t == 'op' and tk[k - 1].v == '.' and tk[k].t == 'id' and not tk[k].v[0].isupper():
                pass
            prof, args, cur = 0, [], []
            m = k + 1
            while m < len(tk):
                t = tk[m]
                if t.t == 'op' and t.v in '([{':
                    prof += 1
                    if prof > 1:
                        cur.append(t)
                elif t.t == 'op' and t.v in ')]}':
                    prof -= 1
                    if prof == 0:
                        args.append(cur)
                        break
                    cur.append(t)
                elif t.t == 'op' and t.v == ',' and prof == 1:
                    args.append(cur)
                    cur = []
                else:
                    cur.append(t)
                m += 1
            if args == [[]]:
                args = []
            res.append(Appel(tk[k].v, args, k, m, tk[k].l))
    return res


def texte(tk, maxi=160):
    s = ''
    for t in tk:
        if t.t == 'str':
            s += '"' + t.v + '"'
        elif t.t == 'qid':
            s += "'" + t.v + "'"
        elif t.t == 'op' and t.v in ',':
            s += ', '
        elif t.t == 'op' and t.v in ('=', '<>', '&&', '||', '&', '<', '>', '<=', '>=', '+', '-', '*', '/', 'in'):
            s += ' ' + t.v + ' '
        else:
            s += t.v
    s = re.sub(r'\s+', ' ', s)
    return s if len(s) <= maxi else s[:maxi] + '…'


# ---------------------------------------------------------------- chargement des formules
class Formule:
    __slots__ = ('fichier', 'ou', 'src', 'l0', 'tk')

    def __init__(self, fichier, ou, src, l0):
        self.fichier, self.ou, self.src, self.l0 = fichier, ou, src, l0
        self.tk = jetons(src, l0)


def _yaml_formules(chemin):
    rel = os.path.relpath(chemin, RACINE)
    with open(chemin, encoding='utf-8') as f:
        racine = yaml.compose(f)
    out = []

    def parcourt(node, ctrl):
        if isinstance(node, yaml.MappingNode):
            for k, v in node.value:
                cle = k.value
                if cle == 'Properties' and isinstance(v, yaml.MappingNode):
                    for pk, pv in v.value:
                        if isinstance(pv, yaml.ScalarNode):
                            val = pv.value
                            l0 = pv.start_mark.line + 1
                            if pv.style in ('|', '>'):
                                l0 += 1
                            if val.startswith('='):
                                val = val[1:]
                            out.append(Formule(rel, f'{ctrl}.{pk.value}', val, l0))
                elif isinstance(v, yaml.MappingNode) and cle not in ('Properties',):
                    parcourt(v, cle if cle not in ('Screens', 'Children') else ctrl)
                elif isinstance(v, yaml.SequenceNode):
                    for it in v.value:
                        parcourt(it, ctrl)
        elif isinstance(node, yaml.SequenceNode):
            for it in node.value:
                parcourt(it, ctrl)

    parcourt(racine, os.path.basename(chemin)[:-5])
    return out


def _pfx_formules(chemin):
    """Découpe App.Formulas en définitions (nom = …; / nom(...) : T = …; / nom(): Void = {…};)."""
    rel = os.path.relpath(chemin, RACINE)
    src = open(chemin, encoding='utf-8').read()
    tk = jetons(src)
    out = []
    debut = 0
    prof = 0
    for k, t in enumerate(tk):
        if t.t == 'op' and t.v in '([{':
            prof += 1
        elif t.t == 'op' and t.v in ')]}':
            prof -= 1
        elif t.t == 'op' and t.v == ';' and prof == 0:
            seg = tk[debut:k]
            if seg:
                n0 = seg[0].v
                f = Formule.__new__(Formule)
                f.fichier, f.ou, f.src, f.l0, f.tk = rel, f'App.Formulas:{n0}', '', seg[0].l, seg
                out.append(f)
            debut = k + 1
    return out


def charger(pfx='App.Formulas.en.pfx', app=None):
    app = app or APP
    fs = _pfx_formules(os.path.join(app, pfx))
    for nomf in sorted(os.listdir(os.path.join(app, 'screens'))):
        if nomf.endswith('.yaml'):
            fs += _yaml_formules(os.path.join(app, 'screens', nomf))
    return fs


# ---------------------------------------------------------------- colonnes relevées
def colonnes():
    """{liste: {'n': nb éléments, 'cols': [dict(interne, affiche, type, I, R, L, choix)]}}"""
    res = {}
    cur = None
    for ligne in open(os.path.join(DATA, 'colonnes_sources.txt'), encoding='utf-8'):
        ligne = ligne.rstrip('\n')
        if not ligne or ligne.startswith('# '):
            continue
        if ligne.startswith('## '):
            p = ligne[3:].split('|')
            cur = p[0]
            res[cur] = {'n': int(p[1]), 'cols': []}
            continue
        p = ligne.split('|')
        while len(p) < 5:
            p.append('')
        res[cur]['cols'].append({'interne': p[0], 'affiche': p[1], 'type': p[2], 'I': 'I' in p[3], 'R': 'R' in p[3],
                                 'L': 'L' in p[3], 'choix': [c for c in p[4].split('~') if c]})
    return res


def listes_site():
    res = {}
    for ligne in open(os.path.join(DATA, 'listes_masterplan.txt'), encoding='utf-8'):
        if ligne.startswith('#') or not ligne.strip():
            continue
        p = ligne.rstrip('\n').split('|')
        res[p[0]] = (int(p[1]), p[2])
    return res
