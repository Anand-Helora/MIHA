# TR6-B · Tour 2 · Synthèse « Données, chargement et cohérence » (12/12/2026)
Lu : B_T1_donnees (R), B_T1_performance (C), B_T1_qualite (Q), A_T1_vocabulaire (A-R), TR5 (4 personas, OBS_testeur) ; chaque nom, variable et ligne relu dans CODE/env_*.py.
Règles : Power Fx en-US ; 0 contrôle ajouté pour chaque correction (Scr_EnvTdb reste à 114, fiche BU 100, fiche flux 92, Circuits 90) ; aucune écriture ; graphisme inchangé
sauf B2, B13, B14 (ciblés). Dans les f-strings Python, doubler les accolades des With. Coder dans l'ordre : B3 avant B4, B14, B15 ; B6 et B11 avant B12, B13.

## P1 (chiffres faux, attente, double définition)
B1 · Retour au tableau de bord sans relecture (C1 ; OBS 1, 4 personas). env_tdb.py scr() l. 351-352, OnVisible de Scr_EnvTdb.
  Avant : `Set(gCharge, "Lecture des listes Melina…"); {NOMS}; {LIRE}; Set(gCharge, "")`
  Après : `Set(gCharge, "Lecture des listes Melina…"); {NOMS}; If(gEnvEtat <> "pret" || DateDiff(gEnv.Le, Now(), TimeUnit.Minutes) >= 15, {LIRE}); Set(gCharge, "")`
  Les 10 autres écrans ne changent pas. Tranché : ni Set(gEnvEtat, "") dans pol_btnTdb (chef de service : +20 à 25 s à chaque entrée), ni « jamais » (resp. environnement) : 15 min bornent l'âge, le bandeau le dit.
B2 · « relire » volontaire dans le bandeau des 11 écrans (C2 ; resp. environnement, BIM). env_tdb.py bandeau() l. 120-129 → bandeau(p='env') : noms f'{p}_rectBandeau', f'{p}_imgBandeau', f'{p}_lblBandeau'.
  {p}_lblBandeau : txt → lbl (même place, taille, couleur). Text : `… & " · lecture seule, lu le " & Text(gEnv.Le, "dd/mm/yyyy hh:mm") & " · relire  ›" & If(gEnv.Tronque, …)` ; OnSelect `Select({p}_btnReessayer)` ;
  TabIndex 0 ; HoverFill gPal.Survol ; PressedFill gPal.Actif ; Tooltip "Relire maintenant les listes Melina et Helora - Business Units" ; AccessibleLabel `"Relire les listes ; lecture actuelle du " & Text(gEnv.Le, "dd/mm/yyyy hh:mm")`.
  env_fiches.py ecran() l. 76 : `EC.renomme(E.bandeau()).copy()` → `E.bandeau(P)` (ecran() ne renomme que les clés : la formule garderait evc_btnReessayer). env_coupe.scr() inchangé (renomme() traite aussi les formules).
  {p}_btnReessayer existe sur les 11 écrans (Rectangle de bouton(), Visible = gEnvEtat = "erreur") et fait LIRE puis la préparation de l'écran. Repli si Select() échoue en aperçu : OnSelect = formule de {p}_btnReessayer.
B3 · Une seule règle « autre type », par ID (C8 = Q1 = R10 ; BIM : nom dans 5 fichiers, ID dans env_circuits l. 30). env_tdb.py FLUX l. 69-74 : With({bu: …, ty: …, ci: LookUp(colEnvRout As r, r.ID = f.'Circuit logistique'.Id)},
  {…, CircId: f.'Circuit logistique'.Id, CircuitType: ci.'Type de déchet'.Value, CircuitCode: ci.'Code du circuit', Autre: !IsBlank(ci.'Type de déchet'.Id) && ci.'Type de déchet'.Id <> f.'Type de déchet'.Id}) (1 LookUp au lieu de 2).
  Puis `!IsBlank(CircuitType) && CircuitType <> TypeNom` → `Autre` : env_tdb l. 94, 96 ; env_qualite l. 26 (AUTRE = 'Autre') ; env_fiches l. 144, 146, 233 ; env_coupe l. 180, 183. → `ThisItem.Autre` : env_fiches l. 27
  (AUTRE, repris par env_etage l. 96) ; env_points l. 77 ; env_coupe l. 161 (A-R7 en change le texte, B3 la condition). env_fiches l. 239 : `CircuitType = TypeNom && CircuitCode = gEnv.CircCode` → `!Autre && !IsBlank(CircuitType) && CircuitCode = gEnv.CircCode`.
  ALLER (env_fiches l. 29-31) → `If(!IsBlank(ThisItem.CircuitCode), Set(gEnvCirc, ThisItem.CircId); Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None))` (la ligne exacte, sans LookUp sur colEnvFluxSrc).
  evc_lblStCirc (l. 180-183), texte final (= A-R6, à coder une fois) : `"À vérifier dans Melina · " & With({n: CountRows(Filter({FX}, Autre))}, n & If(n > 1, " affectations", " affectation")) & " sur un circuit d'un autre type"`.
  Test : 12 sur 16, dont 3 B2 ; 3 points mixtes ; aucun chiffre ne change.
