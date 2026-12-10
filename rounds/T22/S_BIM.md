# T22 · Scénarios du BIM manager (code BIM)

Je suis le BIM manager d'Helora. Je tiens le patrimoine (sites, blocs, étages, locaux de HEL-ISE, Business Units, Liste des
sites) et la cohérence des référentiels dans MIHA. Je n'encode pas de montants. Dans le module Projets, je cherche **où** se
passe un projet. Je vérifie aussi que les sites et les comptes sont les mêmes que dans Locaux, et que les règles (Paramètres)
sont lisibles et n'ont pas d'effet caché. Ma question est celle d'Anand : « Quoi ? Où ? Combien ? ». Le « Où », c'est moi.

Lu avant d'écrire, comme un utilisateur :
- les propositions `rounds/T21/A/PROPOSITION.md` et `rounds/T21/B/PROPOSITION.md` ;
- les maquettes `v2_*` des deux tables et celles de Paramètres (`rounds/T20/A/m4`, `m6`, `m12`) ;
- les données `rounds/T17/data/` (119 projets en cours) ;
- ce qu'Anand attend d'un projet (`rounds/T13/PROJETS_REPONSES.md`) :
  - les locaux concernés (`Project_Info` de HEL-ISE), avec leur nombre et leurs m² ;
  - depuis un projet, la coupe du site avec les étages touchés ;
  - depuis la fiche d'un local, ses projets ;
  - depuis un site ou un étage, les projets en cours ;
  - « Aller à » qui trouve un projet ;
  - un classement par pôle puis par site, projets terminés compris ;
  - le droit de rattacher des locaux à un projet ou de les en détacher.

## Conditions
- Aperçu (lecture) de l'appli enregistrée, 1366 × 768, thème sombre sauf mention contraire.
- **Je n'enregistre rien.** Dans « Mettre à jour » et dans Paramètres, je saisis, puis je fais « Annuler » ou je quitte. Je
  n'écris ni dans HEL-ISE, ni dans les Business Units, ni dans le Journal des locaux, ni dans « MIHA - Paramètres ». Le projet
  TEST créé par l'arbitre ne sert qu'au scénario 11, et je n'y enregistre rien.
- Captures : `BIM_<n>_<étape>.png`, avec le nom d'étape indiqué entre crochets.
- Chiffres de contrôle (données T17) :
  - 119 projets en cours ;
  - Jolimont 25, Lobbes 13, Nivelles 13, Tubize 7, Kennedy 25, Constantinople 14, Warquignies 20, Labo de Nimy 1, HEL 1 ;
  - Est 58, Ouest 60 ;
  - Faisabilité 26, Programmation 18, Projet 26, Exécution 49 ;
  - en Exécution : Kennedy 13, Jolimont 11, Warquignies 7.

---

## Scénario 1 : « Jolimont B2 », de l'étage au projet
**But** : c'est l'exemple d'Anand. Je suis au 2e étage du bloc B de Jolimont. Je veux savoir quel projet y tourne, puis
retrouver ce projet dans Projets.

**Étapes**
1. Je vais de la garde à Locaux, puis Pôle hospitalier, puis Jolimont. Sur la coupe, je clique sur le bloc B, étage N02
   (écran Étage, CHJ/B/N02). [`etage_B_N02`]
2. Sur l'écran Étage, je cherche « Projets de l'étage » ou « 1 projet en cours ». Je trouve seulement Services, Historique et
   Plan.
3. J'ouvre un local de l'étage : un local dont la rubrique Projet est renseignée si l'arbitre en trouve un, sinon le premier
   local qui a un nom. Je lis la rubrique « Projet · N° FM », je note le numéro et je clique dessus. [`fiche_rubrique_projet`]
4. Je passe par le rail à Projets. Dans le Pilotage, je clique sur la ligne Jolimont et je cherche 000140 dans le groupe
   Exécution. Le tri se fait par budget décroissant : il doit être 3e, après 000144 et 000021. Je l'ouvre. [`vue_000140`]
5. Dans la vue du projet, je cherche « où » : bloc, étage, locaux, m².

**Attendu**
- 000140 « B+2 : chambres/palier et ACU/Poubelles », Exécution, N° FM 25/27001023.
- Budget 855 000 €, engagé 39 722 €, début 15/09/2026, fin 01/05/2027.
- Identité « Jolimont · La Louvière · Bassin Est ». D'après les maquettes, je ne verrai que le site : ni bloc, ni étage, ni local.

