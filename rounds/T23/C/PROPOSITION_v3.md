# T23, équipe C, v3 (tour 3) : chargement, fraîcheur, intégration et essai du tableau de bord « Locaux »

10/12/2026, 04 h 30. Suite de `rounds/T19/C/PROPOSITION_v2.md`. **EST.** marque une estimation. Aucun essai réel ici :
ni Power Apps, ni SharePoint, ni navigateur. Livrables : `t23_c.py` (intégration), `essai_t23.py` (essai automatique),
`bouchons/` (couche A et écran B minimaux, pour éprouver la chaîne), `sortie/` (appli assemblée et `MANIFESTE.txt`),
`essai_resultat.txt` et `essai_resultat_bouchons.txt` (sorties de l'essai), `DEMANDES.md` (à A, à B, à l'arbitre).

## 0. Profils ECC lus et appliqués

| Profil | Ce que j'en applique |
|---|---|
| `performance-optimizer` | Mesurer avant de promettre : budgets d'Anand (15 s, puis 2 s), estimations marquées, plan de mesure dans l'appli publiée (§5). Lire seulement les colonnes utiles (`ShowColumns`, 18 colonnes). Calculer une fois, afficher ensuite (mémoïsation) : l'essai refuse `ForAll(Sequence(CountRows…))`, `Index` dans les Items, une source lue par une galerie, et signale tout calcul de table refait à chaque ligne. Relire au bout de 10 min plutôt qu'à chaque ouverture. |
| `architect` | Partir de l'existant (v10 régénéré, comparé octet par octet), décisions écrites avec pour et contre (§3.4), interfaces claires entre A, B et C (contrat vérifié par l'essai), aucun effet caché : l'essai a révélé un crochet du générateur qui renommait les contrôles (§2.3). Pas d'optimisation prématurée : pas de flux de plus tant que la lecture simple n'est pas mesurée. |
| `database-reviewer` | Une seule requête par ouverture, jamais une requête par ligne de galerie (N+1) ; contrôle de complétude (lignes lues contre la limite de lecture, étages sans date, totaux du fichier contre ceux de la consigne) ; vide n'est pas 0 ; type et fuseau de la date de calcul vérifiés ; noms de colonnes rapprochés des relevés. |

## 1. Ce qui a changé depuis ma v2 de T19 (faits)

| Fait | Source |
|---|---|
| Le flux de nuit tourne : `MIHA_CalculeLe` = 2026-12-09T23:00:15Z sur les 402 lignes, soit le 10/12 à 00:00 à Bruxelles (UTC+1 en décembre) | `rounds/T23/CONSIGNE.md` |
| La voie de chargement est tranchée : lire les 402 lignes de « Helora - Business Units » | idem |
| A a livré `t23_a.py` (couche `Loc*`, `LocCharger(): Void`, une lecture `ShowColumns` de 18 colonnes) et `CONTRAT.md` ; B a livré `t23_b.py` (`Scr_LocauxTB`, préfixe `ltb_`, entrée sur la tuile de `Scr_Pole` et dans le rail des 16 écrans existants) | `rounds/T23/A/`, `rounds/T23/B/` |
| `gLoc` existe dans v10 : `Scr_Local` le pose 4 fois sur l'enregistrement HEL-ISE du local ouvert, `Scr_Relire` lit `gLoc.Project_Info`. Le contrat v1 de A le reprenait pour la navigation ; A et B sont passés à `gLocNav` | `v10/screens/Scr_Local.yaml`, `Scr_Relire.yaml` ; essai §3 |
| `colBU` est lue entière à la garde (`ClearCollect(colBU, 'Helora - Business Units')`, sans `ShowColumns`) | `v10/screens/Scr_Garde.yaml` |
| `verif_studio` signale 2 écarts déjà dans v10, sur `Scr_Coupe` (`cou_galEtages`) | essai §2 |

