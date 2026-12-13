# Plan de nuit du 9 au 10 décembre 2026 (instructions d'Anand, 22 h 28) — à relire après chaque reprise

Citation : « colle le direct. et sauvegarde. ne publie pas encore. ensuite, sans me redemander, tu passe à la suite du plan
d'action. je compte aller me coucher, mais pas toi. tu n'auras plus de réponses de ma part. applique tout ce qu'on a dit à
propos de la maquette. N'oublie pas les 3 tours de tables des 2 ECC (enrichie les par des agents experts en gestion
financière et top management). et leur confrontation. une fois tout les modules implémenter. tu effectue tout les tests
d'encodage et utilisation possible. pour ca tu prends des agents d'orientation différentes. l'expert, le manager, le top
manager, l'assistant manager, le bim manager ainsi que le chef de bureau d'études architecture (gestionnaire de projet) et
tu les fais utiliser l'application projet dans tout les sens. tu notes leurs remarques en leur demandant ce qui les
dérange et tu relance les 2 teams d'agent développement pour un round de 3 table ronde. tu applique directement les
recommendation et la tu sauvegarde puis publie. par securité, sauvegarde 1 x par heure. tu as tes instructions, Quand
tout est terminé, tu relance le travail sur la dash board locaux. meme combat, tu relance les tables rondes depuis le
dernier point. mais tu en fais 2 autres elles aussi enrichie par d'autres profils plus orienté métier. tu t'assure que le
flux a bien fonctionné et que les sommes soient disponible dans la table BU. une fois fait, prends 3 agents, un chef de
service hospitalier, un responsable de site et un BIM support, tu les fais utiliser dans tout les sens la dashboard tu
notes leurs remarques et tu relance 2 table ronde d'une seule equipe ECC. tu appliques les modifs. sauvegarde et publie. »

## Étapes (cocher en avançant ; noter l'heure)
- [ ] E1. T20 (lot 1 : garde 6 nœuds, menus, Scr_Projets, Scr_ProjParam) : fin du tour 2 A/B, arbitrage, fusion
      `tools/miha_t20.py` → `v9/`, essais. Studio : ajouter la source « MIHA - Paramètres », coller App.Formulas, écrans
      nouveaux et modifiés, **enregistrer**, ne pas publier. Relever l'adresse web de l'appli → `Projets.AdresseMIHA`
      (Modifiable = Non).
- [ ] E2. T21 (reste du module Projets, d'après les maquettes T17/T18 et toutes les décisions d'Anand) : 2 équipes ECC de
      développement, enrichies par un expert en gestion financière et un expert Top management ; **3 tours** + confrontation.
      Fusion, essais, collage dans Studio, enregistrement (pas de publication à ce stade).
- [ ] E3. Tests d'utilisation et d'encodage par 6 personas (expert, manager, top manager, assistant manager, BIM manager,
      chef du bureau d'études architecture / gestionnaire de projet) : « dans tous les sens », noter ce qui les dérange.
      Écritures d'essai : uniquement sur un projet de test créé pour l'occasion, puis remis à la corbeille, journalisé.
- [ ] E4. T22 : les 2 équipes de développement, 3 tables rondes sur les remarques ; appliquer ; **enregistrer puis publier**.
- [ ] E5. Tableau de bord Locaux : reprendre T19 au dernier point (tour 2 de A et B livré, C interrompu) ; 2 tables rondes de
      plus, enrichies de profils métier ; vérifier que le flux de nuit a tourné (`MIHA_CalculeLe` après minuit dans
      « Helora - Business Units ») et que les sommes sont là ; sinon construire le flux (`docs/FLUX_RECALCUL_BU.md`).
- [ ] E6. 3 personas (chef de service hospitalier, responsable de site, BIM support) utilisent le tableau de bord ;
      remarques ; 2 tables rondes d'une seule équipe ECC ; appliquer ; enregistrer et publier.

## Règles qui restent vraies
- Rien d'inventé en financier ; couverture n/N ; vide ≠ 0 €. Style MIHA ; pas de changement graphique non demandé.
- **Enregistrer dans Studio au moins une fois par heure** (Ctrl+S) ; noter chaque enregistrement ici.
- Aucune écriture d'essai dans TETRIS / HEL-ISE ; écritures d'essai Projets seulement sur le projet de test ; tout
  journaliser dans `docs/T12_journal_sharepoint.md` ; rien dans les fichiers Excel d'Anand.
- V2 intacte. Ne pas republier l'artefact de code. Publication : seulement aux étapes E4 et E6.
- Frame Studio : ne jamais cliquer près de « Publier » sans le vouloir (voir notes de session).

## Journal de la nuit
- 22 h 28 : instructions reçues ; T20 tour 2 en cours (A et B relancés après un redémarrage du serveur).
- 22 h 33 : Anand : « le flux a été créé et est fonctionnel » (recalcul nocturne des totaux BU). À l'étape E5 : seulement
  vérifier MIHA_CalculeLe et les sommes dans « Helora - Business Units », ne pas reconstruire le flux.
- 23 h 07 : E1 dans Studio : source « MIHA - Paramètres » ajoutée ; App.Formulas (v9) collé ; Scr_Garde remplacé ;
  Scr_Projets et Scr_ProjParam collés. Reste : rail des 10 écrans (recherche/remplacement), vérificateur, essai, Ctrl+S.
- 23 h 15 : E1 terminé. Rail des 10 écrans : Ordre 6 → 7 (20), OnSelect projets (20), hauteur 336 → 384 (20 ; les deux
  exceptions ele_lblVideTexte.Y et his_galSrc.Width laissées à 336). Vérificateur : 0 erreur, 50 avertissements
  (48 anciens + 2 délégation sur prm_btnEnregistrer, liste de 10 lignes). Essai en lecture : garde → Projets →
  Paramètres → rail Locaux → choix du pôle → rail Projets : OK. Clé lue comme Title : OK.
  **Enregistré 23 h 12** (Ctrl+S, pas de publication). AdresseMIHA renseignée (ligne 9, non modifiable).
- 23 h 20 : E2 lancé. `rounds/T21/CONSIGNE.md` (lot 2 : A pilotage, vue projet, mise à jour, export + couche de calcul ;
  B planning, atlas, file de travail). Tour 1 A et B en cours. Experts gestion financière et top management : avis après
  le tour 1 (dans `rounds/T21/X/`), puis tours 2 (revue croisée) et 3 (confrontation).
- 00 h 05 : flux de nuit BU vérifié (lecture seule) : `MIHA_CalculeLe` = 2026-12-09T23:00:15Z (00 h 00 heure belge) sur les
  402 lignes de « Helora - Business Units ». Sommes : NbLocaux 10 419, M² 112 538,6, NbSurface 7 248, Champs 32 138 / 199 254
  (16,1 %), Amiante Oui 3, Dangereux Oui 1, RX Oui 1, RF 449. **Écart avec le remplissage de 20 h 08** (10 214 locaux,
  RF 244, 15,5 %) : +205 locaux et +205 RF. À expliquer à l'étape E5 (filtre Existe? ou définition RF du flux).
- 00 h 05 : T21 table B tour 1 livré (essai OK, 16 maquettes). Table A en cours.
- 00 h 15 : T21 table A tour 1 livré (essai OK, 17 maquettes). Experts tour 1 : AVIS_FINANCE_1 (32 recalculs concordants,
  15 remarques), AVIS_DIRECTION_1 (21 remarques). Essai Studio : types et fonctions Void acceptés ; limite de lignes 2000 ;
  enregistrement automatique actif. **Enregistré 00 h 35.**
- 00 h 50 : `rounds/T21/X/ARBITRAGE_1.md` (15 décisions) ; tour 2 lancé (A et B reprennent leur contexte).
- 01 h 00 : écart BU expliqué (lecture seule de HEL-ISE, 57 626 lignes) : les données ont changé après 20 h — 1 420 lignes
  CON modifiées et 382 créées après 20 h (passage CHM → CON). Aujourd'hui : 10 421 locaux Existe = Oui (= 10 419 avec BU
  + les 2 sans BU), RF 451 (30 : 387, 60 : 58, 90 : 1, 120 : 5). Le flux de nuit est juste ; mes chiffres de 20 h 08 sont périmés.
- 01 h 30 : T21 tour 2 livré (A : essai OK, 21 maquettes, REVUE_DE_B ; B : essai OK avec le vrai A, 17 maquettes,
  REVUE_DE_A). Experts tour 2 : AVIS_FINANCE_2, AVIS_DIRECTION_2.
