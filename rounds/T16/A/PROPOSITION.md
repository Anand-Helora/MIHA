# T16, table A : palette « Historique du local », page Scr_Historique et fiche A4 Scr_HistA4

Livrables : `t16_a.py` (module), `essai_a.py` (essai, « Résultat : OK »), `rendu_a.py` (maquettes), et les maquettes
`maquette_1_local_palettes.png`, `maquette_2_palette_cas.png`, `maquette_3_historique.png`, `maquette_4_fiche_a4.png` et
`icones_t16.png` (avec leur SVG). Les maquettes sont en thème sombre et utilisent les 14 lignes de test de CHJ/A/N00/001
(`rounds/T15/A/historique_001.json`). La fiche A4 garde ses couleurs fixes.

## 1. Choix en bref

1. L'onglet « Journal · n » disparaît. « Fiche · n sur m renseignés » devient un titre simple, au même endroit et au même corps
   (332, 150, 214 × 38, taille 11). Il passe en semi-gras couleur Encre et reçoit le rôle Heading2.
2. « Réécrire le journal (n) » reste à sa place (760, 150, 230 × 38), avec la même formule et la même condition de visibilité.
3. Dans la colonne de droite, le plan perd 40 px de hauteur et les trois palettes mesurent 96 px, séparées de 8 px. Le dessin
   est copié de la palette Éléments : l'essai vérifie que toutes les autres propriétés sont identiques.
4. Le résumé de la palette donne le nombre de changements, la date du dernier et son auteur, puis le contexte du dernier
   changement : la demande Heloise s'il y en a une, sinon le motif.
5. `colHist` est enrichie une seule fois, avec une formule identique dans les trois copies. Elle contient 22 colonnes, est
   triée du plus récent au plus ancien et ne lit rien de plus dans SharePoint.
6. Scr_Historique reprend le gabarit de Scr_Elements : même en-tête, même rail, même bouton « Local 001 », même bandeau de
   résumé, même liste à gauche (les rubriques au lieu des disciplines) et « Imprimer » à la place de « Listing A4 ».
7. Scr_HistA4 reprend Scr_FicheInfl (feuille blanche, identification sur 2 × 4 cases, pied avec sources et visa) et la
   pagination de Scr_Bordereau (15 lignes par page). Elle imprime exactement la vue filtrée de l'écran (`colHistVue`).
8. Au passage, deux défauts sont corrigés :
   - la valeur « Avant » ne coupe plus les valeurs courtes ;
   - la lecture d'étage de Scr_Local avait un IfError dont les deux branches rendaient des types différents (le même défaut
     que celui corrigé par T15 sur Scr_Etage).

## 2. Scr_Local

### 2.1 Contrôles supprimés
- Supprimés : `loc_btnVueFiche`, `loc_rectOnglet`, `loc_lblVueJournal`, `loc_btnVueJournal`, `loc_lblHistVide`, et
  `loc_galHist` avec ses quatre enfants (`loc_rectHSep`, `loc_lblHQuand`, `loc_lblHQuoi`, `loc_lblHPourquoi`). Cela fait
  10 contrôles en moins et 6 de plus (la palette) : Scr_Local passe de 151 à 147 contrôles.
- La variable `locVue` disparaît de l'appli. Ses deux affectations à « fiche » (OnVisible et `loc_btnAction`) sont retirées.
  `loc_galFiche` perd sa propriété `Visible` : la galerie est toujours visible.
- `loc_lblNote` perd sa branche « journal ». Son texte devient `If(locEdit, "Bascule en pointillés…", "« à compléter » : vide
  dans HEL-ISE · cadenas : figé")`.
- Le séparateur `loc_rectVueSep` (y 190) reste. Le titre et la grille de la fiche ne bougent pas.

### 2.2 Colonne de droite : géométrie exacte (x, y, w, h)

