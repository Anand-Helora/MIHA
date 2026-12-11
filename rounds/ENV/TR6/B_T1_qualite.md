# TR6-B · Tour 1 · Qualité des données environnement (mêmes chiffres, mêmes alertes, même gravité d'un écran à l'autre)
Lu : TR6/CONSIGNE, TR5 (4 personas, OBS_testeur, captures 01, 07, 08, 09, 11, 12), TR4/SYNTHESE, TR3/DECISIONS_TR3, CODE/env_*.py (env_fiches de 00 h 01).
Power Fx en-US. Chaque correction : 0 contrôle ajouté (Scr_EnvTdb reste à 114), aucune écriture, graphisme inchangé sauf Q3 et Q5 (ciblées, justifiées).
Principe : le chiffre cliqué se relit, avec le même mot, sur l'écran ouvert ; « à vérifier » se distingue d'« information » ; une règle = une définition (par ID, comme Circuits).

## Retenues, par priorité
Q1. Une seule règle « autre type », par ID (BIM : comparée par nom dans 5 fichiers, par ID dans env_circuits ; le « 12 » a deux définitions). env_tdb.py, FLUX l. 69-74.
  Avant : deux LookUp(colEnvRout As r, r.ID = f.'Circuit logistique'.Id) pour CircuitType et CircuitCode. Après : With({bu: …, ty: …, ci: LookUp(colEnvRout As r,
  r.ID = f.'Circuit logistique'.Id)}, {…, CircId: f.'Circuit logistique'.Id, CircuitType: ci.'Type de déchet'.Value, CircuitCode: ci.'Code du circuit',
  Autre: !IsBlank(ci.'Type de déchet'.Id) && ci.'Type de déchet'.Id <> f.'Type de déchet'.Id}) (règle de colEnvCircAff). Puis le test par nom
  « !IsBlank(CircuitType) && CircuitType <> TypeNom » devient « Autre » / « ThisItem.Autre » : env_tdb l. 94, 96 ; env_qualite l. 26 ; env_fiches l. 27 (suivi par
  env_etage l. 96), 144, 146, 233 ; env_points l. 77 ; env_coupe l. 161, 180, 183. ALLER (env_fiches l. 29) → If(!IsBlank(ThisItem.CircuitCode), Set(gEnvCirc,
  ThisItem.CircId); Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None)). Test inchangé : 12 sur 16, dont 3 B2 ; un LookUp de moins par ligne.
Q2. TdB, env_lblSCircL (« 3 affectations · B2 rattachées à un circuit d'un autre type › ») ouvre Circuits (env ; site « j'ai cliqué 3, j'en lis 12 » ; BIM ; chef de
  service « le compte change »). OnSelect : Set(gEnvQual, "autre"); Navigate(Scr_EnvQualite, ScreenTransition.None) → Set(gEnvCirc, First(Filter(colEnvFlux, Classe = "B2"
  && Autre)).CircId); Set(gEnvCircFiltre, "ecart"); Navigate(Scr_EnvCircuits, ScreenTransition.None) ; AccessibleLabel → "… : ouvrir le circuit". Le 3 se relit dans
  evl_lblEcarts (« dont 3 de classe B2 ») et en tête de evl_galAff (Rang 0, « ≠ ») ; CHOIX d'env_circuits couvre circuit hors filtre et cas vide. env_lblSQualL garde
  Qualité : deux lignes, deux destinations. Sans Q1 : CircId remplacé par la LookUp de l'ALLER actuel.
Q3. TdB, gravité : env_lblSPtsP et env_imgSPts (« 3 points », « Information · … ») ont le bord et l'icône Chaud de la ligne Circ « À vérifier ». Style 'verif' → 'info' =
  dict(Fill gPal.Transparent, Color gPal.Encre, BorderColor gPal.TraitFort, BorderThickness 1) ; icône f'{HX}Chaud' → f'{HX}Encre2'. Raison : DECISIONS_TR3 « Information
  … couleur neutre (… tableau de bord) » ; env, gêne 1. Inchangés : orange plein de « 3 BU » (repère de classe gardé par chef de service et site), Circ, Qual, ordre.
Q4. Qualité, B2 en tête de chaque contrôle (env, site). env_qualite ligne() : + Rang: If(f.Classe = "B2", 0, 1), CircId: f.CircId ; lignes « classe » et « etage » :
  Rang: 1, CircId: 0. L : SortByColumns(Filter(colEnvQualL, Regle = gEnvQual), "BU", …, "Type", …) → SortByColumns(Filter(colEnvQualL, Regle = gEnvQual),
  "Rang", SortOrder.Ascending, "BU", SortOrder.Ascending, "Type", SortOrder.Ascending). Test « autre » : lignes 1 à 3 = A/N00 DASRI, A/N03 cytotoxiques, A/N05 DASRI.
