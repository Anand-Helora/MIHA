# TR-B, tour 1 — Membre « hygiène hospitalière et logistique déchets terrain » (11/12/2026)

Question : les 12 types de Melina-Type sont-ils le bon découpage pour le terrain (points de dépôt, circuits, collecteurs) ?
Statuts : **R** = règle (texte cité) ; **BP** = bonne pratique ; **AV** = à valider (responsable environnement ou Anand).
Base : DONNEES_TR3.md (REST 11/12, 18 h 40), cadrage ENV (P1, P2, TRAME_DECISION), sources [S1] à [S5] en fin.
Données Melina de test ; aucune écriture SharePoint ; ce qui suit est proposé, Anand décide.

## 1. Avis général
Le catalogue couvre bien les flux « visibles » d'un étage (sacs, conteneurs) mais il mélange trois logiques : la fraction
de tri (PMC, verre, papier), la classe AGW 1994 (DASRI, cytotoxiques) et la filière de reprise (piles, DEEE). Deux défauts
gênent le terrain et MIHA : (a) un type, « Déchets résiduels assimilés ménagers » (RES), change de classe selon le lieu
(A hors soins, B1 en soins : art. 1, 4° et 5° [S1]) ; une seule valeur ClasseReg par type est donc fausse pour RES ;
(b) des flux de soins courants n'ont pas de type (piquants, B1). Le découpage est bon à condition de le compléter et
d'appliquer la règle **un type = une classe = un contenant = une filière**.

## 2. Constats sur les données (relevé du 11/12)
1. WasteCode « B2 » pour le DASRI : un code de type égal à une valeur de classe. Les cytotoxiques sont aussi B2 (art. 1, 6°
   [S1]) : « code B2 » laisse croire que seul le DASRI est B2 (erreur déjà relevée en P2, A sur C, point 2).
2. Les autres codes sont des abréviations internes (PMC, VER, PAP...) ; aucun code de la liste européenne des déchets (LED).
3. ID 3 absent (type supprimé ? à vérifier). Ordre et MotsCles : valeurs non relevées ce soir. Descriptions de test.
4. ClasseReg remplie pour 2 types sur 12 (DASRI, cytotoxiques = B2).

## 3. Types manquants pour le terrain (propositions, toutes AV)
| # | Type proposé | Code LED [S3] | Classe [S1] | Pourquoi sur le terrain |
|---|---|---|---|---|
| T1 | Objets piquants et tranchants | 18 01 01 / 18 01 03* | B2 (art. 1, 6°, « contondants ») | Contenant rigide imposé (annexe, point 1) : autre contenant, autre point (chariot, salle de soins) |
| T2 | Déchets de soins non à risque (B1) | 18 01 04 | B1 (art. 1, 5°) | Sépare le RES de soins du RES hôtelier : RES devient A, B1 a son type |
| T3 | Pièces anatomiques | 18 01 02 | à lire : art. 1, 5° et 6 bis, art. 2, 3° (inhumation ou crématorium) | Bloc opératoire, maternité : filière propre, pas un « déchet » au sens courant |
| T4 | Déchets radioactifs (décroissance) | hors LED usuelle | exclus de B1 (art. 1, 5°) ; régime fédéral (AFCN) AV | Médecine nucléaire : local de décroissance ; question de périmètre Melina |
| T5 | Huiles et graisses alimentaires | 20 01 25 | A (cuisine, art. 1, 4°) | Cuisine centrale : bidons, collecteur distinct des biodéchets |
| T6 | Lampes et tubes fluorescents | 20 01 21* | hors AGW 1994 | Services techniques ; souvent collecte séparée des autres DEEE (AV) |
| T7 | Amalgames dentaires ; bains de radiologie | 18 01 10* ; 09 01 01*, 09 01 04* | hors AGW 1994 | Seulement si l'activité existe encore (dentisterie, développement argentique) : question |
Hors périmètre proposé (AV) : encombrants, métaux, bois, chantier, films plastiques (fraction sèche possible [S4]), toners.
T1 et T2 sont prioritaires (présents sur chaque étage de soins) ; T3 à T7 dépendent des activités par site.

## 4. Doublons, recoupements et libellés
1. **DASRI / cytotoxiques** : même classe B2, mais à garder séparés (contenant marqué « cytotoxique », LED 18 01 08* distinct
   de 18 01 03*) ; même collecteur agréé B2 possible (art. 11 [S1]) : AV.
