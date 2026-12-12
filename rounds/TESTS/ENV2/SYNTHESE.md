# Synthèse des tests de l'Environnement — 12/12/2026

Sources : parcours réel de Claude en aperçu (`PARCOURS.md`, captures E01 à E41, observations O01 à O12), données relues le
matin même (`DONNEES.md`), huit testeurs métiers (`agents/EV1` à `EV8`, 124 constats bruts). Aucune écriture, aucune publication.

| Testeur | Constats | B | M | m |
|---|---|---|---|---|
| EV1 conseiller en environnement | 14 | 0 | 3 | 11 |
| EV2 conseiller en prévention, hygiéniste | 14 | 0 | 6 | 8 |
| EV3 chef d'équipe logistique | 15 | 0 | 4 | 11 |
| EV4 infirmière cheffe d'unité (CHJ A/N02) | 17 | 1 | 8 | 8 |
| EV5 gestionnaire des données | 12 | 0 | 2 | 10 |
| EV6 responsable technique de site | 17 | 0 | 5 | 12 |
| EV7 directeur des opérations | 17 | 0 | 8 | 9 |
| EV8 testeur Power Apps | 18 | 0 | 3 | 15 |

**Exactitude** : aucun chiffre faux. EV5 a vérifié 93 lignes (plus de 250 valeurs, coupes de CHJ et KEN recomptées case par
case, heures converties UTC vers Bruxelles) ; les autres testeurs ont recalculé leur périmètre : tout est juste.
**Lot de clôture** : R13, R19, R28, R35, R86, R88 confirmés corrigés ; trois restes (S28, S25, S27).
**Sécurité** : aucune écriture vers une liste, aucun champ de personne lu ni affiché, un seul lien externe (Melina).

Après dédoublonnage : **39 constats distincts** — 1 bloquant, 26 majeurs, 12 mineurs (regroupés), plus une liste pour les
propriétaires des données. Vérifiés par Claude dans le code : S01 (Scr_Site.yaml:187 et :301 vont toujours vers Scr_Coupe ;
Scr_Coupe.yaml:556 écrit « en préparation » en dur pour tout métier autre que Locaux), S02 (E33), S05 (E38), S20 (env_tdb.py, bandeau).

## A. Navigation (le bloquant est ici)
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S01 | B | En métier Environnement, le chemin prévu (pôle, puis site) ouvre la coupe des **Locaux**. La carte « Environnement » de son panneau d'étage dit « en préparation » (texte en dur), alors que l'écran Étage de l'Environnement existe ; ensuite impasse. Contraire à la décision H.2. | EV401, EV102, EV602, EV705, EV818, O01, E33, E34 | Scr_Site : en métier Environnement, ouvrir Scr_EnvCoupe du site choisi. Scr_Coupe : carte « Environnement » prête, qui ouvre Scr_EnvEtage de la BU (bloc, étage). |
| S02 | M | Recherche « Aller à » depuis les 11 écrans Env : le local tapé est perdu, on arrive sur la coupe des Locaux ; par un nom de service, on bascule en métier Locaux sans le savoir. Contraire à H.6. | EV603, EV408, O01, E32, E33 | En métier Environnement : code reconnu vers Scr_EnvEtage de la BU, local présélectionné (gEnvLocVoulu existe déjà). |
| S03 | M | Aucun retour des Locaux vers l'Environnement ; le mot « Environnement » du fil d'Ariane ouvre le choix du pôle ; seule une petite tuile ramène au tableau de bord. | EV601, EV705 | Fil « Environnement » vers Scr_EnvTdb ; carte de S01 dans le sens Locaux vers Env. |
| S04 | m | Fil d'Ariane de l'étage ouvert depuis les points : « Coupe · CHJ » ; « Locaux de l'étage » ouvre l'étage Env alors que la carte « Locaux » ouvre l'étage Locaux ; « Ouvrir l'étage dans Locaux » ne présélectionne pas le local. | O02, EV613, EV607 | Fil selon l'écran d'origine ; libellé « Étage (environnement) » ; passer le local. |

