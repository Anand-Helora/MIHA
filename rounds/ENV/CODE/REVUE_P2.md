# Revue P2 : Scr_EnvCoupe (préfixe evc_), 11/12/2026

Fichiers relus :
- générateur `rounds/ENV/CODE/env_coupe.py`, avec `env_tdb.py` (LIRE, BU0, FLUX) ;
- YAML assemblé `/tmp/env_ass/rounds/T25/app_genere/screens/Scr_EnvCoupe.yaml` (2095 lignes, 111 contrôles) ;
- `rapport_genere.txt`, `TRAME_DECISION.md`, `DONNEES.md`, `colonnes_sources.txt`, `T23/CONSIGNE.md` ;
- `T25/data/STUDIO_VERIFICATEUR.md` et `ENV/CODE/SURVEILLANCE_VERIF.md`, pour la règle de complexité mesurée ;
- `T23/data/bu_par_bloc.txt` et `rounds/DONNEES_REELLES.md`, pour les blocs et étages du CHJ.

Les numéros de ligne renvoient au YAML (Y) ou au générateur env_coupe.py (G). Aucun fichier du dépôt n'a été modifié.

## 1. Erreurs de formule probables dans Studio

### 1.1 BLOQUANT : double « = » en tête de 14 propriétés
- Lignes : Y 457, 458, 480, 497, 498, 519, 538, 539, 540, 553, 554, 583, 600, 601.
- Exemples : `Height: ==CountRows(colEnvNiv) * gEnvC.R`, `TemplateSize: ==gEnvC.R`, `Width: ==gEnvC.P - 4`.
- Cause : `rect`, `lbl` et `B23.gal` ajoutent déjà « = » (`f'={w}'`), alors que le générateur leur passe des chaînes qui commencent par « = ». Lignes en cause : G 99, 109, 110, 117, 118, 128, 129, 131.
- Effet : Studio lit la formule `=CountRows(...)`. Power Fx n'a pas de « = » préfixe, donc c'est une erreur de syntaxe (14 erreurs de formule). Les galeries de la coupe n'ont alors ni hauteur ni taille de modèle.
- Pourquoi la barrière ne l'a pas vu : R02 vérifie seulement qu'un « = » est présent en tête. Aucune autre écran de l'appli ne contient « : == ».
- Correction : passer les expressions sans « = » (`'gEnvC.P - 4'`, `'gEnvC.R - 2'`, `'gEnvC.P'`, `'CountRows(colEnvNiv) * gEnvC.R'`, `'22 + CountRows(colEnvNiv) * gEnvC.R'`, `'gEnvC.R'`). Ajouter aussi à la barrière une règle « valeur commençant par == ».

### 1.2 MAJEUR : la case de la coupe ne prend presque pas le clic (leçon 3)
- Lignes : Y 548 à 609, G 98 à 112.
- Dans evc_galNiv, le rectangle cliquable `evc_rectCase` est le PREMIER enfant. Après lui viennent `evc_rectCaseB2` et `evc_lblCase`. L'étiquette couvre la case de X 9 à P-3, sur toute sa hauteur.
- La leçon 3 de CONSIGNE dit que l'élément cliquable doit être le dernier enfant, sinon les étiquettes prennent le clic. evc_galSites respecte cette règle (evc_btnSite en dernier), mais pas la coupe.
- La barrière (R21 = 0) ne le voit pas : la case n'est pas un rectangle de ligne de galerie.
- Correction, sans ajouter de contrôle :
  - ordre `evc_lblCase`, `evc_rectCaseB2`, `evc_rectCase` ;
  - evc_lblCase porte le fond : X 2, Width `gEnvC.P - 4`, PaddingLeft 7, Fill = l'actuel Fill de rectCase ;
  - evc_rectCase passe en dernier avec `Fill: =gPal.Transparent`. Il garde BorderColor, BorderStyle, HoverFill (semi-transparent), OnSelect, TabIndex, le focus et AccessibleLabel.

### 1.3 Ce qui est juste (vérifié)
- **ThisItem dans la galerie imbriquée.**
  - Dans `evc_galNiv.Items` et `evc_galNiv.AccessibleLabel` (Y 532, 545), ThisItem désigne la ligne de evc_galBlocs (champ Value, le bloc). C'est correct, et le `With({t: ThisItem}, …)` évite toute ambiguïté.
  - Dans le modèle, ThisItem désigne la ligne de galNiv (Code, Existe, Id, Titre, Nb, B2).
  - `LookUp(colEnvCoupe, Id = ThisItem.Id)` est sans ambiguïté.
