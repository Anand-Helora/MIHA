# P2 — Équipe C sur la proposition B (11/12/2026)

## Critique 1 — Cinq états gris impossibles à distinguer à l'écran (majeure)
- **Affirmation visée** : les règles d'état de B (non déployé, vide, 0, non applicable, indisponible).
- **Cas qui la réfute** : sur la coupe (étages d'environ 34 px), « non déployé » et « vide » ont le même gris ; « — » et « indisponible » n'ont pas de signe propre. Sans la couleur, rien ne les sépare (C7).
- **Effet** : un étage non lu passe pour un étage vide.
- **Contrôle** : quatre signes au plus, chacun avec son texte.
  - « Non déployé » : une fois, en bandeau de site.
  - « Aucun flux renseigné » : hachures et texte.
  - « — » : non applicable.
  - « Indisponible » : bandeau d'écran avec « Réessayer », jamais dans une cellule.
- **Test** : coupe CHJ en niveaux de gris, lue par un tiers.

## Critique 2 — Un pourcentage trompeur sur le tableau de bord (critique)
- **Affirmation visée** : I3 « 8 / 402 = 2,0 % », I1, I2 et I4 à I7 affichés comme un état du déploiement.
- **Cas qui la réfute** : celui de B : History parle d'un exemple et Q1 relève 12 incohérences sur 16 ; la direction lit « 2 % » malgré « 1 site sur 24 ».
- **Effet** : chiffre trompeur (C2).
- **Contrôle** :
  - Aucun pourcentage au niveau du groupe : seulement « 8 étages sur 402 ».
  - Bandeau « Données d'exemple » sur les trois écrans tant que le propriétaire de Melina n'a pas confirmé les données.

## Critique 3 — Bandeau qualité surchargé pour la direction (majeure)
- **Affirmation visée** : les six contrôles Q1 à Q6 dans un bandeau « À vérifier dans Melina ».
- **Cas qui la réfute** : Q4 à Q6 sont des contrôles d'intégration (Q4, Q5 non mesurés) ; en 1366×768, six lignes plus les tuiles repoussent les propositions hors de l'écran.
- **Effet** : la direction ne voit plus « quoi faire » (critère 2).
- **Contrôle** :
  - Le tableau de bord montre une ligne : « 12 affectations à vérifier dans Melina », qui ouvre la liste.
  - Q4 à Q6 vont dans un journal d'administration, ou sont vérifiés une fois au codage.

## Critique 4 — Q1 repose sur une donnée non vérifiée (majeure)
- **Affirmation visée** : Q1 « F.Type ≠ R(F.Circuit).Type », avec un repli par le code « CIR-…-PMC-… ».
- **Cas qui la réfute** : sans colonne Type dans R, le repli lit un texte libre ; un circuit multi-flux ou nommé autrement crée de fausses incohérences.
- **Effet** : une alerte inventée (C1).
- **Contrôle** : vérifier au codage la colonne Type de R. Si elle n'existe pas, Q1 n'est pas affiché : on refuse le repli.

## Critique 5 — Calculs qui ne passent pas par SharePoint (mineure aujourd'hui)
- **Affirmation visée** : I1 et I2 (BU.Site distincts parmi F.BU), I3 (CountRows(BU)), Q6 (sites distincts de BU).
- **Cas qui la réfute** : `Distinct`, `CountRows` et la jointure F → BU ne sont pas délégables sur SharePoint : justes seulement sur une collection complète. 402 BU frôlent la limite de 500 lignes ; au-delà, nombre tronqué sans avertissement.
- **Effet** : faux dénominateur, sans alerte.
- **Contrôle** :
  - Collecter les BU pôle par pôle (filtres délégables), avec un garde-fou « liste tronquée » si une collection atteint la limite.
  - Prendre les 24 sites dans la Liste des sites déjà utilisée par MIHA, pas dans Distinct(BU). Le code tronqué « BUI… » de Q6 le confirme.
