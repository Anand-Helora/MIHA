# T23 — Tableau de bord « Locaux » : tables rondes 3 et 4 (suite de T19), puis code Power Apps — nuit du 10/12/2026

Appli MIHA, dossier `/home/claude/norah`. Français, sans emoji, **rien d'inventé** (chiffres réels ou « non renseigné »).
Point de départ : `rounds/T19/` (CONSIGNE, A/B/C : PROPOSITION, CONFRONTATION, v2_*.png, maquettes HTML, C/PROPOSITION_v2.md),
`rounds/T19/data/locaux_agregats.json`, `rounds/CONTEXTE.md`, `rounds/DECISIONS.md` (§H), `tools/design.py`.

## Ce qui a changé depuis T19 (faits vérifiés)
- Le **flux de nuit** d'Anand existe et marche : il écrit les sommes par étage dans la liste SharePoint
  « Helora - Business Units » (402 lignes, une par étage ; `Title` = « CHJ/A/N00 »). Dernier calcul vérifié :
  `MIHA_CalculeLe` = 2026-12-09T23:00:15Z sur les 402 lignes. Colonnes (nom interne | titre | type) :
  `field_1` Pôle | `field_2` Site | `field_3` Bloc | `field_4` Etage (texte) ; `MIHA_NbLocaux` Locaux existants ;
  `MIHA_M2` Surface renseignée (m²) ; `MIHA_NbSurface` Locaux avec surface ; `MIHA_ChampsRenseignes` Champs renseignés ;
  `MIHA_ChampsApplicables` Champs applicables ; `MIHA_AmianteOui`, `MIHA_AmianteRenseigne` ; `MIHA_DangereuxOui`,
  `MIHA_DangereuxRenseigne` ; `MIHA_RXOui`, `MIHA_RXRenseigne` ; `MIHA_RF` Locaux RF ; `MIHA_CalculeLe` (date-heure).
  Sommes au 10/12 00 h : 10 419 locaux, 112 538,6 m², 7 248 avec surface, champs 32 138 / 199 254 (16,1 %), Amiante Oui 3,
  Dangereux Oui 1, RX Oui 1, RF 449. HEL-ISE : 10 421 Existe = Oui (2 sans BU).
  → La voie de chargement est tranchée : **lire les 402 lignes de « Helora - Business Units »** (rapide), plus ce que
  le tableau doit montrer en détail (services : « MIHA - Index de recherche », 6 051 lignes agrégées par étage et service ;
  changements : « MIHA - Journal des locaux », « Heloise - Room Change Request »). Pas de lecture de HEL-ISE entière.
- Le module Projets (lot 2) est dans l'appli (v10 : `v10/`, générateur `tools/miha_t21.py`). Le style des écrans
  Projets (pilotage par hôpital : liste à gauche, détail à droite) est la référence qu'Anand aime.

## Leçons de Studio de cette nuit (obligatoires dans le code ; contrôle : `python3 tools/verif_studio.py <écrans.yaml> <App.Formulas.en.pfx>`)
1. Toute propriété YAML commence par « = » (sinon le collage est refusé, PA1001).
2. `Ungroup(table, Colonne)` : identificateur, pas de chaîne. `SortByColumns` accepte les chaînes.
3. Dans une galerie, le rectangle cliquable de la ligne est le **dernier enfant** (au premier plan) ; sinon les étiquettes
   prennent le clic. Rectangle transparent, survol semi-transparent.
4. `Char(n)` seulement 1 à 255 ; au-delà `UniChar(n)`.
5. `SetFocus` seulement sur un contrôle focalisable (pas un Rectangle).
6. Une variable de contexte lue sur un écran y est posée (OnVisible ou UpdateContext) même si un Navigate la passe.
7. Lenteur : éviter `ForAll(Sequence(CountRows(t)), Index(t, …))` et les grosses formules recalculées par ligne ; la File
   de travail a mis 9 min à être analysée par Studio et fige le navigateur 20 à 60 s. Calculer une fois (collection au
   chargement), afficher ensuite.
8. Contrôles classiques comme le reste de l'appli ; préfixe unique par écran ; noms uniques dans l'appli.