Q5. Qualité, colonne Écart sans code de circuit (site). Note de la règle autre : '"type du circuit : " & f.CircuitType' → 'f.CircuitCode & " (type " & f.CircuitType & ")"'
  (« CIR-CHJ-PMC-001 (type PMC) »). evq_lblLNote, si Regle = "autre" && CircId > 0 : Underline, TabIndex 0, OnSelect Set(gEnvCirc, ThisItem.CircId);
  Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None), sinon l'OnSelect de evq_btnL ; Tooltip ThisItem.Note ; couleur Chaud gardée.
  evq_btnL : largeur 794 → 578 (BU à point), comme evf_btnBu en TR4. Dépend de Q1 (CircId).
Q6. Qualité, « Local « Existe = Non » » : la ligne ouvre l'étage du point (site, BIM). evq_btnL OnSelect : <actuel> → If(ThisItem.Regle = "existenon",
  Set(gEnvSel, Coalesce(LookUp(colEnvBU, Title = Concat(FirstN(Split(ThisItem.Point, "/"), 3), Value, "/")).Id, ThisItem.BuId)); Navigate(Scr_EnvEtage,
  ScreenTransition.None), <actuel>) (clé de evl_galTrajet). evq_lblH0 : "BU (un clic ouvre la fiche)" → If(gEnvQual = "existenon", "BU (un clic : étage du point)",
  "BU (un clic ouvre la fiche)"). Local non présélectionné (gEnvLocVoulu : à TR6-A).
