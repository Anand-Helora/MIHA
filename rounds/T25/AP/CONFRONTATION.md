# T25 — Rôle AP — Tour 2 (confrontation)

Lus : `PA/CONSTATS.md`, `SP/CONSTATS.md`, `CODE/CONSTATS.md` et `rapport_controle.txt`, `COORD/CONSTATS.md` (COORD-1, capture
`rounds/A_FAIRE/2026-12-10_influences_panneau_coupe.png`), `data/STUDIO_VERIFICATEUR.md` (mis à jour : App.OnStart, App.OnError, colErreurs).
Nouveaux scripts (dans `rounds/T25/AP/`, `python3 -B`, lecture seule) :
- `simulation_t2.py` : comptes attendus du vérificateur après la liste A, puis après les essais 1 et 2 ;
- `dependances_ltb.py [app]` : test d'A-7 (sortie 0 si le clic d'onglet n'écrit plus `gLocNav`) ;
- `essai_glocvue.py` : applique A-7 à une **copie** du YAML produit (`essai_glocvue/`) et lance les contrôles ;
- `essai_influences.py` + `largeur.py` (copie Python de `LargeurTexte`) : test d'A-8 (COORD-1) ;
- `regles_studio.py` : nouvelle colonne `def_focus_reel` (étiquettes **et** images cliquables focalisables sans cadre : 58, comme CODE A03).

## 1. Réponses aux autres

### CODE
- **Accord** sur la reproduction des compteurs. **Correction de mon tour 1** : l'écart de 3 « étiquettes manquantes » (1 037 contre 1 034)
  est expliqué par CODE (S01) : `pol_rectTdb` (`If(…, "", …)`), `loc_ddVal` (`=ThisItem.lib`), `prm_txtTexte` (`=ThisItem.Lib`). Ces trois
  noms ne sont vides que dans le modèle d'une galerie vide : bruit (C-3).
- **CODE-2 : accord, et je réduis mon AP-3 à sa portée** : cadre de focus sur les **58** contrôles cliquables et focalisables (54 étiquettes,
  dont `ele_lblDetV` à TabIndex calculé, et 4 images), pas sur les 1 147 étiquettes statiques tant que l'essai 1 n'est pas fait (point 1).
  Le `setdefault('TabIndex', '=0')` de CODE-2 est inutile (les 58 ont déjà TabIndex) : je ne le reprends pas, pour ne rien changer d'autre.