**Ça me dérange si**
- l'écran Étage ne dit rien des projets en cours ;
- le numéro de projet de la fiche n'est pas cliquable ;
- la fiche du local montre un autre projet que 000140 (un projet clôturé, par exemple) sans rien signaler ;
- la vue projet ne dit pas « bloc B, N02 », alors que l'intitulé le dit ;
- il me faut une dizaine de clics et un défilement pour relier un étage à son projet.

## Scénario 2 : du projet à la coupe, puis retour arrière
**But** : depuis un projet, voir les étages touchés sur la coupe du site, puis revenir sans perdre mon projet.

**Étapes**
1. Pilotage, Jolimont, 000021 « URGENCES Rénovation » (Exécution). Les onglets sont Journal, Justificatifs, Dates et suivi : je
   cherche un onglet ou un lien « Locaux » ou « Voir sur la coupe ». [`vue_000021_onglets`]
2. Faute de lien, je clique sur Locaux dans le rail. Je compte les clics jusqu'à la coupe de Jolimont. [`rail_locaux_arrivee`]
3. Je reviens par le rail à Projets. Je regarde si Jolimont est toujours sélectionné et si 000021 est encore ouvert.
   [`retour_projets`]
4. Je refais le chemin avec Warquignies : j'ouvre 000121 « B -1 URGENCES » depuis l'Atlas (bulle CHW), puis je clique sur
   « ‹ Atlas ». [`retour_atlas_chw`]

**Attendu**
- Le rail Locaux mène à « Choisissez un pôle » : c'est la décision d'Anand, on repart du pôle. Il faut ensuite trois clics de
  plus (Pôle hospitalier, Jolimont, coupe).
- Au retour par le rail : le Pilotage, avec Jolimont gardé dans le filtre et le projet refermé.
- Depuis l'Atlas : titre « Atlas · projet 000121 », « Atlas » actif dans la barre. « ‹ Atlas » ramène à l'Atlas, toujours
  filtré sur Warquignies.

**Ça me dérange si**
- il n'y a aucun chemin direct du projet à la coupe de son site, alors qu'Anand demandait les étages touchés en couleur ;
- le site du projet n'est pas repris quand je passe à Locaux ;
- au retour, je perds le projet ouvert ou le filtre Warquignies ;
- « ‹ Atlas » m'emmène au Pilotage.

## Scénario 3 : le bloc et l'étage cachés dans l'intitulé (Warquignies)
**But** : savoir si le module sait « où » à l'intérieur d'un site. À Warquignies, 14 intitulés sur 20 portent un bloc et un
niveau.

**Étapes**
1. Atlas, bulle CHW (20). Je lis toute la liste en la faisant défiler. [`atlas_chw_liste`]
2. Je cherche un filtre ou un regroupement par bloc. CHW a 4 blocs dans les Business Units : A, B, C, D.
3. Je choisis la phase « Faisabilité » (10 attendus). Je cherche 000116 « C -1 Radiologie Phase 2 ». Je retire le filtre de
   phase pour voir aussi 000115 « C -1 Scanner Phase. 1 » (Exécution) : ces deux projets sont sur le même étage, CHW/C/S-1.
4. Dans le Planning, je choisis Hôpital = Warquignies et « Regrouper par Hôpital ». J'attends 6 projets datés. [`planning_chw`]
5. Je relève comment les niveaux sont écrits :
   - dans les intitulés : « A 2 », « A0 », « A 0 », « A -1 », « C -1 », « B -1 », « D 0 », « B4 pour T5 », « Toiture A2 » ;
   - dans Locaux, les mêmes étages s'écrivent N02, N00, S-1.

**Attendu**
- Des intitulés entiers, sur deux lignes plutôt que coupés si le tour 3 l'a fait.
- Aucun filtre par bloc : ce n'est pas prévu.

**Ça me dérange si**
- le bloc n'existe que dans un texte libre, écrit de quatre façons ;
- je ne peux pas voir « 2 projets sur CHW/C/S-1 » ;
- un intitulé coupé cache justement le bloc (« Toiture A2 - Extension marché… ») ;
- rien ne dit que le « C -1 » de Projets est le « S-1 » de Locaux.

