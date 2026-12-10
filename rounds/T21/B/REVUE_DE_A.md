# T21, tour 2 : revue du code de la table A par la table B

Relu : `rounds/T21/A/t21_a.py` (version de 00 h 04, 1 302 lignes ; les numéros de ligne s'y rapportent), `A/PROPOSITION.md` (§3 « Contrat
pour B », §8 écritures, §10 risques), les 17 PNG de A. Profils : agent `code-reviewer` (constat seulement si je suis sûr à plus de 80 %,
ligne exacte, scénario d'échec nommé, gravité défendable) et agent `silent-failure-hunter` (aucun repli muet, aucune valeur par défaut qui
cache une panne, aucune erreur perdue). Chaque constat dit : où, ce qui se passe, dans quel cas, la correction proposée.

Rien ici n'est une réécriture : A garde la main sur sa couche. Ce qui marche bien est dit à la fin.

## 1. Constats

### R1 — HIGH (silent-failure) — Enregistrer : une erreur après le Patch du projet perd le journal et annonce « rien n'a été écrit »
- **Où** : `ENREGISTRER`, l. 998-1018. Un seul `IfError` couvre `Patch` du projet, puis `UpdateIf(colProj, …)`, puis l'écriture du journal,
  puis `ProjOuvrir`. Sa branche d'erreur dit « Enregistrement impossible : rien n'a été écrit dans la liste ».
- **Scénario** : le `Patch('Liste des projets', …)` réussit (le projet est changé), puis une instruction suivante échoue avant la boucle du
  journal. C'est, par exemple, `UpdateIf(colProj, ID = b.ID, ‹ligne_g›)`, si l'enregistrement rendu par le Patch n'a pas un champ attendu
  par `PREC`, ou si `ProjJourDe(g.'Début')` reçoit un type inattendu (le risque de type est écrit par A lui-même au §10).
  - Le projet est modifié dans SharePoint.
  - **Aucune** ligne de journal n'est écrite.
  - `colProjAttente` reste vide : le blocage de la mise à jour suivante ne joue pas.
  - Le message dit le contraire de la réalité.
- **Pourquoi c'est grave** : c'est exactement la piste d'audit que la consigne protège (une ligne par champ changé). La perte est muette
  et irréparable depuis MIHA.
- **Correction** (écriture « annoncée avant ») :
  1. Calculer `lignes` **avant** le Patch.
  2. `Collect(colProjAttente, lignes)` juste avant le Patch.
  3. Si le Patch échoue : `RemoveIf(colProjAttente, Lot = lot)` et « rien n'a été écrit ».
  4. S'il réussit : écrire chaque ligne et la retirer de `colProjAttente` dès qu'elle est écrite.
  5. Mettre `UpdateIf(colProj…)` et `ProjOuvrir` dans leur propre `IfError`, avec un message qui ne nie pas l'écriture.
  Ainsi, toute erreur après le Patch laisse des lignes en attente : elle est visible, bloquante et réparable (le mécanisme existe déjà).

