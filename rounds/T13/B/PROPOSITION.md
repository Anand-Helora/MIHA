# T13, table B : écran « Éléments » et coupe cliquable par case

Fichiers du dossier `rounds/T13/B/` :
- `maquette_elements.png` (CHJ/D/N01/042, Ch-bur001 choisi), `maquette_elements_vide.png` (CHJ/A/N00/003), `maquette_coupe_jolimont.png` (case A · N01 choisie, survol sur D · N03), `maquette_coupe_canailles.png` (A · N00 choisie, survol sur N02) : 1 366 × 768, thème sombre, SVG et PNG.
- `coupe_etats_cases.png` : les quatre états d'une case, en sombre et en clair, à la taille de Jolimont (37 × 35) et au minimum de GeoCoupe (36 × 20).
- `icones.md`, `icones_planche.png` : les huit icônes des disciplines.
- `t13b.py` : **code prêt pour le générateur**. `scr_elements()` construit l'écran avec les pièces de `miha_t12.py` ; `coupe_tours()` et `scr_coupe_b()` modifient `scr_coupe()` sans le recopier ; `FORMULES` et `GEO` vont dans App.Formulas. Le script écrit `apercu/Scr_Elements.yaml`, `apercu/Scr_Coupe.yaml` et `apercu/formules_T13B.en.pfx`, et vérifie les parenthèses (`fxcheck`), les noms en double et les contrastes.

