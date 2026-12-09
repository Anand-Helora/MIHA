# T13, table A : fiche du local en formulaire, écran « Influences externes », relecture partagée

Livrables, tous dans `rounds/T13/A/` :
- `a_t13.py` : le code prêt à coller dans `tools/miha_t12.py` (`scr_local()`, `scr_influences()`, `scr_relire()`, `RUBRIQUES`, `fiche_fx()`, `patch_fx()`, `FORMULES_T13`). Il importe le générateur en lecture seule, écrit `yaml/Scr_Local.yaml`, `yaml/Scr_Influences.yaml`, `yaml/Scr_Relire.yaml`, `yaml/App.Formulas.T13.en.pfx`, compte les contrôles et vérifie l'équilibre de chaque formule (`fxcheck`) : aucune erreur.
- Six maquettes 1 366 × 768, thème sombre, SVG et PNG (`rendu.py`) : `maquette_1_fiche_consultation`, `maquette_2_fiche_modification`, `maquette_3_influences_consultation`, `maquette_4_influences_modification`, `maquette_5_influences_aucune` (le cas le plus fréquent), `maquette_6_relecture`.
- `icones.md` et `icones_planche.png` : neuf icônes deux couleurs, la bascule et le bouton radio.

## 1. Décisions et raisons
1. **Six rubriques, en trois colonnes de cartes** : Identité (nom, service, département, existe, titre HAP, code, BU · Item_ID) et Dimensions (surface, périmètre, hauteur sous plafond) ; Usage (type de local, type de sol, personnes, lits, fauteuils) et Technique (climatisé, extraction, groupe d'extraction, pulsion, groupe de pulsion) ; Sécurité (7 champs) et Projet (projet · n° FM, statut, description). Changement par rapport à la liste suggérée : personnes, lits et fauteuils passent de Dimensions à Usage (c'est l'occupation du local, pas sa taille) ; Projet gagne le **statut** (Liste des projets, colonne Statut, cf. `PROJETS_REPONSES.md`). Chaque colonne fait 13 lignes de 42 px : toute la fiche tient sans défilement (546 px).
2. **Une seule galerie** (`loc_galFiche`, WrapCount 3) porte titres de rubrique, champs et lignes vides : 11 contrôles de modèle pour 30 champs. Le titre de rubrique a son icône, le compte « 3 / 7 » et une barre de remplissage de 2 px (sarcelle `Barre`, compte en `AccentTexte` quand la rubrique est complète).
3. **Contrôle adapté par champ** : nombre = champ + unité à droite (m², m), bordure `Danger` si la saisie n'est pas un nombre ; Oui/Non = bascule à trois états (Oui, Non, à compléter), l'état écrit à côté ; liste = menu déroulant (choix de la colonne SharePoint) ; texte = champ simple. Vide = « à compléter » en italique `Encre2` (discret, mais 8:1 de contraste).
4. **La saisie vit dans la collection** : chaque ligne de `colFiche` porte `v` (valeur lue) et `e` (valeur saisie). Les contrôles écrivent `e` (`OnChange`, `OnSelect` de la bascule). Rien ne se perd si la galerie se redessine ou si l'on va relire puis revient. Un champ changé reçoit une barre chaude de 3 px à gauche ; le bouton principal compte les changements en direct.
5. **« Changer l'utilisation » disparaît de la fiche** : nom et service sont des champs texte comme les autres. **Décision d'Anand (9 décembre)** : un changement de nom ou de service depuis la fiche laisse seulement une ligne par champ au journal MIHA (Champ « Nom du local » / « Service », Origine « Modification ») ; aucune demande Heloise. `Scr_Utilisation` reste accessible depuis l'étage (sélection de plusieurs locaux), inchangé. Contre les variantes d'écriture relevées à CHN (« Services technique » / « Services Techniques »), la relecture signale un service absent des étages lus du site.
6. **Figés** : code, BU, Item_ID affichés avec un cadenas, jamais modifiables ; bloc, étage et numéro restent dans le titre et le fil d'Ariane (non modifiables). Les champs Projet sont en lecture (ils viennent de la Liste des projets).
7. **Deux boutons-tuiles à droite, sous le plan** : « Influences externes » (« 17 familles RGIE, aucune encodée » ou « 17 familles encodées sur 17, toutes à la valeur normale » ; texte chaud si une valeur est hors norme) et « Éléments » (« 34 éléments · 6 disciplines · photos et fiches », lu dans HEL-Element par « Numéro du local GMAO »). La carte des influences qui coupait les libellés est retirée. Les tuiles sont grisées pendant une modification (on ne quitte pas une saisie en cours).
8. **Écran Influences : liste pleine largeur, 17 lignes de 32 px, sans défilement ni troncature** : domaine (sur la première famille du domaine, trait plus fort entre domaines), code, libellé complet (460 px), valeur choisie « AD1 · Négligeable (IPX0) » (400 px), état (« valeur normale », « hors valeur normale » en chaud, « modifiée · était AD1 »). Barre chaude de 3 px si hors norme ou modifiée.
9. **Une fiche latérale de 450 px** s'ouvre au clic sur une famille, en consultation comme en modification : les valeurs de la famille (référentiel, ordre d'affichage) en boutons radio, la valeur actuelle marquée « actuelle », les valeurs normales « normale », puis Conditions, Exemples et la référence RGIE de la valeur montrée. En consultation, un clic sur une valeur montre ses conditions ; en modification, il la choisit. Fiche ouverte, la liste se resserre (domaine et état masqués, valeur ramenée à 460 px) pour que la valeur reste visible.
10. **Local sans influence** (presque tous : seuls CHJ/A/N00/001 et 002 en ont) : les 17 familles s'affichent « non encodée » ; en modification, un lien « Valeur normale pour les 17 familles non encodées » remplit d'un coup les familles vides avec leur première valeur normale (l'ordre d'affichage départage AA4 et AA5, et un message rappelle de vérifier les familles à plusieurs valeurs normales). Les lignes manquantes sont créées à l'écriture.
11. **Relecture sur un écran partagé, `Scr_Relire`**, pour la fiche et pour les influences : pleine largeur (avant et après jamais tronqués, sur deux lignes au besoin), motif obligatoire, précision obligatoire si un champ de sécurité change, si une influence devient hors norme ou si le motif est « Autre ». Raisons : une seule écriture à maintenir (relecture de la ligne, écriture des seuls champs changés, journal, « Réécrire le journal »), et 21 contrôles de moins sur chaque écran source. « Revenir à la saisie » rend la fiche telle qu'on l'a laissée (`gGarderSaisie`).

