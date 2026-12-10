# T25 — Rôle AP (accessibilité et performances) — Tour 1 — Constats

Profils lus : `ecc/repo/agents/a11y-architect.md` (WCAG, POUR, focus, contraste, cible), `ecc/repo/agents/performance-optimizer.md`
(mesurer avant d'optimiser, calcul une fois, budgets). Lus aussi : `rounds/T25/CONSIGNE.md`, `rounds/T25/data/STUDIO_VERIFICATEUR.md`,
`rounds/DECISIONS.md` (§C, §D, §E), `rounds/T23/CONSIGNE.md` (règles 1 à 14).
Objet analysé : `rounds/T25/app/` (App.Formulas + 21 écrans, 2 872 contrôles dont 2 095 hors modèles de galerie). Aucun fichier
modifié hors de `rounds/T25/AP/`. Pas de navigateur ; deux pages de documentation Microsoft lues en texte (références en fin de fichier).

## Scripts (tous dans `rounds/T25/AP/`, lecture seule, relançables sur une copie régénérée)
| script | rôle | sortie |
|---|---|---|
| `inventaire_a11y.py [dossier_app]` | inventaire des contrôles (type, OnSelect, TabIndex, AccessibleLabel, FocusedBorderThickness, Visible, galerie) | `inventaire_a11y.json` |
| `regles_studio.py [-v]` | reproduit les 4 règles d'accessibilité du vérificateur (comptes retrouvés, §0) ; vrais défauts / bruit par écran ; coût d'un TabIndex 0 partout | `regles_studio.json`, `.txt` |
| `simulation.py` | effet simulé (sur l'inventaire) des correctifs A (sûrs), B et C (à essayer) sur les comptes du vérificateur | `simulation.json`, `.txt` |
| `contrastes.py [dossier_app]` | ratios texte/fond réellement posés (étiquettes, saisies) dans PalClair et PalSombre | `contrastes.json`, `.txt` |
| `variables.py [dossier_app]` | variables posées jamais lues, collections | `variables.json`, `.txt` |
| `montre.py nom…` | affiche un contrôle et sa ligne YAML (preuves) | — |

Limite de `contrastes.py` : quand Color et Fill sont des `If()` sur des conditions différentes, toutes les branches sont croisées, et un
trait de 3 px sous une étiquette peut être pris pour son fond : faux positifs possibles (ex. `pmj_lblEnregistrer`, `loc_lblLNom`,
`prm_lblPied`, `ltb_lblResFermer`). Les paires citées dans les constats ont été vérifiées à la main contrôle par contrôle.

Critère commun de recette : après régénération, `python3 inventaire_a11y.py <app> && python3 regles_studio.py` donne les comptes
attendus ci-dessous, puis « Revérifier tout » dans Studio donne les mêmes.

## 0. Ce que vérifie réellement le vérificateur de Studio (reconstitué à l'unité sur le relevé du 10/12)

| règle de Studio | contrôles réellement visés (déduit des comptes) | calculé | Studio |
|---|---|---|---|
| Taquet de tabulation manquant | **tout** Label, Rectangle, Image, Galerie dont TabIndex est absent (= -1) ou une constante < 0, interactif ou non ; exclus : `Visible = false` (constante) hors modèle de galerie, TabIndex calculé (`ele_lblDetV`) ; TextInput et DropDown jamais signalés (TabIndex 0 par défaut) | 2 340 | 2 340 |
| Le focus n'est pas visible | **toute** étiquette (Label) : FocusedBorderThickness vaut 0 par défaut ; exclues les 3 étiquettes `Visible = false` hors galerie (`pmj_lblCalcBloque`, `pmj_lblCalcPoints`, `pmj_lblCalcNotes`). Rectangles et images non signalés (épaisseur non nulle par défaut, ou posée à 2) | 1 204 | 1 204 |
| Étiquette accessible manquante | toute Image et tout Rectangle dont AccessibleLabel est absent ou `""` (304 images, 730 rectangles) ; **aucun n'est interactif** | 1 034 | 1 037 (écart 3 : non expliqué, non vérifié ; aucun candidat dans le dépôt) |
| Vérifier l'ordre des éléments (conseil) | contrôles dont TabIndex > 0 : exactement les 16 du formulaire de `Scr_ProjMaj` (`ORDRE_TAB`) | 16 | 16 |

Conséquences (sûres, d'après ces comptes et la documentation Microsoft, voir références) :
- Studio signale ces règles **sans tenir compte de l'interactivité** : 2 201 des 2 340 « taquets » sont des étiquettes, rectangles et
  images statiques ; les 1 034 « étiquettes manquantes » sont toutes sur des contrôles non interactifs. La documentation du vérificateur
  ne définit pourtant l'étiquette manquante que pour les contrôles interactifs, et la page des propriétés d'accessibilité indique
  qu'un AccessibleLabel vide sur Image, Icône ou Forme **masque** le contrôle aux lecteurs d'écran (c'est la bonne pratique pour le décor).
- **Masqué au lecteur d'écran** (AccessibleLabel `""`) ne suffit pas pour Studio : `gar_imgGarde` (AccessibleLabel `""`) est signalé
  pour l'étiquette et pour le taquet. **Non focalisable** (TabIndex -1, défaut documenté des Label, Image, Icône) ne suffit pas non plus.
  Seul `Visible = false` (constante) exclut un contrôle des trois règles. DisplayMode.View n'exclut pas (`gar_imgGarde`).
  DisplayMode.Disabled : **non vérifié** (la documentation dit seulement qu'un contrôle désactivé ou masqué sort de la navigation clavier).
- Le vrai bilan WCAG 2.1 AA des 4 597 : **53** défauts réels de focus (AP-3) ; 0 contrôle interactif sans nom accessible ; 0 contrôle
  interactif sans taquet (les 139 interactifs signalés sont 104 galeries, 23 voiles de fermeture et 2 étiquettes de la coupe à TabIndex -1
  voulu, 10 cibles techniques de `Select()`) ; 16 conseils d'ordre. Le reste (2 201 + 1 151 + 1 037 ≈ 4 390) est du bruit au sens WCAG. S'y ajoutent des défauts
  que Studio ne voit pas : contrastes (AP-1, AP-2, AP-4, AP-20) et nom accessible différent du texte visible (AP-21).

### Simulation des correctifs sur les comptes du vérificateur (`simulation.py`)
| étape | contrôles | taquet manquant | focus non visible | étiquette manquante | ordre | arrêts de tabulation (modèles comptés 1 fois) |
|---|---|---|---|---|---|---|
| actuel | 2 872 | 2 340 | 1 204 | 1 034 | 16 | 506 |
| A — sûr (AP-3, AP-6, AP-10 morts) | 2 869 | 2 337 | **0** | 1 034 | **0** | 506 |
| A + B — à essayer (AP-9 galeries, AP-10 cibles masquées) | 2 869 | 2 226 | 0 | 1 034 | 0 | 506 à 610 (selon que la galerie elle-même devient un arrêt) |
| A + B + C — à essayer (AP-8 : rectangles décoratifs en étiquettes vides) | 2 869 | 2 226 | 0 | 304 | 0 | idem |

Zéro « taquet » et zéro « étiquette » ne sont **pas** atteignables sans dégrader le clavier ou le lecteur d'écran par les seules
propriétés sûres : voir AP-7 (coût réel chiffré) et AP-8, et l'essai E5 qui pourrait lever une grande partie du reste.

### Coût réel d'un TabIndex 0 posé partout (pour faire taire « taquet manquant »)
Arrêts de tabulation hors galerie et modèles comptés une fois (minorant : chaque ligne visible d'une galerie multiplie ses arrêts).
| écran | contrôles (hors modèles) | taquet | focus | étiquette | arrêts Tab actuels | arrêts si TabIndex 0 partout | facteur |
|---|---|---|---|---|---|---|---|
| Scr_Bordereau | 35 (30) | 30 | 20 | 9 | 4 | 34 | x8,5 |
| Scr_Coupe | 133 (90) | 108 | 47 | 52 | 24 | 132 | x5,5 |
| Scr_Elements | 115 (80) | 92 | 35 | 49 | 21 | 113 | x5,4 |
| Scr_Etage | 160 (110) | 130 | 66 | 59 | 29 | 159 | x5,5 |
| Scr_FicheInfl | 52 (43) | 49 | 40 | 8 | 2 | 51 | x25,5 |
| Scr_Garde | 16 (16) | 8 | 6 | 3 | 7 | 15 | x2,1 |
| Scr_HistA4 | 64 (52) | 59 | 49 | 9 | 4 | 63 | x15,8 |
| Scr_Historique | 130 (83) | 107 | 52 | 49 | 22 | 129 | x5,9 |
| Scr_Influences | 113 (83) | 89 | 41 | 46 | 23 | 112 | x4,9 |
| Scr_Local | 147 (115) | 116 | 49 | 64 | 30 | 146 | x4,9 |
| Scr_LocauxTB | 291 (172) | 255 | 140 | 100 | 35 | 290 | x8,3 |
| Scr_Pole | 80 (55) | 67 | 23 | 39 | 12 | 79 | x6,6 |
| Scr_ProjAtlas | 203 (174) | 159 | 83 | 71 | 43 | 202 | x4,7 |
| Scr_ProjFile | 207 (165) | 163 | 93 | 66 | 43 | 206 | x4,8 |
| Scr_ProjMaj | 175 (150) | 137 | 77 | 57 | 34 | 171 | x5,0 |
| Scr_ProjParam | 133 (82) | 109 | 51 | 52 | 23 | 132 | x5,7 |
| Scr_ProjPlanning | 216 (160) | 175 | 92 | 75 | 40 | 215 | x5,4 |
| Scr_Projets | 330 (238) | 270 | 146 | 116 | 58 | 328 | x5,7 |
| Scr_Relire | 94 (71) | 75 | 33 | 38 | 18 | 93 | x5,2 |
| Scr_Site | 76 (48) | 62 | 24 | 33 | 13 | 75 | x5,8 |
| Scr_Utilisation | 102 (78) | 80 | 37 | 39 | 21 | 101 | x4,8 |
| **total** | 2 872 (2 095) | 2 340 | 1 204 | 1 034 | 506 | 2 846 | x5,6 |

(Les colonnes taquet, focus, étiquette par écran reproduisent la règle ; Studio ne les détaille pas par écran : non vérifié écran par écran.)

---

## Constats, du plus grave au moins grave

### [AP-1] Focus clavier invisible en mode sombre sur les 6 boutons d'action principaux (dont « Écrire dans HEL-ISE »)
- **Gravité** : majeur (WCAG 2.4.7 ; le mode sombre est le thème par défaut : `Scr_Garde.yaml:7` pose `gPal = PalSombre`).
- **Preuve** : `rel_btnEcrire.FocusedBorderColor = gPal.Focus` (`Scr_Relire.yaml:335`) posé sur `rel_fondEcrire.Fill = gPal.AccentTexte`
  (`Scr_Relire.yaml:308`) ; idem `uti_btnEcrire` (`Scr_Utilisation.yaml:511`), `eta_btnUtil` (`Scr_Etage.yaml:652`),
  `cou_dlgRester` (`Scr_Coupe.yaml:1792`), `eta_dlgRester` (`Scr_Etage.yaml:2141`), `loc_dlgRester` (`Scr_Local.yaml:1964`).
  PalSombre : Focus = AccentTexte = `#5FD0CA` (App.Formulas.en.pfx:89 et :119) → **1,0:1** ; PalClair : `#044550` sur `#007A75` → 2,05:1.
- **Cause** : la brique `bouton()` (`tools/miha.py:349`) pose `FocusedBorderColor = gPal.Focus` ; ces 6 boutons ont un fond plein
  AccentTexte (séparé en `…fond…` par `_premier_plan`). Le module Projets fait déjà juste : `If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)`
  (`pmj_btnEnregistrer`, `Scr_ProjMaj.yaml:1648`).
- **Correctif à la source** : passer `FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)'` dans les appels `bouton(...)` de
  `tools/miha_t12.py:405` (dlgRester), `:832` (eta_btnUtil), `:1287` (uti_btnEcrire) et `rounds/T13/A/a_t13.py:566` (rel_btnEcrire).
- **Effet visible** : seulement le cadre de focus au clavier (et après un clic, comme sur les autres boutons) : noir sur turquoise en
  sombre (9,52:1), blanc sur vert en clair (5,20:1).
- **Critère** : `grep -n "FocusedBorderColor" ` sur ces 6 contrôles → la formule ci-dessus ; en aperçu, Tab jusqu'à « Écrire » : cadre visible
  dans les deux thèmes.
- **Risque** : nul sur la logique (propriété de rendu seule).

### [AP-2] Texte des boutons principaux illisible en mode clair : encre sur vert, 2,90:1
- **Gravité** : majeur (WCAG 1.4.3 ; texte 11 semi-gras, seuil 4,5:1).
- **Preuve** : `rel_lblEcrire.Color = gPal.SurAccent` (`Scr_Relire.yaml:321`) sur `rel_fondEcrire` AccentTexte ; PalClair SurAccent
  `#0F2A2F` (App.Formulas.en.pfx:61) sur `#007A75` = **2,90:1**. Même cas : `uti_lblEcrire` (`Scr_Utilisation.yaml:497`), `eta_lblUtil`
  (`Scr_Etage.yaml:637`), `cou_dlgResterT` (`Scr_Coupe.yaml:1777`), `eta_dlgResterT`, `loc_dlgResterT`, et en mode édition
  `loc_lblAction` (`Scr_Local.yaml:151`), `inf_lblAction` (`Scr_Influences.yaml:243`) ; icônes « valider » et pastille de `BasculeSvg`
  en `HxSurAccent` sur le même vert (graphique : 2,90 < 3:1). En sombre : 9,52:1, conforme.
- **Cause** : jeton `SurAccent` du thème clair choisi foncé (`tools/miha_t12.py:14`, `EXTRA_CLAIR … 'SurAccent': '#0F2A2F'`).
- **Correctif à la source** : `tools/miha_t12.py:14` → `'SurAccent': '#FFFFFF'` (blanc sur `#007A75` = 5,20:1), ce que le module Projets
  affiche déjà en clair (`If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)`, inchangé par ce correctif).
- **Effet visible** : **oui** — en mode clair, texte et coche blancs (au lieu d'encre) sur 8 boutons verts et sur la case du bloc choisi
  de la coupe. À faire valider par Anand (bug de contraste avéré, rendu modifié).
- **Critère** : `python3 contrastes.py` : plus aucune paire `gPal.SurAccent / gPal.AccentTexte` sous 4,5 en clair.
- **Risque** : faible. À vérifier sur rendu : texte des cases de la coupe en sombre (`#0E1B1D` sur le vert `#2C8A85` du bloc choisi dans
  `CoupeSvg` = 4,26:1, cases 9 à 13 gras) : le fond exact sous chaque case dépend du dessin SVG, non vérifié.

### [AP-3] 53 étiquettes cliquables sans aucun cadre de focus (et 1 151 alertes « focus non visible » de bruit)
- **Gravité** : majeur pour les 53 (WCAG 2.4.7 : au clavier on ne voit pas où l'on est) ; bruit pour les 1 151 autres.
- **Preuve** : `regles_studio.py -v` : `*_lblMsgFermer` et `*_lblResFermer` (17 écrans), `*_lblProjResFermer` (5), `gar_lblReessayer`
  (`Scr_Garde.yaml:96`, TabIndex 0, sans FocusedBorderThickness), `eta_lblActualiser`, `eta_lblPlanOuvrir`, `eta_lblServEff`,
  `loc_lblAnnuler`, `loc_lblRejouer`, `inf_lblNormales`, `inf_lblRejouer`, `inf_lblAnnuler`, `his_lblEffacer`, `his_lblRetirer`,
  `ele_lblVoisin`, `cou_lblFermer`… : TabIndex 0, OnSelect, aucune épaisseur de focus (défaut 0 des étiquettes).
- **Cause** : la brique `lbl()` (`tools/miha.py:328`) ne pose ni `FocusedBorderThickness` ni `FocusedBorderColor` ; 1 205 des 1 207
  étiquettes portent sa signature (`PaddingLeft = 0` + `Font`).
- **Correctif à la source** : dans `lbl()`, ajouter aux valeurs par défaut `'FocusedBorderThickness': '=2', 'FocusedBorderColor': '=gPal.Focus'`
  (surchargeables par `**kw`) ; dans `tools/miha_t12.py:448` (`gar_lblReessayer`, fond fixe sombre) passer
  `FocusedBorderColor='=ColorValue("#5FD0CA")'`. Vérifier les 2 étiquettes hors brique (`prj_lblLiH5`, `prj_lblLiC2`) par le critère.
- **Effet visible** : cadre de focus sur les 53 étiquettes cliquables (au clavier, et après un clic souris comme les boutons rectangles
  actuels). Sur les 1 151 étiquettes non focalisables : aucun attendu (TabIndex -1 = hors navigation, documenté) — **à essayer E1**.
- **Critère** : `regles_studio.py` → colonne focus = 0 ; Studio « Le focus n'est pas visible » = 0.
- **Risque** : faible ; les 21 écrans changent (tout recoller).

### [AP-4] Texte en orange « Chaud » sous 4,5:1 en mode clair (jusqu'à 34 étiquettes)
- **Gravité** : majeur (WCAG 1.4.3) ; contraire à DECISIONS §G.1 (Chaud réservé aux traits et marqueurs, « pas pour du texte courant »).
- **Preuve** : `contrastes.py` : `#B8610F` (App.Formulas.en.pfx:15) sur Surface 4,42:1 (27 étiquettes : `*_lblIndice` de 17 en-têtes,
  `loc_lblNote`, `loc_lblRejouer`, `loc_lblNInfl`, `loc_lblNHist`, `rel_lblFl`, `rel_lblNoteL`, `inf_lblAide`, `his_lblSynV`, `ele_lblDetV`…),
  sur Fond 4,06:1 (6 : `his_lblAttente`, `his_lblIncomplet`, `inf_lblSousT`, `inf_lblRejouer`, `rel_lblPrec`, `uti_lblConfirm`), sur Actif
  3,79:1 (`inf_lblEtat`), sur Inactif 3,92:1 (`prj_lblJoFic`, taille 8). Seule `ele_lblKpiN` (21 semi-gras, grand texte, seuil 3:1) passe.
  Sombre : `#E39A4B` ≥ 5,27:1 partout, conforme.
- **Cause** : couleur de marque utilisée comme couleur de texte.
- **Correctif à la source** : nouveau jeton `ChaudTexte` dans `tools/miha_t12.py:13-14` (sombre `#E39A4B` inchangé, clair `#A4520B`, teinte
  déjà employée en dur dans `Scr_FicheInfl` : 5,54:1 sur Surface, 5,10 sur Fond, 4,75 sur Actif, 4,91 sur Inactif) ; dans `lbl()`
  (`tools/miha.py:328`) remplacer `\bgPal\.Chaud\b` par `gPal.ChaudTexte` dans `color` et `HoverColor` (pas `ChaudSurMarque`, pas les traits).
- **Effet visible** : **oui**, orange légèrement plus sombre sur le texte en mode clair ; traits et marqueurs inchangés. Validation d'Anand.
- **Critère** : `contrastes.py` : plus aucune paire texte Chaud < 4,5 en clair (hors grand texte).
- **Risque** : faible (jeton ajouté aux deux palettes ; un oubli donnerait une couleur vide, visible au premier coup d'œil).

### [AP-5] Scr_LocauxTB : chaque changement d'onglet recalcule tout l'écran ; premier clic sur « Services » = lecture réseau + filtrage
- **Gravité** : majeur (lenteur signalée : ~1 min dans Studio sur « Services »). Cause exacte de la minute : **non prouvée** statiquement.
- **Preuve** :
  1. L'onglet est un champ de `gLocNav` : `ltb_btnOng.OnSelect = Set(gLocNav, Patch(gLocNav, {Vue: ThisItem.Cle}))`
     (`Scr_LocauxTB.yaml:1294`, aussi `:2067`). Power Fx suit les dépendances par variable : tout ce qui lit `gLocNav` (directement ou par
     `LtbNiveau()`, `LtbSiteVide()`, `LocPortee()`) est réévalué : 122 propriétés et les `Items` de 10 galeries (`ltb_galKpi`, `ltb_galOng`,
     `ltb_galLieux` avec 4 `LocRisque` par ligne, `ltb_galRisq`, `ltb_galCorCh`, `ltb_galCor`, `ltb_galServ`, `ltb_galChg`, `ltb_galVer`,
     `ltb_galRE`), alors que 52 propriétés seulement lisent `gLocNav.Vue`.
  2. Premier clic sur Services : `LocServicesCharger()` (App.Formulas.en.pfx:631) lit `Filter('MIHA - Index de recherche', Nature = "Service")`
     (liste de 6 051 éléments, colonne indexée ; nombre de lignes « Service » non relevé, < 2 000 sinon message d'erreur), puis
     `Filter(colLocIdxSrc, Title in colLocBU.Cle)` (test d'appartenance par ligne contre 402 clés, la projection `colLocBU.Cle` étant
     écrite dans le prédicat), deux `GroupBy`, et `DansBU: g.Etage in colLocBU.Cle` par groupe.
  3. Après la lecture, `LocServicesRappro(gLocNav.Site)` (App.Formulas.en.pfx:624, `CountIf(b, !(Cle in e.Etage))`) est appelée 7 fois
     dans l'onglet (Text, Color ×2, Visible ×4) et recalculée à chaque fois.
  4. Aperçu Studio plus lent que l'appli publiée (déjà noté `rounds/T23/C/PROPOSITION_v3.md:207`).
- **Cause** : couplage onglet / navigation dans une seule variable ; calculs non mis en cache.
- **Correctif à la source** (aucun effet visible) :
  a) **mesurer d'abord** : dans `LocServicesCharger` (`rounds/T23/A/t23_a.py:507-512`) poser `gLocIdxMs` {Lecture, Calcul, Lignes} comme
     `gLocMs` dans `LocCharger` ; lire la variable dans le panneau Variables après le clic (appli publiée et Studio) ;
  b) onglet dans une variable à part `gLocVue` : contrat A/B (`t23_a.py` : `LocNav0`, `LtbVueDe` inchangée) et les 10 écritures/lectures de
     `gLoc.Vue` / `{Vue: …}` de `rounds/T23/B/t23_b.py` (ex. `:522`), renommées par `_nav()` (`t23_b.py:76`) ;
  c) dans `LocServicesCharger`, lier les clés une fois : `With({cles: colLocBU.Cle}, … Filter(colLocIdxSrc, Title in cles) … g.Etage in cles …)` ;
  d) poser `Set(gLocRappro, LocServicesRappro(gLocNav.Site))` à la fin de `LocServicesCharger` et au changement de site, et lire `gLocRappro`
     dans les 7 propriétés.
- **Effet visible** : aucun.
- **Critère** : chronomètre au clic sur « Services » (première fois et suivantes) avant / après, dans l'appli publiée ; `gLocIdxMs` relevé ;
  changement d'onglet : seules les propriétés lisant la vue changent (contrôle statique : `grep -c "gLocNav.Vue"` = 0 dans Scr_LocauxTB).
- **Risque** : moyen pour b) (contrat A/B, essais `essai_t23a.py`, `controle_t23b.py`, `essai_t23.py --autotest` à relancer) ; faible pour a), c), d).

### [AP-6] TabIndex 1 à 16 sur le formulaire de mise à jour des projets (16 conseils « ordre des éléments »)
- **Gravité** : mineur (conseil de Studio) ; effet réel : ces 16 contrôles passent **avant** tout le reste de l'écran au clavier
  (documenté : TabIndex > 0 d'abord, puis les 0), en-tête et retour compris.
- **Preuve** : `pmj_galNat.TabIndex = 1` (`Scr_ProjMaj.yaml:466`) … `pmj_btnEnregistrer = 16` ; source `rounds/T21/F/t21_a.py:1539-1540`
  (`ORDRE_TAB`) et boucle `:1665-1668`.
- **Correctif à la source** : supprimer la boucle `t21_a.py:1665-1668` (les champs gardent `TabIndex: =0` posé par `champ()` `:1549`
  et `btn_cadre`). Si l'ordre « motif après les montants » doit être garanti, le faire par un conteneur (recommandation Microsoft), pas par TabIndex > 0.
- **Effet visible** : aucun à l'écran ; l'ordre clavier change (position à l'écran) — **à relever en aperçu** (E6) : `pmj_txtMotif`
  (Y 388) est 1 px au-dessus de `pmj_txtBudget` (Y 389).
- **Critère** : `regles_studio.py` → ordre = 0 ; Studio « Vérifier l'ordre » = 0.
- **Risque** : faible ; mettre à jour l'essai qui contrôle `ORDRE_TAB` s'il y en a un (`rounds/T21/A/essai_a.py` : non vérifié).

### [AP-7] « Taquet de tabulation manquant » (2 340) : aucun contrôle interactif sans taquet ; zéro impossible sans dégrader le clavier
- **Gravité** : bruit pour 2 201 contrôles statiques (1 136 étiquettes, 731 rectangles, 334 images) ; voulu pour 23 voiles de fermeture
  (`*_rectRailVoile`, `*_dlgVoile`, `fil_/pla_lblPerimVoile`, `prj_imgExVoile` : TabIndex -1, une commande clavier équivalente existe) et
  2 étiquettes de la coupe (`cou_lblCase`, `cou_lblCaseB` : le rectangle dessous `cou_btnCase*` porte le clavier) ; à traiter : 104 galeries
  (AP-9) et 10 cibles techniques (AP-10).
- **Preuve** : `regles_studio.py` (2 340 = 2 340) ; libellé de Studio : « éléments interactifs » ; documentation : TabIndex -1 est le
  défaut des Label, Image, Icône et les retire de la navigation clavier, ce qui est le comportement attendu pour du texte et du décor.
- **Coût réel du seul correctif par propriété (TabIndex 0 partout)** : tableau du §0 : 506 → 2 846 arrêts (×5,6 ; ×5,7 sur Scr_Projets,
  58 → 328 ; ×8,3 sur Scr_LocauxTB, 35 → 290), avant multiplication par les lignes des galeries. Le clavier passerait sur chaque titre,
  trait et fond, avec un cadre de focus sur du décor : **rejeté** (WCAG 2.4.3 et 2.4.7 dégradés, rendu modifié).
- **Alternative la plus juste** : 1) AP-9 et AP-10 (−114, à essayer) ; 2) **E5** sur les rectangles et images décoratifs
  (TabIndex 0 + DisplayMode.Disabled + `DisabledFill = Fill`) : la documentation dit qu'un contrôle désactivé n'est pas dans la navigation
  clavier, et ces contrôles sont déjà masqués au lecteur d'écran par AccessibleLabel `""` ; si Studio cesse de les signaler et que le rendu
  est identique, −1 065 sans coût ; 3) réduire le nombre de contrôles (AP-11) ; 4) accepter et **documenter** le reste (étiquettes
  statiques ≈ 1 136) comme bruit, avec ce script comme garde-fou : critère « 0 contrôle interactif sans taquet » (`def_sans_tab` = 0,
  hors voiles listés). Pour les étiquettes statiques, E5 n'est **pas** proposé sans essai au Narrateur (risque d'annonce « indisponible »).
