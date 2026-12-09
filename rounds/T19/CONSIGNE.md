# T19 — Tableau de bord « Locaux » (groupe) : trois équipes ECC, deux tables rondes — 9 décembre 2026 (20 h 45)

Appli Power Apps MIHA, dossier `/home/claude/norah`. Français, sans emoji, sans chiffre inventé. Lire `rounds/CONTEXTE.md`,
`rounds/DONNEES_REELLES.md`, `rounds/DECISIONS.md` (§H : tableau de bord par métier, bouton sur l'écran du choix du pôle),
`tools/design.py` (palettes, icônes). Style MIHA : voir `rounds/T18/A/v2_A2_pilotage_jolimont_sombre.png` (écran récent
qu'Anand aime : pilotage par hôpital, clic = détail à droite) et `rounds/T17/ref/garde_actuelle.png`.
**Livrable : maquette seulement.** Pas de Power Apps, pas de SharePoint, pas de navigateur réel.

## Demande d'Anand (20 h 19 – 20 h 28), citée
- Publics : « plusieurs de ces publics » (BIM, techniciens, direction).
- Questions : m² par site, par service ou par département : « oui » ; fiches incomplètes : « un niveau de complètement
  de fiches » ; changements récents : « essentiellement par site/bloc » ; locaux à risque : « oui ».
- Niveau : « tout le groupe », clic pour filtrer comme la carte des projets.
- Remplissage : « le niveau de remplissage (y compris s'il y a des éléments Oui/non et les influences externes oui/non) —
  à soumettre à une table ronde ». Proposition de départ : les champs de la fiche, les champs liés seulement quand ils
  s'appliquent (groupe d'extraction seulement si Extraction = oui).
- À risque : Amiante = Oui, Produits dangereux = Oui, RX = Oui ; protection incendie : « nombre de locaux RF quels
  qu'ils soient » (tout local qui a un degré de protection incendie, quelle que soit la valeur).
- « Récemment » : pas de délai réglable ; « à jour, calculés au chargement ».
- Chargement de HEL-ISE, cité : « il existe plusieurs moyens, une commande GET via Graph ou alors un ClearCollect (si
  item_ID > 0 & item_ID ≤ 2000, puis > 2000 et < 4001, et toujours ainsi jusque 58000) => des lots de 2000 ».

## Données réelles (relevé du 9/12/2026 20 h 40, lecture seule) : `rounds/T19/data/locaux_agregats.json`
- HEL-ISE : **57 244 lignes**, dont **Existe? = Oui : 10 029**, Non : 47 214. Beaucoup de sites n'ont que des lignes
  « Non » (lignes préparées) : CHA, BUI, ESP, REG, MDJ, VIS, ECA, MAU, PIT, RAM, NDF, CAN, MAL, NIV, ENF, PER.
  Sites avec des locaux existants : CHJ 4 428, CHN 1 436, CHM 1 028, CHL 1 009, KEN 892, CHW 719, CHT 517.
- **Item_ID** (field_14, indexé) : de 1 à **66 505** (pas 58 000) : des lots de 2 000 par Item_ID font **34 lots**.
  Mesures connues : Power Apps, `ClearCollect` HEL-ISE 2 000 lignes tronquées en 7 321 ms (T10) ; navigateur, API REST
  par pages de 5 000, les 57 244 lignes en 14,5 s (12 appels, 34 colonnes).
- Surface : renseignée sur 7 248 locaux existants ; CHW et CHM : aucune surface ; « Nom du Département » : **vide
  partout** ; Code : vide ; BU : toujours rempli ; services très hétérogènes (casse, « 0 », « circulation »).
- Champs de la fiche (rubriques de `tools/miha_t12.py` COLS) et remplissage par site : dans le JSON. Remarques :
  Extraction et Pulsion sont des booléens (faux = non OU non renseigné : indiscernable) ; Amiante, Produit dangereux,
  RX, Contrôlé, Surveillé, Climatisé sont des choix Oui/Non (vide = non renseigné).
- Risques (locaux existants) : Amiante Oui 3 (CHJ), Produit dangereux Oui 1, RX Oui 1 ; protection incendie renseignée
  69 (CHJ, blocs A 37, D 31, PKG 1 ; valeurs 30, 60, 90, 120).
- Influences externes : liste `HEL-ISE_Influences_Externes` (34 lignes ; Local en recherche, CodeInfluence,
  InfluenceSelectionnee) + référentiel `REF_Influ…` (familles AD, AH… ; valeur « normale » ou non).
- Changements : « MIHA - Journal des locaux » 0 ligne aujourd'hui (tests effacés), « Heloise - Room Change Request »
  24 demandes (2024-04 → 2026-12), détails 14 lignes.

## Les trois équipes (chacune lit et APPLIQUE ses profils ECC, et l'écrit en tête de sa proposition)
ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`. Visualisation :
`/tmp/skills/dataviz/references/*.md`. Interface : `/mnt/skills/public/frontend-design/SKILL.md`.

### Équipe A — « Remplissage et risques » (`rounds/T19/A/`)
Profils : skill `product-lens`, agent `database-reviewer` (qualité des données), agent `a11y-architect`.
Mission : définir **le niveau de remplissage** (quels champs comptent, champs liés conditionnels, Oui/Non, booléens
indiscernables, influences externes oui/non, champs structurels toujours remplis à exclure, seulement les locaux
Existe = Oui, poids égal ou par rubrique), avec le calcul exact et son résultat réel par site (depuis le JSON) ;
définir les **indicateurs de risque** (Amiante, Produits dangereux, RX = Oui ; locaux RF quels qu'ils soient) ; lister
les **défauts de données** qui faussent le tableau (Département vide, services hétérogènes, surfaces absentes) et ce que
le tableau doit en dire. Maquette du panneau « Remplissage » et du panneau « Risques ».

### Équipe B — « Tableau de bord groupe » (`rounds/T19/B/`)
Profils : skill `frontend-design-direction`, skill `dashboard-builder`, agent `a11y-architect`, références dataviz.
Mission : l'écran (1366 × 768, sombre + une en clair), niveau groupe : bandeau, **m² par site puis par service** (le
département étant vide aujourd'hui : le dire), remplissage (définition de A), risques, **changements par site et bloc**
(journal MIHA + Heloise, « à jour, calculés au chargement »). Clic sur un site → détail par bloc (comme le pilotage
par hôpital de T18 qu'Anand aime) ; clic sur un bloc → ouvre la coupe/l'étage existants de MIHA. Point d'entrée :
bouton sur l'écran du choix du pôle et dans le rail. Moins dense, rien d'inventé. Maquettes HTML + PNG, vraies données.

### Équipe C — « Chargement de HEL-ISE » (`rounds/T19/C/`)
Profils : agent `performance-optimizer`, agent `architect`, agent `database-reviewer`.
Mission : comparer les voies proposées par Anand pour obtenir les chiffres **à jour au chargement** :
(1) `ClearCollect` par lots de 2 000 sur Item_ID (34 lots jusqu'à 66 505 ; `Concurrent` ; colonnes réduites par
`ShowColumns` ; délégation de `>` et `<=` sur un nombre indexé ; trous dans les Item_ID ; limite de lignes de l'appli) ;
(2) GET via Graph (depuis un flux Power Automate qui renvoie des agrégats : connecteur, licence, durée, pagination) ;
(3) toute autre voie (index de recherche « MIHA - Index de recherche » 6 051 lignes déjà agrégé par étage et service ;
agrégats précalculés). Pour chacune : durée estimée **marquée estimation**, mémoire, risques, ce qui reste vrai « au
chargement ». Recommandation, avec le plan de mesure. Maquette de l'état « chargement » du tableau de bord (progression
honnête, par lots ou par étapes). Pas d'essai réel (pas de Power Apps ni de SharePoint ici).

## Tour 2
Chaque équipe lit les deux autres, écrit `CONFRONTATION.md` et livre sa v2 (B intègre la définition de A et l'état de
chargement de C ; C chiffre la voie retenue pour les indicateurs de A).

## Interdits
Écrire seulement dans `rounds/T19/<lettre>/`. Pas de SharePoint, pas de Power Apps, pas de publication. Termine par un
résumé de 10 lignes.

## Proposition d'Anand (21 h 02), citée
« non on va créer une liste sharepoint reprenant les totaux des m² des sites. rajouter une colonne dans la liste BU et lui
placer les totaux des m² par BU. et les nombre de locaux RX etc.. qu'en penses tu? »
→ Voie probable (à confirmer) : des colonnes de totaux dans « Helora - Business Units » (402 lignes site/bloc/étage,
déjà chargées par MIHA à la garde dans colBU) : locaux existants, m², surfaces renseignées, champs renseignés et
applicables (remplissage), amiante, produits dangereux, RX, RF, date du calcul. Totaux de site et de groupe = sommes
dans l'appli. Reste à décider : qui recalcule et quand (MIHA à chaque écriture d'un local, flux planifié, bouton
« Recalculer » des administrateurs).

## Réponses d'Anand (21 h 06)
1. **CHM = Constantinople (CON) : oui.** 2. 15 s au premier chargement puis 2 s : oui. 3. Flux si > 30 s : « on va voir,
normalement pas besoin ». 4. Local supprimé vu seulement par « Recalculer » : hésitation (« heu… ») → à expliquer :
dans MIHA un local n'est pas supprimé mais passe Existe = Non (47 214 lignes « Non ») ; une suppression réelle dans
SharePoint est rare et rattrapée par le recalcul complet.

## Décision (21 h 06 – 21 h 08)
- Anand : oui pour les colonnes de totaux dans la liste BU → **créées et remplies** (voir docs/T12_journal_sharepoint.md).
- Anand (21 h 08) : « ne pas oublier de créer un flux powerautomate qui toutes les nuits à minuit recalcul les
  informations pour les BU. » → spécification : `docs/FLUX_RECALCUL_BU.md`.
- Constat technique : filtrer HEL-ISE sur Existe? côté serveur est refusé (seuil de 5 000, colonne non indexée).

## Arrêt (21 h 14)
Anand : « arrête ce que tu fais pour le dashboard locaux ». T19 arrêtée : tour 2 de A et B livré, C interrompu ; rien mis sur la toile. Les totaux dans la liste BU (créés à 21 h 08) restent en place.
