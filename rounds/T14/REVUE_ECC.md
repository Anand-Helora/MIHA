# T14 : revue indépendante ECC code-reviewer de `F/optim.py` (9 décembre 2026)

Méthode : `python3 rounds/T14/F/essai.py` → « Résultat : OK ». YAML avant/après régénéré en mémoire (`miha_t13.ecrans()`, puis
`optim.ecran`) ; `formules()` ne change rien (vérifié). Diff propriété par propriété : 46 propriétés changées dans 8 écrans
(Coupe 2, Etage 10, Local 14, Influences 10, Relire 1, Elements 3, Utilisation 2, FicheInfl 2). Mêmes contrôles et mêmes propriétés.
Ce qui a été lu : chaque formule changée, et aussi ce qui la lit ou l'écrit (`rel_btnEcrire`, `rel_btnRevenir`, `colDiff`, navigations,
toutes les écritures de `colLocaux`, `colFiche`, `colInfl*`, `colElem`).

**Bilan : 1 CRITIQUE, 1 IMPORTANT, 2 MINEURS.** Verdict : BLOQUER tant que le défaut critique n'est pas corrigé (deux lignes).

## CRITIQUE

### C1. Une relecture d'étage faite sur Scr_Etage ne vide pas `gFicheCle` : fiche périmée, et le garde-fou d'écriture ne voit pas le conflit
- Où : `Scr_Etage.OnVisible`, `Scr_Etage.eta_btnCharger.OnSelect` (Actualiser) et `Scr_Etage.eta_btnVoir.OnSelect`, puis le chemin rapide de `Scr_Local.OnVisible`.
  Source : `optim.py` l. 184 ne traite que Scr_Local (`rep(..., 3)`). `_etage` (l. 284) n'invalide pas.
- Preuve : Scr_Etage, 3 copies, après optim : `... Set(gChargeEtage, false); Set(gEtageVu, k)), Set(gEtageVu, ...)`, sans `Set(gFicheCle, "")`.
  Le chemin rapide remet `gLoc` à jour depuis `colLocaux`, mais garde `colFiche.v` :
  `If(gFicheCle = CleLocal(gNav) && DateDiff(gFicheQuand, ...) < 10 && CountRows(colFiche) = 39, Set(gCleLocal, ...); ...; Set(gLoc, LookUp(colLocaux, Title = gCleLocal)); UpdateIf(colFiche, true, {e: v}); ...`
  `rel_btnEcrire` compare `frais.'Modifié' <> LookUp(colLocaux, ID = gLocalID).'Modifié'`. La relecture affiche
  `Avant: f.v` (colFiche).
- Scénario : à t0, l'étage est lu. À t0+1, on ouvre le local A (lecture complète, `gFicheCle = A`). À t0+5, un autre utilisateur
  change « Nom du local » de A. À t0+10,5, retour sur Scr_Etage : le cache d'étage a expiré, l'étage est relu et `colLocaux` est frais. On reclique A :
  le chemin rapide s'applique (9,5 min < 10).
  1. Le titre (`gLoc`) montre le nouveau nom, la cellule « Nom du local » montre l'ancien : l'affichage n'est pas le même qu'avant l'optimisation.
  2. On modifie ce champ puis on écrit. La base de comparaison (`colLocaux`) est déjà à t0+5, donc aucun conflit n'est détecté.
     Le `Patch` écrase la valeur de l'autre utilisateur, et le journal note un « Avant » faux. La règle d'or (« arrêt si `Modified` a bougé ») est cassée.
  Le même cas se produit avec « Actualiser » sur Scr_Etage, quel que soit le moment. Avant T14, `colFiche` était reconstruite depuis `colLocaux`
  à chaque visite, donc la base et l'affichage venaient toujours de la même lecture.
