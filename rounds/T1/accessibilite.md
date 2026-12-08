# T1 — Siège accessibilité (WCAG 2.2 AA transposé aux canevas)

## 1. Constat

- **Nom générique sur 29 boutons de tuile** : `AccessibleLabel: ="Bouton Élément proposé"` sur tous les `FeatureItemButton*`. Le Narrateur lit « Bouton Élément proposé, bouton » au lieu de « Encodage » : échec 2.5.3, commande vocale impossible.
- **76 cibles sans nom** : 58/62 `Classic/Icon` actifs et 18/18 `Image` actives sans `AccessibleLabel` (Icon9_* Accueil ×9, Ic_Save/Ic_Edit, `Icon3` = `Remove(data2edit,ThisItem)`, logos `Image7_*`). Trois DropDown de Scr_Doc_Mngt : `AccessibleLabel: =` vide.
- **Une tuile, deux destinations** (3.2.4) : `Image51_2` → Scr_BioTech_Choix mais « Bio-Technique » → Scr_ISE ; `Image2_7` → Scr_Entretien choix mais « Plans d'évacuation » → Scr_Prisme ; idem `Image51_5`, `Image41_4`, `Image41_5`.
- **8 boutons morts signalés par la seule couleur** (1.4.1) : `OnSelect` vide (Reporting ×2, Maintenance, Centraux incendie…), atteignables au clavier, seul indice `Fill: =Color.Red`. Blanc sur rouge = 4,0:1 : descriptions Size 16 en échec.
- **Contrastes mesurés** : blanc/#009E99 = 3,31:1 ; icône `NextArrow2` RGBA(166,166,166)/blanc = 2,43:1 ; noir/`Color.Green` (`T_Amiante_1`) = 4,09:1 ; 27 textes en Size 8. `App.Theme.Colors.Primary` (42 `Fill`) non exporté : à mesurer.
- **Clavier et structure** : 0 `TabIndex`, 0 `FocusedBorder*`, 0 `Role` dans les 24 écrans ; 29 galeries sans nom.
- **Erreurs muettes** : 65 `ErrorMessage*`, un seul avec `Live` ; `CB_Local`/`CB_Service` virent au rouge après 18 caractères sans texte (3.3.1) ; `Notify("❌ …")` et 10 descriptions à emojis lus à voix haute.

## 2. Propositions

**[P1] Bouton SVG accessible par construction** — P1, coût M, risque faible.
Une seule cible par tuile (contrôle Image), `AccessibleLabel` = libellé visible + destination (« Encodage, ouvrir l'encodage »), sans « bouton » ; décor ignoré ; module non prêt en `DisplayMode.Disabled`, libellé « bientôt disponible ».
*Critère* : grep YAML V3 → 0 « Élément proposé », 0 Image/Icon avec `OnSelect` sans `AccessibleLabel`, chaque nom commence par le texte visible, une action par tuile.

**[P2] Focus visible et ordre clavier** — P1, S, faible.
`FocusedBorderThickness: =3`, `FocusedBorderColor` ≥ 3:1 contre tuile et fond (#044550 sur clair, blanc sur en-tête), `TabIndex` 0 sur les cibles, -1 sur le décor ; ordre des enfants des conteneurs = ordre de lecture.
*Critère* : à 1366×768, Tab atteint chaque cible une fois dans l'ordre visuel, anneau visible, Entrée et Espace activent.

**[P3] Animations SVG sûres** — P1, S, risque moyen.
Dans l'UDF : entrée ≤ 400 ms jouée une fois ; boucle arrêtée avant 5 s (2.2.2) ; aucun cycle de luminance < 333 ms (≤ 3 Hz, 2.3.1) ; `@media (prefers-reduced-motion: reduce){*{animation:none!important}}` dans chaque SVG ; variable `gblAnim` (bascule en en-tête) coupant l'animation et le `Timer` de clic (2.3.3) ; cible désactivée pendant l'onde ; pictogramme ≥ 3:1 sur son fond (1.4.11).
*Critère* : 0 `infinite` dans les SVG ; animations Windows coupées ou `gblAnim` faux → ni animation ni délai. Risque : media query à vérifier dans le lecteur Power Apps.

**[P4] Palette contrastée centralisée** — P1, S, faible.
Couleurs en formules nommées ; texte blanc seulement sur turquoise #00807C (4,8:1), #009E99 réservé aux pictos ; icônes #044550 (10,65:1) ; plus de `Color.Red` ; Size ≥ 11.
*Critère* : script sur App.Formulas → paires texte ≥ 4,5:1 (3:1 si ≥ 24 px ou 18,7 px gras), icônes ≥ 3:1 ; 0 `Color.Red` dans le YAML.

**[P5] Erreurs annoncées** — P2, M, moyen.
Label classique `Live: =Live.Polite` en tête de formulaire (« 2 champs à corriger : Phase, Discipline »), `SetFocus` sur le premier champ fautif dans `OnFailure` ; messages #C50F1F (6,07:1) ; `CB_Local` affiche « n/18 caractères » ; Notify sans emoji.
*Critère* : au Narrateur, un échec annonce nombre et noms des champs ; 0 emoji dans `Text`/`Notify`. Risque : `SetFocus` sur contrôles modernes à tester.

**[P6] Noms et titres** — P2, S, faible.
Nommer les 29 galeries et les 3 DropDown ; titre d'écran en Label classique `Role: =TextRole.Heading1`.
*Critère* : touche H du Narrateur → titre de chaque écran ; 0 `AccessibleLabel` vide.

## 3. Questions pour Anand

1. Blanc sur #009E99 plafonne à 3,31:1 : acceptes-tu #00807C pour les surfaces portant du texte, #009E99 restant aux pictos ?
2. Les 8 modules non prêts : masqués, ou visibles désactivés « bientôt disponible » ?

## 4. Ce que je contesterais

Tout bouton SVG dont le libellé n'existerait que dans le SVG ou dont la boucle tournerait sans fin : sans `AccessibleLabel`, focus visible et arrêt avant 5 s, il régresse par rapport aux `Button` actuels.
