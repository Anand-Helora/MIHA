# Changements SharePoint faits pendant T12 (site masterplan)

| Heure | Changement | Détail | Retour arrière |
|---|---|---|---|
| 8 déc. 2026, 22 h 05 | Création de la liste « MIHA - Journal des locaux » | ID 3cf32711-ffc5-48f0-b0ae-526e99351234, URL /sites/masterplan/Lists/MIHA  Journal des locaux ; modèle Liste personnalisée ; description posée | Supprimer la liste (rien d'autre ne s'y réfère) |
| 22 h 05 | Colonnes de la liste | LocalID (nombre, 0 décimale, indexée), Site (texte 20), Champ (texte 120), Avant, Apres, Motif (texte multiligne brut), Origine (texte 60), Demande (texte 40), Lot (texte 60) | idem |
| 22 h 05 | Index sur Titre (code du local) | lecture déléguée de l'historique d'un local au-delà de 5 000 lignes | idem |
| 22 h 05 | Historique des versions activé (50 versions) | toute réécriture d'une ligne du journal reste tracée | idem |
| 22 h 06 | Vue par défaut | ajout des colonnes Créé et Créé par | idem |
| — | Droits | hérités du site (aucun changement de sécurité) | — |

## Écritures de test (uniquement sur les locaux de test CHJ/A/N00/001 et 002), toutes remises à l'état d'origine

