# T15 — Revue indépendante ECC (code-reviewer), modules C puis F

Périmètre : `rounds/T15/C/t15_c.py` (niveaux N01b/N02b) et `rounds/T15/F/t15.py` (historique de l'étage, version avec
D1-D4 déjà appliqués), composés après `rounds/T14/F/optim.py`. Aucun fichier de C ni de F modifié.
Note : `essai_c.py` lancé pour contrôle ; il réécrit `rounds/T15/C/yaml/` (même contenu).

## 1. Composition — `rounds/T15/REVUE/compose.py` → **OK**
- `F.formules(C.formules(O.formules(en)))` = `C.formules(F.formules(…))` ; fxcheck App.Formulas ok.
- Chaque écran : `F.ecran(C.ecran(O.ecran(y)))` sans assert cassé, **égal** à l'ordre F puis C (aucun recouvrement :
  C touche grille + `cou_galEtages` + `eta_galNiv.Items`, F touche `cou_btnAcces.OnSelect` + lectures + zone droite).
- Après `types_iferror` + `bloc` : `yaml.safe_load` ok, 0 doublon de contrôle, fxcheck ok sur les 12 écrans, aucune
  formule nouvelle/modifiée sur une ligne simple contenant « : ». Sorties : `rounds/T15/REVUE/out/`.
- `essai_c.py` → OK ; `F/essai.py` → OK.

## 2. Module C — verdict : APPROUVÉ (1 mineur)
Vérifié :
- `TBloc` (+ `Niveaux: Text`) : un seul producteur (`BlocsDe`, 6 `Set(gBlocs, BlocsDe(…))`, `AddColumns(…, Blocs,
  BlocsDe(…))` sur Scr_Site) ; aucun `Set(gBlocs, Table()/Blank())`, ni SaveData/LoadData. Les consommateurs
  `EtenduTexte`, `SilhouetteSvg`, `GeoCoupe`, `CoupeSvg` (TBlocs) n'utilisent que RangMin/RangMax : cohérent.
- `Sort(Distinct(m, Etage), RangEtage(Value), Descending)` sur collection (pas de délégation), N01b = 1,5 → bon ordre ;
  `Split(…, "|")` → colonne Value ; `ForAll(Split(r.Niveaux, "|"), {Code: Value})` correct.
- Grille : cases sans « b » strictement inchangées (Y 0 / H locGeo.R, label Y 2 / H R-4) → alignement des blocs et du
  SVG intact. Demi-cases : haut `CodeB`, bas `Code`, R impair → 1 px de plus en bas, rien de coupé.
  `gNav.Etage = ThisItem.Code` n'allume plus N01 pour N01b. Plus aucun `RangEtage(gNav.Etage)` sur Scr_Coupe.
- `cou_galEtages` : même découpage, alignée sur la grille ; « Niveau intermédiaire » masqué sous 18 px.
- Clés : `Cible`/`EtageSaisi` rendent « N01b », comme `CodeB` ; `StartsWith(Title, "CHJ/N/N01/")` n'attrape pas
  N01b (barre finale).

**MINEUR C-1 — App.Formulas.BlocsDe (Niveaux) : codes bruts de HEL-ISE, non normalisés**
- Preuve : avant, toutes les listes repassaient par `CodeEtage(rang)` (forme « N01 »). Désormais Scr_Etage
  (`eta_galNiv`) affiche et met dans `gNav.Etage` la valeur brute de `colBU.Etage`. `RangEtage` accepte aussi « N1 »,
  « N01B », « N01 » + espace.
- Effets : clé « CHJ/N/N1/ » qui ne trouve pas les locaux ; `colEtagesLus.Cle = k` est sensible à la casse ; dans la
  coupe, `Mi` cherche `CodeEtage(rg) & "b"`.
- Dépend des données : à vérifier dans « Helora - Business Units ».
- Correction exacte (NIV_N) :
  `Niveaux: Concat(Sort(Distinct(ForAll(m, With({r: RangEtage(Etage)}, CodeEtage(RoundDown(r, 0)) & If(r > RoundDown(r, 0), "b", ""))), Value), RangEtage(Value), SortOrder.Descending), Value, "|")`
  Elle règle aussi le cas de casse signalé par C.

## 3. Module F — verdict : APPROUVÉ SOUS RÉSERVE de F-1

Vérifié :
- IfError : les 3 lectures d'étage finissent par `Set(gEtageOk, booléen)` dans les deux branches. Journal et Heloise
  finissent par `Set(gHistE1/E2, booléen)`.
