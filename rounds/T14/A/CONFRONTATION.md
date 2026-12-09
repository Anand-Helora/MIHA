# T14, tour 2 : la table A (performance) relit la table B (calcul dans les contrôles)

Je n'ai pas édité les fichiers de B. Le sujet du panneau de droite est clos (comportement actuel gardé), je n'y reviens pas.
`python3 rounds/T14/B/essai_b.py` : RÉSULTAT ok. Contrôles et propriétés identiques, fxcheck ok, conversion fr ok.
Clic local estimé par B : 37 581 → 18 589 opérations. Ces chiffres sont calculés sur des tailles supposées, pas mesurés.

## Verdict, optimisation par optimisation

| B | Verdict | Raison |
|---|---|---|
| B1 `gEtageVu` dans les listes (Local, Étage, Éléments, Utilisation) | **Retenir, remplace A2** | Il vise la même cause que A2 (recalcul de `loc_galListe` à chaque `Set(gNav)`) sans créer de nouvelle collection, et il couvre aussi `Scr_Etage` (déjà chargé, recalculé lui aussi), ce que A2 ne faisait pas. Les formules dépendent toujours de `colLocaux` : une écriture les met donc à jour sans invalidation. Mieux que `colLocEtage`, qui demande `gLocEtageSig`. |
| B1 bis `NumLoc` (AddColumns dans `loc_galListe`) | Retenir | 3 `Last(Split())` par ligne remplacés par 1, même texte affiché. |
| B2 `gLoc` | **Fusionner avec A** (identiques) | Même variable, même endroit, même usage dans `loc_lblTitre`/`loc_lblSousT`. On garde une seule écriture. |
| B3 `gBlocsCle`, `gPlanCle` | Retenir | Hors du périmètre de A. Ça évite de réveiller `CoupeSvg` et la vignette du plan pour rien. Utile pour Éléments → Local (18 s mesurées). |
| B4 `colFamRef` + `Prem` | **Retenir, remplace A4** | C'est la même idée que `colRefFam` (A4), avec deux avantages : il est reconstruit si le nombre de lignes du référentiel change, et `Prem` supprime un `Min(Filter())` par ligne dans `inf_galFam` et `fic_galLignes`. |
| B5 `gOpts` | Retenir | A3 (mise à jour en place) ne garde `Choices()` que pour la 1re construction ; `gOpts` couvre ce cas. Les deux se complètent. |
| B6 `gElemCle` (Éléments ne relit pas `colElem`) | **Fusionner avec A6** | Base B : son `ele_lblVoisin` pose la clé du voisin, ce qui est plus juste que ma remise à vide. On y greffe la durée de 10 min de A (`gElemQuand`), sans quoi un élément modifié dans la GMAO n'apparaît qu'au changement de local. |
| B7 `nt`/`nv` dans `colFiche` | Retenir **avec correction si A3 est gardé** | Voir le risque 1. |
| B7 `With` (lblAction, lblFeuilleT/S, imgRadio, lblVTag) | Retenir | Sans risque : même valeur, moins de LookUp. |

