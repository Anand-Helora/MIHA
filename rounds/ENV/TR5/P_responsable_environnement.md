# TR5 · Persona « responsable environnement du groupe » (11/12/2026)

## Qui je suis et ce que je viens chercher
Responsable environnement d'Helora (Wallonie) : je réponds de l'AGW du 30/06/1994 (classes A, B1, B2), des filières, des collecteurs agréés et des preuves d'élimination ; je pilote Melina.
Dans MIHA je cherche : où est le B2, si chaque flux suit un circuit de son type, si les données sont fiables, ce qui attend ma décision, ce qui a été fait.
Je lis les mots de près : un code n'est pas une classe, un flux n'est pas une affectation, « conforme » ne vaut que pour ce qui a été contrôlé.

## Mon parcours, écran par écran
### 1. Tableau de bord (capture 01, env_tdb.py)
- Marche : en 10 s, « 1 site sur 24 », « 3 BU avec un flux B2 (infectieux, cytotoxiques) », « lu le 11/12/2026 23:47 », et « absent : Produits chimiques de laboratoire » (env_lblTAffD).
- Gêne : la simple présence de B2 (« 3 BU », env_lblSB2P, style « b2 ») est en orange plein ; l'écart qui m'inquiète, « 3 affectations · B2 rattachées à un
  circuit d'un autre type » (env_lblSCircP), a le même contour que « 3 points … Information ». À l'hôpital, du B2 c'est normal ; du B2 sur un circuit PMC, non.
- Gêne : ce lien ouvre Qualité avec gEnvQual = "autre" : je clique « 3 », j'obtiens « Circuit d'un autre type · 12 écarts » triés par BU (env_qualite.py l. 65),
  mes 3 B2 en lignes 1, 5 et 10 (08). « 12 sur 16 affectations … › » (env_lblSQualL) mène au même écran : deux lignes, une destination.
- Gêne : la tuile « 12 en attente » est cliquable (env_btnTProp) mais rien ne le montre (ni souligné ni « › ») ; aucun accès à l'historique ni à « Tous » les points.
- Gêne : chaque retour ici relit toutes les listes : OnVisible avec LIRE sans condition (env_tdb.py l. 351-352), voile de 20 à 25 s ; les autres écrans font
  If(gEnvEtat <> "pret", LIRE).
### 2. Où est le B2 : coupe, fiche BU, points, étage (02, 03, 04, 06, 09)
- Marche : « Avec B2 (3) » (evc_lblF_b2), pastille B2 orange et « n.c. » gris (03) ; filtre points « B2 et autres flux (3) » (06), exactement ma question.
- Gêne : comptes à recouper seul : coupe « Sans flux (109) » contre « 111 BU des sites renseignés sans flux » (01) ; la clé, « 2 BU hors coupe (étage NA, TOUS) », est en petit en bas.
- Gêne (vocabulaire) : volet 03 « 4 affectations » puis « 3 flux sur un circuit d'un autre type » (evc_lblStCirc) ; 06 « 3 flux · 1 BU » (evp_lblPtDet) puis
  « 3 affectations » (evp_lblDetSous) ; 04 « Flux 4 sur 12 types ». Pour moi un flux est un type de déchet, pas une ligne BU + type + point.
