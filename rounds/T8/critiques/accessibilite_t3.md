# Accessibilité, tour 3 (arbitre)

Méthode : contrastes recalculés. Documentation Microsoft : le canevas ne capte aucune touche (flèches, Échap), et `SetFocus` ne vise rien dans une galerie ou un conteneur.

## A « Planche » : PASSE

Points du tour 1 :
- **Focus de l'en-tête** : blanc intérieur, 10,65:1. Levé.
- **État « choisi »** : dans les noms des blocs et des étages ; « ouvert » pour les lignes. Levé.
- **Chemin clavier** : le focus va à l'étage choisi, puis 4 Tab mènent à « Ouvrir les 201 locaux ». Levé dans la maquette.
  - Dans Power Apps, l'étage (galerie) échappe à `SetFocus` : viser plutôt ce bouton. Sinon, le chemin reste possible mais long.

Nouvelles couleurs : 172 rouge sur file choisie `#E6F4F3` 5,79:1, liseré `#044550` 9,43:1, indication `#4A6166` 6,58:1. Sous 3:1, seulement des décors : dalles `#9DB0B2` 2,26:1, hachure `#B5C4C6` 1,80:1. Chaque étage est nommé en texte.

Reste, non bloquant :
- en Power Apps, le focus `#044550` sur l'étage choisi `#044550` donne 1:1 : le mettre en blanc ;
- les filtres et les files « À traiter » n'ont pas d'état dans leur nom.

## B « L'ascenseur » : VETO

Points du tour 1 :
- **Focus de l'en-tête** : blanc 10,65:1, `#0F2A2F` ailleurs 15,08:1. Levé.
- **État « choisi »** : présent dans les noms. Levé.
- **Fenêtre « Choisir un bloc »** : remplacée par une liste déroulante libellée « Bloc ». Levé.
- **Chemin clavier : VETO.**
  - Les blocs (Accueil) et les étages (trois planches) n'ont qu'un arrêt de tabulation (`tabindex` -1 ailleurs) ; le reste se fait aux flèches.
  - Power Apps ne capte pas les flèches : construit ainsi, aucun autre bloc ni étage n'est joignable au clavier.

  Pour lever le veto :
  1. `TabIndex` 0 sur chaque bouton de bloc et d'étage ;
  2. retirer les flèches de la maquette et de `direction.md` ;
  3. faire `SetFocus` sur « Locaux » (hors galerie et conteneur) plutôt que sur l'étage.

Nouvelles couleurs : `#4A6166` sur bande `#EEF2F2` 5,83:1, « Relire » inactif 5,55:1, lettre choisie 9,80:1. Sous 3:1, seulement des décors : dalles `#B7C6C8` 1,76:1, murs mitoyens `#8FA3A6` 2,64:1. Les niveaux sont donnés par les noms et la liste des étages.

Reste, non bloquant : en Power Apps, le focus `#0F2A2F` sur l'étage choisi `#044550` donne 1,42:1 : le mettre en blanc.

## Commun

Thème sombre non livré, non vérifié.
