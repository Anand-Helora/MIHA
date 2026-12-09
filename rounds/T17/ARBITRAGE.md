# T17 — Arbitrage « module Projets » (maquette) — 9 décembre 2026

Tables : A (encodage, suivi budgétaire), B (direction et Haute direction, Gantt, export), C (intégration MIHA, Power Apps,
flux Power Automate). Deux tours. Ajouts d'Anand en cours de route : Gantt (18 h 50), export Excel via Power Automate
(18 h 52), « orienté direction ».

## Décisions
1. **Icône Projets** : grue, tracé de A `M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5`, détail chaud (la charge)
   `M15 11.5h4V15h-4z`. Unanime au tour 2 (B s'y range ; son plan plié se confondait avec Locaux).
2. **Garde** : 6 nœuds de −75° à +75° par pas de 30° (A, B ; C s'y range), Projets en (943, 658), boutons 88 × 112
   inchangés, pas de coche de séparation. **Rail** : Projets à l'ordre 6, séparateur avant l'ordre 7.
3. **Carte** : une bulle par hôpital (KEN et CON séparés à Mons, LNI à Nimy, HEL hors carte en puce), taille selon
   l'indicateur choisi, cercle pointillé si aucun montant, clic = filtre, second clic = retrait. Power Apps : fond
   fixe en formule nommée (17 Ko, C) et couche vivante `CarteProjetsSvg` (~4 Ko) + boutons transparents.
4. **Règles de calcul** (B, R1 à R6) : toute somme avec sa couverture n/N ; vide ≠ 0 € ; écart et taux seulement si
   les deux montants existent **et budget > 0** → écart +5 744 718 € sur 12 projets, engagement 57,5 % sur 41,
   facturation 15,5 % sur 45 ; 000209 (budget 0 €, estimation 550 000 €) et 000249 (facturé > engagé) : « À vérifier ».
   À risque : engagé > budget (3) ; à surveiller : estimation > budget + 10 % (10).
5. **Encodage** : panneau 480 px sur la fiche (une ligne de journal par champ, motif obligatoire, « avant » relu au
   moment d'écrire) **et** saisie en série par fichier de contrôle, toutes deux P1 (69 des 70 suivis datent du 08/12 :
   on reporte un fichier entier). Début et Fin encodables, facultatifs, journalisés.
6. **File de travail** (A) : Budget à encoder 62, Jamais suivi 49, Écarts 12, Dépassements 3, À vérifier 2,
   Sans dates 82, FM provisoire 46, Tous 119. Écran d'entrée selon les droits (encodeur : file ; direction : atlas).
7. **Gantt** (B) : dates réelles seulement (37 début, 32 fin) ; 82 projets sans dates comptés, jamais dessinés ;
   Power Apps : galerie, une ligne par barre avec un petit SVG (C).
8. **Export Excel** : portées Haute direction / bassin / sélection ; 5 feuilles (Synthèse, Projets, Journal,
   Couverture, Paramètres) ; flux asynchrone `MIHA_Projets_ExportExcel` (réponse immédiate, journal des exports,
   Office Script qui remplit 9 tableaux nommés, graphiques natifs, Scope try/catch). Durées : estimations à mesurer.

## Livrable
Toile Design « MIHA · Module Projets · maquette » (privée) : atlas interactif (Main, données réelles), garde,
atlas clair, file de travail, fiche + panneau, saisie en série, pilotage, Gantt, synthèse écran et A4, export (prêt,
en cours, erreur), flux. Sources : `F/gen_main.py`, `F/a_fusion.py`, `F/png/`, `F/canvas/project/`.
Rien n'est modifié dans l'appli, rien n'est publié dans Power Apps, aucune écriture SharePoint.

## Questions pour Anand
Budget 0 € de 000209 ; seuil +10 % ; périodicité du fichier de contrôle ; origine de Début/Fin ; création de « Journal
des exports » et « Exports MIHA » ; Office Scripts sur le tenant ; périmètre des directions ; colonne « Nature » au journal.
