# TR4 · Tour 1 · Power Apps et ergonomie — écran Scr_EnvCircuits (préfixe evl_)

Sources : TR4/CONSIGNE, TR4/DONNEES_TR4, ENV/DONNEES, ENV/TRAME_DECISION (6, 8, 10), TR3/DECISIONS_TR3, CODE/env_points, env_etage,
env_props, env_fiches, env_tdb (LIRE, FLUX, circuits, surveiller) ; premier niveau relevé dans CODE/sortie : TdB 114, flux 90, BU 100, points 78.
## 1. Cadre
- Lecture seule : Collect et ClearCollect vers des collections locales seulement ; Melina-History n'est pas lue. colEnvCirc est construite
  champ par champ : InterSiteApprovedBy, InterSiteJustification, Description, Team, Constraints, OpsNotes n'y sont pas recopiés.
- Style : F.ecran (bandeau « données de test », en-tête, rail, états lecture/erreur), F.section, F.lien, lbl/txt de env_tdb.
  Fil d'Ariane FIL0 + « Circuits logistiques » (3 éléments comme les points : 51 contrôles communs, mesurés sur Scr_EnvPoints).
## 2. Grille (x, y, largeur, hauteur)
- Titre 72, 92, 760, 34 (18, Heading1) : « Environnement · circuits logistiques ». Sous-titre 72, 124, 1000, 20 : « Circuits de
  Melina-Routing et leurs étapes, en lecture seule. L'état de conformité est celui de Melina ; MIHA signale seulement des écarts. »
- Filtres y 148 : 5 puces 142 × 26 tous les 150 px (dessin de env_props), variable gEnvCircFiltre : « Actifs (n) » = Actif (défaut,
  même compte que la ligne « Circuits » du TdB) ; « À vérifier (n) » = Verif ; « Brouillons (n) » ; « Archivés (n) » (Statut du
  circuit) ; « Tous (n) ». OnSelect : Set(gEnvCircFiltre, clé); Set(gEnvCirc, First(LISTE).Id).
- A Liste 72, 184, 392, 494 · B Circuit et trajet 476, 184, 416, 494 · C1 Contrôle et écarts 904, 184, 446, 240 ·
  C2 Affectations 904, 436, 446, 242 · Pied 72, 690, 1278, 20. Bas de toutes les sections : 678 ; 12 px entre zones.
## 3. Zone A — liste des circuits
- Titre de section : « Circuits · n sur N ». galCirc 88, 226, 360, 396, ligne 54 (7 visibles ; 30 au défilement) ;
  LISTE = SortByColumns(FILTRE, "Site", "Code", "Rev" décroissant). Modèle : rectSel 0,0,360,50 (sélection comme les points) ;
  lblCode 12,4,220,22 (11 gras) « CIR-CHJ-PMC-001 · rév. 1 » ; lblEtat 244,6,104,20 (9 gras) « conforme », « non conforme »,
  « non vérifié » (le mot est toujours écrit) ; lblDet 12,27,336,20 (9, Encre2) « PMC · publié · 1 étape · 16 affectations »
  + « · à vérifier » si Verif, « (inactif) » si !Actif ; btnCirc 0,0,360,50 : Set(gEnvCirc, ThisItem.Id), libellé accessible complet.
- lblCircVide 88, 230 : « Aucun circuit dans Melina-Routing. » ou « Aucun circuit pour ce filtre. »
- y 632 : F.lien « Ouvrir Melina » (icône, x 82, l 170, Launch sans paramètre) ; F.lien « Retour à l'écran précédent » (x 262, l 200, Back()).
## 4. Zone B — circuit choisi et trajet (visible si CI existe ; CI = LookUp(colEnvCirc, Id = gEnvCirc))
- Titre de section « Circuit CIR-CHJ-PMC-001 · révision 1 ». lblNom 492, 220, 384, 22 (10) : nom du circuit, info-bulle.
- lblInfo 492, 242, 384, 34 (9, Encre2, 2 lignes) : « Publié · actif · valide depuis le 03/12/2026 » (ou « du … au … ») + « · pas
  de transfert intersites », « · transfert intersites approuvé le … » ou « · transfert intersites sans approbation enregistrée ».
- lblType 492, 278, 384, 24 : lien d'un seul contrôle (lbl avec OnSelect, comme les lignes « À surveiller » du TdB)
  « Type PMC · fiche du flux › » : Set(gEnvType, CI.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None).