## 2. Collections et variables nouvelles
| Nom | Contenu |
|---|---|
| `colFiche` (modifiée) | 39 cellules `{k, lib, rub, typ, edit, v, e, opts, u}` ; `typ` : titre, vide, texte, nombre, choix, ouinon, fige, lecture |
| `colDiff` (commune) | `{k, lib, champ, Avant, Apres, note, secu, LigneID, eRef}` ; même schéma pour la fiche (`LigneID`, `eRef` = 0) et les influences |
| `colInflAff` (modifiée) | une ligne par famille `{Fam, Lib, Dom, ODom, OFam, NbVal, LigneID, RefID, Code, Val, Normal, Saisi, eRef, eCode, eVal, eNormal}` |
| `colElem` | éléments du local (HEL-Element, 124 lignes, filtre délégable sur « Numéro du local GMAO ») |
| `colServSite` | services des étages lus du site (contrôle d'écriture du service) |
| `colInflFrais`, `colResI`, `colTmpFam` | relecture fraîche avant écriture, résultat par famille, familles à remplir |
| `gRelire` | « fiche » ou « infl » : la source de `Scr_Relire` |
| `gGarderSaisie` | vrai seulement par « Revenir à la saisie » : l'écran source garde `locEdit` et sa collection |
| `locFam`, `locVal` (Scr_Influences) | famille ouverte dans la fiche latérale, valeur montrée |
| `locConflit`, `locLu`, `locEcrit` (Scr_Relire) | arrêt sur conflit, relecture réussie, écriture en cours |

App.Formulas (`yaml/App.Formulas.T13.en.pfx`) : `Icones2C`, `Ico2C(cle, trait, accent)`, `BasculeSvg(etat, plein, rond, bord, pastille)`, `RadioSvg(on, plein, bord)`.

## 3. Scr_Local (149 contrôles : 81 de socle avec le dialogue, 68 propres ; 164 avec le générateur actuel)
| Contrôle | X, Y, L, H | Formules clés (en-US) |
|---|---|---|
| `loc_btnRetour` + img + lbl | 72, 72, `LargeurTexte(...) + 54`, 40 | `Navigate(Scr_Etage, ScreenTransition.None)` ; désactivé si `locEdit` |
| `loc_lblTitre`, `loc_lblSousT` | après le retour + 20, 62 / 98 | `gNav.Local & " · " & Coalesce(LOCAL.'Nom local', "sans nom")` |
| `loc_lblAnnuler` (lien) | 1030, 76, 96, 40 | `OnSelect: UpdateContext({locEdit: false}); Select(loc_btnExtra)` ; `Visible: locEdit` |
| `loc_btnAction` + img + lbl | `1350 - If(locEdit, 212, 124)`, 76, `If(locEdit, 212, 124)`, 40 | `OnSelect: If(locEdit, <relire>, UpdateContext({locEdit: true, locVue: "fiche"}); UpdateIf(colFiche, true, {e: v}))` ; `Fill: If(locEdit, gPal.AccentTexte, gPal.Transparent)` ; texte `If(locEdit, "Relire · " & n & " changements", "Modifier")`, n = `CountIf(colFiche, edit && Coalesce(e, "") <> Coalesce(v, ""))` |
| `loc_rectListe`, `loc_lblListeT`, `loc_galListe` | 72, 144, 220, 608 ; galerie 73, 180, 218, 568, lignes de 32 | `TemplateFill: If(ThisItem.Title = gCleLocal, gPal.Actif, gPal.Transparent)` ; modèle : `btnL` (désactivé en modification), barre chaude, numéro, nom |
| `loc_rectFiche` | 304, 144, 700, 608 | |
| onglets `btnVueFiche`/`lblVueFiche`, `btnVueJournal`/`lblVueJournal`, `rectOnglet` | 320, 150, 230, 38 ; 556, 150, 130, 38 ; soulignement 2 px à Y 186 | `"Fiche · " & <remplis> & " sur " & <champs> & " renseignés"` ; `rectOnglet.X: If(locVue = "journal", 556, 320)` |
| `loc_lblNote`, `loc_lblRejouer` | 694, 150, 296, 38 | note chaude en modification ; « Réécrire le journal (n) » si `colJournalAttente` |
| `loc_galFiche` | 312, 198, 684, 546 ; `TemplateSize 42`, `WrapCount 3` | `Items: colFiche` ; modèle ci-dessous |
| `loc_galHist`, `loc_lblHistVide` | 305, 196, 698, 550 | inchangés (journal MIHA + détails Heloise V2) |
| `loc_rectDroite` + `carte_plan(P, 1032, 156, 302, 232)` | 1016, 144, 334, 608 | plan PRISME du dernier indice, inchangé |
| tuile Influences : `btnTInfl` + img + titre + texte + chevron | 1032, 500, 302, 116 | `Navigate(Scr_Influences, ScreenTransition.None)` ; `DisplayMode: If(locEdit \|\| IsBlank(gLocalID), DisplayMode.Disabled, DisplayMode.Edit)` ; texte `INFL_RESUME`, chaud si `CountIf(colInflAff, Saisi && !Normal) > 0` |
| tuile Éléments | 1032, 628, 302, 116 | `Navigate(Scr_Elements, ScreenTransition.None)` ; `CountRows(colElem) & " éléments" & Char(10) & <disciplines> & " disciplines · photos et fiches"` |

Modèle de `loc_galFiche` (cellule 228 × 42 ; carte 220 px, fond `gPal.Fond` sur `gPal.Surface`) :
| Contrôle | Position | Formules |
|---|---|---|
| `rectCarte` | 4, 0, 220, 42 | `Visible: ThisItem.typ <> "vide"` |
| `rectChange` | 4, 0, 3, 42, `gPal.Chaud` | `Visible: locEdit && ThisItem.edit && Coalesce(ThisItem.e, "") <> Coalesce(ThisItem.v, "")` |
| `imgIco` | titre 16, 9, 22 ; figé `TemplateWidth - 28`, 4, 12 | `If(titre, Ico2C(ThisItem.rub, If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud), Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2))` |
| `lblLib` | titre 46, 0, h 38, 11 gras ; champ 16, 3, h 16, 9 `Encre2` | `ThisItem.lib` ; `Role: If(titre, TextRole.Heading3, TextRole.Default)` |
| `lblVal` | titre : compte à droite (`TemplateWidth - 78`, 58 px) ; champ 16, 18, h 22, 11 | `If(titre, <remplis> & " / " & <champs>, IsBlank(m), "à compléter", m & " " & ThisItem.u)` ; caché pour texte, nombre, choix en modification |
| `rectPiste`, `rectRempli` | 16, 38, `TemplateWidth - 40`, 2 | `Width` de la barre : `(TemplateWidth - 40) * <remplis> / Max(<champs>, 1)` |
| `txtVal` | 14, 17, `TemplateWidth - 70` (nombre avec unité) ou `- 36`, 24 | `Default: ThisItem.e` ; `OnChange: Patch(colFiche, ThisItem, {e: Self.Text})` ; `HintText: "à compléter"` ; bordure `Danger` si `IsError(Value(Substitute(Self.Text, ",", "."), "en-US"))` |
| `lblUnite` | `TemplateWidth - 52`, 17, 32, 24 | `ThisItem.u` |
| `ddVal` | 14, 17, `TemplateWidth - 36`, 24 | `Items: Split(ThisItem.opts, ";")` ; `Default: ThisItem.e` ; `OnChange: Patch(colFiche, ThisItem, {e: Self.Selected.Value})` |
| `imgBascule` | 16, 19, 36, 20 | `BasculeSvg(ThisItem.e, gPal.HxAccentTexte, gPal.HxSurAccent, gPal.HxBouton, gPal.HxEncre2)` ; `OnSelect: Patch(colFiche, ThisItem, {e: Switch(ThisItem.e, "Oui", "Non", "Non", "", "Oui")})` ; `TabIndex 0` |

Relire (bouton principal en modification) : construit `colDiff` depuis `colFiche` (nombres normalisés par `NbFr(Value(...))`, « # » si illisible), retire les lignes inchangées, ajoute la note (sécurité, service absent du site, champ vidé), puis `Set(gRelire, "fiche"); Navigate(Scr_Relire, ScreenTransition.None)`. `OnVisible` : `If(gGarderSaisie, Set(gGarderSaisie, false), UpdateContext({locEdit: false, locVue: "fiche"}); <lecture>)` ; la lecture ajoute `colElem` au `Concurrent` et remplace `colInflAff` par `INFL_AFF`.

## 4. Scr_Influences (108 contrôles : 66 de socle sans dialogue, comme Scr_Utilisation ; 42 propres)
| Contrôle | X, Y, L, H | Formules clés |
|---|---|---|
| `inf_btnRetour` + img + lbl | 72, 72, auto, 40 | « Local 004 » → `Navigate(Scr_Local, ScreenTransition.None)` ; désactivé en modification |
| `inf_lblTitre`, `inf_lblSousT` | après le retour + 20, 62 / 98 | « Influences externes » ; `gCleLocal & " · " & INFL_RESUME`, chaud si hors norme |
| `inf_lblNormales` (lien) | 690, 76, 330, 40 | `Visible: locEdit && CountIf(colInflAff, eRef = 0) > 0` ; `OnSelect` : copie des familles vides dans `colTmpFam`, puis `ForAll(colTmpFam As a, With({n: First(Sort(Filter(colRefInfl, CodeFamille = a.Fam && EstValeurNormale.Value = "Oui"), Value(OrdreAffichage)))}, Patch(colInflAff, LookUp(colInflAff, Fam = a.Fam), {eRef: n.ID, eCode: n.CodeComplet, eVal: n.'LibelléCourt', eNormal: true})))` |
| `inf_lblRejouer` | même place, hors modification | réécrit `colJournalAttente` |
| `inf_lblAnnuler`, `inf_btnAction` + img + lbl | comme la fiche | Modifier : `UpdateContext({locEdit: true}); UpdateIf(colInflAff, true, {eRef: RefID, eCode: Code, eVal: Val, eNormal: Normal})` ; droit : `EditPermission` et `CreatePermission` sur HEL-ISE_Influences_Externes |
| `inf_rectListe` | 72, 144, 1278, 608 | |
| `inf_lblAide` | 88, 150, 1246, 32 | consigne du moment ; cas vide : « Aucune influence encodée : « Modifier », puis … » ; chaud en modification |
| `inf_galFam` | 73, 184, 1276, 544 ; lignes de 32 | `Items: SortByColumns(colInflAff, "ODom", SortOrder.Ascending, "OFam", SortOrder.Ascending)` ; `TemplateFill: If(ThisItem.Fam = locFam, gPal.Actif, gPal.Transparent)` |
| modèle : `btnLigne` | 0, 0, 1276, 32 | `UpdateContext({locFam: ThisItem.Fam, locVal: With({x: If(locEdit, ThisItem.eRef, ThisItem.RefID)}, If(x = 0, <1re valeur normale>, x))})` |
| `rectLSep`, `lblDom` | 0, 0, 1276, 1 ; 15, 0, 150, 32 | première de domaine : `ThisItem.OFam = Min(Filter(colInflAff, Dom = ThisItem.Dom), OFam)` → trait `TraitFort` et nom du domaine (fiche fermée) |
| `rectHors`, `lblCode`, `lblFam`, `lblValeur`, `lblEtat` | 172 / 184 / 228 (L 460) / 696 (L 400) / 1104 ; fiche ouverte : 4 / 15 / 60 (392) / 460 (360) / caché | valeur `If(locEdit, eCode & " · " & eVal, Code & " · " & Val)` ou « non encodée » ; état `If(modif, "modifiée · était " & Code, hors, "hors valeur normale", "valeur normale")` |
| `inf_rectFeuille` | 900, 144, 450, 608, bord `TraitFort` | `Visible: !IsBlank(locFam)` |
| `lblFeuilleT`, `btnFermer` + img, `lblFeuilleS` | 916, 152, 380, 48 ; 1302, 150, 36, 36 ; 916, 202, 418, 20 | « AD · Présence d'eau » ; « Environnement · 8 valeurs · encodée : AD1 · Négligeable (IPX0) » |
| `inf_galVal` | 916, 228, 418, 272 ; lignes de 34 | `Items: Sort(Filter(colRefInfl, CodeFamille = locFam), Value(OrdreAffichage))` ; modèle : radio `RadioSvg(ThisItem.ID = If(locEdit, fam.eRef, fam.RefID), ...)`, code, libellé court, « actuelle · normale » ; `OnSelect: UpdateContext({locVal: ThisItem.ID}); If(locEdit, Patch(colInflAff, fam, {eRef: ThisItem.ID, eCode: ThisItem.CodeComplet, eVal: ThisItem.'LibelléCourt', eNormal: ThisItem.EstValeurNormale.Value = "Oui"}))` |
| `lblCondT`, `lblCond`, `lblExT`, `lblEx` | 916, 516 / 538 (h 92) / 632 / 654 (h 90), L 418 | `LookUp(colRefInfl, ID = locVal)` : Conditions ; Exemples & `Char(10) & "RGIE : " & Ref_RGIE_Livre1` |

Relire : `ClearCollect(colDiff, ForAll(Filter(colInflAff, eRef <> RefID) As a, {k: a.Fam, lib: a.Fam & " · " & a.Lib, champ: "Influence " & a.Fam, Avant: If(a.RefID = 0, "", a.Code & " · " & a.Val), Apres: a.eCode & " · " & a.eVal, secu: !a.eNormal, LigneID: a.LigneID, eRef: a.eRef, note: ...}))`, puis `Set(gRelire, "infl"); Navigate(Scr_Relire, ...)`.

## 5. Scr_Relire (92 contrôles : 66 de socle, 26 propres)
| Contrôle | X, Y, L, H | Formules clés |
|---|---|---|
| `rel_lblTitre`, `rel_lblSous` | 72, 62 / 98 | « Relire avant d'écrire » ; `gCleLocal & " · " & <source> & " · n changements. Seuls ces champs seront écrits."` |
| `rel_rectListe`, en-têtes Champ / Avant / Après / À savoir | 72, 144, 1278, 396 ; 88, 380, 780, 1168 | |
| `rel_galDiff` | 73, 182, 1276, 352 ; lignes de 44 | `Items: colDiff` ; libellé 15 (280), avant 307 (360), « → » 675, après 707 (380, gras), note 1095 (166, chaud) ; textes sur deux lignes au besoin |
| `rel_ddMotif`, `rel_lblPrec`, `rel_txtPrecision` | 72, 580, 320, 40 ; 408, 556 ; 408, 580, 600, 40 | motifs : `["Correction d'une erreur", "Relevé sur place", "Mise à jour d'après plan", "Fin de travaux", "Analyse des influences (RGIE)", "Autre"]` ; précision obligatoire si `CountIf(colDiff, secu) > 0 \|\| rel_ddMotif.Selected.Value = "Autre"` |
| `rel_btnEcrire` + lbl | 72, 682, 360, 48, `AccentTexte` | `If(gRelire = "fiche", <écrire la fiche>, <écrire les influences>)` ; désactivé si conflit, écriture en cours ou précision manquante |
| `rel_btnRevenir` + lbl | 444, 682, 260, 48 | `Set(gGarderSaisie, !locConflit); If(gRelire = "fiche", Navigate(Scr_Local, ...), Navigate(Scr_Influences, ...))` |

Écrire la fiche (repris de T12) : relit `LookUp('HEL-ISE', ID = gLocalID)` ; arrêt si `'Modifié'` a bougé ; `Patch` avec `patch_fx()` (chaque champ modifiable reprend la valeur fraîche s'il n'est pas dans `colDiff` ; nom et service ajoutés) ; cache `colLocaux` corrigé ; journal `ForAll(colDiff, {Title: gCleLocal, LocalID, Site, Champ: champ, Avant, Apres, Motif, Origine: "Modification", Lot, Demande: ""})` ; en cas d'échec du journal, `colJournalAttente` et « Réécrire le journal » sur la fiche.

Écrire les influences : relit `Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))` dans `colInflFrais` ; arrêt si une famille modifiée a changé (`'Modifié'` différent de `colInfl`) ou si une famille à créer existe déjà ; puis, par famille : création `Patch(..., Defaults(...), {Title: gCleInfl & d.k, Local: {Id: gLocalID, Value: gCleLocal}, CodeInfluence: d.k, InfluenceSelectionnee: {Id: ref.ID, Value: ref.'TexteAffiché'}})` (Titre au format actuel « CHJ/N00/001 - AA ») ou mise à jour de `InfluenceSelectionnee` seule ; journal `Champ: "Influence AD"`, `Origine: "Influences externes"`, avant et après « code · libellé court » ; message « n influences écrites sur m ; non écrites : … ».

## 6. Comptes de contrôles et objectif de 110
Le socle commun (en-tête avec le panneau de résultats de recherche, rail, statut) fait 66 contrôles, 81 avec le dialogue de changement de métier. Scr_Influences (108) et Scr_Relire (92) passent sous 110 ; Scr_Local (149) n'y arrive pas tant que le socle pèse 81 : sa part propre est de 68 (contre 83 dans le `scr_local()` actuel, qui comptait la relecture en surimpression). Piste hors de mon périmètre : porter le clic des segments du fil, du bouton de thème et des boutons du dialogue par leurs étiquettes (sans rectangle ni fond doublé) ferait gagner environ 15 contrôles à chaque écran.

## 7. Risques
1. **Type des colonnes du référentiel** : `Domaine` et `OrdreAffichage` sont supposés texte et nombre (ou texte numérique, d'où `Value(...)`). Si `Domaine` est une colonne Choix, écrire `Domaine.Value` dans `INFL_AFF`.
2. **Écriture d'une recherche SharePoint** (`Local`, `InfluenceSelectionnee`) au format `{Id, Value}` : à vérifier en aperçu sur un local d'essai.
3. **Titre sans bloc** (« CHJ/N00/001 - AA » vaut pour CHJ/A et CHJ/B) : on filtre toujours aussi par `Local.Value = gCleLocal`. Garder ce format est demandé ; il reste ambigu à la lecture humaine.
4. **Création simultanée** de la même famille par deux personnes : la relecture fraîche arrête presque tous les cas ; une fenêtre de quelques secondes reste.
5. **`OnChange` des champs texte** se déclenche à la perte du focus : cliquer « Relire » sort du champ avant l'`OnSelect`. À confirmer en aperçu (test 3).
6. **`As` dans `Filter`** (contrôle de conflit des influences) : si Studio le refuse, remplacer par `ForAll` + `CountIf`.
7. **Bascule à trois états** : Oui → Non → à compléter. Effacer un booléen SharePoint (Extraction, Pulsion) écrit « Non » (comportement T12).
8. **« Valeur normale » en un clic** écrit 17 lignes et 17 lignes de journal par local ; pour AA, la première valeur normale par ordre d'affichage (AA4 ou AA5) est proposée : le message demande de vérifier.
9. **Libellés longs** : la liste tient sans troncature jusqu'à environ 60 caractères de libellé de famille et 50 de valeur ; fiche latérale ouverte, la colonne famille se réduit à 392 px (le libellé complet est dans le titre de la fiche et l'infobulle). Vérifier `Max(Len(LibelléFamille))` et `Max(Len(LibelléCourt))` dans le référentiel.
10. **Scr_Elements** n'existe pas encore : la tuile y mène ; tant qu'il manque, la désactiver.
11. **Nom et service sans demande Heloise** (décision d'Anand) : le PDF et le mail du circuit V2 ne partent plus pour un local seul ; le journal MIHA est la trace. Les champs du journal gardent les noms « Nom du local » et « Service » de `Scr_Utilisation`.

## 8. Tests en aperçu (écritures seulement sur CHJ/A/N00/001, 001.1 et 002, remises à l'état d'origine)
1. Fiche de CHJ/A/N00/004 : comptes par rubrique égaux aux champs non vides ; « à compléter » sur les vides ; cadenas sur code et BU · Item_ID ; tuiles « 17 familles RGIE, aucune encodée » et « Aucun élément dans HEL-Element ». Fiche de CHJ/D/N01/042 : tuile « 34 éléments ».
2. Modifier sur 001 : nom et service en champs ; « 41.2 », « 41,20 » et « 41,2 » ne comptent pas comme changement après relecture ; « abc » bloque avec message.
3. Taper une valeur et cliquer directement « Relire » : la valeur est dans `colDiff`.
4. Relire puis « Revenir à la saisie » : la saisie et le mode modification sont intacts ; via le fil d'Ariane : fiche relue, saisie abandonnée.
5. Écrire un changement de service sur 002 : une ligne au journal (Champ « Service », Origine « Modification »), aucune demande Heloise ; restaurer.
6. Conflit : modifier 001 dans SharePoint entre l'ouverture et l'écriture : arrêt, rien d'écrit, « Revenir (données relues) ».
7. Influences de 001 : 17 lignes, toutes « valeur normale » ; AD1 → AD4 sur 001, précision exigée (hors norme), une ligne de journal « Influence AD » ; restaurer AD1.
8. Influences de 001.1 (aucune) : « Valeur normale pour les 17 familles » → relecture de 17 lignes → écriture de 17 lignes au Titre « CHJ/N00/001.1 - AA » ; les supprimer ensuite dans SharePoint et garder la trace au rapport.
9. Thème clair sur les trois écrans ; clavier : Tab parcourt champs, bascules et menus dans l'ordre des colonnes ; Entrée sur une bascule la change.

## 9. Données des maquettes
- Fiche : CHJ/A/N00/004 « sas ascenseur », circulation, 41,2 m², Couloir, Tapis, protection incendie 120 (DONNEES_REELLES) ; BU CHJ/A/N00 ; les autres champs sont montrés vides faute de relevé ; liste de gauche limitée aux dix locaux relevés de l'étage (201 locaux) ; plan CHJ/A/N00 ARC-PAR indice B du 22/04/2014 (SHAREPOINT). La saisie de la maquette 2 (Existe Oui, hauteur 2,9 m, amiante Non) est une saisie d'exemple ; 2,9 m est une valeur relevée ailleurs à l'étage.
- Influences : CHJ/A/N00/001, 17 familles à la valeur normale (DONNEES) ; la valeur AA de 001 est montrée AA4 (AA4 et AA5 sont toutes deux normales, non relevé). Libellés des familles et des valeurs, répartition dans les huit domaines, conditions et exemples d'AD5 : grille RGIE publique (fiche Certinergie « Facteurs d'influences externes ») et désignations CEI 60364-5-51, faute de lecture du référentiel ; l'écran affiche `LibelléFamille`, `LibelléCourt`, `Domaine`, `Conditions`, `Exemples` du référentiel (où AE1 commence par « Grande dimension » et AM1 par « Absence d'effet », d'après la capture d'Anand). La modification de la maquette 4 (AD5 et BB2, douche collective simulée) est un exemple.
