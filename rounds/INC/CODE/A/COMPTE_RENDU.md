# INC-1, table A : compte rendu (13/12/2026, 00 h 10 ; arbitrage 01 h 05 ; relecture 01 h 45 ; après collage Studio 02 h 34)

## Fait (rounds/INC/CODE/A/)
- `inc_a.py` : `formules(en)` (App.Formulas), `pole(y)`, `site(y)` (Scr_Pole, Scr_Site), `scr()` (Scr_IncCoupe, préfixe icp_) ; sorties dans
  `sortie/` (3 écrans, App.Formulas en et fr, bloc INC seul en fr). Essais : `essai_inc_a.py`, `chiffres_inc_a.py`, `correctifs_inc_a.py`.
- App.Formulas : « Sécurité incendie » prête (Pret: true, Ico « flamme », Desc « Extincteurs, en lecture seule. Plans d'évacuation, hydrants
  et détection : lot suivant. »), emblème flamme, « flamme » dans IcoTab ; TInc, IncVide, IncCharger, IncOuvrir, IncSym, IncBoite, IncPuce,
  PictosInc et IncPicto (animées une fois), IncNature, IncMotif, IncHeure, IncLocauxTexte, IncCoupe ; colIncExt, colIncBU, colIncEtages,
  colIncSites, colIncPoles, colIncSiteLoc.
- Lecture seule : listes lues entières dans IncCharger (BU 402, extincteurs 296 < 2 000), une fois par visite (relue après 10 min) ; panne =
  « non lus », collections vidées, jamais « aucune fiche » ; aucun Patch de source, Remove ni SubmitForm.
- Scr_Pole (incendie) : bande, fil « Sécurité incendie › Extincteurs », « 1 site sur 103 ; ailleurs, l'état est inconnu », ligne d'état de
  chaque pôle, non lus + Réessayer, couche Extincteurs (icône 48), « Changer de couche ».
- Scr_Site (incendie) : bande, fil, sous-titre (« … à CHJ seulement, dont 1 disparu aux valeurs d'essai ; sur les 7 autres sites, l'état est
  inconnu »), locaux comptés, ?, X, V ou « État inconnu · aucune fiche lue », non lus + Réessayer ; site -> Scr_IncCoupe ; alerte « Code … commun » gardée.
