# T23, équipe C, tour 4 : confrontation, intégration et essai

10/12/2026, 05 h 55.
**Lu** :
- A : `PROPOSITION_v3.md`, `CONFRONTATION.md` (v4 de la couche), `CONTRAT.md` (v3), `t23_a.py` de 04 h 59 ;
- B : `PROPOSITION_v3.md`, `CONFRONTATION.md`, `DEMANDES_A.md`, `t23_b.py` de 05 h 30 ;
- `X/AVIS_M1_4.md`, `X/AVIS_M2_4.md`, et le message du coordinateur (points 1 à 5).

**Livré** (seulement dans `rounds/T23/C/`) :
- `verif_studio_v2.py` (nouveau) ;
- `t23_c.py`, `essai_t23.py` (mis à jour) ;
- `sortie/` et son `MANIFESTE.txt` ;
- `essai_resultat.txt` : l'essai sur les vrais modules de A et B, autotest compris ; `essai_resultat_bouchons.txt` (essai sur les bouchons : un seul échec, attendu, le bouchon de B n'ayant pas d'entrée dans le rail).

Ce fichier remplace le §4.4 de ma `PROPOSITION_v3.md` (marche à suivre Studio) par son §5.

## 1. Essai : `python3 -B rounds/T23/C/essai_t23.py --autotest` → **Résultat : OK**
A de 04 h 59, B de 05 h 30 :
- base : la chaîne `tools/miha_t21.py`, relue, identique à `v10/` ;
- `verif_studio_v2` : 0 écart nouveau, **0 hérité** (les 2 écarts de v10 dans `cou_galEtages` sont corrigés, §2.2) ;
- 2 809 contrôles aux noms uniques ;
- contrat tenu : 103 noms publiés par A, B en emploie 57 ;
- navigation juste, rien d'écrit en dur.

**Simulation sur `bu_par_bloc.txt`** (sommes par bloc réelles, répartition par étage simulée) :

| Scénario | Résultat |
|---|---|
| Pendant la première lecture | état « lecture », voile, « Totaux de la nuit : lecture en cours… », aucun total |
| Prêt, 3 répartitions | 1 lecture ; groupe, 24 sites et 114 blocs identiques au fichier ; `gLocMs.Lignes` = 402 ; 2 `Trace` |
| Calcul absent | « jamais » ; « Business Units lues (402 étages) : aucun total calculé. » ; aucun « 0 local » ; aucun défaut « sites-sans », « blocs-sans », « risques-vide » (M2-P1) |
| Calcul ancien, dates mêlées | « manque », « ecart » ; date du 08/12 visible |
| Bord de minuit (10/12 00:02, flux en cours) | « ok » (D-A1 réglé : fraîcheur jugée sur une durée) |
| Date lue en UTC (09/12 23:00 au lieu du 10/12 00:00), à 08:00 | « ok » : l'alerte ne reste plus allumée toute la journée. Le texte affiche pourtant « 09/12/2026 à 23:00 » : l'étape 2 du §5 reste **bloquante** (M1-R1, M2-P3) |
| Lecture de la veille (lue le 09/12 à 23:50, regardée le 10/12 à 08:00) | « relire » (et non « manque », M1-R3). À l'ouverture : 1 relecture, puis « ok » |
| 3 étages sans date | « ecart » ; « au moins 10 082 locaux (3 étages non calculés) » ; `LocSurface` des 3 étages ne dit pas « aucun local » (M1-R5) |
| Bloc KEN/D entier sans date | absent des blocs sans local ; `LocSurface` ne dit pas « aucun local » ; aucun défaut « sans local » pour lui (M2-P1) |
| Liste illisible ; colonne absente ; lecture tronquée | « erreur », aucun total, message de SharePoint |
| Relecture en échec | « erreur » ; A garde les chiffres (`gLocGarde`, D-A7) ; B les montre |
| Réouverture à +2 min, à +15 min | 0 relecture, puis 1 (`LocOuvrir`, règle des 10 min) |

