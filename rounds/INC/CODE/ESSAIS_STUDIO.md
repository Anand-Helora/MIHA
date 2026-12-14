# INC-1 — Collage dans Studio et essais en aperçu (13/12/2026, 01 h 05 à 02 h 30)

## Collage (Claude, Chrome d'Anand)
1. Source `Helora - Extincteurs` ajoutée (Données, SharePoint, site masterplan) ; seule cette liste ajoutée (vérifié).
2. App.Formulas remplacé (Formulas, Ctrl+A, Ctrl+V) par `rounds/T25/app_genere/App.Formulas.fr.pfx` (sha256 9c69a02fa8dcdae7, vérifié dans le
   navigateur). Transfert : fichier brut ouvert depuis GitHub dans un onglet, copié par le navigateur (empreinte vérifiée avant chaque copie).
3. Écrans collés : Scr_IncAccueil, Scr_IncCoupe, Scr_IncEtage, Scr_IncTournee (nouveaux) ; Scr_Pole et Scr_Site (supprimés puis collés).
4. Rail : « Rechercher, Remplacer » de Studio, ancrage `!ThisItem.Site; Set(gMsg; ThisItem.Titre`, 56 formules des 28 écrans existants
   (6 occurrences des écrans du module décochées : 62 trouvées, 56 remplacées), branche « Sécurité incendie » vers Scr_IncAccueil.
5. Vérificateur, premier passage : 12 erreurs. 10 sur Scr_IncCoupe (Size « ==If » sur icp_lblNiv et icp_lblBloc, inc_a.py l.594 et 598) ;
   2 sur Scr_IncTournee.OnVisible (IfError : branche réussie Table, branche erreur Boolean, inc_b.py l.869). Corrigé à la source,
   réassemblé (barrière, verif_studio, 7 essais OK), les deux écrans recollés. Second passage : **0 erreur**, 2 avertissements
   (délégation, Scr_IncTournee.OnVisible : HEL-ISE par StartsWith dans ForAll, attendu), Performances 13 (10 avant).
6. **Enregistré à 02 h 18:32.** Pas de publication.

## Essais en aperçu (données réelles)
- Accueil : extincteurs lus à 02 h 11 ; 296 fiches à CHJ ; ? 22 dont 1 d'essai ; X 150 ; V 124 ; tuiles Plans « lot suivant », Hydrants
  « aucune donnée réelle », Détection « section à venir » ; bande Locaux (totaux de la nuit du 13/12 à 00 h, 67 RF, constat des fiches de test).
  Icônes tracées puis un tour. Défaut : « 150 en défaut » coupé dans la tuile.
- Choix du pôle : 8 pôles, sites et blocs lus (97 sites aujourd'hui) ; « 1 site sur 97 » ; « État inconnu » sur 7 pôles. Défaut : les deux
  étiquettes d'une ligne d'état sont placées par une largeur estimée et se décalent ; chevauchement sur le Pôle 1.
- Choix du site : 8 tuiles, silhouettes, locaux comptés ; CHJ ? 22 X 150 V 124 sur 296 ; 7 sites « État inconnu · aucune fiche lue ».
  Défaut : ligne de HDN coupée.
- **Coupe de CHJ : totaux justes (172 à vérifier, 11 blocs sur 23, filtres), mais cases mal placées** (une quinzaine, mauvaises
  colonnes) : capture `STUDIO/coupe_cases_decalees.png`. Renvoyé à la table A.
- Case A/N08 : panneau juste (1 disparu, 1 en défaut dont 1 expiré, 1 Ok ; 3 fiches ; tournées 2, 35, 68).
- Étage A/N08 : 86 locaux existants (HEL-ISE), local 009 couloir, EXTIN03 * disparu, EXTIN02 expiré, EXTIN01 Ok ; ouverture en
  15 s environ (voile gris pendant la lecture).
- Feuille : étage N08 (2 lignes, TOUR-CHJ-A-N08-VERIF-20261213-0221, page 1 sur 1) ; bloc A à vérifier : 35 sur 68, page 1 sur 5, 4 disparus
  dont 1 d'essai, 31 en défaut, en 5 s. « Imprimer » non essayé (la fenêtre d'impression bloquerait le navigateur).

