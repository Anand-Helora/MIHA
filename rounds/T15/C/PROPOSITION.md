# T15 — Table C : niveaux intermédiaires (N01b, N02b) dans la coupe et sur Scr_Etage

Rôles : architect + code-reviewer. Livrables : `t15_c.py` (`formules(en)`, `ecran(nom, yaml)`), `essai_c.py`, `yaml/`
(écrans changés, pour relecture). `python3 rounds/T15/C/essai_c.py` → **OK**.

## Cause
`colBU` = liste « Helora - Business Units » (miha_t12, chargement au démarrage) : une ligne par Pôle / Site / Bloc / Etage.
Pour CHJ bloc N : N00, N01, N01b, N02, N02b, N03, N04, S-1, S-2. `BlocsDe` ne gardait que `RangMin` / `RangMax`
(RoundDown : N01b → 1) et **toutes** les listes refaisaient les niveaux par `Sequence(RangMin..RangMax)` + `CodeEtage`,
qui ne sait écrire que des codes entiers. Les « b » étaient donc perdus dès `gBlocs`, pas seulement à l'affichage.
La coupe allumait en plus N01 quand N01b était choisi (`RoundDown(RangEtage(gNav.Etage), 0) = ThisItem.Rang`).

## Correctif (architecte)
**App.Formulas** (2 lignes changées, rien d'autre)
- `TBloc := Type({Bloc, RangMin, RangMax, Niveaux: Text})`.
- `BlocsDe` : `Niveaux: Concat(Sort(Distinct(m, Etage), RangEtage(Value), SortOrder.Descending), Value, "|")`
  → « N04|N03|N02b|N02|N01b|N01|N00|S-1|S-2 ». Calculé une fois par site (gBlocs n'est recalculé que si la clé change,
  T14 B3). `RangMin` / `RangMax` inchangés : GeoCoupe, CoupeSvg, silhouettes, `Cible`, `EtenduTexte` ne bougent pas.

**Scr_Coupe, grille** — choix : **demi-cases**, pas de rangée insérée.
- Une rangée par niveau entier, comme avant : tous les blocs gardent la même grille, l'image SVG de la coupe (dessinée par
  niveau entier) reste alignée, `GeoCoupe` est intacte. Insérer une rangée « N01b » aurait décalé tous les autres blocs ou
  obligé à refaire la géométrie et le SVG.
- Quand un bloc a un niveau « b » au-dessus d'un niveau entier, la case est coupée : **moitié haute N01b, moitié basse
  N01** (le niveau intermédiaire est physiquement au-dessus). Lecture immédiate : « il y a un niveau de plus ici ».
- `cou_galTours.Items` reçoit `nv` (« |N04|…|S-2| ») et `mi` (nombre de « b ») par bloc ; `cou_galNiv.Items` reçoit `CodeB`
  et `Mi` (un test de sous-chaîne par case, sans recherche). 2 contrôles ajoutés au modèle : `cou_btnCaseB`, `cou_lblCaseB`
  (copies exactes du style de la case, visibles seulement si `Mi`), insérés avant la case entière (tabulation haut → bas).
- Sélection : `gNav.Etage = ThisItem.Code` (resp. `CodeB`) au lieu de `RoundDown(RangEtage(gNav.Etage), 0) = ThisItem.Rang`
  dans les 8 propriétés : N01b choisi n'allume que sa demi-case, et 8 appels de RangEtage en moins par case à chaque clic.
- Étiquette : taille calculée sur la demi-hauteur ; masquée si la demi-case fait moins de 14 px (le clic reste possible).
- Libellé d'accessibilité du bloc : « 9 niveaux » (compte les « b »).

**Scr_Coupe, liste des niveaux du bloc (droite)** : elle est alignée pixel par pixel sur la grille (Y depuis `RangMax`,
`cou_rectSol` au sol) ; même découpage en demi-rangées. 5 copies « B » (`cou_btnEtageB`, `cou_rectEtageBarreB`,
`cou_lblEtageCodeB`, `cou_lblEtageHB`, `cou_lblEtageNB`), « Niveau intermédiaire » affiché si la demi-rangée ≥ 18 px,
nombre de locaux lu comme avant dans `colEtagesLus` (petite collection, même règle que la ligne entière).

