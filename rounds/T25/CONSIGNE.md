# T25 — Débogage complet de MIHA : table ronde ECC (SharePoint, Power Apps, codage) — 10/12/2026

Demande d'Anand (10 h 12) : « débogage complet : formules, accessibilité, performances et sources de données … table ronde
ECC avec des experts SharePoint, Power Apps et codage … je ne veux plus un seul bug et je souhaite que l'appli soit full
fonctionnelle comme elle devrait l'être à cet instant ».

Dépôt : `/home/claude/miha` (lien `/home/claude/norah` vers le même dossier : les générateurs utilisent ce chemin).
Profils ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md` (lire son profil en tête).

## Règles d'Anand (toujours en vigueur, non négociables)
- Français, sans emoji, sans remplissage. **Rien d'inventé** : chaque constat a une preuve (fichier:ligne, contrôle.propriété,
  chiffre relevé). Ce que l'on ne sait pas se dit « non vérifié ».
- **On ne change ni le graphisme ni le rendu** (couleurs, tailles, positions, textes visibles) sauf pour corriger un bug
  avéré ; tout changement visible est signalé comme tel. Tailles de texte minimum 11 : décidé « plus tard » (ne pas faire).
- Aucune écriture dans HEL-ISE ni dans une liste SharePoint ; aucune modification de liste (colonnes, index) : on la
  **propose** seulement, avec son effet. Rien dans les fichiers Excel. La V2 (autre appli) reste intacte.
- Interdits pour les agents : navigateur, SharePoint, Power Apps, publication. Écrire seulement dans `rounds/T25/<votre dossier>/`.

## Ce qu'est l'appli dans Studio à cet instant (source de vérité pour l'analyse)
- `rounds/T25/app/` : App.Formulas (`App.Formulas.fr.pfx` = ce qui est collé, syntaxe FR ; `.en.pfx` = même chose en-US)
  et 21 écrans YAML (`screens/*.yaml`). Assemblé depuis `v10/` (18 écrans) + `rounds/T23/F1/` (App.Formulas, Scr_Pole,
  Scr_Coupe, Scr_LocauxTB). Contrôlé : la chaîne de génération reproduit ces fichiers à l'identique.
- Hors dépôt (posé à la main dans Studio) : App.OnError (remplit `colErreurs`), App.OnStart éventuel, StartScreen = Scr_Garde.
  Le coordinateur les relève et les ajoutera dans `rounds/T25/data/`.
- Chaîne de génération (à corriger À LA SOURCE, jamais dans le YAML seul) :
  `tools/miha.py` (briques : bouton, lbl, rect…), `tools/miha_t12.py` … `tools/miha_t20.py` (écrans locaux, rail, garde…),
  `tools/miha_t21.py` (+ `rounds/T21/F/t21_a.py`, `t21_b.py` : module Projets) → `v10/` ;
  `rounds/T23/C/t23_c.py` (+ `rounds/T23/A/t23_a.py` calcul Loc*, `rounds/T23/B/t23_b.py` écran Scr_LocauxTB) →
  `rounds/T23/C/sortie/` ; `tools/t23_phase1.py` → `rounds/T23/F1/` (ce qui est collé).
- Essais existants : `python3 tools/verif_studio.py v10`, `python3 rounds/T21/A/essai_a.py`, `python3 rounds/T21/B/essai_b.py --avec-a`,
  `python3 rounds/T23/A/essai_t23a.py`, `python3 rounds/T23/B/controle_t23b.py`, `python3 rounds/T23/C/essai_t23.py --autotest`.
  Les lancer sur des COPIES si vous modifiez quelque chose ; ne pas écrire dans v10/, F1/ ni les générateurs (le coordinateur
  applique les correctifs retenus).

## Données réelles relevées pour vous (lecture seule, 10/12 ~10 h 25)
- `rounds/T25/data/colonnes_sources.txt` : les 22 listes SharePoint utilisées, nombre d'éléments, colonnes
  (nom interne, nom affiché, type, indexée, obligatoire, choix). `rounds/T25/data/listes_masterplan.txt` : les 60 listes du site.
- `rounds/T25/data/STUDIO_VERIFICATEUR.md` : ce que dit le vérificateur de Studio (formules 65, accessibilité 4 597,
  performances 98, sources de données 25), avec les exemples relevés.
- Données agrégées : `rounds/T23/data/bu_par_bloc.txt`, `rounds/T19/data/` ; décisions `rounds/DECISIONS.md` (A à K) ;
  leçons de Studio `rounds/T23/CONSIGNE.md` (règles 1 à 14) ; historique `rounds/PLAN_NUIT.md` ; T24 `rounds/T24/TR2.md` ;
  journal SharePoint `docs/T12_journal_sharepoint.md`.

## Rôles
- **SP — Expert SharePoint** (`rounds/T25/SP/`, profils `database-reviewer`, `security-reviewer`) : chaque référence de
  l'appli à une liste et à une colonne existe-t-elle avec ce nom (nom affiché vs nom interne, accents, « ? », espaces) et ce
  type (Choice : `.Value` ; Lookup ; Person ; Number vs Text) ? Délégation SharePoint (fonctions et opérateurs délégables sur
  chaque type ; HEL-ISE 57 626 lignes, index présents : Title, Bloc, Item_ID, Created, Modified ; seuil de 5 000 éléments pour
  les filtres non indexés) ; limite de lignes de l'appli (2 000) ; écritures (Patch, Remove, colonnes obligatoires, types,
  journalisation) ; sources déclarées mais inutilisées. Proposer les index utiles SANS les créer.
- **PA — Expert Power Apps** (`rounds/T25/PA/`, profils `silent-failure-hunter`, `code-reviewer`, `architect`) : formules
  (erreurs possibles à l'exécution : division par zéro, Blank, types, Ungroup, UDF, enregistrements typés, variables lues
  avant d'être posées, contexte d'écran, Navigate, références d'un écran à un autre, IfError, Notify), navigation complète
  (chaque bouton mène-t-il quelque part de valide ? chaque écran a-t-il un retour ?), états vides, chargement, mode sombre et
  clair, règles 1 à 14 de Studio, avertissements de délégation (65) : vrais risques ou bruit ?
- **CODE — Expert codage** (`rounds/T25/CODE/`, profils `python-reviewer`, `code-reviewer`, `tdd-guide`, `refactor-cleaner`) :
  écrire un **contrôleur statique complet** de `rounds/T25/app/` (script Python dans votre dossier) qui reproduit au mieux le
  vérificateur de Studio et les règles 1 à 14 : noms uniques, « = » en tête, identifiants inconnus, variables et collections
  posées/lues, formules nommées et UDF inutilisées, contrôles avec OnSelect sans TabIndex ≥ 0 ni AccessibleLabel,
  FocusedBorderThickness, références croisées entre écrans, Char > 255, SetFocus sur non focalisable, médias référencés.
  Sortie : liste chiffrée par règle et par écran. Revue des générateurs (où corriger chaque famille, risque de régression).
- **AP — Accessibilité et performances** (`rounds/T25/AP/`, profils `a11y-architect`, `performance-optimizer`) :
  trier les 4 597 constats d'accessibilité en vrais défauts (contrôle interactif sans étiquette, sans tabulation, sans
  focus visible ; ordre de tabulation) et bruit (décoratif, texte statique) ; dire précisément quoi poser sur quels contrôles
  pour que le vérificateur passe à zéro SANS nuire à l'usage au clavier et au lecteur d'écran (ex. : faut-il vraiment une
  tabulation sur chaque étiquette ? sinon, quelle propriété rend un contrôle décoratif pour Studio ?). Performances : les 98
  avertissements, temps de chargement (Scr_Garde, Scr_LocauxTB, onglet Services lent ~1 min dans Studio), formules lourdes
  par ligne de galerie, collections inutiles, contrôles en trop. Dire ce qui se corrige sans changer le rendu.

## Déroulé
1. **Tour 1** (chacun seul) : `rounds/T25/<RÔLE>/CONSTATS.md`.
2. **Tour 2** (confrontation) : chacun lit les trois autres, répond (accord, désaccord argumenté, doublons fusionnés) et
   écrit `rounds/T25/<RÔLE>/CONFRONTATION.md` avec sa liste finale.
3. Le coordinateur arbitre, applique à la source, régénère, lance tous les essais, colle dans Studio et vérifie.

## Format de chaque constat (obligatoire)
`[RÔLE-n] titre court` — gravité (**bloquant** : erreur ou résultat faux en usage ; **majeur** : défaut visible ou risque réel ;
**mineur** ; **bruit** : signalé par Studio mais sans défaut réel) — preuve (fichier:ligne ou contrôle.propriété, extrait court) —
cause — **correctif précis à la source** (fichier générateur et fonction, ou réglage Studio) — effet visible (aucun / lequel) —
critère d'acceptation vérifiable — risque de régression. Classer du plus grave au moins grave. Finir par un résumé de 10 lignes.
