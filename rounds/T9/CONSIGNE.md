# T9 — B en vert sombre : redessiner la coupe pour qu'elle soit belle

## Décision d'Anand (8 décembre, 15 h 22)
- **B « Ascenseur » est retenu** : colonne « À traiter » toujours visible, étages qu'on choisit comme dans un ascenseur, étage gardé d'un écran à l'autre.
- **« Le design est clairement pas top, à revoir. »** En particulier la coupe des blocs : « l'idée de voir une coupe des blocs me plaît bien, mais le design est clairement pas top ».
- **Thème principal : le vert sombre déjà créé** (capture `reference/theme_sombre_valide.png`). Le thème clair reste au choix, avec un bouton.
- **Pas de plan masse** : il en faudrait pour tous les sites. La coupe reste construite à partir des blocs et de leurs étages (Business Units), pour n'importe quel site.

## Le thème vert sombre (jetons validés)
| Rôle | Couleur |
|---|---|
| En-tête | `#073A43` |
| Fond d'écran | `#0E1B1D` |
| Surface (panneaux) | `#15272A` |
| Trait | `#26393C` ; trait léger `#1E3134` |
| Sélection (fond) | `#173A3C` ; survol `#1B2F32` |
| Encre | `#E4EEEE` ; encre 2 `#A3B8BA` |
| Accent (sélection, liens, onglet actif) | `#5FD0CA` |
| Chaud (échéance, attention) | `#E39A4B` |
| Danger (défaut) | `#F2867D` |
| Champ de recherche | `#DCE6E7` sur en-tête, texte `#0F2A2F` |

Tu peux ajouter des tons intermédiaires de la même famille vert-teal, par exemple pour donner du corps aux bâtiments, mais pas de nouvelle teinte. Contraste du texte ≥ 4,5:1, des éléments graphiques porteurs d'information ≥ 3:1.

## Point de départ
- Planches B finales du tour 4 : `reference/B_*.dc.html`.
- Captures de ces planches : `reference/tour4_B_*.png`.
- Leur direction : `reference/B_direction.md`.

Tout ce qui marche est à garder :
- les parcours des trois tâches (`../T8/eval-rubric.md`) ;
- la recherche ;
- « Écrire, c'est relire » ;
- le rouge rare ;
- `TabIndex` 0 partout ;
- aucune ligne inventée.

## Ce qui ne va pas, et que tu dois résoudre
- **La coupe ressemble à un dessin technique filaire** : des boîtes à contour fin sur fond blanc, un « schéma propre » sans présence. Elle doit devenir belle, avec du corps et de la profondeur, et rester lisible et sobre.
- **Restes connus** : la mini-élévation en barres dans l'en-tête des écrans de travail, et la terre hachurée sur toute la largeur.
- **L'ensemble manque de finition**. À soigner :
  - le rythme et les espacements ;
  - la typographie (Segoe UI, mais avec une vraie hiérarchie) ;
  - la qualité des états (choisi, survol, défaut) ;
  - des boutons de navigation en SVG animés, sobres, joués une fois.

## Contraintes inchangées
- Tout doit être faisable en Power Apps canevas, avec les mêmes règles que `../T8/CONSIGNE.md` :
  - un dessin = un SVG statique dans une Image ;
  - les zones cliquables sont des boutons transparents posés dessus ;
  - pas de survol sur une Image ;
  - une seule animation par écran, jouée une fois, coupée par `gAnim`.
- **Données** : uniquement `DONNEES_REELLES.md`. La coupe doit marcher pour un site de 3 blocs comme pour Jolimont (23 blocs dessinables).
- **Zéro « slop »**. La liste éliminatoire est dans `../T8/eval-rubric.md`. Rappel : pas de dégradés, pas de lueur ou de néon (piège classique du thème sombre), pas d'ombres portées, pas de verre.

## Livrables (dans ton dossier `V1/` ou `V2/`)
- `direction.md` (≤ 400 mots) : l'idée visuelle de la coupe en une phrase, pourquoi elle est belle et lisible, sa traduction en SVG Power Apps (taille estimée, ce qui varie selon le site).
- Trois planches **en thème vert sombre**, 1366 × 768, interactives, au format `R_*.dc.html` : `Vx_Accueil.dc.html`, `Vx_Etage.dc.html`, `Vx_Local.dc.html`.
- Un bouton « Thème clair » visible. Il n'a pas besoin de mener à une planche claire.
- Fichiers de 40 ko au plus ; rien hors de ton dossier.
