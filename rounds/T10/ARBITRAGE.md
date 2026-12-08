# T10 — Arbitrage : socle et temps de chargement

Sièges : performance (`performance-optimizer`), socle (`type-design-analyzer`, `code-architect`), données (`database-reviewer`), fiabilité et contradicteur (`silent-failure-hunter`). Ce texte remplace `T7/socle.md` et l'ordre de `T7/ARBITRAGE.md` là où ils diffèrent.

## Constats communs aux quatre sièges
- **Le plus gros coût actuel** : `SCR_chargement_Data_Base` charge tout HEL-ISE (57 244 locaux) en 35 tranches, soit plusieurs minutes (estimation : 35 × 7,3 s). Il disparaît. Heloise s'ouvrira depuis un local, sur l'étage déjà chargé.
- `Scr_ISE` filtre HEL-ISE sur `BU`, qui n'est pas indexée (risque d'erreur au-delà de 5 000 éléments). Remplacé par `StartsWith(Titre, …)`, colonne indexée.
- `StartsWith(BU.Value, …)` sur les extincteurs n'est pas délégable. Remplacé par la collection `colExt` (296 lignes).
- Les écrans d'entretien rechargent les 402 BU à chaque ouverture. Remplacé par `colBU`.
- On ne charge jamais un bloc ni un site entier de locaux : le bloc A de Jolimont dépasse la limite de 2 000 lignes.

## Désaccords et décisions
1. **Ce que charge la page de garde.**
   - Socle : six listes.
   - Performance : quatre listes, puis trois autres après l'ouverture.
   - Fiabilité : trois listes.

   **Décision** : la garde charge quatre listes en parallèle, chacune avec `ShowColumns` : pôles, sites (colonnes courtes), Business Units et extincteurs.
   - Les phases, types de documents et disciplines ne se chargent qu'à la première ouverture de Documents et BIM. Un technicien qui n'y va jamais ne les paie pas.
   - La carte d'identité lit son site au clic : une seule ligne, par `ID`, avec les personnes.
2. **Quand quitter la garde.** Dès que les quatre listes sont là, mais pas avant 2 000 ms : on voit l'essentiel de l'animation, et la garde ne retarde jamais le chargement.
3. **Erreur de chargement.** Chaque branche est protégée par `IfError`. En cas d'échec, la garde reste affichée avec « Chargement impossible : <liste> » et un bouton Réessayer. On n'arrive jamais sur un écran vide qui dirait « 0 site ».
4. **Identité d'un site.** Les codes ne sont pas uniques : CHA apparaît deux fois dans le pôle 2, CHT dans les pôles 1 et 7. `TNav` porte donc toujours le pôle et le site, et les filtres sur les BU utilisent les deux. Changer de pôle efface le site. La carte d'identité lit le site par `ID`.
5. **Coupe.**
   - Le calque du métier se calcule une fois par changement de site ou de métier, puis se range dans une variable.
   - Le dessin ne se recalcule que quand la sélection change.
   - Pas de nombre de locaux par étage sur la coupe : il faudrait 117 requêtes pour Jolimont (voir Q2).
6. **Locaux d'un étage.**
   - Une requête par étage, gardée en cache (`colLocaux` avec `CleEtage`, vidée au-delà de 3 000 lignes).
   - Après une écriture, la ligne du cache est corrigée par `Patch`.
   - « Actualiser » recharge l'étage, ce qui se fait aussi tout seul si l'étage a été lu il y a plus de 10 minutes.
   - L'heure de lecture est affichée.
7. **Liste tronquée.** UDF `Tronquee(n)` (vrai à partir de 2 000 lignes), avec le bandeau « Liste incomplète : choisissez un étage ».
8. **Calque vide.** Des textes distincts pour « aucun extincteur encodé ici », « aucun enregistré dans ce bloc », « 0 en défaut sur n » et « en préparation ». Si un chargement a échoué, on affiche « non chargé », jamais « aucun ».
9. **Changer de métier sur la coupe.** `cmpMenu.OnChoisir` recalcule le calque sur place, sans naviguer vers l'écran déjà ouvert : sinon `OnVisible` ne se relance pas et l'ancien calque reste.
10. **UDT et UDF.** Elles ne sont plus en préversion (mai 2026), mais le réglage « Types définis par l'utilisateur » doit être activé dans NoraH V3. Le socle s'éprouve d'abord par un test témoin sur la garde. Si une UDF `Void` refuse `ClearCollect` ou `Navigate`, le code est mis en ligne par `build.py`.

## Budgets (appli publiée, médiane de 5 essais ; le maximum toléré vaut 1,5 fois le budget)
| Moment | Requêtes | Budget |
|---|---|---|
| Garde → choix du pôle | 4 en parallèle | ≤ 2 500 ms (au plus tôt 2 000 ms) |
| Choix du pôle, choix du site | 0 | ≤ 300 ms |
| Coupe (Incendie), changement de métier sur le même site | 0 | ≤ 500 ms |
| Carte d'identité | 1 (1 ligne) | ≤ 500 ms |
| Étage nouveau | 1 | ≤ 1 500 ms (mesuré : 1 090 ms avec toutes les colonnes) |
| Étage déjà vu | 0 | ≤ 150 ms |
| Recherche par code | 1 | ≤ 1 500 ms |
| Documents, première ouverture | 3 en parallèle | ≤ 1 500 ms |

Mesure : `colMesures` et `Trace` à chaque moment ; `Param("diag")` affiche le chronomètre ; Monitor pour compter les requêtes.

## Ordre de réalisation (remplace T7)
0. **Réglages** : UDT activés, limite de 2 000 lignes, sélection explicite des colonnes ; version nommée « avant-T10 ».
1. **Socle App.Formulas** (`socle.md` §1-2) : UDT `TNav`, `TEtage`, `TBloc`, `TSite`, `TCalque`, `TLigneId`, `TFil` ; UDF pures ; `MenuMetiers` ; pictogrammes des pôles. Tests 2 à 13 sur un écran d'essai jetable.
2. **Scr_Garde** (`StartScreen`) : dessin de la page de garde par UDF, `ChargerReferentiels`, garde d'erreur, chronomètre.
3. **Composants** `cmpMenu`, `cmpEntete` (fil d'Ariane, recherche).
4. **Scr_Pole, Scr_Site.**
5. **Scr_Coupe** : coupe, calque Incendie, carte d'identité.
6. **Étage et local** : Locaux (Scr_ISE) et Incendie (Scr_SIPP_Extincteur) branchés sur `gNav` et `ChargerEtage`.
7. **Entretien** sur `colBU`.
8. **Documents et BIM, Éléments** : référentiels chargés à l'ouverture ; délégation des indices (`ID < n` en local seulement).
9. **Heloise** sans `alldata`.

Chaque étape est enregistrée dans une version avec note, et jamais publiée. Elle passe la recette de `fiabilite.md` §3, sans écriture dans aucune liste.

## Questions pour Anand
- **Q1 (en attente)** : l'import et la création en masse doivent-ils écrire dans HEL-ISE plutôt que dans la liste TETRIS ?
- **Q2 (facultative)** : une colonne `NbLocaux` dans Business Units, remplie chaque nuit par un flux, permettrait d'afficher le nombre de locaux de chaque étage sur la coupe, sans requête de plus (un jour de décalage). Sans elle, ce nombre n'apparaît qu'à l'ouverture de l'étage.
