# Conseiller en environnement (circuits de déchets, B2) — tests MIHA du 12/12/2026

Périmètre : module Environnement (regard en lecture seule sur Melina, données de test fictives) et son passage vers Locaux.
Sources : captures 54 à 63 et 71, captures 10, 12, 14, 16, 17, 21 (Locaux), code `rounds/T25/app_genere/screens/Scr_Env*.yaml`,
synthèses N6 (`rounds/ENV/TR6/`). Aucune écriture : les 11 écrans Scr_Env* ne contiennent aucun Patch, Collect ni Remove vers une liste
(seul `Patch(gNav, …)`, une variable).

## Ce que j'ai essayé de faire
1. Vérifier que les corrections N6 (A1 à A18, B1 à B20, C1, C2) sont dans le code et à l'écran : réussi (rien ne manque dans le code ; un défaut d'affichage nouveau, ENV09 ; 13 points non visibles sur les captures, voir plus bas).
2. Trouver toutes les BU qui produisent du B2 et vérifier leur circuit : réussi avec peine. 3 BU (CHJ/A/N00, A/N03, A/N05), toutes rattachées au seul circuit actif CIR-CHJ-PMC-001, de type PMC (captures 55, 62) : aucun circuit B2. Mais le compte ne porte que sur 2 types classés sur 12 (ENV04).
3. Trouver les affectations douteuses : réussi, après quelques secondes de chiffres faux (ENV01). Qualité : 12 affectations sur un circuit d'un autre type (dont 3 B2), 2 sur un local « Existe = Non » (CHJ/A/N04/057), 10 types non classés, 2 BU hors coupe (captures 62, 63).
4. Suivre une proposition du terrain (CHJ/A/N03, déplacement CHJ/A/N03/063 → /002) : réussi avec peine. Ligne et BU trouvées (capture 60), mais ni date de décision, ni contrôle du local proposé, ni lien vers l'historique (ENV05).
5. Lire l'historique du circuit CIR-CHJ-PMC-001 : réussi avec peine, d'après le code seul (pas de capture le 12/12). Chemin : tableau de bord → Circuits → « Historique Melina de ce circuit ». Le motif s'affiche (B20). Le contenu d'une modification n'est pas lu (choix assumé en TR6).
6. Comparer Environnement et Locaux (sites, BU, « Existe = Non ») : réussi avec peine. 3 écarts de chiffres (ENV03, ENV06, ENV10), un lien vers Locaux qui perd le site (ENV02).

