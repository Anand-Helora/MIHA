# T10 — Fiabilité et contradicteur

**ECC** : `silent-failure-hunter`. Je cherche les replis qui ont l'air d'un succès. Pour chacun : gravité, parade, test.
Contradicteur : ce qui ralentit ou affiche une information fausse.

**Correction.** Les UDF, y compris celles à effets, et les UDT ne sont plus en préversion ([UDF](https://www.microsoft.com/en-us/power-platform/blog/power-apps/power-apps-user-defined-functions-ga/), [UDT](https://www.microsoft.com/power-platform/blog/2026/05/13/power-fx-user-defined-types-generally-available/)). NoraH étant une appli existante, il faut activer « Types définis par l'utilisateur » dans Paramètres > Mises à jour.

## 1. Défaillances silencieuses

**D1. La garde masque une erreur (critique).** `Scr_Menu:10` ne recharge que si `colSites` est vide. Si les BU échouent, l'écran Pôle affiche « 0 site ».
- **Parade** : une variable par branche, par exemple `IfError(ClearCollect(colBU; …); Set(gErrBU; FirstError.Message))`.
- La garde ne navigue que si toutes les variables sont vides. Sinon : « Chargement impossible : Helora - Business Units », avec un bouton Réessayer.
- Les liens des métiers restent inactifs jusque-là.
- **Panne simulée** : `If(Param("panne") = "BU"; Error({Kind: ErrorKind.Custom; Message: "Panne simulée"}); ClearCollect(…))`.

**D2. Liste tronquée (haute).** `CHJ/A/` s'arrête à 2 000 lignes, sans message.
- **Parade** : `gLimite = 2000`. Après chaque `ClearCollect`, si `CountRows(col) >= gLimite`, bandeau « Liste incomplète : choisissez un étage ».

**D3. Cache périmé (haute).**
- Après une écriture : `Patch(colLocaux; LookUp(colLocaux; ID = r.ID); r)`.
- Au retour sur l'étage : si `First(Sort(Filter('HEL-ISE'; StartsWith(Titre; gLocCle)); Modifié; SortOrder.Descending)).Modifié > gLocLu`, on recharge.
- Cartouche : « lu à 14:32 ».

**D4. Le site reste choisi alors que le pôle change (haute).** Le fil d'Ariane afficherait « PO2 › Jolimont ».
- Les codes ne sont pas uniques : CHA apparaît deux fois dans PO2, CHT dans PO1 et dans PO7. `LookUp(…; Code = …)` ouvrirait la carte d'un autre site.
- **Parade** : `TLoc` reçoit `SiteID`, et le pôle se calcule avec `PoleDe(SiteID)`.
- Au changement de pôle : `If(PoleDe(gCtx.SiteID) <> p; Set(gCtx; Repere("")))`.
- Retirer `Reset(Dropdown_Site_3)` de `Scr_Constat.OnVisible`.

**D5. Calque vide pris pour « tout va bien » (haute).**
- **Parade** : `TCalque := Type({Etat: Text; N: Number; Lu: DateTime})`, avec des textes distincts :
  - « Aucun extincteur encodé à Nivelles » ;
  - « aucun extincteur enregistré », pour les blocs F à ZL ;
  - « 0 en défaut sur n » ;
  - « En préparation ».
- **Contrôle** : si `Sum(colCoupe; Nb) <> CountRows(colExt)`, afficher « n extincteurs non placés ».

**D6. Navigation vers l'écran ouvert (haute).** Changer de métier sur la coupe avec `Navigate(Scr_Coupe)` ne relance pas `OnVisible` : l'ancien calque reste affiché.
- **Parade** : `cmpMenu.OnMetier` exécute `Set(gMetier; m); ChargerCalque(m; gCtx)`.

**D7. Étages NA et TOUS (moyenne).** `RangEtage` est vide : le tri crée un niveau fantôme.
- **Parade** : les filtrer et afficher « 2 blocs sans étage dessinable ».

**D8. Socle en erreur (haute).** Si les UDT sont désactivées, tout devient vide.
- **Témoin sur la garde** : `IfError(Repere("CHJ/A/00/004/EXTIN01").BU = "CHJ/A/N00"; false)`. Tout autre résultat que `true` bloque la navigation avec le message « Socle NoraH en erreur ».
- **Repli** : des UDF scalaires (`RepSite`, `RepEtage`…).

## 2. Les trois choix les plus risqués pour le chargement

**R1. La garde charge six listes et anime pendant 2,6 s.** On attend le plus long des deux.
- **Proposition** : charger seulement les pôles, les sites (avec `ShowColumns`) et les BU.
- Les listes Documents se chargent dans leur `OnVisible`. La carte d'identité se lit au clic, par un `LookUp`.
- `colExt` se charge dans `Pôle.OnVisible`, pendant que l'utilisateur choisit.
- Navigation dès que le chargement est fini, au plus tôt à 1 200 ms.
- `Mes_Plateau` est remplacé par `colBU`.
- **Budget** (estimation) : ≤ 2 500 ms en médiane, de la garde à l'écran Pôle.

**R2. La coupe est recalculée dans `Items`.** Elle croise 402 BU et 296 extincteurs. Si elle dépend de la sélection, elle est recalculée à chaque clic, et le SVG rejoue son animation.
- **Proposition** : calculer `colCoupe` une fois par couple site-métier. La sélection devient un calque séparé.
- Pas de comptage des locaux par étage : `CountRows` n'est pas délégable, il faudrait 117 requêtes.
- **Budget** : ≤ 300 ms.

**R3. Un cache par site est impossible pour les locaux** : le bloc A seul dépasse 2 000 lignes.
- **Proposition** : un cache par étage, avec le contrôle de fraîcheur de D3.
- **Budgets** : un étage déjà vu ≤ 400 ms (estimation) ; un nouvel étage ≤ 1 500 ms (1 090 ms mesurés).

## 3. Recette, sans écriture

Sur l'appli publiée, avec Monitor : 5 lancements, médiane et maximum. Le paramètre `Param("diag")` affiche un chronomètre.

| Étape | Vérification | Acceptation |
|---|---|---|
| 0 Réglages | UDT, limite 2 000 | capture |
| 1 Socle | Tests T7 1 à 12, témoin | `true` |
| 2 Garde | `?panne=BU`, `?panne=SITES`, hors ligne | ≤ 2 500 ms ; liste nommée, pas de navigation |
| 3 Menu | Coupe CHJ, Incendie puis Locaux | calque cohérent, ≤ 500 ms |
| 4 Pôle et site | PO1, CHJ, puis PO2 par le fil d'Ariane | site effacé, ≤ 300 ms |
| 5 Coupe | CHJ : 23 blocs, Σ 296, A = 68 ; CHN ; bloc G ; `?panne=EXT` | « non chargé », jamais « aucun » |
| 6 Étage | CHJ/A/N00 = 201 ; `gLocLu` = 30/11 ; `CHJ/A/` | rechargement ; bandeau ; ≤ 1 500 ms |
| 7 Recherche | « CHJ/A/N00/003 », puis changement de métier | CHJ gardé |
| 8 Carte | Les deux CHA | deux cartes distinctes |

D3 se teste sur `colEssai` ; sur la source, seulement avec l'accord d'Anand.