Pièces de A que B ne couvre pas et qu'il faut garder : A1 (cache de la fiche par local à l'OnVisible, plus les invalidations dans
Relire, Utilisation, le rechargement d'étage et « Réécrire le journal » d'Influences), A3 (colFiche mise à jour en place),
A5 (projet dans le `Concurrent` ; 6 lectures de référentiels d'Éléments en parallèle) et A6 côté Influences (pas de relecture de `colInfl`).

## Bugs et risques dans le code de B

1. **`nv` figé à la construction** (B7). Il est juste dans B seul, puisque `v` n'y bouge jamais. Avec A3, `v` est réécrit en place
   au changement de local et `nv` deviendrait faux : les titres de rubrique montreraient « n / N » de l'ancien local, ce qui est un
   changement visible. Correction à la fusion : après l'`UpdateIf` de `v`, faire
   `ClearCollect(colNv, ForAll(Distinct(colFiche, rub) As r, {rub: r.Value, n: CountIf(colFiche, rub = r.Value && typ <> "titre" && !IsBlank(v))}))`
   puis `UpdateIf(colFiche, true, {nv: LookUp(colNv, rub = rub).n})`. Attention à l'ambiguïté du nom `rub` : nommer la colonne
   de `colNv` autrement, par exemple `r`. On ne fait pas un `UpdateIf` qui relit `colFiche` dans sa propre formule.
2. **B6 sans expiration** : `gElemCle` n'est vidé qu'en cas d'échec. HEL-Element est en lecture seule dans MIHA, mais il peut être
   modifié ailleurs. Il faut ajouter `DateDiff(gElemQuand, Now(), TimeUnit.Minutes) < 10`, comme pour l'étage.
3. **B1, chemins qui changent d'étage** : B les a relevés pour `Scr_Etage`. Sur `Scr_Local`, la recherche (`loc_txtAller`) fait
   `Select(loc_btnVoir)`, qui pose bien `gEtageVu`. Reste à tester en aperçu : `Scr_Bordereau → Scr_Elements` (Navigate direct)
   et `loc_galRes` (résultat de recherche). Si l'un d'eux change d'étage sans `OnVisible` ni `btnVoir`, `ele_galVoisins` et la liste
   de gauche resteraient sur l'ancien étage.
4. **B3, clés par nombre de lignes** (`CountRows(colBU)`, `CountRows(colPrisme)`) : si une source est relue avec le même nombre
   de lignes mais un contenu différent, la clé ne change pas. Ces sources ne sont lues qu'une fois par session : risque faible, à écrire.
5. **B2 `gLoc`** : `loc_lblTitre` n'est plus réactif à `colLocaux`. Si `loc_btnCharger` relisait l'étage sans recharger la fiche,
   le titre resterait l'ancien. Rien n'appelle `loc_btnCharger` aujourd'hui ; c'est le même risque dans A.
6. **Concurrent** : B ne pose `gElemCle` que dans une branche, c'est conforme. Je n'ai vu dans B ni `UpdateContext` ni double
   affectation dans un `Concurrent`.
7. **Délégation** : aucune lecture SharePoint n'est modifiée par B (B6 garde le même `Filter` délégable). Rien à signaler.
8. **Fraîcheur après écriture, dans B seul** : `Scr_Local` relit toujours tout à l'OnVisible et `Scr_Influences` relit `colInfl`.
   C'est donc correct ; les clés ajoutées (`gElemCle`, `gBlocsCle`, `gPlanCle`, `gFamRefN`) ne portent pas sur des données que MIHA écrit.
   À la fusion avec A1/A6, il faut garder les invalidations de A (`Scr_Relire` et `Scr_Utilisation` vident `gFicheCle` et `gInflCle`
   à leur entrée).
9. **Changement visible** : je n'en vois aucun dans B. `NumLoc` donne le même texte ; `Prem` donne la même condition, car `colInflAff`
   n'est modifié que sur les colonnes `e…`.

## Conflits textuels entre optim_a et optim_b

On ne peut pas enchaîner les deux modules (essai fait) :
- A puis B : `Scr_Local` échoue sur `Set(gEtageVu, k)))`, parce que A y ajoute `Set(gFicheCle, "")`. `Scr_Influences` échoue : B ne
  retrouve plus la construction de `colInflAff`. `Scr_Elements` échoue : `ELEM_EL` est trouvé 1 fois au lieu de 2.
- B puis A : `Scr_Local` échoue, parce que A remplace la chaîne « fiche » entière et que B l'a déjà modifiée. Mêmes échecs sur
  `Scr_Influences` et `Scr_Elements`.

Formules touchées par les deux tables :
- `Scr_Local` : la chaîne de lecture de la fiche (OnVisible, `loc_btnExtra`, `loc_btnVoir`). A la remplace en bloc ; B en modifie
  les morceaux (`gLoc`, `gLocalID`, `gProjetID`, branche `colElem`, `colFiche`, `colInflAff`). Le bloc « étage » : A ajoute
  `Set(gFicheCle, "")`, B ajoute une branche « sinon ». `loc_galListe.Items`, `loc_lblListeT` : A passe par `colLocEtage`, B par
  `gEtageVu`. `loc_lblTitre` et `loc_lblSousT` : même résultat (`gLoc`).
- `Scr_Influences` : construction de `colInflAff` (`colRefFam` dans A, `colFamRef` dans B) ; A emballe en plus l'OnVisible dans
  un test de cache.
- `Scr_Elements` : la lecture de `colElem` (OnVisible et `ele_lblVoisin`).
- Aucun conflit sur `Scr_Etage`, `Scr_Coupe`, `Scr_FicheInfl` (B seul), ni sur `Scr_Relire` (A seul). Sur `Scr_Utilisation`, les
  deux tables touchent des formules différentes (OnVisible pour A, `uti_ddTous` pour B).

## Ordre de fusion proposé

Base : **optim_b.py**. Ses remplacements sont fins (`rep_prop` par propriété) et il couvre plus d'écrans. A s'y greffe ensuite,
réécrit pour viser le texte produit par B, avec un module qui applique B puis les greffes et des `assert` sur le texte de B :
1. A5 : `Set(gProjet, …)` dans le `Concurrent` de la fiche, et les clés par branche (`gInflCle`/`gInflQuand`, `gJourCle`,
   `gHelCle`, `gElemQuand`) dans la chaîne de B.
2. A1 : test de cache `gFicheCle` à l'OnVisible de `Scr_Local`, placé après le bloc « étage » de B (qui pose `gEtageVu`), plus
   `Set(gFicheCle, "")` dans le chargeur d'étage (3 copies) et les invalidations de `Scr_Relire`, `Scr_Utilisation` et
   `inf_lblRejouer`.
3. A6 Influences : le test `gInflCle` emballe `INFL_LIRE` + `INFL_N` de B. A6 Éléments : on garde B6 et on ajoute la durée de 10 min.
4. A5 Éléments : les 6 lectures de référentiels en `Concurrent` (formule que B ne touche pas, donc greffe directe).
5. A3 en dernier, avec la correction `nv` (risque 1) ; la 1re construction reste celle de B (`gOpts`, `nt`/`nv`).
6. On abandonne A2 (`colLocEtage`, `gLocEtageSig`) et A4 (`colRefFam`) : B1 et B4 les remplacent.

Tests après fusion : `essai_b.py` (estimations), puis `essai_a.py` (Concurrent, invalidations, propriétés visuelles), sur la sortie
fusionnée. Ensuite, la sonde de l'architecte en aperçu : clic sur un autre local, Éléments ↔ Local, Influences ↔ Local, et une
écriture fiche puis une écriture influences (valeur et journal visibles au retour).