## Second collage (02 h 35 à 02 h 55) : coupe refaite
- Cause des cases mal placées (table A) : Studio plafonne WrapCount à 10 (déjà relevé, ENV/CODE/REVUE_P2.md l.208) ; la coupe en avait 23.
  Coupe refaite comme Scr_Coupe des Locaux : galerie horizontale des blocs, galerie des niveaux imbriquée ; une image cliquable par case
  (IncBoite à 10 paramètres). Lignes d'état de Scr_Pole et Scr_Site en une seule étiquette ; tuile HDN « aucun local ».
- Recollés : App.Formulas (373ac7848387738b), Scr_IncCoupe (c9fde3446a561984), Scr_Pole (3ea521aca22b2891), Scr_Site (6d67db8bcc6bb4c6).
- Vérificateur : **0 erreur**, 2 avertissements (délégation, tournée). **Enregistré à 02 h 50:44.** Pas de publication.
- Aperçu : pôle (lignes « État inconnu · aucune fiche lue » propres), coupe de CHJ juste (63 cases à leur place : A/N08 « ?1 * »,
  A/S-3 « ?2 », EBT/N00 « ?4 », EC/N00 « ?9 », EBT/S-3 V…), A/S-3 choisi en gras sur l'axe, panneau 2 + 13 + 4 = 19, 15 à vérifier,
  « 19 fiches, dans 7 locaux. Locaux existants à l'étage : 33 ».
- Reste : « 150 en défaut » coupé dans la tuile de l'accueil (B) ; impression non essayée ; thème clair non essayé en aperçu.

## Audit et corrections (13/12, 07 h 03 à 07 h 58), demande d'Anand : « analyse ce que tu as fais et corrige »
- Audit indépendant du code (`AUDIT_INC1.md`) : rien de cassé hors incendie (Scr_Pole 13 formules, Scr_Site 16, rail 56, App.Formulas).
- Aperçu avant correction (Studio, Chrome d'Anand) : Locaux et Environnement juste de la garde à la coupe, rail vers l'accueil incendie,
  thème clair, coupe et filtre « Expirés », étage, fiche, filtre « Tous les locaux ». Défauts vus :
  1. garde « Sécurité incendie » -> choix du pôle (pas les 4 icônes animées demandées), après 20 s d'écran gris ;
  2. « 150 en défa… » (accueil) ; « n'écrit ri… » (bande des écrans de la table B : image SVG de 230 px) ;
  3. titre « Sécurité incendie » du volet droit de Scr_Pole mangé par la bande ;
  4. « non renseig… » dans la colonne Degré RF de l'étage ;
  5. pastille d'état de la fiche hors du volet : Studio avait figé `ine_imgPanB.X` à 1329 (formule `ine_lblPanT.X + Width + 8` remplacée
     par une constante dans Studio, cause inconnue ; les filtres de l'étage avaient gardé la leur).
  Plus, de l'audit : « toutes Ok ou aucune fiche » (tournée), « Aller à » vers un étage gardait le filtre de la coupe, `Value` sans "en-US".
- Corrigé à la source (inc_a.py : garde(), volet de Scr_Pole, Aller à ; inc_b.py : bande comme la table A, marges droites 0, fiche, RF,
  portées) ; chaîne `t25_assemble.py` (garde branchée) : barrière OK, verif_studio OK, 7 essais OK ; commit bf8e171.
- Recollés (empreintes vérifiées) : Scr_IncEtage 22c0abb4899f9773, Scr_IncAccueil 909719b964342cd4, Scr_IncTournee 3ff4b95f3da6135a,
  Scr_Pole 6bbaea30a6e97bca, Scr_Site fedbf894245f7df4, Scr_IncCoupe 1cdde94877adaa49. Scr_Garde (écran de démarrage, non recollé) par
  « Remplacer » : 2 fins de chargement (gar_tmrMin, gar_lblReessayer) et le seul bouton gar_btnM_incendie (4 autres boutons décochés).
  `ine_imgPanB.X` vérifié dans Studio après collage : formule gardée.
- Vérificateur : 2 avertissements de formule (inchangés), Accessibilité 0, Performances 13 = 10 « trop de contrôles » sur des écrans
  d'avant (Scr_Etage, Scr_Coupe, Scr_Projets, Scr_Historique, Scr_ProjParam, Scr_ProjFile, Scr_ProjAtlas, Scr_ProjPlanning, Scr_LocauxTB,
  Scr_EnvCoupe) + 3 « collection initialisée mais jamais mise à jour » dans App.IncCoupe (colIncBlocs, colIncNiv, colIncCases) : laissé
  (passer en formules nommées = refaire la coupe ; à décider).