**Ce qui tombe de ma v2** : la correction de la ligne BU par MIHA à chaque écriture (§3.1 de la v2) n'est pas construite ;
le tableau dit donc « les fiches modifiées depuis n'y sont pas » (texte de A). Les colonnes `MIHA_MajLe`, `MIHA_Champs`
et les clés `Locaux.*` restent des propositions sans accord (§6, questions).

## 2. Intégration : `t23_c.py`

### 2.1 Ce qu'il fait
Sur le modèle de `tools/miha_t21.py` :
1. **v10 régénéré en mémoire** par `miha_t21.ecrans()` et `formules()`, puis comparé aux fichiers de `v10/` (20 écrans,
   App.Formulas en et fr) : identiques. `v10/` n'est jamais écrit : `t23_c.py` refuse tout dossier de version `v3` à `v10`.
2. **Couche A** : `formules(en)` ; `ecran(nom, yaml)` et `nouveaux()` s'ils existent.
3. **Écran B** : `formules(en)` après A s'il existe (B y ajoute l'entrée `tdblocaux` de `MenuMetiers` et une icône),
   `ecran(nom, yaml)` sur chaque écran, `nouveaux()`, puis `bloc |-` (`miha_t15.bloc`) et `AU_PREMIER_PLAN` si B en donne.
4. **Écriture** dans le dossier donné (défaut `rounds/T23/C/sortie/`) : `App.Formulas.en.pfx`, `App.Formulas.fr.pfx`,
   `screens/*.yaml`, `MANIFESTE.txt`.

Usage : `python3 -B rounds/T23/C/t23_c.py [dossier] [--bouchons] [--a chemin] [--b chemin]`.
Sans `t23_a.py` ou `t23_b.py`, les bouchons de `bouchons/` prennent leur place, et la sortie l'écrit.

### 2.2 `MANIFESTE.txt` : quoi coller
Il liste ce qui diffère de v10, avec, pour chaque écran existant retouché, les propriétés changées. Aujourd'hui :
- App.Formulas (107 634 → 142 619 caractères en-US) ;
- `Scr_LocauxTB` (nouveau, 262 contrôles) ;
- `Scr_Pole` (39 propriétés, 2 contrôles ajoutés : à recoller) ;
- 15 autres écrans, 4 propriétés chacun (rail : 2 `OnSelect`, 2 `Height`). L'arbitre peut les retoucher à la main plutôt
  que recoller 15 écrans (T22 : 9 min d'analyse de Studio pour la File de travail).

### 2.3 Un piège du générateur, trouvé par l'essai
Une fois la chaîne v10 chargée, `miha.emit_screen` passe par le crochet `installe()` de `rounds/T13/C/chargement.py`.
Il ajoute à tout nouvel écran un voile nommé d'après `nom[4:7]` : pour `Scr_LocauxTB`, `loc_imgCharge` et `loc_tmrCharge`,
noms déjà pris par `Scr_Local`. Mon premier bouchon d'écran est tombé dedans (essai : « contrôle loc_imgCharge présent dans
Scr_Local et Scr_LocauxTB »). `T20._voile(nom, P, écran)` l'évite : nom ajouté à `SANS` et voile au préfixe de l'écran.
B l'évite aussi (noms uniques). Dit à B (D-B4) pour la suite.

