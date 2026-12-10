# T22, table ronde 2 : équipe B (Planning, Atlas, File de travail)

10 décembre 2026. **Lu** : `rounds/T22/A/TR1.md` (04 h 16), `rounds/T21/A/t21_a.py` (relu à 04 h 29, essais refaits avec la version
de 04 h 39), `rounds/T22/X/AVIS_FIN_2.md`, `AVIS_DIR_2.md`, `ARBITRE_2.md`, les deux relais de A. **Écrit** : `rounds/T21/B/t21_b.py`,
`rounds/T21/B/essai_b.py`, les PNG `rounds/T21/B/t22b_1` à `t22b_7`, `rounds/T22/B/gen/` (mes trois écrans, App.Formulas, écart à v10),
ce fichier. Rien dans `v10/` ni `tools/`. Ni SharePoint, ni Power Apps, ni navigateur.

**État** :
- `python3 -B rounds/T21/B/essai_b.py --avec-a --rendu` : **Résultat : OK**, 168 vérifications sur les données réelles (159 au début
  du tour, 150 au TR1), 7 PNG, 0 débordement, avec le `t21_a.py` de A de 04 h 39.
- `python3 tools/verif_studio.py rounds/T22/B/gen/Scr_ProjPlanning.yaml …/Scr_ProjAtlas.yaml …/Scr_ProjFile.yaml …/App.Formulas.en.pfx` :
  **OK**.

## 1. Revue de A (TR1 et code)

Rien ne casse chez B avec le A de 04 h 39. Un doublon est retiré ; restent la référence C dans le TR1 de A et l'onglet au retour de la
mise à jour.

| Sujet chez A | Ce que j'ai vérifié chez B | Verdict |
|---|---|---|
| `aller_projets(P, ch, retour=None, onglet=None)` : 4 arguments depuis le tour 2 ; défaut `"journal"` sur les écrans de B jusqu'à 04 h 36, `"dates"` pour tous depuis 04 h 39 | Mes trois appels passent par `ecran_b` : `aller_projets(P, ch, retour=vue, onglet='"dates"')`, `vue` ∈ {planning, atlas, file}. L'essai exige `locOnglet: "dates"` et `locRetour` = la vue (« 151 » ouvre 000151, sur chacun des trois écrans) | Aligné sur la décision 3. A a passé le défaut à `"dates"` pour tous (04 h 39) : mon argument explicite reste, sans effet |
| `colProjRech` (liste des projets trouvés), remplie par l'en-tête | Vidée à `OnHidden` de mes trois écrans (`=Clear(colProjRech)`). L'essai n'accepte `Clear`/`ClearCollect(colProjRech)` que dans l'en-tête et à `OnHidden` | Conforme au contrat de A |
| `ProjDatesKo(p)`, `ProjDatesTexte(p)` | Planning : `Ko` et `Kt` calculés une fois par ligne (`_base_planning`), texte « avant le début », couleur Danger, info-bulle et nom accessible « Dates à vérifier : … ». File : `Ko` dans `colFil` ; l'onglet C prend `ProjRegle("C")` de A, sans refaire la règle | Pas de doublon : B lit, A décide |
| `ProjCherche(q)` | Employé seulement à travers `aller_projets` (cité dans mon contrat de fonctions) | Rien à redire |
| `ProjErreurSaisie(s, typ)` | Propre à `Scr_ProjMaj` ; B n'a aucune saisie | Sans effet sur B |
| `ProjEurExact(v)`, et `ProjRegleMotif`, `ProjEcartTexte` passés en `ProjEurExact` (décision 1) | File : quatre montants, nom accessible de la ligne. Atlas : budget, estimation, ampleur. 000121 s'écrit « 6 740,30 € » / « 6 740,31 € » dans la File, le motif C de A « facturé 6 740,31 € > engagé 6 740,30 € », l'atlas au point C « +0,01 € » | Testé. L'essai échoue si le motif de A repasse aux euros entiers |
| Sous-titre par portée : `ProjFraicheur(t)` | B passe la portée affichée (`perim()`) sur ses trois écrans. Le nouveau texte de A (F6) s'affiche sans changement chez B : « suivi budgétaire du 07/12/2026 au 08/12/2026 pour 70/119 projets » au groupe, « au 08/12/2026 pour 18/25 projets » à Jolimont | Même phrase sur les quatre vues, pour la même portée |
| `barre_vues` : survol et appui translucides faits par A | Mon correctif du TR1 sur `{P}_btnVue0..3` devenait un doublon sans effet. **Retiré** ; l'essai vérifie toujours les 8 propriétés translucides sur chaque écran | Doublon supprimé |
| Comptes de référence dans `A/TR1.md` (l. 36) : « A 3, B 10, C 2, D 13 » | Décision 2 : C = 3 sur la liste réelle. Mes essais posent 000121 (6740.30 / 6740.31) et 000249 (68456.17 / 75207.97), et attendent A 3, B 10, C 3, D 13 | **A** : à mettre à jour dans son TR et ses essais, si ce n'est pas déjà fait |
| Retour de `Scr_ProjMaj` (`RETOUR_Q`) : toujours `locOnglet: "journal"`, après Enregistrer comme après Annuler | Voir §2.1 | Proposition à A, pas une panne |

