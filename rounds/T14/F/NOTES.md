# T14, fusion F (B écrit, A relit)

Fichiers : `optim.py` (`ecran`, `formules`), `essai.py`. Le module est autonome : il n'importe que `a_t13`, déjà chargé par `tools/miha_t13.py`.
Lancer : `python3 rounds/T14/F/essai.py` → **Résultat : OK**. Corrections des revues appliquées : C1, `gFicheMod`, I1, `Select(loc_btnExtra)`, M1, M2, D1, D2, D3 ; chacune a son contrôle dans essai.py. Il vérifie :
- contrôles et propriétés identiques ;
- les formules visuelles réécrites, qui sont dans une liste fermée ;
- fxcheck, conversion française, Concurrent ;
- les caches et invalidations ;
- le panneau d'Influences, inchangé.
Base : `optim_a.py`. Greffes de B selon ARBITRAGE.md. A2 (`colLocEtage`) et A4 (`colRefFam`) ne sont pas repris.

## Ce qui est appliqué, et où
| Repère | Écran / endroit | Effet |
|---|---|---|
| A1 cache de fiche 10 min | Scr_Local.OnVisible (chemin rapide) ; `loc_btnExtra`, `loc_btnVoir` posent `gFicheCle` | Pas de relecture au retour d'Influences ou d'Éléments sur le même local. |
| A1 invalidations | entrée de Scr_Relire et de Scr_Utilisation ; relecture d'étage (×3 sur Scr_Local, ×3 sur Scr_Etage : C1) ; « Réécrire le journal » (Influences) | `gFicheCle`, `gInflCle` vidés. `loc_lblRejouer` relit déjà via `loc_btnExtra`. |
| C1 garde-fou `gFicheMod` | `CLE_OK` (×3) ; condition du chemin rapide | Le chemin rapide est refusé si le `'Modifié'` du local dans `colLocaux` a bougé : la fiche, la base du conflit et l'« Avant » viennent toujours de la même lecture. |
| D1 | condition du chemin rapide | Il faut aussi `gInflCle = local` : après une lecture d'influences ratée, la fiche relit. |
| M1 `gProjCle` | branche « projet » du Concurrent (×3), `CLE_OK` | Si « Liste des projets » ne répond pas, la fiche n'est pas mise en cache, et la visite suivante réessaie. |
| I1 | `loc_btnCharger` (Actualiser) | Il repose `gLoc`, puis `Select(loc_btnExtra)` : la fiche est reconstruite par le chemin lent (`gFicheCle` déjà vidé). Un seul `Set(gCharge, "")` est fait avant le `Select`, et `loc_btnExtra` pose puis ferme son propre voile. Remarque : rien ne fait `Select(loc_btnCharger)` dans le YAML actuel. |
| A3 + colRub | 3 chaînes de Scr_Local ; `loc_lblVal` (texte, couleur), `loc_rectRempli` (largeur, visible) | colFiche mise à jour en place (2 `UpdateIf`). `colRub` (6 lignes, une par rubrique ; D3) est reconstruite juste après. Hors modification, les titres lisent `colRub`. |
| A5 parallèle | Concurrent de la fiche (projet ajouté) ; Scr_Elements (6 référentiels) | Une variable par branche, pas d'`UpdateContext`. |
| A6 (10 min) | Scr_Influences.OnVisible (`gInflCle`) ; Scr_Elements.OnVisible (`gElemCle`) ; D2 : `ele_lblVoisin` pose la clé du voisin lu | Pas de relecture de ce que la fiche vient de lire. |
| B1 `gEtageVu` | Scr_Local : liste de gauche (+ `NumLoc`), compteur ; Scr_Etage : 9 formules ; `ele_galVoisins` ; `uti_ddTous` | Un clic sur un local ne recalcule plus ni ne redessine les listes d'étage. `gEtageVu` est posé même quand l'étage est en cache (`If(gEtageVu <> …)`). M2 : sur Scr_Etage, il est posé aussi dès le début de la lecture (après `Set(gCleEtage, k)`, ×3). |
| B2 `gLoc` | 3 chaînes, `loc_lblTitre`, `loc_lblSousT`, colFiche | Un seul `LookUp(colLocaux)` par local. |
| B3 | `gBlocs` (Local, Étage, Coupe), `gPlan` (Local, Étage) | Recalculés seulement si le site ou l'étage change. |
| B4 `colFamRef` + `Prem` | même texte pour Local (×3) et Influences (×2) ; lignes de `inf_galFam` et `fic_galLignes` | Partie fixe des familles RGIE calculée une fois ; plus de `Min(Filter)` par ligne. |
| B5 `gOpts` | première construction de colFiche | `Choices` évalués une fois par session. |
| B7 `With` | `loc_lblAction`, `inf_lblAction`, `inf_lblFeuilleT/S`, `inf_imgRadio`, `inf_lblVTag` | Le même calcul n'est fait qu'une fois par formule. |

