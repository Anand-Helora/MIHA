# Gestionnaire du référentiel de données (data steward) — tests de l'Environnement MIHA du 12/12/2026

Périmètre : Melina (Flow, Type, Routing, Routing-Step, Propositions, History), HEL-ISE, Helora - Business Units, Liste des sites.
Méthode : chaque nombre, compte, date et heure des 41 captures (`rounds/TESTS/ENV2/captures/E01` à `E41`) recalculé depuis
`rounds/TESTS/ENV2/DONNEES.md` (noté « DONNEES:ligne »), règle de calcul lue dans `rounds/ENV/CODE/env_*.py` et
`rounds/T25/app_genere`. Les heures de DONNEES sont en UTC ; Bruxelles = UTC + 1 en décembre. Coupes recomptées case par
case sur agrandissement des captures.

## Ce que j'ai essayé de faire
1. Rapprocher chaque chiffre du tableau de bord de DONNEES (sites, BU, affectations, types, points, propositions, pôles, circuit) : réussi (E01, E02, E36).
2. Recompter la coupe de Jolimont case par case (117) et celle de Kennedy (59 + 1 hors coupe) : réussi (E03 à E09).
3. Vérifier chaque ligne du catalogue des types et chaque compteur de la Qualité : réussi (E14, E15, E25 à E29, E41).
4. Rapprocher les propositions (statuts, natures, BU, ordre, dates converties en heure de Bruxelles) : réussi avec peine, le passage UTC vers Bruxelles change le jour de 2 propositions sans que l'écran le dise (E17, E18 ; EV505).
5. Contrôler « Existe = Non » et les comptes de locaux d'un étage : réussi pour A/N04 (E22 à E24, E27) ; B/N05 non vérifiable, absent de DONNEES (E39).
6. Rapprocher l'historique (comptes par onglet, heures UTC + 1) : réussi (E30, E31).
7. Réconcilier les sites par pôle entre tableau de bord et choix du pôle : réussi avec peine, somme 97 reconstituée, mais « 6 » pour Enfance des deux côtés ne désigne pas les mêmes sites (E01, E35 ; EV502).
8. Trouver tous les écarts du référentiel au même endroit (Qualité) : échoué, le lieu CHJ/PKG/S-2/011 hors Business Units n'est signalé que dans Circuits (E12 contre E25 ; EV501).

