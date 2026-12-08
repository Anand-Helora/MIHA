# Inventaire SharePoint (site masterplan, lu le 8 décembre 2026, 20 h 55, lecture seule)

## Listes utiles au module Locaux
- HEL-ISE (57 244 locaux). Colonnes (nom affiché > nom interne > type) :
  Titre>Title>Text(indexée) ; Pôle>field_1 ; Site>field_2 ; Bloc>field_3(indexée) ; Etage>field_4 ; Numéro>field_5 ; Code>field_6 ;
  Existe?>field_7 (texte) ; Nom local>field_8 ; Service>field_9 ; Nom du Département>field_10 ; BU>field_11 ; Surface>field_12 (nombre) ;
  Périmètre>field_13 (nombre) ; Item_ID>field_14 (nombre, indexée) ; QR_Code (image) ; Project_Info (recherche vers Liste des projets :
  Project_ID, NumFM, Description, Projet Par) ; Extraction (oui/non) ; Nom_GE ; Pulsion (oui/non) ; Nom_GP ; Hauteur Sous plafond (nombre) ;
  Type de Sol (choix : Linoleum, Vinyl, Carrelage, Tapis, Bois, Béton, Moquette…) ; Type de local (choix : Ascenseur, Couloir, Hall, Bureau,
  Chambre, Réserve, Sanitaire, Salle de soin, Office, Vestiaire…) ; Degré de protection incendie (30/60/90/120) ; Degré de protection
  électrique (G0/G1/G2) ; Amiante (Oui/Non) ; Titre_HAP ; NbLit (nombre) ; NbFaut (nombre) ; Code_Site (recherche, Numero Site) ;
  Produit Dangereux? ; RX? ; Contrôlé? ; Surveillé? ; Climatisé? (Oui/Non) ; Nombre de personnes? (nombre).
- HEL-ISE_Influences_Externes (34) : Titre ; Local (recherche vers HEL-ISE, + Item_ID) ; CodeInfluence (texte, indexée) ;
  InfluenceSelectionnee (recherche vers REF_Influences_Externes_RGIE_COMPLETE : CodeFamille, CodeComplet, LibelléCourt, Domaine, OrdreAffichage).
- REF_Influences_Externes_RGIE_COMPLETE (68) : Title ; CodeFamille field_1 ; LibelléFamille field_2 ; CodeComplet field_3 ; LibelléCourt field_4 ;
  Conditions field_5 (note) ; Exemples field_6 ; TexteAffiché field_7 ; EstValeurNormale field_8 (Oui/Non) ; Domaine field_9 ;
  OrdreAffichage field_10 ; Ref_RGIE_Livre1 field_11 ; Ref_RGIE_Complementaire field_12 ; Ref_RGIE_5_2 field_13 ; Ref_RGIE_5_3 field_14 ; SectionsRGIE field_15.
- Heloise - Room Change Request (24) : Item_ID>Title ; Date field_2 (texte) ; Emetteur field_3 ; Raison field_4 ; Numéro de raison field_5 ; Site field_6.
  Utilisée par V2 (circuit Heloise : changement de nom ou de service de locaux, PDF, mail).
- Heloise - Room Change Request Details (14) : Id>Title ; ID_Request field_1 ; Room_Number field_2 ; Room_Name field_3 ; Service_Name field_4 ;
  Room_Projete field_5 ; Service_Projeté field_6 ; Site field_7. Utilisée par V2.
- NoraH - Real Estate change Inventory (bibliothèque, 6 fichiers) : sauvegardes PDF du circuit Heloise (V2).
- PRISME (bibliothèque, 294 documents) : Nom, Titre, Type_de_Doc (recherche, trigramme), Disc_Type (recherche : Discipline, Technique,
  trigrammes), BU (recherche vers Helora - Business Units : Title SITE/BLOC/ETAGE, Pôle, Site, Bloc, Etage), Numéro_de_projet, Phase
  (recherche, BIM_Phase), Indice (texte), Description de l'indice, Date de l'indice (date), Numero de local, Est le dernier (Oui/Non).
- Helora - Documents Indice Management (348) et Helora - Document Management System (344) : registre documentaire (BU, phase, type, discipline, indices).
- Liste des projets (135) : Project_ID, NumFM, Description, Statut, Site, équipes, dates, montants, Budget, Projet Par.
- Liste des sites (108), Liste des pôles (8), Helora - Business Units (402) : déjà utilisées.
- HEL-Element (124), HEL-Element-Type (70), BIM-DataSheet, BIM-Entretien, BIM-Garanties : éléments (module Éléments, plus tard).
- Constats : la liste « Remarques Entretien » n'est pas sur le site masterplan (source à part, module Entretien).
- TETRIS (6 037) : interdit d'écriture d'essai. OLD (52 963), HEL-Rooms-CHJ (19 952) : anciennes.

