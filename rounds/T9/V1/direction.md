# V1 « Masses » : la coupe en élévation de nuit

**L'idée.** Jolimont, la nuit : chaque bloc est une masse pleine sur une ligne de sol nette, et seul l'étage choisi est allumé, en `#5FD0CA`.

## Beau et lisible
- **Profondeur par le ton**, sans contour, dégradé ni lueur :
  - deux tons voisins alternent (`#1D3336`, `#27403F`) ;
  - les sous-sols, plus sourds, sont posés dans une terre plus sombre, limitée à l'emprise ;
  - dalles en lignes de ton de 1 px, acrotère de 2 px.
- **Deux accents** : le bloc choisi est en teal profond `#307070`, et son étage en `#5FD0CA`, à 3,1:1 contre le fond comme contre le bloc. Même règle à l'accueil, dans la tour et dans la vignette.
- **Signalétique** : lettres claires au rez, cotes N08 à S-3 à gauche.
- **Rouge rare** : une barre `#F2867D` marque les six étages « À traiter », sur le dessin et dans les listes. Le reste est en chiffres.

## Finition
- **Typographie** : Segoe UI, 28, 22, 20, 15 et 13 px.
- **États** : choisi en `#173A3C` avec un filet d'accent, survol en `#1B2F32`, focus de 2 px d'accent.
- **Une animation par écran**, jouée une fois et coupée par `gAnim` :
  - à l'accueil, les flèches de Locaux et Extincteurs se tracent ;
  - ailleurs, le bloc s'allume dans la vignette « Jolimont », qui sert de bouton de retour.
- **« Thème clair » actif**, avec un seul jeu de jetons.
- **Restes du tour 4 réglés** : vignette en masses, terre sans hachure.

## Traduction Power Apps
- **`galBlocs`** : une cellule de `Min(80; 920/CountRows(blocs))` px par bloc. Chaque cellule contient :
  - une Image `SvgMasse` (0,15 à 0,56 ko) ;
  - un Label pour la lettre ;
  - un Button transparent.
- **Ce qui varie selon le site** : les étages de chaque bloc (Business Units), son rang, l'étage choisi, les repères et les cotes, qui suivent les niveaux du site. Un site de 3 blocs donne 3 cellules plus larges.
- **Images** :
  - `SvgNav` (0,8 ko) sous deux Buttons ;
  - la vignette (3,1 ko) sous un Button ;
  - la tour, qui reprend `SvgMasse`.
- **Terre et sol** : un Rectangle et un trait.
- **Thème** : `nfTheme = If(gClair; {…}; {…})`, lu par les contrôles et les SVG.
- **Inchangé par rapport à B** : galeries, « Écrire, c'est relire » puis `Patch`, recherche, `TabIndex` 0.
