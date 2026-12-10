# T25 — Rôle CODE — Constats du tour 1 (10/12/2026)

Profils ECC lus : `python-reviewer`, `code-reviewer`, `tdd-guide`, `refactor-cleaner`. Leçons de Studio 1 à 14
(`rounds/T23/CONSIGNE.md`), relevé du vérificateur (`rounds/T25/data/STUDIO_VERIFICATEUR.md`), `tools/verif_studio.py`,
`tools/fxcheck.py`, chaîne de génération lue (aucun générateur modifié, aucune écriture hors de `rounds/T25/CODE/`).

Livrables du dossier :
- `controle_complet.py` : contrôleur statique de `rounds/T25/app/` (lexique Power Fx, YAML avec numéros de ligne, 53 règles).
  `python3 -B rounds/T25/CODE/controle_complet.py` écrit `rapport_controle.txt` ; code de sortie 1 si une règle bloquante a
  un constat. `--autotest` : 33 cas construits (tous OK). `--app DOSSIER` pour contrôler une autre version (ex. une
  régénération). Essai de mutation fait sur une copie de l'appli (`/tmp/mut`) : 7 fautes injectées (doublon de nom,
  variable et collection jamais posées, contexte inconnu, référence à un autre écran, Char(300), variable jamais lue),
  7 détectées.
- `rapport_controle.txt` : tableau par règle (avec le chiffre de Studio), tableau par écran, détail fichier:ligne.
- `regen_copie.sh` : preuve de reproductibilité (copie dans /tmp, chemins réécrits, chaîne relancée, comparaison octet par octet).

## 0. Le contrôleur face au vérificateur de Studio

Les règles « S » et « P » imitent Studio. Studio ne publie pas ses règles : elles sont DÉDUITES en calant les comptes du
contrôleur sur le relevé du 10/12 ; quand le compte tombe juste ET que les exemples nommés par le relevé sont dans la liste,
la règle est donnée comme reproduite.

