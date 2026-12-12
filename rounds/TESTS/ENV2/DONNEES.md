# Données réelles relevées le 12/12/2026 vers 08 h 45 (API REST SharePoint, lecture seule)

Site SharePoint « masterplan ». Ces données sont celles que MIHA lit. Elles servent d'oracle : recalcule les chiffres
affichés par MIHA (captures) à partir d'ici, et signale tout écart. Champs de personnes retirés.

## Comptes des listes
HEL-ISE 57 626 ; Helora - Business Units 402 ; Liste des sites 108 ; Melina-Flow 16 ; Melina-Type 12 ;
Melina-Routing 1 ; Melina-Routing-Step 1 ; Melina-Propositions 29 ; Melina-History 19 ; Melina-Exports 5.
Dernières modifications : Flow, Routing, Step, History 09/12 22 h 30 ; Propositions 11/12 12 h 36 ; Type 11/12 15 h 13 ;
BU 12/12 00 h 01.

## Melina-Type (ID;Nom;Code;Catégorie;Classe réglementaire;Actif;Ordre)
1;PMC;PMC;Flux courants;;true;2
2;Verre;VER;Flux courants;;true;5
4;Papier et carton;PAP;Flux courants;;true;3
5;Papiers confidentiels à détruire;CON;Flux spécifiques;;true;6
6;Piles et petites batteries;PIL;Flux spécifiques;;true;7
7;Déchets d'activités de soins à risque infectieux (DASRI);B2;Flux spécifiques;B2;true;4
8;Déchets cytotoxiques et cytostatiques;CYT;Flux spécifiques;B2;true;10
9;Médicaments périmés ou non utilisés;MED;Flux spécifiques;;true;8
10;Équipements électriques et électroniques;DEEE;Flux spécifiques;;true;9
11;Déchets résiduels assimilés ménagers;RES;Flux courants;;true;1
12;Produits chimiques de laboratoire;CHI;Flux spécifiques;;true;11
13;Déchets organiques de cuisine;ORG;Flux courants;;true;12

## Melina-Flow (ID;BU;Type;Point de dépôt;Circuit;Actif;Date d'effet;RoutingChecked)
Les 16 ont pour circuit « PMC – CHJ regroupement A/N02/004 » (CIR-CHJ-PMC-001, de type PMC).
1;CHJ/B/N02;PMC;CHJ/B/N02/015;true;2026-12-03;
2;CHJ/A/N02;PMC;CHJ/A/N02/070;true;2026-12-03;
7;CHJ/A/N00;PMC;CHJ/A/N00/029;true;;true
8;CHJ/A/N00;Papier et carton;CHJ/A/N00/029;true;;true
9;CHJ/A/N00;DASRI;CHJ/A/N00/029;true;;true
10;CHJ/A/N01;Verre;CHJ/A/N01/072;true;;true
11;CHJ/A/N01;Piles et petites batteries;CHJ/A/N01/063;true;;true
12;CHJ/A/N03;PMC;CHJ/A/N03/063;true;;true
13;CHJ/A/N03;Déchets résiduels assimilés ménagers;CHJ/A/N03/063;true;;true
14;CHJ/A/N03;Déchets cytotoxiques et cytostatiques;CHJ/A/N03/063;true;;true
15;CHJ/A/N03;Médicaments périmés ou non utilisés;CHJ/A/N03/063;true;;true
16;CHJ/A/N04;Papier et carton;CHJ/A/N04/057;true;;true
17;CHJ/A/N04;Équipements électriques et électroniques;CHJ/A/N04/057;true;;true
18;CHJ/A/N05;DASRI;CHJ/A/N05/025;true;;true
19;CHJ/A/N05;Déchets organiques de cuisine;CHJ/A/N05/025;true;;true
20;CHJ/A/N06;Papiers confidentiels à détruire;CHJ/A/N06/027;true;;true

