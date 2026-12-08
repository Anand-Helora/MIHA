# T8 — Bilan du tour 3

| Critère (poids) | A t1 | **A t3** | B t1 | **B t3** |
|---|---|---|---|---|
| Tâches terrain (30 %) | 7 | **8** | 5 | **7,5** |
| Orientation (15 %) | 7 | **8** | 7 | **7** |
| Lisibilité, qualité, cohérence (40 %) | 5,9 | **7,1** | 6,1 | **6,8** |
| Faisabilité Power Apps (15 %) | 6 | **8** | 7 | **8** |
| **Score pondéré** | 6,4 | **7,6** | 6,1 | **7,2** |
| Veto accessibilité | passe | **passe** | passe | **veto levable** (un seul arrêt de tabulation, flèches impossibles en Power Apps : `TabIndex` 0 partout) |
| Veto faisabilité | levable | **passe** | levable | **passe** |

Les deux passent le seuil de 7. A est devant sur le terrain et l'orientation. B garde une colonne droite toujours utile et des onglets d'étage plus clairs.

## Le point qui reste ouvert : l'accueil
Le critique design et l'évaluateur terrain concluent tous les deux que l'élévation à 23 colonnes alignées se lit encore comme un histogramme. C'est précisément l'écran qu'Anand a commenté. Les écrans de travail, eux, sont un vrai progrès.

D'où un **tour 4 de finition, limité à l'élévation**, sur la recette du critique design :
1. Une seule silhouette :
   - contour de 2 px `#0F2A2F` pour l'ensemble ;
   - joints de 1 px `#B5C4C6` entre blocs ;
   - dalles fines ou seulement sur le bloc choisi ;
   - pas d'acrotère.
2. Les lettres dans les bâtiments, juste au-dessus du sol, en 13 px semi-gras, comme une signalétique. Plus de rangée de lettres sous la base.
3. Le dessin dit où, le classement dit combien : six repères rouges de 6 px aux étages du classement, aucun chiffre dans le dessin.

Plus les trois dernières corrections de chacun (`design_t3.md`) et, pour B, `TabIndex` 0 partout.

## Limite de fond, à soumettre à Anand
Sans géométrie réelle, le dessin du site restera un schéma : des blocs rangés par ordre alphabétique, dont la hauteur est leur nombre de niveaux. Si Anand peut fournir un plan masse ou une élévation de Jolimont (export de son modèle Revit, DWG ou PDF), les blocs prendraient leur vraie forme et leur vraie place. C'est ce qui ferait passer l'accueil de « schéma propre » à « c'est Jolimont ».
