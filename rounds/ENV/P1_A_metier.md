# P1 — Équipe A : métier environnement et réglementation wallonne (lecture direction)

Décision éclairée : contenu des trois écrans, vu par le conseiller en environnement et la direction. Statuts : **R** = règle (texte cité), **BP** = bonne pratique, **AD** = à définir. Vide = gris « Pas de donnée », jamais 0. Aucun nom de personne.

## Texte vérifié (Wallex, AGW 30/06/1994, version en vigueur au 08/04/2020)
Art. 1, 4° à 6° : A = hors zones de soins, cuisine, administratif ; B1 = soins, autres que A et B2 ; B2 = infectieux d'isolement, labo contaminé, sang, contondants, cytostatiques, anatomiques, pathologiques. Art. 3 : un mélange contenant du B2 suit les règles B2. Art. 4 : classes séparées à la collecte et au transport. Art. 11 : agrément du collecteur B2. Art. 14 : preuves gardées 5 ans. Annexe, point 2 : stockage B2 de 24 h maximum, local étanche à accès restreint. Médicaments absents du texte.

## Les deux absences
**Type de BU.** Une BU est un étage, souvent mixte (soins + bureaux). Pas de « couverture attendue » : on affiche le **déploiement brut**, libellé comme tel. Proposition AD : une colonne « usage dominant » (soins / médico-technique / administratif / technique / mixte) saisie par le conseiller, d'abord pour les 8 étages du CHJ. Tant qu'elle est vide, l'alerte « étage de soins sans B2 » reste grise.

**Classe réglementaire.** Table de correspondance à valider ligne par ligne par le conseiller (proposition, AD) :

| Type Melina | Classe proposée | Base |
|---|---|---|
| DASRI | B2 | art. 1, 6° |
| Cytotoxiques | B2 | art. 1, 6° (cytostatiques) |
| Résiduels assimilés ménagers | A hors zone de soins, B1 en zone de soins | art. 1, 4° et 5° — dépend du lieu, donc AD |
| PMC, Verre, Papier-carton, Papiers confidentiels, Organiques | A (hors zone de soins) | art. 1, 4° ; en zone de soins AD |
| Chimiques de labo | B1, ou B2 si contamination microbienne | art. 1, 5° et 6° — AD |
| Médicaments, Piles, DEEE | Hors AGW 1994 (autre régime) | AD, ne pas afficher de classe |

Affichage : la classe porte toujours sa mention « proposée, non validée » jusqu'à validation.

## Écran 1 — Tableau de bord groupe
1. **Fraîcheur** : max(Modified) de chaque liste Melina. R interne MIHA.
2. **Sites renseignés** : sites distincts ayant ≥ 1 Flow actif / 24 sites de la liste BU → « 1 site renseigné sur 24 ». Les 23 autres en gris. Pas de carte en vert.
3. **Déploiement par site** : étages avec ≥ 1 Flow actif / étages BU du site. CHJ : 8 / 119. BP (indicateur d'avancement, pas de conformité).
4. **Flux B2 identifiés** : étages ayant un Flow de type classé B2 (table). Observé : 3 (A/N00, A/N03, A/N05). R pour la classe (art. 1, 6°), AD pour la table.
5. **Points à traiter** : propositions « En attente » par catégorie, avec âge = aujourd'hui − Created (12, dont 8 « Point de dépôt »). BP.
6. **Qualité des données Melina** : affectations dont le type du circuit diffère du type du flux. Observé : 12 sur 16 (les 4 PMC sont cohérentes). Libellé « à corriger dans Melina », jamais « non conforme ». Si Routing n'a pas de colonne type, AD.
7. **Circuits** : nombre publiés, date du dernier contrôle et résultat (1, contrôlé le 04/12/2026, « Conforme »). BP.
Exclus : tonnages, coûts, classements (aucune donnée).

## Écran 2 — Coupe du site (environnement)
Une ligne par bloc / étage (champs Bloc, Etage).
1. **Pastille par étage** : classe la plus sensible parmi ses flux (B2 > B1 > A > hors AGW > non classé), sinon gris. R (classes), AD (table).
2. **Nombre de flux actifs** par étage, gris si 0 Flow.
3. **Alertes**, chacune avec son statut :
   - B2 au même point de dépôt qu'une autre classe : A/N00/029 (DASRI avec PMC, papier), A/N03/063 (cytotoxiques avec PMC, résiduels, médicaments), A/N05/025 (DASRI avec organiques). Art. 3 et 4 cités, mais leur application au point de dépôt est une interprétation : AD jusqu'à l'avis du conseiller.
   - Flux B2 rattaché à un circuit non B2 : R pour la séparation au transport (art. 4) ; observé sur DASRI et cytotoxiques.
   - Local B2 (24 h, étanche, accès restreint) : aucune donnée de local → gris, « annexe point 2, non vérifiable ».
   - Circuit non révisé depuis 12 mois : BP, seuil interne affiché comme tel.
   - Étage de soins sans B2 : AD (type de BU absent).
4. **Propositions en attente** par étage (nombre, âge maximal).

## Écran 3 — Fiche BU et fiche flux
**Fiche BU** : identité (pôle, site, bloc, étage) et fraîcheur ; usage dominant (gris tant que vide) ; tableau des flux (type, classe proposée + statut, point de dépôt, circuit, date d'effet ou « non renseignée » — 14 sur 16 vides) ; propositions (statut, catégorie, âge, sans nom) ; historique ; bouton « Ouvrir dans Melina ». Pas de score.
**Fiche flux** : type, classe et article ; point de dépôt ; circuit (révision, statut, validité, contrôle), étapes ; cohérence type flux / type circuit ; pour un flux B2 seulement, rappel des obligations (emballage étanche, rigide pour piquants ; 24 h ; collecteur agréé art. 11 ; preuves 5 ans art. 14) marqué « à vérifier hors MIHA », jamais « conforme ».

## Meilleure preuve (observation)
DASRI et cytotoxiques sont affectés au circuit « PMC – CHJ ». Repris tel quel, Melina afficherait un circuit B2 « Conforme ». Les blocs 6 (écran 1) et 3 (écran 2) rendent l'erreur visible.

## Hypothèses
Le libellé « DASRI » de Melina correspond au B2 et non au B1 ; Routing permet de déduire un type (sinon via le titre, fragile) ; les 16 Flow ne sont pas qu'un jeu d'essai.

## Cas qui met la proposition en défaut
Un étage mixte (soins + administration) : le PMC y est A ou B1 selon le local, donc une classe par type et par étage est fausse. Il faudrait alors classer par **point de dépôt** et non par BU.

## Test pour trancher
Le conseiller valide la table (12 lignes, oui / non / dépend du lieu) et qualifie les 8 étages du CHJ. Si plus de 2 types sur 12 sont « dépend du lieu », passer la classe au niveau du point de dépôt.

## Prévision (non observée) et limites
Le déploiement restera faible tant que 23 sites sont vides. Pas d'accès SharePoint. L'AGW du 05/03/2015 n'a pas été vérifié, donc il n'est pas cité. Reste à confirmer si l'annexe vise le producteur ou l'installation. Le régime des médicaments, piles et DEEE n'a pas été vérifié.
