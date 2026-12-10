# T22, table ronde 3 (finale) : équipe B (Planning, Atlas, File de travail)

10 décembre 2026. **Lu** : `rounds/T22/A/TR2.md`, `rounds/T22/A/TR3.md` (06 h 04), `rounds/T21/A/t21_a.py` final (06 h 02).
**Écrit** : `rounds/T21/B/t21_b.py`, `rounds/T21/B/essai_b.py`, les PNG `rounds/T21/B/t22b_1` à `t22b_7`, `rounds/T22/B/gen/` et ce
fichier. Rien dans `v10/` ni `tools/`.

**État final** :
- `python3 -B rounds/T21/B/essai_b.py --avec-a --rendu` : **Résultat : OK** avec le `t21_a.py` final de A (06 h 02). 169 vérifications
  sur les données réelles, 7 PNG, 0 débordement.
- `python3 tools/verif_studio.py rounds/T22/B/gen/Scr_ProjPlanning.yaml rounds/T22/B/gen/Scr_ProjAtlas.yaml rounds/T22/B/gen/Scr_ProjFile.yaml rounds/T22/B/gen/App.Formulas.en.pfx` :
  **OK**.
- Les fichiers à recoller sont dans `rounds/T22/B/gen/` : les trois écrans de B et `App.Formulas.en.pfx` (A et B ensemble, celui du
  `t21_a.py` final). L'écart à v10, contrôle par contrôle, est dans `gen/diff_v10.json`.

## 1. Ce tour (seulement les points demandés)

| Point | Suite |
|---|---|
| Entrée `Navigate(Scr_ProjFile, ScreenTransition.None, {locFilOnglet: "ecart", locFilEcarts: true})`, utilisée par « 1 baisse » de A | **Stable, inchangée.** Le `OnVisible` de la File garde `locFilEcarts` s'il vaut `true` et le remet à `false` sinon. L'essai vérifie l'entrée : 12 écarts, 000165 (baisse) en dernier, lien « Revenir au point B ». A l'emploie dans son code final (l. 867) |
| Onglet D : le motif « aucun suivi budgétaire » répétait la colonne « Suivi budgétaire » | **Retiré, changement local.** Dans `fil_lblNote.Text`, la branche `"sansmontant", ThisItem.MotifD` est supprimée. L'onglet D prend la note des autres onglets : « suivi au jj/mm/aaaa sans aucun montant repris » quand un suivi est daté, rien sinon. Le champ `MotifD` est retiré de `FilCharger()` : il n'était plus lu, et c'est un `ProjRegleMotif` de moins par projet au chargement. Essai : sur l'onglet D, aucune note n'égale la colonne de suivi. PNG `t22b_4` |
| « Poser les dates » | Gardé tel quel (décision du coordinateur) |

Aucun autre changement.

## 2. Écrans à recoller

| Écran | Change ? | Propriétaire |
|---|---|---|
| `Scr_ProjPlanning` | **oui** | B |
| `Scr_ProjAtlas` | **oui** | B |
| `Scr_ProjFile` | **oui** | B |
| `App.Formulas` (section B : `Pla…`, `Atl…`, `Fil…`) | **oui** : `FilCharger` ajoutée, `FilOnglets` modifiée ; les 27 autres noms de B sont identiques à v10 | B (dans le fichier commun avec A) |
| `Scr_Projets`, `Scr_ProjMaj`, `Scr_ProjParam` | oui, voir `rounds/T22/A/TR3.md` | A |
| les 14 autres écrans | non : identiques à v10, octet pour octet, dans la génération de l'essai | — |

**Ordre de collage.** D'abord App.Formulas, puis `Scr_ProjMaj` (A), puis les trois écrans de B. Pourquoi :
- mes écrans emploient les fonctions nouvelles de A (`ProjDatesKo`, `ProjDatesTexte`, `ProjCherche`, `ProjEurExact`, `ProjFraicheur`
  nouvelle version) ;
- `pla_btnPoserSans` et `fil_btnPoser` passent `locMajNatureInit` à `Scr_ProjMaj`, qui doit déjà la déclarer dans son `OnVisible`.

Comme aux TR1 et TR2, je conseille de coller chaque écran **entier**, surtout la File (onglets renumérotés).

## 3. Liste exacte des changements depuis v10, écran par écran

Source : `rounds/T22/B/gen/diff_v10.json`. Aucun contrôle de v10 n'est retiré, aucun n'est renommé.

