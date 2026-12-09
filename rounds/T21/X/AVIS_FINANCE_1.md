# T21, avis de l'expert « gestion financière », tour 1

10 décembre 2026. Relecture faite en tant que directeur financier ou contrôleur de gestion d'un groupe hospitalier qui suit les
projets d'investissement (montants TVAC).

Documents lus : `T21/CONSIGNE.md`, `T21/X/EXPERTS.md`, `T21/A/PROPOSITION.md`, `SPEC_FLUX_EXPORT.md`, `SPEC_FLUX_JUSTIFICATIF.md`,
`T21/B/PROPOSITION.md`. Pour les règles et les droits, j'ai aussi lu `T17/ARBITRAGE.md`, `T17/CONSIGNE.md`,
`T18/A/CONFRONTATION.md` et `T18/C/SCHEMA_SHAREPOINT.md`. J'ai regardé une à une les 17 maquettes de A et les 16 de B. Dans
`t21_a.py`, j'ai lu les formules `ProjSomme`, `ProjComp`, `ProjTaux`, `ProjEcart`, `ProjRegle`, `ProjSeuil`, `ProjCourt`,
`ProjPct`, ainsi que l'enregistrement (`ENREGISTRER`, `MANQUE`, `INSTANT`) et `ProjetsCharger`. Dans `t21_b.py`, j'ai lu `FIL`, la
note de la file et ses tris.

Recalcul : un script indépendant, écrit dans `/tmp/finx/` et non livré, relit `rounds/T17/data/projets_actifs.json`,
`suivi_au.json` et `dates_projets.json`. Il ne réutilise aucune formule des tables. Les montants datent du relevé du 9/12/2026,
ce ne sont pas des données en direct. Le planning prend pour date du jour le 09/12/2026, celle des maquettes.
Paramètres pris en compte :
- « en cours » = Faisabilité, Programmation, Projet, Exécution ;
- R2 et R3 : seuls comptent les projets qui ont les deux montants et un budget > 0 ;
- seuils : 0 % pour l'engagé, 10 % pour l'estimation (T17 ARBITRAGE §4).

## 0. Profils appliqués

- **finance-billing-ops**
  - Je date l'instantané (relevé du 9/12, pas de lecture en direct).
  - Je sépare trois choses : le fait chiffré (recalcul), ce que le code fait vraiment (formules lues) et la recommandation
    (marquée « proposé »).
  - Je ne tire aucune conclusion d'un libellé d'écran sans l'avoir vérifié dans la formule.
- **quality-nonconformance**
  - Une écriture de montant est traitée comme un enregistrement réglementé : qui, quand, avant / après, pourquoi, sur quelle pièce.
  - La trace doit être protégée contre la personne contrôlée.
  - Toute anomalie doit pouvoir être détectée après coup : rapprochement, puis confinement.
  - Une règle qu'on ne peut pas calculer n'est jamais présentée comme un « 0 ».

## 1. Recalculs (valeur attendue, valeur affichée, verdict)

