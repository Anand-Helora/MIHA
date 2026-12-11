# ENV · TR5 · Persona « Responsable de site » (direction technique et logistique d'un site, ici le CHJ)

## Qui je suis et ce que je viens chercher
Je dirige la logistique interne d'un site du groupe (le CHJ aujourd'hui, d'autres demain) : locaux poubelle, zones d'enlèvement, compacteurs, parkings, équipes de collecte, prestataires.
Je viens chercher la vue de MON site : points de dépôt et locaux, circuits et trajets (départ, étapes, enlèvement), ce qui est à corriger et où, puis la comparaison avec les autres sites.
Je juge le nombre d'écrans pour arriver au local, le retour sans perdre le fil, l'attente, et si l'info me sert sur le terrain.

## Mon parcours, écran par écran
**Tableau de bord (01).** En 10 s je comprends : « 1 site sur 24 », « 8 BU sur 119 », « 12 en attente », « 3 BU avec un flux B2 », « 1 circuit actif · CIR-CHJ-PMC-001, révision 1 · publié », « contrôle « conforme » le 04/12/2026 ». La ligne « non calculable · couverture attendue, poids, coûts, permis » est honnête.
- Gêne : c'est le « tableau de bord du groupe » ; mon site n'est qu'une carte « CHJ 8/119 » ou « Ouvrir la coupe de CHJ ». « 9 points de dépôt » (env_lblTAffD) n'est pas un lien : pour voir mes 9 points je passe par « 3 points reçoivent du B2 et d'autres flux › » puis « Tous (9) ».
- Gêne : « départ CHJ/A/N02/004 · enlèvement CHJ/PKG/S-2/011 · 1 étape » (env_lblCircD) est du texte ; seul env_lblCircM ouvre les circuits.
- Trompe : « 3 affectations · B2 rattachées à un circuit d'un autre type › » (env_lblSCircL) ouvre Qualité sur « Circuit d'un autre type · 12 écarts » (08) : j'ai cliqué 3, j'en lis 12, les B2 aux lignes 1, 5 et 10 (tri par BU).
- Attente : chaque arrivée ici relit toutes les listes (OnVisible de Scr_EnvTdb lance LIRE sans condition, env_tdb.py scr()) : 20 à 25 s de voile.

**Coupe CHJ (02, 03).** Bon : « Avec B2 (3) », volet « CHJ/A/N03 · 4 affectations · CHJ/A/N03/063 · 1 proposition(s) en attente », « Fiche de la BU », « Locaux de l'étage ».
- Gêne : sur le bloc A le chiffre de flux remplace le code d'étage (evc_lblCase : If(Nb > 0, Text(Nb), Code)) : je lis « 1 2 2 4 1 2 3 » sans N00 à N06 ; la variable `noms` (codes de niveau, env_coupe.py coupe()) est calculée mais jamais posée.
- Gêne : au retour de la fiche BU le volet revient à « Choisissez une BU sur la coupe… » (COUPE, lancé à chaque OnVisible, finit par Set(gEnvSel, 0)).
- Gêne : lignes du volet (evc_galFlux) non cliquables ; le trajet (local poubelle CU/S-1, enlèvement PKG/S-2) n'est pas marqué ; il n'y a pas de bloc PKG (absent de Helora - Business Units).

**Fiche BU A/N03 (04).** Bon : classe et point par flux, « Adéquation du local au stockage : non renseignée (type de local à confirmer) ».
- Gêne : « CIR-CHJ-PMC-001 · à vérifier : circuit PMC » (evb_lblAffCirc) n'est pas un lien, alors qu'il l'est en 05 et 06 ; toute la ligne ouvre la fiche du flux (evb_btnAff, 964 px), même un clic sur le point de dépôt.
- Gêne : « 1 proposition du terrain en attente pour cette BU (groupe : 12 sur 29) » (evb_lblCtrlProp) n'ouvre rien ; textes coupés « oui (Déchets cytotoxiques et » et « …non utilisés (rattachés ».

**Fiche flux cytotoxiques (05).** Bon : « non applicable : aucun contrôle ne porte sur ce type », cadre « À vérifier dans Melina… », tuiles « Pas encore dans les listes » (Collecteur, Poids enlevés, Coûts) : je sais ce que je n'aurai pas. Le lien circuit marche.

**Points de dépôt (06).** Bon : « B2 et autres flux (3) », BU et circuit cliquables, « contenants séparés à vérifier sur place ».
- Gêne : aucun lien vers l'étage ou le local ; le sous-titre dit « local, capacité et enlèvements ne sont pas dans les listes » alors que l'étage (09) affiche le local HEL-ISE « utility sale · service chirurgie orthopédique · 10 m² ». Chemin réel : point › « BU (fiche) » › « Locaux de l'étage ».
- Gêne : « Retour au tableau de bord » (evp_lblTdb) : ouvert depuis un circuit (evl_lblAffPt), je perds le circuit et j'attends 20 à 25 s.