## Constats
| N° | Gravité | Écran | Constat | Preuve | Correction proposée |
| --- | --- | --- | --- | --- | --- |
| EV501 | M | Qualité, Circuits | La Qualité dit « Contrôles · 4 sur 8 avec des écarts » mais n'a aucun contrôle sur les lieux des circuits. L'écart de référentiel « lieu du trajet dont l'étage manque dans Helora - Business Units : CHJ/PKG/S-2/011 » n'apparaît que dans Circuits (« 2 écarts »). Un gestionnaire qui part de la Qualité croit avoir tout vu. Le module Locaux connaît pourtant ce local (constat « sansbu », ID 59006). | `E25_qualite_autre_type.png`, `E41_qualite_clair.png` (8 contrôles) contre `E12_circuits_actif.png` ; DONNEES:50, DONNEES:97 ; `env_qualite.py:50-62` (8 règles) ; `env_circuits.py:48-49` (L9) ; `App.Formulas.en.pfx:634` (LocDefaut 4) | 9e contrôle « Lieux de circuit hors Business Units », alimenté par L9 de colEnvCirc, avec lien vers le circuit. Créer la BU CHJ/PKG/S-2 ou corriger le lieu : à faire par le propriétaire de Helora - Business Units ou de Melina. |
| EV502 | M | Tableau de bord, choix du pôle | R14 nuancé : Enfance affiche maintenant 6 sites des deux côtés, mais pas les mêmes. Le tableau de bord compte CAN, MAU, MDJ, ENF, MAL, NIV (liste des BU). Le choix du pôle compte les noms actifs de la Liste des sites : MAU n'y est pas, d'où « 5 avec blocs encodés » ; le 6e est donc NID (crèche Le Nid Colas, code CRE-7170-001_MAU), déduit de DONNEES. L'égalité 6 = 6 fait croire à un rapprochement réussi. | `E01_tdb_sombre.png` (PO3 · 6 sites, puce MAU), `E35_pole_environnement.png` (6 sites, 5 avec blocs) ; DONNEES:121, :127, :129 ; `Scr_Pole.yaml:53` ; `env_tdb.py:102-108` | Dans la Qualité, contrôle « Site des Business Units absent de la Liste des sites » (MAU), comme le défaut « hors-liste » des Locaux (`App.Formulas.en.pfx:634`, LocDefaut 12). Donner le titre MAU à la crèche ou renommer les BU : à faire par le propriétaire de la Liste des sites. |
| EV503 | m | Qualité | « Affectations sur un local « Existe = Non » : 2 sur 1 point de dépôt ». Partout ailleurs « sur » veut dire « parmi » (12 sur 16, 4 sur 8, 12 sur 29, 34 sur 34) ; ici il veut dire « posées sur ». Se lit « 2 parmi 1 ». | `E27_qualite_existe_non.png` ; `env_qualite.py:126-127` | « 2 affectations, 1 point de dépôt » (ou « … : 2, au même point de dépôt »). |
| EV504 | m | Tableau de bord | « 1 site renseigné sur 24 » : 24 est le nombre de sites présents dans Helora - Business Units (MAU compris, absent de la Liste des sites), pas le nombre de sites du groupe. Le choix du pôle en affiche 97 actifs (8 + 10 + 6 + 3 + 3 + 16 + 50 + 1). Le dénominateur n'est dit nulle part. | `E01_tdb_sombre.png` (bandeau et tuile), `E35_pole_environnement.png` ; `env_tdb.py:102`, `:114` (NbSites = sites des BU) | « 1 site renseigné sur les 24 sites des Business Units ». |
| EV505 | m | Propositions | Les dates sans heure sont en heure de Bruxelles, ce qui est juste, mais l'écran ne le dit pas (l'historique, lui, écrit « Heures locales »). Deux propositions changent de jour par rapport au relevé UTC : refusée CHJ/A/N00 (déchets organiques) saisie 04/12 23:06 UTC, affichée « 05/12 » avec « Décision du 05/12/2026 » ; annulée CHJ/A/N04 saisie 03/12 23:06 UTC, affichée « 04/12 ». Un export brut de Melina-Propositions donne l'autre jour. | `E17_props_refusees.png` (1re ligne), `E18_props_annulees.png` (1re ligne), `E30_histo_tous.png` (« Heures locales ») ; DONNEES:63, :71 ; `env_props.py:49`, `:54`, `:100` | Ajouter « dates en heure de Bruxelles » au pied ; info-bulle de la date avec l'heure (« 05/12 00:06 »). |
| EV506 | m | Coupe, Qualité | Deux règles pour « hors coupe ». L'Environnement ne regarde que l'étage (S-n, Nnn, Nnnb) ; les Locaux écartent aussi les pseudo-blocs NA et TOUS. CHL a une BU TOUS/N00 : elle entrera dans « Toutes les BU » et sera dessinée comme un bloc « TOUS » dans la coupe environnement (à vérifier : ouvrir la coupe de CHL). De plus, la Qualité ne liste les BU hors coupe que des sites déployés : au moins 9 de CHL (A/TOI, A/TOUS, B/TOUS, C/TOUS, D/TOI, D/TOUS, PKG/EXT, TOUS/TOUS, NA/NA) et celle de KEN (E09) n'y figurent pas. | DONNEES:118 ; `env_coupe.py:25` ; `env_tdb.py:110`, `:116` ; `env_qualite.py:47` ; `App.Formulas.en.pfx:563` (LocPseudoBlocs) ; `E09_coupe_KEN_non_deploye.png` | Ajouter `&& !(Bloc in LocPseudoBlocs)` à la règle de coupe (coupe, gEnv, Qualité). Contrôle « BU hors coupe » : choix « sites déployés / tous les sites ». |
| EV507 | m | Tableau de bord, Types, Qualité | Les types n'ont pas le même périmètre selon l'écran. Numérateur « 11 types » : tous les types des affectations actives, actifs ou non ; dénominateur « sur 12 » : types actifs seulement ; onglets des Types (« Tous (12) », « Sans classe (10) ») : tous les types, désactivés compris ; Qualité : types actifs. Juste aujourd'hui (12 actifs sur 12), faux dès qu'un type est désactivé (par exemple « 11 sur 11 » avec un type désactivé encore utilisé). À vérifier sur une copie avec un type désactivé. | `env_tdb.py:118` ; `env_types.py:17-25`, `:42-45` ; `env_qualite.py:45` ; `E01_tdb_sombre.png`, `E14_types_tous.png`, `E28_qualite_types_non_classes.png` | NbTypes sur les seuls types actifs ; onglet « Désactivés (n) » dans les Types, hors de « Tous ». |
| EV508 | m | Fiche du flux | « BU desservies · n » compte les affectations du type, pas les BU distinctes. Juste aujourd'hui (CYT : 1 affectation, 1 BU). Faux dès qu'une BU a deux affectations du même type (deux points de dépôt, ou doublon dans Melina-Flow). | `E11_fiche_flux_CYT.png` ; `env_fiches.py:26` (FXT), `:213` | `CountRows(Distinct(FXT, BuId))` dans le titre ; la ligne « Affectations » garde le nombre de lignes. |
| EV509 | m | Coupe, fiche BU, lien vers Locaux | Le nom d'un site est cherché par son code seul (`LookUp(colSites, Nom = code && Actif)`). Pour CHA, deux sites actifs du même pôle portent ce code (Les Chartriers, Mons ; La Charmille, Pont-à-Celles) : le titre de la coupe et le lien vers Locaux prendront le premier, sans dire que le code est ambigu. CHT (deux pôles) n'est juste que parce que l'ID 3 précède l'ID 110. À vérifier : ouvrir la coupe de CHA. | DONNEES:125-126 ; `env_tdb.py:49-51` ; `env_etage.py:131` ; les Locaux le signalent (`App.Formulas.en.pfx:634`, LocDefaut 13, « nom … du premier ») | Filtrer aussi sur le pôle de la BU ; s'il reste deux sites, afficher le code seul avec « code en double dans la Liste des sites ». Dédoublonner : à faire par le propriétaire de la Liste des sites. |
| EV510 | m | Circuits | « Trajet dans l'ordre de passage · 1 étape » au-dessus de trois lieux numérotés 1, 2, 3, dont l'étape porte « ordre 10 ». Trois numérotations pour un même trajet. Le chiffre « 1 étape » est juste (1 ligne de Melina-Routing-Step). | `E12_circuits_actif.png` ; DONNEES:49 ; `env_circuits.py:88-95`, `:184-185` | Pastilles « D », « 10 », « E » (départ, ordre de l'étape, enlèvement), ou titre « 3 lieux, dont 1 étape ». |
| EV511 | m | Coupe (KEN) | Le bloc A de Kennedy n'a pas de BU N05 alors que N04 et N06 existent : la coupe dessine une case pleine sans code à cet endroit. Le trou du référentiel ne se lit pas comme un trou. 59 cases étiquetées recomptées, donc ce n'est pas une BU. À vérifier dans Helora - Business Units (étage oublié ou inexistant). | `E09_coupe_KEN_non_deploye.png` ; `env_coupe.py:28-30` (colonne de RangMin à RangMax) | Case en pointillé « pas de BU à cet étage ». Si l'étage existe, l'ajouter : à faire par le propriétaire de Helora - Business Units. |
| EV512 | m | Étage | Surface arrondie à l'unité sans le dire : CHJ/A/N04/057 vaut 10,4 m² dans HEL-ISE, l'écran affiche « 10 m² ». Le format « # ##0 » ajoute un espace en trop (« ·  10 m² », « ·  16 m² »). Même format dans les Locaux. | `E23_etage_N04_points.png`, `E24_etage_N04_tous_locaux.png`, `E39_etage_B_N05_sans_point.png` ; DONNEES:90 ; `env_etage.py:111` ; `Scr_Etage.yaml:1119` | `Text(Surface, "#,##0.#", "fr-BE")` : « 10,4 m² », sans espace en trop. |

## Chiffres vérifiés
Verdict : juste, faux, ou non vérifiable (absent de DONNEES). « Connu » renvoie à un constat déjà relevé.

| N° | Chiffre affiché | Capture | Valeur recalculée (DONNEES, règle du code) | Verdict |
| --- | --- | --- | --- | --- |
| 1 | « 1 site renseigné sur 24 » (bandeau et tuile) | E01, E02 | 1 site dans Melina-Flow (CHJ, DONNEES:28-43) ; 24 sites dans les BU (DONNEES:122) | juste (dénominateur : EV504) |
| 2 | « les 23 autres : non déployés » | E01 | 24 − 1 | juste |
| 3 | « lu le 12/12/2026 08:29 » | E01 | heure locale ; dernière modification des listes : 12/12 00:01 UTC (DONNEES:9-10), donc oracle valable | juste |
| 4 | « 8 BU sur 117 » | E01 | 8 BU distinctes dans Flow ; CHJ 119 recomptées (DONNEES:113-117) − NA/NA − TOUS/TOUS = 117 | juste |
| 5 | « 109 étages sans flux » | E01 | 117 − 8 | juste |
| 6 | « 2 BU hors coupe (NA, TOUS) » | E01 | CHJ/NA/NA, CHJ/TOUS/TOUS | juste |
| 7 | « 16 affectations » | E01 | 16 lignes actives (DONNEES:28-43) | juste |
| 8 | « 11 types sur 12 » | E01 | 11 types distincts dans Flow, 12 actifs (DONNEES:13-24) | juste (périmètre : EV507) |
| 9 | « 9 points de dépôt » | E01 | 9 codes distincts (DONNEES:28-43) | juste |
| 10 | « absent : Produits chimiques de laboratoire » | E01 | CHI, seul type sans affectation | juste |
| 11 | « 12 en attente », « sur 29 » | E01 | DONNEES:73 | juste |
| 12 | « saisies le 05/12 (il y a 7 jours) » | E01 | en attente du 05/12 10:06 au 05/12 19:50 UTC = 11:06 à 20:50 à Bruxelles, même jour ; 12/12 − 05/12 = 7 jours de calendrier (6 j 21 h écoulés à 08:29) | juste (au jour de calendrier) |
| 13 | PO1 « 8 sites · 317 BU » | E01 | 119 + 60 + 47 + 36 + 22 + 20 + 9 + 4 = 317 (DONNEES:113-119) | juste |
| 14 | PO1 « 8 avec flux » | E01 | 8 BU de CHJ | juste |
| 15 | Puce « CHJ 8/119 » | E01 | 8 sur 119, hors coupe compris | juste selon sa règle ; écart 117/119 connu (O08, relecture n° 8) |
| 16 | KEN 60, CHN 47, CHL 36, CHW 22, CON 20, CHT 9, HDN 4 | E01 | DONNEES:118-119 | juste (7 chiffres) |
| 17 | PO2 « 6 sites · 45 BU » ; CHA 15, BUI 12, VIS 6, ECA 4, NDF 4, RAM 4 | E01 | somme 45 (DONNEES:120) | juste |
| 18 | PO3 « 6 sites · 17 BU » ; CAN 4, MAU 4, MDJ 3, ENF 2, MAL 2, NIV 2 | E01 | somme 17 (DONNEES:121) | juste (MAU : EV502) |
| 19 | PO4 « 2 sites · 15 BU » ; ESP 10, PIT 5 | E01 | DONNEES:122 | juste |
| 20 | PO5 « 2 sites · 8 BU » ; REG 6, PER 2 | E01 | DONNEES:122 | juste |
| 21 | Totaux implicites des pôles | E01 | 317 + 45 + 17 + 15 + 8 = 402 BU ; 8 + 6 + 6 + 2 + 2 = 24 sites (DONNEES:7, :122) | juste |
| 22 | Ordre des puces (BU décroissantes, puis code) | E01 | ex. ECA, NDF, RAM à 4 ; ENF, MAL, NIV à 2 | juste |
| 23 | « 3 BU avec un flux de classe B2 » : CHJ/A/N00, CHJ/A/N03, CHJ/A/N05 | E01 | flux 9 (DASRI), 14 (CYT), 18 (DASRI) ; classe B2 (DONNEES:19-20) | juste |
| 24 | « 9 types utilisés sans classe » | E01 | 11 utilisés − 2 classés | juste (9 contre 10 : O07, connu) |
| 25 | « 3 affectations B2 rattachées à un circuit d'un autre type » | E01 | flux 9, 14, 18 sur le circuit PMC (DONNEES:27) | juste |
| 26 | « 3 points reçoivent du B2 et d'autres flux » | E01 | A/N00/029 (PMC, PAP, DASRI), A/N03/063 (PMC, RES, CYT, MED), A/N05/025 (DASRI, ORG) | juste |
| 27 | « 12 sur 16 » affectations sur un circuit d'un autre type | E01 | 16 − 4 PMC (flux 1, 2, 7, 12) | juste |
| 28 | « 1 circuit actif · CIR-CHJ-PMC-001, révision 1 · publié » | E01 | DONNEES:46 | juste |
| 29 | « contrôle « conforme » le 04/12/2026 » | E01, E10, E12 | DONNEES:48 | juste |
| 30 | « valide depuis le 03/12/2026 », « 1 étape » | E01, E12 | DONNEES:46, :49 | juste |
| 31 | Mêmes chiffres, « lu le 12/12/2026 08:42 » | E36 à E41 | aucune modification des listes entre 08:29 et 08:42 (DONNEES:9-10) | juste |
| 32 | « Toutes les BU (117) », « Avec B2 (3) », « Avec flux, aucun B2 (5) », « Sans flux (109) » | E03 à E07 | 3 + 5 + 109 = 117 ; cases recomptées : S-3 8, S-2 14, S-1 20, N00 20, N01 17, N01b 1, N02 11, N02b 1, N03 9, N04 6, N05 3, N06 3, N07 2, N08 2 = 117 ; sans B2 : A/N01, A/N02, A/N04, A/N06, B/N02 | juste |
| 33 | Cases colorées (orange A/N00, A/N03, A/N05 ; claires A/N01, N02, N04, N06, B/N02) | E03 à E05 | flux de DONNEES:28-43 | juste |
| 34 | « 23 blocs · de S-3 à N08 » ; 23 colonnes A à ZL | E03, E33 | 25 blocs CHJ (DONNEES:113-117) − NA − TOUS | juste |
| 35 | Liste « CHJ · 8 BU avec flux sur 119 » | E03, E08 | 8 sur 119 | juste selon sa règle ; voisin de « (117) », connu (relecture n° 8) |
| 36 | KEN 0/60, CHN 0/47, CHL 0/36, CHW 0/22, CON 0/20, CHA 0/15, BUI 0/12, ESP 0/10, CHT 0/9, VIS 0/6 | E08 | DONNEES:118-122 ; aucune affectation hors CHJ | juste (10 lignes) |
| 37 | Volet A/N05 : « 2 affectations · CHJ/A/N05/025 · 2 propositions en attente » | E03 à E06 | flux 18, 19 ; propositions 25 et 29 en attente (DONNEES:65, :69) | juste |
| 38 | Volet A/N05 : « 2 affectations sur un circuit d'un autre type » | E03 | DASRI et ORG, circuit PMC | juste |
| 39 | Volet A/N03 : « 4 affectations · CHJ/A/N03/063 · 1 proposition en attente », « 3 affectations sur un circuit d'un autre type » | E07 | flux 12 à 15 ; proposition 28 (DONNEES:68) ; CYT, RES, MED | juste |
| 40 | Coupe KEN : « (59) », « (0) », « (0) », « (59) », « KEN · 0 BU avec flux sur 60 » | E09 | 59 cases recomptées (A 7, AB 1, B 9, C 8, D 10, F 6, G 5, H 6, L 2, P 1, Q 1, R 1, U 2) + 1 = 60 (DONNEES:119) | juste |
| 41 | « 1 BU hors coupe (étage NA) » (KEN) | E09 | 60 − 59 = 1 ; l'étage NA n'est pas dans DONNEES | juste (compte) ; nom non vérifiable |
| 42 | Volet B/N05 : « 0 affectation · aucun point de dépôt · 0 proposition en attente » | E37 | ni flux ni proposition pour B/N05 | juste |
| 43 | Fiche A/N03 : « · 4 », « 4 types (12 au catalogue) » | E10 | flux 12 à 15 ; 12 types actifs | juste |
| 44 | Fiche A/N03 : « 1 proposition du terrain en attente (groupe : 12 sur 29) » | E10 | proposition 28 ; DONNEES:73 | juste |
| 45 | Fiche B/N05 : « · 0 », « 0 type (12 au catalogue) », « 0 proposition … (groupe : 12 sur 29) » | E38 | — | juste |
| 46 | Fiche flux CYT : « BU desservies · 1 », « Affectations 1, CHJ », point CHJ/A/N03/063 | E11 | flux 14 seul | juste (règle : EV508) |
| 47 | Circuits : « Actifs (1) », « Avec écart (1) », « Brouillons (0) », « Archivés (0) », « Tous (1) », « 1 sur 1 », « 0 sur 1 » | E12, E13 | 1 ligne Routing, Publié, actif (DONNEES:46) | juste |
| 48 | « 2 écarts » | E12 | 12 affectations d'un autre type + lieu CHJ/PKG/S-2/011 hors BU (DONNEES:50) | juste |
| 49 | « 16 affectations · 8 BU · 9 points de dépôt » ; « Affectations actives sans circuit : 0 » | E12 | DONNEES:27-43 | juste |
| 50 | « 12 affectations sur 16 d'un autre type que PMC (dont 3 de classe B2) » | E12 | — | juste |
| 51 | ID HEL-ISE 574, 59006, 9121, 4385, 640 ; « arrêt 10 » | E12 | DONNEES:47, :49, :84, :86, :95-97 | juste |
| 52 | « Contrôle du 04/12/2026 20:20 » (texte de Melina) | E12 | date : DONNEES:48 ; heure absente de DONNEES, mais égale au dernier événement 04/12 19:20 UTC = 20:20 à Bruxelles (DONNEES:78, E30) | juste (date) ; heure cohérente |
| 53 | « Trajet · 1 étape », lieux 1 à 3, « Étape · ordre 10 » | E12 | Routing-Step : 1 ligne, ordre 10 (DONNEES:49) | juste (numérotation : EV510) |
| 54 | Types : « Tous (12) », « Utilisés (11) », « Non utilisés (1) », « Sans classe (10) », « 12 sur 12 », « 1 sur 12 » | E14, E15 | DONNEES:13-24 ; 12 − 2 classés = 10 | juste |
| 55 | Affect./BU/Points/Circuits : RES 1/1/1/0, PMC 4/4/4/1, PAP 2/2/2/0, B2 2/2/2/0, VER 1/1/1/0, CON 1/1/1/0, PIL 1/1/1/0, MED 1/1/1/0, DEEE 1/1/1/0, CYT 1/1/1/0 | E14 | recalcul sur DONNEES:28-43 (somme des affectations avec ORG : 16) | juste (40 valeurs) |
| 56 | CHI 0/0/0/0 | E15 | aucune affectation | juste |
| 57 | Ordre RES, PMC, PAP, B2, VER, CON, PIL, MED, DEEE, CYT | E14 | champ Ordre 1 à 10 (DONNEES:13-24) | juste |
| 58 | Volet CYT : « 1 affectation · 1 BU · 1 point de dépôt · aucun circuit de ce type » | E14 | — | juste |
| 59 | Propositions : « En attente (12) », « Acceptées (8) », « Refusées (6) », « Annulées (3) », « Toutes (29) » | E16 à E19 | 12 + 8 + 6 + 3 = 29 (DONNEES:73) | juste |
| 60 | « 12 sur 29 propositions » ; titres « · 12 », « · 6 », « · 3 », « · 8 » | E16 à E19 | — | juste |
| 61 | Par nature : Point de dépôt 8, Déplacement 1, Non concerné 1, Anomalie local/QR 1, Anomalie BU 1 | E16 | 22 à 26 et 34 à 36 ; 28 ; 27 ; 29 ; 30 | juste |
| 62 | Par BU : A/N00 1, A/N02 6, A/N03 1, A/N05 2, A/N06 2 | E16 | 27 ; 22-24 et 34-36 ; 28 ; 25 et 29 ; 26 et 30 | juste |
| 63 | Ordre « la plus ancienne en tête » (A/N05 QR, A/N06 BU, A/N00, A/N03, A/N05, A/N06, A/N02…) | E16 | 10:06, 10:06, 11:06, 11:06, 12:06, 12:06, 13:06 (DONNEES:64-70) | juste |
| 64 | « Déplacement » : CHJ/A/N03/063 → CHJ/A/N03/002 | E16 | ancien 063, nouveau 002 (DONNEES:68) | juste |
| 65 | « la plus ancienne attend depuis 7 jours » | E16 à E19 | 05/12 11:06 à Bruxelles → 12/12 : 7 jours de calendrier (6 j 21 h écoulés) | juste (au jour de calendrier) |
| 66 | Refusées : saisie « 05/12 », « Décision du 05/12/2026 » (A/N00, ORG) | E17 | 04/12 23:06 et 23:36 UTC = 05/12 00:06 et 00:36 à Bruxelles (DONNEES:63) | juste (heure de Bruxelles, EV505) |
| 67 | Refusées : 5 × « 04/12 », « Décision du 04/12/2026 » ; ordre récent en tête | E17 | 16 à 20 : 17:06 à 22:36 UTC, même jour à Bruxelles (DONNEES:58-62) | juste |
| 68 | Refusées : locaux 029, 063, 034, 004, 009, 063 ; proposés N06/027, N05/025 | E17 | DONNEES:58-63 | juste |
| 69 | Annulées : « 04/12 », « 03/12 », « 03/12 » ; motif « — » | E18 | 03/12 21:06, 22:06, 23:06 UTC = 22:06, 23:06, 00:06 (04/12) à Bruxelles ; DecidedOn vide (DONNEES:71, :73) | juste |
| 70 | Acceptées : 8 × « 04/12 », 8 × « Décision du 04/12/2026 » | E19 | 09:06 à 19:36 UTC, même jour à Bruxelles (DONNEES:54-57) | juste |
| 71 | Points : « Tous (9) », « Avec B2 (3) », « B2 et autres flux (3) », « 9 sur 9 », « 3 sur 9 » | E20 à E22 | — | juste |
| 72 | Flux par point : N00/029 3, N01/063 1, N01/072 1, N02/070 1, N03/063 4, N04/057 2, N05/025 2 ; 1 BU chacun | E21 | DONNEES:28-43 | juste |
| 73 | « Site CHJ · 3 affectations · 1 BU · 1 affectation B2 » ; « 2 affectations · 1 BU · aucune affectation B2 » | E20, E22 | points 029 et 057 | juste |
| 74 | A/N04 : « 33 locaux existants (166 fiches « Existe = Non » écartées) » | E23, E24 | 200 fiches, 167 Non (DONNEES:105-106) ; 200 − 167 = 33 ; 167 − 1 (057 gardé, point de dépôt) = 166 | juste |
| 75 | « Points de dépôt (1) », « Tous les locaux (34) », « 1 sur 34 », « 34 sur 34 », « dont 1 sur une fiche Existe = Non » | E23, E24 | 33 + 1 | juste |
| 76 | CHJ/A/N04/057 : « 10 m² », « 2 affectations · 1 BU » | E23 | surface 10.4 (DONNEES:90) ; flux 16, 17 | juste à l'arrondi (EV512) |
| 77 | B/N05 : « 76 locaux existants (124 fiches écartées) », « (76) », « 76 sur 76 », « 0 point de dépôt » | E39 | B/N05 absent de DONNEES ; 76 + 124 = 200 = fiches 001 à 200 (DONNEES:100) | non vérifiable (cohérent) |
| 78 | Surfaces A/N04/001 « 61 m² », B/N05/001 « 16 m² » | E24, E39 | absentes de DONNEES | non vérifiable |
| 79 | « Contrôles · 4 sur 8 avec des écarts » | E25 à E29, E41 | 4 compteurs non nuls | juste |
| 80 | Compteurs 12, 0, 0, 0, 2, 10, 0, 2 | E25 à E29, E41 | 12 autre type ; circuit, point et BU présents partout ; 2 affectations sur 057 « Non » ; 12 actifs − 2 classés ; aucun type désactivé ; NA/NA et TOUS/TOUS | juste (8 valeurs) |
| 81 | « 12 (dont 3 de classe B2) » ; 11 lignes visibles, barre de défilement | E25, E41 | 12 lignes attendues (la 12e, A/N06 CON, non visible : à faire défiler) | juste |
| 82 | « 2 sur 1 point de dépôt » | E27 | flux 16, 17 sur 057 | juste (formulation : EV503) |
| 83 | Non classés : ORG 1, RES 1, DEEE 1, MED 1, PAP 2, CON 1, PIL 1, PMC 4, CHI 0, VER 1 | E28 | somme 14 = 16 − 2 B2 | juste |
| 84 | Historique : « Tous (19) », « Circuits (1) », « Affectations (4) », « Références (2) », « Opérations (12) » | E30, E31 | 1 + 4 + 2 + 12 = 19 (DONNEES:75-78) | juste |
| 85 | « Événements · 19 sur 19 », « 4 sur 19 » | E30, E31 | filtre circuit affiché : O10, connu | juste |
| 86 | « 04/12/2026 20:20 » (dernier événement) | E30 | 04/12 19:20 UTC + 1 h | juste |
| 87 | « 03/12/2026 16:35 » et « 16:34 » (affectations modifiées) ; « 03/12/2026 08:34 » × 2 (créées) | E30, E31 | 15:35, 15:34 et 07:34 UTC + 1 h (DONNEES:77-78) | juste |
| 88 | « clé Melina BU:50\|TYPE:1 », « élément source n° 1 » | E31 | BU 50 + PMC (DONNEES:78) ; Type ID 1 = PMC (DONNEES:13) ; Flow ID 1 = CHJ/B/N02, PMC (DONNEES:28) | juste |
| 89 | « Même opération · 2 événements » ; « · 3 événements » ; secondes 20:20:38, 16:35:18 | E30, E31 | paires démarrée/terminée (DONNEES:76) ; identifiants OP-20261204-202038, OP-20261203-163518 en heure de Bruxelles | cohérent ; secondes non vérifiables |
| 90 | Locaux, bloc A : « N05 200 locaux », « N00 201 locaux » | E33, E34 | toutes fiches, « Non » comprises (DONNEES:101, :107) | juste selon la règle des Locaux (R11, connu) |
| 91 | Choix du pôle : 8, 10, 6, 3, 3, 16, 50, 1 sites | E35 | somme 97 = 108 − 5 non actifs (ERQ, BOU, CHP, PRO, CSF) − 6 doublons de même pôle (CHA, CPQUA × 3, CPQUI, CPGHI) (DONNEES:125-129) | cohérent ; détail par pôle non vérifiable |
| 92 | « tous avec blocs encodés » (PO1), « 6 », « 5 », « 2 », « 2 avec blocs encodés » | E35 | sites des BU : 8, 6, 6 dont MAU hors Liste, 2, 2 | juste (EV502) |
| 93 | Textes réglementaires : AGW 30/06/1994 art. 1, 6°, art. 3, 4, 11, 14, « 5 ans », « 24 h », Wallex 08/04/2020 | E01, E03, E11 | hors DONNEES | non vérifiable ici (texte à relire sur Wallex) |

Bilan : 93 lignes, plus de 250 valeurs. 0 faux. 5 lignes non vérifiables en tout ou partie (41, 77, 78, 89, 93) et 1 cohérente sans détail (91).

## Ce qui marche bien
- Aucun chiffre faux. Les mêmes valeurs se retrouvent d'un écran à l'autre : 16 affectations, 9 points, 8 BU, 12 sur 29, 3 B2, 12 sur 16 (E01, E03, E12, E14, E16, E21, E25).
- Le fuseau horaire est juste partout. L'historique ajoute 1 h aux heures UTC (E30, E31). Les propositions saisies après 23:00 UTC tombent au bon jour de Bruxelles (E17, E18). Les identifiants d'opération de Melina concordent (E30).
- Corrections du matin confirmées : R35 (date de décision, E17, E19 ; annulées sans date car DecidedOn est vide, E18, ce qui répond à la question n° 15 de la relecture). R86 (lieu hors BU, E12). R85 (Existe = Non calculé : 2, E27). R19 (« compte peut-être incomplet », E01). Relecture n° 4 (hors coupe nommés depuis les données : « NA, TOUS », E01 ; « NA » pour KEN, E09). Relecture n° 9 (Seniors : 10 noms distincts, E35). R13 (seul un message pendant le calcul, E40).
- Règles de comptage écrites à l'écran et appliquées à la lettre : fiches « Existe = Non » écartées sauf points de dépôt (33 + 1 = 34, 166 écartées, E23) ; classe lue dans Melina-Type, jamais devinée (« n.c. », E14) ; tri par champ Ordre de Melina (E14).
- Pluriels justes sur tous les cas vus : « 0 affectation », « 1 proposition », « 0 type », « 1 étape », « 2 écarts » (E07, E12, E37, E38).

## Mon verdict
Oui, je m'appuierais demain sur les chiffres de l'Environnement : 93 lignes contrôlées, aucune fausse, fuseau horaire juste. À deux conditions : que la Qualité recense tous les écarts du référentiel (lieux de circuit, sites absents de la Liste des sites, BU hors coupe de tous les sites), et que chaque dénominateur dise ce qu'il compte (24 sites des Business Units, 117 étages en coupe, types actifs). Les défauts de fond (CHA en double, MAU absent, CHJ/PKG/S-2 hors Business Units) restent à corriger dans la Liste des sites et dans Helora - Business Units par leurs propriétaires.