## Melina-Routing (1) et Routing-Step (1)
CIR-CHJ-PMC-001, révision 1, statut Publié, actif, type de déchet PMC, valide depuis 03/12/2026, inter-site non.
Départ CHJ/A/N02/004 (HEL-ISE 574) ; enlèvement CHJ/PKG/S-2/011 (HEL-ISE 59006).
Contrôle d'intégrité du 04/12/2026 : Conforme.
Étape 10 : « Arrêt 10 – local poubelle CHJ/CU/S-1/001 » (HEL-ISE 9121), type Local poubelle.
Attention : CHJ/PKG/S-2 n'est pas une BU de Helora - Business Units (CHJ n'a pas de bloc PKG).

## Melina-Propositions (ID;Nature;Statut;BU;Code type;Local;Ancien local;Local suggéré;Saisie;Décision;Motif;Motif de refus)
Toutes « Saisi à la main », AutoAccepted false.
8;Point de dépôt;Acceptée;CHJ/A/N03;PMC;CHJ/A/N03/063;;;04/12 09:06;04/12 09:36;;
9;Point de dépôt;Acceptée;CHJ/A/N00;PAP;CHJ/A/N00/029;;;04/12 11:06;04/12 11:36;;
10;Point de dépôt;Acceptée;CHJ/A/N04;DEEE;CHJ/A/N04/057;;;04/12 13:06;04/12 13:36;;
11 à 15;Non concerné;Acceptée;(N02 CYT, N02 CHI, N04 ORG, N06 CHI, N01 CHI);;;;04/12 19:06;04/12 19:36;Ce service ne produit pas ce déchet;
16;Point de dépôt;Refusée;CHJ/A/N01;B2;CHJ/A/N01/063;;CHJ/A/N01/072;04/12 17:06;04/12 17:36;;Les DASRI doivent rester dans un local sale fermé à clé… (local 063 poubelle ouvert partagé avec le linge sale)
17;Point de dépôt;Refusée;CHJ/A/N04;CYT;CHJ/A/N04/009;;;04/12 18:06;04/12 18:36;;Local de regroupement du trajet : impossible comme point de dépôt de service.
18;Point de dépôt;Refusée;CHJ/A/N05;VER;CHJ/A/N05/004;;CHJ/A/N05/025;04/12 20:06;04/12 20:36;;Doublon… garder le 025.
19;Point de dépôt;Refusée;CHJ/A/N06;PMC;CHJ/A/N06/034;;CHJ/A/N06/027;04/12 21:06;04/12 21:36;;Utility propre : interdit pour les déchets.
20;Point de dépôt;Refusée;CHJ/A/N02;MED;CHJ/A/N02/063;;;04/12 22:06;04/12 22:36;;Les médicaments retournent à la pharmacie…
21;Point de dépôt;Refusée;CHJ/A/N00;ORG;CHJ/A/N00/029;;;04/12 23:06;04/12 23:36;;Pas de cuisine à ce niveau.
22, 23, 24;Point de dépôt;En attente;CHJ/A/N02;PAP, PIL, CON;CHJ/A/N02/063;;;05/12 13:06;;; (commentaire long : local partagé, porte ouverte, sacs dans le couloir le week-end, chariot vers 6 h, vérifier avec le cadre)
25;Point de dépôt;En attente;CHJ/A/N05;MED;CHJ/A/N05/025;;;05/12 12:06;;;
26;Point de dépôt;En attente;CHJ/A/N06;VER;CHJ/A/N06/027;;;05/12 12:06;;;
27;Non concerné;En attente;CHJ/A/N00;VER;;;;05/12 11:06;;Production occasionnelle, sans point fixe;
28;Déplacement;En attente;CHJ/A/N03;RES;CHJ/A/N03/002;CHJ/A/N03/063;;05/12 11:06;;;
29;Anomalie local/QR;En attente;CHJ/A/N05;(aucun);CHJ/A/N05/004;;;05/12 10:06;;QR d'un autre local; (commentaire « [Sans photo] » + même texte long)
30;Anomalie BU;En attente;CHJ/A/N06;(aucun);;;;05/12 10:06;;Service déménagé; (« déménagé au bloc B, 4e étage, depuis septembre »)
31, 32, 33;Point de dépôt;Annulée;CHJ/A/N04;RES;CHJ/A/N04/057;;;03/12 21:06 à 23:06;(vide);;
34, 35, 36;Point de dépôt;En attente;CHJ/A/N02;RES, PAP, VER;CHJ/A/N02/070;;;05/12 19:50;;;
Comptes : 29 ; en attente 12 ; acceptées 8 ; refusées 6 ; annulées 3 (DecidedOn vide pour les annulées).

