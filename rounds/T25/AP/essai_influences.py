#!/usr/bin/env python3
"""T25 AP (tour 2) : COORD-1. Évalue en Python les formules proposées (CONFRONTATION.md, A-8) pour le panneau de droite de
Scr_Influences, avec la copie de LargeurTexte (largeur.py). Vérifie : (1) famille courte = rendu actuel à l'identique
(48, 202, 228, 272, 34, padding 5) ; (2) famille AM (textes lus sur la capture rounds/A_FAIRE/2026-12-10_influences_panneau_coupe.png)
= titre sur 2 lignes sans recouvrement, 6 lignes de 2 lignes visibles sans barre de défilement."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from largeur import largeur

def panneau(titre, libelles):
    n = max(1, math.ceil(largeur(titre, 15, True) / 375))
    h_t = 48 if n <= 1 else 10 + 27 * n
    y_s = 152 + h_t + 2
    y_g = y_s + 26
    h_g = 500 - y_g
    m = max(math.ceil(largeur(t, 11) / 211) for t in libelles)
    rang = 34 if m <= 1 else max(40, min(48, h_g // max(1, len(libelles))))
    barre = len(libelles) * rang > h_g
    pad = 5 if rang <= 34 else 1
    textes = []
    for t in libelles:
        w = largeur(t, 11)
        c = t[:math.floor(len(t) * 400 / w)]
        textes.append(t if w <= 422 else c[:len(c) - len(c.split(' ')[-1])].strip() + '…')
    return dict(lignes_titre=n, hauteur_titre=h_t, y_sous_titre=y_s, y_galerie=y_g, hauteur_galerie=h_g, rang=rang, barre=barre,
                padding=pad, textes=textes)

ok = True
court = panneau('AA · Température ambiante', ['Frigorifique', 'Très froid', 'Froid', 'Tempéré', 'Chaud', 'Très chaud', 'Extérieur', 'Autre'])
print('famille courte (libellés d\'essai, 1 ligne) :', {k: v for k, v in court.items() if k != 'textes'})
ok &= (court['hauteur_titre'], court['y_sous_titre'], court['y_galerie'], court['hauteur_galerie'], court['rang'], court['padding'], court['barre']) == (48, 202, 228, 272, 34, 5, False)
AM1 = 'Absence de présence nuisible des courants vagabonds, des radiations électromagnétiques, des rayonnements ionisants ou'  # début lu sur la capture, fin non lisible
am = panneau('AM · Courant vagabonds, induits, électrostatiques',
             [AM1, 'Présence nuisible de courants vagabonds', 'Présence nuisible de radiations électromagnétiques',
              'Présence nuisible de rayonnements ionisants', 'Influences électrostatiques nuisibles', 'Présence nuisible de courants induits'])
print('famille AM :', {k: v for k, v in am.items() if k != 'textes'})
print('AM1 affiché :', am['textes'][0])
ok &= am['lignes_titre'] == 2 and am['y_sous_titre'] >= 152 + 5 + 2 * 27 and not am['barre'] and am['rang'] >= 40
print('COORD-1 :', 'OK' if ok else 'KO')
sys.exit(0 if ok else 1)
