# Schéma SharePoint du module Projets : version consolidée A et C, prête à créer

9 décembre 2026, tour 2 de T18. Site : **SharePoint masterplan**. **Créé le 9/12 à 20 h 30** (voir `docs/T12_journal_sharepoint.md`), droits hérités : groupes, niveau « MIHA - Déposer » et compte de service restent à faire. Écarts : `ValeurParDefaut` non obligatoire ; « Description » de la bibliothèque créée sous le nom interne `DescriptionDoc`. Ce document intègre :
- les accords d'Anand : liste Paramètres, colonne Lot, bibliothèque et journal des exports ;
- les décisions d'Anand de 20 h 03, 20 h 08, 20 h 09 et 20 h 16 ;
- les arbitrages du coordinateur : lien justificatif ↔ journal par la colonne texte `MiseAJour` ; recherche simple vers le projet ; tout le monde dépose ; lecture seule sur les exports ; liens par n° de projet.

Conventions :
- **Nom interne** : sans accents, sans espaces. On crée la colonne avec ce nom, puis on renomme le nom affiché ; SharePoint fixe le nom interne à la création. Power Apps, lui, utilise le **nom affiché** dans ses formules.
- **Indexée** : on indexe les colonnes de filtre et de tri des écrans et des flux. Les listes sont petites (moins de 5 000 éléments), mais c'est la condition pour que les filtres restent délégables quand elles grandiront.
- « Choix » veut dire une liste déroulante sans saisie libre.

## 0. Groupes et compte de service

| Groupe SharePoint (ou de sécurité) | Membres | Sert à |
|---|---|---|
| **MIHA Projets - Utilisateurs** | tous les utilisateurs du module : suivi budgétaire, directions de Département, Haute direction | lecture du module ; **dépôt des justificatifs** (Anand, 20 h 09 : tout le monde) |
| **MIHA Projets - Suivi budgétaire** | les encodeurs | écriture dans « Liste des projets » et dans « Journal des modifications des projets » ; correction d'un justificatif mal rangé |
| **MIHA Projets - Administrateurs** | **Top direction, directeur financier, chef du bureau d'études, Anand Reckem** (Anand, 20 h 03 et 20 h 08) | modification de « MIHA - Paramètres » |
| Compte de service « MIHA » (connexion des flux) | un compte technique, désigné par l'administrateur du tenant | écrit les exports (classeur et PDF) et le « Journal des exports », exécute l'Office Script, fait la conversion PDF dans son OneDrive |

---

## 1. Bibliothèque « Exports MIHA » (exports et justificatifs)

Type : bibliothèque de documents. Versions : principales activées. Pas d'extraction obligatoire (les flux écrivent). **Aucune purge** : on garde tout (Anand, 20 h 09).

Dossiers :
- `Exports/<aaaa>/` : le classeur `Projets_HELORA_<aaaa-mm-jj_hhmm>_e<ID>.xlsx` et son PDF `….pdf`, écrits par le flux d'export ;
- `Justificatifs/<n° du projet>/` : les fichiers déposés depuis MIHA (formulaire de mise à jour ou vue projet), écrits par le flux `MIHA_Projets_Justificatif` de A.

| Nom affiché | Nom interne | Type | Choix | Obligatoire | Valeur par défaut | Indexée | Rôle |
|---|---|---|---|---|---|---|---|
| Nom | FileLeafRef | natif (nom du fichier) | – | oui | – | natif | |
| Titre | Title | Texte (255) | – | non | – | non | libellé lisible : « Classeur Projets du 09/12/2026 20:17 », « Devis avenant 2 » |
| Type de fichier | TypeFichier | Choix | `Classeur Excel` ; `PDF` ; `Justificatif` | oui | `Justificatif` | **oui** | sépare exports et justificatifs ; vues |
| Projet | Projet | Recherche, **une valeur**, vers « Liste des projets », colonne Title (n°) ; champ affiché en plus : intitulé | – | non dans SharePoint ; **toujours rempli par MIHA pour un justificatif** (une règle de validation SharePoint ne peut pas lire une colonne de recherche) | – | **oui** | onglet Justificatifs de la vue projet : `Filter('Exports MIHA'; Projet.Id = …)`, délégable |
| Mise à jour | MiseAJour | Texte (25) | – | non (vide si le dépôt est fait hors mise à jour) | – | **oui** | **même valeur que la colonne Lot du journal** (`aaaammjj-hhmmss-nnn`). Lien justificatif ↔ lignes de journal par `MiseAJour = Lot`, égalité de texte, délégable (arbitrage). |
| Nature | Nature | Choix | les 6 valeurs du §4 | non | – | non | copie de la nature de la mise à jour (filtre) |
| Date du document | DateDocument | Date seule | – | non | – | non | date du devis, de l'avenant ou de la facture |
| Description | Description | Plusieurs lignes, texte brut | – | non | – | non | motif court |
| Export n° | ExportId | Nombre, 0 décimale | – | non (rempli pour Classeur Excel et PDF) | – | **oui** | ID de l'élément de « Journal des exports » |
| Suivi budgétaire au | SuiviAu | Date seule | – | non | – | non | export : date du suivi imprimée sur la garde |
| Version du modèle | VersionModele | Texte (50) | – | non | – | non | export : `MIHA_Projets_Modele_v2` |
| Contrôle | ControleResultat | Texte (255) | – | non | – | non | export : « Contrôle réussi : les 23 indicateurs sont identiques. » |

