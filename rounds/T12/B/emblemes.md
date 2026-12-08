# Table B, T12 : les cinq emblèmes des métiers et la page de garde

Rendus de contrôle (faits localement avec `rsvg-convert`) :
- `emblemes_planche.png` : chaque emblème à 24, 48 et 96 px, en sombre et en clair, et sur l'en-tête ;
- `garde_proposee.png` : la garde, état final, sans animation.

Le générateur est `emblemes.py`.

## Règles communes (charte)
- **Grille** : 24 × 24, marge de 3 px. Trait de 1,5, extrémités et angles arrondis, sans remplissage, comme `ICO` dans `design.py`.
- **Deux calques par emblème** :
  - le **trait** dit l'objet ;
  - **un seul détail** est dans l'accent chaud : la mesure, l'étiquette, l'éclat ou l'écrou. C'est la même grammaire que les pictogrammes des pôles (`PICTOS` : trait + accent).
- **Une seule couleur de trait**, pas de couleur par métier. On reconnaît le métier à sa forme, pas à sa teinte.
- **Couleurs selon le support** :

  | Support | Trait | Accent |
  |---|---|---|
  | En-tête (`#073A43` sombre, `#044550` clair) | `#FFFFFF` | `#E39A4B` (5,3:1 sur l'en-tête sombre, 4,5:1 sur le clair) |
  | Thème sombre, menu et panneaux | `#E4EEEE` (actif : `#5FD0CA`) | `#E39A4B` |
  | Thème clair | `#044550` (actif : `#007A75`) | `#B8610F` (4,4:1 sur blanc) |
  | Garde, nœuds | `#E4EEEE` | `#E39A4B` |

- **Poids** : chaque SVG fait de 270 à 361 octets avant encodage.
- **Aucun `<text>`** dans un emblème.

## Les cinq emblèmes

### Locaux : le plan d'un local, coté
- **Forme** : un local vu en plan, ouvert en bas par une porte. On voit le vantail et son arc de battement. Au-dessus, une cote ⊢—⊣, qui rappelle le trait de cote, signature de l'appli.
- **Trait** : murs `M8 20H4V8h16v12h-8` ; vantail et battement `M12 20v-4a4 4 0 0 0-4 4`.
- **Accent** : la cote, `M4 4.5h16M4 3v3M20 3v3`.

### Sécurité incendie : l'extincteur
- **Forme** : un corps cylindrique au sommet arrondi, un col, une poignée en levier et un tuyau qui retombe à gauche. Le détail chaud est la bande d'étiquette.
- **Trait** : `M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14`.
- **Accent** : `M9 15h6`.

### Entretien : le seau, le balai, l'éclat
- **Forme** : un seau trapézoïdal avec son anse en arc, et un manche de balai qui plonge dans le seau. Un petit éclat en croix, en haut à gauche, dit « propre ».
- **Trait** : `M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11`.
- **Accent** : `M5 3v4M3 5h4`.

### Maintenance : la clé et l'écrou
- **Forme** : une clé plate en diagonale (le tracé `maintenance` actuel, déjà validé). En bas à droite, un écrou hexagonal en accent.
- **Trait** : `M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z`.
- **Accent** : `M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z`.

### Environnement : la feuille
- **Forme** : une feuille pointe en haut à droite, avec sa nervure centrale en accent, qui part du pétiole. La forme est simple et se lit à 22 px dans le menu.
- **Trait** : `M5 19C5 10 10 5 19 5c0 9-5 14-14 14z`.
- **Accent** : `M5 19l9-9`.

## SVG 24 × 24, prêts à copier (thème sombre)
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4" stroke="#E4EEEE"/><path d="M4 4.5h16M4 3v3M20 3v3" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14" stroke="#E4EEEE"/><path d="M9 15h6" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11" stroke="#E4EEEE"/><path d="M5 3v4M3 5h4" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z" stroke="#E4EEEE"/><path d="M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14z" stroke="#E4EEEE"/><path d="M5 19l9-9" stroke="#E39A4B"/></svg>
```
Dans Power Apps, ces tracés vont dans `Emblemes` (annexe A1) et se dessinent par `EmblemeSvg(cle, trait, accent)`. Documents et BIM, ainsi qu'Éléments, gardent leurs icônes `bim` et `elements` (groupe 2 du menu).

## Page de garde : ce qui change dans `garde_svg()`

| Élément | Avant (Melina) | Après (MIHA) |
|---|---|---|
| Objets des métiers | poubelles multicolores (`#3D8FD6`, `#E2544A`, `#E9B23A`…) avec roues et couvercle | nœuds circulaires de rayon 34 : disque `#0B2C33`, contour `#5FD0CA` de 1,5 ; emblème à l'échelle 1,9 (≈ 46 px), trait `#E4EEEE` de 1,3 avant l'échelle, accent `#E39A4B` |
| Position | colonne verticale à x = 1160 | sur l'orbite de rayon 285 autour du sigle (869, 383), à −60°, −30°, 0°, +30° et +60°. Centres : (1011, 136), (1116, 241), (1154, 383), (1116, 526), (1011, 630) |
| Liens | courbes de Bézier vers la colonne | rayons droits en pointillé `#3B6E74` (3 6), du cercle de rayon 104 au bord du nœud ; un point `#E39A4B` de rayon 4 glisse une fois le long de chaque rayon (`offset-path`) |
| Noms | texte blanc 15 semibold sous la poubelle | même style, 58 px sous le centre du nœud |
| Sigle | disque en dégradé `#3DDBAE` → `#189F7F` | disque plat `#009E99` (3,3:1 avec le blanc), anneau `#5FD0CA`, point `#E39A4B` |
| Anneaux | `#2C7A78` | `#5FD0CA`, opacité 0,09 à 0,30 ; l'anneau de rayon 285 porte les nœuds |
| Fond | dégradé radial `#135658` → `#07212E` | dégradé radial `#0D4A52` → `#0A2F36` → `#0E1B1D` (famille du thème sombre ; seul dégradé de l'appli) |
| Barre de tête | trait plein `#3DDBAE` | trait de cote ⊢—⊣ `#E39A4B` |
| MIHA et initiales | `#3DDBAE` | `#5FD0CA` (jeton AccentTexte sombre) |
| Signature, chargement | `#C3CED2`, `#8FA3AA` | `#A3B8BA` (Encre 2 sombre), taille 13 au lieu de 9 et 10 |
| Barre de chargement | `#2F545F` / `#3DDBAE` | `#26393C` / `#5FD0CA` |

**Animation, jouée une fois** (les classes actuelles sont reprises, sans boucle infinie) :
- les anneaux s'ouvrent ;
- le sigle apparaît ;
- les rayons s'affichent en fondu, l'un après l'autre (0,9 s + 0,15 s par rang) ;
- chaque nœud passe de l'échelle 0,6 à 1 ;
- son emblème se trace (`pathLength = 1`, `stroke-dashoffset`, 0,45 s) ;
- le point chaud glisse sur le rayon.

`@media (prefers-reduced-motion: reduce)` coupe tout et laisse l'état final, celui de `garde_proposee.png`. Les nœuds ne sont pas cliquables : la garde ne dure que le temps du chargement (au moins 2 000 ms), et une cible qui disparaît pendant qu'on vise serait un piège.