B4 · Le « 3 » cliqué se relit à l'arrivée (Q2, R5 ; site « j'ai cliqué 3, j'en lis 12 », BIM, chef de service). env_tdb.py surveiller() l. 268-269, env_lblSCircL.
  OnSelect : `Set(gEnvQual, "autre"); Navigate(Scr_EnvQualite, ScreenTransition.None)` → `Set(gEnvCirc, First(Filter(colEnvFlux, Classe = "B2" && Autre)).CircId); Set(gEnvCircFiltre, "ecart"); Navigate(Scr_EnvCircuits, ScreenTransition.None)` ;
  AccessibleLabel → "Affectations B2 sur un circuit d'un autre type : ouvrir le circuit logistique". On lit « (dont 3 de classe B2) » (evl_lblEcarts), les 3 B2 en tête (evl_galAff, Rang 0), puis evl_lblQual mène à Qualité.
  Tranché : CircId de B3 plutôt que la LookUp de R5 ; filtre "ecart" (Q2) plutôt que vide (R5) : la ligne cliquée est un écart, et CHOIX passe à « tous » si besoin. env_lblSQualL garde Qualité.
B5 · Étage : 33 locaux existants, pas 34 (R1 = Q9 ; OBS 10, 4 personas). env_etage.py eve_lblSous l. 49-52 ; largeur 1000 → 1278 (rien à droite à y 124). Après « Lecture seule · » :
  `CountRows(Filter(colEnvLoc, !Non)) & " locaux existants" & If(gEnvLocNon > 0, " (" & gEnvLocNon & " fiches « Existe = Non » écartées)", "") & ", " & With({n: CountRows(Filter(colEnvLoc, NbF > 0)), k: CountRows({NONPT})},
  n & If(n > 1, " points de dépôt", " point de dépôt") & If(k > 0, ", dont " & k & " sur une fiche « Existe = Non »", "") & ".")`. Test : « 33 locaux existants (166 fiches « Existe = Non » écartées), 1 point de dépôt,
  dont 1 sur une fiche « Existe = Non ». » ; « Tous les locaux (34) » et « Locaux · 1 sur 34 » restent (lignes affichées : 33 + 1). eve_lblPied l. 127 : « écartées) » → « écartées sauf points de dépôt) ».
B6 · Qualité : unité des nombres, B2 en tête (R2, R4, Q4, Q7 ; resp. environnement, BIM, site). env_qualite.py.
  ligne() l. 31 : ajouter `PointId: f.PointId, CircId: f.CircId, Rang: If(f.Classe = "B2", 0, 1)` ; enregistrements « classe » (l. 44) et « etage » (l. 47) : `PointId: 0, CircId: 0, Rang: 1`.
  L l. 65 → `SortByColumns(Filter(colEnvQualL, Regle = gEnvQual), "Rang", SortOrder.Ascending, "BU", SortOrder.Ascending, "Type", SortOrder.Ascending)`.
  REGLES l. 50-57, Titre : autre « Affectations sur un circuit d'un autre type » ; sanscirc « Affectations sans circuit » ; sanspoint « Affectations sans point de dépôt » ; bu « Affectations d'une BU non retrouvée » ;
  existenon « Affectations sur un local « Existe = Non » » ; classe « Types actifs non classés » ; inactif « Affectations sur un type désactivé » ; etage « BU hors coupe » (inchangé). 43 car. au plus (evq_lblRegT, 320 px).
  evq_lblEc (section 'Ec', l. 110), R = LookUp(colEnvQualR, Cle = gEnvQual) : `R.Titre & " · " & R.N & If(R.N > 1, " écarts", " écart")` → `R.Titre & " : " & R.N & With({p: CountRows(colEnvPtNon),
  b: CountRows(Filter(colEnvQualL, Regle = gEnvQual && Rang = 0))}, If(gEnvQual = "existenon" && p > 0, " sur " & p & If(p > 1, " points de dépôt", " point de dépôt"), "") & If(b > 0, " (dont " & b & " de classe B2)", ""))`.
  evq_btnReg AccessibleLabel l. 88 → `ThisItem.Titre & " : " & ThisItem.N`. Tests : « Affectations sur un circuit d'un autre type : 12 (dont 3 de classe B2) », lignes 1 à 3 = A/N00 DASRI, A/N03 cytotoxiques,
  A/N05 DASRI ; « Affectations sur un local « Existe = Non » : 2 sur 1 point de dépôt ». Tranché : unité dans le titre (R2) et non U1/U2 (Q7) : la liste de gauche montre le nombre à côté du titre, sans champ de plus.