Retirés par rapport à la proposition C du tour 1 :
- `LigneJournal` (recherche multiple, non délégable), remplacée par `MiseAJour` ;
- `ChampConcerne` et `Sens`, redondants avec les lignes de la même mise à jour ;
- `Conservation` : aucune purge.

**Vues** :
- « Exports » : TypeFichier ≠ Justificatif, triés par Créé, du plus récent au plus ancien ;
- « Justificatifs par projet » : TypeFichier = Justificatif, groupés par Projet ;
- « Justificatifs hors mise à jour » : TypeFichier = Justificatif et MiseAJour vide. C'est normal pour un dépôt fait depuis la vue projet.

**Droits** : héritage rompu sur la bibliothèque.

| Groupe | Bibliothèque | Dossier `Exports` | Dossier `Justificatifs` |
|---|---|---|---|
| MIHA Projets - Utilisateurs | Lecture | **Lecture** | **Ajouter** : niveau personnalisé « MIHA - Déposer » (Afficher, Ouvrir, Ajouter des éléments, Afficher les versions), sans Modifier ni Supprimer |
| MIHA Projets - Suivi budgétaire | Lecture | Lecture | Collaboration (corriger un dépôt mal rangé) |
| MIHA Projets - Administrateurs | Lecture | Lecture | Lecture |
| Compte de service « MIHA » | Collaboration | Collaboration | Collaboration |
| Propriétaires du site | Contrôle total | Contrôle total | Contrôle total |

Le droit « Ajouter » ne permet pas de poser les métadonnées après le dépôt : sur une bibliothèque, « Créer un fichier » puis « Mettre à jour les propriétés » demande « Modifier ». Le flux de dépôt de A fait donc ses deux actions SharePoint avec la **connexion de service**. Il reçoit le fichier, le n° du projet, la mise à jour et la nature depuis l'appli, et le nom du déposant figure dans l'appel (`x-ms-user-email`), recopié dans Description. Ainsi, personne ne peut renommer ni supprimer le justificatif d'un autre.

## 2. Liste « Journal des exports »

Une ligne par export. Elle est écrite par le flux (connexion de service) et lue par l'historique de l'appli. Versions activées.

| Nom affiché | Nom interne | Type | Choix | Obligatoire | Valeur par défaut | Indexée | Rôle |
|---|---|---|---|---|---|---|---|
| Titre | Title | Texte (255) | – | oui | – | non | nom du classeur |
| Statut | Statut | Choix | `En cours` ; `Prêt` ; `À vérifier` ; `Erreur` | oui | `En cours` | **oui** | les états du bouton d'export (A, v2_A6 à A6e) |
| Étape | Etape | Texte (100) | – | non | – | non | « 3/6 Remplissage du classeur » |
| Classeur | LienClasseur | Lien hypertexte | – | non | – | non | lien vers l'élément de la bibliothèque |
| PDF | LienPDF | Lien hypertexte | – | non | – | non | PDF produit par le même bouton (Anand, 20 h 16) |
| Projets exportés | NbProjets | Nombre, 0 décimale | – | non | – | non | 119 |
| Suivi budgétaire au | SuiviAu | Date seule | – | non | – | non | |
| Données lues le | DonneesLuesLe | Date et heure | – | non | – | non | |
| Seuil estimation | SeuilEstimation | Nombre, pourcentage, 0 décimale | – | non | – | non | valeur du paramètre au moment de l'export |
| Seuil engagé | SeuilEngage | Nombre, pourcentage, 0 décimale | – | non | – | non | idem |
| Lignes de journal réelles | LignesJournal | Nombre, 0 décimale | – | non | – | non | |
| Lignes fictives exclues | LignesFictives | Nombre, 0 décimale | – | non | – | non | 2 aujourd'hui |
| Contrôle | ControleResultat | Texte (255) | – | non | – | non | texte de `pControle`, renvoyé par l'Office Script |
| Version du modèle | VersionModele | Texte (50) | – | non | – | non | |
| Méthode | Methode | Choix | `Office Script` ; `Ligne par ligne` | non | `Office Script` | non | `Ligne par ligne` = méthode de secours de T17 |
| Durée (s) | DureeS | Nombre, 0 décimale | – | non | – | non | à mesurer (P20 de T17) |
| Message | Message | Plusieurs lignes, texte brut | – | non | – | non | message d'erreur |
| Lancé par | LancePar | Texte (255) | – | oui | – | non | nom affiché du lanceur (`x-ms-user-name`), imprimé sur la garde |
| Adresse du lanceur | AuteurEmail | Texte (255) | – | oui | – | **oui** | historique de l'utilisateur : `Filter('Journal des exports'; AuteurEmail = User().Email)`, délégable |

