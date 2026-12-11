# P1 — Équipe B « Données et intégration » (passe 1, 11/12/2026)

## Décision éclairée
Quels indicateurs, règles d'état, fraîcheur et contrôles de qualité les trois écrans peuvent afficher sans rien inventer ; le reste est refusé.

## Observations (DONNEES.md, relevé du 11/12 vers 13 h 30)
BU = Helora - Business Units ; F = Melina-Flow actives ; T = Type ; R = Routing ; P = Propositions ; H = History.

| # | Indicateur (écran) | Formule | Valeur du 11/12 (calcul) |
|---|---|---|---|
| I1 | Sites renseignés (groupe) | nb de BU.Site distincts parmi F.BU | 1 sur 24 (CHJ) |
| I2 | Pôles renseignés (groupe) | nb de BU.Pôle distincts parmi F.BU | 1 sur 5 (PO1) |
| I3 | BU avec au moins un flux | nb distinct F.BU / CountRows(BU) | 8 / 402 = 2,0 % ; au CHJ 8 / 119 = 6,7 % |
| I4 | Affectations actives | CountRows(F) | 16 (3+2+1+4+2+2+1+1) |
| I5 | Types utilisés | nb distinct F.Type / CountRows(T actifs) | 11 / 12 ; absent : Chimiques de labo |
| I6 | Affectations par type (site, BU) | CountIf(F, Type = x) | PMC 4, Papier-carton 2, DASRI 2, 8 autres types à 1 (4+2+2+8 = 16) |
| I7 | Points de dépôt utilisés (coupe) | nb distinct F.Point | 9 (A/N00/029, N01/072, N01/063, N02/070, N03/063, N04/057, N05/025, N06/027, B/N02/015) |
| I8 | Circuits publiés / étapes | CountIf(R, Statut = « Publié ») ; CountRows(Routing-Step) | 1 / 1 étape |
| I9 | Dernier contrôle de circuit (fiche flux) | R.DateContrôle + R.Résultat | 04/12/2026 « Conforme » (CIR-CHJ-PMC-001, rév. 1) |
| I10 | Propositions en attente (groupe, BU) | CountIf(P, Statut = « En attente ») / CountRows(P) | 12 / 29 (dont 8 « point de dépôt ») |
| I11 | Âge des propositions en attente | Today() − P.Created (min, max) | 6 à 8 jours (saisies du 03 au 05/12) |
| I12 | Issue des propositions | Acceptées / Refusées / Annulées | 8 / 6 / 3 (12+8+6+3 = 29) |
| I13 | Événements tracés (fiche flux) | CountRows(H) filtré sur la BU ou le circuit | 19 au total |

## Contrôles de qualité (bandeau « À vérifier dans Melina », couleur d'alerte neutre, jamais vert)
| # | Contrôle | Formule | Valeur |
|---|---|---|---|
| Q1 | Type du flux différent du type du circuit | CountIf(F, F.Type ≠ R(F.Circuit).Type) | 12 / 16 (seules les 4 PMC concordent ; 2 DASRI, 1 cytotoxiques, 1 médicaments sur un circuit PMC) |
| Q2 | Date d'effet vide | CountIf(F, IsBlank(DateEffet)) | 14 / 16 |
| Q3 | Point recevant des types « courant » et « spécifique » | par F.Point : au moins un T.Catégorie de chaque valeur | 4 / 9 (A/N00/029, A/N03/063, A/N04/057, A/N05/025) — « à examiner », pas « incompatible » (aucune classe A/B1/B2 dans T) |
| Q4 | Appariement F.BU → BU.Title | correspondances / 8 | à mesurer (non relevé) |
| Q5 | Appariement F.Point → HEL-ISE | correspondances / 9 | à mesurer (non relevé) |
| Q6 | Liste des sites | codes Site distincts de BU | entrée « BUI… » tronquée en PO2 ; les 24 autres codes font déjà 402 (317+45+17+15+8) : à vérifier |

## Règles d'état
- **Non déployé** (gris, texte « non déployé ») : site ou pôle sans aucune ligne F. Vaut pour 23 sites et 4 pôles. Jamais « 0 % ».
- **Vide** (gris, « aucun flux renseigné ») : BU sans ligne F d'un site déployé (111 au CHJ).
- **0** : seulement un comptage réel sur un périmètre déployé (ex. 0 proposition en attente sur une BU déployée).
- **Non applicable** (« — ») : ratio dont le dénominateur est nul ou sans sens (âge sans proposition en attente, contrôle sans circuit).
- **Indisponible** : lecture en échec, aucun chiffre.

## Fraîcheur
Chaque écran : « Lu le jj/mm/aaaa hh:mm » et « Dernière modification Melina : max(Modified) de F, R, P » (non relevée, à lire au codage). Fiche flux : validité et contrôle du circuit (I9).

## Refus d'affichage
Poids, enlèvements, coûts, collecteurs, permis (aucune colonne) ; couverture « attendue » et alerte « BU de soins sans B2 » (pas de type de BU) ; classes A/B1/B2 et « conformité réglementaire » (pas de classe dans T ; « DASRI » n'est qu'un libellé) ; durée de stockage B2 24 h ; score, classement ou comparaison de sites (un seul site) ; 2,0 % seul sans « 1 site sur 24 » ; nom du demandeur des propositions (RGPD). « Circuit non révisé depuis 12 mois » : calculable, marqué « seuil interne », non déclenché (8 jours).

## Meilleure preuve
Les sommes se recoupent (16, 29, 402) ; Q1 et Q2 sortent des colonnes relevées, sans hypothèse métier.

## Hypothèses
- Le type du circuit est lisible dans R ; sinon Q1 passe par le code CIR-…-PMC-… (fragile).
- « /063 » sous N01 et sous N03 désignent deux points différents (A/N01/063 et A/N03/063).
- La colonne courant/spécifique de T est fiable.
- F, P, H restent sous 2 000 lignes ; HEL-ISE lu par LookUp sur les 9 points seulement.

## Prévision (non observée)
Avec d'autres sites, les règles d'état restent valides sans changer d'écran.

## Cas qui met la proposition en défaut
H parle de « mise en place de l'exemple PMC CHJ » et Q1 relève 12 incohérences : F peut être des **données d'exemple**. I1 à I7 présenteraient alors un test comme un déploiement : chiffre trompeur.

## Test qui tranche
1. Faire confirmer par le propriétaire de Melina si F et R sont réels ou d'exemple ; si exemple, bandeau « Données d'exemple — pas un état du déploiement ».
2. Mesurer Q4 et Q5 (appariement des recherches) : un taux < 100 % invalide I3 et I7 tels que calculés.
3. Lire max(Modified) pour fixer la date de fraîcheur.

## Limites
Calculs sur le résumé DONNEES.md, pas sur les listes brutes ; noms internes des colonnes non vérifiés ; délégation et complexité : équipe C.