- **Effet visible** : aucun pour les voies 1, 2, 4.
- **Critère** : `regles_studio.py` : colonnes `def_sans_tab` = 0 ; Studio : taquets restants = statiques documentés.
- **Risque** : E5 non essayé : rendu des Disabled (DisabledFill des rectangles, aspect des images) à contrôler sur un contrôle.

### [AP-8] « Étiquette accessible manquante » (1 037) : tout est décor, conforme ; zéro possible seulement par changement de type
- **Gravité** : bruit (0 contrôle interactif concerné).
- **Preuve** : `regles_studio.py` : 730 rectangles et 304 images non cliquables ; documentation Microsoft : AccessibleLabel vide sur Image,
  Icône, Forme = masqué aux utilisateurs de lecteur d'écran. Donner un texte au décor ferait annoncer « séparateur », « fond »… : échec WCAG 1.1.1
  (technique d'échec F39 : alternative non vide sur une image à ignorer).
- **Correctif** (à essayer, E4) : rectangles décoratifs (sans OnSelect) → étiquette vide (`Label@2.5.1`, `Text ""`, mêmes X, Y, Width,
  Height, Fill, BorderColor, BorderThickness, Visible) : les étiquettes ne sont pas soumises à cette règle (comptes du §0) et un texte vide
  n'est rien annoncé. Source : brique `rect()` (`tools/miha.py:343`) quand aucun `OnSelect` n'est passé, plus les fonds créés par
  `_premier_plan` (`tools/miha.py:81`) ; −730. Images décoratives (304) : pas d'équivalent neutre connu → bruit documenté (ou E5 si Studio
  exempte les Disabled de cette règle aussi : non vérifié).
