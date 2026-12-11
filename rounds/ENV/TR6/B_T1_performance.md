# TR6-B · Tour 1 · Membre « performance et maintenance Power Apps » (OnVisible, lectures, collections, délégation, contrôles, variables)
Lu : TR6/CONSIGNE, TR5/OBS_testeur, les 4 TR5/P_*.md, code de 23 h 39 (env_tdb, env_fiches, env_coupe, env_etage, env_circuits, env_histo, PREP de points, props,
qualite, types). Premier niveau recompté en mémoire (rien d'écrit) : TdB 114, fiche BU 100, fiche flux 92, Circuits 90, Props 84, Types 84, Histo 83, Étage 81,
Points 78, Coupe 77, Qualité 73. Toutes mes corrections : 0 contrôle ajouté. Formules en-US.

## 1. Ce qui coûte (observé)
- Scr_EnvTdb.OnVisible (env_tdb.py l. 351-352) lance LIRE sans condition : 6 lectures SharePoint, 5 collections et CHIFFRES à chaque retour, d'où le voile de
  20 à 25 s (OBS 1, les 4 personas). Les 10 autres écrans font If(gEnvEtat <> "pret", LIRE), puis refont leurs calculs locaux à chaque ouverture (2 à 6 s).
- gEnv et les collections sont globales : sans relecture, le TdB n'a rien à recalculer. Exception : colEnvLoc (étage) n'est refaite que si la BU change (CHOIX,
  env_etage.py l. 32). LIRE (4 240 caractères) est recopiée 31 fois : 2 sur le TdB et la coupe, 3 sur les 9 autres écrans (OnVisible, Réessayer = LIRE ; PREP).

## 2. Corrections retenues, par priorité (0 contrôle ajouté pour chacune)
C1 · P1 · Scr_EnvTdb, OnVisible de l'écran (env_tdb.py scr() l. 351-352 ; constante RELIRE).
  Avant : Set(gCharge, "Lecture des listes Melina…"); {NOMS}; {LIRE}; Set(gCharge, "")
  Après : Set(gCharge, "Lecture des listes Melina…"); {NOMS}; If(gEnvEtat <> "pret" || DateDiff(gEnv.Le, Now(), TimeUnit.Minutes) >= 15, {LIRE}); Set(gCharge, "")
  gEnv.Le est posé par CHIFFRES (l. 103), juste avant gEnvEtat = "pret". gEnvEtat garde ses 4 états ("" jamais lu, "lecture", "pret", "erreur") et les autres
  écrans ne changent pas. Pendant 15 min, le retour au TdB (fil, evp_/evr_/evq_btnTdb, Back) ne lit rien ; au-delà il relit, et le bandeau donne l'âge des chiffres.
C2 · P1 · Les 11 écrans, <P>_lblBandeau (env_, evc_, evb_, evf_, eve_, evl_, evh_, evp_, evr_, evq_, evt_) : relecture volontaire.
  Text, avant : … & " · lecture seule, lu le " & Text(gEnv.Le, "dd/mm/yyyy hh:mm") & If(gEnv.Tronque, …)   après : … & Text(gEnv.Le, "dd/mm/yyyy hh:mm") & " · relire  ›" & If(gEnv.Tronque, …)
  Ajouts : OnSelect = Select(<P>_btnReessayer) ; TabIndex = 0 (au lieu de -1) ; HoverFill = gPal.Survol ; PressedFill = gPal.Actif ; Tooltip = "Relire maintenant les
  listes Melina et Helora - Business Units" ; AccessibleLabel = "Relire les listes ; lecture actuelle du " & Text(gEnv.Le, "dd/mm/yyyy hh:mm").
  Pourquoi Select : <P>_btnReessayer existe sur les 11 écrans (vérifié) et fait déjà LIRE puis les calculs de l'écran (etats() d'env_fiches et d'env_coupe). La page
  courante est relue sur place, quel que soit gEnvEtat, sans 32e copie de LIRE ; les autres écrans refont leurs collections à leur prochaine ouverture (étage : C5).
  Code : bandeau(p='env') nomme f'{p}_…' et pose Select({p}_btnReessayer). env_fiches.ecran() l. 76 : écrire E.bandeau(P) au lieu de EC.renomme(E.bandeau()).copy(),
  car ecran() ne renomme que les clés (la formule garderait « evc_btnReessayer », contrôle d'un autre écran). env_coupe.scr() inchangé : renomme() touche aussi les formules.
  Risque : Select() sur un bouton invisible (Visible = gEnvEtat = "erreur"), admis par la règle du projet si DisplayMode reste actif (t25_assemble.py l. 168-169) ;
  à vérifier dans l'aperçu. Repli : OnSelect = la formule même de <P>_btnReessayer.
C3 · P1 · Scr_EnvCoupe, fin de COUPE (env_coupe.py l. 38), utilisée par OnVisible (OUVRIR), evc_ddSite.OnChange et evc_btnReessayer.
  Avant : …; Set(gEnvSel, 0); Set(gEnvBu, Blank())     Après : …; Set(gEnvBu, LookUp(colEnvCoupe, Id = gEnvSel)); If(IsBlank(gEnvBu.Id), Set(gEnvSel, 0))
  Au retour d'une fiche ou d'un étage, et après « relire », le volet garde la BU (Nb et B2 repris de la colEnvCoupe refaite). Autre site ou BU hors coupe : absente
  de colEnvCoupe, donc gEnvSel = 0 comme aujourd'hui. Depuis le TdB, même site : la coupe rouvre la dernière BU, accepté (gEnvBu n'est lu que par la coupe).
C4 · P2 · Circuits → Étage : présélection du local ; nouvelle variable globale gEnvLocVoulu (ID HEL-ISE).
  TRAJET (env_circuits.py l. 84-93), dans l'enregistrement après BuId : LocId: Switch(k.Value, 1, c.DepId, n, c.EnlId, s.LieuId)
  evl_lblTrLieu.OnSelect, avant : If(!IsBlank(ThisItem.BuId), Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvEtage, ScreenTransition.None))
    après : If(!IsBlank(ThisItem.BuId), Set(gEnvSel, ThisItem.BuId); Set(gEnvLocVoulu, ThisItem.LocId); Navigate(Scr_EnvEtage, ScreenTransition.None))
  CHOIX (env_etage.py l. 32-35), à insérer juste après « If(gEnvLocCle <> {CLE} || IsEmpty(colEnvLoc), {LIRE_LOC}); » :
    If(!IsBlank(gEnvLocVoulu) && gEnvLocVoulu in colEnvLoc.Id, Set(gEnvLocFiltre, If(LookUp(colEnvLoc, Id = gEnvLocVoulu).NbF > 0, "points", "tous"));
    Set(gEnvLoc, gEnvLocVoulu)); Set(gEnvLocVoulu, Blank());
  LIRE_LOC reste inchangé : il vide gEnvLoc et gEnvLocFiltre, puis le choix demandé est appliqué et effacé ; les deux lignes suivantes de CHOIX le gardent (gEnvLoc
  est dans FILTRE). Retour d'une fiche (Back) : variable vide, sélection gardée. Un local absent de colEnvLoc (« Existe = Non » sans flux) donne le premier point,
  comme aujourd'hui. Le même mécanisme sert au lien point → étage (evp_lblDet, à TR6-A) : Set(gEnvLocVoulu, gEnvPoint). Ajouter gEnvLocVoulu à la docstring d'env_etage.py.
