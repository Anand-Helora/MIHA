# T21, table A : module Projets, lot 2 (Pilotage, vue projet, mise à jour, export), tour 2

10 décembre 2026, nuit. Appli MIHA, dossier `/home/claude/norah`. Rien n'a été collé dans Studio, rien n'a été publié, aucune
écriture SharePoint n'a été faite. Les données des maquettes viennent de `rounds/T17/data/` et sont calculées par les formules du
YAML : aucun montant ni aucun compte n'est écrit à la main.

Tour 2 : l'arbitrage `X/ARBITRAGE_1.md` est appliqué point par point (§2) ; chaque remarque des experts qui touche A (F1 à F15,
D1 à D21) et chaque constat de la revue de B (`B/REVUE_DE_A.md`, R1 à R11) a sa réponse, fait ou pourquoi non (§3) ; le contrat
pour B est complet, avec les signatures exactes (§4) ; le code de B est revu (`REVUE_DE_B.md`) et essayé avec A (§10).

## 0. Livrables (`rounds/T21/A/`)

| Fichier | Contenu |
|---|---|
| `t21_a.py` | v2 : `formules(en)` (couche de données et de calcul), `ecran(nom, yaml)` (textes de `Scr_ProjParam`), `nouveaux()` (`Scr_Projets`, `Scr_ProjMaj`), et pour B : `barre_vues(P, active)`, `lue_relire(P)` |
| `essai_a.py` | essai complet : « Résultat : OK » (§10) ; étape 10 : le dernier `t21_b.py` appliqué après A ; `--maquettes` rend les PNG v2 |
| `REVUE_DE_B.md` | revue croisée du code de B (profils `code-architect`, `a11y-architect`) et résultat de l'essai d'intégration |
| `SPEC_FLUX_EXPORT.md`, `SPEC_FLUX_JUSTIFICATIF.md` | mis à jour (F6, F8, F11, D13) |
| `v2_a1…v2_a7*.png` | 21 maquettes 1366 × 768 rendues depuis le YAML (15 sombres, 6 claires), toutes regardées (§10.2) |
| `a1…a7*.png` | maquettes du tour 1, gardées pour comparaison |

Commande : `python3 -B rounds/T21/A/essai_a.py` (environ 1 min, dont l'essai de B) ; `--maquettes` ajoute environ 1 min.

---

## 1. Profils et regards appliqués (ce qui a changé au tour 2)

- **`code-architect`** : une seule source par donnée et par mot. Ce qui était calculé deux fois (A et B) est maintenant publié par A et
  consommé par B : la barre de vues et « Liste lue le … · Relire » (fonctions Python partagées), `ProjSites` et `ProjTableau` (avec
  `Retrait`), la fraîcheur (`ProjFraicheur`), le motif et l'ampleur d'un point d'attention (`ProjRegleMotif`, `ProjAmpleur`,
  `ProjOrdreRegle`), les formats (`ProjMontant`, `ProjPct`, `ProjEurSigne`). L'essai vérifie, sur le code réel de B, que B les emploie et
  ne les redéfinit pas. Écriture « annoncée avant » (R1) : aucune erreur après le Patch ne peut perdre le journal en silence.
- **`a11y-architect`** : la couleur d'alerte n'est jamais seule (lettre du point et légende sous le tableau) ; état et origine dits par
  le titre, le fil et la barre (D12) ; « non calculé » écrit, jamais un 0 ; nom accessible des lignes de la liste qui reprend les
  colonnes de la règle ; même ordre de lecture et mêmes mots partout ; textes vérifiés dans leur cadre sur 21 états.
- **`frontend-design-direction`** : la hiérarchie suit la décision (D1) : ce qui demande une décision en haut, la méthode en une ligne
  au pied (D2), les crans de phase gardés comme signature, l'orange réservé aux points d'attention (lettres A à D et rapports qui en
  contiennent).
- **Contrôleur de gestion** : chaque taux montre sa base (F2) ; l'écart net est décomposé (F3) ; « non renseigné » et « 0 € » restent
  distincts ; la piste d'audit est protégée (F1, R1, F14) et rapprochable (F7).
