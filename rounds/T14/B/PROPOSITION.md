# T14 — Table B (code-simplifier, database-reviewer) : moins de calcul dans les contrôles

Livrables : `optim_b.py` (`ecran`, `formules`), `essai_b.py` (à lancer : `python3 rounds/T14/B/essai_b.py`).
Aucun contrôle ajouté ni déplacé ; aucune couleur, aucun texte affiché changé. Les écritures SharePoint et leurs garde-fous ne sont pas touchés.
Les durées ne sont pas mesurées ici : les chiffres d'opérations sont une **estimation** (tailles supposées, en tête d'`essai_b.py`).

## Ce qui gèle au clic sur un autre local (mesure de l'architecte : environ 55 s)

Le clic (`loc_btnL`) fait `Set(gNav, Patch(gNav, {Local: …}))`. Power Apps suit les dépendances **par variable**, pas par champ :
toute formule qui lit `gNav` (même seulement `gNav.Site`, `gNav.Etage`) est recalculée, **sur tous les écrans déjà chargés**.
Or les listes d'étage lisent la clé d'étage dans `gNav` :
- `Scr_Local` : `loc_galListe.Items` (Filter de `colLocaux`, jusqu'à 3 000 lignes, puis tri) : la galerie de 201 lignes est refaite à chaque clic ; `loc_lblListeT` refait le même Filter.
- `Scr_Etage` (chargé dès qu'on est passé par l'étage) : `eta_galLocaux` (Filter avec 3 tests `in` par ligne + tri, 201 lignes redessinées), `eta_galServices` (Filter, Distinct, puis un Filter par service), `eta_lblPied` et `eta_lblServS` (deux Filter + Sum de plus), quatre `LookUp(colEtagesLus…)`.
- `Scr_Utilisation.uti_ddTous`, `Scr_Elements.ele_galVoisins`.
Ensuite `loc_btnExtra` refait 5 `LookUp(colLocaux, Title = gCleLocal)` en chaîne + 4 dans les libellés, reconstruit `colInflAff` (Filter et Min sur le référentiel RGIE pour chaque famille), et les titres de rubrique de la fiche refont 4 `CountIf(colFiche)` par ligne.
Rien n'est en O(n²) sur `colLocaux` dans une ligne de galerie ; le coût vient des **recalculs en cascade** de formules qui n'auraient pas dû dépendre du local, et des galeries de 201 lignes redessinées.

Estimation `essai_b.py` (formules réactives touchées par le clic, tous écrans chargés) : **37 581 → 18 589** opérations ;
`Scr_Etage` 3 911 → 645 ; `Scr_Local` 23 083 → 7 800. Chaîne du clic : `LookUp(colLocaux)` 27 000 → 3 000 ; `colInflAff` 6 529 → 2 329.
Surtout : `loc_galListe` et `eta_galLocaux` (2 × 201 lignes) ne sont plus redessinées au changement de local.

## Optimisations, par gain attendu

### B1. Clé d'étage `gEtageVu` au lieu de `gNav` dans les listes (gain : le plus fort)
- `gEtageVu` existe déjà (« SITE/BLOC/ETAGE/ ») : `Scr_Etage` le pose à chaque entrée et à chaque changement d'étage (`eta_btnVoir`, `eta_btnCharger`). `Scr_Local` ne le posait qu'en lecture d'étage : ajout, dans le bloc « étage » de `OnVisible` et `loc_btnVoir`, de `If(gEtageVu <> clé, Set(gEtageVu, clé))` quand l'étage est déjà en cache (le `If` évite de réveiller les listes si rien n'a changé).
- Passent sur `gEtageVu` : `loc_galListe.Items`, `loc_lblListeT`, `eta_galLocaux`, `eta_galServices`, `eta_lblPied`, `eta_lblServS`, `eta_lblLu`, `eta_lblListeT`, `eta_lblListeD` (texte et couleur), `ele_galVoisins`, `uti_ddTous` (site = début de `gEtageVu`). Les `On…` (lectures) gardent `gNav`.
- Pourquoi plus rapide : un changement de local ne change plus `gEtageVu` ni `colLocaux` : ces formules ne sont plus recalculées et leurs galeries ne sont plus redessinées.
- Fraîcheur : les formules dépendent toujours de `colLocaux` ; après une écriture (Relire, Utilisation, Actualiser) elles se recalculent comme avant.
- Risque : un chemin qui changerait d'étage sans passer par `OnVisible` / `eta_btnVoir` / `loc_btnVoir`. Relevé : `eta_ddBloc`, `eta_btnNiv`, `eta_btnRes`, `eta_txtAller` appellent `eta_btnVoir` ; les autres naviguent vers un écran dont l'`OnVisible` pose la clé.
- Test : Étage A/N00 → local 001 → cliquer 002, 003 dans la liste de gauche (liste et surbrillance justes) ; changer d'étage par le sélecteur de bloc et par les niveaux ; recherche « A +1 » depuis la fiche.

### B2. `gLoc` : une lecture de `colLocaux` par local (Scr_Local)
- Après `Set(gCleInfl, …)` (3 chaînes : `OnVisible`, `loc_btnExtra`, `loc_btnVoir`) : `Set(gLoc, LookUp(colLocaux, Title = gCleLocal))`. `gLocalID`, `gProjetID`, la ligne `l` de `colFiche`, `loc_lblTitre`, `loc_lblSousT` (3 LookUp) lisent `gLoc`.
- Pourquoi : 9 parcours de `colLocaux` → 1 par changement de local ; les libellés n'en font plus aucun.
- Fraîcheur : `gLoc` est reposé à chaque chargement de fiche ; après Relire, le retour passe par `OnVisible` (sauf « Revenir à la saisie », où rien n'a été écrit).
- Non appliqué à `ele_lblSous` et `bor_lblLocal` : `ele_lblVoisin` change de local sans repasser par la fiche.
- Test : ouvrir 001, modifier le nom, écrire : titre et sous-titre montrent le nouveau nom au retour.

### B3. `gBlocs` et `gPlan` recalculés seulement si le site ou l'étage change
- `Set(gBlocs, BlocsDe(…))` (Local, Étage, Coupe : 6 endroits) gardé par `gBlocsCle` (pôle/site/nombre de lignes de `colBU`) ; `Set(gPlan, …)` (Local, Étage : 4 endroits) gardé par `gPlanCle` (étage + nombre de lignes de `colPrisme`).
- Pourquoi : chaque `Set` d'une table ou d'un enregistrement neuf réveille `CoupeSvg`, les galeries de niveaux et la vignette du plan (image rechargée) sur tous les écrans chargés, même si la valeur est identique. Utile surtout pour Éléments → Local (mesuré 18 s) et Étage ↔ Local.
- Risque : faible ; si PRISME est relu (nombre de lignes différent), la clé change et le plan est recalculé.
- Test : Coupe → bloc → étage → local → retour étage : même coupe, même plan.

### B4. Familles RGIE : partie fixe calculée une fois (`colFamRef`), colonne `Prem`
- `colInflAff` était refait à chaque local (Local, et encore sur Influences) avec, pour chaque famille, `Filter`, `First`, `Min(Filter)` sur tout le référentiel. Désormais `colFamRef` (Fam, Lib, Dom, ODom, OFam, NbVal, Prem) est construit une fois quand le référentiel est lu (reconstruit si son nombre de lignes change) ; par local il ne reste que 2 LookUp par famille.
- `Prem` (première famille de son domaine) remplace `Min(Filter(colInflAff, Dom = ThisItem.Dom), OFam)` calculé **dans chaque ligne** de `inf_galFam` (2 propriétés) et `fic_galLignes` (2 propriétés).
- Endroits qui modifient `colInflAff`, vérifiés : les 5 `ClearCollect` (tous remplacés par le même texte, qui porte `Prem`), `Patch` de `inf_btnV` et `inf_lblNormales`, `UpdateIf` d'Annuler / Modifier : ils ne touchent que `eRef`, `eCode`, `eVal`, `eNormal`, `Prem` reste juste.
- Test : Influences de CHJ/A/N00/001 : domaines affichés une fois, séparateurs forts aux mêmes lignes ; Fiche des influences idem.

### B5. Options des listes de choix une fois par session (`gOpts`)
- Les 4 `Concat(Choices([@'HEL-ISE'].'…'), Value, ";")` étaient refaits à chaque fiche (3 chaînes × 4). `gOpts` est posé si vide, `colFiche` lit `gOpts.typ`, `.sol`, `.feu`, `.elec`.
- Risque : un choix ajouté dans SharePoint pendant la session n'apparaît qu'au prochain lancement (comme les autres référentiels).

### B6. `colElem` : pas de relecture par Éléments pour le même local (`gElemCle`)
- La fiche lit déjà `colElem` du local (dans son `Concurrent`) et pose `gElemCle` (vidé en cas d'échec). `Scr_Elements.OnVisible` et `ele_lblVoisin` ne relisent que si `gElemCle <> gCleLocal`.
- Pourquoi : une lecture réseau en moins à chaque Local → Éléments (mesuré 10 s). HEL-Element est en lecture seule dans MIHA.
- Concurrent : `gElemCle` n'est posé que dans une seule branche.
- Recouvre l'angle de la table A (lectures) : à fusionner avec sa version si elle touche aussi ces lignes.

### B7. Formules plus simples dans les contrôles
- `colFiche` reçoit `nt` (champs de la rubrique) et `nv` (champs renseignés à la lecture), calculés une fois à la construction. Hors modification, `loc_lblVal` (texte, couleur) et `loc_rectRempli` (largeur, visible) ne parcourent plus `colFiche` ; en modification, un seul `CountIf` sur `e`. `v` n'est jamais modifié après construction (les Patch, UpdateIf ne touchent que `e`).
- `loc_galListe` : colonne `NumLoc` (numéro du local) au lieu de 3 `Last(Split(Title, "/"))` par ligne.
- `With` pour ne calculer qu'une fois : `loc_lblAction`, `inf_lblAction` (compte des changements), `inf_lblFeuilleT`, `inf_lblFeuilleS` (5 LookUp → 1), `inf_imgRadio`, `inf_lblVTag` (par ligne de valeur).

## Non fait, proposé
- `Scr_Coupe` lit `gNav` dans ~40 formules dont `CoupeSvg` : il reste recalculé à chaque changement de local. Remède propre : sortir le numéro de local de `gNav` (variable `gLocal`) ; touche tous les écrans et le générateur, à décider.
- `Scr_Influences.OnVisible` relit `colInfl` et reconstruit `colInflAff` juste après la fiche (angle table A ; avec B4 la reconstruction est déjà moins chère).
- `LookUp('Liste des projets')` séquentiel à chaque fiche : cache par `gProjetID` (angle table A).
- `ele_lblSous`, `bor_lblLocal` : un LookUp de `colLocaux` chacun, à passer sur `gLoc` si Éléments pose aussi `gLoc` au changement de voisin.

## Bug du panneau de droite (Scr_Influences) : pas de cause certaine, aucun changement
- `locEdit` ne repasse à `false` que dans `inf_lblAnnuler` (1030, 76, 96 × 40) et dans `OnVisible` (si `gGarderSaisie` est faux). `inf_btnFermer` ne fait que `UpdateContext({locFam: ""})`.
- Calques au-dessus de la croix (1302, 150, 36 × 36) : seulement `inf_rectMsg` et `inf_lblMsgFermer` (« Fermer » du message, `Set(gMsg, "")`) quand un message est affiché, par exemple après « Valeur normale pour les familles non encodées » ; ils masquent la croix mais ne quittent pas la modification.
- L'architecte ne reproduit pas le défaut dans la version actuelle. Hypothèses : version antérieure testée ; ou sortie de l'écran puis retour (`OnVisible` remet `locEdit` à faux, ce qui est voulu). B ne modifie rien ici.

## Résultat de `essai_b.py`
Contrôles, ordre et propriétés identiques ; fxcheck « ok » sur toutes les formules ; conversion française sans erreur ; RÉSULTAT : ok.
Compteurs (avant → après) : Scr_Local LookUp 41 → 31, Filter 44 → 47, CountRows 27 → 44, ForAll 13 → 22 ; Scr_Influences LookUp 34 → 27 ; Scr_FicheInfl Filter 2 → 0.
Les hausses viennent des gardes et du précalcul **dans les OnVisible** (exécutés une fois), pas des contrôles. OnVisible : Local 9 960 → 11 027 caractères, Influences 1 442 → 1 795, Étage 2 036 → 2 362.