- Concurrent : 3 branches disjointes (colTmp/colLocaux/gMsg/gEtageOk ; colHistJ/gHistE1 ; colHistD/gHistE2), pas
  d'UpdateContext, pas de Concurrent imbriqué.
- Délégation : `StartsWith(Title, k)` et `StartsWith(Room_Number, k)`, avec k venant d'un `With` : délégables.
- Cache : clé `K` testée en PRE = `gEtageVu` posée en POST ; durée 10 min. Invalidation sur les 4 écrans qui écrivent
  au journal (Relire, Utilisation, Local, Influences) et sur Actualiser.
- Mode Services : formules d'origine sous `If`/`Visible`, aucune lecture.
- Clic : identique à `eta_galLocaux`.
- Galerie : aucun calcul de collection par ligne. Zone dans x 1000–1340, y 384–744. Propriétés valides (Strikethrough,
  Italic, Role sur Label@2.5.1).

**IMPORTANT F-1 — Scr_Etage.{OnVisible, eta_btnVoir.OnSelect, eta_btnCharger.OnSelect} : la troncature garde les plus anciennes**
- Preuve : `ClearCollect(colHistJ, Filter('MIHA - Journal des locaux', StartsWith(Title, k)))`, lecture déléguée,
  plafonnée à la limite de lignes de l'appli (500/2000, CONTEXTE.md §7).
- SharePoint rend les lignes par ID croissant. Au-delà de la limite (influences : jusqu'à 17 lignes par local et par
  enregistrement), on perd donc les changements **les plus récents**, justement ceux que la frise montre en premier.
- La troncature est silencieuse : le sous-titre affiche « n changements · dernier le … » avec une date fausse.
  NOTES.md (Limites) signale la troncature, mais pas le sens.
- Correction exacte : dans `lire_j` / `lire_d`, envelopper la source dans un tri délégable :
  `Sort(Filter('MIHA - Journal des locaux', StartsWith(Title, k)), ID, SortOrder.Descending)` et
  `Sort(Filter('Heloise - Room Change Request Details', StartsWith(Room_Number, k)), ID, SortOrder.Descending)`
  (6 occurrences générées ; le tri local `SortByColumns(…, "Tri")` reste).

**MINEUR F-2 — Scr_Etage.eta_galHist / eta_lblHistVide / eta_lblHistS : état pendant la lecture**
- Pendant la lecture (POST), la frise montre encore l'historique de l'**étage précédent** (`colHistEtage` n'est pas vidée).
- Si l'étage est en cache (`gChargeEtage` faux), « Aucun changement enregistré » peut s'afficher avant la fin de la
  lecture.
- Correction exacte :
  - PRE, après `Set(gHistLuCle, ""); ` : ajouter `If(gHistLire, Clear(colHistEtage)); `.
  - `eta_lblHistVide.Visible` = `gEtageMode <> "services" && IsEmpty(colHistEtage) && !gChargeEtage && !gHistLire`.
  - SOUS_TITRE commence par `If(gHistLire, "Lecture de l'historique…", ` et se ferme par une parenthèse de plus.

**MINEUR F-3 — PREPARE (lignes Heloise) : valeurs vides et lignes sans changement**
- Preuve : `H_AVANT` et `H_APRES` ne passent pas par `Coalesce`, alors que les lignes du journal le font.
- Si `Room_Projete` est vide, la ligne affiche « Nom du local : X → » sans valeur. Dans ce cas, `Avant` n'est pas
  « vide » : il reste barré.
- Si nom et service sont identiques, la ligne affiche « Nom du local : X → X ».
- Correction exacte :
  - `a: Coalesce(<H_AVANT>, "vide"), b: Coalesce(<H_APRES>, "vide")` dans l'appel `_ligne` des lignes Heloise.
  - Le filtre devient `Filter(colHistD, !StartsWith(ID_Request, "M") && (Room_Name <> Room_Projete || Service_Name <> 'Service_Projeté'))`.

## 4. Synthèse
| Réf | Gravité | Module | Cible |
|---|---|---|---|
| F-1 | IMPORTANT | F | `lire_j`/`lire_d` : `Sort(…, ID, SortOrder.Descending)` |
| C-1 | MINEUR | C | `BlocsDe.Niveaux` normalisé via `CodeEtage` |
| F-2 | MINEUR | F | colHistEtage vidée + `!gHistLire` |
| F-3 | MINEUR | F | Heloise : `Coalesce` + filtre « rien ne change » |
Aucun CRITIQUE. Composition C + F sûre dans les deux ordres. À mesurer en aperçu (non fait ici) :
- clic d'une case de la coupe ;
- Coupe → Locaux sur un étage non lu.
