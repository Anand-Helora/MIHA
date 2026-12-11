# TR6-A · Tour 1 · Ergonome Power Apps (navigation, liens, fil d'Ariane, retours, focus, accessibilité)
Lu : TR6/CONSIGNE, TR5/P_*.md (4), TR5/OBS_testeur, captures 02, 04, 05, 06, 08, 09. Vérifié dans CODE/env_*.py (versions de 18 h 27 à 23 h 39) ; premier niveau
compté dans CODE/sortie : TdB 114, fiche BU 100, flux 92, circuits 90, props 84, types 84, histo 83, étage 81, points 78, coupe 77, qualité 73. Power Fx en-US.

## Principes tranchés (base de toutes les corrections)
P1. Le fil d'Ariane dit OÙ l'on est (Environnement › Tableau de bord › [Coupe · site] › écran) ; « Retour à l'écran précédent » (Back) dit d'où l'on vient, sur
    tous les écrans de détail. Rejeté : un fil « historique » (Power Fx ne lit pas la pile de Back ; il faudrait une pile tenue à la main dans les 49 Navigate).
P2. Un lien = un contrôle (étiquette, OnSelect, TabIndex 0, focus, info-bulle = AccessibleLabel), AccentTexte souligné (Chaud souligné s'il porte un écart).
P3. Melina ne lit aucun paramètre (TR4 § 6) : tout lien vers Melina s'appelle « Ouvrir Melina », sans icône ; « accueil » est dit dans l'info-bulle.

## Corrections retenues (0 contrôle ajouté, sauf C5 : +1 sur la coupe)
C1 · Retours (OBS 4 ; 4 personas sur 4). evp_lblTdb (Scr_EnvPoints), evr_lblTdb (Scr_EnvProps), evq_lblTdb (Scr_EnvQualite), boutons compris (C3) :
  « Retour au tableau de bord », Navigate(Scr_EnvTdb, ScreenTransition.None) → « Retour à l'écran précédent », Back(ScreenTransition.None) ; étiquette « Retour à
  l'écran d'où cet écran a été ouvert ». Points ouvert d'un circuit (evl_lblAffPt) y revient. Dépend de TR6-B : Back relance l'OnVisible du TdB (l. 351-352).
C2 · Liens Melina : 10 liens, 5 libellés (« Ouvrir Melina », « Ouvrir dans… », « Ouvrir le flux dans… », « Décider dans… », « Corriger dans Melina »), 5 avec icône.
  Texte → « Ouvrir Melina » : evc_lblMelinaBu, evb_lblMelina, evf_lblMelina, evr_lblMelina, evq_lblMelina. Icône retirée (icone=False) : evb_, evf_, evp_, evr_,
  evq_imgMelina (−1 chacun) ; TdB : env_imgMelina retiré, l'OnSelect de env_btnMelina passe sur env_lblMelina, env_btnMelina retiré (−2). Étiquette et info-bulle
  de tous (evc_lblMelina, evl_, evh_ compris) → "Ouvrir l'accueil de Melina dans un nouvel onglet" (fin de « (BU …) », « (flux …) ») ; l'action reste dite par
  evr_lblVolNote et evq_lblEcNote.
C3 · Helper F.lien (env_fiches.py l. 40-46), 22 liens sur 9 écrans : txt (TabIndex −1) + bouton → une seule lbl(texte, x + 6, y, w − 12, 28, 11, gPal.AccentTexte,
  Underline true, OnSelect = action, TabIndex 0, AccessibleLabel = Tooltip = etiquette, HoverFill gPal.Survol, PressedFill gPal.Actif, Visible) ; rendu inchangé
  (modèle evc_lblFicheBu, evl_lblQual), info-bulle gagnée (les boutons n'en ont pas) ; −1 contrôle par lien ; paramètre icone abandonné.
C4 · La coupe garde la BU choisie (3 personas ; env_coupe.py l. 38). COUPE : `Set(gEnvSel, 0); Set(gEnvBu, Blank())` → `Set(gEnvBu, LookUp(colEnvCoupe,
  Id = gEnvSel)); If(IsBlank(gEnvBu.Id), Set(gEnvSel, 0))`. Back depuis la fiche BU ou l'étage, et le maillon « Coupe · CHJ » de leur fil, rouvrent le volet de la
  BU ; changer de site (evc_ddSite.OnChange, même COUPE) vide le volet, la BU n'étant pas dans colEnvCoupe.
C5 · Codes d'étage sur la coupe (chef de service : bloquant ; capture 02 : « 1 2 2 4 1 2 3 » au lieu de N00-N06). Nouveau evc_imgNiv (+1, coupe 77 → 78), après
  evc_imgCoupe : img(svg(40, 460, noms), 72 + gEnvGeo.X0 − 62, 186, 40, 460, AccessibleLabel "", Visible de evc_galBlocs) ; `noms` existe (l. 128-129, jamais
  posé), y + gEnvGeo.T0 ; texte fini à 128 px, avant le sol (140). Rejetés : code et chiffre dans la case (34 px) ; Substitute dans le SVG de CoupeSvg (fragile).
  + evc_lblCase et evc_lblCaseB : AccessibleLabel = formule de leur Tooltip (l. 114) ; un lecteur d'écran lit aujourd'hui « 2 » ou « N03 ».
C6 · Colonne Circuit cliquable (OBS 3 ; 3 personas ; la décision TR4 « inchangée » tenait au compte, ceci ajoute 0). evb_lblAffCirc : Color, Underline, TabIndex,
  OnSelect = F.ALLER, HoverFill, PressedFill, Tooltip = ceux de evf_lblBuCirc (l. 196-200) ; evb_btnAff Width 964 → 600 (type, classe, point).
  Idem eve_lblFCirc (capture 09 ; eve_btnF ne couvre que 0-270 ; prévu en TR4 T1 § 8).
C7 · Liens qui n'en ont pas l'air (OBS 6 ; captures 05, 08). evf_lblBuNom : Color gPal.Encre → gPal.AccentTexte, + Underline true ; evf_btnBu Width 360 → 176 (le
  point n'ouvre plus la fiche BU). evq_lblLBu : AccentTexte souligné si `ThisItem.BuId > 0 && ThisItem.Regle <> "existenon"`, sinon Encre ; evq_lblLType : idem
  si `ThisItem.BuId = 0` (règle « classe » : fiche du flux) ; evq_lblLPoint : idem si `ThisItem.Regle = "existenon"` (C8).
C8 · Aller jusqu'au local (OBS 11 ; TR4 § 11 q. 2 ; 3 personas). Variable gEnvLocVoulu (ID HEL-ISE). env_etage.py CHOIX, après le If(… LIRE_LOC), LIRE_LOC inchangé :
  `If(!IsBlank(gEnvLocVoulu), If(gEnvLocVoulu in colEnvLoc.Id, Set(gEnvLoc, gEnvLocVoulu); Set(gEnvLocFiltre, If(LookUp(colEnvLoc, Id = gEnvLocVoulu).NbF > 0,
  "points", "tous"))); Set(gEnvLocVoulu, Blank()));`. TRAJET + `LocId: Switch(k.Value, 1, c.DepId, n, c.EnlId, s.LieuId)`, evl_lblTrLieu + `Set(gEnvLocVoulu, ThisItem.LocId);`.
  Points : evp_lblLocal « Local, capacité, fréquence d'enlèvement : pas encore dans les listes. » → lien `"Voir le local dans l'étage " & K & "  ›"`, OnSelect
  `With({b: LookUp(colEnvBU, Title = K).Id}, If(!IsBlank(b), Set(gEnvSel, b); Set(gEnvLocVoulu, gEnvPoint); Navigate(Scr_EnvEtage, ScreenTransition.None)))`,
  K = `Concat(FirstN(Split(LookUp(colEnvPts, Id = gEnvPoint).Point, "/"), 3), Value, "/")` ; « capacité, enlèvements » reste dans evp_lblSous (texte : autre membre).
  Qualité : evq_btnL → `With({b: LookUp(colEnvBU, Title = Concat(FirstN(Split(ThisItem.Point, "/"), 3), Value, "/")).Id}, If(ThisItem.Regle = "existenon" &&
  !IsBlank(b), Set(gEnvSel, b); Set(gEnvLocVoulu, LookUp(colEnvFlux, Point = ThisItem.Point).PointId); Navigate(Scr_EnvEtage, ScreenTransition.None),
  <If actuel : fiche BU, sinon fiche flux>))` ; AccessibleLabel "Étage du local " & ThisItem.Point pour cette règle.
C9 · Fil d'Ariane (OBS 5 ; « A/N03 » et « A/N04 » ont la même forme pour deux écrans). evb_lblFil3 `If(IsBlank(BU.Id), "BU", BU.Bloc & "/" & BU.Etage)` →
  `If(IsBlank(BU.Id), "BU", "BU " & BU.Bloc & "/" & BU.Etage)` ; eve_lblFil3 → `"Étage " & BU.Bloc & "/" & BU.Etage`. « Coupe · CHJ » gardé (P1 ; avec C4, il rouvre la coupe sur la BU).
C10 · Cible du lien B2 (3 personas : « je clique 3, je lis 12 »). env_lblSCircL : `Set(gEnvQual, "autre"); Navigate(Scr_EnvQualite, …)` → `Set(gEnvCirc,
  LookUp(colEnvRout, Actif && 'Code du circuit' = First(Filter(colEnvFlux, Classe = "B2" && !IsBlank(CircuitType) && CircuitType <> TypeNom)).CircuitCode).ID);
  Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None)` (B2 en tête, « ≠ ») ; env_lblSQualL (« 12 sur 16 › ») garde Qualité.
C11 · Ce qui est cliquable doit se voir. env_lblTPropT (la tuile ouvre les propositions, rien ne le montre) : texte + "  ›", AccentTexte, Underline (comme
  env_lblTAffT). evb_lblCtrlProp (orange, n'ouvre rien) : txt → lbl, Color If(att > 0, gPal.AccentTexte, gPal.Encre), Underline att > 0, TabIndex If(att > 0, 0, −1),
  OnSelect `If(att > 0, Set(gEnvPropFiltre, "En attente"); Navigate(Scr_EnvProps, ScreenTransition.None))`. evc_lblFxType (volet : aucune ligne ne s'ouvre) :
  AccentTexte souligné, TabIndex 0, OnSelect `Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)`.

## Comptes de premier niveau après C1-C11
TdB 114 → 112 · fiche BU 100 → 96 · flux 92 → 88 · circuits 90 → 87 · props 84 → 81 · types 84 → 82 · histo 83 → 81 · étage 81 → 78 · points 78 → 75 · coupe 77 → 78
· qualité 73 → 70. Fiche BU reste au-dessus de 90 : à TR6-B d'en retirer 6 (ex. ligne « Usage » et evb_lblUsageNote, −3, demandés par 2 personas) ; à défaut,
l'ergonomie préfère retirer le maillon « Coupe · » de ce fil (−3) plutôt qu'un lien du volet.

## Remarques rejetées ou reportées
- Fil qui suit le chemin réel (BIM support, chef de service, resp. environnement) : rejeté (P1). Icône « lien » partout : rejeté, +4 contrôles, circuits 90 → 91.
- « Ouvrir Melina (accueil) » (chef de service) : rejeté, trop long pour les liens de 160 px (evl_, evh_ : étiquette de 130 px) ; « accueil » va dans l'info-bulle.
- Entrer par son service (env_txtAller) : reporté ; en-tête commun à tout MIHA (miha_t12.entete) et un service peut couvrir plusieurs BU.
- Filtre par BU dans Propositions (evb_lblCtrlProp vers sa seule BU) : reporté au tour 2 ; +1 contrôle « BU … · retirer ce filtre » (modèle evh_lblFCode).
- « 9 points de dépôt » cliquable (env_lblTAffD) : rejeté ; la ligne mêle points et « absent : … » ; « Tous (9) » est à un clic de « 3 points › ».
- Local transmis par « Ouvrir l'étage dans Locaux » (eve_lblLocaux, Local: "") : reporté ; format NumLocal et SiteId absent, à vérifier dans le module Locaux.
- Enlèvement CHJ/PKG/S-2/011 cliquable : impossible (étage absent de Helora - Business Units ; l'info-bulle de evl_lblTrLieu le dit). Trajet sur la coupe : hors tour.
- Chiffres (« 34 locaux », « 2 » existenon), textes coupés, jargon, temps du TdB : TR6-B ou autres membres ; ici, la navigation seulement.
- À signaler (OBS 12, puce B2 grise) : DisabledColor, DisabledFill, DisabledBorderColor sont déjà dans puce_classe (env_fiches.py l. 53-54, fichier de 23 h 23) ;
  les captures de 23 h 48 viennent sans doute d'un import antérieur : à revérifier dans Studio avant de recoder.
