# ENV — Données relevées (11/12/2026 ~13 h 30, API REST, lecture seule)

## Business Units (« Helora - Business Units », 402)
- ATTENTION : une BU = un ÉTAGE d'un bloc (Title SITE/BLOC/ETAGE, ex. CHJ/A/N00), pas un service de soins.
  Champs : Pôle (field_1), Site (field_2), Bloc (field_3), Etage (field_4), totaux MIHA_* (flux de nuit).
- Par pôle / site : PO1 CHJ 119, KEN 60, CHN 47, CHL 36, CHW 22, CON 20, CHT 9, HDN 4 ; PO2 CHA 15, BUI 12, VIS 6,
  ECA 4, NDF 4, RAM 4 ; PO3 CAN 4, MAU 4, MDJ 3, ENF 2, MAL 2, NIV 2 ; PO4 ESP 10, PIT 5 ; PO5 REG 6, PER 2. (24 sites)

## Melina-Type (12, tous actifs)
PMC (PMC, courant) ; Verre (VER, courant) ; Papier et carton (PAP, courant) ; Papiers confidentiels (CON, spécifique) ;
Piles (PIL, spécifique) ; DASRI (B2, spécifique) ; Cytotoxiques (CYT, spécifique) ; Médicaments (MED, spécifique) ;
DEEE (spécifique) ; Résiduels assimilés ménagers (RES, courant) ; Chimiques de labo (CHI, spécifique) ; Organiques de cuisine (ORG, courant).
Libellés complets (REST 11/12) : Papiers confidentiels à détruire ; Piles et petites batteries ; Déchets d'activités de soins à
risque infectieux (DASRI) ; Déchets cytotoxiques et cytostatiques ; Médicaments périmés ou non utilisés ; Équipements électriques
et électroniques ; Déchets résiduels assimilés ménagers ; Produits chimiques de laboratoire ; Déchets organiques de cuisine.
Pas de colonne « classe réglementaire ».

## Melina-Flow (16 affectations actives, 8 BU, toutes au CHJ)
CHJ/A/N00 : PMC, Papier-carton, DASRI → point CHJ/A/N00/029 ; CHJ/A/N01 : Verre → /072, Piles → /063 ;
CHJ/A/N02 : PMC → /070 ; CHJ/A/N03 : PMC, Résiduels, Cytotoxiques, Médicaments → /063 ; CHJ/A/N04 : Papier-carton, DEEE → /057 ;
CHJ/A/N05 : DASRI, Organiques → /025 ; CHJ/A/N06 : Papiers confidentiels → /027 ; CHJ/B/N02 : PMC → CHJ/B/N02/015.
Les 16 pointent toutes vers le circuit « PMC – CHJ regroupement A/N02/004 », y compris DASRI, cytotoxiques… (incohérence
de type : données d'exemple ou à corriger dans Melina). Dates d'effet : 2026-12-03 sur 2 lignes, vides ailleurs.

## Melina-Routing (1) et Routing-Step (1)
CIR-CHJ-PMC-001, révision 1, « Publié », valide depuis 03/12/2026, départ CHJ/A/N02/004, enlèvement CHJ/PKG/S-2/011,
contrôle de conformité 04/12/2026 « Conforme ». Étape 10 : local poubelle CHJ/CU/S-1/001.

## Melina-Propositions (29, saisies du 03 au 05/12/2026, BU CHJ/A/N00 à N06)
En attente 12 (Point de dépôt 8, Non concerné 1, Déplacement 1, Anomalie local/QR 1, Anomalie BU 1) ; Acceptées 8 ;
Refusées 6 ; Annulées 3.

## Melina-History (19 événements) — opérations OP-2026120x (mise en place de l'exemple PMC CHJ, contrôles).

## Rien sur : poids, enlèvements, coûts, collecteurs, permis, type de BU.

## Relevé complémentaire (11/12/2026 ~13 h 55)
- Melina-Routing a une colonne « Type de déchet » : le seul circuit est de type PMC → 12 affectations sur 16 ont un type
  différent de leur circuit (contrôle Q1 calculable).
- Les 16 affectations ont toutes BU, type, point de dépôt et circuit renseignés ; 9 points de dépôt distincts (ID HEL-ISE
  4385, 640, 199, 442, 433, 833, 1027, 1195, 1397).
- Dernière modification : Flow, Type, Routing, Routing-Step, History le 09/12/2026 22 h 30 ; Propositions le 11/12/2026
  12 h 36 (comptes inchangés : 12 en attente, 8 acceptées, 6 refusées, 3 annulées).
- En attente par étage : A/N02 6, A/N05 2, A/N06 2, A/N00 1, A/N03 1.
