# T8 — Grille d'évaluation

Chaque critère est noté de 1 à 10. On justifie chaque note par ce qu'on voit sur une capture ou dans le fichier, pas par une intention. Un 7 veut dire « je le livrerais ». Un 9 est rare.

| Critère | Poids | Ce qu'on regarde |
|---|---|---|
| Tâches terrain | 30 % | Les trois tâches ci-dessous : nombre de clics, hésitations, risque de se tromper, sans aucune explication préalable |
| Orientation | 15 % | Je sais où je suis dans Jolimont, et je reconnais le bloc et l'étage sans décoder |
| Lisibilité et hiérarchie | 15 % | Ce qui demande une action saute aux yeux, le reste se tait ; taille du texte, densité, contraste des niveaux |
| Qualité visuelle | 15 % | Personnalité, finition, aucun « slop », justesse des proportions et des espaces |
| Cohérence | 10 % | Même langage entre l'accueil, l'étage et le local ; cohérent avec Helora |
| Faisabilité Power Apps | 15 % | Contrôles réels, SVG raisonnables, zones cliquables possibles, performance |

**Score** = somme des notes × poids. **Seuil : 7,0.**

**Vetos** (le score ne compte pas tant qu'ils ne sont pas levés) :
- Accessibilité : texte sous 4,5:1 de contraste ; information portée par la couleur seule ; chemin clavier impossible ; information présente seulement dans un SVG.
- Slop (exigence d'Anand, éliminatoire) : dégradés, verre dépoli, ombres douces partout, coins très arrondis partout, cartes imbriquées, badges pilule à chaque ligne, tuiles KPI à chiffre géant, icônes génériques en tête de ligne, sous-titres décoratifs, violet ou bleu « IA », illustrations vides, emoji, allure de gabarit Tailwind ou Dribbble. Le critique cite chaque cas trouvé.
- Faisabilité : un élément impossible à construire dans une appli canevas (zones cliquables dans un SVG unique, 3D, survol sur Image, animations en boucle…), ou une donnée inventée.

## Les trois tâches (l'appli ne sait pas qui vous êtes)
1. **Technicien.** « Je suis au rez-de-chaussée du bloc A (N00). J'ouvre le local 013, le couloir USI, pour y noter un constat. »
2. **SIPP.** « Combien d'extincteurs sont en défaut au S-3 du bloc A ? (réponse attendue : 15 sur 19) Puis j'ouvre le premier extincteur en défaut du rez-de-chaussée (N00), seul étage dont les lignes sont relevées. » Une ligne inventée pour le S-3 compte comme une faute.
3. **Anand.** « Depuis l'accueil, je vais à l'inventaire du N00 du bloc A, puis aux extincteurs du même étage, sans perdre l'étage. »

Pour chaque tâche : le chemin pas à pas, le nombre de clics, chaque endroit où un utilisateur pourrait hésiter, et une note.

## Format de rendu
`T8/critiques/<rôle>_<tour>.md` : tableau des notes par proposition (A, B), score pondéré, vetos, les 3 défauts les plus graves avec la correction précise attendue, et ce qu'il faut garder absolument.
