# T21, table A : module Projets, lot 2 (Pilotage, vue projet, mise à jour, export), tour 3 (version finale, à coller)

10 décembre 2026, nuit. Appli MIHA, dossier `/home/claude/norah`. Rien n'a été collé dans Studio, rien n'a été publié, aucune
écriture SharePoint n'a été faite. Les données des maquettes viennent de `rounds/T17/data/` et sont calculées par les formules du
YAML : aucun montant ni aucun compte n'est écrit à la main.

**Tour 3 (version finale)** : l'arbitrage `X/ARBITRAGE_2.md` (essai réel dans Studio et 9 décisions) et les remarques F16 à F24, D22
à D30 sont traités au §0 bis ; la confrontation avec B et les experts, et ce qui reste ouvert pour Anand, sont dans `CONFRONTATION.md`.
Le reste du document décrit la version finale ; les §2 et §3 gardent la réponse du tour 2.

Tour 2 : l'arbitrage `X/ARBITRAGE_1.md` est appliqué point par point (§2) ; chaque remarque des experts qui touche A (F1 à F15,
D1 à D21) et chaque constat de la revue de B (`B/REVUE_DE_A.md`, R1 à R11) a sa réponse, fait ou pourquoi non (§3) ; le contrat
pour B est complet, avec les signatures exactes (§4) ; le code de B est revu (`REVUE_DE_B.md`) et essayé avec A (§10).

## 0. Livrables (`rounds/T21/A/`)

| Fichier | Contenu |
|---|---|
| `t21_a.py` | v3 : `formules(en)` (couche de données et de calcul), `ecran(nom, yaml)` (textes de `Scr_ProjParam`), `nouveaux()` (`Scr_Projets`, `Scr_ProjMaj`), et pour B : `barre_vues(P, active)`, `lue_relire(P)` |
| `essai_a.py` | essai complet : « Résultat : OK » (§10) ; étape 10 : le dernier `t21_b.py` appliqué après A ; `--maquettes` rend les PNG v3 |
| `CONFRONTATION.md` | tour 3 : accords, désaccords restants avec B et les experts, ce que A reprend ; questions ouvertes pour Anand |
| `REVUE_DE_B.md` | revue croisée du code de B (tour 2) et résultat de l'essai d'intégration |
| `SPEC_FLUX_EXPORT.md`, `SPEC_FLUX_JUSTIFICATIF.md` | mis à jour (F6, F8, F11, D13) |
| `v3_a1…v3_a7*.png` | 17 maquettes finales 1366 × 768 rendues depuis le YAML (11 sombres, 6 claires), toutes regardées (§10.2) |
| `v2_*.png`, `a1…a7*.png` | maquettes des tours 2 et 1, gardées pour comparaison |

