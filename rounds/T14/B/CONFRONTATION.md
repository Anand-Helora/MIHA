# T14, tour 2 — revue par B du travail de A

J'ai lancé `essai_a.py` : il donne « Résultat : OK », avec fx « ok » sur tous les écrans.
OnVisible : Local 9 961 → 12 456 caractères, Influences 1 443 → 1 926, Elements 1 677 → 2 310.
Panneau de droite : sujet clos, Anand garde le comportement actuel. Je ne l'ai pas touché.

## Verdict sur chaque optimisation de A

| A | Verdict | Raison |
|---|---------|--------|
| A1 cache de la fiche par local, 10 min (`gFicheCle`) | **retenir** | C'est le seul remède pour Éléments → Local (18 s) et Influences → Local. Les invalidations sont bonnes (voir plus bas). B n'avait rien d'équivalent. |
| A2 `colLocEtage` + `gLoc` | **retenir, fusionner avec B1 et B2** | `gLoc` est identique à B2 : on supprime B2. Pour la liste de gauche, `colLocEtage` vaut B1 sur Scr_Local. On y ajoute la colonne `NumLoc` de B7 dans le `ClearCollect`. B1 reste nécessaire pour Scr_Etage, Scr_Elements (`ele_galVoisins`) et Scr_Utilisation (`uti_ddTous`), que A ne touche pas. Ces écrans sont aussi recalculés au clic sur un local quand ils sont déjà chargés. |
| A3 mise à jour de colFiche sur place (`UpdateIf` + `Switch`) | **retenir, avec une correction** | La galerie de 39 cellules n'est plus recréée. C'est probablement le gros poste du gel. Mais c'est **incompatible avec les colonnes `nt`/`nv` de B7** : `v` change sans que `nv` soit recalculé. Voir la correction plus bas. |
| A4 `colRefFam` | **fusionner avec B4** | C'est le même calcul. On garde le texte de A et on y ajoute la colonne `Prem` de B4 : une passe `ForAll(t As x, Patch(x, {Prem: …}))` dans la construction, et `Prem: p.Prem` dans `colInflAff`. On garde aussi les 4 remplacements de B4 dans les lignes de `inf_galFam` / `fic_galLignes`. |
| A5 lectures en parallèle (Éléments ×6, projet dans le Concurrent) | **retenir** | Chaque variable n'est affectée que dans une seule branche (`gElE1…5`, `gElCodesLu`, `gProjet`) ; aucun `UpdateContext`. Le message d'erreur reste le même. |
| A6 Influences et Éléments ne relisent pas ce qui vient d'être lu | **retenir, à la place de B6** | La version de A a un délai de 10 min et vide la clé dans `ele_lblVoisin`. B6 fait la même chose sans délai : on supprime B6. |

