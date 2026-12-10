# T23, équipe A, tour 4 : confrontation avec B, C et les avis M1, M2 du tour 4 (v4 de la couche de calcul)

10 décembre 2026. Lu : `C/DEMANDES.md`, `C/PROPOSITION_v3.md`, `C/essai_resultat.txt` et le bouchon de C
(`C/bouchons/t23_a_bouchon.py`) ; `B/DEMANDES_A.md` (D0 à D8), `B/PROPOSITION_v3.md` ; `X/AVIS_M1_4.md` (R1 à R13),
`X/AVIS_M2_4.md` (P1 à P12). Profils appliqués comme au tour 3 (`PROPOSITION_v3.md` §0) : `product-lens` (tri par impact, une
étape suivante par refus), `database-reviewer` (une lecture par source, contraintes, vide différent de 0), `a11y-architect`
(états en mots, « non calculé » annoncé).

Code : `t23_a.py` (version 4), contrat `CONTRAT.md` (version 3, fait foi pour les noms). Essais :
- `python3 -B rounds/T23/A/essai_t23a.py` : **Résultat : OK** ;
- `python3 -B rounds/T23/C/essai_t23.py` (essai de C, avec `t23_b.py` de 04 h 31) : **aucun échec, Résultat : OK**. Restent 5
  avertissements : 4 pour B (calculs par ligne) et 1 pour A, les six noms de colonnes de risque à relever dans Studio (D-A6).

## 1. Les deux échecs que l'essai de C m'attribuait : corrigés

| Demande | Cause | Correction (v4) | Preuve |
|---|---|---|---|
| **D-A1** : fausse alerte « le calcul de cette nuit manque » entre 00:00 et la fin du flux | `LocCalcEtat` comparait le **jour** du calcul à `Today()` | La fraîcheur est jugée sur une **durée** (M2-P3) : « manque » seulement après `LocCalcAttendu(CalcMax)` = dernier calcul + `LocFluxPeriodeHeures` (24 h, période du flux) + `LocFluxMargeMinutes` (**30 min, provisoire**). La marge est une constante nommée, commentée dans App.Formulas comme « PROVISOIRE, à confirmer par Anand après la mesure du flux », et dite dans « Méthode » (« elle est provisoire et reste à confirmer par Anand »). Aucun chiffre n'est présenté comme acquis. | Essai de C, « bord de minuit » : « ok ». Mon essai : 00:02 et 00:29 « ok », 00:31 « manque ». Date lue en UTC (09/12 23:00 au lieu du 10/12 00:00) : plus d'alerte allumée toute la journée (M1-R1) |
| **D-A2** : « 0 local existant » quand rien n'est calculé | `LocStatut` sommait des 0 | `LocStatut` sans aucun nombre de locaux si `LocCalcEtat() = "jamais"` : « Business Units lues (402 étages) : aucun total calculé. » ; « au moins n locaux existants (k étages non calculés) » si une partie seulement est calculée. | Essai de C, « calcul absent » et « 3 étages sans date » : justes |

## 2. Demandes de C et de B