## Scénario 4 : un seul référentiel des sites
**But** : vérifier que Projets emploie les mêmes codes, noms, villes et la même hiérarchie que Locaux.

**Étapes**
1. Planning, liste « Hôpital » : je lis les 9 entrées et leurs comptes. [`liste_hopitaux`]
2. Pilotage, tableau : je lis les noms et les sous-titres (« CHJ · La Louvière », « CON · Mons », « LNI · Nimy »,
   « HEL · hors bassin » avec « entité du groupe »).
3. Dans Locaux, je vais à « Choisissez un pôle », puis Pôle hospitalier. J'attends 8 sites, dont HDN Hôtel du Nord (Lobbes).
   [`locaux_sites_po1`] Sur la coupe de Constantinople, j'ouvre la « Carte d'identité » : le code doit être CON.
   [`carte_identite_con`]
4. Atlas, bulle CON : le sous-titre doit être « CON · Mons · bassin Ouest ». Je lis les intitulés « CHM - Parking » et
   « CHM - USI (ARA1) ».
5. Je cherche où le module montre le pôle. LNI est au pôle 7 (Prélèvements - Laboratoire), HEL au pôle HEL, les autres sites
   au pôle 1.

**Attendu**
- Codes CHJ, CHL, CHN, CHT, KEN, CON, CHW, LNI, HEL. CON partout dans les colonnes, jamais CHM.
- Est 58, Ouest 60, HEL 1.
- D'après la proposition A, ces noms viennent d'une table fixe du module (`ProjSites`), pas de la « Liste des sites ».

**Ça me dérange si**
- un nom ou une ville diffère entre Projets et la Carte d'identité du site ;
- HDN n'existe pas dans Projets : où ira son premier projet ?
- Projets classe par bassin, alors qu'Anand voulait « par pôle puis par site » et que Locaux passe par le pôle ;
- le mot « hôpital » couvre aussi un labo et une entité du groupe ;
- « CHM » dans les intitulés n'est relié à rien.

## Scénario 5 : des comptes qui se tiennent d'une vue à l'autre, et le filtre oublié
**But** : le même périmètre doit donner le même nombre partout, et un filtre actif doit se voir.

**Étapes**
1. Pilotage, Total : la somme des lignes d'hôpital doit faire 119, soit Est 58 + Ouest 60 + HEL 1. [`pilotage_total`]
2. Atlas : bulles CHJ 25, CHL 13, CHN 13, CHT 7, KEN 25, CON 14, CHW 20, LNI 1, plus « hors carte : 1 » (total 119).
3. File de travail, Hôpital = Kennedy, onglet « Tous » : 25.
4. Filtre oublié : dans le Pilotage, je clique sur l'onglet de phase « Exécution » (49). Sans le retirer, je passe à l'Atlas
   par la barre et je lis la bulle KEN [`atlas_filtre_execution`]. Je passe ensuite au Planning, puis à la File.
5. Dans le Planning, je choisis Hôpital = Kennedy, puis je reviens au Pilotage par la barre : Kennedy est-il sélectionné ?

**Attendu**
- La phase est partagée par les quatre vues : bulle KEN à 13 dans l'Atlas.
- L'onglet « Exécution » est souligné, et le sous-titre le dit sur les quatre vues.
- Kennedy est suivi d'une vue à l'autre.

**Ça me dérange si**
- une vue montre 13 pour Kennedy sans que je voie pourquoi ;
- la somme des lignes ne fait pas le total ;
- le nom de la portée change d'une vue à l'autre (« Tous les hôpitaux » ici, « Total HELORA » là) ;
- la File compte autrement que l'Atlas pour le même filtre.

## Scénario 6 : projets multisites et projets « ailleurs » (avec un mauvais clic)
**But** : voir où l'Atlas range un projet qui touche un autre site que le sien. Anand l'a dit : « un projet peut toucher
plusieurs sites ».

**Étapes**
1. Atlas, bulle LNI : 1 projet, 000264 « Démolition bâtiment à rue (pr dito) ». [`atlas_lni`]
2. Bulle KEN : je cherche 000077 « Parking LABO NIMY », 000207 « Remplacement ascenseurs - multisites » et 000078 « SITE DE
   PRELEVEMENT GARE MONS ». J'ouvre 000207 et j'y cherche les autres sites concernés. [`vue_000207`]