C5 · P2 · LIRE (env_tdb.py l. 112), cohérence de l'étage. Avant : …; {CHIFFRES}; Set(gEnvEtat, "pret"), … ; après : …; {CHIFFRES}; Set(gEnvLocCle, Blank());
  Set(gEnvEtat, "pret"), … L'étage relit alors HEL-ISE à sa prochaine ouverture (1 lecture délégable) et recompte sur la nouvelle colEnvFlux.
C6 · P2 · Scr_EnvQualite, evq_lblEcNote (env_qualite.py l. 117) : relecture promise mais absente (BIM, resp. environnement) ; 113 caractères contre 116.
  Avant : "Données de test (fictives). Un écart se corrige dans Melina ; MIHA le relit à la prochaine ouverture (ou Réessayer)."
  Après : "Données de test (fictives). Un écart corrigé dans sa liste source apparaît ici après « relire » (bandeau du haut)." (vrai avec C2 : LIRE puis PTNON, LIGNES)
C7 · P3 · CHIFFRES, Tronque (env_tdb.py l. 103) : seules 3 listes sur 6 sont surveillées (BIM). Avant : Max(CountRows(colEnvBUSrc), CountRows(colEnvFluxSrc),
  CountRows(colEnvProp)) >= ProjLimiteLignes ; après : ajouter CountRows(colEnvType), CountRows(colEnvRout), CountRows(colEnvEtape) dans le Max.