**Autotest : 13 fautes sur 13 détectées.** Il tourne sur un assemblage de bouchons à part, qui ne touche pas l'essai.

**5 avertissements, non comptés :**
- 4 pour B : `AddColumns` dans les Items de `galLieux`, `galCor`, `galServ`, `galRE`. J'accepte la raison de B : une
  évaluation par liste, 38 lignes au plus, aucune ne part de `colLocBU`. À revoir si le Moniteur montre une lenteur (M3).
- 1 pour A : les 6 noms des colonnes de risque ne figurent dans aucun relevé. Ils se relèvent dans Studio (§5, étape 2).

## 2. Demandes du coordinateur

### 2.1 Une propriété qui commence par « == » (demande de B)
- `verif_studio_v2.py` = `tools/verif_studio.py` du 10/12 à 03 h 43, plus deux lignes `elif … startswith('==')` (propriétés
  d'écran et de contrôle). Message : « … : commence par « == » ». Rien d'autre ne change : sur `v10/`, mêmes 2 écarts,
  mêmes messages.
- **Report dans `tools/verif_studio.py`** (arbitre) : `diff tools/verif_studio.py rounds/T23/C/verif_studio_v2.py`, soit
  ces deux lignes et le paragraphe de la docstring.
- L'essai emploie la v2, et l'autotest injecte `Text: ==LocStatut()` : la faute est détectée.

### 2.2 `Scr_Coupe` : rectangles des étages au premier plan
- **Où** : `t23_c.py`, `CORRECTIONS_C` et `premier_plan_fond()`, appliqués après A et B, puis `bloc |-`.
- **Pourquoi pas le simple déplacement** de `miha_t21.premier_plan` (utilisé pour `prj_btnTab`) :
  - `cou_btnEtage` et `cou_btnEtageB` ne sont pas transparents. Leur `Fill` marque l'étage choisi (`gPal.Actif`) et leur
    `HoverFill` vaut `gPal.Survol`. Ces deux couleurs sont opaques en sombre (`#173A3C`, `#1B2F32`, `tools/miha.py`) ;
  - déplacés tels quels au premier plan, ils cacheraient le code et le nom de l'étage choisi ou survolé.
- **Ce que fait la correction** (principe de `tools/miha.py`, `_premier_plan`) :
  - l'aspect reste dessous dans `cou_fondEtage` et `cou_fondEtageB` : mêmes X, Y, largeur, hauteur, Fill et Visible, sans
    OnSelect, à la place d'origine ;
  - le rectangle cliquable passe en dernier enfant, `Fill` transparent, survol et appui en RGBA semi-transparents ;
  - `OnSelect`, `AccessibleLabel`, `TabIndex` et le focus ne changent pas ;
  - les deux zones ne se recouvrent pas : `cou_btnEtageB` est la moitié haute d'un niveau intermédiaire, `cou_btnEtage`
    le reste.
- **Contrôle** : `verif_studio_v2` ne relève plus aucun écart hérité. L'essai échoue si un écart que C devait corriger
  revient.
- **MANIFESTE** : `Scr_Coupe` est à **recoller** (23 propriétés, 2 contrôles ajoutés ; les 4 du rail de B y sont compris).
  La correction y est listée.
- **À éprouver dans l'aperçu** (M1-R11) : §5, étape 6.

### 2.3 Partir de la chaîne, pas d'une copie figée
- `t23_c.base_v10()` importe `tools/miha_t21.py` et appelle `ecrans()` et `formules()` **à chaque lancement**. Ceux-ci
  chargent `rounds/T21/F/t21_a.py`, `t21_b.py` (et `rounds/T20/F/t20.py`) tels qu'ils sont sur le disque à ce moment.
  - C ne garde aucune copie de v10.
  - Quand l'arbitre fige T22 dans `rounds/T21/F/`, le prochain `t23_c.py` part de T22 : écrans Projets avec leur rail,
    App.Formulas. Rien à refaire chez C.
- **Comparaison avec `v10/` sur disque** (nouveau) :

  | Cas | Ce que fait `t23_c.py` |
  |---|---|
  | `v10/` identique à la chaîne | continue |
  | `v10/` plus ancien que les sources de la chaîne et différent (régénération pas encore faite) | « en retard », la chaîne fait foi ; avertissement dans l'essai |
  | `v10/` plus récent que la chaîne et différent | refus : `v10/` modifié hors chaîne |

  Éprouvé sur une copie de `v10/` dans `.essai/`, supprimée ensuite :
  - copie datée de 10 jours plus tôt, avec une ligne ajoutée : 1 écart, « en retard » ;
  - copie plus récente : 1 écart, refus.
- **État à 05 h 54** : `rounds/T21/F/` est inchangé depuis 03 h 25 et `v10/` depuis 03 h 26. Le gel de T22 n'est pas
  encore fait ; la base est identique à `v10/`.
- **Deux précautions pour l'arbitre** :
  1. **Une régénération par processus.** Appeler `miha_t21.ecrans()` deux fois dans le même processus ne redonne pas le
     même résultat (11 écarts au second appel, constaté). Le crochet T13 de `miha.emit_screen` s'installe une seconde
     fois. `t23_c.py` et l'essai ne régénèrent qu'une fois ; ne pas importer `t23_c` dans un processus qui a déjà
     appelé `miha_t21.ecrans()`.
  2. **B retouche le rail des écrans Projets par remplacement de texte.** Si T22 change ces lignes, `B.ecran` échoue.
     `t23_c.py` s'arrête alors avec « B.ecran(Scr_…) a échoué » et la cause probable. Il n'écrit jamais une sortie
     partielle. Après le gel : relancer `t23_c.py`, puis `essai_t23.py --autotest`.

### 2.4 Avis M1 et M2 du tour 4 : ce qui relève de l'intégration et de l'essai

| Avis | Ce que j'ai fait |
|---|---|
| M1-R1, M2-P3 (fuseau) | Scénario « date lue en UTC » ajouté ; vérification dans Studio rendue **bloquante avant collage** (§5, étape 2), avec la correction de A si l'aperçu montre 23:00 |
| M1-R2, M2-P3 (minuit) | Scénario « bord de minuit » : « ok » avec la règle sur une durée de A |
| M1-R3 (lecture de la veille) | Scénario ajouté : « relire » avant ouverture, puis 1 relecture et « ok » |
| M1-R4, M1-R5, M2-P1 (0, « — », « sans local » sans calcul) | Scénarios « calcul absent » (défauts « sans local » interdits), « 3 étages sans date » (cellules d'étage), « bloc KEN/D sans date » : justes |
| M1-R10 (changements de sécurité) | Étape d'aperçu avec le local de test, **avec l'accord d'Anand** : c'est une écriture dans HEL-ISE (§5, étape 6) |
| M1-R11 (coupe héritée) | Corrigée (§2.2) ; étape d'aperçu Jolimont, bloc A |
| M1-R13, M2-P10 (tuile, `colBU` de la garde) | Mesure M2 au Moniteur : colonnes demandées par la lecture de la garde. A rend "" si elles manquent |
| M2-P10 (rail) | Coller en un seul lot ; contrôler le rail des 16 écrans dans l'aperçu (§5) |
| M2-P7 (services sur l'index réel) | Étape d'aperçu : CHJ et CON, écart relevé et capturé |
| M2-P8 (étages jamais vus) | Étape d'aperçu : étages de CHJ/N (niveaux N01b, N02b), étage sans local |
| B : `ESSAI['ouvrir']` | Fait : `OnVisible` peut appeler `LocOuvrir` ou `LocCharger` |
| B et A : `LocOuvrir` appelle `LocCharger` | Étape d'aperçu (§5, étape 5) : vérifier que Studio l'accepte |

## 3. Accords et désaccords avec A et B
- **Avec A, accord** :
  - fraîcheur jugée sur une durée (24 h + `LocFluxMargeMinutes` provisoire) : meilleure que ma règle au jour, qui
    gardait l'alerte toute la journée si la date était lue en UTC ;
  - état « relire » ;
  - `gLocMs` et `Trace` ;
  - chiffres gardés si la relecture échoue ;
  - `ESSAI` publié.
- **Avec B, accord** : `AddColumns` gardés (raisons du §3 de B) ; `T20._voile` gardé.
- **Désaccord restant, minime** : la marge de minuit reste une valeur provisoire (30 min) tant que la durée réelle du
  flux n'est pas mesurée (M5). A, B et C le disent tous trois ; c'est une question pour Anand (historique du flux).

## 4. Ce que l'essai ne prouve pas (limites dites)
- L'interpréteur est un modèle de Power Fx, pas Studio. Trois points sont à voir dans l'aperçu (§5, étape 5) :
  - `LocOuvrir` → `LocCharger` (une fonction de comportement en appelle une autre) ;
  - `Trace` dans App.Formulas ;
  - le `Patch` d'une variable enregistrement.
- La répartition des sommes par étage est simulée : aucune vue d'étage n'est vérifiée sur des données réelles.
- Les ID de la Liste des sites ne sont pas relevés.
- L'index des services et le journal sont vides dans la simulation.
- Durées : `gLocMs` vaut 0 dans le simulateur. Seul le Moniteur, dans l'appli publiée, les mesure.

## 5. Marche à suivre de l'arbitre (remplace §4.4 de ma v3)
Libellés de Studio à confirmer à l'écran. Rien n'est écrit dans SharePoint, sauf à l'étape 6, et seulement avec l'accord
d'Anand.
0. **Régénérer.**
   - Après le gel de T22 : `python3 -B tools/miha_t21.py` (v10), puis `python3 -B rounds/T23/C/t23_c.py` (ou un dossier
     `v11`), puis `python3 -B rounds/T23/C/essai_t23.py --autotest`.
   - L'essai doit finir par « Résultat : OK ». Coller seulement ce que liste `sortie/MANIFESTE.txt`.
1. **Actualiser la source** « Helora - Business Units » : volet Données, « … », « Actualiser ». La source est déjà dans
   l'appli (garde), mais les 13 colonnes `MIHA_*` ont été créées après la connexion.
   - Si la source manque : « Ajouter des données », SharePoint, site masterplan, cocher la liste.
   - Le nom doit rester exactement `Helora - Business Units`.
2. **BLOQUANT : noms des colonnes et fuseau.**
   - Étiquette provisoire `First('Helora - Business Units').` : noter les 13 noms affichés `MIHA_*` et les comparer aux
     18 de `t23_a.py` (`COLONNES`).
   - Puis `Text(First('Helora - Business Units').'Totaux calculés le', "dd/mm/yyyy hh:mm")` : attendu **10/12/2026 00:00**
     (ou la nuit du jour).
   - Si l'aperçu montre **la veille à 23:00** : ne pas coller. Demander à A sa correction de `LIGNE`
     (`DateAdd(…, -TimeZoneOffset(…), TimeUnit.Minutes)`, A `CONFRONTATION.md`, R1), puis reprendre à l'étape 0.
   - Supprimer l'étiquette.
3. **Limite de lignes de données** = 2 000 (`ProjLimiteLignes`).
4. **Coller en un seul lot**, dans l'ordre du `MANIFESTE` :
   - App.Formulas ;
   - `Scr_LocauxTB` ;
   - `Scr_Pole` et `Scr_Coupe`, à recoller ;
   - le rail des 14 autres écrans : 4 propriétés chacun, à la main, ou en recollant l'écran.

   Un écran oublié garderait l'ancien rail (M2-P10).
5. **Vérificateur d'application** : 0 erreur. Vérifier que Studio accepte :
   - `LocOuvrir()` (fonction de comportement qui appelle `LocCharger`, `LocJournalCharger`). En cas de refus : demande
     D11 de B à A (`LocALire()`) ;
   - `Trace` dans App.Formulas ;
   - le `Patch` de `gLocMs`.

   Noter les avertissements de délégation (attendu : lecture complète de la BU, et le journal filtré sur `'Créé'`).
6. **Aperçu, parcours et chiffres** :
   - `Scr_Pole`, puis Tableau de bord, puis Total HELORA : 10 419 locaux, RF 449, champs 32 138 / 199 254, date de la nuit ;
   - Jolimont, bloc A (M1-R11) : la somme des RF des étages fait 36, la somme des réponses amiante 2 dont 1 Oui ; un étage
     sans réponse affiche « vide » ;
   - clic sur le bloc, puis la coupe ; clic sur un étage de la coupe (`cou_galEtages` corrigé) : l'étage s'ouvre, le
     choisi reste surligné, le survol laisse lire le code ;
   - un danger, puis ses étages, puis `Scr_Etage` (demande de B) ;
   - CHJ/N (M2-P8) : ordre des étages, niveaux N01b et N02b, étage sans local « aucun local existant » ;
   - Services de CHJ et de CON sur l'index réel (M2-P7) : m² de l'index, m² des BU, écart ; capture ;
   - rail des 16 écrans : l'entrée « Tableau de bord » mène à `Scr_LocauxTB` ;
   - **avec l'accord d'Anand seulement** (M1-R10) : sur le local de test CHJ/A/N00/001, modifier l'amiante puis le
     rétablir. La ligne doit sortir en tête de Risques et de Changements, avec avant → après, motif et auteur.
7. **Appli publiée, Moniteur** : plan de mesure de ma v3 (§5, M1 à M8). M2 dit aussi quelles colonnes la garde demande
   pour `colBU` (tuile de `Scr_Pole`, M1-R13).
8. **Journaliser** l'actualisation de la source et l'essai éventuel sur le local de test dans
   `docs/T12_journal_sharepoint.md`.

## 6. Questions pour Anand (inchangées, plus une)
- Q1 : le flux peut-il écrire `Locaux.SansBU` et son contrôle dans « MIHA - Paramètres » ?
- Q2 : quelle est la durée du flux, d'après son historique ? Elle fixe la marge de minuit, provisoire à 30 min.
- Q3 : le flux peut-il réécrire l'index des services sur les seuls locaux « Oui » ?
- Q4 : les rédacteurs des fiches ont-ils le droit d'écrire dans la BU ?
- **Q5** : l'arbitre peut-il modifier puis rétablir l'amiante du local de test CHJ/A/N00/001 dans l'aperçu (M1-R10) ?

## 7. Résumé (10 lignes)
1. `essai_t23.py --autotest` sur A (04 h 59) et B (05 h 30) : Résultat OK, aucun échec, 5 avertissements acceptés, autotest 13/13.
2. `verif_studio_v2.py` : `tools/verif_studio.py` plus le refus d'une propriété qui commence par « == » ; même résultat sur v10 ; à reporter.
3. `Scr_Coupe` corrigé dans `t23_c.py` : rectangles d'étage au premier plan, aspect gardé dessous ; plus aucun écart hérité.
4. Le `MANIFESTE` dit quoi coller : App.Formulas, `Scr_LocauxTB`, `Scr_Pole` et `Scr_Coupe` à recoller, le rail de 14 écrans.
5. `t23_c.py` part de la chaîne `miha_t21` à chaque lancement : le gel de T22 sera repris sans copie ; `v10/` en retard est dit.
6. Deux précautions : une régénération par processus (chaîne non idempotente) ; arrêt net si `B.ecran` ne retrouve plus le rail.
7. Nouveaux scénarios : date lue en UTC, lecture de la veille, étages et bloc entier sans date, défauts sans calcul : tous justes.
8. Les échecs du tour 3 sont réglés par A (minuit sur une durée, « 0 local ») et B (`LocOuvrir`, « non calculé »).
9. Bloquant avant collage : lire « Totaux calculés le » dans Studio ; si 23:00 la veille, correction de A, puis reprise.
10. Aperçu : parcours bloc → coupe → étage, Jolimont A (RF 36, amiante 1 sur 2), CHJ/N, services réels, rail, local de test avec accord.
