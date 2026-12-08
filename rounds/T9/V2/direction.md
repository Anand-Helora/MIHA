# V2 « Volume »

**L'idée.** Jolimont devient une maquette d'architecte sur son socle : chaque bloc est un volume, et le socle est coupé à N00. Sous le sol, le bâtiment continue, coupé.

## Beau et lisible
- **Trois tons plats par bloc** : toit `#748F91`, façade `#4D6C6E`, flanc `#2A4446`. La profondeur fait 10 × 7 px.
- **Une masse en gradins.** Les murs mitoyens font 1 px `#2A4446`. Les dalles `#3E5B5C` s'arrêtent avant le mur : chaque bloc garde ses étages.
- **Sous-sols en strates coupées** (joints de 2 px `#0A1517`), sur une terre plus sombre que le ciel (3,25:1).
- **Bloc choisi** : façade en accent ; son étage devient une cabine sombre.
- **Rouge rare** : une barre d'étage cernée (sans liseré, 2,30:1) marque les six étages de « À traiter ». Elle revient en tiret dans la liste.
- **Contrastes** :
  - façade sur ciel : 3,09:1 ;
  - choisi sur voisin : 3,08:1 ;
  - lettre : 4,82:1.

## Power Apps
- **`imgCoupe`** : une Image, avec un SVG calculé par `Concat` sur les blocs de Business Units. Mesuré : 3,7 ko pour 23 blocs, 0,7 ko pour 3 blocs.
- **Ordre de peinture** : socle, flancs, toits, façades, dalles, murs, strates, N00, cabine, barres.
- **Ce qui varie selon le site** :
  - le pas : P = min(120 ; max(40 ; 940 / nombre de blocs)) ;
  - les lignes, qui suivent les niveaux du site.
  
  L'étage reste à 36 px.
- **`galBlocs`** : un Button transparent par façade, avec un `AccessibleLabel` complet. Survol : anneau `#0E1B1D` (3,09:1). Focus : `#E4EEEE`.
- **Écrans de travail** : une Image `SvgTour` sous une galerie de boutons transparents.
- **Une animation par écran** : la cabine et la ligne choisie glissent une fois depuis `gEtagePrec`, sauf si `gAnim` est faux.

## Révision
1. **Rouge** : barre cernée, tiret dans la liste, plus de carrés ni de marqueurs dans « À traiter ».
2. **Texte** : 28, 20, 15 et 13 px seulement, en casse normale ; légende sur une ligne.
3. **Étage** : ligne choisie `#173A3C`, filet de 3 px collé à la ligne ; légende 16 px sous la tour ; survol `#A3B8BA`.
4. **Retouche** : strates de 2 px `#0A1517` sous N00, murs `#2A4446`, volume 10 × 7, toits `#748F91`, flanc du socle `#15272A` (plus d'ombre).