- **Haute direction** : en 10 secondes, le haut du panneau dit combien de projets demandent une décision (A 3, B 10, C 2, D 13) et la
  date des chiffres (« suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 · aucune mise à jour dans
  MIHA »).

---

## 2. Arbitrage appliqué (ARBITRAGE_1, décisions 1 à 15)

| # | Décision | Ce qui est fait (A) |
|---|---|---|
| 1 | File visible par tous | `barre_vues` montre les 4 vues à tous ; seuls « Mettre à jour » et l'enregistrement dépendent de `gProjDroit` |
| 2 | Une barre, un `ProjSites` | `barre_vues(P, active, …)` et `lue_relire(P)` publiés ; `ProjSites` (HEL compris), `ProjTableau` (+ `Retrait`) ; B les importe (vérifié, §10) |
| 3 | Mots et formats uniques | montant d'un projet : `ProjMontant` (euros entiers) partout chez A ; agrégat : `ProjCourt` + n/N, montant exact au survol ; « non renseigné » partout (l'essai refuse « vide » affiché) ; libellés Budget TVAC, Estimation revue, Engagé, Facturé ; pied du tableau « M€ arrondis au centième, totaux sur les montants exacts (survol) » |
| 4 | Ordre du cycle | `ProjOrdre` : Faisabilité → Exécution, budget décroissant, vides, n° (clé texte exacte) ; B l'emploie |
| 5 | HEL · hors bassin | `ProjSites` : « HEL · hors bassin », sous-titre « entité du groupe » ; « Total HELORA » pour le total, le panneau et le fil ; « 9 hôpitaux et entités » ; « Groupe HELORA » n'apparaît plus (contrôlé) |
| 6 | Aucun seuil en dur | `Mes > 1` retiré ; orange seulement sur une ligne d'hôpital qui a un projet au point A (engagé) ou B (écart), par `ProjRegle` et le seuil lu ; facturé : jamais ; « non calculé » au panneau, à la liste, à la vue (jamais 0, jamais « aucun projet ») |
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
| **D3** | **Fait** (arbitrage 6) : plus de rouge à 100 % ; orange seulement sur la ligne d'un hôpital qui a un projet au point A (engagé) ou B (écart), par la règle et son seuil ; légende sous le tableau ; essai : seuil A réglé à 50 % → aucun orange. Tubize reste orange (000068 est au point A) : c'est le point A, dit par la légende. |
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
ProjPorteeNom(site: Text, bassin: Text, regle: Text): Text   // « Jolimont », « Bassin Est », « Point d'attention B · … », « Total HELORA »
// fraîcheur (arbitrage 10 et 14)
ProjSuiviTexte(t: TProjs): Text               // « suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 »
ProjMajTexte(): Text                          // « aucune mise à jour dans MIHA » / « dernière mise à jour dans MIHA le jj/mm/aaaa »
ProjFraicheur(t: TProjs): Text                // les deux, séparés par « · » : sous-titre des quatre écrans                  [B]
ProjFraicheurAide(): Text                     // d'où viennent les dates : info-bulle du sous-titre                          [B]
// rapprochement (F7)
ProjHorsJournal(p: TProj): Text               // champs dont la liste diffère du dernier changement journalisé
ProjNbHorsJournal(): Number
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

### 5.1 `Scr_Projets` (320 contrôles)

