# TR5 · Persona BIM SUPPORT (référentiels HEL-ISE et BU, codes de locaux, maintenance de MIHA)

## Qui je suis, ce que je viens chercher
- Je maintiens MIHA, HEL-ISE (locaux SITE/BLOC/ETAGE/NUMERO, colonne « Existe ? ») et « Helora - Business Units » (une BU = un étage).
- Je viens vérifier que chaque chiffre se retrouve dans une liste et une colonne, et repérer les écarts Melina / HEL-ISE / BU qu'il me revient de corriger.
- Je juge aussi la cohérence entre écrans, le temps de chargement, l'accessibilité des liens et le coût de maintenance du code.

## Mon parcours, écran par écran
**01 Tableau de bord (env_)**
- Ce qui marche : le pied cite les 5 listes ; les 4 tuiles se recalculent toutes dans CHIFFRES (env_tdb.py l. 84-103).
- Ce qui gêne : chaque retour ici relit les 6 listes. L'OnVisible appelle {LIRE} sans condition (l. 351-352), alors que les autres écrans font If(gEnvEtat <> "pret", LIRE) (env_coupe.py l. 239). D'où le voile de 20 à 25 s, par le fil « Tableau de bord » comme par « Retour au tableau de bord ».
- Ce qui gêne : « 3 affectations · B2 rattachées à un circuit d'un autre type › » ouvre Qualité sur « Circuit d'un autre type · 12 écarts » (gEnvQual "autre", l. 268). Je clique sur 3 et je lis 12, sans les B2 en tête (tri BU puis type, env_qualite.py l. 65). Correction : ouvrir plutôt Scr_EnvCircuits, dont la partie C2 range déjà les 3 B2 en tête (Rang 0).
- Ce qui gêne : « À surveiller » ne dit rien des points « Existe = Non » ni des « BU hors coupe », pourtant comptés dans Qualité (08). Ce sont mes écarts.
- Détail : « départ CHJ/A/N02/004 · enlèvement CHJ/PKG/S-2/011 » (env_lblCircD) vient des colonnes « (historique) » (l. 100-101), alors que l'écran 11 lit d'abord la recherche HEL-ISE. Cela fait deux sources pour un même lieu : prendre Coalesce('Point de départ du circuit'.Value, …historique).
- Détail : « saisies le 5/12 » (format "d/m", l. 153), alors que 07 affiche « 05/12 ».

**02-03 Coupe CHJ (evc_)**
- Ce qui marche : même dessin que Locaux (CoupeSvg, GeoCoupe) ; les filtres sont comptés ; le volet est clair.
- Ce qui gêne (traçabilité) : la coupe affiche « Sans flux (109) » et « 2 BU hors coupe (étage NA, TOUS) », mais 01 affiche « 111 BU des sites renseignés sans flux ». evc_lblHors donne les étages, pas les BU (HorsNoms, l. 37), et ces BU ne sont pas cliquables. Correction : écrire en 01 « 111 BU … sans flux (dont 2 hors coupe) ».
- Ce qui gêne : « Ouvrir dans Melina » (evc_lblMelinaBu) a pour info-bulle « … (BU CHJ/A/N03) », mais Launch(MELINA, {}) (l. 191) ouvre l'accueil de Melina. Le « Ouvrir Melina » d'en-tête n'a pas d'icône, celui de 01 en a une.
- Ce qui gêne : le volet dit « 4 affectations » puis « 3 flux sur un circuit d'un autre type » (evc_lblStCirc) : deux mots pour la même chose.
- Accessibilité : les cases evc_lblCase n'ont qu'un Tooltip (l. 114) et pas d'AccessibleLabel. Un lecteur d'écran lit « 2 » ou « N03 » sans nommer la BU.
- Code : le « code de niveau » est testé de deux façons, IsMatch NIV pour colEnvCoupe (l. 26) et RangEtage pour gEnvBlocs (l. 29).