### 2.4 Les bouchons
`bouchons/t23_a_bouchon.py` (9 formules nommées et fonctions, une lecture `ShowColumns`, agrégats bloc, site et groupe, états de
fraîcheur) et `bouchons/t23_b_bouchon.py` (19 contrôles, entrée sur `Scr_Pole`, pas d'entrée dans le rail). Ils prennent
les noms du contrat v1 de A, sauf `gLoc`. Ils ne servent qu'à éprouver la chaîne. Avec eux, l'essai ne relève qu'un écart,
attendu : pas d'entrée dans le rail (`essai_resultat_bouchons.txt`).

## 3. Essai automatique : `essai_t23.py`

### 3.1 Contrôles
`python3 -B rounds/T23/C/essai_t23.py [--bouchons] [--autotest] [--ecrit]`. Chaque échec est rangé « C », « À A »,
« À B » ou « hérité de v10 ».

| # | Contrôle |
|---|---|
| 0 | v10 régénéré identique aux fichiers |
| 1 | YAML valide ; formules en bloc `|-` ; fxcheck et conversion FR des formules nouvelles ou modifiées (écrans et App.Formulas) |
| 2 | `tools/verif_studio.py` sur toute l'appli : règles 1 à 5 de la consigne. Les écarts de v10 sont « hérités » et ne comptent pas |
| 3 | Noms de contrôles uniques ; `ltb_` réservé à `Scr_LocauxTB` ; contrôle ajouté à un écran existant = préfixe de cet écran ; noms globaux de A et B libres dans v10. Exception : l'état d'interface posé de la même façon sur au moins 3 écrans de v10 (recherche de l'en-tête : `gRech`, `colRech`…) |
| 4 | Contrat : B n'emploie que des noms publiés par A (`CONTRAT_B`, `GLOBAUX`, `COLLECTIONS` hors `…Src`, types, et `CONTRAT.md`). Chaque nom annoncé est défini par A. Les champs lus par B existent dans les types de A. B ne lit ni source SharePoint, ni `MIHA_*`, ni `colBU` |
| 5 | Navigation vers des écrans existants ; entrée depuis `Scr_Pole` et depuis le rail ; clic vers la coupe ou l'étage précédé de `Set(gNav…)` ; règle 6 (variables de contexte posées sur l'écran) ; règle 8 (types de contrôle déjà employés dans v10, propriétés refusées au collage) ; un titre de niveau 1 ; contrôles cliquables avec `AccessibleLabel` et `TabIndex` |
| 6 | Règle 7, en **erreur** : `ForAll(Sequence(CountRows(…)))`, `Index` dans des Items, une source SharePoint dans une galerie. En **avertissement** : calcul de table refait à chaque ligne ; `AddColumns`, `GroupBy`, `ForAll` dans des Items ; fonction de A qui parcourt `colLocBU` ou `colLocBloc` appelée à chaque ligne |
| 7 | Aucun total du relevé (10 419, 112 538, 7 248, 32 138, 199 254 ; 449 et 402 dans un texte) ni date du calcul écrite dans les formules de A ou B. Les nombres sont lus dans la consigne, jamais écrits dans l'essai |
| 8 | Simulation (§3.2) |
| 9 | `--autotest` : 12 fautes injectées dans le bouchon de B, toutes détectées (« = » manquant, Ungroup avec une chaîne, `Char(8239)`, SetFocus sur un rectangle, rectangle de ligne sous ses étiquettes, nom en double, `gLoc` réutilisé, nom hors contrat, écran absent, `ForAll(Sequence(CountRows))`, total en dur, source lue par une galerie) |

### 3.2 Simulation sur les vraies données
- **Interpréteur** : `rounds/T20/B/pfx.py`, complété en mémoire. Ajouts : `ShowColumns`, qui refuse une colonne absente ;
  `GroupBy`, avec les colonnes de regroupement retirées des sous-tables comme dans Power Fx ; `DateDiff` et `DateAdd`
  (millisecondes à jours) ; `DateTime` ; `Today` ; `Min` et `Max` sur une table ; `Trace` ; fonctions `Void` ; formules
  nommées recalculées quand une variable change.
- **Données** : `rounds/T23/data/bu_par_bloc.txt`. L'essai vérifie que ce fichier concorde avec son en-tête et avec la
  consigne : 402 lignes, 10 419 locaux, 112 538,6 m², 7 248 avec surface, 32 138 / 199 254 champs, Amiante Oui 3, Dangereux
  Oui 1, RX Oui 1, RF 449.
  - **Limite** : le fichier donne les sommes par bloc, pas par étage. Les 402 lignes sont reconstituées avec le bon nombre
    d'étages par bloc ; les sommes sont posées sur le premier étage, réparties par moitiés (sans jamais Oui > renseigné) ou
    posées sur le dernier. Les codes d'étage (`N00`, `N01`…) sont **simulés**. Seules les sommes de bloc, de site et de groupe
    sont vérifiées.
  - **Autres limites** : les ID de la Liste des sites ne sont pas relevés (`SiteId` = 0 dans la simulation, non vérifié) ;
    l'interpréteur est un modèle, pas Power Apps.
- **Ouverture réelle** : `Scr_LocauxTB.OnVisible` est exécuté tel que B l'a écrit, puis l'essai lit les collections de A
  et les textes visibles de l'écran.

**Résultats sur `t23_a.py` (04 h 16) et `t23_b.py` (04 h 27)** (`essai_resultat.txt`) :

| Scénario | Ce que fait l'appli | Verdict |
|---|---|---|
| Pendant la première lecture | état « lecture », voile de chargement (`gCharge`), texte « Totaux de la nuit : lecture en cours… », aucun total | juste |
| Prêt (3 répartitions) | **1** lecture ; groupe, 24 sites, 114 blocs **identiques au fichier**, au dixième de m² près | juste |
| Calcul absent (aucune date) | état « jamais », aucun total du groupe ; mais « 0 local existant » dans `LocStatut()` (le « 0 locaux existants » de `ltb_lblPanS`, vu sur le module de B de 04 h 22, est réglé à 04 h 27) | **À A (D-A2)** |
| Calcul ancien (08/12) | « manque », date du 08/12/2026 visible | juste |
| Dates mêlées (09/12 et 10/12) | « ecart » | juste |
| Bord de minuit (10/12 00:02, calcul de la veille, flux en cours) | « manque » : fausse alerte chaque nuit jusqu'à la fin du flux | **À A (D-A1)** |
| 3 étages sans date | « ecart », `NonCalc` = 3, total amputé exactement de ces étages | juste |
| Liste illisible (réseau) | « erreur », message de SharePoint, aucun total ; « Relire » revient à « prêt » | juste |
| Relecture en échec | « erreur » ; les chiffres lus avant sont retirés (choix de A) | question D-A7 |
| Colonne absente (« Locaux RF » supprimée) | « erreur », « La colonne « Locaux RF » n'existe pas… » | juste |
| Lecture tronquée (limite abaissée à 400 pour l'essai) | « erreur », aucun total | juste |
| Réouverture à +2 min et à +15 min | 0 relecture | D-A3 |

Statiques : 0 écart `verif_studio` nouveau ; contrat tenu (B emploie 47 noms de A, tous publiés) ; navigation juste ; rien
en dur. Résultat : **2 échecs (À A) et 6 avertissements**, tous dans `DEMANDES.md`.

## 4. Chargement et fraîcheur

### 4.1 Ce que l'écran affiche pendant la lecture (402 lignes, une requête)
- **Première ouverture dans la session** :
  - `OnVisible` de B pose `gCharge` (« Lecture des totaux de la nuit… »), appelle `LocCharger()`, puis vide `gCharge` ;
  - le voile de MIHA (T13) couvre l'écran après 0,25 s, avec sa minuterie de secours de 60 s ;
  - dessous, l'état « lecture » : aucun total, aucun « 0 ». Pas de barre d'avancement : une requête n'a pas d'étapes ;
  - EST. ≈ 1,8 s pour 402 lignes (modèle T19 C v1, prudent) ; budget accepté par Anand : 15 s.
- **Ouvertures suivantes** : rien n'est relu tant que l'état est « prêt » (A). Je demande une relecture si la dernière a
  plus de 10 min (règle T14, D-A3) ; elle garderait le voile et la même règle.
- **Relire** (bouton de B) : même lecture. Si elle échoue, A retire les chiffres (question D-A7).

### 4.2 Si le flux de nuit n'a pas tourné, ou mal
| Cas (sur `MIHA_CalculeLe` des lignes lues) | `LocCalcEtat()` | Ce que dit l'écran |
|---|---|---|
| Aucune ligne datée | « jamais » | aucun total ; « Aucun total n'a encore été calculé… » (le « 0 local existant » de `LocStatut()` est à retirer, D-A2) |
| Date la plus récente avant aujourd'hui, **après la marge du flux** | « manque » | « Le calcul de cette nuit manque : chiffres du jj/mm/aaaa à hh:mm. Les fiches modifiées depuis n'y sont pas. » Les chiffres restent, avec leur date |
| Dates différentes d'une ligne à l'autre, ou étages sans date | « ecart » | nombre d'étages calculés plus tôt ou jamais, et date du plus ancien |
| Tout daté de la nuit | « ok » | « Totaux calculés le 10/12/2026 à 00:00 » (heure locale) |

- **Marge du flux** : le flux démarre à 00:00 ; lecture, calcul et écriture prennent EST. 1,5 à 4 min (spécification, non
  mesurée). Sans marge, toute lecture entre 00:00 et la fin du flux crie au calcul manquant (essai « bord de minuit »).
  Je propose `LocFluxMinutes = 30`, à régler sur la mesure M5 (D-A1).
- **Fuseau** : la date est écrite en UTC par le flux (`23:00:15Z`) ; Power Apps l'affiche en heure locale. L'essai suppose
  le 10/12 à 00:00 ; l'arbitre le vérifie (§4.4, étape 3).

### 4.3 Liste illisible
- **Échec de lecture** (réseau, droits, limitation de SharePoint) : état « erreur », message de SharePoint, aucun total,
  bouton Relire. Jamais de relance automatique (incident « Throttle » du 9/12).
- **Colonne supprimée ou renommée** après publication : même état, nom de la colonne dans le message (essai).
- **Lecture tronquée** (lignes ≥ `ProjLimiteLignes` = 2 000) : erreur, aucun total. 402 lignes aujourd'hui : marge large.

### 4.4 Ajouter (en fait : actualiser) la source « Helora - Business Units » : marche à suivre de l'arbitre
La source est **déjà dans l'appli** : `Scr_Garde` la lit dans `colBU`. Mais les 13 colonnes `MIHA_*` ont été créées le 9/12
de 21 h 05 à 21 h 08 (`docs/T12_journal_sharepoint.md`), après la connexion. Studio ne les connaît pas tant que la source
n'est pas actualisée : même cas que « Liste des projets » en T21 (`rounds/T21/X/ARBITRAGE_2.md`, erreur 1, « source
actualisée »). Libellés de Studio à confirmer à l'écran.
1. **Ouvrir MIHA dans Studio** (version enregistrée en cours), sans rien coller encore.
2. **Actualiser la source** : barre de gauche, volet « Données » (icône cylindre). Dans la liste des sources, survoler
   « Helora - Business Units », cliquer « … » (plus d'options), puis « Actualiser ». Attendre la fin.
   - **Si la source n'apparaît pas** (copie de l'appli sans elle) : « Ajouter des données », chercher « SharePoint »,
     choisir la connexion SharePoint déjà employée par MIHA, puis le site masterplan
     (`https://helorabe.sharepoint.com/sites/masterplan`). Cocher « Helora - Business Units », puis « Se connecter ».
   - Le nom de la source dans le volet doit être exactement `Helora - Business Units`. Si Studio ajoute un suffixe (« … 1 »),
     supprimer ce doublon : toutes les formules de v10 et de T23 emploient ce nom.
3. **Relever les noms des colonnes et le fuseau** (lecture seule, sans enregistrer) :
   - sur un écran, ajouter une étiquette provisoire `Text = First('Helora - Business Units').` et lire la liste proposée.
     Noter les noms affichés des 13 colonnes `MIHA_*` ;
   - les comparer aux 18 noms de `t23_a.py` (`COLONNES`) : `Title, Pôle, Site, Bloc, Etage, 'Locaux existants',
     'Surface renseignée (m²)', 'Locaux avec surface', 'Champs renseignés', 'Champs applicables', 'Amiante Oui', 'Amiante
     renseigné', 'Produits dangereux Oui', 'Produits dangereux renseigné', 'RX Oui', 'RX renseigné', 'Locaux RF', 'Totaux
     calculés le'`. Les 6 noms de risque n'ont aucun relevé dans le dépôt ;
   - puis `Text = Text(First('Helora - Business Units').'Totaux calculés le', "dd/mm/yyyy hh:mm")` : attendu
     **10/12/2026 00:00** pour un calcul de 23:00:15Z. Si l'appli affiche 09/12/2026 23:00, la colonne n'est pas convertie
     en heure locale : le signaler à A (la règle de fraîcheur est à revoir) ;
   - supprimer l'étiquette.
   - **En cas d'écart de nom** : corriger seulement `COLONNES` de `t23_a.py`, relancer `t23_c.py` puis `essai_t23.py`.
4. **Limite de lignes** : Paramètres, Paramètres généraux, « Limite de lignes de données ». Attendu : 2 000, comme
   `ProjLimiteLignes` (T10). 402 lignes passent dans tous les cas.
5. **Coller** dans l'ordre de `sortie/MANIFESTE.txt` :
   - App.Formulas (`App.Formulas.fr.pfx` dans la barre en français, sinon `.en.pfx`) ;
   - `Scr_LocauxTB` ;
   - `Scr_Pole` ;
   - le rail des 15 autres écrans : à la main (4 propriétés listées par écran) ou en recollant l'écran.
6. **Contrôler** :
   - vérificateur d'application : 0 erreur ; noter les nouveaux avertissements de délégation (attendus : lecture
     complète de la BU, sous la limite) ;
   - aperçu : `Scr_Pole`, puis « Tableau de bord », puis Total HELORA. Attendu : 10 419 locaux, RF 449, champs 32 138 / 199 254,
     « Totaux calculés le 10/12/2026 à 00:00 » ; puis un bloc, qui ouvre sa coupe.
