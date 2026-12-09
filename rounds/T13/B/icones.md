# Table B, T13 : icônes des disciplines d'éléments

Planche de contrôle : `icones_planche.png` (16, 24 et 48 px, thèmes sombre et clair, vignette « pas de photo »). Générateur : `icones_t13b.py`.

## Règles (celles des emblèmes T12)
- Grille 24 × 24, marge de 3 px ; trait 1,5, extrémités et angles arrondis, sans remplissage, aucun `<text>`.
- Deux calques : le **trait** dit l'objet, **un seul détail** est dans l'accent chaud.
- Une seule couleur de trait pour toutes les disciplines : on reconnaît la discipline à sa forme, pas à sa teinte.
- Chaque icône représente un **objet** typique de la discipline dans HEL-Element (chaise, armoire, prise, robinet, porte, panneau).
- Poids : 248 à 396 octets par SVG avant encodage.

| Support | Trait | Accent |
|---|---|---|
| Carte, 16 px (thème sombre) | `#A3B8BA` (Encre 2) | `#E39A4B` |
| Filtre, 18 px, discipline active | `#5FD0CA` (AccentTexte) | `#E39A4B` |
| Détail, 22 px | `#E4EEEE` (Encre) | `#E39A4B` |
| Thème clair | `#4A6166` / `#007A75` / `#0F2A2F` | `#B8610F` |
| Vignette sans photo, 48 px (échelle 2, trait 1,1) | Encre 2 | Chaud ; cadre pointillé `#5E7C7F` (sombre) ou `#8DA3A6` (clair), tirets 4 4 |

Dans l'appli, les tracés vont dans la table `ElDisc` (App.Formulas) et se dessinent par `DiscSvg(cle, trait, accent)` ; la vignette par `SansPhotoSvg(cle, l, h, sombre)`. Clé d'une ligne d'HEL-Element : `DiscCle(Discipline)` (« Mobilier Mobile », « Electrique »… sans accents ni casse).

## Les huit icônes

| Clé | Discipline | Objet | Trait `d` | Accent `a` (le détail chaud) |
|---|---|---|---|---|
| `""` | Toutes (filtre) | grille de quatre cases | `M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4z` | la quatrième case `M13 13h7v7h-7z` |
| `mobile` | Mobilier mobile | chaise de bureau | `M8.5 3.5h7a1 1 0 0 1 1 1v6h-9v-6a1 1 0 0 1 1-1zM5.5 10.5h13V13h-13zM12 13v4M6.5 17h11` | les roulettes `M5.25 19.5a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0M16.25 19.5a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0` |
| `fixe` | Mobilier fixe | armoire haute | `M8 3h11v18H8zM13.5 3v18M11.5 10.5v3M15.5 10.5v3` | le mur et ses fixations `M4.5 3v18M4.5 7H8M4.5 17H8` |
| `elec` | Électrique | prise de courant | `M6 3h12a3 3 0 0 1 3 3v12a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3zM7 12a5 5 0 1 0 10 0a5 5 0 1 0-10 0` | les broches `M9.75 11v2M14.25 11v2` |
| `hydro` | Hydraulique | robinet mural | `M3 7.5v6M3 9h9a6 6 0 0 1 6 6v1h-3.5v-1a2.5 2.5 0 0 0-2.5-2.5H3M8 9V5.5M5.5 5.5h5` | la goutte `M16.25 17.6c-.9 1.1-1.4 1.8-1.4 2.4a1.4 1.4 0 0 0 2.8 0c0-.6-.5-1.3-1.4-2.4z` |
| `menuis` | Menuiserie | porte entrouverte, en élévation | `M14 4.5h4V21M3 21h18M6 5.5l8-2V21l-8-1.5z` | la poignée `M11.5 11.5v2` |
| `signal` | Signalisation | poteau indicateur à deux lames | `M8 3v18M5.5 21h5M8 4.5h9.5L20 7l-2.5 2.5H8M8 12H5.5L3.5 14l2 2H8` | l'inscription `M10.5 7h5` |
| `autre` | Autre (défaut) | volume (cube) | `M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5` | l'arête avant `M12 12v9` |

« Autre » sert à toute discipline inconnue ou vide, et à l'illustration de l'écran vide (cube dans un cadre pointillé, 96 px).

## SVG 24 × 24 prêts à copier (thème sombre, trait `#E4EEEE`, accent `#E39A4B`)
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4z" stroke="#E4EEEE"/><path d="M13 13h7v7h-7z" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 3.5h7a1 1 0 0 1 1 1v6h-9v-6a1 1 0 0 1 1-1zM5.5 10.5h13V13h-13zM12 13v4M6.5 17h11" stroke="#E4EEEE"/><path d="M5.25 19.5a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0M16.25 19.5a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3h11v18H8zM13.5 3v18M11.5 10.5v3M15.5 10.5v3" stroke="#E4EEEE"/><path d="M4.5 3v18M4.5 7H8M4.5 17H8" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12a3 3 0 0 1 3 3v12a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3zM7 12a5 5 0 1 0 10 0a5 5 0 1 0-10 0" stroke="#E4EEEE"/><path d="M9.75 11v2M14.25 11v2" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7.5v6M3 9h9a6 6 0 0 1 6 6v1h-3.5v-1a2.5 2.5 0 0 0-2.5-2.5H3M8 9V5.5M5.5 5.5h5" stroke="#E4EEEE"/><path d="M16.25 17.6c-.9 1.1-1.4 1.8-1.4 2.4a1.4 1.4 0 0 0 2.8 0c0-.6-.5-1.3-1.4-2.4z" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4.5h4V21M3 21h18M6 5.5l8-2V21l-8-1.5z" stroke="#E4EEEE"/><path d="M11.5 11.5v2" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3v18M5.5 21h5M8 4.5h9.5L20 7l-2.5 2.5H8M8 12H5.5L3.5 14l2 2H8" stroke="#E4EEEE"/><path d="M10.5 7h5" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5" stroke="#E4EEEE"/><path d="M12 12v9" stroke="#E39A4B"/></svg>
```

## Choix écartés
- Éclair pour « Électrique » : lu comme « danger électrique » ; la prise dit l'objet.
- Porte avec le triangle d'ouverture d'architecte : se lit « K » à 16 px ; la porte entrouverte se lit à toutes les tailles.
- Panneau rectangulaire sur pied pour « Signalisation » : se lit « écran de projection » ; le poteau à lames se lit « direction ».
- Une couleur par discipline : contraire à la charte des emblèmes, et inutile puisque le nom de la discipline est écrit à côté (filtre, détail) ou en infobulle (carte).