### 3.1 App.Formulas (section B)
- **Ajoutée** : `FilCharger(): Void`. Elle remplit `colFil` une fois, à l'ouverture de la File et à « Relire » ou « Réessayer ».
  Pour chaque projet en cours : champs du projet, rang de phase, `Fp`, règles `RA` à `RD`, ampleurs `AmA` à `AmC`, `EcartA`, `EcartB`,
  `MotifC`, `Ko`, `Cmp` (écart calculable), `Ec` (estimation − budget) et `Vide4`.
- **Modifiée** : `FilOnglets` (neuf onglets : Budget à encoder, Aucun suivi, A · Engagé, B · Estimation, C · À vérifier, D · Sans
  montant, Sans dates, FM provisoire, Tous).

### 3.2 `Scr_ProjPlanning`
- **Écran** : `OnVisible` (`UpdateContext({locPlaPerim: false, locPlaClo: locPlaClo = true})`) ; `OnHidden` (`=Clear(colProjRech)`).
- **Ajoutés (10)** :
  - `pla_lblPoserSans`, `pla_btnPoserSans` : « Poser les dates » ;
  - `pla_rectProjRes`, `pla_lblProjResT`, `pla_lblProjResFermer`, `pla_btnProjRes`, `pla_lblProjResL`, `pla_lblProjResV`,
    `pla_rectProjResSep`, `pla_galProjRes` : résultats de « Aller à », émis par `aller_projets` de A.
- **Modifiés (23)** :

| Contrôle | Propriétés |
|---|---|
| `pla_galTuiles` | Items |
| `pla_galLignes` | Items |
| `pla_galSans` | Items, AccessibleLabel |
| `pla_btnTuile` | OnSelect, AccessibleLabel |
| `pla_fondTuile` | Fill |
| `pla_rectTuileSel` | Visible |
| `pla_btnVoirSans`, `pla_btnVideAction` | OnSelect |
| `pla_btnLigne` | AccessibleLabel, Tooltip |
| `pla_imgLigne` | Image |
| `pla_lblFin` | Text, Color, FontWeight, Size, Wrap, PaddingTop, PaddingBottom, Tooltip |
| `pla_btnSans` | AccessibleLabel |
| `pla_imgCranSans` | Image |
| `pla_lblSansHopital` | Text, Italic |
| `pla_lblSansSuivi` | Text, Color, Italic |
| `pla_lblSansT`, `pla_lblSansS`, `pla_lblSansCol4` | Text |
| `pla_lblTitre` | Text |
| `pla_btnVue3` | HoverFill, PressedFill |
| `pla_txtAller` | OnChange, HintText, AccessibleLabel |
| `pla_lblIndice` | Text, Color, Height, Visible |
| `pla_rectIndice` | Height, Visible |

### 3.3 `Scr_ProjAtlas`
- **Écran** : `OnHidden` (`=Clear(colProjRech)`). `OnVisible` inchangé.
- **Ajoutés (8)** : `atl_rectProjRes`, `atl_lblProjResT`, `atl_lblProjResFermer`, `atl_btnProjRes`, `atl_lblProjResL`,
  `atl_lblProjResV`, `atl_rectProjResSep`, `atl_galProjRes` (résultats de « Aller à », émis par A).
- **Modifiés (9)** :

| Contrôle | Propriétés |
|---|---|
| `atl_galProjets` | Items |
| `atl_btnLigne` | AccessibleLabel, Tooltip |
| `atl_lblBudget` | Text, Tooltip |
| `atl_lblBudget2` | Text |
| `atl_lblTitre` | Text |
| `atl_btnVue3` | HoverFill, PressedFill |
| `atl_txtAller` | OnChange, HintText, AccessibleLabel |
| `atl_lblIndice` | Text, Color, Height, Visible |
| `atl_rectIndice` | Height, Visible |

### 3.4 `Scr_ProjFile`
- **Écran** : `OnVisible` (+ `UpdateContext({locFilEcarts: locFilEcarts = true}); FilCharger()`) ; `OnHidden` (`=Clear(colProjRech)`).
- **Ajoutés (16)** :
  - `fil_btnOnglet8`, `fil_lblOnglet8`, `fil_lblOngletN8`, `fil_rectOngletSel8` : 9e onglet ;
  - `fil_lblEcarts`, `fil_btnEcarts` : « Voir les 12 écarts calculables », F4 ;
  - `fil_lblPoser`, `fil_btnPoser` : « Poser les dates » ;
  - `fil_rectProjRes`, `fil_lblProjResT`, `fil_lblProjResFermer`, `fil_btnProjRes`, `fil_lblProjResL`, `fil_lblProjResV`,
    `fil_rectProjResSep`, `fil_galProjRes` : résultats de « Aller à », émis par A.
