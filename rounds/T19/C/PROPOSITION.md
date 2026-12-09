# T19 — Équipe C : chargement de HEL-ISE pour le tableau de bord Locaux (tour 1)

9 décembre 2026. Livrables : ce fichier ; `maquette_C.html` (trois états) et ses rendus `C1_chargement_tranches_sombre.png`,
`C2_chargement_calcul_sombre.png`, `C3_chargement_flux_repli_sombre.png` (1366 × 768, Playwright, regardés).
Aucun essai réel : pas de Power Apps ni de SharePoint ici. **EST.** marque une estimation, toujours avec la mesure qui la vérifiera.

## 0. Profils ECC lus et appliqués

| Profil | Ce que j'en applique ici |
|---|---|
| `performance-optimizer` | Un budget chiffré par moment, une médiane et un maximum (« optimiser pour le 90e centile »). On mesure avant et après. On ne lit que les colonnes utiles (`ShowColumns`, `$select`). Les requêtes indépendantes partent en parallèle. Le calcul coûteux se fait une seule fois, puis on le garde (mémoïsation). On ne promet aucun gain sans le Moniteur. |
| `architect` | Je pars de l'état actuel (V2 `alldata`, v8), puis viennent les exigences d'Anand. Chaque voie est notée pour, contre et autres possibilités, puis la décision est écrite en ADR. Deux pièges surveillés : l'« optimisation prématurée » (on ne construit pas de flux avant d'avoir mesuré la voie simple) et la « magie » (aucun chiffre partiel ni pourcentage inventé à l'écran). |
| `database-reviewer` | Le filtre porte sur une colonne indexée. On pagine par clé (`WHERE id > $last` plutôt qu'`OFFSET`), et c'est exactement le rôle des tranches d'`Item_ID`. Jamais de `SELECT *`. On contrôle aussi les types, les valeurs vides, l'unicité de la clé et la complétude (lignes reçues = lignes attendues). |

## 1. Ce que le tableau doit lire

Anand veut des chiffres « à jour, calculés au chargement », sur tout le groupe :

- les m² par site, par service ou par département ;
- le remplissage des fiches ;
- les changements par site et par bloc ;
- les locaux à risque (amiante, produits dangereux, RX, et tous les locaux RF).

- **Lignes** : seulement `Existe? = Oui`, soit **10 029 sur 57 244** (17,5 %). Les 47 214 lignes « Non » sont des lignes préparées. Les charger coûterait 5,7 fois plus de lignes, et elles fausseraient les m² : les lignes qui ne sont pas « Oui » portent **7 082 m²**, puisque 119 623 m² toutes lignes − 112 541 m² existants (somme des blocs du relevé).
- **Colonnes** : la clé (`ID`, `Item_ID`, `Title`), `Service`, `Surface`, les champs du remplissage (liste fixée par A) et les champs de risque (`Amiante`, `Produit Dangereux?`, `RX?`, `Degré de protection incendie`). Cela fait environ 30 colonnes. Le remplissage exige presque toute la fiche : `ShowColumns` fera donc gagner peu, alors que le filtre `Existe = Oui` fera gagner beaucoup.
- **Petites listes** : `MIHA - Journal des locaux` (0 ligne aujourd'hui), `Heloise - Room Change Request` (24) et ses détails (14), `HEL-ISE_Influences_Externes` (34) si A compte les influences.
- **Quand lire** : à l'ouverture du tableau, pas au démarrage de MIHA. C'est la règle de T10 : un technicien qui n'ouvre jamais le tableau ne doit pas le payer.

## 2. Faits mesurés (aucun autre chiffre n'est une mesure)

| Fait | Source |
|---|---|
| HEL-ISE : 57 244 lignes ; `Item_ID` de 1 à **66 505** ; Existe Oui 10 029, Non 47 214, vide 1 | `T19/data/locaux_agregats.json` |
| API REST, navigateur : les 57 244 lignes en **14,5 s**, 12 appels de 5 000 lignes, 34 colonnes (≈ 1,2 s par appel) | idem, `releve` |
| Power Apps, aperçu Studio, toutes colonnes : 2 000 lignes (tronquées) en **7 321 ms** ; 201 lignes en **1 090 ms** | `T10/CONSIGNE.md`, `DONNEES_REELLES` |
| Index de HEL-ISE : Titre, Bloc, **Item_ID (nombre)**, Créé, Modifié ; `Existe?` est un texte non indexé | `T12/SHAREPOINT.md`, `T13/DONNEES.md` |
| Un filtre qui dépasse 5 000 lignes est refusé, qu'il porte sur une colonne non indexée (`Service`) ou sur `startswith(Title,'CHN/')` (7 200 lignes) | `T13/DONNEES.md` |
| SharePoint : sur `ID`, seul `=` est délégable | `T10/donnees.md` |
| Limite de lignes de l'appli : 2 000 | `T10/CONSIGNE.md` |
| V2 : `SCR_chargement_Data_Base` lit 35 tranches de 2 000 `Item_ID` (jusqu'à 70 000), en séquence, toutes colonnes, dans `alldata` | `src/screens/SCR_chargement_Data_Base.pa.yaml:6-43` |
| Gel du fil principal causé par des formules lourdes : 55 s avant T14, 1 s après | `T14/MESURES.md` |
| 9/12 au matin : un envoi en erreur répété 3 600 fois a fait limiter le compte (« Throttle ») | `docs/T13_journal_sharepoint.md` |
| `MIHA - Index de recherche` : 6 051 lignes (489 services, 5 562 noms par étage), calculées le 9/12 entre 6 h 40 et 7 h 05 sur « 53 943 locaux des 402 BU » ; tenue à jour **seulement** par les écritures de MIHA (`Scr_Relire`, `Scr_Utilisation`) | `docs/T13_journal_sharepoint.md`, `tools/miha_t12.py:1174-1189` |
| `Concurrent` : « seule une poignée de formules peut être évaluée en même temps », selon l'appareil. L'ordre n'est pas prévisible, et les branches ne doivent pas dépendre l'une de l'autre | [Microsoft, Concurrent](https://learn.microsoft.com/en-us/power-platform/power-fx/reference/function-concurrent) |
| Un flux appelé par une appli doit répondre en **120 s** | [Microsoft, flux asynchrone](https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/asychronous-flow-pattern) |
| Power Automate : les flux déclenchés par Power Apps relèvent du profil « Moyen », qui autorise 100 000 éléments paginés (5 000 en profil « Bas »). « Appliquer à chacun » accepte un parallélisme de 1 à 50. Les messages sont limités à 100 Mo | [Microsoft, limites](https://learn.microsoft.com/de-de/power-automate/limits-and-config) |
| Le connecteur SharePoint est standard ; il est limité à **600 appels par 60 s et par connexion** ; il offre l'action « Envoyer une requête HTTP à SharePoint » | [Microsoft, connecteur SharePoint](https://learn.microsoft.com/connectors/sharepoint) |
| Office 365 Groups « Envoyer une requête HTTP V2 » (standard) n'accepte que le segment `/groups` | [Microsoft, Office 365 Groups](https://learn.microsoft.com/en-us/connectors/office365groups/) ; déjà noté en `T17/C/CONFRONTATION.md` §3 |
| Graph sur une colonne non indexée : il faut l'en-tête `Prefer: HonorNonIndexedQueriesWarningMayFailRandomly`, et la requête « peut échouer sur les grandes listes » | [Microsoft Q&A, Graph > 5 000](https://learn.microsoft.com/en-us/answers/questions/1255945/use-graph-api-get-items-on-a-sharepoint-list-with) |

**Modèle de coût en Power Apps (EST.)** : la droite qui passe par les deux mesures Studio donne **394 ms par requête + 3,46 ms par ligne**.
Ces deux points ont été pris avec toutes les colonnes et un filtre `StartsWith`, en aperçu Studio, plus lent que l'appli publiée (T14).
Par ligne, Power Apps coûte environ 14 fois plus que l'API REST (3,46 ms contre 0,25 ms). Une seule question décide de tout le reste :
ce coût vient-il des pages internes du connecteur (du réseau, qu'on peut paralléliser) ou du traitement dans le navigateur (qu'on ne peut pas paralléliser) ?
**La mesure M1 répond à cette question** (§8).

## 3. Les voies comparées

### Voie 1 — `ClearCollect` par tranches de 2 000 `Item_ID` (proposition d'Anand)
- **Pourquoi elle tient** : `Item_ID` est un nombre indexé. `>` et `<=` sur un nombre se délèguent, et chaque tranche filtre au plus 2 000 numéros. Elle reste donc sous le seuil de 5 000 et sous la limite de l'appli. Avec `ID`, ce serait impossible : seul `=` s'y délègue. Anand a choisi la bonne clé : c'est une pagination par clé.
- **Corrections à apporter à la citation** :
  - il faut aller jusqu'à 66 505, pas 58 000. Cela donne **34 tranches**, et la borne doit être relue à chaque chargement, car `Item_ID` grandit avec les créations ;
  - **9 261 numéros** ne correspondent à aucune ligne (13,9 %), à condition qu'`Item_ID` soit unique. Ces trous ne posent pas de problème, mais les tranches n'ont pas toutes le même nombre de lignes ;
  - l'unicité d'`Item_ID` et le nombre de lignes sans `Item_ID` **ne figurent pas dans le relevé**. Une ligne sans `Item_ID` ne serait jamais lue. Une tranche qui reviendrait avec 2 000 lignes trahirait des doublons. Contrôle : **M0**.

| Variante | Requêtes visibles | Lignes reçues | Durée **EST.** (modèle, aperçu) | Mémoire **EST.** |
|---|---|---|---|---|
| 1a. Telle que citée, en séquence, toutes colonnes (= V2 `alldata`) | 34 | 57 244 | ≈ 210 s (3 min 30) | plusieurs dizaines de Mo, toutes les lignes gardées |
| 1b. 1a + `Concurrent` par vagues de 4 | 34 | 57 244 | 55 s (réseau) à 210 s (navigateur) | idem |
| 1c. 1b + `ShowColumns` (environ 30 colonnes) | 34 | 57 244 | à peine moins que 1b (presque toute la fiche est utile) | un peu moins |
| **1d. 1c + `'Existe?' = "Oui"` dans le filtre (côté serveur)** | 34 | **10 029** | **12 s (réseau) à 48 s (navigateur)** | quelques Mo : seulement 16 champs calculés par local |
| 1e. 1d avec des tranches de 5 000 numéros, si M0 le permet | 14 | 10 029 | 10 à 40 s | idem |

- **Risques** :
  - Le filtre combiné `Item_ID` (indexé) et `Existe?` (non indexé) doit être accepté par SharePoint, car l'index borne déjà la tranche à 2 000 lignes. Je le crois accepté, sans l'avoir vérifié : c'est **M2**. S'il est refusé, on filtre dans l'appli tranche par tranche (variante 1c), soit 5,7 fois plus de lignes : c'est là que la voie 2 l'emporte.
  - Le traitement d'une vague bloque le fil principal (cf. T14) : chaque vague ne traite que ses environ 300 lignes existantes (EST., 10 029 / 34).
  - Si le connecteur pagine par petites pages, la variante 1a enverrait des centaines d'appels en moins d'une minute, face à la limite de 600 par 60 s. M1 compte ces appels.
  - Pas de relance automatique en boucle : l'incident « Throttle » du 9/12 rappelle ce que cela coûte. Une tranche en échec se relit sur clic.
- **Ce qui reste vrai « au chargement »** : chaque tranche est lue à son tour, pendant la durée de la lecture. Un local modifié pendant ces quelques secondes peut être lu avant ou après le changement. Le risque est faible : 4 locaux modifiés du 1er au 8 décembre, tous sites confondus (`DONNEES_REELLES`).

### Voie 2 — un « GET » depuis un flux Power Automate
- **Graph, tel que cité** :
  - depuis Power Apps, aucune voie standard : le seul segment admis est `/groups` ;
  - depuis un flux, il faut le connecteur HTTP (**premium**) et une application Entra ID avec le consentement de l'administrateur ;
  - Graph se heurte aux mêmes index, et le filtre sur une colonne non indexée « peut échouer sur les grandes listes ».
  
  **Graph n'apporte donc rien ici.**
- **La même requête GET par l'API REST de SharePoint** passe par l'action standard « Envoyer une requête HTTP à SharePoint ». C'est l'API du relevé (14,5 s pour toute la liste, en séquence). Le flux lit 14 tranches de 5 000 `Item_ID` en parallèle, garde les lignes existantes, les réduit à une ligne de texte courte par local et répond à l'appli. Structure au §7.
- **Durée EST.** : 5 à 20 s si la lecture en parallèle fonctionne, jusqu'à environ 37 s si les 14 pages passent l'une après l'autre. Détail :
  - lecture : 1,2 à 3 s en parallèle, environ 17 s en séquence (14 × 1,2 s mesuré) ;
  - filtrage et mise en forme dans le flux : 1 à 10 s, non mesuré ;
  - démarrage et réponse du flux : 1 à 5 s, non mesuré ;
  - découpage par Power Apps de 10 029 lignes : 1 à 5 s, non mesuré.
  
  La limite est de 120 s.
- **Mémoire EST.** : une chaîne d'environ 1 Mo (10 029 lignes × environ 100 caractères), puis les mêmes 10 029 lignes calculées qu'en 1d.
- **Pour** : SharePoint lit vite (pages de 5 000), et Power Apps ne reçoit que des lignes utiles. Une seule requête part de l'appli : la limite de 600 appels par minute ne joue pas.
- **Contre** :
  - il faut un artefact nouveau, hors du canal YAML de Claude : Anand construit le flux dans Power Automate ;
  - le flux est une **boîte noire**, sans avancement intermédiaire ;
  - une stratégie DLP (SharePoint seul : rien de neuf), et le flux tourne avec la connexion de l'utilisateur, donc avec les mêmes droits (`T17/C/CONFRONTATION.md` §3.8) ;
  - environ 20 actions par lecture, sur un plafond de 6 000 requêtes par utilisateur et par 24 h (T17 C) ;
  - la liste des colonnes est maintenue à deux endroits ;
  - la taille de réponse admise par Power Apps n'est pas documentée dans les pages lues (**M7**).
- **Vrai au chargement** : oui, pendant les quelques secondes que dure la lecture côté serveur.

### Voie 3 — autres voies
- **3a. `MIHA - Index de recherche`** (6 051 lignes) : 489 lignes de services, une requête, environ 2 s (EST.). **Rejetée comme source** :
  - elle a été calculée sur 53 943 lignes **sans filtre `Existe`**, donc avec des lignes « Non » ;
  - **sans CHM** : 57 244 − 53 943 = 3 301, soit les 3 300 lignes de CHM, hors des 402 BU (§4, D3), et une ligne de plus ;
  - elle n'est pas tenue à jour par la V2 ni par les modifications faites directement dans SharePoint ;
  - elle ne contient ni remplissage ni risques.
  
  Elle n'est donc ni à jour ni complète. Elle reste l'index de la recherche, rien de plus.
- **3b. Agrégats précalculés** (nouvelle liste remplie par un flux de nuit ou à chaque modification) : une requête de quelques centaines de lignes, environ 1 s (EST.). **Rejetée** :
  - c'est le contraire de « calculés au chargement » (il faudrait afficher « calculé à 2 h ») ;
  - il faut créer une liste, donc l'accord d'Anand ;
  - un flux déclenché à chaque modification ajoute une écriture à chaque modification.
  
  Elle ne redevient une option que si Anand assouplit sa demande.
- **3c. Rattrapage par `Modifié`** : c'est un **complément** des voies 1 et 2, pas une source. Après la première lecture complète de la session, une réouverture du tableau ne relit que `Filter('HEL-ISE', 'Modifié' > gTdbLu)`. Cette colonne est indexée, le filtre est délégable, il ramène quelques lignes, et les agrégats se recalculent.
  - **EST.** : environ 1 s de lecture (201 lignes ont été mesurées en 1 090 ms) plus le recalcul (M5).
  - **Vrai au chargement**, sauf pour les **suppressions**, que ce filtre ne voit pas : « Actualiser » relit tout (question Q4).
  - Au-delà de 2 000 lignes modifiées (un import, par exemple), c'est la relecture complète.

### Synthèse

| Voie | Première ouverture **EST.** | Réouverture | Vrai au chargement | Nouvel artefact | Avancement honnête |
|---|---|---|---|---|---|
| 1a citée | ≈ 210 s | ≈ 210 s | oui | non | par tranche |
| **1d (+3c)** | **12 à 48 s** | **≈ 1 à 2 s** | oui (sauf suppressions entre deux lectures complètes) | non | **par tranche** |
| 2 flux REST (+3c) | 5 à 37 s | ≈ 1 à 2 s | oui (idem) | flux standard | par étape seulement |
| 2 Graph | ≈ voie 2 | idem | oui | flux + HTTP **premium** + application Entra ID | par étape |
| 3a index | ≈ 2 s | ≈ 2 s | **non** (et sans CHM, sans `Existe`) | non | — |
| 3b précalcul | ≈ 1 s | ≈ 1 s | **non** (heure du calcul) | liste + flux | — |

## 4. Constats sur les données qui touchent le chargement (`database-reviewer`)

- **D1** `Item_ID` : unicité et valeurs vides non relevées. 9 261 numéros sont sans ligne. C'est la mesure M0.
- **D2** `Existe?` est un **texte** non indexé. Seul, son filtre serait refusé (le seuil s'applique, comme pour `Service`). Combiné à la tranche d'`Item_ID`, il reste à vérifier (M2). Aucune modification d'index n'est demandée : `Item_ID` est déjà indexé.
- **D3** **CHM** : 3 300 lignes dans HEL-ISE (1 028 existantes, blocs A, P et T), mais aucun CHM dans les 402 Business Units ni dans la Liste des sites. À l'inverse, **CON** (Constantinople, Mons) a 3 blocs, A, P et T, dans les BU et aucune ligne dans HEL-ISE. **Hypothèse** : CHM dans HEL-ISE = CON dans les référentiels.
  - Conséquence : regrouper par pôle via `colSites` laisserait CHM orphelin. Le tableau groupe par le code de HEL-ISE et range un code inconnu des BU « hors référentiel » (maquette, pied du tableau). Question Q2.
- **D4** Site, bloc et étage sont tirés de `Title` (`SITE/BLOC/ETAGE/NUM`), la même clé que celle de l'étage MIHA (`StartsWith(Title, …)`). Un clic sur un bloc ouvre donc exactement les locaux que l'écran Étage lira. Un `Title` à moins de 3 parties est rangé sous le bloc « ? » et compté à part. M0 vérifie que `Title` concorde avec les colonnes Site et Bloc.
- **D5** Services : on regroupe sur `Lower(Trim(Service))`, en gardant le premier libellé lu. Aucune correction n'est faite à la lecture (casse, « 0 » à CHT, « circulation » : A et B décident de l'affichage).
- **D6** Surface : `Sum` ignore les vides. Chaque somme garde sa couverture `NSurf` sur `N` (règle de T17 : « toute somme avec sa couverture n/N »). CHW et CHM n'ont aucune surface : 0 sur 719 et 0 sur 1 028.
- **D7** Le journal MIHA est lu en entier aujourd'hui (0 ligne). À 2 000 lignes, il serait tronqué : le chargeur le signale (`TdbPlein`), et il faudra alors un filtre sur `Créé`, avec un index à demander.

## 5. Recommandation (ADR-T19-C1)

- **Contexte** : Anand veut des chiffres à jour au chargement sur 57 244 lignes. Il a peur des temps de chargement (T10). La voie V2 coûte environ 3 min 30 (EST.).
- **Décision** : **voie 1d**.
  - Des tranches de 2 000 `Item_ID` avec `'Existe?' = "Oui"` côté serveur et `ShowColumns`.
  - Des vagues de 4 tranches en `Concurrent`, cadencées par un `Timer` pour que l'avancement s'affiche vraiment.
  - Chaque vague est réduite à ses lignes calculées, puis les agrégats sont calculés une fois.
  - À la réouverture, **rattrapage 3c** par `Modifié`.
  
  La **voie 2** (flux, API REST de SharePoint, connecteurs standard) est **préparée comme repli** (§7), sans être construite.
- **Seuil de bascule, après M1 à M3 en Studio** (environ une demi-heure, EST.) :
  - durée projetée ≤ 15 s : voie 1d ;
  - de 15 à 30 s : voie 1d, puis mesure M4 dans l'appli publiée, plus rapide que Studio ;
  - au-delà de 30 s, ou si le filtre `Existe` est refusé : voie 2.
- **Pourquoi 1d d'abord** :
  - c'est la voie d'Anand ;
  - aucun nouvel artefact, aucune licence, aucune DLP, aucune liste à modifier ;
  - Claude l'écrit entièrement en YAML ;
  - mêmes connexions et mêmes droits qu'aujourd'hui ;
  - avancement honnête, tranche par tranche ;
  - elle se mesure en environ une demi-heure (EST.).
- **Conséquences** :
  - 38 requêtes visibles à la première ouverture (bornes, 3 listes de changements, 34 tranches) ;
  - un Timer, le seul de l'écran (règle E de DECISIONS) ;
  - le calcul du remplissage vit dans l'appli (un seul endroit, généré depuis la liste de A).
- **Rejetés** :
  - 1a (≈ 3 min 30, 5,7 fois trop de lignes) ;
  - Graph (premium, sans gain) ;
  - 3a (faux et incomplet) ;
  - 3b (pas au chargement, nouvelle liste).
- **Budgets proposés**, à valider par Anand (Q1). Appli publiée, médiane de 5 essais, maximum toléré à 1,5 fois le budget comme en T10 :
  - **première ouverture ≤ 15 s** ;
  - **réouverture ≤ 2 s** ;
  - calcul des agrégats ≤ 1,5 s ;
  - aucune pause du fil principal de plus de 1 s pendant la lecture.

## 6. Code proposé (voie 1d)

Syntaxe en-US, comme dans les YAML d'écran. `build.py` produit la version FR d'`App.Formulas`.
Le nom de l'écran (`Scr_TdbLocaux`) et ses contrôles d'affichage reviennent à B. Ici, seuls le chargeur et l'état « chargement » sont décrits.
Leçon de T14 : dans `IfError`, les deux branches finissent par un `Set`, jamais par une table (sinon Studio refuse tout l'`OnVisible`).

### 6.1 App.Formulas
```
TdbTranche = 2000;                  // numéros Item_ID par tranche (5000 si M0 le permet : 14 tranches)
TdbVague = 4;                       // tranches lues en même temps ; à régler par M3 (2, 4, 6, 8)
TdbPlein(n: Number): Boolean = n >= 2000;   // limite de lignes de l'appli : tranche peut-être incomplète
// Grille des tranches : une seule image pour les 34 cases (pas 34 contrôles). Du <text> dans un SVG, comme ChargeSvg.
TdbGrilleSvg(nb: Number, lues: Number, cours: Number, pleines: Text, echecs: Text,
             cLu: Text, cCours: Text, cTrait: Text, cAlerte: Text, cDanger: Text, cEncre: Text, cVide: Text): Text =
  "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 591 52'>" &
  Concat(Sequence(nb), With({i: Value, x: Mod(Value - 1, 17) * 35, y: RoundDown((Value - 1) / 17, 0) * 28},
    With({e: If(";" & i & ";" in echecs, "echec", ";" & i & ";" in pleines, "plein", i <= lues, "lu", i <= lues + cours, "cours", "att")},
      "<rect x='" & (x + 0.5) & "' y='" & (y + 0.5) & "' width='30' height='23' fill='" & If(e = "lu", cLu, "none") &
      "' stroke='" & Switch(e, "echec", cDanger, "plein", cAlerte, "cours", cCours, "lu", cLu, cTrait) & "'/>" &
      "<text x='" & (x + 15.5) & "' y='" & (y + 16) & "' text-anchor='middle' font-family='Segoe UI' font-size='11' fill='" &
      If(e = "lu" || e = "cours", cEncre, cVide) & "'>" & i & "</text>")), "") & "</svg>");
```
Le compteur de A (`Rens` et `Appl` dans `TdbLigne`, plus bas) est **généré par `build.py`** depuis la liste des champs de A, sur le modèle de `COLS` (`tools/miha_t12.py:858`). Je ne l'écris pas à la main.

### 6.2 Lecture complète : bouton caché `tdb_btnLire`, appelé par `OnVisible` et par « Actualiser »
```
=Set(gTdbT0, Now()); Set(gTdbDepuis, DateAdd(Now(), -1, TimeUnit.Minutes));
Set(gTdbEtat, "bornes"); Set(gTdbErrBornes, ""); Set(gTdbLues, 0); Set(gTdbArret, false);
Clear(colTdbLoc); Clear(colTdbTr);
Concurrent(
    IfError(Set(gTdbMax, First(Sort('HEL-ISE', Item_ID, SortOrder.Descending)).Item_ID), Set(gTdbErrBornes, FirstError.Message)),
    IfError(ClearCollect(colTdbJournal, ShowColumns('MIHA - Journal des locaux', Title, Champ, Origine, 'Créé')); Set(gTdbErrJ, false), Clear(colTdbJournal); Set(gTdbErrJ, true)),
    IfError(ClearCollect(colTdbHelR, ShowColumns('Heloise - Room Change Request', Title, Date, Site)); Set(gTdbErrHR, false), Clear(colTdbHelR); Set(gTdbErrHR, true)),
    IfError(ClearCollect(colTdbHelD, ShowColumns('Heloise - Room Change Request Details', ID_Request, Room_Number, Site, 'Créé')); Set(gTdbErrHD, false), Clear(colTdbHelD); Set(gTdbErrHD, true)));
If(IsBlank(gTdbErrBornes) && gTdbMax > 0,
    Set(gTdbNb, RoundUp(gTdbMax / TdbTranche, 0)); Set(gTdbProch, 1); Set(gTdbOccupe, false);
    Set(gTdbEtat, "tranches"); Set(gTdbTic, true),
    Set(gTdbEtat, "erreur"); Set(gMsg, "HEL-ISE n'a pas pu être lue (bornes) : " & gTdbErrBornes))
```
`OnVisible` : `If(gTdbEtat in ["pret", "partiel"], Select(tdb_btnRattraper), !(gTdbEtat in ["bornes", "tranches", "calcul"]), Select(tdb_btnLire))`.

### 6.3 Timer `tdb_tmrTr`, seul Timer de l'écran
`Duration: =50`, `Repeat: =true`, `AutoStart: =false`, `Start: =gTdbTic`, `Visible: =false`. Au plus environ 0,5 s d'attente cumulée sur 9 vagues (EST.).
```
=If(gTdbOccupe, Set(gTdbMaintenant, Now()),            // pendant une vague : rafraîchit « temps écoulé »
 gTdbEtat = "tranches",
  Set(gTdbOccupe, true);
  With({k: gTdbProch, n: gTdbNb, t: TdbTranche},
    Concurrent(   // une collection par branche : la doc ne couvre pas deux branches qui écrivent la même
      IfError(ClearCollect(colTrA, ShowColumns(Filter('HEL-ISE', Item_ID > (k - 1) * t && Item_ID <= k * t && 'Existe?' = "Oui"), <COLONNES>)); Set(gTrErrA, ""), Clear(colTrA); Set(gTrErrA, FirstError.Message)),
      If(k + 1 <= n, IfError(ClearCollect(colTrB, ShowColumns(Filter('HEL-ISE', Item_ID > k * t && Item_ID <= (k + 1) * t && 'Existe?' = "Oui"), <COLONNES>)); Set(gTrErrB, ""), Clear(colTrB); Set(gTrErrB, FirstError.Message)), Clear(colTrB); Set(gTrErrB, "")),
      If(k + 2 <= n, /* idem colTrC, tranche k + 2 */ , Clear(colTrC); Set(gTrErrC, "")),
      If(k + 3 <= n, /* idem colTrD, tranche k + 3 */ , Clear(colTrD); Set(gTrErrD, "")));
    Collect(colTdbTr, Filter(Table(
      {Tr: k, N: CountRows(colTrA), Err: gTrErrA}, {Tr: k + 1, N: CountRows(colTrB), Err: gTrErrB},
      {Tr: k + 2, N: CountRows(colTrC), Err: gTrErrC}, {Tr: k + 3, N: CountRows(colTrD), Err: gTrErrD}), Tr <= n));
    ClearCollect(colTrTous, colTrA, colTrB, colTrC, colTrD);
    Collect(colTdbLoc, ForAll(colTrTous As r, <TdbLigne(r)>));          // environ 300 lignes par vague (EST.)
    Clear(colTrA); Clear(colTrB); Clear(colTrC); Clear(colTrD); Clear(colTrTous);
    Set(gTdbLues, Min(k + TdbVague - 1, n)); Set(gTdbProch, k + TdbVague));
  If(gTdbProch > gTdbNb || gTdbArret, Set(gTdbTic, false); If(gTdbArret, Set(gTdbEtat, "arrete"), Select(tdb_btnCalculer)));
  Set(gTdbOccupe, false))
```
`<TdbLigne(r)>` est généré : une ligne lue devient 16 champs.
```
With({p: Split(r.Title, "/")},
 {ID: r.ID, ItemID: r.Item_ID, Code: r.Title, Site: First(p).Value,
  Bloc: IfError(Index(p, 2).Value, "?"), Etage: IfError(Index(p, 3).Value, "?"),
  Service: Trim(r.Service), ServiceCle: Lower(Trim(r.Service)), Surface: r.Surface,
  Rens: If(IsBlank(r.'Nom local'), 0, 1) + If(IsBlank(r.Service), 0, 1) + … + If(r.Extraction && !IsBlank(r.Nom_GE), 1, 0),   // liste de A
  Appl: <nombre de champs de A> + If(r.Extraction, 1, 0) + If(r.Pulsion, 1, 0),        // champs liés : seulement s'ils s'appliquent
  Amiante: r.Amiante.Value = "Oui", Dangereux: r.'Produit Dangereux?'.Value = "Oui", RX: r.'RX?'.Value = "Oui",
  RF: !IsBlank(r.'Degré de protection incendie'.Value), RFVal: r.'Degré de protection incendie'.Value})
```

### 6.4 Calcul, une seule fois : bouton caché `tdb_btnCalculer`
```
=Set(gTdbEtat, "calcul"); Set(gT2, Now());
ClearCollect(colTdbBloc, ForAll(GroupBy(colTdbLoc, Site, Bloc, L) As g,
  {Site: g.Site, Bloc: g.Bloc, N: CountRows(g.L), M2: Sum(g.L, Surface), NSurf: CountIf(g.L, !IsBlank(Surface)),
   Rens: Sum(g.L, Rens), Appl: Sum(g.L, Appl), NAmiante: CountIf(g.L, Amiante), NDangereux: CountIf(g.L, Dangereux),
   NRX: CountIf(g.L, RX), NRF: CountIf(g.L, RF)}));
ClearCollect(colTdbSite, ForAll(GroupBy(colTdbBloc, Site, B) As g,
  {Site: g.Site, NBlocs: CountRows(g.B), N: Sum(g.B, N), M2: Sum(g.B, M2), NSurf: Sum(g.B, NSurf), Rens: Sum(g.B, Rens),
   Appl: Sum(g.B, Appl), NAmiante: Sum(g.B, NAmiante), NDangereux: Sum(g.B, NDangereux), NRX: Sum(g.B, NRX), NRF: Sum(g.B, NRF)}));
ClearCollect(colTdbServ, ForAll(GroupBy(colTdbLoc, Site, ServiceCle, L) As g,
  {Site: g.Site, ServiceCle: g.ServiceCle, Libelle: First(g.L).Service, N: CountRows(g.L), M2: Sum(g.L, Surface), NSurf: CountIf(g.L, !IsBlank(Surface))}));
ClearCollect(colTdbRisque, Filter(colTdbLoc, Amiante || Dangereux || RX || RF));
ClearCollect(colTdbChg, ForAll(colTdbJournal As j, With({p: Split(j.Title, "/")}, {Site: First(p).Value, Bloc: IfError(Index(p, 2).Value, "?"), Source: "MIHA", Quand: j.'Créé'})));
Collect(colTdbChg, ForAll(colTdbHelD As h, With({p: Split(h.Room_Number, "/")}, {Site: First(p).Value, Bloc: IfError(Index(p, 2).Value, "?"), Source: "Heloise", Quand: h.'Créé'})));
Set(gTdbLu, gTdbDepuis);
Collect(colMesures, {Etape: "tdb-complet", Ms: DateDiff(gTdbT0, Now(), TimeUnit.Milliseconds), MsCalcul: DateDiff(gT2, Now(), TimeUnit.Milliseconds),
  Lignes: CountRows(colTdbLoc), Tranches: gTdbNb, Vague: TdbVague});
Trace("T19", TraceSeverity.Information, {moment: "tdb-complet", ms: DateDiff(gTdbT0, Now(), TimeUnit.Milliseconds), lignes: CountRows(colTdbLoc)});
Set(gTdbEtat, If(CountIf(colTdbTr, !IsBlank(Err) || TdbPlein(N)) = 0, "pret", "partiel"))
```
- Les écrans de B lisent `colTdbSite`, `colTdbBloc`, `colTdbServ`, `colTdbRisque` et `colTdbChg` : ce sont de petites collections. Elles ne recalculent **jamais** un `GroupBy` dans un `Items`, pour éviter le gel décrit en T14.
- Le site choisi filtre `colTdbBloc` (47 blocs) et `colTdbServ` : aucune requête.
- Un clic sur un bloc fait `Set(gNav, …)` puis ouvre la coupe ou l'étage existants.

### 6.5 Réouverture : rattrapage par `Modifié`, bouton caché `tdb_btnRattraper`
```
=Set(gT3, Now());
With({depuis: gTdbLu},
  Set(gTdbDepuisR, DateAdd(Now(), -1, TimeUnit.Minutes));
  IfError(
    ClearCollect(colTdbModif, ShowColumns(Filter('HEL-ISE', 'Modifié' > depuis), <COLONNES>, 'Existe?'));
    If(TdbPlein(CountRows(colTdbModif)), Select(tdb_btnLire),                       // import massif : relecture complète
      RemoveIf(colTdbLoc, ID in colTdbModif.ID);                                      // modifié, ou passé de Oui à Non
      Collect(colTdbLoc, ForAll(Filter(colTdbModif, 'Existe?' = "Oui") As r, <TdbLigne(r)>));
      Set(gTdbLu, gTdbDepuisR);
      Collect(colMesures, {Etape: "tdb-rattrapage", Ms: DateDiff(gT3, Now(), TimeUnit.Milliseconds), Lignes: CountRows(colTdbModif)});
      If(CountRows(colTdbModif) > 0, Select(tdb_btnCalculer))),
    Set(gMsg, "Rattrapage impossible : chiffres lus à " & Text(gTdbLu, "hh:mm") & ". Utilisez Actualiser.")))
```
- Pendant « Actualiser », les chiffres précédents restent affichés, en opacité réduite, avec « lus à hh:mm ». C'est la règle de `dataviz/interaction.md` : « Refetch keeps the frame ».
- Les « … » ne servent qu'à la toute première lecture.

### 6.6 Arrêt, échec, tranche pleine
- **« Arrêter la lecture »** : `Set(gTdbArret, true)`. La vague en cours se termine, puis l'état passe à « arrete » : « Lecture arrêtée après n tranches : aucun chiffre calculé », avec le bouton « Reprendre », qui repart de `gTdbProch`.
- **Tranche en échec** (`Err` non vide) : état « partiel », bandeau « Tranches non lues : 7, 19 », bouton « Relire ces tranches ». Il fait un `ForAll(Filter(colTdbTr, !IsBlank(Err)) As e, Collect(colTrTous, ShowColumns(Filter('HEL-ISE', …e.Tr…), <COLONNES>)))`, puis le traitement et le calcul. Jamais de relance automatique.
- **Tranche pleine** (`N` = 2 000) : avec une clé unique, une tranche ne peut pas dépasser 2 000 lignes, mais une tranche de 2 000 lignes exactement ne se distingue pas d'une tranche tronquée. L'état passe alors à « partiel » avec « Tranche n peut-être incomplète (Item_ID en double ?) ». Les chiffres restent affichés et portent la mention « incomplets ».
- **Panne simulée** pour la recette : `If(Param("panne") = "tranche" & k, Error({Kind: ErrorKind.Custom, Message: "Panne simulée"}), ClearCollect(…))`.

### 6.7 L'état « chargement » à l'écran (maquette C1, C2)
Environ 10 contrôles :
- un Label `Live = Polite` pour l'étape (« 14 tranches lues sur 34 ») ;
- une Image pour la cote (`gTdbLues`, `TdbVague`, `gTdbNb`) ;
- une Image `TdbGrilleSvg` pour la grille, avec `pleines = Concat(Filter(colTdbTr, TdbPlein(N)), ";" & Tr) & ";"` et `echecs`, construit de la même façon ;
- un Label « temps écoulé » : `DateDiff(gTdbT0, gTdbMaintenant, TimeUnit.Seconds)` ;
- 4 icônes d'étape ;
- le bouton « Arrêter ».

Aucun pourcentage de lignes : le nombre de locaux existants n'est connu qu'à la fin, et une tranche couvre des numéros, pas un site.

## 7. Voie 2 prête : flux `MIHA_Locaux_Lecture` (connecteurs standard, construit par Anand si la bascule a lieu)

1. **Déclencheur** Power Apps (V2), sans paramètre. Variable `t0 = utcNow()`.
2. **Bornes** : « Envoyer une requête HTTP à SharePoint », GET `_api/web/lists/getbytitle('HEL-ISE')/items?$select=field_14&$orderby=field_14 desc&$top=1`.
3. **14 branches parallèles** T01 à T14, chacune un GET sur `_api/web/lists/getbytitle('HEL-ISE')/items?$select=ID,Title,field_7,field_9,field_12,<colonnes de A>&$filter=field_14 gt 0 and field_14 le 5000&$top=5000`, puis 5000 à 10000, et ainsi de suite jusqu'à 70 000.
   - En-tête : `Accept: application/json;odata=nometadata`.
   - Les branches sont fixes plutôt qu'un « Appliquer à chacun » parallèle : on évite d'écrire dans une variable depuis des itérations simultanées.
   - **Branche T15** : `field_14 gt 70000`. Elle doit revenir vide, sinon la réponse signale `horsbornes > 0` et l'appli l'affiche.
4. **Composer** `tout = union(body('T01')?['value'], …, body('T14')?['value'])`. Les lignes sont distinctes par `ID`.
5. **Filtrer le tableau** : `equals(item()?['field_7'], 'Oui')`. Si M7 montre que `and field_7 eq 'Oui'` est accepté dans le `$filter`, ce filtre passe côté serveur.
6. **Sélectionner** : une ligne de texte par local, au format `ID|Title|Service|Surface|masque|amiante|dangereux|rx|incendie`.
   - Le masque contient un caractère par champ de A : `if(empty(string(coalesce(item()?['x'], ''))), '0', '1')`, et pour un booléen `if(equals(item()?['Extraction'], true), '1', '0')`.
   - **Les noms internes des colonnes ajoutées** (Amiante, RX?, Nom_GE, la recherche Project_Info) ne sont pas dans nos relevés. Ils seront relevés en lecture seule avant de construire, comme pour M0.
7. **Répondre à une application ou un flux PowerApp** :
   - `donnees = join(body('Sélectionner'), decodeUriComponent('%0A'))` ;
   - `nlignes = length(body('Filtrer_le_tableau'))` ;
   - `nlues = length(outputs('tout'))` ;
   - `maxitemid` ;
   - `horsbornes` ;
   - `msserveur = div(sub(ticks(utcNow()), ticks(variables('t0'))), 10000)`.
8. **Connexions** : celles de l'utilisateur qui lance le flux, comme en T17 C §3.8. Le flux ne lit rien de plus que ce que l'utilisateur lit déjà.

**Côté appli** :
```
IfError(Set(gTdbRep, MIHA_Locaux_Lecture.Run()); Set(gTdbErrFlux, ""), Set(gTdbErrFlux, FirstError.Message))
```
- La branche d'erreur affiche « Lecture trop longue » si le délai de 120 s est dépassé, et l'erreur sinon.
- Ensuite :
  ```
  ClearCollect(colTdbLoc, ForAll(Filter(Split(gTdbRep.donnees, Char(10)), !IsBlank(Value)) As l,
    With({c: Split(l.Value, "|")}, … Rens: If(Mid(Index(c, 5).Value, 1, 1) = "1", 1, 0) + …)))
  ```
- **Contrôle** : `CountRows(colTdbLoc) = Value(gTdbRep.nlignes)`, sinon « Réponse incomplète ».
- Puis `tdb_btnCalculer` (§6.4), qui reste inchangé.
- « Ne plus attendre » ne fait qu'ignorer la réponse : Power Apps ne peut pas arrêter un flux lancé (maquette C3).

## 8. Plan de mesure

Le chronomètre passe par `colMesures` et `Trace` (protocole T10). Le Moniteur compte les appels. `Param("diag")` affiche les durées. La sonde du fil principal est celle de T14.

| # | Où | Quoi | Accepté si / décide |
|---|---|---|---|
| M0 | API REST, lecture seule (même accès que le relevé) | Unicité d'`Item_ID` ; lignes sans `Item_ID` ; nombre maximal de lignes existantes par tranche de 2 000 et de 5 000 ; `Title` cohérent avec Site et Bloc ; noms internes des colonnes de A | Unique, 0 vide : tranches de 2 000 sûres. Si le maximum par tranche de 5 000 reste sous 2 000 : variante 1e (14 requêtes) |
| M1 | Studio + Moniteur | Tranche 1 (`Item_ID` de 0 à 2 000), toutes colonnes puis `ShowColumns` : ms, nombre d'appels `getRows`, taille | Dit si les 3,46 ms par ligne viennent du réseau (pages internes) ou du navigateur |
| M2 | idem | Même tranche avec `'Existe?' = "Oui"` : avertissement de délégation ? refus de seuil ? ms, lignes (à comparer à M0) | Accepté : voie 1d. Refusé : voie 2 |
| M3 | idem | Vague de 4 tranches en `Concurrent` contre les mêmes en séquence, puis vagues de 2, 6 et 8 | Facteur réel de parallélisme. **Projection = 34 / W × durée d'une vague + calcul** : ≤ 15 s → 1d ; > 30 s → voie 2 |
| M4 | Appli publiée, Edge, PC Helora, 5 essais à froid (InPrivate) + 5 à chaud | Chargement complet, de bout en bout | Médiane ≤ 15 s, maximum ≤ 22,5 s. `CountRows(colTdbLoc)` = existants relevés le même jour par REST. Aucune tranche pleine ni en échec. 0 avertissement de délégation |
| M5 | idem | `MsCalcul` ; sonde T14 pendant la lecture | Calcul ≤ 1,5 s ; aucune pause de plus de 1 s |
| M6 | Gestionnaire des tâches d'Edge (Maj+Échap) | Mémoire de l'onglet avant, après la lecture, après le calcul | Valeurs notées ; seuil à fixer avec Anand selon les PC des techniciens |
| M7 | Si bascule | Flux : `msserveur`, durée vue de l'appli, `Len(donnees)`, coût du `Split`, `field_7 eq 'Oui'` accepté ? | Médiane ≤ 15 s, et toujours moins de 120 s |
| M8 | Appli publiée | Réouverture après une modification d'un local de test convenu avec Anand | ≤ 2 s ; le chiffre du bloc change |
| M9 | Appli publiée | `?panne=tranche7`, hors ligne, flux coupé | État « partiel » ou « erreur » nommé ; jamais de chiffre affiché comme complet |

## 9. La maquette de l'état « chargement »

- **C1, lecture par tranches** :
  - le tableau des sites est dessiné tout de suite depuis les référentiels déjà en mémoire, avec des « … » ;
  - à droite, quatre étapes : bornes, changements, tranches, calcul ;
  - la jauge est une **cote MIHA** : deux attaches chaudes, la partie lue en turquoise, la vague en cours hachurée ;
  - une grille de 34 tranches : lue, en cours, à lire, pleine, en échec ;
  - aucun chiffre partiel, et la raison est donnée à l'écran ;
  - « temps écoulé » est compté en direct (non simulé dans la maquette) ; le budget proposé est affiché.
- **C2, calcul** : 34 sur 34, **10 029** locaux existants (relevé du 9/12, 20 h 40), « Arrêter » est désactivé.
- **C3, repli par flux** : pas de pourcentage, une barre indéterminée, la limite de 120 s, « Ne plus attendre ».
- **Valeurs réelles uniquement** : 66 505, 34, 0, 24, 14, 10 029, CHM 1 028. Les « 14 tranches sur 34 » de C1 sont un état d'affichage, pas une donnée.

## 10. Questions pour Anand

- **Q1** : 15 s à la première ouverture du tableau dans la session, puis 2 s : est-ce acceptable ? Sinon, ce sera la voie 2 d'emblée, ou un précalcul, ce qui ne serait plus « calculé au chargement ».
- **Q2** : le CHM de HEL-ISE (1 028 locaux existants, blocs A, P et T) est-il le CON (Constantinople) des référentiels ? Sous quel nom l'afficher ?
- **Q3** : si la mesure fait basculer vers la voie 2, es-tu d'accord pour construire le flux `MIHA_Locaux_Lecture` (connecteurs standard, fiche du §7) ?
- **Q4** : le rattrapage ne voit pas un local supprimé entre deux lectures complètes ; « Actualiser » relit tout. Est-ce acceptable ?

## 11. Résumé (10 lignes)

1. Besoin : 10 029 locaux existants sur 57 244 lignes, environ 30 colonnes, plus 3 petites listes (journal, Heloise), lus à l'ouverture du tableau.
2. Mesuré : l'API REST lit la liste en 14,5 s ; Power Apps lit 2 000 lignes en 7,3 s. Par ligne, Power Apps coûte environ 14 fois plus.
3. Voie 1 citée (34 tranches d'`Item_ID`, toutes lignes) : ≈ 3 min 30 (EST.). La clé est bonne : nombre indexé, délégable, pagination par clé.
4. Voie 1d : filtre `Existe = Oui` côté serveur, colonnes utiles, vagues de 4 au Timer. EST. 12 à 48 s, avancement réel par tranche.
5. Voie 2 : un flux lit 14 pages de 5 000 par l'API REST de SharePoint (standard). EST. 5 à 37 s, mais c'est une boîte noire et un artefact de plus.
6. Graph n'apporte rien (premium, mêmes index). L'index de recherche est faux et incomplet (pas de filtre `Existe`, pas de CHM). Le précalcul n'est pas « au chargement ».
7. Recommandé : voie 1d, plus un rattrapage par `Modifié` à la réouverture (≈ 1 à 2 s) ; voie 2 prête en repli.
8. Bascule décidée par les mesures M1 à M3 en Studio (une demi-heure) : projection ≤ 15 s → 1d ; > 30 s ou filtre refusé → flux.
9. Données : l'unicité d'`Item_ID` n'est pas relevée (M0) ; CHM de HEL-ISE absent des référentiels (= CON ?) ; 7 082 m² portés par des lignes qui ne sont pas « Oui ».
10. Maquette : trois états, avec une cote qui montre les tranches lues, aucun chiffre partiel, le temps écoulé et le budget ; seules les valeurs du relevé sont affichées.
