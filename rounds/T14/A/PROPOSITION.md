# T14, table A (performance-optimizer) : chargements, lectures, caches, parallélisme

Livrables : `optim_a.py` (`ecran(nom, yaml)`, `formules(en)` inchangé), `essai_a.py` (résultat : OK).
Écrans touchés : Scr_Local, Scr_Influences, Scr_Elements, Scr_Relire, Scr_Utilisation. App.Formulas : rien.
Aucun contrôle ajouté ni retiré ; X, Y, Width, Height, Fill, Color identiques ; trois `Text` calculés autrement
(même texte affiché). Garde-fous d'écriture de Scr_Relire non modifiés (relecture Avant → Après, arrêt si `Modifié` a bougé, journal).

Mesures de départ (architecte, aperçu Studio, CHJ/A/N00/001, caches chauds) : clic sur un autre local de la liste ≈ 55 s
(du calcul, pas du réseau) ; Local → Éléments ≈ 10 s ; Éléments → Local ≈ 18 s ; Local → Influences ≈ 4 s.
Les gains ci-dessous ne sont **pas mesurés** : à mesurer en aperçu avec la même sonde.

## Chemin exact du clic dans la liste de gauche (Scr_Local)
`loc_btnL.OnSelect` = `Set(gNav, Patch(gNav, {Local: …})); Select(loc_btnExtra)`. Pas de `Navigate` : OnVisible ne se relance pas.
`loc_btnExtra` relit le local (projet, puis `Concurrent` de 5 lectures), reconstruit `colFiche`, `colInflAff`, `colHist`.
Le changement de `gNav` relance aussi tout ce qui dépend de `gNav`, dont `loc_galListe.Items`
(`SortByColumns(Filter(colLocaux, StartsWith(Title, …)), "Title")` sur jusqu'à 3 000 lignes, puis rendu des 201 lignes)
et `loc_lblListeT`, `loc_lblTitre`, `loc_lblSousT` (4 `LookUp` sur colLocaux).

## Optimisations, classées par gain attendu

### 1. Cache de la fiche par local (Scr_Local.OnVisible) — Éléments → Local, Influences → Local
- Avant : chaque retour sur Scr_Local relit tout (projet, influences, éléments, journal, Heloise) et recalcule fiche, influences, historique.
- Après : `gFicheCle` = local dont tout est en mémoire, posé seulement si les 4 lectures ont réussi et le RGIE est lu ;
  `gFicheQuand` = heure. Si même local et moins de 10 min (même règle que le cache d'étage) : aucune lecture, on remet
  seulement la saisie à zéro (`UpdateIf(colFiche, true, {e: v})`, et les `e…` de colInflAff), comme le faisait la reconstruction.
- Pourquoi plus rapide : 0 appel réseau et aucun recalcul de collection au retour (avant : 6 lectures et 3 reconstructions).
- Fraîcheur : `gFicheCle` est vidé à l'entrée de Scr_Relire et de Scr_Utilisation (avant toute écriture), quand un étage
  est relu (cache d'étage expiré ou Actualiser : 3 copies du chargeur), et par « Réécrire le journal » sur Influences.
  Après une écriture depuis Relire, Relire revient avec `gGarderSaisie = false` : l'écran d'arrivée relit tout.
- Risque : modification faite par un autre utilisateur visible au plus 10 min plus tard au lieu du retour suivant
  (même règle que la liste de l'étage, déjà en cache 10 min). L'écriture reste protégée par le contrôle `Modifié`.
- Test : ouvrir un local, aller dans Éléments, revenir : pas d'animation de chargement longue, mêmes valeurs. Modifier la
  fiche, écrire : au retour, la valeur écrite et la ligne du journal apparaissent. Idem après « Changer l'utilisation ».

### 2. Liste de gauche triée une fois par étage (`colLocEtage`) et `gLoc` — clic dans la liste
- Avant : à chaque clic, `gNav` change, donc Filter sur colLocaux (L ≤ 3 000) + tri + rendu des E lignes, plus 4 LookUp(L).
- Après : `colLocEtage` (même filtre, même tri) est reconstruit seulement si la signature étage + heure de lecture change
  (`gLocEtageSig`, vidée aussi par Relire et Utilisation). `loc_galListe.Items = colLocEtage`,
  `loc_lblListeT = CountRows(colLocEtage)`, `loc_lblTitre`/`loc_lblSousT` lisent `gLoc` (posé une fois par chargement).
- Pourquoi : la galerie garde la même table d'un local à l'autre du même étage ; seules les propriétés liées à
  `gCleLocal` (barre, couleur) se recalculent. Estimation : L + E·log E + rendu de E lignes → 0 ; 4L → 0.
- Risque : si colLocaux changeait sans passer par Relire, Utilisation ou un rechargement d'étage, la liste ne suivrait pas ;
  il n'existe pas d'autre écriture dans colLocaux dans le code actuel.
- Test : cliquer plusieurs locaux du même étage, vérifier nom, numéro, surlignage, nombre « N locaux à l'étage ».

### 3. Fiche mise à jour en place (colFiche) — clic dans la liste
- Avant : `ClearCollect` des 39 cellules (4 `Choices()` concaténés), donc 39 cellules recréées avec leurs ~12 contrôles
  (champ texte, liste déroulante, bascule…).
- Après : si colFiche a déjà ses 39 cellules (structure fixe), deux `UpdateIf` : `v` par `Switch(k, …)` depuis `gLoc`/`gProjet`,
  puis `e = v`. Première visite : construction d'origine inchangée.
- Pourquoi : pas de reconstruction de galerie ni de `Choices()` ; probable gros poste du gel de 55 s (à mesurer).
- Risque : si une colonne change de type, le `Switch` doit rester en texte (même expressions que T13, `A._lire`).
- Test : comparer la fiche de 3 locaux (dont un sans projet, un avec choix vides) avant / après ; passer en Modifier.

### 4. Familles RGIE précalculées (`colRefFam`) — Scr_Local, Scr_Influences
- Avant : `colInflAff` = pour chaque famille (F = 17) : Filter, First, Min(Filter Domaine), Min, CountRows sur colRefInfl
  (≈ F × 5R opérations, R non mesuré).
- Après : `colRefFam` (Fam, Lib, Dom, ODom, OFam, NbVal) calculé une fois par session quand le RGIE est lu (référentiel
  statique) ; `colInflAff` ne fait plus que LookUp(colInfl) + LookUp(colRefInfl, ID) par famille. Mêmes colonnes, même ordre.
- Risque : faible ; si le référentiel est relu (jamais après un succès), colRefFam reste celui de la première lecture.

### 5. Lectures en parallèle — Scr_Elements, Scr_Local
- Scr_Elements, première visite : garanties, entretien, datasheet, types, fichiers et codes HEL-Element passent de
  6 lectures séquentielles à un `Concurrent` de 6 branches. Chaque branche a sa propre variable d'erreur (`gElE1…5`) ;
  `gElRefLu` n'est posé que si les 5 ont réussi ; message identique. Même traitement dans `ele_lblVoisin`.
- Scr_Local : `LookUp('Liste des projets', …)` entre dans le `Concurrent` (il était seul, avant). `gProjet` n'est utilisé
  qu'après.
- Règles respectées : aucune variable ni collection affectée dans deux branches, pas d'`UpdateContext` dans `Concurrent`
  (vérifié par essai_a.py).

### 6. Pas de relecture de ce qui vient d'être lu — Scr_Influences, Scr_Elements
- Influences : si `gInflCle = gCleLocal` (posé par la lecture réussie de colInfl, sur Scr_Local ou ici) et moins de 10 min,
  pas de lecture ni de recalcul : remise à zéro des `e…` seulement. Sinon lecture d'origine (avec `gCleInfl` recalculé).
- Éléments : `colElem` n'est relu que si `gElemCle <> gCleLocal` ou plus de 10 min ; `ele_lblVoisin` vide la clé.
- Fraîcheur : Relire vide `gInflCle` avant d'écrire ; après une écriture d'influences, Influences relit.

## Bug du panneau de droite (Scr_Influences)
Non reproduit par l'architecte dans la version actuelle. Dans le YAML, `locEdit` n'est remis à `false` que par
l'OnVisible (hors retour de Relire) et par `inf_lblAnnuler` ; `inf_btnFermer` ne fait que `UpdateContext({locFam: ""})`,
et rien au-dessus de lui ne touche `locEdit`. **Aucune cause certaine : comportement non modifié.**
Hypothèse à vérifier : quand un message est affiché (`gMsg`, par exemple après « Valeur normale pour les N familles » ou
après une écriture), `inf_rectMsg` (X 814–1334, Y 128–184) et son lien « Fermer » (`inf_lblMsgFermer`, X 1260–1320)
recouvrent la croix du panneau (X 1302–1338, Y 150–186). Le clic ferme alors le message, pas le panneau, ce qui peut
se confondre avec un changement de mode. Autre piste : une ancienne version collée dans Studio.

## Non traité ici (laissé à la table B ou à plus tard)
- `eta_galServices` (Scr_Etage) : `ForAll(Distinct(…))` avec Filter par service (services × E) ; seulement sur Scr_Etage.
- Scr_Coupe, Scr_Etage : OnVisible déjà en cache (PRISME une fois, étage 10 min).
- Les compteurs textuels de Scr_Local montent (41 → 38 LookUp, 44 → 45 Filter) parce que la construction d'origine
  est gardée pour la première visite et que la branche « en mémoire » s'ajoute ; à l'exécution, le chemin courant en fait moins.

## Tests en aperçu (dans l'ordre)
1. Étage CHJ/A/N00, local 001 : sonde ; cliquer 002, 003 dans la liste (cible : nettement sous 55 s).
2. Local → Éléments → Local ; Local → Influences → Local (cible : pas de relecture).
3. Modifier la fiche, Relire, écrire : la valeur et le journal apparaissent au retour ; liste de gauche à jour.
4. Influences : Modifier, AH → AH2, fermer le panneau, Relire, écrire : retour sur Influences avec la nouvelle valeur ;
   puis Local : résumé « influences » et journal à jour.
5. Éléments première visite : garanties, fiches, listing PDF présents ; couper le réseau : message d'erreur identique.
