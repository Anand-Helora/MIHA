# INC-1 : relecture indépendante avant collage (13/12/2026)
Relu : App.Formulas.fr.pfx (bloc INC, menus), 4 écrans Inc, Scr_Pole et Scr_Site (contre HEAD~1), 26 rails. Temporaires dans /tmp.

## Verdict : prêt avec corrections
Aucun bloquant : colonnes, fonctions, types, écrans, contrôles et versions concordent avec colonnes_sources.txt et avec des
précédents déjà collés. Trois corrections d'affichage (1 à 3), sans effet sur la compilation, avant le collage ou juste après :
sur panne, l'étage et la feuille lisent l'absence comme un fait ; la coupe écrit « 0 bloc » sur les 102 sites sans fiche.

## Contrôles lancés
- `verif_studio.py rounds/T25/app_genere` répond « OK » sans rien lire (il ne prend que des .yaml et .pfx nommés un à un).
  Relancé sur screens/*.yaml et les deux .pfx : OK.
- `controle_complet.py --app rounds/T25/app_genere --sortie /tmp/…` : 326 constats, 0 bloquant (HEAD~1 : 307). Nouveaux, tous
  « info » : P05b x14 (IncAccueil 3, IncCoupe 3, IncEtage 7, IncTournee 1 : HEL-ISE sur Title indexé, index de recherche), P04a x2
  et R13b x3 (IncCharger), P03 x1 (Scr_IncCoupe, 113 contrôles de 1er niveau). Scr_Pole, Scr_Site : rien de neuf (P05b 3, P06 1
  chacun, déjà là). R03, R06, R07, R08, R12, R16 et F01 à 0 sur les écrans Inc et App.Formulas.

## Constats, du plus grave au moins grave
1. [probable] Scr_IncEtage.yaml:38, :137, :23 · sur panne, l'en-tête lit la panne comme un fait · ine_lblBandeF et ine_lblSous
   n'ont ni Visible ni test de gInc.Etat : en « erreur », la bande dit « extincteurs lus le … » (Lu précédent, ou « lus le  à »)
   et le sous-titre « aucune fiche d'extincteur : état inconnu », sous ine_lblEtat « Un chiffre absent n'est pas « aucune
   fiche » » ; si HEL-ISE échoue (colIncLoc vidé) : « N fiches dans 0 local » ; ine_imgBande vaut `If(false, alerte, journal)` ·
   ine_lblBandeF : `If(gInc.Etat = "lu", …, gInc.Etat = "erreur", "Étage : extincteurs non lus", "Étage : lecture…")`, partie
   locaux si `IsBlank(locErrLoc)` ; ine_lblSous : partie fiches si `gInc.Etat = "lu"`, « locaux non lus » si `!IsBlank(locErrLoc)` ;
   ine_imgBande : `If(gInc.Etat = "erreur" || !IsBlank(locErrLoc), …)`.
2. [probable] Scr_IncTournee.yaml:508, :540, :571 · boutons de portée non gardés · Visible = `!locImpr` seul ; colIncExt vidé par
   la panne donne « étage S-3 : toutes Ok ou aucune fiche », « bloc A : aucune fiche » à côté de « Extincteurs non lus » · ajouter
   `&& gInc.Etat = "lu"` au Visible de int_lblPorE, int_lblPorB, int_lblPorT.
3. [probable] Scr_IncCoupe.yaml:906 (icp_lblNote) · « 0 » pour un vide · visible dès que lu et blocs > 0 ; sur un site sans fiche :
   « Fiches dans 0 bloc sur 5 ; les 5 autres : état inconnu. » · `If(gIncSite.BlocsAvec = 0, "Aucune fiche d'extincteur sur " &
   If(gIncSite.Blocs = 1, "le seul bloc", "les " & gIncSite.Blocs & " blocs") & " : état inconnu", <texte actuel>)`.
4. [à surveiller] Scr_Pole.yaml:514 (pol_lblIncHaut) · même défaut si la liste lue est vide : « Fiches d'extincteurs : 0 site sur
   103 » (pas avec 296 fiches) · `If(gIncSyn.SitesAvec = 0, "Aucun site n'a de fiche d'extincteur", …)`.
5. [à surveiller] Scr_IncTournee.yaml:71 (int_lblEncode) · « , date de la visite non encodée. » écrit en dur, alors que la coupe le
   calcule (gIncSite.Ctrl) · vrai aujourd'hui (DONNEES.md l.26 : seule la fiche d'essai a des dates), faux dès la première date
   encodée · reprendre le test `!Essai && !IsBlank(Trim(Controle))` sur la portée.
6. [à surveiller] Scr_Pole.yaml:1529, :1783 ; Scr_Site.yaml:1416, :1670 · en métier incendie, « Sécurité incendie » du rail ne fait
   rien : la branche ajoutée suit `ThisItem.Cle = gNav.Metier, false`, et ce sont les seuls écrans partagés où gNav.Metier vaut
   "incendie" (arbitrage 7 : « depuis tout écran ») · y placer la branche incendie avant ce test (le fil d'Ariane y mène déjà).
7. [à surveiller] Scr_IncCoupe.yaml:2309, :2563 · rail : si gNav.Site est vide, changer de métier pose gNav.Metier sans Navigate (on
   reste sur la coupe en « locaux ») ; l'accueil et l'étage vont à Scr_Pole · cas quasi impossible ; aligner sur Scr_IncEtage.
8. [à surveiller] Scr_IncAccueil.yaml:949, Scr_IncCoupe.yaml:1833, Scr_Pole.yaml:1037, Scr_Site.yaml:941 (et résultats) · « Aller à »
   vers un autre site garde gInc.Filtre (Scr_Site le remet à "tout") : « Disparus » gardé grise toutes les cases d'un site sans
   disparu · ajouter `Filtre: "tout"` aux `Patch(gInc, {Bloc: "", …})` de ces chemins.
9. [à surveiller] Scr_IncCoupe.yaml:943 · `Visible: =!!IsBlank(gIncCase.Bloc)`, double négation sans précédent · `=IsBlank(…)`.
10. [à surveiller] Scr_IncAccueil.yaml:286, :334, :381 · `DisabledBorderColor` sur trois Image@2.2.3 : seule propriété des écrans INC
   jamais employée ailleurs dans l'appli pour ce type (relevé par type) · à vérifier au collage ; si refusée, supprimer les 3 lignes.
11. [à surveiller] Scr_IncEtage.yaml:6 · RF, produits dangereux, RX lus à travers un enregistrement imbriqué (`{L: l, …}` puis
   `x.L.'Degré de protection incendie'.Value`) · si Studio ne demande pas ces colonnes à HEL-ISE (leçon 10), chaque local dirait
   « non renseigné » sans erreur · à vérifier au collage sur CHJ/A (Business Units : 36 locaux RF au bloc A).
12. [à surveiller] Scr_IncTournee.yaml:7 · Patch d'enregistrement qui ajoute des champs (arbitrage 14) · précédent déjà collé :
   `ForAll(t As x, Patch(x, {Prem: …}))`, Scr_Local.yaml:6 et Scr_Influences.yaml:6 ; risque faible, à vérifier au collage.
13. [à surveiller] App.Formulas.fr.pfx:691 · lien DispForm « Helora%20%20Extincteurs » jamais ouvert · à vérifier au collage sur la
   fiche d'essai (ID 560). Scr_IncCoupe : alerte « trop de contrôles » attendue (113 ; Scr_Projets en a 238).

## Vérifié sans écart
- Bloc INC : colonnes d'Extincteurs ('Type d''extincteur', 'Expiré?', 'Etat Physique', 'Sous catégorie', Statut, Benor, Cartouche,
  BU.Id et .Value, Local, Commentaire, les trois 'Date …', ID) présentes dans colonnes_sources.txt ; Title (affiché « Titre ») et
  'Créé'/'Modifié' comme pour HEL-ISE et les Projets déjà collés ; colonnes de Business Units identiques à LocCharger (l.635) ;
  TInc et IncVide (9 champs, Blank() typé comme LocRisque l.614) ; UDF de comportement en { } et « ;; » ; IfError à branches Set
  (comme Scr_Garde) ; GroupBy à identificateurs ; Ungroup après !IsEmpty ; aucune virgule ni décimale à point hors chaînes ;
  fonctions appelées présentes avec leur signature ; champs lus de gInc, gIncSite, gIncSyn, gIncCase, gIncGeo, colInc* = champs
  posés ; tous les gPal.* lus existent dans PalSombre et PalClair.
- Écrans : versions de contrôles de l'appli ; variables de contexte posées dans OnVisible ; Print comme Scr_HistA4 ; Size jamais
  sous 9 ; animations « 1 », aucune « infinite » ; « Nok » seulement dans MotifEncode ; aucun mot interdit.
- Lecture seule : aucun Patch, Remove, SubmitForm ni UpdateIf vers une source ; Collect vers des collections ; Launch de la fiche.
- Navigation : garde → Scr_Pole en incendie ; rail des 28 écrans → Scr_IncAccueil ; accueil → pôle → site → coupe → étage → fiche →
  tournée et retours ; fil d'Ariane ; « Aller à » et résultats (5 écrans) → Scr_IncCoupe ou Scr_IncEtage ; aucun chemin incendie
  vers Scr_Coupe, Scr_Etage, Scr_Local (branches locaux inatteignables : gNav.Metier posé à "incendie" à l'ouverture).
- Scr_Pole, Scr_Site : en Locaux et Environnement, chaque propriété changée rend l'ancienne valeur ; 21 et 19 contrôles ajoutés,
  visibles en incendie seulement ; ordre inchangé. Les 26 autres écrans : seule la branche du rail insérée (vérifié par script).