| Zone | Position | Contenu |
|---|---|---|
| Titre | 72, 62, 640, 36 | « Pilotage par hôpital » ; projet ouvert depuis B : « Planning · projet 000210 » |
| Sous-titre | 72, 102, 1020, 20 | « 119 projets en cours · montants TVAC · » + `ProjFraicheur` |
| Liste lue, Relire | 1100, 102, 250, 20 | `lue_relire` |
| Vues | 732, 68, 330, 36 | Pilotage 78 · Atlas 58 · Planning 82 · File de travail 112 ; vue active ou vue d'origine |
| Export | 1072, 68, 234, 36 | « Exporter le classeur · bientôt » ou l'état du jour |
| Paramètres | 1314, 68, 36, 36 | |
| Phases | 72, 122 ; onglets 120 à 696, h 30 | « Toutes 119 », « Faisabilité 26 »… |
| Tableau | 72, 160, 472, 592 | en-tête 40 ; 12 lignes de 42 ; pied d'arrondi et de couleur (88, 707, 440, 43) |
| Panneau Total | 560, 160, 790, 592 | titre (578, 172) ; points d'attention (578, 228) et galerie (578, 254, 754, 160) ; montants (578, 422), en-têtes (578, 446), galerie (578, 464, 754, 176), lignes de 44 ; estimations sans budget comparable (578, 642) et « Voir la file » ; phases (578, 668, 754, 30) ; méthode (578, 702) ; journal (578, 720, 754, 32) |
| Liste | titre (578, 172) ; bandeau des 4 montants (560, 230, 790, 58) ; en-têtes (560, 292) ; galerie (560, 317, 790, 433), lignes de 31 : crans 16, n° 60, site 114, intitulé 114 ou 156 à 340, colonnes 344 (96), 444 (96, ou 292 fusionnée pour C et D), 544 (192), points 742 |
| Vue projet | barre (retour, « 16 / 25 », précédent, suivant) ; identité ; 4 montants (578, 288, 754, 62) ; rapports (578, 352) ; points du projet (578, 372) ; onglets (578, 396) ; contenu (578, 438, 754, 224) ; message (578, 666) ; pied (« Mettre à jour », « Déposer un justificatif », suivi) |
| Export | 934, 126, 416, 300 | sous la ligne du sous-titre |

### 5.2 `Scr_ProjMaj` (163 contrôles)

| Zone | Position | Contenu |
|---|---|---|
| Gauche | 72, 160, 472, 592 | identité, lieu ; « Fraîcheur » (suivi du projet, dernière mise à jour dans MIHA) ; « Valeurs relues le … » ; « Qui écrit » ; « Journal non protégé » si `gProjJournalLibre` |
| Formulaire | 560, 160, 790, 592 | nature (578, 228, 756, 68) ; fichier, date du fichier, date de l'événement, « Reprendre le suivi » (578, 320) ; alerte de date (578, 350) ; champs : 7 lignes de 34 dès y 388 ; motif (1032, 388, 300, 72) ; justificatif (1032, 462 à 552) ; trois puces (1032, 558) ; pied dès y 646 |

---

## 6. Textes exacts (principaux, sur les données réelles)

- Sous-titre : « 119 projets en cours · montants TVAC · suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun
  pour 49 · aucune mise à jour dans MIHA ».
- Panneau : « Total HELORA » / « 119 projets en cours · 9 hôpitaux et entités » ; « Points d'attention · seuils lus dans « MIHA -
  Paramètres » ; un projet peut relever de plusieurs points » ; « Montants TVAC · les quatre sommes portent sur des projets différents
  (n/N) : ne pas les soustraire » ; lignes au §2 (décision 9) ; « Sommes des seuls montants renseignés (n/N) · rapports sur les
  projets qui ont les deux montants et un budget > 0 € ».
- Tableau : « M€ arrondis au centième, totaux sur les montants exacts (survol). Orange : l'hôpital a un projet au point A (engagé) ou
  B (écart). »
- Point B ouvert : « Point d'attention B · Estimation revue au-delà du budget » / « estimation revue > budget + 10 %, seuil réglable,
  trié par ampleur · 10 projets » ; 1re ligne « 000180 · 15 000 € · 2 940 300 € · +2 925 300 € · +19 502,0 % · B ».
- Vue projet : « Engagé / budget 51,0 %    Facturé / budget 30,9 %    Écart estimation − budget non calculable » ; 000033 : « B ·
  Estimation revue au-delà du budget : estimation 850 000 € pour 168 922 € de budget » ; journal vide : « Aucune modification
  enregistrée dans MIHA pour ce projet. ».
- Mise à jour : « Fichier plus ancien que le dernier suivi du projet (08/12/2026) : vérifiez la pièce. » ; « Prêt à enregistrer.
  À savoir : 1 valeur effacée (Facturé TVAC) : non renseigné, jamais 0 €. » ; « À compléter : … la nature « Dates du projet » ne couvre
  que Début et Fin ».
- Export : « Exporter le classeur · bientôt » ; « L'export du classeur n'est pas encore disponible dans MIHA. Quand il le sera, ce
  bouton produira en une fois le classeur A4 et son PDF, pour tout le groupe, à votre nom. ».

