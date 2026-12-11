# P1 — Équipe C : développement Power Apps canevas et UX (passe 1, 11/12/2026)

Décision : disposition et faisabilité des trois écrans Environnement de MIHA. [O] observé ou calculé, [P] prévision à prouver au codage.

## Principes communs
- Gabarit MIHA [O] : 1366×768, en-tête 56 px, rail 56 px à gauche, zone principale 986 px, panneau droit 324 px (#15272A). En-tête et rail = composants (1 point chacun).
- Aucune galerie imbriquée : une grille étage × flux serait à 25 points par contrôle. Elle est dessinée en SVG dans un seul contrôle Image (1 point), comme la coupe actuelle. Les zones cliquables restent dans une galerie simple.
- Sources [O : volumes] : les listes Melina-* sont petites (12, 16, 1, 1, 29, 19 lignes). `ClearCollect` une fois à l'entrée Environnement, plus « Rafraîchir ». Garde-fou [P] : si `CountRows(col)` atteint la limite de lignes de l'application, on affiche « liste tronquée » et pas un chiffre. Business Units : filtre délégable `field_2 = gSite` sur la coupe ; pour le groupe (402 lignes, proche de la limite par défaut de 500), on collecte par pôle avec 5 filtres délégables `field_1 = "POx"`. HEL-ISE (57 626 lignes) n'est jamais collectée : la coupe utilise `Point.Value` de la recherche Flow ; seule la fiche flux fait un `LookUp('HEL-ISE'; ID = locPointId)` (un enregistrement, égalité sur l'ID, délégable [P]).
- Chaque écran affiche l'heure de lecture et la dernière modification Melina.
- Lecture seule : aucun formulaire de modification, aucun `Patch`, `SubmitForm`, `Remove*`, `Update*` ni `Collect` vers une source Melina. Contrôle : recherche de ces mots dans les YAML Env avant chaque version. Limite : seuls les droits SharePoint en lecture garantiraient l'absence d'écriture.

## Écran 1 — Tableau de bord groupe (`Scr_EnvGroupe`)
- Zone haute : 5 tuiles (un composant « Tuile » = 1 point chacun) : « Sites renseignés : 1 sur 24 », « Étages avec affectation : 8 sur 402 », « Affectations actives : 16 », « Propositions en attente : 12, la plus ancienne du 03/12 », « Circuits publiés : 1, contrôle du 04/12 conforme ».
- Tuile grise « Couverture attendue : non calculable, type de BU absent ».
- Galerie des 24 sites par pôle (une ligne : site, étages, étages renseignés, « non renseigné » en gris) → ouvre la coupe.
- Panneau droit : galerie « À vérifier dans Melina » (ex. « 16 affectations sur le circuit PMC, dont DASRI et cytotoxiques »), présenté comme qualité de donnée.
- Complexité [P] : 2 + 6 textes + 6 tuiles + galerie sites 6 + 5×5 + galerie alertes 6 + 3×5 + 4 = environ 80 / 300.

## Écran 2 — Coupe du site, vue environnement (`Scr_EnvCoupe`)
- Coupe commune (SVG dans une Image, zones cliquables des blocs, étages du bloc à droite) ; calque SVG : l'état B2 de chaque étage.
- Filtre en haut de la coupe : contrôle segmenté (composant) « Tous · Sans DASRI · Non renseignés ».
- Ligne d'étage du panneau : code, nombre de flux, marqueur d'état, chevron → fiche BU.
- Complexité [P] : 2 + 3 + Image 1 + galerie blocs 6 + 1×5 + filtre 1 + galerie étages 6 + 5×5 + légende 6 + carte d'identité ~15 = environ 70 / 300.

