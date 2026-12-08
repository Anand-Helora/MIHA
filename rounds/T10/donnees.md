# T10 — Données et délégation SharePoint

**ECC `database-reviewer`** : tout filtre sur HEL-ISE (57 244 > seuil 5 000) passe par une colonne indexée et un opérateur délégable ; `ShowColumns` (`$select`) dans chaque `ClearCollect`.
Pas de N+1 : une requête par étage, jamais par local ; préfixe d'étage plutôt que tranches d'`Item_ID`.

Règles Microsoft : `StartsWith` et `Sort` non délégables sur Choice ou Lookup ; ID : `=` seul ; `CountRows`, `CountIf`, `Distinct`, `IsBlank(col)` locaux.

## 1. Requêtes (D = déléguée, L = locale)

| Écran | Requête (en-US) | Délégation, index | Au pire | Tronquée en silence ? |
|---|---|---|---|---|
| Garde | `Concurrent(ClearCollect(colPoles, ShowColumns('Liste des pôles', Title, Description)), ClearCollect(colSites, ShowColumns('Liste des sites', Title, 'nom complèt', Pôle, Statut, ville)), ClearCollect(colBU, ShowColumns('Helora - Business Units', Title, Pôle, Site, Bloc, Etage)), ClearCollect(colExt, ShowColumns('Helora - Extincteurs', ID, Titre, BU, Local, Statut, 'Expiré?')))`, puis `BUt = BU.Value` | liste entière | 8 · 108 · 402 · 296 | non |
| Pôle, Site | `CountIf(colSites, Pôle.Value = ThisItem.Title)` ; `Filter(colBU, Pôle = gCtx.Pole)` | L | 108 · 402 | non |
| Coupe, tous métiers | `Filter(colBU, Site = gCtx.Site, Etage <> "NA", Etage <> "TOUS")` | L | 117 (CHJ) | non |
| Carte d'identité | `LookUp('Liste des sites', Title = gCtx.Site)` | D, `=` Texte | 1 | non |
| Coupe Incendie | `GroupBy(colExt, BUt, Lignes)` puis `CountIf(Lignes, Statut.Value = "Nok" Or Statut.Value = "Disparu")` | L | 296 | non |
| Coupe Locaux | `ClearCollect(colModif, ShowColumns(Filter('HEL-ISE', StartsWith(Titre, gCtx.Site & "/") And Modifié >= gDepuis), Titre, Modifié))` | D, Titre et Modifié | 4 (tous sites, depuis le 1/12) ; 2 000 après import | **oui** |
| Coupe, autres métiers | aucune (calque non dessiné) | | 0 | |
| Étage (Locaux, Entretien, Heloise) | `ClearCollect(colLocaux, ShowColumns(Filter('HEL-ISE', StartsWith(Titre, gCtx.BU & "/")), ID, Titre, 'Nom local', Service, Surface))` | D, Titre | 201 (CHJ/A/N00, 1 090 ms) ; maximum non relevé | **oui** > 2 000 |
| Étage Incendie | `Filter(colExt, BUt = gCtx.BU)` | L | 19 (CHJ/A/S-3) | non |
| Local, extincteur | `LookUp('HEL-ISE', Titre = gCtx.Code)` ; `LookUp('Helora - Extincteurs', ID = gCtx.ID)` | D, Titre / ID | 1 | non |
| Recherche | `LookUp('HEL-ISE', Titre = Upper(Trim(s)))` ; galerie `Filter('HEL-ISE', StartsWith(Titre, s))` ; `Filter(colExt, StartsWith(Titre, s) Or StartsWith(BUt, s))` | D, Titre / L | paginée | **compteur** (T4) |
| Heloise | `First(Sort('Heloise - Room Change Request', ID, SortOrder.Descending))` ; `LookUp(…, Item_ID = n)` | D ; index non relevé | 1 | non |
| Documents (indices) | `Filter(Filter('Helora - Documents Indice Management', Document.Id = d, Est_le_dernier = true), ID < n)` | D puis L | 1 document | non |
| Documents (liste) | `GalDocs` : `'BU: Site'.Value = varSite` (champ projeté) | à vérifier | non relevé | à vérifier |