- Scr_IncCoupe : bande, titre, filtres, coupe + galeries imbriquées des blocs et de leurs niveaux (?, X, V, nombre de disparus, astérisque
  d'essai), façades nues « état inconnu », axes avec l'étage choisi en gras, légende, panneau, tournées, fil, recherche, thèmes sombre et clair.

## Après arbitrage (rounds/INC/CODE/ARBITRAGE.md ; décisions de A)
- 1 : colIncExt.Lien = adresse DispForm.aspx?ID= de la liste (« Helora%20%20Extincteurs »), construite depuis l'ID. 2 : colIncBU gagne RF,
  PdO, PdR, RxO, RxR (Calc = date des totaux) ; gIncBuEtat « lecture », « lu », « partiel », « erreur ».
- 6 : « Aller à » et index de Scr_Pole et Scr_Site en incendie : site -> Scr_IncCoupe, étage ou local -> Scr_IncEtage (INC_ALLER, inc_res).
- 7 : `_rail_lit` retiré (PATCH §2 de B retenu) ; rail de Scr_IncCoupe : « Sécurité incendie » -> Scr_IncAccueil, autres métiers en mode « coupe ».
- 9 : Verif = disparus + en défaut + sans statut. 12 : Clear(colIncSrc), Clear(colIncBUSrc) en fin de IncCharger ; DelayOutput = true sur
  icp_txtAller. 13 : déjà le cas (Etage = If(d, c, cb) : niveau exact si la case n'en a qu'un).

## Après relecture (rounds/INC/CODE/RELECTURE_INC1.md, constats 3, 4, 7, 8, 9)
- 3 : icp_lblNote sans fiche : « Aucune fiche d'extincteur sur le seul bloc | les N blocs : état inconnu », jamais « 0 bloc ». 4 : pol_lblIncHaut :
  « Aucun site n'a de fiche d'extincteur » si SitesAvec = 0. 7 : rail de Scr_IncCoupe sans site : métier posé puis Scr_Pole. 8 : Filtre "tout"
  dans tous les Patch(gInc, {Bloc: "", …}) vers un autre site. 9 : icp_lblPanVide Visible = IsBlank(gIncCase.Bloc).

## Après collage Studio (13/12, 02 h 18 ; STUDIO/coupe_cases_decalees.png)
- Cause des cases fausses : WrapCount plafonne à 10 dans Studio (déjà vu par l'Environnement, ENV/CODE/REVUE_P2.md l.208). Les 13 cases de la
  capture sont exactement les éléments 0 à 119 de colIncCases posés sur 10 colonnes de 2,3 P (grille recalculée depuis chj_etages.json) ;
  ni l'ordre des blocs (A, Add, AdG… comme l'axe et la façade) ni les niveaux « b » ni les cases sans fiche ne sont en cause.
- Coupe : galerie horizontale des blocs (icp_galBlocs, nom du bloc) et, imbriquée, celle de ses niveaux (icp_galCases, Items
  Filter(colIncCases, Bloc = ThisItem.Bloc), TemplateSize R), comme Scr_Coupe des Locaux. Une case = UNE image cliquable (icp_imgCase :
  le nombre de disparus est dessiné par IncBoite, nouveau 10e paramètre n ; étage choisi sans fiche : cadre seul) ; icp_lblNb et icp_btnCase retirés.
- Scr_Pole : ligne d'état en une étiquette (pol_lblInc ; semi-gras pour « État inconnu · aucune fiche lue » seulement). Même défaut, même
  correction sur la tuile de Scr_Site (« État inconnu · aucune fiche lue » dans sit_lblBas, sit_lblIncSuite retirée).
- Scr_Site : « aucun local » au lieu de « aucun local compté » (tuile HDN : 272 px estimés pour 268) ; ligne coupée par CoupeTexte si besoin.

## Essais (copie /tmp/inc_a_essai, chaîne réelle avec A et B ; `inc_a.py` seul prend sa base en argument, captée avant l'étape A)
- Barrière OK, 0 bloquant, 326 constats (seul changement : P03 113 -> 112 contrôles de 1er niveau), verif_studio OK, 7 essais existants OK,
  0 valeur « == » (contrôle ajouté ; correction « ==If » du coordinateur gardée), chiffres 41, 0 écart (296, 172, 63 cases dont 10 ?).
- Budget (1 par contrôle, 6 par galerie, x5 dedans, x25 imbriqué ; seuil 300) : Scr_IncCoupe 253 -> 287 ; Scr_Pole 233 -> 223 ; Scr_Site 260 -> 255.

## Écarts à la maquette (acceptés, arbitrage 15)
- 52 façades nues (N01b, N02b réunis à N01, N02) ; panneau « 19 fiches, dans 7 locaux. Locaux existants à l'étage : 33. » ; pas de
  « Sources et définitions » ni de « Carte d'identité » ; « Plans d'évacuation · lot suivant » en texte ; clic sur une case = choisir l'étage.

## Reste
- Régénération du dépôt et nouveau collage (coordinateur). Hors lot : carte « Incendie · en préparation » de Scr_Coupe ; nœud extincteur de la garde.

## Non vérifié (à voir au prochain collage)
- Rendu Studio de la coupe imbriquée (23 x 12 = 276 images, durée), clic et survol d'une image transparente (étage sans fiche), texte SVG du
  nombre de disparus (Segoe UI 13 px, position estimée), largeurs de texte (estimées par LargeurTexte).
- Noms affichés des colonnes ('Expiré?', 'Type d''extincteur', BU.Id), adresse DispForm (relevée par l'API, non ouverte), durées de IncCharger.
- La 3e fiche « modifiée après le 10/06 » (11/06, hors bloc A) : DONNEES_MAQUETTE l.77, non recalculée ; jours comptés à l'heure locale.
- Garde de inc_a.py (incident du 12/12, 23 h 49) inopérante depuis que /home/claude/norah est un lien vers miha : le lancer en copie seulement.
