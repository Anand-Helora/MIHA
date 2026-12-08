# Accessibilité, tour 1 (arbitre, droit de veto)

Méthode : ratios calculés (formule de luminance WCAG) sur les couleurs des `*.dc.html`, gris des textes d'indication mesuré sur les captures. Cible : WCAG 2.2 AA, dans les limites du canevas.

## A « Planche » : PASSE

Aucun veto :
- **Textes.** `#0F2A2F`/blanc 15,08:1, `#4A6166`/blanc 6,58:1, lien `#007A75` sur sous-sol `#F3F6F6` 4,78:1 et sur ligne choisie `#E6F4F3` 4,60:1 (le plus juste).
- **Couleur.** Jamais seule : carré plein, demi-carré, pointillé ou losange, toujours suivi d'un mot.
- **Cibles.** Bulles 28 × 28, « Retour au classement » ≈ 25 px.
- **Clavier et dessins.** Chemin clavier complet. Aucun texte dans les SVG : la plage « S-3 à N08 » est écrite, le repérage est doublé par le titre et un nom accessible.

Avertissements :
1. **États absents des noms.** Power Apps n'a pas d'`aria-pressed` : le bloc de l'accueil et les lignes extincteur et local perdent l'état. Ajouter `& If(sel; ", choisi")` à l'`AccessibleLabel`.
2. **Chemin clavier trop long.** Après le choix d'un bloc, 19 arrêts avant le premier étage. Faire `SetFocus` sur la première rangée et annoncer le choix dans un contrôle Live region.
3. **Ligne choisie.** Le fond `#E6F4F3`/blanc ne fait que 1,13:1, seul le gras distingue la ligne. Ajouter un liseré gauche de 3 px `#044550` (9,43:1).
4. **Repérage.** La barre d'étage `#B8610F` sur le bloc `#044550` donne 2,41:1 : la passer en blanc (10,65:1). Les dalles `#9DB0B2` donnent 2,26:1 : `#6F878A` (3,81:1).
5. **Texte de 11 px porteur d'information** (« 35 en défaut ») : 13 px au minimum.
6. **Focus.** Dans Power Apps, la bordure de focus est intérieure : `#044550` sur un bouton plein `#044550` donne 1:1. Mettre `FocusedBorderColor` blanc sur les fonds teal.

## B « L'ascenseur » : PASSE

Aucun veto :
- **Textes.** Modules `#CFE0E2`/`#044550` 7,82:1, `#4A6166` sur la bande `#E4EBEB` 5,44:1.
- **Couleur.** Le carré rouge est toujours suivi d'un texte, et il est cerclé de blanc sur l'étage choisi (le rouge seul n'y ferait que 1,63:1).
- **Cibles.** 32 à 40 px.
- **Noms accessibles.** Ils contiennent l'état (« choisi », « ouvert ») et le nombre en défaut. La hauteur des tours est donnée par le nom accessible, ce que la consigne admet.

Avertissements (le n° 1 est une non-conformité AA 1.4.11, à lever au tour 3) :
1. **Focus de l'en-tête.** `#B8610F` sur `#044550` : 2,41:1. Sont touchés le logo, les modules, le champ et le bouton Affichage, ainsi que, dans Power Apps, l'étage choisi et les boutons pleins. Focus blanc sur teal (10,65:1), `#0F2A2F` ailleurs (15,08:1).
2. **Popin « Choisir un bloc »** :
   - elle vient après les 12 étages dans l'ordre de tabulation ;
   - ouverte, elle recouvre N08 à N04 pendant qu'ils reçoivent le focus (2.4.11) ;
   - Échap ne la ferme pas.

   Construire le Combobox annoncé dans `direction.md`.
3. **Ordre de l'accueil.** Les liens « Locaux » et « Extincteurs » précèdent la coupe : il faut 21 Maj+Tab depuis N00 pour y revenir. Faire `SetFocus` sur « Locaux » après le choix d'un étage.
4. **Dessin.** Dalles `#BCCACC` à 1,16–1,32:1, fenêtres à 1,18:1 : le nombre de niveaux d'un bloc non choisi est invisible. Ajouter la plage en Label sous la plaque, ou dessiner les dalles en `#4A6166` (4,52:1).
5. **Modules hors maquette.** Ce sont des `<a>` sans `href`, et leur note n'apparaît qu'au survol. En faire des boutons désactivés avec un texte visible.
6. **Bouton Affichage inopérant.** `gAnim` doit pouvoir réellement se couper.

## Commun

- **Textes d'indication.** Gris navigateur `#757575` : 4,61:1, trop juste. Fixer `HintText` à `#4A6166` (6,58:1).
- **Thème sombre.** Non livré, donc non vérifié.
- **Reflow à 400 %.** Hors de portée du canevas : non évalué.
