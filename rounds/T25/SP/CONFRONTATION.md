# T25 — Expert SharePoint (SP) — tour 2 : confrontation et liste finale

Lu : PA/CONSTATS.md (+ pa_correctifs.py, regen.log), AP/CONSTATS.md, CODE/CONSTATS.md (+ rapport_controle.txt,
controle_complet.py règle P09, correctifs_A.py), COORD/CONSTATS.md, COORD/ESSAIS_STUDIO.md, data/STUDIO_VERIFICATEUR.md
(mis à jour : répartition des 65 ; App.OnStart, App.OnError, colErreurs) et la consigne d'Anand de 11 h 16.

**Preuve de tout ce qui est classé A** : `bash rounds/T25/SP/regen_sp.sh` (8 min 40 s). Le script copie le dépôt dans
`SP/regen/depot`, sans images et sans rounds/T25, et y remplace les chemins. Il applique `SP/correctifs_source.py` aux
**générateurs** de la copie, puis relance la chaîne, v9 compris (miha_t20, miha_t21, t23_c, t23_phase1). Il assemble
`SP/regen/app` comme rounds/T25/app et applique la passe finale `SP/passe_finale_sp.py`. Enfin il lance `controle_sp.py`,
le contrôleur de CODE, `verif_studio` et les essais. Résultats du dernier passage :
- `controle_sp.py` : SP-1 à SP-6 OK, SP-4b OK (Relire et Utilisation), SP-12 OK. Seul reste KO SP-7, classé en D.
- Contrôleur CODE (règle P09 calée sur les 65, P04 sur les 24) : **P09 = 0 sur Scr_Relire et Scr_Utilisation** (12 + 12
  aujourd'hui) ; **P04 = 0** (24 aujourd'hui). Les 41 P09 restants sont ceux d'Étage, App, ProjMaj, Projets et ProjParam,
  traités par PA-1e/D et CODE-A6.
- `verif_studio` : OK.
- Les 6 essais officiels passent tous : verif_studio v10, T21/A essai_a, T21/B essai_b --avec-a, T23/A essai_t23a,
  T23/B controle_t23b, T23/C essai_t23 --autotest. T14/F/essai.py passe aussi.
- `rounds/T16/F/essai.py` (historique, compare à v7) échoue **déjà sur une copie non modifiée** : « 12 problème(s) »,
  « écrans régénérés identiques à v7 : 2 / 12 ». Il est périmé, indépendamment de nos correctifs. Avec nos correctifs, il
  s'arrête en plus l. 457 : il cherche `Collect('MIHA - Journal des locaux'` dans uti_btnGo, que SP-2/SP-5 remplacent.
- Mon passage applique SP-4a, ma version de idx_maj. La variante retenue, PA-1i, passe les mêmes critères SP (SP-4 et
  SP-4b OK) dans `PA/regen.log`, avec mes correctifs appliqués d'abord. `SP/essai_correctifs.py` (tour 1, simulation sur
  le YAML avec une UDF) est remplacé par `regen_sp.sh`.
- **Ordre de la chaîne** : les essais T21 comparent la régénération en mémoire à `v9/`. Il faut donc régénérer v9
  (`tools/miha_t20.py`) AVANT miha_t21, sinon essai_a et essai_b échouent sur « v9 : … régénéré différent ». C'est
  l'échec visible dans PA/regen.log.

---

## 1. Points à trancher

### (1) PA-1 contre SP-10 : les LookUp de l'index sont-ils délégués ? Que sont les 24 de Scr_Etage ?
- **Ce que dit le code** (Scr_Relire.yaml:338, Scr_Utilisation.yaml:567). Les 5 LookUp de `idx_maj` ont pour prédicat
  `Title = f && Nature = "…" && Valeur = Trim(…)` (plus `LookUp(…, Title = f).Lot`) : des `=` sur du texte, joints par
  `&&`. La table Microsoft les donne délégables, d'où mon SP-10. Ce n'est pas faux, mais ce n'est pas ce que compte
  Studio.
- **Ce que compte Studio** : la règle P09 de CODE (controle_complet.py l. 1133) reproduit les 65 **à l'unité**, écran par
  écran. Je l'ai recomptée sur l'appli :
  - (a) LookUp sur une liste écrite dans un With ou un ForAll : 2 avertissements chacune ;
  - (b) Sort(Filter(liste, …)) dont le prédicat cite un nom local (With, As, paramètre) : 2 ;
  - (c) Filter ou LookUp sur une liste citant un paramètre d'UDF : 2, plus 1 par appel de cette UDF ;
  - (e) prédicat littéral : 1.
