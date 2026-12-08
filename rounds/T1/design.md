# Siège design — T1

**Ton** : tableau de bord technique hospitalier, sobre et précis, façon plan coté.

## 1. Constat
- **Couleurs sans système** : 20 `RGBA` + 18 `Color.*` ; Scr_Loading : 0 `App.Theme`, 32 couleurs en dur ; marine hors charte `RGBA(9,33,98,1)` (Scr_Home:8). 11 bandeaux « non prêt » en trois rouges : `Color.Red` (Scr_Select:142), `RGBA(255,0,0,1)` (Scr_Entretien_choix:289), `RGBA(215,58,60,1)` (Scr_BioTech_Choix:114).
- **Données mal codées** : feu 30→120 en quatre teintes non ordonnées (Scr_ISE:298) ; amiante Oui/Non = Red/Green (Scr_ISE:350).
- **Cinq sources d'icônes** : 20 `Classic/Icon` (`Icon.Printing3D` en flèche, Scr_Home `NextArrow3_2`), 15 médias clip-art (`svgrepo`, `faché`), 9 SVG (viewBox 64 à 200), deux base64 Material/Flat UI `#ff9800 #e74c3c` (Scr_Select_Building_info_modeling:322), 15 emojis (Scr_Doc_Mngt:829).
- **Typo** : 14 tailles (8→54 ; `Size: =8` ×27), « Nora » en 50 dans un en-tête de 75 (Scr_Select:58) ; Lato Black, Georgia, Arial ; « Nora » ×10, « NoraH » ×4.
- **Contrastes** : `#044550` sur `#009E99` 3,22:1 (Scr_Loading:17), blanc sur `#009E99` 3,31:1 → échec AA.
- **Interaction muette** : 3 `HoverFill`, 4 `PressedFill` en tout ; rayons 10/8/0 mêlés.

## 2. Direction
**Palette `Th`** (ratio sur blanc) :

| Rôle | Hex | Ratio |
|---|---|---|
| Fond/Surface/Trait | `#F3F6F6` `#FFFFFF` `#D6E0E1` | — |
| Encre/Encre 2 | `#0F2A2F` `#4A6166` | 15,1/6,6 |
| Marque (en-tête, primaire) | `#044550` | blanc dessus 10,7 |
| Accent — traits, focus, jamais texte | `#009E99` | 3,3 |
| Accent texte/Sélection | `#007A75` `#E6F4F3` | 5,2/9,4 |
| Succès/Alerte/Danger | `#1E7B4A` `#9A5B00` `#B3261E` | 5,3/5,4/6,5 |

**Typo Segoe UI** : 24 semibold (titre), 18 semibold (section), 15 semibold (tuile), 13 (corps), 11 (minimum).

**Grille** : base 4 ; en-tête 56 ; marges 24, gouttières 16 ; tuiles 280–360 × 152 (4 par ligne en 1366, 6 en 1920) ; rayons 4/6/8 (champ/bouton/panneau) ; aucune ombre.

**Icônes** : grille 24, trait 1,5, bouts ronds, sans remplissage, monochrome ; catalogue `Ico` + UDF `IcoSvg(nom; couleur)`.

**Boutons** — UDF `BtnSvg(libellé; icône; variante; état; rang)` dans un contrôle Image (fond porté par le contrôle) :

| État | Réalisation |
|---|---|
| Repos/survol/appui | `Fill` Marque → `HoverFill #06363F` → `PressedFill #022E36` (secondaire : Surface → `#E6F4F3` → `#D6E0E1`) |
| Focus, désactivé | `FocusedBorderThickness 2` Accent ; `DisabledFill #EEF2F2`, libellé Encre 2 |
| Entrée | `@keyframes` opacité + translateY 4→0, 180 ms, `cubic-bezier(.2,0,0,1)`, +40 ms par rang |
| Clic | `OnSelect` → `varClic` → SVG **sans** entrée : cote étendue (200 ms) puis coche (160 ms) ; `Timer` 360 ms → `Navigate`. Bouton-icône : onde 280 ms |
| Animations réduites | `gblAnimReduite` : SVG sans `<style>`, `Timer` 0, `ScreenTransition.None` ; seule boucle permise : chargement |

**Détail mémorable — le trait de cote** : sous chaque bouton primaire, une cote d'architecte (deux attaches + ligne 1,5 px Accent) se trace à l'entrée et se ferme en coche au clic ; elle sert aussi d'onglet actif et de barre de progression.

**Slop banni** : emojis-icônes, clip-art multicolore, rouge « pas prêt », dégradés, ombres, verre dépoli, arc-en-ciel `Color.*`, rebonds, boucles décoratives, descriptions creuses (« Executive & TOP Management »), franglais, cartes dans des cartes.

## 3. Propositions
- **[P1] Jetons `Th`** — P1 · S · Critère : grep `RGBA\(|Color\.|ColorValue` dans les YAML V3 = 0 ; tout texte ≥ 4,5:1. Risque faible.
- **[P2] `Ico` + `IcoSvg`** — P1 · M · Critère : 0 emoji, 0 média clip-art, toutes icônes viewBox 24 trait 1,5. Risque : dessiner ~30 tracés.
- **[P3] `BtnSvg` animé** — P1 · M · Critère : 5 états visibles sur Scr_Select ; clic → coche puis navigation ≤ 400 ms ; mode réduit → navigation immédiate. Risque : toute variable injectée relance l'entrée.
- **[P4] États sémantiques** — P1 · S · Critère : 0 bandeau rouge ; module non prêt = tuile désactivée « En préparation » ; feu en rampe ordonnée ; amiante « Oui » = Danger + icône + mot. Risque : habitudes.
- **[P5] Grille et typo** — P2 · M · Critère : ≤ 5 tailles par écran, minimum 11 ; captures 1366×768 et 1920×1080 sans troncature. Risque : Scr_Home figé en ManualLayout 1366.

## 4. Questions pour Anand
1. Nom affiché : « NoraH » partout ?
2. Valides-tu ces couleurs d'état (absentes de la charte) ?

## 5. Je contesterais
Les icônes importées en média ou composants Studio « pour aller vite » : second langage visuel, alors qu'une UDF suffit.