## Melina-History (19 événements, 03/12 07:32 au 04/12 19:20)
Opération démarrée / terminée (paires), Référence rétablie (2 : CHJ/A/N02/004 regroupement ; création CHJ/PKG/S-2/011),
Circuit publié (CIR-CHJ-PMC-001 rév. 1, 03/12 07:33), Affectation créée (2 : CHJ/B/N02 + PMC, CHJ/A/N02 + PMC, 03/12 07:34),
Affectation modifiée (2 : BU 50 + PMC, 03/12 15:34 et 15:35). Dernier événement : 04/12 19:20 (opération terminée).

## HEL-ISE : points et locaux cités (ID;Code;Existe?;Nom local;Service;BU;Surface)
199;CHJ/A/N00/029;Oui;utility sale;unité soins intensifs;CHJ/A/N00;7
433;CHJ/A/N01/063;Oui;poub. + L.sale;médecine A1 cardio;CHJ/A/N01;6.5
442;CHJ/A/N01/072;Oui;utility sale;médecine A1 cardio;CHJ/A/N01;6.8
574;CHJ/A/N02/004;Oui;local poubelle (regroupement);chirurgie urologie;CHJ/A/N02;14.1
633;CHJ/A/N02/063;Oui;utility sale;chirurgie urologie;CHJ/A/N02;13.3
640;CHJ/A/N02/070;Oui;office;chirurgie urologie;CHJ/A/N02;14.2
772;CHJ/A/N03/002;Oui;local poubelle;médecine interne;CHJ/A/N03;12
833;CHJ/A/N03/063;Oui;utility sale;médecine interne;CHJ/A/N03;13.3
979;CHJ/A/N04/009;Oui;poubelle;médecine générale;CHJ/A/N04;7.2
1027;CHJ/A/N04/057;**Non**;utility sale;chirurgie orthopédique;CHJ/A/N04;10.4
1174;CHJ/A/N05/004;Oui;local poubelle;zone de transit;CHJ/A/N05;14.5
1195;CHJ/A/N05/025;Oui;local 25 (Utility Sale);zone de transit;CHJ/A/N05;18.7
1397;CHJ/A/N06/027;Oui;utility salle;maternité;CHJ/A/N06;18.8
1404;CHJ/A/N06/034;Oui;utility propre;maternité;CHJ/A/N06;18.7
4385;CHJ/B/N02/015;Oui;office;pneumologie;CHJ/B/N02;12.3
9121;CHJ/CU/S-1/001;Oui;local poubelle;zone technique;CHJ/CU/S-1;107.6
59006;CHJ/PKG/S-2/011;Oui;Compacteur 1;(vide);CHJ/PKG/S-2;(vide)

