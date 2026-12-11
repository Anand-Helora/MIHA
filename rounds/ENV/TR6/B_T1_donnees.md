# TR6-B · Tour 1 · Membre « Données SharePoint et référentiels » (12/12/2026)
Lu : TR6/CONSIGNE, TR5/P_* (surtout P_bim_support, P_responsable_environnement), OBS_testeur, DONNEES.md, T25/data/colonnes_sources.txt, captures 06, 08, 09, 10.
Chaque point est vérifié dans CODE/env_*.py (env_fiches.py daté du 12/12 00:01). Syntaxe en-US. Contrôles ajoutés : 0 pour chaque correction ; Scr_EnvTdb reste à 114.

## Corrections retenues (par priorité)
R1. Étage, « 34 locaux existants » : FAUX, confirmé. LIRE_LOC garde les fiches « Existe = Non » qui sont des points (env_etage.py l. 25). gEnvLocNon = 166 est juste (l. 28).
  En revanche, eve_lblSous compte toute la collection (l. 50) : 34 = 33 existants + CHJ/A/N04/057 « Existe = Non » (capture 09 ; DONNEES l. 20).
  eve_lblSous (largeur 1000 → 1278 : 206 caractères, rien à droite à y 124) : la partie après "Lecture seule · " devient
  `CountRows(Filter(colEnvLoc, !Non)) & " locaux existants" & If(gEnvLocNon > 0, " (" & gEnvLocNon & " fiches « Existe = Non » écartées)", "") & ", " & With({n: CountRows(Filter(colEnvLoc, NbF > 0)),
  k: CountRows(NONPT)}, n & If(n > 1, " points de dépôt", " point de dépôt") & If(k > 0, ", dont " & k & " sur une fiche « Existe = Non »", "") & ".")` (NONPT, l. 29, n'était pas utilisé).
  Test : « 33 locaux existants (166 fiches « Existe = Non » écartées), 1 point de dépôt, dont 1 sur une fiche « Existe = Non ». » Les filtres « Tous (34) » et « 1 sur 34 » restent (lignes affichées).
  eve_lblPied : « fiches « Existe = Non » écartées » → « fiches « Existe = Non » écartées, sauf celles qui sont un point de dépôt ».
R2. Qualité, nombres sans unité : 12 = affectations, 10 = types, 2 = BU, et « Existe = Non » 2 = 2 affectations d'un seul local (env_qualite.py l. 42). L'unité passe dans le titre.
  REGLES (l. 50-57), Titre : « Circuit d'un autre type » → « Affectations sur un circuit d'un autre type » ; « Sans circuit » → « Affectations sans circuit » ; « Sans point de dépôt » →
  « Affectations sans point de dépôt » ; « BU non retrouvée » → « Affectations d'une BU non retrouvée » ; « Local « Existe = Non » » → « Affectations sur un local « Existe = Non » » ;
  « Type non classé » → « Types actifs non classés » ; « Type désactivé » → « Affectations sur un type désactivé » ; « BU hors coupe » ne change pas. Le plus long fait 43 caractères et tient en 320 px.
  Il reprend le texte du tableau de bord. Det existenon → « Le point de dépôt est un local marqué « Existe = Non » dans HEL-ISE. »
  evq_lblEc (l. 110) : `R.Titre & " · " & R.N & If(R.N > 1, " écarts", " écart")` → `R.Titre & " : " & R.N & With({b: CountRows(Filter(colEnvQualL, Regle = gEnvQual && Rang = 0)),
  p: CountRows(colEnvPtNon)}, If(b > 0, " (dont " & b & " de classe B2)", "") & If(gEnvQual = "existenon" && p > 0, " sur " & p & If(p > 1, " locaux", " local"), ""))`.
  Tests : « … d'un autre type : 12 (dont 3 de classe B2) » ; « … « Existe = Non » : 2 sur 1 local ». evq_btnReg : `ThisItem.Titre & " : " & ThisItem.N`.
R3. Qualité, où corriger. La page dit « Melina » pour tout. Or « Existe = Non » se corrige dans HEL-ISE et « BU hors coupe » dans Helora - Business Units.
  evq_lblEcNote est faux : PREP ne relit Melina que si gEnvEtat <> "pret" (l. 63), Réessayer n'apparaît qu'en erreur (env_tdb l. 315-317) ; seul PTNON relit HEL-ISE.
  REGLES reçoit un 4e champ Ou (REG `Ou: "%s"`, repris par COMPTE). autre « Melina (circuit ou type de l'affectation) » ; sanscirc « Melina (circuit de l'affectation) » ;
  sanspoint « Melina (point de dépôt de l'affectation) » ; bu « Melina (BU de l'affectation) ou Helora - Business Units » ; existenon « HEL-ISE (« Existe ? » du local) ou Melina
  (point de dépôt de l'affectation) » ; classe « Melina-Type (Classe réglementaire) » ; inactif « Melina-Type (Actif) ou Melina (type de l'affectation) » ; etage « Helora - Business Units (Etage) ».
  evq_lblEcNote → `"Se corrige dans " & R.Ou & ". Melina lu le " & Text(gEnv.Le, "dd/mm/yyyy hh:mm") & If(gEnvQual = "existenon", " ; HEL-ISE relu à l'ouverture de cet écran", "") & "."`
  Ce texte reste vrai quelle que soit la règle de relecture retenue. Le bandeau dit déjà « données de test ». evq_lblMelina « Corriger dans Melina » → « Ouvrir Melina ».
  evq_lblSous → « Écarts relevés dans Melina, HEL-ISE et Helora - Business Units, en lecture seule. MIHA ne corrige rien : chaque écart se corrige dans sa liste source. » (150 car.). Docstring l. 3 : idem.
R4. Qualité, B2 en tête. ligne() (l. 31) reçoit `Rang: If(f.Classe = "B2", 0, 1)`, et les enregistrements classe et etage `Rang: 1`. L (l. 65) →
  `SortByColumns(Filter(colEnvQualL, Regle = gEnvQual), "Rang", SortOrder.Ascending, "BU", SortOrder.Ascending, "Type", SortOrder.Ascending)`. Sur la capture 08, les B2 sont en lignes 1, 5 et 10 ; ils passeront en 1 à 3.
R5. Tableau de bord, env_lblSCircL (« 3 affectations B2 … › », l. 268) : le lien ouvrira Circuits, où l'on lit « (dont 3 de classe B2) » et où les 3 B2 sont en tête. OnSelect →
  `With({a: First(Filter(colEnvFlux, Classe = "B2" && !IsBlank(CircuitType) && CircuitType <> TypeNom))}, Set(gEnvCirc, LookUp(colEnvFluxSrc As f, f.Actif && f.'BU d''origine'.Id = a.BuId &&
  f.'Type de déchet'.Id = a.TypeId && f.'Point de dépôt'.Id = a.PointId).'Circuit logistique'.Id)); Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None)`.
  AccessibleLabel → « … : ouvrir les circuits logistiques ». env_lblSQualL continue d'ouvrir Qualité (12) : deux lignes, deux destinations.
R6. Points, evp_lblSous est faux : « Point de dépôt » est une recherche HEL-ISE (colonnes_sources DepositPoint Lookup ; DONNEES l. 40-41, ID 4385, 640…).
  Texte : « Un point = un code de Melina ; local, capacité et enlèvements ne sont pas dans les listes. » → « Un point = un local HEL-ISE ; capacité et enlèvements ne sont pas dans les listes. »
  evp_lblLocal passe de txt à lbl, à la même place. Le texte devient `With({e: LookUp(colEnvBU, Title = Concat(FirstN(Split(PT.Point, "/"), 3), Value, "/"))}, If(IsBlank(e.Id), "Local HEL-ISE "
  & PT.Point & " : étage absent de la liste des BU.", "Local HEL-ISE : nom, service et « Existe ? » sur l'étage " & e.Title & "  ›"))`. C'est la clé de TRAJET (env_circuits l. 92-93).
  OnSelect `With({e: …}, If(!IsBlank(e.Id), Set(gEnvSel, e.Id); Navigate(Scr_EnvEtage, ScreenTransition.None)))`, souligné AccentTexte si e existe. La présélection du local revient à TR6-A.
R7. Types, la colonne « Circuits » compte les circuits du type (env_types l. 22) : DASRI affiche 0 alors que ses 2 affectations sont sur PMC (OBS 8). evt_lblH7 « Circuits » (64 px) →
  « Circuits du type » (100 px, finit à 924 sur 944). evt_lblTyPied : la fin « un circuit compte une fois par code. » devient « « Circuits du type » : circuits de ce type dans Melina-Routing,
  pas ceux des affectations ; un circuit compte une fois par code. » evt_lblDetUsage : ajouter à la fin `& With({c: Filter(colEnvFlux, TypeId = gEnvType && !IsBlank(CircuitCode))}, If(IsEmpty(c), "",
  " ; affectations sur " & Concat(Distinct(c, CircuitCode & " (" & CircuitType & ")"), Value, ", ")))`. Test DASRI : « … aucun circuit de ce type ; affectations sur CIR-CHJ-PMC-001 (PMC) ».
R8. Liens Melina. Le dépôt ne contient aucune source de Melina, seulement T9/reference/melina_page_de_garde.png. TRAME_DECISION n° 10 dit « si Melina les lit ».
  TR4/T1_ecrans l. 88 pose la question. TR4/SYNTHESE l. 88 dit « aucun paramètre lu », sans source. Rien ne montre donc que Melina lit un paramètre.
  Le lien reste `Launch(MELINA, {}, …)`, et aucun libellé ne doit promettre une cible. evb_lblMelina et evc_lblMelinaBu « Ouvrir dans Melina » → « Ouvrir Melina », info-bulle sans « (BU …) ».
  evf_lblMelina « Ouvrir le flux dans Melina » → « Ouvrir Melina », sans « (flux …) ». evr_lblMelina « Décider dans Melina » → « Ouvrir Melina » ; evq : voir R3.
  Question pour le propriétaire de Melina : lit-elle Param() ? Les icônes relèvent de TR6-A.
R9. Tableau de bord : 111 BU sans flux contre 109 sur la coupe, plus 2 hors coupe. CHIFFRES reçoit `HorsSans: CountRows(Filter(colEnvBU As b, b.Site in dep.Site && !IsMatch(b.Etage, NIV,
  MatchOptions.Complete) && !(b.Id in colEnvFlux.BuId)))`. NIV passe de env_coupe à env_tdb (import circulaire). env_lblTBuD : ajouter `& If(gEnv.HorsSans > 0, " (dont " & gEnv.HorsSans & " hors coupe)", "")`.
R10. « Autre type » a deux définitions : on compare les noms partout, sauf dans colEnvCircAff, qui compare les ID (env_circuits l. 30). FLUX (env_tdb l. 69-74) : ajouter au With
  `ci: LookUp(colEnvRout As r, r.ID = f.'Circuit logistique'.Id)` ; `CircuitType: ci.'Type de déchet'.Value, CircuitCode: ci.'Code du circuit', Autre: !IsBlank(ci.'Type de déchet'.Id) &&
  ci.'Type de déchet'.Id <> f.'Type de déchet'.Id` (une LookUp au lieu de deux). Utiliser Autre / ThisItem.Autre aux endroits suivants : env_tdb l. 94, 96 ; env_coupe l. 161, 180, 183 ;
  env_fiches l. 27, 144, 146, 233 et 239 (`CircuitType = TypeNom` → `!Autre`) ; env_points l. 77 ; env_qualite l. 26. R5 devient alors `Classe = "B2" && Autre`. Test : les chiffres 12 et 3 ne changent pas.
R11. « flux » doit désigner un type, pas une ligne (P_responsable_environnement § 2). evc_lblStCirc « n flux sur un circuit d'un autre type » → `n & If(n > 1, " affectations", " affectation")`.
  PTS (env_points) et LIRE_LOC (env_etage) : ajouter `NbT: CountRows(Distinct(…, TypeId))`. evp_lblPtDet, evp_btnPt, eve_lblLocEtat et eve_btnLoc : « N flux » → `NbT & " flux"`. Test inchangé (DONNEES l. 19-21).
R12. Petits écarts. (a) CircDepart et CircEnl : `Coalesce(First(rout).'Point de départ du circuit'.Value, …historique)` et `Coalesce(First(rout).'Zone d''enlèvement'.Value, …)`, comme colEnvCirc.
  (b) Tronque (l. 103) : ajouter colEnvType, colEnvRout, colEnvEtape au Max (3 listes sur 6). (d) env_lblTPropD "d/m" → "dd/mm" ; evr_lblVolAge « saisies le 05/12 » si même jour.
  (c) evb_lblUsageNote contredit DECISIONS_TR3 TR-A 1. Texte → « « Usage » : pas encore dans les listes (liste séparée prévue côté Melina ; rien n'est ajouté à la liste des BU). Aucun score, aucun classement de BU. »
  (e) evr_lblLDec : `Tooltip = Coalesce(LookUp(colEnvType, 'Code du déchet' = ThisItem.WasteCode).Title, "code absent de Melina-Type")`, pour lever l'ambiguïté de « CON » et de « B2 ».

## Rejetées ou reportées (raison)
- Contrôle « lieu sans BU » (CHJ/PKG/S-2) : reporté. evq_galReg affiche 8 × 59 px sans barre de défilement (l. 92) ; un 9e contrôle impose de changer la mise en page.
- Ouvrir l'étage depuis « Existe = Non » et présélectionner le local (gEnvLocVoulu, OBS 11) : navigation, à confier à TR6-A ; la clé est celle de R6.
- BeforeSnapshot et AfterSnapshot : rejeté, les instantanés JSON sont exclus à dessein (colonnes_sources l. 1). Collecteur, agrément, poids, coûts : rejeté, ces données n'existent pas (DONNEES l. 35).
- Code « B2 » du DASRI : il sera renommé INF dans Melina (TR3 TR-B 4) ; MIHA n'écrit rien. L'en-tête « Code Melina » relève de TR6-A. Relecture du tableau de bord : membre « chargement » (R3 n'en dépend pas).
- Noms des BU dans evc_lblHors : rejeté. Le champ ne fait que 260 px, et ces BU sont déjà nommées et cliquables dans Qualité « BU hors coupe ».
- Contrôle du « premier circuit » dans les fiches : reporté (TR4 § 10), il n'y a qu'un circuit. Chiffre des cases de la coupe (Nb) : reporté, Nb sert aussi au volet et les valeurs de test ne changent pas.
- Puce B2 (OBS 12), déjà retenue : le correctif est déjà dans env_fiches.py l. 53-54 (00:01, après les captures) ; il reste à régénérer et à vérifier le YAML.