## Estimation (essai.py, tailles supposées, non mesurée)
- Clic sur un autre local, formules réactives de tous les écrans chargés : 37 581 → 19 525 opérations. Scr_Etage : 3 911 → 645 ; Scr_Local : 23 083 → 8 736.
- Chaîne du clic :
  - `LookUp(colLocaux)` : 27 000 → 3 000 ;
  - `colInflAff` : 6 529 → 2 329 ;
  - colFiche : n'est plus recréée (39 cellules et leurs contrôles), seulement mise à jour.
- Restent recalculés à chaque clic : Scr_Coupe (~40 formules sur `gNav`, reporté), `ele_lblSous`, `bor_lblLocal`.

## Limites assumées
- Un changement fait par un autre utilisateur peut apparaître jusqu'à 10 min plus tard (fiche, influences, éléments), comme pour la liste d'étage.
- OnVisible de Scr_Local : 9 960 → 13 224 caractères.
- « Revenir à la saisie » depuis Relire vide le cache de fiche : la visite suivante relira tout. C'est un coût, pas un défaut.

## Tests en aperçu (dans l'ordre)
1. Sonde du fil principal, CHJ/A/N00/001. Mesurer : clic 001 → 002 (≈ 55 s au départ) ; Local → Éléments (≈ 10 s) ; Éléments → Local (≈ 18 s) ; Local → Influences (≈ 4 s).
2. Cliquer trois locaux de la liste. Vérifier le titre, le sous-titre, le numéro, le surlignage, « N locaux à l'étage » et les compteurs de rubrique « 3 / 5 » avec leur barre. Comparer un local sans projet et un local avec des choix vides.
3. Défilement de la fiche quand on change de local : avec la mise à jour sur place, la position est gardée. Si l'écart gêne, ajouter `Reset(loc_galFiche)`.
4. Étage → autre bloc ou autre niveau → local ; recherche « A +1 » depuis la fiche. La liste de gauche doit être celle du bon étage.
5. Fiche : Modifier → Relire → « Revenir à la saisie » : la saisie est gardée. Modifier → Annuler : les valeurs d'origine reviennent.
6. Influences : Modifier, AH → AH2, Relire, « Revenir à la saisie » : la modification est gardée. Sur des locaux de test seulement : écrire, puis vérifier la valeur au retour et le résumé sur la fiche.
7. Éléments : première visite (garanties, fiches, listing PDF), puis un voisin, puis retour à la fiche. Hors réseau : le message d'erreur doit rester le même.
8. C1 : ouvrir le local A, faire modifier A par un autre compte, puis Étage → Actualiser → A : la fiche montre la nouvelle valeur. Sur un local de test, écrire ensuite : aucun conflit fantôme, « Avant » juste.
9. D1 : sur Influences, couper le réseau (mode avion) puis revenir à la fiche : elle relit, et la tuile des influences reste juste.
10. D2 : Éléments → voisin → listing (Bordereau) → retour : pas de nouvelle lecture des éléments.