- **With / As.**
  - `ForAll(... As b, With({f: ...}, {...}))`, `Filter(Distinct(...) As p, ... colEnvFlux As f ...)` et `ForAll(colEnvNiv As n, With({b: LookUp(...)}, ...))` sont corrects.
  - La même forme `Filter(Distinct(b2, PointId) As p, …)` existe déjà sur la page 1.
- **Coalesce sur un booléen.** `Coalesce(b.B2, false)` est valide : false n'est pas vide. Si b est vide, on obtient false. `Coalesce(b.Id, 0)` et `Coalesce(b.Nb, 0)` aussi.
- **IsMatch avec MatchOptions.Complete.**
  - Le motif `(S-\d+|N\d\d)b?` est une constante. Le bloc YAML `|-` garde la barre oblique inverse.
  - Dans Power Fx, `( )` est un groupe non capturant par défaut, donc pas besoin de NumberedSubMatches. Complete est déjà le défaut de IsMatch dans Power Apps ; l'écrire ne gêne pas.
  - IsMatch est sensible à la casse : « n01 » serait hors coupe.
- **Comparaison de textes avec « < ».** Aucune dans cet écran. Le tri des étages passe par un rang numérique.
- **gEnvC (enregistrement).** Il est posé trois fois avec une forme identique (OnVisible, evc_btnSite, evc_btnReessayer), car COUPE est une seule chaîne. Le type est stable.
- **gEnvBu.** `Set(gEnvBu, Blank())`, puis `Set(gEnvBu, LookUp(colEnvCoupe, ...))` : Blank() est compatible avec un enregistrement, et Studio retient le type enregistrement. Pas d'erreur attendue.
- **Launch / LaunchTarget.New** (R06 ×2, Y 157 et 960) : faux positif de la barrière. La même formule existe sur Scr_EnvTdb.

### 1.4 MINEUR : Mid/Value sur les codes d'étage (G 31, Y 6 / 226 / 1044)
- `Value(Mid(e.Value, 3, 2))` pour S-3 donne 3, donc -3. Pour N01b, `Mid(…, 2, 2)` donne "01", soit 1 + 0,5. Tout est juste sur les codes du CHJ : S-3, S-2, S-1, N00 à N08, N01b, N02b.
- Le motif accepte pourtant « S-1b ». `Mid("S-1b", 3, 2)` donne "1b", et Value("1b") renvoie une erreur : ClearCollect échoue sans le dire.
- Correction, au choix :
  - motif `S-\d+|N\d\db?` (le suffixe b n'est accepté qu'après N) ;
  - ou `Value(Substitute(Mid(e.Value, If(StartsWith(e.Value, "S"), 3, 2), 3), "b", ""))`.

### 1.5 MINEUR : HorsNoms sans Distinct (G 37)
- `Concat(Filter(...), Etage, ", ")` répète la valeur une fois par BU.
- Au CHJ, il n'y a que 2 BU hors coupe, donc pas de gêne. Sur un site qui aurait plusieurs BU « NA », le texte serait « NA, NA, NA… » et tronqué (evc_lblHors fait 250 px de large et 24 px de haut).
- Correction : `Concat(Distinct(Filter(colEnvBU, Site = gEnvSite && !IsMatch(...)), Etage), Value, ", ")`.

## 2. Complexité de l'écran (règle mesurée dans Studio le 11/12)

Rappel de la règle : 1 par contrôle, 6 par galerie, poids multiplié par 5 dans une galerie et par 25 dans une galerie imbriquée. Un avertissement apparaît au-delà de 300.

Contrôle de la règle sur l'appli assemblée : elle donne exactement les 9 écrans signalés par Studio (Coupe 445, Etage 395, Historique 358, LocauxTB 842, ProjAtlas 344, ProjFile 405, ProjParam 447, ProjPlanning 480, Projets 763). ProjMaj, à exactement 300, n'est pas signalé. Scr_EnvTdb est à 238.

