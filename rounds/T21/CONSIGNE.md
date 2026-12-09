# T21 — Module Projets, lot 2 : le module complet (construction dans MIHA) — 9 décembre 2026 (23 h 25)

Appli Power Apps MIHA, dossier `/home/claude/norah`. Français, sans emoji, **rien d'inventé**. Anand dort : personne ne
répond aux questions cette nuit. Une question qui bloque se tranche par l'option la plus prudente, écrite dans
`PROPOSITION.md` (section « Décisions prises sans Anand »).

## Ce qui existe (lot 1, collé et enregistré dans Studio à 23 h 12)
- Générateur : `python3 tools/miha_t20.py` → `v9/` (16 écrans, App.Formulas en/fr). Module lot 1 : `rounds/T20/F/t20.py`
  (garde à 6 nœuds, rail avec Projets à l'ordre 6, `Scr_Projets` minimal, `Scr_ProjParam` complet, fonctions `Param…`,
  collection `colParam` lue dans `Scr_ProjParam`). Lire `rounds/T20/CONSIGNE.md` (contrat de code, réponses d'Anand) et
  `rounds/T20/F/t20.py` (en-tête, rail, voile, styles : à réutiliser, pas à recopier en moins bien).
- SharePoint (site masterplan) : « MIHA - Paramètres » (10 lignes, `AdresseMIHA` renseignée : adresse de lecture de l'appli),
  « Journal des modifications des projets » (2 lignes, toutes deux fictives ; colonnes Nature et « Mise à jour » (nom interne
  Lot) indexées), « Exports MIHA » (bibliothèque : dossiers Exports, Justificatifs), « Journal des exports » (0 ligne).
  Schéma : `rounds/T18/C/SCHEMA_SHAREPOINT.md`. Groupes SharePoint et compte de service : **pas encore créés**.
- **Aucun flux Power Automate n'existe pour l'export ni pour le dépôt de justificatif.** Power Apps ne peut pas appeler un flux
  absent (formule en erreur). Donc : bouton d'export et dépôt de justificatif présents, **honnêtes** (« le flux d'export n'est pas
  encore installé »), sans appel de flux, et une spécification de chaque flux à part (voir table A). Le flux de nuit des totaux
  BU existe (Anand) et ne concerne pas ce lot.

## Décisions d'Anand à respecter (rounds/T17/ARBITRAGE.md, rounds/T18/CONSIGNE.md, rounds/T18/A/CONFRONTATION.md)
- Rien d'inventé en financier ; couverture n/N partout ; vide ≠ 0 € ; règles R1–R6 (T17 ARBITRAGE §4) ; points d'attention
  A à D (T18 A CONFRONTATION §2) avec les seuils lus dans « MIHA - Paramètres » (jamais en dur).
- Moins dense. **Pilotage par hôpital = écran central.** Clic sur un hôpital (ou un bassin) → ses projets, **groupés par phase,
  phase lisible** (crans de B + mot). La fiche projet est remplacée par une **vue projet dans le panneau** (onglets Journal,
  Justificatifs, Dates et suivi). Journal par blocs « Mise à jour du jj/mm/aaaa à hh:mm · n changements » ; le mot « Lot »
  n'apparaît jamais à l'écran. Nature obligatoire dans MIHA (6 valeurs). Justificatif **demandé, jamais obligatoire** ; **tout
  le monde** peut en déposer. Seuls ceux qui ont le droit d'écrire dans « Liste des projets » changent les montants.
- Planning : Début et Fin couvrent tout le projet ; fin dépassée **seulement signalée** (« date à vérifier, ce n'est pas
  forcément un retard ») ; clôturés depuis peu montrés (paramètre `ClotureRecenteMois`, 12) ; **pas de dates de phase** ;
  projets sans dates comptés, jamais dessinés ; horizon `PlanningHorizonMois` (0 = calé sur les dates).
- Export : **un seul** export (classeur A4 + PDF du même bouton, nom du lanceur sur la garde) ; le classeur v2 reste tel quel.
- Quitter Projets vers un métier patrimonial → choix du pôle (déjà fait au lot 1). Filtres du module dans `gProj`, jamais `gNav`.
- Administrateurs : Top direction, directeur financier, chef du bureau d'études, Anand Reckem.

## Données réelles (lecture seule ; relevé SharePoint du 9/12 23 h 20)
« Liste des projets » (GUID 48bd01e4-f0bb-4303-9608-c56fe1627457, 276 lignes, **déjà source de données de l'appli**). Noms
affichés (Power Apps) | internes : Project_ID|Title (Power Apps : `Title`), NumFM|field_3, Description|field_4,
Statut|field_5 (Choix), Site|Site (Recherche → « Liste des sites », `Site.Value` = code : CHJ, CHL, CHN, CHT, KEN, CON, CHW, HEL,
LNI), Début|D_x00e9_but, Fin, 'Budget TVAC', 'Estimation revue TVAC', 'Engagé réel TVAC', 'Facturé TVAC' (Monnaie),
'Suivi budgétaire au', 'Source du suivi', 'Nature de ligne' (Choix : Projet 267, Sous-total site 8, Total bassin 1),
'Projet Par', Budget (Choix), 'Montant initial', 'Montant Final' (vides). Aucune colonne indexée : 276 lignes, chargement
entier (`Filter(…, 'Nature de ligne'.Value = "Projet")`).
« Journal des modifications des projets » (GUID 441eade8-7fbc-423a-be4a-220095455aba) : Titre|Title, Projet (Recherche →
Liste des projets), 'Date du fichier de contrôle budgétaire', 'Date de l’événement' (apostrophe typographique dans le nom
affiché : vérifier), Site (Texte), 'Champ modifié', 'Ancienne valeur', 'Nouvelle valeur' (Texte), Motif (Note), 'Fichier de
contrôle budgétaire' (Texte), 'Donnée fictive' (Oui/Non), Nature (Choix, indexée), 'Mise à jour' (nom interne Lot, indexée).
« Exports MIHA » (GUID 49ab53b5-b06b-4879-8739-6c6eb904f131) : Nom, Titre, 'Type de fichier' (Choix, indexée), Projet
(Recherche, indexée), 'Mise à jour' (MiseAJour, indexée), Nature, 'Date du document', Description (DescriptionDoc), 'Export n°',
'Suivi budgétaire au', 'Version du modèle', Contrôle.
« Journal des exports » (GUID 6f07b758-0a56-4777-9e09-184fd2e59b52, 0 ligne) : colonnes du schéma §2 ; 'Adresse du lanceur'
indexée.
Fichiers : `rounds/T17/data/` (119 projets en cours avec site, ville, bassin, phase, montants ; dates des 37 ; suivi des 70 ;
carte), totaux de référence dans `rounds/T17/CONSIGNE.md` et `rounds/T17/ARBITRAGE.md` §4 (écart +5 744 718 € sur 12,
engagement 57,5 % sur 41, facturation 15,5 % sur 45 ; A 3, B 10, C 2, D 13). Bassins : Est = CHJ, CHL, CHN, CHT ; Ouest = KEN,
CON, CHW, LNI ; HEL non ventilé (table fixe dans App.Formulas, pas une donnée financière).

## Contrat commun aux deux tables (à respecter exactement, sinon la fusion casse)
- **Table A possède la couche de données et de calcul** (App.Formulas + chargement). Noms réservés à A :
  `colProj` (une ligne par projet de nature Projet : `{ID, Num, FM, Intitule, Phase, Site, Bassin, Budget, Estim, Engage,
  Facture, Debut, Fin, SuiviAu, Source, Le}` — montants Blank si vides, jamais 0), `colProjJournal`, `colProjJustif`,
  `gProj` (`{Site, Bassin, Phase, Regle, Vue}`), `gProjLu` (date de lecture), `gProjEtat` (`""`, `"lecture"`, `"pret"`,
  `"erreur"`), la fonction de chargement unique `ProjetsCharger` (comportement : si `gProjEtat <> "pret"` ou demande « Relire »,
  lit les trois listes et `colParam` avec `IfError`), les fonctions `ProjPhaseRang(phase)`, `ProjCrans(phase)` (0 à 4),
  `ProjEnCours(phase)`, `ProjRegle(lettre, p)` (A à D, seuils lus par `ParamNombre`), `ProjBassin(site)`, `ProjMontant(v)`
  (affichage € ou « non renseigné »), `ProjCouv(n, N)` (« n/N renseignés »). A peut ajouter d'autres noms préfixés `Proj`.
- **Table B consomme ce contrat** (sans le redéfinir) et n'ajoute que des noms préfixés `Pla`, `Atl`, `Fil` (fonctions de
  dessin `PlaSvg…`, `AtlCarteSvg…`, etc.). Au tour 1, B écrit contre le contrat ; son essai peut charger un **bouchon** de la
  couche A (fichier `B/bouchon_a.py`, jamais livré à l'arbitre) ; au tour 2, B s'essaie avec le vrai `A/t21_a.py`.
- Navigation : `Scr_Projets` (pilotage, vue projet dans le panneau) est à A ; `Scr_ProjPlanning`, `Scr_ProjAtlas`,
  `Scr_ProjFile` sont à B. Ouvrir un projet depuis B :
  `Navigate(Scr_Projets, ScreenTransition.None, {locProjet: <n° (Title)>, locOnglet: "dates"|"journal", locRetour: "planning"|"atlas"|"file"})`.
  Barre de vues commune « Pilotage · Atlas · Planning · File de travail » (A la dessine en fonction partagée ou chaque écran la
  dessine à l'identique : décidez au tour 1, unifiez au tour 2). Préfixes de contrôles : A `prj` (Scr_Projets), `pmj` (mise à
  jour, si écran à part), B `pla`, `atl`, `fil`. `prm` reste à Scr_ProjParam (A peut le retoucher pour lire `ProjetsCharger`).
- Écritures permises : **A seulement**, `Patch` sur « Liste des projets » (les champs mis à jour) et « Journal des
  modifications des projets » (une ligne par champ changé, même « Mise à jour » `aaaammjj-hhmmss-nnn`), avec relecture de
  `'Modifié'` avant d'écrire (conflit), `IfError`, droits par `DataSourceInfo('Liste des projets', DataSourceInfo.EditPermission)`.
  B n'écrit rien. Aucune autre écriture.

## Table A — « Pilotage, vue projet, mise à jour, export » (`rounds/T21/A/`)
Profils ECC (à lire et appliquer, écrits en tête de PROPOSITION.md) : agent `code-architect`, agent `a11y-architect`,
skill `frontend-design-direction`. Experts associés : **gestion financière** (règles, couverture, piste d'audit du journal,
séparation des tâches) et **top management** (lecture en 10 secondes, décision) : appliquez leur regard dès le tour 1 ; leurs
avis écrits arrivent avant le tour 2.
1. Couche données et calcul (contrat ci-dessus), chargement à l'entrée du module, bouton « Relire », états chargement / erreur.
2. `Scr_Projets` devient le **Pilotage** (remplace l'accueil du lot 1) : d'après `rounds/T18/A/v2_A1…A2c` et
   `rounds/T18/A/PROPOSITION.md` / `CONFRONTATION.md`. Tableau des hôpitaux à 4 colonnes (bassins, hôpitaux, total), onglets
   de phase, panneau de droite : groupe (phases, 4 montants n/N, points d'attention A–D cliquables) **ou** projets de
   l'hôpital groupés par phase **ou** vue projet (`locProjet`). Barre de vues active (vers les écrans de B), bouton
   Paramètres, bouton d'export.
3. **Vue projet** (panneau) : identité (n°, intitulé, site, phase, N° FM), 4 montants avec état, onglets Journal (blocs de mise
   à jour, ligne fictive marquée et exclue), Justificatifs (lecture de « Exports MIHA » filtrée par projet ; dépôt : honnête,
   flux absent), Dates et suivi (Début, Fin, fin dépassée signalée, suivi au, source). Retour vers l'écran d'origine (`locRetour`).
4. **Mise à jour** (encodeur) : formulaire (480 px ou écran `pmj`) : 4 montants, phase, Début, Fin, Nature (obligatoire),
   motif, date de l'événement, fichier de contrôle ; « avant » relu au moment d'écrire ; une ligne de journal par champ changé ;
   justificatif rappelé « demandé, jamais obligatoire ». Lecture seule sans bouton pour qui n'a pas le droit.
5. **Export** : bouton et panneau aux 5 états de T18 A §4.4, lus dans « Journal des exports » (0 ligne aujourd'hui) ; le
   lancement n'appelle aucun flux ce lot (« flux d'export pas encore installé ») ; livrer `SPEC_FLUX_EXPORT.md` et
   `SPEC_FLUX_JUSTIFICATIF.md` (déclencheur Power Apps V2, entrées, étapes, connexions, réponse, ce que l'arbitre devra coller
   dans l'appli quand le flux existera).

## Table B — « Planning, Atlas, File de travail » (`rounds/T21/B/`)
Profils ECC : agent `code-reviewer`, agent `silent-failure-hunter`, skill `production-scheduling`, références dataviz
`/tmp/skills/dataviz/references/choosing-a-form.md`, `anti-patterns.md`, `color-formula.md`. Experts associés : les mêmes
(gestion financière, top management).
1. `Scr_ProjPlanning` : le planning v3 de `rounds/T18/B/` (planning.html, PNG `planning_v3_*`, PROPOSITION et CONFRONTATION) :
   galerie, une ligne par projet daté avec un petit SVG, crans de phase + mot, repère aujourd'hui, regroupement, filtres
   `gProj`, compteur des projets sans dates, fin dépassée signalée, clôturés depuis peu, horizon paramétré ; clic = vue projet.
2. `Scr_ProjAtlas` : la carte de T17 (`rounds/T17/C/` : `CarteProjetsSvg.fr.pfx`, `carte.py`, `PROPOSITION.md` §carte), une bulle
   par hôpital, clic = filtre `gProj.Site`, second clic = retrait, liste des projets filtrés, couverture n/N.
3. `Scr_ProjFile` : file de travail (T17 ARBITRAGE §6 : Budget à encoder, Jamais suivi, Écarts, Dépassements, À vérifier, Sans
   dates, FM provisoire, Tous) : comptes **calculés** (jamais en dur), liste, clic = vue projet.

## Code (contrat, comme T20)
- Ne modifiez pas `tools/`, `v9/`, `rounds/T20/`. Livrez dans `rounds/T21/<lettre>/` :
  - `t21_<lettre>.py` : `formules(en) -> en` (appliqué après `T20.formules`, A puis B), `ecran(nom, yaml) -> yaml` (retouches
    exactes des écrans existants avec `assert`, sinon texte inchangé), `nouveaux() -> [(nom, yaml)]` (un écran du même nom
    qu'un écran de T20 le **remplace** : c'est le cas de `Scr_Projets` pour A). Réutilisez `rounds/T20/F/t20.py` (import par
    chemin, comme `tools/miha_t20.py` le fait avec `_charge`).
  - `essai_<lettre>.py` : régénère v9 en mémoire avec `tools/miha_t20.py` (`ecrans()`, `formules()`) et vérifie l'égalité avec
    `v9/` ; applique le module ; vérifie : YAML valide ; `fxcheck` ok et `to_fr` sur toutes les formules nouvelles ou
    modifiées et sur App.Formulas ; noms de contrôles uniques dans toute l'appli ; branches `IfError` de même type ;
    formules en bloc `|-` ; aucune navigation vers un écran inexistant ; aucun montant ni compte écrit en dur (cherchez les
    nombres des totaux de référence dans le code : aucun ne doit y être) ; `Patch` seulement là où le contrat le permet ;
    contrat respecté (noms réservés) ; finit par « Résultat : OK ».
  - `PROPOSITION.md` : profils appliqués, choix, géométrie (x, y, w, h) sur 1366 × 768, textes exacts, états (chargement, vide,
    erreur de lecture, erreur d'écriture, conflit, lecture seule), calculs (formule et résultat sur les données de
    `rounds/T17/data/`, qui doivent retrouver les totaux de référence), risques (délégation, performance de la galerie, taille
    du SVG), ce que l'arbitre doit faire dans Studio (sources à ajouter, ordre de collage).
  - Maquettes PNG rendues depuis votre YAML (outils de rendu de `rounds/T20/A/rendu_a.py` ou `rounds/T13/A/rendu.py`, données
    réelles de `rounds/T17/data/`) en sombre et au moins une en clair, **regardées** avant de livrer.
- Syntaxe en-US dans le générateur (`T.to_fr` convertit). Écran 1366 × 768. Style MIHA tel qu'il est (`gPal`, icônes trait,
  en-tête et rail communs). Accessibilité : `AccessibleLabel`, ordre de tabulation, focus visible.

## Interdits
Écrire seulement dans `rounds/T21/<lettre>/`. Pas de navigateur, pas de Power Apps, pas de SharePoint, pas de publication.
Pas de question à Anand. Termine par un résumé de 10 lignes.

## Relevés de l'arbitre dans Studio (10/12, 00 h 20 – 00 h 35), pour le tour 2
- Réglages de l'appli : « Nouveau moteur d'analyse et nouvelles fonctions définies par l'utilisateur » **activé** ; « Types
  définis par l'utilisateur » **activé** ; **limite de lignes de données = 2000** (donc `ProjLimiteLignes = 2000`, pas 500) ;
  enregistrement automatique toutes les 2 minutes **activé** (tout collage est enregistré dans le brouillon ; seule la
  publication touche les utilisateurs).
- Essai dans App.Formulas (FR), puis retiré : `TTestMiha := Type({A: Number; B: Date});;`,
  `TestMihaFx(t: TTestMiha): Number = t.A + 1;;`, `TestMihaVoid(x: Boolean): Void = {If(x; Set(gTestMiha; 1));; Set(gTestMiha2; TestMihaFx({A: 1; B: Today()}))};;`
  → **acceptés, sans erreur** (type, paramètre typé, fonction de comportement `Void` avec bloc `{…;; …}`).
- Le réglage « gestion des erreurs au niveau des formules » n'apparaît plus dans les réglages (fonction générale) : `IfError`,
  `FirstError` fonctionnent déjà dans l'appli.
- Flux de nuit des totaux BU : a tourné à 00 h 00 (sans rapport avec ce lot).
