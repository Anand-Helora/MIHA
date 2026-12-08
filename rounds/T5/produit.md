# T5 — Siège produit

## 1. L'ECC appliqué
Lus : `product-lens` et `product-capability`.
- **Une tâche, une mesure.** Chaque idée part d'un travail réel (direction : voir où ça coince ; BIM : retrouver, corriger, contrôler) et d'un gain en clics.
- **Ne pas inventer la vérité produit.** Tout nombre vient d'une colonne existante ; une règle absente reste une question ouverte.
- **ICE, puis anti-objectif.** Impact × confiance ÷ effort (1 à 5), et on écrit ce qu'on ne construit pas.

**Rejeté** : « demandes en attente » (Heloise modifie HEL-ISE tout de suite). **Reporté** : TETRIS à l'accueil (liste de test sans colonne d'état).

## 2. Idées fortes (classées par ICE)

**[I1] Accueil « À traiter »** (ICE 5×5÷2 = 12,5)
- Problème : trouver les extincteurs échus demande 3 listes par bloc.
- On voit : 4 files cliquables vers leur liste filtrée : échus ; Nok ; fiches incohérentes (« Expiré? » contredit la date, date ou photo Benor manquante) ; locaux modifiés depuis 7 jours. En tête, « Mes sites » (ceux dont l'utilisateur est responsable).
- Données : Extincteurs (296, chargés en entier), `HEL-ISE.Modifié` (indexé), colonnes personnes de Liste des sites comparées à `MyProfile().Mail`.
- Power Apps : formules nommées sur `colExt`, composant `cmpFile`.
- Mesure : la liste des échus en 1 clic.
- Risque : seuil « bientôt échu » à faire valider par le SIPP ; filtre de date sur `Modifié` à tester.

**[I2] Le code est l'adresse** (ICE 4×5÷2 = 10)
- Problème : l'équipe BIM pense en codes (`CHJ/A/N00/003`), l'appli la fait cliquer.
- On voit : un champ dans chaque en-tête. « CHJ/A » ouvre le bloc, « CHJ/A/N00 » l'étage, le code complet la fiche. Résultats groupés : locaux, extincteurs, documents, projets.
- Données : Titre indexé (StartsWith délégable) ; Extincteurs et projets en collection.
- Power Apps : UDF `LireCode(texte) : TLoc`, composant `cmpOmnibox`, Data Grid.
- Mesure : un local en une saisie, au lieu de 10 clics (mesure T4).
- Risque : recherche par nom non délégable sur 57 244 locaux : limitée au bloc courant.

**[I3] La coupe du site** (ICE 5×4÷3 = 6,7)
- Problème : la navigation est une suite de listes ; rien ne montre le bâtiment.
- On voit : une coupe schématique (colonnes = blocs, rangées = étages), marqueur chaud sur les cases avec extincteur échu ou Nok. Un clic ouvre l'étage : locaux en Data Grid, vignette du dernier plan. Pour la direction : responsables du site, projets en exécution.
- Données : `colBU` ; Extincteurs par préfixe de BU ; `StartsWith(Titre; BU)` sur HEL-ISE ; Documents Indice Management (`Est_le_dernier`, `getpreview.ashx`) ; Liste des projets.
- Power Apps : composant `cmpCoupe` : galerie de Buttons transparents (`AccessibleLabel` « Bloc A, étage N00, 2 échus ») sur un SVG de l'UDF `CoupeSvg`.
- Mesure : d'un site à un local en 3 clics.
- Risque : aucune géométrie réelle, donc aucun faux plan ; ordre des étages (UDF `RangEtage`).

**[I4] Fiche local 360** (ICE 5×4÷3 = 6,7)
- Problème : fiche de 150 px, éléments derrière une icône qui bascule l'édition, extincteurs et documents ailleurs.
- On voit : panneau latéral, code en titre ; onglets Identité, Éléments (n), Sécurité (n), Documents de l'étage (n), Historique ; actions Modifier, Demander un changement (Heloise préremplie), Copier le code.
- Données : HEL-ISE ; HEL-Element (filtre V2) ; Extincteurs (BU + Local) ; DMS par BU ; Room Change Request Details.
- Power Apps : composant `cmpFicheLocal` (UDT `TLoc`), Tab list, formulaire V3 corrigé.
- Mesure : « que contient ce local ? » en 1 écran au lieu de 3 ou 4.
- Risque : lien extincteur ↔ local (Local numérique, Numéro texte) et champs de Details à vérifier.

**[I5] Contrôle de l'étage** (ICE 4×4÷3 = 5,3)
- Problème : aucun outil de contrôle de données ; les vides se découvrent au hasard.
- On voit : onglet de l'étage : barres de complétude par champ (Surface, Type de local, Type de sol, Service, Amiante, EI, EL), anomalies en Data Grid ; un clic ouvre la fiche en édition.
- Données : locaux de l'étage (moins de 2 000).
- Power Apps : UDF `Completude(table) : Table`, barres SVG par UDF.
- Mesure : taux de remplissage de l'étage avant et après, calculé.
- Risque : champs obligatoires à fixer par Anand ; un bloc entier peut dépasser 2 000.

## 3. Concept : « Relevé »
On part du bâtiment et on cote ce qui compte.
- **Accueil** : files « À traiter » et « Mes sites » ; les modules restent dans le rail du menu.
- **Navigation** : champ de code, coupe du site, fil d'Ariane = code découpé et cliquable.
- **Travail** : coupe à gauche, étage en Data Grid au centre, fiche 360 à droite, onglet Contrôle sur l'étage.
- **Signature** : le trait de cote chaud marque seulement l'attention (case échue, file non vide, champ vide) et la sélection.
- **Mouvement** : la coupe se construit étage par étage (300 ms au plus, une fois) ; à la sélection, la cote entoure la case, puis la fiche glisse ; aucune boucle.
- **Réussite** : 5 tâches chronométrées avant et après (Anand, direction).
- **Non-objectifs** : faux plans, compteurs décoratifs, colonne nouvelle sans accord, approbation Heloise.

## 4. Ce que la table 4 a bien fait
- `gCtx` et « Reprendre » : la mémoire de localisation alimente la coupe.
- Liste avec fiche latérale, sans défilement horizontal à 1366 px.
- Échéance calculée et colorée, Badge de statut des extincteurs.
