# T13 — Données relevées (9 décembre 2026, 6 h, lecture seule)

## Éléments (HEL-Element, 124 lignes)
- Lien au local : colonne texte « Numéro du local GMAO » (Num_x00e9_rodulocalGMAO) = code complet du local, ex. `CHJ/A/N00/001`.
- Locaux qui ont des éléments : CHJ/D/N01/042 (34), CHJ/D/N01/002 (26), CHJ/D/N01/005 (22), CHJ/D/N01/037 (16), CHJ/D/N01/041 (15), CHJ/G/S-1/023 (5), CHJ/A/N00/001 (4), CHJ/EBT/S-1/022 (1), CHJ/CH/N02/017 (1). Tous les autres locaux : aucun élément.
- Colonnes : Titre (code de l'élément, ex. ROB001, EVI002, Lum001) ; Photo (azea, image : JSON avec serverRelativeUrl d'un jpeg dans SiteAssets) ; Préfixe GMAO (are, ex. ROB, LUM, Ch-bur) ; Discipline (texte : Mobilier Mobile 61, Electrique 31, Hydraulique 21, Menuiserie 5, Mobilier fixe 5, Signalisation 1) ; Type Element (texte : Chaise de bureau 16, Luminaire 60 60 15, Détecteur incendie 6, Bac à papier 6, Poubelle 6, Radiateur 5, Armoire haute 5, Vanne thermostatique 5, Interrupteur 4, Store opaque 4…) ; Marque ; Fournisseur ; Référence ; Longitude, Latitude, Altitude (texte) ; BIM (recherche vers HEL-Element-Type) ; Fiche BIM (URL) ; Data_Sheet (recherche BIM-DataSheet) ; Garantie (recherche BIM-Garanties) ; C_Entretien (recherche BIM-Entretien) ; Projet (recherche Liste des projets) ; pièces jointes.
- Remplissage : Marque, Fournisseur, Référence, Fiche BIM souvent vides ; Photo présente sur les lignes vues.
- HEL-Element-Type (70) : Titre, Discipline (choix), OmniClass, Uniformat, IFC, CCTB, Préfixe GMAO, Revit Family, Revit Family Type, Autocad Bloc Name, Dernier Prix Connu (nombre), Unité, Surface Lavable (nombre), Service Entretien (oui/non).
- BIM-DataSheet (2), BIM-Entretien (2 : Firme, numéro de contrat, Description, Début, Fin), BIM-Garanties (2 : Firme, Référence, description, Date de début, Date de fin).
- Bibliothèque HEL-ELEMENT-FILES (130 fichiers PDF) : noms « CHJ_G_S-1_023_Lum001.pdf » (local + élément) et « Listing Equipements CHJ_A_N00_001.pdf » (listing d'un local) ; colonne Type Element (recherche HEL-Element-Type).

## Influences externes
- HEL-ISE_Influences_Externes (34) : Titre « CHJ/N00/001 - AA », Local (recherche HEL-ISE), CodeInfluence (code famille, ex. AA), InfluenceSelectionnee (recherche vers REF_Influences_Externes_RGIE_COMPLETE, affiche TexteAffiché).
- Seuls CHJ/A/N00/001 et 002 ont des influences (17 familles chacun, toutes à la valeur normale).
- Référentiel (68 valeurs, 17 familles) : CodeFamille, LibelléFamille, CodeComplet, LibelléCourt, Conditions (note), Exemples, TexteAffiché, EstValeurNormale, Domaine (Environnement, Contraintes, Biologique, Électrique, Humain, Sécurité, Exploitation, Bâtiment), OrdreAffichage, références RGIE.
- Défaut actuel (capture d'Anand) : la carte de la fiche, deux colonnes de 160 px, coupe les libellés (« AE1 · Grande dimensi… », « AM1 · Absence d'effet… »).

## Recherche « CHN reva »
- HEL-ISE : 57 244 locaux ; colonnes indexées : Titre, Bloc, Item_ID, Créé, Modifié. Un filtre sur Service ou Nom local, ou `startswith(Title,'CHN/')` (7 200 locaux), dépasse le seuil de 5 000 : refusé par SharePoint.
- « reva » = service « SP revalidation » (55 locaux, tous à CHN/F/N01). Le mot n'est pas au début du libellé : une recherche « commence par » ne le trouve pas.
- Locaux avec étage connu (402 BU) : 53 943 ; seuls CHJ, CHN, CHL, KEN, CHT ont des locaux.
- Paires (étage, service) : 490 ; paires (étage, nom de local) : 5 562. Par site, valeurs distinctes : CHJ 104 services et 1 991 noms ; CHN 38 et 664 ; CHL 45 et 566 ; KEN 34 et 130 ; CHT 1 et 273.
- 39 services distincts à CHN, dont des variantes d'écriture : « Imagerie/radiologie » et « Imagerie/Radio », « Administration/Accueil » et « Admninistration/accueil », « Bloc op/stérili » et « Bloc op/Sterili », « Services technique » et « Services Techniques ».

## Grand écran
- L'appli est dessinée en 1 366 × 768 et ne s'agrandit pas (capture d'Anand en 1 920 × 1 080 : grandes marges à droite et en bas).
