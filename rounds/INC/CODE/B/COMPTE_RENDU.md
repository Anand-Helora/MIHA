# INC-1, table B : compte rendu (13/12/2026, 00 h 40 ; « Après arbitrage » : 01 h 00 ; « Après relecture » : 01 h 40)

## Fait
- `inc_b.py` : Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee, sur les briques de l'Environnement (en-tête, rail, message, voile). Lecture seule
  (aucun Patch, Remove ni SubmitForm vers une source). `lance_b.py` génère dans une copie /tmp et rapporte `sortie/*.yaml` ; `essai_b.py`
  (contrôles, chiffres, essai croisé avec A) ; `essai_assemblage.py` (PATCH dans la chaîne réelle, sur copie).
- Accueil : 4 tuiles (Extincteurs active ; Plans « lot suivant », Hydrants « aucune donnée réelle », Détection « section à venir », sans lien,
  en galerie), IncPicto, cases ?, X, V par IncSym ; états lu, lecture, non lu ; bande Locaux.
- Étage : locaux lus comme Scr_Etage (`ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, clé)))`), calculés une fois (colIncLoc) ;
  résumé ?, X, V par ligne ; RF, produits dangereux, RX ; 4 filtres ; panneau du local, extincteurs, fiche ; `Launch(Lien)` ; 3 tournées.
- Tournée : gabarit Scr_HistA4, identifiant (portée, heure de lecture), page n sur N, cases V, X, ? et 5 défauts, 2 lignes « trouvé sur
  place », Faite le, Visa, Par ; trois portées calculées une fois à l'ouverture.

## Budget (règle REVUE_P2 §2, après passe finale ; accueil +3 rectangles après relecture)
Scr_IncAccueil 99 contrôles, 75 de 1er niveau, 215 points ; Scr_IncEtage 117, 82, 287 ; Scr_IncTournee 32, 23, 73 (1er niveau < 84, seuil P03).

## Chiffres recalculés (`essai_b.py`, JSON et DONNEES ; P5 entre crochets) : tous égaux, avant et après arbitrage
- Accueil : 296 fiches [296] ; 22 disparus, dont 1 d'essai [22, 1] ; 150 en défaut [150] ; 124 Ok [124] ; CHJ 67 locaux RF sur 2 étages [67].
- A/S-3 : 33 locaux ; 19 fiches dans 7 locaux, 15 à vérifier [33, 19, 7, 15] ; ordre 008, 019, 020, 001, 018, 027, 015 ; boutons 15, 35, 68.
- A/N00 : 68 locaux, 3 fiches de test [68, 3] ; 4 fiches dans 3 locaux [4, 3] ; RF 37.
- Feuilles : bloc A 35 lignes, 5 pages ; S-3 15 lignes, 2 pages ; bloc A toutes 68 lignes, 8 pages [35/5, 15/2, 68/8] ; TOUR-CHJ-A-VERIF-20261212-1310.

## Écarts voulus à la maquette (acceptés, arbitrage 15)
- Tuile Plans sans lien ; ni « Plans d'évacuation » ni « Sources et définitions » sur l'étage ; photos « à voir dans SharePoint ».
- Feuille : titres d'étage à 34 px (même nombre de lignes et de pages, autre répartition après la page 1).
- Bande Locaux : constat daté « non recalculé » pour les fiches de test (CHJ/A/N00/001 et 002).

## Après arbitrage (décisions de B, appliquées dans `inc_b.py`, rien écrit dans A/)
- 1 : ancien PATCH §2 retiré ; `ine_lblSP` lance `colIncExt.Lien` de A. 2 : bande Locaux sur `colIncBU` (RF, PdO, PdR, RxO, RxR, Calc) et
  `gIncBuEtat`, plus de `colBU` ; « Lecture des totaux… », « lus en partie : non montrés », « Totaux de la nuit non lus. » ; « sur n renseignés ».