- **Décompte écran par écran** :
  - Relire, 12 = 6 LookUp × 2 : `LookUp('HEL-ISE', ID = gLocalID)` dans `With({frais: …})` et les 5 de l'index.
  - Utilisation, 12 = 6 × 2 : `LookUp('HEL-ISE', ID = u.ID)` dans le ForAll et les 5 de l'index.
  - **Étage, 24** = 12 × 2 : `Sort(Filter('MIHA - Journal des locaux', StartsWith(Title, k)), ID, …)` et
    `Sort(Filter('Heloise - Room Change Request Details', StartsWith(Room_Number, k)), ID, …)`, 2 de chaque. `k` est posé
    par With. Ces 4 requêtes sont dans chacune des trois copies du même code : Scr_Etage.OnVisible, eta_btnVoir.OnSelect,
    eta_btnCharger.OnSelect (diff : identiques au thème près).
  - Contre-épreuve : les mêmes prédicats sur une variable globale ne sont jamais comptés.
    `Filter('HEL-ISE', StartsWith(Title, gCleEtage))` (même formule) et `LookUp('Liste des projets', ID = gProjetID)`
    (Scr_Local) ne sont pas comptés. Les 17 recherches `Filter(index, Site = ks && Lot = 1)` ne le sont pas non plus
    (Filter seul, sans Sort).
