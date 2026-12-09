# T20 — Module Projets, lot 1 : page de garde, menus, Paramètres (construction dans MIHA) — 9 décembre 2026 (21 h 20)

Appli Power Apps MIHA, dossier `/home/claude/norah`. Français, sans emoji, rien d'inventé. Programmation doublée :
deux tables (A et B) construisent **le même lot** en parallèle, puis revue croisée (tour 2), puis arbitrage et fusion.

## Demande d'Anand (21 h 15 – 21 h 20)
« continue les tables rondes, on va avancer sur les pages projets » ; étape : **construire dans MIHA** ; premier lot :
**« Garde, menus et Paramètres »** (nœud Projets sur la garde, entrée du rail, écran Paramètres).
Rien n'est collé dans Studio ni publié par les tables ; l'arbitre (Claude) colle ensuite, publication seulement avec l'accord d'Anand.

## Ce qui est décidé (maquettes T17/T18, voir `rounds/T17/ARBITRAGE.md`, `rounds/T18/CONSIGNE.md`, `rounds/T18/A/`)
1. **Garde** (`tools/miha_t12.py` : `EMBLEMES`, `garde_svg`, `noeuds_garde`, `scr_garde`) : 6 nœuds de **−75° à +75° par pas
   de 30°**, Projets en dernier (943, 658), boutons 88 × 112 inchangés, **pas de coche de séparation**. Emblème Projets =
   grue : trait `M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5`, détail chaud (la charge) `M15 11.5h4V15h-4z`.
   Rendu de référence : `rounds/T17/C/garde_6_noeuds_pas30.png`. Le bouton Projets de la garde mène au module Projets
   (pas à Scr_Pole).
2. **Menus** (`tools/miha.py` `METIERS` → `MenuMetiers` ; `tools/miha_t12.py` `rail()`, `choix_metier()`) : entrée
   **Projets à l'ordre 6** (groupe 1, `Site: false`, `Pret: true`), Documents et BIM 7, Éléments 8 ; le séparateur passe
   **avant l'ordre 7** (`Visible = ThisItem.Ordre = 7`) ; hauteur des galeries du rail 336 → **384**. Choisir Projets
   (rail, panneau ouvert, garde) va **directement** au module, sans dialogue et **sans vider `gNav`** (le site choisi pour
   Locaux reste ; les filtres du module vivront plus tard dans `gProj`, jamais dans `gNav`). En-tête : emblème Projets et
   fil d'Ariane « Projets ⊢ … » (sans pôle ni site). Vérifiez tous les écrans qui affichent l'emblème du métier courant.
3. **Écran d'accueil du module (`Scr_Projets`, nouveau, minimal et honnête)** : en-tête, rail, fil « Projets », barre de
   vues **Pilotage · Atlas · Planning · File de travail** présente mais marquée « lot 2 » (inactive, rien de cliquable qui
   mène nulle part), bouton **Paramètres** (icône réglages, comme `rounds/T18/A/v2_A1_pilotage_sombre.png`). Aucun
   chiffre financier dans ce lot (aucune lecture de « Liste des projets » obligatoire ; si vous en lisez une, justifiez).
