# T14 — Arbitrage de l'architecte (9 décembre 2026)

Deux tours : propositions programmées séparément (A performance, B calcul dans les contrôles), puis revue croisée
(`A/CONFRONTATION.md`, `B/CONFRONTATION.md`). Les deux tables retiennent l'essentiel de l'autre ; seuls l'ordre de fusion et
deux détails divergent. Tranché ici sans 3e tour.

## Panneau de droite (Influences)
Non reproduit. Anand (11 h 22) précise son parcours (Modifier, nouvelle valeur, Relire, Valider) et choisit de **garder** le
comportement actuel après écriture. Aucun changement ; seul le temps de ce parcours est visé.

## Retenu
1. **A1** cache de la fiche par local, 10 min, avec toutes les invalidations de A (entrée de Relire et d'Utilisation, relecture
   d'étage ×3, « Réécrire le journal »). Limite assumée et dite à Anand : un changement fait par un autre utilisateur peut
   apparaître jusqu'à 10 min plus tard (même règle que la liste de l'étage).
2. **A5** lectures en parallèle (projet dans le `Concurrent` de la fiche ; 6 référentiels d'Éléments).
3. **A6** pas de relecture de ce qui vient d'être lu (Influences et Éléments), **avec délai de 10 min** ; remplace B6.
4. **B1** clé d'étage `gEtageVu` au lieu de `gNav` dans les listes, **y compris la liste de gauche de Scr_Local** (plutôt que
   `colLocEtage` de A2) : pas de collection en plus ni de signature à invalider, et la liste reste liée à `colLocaux`, donc à jour
   après une écriture. `gEtageVu` posé aussi quand l'étage est en cache (garde `If(gEtageVu <> k, …)`). `NumLoc` de B7 retenu.
5. **B2 = gLoc de A** : une seule écriture.
6. **A3** mise à jour en place de `colFiche`, en dernier, **avec `colRub`** (correction de B, risque 1) : `nt`/`nv` sortent de
   `colFiche` ; `colRub` (5 lignes) est reconstruite après chaque construction ou mise à jour ; les titres de rubrique lisent
   `LookUp(colRub, …)`. Le `Switch` de mise à jour rend exactement le même texte que la première construction (`A._lire`).
7. **B3** `gBlocs` et `gPlan` recalculés seulement si la clé change.
8. **B4** `colFamRef` + `Prem`, une seule source de texte pour Local et Influences (remplace A4).
9. **B5** `gOpts`, **B7** les `With`.

## Rejeté ou reporté
- A2 (`colLocEtage`, `gLocEtageSig`) et A4 (`colRefFam`) : remplacés par B1 et B4.
- Sortir le local de `gNav` (`gLocal`) pour que Scr_Coupe ne recalcule plus ~40 formules à chaque clic : reporté, à décider
  après mesure de la fusion.
- OnVisible de Scr_Local réduit à `Select(loc_btnExtra)` (proposition B pour T15) : reporté.

## Fusion (programmation doublée)
Base **optim_a.py** (il réécrit les chaînes longues en bloc ; les remplacements fins de B s'y greffent plus sûrement que
l'inverse). **B écrit** `rounds/T14/F/optim.py` + `essai.py` (contrôles de A : propriétés visuelles, Concurrent, invalidations ;
estimation de B), **A relit** ce code et le fait tourner. Puis revue indépendante ECC code-reviewer, puis mesure en aperçu.

## Tests en aperçu (architecte)
Sonde du fil principal, CHJ/A/N00/001, mêmes gestes qu'au départ :
clic 001 → 002 (départ ≈ 55 s) ; Local → Éléments (≈ 10 s) ; Éléments → Local (≈ 18 s) ; Local → Influences (≈ 4 s).
Puis contrôles : 3 locaux de la liste (titres, compteurs de rubrique, surlignage) ; Étage → autre étage → local ; Éléments, voisin ;
Influences, Modifier, Relire, « Revenir à la saisie » (aucune écriture d'essai hors locaux de test).
