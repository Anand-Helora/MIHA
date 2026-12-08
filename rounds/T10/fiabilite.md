# T10 — Fiabilité et contradicteur

**ECC appliqué** : `silent-failure-hunter`. Je cherche les replis qui ressemblent à un succès : une collection vide, une coupe sans marque, une liste arrêtée à 2 000 lignes. Pour chacun : le lieu, la gravité, l'impact et la parade.
Contradicteur : je cherche ce qui ralentit ou affiche une information fausse dans la nouvelle architecture.

**Correction préalable.** Les UDF, y compris celles à effets, ne sont plus en préversion depuis septembre 2025 (Studio 2508.3, avec le « nouveau moteur d'analyse »). Les UDT ne le sont plus depuis mai 2026, mais elles ne sont actives d'office que dans les nouvelles applis. Pour NoraH, il faut les activer dans Paramètres > Mises à jour > Nouveau > Types définis par l'utilisateur. Sources : [UDF GA](https://www.microsoft.com/en-us/power-platform/blog/power-apps/power-apps-user-defined-functions-ga/), [UDT GA](https://www.microsoft.com/power-platform/blog/2026/05/13/power-fx-user-defined-types-generally-available/).

## 1. Défaillances silencieuses

**D1. La page de garde masque une erreur de chargement (critique).** Le code actuel (`Scr_Menu:10`) ne relance le chargement que si `colSites` est vide. Si les BU échouent alors que les sites arrivent, le chargement n'est jamais relancé et l'écran Pôle affiche « 0 site ».
- **Parade** : une variable par branche, sans collection partagée dans le `Concurrent` : `IfError(ClearCollect(colBU; …); Set(gErrBU; FirstError.Message))`.
- La garde navigue seulement si toutes ces variables sont vides. Sinon, elle affiche « Chargement impossible : Helora - Business Units » et un bouton Réessayer.
- Les liens des métiers restent `Disabled` jusqu'à `gChargeOk`.
- **Panne simulée** : `If(Param("panne") = "BU"; Error({Kind: ErrorKind.Custom; Message: "Panne simulée"}); ClearCollect(…))`.

**D2. Liste tronquée (haute).** Mesure : `CHJ/A/` s'arrête à 2 000 lignes sans message.
- **Parade** : la formule nommée `gLimite = 2000`, égale au réglage de l'appli.
- Après chaque `ClearCollect`, y compris pour `colBU`, `colSites` et `colExt` (non délégués) : si `CountRows(col) >= gLimite`, un bandeau dit « Liste incomplète (2 000 premières lignes) : choisissez un étage ».

**D3. Cache périmé (haute).** Après une écriture, `colLocaux` garde l'ancienne valeur, et les modifications des autres utilisateurs n'apparaissent pas.
- **Parade (a)** : après une écriture réussie, `Patch(colLocaux; LookUp(colLocaux; ID = r.ID); r)`, où `r` est le retour du Patch.
- **(b)** : on garde la clé `gLocCle` (préfixe) et l'heure de lecture `gLocLu`. Au retour sur l'étage, une requête d'une ligne : `First(Sort(Filter('HEL-ISE'; StartsWith(Titre; gLocCle)); Modifié; SortOrder.Descending)).Modifié > gLocLu`. Si c'est vrai, on recharge.
- **(c)** : le cartouche affiche « lu à 14:32 ».

**D4. Le site reste choisi alors que le pôle change (haute).** Le fil d'Ariane afficherait « PO2 › Jolimont ».
- Le code du site n'est pas unique : CHA figure deux fois dans PO2, et CHT est à la fois dans PO1 et PO7 (`DONNEES_REELLES.md`). `LookUp(…; Code = …)` rendrait la carte d'identité d'un autre site.
- **Parade** : `TLoc` reçoit `SiteID` (ID de la Liste des sites). Le pôle se déduit par `PoleDe(SiteID)` et n'est jamais stocké.
- Au changement de pôle : `If(PoleDe(gCtx.SiteID) <> p; Set(gCtx; Repere("")))`.
- On retire les `Reset(Dropdown_Site_3)` de `Scr_Constat.OnVisible`, qui effacent le site gardé.

**D5. Calque vide confondu avec « tout va bien » (haute).**
- **Parade** : `TCalque := Type({Etat: Text; N: Number; Lu: DateTime})`, avec `Etat` ∈ erreur, vide, prep, ok, et quatre textes distincts :
  - « Aucun extincteur encodé à Nivelles » ;
  - « aucun extincteur enregistré » pour les blocs F, G, H, M, N, P, S, T, V et ZL ;
  - « 0 en défaut sur n » ;
  - « En préparation » pour Entretien, Maintenance et Environnement.
- **Contrôle de somme** : `Sum(colCoupe; Nb) = CountRows(colExt)`. Sinon, l'aside affiche « n extincteurs non placés » (étage `00` non converti, BU vide).

**D6. Navigation vers l'écran déjà ouvert (haute).** Quand on change de métier sur la coupe, `Navigate(Scr_Coupe)` ne relance pas `OnVisible`. L'aside affiche alors l'ancien calque sous le nouveau titre.
- **Parade** : l'événement `cmpMenu.OnMetier` fait `Set(gMetier; m); ChargerCalque(m; gCtx)`. Aucune donnée de calque n'est chargée en `OnVisible`.

**D7. Niveaux non spatiaux (moyenne).** `NA` et `TOUS` donnent un `RangEtage` vide. Le tri les dessine comme un niveau fantôme, ou deux blocs de Jolimont disparaissent sans trace.
- **Parade** : un filtre explicite et la mention « 2 blocs sans étage dessinable ».

**D8. Socle en erreur (haute).** Si les UDT sont désactivées ou si App.Formulas contient une erreur, tout ce qui en dépend devient vide, sans message.
- **Témoin sur la garde** : `Set(gSocleOk; IfError(Repere("CHJ/A/00/004/EXTIN01").BU = "CHJ/A/N00" && RangEtage("N01b") = 1.5; false))`. Tout résultat autre que `true` affiche « Socle NoraH en erreur » et bloque la navigation.
- **Repli sans UDT** : des UDF scalaires `RepSite`, `RepBloc`, `RepEtage` et `RepLocal`, générées par `build.py`.

## 2. Les trois choix les plus risqués pour le temps de chargement

**R1. La garde charge six listes, et son animation dure 2,6 s** (N_Garde : étapes de 700 à 2 600 ms). L'attente vaut donc le maximum entre la liste la plus lente et 2 600 ms. Pourtant, phases, types de documents et disciplines ne servent qu'à Documents.
- **Proposition** : la garde charge trois listes :
  - les pôles (8) ;
  - les sites (108), avec `ShowColumns` limité aux colonnes de la tuile ;
  - les BU (402).
- La carte d'identité fait `LookUp('Liste des sites'; ID = gCtx.SiteID)` à l'ouverture.
- Les trois listes de Documents se chargent dans `OnVisible` de Documents.
- `colExt` se charge dans `Pôle.OnVisible`, pendant les deux clics de l'utilisateur.
- La navigation se fait au plus tard des deux moments : fin du chargement ou 1 200 ms.
- Les trois écrans d'entretien rechargent `Mes_Plateau` (`Scr_Constat:5`) : il faut les faire pointer vers `colBU`.
- **Budget (estimation)** : de la garde à l'écran Pôle, ≤ 2 500 ms en médiane.

**R2. La coupe commune est recalculée dans les `Items`.** `EtagesBloc` croise 402 BU avec 296 extincteurs. Si la galerie ou le SVG dépendent de la sélection ou de `gPal`, tout se recalcule à chaque clic, et chaque SVG modifié rejoue son animation.
- **Proposition** : calculer `colCoupe` une fois par couple (site, métier), au choix du site.
- Le SVG de fond dépend seulement du site, du métier et du thème. La sélection est un calque séparé.
- Le calque Locaux ne compte rien par étage : `CountRows` n'est pas délégable et ferait 117 requêtes à Jolimont.
- **Budget** : recalcul ≤ 300 ms.

**R3. Le cache par site est impossible pour les locaux** : le bloc A seul est déjà tronqué.
- **Proposition** : un cache par étage (clé = préfixe BU), avec le contrôle de fraîcheur de D3.
- **Budgets** : retour sur un étage connu ≤ 400 ms (estimation) ; nouvel étage ≤ 1 500 ms (1 090 ms mesurés).

## 3. Plan de recette (aucune écriture)

Les mesures se font sur l'appli publiée, pas dans l'aperçu Studio :
- l'outil Monitor relève la durée de chaque `getRows` ;
- on fait 5 lancements et on note la médiane et le maximum ;
- un chronomètre `gT0` / `DateDiff(…; TimeUnit.Milliseconds)` s'affiche si `Param("diag") = "1"`.

| Étape | Vérification | Acceptation |
|---|---|---|
| 0 Réglages | Moteur d'analyse et UDT actifs, limite à 2 000 | capture d'écran |
| 1 Socle | Tests T7 1 à 12, `gSocleOk` | `true` |
| 2 Garde | Trois listes ; `?panne=BU`, puis `SITES`, puis `POLES` ; mode hors ligne | ≤ 2 500 ms ; en cas de panne, la liste est nommée et l'écran ne change pas |
| 3 cmpMenu | Coupe CHJ en Incendie, puis Locaux | titre et calque cohérents, ≤ 500 ms |
| 4 Pôle, Site | PO1 › CHJ, puis le fil d'Ariane › PO2 | site effacé ; 0 requête ; ≤ 300 ms |
| 5 Coupe | CHJ : 23 blocs sur 25, Σ = 296, bloc A = 68 ; CHN « aucun encodé » ; bloc G « aucun enregistré » ; `?panne=EXT` | « non chargé », jamais « aucun » |
| 6 Étage | CHJ/A/N00 = 201 ; `Set(gLocLu; DateTime(2026;11;30;0;0;0))` (le local 001.1 a été modifié après) ; `CHJ/A/` | rechargement ; bandeau 2 000 ; ≤ 1 500 ms |
| 7 Recherche | « CHJ/A/N00/003 », puis changement de métier | CHJ gardé, ≤ 1 500 ms |
| 8 Carte d'identité | Les deux CHA | une requête, deux cartes distinctes |

L'écriture de D3 (a) est testée seulement sur une collection `colEssai`. Le test sur la source attend des fiches TEST et l'accord d'Anand.
