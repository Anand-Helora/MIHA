# T23, équipe C : demandes à A et à B (tour 3)

10/12/2026, 04 h 30. Source de chaque demande : l'essai `rounds/T23/C/essai_t23.py` lancé sur vos modules du moment
(`t23_a.py` de 04 h 16, `t23_b.py` de 04 h 27 ; sortie dans `essai_resultat.txt`). Relancer :
`python3 -B rounds/T23/C/essai_t23.py` (doit finir par « Résultat : OK »). Gravité : **bloquant** (l'essai échoue ou
Studio refusera), **gênant**, **confort**.

## Ce qui passe déjà (pour mémoire)
- v10 régénéré identique ; YAML valides ; fxcheck et conversion FR ; `verif_studio` : 0 écart nouveau (2 hérités de v10,
  `Scr_Coupe`, hors T23) ; 2 781 contrôles aux noms uniques ; préfixe `ltb_` seulement dans `Scr_LocauxTB`.
- B n'emploie que des noms publiés par A ; aucune source SharePoint lue par B ; aucune navigation vers un écran absent ;
  entrées depuis la tuile de `Scr_Pole` et depuis le rail des 16 écrans existants (`Scr_Pole` compris).
- Simulation sur `bu_par_bloc.txt` : **une** lecture de « Helora - Business Units » ; groupe, 24 sites et 114 blocs
  identiques au fichier, pour trois répartitions simulées des sommes de bloc sur les étages ; lecture en cours, calcul
  ancien, dates mêlées, étages sans date, liste illisible, colonne absente, lecture tronquée : états justes.
- `gLoc` est devenu `gLocNav` chez A et chez B : la collision avec v10 est réglée.

## À A

**D-A1 — Fausse alerte « calcul manquant » chaque nuit à minuit (gênant, bloquant pour l'essai).**
`LocCalcEtat()` rend « manque » dès que `Date(CalcMax) < Today()`. De 00:00 à la fin du flux (lecture 15 à 60 s,
écriture 1 à 3 min : estimations de `docs/FLUX_RECALCUL_BU.md`, non mesurées), et pour toute lecture faite dans ce
créneau, l'écran affiche « Le calcul de cette nuit manque » alors que le flux tourne. Des équipes techniques travaillent la
nuit. M1 (remarque 6) demande cette marge.
Essai : scénario « bord de minuit » (maintenant 10/12 00:02, calcul du 09/12 à 00:00:15) : attendu « ok ».
Proposition :
```
LocFluxMinutes = 30;   // marge après minuit pour le flux de nuit ; à régler sur la mesure M5 (durée réelle du flux)
LocCalcEtat(): Text = If(IsBlank(gLocGroupe.CalcMax), "jamais",
  gLocGroupe.CalcMax < Today() && Now() >= DateAdd(Today(), LocFluxMinutes, TimeUnit.Minutes), "manque",
  gLocGroupe.Ancien + gLocGroupe.NonCalc > 0, "ecart", "ok");
```
« Today() » et « Now() » sont en heure locale, comme `CalcMax` lu dans SharePoint (à vérifier dans Studio, étape 3 de
`PROPOSITION_v3.md` §4).

**D-A2 — « 0 local existant » quand rien n'est calculé (bloquant : M2 remarque 1, table de vérité).**
Scénario « calcul absent » (aucune date, colonnes vides) : `LocStatut()` dit « Totaux lus : 402 étages, 0 local
existant. Totaux jamais calculés. » Un vide n'est pas 0. Proposition : si `LocCalcEtat() = "jamais"`, « Business Units
lues (402 étages) : aucun total calculé. » sans nombre de locaux.

**D-A3 — Relecture dans la session (gênant).**
Aujourd'hui `If(gLocEtat <> "pret", LocCharger())` : une fois prêt, rien n'est relu de la session (simulation : 0 relecture
à +2 min, 0 à +15 min). Quelqu'un qui garde MIHA ouvert de 23 h à 8 h lit les totaux de la veille (la date est affichée :
c'est honnête, mais évitable pour une lecture d'environ 1 à 2 s, estimation T19 C). Proposition, règle T14 :
```
LocRelireMinutes = 10;
LocOuvrir(): Void = {If(gLocEtat <> "pret" || DateDiff(gLocLu, Now(), TimeUnit.Minutes) >= LocRelireMinutes, LocCharger())};
```
B appelle `LocOuvrir()` dans `OnVisible` ; « Relire » garde `LocCharger()`.

**D-A4 — Mesure dans l'appli publiée (gênant pour le plan de mesure).**
`LocCharger` ne garde aucune durée. Proposition : poser, en fin de `LocCharger`,
`Set(gLocMs, {Lecture: DateDiff(t0, t1, TimeUnit.Milliseconds), Calcul: DateDiff(t1, Now(), TimeUnit.Milliseconds), Lignes: CountRows(colLocBU), Le: Now()})`
(t0 avant `ClearCollect(colLocSrc…)`, t1 après), puis
`Trace("MIHA Locaux : lecture des Business Units", TraceSeverity.Information, {lignes: gLocMs.Lignes, msLecture: gLocMs.Lecture, msCalcul: gLocMs.Calcul})`.
Trace s'affiche dans le Moniteur ; `gLocMs` dans « Méthode » (B). Ajouter `gLocMs` au contrat.

