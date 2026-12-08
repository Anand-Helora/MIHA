# T3 — Siège design (ECC frontend-design-direction)

## 1. Verdict
**GO AVEC CORRECTIONS** : la grammaire « plan coté » tient, mais la cote chaude est diluée, 110 px restent morts à droite et plusieurs pictos trompent.

## 2. Défauts

1. **Bloquant — texte barré** (`menu_locaux.png`, « Demande de modification », y≈283-288). La description passe sur 2 lignes ; la cote (y=128) barre « (Heloise) ». Correction : `Wrap=false`, ≤ 40 caractères contrôlés dans `Menu` ; ici « Nom ou service d'un local (Heloise) ».

2. **Important — cote devenue papier peint** (`design.py:126-127`). Six traits orange permanents : l'accent chaud domine et ne signale plus rien. Correction : tracé chaud à l'entrée puis pose, `.c,.t` + `p .3s {d+600}ms forwards`, `@keyframes p{to{stroke-opacity:.35}}` ; sans animation `stroke-opacity='.35'`. Opacité 1 au clic et sur le rail actif seulement.

3. **Important — vide à droite** (`Scr_Menu.pa.yaml:271-275`, Width 1008). Marge gauche 32, droite 110. Correction : `Width = Parent.Width - Self.X - 16`, `TemplateSize = Self.Width/3`, tuile `Parent.TemplateWidth - 16` (346 px, bord droit 1334 aligné sur la bascule) ; `TuileSvg` reçoit `L` : cote `H{L-24}`, attaches et coche décalées. Le vide bas reste vide.

4. **Important — « En préparation »** (`menu_entretien.png` ligne 2 ; `design.py:108-113`). Dit deux fois ; marqueur chaud de G.3 absent. Correction : description = futur contenu (texte d'Anand) ; pointillé `Chaud`, `stroke-opacity='.6'`, sans attaches (cote « non arrêtée ») ; badge sur l'axe du picto (y=38, pas 31) ; `HoverFill`/`PressedFill` transparents.

5. **Important — pictogrammes** (`icones.png`, `design.py:25-80`), corrigés et vérifiés à 24/48 px dans `design_pictos.png` :
   - `evacuation` dessine « entrer » : `M13,8V4H4v16h9v-4M8,4v5H4M10,12h11M18,9l3,3-3,3`
   - `hydrants` jumeau d'`extincteur` : `M6,21h12M8,21V11h8v10M7,11h10M9,11V9a3,3,0,0,1,6,0v2M12,6V4.5M8,14H5.5v3H8M16,14h2.5v3H16`
   - `entretien` = sac de courses → seau : `M5,11h11l-1.5,9h-8zM4.5,11h12M14,15l6-11`
   - `bim` = maison comme `accueil` → immeuble : `M4,21h16M6,21V4h12v17M6,9h12M6,14h12M10,21v-3h4v3`
   - `animation` (onde lue « environ ») : `M15,12a3,3,0,1,0,6,0a3,3,0,1,0-6,0M3,9h9M6,12h6M3,15h9`, cercle seul si `gAnim` faux
   - `phases` (voie ferrée) → Gantt : `M4,4v16M8,7h6M11,12h6M14,17h6`
   - `locaux` : battant manquant, ajouter `M12,15h4`
   - À trancher : `environnement` (compteur), `pilotage`/`rapports` quasi identiques.

6. **Finition — sombre et rail** (`menu_incendie_sombre.png`). En-tête fondu dans `#0E1B1D` : `#073A43`. Champ blanc éblouissant : `#DCE6E7`. Marqueur de rail collé au bord (x≈1-9), lu comme artefact : `M10,8v28M6,12l8-8M6,40l8-8`.

## 3. Slop
- « Module en préparation » ×3 : description creuse.
- Cote identique sur chaque tuile : ornement.
- Fil d'Ariane, rail actif et H1 disent trois fois « Locaux ».

## 4. À garder
- Clic : cote épaissie qui se ferme en coche, par tuile, sans rebond.
- Retenue : ni dégradé ni ombre, Segoe 24/15/13, picto marine (prêt) contre gris.

*Non ouverts (budget) : `menu_incendie.png`, `menu_documents_sans_anim.png`.*
