# T25 — Expert SharePoint (SP) — tour 1 : constats

Profils lus et adaptés : `database-reviewer` (requêtes, index, types, intégrité, concurrence) et `security-reviewer`
(droits, écritures, journalisation, traçabilité) appliqués à SharePoint + Power Apps.

Périmètre : `rounds/T25/app/` (App.Formulas.en.pfx et .fr.pfx, 21 écrans) contre `rounds/T25/data/colonnes_sources.txt`,
`listes_masterplan.txt`, `STUDIO_VERIFICATEUR.md`. Lecture seule ; aucun accès SharePoint ni navigateur.

Outils (tous dans `rounds/T25/SP/`, Python, relançables) :
- `fx.py` : chargement des formules avec numéros de ligne, découpe en jetons Power Fx, appels et arguments.
- `inventaire.py` → `inventaire.txt` : chaque référence à une source (fonction englobante, fichier:ligne).
- `appels_sources.py` → `appels_sources.txt` : texte complet de chaque appel dont une liste est l'argument.
- `noms_colonnes.py`, `portee.py`, `types_colonnes.py` : noms de colonnes, portée des enregistrements, Choice/Lookup.
- `ecritures.py` → `ecritures.txt` : toutes les écritures vers SharePoint et la propriété qui les porte.
- `controle_sp.py [dossier]` : **critères d'acceptation** de chaque constat (OK / KO / INFO). État actuel : KO sur SP-1 à SP-7.
- `essai_correctifs.py` : applique les correctifs proposés à une **copie** (`SP/essai_app/`) et relance `controle_sp.py`
  et `tools/verif_studio.py` : SP-1 à SP-7 OK, parenthèses équilibrées dans toutes les formules, verif_studio OK.
  C'est une simulation sur le YAML produit ; le correctif réel est à faire dans les générateurs indiqués.
- Note de méthode : une lecture de `tools/miha_t12.py` par `import` (10 h 44) a pu réécrire le cache Python
  `tools/__pycache__/` (miha_t12, miha, build, design `.pyc`) ; aucun fichier source, ni v10/, ni F1/ n'a été modifié.
  Les scripts ci-dessus n'importent plus les générateurs (copie conforme de `idx_maj` dans essai_correctifs.py).

Règles de délégation utilisées : documentation Microsoft « Power Apps delegable functions and operations for SharePoint »
(https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-sharepoint-online) : `=` délégable
sur texte, nombre, Choice et recherche (par sous-champ `.Value`, `.Id`), StartsWith sur texte, And/Or ; Not non délégable ;
ID seulement avec `=` ; `<>` non délégable sur texte. Limite de lignes de l'appli : 2 000 (rounds/T21/CONSIGNE.md:142).

---

## [SP-1] « vide » sur Extraction ou Pulsion écrit « Non » dans HEL-ISE — **bloquant** (deux champs)
- **Preuve** : la bascule de la fiche passe Oui → Non → vide (loc_imgBascule.OnSelect, Scr_Local.yaml:573 :
  `Patch(colFiche, ThisItem, {e: Switch(ThisItem.e, "Oui", "Non", "Non", "", "Oui")})`) pour tous les champs `typ: "ouinon"`,
  dont `extr` et `puls` (Scr_Local.yaml:6). Ces colonnes sont **Boolean** dans HEL-ISE (colonnes_sources.txt : Extraction,
  Pulsion). Écriture (Scr_Relire.yaml:338, rel_btnEcrire.OnSelect) :
  `Extraction: With({d: LookUp(colDiff, k = "extr")}, If(IsBlank(d), frais.Extraction, d.Apres = "Oui"))` (idem Pulsion).
  Avec `d.Apres = ""`, l'expression vaut **false** : HEL-ISE reçoit « Non », alors que la relecture annonce « le champ sera
  vidé » (colDiff.note, loc_btnAction.OnSelect, Scr_Local.yaml:168) et que le journal écrit « Oui → vide ».
