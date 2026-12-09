# T13 — Consigne aux designers (9 décembre 2026)

Vous êtes designer d'interface pour MIHA, appli Power Apps canvas d'Helora (gestion des locaux hospitaliers), dans le dossier `/home/claude/norah`. Vous proposez ; l'architecte construit. Tout en français, sans emoji, sans chiffres inventés.

## Remarques d'Anand (9 décembre, 5 h 51), citées
« dans la page du local (screenshot 2) soucis d'affichage concernant les influences externes. Etudier la possibilité d'avoir deux boutons, 1 influences externes et 1 Elements. (avec leur propre écran. listing + modifications pour les influences externes et listing , galerie avec photo et informations + résumé pour les élements.). Toujours pour la feuille "local" , oublie le bouton "changer d'utilisation". essaie de voir si on peu pas faire un formulaire un peu plus personnalisé. rubriques, petits icones svg etc.... toutes modification est enregistrée dans la liste journal qu'on vient de créer. appelle les designeurs. pour la page avec les coupes de site. mettre les noms des blocs en bas de la coupe. mettre le nom des niveaux dans chaque "case". chaque case devrait etre selectionnable ce qui mettrait a jour la galerie de droite. tu as carte blanche. »

## À lire avant de dessiner
- `rounds/T13/DONNEES.md` : données réelles relevées ce matin (éléments, influences, photos).
- `rounds/T12/ARBITRAGE.md`, `rounds/T12/SHAREPOINT.md` (colonnes de HEL-ISE et des listes).
- `rounds/T12/B/emblemes.md`, `rounds/T12/B/emblemes.py` (style des emblèmes, rendu PNG), `tools/design.py` (palette `PAL` et `PAL_SOMBRE`, icônes `ICO`, grille 24, trait 1,5).
- `tools/miha_t12.py` : le générateur actuel. Fonctions d'aide `lbl`, `rect`, `bouton`, `img`, `C`, `pn`, `entete`, `rail`, `statut`, `carte_plan` ; écrans `scr_coupe()` (géométrie `GEO`/`GeoCoupe`, `CoupeSvg`, galerie `cou_galTours`, liste d'étages à droite `cou_galEtages`) et `scr_local()` (fiche en trois colonnes, mode Modifier, relecture, journal, carte des influences `loc_galInfl`). Les formules y sont en syntaxe en-US (virgules).

## Cadre
- Canevas 1 366 × 768 conservé : l'appli sera mise à l'échelle pour remplir les grands écrans. Thème sombre par défaut et thème clair : chaque couleur passe par `gPal` (jetons de `design.py`). Police Segoe UI ; en-tête, rail de 56 px et fil d'Ariane existants gardés.
- Contrôles classiques uniquement, comme le générateur : Label, Rectangle, bouton du générateur, Image (SVG en data URI), Gallery@2.15.0, TextInput et Dropdown classiques. Une galerie dans une galerie est permise si nécessaire. Viser moins de 110 contrôles par écran.
- Toute écriture : relecture Avant → Après, seuls les champs changés sont écrits, arrêt si la ligne a été modifiée entre-temps, une ligne par champ dans « MIHA - Journal des locaux » (Title = code du local, LocalID, Site, Champ, Avant, Apres, Motif, Origine, Demande, Lot).
- Interdit : modifier `tools/`, `v4/`, ouvrir un navigateur, toucher à Power Apps ou SharePoint. Écrivez seulement dans votre dossier `rounds/T13/<lettre>/`.

## Livrables (dans `rounds/T13/<lettre>/`)
1. `PROPOSITION.md`, au plus 250 lignes : décisions et pourquoi ; pour chaque écran, la liste des contrôles avec X, Y, largeur, hauteur et formules Power Fx en-US prêtes à coller dans le générateur (Items, Text, OnSelect, Visible, Fill) ; collections et variables nouvelles ; risques ; tests à faire en aperçu.
2. Une maquette par écran, 1 366 × 768, thème sombre, en SVG et en PNG (rendu par Python, comme `rounds/T12/B/emblemes.py`), avec de vraies données de `DONNEES.md` (par exemple CHJ/D/N01/042 et ses 34 éléments, CHJ/A/N00/001 et ses 17 influences).
3. `icones.md` : chaque icône nouvelle en tracé SVG 24 × 24, trait 1,5, au style des emblèmes, avec une planche PNG.