- 01 h 40 : Studio : sources « Journal des modifications des projets », « Exports MIHA », « Journal des exports » ajoutées ;
  App.Formulas du tour 2 collé pour essai → 7 erreurs → « Liste des projets » actualisée, `DescriptionDoc` renommé
  « Description du justificatif » → **0 erreur**. (Enregistrement automatique actif.) `X/ARBITRAGE_2.md` écrit ; tour 3 lancé.
- 01 h 50 : tour 3 lancé (A a157f5bc5a9e05b1f, B a13b7656ccf654a6f ; experts : finance a7bee7f083e5ebed6, direction
  a079e7050041e3b61). E3 étape 1 lancée en parallèle : six personas écrivent leurs scénarios (`rounds/T22/S_*.md`) —
  EXP a64c96c729b322422, MAN a865e41fc9056d70b, TOP a5e2316d52f185df5, ASM a65061a44d52bd93b, BIM ad306219e37f54095,
  BEA af76be0d4eb573696 (à reprendre par SendMessage pour l'étape 4 : remarques sur captures).
- 02 h 10 : tour 3 livré et figé (`rounds/T21/F/`), intégration `tools/miha_t21.py` → `v10/` (App.Formulas FR 107 861 car. ;
  Scr_Projets 321 contrôles, Scr_ProjMaj, Scr_ProjPlanning, Scr_ProjAtlas, Scr_ProjFile ; 2 textes de Scr_ProjParam).
  Session Studio expirée (redémarrage de l'environnement) → nouvelle session, tout est renvoyé.
- 02 h 20 : App.Formulas v10 collé (formules nommées nouvelles visibles : ProjSites…). Scr_ProjPlanning collé
  (marques d'erreur en attente des autres écrans). Scr_ProjAtlas en cours de collage.
- 02 h 55 : collage de Scr_ProjFile : 9 min d'analyse dans Studio ; collage de Scr_ProjMaj : Studio figé ~8 min puis
  « La connexion a été interrompue » → Actualiser. L'enregistrement automatique avait gardé App.Formulas v10, Planning,
  Atlas, File ; Maj perdu. **Enregistré 02 h 56** (Ctrl+S). Scr_ProjMaj recollé (session neuve : rapide), **enregistré
  02 h 59**. Ancien Scr_Projets supprimé, nouveau Scr_Projets en cours de collage. Note pour T22 : la file de travail
  (galerie ForAll/Sequence/Index sur colProj) est lourde à analyser — à mesurer en lecture.
- 03 h 20 : lot 2 entièrement collé. Défauts trouvés par Studio et corrigés à la source (générateurs F/ et A/ ou B/, v10
  régénéré, essais A et B OK) puis dans Studio :
  1. Scr_Projets, prj_lblVuSig.Tooltip sans « = » (collage YAML refusé, PA1001) → `Tooltip=sig`.
  2. Ungroup(…, "T") : Studio exige un identificateur → `Ungroup(…, T)` (5 formules, Planning et File) ; essai_b apprend la
     forme identificateur et refuse désormais la chaîne.
  3. SetFocus(pla_btnPerim) / SetFocus(fil_btnPerim) : un Rectangle ne reçoit pas le focus → SetFocus retiré (test B3 adapté).
  4. locMsgErr inconnu sur Scr_Projets (posé seulement par Navigate depuis Scr_ProjMaj) → initialisé dans OnVisible
     (`locMsgErr: Coalesce(locMsgErr, false)`).
  Textes de Scr_ProjParam remplacés (2). Vérificateur : **0 erreur**, 62 avertissements (50 anciens + 12 délégation :
  App.Formulas 4, Scr_ProjMaj 4, Scr_Projets 4 — à revoir en T22 : le journal peut dépasser 2000 lignes). **Enregistré 03 h 18.**
  Leçon : « Remplacer » du panneau de recherche échoue (0 instance, et une formule vidée) quand le texte cherché contient
  « ;; » : utiliser la barre de formule (presse-papiers) pour ces cas.
- 03 h 37 : E3 joué. Projet TEST (281) créé ; 16 captures (`rounds/T22/captures/`), journal `rounds/T22/JOURNAL.md`.
  Deux défauts bloquants trouvés en jouant et corrigés (source + Studio, enregistré vers 03 h 25) : clic sur une ligne d'hôpital
  sans effet (z-ordre de prj_btnTab) ; erreur Char(8239) à toute saisie de montant (→ UniChar). Encodage TEST : 2 mises à
  jour enregistrées (montants ; dates fin < début acceptées : défaut). Journal SP : lignes 3 à 6 (à corbeille en fin).
  Six personas relancés pour R_<CODE>.md.
- 03 h 45 : six R_<CODE>.md livrés (EXP, MAN, TOP, ASM, BIM, BEA). Points communs : fin avant début acceptée (bloquant),
  « Aller à » ne trouve pas les projets, TEST dans les totaux (corbeille avant publication), onglet actif de la File vide,
  groupe vide au planning, messages de saisie, centimes au journal, sous-titre du pilotage, lenteurs, protection du journal
  et des seuils (Anand). T22 table ronde 1 lancée (A, B) ; T23 (tableau de bord Locaux) : avis M1 et M2 en cours, en
  parallèle (consigne `rounds/T23/CONSIGNE.md`, données BU `rounds/T23/data/bu_par_bloc.txt`).
- 03 h 51 : T23 avis métier livrés (`rounds/T23/X/AVIS_M1_3.md`, `AVIS_M2_3.md`) ; équipes A (calcul), B (écran
  Scr_LocauxTB), C (intégration + essai) lancées pour le tour 3. Questions pour Anand relevées par M1/M2 (origine des
  réponses de CON, blocs NA/TOUS, BU manquante CHJ/PKG/S-2, blocs de Kennedy sans local, recalcul de l'index par le flux).
- 04 h 20 : T22 TR1 de A livré (`rounds/T22/A/TR1.md`) ; essai_a OK, essai_b --avec-a OK (150 vérifications). Table ronde 2
  lancée : A, B (revue croisée), experts finance et direction (`rounds/T22/X/AVIS_FIN_2.md`, `AVIS_DIR_2.md`). Points à
  trancher : vue ouverte depuis recherche/liste (journal ou dates), « Poser les dates », libellé « n/N suivis ».
  Journal SP vérifié par REST : lignes 3 à 6 pour ProjetId 281. Second essai TEST consigné dans T12_journal.
  T23 tour 3 : équipe A (calcul) livrée, essai OK ; gLoc renommé gLocNav (gLoc déjà pris dans v10) ; 71 définitions Loc*.
- 04 h 22 : sauvegarde horaire Studio (Ctrl+S ; aucun changement depuis 03 h 25).
- 06 h 00 : T22 TR2 livrés (A, B) ; T23 tour 4 livré (A, B, C, avis M1/M2 tour 4) : essai_t23 --autotest OK.
- 06 h 05 : T22 TR3 livrés ; figé dans rounds/T21/F (A 06 h 02, B 06 h 04) ; v10 régénéré : 5 écrans Projets + App.Formulas
  changés (Scr_ProjParam inchangé) ; verif_studio OK. Transfert vers le navigateur par différences de lignes (outil
  tools/patch_ops.py) : 6 textes vérifiés par SHA-256 dans la page. Collage Studio en cours.
- 06 h 41 : collage Studio fait : App.Formulas (barre de formule), puis Scr_ProjMaj, Scr_Projets, Scr_ProjPlanning,
  Scr_ProjAtlas, Scr_ProjFile supprimés et recollés. Enregistré (Ctrl+S). Contrôles à suivre (vérificateur, aperçu).
- 06 h 46-06 h 51 : vérificateur 0 erreur (65 avertissements). Aperçu : Aller à 151 → 000151 sur « Dates et suivi » ;
  TEST : fin avant début refusée (« À corriger : Fin (15/12/2026) avant le Début (01/01/2027) »), Enregistrer grisé,
  Tab du motif → Annuler, Annuler revient sur l'onglet d'origine ; File : onglet actif lisible ; Planning sans groupe vide ;
  écriture réelle sur TEST (estimation 2 000,50, journal ID 7, centimes au journal). TEST + journal 3-7 à la corbeille ;
  Relire : 119 projets, 38,48 M€ 57/119, C = 3 (Kennedy 1, Warquignies 2) = C01. Enregistré puis **PUBLIÉ 06 h 51**.

## 10/12/2026 ~07 h 20 — T23 phase 1 collée dans Studio (non publiée)
- App.Formulas T23 : 43 erreurs au premier collage (« Le nom n'est pas valide » sur Bloc, Etage, Pôle, Site, colonnes MIHA_*, M2, Créé, Modifié).
  Cause relevée : dans une fonction (UDF), les lignes d'un ShowColumns perdent les noms d'affichage ; seuls les noms dont nom interne = nom d'affichage passent (Title, Site, Valeur).
  Correctif (t23_a.py, LIRE et IDX_LIRE) : lecture de la liste entière, comme le journal et colBU ; essai_t23a OK, essai_t23 --autotest OK.
- Scr_LocauxTB : 12 erreurs « Type d'argument non valide » : enregistrement enrichi par AddColumns refusé par un paramètre TLoc (le simulateur l'acceptait).
  Correctif (tools/t23_phase1.py) : colonne Loc = ThisRecord dans ltb_galLieux et ltb_galCor, fonctions appelées avec ThisItem.Loc (9 + 3 appels).
- Scr_Pole et Scr_Coupe supprimés puis recollés (versions T23). Vérificateur : 0 erreur, 65 avertissements (même compte qu'avant T23).
- Aperçu dans l'éditeur : Total HELORA 10 419 locaux existants, 112 539 m² connus, remplissage 16,1 %, calcul du 10/12/2026 : le flux a bien écrit les sommes dans la BU.
- Enregistré (Ctrl+S) ; pas de publication à ce stade.

## 10/12/2026 ~07 h 50 — essais en aperçu et correctifs (enregistré, non publié)
- Vérifié contre l'API SharePoint : groupe 10 419 locaux, 112 539 m², 7 248 mesurés, 32 138 / 199 254 champs ; CHJ 4 426,
  amiante 3 sur 34, RF 67 ; CHJ bloc A 823, amiante 1 sur 2, RF 36 ; « Totaux calculés le 10/12/2026 à 00:00 » (pas 09/12 23:00).
- Parcours : tuile Scr_Pole -> tableau -> site -> bloc (coupe, bloc choisi) -> Locaux de l'étage (Scr_Etage) : OK.
- Correctifs : tuile « 01/01/1970 » (Power Apps ne charge pas les colonnes des totaux dans colBU : tuile sur la dernière
  lecture du tableau) ; lignes vides d'Ungroup (Changements « vide -> vide », « sur 13 » étages) ; pied « 0 étages sans
  local » ; garde Max(N, 1) sur les barres de risques.
- Ouvert : bandeau « division par zéro » en choisissant Constantinople (Studio) ; cause non trouvée (interpréteur de C :
  aucune division sur CON) ; onglet Services ~1 min dans Studio. À revoir dans le lecteur publié.
- E6 lancé : 3 profils (chef de service, responsable de site, BIM support) sur captures + code (rounds/T24/).
- 10/12 ~08 h 45 : Scr_Coupe recollé (bouton « Tableau de bord » de retour), 0 erreur, enregistré.

## 10/12/2026 09 h 21 — Tableau de bord des locaux PUBLIÉ (T23 phase 1 + T24)
- E6 : essais par 3 profils (chef de service, responsable de site, BIM support : rounds/T24/*.md, 40 tâches), table ronde 1
  et table ronde 2 de l'équipe ECC (rounds/T24/TR1.md, TR2.md), 12 changements appliqués (générateurs A et B, essais mis à jour :
  A, B, C OK), plus les décisions d'Anand : bouton Imprimer, bouton « Tableau de bord » sur la coupe, CON 382 vidés dans HEL-ISE.
- Collés : App.Formulas, Scr_LocauxTB, Scr_Pole, Scr_Coupe. Vérificateur : 0 erreur (65 avertissements, comme avant).
- Aperçu : tuile -> tableau à la dernière place ; CON sans division par zéro, « 382 locaux à confirmer », constat du vidage ;
  clic sur le bloc A -> ses étages ; « Ouvrir la coupe » -> bouton « Tableau de bord » -> retour à Jolimont bloc A ;
  Services de CON explique l'absence ; colErreurs inchangée (33, aucune erreur nouvelle).
- Enregistré puis publié : « Publish successful » 10/12/2026 09:21:27.

## 10/12/2026 ~10 h 05 — Projets : survol qui cachait la ligne (signalé par Anand, capture du lecteur publié)
- Cause : la fonction commune `bouton()` (tools/miha.py) met par défaut un survol opaque `gPal.Survol` ; posé au premier plan sur
  une ligne (leçon 3), il cachait le texte. 7 surfaces de clic du module Projets étaient concernées : prj_btnGrA (points
  d'attention), prj_btnGrPh (phases), prj_btnOnglet4, prj_btnLiFermer, prj_btnVuFic, prj_btnExFermer, pmj_btnNat.
- Correctif à la source : `rounds/T21/F/t21_a.py`, `bouton()` local qui met par défaut le voile semi-transparent `miha.SURVOL` /
  `miha.APPUI` (comme le reste de l'appli). v10 régénéré : 14 lignes changées (HoverFill, PressedFill), rien d'autre ;
  verif_studio OK, essai A OK, essai B --avec-a OK.
- Studio : 14 propriétés modifiées une à une (barre de formule), pas de recollage d'écran. Enregistré (Ctrl+S) : 0 erreur,
  65 avertissements. Aperçu : ligne A des points d'attention et onglet de phase lisibles au survol. **Non publié.**
- Non touché : Scr_Coupe (3) et Scr_Etage (1) gardent `gPal.Survol` (hors module Projets ; à voir si Anand le signale).

## 10/12/2026 11 h 16 - 12 h 00 — T25 débogage complet (consigne d'Anand : « délégation avec StartsWith ; corrige toutes les erreurs du vérificateur »)
- Table ronde ECC T25 (rounds/T25/) : SP, PA, CODE, AP ; tour 1 livré (84 constats), tour 2 en cours.
- Essais Studio (rounds/T25/COORD/ESSAIS_STUDIO.md) sur gar_lblTitre, gar_imgGarde, pol_galPoles : recette d'accessibilité
  trouvée (TabIndex 0 + DisplayMode.Disabled + couleurs désactivées = couleurs normales + focus 2 + AccessibleLabel " ") ;
  ces trois contrôles restent modifiés dans Studio jusqu'au recollage des écrans.
- Studio, retraits sans effet sur SharePoint ni sur les flux eux-mêmes (réversibles en les rajoutant) :
  18 sources de données inutilisées (Utilisateursd'Office365, Office365Outlook, GroupesOffice365, Interne, Helora_BU,
  T_Import_PwApps, Remarques Entretien, HEL-BioTech, HEL-ISE3, TETRIS, Helora - Disciplines et Techniques, Helora - Phases,
  Helora - Types de documents, Helora - Document Management System, Helora - Documents Indice Management, Helora - Extincteurs,
  ATLAS, BIM-Entretien_1), 7 flux (« Supprimer de l'application » : Send2sharepoint, testNorah, essai, arez, EssaieFME,
  Récupérationpdf, HeloraDownloadFile), 22 médias hérités de la V2 (aucun référencé par le code).
- Vérificateur après retraits : formules 65 (inchangé, aucune erreur nouvelle), accessibilité 4 592, performances 76 (98 - 22),
  sources de données 0. Enregistré (Ctrl+S) vers 11 h 58 ; non publié.

## 10/12/2026 12 h 00 - 14 h 45 — T25 : appli corrigée collée dans Studio, vérificateur
- Collés depuis rounds/T25/app_genere (commit d446a9d, empreintes SHA-256 contrôlées à chaque transfert) : App.Formulas puis
  les 21 écrans (suppression puis collage, un par un). StartScreen reste Scr_Garde. Enregistré plusieurs fois ; **non publié**.
- Vérificateur au départ (10 h 10) : formules 65, accessibilité 4 597, performances 98, sources 25.
- Après collage : formules 12, accessibilité 23, performances 24, sources 0. Corrections suivantes :
  - Délégation (12) : toutes venaient de ProjOuvrir (Filter sur `Projet.Id`, signalé dans la fonction et à ses 8 appels).
    Le journal (2 lignes, fictives) a des titres « FICTIF – … » : un StartsWith sur le n° les aurait perdues. ProjOuvrir relit
    donc comme ProjetsCharger (journal trié par ID, justificatifs filtrés par type), marque la lecture partielle au-delà de
    ProjLimiteLignes, puis trie par projet en local (rounds/T21/F/t21_a.py, commit 94c5ade). Les 8 avertissements d'appel
    étaient périmés : réévalués (espace tapé puis effacé, texte inchangé).
  - Accessibilité : 5 « étiquette manquante » périmées (texte jamais vide), réévaluées de la même façon ; 10 Label cachés
    (6 déclencheurs appelés par Select, 3 étiquettes de calcul pmj_lblCalc*, uti_btnGo) : TabIndex 0 et cadre de focus 2,
    DisplayMode inchangé (passe finale de t25_assemble.py, commit a56714e ; posés à la main dans Studio, mêmes valeurs).
  - Performances : pmj_txtDateF DelayOutput = true (commit bac0237 ; posé à la main dans Studio).
- Vérificateur final : formules 0, runtime 0, accessibilité 0, sources 0, performances 23 (avertissements) :
  6 collections « jamais mises à jour » (FilCharger, LocJournalCharger, eta_btnUtil, rel_btnEcrire, Scr_Bordereau),
  9 écrans « trop de contrôles », 8 ForAll qui écrivent (journal ligne par ligne, voulu). Laissés : décision d'Anand.
- Aperçu (lecture seule) : Garde « PRÊT » ; Locaux -> pôles -> Pôle hospitalier (clic sur ligne OK) -> Constantinople ->
  coupe -> case T N00 -> Locaux de l'étage (209 locaux, 3 s) -> N01 (206, noms) ; tableau de bord des locaux, onglet Risques
  conservé après « Ouvrir la coupe » puis « Tableau de bord » ; Projets (119) -> « Aller à » 000021 ouvre le projet.
  Aucun bandeau d'erreur. Visible : cadre de focus turquoise sur la ligne d'étage cliquée (effet de la règle « focus visible »).
- colErreurs pleine (50, plafond) : les 33 lignes historiques + 17 lignes à 12:34 (*_lblIndice.Color de chaque écran,
  écran actif Scr_ProjParam), pendant le collage (App.Formulas neuf, écrans anciens). Pas de nouvelle ligne possible au-delà
  de 50 ; le bandeau d'App.OnError, lui, n'est pas plafonné et n'est jamais apparu.
- Constat SharePoint (lecture REST) : « Exports MIHA » ID 5 « MIHA_Technique_TotauxBU.xlsx » a le type « Justificatif »
  sans projet ; il n'apparaît dans aucun projet. Non modifié.

## 10/12/2026 14 h 32 - … — « corrige tout » (Anand), puis « oui » (essais d'écriture et composant)
- Fait dans le générateur (commit aec59c5 ; tous les essais OK) :
  - AP-2 SurAccent clair #FFFFFF ; AP-4 jeton ChaudTexte (clair #A4520B, sombre #E39A4B) pour le texte orange des étiquettes
    (passe finale : Color, HoverColor, PressedColor ; traits et fonds gardent Chaud) ; AP-18 Actif clair #E6F4F3 ;
  - AP-19 : 6 noms accessibles commencent par le texte affiché ;
  - 6 collections « jamais mises à jour » en variables de table : gFil, gLocJournal, gLocJourLieux, gUtil, gInflFrais, gBordT ;
  - bordereau (gBordL) construit d'un bloc et « valeurs normales » en un seul Patch de collection : plus d'écriture dans ForAll.
- Exports MIHA ID 5 (classeur technique) : type « Justificatif » -> « Classeur Excel » (journal SharePoint).
- Essais Studio de Patch groupé sur « MIHA - Journal des locaux » (journal SharePoint) : écriture partielle, retour en erreur
  globale, ordre non garanti -> les 6 écritures SharePoint ligne par ligne restent (suivi exact des lignes à rejouer).
- Essai conteneur (dialogue de Scr_Coupe) : Studio compte les contrôles des conteneurs -> « trop de contrôles » non résolu ainsi.
- Essai composant : Studio refuse le collage d'une définition de composant (« utiliser Insérer › Personnalisé »).
- Oui/Non vides (SP-1 B, écrire Blank()) : demande une fiche test dans HEL-ISE ; « fiches test : plus tard » (questionnaire).
- Collage dans Studio : App.Formulas, Bordereau, Coupe, Elements, Etage, Historique, Influences faits et enregistrés ;
  Studio très lent (10 à 15 min par écran, page figée par moments).
- Suite du collage, après deux coupures de session Studio (« connexion interrompue » à 16 h 33 puis vers 17 h 05 :
  modifications non enregistrées perdues, Local recollé et enregistré). Les écrans restants n'ont pas été recollés en entier
  (trop lent) : l'écart avec aec59c5 y a été appliqué par Rechercher › Remplacer et par édition de propriété, puis enregistré :
  - colLocJourLieux -> gLocJourLieux (LocauxTB, 4) ; colFil -> gFil (ProjFile, 35) ; colInflFrais -> gInflFrais (Relire, 3) ;
    colUtil -> gUtil (Utilisation : CountRows x2 et uti_galUtil.Items ; colUtilApres inchangée) ;
  - *_lblIndice.Color -> gPal.ChaudTexte (11 écrans) ; Color -> gPal.ChaudTexte sur prj_lblJoFic, rel_lblFl, rel_lblNoteL,
    uti_lblConfirm, rel_lblPrec ;
  - AP-19 : prj_btnGrHors, prj_btnExRelire, atl_btnPilotage, pmj_btnRejouer, pla_btnVoirSans, uti_btnTous
    (pla_btnVideAction garde « Afficher les projets sans dates » dans son If, comme dans aec59c5).
- Contrôle de l'écart : pour chaque écran non recollé, le diff bac0237 -> aec59c5 ne contient plus que ces changements.
- Vérificateur final (vers 17 h 25, après « Revérifier tout ») : formules 0, runtime 0, accessibilité 0, sources 0,
  performances 15 = 9 « trop de contrôles » + 6 « modifier une source dans ForAll » (écritures SharePoint ligne par ligne,
  gardées après essai). Deux étiquettes « manquantes » périmées (uti_txtNom, uti_txtServ, texte jamais vide) réévaluées.
- Aperçu (lecture seule, aucune écriture) : File de travail lue par gFil, compteurs 62 / 49 / 3 / 10 / 3 / 13 / 82 / 46 / 119,
  lignes affichées, aucun bandeau d'erreur.
- Reste : « trop de contrôles » (refonte en composants = chantier séparé, à décider) ; SP-1 B (Blank() sur Oui/Non, attend une
  fiche test) ; **publication : décision d'Anand**.

## 11/12/2026 10 h 40 - 11 h 58 — « répare les erreurs de performances » (Anand), T26
- Relevé Studio au départ : 15 avertissements (9 « trop de contrôles », 6 « modifier une source dans ForAll »).
- Règle de Studio pour « trop de contrôles », mesurée sur une copie de Scr_Historique puis vérifiée sur les 9 écrans (chiffre exact
  partout) : 1 par contrôle, 6 par galerie, 5 par contrôle placé dans une galerie (25 dans une galerie imbriquée) ; seuil 300 ;
  un composant compte 1 quel que soit son contenu (essai). Complexités : LocauxTB 842, Projets 763, ProjPlanning 480, ProjParam 447,
  Coupe 445, ProjFile 405, Etage 395, Historique 358, ProjAtlas 344. Objets d'essai (Scr_Historique_1, Component1) supprimés.
- Question posée (allègement réel et découpage, composants, allègements seuls, ou laisser) : Anand a choisi « Laisser ces
  9 avertissements » ; seules les 6 boucles d'écriture sont corrigées.
- Écritures groupées (générateurs : tools/miha_t12.py, rounds/T13/A/a_t13.py, rounds/T21/A et F/t21_a.py ; essai rounds/T26/essai_t26.py
  ajouté à t25_assemble) :
  - journal des locaux (loc_lblRejouer, inf_lblRejouer, uti_btnGo, rel_btnEcrire) : lignes déjà présentes relues et écartées, un
    Patch groupé, relecture des lots ; seules les lignes retrouvées sortent de colJournalAttente (plus de doublon au « Réessayer ») ;
  - uti_btnGo : HEL-ISE en un Patch groupé puis relecture de l'étage ; index par mouvements additionnés (retraits, mises à jour,
    créations groupés) ; détails Heloise en un Collect ; compte rendu par local inchangé (« non vérifié : relecture impossible » si
    la relecture échoue) ;
  - rel_btnEcrire (influences) : un Patch groupé pour les nouvelles, un pour celles qui changent, relecture ; compte rendu gResI ;
  - pmj_btnEnregistrer / pmj_btnRejouer : un Patch groupé, relecture du lot (« Mise à jour ») ; Rejouer n'écrit que les lignes absentes.
- Essais : chaîne complète et 7 essais OK (essai_a simule le journal des projets avec une ligne refusée puis réécrite ; essai_t26 :
  journal, changement d'utilisation, influences, pannes, et plus aucun ForAll qui écrit). Essai Studio (écran temporaire, aucune
  écriture) : ces formes ne donnent ni erreur ni avertissement. Essai SharePoint (journal SharePoint, 11 h 42) : modification et
  suppression groupées sur 2 lignes d'essai, liste revenue à l'état d'avant.
- Deux retouches après collage : Studio refuse les noms affichés (« Mise à jour », « Champ modifié ») sur des lignes passées par
  Ungroup, puis signale « First » dans un filtre : pmj_btnRejouer lit le lot une fois (lotA) ; colResI (jamais mise à jour) devient gResI.
- Collé dans Studio (6 formules OnSelect, par la barre de formule) et enregistré. Vérificateur final (11 h 55) : formules 0,
  runtime 0, accessibilité 0, sources 0, performances 9 (les 9 « trop de contrôles » laissés par décision d'Anand).
- Essai réel (accord d'Anand, « oui », 11 h 59), en aperçu Studio, détail dans docs/T12_journal_sharepoint.md :
  - « Changer l'utilisation » sur CHJ/A/N00/001 et 002 (demande M0065, 12 h 05), puis retour (M0066, 12 h 09) : « 2 locaux modifiés
    sur 2 » les deux fois ; relu par REST : HEL-ISE, Index (mises à jour, créations puis retraits groupés), détails et journal justes ;
    HEL-ISE et Index revenus à l'état de 12 h 03.
  - Influences de 001 : AA4 → AA5 et AD1 → AD2 en un Patch groupé (12 h 17), puis retour (12 h 20) : « 2 influences écrites sur 2 »
    les deux fois ; les 17 lignes du local sont revenues à leurs valeurs de 12 h 03.
  - Restent comme trace normale : demandes M0065 et M0066, Details 61 à 64, Journal 38 à 45.
  - Non essayé en réel : la création d'une ligne d'influence (aucune famille manquante sur les locaux de test ; pas de famille AB
    dans le référentiel). Même forme de création groupée vérifiée en réel sur l'Index et le Journal.
- Remarqué pendant l'essai (ancien, non corrigé) : le titre de « Changer l'utilisation » affiche « 2 localaux »
  (tools/miha_t12.py, uti_lblTitre : « local » & « aux »). **Non publié.**

## 11/12/2026 12 h 36 — Enregistré et publié (décision d'Anand, « sauvegarde, publie », 12 h 34)
- Studio : enregistré, vérificateur formules 0, runtime 0, accessibilité 0, sources 0, performances 9 (laissés par décision).
- Publication « Publish successful » à 12 h 36 : la version T26 (écritures groupées, essai réel validé) est en ligne.
- Suite décidée : partie Environnement de MIHA = un regard sur les données Melina (tableaux de bord…), sans refaire Melina.

## 11/12/2026 14 h 50 — Environnement, page 1 codée dans Studio (« on peut lancer la 1ère page », 14 h 02)
- Nouvel écran Scr_EnvTdb (rounds/ENV/CODE/env_tdb.py) ; tuile « Tableau de bord environnement » activée sur Scr_Pole pour le métier environnement.
- 5 sources ajoutées dans Studio en lecture : Melina-Flow, Melina-Type, Melina-Routing, Melina-Routing-Step, Melina-Propositions. Rien écrit dans SharePoint ni dans Melina.
- Aperçu vérifié sur données réelles : 1 site sur 24, 8 BU sur 119, 16 affectations, 11 types sur 12, 9 points, 12 propositions en attente sur 29 (saisies le 5/12), 3 BU B2, circuit CIR-CHJ-PMC-001 rév. 1.
- Corrigé : comparaison de textes (t.Site < s.Site) remplacée par un rang Sequence/FirstN ; texte des propositions quand toutes ont la même date. La maquette disait à tort « du 3 au 5/12 ».
- Vérificateur après Revérifier tout : formules 0, runtime 0, accessibilité 0, sources 0, performances 9 (= référence). Complexité Scr_EnvTdb 233 < 300.
- Enregistré. **Non publié** (attend la décision d'Anand).
- Reporté aux pages 2 et 3 : boutons « Ouvrir dans Melina » (lien de l'appli Melina inconnu), liens vers la coupe et les fiches.
- En attente de confirmation : colonnes « type de BU » et « classe réglementaire » ; bandeau « données d'exemple ou à confirmer ».

## 11/12/2026 15 h 20 — Environnement page 1 : suite des réponses d'Anand (15 h 12)
- Données Melina confirmées fictives (tests) : bandeau « Données Melina de test (fictives) ».
- Lien « Ouvrir Melina » en haut à droite (Launch, nouvel onglet, lien d'appli donné par Anand).
- Melina-Type : colonne « Classe réglementaire » (ClasseReg) créée ; DASRI et cytotoxiques = B2 ; journal T12. Le compte B2 de
  l'écran lit maintenant cette colonne (plus de codes en dur) : toujours 3 BU, 3 affectations, 3 points.
- Studio : source Melina-Type actualisée, écran remplacé, vérificateur 0/0/0/9/0, enregistré. **Non publié.**
- Reste : « type de BU » sur Helora - Business Units (liste commune) en attente ; noms de pôles ; pages 2 et 3.

## 11/12/2026 16 h — Environnement page 2 (coupe du site) codée dans Studio (« on enchaîne », 15 h 22)
- Nouvel écran Scr_EnvCoupe (rounds/ENV/CODE/env_coupe.py) ; lien « Ouvrir la coupe de CHJ » sur la page 1.
- Revue par un agent relecteur (REVUE_P2.md) avant collage ; corrections appliquées ; WrapCount plafonné à 10 dans Studio
  (essai en réel), d'où la galerie imbriquée à une étiquette par case. Complexité 283.
- Vérificateur 0/0/0/9/0 ; enregistré ; essai en aperçu juste. **Non publié.** Rien écrit dans SharePoint.
- Suite : page 3 (fiche BU et fiche flux).

## 11/12/2026 16 h 02 — Publié (décision d'Anand, « publie et enchaîne », 16 h 00)
- « Publish successful » à 16 h 02 : pages 1 et 2 du module Environnement en ligne (données Melina de test).
- Suite : page 3 (fiche BU et fiche flux).

## 16 h 45 — Coupe refaite façon Locaux, page 3 (fiches)
- Retour d'Anand (16 h 09) : barre de défilement des sites retirée, remplacée par une liste déroulante « Site ». Coupe refaite sur le modèle de Scr_Coupe (Locaux) : image CoupeSvg + galeries blocs/niveaux, chaque case porte le nombre de flux ou le code d'étage ; orange = B2.
- Page 3 : Scr_EnvFicheBU et Scr_EnvFicheFlux (lecture seule, liens croisés, rappel des obligations B2 sans jugement).
- Collés dans Studio, vérificateur 0/0/0/9/0, enregistré. Parcours testé en aperçu : tableau de bord → coupe CHJ → A/N00 → fiche BU → flux DASRI.
- Non publié (décision d'Anand).
- Reste : légende de la coupe tronquée en fin de ligne, libellés N01b/N02b abrégés dans le bloc N.

## 16 h 45 — Corrections de la coupe et publication (demande d'Anand : « corrige puis publie »)
- Légende raccourcie (« chiffre = nombre de flux de la BU »), plus de texte coupé.
- Demi-niveaux N01b / N02b lisibles : police 7 et marges nulles dans les demi-cases.
- Vérificateur 0/0/0/9/0, enregistré, publié à 16 h 45 (11/12/2026).

## 16 h 55 — Tableau de bord : un clic sur un site ouvre sa coupe (demande d'Anand)
- Galerie de cases cliquables posée sur les cartes de sites (même pas de 60 px) : Set(gEnvSite) puis Navigate(Scr_EnvCoupe).
  Info-bulle et libellé accessible « Ouvrir la coupe de <site> ». Fonctionne aussi pour un site non déployé (coupe sans flux).
- Collé (le premier collage a échoué sans message, recollé), vérificateur 0/0/0/9/0, enregistré. Essai en aperçu : CHJ et KEN.
- Non publié.

## 17 h 20 — Page 4 : Qualité des données (Scr_EnvQualite, décision ENV n° 9 ; choix d'Anand)
- Nouveau fichier rounds/ENV/CODE/env_qualite.py, chargé par t25_assemble.py. Lecture seule, rien d'écrit dans Melina.
- Six contrôles calculés sur les listes lues : circuit d'un autre type (12), sans circuit (0), sans point de dépôt (0), BU non
  retrouvée (0), type non classé (10), BU hors coupe (2 : CHJ/NA/NA, CHJ/TOUS/TOUS). À gauche la liste des contrôles, à droite
  les écarts du contrôle choisi ; un clic ouvre la fiche de la BU (ou du flux pour « type non classé »). Lien « Corriger dans Melina ».
- Tableau de bord : la ligne « Qualité des données » ouvre cet écran (lien « Voir le détail »).
- Collé, vérificateur 0/0/0/9/0, enregistré, essayé en aperçu. Non publié.

## 17 h 26 — Publication (demande d'Anand : « publie »)
- Publié à 17 h 26 (11/12/2026) : clic site → coupe, page 4 Qualité des données. Vérificateur 0/0/0/9/0.

## 17 h 55 — Page 5 : Points de dépôt (Scr_EnvPoints)
- Nouveau fichier rounds/ENV/CODE/env_points.py (chargé par t25_assemble.py). Lecture seule. Un point = la valeur « Point de dépôt »
  de Melina-Flow (pas de liste des points dans Melina). 9 points au CHJ, dont 3 avec B2, tous les 3 « B2 et autres flux ».
- Filtres Tous / Avec B2 / B2 et autres flux ; liste à gauche, détail du point à droite (flux, classe, BU cliquable, circuit),
  rappel AGW art. 3 et 4 « interprétation à valider » pour un point mixte (décision ENV n° 7). MIHA ne juge pas le point.
- Tableau de bord : les 4 lignes « À surveiller » sont des liens (B2 → coupe filtrée B2 ; B2 sur autre circuit → qualité ;
  points mixtes → points de dépôt ; qualité → qualité). La ligne elle-même est le lien : un premier essai avec des boutons
  en plus avait fait passer Scr_EnvTdb au-dessus du seuil « trop de contrôles » (performances 10) ; corrigé, 113 contrôles.
- Vérificateur 0/0/0/9/0, enregistré, essayé en aperçu. Non publié.

## 18 h 16 — Corrections après démonstration et publication (« oui corrige, publie »)
- Démonstration enregistrée (GIF téléchargé chez Anand : demo_MIHA_environnement.gif).
- Clic sur un site (ou « Ouvrir la coupe ») remet le filtre de la coupe sur « Toutes les BU » ; la ligne B2 garde « Avec B2 ».
- Qualité, « Type non classé » : écart raccourci (« classe vide · n affect. »), plus de texte coupé.
- Vérificateur 0/0/0/9/0, publié à 18 h 16.

## 18 h 35 — page 6 : propositions du terrain (Scr_EnvProps)
- Nouvel écran Scr_EnvProps (env_props.py, préfixe evr) : filtres En attente / Acceptées / Refusées / Annulées / Toutes, tableau (saisie, BU cliquable vers la fiche BU, nature, déchet, local, motif ou décision, statut), volet « En attente » (nombre, ancienneté, répartition par nature et par BU).
- Colonnes non affichées : DecidedByName, DecidedByEmail, PropComment (aucun nom de personne).
- Tableau de bord : la tuile « en attente » ouvre la liste filtrée (btnTProp) ; Scr_EnvTdb à 114 contrôles, vérificateur inchangé.
- Correctifs après aperçu : pastille « en attente » tronquée, motifs de refus longs coupés (ligne 54 px, colonne motif élargie).
- Vérificateur : 0 / 0 / 0 / 9 / 0. Enregistré. Non publié (attente décision).

## 19 h 05 — noms des pôles, retour depuis les fiches, tables rondes TR3
- Noms des pôles lus dans « Liste des pôles » (colonne Description : « Pôle hospitalier »…), code PO1… en petit dessous ;
  collection colEnvPoleNom chargée par Scr_EnvTdb et Scr_EnvFicheBU seulement (lecture seule).
- Fiches BU et flux : « Retour à l'écran précédent » (Back) au lieu de la coupe / du tableau de bord.
- Collés : Scr_EnvTdb, Scr_EnvFicheBU, Scr_EnvFicheFlux. Vérificateur 0 / 0 / 0 / 9 / 0. Enregistré. Non publié.
  (Un clic a ouvert par erreur la fenêtre « Publier » : refermée sans publier.)
- Tables rondes TR3 (rounds/ENV/TR3/) : TR-A type de BU, TR-B classes et types de déchets ; 2 tours chacune,
  synthèses TRA_SYNTHESE.md et TRB_SYNTHESE.md, 8 questions chacune pour Anand. Version audio publiée (artefact).

## 19 h 10 — TR-B appliquée côté MIHA (sans décision d'Anand requise)
- Textes en dur corrigés : pied du tableau de bord (classe lue dans Melina-Type, « n.c. » si vide), règle « Type non classé »
  (sans « seuls DASRI et cytotoxiques »), note de la fiche flux selon la classe, infobulle « Hors AGW 1994 (autre régime, à vérifier) ».
- Qualité des données : 7e contrôle « Type désactivé » (affectation active sur un type désactivé) ; lignes de 67 px.
- Non fait, en attente d'Anand : point de dépôt mixte en information (Q2 TR-B), Code LER, filtre « sans flux classé B2 ».
- Transfert vers Studio par différences de lignes (patch JS vérifié par SHA-256). Vérificateur 0/0/0/9/0. Enregistré. Non publié.

## 19 h 25 — carte blanche d'Anand sur les questions TR3 (« fais pour un mieux »)
- Décisions consignées dans rounds/ENV/TR3/DECISIONS_TR3.md (réponses recommandées ; rien d'écrit dans Melina ni dans les BU).
- MIHA : point de dépôt mixte en « Information » neutre (points, coupe, fiche BU, tableau de bord), texte AGW art. 3/4
  reformulé, filtre de la coupe « Avec flux, aucun B2 ». Collés : Scr_EnvPoints, Scr_EnvFicheBU, Scr_EnvCoupe, Scr_EnvTdb.
- Vérificateur 0/0/0/9/0. Enregistré. Publication tentée, bloquée par une protection de l'atelier : à confirmer par Anand.

## 19 h 55 — page 7 : étage, vue environnement (Scr_EnvEtage, carte blanche d'Anand)
- Nouvel écran (env_etage.py, préfixe eve, 81 contrôles) : locaux de l'étage lus dans HEL-ISE (StartsWith(Title), lecture seule),
  croisés avec les points de dépôt de Melina-Flow (Point de dépôt = ID HEL-ISE). Filtres Points de dépôt / Tous les locaux ;
  détail du local (nom, service, surface, flux déposés avec classe, BU, circuit) ; lien « Ouvrir l'étage dans Locaux » (Scr_Etage).
- Fiches « Existe = Non » écartées et comptées, sauf si le local est un point de dépôt : alors gardé et signalé
  (cas réel : CHJ/A/N04/057, utility sale, point de dépôt de Melina, « Existe = Non » dans HEL-ISE).
- Accès : coupe (volet de la BU, « Locaux de l'étage » à côté de « Fiche de la BU ») et fiche BU.
- Collés : Scr_EnvEtage, Scr_EnvCoupe, Scr_EnvFicheBU. Vérificateur 0/0/0/9/0. Enregistré. Aperçu : CHJ/A/N00 (68 locaux
  existants, 133 écartés, point N00/029 avec 3 flux), CHJ/A/N04 (point N04/057 signalé), lien vers Locaux (201 locaux). Non publié.

# Plan de nuit du 11 au 12 décembre 2026 (accord d'Anand, 22 h 52) — à relire après chaque reprise
Citation : « ok on fait ca. je publierai demain matin. » (plan proposé à 22 h 46, accepté tel quel ; carte blanche donnée à 19 h 36)

## Étapes (module Environnement ; cocher en avançant ; noter l'heure)
- [x] N1. Écran Circuits logistiques : table ronde (2 tours), puis construction, collage, enregistrement. (23 h 35)
- [x] N2. Écran Catalogue des types de déchets (classe ou « n.c. », nombre de BU, de points, de circuits ; code LER plus tard). (23 h 20)
- [x] N3. Écran Historique des opérations Melina (Melina-History, aucun nom de personne). (23 h 48)
- [x] N4. Qualité : contrôle « point de dépôt sur un local Existe = Non » ; galerie des contrôles en défilement. (23 h 04)
- [x] N5. Tests d'utilisation par 4 personas (responsable environnement, chef de service hospitalier, responsable de site,
      BIM support) : tout le module, dans tous les sens ; noter ce qui les dérange. (00 h 08)
- [ ] N6. Deux tables rondes sur leurs remarques ; appliquer ; vérificateur et aperçu de chaque écran.
- [ ] N7. Enregistrer. **Pas de publication** : Anand publie le 12/12 au matin.

## Règles
- Français, sans emoji, rien d'inventé. Aucune écriture dans Melina, HEL-ISE, Helora - Business Units ; rien dans les Excel.
- Graphisme inchangé sauf justification d'une table ronde. Scr_EnvTdb ≤ 114 contrôles (alerte Studio vers 121).
- Enregistrer dans Studio au moins une fois par heure (le noter ici) ; pousser sur GitHub à chaque étape.
- Studio : ne jamais cliquer près de « Publier » (1112, 69) ; fermer l'aperçu par la croix (1108, 75) et vérifier par capture.
- Transfert vers Studio : différences de lignes vérifiées par SHA-256 (window.__patch) ; écran neuf : base64 gzip par morceaux.

## Journal de la nuit du 11 au 12
- 22 h 52 : plan accepté. Dernière version de Scr_EnvEtage enregistrée (19 h 55), non publiée : partira avec la publication d'Anand.
- 22 h 52 : Anand a lancé une publication depuis Studio (notification « Start publishing 22:52:34 »).
- 23 h 04 : N4 fait. Contrôle « Local « Existe = Non » » (lecture HEL-ISE par ID, une fois par point de dépôt) : 2 écarts
  (CHJ/A/N04/057, DEEE et papier). 8 contrôles tenus sans défilement (lignes de 59 px, descriptions raccourcies).
  Vérificateur 0/0/0/9/0. **Enregistré vers 23 h 02** (heure corrigée : 23 h 22 et 23 h 25 notés par erreur ; le commit fait foi, 23 h 04).
- 23 h 04 : N1 : tour 1 de TR4 rendu (logistique, données, écrans) ; synthèse en cours.
- 23 h 08 : sources Melina-Routing et Melina-Routing-Step actualisées dans Studio, Melina-History ajoutée (lecture seule).
- 23 h 20 : N2 fait. Écran « Types de déchets » (Scr_EnvTypes, 84 contrôles) : 12 types, filtres tous / utilisés (11) /
  non utilisés (1, CHI) / sans classe (10) ; colonnes affectations, BU, points, circuits ; détail avec classe, BU, description
  Melina-Type telle que saisie (« [TEST pire cas] à supprimer » pour 10 types : vérifié en REST, c'est la donnée).
  Accès : tuile « 11 types sur 12 · catalogue » du tableau de bord (114 contrôles, inchangé) et lien dans la fiche du flux (92).
  Vérificateur 0/0/0/9 et « Source de données (1) » (Melina-History pas encore utilisée, attendu). **Enregistré 23 h 19.**
  À corriger au prochain collage de la fiche du flux : le lien vers le catalogue doit remettre le filtre sur « tous »
  (sinon le type du flux peut être remplacé par le premier du filtre en cours).
- 23 h 35 : N1 fait. TR4 tour 2 : synthèse rounds/ENV/TR4/SYNTHESE.md (spécification complète, 88 contrôles). Écran « Circuits logistiques »
  (Scr_EnvCircuits, préfixe evl, 88 contrôles) : une ligne = une révision de Melina-Routing ; filtres Actifs (défaut), Avec écart,
  Brouillons, Archivés, Tous ; trajet Départ → étapes → Enlèvement (chaque lieu ouvre son étage si la BU existe) ; « Contrôle du trajet
  (Melina) » en toutes lettres ; écarts relevés par MIHA à part (8 règles). Recette sur les données de test conforme à la synthèse :
  1 écart (12 affectations sur 16 d'un autre type que PMC, dont 3 B2) ; 16 affectations, 8 BU, 9 points ; trajet CHJ/A/N02/004 →
  CHJ/CU/S-1/001 → CHJ/PKG/S-2/011 (pas de BU CHJ/PKG/S-2 : texte simple, vérifié en REST). Colonnes vérifiées en REST avant codage
  (« Détails du contrôle de conformité », « Type d'étape » en texte, recherches HEL-ISE affichant le code du local).
  Accès sans contrôle ajouté : ligne « Circuits » du tableau de bord (114), colonne Circuit de la fiche du flux (92, bouton BU réduit
  à 360) et de l'écran Points (78) ; lien catalogue de la fiche du flux remet le filtre sur « tous » (correction notée à 23 h 20).
  Aperçu : tableau de bord → circuits → étage CHJ/A/N02 → retour → point CHJ/A/N00/029 → circuit → qualité (« Circuit d'un autre type »,
  12 écarts) : tout navigue. Vérificateur 0/0/0/9 et « Source de données (1) » (Melina-History, attendu). **Enregistré 23 h 31.**
- 23 h 48 : N3 fait. Écran « Historique Melina » (Scr_EnvHisto, préfixe evh, 83 contrôles) : 19 événements de Melina-History,
  du plus récent au plus ancien ; filtres Tous, Circuits, Affectations, Références, Opérations ; filtre « Circuit … » quand on vient
  d'un circuit (retirable) ; détail : libellé, date, lien vers le circuit (révision), affectation nommée (clé BU:50|TYPE:1 lue comme
  CHJ/B/N02 + PMC, lien vers la fiche BU), opération, motif, et les autres événements de la même opération dans l'ordre.
  Projection explicite des colonnes à la lecture : ni ActorIdentifier, ni ActorDisplayName, ni BeforeSnapshot, ni AfterSnapshot,
  ni SourceListGuid. Accès : lien « Historique Melina de ce circuit » dans l'écran Circuits (90 contrôles ; galerie du trajet
  ramenée de 258 à 222 px). Collage de l'historique avant les circuits : 76 erreurs transitoires (gEnvHistCode pas encore typé),
  disparues au collage des circuits. Vérificateur 0/0/0/9/0 (Melina-History désormais utilisée). **Enregistré 23 h 45.**
  Aperçu : circuits → historique (19 sur 19 pour CIR-CHJ-PMC-001) → affectation modifiée (CHJ/B/N02 + PMC, 3 événements de
  l'opération) → filtre Références (2) → filtre du circuit retiré.
- 00 h 08 : N5 fait. Parcours complet dans l'aperçu (12 captures, rounds/ENV/TR5/captures), constats (OBS_testeur.md, dont le
  bogue de la puce B2 sans fond orange), 4 personas (P_chef_de_service, P_responsable_de_site, P_responsable_environnement,
  P_bim_support). Gêne commune aux 4 : le retour au tableau de bord relit tout (20 à 25 s). Autres gênes fortes : étage et local
  difficiles à retrouver (codes d'étage non affichés sur la coupe, local non présélectionné), alertes qui ne disent pas qui agit,
  liens « Ouvrir Melina » qui ouvrent l'accueil, retours incohérents, comptes « Existe = Non » ambigus, jargon.
- 00 h 12 : N6 tour 1 rendu (TR6-A : ergonomie, terrain, vocabulaire ; TR6-B : données, performance, qualité). Synthèses en cours.
  Incident : la liaison avec Chrome (Studio) s'est coupée vers 00 h 12 (redémarrage du serveur de la session) ; le code continue,
  le collage dans Studio attend le retour de la liaison. Dernière version enregistrée dans Studio : 23 h 45 (N1, N2, N3).
  Correction de la puce B2 faite dans le code (env_fiches.puce_classe), pas encore collée.
- 00 h 40 : N6, deux synthèses rendues (TR6-B : B1 à B20 ; TR6-A : A1 à A18), toutes codées, 0 contrôle ajouté. Comptes après codage,
  égaux à ceux annoncés par les synthèses : tableau de bord 112 (114 avant), fiche BU 97, fiche flux 91, Circuits 90, Types 84,
  Historique 83, Propositions 83, Étage 81, Coupe 77, Points 77, Qualité 72. Générateur : « Résultat : OK », verif_studio OK, aucun
  identifiant inconnu nouveau. Principales corrections : retour au tableau de bord sans relecture avant 15 min ; « relire › » dans le
  bandeau des 11 écrans (formule recopiée, pas de Select) ; règle « autre type » par ID dans FLUX (CircId, Autre) ; lien B2 du tableau
  de bord vers Circuits (filtre Avec écart) ; étage « 33 locaux existants … dont 1 sur une fiche Existe = Non » ; local présélectionné
  (gEnvLocVoulu) depuis le trajet, les points et la qualité ; coupe : code d'étage dans chaque case, BU gardée au retour ; Qualité :
  unités, B2 en tête, liste où corriger, code du circuit en lien ; liens « Ouvrir Melina » unifiés (accueil) ; retours en Back() ;
  textes AGW présentés comme résumé à relire ; jargon défini ; puce B2 orange (DisabledColor/DisabledFill).
  **Non collé dans Studio** : la liaison Chrome est toujours coupée. Les 11 YAML sont dans rounds/ENV/CODE/sortie et
  rounds/T25/app_genere/screens (sha16 dans le commit). À coller, vérifier (vérificateur, aperçu de chaque écran) puis enregistrer.
- 00 h 55 : relecture indépendante des formules N6 (RELECTURE_N6.md) : 0 erreur bloquante, 0 probable ; suites C1, C2, C3, E1
  appliquées, E3 gardé ; YAML régénérés (fiche BU et Types changent ; sha dans TR6/A_COLLER.md). Liaison Chrome toujours coupée.
- 01 h 13 : liaison Chrome revenue. Les 11 écrans N6 collés dans Studio (différences de lignes reconstruites dans le navigateur, sha
  vérifiés : 11 sur 11 identiques aux YAML du dépôt). Vérificateur 0/0/0/9/0. **Enregistré 01 h 12.** N6 fini (collage), N7 :
  enregistrement fait ; pas de publication. Demande d'Anand (00 h 52) : tests de toute l'application par des agents métiers et des
  agents « naïfs », puis un rapport.
- 01 h 14 à 01 h 33 : parcours de toute l'appli en aperçu (aucune écriture, aucune publication), 71 captures, 32 constats
  (`rounds/TESTS/PARCOURS_CLAUDE.md`). 01 h 40 : huit testeurs lancés (cinq métiers, trois naïfs), consigne
  `rounds/TESTS/CONSIGNE.md`, résultats attendus dans `rounds/TESTS/agents/`. Rapport en cours : document « Rapport de tests MIHA ».
- 02 h 05 : les huit testeurs ont rendu leur rapport (139 constats bruts). Synthèse : 100 constats distincts, 2 bloquants
  (nombres faux écrits dans HEL-ISE ; journal relu par une colonne non indexée), 39 majeurs, 59 mineurs
  (`rounds/TESTS/SYNTHESE.md`). Rapport rédigé dans le document « Rapport de tests MIHA — 12 décembre 2026 ».
  Rien n'est corrigé ni publié : plan en cinq lots et cinq questions pour Anand.

## 12/12 matin
- 04 h 57 : Anand signale que le texte d'une ligne de Qualité s'efface au survol. Cause : dans les 11 écrans de
  l'Environnement, la zone cliquable est posée après son texte (au premier plan) avec un survol opaque (gPal.Survol).
  Même défaut sur les deux croix « Fermer » du tableau de bord des locaux. Correction : survol et appui translucides,
  comme dans les Locaux (miha.SURVOL, miha.APPUI), dans `env_tdb.bouton` et `t23_b.py` ; 43 zones, seules HoverFill et
  PressedFill changent. Dans Studio : code de chaque écran copié depuis Studio, ces deux propriétés remplacées,
  écran remplacé (12 écrans). Vérificateur 0/0/0/9/0, enregistré vers 05 h 45, survol vérifié en aperçu. Pas de publication.
- 06 h 11 : publication faite par Anand (version avec la correction du survol).
- 06 h 20 à 08 h 15 : lot de clôture de l'Environnement (accord d'Anand à 06 h 20). Constats R13, R14, R19, R28, R35, R37,
  R84 à R91 du rapport de tests. Code : `rounds/ENV/CODE/env_*.py` et `tools/miha.py` (App.Formulas : `EnvDonneesTest = true`,
  entrée « environnement » du menu prête, sans point orange). Relecture indépendante (`rounds/TESTS/RELECTURE_LOT_ENV.md`) :
  1 bloquant (App.Formulas à coller avant les écrans : fait), 5 probables corrigés (double arrêt de tabulation sur les cases de
  la coupe, titre de la tuile BU trop long, « (NA, TOUS…) » écrit en dur, accord « 1 types », 0 affirmé quand HEL-ISE n'est pas
  lu), et des points à surveiller en partie corrigés (accords restants, NbSites en sites distincts, date de décision neutre
  « Décision du … », « Calcul des contrôles… » dans le voile et dès le clic du tableau de bord, types utilisés sans classe).
  Générateur « Résultat : OK », verif_studio OK. Dans Studio : App.Formulas remplacé (texte identique au .fr généré, sha vérifié),
  puis les 12 écrans (11 Environnement et Scr_Pole) : code copié depuis Studio, opérations par propriété appliquées dans le
  navigateur (toutes appliquées, aucun écart), écran remplacé. Vérificateur 0/0/0/10/0 : un avertissement de performance de
  plus, « trop de contrôles » sur Scr_EnvCoupe (les deux zones de case ajoutées pour le Narrateur). **Enregistré vers 08 h 10.**
  Aperçu vérifié : bandeau « données de test », tuile BU (117, 2 BU hors coupe NA, TOUS), ligne B2, coupe (titre, clic, survol
  translucide), étage vers Locaux (site gardé), menu sans point orange. **Pas de publication.**
  Restent : décisions R11 (règle « Existe »), R39 (contraste), R30 (impression) ; points pour le propriétaire de Melina ;
  MAU absent de la Liste des sites ; écart 117/119 entre la tuile et les puces (BU hors coupe) ; phrase « Consommations et
  relevés de compteurs : en préparation » à confirmer par Anand.
- 08 h 26 à 09 h 30 : tests de l'Environnement demandés par Anand (« tous les tests possibles et imaginables, par des agents
  métiers »). Parcours réel en aperçu (41 captures, aucune écriture), données relues en lecture seule, huit testeurs métiers
  (environnement, prévention, logistique, infirmière cheffe, données, technique, direction, Power Apps) : 124 constats bruts,
  39 après dédoublonnage (1 B, 26 M, 12 m), aucun chiffre faux. Bloquant S01 : en métier Environnement, pôle puis site ouvre
  la coupe des Locaux, carte « Environnement » en dur « en préparation ». `rounds/TESTS/ENV2/`, rapport dans le document
  « Tests de l'Environnement MIHA — 12 décembre 2026 ». Rien corrigé, rien publié.
- 09 h 11 à 09 h 25 : questionnaire ; réponses d'Anand dans `rounds/DECISIONS.md` (section L) : lot 1 seul, maintenant.
- 09 h 30 à 11 h 25 : lot 1 de l'Environnement (navigation : S01 bloquant, S02, S28, carte de S03). Deux relectures
  (`rounds/TESTS/ENV2/RELECTURE_LOT1.md`, `RELECTURE_LOT1_BIS.md`). Collage des 14 écrans par opérations (11 Environnement,
  Scr_Site, Scr_Coupe, Scr_Pole). Écart au collage : Studio refuse `Navigate` dans le OnVisible de Scr_EnvEtage ; l'étage
  absent de Business Units reste sur l'écran vidé, avec message, la coupe par le fil d'Ariane. Vérificateur 0 erreur,
  Performances (10). **Enregistré vers 11 h 15.** 12 essais en aperçu réussis (`rounds/TESTS/ENV2/LOT1_ESSAIS.md`,
  captures L1_01 à L1_12). **Pas de publication.** Reportés : fil d'Ariane de S03, S04, n° 10, B3, B4.

## 12 au 13/12 nuit : Sécurité incendie, lot INC-1 (couche Extincteurs), codé et collé
- 23 h 28 : réponses d'Anand (DECISIONS N : scan hors MIHA, défauts confirmés, tailles lisibles, animation une fois, « tu peux coder »).
- 23 h 45 à 01 h 35 : cahier `rounds/INC/CODE/SPEC_INC1.md` ; tables A (formules, pôle, site, coupe) et B (accueil, étage, tournée) en
  parallèle ; revue croisée ; arbitrage (15 décisions) ; relecture indépendante (prêt avec corrections) ; corrections ; chaîne
  `t25_assemble.py` branchée (barrière, verif_studio, 7 essais OK). Lien `/home/claude/norah` -> miha recréé (absent du conteneur).
- 01 h 05 à 02 h 55 : Studio (Chrome d'Anand) : source Helora - Extincteurs ajoutée ; App.Formulas et 6 écrans collés (fichiers bruts
  copiés depuis GitHub, empreintes vérifiées) ; rail des 28 écrans par « Remplacer » (56 formules) ; 2 erreurs puis la coupe corrigées à
  la source et recollées ; vérificateur 0 erreur ; **enregistré à 02 h 50**, essais en aperçu réussis (`rounds/INC/CODE/ESSAIS_STUDIO.md`).
  **Pas de publication.**
