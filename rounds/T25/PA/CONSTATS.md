# T25 — Rôle PA (expert Power Apps) — Tour 1 : constats

Profils lus et appliqués à Power Fx : `silent-failure-hunter` (erreurs avalées, replis trompeurs), `code-reviewer`
(seuil de confiance, preuve ligne par ligne, pas de constat fabriqué), `architect` (chemins d'arrivée, contrats entre écrans).
Lu aussi : `rounds/T25/CONSIGNE.md`, leçons 1 à 14 (`rounds/T23/CONSIGNE.md`), `rounds/DECISIONS.md`,
`rounds/T25/data/STUDIO_VERIFICATEUR.md`, `rounds/T25/data/colonnes_sources.txt`, `rounds/T24/TR2.md` (en-tête), `rounds/PLAN_NUIT.md`
(l. 85-110), `docs/T13_journal_sharepoint.md` (l. 1-13).

**Objet analysé** : `rounds/T25/app/` (App.Formulas.en.pfx, 21 écrans, 2 872 contrôles, 29 096 propriétés relues).
Rien n'a été modifié hors de `rounds/T25/PA/`. Aucun générateur touché.

**Scripts (dans ce dossier, lecture seule, relançables)** :
`pa_parse.py` (lecture ligne à ligne des YAML et des formules nommées), `pa_nav.py` et `pa_carte.py` (navigation),
`pa_vars.py` (variables globales, de contexte, collections), `pa_div.py` (divisions et dénominateurs),
`pa_iferror.py` (IfError dont la branche d'erreur ne dit rien), `pa_croise.py` (références entre écrans, noms en double),
`pa_deleg.py` (203 appels aux sources SharePoint ; `--classer` : familles de délégation ; `--croiser fichier` : rapproche une
liste relevée dans Studio), `pa_voir.py` (vue d'un écran). Sorties : `deleg_occurrences.txt`, `deleg_classement.txt`.
Contrôle existant rejoué en lecture : `python3 -B tools/verif_studio.py rounds/T25/app/screens/*.yaml rounds/T25/app/App.Formulas.en.pfx` → « OK ».

**Vérifié sans défaut (pour ne pas y revenir)** :
- 0 référence d'un écran à un contrôle d'un autre écran ; 0 nom de contrôle en double (`pa_croise.py`).
- 0 `Navigate` vers un écran inexistant ; les 21 écrans sont atteignables depuis `Scr_Garde` ; chaque écran a un retour (carte §2).
- 0 globale lue jamais posée ; 8 globales posées jamais lues (= les 8 « variables non utilisées » de Studio, PA-23).
- Divisions : 97 relevées, toutes gardées (constante, `Max(…, 1)`, `If(x = 0, …)` ou dénominateur ≥ 1 par construction :
  `PlaSvgLigne` j, `GeoCoupe` n, `LocPct`, `ProjEcartTexte`, `ProjTaux`, `atl_rectCouv*`, `prj_rectGrMB`, `his_galRub`). Leçon 13 respectée.
- `Ungroup` : 22 emplois (dont 3 dans App.Formulas) ; 20 filtrent les lignes vides ou ne peuvent pas en produire ; 2 défauts (PA-8).
- Couleurs : tout passe par `gPal` sauf l'en-tête (blanc translucide sur la couleur de marque, voulu) et les trois feuilles A4
  (blanches, voulu). Les 36 champs de saisie et 6 listes déroulantes ont `Fill`, `Color`, `BorderColor` explicites.
- Écritures Projets (`pmj_btnEnregistrer`, `prm_btnEnregistrer`) : relecture, contrôle de conflit sur `Modifié`, message d'échec,
  journal rejouable. Écriture de la fiche (`rel_btnEcrire`) : conflit contrôlé, échec HEL-ISE dit, journal rejouable.
- Leçon 11 (TLoc) : les seuls appels `Loc*(ThisItem)` restants sont dans `ltb_galSites` (Items = `LocSitesAvec("")`, non enrichi).

---

## 1. Constats, du plus grave au moins grave

### [PA-1] Index de recherche : les LookUp de mise à jour portent sur la liste entière (6 051 lignes)
- **Gravité** : majeur ; **bloquant si Studio confirme** que ces LookUp ne sont pas délégués (à vérifier en premier).
- **Preuve** : `Scr_Relire.yaml:337` (`rel_btnEcrire.OnSelect`) et `Scr_Utilisation.yaml:566` (`uti_btnGo.OnSelect`) :
  `LookUp('MIHA - Index de recherche', Title = f && Nature = "Service" && Valeur = Trim(…))` (4 LookUp par écriture,
  plus `LookUp(…, Title = f).Lot`), puis `Remove` / `Patch` sur le résultat. Vérificateur : « Scr_Relire 12 (rel_btnEcrire.OnSelect…) »
  (`STUDIO_VERIFICATEUR.md` l. 6). Liste : 6 051 éléments (`colonnes_sources.txt`), limite de l'appli 2 000 (`rounds/T21/CONSIGNE.md` l. 142).
- **Cause** : d'après le tableau Microsoft (`=` sur Texte délégable) ces LookUp devraient être délégués ; mais Studio signale
  12 avertissements de délégation sur Scr_Relire, et `rel_btnEcrire` est la seule formule de l'écran qui lit l'index hors de la
  recherche d'en-tête (déduction non vérifiée : d'après `PLAN_NUIT.md` l. 97, le lot 2, cinq écrans dotés de la même recherche
  d'en-tête, n'a ajouté d'avertissements que sur App.Formulas, Scr_ProjMaj et Scr_Projets). Si Studio a raison, la LookUp ne voit que les 2 000 premières lignes : entrée existante non trouvée
  → doublon créé (`N: 1`) au lieu de `N + 1`, décompte manqué, ligne jamais retirée.
- **Correctif à la source** : `tools/miha_t12.py`, fonction `idx_maj` (l. 1182-1195), seule source des deux écrans
  (appels : `rounds/T13/A/a_t13.py:502` Relire, `tools/miha_t12.py:1233` Utilisation). Lire d'abord les lignes de l'étage, requête
  délégable sur colonne indexée : `ClearCollect(colIdxMaj, Filter('MIHA - Index de recherche', Title = f))` ; puis
  `lot: Coalesce(First(colIdxMaj).Lot, 1)` et, dans `un()`, `LookUp(colIdxMaj, Nature = "{nature}" && Lower(Valeur) = Lower(Trim({av})))`
  (Lower : SharePoint compare sans casse, une collection avec casse). `Remove` / `Patch` gardent la liste pour cible avec
  l'enregistrement `x` de la collection (il porte l'ID). Nom `colIdxMaj` libre dans l'appli (vérifié : absent).
- **Effet visible** : aucun. Une requête au lieu de cinq par écriture.
- **Critère d'acceptation** : (1) Studio, Vérificateur > Formules : plus d'avertissement de délégation sur `rel_btnEcrire.OnSelect`
  ni `uti_btnGo.OnSelect` ; (2) changer le service d'un local d'un étage dont les lignes d'index ont un ID > 2 000 : l'entrée de
  l'ancien service perd 1 (ou disparaît si N = 1), celle du nouveau gagne 1 ; aucune entrée en double
  (`Filter(index, Title = étage)` : couples Nature + Valeur uniques).
- **Risque de régression** : faible ; la comparaison passe de « sans casse » (SharePoint) à `Lower` local (équivalent). Aucun essai
  n'interroge `idx_maj` (grep « idx_maj » dans les essais : aucun).

### [PA-2] Index de recherche : toute erreur de mise à jour est avalée sans message
- **Gravité** : majeur.
- **Preuve** : `tools/miha_t12.py:1194` : `… RemoveIf(colIdxLus, …); true, false)` ; formule rendue dans `Scr_Relire.yaml:337` et
  `Scr_Utilisation.yaml:566` (repli `false`, rien d'autre). Le message final (« n changements écrits dans HEL-ISE et au journal. »)
  ne parle pas de l'index.
- **Cause** : `IfError(…, true, false)` dont le résultat n'est lu nulle part. Cas réel : utilisateur autorisé sur HEL-ISE mais pas
  sur la liste d'index, liste limitée, réseau.
- **Correctif à la source** : `idx_maj` : repli `Set(gIdxErreur, FirstError.Message); false` et `Set(gIdxErreur, "")` en tête ;
  aux deux appels (a_t13.py:502 et miha_t12.py:1233), ajouter au message final
  `& If(IsBlank(gIdxErreur), "", " Index de recherche non mis à jour (" & gIdxErreur & ") : la recherche et les m² par service de cet étage peuvent être faux.")`.
- **Effet visible** : une phrase de plus dans le bandeau, seulement en cas d'échec.
- **Critère** : avec un compte sans droit d'écriture sur « MIHA - Index de recherche » (ou en simulant `Error()` dans `un()` sur une
  copie), écrire un changement de service : le bandeau dit que l'index n'est pas à jour ; sans erreur, message inchangé.
- **Risque** : nouvelle globale `gIdxErreur` à ajouter aux listes de contrats des essais T13/T14 si elles énumèrent les globales.

### [PA-3] Index de recherche : m² par service faux après une modification de surface
- **Gravité** : majeur (résultat faux à l'écran « Services » du tableau de bord des locaux).
- **Preuve** : `tools/miha_t12.py:1186-1191` : décrément `M2: Coalesce(x.M2, 0) - Coalesce({surf}, 0)` avec `surf = 'r.Surface'`
  (a_t13.py:502), c'est-à-dire la surface APRÈS écriture ; et `idx_maj` n'est appelé que si le nom ou le service change
  (`If(!IsBlank(dn) || !IsBlank(ds), …)`, `Scr_Relire.yaml:337`). Les m² par service du tableau viennent de ces M2
  (`LocServicesCharger`, `App.Formulas.en.pfx:631`, `M2: Sum(g.G, M2)`).
- **Cause** : (a) surface seule modifiée → M2 de l'index inchangé ; (b) service et surface modifiés ensemble → l'ancien service
  perd la nouvelle surface au lieu de l'ancienne.
- **Correctif à la source** : `idx_maj(code, av_nom, ap_nom, av_serv, ap_serv, surf_av, surf_ap)` : décrément avec `surf_av`,
  incrément avec `surf_ap`, et branche « même service, même nom, surface changée » : `Patch(x, {M2: Coalesce(x.M2, 0) - Coalesce(surf_av, 0) + Coalesce(surf_ap, 0)})`
  pour l'entrée Service et l'entrée Nom. Relire (a_t13.py:502) : `surf_av = "frais.Surface"`, `surf_ap = "r.Surface"`, et condition
  d'appel élargie à `|| !IsBlank(LookUp(colDiff, k = "surface"))`. Utilisation (miha_t12.py:1233) : `'r.Surface', 'r.Surface'`.
- **Effet visible** : les m² par service suivent les modifications faites dans MIHA ; l'écart « index / Business Units » cesse de croître.
- **Critère** : local de 20 m² du service S ; saisir 25 ; après écriture, M2 de l'entrée (étage, Service, S) a +5 ; changer service
  S → T et surface 25 → 30 : S perd 25, T gagne 30.
- **Risque** : faible ; ne corrige pas la dérive passée (constat 19 de `colLocDefauts` : index calculé au 09/12, « tenu à jour par
  MIHA seulement »). K.5 : les m² par service viendront du flux de nuit ; ce correctif reste utile jusque-là.

### [PA-4] Fiche du local : « Aucun élément », « aucune encodée » et projet d'un autre local après une lecture en échec
- **Gravité** : majeur (information fausse, sans signal).
- **Preuve** : `Scr_Local.yaml:5` (OnVisible, même code dans `loc_btnExtra.OnSelect:954` et `loc_btnVoir.OnSelect:970`) :
  `IfError(ClearCollect(colElem, …); Set(gElemCle, gCleLocal); …, Clear(colElem); Set(gElemCle, ""))` (idem `colInfl`) et
  `IfError(Set(gProjet, … LookUp('Liste des projets', ID = gProjetID)); …, Set(gProjCle, ""))` : aucun `gMsg`.
  Tuiles : `loc_lblNElem.Text:803` `If(IsEmpty(colElem), "Aucun élément dans HEL-Element", …)` ; `loc_lblNInfl.Text:723`
  `If(n = 0, t & " familles RGIE, aucune encodée", …)`. Si `Set(gProjet, …)` échoue, `gProjet` garde le projet du local précédent,
  lu ensuite pour « pstat », « pdesc », N° FM de la fiche (`ClearCollect(colFiche, With({l: gLoc, pr: gProjet}, …))`).
  La tuile Historique, elle, distingue « journal non lu » (`gJourCle`) : le modèle existe.
- **Correctif à la source** : `rounds/T14/F/optim.py` l. 144-150 (bloc `Concurrent` de la fiche) : replis
  `Clear(colElem); Set(gElemCle, ""); Set(gMsg, "Éléments non lus : rouvrez le local.")`, idem influences, et
  `Set(gProjet, Blank()); Set(gProjCle, ""); Set(gMsg, "Projet du local non lu.")` ; `rounds/T13/A/a_t13.py` l. 309 (`t_elem`) et l. 165
  (tuile influences) : tester d'abord `gElemCle <> gCleLocal && IsBlank(gCharge)` → « Éléments non lus », `gInflCle <> gCleLocal`
  → « Influences non lues ».
- **Effet visible** : en cas d'échec seulement, un message et une tuile « non lus » au lieu de « aucun ».
- **Critère** : couper le réseau (outils du navigateur, hors ligne) puis ouvrir un local ayant des éléments : la tuile ne dit plus
  « Aucun élément » ; la rubrique Projet est vide, pas celle du local précédent.
- **Risque** : `rounds/T14/F/essai.py:198` compte la chaîne `'Set(gProjCle, gCleLocal), Set(gProjCle, ""))' == 3` et
  `rounds/T16/F/essai.py:521-523` attend les textes des tuiles : attentes à mettre à jour.

### [PA-5] Local inexistant : fiche vide « à compléter » sans aucun message
- **Gravité** : majeur (état incohérent : un local absent ressemble à un local vide).
- **Preuve** : `Cible` (`App.Formulas.en.pfx:248`) accepte tout numéro de 1 à 4 chiffres sans vérifier qu'il existe
  (`Local: NumLocal(t)`), puis `Navigate(Scr_Local)` (toutes les recherches d'en-tête, ex. `Scr_Pole.yaml:465`). Sur Scr_Local :
  `Set(gLoc, LookUp(colLocaux, Title = gCleLocal))` vide → titre `loc_lblTitre.Text:68` « 999 · sans nom », 30 champs « à compléter »,
  Modifier, Influences et Éléments grisés (`IsBlank(gLocalID)`, l. 173, 764, 843), sans explication. Même chose depuis l'historique
  d'étage pour un code disparu (`eta_btnHist.OnSelect:1138`).
- **Correctif à la source** : fin de la branche « relecture » de `Scr_Local.OnVisible` et de `loc_btnVoir` (`rounds/T13/A/a_t13.py`
  `scr_local`, l. 206 et suivantes, chaîne reprise par `rounds/T14/F/optim.py`) :
  `If(IsBlank(gLoc) && !IsBlank(gNav.Local), Set(gMsg, "Le local " & gCleLocal & " n'existe pas dans HEL-ISE (" & CountRows(Filter(colLocaux, StartsWith(Title, gEtageVu))) & " locaux lus à cet étage)."))`.
- **Effet visible** : un message dans le bandeau existant (`loc_rectMsg`, `loc_lblMsg`), seulement dans ce cas.
- **Critère** : sur l'étage CHJ/A/N00, taper « 999 » dans « Aller à » : le bandeau dit que le local n'existe pas ; un local réel :
  aucun message.
- **Risque** : nul hors de ce cas.

### [PA-6] Rail : sur 5 sous-écrans des Locaux, choisir un autre métier ne fait que changer l'étiquette
- **Gravité** : majeur (bouton sans effet visible, état incohérent).
- **Preuve** : `ele_btnRailM.OnSelect:1350` (et `…RailO`), `his_btnRailM:1638`, `inf_btnRailM:1377`, `rel_btnRailM:1070`,
  `uti_btnRailM:1205` : dernière branche `Set(gNav, Patch(gNav, {Metier: ThisItem.Cle}))`, sans `Navigate` ni dialogue (ces écrans
  n'ont pas les 15 contrôles `*_dlg*`, `pa_nav.py`). Le fil (`inf_lblFil0.Text:799` `LookUp(MenuMetiers, Cle = gNav.Metier).Titre`) et le
  rail affichent alors « Sécurité incendie » au-dessus des influences externes d'un local. Sur Coupe, Étage et Local, le même clic
  ouvre le dialogue « Rester sur … » qui mène à la coupe (H.2 : « le site reste choisi quand on change de métier »).
- **Cause** : `tools/miha_t12.py:340-344` `choix_metier(dialogue=False)`, prévu pour Pôle et Site (où `gNav.Site` est vide), réutilisé
  pour des écrans où le site est choisi : `rounds/T13/B/t13b.py:245` (Éléments), `rounds/T16/F/t16.py:514` (Historique),
  `rounds/T13/A/a_t13.py:481` (Influences) et `:575` (Relire), `tools/miha_t12.py:1300` (Utilisation).
- **Correctif à la source** : `choix_metier(mode)` avec un 3e mode « coupe » : fin `Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None)` ;
  `rail(P, 'true', 'coupe')` aux 5 appels. Ne pas changer `choix_metier(False)` (assertion `rounds/T20/F/t20.py:186`).
- **Effet visible** : sur ces 5 écrans, choisir un autre métier ouvre la coupe du site avec ce métier (comme « Rester sur » ailleurs).
- **Critère** : Local → Influences → rail « Sécurité incendie » : la coupe du site s'ouvre, accès « Incendie : en préparation ».
- **Risque** : faible ; sur Relire, une relecture en cours est quittée comme par le fil d'Ariane.

### [PA-7] Page de garde : revient seule vers le choix du pôle 2,6 s après un retour par la marque
- **Gravité** : majeur (comportement visible contraire à l'intention écrite dans le générateur).
- **Preuve** : `Scr_Garde.yaml:186` (et 206, 226, 246, 266) : `gar_btnM_locaux.OnSelect` = `… If(n = 3, Navigate(Scr_Pole, …))` sans
  `Set(gGardeAuto, true)` ; seule la tuile Projets le pose (l. 286). `gar_tmrMin.OnTimerEnd:171` : `If(n = 3 && !gGardeAuto, Set(gGardeAuto, true); … Navigate(Scr_Pole …))`.
  Commentaire du générateur (`tools/miha_t12.py:454`) : « au retour par la marque, la garde reste et sert de choix du métier ».
- **Scénario** : chargement terminé, l'utilisateur clique « Locaux » avant la fin de la minuterie (≤ 2,6 s) → `gGardeAuto` reste faux ;
  plus tard, clic sur la marque MIHA (17 écrans, `*_btnMarque`) → la garde s'affiche puis repart seule vers Scr_Pole.
- **Correctif à la source** : `tools/miha_t12.py:459-460` (`scr_garde`, `sel` des métiers) :
  `If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))`, comme la tuile Projets.
- **Effet visible** : la garde reste affichée au retour (« PRÊT · CHOISISSEZ UN MÉTIER »).
- **Critère** : ouvrir l'appli, cliquer « Locaux » dès « PRÊT » ; revenir par la marque : la garde reste plus de 10 s.
- **Risque** : `rounds/T20/A/essai_a.py` contient la chaîne `Set(gGardeProjets, false)` : vérifier son attente.

### [PA-8] Leçon 12 non appliquée : lignes vides dans le détail d'un élément et dans le filtre « Année »
- **Gravité** : majeur (détail d'un élément : lignes « à compléter » sans libellé sous « Documents · aucun », cas courant) ;
  mineur pour l'historique.
- **Preuve** : `ele_galDet.Items:476` : `Ungroup(Table({r: …}, {r: ForAll(docs, …)}, {r: Filter(Table({… "Listing du local" …}), nl = 1)}, {r: …}), r)`
  sans filtre : pas de PDF → 1 ligne vide, pas de listing → 1 ligne vide ; une ligne vide a `typ` vide, donc
  `ele_lblDetV.Visible:527` (`ThisItem.typ <> "titre"`) vrai et `ele_lblDetV.Text:512` `Coalesce(ThisItem.v, "à compléter")` affiche
  « à compléter » sans libellé (`ele_lblDetL.Text:494` = `ThisItem.l` vide). `his_galAn.Items:483`
  `Ungroup(Table({r: Table({k: "", L: "Toutes"})}, {r: ForAll(Sort(Distinct(colHist, An), …))}), r)` : historique vide → puce vide,
  marquée choisie par `his_rectAn.Visible:535` (`Coalesce(gHistF.An, "") = ThisItem.k`).
- **Correctif à la source** : `rounds/T13/B/t13b.py:129-150` (`lignes`) : `Ungroup(Filter(Table(…), !IsEmpty(r)), r)` ;
  `rounds/T16/F/t16.py:417` (`an_items`) : même forme.
- **Effet visible** : les lignes et la puce vides disparaissent.
- **Critère** : un élément sans PDF ni listing : sous « Documents · aucun », aucune ligne ; un local sans historique : une seule puce « Toutes ».
- **Risque** : nul ; relancer `rounds/T16/F/essai.py` et l'essai de T13 B s'il compte les lignes.

### [PA-9] Saisie en cours non protégée : recherche, fil d'Ariane, marque et rail restent actifs
- **Gravité** : mineur (perte silencieuse de saisies non écrites).
- **Preuve** : pendant `locEdit`, seuls `loc_btnRetour`, `loc_btnL`, `loc_btnT*` sont désactivés (`Scr_Local.yaml:64, 282, 763, 842, 923`) ;
  `loc_txtAller` (l. 1302) → `Select(loc_btnVoir)` recharge `colFiche` (`UpdateIf(colFiche, true, {e: v})`, l. 970) avec `locEdit`
  resté vrai : la fiche d'un autre local s'affiche en mode édition, les saisies du premier sont perdues sans avertissement.
  `loc_btnFil0..3`, `loc_btnMarque`, rail : idem via `Navigate`. Même schéma sur Scr_Influences (`inf_btnRetour.DisplayMode:64` seul).
- **Correctif à la source** : `tools/miha_t12.py` `entete()` (et `rail()`) : paramètre `verrou` → `DisplayMode: If(locEdit, Disabled, Edit)`
  sur `*_txtAller`, `*_btnFil*`, `*_btnMarque`, `*_btnRail*` pour Scr_Local et Scr_Influences (appels `rounds/T13/A/a_t13.py` l. 206 et 380).
- **Effet visible** : ces commandes grisées pendant une modification (comme « Retour » aujourd'hui) : changement visible signalé.
- **Critère** : Modifier, saisir une surface, taper un code dans « Aller à » : impossible tant qu'on n'a pas Annulé ou Relu.
- **Risque** : faible ; vérifier l'ordre de tabulation (rôle AP).

### [PA-10] Journal et justificatifs d'un projet : filtre sur `Projet.Id`, délégation à vérifier
- **Gravité** : mineur aujourd'hui (2 lignes de journal, 4 fichiers) ; vrai risque au-delà de 2 000 lignes si non délégué.
- **Preuve** : `ProjOuvrir` (`App.Formulas.en.pfx:476`) : `Filter('Journal des modifications des projets', Projet.Id = idSp)` et
  `Filter('Exports MIHA', Projet.Id = idSp)`. Vérificateur : « App.Formulas 4, Scr_ProjMaj 4, Scr_Projets 4 » apparus avec le lot 2
  (`PLAN_NUIT.md` l. 97-98 : « le journal peut dépasser 2000 lignes »). La documentation Microsoft déclare délégable un `=` sur le
  sous-champ d'un type complexe ; Studio peut pourtant le signaler.
- **Correctif** : d'abord vérifier (§4, `pa_deleg.py --croiser`). Si confirmé : `rounds/T21/F/t21_a.py` l. 357 (`ProjOuvrir`) :
  filtrer le journal par `StartsWith(Title, num & " · ")` (Title = `c.Num & " · " & c.Champ`, `Scr_ProjMaj.yaml:1650`) ; index sur
  Title à PROPOSER au rôle SP (aucune modification de liste).
- **Effet visible** : aucun. **Critère** : plus d'avertissement sur `ProjOuvrir` ; un projet dont les lignes ont un ID > 2 000 les montre.
- **Risque** : Title saisi par MIHA seulement (lignes antérieures à vérifier : 2 lignes de test).

### [PA-11] Lectures plafonnées à 2 000 lignes sans contrôle (aujourd'hui sous le plafond)
- **Gravité** : mineur (bruit aujourd'hui, risque à terme).
- **Preuve et volumes** (`colonnes_sources.txt`, `docs/T13_journal_sharepoint.md:6`) :
  `ForAll('HEL-Element', …)` (`Scr_Elements.yaml:5`, `ele_lblVoisin:625`, 128 él., ForAll non délégable) ;
  `ForAll(Sort('Liste des projets', …))` (`uti_ddDossier.Items:456`, 276) ; `ClearCollect(colElFich, 'HEL-ELEMENT-FILES')` (130) ;
  `Filter(PRISME, 'Est le dernier'.Value = "Oui")` (312 fichiers) ; recherche d'en-tête `Filter(index, Site = ks && Lot = 1|2)` (5 562 noms
  répartis par site et lot, répartition non relevée) et `Filter(index, Nature = "Service")` (489) ; étage
  `Filter('HEL-ISE', StartsWith(Title, k))` (201 lignes pour CHJ/A/N00, `rounds/T10/CONSIGNE.md:13`). Seuls `LocCharger`,
  `LocServicesCharger`, `ProjetsCharger`, `LocJournalCharger` comparent à `ProjLimiteLignes`. `Tronquee()` prévue en T10
  (`rounds/T10/ARBITRAGE.md:33`) n'existe plus dans l'appli.
- **Correctif** : même garde que `LocServicesCharger` (`CountRows(col) >= ProjLimiteLignes` → message) dans la recherche d'en-tête
  (`tools/miha_t12.py`, construction de `*_txtAller.OnChange`) et à la lecture d'étage (`rounds/T15/F/t15.py:88` `ETAGE_LIT`,
  `tools/miha_t12.py:676`). Relever le nombre de lignes par site et lot (rôle SP, lecture REST).
- **Effet visible** : aucun tant que les listes restent sous le plafond. **Critère** : sur une copie, `ProjLimiteLignes = 50` :
  la recherche « CHJ chambre » et l'étage CHJ/A/N00 affichent l'avertissement. **Risque** : faible.

### [PA-12] Coupe et étage : étages absents des Business Units proposés, « N00 » imposé — à vérifier
- **Gravité** : mineur, à vérifier sur les données.
- **Preuve** : `cou_galEtages.Items:563` et `cou_galNiv.Items:88` : `Sequence(r.RangMax - r.RangMin + 1)` : tous les rangs entre min et max,
  existants ou non ; `eta_galNiv.Items:190` lit, lui, les seuls niveaux réels (`r.Niveaux`). Étage d'arrivée par défaut :
  `If(RangMin <= 0 && RangMax >= 0, "N00", CodeEtage(RangMax))` (`eta_ddBloc.OnChange:184`, `ltb_btnCoupe:1107`, `Cible` l. 248).
- **À vérifier dans Studio** : dans le panneau Variables, `gBlocs` d'un grand site (CHJ) : comparer pour chaque bloc
  `RangMax - RangMin + 1` au nombre d'étages entiers de `Niveaux` ; si un bloc a un trou ou pas de N00, cliquer l'étage manquant :
  liste vide sans explication.
- **Correctif si confirmé** : `cou_galEtages` / `cou_galNiv` : `Dans: d && ("|" & c & "|") in t.nv` (générateur : `rounds/T13/B/t13b.py`,
  coupe par case) ; étage par défaut = premier niveau réel de `Niveaux` contenant « N00 » sinon le plus haut.
- **Effet visible** : cases d'étages inexistants grisées. **Risque** : rendu de la coupe à revoir (rôle AP).

### [PA-13] « Dossier » du changement d'utilisation : lignes de totaux possibles dans la liste — à vérifier
- **Gravité** : mineur.
- **Preuve** : `uti_ddDossier.Items:456` `ForAll(Sort('Liste des projets', Title, SortOrder.Descending), {Value: Title & " · " & Description})`
  sans filtre ; la liste a une colonne `Nature de ligne` (Projet / Sous-total site / Total bassin) que `ProjetsCharger` filtre
  (`'Nature de ligne'.Value = "Projet"`, l. 475).
- **À vérifier** : `CountRows(Filter('Liste des projets', 'Nature de ligne'.Value <> "Projet"))` dans une étiquette temporaire.
- **Correctif** : `tools/miha_t12.py:1282` : `Filter('Liste des projets', 'Nature de ligne'.Value = "Projet")` dans le Sort (supprime aussi
  le ForAll sur la source si l'on passe par `colProj` quand il est chargé). **Effet** : la liste ne montre que des projets. **Risque** : nul.

### [PA-14] Changement d'utilisation : renommage de la demande avalé, journal non rejouable
- **Gravité** : mineur.
- **Preuve** : `Scr_Utilisation.yaml:566` : `IfError(Patch('Heloise - Room Change Request', dem, {Item_ID: num}), false)` (la demande peut rester
  « MIHA » alors que les détails portent `M00xx`) ; journal écrit par `Collect(…)` direct, repli `Note: "écrit, trace incomplète"` sans
  `colJournalAttente` (contrairement à Relire, `loc_lblRejouer`).
- **Correctif** : `tools/miha_t12.py` `scr_utilisation` (l. 1198-1240) : repli du renommage → `Set(gMsg, …)` ; lignes de journal en échec →
  `Collect(colJournalAttente, …)` pour « Réécrire le journal » sur la fiche. **Effet** : message en cas d'échec. **Risque** : faible.

### [PA-15] Tableau de bord des locaux : aucune entrée du rail n'est marquée, branches « tdblocaux » mortes
- **Gravité** : mineur.
- **Preuve** : `MenuMetiers` (`App.Formulas.en.pfx:210-219`) n'a plus `tdblocaux` (`tools/t23_phase1.py` l. 1-12) ; or
  `ltb_fondRailM.Fill:4297` etc. testent `ThisItem.Cle = "tdblocaux"` (jamais vrai) et `pol_btnRailM:831`, `cou_btnRailM:1479`,
  `ltb_btnRailM:4330` gardent une branche morte. Sur le tableau, « Locaux » du rail renvoie au choix du pôle.
- **Correctif** : `tools/t23_phase1.py` : tant que l'entrée n'est pas remise, réécrire dans Scr_LocauxTB `ThisItem.Cle = "tdblocaux"` →
  `ThisItem.Cle = "locaux"` dans les propriétés de mise en évidence (pas dans `OnSelect`). **Effet visible** : « Locaux » marqué sur le tableau.
- **Risque** : `rounds/T23/B/controle_t23b.py:246` attend 9 entrées de rail : à adapter.

### [PA-16] Étage : le mode « Services » choisi sur la coupe reste collé
- **Gravité** : mineur.
- **Preuve** : `gEtageMode` posé seulement par `cou_btnAcces.OnSelect:542` ; lu par Scr_Etage (`eta_galServices.Visible:827`,
  `eta_galHist.Visible:989`, `gHistLire` l. 5). Arrivées par la recherche, le tableau de bord (`ltb_btnLieu:1907`…), le fil du local
  (`loc_btnFil3`) : le mode précédent reste ; `eta_lblServEff` (« Tout afficher ») ne remet que `locService`. Aucun bouton de l'étage
  ne revient au mode Locaux.
- **Correctif** : `rounds/T15/F/t15.py` (l. 238) : poser `Set(gEtageMode, "locaux")` dans les `Navigate(Scr_Etage…)` qui ne viennent
  pas de la tuile Services (ou un bouton « Locaux / Services » sur l'étage : changement visible). **Risque** : faible.

### [PA-17] Éléments : « 0 locaux ont des éléments » si la liste des codes n'a pas pu être lue
- **Gravité** : mineur. **Preuve** : `Scr_Elements.yaml:5` `IfError(ClearCollect(colElCodes, ForAll('HEL-Element', …)); Set(gElCodesLu, true), Clear(colElCodes); false)` ;
  `ele_lblVideTexte.Text:569` `CountRows(Distinct(colElCodes, Code)) & " locaux ont des éléments"`.
- **Correctif** : `rounds/T13/B/t13b.py:58` (`CODES`) et `rounds/T14/F/optim.py:261, 268` : texte conditionné à `gElCodesLu`.
  **Effet** : « liste des autres locaux non lue » au lieu de « 0 ». **Risque** : nul.

### [PA-18] « Valeur normale » appliquée à une famille sans valeur normale — à vérifier
- **Gravité** : mineur. **Preuve** : `inf_lblNormales.OnSelect:113` : `n = First(Sort(Filter(colRefInfl, CodeFamille = a.Fam && EstValeurNormale.Value = "Oui"), …))`
  puis `Patch(…, {eRef: n.ID, …})` sans tester `IsBlank(n)` : `eRef` vide ≠ 0 → ligne « changée » vers « · », puis
  `Patch(… InfluenceSelectionnee: {Id: ref.ID …})` avec `ref` vide à l'écriture (refusée, comptée « non écrite »).
- **À vérifier** : `Filter(Distinct(colRefInfl, CodeFamille), CountIf(colRefInfl, CodeFamille = Value && EstValeurNormale.Value = "Oui") = 0)`.
- **Correctif** : `rounds/T13/A/a_t13.py:437` : `ForAll(Filter(colTmpFam, …) …, If(!IsBlank(n), Patch(…)))` et compter les familles réellement mises.

### [PA-19] Chargements : pas de délai maximal sur la garde ; garde-fou de 60 s qui libère l'écran pendant une lecture
- **Gravité** : mineur. **Preuve** : `gar_tmrMin.Repeat` (`Scr_Garde.yaml:168`) : si une lecture ne rend ni succès ni erreur, « CHARGEMENT »
  reste sans « Réessayer » (visible seulement si `gE1 || gE2 || gE3`). `*_tmrCharge` (ex. `Scr_Pole.yaml:1041-1054`) : `Set(gCharge, "")` après
  60 s, alors que l'onglet Services dure « ~1 min dans Studio » (CONSIGNE) : le voile tombe et l'écran redevient cliquable pendant la lecture.
- **Correctif** : `tools/miha_t12.py` `scr_garde` : afficher « Réessayer » aussi quand `DateDiff(gT0, Now(), TimeUnit.Seconds) > 30` (minuterie) ;
  garde-fou : passer à 120 s ou, mieux, réduire la durée de `LocServicesCharger` (rôle AP). **Risque** : faible.

### [PA-20] Mise à jour d'un projet : variables de contexte posées seulement par `Navigate` (règle 6)
- **Gravité** : mineur (fragilité au collage, aucune erreur aujourd'hui).
- **Preuve** : `locMajMode`, `locMajProjet`, `locMajRetour` lues sur Scr_ProjMaj (ex. `pmj_lblTitre.Text:12`) mais absentes de son
  `UpdateContext` (`Scr_ProjMaj.yaml:5`) ; posées par 4 `Navigate` (`fil_btnPoser:2128`, `pla_btnPoserSans:2046`, `prj_btnVuMaj:3684`,
  `prj_btnVuDepot:3797`). Même cas qu'en T22 (`locMsgErr` « inconnu » au collage, `PLAN_NUIT.md` l. 95).
- **Correctif** : `rounds/T21/F/t21_a.py:1720-1721` : ajouter `locMajMode: Coalesce(locMajMode, "maj"), locMajProjet: Coalesce(locMajProjet, ""), locMajRetour: Coalesce(locMajRetour, "")`.
  **Effet** : aucun. **Risque** : nul.

### [PA-21] `colBU.Bloc` n'est lu que dans la fonction `BlocsDe` (leçon 10) — à vérifier
- **Gravité** : mineur (aujourd'hui la coupe fonctionne). **Preuve** : `BlocsDe` (`App.Formulas.en.pfx:235`) lit `colBU.Bloc` ; aucune
  propriété d'écran ne lit `colBU.Bloc` (seul `pol_galPoles.Items:41` lit `Pôle`, `Etage`, `Site`). Leçon 10 : une collection chargée sur un
  écran n'a pas les colonnes lues seulement dans une fonction.
- **À vérifier dans Studio** : Variables > Collections > `colBU` : la colonne Bloc est-elle remplie ? Si oui, constat clos (la leçon ne
  s'applique pas ici) ; si une future refonte retire `pol_galPoles`, la recontrôler.

### [PA-22] Retour au tableau sur la coupe : drapeau jamais remis à faux hors du bouton
- **Gravité** : bruit (le bouton mène bien au tableau). **Preuve** : `gLtbDepuisTB` posé par `ltb_btnCoupe`, `ltb_btnLieuEt` ; remis à faux
  seulement par `cou_btnTdb.OnSelect:345`. Après un détour (Garde → Pôle → même site), le bouton réapparaît. Déjà noté en T24 (TR2, en-tête).

### [PA-23] 8 variables posées jamais lues (= « Variable non utilisée : 8 » de Studio)
- **Gravité** : bruit, sauf perte d'information. **Preuve** (`pa_vars.py`) : `gAnim`, `gMsCarte`, `gMsEl`, `gEtageOk`, `gMsEtage`, `gMsCharge`,
  `gProjJustifPartiel`, `gProjExportLu`. `gProjJustifPartiel` (justificatifs lus en partie) et `gEtageOk` sont calculés mais jamais montrés.
- **Correctif** : soit les afficher (`ProjFraicheurAide` pour `gProjJustifPartiel`), soit retirer les `Set` (générateurs : `rounds/T21/F/t21_a.py`
  `ProjetsCharger` l. 350 ; `rounds/T15/F/t15.py:88` pour `gEtageOk` ; mesures `gMs*` : `tools/miha_t1x.py`). Décision coordinateur.

### [PA-24] Erreurs d'exécution réelles non relues : `colErreurs` (33 lignes) et `App.OnError` hors dépôt
- **Gravité** : mineur (méthode) ; c'est la seule source des erreurs réellement survenues.
- **À faire dans Studio** : ajouter une étiquette temporaire `Concat(colErreurs, Écran & " | " & Contrôle & " | " & Propriété & " | " & Message, Char(10))`
  (noms de colonnes à lire dans App.OnError), copier le texte dans `rounds/T25/data/colErreurs.txt`, puis rapprocher de ce fichier (§1).
  Copier aussi `App.OnError` dans `rounds/T25/data/` pour qu'il soit régénéré avec le reste.

### [PA-25] Avertissements de délégation (65) : classement — voir §4
- **Gravité** : bruit pour l'essentiel ; vrais risques ou à vérifier : PA-1, PA-10, PA-11.

---

## 2. Carte de navigation (Navigate et Back, relevés par `pa_carte.py`)

Commun à 17 écrans (tous sauf Garde, Bordereau, FicheInfl, HistA4) : **marque** → Scr_Garde ; **recherche d'en-tête** → Scr_Coupe,
Scr_Etage ou Scr_Local selon la saisie (sur Coupe, Étage, Local : rechargement sur place) ; **résultat de recherche** → Scr_Etage
(filtre service ou nom) ; **rail** → Scr_Projets (« Projets »), sinon change le métier (voir PA-6). Projets : le rail mène à Scr_Pole.

| Écran | Mène à (contrôle) | Retour |
|---|---|---|
| Scr_Garde | Scr_Pole (5 tuiles métiers, minuterie, Réessayer) ; Scr_Projets (tuile Projets, minuterie si Projets choisi) | — (écran de départ) |
| Scr_Pole | Scr_Site (`pol_btnPole`) ; Scr_LocauxTB (`pol_btnTdb`, Locaux seulement) | marque |
| Scr_Site | Scr_Coupe (`sit_btnTuile`, `sit_btnSans`) | fil → Pôle |
| Scr_Coupe | Scr_Etage (`cou_btnAcces` : Locaux ou Services) ; Scr_LocauxTB (`cou_btnTdb`, si venu du tableau) ; Scr_Site (dialogue « Choisir un autre site ») | fil → Pôle, Site |
| Scr_Etage | Scr_Local (`eta_btnLigne`, `eta_btnHist`) ; Scr_Utilisation (`eta_btnUtil`) ; Scr_Coupe (`eta_btnSite`, dialogue) | fil → Pôle, Site, Coupe |
| Scr_Local | Scr_Influences, Scr_Elements, Scr_Historique (tuiles) ; Scr_Relire (`loc_btnAction`) | `loc_btnRetour` → Étage ; fil |
| Scr_Influences | Scr_FicheInfl (`inf_btnFiche`) ; Scr_Relire (`inf_btnAction`) | `inf_btnRetour` → Local ; fil |
| Scr_FicheInfl (A4) | — | `fic_btnRetour` → Influences |
| Scr_Elements | Scr_Bordereau (`ele_btnListing`) ; autre local (`ele_lblVoisin`, même écran) | `ele_btnLocal` → Local ; fil |
| Scr_Bordereau (A4) | — | `bor_btnRetour` → Éléments |
| Scr_Historique | Scr_HistA4 (`his_btnImprimer`) | `his_btnLocal` → Local ; fil |
| Scr_HistA4 (A4) | — | `ha4_btnRetour` → Historique |
| Scr_Relire | Scr_Local ou Scr_Influences après écriture (`rel_btnEcrire`) | `rel_btnRevenir` (saisie gardée) ; fil |
| Scr_Utilisation | — | `uti_btnRetour` = `Back()` (seule entrée : Étage) ; fil |
| Scr_LocauxTB | Scr_Coupe (`ltb_btnCoupe`, `ltb_btnLieuEt`) ; Scr_Etage (`ltb_btnLieu`, `ltb_btnCor`, `ltb_btnChg`, `ltb_btnRE`) | fil → Pôle ; rail |
| Scr_Projets | Scr_ProjAtlas, Scr_ProjPlanning, Scr_ProjFile (onglets, `prj_btnVuRetour`, `prj_btnGr*`) ; Scr_ProjMaj (`prj_btnVuMaj`, `prj_btnVuDepot`) ; Scr_ProjParam (`prj_btnParam`) | rail → Pôle |
| Scr_ProjAtlas / Planning / File | les trois autres vues (onglets) ; Scr_Projets (ligne → vue du projet, retour mémorisé `locRetour`) ; Scr_ProjParam ; Scr_ProjMaj (Planning `pla_btnPoserSans`, File `fil_btnPoser`) | onglet Pilotage |
| Scr_ProjMaj | Scr_Projets (`pmj_btnEnregistrer` réussi, `pmj_btnAnnuler`, `pmj_btnRetour`, `pmj_btnDeRetour`) avec `locProjet`, `locRetour` | idem |
| Scr_ProjParam | Scr_Projets (`prm_btnRetour`, « Revenir au pilotage ») | idem |

Entrées par écran (`pa_nav.py`) : Scr_LocauxTB n'est atteint que par la tuile de Scr_Pole et le retour de la coupe (l'entrée de rail a été
retirée : `tools/t23_phase1.py`) ; Scr_Utilisation seulement depuis Scr_Etage ; Scr_Relire depuis Local et Influences ; les trois A4 depuis
leur écran parent. Aucun écran orphelin, aucun cul-de-sac.

---

## 3. Parcours des modules (entrée, chargement, actions, états vides et erreurs)

- **Garde** : StartScreen. `OnVisible` pose palette sombre, `gNav = NavVide()` au premier passage, lit pôles, sites, BU en parallèle
  (`Concurrent`, 3 `IfError`) ; barre et « PRÊT » ; avance seule une fois (PA-7) ; erreur → liste des lectures en échec + « Réessayer » ;
  pas de délai maximal (PA-19).
- **Choix du pôle** : `pol_galPoles` (colPoles, nombre de sites actifs et avec blocs) ; tuile → `gNav.Pole`, site remis à vide → Site.
  Tuile « Tableau de bord » active pour Locaux seulement (`LocTuile()` montre la dernière lecture).
- **Site** : `locSites` = sites actifs du pôle + `BlocsDe` ; tuiles avec blocs → coupe ; sans bloc → coupe avec carte d'identité ;
  codes partagés signalés. État vide : « Aucun site actif dans ce pôle ».
- **Coupe** : `gBlocs` (cache par pôle/site/nombre de BU), géométrie `GeoCoupe`, carte d'identité (`LookUp('Liste des sites', ID)`).
  Accès Locaux / Services (Locaux) ou « en préparation » (autres métiers). Étages hors BU proposés (PA-12).
- **Étage** : HEL-ISE de l'étage (`StartsWith(Title)`, cache 10 min, purge au-delà de 3 000 lignes), plan PRISME, historique de l'étage
  (journal MIHA + Heloise V2), mode Services collant (PA-16) ; sélection multiple → Changer l'utilisation ; erreurs dites dans `gMsg`.
- **Local** : fiche de 39 cases (cache 10 min + `Modifié`), édition → Relire ; tuiles Influences, Éléments, Historique. Défauts :
  PA-4 (échec de lecture dit « aucun »), PA-5 (local absent), PA-9 (saisie non protégée).
- **Influences** : 17 familles (référentiel RGIE), édition, « valeur normale » (PA-18), fiche A4, Relire ; retour Local.
- **Éléments** : `HEL-Element` du local (cache 10 min), garanties, entretien, fiches, voisins de l'étage (PA-17), lignes vides du détail (PA-8), bordereau A4 paginé (24 lignes).
- **Historique** : `colHist` (journal + Heloise V2), filtres rubrique, source, année (PA-8), A4 paginé (9 lignes) ; « non lu » dit.
- **Relire** : liste des différences, motif (précision obligatoire pour la sécurité et « Autre »), conflit sur `Modifié`, écriture HEL-ISE
  ou influences, journal rejouable, index (PA-1 à PA-3) ; retour garde la saisie.
- **Utilisation** : noms et services de plusieurs locaux, demande Heloise, journal, index ; résultat par local ; `Back()` (PA-13, PA-14).
- **Tableau de bord des locaux** : `LocOuvrir` (BU 402 lignes, relecture après 10 min, garde des chiffres si la relecture échoue), journal,
  onglets par niveau, Services à la demande (lent : rôle AP), Données à vérifier, Méthode, Imprimer ; rail sans entrée active (PA-15).
- **Projets — pilotage** : `ProjetsCharger` (projets, journal, justificatifs, paramètres, droits), totaux par hôpital, points A à D, vue
  projet (journal, justificatifs, dates), export (minuterie 5 s tant que « En cours »). Erreur → message + Réessayer.
- **Projets — mise à jour** : saisie contrôlée (`ProjErreurSaisie`), bouton désactivé tant qu'il y a une erreur, relecture et conflit,
  journal en attente rejouable ; variables de contexte par `Navigate` seulement (PA-20).
- **Projets — planning, atlas, file** : calculs sur `colProj` ; File recalcule `colFil` à chaque affichage ; vue courante sans effet
  (`*_btnVue* = false`, voulu) ; lignes → vue du projet avec retour mémorisé.
- **Projets — paramètres** : relecture propre (`prm_btnCharger`), contrôle de saisie, conflit sur `Modifié`, message d'échec ; retour au pilotage.

---

## 4. Avertissements de délégation (65) : vrais risques ou bruit

**Méthode** : `pa_deleg.py` relève les 203 appels de formule aux 22 sources (fonction englobante, prédicat) ; `--classer` les range selon le
tableau des opérations délégables du connecteur SharePoint (Microsoft Learn, « Connect to SharePoint from a canvas app », section
« Power Apps delegable functions and operations for SharePoint » : `=` délégable sur Nombre, Texte, Booléen, Date, et pour les types
complexes selon le sous-champ ; ID : `=` seulement ; `Sort` non délégable sur les types complexes ; `IsBlank` et `Not` non délégables).
Le panneau de Studio ne donnant pas les 65 lignes, le rapprochement exact reste à faire : relever les 65 « contrôle.Propriété » dans un
fichier texte, puis `python3 rounds/T25/PA/pa_deleg.py --croiser fichier.txt`.

| Famille (`deleg_classement.txt`) | Appels | Délégable ? | Verdict |
|---|---|---|---|
| `=` sur Texte ou Nombre (index Title/Nature/Valeur/Site/Lot, HEL-Element n° GMAO, Journal des locaux Title, Room_Number…) | 73 | oui | bruit, **sauf** les 5 LookUp de `idx_maj` sur l'index (6 051) : à vérifier, PA-1 |
| `StartsWith(Title, …)` (HEL-ISE, influences, journal, Heloise) | 24 | oui (Title indexé sur HEL-ISE) | bruit |
| `ID = …` (HEL-ISE, sites, projets, paramètres) | 10 | oui | bruit |
| Choix `.Value = …` (PRISME, Nature de ligne, Module, Type de fichier) | 8 | oui d'après la doc | bruit (listes < 500) |
| Lookup `Projet.Id = …` (`ProjOuvrir`) | 2 | oui d'après la doc ; Studio le signale peut-être | à vérifier ; vrai risque au-delà de 2 000 lignes de journal (PA-10) |
| `User().Email` (`ProjExportLire`) | 1 | oui | bruit |
| `Sort(…, ID)` (journal des projets, journal des locaux) | 2 | oui | bruit |
| `ForAll(source, …)` (`HEL-Element` ×2 ; `ForAll(Sort('Liste des projets'…))` de `uti_ddDossier`, rangé dans Sort par le script) | 3 | **non** | vrai risque au-delà de 2 000 lignes (aujourd'hui 128 et 276) : PA-11 |
| Lectures entières `ClearCollect(col, liste)` (pôles 8 ×3, sites 108 ×3, BU 402 ×4, BIM 2 ×6, types 70 ×2, fichiers 130 ×2) | 20 | sans objet (plafond de collection, classé « performances » par Studio) | bruit aujourd'hui ; contrôle seulement dans `LocCharger` |
| Écritures (`Patch`, `Remove`, `Collect` vers la liste, `Defaults`) | 40 | sans objet | bruit |
| `DataSourceInfo`, `Choices` | 20 | sans objet | bruit |

**Conclusion** : d'après la documentation, aucun filtre sur HEL-ISE (57 626 lignes) n'est non délégable ; les seuls non délégables
certains (3 `ForAll`) portent sur des listes de moins de 300 lignes. Deux familles peuvent fausser un résultat au-delà de 2 000 lignes si
Studio a raison contre la documentation : les LookUp de mise à jour de l'index (PA-1, liste déjà à 6 051 lignes : priorité) et
`Projet.Id` dans `ProjOuvrir` (PA-10, journal à 2 lignes aujourd'hui). Le reste des 65 est du bruit tant que les listes concernées
restent sous 2 000 lignes ; les compteurs « App.Formulas 4, Scr_ProjMaj 4, Scr_Projets 4 » apparus avec le lot 2 (`PLAN_NUIT.md` l. 97)
désignent vraisemblablement `ProjOuvrir`, `ProjExportLire`, `ProjetsCharger` et leurs appels (non vérifié : à confirmer par `--croiser`).

---

## 5. Résumé (10 lignes)

1. 21 écrans, 2 872 contrôles, 203 appels de source analysés par script ; navigation complète : aucun écran orphelin, aucune cible inexistante, aucun lien entre écrans par contrôle.
2. Divisions (97, toutes gardées), couleurs gPal, TLoc, 20 Ungroup sur 22, écritures Projets et Paramètres : sains (contrôle de conflit, messages, journal rejouable).
3. Priorité 1 (PA-1) : les 5 LookUp de mise à jour de l'index (6 051 lignes) dans Relire et Utilisation sont la cause probable des 12 avertissements de Scr_Relire ; à vérifier, sinon doublons dans l'index ; correctif : lire l'étage par `Filter(Title = f)` puis chercher en local (`idx_maj`, tools/miha_t12.py:1182).
4. PA-2, PA-3 : erreurs d'index avalées et m² par service faux après une modification de surface (même fonction `idx_maj`).
5. PA-4 : la fiche dit « Aucun élément », « aucune encodée » ou montre le projet d'un autre local quand une lecture échoue (rounds/T14/F/optim.py:144-150).
6. PA-5 : un numéro de local inexistant ouvre une fiche vide « à compléter » sans message.
7. PA-6 : sur Éléments, Historique, Influences, Relire, Utilisation, choisir un autre métier dans le rail ne fait que changer l'étiquette (choix_metier, tools/miha_t12.py:340).
8. PA-7 : la garde repart seule vers le pôle après un retour par la marque si l'on a cliqué un métier tôt (tools/miha_t12.py:459).
9. PA-8 : leçon 12 non appliquée (lignes « à compléter » vides dans le détail d'un élément, puce vide de l'historique) ; mineurs : saisie non protégée, plafonds de 2 000 lignes non contrôlés, étages hors BU, rail du tableau, mode Services collant, règle 6 sur ProjMaj.
10. Délégation : 3 non-délégables certains (ForAll, < 300 lignes), 2 familles à vérifier (index, Projet.Id), le reste bruit ; relever les 65 lignes et lancer `pa_deleg.py --croiser`, et relire `colErreurs` (33 lignes).