C8 · P3 · FLUX (env_tdb.py l. 69-74) : règle « autre type » calculée une seule fois, par l'ID (BIM : le « 12 » a deux définitions).
  Dans le With de FLUX, ajouter ci: LookUp(colEnvRout As r, r.ID = f.'Circuit logistique'.Id), puis CircuitType: ci.'Type de déchet'.Value, CircuitCode: ci.'Code du
  circuit' et Autre: !IsBlank(ci.'Type de déchet'.Id) && ci.'Type de déchet'.Id <> f.'Type de déchet'.Id (même règle que colEnvCircAff). Remplacer ensuite
  « !IsBlank(CircuitType) && CircuitType <> TypeNom » par « Autre » (ThisItem.Autre en galerie) : env_tdb l. 94 et 96 ; env_fiches l. 27, 144, 146 et 233 ;
  env_coupe l. 161, 180 et 183 ; env_points l. 77 ; env_qualite l. 26. Gain : 1 LookUp au lieu de 2 par affectation, une seule définition.

## 3. Rejetées (raison)
- Set(gEnvEtat, "") dans pol_btnTdb (chef de service) : ajoute 20 à 25 s à chaque entrée du module et retouche Scr_Pole ; C1 et C2 suffisent.
- TdB en If(gEnvEtat <> "pret", LIRE) sans âge (responsable environnement) : la session ne relirait jamais seule ; 15 min bornent l'écart.
- 15 min sur les 10 autres écrans : 20 à 25 s au milieu d'un parcours, étage remis à zéro (LIRE_LOC) ; une seule règle, au TdB. Contrôle « Relire » séparé :
  +1 par écran, interdit sur le TdB (114). Relecture conditionnelle de Melina-History (HIST, env_histo.py l. 39) : 19 lignes, 1 lecture ; fraîcheur du journal gardée.

## 4. Reportées (raison)
- EnvLire(): Void dans App.Formulas, comme LocCharger et LocRelire (T23/F1) : 31 copies de LIRE ramenées à 1 ; touche App.Formulas commun et t25_assemble.py.
- PTNON (Qualité : 1 LookUp HEL-ISE par point à chaque ouverture, 9 aujourd'hui) : If(gEnvPtNonLe <> gEnv.Le, {PTNON}; Set(gEnvPtNonLe, gEnv.Le)). À mesurer au 2e site.
- Filtre gEnvSite sur Points, Circuits, Qualité et Propositions (responsable de site) : sans effet visible avec un seul site, et sans gain de lecture.

## 5. Garde-fous pour la synthèse
- Fiche BU (100) et fiche flux (92) dépassent déjà 90, Circuits est à 90 : toute correction TR6-A sur ces écrans doit être à 0 contrôle (OnSelect sur un label existant).
- Avec C1, le retour au TdB ne relit plus : le choix entre Back() et le TdB (evp_, evr_, evq_btnTdb) relève de TR6-A, sur le sens seulement.
- Hors de mon rôle, avis favorable à 0 contrôle : eve_lblSous doit écrire CountRows(Filter(colEnvLoc, !Non)) & " locaux existants" (33 et non 34, P_bim_support).
- Après codage : premier niveau inchangé ; aperçu : retour au TdB sans voile, « relire » sur TdB, étage, coupe (BU gardée), trajet CHJ/A/N02/004 (/004, « Tous »).
