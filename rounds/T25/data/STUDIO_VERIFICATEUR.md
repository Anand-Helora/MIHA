# Vérificateur d'application de Studio — relevé du 10/12/2026 ~10 h 30 (appli MIHA, après « Revérifier tout »)

Relevé à l'écran par le coordinateur (Claude in Chrome). Les listes ne sont pas toutes recopiées : le panneau ne donne
qu'un nom de contrôle par ligne. Ce qui n'est pas noté ici est à retrouver par analyse statique du code (`rounds/T25/app/`).

## Formules : 65 avertissements, 0 erreur
Répartition relevée (10 h 50) : Scr_Relire 12 (rel_btnEcrire.OnSelect…), Scr_Utilisation 12 (uti_btnGo.OnSelect ×12),
Scr_Etage 24 (Scr_Etage.OnVisible : « Une partie de cette formule ne peut pas être évaluée à distance » + « Avertissement relatif
à la délégation », par paires), Scr_ProjParam 2 (prm_btnEnregistrer.OnSelect), App 5 (App.Formulas : 1 « Avertissement : Ce
prédicat est une valeur littérale et ne fait pas référence à la table d'entrée » + 4 délégation), Scr_ProjMaj 4
(pmj_btnRejouer.OnSelect « Avertissement de délégation… », pmj_btnEnregistrer.OnSelect ×2…), Scr_Projets 6 (Scr_Projets.OnVisible,
prj_btnLiLigne.OnSelect, prj_btnVuPrec.OnSelect…). Total 65, stable depuis T23.

## Runtime (exécution)
Pas de nombre affiché. Erreurs d'exécution captées par App.OnError dans la collection `colErreurs` : 33 lignes au
10/12 09 h 21 (« aucune erreur nouvelle » d'après le journal ; contenu non relevé à ce stade).
App.OnError n'est PAS dans le dépôt : posé à la main dans Studio (à relever). App.StartScreen = Scr_Garde.

## Accessibilité : 4 597 (erreurs 4 581, conseils 16)
- Étiquette accessible manquante : 1 037 (ex. gar_imgGarde — AccessibleLabel = "" —, gar_rectBarreFond, gar_rectBarre,
  eta_rectEntete, eta_dlgVoileFond, eta_fondTheme, eta_imgMetier, eta_imgSigle, eta_rectMarqueSep, eta_imgLoupe, eta_imgTheme…)
- Taquet de tabulation manquant : 2 340. Texte de Studio : « Définissez TabIndex sur une valeur nulle ou positive pour
  vous assurer que les éléments interactifs ont un taquet de tabulation. » Signalé aussi sur des contrôles non
  interactifs : gar_lblTitre (Label, TabIndex non posé = -1 par défaut, constaté dans Studio), gar_imgGarde,
  gar_rectBarreFond… ; et sur un vrai contrôle interactif : gar_btnCharger (Label avec OnSelect, TabIndex non posé).
- Le focus n'est pas visible : 1 204 (gar_btnCharger, gar_lblTitre, gar_lblEtat, gar_lblErreur, gar_lblReessayer,
  gar_lblSignature, eta_lblApp, eta_lblFil0…).
- Conseils : « Vérifier l'ordre des éléments de l'écran » : 16 (pmj_btnEnregistrer, pmj_btnAnnuler, pmj_btnRejouer,
  pmj_txtMotif, pmj_txtFin, pmj_txtDebut…).

## Performances : 98 avertissements
- Variable non utilisée : 8 (toutes sur « App » ; exemple relevé : App.gProjJustifPartiel).
- Fichiers multimédias inutilisés : 22 (médias hérités de la V2).
- « Les lignes récupérées à partir de la … » (libellé coupé ; probablement la limite de lignes non délégables) : 24
  (gar_btnCharger, gar_lblReessayer, Scr_Garde (plusieurs fois), loc_btnVoir, loc_btnExtra, Scr_Local, inf_btnVoir,
  Scr_Influences, ele_lblVoisin et Scr_Elements (plusieurs fois)…).
- La collection est initialisée mais jamais utilisée : 7 (App ×3, eta_btnUtil, loc_btnAction, …).
- Trop de contrôles sur un écran : 9.
- Utilisez AllItemsCount au lieu de CountRows (libellé coupé) : 16.
- Un groupe de 6 dont le titre n'a pas pu être relu (uti_btnGo, inf_lblNormales, rel_btnEcrire, Scr_Bordereau,
  pmj_btnEnregistrer, pmj_btnRejouer).
- Entrée de texte inefficace : 6 (pmj_txtFin, pmj_txtDebut, pmj_txtFacture, pmj_txtEngage, pmj_txtEstim, pmj_txtBudget).

## Source de données : 25 avertissements
- Sources de données inutilisées : 18 — Utilisateursd'Office365, Office365Outlook, GroupesOffice365, Interne, Helora_BU,
  T_Import_PwApps, Remarques Entretien, HEL-BioTech, HEL-ISE3, TETRIS, Helora - Disciplines et Techniques,
  Helora - Phases, Helora - Types de documents, Helora - Document Management System, Helora - Documents Indice
  Management, Helora - Extincteurs, ATLAS, BIM-Entretien_1.