2. **Médicaments / cytotoxiques** : 18 01 09 contre 18 01 08* [S3]. Un médicament cytotoxique périmé va dans CYT.
   Règle à écrire dans la description de MED : « sauf cytotoxiques et cytostatiques ».
3. **Papier / papiers confidentiels** : pas un doublon (destruction sécurisée, contenant fermé) ; BP.
4. **Piles / DEEE** : piles retirées des appareils quand c'est possible ; accumulateurs au plomb (16 06 01*) hors « petites
   batteries » : libellé à élargir en « Piles et batteries » (AV).
5. **Chimiques de labo** : le nom limite au labo ; or des produits chimiques sortent aussi de l'entretien, de la pharmacie et
   des services techniques. Proposition : « Produits chimiques dangereux » (18 01 06* / 18 01 07), labo en mot-clé (AV).
6. **DASRI** est un terme du droit français ; en Wallonie, le texte dit « classe B2 » [S1]. Proposition de libellé :
   « Déchets de soins à risque infectieux (B2) », code INF au lieu de B2, « DASRI » gardé en mot-clé.
7. **RES** : si T2 est créé, libellé « Déchets résiduels hors soins (A) » ; sinon ClasseReg de RES reste vide (AV).

## 5. Catégories, ordre, mots-clés
- Catégories : garder deux valeurs, mais ClasseReg porte le réglementaire ; la catégorie sert au tri d'affichage. Classer T1
  et T2 en « Flux courants » sur un étage de soins ? Proposition : « Flux courants » = présents sur presque tous les étages
  (RES, PMC, PAP, B1, piquants, DASRI) ; « Flux spécifiques » = présents selon l'activité. Donc DASRI passerait en courant
  pour un hôpital : AV (cela change la lecture « courant / spécifique » du contrôle Q3 de P1_B).
- Ordre proposé (BP, sens du geste de tri : du plus dangereux au plus banal, pour les fiches) : piquants, DASRI, cytotoxiques,
  pièces anatomiques, médicaments, chimiques, B1, RES, PMC, papier, confidentiels, verre, organiques, huiles, piles, DEEE,
  lampes. Alternative : ordre alphabétique (plus simple, aucune hiérarchie implicite). Question n° 5.
- Mots-clés (BP, vocabulaire de terrain, pour la recherche dans Melina) : piquants « aiguille, lancette, bistouri, collecteur
  jaune » (couleur : usage local, aucune couleur dans le texte [S1], AV) ; B2 « isolement, sang, poche » ; CYT « chimiothérapie,
  perfusion cytostatique » ; B1 « compresse, gant, lange » (18 01 04 cite langes et vêtements jetables [S3]) ; ORG « restes
  de repas » ; CON « dossier patient, RGPD ». Les mots-clés ne doivent jamais servir à déduire une classe dans MIHA.

## 6. Quels types ne doivent jamais partager... quoi ?
Point essentiel pour le terrain : un **point de dépôt** de Melina est un local d'étage (office, utility sale) ; selon la règle
métier d'Anand, chaque BU a son propre local de dépôt. Un même local reçoit normalement plusieurs **contenants**. Le texte
[S1] impose la séparation des classes « à la collecte et au transport » (art. 4) et traite le mélange par la classe la plus
contraignante (art. 3) ; je n'y ai trouvé aucune interdiction de placer un contenant B2 fermé dans le même local qu'un sac
PMC. Conséquence : l'alerte actuelle « B2 et autres flux au même point » se déclencherait sur presque toutes les unités de
soins (bruit). Proposition : la ramener à une **information**, sauf avis contraire du responsable environnement (question 1).
Ce qui ne doit jamais être partagé :
1. **Même contenant** : un B2 (DASRI, cytotoxiques, piquants) avec un non-B2 : R (art. 3 et 4 [S1]) ; non visible dans Melina.
2. **Même circuit** (Melina-Routing) : un type B2 avec un type d'une autre classe : R (art. 4, transport séparé).
3. **Même collecteur** : B2 seulement chez un collecteur agréé B2 (art. 11, AVIS_CONSEILLER) ; Melina n'a pas de collecteur.
4. **Local de stockage B2** (regroupement, pas l'office d'étage) : 24 h au plus, local étanche (annexe, point 2 [S1]) ; la
   portée de l'annexe (installations ou hôpital) reste à confirmer (TRAME_DECISION, contrôle distinct).
5. BP (pas de texte trouvé) : chimiques avec d'autres flux (incompatibilités) ; piles en vrac avec DEEE abîmés (incendie) ;
   papiers confidentiels dans un contenant ouvert ; pièces anatomiques et radioactifs : locaux dédiés (AV).

