# P2 — Équipe B sur A (11/12/2026)

## Vérification des chiffres
Tous les chiffres de A sont exacts au regard de DONNEES.md (1 / 24, 8 / 119, 12 et 8 propositions, 12 / 16, 14 / 16, contrôle du 04/12, 3 étages B2, 3 points mixtes). Les critiques portent sur l'affichage.

## Critiques
**1. Même fait, deux statuts (critique).**
- Visé : écran 2, « flux B2 sur circuit non B2 : R ».
- Réfutation : l'écran 1 classe le même 12 / 16 en « à corriger dans Melina ». Le type du circuit n'est pas une colonne (il est déduit du titre), et l'historique parle d'« exemple PMC CHJ ».
- Effet : une alerte réglementaire sur une donnée d'essai.
- Contrôle : un seul statut, « qualité des données », jusqu'à confirmation.

**2. Pastille « A » sans fondement (majeure).**
- Visé : écran 2, classe la plus sensible par étage.
- Réfutation : 5 étages sur 8 (A/N01, N02, N04, N06, B/N02) sortiraient en « A », alors que la table indique « en zone de soins : AD » et que l'usage dominant est vide partout.
- Effet : une fausse assurance.
- Contrôle : afficher « non classé » en gris si la classe dépend du lieu et que l'usage est vide ; ajouter ces 5 étages au jeu de cas vides.

**3. « Conforme » hérité (majeure).**
- Visé : fiche flux, résultat du contrôle du circuit.
- Réfutation : les fiches DASRI (2) et cytotoxiques (1) afficheraient « Contrôle 04/12 : Conforme », qui est le contrôle du circuit PMC. La meilleure preuve de A parle à tort d'un « circuit B2 Conforme ».
- Effet : un risque B2 présenté comme contrôlé.
- Contrôle : si le type du flux diffère du type du circuit, afficher « contrôle non applicable à ce type » ; tester sur les 12 fiches concernées.

**4. Compteur « Flux B2 : 3 » sans source (majeure).**
- Visé : écran 1, bloc 4.
- Réfutation : aucune classe dans Melina-Type, donc la table serait codée en dur dans l'application. De plus, « 3 » vaut aujourd'hui à la fois en étages et en affectations ; les deux divergeront dès qu'un étage aura deux flux B2.
- Effet : un chiffre de direction fondé sur une règle non validée, avec une unité ambiguë.
- Contrôle : libellé « 3 étages, classe proposée non validée » ; à terme, une colonne Classe dans Melina-Type.

**5. Hypothèse contredite (majeure).**
- Visé : « les 16 Flow ne sont pas qu'un jeu d'essai ».
- Réfutation : l'historique (« exemple ») et les 12 incohérences sur 16 ; A ne propose aucun test pour lever le doute.
- Effet : un essai présenté comme un déploiement.
- Contrôle : confirmation par le propriétaire de Melina ; d'ici là, bandeau « données possiblement d'exemple » sur les trois écrans.

## Accord
L'objection de A sur les étages mixtes appuie la critique 2. Porter la classe au niveau du point de dépôt est faisable : chacune des 16 affectations a un point.
