# A · « Planche » (direction plan)

**L'idée.** NoraH se lit comme une planche d'architecte. L'accueil est l'élévation schématique des 23 blocs de Jolimont : blocs mitoyens et acrotères, sol avec ▼, sous-sols dans la terre hachurée. Les étages du bloc choisi s'alignent à côté du dessin. Chaque écran de travail porte la coupe de ce bloc, dessinée de la même façon, et la silhouette du site.

## Tour 3 : ce qui a changé
- **Les 23 blocs sur 1366 px, sans défilement.**
  - Retirés : fenêtres, axe, chiffres sous les blocs, cote.
  - Blocs mitoyens. M, P et ZL, enterrés, flottent dans la terre.
- **Pris à B.**
  - Les étages alignés sur le dessin, reliés au bloc par un trait de niveau.
  - Le rez-de-chaussée choisi d'office et les noms en clair (« 3e sous-sol »).
  - Les modules en mots, le texte de 14 px, des boutons qui nomment leur cible.
- **« À traiter » en un seul bloc.**
  - 172 ouvre le classement des étages.
  - 121 ouvre les étages marqués expirés.
  - 4 ouvre les locaux modifiés, tous sites.
  - 295 reste une simple phrase.
- **S-3 sans ligne inventée** : « 15 en défaut sur 19 », puis un bouton vers le rez-de-chaussée détaillé.
- **Rouge rare** : titre, compteur, statut de fiche, colonne Extincteurs.
- **Écrire, c'est relire** pour contrôle et constat : bouton grisé, puis Avant → Après.
- **Plus de commande inerte.** « 013 » n'est accepté que dans un étage ouvert. Le focus va à l'étage choisi ; il est blanc dans l'en-tête.

## Tour 4
- **Une seule silhouette** : contour de 2 px, joints de 1 px `#B5C4C6`, dalles fines, sans acrotère. Les lettres sont dans les bâtiments, au rez-de-chaussée.
- **Le dessin dit où** : six repères rouges de 6 px marquent les étages du classement, sans aucun chiffre. Tant qu'aucun bloc n'est choisi, « À traiter » occupe la colonne de droite, et l'accueil n'a plus qu'une consigne.
- **Trait de niveau et écrans de travail** : sur l'accueil, le trait s'arrête au bord du bâti. Au S-3, la colonne fiche est masquée. Le sous-titre du Local tient sur une ligne.

## Pour les trois publics
- **Technicien** : bloc A, « Ouvrir les 201 locaux du rez-de-chaussée », 013, « Noter un constat sur 013 ». Soit 4 clics.
- **SIPP** : « Bloc A · 3e sous-sol, 15 en défaut sur 19 » se lit sans clic. On ouvre ensuite le rez-de-chaussée, puis EXTIN01.
- **Anand** : bloc A, Locaux, Extincteurs (en-tête) : 3 clics, étage gardé.

## Traduction Power Apps
- **Élévation** : galerie horizontale de 42 px par bloc. Chaque gabarit porte une Image `BlocSvg` (sans texte, statique), un Label (lettre) et un Button transparent dont l'`AccessibleLabel` inclut « choisi ».
- **Étages alignés** : galerie de 28 px dont le `Y` suit le sol. Le trait de niveau est un Rectangle.
- **`cmpCoupe`** (socle T7) : Image du bloc plus galerie de 34 px.
- **Repérage** : Image `SiteSvg` sous un Button.
- **Filtres** : Buttons soulignés d'un Rectangle, sans Tab list.
- **Listes** : galeries. La colonne Extincteurs est stylée par cellule.
- **Contexte** : `gCtx` posé à chaque choix. La recherche passe par `Repere()`.
- **Animation** : un seul SVG animé par écran, joué une fois et coupé par `gAnim`.

## Limites de la maquette
- **Données** : 10 locaux et 4 extincteurs sont détaillés, tous au rez-de-chaussée du bloc A. Ailleurs, la maquette affiche les effectifs, et le manque est dit.
- **Contexte entre planches** : il passe par `sessionStorage`.