- **CODE-1 (passe finale d'assemblage) : accord** ; j'y place le retrait des 3 déclencheurs morts (A-4), comme CODE-4.
- **CODE-3, CODE-6, CODE-7, CODE-8 : accord** (hors de mon rôle ; aucun effet d'accessibilité). CODE-6 : je me range à « garder gMs* et gEtageOk ».
- **CODE-9 = mon AP-12** : B (essai, la vérification en direct se mettrait à jour 0,5 s après la frappe).
- **CODE-10 (ProjRangDans ×13)** : d'accord sur le constat, pas sur l'urgence : 276 projets, recalcul seulement quand `gProj` ou `locProjet`
  change ; une variable de contexte « rang » pourrait devenir fausse si un filtre change sans la reposer. D.
- **« Trop de contrôles » 9 (non reproduit par CODE, P03 8)** : en comptant les contrôles **hors modèles de galerie**, les 9 premiers écrans
  ont de 238 à 90 contrôles et le 10e en a 83 : un seuil entre 84 et 90 donne exactement 9 (hypothèse, non vérifiée par Studio).
- **CODE-12 P06** (17 « Aller à » sans DelayOutput) : accord, bruit voulu (avec DelayOutput vrai, la recherche se lancerait en pleine frappe).

### PA
- **PA-19 et mon AP-5 convergent** : la lecture de « Services » ne porte que sur **489 lignes** (6 051 = 489 services + 5 562 noms,
  `docs/T13_journal_sharepoint.md:6`, repris par SP) ; le filtrage `Title in colLocBU.Cle` fait au plus 489 × 402 comparaisons. Ce
  volume ne peut pas expliquer une minute. Or `ltb_tmrCharge` (Duration 60 000, `Scr_LocauxTB.yaml:4545`) retire le voile `ltb_imgCharge`
  au bout de 60 s. « ~1 min » correspond donc au garde-fou : la suite `Set(gCharge, "…"); LocServicesCharger(); Set(gCharge, "")` n'est
  pas allée au bout (lecture restée en attente dans Studio, ou chaîne interrompue). C'est une hypothèse, pas un fait mesuré.
  **Désaccord** sur « passer le garde-fou à 120 s » : avant de le faire, il faut mesurer (A-6).
- **PA-9** (griser l'en-tête pendant une modification) : sans objection d'accessibilité. Un contrôle désactivé sort de la navigation au
  clavier (documentation Microsoft) et l'ordre de tabulation reste cohérent. Changement visible : B (hors AP).
- **PA-12** (cases d'étages inexistants grisées) : si on le fait, le gris doit garder un contraste de 3:1 contre le fond de la coupe,
  et l'AccessibleLabel doit dire « sans locaux ». D.
- PA-1 à PA-8, PA-10 à PA-18, PA-20 à PA-25 : rien à redire du point de vue AP.

### SP
- **SP-11 = mon AP-20** (24 lectures de listes ≤ 402 éléments) : accord, bruit ; il en restera 20 après A-4.
- **SP-12** (18 sources et 7 flux inutilisés) : accord ; gain au lancement (moins de connexions) non mesuré ; accord d'Anand → B-9.
- Le chiffre de 489 lignes « Service » relevé par SP tranche le point 4 (ci-dessus).

### COORD-1 (Influences, panneau coupé) : voir point 2 et A-8.

---

## 2. Réponses aux quatre points

### (1) Cadres de focus : le clic souris les fait-il apparaître pour tous ?
- **Ce qui est sûr** (documentation Microsoft, propriétés d'accessibilité) : un contrôle à TabIndex ≥ 0 entre dans la navigation au
  clavier ; à -1 (le défaut des étiquettes et des images), il n'y entre pas ; masqué ou désactivé, il n'y entre pas non plus.
- **Ce qui n'est pas vérifié** : la documentation lue ne dit pas si un clic souris donne le focus à une étiquette ou à un rectangle classique,
  ni si le cadre s'affiche alors. Je n'ai trouvé aucune propriété des contrôles classiques qui réserve le cadre au seul focus clavier.
- **Ce que l'appli fait déjà** : les 389 rectangles cliquables de MIHA (tous les boutons, tuiles, lignes de galerie) ont déjà
  `TabIndex 0` et un cadre de focus `FocusedBorderThickness 2` (couleur `gPal.Focus`, ou blanc dans l'en-tête). Ce qu'un clic produit sur
  eux aujourd'hui se produira à l'identique sur les 58 contrôles ajoutés. Aucune forme visuelle nouvelle n'apparaît.
- **Forme la plus discrète et conforme** : 2 px, `gPal.Focus` (contraste 9,8:1 sur Fond clair, 8,4:1 sur Surface sombre), seulement sur
  les contrôles cliquables **et** focalisables. 1 px serait moins visible que les boutons voisins, pour un gain nul. Sur `gar_lblReessayer`
  (fond fixe sombre) : `#5FD0CA`, comme les tuiles de la garde.
- **Classement** : **A** pour les 58 (le cadre visible est la correction du défaut WCAG 2.4.7). **B** pour les 1 147 étiquettes statiques
  (épaisseur posée seulement pour faire taire Studio), et seulement si l'essai 1 montre qu'un clic sur une étiquette à TabIndex -1
  n'affiche rien.

### (2) COORD-1 : correctif sans toucher aux titres et valeurs courts
- **Cause** (capture et `Scr_Influences.yaml:450-605`) : hauteurs fixes (titre 48, lignes 34) pour des textes qui passent sur 2 lignes
  ou plus.
- **Avis sur la galerie à hauteur variable et AutoHeight** : à ne pas faire dans ce lot. Aucune galerie de l'appli n'a d'autre variante
  que Vertical ou Horizontal (117 galeries), et aucun contrôle n'utilise AutoHeight. L'acceptation au collage YAML n'est donc pas
  vérifiée, et DECISIONS §A.2 garde les versions exportées. Dans une galerie à TemplateSize fixe, une étiquette en AutoHeight ne fait
  pas grandir la ligne.
- **Retenu** : des hauteurs calculées par `LargeurTexte` (UDF déjà collée et employée 103 fois dans les écrans). Mesures calées sur la
  capture : le titre AM (468 px estimés pour 375 utiles) passe bien sur 2 lignes ; AM2 (270 px pour 211 utiles) aussi.
  - titre : 48 si une ligne (inchangé), sinon `10 + 27 × lignes` (64 pour 2 lignes) ; sous-titre placé sous le titre (202 inchangé
    pour une ligne) ; galerie placée 26 px sous le sous-titre, bas fixe à 500 (228 et 272 inchangés pour une ligne) ;
  - lignes : 34 si tous les libellés de la famille tiennent sur une ligne (inchangé) ; sinon la plus grande hauteur entre 40 et 48 qui
    loge toutes les valeurs sans défilement. Une barre de défilement n'apparaît que si les valeurs ne tiennent pas à 40 px ;
  - libellé : texte entier s'il tient sur 2 lignes ; sinon coupé au dernier mot entier avec « … ». Le texte complet reste dans l'info-bulle
    et dans le nom accessible de la ligne (`inf_btnV.AccessibleLabel`), donc rien n'est perdu au lecteur d'écran ;
  - les autres contrôles de la ligne prennent `Parent.TemplateHeight` ; marges hautes et basses du libellé : 5 (le défaut actuel) en une
    ligne, 1 en deux lignes.
- `essai_influences.py` : famille courte → 48, 202, 228, 272, 34, marges 5, pas de barre (à l'identique). Famille AM → titre 64,
  sous-titre 218, galerie 244 / 256, lignes 42, 6 valeurs sans barre, AM1 affiché « Absence de présence nuisible des courants vagabonds,
  des… ». Les libellés courts de l'essai sont fictifs ; ceux d'AM sont lus sur la capture, et la fin d'AM1 n'y est pas lisible.

### (3) Stratégie finale « taquet manquant » et « étiquette manquante »
**On applique** (A, sans essai) : focus des 58 (A-2), retrait des 3 déclencheurs morts (A-4), retrait de TabIndex > 0 (A-3). Comptes
attendus (`simulation_t2.py`) : taquet 2 340 → 2 337, focus 1 204 → 1 147, étiquette 1 037 (inchangé), ordre 16 → 0, focus
invisible réel 58 → 0, arrêts de tabulation 506 (inchangé).

**On documente comme bruit** (C, registre à joindre au dépôt avec `regles_studio.py` comme garde-fou ; critère : `def_sans_tab`,
`def_focus_reel`, `def_sans_nom` restent à 0) :
- **taquet** : 1 136 étiquettes statiques. Aucune solution neutre : TabIndex 0 les rendrait toutes tabulables, soit 506 → 2 846 arrêts.
  S'y ajoutent 23 voiles de fermeture et 2 étiquettes de la coupe (TabIndex -1 voulu, une commande clavier existe), et, **tant que les
  essais ne disent pas le contraire**, 1 065 décors (rectangles et images), 104 galeries et 7 déclencheurs de `Select()` ;
- **étiquette** : 1 034 décors (AccessibleLabel vide, qui masque le contrôle au lecteur d'écran : c'est la pratique documentée par
  Microsoft ; donner un texte au décor serait un échec WCAG 1.1.1, technique F39), et les 3 noms vides seulement en modèle vide (C-3) ;
- **focus** : 1 147 étiquettes statiques, tant que l'essai 1 n'est pas fait.

**Si les essais réussissent** (B) : focus → 0 (essai 1) ; taquet → 1 303 et étiquette → 3 (essai 2 : décor en TabIndex 0 + Disabled,
hors navigation selon la documentation et déjà masqué au lecteur d'écran). Le reste est irréductible sans dégrader le clavier.

**Essais dans Studio, au plus 3, par ordre d'utilité** (chacun réversible ; aucune écriture SharePoint) :
1. **Essai 1 — cadre de focus des étiquettes** (décide A-2 au collage et B-1). Sur Scr_Etage, poser `FocusedBorderThickness = 2` et
   `FocusedBorderColor = gPal.Focus` sur `eta_lblActualiser` (cliquable, TabIndex 0, toujours visible) et sur `eta_lblFil0` (statique,
   citée par Studio). En aperçu : (a) la propriété est acceptée ; (b) au clic souris sur « Actualiser », le cadre apparaît-il ? Comparer
   avec un clic sur un bouton rectangle existant (`eta_btnSel`) ; (c) au clic sur `eta_lblFil0`, aucun cadre ne doit apparaître ;
   (d) Tab atteint « Actualiser » avec le cadre ; (e) Revérifier : les deux sortent de « focus non visible ».
2. **Essai 2 — décor neutre pour le vérificateur** (décide B-2, jusqu'à −1 034 taquets et −1 034 étiquettes). Sur `eta_rectEntete`
   (rectangle, `DisabledFill = Self.Fill`) et `eta_imgLoupe` (image) : `TabIndex = 0`, `DisplayMode = DisplayMode.Disabled`. Vérifier :
   rendu identique dans les deux thèmes ; Tab ne s'y arrête pas ; Revérifier : taquet et étiquette pour ces deux contrôles.
3. **Essai 3, selon le résultat de l'essai 2** : si l'étiquette reste signalée sur le rectangle, remplacer `eta_rectEntete` par une
   étiquette vide (`Text ""`, même position, taille et Fill) et comparer le rendu et le vérificateur (B-3, −730 étiquettes). Si l'essai 2
   a tout levé, faire à la place `pol_galPoles.TabIndex = 0` : la galerie ajoute-t-elle un arrêt avant sa première tuile ? (B-4, −104).
Reportés (D) : Select sur un contrôle masqué (E3), DelayOutput (E7). L'ordre clavier de Scr_ProjMaj après A-3 n'est pas un essai : c'est
la recette d'A-3.

### (4) AP-5 Scr_LocauxTB : correctif exact et sûr
Deux correctifs, aucun changement visible : A-6 (mesurer) et A-7 (onglet dans `gLocVue`). **Pas de cache** de `LocServicesRappro` :
avec 489 lignes le gain est négligeable, et une valeur gardée deviendrait fausse si une seule des 7 entrées de site l'oubliait (C-6).
Simulation d'A-7 sur une copie (`essai_glocvue.py`) : 14 écritures et 54 lectures réécrites, parenthèses équilibrées, `verif_studio`
OK, `dependances_ltb.py` OK. Le clic d'onglet n'écrit plus `gLocNav` : il ne fait réévaluer que les 52 propriétés qui lisent `gLocVue`,
au lieu des 122 propriétés et des 10 galeries qui dépendent de `gLocNav`.

---

## 3. LISTE FINALE

### A — à appliquer maintenant (chaque « avant » est unique dans son fichier : vérifié par `grep -cF` = 1)

**A-1 Cadre de focus visible sur les 6 boutons d'écriture et de dialogue** (AP-1 ; bug : 1,0:1 en sombre). Ajouter l'argument
`FocusedBorderColor` (blanc sur vert en clair 5,20:1, noir sur turquoise en sombre 9,52:1, forme déjà employée par le module Projets).
- `tools/miha_t12.py` (dlgRester, l. 406)
  avant : `f'="Rester sur " & {lieu}', Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', Visible=v)},`
  après : `f'="Rester sur " & {lieu}', Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', Visible=v, FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)')},`
- `tools/miha_t12.py` (eta_btnUtil, l. 833)
  avant : `Fill='=gPal.AccentTexte', Visible='=locSel', DisplayMode='=If(IsEmpty(colSel), DisplayMode.Disabled, DisplayMode.Edit)')},`
  après : `Fill='=gPal.AccentTexte', Visible='=locSel', DisplayMode='=If(IsEmpty(colSel), DisplayMode.Disabled, DisplayMode.Edit)', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)')},`
- `tools/miha_t12.py` (uti_btnEcrire, l. 1288)
  avant : `'=If(locConfirm, "Confirmer : écrire dans HEL-ISE, Heloise et le journal", "Relire et écrire")', Fill='=gPal.AccentTexte',`
  après : `'=If(locConfirm, "Confirmer : écrire dans HEL-ISE, Heloise et le journal", "Relire et écrire")', Fill='=gPal.AccentTexte', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',`
- `rounds/T13/A/a_t13.py` (rel_btnEcrire, l. 568)
  avant : `f'="Écrire " & {pl} & If(gRelire = "fiche", " dans HEL-ISE", " dans les influences externes")', Fill='=gPal.AccentTexte',`
  après : `f'="Écrire " & {pl} & If(gRelire = "fiche", " dans HEL-ISE", " dans les influences externes")', Fill='=gPal.AccentTexte', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',`
- **Test** : dans le YAML régénéré, `FocusedBorderColor` de `cou_dlgRester`, `eta_dlgRester`, `loc_dlgRester`, `eta_btnUtil`, `uti_btnEcrire`,
  `rel_btnEcrire` = la formule ci-dessus (`APP=<app> python3 -B montre.py …`) ; en aperçu, Tab jusqu'à « Écrire » : cadre visible dans les deux thèmes.

**A-2 Cadre de focus sur les 58 étiquettes et images cliquables** (AP-3 ∩ CODE-2 ; effet visible = la correction, au focus seulement).
- `tools/miha.py`, fin de `lbl()` (l. 334)
  avant : `    return C('Label@2.5.1', p)`
  après :
  ```python
      if 'OnSelect' in p and p.get('TabIndex', '=-1') != '=-1':
          p.setdefault('FocusedBorderThickness', '=2')
          p.setdefault('FocusedBorderColor', '=gPal.Focus')
      return C('Label@2.5.1', p)
  ```
- `tools/miha.py`, fin de `img()` (l. 340)
  avant : `    return C('Image@2.2.3', p)`
  après : même bloc de trois lignes avant `    return C('Image@2.2.3', p)`.
- `tools/miha_t12.py` (gar_lblReessayer, l. 449)
  avant : `OnSelect=charge_nav, TabIndex='=0')},`
  après : `OnSelect=charge_nav, TabIndex='=0', FocusedBorderColor='=ColorValue("#5FD0CA")')},`
- Les déclencheurs 1 × 1 (sans TabIndex), les voiles et les étiquettes de la coupe (TabIndex -1) ne sont pas touchés. `ele_lblDetV`
  (TabIndex calculé) est inclus.
- **Test** : `python3 -B inventaire_a11y.py <app> && python3 -B regles_studio.py` → `def_focus_reel` = 0, FOCUS = 1 147 (puis 0 si B-1) ;
  CODE A03 = 0. Collage d'abord sur Scr_Etage (essai 1), puis le reste.

**A-3 Plus de TabIndex > 0 sur Scr_ProjMaj** (AP-6 ; 16 conseils).
- `rounds/T21/F/t21_a.py` l. 1665-1668, supprimer :
  ```python
      # ordre de tabulation (T22, remarque commune 3) : l'ordre de lecture du formulaire, le motif après les champs, puis Annuler et Enregistrer
      for nom, c in _tous(ch):
          if nom[len(Q) + 1:] in ORDRE_TAB:
              c['Properties']['TabIndex'] = f'={ORDRE_TAB.index(nom[len(Q) + 1:]) + 1}'
  ```
  (les 16 gardent `TabIndex: =0` posé par `champ()` l. 1549, la galerie l. 1573, la liste l. 1618 et `bouton()` dans `btn_cadre`).
- **À mettre à jour** : `rounds/T21/A/essai_a.py:1721-1724` (attend TabIndex ≥ 1 croissants) → attendre `TabIndex = 0` pour les 7 contrôles cités.
- **Test** : `regles_studio.py` ORDRE = 0 ; Studio « Vérifier l'ordre » = 0. Recette en aperçu : relever l'ordre réel au Tab (position à
  l'écran ; `pmj_txtMotif` Y 388 est 1 px au-dessus de `pmj_txtBudget` Y 389).

**A-4 Retirer les 3 déclencheurs morts** (AP-10, CODE-4) : `gar_btnCharger`, `loc_btnCharger`, `inf_btnVoir`.
- Dans la passe finale d'assemblage de CODE-1 (après tous les patchs textuels, qui en citent deux : `rounds/T14/F/optim.py:191`, `:231`) :
  retirer de `Scr_Garde`, `Scr_Local`, `Scr_Influences` le bloc qui va de la ligne `      - <nom>:` au frère suivant de même indentation ;
  `assert` 1 occurrence avant, 0 après, et nom absent de tout `Select(`.
- **Test** : contrôles 2 872 → 2 869 ; taquet −3, focus −3 ; « lignes récupérées » 24 → 20 ; CODE R27 = 0.

**A-5 `AllItemsCount` au lieu de `CountRows(<galerie>.AllItems)`** (AP-13, CODE-5 ; 16 avertissements).
- `tools/miha_t12.py` : `CountRows(cou_galCarte.AllItems)` → `cou_galCarte.AllItemsCount` ; `CountRows({P}_galServices.AllItems)` → `{P}_galServices.AllItemsCount`.
- `rounds/T21/F/t21_b.py` : `'CountRows(' + f'{P}_galPerim.AllItems) * 30 + 8'` → `f'{P}_galPerim.AllItemsCount * 30 + 8'` ;
  `CountRows({P}_galProjets.AllItems)` → `{P}_galProjets.AllItemsCount`.
- `rounds/T23/B/t23_b.py` : `CountRows({P}_galSites.AllItems)` → `{P}_galSites.AllItemsCount` ; `CountRows({P}_galCor.AllItems)` →
  `{P}_galCor.AllItemsCount` ; `CountRows({P}_galRE.AllItems)` → `{P}_galRE.AllItemsCount`.
- **Test** : `grep -c "CountRows([a-z]*_gal[A-Za-z0-9]*\.AllItems)" <app>/screens/*.yaml` = 0 partout ; essais T21 et T23 OK.

**A-6 Mesure de la lecture de l'index des services** (AP-5, sans effet visible ; même forme que `gLocMs` + `Trace` de `LocCharger`).
- `rounds/T23/A/t23_a.py`, dans `SERVICES` :
  1. avant : `'LocServicesCharger(): Void = {Set(gLocIdxEtat, "lecture"); Set(gLocIdxErreur, ""); '`
     après : `'LocServicesCharger(): Void = {Set(gLocIdxEtat, "lecture"); Set(gLocIdxErreur, ""); Set(gLocIdxMs, {Lecture: 0, Calcul: 0, Lignes: 0, Le: Now()}); '`
  2. avant : `'If(IsBlank(gLocIdxErreur) && CountRows(colLocIdxSrc) >= ProjLimiteLignes, '`
     après : `'Set(gLocIdxMs, Patch(gLocIdxMs, {Lecture: DateDiff(gLocIdxMs.Le, Now(), TimeUnit.Milliseconds), Lignes: CountRows(colLocIdxSrc)})); If(IsBlank(gLocIdxErreur) && CountRows(colLocIdxSrc) >= ProjLimiteLignes, '`
  3. avant : `'Clear(colLocIdxSrc); Set(gLocIdxEtat, If(IsBlank(gLocIdxErreur), "pret", "erreur"))};')`
     après : `'Clear(colLocIdxSrc); Set(gLocIdxEtat, If(IsBlank(gLocIdxErreur), "pret", "erreur")); Set(gLocIdxMs, Patch(gLocIdxMs, {Calcul: DateDiff(gLocIdxMs.Le, Now(), TimeUnit.Milliseconds) - gLocIdxMs.Lecture})); Trace("MIHA Locaux : lecture de l\'index des services", TraceSeverity.Information, {etat: gLocIdxEtat, lignes: gLocIdxMs.Lignes, msLecture: gLocIdxMs.Lecture, msCalcul: gLocIdxMs.Calcul})};')`
- Nom `gLocIdxMs` libre (vérifié). Lu par `Trace` : pas de « variable non utilisée ». L'ajouter aux globales de A si `essai_t23a.py` les énumère.
- **Test** : `essai_t23a.py` OK ; dans Studio, après un clic sur « Services », panneau Variables : `gLocIdxMs` (Lecture, Calcul, Lignes = 489 attendu)
  et `gLocIdxEtat` = « pret ». Si le voile est tombé à 60 s alors que `gLocIdxEtat` vaut encore « lecture », la cause est la lecture, pas le calcul.

**A-7 Onglet du tableau de bord dans sa propre variable `gLocVue`** (AP-5 ; aucun effet visible ; la variable `gLocNav` garde son champ
`Vue`, toujours `""`, pour que le type `TLocNav` et le contrat A ne changent pas). `rounds/T23/B/t23_b.py` (`gLoc` y est renommé `gLocNav`
par `_nav()` ; `gLocVue` n'est pas touché par ce renommage) :
| ligne | avant | après |
|---|---|---|
| 104 | `return f'{VUES_OK} && gLoc.Vue = "{cle}"'` | `return f'{VUES_OK} && gLocVue = "{cle}"'` |
| 108 | `Bloc: "", Vue: LtbVueDe("site", gLoc.Vue)}}));` | `Bloc: ""}})); Set(gLocVue, LtbVueDe("site", gLocVue));` |
| 111 | `Set(gLoc, Patch(gLoc, {Site: "", Bloc: "", Vue: LtbVueDe("groupe", gLoc.Vue)}));` | `Set(gLoc, Patch(gLoc, {Site: "", Bloc: ""})); Set(gLocVue, LtbVueDe("groupe", gLocVue));` |
| 113 | `If(gLoc.Vue = "services" && gLocIdxEtat` | `If(gLocVue = "services" && gLocIdxEtat` |
| 120 | `Bloc: {b}, Vue: LtbVueDe("bloc", gLoc.Vue)}}));` | `Bloc: {b}}})); Set(gLocVue, LtbVueDe("bloc", gLocVue));` |
| 517 | `sel = 'gLoc.Vue = ThisItem.Cle'` | `sel = 'gLocVue = ThisItem.Cle'` |
| 522 | `'=Set(gLoc, Patch(gLoc, {Vue: ThisItem.Cle})); ` | `'=Set(gLocVue, ThisItem.Cle); ` |
| 534 | `Set(gLoc, Patch(gLoc, {{Bloc: "", Vue: LtbVueDe("site", gLoc.Vue)}}))` | `Set(gLoc, Patch(gLoc, {{Bloc: ""}})); Set(gLocVue, LtbVueDe("site", gLocVue))` |
| 746 | `'=Set(gLoc, Patch(gLoc, {Vue: "changements"})); ` | `'=Set(gLocVue, "changements"); ` |
| 959 | `Bloc: Coalesce(ThisItem.Bloc, ""), '` | `Bloc: Coalesce(ThisItem.Bloc, "")}})); '` |
| 960 | `f'Vue: If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")}})); '` | `f'Set(gLocVue, If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")); '` |
| 1032 | `Vue: LtbVueDe(LtbNiveau(), Coalesce(gLoc.Vue, ""))})'` | `Vue: ""}); Set(gLocVue, LtbVueDe(LtbNiveau(), Coalesce(gLocVue, "")))'` |
- **Essais à mettre à jour** (`rounds/T23/B/controle_t23b.py`) : l. 207 `E.rt.glob['gLocNav']['Vue'] == 'lieux'` → `E.rt.glob['gLocVue'] == 'lieux'` ;
  l. 237 poser `P.rt.glob['gLocVue'] = 'risques'` et `'Vue': ''` dans `gLocNav` ; l. 239 attendre `gLocNav` avec `'Vue': ''` et
  `gLocVue == 'risques'` ; l. 319 `S.rt.glob['gLocNav']['Vue'] == 'changements'` → `S.rt.glob['gLocVue'] == 'changements'`.
  `essai_t23a.py` inchangé (gLocNav garde ses trois champs).
- **Test** : `python3 -B rounds/T25/AP/dependances_ltb.py <app>` → sortie 0 (gLocNav.Vue lu 0 fois, gLocVue 52 fois, `ltb_btnOng` n'écrit
  plus gLocNav) ; `controle_t23b.py`, `essai_t23.py --autotest` OK ; en aperçu, retour de la coupe vers le tableau : même onglet.

**A-8 COORD-1 : panneau de droite des Influences** (effet visible seulement pour les titres et libellés trop longs : c'est la correction).
`rounds/T13/A/a_t13.py` :
| ligne | avant | après |
|---|---|---|
| 406 | `{f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', 34,` | `{f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', 'Parent.TemplateHeight',` |
| 411 | `gPal.HxAccentTexte, gPal.HxBouton)', 10, 7, 20, 20)},` | `gPal.HxAccentTexte, gPal.HxBouton)', 10, '(Parent.TemplateHeight - 20) / 2', 20, 20)},` |
| 412 | `lbl('=ThisItem.CodeComplet', 38, 0, 46, 34, 11,` | `lbl('=ThisItem.CodeComplet', 38, 0, 46, 'Parent.TemplateHeight', 11,` |
| 415 | `304, 0, 112, 34, 10, '=gPal.Encre2', Align='=Align.Right')},` | `304, 0, 112, 'Parent.TemplateHeight', 10, '=gPal.Encre2', Align='=Align.Right')},` |
| 461 | `{fam}.Lib', 916, 152, 380, 48, 15,` | `{fam}.Lib', 916, 152, 380, f'With({{n: Max(1, RoundUp(LargeurTexte({fam}.Fam & " · " & {fam}.Lib, 15, true) / 375, 0))}}, If(n <= 1, 48, 10 + 27 * n))', 15,` |
| 466 | `916, 202, 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},` | `916, f'{P}_lblFeuilleT.Y + {P}_lblFeuilleT.Height + 2', 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},` |
| 467 | `'X': '=916', 'Y': '=228',` | `'X': '=916', 'Y': f'={P}_lblFeuilleS.Y + 26',` |
| 468 | `'Width': '=418', 'Height': '=272', 'TemplateSize': '=34', 'TemplatePadding': '=0', 'ShowScrollbar': '=false',` | voir ci-dessous |
- l. 413 (`inf_lblVLib`), avant : `lbl("=ThisItem.'LibelléCourt'", 86, 0, 216, 34, 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'")},`
  après :
  ```python
  lbl("=With({t: ThisItem.'LibelléCourt'}, With({w: LargeurTexte(t, 11, false)}, If(w <= 422, t, With({c: Left(t, RoundDown(Len(t) * 400 / w, 0))}, Trim(Left(c, Len(c) - Len(Last(Split(c, \" \")).Value))) & \"…\"))))",
      86, 0, 216, 'Parent.TemplateHeight', 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'",
      PaddingTop='=If(Parent.TemplateHeight > 34, 1, 5)', PaddingBottom='=If(Parent.TemplateHeight > 34, 1, 5)')},
  ```
- l. 468, après :
  ```python
  'Width': '=418', 'Height': '=500 - Self.Y',
  'TemplateSize': "=If(Max(Filter(colRefInfl, CodeFamille = locFam), RoundUp(LargeurTexte('LibelléCourt', 11, false) / 211, 0)) <= 1, 34, Max(40, Min(48, RoundDown(Self.Height / Max(1, CountRows(Filter(colRefInfl, CodeFamille = locFam))), 0))))",
  'TemplatePadding': '=0', 'ShowScrollbar': '=Self.AllItemsCount * Self.TemplateHeight > Self.Height',
  ```
- Les patchs aval (`rounds/T14/F/optim.py:243-250`) ne réécrivent que `Text` et `Image` : non touchés. Le titre garde son `Text`
  d'origine (la hauteur relit la même expression).
- **Test** : `python3 -B rounds/T25/AP/essai_influences.py` → OK ; après régénération, pour une famille courte, les valeurs calculées sont
  48, 202, 228, 272, 34 et les marges 5 ; en aperçu, CHJ/D/N01/037 famille AM (capture) : titre entier, sous-titre dessous, 6 valeurs
  sur 2 lignes, AM1 terminé par « … », info-bulle complète ; une famille courte (AA) identique à avant.
- **Risque** : estimation de largeur (déjà employée sur Historique) ; un cas limite resterait coupé comme aujourd'hui, jamais pire.

**Accords hors AP** (à appliquer par leurs auteurs) : CODE-1 (assemblage et barrière), CODE-3 (rail 384), CODE-6 (gAnim, gProjExportLu ;
afficher gProjJustifPartiel), CODE-7, CODE-8, PA-1 à PA-8, SP-1 à SP-5.

**Comptes attendus du vérificateur après A** (`simulation_t2.txt`) : accessibilité taquet 2 337, focus 1 147, étiquette 1 037, ordre 0 ;
performances : AllItemsCount 0, lignes récupérées 20, variables non utilisées 5 si CODE-6 est appliqué (sinon 8). Défauts réels :
`def_focus_reel` 0, `def_sans_tab` 0, `def_sans_nom` 0.

### B — effet visible ou essai nécessaire : accord d'Anand ou essai d'abord
- **B-1** épaisseur de focus 2 sur toutes les étiquettes (−1 147 « focus ») : seulement si l'essai 1 montre qu'aucun cadre n'apparaît au clic
  sur une étiquette à TabIndex -1. Source : condition de A-2 réduite à `p.setdefault(...)` sans test.
- **B-2** décor en TabIndex 0 + Disabled (+ `DisabledFill = Fill` pour les rectangles) : jusqu'à −1 034 taquets et −1 034 étiquettes, si l'essai 2
  réussit. Source : `rect()` et `img()` de `tools/miha.py` quand ni `OnSelect` ni `AccessibleLabel` non vide, plus les fonds de `_premier_plan`.
- **B-3** rectangles décoratifs → étiquettes vides (−730 étiquettes), seulement si l'essai 2 ne lève pas l'étiquette (essai 3).
- **B-4** TabIndex 0 sur les 89 galeries qui ont des boutons (−89 à −104 taquets) : essai 3 si l'essai 2 a tout levé.
- **B-5** AP-2 : `SurAccent` clair blanc (`tools/miha_t12.py:14`) : texte des boutons verts de 2,90:1 à 5,20:1, changement de couleur.
- **B-6** AP-4 : jeton `ChaudTexte` (`#A4520B` en clair) pour le texte orange (4,06–4,42:1 → 5,10–5,54:1).
- **B-7** AP-18 : `Actif` clair `#E6F4F3` (4,45 → 4,60:1).
- **B-8** AP-12 / CODE-9 : DelayOutput vrai sur 6 champs, après l'essai E7 (sans écrire dans SharePoint).
- **B-9** retrait des 22 médias et des 18 sources et 7 flux inutilisés (SP-12), dans Studio, avec l'accord d'Anand (aucun effet visible).

### C — bruit : ne pas corriger
- **C-1** « taquet » sur 1 136 étiquettes statiques, 23 voiles, 2 étiquettes de la coupe : les rendre tabulables dégraderait le clavier (×5,6 arrêts).
- **C-2** « étiquette » sur le décor tant que B-2 / B-3 ne sont pas faits : AccessibleLabel vide = masqué au lecteur d'écran (documenté) ;
  un texte serait un échec WCAG 1.1.1 (F39).
- **C-3** « étiquette » sur `pol_rectTdb`, `loc_ddVal`, `prm_txtTexte` : non vides à l'exécution (seulement en modèle vide).
- **C-4** 20 « lignes récupérées » (listes de 2 à 402 éléments, limite 2 000) ; groupe de 6 « ForAll + Patch » (écritures ligne à ligne
  voulues, IfError par ligne) ; 2 minuteries sur Scr_Projets ; durée minimale de la garde 2,6 s (choix §H.5).
- **C-5** « collection jamais utilisée » (7) : faux positif vérifié sur `colUtil` (`Scr_Utilisation.yaml:278`) ; collections tampons des
  fonctions vidées après usage. Variables gMs* et gEtageOk gardées (mesures, typage).
- **C-6** cache de `LocServicesRappro` : rejeté (gain négligeable sur 489 lignes, risque de valeur périmée).
- **C-7** « trop de contrôles » résiduel tant que D-1 n'est pas fait ; P06 (« Aller à » sans DelayOutput, voulu).

### D — plus tard
- **D-1** composant d'en-tête et de rail (64 contrôles communs par écran, 36 % des alertes d'accessibilité) — AP-11.
- **D-2** `Concurrent` dans `ProjetsCharger` (4 lectures successives) après mesure — AP-14.
- **D-3** garde-fou de 60 s (PA-19) : à revoir après la mesure d'A-6.
- **D-4** nom accessible commençant par le texte affiché sur 6 boutons (WCAG 2.5.3) — AP-19.
- **D-5** `colServSite` en `With()` — AP-16 ; ProjRangDans calculé une fois — CODE-10 ; Select sur déclencheurs masqués (E3) ou UDF de
  comportement pour les 7 déclencheurs restants — CODE-4.
- **D-6** contraste des cases de la coupe en sombre (4,26:1 estimé sur le vert du bloc choisi, à vérifier sur rendu) ; cases grisées de PA-12.

## Résumé (10 lignes)
1. Confrontation faite. CODE explique mon écart de 3 étiquettes et je reprends sa portée pour le focus : 58 contrôles cliquables (54 étiquettes, 4 images), pas toutes les étiquettes.
2. Focus au clic : non documenté. Les 389 boutons rectangles ont déjà ce cadre (2 px, gPal.Focus) ; l'étendre aux 58 ne crée aucune forme nouvelle. A pour les 58, B pour les étiquettes statiques après l'essai 1.
3. COORD-1 : hauteurs calculées par `LargeurTexte` (déjà collée 103 fois) plutôt que galerie flexible ou AutoHeight, sans précédent au collage ; rendu identique pour les familles courtes, AM tient sans défilement (essai_influences.py).
4. AP-5 : l'index ne compte que 489 lignes « Service », donc la minute n'est probablement pas du calcul. Elle correspond au garde-fou de 60 s (`ltb_tmrCharge`) : à mesurer (A-6, `gLocIdxMs` + Trace).
5. A-7 `gLocVue` : 12 éditions uniques dans t23_b.py et 4 lignes d'essai ; simulation sur copie OK. Un clic d'onglet réévalue 52 propriétés au lieu de 122 et 10 galeries. Pas de cache (rejeté).
6. Liste A (8 items, avant/après exacts vérifiés uniques) : focus des 6 boutons principaux, focus des 58, TabIndex > 0, 3 déclencheurs morts, 16 AllItemsCount, mesure des Services, gLocVue, panneau des Influences.
7. Après A : taquet 2 337, focus 1 147, étiquette 1 037, ordre 0, AllItemsCount 0, lignes récupérées 20 ; défauts réels (focus, taquet, nom) à 0.
8. Bruit assumé (C) : 1 136 étiquettes statiques non tabulables, 23 voiles, décor masqué au lecteur d'écran, 3 noms vides seulement en modèle vide ; registre et garde-fou `regles_studio.py`.
9. Trois essais par ordre d'utilité : (1) cadre des étiquettes au clic et au collage, (2) décor en TabIndex 0 + Disabled, (3) étiquette vide ou galerie TabIndex 0 selon (2).
10. B (accord d'Anand) : couleurs AP-2, AP-4, AP-18, DelayOutput, médias et sources inutilisés. D : composant d'en-tête, Concurrent Projets, garde-fou, WCAG 2.5.3.
