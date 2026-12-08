# T10 — Siège performance

## ECC appliqué
`performance-optimizer` : budget par moment, requêtes parallèles, colonnes utiles seules, cache, aucune requête par ligne.
Mesure avant et après au Moniteur ; *est.* = estimation à vérifier.

## 1. Budgets (appli publiée, médiane de 5 essais)

| Moment | Données | Source | Budget |
|---|---|---|---|
| Garde → pôle | vague 1 : `colPoles`, `colSites`, `colBU`, `colExt` | 4 requêtes en `Concurrent` | ≤ 2 500 ms (*est.* : BU ≈ 1 s, par analogie avec 201 lignes en 1 090 ms) |
| pendant le choix du pôle | vague 2 : phases, types de documents, disciplines | 3 requêtes en `Concurrent` | finie ≤ 3 000 ms |
| Choix du pôle | effectifs des sites | formules nommées | 0 requête, ≤ 300 ms |
| Choix du site | silhouettes, `colBU` | collection | 0 requête, ≤ 400 ms |
| Coupe | `Filter(colBU, Site = s)`, `ExtParEtage`, `LookUp(colSites…)` | collections | 0 requête, ≤ 500 ms |
| Étage, Locaux | `StartsWith(Titre, e & "/")`, 7 colonnes | 1 requête déléguée | ≤ 1 200 ms (mesuré : 1 090 ms, toutes colonnes) ; ensuite ≤ 150 ms (cache) |
| Étage, Incendie | `Filter(colExt, BU = e)` | collection | 0 requête, ≤ 300 ms |
| Autre métier, même site | `gCtx` conservé | — | 0 requête, ≤ 500 ms |
| Recherche par code | étage du local, puis sélection ; extincteurs dans `colExt` | 1 requête | ≤ 1 500 ms |

Pas d'effectif de locaux par étage sur la coupe : il faudrait 117 requêtes pour Jolimont.

## 2. Techniques
**T1. Démarrage** : `App.StartScreen = Scr_Garde`, `App.OnStart` vide. Dans `Scr_Garde.OnVisible` :
```
Set(gT, Now());
Concurrent(
  ClearCollect(colPoles, ShowColumns('Liste des pôles', Title, Description)),
  ClearCollect(colBU, ShowColumns('Helora - Business Units', Title, Site, Bloc, Etage)),
  ClearCollect(colSites, ShowColumns('Liste des sites', …)),
  ClearCollect(colExt, ForAll('Helora - Extincteurs', {ID: ID, Titre: Title, BU: BU.Value, Local: Local, Statut: Statut.Value})));
Trace("T10", TraceSeverity.Information, {moment: "garde", ms: DateDiff(gT, Now(), TimeUnit.Milliseconds)});
Navigate(Scr_Pole, ScreenTransition.Fade);
Concurrent(ClearCollect(colPhase, …), ClearCollect(colTypeDocs, …), ClearCollect(colDiscAndTechniques, …))
```
Test : `colPhase` rempli 3 s après l'arrivée sur le pôle. Barre : `(If(IsEmpty(colPoles), 0, 1) + …) / 4`. Vague 2 hors garde : **à valider par Anand**.

**T2. Formules nommées** (calculées à la première lecture, puis quand `colExt` change)
- `ExtParEtage = AddColumns(GroupBy(colExt, BU, L), Nb, CountRows(L), NbDefaut, CountIf(L, Statut in ["Nok", "Disparu"]))` sert à toutes les coupes.
- Jamais sur une liste SharePoint : chaque lecture relancerait une requête.

**T3. Colonnes** : « Sélection explicite des colonnes » activée, plus `ShowColumns` dans chaque `ClearCollect`, car la sélection automatique peut oublier une colonne lue sur un autre écran.

