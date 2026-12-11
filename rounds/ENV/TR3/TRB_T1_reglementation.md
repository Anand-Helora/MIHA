# TR-B, tour 1 — Membre « réglementation environnementale wallonne » (11/12/2026)

Base : CONSIGNE.md, DONNEES_TR3.md (relevé REST 18 h 40), DONNEES.md, P1_A_metier.md, P2_A_sur_C.md, TRAME_DECISION.md,
AVIS_CONSEILLER.md. Cadrage déjà fait (non refait) : DASRI et cytotoxiques = B2 ; table proposée, non validée.

## 1. Textes lus ce soir (sources)
- **AGW du 30/06/1994** relatif aux déchets d'activités hospitalières et de soins de santé (MB 03/09/1994), version
  consolidée Wallex en vigueur au 08/04/2020. Modifié par AGW du 04/07/2002, du 03/06/2010, du 13/07/2017 et du 03/04/2020
  (Wallex). Le 13/07/2017 touche art. 1, 9°, art. 2, 2° d) (déchets rendus assimilables à la classe A), art. 14 à 16 et
  l'annexe point 4 ; le 03/04/2020 touche l'art. 19 (transitoire). Aucune modification ne change les définitions A/B1/B2.
  - Art. 1, 3° : champ (hôpitaux, hôpitaux psychiatriques, maisons de soins psychiatriques, maisons de repos et de soins, laboratoires, dispensaires, cabinets, soins à domicile ; résumé).
  - Art. 1, 4° : **A** = déchets hôteliers produits hors zones d'hospitalisation et de soins, déchets de cuisine,
    déchets des services administratifs.
  - Art. 1, 5° : **B1** = déchets d'activités hospitalières qui ne sont ni A ni B2 (unités de soins, consultations,
    services médico-techniques, laboratoires), **à l'exception des déchets radioactifs**.
  - Art. 1, 6° : **B2** = infectieux de patients isolés, déchets de laboratoire contaminés, sang et dérivés
    potentiellement contaminés, piquants/tranchants, cytostatiques et déchets de traitement cytostatique, déchets
    anatomiques, pathologiques, animaux de laboratoire (litières, excréments). Art. 1, 6° bis : parties anatomiques.
  - Art. 2 : A et B1 peuvent suivre les règles des déchets ménagers ; B2 : installation autorisée, collecteur agréé,
    ou traitement rendant le déchet assimilable à A ; parties anatomiques : inhumation ou crématorium.
    (Résumé de lecture : formulation exacte de l'art. 2 **à relire** avant affichage.)
  - Art. 3 : mélange = règles de la classe la plus contraignante ; Art. 4 : classes séparées à la collecte et au transport.
  - Art. 11 (agrément collecteur B2), art. 14 (preuves B2 gardées 5 ans), annexe points 1 et 2 (conditionnement B2,
    stockage 24 h en local étanche ; application à l'hôpital « à confirmer », cf. TRAME_DECISION, contrôle distinct).
- **AGW du 23/09/2010** instaurant une obligation de reprise de certains déchets (Wallex, version 2026, dernière
  modification AGW du 16/07/2026) : art. 2 vise notamment piles et accumulateurs (chap. II) et DEEE ; chap. VII
  (art. 73 à 78) médicaments périmés ou non utilisés : reprise **par le pharmacien auprès du consommateur** (art. 75),
  code 20 01 32 (art. 73) — vise les ménages, pas l'hôpital (lecture de ce soir). Chap. VI : huiles et graisses de
  friture usagées. Chap. X/1 : matelas usagés (inséré par AGW du 08/07/2021).
- **AGW du 05/03/2015** instaurant une obligation de tri de certains déchets (MB 16/03/2015) : vise tout producteur
  (entreprise ou organisme public) au-delà de seuils par fraction. Fractions et seuils **non relus sur Wallex : à valider**.
- **Décret du 27/06/1996** relatif aux déchets (art. 1, 1° de l'AGW 1994) et **AGW du 10/07/1997** établissant un
  catalogue des déchets (titre vérifié). Codes du chapitre 18 01 de la liste européenne (décision 2000/532/CE), lus sur
  source secondaire, **à confirmer dans le catalogue wallon** : 18 01 01 piquants ; 18 01 02 parties du corps ;
  18 01 03* infectieux ; 18 01 04 non infectieux ; 18 01 06* produits chimiques dangereux ; 18 01 07 autres chimiques ;
  18 01 08* médicaments cytotoxiques et cytostatiques ; 18 01 09 autres médicaments ; 18 01 10* amalgames dentaires.
- **Déchets radioactifs** : exclus de B1 (art. 1, 5°). Régime fédéral (AFCN, AR du 20/07/2001, RGPRI) **non relu : à valider**.
- **Papiers confidentiels** : aucun régime « déchet » propre trouvé ; obligation de sécurité RGPD (règlement (UE)
  2016/679, art. 32). Ce n'est pas une classe de déchet.

## 2. Proposition de ClasseReg pour les 12 types de Melina-Type
Statut de chaque ligne : « proposé », jusqu'à validation par Anand et le responsable environnement.

| ID | Type (code) | ClasseReg proposée | Justification et source | Sûreté |
|---|---|---|---|---|
| 1 | PMC (PMC) | A | Déchets hôteliers/administratifs, art. 1, 4°. Produits en unité de soins, ils seraient B1 (art. 1, 5°). | à valider (lieu) |
| 2 | Verre (VER) | A | Idem PMC, art. 1, 4°. Verre médical (flacons) en soins : B1 ; souillé de sang ou piquant : B2 (art. 1, 6°). | à valider (lieu) |
| 4 | Papier et carton (PAP) | A | Services administratifs et emballages, art. 1, 4°. | à valider (lieu) |
| 5 | Papiers confidentiels (CON) | A | Services administratifs, art. 1, 4°. Confidentialité : RGPD art. 32, hors classe. | à valider |
| 6 | Piles (PIL) | Hors AGW 1994 | Obligation de reprise, AGW 23/09/2010, art. 2 et chap. II. | sûr (texte) |
| 7 | DASRI (code « B2 ») | B2 | Art. 1, 6°. Déjà dans Melina. | sûr (texte) |
| 8 | Cytotoxiques (CYT) | B2 | Art. 1, 6° (cytostatiques) ; 18 01 08* pour les médicaments. Déjà dans Melina. | sûr (texte) |
| 9 | Médicaments (MED) | Hors AGW 1994 | Absents de l'art. 1 ; 18 01 09 (non dangereux) ; AGW 23/09/2010 chap. VII vise les ménages. Les médicaments cytostatiques vont en CYT (B2). | à valider |
| 10 | DEEE (DEEE) | Hors AGW 1994 | Obligation de reprise, AGW 23/09/2010, art. 2 (directive 2012/19/UE). | sûr (texte) |
| 11 | Résiduels assimilés ménagers (RES) | A | Art. 1, 4°. Le « tout-venant » d'une unité de soins est B1 (art. 1, 5°) : voir type B1 manquant. | à valider (lieu) |
| 12 | Chimiques de labo (CHI) | B1 | Laboratoires, art. 1, 5° ; B2 si contaminés (art. 1, 6°). En plus : déchet dangereux 18 01 06* (décret 27/06/1996). | à valider |
| 13 | Organiques de cuisine (ORG) | A | Déchets de cuisine, art. 1, 4°. Sous-produits animaux (règlement (CE) 1069/2009) : article exact non relu, à valider. | sûr pour A |

Remarques :
- Le code Melina du DASRI est « B2 », identique à la classe : risque de confusion code / classe. Proposition 4.
- La liste de choix ClasseReg n'a pas de valeur « dépend du lieu ». Pour 5 types (PMC, VER, PAP, CON, RES), A est la
  lecture du type « tel qu'il est nommé » ; un même type posé dans une unité de soins relève en droit de B1.
- Aucun type n'est B1 aujourd'hui : MIHA ne peut donc montrer aucun flux B1 (constat, pas une alerte).

## 3. Types manquants ou mal découpés (au regard des textes)
1. **B1 non représenté** : aucun type « déchets de soins non à risque » (art. 1, 5° ; 18 01 04 : pansements, langes,
   gants non souillés de sang…). C'est le flux principal d'une unité de soins.
2. **DASRI trop large** : l'art. 1, 6° regroupe des sous-flux à filières ou contenants distincts : piquants/tranchants
   (18 01 01 ou 18 01 03*), sang et dérivés, déchets de laboratoire contaminés. Découpage à décider (question 3).
3. **Parties anatomiques** (art. 1, 6° bis) : filière propre (inhumation ou crématorium, art. 2). Absentes du catalogue.
4. **Déchets pathologiques et animaux de laboratoire** (art. 1, 6°) : à prévoir si le pôle 7 (Prélèvements -
   Laboratoire) ou un site en produit (à confirmer).
5. **Déchets radioactifs** (exclus de B1, art. 1, 5°) : type « Hors AGW 1994 » à prévoir si médecine nucléaire ou
   laboratoire (régime fédéral, à valider).
6. **Médicaments** : préciser dans la description que les cytostatiques vont en CYT ; sinon le même déchet serait
   « Hors AGW » ou B2 selon le conteneur.
7. **Chimiques** : un seul type mêle dangereux (18 01 06*) et non dangereux (18 01 07) ; à séparer ou à préciser.
8. **Amalgames dentaires** (18 01 10*) : seulement si un dispensaire a une activité dentaire (à confirmer).
9. **Huiles et graisses de friture** (AGW 23/09/2010, chap. VI) et **matelas** (chap. X/1) : flux hors AGW 1994
   possibles en cuisine et en hospitalisation ; application aux détenteurs professionnels **à valider**.

## 4. Propositions (numérotées)
1. Valeurs ClasseReg du tableau 2, saisies dans Melina par son responsable après validation (MIHA n'écrit pas).
2. MIHA affiche la classe telle que lue dans ClasseReg, avec l'article (B2 : art. 1, 6° ; A : art. 1, 4° ; B1 :
   art. 1, 5°) et « Hors AGW 1994 » sans article ; « non classé » en gris si vide (contrôle qualité existant).
3. Ajouter à Melina-Type au moins un type B1 « Déchets de soins non à risque infectieux » (proposition 1 de la section 3).
4. Changer le code du DASRI (par ex. « DAS ») pour ne plus confondre code et classe (décision Anand).
5. Mettre dans la colonne Description de chaque type sa base légale courte (texte, article), au lieu des mentions
   « [TEST pire cas] » ; MIHA peut la reprendre sur la fiche flux sans nouveau contrôle sur Scr_EnvTdb.
6. Pour « Hors AGW 1994 », ne pas en faire une 5e classe : MIHA n'affiche pas d'obligations B2 et renvoie au régime
   cité dans la description (reprise, déchets dangereux).
7. Rien sur le tableau de bord (114 contrôles) : ces informations vivent sur les fiches flux et dans le volet qualité.

## 5. Questions pour Anand (numérotées)
1. Valides-tu la lecture « type tel que nommé » (PMC, verre, papier, confidentiels, résiduels = A), sachant qu'en unité
   de soins le droit les range en B1 ? Sinon : classe portée par le point de dépôt (objection P1_A, P2_B).
2. Le responsable environnement d'Helora confirme-t-il B1 pour les chimiques de labo et « Hors AGW » pour les médicaments ?
3. Faut-il découper le DASRI (piquants, sang, labo contaminé) et créer « Parties anatomiques » ?
4. Des sites ont-ils de la médecine nucléaire, un labo animalier, une activité dentaire (types 4, 5, 8 de la section 3) ?
5. Accord pour renommer le code « B2 » du DASRI ?

## 6. Limites
Wallex non téléchargeable depuis ce poste (proxy) : lecture via outil de consultation web, textes résumés, non copiés
mot à mot. Non relus : AGW 05/03/2015 (fractions), catalogue wallon (codes), régime radioactif, sous-produits animaux.