## Décisions et pourquoi
1. **Le résumé et le filtre ne font qu'une liste.** La colonne « Disciplines » donne, pour chaque discipline, son icône, son nombre et une barre de part ; un clic filtre. La répartition se lit et s'utilise au même endroit, et on n'ajoute pas de contrôles pour des puces. La liste est triée par nombre décroissant, et « Toutes » reste en tête.
2. **Quatre chiffres en tête**, sans clic : éléments (avec les types et les disciplines), éléments sans photo, garanties à échéance d'ici 90 jours (et garanties échues), fiches sans marque ou sans référence. Un chiffre passe en couleur chaude seulement quand il demande une action.
3. **Une carte = une vignette carrée de 136 px** (photo SharePoint en `Fill`), le code de l'élément, puis l'icône de discipline et le type. Sans photo, la carte montre un cadre pointillé avec l'icône de la discipline à 48 px. Le pointillé est le signe « à compléter » de l'appli, et la carte garde son information.
4. **Le détail est une liste de lignes typées** (titre de rubrique, ligne, document) dans une seule galerie. Rubriques : Identification, Garantie et entretien, Documents, BIM, Projet et position. Les liens (fiche BIM, fiche technique, garantie, entretien, PDF, pièces jointes, listing du local) sont des étiquettes soulignées qui s'ouvrent par `Launch`. Une valeur vide s'affiche « à compléter » en italique, comme sur la fiche du local.
5. **Documents** : on prend les fichiers d'HEL-ELEMENT-FILES dont le nom commence par `code du local converti + "_" + code de l'élément` (par exemple `CHJ_G_S-1_023_Lum001.pdf`). On y ajoute les pièces jointes de la ligne et, s'il existe, le « Listing Equipements CHJ_…_NNN.pdf » du local.
6. **L'écran vide est utile.** Il illustre l'absence par un cube dans un cadre pointillé, l'explique (la colonne « Numéro du local GMAO », 9 locaux ont des éléments, tous à Jolimont), puis donne des liens vers les locaux du même étage qui ont des éléments (à CHJ/A/N00 : « Local 001 · 4 éléments »).
7. **Pas de dialogue de métier sur Scr_Elements** (`rail(P, 'true', False)`), comme sur Scr_Utilisation. C'est un sous-écran du local, et cela économise 11 contrôles.
8. **Coupe : une galerie de niveaux dans chaque tour.** Chaque case est une ligne de la galerie intérieure. Sa position vient de `GeoCoupe`, comme le dessin et la liste de droite : la case choisie et la ligne en évidence à droite sont **à la même hauteur**. L'étage n'est plus dessiné dans le SVG (`et = ""`) : changer d'étage ne recalcule plus l'image.
9. **États d'une case** : la case choisie est un aplat chaud avec un texte foncé en gras, et une bordure chaude de 2 px en clair. Au survol, la case reçoit un voile (plus foncé en sombre, plus clair en clair) et un contour de 2 px. Le voile augmente toujours le contraste du code : tous les couples mesurés sont à 4,5:1 ou plus (tableau plus bas).
10. **Noms des blocs** : sur une ligne sous la bande de terre (`YN`), centrés sous leur tour. Le bloc choisi est écrit en gras sur la pastille `Actif`. Le libellé « N00 » à gauche et la légende du bas disparaissent : chaque case porte son code, et la consigne passe sous le sous-titre.

## 1. Scr_Elements (préfixe `ele`, 109 contrôles avec l'en-tête actuel : 69 pour l'en-tête, le rail et le message d'état, 40 pour l'écran)

### Données (lecture seule)
- Sources à ajouter : `HEL-Element`, `HEL-Element-Type`, `BIM-Garanties`, `BIM-Entretien`, `BIM-DataSheet`, `HEL-ELEMENT-FILES`. Aucune écriture, donc pas de journal.
- Collections : `colElem` (éléments du local, filtre délégué), `colElAff` (+ `Disc`, `SansPhoto`, `GarFin`, `Cherche`), `colGar`, `colEnt`, `colElSheet`, `colElTypes`, `colElFich` (lues une fois, `gElRefLu`), `colElCodes` (codes des 124 lignes, lue une fois, `gElCodesLu`).
- Variables : `gPrefFich` (`CHJ_D_N01_042`), `gListing`, `gElLecture`, `gElRefLu`, `gElCodesLu`, `gT3`, `gMsEl` ; contexte : `locEl` (l'élément affiché), `locDisc` (filtre, "" = toutes).
- App.Formulas (`apercu/formules_T13B.en.pfx`) : `ElDisc` (table des tracés), `DiscCle(Discipline)` (« Mobilier Mobile » → `mobile`, « Electrique » → `elec`… ; dépend de `SansAccent`, déjà dans la copie de travail), `DiscNom`, `DiscSvg(cle, trait, accent)`, `SansPhotoSvg(cle, l, h, sombre)`.

### OnVisible = `ecran_vis('Set(gRail, false)', voir)` ; `voir` :
```
Set(gCleLocal, CleLocal(gNav)); Set(gPrefFich, Substitute(gCleLocal, "/", "_")); Set(gElLecture, true); Set(gT3, Now()); Concurrent(IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)), Clear(colElem); Set(gMsg, "HEL-Element n'a pas pu être lu : " & FirstError.Message)), If(!gElRefLu, IfError(ClearCollect(colGar, 'BIM-Garanties'); ClearCollect(colEnt, 'BIM-Entretien'); ClearCollect(colElSheet, 'BIM-DataSheet'); ClearCollect(colElTypes, 'HEL-Element-Type'); ClearCollect(colElFich, 'HEL-ELEMENT-FILES'); Set(gElRefLu, true), Set(gMsg, "Garanties, entretien, types ou fichiers des éléments non lus : " & FirstError.Message))), If(!gElCodesLu, IfError(ClearCollect(colElCodes, ForAll('HEL-Element', {Code: 'Numéro du local GMAO'})); Set(gElCodesLu, true), Clear(colElCodes)))); ClearCollect(colElAff, AddColumns(colElem, Disc, DiscCle(Discipline), SansPhoto, IsBlank(Photo), GarFin, With({gid: Garantie.Id}, LookUp(colGar, ID = gid, 'Date de fin')), Cherche, Lower(Title & " " & 'Type Element' & " " & Marque & " " & Fournisseur & " " & Référence & " " & 'Préfixe GMAO'))); UpdateContext({locEl: First(Sort(colElAff, Lower(Title))), locDisc: ""}); Reset(ele_txtCherche); Set(gListing, First(Filter(colElFich, StartsWith(Lower('Nom de fichier avec extension'), "listing") && EndsWith(Lower('Nom de fichier avec extension'), Lower(gPrefFich) & ".pdf")))); Set(gElLecture, false); Set(gMsEl, DateDiff(gT3, Now(), TimeUnit.Milliseconds))
```

### Contrôles (X, Y, largeur, hauteur ; formules en-US)
| Contrôle | X, Y, L, H | Formules |
|---|---|---|
| `ele_btnLocal` + `imgLocal` + `lblLocal` | 72, 72, `LargeurTexte("Local " & gNav.Local, 11, false) + 54`, 40 | gabarit de `loc_btnEtage` ; `OnSelect = Navigate(Scr_Local, ScreenTransition.None)` |
| `ele_lblTitre` | après le bouton + 20, 62, 560, 36 | `"Éléments du local " & gNav.Local` (21, semi-gras, Heading1) |
| `ele_lblSous` | idem, 98, 560, 22 | `gCleLocal & With({n: LookUp(colLocaux, Title = gCleLocal).'Nom local'}, If(IsBlank(n), "", " · " & n)) & " · lecture seule, liste HEL-Element"` |
| `ele_rectLieuBord` | 56, 128, 1 310, 1 | `gPal.Trait` |
| `ele_galResume` (horizontale) | 72, 140, 848, 60 ; modèle 212 | Fill `gPal.Surface`, bord `gPal.Trait` ; `Visible = !(!gElLecture && IsEmpty(colElAff))` ; Items ci-dessous |
| · `lblKpiN` / `lblKpiT` | 12, 0, 50, 60 / 66, 6, 142, 48 | `ThisItem.n` (21, `If(ThisItem.alerte, gPal.Chaud, gPal.Encre)`) / `ThisItem.t & Char(10) & ThisItem.s` (10, Encre 2) |
| `ele_galDisc` | 72, 212, 184, `CountRows(Self.AllItems) * 40` ; modèle 40 | Items : `Sort(Filter(ForAll(ElDisc As d, {k: d.k, t: d.t, N: If(IsBlank(d.k), CountRows(colElAff), CountIf(colElAff, Disc = d.k))}), N > 0), If(IsBlank(k), 1000000, N), SortOrder.Descending)` |
| · `btnDisc` | 0, 0, 184, 40 | `OnSelect = UpdateContext({locDisc: ThisItem.k}); If(!IsBlank(ThisItem.k) && locEl.Disc <> ThisItem.k, UpdateContext({locEl: First(Sort(Filter(colElAff, Disc = ThisItem.k), Lower(Title)))}))` ; `Fill = If(locDisc = ThisItem.k, gPal.Actif, gPal.Transparent)` |
| · `imgDisc` / `lblDisc` / `lblDiscN` | 8, 7, 18, 18 / 34, 2, 108, 26 / 142, 2, 34, 26 | `DiscSvg(ThisItem.k, If(sel, gPal.HxAccentTexte, gPal.HxEncre2), gPal.HxChaud)` / `ThisItem.t` / `ThisItem.N` (à droite) |
| · `rectDiscPart` | 34, 30, `142 * ThisItem.N / Max(CountRows(colElAff), 1)`, 3 | `If(locDisc = ThisItem.k, gPal.Chaud, gPal.Barre)` |
| `ele_txtCherche` | 268, 212, 648, 36 | TextInput classique, `DelayOutput true`, indice « Rechercher : code, type, marque, fournisseur, référence » |
| `ele_galCartes` | 268, 256, 648, 496 ; `WrapCount 4`, modèle 210 | Items : `Sort(Filter(colElAff, (IsBlank(locDisc) || Disc = locDisc) && (IsBlank(Lower(Trim(ele_txtCherche.Text))) || Lower(Trim(ele_txtCherche.Text)) in Cherche)), Lower(Title))` |
| · `btnCarte` (+ fond) | 0, 0, 152, 200 | `OnSelect = UpdateContext({locEl: ThisItem})` ; Fill `gPal.Surface` ; `BorderColor = If(locEl.ID = ThisItem.ID, gPal.Chaud, gPal.Trait)`, `BorderThickness = If(locEl.ID = ThisItem.ID, 2, 1)` |
| · `imgPhoto` / `imgSans` | 8, 8, 136, 136 | `ThisItem.Photo` (`ImagePosition.Fill`, `Visible = !ThisItem.SansPhoto`) / `SansPhotoSvg(ThisItem.Disc, 136, 136, gSombre)` (`Visible = ThisItem.SansPhoto`) |
| · `lblCode` / `imgCarteDisc` / `lblType` | 8, 150, 136, 22 / 8, 175, 16, 16 / 30, 172, 114, 22 | `ThisItem.Title` (11, semi-gras) / `DiscSvg(ThisItem.Disc, gPal.HxEncre2, gPal.HxChaud)`, infobulle `DiscNom(ThisItem.Disc)` / `Coalesce(ThisItem.'Type Element', "type à compléter")` |
| `ele_rectDet` | 934, 140, 416, 612 | `gPal.Surface`, bord `gPal.Trait` ; `Visible = !IsBlank(locEl)` |
| `ele_imgDetPhoto` / `imgDetSans` | 950, 156, 384, 208 | `locEl.Photo.Full` (Fit, fond `gPal.Fond`) / `SansPhotoSvg(locEl.Disc, 384, 208, gSombre)` |
| `ele_imgDetDisc` / `lblDetCode` / `lblDetType` | 950, 378, 22, 22 / 980, 372, 354, 34 / 950, 404, 384, 22 | `DiscSvg(locEl.Disc, gPal.HxEncre, gPal.HxChaud)` / `locEl.Title` (15, Heading2) / `Coalesce(locEl.'Type Element', "type à compléter") & " · " & DiscNom(locEl.Disc) & If(locEl.SansPhoto, " · pas de photo", "")` |
| `ele_galDet` | 950, 432, 384, 312 ; modèle 26 | Items ci-dessous |
| · `lblDetL` | 0, 0, `If(ThisItem.typ = "titre", 384, 124)`, 26 | titre : `gPal.AccentTexte` semi-gras ; sinon `gPal.Encre2` |
| · `lblDetV` | 128, 0, 252, 26 | `Coalesce(ThisItem.v, "à compléter")` ; `Color = If(!IsBlank(ThisItem.url), gPal.AccentTexte, ThisItem.w, gPal.Chaud, IsBlank(ThisItem.v), gPal.Encre2, gPal.Encre)` ; `OnSelect = If(!IsBlank(ThisItem.url), Launch(ThisItem.url))` ; `TabIndex = If(IsBlank(ThisItem.url), -1, 0)` ; souligné si lien |
| `ele_imgVide` | 663, 188, 96, 96 | `SansPhotoSvg("autre", 96, 96, gSombre)` ; `Visible = !gElLecture && IsEmpty(colElAff)` |
| `ele_lblVideT` / `lblVideTexte` | vide : 431, 300 / 336, 560 ; sans résultat : 268, 316 / 352, 648 | « Aucun élément encodé pour ce local » ou « Aucun élément ne correspond » ; texte : voir `t13b.py` (compte des locaux et sites tiré de `colElCodes`) |
| `ele_galVoisins` | 583, 412, 256, `Min(6, CountRows(Self.AllItems)) * 32` | Items : `Sort(Filter(ForAll(Distinct(Filter(colElCodes, StartsWith(Code, gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/")), Code) As c, {Code: c.Value, N: CountIf(colElCodes, Code = c.Value)}), Code <> gCleLocal), Code)` ; `lblVoisin` : lien « Local 001 · 4 éléments », `OnSelect = Set(gNav, Patch(gNav, {Local: Last(Split(ThisItem.Code, "/")).Value})); ` + `voir` |

Résumé, `ele_galResume.Items` :
```
With({n: CountRows(colElAff), nf: CountIf(colElAff, SansPhoto), ng: CountIf(colElAff, !IsBlank(GarFin)), ne: CountIf(colElAff, !IsBlank(GarFin) && GarFin >= Today() && GarFin <= DateAdd(Today(), 90, TimeUnit.Days)), nx: CountIf(colElAff, !IsBlank(GarFin) && GarFin < Today()), ni: CountIf(colElAff, IsBlank(Marque) || IsBlank(Référence)), nt: CountRows(Distinct(colElAff, 'Type Element')), nd: CountRows(Distinct(colElAff, Disc))}, Table({n: Text(n), t: If(n > 1, "éléments", "élément"), s: nt & If(nt > 1, " types · ", " type · ") & nd & If(nd > 1, " disciplines", " discipline"), alerte: false}, {n: Text(nf), t: "sans photo", s: If(nf = 0, "toutes ont une photo", "à photographier"), alerte: nf > 0}, {n: Text(ne), t: If(ne > 1, "garanties à échéance", "garantie à échéance"), s: If(ng = 0, "aucune garantie liée", "d'ici 90 jours · " & ng & If(ng > 1, " liées", " liée") & If(nx > 0, " · " & nx & " échue" & If(nx > 1, "s", ""), "")), alerte: ne + nx > 0}, {n: Text(ni), t: If(ni > 1, "fiches à compléter", "fiche à compléter"), s: "marque ou référence", alerte: false}))
```
Détail, `ele_galDet.Items` :
```
With({e: locEl}, With({g: LookUp(colGar, ID = e.Garantie.Id), c: LookUp(colEnt, ID = e.C_Entretien.Id), s: LookUp(colElSheet, ID = e.Data_Sheet.Id), y: LookUp(colElTypes, ID = e.BIM.Id), p: Lower(gPrefFich & "_" & e.Title)}, With({docs: Filter(colElFich, StartsWith(Lower('Nom de fichier avec extension'), p)), nl: If(IsBlank(gListing), 0, 1)}, Ungroup(Table({r: Table({typ: "titre", l: "Identification", v: "", url: "", w: false}, {typ: "ligne", l: "Préfixe GMAO", v: e.'Préfixe GMAO', url: "", w: false}, {typ: "ligne", l: "Marque", v: e.Marque, url: "", w: false}, {typ: "ligne", l: "Fournisseur", v: e.Fournisseur, url: "", w: false}, {typ: "ligne", l: "Référence", v: e.Référence, url: "", w: false}, {typ: "titre", l: "Garantie et entretien", v: "", url: "", w: false}, {typ: "ligne", l: "Garantie", v: If(IsBlank(g), "", g.Firme & " · fin " & Text(g.'Date de fin', "dd/mm/yyyy")), url: g.'Lien vers l’élément', w: !IsBlank(g.'Date de fin') && g.'Date de fin' <= DateAdd(Today(), 90, TimeUnit.Days)}, {typ: "ligne", l: "Entretien", v: If(IsBlank(c), "", c.Firme & " · n° " & c.'numéro de contrat' & " · fin " & Text(c.Fin, "dd/mm/yyyy")), url: c.'Lien vers l’élément', w: !IsBlank(c.Fin) && c.Fin <= DateAdd(Today(), 90, TimeUnit.Days)}, {typ: "titre", l: "Documents · " & If(CountRows(docs) + CountRows(e.Attachments) + nl = 0, "aucun", Text(CountRows(docs) + CountRows(e.Attachments) + nl)), v: "", url: "", w: false})}, {r: ForAll(docs, {typ: "doc", l: "PDF", v: 'Nom de fichier avec extension', url: 'Lien vers l’élément', w: false})}, {r: ForAll(e.Attachments, {typ: "doc", l: "Pièce jointe", v: DisplayName, url: AbsoluteUri, w: false})}, {r: Filter(Table({typ: "doc", l: "Listing du local", v: gListing.'Nom de fichier avec extension', url: gListing.'Lien vers l’élément', w: false}), nl = 1)}, {r: Table({typ: "titre", l: "BIM", v: "", url: "", w: false}, {typ: "ligne", l: "Type BIM", v: e.BIM.Value, url: "", w: false}, {typ: "ligne", l: "Famille Revit", v: Trim(y.'Revit Family' & " " & y.'Revit Family Type'), url: "", w: false}, {typ: "ligne", l: "IFC · OmniClass", v: Trim(y.IFC & If(IsBlank(y.OmniClass), "", " · " & y.OmniClass)), url: "", w: false}, {typ: "ligne", l: "Fiche BIM", v: If(IsBlank(e.'Fiche BIM'), "", "Ouvrir la fiche BIM"), url: e.'Fiche BIM', w: false}, {typ: "ligne", l: "Fiche technique", v: s.Title, url: s.'Lien vers l’élément', w: false}, {typ: "titre", l: "Projet et position", v: "", url: "", w: false}, {typ: "ligne", l: "Projet", v: e.Projet.Value, url: "", w: false}, {typ: "ligne", l: "Coordonnées", v: If(IsBlank(e.Latitude), "", e.Latitude & " · " & e.Longitude & If(IsBlank(e.Altitude), "", " · alt. " & e.Altitude)), url: "", w: false})}), r))))
```

### Avec la fiche du local (designer A)
- A lit déjà `colElem` dans la fiche, avec le même filtre (`Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)`) : Scr_Elements reprend ce nom et relit la liste à l'ouverture, pour qu'elle soit à jour.
- La tuile « Éléments » de A ouvre `Scr_Elements` même quand le local n'a aucun élément : l'écran vide renvoie alors vers les locaux de l'étage qui ont des éléments. `colElCodes` (`If(!gElCodesLu, IfError(ClearCollect(colElCodes, ForAll('HEL-Element', {Code: 'Numéro du local GMAO'})); Set(gElCodesLu, true), Clear(colElCodes)))`) ne sert qu'à cet écran vide ; elle peut aussi être lue par la fiche si A veut y afficher « 9 locaux en ont ».

## 2. Scr_Coupe : chaque case est sélectionnable (`scr_coupe_b()` modifie l'écran T12)

### Géométrie (une seule source : GeoCoupe)
`GeoCoupe` reçoit un champ `YN` (ligne des noms) ; le reste est inchangé :
```
TGeo := Type({n: Number, H0: Number, L0: Number, P: Number, R: Number, X0: Number, T0: Number, YN: Number});
GeoCoupe(b: TBlocs): TGeo = With({n: Max(CountRows(b), 1), H0: Max(Max(b, RangMax), 0), L0: Min(Min(b, RangMin), 0)}, With({P: Max(36, Min(120, RoundDown(860 / n, 0))), R: Max(20, Min(64, RoundDown(420 / (H0 - L0 + 1), 0)))}, With({T0: Max(14, Round((450 - (H0 - L0 + 1) * R) / 2, 0))}, {n: n, H0: H0, L0: L0, P: P, R: R, X0: Max(80, Round((986 - n * P) / 2, 0)), T0: T0, YN: T0 + (H0 - L0 + 1) * R + 16})));
```
Pour le bloc d'indice j (1 à n), de rangs a à z, et le rang r :
- tour : `X = 56 + X0 + (j - 1) * P` (modèle de `cou_galTours`, `TemplateSize = P`) ;
- case : `Y = 178 + T0 + (H0 - r) * R`, hauteur `R`, largeur `P` ; la galerie de niveaux du bloc commence à `Y = T0 + (H0 - z) * R` dans le modèle, et sa hauteur vaut `(z - a + 1) * R` ;
- ligne de droite : `Y = 178 + T0 + (H0 - z) * R + (z - r) * R`, le même Y que la case (la formule actuelle de `cou_galEtages` ne change pas) ;
- noms : `Y = 178 + YN`, avec `YN = T0 + (H0 - L0 + 1) * R + 16`. La bande de terre finit à `T0 + (H0 - L0 + 1) * R + 10`, le nom vient donc 6 px dessous. Jolimont : P 37, R 35, T0 15, YN 451, noms à y 629. Les Petites Canailles : P 120, R 64, T0 129, YN 337.
- Taille du code : `If(P >= 64 && R >= 44, 13, R >= 26, 10, 9)` ; étiquette réduite de 2 px par côté, marges nulles. Avec les minimums (P ≥ 36, R ≥ 20), « N08 » mesure 22 px en taille 9 et 24 px en taille 10 : le code tient toujours. `Visible = P >= 30 && R >= 16` masque le texte si l'on baisse un jour ces minimums.

### Modifications de l'écran T12
- **Retirés** : `cou_btnTour`, `cou_lblTour`, `cou_lblN00`, `cou_lblLegende`, `cou_rectAsideBord` (le bord passe sur `cou_rectAside` : 1042, 56, 325, 713, `BorderColor gPal.Trait`, `BorderThickness 1`).
- **`cou_galTours`** (horizontale) : X `56 + locGeo.X0`, Y 178, largeur `Max(1, CountRows(gBlocs)) * locGeo.P`, hauteur `locGeo.YN + 22`, modèle `locGeo.P`. Items : `ForAll(Sequence(CountRows(gBlocs)), With({r: Index(gBlocs, Value)}, {Bloc: r.Bloc, a: r.RangMin, z: r.RangMax, yT: locGeo.T0 + (locGeo.H0 - r.RangMax) * locGeo.R}))`.
  - `cou_galNiv` (verticale, dans le modèle) : 0, `ThisItem.yT`, `locGeo.P`, `(ThisItem.z - ThisItem.a + 1) * locGeo.R` ; modèle `locGeo.R`. Items : `With({t: ThisItem}, ForAll(Sequence(t.z - t.a + 1), {Bloc: t.Bloc, Rang: t.z - Value + 1, Code: CodeEtage(t.z - Value + 1)}))`.
    - `cou_btnCase` (dessous : clavier et lecteur d'écran) : 0, 0, `locGeo.P`, `locGeo.R` ; `OnSelect = Set(gNav, Patch(gNav, {Bloc: ThisItem.Bloc, Etage: ThisItem.Code, Local: ""})); Set(gMsg, "")` ; `AccessibleLabel = "Bloc " & ThisItem.Bloc & ", " & ThisItem.Code & ", " & Lower(EtageHumain(ThisItem.Code)) & If(sel, ", choisi", "")` ; focus `gPal.Focus` 2 px.
    - `cou_lblCase` (dessus : dessin et clic de la souris) : 2, 2, `locGeo.P - 4`, `locGeo.R - 4` ; `Text = ThisItem.Code` ; même `OnSelect` ; `TabIndex -1`. Avec `sel = !IsBlank(gNav.Etage) && gNav.Bloc = ThisItem.Bloc && RoundDown(RangEtage(gNav.Etage), 0) = ThisItem.Rang` (N01b allume N01) :
      `Fill = If(sel, gPal.CaseSel, gPal.Transparent)` ; `BorderColor = If(sel, gPal.Chaud, gPal.Transparent)` ; `BorderThickness = 2` ;
      `Color = If(sel, gPal.CaseSelTexte, gNav.Bloc = ThisItem.Bloc, gPal.SurAccent, gPal.Encre)` (la même pour `HoverColor`) ; `FontWeight = If(sel, FontWeight.Bold, FontWeight.Semibold)` ;
      `HoverFill = If(sel, gPal.CaseSel, gPal.CaseSurvol)` ; `PressedFill = gPal.CaseAppui` ; `HoverBorderColor = If(sel, gPal.Chaud, gNav.Bloc = ThisItem.Bloc, gPal.SurAccent, gPal.Encre)` ;
      infobulle `"Bloc " & ThisItem.Bloc & " · " & ThisItem.Code & " · " & EtageHumain(ThisItem.Code)`.
  - `cou_lblNom` : 0, `locGeo.YN`, `locGeo.P`, 20 ; `Text = ThisItem.Bloc` ; `Size = If(LargeurTexte(ThisItem.Bloc, 10, true) <= locGeo.P - 6, 10, 9)` ; bloc choisi : `Fill gPal.Actif`, `Color gPal.Encre`, gras ; sinon `gPal.Encre2`, semi-gras ; infobulle « Bloc A · de S-3 à N08 ».
- **`cou_imgCoupe`** : `CoupeSvg(gBlocs, locGeo, gNav.Bloc, "", gSombre)`. Le SVG ne change plus qu'avec le bloc ; c'est l'étiquette de la case qui montre l'étage.
- **`cou_lblAucun`** (toujours visible, Encre 2) : `If(CountRows(gBlocs) = 0, "Aucun bloc encodé pour ce site dans les Business Units : pas de coupe. Sa carte d'identité est ouverte.", "Cliquez une case : son bloc et son étage s'ouvrent à droite. Coupe sans échelle, blocs par ordre alphabétique.")`.
- **`cou_lblHumain`** : `EtageHumain(gNav.Etage) & With({r: LookUp(gBlocs, Bloc = gNav.Bloc)}, If(IsBlank(r), "", " · bloc de " & CodeEtage(r.RangMin) & " à " & CodeEtage(r.RangMax)))`.
- **`cou_lblSous`** (ville vide, par exemple pour CAN) : `With({v: Trim(LookUp(colSites, ID = gNav.SiteId, ville))}, If(IsBlank(v), "", v & " · ")) & gNav.Site & " · " & EtenduTexte(gBlocs)`.
- **Sans changement** : `cou_lblBlocT` (« Bloc A · N01 »), `cou_galAcces` (tuiles), `cou_galEtages` (ligne choisie : `gPal.Actif` et barre chaude), `cou_rectBande`, `cou_rectSol`, carte d'identité.

### Jetons ajoutés (`miha.EXTRA_*`, `miha.VOILES`)
| Jeton | Sombre | Clair |
|---|---|---|
| `CaseSel` / `CaseSelTexte` | `#E39A4B` / `#0E1B1D` | `#FBE3C6` / `#0F2A2F` |
| `CaseSurvol` / `CaseAppui` (voiles) | `RGBA(0, 0, 0, 0.18)` / `0.30` | `RGBA(255, 255, 255, 0.35)` / `0.55` |

Contrastes calculés (`t13b.py`) :
| Thème | Couple | Texte sur fond | Rapport |
|---|---|---|---|
| sombre | code sur tour | `#E4EEEE` sur `#4D6C6E` | 4,82 |
| sombre | code sur tour, survol | `#E4EEEE` sur `#3F595A` | 6,37 |
| sombre | code sur bloc choisi | `#0E1B1D` sur `#5FD0CA` | 9,52 |
| sombre | code sur bloc choisi, survol | `#0E1B1D` sur `#4EABA6` | 6,45 |
| sombre | case choisie | `#0E1B1D` sur `#E39A4B` | 7,53 |
| sombre | contour de survol sur tour | `#E4EEEE` sur `#4D6C6E` | 4,82 |
| sombre | contour de survol sur bloc choisi | `#0E1B1D` sur `#5FD0CA` | 9,52 |
| sombre | nom de bloc | `#A3B8BA` sur `#0E1B1D` | 8,48 |
| sombre | nom du bloc choisi | `#E4EEEE` sur `#173A3C` | 10,41 |
| clair | code sur tour | `#0F2A2F` sur `#B7C7C9` | 8,64 |
| clair | code sur tour, survol | `#0F2A2F` sur `#D0DBDC` | 10,66 |
| clair | code sur bloc choisi | `#0F2A2F` sur `#009E99` | 4,56 |
| clair | code sur bloc choisi, survol | `#0F2A2F` sur `#59C0BD` | 6,97 |
| clair | case choisie | `#0F2A2F` sur `#FBE3C6` | 12,14 |
| clair | contour de survol sur tour | `#0F2A2F` sur `#B7C7C9` | 8,64 |
| clair | contour de survol sur bloc choisi | `#0F2A2F` sur `#009E99` | 4,56 |
| clair | nom de bloc | `#4A6166` sur `#F3F6F6` | 6,05 |
| clair | nom du bloc choisi | `#0F2A2F` sur `#E0F1EF` | 12,92 |

## Risques
1. **Noms des colonnes dans Studio** (site en français) : `'Numéro du local GMAO'`, `'Préfixe GMAO'`, `'Type Element'`, `'Fiche BIM'`, `'Date de fin'`, `'numéro de contrat'`, `'Nom de fichier avec extension'`, `'Lien vers l’élément'`. À vérifier quand on ajoute les sources : remplacer dans `t13b.py`, à un seul endroit par nom.
2. **Colonne image** : `ThisItem.Photo` et `IsBlank(Photo)` dans une collection, ainsi que `.Full`. Si `locEl.Photo.Full` est vide après `ClearCollect`, utiliser `locEl.Photo`. Aucune ligne sans photo n'a été vue : le cas « sans photo » se teste sur un élément d'essai.
3. **Délégation** : le filtre `'Numéro du local GMAO' = gCleLocal` est délégué. En revanche, `ForAll('HEL-Element', …)` et `ClearCollect('HEL-ELEMENT-FILES')` ne le sont pas : ils restent justes sous la limite de lignes (124 et 130 lignes aujourd'hui ; régler la limite à 2 000). Au-delà, il faudra filtrer la bibliothèque par `StartsWith` sur le nom.
4. **Pièces jointes** : `e.Attachments` peut être vide dans une collection. Dans ce cas, lire `LookUp('HEL-Element', ID = locEl.ID).Attachments` au clic sur une carte.
5. **Survol sur Label@2.5.1** : `HoverBorderColor` a été refusé sur Rectangle (PA2108). S'il l'est aussi sur Label, on le retire : le survol reste visible par `CaseSurvol`.
6. **Galerie dans une galerie** : Jolimont = 23 galeries intérieures, 115 cases (les 117 étages des Business Units comptent aussi N01b et N02b du bloc N, rangés dans N01 et N02). Si l'aperçu rame, solution de repli : une seule galerie horizontale avec `WrapCount = H0 - L0 + 1`, `TemplateSize = P`, Y `178 + T0`, et pour Items `ForAll(Sequence(n * k), With({j: RoundDown((Value - 1) / k, 0) + 1, i: Mod(Value - 1, k)}, With({r: Index(gBlocs, j), rang: H0 - i}, {Bloc: r.Bloc, Rang: rang, Code: CodeEtage(rang), Plein: rang >= r.RangMin && rang <= r.RangMax})))` ; cases vides : `Visible = ThisItem.Plein`.
7. **Clic** : l'étiquette du dessus reçoit le clic, le rectangle du dessous reçoit la tabulation. Vérifier qu'un clic ne déclenche qu'une fois.
8. **Budget** : sans les 9 contrôles de résultats de recherche ajoutés à l'en-tête ce matin, Scr_Coupe passe de 110 à 109 contrôles. Avec ces 9 contrôles, il passe de 119 à 118. Scr_Elements compte 109 contrôles avec ces 9 contrôles, 100 sans. Mettre les résultats de recherche dans un composant ferait gagner 9 contrôles sur chaque écran.
9. `DiscCle` dépend de `SansAccent` (copie de travail T13) ; sans elle, remplacer par `Lower`, mais « Électrique » avec accent ne serait plus reconnu.

## Tests en aperçu
1. CHJ/D/N01/042 : 34 cartes ; « Toutes · 34 » ; la somme des disciplines fait 34 ; le premier élément est affiché à droite ; un clic sur une carte change le détail, et la carte reçoit le bord chaud.
2. Clic sur une discipline : seules ses cartes restent, sa barre devient chaude ; si l'élément affiché n'en est pas, le premier de la discipline le remplace. « lum » dans la recherche ; une recherche sans résultat affiche « Aucun élément ne correspond ».
3. CHJ/G/S-1/023 : `CHJ_G_S-1_023_Lum001.pdf` apparaît sous Lum001 et s'ouvre. CHJ/A/N00/001 : la ligne « Listing du local » apparaît.
4. CHJ/A/N00/003 : écran vide, « 9 locaux ont des éléments, tous à Jolimont », lien « Local 001 · 4 éléments » ; un clic ouvre les 4 éléments de 001, et le fil d'Ariane suit.
5. Garantie dont la date de fin tombe dans les 90 jours : le chiffre de la 3e tuile et la ligne « Garantie » passent en couleur chaude.
6. Coupe de Jolimont : 23 noms alignés sous leurs tours (même X), 115 codes ; un clic sur A · N01 → « Bloc A · N01 », la ligne N01 de droite à la hauteur de la case ; un clic sur D · N03 change le bloc, puis la liste se recale.
7. P, M et ZL (sans rez-de-chaussée) : S-1, S-3 et S-2 sont cliquables, et la liste de droite commence au bon niveau. Les Petites Canailles : trois cases de 120 × 64, code en taille 13, nom « A ».
8. Survol et Tab, en sombre et en clair (dix bascules sans erreur) : contour visible, focus de 2 px autour de la case. « A +1 » dans « Aller à » allume la case A · N01. Pour le bloc N, « N01b » allume la case N01.
9. La carte d'identité couvre toujours la coupe (au premier plan).

## Résumé des décisions
- Éléments : quatre chiffres en tête ; la liste des disciplines sert à la fois de répartition (nombre et barre) et de filtre, avec une recherche au-dessus des cartes.
- Cartes de 152 × 200 avec une vignette carrée de 136 px ; sans photo, cadre pointillé et icône de la discipline (signe « à compléter »).
- Détail : grande photo, puis une galerie de lignes typées ; les liens (BIM, garantie, entretien, PDF `CHJ_D_N01_042_<code>`, listing, pièces jointes) s'ouvrent par `Launch`.
- Écran vide : explication et liens vers les locaux du même étage qui ont des éléments ; bouton de la fiche « Éléments · n » grâce à `colElCodes`.
- Huit icônes d'objets (chaise, armoire, prise, robinet, porte, poteau, cube, grille), trait d'une couleur et un détail chaud.
- Coupe : une galerie de niveaux dans chaque tour ; X, Y et hauteur tirés de `GeoCoupe`, qui gagne `YN` pour la ligne des noms.
- Case choisie : aplat chaud et texte foncé en gras ; survol : voile qui augmente le contraste et contour de 2 px ; tous les contrastes mesurés à 4,5:1 ou plus.
- Code en taille 13, 10 ou 9 selon P et R, masqué sous 30 × 16 ; avec les minimums de GeoCoupe, il tient toujours.
- Le SVG ne change plus qu'avec le bloc ; Scr_Coupe gagne un contrôle (118 au lieu de 119), Scr_Elements en compte 109.
