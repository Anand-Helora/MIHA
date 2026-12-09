# Table A, T13 : icônes nouvelles (fiche du local, influences, éléments)

Planche : `icones_planche.png` (et `.svg`) : chaque icône à 24 et 48 px, en sombre et en clair, plus la bascule et le bouton radio. Rendu par `rendu.py` (`rsvg-convert`).

## Charte (celle des emblèmes de T12, table B)
- Grille 24 × 24, marge de 3 px ; trait de 1,5, bouts et angles arrondis, sans remplissage ; aucun `<text>`.
- Deux calques : le **trait** dit l'objet, **un seul détail** est dans l'accent chaud.
- Couleurs : sombre trait `#E4EEEE` (gPal.HxEncre), accent `#E39A4B` ; clair trait `#044550` (gPal.HxMarque), accent `#B8610F` (gPal.HxChaud). Le cadenas est d'une seule couleur (`gPal.HxEncre2`), c'est un signe discret.
- Poids : de 243 à 351 octets par icône avant encodage.
- Rangement : table `Icones2C` et fonction `Ico2C(cle, trait, accent)` (App.Formulas, `yaml/App.Formulas.T13.en.pfx`). Table à part d'`Emblemes`, qui nourrit aussi les nœuds de la garde : une ligne de plus y ajouterait un nœud.

## Les neuf icônes

| Clé | Rôle | Forme ; détail chaud |
|---|---|---|
| `r_identite` | rubrique Identité | carte d'identité (portrait, une ligne) ; la ligne du nom |
| `r_dimensions` | rubrique Dimensions | local vu en plan ; les deux cotes ⊢—⊣ (signature de l'appli) |
| `r_usage` | rubrique Usage | lit ; la tête de l'occupant |
| `r_technique` | rubrique Technique (clim, extraction, pulsion) | deux filets d'air ; le troisième filet |
| `r_securite` | rubrique Sécurité | bouclier ; le point d'exclamation |
| `r_projet` | rubrique Projet | planning (cadre, barre de tâche) ; la barre en cours |
| `influences` | bouton et écran Influences externes | enveloppe (le matériel) et goutte (l'influence) ; la flèche qui entre |
| `x_elements` | bouton Éléments | cube de `ICO.elements` ; l'étiquette sur la face |
| `cadenas` | champ figé (code, BU, Item_ID) | cadenas ; le trou de serrure |

`x_elements` garde le tracé validé de `ICO.elements` (rail) et ne fait qu'ajouter le détail chaud ; la clé est préfixée pour ne pas changer l'icône du métier Éléments dans le rail (`IcoMetier` lit `Emblemes` puis `IcoTab`).

## SVG 24 × 24, prêts à copier (thème sombre)
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 6.5h17v11h-17zM8.5 12a1.75 1.75 0 1 0 0-3.5 1.75 1.75 0 0 0 0 3.5zM5.75 15.5c.45-1.4 1.5-2.2 2.75-2.2s2.3.8 2.75 2.2M13.5 13.5h3.5" stroke="#E4EEEE"/><path d="M13.5 10.5h4.5" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9h11v11H4z" stroke="#E4EEEE"/><path d="M4 5h11M4 3.5v3M15 3.5v3M19 9v11M17.5 9h3M17.5 20h3" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6.5V19M3 15.5h18V19M10.5 15.5V11H18a3 3 0 0 1 3 3v1.5" stroke="#E4EEEE"/><path d="M6.75 13a1.75 1.75 0 1 0 0-3.5 1.75 1.75 0 0 0 0 3.5z" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8.5h10a2.5 2.5 0 1 0-2.5-2.5M3 12.5h15a2.5 2.5 0 1 1-2.5 2.5" stroke="#E4EEEE"/><path d="M3 16.5h5.5a2 2 0 1 1-2 2" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5l7.5 2.75v5.5c0 4.6-3.2 7.6-7.5 8.75-4.3-1.15-7.5-4.15-7.5-8.75v-5.5z" stroke="#E4EEEE"/><path d="M12 8.5V13M12 16v.5" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4.5h16v15H4zM4 8.5h16M7 12h6" stroke="#E4EEEE"/><path d="M10 15.5h7" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 10h10v10H10zM6 3.5c1.4 1.8 2.25 3 2.25 4a2.25 2.25 0 0 1-4.5 0c0-1 .85-2.2 2.25-4z" stroke="#E4EEEE"/><path d="M3.5 15H8M6 12.5 8.5 15 6 17.5" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5" stroke="#E4EEEE"/><path d="M14.5 15.75l3.5-2" stroke="#E39A4B"/></svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M7.5 11V8.5a4.5 4.5 0 0 1 9 0V11M5.5 11h13v9.5h-13z" stroke="#E4EEEE"/><path d="M12 14.5V17" stroke="#E39A4B"/></svg>
```

## Deux dessins de contrôle (pas des icônes, mais dessinés par UDF)
- **Bascule** `BasculeSvg(etat, plein, rond, bord, pastille)`, 36 × 20 : « Oui » = piste pleine `AccentTexte`, pastille à droite `SurAccent` ; « Non » = piste au contour `Bouton`, pastille à gauche `Encre2` ; vide = contour en pointillé, sans pastille (« à compléter »). L'état se lit aussi en texte à droite de la bascule : la couleur ne porte jamais seule le sens.
- **Radio** `RadioSvg(on, plein, bord)`, 20 × 20 : anneau de 1,5 ; point plein si la valeur est choisie.
