# -*- coding: utf-8 -*-
"""Liste chaque appel dont le premier argument est une source SharePoint (Filter, LookUp, Patch, Collect, Remove…),
avec le texte complet de l'appel. Sortie : SP/appels_sources.txt"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx


def main(maxi=100000):
    fs = fx.charger()
    cols = fx.colonnes()
    sources = set(cols) | set(fx.listes_site())
    out = []
    for f in fs:
        for a in fx.appels(f.tk):
            if not a.args:
                continue
            a0 = a.args[0]
            if len(a0) == 1 and a0[0].t in ('id', 'qid') and a0[0].v in sources:
                out.append((a0[0].v, a.f, f'{f.fichier}:{a.l}', f.ou, fx.texte(f.tk[a.i0:a.i1 + 1], maxi)))
            # ClearCollect(col, Source) : source en 2e argument
            if a.f in ('ClearCollect', 'Collect') and len(a.args) >= 2:
                a1 = a.args[1]
                if len(a1) == 1 and a1[0].t in ('id', 'qid') and a1[0].v in sources:
                    out.append((a1[0].v, a.f + '(col, source entière)', f'{f.fichier}:{a.l}', f.ou,
                                fx.texte(f.tk[a.i0:a.i1 + 1], maxi)))
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'appels_sources.txt')
    with open(chemin, 'w', encoding='utf-8') as w:
        for o in sorted(out):
            w.write(f'## {o[0]} | {o[1]} | {o[2]} | {o[3]}\n{o[4]}\n\n')
    print(len(out), 'appels ->', chemin)


if __name__ == '__main__':
    main()
