# TR6-A · Tour 2 · Synthèse « Lisibilité et navigation » (12/12/2026)
Lu : CONSIGNE ; A_T1 ergonomie (C), terrain (T), vocabulaire (V) ; B_T1 et B_SYNTHESE (B1-B20) ; TR5 (4 personas, OBS_testeur, captures 03, 04, 10, 11) ; DECISIONS_TR3 ; TR4/SYNTHESE.
Chaque nom, texte « avant » et formule relu dans CODE/env_*.py (env_fiches de 00 h 01). Power Fx en-US ; textes tels qu'affichés (en Python : échapper les apostrophes, doubler les accolades des With).
Contrôles ajoutés : 0 partout. Premier niveau après codage : TdB 114 → 112, fiche BU 100 → 97, fiche flux 92 → 91, Points 78 → 77, Props 84 → 83, Qualité 73 → 72 ; autres inchangés (Circuits 90).
Ordre : B3, B7, B12, B14 de TR6-B avant A7, A8, A9, A11, A14 (mêmes contrôles). Rien de B1-B20 n'est recopié ici ; les points que B_SYNTHESE renvoie à TR6-A sont A13 à A16.

## P1
A1 · Retours (OBS 4 ; 4 personas sur 4). env_points.py l. 108-109, env_props.py l. 92-93, env_qualite.py l. 122-123 : F.lien(P, 'Tdb', …) (evp_, evr_, evq_lblTdb et btnTdb, noms gardés comme evf_lblTdb).
  Texte « Retour au tableau de bord » → « Retour à l'écran précédent » ; action `Navigate(Scr_EnvTdb, ScreenTransition.None)` → `Back(ScreenTransition.None)` ; étiquette « Retour au tableau de bord
  environnement » → « Retour à l'écran d'où cet écran a été ouvert ». Le fil garde « Tableau de bord ». Avec B1, ni le retour ni le fil ne relisent avant 15 min.
A2 · Codes d'étage lisibles sur la coupe (chef de service : bloquant ; site ; capture 02 « 1 2 2 4 1 2 3 »). env_coupe.py case() l. 100-114, evc_lblCase et evc_lblCaseB :
  Text `If(ThisItem.{nbf} > 0, Text(ThisItem.{nbf}), {code})` → `{code}` ; Size de CaseB `If(ThisItem.NbB > 0, 9, 7)` → 7 ; couleurs, fond, graisse inchangés. Tooltip : `ThisItem.{nbf} & " flux"` →
  `ThisItem.{nbf} & If(ThisItem.{nbf} > 1, " affectations", " affectation")` ; + AccessibleLabel = formule du Tooltip (BIM : un lecteur d'écran lit « 2 »). evc_imgLegende, SVG l. 134 :
  « chiffre = nombre de flux de la BU » → « affectations : dans le volet » ; AccessibleLabel l. 141 « ; le chiffre est le nombre de flux de la BU » → « ; chaque case porte son code d'étage, ses affectations sont dans le volet ».
  Tranché : T-D1 et non C5 (image evc_imgNiv, +1) : le code se lit dans la case qu'on clique, sans suivre une échelle à gauche ; le nombre reste au survol et dans evc_lblBuRes. Nb n'est pas touché.
A3 · Liens Melina : 5 libellés pour le même Launch(MELINA, {}) qui ouvre l'accueil, 3 promettent une cible (resp. environnement, BIM, chef ; TR4 § 6). Texte « Ouvrir Melina », sans icône ;
  étiquette (bouton de F.lien) ou Tooltip (lbl) « Ouvrir l'accueil de Melina dans un nouvel onglet ». env_fiches.py l. 169-170 (« Ouvrir dans Melina », « … (BU " & X & ")») et l. 253-254 (« Ouvrir le
  flux dans Melina », « … (flux " & X & ")») ; env_props.py l. 90-91 (« Décider dans Melina », « … pour décider ») ; env_qualite.py l. 120-121 (« Corriger dans Melina », « … pour corriger ») ;
  env_points.py l. 106-107 : icone=True retiré sur ces 5 liens (−1 chacun : evb_, evf_, evp_, evr_, evq_imgMelina ; libellé à x + 6 comme evl_). env_circuits.py l. 189, env_histo.py l. 139 : étiquette.
  env_coupe.py : evc_lblMelina Tooltip (l. 55) ; evc_lblMelinaBu (l. 190-192) « Ouvrir dans Melina » → « Ouvrir Melina », Tooltip « … (BU " & gEnvBu.Title & ")» → idem. env_tdb.py tete() l. 137-140 :
  env_imgMelina et env_btnMelina retirés (−2) ; env_lblMelina → `lbl('="Ouvrir Melina"', 1214, 96, 136, 28, 11, '=gPal.AccentTexte', Underline true, OnSelect = Launch actuel, TabIndex 0, Tooltip et
  AccessibleLabel ci-dessus, HoverFill gPal.Survol, PressedFill gPal.Actif, Visible PRET)` (modèle evc_lblMelina). Rejeté : « Ouvrir Melina (accueil) » (T) : déborde les 130 px du libellé de evl_ et evh_.
