# INC-1, table A : compte rendu (13/12/2026, 00 h 10 ; « Après arbitrage » : 01 h 05 ; « Après relecture » : 01 h 45)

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
- Scr_IncCoupe : bande, titre, filtres (dont « Modifiées après le 10/06 · 3, dont 1 d'essai »), coupe + galerie de cases à plat (?, X, V,
  nombre de disparus, astérisque d'essai), façades nues « état inconnu », axes avec l'étage choisi en gras, légende, panneau, tournées, fil,
  recherche dans le module, thèmes sombre et clair.

## Après arbitrage (rounds/INC/CODE/ARBITRAGE.md ; décisions de A)
- 1 : colIncExt.Lien = adresse DispForm.aspx?ID= de la liste (« Helora%20%20Extincteurs »), construite depuis l'ID.
- 2 : colIncBU gagne RF, PdO, PdR, RxO, RxR (Calc = date des totaux) ; gIncBuEtat « lecture », « lu », « partiel », « erreur ».
- 6 : « Aller à » et résultats de l'index de Scr_Pole et Scr_Site en métier incendie : site -> Scr_IncCoupe (Bloc "", Etage "", Local 0,
  Fiche 0), étage ou local -> Scr_IncEtage (Bloc, Etage, Local) ; mêmes cibles que inc_b.ALLER_INC (INC_ALLER, inc_res). Recherche de la
  coupe : Local 0 et Fiche 0 aussi avant un autre site.
- 7 : `_rail_lit` retiré (PATCH §2 de B retenu) ; rail de Scr_IncCoupe : « Sécurité incendie » -> Scr_IncAccueil, autres métiers en mode « coupe ».
- 9 : Verif = disparus + en défaut + sans statut (titre, infobulles, panneau, tournées). 12 : Clear(colIncSrc), Clear(colIncBUSrc) en fin de
  IncCharger ; DelayOutput = true sur icp_txtAller (P06 disparu). 13 : déjà le cas (Etage = If(d, c, cb) : niveau exact si la case n'en a qu'un).

## Après relecture (rounds/INC/CODE/RELECTURE_INC1.md, constats 3, 4, 7, 8, 9)
- 3 : icp_lblNote sans fiche : « Aucune fiche d'extincteur sur le seul bloc | les N blocs : état inconnu » (texte proposé), jamais « 0 bloc ».
  4 : pol_lblIncHaut (repris par la description de couche) : « Aucun site n'a de fiche d'extincteur » si SitesAvec = 0.
- 7 : rail de Scr_IncCoupe sans site : métier posé puis Scr_Pole, comme Scr_IncEtage. 8 : Filtre "tout" dans tous les Patch(gInc, {Bloc: "", …})
  vers un autre site (INC_ALLER, inc_res, recherche de la coupe ; tuile de Scr_Site déjà). 9 : icp_lblPanVide Visible = IsBlank(gIncCase.Bloc).
- Essai (copie /tmp/inc_a_essai, chaîne réelle avec A et B) : barrière OK, 0 bloquant, 326 constats comme app_genere de 01 h 07 (aucun
  nouveau), verif_studio OK, 7 essais OK, budgets inchangés, chiffres 41, 0 écart. `essai_inc_a.py` : plus de correctif ni de bouchon quand
  la chaîne importe A et B ; `inc_a.py` (seul) prend la base en argument, captée dans la copie avant l'étape A (app_genere contient INC-1).

## Contrôleurs et budget (après arbitrage)
- Budget (1 par contrôle, 6 par galerie, x5 dedans) : Scr_IncCoupe 253 (113 de 1er niveau) ; Scr_Pole 200 -> 233 ; Scr_Site 213 -> 260 ; B : 212, 287, 73.
- A seul (écrans de B remplacés) : 307 -> 318 constats, 0 bloquant ; 15 nouveaux, info ou mineurs : P03 x1 (113 contrôles de 1er niveau,
  alerte attendue au collage, arbitrage 14), P04a x2 (voulu), P05b x3 (recherche commune), R13b x5, R14 x1 (IncSym, employée par B).
- Essai croisé A + B à jour (copie /tmp/inc_ab, PATCH de A, PATCH §1 et §2 de B, sans bouchon) : chaîne OK, barrière OK, 0 bloquant,
  326 constats (A seul 318 ; +11 P05b des lectures HEL-ISE et de la recherche de B ; R14 IncSym disparu) ; verif_studio OK ; 7 essais OK.
- Chiffres (`chiffres_inc_a.py`) : 41, 0 écart (296 = 22 + 121 + 29 + 124, 172, 63 cases dont 10 ?, A/S-3 = 2 + 13 + 4, 35, 68, 11 blocs sur 23).

## Écarts à la maquette (acceptés, arbitrage 15)
- 52 façades nues (N01b, N02b réunis à N01, N02) ; panneau « 19 fiches, dans 7 locaux. Locaux existants à l'étage : 33. » ; pas de
  « Sources et définitions » ni de « Carte d'identité » ; « Plans d'évacuation · lot suivant » en texte ; clic sur une case = choisir l'étage.

## Reste
- PATCH de A et de B déjà dans la chaîne réelle (coordinateur) ; reste la régénération du dépôt (coordinateur) et le collage.
- Hors lot : carte « Incendie · en préparation » de Scr_Coupe (Locaux) ; nœud extincteur de la page de garde.

## Non vérifié (à mesurer au collage, arbitrage 14)
- Compilation et rendu dans Studio (UDF de comportement avec GroupBy et With imbriqués, champ « Type », Blank() de IncVide), noms affichés
  des colonnes ('Expiré?', 'Type d''extincteur', BU.Id), adresse DispForm de la fiche (relevée par l'API, non ouverte), ordre des blocs,
  largeurs de texte (estimées), alerte « trop de contrôles », 276 images IncBoite, durées de IncCoupe et IncCharger.
- La 3e fiche « modifiée après le 10/06 » (11/06, hors bloc A) : DONNEES_MAQUETTE l.77, non recalculée ; jours comptés à l'heure locale.
- Incident (12/12, 23 h 49) : /home/claude/norah/v3 et v4 (vides) créés par un lancement dans le dépôt réel, supprimés ; garde ajoutée.
