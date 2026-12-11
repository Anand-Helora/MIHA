# ENV · TR5 · Persona « chef de service hospitalier » (infirmier en chef, chirurgie orthopédique, CHJ)

## Qui je suis et ce que je viens chercher
Infirmier en chef de la chirurgie orthopédique au CHJ ; d'après la capture 09, mon étage est CHJ/A/N04 et ma utility sale CHJ/A/N04/057.
Pas technicien, quelques minutes entre deux tâches ; je connais mon étage et mes locaux, pas les codes Melina ni SharePoint.
Je veux savoir : quels déchets mon service produit et où les déposer, si mon étage a un problème signalé, à qui m'adresser.

## Mon parcours, écran par écran
**01 · Tableau de bord (10 secondes).** Je comprends : données de test, seul CHJ renseigné, 3 étages ont du B2 (« CHJ/A/N00, CHJ/A/N03, CHJ/A/N05 »).
Je ne trouve ni mon service ni mon étage : le titre dit « tableau de bord du groupe », c'est une vue de direction. Mots inconnus : « 8 BU sur 119 »,
« 16 affectations », « 1 circuit actif · CIR-CHJ-PMC-001, révision 1 · publié », « 12 sur 16 affectations sur un circuit d'un autre type », « n.c. » (pied).
Ce qui marche : « Ouvrir la coupe de CHJ » (env_btnCoupe) m'emmène au bon endroit.
**En-tête · recherche « Aller à : A +1, CHN reva… » (env_txtAller).** Je tape mon étage ou « ortho ». D'après le code (norah/tools/miha_t12.py l. 263 et 282-284),
un code d'étage ouvre Scr_Coupe (module Locaux) et un service ouvre Scr_Etage avec Metier « locaux » : je quitte l'Environnement sans le savoir (lu dans le code, pas en capture).
**02 · Coupe CHJ.** Le dessin parle : orange = B2. Mais dans le bloc A, les étages avec flux montrent un chiffre au lieu de leur code (« 1, 2, 2, 4, 1, 2, 3 »
sous « N08, N07 ») : je compte depuis le haut pour trouver N04 (evc_lblCase : If(Nb > 0, Text(Nb), Code), env_coupe.py l. 101 ; l'échelle des niveaux
`noms`, l. 128-129, est écrite mais jamais posée). J'apprends par evc_lblSous que « une BU = un étage ».
**03 · Volet de A/N03.** Rapide et utile : 4 déchets, « B2 » en orange. Gênes : noms coupés (« Déchets cytotoxiques et cytos… », « Déchets résiduels assimilés m… ») ;
« point CHJ/A/N03/063 » sans nom de local ; « circuit PMC » sous des cytotoxiques m'inquiète sans me dire quoi faire ; « 1 proposition(s) en attente » ;
les lignes de déchets ne s'ouvrent pas (evc_galFlux, aucun OnSelect).
**04 · Fiche BU A/N03.** Ce qui marche : une ligne par déchet, le clic ouvre la fiche du flux. Gênes : titre « Affectations de la BU (Melina-Flow) · 4 » ;
« n.c. » sur 3 lignes sur 4, sans explication à l'écran (puce_classe sans info-bulle, env_fiches.py l. 49-53) ; « CHJ/A/N03/063 » : est-ce une utility sale ?
« à vérifier : circuit PMC » en orange, mais vérifié par qui ? Textes coupés : « oui (Déchets cytotoxiques et » (evb_lblV4), « … Médicaments périmés ou non utilisés (rattachés »
(evb_lblCtrlNa). « Flux 4 sur 12 types » me fait croire qu'il en manque 8. « « Usage » : colonne pas encore créée dans la liste des BU (à décider). Aucun score,
aucun classement de BU. » : note de projet, pas pour moi. « 1 proposition du terrain en attente pour cette BU » est orange mais ne s'ouvre pas (evb_lblCtrlProp, simple texte).
« Ouvrir dans Melina » promet ma BU mais ouvre l'accueil de Melina (Launch(MELINA, {}), env_fiches.py l. 168 ; idem « Ouvrir le flux dans Melina », l. 252).
**05 · Fiche du flux cytotoxiques.** Le rappel B2 se lit. Gênes : « Code Melina « CYT » (code de liste, distinct de la classe) » ; « Stockage 24 h au plus … application
à l'hôpital à confirmer » : dois-je vider en 24 h ou non ? Les 4 cases « Pas encore dans les listes » (Collecteur, Agrément et échéance, Poids enlevés, Coûts) : du vide.
Le fil d'Ariane dit « Tableau de bord › Flux · … » alors que je viens de la fiche BU : je perds mon chemin.
**06 · Points de dépôt « B2 et autres flux ».** « Information · ce point reçoit du B2 et d'autres flux : contenants séparés à vérifier sur place. » : le seul message
qui me dit quoi faire, et chez moi. Gênes : evp_lblSous dit « local, capacité et enlèvements ne sont pas dans les listes » alors que l'écran 09 donne le local ;
aucun lien vers l'étage ; « Retour au tableau de bord » (evp_btnTdb) relit tout : voile de 20 à 25 s.
**09 · Étage A/N04 (mon étage).** L'écran que je cherchais : « utility sale · service chirurgie orthopédique · 10 m² », 2 déchets. Gênes : ma utility sale porte
« fiche « Existe = Non » » et « À vérifier : la fiche HEL-ISE porte « Existe = Non ». » : HEL-ISE ? la pièce existe, j'y passe chaque jour. Le sous-titre annonce
« 34 locaux existants (166 fiches « Existe = Non » écartées) » alors que la seule ligne affichée est « Existe = Non » (colEnvLoc garde les points « Non », env_etage.py l. 25 et 50).
« aucun flux B2 » (eve_lblDetPt) se lit « vous n'avez pas de déchets infectieux », alors que cela veut dire « rien d'encodé ». Chemin pour arriver ici :
tableau de bord → coupe → compter les étages → volet → « Locaux de l'étage » (evc_lblEtageBu).
**07 · Propositions du terrain.** « en attente » et « la plus ancienne attend depuis 6 jours » : clair. Gênes : colonne « Déchet » en codes « RES, PAP, VER, PIL, CON, MED »
(evr_lblLDec) ; « Anomalie local/QR » ; « saisies du 05/12 au 05/12 » (evr_lblVolAge) ; « Par BU » non cliquable, aucun filtre sur mon étage ;
« Décider dans Melina » : est-ce à moi de décider ?
**08 · Qualité des données.** Pas pour moi, mais mon étage y figure (« CHJ/A/N04 … type du circuit : PMC »). « Corriger dans Melina » : je n'ai sans doute pas les droits
et rien ne dit qui corrige. Depuis le tableau de bord, « 3 affectations B2 rattachées… » (env_lblSCircL) ouvre « Circuit d'un autre type · 12 écarts » : le compte change.
**10, 11, 12 · Types, circuits, historique.** Hors de mon besoin. Mots relevés : « Code LER : colonne pas encore créée dans Melina-Type (décision TR-B, à faire par
le propriétaire de Melina). » (evt_lblDetLer) ; code « B2 » du DASRI identique à la classe « B2 » (10) ; « Melina-Routing-Step » ; « Opération OP-20261204-202038-AFVL » (12).
Le trajet « → local poubelle CHJ/CU/S-1/001 → Compacteur 1 » (11) m'intéresse : seul endroit où je lis où partent les sacs, mais pour le PMC seulement.
**Revenir en arrière.** « Retour à l'écran précédent » (fiches, étage) : rapide. Mais revenir à la coupe vide le volet (COUPE fait Set(gEnvSel, 0), env_coupe.py l. 38) ;
le fil « Tableau de bord » et « Retour au tableau de bord » (evp_, evr_, evq_) relisent toutes les listes (OnVisible de Scr_EnvTdb sans condition, env_tdb.py l. 351-352).

## Mes 5 gênes les plus fortes, classées
1. **Bloquant · je ne retrouve pas mon étage.** Coupe : chiffres à la place des codes d'étage (02, evc_lblCase) ; la recherche de l'en-tête sort du module (env_txtAller).
   Correction : poser l'échelle `noms` déjà écrite (env_coupe.py l. 128-129) dans une image à gauche de la coupe (l'info-bulle de evc_lblCase
   donne bien « CHJ/A/N04 · 2 flux », mais seulement au survol de la souris).
2. **Bloquant · les alertes ne disent ni qui agit ni à qui m'adresser.** « à vérifier : circuit PMC » (04), « Existe = Non » (09), « Corriger dans Melina » (08),
   « Décider dans Melina » (07), et partout « Aucun nom de personne n'est affiché ». Correction : une ligne fixe sous evb_lblCtrlRgpd et sur l'étage :
   « Les écarts de saisie se corrigent par le propriétaire de Melina (pas par le service). Une question : <fonction à valider par Anand, pas un nom>. » ;
   renommer « Ouvrir dans Melina » et « Ouvrir le flux dans Melina » en « Ouvrir Melina (accueil) », puisque aucun paramètre n'est passé.
3. **Gênant · « où déposer » répond par un code.** Fiche BU et volet de la coupe : « CHJ/A/N03/063 » sans nom ; le nom n'est que sur l'écran étage (09).
   Correction : ajouter le 'Nom local' HEL-ISE lu par ID (comme PTNON, env_qualite.py l. 35-36, 9 points) dans evb_lblPtNoms et evc_lblFxPoint
   (« CHJ/A/N04/057 · utility sale ») ; dans evp_lblSous et evp_lblLocal, remplacer « local … pas dans les listes » par « capacité et enlèvements : pas dans les listes ».
4. **Gênant · jargon sur les écrans que j'utilise.** Corrections de texte : evb_lblAff « Affectations de la BU (Melina-Flow) » → « Déchets de l'étage et lieu de dépôt » ;
   puce_classe : rien quand la classe est vide, garder seulement « B2 » (10 types sur 12 sont « n.c. », capture 10) ; eve_lblDetPt et eve_lblLocNom : « la fiche HEL-ISE
   porte « Existe = Non » » → « local marqué supprimé dans l'inventaire des locaux : à signaler » ; « aucun flux B2 » → « aucun flux B2 encodé dans Melina » ;
   evr_lblLDec : nom du déchet au lieu du code ; evt_lblDetLer : retirer « (décision TR-B, … ) » ; evb_lblUsageNote et la ligne « Usage » : à retirer tant que la colonne n'existe pas.
5. **Gênant · revenir coûte du temps.** 20 à 25 s à chaque « Retour au tableau de bord » ou clic sur « Tableau de bord » dans le fil ; la coupe oublie l'étage choisi.
   Correction : OnVisible de Scr_EnvTdb : If(gEnvEtat <> "pret", LIRE) comme les autres écrans, et Set(gEnvEtat, "") dans pol_btnTdb pour relire à l'entrée du module ;
   dans COUPE, ne remettre gEnvSel à 0 que si la BU choisie n'est pas du site (garder le volet au retour).

## Ce qui me manque vraiment
1. **Entrer par mon service** (« chirurgie orthopédique » → écran étage de l'Environnement). Faisable avec les listes actuelles : l'index de recherche (Nature = Service)
   sert déjà à env_txtAller ; il suffit, quand gNav.Metier = "environnement", de poser gEnvSel (BU dont Title = SITE/BLOC/ETAGE dans Helora - Business Units)
   et d'ouvrir Scr_EnvEtage au lieu de Scr_Etage.
2. **Le nom du local de dépôt partout où le code apparaît** (fiche BU, volet, points, propositions). Faisable : 'Nom local' et 'Service' de HEL-ISE sont déjà lus par
   l'écran étage (env_etage.py l. 26) ; 9 points de dépôt seulement (DONNEES.md).
3. **Une fonction à qui m'adresser.** Pas dans les listes : DONNEES.md n'a aucune colonne de contact (« Rien sur : … collecteurs ») et la colonne Team de Melina-Routing est
   écartée exprès (TR4, D3). Faisable seulement en texte fixe, une fonction et jamais un nom, à valider par Anand.

## Ce que je ne veux surtout pas qu'on change
- L'orange du B2 sur la coupe et en pastille (02, 03, 04) : je vois tout de suite où sont les déchets à risque.
- Le volet qui s'ouvre au clic sur un étage (03) : la réponse en un clic, sans changer d'écran.
- L'écran étage avec nom du local, service et surface (09) : c'est la seule page qui parle ma langue.
- « Information · … contenants séparés à vérifier sur place » (04, 06, 09) : neutre, concret, une action que je peux faire.
- Le bandeau « Données Melina de test (fictives) » et la lecture seule : je sais que je ne casse rien.
- « Retour à l'écran précédent » sur les fiches et l'étage : rapide (Back), il me ramène où j'étais.
