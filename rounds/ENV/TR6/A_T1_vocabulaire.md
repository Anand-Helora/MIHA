# TR6-A · Tour 1 · Membre « vocabulaire et réglementation » (12/12/2026)
Lu : TR6/CONSIGNE, TR5/P_*.md (surtout P_responsable_environnement), OBS_testeur, TR3/DECISIONS_TR3, TRB_SYNTHESE, TRB_T1_reglementation, TRAME_DECISION,
AVIS_CONSEILLER, P1_A_metier, captures 01, 03 à 07, 10 ; chaque texte vérifié dans CODE/env_*.py. Aucun article ni exigence ajoutés.
Mots : flux = type de déchet ; affectation = ligne de Melina-Flow (BU + type + point + circuit), unité des comptes de lignes ; classe = « Classe réglementaire » ;
code = « Code du déchet », jamais montré comme une classe ; « Information » = neutre ; « À vérifier » = écart (orange) ; renvoi AGW = « résumé » tant que non relu mot à mot.

## Corrections retenues (texte ou propriété : 0 contrôle ajouté partout, rien de plus sur Scr_EnvTdb)
R1 · Fiche du flux : « rappel du texte » et « (Wallex) » surestiment une lecture par résumé (P_resp_env gêne 3 ; DECISIONS_TR3 réserve ; TRB_SYNTHESE § 0).
- evf_lblObl : « Obligations de la classe B2 (rappel du texte) » → « Obligations de la classe B2 (résumé de l'AGW, à relire) ».
- evf_lblOblTxt, 2e puce : « • Mélange contenant du B2 : règles B2 (art. 3) ; classes séparées à la collecte et au transport (art. 4). » → « • Classes séparées à la
  collecte et au transport (art. 4), sauf mélange traité selon la classe la plus contraignante, B2 s'il y en a (art. 3). » (réserve de l'art. 4, TRB D6).
- evf_lblOblTxt, 3e puce : « • Collecteur ou transporteur agréé (art. 11). » → « • Collecteur B2 agréé (art. 11). » (« transporteur » : dans aucune source du dépôt).
- evf_lblOblNote (B2) : « Rappel du texte, à vérifier hors MIHA : MIHA ne juge pas… » → « Résumé, pas le texte officiel : à relire mot à mot avant toute citation. MIHA ne juge pas… ».
- evf_lblV2 : « B2 · texte de l'AGW » → « B2 · AGW, art. 1, 6° ». evf_lblPied : « AGW du 30/06/1994 (Wallex). » → « AGW du 30/06/1994 : résumé de la version Wallex au
  08/04/2020, non relu mot à mot. » (version citée par TRB_T1 l. 7-8 et P1_A l. 5). Gardés : evf_lblObl24 (« à confirmer », honnête) et « non applicable… ».
R2 · Fiche BU, Points : « Des contenants distincts dans un même local ne sont pas visés » affirme une interprétation (TRAME n° 7 et TRB § 5.1 : « à valider »).
- evb_lblPtAgw → « AGW 30/06/1994 (résumé, à relire) : classes séparées à la collecte et au transport (art. 4), sauf mélange traité selon la classe la plus
  contraignante, B2 s'il y en a (art. 3). Application au local de dépôt : à valider. » (225 car., 3 lignes) ; evp_lblAgw : même texte + « MIHA ne juge pas le point. »
R3 · Tableau de bord : l'Information « 3 points » a le même contour orange que l'écart « 3 affectations B2 » (P_resp_env gêne 1, capture 01), contre DECISIONS_TR3
(« couleur neutre … tableau de bord », appliqué partout sauf ici). Graphisme : correction ciblée justifiée.
- env_lblSPtsP : style « verif » → « info » (Fill Transparent, Color gPal.Encre, BorderColor gPal.TraitFort, BorderThickness 1) ; env_imgSPts : {HX}Chaud → {HX}Encre2.
- env_lblSCircD : « À vérifier dans Melina · un contrôle de circuit ne vaut que pour son type » → « À vérifier dans Melina, puis sur place si réel · un contrôle ne vaut
  que pour son type » (86 car.) : sur données réelles le DASRI suivrait ce trajet (P_resp_env, capture 11) ; TRB D5 : « d'abord une donnée à vérifier ».
