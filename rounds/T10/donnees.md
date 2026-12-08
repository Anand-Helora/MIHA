# T10 — Données et délégation SharePoint

**ECC `database-reviewer` transposé.** Tout filtre sur HEL-ISE (57 244 > seuil 5 000) passe par une colonne indexée (Titre, Bloc, Item_ID, Créé, Modifié) avec un opérateur délégable ; jamais de « SELECT * » : `ShowColumns` (= `$select`) dans chaque `ClearCollect`.
Pas de N+1 : une requête par étage, jamais par local ; découpage par préfixe d'étage, plus par tranches d'`Item_ID`.

Sources de délégation : tableau Microsoft « delegable functions for SharePoint » (`StartsWith` non délégable sur sous-champ Choice/Lookup ; ID : `=` seul ; `Sort` non délégable sur type complexe ; `CountRows`, `CountIf`, `Distinct` absents, donc locaux).

## 1. Requêtes par écran (D = déléguée, L = locale)

| Écran / métier | Requête (en-US) | Délégation | Index | Lignes au pire | Tronquée sans prévenir ? |
|---|---|---|---|---|---|
| Garde | `Concurrent(ClearCollect(colPoles, ShowColumns('Liste des pôles', Title, Description)), ClearCollect(colSites, ShowColumns('Liste des sites', Title, 'nom complèt', Pôle, Statut, Catégorie, ville)), ClearCollect(colBU, ShowColumns('Helora - Business Units', Title, Pôle, Site, Bloc, Etage)), ClearCollect(colExt, ShowColumns('Helora - Extincteurs', ID, Titre, BU, Local, Statut, 'Expiré?', 'Type d''extincteur')))` puis `BUt = BU.Value` aplati en local | liste entière | inutile (< 5 000) | 8 · 108 · 402 · 296 | non, mais garde-fou `>= 2000` |
| Pôle (5 métiers) | `CountIf(colSites, Pôle.Value = ThisItem.Title)` | L | — | 108 | non, 0 requête |
| Site | `Filter(colBU, Pôle = gCtx.Pole)` | L | — | 402 | non, 0 requête |
| Coupe, structure | `Filter(colBU, Site = gCtx.Site, Etage <> "NA", Etage <> "TOUS")` | L | — | 117 (CHJ) | non |
| Coupe, carte d'identité | `LookUp('Liste des sites', Title = gCtx.Site)` (colonnes Personne seulement ici) | D, `=` Texte | — | 1 | non |
| Coupe Incendie | `GroupBy(colExt, BUt, Lignes)` + `CountIf(Lignes, Statut.Value = "Nok" Or Statut.Value = "Disparu")` | L | — | 296 | non |
| Coupe Locaux | `ClearCollect(colModif, ShowColumns(Filter('HEL-ISE', StartsWith(Titre, gCtx.Site & "/") And Modifié >= gDepuis), Titre, Modifié))` | D, `StartsWith` Texte + `>=` DateTime | Titre, Modifié | 4 tous sites depuis le 1/12 ; 2 000 après un import | **oui** → « 2 000 et plus » |
| Coupe Entretien, Maintenance, Environnement | aucune (calque non dessiné, en préparation) | — | — | 0 | — |
| Étage, Locaux / Entretien / Heloise | `ClearCollect(colLocaux, ShowColumns(Filter('HEL-ISE', StartsWith(Titre, gCtx.BU & "/")), ID, Titre, 'Nom local', Service, Surface, Modifié))` | D, `StartsWith` Texte | Titre | 201 (CHJ/A/N00, 1 090 ms) ; plus grand étage non relevé | **oui** si > 2 000 |
| Étage Incendie | `Filter(colExt, BUt = gCtx.BU)` | L | — | 19 (CHJ/A/S-3) | non |
| Local | `LookUp('HEL-ISE', Titre = gCtx.Code)` (toutes colonnes) | D, `=` | Titre | 1 | non |
| Objet (extincteur) | `LookUp('Helora - Extincteurs', ID = gCtx.ID)` | D, `=` ID | — | 1 | non |
| Recherche (en-tête) | code complet : `LookUp('HEL-ISE', Titre = Upper(Trim(s)))` ; préfixe : galerie liée `ShowColumns(Filter('HEL-ISE', StartsWith(Titre, s)), ID, Titre, 'Nom local')` ; `Filter(colExt, StartsWith(Titre, s) Or StartsWith(BUt, s))` | D / L | Titre | galerie paginée, pas de plafond | **compteur faux** (voir 4) |
| Heloise | `First(Sort('Heloise - Room Change Request', ID, SortOrder.Descending))` ; `LookUp('Heloise - Room Change Request', Item_ID = n)` | D (`Sort` Nombre, `=`) | Item_ID : non relevé | 1 | non ; effectif de la liste non relevé |
| Documents | `Filter(Filter('Helora - Documents Indice Management', Document.Id = d, Est_le_dernier = true), ID < n)` (au lieu de `ID < n` dans le même filtre, Scr_Doc_Mngt:1678) | D puis L | — | indices d'un document | non après correctif |
| Documents | `GalDocs` : champs projetés `'BU: Site'.Value = varSite`… | à vérifier (avertissement Studio) | — | effectif non relevé | à vérifier |

