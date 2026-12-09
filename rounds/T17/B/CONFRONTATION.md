# T17, tour 2 : confrontation de la table B (angle direction et Haute direction)

Lu : `A/PROPOSITION.md` et ses 4 PNG, puis `C/PROPOSITION.md` avec `maquette_atlas_sombre.png` et `garde_6_noeuds.png`. Mes maquettes ne changent pas.

## 1. Points d'accord (les trois tables)
- Bouton Projets : 6e nœud de la garde et entrée du rail. Le fil d'Ariane commence à « Projets ».
- Carte : **une bulle par hôpital** (Kennedy et Constantinople séparés dans Mons, Nimy à part). Le projet HEL est hors carte mais compté. Un clic sur une bulle filtre l'hôpital, un clic sur une commune filtre la ville, un second clic retire le filtre. Les autres bulles restent visibles, atténuées.
- **Toute somme porte sa couverture** (38,48 M€ · 57/119). Un vide s'affiche « non renseigné », jamais 0 €. Un 0 saisi est une valeur (les 13 facturés à 0 €).
- Taux d'engagement = engagé / budget, seulement si budget > 0 : 57,5 % sur 41 projets, les trois tables trouvent le même chiffre.
- Écriture : un `Patch` du projet, puis une ligne de journal par champ changé. Le motif est obligatoire. Les lignes marquées « Donnée fictive » sont exclues des calculs. Si le journal échoue, les lignes restent dans une collection `colJournalAttente` avec un bouton « Réessayer ».
- Chargement unique de la liste en collection (276 lignes, sous la limite de 500) et calculs en local.

## 2. Désaccords à trancher : ma recommandation

| Sujet | A | B (moi) | C | Recommandation |
|---|---|---|---|---|
| Icône Projets | grue | plan plié avec fanion | grue | **La grue, tracé de C** |
| Orbite de la garde | −75/+75, pas de 30° | −75/+75, pas de 30° | −60/+60, pas de 24°, coche | **−75/+75, pas de 30°, plus la coche de C** |
| Écart estimation − budget | 13 projets (000209 compris) | **+5 744 718 € sur 12** (budget > 0) | +6 294 718 € sur 13 | **12 projets, budget > 0**, avec 000209 signalé à part |
| Seuil « à surveiller » | aucun seuil (onglets Écarts 13, Dépassements 4) | engagé > budget, ou estimation > budget + 10 % | estimation > budget (12), engagé > budget (3) | **deux niveaux et un seuil réglable** (voir plus bas) |
| Lieu de l'encodage | panneau de la fiche, plus saisie en série | rien d'imposé | panneau de la fiche | **panneau de la fiche**, saisie en série en P2 |

**Icône.** Je me range à la grue. Deux tables y sont arrivées séparément, et aucun des cinq emblèmes existants n'y ressemble. Mon plan plié a un défaut : à 22 px, il se lit « carte » ou « locaux », pas « projet ». Je retiens le tracé de C (`M7 20.5V3.5M3.5 6.5h17M7 3.5 3.5 6.5M7 3.5l9.5 3M4 20.5h6M17 6.5v4`, charge `M15.5 10.5h3v3h-3z`, 286 octets). Il respecte la marge de 3 px, et C l'a déjà rendu sur la garde. Le plan plié peut resservir comme pictogramme de la vue « Atlas » à l'intérieur du module. Ma section « Bouton et icône » de `PROPOSITION.md` est donc à lire comme remplacée par la grue.

**Orbite.** Je garde −75° à +75° par pas de 30°, comme A. J'y ajoute la coche chaude de C, qui marque la séparation, posée à +60° sur l'orbite intérieure entre Environnement et Projets. Trois raisons :
- Le pas de 30° garde l'écart actuel entre nœuds : la corde passe de 147,5 px à 118,5 px avec un pas de 24°.
- C a dû réduire les boutons transparents de 112 à 104 px pour supprimer un recouvrement de 3 px. Avec le pas de 30°, les boîtes de 88 × 112 passent sans retouche : soit l'écart vertical est d'au moins 128 px, soit, pour Locaux et Sécurité incendie (écart vertical de 73 px), l'écart horizontal est de 128 px, plus que les 88 px d'une boîte.
- L'argument de C, garder l'axe horizontal libre devant le H, vaut aussi pour ±75° : les nœuds les plus proches de l'axe y sont à ±15°.

Le libellé Projets descend à y = 716, alors que la signature est à x < 660. Il n'y a donc pas de chevauchement.

**Rail.** Ici, c'est C qui a raison contre A et moi. Projets prend l'ordre 6 dans le groupe 2 (modules sans site). La règle du séparateur `Ordre = 6` **ne change pas**, le trait passe au-dessus de Projets, et la coche de la garde dit la même chose. Il faut aussi passer `galRail` de 336 à 384 de hauteur (C).