- Aperçu après correction : garde -> accueil incendie (4 icônes) en moins de 10 s ; « 150 en défaut » et « n'écrit rien » entiers ; volet
  du pôle lisible ; « non renseigné » entier ; pastille « × expiré » à côté d'EXTIN02 ; barre de la tournée ; Locaux garde -> coupe juste.
- **Enregistré à 07 h 50:56.** Pas de publication. Non essayés : « Imprimer », « Consulter dans SharePoint ».

## Lenteur de l'accueil et vignette cliquable (13/12, demande d'Anand à 08 h 07 ; collé à 19 h 17)
- Demande : chargement des extincteurs trop long à l'ouverture de « Sécurité incendie » ; vignette Extincteurs cliquable partout.
- Cause relevée dans le code : IncCharger relisait les 402 BU (déjà lues par la garde dans colBU) avant les 296 fiches, sous le voile
  plein écran « merci de patienter » qui masquait aussi les 4 icônes.
- Changé (commit d376310) : BU prises dans colBU (relues seulement si colBU est vide) ; accueil sans voile, la vignette dit « lecture en
  cours » ; durées dans gIncMs et trace « MIHA mesure : lecture des extincteurs » ; ina_btnCta0 couvre toute la vignette (310 × 404).
- Collé dans Studio (session rouverte après redémarrage, connexion faite par Anand) : App.Formulas.fr d430e133f3209753,
  Scr_IncAccueil dd3d10273f1c0e5f. Vérificateur : 2 avertissements (inchangés), Performances 13. **Enregistré à 19 h 17:12**, non publié.
- Mesures en aperçu, garde -> « Sécurité incendie », lecture à froid (dernière lecture de plus de 10 min) :
  - avant (version de 07 h 50, premier aperçu après ouverture de Studio, donc chauffe de Studio comprise) : écran gris, onglet bloqué,
    accueil rempli vers 20 s ;
  - après : accueil et icônes visibles à 1,7 s, chiffres à 3,1 s ; gIncMs = BU 75 ms, Lecture 1 116 ms, Calcul 317 ms, 296 lignes.
  - totaux de la nuit toujours lus via colBU (CHJ : 67 locaux RF sur 2 étages, comme avant).
- Clic sur l'image de l'extincteur (hors du lien « Choisir un pôle ») : ouvre le choix du pôle.

## INC-2 : modifier et ajouter un extincteur (13/12, accord d'Anand à 21 h 32 : « change les listes et ensuite code l'appli »)
- Source ajoutée dans Studio : « Helora - Accès applis » (connexion SharePoint existante, site masterplan).
- Collé : App.Formulas.fr 277d25232a5a96ee (IncCodePropose, IncCodeOk, IncDateOk) ; Scr_IncFiche (nouvel écran, préfixe ifi)
  70e360c332a65f57 (commit aa6fac6) ; Scr_IncEtage b4b69ddf01ce85b6 ; Scr_IncAccueil 19cb2b373fec8b9a.
- Scr_Pole, Scr_Site, Scr_IncCoupe : bandeau « Lecture seule : MIHA consulte, n'écrit rien » remplacé par Rechercher > Remplacer
  (4 occurrences : pol_lblIncLecture, pol_lblLecture, sit_lblLecture, icp_lblLecture) par
  If(gIncEcrit; "Compte désigné : modification et ajout"; "Lecture seule : modification réservée") & "" ; même texte que le dépôt,
  écrit autrement (le dépôt a "" & If(...)) : sans effet, repris au prochain collage de ces écrans. Scr_IncTournee non recollé
  (seul changement : en-tête imprimé sans « · lecture seule »).