## Constats
| N° | Gravité | Écran | Constat | Preuve | Correction proposée |
| --- | --- | --- | --- | --- | --- |
| ENV01 | M | Qualité des données | Cause de P25 (confirmé). Le lien du tableau de bord vide `gEnvQual` avant d'ouvrir l'écran : aucun contrôle n'est choisi, d'où le volet « : » et « À vérifier dans . ». Les compteurs affichés sont ceux de `colEnvQualR`, calculés lors d'une visite précédente. Le nouveau calcul n'arrive qu'en fin de OnVisible, après une lecture HEL-ISE par point de dépôt (plusieurs secondes). Pendant ce temps, rien ne masque l'ancien état : les volets ne dépendent que de `gEnvEtat = "pret"`, qui reste vrai, et le voile de chargement n'apparaît pas sur la capture. Dans une session neuve, la liste serait vide (« 0 sur 0 ») : à vérifier. | captures 61, 62 ; `Scr_EnvTdb.yaml:1243` ; `Scr_EnvQualite.yaml:6` (ordre du OnVisible), `:188` (`ThisItem.N` figé), `:148, 168, 303, 325, 346, 450, 604` (Visible) | Variable de calcul et Visible conditionnés, sans contrôle ajouté : détail plus bas. |
| ENV02 | M | Étage (env.) → Locaux | « Ouvrir l'étage dans Locaux » ne fixe pas `SiteId` dans `gNav` (seulement Pole, Site, Bloc, Etage). Or l'étage et la coupe des Locaux lisent le nom du site, le bouton « Revenir à la coupe de … » et la carte d'identité par `gNav.SiteId`. Entré par l'Environnement, on lit le nom d'un autre site déjà visité, ou un nom vide (SiteId = 0 dans `NavVide`). Contraire à la décision H.2 (« le site reste choisi quand on change de métier »). À vérifier dans l'aperçu (session neuve : Garde → Environnement → coupe → A/N04 → ce lien). | `Scr_EnvEtage.yaml:815` (sans SiteId) et `:1571` (le saut par la recherche le fixe : `SiteId: sx.ID`) ; `Scr_Etage.yaml:49, 137` ; `Scr_Coupe.yaml:17` ; `App.Formulas.en.pfx:229` | Ligne 815 : ajouter au Patch `SiteId: LookUp(colSites, Nom = b.Site && Statut.Value = "Actif").ID` (règle de la ligne 1571). |
| ENV03 | M | Étage Locaux / étage env. | Même étage, mêmes fiches HEL-ISE, trois comptes. Locaux annonce « 200 locaux », 745 m², « 200 locaux à l'étage » sur la fiche. L'Environnement annonce 33 locaux existants (166 fiches « Existe = Non » écartées). Le tableau de bord des Locaux ne compte que « Existe? = Oui » exactement, l'Environnement tout ce qui n'est pas « Non » (vide compris). Dans la liste Locaux, une fiche « Non » est seulement grisée. Le conseiller qui suit le lien d'ENV02 tombe sur 200. | captures 17, 21 ; `Scr_Etage.yaml:377` (N = toutes les fiches), `:685` (gris seul), `:774` (surface sans filtre) ; `Scr_EnvEtage.yaml:6, 98` ; `App.Formulas.en.pfx:567` ; `rounds/ENV/TR5/captures/09_etage_A_N04.png` | Locaux : sous-titre « 200 fiches HEL-ISE, dont 33 locaux existants » et mention « n'existe pas » dans la ligne. Une seule règle pour les deux modules : « Oui » exactement ou « pas Non », à trancher puis à écrire dans la Méthode. |
| ENV04 | M | Tableau de bord, « À surveiller » | « 3 BU avec un flux B2 (infectieux, cytotoxiques) » se lit comme un compte complet. Or 10 types actifs sur 12 n'ont pas de classe : un type non classé peut relever du B2 sans que MIHA le voie. La parenthèse « (infectieux, cytotoxiques) » est écrite en dur : elle décrit les 2 types de test et sera fausse au premier autre type B2. | captures 55, 62 (« Types actifs non classés : 10 ») ; `Scr_EnvTdb.yaml:879, 904`, env_lblSB2D | env_lblSB2L : « avec un flux de classe B2 ». env_lblSB2D : ajouter `With({n: CountRows(Filter(colEnvType, Actif && IsBlank('Classe réglementaire'.Value)))}, If(n > 0, " · " & n & " types sur " & gEnv.NbTypesTot & " sans classe : compte à compléter", ""))`, sans deviner de classe (largeur à vérifier). |
| ENV05 | M | Propositions du terrain | Une proposition acceptée ou refusée ne montre que sa date de saisie. La date de décision existe dans Melina-Propositions (DecidedOn, colonne sans nom de personne) mais n'est lue nulle part. Le pied de page ne la cite pas non plus parmi les colonnes non affichées. Le local proposé (« → CHJ/A/N03/002 », 8 propositions « Point de dépôt ») n'est ni cliquable ni contrôlé dans HEL-ISE (« Existe ? »). On ne peut donc ni dater une décision ni juger si le local proposé existe. | capture 60 ; `rounds/T25/data/colonnes_sources.txt:557` ; `Scr_EnvProps.yaml:467, 575, 593, 941` ; DecidedOn absent des 11 Scr_Env* | evr_lblLMotif : préfixer `If(ThisItem.PropStatus.Value <> "En attente" && !IsBlank(ThisItem.DecidedOn), "Décidée le " & Text(ThisItem.DecidedOn, "dd/mm/yyyy") & " · ", "")`. Lien du local vers l'étage environnement (gEnvLocVoulu, règle de B12) : à étudier. Vérifier que DecidedOn est rempli dans les données de test. |
| ENV06 | m | Choix du pôle / tableau de bord env. | Pour les mêmes pôles, deux comptes de sites. Seniors : « 7 avec blocs encodés » au choix du pôle, 6 sites au tableau de bord. Enfance : « 5 », contre 6 sites au tableau de bord (dont MAU). Le code CHA figure deux fois au pôle Seniors dans la Liste des sites, qui ne contient pas MAU. | captures 54, 55 ; `Scr_Pole.yaml:53` (NbAvec) ; `rounds/DONNEES_REELLES.md:92, 102` | `Scr_Pole.yaml:53` : compter les noms distincts, `CountRows(Distinct(Filter(colSites, …, Nom in s), Nom))`. Corriger la Liste des sites (doublon CHA, MAU absent) par son propriétaire, pas par MIHA. |
| ENV07 | m | Qualité des données | Si HEL-ISE ne peut pas être lu, `IfError(…, Clear(colEnvPtNon))` met le contrôle « Existe = Non » à 0. L'écran affiche alors « Aucun écart pour ce contrôle », sans le moindre avertissement. | `Scr_EnvQualite.yaml:6` (PTNON), `:592` | `IfError(ClearCollect(colEnvPtNon, …); Set(gEnvPtNonOk, true), Clear(colEnvPtNon); Set(gEnvPtNonOk, false))`. evq_lblRegN : « ? » pour existenon si `!gEnvPtNonOk`. evq_lblEcVide : « HEL-ISE non lu : contrôle non calculé, relire. » |
| ENV08 | m | Tableau de bord, Circuits | La zone d'enlèvement du circuit, CHJ/PKG/S-2/011, est sur un étage absent de « Helora - Business Units ». Locaux le signale dans « Données à vérifier » (« Compacteur 1 »), l'Environnement non. Le contrôle « lieu sans BU » a été reporté en TR6 faute de place dans Qualité. | captures 55, 10 ; `rounds/ENV/TR6/B_SYNTHESE.md:95` ; `Scr_EnvCircuits.yaml:981` (écarts E1 à E8) | Placer ce contrôle dans la liste des écarts du circuit (evl_lblEcarts, qui défile déjà) : « Lieu du trajet dont l'étage manque dans Helora - Business Units : CHJ/PKG/S-2/011 ». Qualité reste à 8 contrôles. |
| ENV09 | m | Qualité, « Existe = Non » | En-tête de colonne coupé en haut et en bas : « BU (un clic : étage du » / « point) ». Défaut nouveau, venu de B12. | capture 63 ; `Scr_EnvQualite.yaml:334-338` (150 × 18 px, taille 9) | Texte « BU (clic : étage) ». Le détail reste dans l'étiquette de evq_btnL (« Étage du point … »). |
| ENV10 | m | Tableau de bord env. | « 8 BU sur 119 » sous le libellé « étages (BU) » : les 119 comptent 2 BU qui ne sont pas des étages (« NA », « TOUS »). Les deux coupes, Environnement (« Toutes les BU (117) ») et Locaux, montrent 117 étages. | captures 55, 56, 14 ; `Scr_EnvTdb.yaml:278, 301` | Dénominateur sans les BU hors coupe (règle « etage » de Qualité, `Scr_EnvQualite.yaml:6`) et « 2 BU hors coupe » dans la ligne du dessous. |
| ENV11 | m | Tout le module | L'Environnement nomme les sites par leur code (« Coupe de CHJ », « Site CHJ », « CHJ ; les 23 autres »), Locaux par leur nom (« Jolimont », « La Louvière · CHJ »). Pour une même visite, deux noms. | captures 55, 56, 58 contre 12, 14, 17 | Titres : nom court de la Liste des sites suivi du code (comme `Scr_Coupe.yaml:17`), le code seul si le site y manque (MAU). |
| ENV12 | m | Tableau de bord env. | Accords absents dès qu'un nombre vaut 1 : « 1 affectations », « 1 points », « il y a 1 jours » (et « il y a 0 jours » pour une saisie du jour). C'est exactement le cas quand le terrain corrige les données. | `Scr_EnvTdb.yaml:986, 1093, 529` | `If(n > 1, " affectations", " affectation")` et de même pour points. Pour l'âge : « aujourd'hui », « hier », sinon « il y a n jours ». |