A4 · Textes coupés (OBS 2, 3 ; captures 03, 04). Coupe, volet() : evc_galFlux H 250 → 230 ; evc_lblStMix Y y+340 → y+316, H 46 → 60 ; evc_lblStCirc Y y+390 → y+382, H 34 → 52.
  Fiche BU, volet l. 153-164 : retirer ('Usage', '"non renseigné"') de dl (evb_lblK5, evb_lblV5 : −2) ; evb_lblV4 H 36 → 76 ; evb_lblUsageNote « « Usage » : colonne pas encore créée dans la liste des BU
  (à décider). Aucun score, aucun classement de BU. » → « Usage de l'étage : pas encore dans les listes (liste Melina-UsageBU prévue). Aucun score, aucun classement de BU. » (Y, H inchangés).
  Contrôles l. 144-149 : evb_lblCtrlNa `"Contrôle non applicable à " & <Concat> & " (rattachés à un circuit d'un autre type)."` → `"Contrôle non applicable aux flux rattachés à un circuit d'un autre type : "
  & <Concat, condition de B3> & "."`, H 40 → 54 ; evb_lblCtrlProp Y y+132 → y+142 ; evb_lblCtrlRgpd Y y+180 → y+184, H 22 → 34 (texte : A9).
  Tranché : ligne « Usage » retirée (T-C2, chef) plutôt que gardée (V-R5, R12 c) : DECISIONS_TR3 ne la prévoit qu'une fois Melina-UsageBU créée ; la note dit qu'elle manque, sans case « non renseigné ».