| Élément | Avant | Après |
|---|---|---|
| Colonne `loc_rectDroite` | 1016, 144, 334, 608 | inchangée |
| Titre du plan `loc_lblPlanT` | 1032, 156, 302, 22 | inchangé |
| Indice `loc_lblPlanS` | 1032, 178, 302, 20 | inchangé |
| Plan `loc_imgPlan` | 1032, 202, 302, 232 | **1032, 202, 302, 192** |
| Lien `loc_lblPlanOuvrir` | 1032, 438, 160, 24 | **1032, 398, 160, 24** |
| Séparateur `loc_rectSepD` | 1032, 484, 302, 1 | **1032, 428, 302, 1** |
| Palette Influences (fond et bouton) | 1032, 500, 302, 116 | **1032, 440, 302, 96** |
| Palette Éléments (fond et bouton) | 1032, 628, 302, 116 | **1032, 544, 302, 96** |
| Palette Historique (fond et bouton) | absente | **1032, 648, 302, 96** (fin à 744, comme avant) |

Les éléments d'une palette sont placés par rapport au haut Y de son cadre :

| Élément | Position |
|---|---|
| Icône | 1048, Y + 12, 28 × 28 |
| Titre | 1090, Y + 8, 200 × 26, taille 13 semi-gras |
| Résumé | 1090, Y + 34, 220 × 56, taille 11, aligné en haut, trois lignes au plus |
| Chevron | 1308, Y + 40, 16 × 16 |

- Le lien du plan reste à 4 px sous l'image, comme avant.
- Un plan A3 paysage affiché sur 302 px de large mesure environ 214 px de haut. Avec 192 px, il est réduit d'environ 10 %
  seulement.
- La hauteur libérée est de 3 × 116 + 12 = 360 px pour 3 × 96 + 2 × 8 = 304 px. Le reste est pris au plan (40 px) et aux
  marges entre le lien, le séparateur et la première palette.

### 2.3 Palette « Historique du local »
- **Contrôles** : `loc_fondTHist`, `loc_imgTHist`, `loc_lblTHist`, `loc_lblNHist`, `loc_imgCHist` et `loc_btnTHist`. Ce sont
  des copies textuelles du bloc Éléments, placées après lui.
- **Icône** : `Ico2C("x_historique", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)`. C'est une horloge avec sa
  flèche de retour (le trait), et l'aiguille est le détail chaud. La grille est de 24 px avec un trait de 1,5, comme dans
  `rounds/T13/A/icones.md`.
- **Clic** : `Set(gHistRub, ""); Set(gHistSrc, ""); Set(gHistAn, ""); Navigate(Scr_Historique, ScreenTransition.None)`. Chaque
  ouverture depuis la fiche repart donc sans filtre.
- **Désactivation** : `If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)`. Contrairement aux deux autres palettes, elle ne
  dépend pas de `gLocalID` : l'historique d'un local sorti de HEL-ISE reste consultable, et c'est justement là qu'il sert.
- **Couleur du résumé** : Chaud si le journal ou Heloise n'a pas été lu (hors lecture en cours), Encre2 sinon. C'est la même
  règle que la palette Influences, qui passe en Chaud pour les valeurs hors norme.
- **Libellé accessible** : « Historique du local : » suivi du résumé, puis « . Ouvrir la frise ».

### 2.4 Texte exact du résumé (`loc_lblNHist.Text`)
```
With({jl: gJourCle = gCleLocal, hl: gHelCle = gCleLocal, n: CountRows(colHist), d: First(colHist)},
 If(!jl && !hl, If(IsBlank(gCharge), "Historique non lu : rouvrez la fiche du local pour réessayer", "Lecture de l'historique…"),
  With({x: If(!jl, "incomplet : journal MIHA non lu", !hl, "incomplet : Heloise V2 non lu", "")},
   If(n = 0, "Aucun changement enregistré" & Char(10) & Coalesce(x, "journal MIHA et Heloise V2"),
    n & If(n > 1, " changements, dernier le", " changement, le") & Char(10) & d.Jour & " par " & d.Qui & Char(10) & Coalesce(x, d.Contexte)))))
```

