# -*- coding: utf-8 -*-
"""Usage des colonnes Choice / Lookup / User / Boolean / Number / Text sensibles :
- Choice et Lookup lus sans .Value / .Id ;
- 'Existe?' (texte dans HEL-ISE) comparé à autre chose qu'un texte ;
- colonnes à nom ambigu (Statut, Pôle, Nature, Lot, Site…) selon la liste.
Sortie : SP/types_colonnes.txt (chaque occurrence avec fichier:ligne et le contexte)."""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx


def contexte(tk, k, av=6, ap=8):
    return fx.texte(tk[max(0, k - av):k + ap], 220)


def main():
    fs = fx.charger()
    cols = fx.colonnes()
    typ = defaultdict(set)  # nom affiché -> {(liste, type)}
    for liste, d in cols.items():
        for c in d['cols']:
            typ[c['affiche']].add((liste, c['type']))
    vise = {n for n, s in typ.items() if any(t in ('Choice', 'Lookup', 'LookupMulti', 'User', 'UserMulti') for _, t in s)}
    lignes = []
    for f in fs:
        tk = f.tk
        for k, t in enumerate(tk):
            if t.t not in ('id', 'qid') or t.v not in vise:
                continue
            suiv = tk[k + 1].v if k + 1 < len(tk) else ''
            prec = tk[k - 1].v if k > 0 else ''
            if suiv == '(':
                continue
            etat = 'lu avec .' + tk[k + 2].v if suiv == '.' and k + 2 < len(tk) else ('clé d\'écriture' if suiv == ':' else 'SANS .Value')
            lignes.append((t.v, sorted(typ[t.v]), etat, f'{f.fichier}:{t.l}', f.ou, contexte(tk, k)))
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'types_colonnes.txt')
    with open(chemin, 'w', encoding='utf-8') as w:
        w.write('# Colonnes Choice / Lookup / Person : chaque usage (SANS .Value = à examiner)\n')
        for l in sorted(lignes, key=lambda x: (x[2] != 'SANS .Value', x[0])):
            w.write(f'{l[2]} | {l[0]} {l[1]} | {l[3]} | {l[4]} | {l[5]}\n')
        w.write('\n# Usages de \'Existe?\' (HEL-ISE field_7, Text)\n')
        for f in fs:
            for k, t in enumerate(f.tk):
                if t.t == 'qid' and t.v in ('Existe?',):
                    w.write(f'{f.fichier}:{t.l} | {f.ou} | {contexte(f.tk, k, 4, 6)}\n')
    print(open(chemin, encoding='utf-8').read())


if __name__ == '__main__':
    main()