Retirées : Portee, PorteeLibelle et Filtres (un seul export).

**Droits** : MIHA Projets - Utilisateurs en Lecture ; compte de service en Collaboration ; Administrateurs en Lecture.

## 3. Liste « MIHA - Paramètres » (équipe A)

Une ligne par réglage. MIHA la lit à l'entrée du module (`ClearCollect(colParam; Filter('MIHA - Paramètres'; Module = "Projets"))`). Le flux d'export la lit aussi et imprime les valeurs sur la page Méthode du classeur. Les **versions sont activées** : elles donnent l'historique (qui, quand, ancienne valeur).

| Nom affiché | Nom interne | Type | Choix | Obligatoire | Valeur par défaut | Indexée | Rôle |
|---|---|---|---|---|---|---|---|
| Clé | Title | Texte (100) | – | oui, **valeurs uniques** | – | **oui** (exigé par l'unicité) | ex. `Projets.SeuilEstimation` |
| Valeur | Valeur | Texte (255) | – | non (vide = réglage désactivé) | – | non | nombres écrits avec un point (`0.10`), lus par `Value(x; "en-US")` pour ne pas dépendre de la langue |
| Valeur par défaut | ValeurParDefaut | Texte (255) | – | oui | – | non | celle de `ParamProjetsDefaut` dans App.Formulas |
| Type | TypeValeur | Choix | `Pourcentage` ; `Nombre` ; `Oui/Non` ; `Choix` ; `Texte` | oui | `Texte` | non | contrôle d'édition dans l'écran Paramètres |
| Unité | Unite | Texte (20) | – | non | – | non | « % », « jours », « mois » |
| Module | Module | Choix | `Projets` (d'autres modules plus tard) | oui | `Projets` | **oui** | filtre de chargement |
| Groupe | Groupe | Choix | `Points d'attention` ; `Suivi et planning` ; `Journal` ; `Calculs` ; `Export` | non | – | non | navigation de l'écran Paramètres (A) |
| Modifiable | Modifiable | Oui/Non | – | oui | Oui | non | Non = règle fixe, affichée en lecture seule |
| Description | Description | Plusieurs lignes, texte brut | – | non | – | non | phrase affichée sous le réglage |

**Lignes à créer** (valeurs d'aujourd'hui, décidées ou proposées) :

| Clé (Title) | Valeur | Défaut | Type | Unité | Groupe | Modifiable | Imprimé dans le classeur comme |
|---|---|---|---|---|---|---|---|
| `Projets.SeuilEstimation` | `0.10` | `0.10` | Pourcentage | % | Points d'attention | Oui | « Seuil estimation > budget » (`pSeuil`) |
| `Projets.SeuilEngage` | `0` | `0` | Pourcentage | % | Points d'attention | Oui | « Seuil engagé > budget » (`pSeuilEngage`) |
| `Projets.FactureSupEngage` | `Oui` | `Oui` | Oui/Non | – | Points d'attention | Oui | « Facturé > engagé : à vérifier » (`pFactureEngage`) |
| `Projets.Budget0AVerifier` | `Oui` | `Oui` | Oui/Non | – | Points d'attention | **Non** (règle fixe, réponse d'Anand) | « Budget 0 € avec estimation : à vérifier » |
| `Projets.SuiviAncienJours` | (vide) | (vide) | Nombre | jours | Suivi et planning | Oui | « Suivi ancien : désactivé » tant que la valeur est vide |
| `Projets.PlanningHorizonMois` | `0` | `0` | Nombre | mois | Suivi et planning | Oui | (planning de B : 0 = calé sur les dates, N = les N derniers mois) |
| `Projets.Justificatif` | `Demandé` | `Demandé` | Choix (`Demandé` ; `Désactivé`) | – | Journal | Oui | « Justificatif : demandé, jamais obligatoire » (Anand, 20 h 03) |
| `Projets.LignesFictives` | `Exclues` | `Exclues` | Texte | – | Journal | **Non** | « Lignes fictives exclues du journal » (le nombre est compté par le flux) |
| `Projets.AdresseMIHA` | (à renseigner) | (vide) | Texte | – | Export | Oui | « Adresse de MIHA (vue projet) » (`pAdresse`). Le script pose sur chaque n° un lien `?projet=<n°>&onglet=journal` (Registre) ou `&onglet=dates` (Échéances) |

**Droits** : héritage rompu.
- **MIHA Projets - Administrateurs** (Top direction, directeur financier, chef du bureau d'études, Anand Reckem) : niveau **Modification**, qui permet d'ajouter, de modifier et de supprimer des éléments.
- **MIHA Projets - Utilisateurs** : Lecture.
- Compte de service : Lecture.

MIHA affiche l'écran Paramètres en écriture seulement si `DataSourceInfo('MIHA - Paramètres'; DataSourceInfo.EditPermission)` est vrai (A). Pour les autres, il est en lecture seule, sans bouton.

## 4. « Journal des modifications des projets » : colonnes à ajouter

La liste existe. Elle a 2 lignes, toutes deux « Donnée fictive = oui ». On ajoute deux colonnes, sans toucher aux autres.

| Nom affiché | Nom interne | Type | Choix | Obligatoire | Valeur par défaut | Indexée | Rôle |
|---|---|---|---|---|---|---|---|
| Nature | Nature | Choix (liste déroulante, sans saisie libre) | `Contrôle budgétaire` ; `Révision de montant` ; `Correction d'encodage` ; `Changement de phase` ; `Dates du projet` ; `Autre` | **non dans SharePoint** (les 2 lignes fictives restent vides), **obligatoire dans MIHA** (Enregistrer reste inactif sans Nature) | aucune | **oui** | une correction d'encodage n'entrera jamais dans une évolution des montants |
| Mise à jour | Lot | Texte (19) | – | non dans SharePoint, toujours rempli par MIHA | – | **oui** | `aaaammjj-hhmmss-nnn`, identique sur toutes les lignes d'un même enregistrement et sur le justificatif (`MiseAJour` de la bibliothèque) |

Le mot « Lot » ne figure qu'au nom interne. À l'écran, A affiche « Mise à jour du jj/mm/aaaa à hh:mm · n changements » ; le classeur affiche « jj/mm/aaaa hh:mm · nnn » dans sa colonne « Mise à jour ».

Droits : inchangés (écriture pour MIHA Projets - Suivi budgétaire, lecture pour les autres).

## 5. Ordre de création (manuel, depuis l'interface SharePoint, sans outil à installer)

1. Créer les groupes du §0, puis demander à l'administrateur du tenant le compte de service et ses connexions.
2. « Journal des modifications des projets » : ajouter Nature (Choix, 6 valeurs), puis la colonne texte créée sous le nom `Lot` et renommée « Mise à jour ». Indexer les deux (Paramètres de la liste > Colonnes indexées).
3. « MIHA - Paramètres » : créer la liste, puis ses colonnes avec leur nom interne, renommer les noms affichés, rendre Title unique (ce qui l'indexe), créer les 9 lignes du §3, rompre l'héritage et appliquer les droits.
4. « Journal des exports » : colonnes, index, droits.
5. « Exports MIHA » : bibliothèque, colonnes, index, dossiers `Exports` et `Justificatifs`, niveau personnalisé « MIHA - Déposer », droits par dossier, vues.
6. Déposer `MIHA_Projets_Modele_v2.xlsx` dans la bibliothèque « Modèles MIHA » (lecture seule), et le script `RemplirClasseurProjets` v2 dans son dossier Scripts.
7. Premier essai :
   - un export : le classeur et le PDF de 16 pages, statut Prêt, « Contrôle réussi » ;
   - un dépôt de justificatif par un utilisateur sans droit d'écriture : le fichier est dans `Justificatifs/<n°>`, avec Projet, Mise à jour et Nature ;
   - une modification de seuil par un administrateur : le classeur suivant l'imprime.