7. **Journaliser** l'actualisation dans `docs/T12_journal_sharepoint.md`. C'est une action Studio : aucune donnée
   SharePoint n'est modifiée.

### 4.5 Décision (ADR-T23-C1) : relire 402 lignes à l'ouverture du tableau, plutôt que reprendre `colBU` de la garde
- **Pour** :
  - une requête de 18 colonnes, sous le budget ;
  - des totaux du jour même si l'appli est restée ouverte depuis la veille (avec D-A3) ;
  - ne dépend pas de la façon dont la garde lit `colBU`. La garde lit toute la liste sans `ShowColumns` : je ne sais pas si
    les colonnes `MIHA_*`, lues seulement à travers une collection, y arrivent avec la sélection explicite des colonnes de
    Power Apps. Risque **non vérifié** ; à regarder au Moniteur (colonnes demandées par la requête de la garde).
- **Contre** : une requête de plus à la première ouverture. EST. ≈ 1,8 s.
- **Écarté** : un total sur la tuile de `Scr_Pole` calculé sur `colBU` (demande D3 de B à A). Pour la raison ci-dessus, il
  faudrait d'abord vérifier au Moniteur que `colBU` porte les colonnes `MIHA_*`.

## 5. Plan de mesure dans l'appli publiée
Appli **publiée** (l'aperçu Studio est plus lent : T14), Edge, PC Helora. 5 ouvertures à froid (session InPrivate, garde
comprise) et 5 à chaud (seconde ouverture du tableau dans la session). Médiane et maximum. Outils :
- le **Moniteur** de Power Apps, attaché à l'appli publiée (libellés à confirmer à l'écran) ;
- `gLocMs` et `Trace`, si A les ajoute (D-A4) ;
- l'historique des exécutions du flux dans Power Automate.