- 3 : `IncHeure` partout, plus aucun `Text(x, "mm")`. 4 : fond de la feuille en 12 ou 13 px (10 textes de 11 à 12), largeurs estimées sans
  chevauchement. 5 : `gIncVu`, `gIncLocVoulu` retirés ; `gInc.Local` de l'appelant, sinon première ligne ; vidage par 0 ; `gInc.Fiche > 0`.
- 6 : `Bloc: "", Etage: "", Local: 0, Fiche: 0` avant Scr_IncCoupe (comme INC_ALLER de A). 7 : rail en mode « coupe » ; « Sécurité
  incendie » → accueil ; autre métier sans site → Scr_Pole. 8 : `IncOuvrir()` partout. 10 : fil par `gNav.Site`. 11 : `ine_imgF2`,
  `int_imgImprimer` avant leur étiquette (fond et signe), étiquettes transparentes.
Essais : verif_studio OK ; controle_complet : écrans de B, P05b info seulement ; essai croisé A + B (A fini à 01 h 05) OK.

## Après relecture (RELECTURE_INC1.md ; constats de B)
- 1 : étage sur panne : bande « Étage : extincteurs non lus » / « lecture… », « locaux non lus » si HEL-ISE échoue, icône d'alerte
  (`gInc.Etat = "erreur" || !IsBlank(locErrLoc)`) ; sous-titre : fiches seulement si lues, « dans n locaux » seulement si locaux lus.
- 2 : `int_lblPorE`, `int_lblPorB`, `int_lblPorT` : Visible avec `gInc.Etat = "lu"`. 5 : `int_lblEncode` : « date de la visite non
  encodée » ou « date de contrôle encodée sur n fiches », calculé sur la portée (`!Essai && !IsBlank(Trim(Controle))`, comme Ctrl de A).
- 6 : `rail_vers_accueil` : sur Scr_Pole et Scr_Site seulement, branche avant `ThisItem.Cle = gNav.Metier, false` (4 formules) ; 26 autres
  écrans : ancrage `!ThisItem.Site` gardé (52 formules), identiques à l'appli assemblée. Écran lu dans le YAML (appel inchangé).
- 8 : `Filtre: "tout"` dans les deux `Patch(gInc, {Bloc: "", …})` vers un autre site. 10 : cases ?, X, V de l'accueil : fond et bord sur
  `ina_rectED`, `ina_rectEX`, `ina_rectEV` posés avant l'image ; les 3 Image n'ont plus de bordure, donc plus de DisabledBorderColor.
- `essai_b.py` : sur l'appli intégrée, plus de bouchon (contrat réel de A) : 0 constat nouveau, verif_studio OK, chiffres égaux,
  essai croisé 0 constat nouveau. Chaîne réelle sur copie /tmp/inc_b/integre : barrière OK, verif_studio OK, 7 essais existants OK ;
  seuls Scr_IncAccueil, IncEtage, IncTournee, Pole, Site (et IncCoupe, corrigé par A) diffèrent de `rounds/T25/app_genere`.
  `essai_assemblage.py` : à ne plus lancer (PATCH déjà intégrés).

## Reste
- Collage ; mesures Studio (points, alertes, temps d'ouverture). Non vérifié :
- Compilation et rendu Studio ; SVG à texte (positions par LargeurTexte, estimation) ; Image avec Fill et marges (propriétés relevées dans
  les YAML du dépôt, rendu non vu) ; `Patch(enregistrement, {champs nouveaux})` de la feuille ; délégation du StartsWith HEL-ISE dans ForAll.
- Nombres « renseignés » (PdR, RxR) : absents des données de la maquette, non recalculés. 33 locaux de A/S-3 = totaux BU (HEL-ISE non relu).
- Impression A4, lecture d'un scan ; animation unique des icônes (de A).
- `tools/__pycache__/fx_fr.cpython-313.pyc` (12/12, 23 h 51, essai sans -B) retiré à 00 h 40. Rien d'autre écrit hors de B/ et /tmp.