- **Modifiés (61)** :

| Contrôle | Propriétés |
|---|---|
| `fil_galLignes` | Items, Visible |
| `fil_btnLigne` | AccessibleLabel |
| `fil_lblBudget`, `fil_lblEstim`, `fil_lblEngage`, `fil_lblFacture` | Text |
| `fil_lblNote` | Text |
| `fil_lblAide` | Text, Color, Width |
| `fil_btnOnglet0` à `fil_btnOnglet7` | OnSelect, X, Width, Tooltip, AccessibleLabel |
| `fil_lblOnglet0`, `fil_lblOnglet1` | X |
| `fil_lblOnglet2`, `3`, `5`, `6`, `7` | Text, Color, FontWeight, X, Width |
| `fil_lblOnglet4` | Text, X, Width |
| `fil_lblOngletN0` à `fil_lblOngletN7` | Text, X, Width |
| `fil_rectOngletSel0`, `1`, `4` | X, Width |
| `fil_rectOngletSel2`, `3`, `5`, `6`, `7` | Visible, X, Width |
| `fil_lblCol0` à `fil_lblCol7`, `fil_rectColSep`, `fil_lblVide`, `fil_lblNcT`, `fil_lblNcTexte`, `fil_lblPied`, `fil_lblPiedClic` | Visible |
| `fil_btnRelire`, `fil_btnReessayer` | OnSelect (+ `FilCharger()`) |
| `fil_lblTitre` | Text |
| `fil_btnVue3` | HoverFill, PressedFill |
| `fil_txtAller` | OnChange, HintText, AccessibleLabel |
| `fil_lblIndice` | Text, Color, Height, Visible |
| `fil_rectIndice` | Height, Visible |

## 4. À vérifier en aperçu dans Studio (arbitre)

Avant tout, faire « Relire ». Les valeurs ci-dessous sont celles de la liste sans TEST (C01). Avec TEST, Jolimont compte un projet de
plus.

1. **Groupe fantôme du planning (C12).** Planning, Total HELORA, « Grouper par : Échéance » : aucun en-tête « Fin en T2 2024 · 1 projet »
   ni aucun groupe sans ligne. Le bandeau a 8 cases, même à 0 (choisir « Labo de Nimy » ou un hôpital sans projet daté) : 0 s'affiche,
   aucune case ne disparaît. Même contrôle en « Grouper par : Hôpital ». C'est la seule hypothèse de B qui repose sur l'émulation de
   l'essai (`Ungroup` d'une table vide qui rend une ligne vide) : si l'en-tête fantôme reste, me le dire.
2. **Navigate avec `locMajNatureInit`.** Avec le droit d'écriture, **sur TEST seulement ou sans enregistrer** :
   - Planning, case « Sans dates » : cliquer « Poser les dates ». `Scr_ProjMaj` doit s'ouvrir sur ce projet, nature « Dates du projet »
     déjà choisie.
   - « Annuler » doit ramener la vue projet sur « Dates et suivi » (A, tour 3). « Revenir au planning » ramène ensuite au planning.
   - Même chose depuis la File, onglet « Sans dates ».
   - Studio ne doit signaler aucune erreur sur `pla_btnPoserSans.OnSelect` ni sur `fil_btnPoser.OnSelect`.
   - Sans droit d'écriture, le lien n'apparaît pas. Il n'apparaît jamais dans la liste des clôturés.
3. **Temps d'arrivée sur la File (D11).** Mesurer trois fois, et le noter dans `JOURNAL.md` :
   - du clic sur « File de travail » dans la barre des vues jusqu'aux compteurs des onglets ;
   - « Relire » sur la File ;
   - l'arrivée sur le Planning.
   
   Noter aussi le temps d'analyse de la File au collage (9 min au TR précédent, avant `FilCharger`).