## Détail de ENV01 (constat P25) : cause et correction

Ordre actuel du OnVisible de Scr_EnvQualite (`:6`) :
1. `Set(gCharge, …)` ;
2. lecture des listes Melina si `gEnvEtat <> "pret"` : sautée ici, la lecture date du tableau de bord ;
3. `colEnvPtNon` : un `LookUp('HEL-ISE', ID = …)` par point de dépôt distinct (9 avec les données de test), c'est le temps d'attente ;
4. `colEnvQualL`, puis `colEnvQualR` (les compteurs `N`) ;
5. `If(IsBlank(gEnvQual), Set(gEnvQual, …))` ;
6. `Set(gCharge, "")`.

Jusqu'à l'étape 4, la liste de gauche montre l'ancien `colEnvQualR`. Jusqu'à l'étape 5, le volet droit est vide, parce que `Scr_EnvTdb.yaml:1243` a mis `gEnvQual` à Blank(). Sur la capture 61, `autre` vaut 0 et aucune ligne n'est sélectionnée, puis 12 sur la capture 62. Le 0 vient d'un calcul antérieur : en aperçu Studio, la session de la veille est gardée (PARCOURS, « Limite »). L'origine exacte de ce 0 est à vérifier.
Le voile (`evq_imgCharge`, `:1807-1823`) devrait couvrir l'écran mais n'apparaît ni sur la capture 61 ni sur la 21 (fiche du local en chargement). À vérifier dans l'aperçu, mais la correction ci-dessous ne dépend pas du voile.