**04 Fiche BU A/N03 (evb_)**
- Ce qui marche : site, pôle, bloc et étage sont lus dans Helora - Business Units ; le lien « Locaux de l'étage » est là.
- Ce qui gêne : la colonne Circuit affiche « CIR-CHJ-PMC-001 · à vérifier : circuit PMC » en orange, sans lien (evb_lblAffCirc ; toute la ligne evb_btnAff ouvre la fiche du flux). En 05 et 06, ce même texte est un lien.
- Ce qui gêne : deux textes sont coupés. « oui (Déchets cytotoxiques et » (evb_lblV4, 36 px) et « … (rattachés » (evb_lblCtrlNa, 40 px).
- Ce qui gêne : « 1 proposition du terrain en attente pour cette BU » est en orange mais n'est pas un lien (evb_lblCtrlProp).
- Ce qui gêne (mon référentiel) : « « Usage » : colonne pas encore créée dans la liste des BU (à décider) » (evb_lblUsageNote) contredit DECISIONS_TR3, qui prévoit une liste séparée « Melina-UsageBU » et rien d'écrit dans Helora - Business Units.
- Ce qui gêne : le contrôle affiché est celui du premier circuit actif (gEnv.CircCode, env_fiches.py l. 139-142), pas forcément celui des affectations de la BU.

**05 Fiche du flux cytotoxiques (evf_)**
- Ce qui marche : la classe B2 avec son texte ; le code « CYT » est distingué de la classe ; le bloc « Pas encore dans les listes ».
- Ce qui gêne : le fil affiche « Tableau de bord › Flux · … » alors que je viens de Coupe › A/N03, car ce fil est fixe (l. 258). « Retour à l'écran précédent » fait Back(). Le même écran a donc deux « retours » qui ne mènent pas au même endroit.
- Ce qui gêne : la BU « CHJ/A/N03 » est en blanc gras, sans soulignement (evf_lblBuNom), sous l'en-tête « BU (un clic ouvre la fiche) ». « Ouvrir le flux dans Melina » n'envoie aucun paramètre (l. 252).

**06 Points de dépôt (evp_)**
- Ce qui marche : les 3 filtres, l'étiquette « B2 et autres » sans alarme, les BU soulignées (evp_lblFBu).
- Ce qui gêne : « Un point = un code de Melina ; local, capacité et enlèvements ne sont pas dans les listes » (evp_lblSous), puis « Local … pas encore dans les listes » (evp_lblLocal). C'est faux pour le local : le point de dépôt est une recherche HEL-ISE (ID 4385, 640…, DONNEES.md), et l'étage lit déjà son nom, son service, sa surface et « Existe ? » (env_etage.py l. 25-26). Aucun lien ne mène du point à son local.
- Ce qui gêne : « Retour au tableau de bord » fait Navigate vers le tableau de bord (20 à 25 s), au lieu de « Retour à l'écran précédent ».

**07 Propositions (evr_)**
- Ce qui marche : statuts comptés, aucun nom de personne, regroupements « Par nature » et « Par BU ».
- Ce qui gêne : la colonne « Local » (CHJ/A/N02/070…) est un texte simple, jamais rapproché de HEL-ISE. « Par BU » n'est pas cliquable. Il n'y a pas de filtre par nature, alors que « Anomalie local/QR : 1 » me concerne directement.
- Détail : « Décider dans Melina » ouvre l'accueil ; « saisies du 05/12 au 05/12 » ; « Retour au tableau de bord » (20 à 25 s).

**08 Qualité des données (evq_)**
- Ce qui marche : 8 contrôles nommés ; chaque description cite sa liste.
- Ce qui gêne : « Local « Existe = Non » » affiche 2, mais il s'agit de 2 affectations sur un seul local (CHJ/A/N04/057, cf. 09). Le code crée une ligne par affectation (env_qualite.py l. 42), alors que le texte parle de « Point de dépôt dont la fiche HEL-ISE… ».
- Ce qui gêne : « Corriger dans Melina » et « les corrections se font dans Melina » (l. 73, l. 120) valent pour tous les contrôles. Or « Existe = Non » se corrige dans HEL-ISE et « BU hors coupe » dans Helora - Business Units. Le clic sur une ligne ouvre la fiche BU (l. 99), pas l'étage où se trouve le local.
- Ce qui gêne : « MIHA le relit à la prochaine ouverture (ou Réessayer) » (evq_lblEcNote) est faux pour Melina. Rouvrir Qualité ne relit pas Melina (PREP l. 63), et Réessayer n'apparaît qu'en cas d'erreur (env_tdb.py l. 315-317). Seul HEL-ISE est relu (PTNON). La BU (evq_lblLBu) est en blanc, sans soulignement.

**09 Étage A/N04 (eve_)**
- Ce qui marche : HEL-ISE est lu de façon délégable (StartsWith(Title, "CHJ/A/N04/")) ; nom, service et surface sont affichés ; l'écart est signalé en orange ; le lien « Ouvrir l'étage dans Locaux » est là.
- Ce qui gêne (chiffre faux) : « 34 locaux existants (166 fiches « Existe = Non » écartées) » et « Locaux · 1 sur 34 », alors que le seul point affiché porte « fiche « Existe = Non » ». colEnvLoc garde les points « Existe = Non » (l. 25) et le sous-titre compte toute la collection (l. 50). En réalité : 33 locaux existants, plus 1 point de dépôt sur une fiche « Existe = Non ».
- Ce qui gêne : « Ouvrir l'étage dans Locaux » passe Local: "" (l. 123), donc le local choisi n'est pas transmis. Le fil « Coupe · CHJ › A/N04 » a la même forme que celui de la fiche BU (« A/N03 ») pour un autre écran. Correction : « Étage A/N04 » et « BU A/N03 ».

**10 Types (evt_)**
- Ce qui marche : 12 types ; les comptes ; « n.c. » ; la description Melina (« [TEST pire cas] à supprimer » pour DEEE).
- Détail : le code « B2 » du DASRI est à côté de la classe « B2 » (le renommage en INF décidé en TR3 n'est pas fait). La colonne « Circuits » compte les circuits de ce type (l. 22) : le DASRI affiche « 0 » alors que ses 2 affectations sont sur un circuit PMC. Renommer en « Circuits de ce type ».

**11 Circuits (evl_) et 12 Historique (evh_)**
- Ce qui marche : jointures par ID de ligne ; « Contrôle du trajet (Melina) » séparé des « Écarts relevés par MIHA » ; historique sans auteur ni JSON ; filtre par circuit qu'on peut retirer.
- Ce qui gêne : l'enlèvement « CHJ/PKG/S-2/011 » n'est pas cliquable. La raison (« Étage CHJ/PKG/S-2 absent de la liste des BU ») n'apparaît que dans l'info-bulle de evl_lblTrLieu, et aucun contrôle qualité ne la reprend.
- Ce qui gêne : le lien « CHJ/A/N02/004 » ouvre l'étage A/N02 sur le filtre « Points de dépôt » (/070), pas sur le local /004, car LIRE_LOC remet gEnvLoc à vide (env_etage.py l. 22).
- Détail : les ID HEL-ISE (574, 59006, 9121) n'apparaissent que dans le texte libre, coupé à « (ID » (evl_lblCtrlDet). « Ouvrir Melina » n'a pas d'icône ici.

**Code (maintenance)**
- La règle « autre type » compare les noms (CircuitType <> TypeNom) dans env_tdb l. 94/96, env_coupe l. 161/180, env_fiches l. 27, env_points l. 77 et env_qualite l. 26, mais les ID dans env_circuits (colEnvCircAff). Le même « 12 » a donc deux définitions. Correction : calculer Autre une seule fois dans FLUX (l. 69-74), par l'ID.
- LIRE (env_tdb.py l. 107-113) est recopiée dans l'OnVisible et dans Réessayer des 11 écrans. Chaque écran compte 101 à 137 contrôles (sortie/*.yaml, enfants compris). Tronque ne surveille que 3 listes sur 6 (l. 103).

## Mes 5 gênes les plus fortes
1. **Gênant (chiffres faux) : « Existe = Non » mal compté et mal orienté (09, 08).** Correction : env_etage.py l. 50 → CountRows(Filter(colEnvLoc, !Non)) & " locaux existants", puis le nombre de points sur une fiche « Existe = Non ». En Qualité, compter « 2 affectations sur 1 local » ; evq_lblSous → « corrections dans la liste source (Melina, HEL-ISE, Helora - Business Units) » ; ajouter « à corriger dans Helora - Business Units » à la description de la règle etage.
2. **Gênant (temps) : 20 à 25 s à chaque retour au tableau de bord (01, fil d'Ariane, 06-07-08), et une relecture annoncée qui n'a pas lieu (08).** Correction : env_tdb.py l. 352 → If(gEnvEtat <> "pret" || DateDiff(gEnv.Le, Now(), TimeUnit.Minutes) >= 15, {LIRE}). Corriger evq_lblEcNote pour dire quand Melina et HEL-ISE sont vraiment relus.
3. **Gênant : le point de dépôt est coupé de son local HEL-ISE (06, 11).** Correction : texte de evp_lblSous et evp_lblLocal → « un point = un local HEL-ISE cité par Melina-Flow ». Rendre le titre evp_lblDet cliquable vers l'étage du point (clé SITE/BLOC/ETAGE, comme evl_galTrajet). Ajouter gEnvLocVoulu, lu par CHOIX d'env_etage après LIRE_LOC, et le réutiliser dans evl_lblTrLieu.
4. **Gênant : les liens communs sont incohérents.** Six libellés existent pour le même Launch(MELINA, {}), et trois d'entre eux promettent une cible qu'ils n'ouvrent pas (« Ouvrir le flux dans Melina », « Corriger dans… », « Décider dans… »). Il y a aussi deux sortes de retour. Correction : « Ouvrir Melina » sans icône partout (choix TR4 D7, 6 images de moins), info-bulles sans « (BU …) » ni « (flux …) ». evp_, evr_ et evq_btnTdb → « Retour à l'écran précédent », Back().
5. **Détail (accessibilité) : des liens qu'on ne reconnaît pas.** evf_lblBuNom et evq_lblLBu sont en blanc, alors que les BU sont soulignées en 06, 07, 09 et 11 ; evb_lblAffCirc n'est pas un lien ; evc_lblCase n'a pas d'AccessibleLabel. Correction : AccentTexte et Underline ; OnSelect = ALLER sur evb_lblAffCirc, avec evb_btnAff réduit à la colonne type ; AccessibleLabel = la formule du Tooltip.

## Ce qui me manque vraiment
- Un contrôle qualité « lieu sans BU » : un étage de lieu du trajet ou de point absent de Helora - Business Units (CHJ/PKG/S-2, 11). C'est faisable : colEnvRout, colEnvEtape et colEnvBU sont déjà lus, avec la même clé que evl_galTrajet.
- Les BU hors coupe nommées et cliquables vers leur fiche, dans la coupe (evc_lblHors) comme dans le tableau de bord. C'est faisable avec colEnvBU (Title, Etage).
- Les locaux des propositions (LocalCode, SuggestedLocalCode) confrontés à HEL-ISE (local inconnu ou « Existe = Non »), avec un filtre par nature (PropKind). C'est faisable : recherche par Title, délégable, 12 en attente. En revanche, ouvrir la proposition elle-même dans Melina n'est pas faisable, car Melina ne lit aucun paramètre (TR4 § 6).

## Ce que je ne veux surtout pas qu'on change
- La lecture seule et le pied « Sources : … » de chaque écran, qui cite listes et colonnes (« HEL-ISE (« Existe ? » des points) », « Melina-Routing (type du circuit) »).
- Les codes complets SITE/BLOC/ETAGE/NUMERO (CHJ/A/N03/063) et la règle « une BU = un étage ».
- La coupe tirée de Locaux (CoupeSvg, GeoCoupe), la lecture HEL-ISE délégable de l'étage et l'annonce des fiches « Existe = Non » écartées (à recompter, pas à retirer).
- Les jointures par ID de l'écran Circuits, et l'état Melina tenu à part des constats de MIHA.
- Aucun nom de personne, aucune colonne Actor ni JSON lus dans Melina-History, et le lien « Ouvrir l'étage dans Locaux ».