- Vérificateur : Formules 2 avertissements (inchangés, Scr_IncTournee), 0 erreur.
- Aperçu (sans écriture) : CHJ/A/N08 ; bandeau « Compte désigné : modification et ajout » ; local 009 : « Ajouter un extincteur » ;
  EXTIN02 : « Modifier la fiche » ; saisie Ok, Expiré Non, contrôle 31/02/2026 -> « À corriger : Dernier contrôle : jj/mm/aaaa, date
  réelle », bouton « 1 point à corriger » ; 12/12/2026 -> « Relire · 3 changements » ; relecture figée, Avant/Après ; « Revenir à la
  saisie », « Annuler » -> étage, rien écrit. Ajout : code proposé CHJ/A/08/09/EXTIN04 (numéro suivant du local 009), type et statut
  à choisir, champs écrits vides listés.
  Corrigé après l'aperçu (commit aa6fac6) : vide et chaîne vide comptés comme un changement (6 au lieu de 3) ; liste des locaux
  sur 001 à l'ajout ; « Reprendre le code proposé » montré sans changement de local ; bande « lue le » -> « dernière modification le ».
- **Enregistré à 22 h 42:42**, non publié. **Aucune écriture dans Helora - Extincteurs** : « Écrire » et « Ajouter » non essayés
  (essais soumis à l'accord d'Anand, décision 14).

## INC-2, essais d'écriture (14/12, 05 h 34 à 05 h 41, accord d'Anand)
- Corrigé avant les essais (commit e5ed6c2) : une date déjà en place et non conforme (« 123 », « 2028 », « 1950 » sur EXTIN03)
  bloquait toute modification de la fiche ; seule une date changée est maintenant contrôlée. Scr_IncFiche b2f8a247c5dd0b4a collé,
  **enregistré 05 h 34:52**, non publié.
- Conflit : fiche changée hors MIHA pendant la relecture -> « Rien n'a été écrit… le 14/12/2026 à 05 h 37 par RECKEM Anand »,
  colonne Avant relue, saisie gardée. OK.
- Modification : 1 changement écrit, retour à l'étage sans relire HEL-ISE (locaux lus à 05 h 36 inchangé), message
  « … modifiée dans MIHA : 1 changement… », fiche à jour dans le volet. Remise à l'identique par MIHA. OK.
- Ajout : code proposé CHJ/A/08/09/EXTIN04, relecture figée, « Ajouter CHJ/A/08/09/EXTIN04 », retour au local avec « 4 fiches »,
  message « … ajoutée dans MIHA… ». OK. Fiche effacée ensuite (corbeille).
- À reprendre : le message de réussite (gMsg) reste affiché en haut à droite quand on rouvre la fiche ; le vider à l'ouverture.

## Vérificateur (14/12, demande d'Anand à 05 h 49 : « le vérificateur d'application me donne des erreurs, corrige les »)
- Avant : Formules 2 (Scr_IncTournee.OnVisible : « StartsWith ne peut pas être délégué si un nom de champ apparaît comme deuxième
  argument » + avertissement de délégation), Performances 13 (3 « collection initialisée mais jamais mise à jour » dans App, IncCoupe ;
  10 « trop de contrôles sur un écran » : Scr_Etage, Scr_Coupe, Scr_Projets, Scr_Historique, Scr_ProjParam, Scr_ProjFile, Scr_ProjAtlas,
  Scr_ProjPlanning et deux autres, écrans des lots Locaux et Projets).
- Délégation : ce n'était pas qu'un avertissement, la lecture ne portait que sur les 2 000 premières lignes de HEL-ISE. Un With() ne
  suffit pas (essayé, commit 7193b46). Fait (0130198) : lecture par égalité sur Title, un local portant une fiche à la fois
  (Title = BU/nnn ; relevé : 228 sur 233 trouvés, les 5 autres absents de HEL-ISE). Lire tout le bloc d'un coup n'est pas possible :
  bloc A = 2 401 locaux, au-delà de la limite de lignes.
