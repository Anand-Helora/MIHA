# TR6-A · Tour 1 · Voix du terrain (chefs de service des unités de soins, responsables de site)
Lu : TR6/CONSIGNE ; TR5/P_* (surtout chef de service, responsable de site), OBS_testeur, captures 02-04, 06, 07, 09 ; vérifié dans CODE/env_*.py ; DONNEES ; TR3 ; TR4/SYNTHESE.
Principe : sans formation, le terrain doit lire quoi déposer, où (code ET nom du local) et qui agit. Le « qui » n'est dans aucune liste (DONNEES l. 35 ; Team écartée, TR4 D3) ;
seule source d'un rôle : TR3 l. 4-5 et 33 (« ses listes se changent par son propriétaire »), déjà affiché par evt_lblDetLer. Formule unique : « dans Melina par son propriétaire,
pas par le service » + « contact non indiqué dans les listes ». Aucun nom, aucune fonction inventée. Premier niveau (sortie/*.yaml) : coupe 77, étage 81, points 78, props 84,
qualité 73, types 84 ; fiche BU 100 et fiche flux 92 déjà au-dessus de 90 : rien n'y est ajouté, la fiche BU perd 2 (C2). Toutes les corrections : 0 contrôle ajouté.

## Retenu
### A. Qui agit, à qui s'adresser
A1 Coupe, evc_lblStCirc : "À vérifier dans Melina · " & n & " flux sur un circuit d'un autre type" → "Saisie à vérifier dans Melina par son propriétaire, pas par le service : " & n &
   " flux sur un circuit d'un autre type (" & Concat(Distinct(Filter(FX, !IsBlank(CircuitType) && CircuitType <> TypeNom), CircuitType), Value, ", ") & ")." ; Y, H : voir C1.
A2 Fiche BU, evb_lblCtrlRgpd : "Aucun nom de personne affiché ; le détail s'ouvre dans Melina." (faux : Launch sans paramètre, env_fiches l. 169) → "« À vérifier » : saisie à
   vérifier dans Melina par son propriétaire, pas par le service ; contact non indiqué dans les listes. Aucun nom de personne affiché." ; Y y+180 → y+182, H 22 → 34.
A3 Fiche flux, evf_lblAlerte : "À vérifier dans Melina : des affectations…" → "À vérifier dans Melina par son propriétaire (pas par le service) : des affectations de ce flux sont
   rattachées à un circuit d'un autre type. Données de test ou à corriger." (3 lignes, tient dans 64 px).
A4 Étage, eve_lblDetPt : " · À vérifier : la fiche HEL-ISE porte « Existe = Non »." → " · HEL-ISE (liste des locaux) indique « Existe = Non » : si la pièce existe, la fiche HEL-ISE est
   à corriger ; contact non indiqué dans les listes." (+ D2) ; H 22 → 34 ; eve_lblH0 à H3 Y y+92 → y+100 ; eve_galF Y y+112 → y+120, H 210 → 202 (4 flux au plus par point).
A5 Qualité, evq_lblSous : "… MIHA ne corrige rien : les corrections se font dans Melina." → "Écarts relevés dans les listes lues, en lecture seule. MIHA ne corrige rien : chaque
   écart se corrige dans sa liste source." (Existe = Non : HEL-ISE ; hors coupe : Helora - Business Units, P_bim l. 51.)
A6 Qualité, evq_lblEcNote : "Données de test (fictives). Un écart se corrige dans Melina ; MIHA le relit à la prochaine ouverture (ou Réessayer)." → ="Données de test (fictives). Cet
   écart se corrige dans " & Switch(gEnvQual, "existenon", "HEL-ISE (fiche du local) ou Melina (point de dépôt)", "etage", "Helora - Business Units", "Melina") & ", pas dans MIHA ;
   contact non indiqué dans les listes." ; Y y+h-80 → y+h-84, H 22 → 34. Promesse de relecture retirée (fausse, P_bim l. 52) ; quand on relit : TR6-B.
A7 Propositions, evr_lblVolNote : "… se prennent dans Melina. Le nom du décideur n'est pas affiché." → "Les décisions (accepter, refuser) se prennent dans Melina, pas dans MIHA ;
   MIHA n'indique pas qui décide (aucun nom affiché)." (« est-ce à moi de décider ? », P_chef 07 : on ne le sait pas, on le dit.)
A8 Launch(MELINA, {}) sans paramètre (Melina n'en lit aucun, TR4 SYNTHESE l. 88) : evc_lblMelinaBu et evb_lblMelina « Ouvrir dans Melina », evf_lblMelina « Ouvrir le flux
   dans Melina », evq_lblMelina « Corriger dans Melina », evr_lblMelina « Décider dans Melina » → « Ouvrir Melina (accueil) ». Tooltip de evc_lblMelinaBu, AccessibleLabel de
   evb_btnMelina : "… (BU " & X & ")" → "Ouvrir l'accueil de Melina dans un nouvel onglet ; y rechercher la BU " & X ; evf_btnMelina : idem, "le flux " & Title. Icônes : TR6-B.
### B. Où déposer : nom du local à côté du code (faisable sans lecture lourde)
'Point de dépôt' de Melina-Flow = ID d'un local HEL-ISE (env_etage l. 3 ; DONNEES l. 40-41). Même lecture que PTNON (env_qualite l. 35-36) : LookUp par ID, délégable, 1 appel
par point, soit 1 ou 2 par BU (DONNEES l. 19-21), 9 au plus. Dans env_coupe.py (importé par env_fiches et env_points), à côté de COUPE :
`nompt(src) = IfError(ClearCollect(colEnvPtNom, ForAll(Filter(src, !IsBlank(Value)) As p, {Id: p.Value, Nom: LookUp('HEL-ISE', ID = p.Value).'Nom local'})), Clear(colEnvPtNom))`
Appels : evc_lblCase.OnSelect et evc_lblCaseB.OnSelect après les deux Set : nompt(Distinct(Filter(colEnvFlux, BuId = ThisItem.Id), PointId)) (IdB pour CaseB) ; fiche BU seule :
PREP ; nompt(Distinct(FXB, PointId)) (OnVisible et Réessayer) ; points : PREP ; nompt(Distinct(colEnvFlux, PointId)) (≤ 9 appels, comme PTNON). Lu par Id : une collection
restée d'une autre BU donne un nom vide, jamais un faux nom.
B1 Fiche BU, evb_lblPtNoms : Concat(Distinct(FXB, Point), Value, ", ") → Concat(Distinct(FXB, PointId) As p, LookUp(FXB, PointId = p.Value).Point & With({n: LookUp(colEnvPtNom,
   Id = p.Value).Nom}, If(IsBlank(n), "", " · " & n)), ", ") (ex. « CHJ/A/N04/057 · utility sale », capture 09).
B2 Coupe, evc_lblBuRes : partie points → formule de B1 sur FX ; " proposition(s) en attente" → If(nbatt > 1, " propositions en attente", " proposition en attente") ; H 34 → 40.
B3 Points, evp_lblSous : "… Un point = un code de Melina ; local, capacité et enlèvements ne sont pas dans les listes." → "… Un point = un local de HEL-ISE ; capacité et
   enlèvements ne sont pas dans les listes." ; evp_lblLocal : "Local, capacité, fréquence d'enlèvement : pas encore dans les listes." → =With({n: LookUp(colEnvPtNom, Id = gEnvPoint)},
   If(IsBlank(n.Id), "Local : voir l'étage", "Local HEL-ISE : " & Coalesce(n.Nom, "nom non renseigné"))) & " · capacité, fréquence d'enlèvement : pas encore dans les listes."
### C. Textes coupés
C1 Coupe, volet (OBS n° 2, capture 03) : evc_galFlux H 250 → 230 (5 lignes de 42) ; evc_lblStMix Y y+340 → y+316, H 46 → 60 ; evc_lblStCirc Y y+390 → y+382, H 34 → 52 (fin y+434).
C2 Fiche BU, evb_lblV4 « oui (Déchets cytotoxiques et » (OBS n° 3) : retirer ('Usage', …) de dl (evb_lblK5, evb_lblV5 : −2 contrôles ; TR3 l. 23 ne prévoit la ligne qu'une fois
   Melina-UsageBU créée) ; evb_lblV4 H 36 → 76. evb_lblUsageNote : "« Usage » : colonne pas encore créée dans la liste des BU (à décider). Aucun score, aucun classement de BU."
   (contredit TR3 l. 16, P_bim l. 30) → "Aucun score, aucun classement de BU.", H 54 → 22.
C3 Fiche BU, evb_lblCtrlNa : "Contrôle non applicable à " & noms & " (rattachés à un circuit d'un autre type)." → "Contrôle non applicable aux flux rattachés à un circuit d'un autre
   type : " & noms & "." (la raison avant la liste) ; H 40 → 54 ; evb_lblCtrlProp Y y+132 → y+142, H 40 → 34.
### D. Mots que le terrain ne comprend pas
D1 Coupe, evc_lblCase : If(ThisItem.Nb > 0, Text(ThisItem.Nb), ThisItem.Code) → ThisItem.Code ; evc_lblCaseB → ThisItem.Code & "b", Size 7. Code d'étage toujours lisible (capture
   02 : « 1 2 2 4 1 2 3 » au lieu de N00 à N06) ; couleurs, orange B2, info-bulle « CHJ/A/N04 · 2 flux » inchangés. evc_imgLegende et son AccessibleLabel : « chiffre = nombre de
   flux de la BU » → « nombre de flux : dans le volet ».
D2 « aucun flux B2 » → « aucun flux B2 encodé » dans eve_lblDetPt et evp_lblDetSous (rien d'encodé ≠ pas de déchet infectieux, P_chef 09).
D3 « n.c. » gardé (TR3 l. 11 ; P_resp_env l. 86), expliqué où le chef le lit : evb_lblSous "… Lecture seule." → "… Lecture seule. « n.c. » : classe pas encore saisie dans Melina-Type."
D4 Propositions, evr_lblLDec : Coalesce(ThisItem.WasteCode, "—") → If(IsBlank(ThisItem.WasteCode), "—", Coalesce(LookUp(colEnvType, 'Code du déchet' = ThisItem.WasteCode).Title,
   ThisItem.WasteCode)) (garde : DEEE sans code, DONNEES l. 12), Wrap true, Tooltip "Code Melina : " & ThisItem.WasteCode ; cols et modèle : Déchet W 48 → 150, Local X 348 → 450,
   Motif X 472 → 574 et W 306 → 204 (info-bulle complète déjà posée). « CON » ne se lit plus comme le site CON, ni « B2 » comme une classe.
D5 Types, evt_lblDetLer : "… (décision TR-B, à faire par le propriétaire de Melina)." → "Code LER : pas encore dans Melina-Type (colonne à créer par le propriétaire de Melina)."
D6 Fiche BU, evb_lblAff : "Affectations de la BU (Melina-Flow) · " & n → "Déchets de l'étage, point de dépôt et circuit · " & n (sources au pied) ; evb_lblV3 : n & " sur " &
   gEnv.NbTypesTot & " types" → n & " types (" & gEnv.NbTypesTot & " au catalogue)" (« il en manque 8 ? », P_chef 04).
D7 Propositions, evr_lblVolAge : "saisies du 05/12 au 05/12" → If(Text(gEnv.AttMin, "dd/mm") = Text(gEnv.AttMax, "dd/mm"), "saisies le " & Text(gEnv.AttMin, "dd/mm"), "saisies
   du … au …") & la suite inchangée. D8 Fiche flux, evf_imgAbs : « non renseigné » des 4 tuiles → « colonne absente » (P_resp_env l. 39) ; AccessibleLabel idem.

## Rejeté (raison)
- Puce vide au lieu de « n.c. » (P_chef) : cacherait un type non classé (TR3 l. 11, P_resp_env l. 86) → D3. « Une question : <fonction à valider par Anand> » (P_chef gêne 2) :
  aucune liste ne la porte → « contact non indiqué dans les listes ». « Local marqué supprimé » (P_chef) : HEL-ISE dit « Existe = Non », pas « supprimé » → A4 cite la valeur.
- Ligne ajoutée sous evb_lblCtrlRgpd (P_chef) : +1 contrôle sur un écran à 100 → A2 réécrit l'existant. Échelle `noms` à gauche de la coupe (P_chef, P_site) : +1 image → D1.
- Retirer « Code Melina « CYT » (code de liste…) » et les tuiles « Pas encore dans les listes » (P_chef) : P_resp_env l. 89 et P_site l. 24 les veulent. evf_lblObl24 « à confirmer » :
  question réglementaire ouverte (TR3 l. 36), texte honnête. « Anomalie local/QR » : valeur de choix Melina sans définition. Circuits, historique : hors besoin du chef de service.
## Hors de mon domaine, appuyé par le terrain (TR6-B ou membre navigation) : retour au tableau de bord en 20 à 25 s (OBS n° 1) ; la coupe oublie l'étage choisi
(Set(gEnvSel, 0), env_coupe l. 38) ; lien point → étage (P_site gêne 2) ; evb_lblCtrlProp cliquable ; recherche d'en-tête vers Locaux (tools/miha_t12.py l. 263, 283) : reportée.