Commande : `python3 -B rounds/T21/A/essai_a.py` (environ 1 min, dont l'essai de B) ; `--maquettes` ajoute environ 1 min.

---

## 0 bis. Tour 3 : arbitrage 2 et dernières remarques

### Essai réel dans Studio (arbitrage 2)
- App.Formulas du tour 2 : 0 erreur après les deux corrections de données de l'arbitre. Types, fonctions `Void` et fonctions sans
  paramètre acceptés.
- **Fait** : `x.Description` remplacé par `x.'Description du justificatif'` (nom `SP['x_desc']`, lecture `XREC`) et dans
  `SPEC_FLUX_JUSTIFICATIF.md`. `Description` (native) n'est plus employée.

### Décisions 1 à 9
| # | Décision | Fait (A) |
|---|---|---|
| 1 | Une écriture par montant | montant d'un projet : `ProjMontant` partout chez A ; écart d'un projet : **`ProjEcartTexte(v, budget)`** (« +2 925 300 € · +19 502,0 % »), une seule fonction pour A (liste des points A et B, vue projet) et B (atlas, file) |
| 2 | Marqueur au lieu de l'orange | taux et jauge neutres ; à droite du nom de l'hôpital, **`ProjMarques(s)`** : « A 1 · B 2 · C 1 » (Kennedy), même couleur que les lettres du panneau, seulement en état prêt et sans point ouvert ; légende « A 1 : un projet de l'hôpital au point A · M€ TVAC arrondis, exact au survol » |
| 3 | Alléger | sous-titre court, le même sur les quatre écrans : « suivi budgétaire au 08/12/2026 · 70/119 suivis » (+ « · mise à jour dans MIHA le … » s'il y en a une) ; détail au survol (`ProjFraicheurDetail`) ; une ligne de méthode au pied ; « 62 projets sans budget » retiré ; phrases d'en-tête retirées ; points C et D : seule la colonne du nombre au tableau |
| 4 | Fraîcheur par portée | `ProjMajTexte(t)` et `ProjFraicheur(t)` ne lisent que le journal des projets de `t` (essai : une mise à jour à Jolimont n'apparaît pas sur Kennedy) |
| 5 | Rapprochement nuancé | suivi daté après le dernier changement journalisé : « À noter : Début — valeur probablement reprise du fichier de contrôle du 10/12/2026 (hors MIHA)… » ; même jour : « cas ambigu » ; pied : « n à vérifier » et « k probablement repris » comptés à part (`ProjHorsRepris`, `ProjNbHorsRepris`) ; question à Anand sur le canal d'entrée des montants |
| 6 | Contrôle d'export | `ProjControle` limité aux 23 indicateurs du modèle v2 ; les 6 du tour 2 attendent une v3 (SPEC §9) |
| 7 | « non calculé » en toutes lettres | déjà le cas chez A (panneau, liste, vue) |
| 8 | Total HELORA | déjà le cas chez A ; « 9 hôpitaux et entités » |
| 9 | D26, D27 | **D26** : sans point, la colonne « rapport par projet » est retirée ; intitulé sur deux lignes au plus (`CoupeTexte`), 60 caractères environ ; budget et montant comparé vides : une mention « budget et engagé non renseignés ». **D27** : point A → colonne engagé / budget ; point B → écart ; C et D → seulement le nombre |

### Remarques F16 à F24 (finance) et D22 à D30 (direction)
| # | Réponse |
|---|---|
| F16, D23 | **Fait** (décision 2). |
| F17 | **Fait** (décision 5) ; question 7 à Anand. |
| F18 | **Fait** (décision 4) ; B n'a rien à changer (il passe déjà `t`). |
| F19, D25 | Atlas : table B. A fournit `ProjMontant` et `ProjEcartTexte`. |
| F20 | **Fait** (décision 6) ; question 8 à Anand (v3 du modèle). |
| F21 | **Fait** : « arrondis, exact au survol » dans la ligne de méthode ; montants exacts au survol de chaque rapport (champ `X`). |
| F22 | **Fait** : après « Reprendre le suivi », « À savoir : pièce reprise du dernier suivi (fichier du 08/12/2026) : à n'employer que si les nouvelles valeurs viennent de ce fichier ». |
| F23 | **Fait** : plus aucune couleur sur les taux ; marqueurs seulement en état prêt (essai). |
| F24 | **Fait** pour A : une seule écriture de l'écart (`ProjEcartTexte`, € et %) ; « 1 à 0 € : point C » dans la ligne des estimations sans budget comparable ; vue projet « N° FM 24/3001202 · aussi porté par 000139 » (hors provisoires). |
| D22, D24 | **Fait** (décision 3). |
| D26, D27 | **Fait** (décision 9). |
| D28, D29 | Table B. |
| D30 | **Fait** : bouton d'export masqué sous un titre « Planning · projet … » (essai) ; « 1 à 0 € : point C » (avec F24). |

### Suivi de la revue de B (`B/REVUE_DE_A.md` §5)
R1 à R6, R8, R10 traités et vérifiés par B. R7 : plus de couleur du tout sur les taux (décision 2). R9 (« 00-0000000 ») et R11 (Patch
de toutes les colonnes) : questions à Anand (`CONFRONTATION.md`).

---

## 1. Profils et regards appliqués (tours 2 et 3)

Tour 3 : plus aucune couleur d'alerte (décision 2) ; le marqueur « A 1 · B 2 » écrit la lettre et le nombre, il ne repose pas sur la
couleur ; le sous-titre est court et le même sur les quatre écrans (décision 3) ; textes vérifiés dans leur cadre sur 17 états v3.


- **`code-architect`** : une seule source par donnée et par mot. Ce qui était calculé deux fois (A et B) est maintenant publié par A et
  consommé par B : la barre de vues et « Liste lue le … · Relire » (fonctions Python partagées), `ProjSites` et `ProjTableau` (avec
  `Retrait`), la fraîcheur (`ProjFraicheur`), le motif et l'ampleur d'un point d'attention (`ProjRegleMotif`, `ProjAmpleur`,
  `ProjOrdreRegle`), les formats (`ProjMontant`, `ProjPct`, `ProjEurSigne`). L'essai vérifie, sur le code réel de B, que B les emploie et
  ne les redéfinit pas. Écriture « annoncée avant » (R1) : aucune erreur après le Patch ne peut perdre le journal en silence.
- **`a11y-architect`** : aucune information portée par la seule couleur (marqueur écrit « A 1 » et légende sous le tableau) ; état et origine dits par
  le titre, le fil et la barre (D12) ; « non calculé » écrit, jamais un 0 ; nom accessible des lignes de la liste qui reprend les
  colonnes de la règle ; même ordre de lecture et mêmes mots partout ; textes vérifiés dans leur cadre sur 17 états.
- **`frontend-design-direction`** : la hiérarchie suit la décision (D1) : ce qui demande une décision en haut, la méthode en une ligne
  au pied (D2), les crans de phase gardés comme signature ; taux et jauges neutres, les lettres A à D seules portent la couleur
  des points d'attention (panneau, marqueurs, liste).
- **Contrôleur de gestion** : chaque taux montre sa base (F2) ; l'écart net est décomposé (F3) ; « non renseigné » et « 0 € » restent
  distincts ; la piste d'audit est protégée (F1, R1, F14) et rapprochable (F7).
- **Haute direction** : en 10 secondes, le haut du panneau dit combien de projets demandent une décision (A 3, B 10, C 2, D 13) et la
  date des chiffres (« suivi budgétaire au 08/12/2026 · 70/119 suivis » ; détail au survol : « … pour 69 projets, plus ancien pour 1,
  aucun pour 49 · aucune mise à jour dans MIHA »).

---

## 2. Arbitrage appliqué (ARBITRAGE_1, décisions 1 à 15)

| # | Décision | Ce qui est fait (A) |
|---|---|---|
| 1 | File visible par tous | `barre_vues` montre les 4 vues à tous ; seuls « Mettre à jour » et l'enregistrement dépendent de `gProjDroit` |
| 2 | Une barre, un `ProjSites` | `barre_vues(P, active, …)` et `lue_relire(P)` publiés ; `ProjSites` (HEL compris), `ProjTableau` (+ `Retrait`) ; B les importe (vérifié, §10) |
| 3 | Mots et formats uniques | montant d'un projet : `ProjMontant` (euros entiers) partout chez A ; agrégat : `ProjCourt` + n/N, montant exact au survol ; « non renseigné » partout (l'essai refuse « vide » affiché) ; libellés Budget TVAC, Estimation revue, Engagé, Facturé ; pied du tableau « M€ arrondis au centième, totaux sur les montants exacts (survol) » |
| 4 | Ordre du cycle | `ProjOrdre` : Faisabilité → Exécution, budget décroissant, vides, n° (clé texte exacte) ; B l'emploie |
| 5 | HEL · hors bassin | `ProjSites` : « HEL · hors bassin », sous-titre « entité du groupe » ; « Total HELORA » pour le total, le panneau et le fil ; « 9 hôpitaux et entités » ; « Groupe HELORA » n'apparaît plus (contrôlé) |
| 6 | Aucun seuil en dur | `Mes > 1` retiré ; marqueur par `ProjRegle` et le seuil lu (tour 3 : « A 1 · B 2 » au lieu de l'orange, décision 2 de l'arbitrage 2) ; « non calculé » au panneau, à la liste, à la vue (jamais 0, jamais « aucun projet ») |
| 7 | Panneau Groupe | points d'attention, puis montants, puis phases sur une ligne |
| 8 | Point ouvert | liste plate triée par ampleur, colonnes de la règle ; le tableau de gauche compte les projets du point par hôpital, les autres en gris |
| 9 | Bases, écart décomposé | « 57,5 % du budget » / « 18,16 M€ engagés sur 31,58 M€ de budget, 41 projets qui ont les deux » ; « écart net +5,74 M€ · +62,2 % de leur budget » / « 12 projets, budget 9,24 M€ · 11 hausses +6,22 M€ · 1 baisse −471 k€ » ; « Estimations sans budget comparable : 12, soit 4,58 M€ (11 sans budget, 1 à 0 €), hors de l'écart » |
| 10 | Date du suivi partout | `ProjFraicheur(t)` (même phrase sur les quatre écrans ; B l'emploie) ; d'où elle vient : `ProjFraicheurAide()` au survol |
| 11 | Export honnête | bouton « Exporter le classeur · bientôt », au pilotage seulement ; panneau « L'export du classeur n'est pas encore disponible dans MIHA… » ; ni « flux » ni « Journal des exports » à l'écran (contrôlé) |
| 12 | Vue ouverte depuis B | titre « Planning · projet 000210 », fil « Projets ⊢ Planning ⊢ 000210 », « Planning » actif dans la barre (un clic y ramène), une seule ligne marquée (Kennedy) |
| 13 | Journal en ajout seul | MIHA ne fait que créer (contrôle 6 de l'essai) ; « Journal non protégé » calculé et affiché ; droits SharePoint : tâche pour Anand (§12) |
| 14 | Saisie F5 | date du fichier requise pour « Contrôle budgétaire » ; « dernier suivi » dit sa colonne ; mise à jour MIHA datée par le journal |
| 15 | Studio | `ProjLimiteLignes = 2000` ; types et fonctions `Void` gardés |

---

## 3. Réponses aux remarques (fait, ou pourquoi non)

### 3.1 Expert finance (F1 à F15 ; les « 5 à traiter en premier » : F1 à F5)

| # | Réponse |
|---|---|
| **F1** (bloquant mise en service) | **Fait dans MIHA** : `gProjJournalLibre` = droit de modifier ou de supprimer dans le journal, lu à chaque chargement ; dans `Scr_ProjMaj`, « Journal non protégé : ce compte peut modifier ou supprimer des lignes du journal. Pour les encodeurs, le journal doit être en ajout seul (droit « Ajouter et lire » dans SharePoint). » ; « Qui écrit » dit « MIHA ne fait qu'ajouter des lignes au journal ». **Non fait** : l'avertissement dans `Scr_ProjParam` (écran de T20 : A n'y retouche que des textes ; à ajouter au lot suivant) ; les droits SharePoint et la vérification de l'historique des versions : tâche pour Anand, §12 étape 1. « Donnée fictive » est figée de fait quand le groupe n'a plus que « Ajouter et lire ». |
| **F2** | **Fait** : `ProjBase`, `ProjSommeComp`, `ProjBaseTexte` ; deuxième ligne sous chaque taux (base et nombre de projets) ; phrase « les quatre sommes portent sur des projets différents (n/N) : ne pas les soustraire » ; base dans l'info-bulle et le nom accessible de chaque ligne du tableau ; deux indicateurs ajoutés à `ProjControle` (SPEC export §6). |
| **F3** | **Fait** : écart net, % de leur budget, hausses et baisses (`ProjHausse`, `ProjBaisse`, `ProjNbHausse`, `ProjNbBaisse`) ; ligne des estimations sans budget comparable (`ProjEstimHors`) avec « Voir la file » vers « Budget à encoder », que B trie estimations d'abord ; indicateurs ajoutés au contrôle de l'export. |
| **F4** | **Fait** : colonnes de la règle (A budget, engagé, engagé − budget ; B budget, estimation, écart et % ; C budget et motif ; D N° FM et suivi) ; tri par ampleur (`ProjOrdreRegle`) ; mêmes lettres et mêmes textes chez B (`ProjRegleTitre`, `ProjRegleTexte`, `ProjRegleMotif`) ; le motif C suit `Projets.FactureSupEngage`. |
| **F5** | **Fait** : date du fichier requise pour « Contrôle budgétaire » ; alerte non bloquante « Fichier plus ancien que le dernier suivi du projet (08/12/2026) : vérifiez la pièce. » ; « Reprendre le suivi » remplit le fichier **et** sa date ; sous-titre `ProjFraicheur` (date, 69 / plus ancien 1 / aucun 49, dernière mise à jour dans MIHA) ; vue projet « Mise à jour dans MIHA : dernière le … ». **Non fait** : MIHA écrit « Suivi budgétaire au » (recommandation pour la question 1) : reste une question à Anand (décision 7, option prudente). |
| F6 | **Fait** chez A (panneau, liste, vue) et dans la SPEC (valeur vide pour une règle non calculable, « non calculé » imprimé) ; chez B : « n.c. » (vérifié). |
| F7 | **Fait** : `ProjHorsJournal(p)` et `ProjNbHorsJournal()` ; vue projet « À vérifier : Début — la liste diffère du dernier changement inscrit au journal (modifié hors MIHA, ou ligne de journal manquante). » ; pied du panneau « n projet(s) dont la liste diffère du journal : à vérifier » ; sans mise à jour MIHA, rien n'est vérifiable et le pied le dit (« Aucune modification enregistrée dans MIHA à ce jour »). Essai : Début changé directement dans la liste simulée → détecté. |
| F8 | **Fait** : « Données lues le » lu dans « Journal des exports » et affiché ; « Des montants ont changé depuis cet export (n changements) : relancez avant de diffuser. » ; SPEC : `ProjetsCharger(true)` avant `Run`, détail des dates de suivi, statut décidé par un nombre d'indicateurs en écart. |
| F9 | **Fait** : effacement d'un montant seulement avec « Correction d'encodage » ou « Révision de montant » ; « Changement de phase » ne couvre que la phase ; « Dates du projet » que Début et Fin ; « Contrôle budgétaire » et « Révision de montant » demandent un montant ; « À savoir » non bloquant : valeur effacée, budget de référence modifié, sortie des projets en cours. |
| F10 | **Fait** (arbitrage 1). |
| F11 | **Fait** : pied du panneau « mises à jour de montants sans justificatif : n sur m » (dès qu'une mise à jour de montant existe). Colonne « Déposé par » : recommandée dans la SPEC, question à Anand (colonne à créer). |
| F12 | Table B (onglets de contrôle). N° FM « 00-0000000 » : `ProjFmProvisoire` inchangé, question à Anand ; B emploie la même fonction. |
| F13 | **Fait** : `ProjMontant` pour un montant de projet ; `ProjPct` « #,##0.0 », espace insécable, « − » ; « non renseigné » partout ; note d'arrondi sous le tableau et montant exact au survol. B : atlas encore en k€ (B1 de `REVUE_DE_B.md`). |
| F14 | **Fait** : « Ancienne valeur » prise dans l'élément relu `f` au moment d'écrire (`AVANT_F`). |
| F15 | Table B (fait par B avec `ProjTableau`) ; A publie `Retrait`. |

### 3.2 Haute direction (D1 à D21 ; les « 5 à traiter en premier » : D9, D3, D1, D4, D7)

| # | Réponse |
|---|---|
| **D9** | **Fait** (arbitrage 1) : une barre, la même pour tous. |
| **D3** | **Fait** (arbitrage 6) : plus de rouge à 100 % ; orange seulement sur la ligne d'un hôpital qui a un projet au point A (engagé) ou B (écart), par la règle et son seuil ; légende sous le tableau ; essai : seuil A réglé à 50 % → aucun orange. Tubize reste orange (000068 est au point A) : c'est le point A, dit par la légende. **Tour 3** : plus aucune couleur ; Tubize porte « A 1 » à droite de son nom (décision 2 de l'arbitrage 2). |
| **D1** | **Fait** : points d'attention, montants, phases (une ligne de 30 px). |
| **D4** | **Fait** : colonnes de la règle ; point B : Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2 au tableau, les autres hôpitaux à 0 en gris. |
| **D7** | **Fait** pour A : « non renseigné » partout, euros entiers pour un projet (arbitrage 3, qui préfère un seul format à la proposition « compact dans les listes »), mêmes libellés. B : atlas (B1). |
| D2 | **Fait** : une ligne de méthode au pied ; règle et seuil gardés sous chaque point ; pied du journal calculé : « Aucune modification enregistrée dans MIHA à ce jour (2 lignes fictives d'essai, exclues). » ou « n mises à jour enregistrées dans MIHA, la dernière le … ». |
| D5 | **Fait** avec l'arbitrage 5 : « Total HELORA » (et non « Tous les hôpitaux », mot que B garde pour son filtre) ; « HEL · hors bassin » ; « 9 hôpitaux et entités ». |
| D6 | **Non fait comme proposé** : l'arbitrage 4 a retenu l'ordre du cycle (Faisabilité d'abord). À Jolimont, l'Exécution reste sous la ligne de flottaison ; la question 3 d'Anand reste ouverte (une seule ligne à changer dans `ProjOrdre`). |
| D8 | **Fait en partie** : « Voir la file » mène à « Budget à encoder » (`locFilOnglet: "budget"`, accepté par B). Le lien de la ligne « écart net » vers l'onglet « Écarts » n'est pas posé (la ligne est dans une galerie de quatre lignes de même forme) : au lot suivant, avec `locFilOnglet: "ecart"`. Onglets de B : lettres et mots de A. |
| D10 | **Fait** : haut commun (barre à 732, 68 ; « Liste lue le … · Relire » à 1100, 102 par `lue_relire` ; Paramètres à 1314, 68) ; export au pilotage seulement (arbitrage 11). |
| D11 | **Fait** : `ProjFraicheur`, employée par B. |
| D12 | **Fait** (arbitrage 12). |
| D13 | **Fait** : bouton et panneau sans « flux » ; « À vérifier » : « À ne pas diffuser avant vérification par un administrateur du module. » (question 4 à Anand) ; dépôt : « Le dépôt de fichiers depuis MIHA n'est pas encore disponible. » |
| D14 | **Fait** : seul l'état vide est marqué ; journal vide en une ligne (le reste au survol) ; « Afficher la ligne fictive (essai) » ; B ouvre la vue sur « Dates et suivi ». |
| D15 | **Fait** : à gauche, identité, fraîcheur, relecture, qui écrit (plus de valeurs en double) ; la nature d'abord, puis le fichier (« requis » seulement pour « Contrôle budgétaire ») ; trois puces. |
| D16 à D20 | Table B (D16 et D17 faits par B ; D20 : décalage KEN / CON fait par B). |
| D21 | **Fait** : en-tête « Points », fil « Point d'attention B », « Liste lue le ». |

### 3.3 Revue de A par B (`B/REVUE_DE_A.md`, R1 à R11)

| # | Réponse |
|---|---|
| R1 (HIGH) | **Fait** : les lignes du journal sont calculées (avant relu dans `f`) et posées dans `colProjAttente` avant le Patch du projet, puis retirées une à une quand elles sont écrites. Erreur avant ou pendant le Patch : lignes retirées, « rien n'a été écrit ». Erreur après : lignes en attente, bloquantes, « Réessayer le journal ». `UpdateIf` et `ProjOuvrir` ont chacun leur `IfError`. Essai : échec du Patch → rien en attente ; une ligne refusée → 1 en attente, puis réécrite. |
| R2 | **Fait** : liste « Point d'attention B non calculé : … Aucune liste n'est affichée à sa place. » ; vue projet « B : non calculé (réglage illisible) » (`ProjRegleNc`). |
| R3 | **Fait** : clés de tri texte exactes (`ProjOrdre`, `ProjOrdreRegle`). |
| R4 | **Fait** : `ProjOuvrir` construit puis remplace. |
| R5 | **Fait** : `gProjLu` seulement après une lecture réussie (essai : erreur → non posé). |
| R6 | **Fait** : en-tête des points d'attention « « MIHA - Paramètres » illisible : … » ; chaque règle « non calculé ». |
| R7 | **Fait** (arbitrage 6). |
| R8 | **Fait** : `ProjCouv(0, 0)` = « aucun projet ». |
| R9 | **Non fait** : question à Anand ; une seule définition (`ProjFmProvisoire`), employée par B. |
| R10 | **Fait**. |
| R11 | **Non fait** : un Patch champ par champ demande des enregistrements de formes différentes selon les champs changés (risque de type dans Studio). Les colonnes inchangées sont réécrites avec la valeur relue : à vérifier par Anand sur l'historique des versions d'un projet de test (§12 étape 7) ; si l'historique les montre comme changées, A fera un Patch par champ changé. |

---

## 4. Contrat pour B (signatures exactes ; syntaxe en-US)

**Règle d'usage** : B lit ces noms et ne les redéfinit pas. B n'écrit dans aucune collection ni variable de A, sauf `gProj`, par
`Set(gProj, Patch(gProj, {…}))`, et seulement après `ProjetsCharger(false)`, qui crée `gProj`. Tout nom ajouté par B commence par
`Pla`, `Atl` ou `Fil`. Un paramètre `TProj` reçoit un enregistrement de `colProj` tel quel (`ThisRecord` dans `Filter(colProj, …)`,
`Index(t, i)`), jamais un enregistrement venu d'`AddColumns`. L'essai d'A vérifie sur le code réel de B les noms marqués « B ».

### 4.1 Python (générateur, `t21_a.py`, importé par chemin)

```
barre_vues(P, active, x0=732, y0=68, actif_fx=None, clics=None) -> [contrôles]
    # P : préfixe de l'écran ("pla", "atl", "fil") ; active : "pilotage" | "atlas" | "planning" | "file"
    # 330 x 36 à (x0, y0) ; contrôles {P}_rectVues, {P}_rectVueActive, {P}_rectVueBarre, {P}_rectVueSep1..3, {P}_lblVue0..3, {P}_btnVue0..3
    # clic : Set(gProj, Patch(gProj, {Vue: <clé>})); Navigate(<écran>, ScreenTransition.None) ; vue active : aucune action
    # actif_fx, clics : réservés à Scr_Projets (vue d'origine d'un projet ouvert) ; B ne les passe pas                         [B : employé]
lue_relire(P, x=1100, y=102, relire='ProjetsCharger(true)') -> [contrôles]
    # {P}_lblLu « Liste lue le jj/mm/aaaa à hh:mm » (ou « Lecture en cours… », « Lecture impossible », « Liste non lue »),
    # {P}_lblRelire / {P}_btnRelire « Relire » ; au bout de la ligne du sous-titre (y 102), même endroit sur les 4 écrans            [B : employé]
SITES                       # [(code, nom, ville, bassin)] : la même liste que ProjSites (pour le générateur de B : codes hors carte)
```

### 4.2 Données (App.Formulas, collections, variables)

| Nom | Type | Contenu |
|---|---|---|
| `colProj` | table de `TProj` | `{ID, Num, FM, Intitule, Phase, Site, Bassin, Budget, Estim, Engage, Facture, Debut, Fin, SuiviAu, Source, Le}` ; montants Blank si vides, jamais 0 ; toutes les lignes « Projet » (clôturés compris) |
| `colProjJournal` | table | `{ID, ProjetId, Titre, Champ, Avant, Apres, Motif, Nature, MiseAJour, Fictif, DateFichier, DateEvt, Fichier, Site, Le, Par}` ; les 2000 dernières lignes, complétées par projet à l'ouverture d'une vue |
| `colProjJustif` | table | `{ID, ProjetId, Nom, Titre, Lien, MiseAJour, Nature, DateDoc, Desc, Le, Par}` |
| `colParam` | table | celle de `Scr_ProjParam` (T20) ; à lire par `ProjSeuil`, `ProjOui`, `ProjRegleOk` |
| `gProj` | enregistrement | `{Site: Text, Bassin: Text, Phase: Text, Regle: Text, Vue: Text}` ; créé par `ProjetsCharger` s'il est vide |
| `gProjEtat` | Text | `""`, `"lecture"`, `"pret"`, `"erreur"` ; aucun chiffre hors de `"pret"` |
| `gProjLu` | DateTime | heure de la dernière lecture **réussie** (vide tant qu'aucune n'a réussi) |
| `gProjErreur` | Text | raison de `"erreur"` (y compris la limite de 2000 lignes atteinte) |
| `gProjDroit` | Boolean | modifier « Liste des projets » **et** créer dans le journal |
| `gProjJournalLibre` | Boolean | ce compte peut modifier ou supprimer des lignes du journal (F1) |
| `gProjJournalErreur`, `gProjJustifErreur`, `gProjParamErreur` | Text | `""` ou raison ; ne bloquent pas les montants |
| `gProjJournalPartiel`, `gProjJustifPartiel` | Boolean | lecture limitée aux `ProjLimiteLignes` dernières lignes |
| `ProjLimiteLignes` | Number | `2000` (limite de lignes de l'appli, relevée dans Studio) |
| `ProjSites` | table | `{Ordre, Code, Nom, Ville, Bassin}` : CHJ Jolimont, CHL Lobbes, CHN Nivelles, CHT Tubize (Est) ; KEN Kennedy, CON Constantinople, CHW Warquignies, LNI Labo de Nimy (Ouest) ; HEL « HEL · hors bassin » (ville et bassin vides) [B] |
| `ProjTableau` | table | `{Type: "bassin" \| "site" \| "total", Code, Nom, Retrait: Boolean}` : Bassin Est, ses 4 hôpitaux (retrait), Bassin Ouest, ses 4 (retrait), HEL (sans retrait), Total HELORA [B] |
| `ProjPhases` | table | `{Rang, Nom}` : Faisabilité 1 … Exécution 4, Clôturé 5 |
| `ProjStatuts`, `ProjNatures`, `ProjRegles` | tables | `{Ordre, Value}` ; `{Ordre, Nom, Aide}` ; `{Lettre, Titre}` [B : `ProjRegles`] |
| `TProj`, `TProjs` | types | une ligne de `colProj`, une table de lignes |

### 4.3 Fonctions (signatures exactes)

```
// lectures (comportement)
ProjetsCharger(relire: Boolean): Void         // OnVisible de chaque écran : false ; « Relire » : true                     [B]
ProjOuvrir(idSp: Number): Void                // A seulement
ProjExportLire(): Void                        // A seulement
// phases, sites
ProjPhaseRang(phase: Text): Number            // 1 à 4 en cours, 5 Clôturé, 0 autre                                       [B]
ProjCrans(phase: Text): Number
ProjEnCours(phase: Text): Boolean                                                                                          // [B]
ProjCransSvg(phase: Text, allume: Text, eteint: Text): Text                                                               // [B]
ProjCransTexte(phase: Text): Text             // « Phase Exécution, 4 sur 4 »                                              [B]
ProjBassin(site: Text): Text                  // "Est", "Ouest", ""                                                       [B]
ProjSiteNom(site: Text): Text                 // « Jolimont », « HEL · hors bassin »                                       [B]
ProjSiteSous(site: Text): Text                // « CHJ · La Louvière », « entité du groupe »                               [B]
ProjJourDe(d: DateTime): Date
// formats (un seul format par sorte de valeur, arbitrage 3)
ProjMontant(v: Number): Text                  // montant d'un projet : « 1 167 650 € » ou « non renseigné »                [B]
ProjEur(v: Number): Text                      // « 1 167 650 € », « −470 700 € » (v non vide)
ProjEurSigne(v: Number): Text                 // « +2 925 300 € », « −470 700 € », « non calculable »                      [B]
ProjCourt(v: Number): Text                    // agrégat : « 38,48 M€ », « 642 k€ », « 541 € », « non renseigné »          [B]
ProjSigne(v: Number): Text                    // « +5,74 M€ », « −471 k€ », « non calculable »
ProjPct(x: Number): Text                      // 0,575 -> « 57,5 % » ; 195,02 -> « 19 502,0 % » ; « −34,5 % » ; vide -> « non calculable »
ProjPctSigne(x: Number): Text                 // « +403,2 % », « −34,5 % »
ProjPctSeuil(x: Number): Text                 // seuil lu : « 10 % », « illisible »
ProjCouv(n: Number, total: Number): Text      // « 13/25 renseignés », « 1/7 renseigné », « aucun projet »                 [B]
ProjDate(d: Date): Text                       // « 30/10/2026 » ou « non renseignée »                                      [B]
// R1 à R3 (sommes des renseignés, comparables : les deux montants et budget > 0)
ProjNb(t: TProjs, champ: Text): Number        // champ : "Budget" | "Estim" | "Engage" | "Facture"
ProjSomme(t: TProjs, champ: Text): Number     // Blank si aucun renseigné (jamais 0)
ProjComp(t: TProjs, champ: Text): TProjs
ProjNbComp(t: TProjs, champ: Text): Number
ProjTaux(t: TProjs, champ: Text): Number
ProjEcart(t: TProjs): Number
ProjBase(t: TProjs, champ: Text): Number      // Σ budget des comparables (base du taux, F2)
ProjSommeComp(t: TProjs, champ: Text): Number // Σ champ des comparables
ProjBaseTexte(t: TProjs, champ: Text): Text   // « 18,16 M€ engagés sur 31,58 M€ de budget, 41 projets qui ont les deux »
ProjNbHausse(t: TProjs): Number               // F3                                                                       [B : optionnel]
ProjHausse(t: TProjs): Number                 // Σ (estimation − budget) des hausses ; 0 si aucune ; Blank sans comparable
ProjNbBaisse(t: TProjs): Number
ProjBaisse(t: TProjs): Number                 // négatif
ProjEstimHors(t: TProjs): TProjs              // estimation renseignée, budget vide ou à 0 €                               [B : optionnel]
// points d'attention A à D
ProjSeuil(cle: Text): Number                  // Blank si illisible, ambigu (« 10 % ») ou hors limites
ProjOui(cle: Text): Boolean
ProjRegleOk(lettre: Text): Boolean            // calculable ; sinon « non calculé » / « n.c. », jamais 0                   [B]
ProjRegle(lettre: Text, p: TProj): Boolean                                                                                // [B]
ProjSignaux(p: TProj): Text                   // « A B »
ProjRegleTitre(lettre: Text): Text            // « Engagé supérieur au budget »                                            [B]
ProjRegleTexte(lettre: Text): Text            // règle et seuil lu : « estimation revue > budget + 10 %, seuil réglable »   [B]
ProjRegleNc(): Text                           // lettres non calculables : « B »
ProjAmpleur(lettre: Text, p: TProj): Number   // A engagé − budget ; B estimation − budget ; C montant en cause ; D Blank  [B]
ProjRegleMotif(lettre: Text, p: TProj): Text  // « budget à 0 € avec une estimation de 550 000 € », « facturé 75 208 € > engagé 68 456 € »,
                                              // « suivi budgétaire au 08/12/2026 » / « aucun suivi budgétaire » ; "" hors règle   [B]
ProjFinDepassee(p: TProj): Boolean            // « date à vérifier, ce n'est pas forcément un retard »                     [B]
ProjFmProvisoire(fm: Text): Boolean                                                                                       // [B]
// ordre (arbitrage 4)
ProjOrdre(t: TProjs): TProjs                  // phase du cycle, budget décroissant, budgets vides, n°                     [B]
ProjOrdreRegle(t: TProjs, lettre: Text): TProjs // ampleur décroissante, puis n°                                          [B]
ProjRangDans(t: TProjs, num: Text): Number
ProjPorteeNom(site: Text, bassin: Text, regle: Text): Text   // « Jolimont », « Bassin Est », « Point d'attention B · … », « Total HELORA »  [B : fil et titre]
// écart d'un projet (tour 3, arbitrage 2 décision 1) : la seule écriture d'un écart de projet, A et B
ProjEcartTexte(v: Number, budget: Number): Text // « +2 925 300 € · +19 502,0 % », « −470 700 € · −34,5 % », « non calculable »  [B]
                                              // point B : ProjEcartTexte(p.Estim, p.Budget) ; point A : ProjEcartTexte(p.Engage, p.Budget)
// marqueurs d'un hôpital (tour 3, décision 2)
ProjMarques(t: TProjs): Text                  // « A 1 · B 2 · C 1 » (points calculables, nombre > 0) ; "" sinon             [B : optionnel]
// fraîcheur (arbitrage 10 et 14 ; tour 3 : courte, par portée)
ProjSuiviTexte(t: TProjs): Text               // « suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 »
ProjMajTexte(t: TProjs): Text                 // sur les projets de t : « aucune mise à jour dans MIHA » / « dernière mise à jour dans MIHA le jj/mm/aaaa »
ProjFraicheur(t: TProjs): Text                // sous-titre des quatre écrans : « suivi budgétaire au 08/12/2026 · 70/119 suivis »
                                              // (+ « · mise à jour dans MIHA le jj/mm/aaaa » si une mise à jour MIHA touche t)  [B]
ProjFraicheurDetail(t: TProjs): Text          // détail pour l'info-bulle : ProjSuiviTexte(t) & " · " & ProjMajTexte(t)        [B : à mettre au survol]
ProjFraicheurAide(): Text                     // d'où viennent les dates (inchangée)                                          [B]
// rapprochement (F7 ; tour 3 : nuancé, F17)
ProjHorsJournal(p: TProj): Text               // champs dont la liste diffère du dernier changement journalisé
ProjJourJournal(p: TProj): Date               // jour du dernier changement journalisé (lignes réelles)
ProjHorsRepris(p: TProj): Boolean             // différence et suivi daté après ce jour : reprise probable du fichier de contrôle
ProjNbHorsJournal(): Number                   // différences à vérifier (hors reprises probables)
ProjNbHorsRepris(): Number                    // reprises probables
// saisie et journal (A seulement)
ProjLitMontant(s: Text): Number ; ProjLitDate(s: Text): Date ; ProjEtatSaisie(s: Text, typ: Text): Text ; ProjBrut(v: Number): Text ;
ProjBrutDate(d: Date): Text ; ProjBrutSaisie(s: Text, typ: Text): Text ; ProjValJournal(champ: Text, v: Text): Text
```

### 4.4 Navigation

- Ouvrir un projet depuis B : `Navigate(Scr_Projets, ScreenTransition.None, {locProjet: ThisItem.Num, locOnglet: "dates", locRetour: "planning"})`
  (`locOnglet` : `"dates"` (conseillé, D14) ou `"journal"` ; `locRetour` : `"planning"`, `"atlas"`, `"file"`). Titre, fil et barre
  disent l'origine ; « ‹ Planning » et « Planning » dans la barre y ramènent ; « Pilotage » ferme le projet. `gProj` n'est pas touché.
- Revenir au pilotage sans projet : `Navigate(Scr_Projets, ScreenTransition.None)` suffit (`OnHidden` de `Scr_Projets` vide
  `locProjet` et `locRetour`) ; le contexte `{locProjet: "", locOnglet: "", locRetour: ""}` de B est accepté.
- A ouvre la file sur un onglet : `Navigate(Scr_ProjFile, ScreenTransition.None, {locFilOnglet: "budget"})` (clé de `FilOnglets` de B).

---

## 5. Géométrie (x, y, l, h sur 1366 × 768)

### 5.1 `Scr_Projets` (321 contrôles)

| Zone | Position | Contenu |
|---|---|---|
| Titre | 72, 62, 640, 36 | « Pilotage par hôpital » ; projet ouvert depuis B : « Planning · projet 000210 » |
| Sous-titre | 72, 102, 1020, 20 | `ProjFraicheur(t)` seul, le même que sur les trois écrans de B ; au survol `ProjFraicheurDetail(t)` et `ProjFraicheurAide()` ; « TVAC » et le nombre de projets sont au panneau |
| Liste lue, Relire | 1100, 102, 250, 20 | `lue_relire` |
| Vues | 732, 68, 330, 36 | Pilotage 78 · Atlas 58 · Planning 82 · File de travail 112 ; vue active ou vue d'origine |
| Export | 1072, 68, 234, 36 | « Exporter le classeur · bientôt » ou l'état du jour |
| Paramètres | 1314, 68, 36, 36 | |
| Phases | 72, 122 ; onglets 120 à 696, h 30 | « Toutes 119 », « Faisabilité 26 »… |
| Tableau | 72, 160, 472, 592 | en-tête 40 ; 12 lignes de 44 ; nom de l'hôpital puis marqueur « A 1 · B 2 » (`ProjMarques`, sans point ouvert) ; point C ou D ouvert : seule la colonne du nombre ; légende sur une ligne sous la galerie |
| Panneau Total | 560, 160, 790, 592 | titre (578, 172) ; points d'attention (578, 228) et galerie (578, 254, 754, 160) ; montants (578, 422), en-têtes (578, 446), galerie (578, 464, 754, 176), lignes de 44 ; estimations sans budget comparable (578, 642) et « Voir la file » ; phases (578, 668, 754, 30) ; méthode, une ligne (578, 702) ; journal (578, 720, 754, 32) |
| Liste | titre (578, 172) ; bandeau des 4 montants (560, 230, 790, 58) ; en-têtes (560, 292) ; galerie (560, 317, 790, 433), lignes de 36 : crans 16, n° 60, site 114, intitulé sur deux lignes au plus. Sans point : budget 540 (92), montant comparé 634 (94), plus de colonne de rapport (D26). Point ouvert : colonnes 344 (96), 444 (96, ou 292 fusionnée pour C et D), 544 (192, écart `ProjEcartTexte` pour A et B), points 742 |
| Vue projet | barre (retour, « 16 / 25 », précédent, suivant) ; identité ; 4 montants (578, 288, 754, 62) ; rapports (578, 352) ; points du projet (578, 372) ; onglets (578, 396) ; contenu (578, 438, 754, 224) ; message (578, 666) ; pied (« Mettre à jour », « Déposer un justificatif », suivi) |
| Export | 934, 126, 416, 300 | sous la ligne du sous-titre |

### 5.2 `Scr_ProjMaj` (163 contrôles)

| Zone | Position | Contenu |
|---|---|---|
| Gauche | 72, 160, 472, 592 | identité, lieu ; « Fraîcheur » (suivi du projet, dernière mise à jour dans MIHA) ; « Valeurs relues le … » ; « Qui écrit » ; « Journal non protégé » si `gProjJournalLibre` |
| Formulaire | 560, 160, 790, 592 | nature (578, 228, 756, 68) ; fichier, date du fichier, date de l'événement, « Reprendre le suivi » (578, 320) ; alerte de date (578, 350) ; champs : 7 lignes de 34 dès y 388 ; motif (1032, 388, 300, 72) ; justificatif (1032, 462 à 552) ; trois puces (1032, 558) ; pied dès y 646 |

---

## 6. Textes exacts (principaux, sur les données réelles)

- Sous-titre (tour 3, identique sur les quatre écrans) : « suivi budgétaire au 08/12/2026 · 70/119 suivis » ; au survol :
  « suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 · aucune mise à jour dans MIHA » et l'origine
  des dates.
- Panneau : « Total HELORA » / « 119 projets en cours · 9 hôpitaux et entités » ; « Points d'attention » (l'en-tête ne parle que
  d'une erreur de lecture des réglages) ; « Montants TVAC » ; lignes au §2 (décision 9) ; « Estimations sans budget comparable : 12,
  soit 4,58 M€ (11 sans budget, 1 à 0 € : point C), hors écart » ; méthode : « Sommes des seuls montants renseignés (n/N), à ne pas
  soustraire · rapports si budget > 0 € · arrondis, exact au survol ».
- Tableau : légende « A 1 : un projet de l'hôpital au point A · M€ TVAC arrondis, exact au survol » (point A ou B ouvert : « M€ TVAC
  arrondis, exact au survol » ; point C ou D : aucune) ; marqueurs : CHJ « B 5 · D 4 », CHT
  « A 1 · D 3 », KEN « A 1 · B 2 · C 1 », CON « A 1 », CHW « C 1 · D 3 », HEL « D 1 ».
- Point B ouvert : « Point d'attention B · Estimation revue au-delà du budget » / « estimation revue > budget + 10 %, seuil réglable,
  trié par ampleur · 10 projets » ; 1re ligne « 000180 · 15 000 € · 2 940 300 € · +2 925 300 € · +19 502,0 % · B ».
- Hôpital ouvert sans point : budget, montant comparé ; si les deux manquent : « budget et engagé non renseignés » (une mention).
- Vue projet : « Engagé / budget 51,0 %    Facturé / budget 30,9 %    Écart estimation − budget non calculable » ; 000033 : « B ·
  Estimation revue au-delà du budget : estimation 850 000 € pour 168 922 € de budget » ; 000021 : « N° FM 24/3001202 · aussi porté
  par 000139 » ; journal vide : « Aucune modification enregistrée dans MIHA pour ce projet. » ; suivi daté après un changement
  journalisé : « À noter : … valeur probablement reprise du fichier de contrôle du … (hors MIHA) ».
- Mise à jour : « Fichier plus ancien que le dernier suivi du projet (08/12/2026) : vérifiez la pièce. » ; « Prêt à enregistrer.
  À savoir : 1 valeur effacée (Facturé TVAC) : non renseigné, jamais 0 €. » ; « À compléter : … la nature « Dates du projet » ne couvre
  que Début et Fin ».
- Export : « Exporter le classeur · bientôt » ; « L'export du classeur n'est pas encore disponible dans MIHA. Quand il le sera, ce
  bouton produira en une fois le classeur A4 et son PDF, pour tout le groupe, à votre nom. ».

## 7. États

| État | Ce qui s'affiche | Maquette |
|---|---|---|
| Chargement | « … » à la place des chiffres ; « Lecture en cours… » ; aucun marqueur | `v3_a6` |
| Erreur de lecture (ou 2000 lignes atteintes) | « Lecture impossible », raison, « — » au tableau, « Réessayer » ; `gProjLu` non posé | `v3_a6b` |
| Réglage illisible | règle « non calculé » au panneau, à la liste, à la vue ; marqueur de la règle absent ; en-tête des points avec l'erreur de lecture | essai |
| Point d'attention ouvert | liste de la règle, répartition par hôpital | `v3_a2b`, `v3_a2c` |
| Projet ouvert depuis B | titre, fil, barre de l'origine ; une ligne marquée ; pas de bouton d'export (D30) | `v3_a3c`, `v3_a3d` |
| Lecture seule | « Mettre à jour » absent ; dépôt présent | `v3_a3b`, `v3_a4b` |
| Saisie incomplète ou incohérente | « À compléter : … » (date du fichier, nature, effacement) | `v3_a4`, essai |
| Conflit, échec, journal incomplet | rien d'écrit ; ou lignes en attente et « Réessayer le journal » | essai |
| Liste différente du journal | « À vérifier : … » ou, si le suivi est daté après, « À noter : … probablement reprise » ; deux comptes au pied du panneau | essai |
| Export | pas encore disponible ; En cours, Prêt, À vérifier, Erreur (données lues le …, changé depuis) | `v3_a5`, `v3_a5b` (SIMULÉ), essai |

## 8. Calculs (formule et résultat sur `rounds/T17/data/`)

`t = Filter(colProj, ProjEnCours(Phase))` : 119. L'essai lit les totaux de référence dans les consignes, les recalcule en Python sans
aucune formule de MIHA, puis les fait calculer par le YAML : identiques.

| Indicateur | Formule | MIHA |
|---|---|---|
| Budget, Estimation, Engagé, Facturé | `ProjSomme`, `ProjNb` | 38 483 768 € 57/119 ; 19 558 928 € 24/119 ; 18 159 750 € 41/119 ; 5 123 562 € 45/119 |
| Écart net | `ProjEcart` ; base `ProjBase(t, "Estim")` | +5 744 718 € sur 12 ; base 9 235 510 € ; +62,2 % |
| Hausses, baisses | `ProjHausse`, `ProjBaisse` | 11 hausses +6 215 418 € ; 1 baisse −470 700 € |
| Sans budget comparable | `ProjEstimHors` | 12, 4 578 700 € (11 sans budget, 1 à 0 €) |
| Engagement, facturation | `ProjTaux`, `ProjBase` | 57,5 % sur 41 (base 31 580 111 €) ; 15,5 % sur 45 (base 33 113 111 €) |
| A, B, C, D | `CountIf(t, ProjRegle(l, ThisRecord))` | 3, 10, 2, 13 ; par hôpital : A Tubize, Kennedy, Constantinople ; B Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2 |
| Fraîcheur | `ProjSuiviTexte` | 08/12/2026 pour 69, plus ancien 1 (000110, 07/12), aucun 49 |

Ces valeurs sont celles que l'expert finance a recalculées de son côté (AVIS_FINANCE_1 §1).

## 9. Écritures (seulement `Scr_ProjMaj`, « Enregistrer »)

1. Contrôles : droit ; aucune ligne en attente ; « À compléter » vide (F5, F9).
2. Relecture de l'élément `f` : disparu → rien ; « Modifié » différent → conflit, rien n'est écrit, `colProj` mis à jour.
3. Lignes du journal construites, « Ancienne valeur » prise dans `f` (F14), puis **posées dans `colProjAttente`** (R1).
4. `Patch('Liste des projets', f, {…})` ; erreur → lignes retirées, « rien n'a été écrit ».
5. Chaque ligne : `Patch('Journal des modifications des projets', Defaults(…), {…})` sous `IfError` ; écrite → retirée de l'attente.
   Même « Mise à jour » `aaaammjj-hhmmss-nnn`, même nature, motif, fichier et date, date de l'événement, « Donnée fictive » = non.
6. `colProj` mis à jour depuis l'élément renvoyé (sinon relecture complète) ; `ProjOuvrir` relit le journal.

MIHA ne modifie ni ne supprime jamais une ligne du journal (contrôle 6 de l'essai : aucun autre Patch, aucun Remove).

---

## 10. Essai et maquettes

### 10.1 `essai_a.py` (« Résultat : OK »)

Dernier passage : **10/12/2026 à 02 h 07** (avec `--maquettes`), avec `t21_b.py` de B du 10/12 à 01 h 42 (sa dernière version) : « Résultat : OK ».

0. v9 régénéré en mémoire, identique. 1. Module appliqué : 17 écrans, YAML valides. 2. fxcheck et `to_fr` : 5 106 formules nouvelles ou
modifiées, 145 blocs d'App.Formulas. 3. 1 926 noms uniques ; préfixes ; contrat commun ; **contrat pour B : 36 noms définis** ;
`ProjLimiteLignes = 2000` ; « Groupe HELORA » absent. 4. IfError : 15 paires de même type. 5. Navigation. 6. Écritures : 3 Patch, dans
`Scr_ProjMaj` seulement. 7. Aucun des 32 nombres de référence écrit en dur. 8. Accessibilité.
9. Simulation (interprète de T20 B complété en mémoire) sur les données réelles : totaux, bases, hausses + baisses = écart net,
sous-titre court et détail au survol, ordre du panneau, marqueurs par hôpital égaux au calcul Python (et absents si le seuil A est
réglé à 50 % pour A, en lecture, ou quand un point est ouvert), Jolimont (ordre du cycle, budget décroissant, vides par n°, mention
unique « budget et engagé non renseignés », pas de colonne de rapport), vue 000021 (une seule ligne marquée, « aussi porté par »),
les quatre points ouverts (liste plate, ampleur, colonnes de la règle, `ProjEcartTexte` identique pour A et B, C et D réduits au
nombre), fraîcheur par portée (mise à jour à Jolimont absente de Kennedy), rapprochement nuancé (« À noter » si le suivi est daté
après, « cas ambigu » le même jour, deux comptes au pied), ouverture depuis le planning (titre, fil, barre, retour, pas d'export),
erreurs, lecture seule, réglage illisible (« non calculé » partout), export (pas encore disponible, quatre états, données lues le),
mise à jour (date du fichier requise, fichier plus ancien, natures incohérentes, effacement refusé, illisibles, « pièce reprise du
dernier suivi » après « Reprendre le suivi » puis retirée si le fichier change (F22), conflit, échec sans attente, journal incomplet
puis complété) ; sur les 17 états des maquettes : textes qui tiennent, aucun mot interdit à l'écran
(« vide » pour une valeur, « Groupe HELORA », « flux », « Journal des exports ») ; texte retouché de `Scr_ProjParam` qui tient.
10. **Intégration avec B** (dernier `t21_b.py`, 10/12 à 01 h 42) : B s'applique après A (20 écrans), noms uniques, fxcheck sur 6 110 formules
de B, navigation, barre de vues identique, contrat employé ; A + B : totaux de A inchangés, barre vers les trois écrans de B, **même
sous-titre sur `Scr_Projets` et les trois écrans de B** (« suivi budgétaire au 08/12/2026 · 70/119 suivis », décision 3) ;
`essai_b.py --avec-a` : **Résultat : OK**. Aucun échec dû à B ; constats dans `REVUE_DE_B.md`.

### 10.2 Maquettes v3 (17, rendues à 02 h 08 depuis le YAML final, regardées)

| Fichier | Ce qu'elle montre |
|---|---|
| `v3_a1_pilotage_total_sombre`, `v3_a1b_…_clair` | pilotage groupe : sous-titre court ; Total HELORA, points A 3 · B 10 · C 2 · D 13 en tête, montants avec bases et écart décomposé, « 1 à 0 € : point C », phases sur une ligne, méthode en une ligne ; marqueurs « B 5 · D 4 » (Jolimont), « A 1 · B 2 · C 1 » (Kennedy), « D 1 » (HEL) ; taux neutres |
| `v3_a2_hopital_jolimont_sombre` | hôpital ouvert : ordre du cycle, euros entiers, budget et engagé seuls, « budget et engagé non renseignés » en une mention, intitulés sur deux lignes au plus, plus de colonne de rapport (D26) |
| `v3_a2b_point_attention_B_sombre` | point B ouvert : 000180 « +2 925 300 € · +19 502,0 % » (`ProjEcartTexte`) en tête ; tableau : colonne écart, Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2 ; aucun marqueur |
| `v3_a2c_point_attention_C_clair` | point C ouvert : seul le nombre au tableau (D27) ; motifs chiffrés |
| `v3_a2d_bassin_ouest_execution_facture_sombre` | bassin Ouest en exécution, facturé / budget : taux neutres |
| `v3_a3_vue_projet_000021_journal_fictif_sombre` | vue projet, journal avec la ligne fictive affichée (bloc FICTIF), « N° FM 24/3001202 · aussi porté par 000139 » |
| `v3_a3b_point_B_000033_justificatifs_lecture_seule_clair` | depuis le point B : justificatifs, motif chiffré, lecture seule |
| `v3_a3c_depuis_planning_000210_dates_sombre` | « Planning · projet 000210 », fil, « Planning » actif, Kennedy seule marquée, dates, pas de bouton d'export (D30) |
| `v3_a3d_depuis_file_000021_dates_clair` | « File de travail · projet 000021 », onglet « Dates et suivi » (« non renseignée », source du suivi, « Mise à jour dans MIHA : aucune ») |
| `v3_a4_mise_a_jour_000021_controle_budgetaire_sombre` | mise à jour : nature d'abord, fichier et date « requis », « Reprendre le suivi » et « À savoir : pièce reprise… » (F22) |
| `v3_a4b_depot_justificatif_000208_lecture_seule_sombre` | « Le dépôt de fichiers depuis MIHA n'est pas encore disponible. » |
| `v3_a5_export_bientot_sombre`, `v3_a5b_export_pret_SIMULE_clair` | export pas encore disponible ; « Classeur prêt » lu dans une ligne **simulée** (« texte simulé », liens `exemple.invalid`) |
| `v3_a6_etat_lecture_sombre`, `v3_a6b_etat_erreur_lecture_clair` | chargement (aucun marqueur) ; lecture impossible |
| `v3_a7_clavier_focus_kennedy_sombre` | focus clavier sur Kennedy |

Les maquettes sont rendues avec la police du navigateur (plus large que Segoe UI) : un texte qui tient ici tient dans Studio.

---

## 11. Risques

| Risque | Mesure |
|---|---|
| Types d'UDF, fonctions `Void`, UDF sans paramètre (`ProjRegleNc()`, `ProjNbHorsJournal()`, `ProjNbHorsRepris()`) | essai de Studio du 10/12 à 01 h 35 (App.Formulas du tour 2) : types, `Void` et UDF sans paramètre acceptés, 0 erreur ; les fonctions ajoutées au tour 3 suivent les mêmes formes |
| UDF qui lit une collection ou une variable (`colParam`, `colProjJournal`, `gProjJournalErreur`) | déjà le cas au tour 1 (`ProjSeuil`) ; si Studio refuse, passer la collection en paramètre |
| Calcul répété | `ProjNbHorsJournal()` parcourt le journal réel (0 ligne aujourd'hui, 2000 au plus) ; tableau à 12 lignes recalculé au changement de phase ou de point ; à mesurer (moniteur) |
| Taille | `Scr_Projets` 219 Ko de YAML, 320 contrôles ; `Scr_ProjMaj` 134 Ko, 163 ; App.Formulas +24 Ko |
| Écriture non transactionnelle | écriture annoncée (R1) ; les lignes en attente sont perdues si l'appli est fermée avant « Réessayer » : le rapprochement (F7) le révèle ensuite |
| Noms affichés SharePoint (« Données lues le », « Date de l’événement »…) | tous dans `SP` (`t21_a.py`), un seul endroit |
| Marqueurs du tableau | `ProjMarques(s)` compte quatre règles par ligne d'hôpital (12 lignes) : calcul léger sur 119 projets ; masqués pendant la lecture et quand un point est ouvert |
| Pourcentage d'écart très grand (« +19 502,0 % ») | une seule écriture (décision 1) ; tri sur les euros ; question 1 à Anand (`CONFRONTATION.md`) |

## 12. Ce que l'arbitre et Anand doivent faire

1. **Avant l'ouverture aux encodeurs (F1, arbitrage 13)** : dans « Journal des modifications des projets », créer un niveau
   « Ajouter et lire » (sans Modifier ni Supprimer), l'attribuer au groupe Suivi budgétaire ; Modifier et Supprimer aux seuls
   administrateurs ; vérifier que l'historique des versions est actif sur le journal et sur « Liste des projets ». Contrôle : un compte
   encodeur ne voit plus « Journal non protégé » dans `Scr_ProjMaj`.
2. Générateur : `B.formules(A.formules(M20.formules()))` ; écrans `bloc(B.ecran(n, A.ecran(n, y)))`, puis `A.nouveaux()`, `B.nouveaux()`
   (c'est ce que fait l'étape 10 de l'essai).
3. Sources : « Journal des modifications des projets », « Exports MIHA », « Journal des exports » : déjà dans l'appli (arbitre, 01 h 35) ;
   « Description du justificatif » renommée côté SharePoint.
4. Coller App.Formulas (FR), puis les écrans de B, `Scr_ProjMaj`, `Scr_Projets`, `Scr_ProjParam`.
5. Essais à deux comptes (encodeur, lecteur) : pilotage, point B, 000021, une mise à jour sur un projet de test, conflit, lecture seule.
6. Plus tard : les flux (`SPEC_FLUX_EXPORT.md` §6, `SPEC_FLUX_JUSTIFICATIF.md` §6).
7. Sur le projet de test : regarder l'historique des versions après une mise à jour d'un seul champ (R11).

## 13. Décisions prises sans Anand (option la plus prudente)

1. Mise à jour sur un écran à part (`Scr_ProjMaj`) ; droit = modifier la liste **et** créer au journal.
2. Lecture qui atteint 2000 lignes = erreur, aucun total.
3. Seuil illisible ou ambigu : « non calculé », jamais une valeur supposée ; budget 0 € avec une estimation : règle fixe.
4. MIHA ne touche ni « Suivi budgétaire au » ni « Source du suivi » (question 1) ; la mise à jour MIHA est datée par le journal.
5. Écriture annoncée avant le Patch ; aucune nouvelle mise à jour tant que le journal est incomplet.
6. Effacer un montant : seulement par « Correction d'encodage » ou « Révision de montant ».
7. Aucune couleur d'alerte au tableau : marqueur écrit « A 1 · B 2 » par les règles et leurs seuils (arbitrage 2, décision 2) ;
   suivi daté après un changement journalisé : « À noter », pas « À vérifier » (décision 5).
8. Ordre du cycle partout (arbitrage 4).
9. « Total HELORA » pour le total ; « HEL · hors bassin » pour l'entité (arbitrage 5).
10. Classeur « à vérifier » : « À ne pas diffuser avant vérification par un administrateur du module » (question 4).
11. « Journal non protégé » affiché dans `Scr_ProjMaj` à tout compte qui peut modifier ou supprimer dans le journal, administrateurs
    compris : vrai pour eux aussi.
12. Pas de lien de la ligne « écart net » vers la file dans ce tour (D8) ; « Voir la file » mène à « Budget à encoder ».

## 14. Questions à poser à Anand (rien n'est bloqué)

La liste à jour du tour 3, courte et numérotée, est dans `CONFRONTATION.md` §5.

---

## Résumé (10 lignes)

1. Tour 3 livré : `t21_a.py` v3 (à coller), `essai_a.py` (« Résultat : OK »), `CONFRONTATION.md`, SPEC à jour, 17 maquettes `v3_` regardées.
2. Studio : `x.'Description du justificatif'` remplace `x.Description` (lecture et SPEC) ; App.Formulas du tour 2 : 0 erreur chez l'arbitre.
3. Une écriture par montant : `ProjMontant` par projet, `ProjEcartTexte` (€ et %) pour l'écart, partagée et employée par B.
4. Plus d'orange : marqueur « A 1 · B 2 · C 1 » à côté du nom (`ProjMarques`), taux neutres, rien pendant la lecture.
5. Allègement : sous-titre court identique sur les quatre écrans (« suivi budgétaire au 08/12/2026 · 70/119 suivis »), détail au survol.
6. Fraîcheur par portée (`ProjMajTexte(t)`) ; rapprochement nuancé (« À noter : … probablement reprise », « cas ambigu »).
7. `ProjControle` limité aux 23 indicateurs du modèle v2 ; « non calculé » partout ; « Total HELORA » ; D26, D27, D30 faits.
8. Contrat pour B : 36 noms (signatures §4.3), dont `ProjEcartTexte`, `ProjFraicheurDetail`, `ProjMarques`, `ProjPorteeNom`.
9. Intégration avec le dernier `t21_b.py` (01 h 42) : 20 écrans, même sous-titre, essai de B avec la vraie couche A : OK.
10. Ouvert pour Anand (10 questions courtes, `CONFRONTATION.md` §5) : canal des montants, droits du journal, % d'écart, ordre, modèle v3.
