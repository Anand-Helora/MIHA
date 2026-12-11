# TR-B, tour 2 — Synthèse « Classes et types de déchets » (11/12/2026, soir)

Base : CONSIGNE.md, DONNEES_TR3.md (REST 18 h 40), TRB_T1_reglementation.md (REG), TRB_T1_terrain.md (TER), TRB_T1_donnees.md
(DON), TRAME_DECISION.md, code ENV/CODE/env_*.py. Données Melina de test, un seul site (CHJ). Aucune écriture SharePoint ni Excel :
tout ce qui suit est proposé ; Anand décide ; le contenu réglementaire est à confirmer par le responsable environnement.
Statuts : **R** texte cité ; **BP** bonne pratique ; **à valider** si non confirmé.

## 0. Vérifications faites ce soir avant reprise
- AGW du 30/06/1994, Wallex, version au 08/04/2020, relu par outil de consultation (résumé, non verbatim : à valider mot à mot) :
  - art. 3 : des déchets de classes différentes mélangés suivent les règles de la classe la plus contraignante (B2 dès qu'il y a du B2) ;
  - art. 4 : « au cours de leur collecte et de leur transport, les déchets d'une classe sont tenus séparés », **sauf mélange
    géré selon l'art. 3**. Cette réserve manque dans les trois avis et dans les textes de MIHA ;
  - art. 1, 5° : la définition B1 mentionne « ainsi que les pièces anatomiques » ; art. 1, 6° vise les « déchets anatomiques
    (autres que les pièces anatomiques) » ; art. 1, 6° bis définit les pièces anatomiques ; art. 2 : inhumation ou crématorium.
    Les pièces anatomiques seraient donc **B1 avec filière propre**, pas B2 (corrige REG § 3.3 et TER T3) : à valider ;
  - art. 2 : A et B1 suivent la législation des déchets ménagers ; B2 : installation autorisée, collecteur agréé, ou traitement
    rendant le déchet assimilable à A (confirme REG).
- Code (confirme DON) : points mixtes = `NbB2 > 0 && N > NbB2` (env_points.py, l. 22) ; une classe vide compte comme « autre flux » ;
  le contrôle « classe vide » liste les types **actifs** sans classe, affectés ou non (env_qualite.py, l. 39), et non les seuls
  affectés comme l'écrit DONNEES_TR3 ; galerie des règles 6 × 78 (l. 85). Textes figés relevés par DON : tous présents
  (env_qualite.py l. 49 ; env_tdb.py l. 298 ; env_fiches.py l. 209 ; env_coupe.py l. 160, « Classe » & valeur → « Classe Hors AGW 1994 »).
- MIHA ne lit jamais WasteCode pour la classe ; seul env_props.py l'affiche (propositions). Renommer le code « B2 » ne casse pas MIHA.

## 1. Accords (les trois membres)
1. DASRI (ID 7) et cytotoxiques (ID 8) = B2, art. 1, 6° (R) ; déjà saisis dans Melina.
2. ClasseReg reste un choix unique A / B1 / B2 / Hors AGW 1994 ; vide = « non classé », jamais une classe par défaut.
3. « Hors AGW 1994 » n'est pas une 5e classe de gestion : jamais orange, jamais compté comme B2, renvoi au régime cité (reprise).
4. Il manque un type B1 « déchets de soins non à risque infectieux » (art. 1, 5° ; 18 01 04 à confirmer) : priorité.
5. Le code de liste « B2 » du DASRI prête à confusion avec la classe (déjà relevé en P2_A_sur_C) : à renommer.
6. Description de MED : écrire « sauf cytotoxiques et cytostatiques » (ceux-ci vont en CYT, B2).
7. Rien de plus sur Scr_EnvTdb (114 contrôles sur 121) ; tout va dans les fiches, la coupe et Scr_EnvQualite.
8. Une classe A ou B1 ne déclenche aucune alerte nouvelle ; pas de « type manquant par étage » sans type de BU (TR-A).
9. Les descriptions « [TEST pire cas] » sont à remplacer par une base légale courte (texte, article) par le responsable de Melina.

## 2. Désaccords
| # | Sujet | Positions | Synthèse | Statut |
|---|---|---|---|---|
| D1 | RES et flux courants : A ou B1 | REG : A « tel que nommé », B1 en soins ; TER : une classe par type, RES = A seulement si type B1 créé ; DON : ne pas forcer, « selon le local » ou classe sur l'affectation | Lecture « type tel que nommé » + création du type B1 ; RES vide tant que le type B1 n'existe pas. Enjeu pratique limité : A et B1 suivent le même régime ménager (art. 2). Pas de valeur « selon le local » (casse le choix unique) ni de classe sur Melina-Flow pour l'instant (données de test) | Anand (Q1) |
| D2 | Chimiques de labo (CHI) | REG : B1 (laboratoires, art. 1, 5°), B2 si contaminés, dangereux 18 01 06* ; TER : élargir à « produits chimiques dangereux » (entretien, technique) ; DON : classe selon le lieu | B1 tant que le type reste « de laboratoire ». Si élargi hors labo, la classe AGW 1994 ne couvre plus tout : vide, à valider | Resp. env. (Q3) |
| D3 | Médicaments (MED) | REG et TRAME n° 3 : Hors AGW 1994 ; aucun contradicteur explicite | Objection de la synthèse : B1 est une classe résiduelle (« autres que A et B2 », art. 1, 5°) ; un médicament jeté en unité de soins pourrait y entrer. Garder « Hors AGW 1994 » comme proposition, non saisie avant avis | Resp. env. (Q3) |
| D4 | Alerte « point de dépôt mixte » | TRAME n° 7 : « à examiner » ; TER : information ; DON : garder la classe vide comme « autre flux » | Tranché sur le fond par l'art. 4 relu : la séparation vise la collecte et le transport, et le mélange est permis s'il est géré selon l'art. 3. Aucun texte trouvé n'interdit des contenants séparés dans un même local. Proposition : **information** (« contenants séparés à vérifier sur place »), filtre « B2 et autres flux » gardé. Change la décision n° 7 | Anand (Q2) |
| D5 | Circuit : flux B2 sur un circuit d'un autre type | TER : R, art. 4 ; TRAME n° 5 : qualité des données | Garder la décision n° 5 : l'art. 4 admet le mélange géré en B2, donc un circuit commun n'est pas une infraction en soi ; c'est d'abord une donnée à vérifier | tranché (décision n° 5 inchangée) |
| D6 | Formulation art. 3 dans MIHA | Code : « un mélange contenant du B2 suit les règles B2 (art. 3) » ; REG : « classe la plus contraignante » | Le texte du code est juste mais partiel ; il omet la réserve de l'art. 4. Formulation proposée § 5 | tranché (texte seul) |
| D7 | Code LER/LED en plus de ClasseReg | DON et TER : colonne texte « Code LER » ; REG : codes à confirmer dans le catalogue wallon (AGW 10/07/1997) | Oui, colonne texte optionnelle, plusieurs codes séparés par « ; » ; le caractère dangereux se lit à l'astérisque (décision 2000/532/CE modifiée par 2014/955/UE), pas de colonne « dangereux » | Anand (Q4) |
| D8 | Nouveau code du DASRI | REG : « DAS » ; TER : « INF » + libellé « ... (B2) » | Code « INF », libellé sans la classe (« Déchets de soins à risque infectieux »), « DASRI » en mot-clé. Vérifier les propositions Melina qui stockent WasteCode « B2 » | Anand (Q5) |
| D9 | Piquants/tranchants | TER : type distinct (contenant rigide) ; REG : découpage du DASRI à décider | Type distinct B2 (« objets contondants », art. 1, 6°) : contenant et point différents sur le terrain (BP) | Anand (Q6) |
| D10 | Pièces anatomiques | REG : art. 6° bis, filière propre ; TER : classe « à lire » | B1 d'après art. 1, 5° relu (§ 0), filière art. 2 ; type à créer seulement si bloc ou maternité sur le site | Anand (Q6), à valider |
| D11 | Contrôle « classe vide » | DON : tous les actifs ou seulement les affectés | Tous les types actifs (le catalogue doit être complet), affectés en tête ; DONNEES_TR3 à corriger sur ce point | Anand (Q7) |

## 3. Tableau final des 12 types (proposé, rien n'est saisi par MIHA)
| ID | Type (code) | ClasseReg proposée | Base | Certitude |
|---|---|---|---|---|
| 1 | PMC (PMC) | A | Art. 1, 4° (hors zones de soins) ; en unité de soins B1 (5°) ; même régime ménager (art. 2) | à valider (lieu, Q1) |
| 2 | Verre (VER) | A | Art. 1, 4° ; verre souillé de sang ou cassé tranchant : B2 (6°) | à valider (lieu, Q1) |
| 4 | Papier et carton (PAP) | A | Art. 1, 4° (locaux administratifs) | à valider (lieu, Q1) |
| 5 | Papiers confidentiels (CON) | A | Art. 1, 4° ; confidentialité : RGPD art. 32, hors classe | à valider |
| 6 | Piles (PIL) | Hors AGW 1994 | AGW 23/09/2010, art. 2 et chap. II (reprise) ; TRAME n° 3 | régime de reprise cité ; exclusion de l'AGW 1994 : à valider |
| 7 | DASRI (B2) | B2 | Art. 1, 6° | certain (texte), saisi |
| 8 | Cytotoxiques (CYT) | B2 | Art. 1, 6° (cytostatiques) ; 18 01 08* à confirmer | certain (texte), saisi |
| 9 | Médicaments (MED) | Hors AGW 1994 | Absents de l'art. 1 ; AGW 23/09/2010 chap. VII vise les ménages ; objection B1 résiduelle (D3) | à valider (désaccord) |
| 10 | DEEE (DEEE) | Hors AGW 1994 | AGW 23/09/2010, art. 2 ; TRAME n° 3 | comme PIL : à valider |
| 11 | Résiduels (RES) | vide, puis A (« hors soins ») une fois le type B1 créé | Art. 1, 4° et 5° | à valider (Q1) |
| 12 | Chimiques de labo (CHI) | B1 | Art. 1, 5° (laboratoires) ; contaminés : B2 (6°) ; dangereux 18 01 06* | à valider (Q3) |
| 13 | Organiques de cuisine (ORG) | A | Art. 1, 4° (cuisine) ; sous-produits animaux (règl. (CE) 1069/2009) non relu | certain pour la classe ; reste à valider |
Ordre de saisie proposé (DON) : B2 (fait), puis A, puis Hors AGW 1994, enfin RES et CHI après réponse aux questions.

## 4. Melina-Type : à ajouter ou modifier (par le responsable de Melina, pas par MIHA)
1. Créer « Déchets de soins non à risque infectieux » (B1, art. 1, 5° ; 18 01 04 à confirmer), « Flux courants ».
2. Créer « Objets piquants et tranchants » (B2, art. 1, 6° ; 18 01 01 ou 18 01 03* à confirmer).
3. Selon les activités du site (questionnaire au responsable environnement, BP) : pièces anatomiques (B1, filière art. 2) ;
   déchets anatomiques, pathologiques, animaux de laboratoire (B2, 6°) ; radioactifs (exclus de B1, régime fédéral à valider) ;
   huiles et graisses de friture (AGW 23/09/2010, chap. VI) ; lampes (20 01 21*) ; amalgames dentaires (18 01 10*) ;
   bains de radiologie ; matelas (chap. X/1). Aucun avant réponse.
4. Renommer le code du DASRI « B2 » en « INF » ; libellé « Déchets de soins à risque infectieux » ; « DASRI » en mot-clé.
5. RES : libellé « Déchets résiduels hors soins » une fois le type B1 créé.
6. MED : description « sauf cytotoxiques et cytostatiques (voir CYT) ». CHI : préciser labo ou élargir (D2).
7. PIL : libellé « Piles et batteries » (TER, BP, à valider) ; accumulateurs au plomb à préciser.
8. Colonne texte « Code LER » (optionnelle) ; remplacer les descriptions de test par la base légale courte.
9. Vérifier que l'historique des versions est actif sur Melina-Type (trace des changements de classe) ; pas de liste d'historique.
10. ID 3 absent : type supprimé, à confirmer (sans effet sur MIHA).

## 5. Changements MIHA (lecture seule ; rien de plus sur Scr_EnvTdb que des textes de contrôles existants)
1. Textes en dur à corriger (texte seul) :
   - env_qualite.py l. 49 : « Type actif de Melina-Type sans « Classe réglementaire ». » (retirer « Seuls DASRI et cytotoxiques... ») ;
   - env_tdb.py l. 298 (pied) : « Classe réglementaire lue dans Melina-Type ; B2 : AGW 30/06/1994, art. 1, 6°. » ;
   - env_fiches.py l. 209 : si classe vide « Type non classé dans Melina-Type » ; si A, B1 ou hors : « Classe [x] : pas de rappel
     d'obligation affiché dans MIHA » ;
   - env_coupe.py l. 160 et env_fiches.py l. 45 : « Hors AGW 1994 (autre régime, à vérifier) » en infobulle, puce « hors » gardée ;
   - art. 3 et 4 (env_points.py l. 97, env_coupe.py l. 177, env_tdb.py l. 240) : « Art. 3 : des classes mélangées suivent les
     règles de la plus contraignante (B2 si du B2 est présent). Art. 4 : classes séparées à la collecte et au transport, sauf
     mélange géré selon l'art. 3. Application au local de dépôt : à valider. » (formulation courte à caler au codage).
2. Point mixte (si Q2 = oui) : « À examiner » devient « Information · contenants séparés à vérifier sur place » ; couleur neutre
   au lieu de gPal.Chaud (env_points.py l. 60 et 95, env_coupe.py l. 177, tuile « Pts » d'env_tdb.py l. 239-240, même contrôle).
3. Coupe : filtre « Avec flux, sans B2 » → « sans flux classé B2 » (env_coupe.py l. 74 ; largeur 180 à vérifier au codage).
4. Fiche flux : ligne « Code LER » si la colonne existe, avec « dangereux (liste 2000/532/CE) » si astérisque ; date de
   dernière modification du type (Modified) à côté de la classe.
5. Scr_EnvQualite seulement : contrôle « affectation active sur un type désactivé » (7e règle : galerie 6 × 78 à porter à 7
   lignes ou défilement, à vérifier au codage). Contrôle « classe vide » : tous les actifs, affectés en tête (tri par affectations).
6. Inchangé : classe vide comptée comme « autre flux » aux points mixtes ; décision n° 5 pour les circuits ; aucune alerte A/B1.

## 6. Questions pour Anand (réponse recommandée)
1. Classes des flux courants : lecture « type tel que nommé » (PMC, VER, PAP, CON, ORG = A), création du type B1, RES vide
   jusque-là ? **Recommandé : oui** ; pas de valeur « selon le local », pas de classe sur l'affectation pour l'instant.
2. Point de dépôt mixte : passer de « à examiner » (décision n° 7) à une information, vu l'art. 4 relu ? **Recommandé : oui**,
   sauf avis contraire du responsable environnement ; filtre « B2 et autres flux » conservé.
3. CHI (B1) et MED (Hors AGW 1994) : soumettre au responsable environnement et ne rien saisir avant ? **Recommandé : oui** ;
   la saisie dans Melina vaut alors validation (pas de colonne « Classe validée »).
4. Colonne texte « Code LER » dans Melina-Type, remplie par le responsable environnement ? **Recommandé : oui**, optionnelle.
5. Renommer le code « B2 » du DASRI en « INF » ? **Recommandé : oui**, après vérification des propositions Melina qui citent « B2 ».
6. Créer « Objets piquants et tranchants » (B2) et « Déchets de soins non à risque » (B1) ; autres types après questionnaire
   par site ? **Recommandé : oui** ; pièces anatomiques en B1 (art. 1, 5°) à confirmer ; radioactifs hors Melina pour l'instant.
7. Contrôle « classe vide » sur tous les types actifs, et nouveau contrôle « type désactivé » sur Scr_EnvQualite ?
   **Recommandé : oui aux deux.**
8. Qui saisit ClasseReg (rôle, sans nom affiché dans MIHA) ? **Recommandé : le responsable environnement** propose avec le texte
   cité, le propriétaire de Melina saisit.

## Sources
AGW du 30/06/1994 (Wallex, version au 08/04/2020) : art. 1, 4° à 6° bis, art. 2, 3, 4, 11, 14, annexe ; relu le 11/12 au soir
par outil de consultation (résumés). AGW du 23/09/2010 (reprise ; Wallex, version 2026). AGW du 05/03/2015 (tri, non relu).
Décret du 27/06/1996 ; AGW du 10/07/1997 (catalogue, non relu). Décision 2000/532/CE modifiée par 2014/955/UE. RGPD art. 32.
FAQ Idelux sur l'AGW tri (source secondaire, TER [S4]). TRAME_DECISION.md n° 3, 5, 7. Code ENV/CODE/env_*.py (lignes citées).

Résumé :
1. Accord : DASRI et cytotoxiques B2 ; type B1 manquant ; code « B2 » du DASRI à renommer ; rien de plus sur le tableau de bord.
2. Art. 4 relu sur Wallex : la séparation vise collecte et transport, sauf mélange géré en B2 (art. 3) : point mixte en information.
3. Pièces anatomiques : B1 d'après l'art. 1, 5° relu (filière art. 2), contrairement aux avis du tour 1 ; à valider.
4. Flux courants A « tels que nommés », RES vide jusqu'au type B1 ; CHI B1 et MED hors AGW soumis au responsable environnement.
5. MIHA : textes en dur corrigés (5 fichiers), point mixte neutre, Code LER sur la fiche, contrôle « type désactivé » en Qualité.
6. Huit questions à Anand, réponse recommandée « oui » pour chacune ; aucune écriture SharePoint.
