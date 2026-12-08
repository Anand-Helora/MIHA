# Siège accessibilité — T3

**1. Verdict** : GO AVEC CORRECTIONS. Texte et mouvement conformes, mais focus invisible en sombre et 19 images cliquables sans nom.

**2. Défauts constatés**

1. **Bloquant : focus invisible en sombre.** `FocusedBorderColor: =gPal.Marque` (Scr_Menu:211 et 358, Scr_Recherche:176 et 323, plus 19 dans ISE, SIPP, Doc_Mngt) vaut #061F24 : 1,10:1 sur Surface, 1,03:1 sur Fond (SC 2.4.7, 1.4.11). Correction : clé `Focus` dans les deux palettes (`#044550` clair, `#5FD0CA` sombre : 8,4:1), puis `=gPal.Focus` partout, transform.py compris.
2. **Bloquant : critère D non tenu.** 19 Image/Icon avec `OnSelect` sans `AccessibleLabel` dans 11 écrans transformés, dont de vraies actions : Scr_ISE `Ic_Expand`:2232, Scr_Doc_Mngt `Image19`:837, Scr_Home `Image6_5` à `6_9`, Scr_Creation_Bulk `NewQR`:1032. Correction (transform.py) : `OnSelect` égal à `Select(Parent)` → `TabIndex: =-1` ; sinon libellé d'action, ex. `=If(ViewPdf, "Réduire l'aperçu PDF", "Agrandir l'aperçu PDF")`.
3. **Important : recherche fondue en sombre.** Scr_Menu:90-92, `Fill`/`BorderColor: =gPal.Surface` : 1,10:1 sur l'en-tête (SC 1.4.11). Le rendu la montre claire, pas le code. Correction : `Fill: =PalClair.Surface`, `Color: =PalClair.Encre`, `BorderColor: =PalClair.Surface` (§ G2).
4. **Important : deux Heading1.** Scr_Menu:75 et 252, Scr_Recherche:61 et 161 : le fil d'Ariane est H1 (SC 1.3.1). Correction : retirer `Role` du fil.
5. **Important : bascules sans état.** Scr_Menu:127 et 155 disent « activées ou désactivées » (SC 4.1.2). Correction : `=If(gAnim, "Animations activées, réduire", "Animations réduites, rétablir")`, `=If(gSombre, "Thème sombre, passer au clair", "Thème clair, passer au sombre")`, plus un `Notify` pour le thème ; idem en-tête de Scr_Recherche.
6. **Finition : durées.** pfx:151 : tracé 0,42 s, cote 0,34 s, tirets à r+380, soit 860 ms au rang 7 contre « ≤ 300 ms » (§ A5). La coche finit à 220 ms, le Timer coupe à 180 ms. Correction : `.i` .28s, `.c` .24s à r+40, `.t` .12s à r+240, clic `.k .12s .04s`. « En préparation » : Size 9 → 10.

**3. Slop détecté**
- « En préparation » dit trois fois (pastille, description « Module en préparation », `AccessibleLabel` jamais lu car `TabIndex -1`) : garder la pastille, décrire ce qui viendra.
- Pictos d'en-tête animés (Scr_Menu:109 et 137), rejoués à chaque bascule de thème : passer `false`.
- Fil d'Ariane non cliquable (contre § B3) : texte décoratif.

**4. Réussi, à garder**
- 0 `infinite`, `prefers-reduced-motion` dans chaque `<style>`, aucun style si `gAnim` est faux. Texte ≥ 4,5:1 dans les deux palettes (Encre 2 : 6,6 et 7,5 ; Accent texte sur Sélection : 4,6 et 6,8), accent chaud ≥ 3:1 (4,4 et 6,6).
- Tuile à cible unique, nommée par libellé, description et « nouvel onglet » ; compteur `Live.Polite` dans Scr_Recherche.

Calculs : `outils_a11y/contraste.py`.