| # | Quoi | Accepté si / décide |
|---|---|---|
| M1 | Du clic sur « Tableau de bord » à l'affichage des totaux, première ouverture | médiane ≤ 15 s (budget d'Anand), maximum ≤ 22,5 s ; attendu EST. ≈ 2 à 3 s |
| M2 | Requêtes vers « Helora - Business Units » au Moniteur : nombre, durée, taille, colonnes demandées | 1 lecture par ouverture ; 18 colonnes ; et à la garde, les colonnes de `colBU` (risque du §4.5) |
| M3 | `gLocMs.Lecture`, `gLocMs.Calcul` (D-A4) | calcul ≤ 1,5 s ; aucun blocage de plus de 1 s (Moniteur) |
| M4 | Réouverture dans la session, avant et après 10 min | ≤ 2 s ; 0 lecture avant 10 min, 1 après (si D-A3) |
| M5 | Flux de nuit : début et fin des 5 dernières exécutions (historique du flux) | fixe `LocFluxMinutes` = durée maximale observée + 10 min |
| M6 | Justesse : totaux affichés contre les sommes relues le même jour dans SharePoint (lecture seule) | identiques (10 419 locaux et RF 449 au 10/12) |
| M7 | Pannes : hors ligne, puis Relire | état « erreur », aucun total, retour à « prêt » ; jamais de relance automatique |
| M8 | Lectures à la demande de A (index des services, journal) au Moniteur | une requête chacune, filtrée côté serveur (`Nature = "Service"`, `'Créé'` > date du calcul) ; avertissement de délégation à noter |