Correction, sans aucun contrôle ajouté (3 copies : OnVisible, evq_lblBandeau.OnSelect, evq_btnReessayer.OnSelect) :
- après `Set(gCharge, "Lecture des listes Melina…");`, insérer `Set(gEnvQualCalc, true);` ; avant le `Set(gCharge, "")` final, insérer `Set(gEnvQualCalc, false);` ;
- Visible de evq_lblReg, evq_galReg, evq_lblEc, evq_lblEcDet, evq_lblH0 à evq_lblH4 et evq_galEc : `=gEnvEtat = "pret" && !gEnvQualCalc` ; même ajout à evq_lblEcVide ;
- evq_lblEtat :
```
Visible : =!(gEnvEtat = "pret") || gEnvQualCalc
Text    : =If(gEnvEtat = "erreur", gEnvErreur, gEnvEtat = "pret", "Calcul des contrôles : « Existe ? » des points de dépôt lu dans HEL-ISE…", "Lecture des listes Melina…")
```
Effet : pendant le calcul, l'écran dit ce qu'il fait au lieu d'afficher des 0 et un volet vide. Le choix du premier contrôle avec écarts (étape 5) reste tel quel.

## Non-régression N6 (mission 1)
- Code : A1 à A18, B1 à B20, C1 et C2 sont présents dans les `Scr_Env*.yaml`, vérifié par recherche des textes et formules des synthèses. Les anciennes formes ont disparu, 0 occurrence chacune : `CircuitType <> TypeNom`, « flux B2 », « Ouvrir dans Melina », « Décider dans Melina », « Corriger dans Melina », « Un point = un code de Melina ». Le bandeau « relire › » et `relire` sont sur les 11 écrans.
- Visibles et justes sur les captures :
  - B1 (PARCOURS, « retour immédiat ») ;
  - B2 (55 à 63) ;
  - B3 (57, « 3 affectations sur un circuit d'un autre type ») ;
  - B6, B7, B14 (62, 63 : « 12 (dont 3 de classe B2) », B2 en tête, « CIR-CHJ-PMC-001 (type PMC) », « 2 sur 1 point de dépôt ») ;
  - B10, B17, B19 (55, 60) ;
  - A1 à A5 et A7 à A14, A16, A17 (55 à 61) ;
  - thème clair (71).
- Non vérifiables sur les captures, faute de capture le 12/12 de Circuits, Types, Points, étage environnement et Historique : A6 (fil « Étage »), A15, A18, B4, B5, B8, B9, B11, B12 (lien vers l'étage), B13, B15, B18, B20. À faire dans l'aperçu (liste de `rounds/ENV/TR6/A_COLLER.md`, point 3).
- Régression ou défaut nouveau : ENV09 (en-tête coupé, venu de B12). Hors N6 et toujours présent : P24 (« Compteurs : en préparation », capture 54).

## Ce qui marche bien
- Le B2 se retrouve en deux clics. « 3 BU » au tableau de bord, filtre « Avec B2 (3) » sur la coupe, et les 3 affectations B2 en tête de Qualité avec leur circuit PMC (captures 55, 56, 62).
- Les chiffres concordent d'un écran à l'autre pour CHJ/A/N03 : 4 affectations, 3 sur un circuit d'un autre type, 1 proposition en attente, dans le volet de la coupe, la fiche BU et les Propositions (captures 57, 58, 60).
- Qualité dit où corriger : « À vérifier dans HEL-ISE (« Existe ? » du local) ou Melina-Flow … », sans jamais corriger lui-même (capture 63).
- Les textes de l'AGW sont présentés comme un « résumé, à relire », et « pas de colonne » dit honnêtement ce qui manque : collecteur, agrément, poids, coûts (capture 59).
- Lecture seule tenue : aucune écriture vers une liste dans les 11 écrans, et aucun nom de personne affiché (captures 58 à 63, pieds de page).

## Mon verdict
Oui, je l'utiliserais demain pour repérer les BU B2 et les affectations douteuses, car c'est plus rapide que de parcourir Melina liste par liste. Trois conditions : Qualité n'affiche plus de compteurs faux pendant le calcul (ENV01), le passage vers Locaux garde le site et compte les locaux comme l'Environnement (ENV02, ENV03), et le compte B2 dit qu'il ne porte que sur les types classés (ENV04). Pour suivre les propositions, il me faut au moins la date de décision (ENV05).