- **Cause** : `rounds/T13/A/a_t13.py:148`, `patch_fx()`, entrée `'bool': 'd.Apres = "Oui"'`.
- **Correctif à la source** : a_t13.py:148 → `'bool': 'If(IsBlank(d.Apres), Blank(), d.Apres = "Oui")'`. Aligner aussi
  `tools/miha_t12.py:953-954` (`patch_fx`, branche `typ == 'bool'`, hors chaîne actuelle). Repli si SharePoint refusait le
  vide sur un Oui/Non (non vérifié) : donner aux deux champs booléens une bascule Oui/Non sans état vide (a_t13, `RUBRIQUES`,
  type distinct pour `src == 'bool'`) — changement visible, à faire valider par Anand.
- **Effet visible** : aucun en usage courant ; après correction, choisir « vide » laisse la case vide au lieu de « Non ».
- **Critère d'acceptation** : `python3 rounds/T25/SP/controle_sp.py <dossier généré>` → SP-1 OK. Dans Studio, sur une fiche
  test de CHJ/A/N00 et **avec l'accord d'Anand** (écriture dans HEL-ISE) : Extraction Oui → vide → Écrire ; la fiche relue
  montre une case vide et le journal « Oui → vide ».
- **Risque de régression** : faible ; le type reste booléen (Blank() est un booléen vide).

## [SP-2] Journal des locaux : lignes en attente effacées, réécriture en bloc (doublons) — **majeur**
- **Preuve** : Scr_Relire.yaml:338 (rel_btnEcrire.OnSelect) : fiche `ClearCollect(colJournalAttente, ForAll(colDiff, …))`,
  influences `Clear(colResI); Clear(colJournalAttente); …`, puis dans les deux cas
  `IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); true, false)`.
  « Réécrire le journal » : loc_lblRejouer.OnSelect (Scr_Local.yaml:348) et inf_lblRejouer.OnSelect (Scr_Influences.yaml:138)
  renvoient toute la collection. uti_btnGo.OnSelect (Scr_Utilisation.yaml:567) écrit ses lignes par
  `Collect('MIHA - Journal des locaux', Filter(Table(…), Avant <> Apres))` et, en cas d'échec, ne garde rien (note « écrit,
  trace incomplète »). loc_btnAction.DisplayMode (Scr_Local.yaml:174) ne vérifie que le droit sur HEL-ISE.
- **Cause** : (1) après un échec du journal, la modification suivante (autre local, influences) efface les lignes en
  attente : HEL-ISE modifié **sans trace**. (2) `Collect(liste, table)` crée les lignes une par une ; un échec partiel laisse
  toute la collection, « Réécrire » recrée les lignes déjà écrites (**doublons**). Le module Projets fait déjà ligne par
  ligne avec reprise (pmj_btnRejouer.OnSelect, Scr_ProjMaj.yaml:1548) et vérifie le droit de création du journal
  (`gProjDroit`, App.Formulas.en.pfx:475).
- **Correctif à la source** :
  1. `rounds/T13/A/a_t13.py`, liste `FORMULES_T13` : ajouter l'UDF `JournalLocauxEcrire(): Void` (texte exact :
     `SP/essai_correctifs.py`, constante `UDF_J`) : `With({att: colJournalAttente}, With({res: ForAll(att As j, {…, Ok:
     IfError(Patch('MIHA - Journal des locaux', Defaults(…), {Title, LocalID, Site, Champ, Avant, Apres, Motif, Origine, Lot,
     Demande, Projet}); true, false)})}, ClearCollect(colJournalAttente, ForAll(Filter(res, !Ok) As j, {…}))))`.
  2. a_t13.py:504 `ClearCollect(colJournalAttente, ForAll(colDiff` → `Collect(colJournalAttente, ForAll(colDiff` ;
     a_t13.py:517 retirer `Clear(colJournalAttente); ` ; a_t13.py:506 et :525
     `IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); true, false)` → `JournalLocauxEcrire()`.
  3. a_t13.py:346 (Scr_Local) et :441 (Scr_Influences), « Réécrire le journal » :
     `JournalLocauxEcrire(); If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, "Journal écrit."); …,
     Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))`. Garder telle quelle la
     sous-chaîne `Clear(colJournalAttente); Set(gMsg, "Journal écrit.")` : `rounds/T14/F/optim.py:237` et
     `rounds/T15/F/t15.py:246` la modifient par `rep()`, qui exige un nombre exact d'occurrences.
  4. `tools/miha_t12.py:1235-1240` (`scr_utilisation`, formule `ecrire`) : `Collect('MIHA - Journal des locaux', Filter(Table(…),
     Avant <> Apres))` → `Collect(colJournalAttente, Filter(Table(…), Avant <> Apres))`, et `JournalLocauxEcrire()` une fois
     après le ForAll, avant `UpdateContext({locFait: true, …})` ; le littéral `Lot: lot, Demande: num}` reste à 2 occurrences
     (`rounds/T16/F/t16.py:290`).
  5. À décider par Anand (changement visible) : griser « Modifier » sans droit de création sur « MIHA - Journal des locaux »,
     comme le module Projets ; et, côté SharePoint, proposer (sans le faire) des droits « ajout seulement » sur ce journal :
     aucun équivalent de `gProjJournalLibre` n'avertit ici si les utilisateurs peuvent modifier ou supprimer des lignes.
