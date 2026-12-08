# Étape 0c : essai Data Grid, verdict

Le 8 décembre 2026, dans Studio, sur l'écran jetable `Scr_EssaiGrille`.
- Contrôle : ModernDataGrid@1.8.0.
- Items : `colEssaiLocaux`.
- Colonnes : Titre, Nom local, Service, Surface, Type de local.
- Aperçu : tablette iPad Pro 12,9".

L'écran a été supprimé après l'essai. Version enregistrée avec une note ; rien n'a été publié.

## Mesures

| Essai | Résultat |
|---|---|
| Charger tout le bloc A de CHJ (`StartsWith(Titre, "CHJ/A/")`) | 2 000 lignes en 7 321 ms. Le plafond est atteint et la liste est tronquée, sans message. |
| Charger un seul étage (`StartsWith(Titre, "CHJ/A/N00/")`) | 201 lignes en 1 090 ms |
| Sélection à la souris | Fonctionne : `DataGrid1.Selected.Titre` renvoie la bonne ligne. |
| Clavier (Tab, flèches, Espace) | Aucun anneau de focus visible. Les flèches font défiler sans déplacer la sélection. Résultat non concluant, car mes touches sont simulées. |
| Thème clair | Lisible. La ligne sélectionnée ne se voit qu'à sa case cochée. |
| Thème sombre, `Fill = gPal.Surface` et `Color = gPal.Encre` | Les lignes sont lisibles, mais la **ligne sélectionnée reste blanche avec un texte clair, donc illisible**. Aucune propriété ne règle la couleur de sélection. `BasePaletteColor` ne change que la case à cocher. |
| Surface | Le séparateur affiché est un point (`6.5`), pas une virgule. |
| Largeur des colonnes | Les colonnes sont fixes : la moitié droite de la grille reste vide. |

Captures : `clair_2000.jpg`, `sombre_selection.png`.

## Verdict
**Galerie.** Le thème sombre est le thème principal, et la Data Grid y rend la ligne choisie illisible. On ne peut pas le corriger depuis l'app. Le repli en galerie avait été accepté en principe ; il s'applique aux étapes 4, 6 et 7.

La Data Grid reste possible pour un écran d'administration qui ne s'affiche qu'en clair. Ce n'est pas prévu.

## Conséquence pour le socle (étape 1)
- `colLocaux` ne se charge qu'**à l'étage** : le préfixe doit être celui d'un BU.
- Un site ou un bloc dépasse 2 000 locaux. Pour eux, la galerie lit `HEL-ISE` directement, en requête déléguée, sans collection, ou bien on demande de choisir un étage.
- Une collection qui atteint 2 000 lignes affiche un avertissement : « liste tronquée, précisez l'étage ».