Référentiels Documents (phases, types, disciplines) : `ClearCollect` avec `ShowColumns` à la première ouverture de Documents, ou dans la garde si le Monitor la garde ≤ 2 000 ms.

## 2. Chiffres de la coupe sans tout charger

- **Extincteurs par étage et bloc** : local sur `colExt`, 0 requête. Tests : défaut CHJ = 172, bloc A = 35, CHJ/A/N00 = 4 (Nok) dont 2 expirés.
- **Locaux modifiés récemment** : 1 requête déléguée (`colModif`), puis `CountIf(colModif, StartsWith(Titre, ThisItem.Title & "/"))` par étage.
- **Nombre de locaux d'un étage** : `CountRows` n'est pas délégable. Faisable une fois l'étage choisi (`CountRows(colLocaux)`, 1 090 ms). Pour toute la coupe, il faudrait 117 requêtes, soit environ 128 s (estimation : 117 × 1 090 ms) : exclu.
- **Question Q1 pour Anand** : ajouter une colonne Nombre `NbLocaux` dans Helora - Business Units, remplie chaque nuit par un flux. Gain : les effectifs arrivent avec `colBU`, sans aucune requête de plus ; contrepartie, un jour de décalage.
- **Q2** : relever, dans les paramètres de chaque liste, l'effectif et les index de Heloise, Document Management System, Indice Management et PRISME (lecture seule). Une liste de plus de 5 000 éléments sans index sur `Item_ID` doit recevoir cet index (avec son accord).
- **Q3** : `Distinct(alldata, Service)` (Scr_modification:693) exige tout HEL-ISE. Remplacement : `Distinct(colLocaux, Service)` (services de l'étage) plus une saisie libre. Accord d'Anand demandé.

## 3. Colonnes et champs coûteux

- Colonnes : celles des `ShowColumns` ci-dessus. Critère : au Monitor, chaque `GetItems` porte `$select`.
- **Extincteurs.BU (Lookup)** : `StartsWith(BU.Value, …)` n'est pas délégable (Scr_SIPP_Extincteur:374 et :973, Scr_Recherche:391). Remplacer par `colExt` ou `BU.Value = x`.
- **HEL-ISE BU (field_11), non indexé** : `Filter('HEL-ISE', BU = …)` (Scr_ISE:354) risque l'erreur de seuil de 5 000 (à confirmer au Monitor). Remplacer par `StartsWith(Titre, BU & "/")`.
- **Liste des sites** : `Pôle` (Lookup) se filtre en local. Les 4 colonnes Personne vues dans Screen1 (Sécurité, Maintenance, BIM, Prévention) sont absentes de `colSites` et lues par le seul `LookUp` de la carte.
- **Choice** (Statut, Type) : `=` est délégable, `Sort` ne l'est pas. Les types de « type de local », amiante et degré de protection ne sont pas relevés : ils ne se chargent qu'au local.
- `IsBlank(col)` ne se délègue pas : écrire `col = Blank()`.

## 4. Troncatures silencieuses et parades

| # | Cas | Parade | Critère |
|---|---|---|---|
| T1 | `alldata` : 35 tranches `Item_ID`, 57 244 lignes (environ 256 s en estimation : 35 × 7,3 s) ; tout `Item_ID` > 70 000 est ignoré sans message | supprimer ; Heloise lit `colLocaux` | 0 `alldata` dans l'appli |
| T2 | Indices : `ID < n` rend toute la requête locale. Au-delà de 2 000 indices, d'anciens indices gardent `Est_le_dernier = true`. | double `Filter` (§ 1) | 0 avertissement sur Scr_Doc_Mngt |
| T3 | `colLocaux` ou `colModif` à 2 000 | `Plafond = 2000;` et `Tronquee(n: Number): Boolean = n >= Plafond;` (UDF pure ; repli : formule en ligne) ; bandeau « Liste tronquée à 2 000 lignes : choisissez un étage » | `StartsWith(Titre, "CHJ/A/")` affiche le bandeau |
| T4 | `CountRows(rch_galLocaux.AllItems)` (Scr_Recherche:229) ne compte que les pages chargées | afficher « résultats chargés : n, précisez le code » | « CHJ » ne donne jamais un total exact affiché |
| T5 | Limite de lignes de l'appli | vérifier 2 000 dans Paramètres | `CountRows(colBU) = 402`, `colSites` = 108, `colExt` = 296, `colPoles` = 8 |

**Budgets** (estimations à mesurer au Monitor) : garde ≤ 2 000 ms ; Pôle, Site et coupe Incendie : 0 requête ; coupe Locaux : 1 requête ; étage : 1 requête ≤ 1 090 ms. Vérificateur : 0 avertissement de délégation sur les nouveaux écrans. `Concurrent` et `ShowColumns` sont disponibles en version générale ; une UDF à effets (`ChargerReferentiels(): Void`) est en préversion, repli : code en ligne dans la garde.