## 7. États

| État | Ce qui s'affiche | Maquette |
|---|---|---|
| Chargement | « … » à la place des chiffres ; « Lecture en cours… » | `v2_a6` |
| Erreur de lecture (ou 2000 lignes atteintes) | « Lecture impossible », raison, « — » au tableau, « Réessayer » ; `gProjLu` non posé | `v2_a6b` |
| Réglage illisible | règle « non calculé » au panneau, à la liste, à la vue ; en-tête des points avec l'erreur de lecture | essai |
| Point d'attention ouvert | liste de la règle, répartition par hôpital | `v2_a2b` à `v2_a2e` |
| Projet ouvert depuis B | titre, fil, barre de l'origine ; une ligne marquée | `v2_a3c`, `v2_a3e` |
| Lecture seule | « Mettre à jour » absent ; dépôt présent | `v2_a3d`, `v2_a4b` |
| Saisie incomplète ou incohérente | « À compléter : … » (date du fichier, nature, effacement) | `v2_a4`, essai |
| Conflit, échec, journal incomplet | rien d'écrit ; ou lignes en attente et « Réessayer le journal » | essai |
| Liste différente du journal | « À vérifier : … » dans la vue ; compte au pied du panneau | essai |
| Export | pas encore disponible ; En cours, Prêt, À vérifier, Erreur (données lues le …, changé depuis) | `v2_a5`, `v2_a5b`, `v2_a5c` (SIMULÉ) |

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

0. v9 régénéré en mémoire, identique. 1. Module appliqué : 17 écrans, YAML valides. 2. fxcheck et `to_fr` : 5 070 formules nouvelles ou
modifiées, 139 blocs d'App.Formulas. 3. 1 925 noms uniques ; préfixes ; contrat commun ; **contrat pour B : 31 noms définis** ;
`ProjLimiteLignes = 2000` ; « Groupe HELORA » absent. 4. IfError : 15 paires de même type. 5. Navigation. 6. Écritures : 3 Patch, dans
`Scr_ProjMaj` seulement. 7. Aucun des 32 nombres de référence écrit en dur. 8. Accessibilité.
9. Simulation (interprète de T20 B complété en mémoire) sur les données réelles : totaux, bases, hausses + baisses = écart net,
sous-titre de fraîcheur, ordre du panneau, couleur d'alerte qui suit le point A (et son seuil réglé à 50 %), Jolimont (ordre du cycle,
budget décroissant, vides par n°), vue 000021 (une seule ligne marquée), les quatre points ouverts (liste plate, ampleur, répartition
par hôpital égale au calcul Python), ouverture depuis le planning (titre, fil, barre, retour), erreurs, lecture seule, réglage
illisible (« non calculé » partout), export (pas encore disponible, quatre états, données lues le), mise à jour (date du fichier
requise, fichier plus ancien, natures incohérentes, effacement refusé, illisibles, conflit, échec sans attente, journal incomplet puis
complété), rapprochement liste / journal ; sur les 21 états des maquettes : textes qui tiennent, aucun mot interdit à l'écran
(« vide » pour une valeur, « Groupe HELORA », « flux », « Journal des exports ») ; texte retouché de `Scr_ProjParam` qui tient.
10. **Intégration avec B** (dernier `t21_b.py`, 01 h 02) : B s'applique après A (20 écrans), noms uniques, fxcheck sur 6 080 formules
de B, navigation, barre de vues identique, contrat employé ; A + B : totaux de A inchangés, barre vers les trois écrans de B ;
`essai_b.py --avec-a` : **Résultat : OK**. Aucun échec dû à B ; constats dans `REVUE_DE_B.md`.

### 10.2 Maquettes v2 (regardées une à une)