- Gêne : 04 coupe « Classe B2 oui (Déchets cytotoxiques et » et « … Médicaments périmés ou non utilisés (rattachés » ; « 1 proposition du terrain en attente
  pour cette BU » est orange mais n'est pas un lien (evb_lblCtrlProp) ; le point « CHJ/A/N03/063 » non plus (evb_lblPtNoms).
- Gêne : « Retour à l'écran précédent » depuis 04 rend la coupe sans A/N03 choisie : COUPE refait Set(gEnvSel, 0) à chaque ouverture (env_coupe.py l. 38).
- Gêne : du point au local, pas de lien sur 06 : « BU (fiche) » puis « Locaux de l'étage » (3 clics). Points, Propositions, Qualité n'ont que « Retour au tableau
  de bord » (evp_lblTdb, evr_lblTdb, evq_lblTdb), donc 20 à 25 s.
- Gêne (fiabilité) : 09 annonce « 34 locaux existants (166 fiches « Existe = Non » écartées) » mais le seul point listé porte « fiche « Existe = Non » » :
  colEnvLoc garde les fiches Non qui sont des points (env_etage.py l. 25) et eve_lblSous les compte parmi les « existants » (l. 50).
- Gêne (texte AGW) : 06 « classes séparées … (art. 4), sauf mélange … (art. 3) » n'est plus marqué « interprétation, à valider » (TRAME n° 7, env_points.py l. 4-5).
### 3. Suivre un flux, son circuit, l'historique (05, 11, 12)
- Marche : 05 « Code Melina « CYT » (code de liste, distinct de la classe) », « Contrôle : non applicable : aucun contrôle ne porte sur ce type », bloc
  « Pas encore dans les listes » (Collecteur, Agrément et échéance, Poids enlevés, Coûts). 11 : « Conforme » « enregistré le 04/12/2026 · vaut pour le type PMC »,
  écarts de MIHA à part, « Desservi » avec les 3 B2 en tête et « ≠ » (evl_galAff, Rang). C'est l'écran qui répond le mieux à ma question de cohérence.
- Gêne : 11 « Description (Melina) : … → local poubelle CHJ/CU/S-1/001 → Compacteur 1 » : sur des données réelles, du DASRI suivrait ce trajet ; ce n'est pas
  seulement de la « qualité des données ». MIHA a raison de ne pas juger, mais l'entrée du tableau de bord doit mener ici.
- Gêne (réglementaire) : 05 « Obligations de la classe B2 (rappel du texte) », art. 3, 4, 11, 14, pied « AGW du 30/06/1994 (Wallex) » (evf_lblPied) ; or
  DECISIONS_TR3 l. 36 : articles « relus par résumé (Wallex inaccessible) : à relire mot à mot ». Je ne peux pas citer cet écran dans un audit.
- Gêne : « non renseigné » sous « Pas encore dans les listes » (evf_imgAbs) fait croire à une case vide à remplir ; la colonne n'existe pas.
- Gêne : fil d'Ariane de 05 « Tableau de bord › Flux · Déchets cytotoxiques et cytostatiq… » alors que je viens de Coupe › A/N03 (FIL0 fixe, env_fiches.py l. 258).
- 12 marche : regroupement par opération, « Motif (Melina) : Contrôle de conformité de CIR-CHJ-PMC-001 ». Gêne : la liste montre « Opération terminée – CIR-CHJ-PMC-001
  rév. 1 » (evh_lblHLib = Title), pas le motif ; « Opérations (12) » sur 19 ; « Affectation modifiée » ne dit ni laquelle ni quoi ; seule entrée : lien de 11.
### 4. Qualité des données (08)
- Marche : 8 contrôles nommés ; « Type non classé 10 » me dit ce que j'ai à saisir dans Melina-Type.
- Gêne : nombres sans unité : 12 = affectations, 10 = types, 2 = BU, et « Local « Existe = Non » 2 » = 2 affectations d'un seul point (CHJ/A/N04/057, 09 ;
  règle existenon sur colEnvFlux, env_qualite.py l. 42) alors que le texte dit « Point de dépôt dont la fiche HEL-ISE porte … ».
- Gêne (où corriger) : « Corriger dans Melina » pour tout, et sous-titre « les corrections se font dans Melina » ; or « BU hors coupe » se corrige dans
  Helora - Business Units et « Existe = Non » dans HEL-ISE (« à vérifier dans HEL-ISE ou Melina »).
- Gêne : « MIHA le relit à la prochaine ouverture (ou Réessayer) » (evq_lblEcNote) est faux : PREP ne relit que si gEnvEtat <> "pret" (l. 63) et « Réessayer »
  n'apparaît qu'en erreur ; seule l'ouverture du tableau de bord relit.
- Détail : « Déchets d'activités de soins à risque infe… » (evq_lblLType, Wrap false) : la partie qui désigne le B2 est coupée.
### 5. Propositions du terrain (07)
- Marche : « 12 sur 29 propositions », « la plus ancienne attend depuis 6 jours », par nature, par BU, aucun nom. Détail : « saisies du 05/12 au 05/12 » (evr_lblVolAge).
- Gêne : tri du plus récent au plus ancien (CapturedOn Descending, env_props.py l. 22) : ce qui attend le plus est en bas ; pas d'âge par ligne.
- Gêne : colonne « Déchet » = code Melina (RES, PAP, VER, PIL, CON, MED) : « CON » est aussi le site CON (01), et des propositions citent « B2 » pour le
  DASRI (DECISIONS_TR3 l. 32).
### 6. Revenir, changer de chemin
- Cinq libellés pour le même Launch(MELINA, {}) sans paramètre, qui ouvre l'accueil : « Ouvrir Melina », « Ouvrir dans Melina », « Ouvrir le flux dans Melina »
  (promet un flux), « Décider dans Melina », « Corriger dans Melina ». Je dois retrouver la BU ou la proposition à la main.
- Trois façons de revenir : « Retour à l'écran précédent » (fiches, étage, types, circuits, historique), « Retour au tableau de bord » (points, propositions,
  qualité), fil d'Ariane « Tableau de bord » ; les deux dernières coûtent 20 à 25 s.