**Écart (000209).** Je recommande budget > 0, soit +5,74 M€ sur 12 projets.
- 000209 a un budget de 0 € et une estimation revue de 550 000 €. Ce n'est pas un dépassement mais un budget absent : les trois tables le reconnaissent, puisqu'aucune ne calcule de taux pour ce projet. Le garder ajoute 550 k€ (+9,6 % sur l'écart total) avec un pourcentage infini.
- Avec une condition unique, budget > 0, un seul ensemble de projets « comparables » sert à l'écart, aux taux et au seuil. La Haute direction n'a pas à se demander pourquoi l'écart porte sur 13 projets et les taux sur 41 avec une autre règle.
- 000209 reste visible dans « Données à vérifier » avec le texte « budget 0 € · estimation 550 000 € · non compté dans l'écart ».
- Si Anand confirme que ce 0 € est un vrai zéro (projet financé ailleurs), on bascule. C'est un seul paramètre.

Deuxième fait à dire à la direction : **000180 (CORO, budget d'étude de 15 000 €) pèse +2 925 300 €, soit 51 % de l'écart**. Je propose d'afficher dans le bandeau et sur la synthèse : « +5,74 M€ sur 12 projets, dont 000180 : +2,93 M€ ». C l'a aussi relevé ; c'est une question pour le suivi budgétaire, pas une donnée à corriger dans l'appli.

**Seuil.** Je propose deux niveaux pour la direction et un seuil réglable :
- « À risque », un fait : engagé > budget, soit 3 projets (000068, 000199, 000234).
- « À surveiller », une prévision : estimation revue > budget × (1 + `SeuilEcart`), avec un seuil de 10 % par défaut, rangé en formule nommée et écrit dans le libellé. Cela donne 10 projets. Le seuil n'écarte qu'un seul projet sur les 11 en hausse (000208, +4 %), mais il évite qu'une révision de 2 % rouge la synthèse.
- Facturé > engagé (000249) est une **incohérence de données**, pas un dépassement : A le compte dans « Dépassements 4 », je le range dans « Données à vérifier ».

La file de travail de A, sans seuil, reste juste pour l'encodeur : lui doit tout voir.

**Encodage.** A et C convergent sur le panneau de 480 px posé sur la fiche : l'encodeur voit les valeurs actuelles et le journal pendant qu'il saisit. Je m'aligne. La saisie en série de A (E3, un onglet du fichier de contrôle à la fois) est le vrai gain mensuel, à mettre en P2.

## 3. Ce que je reprends des autres
- **A, la file de travail.** Ses compteurs deviennent les préréglages du registre (Budget à encoder 62 · Aucun montant 51 · Écarts · Dépassements · FM provisoire 46 · Suivi ancien). Côté direction, ils deviennent une ligne « À compléter » dans le pilotage par hôpital et dans la feuille Couverture de l'export.
- **A, la règle [P1-c].** L'ancienne valeur est **relue** dans la liste au moment d'écrire, jamais tapée, et on refuse d'écraser une modification faite entre-temps. A a montré que la ligne fictive écrit « 120 000 € → 135 000 € » alors que la liste est vide pour 000021. Sans cette règle, la tendance que lit la direction serait fausse.
- **C, la carte allégée.** Le fond est simplifié (Douglas-Peucker à 1,1 px, un seul `<path>`) : 17 Ko, soit 25,8 Ko encodés une fois en formule constante par thème, plus une couche vivante d'environ 4 Ko. Cela remplace mon [P5], qui prévoyait un média d'environ 70 Ko. Ma couche ajoute l'anneau de couverture et la taille selon l'indicateur choisi : j'estime l'ajout à environ 2 Ko (8 anneaux de 2 cercles), à mesurer avec `carte.py` de C. Je reprends aussi ses 14 boutons transparents déjà mesurés et sa variable `gProj` séparée de `gNav`.
- **C, les droits.** `DataSourceInfo(…EditPermission)` : pour les directions, en lecture seule, le bouton « Mettre à jour » est absent (pas grisé), mais la synthèse et l'export restent. Le périmètre d'une direction est un filtre par défaut, pas une barrière.
- **C, « À compléter » en 4 compteurs** (Budget 62, Estimation 95, Engagé 78, Facturé 74) : à mettre dans la feuille Couverture et en pied de la synthèse A4.

## 4. Ce que la direction attend de l'encodage
- **Un motif lisible, mais trié.** La synthèse et la feuille Synthèse de l'export gagnent une section « Principaux mouvements depuis le dernier fichier de contrôle ». Elle reprend 5 lignes au plus, filtrées par |Δ| ≥ 50 000 € ou ≥ 10 %, au format projet · champ · avant → après · motif (80 caractères, tronqué). Aujourd'hui, elle affiche « aucun mouvement réel ».
- **Distinguer correction et révision.** Les 3 puces de A (Contrôle budgétaire / Révision d'estimation / Correction d'encodage) doivent être **stockées**, pas seulement préremplir le texte. Sinon, la correction d'une faute de frappe de 500 k€ apparaît comme une dérive dans la tendance. Il faudrait une colonne de choix « Nature du changement » dans le journal : c'est une modification de liste, donc l'accord d'Anand est requis. À défaut, préfixer le motif de « [Correction] », solution plus fragile.
- **La date du fichier de contrôle comme axe de la tendance.** C'est elle qui sert d'axe, pas `Créé` : une tendance « au 08/12 » doit regrouper tout ce qui vient du même fichier, même encodé le 10/12.
- **Des valeurs stockées sans format** (C : `135000`), pour que Σ (nouvelle − ancienne) se recalcule.
- **Un contrôle de cohérence.** Σ des variations depuis la date X = total actuel − total à X. S'il ne tombe pas juste, l'atlas le dit au lieu d'afficher une tendance.
- **`SuiviBudgetAu` mis à jour à chaque enregistrement**, pour que la direction lise « suivi au 08/12/2026 pour 69/119 » (la vraie donnée de `suivi_au.json`) et voie les 49 projets sans suivi.