- **Effet visible** : aucun si tout s'écrit. En cas d'échec : « Journal toujours non écrit : n ligne(s). » au lieu du détail
  technique ; Utilisation : phrase ajoutée « Journal incomplet : « Réécrire le journal » sur la fiche du local. ».
- **Critère d'acceptation** : controle_sp.py → SP-2 OK ; essai_correctifs.py → SP-2 OK et verif_studio OK ; Studio 0 erreur.
- **Risque de régression** : moyen (4 formules d'écriture). L'UDF Void est du même genre que les UDF existantes
  (`LocCharger`, `ProjetsCharger`). Les `rep()` aval échouent franchement si le texte attendu change.

## [SP-3] Libellés « sécurité » du tableau de bord différents de ceux écrits au journal — **majeur**
- **Preuve** : App.Formulas.en.pfx:562 `LocChampsSecurite = ["Amiante", "Produits dangereux", "RX", "Protection incendie",
  "Contrôlé", "Surveillé", "Existe"]`. Le journal écrit `Champ` = libellé de la fiche (colDiff `champ: f.lib`, Scr_Local.yaml:6),
  soit « Contrôle d'accès » et « Intrusion » pour `ctrl` et `surv` (Scr_Local.yaml:6). LocJournalCharger
  (App.Formulas.en.pfx:632) : `Securite: Coalesce(j.Champ, "") in LocChampsSecurite` → ces deux champs ne sont jamais
  « sécurité ».
- **Cause** : `rounds/T23/A/t23_a.py:53-56` prend les libellés dans `tools/miha_t12.py` (`COLS`, fiche T12) ; la fiche en
  service est celle de `rounds/T13/A/a_t13.py:84-85` (`RUBRIQUES`).
- **Correctif à la source** : t23_a.py:54 → `_LIB = {k: lib for _, _, _, champs in a_t13.RUBRIQUES for k, lib, *_ in champs}`
  (importer `rounds/T13/A/a_t13` comme `tools/miha_t13.py`) ; assert l. 56 →
  `['Amiante', 'Produits dangereux', 'RX', 'Protection incendie', "Contrôle d'accès", 'Intrusion', 'Existe']`.
- **Effet visible** : les changements « Contrôle d'accès » et « Intrusion » passent dans le groupe sécurité de l'onglet
  Changements et dans l'alerte « chiffres à revoir » (LocSecuDepuis). Pour Anand : le texte de méthode
  (App.Formulas.en.pfx:570) cite encore « Contrôlé » et « Surveillé » (texte visible, non modifié ici) ; « Protection
  électrique », marquée sécurité sur la fiche (`secu`), n'est pas dans la liste : choix T23 à confirmer.
- **Critère d'acceptation** : controle_sp.py → SP-3 OK ; `python3 rounds/T23/A/essai_t23a.py` passe.
- **Risque de régression** : faible ; le journal compte 0 élément au relevé (colonnes_sources.txt) : rien à reclasser.

## [SP-4] Index de recherche : m² par service faussés, échec de mise à jour silencieux — **majeur**
- **Preuve** : Scr_Relire.yaml:338 : l'index n'est mis à jour que si le nom ou le service change
  (`If(!IsBlank(dn) || !IsBlank(ds), …)`) ; le retrait de l'ancienne valeur fait
  `M2: Coalesce(x.M2, 0) - Coalesce(r.Surface, 0)` où `r` est l'enregistrement **après** Patch (nouvelle surface). Une
  surface modifiée seule n'est jamais reportée. Le résultat `IfError(…; true, false)` de la mise à jour n'est lu nulle part
  (Scr_Relire.yaml:338, Scr_Utilisation.yaml:567). Les m² par service de l'onglet Services viennent de cette colonne M2
  (LocServicesCharger, App.Formulas.en.pfx:631).
- **Cause** : `tools/miha_t12.py:1182-1195`, `idx_maj()`, une seule surface ; `rounds/T13/A/a_t13.py:501-503` passe `r.Surface`.
- **Correctif à la source** : `idx_maj(code, av_nom, ap_nom, av_serv, ap_serv, surf, surf_av=None)` : retrait avec `surf_av`,
  branche « surface seule » qui ajoute `surf - surf_av` à la ligne du service et du nom courants (texte exact :
  `SP/essai_correctifs.py`, `idx_maj_new` ; sans `surf_av`, le texte produit est identique à l'actuel, vérifié).
  a_t13.py:501 : garde `If(!IsBlank(dn) || !IsBlank(ds) || !IsBlank(LookUp(colDiff, k = "surface")), …, true)`, appel
  `T.idx_maj(…, 'r.Surface', 'frais.Surface')`, résultat gardé par `UpdateContext({locIdxOk: …})` et ajouté au message
  (`If(locIdxOk, "", " (index de recherche non mis à jour)")`). miha_t12.py:1233 (Utilisation) : `With({ix: idx_maj(…)}, …)`
  et note de ligne « écrit, index non mis à jour » si `!ix`.
- **Effet visible** : m² par service justes après une modification de surface ; phrase ajoutée seulement en cas d'échec.
- **Critère d'acceptation** : controle_sp.py → SP-4 et SP-4b OK ; Studio 0 erreur. Les écarts déjà présents dans l'index
  ne sont pas corrigés (non mesurés : il faudrait relire HEL-ISE ; recalcul à proposer à Anand, par exemple dans le flux de
  nuit, cf. DECISIONS K.5).
- **Risque de régression** : faible à moyen (une requête de plus quand seule la surface change). Compteurs N et M2 lus puis
  réécrits sans verrou : deux écritures simultanées sur le même étage peuvent en perdre une (rare, inchangé).

## [SP-5] Changement d'utilisation : écriture HEL-ISE sans contrôle de conflit ni de droits — **majeur**
- **Preuve** : Scr_Utilisation.yaml:567 `Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), {'Nom local': u.NomApres,
  Service: u.ServApres})` sans comparer `'Modifié'` (rel_btnEcrire le fait : `If(frais.'Modifié' <> LookUp(colLocaux, ID =
  gLocalID).'Modifié', …`). L'« Avant » écrit dans Heloise et au journal vient de colLocaux, gardée jusqu'à 10 min
  (`DateDiff(Quand, Now(), TimeUnit.Minutes) < 10`, Scr_Local.yaml:6). uti_btnEcrire.DisplayMode (Scr_Utilisation.yaml:519)
  ne teste aucun droit : sans droit sur HEL-ISE, la demande Heloise est créée puis chaque local échoue (« non modifié ») :
  demande orpheline dans « Heloise - Room Change Request ».
- **Cause** : `tools/miha_t12.py:1219-1244` (`scr_utilisation`, `ecrire`) et :1287-1289 (DisplayMode de `uti_btnEcrire`).
- **Correctif à la source** : dans le ForAll, `With({fr: LookUp('HEL-ISE', ID = u.ID)}, If(IsBlank(fr) || fr.'Modifié' <>
  LookUp(colLocaux, ID = u.ID).'Modifié', Collect(colRes, {Code: u.Code, Ok: false, Note: "modifié entre-temps : non écrit"}),
  With({r: IfError(Patch('HEL-ISE', fr, {…}), Blank())}, …)))` ; DisplayMode : ajouter
  `DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission) && DataSourceInfo('Heloise - Room Change Request',
  DataSourceInfo.CreatePermission) && DataSourceInfo('MIHA - Journal des locaux', DataSourceInfo.CreatePermission)` ; journal
  par colJournalAttente (SP-2, point 4). Texte complet simulé : `SP/essai_correctifs.py`.
- **Effet visible** : bouton grisé pour un utilisateur sans droits (changement visible, à signaler à Anand) ; nouvelle
  note de ligne en cas de conflit.
- **Critère d'acceptation** : controle_sp.py → SP-5 OK ; Studio 0 erreur.
- **Risque de régression** : faux conflit si colLocaux a été vidée entre sélection et écriture (`Clear(colLocaux)` au-delà de
  3 000 lignes, Scr_Local.yaml:6) : le local est signalé « non écrit », rien de faux n'est écrit.

## [SP-6] Liste des dossiers (Utilisation) : 9 lignes qui ne sont pas des projets — **mineur**
- **Preuve** : uti_ddDossier.Items (Scr_Utilisation.yaml:457) `ForAll(Sort('Liste des projets', Title, SortOrder.Descending),
  {Value: Title & " · " & Description})` sans filtre. La liste compte 276 éléments (colonnes_sources.txt) dont 8 « Sous-total
  site » et 1 « Total bassin » (rounds/T21/CONSIGNE.md:41 : 267 + 8 + 1 = 276). ProjetsCharger filtre déjà
  `'Nature de ligne'.Value = "Projet"` (App.Formulas.en.pfx:475).
- **Cause / correctif** : `tools/miha_t12.py:1283` → `=ForAll(Sort(Filter('Liste des projets', 'Nature de ligne'.Value =
  "Projet"), Title, SortOrder.Descending), {Value: Title & " · " & Description})` (Choice `=` : délégable).
- **Effet visible** : 9 entrées de moins dans la liste déroulante.
- **Critère d'acceptation** : controle_sp.py → SP-6 OK.
- **Risque de régression** : nul pour les demandes passées (le numéro est copié en texte dans « Numéro de raison »).

## [SP-7] Recherche par site : lots 1 et 2 seulement, lecture tronquée non signalée — **mineur, non vérifié**
- **Preuve** : 17 propriétés `*_txtAller.OnChange` (ex. Scr_Coupe.yaml:1131) : `Collect(colIdx, Filter('MIHA - Index de
  recherche', Site = ks && Lot = 1)); Collect(colIdx, … Lot = 2)`. Chaque Collect est plafonné à 2 000 lignes ; aucune
  comparaison à `ProjLimiteLignes` (LocServicesCharger le fait, App.Formulas.en.pfx:631). Les lignes créées par MIHA prennent
  le lot de l'étage, sinon 1 (Scr_Relire.yaml:338 `Coalesce(LookUp(…, Title = f).Lot, 1)`). Répartition par site et par
  lot : **non relevée** (seul total connu : 6 051 = 489 services + 5 562 noms, docs/T13_journal_sharepoint.md:6).
- **Cause** : `tools/miha_t12.py:262-277`, `entete()`, variable `texte`.
- **Correctif à la source** : 1) relever en lecture seule le nombre de lignes par Site et Lot (coordinateur, REST) ;
  2) dans `entete()` : lire aussi `Lot = 3`, et ajouter au message final
  `If(!IsBlank(k.SiteR) && (CountIf(colIdx, Site = k.SiteR && Lot = 1) >= ProjLimiteLignes || … Lot = 2 … || … Lot = 3 …),
  " Index de " & k.SiteR & " lu en partie (2 000 lignes par lot) : des noms de locaux peuvent manquer.", "")`
  (texte exact : essai_correctifs.py, `TRONQ`).
