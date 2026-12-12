# Synthèse des tests de toute l'application MIHA — 12/12/2026

Sources : parcours réel de Claude en aperçu (`PARCOURS_CLAUDE.md`, P01 à P32) et huit testeurs (`agents/01` à `08` : LOC, PRJ, DIR, ENV, TEC, NOV, CAS, ACC). 139 constats bruts, ramenés à 100 constats distincts ci-dessous (les doublons sont fusionnés, la colonne « Sources » garde tous les numéros).

Gravité : B = bloquant (empêche le travail ou écrit une donnée fausse), M = majeur, m = mineur. Type : D = défaut, A = manque (fonction absente demandée par un testeur). « (à vérifier) » : lu dans le code, pas encore essayé dans Studio.
Module : Locaux, Projets, Env (Environnement), Commun (en-tête, recherche, menu, navigation, aide, accessibilité, plusieurs modules).

## Bloquants et majeurs

| N° | Gr. | Type | Module | Constat | Sources | Correction proposée |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | B | D | Locaux | La fiche accepte des nombres faux et les écrit dans HEL-ISE : « 1.250 » devient 1,25 m², « -3 » personnes, « 2,5 » lits, aucune borne ; « abc » n'est refusé qu'au clic sur Relire. | CAS02, LOC11, P07, ACC05 | Lecture au format belge (point des milliers, virgule décimale) et bornes (surface > 0, hauteur 2 à 6 m, entiers pour personnes, lits, fauteuils), refus avec message sur le champ. |
| R02 | B | D | Locaux | Avant chaque écriture, le journal des locaux est relu par la colonne « Lot », non indexée. Au-delà de 5 000 lignes, SharePoint refusera cette relecture : HEL-ISE sera modifié sans ligne de journal, et « Réécrire le journal » échouera aussi. Bloquant à terme (à vérifier). | CAS01 ; `docs/T12_journal_sharepoint.md:6` (Lot non indexé) | Relire par Title (indexé) ou indexer Lot (changement de liste : accord d'Anand). |
| R03 | M | D | Commun | Si l'écriture du journal échoue, ses lignes restent en mémoire seulement (aucun SaveData dans l'appli) : fermer l'appli efface la trace. HEL-ISE et la Liste des projets sont écrits avant le journal. | LOC04, PRJ01, CAS06 | Écrire d'abord la ligne de journal « en cours » puis la confirmer, ou SaveData des lignes en attente et rappel au démarrage. |
| R04 | M | D | Locaux | « Existe » passe de Oui à Non (ou à vide) sans précision obligatoire, alors que ce changement retire le local des totaux ; le motif de Relire est pré-choisi (« Correction d'une erreur »). | LOC02, CAS08, NOV07, P11 | Ajouter « existe » aux champs sensibles (précision obligatoire), Oui ou Non seulement, motif vide par défaut. |
| R05 | M | D | Commun | Une saisie part sans prévenir dès qu'on sort autrement que par le bouton prévu (fil d'Ariane, menu, recherche, marque). En mode Modifier, la recherche reste active et charge un autre local en effaçant la saisie (à vérifier). | CAS05, TEC06, PRJ11 | Griser recherche, fil d'Ariane et menu en mode Modifier, ou demander confirmation. |
| R06 | M | D | Locaux | Changer l'utilisation : la demande Heloise est créée avant de savoir si un local sera écrit (demande vide possible) ; un double-clic sur « Relire et écrire » saute la confirmation (à vérifier) ; le dossier choisi ne va pas au journal ; le bouton a l'air actif quand il ne fait rien. | CAS03, CAS04, LOC09, LOC12, CAS11 | Créer la demande après l'écriture (ou la supprimer si rien n'est écrit), séparer les deux boutons, griser le bouton tant que la raison manque. |
| R07 | M | D | Locaux | Un conflit d'écriture tourne en boucle : la fiche n'est relue que si l'étage a été lu il y a plus de 10 min ; chaque nouvel essai retombe sur le même conflit (à vérifier). | LOC01 | En cas de conflit, remplacer la ligne du cache par la version relue. |
| R08 | M | D | Locaux | Le journal rattache d'office chaque changement au projet du local, même clôturé et sans rapport. | LOC03 | Écrire le dossier choisi (vide par défaut), ou libeller « projet du local ». |
| R09 | M | D | Projets | Tout éditeur du site masterplan peut changer les seuils A et B et modifier ou supprimer des lignes du journal ; l'écran annonce quatre administrateurs. | PRJ04 ; décision J.1 | Décision d'Anand (groupes SharePoint, journal en ajout seul). En attendant : motif et trace pour un changement de seuil. |
| R10 | M | D | Projets | « A · Engagé supérieur au budget : 0 » alors qu'aucun projet n'a d'engagé (0/18) ; « D : 0 » quand le filtre n'est pas Exécution. Un directeur lit « aucun dépassement ». | DIR01 | « non calculable · 0/N engagés » quand aucun engagé n'est comparable ; D « sans objet » hors Exécution. |
| R11 | M | D | Locaux | Trois règles pour compter les locaux : l'étage compte toutes les fiches, le tableau de bord seulement « Existe = Oui », l'Environnement tout sauf « Non ». Pour A/N04 : 200 locaux dans Locaux, 33 existants dans l'Environnement. | LOC06, ENV03, CAS07, NOV02 | Une seule règle écrite dans la Méthode ; à l'étage « 200 fiches, dont n locaux existants ». |
| R12 | M | D | Locaux | La tuile du pôle dit « calcul de la nuit manquant » (totaux du 11/12) alors que le tableau de bord affiche les totaux du 12/12 : elle accuse le flux au lieu de proposer de relire. | P01, NOV11 | Dans LocTuile, tenir compte de l'âge de la lecture comme le tableau de bord. |
| R13 | M | D | Env | Qualité affiche pendant quelques secondes les compteurs d'une visite précédente (0, « 3 sur 8 ») et un volet vide (« : », « À vérifier dans . »). | P25, ENV01 | Variable de calcul et Visible conditionnés (détail dans ENV01). |
| R14 | M | D | Commun | Le nombre de sites par pôle diffère entre Locaux et Environnement (Seniors 7 contre 6, Enfance 5 contre 6) : code CHA en double dans la Liste des sites, MAU absent. | DIR02, ENV06 | Compter les noms distincts dans Scr_Pole ; corriger la Liste des sites par son propriétaire. |
| R15 | M | D | Projets | « Toutes 119 » ne compte que 4 phases sur 267 projets : Suspendus et projets sans statut échappent aux points A à D et à toute vue. | PRJ03 | « En cours » au lieu de « Toutes », ligne « Hors cycle : n », file « Statut à renseigner ». |
| R16 | M | D | Projets | Le réglage « Suivi ancien : signaler après » se modifie mais aucune formule ne le lit ; « Justificatif » affiche une note technique. | PRJ02 | Brancher les réglages ou les afficher « pas encore utilisé ». |
| R17 | M | D | Projets | « Suivi budgétaire au » n'est jamais mis à jour par MIHA (08/12 partout) ; l'alerte « fichier plus ancien » compare à cette date figée. | PRJ05, P19 | Comparer aussi à la dernière date de fichier du journal ; vérifier la tâche de minuit. |
| R18 | M | D | Projets | Les Projets ne se relisent pas seuls : « Liste lue le 11/12 à 18:38 » encore affichée à 01 h 30 (les Locaux relisent après 10 min). | P18 | Même règle de relecture que les Locaux. |
| R19 | M | D | Env | « 3 BU avec un flux B2 » se lit comme un compte complet alors que 10 types actifs sur 12 n'ont pas de classe ; « (infectieux, cytotoxiques) » est écrit en dur. | ENV04 | Dire « n types sans classe : compte à compléter » ; retirer la parenthèse en dur. |
| R20 | M | D | Locaux | Le bordereau dit « tous les types ont un code OmniClass » alors que le code affiché est le bouche-trou « xx-xx xx xx ». | P16 | Traiter « xx-xx xx xx » comme absent. |
| R21 | M | D | Locaux | Sur la fiche, « Amiante : Oui » a la couleur de « Intrusion : Non » ; un vide s'affiche « à compléter » alors que plus de 99 % des locaux n'ont aucune réponse amiante, produits dangereux ou RX. L'avertissement du tableau de bord n'est pas repris. | TEC01 | « Oui » de risque en couleur d'alerte, vide écrit « inconnu », phrase d'avertissement sous le bloc Sécurité (rendu : décision d'Anand). |
| R22 | M | A | Locaux | Aucune feuille A4 ne porte amiante, produits dangereux ni RX ; la fiche du local n'a pas de bouton d'impression. | TEC02 | Case « Risques » sur la fiche A4 des influences. |
| R23 | M | D | Locaux | Lectures longues : étage 18 à 29 s, fiche 10 à 16 s, saut par la recherche 20 s, tableau de bord 10 à 20 s. Un saut par code lit tout l'étage et jusqu'à six listes ; Changer l'utilisation relit l'étage deux fois. | P02, TEC03, LOC10 | Saut par code : LookUp du seul local par Title, puis le reste en fond ; ne relire que les locaux choisis. |
| R24 | M | D | Commun | Après un saut, la case de recherche réaffiche l'ancien terme et sa liste reste ouverte ; elle recouvre le lien « Annuler » de la fiche en modification. Cause : 28 cases séparées et une liste commune. | P10, TEC05 | Vider la case et la liste à l'entrée de chaque écran. |
| R25 | M | D | Locaux | Le filtre de l'étage ignore la casse mais pas les accents : « chirurgie orthopedique » donne 0 local. | P03, NOV15 | Comparer sans accents, comme la recherche. |
| R26 | M | D | Commun | La recherche par nom passe par un index tenu par MIHA seul (un renommage hors MIHA n'y est pas), ne cherche que dans le site courant et ouvre l'étage au lieu de la fiche. | LOC07, TEC04, TEC08, NOV12 | Index recalculé par le flux de nuit, date de l'index affichée, résultat unique ouvert sur la fiche, « chercher dans tous les sites ». |
| R27 | M | A | Locaux | Pas de filtre « sans surface » ni de tri par m² : « 197 locaux sans surface » ouvre l'étage complet. | LOC05 | Filtre « sans surface » posé d'office en venant de « À corriger ». |
| R28 | M | D | Env | « Ouvrir l'étage dans Locaux » ne fixe pas le site : l'étage et la coupe peuvent afficher un autre site ou un nom vide (à vérifier). | ENV02 | Ajouter SiteId au Patch de gNav (`Scr_EnvEtage.yaml:815`). |
| R29 | M | A | Locaux | Rien n'est organisé par service : le chemin visible exige de connaître bloc et étage ; la recherche donne des m² par étage sans total. | NOV01 | Ligne de total par service en tête des résultats de recherche. |
| R30 | M | A | Commun | Rien n'est prêt pour un comité : export Projets « bientôt », aucune impression Projets ni Environnement, l'impression des Locaux prend l'écran tel quel (thème sombre, listes coupées). | DIR03, PRJ12 | Page A4 claire du tableau de bord des locaux ; impression de la file des projets. |
| R31 | M | A | Commun | Aucune comparaison dans le temps : aucun tableau ne montre la valeur de la semaine précédente. | DIR04 | Photo hebdomadaire par site gardée par le flux de nuit (nouvelle liste : accord d'Anand). |
| R32 | M | D | Commun | Aucune aide ni lexique : RGIE, TVAC, AGW, N° FM, HAP, OmniClass, PMC jamais expliqués ; « BU » veut dire « étage » ; textes d'informaticien (« lecture en 18506 ms », « BU · Item_ID », noms de listes sur les A4). | NOV05, NOV06, NOV10 | Info-bulle sur chaque sigle, « étage » à l'écran, détails techniques regroupés à part. |
| R33 | M | D | Locaux | Onglet Changements : « Aucun changement depuis le calcul » puis 8 lignes ; aucun filtre par champ ou date ; l'auteur est coupé quand le motif est long ; les changements Heloise n'y figurent pas. | NOV03, NOV04 | Titre exact, filtres champ et période, colonne « Par » à part. |
| R34 | M | D | Locaux | Pendant la lecture, la fiche affiche « Fiche · 0 sur 0 renseignés » sans voile ; ailleurs le voile ne dit pas la durée et disparaît après 60 s, lecture finie ou non. | NOV08 ; capture 21 | « Lecture de la fiche… » tant que rien n'est lu ; durée indicative ; « Réessayer » après 60 s. |
| R35 | M | D | Env | Propositions : la date de décision (DecidedOn) n'est lue nulle part ; le local proposé n'est ni cliquable ni contrôlé. | ENV05 | « Décidée le … » dans la ligne. |
| R36 | M | D | Commun | La case « Aller à » n'a aucun anneau de focus au clavier (blanc sur blanc en clair, 1,27:1 en sombre), sur 28 écrans. | ACC01 | FocusedBorderColor = gPal.Marque (invisible à la souris). |
| R37 | M | D | Env | L'Environnement ne se lit pas au Narrateur : 24 tuiles de site au texte vide, cases de la coupe lues « N04 » sans B2 ni affectations. | ACC02 | AccessibleLabel avec site, BU, B2 et état. |
| R38 | M | D | Commun | Menu déplié et voiles : le focus reste sous le panneau, Tab passe sous le voile de chargement ; aucun SetFocus ; le chargement n'est annoncé que dans une image. | ACC03, ACC04, ACC10 | SetFocus à l'ouverture, cibles cachées hors tabulation, message de chargement dans un Label Live. |
| R39 | M | D | Commun | Contrastes faibles (cases « sans flux » 2,45:1) et 942 textes à 10 points ou moins. Touche au rendu : décision d'Anand. | ACC06, ACC07 | À décider (rendu). |
| R40 | M | D | Commun | Quitter la case « Aller à » par Tab lancerait le saut, sans Entrée (à vérifier). | ACC08 | Déclencher seulement sur Entrée. |
| R41 | M | D | Commun | Des actions passent par des Labels cliquables (« Annuler » de la fiche, « Actualiser », « Fermer ») : activation au clavier et annonce au Narrateur à vérifier. | ACC13 | Vérifier Entrée et Espace ; sinon bouton transparent. |

## Mineurs

| N° | Module | Constat | Sources |
| --- | --- | --- | --- |
| R42 | Locaux | Filtre sans résultat : liste vide, seul le sous-titre dit « 0 correspondent ». | P04 |
| R43 | Locaux | Cadre « Plan d'architecture » vide pour A/N04 alors que A/N00 montre l'aperçu. | P05 |
| R44 | Locaux | Volet de la coupe : nombre de locaux seulement pour les étages déjà ouverts. | P06 |
| R45 | Locaux | Titre « Changer l'utilisation · 2 localaux ». | P08 |
| R46 | Locaux | « Même service pour tous » pré-affiche un service jamais choisi ; « Appliquer à tous » écrase les saisies ligne par ligne. | P09, CAS12 |
| R47 | Locaux | Au retour de Relire, la tuile Influences dit « non lues : rouvrez le local ». | P12 |
| R48 | Locaux | A4 : nom du site et familles tronqués ; historique A4 à 9 lignes par page ; hauteur vide non écrite. | P13, LOC15 |
| R49 | Locaux | Carte d'identité : « Site parent : NA » brut. | P14 |
| R50 | Locaux | Services : « NA » listé comme service, doublons de casse. | P15 |
| R51 | Locaux | Constats « du 10/12/2026, non recalculé » écrits en dur, toujours affichés. | P17 |
| R52 | Locaux | « 10 locaux ont des éléments » sans moyen de les trouver hors de l'étage ; entrée Éléments « en préparation ». | P26 |
| R53 | Locaux | Historique : valeurs Avant → Après tronquées. | P27 |
| R54 | Locaux | « Etat du corps humain » sans accent (référentiel). | P28 |
| R55 | Locaux | Nouveau service en texte libre, sans l'avertissement de la fiche. | LOC08 |
| R56 | Locaux | Fiches test comptées comme vrais risques (1 Oui RX, 1 Oui produits dangereux) ; lignes d'essai du journal comptées comme changements. | LOC13, DIR08 |
| R57 | Locaux | Le champ « Code » de la fiche n'a pas le format de la clé et n'est pas accepté par la recherche. | LOC14 |
| R58 | Locaux | Bordereau : codes, marque et référence calculés mais non affichés. | TEC09 |
| R59 | Locaux | Photo d'un élément petite et non agrandissable. | TEC10 |
| R60 | Locaux | Liste de l'étage sans signe de risque (amiante, RX). | TEC11 |
| R61 | Locaux | Influences données en codes RGIE sans IP ni IK. | TEC12 |
| R62 | Locaux | Le plan PDF ne repère pas le local. | TEC13 |
| R63 | Locaux | « 9 sur 30 renseignés » ne suit pas la règle du tableau de bord (« - », « 0 » comptés). | CAS09 |
| R64 | Locaux | Relire : relecture de HEL-ISE hors IfError ; local disparu annoncé « modifié ». | CAS10 |
| R65 | Locaux | Aucune longueur maximale sur les textes écrits dans HEL-ISE. | CAS13 |
| R66 | Locaux | « N changements écrits » annoncé sans relire ce que SharePoint a gardé. | CAS14 |
| R67 | Locaux | Risques : « 1 site sur 24 » alors que 7 sites ont des locaux. | DIR09 |
| R68 | Locaux | Remplissage plafonné sous 100 % (0 lit non compté) sans le dire sur la carte. | DIR10 |
| R69 | Locaux | « Auteur 0 » ; tuile « Aucun changement enregistré journal MIHA et Heloise V2 sans projet ». | NOV14 |
| R70 | Locaux | « 16 m² pour la sélection » alors que rien n'est coché (filtre). | NOV15 |
| R71 | Locaux | Coupe : deux arrêts de tabulation par case. | ACC09 |
| R72 | Locaux | Liste de 200 locaux sans moyen de la sauter au clavier. | ACC12 |
| R73 | Projets | « N° FM XX/XXXXXXX » affiché comme une valeur. | P20 |
| R74 | Projets | Mise à jour : bloc Fraîcheur, une ligne recouverte. | P21 |
| R75 | Projets | Paramètres : exemple de recherche des Locaux. | P22 |
| R76 | Projets | Aucune alerte d'ordre de grandeur (un zéro de trop passe). | PRJ06 |
| R77 | Projets | Trois cas de dérive sans point (facturé > budget sans engagé…). | PRJ07 |
| R78 | Projets | Une Fin sans Début n'est ni dessinée ni comptée « dépassée ». | PRJ08 |
| R79 | Projets | Dates sans borne d'année (« 12/12/0026 » devient 1926). | PRJ09, CAS15 |
| R80 | Projets | Seuil remis à 0 % écrit « 0.00 » : le pilotage le dit « modifié ». | PRJ10 |
| R81 | Projets | Pas de vue « mes projets » (colonne gestionnaire non lue). | PRJ13 |
| R82 | Projets | « 1 000 k€ » au lieu de « 1,00 M€ » ; « 1 projets ». | PRJ14 |
| R83 | Projets | Compteurs de phase : groupe ou site selon la vue. | DIR07 |
| R84 | Env | Menu : point « en préparation » sur Environnement ; volet « Compteurs : en préparation ». | P24 |
| R85 | Env | HEL-ISE non lu : le contrôle « Existe = Non » affiche 0 sans avertissement. | ENV07 |
| R86 | Env | Lieu d'enlèvement sans étage dans les Business Units non signalé. | ENV08 |
| R87 | Env | En-tête de colonne coupé dans Qualité (« Existe = Non »). | ENV09 |
| R88 | Env | « 8 BU sur 119 » : les 119 sont ceux de CHJ et comptent « NA » et « TOUS ». | ENV10, DIR06 |
| R89 | Env | Sites nommés par leur code, alors que Locaux les nomme par leur nom. | ENV11 |
| R90 | Env | Accords : « 1 affectations », « il y a 1 jours ». | ENV12 |
| R91 | Env | « Données Melina de test (fictives) » écrit en dur dans 11 bandeaux. | DIR11 |
| R92 | Commun | Formats de recherche mal lus (« rdc », « N01 » seul, « A 13 »). | TEC07 |
| R93 | Commun | Pas de vue de direction : trois chemins et trois attentes. | DIR05 |
| R94 | Commun | Trois formats de date de lecture. | DIR12 |
| R95 | Commun | « Relire » veut dire recharger et vérifier ; « Écrire », « Enregistrer », « Relire et écrire » pour le même geste. | NOV09 |
| R96 | Commun | Messages de droits et d'alerte écrits pour l'administrateur, vus par tous. | NOV11 |
| R97 | Commun | « n.c. » a deux sens ; le vide se dit de huit façons. | NOV13 |
| R98 | Commun | Garde : métiers en préparation annoncés « ouvrir MIHA sur ce métier » ; Sécurité incendie mène à des coupes vides. | ACC11, P23 |
| R99 | Commun | La garde passe seule au choix du pôle après 2,6 s au premier lancement. | ACC14 |
| R100 | Commun | Anneau de focus de 2 px (C.2 fixe 3 px). | ACC15 |

## Vérifié sans défaut

Thème clair (P29) ; clavier sur la garde et le pilotage (P30) ; saisies spéciales dans le filtre et la recherche (P31) ; garde-fous d'écriture : Annuler, Relire Avant → Après, Enregistrer grisé (P32) ; contrôle de conflit avant écriture (LOC, CAS) ; saisie des montants des projets (PRJ, CAS) ; chiffres des Projets recalculés justes (PRJ, DIR) ; sommes du tableau de bord des locaux (DIR) ; corrections N6 toutes présentes (ENV) ; lecture seule de l'Environnement tenue, aucun nom de personne (ENV) ; étiquettes, titres et annonces pour le Narrateur sur Locaux et Projets (ACC).