**T4. Un étage à la fois, gardé en cache**
```
If(IsEmpty(Filter(colLocaux, CleEtage = e)),
  If(CountRows(colLocaux) > 3000, Clear(colLocaux));
  Collect(colLocaux, AddColumns(ShowColumns(Filter('HEL-ISE', StartsWith(Titre, e & "/")), Titre, Numéro, 'Nom local', Service, 'Nom du Département', Surface, ID), CleEtage, e)))
```
Actualiser = `RemoveIf` puis rechargement. Données périmées peu probables : 4 modifications dans HEL-ISE depuis le 1er décembre.

**T5. Changer de métier** : une seule coupe pour les 5 métiers, aside `Visible = gMetier = "…"`, aucun `Reset` du lieu dans `OnVisible` (aujourd'hui, `Scr_ISE` et `Scr_SIPP_Extincteur` perdent le site).

**T6. SaveData/LoadData** : possibles dans le navigateur (1 Mo, en clair, pas dans Studio). Seulement pour `colBU`, et seulement si T1 dépasse 2 500 ms ; jamais pour `colSites` (contacts).

**T7. 2 000 lignes** : aucun `Distinct`, `CountRows` ni `GroupBy` sur une liste SharePoint. À 2 000 lignes, la collection affiche « liste tronquée ».

**T8. Contrôles** : 80 au plus par écran, 60 pour la coupe, 8 par modèle de galerie. Aucune `LookUp` vers SharePoint dans une galerie : la jointure se fait avant, en mémoire.

**T9. SVG** : icône ≤ 1 ko, dalle ≤ 3 ko, silhouette ≤ 8 ko (`Len(SilhouetteSvg("CHJ", …)) <= 8000`), 12 SVG animés au plus par écran.

**UDF et UDT** : les UDF pures marchent déjà (`IcoSvg`). Les UDF à effets et les UDT étaient expérimentales en janvier 2025 : statut à vérifier. Repli : code en ligne (`build.py`).

## 3. Ce qui coûte aujourd'hui

| Contrôle | Coût | Correction, gain |
|---|---|---|
| `SCR_chargement_Data_Base.OnVisible` | 35 tranches chargent les 57 244 locaux (`alldata`). *est.* 29 × 7,3 s ≈ **3,5 min** | supprimer ; `Scr_modification` passe à `colBU` + T4 : ≤ 1,2 s |
| `Scr_ISE` `G_room.Items` | `BU = …` : colonne non indexée, 57 244 lignes (seuil SharePoint : 5 000) | T4 sur `Titre`, déjà indexé : aucun index à demander |
| `Scr_ISE` `G_room.Default`, `Gallery4` | `LookUp('HEL-ISE')` ; `Distinct('HEL-Element')` non délégable | `colLocaux`, `colDiscAndTechniques` : 2 requêtes de moins |
| `Scr_SIPP_Extincteur` `G_extincteurs`, `galleryExtincteursParStatut` | même requête deux fois par étage | `colExt` : 0 requête |
| `Scr_Entretien_constat`, `_Encodage`, `Scr_Constat` (`OnVisible`) | rechargent `Mes_Plateau` (402 lignes) à chaque ouverture | `colBU` : 0 requête (*est.* 1 s gagnée) |
| `Scr_Recherche` `rch_galExt` | relit les 296 extincteurs | `colExt` : de 2 requêtes à 1 |
| `Scr_ISE` 142, `Scr_Doc_Mngt` 140, `Scr_SIPP_Extincteur` 109 | trop de contrôles | 80 au plus |

## 4. Protocole de mesure
- **Chrono** : `Set(gT, Now())` dans le `OnSelect` ; en fin de chargement, `Trace("T10", …, {moment, ms: DateDiff(gT, Now(), TimeUnit.Milliseconds), lignes})` et `Collect(colChrono, …)` (panneau `gDebug`).
- **Moniteur** (appli publiée via make.powerapps.com) : nombre de `getRows`, durée, taille des réponses.
- **Conditions** : Edge, PC Helora, 5 essais à froid (InPrivate) et 5 à chaud.
- **Acceptation** : médiane ≤ budget ; maximum ≤ 1,5 × budget ; requêtes en même nombre qu'au §1 ; 0 avertissement de délégation ; aucune collection à 2 000 lignes.
