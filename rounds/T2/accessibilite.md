# T2 — Siège accessibilité

## 0. Contrastes `Th` (script `T2/accessibilite_contrastes.py`, 52 paires)

**Validées.**
- Texte ≥ 4,5:1 : Encre (11,2–15,1) et Encre 2 (4,89–6,58) sur les fonds clairs ; Marque, Accent texte et états sur Surface, Fond, Sélection (4,60–10,65) ; blanc sur Marque, survol, appui, Accent texte et états (5,20–14,52).
- Non-texte ≥ 3:1 : Accent sur Surface 3,31, Fond 3,04, Marque 3,22 ; blanc sur en-tête 10,65 ; Encre 2 en bordure 6,05.

**Refusées.**
- Texte : blanc/Accent 3,31 ; Marque/Accent 3,22.
- Non-texte : Trait en bordure de champ 1,35 ; Accent sur Sélection 2,93 ; état signalé par le seul fond Sélection 1,13.

## 1. Votes

- **design [P1]** : POUR SI les champs ont une bordure Encre 2 et que le script ne sort aucune paire refusée.
- **design [P3]** : POUR SI le libellé est dans un `Text`, hors du SVG, et que l'`Image` est la seule cible tabulable, avec `AccessibleLabel`.
- **contradicteur [P2]** : POUR. Couvre 2.2.2 et 2.3.3.
- **ux [P2]** : POUR SI le rail replié a des `AccessibleLabel` et l'entrée active un trait ≥ 3:1.
- **architecte [P2]** : POUR SI changer `gMenu` fait `SetFocus` sur le titre, sinon le focus reste sur une tuile qui a changé de sens (3.2.2).
- **ux [P3] / métier [P5]** : POUR. Une tuile a un nom et une action.
- **design [P4]** : POUR SI chaque pastille feu écrit sa valeur (1.4.1).
- **fiabilite [P3] / ux [P4]** : POUR SI l'échec et l'état vide sont aussi dans un Label `Live.Polite` (annonce de `Notify` à vérifier).
- **ux [P5] / métier [P1]** : POUR SI le nombre de résultats est annoncé en direct.
- **performance [P6]** : POUR. Un seul `Timer` par écran.

## 2. Conflits

1. **Libellé dans le SVG (design [P3]) ou dans un `Text` (contradicteur [P2]).** Je choisis `Text`. *Critère* : aucun `<text` dans les SVG de bouton, et chaque `AccessibleLabel` commence par le texte visible.
2. **Clic animé (design) ou SVG statiques (performance).** Animation pour naviguer, jamais pour écrire ; `Timer` ≤ 400 ms, cible désactivée pendant. *Critère* : Entrée ×2 donne une navigation ; avec `gblAnimReduite`, aucun `<style>`, navigation immédiate.
3. **Focus Accent partout (design).** 2,93 sur Sélection, 3,04 sur Fond. Je propose Marque sur fond clair, Accent sur bouton Marque, blanc en en-tête, épaisseur 3. *Critère* : chaque anneau ≥ 3:1 à l'intérieur et à l'extérieur.

## 3. Liste révisée

1. **[A1] Cible accessible** (fusion de T1 [P1], ux [P3] et contradicteur [P2]). *Critère* : 0 « Élément proposé » ; 0 Image ou Icon avec `OnSelect` sans `AccessibleLabel` ; une action par tuile.
2. **[A2] Focus et ordre clavier**, selon le conflit 3. *Critère* : à 1366×768, Tab atteint chaque cible une fois, dans l'ordre visuel, anneau visible.
3. **[A3] Palette `Th`** : j'abandonne #00807C et #C50F1F. Bordure de champ Encre 2 ; Sélection jamais seule ; Accent ni texte ni sur Sélection. *Critère* : script relancé sur App.Formulas sans paire refusée ; 0 `Color.Red`.
4. **[A4] Animations sûres**, avec `gblAnimReduite` de design. *Critère* : 0 `infinite` hors chargement ; entrée ≤ 300 ms ; aucun cycle < 333 ms.
5. **[A5] Retours annoncés et structure** (fusion de T1 [P5] et [P6]). Label `Live` des erreurs, `SetFocus` sur le premier champ fautif, titre `Heading1`, galeries et listes nommées. *Critère* : au Narrateur, un échec annonce les champs fautifs ; la touche H donne le titre ; 0 `AccessibleLabel` vide.

## 4. Questions pour Anand

1. Le turquoise #009E99 ne porterait plus de texte, remplacé par #007A75. D'accord ?
2. Modules non prêts : masqués, ou désactivés « En préparation », donc inaccessibles au Tab ?