A5 · AGW présenté comme texte relu (resp. environnement gêne 3 ; DECISIONS_TR3 l. 36 ; TRA_T1_metier l. 8-10 « lu au moyen d'un outil de résumé »). env_fiches.py fiche_flux :
  evf_lblObl « Obligations de la classe B2 (rappel du texte) » → « Obligations de la classe B2 (résumé de l'AGW, à relire) ». evf_lblOblTxt, 2e puce « • Mélange contenant du B2 : règles B2 (art. 3) ;
  classes séparées à la collecte et au transport (art. 4). » → « • Classes séparées à la collecte et au transport (art. 4), sauf mélange traité selon la classe la plus contraignante, B2 s'il y en a (art. 3). »
  (phrase de evb_lblPtAgw) ; 3e puce « • Collecteur ou transporteur agréé (art. 11). » → « • Collecteur agréé B2 (art. 11). » (« transporteur » : dans aucune source ; P1_A l. 48, TRB_T1_terrain l. 73) ;
  evf_lblOblTxt H 90 → 100, evf_lblObl24 Y y+132 → y+140. evf_lblOblNote « Rappel du texte, à vérifier hors MIHA : MIHA ne juge… » → « Résumé, pas le texte officiel : à relire mot à mot avant toute
  citation. MIHA ne juge… ». evf_lblV2 « · texte de l'AGW » → « · AGW, art. 1, 6° ». evf_lblPied « AGW du 30/06/1994 (Wallex). » → « AGW du 30/06/1994 : résumé de la version Wallex au 08/04/2020, non relu mot à mot. »
  evb_lblPtAgw « AGW 30/06/1994 : … (art. 3). Des contenants distincts dans un même local ne sont pas visés : à vérifier sur place. » → « AGW 30/06/1994 (résumé, à relire) : … (art. 3). Application au local
  de dépôt : à valider ; contenants séparés à vérifier sur place. », H 54 → 62, evb_lblPtLocal Y y+168 → y+174 ; evp_lblAgw : même remplacement, fin « MIHA ne juge pas le point. » gardée (TRAME n° 7 :
  « interprétation, à valider »). Docstring env_fiches l. 7 « comme rappel du texte » → « comme résumé à relire ».

## P2
A6 · Fil d'Ariane (OBS 5 ; BIM : « A/N03 » et « A/N04 » ont la même forme pour deux écrans). env_fiches.py l. 176 (evb_lblFil3) `If(IsBlank(BU.Id), "BU", BU.Bloc & "/" & BU.Etage)` → `If(IsBlank(BU.Id),
  "BU", "BU " & BU.Bloc & "/" & BU.Etage)` ; env_etage.py l. 131 (eve_lblFil3) `BU.Bloc & "/" & BU.Etage` → `If(IsBlank(BU.Id), "Étage", "Étage " & BU.Bloc & "/" & BU.Etage)`.
  Tranché : le fil dit où l'on est, « Retour à l'écran précédent » d'où l'on vient (C-P1) ; fil « historique » (3 personas) rejeté : Power Fx ne lit pas la pile de Back.
A7 · Colonne Circuit cliquable (OBS 3 ; site, BIM, chef). evb_lblAffCirc (env_fiches l. 111-112) et eve_lblFCirc (env_etage l. 96-97) reçoivent les propriétés de evf_lblBuCirc (l. 197-200) : Color
  `If(<autre>, gPal.Chaud, IsBlank(ThisItem.CircuitCode), gPal.Encre, gPal.AccentTexte)`, Underline `!IsBlank(ThisItem.CircuitCode)`, TabIndex `If(IsBlank(ThisItem.CircuitCode), -1, 0)`, OnSelect `{ALLER}`
  (F.ALLER à l'étage, réécrit par B3), HoverFill, PressedFill, Tooltip. evb_btnAff Width 964 → 600 (type, classe, point ; Circuit commence à 604). eve_btnF inchangé (0-270).
A8 · Ce qui s'ouvre doit se voir (OBS 6 ; captures 05, 08 ; resp. environnement : tuile des propositions). evf_lblBuNom (l. 194) : Color gPal.Encre → gPal.AccentTexte, + Underline true ; evf_btnBu Width 360 → 176.
  evq_lblLBu (l. 102) : Color `If(ThisItem.BuId > 0, gPal.AccentTexte, gPal.Encre)`, Underline `ThisItem.BuId > 0` ; evq_lblLType (l. 103) : idem avec `ThisItem.BuId = 0` (règle « classe » : fiche du flux) ;
  evq_btnL : + Tooltip `ThisItem.BU & " · " & ThisItem.Type` (type coupé à 230 px, resp. environnement l. 51 ; après B12, B14). env_tdb.py tuiles(), bloc `if k == 'Prop'` : ch[-2] (env_lblTPropT) Text
  `={titre} & "  ›"`, Color gPal.AccentTexte, Underline true (comme env_lblTAffT ; l'action reste env_btnTProp). evc_lblFxType (env_coupe l. 155) : Color gPal.AccentTexte, Underline true, TabIndex 0,
  OnSelect `Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)`, HoverFill gPal.Survol, PressedFill gPal.Actif, Tooltip `"Fiche du flux " & ThisItem.TypeNom` (nom coupé à 190 px).
A9 · Qui agit (chef : bloquant 2 ; T-A1 à A7). Seule source : DECISIONS_TR3 l. 4-5 (« ses listes se changent par son propriétaire ») ; aucun nom, aucune fonction inventée.
  evb_lblCtrlRgpd (l. 149) « Aucun nom de personne affiché ; le détail s'ouvre dans Melina. » (faux : Launch sans paramètre) → « « À vérifier » : saisie à vérifier dans Melina par son propriétaire (contact non indiqué
  dans les listes). Aucun nom de personne affiché. » evf_lblAlerte (l. 246) « À vérifier dans Melina : des affectations… » → « À vérifier dans Melina par son propriétaire : des affectations… » (suite inchangée).
  evc_lblStCirc (texte final de B3) : préfixe « À vérifier dans Melina · » → « À vérifier dans Melina par son propriétaire · ». evr_lblVolNote (env_props l. 87) « Les décisions (accepter, refuser) se prennent
  dans Melina. Le nom du décideur n'est pas affiché. » → « Les décisions (accepter, refuser) se prennent dans Melina, pas dans MIHA, qui n'indique pas qui décide. » (2 lignes, lien Melina à y+414).
  eve_lblDetPt (env_etage l. 108) « · À vérifier : la fiche HEL-ISE porte « Existe = Non ». » → « · HEL-ISE (liste des locaux) indique « Existe = Non » : si la pièce existe, sa fiche HEL-ISE est à corriger (contact
  non indiqué dans les listes). » ; H 22 → 34 ; eve_lblH0 à H3 Y y+92 → y+100 ; eve_galF Y y+112 → y+120, H 210 → 202. Tranché : « pas par le service » (T) retiré : le terrain saisit des propositions dans Melina.
A10 · Jargon de la fiche BU (chef gênes 3-4, BIM, resp. environnement). evb_lblSous (l. 100) `"BU de Melina (bloc " & … & "). Lecture seule."` → `"Étage " & BU.Etage & " du bloc " & BU.Bloc & ", site " &
  BU.Site & " (une BU = un étage, liste Helora - Business Units). Lecture seule. « n.c. » : classe pas encore saisie dans Melina-Type."`, Width 900 → 1000 (T-D3 et V-R5 fusionnés). Titre evb_lblAff (l. 116)
  `"Affectations de la BU (Melina-Flow) · "` → `"Affectations de l'étage (déchet, point de dépôt, circuit) · "` ; tranché : le mot qui compte les lignes reste (resp. environnement), défini par ses colonnes (chef) ;
  « Déchets de l'étage » (T) serait faux si un type a deux points. evb_lblV3 (dl « Flux ») `CountRows(Distinct(FXB, TypeId)) & " sur " & gEnv.NbTypesTot & " types"` → `With({n: CountRows(Distinct(FXB, TypeId))},
  n & If(n > 1, " types", " type") & " (" & gEnv.NbTypesTot & " au catalogue)")` (chef : « il en manque 8 ? »).
A11 · Même mot pour le même écart. « · circuit » → « · à vérifier : circuit » dans evc_lblFxPoint (env_coupe l. 162), evp_lblFCirc (env_points l. 84), eve_lblFCirc (env_etage l. 96), comme evb_lblAffCirc.
  evp_lblDetSous (env_points l. 94) et eve_lblDetPt (env_etage l. 107) : `If(X.NbB2 = 0, "aucun flux B2", X.NbB2 & " flux B2")` → `If(X.NbB2 = 0, "aucune affectation B2 dans Melina", X.NbB2 & If(X.NbB2 > 1,
  " affectations B2", " affectation B2"))` (X = PT, LOC ; T-D2 « rien d'encodé » et V-R6 « l'unité compte des lignes » fusionnés, comme le prévoit B18). evc_lblBuRes (l. 173) `" proposition(s) en attente"` →
  `If(<nbatt> > 1, " propositions en attente", " proposition en attente")`.
A12 · Propositions, colonne Déchet en nom (chef ; resp. environnement gêne 4 : « CON » lu comme le site CON). env_props.py cols l. 45-46 : ('Déchet', 294, 48) → largeur 150 ; ('Local', 348, …) → X 450 ;
  ('Motif ou décision', 472, 306) → X 574, largeur 204. evr_lblLDec `Coalesce(ThisItem.WasteCode, "—")` → `If(IsBlank(ThisItem.WasteCode), "—", Coalesce(LookUp(colEnvType, 'Code du déchet' =
  ThisItem.WasteCode).Title, ThisItem.WasteCode))`, W 48 → 150, Wrap true, Tooltip `If(IsBlank(ThisItem.WasteCode), "Aucun code de déchet", "Code Melina « " & ThisItem.WasteCode & " »")` ; evr_lblLLoc X 348 → 450 ;
  evr_lblLMotif X 472 → 574, W 306 → 204 (info-bulle entière déjà posée). Tranché : le nom dans la colonne (2 personas), le code en info-bulle ; V-R4 (en-tête « Code », nom en info-bulle) rejeté.
A13 · Gravité « Information » neutre au TdB (renvoyé par B_SYNTHESE ; V-R3 = Q3 ; resp. environnement gêne 1 ; DECISIONS_TR3 l. 8 « couleur neutre … tableau de bord »). env_tdb.py surveiller() :
  ligne 'Pts' : icône f'{HX}Chaud' → f'{HX}Encre2', style 'verif' → 'info' ; sty + `'info': dict(Fill='=gPal.Transparent', Color='=gPal.Encre', BorderColor='=gPal.TraitFort', BorderThickness='=1')`.
A14 · Qualité, textes renvoyés par B_SYNTHESE (R3, Q7, V-R9). evq_lblSous (l. 73) « … MIHA ne corrige rien : les corrections se font dans Melina. » → « Écarts relevés dans Melina, HEL-ISE et Helora - Business Units,
  en lecture seule. MIHA ne corrige rien : chaque écart se corrige dans sa liste source. », Width 900 → 1278. REGLES (Det, suivi de « À vérifier dans <Ou>. » par B7) : autre « Le circuit de l'affectation est
  d'un autre type (Melina-Routing) : son contrôle ne vaut pas pour elle. » → « Affectation rattachée à un circuit d'un autre type (Melina-Routing) : le contrôle du circuit ne vaut pas pour elle. » ; bu « La BU d'origine
  de l'affectation n'existe pas dans la liste « Helora - Business Units ». » → « Affectation dont la BU d'origine n'existe pas dans la liste « Helora - Business Units ». » ; existenon : texte de B7 ; autres inchangés.

## P3
A15 · Types (OBS 7 ; capture 10 : code « B2 » à côté de la classe « B2 »). evt_lblDetLer (l. 102) « … (décision TR-B, à faire par le propriétaire de Melina). » → « Code LER : pas encore de colonne dans
  Melina-Type (ajout retenu, à faire par le propriétaire de Melina). » (DECISIONS_TR3, TR-B 3). Titre evt_lblDet (l. 87) `Coalesce(TY.Code, "—") & " · " & TY.Nom` → `TY.Nom` ; evt_lblDetCat (l. 88) préfixe
  `"Code Melina « " & Coalesce(TY.Code, "—") & " » · " & `. evt_lblTyPied (renvoyé par B_SYNTHESE) → « Code : code de liste de Melina-Type, distinct de la classe. Classe « n.c. » : non renseignée dans
  Melina-Type ; « hors » : Hors AGW 1994. Comptes sur les affectations actives ; « Circuits du type » : un circuit compte une fois par code. » (2 lignes ; en-tête de B15).
A16 · Mots définis où on les lit (chef : « BU », « affectations », « n.c. »). env_lblPied (env_tdb l. 306) fin « Un type sans classe est affiché « n.c. ». » → « … « n.c. » (non classé). Une BU = un étage ;
  une affectation = une ligne de Melina-Flow (BU, type de déchet, point de dépôt, circuit). » (2 lignes, H 36). env_lblTBUT « avec au moins un flux » → « étages (BU) avec au moins un flux ».
  evc_lblPied et evp_lblPied : « Melina-Type (classe) » → « Melina-Type (classe ; « n.c. » = non classé) » (eve_ et evl_lblPied : pas la place sur une ligne).
A17 · evf_imgAbs (l. 228, 231) : SVG « non renseigné » → « pas de colonne » ; AccessibleLabel « ; non renseignés » → « ; aucune colonne dans les listes lues » (resp. environnement : « une case à remplir »).
  env_lblSCircD (l. 243) « À vérifier dans Melina · un contrôle de circuit ne vaut que pour son type » → « À vérifier dans Melina, puis sur place si réel · un contrôle ne vaut que pour son type » (86 car.).
A18 · Circuits, détails du contrôle coupés (OBS 9 ; capture 11). evl_lblCtrlDet (l. 205-206) H 48 → 62, + Overflow `Overflow.Scroll` ; evl_lblEcarts Y y+122 → y+136, H 84 → 70 (défile déjà).

## Reporté ou rejeté (raison)
- F.lien en un seul libellé (C3, −1 par lien) : reporté ; 22 liens sur 9 écrans à revérifier, aucune gêne de persona ; le gain de comptes relève de la maintenance.
- evb_lblCtrlProp cliquable (C11 ; chef, site, resp. environnement) : reporté ; il ouvrirait les 12 propositions du groupe pour « 1 … pour cette BU » (chiffre cliqué ≠ chiffre lu, principe de B4) ;
  il faut un filtre BU dans Propositions (+1 contrôle « BU … · retirer ce filtre », compteurs des filtres à aligner).
- Nom HEL-ISE du local à côté du code (T-B1 à B3, collection colEnvPtNom) : reporté ; 1 lecture HEL-ISE par point sur la coupe, la fiche BU et Points ; l'étage le montre, B13 y mène depuis Points.
- Échelle d'étages en image (C5) : rejetée (A2). Garder la ligne « Usage » (V-R5) : rejeté (A4). Fil « historique » : rejeté (A6). « Ouvrir Melina (accueil) » : rejeté (A3).
- Une fonction « à qui s'adresser » (chef) : attend une fonction donnée par Anand (aucune colonne de contact, DONNEES.md « Rien sur ») ; d'ici là « contact non indiqué dans les listes ».
- Puce vide au lieu de « n.c. » (chef) : rejeté (jamais de classe devinée ; resp. environnement, TR3) ; « n.c. » défini en A10, A15, A16.
- Entrer par son service (env_txtAller, en-tête commun miha_t12) ; local transmis à Locaux (eve_lblLocaux, Local: "") : reportés, hors module.

## À vérifier dans l'aperçu après codage
1. Comptes ci-dessus (TdB 112 ≤ 114) ; yaml.safe_load des sorties ; YAML régénérés (puce B2 orange, OBS 12).
2. Coupe CHJ : N00 à N08 lisibles dans toutes les cases, « N01b » en demi-case ; info-bulle « CHJ/A/N03 · 4 affectations, dont B2 » ; légende dans ses 700 px.
3. Volet A/N03 : « Information · … (AGW art. 3 et 4). » et « À vérifier … par son propriétaire · 3 affectations … » entiers ; types soulignés → fiche du flux → Back → volet gardé (B8).
4. Fiche BU A/N00 et A/N03 : « oui (Déchets d'activités de soins à risque infectieux) » entier ; note Usage ; evb_lblCtrlNa et evb_lblCtrlRgpd entiers ; circuit orange souligné → Circuits ; fil « BU A/N03 ».
5. Étage A/N04 : eve_lblDetPt sur 2 lignes sans chevaucher les en-têtes ; fil « Étage A/N04 » ; circuit cliquable. Fiche flux : 4 puces AGW entières, evf_lblObl24 non chevauché.
6. Points ouvert depuis evl_lblAffPt, Props, Qualité : « Retour à l'écran précédent » ramène à l'écran d'origine. Liens « Ouvrir Melina » sans icône, alignés ; focus clavier sur env_lblMelina.
7. Props : noms de déchets sur 2 à 3 lignes dans 52 px, motif lisible en 204 px. TdB : « 3 points » neutre, « … sur 29  › » souligné. Circuits : détails sur 4 lignes et défilement.
8. Thème clair : liens AccentTexte de evf_lblBuNom, evq_lblLBu, evc_lblFxType ; largeurs de evb_lblSous, evq_lblSous, env_lblSCircD.