**Scr_Etage, liste des niveaux à gauche** : seul `eta_galNiv.Items` change →
`ForAll(Split(r.Niveaux, "|"), {Code: Value})`. N01b est une ligne pleine (36 px) entre N01 et N02, titre
« Niveau intermédiaire » (EtageHumain existant), clic identique. Ni OnVisible, ni lectures, ni colonne de droite (table F).

Titres : `EtageHumain` donnait déjà « Niveau intermédiaire » ; il apparaît maintenant partout où N01b est choisi
(`eta_lblLieuH`, `cou_lblHumain`, infobulles, libellés d'accessibilité).

## Simulation (essai_c.py, mêmes règles que les formules, R calculé par GeoCoupe = 46 px)
```
N04  4e étage              y=110 h=46      N01b Niveau intermédiaire  y=248 h=23
N03  3e étage              y=156 h=46      N01  1er étage             y=271 h=23
N02b Niveau intermédiaire  y=202 h=23      N00  Rez-de-chaussée       y=294 h=46
N02  2e étage              y=225 h=23      S-1 / S-2                  y=340 / 386
```
Bloc témoin sans « b » (S-1..N06, données d'essai) : mêmes Y pour N04, N03, N00, S-1 ; la demi-case haute N01b commence
au Y de N01 du témoin et la demi-case basse finit au même endroit. Liste de la coupe = grille ; liste de Scr_Etage =
N04, N03, N02b, N02, N01b, N01, N00, S-1, S-2. Doublon N01b dans colBU absorbé par Distinct.

## Vérifications de l'essai
Chaîne T14 seule = v6/ à l'identique ; YAML valide ; pas de ligne simple avec « : » ; fxcheck (écrans + App.Formulas) ;
to_fr des formules changées et d'App.Formulas (forme fr de Niveaux contrôlée) ; IfError et Concurrent (rien de nouveau) ;
périmètre : App.Formulas = TBloc + BlocsDe, Scr_Etage = `eta_galNiv.Items` seul, Scr_Coupe = grille + liste du bloc
(7 contrôles ajoutés), autres écrans identiques ; dans les galeries touchées : ni RangEtage, ni Filter / Sort / ForAll /
Split par case, LookUp seulement sur colEtagesLus.

## Revue (code-reviewer) — points à connaître
- **Performance** : par case de la grille, 2 contrôles de plus (masqués sauf sur les cases coupées ; Jolimont ≈ 23 blocs
  × 9 rangées) mais 8 appels de RangEtage en moins à chaque changement de gNav. À confirmer en aperçu (clic d'une case).
- **Comportement changé, à valider par Anand** : la liste de gauche de Scr_Etage montre désormais les niveaux **réellement
  encodés** dans HEL-ISE (avant : toute la plage RangMin..RangMax, un trou éventuel apparaissait comme niveau vide). La
  grille et la liste de la coupe gardent la plage (alignement).
- Casse : le test « b » de la grille est insensible à la casse (`in`), le code produit est « N01b » (forme de
  `EtageSaisi` et de HEL-ISE). Un « N01B » saisi en majuscules dans les Business Units s'afficherait N01b dans la coupe
  mais N01B à gauche ; à signaler si cela existe.
- Demi-case sous 14 px (sites à plus de ~30 niveaux) : code masqué, case cliquable, libellé d'accessibilité complet.
- Non traité (hors demande) : `Cible` (« Aller à » N03b) accepte un « b » non encodé dans le bloc (plage seulement) ;
  correction simple possible : tester `"|" & e & "|" in "|" & bl.Niveaux & "|"`.
- Ordre d'application avec A/B/F : aucun contrôle commun (A/B : `cou_galAcces`, zone droite de Scr_Etage ; F : lectures).