R4 · Code lu comme classe (code « B2 » du DASRI, capture 10 ; « CON » lu comme site). Renommage B2 → INF : dans Melina, par son propriétaire (TR-B n° 4).
- evt_lblDet : `Coalesce({TY}.Code, "—") & " · " & {TY}.Nom` → `{TY}.Nom` ; evt_lblDetCat : préfixe `"Code Melina « " & Coalesce({TY}.Code, "—") & " » · " & ` (mot de evf_lblV0).
- evt_lblTyPied → « Code : code de liste de Melina-Type, distinct de la classe. Classe « n.c. » : non renseignée dans Melina-Type ; « hors » : Hors AGW 1994. Comptes
  sur les affectations actives ; un circuit compte une fois par code. » (213 car.). evr_lblH3 : « Déchet » → « Code » ; evr_lblLDec : Tooltip
  `=Coalesce(LookUp(colEnvType, 'Code du déchet' = ThisItem.WasteCode).Title, "code absent de Melina-Type")`.
R5 · Repères internes et sources inexactes (OBS 7, P_bim_support).
- evt_lblDetLer : « … (décision TR-B, à faire par le propriétaire de Melina). » → « Code LER : pas encore de colonne dans Melina-Type (ajout retenu, à faire par le propriétaire de Melina). »
- evb_lblUsageNote → « Usage de l'étage : pas encore dans les listes (liste Melina-UsageBU retenue, à créer). Aucun classement de BU. » (TR-A n° 1 : rien dans les BU).
- evb_lblV5 : « non renseigné » → « pas encore dans les listes » ; evf_imgAbs : SVG « non renseigné » → « pas de colonne », AccessibleLabel « ; non renseignés » → « ; aucune
  colonne dans les listes lues » (DONNEES.md « Rien sur… »).
- evb_lblSous : « BU de Melina (bloc A, étage N03 du site CHJ). Lecture seule. » → `"Étage " & Etage & " du bloc " & Bloc & ", site " & Site & " (une BU = un étage,
  liste Helora - Business Units). Lecture seule."` : la BU vient de Helora - Business Units, pas de Melina.
R6 · « flux » utilisé pour compter des affectations (P_resp_env ; captures 03, 06).
- evc_lblStCirc « n flux sur un circuit d'un autre type » → « n affectation(s) … » ; evp_lblPtDet et evp_btnPt `If(N > 1, " flux", " flux")` → `" affectations"/" affectation"` ;
  evp_lblDetSous et eve_lblDetPt « aucun flux B2 / n flux B2 » → « aucune affectation B2 / n affectation(s) B2 » (NbB2 compte des lignes) ; evc_imgLegende (SVG et
  AccessibleLabel) « chiffre = nombre de flux de la BU » → « chiffre = affectations de la BU » (Nb = CountRows des affectations).