| # | Indicateur | Valeur attendue (recalcul) | Affiché par A | Affiché par B | Verdict |
|---|---|---|---|---|---|
| 1 | Projets en cours ; phases F / Pg / Pj / E | 119 ; 26 / 18 / 26 / 49 | 119 ; 26 / 18 / 26 / 49 (a1) | 119 ; mêmes onglets (t21b_1, 10, 13) | accord |
| 2 | Budget TVAC, somme et couverture | 38 483 768 € · 57/119 | 38,48 M€ · 57/119 | aucune somme (choix de B) ; couverture 57/119 (atlas) | accord |
| 3 | Estimation revue | 19 558 928 € · 24/119 | 19,56 M€ · 24/119 | couverture 24/119 | accord |
| 4 | Engagé | 18 159 750 € · 41/119 | 18,16 M€ · 41/119 | couverture 41/119 | accord |
| 5 | Facturé | 5 123 562 € · 45/119 | 5,12 M€ · 45/119 | couverture 45/119 | accord |
| 6 | Écart net (R2) | +5 744 718 € sur 12 | +5,74 M€ sur 12 projets | onglet « Écarts » 12 | accord (base non affichée : F3) |
| 7 | Taux d'engagement (R3) | 57,5 % sur 41 = 18 159 750 / **31 580 111 €** | 57,5 % sur 41 | — | accord (base non affichée : F2) |
| 8 | Taux de facturation (R3) | 15,5 % sur 45 = 5 123 562 / **33 113 111 €** | 15,5 % sur 45 | — | accord (base non affichée : F2) |
| 9 | Point A (engagé > budget + 0 %) | 3 : 000199 (+90 502 €, +3,9 %), 000068 (+28 140 €), 000234 (+10 812 €) | 3 | « Dépassements » 3, même ordre | accord |
| 10 | Point B (estimation > budget + 10 %) | 10 ; budget 3 372 460 €, estimation 9 388 128 €, engagé 7/10, facturé 7/10 | 10 ; 3,37 M€ 10/10 · 9,39 M€ 10/10 · 610 k€ 7/10 · 159 k€ 7/10 (a2c) | — | accord |
| 11 | Point C | 2 : 000209 (budget 0 €, estimation 550 000 €), 000249 (facturé 75 208 € > engagé 68 456 €) | 2 | « À vérifier » 2, motifs justes | accord |
| 12 | Point D (Exécution, aucun montant) | 13 | 13 | — | accord |
| 13 | Bassin Est, toutes phases | 58 · 12 367 467 € 25/58 · engagé / budget 45,8 % sur 17 | 58 · 12,37 M€ 25/58 · 45,8 % sur 17 | Est 58 (atlas) | accord |
| 14 | Bassin Ouest | 60 · 26 116 301 € 32/60 · 62,5 % sur 24 | identique | Ouest 60 | accord |
| 15 | Somme des deux bassins (HEL sans budget) | 38 483 768 € exactement | lignes affichées 12,37 + 26,12 = 38,49 M€, total 38,48 M€ | — | accord sur les valeurs ; écart d'**arrondi d'affichage** de 0,01 M€ (F13) |
| 16 | Jolimont | 25 · 7,79 M€ 13/25 · 6,41 M€ 10/25 · 2,81 M€ 11/25 · 642 k€ 11/25 · 39,3 % sur 11 ; phases 2 / 6 / 6 / 11 | identique (a2) | 25 | accord |
| 17 | Kennedy | 25 · 16,92 M€ 19/25 · 7,30 M€ 5/25 · 9,53 M€ 15/25 · 1,79 M€ 16/25 · 68,8 % sur 15 | identique (a7) | 25 ; couverture 19 / 5 / 15 / 16, Début 17, suivi 20 (t21b_11) | accord |
| 18 | Tubize | engagé / budget 135,2 % sur 1 ; en Exécution, facturé / budget 101,1 % sur 1 | identique, en rouge | 7 projets, aucun daté | accord |
| 19 | Exécution, Bassin Ouest | 25 · 21,40 M€ 22/25 · 6,15 M€ 3/25 · 13,39 M€ 21/25 · 4,15 M€ 21/25 · facturé / budget 19,4 % sur 21 | identique (a2d) | — | accord |
| 20 | Exécution, total | 49 · 30,46 M€ 36/49 · facturé / budget 17,5 % sur 34 | identique | 49 | accord |
| 21 | 000021 | engagé / budget 51,0 % ; facturé / budget 30,9 % ; écart non calculable (estimation vide) | identique (a3) | — | accord |
| 22 | 000033 | écart +681 078 € (+403,2 %) ; engagé / budget 0,3 % | « +681 k€ », 0,3 % | « +681 078 € (+403,2 % du budget) » | accord sur la valeur ; format différent (F13) |
| 23 | 000180 | écart +2 925 300 € (+19 502,0 %) | — | « +2 925 300 € (+19502 % du budget) » | accord sur la valeur ; format (F13) |
| 24 | File : Budget à encoder | 62, dont 11 avec une estimation, 0 avec engagé, 0 avec facturé | — | 62 ; pied 0/62 · 11/62 · 0/62 · 0/62 | accord |
| 25 | File : Jamais suivi ; suivis | 49 ; 70 (69 au 08/12/2026, 1 au 07/12/2026 : 000110) | « 70/119 suivis », « dernier suivi le 08/12/2026 » | 49 | accord (mais le 07/12 n'est pas visible : F5) |
| 26 | File : Écarts | 12 ; engagé 8/12, facturé 8/12 ; tri 000180 d'abord | — | identique (t21b_14) | accord |
| 27 | File : Sans dates ; FM provisoire | 82 (33 suivis, 49 sans suivi) ; 46 (dont 1 FM vide) | — | 82 (33 / 49) ; 46 | accord |
| 28 | Atlas : bulles | CHJ 25, CHL 13, CHN 13, CHT 7, KEN 25, CON 14, CHW 20, LNI 1, HEL 1 | — | identique (t21b_10) | accord |
| 29 | Atlas, Faisabilité | 26 (Est 5, Ouest 21) ; 4 / 0 / 1 / 3 ; Début 1 ; suivi 4 ; CHJ, CHL, CHN sans aucun montant | — | identique, bulles en pointillé (t21b_12) | accord |
| 30 | Planning | 37 datés, dont 32 avec Fin ; 3 / 7 / 12 / 8 / 1 / 1 / 5 ; fins dépassées 000210, 000231, 000103 ; sans dates par hôpital 21, 11, 10, 7, 8, 9, 14, 1, 1 | 000210 « Fin dépassée » (a3c) | identique (t21b_1, 9) | accord |
| 31 | Planning, Kennedy | 17 datés, dont 15 avec Fin ; 8 sans dates ; 1 / 3 / 6 / 4 / 1 / 2 | — | identique (t21b_3) | accord |
| 32 | Clôturés depuis peu | non vérifiable : `T17/data` ne contient que les projets en cours | — | « 0 sur 53 » | non vérifiable |

**Chiffres recalculés qui ne sont affichés nulle part et qui servent aux remarques :**
- Les **bases des taux** : 31 580 111 € de budget pour les 41 projets « engagé » ; 33 113 111 € pour les 45 projets « facturé ».
  Si on divise la somme engagée par le budget total, on obtient 47,2 %, et non 57,5 %. Pour le facturé, ce calcul donne 13,3 % au
  lieu de 15,5 %.
- 15 projets ont un budget > 0 sans engagé, pour 6 903 657 €.
- L'**écart net** de +5 744 718 € se décompose ainsi :
  - 11 hausses : +6 215 418 € ;
  - 1 baisse : −470 700 € (000165) ;
  - la base est de 9 235 510 € de budget, soit **+62,2 %** ;
  - 000180 pèse à lui seul +2 925 300 €, soit 50,9 % de l'écart net.
- **12 estimations ne sont comparées à rien**, pour 4 578 700 € : 11 projets sans budget (4 028 700 €) et 000209, dont le budget
  est à 0 € (550 000 €).
- Le **N° FM 24/3001202 est partagé** par 000021 (URGENCES Rénovation) et 000139 (URGENCES ABORDS/PARKINGS).
- **000110 et 000251** ont une date de suivi mais aucun des 4 montants.
- 000000 (HEL) porte le N° FM « 00-0000000 », que la règle « commence par XX » ne compte pas comme provisoire.
- Contrôle de cohérence :
  - 13 projets ont un facturé à **0 €**, comptés comme renseignés. C'est juste : vide ≠ 0.
  - 000202 a un engagé égal au budget (320 000 €). Il n'entre pas dans A : la règle est stricte (« > budget + 0 % »), comme le dit
    le texte affiché.

## 2. Ce qui est acquis (à garder tel quel)

- Les formules de A sont conformes à R1 à R3 :
  - la somme ne porte que sur les montants renseignés et vaut Blank, jamais 0, s'il n'y en a aucun ;
  - les comparables exigent `Budget > 0` ;
  - le taux est un rapport de sommes, pas une moyenne de rapports.
- Les seuils sont lus par `ProjSeuil`, qui refuse une valeur ambiguë. Ils sont rappelés dans le texte de chaque point d'attention.
- « Un compte par règle, jamais additionnés » est écrit à l'écran.
- Vide ≠ 0 € est tenu dans les deux tables : 0 € de 000209, facturés à 0 € (a2d), « non renseigné » (B).
- Aucune somme chez B. L'atlas mesure un nombre de projets, jamais un montant partiel.
- Piste d'audit de A :
  - une ligne de journal par champ, et le même n° de mise à jour pour toutes les lignes d'un enregistrement ;
  - valeurs écrites brutes ;
  - nature obligatoire ;
  - conflit détecté sur « Modifié », sans aucune écriture ;
  - journal incomplet visible, réparable et bloquant pour la mise à jour suivante ;
  - ligne fictive marquée et exclue ;
  - le lanceur de l'export et le déposant d'un justificatif sont lus dans les en-têtes de l'appel, et ne sont donc pas falsifiables.

---

## 3. Remarques

### F1. Le journal doit être en ajout seul pour ceux qu'il trace
- **Écran et zone** : `Scr_ProjMaj` (colonne gauche, « Qui écrit ») ; droits du « Journal des modifications des projets »
  (`T18/C/SCHEMA_SHAREPOINT.md` §0 et §4) ; `PROPOSITION.md` de A, §11 (ce que l'arbitre doit faire).
- **Ce qui gêne** :
  - Le schéma donne au groupe « Suivi budgétaire » le droit d'**écriture** sur le journal (« écriture pour MIHA Projets - Suivi
    budgétaire »). Ces mêmes encodeurs peuvent donc modifier ou supprimer une ligne du journal, ou passer « Donnée fictive » à oui
    pour la faire disparaître des calculs et du classeur.
  - Aujourd'hui, les groupes n'existent pas : c'est le droit du site qui s'applique, ce que A écrit honnêtement à l'écran.
- **Pourquoi** :
  - Une piste d'audit que la personne contrôlée peut réécrire n'a pas de valeur probante. C'est le premier constat d'un auditeur.
  - La séparation des tâches (l'encodeur encode, l'administrateur règle les seuils) ne protège rien si la trace de l'encodeur est
    modifiable par lui.
- **Proposition** (proposé, mise en œuvre SharePoint par l'arbitre ou Anand) :
  1. Créer pour le journal un niveau d'autorisation « Ajouter et lire » (sans Modifier ni Supprimer), comme « MIHA - Déposer » pour
     la bibliothèque, et l'attribuer au groupe Suivi budgétaire. Modifier et supprimer restent aux seuls Administrateurs. MIHA ne
     fait que des créations (`Patch(…, Defaults(…))`, vérifié dans `ENREGISTRER` et `REJOUER`) : rien ne casse.
  2. Vérifier dans les paramètres de la liste que l'historique des versions est actif sur le journal et sur la « Liste des
     projets ». C'est la seule trace d'une modification faite hors MIHA. À vérifier, pas supposé.
  3. Dans `Scr_ProjParam`, groupe « Journal », ajouter un avertissement calculé :
     `If(IfError(DataSourceInfo('Journal des modifications des projets', DataSourceInfo.DeletePermission), false), "Journal non protégé : votre compte peut modifier ou supprimer ses lignes.")`.
  4. Ajouter cette étape au §11 de A, avant toute ouverture aux encodeurs.
- **Priorité** : **bloquant** pour la mise en service auprès des encodeurs. Ce point ne bloque pas le collage dans Studio.
- **Table** : A (avertissement, consigne à l'arbitre).

### F2. Chaque taux doit montrer sa base : 57,5 % ne se lit pas contre 38,48 M€
- **Écran et zone** : `Scr_Projets`, panneau Groupe, zone « Montants TVAC », colonne « Rapport au budget » (a1). Même sujet dans
  le tableau des hôpitaux (colonne comparée, « sur n »), la vue projet et le classeur (`ProjControle`).
- **Ce qui gêne** : la ligne « Engagé 18,16 M€ 41/119 — 57,5 % du budget, sur 41 projets » est posée à côté de « Budget TVAC 38,48
  M€ ». Or 57,5 % se calcule sur **31 580 111 €**, le budget des 41 projets qui ont les deux montants. Un lecteur qui divise 18,16
  par 38,48 trouve 47,2 % et croit à une erreur. Celui qui soustrait (38,48 − 18,16) croit qu'il reste 20,3 M€ à engager, alors
  que les quatre sommes portent sur quatre populations différentes (57, 24, 41 et 45 projets).
- **Pourquoi** : c'est exactement le « total qui mélange deux populations » que la règle interdit. Ici, c'est le lecteur qui fait
  le mélange, faute d'avoir la base sous les yeux.
- **Proposition** :
  1. Texte de la colonne (proposé) : « 57,5 % · 18,16 M€ engagés sur 31,58 M€ de budget (les 41 projets qui ont les deux) » ;
     « 15,5 % · 5,12 M€ facturés sur 33,11 M€ de budget (45 projets) ».
  2. Nouvelle fonction de A (proposé) : `ProjBase(t: TProjs, champ: Text): Number = Sum(ProjComp(t, champ), Budget)`.
  3. Sous le titre « Montants TVAC », une phrase (proposé) : « Les quatre sommes ne portent pas sur les mêmes projets : ne les
     soustrayez pas ; seuls les rapports de droite comparent des projets qui ont les deux montants. »
  4. Dans le tableau des hôpitaux, mettre la base dans l'`AccessibleLabel` et le `Tooltip` de la cellule.
  5. Dans `ProjControle` (export), ajouter deux indicateurs : « Taux d'engagement : budget de référence » et « Taux de
     facturation : budget de référence ».
- **Priorité** : important.
- **Table** : A.

### F3. L'écart net cache les hausses, les baisses et 4,58 M€ d'estimations sans budget comparable
- **Écran et zone** :
  - `Scr_Projets`, panneau Groupe, ligne « Estimation revue » : « écart +5,74 M€ sur 12 projets » (a1) ;
  - `Scr_ProjFile`, onglet « Budget à encoder » (t21b_13).
- **Ce qui gêne** :
  - +5 744 718 € est un net : 11 hausses pour +6 215 418 € et une baisse de −470 700 € (000165). Le net est sans base : on ne
    voit pas qu'il représente +62,2 % de 9 235 510 € de budget, ni que 000180 en fait à lui seul 50,9 %.
  - Surtout, sur les 24 estimations (19,56 M€), **12 ne sont comparées à rien**, pour 4 578 700 € : 11 projets sans budget
    (4 028 700 €) et 000209, dont le budget est à 0 €.
  - Au pilotage, seul 000209 ressort (point C). Les 11 autres n'apparaissent dans aucun point d'attention. Dans la file « Budget à
    encoder », elles sont noyées parmi 62 projets, triés par phase.
- **Pourquoi** :
  - Pour un contrôleur, une estimation sans budget de référence est une exposition non couverte, la plus urgente à régulariser.
  - Un net qui compense des hausses par des baisses ne dit pas l'ampleur des révisions.
- **Proposition** :
  1. A, ligne Estimation revue (proposé) : « écart net +5,74 M€ sur 12 projets (+62,2 % de leur budget de 9,24 M€) · 11 hausses
     +6,22 M€, 1 baisse −0,47 M€ ». Puis une seconde ligne : « 12 estimations sans budget comparable : 4,58 M€ (11 sans budget,
     1 à 0 €) › File « Budget à encoder » ».
  2. Fonctions de A (proposé) :
     - `ProjHausse(t) = Sum(Filter(ProjComp(t, "Estim"), Estim > Budget), Estim - Budget)` ;
     - `ProjBaisse(t)`, symétrique ;
     - `ProjEstimHors(t) = Filter(t, !IsBlank(Estim) && (IsBlank(Budget) || Budget = 0))`.
  3. B, file « Budget à encoder » :
     - trier d'abord les projets qui ont une estimation, par estimation décroissante, puis par phase ;
     - ajouter à la définition « dont 11 avec une estimation revue » (compte calculé : `CountIf(…, IsBlank(Budget) && !IsBlank(Estim))`).
  4. Export : ajouter à `ProjControle` « Estimations sans budget comparable : somme » et « : projets ».
- **Priorité** : important.
- **Table** : A et B.

### F4. La liste d'un point d'attention doit montrer le montant de la règle, trié par son ampleur, sous le même nom partout
- **Écran et zone** :
  - `Scr_Projets`, liste de portée quand `gProj.Regle` est posé (a2c, « B · Estimation revue au-delà du budget ») ;
  - `Scr_ProjFile`, onglets « Dépassements », « À vérifier », « Écarts ».
- **Ce qui gêne** :
  - Pour le point B, la liste de A affiche « Budget TVAC » et « Engagé ». Elle n'affiche **ni l'estimation revue, ni l'écart**,
    c'est-à-dire ce qui a fait entrer le projet dans B. La colonne suit la mesure du tableau (engagé / budget), pas la règle.
  - Le tri « par phase, budget décroissant » met 000180 (le plus grand écart, +2 925 300 €) en **dernier**, puisque son budget est
    de 15 000 €.
  - La même règle porte deux noms : « A · Engagé supérieur au budget » au pilotage et « Dépassements » dans la file ;
    « C · Donnée à vérifier » contre « À vérifier ».
  - La définition de « À vérifier » dans la file est un texte fixe (« … ou facturé supérieur à l'engagé »). Elle reste fausse si le
    réglage `Projets.FactureSupEngage` passe à Non.
- **Pourquoi** :
  - La direction clique sur un point d'attention pour savoir **combien** et **où**. Une liste sans le montant de la règle oblige à
    ouvrir dix vues projet.
  - Deux noms pour une même règle finissent par donner deux chiffres dans deux réunions.
- **Proposition** :
  1. A, quand `gProj.Regle` est posé, les colonnes de droite suivent la règle :
     - A : Budget, Engagé, « engagé − budget » ;
     - B : Budget, Estimation revue, « écart (% du budget) » ;
     - C : Budget, Estimation, Engagé, Facturé et le motif (« budget à 0 € avec une estimation » ou « facturé > engagé ») ;
     - D : N° FM et « suivi au ».
  2. A trie par ampleur décroissante, comme B le fait déjà dans la file. Les crans et la phase restent sur chaque ligne, mais le
     regroupement par phase est abandonné pour une règle.
  3. B, onglets de la file : préfixer la lettre (« A · Dépassements », « C · À vérifier ») et prendre la définition dans
     `ProjRegleTitre` et `ProjRegleTexte` de A, pour une seule source de texte.
  4. B, définition de « Écarts » : « tous les écarts calculables, hausses et baisses (12) ; le point B en retient 10, au-delà du
     seuil ». Les chiffres sont à calculer, pas à écrire en dur.
- **Priorité** : important.
- **Table** : A et B.

### F5. Date du fichier de contrôle obligatoire, et une date de fraîcheur qui reste vraie après une mise à jour dans MIHA
- **Écran et zone** :
  - `Scr_ProjMaj`, ligne « Fichier de contrôle budgétaire / Date du fichier / Date de l'événement » (a4) ;
  - sous-titre de `Scr_Projets` : « dernier suivi le 08/12/2026 (70/119 suivis) ».
- **Ce qui gêne** :
  1. Pour la nature « Contrôle budgétaire », le fichier est requis mais **sa date ne l'est pas** (`MANQUE` ne contrôle la date que
     si elle est saisie).
  2. « Reprendre le fichier » remplit le nom du dernier fichier (`Source du suivi`) sans sa date. Une nouvelle saisie peut donc
     être attribuée à l'ancien fichier sans que rien ne le signale.
  3. MIHA ne touche ni « Suivi budgétaire au » ni « Source du suivi » (décision 7 de A). Après une mise à jour dans MIHA le 15/12,
     le pilotage, la vue projet et le classeur continueront d'afficher « dernier suivi le 08/12/2026 » pour des montants changés
     depuis.
  4. Le sous-titre ne montre que le maximum : il cache que 000110 est au 07/12.
- **Pourquoi** :
  - Le fichier et sa date identifient la pièce source de chaque montant : c'est la clé d'un rapprochement avec le fichier de
    contrôle.
  - La date affichée sous le titre est le premier repère de confiance de la direction. Si elle est fausse, tout l'écran devient
    suspect.
- **Proposition** :
  1. `MANQUE` : ajouter `{t: "date du fichier de contrôle (jj/mm/aaaa)", k: CB && IsBlank(ProjLitDate(pmj_txtDateF.Text))}`.
  2. Alerte non bloquante (proposé) si la date du fichier est antérieure à « Suivi budgétaire au » du projet : « fichier plus ancien
     que le dernier suivi du projet : vérifiez ».
  3. Minimum pour le tour 2, sans nouvelle écriture (proposé) : sous le titre, « … dernier suivi le 08/12/2026 (69 projets ;
     07/12/2026 : 1 ; aucun suivi : 49) · dernière mise à jour dans MIHA : jj/mm/aaaa (n projets) ». Cette dernière date est
     `Max(Filter(colProjJournal, !Fictif), Le)`, ou « aucune » s'il n'y en a pas.
  4. Recommandation pour la question 1 de A à Anand (à trancher par lui) : quand la nature est « Contrôle budgétaire », MIHA
     écrit aussi « Suivi budgétaire au » (la date du fichier) et « Source du suivi » (le fichier), et les journalise comme les
     autres champs. La liste reste ainsi la référence unique de la fraîcheur, et le classeur l'imprime juste. Avant de décider,
     vérifier qui alimente ces colonnes aujourd'hui.
- **Priorité** : important.
- **Table** : A.

### F6. Une règle non calculable ne doit jamais s'afficher « 0 » (file de B, contrôle de l'export)
- **Écran et zone** :
  - `Scr_ProjFile`, onglets « Dépassements » et « À vérifier » ;
  - `SPEC_FLUX_EXPORT.md` §6, `ProjControle` et `ProjSurveiller`.
- **Ce qui gêne** :
  - Si le seuil `Projets.SeuilEngage` est illisible, `ProjRegle("A", p)` vaut faux pour tous les projets, et l'onglet affiche
    **« Dépassements 0 »**. La définition, elle, dit « Seuil actuel : illisible : … » (`ParamAffiche`). Le pilotage de A, au même
    moment, affiche « non calculé » et « — ».
  - Même chose pour C si `Projets.FactureSupEngage` est illisible : l'onglet compte seulement les budgets à 0 €, sous un texte qui
    parle aussi du facturé.
  - Dans l'export, `CountIf(t, ProjRegle("A", ThisRecord))` envoie 0. Le contrôle, qui recompte `tSurveiller` (T18 C), passera,
    puisque `tSurveiller` sera vide lui aussi. Le classeur imprimera alors « A : 0 ».
- **Pourquoi** : « 0 dépassement » est une affirmation. « Non calculé » est une absence. Les confondre, c'est la faute vide = 0
  appliquée aux comptes. C'est un échec silencieux, qu'un lecteur ne peut pas détecter.
- **Proposition** :
  1. B : l'onglet affiche `If(!ProjRegleOk("A"), "n.c.", CountIf(…))`, et la liste est remplacée par le texte de A (« non calculé :
     réglage illisible ou absent dans « MIHA - Paramètres » »). `ProjRegleOk` est publié par A (§3.2) : l'ajouter aux fonctions
     consommées au tour 2.
  2. Export : `Valeur: If(ProjRegleOk("A"), CountIf(…), Blank())` pour les quatre règles. `ProjSurveiller` n'émet que les règles
     calculables. Le modèle doit imprimer « non calculé » pour une valeur vide (à vérifier dans le script v2).
- **Priorité** : important.
- **Table** : B et A (spécification de l'export).

### F7. Rapprochement journal / liste : détecter une modification faite hors MIHA ou une ligne de journal perdue
- **Écran et zone** : `Scr_Projets`, vue projet, onglet Journal ; pied du panneau Groupe ; éventuellement un onglet de la file de B.
- **Ce qui gêne** :
  - Deux cas laissent un montant changé sans ligne de journal : une modification faite directement dans SharePoint (tout encodeur
    en a le droit), et des lignes de journal en attente perdues à la fermeture de l'appli. A le dit lui-même.
  - Aucun écran ne permet aujourd'hui de s'en apercevoir.
- **Pourquoi** : dans une démarche qualité, on ne se contente pas de prévenir. On détecte après coup, puis on confine. La donnée
  existe déjà : pour chaque champ journalisé, la « Nouvelle valeur » de la dernière ligne réelle doit être égale à la valeur
  actuelle de la liste.
- **Proposition** (proposé, données existantes) :
  1. Vue projet, en tête de l'onglet Journal, pour chacun des 6 champs qui ont au moins une ligne réelle :
     `With({d: First(Sort(Filter(colProjJournal, ProjetId = p.ID && !Fictif && Champ = "Budget TVAC"), Le, SortOrder.Descending))}, !IsBlank(d) && d.Apres <> ProjBrut(p.Budget))`.
     En cas d'écart, afficher « Budget TVAC : la liste dit <valeur actuelle>, le dernier changement journalisé dit <nouvelle
     valeur> (Mise à jour du …) : valeur changée hors MIHA ou ligne de journal manquante, à vérifier ».
  2. Au pilotage, un compte calculé dans le pied : « n projets dont la liste diffère du journal ». Si `gProjJournalPartiel` est
     vrai, préciser « sur les 500 dernières lignes ».
  3. Limite à écrire à l'écran : rien n'est vérifiable avant la première mise à jour faite dans MIHA.
- **Priorité** : important.
- **Table** : A (B, si un onglet de file est retenu).

### F8. Export : un classeur « prêt » doit dire de quand datent ses données, et dire s'il est dépassé
- **Écran et zone** : `Scr_Projets`, panneau d'export (a5b « Classeur prêt », a5c « À vérifier ») ; `SPEC_FLUX_EXPORT.md` §2, §4
  et §6.
- **Ce qui gêne** :
  - Le panneau « Classeur prêt » dit qui a lancé l'export et quand, mais pas la date des données lues. Il ne prévient pas non plus
    si des montants ont changé depuis.
  - Le bouton « Lancer l'export » (§6) envoie `colProj` tel qu'il a été chargé à l'entrée du module, peut-être des heures plus
    tôt.
  - `SuiviAu` n'envoie que la date maximale.
  - Le statut Prêt ou À vérifier dépend d'un texte qui « commence par Contrôle réussi ».
- **Pourquoi** : le classeur est fait pour circuler en réunion. Un « prêt » d'hier, montré après une mise à jour d'aujourd'hui,
  donne deux vérités. Un statut qui repose sur un libellé casse dès qu'on change ce libellé.
- **Proposition** :
  1. Le bouton « Lancer l'export » appelle `ProjetsCharger(true)` avant `Run`.
  2. `ProjExportLire` lit aussi « Données lues le ». Le panneau affiche « Données lues le jj/mm/aaaa à hh:mm · suivi au … ».
  3. Si `CountIf(colProjJournal, !Fictif && Le > <données lues le>) > 0`, le panneau affiche (proposé) : « Des montants ont changé
     depuis cet export (n changements) : relancez avant de diffuser. »
  4. Envoyer, en plus de `SuiviAu`, le détail des dates de suivi (proposé : « 69 au 08/12/2026, 1 au 07/12/2026, 49 sans suivi »),
     imprimé sur la garde.
  5. Le script renvoie un **nombre** d'indicateurs en écart. Le flux décide Prêt si ce nombre vaut 0. Le texte reste pour
     l'affichage.
- **Priorité** : important.
- **Table** : A.

### F9. Mise à jour : effacement, cohérence nature / champs, budget de référence, sortie des projets en cours
- **Écran et zone** : `Scr_ProjMaj`, formulaire et pied (« 2 changements · 2 lignes de journal », « À compléter »).
- **Ce qui gêne** :
  - « vide » efface un montant avec n'importe quelle nature. Le montant sort alors des sommes et de la couverture.
  - Rien ne relie la nature aux champs changés : « Dates du projet » peut couvrir un changement de Budget, et une « Correction
    d'encodage » (exclue des évolutions) peut couvrir une vraie révision.
  - Un changement du Budget TVAC, qui est le montant de référence de toutes les règles, se présente comme n'importe quel champ.
  - Un passage à « Clôturé » ou « Annulé » fait sortir le projet des 119 projets en cours et retire ses montants des totaux, sans
    que le formulaire le dise.
- **Pourquoi** : la nature n'a de valeur d'audit que si elle est cohérente avec ce qui change. Un effacement, un changement de
  budget de référence ou une sortie du périmètre déplacent les totaux de la direction. Ces mouvements doivent se voir au moment
  de les écrire.
- **Proposition** (proposé, mêmes listes, aucune colonne nouvelle) :
  1. Effacement d'un montant accepté seulement avec la nature « Correction d'encodage » ou « Révision de montant ». Le pied dit
     alors « 1 montant effacé : <champ> <ancienne valeur> → non renseigné ».
  2. Cohérence :
     - « Changement de phase » ne couvre que Statut ;
     - « Dates du projet » ne couvre que Début et Fin ;
     - « Contrôle budgétaire » et « Révision de montant » exigent au moins un montant ;
     - sinon, « À compléter : la nature « … » ne couvre pas … ».
  3. Si Budget TVAC change, le pied ajoute « budget de référence modifié : les points A et B de ce projet seront recalculés »
     (calculé : signaux avant → après, `ProjSignaux`).
  4. Si la nouvelle phase n'est plus « en cours », le pied ajoute « ce projet sortira des projets en cours : ses montants ne
     compteront plus au pilotage ».
- **Priorité** : important.
- **Table** : A.

### F10. File de travail visible par tous en lecture
- **Écran et zone** : barre des vues (B la masque sans droit d'écriture, t21b_16 ; A la montre à tous, décision 11).
- **Ce qui gêne** : les deux tables ne font pas la même chose. La règle de B masque « À vérifier » et « Dépassements » au directeur
  financier et à la Top direction s'ils n'ont pas le droit d'écrire dans la liste. Or ils sont administrateurs du module, pas
  forcément encodeurs.
- **Pourquoi** : lire ne donne aucun pouvoir. La séparation des tâches porte sur l'écriture, déjà réservée par `gProjDroit`. Le
  contrôleur a besoin de la file pour vérifier le travail des encodeurs.
- **Proposition** :
  - Visible par tous, en lecture. Seul « Mettre à jour » reste soumis au droit.
  - C'est ma recommandation pour la question 4 de A à Anand. B s'aligne au tour 2, dans la `barre_vues` commune.
- **Priorité** : important.
- **Table** : B (et les deux, pour unifier).

### F11. Justificatifs : un déposant fiable, et les mises à jour de montants sans pièce rendues visibles
- **Écran et zone** : `SPEC_FLUX_JUSTIFICATIF.md` §4 et §5 ; vue projet, journal (« sans justificatif ») ; pied du panneau Groupe.
- **Ce qui gêne** :
  - Le déposant n'est écrit que dans « Description », un texte libre que le groupe Suivi budgétaire peut modifier (droit
    Collaboration sur `Justificatifs`).
  - Aucun compte ne dit combien de mises à jour de montants n'ont aucune pièce.
- **Pourquoi** : le justificatif est « demandé, jamais obligatoire » (Anand). C'est justement pour cela que son absence doit
  rester mesurable.
- **Proposition** :
  1. Réponse à la question 2 de A : oui, une colonne « Déposé par » (Texte), écrite par le flux et non modifiable par le groupe
     Suivi budgétaire.
  2. Au pied du Groupe (proposé, calculé) : « Mises à jour de montants sans justificatif : n sur m ». Ce sont les blocs `MiseAJour`
     d'un champ montant sans fichier de même `MiseAJour` dans `colProjJustif`. Rien de bloquant.
- **Priorité** : confort.
- **Table** : A.

### F12. Contrôles de données que la liste permet déjà
- **Écran et zone** : `Scr_ProjFile` (B), note de ligne ou onglets supplémentaires.
- **Ce qui gêne** :
  - Le N° FM 24/3001202 est porté par deux projets (000021 et 000139).
  - 000110 (suivi au 07/12/2026) et 000251 (suivi au 08/12/2026) ont une date de suivi mais aucun montant.
  - « 00-0000000 » (000000, HEL) n'est pas reconnu comme provisoire par la règle « commence par XX ».
  - Rien de cela n'est signalé.
- **Pourquoi** :
  - Un n° FM partagé expose à une double imputation de l'engagé. À vérifier, sans interprétation : les montants des deux projets
    diffèrent.
  - Un suivi daté sans montant laisse croire que le projet a été repris du fichier de contrôle.
- **Proposition** (proposé, comptes calculés) :
  - un onglet « N° FM partagé » : FM non provisoire porté par plusieurs projets en cours ;
  - dans « Budget à encoder », une note de ligne « suivi au … sans aucun montant repris » ;
  - une règle FM provisoire élargie aux n° faits de zéros, à faire valider par Anand.
- **Priorité** : confort.
- **Table** : B.

### F13. Formats : un montant de projet en euros entiers, un pourcentage d'une seule façon, un seul mot pour « vide »
- **Écran et zone** : listes de A (a2, a2c, a2d, a7), vue projet (« +681 k€ »), tableau des hôpitaux ; file de B (t21b_14), atlas
  (t21b_10).
- **Ce qui gêne** :
  1. Un même projet s'affiche « 1,00 M€ » ou « 398 k€ » chez A, et « 1 000 000 € » chez B. L'écart de 000033 s'écrit « +681 k€ »
     chez A et « +681 078 € » chez B.
  2. Pourcentages : B écrit « +19502 % » (sans séparateur), « +300 % » et « +81,9 % » (décimale variable, `NbFr`). D'après le
     code, la note de 000165 (12e ligne, hors de la maquette) donnera « écart −470 700 € (-34,5 % du budget) » : vrai signe moins
     pour le montant (`ProjEur`), tiret pour le pourcentage (`NbFr`).
  3. A utilise « vide » dans ses listes et « non renseigné » dans le tableau. B utilise « non renseigné » partout.
  4. Les lignes de bassin affichées (12,37 + 26,12 = 38,49 M€) ne refont pas le total affiché (38,48 M€). Les valeurs exactes,
     elles, tombent juste.
  5. La file de B ne dit nulle part « montants TVAC ».
- **Pourquoi** : un contrôleur rapproche ligne à ligne avec le fichier de contrôle, qui est en euros. Des formats différents d'un
  écran à l'autre font croire à des écarts qui n'existent pas.
- **Proposition** :
  - Règle commune : montants de projet en `ProjMontant` (euros entiers) ; agrégats en `ProjCourt`, avec n/N.
  - `ProjPct` au format `"#,##0.0"` avec espace insécable, utilisé aussi par B pour les notes : « +19 502,0 % », « +300,0 % ».
  - Même signe « − » partout.
  - « non renseigné » partout. Si la place manque, « n.r. » avec l'`AccessibleLabel` complet.
  - Montant exact dans le `Tooltip` et l'`AccessibleLabel` de chaque cellule arrondie.
  - Note au pied du tableau : « arrondis au 0,01 M€ ; les totaux sont calculés sur les montants exacts ».
  - Sous-titre de la file : « … · montants TVAC ».
- **Priorité** : confort.
- **Table** : A et B.

### F14. « Avant » écrit depuis la relecture, pour que la garantie soit littérale
- **Écran et zone** : `t21_a.py`, `ENREGISTRER` et `INSTANT` (« Avant: c.Avant ») ; `PROPOSITION.md` de A, §8.4.
- **Ce qui gêne** :
  - Le texte dit « Ancienne valeur = valeur relue (f) ». Le code écrit `c.Avant`, calculé depuis `colProj` (`QJ`), donc depuis la
    lecture d'entrée.
  - C'est juste aujourd'hui, puisque l'égalité de « Modifié » garantit que `colProj` égale `f`. Mais la garantie dépend d'une
    condition annexe.
- **Pourquoi** : la consigne exige un « avant relu au moment d'écrire ». Un auditeur lit le code, pas l'intention.
- **Proposition** : dans le `With({f: …})`, recalculer l'ancienne valeur depuis `f` (`ProjBrut(f.'Budget TVAC')`,
  `ProjBrutDate(ProjJourDe(f.Début))`, `f.Statut.Value`, etc.) au moment de construire `lignes`.
- **Priorité** : confort.
- **Table** : A.

### F15. Liste des hôpitaux du planning et de la file : la hiérarchie des bassins doit être juste
- **Écran et zone** : `Scr_ProjPlanning`, liste « Hôpital » ouverte (t21b_9). Même composant dans la file.
- **Ce qui gêne** : les 9 hôpitaux sont tous en retrait après « Bassin Ouest ». Jolimont, Lobbes, Nivelles et Tubize semblent donc
  appartenir à l'Ouest. Groupe HELORA paraît aussi rattaché à un bassin.
- **Pourquoi** : on ne doit pas pouvoir additionner une population deux fois ni la ranger dans le mauvais bassin. Le pilotage de A
  a le bon ordre.
- **Proposition** : reprendre l'ordre de `ProjTableau` :
  - Bassin Est, suivi de ses 4 hôpitaux en retrait ;
  - Bassin Ouest, suivi de ses 4 hôpitaux en retrait ;
  - « Groupe HELORA · hors bassin » sans retrait.
- **Priorité** : confort.
- **Table** : B.

---

## 4. Les 5 remarques à traiter en premier

1. **F1**, journal en ajout seul pour les encodeurs, sans modification ni suppression, et « Donnée fictive » figée à la création.
   Avertissement dans les Paramètres. Étape écrite pour l'arbitre. (A, bloquant pour la mise en service.)
2. **F2**, chaque taux montre sa base : 57,5 % de 31,58 M€, pas de 38,48 M€. Phrase « les quatre sommes ne portent pas sur les
   mêmes projets ». (A, important.)
3. **F3**, écart net décomposé (11 hausses +6,22 M€, 1 baisse −0,47 M€, +62,2 % de 9,24 M€) et 12 estimations sans budget
   comparable (4,58 M€) rendues visibles. La file « Budget à encoder » les met en tête. (A et B, important.)
4. **F4**, la liste d'un point d'attention montre le montant de la règle et se trie par son ampleur. Mêmes lettres et mêmes
   textes au pilotage et dans la file. (A et B, important.)
5. **F5**, date du fichier de contrôle obligatoire pour « Contrôle budgétaire ». Fraîcheur réelle sous le titre (date de suivi
   détaillée et dernière mise à jour dans MIHA). Recommandation à Anand sur « Suivi budgétaire au ». (A, important.)

Juste après : F6 (« 0 » pour une règle non calculable), F8 (date des données de l'export) et F7 (rapprochement journal / liste).