- **Effet visible** : aucun tant qu'aucun lot n'atteint 2 000 ; sinon une phrase d'avertissement.
- **Critère d'acceptation** : relevé par site et lot noté ; controle_sp.py → SP-7 OK.
- **Risque de régression** : une requête de plus à la première recherche dans un site.

## [SP-8] Coquilles dans des choix SharePoint affichés par MIHA — **mineur** (données ; proposition seulement)
- **Preuve** : HEL-ISE « Type de local » contient « Vestaire » et « Utility » ; Liste des sites « Dispatching Maintenance »
  contient « Disptaching Mons » (colonnes_sources.txt). MIHA les affiche tels quels : choix de la fiche
  (`Choices([@'HEL-ISE'].'Type de local')`, Scr_Local.yaml:6) et carte d'identité (cou_galCarte.Items, Scr_Coupe.yaml:821).
- **Correctif** : aucun dans l'appli. Proposer à Anand ; renommer un choix ne change pas les éléments déjà saisis (il
  faudrait écrire dans HEL-ISE : interdit sans son accord ; DECISIONS K.8 : aucune modification de liste pour l'instant).
- **Effet visible / critère / risque** : aucun / décision d'Anand notée / nul.

## [SP-9] Écritures dans HEL-ISE et autres listes : inventaire — **information** (aucun défaut hors SP-1, SP-2, SP-4, SP-5)
- **HEL-ISE : deux écritures, toutes sur action** (controle_sp.py SP-9, ecritures.txt) : rel_btnEcrire.OnSelect
  (Scr_Relire.yaml:338, 25 colonnes, après relecture, motif obligatoire pour la sécurité, contrôle « Modifié ») et
  uti_btnGo.OnSelect (Scr_Utilisation.yaml:567, « Nom local » et Service). Aucune au chargement (OnVisible, minuteur), aucun
  flux appelé (`.Run` absent). Ce sont les fonctions demandées : circuit Heloise immédiat (rounds/REPONSES_ANAND.md:5,
  DECISIONS A.4) et modification de fiche (rounds/T13/CONSIGNE.md:17). Aucune écriture d'agent n'est en jeu.