## B. Messages qui rassurent à tort
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S05 | M | L'absence de donnée s'affiche comme une absence de B2 : fiche BU « Classe B2 : non » même sans flux (B/N05, unité de chirurgie) ; filtre « Avec flux, aucun B2 » pour 5 unités de soins (dont A/N01, DASRI refusé) ; Kennedy « Avec B2 (0) » sans dire que le site n'est pas renseigné dans Melina. | EV201, EV202, EV403, EV609, EV709, E09, E38 | « aucun flux B2 saisi dans Melina » ; phrase « site pas encore renseigné dans Melina » sur la coupe et dans la liste des sites ; filtre renommé « flux saisis, aucun B2 ». |
| S06 | M | Tableau de bord : « contrôle « conforme » le 04/12/2026 » sans portée, alors que ce circuit PMC porte les 16 affectations (12 d'autres types, dont 3 B2). Seul verdict de la page. | EV702, EV113, EV210, EV315, EV413 | « conforme pour le PMC seulement ; 12 affectations d'autres types non couvertes ». |
| S07 | M | Les 3 affectations B2 sont listées sous un trajet PMC qui finit au compacteur, avec le même « à vérifier » que le papier ; rien ne dit qu'aucun circuit B2 n'existe. | EV203, EV302, EV312 | Message propre au B2 : « aucun circuit B2 dans Melina : ce trajet ne vaut pas pour ce déchet » ; indicateur « types utilisés sans circuit de leur type ». |
| S08 | M | « Déployé » désigne Jolimont, dont les données sont fictives ; les gros chiffres n'en portent aucune marque. | EV701 | Tant que EnvDonneesTest : « renseigné (données de test) » au lieu de « déployé ». |
| S09 | M | « Qui doit agir » n'est jamais dit (« son propriétaire », « qui n'indique pas qui décide ») ; « Ouvrir Melina » ouvre l'accueil. | EV708, EV409 | Question pour Anand : quelle source pour le responsable (fonction) par liste ou par site ? |
| S10 | M | L'orange a cinq sens (B2, alerte, à vérifier, en attente, lien d'écart) ; le signal le plus fort du tableau de bord (« 3 BU ») désigne un fait normal. | EV703 | Question pour Anand (graphisme) : réserver l'orange plein au B2, contour pour « à vérifier ». |

## C. Le local et les propositions, là où l'on décide
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S11 | M | Le nom HEL-ISE du local d'un point (utility sale, office, local poubelle) et son service ne s'affichent que sur l'étage ; ailleurs, des codes. La fiche BU écrit en dur « Adéquation du local au stockage : non renseignée ». | EV205, EV604, EV406, EV310, EV308 | Lire nom et service des points (déjà lus pour la Qualité) et les afficher sur Points, volet de la coupe, fiche BU, trajet. |
| S12 | M | 166 fiches « Existe = Non » écartées sur A/N04 : 125 fiches vides « NA » et 41 vraies pièces (chambres, poste infirmières) ; « Existe = Non » n'a pas le même sens d'un étage à l'autre. | EV605, EV208, EV611 | Distinguer « fiches vides » et « locaux nommés marqués Non » ; liste au propriétaire de HEL-ISE. |
| S13 | m | Point « Existe = Non » non signalé sur l'écran des points ni au Narrateur. | O03, EV615, EV214 | Pastille « Existe = Non » sur Points ; dans l'étiquette Narrateur. |
| S14 | M | Commentaire libre des propositions jamais signalé, alors qu'il porte le seul signal d'hygiène (porte ouverte, sacs dans le couloir le week-end). | EV405, EV212, EV713 | Question pour Anand : indice « commentaire dans Melina » seulement, ou texte affiché ? |
| S15 | M | Propositions : pas de filtre par étage ; « Par BU » non cliquable ; la fiche BU donne un nombre sans la liste ; l'étage et les points ne les montrent pas. | EV404, EV610, EV311 | Filtre BU cliquable ; liste des propositions sur la fiche BU et sur le point. |
| S16 | M | « Où jeter chaque déchet » : la fiche BU ne liste que les affectations, pas les décisions déjà prises (non concerné, refusé). | EV402, EV211 | Bloc « décisions de Melina pour cette BU » sur la fiche BU. |
| S17 | M | « n.c. » à côté d'un déchet se lit « non concerné » (mot de Melina) : contresens pour le terrain. | EV407 | « classe non saisie » en clair (ou « ? ») avec légende. |
| S18 | m | Propositions : motif tronqué (DASRI A/N01) ; doublon papier A/N02 non signalé ; dates sans année ; fuseau non dit. | O05, EV412, EV114, EV814, EV505 | Info-bulle ; signal de doublon ; année quand elle diffère ; « heure de Bruxelles ». |