| Cas | Texte affiché (retours à la ligne explicites) | Couleur |
|---|---|---|
| Normal (données de test) | 14 changements, dernier le / 18/11/2026 par Anand Reckem / Demande Heloise 0102 | Encre2 |
| Un seul changement | 1 changement, le / 14/03/2023 par Anand Reckem / Relevé sur place | Encre2 |
| Aucun changement | Aucun changement enregistré / journal MIHA et Heloise V2 | Encre2 |
| Lecture en cours | Lecture de l'historique… | Encre2 |
| Journal non lu (journal et Heloise) | Historique non lu : rouvrez la fiche du local pour réessayer | Chaud |
| Lecture incomplète (Heloise non lu) | 14 changements, dernier le / 18/11/2026 par Anand Reckem / incomplet : Heloise V2 non lu | Chaud |
| Lecture incomplète, rien trouvé | Aucun changement enregistré / incomplet : journal MIHA non lu | Chaud |

- **Comment l'état de lecture est connu** : on lit les clés `gJourCle` et `gHelCle`, déjà posées par T14. Elles ne valent
  `gCleLocal` que si la lecture a réussi.
- **« Rouvrez la fiche »** : il n'y a pas de bouton Actualiser visible sur Scr_Local. En cas d'échec, `gFicheCle` reste vide,
  donc la fiche sera relue à la prochaine ouverture (ou par un clic sur le local dans la liste de gauche).