- **Effet visible** : aucun attendu (à vérifier sur un contrôle : `eta_rectEntete`).
- **Critère** : `regles_studio.py` : étiquette = 304 ; Studio idem.
- **Risque** : moyen (730 contrôles changent de type ; propriétés propres aux rectangles à reporter ; recollage des 21 écrans).

### [AP-9] 104 galeries sans TabIndex (89 contiennent des boutons focalisables)
- **Gravité** : mineur (taquet signalé) ; fonctionnement clavier actuel des 89 : non vérifié dans ce tour.
- **Preuve** : `regles_studio.py` ; seules 15 galeries ont `TabIndex: =0` (module Projets, `rounds/T21/F/t21_a.py:552`, `:776`, `:894`…).
- **Correctif à la source** : `'TabIndex': '=0'` dans les constructions de galerie (`gal()` de `tools/miha_t12.py` pour le rail, ex. `:387`,
  `gal()` de `rounds/T21/F/t21_b.py` et de `rounds/T23/B/t23_b.py`, galeries de `tools/miha_t12.py`), **après l'essai E2**.
- **Effet visible** : aucun ; au clavier, peut-être un arrêt de plus sur la galerie elle-même (annonce de son AccessibleLabel).
- **Critère** : taquet −104 ; en aperçu, Tab entre dans chaque galerie.
- **Risque** : faible ; à ne pas appliquer aux 15 galeries purement d'affichage si E2 montre un arrêt vide.