3. Bulle CHN : 000174 « Installation Gamma Caméra (vient de LOB) ».
4. Je clique sur le lien « HEL · hors bassin, hors carte : 1 ». J'attends 000000 « NoraH - Mise à jour ».
5. Mauvais clics volontaires, avec la bulle KEN choisie : je clique dans une commune vide de la carte, puis sur le mot « BASSIN
   OUEST ». [`atlas_mauvais_clic`]

**Attendu**
- Chaque projet est compté une seule fois, sur le site que donne la liste.
- Un clic sur une commune ne fait rien (décision de la table B).

**Ça me dérange si**
- rien ne signale qu'un projet concerne un autre site (le parking du labo de Nimy compte pour Kennedy) ;
- « multisites » n'est qu'un mot dans l'intitulé ;
- le lien « hors carte » ne fait rien, ou ne dit pas ce qu'il fait ;
- un clic dans le vide retire mon filtre sans me le dire.

## Scénario 7 : doublons et N° FM, ou à quel projet rattacher mes locaux
**But** : avant de rattacher des locaux à un projet, je dois savoir s'il est unique.

**Étapes**
1. File de travail, onglet « FM provisoire ». J'attends 46 projets : 45 avec « XX/XXXXXXX », plus un cas limite, 000000
   (« 00-0000000 ») ou 000136 « Tetris » (Kennedy, N° FM vide). Lequel des deux est compté, et comment l'autre est-il écrit ?
   [`file_fm_provisoire`]
2. Onglet « Tous » : je cherche un moyen de voir les N° FM partagés ou les intitulés en double. Cas connus :
   - 000021 « URGENCES Rénovation » et 000139 « URGENCES ABORDS/PARKINGS », même FM 24/3001202 ;
   - 000095 (Projet, FM 23/3005913) et 000231 (Exécution, FM 23/3005913-3), même intitulé « Phase 2 : Démolition
     maison/escalier secours », tous deux à Constantinople ;
   - 000057 (Nivelles) et 000070 (Tubize), « Installation de bornes électriques » ;
   - la maternité de Kennedy, en trois projets : 000074, 000195, 000196.
3. Planning : 000231 est en « Fin dépassée » (01/11/2026), 000095 est « sans dates ». J'ouvre les deux. [`vue_000095_000231`]
4. Je relève les formats de N° FM vus : « 23/3001715 », « 2022-225-132 et 133 », « 202522407003 », « 25_613509 ».

**Attendu**
- « FM provisoire » marqué comme tel.
- Pas d'onglet « N° FM partagé » : la table B l'a écarté faute de place (§2, F12).

**Ça me dérange si**
- rien ne signale un doublon possible ;
- un FM vide (000136) n'est ni « provisoire » ni « non renseigné » ;
- les deux « Phase 2 » ne renvoient pas l'une à l'autre ;
- je ne peux pas savoir lequel des deux porte les locaux.

## Scénario 8 : clôturés et archive, ou le projet d'un local qui n'est plus en cours
**But** : la fiche d'un local peut pointer vers un projet clôturé. Je veux pouvoir le retrouver.

**Étapes**
1. Planning, case « Clôturés depuis peu » (« 0 · 53 clôturés, 1 daté ») : je clique dessus. [`planning_clotures`]
2. Je choisis Hôpital = Jolimont et je relis la case. [`planning_clotures_chj`]
3. Je reprends le numéro lu sur la fiche du local au scénario 1, s'il n'est pas parmi les 119 projets en cours. Je cherche à
   l'ouvrir de trois façons : dans le Pilotage (onglets de phase), dans la File (« Tous »), puis par « Aller à ».

**Attendu**
- Une explication de « 53 clôturés, 1 daté ».
- Avec Jolimont : « aucun clôturé », car les clôturés d'essai n'ont pas de site.

**Ça me dérange si**
- un projet clôturé lié à des locaux est introuvable, alors qu'Anand veut « tous, terminés compris (archive) » ;
- l'écran affiche « aucun clôturé » à Jolimont alors que 52 clôturés n'ont pas de site : c'est « site non renseigné », pas
  « aucun » ;
- il n'y a pas d'onglet « Clôturé » à côté des quatre phases.

## Scénario 9 : « Aller à » depuis Projets, avec des saisies justes et fausses
**But** : Anand veut que la recherche de l'en-tête trouve un projet.