- lblTrajT 492, 308, 384, 20 (10 gras) : « Trajet dans l'ordre de passage · 1 étape ».
- galTrajet 492, 332, 384, 338, ligne 40 (8 visibles ; 10 étapes = 12 lignes au défilement), liste verticale numérotée :
  lblNum 0,4,28,24 (numéro, 10 gras, bordure TraitFort) ; rectFil 13,28,2,12 (trait vers la ligne suivante, caché sur la dernière) ;
  lblLoc 40,0,340,22 (code du local, 10 gras) : lien vers l'étage si la BU existe (Set(gEnvSel, …); Navigate(Scr_EnvEtage)),
  sinon texte simple avec info-bulle « étage absent de la liste des BU » ; lblRole 40,20,340,18 (9, Encre2).
  Test attendu : 1 CHJ/A/N02/004 « Départ · point de départ du circuit » ; 2 CHJ/CU/S-1/001 « Étape · ordre 10 · Local poubelle » ;
  3 CHJ/PKG/S-2/011 « Enlèvement · zone d'enlèvement ».
## 5. Zone C1 — contrôle de Melina et écarts relevés par MIHA
- Titre « Contrôle du trajet (Melina) et écarts ». lblCtrlEtat 920, 224, 130, 26 (10 gras) : valeur de Melina en toutes lettres ;
  Non conforme : fond Chaud, encre sombre (comme la puce B2) ; Conforme : neutre, bordure TraitFort (TRAME : « pastille conforme
  neutre ») ; Non vérifié : Encre2, bordure tiretée. lblCtrlLe 1060, 226, 274, 22 (9) : « contrôle fait par Melina le 04/12/2026 »
  ou « aucun contrôle enregistré dans Melina ».
- lblCtrlDet 920, 256, 414, 52 (9, Encre2, 3 lignes, info-bulle) : « Détails : » & Détails du contrôle (texte produit par Melina).
- lblEcarts 920, 314, 414, 74 (9, bordure Chaud s'il y a un écart) : « Écarts relevés par MIHA : » puis une puce par cas vrai :
  a « 12 affectations sur 16 d'un autre type que PMC : à vérifier dans Melina ; le contrôle ne vaut que pour son type » ;
  b « Validité finie le …, circuit encore actif » ; c « Transfert intersites sans approbation enregistrée » ;
  d « Départ et enlèvement sur deux sites, transfert intersites non déclaré » ; e « n étapes sans local renseigné ».
  Sinon « Aucun écart relevé par MIHA sur ce circuit. » Verif = Actif && (contrôle ≠ Conforme || a || b || c || d || e).
- lblQual 920, 394, 414, 24, lien d'un seul contrôle, visible si a : « Détail dans la qualité des données › » :
  Set(gEnvQual, "autre"); Navigate(Scr_EnvQualite, ScreenTransition.None).
## 6. Zone C2 — BU et affectations desservies
- Titre « Affectations desservies (Melina-Flow) · 16 · 8 BU ». En-têtes y 472 : « BU (fiche) » 920/110,
  « Type de déchet (fiche du flux) » 1038/170, « Point de dépôt » 1216/118.
- galAff 920, 492, 414, 178, ligne 28 (6 visibles), tri BU puis type : lblBu 0,0,110 (lien fiche BU, comme evp_lblFBu) ;
  lblType 118,0,170 (lien fiche flux), « · autre type » écrit si le type diffère du circuit ; lblPt 296,0,118 (texte).
- lblAffVide 920, 496 : « Aucune affectation active de Melina-Flow ne pointe vers ce circuit. »
## 7. Données et formules de principe (PREP passé à F.ecran)
- PREP = If(gEnvEtat <> "pret", LIRE); ClearCollect(colEnvCircAff, …); ClearCollect(colEnvCirc, …); CHOIX.
- colEnvCircAff = ForAll(Filter(colEnvFluxSrc, Actif && !IsBlank('Circuit logistique'.Id)) As f, …) : CircId, BuId, BU, TypeId,
  TypeNom, Point, même calcul que FLUX de env_tdb. Raison : colEnvFlux n'a que CircuitCode ; une révision archivée garde le même code.
- colEnvCirc = ForAll(colEnvRout As r, With({e: étapes de r.ID, a: Filter(colEnvCircAff, CircId = r.ID)}, {Id, Code, Nom, Rev,
  Statut, Actif, Type, TypeId, Debut, Fin, Depart (Point de départ du circuit, sinon code historique), Enl, Site, Inter, InterOk,
  InterLe, Ctrl (vide = « Non vérifié »), CtrlLe, CtrlDet, NbEt, NbAff, NbBu, NbAutre (TypeId ≠ r.TypeId), Verif})).
- CHOIX : filtre vide → « Actifs » ; si gEnvCircCode est posé, gEnvCirc = révision de ce code qui a le plus d'affectations (puis la
  plus haute), gEnvCircCode vidé, filtre « Tous » si le circuit n'est pas dans le filtre ; sinon premier de LISTE.