- Collections de la coupe : colIncNiv, colIncCases, colIncBlocs -> variables de table gIncNiv, gIncCases, gIncBlocsT.
- Message de réussite vidé à l'ouverture de la fiche (Set(gMsg, "")).
- Collé : App.Formulas.fr 59c9f842455ebd5c, Scr_IncCoupe be50943dc7cf2fff, Scr_IncTournee 6a3f5489cd7a95af, Scr_IncEtage
  17bc8c4c5b3561a9 (les remplacements Studio du 13/12 sur Scr_IncCoupe sont repris par le collage).
- Après : Formules 0, Performances 10 (les seuls « trop de contrôles », écrans hors incendie). **Enregistré 06 h 25:22**, non publié.
- Aperçu : étage CHJ/A/N08 ; tournée « bloc A, toutes · 68 » : noms des locaux présents (009 couloir, 034 couloir D, 086 gaine
  technique (local « Existe = Non »)…), 8 pages ; coupe de CHJ : 296 fiches, compteurs et cases comme avant.

## 14/12/2026, 08 h 30 - 08 h 50 : contrôle « tout est bon »

- Vérificateur après reprise : Formules 0, Performances 10 (seulement « Trop de contrôles », laissés tels quels).
- Aperçu, sans écriture : accueil (296 fiches, 22 disparus, 150 en défaut, 124 Ok), pôle hospitalier, coupe CHJ, étage A/N08, fiche EXTIN02, « Modifier la fiche » (0 changement) puis « Annuler ».
- Corrigé 1 (3217d49) : le texte du menu Sécurité incendie était coupé (« lot suivant ») ; raccourci en « Extincteurs, modification réservée. … ». App.Formulas recollé (empreinte 5c70a86c…).
- Corrigé 2 (c63a8df) : « Annuler » et les autres retours de la fiche relisaient les locaux dans HEL-ISE (environ 30 s). Ils posent désormais gIncRetour comme après un enregistrement. Scr_IncFiche recollé (empreinte acf4abec…) ; contrôle : l'heure de lecture des locaux ne bouge plus au retour.
- Enregistré automatiquement par Studio, non publié.

## 14/12/2026, 15 h 30 - 16 h 25 : lot HYD-1 (couche Hydrants) collé dans Studio
- Source ajoutée : « Helora - Hydrants » (site masterplan).
- Collés (commit 343e91c) : App.Formulas (901d4ddc…), Scr_HydAbords (nouveau), Scr_HydFiche (nouveau, 60f9b9fc…), Scr_IncEtage, Scr_IncCoupe,
  Scr_IncAccueil, Scr_IncFiche, Scr_Pole, Scr_Site.
- Erreur corrigée en route : la colonne choix « Statut » a le nom interne StatutH ; l'ancienne colonne texte garde le nom interne Statut,
  que Power Apps choisissait (4 erreurs « . » et Trim dans App.Formulas). Lu et écrit désormais par StatutH.
- Vérificateur : Formules 0, Performances 10 (« Trop de contrôles » seulement, inchangé).
- Aperçu, sans écriture : accueil (tuile Hydrants : 2 fiches à CHJ, 1 en défaut, 1 Ok, toutes d'essai) ; Hydrants -> pôles -> pôle hospitalier ->
  coupe de CHJ (case D/N01 en défaut, fiches d'essai nommées) -> étage D/N01 (2 locaux, tournée cachée) -> fiche HYD01 -> « Modifier la fiche »
  (statut à choisir signalé) -> Annuler ; abords de CHJ (aucune fiche, état inconnu) -> « Ajouter un hydrant extérieur » (code CHJ/EXT/HYD01) -> Annuler ;
  retour à l'accueil, tuile Extincteurs : 296 fiches relues, couche extincteurs intacte.
- Défauts d'affichage relevés, à reprendre : lien « Abords » de la coupe coupé en largeur ; lignes Dates et Commentaire du volet de fiche trop longues.
- Enregistré par Studio, non publié.