## Détails relevés (20 h 58)
- HEL-ISE : historique des versions activé, 50 versions majeures gardées (chaque modification est déjà tracée par SharePoint).
- REF_Influences_Externes_RGIE_COMPLETE : 17 familles RGIE (AA température, AD eau, AE corps solides, AF corrosifs, AG chocs, AH vibrations,
  AK flore, AL faune, AM courants vagabonds, AN rayonnement solaire, BA compétence des personnes, BB état du corps, BC contact terre,
  BD évacuation, BE matières, CA matériaux, CB structure), domaines Environnement, Contraintes, Biologique, Électrique, Humain, Sécurité,
  Exploitation, Bâtiment ; valeurs 1 à 8 ; EstValeurNormale = Oui pour AA4, AA5, AD1, AE1, AF1, AG1, AH1, AK1, AL1, AM1, AN1, BA1, BB1,
  BC1, BD1, BE1, CA1, CB1 (AA1 frigorifique = Non). TexteAffiché : « Famille → Valeur (code) ».
- HEL-ISE_Influences_Externes : 34 lignes, seulement CHJ/A/N00/001 et CHJ/A/N00/002, 17 familles chacun, toutes à la valeur normale.
  Titre « CHJ/N00/001 - AA » (sans le bloc), CodeInfluence = code famille, Local = recherche HEL-ISE (Title complet).
- PRISME (294 documents : CHJ 204, CHN 46, CHL 27, CHT 8, HDN 4, 5 sans BU). Disc_Type (Title) : ARC-PAR 143, ARC-SER 49, EL-DI 88, SEC-EVA 7,
  ENV-DEC 2. Type_de_Doc : « Plan d'implantation » presque partout. Phase (Title) : EXP. Est le dernier : Oui sur 288.
  Plan d'architecture d'un étage = BU.Title = « CHJ/A/N00 » et Disc_Type = ARC-PAR (ou ARC-SER) et Est le dernier = Oui : un PDF par étage,
  ex. « PO1-PEXP-CHJ-A-N00-PLA-ARC-PAR-1004_Ind B_2014-04-22_Modification du cartouche + transformation en PDF-.pdf » (indice B).
  Tous les étages du bloc A de Jolimont (S-3 à N08) ont leur ARC-PAR. Fichiers PDF : vignette possible par la colonne Thumbnail du connecteur.

## Remplissage de HEL-ISE (échantillon de 1 028 locaux : CHJ/A/N00, CHJ/A/N01, CHJ/B/N02, KEN/A/N00, CHN/A/N01, BUI/A/N00 ; 21 h 20)
- **Existe? (field_7) est un texte « Oui » / « Non »** (719 Non, 309 Oui). La fiche actuelle fait `If(l.'Existe?', "Existe", "Marqué inexistant")` : un texte n'est jamais vrai, d'où « Marqué inexistant » partout. **Bogue.**
- Nom local et Service : 690 sur 1 028 remplis, dont 394 « NA » (locaux sans nom ni service). Code (field_6) : « NA » 395 fois, sinon « CHJ/A/00/001/0 ».
- Surface 295, Périmètre 268, Hauteur sous plafond 30 (2,9 ou 2,7 m), Degré incendie 76 (surtout 60), Type de sol 7, Type de local 4, Degré électrique 4, Amiante 3,
  Produit dangereux, RX, Contrôlé, Surveillé, Climatisé : 2 chacun ; Nombre de personnes 1 ; NbLit et NbFaut 30 (tous à 0) ; Titre_HAP 27 (« 1A00L001 ») ;
  Code_Site 27 ; Project_Info 32 (31 vers le projet 134) ; Extraction vrai 38, Pulsion vrai 9, Nom_GE / Nom_GP 10 (« 07.1 », « 07.3 ») ;
  Nom du Département : 0 ; QR_Code : présent partout (image).
- Conséquence : « toutes les informations » = beaucoup de champs vides ; il faut les montrer sans noyer la fiche (groupes, « à compléter » discret).

## Circuit Heloise de V2 (lu à 21 h 22)
- Room Change Request : 24 demandes (0002 à 0024), émetteur Anand.RECKEM@helora.be, Date en texte (« 4 avril 2024 » ou « 08/12/2026 »), Raison
  (« NoraH - Mise à jour », « Assistants sociaux au château », « EXTENSION (nouvelles) SOP 2020 »), Numéro de raison « BIM-000029 » (dossier de la
  Liste des projets), Site « CHJ » ou vide. Les demandes 0023 et 0024 datent du 8 décembre 2026.
- Details : 14 lignes seulement (demandes 0002 à 0005, 0011, 0020) : Room_Number « CHJ/B/N00/069 », ancien nom et service, nom et service projetés.
  Les demandes depuis 0012 n'ont plus de détail : le circuit de V2 n'écrit plus ses lignes de détail (à signaler, sans y toucher).
- Le circuit de V2 = la « modification d'utilisation » (changer le nom et le service d'un ou plusieurs locaux, avec une raison et un dossier).