- **Autres écritures** : HEL-ISE_Influences_Externes (création, mise à jour), MIHA - Index de recherche (création,
  mise à jour, suppression), MIHA - Journal des locaux, Heloise - Room Change Request (+ Details), Liste des projets,
  Journal des modifications des projets, MIHA - Paramètres (valeur seule).
- **Colonnes obligatoires** : remplies (Journal des locaux et Index : Title ; Influences : Local à la création ;
  Paramètres : mise à jour d'éléments existants). **Types** : conformes au relevé (Choice `{Value: …}`, recherche
  `{Id, Value}`, nombres par `Value(…, "en-US")`, `Date` de la demande Heloise en texte « dd/mm/yyyy »). Lot est un texte
  dans les deux journaux et un nombre dans l'index : deux variables `lot`, l'intérieure (index) masque l'extérieure dans
  `idx_maj` ; vérifié conforme, Studio 0 erreur.
- **Remarque** : la fiche réécrit les 25 colonnes modifiables (valeur fraîche pour les inchangées) et non « seuls les champs
  changés » (rounds/T13/CONSIGNE.md:17) ; même résultat grâce à la relecture et au contrôle « Modifié » ; rien à corriger.
- **Journalisation** : fiche, influences, utilisation → MIHA - Journal des locaux (voir SP-2) ; projets → Journal des
  modifications des projets, ligne par ligne avec reprise (conforme) ; MIHA - Paramètres : pas de journal, mais versions
  SharePoint actives (colonnes_sources.txt, `vtrue`) et lien vers l'historique (`ParamVersions`, App.Formulas.en.pfx:332).

