# T16, table B : palette « Historique du local », page Scr_Historique et fiche A4 Scr_HistA4

Livrables, tous dans `rounds/T16/B/` :
- `t16_b.py` expose `ecran(nom, yaml)`, `formules(en)` et `nouveaux()`. Il s'applique après t15, dans la chaîne de `tools/miha_t15.py`.
- `essai_b.py` régénère v7 en mémoire, applique t16_b et vérifie le résultat. Il finit par **Résultat : OK**.
- `maquette_b.py` produit cinq maquettes et une planche d'icônes (SVG et PNG). Le texte de ces images vient des mêmes fonctions de simulation que l'essai.

Mon angle de travail : la robustesse des données (colHist, cas Heloise, journal non lu, invalidation, cache) et la fiche A4 (lisibilité à l'impression, liste longue).

## 1. Ce qui change sur Scr_Local

### L'onglet disparaît
- Six contrôles sont supprimés : `loc_btnVueFiche`, `loc_lblVueJournal`, `loc_rectOnglet`, `loc_btnVueJournal`, `loc_galHist` (avec ses quatre enfants) et `loc_lblHistVide`.
- La variable `locVue` n'existe plus. Elle était posée par OnVisible (`UpdateContext({locEdit: false})`) et par `loc_btnAction` (`UpdateContext({locEdit: true})`).
- `loc_galFiche` perd son `Visible` : la fiche est toujours affichée.
- `loc_lblNote` perd sa branche « journal ». Son texte est maintenant `If(locEdit, "Bascule en pointillés…", "« à compléter » : vide dans HEL-ISE · cadenas : figé")`.
- `loc_lblVueFiche` devient un **titre simple**, à la même place (x 332, y 150, h 38) et avec le même texte, « Fiche · 28 sur 30 renseignés ».
  - Sa couleur est fixée à Encre, en semi-gras.
  - Sa largeur passe de 214 à 340, car la place de l'onglet est libre.
  - Il reçoit `Role = Heading2` et `Wrap = false`.
  - Le trait d'accent sous l'onglet disparaît avec `loc_rectOnglet`. Le séparateur `loc_rectVueSep` (y 190) reste, si bien que le haut de la fiche garde son dessin.
- **« Réécrire le journal (n) »** (`loc_lblRejouer`) reste à sa place (x 760, y 150, w 230). Sa formule est inchangée : `Select(loc_btnExtra)` relit la fiche et l'historique. L'essai vérifie que rien n'a bougé. La page Historique signale aussi les lignes en attente (voir §4.4).

### La colonne de droite : trois palettes
Écran de 1366 × 768. La colonne `loc_rectDroite` est à x 1016, y 144, w 334, h 608 ; elle ne change pas.

| Élément | Avant (x, y, w, h) | T16 (x, y, w, h) |
|---|---|---|
| Titre « Plan d'architecture » | 1032, 156, 302, 22 | inchangé |
| Sous-titre (indice, date) | 1032, 178, 302, 20 | inchangé |
| Plan `loc_imgPlan` | 1032, 202, 302, 232 | **1032, 202, 302, 164** |
| Lien « Ouvrir le plan (PDF) » | 1032, 438, 160, 24 | **1032, 370, 160, 24** |
| Séparateur `loc_rectSepD` | 1032, 484, 302, 1 | **1032, 406, 302, 1** |
| Palette Influences externes | 1032, 500, 302, 116 | **1032, 420, 302, 100** |
| Palette Éléments | 1032, 628, 302, 116 | **1032, 532, 302, 100** |
| Palette Historique du local (nouvelle) | (aucune) | **1032, 644, 302, 100** (fin à 744, comme avant) |

**Dessin d'une palette.** Il est identique pour les trois palettes. Les décalages sont comptés depuis le haut de la palette.

| Élément | x | décalage | w × h |
|---|---|---|---|
| Fond | 1032 | +0 | 302 × 100, bordure Bouton |
| Icône | 1048 | +18 | 28 × 28 |
| Titre | 1090 | +10 | 200 × 26, taille 13, semi-gras (avant : +14) |
| Résumé | 1090 | +36 | 220 × 64, taille 11, trois lignes (avant : +42, h 60) |
| Chevron | 1308 | +42 | 16 × 16 (avant : +50) |
| Bouton plein cadre | 1032 | +0 | 302 × 100, au premier plan |

- Les palettes restent séparées de 12 px, comme avant.
- Le plan perd 68 px de hauteur. C'est le seul prix de la troisième palette. Une miniature de plan d'étage, souvent en paysage, reste lisible à 302 × 164 en mode Fit, et le lien vers le PDF est conservé.
- Rien d'autre ne change dans le graphisme : couleurs, polices, icônes de la même famille, survol et appui.

**Les contrôles de la nouvelle palette** sont `loc_fondTHist`, `loc_imgTHist`, `loc_lblTHist`, `loc_lblNHist`, `loc_imgCHist` et `loc_btnTHist`.
- Ils sont placés après `loc_btnTElem`, et le bouton est le dernier, donc au-dessus.
- L'icône est `Ico2C("x_historique", …)` : une horloge avec une flèche de retour en trait, et les aiguilles dans l'accent chaud.
- `OnSelect` : `Set(gHistF, {Rub: "", Src: "", Per: 0}); Navigate(Scr_Historique, ScreenTransition.None)`.
- `DisplayMode` est désactivé en modification (`locEdit`), comme pour les deux autres palettes. La palette ne dépend pas de `gLocalID`, parce que l'historique se lit par le code du local.

## 2. Le résumé de la palette : texte exact

**Formule.** C'est `loc_lblNHist.Text`. Les lignes sont séparées par `Char(10)` et chaque ligne fait au plus 195 px estimés : l'étiquette fait 220 de large, avec une marge droite de 5 et un écart d'estimation de 10 %. Le nom de la personne et le contexte passent par la fonction `CoupeTexte` et finissent par « … » s'ils sont trop longs.

| Cas | Ligne 1 | Ligne 2 | Ligne 3 | Couleur |
|---|---|---|---|---|
| Journal et Heloise lus, au moins un changement | `14 changements, dernier le` | `18/11/2026 · Anand Reckem` | `demande Heloise 0102 (V2)` | Encre 2 |
| Journal lu, Heloise non lu | `12 changements, dernier le` | `17/03/2026 · Anand Reckem` | `Heloise V2 non lu` | Chaud |
| Journal non lu, Heloise lu | `2 changements, dernier le` | `18/11/2026 · Anand Reckem` | `Journal MIHA non lu` | Chaud |
| Rien de lu | `Historique non lu` | `Rouvrez le local pour relire` | | Chaud |
| Tout lu, aucun changement | `Aucun changement` | `ni dans le journal MIHA` | `ni dans Heloise V2` | Encre 2 |
| Une lecture ratée, rien dans l'autre | `Aucun changement lu` | `Heloise V2 non lu` (ou `Journal MIHA non lu`) | | Chaud |
| Nom très long | `14 changements, dernier le` | `18/11/2026 · Marie-Christi…` | `demande Heloise 0102 (V2)` | Encre 2 |

- « Lu » se juge avec les clés déjà posées par la lecture de la fiche : `gJourCle = gCleLocal` pour le journal et `gHelCle = gCleLocal` pour Heloise. Il n'y a aucune variable nouvelle.
- « Rouvrez le local » est exact. Une lecture ratée laisse `gFicheCle` vide, donc la prochaine ouverture du local (clic dans la liste de gauche, fil d'Ariane ou Aller à) relit tout.
- Le résumé tient en trois lignes. Une quatrième ligne aurait demandé une palette plus haute et un plan encore plus petit.
- Le bouton lit le même texte, lignes jointes par des virgules, dans son `AccessibleLabel`.
- `maquette_2_palette_cas.png` montre les six cas.

**Qui** : c'est le `'Créé par'.DisplayName` de la ligne la plus récente. Pour Heloise V2, c'est l'auteur de la ligne de détail.

**« Le projet ou autre » : je retiens le contexte du dernier changement, pas le projet du local.**
- Le contexte est la demande Heloise quand il y en a une : « demande Heloise M0012 » pour MIHA, « demande Heloise 0102 (V2) » pour V2.
- Sinon, c'est la catégorie du motif, c'est-à-dire la partie du motif avant « : ». Exemples : « Relevé sur place », « Mise à jour d'après plan », « Fin de travaux », « Correction d'une erreur », « Analyse des influences (RGIE) ».
- Sinon, c'est l'origine.
- Justification :
  1. Le journal n'a pas de colonne projet. Afficher le projet du local (`Project_Info`, N° FM) à côté de « dernier changement par X » laisserait croire que X a agi dans ce projet, ce que rien n'enregistre.
  2. Le projet du local est déjà visible sur la même fiche, dans la rubrique Projet. Il est repris en tête de la page Historique (case « Projet du local ») et de la fiche A4 (« Projet · N° FM »).
  3. La catégorie du motif est choisie dans une liste par l'auteur (Relire). C'est donc la meilleure réponse enregistrée à « dans quel cadre ? ».
- Si Anand veut un vrai projet par changement, il faudra une colonne « Projet » dans le journal. Cela modifierait une liste SharePoint, donc il faut son accord. Je ne le fais pas.

## 3. Les données : colHist préparée une fois, dans les trois copies

`colHist` est construite au même endroit qu'aujourd'hui, dans les trois formules de lecture de Scr_Local : OnVisible (branche « fiche non en cache »), `loc_btnExtra` et `loc_btnVoir`. Elle est construite après `colFiche` et `colInflAff`, et avant `Set(gFicheQuand, Now())`. Le texte de la préparation est identique dans les trois copies, ce que l'essai vérifie.

**Colonnes, dans cet ordre, pour les deux sources** (l'essai lit les clés des deux enregistrements dans chaque copie) :

| Colonne | Journal MIHA | Heloise V2 |
|---|---|---|
| Tri | `'Créé'` | `'Créé'` |
| Quand | jj/mm/aaaa hh:mm | jj/mm/aaaa |
| Jour, Heure | date, heure | date, "" |
| Qui | `'Créé par'.DisplayName` | idem |
| Champ | `Champ` (libellé de la fiche) | « Nom et service », « Service » ou « Nom du local » |
| Avant, Apres | valeur, « vide » si absente | seulement ce qui change (règle T15) ; les deux parties si rien ne change |
| Rubrique | voir ci-dessous | « Nom et service Heloise » |
| Source | « MIHA » | « Heloise V2 » |
| Origine, Motif | colonnes du journal | « Demande Heloise », "" |
| Demande, Lot | colonnes du journal | `ID_Request`, "" |
| Ref | « demande M0012 », sinon « lot 20240219-112000-171 » | « demande 0102 » |
| Contexte | demande, sinon catégorie du motif, sinon origine | « demande Heloise 0102 (V2) » |
| Quoi | « Champ : avant → après » (texte d'avant T16, gardé) | idem |
| Pourquoi | origine écrite seulement pour « Changement d'utilisation », sinon motif (règle T15) | « Demande Heloise (V2) » |

**Rubrique.** Elle se calcule pendant la préparation, par une recherche dans `colFiche` (39 lignes), donc jamais par ligne de galerie.
- Le libellé (« Influence AH ») ou l'origine « Influences externes » donne la rubrique **Influences externes**.
- L'origine « Changement d'utilisation » (circuit Heloise de MIHA, demandes « M… ») donne la rubrique **Nom et service Heloise**.
- Sinon, le libellé du journal est cherché dans `colFiche` : `lib` donne `rub`, puis la rubrique donne le libellé de son titre (Identité, Dimensions, Usage, Technique, Sécurité, Projet).
- Un libellé inconnu, par exemple un ancien libellé, donne **Autre**. Il est rangé, pas perdu.

**Le reste de la préparation.**
- **Ordre** : la préparation se fait dans `colHistBrut`, puis `ClearCollect(colHist, SortByColumns(colHistBrut, "Tri", SortOrder.Descending)); Clear(colHistBrut)`. `First(colHist)` est donc le dernier changement, pour la palette.
- **Heloise** : on garde le filtre actuel `!StartsWith(ID_Request, "M")`, car les demandes MIHA sont déjà dans le journal. Les valeurs vides deviennent « vide ».
- **Vue filtrée `colHistVue`.** Elle est construite par la page : à l'entrée et à chaque changement de filtre, avec une seule condition `COND` (cinq endroits, texte identique, vérifié par l'essai).
  - Elle ajoute `N` (numéro de la ligne, pour l'A4), `Fin` (fin de la frise, calculée sans `Patch` sur une recherche de ligne, donc juste même si deux lignes sont identiques) et `AvantW`.
  - Ces trois colonnes sont propres à l'affichage. Elles sont calculées hors de l'ouverture de la fiche, ce qui épargne `LargeurTexte` à chaque ouverture de local.
- **Défaut T15 corrigé : « N… » pour « Non ».**
  - Cause : `AvantW = LargeurTexte + 4`, avec la marge droite par défaut de 5 de l'étiquette. « Non » disposait de 22 px pour environ 25 px.
  - Correctif : `AvantW = RoundUp(LargeurTexte × 1,1) + 6` et marge droite mise à 0. Une valeur courte n'est **jamais** coupée : jusqu'à 152 px sur la page et 92 px sur l'étage. Seule une valeur longue cède la place à la nouvelle.
  - Le correctif est appliqué aussi à **Scr_Etage**, sur les six occurrences (trois lectures × journal et Heloise), avec `PaddingRight = 0` sur `eta_lblHistAvant`. L'essai reproduit le défaut avec l'ancienne formule et montre qu'il disparaît.

## 4. Page Scr_Historique
`maquette_3_historique.png` montre la page entière et `maquette_4_historique_filtre.png` la page avec les filtres Sécurité et MIHA.

Elle suit le modèle de Scr_Elements :
- même en-tête (marque, emblème, fil d'Ariane, « Aller à », thème), construit par `T.entete` ;
- même rail (`T.rail`), même message d'état (`statut`) et même voile de chargement ;
- même bouton de retour « Local 001 » vers la fiche (`Navigate(Scr_Local)`).

Le fil d'Ariane est : Locaux › Pôle › Site › Bloc A · N00 › Local 001 › **Historique**.

### 4.1 Géométrie

| Zone | x, y, w, h |
|---|---|
| Retour « Local 001 » | 72, 72, largeur du texte + 54, 40 |
| Titre « Historique du local 001 » (21, Heading1) | à droite du retour, y 62, 640 × 36 |
| Sous-titre « CHJ/A/N00/001 · test · journal MIHA et demandes Heloise de V2, lecture seule » | y 98, 760 × 22 |
| Bouton « Imprimer » (icône `x_imprimer`), visible si la vue n'est pas vide | 1194, 74, 156, 40 |
| Trait | 56, 128, 1310, 1 |
| Synthèse (5 cases de 255) | 72, 140, 1278, 64 |
| Filtre « Rubrique » (colonne de gauche, lignes de 30) | 72, 216 (titre) et 72, 242, 184 × n × 30 |
| « Effacer les filtres » (si un filtre est actif) | 72, sous la liste des rubriques + 8 |
| Avertissement « journal en attente » (Chaud) | 72, 600, 184, 140 |
| Filtre « Source » (3 puces de 130) | titre 268, 212 ; puces 322, 212, 390, 32 |
| Filtre « Période » (3 puces de 184) | titre 726, 212 ; puces 784, 212, 552, 32 |
| Compte « 14 changements, du plus récent au plus ancien » | 268, 250, 400, 24 |
| Avertissement « Journal MIHA non lu… » (Chaud) | 680, 250, 670, 24 |
| Frise (lignes de 60, barre de défilement) | 268, 280, 1082, 472 |

### 4.2 Une ligne de la frise
Coordonnées relatives à la ligne :

```
 o 18/11/2026  Nom et service           ~~Dégagement · Circulations~~ → test · test   Anand Reckem   demande 0102
 |             Nom et service Heloise   Demande Heloise (V2)                           Heloise V2
 o 17/03/2026  RX                       ~~Non~~ → Oui                                  Anand Reckem   lot 20260317-100600-171
 |  10:06      Sécurité                 Relevé sur place : passage du mobile de        MIHA
 |                                      radiologie vers les salles d'imagerie
```

- **Frise** (x 0 à 30) : le fil et le point en anneau de T15. Le fil s'arrête au dernier point (`Fin`).
- **Date** (x 32, w 84) : le jour en gras, l'heure en dessous pour MIHA. Heloise V2 n'a pas d'heure.
- **Champ** (x 122, w 184) : le champ en gras, la rubrique en dessous.
- **Changement** (x 312, w 400) :
  - Avant, barré sauf s'il vaut « vide », largeur `AvantW` ; puis « → » ; puis Après, en gras.
  - Dessous, le motif en italique, sur deux lignes.
- **Par** (x 720, w 130) : l'auteur, et la source en dessous.
- **Réf.** (x 856, w 204) : la demande, sinon le lot.
- Chaque texte qui peut être coupé a une info-bulle.
- Aucune recherche de collection dans les lignes : l'essai y interdit `LookUp`, `Filter`, `Count…`, `Text`, `Split`, `LargeurTexte` et d'autres.

### 4.3 Synthèse (en-tête de page, historique complet, sans filtre)

| Case | Valeur | Détail |
|---|---|---|
| Changements | 14 | 12 MIHA · 2 Heloise V2 |
| Dernier changement | 18/11/2026 | Anand Reckem · demande Heloise 0102 (V2) |
| Premier changement | 14/03/2023 | Anand Reckem |
| Auteur(s) | 1 | Anand Reckem (liste des auteurs) |
| Projet du local | Projet · N° FM de la fiche, ou « aucun » | statut du projet, ou « pas de projet lié dans HEL-ISE » |

Si rien n'a été lu, la case 1 affiche « non lu » en Chaud, avec « revenez à la fiche pour relire ».

### 4.4 Filtres et états
- **Rubrique** : Toutes, puis seulement les rubriques présentes, avec leur nombre. Les libellés sont Identité, Dimensions, Usage, Technique, Sécurité, Projet, Influences externes, « Heloise (nom, service) » et Autre.
- **Source** : Toutes, MIHA, Heloise V2.
- **Période** : Toute la période, 12 derniers mois, 3 dernières années.
- **Mémoire des filtres** :
  - Ils sont gardés dans `gHistF` = `{Rub, Src, Per}`, posé toujours en entier, pour que la fiche A4 puisse les lire.
  - Ils sont remis à zéro quand on entre depuis la palette.
  - Ils sont gardés au retour de la fiche A4.
- **Vide** :
  - « Aucun changement enregistré pour ce local » quand tout a été lu.
  - « Historique non lu » si rien n'a été lu, avec le texte « Revenez à la fiche du local : la lecture sera refaite. ».
  - « Aucun changement ne correspond aux filtres », avec « Choisissez « Toutes » ou effacez les filtres. ».
- **Lecture incomplète** : une ligne en Chaud, « Journal MIHA non lu : seules les demandes Heloise V2 sont affichées. » (ou l'inverse).
- **Journal en attente** : si `colJournalAttente` n'est pas vide, une note en Chaud dit « n changements écrits dans HEL-ISE attendent leur ligne de journal : utilisez « Réécrire le journal » sur la fiche. ». Ces changements ne sont pas encore dans l'historique, et la page le dit au lieu de le taire.

### 4.5 Points d'entrée
- L'entrée est la palette seulement. Scr_Elements n'est accessible ni par le rail ni par la recherche (vérifié : un seul `Navigate(Scr_Elements)`, celui de la palette), donc je suis le même modèle.
- Les sorties passent par le retour « Local 001 », le fil d'Ariane, « Aller à » et le rail.

## 5. Fiche A4 Scr_HistA4
`maquette_5_fiche_a4_page1.png` montre la page 1 sur 2 avec les 14 lignes réelles.

- **Modèle** : c'est celui de Scr_Bordereau. On imprime l'écran affiché, une page d'écran par impression.
  - Une barre d'outils marine est masquée à l'impression (`locImpr`). Elle porte le retour « Historique », un conseil d'impression, ‹ Page n / N › et le bouton « Imprimer » (`UpdateContext({locImpr: true}); Print()`).
  - Une minuterie de 4 s remet la barre.
  - La feuille est blanche, avec les couleurs fixes de Scr_Bordereau, lisibles quel que soit le thème. L'essai vérifie qu'aucune couleur de thème n'apparaît dans la feuille.
- **En-tête** :
  - « HELORA · MIHA · HISTORIQUE DU LOCAL » ;
  - le titre « Historique du local CHJ/A/N00/001 » ;
  - une synthèse « 14 changements · 1 auteur : Anand Reckem » ;
  - à droite, « Édité le … par … · Page n / N » ;
  - le trait d'accent.
- **Identification**, sur deux lignes de quatre cases, comme Scr_FicheInfl :
  - Site (nom et code) ; Adresse ; Bloc · niveau ; Local (code · nom) ;
  - Service ; Projet · N° FM ; Changements imprimés (« 14 sur 14 · 14/03/2023 → 18/11/2026 ») ; Filtre (« aucun, historique complet » ou « rubrique Sécurité · source MIHA »).
- **Tableau** : en-tête foncé (40, 242, 1286, 28), puis 12 lignes de 36 px à partir de y 270, jusqu'à y 702 (deux lignes de taille 10 tiennent dans 36 px ; corrigé après la confrontation, 34 px était trop juste). Colonnes :

| Colonne | x | w | Contenu |
|---|---|---|---|
| N° | 40 | 34 | numéro dans la vue (1 à n, continu d'une page à l'autre) |
| Date | 74 | 90 | jour en gras, heure dessous (9) |
| Champ · rubrique | 164 | 174 | champ en gras, rubrique dessous (9) |
| Avant | 338 | 190 | barré sauf « vide », deux lignes |
| Après | 528 | 190 | gras, deux lignes |
| Par | 718 | 120 | auteur |
| Source · réf. | 838 | 180 | MIHA ou Heloise V2, puis demande ou lot (9) |
| Motif · origine | 1018 | 308 | italique 9, deux lignes |

- **Filtrée comme à l'écran** : la fiche imprime `colHistVue` telle quelle, sans refiltrer. L'essai vérifie qu'elle ne contient aucun `Filter(colHist…)`.
- **Liste longue** : comme le Bordereau, les pages sont découpées par `LastN(FirstN(colHistVue, page × 12), …)`. 14 lignes font 2 pages, 59 lignes en font 5. L'essai vérifie que chaque ligne sort une fois et une seule, pour 0, 1, 13, 14 et 59 lignes. Le numéro N° permet de recoller des pages imprimées séparément.
- **Lisibilité à l'impression** :
  - Le corps est en taille 10 et les détails en 9, rien en dessous. « Ajuster à la page » réduit l'écran d'environ 20 %.
  - Les cellules longues passent sur deux lignes au lieu d'être coupées en « … ». Une troisième ligne éventuelle est masquée par la hauteur fixe ; c'est le seul cas de coupe.
  - Les séparateurs sont en trait clair, sans zébrage, car beaucoup d'imprimantes perdent les aplats très clairs.
  - Une légende explique les conventions : « Avant barré : valeur remplacée. « vide » : champ non renseigné. Heure absente : demande Heloise de V2… ».
- **Pied** : il reprend le pied des autres fiches. On y lit « Sources : « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le jj/mm/aaaa à hh:mm. Généré par MIHA. », suivi de la ligne Visa.
  - La date est `gFicheQuand`, c'est-à-dire l'heure réelle de lecture du journal, cache compris.
  - **Pas de « Anand Reckem - BIM Support »** : ni Scr_FicheInfl ni Scr_Bordereau ne l'ont (vérifié dans v7 : seule Scr_Garde le porte). La consigne dit « si elles l'ont ». La ligne s'ajoute en une ligne si Anand le souhaite.

## 6. Performance, cache et invalidation
- **Aucune nouvelle lecture SharePoint.**
  - Les sources de Scr_Local sont identiques avant et après.
  - Les deux nouveaux écrans ne lisent rien. Seule exception, la recherche « Aller à » de l'en-tête commun, qui lit l'index comme sur tous les écrans.
- **Ouverture de la fiche.** Le seul ajout est la préparation de colHist : pour chaque ligne (moins de 60), une recherche de libellé dans `colFiche` (39 lignes), un tri et un `Split`. `LargeurTexte` est renvoyé à la page.
- **Cache (`gFicheCle`, 10 min)** : la branche rapide d'OnVisible n'est pas touchée. L'essai vérifie qu'elle ne contient ni `colHist`, ni `Concurrent`, ni lecture.
  - Avec le cache, `colHist` garde le contenu de la dernière lecture de ce même local : `gFicheCle` ne vaut ce local que si cette lecture a été la dernière.
  - L'essai vérifie que les trois formules de lecture ne diffèrent de v7 que par la préparation de colHist, par le correctif IfError ci-dessous et par `locVue`.
- **Invalidation, inchangée** :
  - l'entrée de Relire et d'Utilisation vide `gFicheCle` ;
  - « Réécrire le journal » sur Scr_Local relit la fiche par `Select(loc_btnExtra)`, et sur Scr_Influences vide `gFicheCle`.
  - Comme la préparation se fait dans les trois formules de lecture, l'historique suit toute relecture.
  - La page reconstruit `colHistVue` à chaque entrée : elle n'affiche donc jamais une vue plus ancienne que `colHist`.
- **Correctif en passant (exigé par l'essai)** : dans Scr_Local, la lecture d'étage (OnVisible, `loc_btnCharger`, `loc_btnVoir`) avait un `IfError` dont la branche normale finissait par `Clear(colTmp)`, une table, et la branche d'erreur par `Set(gMsg, …)`, un booléen. C'est le défaut corrigé en T15 sur Scr_Etage, resté ici. Les deux branches finissent maintenant par `true` et `false`.

## 7. App.Formulas (ajouts, noms vérifiés libres)
- Deux icônes dans `Icones2C`, de 277 et 265 octets avant encodage :
  - `x_historique` : `M3.75 12a8.25 8.25 0 1 0 2.42-5.83L3.75 8.5M3.75 4v4.5h4.5`, avec l'accent `M12 7.5V12l3 1.75` ;
  - `x_imprimer` : `M7 9V3.75h10V9M7 17H4.5V9h15v8H17M7 13.5h10v6.75H7z`, avec l'accent `M9.5 16.75h5`.
  - Planche : `icones_t16.png`.
- `RubHist`, `SrcHist`, `PerHist` : les tables des filtres.
- `CoupeTexte(t, taille, w)` : coupe une ligne à la largeur estimée et ajoute « … ».

## 8. Vérifications de essai_b.py (Résultat : OK)
1. **Point de départ et tests de base.**
   - La régénération en mémoire est identique à v7 pour les douze écrans. Pour App.Formulas, seule `GardeImg` diffère, à cause du décalage de logo fait dans `tools/miha_t12.py` à 16 h 04 et non encore régénéré dans v7.
   - Le YAML de tous les écrans est valide.
   - `fxcheck` passe sur toutes les formules de l'appli et `to_fr` sur les formules nouvelles et modifiées.
   - Les noms de contrôles sont uniques (1 318).
   - Les deux branches des `IfError` sont du même type, et les `Concurrent` ne contiennent ni `UpdateContext` ni double affectation.
   - Aucune ligne simple ne contient « : » : les nouveaux écrans sortent déjà en `|-`, et `bloc()` ne change rien.
2. **Suppressions et changements limités.**
   - Les contrôles supprimés sont absents, et `locVue` n'apparaît plus nulle part.
   - Les propriétés changées, ajoutées ou retirées sont limitées à une liste fermée.
   - Les écrans non visés sont identiques.
   - Sur Scr_Etage, seul le correctif AvantW change.
3. **Données.** Colonnes de colHist identiques (journal et Heloise, trois copies, texte identique). Cache intact et invalidations présentes.
4. **Géométrie.** Celle des trois palettes est exacte, sans chevauchement dans la colonne, avec un dessin interne identique.
5. **Rendu des textes.**
   - Aucun calcul de collection par ligne.
   - Les textes fixes des nouveaux écrans tiennent dans leur étiquette (estimation + 10 %).
   - Les valeurs courtes ne sont jamais coupées, sur la page comme sur l'étage.
6. **Simulation sur `rounds/T15/A/historique_001.json`.**
   - Elle donne 14 lignes, réparties en Dimensions 3, Usage 3, Technique 1, Sécurité 3, Influences externes 2, Nom et service Heloise 2.
   - Six filtres sont testés, avec la numérotation et la fin de frise.
   - Le résumé de la palette est vérifié mot pour mot dans ses sept cas, avec la largeur de chaque ligne.
   - La pagination A4 est vérifiée.

## 9. Risques
1. **Hauteur du plan** (164 au lieu de 232). Un plan très vertical devient petit. Le lien vers le PDF reste, et c'est ce que l'on ouvre pour travailler. Il y a une autre solution si Anand la préfère : palettes de 92 px à deux lignes de résumé, plan de 196. Le résumé perdrait alors la ligne « contexte ».
2. **Estimation des largeurs.** `LargeurTexte` est une estimation. J'ai pris une marge de 10 % plus 6 px. À vérifier en aperçu sur « Non », « Oui » et « 30 min », sur la page et sur l'étage.
3. **Libellés du journal.** La rubrique dépend du libellé écrit dans `Champ`. Si un libellé de la fiche est renommé, les anciennes lignes passent en « Autre » : elles restent visibles, mais sous un autre filtre.
4. **Impression.** `Print()` imprime une page d'écran à la fois. Au-delà de 12 lignes, il faut imprimer page par page, comme pour le Bordereau. L'historique d'un local reste court : 2 pages pour 14 lignes.
5. **Délégation.** Rien ne change par rapport à aujourd'hui : le journal est lu par `Title = gCleLocal`, une égalité délégable.
6. **Fraîcheur.** Un changement fait par un autre utilisateur peut apparaître jusqu'à 10 min plus tard, à cause du cache de la fiche. C'est la règle T14, déjà dite à Anand.
7. **Intégration.**
   - Les deux nouveaux écrans sont émis par `_emet` : le nettoyage et le premier plan de miha, plus le voile et l'encadrement de la recherche de la table C pour Scr_Historique.
   - Si on les émet plutôt par `miha.emit_screen` avec la table C installée, il faut ajouter `Scr_HistA4` à `chargement.SANS`. Sinon les deux écrans recevraient le préfixe de voile `his` et les noms seraient en double.
8. **Non mesuré.** L'ouverture de la fiche avec la nouvelle préparation est à mesurer avec la sonde T14 : local 001, puis 002, puis retour.

## 10. Constats annexes (non corrigés, hors consigne)
- `IcoSvg("rapports")` (bouton « Listing A4 » de Scr_Elements) et `IcoSvg("pdf")` (bouton « Imprimer » de Scr_Bordereau) cherchent des clés absentes de `IcoTab`. Ces deux icônes s'affichent vides en v7. `x_imprimer` pourrait les remplacer.
- Dans les palettes Influences et Éléments, le résumé (x 1090 à 1310) passe sous le chevron (x 1308). C'est déjà le cas en v7, et un résumé long peut toucher le chevron. Les lignes de la palette Historique s'arrêtent à 195 px, donc avant le chevron.
