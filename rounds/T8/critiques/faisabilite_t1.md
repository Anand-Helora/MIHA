# T8 · Faisabilité Power Apps · tour 1

ECC : `architect` (chaque refus a son équivalent), `performance-optimizer` (contrôles, SVG, requêtes).

## Synthèse

| | A « Planche » | B « Ascenseur » |
|---|---|---|
| Verdict | **VETO**, 3 motifs levables | **VETO**, 2 motifs levables |
| **Faisabilité Power Apps** | **6/10** | **7/10** |
| Contrôles Accueil / Étage / Local | ~75 / ~70 / ~72 | ~55 / ~60 / ~70, plus 20 dans le composant |
| SVG accueil | 25 `BlocSvg` de 1 ko, tous animés | 25 `SvgTour` de 1,4 ko, 1 animé |
| SVG écran de travail | `RepereSvg` 1,5 ko et 5 petits | 1 `SvgTour` de 0,6 ko |
| Effort relatif | 1,3 | 1,0 |

Requêtes, identiques pour A et B :
- 3 au démarrage, en `Concurrent` ;
- aucune au choix d'un bloc (`GroupBy` sur `colExt`) ;
- 1 par étage (`StartsWith(Titre)`, délégué) ;
- 2 par écriture (relire `Modifié`, puis `Patch`).

## Motif commun : 25 blocs, pas 7

`colBU` donne les étages des 25 blocs, et tous seront dessinés.
- **A** dispose de 818 px utiles, soit 32 px par bloc au lieu de 92. « S-3 à N08 » ne tient plus.
- **B** dispose de 716 px, soit environ 26 px par tour. Les fenêtres n'apparaissent qu'au-dessus de 60 px : le dessin redevient un histogramme.

Faire défiler la vue cacherait 16 blocs.

**Correction**
- la lettre en Label, l'effectif dans l'`AccessibleLabel` ;
- pour B, une colonne de fenêtres en `<pattern>` ;
- l'échelle par `RangEtage` (`N01b` intercalé, `NA` et `TOUS` exclus) ;
- une planche à 25 blocs.

## A — VETO

**Motifs**
1. **25 blocs** : voir le motif commun.
2. **« 013 » seul depuis l'accueil** : impossible.
   - Ce numéro n'est unique que dans un étage.
   - `Numéro` n'est pas indexé, et la liste compte 57 244 lignes pour un seuil de 5 000.
   - **Correction** : accepter « 013 » quand un étage est en contexte. Sinon, saisir `A/N00/013`, traité par `StartsWith(Titre)`. Règle à ajouter au socle.
3. **« 4 locaux modifiés »** est présenté comme un chiffre de Jolimont, alors que le relevé le donne pour CHJ/A/N00. **Correction** : « au N00 du bloc A ».

**Réserves**
- **Tab list** : pas de marque par onglet. Utiliser des Buttons et un Rectangle.
- **Data Grid** : pas de style par cellule. Utiliser une galerie.
- **Survol de la façade** : impossible sur une Image. Utiliser le `HoverFill` du Button transparent.
- **Lignes `leve`** : pas d'animation sans Timer. À supprimer.
- **25 SVG animés** : `BlocSvg` statique, plus une seule Image de sélection.
- **Menu Modules** dans `cmpEntete` : il est coupé au-delà de 56 px. Le passer en conteneur d'écran.

**Décomposition**
- **Accueil**
  - galerie de blocs : Image, 3 Labels, Button ;
  - galerie « À traiter » ;
  - panneau des étages : 2 Buttons par ligne.
- **Étage et Local**
  - cartouche, avec `RepereSvg` sous un Button ;
  - `cmpCoupe` ;
  - liste en galerie ;
  - fiche en conteneur, avec relecture.
- **Passage d'écran** : `Set(gCtx; LocBU(…))`, puis `Navigate` entre deux écrans. Un écran unique à calques porterait environ 95 contrôles.

## B — VETO

**Motifs**
1. **25 blocs** : voir le motif commun.
2. **« 4 locaux modifiés · tous sites »** : la portée est inventée. Le relevé donne CHJ/A/N00, et `colModif` est filtré par site.

**Réserves**
- **Onglet « Extincteurs ■ »** : même limite de la Tab list. Utiliser des Buttons.
- **`gLieu`** double `gCtx` : garder `gCtx`.
- **`cmpAscenseur`** reprend `cmpCoupe` du socle : le renommer, pas en créer un nouveau.
- **Liste du bloc** : coupée par le cadre du composant. Étendre le composant sur la colonne de 272 px.
- **Survol de la plaque** : `HoverFill` du Button.
- **« Locaux 201 » à l'accueil** : 1 requête par étage, acceptable.
- **Alignement des étages** : faisable, `galEtages.Y = sol − rangHaut × 36`.

**Décomposition**
- **Accueil**
  - Tab list des modules ;
  - Combobox de site ;
  - `galBlocs` : Image, 2 Labels, Button ;
  - `galEtages` : Button, 3 Labels.
- **Étage et Local**
  - bande de lieu ;
  - composant ;
  - galerie de 8 contrôles ;
  - fiche et constat.

## Vérifié

- **Zones cliquables** : galeries et Buttons nommés.
- **Structure** : aucun SVG à plusieurs clics, aucun composant en galerie, aucune galerie imbriquée.
- **Animations** : jouées une fois, coupées par `gAnim`.
- **Données conformes** :
  - 172, 121, 295 sur 296 ;
  - A 35 sur 68, B 21, C 20, D 18, E 9 ;
  - EC N00 10 sur 11 ;
  - S-3 15 sur 19 ;
  - N00 4 sur 4 et 201 locaux.

Source : https://learn.microsoft.com/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-tabs-or-tabs-list