### [AP-10] Étiquettes 1 × 1 cibles de Select() : 3 mortes, 7 visibles
- **Gravité** : mineur.
- **Preuve** : `gar_btnCharger` (`Scr_Garde.yaml:139`), `loc_btnCharger` (`Scr_Local.yaml:924`), `inf_btnVoir` (`Scr_Influences.yaml:680`) :
  aucune `Select()` ne les vise (une seule occurrence de leur nom). `gar_btnCharger` relit 3 listes et `inf_btnVoir` 1 : 4 des 24 avertissements
  « lignes récupérées ». Les 7 autres (`cou_btnVoir`, `eta_btnCharger`, `eta_btnVoir`, `loc_btnExtra`, `loc_btnVoir`, `prm_btnCharger`,
  `uti_btnGo`) sont visées par `Select()` ; elles sont « visibles » (1 × 1, transparentes) : 1 taquet + 1 focus chacune.
- **Correctif à la source** : supprimer `tools/miha_t12.py:451` (gar), `:1165` (loc_btnCharger), `rounds/T13/A/a_t13.py:480` (inf_btnVoir) ;
  pour les 7 autres, `Visible='=false'` dans leurs appels `lbl(...)` (`tools/miha_t12.py:660`, `:848`, `:849`, `:1166`, `:1167`,
  `:1296` uti_btnGo ; `rounds/T20/F/t20.py:566` prm_btnCharger) **après l'essai E3** (Select sur un contrôle masqué).