## [SP-10] Délégation, seuil de 5 000, limite de 2 000, index — **bruit** (aucun risque SharePoint actuel)
- **Preuve** : 118 Filter/LookUp sur une liste SharePoint (controle_sp.py SP-10, appels_sources.txt). Opérateurs : `=` sur
  texte, nombre, ID, Choice `.Value`, recherche `.Id` ; StartsWith sur texte ; `&&`. Tous délégables (documentation citée).
  Listes au-delà de 5 000 : **HEL-ISE** (57 626) lue seulement par `StartsWith(Title, "SITE/BLOC/ETAGE/")` et `ID =` (Title
  indexé ; un préfixe de site, « CHN/ » 7 200 lignes, est refusé par SharePoint : rounds/T13/DONNEES.md:19 — l'appli ne
  l'emploie pas) ; **MIHA - Index de recherche** (6 051) par Site (indexé) && Lot, Nature (indexé), Title (indexé).
  Non délégables mais bornés : `ForAll('HEL-Element', …)` ×2 (Scr_Elements.yaml:6 et :626, 128 éléments),
  `ForAll(Sort('Liste des projets', …))` (Scr_Utilisation.yaml:457, 276). Dans rel_btnEcrire, `If(IsBlank(ds), …)` dans le
  LookUp de l'index porte sur une variable, pas une colonne : calculé avant l'envoi.
- **Pour PA (65 avertissements de délégation)** : Scr_Projets ne contient aucune requête SharePoint et Scr_ProjMaj seulement
  `LookUp(…, ID = b.ID)` et des Patch (inventaire.txt) ; leurs 4 + 4 avertissements ne viennent donc pas d'un filtre
  SharePoint non délégable : à classer côté formules et UDF.
- **Index** : aucun à créer aujourd'hui. À proposer à Anand quand une liste approchera 5 000 éléments (filtre sur colonne
  non indexée) : HEL-Element « Numéro du local GMAO » (128), Heloise - Room Change Request Details Room_Number (14),
  Journal des modifications des projets Projet (2), PRISME « Est le dernier » (312), Liste des projets « Nature de ligne »
  (276) ; Lot de l'index seulement si un site y dépassait 5 000 lignes (non relevé, voir SP-7).
