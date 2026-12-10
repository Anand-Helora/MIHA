# -*- coding: utf-8 -*-
"""Contrôle des colonnes lues dans la portée d'un enregistrement : dans Filter/LookUp/CountIf/Sort/AddColumns/Sum…
dont le premier argument est une source SharePoint ou une collection copiée d'une source, chaque identifiant nu
qui n'est ni une variable, ni une formule nommée, ni un contrôle, ni un nom posé par With/As doit être une colonne de
la source (nom affiché ou interne). Sortie : SP/portee.txt"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx

FONCTIONS_PORTEE = {'Filter', 'LookUp', 'CountIf', 'Sort', 'AddColumns', 'Sum', 'Max', 'Min', 'Average', 'Concat',
                    'ForAll', 'RemoveIf', 'UpdateIf', 'Distinct', 'SortByColumns', 'Search', 'First', 'Last'}
MOTS = set('''true false And Or Not in exactin As ThisItem ThisRecord Self Parent App Host User Today Now Blank
Value Color Font DisplayMode ScreenTransition TimeUnit SortOrder FontWeight Align VerticalAlign ImagePosition TextRole
MatchOptions DataSourceInfo LayoutMode Live ErrorKind DateTimeFormat BorderStyle Direction TextMode TextFormat Overflow
FirstError AllErrors Result Screen Icon Transition NotificationType JSONFormat Type Text Number Boolean DateTime Date
Time Void Record Table Hyperlink Image Currency Guid Dynamic UntypedObject Untyped'''.split())


def main():
    fs = fx.charger()
    cols = fx.colonnes()
    sources = set(cols)
    globaux = set()
    derive = {}  # collection -> source
    for f in fs:
        tk = f.tk
        if f.ou.startswith('App.Formulas:'):
            globaux.add(tk[0].v)
            # paramètres d'UDF
            if len(tk) > 1 and tk[1].v == '(':
                k = 2
                while k < len(tk) and tk[k].v != ')':
                    if tk[k].t in ('id', 'qid') and k + 1 < len(tk) and tk[k + 1].v == ':':
                        globaux.add(tk[k].v)
                    k += 1
        globaux.add(f.ou.split('.')[0].split(':')[-1])
        for k in range(len(tk) - 1):
            if tk[k].v == 'As' and tk[k + 1].t in ('id', 'qid'):
                globaux.add(tk[k + 1].v)
        for a in fx.appels(tk):
            if a.f in ('With', 'UpdateContext', 'Navigate') and a.args:
                arg = a.args[0] if a.f != 'Navigate' else (a.args[-1] if len(a.args) >= 3 else [])
                prof = 0
                for i, t in enumerate(arg):
                    if t.v in '([{':
                        prof += 1
                    elif t.v in ')]}':
                        prof -= 1
                    elif prof == 1 and t.t in ('id', 'qid') and i + 1 < len(arg) and arg[i + 1].v == ':':
                        globaux.add(t.v)
            if a.f in ('Set', 'Collect', 'ClearCollect', 'Clear') and a.args and len(a.args[0]) == 1:
                globaux.add(a.args[0][0].v)
            if a.f in ('ClearCollect', 'Collect') and len(a.args) >= 2 and len(a.args[0]) == 1:
                srcs = [t.v for t in a.args[1] if t.t in ('id', 'qid') and t.v in sources]
                fonc = [t.v for t in a.args[1] if t.t == 'id']
                if len(set(srcs)) == 1 and 'ForAll' not in fonc and 'AddColumns' not in fonc:
                    derive.setdefault(a.args[0][0].v, set()).add(srcs[0])
    # contrôles : noms des enfants dans les YAML
    for f in fs:
        if not f.ou.startswith('App.Formulas'):
            globaux.add(f.ou.rsplit('.', 1)[0])
    res = defaultdict(list)
    for f in fs:
        tk = f.tk
        for a in fx.appels(tk):
            if a.f not in FONCTIONS_PORTEE or not a.args or len(a.args[0]) != 1:
                continue
            a0 = a.args[0][0].v
            if a0 in sources:
                srcs = {a0}
            elif a0 in derive:
                srcs = derive[a0]
            else:
                continue
            noms = set()
            for s in srcs:
                for c in cols[s]['cols']:
                    noms.add(c['affiche'])
                    noms.add(c['interne'])
            for arg in a.args[1:]:
                for i, t in enumerate(arg):
                    if t.t not in ('id', 'qid'):
                        continue
                    if i > 0 and arg[i - 1].v in ('.', '@'):
                        continue
                    if i + 1 < len(arg) and arg[i + 1].v in ('(', ':', '.') and t.t == 'id' and arg[i + 1].v != '.':
                        continue
                    if t.v in MOTS or t.v in noms:
                        continue
                    if i + 1 < len(arg) and arg[i + 1].v == '.':
                        # x.Champ : x doit être connu
                        if t.v in globaux:
                            continue
                    elif t.v in globaux:
                        continue
                    res[(a0, '/'.join(sorted(srcs)), t.v)].append(f'{f.fichier}:{a.l} {f.ou} ({a.f})')
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'portee.txt')
    with open(chemin, 'w', encoding='utf-8') as w:
        w.write('# Collections copiées d\'une source (ClearCollect/Collect)\n')
        for c, s in sorted(derive.items()):
            w.write(f'{c} <- {sorted(s)}\n')
        w.write('\n# Identifiants lus dans la portée d\'une source sans être une de ses colonnes relevées\n')
        for (a0, s, n), ou in sorted(res.items()):
            w.write(f'{a0} [{s}] : {n!r} ({len(ou)} fois) ex. {ou[0]}\n')
    print(open(chemin, encoding='utf-8').read())


if __name__ == '__main__':
    main()