## D. Performance et robustesse
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S19 | M | Qualité relance tout le calcul (un appel HEL-ISE par point) à chaque affichage, retour d'une fiche compris : 10 à 15 s à chaque fois, écran vide. | EV801, EV103, E40 | Recalculer seulement si les listes ont été relues depuis le dernier calcul. |
| S20 | M | Tout le bandeau (1 240 px) est le bouton « relire » : cliquer pour lire l'avertissement lance 20 à 80 s de relecture, appli figée. | EV706 | Zone cliquable limitée à « relire › ». |
| S21 | M | Historique (puis propositions) au-delà de 2 000 lignes : les plus récentes manqueraient, sans avertissement (hors contrôle « Tronque »). | EV803, EV304 | Tri par ID décroissant et contrôle de limite. |
| S22 | M | Contrôle de circuit : seul le premier circuit actif est lu ; avec deux circuits, la fiche flux dira à tort « aucun contrôle ». | EV802, EV715 | Contrôle par circuit de l'affectation. |
| S23 | m | Une seule IfError pour 6 lectures (une liste refusée = tout le module en erreur, message technique) ; lectures en série ; étage « 0 local » si HEL-ISE non lue ; fiche HEL-ISE supprimée non signalée ; colonnes de personnes peut-être chargées (à vérifier). | EV804, EV811, EV606, EV816, EV817 | IfError par liste ; Concurrent ; message « HEL-ISE non lue » sur l'étage ; ShowColumns. |
| S24 | m | Bloc « Déploiement » de capacité fixe (5 pôles, 8 sites par pôle) : un 9e site disparaîtrait. | EV813 | Défilement ou ligne « + n ». |

## E. Lisibilité et accessibilité
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S25 | M | Ligne B2 du tableau de bord coupée dès 3 BU (« … · class… ») : la référence AGW gardée par le lot ne se lit plus. | EV107, EV416, EV710, EV806 | Deux lignes ou info-bulle. |
| S26 | m | Thème clair : pastilles et cases orange à 4,2 à 4,4:1 (sous 4,5) en 8-9 pt. | EV109, EV716, EV415 | Avec la décision R39. |
| S27 | m | Narrateur : 4 liens « À surveiller » sans leur chiffre ; onglets sans état actif ; cadre des écarts non atteignable ; tuiles sans « non déployé » ; case B2 choisie indiscernable ; N01b/N02b en 7 pt ; textes coupés (volet de la coupe, noms de types). | EV108, EV805, EV808, EV809, EV110, EV417, EV616, EV314, O04 | Étiquettes avec chiffres ; « actif » ; bord blanc pour la case choisie ; tailles. |
| S28 | m | R13 corrigé sur une seule entrée : le lien des circuits vers la Qualité ne pose pas gEnvQualCalc. | EV810 | Même Set dans ce lien. |

## F. Règles de comptage et cohérence
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S29 | M | « 1 site sur 24 » : 24 = sites ayant des BU ; le choix du pôle affiche 97 sites actifs (Dispensaires 16, Prélèvements 50 absents du bloc Déploiement). | EV101, EV704, EV504 | Question pour Anand : périmètre de l'Environnement (24 ou 97) ; à défaut, le dire. |
| S30 | M | Enfance : « 6 sites » des deux côtés, mais pas les mêmes (MAU côté BU, NID côté Liste des sites). Nuance de R14. | EV502 | Données : titre MAU dans la Liste des sites (propriétaire). |
| S31 | M | La Qualité n'a pas de contrôle des lieux des circuits : CHJ/PKG/S-2/011 hors Business Units n'apparaît qu'en Circuits. | EV501 | 9e contrôle « lieu de circuit hors Business Units ». |
| S32 | m | Périmètres de types différents selon l'écran (9 utilisés sans classe, 10 actifs non classés, désactivés) ; « 2 sur 1 point » ; « BU desservies » compte des affectations ; règles « hors coupe » différentes des Locaux (TOUS/N00) ; codes CHA, CHT en double pris au premier trouvé ; trou KEN A/N05 dessiné plein ; surfaces arrondies ; point vide compté ; « 3 » inclus dans « 12 » ; Qualité au tableau de bord : 1 contrôle sur 4. | O07, EV507, EV807, EV503, EV508, EV506, EV509, EV612, EV812, EV511, EV617, EV512, EV614, EV111, EV711, EV712 | Petits correctifs de texte et de règle, un par un. |
| S33 | m | Seule la date de lecture est affichée, pas celle de la dernière activité Melina. | EV112, EV714 | « dernière saisie Melina le … ». |