| Rubrique Studio | Studio | Contrôleur | Règle déduite / explication de l'écart |
|---|---|---|---|
| Formules : erreurs | 0 | R06 0, R07 0 | Aucun identifiant ni fonction inconnus (ni contrôle, écran, formule, UDF, variable, collection, source, champ connu). Cohérent. |
| Formules : délégation | 65 | P05 2, P05b 70 | **Non reproduit.** Studio n'a été relevé que par écran (Relire 12, App 4, ProjMaj 4, Projets 4). P05b (info) liste les 70 Filter/LookUp sur les deux seules listes de plus de 2 000 éléments (HEL-ISE 57 626, MIHA - Index de recherche 6 051) : chacun filtre sur une colonne indexée (Title, Site, Nature = TypeIdx) ou sur ID. Le tri des 65 (vrais risques / bruit) revient à PA et SP. |
| Étiquette accessible manquante | 1 037 | S01 **1 037** | Rectangle, Image, Galerie, Entrée, Liste déroulante (pas Label, pas Minuterie) dont AccessibleLabel est absent, `""`, un simple `ThisItem.x`, ou un `If` dont un résultat est `""` ; contrôles `Visible: =false` au niveau de l'écran exclus. 730 rectangles + 285 images sans étiquette + 19 images à `""` (dont `gar_imgGarde`, `eta_imgMetier`, cités par Studio) + `pol_rectTdb`, `loc_ddVal`, `prm_txtTexte`. |
| Taquet de tabulation manquant | 2 340 | S02 **2 340** | Label, Rectangle, Image, Galerie à TabIndex absent ou négatif ; Entrée, Liste déroulante, Minuterie non comptées (défaut 0 supposé) ; TabIndex en formule non compté (`ele_lblDetV`) ; `Visible: =false` au niveau de l'écran exclu (3 `pmj_lblCalc*`). |
| Le focus n'est pas visible | 1 204 | S03 **1 204** | Toutes les étiquettes (Label) sans FocusedBorderThickness > 0 (1 207 − 3 cachées). Rectangles et images sans FocusedBorderThickness NE sont PAS comptés par Studio. |
| Conseil « ordre des éléments » | 16 | S04 **16** | TabIndex littéral > 0 ; les 16 sont sur Scr_ProjMaj (`pmj_btnEnregistrer`, `pmj_txtFin`… cités). |
| Variable non utilisée (App) | 8 | R09 **8** | Variable globale posée par Set, jamais lue. Les 8 : gAnim, gEtageOk, gMsCarte, gMsCharge, gMsEl, gMsEtage, gProjExportLu, gProjJustifPartiel (exemple de Studio). |
| Médias inutilisés | 22 | D03 0 | Aucune propriété Image ne nomme un média (toutes sont des `data:` ou des UDF SVG) : les 22 médias hérités de V2 se retirent sans effet. Liste des médias non visible dans le YAML. |
| « Les lignes récupérées… » | 24 | P04 **24** | ClearCollect/Collect dont le 2e argument est une liste ENTIÈRE, dans un écran (les exemples de Studio y sont tous : gar_btnCharger, gar_lblReessayer, Scr_Garde ×3, loc_btnVoir, loc_btnExtra, Scr_Local, inf_btnVoir, Scr_Influences, ele_lblVoisin, Scr_Elements). Le même motif dans l'UDF LocCharger n'est pas compté par Studio (P04a). |
| Collection initialisée jamais utilisée | 7 | R13 0 (R13b 25) | **Non reproduit, et règle de Studio fautive sur l'exemple vérifiable** : `eta_btnUtil` remplit colUtil, lue sur l'autre écran (`Scr_Utilisation.yaml:63`, `:278` Items de uti_galUtil). Aucune collection de l'appli n'est remplie sans être lue. App ×3 : App.OnStart/OnError ne sont pas dans le dépôt (colErreurs n'est lue que dans le panneau Variables). |
| Trop de contrôles sur un écran | 9 | P03 8 | Comptes par écran : 330, 291, 216, 207, 203, 175, 160, 147 puis 133 et 133 (Coupe, ProjParam) : aucun seuil simple ne donne 9 ; Studio compte autrement (non vérifié). |
| Utilisez AllItemsCount | 16 | P01 **16** | `CountRows(<galerie nommée>.AllItems)` ; `CountRows(Self.AllItems)` (12, P08) n'est pas compté par Studio. |
| Groupe de 6 au titre non relu | 6 | P07 **6** | ForAll qui écrit (Patch, Collect, Remove…) dans une collection ou une source : uti_btnGo, inf_lblNormales, rel_btnEcrire, Scr_Bordereau, pmj_btnEnregistrer, pmj_btnRejouer — les 6 noms du relevé. |
| Entrée de texte inefficace | 6 | P02 **6** | Entrée à DelayOutput non vrai dont `.Text` est cité ≥ 20 fois (seuil déduit : les 6 ont 25 à 27 citations, la suivante 10). |
| Sources (18) et flux (7) inutilisés | 25 | D04 0 | Aucune formule ne nomme ces 25 noms (hors chaînes) : les retirer de l'appli ne casse aucune formule. Les 22 listes de `colonnes_sources.txt` sont toutes référencées (D02 0). |

Règles 1 à 14 de Studio : R02 « = » 0 ; R03 noms en double 0 ; R03b collisions entre espaces de noms 0 ; R04 préfixes 0 ;
R05 parenthèses 0 ; R15 références à un autre écran 0 ; R16 Navigate/Select/Reset hors écran 0 ; R17 Char 0 ; R18 SetFocus 0
(aucun SetFocus dans l'appli) ; R19 Ungroup chaîne 0 ; R20 fonction de comportement en propriété de données 0 ; R21 rectangle
de ligne sous un décor 0 ; R25 leçon 11 0 ; R26 leçon 9 0 ; F01 FR = to_fr(EN) : identique. `tools/verif_studio.py` sur
rounds/T25/app : OK.

## 1. Constats (du plus grave au moins grave)

Aucun constat bloquant : aucune règle bloquante du contrôleur n'a de constat sur l'appli telle qu'elle est dans Studio.

### [CODE-1] L'appli collée n'est produite par aucune commande et n'est contrôlée par aucun essai
- **Gravité** : majeur (risque réel de régression au prochain collage).
- **Preuve** : `regen_copie.sh` (copie /tmp) : `tools/miha_t21.py` redonne `v10/` à l'identique ; `t23_c.py` puis
  `tools/t23_phase1.py` redonnent `rounds/T23/F1/` à l'identique ; v10 (18 écrans) + F1 (3 écrans, 2 App.Formulas) = 
  `rounds/T25/app/` octet pour octet. MAIS : (a) cet assemblage n'est écrit nulle part (fait à la main, CONSIGNE T25
  « Assemblé depuis v10/ + rounds/T23/F1/ ») ; (b) aucun des 6 essais ne lit F1 ni T25 (`grep -l "T23/F1\|t23_phase1\|rounds/T25"`
  sur les 6 essais : aucun) ; les changements de phase 1 (retrait de « tdblocaux », `cou_btnTdb`, correctif leçon 11
  `galerie_loc`) ne sont gardés que par les `assert` de `tools/t23_phase1.py` ; (c) `rounds/T23/C/sortie/` ne se régénère pas à
  l'identique : `Scr_ProjMaj.yaml` et `Scr_Projets.yaml` y ont été réécrits à 10:13:41, 23 s après les autres fichiers
  (`HoverFill: =gPal.Survol` au lieu de `=If(gSombre, RGBA(…))`, 1 et 6 blocs) — sans effet sur T25 qui prend ces écrans dans v10.
- **Cause** : la chaîne s'arrête à des dossiers intermédiaires (v10, F1) ; la dernière marche est manuelle.
- **Correctif à la source** : un script `tools/t25_assemble.py` (ou une fin de `tools/t23_phase1.py`) qui écrit
  `rounds/T25/app/` (copie de `v10/screens` sauf Scr_Pole et Scr_Coupe, puis F1) et lance en barrière
  `python3 -B rounds/T25/CODE/controle_complet.py --app rounds/T25/app` (sortie 0) et `tools/verif_studio.py`. Les passes
  transverses proposées plus bas (CODE-2, CODE-5) s'y placent, après tous les patchs textuels.
- **Effet visible** : aucun.
- **Critère d'acceptation** : `python3 -B tools/t25_assemble.py && diff -rq` avec l'état collé = identique avant correctifs ;
  contrôleur en sortie 0 ; les 6 essais existants restent « OK ».
- **Risque** : nul (outillage) ; à condition de ne plus copier à la main.

### [CODE-2] Focus clavier invisible sur 58 contrôles cliquables et tabulables
- **Gravité** : majeur (défaut visible pour l'usage au clavier : on ne voit pas où est le focus).
- **Preuve** : règle A03, 58 constats, tous avec OnSelect et TabIndex ≥ 0 mais sans FocusedBorderThickness :
  `lblMsgFermer` ×17 (ex. `Scr_Coupe.yaml:915`), `lblResFermer` ×17 (ex. `Scr_Coupe.yaml:1254`), `lblProjResFermer` ×5,
  `gar_lblReessayer` (`Scr_Garde.yaml:96`), `eta_lblActualiser` (`Scr_Etage.yaml:110`), `inf_lblNormales`, `lblRejouer` ×2,
  `lblAnnuler` ×2, `lblPlanOuvrir` ×2, `imgPlan` ×2, `cou_imgCarteFermer`, `loc_imgBascule`… Studio les compte dans S03
  (« Label interactif 68 » = ces 54 étiquettes + 10 déclencheurs cachés (CODE-4) + 4 étiquettes cliquables à TabIndex −1 voulu ;
  les 4 images ne sont pas comptées par Studio).
- **Cause** : les fabriques `lbl()` (`tools/miha.py:328`) et `img()` (`tools/miha.py:337`) ne posent ni TabIndex ni focus ;
  seul `bouton()` (`tools/miha.py:349`) pose `FocusedBorderThickness: =2`. Les liens « Fermer » viennent de `statut()`
  (`tools/miha.py:445`), `resultats()` (`tools/miha_t12.py:332`), `rounds/T21/F/t21_a.py:548`.
- **Correctif à la source** : dans `lbl()` et `img()` de `tools/miha.py` : si `'OnSelect' in kw` et que le contrôle n'est pas un
  déclencheur caché (texte `=""` et 1 × 1) : `kw.setdefault('TabIndex', '=0')`, `kw.setdefault('FocusedBorderThickness', '=2')`,
  `kw.setdefault('FocusedBorderColor', '=gPal.Focus')`. Tous les générateurs de la chaîne importent ces fabriques
  (`from miha import … lbl, img …` : miha_t12, a_t13, t13b, bordereau, fiche_infl, t16, t20, t21_a, t21_b, t23_b). Les contrôles
  écrits en YAML brut par des patchs (ex. `tools/t23_phase1.py`, RETOUR) relèvent de la passe finale de CODE-1.
- **Effet visible** : oui, seulement quand le contrôle a le focus : cadre de 2 px couleur `gPal.Focus` autour du lien (comme
  les boutons). À signaler à Anand.
- **Critère d'acceptation** : contrôleur A03 = 0 ; S03 ≤ 1 150 (1 204 − 54) ; aucun autre écart du rapport.
- **Risque** : (1) Label@2.5.1 doit accepter FocusedBorderThickness au collage : déduit (Studio vérifie le focus des étiquettes,
  donc la propriété existe) mais non vérifié ; précédent : AccessibleLabel refusé sur Label (`tools/miha.py:12-16`) ;
  à valider sur un écran avant de tout recoller. (2) Les patchs textuels aval (`rep()` à compte imposé : 49 dans
  `rounds/T14/F/optim.py`, 13 dans `rounds/T15/C/t15_c.py`…) peuvent échouer s'ils citent un bloc de ces contrôles : ils échouent
  bruyamment (assert), pas en silence. Relancer les 6 essais.

### [CODE-3] Rail des 3 écrans de F1 dimensionné pour 9 entrées, menu à 8 ; branches « tdblocaux » mortes
- **Gravité** : mineur (aucun effet visible : zone transparente de 48 px sous le rail).
- **Preuve** : R29 : `Scr_Coupe.yaml:1416` et `:1582`, `Scr_LocauxTB.yaml:4264` et `:4433`, `Scr_Pole.yaml:768` et `:934` :
  `Height: =432` ; MenuMetiers a 8 lignes (`App.Formulas.en.pfx:210-219`) × 48 = 384 (les 14 autres écrans à rail ont 384).
  Le mot `"tdblocaux"` reste sur 16 lignes (Scr_LocauxTB 12, Scr_Coupe 2, Scr_Pole 2), clé absente de MenuMetiers.
- **Cause** : `rounds/T23/B/t23_b.py:261-263` et `:329` écrivent 432 en dur (9 entrées) ; `tools/t23_phase1.py` retire l'entrée
  de MenuMetiers sans rétablir les hauteurs ni les branches.
- **Correctif à la source** : dans `tools/t23_phase1.py`, pour Scr_Pole, Scr_Coupe, Scr_LocauxTB : remplacer `Height: =432` par
  `=384` sur `*_galRail` et `*_galRailOuvert` (assert : 2 par écran). Mieux, plus tard : `'Height': '=CountRows(MenuMetiers) * 48'`
  dans `rail()` (`tools/miha_t12.py:372`) — mais `t23_b.py:261` cherche `Height: =384` (assert) : à changer ensemble.
- **Effet visible** : aucun.
- **Critère d'acceptation** : contrôleur R29 = 0.
- **Risque** : faible (3 écrans, remplacement compté).

### [CODE-4] Déclencheurs cachés : 3 morts, 7 appelés par Select()
- **Gravité** : mineur (code mort ; 10 tabulations et focus comptés par Studio).
- **Preuve** : R27 (jamais appelés par Select, aucune autre référence) : `gar_btnCharger` (`Scr_Garde.yaml:139`, OnSelect de
  644 caractères), `inf_btnVoir` (`Scr_Influences.yaml:680`, 1 543), `loc_btnCharger` (`Scr_Local.yaml:924`, 872) ; ce sont des
  étiquettes de 1 × 1 px sans texte. R28 (appelés par Select) : cou_btnVoir, eta_btnCharger, eta_btnVoir (4 appels),
  loc_btnExtra (4, 13 347 caractères), loc_btnVoir, prm_btnCharger (3), uti_btnGo. Le commentaire de `rounds/T14/F/optim.py:190`
  parle d'un « Actualiser » (loc_btnCharger) qui n'existe pas sur Scr_Local.
- **Cause** : déclencheurs créés avant les UDF de comportement (`tools/miha_t12.py:451`, `rounds/T13/A/a_t13.py:369`, `:480`) ;
  leur logique a été dupliquée dans OnVisible ; les appels Select ont disparu.
- **Correctif à la source** : retirer les 3 morts. À la source, il faut aussi retirer leurs patchs aval (`rounds/T14/F/optim.py:191`
  `rep_prop(y, 'loc_btnCharger', …)`, `optim.py:231` compte 2 pour inf_btnVoir) ; plus sûr : les retirer dans la passe finale
  de CODE-1 (par nom, assert de présence). Les 7 autres : plus tard, en UDF de comportement (comme ProjetsCharger, LocCharger).
- **Effet visible** : aucun.
- **Critère d'acceptation** : R27 = 0 ; S02 et S03 baissent de 3.
- **Risque** : faible en passe finale ; moyen à la source (patchs à compte imposé).

### [CODE-5] 16 `CountRows(galerie.AllItems)` au lieu de `AllItemsCount`
- **Gravité** : mineur (Studio, performances : 16).
- **Preuve** : P01 : `Scr_Coupe.yaml:756`, `Scr_Etage.yaml:812`, Scr_LocauxTB ×11 (`:600` à `:3715`), `Scr_ProjAtlas.yaml:2209`,
  `Scr_ProjFile.yaml:2251`, `Scr_ProjPlanning.yaml:2269`.
- **Cause** : `tools/miha_t12.py:648`, `:843` ; `rounds/T23/B/t23_b.py:422`, `:821`, `:994` ; `rounds/T21/F/t21_b.py:266`, `:1006`.
- **Correctif à la source** : dans ces lignes, `X.AllItemsCount` au lieu de `CountRows(X.AllItems)` ; ou en passe finale
  (CODE-1) : `re.sub(r'CountRows\((\w+)\.AllItems\)', r'\1.AllItemsCount', …)` hors `Self`. La propriété est déjà acceptée par
  Studio (`Scr_Pole.yaml:160` `pol_galPoles.AllItemsCount`, même forme qu'à `tools/miha.py:520`) et connue du simulateur des essais (`rounds/T20/B/pfx.py:446`).
- **Effet visible** : aucun (galeries sur collections : même nombre).
- **Critère d'acceptation** : P01 = 0 ; essais T21 et T23 OK.
- **Risque** : faible.

### [CODE-6] 8 variables globales posées jamais lues (Studio : 8) — dont une troncature silencieuse
- **Gravité** : mineur (gProjJustifPartiel : défaut latent) ; bruit pour les 5 autres.
- **Preuve** : R09 : gProjJustifPartiel (`rounds/T21/F/t21_a.py:346`) est posé quand la lecture des justificatifs atteint
  ProjLimiteLignes (2 000) mais n'est affiché nulle part, alors que son jumeau gProjJournalPartiel l'est (`t21_a.py:275`, `:833`).
  gProjExportLu (`t21_a.py:372`) jamais lu. gAnim posé 21 fois (`tools/miha_t12.py:219` THEME_INIT, `:465` garde), jamais lu.
  Mesures de temps gMsCharge (`miha_t12.py:433`), gMsCarte (`:596`), gMsEtage (`:679`), gMsEl (`rounds/T13/B/t13b.py:78`) :
  lues seulement dans le panneau Variables. gEtageOk (`rounds/T15/F/t15.py:93-94`) : sert à donner le même type aux deux
  branches de IfError.
- **Cause** : variables de diagnostic ou de typage ; affichage de la troncature oublié pour les justificatifs.
- **Correctif à la source** : afficher gProjJustifPartiel dans l'onglet Justificatifs comme le journal (`t21_a.py`, texte du
  type « liste lue en partie (2 000 premières lignes) ») ; supprimer `Set(gProjExportLu, Now())` (`t21_a.py:372`) et
  `Set(gAnim, true)` (`miha_t12.py:219` et `:465`) ; garder gMs* et gEtageOk (bruit assumé, 5 avertissements restants).
- **Effet visible** : un texte seulement si un jour Exports MIHA dépasse 2 000 justificatifs (4 aujourd'hui,
  `colonnes_sources.txt`). Aucun sinon.
- **Critère d'acceptation** : R09 = 5 (gMs* ×4, gEtageOk).
- **Risque** : faible ; `rounds/T23/C/essai_t23.py:48` et les runtimes de simulation citent gAnim (état initial, sans assert sur sa
  présence dans l'appli).

### [CODE-7] Leçon 6 : 3 variables de contexte de Scr_ProjMaj posées seulement par Navigate
- **Gravité** : mineur (fonctionne aujourd'hui : les Navigate existent dans Scr_Projets, Scr_ProjFile, Scr_ProjPlanning).
- **Preuve** : R10 : locMajProjet lue 239 fois (`Scr_ProjMaj.yaml:6`), locMajMode 72 (`:13`), locMajRetour 6 (`:91`) ; l'OnVisible
  pose locMajNatureInit, locMajOnglet… mais pas ces trois.
- **Cause** : `rounds/T21/F/t21_a.py:1719-1723` (OnVisible de `scr_projmaj()`).
- **Correctif à la source** : ajouter `locMajProjet: locMajProjet, locMajMode: locMajMode, locMajRetour: locMajRetour` dans
  l'UpdateContext de `t21_a.py:1720-1722` (réaffectation à elle-même : garde la valeur passée par Navigate).
- **Effet visible** : aucun.
- **Critère d'acceptation** : R10 = 0 ; essai_a et essai_b OK.
- **Risque** : faible (aucun patch aval ne cite ce texte : `grep` sur t21_b.py, t23_a.py, t23_b.py).

### [CODE-8] Leçon 13 : division par une colonne de ThisItem gardée par `= 0` au lieu de Max(…, 1)
- **Gravité** : mineur, à vérifier.
- **Preuve** : R24 : `Scr_Projets.yaml:1579` `prj_rectGrMB.Width: If(ThisItem.Total = 0, 0, RoundDown(36 * ThisItem.N / ThisItem.Total, 0))`.
- **Cause** : `rounds/T21/F/t21_a.py:867`.
- **Correctif à la source** : `RoundDown(36 * ThisItem.N / Max(ThisItem.Total, 1), 0)` (forme de la leçon 13).
- **Effet visible** : aucun quand Total > 0.
- **Critère d'acceptation** : R24 = 0 ; aucune ligne prj_rectGrMB dans colErreurs (contenu non relevé à ce stade).
- **Risque** : nul. Le comportement de `Blank() = 0` sur une ligne vide n'est pas vérifié ici.

### [CODE-9] Six entrées de Scr_ProjMaj recalculent quatre formules de 3 000 à 6 350 caractères à chaque frappe
- **Gravité** : mineur (Studio : « Entrée de texte inefficace » 6).
- **Preuve** : P02 : pmj_txtBudget, Estim, Engage, Facture, Debut, Fin (`Scr_ProjMaj.yaml:809` à `:1205`), `DelayOutput: =false`,
  `.Text` cité 25 à 27 fois, dans pmj_lblRes.Text (5 830 car.), pmj_lblCalcBloque.Text (6 350), pmj_lblCalcPoints.Text (3 303),
  pmj_lblCalcNotes.Text (3 056) et pmj_btnEnregistrer.OnSelect.
- **Cause** : `rounds/T21/F/t21_a.py:1549` (`'DelayOutput': '=false'`), choix de T20 (`rounds/T20/B/PROPOSITION.md:42` : avec
  DelayOutput vrai, `.Text` peut avoir 0,5 s de retard au moment du clic).
- **Correctif à la source** : décision PA/AP : soit `DelayOutput: =true` à `t21_a.py:1549` pour ces 6 champs (Studio passe à 0,
  risque du retard au clic à mesurer), soit garder `false` (bruit assumé).
- **Effet visible** : avec `true`, le contrôle en direct sous les champs se met à jour 0,5 s après la frappe.
- **Critère d'acceptation** : P02 = 0 si `true` ; essai T21 A (mise à jour : refus, succès) OK.
- **Risque** : moyen (valeur lue au clic sur Enregistrer).

### [CODE-10] Leçon 7 : ProjRangDans recalculé 13 fois dans 7 propriétés de Scr_Projets
- **Gravité** : mineur (performances).
- **Preuve** : R22 : `App.Formulas.en.pfx:453` `ProjRangDans = LookUp(ForAll(Sequence(CountRows(t)), {i: Value, n: Index(t, Value).Num}), …)` ;
  appelé avec un `ProjOrdre(Filter(colProj, …))` complet dans prj_lblVuRang.Text (1), prj_imgVuPrec.Image (3),
  prj_imgVuSuiv.Image (3), prj_btnVuPrec.DisplayMode (3), prj_btnVuSuiv.DisplayMode (3) (`Scr_Projets.yaml:2541` à `:2676`).
  Les 7 autres motifs (Scr_Historique, cou_galTours) portent sur de petites tables (historique d'un local, blocs d'un site).
- **Cause** : `rounds/T21/F/t21_a.py:252` et `RANG` (`t21_a.py:1074`) inséré tel quel dans chaque propriété.
- **Correctif à la source** : calculer le rang une fois (variable de contexte posée à l'ouverture de la vue et au clic
  précédent/suivant, ou une seule propriété cachée lue par les autres) — à arbitrer avec AP.
- **Effet visible** : aucun.
- **Critère d'acceptation** : `ProjRangDans(` présent au plus une fois dans Scr_Projets.
- **Risque** : moyen (navigation précédent/suivant à re-tester, essai T21 A).

### [CODE-11] 5 noms d'App.Formulas jamais utilisés
- **Gravité** : bruit (Studio ne les signale pas).
- **Preuve** : R14 : EtageNorme (`App.Formulas.en.pfx:230`, source `tools/miha.py:285`), LocPole (`:587`), LocEtage (`:590`),
  LocPoles (`:593`), type TLocDefauts (`:545`) (`rounds/T23/A/t23_a.py:186`, `:189`, `:194`, `:76`).
- **Correctif à la source** : aucun pour T25. LocEtage est appelé par l'essai `rounds/T23/A/essai_t23a.py:735` : le retirer
  casserait l'essai.
- **Effet visible** : aucun. **Critère** : sans objet. **Risque** : nul si l'on ne touche à rien.

### [CODE-12] Écarts de Studio qui sont du bruit (aucun défaut d'usage)
- **Gravité** : bruit.
- **Preuve et tri** :
  - S01 (1 037) : 1 035 rectangles et images décoratifs (fonds, barres, pictogrammes ; aucun interactif sans étiquette :
    A02 = 0). Les 2 contrôles interactifs comptés (`loc_ddVal`, `prm_txtTexte`) ont `AccessibleLabel: =ThisItem.lib` /
    `=ThisItem.Lib`, vide seulement dans le modèle de galerie vide.
  - S02 (2 340) : 2 305 contrôles non interactifs ; 35 interactifs à TabIndex −1 voulu : 20 voiles « Fermer le menu » ou
    « Annuler » (`tools/miha_t12.py:379`, `:397`) et 5 autres voiles ou doublons de clic (cou_lblCase/cou_lblCaseB doublés par
    cou_btnCase/cou_btnCaseB tabulables, fil_lblPerimVoile, pla_lblPerimVoile, prj_imgExVoile), 10 déclencheurs cachés (CODE-4).
    A01 n'a donc aucun vrai défaut.
  - P04 (24) : listes copiées entières, toutes sous 2 000 éléments (la plus grosse : Helora - Business Units, 402).
  - P07 (6) : écritures en boucle ; risque d'écriture partielle si une ligne échoue au milieu (uti_btnGo écrit HEL-ISE, l'index,
    le journal et Heloise dans un ForAll) : à juger par SP et PA, pas un écart de code.
  - P06 (18, info, non compté par Studio) : les 17 champs « Aller à » (`tools/miha_t12.py:289`, sans DelayOutput alors que
    l’ancienne fabrique `tools/miha.py:395` le posait) et `loc_txtVal` ont OnChange sans DelayOutput. L'annexe T12
    (`rounds/T12/A/annexe_formules.md:193`) envisage qu'une pause de DelayOutput déclenche OnChange en pleine frappe : choix
    probablement voulu, non vérifié ; à juger par PA.
  - R13 / Studio 7 : faux positif vérifié pour eta_btnUtil (voir le tableau de la section 0). R23 (15 Ungroup sans filtre) : heuristique ; plusieurs portent sur des
    tables fixes non vides (ex. `pmj_ddPhase.Items` sur ProjStatuts) : aucun défaut confirmé.
- **Correctif à la source** : aucun pour le code ; les décisions S01 et S02 reviennent à AP.
- **Effet visible** : aucun. **Critère** : les chiffres du rapport restent stables. **Risque** : nul.

### [CODE-13] Chaîne : outillage fragile à corriger plus tard (pas pour T25)
- **Gravité** : mineur (maintenance).
- **Preuve** : chemins absolus `/home/claude/norah` dans 92 fichiers .py et .sh du dépôt (réécrits par `regen_copie.sh` pour la copie) ;
  effets de bord à l'import (`os.makedirs` : `tools/miha.py:106`, `tools/miha_t13.py:19`, `tools/miha_t14.py:13`,
  `tools/miha_t15.py:20`, `tools/miha_t20.py:13`) ; une quinzaine de couches successives de patchs textuels à compte imposé (`rep()` : 49 dans
  `rounds/T14/F/optim.py`, 13 dans `t15_c.py`, 8 dans `t16.py` ; `assert` : 17 dans `t16.py` et `t20.py`) : un correctif
  « à la source » en amont (miha.py, miha_t12.py) se propage partout mais casse bruyamment les patchs aval qui citent le texte
  modifié ; un correctif en aval ne remonte pas.
- **Correctif** : constante de racine unique (variable d'environnement) ; pas d'écriture à l'import ; pour les correctifs
  transverses (focus, AllItemsCount, retrait de contrôles morts, hauteurs), la passe finale de CODE-1.
- **Effet visible** : aucun. **Critère** : `regen_copie.sh` sans `sed`. **Risque** : faible, hors T25.

## 2. Où corriger chaque famille (synthèse pour l'arbitre)

| Famille | Où (fonction, ligne) | Propagation | Risque |
|---|---|---|---|
| Focus des étiquettes et images cliquables | `tools/miha.py:328` lbl(), `:337` img() | tous les écrans (fabriques communes) ; YAML brut des patchs : passe finale | Label/FocusedBorderThickness au collage à confirmer ; asserts aval |
| AllItemsCount | 7 lignes (CODE-5) ou passe finale | toute l'appli | faible |
| Déclencheurs morts | passe finale par nom (ou miha_t12.py:451, a_t13.py:369, :480 + optim.py:191, :231) | 3 écrans | faible / moyen |
| Hauteur du rail | `tools/t23_phase1.py` (ou miha_t12.py:372 + t23_b.py:261, :329) | 3 écrans / 18 écrans | faible |
| Leçon 6 Scr_ProjMaj | `rounds/T21/F/t21_a.py:1720-1722` | 1 écran | faible |
| Leçon 13 | `rounds/T21/F/t21_a.py:867` | 1 contrôle | nul |
| Variables jamais lues | `t21_a.py:346`, `:372` ; `miha_t12.py:219`, `:465` | App + 21 écrans | faible |
| Entrées inefficaces | `t21_a.py:1549` | 6 champs | moyen |
| ProjRangDans | `t21_a.py:252`, `:1074` | Scr_Projets | moyen |

## 3. Essais existants : ce qu'ils couvrent, ce qui manque

Lancés sur la copie `/tmp/miha_copie` (le dépôt n'est pas touché) : les 6 finissent par « OK »
(`verif_studio v10` OK ; essai_a OK ; essai_b --avec-a OK ; essai_t23a OK ; controle_t23b OK ; essai_t23 --autotest OK, 13/13 fautes vues).

| Essai | Couvre | Ne couvre pas |
|---|---|---|
| `tools/verif_studio.py` | leçons 1 à 5 sur des YAML et un pfx | noms, identifiants, variables, collections, accessibilité, performances, leçons 6 à 14 |
| `rounds/T21/A/essai_a.py` | v9 régénéré ; module Projets de A : YAML, fxcheck, noms uniques, contrat, IfError, navigation, écritures, accessibilité de ses écrans, simulation sur données T17 | autres écrans, T23, F1, T25 |
| `rounds/T21/B/essai_b.py --avec-a` | Planning, Atlas, File : mêmes familles, 169 vérifications simulées | idem |
| `rounds/T23/A/essai_t23a.py` | couche Loc* : syntaxe, contrat, leçons 2, 4, 7, simulation sur `bu_par_bloc.txt` | écrans |
| `rounds/T23/B/controle_t23b.py` | Scr_LocauxTB et Scr_Pole : verif_studio, règles 6 et 7 sur l'écran de B, contrat, simulation | autres écrans ; F1 |
| `rounds/T23/C/essai_t23.py --autotest` | assemblage T23 (sortie de C, encore avec « tdblocaux ») : base v10, fxcheck, verif_studio, noms, contrat, navigation, règles 6 à 8, lenteur, simulation | F1 (phase 1), T25 |

Manque (le contrôleur de CODE couvre les points 1 à 6) : 1. un essai sur l'appli collée (`rounds/T25/app`) ; 2. variables et
collections posées/lues dans toute l'appli ; 3. noms inutilisés et collisions d'espaces de noms ; 4. références d'un écran à un
autre, fonctions de comportement en propriété de données ; 5. compteurs de Studio (accessibilité, performances) ; 6. hauteurs de
galeries sur tables fixes ; 7. leçons 9, 10, 12, 13 (seule une heuristique pour 12 et 13) ; 8. App.OnError et App.OnStart
(hors dépôt, non testables).

## 4. Ce qui n'est pas vérifié
Règle exacte de Studio pour les 65 avertissements de délégation, les 7 collections, les 9 écrans « trop de contrôles » ;
acceptation de FocusedBorderThickness sur Label@2.5.1 au collage ; contenu de colErreurs (33 lignes) ; App.OnStart et
App.OnError (non relevés) ; comportement de `ThisItem.Total = 0` sur une ligne vide.

## Résumé (10 lignes)
1. Contrôleur `controle_complet.py` (53 règles, autotest 33 cas OK, mutation 7/7) et rapport chiffré par règle et par écran.
2. Il reproduit exactement 9 compteurs de Studio : 1 037, 2 340, 1 204, 16 (accessibilité), 8, 24, 16, 6, 6 (performances).
3. Non reproduits : délégation 65, collections 7 (faux positif vérifié : colUtil lue sur Scr_Utilisation), trop de contrôles 9/8.
4. Aucun constat bloquant : 0 identifiant inconnu, 0 doublon, 0 « = » manquant, 0 référence croisée, sources et médias inutilisés retirables sans effet.
5. Majeur : 58 liens et images cliquables sans focus visible ; corriger dans `lbl()`/`img()` de `tools/miha.py` (effet visible au focus).
6. Majeur : l'appli collée est reproductible octet pour octet, mais son assemblage v10 + F1 est manuel et aucun essai ne la lit.
7. Mineurs : rail à 432 au lieu de 384 sur 3 écrans de F1, 3 déclencheurs morts, 16 AllItemsCount, leçon 6 sur Scr_ProjMaj, leçon 13 sur prj_rectGrMB.
8. gProjJustifPartiel (troncature des justificatifs) n'est jamais affiché ; 5 des 8 « variables non utilisées » sont des mesures ou du typage à garder.
9. Correctifs transverses à placer dans une passe finale d'assemblage (après la quinzaine de couches de patchs textuels), barrière : le contrôleur en sortie 0.
10. Les 6 essais existants passent sur une copie ; ils ne couvrent ni F1 ni T25 ni les compteurs de Studio.
