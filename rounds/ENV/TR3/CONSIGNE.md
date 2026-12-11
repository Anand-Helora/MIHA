# ENV — Tables rondes du 11/12/2026 (soir), demande d'Anand

Demande (18 h 34) : « concernant la colonne [type de BU], fais une table ronde. [...] pour les classes et type de déchets,
lance une table ronde également. »

Deux tables rondes, deux tours chacune :
- **TR-A « Type de BU »** : faut-il une colonne « type de BU » (ou équivalent), ce qu'elle contient, où elle vit, comment
  elle est remplie, ce que MIHA en fait (couverture attendue des flux par type de BU, alerte « BU de soins sans B2 »…).
- **TR-B « Classes et types de déchets »** : catalogue Melina-Type (12 types), colonne « Classe réglementaire » (ClasseReg),
  classes A / B1 / B2 / Hors AGW 1994 pour chaque type, types manquants éventuels, et ce que MIHA affiche.

## Règles (non négociables, celles d'Anand)
- Tout en français, sans emoji. **Rien d'inventé** : chaque affirmation réglementaire cite sa source (texte, article,
  date) ; ce qui n'est pas sûr est marqué « à valider » ; ce qui relève d'Anand ou du responsable environnement est posé
  en question, pas tranché.
- Aucune écriture dans SharePoint (Melina-*, Helora - Business Units, HEL-ISE) : les membres proposent, Anand décide.
  Pas d'écriture dans des fichiers Excel. Aucun nom de personne affiché dans MIHA.
- MIHA (Power Apps) reste en lecture seule sur Melina. Limite constatée : l'écran Scr_EnvTdb a 114 contrôles de premier
  niveau ; à 121 le vérificateur signale « trop de contrôles ». Ne pas proposer d'alourdir le tableau de bord.
- Données de test (fictives) dans Melina pour l'instant ; un seul site renseigné (CHJ, Jolimont).

## À lire
- `rounds/ENV/TR3/DONNEES_TR3.md` (relevé REST de ce soir, à jour).
- `rounds/ENV/DONNEES.md`, `TRAME_CADRAGE.md`, `TRAME_DECISION.md`, `AVIS_CONSEILLER.md`, `P1_A_metier.md`,
  `P1_B_donnees.md`, `P1_C_powerapps_ux.md`, `P2_*.md` (cadrage déjà fait : ne pas refaire, partir de là).
- `rounds/DONNEES_REELLES.md` (pôles, sites, HEL-ISE : colonnes Service, Nom du Département…).
- Code des écrans : `rounds/ENV/CODE/env_*.py` (tableau de bord, coupe, fiches, qualité, points, propositions).

## Tour 1 (chaque membre, un fichier `rounds/ENV/TR3/<TR>_T1_<membre>.md`, 120 lignes au plus)
Avis argumenté, propositions numérotées, questions pour Anand numérotées, sources citées.
## Tour 2 (un fichier `rounds/ENV/TR3/<TR>_SYNTHESE.md`)
Confrontation des avis du tour 1 : accords, désaccords tranchés ou laissés à Anand, liste finale des propositions
(ce que fait MIHA, ce qui serait à faire dans Melina ou dans les Business Units par leurs responsables), questions pour Anand.