- **Conclusion** : le risque réel de PA-1 n'est pas démontré. Il n'est pas exclu non plus : la règle de Studio dit
  seulement que la délégation n'est pas garantie. La réécriture de PA (PA-1i) le supprime dans les deux cas : une seule
  lecture `Filter(index, StartsWith(Title, gIdxCle))`, avec StartsWith sur une colonne indexée et une variable globale
  (consigne d'Anand), puis des recherches locales. **Accord avec PA-1**, dans la forme PA-1i (§3).
- **Test Studio qui tranche le risque**, en lecture seule. Dans une étiquette temporaire, syntaxe FR, choisir un site dont
  l'ID affiché dépasse 2 000 :
  `With({r: First(Sort(Filter('MIHA - Index de recherche'; Site = "CHN"); ID; SortOrder.Descending))}; r.ID & " / " & LookUp('MIHA - Index de recherche'; Title = r.Title && Nature = r.Nature && Valeur = Trim(r.Valeur); ID))`.
  - Les deux ID égaux : la LookUp est déléguée et l'index actuel n'a pas de doublons de ce fait.
  - Le second vide : non déléguée, l'index peut être faux. À relever ensuite par REST (lecture) : doublons Title + Nature
    + Valeur.
- **Test qui tranche la règle** : Vérificateur, clic sur chaque ligne, souligné de la barre de formule. Après collage des
  correctifs, Studio doit afficher **0 sur Relire, Utilisation et Étage**.

### (2) Un seul correctif de `idx_maj` (SP-4 + PA-1 + PA-2 + PA-3)
- **Retenu : PA-1i**, c'est-à-dire la version de `pa_correctifs.py` qui remplace ma SP-4a avec la même signature plus
  `lire`. Mes apports y sont : `surf_av` (retrait avec la surface d'avant), la branche « surface seule », le booléen
  rendu à l'appelant. PA y ajoute :
  - une lecture unique et globale, `Set(gIdxCle, …)` puis `ClearCollect(colIdxEt, Filter(index, StartsWith(Title, gIdxCle)))` ;
  - chaque écriture répétée dans colIdxEt ;
  - la lecture faite **avant** le ForAll de Scr_Utilisation (`lire=False`, PA-1u-a).
- PA-1i corrige un défaut que ma version et celle de CODE n'ont pas vu : avec plusieurs locaux du même étage et du même
  service dans un ForAll, une copie lue une seule fois ferait perdre des décomptes et créerait des doublons.
- **Désaccord avec CODE-A6a** (`Set(gIdxLignes, …)` dans `idx_maj`) : dans Scr_Utilisation, idx_maj s'exécute DANS le
  `ForAll(colUtilApres As u, …)`.
  - Microsoft interdit UpdateContext, Clear et ClearCollect dans ForAll
    ([ForAll](https://learn.microsoft.com/en-us/power-platform/power-fx/reference/function-forall)).
  - Set y est refusé d'après la pratique publiée : « You can't set variables within it »
    ([dev.to, boucles Power Fx](https://dev.to/wyattdave/power-apps-how-to-do-loops-in-power-fx-3k35)). Non vérifié dans
    Studio.
  - PA-1i évite le cas (`lire=False`). À retirer : CODE-A6a.
- Appels (dans correctifs_source.py) :
  - SP-4b (Relire) : garde `|| !IsBlank(LookUp(colDiff, k = "surface"))`, 7e argument `'frais.Surface'`, résultat dans
    `UpdateContext({locIdxOk: ixOk})` ;
  - SP-4c : phrase « Index de recherche non mis à jour… » ajoutée au message si `!locIdxOk` ;
  - SP-5a/SP-5b (Utilisation) : `With({ix: idx_maj(…), okD: …}, …)`, note de ligne « écrit, index non mis à jour ».

### (3) SP-1 : une colonne Oui/Non accepte-t-elle le vide par Patch ?
- **Non vérifié.** La documentation du connecteur ne le dit pas. La fiche prévoit des Oui/Non vides
  (`If(IsBlank(l.Extraction), "", …)`, Scr_Local.yaml:6), mais la présence de vides dans HEL-ISE n'est pas relevée.
  Tester demande une écriture dans HEL-ISE, donc l'accord d'Anand.
- **Correction sans risque (A)** : retirer « vide » du cycle de la bascule pour les deux colonnes booléennes.
  - SP-1a : `Switch(ThisItem.e, "Oui", "Non", "Non", If(ThisItem.k in ["extr", "puls"], "Oui", ""), "Oui")` ;
  - SP-1b : info-bulle « Oui, puis Non » pour ces deux champs ;
  - SP-1c : filet de sécurité dans `patch_fx`, `'bool': f'If(IsBlank(d.Apres), frais.{col}, d.Apres = "Oui")'`. Un vide
    ne peut plus atteindre l'écriture ; s'il l'atteignait, la valeur resterait inchangée, jamais « Non ».
  - L'effet visible (plus d'état « à compléter » pour Extraction et Pulsion) **est** la correction : cet état écrivait
    « Non ».
- **B** : écrire `Blank()` (variante CODE « SP-1 ») seulement après un essai sur une fiche test, avec l'accord d'Anand.
  Retirer la variante CODE de la liste A : même ancre que SP-1c.

### (4) SP-2 : journal ligne par ligne, correctif exact
- Constante `JOURNAL_ECRIRE` dans `tools/miha_t12.py`, posée sous `IDX = …` (SP-2a). Texte Power Fx en-US :
  `With({att: colJournalAttente}, With({res: ForAll(att As j, {Title: j.Title, …, Projet: j.Projet, Ok: IfError(Patch('MIHA - Journal des locaux', Defaults('MIHA - Journal des locaux'), {…}); true, false)})}, ClearCollect(colJournalAttente, ForAll(Filter(res, !Ok) As j, {…}))))`.
  - C'est le schéma de `pmj_btnRejouer`.
  - Il est écrit **dans les écrans** et non dans une UDF d'App.Formulas, que le contrôle 6 de `rounds/T21/A/essai_a.py`
    refuse (« App.Formulas : écriture Patch(…) »). Je l'ai constaté au premier passage.
- Remplacements dans `rounds/T13/A/a_t13.py` :
  - SP-2b, l. 504 : `ClearCollect(colJournalAttente, ForAll(colDiff` → `Collect(…`. Les lignes en attente ne sont plus
    effacées.
  - SP-2c, l. 506 et 525 : `IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); true, false); `
    → `+ T.JOURNAL_ECRIRE + "; " +`.
  - SP-2d, l. 517 : retirer `Clear(colJournalAttente); `.
  - SP-2e, l. 346, et SP-2f, l. 441 (« Réécrire le journal ») : `JOURNAL_ECRIRE; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, "Journal écrit."); …, Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))`.
    La sous-chaîne `Clear(colJournalAttente); Set(gMsg, "Journal écrit.")` est gardée : `rounds/T14/F/optim.py:237` et
    `rounds/T15/F/t15.py:246` la retouchent par `rep()`. Ils passent (preuve : la chaîne se régénère).
- Utilisation (`tools/miha_t12.py`, SP-5a/5b) : les 2 lignes vont dans `colJournalAttente`, puis `JOURNAL_ECRIRE` une
  fois après le ForAll. Le littéral `Lot: lot, Demande: num}` reste à 2 occurrences, comme l'exige
  `rounds/T16/F/t16.py:290`.

### (5) SP-12 : les 18 sources et 7 flux sont-ils utilisés quelque part ?
- **Non, confirmé.**
  - Ni App.Formulas, ni les 21 écrans ne les citent : `controle_sp.py` SP-12, aujourd'hui et sur l'appli corrigée ;
    CODE D04 = 0.
  - App.OnError (relevé de 10 h 45) ne cite que `colErreurs`, `App.ActiveScreen`, `FirstError` et `Notify`.
  - App.OnStart est un commentaire seul.
- Les retirer dans Studio ne touche ni SharePoint, ni les flux, ni la V2. Ne retirer que les **noms exacts**.
  `BIM-Entretien_1`, `HEL-ISE3` et `Helora_BU` ne sont pas `BIM-Entretien`, `HEL-ISE` et `Helora - Business Units`,
  qui restent.
- Avec l'accord d'Anand de 11 h 16, c'est un réglage Studio du coordinateur : A (§3).

### (a) Les 24 « Les lignes récupérées… » : quelle forme fait disparaître l'avertissement sans changer le résultat ?
- **Règle** (CODE P04, 24 sur 24) : `ClearCollect(collection, liste entière)` dans un écran. Les `ClearCollect(col, Filter(liste, …))`
  de l'appli ne sont jamais comptés (HEL-ISE, PRISME, HEL-Element, index…). Les UDF ne le sont pas non plus (LocCharger).
- **Forme proposée** : `ClearCollect(col, Filter('Liste', <prédicat toujours vrai, délégable>))`, en passe finale
  d'assemblage (`SP/passe_finale_sp.py`, 24 remplacements comptés). Les générateurs ne sont pas touchés : ces textes y
  sont cités par plusieurs `rep()` (optim.py:258-267, :130, :145).
  - **Sûr** pour « Liste des sites » : `StartsWith(Title, "")`. Title y est obligatoire (colonnes_sources.txt), donc
    aucune ligne n'a un Title vide.
  - **À essayer** pour les 8 autres : Title n'y est pas obligatoire, et une bibliothèque (HEL-ELEMENT-FILES) a souvent
    des titres vides. Que SharePoint compte un Title vide dans `StartsWith(Title, "")` n'est pas vérifié.
  - Prédicat par défaut des 8 autres : `'Créé' >= Date(2000, 1, 1)`. Créé est toujours rempli, et la comparaison de dates
    est délégable d'après la table Microsoft. Que Studio n'ajoute aucun avertissement de délégation est à confirmer au
    collage.
- **Test E-SP4** (lecture seule, étiquette temporaire, syntaxe FR) : pour chaque liste,
  `CountRows('L') & " / " & CountRows(Filter('L'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('L'; StartsWith(Title; "")))`.
  Les 9 lignes complètes figurent en annexe.
  - Garder pour chaque liste un prédicat dont le compte est égal au premier.
  - Si StartsWith donne le même compte, le préférer, comme le veut la consigne d'Anand. Modifier alors `LECTURES` dans
    passe_finale_sp.py.
- **Preuve** : P04 passe de 24 à 0 (contrôleur CODE sur SP/regen/app) ; verif_studio OK.

### (b) Réécritures délégables des 65 (avec PA)
- Avec la règle P09, chaque famille a sa réécriture :
  - Relire et Utilisation : PA-1i, SP-5a (`gIseUti` lu par StartsWith avant le ForAll, comme CODE-A6c) et A6b, fiche
    relue hors du With. 0 prouvé, voir l'en-tête.
  - Étage : PA-1e = CODE-A6f, StartsWith sur `gEtageVu` et `gCleEtage`. D'accord ; une seule des deux à appliquer.
  - ProjOuvrir : PA-D3/D4/D5 = CODE-A6g.
  - pmj et prm : PA-D1/D2 = CODE-A6d/e.
  - Prédicat littéral : PA-D6 = CODE-A1.
- Les doublons PA/CODE sont à dédoublonner par le coordinateur ; je n'ai pas d'objection sur le fond.
- StartsWith n'est utile que là où un prédicat lit une liste de plus de 2 000 ou 5 000 lignes : HEL-ISE et l'index, déjà
  par Title indexé. Ailleurs `=` reste délégable et n'est pas compté.

### (c) Retrait des sources et flux : voir (5). A, réglage Studio.

---

## 2. Réponses aux autres constats

| Constat | Avis SP | Raison |
|---|---|---|
| PA-1 | **accord, forme PA-1i** | voir (1) et (2) ; risque réel non démontré, réécriture sans regret |
| PA-2, PA-3 | **fusionnés** dans PA-1i + SP-4b/4c | doublons de SP-4 (échec silencieux, surface) |
| PA-4, PA-5 | accord | lecture en échec dite « aucun » : défaut réel de traçabilité, hors SharePoint |
| PA-10 | accord (PA-D3 à D5) | `Projet.Id = idSp` : paramètre d'UDF, famille (c) de P09 ; délégable selon la doc |
| PA-11 | accord, = SP-7 (D) | relevé par site et par lot à faire d'abord |
| PA-13 | **fusionné** avec SP-6 | 9 lignes (8 « Sous-total site », 1 « Total bassin » : rounds/T21/CONSIGNE.md:41) ; un seul remplacement (SP-6 ou CODE « SP-6 ») |
| PA-14 | accord (PA-14a/b, construits sur SP-5) | renommage de la demande avalé |
| AP-14 | pas d'objection SharePoint | 4 lectures indépendantes, `Concurrent` sans risque côté listes |
| AP-20 | **désaccord sur « aucun correctif »** | avec la consigne de 11 h 16 (0 partout) : passe finale (a), sous E-SP4 |
| AP-21 / CODE-12 (P07) | réglé par SP-2 et SP-5 | écritures en boucle : chaque échec est dit (colRes) et les lignes de journal restent rejouables |
| AP (hors périmètre) colIdxServ et colLocIdxSrc | C | mêmes 489 lignes lues deux fois, une requête chacune ; gain négligeable |
| CODE-1 | accord | ajouter à la chaîne : miha_t20 (v9) avant miha_t21, sinon les essais T21 échouent |
| CODE-A6a | **désaccord** | Set dans le ForAll de Scr_Utilisation (voir (2)) ; remplacé par PA-1i |
| CODE-A6c | **remplacé** par SP-5a | même ancre ; SP-5a contient `gIseUti` et ajoute le contrôle « Modifié » |
| CODE « SP-1 » (Blank()) | **B**, pas A | écriture du vide non vérifiée ; même ancre que SP-1c |
| CODE « SP-6 » | doublon de SP-6 | n'en garder qu'un (les deux ancres ne coexistent pas) |
| CODE-A6b | accord (= A6b de correctifs_source.py) | n'en appliquer qu'un |
| COORD-1 | hors SharePoint | — |

---

## 3. LISTE FINALE

### A — à appliquer maintenant
Textes exacts (avant, après, nombre d'occurrences) : `rounds/T25/SP/correctifs_source.py`. Il refuse le dépôt réel et
s'arrête si un « avant » n'a pas le compte attendu. Ordre :
1. correctifs_source.py (SP) ;
2. pa_correctifs.py (PA, qui amende SP-4a/SP-5) ;
3. CODE sans A6a, A6c, « SP-1 », « SP-6 » ni A6b (doublons) ;
4. chaîne miha_t20 → miha_t21 → t23_c → t23_phase1 ;
5. assemblage ;
6. passe finale (`passe_finale_sp.py`, puis celles d'AP et CODE).

| Id | Fichier | Début du texte avant (assez long pour être unique) | Après | Test |
|---|---|---|---|---|
| SP-1a | rounds/T13/A/a_t13.py:279 | `OnSelect='=Patch(colFiche, ThisItem, {e: Switch(ThisItem.e, "Oui", "Non", "Non", "", "Oui")})', TabIndex='=0',` | `… "Non", If(ThisItem.k in ["extr", "puls"], "Oui", ""), "Oui")})', …` | controle_sp SP-1 |
| SP-1b | a_t13.py:281 | `Tooltip='="Oui, puis Non, puis à compléter"',` | `Tooltip='=If(ThisItem.k in ["extr", "puls"], "Oui, puis Non", "Oui, puis Non, puis à compléter")',` | idem |
| SP-1c | a_t13.py:148 | `'bool': 'd.Apres = "Oui"'}.get(src, 'd.Apres')` | `'bool': f'If(IsBlank(d.Apres), frais.{col}, d.Apres = "Oui")'}.get(src, 'd.Apres')` | idem |
| SP-2a | tools/miha_t12.py:1179 | `IDX = "'MIHA - Index de recherche'"` + saut de ligne | + `JOURNAL_ECRIRE = '…'` (texte au §1 (4)) | controle_sp SP-2 |
| SP-2b | a_t13.py:504 | `f'ClearCollect(colJournalAttente, ForAll(colDiff, {{Title: gCleLocal,` | `f'Collect(colJournalAttente, ForAll(colDiff, {{Title: gCleLocal,` | idem |
| SP-2c | a_t13.py:506, :525 (×2) | `"IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); true, false); "` | `+ T.JOURNAL_ECRIRE + "; " +` | idem |
| SP-2d | a_t13.py:517 | `'Clear(colResI); Clear(colJournalAttente); '` | `'Clear(colResI); '` | idem |
| SP-2e / 2f | a_t13.py:346-347 / :441-442 | `OnSelect="=IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); Set(gMsg, \"Journal écrit.\")…` | `OnSelect="=" + T.JOURNAL_ECRIRE + "; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, \"Journal écrit.\")…, Set(gMsg, \"Journal toujours non écrit : \" & CountRows(colJournalAttente) & \" ligne(s).\"))` | idem ; T14/F/essai OK |
| SP-3 | rounds/T23/A/t23_a.py:53-56 | `# libellés exacts de la fiche (tools/miha_t12.py, COLS)…` (4 lignes) | `_LIB` pris dans `a_t13.RUBRIQUES` ; assert `… "Contrôle d'accès", 'Intrusion', 'Existe']` | controle_sp SP-3 ; essai_t23a OK |
| SP-4a → **PA-1i** | tools/miha_t12.py:1182-1195 | fonction `idx_maj` entière | version PA (pa_correctifs.py, PA-1i) | controle_sp SP-4, SP-4b |
| SP-4b | a_t13.py:501-503 | `'With({dn: LookUp(colDiff, k = "nom"), ds: LookUp(colDiff, k = "service")}, If(!IsBlank(dn) \|\| !IsBlank(ds), '` + appel | `With({ixOk: With({dn…, ds…}, If(!IsBlank(dn) \|\| !IsBlank(ds) \|\| !IsBlank(LookUp(colDiff, k = "surface")), idx_maj(…, 'r.Surface', 'frais.Surface'), true))}, UpdateContext({locIdxOk: ixOk}));` | idem |
| SP-4c | a_t13.py:508 | `'". Le journal n\'a pas pu être écrit : « Réécrire le journal » sur la fiche.")); '` | `… sur la fiche.") & If(locIdxOk, "", " Index de recherche non mis à jour : la recherche et les m² par service de cet étage peuvent être faux.")); '` | idem |
| SP-5a | tools/miha_t12.py:1230-1236 | `"ForAll(colUtilApres As u, With({r: IfError(Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), …` (7 lignes) | `Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu)));` puis ForAll avec `fr: LookUp(gIseUti, ID = u.ID)`, contrôle « Modifié », `With({ix: idx_maj(…), okD: IfError(Collect(Details…); true, false)}, Collect(colJournalAttente, …)` | controle_sp SP-5 ; P09 Utilisation 0 |
| SP-5b | tools/miha_t12.py:1239-1242 | `'Avant <> Apres)); Collect(colRes, {Code: u.Code, Ok: true, Note: "écrit"}), '` (4 lignes) | notes « demande Heloise incomplète », « index non mis à jour » ; `+ JOURNAL_ECRIRE +` après le ForAll ; phrase « Journal incomplet… » | idem |
| A6b (= CODE-A6b) | a_t13.py:494 | `"With({frais: LookUp('HEL-ISE', ID = gLocalID), lot: ` | `"Set(gIseFrais, LookUp('HEL-ISE', ID = gLocalID)); With({frais: gIseFrais, lot: ` | P09 Relire 0 |
| SP-6 (= PA-13) | tools/miha_t12.py:1283 | `'Items': "=ForAll(Sort('Liste des projets', Title, SortOrder.Descending), {Value: Title & \" · \" & Description})",` | `… Sort(Filter('Liste des projets', 'Nature de ligne'.Value = \"Projet\"), Title, …` | controle_sp SP-6 |
| SP-11 (24 lectures) | passe finale (`SP/passe_finale_sp.py`) | `ClearCollect(colPoles, 'Liste des pôles')` … (9 formes, 24 occurrences) | `ClearCollect(col, Filter('Liste', <prédicat>))` ; prédicat retenu selon **E-SP4** | contrôleur CODE P04 = 0 |
| SP-12 | réglage Studio (coordinateur) | 18 sources et 7 flux, noms exacts | Données → Supprimer, puis Revérifier tout | vérificateur « Source de données : 0 », formules 0 erreur |

Effets visibles de la liste A, tous dus à la correction d'un défaut :
- Extraction et Pulsion n'ont plus d'état « vide » (SP-1), qui écrivait « Non ».
- 9 lignes de totaux en moins dans « Dossier » (SP-6).
- Les changements « Contrôle d'accès » et « Intrusion » passent dans le groupe sécurité (SP-3).
- Des phrases apparaissent seulement en cas d'échec : index non mis à jour, journal incomplet, « non relu »,
  « modifié entre-temps ».

### B — accord d'Anand nécessaire
- **SP-1, écriture du vide** sur un Oui/Non (`Blank()`). Faire d'abord un essai d'écriture sur une fiche test de
  CHJ/A/N00 ; si l'essai réussit, remettre l'état « vide » pour ces deux champs.
- **SP-5, droits** : griser « Relire et écrire » de l'Utilisation sans droits sur HEL-ISE, la demande Heloise et le
  journal (`DataSourceInfo(…)`). Changement visible pour les utilisateurs sans droits ; il évite la demande orpheline.
- **SP-2, point 5** : griser « Modifier » sans droit de création sur le journal des locaux, et proposer des droits
  « ajout seulement » sur cette liste. Ce serait une modification SharePoint, faite par Anand.
- **SP-8** : coquilles dans des choix SharePoint (« Vestaire », « Utility », « Disptaching Mons »). Proposition de
  données seulement : il faudrait écrire dans les listes.
- **SP-3, compléments** : texte de méthode qui cite encore « Contrôlé » et « Surveillé » (App.Formulas.en.pfx:570) ;
  « Protection électrique » absente de la liste sécurité.

### C — bruit, ne pas corriger
- **SP-13** : `Nom` de « Liste des sites ». Studio l'accepte (0 erreur) ; homonymes de colonnes bien traités.
- **SP-13b** : influences rapprochées par `Local.Value`. Juste tant que la recherche Local affiche Title (relevé T12).
- **SP-10** : aucun index à créer aujourd'hui (consigne K.8).
- **AP** : double lecture des services de l'index (489 lignes).

### D — plus tard
- **SP-7** : lots de l'index par site. D'abord relever en lecture seule le nombre de lignes par Site et Lot ; ensuite lot 3
  et alerte de lecture tronquée (texte prêt : `SP/essai_correctifs.py`, `TRONQ`).
- **Sort par ID** des journaux (LocJournalCharger, ProjetsCharger, ProjExportLire). La table Microsoft limite les ID à
  `=`. Si le tri n'était pas délégué, ce seraient les 2 000 PLUS ANCIENNES lignes qui seraient lues une fois le journal
  au-delà de 2 000 lignes (0 et 2 lignes aujourd'hui). Passer à `'Créé'` et proposer à Anand un index sur Créé quand un
  journal approchera 5 000 lignes.
- **Index à proposer** au-delà de 5 000 éléments : Room_Number (Heloise Details), Projet (journal des projets),
  « Numéro du local GMAO » (HEL-Element).

---

## Annexe : test E-SP4 (lecture seule, une étiquette temporaire, syntaxe FR)
```
"Liste des pôles : " & CountRows('Liste des pôles') & " / " & CountRows(Filter('Liste des pôles'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('Liste des pôles'; StartsWith(Title; ""))) & Char(10) & "Liste des sites : " & CountRows('Liste des sites') & " / " & CountRows(Filter('Liste des sites'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('Liste des sites'; StartsWith(Title; ""))) & Char(10) & "Helora - Business Units : " & CountRows('Helora - Business Units') & " / " & CountRows(Filter('Helora - Business Units'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('Helora - Business Units'; StartsWith(Title; ""))) & Char(10) & "BIM-Garanties : " & CountRows('BIM-Garanties') & " / " & CountRows(Filter('BIM-Garanties'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('BIM-Garanties'; StartsWith(Title; ""))) & Char(10) & "BIM-Entretien : " & CountRows('BIM-Entretien') & " / " & CountRows(Filter('BIM-Entretien'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('BIM-Entretien'; StartsWith(Title; ""))) & Char(10) & "BIM-DataSheet : " & CountRows('BIM-DataSheet') & " / " & CountRows(Filter('BIM-DataSheet'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('BIM-DataSheet'; StartsWith(Title; ""))) & Char(10) & "HEL-Element-Type : " & CountRows('HEL-Element-Type') & " / " & CountRows(Filter('HEL-Element-Type'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('HEL-Element-Type'; StartsWith(Title; ""))) & Char(10) & "HEL-ELEMENT-FILES : " & CountRows('HEL-ELEMENT-FILES') & " / " & CountRows(Filter('HEL-ELEMENT-FILES'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('HEL-ELEMENT-FILES'; StartsWith(Title; ""))) & Char(10) & "REF_Influences_Externes_RGIE_COMPLETE : " & CountRows('REF_Influences_Externes_RGIE_COMPLETE') & " / " & CountRows(Filter('REF_Influences_Externes_RGIE_COMPLETE'; 'Créé' >= Date(2000; 1; 1))) & " / " & CountRows(Filter('REF_Influences_Externes_RGIE_COMPLETE'; StartsWith(Title; "")))
```
Attendu, d'après colonnes_sources.txt : 8, 108, 402, 2, 2, 2, 70, 130, 68 dans la première colonne.

## Résumé (10 lignes)
1. Les 65 avertissements de formules suivent exactement la règle P09 de CODE : LookUp sur une liste dans un With ou un ForAll, Sort(Filter) avec un nom local, paramètre d'UDF, prédicat littéral. Mon « tout délégable » (doc) reste vrai sur le fond, mais ce n'est pas ce que Studio compte.
2. Les 24 de Scr_Etage sont les 4 Sort(Filter(journal ou Heloise, StartsWith(…, k))) de trois copies du même code (OnVisible, eta_btnVoir, eta_btnCharger), deux avertissements chacun ; corrigés par StartsWith sur gEtageVu et gCleEtage (PA-1e = CODE-A6f).
3. PA-1 : risque réel non démontré (test de lecture ID > 2 000 donné) ; le correctif unique de idx_maj est PA-1i (lecture StartsWith globale, copie tenue à jour) avec mes surf_av, surface seule et booléen ; CODE-A6a est à retirer (Set dans un ForAll).
4. SP-1 : le vide sur un Oui/Non n'est pas vérifié ; en A, « vide » est retiré du cycle pour Extraction et Pulsion, avec un filet dans patch_fx ; l'écriture de Blank() passe en B.
5. SP-2 : journal ligne par ligne par une constante JOURNAL_ECRIRE écrite dans les écrans (une UDF qui écrit est refusée par essai_a) ; plus aucune ligne en attente effacée.
6. Les 24 « lignes récupérées » tombent à 0 par une passe finale ClearCollect(col, Filter(liste, prédicat toujours vrai)) ; StartsWith(Title, "") est sûr pour Liste des sites, 'Créé' >= 2000 par défaut ailleurs, à confirmer par le test de comptage E-SP4.
7. Les 18 sources et 7 flux ne sont cités nulle part (21 écrans, App.Formulas, App.OnError, App.OnStart) : retrait sûr, noms exacts seulement.
8. Preuve : regen_sp.sh applique la liste A aux générateurs d'une copie et régénère toute la chaîne. Les 6 essais officiels sont OK, verif_studio aussi, et P09 vaut 0 sur Relire et Utilisation, P04 0.
9. La chaîne doit régénérer v9 (miha_t20) avant miha_t21, sinon les essais T21 échouent (cas de PA/regen.log) ; rounds/T16/F/essai.py échoue déjà sans nos correctifs (périmé : 2 écrans sur 12 identiques à v7).
10. B : écriture du vide, droits sur l'Utilisation et le journal, coquilles de choix. C : Nom, index. D : lots de l'index, Sort par ID des journaux, index futurs.