## 6. Réponses aux avis M1 et M2 qui me concernent

| Avis | Demande | Réponse | Raison, où |
|---|---|---|---|
| M1-6 | Date du calcul en heure locale, alerte si le calcul manque, dates différentes | **fait** (A et B) et **contrôlé** | scénarios « ancien », « dates mêlées », « étages sans date » de l'essai |
| M1-6 | Marge pour la durée du flux | **demandé à A** (D-A1) | fausse alerte « manque » à 00:02 dans l'essai ; marge à fixer par M5 |
| M1-6 | « Au moins n modifications depuis ce calcul » (journal) | **fait par A et B** (lecture à la demande, filtre sur `'Créé'`) ; délégation **à vérifier** (M8) | |
| M1-6 | Vérifier dans Studio que la date s'affiche le 10/12 à 00:00 | **fait** : étape 3 de la marche à suivre (§4.4) | |
| M1-7, M2-8 | Le flux publie le nombre et les Id des locaux sans BU (`Locaux.SansBU`) | **plus tard** | il faut modifier le flux et ajouter une clé à « MIHA - Paramètres » : accord d'Anand (Q1). En attendant, A affiche un constat daté |
| M1-9 | Liste des locaux d'un risque au clic | **plus tard** (tour 4, si A et B la prennent) ; **chiffré** | une requête par étage, `Filter('HEL-ISE', StartsWith(Title, étage & "/"))`, seulement pour les étages dont la ligne BU a un Oui (amiante : 3 étages au plus ; produits dangereux et RX : 2). Tri sur « Oui » dans l'appli ; contrôle des 2 000 lignes par étage. EST. ≈ 1 s par étage (201 lignes lues en 1 090 ms, T10) |
| M1-17, M2-9 | « Méthode » qui décrit le calcul réel | **fait par A** (`LocMethode`, mot pour mot du flux) ; **plus tard** chez moi | ajouter la lecture à « Méthode » (« une lecture de 402 lignes, lue à hh:mm », `gLocMs`) quand D-A4 sera fait |
| M2-1 | Vide n'est pas 0 | **contrôlé** | l'essai a trouvé « 0 local existant » quand rien n'est calculé : D-A2 (ouvert), D-B1 (réglé par B) |
| M2-2 | Aucune phrase écrite en dur | **contrôlé** | contrôle 7 : aucun total ni date du calcul en dur ; les constats de A sont datés (relevé) |
| M2-12 c | Le flux réécrit l'index des services sur les seuls locaux « Oui » | **plus tard** | le flux lit déjà toute la liste ; sortie de plus, une ligne par étage et service (≈ 490 paires au relevé T13). Accord d'Anand (Q3) |
| M2-15 | Fraîcheur en heure locale, plus d'une nuit, Min ≠ Max | **fait et contrôlé** | voir M1-6 |
| M2-16 | Sommer brut, arrondir à l'affichage | **contrôlé** | sommes de l'appli identiques au fichier à 0,05 m² près, dans trois répartitions |
| M1-6 (forme) | Variable `gLoc.CalcMin` / `gLoc.CalcMax` | **refusé** pour le nom | `gLoc` existe dans v10 (local HEL-ISE ouvert) ; A porte ces dates dans `gLocGroupe.CalcMin` et `CalcMax` |
| T19 C v2 §3.1 | Correction de la ligne BU par MIHA à chaque écriture | **plus tard** | droit d'écrire dans la BU pour chaque rédacteur (Q5 de T19, sans réponse) ; d'ici là, alerte « les fiches modifiées depuis n'y sont pas » et lecture du journal |