| Heure | Liste | Élément | Écriture | État final |
|---|---|---|---|---|
| 22 h 37 | HEL-ISE | ID 171, CHJ/A/N00/001 | Département : vide → « TEST MIHA » (fiche du local, mode Modifier) | remis à vide à 22 h 38 |
| 22 h 37 | MIHA - Journal des locaux | ID 1 | ligne du changement ci-dessus (Origine « Modification ») | conservée : c'est la trace |
| 22 h 38 | HEL-ISE | ID 171 | Département : « TEST MIHA » → vide (restauration) | vide, comme avant le test |
| 22 h 38 | MIHA - Journal des locaux | ID 2 | ligne de la restauration | conservée |
| 22 h 40 | Heloise - Room Change Request | ID 60 (M0060) | demande créée par « Changer l'utilisation » | conservée, comme les demandes de test V2 0002 à 0011 sur ces locaux |
| 22 h 40 | Heloise - Room Change Request Details | ID 57 (M0060-CHJ/A/N00/002) | détail de la demande | conservé |
| 22 h 40 | HEL-ISE | ID 172, CHJ/A/N00/002 | Service : « TEST » → « TEST MIHA » | remis à « TEST » à 22 h 41 |
| 22 h 40 | MIHA - Journal des locaux | ID 3 | ligne du changement (Origine « Changement d'utilisation », Demande M0060) | conservée |
| 22 h 41 | Heloise - Room Change Request | ID 61 (M0061) | demande de restauration | conservée |
| 22 h 41 | Heloise - Room Change Request Details | ID 58 (M0061-CHJ/A/N00/002) | détail | conservé |
| 22 h 41 | HEL-ISE | ID 172 | Service : « TEST MIHA » → « TEST » | « TEST », comme avant le test |
| 22 h 41 | MIHA - Journal des locaux | ID 4 | ligne de la restauration (Demande M0061) | conservée |

Vérification par l'API REST à 22 h 42 : 001 a Département vide, 002 a Service « TEST ».

Second essai, après correction de l'effacement d'une valeur (la fiche gardait l'ancienne valeur affichée) :

| Heure | Liste | Élément | Écriture | État final |
|---|---|---|---|---|
| 23 h 10 | HEL-ISE | ID 171, CHJ/A/N00/001 | Département : vide → « TEST MIHA » | remis à vide à 23 h 11 |
| 23 h 10 | MIHA - Journal des locaux | ID 5 | ligne du changement (motif « Correction d'une erreur », précision « Test technique MIHA, restauré ensuite ») | conservée |
| 23 h 11 | HEL-ISE | ID 171 | Département : « TEST MIHA » → vide ; la fiche affiche de nouveau « à compléter » | vide, comme avant le test |
| 23 h 11 | MIHA - Journal des locaux | ID 6 | ligne de la restauration | conservée |

Vérification par l'API REST à 23 h 13 : aucun champ de l'élément 171 ne contient « MIHA ».
Pour effacer toute trace des tests : supprimer les éléments 60 et 61 de la demande Heloise, 57 et 58 des détails, 1 à 6 du journal.

## T13 — tests en aperçu (09/12/2026)
- 07:35 · HEL-ISE CHJ/A/N00/001 · Personnes 3 → 4 (test fiche T13, motif « Correction d'une erreur ») ; ligne journal MIHA créée.
- ~07:37 · HEL-ISE CHJ/A/N00/001 · Personnes 4 → 3 (restauration) ; ligne journal MIHA créée. Valeur d'origine rétablie.
- ~07:39 · influences CHJ/A/N00/001 · AA : AA4 Tempéré → AA5 Chaud (test écran Influences) ; ligne journal MIHA créée.
- ~07:41 · influences CHJ/A/N00/001 · AA : AA5 → AA4 Tempéré (restauration) ; ligne journal MIHA créée. Valeur d'origine rétablie.

## T15 — historique fictif de CHJ/A/N00/001 (9/12/2026, 14 h 30), à effacer après le test d'Anand
Écrit par REST (création puis ValidateUpdateListItem pour dater « Créé » et « Modifié » dans le passé). Auteur : Anand.
- MIHA - Journal des locaux : éléments 13 à 24 (12 lignes, mars 2023 à mars 2026).
- Heloise - Room Change Request : éléments 62 (« 0101 ») et 63 (« 0102 »).
- Heloise - Room Change Request Details : éléments 59 (0101) et 60 (0102).
Pour effacer : supprimer ces 16 éléments. Source : rounds/T15/A/historique_001.json.

## T16 (9 décembre 2026, 16 h 50) : colonne Projet du journal (accord d'Anand, 16 h 45)
| Heure | Changement | Détail | Retour arrière |
|---|---|---|---|
| 16 h 50 | Colonne « Projet » ajoutée à « MIHA - Journal des locaux » | Recherche (lookup) vers « Liste des projets » (ID 48bd01e4-f0bb-4303-9608-c56fe1627457), champ affiché Title (n° 000001…), même cible que HEL-ISE.Project_Info ; nom interne Projet, ID e2d21791-6a06-4222-8afc-f0afe154a7b8 ; ajoutée à la vue par défaut | Supprimer la colonne (aucune autre liste n'y renvoie) |
| 16 h 51 | Projet = 000001 (ID 1) sur les éléments 13 à 24 (historique fictif de CHJ/A/N00/001) | données de test, à effacer avec ces éléments | supprimés avec les éléments 13 à 24 |
Les éléments 1 à 12 (anciens tests) n'ont pas de projet : la colonne n'existait pas.

## Test T16 de l'écriture du projet (9 décembre 2026, 18 h 03 - 18 h 04), local de test CHJ/A/N00/001 (HEL-ISE ID 171)
- 18:03 · Personnes 3 -> 4 via la fiche (Relire, motif « Correction d'une erreur ») ; journal élément 25, Projet = 000001 (ID 1).
- 18:04 · Personnes 4 -> 3 (restauration) ; journal élément 26, Projet = 000001. Valeur d'origine rétablie (vérifiée dans la fiche).
- Lignes 25 et 26 à effacer avec les éléments fictifs 13 à 24.
- 18:26 · (appli publiée) Personnes 3 -> 4, puis 18:28 · 4 -> 3 (restauration) ; journal éléments 27 et 28, avec projet. Valeur d'origine rétablie.
- Lignes 25 à 28 à effacer avec les éléments fictifs 13 à 24.

## Nettoyage des tests (9 décembre 2026, 18 h 32, demande d'Anand)
Envoyés à la corbeille du site (récupérables 93 jours, onglet Corbeille du site masterplan) :
- « MIHA - Journal des locaux » : éléments 1 à 28 (tous des tests sur CHJ/A/N00/001 et 002) ; la liste est vide.
- « Heloise - Room Change Request » : 60 (M0060), 61 (M0061) [tests T12], 62 (0101), 63 (0102) [historique fictif].
- « Heloise - Room Change Request Details » : 57, 58 [tests T12], 59, 60 [historique fictif].
Conservés : demandes 58 (0023) et 59 (0024) du 8/12 et détails 55, 56 et antérieurs, qui ne viennent pas de nos tests.
Valeurs des locaux de test (HEL-ISE 001 et 002, influences) : déjà rétablies après chaque test (voir plus haut).
Gardé : la colonne Projet du journal (elle sert à l'appli).

## Module Projets : listes et colonnes créées (9 décembre 2026, 20 h 25 - 20 h 30, accord d'Anand 19 h 29 et 20 h 03)
Schéma : `rounds/T18/C/SCHEMA_SHAREPOINT.md`. Créé par l'API REST du site masterplan. Droits : **hérités du site** (les
groupes « MIHA Projets - Utilisateurs / Suivi budgétaire / Administrateurs », le niveau « MIHA - Déposer » et le compte de
service ne sont PAS créés : à faire avec Anand et l'administrateur du tenant).
- « Journal des modifications des projets » : colonnes ajoutées **Nature** (Choix : Contrôle budgétaire, Révision de
  montant, Correction d'encodage, Changement de phase, Dates du projet, Autre ; indexée) et **Lot** (Texte 19, affichée
  « Mise à jour », indexée). Ajoutées à la vue par défaut. Les 2 lignes fictives restent vides.
- Nouvelle liste **« MIHA - Paramètres »** (versions activées) : Title affiché « Clé » (unique, indexé), Valeur,
  ValeurParDefaut (« Valeur par défaut », **non obligatoire** : écart au schéma, pour laisser vides les défauts vides),
  TypeValeur, Unite, Module (indexé), Groupe, Modifiable, Description. 9 lignes : Projets.SeuilEstimation 0.10,
  SeuilEngage 0, FactureSupEngage Oui, Budget0AVerifier Oui (non modifiable), SuiviAncienJours (vide), PlanningHorizonMois 0,
  Justificatif Demandé, LignesFictives Exclues (non modifiable), AdresseMIHA (vide, à renseigner).
- Nouvelle liste **« Journal des exports »** (versions activées, vide) : Statut (indexé, défaut En cours), Etape,
  LienClasseur, LienPDF, NbProjets, SuiviAu, DonneesLuesLe, SeuilEstimation, SeuilEngage, LignesJournal, LignesFictives,
  ControleResultat, VersionModele, Methode, DureeS, Message, LancePar, AuteurEmail (indexé).
- Nouvelle bibliothèque **« Exports MIHA »** (versions activées) : TypeFichier (indexé, défaut Justificatif), Projet
  (recherche « Liste des projets », Title, indexée), MiseAJour (indexée), Nature, DateDocument, **DescriptionDoc**
  (affichée « Description » ; écart au schéma : nom interne distinct pour éviter un conflit dans une bibliothèque),
  ExportId (indexé), SuiviAu, VersionModele, ControleResultat. Dossiers `Exports` et `Justificatifs`.
Retour arrière : supprimer les trois listes nouvelles et les deux colonnes du journal (aucune donnée réelle dedans).
- 9/12 20 h 58 : « MIHA - Paramètres » : 10e ligne **Projets.ClotureRecenteMois** = 12 (mois, Suivi et planning, modifiable), pour les « clôturés depuis peu » du planning (réponse d'Anand 20 h 49).

## Totaux des locaux dans « Helora - Business Units » (9 décembre 2026, 21 h 05 - 21 h 08, accord d'Anand 21 h 06)
- 13 colonnes ajoutées (Nombre, sauf date) : MIHA_NbLocaux (Locaux existants), MIHA_M2 (Surface renseignée (m²), 1 déc.),
  MIHA_NbSurface, MIHA_ChampsRenseignes, MIHA_ChampsApplicables, MIHA_AmianteOui, MIHA_AmianteRenseigne,
  MIHA_DangereuxOui, MIHA_DangereuxRenseigne, MIHA_RXOui, MIHA_RXRenseigne, MIHA_RF, MIHA_CalculeLe (Totaux calculés le).
- Remplies sur les 402 lignes (statut 204 partout) à 2026-12-09T20:08:30Z, depuis HEL-ISE lu en entier (57 419 lignes,
  10 214 Existe = Oui ; lecture seule). Clé : colonne BU de HEL-ISE (field_11) = Title de la BU ; « CHM/ » lu « CON/ »
  (Anand : CHM = Constantinople) — en fait HEL-ISE n'a déjà plus de ligne CHM (3 475 lignes CON, dont 175 ajoutées ce soir).
- Règle de remplissage : T19 A v2 (19 champs + groupe d'extraction / pulsion si coché), **sauf** personnes, lits et
  fauteuils comptés seulement s'ils sont > 0 (les 175 nouveaux locaux CON ont 0 partout : valeur par défaut d'import).
- Vérifié en relisant la liste : sommes par site identiques au calcul ; 2 locaux sans ligne BU non comptés :
  Id 59004 « TEST » (BU « 29 », CHJ/A/N00) et Id 59006 « Compacteur 1 » (BU « CHJ/PKG/S-2 », absente des BU).
- Constat : un filtre `field_7 eq 'Oui'` (Existe?, non indexé) sur HEL-ISE est refusé par SharePoint (seuil de 5 000).
Retour arrière : supprimer les 13 colonnes MIHA_* de la liste BU (aucune autre donnée touchée).
- 9/12 22 h 25 : « MIHA - Paramètres » ligne 7 Projets.Justificatif : Modifiable = Non, description « règle fixe » (Anand 22 h 17 : pas de réglage, juste le spécifié).
- 9/12 23 h 15 : « MIHA - Paramètres » ligne 9 Projets.AdresseMIHA : Valeur = adresse de lecture de l'appli
  (apps.powerapps.com/play/e/default-c05b…/a/8f3705c5-5d9d-4b9c-909c-e1e930d3e29c?tenantId=…), Modifiable = Non,
  description « Fixée par l'administrateur de MIHA ». Retour arrière : vider Valeur, Modifiable = Oui.
- 10/12 01 h 40 : bibliothèque « Exports MIHA », colonne interne `DescriptionDoc` : nom affiché « Description » →
  « Description du justificatif » (deux colonnes s'affichaient « Description » ; Power Apps refusait la référence).
  Retour arrière : renommer l'affichage en « Description ».

## 10/12/2026 03 h 21 — projet de test pour les essais de nuit (T22)
- « Liste des projets » : **création** de l'élément ID 281 — Title « TEST », Description « TEST MIHA – essai de nuit, à
  supprimer », Statut « Faisabilité », Site CHJ (1), Nature de ligne « Projet », Projet Par « MIHA essai de nuit ». Aucun
  montant. Sert aux essais d'encodage des personas (écran Mise à jour) ; sera mis à la corbeille avec ses lignes de journal
  à la fin des essais (entrée de clôture ci-dessous).
- 03 h 30 : essai d'encodage depuis MIHA (aperçu Studio) sur TEST (281) : Budget TVAC 150 000, Estimation revue 1 234,56,
  nature « Révision de montant ». Écrit : « Liste des projets » 281 (2 champs) et « Journal des modifications des projets »
  ID 3 et 4 (ProjetId 281). À mettre à la corbeille en fin d'essais.
- 03 h 33 : second essai d'encodage sur TEST (281) : Dates du projet Début 01/01/2027, Fin 31/12/2026 (fin avant début,
  acceptée à tort : défaut relevé, corrigé au tour T22). Écrit : « Liste des projets » 281 (D_x00e9_but, Fin) et
  « Journal des modifications des projets » ID 5 et 6 (ProjetId 281). À mettre à la corbeille en fin d'essais.
- 06 h 46 : troisième essai après collage T22 (aperçu Studio) sur TEST (281) : Estimation revue 1 234,56 → 2 000,50, nature
  « Révision de montant ». Écrit : « Liste des projets » 281 (EstimationRevueTVAC) et journal ID 7 (ProjetId 281).

## 10/12/2026 06 h 48 — clôture des essais de nuit (T22)
- Mis à la **corbeille** (recycle, récupérable depuis la corbeille du site) : « Journal des modifications des projets »
  ID 3, 4, 5, 6, 7 et « Liste des projets » ID 281 (TEST). Vérifié : plus aucune ligne de journal pour ProjetId 281.
  Retour arrière : restaurer ces 6 éléments depuis la corbeille du site masterplan.

## 10/12/2026 ~08 h 40 — HEL-ISE : vidage de trois champs sur 382 fiches de Constantinople (demande d'Anand)
- Demande d'Anand (10/12, réponses de 08 h 30 et 08 h 33) : origine des valeurs inconnue, « on ne met aucune valeur » ;
  précisé : « Vider dans HEL-ISE ».
- Fiches : ID 59007 à 59388 (382, BU CON/…, Existe = Oui, créées le 09/12/2026 20 h 51 - 21 h 24). Champs vidés :
  Produit Dangereux? (« Non »), RX? (« Non »), Degré de protection incendie (« 30 »). Rien d'autre n'est touché.
- Sauvegarde : docs/sauvegardes/HEL-ISE_CON_382_avant_vidage_2026-12-10.md.
- Retour arrière : remettre « Non », « Non », « 30 » sur les ID 59007 à 59388.
- Effet sur le tableau de bord : les totaux de la liste BU ne changent qu'au calcul de la nuit suivante (flux d'Anand).
- Fait : ID 59007 (essai, relu) puis 59008 à 59388 (validateUpdateListItem, 381 statuts 200, aucune exception).
  Relecture des 382 : aucune des trois valeurs restante ; toujours « Existe = Oui », BU CON/… ; rien d'autre touché.

## 10/12/2026 09 h 48 - 09 h 50 — HEL-ISE : vidage des personnes, lits et fauteuils sur les 382 fiches de Constantinople (demande d'Anand)
- Demande d'Anand (10/12, 09 h 45-09 h 47, questionnaire) : « 0 = non renseigné » ; « tout doit être vide » ; confirmé « oui vide dans Hel-ise ».
- Fiches : ID 59007 à 59388 (382, Title CON/…). Champs vidés : Nombre de personnes? (Nombredepersonnes_x003f_), NbLit, NbFaut
  (0 sur les 382 avant). Rien d'autre n'est touché.
- Sauvegarde : docs/sauvegardes/HEL-ISE_CON_382_avant_vidage2_2026-12-10.md.
- Retour arrière : remettre 0, 0, 0 sur les ID 59007 à 59388.
- Fait : ID 59007 (essai, relu : trois champs vides, Surface, Hauteur sous plafond et Item_ID inchangés), puis 59008 à 59388
  (ValidateUpdateListItem ; l'outil du navigateur a perdu la réponse de la boucle, mais la boucle a terminé dans la page).
- Relecture des 382 par REST : aucune valeur restante sur les trois champs ; les trois champs vidés à 08 h 40 sont toujours vides ;
  Hauteur sous plafond 2,7 sur les 382 ; modifications entre 08:48:30Z et 08:50:01Z (09 h 48 - 09 h 50, heure de Bruxelles).
- Effet sur le tableau de bord : au prochain calcul du flux de nuit.

## 10/12/2026 14 h 42 — Exports MIHA : type du classeur technique (demande d'Anand « corrige tout », 14 h 32)
- Élément : bibliothèque « Exports MIHA », ID 5, « MIHA_Technique_TotauxBU.xlsx » (classeur de l'Office Script du flux de nuit).
- Constat : TypeFichier = « Justificatif » (valeur par défaut de la colonne au dépôt), sans projet ; ce n'est pas un justificatif.
- Fait : TypeFichier « Justificatif » → « Classeur Excel » (ValidateUpdateListItem, ErrorCode 0). Rien d'autre n'est touché ;
  le flux trouve le classeur par son chemin, pas par son type. Modified 2026-12-09T20:30:41Z → 2026-12-10T13:42:01Z.
- Retour arrière : remettre TypeFichier = « Justificatif » sur l'ID 5 (ou restaurer la version précédente, versions activées).

## 10/12/2026 14 h 48 - 14 h 56 — MIHA - Journal des locaux : essais de Patch groupé (accord d'Anand, « oui », 14 h 45)
- But : savoir si un Patch groupé (une seule requête pour plusieurs lignes) dit quelles lignes ont échoué, pour remplacer les
  ForAll + Patch signalés par le vérificateur. Écran d'essai temporaire dans Studio (Scr_EssaiT25, Scr_EssaiT25c, Scr_EssaiT25d),
  liste vide au départ.
- Créées : ID 29, 30, 31 (essai A : titre vide accepté par SharePoint) ; 32, 33 (essai C : la 2e ligne, titre de 300 caractères,
  refusée, les deux autres écrites) ; 34, 35 (essai D : idem, écrites dans le désordre, D3 avant D1).
- Constat : le retour du Patch groupé est une erreur globale (toutes les lignes « en erreur ») alors que les lignes valides sont
  écrites ; on ne peut pas savoir quelles lignes sont passées sans relire la liste.
- Nettoyage : ID 29 à 35 mis à la corbeille du site (recycle, HTTP 200) à 14 h 56 ; liste de nouveau vide. Retour arrière :
  restaurer depuis la corbeille.

## 11/12/2026 11 h 38 — MIHA - Journal des locaux : essai de modification et de suppression groupées (T26)
- Demande d'Anand (11/12 10 h 40) : « répare les erreurs de performances » ; accord pour des écritures d'essai donné le 10/12 à
  14 h 45 (« oui ») pour réécrire les 6 boucles d'écriture. Essai limité à « MIHA - Journal des locaux » (aucune écriture dans HEL-ISE).
- But : vérifier sur SharePoint les deux formes encore jamais essayées : Patch(liste, table de lignes relues, table de changements)
  et Remove(liste, table de lignes). Écran d'essai temporaire Scr_EssaiT26b, lancé une fois en aperçu.
- Prévu : 2 lignes créées (Lot « ESSAI-T26 », Titre ESSAI-T26/1 et /2), modifiées ensemble (Motif), relues, supprimées ensemble.
- Fait à 11 h 42, une fois, en aperçu : « créa : 2 | lues : 2 | maj : 2 ok | relu : ESSAI-T26/1=maj groupée ESSAI-T26/1 ;
  ESSAI-T26/2=maj groupée ESSAI-T26/2 | suppr : ok | reste : 0 ». Les deux formes marchent sur SharePoint ; les deux lignes d'essai
  ont été supprimées par le même essai (Remove de Power Apps) : la liste est revenue à son état d'avant (aucune ligne « ESSAI-T26 »).
- Écran d'essai Scr_EssaiT26b supprimé de l'appli. Retour arrière : rien à faire (seules les deux lignes d'essai ont été écrites,
  puis retirées).

## 11/12/2026 12 h 05 — Essai réel T26 : « Changer l'utilisation » et influences (accord d'Anand, « oui », 11 h 59)
- But : vérifier en réel les écritures groupées de uti_btnGo et de rel_btnEcrire (influences), puis remettre les valeurs d'origine.
  Locaux de test habituels CHJ/A/N00/001 (HEL-ISE ID 171) et CHJ/A/N00/002 (ID 172), en aperçu Studio (appli non publiée).
- État d'origine relevé par l'API REST à 12 h 03 :
  - HEL-ISE 171 : Nom local « test », Service « test », Surface 87,1 ; 172 : Nom local « TEST », Service « TEST », Surface 6,5.
  - MIHA - Index de recherche, CHJ/A/N00 (37 lignes) : ID 63 Service « TEST » N 3, M2 93,6, Lot 1 ; ID 64 Nom « TEST » N 3, M2 93,6, Lot 1.
  - HEL-ISE_Influences_Externes du local 171 : 17 lignes (ID 2 à 18), AA = 4 (ID 2) ; pas de ligne AB.
  - Dernières lignes : Room Change Request ID 64 (0025, hors MIHA) ; Details ID 56 ; MIHA - Journal des locaux vide.
- Prévu : (1) 001 Nom « test » → « test MIHA T26 » et 002 Service « TEST » → « TEST MIHA T26 » dans une même demande, puis
  retour aux valeurs d'origine par une seconde demande ; (2) influences de 001 : AA 4 → 5 et AB (nouvelle), puis AA remis à 4 par
  l'appli et la ligne AB créée par l'essai mise à la corbeille par l'API REST.
- Fait (1), demande M0065 à 12 h 05 (aperçu Studio, « Demande M0065 : 2 locaux modifiés sur 2. ») ; relu par l'API REST :
  HEL-ISE 171 Nom local « test MIHA T26 », 172 Service « TEST MIHA T26 » ; Index : ID 63 et 64 passés à N 2 (M2 87,1 et 6,5),
  ID 6052 (Nom « test MIHA T26 », N 1, 87,1) et 6053 (Service « TEST MIHA T26 », N 1, 6,5) créés ; Room Change Request ID 65
  (M0065) ; Details ID 61 et 62 ; Journal ID 38 (Projet 1) et 39 (Projet 134), Lot 20261211-120519.
- Fait (1, retour), demande M0066 à 12 h 09 - 12 h 11 (« Demande M0066 : 2 locaux modifiés sur 2. », les deux lignes « écrit ») ;
  relu par l'API REST : HEL-ISE 171 « test »/« test », 172 « TEST »/« TEST », Surface inchangée (87,1 et 6,5) ; Index CHJ/A/N00
  revenu à 37 lignes, ID 63 et 64 de nouveau N 3, M2 93,6, ID 6052 et 6053 retirés par l'appli ; Room Change Request ID 66
  (M0066) ; Details ID 63 et 64 (ancien/nouveau nom et service justes) ; Journal ID 40 et 41, Lot 20261211-120936.
  Restent, comme toute demande réelle : les demandes M0065 et M0066, leurs 4 lignes de détail et les 4 lignes du journal (trace).
- Correction du plan (2) : le référentiel RGIE n'a pas de famille AB, et les locaux 171 et 172 ont déjà une ligne pour chacune
  des 17 familles (ID 2 à 18 et 19 à 35). Aucune création possible sur un local de test sans toucher un autre local : l'essai (2)
  porte donc sur deux modifications groupées du local 171 : AA 4 (AA4) → 5 (AA5, ligne ID 2) et AD 9 (AD1) → AD2 (ligne ID 3),
  motif « Correction d'une erreur », précision « Essai technique MIHA (T26)… », puis retour AA4 et AD1 par l'appli.
- Fait (2), 12 h 17 (aperçu Studio, « 2 influences écrites sur 2 · journal écrit. ») ; relu par l'API REST :
  HEL-ISE_Influences_Externes ID 2 (AA) 4 → 5 et ID 3 (AD) 9 → 10, modifiées à la même seconde (11:17:35Z, Patch groupé) ;
  Journal ID 42 et 43 (Origine « Influences externes », Lot 20261211-121735-I171, Projet 1). Aucune ligne créée (34 lignes).
- Fait (2, retour), 12 h 20 (« 2 influences écrites sur 2 · journal écrit. ») ; relu par l'API REST : ID 2 revenu à 4, ID 3
  revenu à 9 (11:20:39Z) ; les 17 lignes du local 171 ont de nouveau exactement leurs valeurs de 12 h 03 ; les 17 lignes du
  local 172 n'ont pas bougé ; toujours 34 lignes. Journal ID 44 et 45, Lot 20261211-122038-I171.
- Bilan : HEL-ISE (171, 172), Index CHJ/A/N00 et influences du local 171 sont revenus à l'état de 12 h 03. Restent, comme trace
  normale de toute écriture : Room Change Request ID 65 et 66 (M0065, M0066), Details ID 61 à 64, Journal ID 38 à 45.
  Retour arrière complet si souhaité : mettre ces lignes à la corbeille (rien d'autre ne les utilise).
- Non essayé en réel : la création d'une ligne d'influence (branche « nouvelle famille »), faute de famille manquante sur les
  locaux de test ; la même forme d'écriture groupée (Patch(liste, ForAll(... Defaults(...)), ...)) a été vérifiée en réel ce
  jour sur l'Index (ID 6052, 6053) et sur le Journal.

## 11/12/2026 15 h 13 — Melina-Type : colonne « Classe réglementaire » (accord d'Anand, 15 h 12 : « tu peux modifier la liste »)
- Avant : Melina-Type sans colonne de classe (12 éléments, ID 1 à 13 sauf 3, modifiés le 05/12).
- Fait : colonne Choix créée, nom interne ClasseReg, titre « Classe réglementaire », choix A / B1 / B2 / Hors AGW 1994,
  non obligatoire, sans valeur par défaut, non ajoutée aux affichages (Options 8 = AddToNoContentType).
- Renseigné seulement ce que dit le texte : ID 7 (DASRI) et ID 8 (cytotoxiques et cytostatiques) = B2 (AGW 30/06/1994,
  art. 1, 6°), 14:13:01Z. Les 10 autres types restent vides (« non classé », table à valider par Anand).
- Retour arrière : supprimer la colonne ClasseReg de Melina-Type (aucune autre donnée touchée).
- Non fait : « type de BU » sur « Helora - Business Units » (liste commune, 402 lignes, une BU = un étage) : en attente.

## 13/12/2026 21 h 35 — Melina-Roles devient « Helora - Accès applis » (accord d'Anand, 21 h 32 : « tu peux y aller, change les listes »)
- Avant : liste ID 91beef32-b0bb-4818-8602-48bedc2ddb09, titre « Melina-Roles », adresse /Lists/HELWasteRoles, description « WAMA · rôles
  des utilisateurs (Title = e-mail en minuscules). Lecture pour tous, modification par les administrateurs. » ; Role obligatoire, défaut
  « User » ; 4 lignes (ID 1 et 2 Anand @helora.be / @jolimont.be BIM Support ; ID 3 et 4 Thibaut Fraiteur Environment Manager ; Sites *).
- Fait : titre « Helora - Accès applis » (adresse inchangée) et nouvelle description ; Role rendu facultatif, sans défaut ; colonnes
  ajoutées : Application (choix multiple Melina / MIHA / Appli mobile maintenance, obligatoire, défaut Melina), Module (texte),
  Droit (choix Consultation / Écriture), ajoutées à l'affichage par défaut ; ID 1 à 4 : Application = Melina ; ID 1 et 2 :
  Application = Melina + MIHA, Module « Extincteurs », Droit « Écriture ».
- Constat : Title est unique (une ligne par adresse) ; d'où Application en choix multiple plutôt qu'une ligne par appli (deux
  ajouts refusés, rien n'a été créé).
- Melina : rôles inchangés. Avant d'ajouter une adresse pour MIHA seulement, Melina doit filtrer sur Application contient « Melina ».
- Retour arrière : titre et description d'avant ; Role obligatoire, défaut User ; supprimer Application, Module, Droit.

## 14/12/2026 05 h 37 à 05 h 41 — essais d'écriture INC-2 dans Helora - Extincteurs (accord d'Anand, 05 h 25 : « oui vas y mais apres efface »)
- Avant : fiche 560 (CHJ/A/08/09/EXTIN03, fiche d'essai) sauvegardée dans docs/sauvegardes/extincteur_560_avant_essai_20261214.json.
- 05 h 37:28 (API REST, hors MIHA) : 560, Commentaire réécrit à l'identique pour faire changer « Modifié » -> MIHA a refusé
  l'écriture suivante (« Rien n'a été écrit : la fiche a été modifiée dans la liste pendant votre saisie… »).
- 05 h 37:56 (MIHA) : 560, Commentaire « test de commentaires - essai MIHA 14/12 » ; relu : seul le commentaire a changé,
  dates « 123 », « 2028 », « 1950 », photo et autres colonnes intactes.
- 05 h 39:06 (MIHA) : 560, Commentaire remis à « test de commentaires ». Toutes les valeurs relues = sauvegarde (seuls Modifié
  et Modifié par changent ; trois versions de plus dans l'historique).
- 05 h 40:01 (MIHA) : ajout ID 819 CHJ/A/08/09/EXTIN04, BU CHJ/A/N08, local 9, Poudre, Ok, commentaire d'essai ; les autres
  colonnes vides (null).
- 05 h 41 : ID 819 envoyé à la corbeille du site (recycle, récupérable 93 jours) ; liste revenue à 296 éléments.

## 14/12/2026, 12 h 50 - 13 h 00 : refonte de HEL-Hydrants en « Helora - Hydrants » (demande et réponses d'Anand du 14/12/2026, 10 h 04 et 12 h 43)
Sauvegarde avant changement : docs/sauvegardes/hel_hydrants_avant_refonte_20261214.json. Historique des versions actif sur la liste.
- Liste e4b5fb0e-0cc9-4825-b16d-da16538106e8 renommée « HEL-Hydrants » → « Helora - Hydrants » (adresse /Lists/HELHydrants inchangée).
- Colonnes texte renommées (nom interne inchangé) : Statut → « Statut (ancien) » ; TestHP → « Test HP (ancien) » ; Commentaires → « Commentaires (ancien) » ;
  Dateducontr_x00f4_le → « Date dernier contrôle » ; DatedudernierTestHP → « Date dernier test HP ». Aucune colonne supprimée.
- Colonnes créées : Famille (choix Dévidoir mural / Hydrant extérieur, obligatoire), BU (recherche Helora - Business Units), Local (nombre),
  Emplacement (texte), StatutH « Statut » (Ok, Nok, Disparu), TestHPH « Test HP » (Ok, Nok, Non fait), Diametre « Diamètre » (DN 19, DN 25, DN 33,
  DN 80, DN 100, Inconnu), TypeBorne « Type de borne » (Aérienne, Enterrée, Inconnu), Acces « Accès » (Dégagé, Encombré, Inconnu),
  Signalisation (Lisible, Illisible, Absente), Commentaire (texte long), Photo (image). Aucune valeur par défaut.
- Reprise des 2 fiches d'essai (réponse : les reprendre) :
  - ID 1 CHJ/D/01/14/HYD02 : Famille Dévidoir mural, BU CHJ/D/N01 (78), Local 14, Statut Ok, Test HP Ok, Date dernier contrôle « 04-11-26 » → « 04/11/2026 »,
    Date dernier test HP « 04-11-20 » → vide, ancienne valeur notée dans Commentaire.
  - ID 2 CHJ/D/01/03/HYD01 : Famille Dévidoir mural, BU 78, Local 3, Statut vide (« HSH » hors liste, noté dans Commentaire), Test HP Nok,
    Date dernier contrôle → « 04/11/2026 », Commentaire « T'es Juan · … ».
  - Les colonnes « (ancien) » gardent les valeurs d'origine.
- Vue « Tous les éléments » : colonnes nouvelles dans l'ordre de la maquette ; colonnes « (ancien) » retirées de la vue.
- Helora - Accès applis, ID 1 et 2 (Anand) : Module « Extincteurs » → « Extincteurs, Hydrants ».
- Contrôle par relecture REST : 2 éléments, valeurs conformes.
Retour arrière : renommer la liste et les 5 colonnes, retirer les 12 colonnes créées, remettre la vue et les 2 dates d'après la sauvegarde.