- Flux inutilisés : 7 — Send2sharepoint, testNorah, essai, arez, EssaieFME, Récupérationpdf, HeloraDownloadFile.
(Retirer une source ou un flux de l'appli ne touche pas SharePoint ni les flux eux-mêmes ; c'est réversible en les rajoutant.)

## Propriétés de l'objet App relevées dans Studio (10/12 ~10 h 45)
- App.StartScreen = `Scr_Garde`.
- App.OnStart = `// MIHA : l'initialisation et le chargement des listes se font dans Scr_Garde.OnVisible.` (commentaire seul).
- App.OnError (posé à la main, absent du dépôt) :
  `If(CountRows(colErreurs) < 50; Collect(colErreurs; {Quand: Now(); Ecran: App.ActiveScreen.Name; Source: FirstError.Source;
  Propriete: FirstError.Observed; Message: FirstError.Message}));; Notify("Erreur : " & FirstError.Message; NotificationType.Error)`
- Autres propriétés en gras (non par défaut) : Formulas. BackEnabled, ConfirmExit, MinScreenHeight/Width, SizeBreakpoints,
  Theme, OnMessage : par défaut.

## Contenu de colErreurs (33 lignes, session Studio en cours, relevé 10 h 45)
- ~21 lignes à 03:25, écran Scr_ProjMaj, source App.Formulas : « Le premier argument pour la fonction Char doit être entre
  1 et 255 » (pmj_txtBudget.BorderColor, pmj_lblRes.Text, pmj_lblManque.Text/.Color, pmj_fondEnregistrer.Fill,
  pmj_lblEnregistrer.Color, pmj_btnEnregistrer.DisplayMode, pmj_txtEstim.BorderColor…). Corrigé à 03 h 25 (Char(8239) -> UniChar).
- 12 lignes de 07:19 à 07:50 : « Opération non valide : division par zéro » sur ltb_rectRisqBC.Width, ltb_rectCorB.Width,
  ltb_rectServCote.Width, ltb_rectServA2.X (écran actif noté Scr_FicheInfl ou Scr_LocauxTB : l'éditeur évalue tous les écrans).
  Code actuel (rounds/T25/app/screens/Scr_LocauxTB.yaml) : ces quatre formules sont gardées par Max(…, 1) (correctif de ~07 h 50).
- Aucune ligne après 07:50 : pas d'erreur d'exécution nouvelle depuis. À confirmer par un parcours complet en aperçu.

## Relevé final du 10/12/2026 ~14 h 40 (appli T25 collée)
- Formules 0, Runtime 0, Accessibilité 0, Source de données 0.
- Performances 23 avertissements : collection initialisée mais jamais mise à jour 6 (App.FilCharger, App.LocJournalCharger x2,
  eta_btnUtil, rel_btnEcrire, Scr_Bordereau) ; trop de contrôles sur un écran 9 ; modifier une collection ou une source dans
  ForAll 8 (loc_lblRejouer, uti_btnGo, inf_lblRejouer, inf_lblNormales, rel_btnEcrire, Scr_Bordereau, pmj_btnRejouer,
  pmj_btnEnregistrer).
- Leçon : après un collage, Studio garde des avertissements périmés (délégation d'un appel d'UDF, étiquette « manquante ») ;
  Revérifier ne suffit pas, il faut réévaluer la formule (taper un espace puis l'effacer dans la barre de formule : toutes les
  formules de l'écran sont reliées à nouveau pour la délégation, une seule pour l'étiquette).

## Relevé final du 10/12/2026 ~17 h 25 (écarts aec59c5 appliqués)
- Formules 0, Runtime 0, Accessibilité 0, Source de données 0.
- Performances 15 avertissements : trop de contrôles sur un écran 9 (Etage, Coupe, Projets, Historique, ProjParam, ProjFile,
  ProjAtlas, ProjPlanning, LocauxTB) ; modifier une collection ou une source dans ForAll 6 (écritures SharePoint ligne par
  ligne, gardées : le Patch groupé ne dit pas quelles lignes ont échoué).
- Les 6 « collection jamais mise à jour » et les 2 ForAll sur collection (bordereau, valeurs normales) ont disparu.
- Méthode retenue pour les petits écarts : Rechercher › Remplacer (cocher seulement les lignes voulues ; l'état des cases
  est parfois inversé après un clic, toujours relire avant « Remplacer ») plutôt qu'un recollage d'écran (5 à 20 min).

## Relevé du 11/12/2026 ~11 h 55 (T26, écritures groupées collées)
- Formules 0, Runtime 0, Accessibilité 0, Source de données 0.
- Performances 9 : trop de contrôles sur un écran (laissés par décision d'Anand le 11/12). Plus aucun « modifier une collection ou
  une source dans ForAll ».
- Règle « trop de contrôles » (mesurée le 11/12, exacte sur les 9 écrans) : complexité = somme des poids, 1 par contrôle, 6 par
  galerie, multipliés par 5 à chaque niveau de galerie englobante ; seuil 300 (signalé au-delà) ; une instance de composant compte 1.
- Leçons : après Ungroup, Studio n'accepte plus les noms affichés d'une liste (« Mise à jour », « Champ modifié ») ; First(table locale)
  dans le prédicat d'un Filter sur une liste donne un avertissement de délégation (valeur à lire d'abord dans un With) ; une collection
  seulement remplie par ClearCollect est signalée « jamais mise à jour » (variable de table à la place).