| # | Demande | Réponse | Ce qui est fait, ou la raison |
|---|---|---|---|
| C D-A3 | Relecture dans la session | **fait** | `LocOuvrir()` relit BU et journal si rien n'est prêt ou si la lecture a plus de `LocRelireMinutes` (10 min, règle T14) ; `LocRelire()` pour le bouton. **À B** : mettre `LocOuvrir()` dans `OnVisible` (l'essai de C voit encore 0 relecture à +15 min : c'est l'`OnVisible` de B). |
| C D-A4 | Mesure dans l'appli publiée | **fait** | `gLocMs` = `{Lecture, Calcul, Lignes, Le}` et `Trace("MIHA Locaux : lecture des Business Units", TraceSeverity.Information, {etat, lignes, msLecture, msCalcul, garde})` à chaque `LocCharger` (essai de C : « traces 1 »). |
| C D-A5 | Publier `ESSAI` | **fait** | `t23_a.ESSAI`, forme du bouchon de C, avec en plus `ouvrir`, `relire`, `garde`, `mesure`, `lu`, `etages` et `calc_relire`. |
| C D-A6 | Six noms de colonnes non relevés | **retenu, rien à coder** | Ils ne sont dans aucun fichier du dépôt. Commentaire dans `COLONNES` : à relever dans Studio ; seul `COLONNES` change. |
| C D-A7 | Garder les chiffres si la relecture échoue | **fait** | Si une lecture a déjà réussi, un échec (illisible, tronquée, vide) garde les collections. `gLocGarde` = true, `gLocEtat` = "erreur", `gLocLu` inchangé. `LocStatut` : « Relecture impossible. … Chiffres lus le 10/12/2026 à 03:40, gardés. » Sans lecture précédente : aucun total, comme avant. **À B** : montrer les chiffres estompés quand `gLocGarde` (l'essai de C les voit « retirés » à l'écran). Un échec du **calcul** vide tout : je ne garde pas un état à moitié remplacé. |
| B D6 | Ville dans la ligne de site | **fait** | Champ `Ville` de `TLoc` (site et bloc), relu une fois par l'ID de la Liste des sites (clé unique) : « La Louvière » pour CHJ. |
| B D7 | `NbEtages` compte « NA » | **fait** | `NbEtages` hors pseudo-blocs (KEN 59, BUI 11, CHJ 117) et `NbEtagesAvec`, étages des blocs habités (KEN 35, CHJ 109 ; M2-P8). Un pseudo-bloc garde ses lignes (CHN/TOUS 9). |
| B D8 | Risques précalculés par ligne | **refusé pour ce tour** | `AddColumns(…, LocRisque(ThisRecord, …))` porte sur 18 lignes au plus ; une ligne à 4 risques imbriqués doublerait le contrat. Étape suivante : à reprendre si C mesure une lenteur sur la galerie des étages. |
| B (tour 4) | Lecture des locaux d'un risque | **partiel** | `LocEtagesAvec(r, true)` donne déjà les étages (amiante : CHJ, blocs A et D ; aucune lecture de HEL-ISE). M1-R6 demande d'abord cette liste d'étages, puis `Scr_Etage` : c'est un écran de B. La lecture de HEL-ISE par étage reste **plus tard**, comme M1 l'accepte. |

## 3. Avis M1 du tour 4 (R1 à R13)

| # | Remarque | Réponse | Ce qui est fait, ou la raison |
|---|---|---|---|
| R1 | Fuseau de la date non vérifié | **pour C** ; **atténué par A** | Avec la règle sur une durée, une date lue en UTC n'allume plus l'alerte toute la journée. La fenêtre fausse se réduit à la dernière demi-heure avant minuit (scénario de mon essai). La vérification dans Studio reste à faire avant collage (C §4.4). La correction, si l'aperçu montre 23:00 : dans `LIGNE`, `c: DateAdd(s.'Totaux calculés le', -TimeZoneOffset(s.'Totaux calculés le'), TimeUnit.Minutes)`. |
| R2 | Fausse alerte à minuit | **fait** | D-A1 (§1). |
| R3 | Une lecture ancienne accusée comme un calcul manquant | **fait** | Nouvel état `"relire"` : si `gLocLu` est antérieur à l'heure du calcul attendu, l'alerte dit « Chiffres lus le 10/12/2026 à 23:50 : le calcul de la nuit a pu avoir lieu depuis. Relire pour l'avoir. » ; « manque » seulement si la lecture est postérieure. Plus `LocOuvrir` (D-A3). |
| R4 | Un zéro ou un tiret quand rien n'est calculé | **fait (A)** ; **à B** pour le Total | D-A2 ; « non calculé » partout (R5). Le « — » du Total de v3_B14b est un choix de B : `LocSurface(LocGroupe())` vaut désormais « non calculé ». |
| R5 | Étage jamais calculé lu « aucun local existant » | **fait** | `LocNonCalc(a)` est testé avant toute absence : `LocSurface`, `LocRemplissage`, `Cellule`, `Detail`, `Annonce`, `LocLibelle` disent « non calculé » ; nouvel `Etat` "noncalc". `LocSitesSans`, `LocBlocsSans`, les défauts `sites-sans`, `blocs-sans` et `risques-vide` excluent les lieux non calculés ; `LocSitesAvec` et `LocBlocs` les gardent (ils peuvent avoir des locaux). |
| R6 | Plus de passage du compte au lieu | **à B** | `LocEtagesAvec(r, true)` existe depuis le tour 3. |
| R7 | « 1 sur 383 » et « 449 » cachent 382 réponses à confirmer | **fait** | `RepNet` = réponses hors « à confirmer ». `Cellule` : « 1 sur 1 · + 382 à confirmer » (groupe), « 382 à confirmer » (CON) ; RF : « 67 · + 382 à confirmer ». `Couv` : « 1 / 10 419 renseignés · + 382 à confirmer ». **À B** : grand chiffre sur `RepNet`, barre en deux segments. |
| R8 | Drapeau « à confirmer » pas durable | **fait** | Constat daté `unif-constat` (« Constat du 10/12/2026, non recalculé : au relevé des Business Units, motif uniforme sur les étages de Constantinople, blocs A, P et T… ce constat reste jusqu'à la décision d'Anand »). « Méthode » dit que le drapeau calculé peut tomber, pas le constat. |
| R9 | Compacteur hors BU invisible à Jolimont | **fait (A)** | Constat `sansbu` avec `Site` = « CHJ ». **À B** : `Filter(colLocDefauts, Site = s && !IsBlank(Le))` en pied des blocs et des risques du site. |
| R10 | Changements de sécurité absents de Risques | **fait (A)** | Le journal est lu **à l'ouverture** par `LocOuvrir` (tout le journal, petite liste). `LocSecuDepuis(site)` : « Au moins 1 changement de sécurité ou d'existence depuis le calcul : chiffres à revoir (voir Changements). » **À B** : en tête de Risques. **À C** : l'essai sur le local de test dans l'aperçu. |
| R11 | Parcours coupe, étages | **pour C** | Hors couche de calcul. |
| R12 | « Données à vérifier » : sécurité d'abord | **fait** | `colLocDefauts` est construite dans l'ordre d'affichage : `unif`, `unif-constat`, `risques-vide`, `sansbu`, puis métré, identification, technique, référentiel, calcul, constats. |
| R13 | La tuile ne dit pas si le calcul manque | **fait** | `LocTuile()` ajoute « · calcul de la nuit manquant » (même règle) ; rien si `colBU` n'a pas de date (M2-P10). |