| Fichier | Ce qu'elle montre |
|---|---|
| `v2_a1_pilotage_total_sombre`, `v2_a1b_…_clair` | Total HELORA : points A 3 · B 10 · C 2 · D 13 en tête, montants avec bases et écart décomposé, estimations sans budget comparable, phases sur une ligne, pied ; orange sur Tubize, Kennedy, Constantinople |
| `v2_a2_pilotage_jolimont_sombre` | Jolimont : ordre du cycle, euros entiers, « non renseigné », colonne « Engagé / budget » du projet |
| `v2_a2b_point_attention_A_sombre` | point A : budget, engagé, « +90 502 € · +3,9 % », par ampleur ; tableau : Tubize 1, Kennedy 1, Constantinople 1 |
| `v2_a2c_point_attention_B_sombre` | point B : 000180 « +2 925 300 € · +19 502,0 % » en tête ; Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2 |
| `v2_a2d_point_attention_C_clair` | point C : motifs « budget à 0 € avec une estimation de 550 000 € », « facturé 75 208 € > engagé 68 456 € » |
| `v2_a2e_point_attention_D_jolimont_sombre` | point D à Jolimont : N° FM, « aucun suivi budgétaire » ; fil « Jolimont · point D » |
| `v2_a2f_bassin_ouest_execution_facture_sombre` | facturé / budget : aucun orange (aucun point sur le facturé), Tubize 101,1 % neutre |
| `v2_a3_vue_projet_000021_sombre`, `v2_a3b_…_fictif_clair` | vue projet allégée ; « Afficher la ligne fictive (essai) » ; bloc FICTIF |
| `v2_a3c_depuis_planning_000210_dates_sombre` | « Planning · projet 000210 », fil, « Planning » actif, Kennedy seule marquée, fin dépassée |
| `v2_a3d_point_B_000033_justificatifs_lecture_seule_clair` | depuis le point B (2 / 10), motif chiffré, lecture seule |
| `v2_a3e_depuis_file_000209_dates_sombre` | « File de travail · projet 000209 », C avec son motif, 0 € distinct de « non renseigné » |
| `v2_a4_mise_a_jour_000021_controle_budgetaire_sombre` | nature d'abord, fichier et date « requis », fraîcheur et « Journal non protégé » à gauche |
| `v2_a4b_depot_justificatif_000208_lecture_seule_sombre` | « Le dépôt de fichiers depuis MIHA n'est pas encore disponible. » |
| `v2_a5_export_bientot_sombre`, `v2_a5b_export_pret_SIMULE_clair`, `v2_a5c_export_a_verifier_SIMULE_sombre` | export pas encore disponible ; états lus dans une ligne **simulée** (« texte simulé », liens `exemple.invalid`) avec « Données lues le » |
| `v2_a6_etat_lecture_sombre`, `v2_a6b_etat_erreur_lecture_clair` | chargement ; lecture impossible (« Lecture impossible » aussi en haut à droite) |
| `v2_a7_clavier_focus_kennedy_sombre` | focus clavier sur Kennedy ; 000209 « 0 € » et C |

Les maquettes sont rendues avec la police du navigateur (plus large que Segoe UI) : un texte qui tient ici tient dans Studio.

---

## 11. Risques