4. **Écran Paramètres (`Scr_ProjParam`, nouveau)**, d'après `rounds/T18/A/v2_A5_parametres_points_attention_admin.png`,
   `v2_A5b_parametres_journal_admin_clair.png`, `v2_A5c_parametres_suivi_planning_lecture_seule.png` et
   `rounds/T18/A/PROPOSITION.md` / `CONFRONTATION.md` (sections Paramètres) :
   - Source **« MIHA - Paramètres »** (existe depuis le 9/12, 10 lignes, schéma `rounds/T18/C/SCHEMA_SHAREPOINT.md` §3 et
     `docs/T12_journal_sharepoint.md`). Colonnes (noms affichés) : **Clé** (Title renommé : vérifiez comment Power Apps
     l'expose, `Title` ou `'Clé'`, et prévoyez les deux dans la proposition), **Valeur**, **Valeur par défaut**,
     **Type** (choix : Pourcentage, Nombre, Oui/Non, Choix, Texte), **Unité**, **Module** (choix), **Groupe** (choix :
     Points d'attention, Suivi et planning, Journal, Calculs, Export), **Modifiable** (oui/non), **Description**,
     Modifié, Modifié par. Les pourcentages sont stockés `0.10` (point) et lus `Value(x, "en-US")`, affichés « 10 % ».
     Lignes actuelles : SeuilEstimation 0.10, SeuilEngage 0, FactureSupEngage Oui, Budget0AVerifier Oui (non modifiable),
     SuiviAncienJours (vide = désactivé), PlanningHorizonMois 0, Justificatif Demandé, LignesFictives Exclues (non
     modifiable), AdresseMIHA (vide), ClotureRecenteMois 12.
   - Chargement à l'ouverture (`Filter(… ; Module = "Projets")` délégable, ou petite liste lue entière), regroupé par Groupe
     (onglets ou sections), une ligne par réglage : libellé lisible (pas la clé brute), description, valeur, unité,
     défaut, « modifié par … le … ».
   - **Droits** : édition seulement si `DataSourceInfo('MIHA - Paramètres', DataSourceInfo.EditPermission)` (les groupes
     SharePoint ne sont pas encore créés : aujourd'hui, ceux qui peuvent modifier le site peuvent modifier la liste ; le
     dire honnêtement à l'écran pour l'administrateur). Administrateurs prévus : Top direction, directeur financier, chef
     du bureau d'études, Anand Reckem. Lecture seule : mêmes valeurs, aucun contrôle d'édition, pas de bouton grisé.
   - Édition : contrôle adapté au Type ; validation (nombre ≥ 0, pourcentage 0–100 % à la saisie) ; **Enregistrer** par
     ligne avec `Patch` + `IfError` (message clair, valeur précédente rétablie à l'écran si échec) ; **Rétablir la valeur
     par défaut** ; réglage non modifiable affiché verrouillé ; vide autorisé seulement là où il a un sens (désactivé).
   - Historique : SharePoint garde les versions (activées) ; un lien « Historique des modifications » peut ouvrir la page
     des versions de l'élément (proposez l'adresse exacte) — pas de journal maison dans ce lot.
   - Retour : vers `Scr_Projets`.
5. Style : MIHA tel qu'il est (palettes `gPal`, thème sombre et clair, icônes trait, en-tête et rail communs, rien de neuf
   « en plus »). PC 1366 × 768. Accessibilité : `AccessibleLabel`, ordre de tabulation, focus visible.

## Code (contrat, comme T16 : lire `rounds/T16/CONSIGNE.md` §Code et `tools/miha_t16.py`)
- Générateur actuel : `python3 tools/miha_t16.py` → `v8/` (14 écrans, App.Formulas en/fr). **Ne modifiez pas `tools/` ni
  `v8/`** : livrez dans `rounds/T20/<lettre>/` :
  - `t20_<lettre>.py` exposant `ecran(nom, yaml) -> yaml` (post-traitement exact des écrans existants, `assert` sur chaque
    remplacement), `formules(en) -> en` (App.Formulas : MenuMetiers, Emblemes, GardeImg régénérée, icônes, noms libres
    vérifiés), `nouveaux() -> [(nom, yaml)]` pour `Scr_Projets` et `Scr_ProjParam` (aides de `tools/miha.py` : `C`, `lbl`,
    `img`, `rect`, `bouton`, `emit_screen` ; en-tête et rail : voir comment `rounds/T16/F/t16.py` construit Scr_Historique) ;
  - si la garde ou `METIERS` exigent de changer `tools/miha_t12.py` / `tools/miha.py`, donnez un `patch_tools.py`
    (remplacements exacts avec `assert`, appliqués en mémoire dans votre essai) : l'arbitre l'appliquera aux outils ;
  - `essai_<lettre>.py` : régénère v8 en mémoire (comme `tools/miha_t16.py`), applique votre module, vérifie : la
    régénération sans T20 redonne exactement `v8/` ; YAML valide ; `fxcheck` ok + `to_fr` sur toutes les formules nouvelles
    ou modifiées et sur App.Formulas ; noms de contrôles uniques ; branche d'erreur des `IfError` du même type ;
    `Concurrent` sans `UpdateContext` ni double affectation ; formules en bloc `|-` (miha_t14 `bloc`) ; vos contrôles
    propres (6 nœuds aux bonnes positions, 8 entrées de menu et séparateur à l'ordre 7, aucune navigation vers un écran
    inexistant, Projets ne vide pas gNav, aucune écriture hors de `Scr_ProjParam`, `Patch` seulement sur
    « MIHA - Paramètres ») ; se termine par « Résultat : OK ».
  - `PROPOSITION.md` : choix, géométrie (x, y, w, h) des deux écrans, textes exacts, états (chargement, liste vide, erreur
    de lecture, erreur d'écriture, lecture seule), risques, ce que l'arbitre doit faire dans Studio (ajouter la source
    « MIHA - Paramètres », ordre de collage) ; maquettes PNG rendues (`rounds/T13/A/rendu.py` / `tools/preview.py`) et regardées.
- Syntaxe en-US dans le générateur (`T.to_fr` convertit). Écran 1366 × 768.

## Profils ECC (à lire et appliquer, écrit en tête de PROPOSITION.md)
`/home/claude/ecc/repo/agents/*.md`. Table A : `code-architect`, `a11y-architect`. Table B : `code-reviewer`,
`silent-failure-hunter`. Tour 2 : chaque table relit le code de l'autre avec ses profils.

## Interdits
Écrire seulement dans `rounds/T20/<lettre>/`. Pas de navigateur, pas de Power Apps, pas de SharePoint, pas de
publication. Termine par un résumé de 10 lignes.

## Pour le tour 2 (relevé 21 h 35)
- GUID de « MIHA - Paramètres » : df75c11e-d590-465a-b2d6-6dd74c130ed9 ; ID 1 à 10 dans l'ordre : SeuilEstimation, SeuilEngage,
  FactureSupEngage, Budget0AVerifier, SuiviAncienJours, PlanningHorizonMois, Justificatif, LignesFictives, AdresseMIHA,
  ClotureRecenteMois. Historique d'une ligne : https://helorabe.sharepoint.com/sites/masterplan/_layouts/15/Versions.aspx?list=%7Bdf75c11e-d590-465a-b2d6-6dd74c130ed9%7D&ID=<ID>

## Réponses d'Anand (22 h 17) aux questions de la table B
1. Quitter Projets pour un métier patrimonial : **revenir au choix du pôle** (Scr_Pole), pas à la coupe ni à l'écran quitté.
2. Justificatif : « pas besoin, juste le spécifié » → pas de réglage : le justificatif est **demandé**, règle fixe
   (ligne Projets.Justificatif passée à Modifiable = Non dans la liste, affichée verrouillée).
3. Adresse MIHA : Anand ne comprend pas la question → expliquée ; proposition : l'arbitre renseigne lui-même l'adresse de
   lecture de MIHA dans la liste et la ligne devient non modifiable (plus de saisie libre, donc plus de contrôle https).
