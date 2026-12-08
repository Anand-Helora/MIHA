# Table ronde 10 — Socle et temps de chargement (avant le code)

## Pourquoi cette table
Anand (8 décembre, 18 h) : « J'ai vraiment peur pour les temps de chargement. Il faut optimiser au max. » Il demande aussi d'utiliser largement les fonctions définies par l'utilisateur (UDF) et les types définis par l'utilisateur (UDT). Le code commence juste après cette table : ce que tu proposes sera construit tel quel.

## La nouvelle architecture (validée, prioritaire sur T7)
- `rounds/DECISIONS.md`, sections H et suivantes ; tableau blanc décrit dans `rounds/T10/architecture.md`.
- Page de garde animée (pendant le chargement des référentiels) → menu de gauche réduit aux icônes (composant `cmpMenu`) → pour chaque métier (Locaux, Sécurité incendie, Entretien, Maintenance, Environnement) : écran 1 choix du pôle, écran 2 choix du site, puis **la même coupe du site** avec les informations du métier, puis étage, puis local ou objet. Le site reste choisi quand on change de métier. Documents et BIM, Éléments : pages directes. Recherche par code en en-tête (va droit au local). Carte d'identité du site (Liste des sites) sur la coupe.
- Maquette de référence (planches N_*) : `maquette/project/N_Garde.dc.html`, `N_Pole.dc.html`, `N_Site.dc.html`, `N_Coupe.dc.html` (leur JS montre exactement les données affichées par écran).

## Données et mesures réelles
- `rounds/DONNEES_REELLES.md` (lis tout) : HEL-ISE 57 244 locaux (index : Titre, Bloc, Item_ID, Créé, Modifié) ; Business Units 402 lignes ; Liste des sites 108 ; Liste des pôles 8 ; Helora - Extincteurs 296 (tous à CHJ).
- Mesures du 8 décembre (Studio, aperçu) : `ClearCollect` de HEL-ISE `StartsWith(Titre, "CHJ/A/")` → 2 000 lignes **tronquées** en 7 321 ms ; `StartsWith(Titre, "CHJ/A/N00/")` → 201 lignes en 1 090 ms. Limite de lignes de l'appli : 2 000. Verdict Data Grid : galerie (`rounds/T7/essai_grille/VERDICT.md`).
- Écran menu actuel : `Concurrent` de 6 `ClearCollect` (pôles, sites, BU, phases, types de documents, disciplines) au premier affichage. Les écrans d'entretien rechargent les 402 BU à chaque ouverture (`Mes_Plateau`).

## Pièces
- Socle prévu (à réviser) : `rounds/T7/socle.md`, `rounds/T7/ARBITRAGE.md`, `rounds/T7/plan.md`, `rounds/T7/fiabilite.md`.
- Code V3 : `v3/App.Formulas.en.pfx` (socle actuel : palettes, `IcoSvg`, `RailSvg`, `MenuSections`…), `v3/screens/*.pa.yaml`.
- Contraintes de mise en œuvre : `rounds/CONTEXTE.md` § « Contraintes techniques ». La barre de formule de Studio est en **locale FR** (`;` et `;;`). Un écran se colle en YAML (syntaxe en-US).
- ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`. **Ton siège t'indique l'agent ECC à lire et appliquer.**

## Règles
- Aucune liste SharePoint modifiée sans l'accord d'Anand (un index à ajouter = une question pour lui, avec le gain attendu).
- TETRIS, dans l'appli, c'est HEL-ISE : aucune écriture d'essai.
- Aucune donnée inventée ; une estimation est marquée comme telle, avec la mesure qui la vérifiera.
- Tout doit être faisable en Power Apps canevas aujourd'hui. Si une fonctionnalité est en préversion (UDF à effets, UDT, chargement différé…), dis-le et donne le repli.

## Ce que tu rends
`rounds/T10/<siege>.md`, français, **900 mots maximum**, au format de ton siège. Toujours : l'ECC appliqué (2 lignes), des éléments vérifiables (budgets en ms, critères d'acceptation, mesures), aucune généralité.
Lecture seule hors de `rounds/T10/`. Budget ~25 appels d'outils. Message final de 60 mots au plus.
