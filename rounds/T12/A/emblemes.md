# Table A — Les cinq emblèmes des métiers et la page de garde

Aperçus rendus avec rsvg (police de substitution, Segoe UI absente du serveur) :
- `emblemes_apercu.png` : les cinq emblèmes en 24 px et 48 px, sur les fonds réels de l'appli. En haut, le thème sombre : en-tête #073A43, fond #0E1B1D. En bas, le thème clair : en-tête #044550, fond #F3F6F6.
- `garde_apercu.png` : la page de garde recomposée, sans animation.

## Règles communes (même grammaire que les icônes `ICO` et les pictogrammes des pôles)

### Tracé
- Grille 24 × 24, trait 1,5, extrémités et jonctions arrondies, aucun remplissage, aucun `<text>`.
- **Deux tracés par emblème** :
  - le **trait** dessine l'objet ;
  - le **détail chaud** est un seul geste, qui fait la signature du métier.

  C'est la même logique que les pictogrammes des pôles (trait et accent), où l'accent turquoise est remplacé par l'accent chaud de la charte.
- Moins de 450 octets par emblème avant encodage.
- On distingue les métiers par la forme, jamais par une couleur propre. Aucune teinte nouvelle.

### Couleurs selon le fond (contrastes WCAG calculés)

| Où | Trait | Détail chaud | Contraste du détail |
|---|---|---|---|
| Plaque de la garde (disque #0A2A33, anneau #009E99 à 4,56:1) | #E4EEEE (12,8:1) | #E39A4B | 6,5:1 |
| En-tête, deux thèmes (#073A43 sombre, #044550 clair) | #FFFFFF | #E39A4B, jeton `ChaudSurMarque` | 5,3:1 sombre ; 4,56:1 clair |
| Menu, entrée active, sombre (#15272A) | `AccentTexte` #5FD0CA | `Chaud` #E39A4B | 6,6:1 |
| Menu, entrée active, clair (#FFFFFF) | `AccentTexte` #007A75 | `Chaud` #B8610F | 4,4:1 |
| Menu, entrée inactive (deux thèmes) | `Encre2` | `Encre2` : monochrome, le chaud est réservé à l'actif | — |

**Interdit** : #B8610F sur l'en-tête vert (2,41:1, sous le seuil de 3:1). En thème clair, l'en-tête garde donc #E39A4B.

## Les cinq emblèmes

### 1. Locaux : « le plan d'un local, porte ouverte »
- **Forme** : un local vu en plan d'architecte. Quatre murs forment un carré de 16, avec une baie de 5 dans le mur bas. Le vantail est ouvert à 90°.
- **Détail chaud** : l'arc de battement de la porte, le signe que tout dessinateur reconnaît.
- **Sens** : l'inventaire des locaux, c'est le plan.
- Trait : `M10 20H4V4h16v16h-5M10 20v-5`
- Chaud : `M10 15a5 5 0 0 1 5 5`

### 2. Sécurité incendie : « l'extincteur »
- **Forme** : un corps cylindrique à dôme (x 8,5 à 15,5 ; y 7 à 21), un col, une poignée et un tuyau qui descend à droite.
- **Détail chaud** : la bande d'étiquette du corps, qui rappelle aussi le statut (Ok, Nok) porté par l'étiquette réelle.
- **Sens** : l'objet que gèrent la SIPP et les techniciens. Il est plus parlant qu'une flamme et ne prête pas à confusion avec « Environnement ».
- Trait : `M8.5 10.5a3.5 3.5 0 0 1 7 0V20a1 1 0 0 1-1 1h-5a1 1 0 0 1-1-1zM12 7V4.5M9.5 4.5h4.5l2.5-1.5M14 4.5h1.5c2 0 3.5 1.5 3.5 3.5v4`
- Chaud : `M8.5 15h7`

### 3. Entretien : « le seau, la serpillière et le sol »
- **Forme** : un seau évasé avec son anse, et le manche de la serpillière plongé dedans.
- **Détail chaud** : la ligne de sol sous le seau, puisque le module encode les sols et les locaux à entretenir.
- **Sens** : l'entretien ménager hospitalier (constats, sols, fiches).
- Trait : `M4 10.5h12M5 10.5l1.2 8.3a1 1 0 0 0 1 .9h5.6a1 1 0 0 0 1-.9l1.2-8.3M7 10.5a3 3 0 0 1 6 0M12.5 14l7-11.5`
- Chaud : `M2.5 21.5h19`

### 4. Maintenance : « la clé et l'écrou »
- **Forme** : la clé de l'icône `maintenance` déjà en usage, à peine allongée vers le bas à gauche.
- **Détail chaud** : un écrou hexagonal percé, en bas à droite. C'est l'organe qu'on entretient.
- **Sens** : GMAO, interventions techniques. Le menu actuel reste cohérent, puisque c'est la même clé.
- Trait : `M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L3.5 16 6 18.5l5.7-5.7a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z`
- Chaud : `M21 18l-1.3 2.25h-2.6L15.8 18l1.3-2.25h2.6zM17.4 18a1 1 0 1 0 2 0a1 1 0 1 0-2 0`

### 5. Environnement : « le compteur à aiguille-feuille »
- **Forme** : un cadran de compteur en demi-cercle (r 8), avec trois graduations et une ligne de base.
- **Détail chaud** : l'aiguille est une feuille, avec sa nervure.
- **Sens** : le module, ce sont les consommations et les relevés de compteurs (Paul). La feuille dit « environnement » sans clip-art.
- Trait : `M4 17a8 8 0 0 1 16 0M3 17h18M12 9v1.5M6.3 11.3l1.1 1.1M17.7 11.3l-1.1 1.1`
- Chaud : `M12 17c-.2-3.3 1.7-5.6 5-6.2.3 3.4-1.8 5.6-5 6.2zM12 17l3.2-4`

### Documents et BIM, Éléments (pages directes)
Ils gardent leur icône mono `bim` et `elements`. Ce ne sont pas des métiers, et ils n'ont pas de détail chaud. `EmbSvg` se replie sur `IcoSvg` pour eux.

## SVG complets (24 × 24, thème sombre, à coller tels quels pour essai)

```svg
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M10 20H4V4h16v16h-5M10 20v-5' stroke='#E4EEEE'/><path d='M10 15a5 5 0 0 1 5 5' stroke='#E39A4B'/></svg>
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M8.5 10.5a3.5 3.5 0 0 1 7 0V20a1 1 0 0 1-1 1h-5a1 1 0 0 1-1-1zM12 7V4.5M9.5 4.5h4.5l2.5-1.5M14 4.5h1.5c2 0 3.5 1.5 3.5 3.5v4' stroke='#E4EEEE'/><path d='M8.5 15h7' stroke='#E39A4B'/></svg>
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M4 10.5h12M5 10.5l1.2 8.3a1 1 0 0 0 1 .9h5.6a1 1 0 0 0 1-.9l1.2-8.3M7 10.5a3 3 0 0 1 6 0M12.5 14l7-11.5' stroke='#E4EEEE'/><path d='M2.5 21.5h19' stroke='#E39A4B'/></svg>
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L3.5 16 6 18.5l5.7-5.7a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z' stroke='#E4EEEE'/><path d='M21 18l-1.3 2.25h-2.6L15.8 18l1.3-2.25h2.6zM17.4 18a1 1 0 1 0 2 0a1 1 0 1 0-2 0' stroke='#E39A4B'/></svg>
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M4 17a8 8 0 0 1 16 0M3 17h18M12 9v1.5M6.3 11.3l1.1 1.1M17.7 11.3l-1.1 1.1' stroke='#E4EEEE'/><path d='M12 17c-.2-3.3 1.7-5.6 5-6.2.3 3.4-1.8 5.6-5 6.2zM12 17l3.2-4' stroke='#E39A4B'/></svg>
```

## Formule nommée (App.Formulas, en-US ; `fx_fr.py` la convertit)

```
Emblemes = Table(
  {k: "locaux", d: "M10 20H4V4h16v16h-5M10 20v-5", a: "M10 15a5 5 0 0 1 5 5"},
  {k: "incendie", d: "M8.5 10.5a3.5 3.5 0 0 1 7 0V20a1 1 0 0 1-1 1h-5a1 1 0 0 1-1-1zM12 7V4.5M9.5 4.5h4.5l2.5-1.5M14 4.5h1.5c2 0 3.5 1.5 3.5 3.5v4", a: "M8.5 15h7"},
  {k: "entretien", d: "M4 10.5h12M5 10.5l1.2 8.3a1 1 0 0 0 1 .9h5.6a1 1 0 0 0 1-.9l1.2-8.3M7 10.5a3 3 0 0 1 6 0M12.5 14l7-11.5", a: "M2.5 21.5h19"},
  {k: "maintenance", d: "M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L3.5 16 6 18.5l5.7-5.7a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z", a: "M21 18l-1.3 2.25h-2.6L15.8 18l1.3-2.25h2.6zM17.4 18a1 1 0 1 0 2 0a1 1 0 1 0-2 0"},
  {k: "environnement", d: "M4 17a8 8 0 0 1 16 0M3 17h18M12 9v1.5M6.3 11.3l1.1 1.1M17.7 11.3l-1.1 1.1", a: "M12 17c-.2-3.3 1.7-5.6 5-6.2.3 3.4-1.8 5.6-5 6.2zM12 17l3.2-4"}
);
EmbSvg(cle: Text, encre: Text, chaud: Text): Text =
  With({e: LookUp(Emblemes, k = cle)},
    If(IsBlank(e), IcoSvg(LookUp(MenuMetiers, Cle = cle, Ico), encre, false),
      "data:image/svg+xml;utf8," & EncodeUrl(
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>" &
        "<path d='" & e.d & "' stroke='" & encre & "'/><path d='" & e.a & "' stroke='" & chaud & "'/></svg>")));
```
Les clés sont celles de `MenuMetiers.Cle` (`incendie`, et non `extincteur`).
- Dans l'en-tête : `EmbSvg(gNav.Metier, gPal.HxBlanc, gPal.HxChaudSurMarque)`.
- Dans le menu : `EmbSvg(ThisItem.Cle, If(actif, gPal.HxAccentTexte, gPal.HxEncre2), If(actif, gPal.HxChaud, gPal.HxEncre2))`.

Côté `tools/miha.py`, la liste `EMB` remplace `M` dans `garde_svg()`. `PICTOS` ne change pas.

## La page de garde (remarque 1)
Tout ce qui fait l'idée de Melina est gardé et positionné comme aujourd'hui :
- le dégradé radial (seul dégradé permis, et uniquement sur la garde) ;
- les quatre anneaux r 190 / 285 / 400 / 520 ;
- le sigle H dans son disque ;
- le cercle pointillé tournant r 100 ;
- HELORA, MIHA, le nom développé, la signature et la barre CHARGEMENT.

Seuls les cinq objets de droite changent.

### Plaques
Elles sont posées **sur l'anneau r 285**, centré en (869, 383) :

| Métier | Angle | Centre |
|---|---|---|
| Locaux | −58° | (1020, 141) |
| Sécurité incendie | −29° | (1118, 245) |
| Entretien | 0° | (1154, 383) |
| Maintenance | 29° | (1118, 521) |
| Environnement | 58° | (1020, 625) |

Chaque plaque comprend :
- un disque r 36 rempli de #0A2A33, une teinte plus sombre de la même famille, qui donne le corps sans ombre ;
- un anneau 1,5 px #009E99, le turquoise de la charte ;
- l'emblème à 48 px (`scale(2)`), trait #E4EEEE et détail #E39A4B ;
- le libellé à x + 50, en Segoe UI 16, semibold, blanc.

### Liens et animation
- **Liens** : un rayon droit pointillé (`stroke #3B6E74`, `1.5`, `dasharray 3 6`) va de r 108 à r 245. Un point #5FD0CA r 4 le parcourt une fois (`offset-path`, comme aujourd'hui).
  - Les rayons remplacent les courbes de Melina : sur un anneau, la liaison au centre se lit d'un coup d'œil.
- **Animation**, jouée une fois et coupée par `prefers-reduced-motion` :

  | Moment | Ce qui se passe |
  |---|---|
  | 0,9 s + i × 0,15 s | le rayon apparaît en fondu |
  | 1,0 s + i × 0,15 s | la plaque grandit de 0,6 à 1 |
  | + 0,1 s | le trait de l'emblème se trace (`pathLength 1`, 0,5 s) |
  | + 0,35 s | le détail chaud se trace |
  | 1,15 s + i × 0,15 s | le point parcourt le rayon |

  Aucune boucle infinie, hors le cercle pointillé existant qui tourne une seule fois.

### Cibles cliquables
Cinq `Rectangle` transparents `gar_btnM1..5` (X = centre − 40, Y = centre − 40, Width 260, Height 80) :
- `HoverFill RGBA(255,255,255,0.06)`, `FocusedBorderColor #FFFFFF`, focus de 3 px ;
- `AccessibleLabel "Ouvrir " & titre`, `TabIndex 0`.

L'image de garde garde son `AccessibleLabel` global.

### Poids
Liens, points, objets et libellés compris, les cinq poubelles pèsent 5,0 ko de SVG avant encodage ; les cinq plaques en pèsent 4,4 (mesuré). `GardeImg` s'allège donc.
