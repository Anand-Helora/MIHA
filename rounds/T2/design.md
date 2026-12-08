# Siège design — T2

École : ECC *frontend-design-direction*.

## 1. Votes

- **accessibilite [P1]** POUR — une cible par tuile, nom commençant par le libellé visible.
- **accessibilite [P2]** POUR — focus `#044550` 3 px (9,8:1) remplace mon Accent 2 px.
- **accessibilite [P3]** POUR — 0 `infinite`, chargement compris.
- **accessibilite [P4]** POUR SI le seul turquoise porteur de texte est `#007A75` (5,2:1), pas `#00807C` (4,8:1).
- **architecte [P1]** POUR SI `Th` fusionne dans `Pal`.
- **performance [P6]** POUR — SVG ≤ 3 ko, un `Timer` par écran.
- **contradicteur [P2]** et **[P5]** POUR — C1-C2 ; `TuileSvg` pure (`anim` en paramètre).
- **ux [P2]** POUR SI le rail replié garde `Tooltip`/`AccessibleLabel` et une cote active, pas la seule couleur.
- **metier [P5]** POUR — gris inactif, jamais rouge.
- **fiabilite [P6]** CONTRE — module non prêt = `DisplayMode.Disabled`, pas un `Notify`.

## 2. Conflits

**C1 — Libellé : Label classique superposé, pas dans le SVG.** Tuile 320 × 144, SVG = pictogramme et cote. Pile : conteneur → Label (Segoe UI 15 semibold, `Wrap`, `TabIndex -1`) → Image SVG au-dessus, pleine tuile, `Fill` transparent, seule cible (`OnSelect`, `TabIndex 0`, `HoverFill`/`PressedFill` = voiles marine 6 %/12 %). *Critère* : 0 `<text` dans les SVG ; zoom 200 % → libellé net, sans troncature.

**C2 — Animation : chaîne dépendant de sa seule tuile.** `Image: =TuileSvg(ThisItem.Ico, ThisItem.Pret, ThisItem.Ordre, ThisItem.Cle = locClic, gAnim)`. Entrée ≤ 300 ms, échelonnée par rang. `OnSelect: =If(IsBlank(locClic), UpdateContext({locClic: ThisItem.Cle}))` : seule la tuile dont le booléen bascule change de chaîne (cote puis coche, sans entrée), double clic ignoré. Un `Timer` d'écran : `Start: =!IsBlank(locClic)`, `Duration: =If(gAnim, 320, 1)`, `OnTimerEnd` navigue. `OnVisible` remet `locClic` à vide. *Critère* : clic sur la tuile 3 → les autres ne rejouent pas ; au retour, aucune navigation fantôme.

**C3 — Performance : statique hors entrée et clic.** Survol, focus : propriétés du contrôle ; `gAnim` faux → SVG sans `<style>`, sinon `prefers-reduced-motion` intégré. *Critère* : `Len(EncodeUrl(svg))` ≤ 3 072 sur Screen2.

**C4 — Écritures : jamais de clic différé.** Boutons d'écriture statiques, désactivés pendant l'exécution. *Critère* : 0 `Timer` sur un écran contenant `Patch`/`SubmitForm`.

## 3. Liste révisée

1. **[D1] Jetons `Pal`** (P1) — 0 `RGBA(`/`Color.` dans les écrans ; texte ≥ 4,5:1, pictos ≥ 3:1.
2. **[D2] Gabarit tuile/bouton** (P1, fusionne mon [P3], accessibilite [P1-P2], ux [P3]) — 5 états visibles en 1366 et 1920.
3. **[D3] `TuileSvg`** (P1) — critères C2-C3.
4. **[D4] Catalogue `Ico`, 31 tracés** (P1 ; grille 24, trait 1,5, monochrome) — 0 emoji, 0 clip-art.
   - Menus : Locaux → pièce et arc de porte ; Import locaux → tableur fléché ; Maquette BIM → bâtiment axonométrique ; Éléments → cube ; Types d'éléments → cube étiqueté ; Intendance → trousseau de clés ; Types de documents → pile de feuilles ; Phases → frise à jalons ; Disciplines → équerre ; PRISME → prisme ; Entretien → seau ; Bio-technique → moniteur ECG ; Prévention → bouclier ; Extincteurs → extincteur ; Évacuation → plan fléché ; Constats → presse-papiers « ! » ; Encodage → formulaire, crayon.
   - Actions : Accueil → maison ; Retour → flèche ; Détail → chevron ; Rechercher → loupe ; Fermer/effacer filtre → croix ; Valider → coche ; Enregistrer → disquette ; Modifier → crayon ; Ajouter → plus ; Supprimer → corbeille ; Mail → enveloppe ; Exporter → plateau fléché ; Lien SharePoint → flèche oblique ; Alerte → triangle.
   - Réserve (modules non prêts visibles) : BI → barres ; Facturation → feuille € ; Maintenance → clé à molette ; Environnement → compteur ; Centraux → cloche ; Hydrants → borne ; Rapports → histogramme.
5. **[D5] États et typo** (P2) — « En préparation » `#4A6166` sur `#EEF2F2` (5,8:1) ; feu en rampe ; amiante « Oui » = Danger + Alerte + mot ; ≤ 5 tailles, minimum 11.

Abandonnés : libellé SVG, boucle de chargement, fond porté par l'Image.

## 4. Questions pour Anand

Aucune : la réserve suit la réponse à metier Q2.
