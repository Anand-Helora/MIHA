# Relevé REST du 11/12/2026 vers 18 h 40 (lecture seule)

## Melina-Type : colonnes
Title (Nom du déchet, texte) ; WasteCode (Code du déchet) ; Category (Choix : Flux courants, Flux spécifiques) ;
Description (note) ; Active (oui/non) ; MotsCles ; Ordre ; **ClasseReg (« Classe réglementaire », Choix : A, B1, B2,
Hors AGW 1994)**.

## Melina-Type : lignes (ID | nom | code | catégorie | ClasseReg)
1 | PMC | PMC | Flux courants | (vide)
2 | Verre | VER | Flux courants | (vide)
4 | Papier et carton | PAP | Flux courants | (vide)
5 | Papiers confidentiels à détruire | CON | Flux spécifiques | (vide)
6 | Piles et petites batteries | PIL | Flux spécifiques | (vide)
7 | Déchets d'activités de soins à risque infectieux (DASRI) | B2 | Flux spécifiques | B2
8 | Déchets cytotoxiques et cytostatiques | CYT | Flux spécifiques | B2
9 | Médicaments périmés ou non utilisés | MED | Flux spécifiques | (vide)
10 | Équipements électriques et électroniques | DEEE | Flux spécifiques | (vide)
11 | Déchets résiduels assimilés ménagers | RES | Flux courants | (vide)
12 | Produits chimiques de laboratoire | CHI | Flux spécifiques | (vide)
13 | Déchets organiques de cuisine | ORG | Flux courants | (vide)
Descriptions : la plupart portent « [TEST pire cas] à supprimer » (données de test).

## Helora - Business Units : colonnes visibles hors colonnes de base
Pôle, Site, Bloc, Etage (texte) ; totaux MIHA (Locaux existants, Surface renseignée, Locaux avec surface, Champs
renseignés, Champs applicables, Amiante Oui/renseigné, Produits dangereux Oui/renseigné, RX Oui/renseigné, Locaux RF,
Totaux calculés le). **Aucune colonne de type, d'usage ou de service.** Une BU = un étage d'un bloc (Title SITE/BLOC/ETAGE).

## Liste des pôles (Title | Nom | Description)
PO1 Pôle 1 Pôle hospitalier ; PO2 Pôle 2 Pôle Seniors ; PO3 Pôle 3 Pôle Enfance ; PO4 Pôle 4 Pôle Assuétudes ;
PO5 Pôle 5 Pôle Intendance ; HEL HELORA Réseau Hospitalier ; PO6 Pôle 6 Pôle Dispensaire ;
PO7 Pôle 7 Pôle Prélèvements - Laboratoire.

## Ce que MIHA affiche déjà
- Tableau de bord : « couverture attendue, poids, coûts, permis : non calculable » (pas de type de BU).
- Classe B2 : lue dans ClasseReg ; « avec un flux B2 » = affectation d'un type dont ClasseReg = B2.
- Contrôle qualité « classe vide » : types affectés sans ClasseReg.
- Points de dépôt mixtes (B2 et autres) : note « AGW art. 3 et 4, interprétation à valider ».