4. **Valeurs à retrouver (sans TEST).**
   - Onglets de la File au Total HELORA : Budget à encoder 62, Aucun suivi 49, A 3, B 10, C 3, D 13, Sans dates 82, FM provisoire 46,
     Tous 119.
   - Onglet B, « Voir les 12 écarts calculables » : 12 lignes, 000165 en dernier (−470 700 €). Depuis le pilotage, « 1 baisse » doit
     ouvrir cette même liste (A).
   - Onglet C : 000121 s'écrit « 6 740,30 € » (engagé) et « 6 740,31 € » (facturé), avec le motif « facturé 6 740,31 € > engagé
     6 740,30 € ». Dans l'atlas, au point C : « +0,01 € ».
   - Onglet D : la ligne n'écrit plus « aucun suivi budgétaire » deux fois.
5. **« Aller à »** sur les trois écrans de B :
   - « 151 » ouvre 000151 sur « Dates et suivi », avec retour à la vue de départ ;
   - « 24/3001202 » liste deux projets (000021 et 000139) ;
   - en quittant l'écran, la liste se vide.
6. **TEST, s'il existe encore.** Planning à Jolimont : colonne Fin « 31/12/2026 » puis « avant le début » en rouge, sans l'icône de fin
   dépassée. File, onglet C : TEST y est.
7. **Survol.** « File de travail » actif reste lisible sous la souris, sur les trois écrans de B.

## 5. Questions pour Anand

1. **« Projet Par »** : la colonne contient-elle bien le gestionnaire du projet ? Si oui, le lot suivant peut l'ajouter à `colProj`
   (type partagé avec A) et l'écrire dans la File (« qui doit agir ») et dans « Mes projets ».
2. **Dates des projets** : 82 projets en cours n'ont pas de Début, et le planning ne peut pas les dessiner. Les dates seront-elles
   reprises d'un fichier, ou saisies une à une dans MIHA (« Poser les dates ») ? La direction juge ce lien « pouvant attendre » ; il
   est en place, visible seulement pour qui peut écrire.
3. **Seuil de baisse** (commun avec A) : faut-il un seuil, qui serait une ligne de « MIHA - Paramètres » ? D'ici là, la File liste
   toutes les baisses avec les 12 écarts calculables.
4. **Exécution en tête des listes** (question 3 de la direction) : faut-il trier la File par phase avec l'Exécution d'abord ? Ce n'est
   pas fait (arbitrage 4).
5. **« Aucun suivi »** (D13, commun avec A) : si MIHA n'écrit pas « Suivi budgétaire au », un contrôle reporté dans MIHA laisse le
   projet dans l'onglet « Aucun suivi » de la File et dans les « n/N projets » du sous-titre. Qui écrit cette date ?

## Résumé (10 lignes)
1. Essai `--avec-a --rendu` OK avec le A final de 06 h 02 (169 vérifications, 7 PNG, 0 débordement) ; `verif_studio` OK sur `rounds/T22/B/gen/`.
2. Écrans de B à recoller : `Scr_ProjPlanning`, `Scr_ProjAtlas`, `Scr_ProjFile`, en entier ; section B d'App.Formulas : `FilCharger` (nouvelle), `FilOnglets` (modifiée).
3. Ordre : App.Formulas, puis `Scr_ProjMaj` (A), puis les écrans de B (`locMajNatureInit`, fonctions nouvelles de A).
4. Les 14 écrans hors Projets sont identiques à v10 ; A change `Scr_Projets`, `Scr_ProjMaj`, `Scr_ProjParam`.
5. Depuis v10 : planning 10 contrôles ajoutés et 23 modifiés ; atlas 8 et 9 ; File 16 et 61 ; aucun retiré ni renommé.
6. Ce tour : l'onglet D ne répète plus « aucun suivi budgétaire » (`fil_lblNote.Text`, `MotifD` retiré de `FilCharger`).
7. L'entrée de « 1 baisse » (`locFilOnglet: "ecart"`, `locFilEcarts: true`) est stable et testée ; « Poser les dates » est gardé tel quel.
8. À vérifier dans Studio : groupe fantôme et bandeau à 0 ; Navigate avec `locMajNatureInit` (TEST ou Annuler) ; trois mesures de l'arrivée sur la File.
9. Valeurs de contrôle : File 62 / 49 / A 3 / B 10 / C 3 / D 13 / 82 / 46 / 119 ; 12 écarts avec 000165 ; 000121 au centime.
10. Questions pour Anand : « Projet Par », reprise des dates (82 sans Début), seuil de baisse, Exécution en tête, qui écrit « Suivi budgétaire au ».