### R2 — MEDIUM (silent-failure) — Point d'attention non calculable : « aucun projet » au lieu de « non calculé »
- **Où** : `PORTEE` l. 350-351 (`ProjRegle(gProj.Regle, ThisRecord)`), message vide l. 686 (« Aucun projet en cours pour cette portée »),
  vue projet `sig` l. 759, `ProjSignaux` l. 166 (et donc la liste l. 615 et l'export).
- **Scénario** : la valeur de `Projets.SeuilEngage` devient illisible (« 0,1 », vide). `ProjRegle("A", p)` vaut alors faux pour tous les
  projets. Le panneau Groupe affiche bien « non calculé » (`Ok: ProjRegleOk(...)`, l. 553). Mais :
  - si le point A était déjà ouvert (`gProj.Regle = "A"`), la liste affiche « Aucun projet en cours pour cette portée » : c'est une
    affirmation fausse ;
  - la vue projet et la colonne « Points » n'affichent plus A pour 000199, sans le dire ;
  - l'export enverra des signaux sans A.
- **Correction** :
  - `If(!IsBlank(gProj.Regle) && !ProjRegleOk(gProj.Regle), "Point d'attention " & gProj.Regle & " non calculé : réglage illisible ou absent dans « MIHA - Paramètres ».", …)`
    pour le titre et le message vide ;
  - dans `sig`, ajouter `Concat(Filter(ProjRegles, !ProjRegleOk(Lettre)), Lettre & " non calculé", " ")` ;
  - `ProjSignaux` rend « A ? » pour une règle non calculable (ou une fonction `ProjSignauxNc`) ;
  - B fait de même dans ses vues (tour 2).

### R3 — MEDIUM — `ProjOrdre` : le tri par n° annoncé ne se fait pas (précision des nombres)
- **Où** : l. 176, clé `ProjPhaseRang(Phase) * 1000000000000 + If(IsBlank(Budget), 500000000000, 100000000000 - Budget) + IfError(Value(Num), 0) / 1000000`.
- **Scénario** : pour deux projets de même phase sans budget, la clé vaut 4,5 × 10¹² plus 0,000210 et plus 0,000211. Autour de
  4,5 × 10¹², l'écart entre deux nombres représentables est d'environ 0,001. Les deux clés sont donc **égales** (vérifié :
  `4e12 + 5e11 + 210/1e6 == 4e12 + 5e11 + 211/1e6` vaut vrai en double précision). L'ordre « puis vides par n° » dépend alors de la
  stabilité de `Sort`, qui n'est pas garantie. Il en dépend aussi `ProjRangDans` (précédent et suivant, « 9 / 10 »).
- **Correction** : `SortByColumns(AddColumns(t, …))` est exclu, puisque le type `TProj` doit rester tel quel. Deux voies : un tri en
  deux passes, `Sort(Sort(t, Num), clé sans le n°)`, mais il suppose un tri stable ; ou bien une clé texte composée :
  `Sort(t, Text(ProjPhaseRang(Phase)) & If(IsBlank(Budget), "1", "0" & Text(100000000000 - Budget, "000000000000")) & Num)`
  (tri lexicographique, exact).

### R4 — MEDIUM (silent-failure) — `ProjOuvrir` efface le journal affiché avant d'avoir de quoi le remplacer
- **Où** : l. 236-245. `RemoveIf(colProjJournal, ProjetId = idSp)` puis `Collect(colProjJournal, ForAll(colProjJSrc As j, ‹jrec›))`,
  dans le même `IfError`.
- **Scénario** : la relecture SharePoint réussit, puis la construction `‹jrec›` d'une ligne échoue (valeur inattendue dans une colonne).
  Les lignes du projet ont déjà été retirées. Le message dit « affichage de la lecture de hh:mm », alors que le journal du projet est
  vide à l'écran.
- **Correction** : `With({n: ForAll(colProjJSrc As j, ‹jrec›)}, RemoveIf(…); Collect(colProjJournal, n))`. On construit d'abord, on
  remplace ensuite. Même chose pour les justificatifs.

### R5 — MEDIUM — `gProjLu` est posé même quand la lecture a échoué
- **Où** : `CHARGER`, l. 233 : `Set(gProjLu, Now())` s'exécute dans tous les cas. Le contrat (§3.1) dit pourtant « heure de la dernière
  lecture réussie ».
- **Scénario** : une lecture réussit à 23:30, puis « Relire » à 23:50 échoue. `gProjLu` vaut 23:50, `colProj` garde les données de 23:30
  et `gProjEtat` vaut `"erreur"`. Tout écran qui afficherait « Lu le » (y compris après une seconde tentative réussie seulement pour le
  journal) donnerait une heure fausse.
- **Correction** : `If(IsBlank(gProjErreur), Set(gProjLu, Now()))`.

### R6 — MEDIUM (silent-failure) — Une erreur de lecture des Paramètres ne change pas l'état
- **Où** : l. 231. En cas d'échec, `Clear(colParam)` est fait, mais `gProjEtat` reste `"pret"`.
- **Ce qui se passe** : c'est prudent pour les montants. En revanche, toutes les règles A et B deviennent « non calculé », et
  l'horizon et les clôturés du planning deviennent illisibles.
- **Demande** : que `gProjParamErreur` soit affiché par chaque écran qui lit `colParam`. Le contrat le liste au §3.1, mais il n'est pas
  « à afficher ». B l'affiche dans ses vues au tour 2. A l'affiche-t-il au pilotage ?

### R7 — MEDIUM — Rouge à plus de 100 % écrit en dur dans le tableau
- **Où** : l. 476 et 479 (`ThisItem.Mes > 1`). C'est D3 et l'arbitrage 6. Le seuil n'est pas lu dans « MIHA - Paramètres », et le
  tableau peut contredire le point A, si un administrateur règle le seuil à 5 %.
- **Correction** : la couleur neutre, comme l'arbitrage le décide.

### R8 — LOW — `ProjCouv(0, 0)` écrit « 0/0 renseigné »
- **Où** : l. 144. Quand une portée n'a aucun projet, la couverture devrait dire « aucun projet », et non une fraction vide.
- **Correction** : `If(total = 0, "aucun projet", …)`.

### R9 — LOW — `ProjFmProvisoire` ne reconnaît pas « 00-0000000 »
- **Où** : l. 174. 000000 (HEL) a ce n° (relevé de l'expert finance, F12). C'est à faire trancher par Anand. Une seule définition est
  nécessaire, puisque B l'emploie maintenant.

### R10 — LOW — `ProjLimiteLignes = 500` alors que l'appli est à 2000
- **Où** : l. 122, à aligner (arbitrage 15). Avec 500, une liste de 600 lignes passerait en « erreur » alors qu'elle est lue en entier.

### R11 — LOW — Écriture de toutes les colonnes, même inchangées
- **Où** : `PATCH_PROJET`, l. 987-993. Les champs inchangés sont réécrits avec la valeur relue (`f.…`). C'est juste aujourd'hui.
  Mais chaque Patch crée une version de chaque colonne : l'historique SharePoint de l'élément montre alors des « modifications »
  sans changement de valeur, ce qui gêne l'auditeur (F1 : l'historique des versions est la seule trace hors MIHA).
- **Correction** : ne mettre dans l'enregistrement du Patch que les champs changés. On peut, par exemple, garder la forme actuelle et
  donner `f.…` seulement quand le champ change. Sinon, il faut construire l'enregistrement par champ, ce qui est plus lourd en Power Fx.
  À peser : c'est un confort d'audit, pas une erreur.

## 2. Ce qui est bon (à garder)
- `ProjetsCharger` sépare les lectures (projets, journal, justificatifs, paramètres) : une panne de journal ne cache pas les montants.
- La lecture qui atteint la limite passe en « erreur », sans total.
- Le conflit est détecté sur « Modifié » avant toute écriture ; le formulaire montre alors la liste relue.
- Les lignes de journal refusées sont gardées dans un instantané complet (`INSTANT`), avec « Réessayer », et bloquent la mise à jour
  suivante.
- Les fonctions de calcul ne rendent jamais 0 pour un vide : `ProjSomme` vide, `ProjTaux` et `ProjEcart` vides, `ProjPct` « non
  calculable ».
- `ProjSeuil` refuse une valeur ambiguë au lieu de la lire.
- Le contrat est publié avec ses signatures exactes et la règle « passer tel quel ».

## 3. Synthèse
| Gravité | Nombre | Constats |
|---|---|---|
| CRITICAL | 0 | |
| HIGH | 1 | R1 |
| MEDIUM | 6 | R2 à R7 |
| LOW | 4 | R8 à R11 |

Verdict : **WARNING**. R1 est à corriger avant tout essai d'écriture sur le projet de test (étape E3 du plan de nuit). Il n'empêche pas
le collage. R2 et R6 touchent aussi B : B les traite dans ses écrans au tour 2.

## 4. Pour B, ce que le code de A change (appliqué au tour 2)
- `barre_vues(P, active)` importée telle quelle : « File de travail » visible par tous (arbitrage 1).
- `ProjSites` et `ProjTableau` pour les noms et l'ordre des hôpitaux. B ne garde que les positions de carte (`AtlPositions`).
- `ProjFinDepassee`, `ProjFmProvisoire`, `ProjDate`, `ProjCourt`, `ProjCransSvg`, `ProjCransTexte`, `ProjRegleOk`, `ProjRegleTitre`,
  `ProjRegleTexte`, `ProjOrdre`, `gProjDroit` et `gProjParamErreur` : utilisés au lieu d'être recalculés.
- Ajoutés par A pendant le tour 2 et employés par B : `lue_relire(P)` (« Liste lue le … · Relire » au même endroit), `ProjFraicheur` et
  `ProjFraicheurAide` (date du suivi, arbitrage 10), `ProjAmpleur`, `ProjOrdreRegle`, `ProjRegleMotif`, `ProjEurSigne` (point d'attention
  ouvert, arbitrage 8).

## 5. Suivi : version 2 de A relue à 00 h 58 (`t21_a.py`, 1 546 lignes ; constat seulement sur ce que j'ai lu dans le code)
| Constat | État dans la version 2 de A | Où |
|---|---|---|
| R1 | **traité** : lignes de journal posées dans `colProjAttente` avant le Patch du projet, retirées une à une quand elles sont écrites | `ENREGISTRER`, commentaire « écriture annoncée avant (R1 de B) » |
| R2 | **traité** pour l'affichage : `ProjRegleNc()` donne les lettres non calculables ; B dit « non calculé » dans ses trois écrans | `ProjRegleNc` |
| R3 | **traité** : `ProjOrdre` trie sur une clé texte exacte (phase, budget sur 12 chiffres, n°) | `ProjOrdre` |
| R4 | **traité** : `ProjOuvrir` construit d'abord, remplace ensuite | `ProjOuvrir` |
| R5 | **traité** : `gProjLu` posé seulement sans erreur | fin de `ProjetsCharger` |
| R6 | **traité** : `gProjParamErreur` affiché au panneau Groupe ; B le dit aussi (horizon du planning, case des clôturés) | `prj_lblGrAS` |
| R7 | non vérifié (la colonne d'alerte compte maintenant `ProjRegle`, plus de seuil écrit) | `Alerte:` du tableau |
| R8 | **traité** : `ProjCouv(n, 0)` rend « aucun projet » | `ProjCouv` |
| R9 | **ouvert** : `ProjFmProvisoire` = vide ou « XX… » ; « 00-0000000 » (000000, HEL) n'est toujours pas provisoire (F12 : à faire valider par Anand) | `ProjFmProvisoire` |
| R10 | **traité** : `ProjLimiteLignes = 2000` | |
| R11 | non vérifié | `PATCH_PROJET` |
Essai de B repassé avec la version de 01 h 02 : Résultat : OK. Un défaut passager vu à 00 h 56 (nom de contrôle `prj_lblGrHors` en double dans `Scr_Projets`) avait disparu à 00 h 58 : l'essai de B
le cherche à chaque passage (contrôle 3, noms uniques dans toute l'appli).