## HEL-ISE : fiches par étage (total ; dont Existe = Non)
Chaque étage a des fiches numérotées 001 à 200 ; les numéros hauts sont des fiches vides « NA » avec Existe = Non.
CHJ/A/N00 201 ; Non 133 (068 à 200, toutes « NA »).
CHJ/A/N01 200 ; Non 124 (077 à 079 ascenseurs, 080 à 200 « NA »).
CHJ/A/N02 200 ; Non 117 (084 à 200 « NA »).
CHJ/A/N03 200 ; Non 122 (079 à 200 « NA »).
CHJ/A/N04 200 ; Non 167 (034 à 075 de vrais locaux : chambres 405 à 417, SDB, gaines, escalier, toilette,
**057 utility sale**, 063 réserve lingerie, 070 poste infirmières ; puis 076 à 200 « NA »).
CHJ/A/N05 200 ; Non 120 (012 escalier ; 082 à 200 « NA »).
CHJ/A/N06 200 ; Non 119 (082 « NA », 083 rack data, 084 à 200 « NA »).
CHJ/B/N02 200 ; Non 125 (076 à 200 « NA »).
CHJ/CU/S-1 200 ; Non 179. CHJ/PKG/S-2 1 fiche (011).

## Helora - Business Units (402) : BU par pôle et site (bloc/étage)
PO1 CHJ (119) : A/N00 à A/N08, A/S-1 à S-3 ; AdG/N00 à N02, S-1, S-2 ; Add/N00, N01, S-1, S-2 ; B/N00 à N08, S-1 à S-3 ;
C/N00 à N03, S-1 ; CH/N00 à N03, S-1 ; CR/N00 à N02, S-1 ; CU/N00, N01, S-1, S-2 ; D/N00 à N04, S-1, S-2 ;
E/N00 à N04, S-1 ; EBT/N00, N01, S-1 à S-3 ; EC/N00, N01, S-1, S-2 ; EG/N00, S-1 ; F/N00, S-1 à S-3 ;
G/N00 à N06, S-1 à S-3 ; H/N00 à N03, S-1 à S-3 ; M/S-3 ; N/N00, N01, N01b, N02, N02b, N03, N04, S-1, S-2 ; NA/NA ;
P/S-1 ; S/N00 ; T/N00, N01, S-1 à S-3 ; TOUS/TOUS ; V/N00, N01, S-1 ; ZL/S-2. (Pas de bloc PKG.)
PO1 CHL 36 (dont A/TOI, A/TOUS, B/TOUS, C/TOUS, D/TOI, D/TOUS, PKG/EXT, TOUS/N00, TOUS/TOUS, NA/NA) ;
PO1 CHN 47 (dont 8 TOUS/…, NA/NA) ; PO1 CHT 9 ; PO1 CHW 22 ; PO1 CON 20 ; PO1 HDN 4 ; PO1 KEN 60 ;
PO2 BUI 12 ; PO2 CHA 15 ; PO2 ECA 4 ; PO2 NDF 4 ; PO2 RAM 4 ; PO2 VIS 6 ;
PO3 CAN 4 ; PO3 ENF 2 ; PO3 MAL 2 ; PO3 MAU 4 ; PO3 MDJ 3 ; PO3 NIV 2 ;
PO4 ESP 10 ; PO4 PIT 5 ; PO5 PER 2 ; PO5 REG 6. Total : 24 sites, 402 BU.

## Liste des sites (108) : points utiles
- Titres en double : « CHA » (ID 20 Les Chartriers, Mons, PO2 ; ID 24 La Charmille, Pont-à-Celles, PO2) ;
  « CHT » (ID 3 Tubize, PO1 ; ID 110 centre de prélèvement Tubize, PO7) ; « CPQUA » ×4, « CPQUI » ×2, « CPGHI » ×2.
- MAU n'existe pas comme titre : la crèche Le Nid Colas a le titre « NID » (ID 28, code CRE-7170-001_MAU, PO3).
- CHJ : ID 1, « CHU HELORA - Hôpital de La Louvière - Site Jolimont », Actif, PO1.
- Statuts : surtout Actif ; Inactif : ERQ, BOU, CHP, PRO ; Stand By : CSF.
- Pôles : PO1 hôpitaux, PO2 seniors, PO3 enfance, PO4 santé mentale et assuétudes, PO5 administration, PO6 dispensaires,
  PO7 prélèvements et laboratoires, HEL groupe.