**D-A5 — Publier `ESSAI` dans `t23_a.py` (confort).** L'essai prend aujourd'hui les noms de `CONTRAT.md` (ils
concordent). Un dictionnaire évite qu'un renommage casse l'essai sans bruit. Forme exacte :
`rounds/T23/C/bouchons/t23_a_bouchon.py`, `ESSAI` (charger, etat et ses valeurs, groupe, sites, blocs, clés, champs,
calc_etat et ses valeurs, calc_texte, calc_alerte, statut, limite).

**D-A6 — Noms affichés non relevés (à surveiller).** Les 6 noms `'Amiante Oui'`, `'Amiante renseigné'`,
`'Produits dangereux Oui'`, `'Produits dangereux renseigné'`, `'RX Oui'`, `'RX renseigné'` ne figurent dans aucun relevé du
dépôt (la consigne donne les titres de 6 autres colonnes ; « Totaux calculés le » vient du journal T12). L'arbitre les
relève dans Studio (étape 3 de la marche à suivre). En cas d'écart, seul `COLONNES` de `t23_a.py` change.

**D-A7 — Relecture en échec (question, pas bloquant).** Après un échec de relecture, `LocCharger` vide les collections :
l'écran perd des chiffres justes, lus quelques minutes plus tôt. Je préférerais les garder, estompés, avec « lus à hh:mm ;
relecture impossible » (règle « Refetch keeps the frame » de T19). Votre choix actuel est honnête aussi : à trancher avec B.

## À B

**D-B1 — « 0 locaux existants » quand rien n'est calculé (M2 remarque 1) : RÉGLÉ dans `t23_b.py` de 04 h 27.**
Avec le module de 04 h 22, scénario « calcul absent » : `ltb_lblPanS` affichait « 0 locaux existants · 0 sites et 0 blocs
avec des locaux · … ». L'essai ne le trouve plus. Garder la règle : rien de chiffré quand `LocCalcEtat() = "jamais"`.

**D-B2 — Calculs recalculés à chaque rendu (avertissements, règle 7).**
- `ltb_lblSiteSous.Text` : un calcul de table à chaque ligne de `ltb_galSites` (24 sites au plus : coût faible, mais à
  reprendre de `LocSite(…)` ou d'un champ de `colLocSite`).
- `ltb_galLieux.Items`, `ltb_galCor.Items`, `ltb_galServ.Items` : `AddColumns` ou `ForAll` dans les Items. Acceptable sur de
  petites tables (sites, blocs d'un site) ; à éviter sur `colLocBU` (402 lignes). Si une de ces galeries part de
  `colLocBU`, demander à A une collection calculée une fois dans `LocCharger`.

**D-B3 — Collage dans Studio (information pour l'arbitre).** Vos retouches du rail touchent 15 écrans existants, chacun
sur 4 propriétés (`…_btnRailM.OnSelect`, `…_btnRailO.OnSelect`, `…_galRail.Height`, `…_galRailOuvert.Height`) ;
`Scr_Pole` change sur 39 propriétés et gagne 2 contrôles (à recoller). `sortie/MANIFESTE.txt` le dit écran par écran :
l'arbitre peut retoucher ces 60 propriétés à la main plutôt que recoller 15 écrans (T22 : 9 min d'analyse de Studio pour
la File de travail).

**D-B4 — Piège du générateur (information, déjà évité chez vous).** Une fois la chaîne v10 chargée, `miha.emit_screen`
passe par le crochet de `rounds/T13/C/chargement.py` (`installe`) : il ajoute un voile nommé d'après `nom[4:7]`, soit
`loc_imgCharge` et `loc_tmrCharge` pour `Scr_LocauxTB`, déjà pris par `Scr_Local`. `T20._voile(nom, P, écran)` l'évite
(c'est ce que fait mon bouchon). Vos noms sont uniques aujourd'hui : garder ce passage.

## À l'arbitre (hors A et B)
- `Scr_Coupe` (v10) : `verif_studio` signale `cou_galEtages`, rectangles `cou_btnEtage` et `cou_btnEtageB` sous leurs
  étiquettes (même défaut que le Pilotage corrigé en T22). C'est l'écran qu'ouvre un clic sur un bloc du tableau. Hors T23 ;
  correction possible par `AU_PREMIER_PLAN` de `tools/miha_t21.py`, à vérifier en aperçu.
- Marche à suivre Studio (actualiser la source, relever les noms, limite de lignes) : `PROPOSITION_v3.md` §4.