## 2. Points à trancher avec A

### 2.1 Onglet ouvert : une seule règle
**Proposition (conforme à la décision 3 et à la préférence du coordinateur).** Toute ouverture de la vue projet depuis une liste ou
depuis « Aller à » se fait sur « Dates et suivi » (`locOnglet: "dates"`), sur les quatre écrans. Une seule exception : le retour d'une
mise à jour **enregistrée** ouvre « Journal », parce que c'est là qu'on voit la ligne écrite et le message.
- Chez B : fait. Les quatre `nav_projet` (lignes du planning, liste « Sans dates » ou des clôturés, atlas, File) et les trois « Aller à »
  ouvrent « dates ».
- Chez A : le défaut `"dates"` de `aller_projets` vaut pour tous depuis 04 h 39. Reste, au tour 3 : dans `RETOUR_Q`, pour Annuler et
  « Revenir au projet », revenir sur l'onglet d'origine. Après « Poser les dates », c'est « dates », pas « journal ». C'est à A d'en choisir l'écriture, qui
  ne touche pas B.

### 2.2 « Poser les dates » : propriétaire A, B appelle
- **Nom et signature, relayés par A** : `poser_dates(num_fx, retour)` (Python, dans `t21_a.py`). Il rend
  `Navigate(Scr_ProjMaj, ScreenTransition.None, {locMajProjet: <n°>, locMajMode: "maj", locMajRetour: "<vue>", locMajNatureInit: "Dates du projet"})`.
  `Scr_ProjMaj` lit `locMajNatureInit` dans son `OnVisible`, puis la remet à "".
- **Chez B, fait ce tour** (lien de texte souligné, même dessin que « Revenir au planning ») :
  - Planning, liste « Sans dates » : `pla_lblPoserSans`, `pla_btnPoserSans`, au bout de la ligne (x 1112). Visibles si
    `gProjDroit && !locPlaClo` : jamais dans la liste des clôturés, qui est en lecture seule.
  - File : `fil_lblPoser`, `fil_btnPoser`, sous la date de suivi (x 1124, y 24). Visibles si
    `gProjDroit && (IsBlank(ThisItem.Debut) || ThisItem.Ko)` : un projet sans Début, ou aux dates incohérentes, quel que soit l'onglet.
  - `OnSelect` : `Set(gMsg, ""); ` suivi de `poser_dates(ThisItem.Num, "planning" | "file")` de A.
  - Le lien est placé après la surface de clic de la ligne, donc au-dessus d'elle. `verif_studio` l'accepte (aucun décor au-dessus de
    la surface de ligne).
- **Essai** : contexte exact passé à `Scr_ProjMaj` (planning et File) ; lien absent sans droit d'écriture, absent pour les clôturés.
  Dans l'onglet « Tous », le lien n'apparaît que sur les lignes sans Début ou avec `Ko`. PNG `t22b_7_planning_sans_dates_poser_clair.png`.
- **À savoir pour l'arbitre** : la direction (§7) range « Poser les dates » dans « peut attendre ». Je l'ai fait parce que A l'a
  relayé et que c'est sans risque pour les chiffres. Pour le retirer, il suffit d'enlever ces quatre contrôles : aucune autre formule
  ne les lit.