Q7. Qualité, unités et liste où corriger (env, BIM : « 2 » = 2 affectations sur 1 local ; « Corriger dans Melina » faux pour HEL-ISE et la liste des BU).
  REGLES et REG : + U1, U2, Ou (COMPTE les recopie). U : affectation(s) pour autre, sanscirc, sanspoint, bu, existenon, inactif ; type(s) pour classe ; BU pour etage.
  Ou : autre « Melina-Flow (circuit de l'affectation) ou Melina-Routing (type du circuit) » ; sanscirc, sanspoint « Melina-Flow » ; bu « Melina-Flow ou Helora -
  Business Units » ; existenon « HEL-ISE (fiche du local) ou Melina-Flow (point de dépôt) » ; classe, inactif « Melina-Type » ; etage « Helora - Business Units ».
  evq_lblEc : R.Titre & " · " & R.N & If(R.N > 1, " écarts", " écart") → R.Titre & " · " & R.N & " " & If(R.N > 1, R.U2, R.U1) & If(gEnvQual = "existenon" && R.N > 0,
  With({p: CountRows(colEnvPtNon)}, " sur " & p & If(p > 1, " points", " point")), "") → « Local « Existe = Non » · 2 affectations sur 1 point », « … · 10 types ».
  evq_lblEcDet : R.Det → R.Det & " À corriger dans " & R.Ou & "." ; Det existenon → « Affectation dont le point de dépôt a une fiche HEL-ISE « Existe = Non ». ».
  evq_lblSous : « … les corrections se font dans Melina. » → « … chaque écart se corrige dans sa liste source (Melina, HEL-ISE ou Helora - Business Units). »
  evq_btnReg AccessibleLabel : If(ThisItem.N > 1, " écarts", " écart") → " " & If(ThisItem.N > 1, ThisItem.U2, ThisItem.U1).
Q8. Qualité, evq_lblEcNote (faux : PREP ne relit Melina que si gEnvEtat <> "pret", Réessayer n'existe qu'en erreur) : « … MIHA le relit à la prochaine ouverture (ou
  Réessayer). » → « Données de test. Un écart corrigé disparaît à la relecture : Melina au tableau de bord (voir « lu le »), HEL-ISE à chaque ouverture de cet écran. » (à caler sur la relecture du TdB fixée par le membre chargement).
Q9. Étage, eve_lblSous (09 : « 34 locaux existants » alors que la seule ligne porte « Existe = Non »). CountRows(colEnvLoc) & " locaux existants" →
  CountRows(Filter(colEnvLoc, !Non)) & " locaux existants" ; fin « n point(s) de dépôt. » → With({n: CountRows(Filter(colEnvLoc, NbF > 0)), m: CountRows(NONPT)},
  n & If(n > 1, " points de dépôt", " point de dépôt") & If(m > 0, ", dont " & m & " sur une fiche « Existe = Non »", "") & ".") ; largeur 1000 → 1278.
  Test : « 33 locaux existants (166 … écartées), 1 point de dépôt, dont 1 sur une fiche « Existe = Non ». » : 33 + 1 = « Tous les locaux (34) ».
Q10. TdB, env_lblTBUD (01 « 111 BU … sans flux » contre coupe « Sans flux (109) » et « 2 BU hors coupe ») : + & With({h: CountRows(Filter(colEnvBU, Site in
  Filter(colEnvSites, Avec > 0).Site && !(Id in colEnvFlux.BuId) && !IsMatch(Etage, "<NIV>", MatchOptions.Complete)))}, If(h > 0, " (dont " & h & " hors coupe)", ""))
  (NIV déplacé dans env_tdb, env_coupe l'importe). Test : « 111 BU des sites renseignés sans flux (dont 2 hors coupe) ».
Q11. Propositions, l'attente la plus longue d'abord (env, site) : LISTE (env_props l. 22) SortByColumns(FILTRE, "CapturedOn", SortOrder.Descending) →
  SortByColumns(FILTRE, "CapturedOn", If(gEnvPropFiltre = "En attente", SortOrder.Ascending, SortOrder.Descending)) ; evr_lblTab : + & If(gEnvPropFiltre =
  "En attente", " · la plus ancienne en tête", " · la plus récente en tête"). Même date, même forme (BIM) : env_lblTPropD "d/m" → "dd/mm" (3 fois) ; evr_lblVolAge
  « saisies du 05/12 au 05/12 » → If(Text(gEnv.AttMin, "dd/mm") = Text(gEnv.AttMax, "dd/mm"), "saisies le " & Text(gEnv.AttMin, "dd/mm"), <du … au …>) & <suite>.
Q12. Historique, evh_lblHLib (12 : la ligne redit le type, le motif n'est qu'au détail) : ThisItem.Lib → If(IsBlank(ThisItem.Motif), ThisItem.Lib, "Motif : " &
  ThisItem.Motif) ; evh_btnH AccessibleLabel : … & ThisItem.Lib → … & Coalesce(ThisItem.Motif, ThisItem.Lib). Test : « Motif : Contrôle de conformité de CIR-CHJ-PMC-001 ».
Q13. Même alerte, même mot : coupe evc_lblStCirc « 3 flux sur un circuit d'un autre type » → n & If(n > 1, " affectations", " affectation") & " sur un circuit d'un
  autre type" (TdB, Qualité, Circuits disent « affectations »). TdB CHIFFRES (BIM : deux sources pour un lieu) : CircDepart → Coalesce(First(rout).'Point de départ du
  circuit'.Value, <actuel>), CircEnl → Coalesce(First(rout).'Zone d''enlèvement'.Value, <actuel>) ; Tronque : + colEnvType, colEnvRout, colEnvEtape dans le Max.

## Rejetées ou reportées (raison)
- Filtre par site hors coupe (gEnvSite, site gêne 3) : reporté au 2e site. Faisable sans contrôle au TdB, mais un filtre muet casserait « chiffre cliqué = chiffre
  affiché » (TdB = groupe ; gEnvSite reste celui de la dernière coupe). Il faudrait « Site X · retirer ce filtre » sur Points, Circuits, Qualité, Propositions (+1 contrôle
  chacun), Set(gEnvSite, Blank()) dans les liens du TdB, garder en Qualité les lignes sans BU (« — »). Invérifiable aujourd'hui : 1 site sur 24, tout CHJ.
- Ligne Circ remontée au-dessus de B2 : rejeté (mise en page ; B2 répond à « où est le B2 » ; Q3 marque la gravité). « Existe = Non » et BU hors coupe dans
  « À surveiller » (BIM) : rejeté, contrôle en plus au TdB (114) ; la ligne Qual y mène. Âge par ligne des propositions : rejeté (date par ligne ; avec Q11 la
  première est la plus ancienne, âge dans evr_lblVolAge). Unité dans evq_lblRegN (50 px, coupé) : rejeté, va au titre (Q7). « Opérations (12) » : = lignes affichées.
- Avant → après d'une affectation modifiée : rejeté, BeforeSnapshot/AfterSnapshot jamais lus (env_histo l. 5). Contrôle du « premier circuit » des fiches : reporté (juste avec 1 circuit, CircId de Q1 le permettra).
- Puce B2 grise (constat 12) : déjà corrigée dans env_fiches.puce_classe (DisabledColor, DisabledFill, DisabledBorderColor) ; YAML de sortie à régénérer, à revoir en aperçu.
- Laissés à TR6-A : retours Back(), fil d'Ariane, liens Melina, « flux » hors Q13, en-tête « Circuits » des types, BU de Qualité en lien, codes Melina. Au membre chargement : relecture du TdB.