## G. Contenu métier absent (choix de conception)
| N° | G | Constat | Sources | Correction proposée |
|---|---|---|---|---|
| S34 | M | Tournée impossible : Melina-Routing a des colonnes fréquence, jours, horaire, contenant (vides aujourd'hui), ni lues ni signalées ; trajet en codes ; « Desservi » dans un ordre sans rapport avec la tournée. | EV301, EV308, EV309 | Afficher ces colonnes (« non renseigné ») ; trier par point. |
| S35 | M | Historique : on ne voit pas ce qui a changé (BU, type, point) ; liste à plat ; 2 affectations sur 16 tracées ; pas de lien depuis le tableau de bord. | EV303, EV306, EV305, EV307 | BU et type sur chaque ligne ; regroupement ; lien. |
| S36 | M | Rien pour le comité : ni impression, ni export, ni copie (R30 confirmé). | EV707 | Décision R30 attendue. |
| S37 | M | Vocabulaire lu de travers par le terrain : affectation, flux, BU, « groupe », « à vérifier » sans qui ; N02 au lieu de « 2e étage » ; jargon de base au tableau de bord. | EV410, EV414, EV717 | Libellés métier (« 2e étage », « point de dépôt du service ») ; glossaire court. |
| S38 | m | Textes réglementaires : « sauf mélange » se lit comme une permission ; « Obligations de la classe B2 » paraît complet ; rappel « contenants séparés » sans réserve ; risque A/B1 selon le lieu. | EV105, EV209, EV207, EV104 | Reformuler (« tout mélange contenant du B2 devient B2 ») ; « extrait » ; « à valider ». |
| S39 | m | Pas de comparaison entre deux sites déployés (totaux du groupe). | EV715 | Sans effet tant qu'un seul site est renseigné. |

## H. Pour les propriétaires des données (rien à faire dans MIHA)
- Melina : un circuit B2 (et des circuits par type) ; affectations DASRI de A/N01 après le refus du 063 ; offices utilisés
  comme points (A/N02/070, B/N02/015) et 3 propositions en attente vers l'office ; proposition 30 (service de A/N06 déménagé) ;
  descriptions « [TEST pire cas] à supprimer » ; fréquence, jours, horaires des circuits ; dates d'effet manquantes (14 sur 16).
- HEL-ISE : CHJ/A/N04/057 « Existe = Non » mais point actif ; 41 vraies pièces de A/N04 marquées « Non » ; escaliers et
  ascenseurs tantôt Oui tantôt Non ; local A/N04/008 nommé « 0 » ; 7 graphies pour 3 sortes de locaux ; « maternité » sur A/N06.
- Helora - Business Units : CHJ/PKG/S-2 (enlèvement du circuit) absent ; KEN/A/N05 absent entre N04 et N06 (à vérifier) ;
  BU NA/NA et TOUS/TOUS (voulues ?).
- Liste des sites : titre MAU absent (crèche Le Nid Colas titrée NID) ; codes CHA et CHT en double.

## Plan de corrections proposé
1. Lot navigation (S01 à S04, S28) : le bloquant d'abord ; petit, sans changement de graphisme.
2. Lot « ne pas rassurer à tort » (S05 à S08, S25, S38) : textes et une règle B2.
3. Lot local et propositions (S11, S13, S15 à S18) : nom du local partout, propositions par BU, « n.c. » en clair.
4. Lot performance et robustesse (S19 à S24, S31) : Qualité sans recalcul inutile, bandeau, limites de lecture.
5. Questions pour Anand : S09 (qui agit : quelle source ?), S10 (orange), S14 (commentaire libre), S29 (périmètre 24 ou 97 sites),
   S34 (afficher les colonnes vides de tournée ?), S36 et R30 (export, impression), S26 et R39 (contraste).