### 2.3 Fraîcheur et « 70/119 suivis » (TOP R5) : propriétaire A
- **Fonction** : `ProjFraicheur(t: TProjs): Text`. Signature inchangée, un seul propriétaire, A. Le texte est déjà celui de F6 :
  « suivi budgétaire du … au … pour n/N projets ».
- **Chez B** : B ne fabrique aucun libellé de fraîcheur. Il passe la portée et reprend `ProjFraicheurDetail` et `ProjFraicheurAide`
  au survol.
- **Ce qui reste à A** : la couverture du budget, « 57/119 » (F7, D1). Elle n'est pas dans `ProjFraicheur` et n'apparaît pas sur mes
  écrans.

## 3. Réponses aux experts et à l'arbitre (ce qui touche B)

| Avis | Réponse | Détail |
|---|---|---|
| ARBITRE 1, F3, F8 (centimes) | **Fait** | File : `fil_lblBudget`, `fil_lblEstim`, `fil_lblEngage`, `fil_lblFacture` en `ProjEurExact`, ainsi que le nom accessible de `fil_btnLigne`. Atlas : `atl_lblBudget` (texte et info-bulle) et `atl_lblBudget2`. Sans centimes, l'affichage est le même qu'avant |
| ARBITRE 2 (essais) | **Fait** | 000121 à 6740.30 / 6740.31 et 000249 à 68456.17 / 75207.97 dans les données d'essai. Référence A 3, B 10, C 3, D 13 vérifiée sur le pilotage de A et dans les onglets de la File |
| ARBITRE 3, D5 (onglet) | **Fait** | §2.1. Listes et « Aller à » de B : « Dates et suivi ». Pied de la File : « Clic : vue du projet, onglet Dates et suivi » |
| ARBITRE 9, F4 (les baisses ne sont plus listées) | **Fait, tranché : dans la File, onglet B** | Lien `fil_lblEcarts` / `fil_btnEcarts` à droite de la définition de l'onglet B : « Voir les 12 écarts calculables ». Il ouvre la liste des 12 projets qui ont une estimation et un budget > 0 (`Cmp` dans `colFil`), hausses et baisses comprises, triée par écart décroissant. 000165 (−470 700 €) est en dernier. Le lien devient « Revenir au point B ». Le compte de l'onglet ne change pas (B = 10, comme au pilotage). L'aide le dit : « Écarts calculables (estimation revue et budget > 0 € renseignés) : 12, hausses et baisses, de la plus forte hausse à la plus forte baisse · dont 10 au point B. » **Pour A, au choix** : rendre « 1 baisse » cliquable, avec `Navigate(Scr_ProjFile, ScreenTransition.None, {locFilOnglet: "ecart", locFilEcarts: true})`. Cette entrée est déjà testée chez B (12 lignes, baisse comprise) |
| D7 (fin avant le début au planning) | **Fait** | `pla_lblFin` écrit « 31/12/2026 » puis « avant le début » en dessous, en rouge Danger (texte, taille, retour à la ligne, marges, info-bulle). `pla_imgFin` (icône de fin dépassée) n'est plus montrée pour ces lignes. Le « · » proposé par la direction est inutile sur deux lignes ; le texte long de `ProjDatesTexte` reste dans l'info-bulle et le nom accessible. PNG `t22b_1` |
| D8 (« D · Sans montant » / « Budget à encoder ») | **Fait par la variante sans largeur** | L'onglet garde son libellé : neuf onglets sur 1 278 px, pas de place pour « Exécution ». La définition commence par le titre de A : « Point d'attention D · En exécution sans aucun montant : … » (PNG `t22b_4`) |
| D3, décision 7 (« Projet Par ») | **Correction de mon TR1 ; plus tard** | J'écrivais qu'il fallait créer une colonne de gestionnaire (BEA R4, TOP R12). C'est faux : « Projet Par » existe (docs/T13, `T17/CONSIGNE.md` : ProjetPar 57/119). B ne lit que `colProj`, dont le type est `TProj` (A). Afficher « qui doit agir » dans la File demande que A ajoute `Par` à `colProj`, ce qui touche `TProj`. La décision 7 renvoie donc ce point au lot suivant, sauf accord de A au tour 3. « Mes projets » attend en plus qu'Anand dise ce que contient la colonne |
| F6 (fraîcheur), F7, D1 (couverture du budget) | A | B affiche déjà la phrase de A (§2.3) ; la couverture n'est pas sur mes écrans |
| F1, D9 (TEST dans la liste) | Arbitre | Sur mes écrans, TEST est marqué au planning (D7) et compté au point C de la File tant qu'il existe. Après la corbeille, mes essais de référence (sans TEST) sont ceux de C01 |
| F2, D10, décision 6 (droits, seuils) | Anand / arbitre | Rien chez B : B n'écrit rien et ne montre aucun seuil. « Poser les dates » n'apparaît qu'avec `gProjDroit` |
| D11 (lenteurs) | Arbitre | À mesurer après publication. Chez B : `FilCharger()` une fois à l'arrivée et à « Relire » ; aucune galerie de B n'a de `ForAll(Sequence…)` ni d'`Index` (testé) |
| F5, F9, F10, F11, F12, D2, D4, D6, D12, D13, D14, D15, décisions 4, 5, 8 | A, Anand ou arbitre | Rien chez B |
| D2 (comptes A à D d'un bassin) | Pas chez B | La File les donne déjà par portée : choisir le bassin dans « Hôpital », les compteurs des onglets A à D suivent |

Aucun seuil nouveau, aucun changement graphique en dehors de ce qui est demandé ci-dessus : texte de D7, lien de F4, lien « Poser les
dates » relayé par A.

## 4. Changements de ce tour (contrôles et formules)

| Écran | Contrôle ou formule | Propriété | Pourquoi |
|---|---|---|---|
| les trois | `{P}_txtAller` (émis par `aller_projets` de A) | OnChange | `onglet='"dates"'` (décision 3) |
| les trois | écran | OnHidden `=Clear(colProjRech)` | contrat de A pour la recherche |
| les trois | `{P}_btnVue0..3` | HoverFill, PressedFill | désormais émis par A (mêmes valeurs), correctif de B retiré |
| Planning | `pla_lblFin` | Text, Size, Wrap, PaddingTop, PaddingBottom, Tooltip (l'écart à v10 compte aussi Color et FontWeight) | D7 |
| Planning | `pla_imgFin` | Visible revient à la formule de v10, `ThisItem.E = 1 && ThisItem.Dep` (au TR1, elle montrait aussi `Ko`) | D7 : l'icône ne sert plus à deux sens |
| Planning | `pla_lblPoserSans`, `pla_btnPoserSans` | nouveaux | « Poser les dates » (A) |
| Atlas | `atl_lblBudget` (Text, Tooltip), `atl_lblBudget2` (Text) | `ProjEurExact` | décision 1 |
| File | `fil_lblBudget`, `fil_lblEstim`, `fil_lblEngage`, `fil_lblFacture` | Text en `ProjEurExact` | décision 1 |
| File | `fil_btnLigne` | AccessibleLabel (budget au centime) | décision 1 |
| File | `fil_lblEcarts`, `fil_btnEcarts` | nouveaux | F4 |
| File | `fil_galLignes` | Items (onglet B : `If(locFilEcarts, Cmp, RB)`, tri par `Ec`) | F4 |
| File | `fil_lblAide` | Text, Width (laisse la place au lien sur l'onglet B) | F4 |
| File | `fil_btnOnglet0..8` | OnSelect (`locFilEcarts: false`) | F4 : changer d'onglet remet le point B |
| File | écran | OnVisible (`UpdateContext({locFilEcarts: locFilEcarts = true})`) | F4 : entrée par Navigate possible |
| File | `FilCharger()` (App.Formulas, section B) | champs `Cmp` (écart calculable), `Ec` (estimation − budget) | F4, calculés une fois |
| File | `fil_lblPoser`, `fil_btnPoser` | nouveaux | « Poser les dates » (A) |

**Essais ajoutés** : centimes (000121, 000249, motif C de A au centime, atlas « +0,01 € »), référence C = 3, liste des 12 écarts,
baisse comprise, et entrée par Navigate, « Aller à » sur « dates », D7 (texte, couleur, icône), « Poser les dates » (contexte exact,
droit, clôturés, onglet « Tous »). Nouveau PNG : `t22b_7_planning_sans_dates_poser_clair.png`.

**Écart à v10** (`rounds/T22/B/gen/diff_v10.json`) : aucun contrôle retiré. Contrôles ajoutés : planning 10 (dont 8 de la recherche
de A), atlas 8 (recherche), File 16 (recherche 8, onglet 8 : 4, « Écarts » 2, « Poser les dates » 2). Comme au TR1, je conseille de
coller la File en entier.

## 5. Points encore ouverts pour le tour 3

1. **A** : onglet d'origine au retour d'Annuler ou de « Revenir au projet » dans `Scr_ProjMaj` (§2.1). Le défaut `"dates"` de
   `aller_projets` est déjà fait (04 h 39).
2. **A** : comptes de référence C = 3 dans son TR et ses essais (décision 2), si ce n'est pas fait.
3. **A, au choix** : « 1 baisse » du pilotage cliquable vers la liste des écarts de la File (F4). L'entrée est prête chez B.
4. **Décision 7** : `Par` dans `colProj` (touche `TProj`). Si A le fait au tour 3, B peut écrire le gestionnaire dans la ligne de la
   File. Sinon, lot suivant.
5. **B, à confirmer** : dans l'onglet D de la File, le motif de A (« aucun suivi budgétaire ») répète la colonne « Suivi budgétaire »
   de la même ligne (PNG `t22b_4`). Je propose de ne pas écrire la note sur l'onglet D. Ce changement n'est pas fait, faute d'avis
   d'expert.
6. **Arbitre, dans Studio** : (a) vérifier que le groupe fantôme (C12, `Ungroup` sur une table vide) a disparu après collage ;
   (b) vérifier qu'un `Navigate` vers `Scr_ProjMaj` avec `locMajNatureInit` est accepté ; (c) mesurer l'arrivée sur la File (D11).

## Résumé (10 lignes)
1. Essai `--avec-a --rendu` OK (168 vérifications, 7 PNG, 0 débordement, A de 04 h 39) ; `verif_studio` OK sur `rounds/T22/B/gen/`.
2. Revue de A : rien ne casse. Recherche, `colProjRech`, `ProjDatesKo`/`Texte` et `ProjEurExact` sont conformes ; mon correctif de survol de la barre, devenu doublon, est retiré.
3. Onglet : une règle, « Dates et suivi » pour toute liste et pour « Aller à ». B appelle `aller_projets(P, ch, retour=vue, onglet='"dates"')` ; c'est aussi le défaut de A depuis 04 h 39.
4. « Poser les dates » : propriétaire A (`poser_dates(num_fx, retour)`, `locMajNatureInit`) ; B l'appelle dans « Sans dates » et dans la File, seulement avec `gProjDroit`.
5. `ProjFraicheur(t)` : propriétaire A, signature inchangée ; B passe la portée, sans libellé à lui.
6. Centimes (décision 1) : montants de la File et de l'atlas en `ProjEurExact` ; 000121 s'écrit 6 740,30 € / 6 740,31 €, « +0,01 € » au point C.
7. Essais (décision 2) : 000121 et 000249 avec leurs centimes réels ; référence A 3, B 10, C 3, D 13.
8. F4 tranché : la File, onglet B, a le lien « Voir les 12 écarts calculables » (hausses et baisses, 000165 en dernier) ; le compte B reste 10.
9. D7 : la fin avant le début s'écrit « 31/12/2026 avant le début » au planning, sans l'icône de fin dépassée ; D8 : la définition de l'onglet D commence par « En exécution sans aucun montant ».
10. Changés : `{P}_txtAller`, OnHidden, `pla_lblFin`/`imgFin`, `pla_*PoserSans`, `atl_lblBudget`/`2`, `fil_lbl{Budget,Estim,Engage,Facture}`, `fil_btnLigne`, `fil_*Ecarts`, `fil_galLignes`, `fil_lblAide`, `fil_btnOnglet0..8`, `FilCharger`, `fil_*Poser`.