## Ce qui reste de B après la fusion
B1 (hors Scr_Local), B3 (`gBlocs` et `gPlan` gardés, sur Local, Étage et Coupe), `Prem` de B4, B5 (`gOpts` : il ne sert plus qu'à la première construction de colFiche, gain faible mais sans risque), les `With` de B7 et `NumLoc`.
**Abandonnés : B2 et B6** (déjà faits par A), et **`nt`/`nv` sous leur forme actuelle** (remplacés par `colRub`, voir le risque 1).

## Bugs et risques dans le code de A

1. **Colonne précalculée et UpdateIf (seulement après fusion).** Si on garde `nt`/`nv` de B7 dans colFiche, l'`UpdateIf` de A3 change `v` sans recalculer `nv` : les compteurs de rubrique (« 3 / 5 ») et la barre de remplissage seraient faux à partir du 2e local.
   Correction proposée : enlever `nt`/`nv` de colFiche. Après chaque construction ou mise à jour (3 chaînes), on reconstruit une petite collection :
   `ClearCollect(colRub, ForAll(Filter(colFiche, typ = "titre") As r, {rub: r.rub, nt: CountIf(colFiche, rub = r.rub && typ <> "titre"), nv: CountIf(colFiche, rub = r.rub && typ <> "titre" && !IsBlank(v))}))`.
   Elle lit colFiche mais écrit dans une autre collection, donc pas d'auto-modification pendant un parcours. Les titres lisent ensuite `LookUp(colRub, rub = ThisItem.rub)`, une recherche dans 5 lignes. Le chemin rapide d'OnVisible ne touche que `e`, donc colRub reste juste.
2. **Fraîcheur du cache de fiche (A1).** Les changements faits par un autre utilisateur apparaissent jusqu'à 10 min plus tard au lieu du retour suivant. Ce risque est assumé par A et c'est la même règle que pour l'étage. Je l'accepte, mais il faut le dire à Anand.
   Invalidations vérifiées :
   - entrée dans Relire et dans Utilisation (avant toute écriture) ;
   - relecture d'un étage (3 copies) ;
   - « Réécrire le journal » sur Influences ;
   - « Réécrire le journal » sur la fiche (`loc_lblRejouer`) fait `Select(loc_btnExtra)`, qui relit toujours.
   Je n'ai pas trouvé d'autre écriture vers HEL-ISE, les influences, le journal ou Heloise.
3. **Invalidation trop large, sans danger.** « Revenir à la saisie » depuis Relire : `gFicheCle` a été vidé à l'entrée de Relire, alors que rien n'a été écrit. La visite suivante relira tout. C'est un coût, pas un bug.
4. **Changement visible possible avec A3.** Avant, le `ClearCollect` remettait la galerie de la fiche en haut quand on changeait de local. Avec la mise à jour sur place, la galerie garde sa position de défilement. À vérifier en aperçu ; si l'écart gêne, ajouter `Reset(loc_galFiche)`.
5. **A3 et le type de `v`.** Le `Switch(k, …)` doit rendre du texte dans tous les cas, comme `A._lire`. Il faut un test avec un local sans projet et un local avec des choix vides : la première construction et la mise à jour doivent donner le même `v`, sinon le compteur « à compléter » change.
6. **OnVisible plus long.** Scr_Local passe de 9 961 à 12 456 caractères (13 500 environ avec B). C'est lisible, mais chaque chaîne existe maintenant en 3 copies (OnVisible, `loc_btnExtra`, `loc_btnVoir`).
   Proposition pour T15 : OnVisible ne garde que le chemin rapide et le bloc étage, puis appelle `Select(loc_btnExtra)` (c'est déjà ce que fait `loc_lblRejouer`). À tester en aperçu avant d'adopter.
7. **Délégation.** Aucune requête ne change : `StartsWith(Title, …)`, `ID = …` et `'Numéro du local GMAO' = …` restent délégables. `ForAll('HEL-Element', …)` lit toute la liste (124 lignes, sous la limite de 500), sans changement.
8. **Concurrent (A).** Le bloc `LOC_ETAGE` (calcul local) est dans une branche du `Concurrent` : c'est permis, mais ça n'apporte rien. Il pourrait passer après. Aucune affectation en double.

## Conflits textuels (vérifiés en composant les deux modules dans les deux ordres)

| Écran | A puis B | B puis A | Cause |
|-------|----------|----------|-------|
| Scr_Local | casse : `Set(gEtageVu, k)))` absent | casse : la chaîne de lecture de A n'est plus trouvée | A réécrit toute la chaîne `loc_btnExtra` et ajoute `Set(gFicheCle, "")` après `Set(gEtageVu, k)`. B y remplace `gLoc`, `colFiche`, `colInflAff` et `colElem`, puis `loc_galListe` et `loc_lblListeT`. |
| Scr_Influences | casse : `colInflAff` introuvable | casse | Les deux remplacent la construction de `colInflAff`. |
| Scr_Elements | casse : colElem ×2 attendu, ×1 trouvé | casse | Les deux posent `gElemCle` sur la même lecture. |
| Scr_Etage, Scr_Coupe, Scr_FicheInfl, Scr_Utilisation, Scr_Relire | composent | composent | Des formules différentes sont touchées. A change l'OnVisible d'Utilisation, B change `uti_ddTous`. |

## Ordre de fusion proposé
**Base : `optim_a.py`.** Il porte les lectures, les caches et les chaînes longues ; c'est le plus gros gain et le plus délicat. B se greffe ensuite, adapté au texte de A :
1. A tel quel (`ecran` de A appliqué en premier).
2. B3 (`gBlocs`, `gPlan`) sur Local, Étage et Coupe. Sur Scr_Local, il faut viser le texte de A ; vérifié : A ne touche pas ces deux instructions.
3. B1 sur Étage, Éléments (`ele_galVoisins`) et Utilisation. Sur Local, ajouter `NumLoc` dans `LOC_ETAGE` de A : `ClearCollect(colLocEtage, AddColumns(SortByColumns(…), NumLoc, Last(Split(Title, "/")).Value))`, puis les 3 formules de ligne de B7. Il faut aussi poser `gEtageVu` quand l'étage est en cache : la fin `Set(gEtageVu, k); Set(gFicheCle, "")))` devient le nouveau texte visé.
4. B4 `Prem` : modifier `FAM_PREP` et `INFL_AFF2` de A (une seule source de texte pour les deux écrans), puis les 4 remplacements de lignes de B.
5. `colRub` (correction du risque 1) dans `fiche_maj()` et après `A.fiche_fx()`. Ensuite, les 4 formules de titre de B7 réécrites sur `colRub`.
6. B5 `gOpts` dans `A.fiche_fx()` (première construction).
7. Les `With` de B7 (Influences : `lblAction`, `lblFeuilleT/S`, `imgRadio`, `lblVTag` ; Local : `lblAction`) : formules que A ne touche pas, elles composent sans changement.
8. Un seul `essai` commun qui reprend les contrôles de A (Concurrent, compteurs) et l'estimation « clic sur un local » de B (37 581 → 18 589 avant fusion ; à recalculer après).