- Types (10) : Code « B2 » du DASRI juste à côté de la Classe « B2 » (evt_lblTyCode) ; légende « « hors » : Hors AGW 1994 » sans aucun type « hors » ;
  DEEE « [TEST pire cas] à supprimer ».

## Mes 5 gênes les plus fortes, classées
1. Gênant — B2 sur un circuit d'un autre type : mis au même niveau qu'une information, et le lien « 3 » ouvre 12 lignes mêlées (01, 08). Correction :
   env_lblSCircL ouvre Scr_EnvCircuits (même OnSelect que env_lblCircM : 3 B2 en tête, « ≠ », « vaut pour le type PMC ») ; dans Qualité, lignes B2 d'abord (L).
2. Gênant — 20 à 25 s à chaque retour au tableau de bord, seul retour de 3 écrans. Correction : OnVisible du TdB en If(gEnvEtat <> "pret", LIRE) comme ailleurs ;
   relecture volontaire par le « lu le … » du bandeau (env_lblBandeau en lien « relire ») ; « Retour au tableau de bord » remplacé par « Retour à l'écran précédent ».
3. Gênant — références AGW présentées comme « rappel du texte » et « (Wallex) » sans relecture mot à mot (05, 06). Correction : titre « Obligations de la
   classe B2 (résumé, articles à relire) », pied « AGW du 30/06/1994, résumé non relu sur Wallex », jusqu'à ma relecture ; je fournis le texte exact.
4. Gênant — codes Melina lus comme classes ou sites : Code « B2 » (10), « CON » en colonne Déchet (07). Correction : dans Melina, code B2 → INF (TR-B n° 4,
   je m'en charge) ; dans MIHA, colonne « Déchet » = nom du type (LookUp colEnvType sur 'Code du déchet'), code en info-bulle ; en-tête « Code Melina » dans evt_.
5. Gênant — les chiffres de fiabilité ne sont pas fiables eux-mêmes : unités absentes (08), « Existe = Non 2 » = 1 point, « 34 locaux existants » (09),
   promesse de relecture fausse. Correction : unité dans evq_lblRegN (« 12 aff. », « 10 types », « 2 BU ») et « 1 point (2 aff.) » ; eve_lblSous compte
   Filter(colEnvLoc, !Non) ; evq_lblEcNote : « relu au retour au tableau de bord » ; lien Qualité « Corriger dans HEL-ISE / dans la liste des BU » selon la règle.

## Ce qui me manque vraiment
1. Collecteur agréé, n° et échéance d'agrément, preuves d'élimination (conservées 5 ans), poids par flux B2 : non faisable, DONNEES.md « Rien sur : poids,
   enlèvements, coûts, collecteurs, permis » ; à créer dans Melina.
2. Où le B2 est attendu mais absent (étage de soins sans DASRI) : non faisable, pas de type de BU (DONNEES.md l. 35) ; liste Melina-UsageBU à créer (TR-A).
3. Ce qui a changé sur une affectation (type, point, circuit avant → après), consultable depuis la fiche BU : en partie faisable ; BeforeSnapshot et
   AfterSnapshot existent dans Melina-History (env_histo.py l. 5, pas dans DONNEES.md) mais ne sont pas lus ; n'en extraire que type, point, circuit, sans nom.

## Ce que je ne veux surtout pas qu'on change
- Lecture seule et « MIHA ne juge pas » ; « n.c. » sans classe par défaut (10) : jamais de classe devinée.
- « vaut pour le type PMC » (11) et « non applicable : aucun contrôle ne porte sur ce type » (05) : un « conforme » ne s'étend jamais à un autre type.
- L'écran Circuits (11) : contrôle de Melina et écarts de MIHA séparés, B2 en tête avec « ≠ ».
- Le bandeau « Données Melina de test (fictives) … lu le … », « Code Melina « CYT » (code de liste, distinct de la classe) », les filtres « Avec B2 » et
  « B2 et autres flux », et l'absence de tout nom de personne.