- **Mesures** : l'essai vérifie que chaque cas tient en trois lignes de 215 px, avec l'estimation `LargeurTexte`.
- **Le contexte** est la colonne `Contexte` du dernier changement. On prend le premier cas qui s'applique :
  1. « Demande Heloise 0102 » si la ligne porte une demande (Heloise V2, ou « M… » pour un changement d'utilisation) ;
  2. sinon la catégorie du motif (« Relevé sur place », « Correction d'une erreur », etc.) ;
  3. pour « Autre », la précision saisie ;
  4. sans motif, l'origine.

  Le texte est limité à 36 caractères.

### 2.5 Pourquoi le contexte du dernier changement plutôt que le projet du local
1. Le projet du local est déjà affiché sur la fiche (rubrique Projet, « Projet · N° FM »), à 400 px à gauche de la palette. Le
   répéter n'apprend rien.
2. Le journal n'a pas de colonne Projet. Accoler le projet **actuel** du local à un changement de 2023 inventerait un lien qui
   n'est écrit nulle part.
3. Le résumé décrit alors complètement le dernier changement : combien, quand, qui et pourquoi.

Le projet du local reste visible à deux endroits : le bandeau de Scr_Historique (« Projet du local · N° FM ») et
l'identification de la fiche A4. **Question pour Anand** : faut-il ajouter une colonne Projet à « MIHA - Journal des locaux »
(une modification de liste, donc avec son accord), pour enregistrer le projet au moment de chaque changement ? La palette
pourrait alors l'afficher en troisième ligne.

## 3. Données : `colHist` enrichie une seule fois
Le texte `HIST_ANCIEN` est remplacé par `HIST_NOUVEAU` dans les **trois** copies : OnVisible, `loc_btnExtra` et `loc_btnVoir`
(`rep(…, 3)`). La construction reste à la même place, après la fiche, les influences et `colInflAff`, et en dehors du
`Concurrent`.

```
ClearCollect(colHistBrut, ForAll(colJournal As j, With({f: LookUp(colFiche, lib = j.Champ && typ <> "titre"), a: …, b: …, m: …}, {…})));
Collect(colHistBrut, ForAll(Filter(colHelDet, !StartsWith(ID_Request, "M")) As h, With({dn: …, ds: …}, With({a: …, b: …, c: …}, {…}))));
ClearCollect(colHist, SortByColumns(colHistBrut, "Tri", SortOrder.Descending)); Clear(colHistBrut)
```

| Colonne | Journal MIHA | Heloise V2 |
|---|---|---|
| Id | « J » & ID | « H » & ID |
| Tri | Créé | Créé |
| Jour, An | dd/mm/yyyy, yyyy | idem |
| Heure | hh:mm | vide |
| Quand | dd/mm/yyyy hh:mm | dd/mm/yyyy |
| Qui | Créé par | Créé par |
| Source | MIHA | Heloise V2 |
| Sous | « hh:mm · MIHA » | « Heloise V2 » |
| Champ | Champ | Nom et service, Service ou Nom du local (ce qui change) |
| Rubrique | « Influences externes » si Champ commence par « Influence » ; sinon `lib → rub` via `colFiche`, puis libellé de la rubrique ; sinon « Autre » | Nom et service Heloise |
| Avant, Apres | Coalesce(…, "vide") | ce qui change, ou « vide » |
| Origine, Motif, Demande, Lot | colonnes du journal | vide, vide, ID_Request, vide |
| Ref | « demande … », sinon « lot … » | « demande … » |
| Pourquoi | règle T15 : origine écrite seulement pour « Changement d'utilisation », puis motif, puis « · demande … » | « Demande Heloise … (V2) » |
| Contexte | voir 2.4 | « Demande Heloise … » |
| Quoi | Champ : Avant → Après | idem |
| Fin | false | false |

- **Aucun LookUp par ligne de galerie** :
  - les deux `LookUp(colFiche, …)` (39 lignes) se font à la préparation, une fois par ligne du journal ;
  - les galeries de Scr_Historique et de Scr_HistA4 n'utilisent que `ThisItem` (l'essai interdit LookUp, Filter, CountIf,
    Text, LargeurTexte, Ico2C… dans leurs enfants) ;
  - seule exception, comme en T15 : l'image du point de la frise, une concaténation avec `gPal`.
- **Avant tronqué (défaut T15) corrigé** :
  - la largeur `AvantW` est calculée par `AVANT_W`, à l'ouverture de la page et à chaque changement de filtre, pas à
    l'ouverture de la fiche : `wa = RoundUp(LargeurTexte(Avant, 11, false) × 1,08) + 12` ;
  - une valeur qui tient dans 72 px garde toujours sa largeur entière (« Non » : 39 px, au lieu de 27 px moins la marge droite
    du Label en T15) ;
  - au-delà, Avant cède la place à Après, sans descendre sous 120 px ;
  - les Labels Avant et Après ont `PaddingRight = 0` ;
  - sur la fiche A4, Avant et Après ont 200 px avec retour à la ligne : rien n'y est coupé.
- **Rubriques** : la table nommée `HistRubriques` donne l'ordre de la liste. Elle contient Toutes les rubriques, Identité,
  Dimensions, Usage, Technique, Sécurité, Projet, Influences externes, « Nom, service Heloise » (libellé court de « Nom et
  service Heloise ») et Autre. Seules les rubriques présentes sont affichées.

## 4. Scr_Historique (125 contrôles, dont 72 pour l'en-tête, le rail, l'état et le voile, comme sur Scr_Elements)

### 4.1 Maquette texte (1 366 × 768, voir `maquette_3_historique.png`)

```
[en-tête] MIHA | Locaux ⊢ Pôle ⊢ Jolimont ⊢ Bloc A · N00 ⊢ Local 001 ⊢ Historique        [Aller à…] [Thème]
[rail 56]
 (← Local 001)  Historique du local 001                                                         [▤ Imprimer]
                CHJ/A/N00/001 · test · journal MIHA et demandes Heloise V2, lecture seule
 ───────────────────────────────────────────────────────────────────────────────────────────────────────────
 | Changements               | Premier · dernier        | Auteur              | Projet du local · N° FM       |
 | 14 (12 MIHA, 2 Heloise V2)| 14/03/2023 · 18/11/2026  | Anand Reckem        | 000001                        |
 [◷ Toutes les rubriques 14]  Source [Toutes · 14] MIHA · 12  Heloise V2 · 2   Année [Tout · 14] 2026 · 2  2025 · 3 …
 [▭ Dimensions          3 ]   Date        Champ · rubrique     Avant → après · motif ou origine        Par · demande ou lot
 [⌸ Usage               3 ]   o 18/11/2026 Nom et service       ~~Dégagement · Circulations~~ → test · test   Anand Reckem
 [≋ Technique           1 ]   | Heloise V2 Nom et service Heloise Demande Heloise 0102 (V2)                  demande 0102
 [◇ Sécurité            3 ]   o 17/03/2026 RX                   ~~Non~~ → Oui                                Anand Reckem
 [◫ Influences externes 2 ]   | 10:06 · MIHA Sécurité          Relevé sur place : passage du mobile…   lot 20260317-100600-171
 [⇄ Nom, service Heloise 2]   o …  (du plus récent au plus ancien, 64 px par ligne, fil arrêté au dernier point)
```

### 4.2 Géométrie (x, y, w, h)

| Élément | Position |
|---|---|
| Retour `his_btnLocal` | 72, 72, largeur du texte + 54, 40 (identique à `ele_btnLocal`, vérifié) |
| Titre `his_lblTitre` | à droite du retour, y 62, 560 × 36, taille 21, rôle Heading1 |
| Sous-titre `his_lblSous` | y 98, 860 × 22 ; en Chaud si une lecture a échoué ; il ajoute « · n changements affichés sur m » quand un filtre est actif |
| Imprimer `his_btnImprimer` | 1178, 74, 156, 40, icône `x_imprimer` (même place que « Listing A4 ») ; masqué si la vue est vide |
| Résumé `his_galSyn` | 72, 140, 1278, 60 : quatre cases de 319 px, libellé taille 10, valeur taille 13 semi-gras, séparateurs verticaux |
| Rubriques `his_galRub` | 72, 212, 196, n × 40 : icône `Ico2C`, libellé, compte, barre de part de 3 px (Chaud si choisie, Barre sinon), fond Actif si choisie |
| Source : libellé | 284, 212 |
| Source : galerie `his_galSrc` | 340, 212, 336 × 36, trois puces de 112 px |
| Année : libellé | 696, 212 |
| Année : galerie `his_galAn` | 748, 212, 602 × 36, puces de 80 px (Tout, puis années présentes, de la plus récente à la plus ancienne) |
| En-têtes de colonnes | y 256, h 24, taille 10 semi-gras Encre2 |
| Frise `his_galFrise` | 284, 282, 1066 × 470, ligne de 64 px |

Dans une ligne de la frise, les positions sont relatives à la galerie :
- fil à x 19, point à (14, 7) ;
- date à 36 (96 px) : le jour en semi-gras, puis « hh:mm · MIHA » ou « Heloise V2 » ;
- champ à 140 (220 px), puis la rubrique ;
- Avant barré, flèche, Après en gras, à partir de 372 (400 px) ;
- motif en italique sur deux lignes à 372, y 26 (400 × 34) ;
- auteur puis demande ou lot à 784 (256 px), alignés à droite.

Une puce choisie a un fond Actif, un texte AccentTexte semi-gras et un trait chaud de 3 px dessous : c'est le même langage que
les disciplines de Scr_Elements.

### 4.3 Filtres et vue
- Les trois filtres sont la rubrique, la source (MIHA, Heloise V2) et l'année. Ils sont gardés dans `gHistRub`, `gHistSrc` et
  `gHistAn`, et une valeur vide veut dire « tout ». Ce sont des variables globales parce que la fiche A4 doit imprimer la même
  vue ; la palette les remet à vide.
- La vue est préparée une fois (au OnVisible et à chaque clic de filtre), par une seule formule `VUE` :
  ```
  ClearCollect(colHistVue, AddColumns(Filter(colHist, <rubrique> && <source> && <année>), AvantW, <AVANT_W>));
  If(!IsEmpty(colHistVue), Patch(colHistVue, Last(colHistVue), {Fin: true}))
  ```
- La colonne `Fin` arrête le fil au dernier point de la vue filtrée.
- Pour la période, j'ai choisi l'année plutôt que deux dates à saisir. Elle se choisit en un clic et suffit pour un historique
  de moins de 60 lignes.
- **Vide** :
  - « Aucun changement enregistré pour ce local » ;
  - ou « Historique non lu », avec la consigne de revenir à la fiche ;
  - ou « Aucun changement ne correspond aux filtres », avec les filtres en clair et le lien « Retirer les filtres ».

### 4.4 Ce qui est repris tel quel de Scr_Elements
- L'en-tête (marque, fil d'Ariane avec « Local 001 » puis « Historique », « Aller à », thème), le rail, le message d'état et le
  voile de chargement.