- Pourquoi ce n'est pas détecté : `essai.py` l. 194 ne compte l'invalidation (×3) que dans Scr_Local.
- Correction exacte, dans `optim.py`, `_etage`, en première ligne :
  ```python
  y = rep(y, 'Set(gChargeEtage, false); Set(gEtageVu, k)', 'Set(gChargeEtage, false); Set(gEtageVu, k); Set(gFicheCle, "")', 3)
  ```
  (il y a 3 occurrences dans Scr_Etage, vérifié.) Le motif `Set(gEtageVu, k)), Set(gEtageVu, ` reste intact.
  Ajouter dans `essai.py` le même contrôle ×3 pour Scr_Etage.
  Garde-fou conseillé, qui couvre toute future écriture de `colLocaux` :
  - dans `CLE_OK`, ajouter `Set(gFicheMod, gLoc.'Modifié'); ` avant `Set(gFicheCle, ...)` ;
  - dans `cond` (l. 178), ajouter `&& LookUp(colLocaux, Title = CleLocal(gNav), 'Modifié') = gFicheMod` ;
  - ajouter `'gFicheMod'` à `NOUVEAUX`.

## IMPORTANT

### I1. « Actualiser » sur la fiche ne met plus à jour le titre ni le sous-titre
- Où : `Scr_Local.loc_lblTitre.Text`, `Scr_Local.loc_lblSousT.Text` (B2, l. 197-198), avec `Scr_Local.loc_btnCharger.OnSelect`.
- Preuve : avant, `=gNav.Local & " · " & Coalesce(LookUp(colLocaux, Title = gCleLocal).'Nom local', "sans nom")` se recalculait tout seul.
  Après, `Coalesce(gLoc.'Nom local', ...)`. `gLoc` est une variable figée. `loc_btnCharger` relit `colLocaux` mais ne remet pas `gLoc` à jour :
  `... Set(gEtageVu, k); Set(gFicheCle, "")); Set(gCharge, "")`.
- Scénario : un autre utilisateur renomme le local ouvert ; on clique « Actualiser » sur la fiche. La liste de gauche (`colLocaux`) montre le nouveau nom,
  le titre garde l'ancien jusqu'à la navigation suivante. C'est un changement visible.
- Correction exacte, dans `_local`, après la ligne 184 :
  ```python
  y = rep_prop(y, 'loc_btnCharger', 'OnSelect', 'Set(gEtageVu, k); Set(gFicheCle, ""))',
               'Set(gEtageVu, k); Set(gFicheCle, ""); Set(gLoc, LookUp(colLocaux, Title = gCleLocal)))')
  ```
- Remarque hors périmètre (code T13 inchangé, défaut déjà présent avant T14) : ce même bouton relit `colLocaux` sans reconstruire `colFiche`.
  Une écriture faite juste après « Actualiser » a donc la même faiblesse que C1. Il faudrait que `loc_btnCharger` se termine par `Select(loc_btnExtra)` :
  c'est à décider par l'architecte.

## MINEUR

### M1. L'échec de la lecture du projet est gardé 10 min
- Où : `Scr_Local.OnVisible`, `loc_btnExtra.OnSelect`, `loc_btnVoir.OnSelect`, branche `Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ...)))`
  (l. 144), et `CLE_OK` (l. 153).
- Si « Liste des projets » ne répond pas, `gFicheCle` est quand même posée, car la clé ne dépend pas du projet. Pendant 10 min, la rubrique Projet reste vide
  pour ce local, alors qu'avant chaque visite réessayait.
- Correction : `IfError(Set(gProjet, ...); Set(gProjCle, gCleLocal), Set(gProjCle, ""))` dans la branche,
  `Set(gProjCle, "")` à côté de `Set(gHelCle, "")`, `&& gProjCle = gCleLocal` dans `CLE_OK`, et ajouter `gProjCle` à `NOUVEAUX`.