| Partie | Calcul | Points |
|---|---|---|
| Contrôles de 1er niveau hors galerie | 76 × 1 | 76 |
| Galeries de 1er niveau (Sites, NivNoms, Blocs, Flux, Res, Rail, RailOuvert) | 7 × 6 | 42 |
| evc_galSites : lblSite, btnSite | 2 × 5 | 10 |
| evc_galNivNoms : lblNiv | 1 × 5 | 5 |
| evc_galBlocs : lblBloc | 1 × 5 | 5 |
| evc_galNiv (galerie dans une galerie) | 6 × 5 | 30 |
| Modèle de galNiv : rectCase, rectCaseB2, lblCase | 3 × 25 | 75 |
| evc_galFlux : 3 étiquettes | 3 × 5 | 15 |
| evc_galRes (recherche de l'en-tête) : 5 contrôles | 5 × 5 | 25 |
| evc_galRail : 5 contrôles | 5 × 5 | 25 |
| evc_galRailOuvert : 7 contrôles | 7 × 5 | 35 |
| **Total** | | **343** (seuil 300 : +43) |

À lui seul, le bloc imbriqué coûte 110 points (5 + 30 + 75).

**Correction recommandée : une seule galerie de cases à renvoi (WrapCount), sans imbrication.**
- evc_galBlocs ne garde que l'en-tête des blocs (lblBloc). Height = 20.
- Nouvelle galerie de 1er niveau `evc_galCases`, verticale :
  - X 134, Y 268 ;
  - `WrapCount = Max(1, CountRows(colEnvBlocs))` ;
  - `Width = CountRows(colEnvBlocs) * gEnvC.P` ;
  - `TemplateSize = gEnvC.R` ;
  - `Height = CountRows(colEnvNiv) * gEnvC.R` ;
  - Items = colEnvCases ;
  - modèle : les 3 contrôles de la case, dans l'ordre du point 1.2.
- colEnvCases est calculée une fois dans COUPE (leçon 7) :
  `ClearCollect(colEnvCases, Ungroup(ForAll(colEnvNiv As n, {L: ForAll(colEnvBlocs As k, With({b: LookUp(colEnvCoupe, Bloc = k.Value && Etage = n.Code)}, {Code: n.Code, Bloc: k.Value, Existe: !IsBlank(b.Id), Id: Coalesce(b.Id, 0), Titre: b.Title, Nb: Coalesce(b.Nb, 0), B2: Coalesce(b.B2, false)}))}), L))`
  - L n'est jamais vide si colEnvBlocs a au moins une ligne (leçon 12).
  - L'ordre est bon : étages du plus haut au plus bas, puis blocs par ordre alphabétique.
- Nouveau total : 343 − 30 − 75 + 6 + 3 × 5 = **259**, soit une marge de 41.
- Gain de plus : les 23 × 14 LookUp de galNiv.Items ne sont plus recalculés par l'éditeur.

Autre voie, moins bonne : garder l'imbrication et réduire la case à un seul contrôle. On arrive à 293 (marge 7), et on perd la barre B2.

## 3. Vérificateur d'application : ce qui risque d'ajouter un avertissement

Référence : formules 0, runtime 0, accessibilité 0, sources 0, performances 9.

- **Formules : +14 (certain, point 1.1).**
- **Performances : +1 certain.** « Trop de contrôles sur un écran » : 343 > 300. La correction du point 2 le supprime.
- **Performances, à surveiller.** Les nouvelles collections colEnvCoupe, colEnvBlocs, colEnvNiv et colEnvPtsMix ne sont remplies que par ClearCollect. La leçon de STUDIO_VERIFICATEUR dit qu'« une collection seulement remplie par ClearCollect est signalée jamais mise à jour ». Ici, chacune est remplie à trois endroits (OnVisible, evc_btnSite, evc_btnReessayer), comme les colEnv* de la page 1. Je ne sais pas si Studio les signale : à relever après le collage. Si c'est le cas, remplacer par des variables de table (`Set(gEnvNiv, …)`).
- **Performances, sans hausse attendue.**
  - Pas de ForAll qui écrit dans une collection.
  - Pas de CountRows(galerie.AllItems).
  - Les listes sont lues par `Filter(…, StartsWith(Title, ""))`, comme sur la page 1. Pas de nouvelle copie de liste entière (LIRE n'est relancé que si la page 1 n'a pas été ouverte).
  - R22 (ForAll(Sequence…Index), Y 6 et 1044) vient de SITES de la page 1. C'est une lenteur, pas un avertissement de Studio.
- **Accessibilité : 0 attendu.** Les 111 contrôles suivent le même gabarit que Scr_EnvTdb, à 0 :
  - étiquettes et décors : `DisplayMode.Disabled`, TabIndex 0, FocusedBorderThickness 2 ;
  - images : AccessibleLabel ;
  - rectangles cliquables : TabIndex 0, AccessibleLabel, focus visible ;
  - galeries : TabIndex 0 et AccessibleLabel (evc_galNivNoms, evc_galBlocs, evc_galNiv et evc_galFlux en ont une).
  - Seule exception : evc_lblFxClasse (Y 796) reste active pour son info-bulle, avec TabIndex 0 et focus visible. La même forme existe sur 98 étiquettes d'autres écrans sans avertissement.
  - Si la case est refaite (points 1.2 et 2), garder TabIndex 0, FocusedBorderThickness 2 et AccessibleLabel sur le rectangle cliquable. evc_lblCase doit rester Disabled.
- **Délégation et sources : 0 attendu.** Toutes les lectures de l'écran passent par des collections. Les seules requêtes sur une source sont celles de l'en-tête (evc_txtAller, 'MIHA - Index de recherche'), qui sont identiques aux autres écrans.

## 4. Mise en page

Valeurs au CHJ : 14 étages, donc R = 26 ; 23 blocs dessinés, donc P = RoundDown(912/23) = 39.

### 4.1 Textes tronqués
- **evc_lblCase (Y 588, G 110).**
  - Largeur P − 12 = 27 px, taille 8 (environ 10,7 px), sans retour à la ligne.
  - « N00 » tient. « N01b » est juste. « N03 · 4 » (environ 35 px) est coupé : le nombre de flux ne se voit pas sur les 8 cases qui en ont.
  - Correction : comme le code d'étage est déjà dans la colonne de gauche (evc_galNivNoms), mettre `Text = If(ThisItem.Nb > 0, Text(ThisItem.Nb), "")` et Align centre. Autre possibilité : n'afficher le code que si `gEnvC.P >= 56`.
- **evc_lblSite (Y 184).** 60 px, taille 9, sans retour à la ligne. « CHJ 8/119 » fait environ 56 px : c'est juste.
- **evc_galSites (Y 163).** La galerie fait 34 px de haut pour des puces de 30 px. 24 sites × 64 = 1536 px pour 990 px de large : la barre de défilement horizontale (ShowScrollbar true) va recouvrir le bas des puces. Mettre Height 40.
- **Textes qui tiennent :**
  - evc_lblBuRes : 2 lignes possibles dans 34 px, y compris pour A/N01 qui a deux points ;
  - evc_lblStMix : environ 3 lignes dans 46 px, c'est juste ;
  - evc_lblChoisir, evc_lblStCirc, evc_lblPied ;
  - la légende : le texte s'arrête vers x 360 avant le 2e symbole à 370.

### 4.2 Chevauchements (coordonnées vérifiées)
- **La coupe.**
  - evc_galNivNoms (X 80–120, Y 268) et la grille (X 134, Y 246 + 22 = 268) sont alignées.
  - Le bas de la grille est au plus à 246 + 22 + 372 = 640, avant la légende (Y 648) et evc_lblHors (Y 646).
  - 23 × 39 = 897 px, à l'intérieur des 912 px.
  - evc_lblHors (802–1052) reste dans evc_rectCoupe (72–1062).
- **Le volet (1074–1350).**
  - evc_lblChoisir et evc_lblBu (Y 168 / 164) ne s'affichent jamais ensemble (gEnvSel = 0 ou > 0).
  - evc_lblStSans (Y 234) est sous evc_galFlux, mais seulement quand la BU n'a pas de flux, donc quand la galerie est vide.
  - Ordre vertical : StMix 492, StCirc 542, Melina 630. Pas de chevauchement.
- **Le pied** est à Y 690, sous la coupe et le volet (bas à 676).
- **L'en-tête, le bandeau, le titre, le bouton Melina et le message (evc_rectMsg)** reprennent les coordonnées de la page 1. Le message couvre le bouton Melina quand gMsg est posé, comme sur la page 1.

### 4.3 Cohérence avec Scr_EnvTdb
- Mêmes éléments : bandeau, titre H1 en 18 semi-gras à (72, 92), sous-titre, lien Melina, rail, en-tête et fil d'Ariane (« Environnement › Tableau de bord › Coupe · CHJ »).
- La page 1 pose gEnvSite avant `Navigate(Scr_EnvCoupe)`.

## 5. Fidélité

- **Lecture seule : confirmée.**
  - Pas de Patch vers une source : les 6 Patch portent sur la variable gNav.
  - Pas de Collect, SubmitForm, Remove ni Update vers une liste.
  - Les ClearCollect ne visent que des collections locales (colEnv*, colIdx*, colRech).
- **Chiffres attendus au CHJ** (bu_par_bloc.txt et DONNEES_REELLES.md) :
  - 119 BU sur **25 codes de bloc**, et non 24 : 23 blocs dessinés, plus NA et TOUS, avec une BU chacun.
  - Somme des étages des 23 blocs : A 12, B 12, G 10, N 9 (avec N01b et N02b), H 7, D 7, E 6, C 5, CH 5, AdG 5, EBT 5, T 5, CR 4, Add 4, CU 4, EC 4, F 4, V 3, EG 2, S 1, M 1, P 1, ZL 1. Total : **117**.

  | Filtre ou compteur | Valeur |
  |---|---|
  | Toutes les BU | 117 |
  | Avec B2 | 3 (A/N00, A/N03, A/N05) |
  | Avec flux, sans B2 | 5 (A/N01, A/N02, A/N04, A/N06, B/N02) |
  | Sans flux | **109**, et non 111 |
  | Hors coupe | 2 (« 2 BU hors coupe (étage NA, TOUS) », si l'Etage de ces deux lignes vaut NA et TOUS) |

  - 3 + 5 + 109 = 117, et 109 + 2 = 111 : cela concorde avec la décision 4, qui comptait sur les 119 BU.
  - À trancher : soit l'écart est expliqué (par exemple « Sans flux (109) » et la ligne « 2 BU hors coupe »), soit le filtre dit « 109 dessinées + 2 hors coupe ». Sinon, le lecteur verra 111 sur la page 1 et 109 ici.
- **Points mixtes :** 3 (A/N00/029, A/N03/063, A/N05/025). Conforme à la décision 7, avec la mention « interprétation à valider ».
- **Hypothèses non vérifiables ici :**
  - le choix « Classe réglementaire » de Melina-Type vaut bien B2 pour DASRI et Cytotoxiques (la colonne existe dans colonnes_sources ; ses valeurs ne sont pas relevées dans DONNEES.md) ;
  - la recherche « BU d'origine » de Melina-Flow pointe bien sur l'ID de « Helora - Business Units ».
- **Écarts mineurs avec TRAME_DECISION :**
  - Décision 8 : « aucun flux » se signale par des hachures, distinctes de « non déployé ». Ici, le pointillé sert aux deux états (puce de site sans flux et case sans flux). La docstring le revendique, mais c'est un écart avec la décision.
  - Décision 8 : « — » est le signe « non applicable ». evc_lblFxClasse l'emploie pour « non classé » (décision 3). Préférer « n.c. » en gris, en gardant l'info-bulle.
- **Rien d'inventé :**
  - légende « B2, AGW 30/06/1994, art. 1, 6° » : décision 3 ;
  - « AGW art. 3 et 4, interprétation à valider » : décision 7 ;
  - le bandeau reprend le texte de la page 1.

## Verdict : à corriger avant collage

Corrections, par ordre d'importance :
1. Retirer le double « = » des 14 propriétés (Y 457 à 601 ; G 99, 109, 110, 117, 118, 128, 129, 131). Sans cela : 14 erreurs de formule et une coupe vide.
2. Ramener la complexité sous 300 (343 aujourd'hui) : galerie de cases à renvoi (WrapCount) alimentée par colEnvCases, à 259. Sinon : +1 avertissement de performance.
3. Mettre le rectangle cliquable de la case en dernier enfant, avec le fond porté par l'étiquette (leçon 3). Sinon, la case ne répond presque pas au clic.
4. evc_lblCase : n'afficher que le nombre de flux, car à 27 px « N03 · 4 » est tronqué.
5. Expliquer « Sans flux (109) » face aux 111 de la décision 4 et de la page 1 (2 BU hors coupe).
6. Robustesse de Rang (« S-1b » ferait échouer Value) et Distinct dans HorsNoms.
7. Mineurs :
   - evc_galSites Height 40 (barre de défilement) ;
   - « n.c. » au lieu de « — » ;
   - signe distinct pour « aucun flux » (décision 8) ;
   - après le collage, relever le compteur « collection jamais mise à jour » pour les 4 nouvelles collections.

## Suite donnée (11/12/2026, 16 h)
- Appliqué : double « = » retiré ; motif d'étage S-\d+|N\d\db? ; Distinct dans HorsNoms ; galSites hauteur 40 ; « n.c. ».
- Essayé puis abandonné : galerie à renvoi (WrapCount). Dans Studio, WrapCount plafonne à 10 : les 23 blocs du CHJ se sont
  mélangés. Retour à la galerie imbriquée, avec une case = UNE étiquette cliquable (pas de chevauchement, leçon 3 sans objet) ;
  noms d'étages en une image SVG. Complexité 283 (< 300). « Aucun flux » : pointillé au lieu de hachures (complexité).
- Studio : 1 erreur (ImagePosition.TopLeft n'existe pas) corrigée en Fit ; vérificateur 0/0/0/9/0 ; essai en aperçu juste
  (A/N00, A/N03, A/N05 en B2 ; filtre « Avec B2 » ; volet de A/N03 : 4 flux, point A/N03/063, 1 proposition en attente).