**Étage A/N04 (09).** Le plus utile sur le terrain : « Points de dépôt (1) / Tous les locaux (34) », local HEL-ISE, « À vérifier : la fiche HEL-ISE porte « Existe = Non » », « Ouvrir l'étage dans Locaux ».
- Gêne : « CIR-CHJ-PMC-001 · circuit PMC » (eve_lblFCirc) n'est pas un lien ; « 34 locaux existants » compte le 057 marqué « Existe = Non » (LIRE_LOC garde Non si point).
- Gêne : ouvert depuis le trajet (lien « CHJ/CU/S-1/001 », 11), l'étage ne choisit pas le local et ne dit pas qu'il est l'étape 10 : « Ce local n'est pas un point de dépôt dans Melina. » (eve_lblDetPt).

**Circuits (11).** Mon écran : trajet « 1 CHJ/A/N02/004 Départ », « 2 CHJ/CU/S-1/001 Étape · ordre 10 · Local poubelle », « 3 CHJ/PKG/S-2/011 Enlèvement · zone d'enlèvement », « Conforme · enregistré le 04/12/2026 · vaut pour le type PMC », BU desservies cliquables, B2 en tête.
- Gêne : lieux en codes seuls (« Compacteur 1 » n'est que dans la description) ; l'enlèvement n'est pas cliquable ; « Détails (Melina) » coupé à « …CHJ/A/N02/070 (ID », le reste en info-bulle. Fréquence, jours, contenant : non lus (TR4/SYNTHESE D3).

**Historique (12).** Bon : « Circuit CIR-CHJ-PMC-001 · retirer ce filtre », « ouvrir le circuit › ».
- Détail : « Opérations (12) » sur 19 ; la ligne dit « Opération terminée – CIR-CHJ-PMC-001 rév. 1 », il faut l'ouvrir pour lire « Contrôle de conformité de CIR-CHJ-PMC-001 » (evh_lblHLib = Lib, pas le motif).

**Qualité (08).** Bon : « Contrôles · 4 sur 8 avec des écarts », « MIHA ne corrige rien ».
- Gêne : une ligne d'écart ouvre toujours la fiche BU (evq_btnL) : pour « Local « Existe = Non » » (2) je veux l'étage ; « type du circuit : PMC » ne donne ni le code du circuit ni la liste où corriger ; « Corriger dans Melina » ouvre l'accueil de Melina.
- Charge : PTNON fait un LookUp HEL-ISE par point (9 aujourd'hui) ; à mesurer quand d'autres sites arriveront.

**Propositions (07).** Bon : « En attente (12) » par défaut, « la plus ancienne attend depuis 6 jours », « Par nature », « Par BU », « Décider dans Melina ».
- Gêne : tri du plus récent au plus ancien (LISTE : CapturedOn Descending) alors que je traite les plus anciennes ; « Par BU » (evr_lblVolBu) n'est pas un filtre ; « saisies du 05/12 au 05/12 » ; accès par la seule tuile du tableau de bord, sortie par « Retour au tableau de bord » (evr_lblTdb).

**Types (10).** Peu utile pour mon rôle ; « Sans classe (10) » parle. Code « B2 » du DASRI : renommage « INF » déjà prévu (TR3, TR-B 4).

**Revenir, changer de chemin.** « Retour à l'écran précédent » (Back) marche sur fiches, étage, circuits, historique. Points, Qualité, Propositions ont « Retour au tableau de bord » ; le fil d'Ariane « Tableau de bord » est sur chaque écran : les deux relisent tout. Tous les « Ouvrir Melina » ouvrent l'accueil de Melina, jamais ma BU, mon point ou mon circuit (Launch sans paramètre, Melina n'en lit pas).

## Mes 5 gênes les plus fortes, classées
1. **Bloquant · Le tableau de bord est le passage obligé et coûte 20 à 25 s à chaque passage.** Propositions ne s'ouvrent que par env_btnTProp ; evp_lblTdb, evq_lblTdb, evr_lblTdb et le fil d'Ariane y ramènent ; un tour B2 › point › circuit › qualité › propositions = 3 passages, plus d'une minute de voile.
   Correction : dans env_tdb.py scr(), remplacer `{LIRE}` de l'OnVisible par `If(gEnvEtat <> "pret" || DateDiff(gEnv.Le, Now(), TimeUnit.Minutes) >= 15, {LIRE})` (le bandeau « lu le 11/12/2026 23:47 » donne déjà l'âge) ; les trois liens deviennent « Retour à l'écran précédent » avec Back(ScreenTransition.None).