## Écran 3 — Fiche BU + fiche flux (`Scr_EnvFiche`, un écran, panneau droit = flux)
- Gauche : identité de la BU (pôle, site, bloc, étage, 6 libellés). Galerie des 12 types Melina-Type, avec pour chaque type « affecté » (point de dépôt) ou « non affecté ». On n'écrit jamais « attendu », faute de type de BU.
- Galerie des propositions de la BU : statut, motif, date, sans nom de demandeur (RGPD).
- Panneau droit (flux choisi) : type, code, catégorie, classe « non renseignée dans Melina-Type », point, circuit, révision, statut, validité, dernier contrôle, date d'effet (« non renseignée » si vide), bouton « Ouvrir dans Melina ».
- Complexité [P] : 2 + 8 + galerie types 6 + 4×5 + galerie propositions 6 + 4×5 + panneau 16 = environ 80 / 300.

## Parcours « étages sans flux B2 »
[O] Melina n'a pas de classe : seul le type DASRI porte le code B2, alors que les cytotoxiques sont B2 en droit wallon (avis du conseiller). L'écran dit donc « sans DASRI (code B2 Melina) », avec une note.
Trois états, jamais deux :
- avec DASRI ;
- renseigné sans DASRI ;
- non renseigné.

Sinon 394 étages vides passeraient pour « sans B2 ».

Calcul pour le CHJ [O] :
- avec DASRI : A/N00 et A/N05 ;
- renseignés sans DASRI : A/N01, N02, N03 (cytotoxiques), N04, N06 et B/N02 ;
- non renseignés : 111 étages.

Parcours : rail Environnement (1) → pôle (2) → site (3) → filtre « Sans DASRI » (4), et la liste s'affiche. Raccourci : sur le tableau de bord, la colonne « sans DASRI » d'un site ouvre la coupe déjà filtrée (2 clics).

## « Pas de donnée » et bouton Melina
- Gris de texte #8FA3A5 [O, calculé] : 6,66:1 sur #0E1B1D, 5,86:1 sur #15272A, 5,30:1 au survol #1B2F32. On écarte #5E7C7F pour du texte (3,91:1). Il reste admis pour les bordures (≥ 3:1).
- Sans la couleur :
  - fond hachuré en diagonale ;
  - tiret long « — » et mot « non renseigné » ;
  - jamais « 0 ».
- Les autres états :
  - DASRI : pastille pleine et texte ;
  - sans DASRI : cercle vide et texte.
- Bouton secondaire `.b2` avec une icône « lien externe ». Libellé accessible : « Ouvrir ce flux dans Melina, nouvel onglet ».
- `Launch(gMelinaUrl; {ecran: "Flux"; flux: locFlux.ID; bu: locBU.Title}; LaunchTarget.New)`.
- Si Melina ne lit pas `Param()`, le bouton devient « Ouvrir Melina » sans paramètres. Pas de doublon d'édition dans MIHA.

## Meilleure preuve
[O] Volumes Melina très petits, un seul accès à HEL-ISE par ID, contrastes calculés, 70 à 80 points par écran sans galerie imbriquée, 3 états du CHJ tirés de DONNEES.md.

## Hypothèses
`Point.Value` de Flow donne le code du point ; `LookUp` par ID sur HEL-ISE délégable ; Melina lit `Param()` ; Title des BU = codes d'étage de la coupe.

## Cas qui met la proposition en défaut
La coupe commune pèse déjà près de 300 dans le code réel ; ou Melina ignore `Param()` (le conseiller refait la recherche) ; ou les flux dépassent 2 000 lignes au déploiement.

## Test qui tranche
Au codage, créer `Scr_EnvCoupe` avec collections et calque ; relever le vérificateur (départ 0/0/0/9/0, aucune hausse) et la complexité ; tester `Launch` vers Melina avec `flux=<ID>` ; comparer les Title des BU aux codes de la coupe.

## Limites
- Pas d'accès à Studio ni à SharePoint : la délégation (C4) et la complexité (C5) restent des prévisions.
- Application Melina non vue. Sans type de BU ni classe, aucune couverture attendue (voulu).