| Risque | Mesure |
|---|---|
| Types d'UDF, fonctions `Void`, UDF sans paramètre (`ProjMajTexte()`, `ProjRegleNc()`, `ProjNbHorsJournal()`) | essai de Studio du 10/12 : types et `Void` acceptés ; une UDF sans paramètre est à confirmer au collage (sinon : formule nommée, même nom sans parenthèses) |
| UDF qui lit une collection ou une variable (`colParam`, `colProjJournal`, `gProjJournalErreur`) | déjà le cas au tour 1 (`ProjSeuil`) ; si Studio refuse, passer la collection en paramètre |
| Calcul répété | `ProjNbHorsJournal()` parcourt le journal réel (0 ligne aujourd'hui, 2000 au plus) ; tableau à 12 lignes recalculé au changement de phase ou de point ; à mesurer (moniteur) |
| Taille | `Scr_Projets` 219 Ko de YAML, 320 contrôles ; `Scr_ProjMaj` 134 Ko, 163 ; App.Formulas +24 Ko |
| Écriture non transactionnelle | écriture annoncée (R1) ; les lignes en attente sont perdues si l'appli est fermée avant « Réessayer » : le rapprochement (F7) le révèle ensuite |
| Noms affichés SharePoint (« Données lues le », « Date de l’événement »…) | tous dans `SP` (`t21_a.py`), un seul endroit |
| Couleur d'alerte | orange = point A ou B dans la ligne ; si Anand préfère aucune couleur (D3 strict), une ligne à changer (`Alerte`) |

## 12. Ce que l'arbitre et Anand doivent faire

1. **Avant l'ouverture aux encodeurs (F1, arbitrage 13)** : dans « Journal des modifications des projets », créer un niveau
   « Ajouter et lire » (sans Modifier ni Supprimer), l'attribuer au groupe Suivi budgétaire ; Modifier et Supprimer aux seuls
   administrateurs ; vérifier que l'historique des versions est actif sur le journal et sur « Liste des projets ». Contrôle : un compte
   encodeur ne voit plus « Journal non protégé » dans `Scr_ProjMaj`.
2. Générateur : `B.formules(A.formules(M20.formules()))` ; écrans `bloc(B.ecran(n, A.ecran(n, y)))`, puis `A.nouveaux()`, `B.nouveaux()`
   (c'est ce que fait l'étape 10 de l'essai).
3. Sources : « Journal des modifications des projets », « Exports MIHA », « Journal des exports » (avec « Données lues le »).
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
7. Couleur d'alerte du tableau : seulement par les points A et B et leurs seuils, sur les lignes d'hôpital (arbitrage 6).
8. Ordre du cycle partout (arbitrage 4).
9. « Total HELORA » pour le total ; « HEL · hors bassin » pour l'entité (arbitrage 5).
10. Classeur « à vérifier » : « À ne pas diffuser avant vérification par un administrateur du module » (question 4).
11. « Journal non protégé » affiché dans `Scr_ProjMaj` à tout compte qui peut modifier ou supprimer dans le journal, administrateurs
    compris : vrai pour eux aussi.
12. Pas de lien de la ligne « écart net » vers la file dans ce tour (D8) ; « Voir la file » mène à « Budget à encoder ».

## 14. Questions à poser à Anand (rien n'est bloqué)

1. MIHA doit-il écrire « Suivi budgétaire au » et « Source du suivi » quand la nature est « Contrôle budgétaire » (F5) ?
2. Colonne « Déposé par » dans « Exports MIHA » (F11) ? Qui supprime un justificatif déposé par erreur ?
3. Dans les listes, Exécution d'abord (D6) ? (Aujourd'hui : ordre du cycle, arbitrage 4.)
4. Un classeur « à vérifier » peut-il servir en réunion (D13) ?
5. « 00-0000000 » est-il un N° FM provisoire (F12, R9) ?
6. Les droits « Ajouter et lire » du journal (F1) : à créer avant l'ouverture aux encodeurs.

---

## Résumé (10 lignes)

1. Tour 2 livré : `t21_a.py` v2, `essai_a.py` (« Résultat : OK »), `REVUE_DE_B.md`, SPEC mises à jour, 21 maquettes `v2_` regardées.
2. Arbitrage appliqué en entier : barre et `ProjSites` uniques, « non renseigné », HEL · hors bassin, ordre du cycle, `ProjLimiteLignes = 2000`.
3. Aucun seuil en dur : l'orange suit les points A et B et leurs seuils (essai : seuil A à 50 % → aucun orange) ; « non calculé » partout.
4. Panneau : points d'attention en tête, montants avec leur base (57,5 % de 31,58 M€), écart net décomposé (11 hausses, 1 baisse), 12 estimations sans budget comparable.
5. Point ouvert : colonnes et tri de sa règle, répartition par hôpital au tableau (point B : Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2).
6. Fraîcheur partagée (`ProjFraicheur`) sur les quatre écrans ; vue ouverte depuis B qui dit son origine ; export « bientôt », sans « flux ».
7. Mise à jour : date du fichier requise, natures cohérentes, avant relu dans l'élément, écriture annoncée avant le Patch (R1), rapprochement liste / journal (F7).
8. Remarques : F1 à F15, D1 à D21, R1 à R11 traitées (§3) ; non faits expliqués : D6 (arbitrage), D8 lien d'écart, R9, R11, F1 côté SharePoint.
9. Intégration : le dernier `t21_b.py` s'applique après A, emploie le contrat (31 noms) ; l'essai de B passe avec la vraie couche A.
10. Revue de B : 0 bloquant, 3 MEDIUM (montants de l'atlas en k€, forme de `gProj` dupliquée, liste « Hôpital » au clavier), 6 LOW.