## 7. Ce que MIHA doit montrer une fois ClasseReg renseignée (sans alourdir Scr_EnvTdb)
Tout va dans l'écran Qualité, les fiches et la coupe existants ; aucun contrôle ajouté au tableau de bord (114 sur 121).
1. Contrôle « classe vide » (existant) : passe à 0 quand les 12 types sont classés ; « Hors AGW 1994 » affiché tel quel
   (« autre régime, à valider »), jamais comme « non classé ».
2. **Flux B2 sur un circuit dont le type n'est pas de la même classe** : statut R (art. 4) **seulement** quand la classe des
   deux types vient de ClasseReg et que les données sont confirmées réelles ; sinon « qualité des données » (décision n° 5).
3. Point de dépôt avec B2 et autres flux : information (« contenants séparés à vérifier sur place »), pas une alerte, si la
   question 1 est tranchée en ce sens.
4. Incohérence de catalogue : WasteCode égal à une classe (« B2 ») ; type B2 rangé dans une catégorie inattendue ; type
   actif jamais affecté (aujourd'hui CHI) : information, pas une anomalie.
5. Fiche flux B2 : rappel des obligations (contenant rigide pour piquants, 24 h, collecteur agréé, preuves 5 ans) marqué
   « à vérifier hors MIHA », jamais « conforme ».
6. Pas de « type manquant » par étage tant que le type de BU n'existe pas (TR-A) : un étage sans piquants n'est pas une alerte.

## 8. Propositions (numérotées)
P1. Créer T1 « Objets piquants et tranchants » (B2) et T2 « Déchets de soins non à risque » (B1) dans Melina-Type (Anand).
P2. Restreindre RES à la classe A (libellé « hors soins ») une fois T2 créé ; une classe par type, sans exception.
P3. Remplacer le code « B2 » du DASRI par un code de type (INF) ; ajouter une colonne « Code LED » (texte) à Melina-Type.
P4. Libellés : « Déchets de soins à risque infectieux (B2) » ; « Piles et batteries » ; « Produits chimiques dangereux ».
P5. Descriptions de MED et CYT : la frontière cytotoxique / autre médicament écrite noir sur blanc.
P6. T3 à T7 : questionnaire par site au responsable environnement avant toute création (activité présente ou non).
P7. MIHA : alerte de circuit (R, art. 4) plutôt qu'alerte de point de dépôt ; point mixte en information.

## 9. Questions pour Anand (et le responsable environnement)
1. Un office d'étage qui reçoit un contenant B2 fermé et des sacs PMC/RES : situation normale ou à signaler ?
2. Créer T1 (piquants) comme type, ou le traiter comme conditionnement du type B2 infectieux ?
3. Créer T2 (B1) et réduire RES à la classe A ? Sinon, quelle valeur ClasseReg pour RES ?
4. Pièces anatomiques et déchets radioactifs : dans Melina ou hors périmètre ?
5. Ordre d'affichage : par risque ou alphabétique ? DASRI en « Flux courants » ou « spécifiques » ?
6. Collecteurs : Melina aura-t-elle une donnée collecteur (agrément B2) ? Sans elle, le point 3 du § 6 reste invisible.

## Sources
[S1] AGW du 30/06/1994 relatif aux déchets d'activités hospitalières et de soins de santé, Wallex, version au 08/04/2020 :
art. 1 (4°, 5°, 6°, 6 bis), 2, 3, 4, annexe points 1 et 2 — https://wallex.wallonie.be/eli/arrete/1994/06/30/1111111111/2020/04/08
[S2] Art. 11 et 14 du même AGW : repris de AVIS_CONSEILLER.md (non relus ce soir).
[S3] Liste européenne des déchets (décision 2000/532/CE), dénominations, codes 18 01, 20 01, 16 06, 09 01 :
https://environnement.public.lu/dam-assets/documents/offall_a_ressourcen/codes-déchets/denominationsliste-led-2.pdf
[S4] FAQ AGW tri du 05/03/2015 (Idelux) : B1 géré comme déchet ménager, PMC hors chambres d'isolement triable, B2 exclu :
https://www.idelux.be/sites/default/files/2022-12/faq-arrete-tri-05032015.pdf
[S5] Tri obligatoire des biodéchets en Wallonie depuis le 01/01/2024 (UCM ; texte légal exact non cité par la page, AV) :
https://www.ucm.be/actualites/tri-obligatoire-des-biodechets
Non vérifié ce soir : régime AFCN des déchets radioactifs ; obligations de reprise piles et DEEE ; couleurs de contenants.