- **Correctif** : aucun. **Effet visible** : aucun. **Critère** : controle_sp.py SP-10 « sans colonne indexée sur liste >
  5000 : 0 ». **Risque** : nul.

## [SP-11] Les 24 avertissements « Les lignes récupérées… » : 24 lectures de listes entières de 2 à 402 éléments — **bruit**
- **Preuve** : controle_sp.py SP-11 : 24 `ClearCollect(collection, liste entière)` dans les écrans, exactement les contrôles
  cités par Studio (STUDIO_VERIFICATEUR.md) : Scr_Garde OnVisible 3, gar_btnCharger 3, gar_lblReessayer 3 ; Scr_Elements
  OnVisible 5, ele_lblVoisin 5 ; Scr_Local OnVisible, loc_btnExtra, loc_btnVoir 1 chacun ; Scr_Influences OnVisible,
  inf_btnVoir 1 chacun. Plus grande : Helora - Business Units, 402 éléments (< 2 000).
- **Correctif** : aucun requis. Facultatif (sans effet visible) : à Scr_Garde, signaler `CountRows(colBU) >= ProjLimiteLignes`
  comme le fait déjà LocCharger (`tools/miha_t12.py:429-431`, `scr_garde`).
- **Critère / risque** : SP-11 « plus grande / limite 2000 : 402 » / nul.

## [SP-12] 18 sources et 7 flux inutilisés : retrait sûr, avec l'accord d'Anand — **bruit**
- **Preuve** : 0 référence dans App.Formulas et les 21 écrans (inventaire.txt ; controle_sp.py SP-12 ; recherche texte :
  seules occurrences « Extincteurs » dans un libellé de menu, App.Formulas.en.pfx:212, et « essai » dans deux textes,
  Scr_Projets.yaml:1830 et :3115). Studio les juge inutilisés sur toute l'appli, App.OnStart et App.OnError compris.
- **Sûr ?** Oui : retirer une source ou un flux de l'appli ne touche ni la liste SharePoint, ni le flux, ni la V2 ; c'est
  réversible (STUDIO_VERIFICATEUR.md). Gain : moins de connexions à autoriser au premier lancement (Office 365 Outlook,
  Utilisateurs, Groupes), métadonnées en moins (non mesuré).
- **Conditions** : accord d'Anand (rounds/REPONSES_ANAND.md:16, modifications des sources « seulement après lui avoir
  demandé ») ; noter pour plus tard : Helora - Extincteurs (module Sécurité incendie), Office365Outlook si le mail Heloise
  revient (rounds/T12/A/PROPOSITION.md:113).
- **Réglage Studio** : Données → source → Supprimer, une par une, **noms exacts** de la liste (BIM-Entretien_1, HEL-ISE3,
  Helora_BU ne sont pas BIM-Entretien, HEL-ISE, Helora - Business Units, qui restent) ; puis Revérifier tout.