B7 · Qualité : où corriger, et quand MIHA relit (R3, Q7, Q8, C6 ; evq_lblEcNote est faux : PREP ne relit Melina que si gEnvEtat <> "pret", Réessayer n'apparaît qu'en erreur).
  REGLES : 4e champ Ou ; REG `…, Det: "%s", Ou: "%s"}` ; COMPTE recopie `Ou: r.Ou`. Valeurs : autre « Melina-Flow (circuit de l'affectation) ou Melina-Routing (type du circuit) » ; sanscirc « Melina-Flow (circuit de
  l'affectation) » ; sanspoint « Melina-Flow (point de dépôt de l'affectation) » ; bu « Melina-Flow (BU de l'affectation) ou Helora - Business Units » ; existenon « HEL-ISE (« Existe ? » du local) ou Melina-Flow (point de
  dépôt de l'affectation) » ; classe « Melina-Type (Classe réglementaire) » ; inactif « Melina-Type (Actif) ou Melina-Flow (type de l'affectation) » ; etage « Helora - Business Units (Etage) ».
  evq_lblEcDet l. 111 : `R.Det` → `R.Det & " À vérifier dans " & R.Ou & "."` (2 lignes, 200 car. au plus). Det : textes de A-R9 sans leur fin « à vérifier dans … » (portée par Ou) ; existenon → « Affectation dont le point
  de dépôt a une fiche HEL-ISE « Existe = Non ». ». evq_lblEcNote l. 117 → "Données de test (fictives). Un écart corrigé dans sa liste source apparaît ici après « relire » (bandeau du haut)." (vrai avec B2 : LIRE,
  PTNON, LIGNES). Dépend de B2. Tranché : Ou dans evq_lblEcDet (Q7, deux lignes) et non dans evq_lblEcNote (R3, une ligne) ; texte de C6, qui remplace Q8 et A-R9 (ils supposaient une relecture au tableau de bord).

## P2
B8 · Coupe : la BU choisie est gardée au retour (C3 ; chef de service). env_coupe.py COUPE l. 38 : `Set(gEnvSel, 0); Set(gEnvBu, Blank())` → `Set(gEnvBu, LookUp(colEnvCoupe, Id = gEnvSel)); If(IsBlank(gEnvBu.Id), Set(gEnvSel, 0))`.
  Autre site ou BU hors coupe : gEnvSel = 0 comme aujourd'hui ; Nb et B2 repris de la colEnvCoupe refaite.