- **Effet visible** : aucun.
- **Critère** : 3 contrôles en moins ; « lignes récupérées » −4 ; si E3 réussit, taquet −7 et focus −7 ; essais de chargement des écrans Étage,
  Local, Coupe, Utilisation, Paramètres inchangés.
- **Risque** : nul pour les 3 mortes ; pour les 7, celui d'E3.

### [AP-11] Trop de contrôles : 9 écrans ; l'en-tête et le rail communs pèsent 64 contrôles par écran
- **Gravité** : mineur (performance et temps d'édition dans Studio ; aucun défaut visible).
- **Preuve** : contrôles hors modèles de galerie : Projets 238, ProjAtlas 174, LocauxTB 172, ProjFile 165, ProjPlanning 160, ProjMaj 150,
  Local 115, Étage 110, Coupe 90, puis 83 (Historique, Influences) : le seuil de Studio se situe entre 84 et 90 hors modèles
  (**hypothèse** cohérente avec « 9 écrans » ; seuil exact non vérifié). Budget DECISIONS §E : ≤ 80. Éléments communs (en-tête, fil,
  recherche, rail, message, résultats) : 64 contrôles (47 hors modèles) sur 18 écrans, soit 1 076 contrôles et 1 667 des 4 597 alertes
  d'accessibilité (859 taquets, 285 focus, 523 étiquettes).
- **Correctif** : sans changement de rendu et sans risque immédiat : AP-10 (−3) ; plus tard (à planifier avec Anand) : un composant
  d'en-tête et de rail (une instance par écran : −46 contrôles hors modèles par écran ; Local 69, Étage 64, Coupe 44 sous le seuil ;
  les 6 écrans de données Projets et Locaux resteraient au-dessus). Comptage des contrôles internes d'un composant par le vérificateur : non vérifié.