## 7. Questions pour Anand
- **Q1** : le flux de nuit peut-il écrire le nombre et les Id des locaux sans BU, et son contrôle (« répartis + sans BU =
  Oui »), dans « MIHA - Paramètres » (clés `Locaux.SansBU`, `Locaux.TotauxControle`) ?
- **Q2** : combien de temps dure le flux, d'après son historique ? La réponse fixe `LocFluxMinutes`.
- **Q3** : le flux peut-il réécrire les lignes « Service » de l'index de recherche sur les seuls locaux « Oui » ?
- **Q4** : tous ceux qui modifient des fiches ont-ils le droit d'écrire dans « Helora - Business Units » ? Question Q5 de
  T19, toujours ouverte : elle conditionne la correction immédiate des totaux.

## 8. Résumé (10 lignes)
1. `t23_c.py` assemble v10 (régénéré, identique), la couche de A et l'écran de B, et écrit `sortie/` avec un manifeste ; il refuse d'écrire dans `v10/`.
2. `MANIFESTE.txt` : App.Formulas, `Scr_LocauxTB`, `Scr_Pole` à coller ; le rail des 15 autres écrans tient en 4 propriétés chacun.
3. `essai_t23.py` : YAML, fxcheck, `verif_studio` (0 écart nouveau, 2 hérités de v10), noms, contrat, navigation, règles 1 à 8, rien en dur ; autotest 12/12.
4. Simulation sur `bu_par_bloc.txt` : une lecture, groupe, 24 sites et 114 blocs identiques au fichier (10 419 locaux, RF 449), dans trois répartitions.
5. États éprouvés : lecture, prêt, calcul absent, ancien, dates mêlées, étages sans date, minuit, illisible, colonne absente, tronqué.
6. Restent 2 échecs, à A : fausse alerte entre minuit et la fin du flux (D-A1), « 0 local existant » quand rien n'est calculé (D-A2).
7. Trouvés et réglés en cours de tour : `gLoc` déjà pris dans v10 (A et B sont passés à `gLocNav`), et le voile nommé `loc_` par le crochet T13.
8. Pendant la lecture : voile et « lecture en cours », aucun total ; EST. ≈ 1,8 s pour un budget de 15 s.
9. Studio : actualiser la source (colonnes créées après la connexion), relever les 18 noms et le fuseau, vérifier la limite de lignes, coller.
10. Mesure dans l'appli publiée : Moniteur, `gLocMs` et `Trace` (D-A4), historique du flux pour la marge (M5).