Phases, types, disciplines : à l'ouverture de Documents, ou dans la garde si elle tient en 2 000 ms.

## 2. Chiffres de la coupe

- **Extincteurs en défaut** par étage et bloc : local sur `colExt`, 0 requête. Tests : CHJ 172, bloc A 35, CHJ/A/N00 4.
- **Locaux modifiés** : `colModif`, puis `CountIf(colModif, StartsWith(Titre, ThisItem.Title & "/"))` par étage.
- **Locaux d'un étage** : `CountRows(colLocaux)` une fois l'étage choisi. Pour toute la coupe de CHJ : 117 requêtes, environ 128 s (estimation : 117 × 1 090 ms).
- **Q1 (Anand)** : colonne Nombre `NbLocaux` dans Business Units, remplie chaque nuit par un flux. Gain : effectifs de toute la coupe sans requête de plus ; un jour de décalage.
- **Q2** : relever effectif et index de Heloise, Document Management System, Indice Management et PRISME (lecture seule). Au-delà de 5 000 éléments, la colonne filtrée doit être indexée.
- **Q3** : `Distinct(alldata, Service)` (Scr_modification:693) exige tout HEL-ISE ; proposer `Distinct(colLocaux, Service)` et saisie libre.

## 3. Colonnes et champs coûteux

- Colonnes : celles des `ShowColumns` ; type, amiante, degré de protection (types non relevés) : `LookUp` du local seulement.
- **Extincteurs.BU (Lookup)** : `StartsWith(BU.Value, …)` non délégable (Scr_SIPP_Extincteur:374 et 973, Scr_Recherche:391) ; remplacer par `colExt` ou `BU.Value = x`.
- **HEL-ISE BU (field_11), non indexé** : `Filter('HEL-ISE', BU = …)` (Scr_ISE:354) risque l'erreur de seuil (à confirmer) ; remplacer par `StartsWith(Titre, …)`.
- **Liste des sites** : colonnes Personne (Sécurité, Maintenance, BIM, Prévention) lues par la seule carte ; `Pôle` (Lookup) filtré en local.

## 4. Troncatures silencieuses

| # | Cas | Parade | Critère |
|---|---|---|---|
| T1 | `alldata` : 35 tranches d'`Item_ID`, environ 256 s (estimation : 35 × 7,3 s) ; `Item_ID` > 70 000 ignoré | supprimer ; Heloise lit `colLocaux` | 0 `alldata` |
| T2 | Indices : `ID < n` bloque la délégation ; au-delà de 2 000 lignes, d'anciens indices restent « derniers » | `Document.Id` et `Est_le_dernier` côté serveur, `ID < n` en local | Monitor : filtre `Document` dans la requête |
| T3 | `colLocaux` ou `colModif` atteint 2 000 | UDF pure `Tronquee(n: Number): Boolean = n >= 2000;` ; bandeau « Liste tronquée : choisissez un étage » ; `colModif` : « 2 000 et plus » | « CHJ/A/ » affiche le bandeau |
| T4 | `CountRows(rch_galLocaux.AllItems)` (Scr_Recherche:229) compte les pages chargées | « n chargés, précisez » | aucun faux total |
| T5 | Limite de lignes de l'appli | 2 000 dans Paramètres | effectifs 402, 108, 296, 8 |

**Budgets** (estimations, à vérifier au Monitor) : garde ≤ 2 000 ms ; Pôle, Site, coupe Incendie : 0 requête ; coupe Locaux : 1 ; étage : 1, ≤ 1 090 ms. UDF à effets `ChargerReferentiels(): Void` en préversion ; repli : code en ligne.