- **Critère** : vérificateur « Source de données : 0 » et formules 0 erreur. **Effet visible** : aucun. **Risque** : nul.

## [SP-13] Noms de colonnes : un écart avec le relevé, homonymes bien traités — **bruit**
- **Preuve** : tous les noms entre apostrophes et tous les champs lus après un point existent au relevé (noms_colonnes.txt ;
  restent seulement les propriétés de fichier `'{Link}'`, `'{FilenameWithExtension}'`, `'{IsFolder}'`, `'Lien vers l’élément'`).
  Exception : `Nom` lu dans colSites, 27 fois (ex. App.Formulas.en.pfx:248 `Cible`, :251 `RechCle`, Scr_Pole.yaml:42),
  alors que « Liste des sites » n'a pas de colonne « Nom » au relevé (Title affiché « Title »). Studio : 0 erreur de formule ;
  le connecteur expose donc Title sous « Nom » dans Studio (hypothèse, non vérifiée).
  Homonymes : Heloise - Room Change Request Details a « Id » (Title) et « ID » ; l'appli écrit `Id:` (texte) et lit `h.ID`
  (compteur), correctement. Même nom, types différents selon la liste (Lot, Nature, Site, Statut, Pôle, BU) : chaque usage
  correspond à sa liste (portee.txt, types_colonnes.txt). Influences rapprochées par `Local.Value = gCleLocal`
  (6 propriétés) : juste tant que la recherche Local affiche Title (relevé T12 : rounds/T12/SHAREPOINT.md:13).
- **Correctif** : aucun. Vérifier dans Studio (volet Données, Liste des sites) le nom affiché de Title.
- **Risque** : un collage fait dans une session où Title ne s'afficherait pas « Nom » produirait 27 erreurs (non vérifié).

---

## Non vérifié (à relever par le coordinateur, lecture seule)
- Nombre de lignes de « MIHA - Index de recherche » par Site et par Lot (SP-7).
- Acceptation du vide sur un Oui/Non par le connecteur SharePoint (SP-1), sur une fiche test avec l'accord d'Anand.
- Nom affiché de Title de « Liste des sites » dans Studio (SP-13) ; colonne affichée de la recherche Local des influences.
- Droits réels des utilisateurs sur « MIHA - Journal des locaux » (ajout seulement ou modification) (SP-2, point 5).

## Résumé (10 lignes)
1. 22 listes utilisées, toutes présentes au relevé ; tous les noms de colonnes existent, sauf `Nom` de Liste des sites (27 lectures) que Studio accepte (SP-13).
2. Bloquant SP-1 : « vide » sur Extraction ou Pulsion écrit « Non » dans HEL-ISE (a_t13.py:148, une ligne à changer).
3. Majeur SP-2 : les lignes de journal en attente sont effacées par la modification suivante et « Réécrire » crée des doublons ; écrire ligne par ligne (UDF `JournalLocauxEcrire`).
4. Majeur SP-3 : le tableau de bord attend « Contrôlé », « Surveillé », le journal écrit « Contrôle d'accès », « Intrusion » (t23_a.py:54).
5. Majeur SP-4 : m² par service de l'index faussés (retrait avec la nouvelle surface, surface seule jamais reportée), échec silencieux (idx_maj).
6. Majeur SP-5 : le changement d'utilisation écrit HEL-ISE sans contrôle « Modifié » ni droits (demande Heloise orpheline possible).
7. HEL-ISE : deux écritures seulement, toutes sur action et demandées (fiche, Heloise) ; aucune au chargement, aucune par flux (SP-9).
8. Délégation : toutes les requêtes SharePoint sont délégables et, sur HEL-ISE et l'index (> 5 000), filtrées par colonnes indexées ; aucun index à créer (SP-10).
9. Bruit : les 24 « lignes récupérées » sont 24 lectures de listes ≤ 402 éléments ; 18 sources et 7 flux inutilisés se retirent sans risque, avec l'accord d'Anand (SP-11, SP-12).
10. Contrôle : `controle_sp.py` (KO SP-1 à SP-7 aujourd'hui) ; `essai_correctifs.py` passe tout à OK sur une copie, verif_studio OK.