## Équipes (profils ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md` ; écrire en tête)
- **A — Remplissage, risques, calcul** (`rounds/T23/A/`) : `product-lens`, `database-reviewer`, `a11y-architect`.
  Couche de calcul : chargement de la liste BU dans une collection, agrégats groupe / pôle / site / bloc / étage, taux de
  remplissage (règle v2 de T19 A), risques (Amiante, Dangereux, RX Oui ; RF), couverture n/N, fraîcheur (`MIHA_CalculeLe`),
  défauts de données à dire. Fonctions nommées `Loc*`, collections `colLoc*`, variable `gLoc`.
- **B — Écran** (`rounds/T23/B/`) : `frontend-design-direction`, `dashboard-builder`, `a11y-architect`, dataviz
  (`/tmp/skills/dataviz/references/*.md`). Écran `Scr_LocauxTB` (préfixe `ltb_`), 1366 × 768, sombre et clair, groupe →
  site → bloc (→ ouvre la coupe/étage existants de MIHA), m² par site puis par service, remplissage, risques,
  changements ; point d'entrée sur l'écran du choix du pôle (`Scr_Pole`) et dans le rail.
- **C — Chargement, fraîcheur, intégration, essais** (`rounds/T23/C/`) : `performance-optimizer`, `architect`,
  `database-reviewer`. État de chargement honnête, ce que dit l'écran si le flux n'a pas tourné (date du calcul), plan
  de mesure, intégration au générateur et **essai automatique** (comme `rounds/T21/A/essai_a.py` : YAML valide, « = »,
  noms uniques, contrat A/B, simulation sur les vraies données exportées ci-dessous, règles 1 à 8).
- **Experts métier** (`rounds/T23/X/`) : **M1** responsable technique de site hospitalier (facility manager) et conseiller
  en prévention (amiante, RX, produits dangereux, incendie) ; **M2** gestionnaire de patrimoine et planification des
  espaces (space planner) et référent qualité des données. Ils donnent leur avis aux tours 3 et 4.

## Déroulé
- **Tour 3** : M1 et M2 lisent les v2 de T19 (captures v2_*.png, propositions) et écrivent `X/AVIS_M1_3.md`,
  `X/AVIS_M2_3.md` (remarques numérotées, gravité, proposition). Puis A, B, C écrivent leur v3 en tenant compte des avis :
  A `t23_a.py` (formules), B `t23_b.py` (écran), C `t23_c.py` (intégration + essai) sur le modèle de `rounds/T21/F/*.py`
  et `tools/miha_t21.py` (fonctions `formules(fx)`, `ecran(nom, y)`, `nouveaux()`), base **v10** ; maquettes PNG rendues.
- **Tour 4** : confrontation (chacun lit les deux autres et les avis M1/M2 du tour 4), corrections, `CONFRONTATION.md`,
  essai OK, puis l'arbitre fige et colle dans Studio.
- Données réelles pour la simulation : `rounds/T23/data/bu_par_bloc.txt` (les 402 lignes BU agrégées par pôle, site, bloc : 114 blocs ; totaux vérifiés 10 419 locaux, RF 449). Fait de données : les 449 RF sont CHJ (A 36, D 31) et CON (A 234, P 66, T 82) ; CON a « Dangereux renseigné » et « RX renseigné » = RF (234/66/82) mais 0 m² ; CHW 719 locaux sans surface ni champ renseigné.

## Interdits
Écrire seulement dans `rounds/T23/<votre dossier>/`. Pas de SharePoint, pas de Power Apps, pas de navigateur, pas de
publication. Termine chaque livraison par un résumé de 10 lignes.

## Leçons de Studio ajoutées le 10/12 matin (collage T23/T24)
9. Dans une fonction (UDF), les lignes d'un ShowColumns perdent les noms d'affichage (s.Bloc refusé si le nom interne est field_3) :
   lire la liste entière, ou utiliser les noms internes.
10. Power Apps ne demande à SharePoint que les colonnes qu'il voit utilisées : une collection chargée sur un écran (colBU) n'a pas
    les colonnes lues seulement dans une fonction ; ne pas compter dessus.
11. Un enregistrement enrichi par AddColumns n'est pas accepté par un paramètre typé (TLoc) : garder une colonne Loc = ThisRecord.
12. Ungroup d'une table dont un L est vide ajoute une ligne vide : filtrer !IsEmpty(L) avant.
13. Le modèle d'une galerie vide est évalué avec un ThisItem vide : toute division par une colonne de ThisItem se protège par Max(…, 1).
14. Diagnostic : App.OnError remplit colErreurs (écran, contrôle, propriété, message) ; la lire dans le panneau Variables.
