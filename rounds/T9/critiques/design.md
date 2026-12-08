# T9 — Critique design (V1 « Masses », V2 « Volume »)

Jugé sur les six captures ; contrastes mesurés sur les pixels.

## Notes

| Critère | V1 | V2 |
|---|---|---|
| Lisibilité et hiérarchie | 5 | 6 |
| Qualité visuelle | 4 | 6 |
| Cohérence | 6 | 8 |
| Faisabilité | 8 | 8 |
| **Global** (poids T8) | **5,7** | **6,9** |

Seuil 7 : aucune ne passe. V2 passe avec les cinq corrections.

## 1. Belle, ou graphique ?
- **V1 est un histogramme empilé de tableau de bord** : axe gradué N08…S-3, colonnes de 40 px au pas régulier sur base commune, tons alternés, tirets corail en marqueurs de données.
- **V1 est aussi éteinte.** Masses `#1D3336` et `#27403F` sur `#0E1B1D` : 1,32 et 1,59:1, pour 3:1 exigé. Sous-sols sur terre : 1,21:1 ; M, P et ZL flottent. « Sans présence » s'est inversé, pas résolu.
- **V2 donne envie d'être regardée** : toits, flancs, gradins, une maquette. Restent des indices de graphique : largeurs égales, fente de 2 px qui découpe des barres, profondeur 13 × 9 px et toits clairs `#7E9C9E` façon histogramme 3D d'Excel.
- **Sous le sol, V2 redevient filaire** : cases cernées de 1,5 px `#6A888B` sur creux `#0E1B1D`, le dessin rejeté.

## 2. Thème
Ni dégradé, ni lueur, ni ombre, ni verre. V2 tient les contrastes : façade 3,09:1, lettre 4,82:1. Risque de néon, vu dans le code : le bloc choisi de V2 est une colonne `#5FD0CA` d'environ 40 × 430 px sous un toit `#A9E8E4`.

## 3. Écrans de travail
- **V1** : la vignette en barres, reste désigné par la consigne, est toujours dans l'en-tête. La colonne gauche est hors panneau, le centre et la droite en panneaux. Le corail est dans l'onglet « 4 en défaut ».
- **V2** : trois panneaux cohérents, « ← Jolimont » propre, et la cabine qui glisse est la meilleure animation. Mais au S-3, « parmi les six plus touchés » n'est que dans le SVG (veto). La légende est décollée de 75 px. La ligne N00 choisie est décalée et sans filet, un autre état que le tableau.
- **Les deux** : 8 à 9 tailles de texte.

## 4. Faisabilité
Les deux tiennent pour 3 comme pour 23 blocs.
- **V1** : galerie de cellules `Min(80; 920/n)`, SVG de 0,15 à 0,56 ko.
- **V2** : une Image en `Concat` (3,8 ko ; 0,8 ko pour 3 blocs), pas `min(120; max(40; 940/n))`, un bouton transparent rectangulaire par façade. L'ordre de peinture est à documenter.

## Slop relevé
- **V1_Accueil**, coupe, x ≈ 80 : axe gradué, gabarit de tableau de bord.
- **V1_Etage et V1_Local**, en-tête : mini-élévation en barres.
- **V2_Accueil**, « À traiter » : sur-titre « ÉTAGES LES PLUS TOUCHÉS » en capitales espacées de 12 px ; six carrés corail en tête de ligne.
- **V2_Accueil et V2_Etage** : sous-sols filaires.

## Direction gagnante : V2 « Volume »

## Cinq corrections
1. **Sous-sols pleins.** Retirer contours et creux ; chaque niveau en `#4D6C6E`, car le bâtiment continue, coupé. Joints 1 px `#42605F`, terre `#0A1517` limitée à la rangée (3,25:1).
2. **Sortir de l'histogramme.** Prendre w = P, sans fente, avec un joint 1 px `#3E5A5C`. Profondeur 8 × 5 px. Toits `#6A888B` ; toit choisi `#45B1AB`.
3. **Rouge.**
   - Repère 8 × 8 remplacé par une barre d'étage 20 × 4 `#F2867D` cernée 1,5 px `#0E1B1D` : seul sur la façade, le corail fait 2,30:1.
   - Retirer les six carrés de « À traiter ».
   - Barre ajoutée dans la ligne S-3 de l'Étage.
4. **Typographie.** Quatre tailles : 28, 20, 15 et 13 px. Sur-titre en casse normale, 13 px semi-gras `#A3B8BA`. Légende sur une ligne.
5. **États de l'Étage.**
   - Ligne choisie pleine largeur, en `#173A3C`, avec un filet 3 px `#5FD0CA`.
   - Légende 16 px sous la tour.
   - Survol de la tour en `#A3B8BA`, distinct du focus `#E4EEEE`.

## À prendre à V1
- Le tiret corail repris dans la liste, qui lève le veto du SVG.
- La terre plus sombre que le ciel, qui passe sous la liste des étages.
- La retenue de « À traiter », sans marqueur par ligne.

À laisser : l'axe gradué, la vignette, le corail des onglets.