## 4. Avis M2 du tour 4 (P1 à P12)

| # | Remarque | Réponse | Ce qui est fait, ou la raison |
|---|---|---|---|
| P1 | Calcul absent ou partiel : le vide redevient 0 ou « sans local » | **fait** | Comme M1-R5 et D-A2. « Sans local » = `N = 0 && NonCalc = 0`. Mon essai « rien de calculé » : ni `sites-sans`, ni `blocs-sans`, ni `risques-vide`. Le défaut `jamais` dit une phrase (« Aucun étage n'a de date de calcul ») au lieu de 402 clés. Un bloc entier sans date (KEN/F) reste dans `LocBlocs`, « non calculé ». |
| P2 | « surface non renseig… » tronqué | **à B** | Affichage. |
| P3 | Fraîcheur jugée au jour du calendrier | **fait** | Règle sur une durée (§1). Le scénario « date lue en UTC » est ajouté à mon essai. |
| P4 | « À corriger » ne dit pas le chantier | **fait (A)** | `LocChantier(a)` : « inventaire entier (aucun champ) » (CHW/C), « métré, et réponses à confirmer » (CON/T), « métré » (CHJ/N), « champs à compléter ». `CountRows(LocBlocsACorriger())` = 38 blocs pour le pied de B. La colonne « amiante sans réponse » est un choix de B. |
| P5 | Remplissage de CON présenté comme un fait | **fait** | `LocRemplCouv` : « 3 168 / 27 362 champs · dont 764 réponses à confirmer » (CON/A : 468). `LocUnifChamps` = 2 (produits dangereux et RX comptés au remplissage, la protection incendie est hors score). Rien n'est retiré. |
| P6 | Détail par champ invisible | **à B** | `LocChamps` existe depuis le tour 3. |
| P7 | Services jamais vus sur l'index réel | **pour C et B** | Calcul prêt ; à éprouver dans l'aperçu. |
| P8 | Nombre d'étages trompeur | **fait** | D7 : `NbEtages`, `NbEtagesAvec`. |
| P9 | Changements limités à la nuit, Heloise absente | **fait (journal)** ; **plus tard (Heloise)** | Tout le journal est lu (limite de l'appli contrôlée : `gLocJourPartiel`). `Depuis` distingue « pas encore compté » ; `colLocJourLieux` regroupe par site et bloc. Heloise : **plus tard**. Le lien demande ↔ détails (`Item_ID`, `ID_Request`, `Room_Number`, `Site`) n'est relevé que par les écritures de `Scr_Utilisation`, et la date de la demande y est un texte. Je ne veux pas deviner ces colonnes. Étape suivante : relever les deux listes Heloise, puis une lecture au premier clic. |
| P10 | Tuile, rail, doublon CHA | **fait (tuile, doublon)** ; **pour C (rail)** | `LocTuile()` rend "" plutôt qu'une phrase fausse. Défaut `doublon-liste` : « CHA : 2 sites actifs de même code dans le pôle PO2 de la Liste des sites » (nom, ville et ID : le premier). |
| P11 | Constats datés figés | **fait** | Chaque constat commence par « Constat du jj/mm/aaaa, non recalculé : » ; `Le` porte la date. On le retire à la version qui suit la réponse d'Anand. |
| P12 | Finitions ; relecture en échec | **fait (D-A7)** ; reste **à B** | Chiffres gardés, voir §2. |

## 5. Ce que je retiens des v3 de B et C, et ce que je refuse

- **De C** : la proposition de règle de minuit (D-A1) est reprise, mais sur une durée plutôt que sur le jour (M2-P3) : elle résiste
  aussi à un décalage d'une heure. La règle « relire après 10 min » (T14) est reprise telle quelle. La décision ADR-T23-C1 (relire 402
  lignes à l'ouverture plutôt que `colBU` de la garde) est la mienne aussi ; `LocTuile` reste la seule lecture de `colBU`.
- **De B** : les valeurs de `Vue`, le choix d'afficher `Annonce` dans `AccessibleLabel` et `Detail` en info-bulle.
- **Refusé** : D8 de B (voir §2) ; « 89,5 % » écrit en dur (M2-9 du tour 3 : la méthode le dit en mots) ; une marge de flux
  présentée comme mesurée.
- **Corrigé à cause de l'essai de C** : `si.ville` faisait échouer le calcul quand la Liste des sites simulée n'a pas de colonne
  `ville`. La ville est maintenant relue par l'ID, la clé unique : c'est plus juste et plus robuste. Dans l'appli, `ville` existe
  (`Scr_Coupe` la lit déjà). Le texte du constat CON dit maintenant « au relevé des Business Units », car il est daté du 10/12.

## 6. Ce qui reste à vérifier dans Studio (pour C)
1. Une fonction de comportement en appelle une autre (`LocOuvrir` → `LocCharger`, `LocJournalCharger`). Si Studio le refuse, B
   met les deux appels dans `OnVisible`, avec la même condition.
2. `Trace` dans une fonction de comportement d'App.Formulas, et `Patch` d'un enregistrement de variable (`gLocMs`).
3. Le fuseau de « Totaux calculés le » (M1-R1). La correction tient en une ligne (§3, R1).
4. `Sort('MIHA - Journal des locaux', ID, SortOrder.Descending)` : délégable, comme le journal des projets de T21.

## 7. Questions pour Anand
1. **Marge du flux** : combien de temps dure le flux de nuit d'après son historique ? `LocFluxMargeMinutes` vaut 30 min **à titre
   provisoire**. C'est la seule valeur à régler (une ligne d'App.Formulas).
2. Constantinople : d'où viennent les réponses identiques (produits dangereux, RX, protection incendie) sur les étages A, P et T ? Le
   constat daté reste jusqu'à votre réponse.
3. Le flux peut-il publier le nombre et les Id des locaux sans ligne BU (clé `Locaux.SansBU`) ?
4. Liste des sites : CHA figure deux fois, actif, dans le pôle 2. Lequel garder ?
5. Personnes, lits, fauteuils : vider les 0 posés par l'import de CON, puis compter 0 comme une réponse (règle v2) ?
6. Heloise : où relever les colonnes des deux listes (lien demande ↔ détails, date de la demande) ?

## Résumé (10 lignes)
1. Les 2 échecs que l'essai de C m'attribuait sont corrigés : son essai finit OK, le mien aussi.
2. D-A1 : fraîcheur jugée sur une durée (24 h + marge de 30 min, constante nommée, provisoire, à confirmer par Anand) ; plus de fausse alerte à minuit, ni toute la journée si la date est lue en UTC.
3. D-A2 : aucun nombre de locaux quand rien n'est calculé ; « au moins » quand une partie seulement l'est.
4. « non calculé » passe avant toute absence (surface, remplissage, risques, libellés, listes, défauts) : plus de faux « sans local » (M1-R5, M2-P1).
5. Nouvel état « relire » (lecture de la veille), `LocOuvrir` et `LocRelire`, relecture à 10 min, mesure `gLocMs` et `Trace`, chiffres gardés si la relecture échoue.
6. Réponses « à confirmer » séparées : « 1 sur 1 · + 382 à confirmer », `RepNet`, remplissage « dont 764 réponses à confirmer », et constat daté durable pour CON.
7. Journal lu à l'ouverture : changements de sécurité en tête des Risques, regroupement par site et bloc, « pas encore compté ».
8. B : ville et étages justes (KEN 59 étages, dont 35 dans des blocs habités) ; D8 refusé pour ce tour ; à B : `LocOuvrir`, `gLocGarde`, `RepNet`, `LocSecuDepuis`.
9. Défauts : sécurité d'abord, doublon CHA, constats « non recalculés » ; chantier par ligne ; tuile honnête.
10. Restent : Heloise et la lecture des locaux d'un risque (plus tard), le fuseau et la marge du flux (Studio, Anand).