- evb_lblAff : « Affectations de la BU (Melina-Flow) · 4 » → « Affectations de la BU : déchets et point de dépôt · 4 » (la liste reste citée au pied).
- evb_lblV3 : « 4 sur 12 types » → `CountRows(Distinct(FXB, TypeId)) & " types (" & gEnv.NbTypesTot & " au catalogue)"` (P_chef : « il en manque 8 ? »).
R7 · Même mot pour le même écart : « · à vérifier : circuit X » (déjà dans evb_lblAffCirc, evf_lblBuCirc) remplace « · circuit X » dans evc_lblFxPoint, evp_lblFCirc,
eve_lblFCirc (P_chef : « circuit PMC m'inquiète sans me dire quoi faire »).
R8 · Définitions au pied (P_chef : « BU », « affectations », « n.c. » inconnus). env_lblPied : « … affiché « n.c. ». » → « … affiché « n.c. » (non classé). Une BU = un étage ;
une affectation = une ligne de Melina-Flow (BU, type de déchet, point de dépôt, circuit). » (410 car., 2 lignes, hauteur 36). env_lblTBUT : « avec au moins un flux » →
« étages (BU) avec au moins un flux ». evb_lblPied, evp_lblPied : « Melina-Type (classe) » → « Melina-Type (classe ; « n.c. » = non classé) ».
R9 · Qualité : « corrections … dans Melina » faux pour HEL-ISE et Helora - Business Units ; « relit à la prochaine ouverture » faux (P_resp_env, P_bim, PREP l. 63).
- evq_lblSous → « Écarts relevés dans les listes lues, en lecture seule. MIHA ne corrige rien : l'écart se corrige dans la liste citée par le contrôle. »
- REGLES (Det, donc evq_lblRegD et evq_lblEcDet), unité en premier mot : autre → « Affectation rattachée à un circuit d'un autre type (Melina-Routing) : le contrôle du
  circuit ne vaut pas pour elle. » ; existenon → « Affectation dont le point de dépôt a une fiche HEL-ISE « Existe = Non » : à vérifier dans HEL-ISE ou Melina. » ;
  etage → « BU d'un site renseigné dont l'étage n'est pas un code de niveau (S-1, N00…) : à vérifier dans Helora - Business Units. » (≤ 118 car., 2 lignes).
- evq_lblEcNote → « Données de test (fictives). HEL-ISE est relu à chaque ouverture de cet écran, les autres listes au retour au tableau de bord. » (à caler sur TR6-B).
R10 · Liens Melina : Launch(MELINA, {}) ouvre l'accueil (P_resp_env, P_bim gêne 4). evb_lblMelina, evc_lblMelinaBu « Ouvrir dans Melina », evf_lblMelina « Ouvrir le flux
dans Melina », evq_lblMelina « Corriger dans Melina », evr_lblMelina « Décider dans Melina » → « Ouvrir Melina » ; leurs btn/Tooltip « (BU x) », « (flux x) », « pour corriger »,
« pour décider » → « Ouvrir l'accueil de Melina dans un nouvel onglet ». evb_lblCtrlRgpd « le détail s'ouvre dans Melina » → « le détail est dans Melina ».
evc_lblBuRes « proposition(s) » → If(nbatt > 1, " propositions", " proposition").

## Rejetées (raison)
- Orange plein de « 3 BU » B2 (P_resp_env) : marque de classe de la coupe et des puces, à garder (P_chef) ; la hiérarchie vient de R3.
- « n.c. » remplacé par rien (P_chef) : jamais de classe devinée (P_resp_env) ; défini en R8. Info-bulle sur la puce : masquée par evb_btnAff.
- « révision », « Melina-Routing-Step », « Opération OP-… », « Desservi (Melina-Flow) » : vocabulaire Melina utile aux écrans Circuits et Historique (P_site, P_bim).
- Légende « « hors » : Hors AGW 1994 » sans type « hors » : PIL et DEEE sont proposés hors AGW (TR-B n° 1). « [TEST pire cas] », code B2 → INF : données Melina.
- env_lblSB2L « (infectieux, cytotoxiques) » : exact aujourd'hui ; à reprendre quand le type B2 « Objets piquants et tranchants » (TR-B n° 2) existera.
- Fonction « à qui s'adresser » (P_chef) : aucune colonne de contact (DONNEES.md) ; seulement si Anand donne une fonction : reporté.
- evc_lblStMix, evb_lblV4, evb_lblCtrlNa coupés (OBS 2, 3) : textes exacts, mise en page ; env_lblSCircL vers Scr_EnvCircuits (je l'appuie), retours, fil d'Ariane,
  unités chiffrées de Qualité, « 34 locaux » : navigation ou chiffres, aux autres membres et à TR6-B.

## Reste à vérifier (hors MIHA)
- Relecture mot à mot sur Wallex des art. 1 (4° à 6° bis), 2, 3, 4, 11, 14 et de l'annexe point 2 par le responsable environnement ; d'ici là, « résumé » reste affiché.
- Art. 11 : le dépôt dit « collecteur » (P1_A, AVIS_CONSEILLER, TRB_T1), « transporteur » seulement si le texte le dit ; art. 4 au local de dépôt et 24 h à l'hôpital : « à valider ».