2. **Gênant · Du trajet ou du point de dépôt, je n'arrive pas au local.** « CHJ/CU/S-1/001 » (11) ouvre l'étage sans choisir le local (evl_lblTrLieu ne pose que gEnvSel) ; l'écran Points (06) n'a aucun lien vers l'étage.
   Correction : dans TRAJET ajouter `LocId: Switch(k.Value, 1, c.DepId, n, c.EnlId, s.LieuId)`, poser `Set(gEnvLocVoulu, ThisItem.LocId)` avant Navigate ; dans CHOIX d'env_etage.py, après la relecture des locaux : `If(gEnvLocVoulu in colEnvLoc.Id, Set(gEnvLocFiltre, "tous"); Set(gEnvLoc, gEnvLocVoulu)); Set(gEnvLocVoulu, Blank())`. Même passage depuis le titre evp_lblDet (« Point CHJ/A/N00/029 ») rendu cliquable vers l'étage de sa BU.
3. **Gênant aujourd'hui, bloquant au 2e site · Pas de vue « mon site » hors de la coupe.** Le site choisi (gEnvSite, liste « CHJ · 8 BU avec flux sur 119 », 02) ne filtre ni Points (« Points · 3 sur 9 »), ni Circuits, ni Qualité, ni Propositions : invisible tant que tout est CHJ.
   Correction : ajouter `(IsBlank(gEnvSite) || Site = gEnvSite)` aux FILTRE d'env_points et d'env_circuits, `StartsWith(BUCode, gEnvSite & "/")` dans env_props, `StartsWith(BU, gEnvSite & "/") || BU = "—"` dans env_qualite ; une étiquette « Site CHJ · retirer ce filtre » sur le modèle de evh_lblFCode (12).
4. **Gênant · Revenir à la coupe efface la BU choisie.** Fiche BU › « Retour à l'écran précédent » : volet de 02 au lieu de celui de 03 (COUPE finit par `Set(gEnvSel, 0); Set(gEnvBu, Blank())`).
   Correction : déplacer ces deux Set dans evc_ddSite.OnChange ; finir OUVRIR par `Set(gEnvBu, LookUp(colEnvCoupe, Id = gEnvSel)); If(IsBlank(gEnvBu), Set(gEnvSel, 0))`. Poser aussi les codes de niveau déjà calculés (`noms`) à gauche de la coupe.
5. **Gênant · Qualité : je vois l'écart, pas où le traiter.** evq_btnL ouvre toujours la fiche BU ; « type du circuit : PMC » sans code de circuit ; les 3 B2 du tableau de bord dispersées dans 12 lignes (08).
   Correction : OnSelect de evq_btnL = `If(ThisItem.Regle = "existenon", Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvEtage, ScreenTransition.None), <actuel>)` ; note de la règle autre = `"circuit " & f.CircuitCode & " de type " & f.CircuitType & " · à corriger dans Melina-Flow"` ; champ `Rang: If(f.Classe = "B2", 0, 1)` dans ligne() et tri de L par Rang puis BU.

## Ce qui me manque vraiment
1. **Le trajet sur mes plans** : sur la coupe, marquer les étages du départ, des étapes et de l'enlèvement ; dans l'étage, « étape 10 du circuit CIR-CHJ-PMC-001 » sur le local ; nom HEL-ISE des lieux (« Compacteur 1 »). Faisable avec les listes actuelles : Melina-Routing (point de départ, zone d'enlèvement), Melina-Routing-Step (local intermédiaire, type d'étape), HEL-ISE (« Nom local », déjà lu par l'étage). Limite : CHJ/PKG/S-2 n'est pas une BU, donc pas de case sur la coupe.
2. **L'exploitation des circuits** : fréquence, jours de collecte, horaire, type de contenant. Colonnes Frequency, CollectionDays, Schedule, ContainerType présentes dans Melina-Routing (TR4/DONNEES_TR4.md l. 15-16) mais non lues (TR4 D3) ; remplissage non vérifié : faisable après décision. Enlèvements réels, poids, coûts, collecteur : non faisable (DONNEES.md « Rien sur : poids, enlèvements, coûts, collecteurs, permis »).
3. **Comparer les sites** : une ligne par site déployé (BU avec flux, points, points B2 et autres, circuits actifs et état du contrôle, propositions en attente et la plus ancienne, écarts), sans classement ni score. Faisable avec les colonnes actuelles (site de la BU, premier segment des codes de point et de circuit, BUCode des propositions) ; non vérifiable aujourd'hui (1 site sur 24).

## Ce que je ne veux surtout pas qu'on change
- Le bandeau « Données Melina de test (fictives) · 1 site renseigné sur 24 · lecture seule, lu le … » : je sais de quand datent les chiffres.
- Le trajet numéroté Départ / Étape / Enlèvement et « Contrôle du trajet (Melina) » avec « vaut pour le type PMC » : pas de faux « conforme » sur mes DASRI.
- L'étage : « Points de dépôt / Tous les locaux », le local HEL-ISE, « Existe = Non » en orange, « Ouvrir l'étage dans Locaux ».
- La coupe et son filtre « Avec B2 », le volet BU avec le point de chaque flux.
- Le ton « à vérifier sur place », « MIHA ne juge pas le point », et aucun nom de personne.