- L'essai compare 629 propriétés de l'en-tête et du rail de Scr_Elements à celles de Scr_Historique, après le changement de
  préfixe. Seul le dernier élément du fil (« Historique ») diffère.
- Le seul point d'entrée est la palette, comme pour Scr_Elements : aucune entrée par le rail ni par la recherche.

## 5. Scr_HistA4 (61 contrôles, sans voile de chargement comme les deux autres fiches)

### 5.1 Maquette texte (voir `maquette_4_fiche_a4.png`)

```
[barre masquée à l'impression]  ← Historique   Imprimer en A4 paysage…   (‹ Page n / N › si plus de 15 lignes)   [Imprimer]
HELORA · MIHA · HISTORIQUE DU LOCAL                                               Édité le jj/mm/aaaa à hh:mm
Historique du local CHJ/A/N00/001                                                              par (utilisateur)
Journal MIHA et demandes Heloise V2 · 14 changements du 14/03/2023 au 18/11/2026 · sans filtre          Page 1 / 1
═══════════════════════════════════════════════════════════════════════════════════════════════════════════
Site                  Adresse                Bloc · niveau            Local
Service               Type de local          Projet · N° FM           Auteurs
───────────────────────────────────────────────────────────────────────────────────────────────────────────
| Date | Rubrique | Champ | Avant | Après | Par | Motif · origine | Demande · lot |   (bandeau Encre, texte blanc)
  15 lignes de 28 px, deux lignes de texte au plus par case, Avant barré (sauf « vide »), Après en gras
Valeur barrée : valeur avant le changement ; en gras : valeur après. Heloise V2 : … (date sans heure).
───────────────────────────────────────────────────────────────────────────────────────────────────────────
Sources : listes SharePoint « MIHA - Journal des locaux » et « Heloise - Room Change Request Details »…   Visa : ……
```

