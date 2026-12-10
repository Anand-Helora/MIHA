# -*- coding: utf-8 -*-
"""Inventaire des références aux sources de données dans rounds/T25/app (en-US).
Sortie : SP/inventaire.txt (une ligne par référence : source | fonction englobante | rang d'argument | fichier:ligne | lieu)."""
import os
import sys
from collections import defaultdict, Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx

STUDIO_INUTILISEES = ["Utilisateursd'Office365", 'Office365Outlook', 'GroupesOffice365', 'Interne', 'Helora_BU',
                      'T_Import_PwApps', 'Remarques Entretien', 'HEL-BioTech', 'HEL-ISE3', 'TETRIS',
                      'Helora - Disciplines et Techniques', 'Helora - Phases', 'Helora - Types de documents',
                      'Helora - Document Management System', 'Helora - Documents Indice Management',
                      'Helora - Extincteurs', 'ATLAS', 'BIM-Entretien_1']
FLUX_INUTILISES = ['Send2sharepoint', 'testNorah', 'essai', 'arez', 'EssaieFME', 'Récupérationpdf', 'HeloraDownloadFile']
AUTRES = ['Office365Users', 'Office365Groups', 'Office365Utilisateurs', 'Utilisateursd’Office365']


def main():
    fs = fx.charger()
    cols = fx.colonnes()
    site = fx.listes_site()
    sources = set(site) | set(cols) | set(STUDIO_INUTILISEES) | set(FLUX_INUTILISES) | set(AUTRES)
    refs = []
    for f in fs:
        tk = f.tk
        # pile des appels englobants
        pile = []  # (fonction, rang d'argument, profondeur)
        prof = 0
        for k, t in enumerate(tk):
            if t.t == 'op' and t.v == '(':
                fn = tk[k - 1].v if k > 0 and tk[k - 1].t in ('id', 'qid') else '(groupe)'
                pile.append([fn, 0])
            elif t.t == 'op' and t.v in '[{':
                pile.append(['{' if t.v == '{' else '[', 0])
            elif t.t == 'op' and t.v in ')]}':
                if pile:
                    pile.pop()
            elif t.t == 'op' and t.v == ',' and pile:
                pile[-1][1] += 1
            elif t.t in ('id', 'qid') and t.v in sources:
                avant = tk[k - 1] if k else None
                if avant is not None and avant.t == 'op' and avant.v == '.':
                    continue  # champ d'enregistrement, pas une source
                apres = tk[k + 1] if k + 1 < len(tk) else None
                if apres is not None and apres.t == 'op' and apres.v == ':':
                    continue  # clé d'enregistrement
                fn, rang = (pile[-1] if pile else ('(racine)', 0))
                refs.append((t.v, fn, rang, f'{f.fichier}:{t.l}', f.ou))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inventaire.txt')
    with open(out, 'w', encoding='utf-8') as w:
        w.write('# source | fonction englobante | rang d\'argument | fichier:ligne | lieu\n')
        for r in refs:
            w.write(' | '.join(str(x) for x in r) + '\n')
        w.write('\n# Totaux par source\n')
        for s, n in Counter(r[0] for r in refs).most_common():
            w.write(f'{s}: {n}\n')
        w.write('\n# Sources du relevé (22) jamais référencées\n')
        vues = {r[0] for r in refs}
        for s in cols:
            if s not in vues:
                w.write(f'{s}\n')
        w.write('\n# Sources signalées inutilisées par Studio : références trouvées\n')
        for s in STUDIO_INUTILISEES + FLUX_INUTILISES:
            w.write(f'{s}: {sum(1 for r in refs if r[0] == s)}\n')
    print(open(out, encoding='utf-8').read())


if __name__ == '__main__':
    main()
