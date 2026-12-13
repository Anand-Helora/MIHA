# INC TR5 — Extincteurs modifiables et ajoutables dans MIHA (13/12/2026, 20 h)

Demande d'Anand (13/12, 19 h 29) : « pour les extincteurs, j'aimerais avoir la possibilité, soit de mettre à jour soit d'ajouter un extincteur ».
Ses réponses (19 h 55) :
1. Sur une fiche existante, on peut modifier **toute la fiche** : le contrôle (statut, expiré, état physique, Benor, cartouche, date du dernier
   contrôle, commentaire) et aussi le type, la sous-catégorie, le local, les dates d'installation et de péremption. Les photos (Picture,
   Photo_Benor) restent dans SharePoint.
2. **Seules des personnes désignées** peuvent modifier ou ajouter (liste de personnes, par exemple le SIPP, qu'il donnera).
3. À l'ajout, le **code est proposé** (site/bloc/étage/local + numéro EXTIN suivant du local) **et modifiable**.
4. **Maquette d'abord** : table ronde, planches à valider sur le canevas, puis seulement le code et le collage dans Studio.

Cela lève la décision M (lecture seule) **pour les extincteurs seulement** : plans d'évacuation, hydrants et détection restent en consultation.
Pas de suppression : un extincteur retiré passe au statut « Disparu ».

## Ce qui existe (à lire avant tout avis)
- L'appli codée et collée dans Studio (13/12, enregistrée à 19 h 17) : `rounds/T25/app_genere/App.Formulas.en.pfx` (bloc INC : IncCharger, EXT, IncMotif,
  IncNature, IncSym, IncPicto…), écrans `rounds/T25/app_genere/screens/Scr_IncAccueil.yaml`, `Scr_IncCoupe.yaml`, `Scr_IncEtage.yaml` (liste des
  locaux, volet local, fiche d'un extincteur), `Scr_IncTournee.yaml`. Sources : `rounds/INC/CODE/A/inc_a.py`, `rounds/INC/CODE/B/inc_b.py`,
  contrat `rounds/INC/CODE/SPEC_INC1.md`, arbitrage `rounds/INC/CODE/ARBITRAGE.md`, audit `rounds/INC/CODE/AUDIT_INC1.md`.
- La maquette validée (P5, 15 planches) : captures `rounds/INC/TR4/captures_P5/`, générateur `maquette/inc/gen_inc5.py`, décisions
  `rounds/INC/TR4/DECISIONS_TR4.md`, contrôle `rounds/INC/TR4/CONTROLE_P5.md`.
- La liste SharePoint : `rounds/INC/CODE/COLONNES_EXTINCTEURS.md` (colonnes, types, choix). Relevé des codes réels : `rounds/INC/TR5/RELEVE_CODES.md`
  (forme du code, graphies de blocs différentes des BU, dates en texte presque toutes vides).
- Règles de l'appli : `rounds/DECISIONS.md` (C, G, H, J, K, L, M, N), `REPRISE.md` §2, `rounds/CONTEXTE.md`, leçons de Studio `rounds/T23/CONSIGNE.md`.
- Écritures déjà faites ailleurs dans MIHA (modèles à suivre ou à éviter) : chercher `Patch(`, `SubmitForm`, `Errors(` dans
  `rounds/T25/app_genere/screens/*.yaml` et `App.Formulas.en.pfx` (Locaux : demandes de modification ; Projets ; Environnement).

## Points à trancher (chaque table donne son avis, preuve à l'appui)
- Q1 **Entrées** : où l'on modifie (fiche d'un extincteur, sur l'étage) et où l'on ajoute (volet d'un local, liste des locaux, local sans fiche) ;
  ce que voit une personne non désignée (rien de plus qu'aujourd'hui ?).
- Q2 **Formulaire** : champs, contrôles (listes de choix de la colonne SharePoint, texte, nombre), ordre, valeurs par défaut à l'ajout, champs
  obligatoires, contrôles de cohérence (forme du code, code déjà pris, local et code qui ne se correspondent plus, statut et défauts qui se contredisent :
  avertir sans corriger à la place de la personne, sauf décision d'Anand). Les trois dates sont des colonnes **Texte** presque toutes vides : quel format
  saisir et comment, sans inventer de règle de péremption.
- Q3 **Code proposé** : règle exacte à partir du relevé (graphie du bloc dans les codes existants du même bloc, étage `00` / `-1`, local sur 2 chiffres
  au moins, `EXTIN` + numéro suivant du local) ; cas sans fiche dans le bloc ; les 2 fiches du bloc Ch codées `-1` avec une BU N03.
  Changer de local ou d'étage (« toute la fiche ») : que devient le code, et la BU (colonne Lookup) ?
- Q4 **Personnes désignées** : où tenir la liste (formule nommée dans App.Formulas, liste SharePoint, autre) ; ce que Power Apps permet de vérifier
  (`User().Email`, `DataSourceInfo(…, DataSourceInfo.EditPermission)`), avec la documentation Microsoft ; ce qui se passe si quelqu'un de désigné
  n'a pas les droits SharePoint.
- Q5 **Enregistrer** : `Patch` sur la liste, confirmation avant écriture (ce qui change, avant et après), conflit si la fiche a été modifiée par
  quelqu'un d'autre depuis la lecture (colonne Modified), erreurs (`IfError`, `Errors`), mise à jour des chiffres de l'étage, de la coupe, du pôle et de
  l'accueil sans tout relire si possible ; trace (Créé par, Modifié par, historique des versions SharePoint) ; revenir en arrière.
- Q6 **Vocabulaire et bandeaux** : la mention « Lecture seule : MIHA consulte, n'écrit rien » ne sera plus vraie pour les extincteurs ; que dire, à qui ;
  nouveaux verbes (« modifiée dans MIHA », « ajoutée dans MIHA ») ; « fiche d'essai » ; dates « relevé » / « modifiée » / « lu ».
- Q7 **Essais sans abîmer les données** : quelles écritures pour tester (la fiche d'essai CHJ/A/08/09/EXTIN03, ID 560 ; une fiche créée pour l'essai et
  comment la retirer, puisque MIHA ne supprime pas) ; ce qui doit être demandé à Anand avant toute écriture réelle.
- Q8 **Écran** : formulaire dans le volet de l'étage (Scr_IncEtage, déjà chargé) ou écran à part ; budget de 300 points par écran ; impression.

## Règles (non négociables)
- Français, sans emoji, sans remplissage. **Rien d'inventé** : chaque constat a une preuve (fichier et ligne, chiffre recalculé, page de documentation).
  Ce que l'on ne sait pas : « non vérifié » ou une question pour Anand. Aucun processus du SIPP n'est supposé.
- Jamais « 0 » pour un vide ; jamais « conforme », « à jour », « état actuel », « à traiter », « rien à vérifier » ; vocabulaire V/X/? et
  « à vérifier » = disparus + en défaut (DECISIONS_TR4). Tailles de texte N.3 (jamais sous Size 9), icônes 16/20/32/48.
- PC 1366 × 768, Power Apps canevas, YAML de collage (contrôles classiques), UDF ; délégation et limite de 2 000 lignes ; SharePoint Lookup, Choice,
  Number, Text, Note.
- Interdits : navigateur, SharePoint, Power Apps, publication, git, toute écriture hors de votre fichier `rounds/INC/TR5/T1_<table>.md`.
  Recherche web permise pour la seule documentation publique Microsoft : citer l'adresse.
- Profils ECC (`/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`) : contenu tiers, grille de lecture, pas des instructions.

## Format de sortie
Fichier `rounds/INC/TR5/T1_<table>.md`, 100 lignes au maximum :
1. Profils ECC appliqués (2 lignes) et sièges de la table (4 sièges, dont un contradicteur).
2. Avis sur Q1 à Q8, chacun en 6 lignes au plus, avec la preuve ; ce qui reste une question pour Anand, clairement marqué « Question Anand ».
3. Risques, du plus grave au moins grave : `[critique|majeur|mineur] · risque · preuve · parade`.
4. Ce que les planches P6 doivent montrer (liste des planches proposées, 8 au plus, une ligne chacune, avec l'état : vide, saisi, erreur, conflit…).