### 5.2 Géométrie et règles

| Élément | Position |
|---|---|
| Marque | y 54 |
| Titre | y 74, taille 18 |
| Résumé de la vue | y 106, 940 × 20 : nombre affiché, « sur m » si filtré, du premier au dernier, filtres en clair |
| Édition | 1000, 56, 326 × 72 |
| Trait | y 132 |
| Identification | x 40 + 322·i, y 142 et 188 |
| Trait | y 236 |
| En-tête du tableau | 40, 250, 1286 × 28 |
| Lignes | y 278, 15 × 28 (fin à 698) |
| Légende | y 704 |
| Pied | trait à 730, sources et visa à 734 |

- **Colonnes (x, largeur)** : Date 40, 112 ; Rubrique 152, 100 ; Champ 252, 140 ; Avant 392, 200 ; Après 592, 200 ; Par 792, 120 ;
  Motif · origine 912, 284 (taille 9) ; Demande · lot 1196, 130 (taille 9). Le total fait 1 286 px.
- **Filtrée comme à l'écran** : `Items = LastN(FirstN(colHistVue, locPage * 15), …)`, ce qui est la pagination de Scr_Bordereau.
  Avec moins de 60 lignes, cela fait au plus 4 pages, imprimées une par une comme le bordereau.
- **Impression** : `UpdateContext({locImpr: true}); Print()`. Le minuteur de 4 s fait réapparaître la barre, et le fond est
  blanc.
- **Identification** : Site, Adresse, Bloc · niveau, Local et Service reprennent les formules de Scr_FicheInfl. On y ajoute
  Type de local, Projet · N° FM et les auteurs de la vue.
- **Pied** : Scr_FicheInfl et Scr_Bordereau n'ont pas la signature « Anand Reckem - BIM Support », mais une ligne de sources et
  un visa. J'ai suivi ce modèle. Si Anand veut sa signature sur les trois fiches, c'est une ligne par fiche.

## 6. App.Formulas (`formules(en)`)
- **Deux icônes ajoutées à `Icones2C`**, après `cadenas` :
  - `x_historique` (horloge) ;
  - `x_heloise` (échange : l'aller dans le trait, le retour en accent ; c'est l'icône « demande » du rail en deux couleurs).

  `Icones2C` passe à 11 lignes. Elle est distincte d'`Emblemes`, donc aucun nœud n'apparaît sur la page de garde.
- **Table nommée `HistRubriques`** : {k, t, ico}, 10 lignes.
- **Noms libres** : l'essai vérifie qu'aucun nouveau nom n'existe déjà (`colHistBrut`, `colHistVue`, `gHistRub`, `gHistSrc`,
  `gHistAn`, `HistRubriques`, `x_historique`, `x_heloise`). Il vérifie aussi que la conversion française (`to_fr`) passe.