- **Effet visible** : aucun (si le composant reproduit l'en-tête à l'identique).
- **Critère** : `regles_studio.py` colonne `hors_galerie` ; Studio « Trop de contrôles » ≤ 6 après composant.
- **Risque** : élevé pour le composant (collage YAML d'un composant, propriétés de comportement, rail animé) : pas dans ce lot.

### [AP-12] Saisies du formulaire Projets sans DelayOutput (Studio : 6 « entrée de texte inefficace »)
- **Gravité** : mineur.
- **Preuve** : `DelayOutput: =false` sur 10 saisies de `Scr_ProjMaj` (`:558`, `:606`…) ; `pmj_txtBudget`, `Estim`, `Engage`, `Facture`, `Debut`,
  `Fin` sont lues 25 à 27 fois (`.Text`), dont les 3 étiquettes cachées de calcul (`pmj_lblCalcBloque` 6 374 caractères, `pmj_lblCalcPoints`,
  `pmj_lblCalcNotes`) qui reconstruisent chacune la table des 7 champs à chaque frappe. Source `rounds/T21/F/t21_a.py:1549` ; choix voulu en
  T20 (`rounds/T20/B/PROPOSITION.md:42` : retard possible de 0,5 s de `.Text` au clic).
- **Correctif** : **à essayer (E7)** : `DelayOutput: =true` sur ces 6 seulement si un clic immédiat sur le bouton suivant lit bien la dernière
  frappe ; sinon garder `false` et classer en bruit justifié.
- **Effet visible** : aucun (mise à jour des contrôles de saisie 0,5 s après la frappe).
- **Critère** : E7 concluant → Studio « entrée inefficace » = 0.
- **Risque** : valeur incomplète enregistrée si E7 est mal conduit : ne rien écrire dans SharePoint pendant l'essai.

### [AP-13] 16 `CountRows(galerie.AllItems)` au lieu de `galerie.AllItemsCount`
- **Gravité** : mineur.
- **Preuve** : `Scr_LocauxTB.yaml:600` (`CountRows(ltb_galSites.AllItems)`, 8 fois), `ltb_galRE` ×2, `ltb_galCor`, `pla_galPerim`, `fil_galPerim`,
  `atl_galProjets`, `eta_galServices`, `cou_galCarte` = 16 (= Studio).
- **Correctif à la source** : `rounds/T23/B/t23_b.py:422`, `:821`, `:994` ; `rounds/T21/F/t21_b.py:266`, `:1006` ; `tools/miha_t12.py:648`,
  `:843` : écrire `<galerie>.AllItemsCount`.
- **Effet visible** : aucun. **Critère** : `grep -c "CountRows([a-z]*_gal[A-Za-z0-9]*.AllItems)"` = 0 ; Studio 0.
- **Risque** : faible (`AllItemsCount` proposé par Studio lui-même pour Gallery@2.15.0).

### [AP-14] 4 lectures SharePoint successives à l'ouverture du module Projets
- **Gravité** : mineur (gain estimé, non mesuré).
- **Preuve** : `ProjetsCharger` (App.Formulas.en.pfx:475 ; source `rounds/T21/F/t21_a.py:337`) enchaîne sans `Concurrent` : 'Liste des projets'
  (276), 'Journal des modifications des projets', 'Exports MIHA' (justificatifs), 'MIHA - Paramètres' — lectures indépendantes.
- **Correctif à la source** : `Concurrent(...)` sur les 4 `IfError(ClearCollect(...))`, avec une variable d'erreur distincte par branche
  (aucune branche ne doit écrire la même variable), puis le calcul.
- **Effet visible** : aucun (ouverture plus rapide d'environ 3 allers-retours réseau ; à mesurer : `gProjMs` sur le modèle de `gLocMs`).
- **Critère** : temps d'ouverture de Scr_Projets avant / après, appli publiée ; `essai_a.py` vert.
- **Risque** : moyen (ordre des messages d'erreur).

### [AP-15] Variables posées jamais lues (Studio : 8)
- **Gravité** : mineur.
- **Preuve** : `variables.py` : `gAnim` (`tools/miha_t12.py:219`, `:465`), `gEtageOk` (`rounds/T15/F/t15.py:93-94`), `gProjExportLu`
  (`rounds/T21/F/t21_a.py:372`), `gProjJustifPartiel` (`t21_a.py:346`) ; mesures de temps `gMsCharge` (`miha_t12.py:433`), `gMsCarte` (`:596`),
  `gMsEtage` (`:679`), `gMsEl` (`rounds/T13/B/t13b.py:78`) = 8, comme Studio. (`O` signalé par le script : faux positif, champ d'un
  enregistrement dans `prm_btnCharger`.) `gAnim` n'est plus lu : la bascule d'animation de DECISIONS §C.5 n'existe plus ; les SVG gardent
  `prefers-reduced-motion` (10 occurrences, 0 `infinite`).
- **Correctif à la source** : retirer les `Set` des 4 premières ; pour les 4 `gMs*`, soit les retirer, soit les afficher dans le panneau
  « Méthode » (choix d'Anand ; ce sont les mesures du plan T23 C).
- **Effet visible** : aucun. **Critère** : Studio « Variable non utilisée » = 0 (ou 4 si les mesures sont gardées). **Risque** : nul.

### [AP-16] « Collection initialisée mais jamais utilisée » (Studio : 7, liste incomplète)
- **Gravité** : mineur / bruit.
- **Preuve** : `loc_btnAction` (cité par Studio) remplit `colServSite` et ne la lit que dans la même formule (`Scr_Local.yaml:168`) ;
  `eta_btnUtil` (cité) remplit `colUtil`, qui **est** lue sur `Scr_Utilisation` (`Scr_Utilisation.yaml:278`, `Items: =colUtil`) : faux positif
  de Studio. « App ×3 » : parmi les collections tampons des fonctions (`colLocSrc`, `colLocIdxSrc`, `colLocJourSrc`, `colProjSrc`, `colProjJSrc`,
  `colProjXSrc`, `colParamSrc`), lues dans la même fonction puis vidées : lesquelles, non vérifié.
- **Correctif à la source** : `colServSite` → `With({servSite: Distinct(...)}, …)` dans `rounds/T13/A/a_t13.py:229-234` ; le reste : bruit.
- **Effet visible** : aucun. **Critère** : −1 au moins. **Risque** : faible.

### [AP-17] Images cliquables sans couleur de focus explicite (4)
- **Gravité** : mineur.
- **Preuve** : `cou_imgCarteFermer`, `eta_imgPlan`, `loc_imgPlan`, `loc_imgBascule` : TabIndex 0, ni `FocusedBorderThickness` ni
  `FocusedBorderColor` (non signalées par Studio : épaisseur par défaut non nulle) ; couleur par défaut indépendante du thème : contraste non vérifié.
- **Correctif à la source** : `FocusedBorderThickness='=2', FocusedBorderColor='=gPal.Focus'` dans les appels `img(...)` correspondants
  (`tools/miha_t12.py:703` pour les plans ; `loc_imgBascule` et `cou_imgCarteFermer` : générateur à confirmer par grep).
- **Effet visible** : cadre de focus aux couleurs du thème. **Critère** : propriétés posées. **Risque** : nul.

### [AP-18] Vert d'accent sur fond « Actif » : 4,45:1 (filtres et lignes choisis, mode clair)
- **Gravité** : mineur (0,05 sous le seuil).
- **Preuve** : `contrastes.py` : `#007A75` sur `#E0F1EF` (App.Formulas.en.pfx:13, :51) : `ele_lblDisc`, `eta_lblNivCode`, `his_lblRub`,
  `his_lblSrc`, `his_lblAn`, `inf_lblCode`, `loc_lblLNum` (état choisi).
- **Correctif à la source** (au choix d'Anand) : `tools/miha.py:111` `EXTRA_CLAIR 'Actif': '#E6F4F3'` (= Sélection ; 4,60:1, Encre2 5,83:1).
- **Effet visible** : **oui**, fond de sélection à peine plus clair en mode clair. **Critère** : `contrastes.py` sans paire < 4,5. **Risque** : nul.

### [AP-19] Nom accessible qui ne contient pas le texte affiché (WCAG 2.5.3, commande vocale)
- **Gravité** : mineur.
- **Preuve** (noms constants seulement ; noms calculés non vérifiés) : `pmj_btnRejouer` « Réessayer d'écrire les lignes… » / affiché
  « Réessayer le journal » ; `pla_btnVoirSans` / « Afficher la liste » ; `prj_btnGrHors` / « Voir la file » ; `prj_btnExRelire` /
  « Actualiser » ; `uti_btnTous` / « Appliquer à tous » ; `atl_btnPilotage` / « Montants consolidés : Pilotage ».
- **Correctif à la source** : faire commencer l'AccessibleLabel par le texte affiché (ex. « Réessayer le journal : écrire les lignes manquantes »)
  dans `rounds/T21/F/t21_a.py` (btn_cadre Rejouer), `t21_b.py` (pla, atl), `t21_a.py` (prj), `tools/miha_t12.py` (uti_btnTous).
- **Effet visible** : aucun. **Critère** : texte affiché inclus dans le nom. **Risque** : nul.

### [AP-20] « Les lignes récupérées… » (24) : lectures de listes entières, toutes très sous la limite
- **Gravité** : bruit.
- **Preuve** : `ClearCollect` sans filtre de 'Liste des pôles' (8 éléments), 'Liste des sites' (108), 'Helora - Business Units' (402) sur
  Scr_Garde (OnVisible, `gar_lblReessayer`, `gar_btnCharger`) = 9 ; 'REF_Influences_Externes_RGIE_COMPLETE' (68) dans Scr_Local, `loc_btnVoir`,
  `loc_btnExtra`, Scr_Influences, `inf_btnVoir` = 5 ; listes BIM et 'HEL-ELEMENT-FILES' (2 à 130) dans Scr_Elements et `ele_lblVoisin` = 10.
  Limite de l'appli : 2 000 (`ProjLimiteLignes`, App.Formulas.en.pfx:400). `LocCharger` contrôle déjà ce seuil pour les BU.
- **Correctif** : aucun ; 4 disparaissent avec AP-10. **Effet visible** : aucun. **Risque** : nul (à revoir si une liste approche 2 000).

### [AP-21] Groupe de 6 avertissements (titre non relu) : boucles ForAll contenant Patch ou Collect
- **Gravité** : bruit justifié (5 sur 6 identifiés).
- **Preuve** : `uti_btnGo`, `rel_btnEcrire`, `pmj_btnEnregistrer`, `pmj_btnRejouer` : écritures SharePoint ligne à ligne sous `IfError`
  (journal fiable, DECISIONS §A.1) ; `inf_lblNormales` : `Patch` d'une collection locale dans `ForAll` ; `Scr_Bordereau.OnVisible` : `Collect`
  dans `ForAll`. Libellé exact de la règle : non relevé.
- **Correctif** : aucun pour les écritures (le traitement d'erreur par ligne est voulu) ; `inf_lblNormales` → `UpdateIf` possible (gain négligeable).

### [AP-22] 22 médias inutilisés (héritage V2) et 2 minuteries sur Scr_Projets
- **Gravité** : bruit / mineur.
- **Preuve** : relevé Studio (22) ; `prj_tmrExport` (Duration 5 000, Repeat, démarre seulement si le panneau d'export est ouvert et l'export
  « En cours ») et `prj_tmrCharge` : 2 minuteries pour un budget de 1 (DECISIONS §E), justifié.
- **Correctif** : médias : Studio > Médias, supprimer les 22 signalés après en avoir gardé une copie (réglage Studio, sans effet sur la V2,
  appli distincte) ; gain de taille du paquet non mesuré. Minuteries : aucun.

### [AP-23] Scr_Garde : chargement correct, durée minimale voulue
- **Gravité** : bruit (constat de conformité).
- **Preuve** : `Scr_Garde.yaml:6-15` : 3 lectures en `Concurrent`, relance seulement si une collection est vide ; `gar_tmrMin` 2 600 ms puis
  400 ms tant que le chargement n'est pas fini ; aucune formule nommée ne dépend d'une source ou d'une variable (constantes seules :
  `GardeImg` 9,9 ko, `AtlFondD` 17 ko) ; 5 définitions jamais référencées (`EtageNorme`, `TLocDefauts`, `LocPole`, `LocEtage`, `LocPoles`).
- **Correctif** : aucun pour la garde (2,6 s = choix de conception §H.5 ; la raccourcir serait un changement visible) ; les 5 définitions mortes
  relèvent du rôle CODE.

---

## Essais à faire dans Studio, un contrôle chaque fois (pour le coordinateur)
| essai | contrôle | manipulation | résultat attendu / décision |
|---|---|---|---|
| E1 | `gar_lblTitre` | `FocusedBorderThickness = 2` | alerte focus disparue pour lui ; en aperçu, clic sur le titre : aucun cadre. Si un cadre apparaît sur une étiquette non focalisable, limiter AP-3 aux étiquettes TabIndex 0 (53) |
| E2 | `pol_galPoles` (ou une galerie du rail) | `TabIndex = 0` | taquet disparu ; en aperçu, Tab : la galerie ajoute-t-elle un arrêt avant sa première ligne ? Le Narrateur annonce-t-il son AccessibleLabel ? → décide AP-9 |
| E3 | `eta_btnCharger` | `Visible = false` | ouvrir un étage : il se charge toujours (Select sur un contrôle masqué) → décide AP-10 pour les 7 |
| E4 | `eta_rectEntete` | remplacer par une étiquette, `Text ""`, mêmes position, taille, Fill | rendu identique ; alerte étiquette disparue ; focus (avec épaisseur 2) absent → décide AP-8 |
| E5 | `gar_imgGarde` puis `eta_rectEntete` | `TabIndex = 0`, `DisplayMode = Disabled` (+ `DisabledFill = Fill` pour le rectangle) | taquet (et étiquette ?) disparus ; Tab ne s'y arrête pas ; rendu identique → décide la voie 2 d'AP-7 ; sur `gar_lblSignature`, écouter le Narrateur avant toute extension aux étiquettes |
| E6 | `Scr_ProjMaj` après AP-6 | Tab depuis l'ouverture | relever l'ordre réel ; accepter ou demander un conteneur |
| E7 | `pmj_txtBudget` | `DelayOutput = true`, taper puis cliquer aussitôt sur un autre champ, lire la valeur relue (sans enregistrer) | dernière frappe présente → AP-12 |

## Hors périmètre AP, signalé aux autres rôles
- Écart de 3 « étiquettes manquantes » (1 037 contre 1 034) : contrôle ou composant présent dans Studio et absent du dépôt ? (coordinateur)
- `colIdxServ` (recherche d'en-tête, 14 écrans) et `colLocIdxSrc` (tableau de bord) lisent les mêmes lignes « Service » de l'index (SP).

## Références (documentation Microsoft lue le 10/12, en texte)
- Propriétés d'accessibilité : https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/properties-accessibility
  (AccessibleLabel vide masque Image, Icône, Forme ; TabIndex 0 ou -1 recommandés ; -1 par défaut pour Label, Image, Icône ; Visible false
  ou Disabled = hors navigation clavier).
- Vérificateur d'accessibilité : https://learn.microsoft.com/en-gb/power-apps/maker/canvas-apps/accessibility-checker
  (« Check the order » = TabIndex > 0 ; étiquette manquante définie pour les contrôles interactifs ; focus quand l'épaisseur vaut 0).
- Masquer du contenu aux technologies d'assistance : https://learn.microsoft.com/en-gb/power-apps/maker/canvas-apps/accessible-apps-content-visibility
- Navigation clavier : https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/accessibility-keyboard-navigation
  (TabIndex > 0 parcourus avant les 0 ; ordre par défaut selon la position).

## Résumé (10 lignes)
1. Les 4 règles d'accessibilité de Studio sont reconstituées à l'unité (taquet 2 340, focus 1 204, ordre 16 ; étiquette 1 034/1 037) : elles visent tout Label, Rectangle, Image, Galerie, interactif ou non ; seul `Visible = false` en exempte.
2. Vrais défauts WCAG : focus invisible en sombre sur les 6 boutons d'écriture (AP-1, 1,0:1), texte des boutons verts à 2,90:1 en clair (AP-2), 53 étiquettes cliquables sans cadre de focus (AP-3), texte orange à 4,06–4,42:1 en clair (AP-4).
3. Correctifs sûrs à la source : couleur de focus des 4 appels `bouton()`, `SurAccent` clair blanc (`miha_t12.py:14`), focus par défaut dans `lbl()`, jeton `ChaudTexte`, suppression de `ORDRE_TAB` (`t21_a.py:1665`).
4. Effet : « focus non visible » 1 204 → 0 et « ordre » 16 → 0 ; AP-2 et AP-4 changent des couleurs (validation d'Anand).
5. « Taquet manquant » : 0 contrôle interactif sans taquet ; TabIndex 0 partout ferait passer de 506 à 2 846 arrêts (×5,6) : rejeté ; voie proposée : galeries, cibles masquées, décor TabIndex 0 + Disabled (essais E2, E3, E5), le reste documenté.
6. « Étiquette manquante » : 100 % décor, conforme à la doc (AccessibleLabel vide = masqué) ; zéro possible seulement en changeant les 730 rectangles en étiquettes vides (E4) ; 304 images restent.
7. Scr_LocauxTB : l'onglet est un champ de `gLocNav`, donc chaque clic d'onglet recalcule 122 propriétés et 10 galeries ; « Services » lit l'index et filtre ligne à ligne ; mesurer (`gLocIdxMs`) puis séparer `gLocVue` et mettre en cache (AP-5).
8. Performances mineures : 16 `AllItemsCount`, 4 lectures Projets à mettre en `Concurrent`, 8 variables mortes, 3 contrôles morts, DelayOutput à essayer, 9 écrans trop chargés dont 64 contrôles communs par écran (composant : plus tard).
9. Bruit justifié : lignes récupérées (listes ≤ 402 éléments), ForAll + Patch voulus, 2 minuteries, garde à 2,6 s ; 22 médias à retirer dans Studio.
10. Scripts relançables dans `rounds/T25/AP/` (inventaire, règles, simulation, contrastes, variables) servent de critère d'acceptation après régénération ; 7 essais d'un contrôle (E1 à E7) décident du reste.