- Trajet sans collection : With({c: CI, e: Sort(étapes, 'Ordre de passage')}, ForAll(Sequence(CountRows(e) + 2) As k, …)) :
  ligne 1 = départ, dernière = enlèvement, sinon Index(e, k.Value − 1). BU d'un local = LookUp(colEnvBU, Title = 3 premiers segments).
- 30 circuits × 10 étapes = 300 lignes en collection : pas de délégation, aucun calcul lourd.
## 8. Accès depuis les autres écrans (aucun contrôle ajouté)
- TdB : env_lblCircM (ligne « Circuits ») passe de txt à lbl : AccentTexte, souligné, « › », TabIndex 0, HoverFill, PressedFill,
  libellé accessible ; OnSelect = Set(gEnvCircCode, gEnv.CircCode); Set(gEnvCircFiltre, If(gEnv.NbCirc = 0, "tous", "actifs"));
  Navigate(Scr_EnvCircuits, ScreenTransition.None). Reste à 114. La ligne « À surveiller » des circuits reste vers Qualité.
- Fiche flux : evf_lblBuCirc devient un lien (Set(gEnvCircCode, ThisItem.CircuitCode) puis Navigate) ; evf_btnBu passe de 788 à 360
  de large pour ne plus couvrir la colonne Circuit. Reste à 90.
- Points : evp_lblFCirc devient un lien de même (evp_btnF ne couvre que 0–300). Reste à 78. Même retouche possible sur eve_lblFCirc.
- Fiche BU : rien (evb_btnAff couvre toute la ligne ; écran déjà à 100 contrôles de premier niveau).
## 9. Compte des contrôles de premier niveau
Communs 51 (bandeau 3, états 3, message 3, en-tête 25, rail 15, chargement 2) · tête 2 · filtres 5 · A 9 (section 2, galerie, vide,
Melina 3, Retour 2) · B 7 (section 2, nom, info, type, titre du trajet, galerie) · C1 7 (section 2, état, date, détails, écarts, lien) ·
C2 7 (section 2, en-têtes 3, galerie, vide) · pied 1. Total 89 sur 90. Enfants de galeries 5 + 4 + 3 (101 au total).
Pour gagner de la place : date du contrôle dans la puce d'état (−1), lien Melina sans icône (−1).
## 10. Hors champ
Melina-History (pas une source ; plus tard, sans ActorIdentifier ni ActorDisplayName) ; colonnes d'exploitation (Frequency, CollectionDays,
Schedule, ContainerType : pas encore dans l'appli) ; Team, Constraints, OpsNotes, Description, justification intersites (texte libre) ;
GroupingPoint (obsolète) ; schéma graphique du trajet ; recherche par texte ; toute écriture.
## 11. Questions pour le tour 2
1. Melina lit-elle un paramètre (code du circuit) ? Sinon le lien reste « Ouvrir Melina », sans promettre le circuit.
2. Présélectionner le local dans l'étage demande une retouche de env_etage (LIRE_LOC remet gEnvLoc à vide) : on la fait ?
3. Ajouter CircuitId à FLUX dans LIRE (env_tdb) plutôt que colEnvCircAff : plus simple, mais touche le code du TdB.
4. Les étages CHJ/CU/S-1 et CHJ/PKG/S-2 existent-ils dans Helora - Business Units ? Sinon ces lignes du trajet ne sont pas des liens.
5. Libellé « Contrôle du trajet (Melina) » plutôt que « conformité » seule, pour ne pas laisser croire à un contrôle réglementaire ?
## Résumé
1. Scr_EnvCircuits : 5 filtres, puis liste (A), circuit et trajet numéroté (B), contrôle et écarts (C1), affectations (C2).
2. Le trajet est une galerie verticale numérotée départ → étapes → enlèvement ; chaque local ouvre son étage si la BU existe.
3. L'état de conformité est écrit en toutes lettres ; les écarts sont calculés par MIHA, en texte, avec un lien vers Qualité.
4. Accès sans contrôle ajouté : ligne « Circuits » du TdB, colonne Circuit de la fiche flux et des points ; aucun nom de personne lu.
5. 89 contrôles de premier niveau sur 90 ; 30 circuits et 10 étapes tiennent au défilement, sans délégation.