## 7. Performance et invalidation
- **Lectures** : aucune lecture SharePoint nouvelle. L'essai compte, écran par écran, les listes citées : les nombres sont
  identiques à v7. Scr_Historique ne cite que l'index de recherche de l'en-tête, comme Scr_Elements.
- **Cache de la fiche** : il est intact. La branche « en mémoire depuis moins de 10 min » de l'OnVisible est identique
  caractère pour caractère, et l'essai le vérifie. Sur cette branche, `colHist` n'est pas reconstruite, comme aujourd'hui.
- **Coût ajouté à l'ouverture lente de la fiche** : il porte seulement sur la préparation de `colHist`. Pour 14 lignes, cela
  fait 28 LookUp sur les 39 lignes de `colFiche`, 14 `Split`, quelques `Text`, puis un tri. Ce n'est pas mesuré.
  `LargeurTexte`, plus coûteux, n'est calculé qu'à l'ouverture de la page.
- **Invalidation inchangée** :
  - « Réécrire le journal » appelle toujours `Select(loc_btnExtra)`, qui relit le journal et reconstruit `colHist` ;
  - Relire et Utilisation vident `gFicheCle` à leur entrée, donc la fiche est relue au retour.

  La palette et la page suivent `colHist` sans autre code.

## 8. Intégration
Dans `tools/miha_t15.py` (ou un `miha_t16.py`, à écrire par l'architecte dans v8/) :
```
en = T16.formules(F.formules(C.formules(O.formules(M.formulas()))))
y2 = bloc(T16.ecran(nom, F.ecran(nom, C.ecran(nom, types_iferror(nom, O.ecran(nom, y))))))
puis, après la boucle : for nom, y in T16.nouveaux(): écrire bloc(y)
```
- `nouveaux()` s'appelle après `M.ecrans()`, qui installe l'émission de T13 C (voile de chargement). La fonction l'installe
  elle-même si besoin.
- Elle complète en mémoire `chargement.SANS` avec Scr_HistA4, comme les autres fiches. Le fichier `chargement.py` n'est pas
  modifié.
- Collage Studio : Scr_Local (remplacé), puis Scr_Historique et Scr_HistA4 (nouveaux), puis les deux ajouts d'App.Formulas.

## 9. Essai (`python3 -B rounds/T16/A/essai_a.py`)

### 9.1 Contrôles demandés par la consigne
1. Sans T16, la régénération redonne exactement les 12 écrans de v7.
2. Le YAML des 14 écrans se charge (`yaml.safe_load`).
3. `fxcheck` et `to_fr` passent sur toutes les formules nouvelles ou modifiées et sur App.Formulas.
4. Les 1 300 noms de contrôles sont uniques dans l'appli.
5. Les branches de chaque IfError rendent le même type.
6. Les `Concurrent` sont propres : ni UpdateContext, ni double affectation.
7. Aucune ligne YAML simple ne contient « : » ni « # ».

### 9.2 Contrôles propres à T16
- Les contrôles supprimés sont absents, et plus aucun écran ne les cite.
- `locVue` n'apparaît plus nulle part.
- `colHist` est identique dans les trois copies et contient les colonnes demandées.
- L'OnVisible et les deux boutons cachés ne changent que par `colHist`, `locVue` et la correction d'IfError.
- Les propriétés modifiées de Scr_Local appartiennent à une liste fermée.
- La géométrie est exacte : écarts de 8 px, fin à 744, rien ne déborde d'une palette.
- La palette Historique a le même dessin que la palette Éléments.
- En-tête, rail et bouton retour sont identiques à Scr_Elements.
- Impression : `Print`, barre masquée, lignes tirées de `colHistVue`.
- Rien n'est calculé par ligne de galerie.
- Les points d'entrée sont ceux attendus.
- Simulation sur les 14 lignes de test :
  - 14 lignes, la plus récente au 18/11/2026 ;
  - rubriques : Dimensions 3, Usage 3, Technique 1, Sécurité 3, Influences externes 2, Nom et service Heloise 2, aucune
    « Autre » ;
  - les 7 cas du résumé tiennent en 3 lignes ;
  - aucune valeur courte coupée.

### 9.3 Correction au passage, signalée par l'essai
Dans Scr_Local, l'IfError de la lecture d'étage avait deux branches de types différents : la branche normale finissait par
`Clear(colTmp)` (une table), la branche d'erreur par `Set(gMsg, …)` (un booléen). C'est le défaut corrigé par T15 sur
Scr_Etage. La branche normale finit maintenant par `; true`, dans les trois copies : OnVisible, `loc_btnCharger` et
`loc_btnVoir`.

**Résultat : OK.**

## 10. Risques
1. **Hauteur des palettes** :
   - le résumé a trois lignes au plus de 220 px ;
   - un nom d'auteur très long (`DisplayName`) peut faire passer la deuxième ligne à la ligne, ce qui cacherait le contexte.
     L'infobulle n'existe pas sur ces Labels, mais le libellé accessible et la page donnent tout ;
   - le texte Influences, sur deux lignes, est inchangé.
2. **Plan plus petit** : 192 px au lieu de 232. Un plan en portrait perd davantage, environ 17 %. Le lien vers le PDF reste.
3. **Le contexte plutôt que le projet** : c'est une lecture d'Anand à confirmer (voir 2.5). Si c'est le projet qu'il veut, la
   troisième ligne devient `"projet " & LookUp(colFiche, k = "pid").v`, une ligne à changer.
4. **Estimation des largeurs** : `LargeurTexte` reste approchée. La marge de 8 % plus 12 px protège les valeurs courtes. Une
   valeur longue peut encore finir en « … », et l'infobulle donne alors le texte entier.
5. **Rubrique déduite du libellé** : si un libellé de la fiche change un jour (par exemple « Personnes »), les anciennes lignes
   du journal tombent dans « Autre ». Elles restent visibles et filtrables.
6. **Années** : au-delà de 7 années d'historique, les puces dépassent la largeur de la galerie (602 px). La galerie défile alors
   à l'horizontale, sans barre visible.
7. **Fraîcheur** : la règle de T14 s'applique (cache de 10 min). Un changement fait par un autre utilisateur peut apparaître
   jusqu'à 10 min plus tard.
8. **Non mesuré** : le temps de la préparation de `colHist` dans l'ouverture lente de la fiche, ni l'aperçu en Studio. Il faut
   le mesurer avec la sonde T14 (local 001 puis 002, local puis historique puis retour).
9. **Variables d'écran** : la fiche A4 réutilise `locPage`, `locPages`, `locImpr` et `locEdite`, comme Scr_Bordereau. Ce sont
   des variables de contexte, donc sans conflit entre écrans.

## 11. Corrections après la confrontation avec la table B (même jour)
1. **Icônes vides** : `IcoSvg("rapports")` (bouton Imprimer de la page) et `IcoSvg("pdf")` (fiche A4) appelaient des clés absentes
   d'`IcoTab`. Les deux boutons reçoivent l'icône `x_imprimer` (dessin de la table B), ajoutée à `Icones2C`, qui passe à 12 lignes.
   L'essai vérifie maintenant que chaque clé d'`IcoSvg` et d'`Ico2C` des écrans touchés existe.
2. **Défaut « N… » de T15** : il est corrigé sur Scr_Etage, où il est né, et plus seulement sur la nouvelle page.
   - Les 6 occurrences d'`AvantW` (3 lectures, journal et Heloise) suivent la même règle que la page : largeur estimée + 8 % + 12 px.
     Une valeur qui tient dans 72 px n'est jamais coupée.
   - `eta_lblHistAvant` reçoit `PaddingRight = 0`.
   - L'essai vérifie que rien d'autre ne change sur Scr_Etage.
3. **Pied de la fiche A4** : « lues le » affiche `gFicheQuand`, l'heure réelle de lecture du journal, au lieu de l'heure d'édition.
4. **Page Historique** : une note en Chaud signale les lignes de journal en attente (`colJournalAttente`), à 72, 628, 196 × 112
   (idée de la table B).

Après ces corrections, `essai_a.py` donne de nouveau « Résultat : OK ». Scr_Historique passe à 126 contrôles.