**Étapes** : depuis le Pilotage, je fais une saisie à la fois dans « Aller à », suivie d'Entrée.
1. `000140`
2. `140`
3. `B+2`
4. `CHJ/B/N02`
5. `CHJ/B/N2` (faute de frappe)
6. `chj b2` (en minuscules)
7. `TEST` (le projet d'essai)

[une capture par saisie : `aller_1` à `aller_7`]

8. Si la saisie 4 m'emmène dans Locaux, je reviens par le rail à Projets et je regarde si le Pilotage a gardé son état.
   [`aller_retour_projets`]

**Attendu** : d'après le code actuel, la recherche ne connaît que les locaux et les services (index de recherche).
`CHJ/B/N02` ouvre l'étage.

**Ça me dérange si**
- `000140` répond « Rien trouvé … dans les services » ;
- le message ne dit pas que les projets ne se cherchent pas ici ;
- la faute `N2` n'est pas comprise comme `N02` ;
- je quitte Projets sans l'avoir voulu et je perds ma portée.

## Scénario 10 : Paramètres, des règles lisibles, des effets dits, rien d'enregistré
**But** : savoir quelles règles s'appliquent et où, sans rien modifier.

**Étapes**
1. Dans le Pilotage, je clique sur le bouton des réglages (en haut à droite). Je vois les groupes Points d'attention (4),
   Suivi et planning (3), Journal (2) et Export (1). [`parametres_points`]
2. Je compare les seuils : seuil B 10 % et seuil A 0 % dans Paramètres ; au Pilotage, « estimation revue > budget + 10 % » et
   « engagé > budget + 0 % ».
3. Encadré de droite : la phrase sur l'effet des réglages ne doit plus parler du « lot 2 ». Je cherche aussi où agit
   « Suivi ancien : signaler après » (désactivé).
4. Saisies fausses dans le seuil B, une à la fois, sans enregistrer [`parametres_saisie_1` à `_6`] :
   1. `10%`
   2. `0,15`
   3. `-5`
   4. `150`
   5. `dix`
   6. champ vidé
5. Avec une saisie en cours (`15`), je clique sur « ‹ Projets », puis je reviens. La valeur affichée doit être 10 %.
   [`parametres_sortie_saisie`]
6. Au clavier seul : Tab depuis le haut jusqu'au seuil B, puis Maj+Tab, puis Entrée sur « Annuler ». Le focus doit se voir à
   chaque pas. [`parametres_clavier`]
7. Je clique sur le lien « Historique » d'un réglage : où s'ouvre-t-il ?

**Attendu**
- « Lus par le pilotage, la vue projet, la file (points A à C) et le planning (horizon, clôturés) ; le classeur exporté les
  imprimera. »
- Des messages de saisie (« Pourcentage attendu entre 0 et 100. »).
- « n modifications non enregistrées » quand des saisies sont en cours.
- Je n'appuie jamais sur « Enregistrer ».

**Ça me dérange si**
- un réglage ne dit pas quel écran il touche, ou n'agit nulle part (Suivi ancien) ;
- le point D (« En exécution sans aucun montant ») n'a aucune ligne dans Paramètres, alors que A, B et C en ont ;
- je quitte avec une saisie en cours sans avertissement ;
- `0,15` est lu comme 0,15 % ;
- « Historique » ouvre SharePoint dans un nouvel onglet sans le dire ;
- aucune règle ne porte sur le patrimoine (projet en Exécution sans aucun local rattaché, projet sans site).

## Scénario 11 : le projet TEST, ou où tombe un nouveau projet dans le patrimoine
**But** : un projet ajouté doit apparaître à un seul endroit, et la somme des lignes doit rester égale au total.

**Étapes** : après la création par l'arbitre de « TEST MIHA – essai de nuit, à supprimer », sur le site qu'il aura choisi.
1. Je double-clique volontairement sur « Relire ». [`relire_double`]
2. Pilotage, Total : 120 si TEST est en cours. La somme des lignes fait-elle le total ? Sur quelle ligne est TEST ?
   [`pilotage_avec_test`]
3. Atlas : quelle bulle a pris un projet de plus, ou est-ce « hors carte » ? Planning : je lis le pied « Sans dates … »
   (« hôpital non renseigné ou inconnu 1 » si le site est vide). File : onglet « Tous ». [`test_quatre_vues`]
4. Vue du projet TEST : je lis la ligne d'identité (site · ville · bassin).
5. Dans « Mettre à jour » sur TEST, je cherche un champ Site, Bloc ou Locaux. Je saisis une date fausse dans Début : `31/02/2027`,
   puis `2027-02-31`. Je lis le message « À compléter », puis je clique sur « Annuler ». [`maj_test_date_fausse`]
6. Après la mise à la corbeille de TEST par l'arbitre, je clique sur « Relire » : 119 et les comptes du scénario 5 doivent
   revenir. [`apres_corbeille`]

**Attendu**
- TEST compté une seule fois.
- La date fausse refusée, sans rien écrire.
- Aucun champ de patrimoine dans le formulaire (ce n'est pas prévu).

**Ça me dérange si**
- la somme des lignes ne fait plus le total : un projet sans site compté au total, mais nulle part ailleurs ;
- rien ne permet de reconnaître TEST comme un essai ;
- le double « Relire » lance deux lectures ou fige l'écran ;
- l'heure de « Liste lue le » ne change pas après la relecture ;
- je ne peux rattacher ni bloc ni local, alors qu'Anand prévoit de « rattacher ou détacher des locaux d'un projet ».

## Scénario 12 : l'Atlas en thème clair, au clavier seul, avec un double clic et un retour
**But** : l'Atlas est ma vue « par lieu ». Je dois pouvoir m'en servir sans souris et en thème clair.

**Étapes**
1. Dans l'en-tête, je passe en « Thème clair », puis à l'Atlas par la barre. [`atlas_clair`]
2. Au clavier seul : Tab jusqu'aux bulles. Je cherche CON (Mons, collée à KEN) et j'appuie sur Entrée. Le focus doit se voir,
   et c'est CON qui doit être choisi, pas KEN. [`atlas_clavier_con`]
3. Tab jusqu'à la liste de droite, Entrée sur un projet : la vue « Atlas · projet … » s'ouvre. Je reviens par « ‹ Atlas » au
   clavier : le filtre CON doit rester et le focus revenir sur la liste. [`atlas_retour_clavier`]
4. Double clic sur la bulle KEN (choix puis retrait). Je lis l'état de la carte et le sous-titre. [`atlas_double_clic`]
5. Bassin « Est », puis un second clic sur « Est » (bascule).
6. Toujours en thème clair, je passe au Pilotage par la barre : les marqueurs des points d'attention à côté des noms
   d'hôpitaux (« A 1 », « B 5 ») doivent rester lisibles. [`pilotage_clair_marqueurs`]

**Attendu**
- Bulles et noms lisibles en thème clair, noms des bassins écrits sur la carte, bulles en pointillé (aucun montant) bien
  distinctes.
- Après le double clic : plus de filtre, et le sous-titre « 119 projets en cours sur 9 sites ».

**Ça me dérange si**
- le focus disparaît sur la carte ;
- KEN et CON se confondent ;
- le double clic laisse un état ambigu (bulle entourée, mais liste complète) ;
- au retour de la vue projet, je retombe en haut de la liste ou sans filtre ;
- en thème clair, le contour de sélection, les pointillés ou les marqueurs ne se voient pas.

---

## Résumé (5 lignes)
1. Mes 12 scénarios testent le « Où » : relier un projet à son site, son bloc, son étage et ses locaux, dans les deux sens (Locaux vers Projets, Projets vers Locaux), à partir de l'exemple d'Anand « Jolimont B2 » (000140).
2. Je vérifie que Projets et Locaux parlent du même patrimoine : mêmes codes et noms de sites (CON, jamais CHM ; HDN absent), même hiérarchie (pôle puis site), mêmes comptes dans les quatre vues, somme des lignes égale au total, filtre toujours visible.
3. Je cherche les trous de données qui empêchent de rattacher des locaux : bloc présent seulement dans l'intitulé (14 sur 20 à Warquignies), projets multisites, doublons et N° FM partagés, FM vide, clôturés introuvables.
4. Paramètres : lecture des règles, saisies fausses, sortie avec une saisie en cours, clavier seul, effet de chaque réglage ; je n'enregistre rien et je relève qu'aucune règle ne porte sur le patrimoine.
5. Je n'écris rien (seul TEST sert, et sa date fausse est annulée) ; ce qui me dérangera le plus, je le sais d'avance : aucun lien entre un projet et ses locaux, ni par `Project_Info`, ni par la coupe, ni par « Aller à », alors qu'Anand l'a demandé.
