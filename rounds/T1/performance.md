# T1 — Siège performance

## 1. Constat

- **HEL-ISE chargée en entier** — `SCR_chargement Data Base.OnVisible` : `ClearCollect(alldata, Filter('HEL-ISE',Item_ID <= 2000), …)`, 35 tranches jusqu'à 70 000 : 35 requêtes séquentielles pour ~20 000 lignes, tronquées si la limite de lignes ≠ 2 000, rejouées à chaque cycle Scr_Loading → chargement. Seul consommateur : `Scr_modification`.
- **N+1 ×16 dans les imports** — `Scr_Import > G_import > T_Pole…T_Amiante` : `First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).<colonne>` ; idem `Scr_Creation_Bulk > G_import_1`. 18 lignes visibles × 16 = jusqu'à 288 requêtes.
- **Numérotation par téléchargement** — `Scr_Loading.OnVisible`, `Scr_Preview.OnVisible` : `CountRows(AddColumns('Heloise - Room Change Request',Vrai,true))+1`, non délégable (plafond 500/2 000 → doublons d'ID au-delà), **répété par ligne** dans `ForAll(G_2edit.AllItems, Patch('Heloise - Room Change Request Details', …))`; deux `ForAll` font `Patch('HEL-ISE', First(Filter(…)), …)`.
- **Consultation non délégable / N+1** — `Scr_ISE > Gallery4.Items = Distinct('HEL-Element', Discipline)` + `Subtitle4.Text = CountRows(Filter('HEL-Element', …))` par ligne ; `Scr_SIPP_Extincteur > G_extincteurs` et `galleryExtincteursParStatut` relancent le même `Filter('Helora - Extincteurs', StartsWith(BU.Value, …))` (non délégable sur `.Value`) ; `Scr_Doc_Mngt > GalDocs > Title19.Text` : `LookUp('Liste des sites', …)` par ligne ; `Scr_Prisme > Gallery1` : `'Est un dossier'=false` à vérifier.
- **Démarrage séquentiel, référentiels rechargés** — `Ecran de Démarrage.OnVisible` : 6 `ClearCollect` en série, rejoués à chaque retour ; puis `ClearCollect(Mes_Plateau, Helora_BU)` (= colBU) dans 3 `OnVisible`, `Types_de_doc` (= colTypeDocs) ; `Scr_Entretien_constat > Dropdown_Pole_1` et `Scr_Home > G_POLE, G_Site, Gallery6` interrogent SharePoint au lieu de colPôles/colSites.
- **Calcul local inutile et faux** — `Scr_Doc_Mngt.OnVisible` reconstruit `col_AllIndicesPossibles` (`Sequence(702)` × 3 `LookUp`) à chaque visite ; `Int(Value/26)` donne « BZ » au rang 52 au lieu de « AZ ».
- **Poids** — 1 179 contrôles (Scr_ISE 135, Scr_Doc_Mngt 133) ; Screen1/Screen2 hors navigation ; images `data:` ≤ 4,5 ko/écran.

## 2. Propositions

**[P1] Supprimer `alldata`** — P1, M. `Scr_modification` : `G_Bloc_2.Items = Distinct(Filter(colBU, Site = MonSite), Bloc)` ; `G_Etage.Items` idem avec `Bloc = G_Bloc_2.Selected.Value` ; `G_Local.Items = Filter('HEL-ISE', Site = MonSite, Bloc = G_Bloc_2.Selected.Value, Etage = G_Etage.Selected.Value)` ; `CB_Local`/`CB_Service.Items = Distinct(G_Local.AllItems, …)`. *Critère* (Moniteur) : 0 appel HEL-ISE avant le choix d'étage, 1 ensuite. *Risque* : services suggérés limités à l'étage.

**[P2] Une requête par ligne importée** — P1, S. `G_import.Items = AddColumns(T_Import_PwApps As imp, ISE, LookUp('HEL-ISE', StartsWith(Titre, imp.Titre)))`, puis `T_Pole.Text = ThisItem.ISE.Pôle` (×16) ; idem `G_import_1`. *Critère* : appels HEL-ISE ≤ nombre de lignes. *Risque* : faible.

**[P3] Numérotation délégable, écriture groupée** — P1, M. `Set(gblNum, Coalesce(First(Sort('Heloise - Room Change Request', ID, SortOrder.Descending)).ID, 0) + 1)` une fois, `Text(gblNum, "0000")` partout. Les deux `ForAll` HEL-ISE → `With({vLocal: …, vService: …, vProjet: …}, Patch('HEL-ISE', ShowColumns(data2edit, ID), ForAll(data2edit, {'Nom local': vLocal, Service: vService, Projet: vProjet})))`. *Critère* : 0 lecture complète de Room Change Request ; N locaux → ≤ N+3 appels. *Risque* : saut de numéro, jamais de doublon.

**[P4] Démarrage parallèle, référentiel unique** — P2, S. `If(IsEmpty(colSites), Concurrent(ClearCollect(colPôles,'Liste des pôles'), ClearCollect(colSites,'Liste des sites'), …6 listes))`. Supprimer `Mes_Plateau`, `Types_de_doc` ; `Dropdown_Pole_1`, `Scr_Home`, `Title19` lisent les collections ; `Gallery6.Items = Table(G_Site.Selected)`. *Critère* : 6 appels simultanés au démarrage, 0 ensuite. *Risque* : `CountRows(colBU)` < limite de lignes.

**[P5] Galeries de consultation délégables** — P2, S. `Gallery4.Items = AddColumns(GroupBy(Filter('HEL-Element', StartsWith('Numéro du local GMAO', G_room.Selected.Titre)), Discipline, Elts), Nb, CountRows(Elts))`, `Subtitle4.Text = ThisItem.Nb & " éléments"`. SIPP : `ClearCollect(colExt, Filter('Helora - Extincteurs', BU.Value = varSite & "/" & varBloc & "/" & varEtage))` au choix d'étage, deux galeries sur `colExt`. Prisme : `Filter(Filter(PRISME, <4 prédicats>), 'Est un dossier' = false)`. *Critère* : 0 triangle de délégation. *Risque* : disciplines vides masquées.

**[P6] Calcul local, budget V3** — P3, S. App.Formulas : `IndiceLettre(n: Number): Text = If(n <= 26; Char(64 + n); Char(64 + Int((n - 1) / 26)) & Char(65 + Mod(n - 1; 26)));;`, `ctx_NextIndice: IndiceLettre(Coalesce(ctx_LastUsedIndex, 0) + 1)`. Supprimer Screen1/2/4. Budget : ≤ 80 contrôles/écran, SVG ≤ 3 ko, un `Timer` par écran. *Critère* : `IndiceLettre(52) = "AZ"`, `IndiceLettre(702) = "ZZ"`. *Risque* : « BZ » déjà émis.

## 3. Questions pour Anand

1. Aucun `Navigate` ne mène depuis Ecran de Démarrage au circuit Scr_Home → … → SCR_chargement ni à Scr_Creation_Bulk : encore utilisé ? Sinon P1/P3 = archivage.
2. Accord pour indexer HEL-ISE (Site, BU, Titre), Extincteurs (BU), HEL-Element (n° local GMAO), et quelle limite de lignes (500/2 000) ? Sans index, filtrer au-delà de 5 000 éléments échoue.

## 4. Contestation anticipée

Je contesterai les boutons SVG pilotés par variable globale ou `Timer` par tuile : chaque changement de chaîne relance toutes les animations ; préférer SVG statiques par UDF et `HoverFill`.