### M2. Pendant la lecture d'un nouvel étage, les listes montrent encore l'ancien étage sous le voile
- Où : `Scr_Etage.eta_galLocaux.Items`, `eta_galServices.Items`, `eta_lblPied.Text`, `eta_lblServS.Text` (B1, `gEtageVu`).
- `eta_ddBloc` et `eta_btnNiv` changent `gNav`, puis `Select(eta_btnVoir)`. `gEtageVu` n'est posé qu'en fin de lecture. Le voile de chargement
  est transparent à 55 % (`fill-opacity='0.55'`), donc l'ancienne liste reste visible derrière, alors qu'avant la nouvelle liste apparaissait.
  Le défaut est passager ; aucune donnée n'est fausse à la fin.
- Correction, si l'écart gêne en aperçu : dans les 3 copies de Scr_Etage, poser `Set(gEtageVu, k)` juste après `Set(gCleEtage, k)`, en plus de la fin.

## Vérifié sans défaut
- Sémantique Power Fx :
  - `Switch(k, ...)` dans `UpdateIf` rend partout du texte, avec les mêmes expressions que la construction (`A._lire`). `'Existe?'` est du texte (comparé à « Non »).
  - Toutes les références sont qualifiées par `l.` ou `pr.`, et `colFiche` n'a pas de colonne `l` ni `pr`.
  - `LookUp(colRub, rub = ThisItem.rub)` n'est pas ambigu : `ThisItem` qualifie le côté galerie.
  - `colRub` utilise l'alias `As r` ; `colFamRef` utilise `As f` / `As x`, et `Filter(t, Dom = x.Dom)` est correct.
  - `Patch(x, {Prem: ...})` sur un enregistrement est valide.
  - `Coalesce(gElE1…gElE5)` ignore les "" ; `Coalesce(i.ID, 0)` est inchangé.
  - Les galeries qui lisent `ThisItem.Prem` (`inf_galFam`, `fic_galLignes`) sont bien liées à `colInflAff`.
- `Concurrent` : aucun `UpdateContext`. Chaque branche a ses propres variables et collections (Local : 6 branches ; Elements : `gElE1`…`gElE5`, `colElCodes`).
  `gMsg` n'est écrit que dans une branche.
- Fraîcheur après écriture :
  - l'entrée de Relire vide `gFicheCle` et `gInflCle` avant toute écriture ;
  - après une écriture, `Navigate(Scr_Local)` ou `Navigate(Scr_Influences)` passe par le chemin lent ;
  - en cas de conflit, `gGarderSaisie` est faux, donc l'écran est relu comme le promet le message ;
  - Utilisation (`Patch('HEL-ISE')`) invalide aussi à l'entrée ;
  - « Réécrire le journal » vide `gFicheCle`.
  Les éléments ne sont jamais écrits, donc `gElemCle` n'a pas à être vidé.
  La base de conflit des influences (`colInfl`) vient de la même lecture que `colInflAff` : elle reste cohérente même avec le cache A6.
- Texte identique :
  - premier local : `colFiche` est vide, donc elle est construite ;
  - local sans projet : `pr` est vide dans les deux chemins ;
  - local sans élément : `colElem` est vide et la clé est posée ;
  - modification : comptage sur `e` en direct, `q.nv` seulement hors modification ;
  - `Width` vaut 0 sur les lignes qui ne sont pas des titres (elles sont invisibles).
  Les `With` de B7 sont équivalents.
- Navigation :
  - `gEtageVu` est posé dans tous les chemins qui entrent dans Scr_Local et Scr_Etage, ou qui y changent d'étage (`loc_btnVoir`, `eta_btnVoir`, branche « en cache ») ;
  - Scr_Utilisation ne s'ouvre que depuis Scr_Etage ;
  - `gLocalID` n'est posé que dans Scr_Local. Le parcours « voisin B puis voisin A puis fiche » reste cohérent (`colInfl`, `colInflAff`, `gProjet` sont ceux de A) ;
  - `ele_lblVoisin` vide `gElemCle` ;
  - `gInflCle` est comparé à `gCleLocal`, qui est remis à jour à chaque entrée.
