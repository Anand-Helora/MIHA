# Proposition B — « L'ascenseur »

**L'idée.** On choisit son étage comme dans un ascenseur : on touche un bloc sur l'élévation de Jolimont, ses étages s'alignent à côté, à la hauteur du dessin, et l'étage choisi devient le sujet de chaque écran.

## Trois publics, aucun profil
L'appli demande *où*, puis *quoi*, sans savoir qui l'ouvre.
- **Technicien.** Un bloc s'ouvre sur son rez-de-chaussée. Le chemin : Locaux · 201, puis 013, puis Noter un constat. Par la recherche : `A/N00/013` mène directement à la fiche.
- **SIPP.** « Bloc A · S-3, 15 en défaut sur 19 » est en tête de « À traiter », sans clic. Puis : bloc A, Extincteurs, première ligne.
- **Anand.** Locaux et Extincteurs sont deux onglets du même étage. Ses outils sont nommés dans Modules.

## Rejeté de la proposition 2
- **Les barres rouges.** Ici, un ensemble bâti : silhouette en trait fort, joints fins, sous-sols pris dans la terre hachurée.
- **« 2 / 3 »**, qui devient « 2 en défaut sur 3 ».
- **Le rouge en aplat.** Il ne reste que dans le compteur, le statut de la fiche et la colonne Extincteurs.
- **Le texte de 11 px.** Le texte passe à 13-15 px.

## Traduction Power Apps
- **`galBlocs`** : 23 cellules de 40 px, issues de Business Units. Chaque cellule contient :
  - une Image `SvgTour` de 0,4 à 0,8 ko ; le mur est fort s'il est exposé, fin s'il est partagé ;
  - deux Labels ;
  - un Button transparent, avec HoverFill et un AccessibleLabel qui dit « choisi » ; son `OnSelect` fait `Set(gCtx; …)` puis `SetFocus` sur « Locaux », hors galerie.
- **Terre et sol** : une Image statique et un Rectangle de 2 px.
- **`cmpCoupe`** (socle T7) :
  - galerie verticale de lignes de 36 px, calée sur le sol ;
  - N01b et N02b en second bouton de leur ligne ;
  - une Image `SvgTour` de 32 px ;
  - un Combobox pour les 23 blocs.
- **Lieu** : une mini-élévation (Image de 1,4 ko) sous un Button qui ramène à l'accueil ; des onglets en Buttons avec un Rectangle.
- **Listes** : galeries, et la fiche en conteneur.
- **Écriture** en trois temps : saisie, relecture Avant → Après, `Patch`.
- **Recherche** : « 013 » seul n'est accepté que si un étage est en contexte ; sinon `A/N00/013`, `A/S-3` ou `EXTIN03`.
- **Animation** : un seul SVG animé par écran, sans `<style>` si `gAnim` est faux.
- **Dans la maquette**, `gCtx` est simulé par `sessionStorage`.

## Trois choses retirées au tour 1
1. Les tuiles « À traiter » à gros chiffres, remplacées par des lignes.
2. Le cadre photo vide et les champs qui répétaient l'en-tête de la fiche.
3. Le rail de modules à icônes.

## Tour 3 : ce qui a changé
- **23 blocs dessinés sur 920 px, sans défilement.** Murs exposés à 1,5 px, joints à 1 px, terre hachurée, ▼ N00.
- **Fenêtres et chiffres sur les toits supprimés.** Les défauts passent dans une rangée « En défaut » sous les lettres.
- **Pris à A** :
  - le trait sobre ;
  - le classement « À traiter » dans la colonne libre ;
  - la recherche qui ouvre la fiche ;
  - la mini-élévation de Jolimont sur les écrans de travail.
- **Rouge rare.** Les étages sans défaut s'affichent en gris.
- **Rien d'inerte.** Le thème, le choix du site, « Joindre une photo » et la barre de modules en double sont retirés. Le filtre, Contrôler et Demander un changement agissent.
- **Écrire, c'est relire**, pour le contrôle comme pour le constat : le bouton reste grisé tant que rien n'a changé.
- **S-3 du bloc A** : « 15 en défaut sur 19 », sans ligne inventée.
- **Clavier** : focus blanc sur l'en-tête teal.

## Tour 4
- **Élévation** : une seule silhouette sur fond blanc (contour de 2 px `#0F2A2F`, joints de 1 px `#B5C4C6`, dalles sur le bloc choisi seulement). La lettre est posée dans chaque bâtiment, en signalétique. Six repères rouges de 6 px marquent les étages du classement. Aucun chiffre dans le dessin ; la rangée de chiffres et le surlignage de colonne sont supprimés.
- **Tour de travail** : cases blanches, contour de 1,5 px `#0F2A2F`, seul l'étage choisi en `#044550`. « rez » est retiré.
- **Clavier** : `TabIndex` 0 sur chaque bloc et chaque étage, sans aucune navigation aux flèches. Après un choix, le focus va sur « Locaux » ou « Extincteurs ».