B9 · Étage cohérent après relecture (C5). env_tdb.py LIRE l. 112 : `{CHIFFRES}; Set(gEnvEtat, "pret")` → `{CHIFFRES}; Set(gEnvLocCle, Blank()); Set(gEnvEtat, "pret")` (HEL-ISE relu à la prochaine ouverture de l'étage).
B10 · Tableau de bord : 111 = 109 + 2 hors coupe (R9, Q10 ; BIM, resp. environnement). NIV passe de env_coupe.py l. 24 à env_tdb.py (avant CHIFFRES) ; env_coupe : `from env_tdb import … NIV` (env_qualite l. 22 inchangé).
  CHIFFRES, ajouter `HorsSans: CountRows(Filter(colEnvBU As b, b.Site in dep.Site && !IsMatch(b.Etage, "<NIV>", MatchOptions.Complete) && !(b.Id in colEnvFlux.BuId)))` (NIV inséré comme dans COUPE) ;
  env_lblTBUD (tuiles() l. 149) : `… & " BU des sites renseignés sans flux"` + `& If(gEnv.HorsSans > 0, " (dont " & gEnv.HorsSans & " hors coupe)", "")`. Test : « 111 BU des sites renseignés sans flux (dont 2 hors coupe) ».
  Tranché : dans CHIFFRES (R9), calculé une fois par lecture, plutôt qu'un With dans le label (Q10).
B11 · Local présélectionné à l'arrivée sur l'étage (C4 ; OBS 11). Variable globale gEnvLocVoulu (ID HEL-ISE), à citer dans la docstring d'env_etage.py.
  env_etage.py CHOIX l. 32, après le premier If : `If(!IsBlank(gEnvLocVoulu) && gEnvLocVoulu in colEnvLoc.Id, Set(gEnvLocFiltre, If(LookUp(colEnvLoc, Id = gEnvLocVoulu).NbF > 0, "points", "tous")); Set(gEnvLoc, gEnvLocVoulu)); Set(gEnvLocVoulu, Blank());`
  env_circuits.py TRAJET l. 93, après BuId : `LocId: Switch(k.Value, 1, c.DepId, n, c.EnlId, s.LieuId)` ; evl_lblTrLieu OnSelect l. 164 → `If(!IsBlank(ThisItem.BuId), Set(gEnvSel, ThisItem.BuId); Set(gEnvLocVoulu, ThisItem.LocId); Navigate(Scr_EnvEtage, ScreenTransition.None))`.
  Test : départ CHJ/A/N02/004 → étage A/N02, filtre « Tous », /004 choisi. Local absent de colEnvLoc : premier point, comme aujourd'hui. Retour (Back) : variable vide, sélection gardée.
B12 · Qualité, « Existe = Non » : la ligne ouvre l'étage du point (Q6 ; site, BIM). env_qualite.py ouvrir l. 99-100 → `If(ThisItem.Regle = "existenon", Set(gEnvSel, Coalesce(LookUp(colEnvBU, Title = Concat(FirstN(Split(ThisItem.Point, "/"), 3),
  Value, "/")).Id, ThisItem.BuId)); Set(gEnvLocVoulu, ThisItem.PointId); Navigate(Scr_EnvEtage, ScreenTransition.None), <formule actuelle>)` (clé de TRAJET). evq_lblH0 : `If(gEnvQual = "existenon", "BU (un clic : étage du point)",
  "BU (un clic ouvre la fiche)")` ; evq_btnL AccessibleLabel → `If(ThisItem.Regle = "existenon", "Étage du point " & ThisItem.Point, ThisItem.BuId > 0, "Fiche de la BU " & ThisItem.BU, "Fiche du flux " & ThisItem.Type) & " : " & ThisItem.Note`.
B13 · Points : « Un point = un code de Melina » est faux (R6) : « Point de dépôt » est une recherche HEL-ISE (DONNEES.md : ID 4385, 640…). env_points.py evp_lblSous l. 36-37 : « Un point = un code de Melina ; local, capacité
  et enlèvements ne sont pas dans les listes. » → « Un point = un local HEL-ISE ; capacité et enlèvements ne sont pas dans les listes. » ; docstring l. 2-3 : idem.
  evp_lblLocal l. 102-103 : txt → lbl, même place ; e = `LookUp(colEnvBU, Title = Concat(FirstN(Split({PT}.Point, "/"), 3), Value, "/"))`. Text `With({e: …}, If(IsBlank(e.Id), "Local HEL-ISE " & {PT}.Point & " : étage absent
  de la liste des BU.", "Local HEL-ISE : nom, service et « Existe ? » sur l'étage " & e.Title & "  ›"))` ; OnSelect `With({e: …}, If(!IsBlank(e.Id), Set(gEnvSel, e.Id); Set(gEnvLocVoulu, gEnvPoint); Navigate(Scr_EnvEtage,
  ScreenTransition.None)))` ; Color AccentTexte et Underline si e existe, sinon Encre2 ; TabIndex 0. Dépend de B11.
B14 · Qualité, colonne Écart de « autre » : code du circuit, en lien (Q5 ; site). LIGNES l. 38 : `"type du circuit : " & f.CircuitType` → `f.CircuitCode & " (type " & f.CircuitType & ")"` (« CIR-CHJ-PMC-001 (type PMC) »).
  evq_lblLNote l. 106 : OnSelect `If(ThisItem.Regle = "autre" && !IsBlank(ThisItem.CircId), Set(gEnvCirc, ThisItem.CircId); Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None), <formule de evq_btnL>)` ;
  Underline `ThisItem.Regle = "autre"` ; TabIndex `If(ThisItem.Regle = "autre", 0, -1)` ; Tooltip ThisItem.Note ; couleur Chaud gardée. evq_btnL l. 107 : largeur 794 → 578 (s'arrête avant la colonne Écart).
B15 · Types : la colonne « Circuits » compte les circuits du type, pas ceux des affectations (R7 ; OBS 8, BIM). env_types.py cols l. 55 : ('Circuits', 736, 64) → ('Circuits du type', 736, 100) (finit à 924 sur 944).
  evt_lblDetUsage l. 92-94, ajouter à la fin : `& With({c: Filter(colEnvFlux, TypeId = gEnvType && Autre)}, If(IsEmpty(c), "", " ; rattachées à " & Concat(Distinct(c, CircuitCode & " (type " & CircuitType & ")"), Value, ", ")))`.
  Test DASRI : « 2 affectations · 2 BU · 2 points de dépôt · aucun circuit de ce type ; rattachées à CIR-CHJ-PMC-001 (type PMC) ». evt_lblTyPied : à TR6-A (A-R4).

## P3
B16 · Limite de lecture sur les 6 listes (C7 = R12b = Q13 ; BIM). CHIFFRES l. 103 : `Max(CountRows(colEnvBUSrc), CountRows(colEnvFluxSrc), CountRows(colEnvProp))` → ajouter `CountRows(colEnvType), CountRows(colEnvRout), CountRows(colEnvEtape)`.
B17 · Départ et enlèvement du TdB lus comme dans Circuits (R12a = Q13 ; BIM). CHIFFRES l. 100-101 : `CircDepart: Coalesce(First(rout).'Point de départ du circuit'.Value, First(rout).'Code du point de départ (historique)')`,
  `CircEnl: Coalesce(First(rout).'Zone d''enlèvement'.Value, First(rout).'Code du local d''enlèvement (historique)')` (règle de colEnvCirc, env_circuits l. 37-38).
B18 · « flux » = types, aussi pour les points (R11 ; resp. environnement). PTS (env_points l. 19-21) : `NbT: CountRows(Distinct(g.L, TypeId))` ; LIRE_LOC (env_etage l. 25-27) : `NbT: CountRows(Distinct(f, TypeId))`.
  evp_lblPtDet l. 62 : `ThisItem.N & If(ThisItem.N > 1, " flux", " flux")` → `ThisItem.NbT & " flux"` ; evp_btnPt l. 65 : `ThisItem.N & " flux"` → `ThisItem.NbT & " flux"` ; eve_lblLocEtat l. 70 et eve_btnLoc l. 76 : `ThisItem.NbF & " flux"` → `ThisItem.NbT & " flux"`.
  Tranché contre A-R6 sur ces 4 contrôles : le mot « flux » reste et le nombre devient celui des types ; la puce eve_lblLocEtat (108 px) ne tient pas « affectations ». A-R6 garde « affectation(s) B2 » (NbB2 compte des lignes).
B19 · Propositions : la plus ancienne d'abord, mêmes dates (Q11, R12d ; site, resp. environnement, BIM). env_props.py LISTE l. 22 : `SortOrder.Descending` → `If(gEnvPropFiltre = "En attente", SortOrder.Ascending, SortOrder.Descending)` ;
  evr_lblTab (l. 67) : `… & CountRows({FILTRE})` + `& If(gEnvPropFiltre = "En attente", " · la plus ancienne en tête", " · la plus récente en tête")`. env_tdb tuiles() l. 153-156 (env_lblTPropD) : "d/m" → "dd/mm" (5 fois).
  evr_lblVolAge l. 78-79 : `"saisies du " & Text(gEnv.AttMin, "dd/mm") & " au " & Text(gEnv.AttMax, "dd/mm")` → `If(Text(gEnv.AttMin, "dd/mm") = Text(gEnv.AttMax, "dd/mm"), "saisies le " & Text(gEnv.AttMin, "dd/mm"), <actuel>)`, suite inchangée.
B20 · Historique : la ligne montre le motif (Q12 ; site, resp. environnement). env_histo.py evh_lblHLib l. 80 : `ThisItem.Lib` → `If(IsBlank(ThisItem.Motif), ThisItem.Lib, "Motif : " & ThisItem.Motif)` ; evh_btnH l. 81-82 : `& ThisItem.Lib` → `& Coalesce(ThisItem.Motif, ThisItem.Lib)`.

## À TR6-A (rien à coder ici)
- Gravité « Information » neutre au TdB (env_lblSPtsP 'verif' → 'info', env_imgSPts Encre2) : A-R3 = Q3, à coder une seule fois.
- evq_lblSous, evq_lblMelina et tous les liens « Ouvrir Melina » (R8 = A-R10) ; Det des REGLES (A-R9, sans « à vérifier dans … », cf. B7) ; texte de evc_lblFxPoint (A-R7).
- evb_lblUsageNote (R12c ~ A-R5) ; Tooltip de evr_lblLDec (R12e = A-R4) ; evt_lblTyPied (A-R4) ; « flux B2 » → « affectation(s) B2 » (A-R6, hors B3 et B18) ; retours Back() et fil d'Ariane (OBS 4, 5).

## Reporté ou rejeté (raison)
- EnvLire() dans App.Formulas (31 copies de LIRE → 1) : reporté, touche App.Formulas commun et t25_assemble.py. PTNON conditionnel (9 LookUp HEL-ISE) : reporté, à mesurer au 2e site.
- Filtre gEnvSite sur Points, Circuits, Qualité, Propositions : reporté au 2e site (1 site sur 24 ; un filtre muet casserait « chiffre cliqué = chiffre affiché »).
- Contrôle « lieu sans BU » (CHJ/PKG/S-2) : reporté, evq_galReg montre 8 × 59 px sans défilement ; un 9e contrôle impose une autre mise en page.
- Relecture à 15 min sur les autres écrans : rejetée (20 à 25 s en plein parcours, étage remis à zéro). Contrôle « Relire » séparé : rejeté (+1 par écran, interdit sur le TdB).
- « Existe = Non » et « BU hors coupe » dans « À surveiller » : rejeté (contrôle en plus au TdB, 114) ; la ligne Qual y mène. Unité dans evq_lblRegN (50 px) : rejeté, B6 la met dans le titre.
- Noms des BU dans evc_lblHors (260 px) : rejeté, déjà nommées et cliquables dans Qualité « BU hors coupe ». BeforeSnapshot/AfterSnapshot, collecteur, poids, coûts : rejeté (non lus ou absents, DONNEES.md).
- Contrôle du « premier circuit » des fiches : reporté (un seul circuit ; CircId de B3 le permettra). Code « B2 » du DASRI → INF : dans Melina, par son propriétaire (TR3) ; MIHA n'écrit rien.
- Liens Melina ciblés : aucune source ne montre que Melina lit un paramètre ; question au propriétaire de Melina. Puce B2 grise (OBS 12) : déjà corrigée (env_fiches l. 53-54) ; régénérer les YAML.

## À vérifier dans l'aperçu après codage
1. Premier niveau inchangé (TdB 114, fiche BU 100, fiche flux 92, Circuits 90, autres ≤ 84) ; yaml.safe_load de chaque sortie ; conversion fx_fr sans erreur (With, Switch, SortOrder dynamique).
2. Retour au TdB avant 15 min : pas de voile, « lu le » inchangé ; après 15 min : relecture. « relire › » sur les 11 écrans : Select() du rectangle masqué lance LIRE (sinon repli de B2).
3. Chiffres : TdB 3 / 3 / 12 sur 16 inchangés et « 111 … (dont 2 hors coupe) » ; Qualité « 12 (dont 3 de classe B2) », B2 en lignes 1 à 3, « 2 sur 1 point de dépôt » ; étage « 33 locaux existants … dont 1 » ; DASRI en Types.
4. Liens : « 3 affectations » → Circuits, CIR-CHJ-PMC-001, filtre « Avec écart » ; note « CIR-CHJ-PMC-001 (type PMC) » → Circuits ; ligne « Existe = Non » → étage A/N04, /057 choisi ; Points → étage, local choisi ; départ du trajet → A/N02, /004, « Tous ».
5. Coupe : BU gardée après fiche BU puis Retour ; autre site : volet vide. Étage après « relire » : HEL-ISE relu, premier point choisi.
6. Largeurs : eve_lblSous (206 car.), eve_lblPied (235 car.), evq_lblRegT (43 car.), evq_lblEcDet et evt_lblDetUsage (2 lignes), en-tête « Circuits du type », bandeau avec « relire › » et la mention de limite.
7. Puce B2 orange partout ; Propositions : plus ancienne en tête, « saisies le 05/12 » au TdB et au volet ; Historique : « Motif : Contrôle de conformité de CIR-CHJ-PMC-001 ».
