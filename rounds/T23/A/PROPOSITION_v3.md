# T23, équipe A, tour 3 : couche de calcul du tableau de bord « Locaux » (v3)

> **Tour 4** : la v4 (`t23_a.py` version 4, `CONTRAT.md` version 3) corrige et complète cette proposition ; les changements, les
> réponses à B, à C et aux avis M1 et M2 du tour 4 sont dans `CONFRONTATION.md`. Les exemples de cellules « à confirmer » ci-dessous
> sont ceux de la v3 (la v4 sépare ces réponses : « 1 sur 1 · + 382 à confirmer »).

10 décembre 2026. Suite de `rounds/T19/A` (v1 `PROPOSITION.md`, v2 `CONFRONTATION.md`, `calcul_v2.py`), lus avec les v2 de B
et de C (`PROPOSITION`, `CONFRONTATION`, `C/PROPOSITION_v2.md`) et les avis du tour 3 (`X/AVIS_M1_3.md`, `X/AVIS_M2_3.md`).
Livrables (tous dans `rounds/T23/A/`) :

| Fichier | Contenu |
|---|---|
| `t23_a.py` | `formules(fx) -> fx` : section « T23 A » ajoutée à la fin d'App.Formulas (en-US) ; `ecran()` identité, `nouveaux()` = [] |
| `CONTRAT.md` | contrat pour B et C (v2, fait foi pour les noms ; écrit tôt, mis à jour après `B/DEMANDES_A.md`) |
| `essai_t23a.py` | essai automatique (doit finir par « Résultat : OK » ; il le fait) |
| `App.Formulas.en.pfx`, `App.Formulas.fr.pfx` | v10 + section T23 A, produits par l'essai (v10 n'est jamais écrit) |

Aucune donnée n'est inventée : les chiffres ci-dessous sont ceux que les formules produisent sur `rounds/T23/data/bu_par_bloc.txt`
(calcul du flux du 2026-12-09T23:00:15Z), comparés par l'essai aux sommes du fichier recalculées en Python sans formule de MIHA.
Aucun chiffre de données n'est écrit dans les formules (contrôle 4 de l'essai).

## 0. Profils ECC appliqués

| Profil | Ce que j'en applique ici | Où |
|---|---|---|
| skill `product-lens` | Mode 1 (7 questions : pour qui, douleur chiffrée, pourquoi maintenant, MVP, anti-objectifs, mesure) ; mode 4 (ICE) pour trier les 35 remarques de M1 et M2 ; « chaque recommandation a une étape suivante » | §1, §6 (colonne « étape suivante ») |
| agent `database-reviewer` | Une lecture par source, colonnes nommées (`ShowColumns`, l'équivalent d'un `SELECT` sans `*`), filtres délégables sur colonnes indexées seulement, aucun N+1 (aucune requête par ligne), types justes (`DateTime` pour la date du calcul, nombres pour les comptes), **contraintes vérifiées à chaque chargement** (l'équivalent de `CHECK` : Oui ≤ réponses ≤ locaux, CR ≤ CA, CA ≥ 19 × N, m² si et seulement si locaux mesurés), hypothèses vérifiées par la mesure (l'essai) | §2, §5 (`incoherent`), §8 |
| agent `a11y-architect` | WCAG 2.2 AA côté données : chaque cellule a son texte en mots (« vide », « — », « à confirmer » ; jamais la couleur seule, 1.4.1), chaque ligne a un nom accessible complet (`LocLibelle`, `Annonce` : 4.1.2), un message d'état pour une région `Live.Polite` (`LocStatut` : 4.1.3), l'arbre lu par un lecteur d'écran, ADR-ACC-002 | §7 |

`database-reviewer` est écrit pour PostgreSQL : il est transposé à SharePoint et aux collections Power Apps (pas d'`EXPLAIN`,
aucun schéma modifié sans Anand, DECISIONS G.6).

## 1. Diagnostic produit (product-lens, mode 1) et priorités (mode 4)

1. **Pour qui** : le responsable technique et le conseiller en prévention (M1 : « puis-je me fier à ce tableau pour agir ? »),
   le gestionnaire de patrimoine et référent qualité (M2 : « qui doit corriger quoi, et où »), Anand (BIM), la direction.
2. **Douleur, chiffrée (calcul de la nuit)** : 3 171 locaux sur 10 419 sans surface ; 5 sites sur 7 (4 573 locaux) sans
   aucune réponse de risque ; 382 des 383 réponses « produits dangereux » viennent d'un même lot (CON) ; les textes de T19 sont
   déjà faux (CON passé de 1 028 à 1 420 locaux, RF de 69 à 449).
3. **Pourquoi maintenant** : le flux de nuit écrit les totaux par étage dans les 402 lignes BU : une lecture suffit, et les
   panneaux peuvent descendre jusqu'à l'étage.
4. **Version 10 étoiles** : liste des locaux d'un risque au clic, évolution dans le temps, détail champ par champ par étage,
   pistes de visite (M1-16), responsable par site.
5. **MVP (ce tour)** : une couche de calcul qui ne dit jamais 0 pour « vide », dit de quand datent les chiffres, et calcule
   chaque phrase et chaque défaut.
6. **Anti-objectifs** : un « total à risque » qui additionne des dangers différents ; un chiffre d'un relevé ancien sans sa
   date ; une extrapolation (m² moyen × locaux) ; une phrase écrite en dur ; une écriture dans une liste.
7. **Comment savoir que ça marche** : la couverture des risques et les locaux mesurés montent site par site d'un calcul à
   l'autre ; « À corriger » se vide ; aucune alerte de fraîcheur hors des nuits sans flux.

**ICE** (impact × confiance ÷ effort, 1 à 5) des remarques regroupées :

| Élément | I | C | E | ICE | Décision |
|---|---|---|---|---|---|
| Table de vérité unique (vide / 0 / sans objet) et trois états de risque à chaque niveau (M1-2, M1-3, M2-1) | 5 | 5 | 1 | 25 | fait |
| Fraîcheur et alertes (M1-6, M2-15) | 5 | 5 | 1 | 25 | fait |
| Phrases et défauts calculés, constats datés (M1-4, M1-17, M2-2) | 5 | 5 | 2 | 12,5 | fait |
| « À confirmer » de CON (M1-5, M2-11) | 5 | 4 | 2 | 10 | fait (calculé, pas écrit en dur) |
| Listes « À corriger » (M2-3) | 5 | 5 | 2 | 12,5 | fait |
| Champs connus un par un (M2-10) | 4 | 5 | 1 | 20 | fait |
| Services rapprochés des BU (M2-12) | 4 | 4 | 3 | 5,3 | fait côté calcul (lecture à la demande) |
| Changements depuis le calcul (M1-14, M2-15) | 4 | 4 | 2 | 8 | fait (journal MIHA ; Heloise plus tard) |
| Liste des locaux d'un risque (M1-9) | 4 | 4 | 3 | 5,3 | partiel : A donne les étages à relire |
| Pistes de visite (M1-16) | 3 | 2 | 3 | 2 | plus tard |
| Dictionnaire des libellés (M2-13) | 3 | 3 | 3 | 3 | plus tard |

## 2. La couche de calcul (ce qui se passe à l'ouverture)

1. **`LocCharger()`** lit `'Helora - Business Units'` une fois : `ShowColumns` de 18 colonnes, aucun filtre, 402 lignes (limite
   de l'appli : `ProjLimiteLignes`, 2 000). Tronquée, vide ou en échec : message, **aucun total**.
2. Elle construit `colLocBU` (402 étages, forme `TLoc`), puis, par `GroupBy` sur ces lignes, `colLocSite` (24, avec le nom
   court et l'ID de la Liste des sites par pôle + code + Actif), `colLocBloc` (114), `colLocPole` (5) et `gLocGroupe`. Une seule
   fonction somme tous les niveaux (`LocSomme`) : les totaux ne peuvent pas diverger d'un niveau à l'autre.
3. Elle calcule `colLocDefauts` (défauts du jour et constats datés).
4. Les écrans ne lisent ensuite que ces petites collections (leçon 7 : calculer une fois, afficher ensuite). Coût : environ
   114 + 24 + 5 + 1 filtres de 402 lignes et autant de sommes (EST. bien sous la seconde côté client, à mesurer par C) ;
   l'interpréteur de l'essai le fait en 0,3 s.
5. **À la demande, après `LocCharger`** : `LocServicesCharger()` (index de recherche, lignes « Service », filtre délégable sur
   la colonne indexée Nature, 489 lignes au 9/12) et `LocJournalCharger()` (journal des locaux, lignes créées après le calcul,
   filtre délégable sur « Créé »). `LocCharger` reste une seule lecture.

### Résultat réel (calcul de la nuit, sortie des formules dans l'essai)

| Portée | Locaux | Surface | Mesurés | Remplissage | Amiante | Produits dangereux | RX | Protection incendie |
|---|---:|---|---|---|---|---|---|---|
| Total HELORA | 10 419 | 112 539 m² connus | 7 248 / 10 419 | 16,1 % (32 138 / 199 254) | 3 sur 34 | 1 sur 383 · dont 382 à confirmer | 1 sur 383 · dont 382 à confirmer | 449 · dont 382 à confirmer |
| Jolimont (CHJ) | 4 426 | 54 661 m² connus | 3 624 / 4 426 | 17,6 % | 3 sur 34 | 1 sur 1 | 1 sur 1 | 67 |
| Nivelles (CHN) | 1 436 | 16 876 m² connus | 1 269 / 1 436 | 18,6 % | vide | vide | vide | aucun degré |
| Constantinople (CON) | 1 420 | surface non renseignée | 0 / 1 420 | 11,6 % | vide | 0 sur 382 · à confirmer | 0 sur 382 · à confirmer | 382 · à confirmer |
| Lobbes (CHL) | 1 009 | 14 976 m² connus | 988 / 1 009 | 20,6 % | vide | vide | vide | aucun degré |
| Kennedy (KEN) | 892 | 20 515 m² connus | 891 / 892 | 20,9 % | vide | vide | vide | aucun degré |
| Warquignies (CHW) | 719 | surface non renseignée | 0 / 719 | 0 % (aucun des 19 champs renseigné) | vide | vide | vide | aucun degré |
| Tubize (CHT) | 517 | 5 512 m² connus | 476 / 517 | 14,6 % | vide | vide | vide | aucun degré |

Détail par bloc (exemples contrôlés) : CHJ/A amiante « 1 sur 2 », annonce « Amiante : 1 Oui sur 2 réponses, 821 locaux non
renseignés » ; CHJ/D « 2 sur 32 » ; CHJ/B « vide » (plus de tiret) ; un site sans local : « — » partout, « aucun local existant ».
Champs connus un par un (M2-10) : CON surface 0 %, produits dangereux et RX 26,9 %, autres champs 11,1 % ; CHJ 81,9 % · 0,8 % ·
< 0,1 % · < 0,1 % · 16,7 % ; KEN 99,9 % · 0 % · 0 % · 0 % · 19,8 % ; groupe : surface 69,6 %, autres champs 15,3 %.
« À corriger » (M2-3) : sites CON 1 420, CHJ 802, CHW 719, CHN 167, CHT 41, CHL 21, KEN 1 locaux sans surface ; six blocs
(CON/T 768, CON/P 356, CHW/C 317, CHW/B 312, CON/A 296, CHJ/N 197) font 2 246 des 3 171.
Phrase calculée (M1-4) : « Amiante, produits dangereux, RX ou protection incendie renseignés dans 2 sites sur 24 : CHJ, CON.
Aucune réponse dans 5 sites qui ont des locaux (4 573 locaux) : CHL, CHN, CHT, CHW, KEN. Les 17 sites sans local n'ont aucune
donnée. » Périmètre (M2-14) : « 24 sites structurés dans les Business Units, dont 7 avec des locaux existants ; 88 blocs,
dont 46 avec des locaux ; Liste des sites : 103 sites actifs. » Fraîcheur : « Totaux calculés le 10/12/2026 à 00:00 ».

## 3. Contrat pour B et C (résumé ; `CONTRAT.md` fait foi)

**Renommage (demande D0 de B, bloquant)** : la variable de navigation s'appelle **`gLocNav`** et non `gLoc` : `gLoc` existe
déjà dans v10 (`Scr_Local`, `Scr_Relire`, enregistrement de HEL-ISE) ; deux types pour une variable, Studio refuse. L'essai
vérifie désormais chaque nom contre App.Formulas **et** les écrans de v10.

**Lectures (fonctions de comportement)** : `LocCharger(): Void` · `LocServicesCharger(): Void` · `LocJournalCharger(): Void`.

**Collections** : `colLocBU` · `colLocBloc` · `colLocSite` · `colLocPole` (forme `TLoc`) · `colLocDefauts` (`TLocDefaut`) ·
`colLocServ` (`TLocServ`) · `colLocIdxEt` (`{Site, Etage, M2, DansBU}`) · `colLocJournal` (`TLocJournal`) ; temporaires vidées :
`colLocSrc`, `colLocIdxSrc`, `colLocJourSrc`.

**Variables** : `gLocNav` (`TLocNav` = `{Site, Bloc, Vue}` ; `Vue` appartient à B) · `gLocGroupe` (`TLoc`) · `gLocEtat`,
`gLocErreur`, `gLocLu` · `gLocIdxEtat`, `gLocIdxErreur`, `gLocIdxDates` (`{Cree, Modifie}`) · `gLocJourEtat`, `gLocJourErreur`.

**Champs des tables renvoyées**
- `TLoc` : `Niveau, Cle, Nom, Pole, Site, Bloc, Etage, SiteId, Rang, Pseudo, NbEtages, NbBlocs, NbBlocsAvec, NbSites,
  NbSitesAvec, N, M2, NSurf, CR, CA, AmO, AmR, PdO, PdR, RxO, RxR, RF, Unif, NonCalc, Ancien, CalcMin, CalcMax`.
- `TLocRisque` : `Cle, Titre, Oui, Non, NonRens, Rep, N, AConf, Etat, Cellule, Detail, Couv, Annonce`.
- `TLocChamp` : `Ordre, Champ, Unite, Ren, App, Pct, Annonce`.
- `TLocDefaut` : `Ordre, Code, Famille, Portee, Site, Bloc, Nb, Texte, Affiche, Le`.
- `TLocServ` : `Site, Service, M2, NbEtages` ; `TLocRappro` : `Site, M2Index, M2BU, Ecart, EtagesIndex, EtagesSansIndex,
  HorsBU, Etat, Texte`.
- `TLocJournal` : `Local, Site, Bloc, Etage, Champ, Avant, Apres, Motif, Origine, Par, Le, Securite`.

**Fonctions** (signatures exactes dans `CONTRAT.md` §3) :
- portées : `LocGroupe()`, `LocPole(pole)`, `LocSite(site)`, `LocBloc(site, bloc)`, `LocEtage(cle)`, `LocPortee()` → `TLoc` ;
- listes → `TLocs` : `LocPoles()`, `LocSitesAvec(pole)`, `LocSitesSans(pole)`, `LocBlocs(site)`, `LocBlocsSans(site)`,
  `LocPseudos(site)`, `LocEtages(site, bloc)`, `LocACorriger(site, bloc)`, `LocBlocsACorriger()`, `LocEtagesAvec(r, oui)` ;
- textes → `Text` : `LocNb`, `LocM2`, `LocSigneM2`, `LocPluriel`, `LocPct`, `LocFraction`, `LocSurface`, `LocSurfaceCouv`,
  `LocRemplissage`, `LocRemplCouv`, `LocLibelle`, `LocCalcEtat`, `LocCalcTexte`, `LocCalcAlerte`, `LocCalcPortee`,
  `LocRisquesPhrase`, `LocPerimetre`, `LocStatut`, `LocServicesSource`, `LocChangementsTexte`, `LocTuile` ; `LocCases` → nombre ;
- risques : `LocRisque(a, r)`, `LocRF(a)` → `TLocRisque` ; `LocRisques(a)` → `TLocRisques` (3 dangers, sans RF) ;
- champs : `LocChamps(a)` → `TLocChamps` ; services : `LocServices(site)` → `TLocServs`, `LocServicesRappro(site)` → `TLocRappro` ;
  changements : `LocChangements(site, bloc)` → `TLocJournaux` ;
- navigation et défauts : `LocNav0()` → `TLocNav` ; `LocDefaut(…)` → `TLocDefaut` (interne) ; `LocSomme(…)` → `TLoc` (interne).
**Formules nommées** : `LocChampsFixes` (19), `LocPseudoBlocs`, `LocAvertRisques`, `LocMethode`, `LocRisquesDef`, `LocChampsSecurite`.

**Pour C (intégration)** : appliquer `T23A.formules(en)` après T21 B (ou après la table B de T23, l'ordre est libre : A ne
touche aucun nom de B) ; actualiser la source BU dans Studio ; mesurer l'ouverture (`LocCharger`) et le temps d'analyse de
Studio sur la section (leçon 7 : `LocCharger` fait environ 15 000 caractères) ; vérifier dans Studio que « Totaux calculés le »
s'affiche 00:00 le 10/12 (colonne en heure standard) et non 23:00 le 09/12 (colonne « indépendante du fuseau ») : si c'est le
second cas, le dire, la correction tient dans `LocCharger` (une ligne).

## 4. Règles de calcul et d'affichage (rappel de ce qui est codé)

- **Remplissage** : Σ champs renseignés ÷ Σ champs applicables (règle v2 de T19 A, jamais une moyenne de pourcentages) ;
  « 0 % » seulement si rien n'est rempli, « 100 % » seulement si rien ne manque, « < 0,1 % », « 99,9 % », « sans objet » sans
  local ; jamais « 0,0 % ». Les comptes viennent du flux, dont la règle diffère de la v2 sur un point (personnes, lits et
  fauteuils comptés si > 0) : c'est dit dans « Méthode » et dans les défauts (constat `regle`).
- **Table de vérité** (M2-1) : N = 0 → « aucun local existant », « — », « sans objet » ; NSurf = 0 → « surface non renseignée
  · 0 / n locaux mesurés » (jamais « 0 m² », jamais « aucune surface ») ; NSurf < N → « x m² connus · n / N » ; NSurf = N →
  « x m² » ; CR = 0 → « 0 % · aucun des 19 champs renseigné » ; réponses = 0 → « vide » ; Oui = 0 et réponses > 0 → « 0 sur r » ;
  RF = 0 → « aucun degré » ; aucune date → « Totaux jamais calculés ».
- **À confirmer** : sur un étage, produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun
  Oui, sans réponse amiante. Calculé ; aujourd'hui seulement CON (A 234, P 66, T 82). Le tableau ne retire rien.
- **Fraîcheur** : `LocCalcEtat()` = « manque » si le jour du dernier calcul est avant aujourd'hui ; « ecart » si des étages ont
  une date plus ancienne ou aucune date ; l'alerte dit la date en heure locale. Pas de marge pour la durée du flux (elle serait
  un nombre écrit en dur) : à fixer après la mesure du flux.

## 5. Ce que le tableau dit des défauts de données (`colLocDefauts`, 18 lignes au calcul de la nuit)

| Code | Famille | Texte produit (extrait) | L'écran affiche |
|---|---|---|---|
| `surface-site` | métré | « Warquignies (CHW) : surface non renseignée sur 719 locaux existants » ; « Constantinople (CON) : … sur 1 420 … (d'autres champs sont remplis : métré à faire) » | « surface non renseignée · 0 / n locaux mesurés », jamais 0 m² |
| `surface-bloc` | métré | « CHJ/N : surface non renseignée sur 197 locaux existants, dans un site dont les autres blocs sont mesurés » | sur la ligne du bloc |
| `champs0` | identification | « Warquignies (CHW) : aucun des 19 champs renseigné sur 719 locaux existants : inventaire entier à faire » | « 0 % · aucun des 19 champs renseigné » |
| `unif` | sécurité | « Constantinople (CON) : produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun Oui, sur 382 locaux (A 234, P 66, T 82) ; amiante : 0 réponse, surface : 0 local mesuré : possible valeur posée en masse, origine à confirmer » | « 0 sur n · à confirmer » |
| `cases` | technique | « Kennedy (KEN) : autant de cases Extraction ou Pulsion cochées que de locaux (892 / 892) : à vérifier » | remplissage tel que calculé |
| `risques-vide` | sécurité | « Aucune réponse amiante, produits dangereux, RX ni protection incendie dans 5 sites qui ont des locaux (4 573 locaux) : CHL, CHN, CHT, CHW, KEN » | « vide », jamais 0 ni tiret |
| `blocs-sans` | référentiel | CHJ 5 (EG, P, S, V, ZL), CHL 2, CHN 1, CHT 1, KEN 8 (F, G, H, L, P, Q, R, U ; 24 étages) : « à inventorier ou hors périmètre ? » | ligne repliée, sans zéro |
| `sites-sans` | référentiel | « 17 sites des Business Units sans aucun local existant : HDN, BUI, … » | « sans objet », jamais 0 % |
| `hors-liste` | référentiel | « MAU : site des Business Units absent de la Liste des sites (pôle PO3) » | le code, sans carte d'identité |
| `pseudo`, `jamais`, `ancien`, `incoherent` | référentiel, calcul | absents aujourd'hui (aucun pseudo-bloc habité, toutes les lignes calculées le même jour, aucune contrainte violée) ; l'essai les provoque | |
| `dept`, `sansbu`, `regle`, `index` | constats datés | Département vide (relevé du 09/12 à 20 h 40) ; locaux sans ligne BU (« TEST », « Compacteur 1 ») ; règle du flux > 0 ; index de recherche non filtré sur Existe | chacun avec sa date (`Le`) |

## 6. Réponses aux avis du tour 3

### M1 (responsable technique, conseiller en prévention)

| # | Remarque | Réponse | Ce qui est fait, ou la raison | Étape suivante |
|---|---|---|---|---|
| 1 | Risques additionnés, RF « à risque » | **fait** | Aucune fonction ne somme des dangers ; `LocRisques(a)` = 3 dangers séparés, chacun avec sa couverture ; `LocRF(a)` à part, titré « Protection incendie » | B : trois tuiles + une tuile Protection incendie |
| 2 | Oui / Non / non renseigné à chaque niveau | **fait** | `TLocRisque.Oui`, `Non`, `NonRens`, `Detail` sur toute `TLoc` (groupe, pôle, site, bloc, étage) ; RF à deux états | B affiche `Detail` |
| 3 | Tiret trompeur, « 1 » sans couverture | **fait** | `Cellule` : « vide » / « 1 sur 2 » / « — » (aucun local seulement) ; `Annonce` = votre phrase exacte (« Amiante : 1 Oui sur 2 réponses, 821 locaux non renseignés ») | B : plus de tiret |
| 4 | Vue sites × risques, phrase calculée | **fait (calcul)** | `colLocSite` + `LocRisque` par site ; `LocRisquesPhrase()` calculée (« 2 sites sur 24 : CHJ, CON… ») | B : la vue |
| 5 | CON : 382 « Non » à confirmer | **fait** | Motif uniforme calculé par étage (`Unif`) ; cellules « 0 sur 382 · à confirmer » ; défaut `unif` avec A 234, P 66, T 82 | Anand : origine des valeurs |
| 6 | Fraîcheur visible et contrôlée | **fait** | `LocCalcTexte` (heure locale), `LocCalcEtat` / `LocCalcAlerte` (manque, dates différentes, jamais calculé), `LocCalcPortee` ; « au moins n changements depuis le calcul, dont m sur la sécurité » par `LocChangementsTexte`. **Plus tard** : la marge pour la durée du flux (nombre à fixer après mesure) | C : vérifier l'heure locale dans Studio |
| 7 | Locaux comptés nulle part | **partiel** | Constat daté `sansbu` (« TEST », « Compacteur 1 ») ; contrôles de cohérence `incoherent`. **Plus tard** : le compte publié par le flux (clé `Locaux.SansBU` de « MIHA - Paramètres ») demande l'accord d'Anand | Anand |
| 8 | Colonnes de risque par étage | **fait** | `colLocBU` a la forme `TLoc` : `LocRisque(LocEtage(cle), r)` ; `LocEtages(site, bloc)` dans l'ordre du bâtiment | B : colonnes par étage |
| 9 | Liste des locaux au clic | **partiel** | `LocEtagesAvec(r, oui)` donne les seuls étages à relire (amiante Oui : CHJ seulement). **Plus tard** : la lecture HEL-ISE par étage (`StartsWith(Title, étage & "/")`) et le degré RF, à C | C |
| 10 | « Ce n'est pas l'inventaire » | **fait** | `LocAvertRisques` (votre phrase) et ligne « Mise en garde » de `LocMethode` | lien vers les documents officiels si Anand le donne |
| 11 | Contrôlé, Surveillé | **fait (texte)** / **plus tard (colonnes)** | `LocMethode` dit qu'ils ne sont pas comptés et que leur sens est à confirmer ; deux paires de colonnes `MIHA_*` demandent l'accord d'Anand | Anand |
| 12 | Valeur « Sans » pour le RF | **refusé ici** | Modification de liste, hors de la couche de calcul (DECISIONS G.6) ; l'écran garde « avec un degré / sans valeur » et aucune couverture RF en % | Anand (proposition A9 de T19) |
| 13 | Blocs sans local, NA et TOUS | **fait** | `LocBlocsSans`, `LocPseudos`, défauts `blocs-sans`, `pseudo` ; NA et TOUS hors des comptes | Anand : sens de NA et TOUS |
| 14 | Changements sur la sécurité d'abord | **fait** | `LocChampsSecurite` (libellés exacts de la fiche) ; `colLocJournal.Securite` ; `LocChangements` trie sécurité d'abord ; rappel NoraH V2 / SharePoint | B |
| 15 | Surfaces : prudence, source de l'index | **fait** | Règle de B gardée (`LocSurface`, `LocSurfaceCouv`) ; `LocServicesSource()` donne la source, ses dates lues dans l'index et sa limite | B |
| 16 | Pistes de visite (index × risques) | **plus tard** | Demande des mots-clés validés et l'index lu ; ICE 2 | après le rapprochement des services |
| 17 | « Données à vérifier » et « Méthode » figés | **fait** | `colLocDefauts` recalculé à chaque ouverture + constats datés ; `LocMethode` reprend la règle du flux (`docs/FLUX_RECALCUL_BU.md`) | B |

### M2 (patrimoine, planification des espaces, qualité des données)

| # | Remarque | Réponse | Ce qui est fait, ou la raison | Étape suivante |
|---|---|---|---|---|
| 1 | Une table de vérité unique | **fait** | §4 ; codée une fois (`LocSurface`, `LocSurfaceCouv`, `LocRemplissage`, `LocRemplCouv`, `LocRisque`, `LocCalcTexte`) | B l'applique partout |
| 2 | Phrases en dur devenues fausses | **fait** | Toute phrase est une formule sur `colLoc*` ou un constat daté ; aucun nombre de données dans la section (contrôle 4) | |
| 3 | Liste « À corriger » | **fait** / **plus tard (« à qui »)** | `LocACorriger(site, bloc)`, `LocBlocsACorriger()`, champs manquants = CA − CR, sans réponse amiante = `NonRens` ; familles dans `colLocDefauts.Famille`. Le responsable du site : colonne de la Liste des sites non relevée ici | relever la colonne, accord d'Anand sur les familles |
| 4 | CHW et CON : deux chantiers | **fait** | `champs0` (CHW : inventaire entier) et `surface-site` (CON : métré, d'autres champs remplis) ; aucune extrapolation | B : bandeau |
| 5 | Couverture de surface et remplissage par bloc | **fait** | `colLocBloc` porte tout ; mêmes fonctions qu'au site | B : colonnes |
| 6 | Pseudo-blocs NA, TOUS | **fait** | Hors des comptes (88 blocs réels, 46 avec des locaux) ; signalés seulement s'ils ont des locaux | |
| 7 | Blocs réels sans local | **fait** | `LocBlocsSans`, défaut `blocs-sans` (KEN 8, 24 étages) | Anand : à inventorier ou hors périmètre ; BU « CHJ/PKG/S-2 » |
| 8 | 2 locaux sans BU | **partiel** | Constat daté ; « non suivis par le tableau », jamais rien. Compte publié par le flux : **plus tard** (accord d'Anand) | Anand |
| 9 | Règle affichée = règle calculée | **fait** / **refusé (plafond chiffré)** | `LocMethode` mot pour mot ; constat `regle`. Le plafond « 89,5 % » n'est pas écrit (ce serait un nombre en dur) : la méthode dit « un local sans lit ni fauteuil ne peut pas atteindre 100 % » ; le reste à faire = CA − CR | Anand : vider les 0 d'import puis compter 0 |
| 10 | Détail par champ | **fait** | `LocChamps(a)` : 4 champs exacts + « autres champs comptés » (vos chiffres : CON 11,1 %, CHJ 16,7 %, KEN 19,8 %) | `MIHA_Champs` si Anand l'accepte |
| 11 | Valeurs posées en masse | **fait** | `unif` (CON) et `cases` (KEN 892 / 892), « à confirmer » / « à vérifier », rien de retiré | Anand, auteur de l'import |
| 12 | Index de recherche à rapprocher | **fait (calcul)** / **plus tard (flux)** | `LocServicesRappro(site)` (m² index contre m² BU, étages sans index, étages hors BU) ; le N de l'index n'est jamais exposé ; réécriture par le flux : accord d'Anand | C : mesurer la lecture ; Anand |
| 13 | Dictionnaire des libellés | **plus tard** | Libellés gardés tels quels (`LocServices`) ; le dictionnaire demande l'index lu et validé | après le rapprochement |
| 14 | 24 sites sur 103 | **fait** | `LocPerimetre()` ; MAU en défaut `hors-liste` | B : sous-titre |
| 15 | Fraîcheur et changements depuis | **fait** / **plus tard (Heloise)** | Comme M1-6 ; Heloise sans site : pas dans cette version | C, B |
| 16 | Arrondis | **fait** | Sommes brutes, arrondi à l'affichage (112 539 au total, 112 540 en sommant les sites arrondis) ; dit dans « Méthode » | |
| 17 | Ordre des étages | **fait** | `LocEtages` : `RangEtage` (N01b juste au-dessus de N01), du haut vers le bas, illisibles à la fin ; étage sans local « aucun local existant » | |
| 18 | Atouts à garder | **fait** | n/N, fraction, « sans objet », couverture, parcours jusqu'à l'étage : tous fournis par la couche | |

## 7. Accessibilité (a11y-architect)

**Plateforme** : Power Apps canevas, PC. La couche fournit le texte ; B pose `AccessibleLabel`, `Live`, `Role`.

**Arbre lu par un lecteur d'écran (exemples produits par les formules)** :
1. Région d'état (`Live.Polite`, `LocStatut()`) : « Totaux lus : 402 étages, 10 419 locaux existants. Totaux calculés le
   10/12/2026 à 00:00. » ; en échec : le message de `gLocErreur` (« La liste « Helora - Business Units » n'a pas pu être lue… »).
2. Alerte (`LocCalcAlerte()`, si non vide) : « Le calcul de cette nuit manque : chiffres du 10/12/2026 à 00:00. Les fiches
   modifiées depuis n'y sont pas. »
3. Ligne de site (`LocLibelle`) : « Jolimont (CHJ), 4 426 locaux existants, surface 54 661 m² connus, 3 624 / 4 426 locaux
   mesurés, remplissage 17,6 % (14 780 / 84 113 champs), Amiante : 3 Oui sur 34 réponses, 4 392 locaux non renseignés, …,
   Protection incendie : 67 locaux avec un degré, 4 359 sans valeur » ; site sans local : « BUI, aucun local existant ».
4. Case de risque (`Annonce`) : « Produits dangereux : 0 Oui sur 382 réponses, 1 038 locaux non renseignés ; 382 réponses à
   confirmer (motif uniforme) ».

**Correspondance WCAG 2.2** : 1.1.1 et 1.4.1 (tout état est un mot : « vide », « — », « à confirmer », « aucun degré » ;
jamais la couleur ni une icône seules) ; 1.3.1 (`Cellule`, `Detail`, `Annonce` donnent la même information à trois
profondeurs) ; 3.3.1 (chaque erreur de lecture dit sa cause et quoi faire : « Relevez la limite… puis Relire ») ; 4.1.2 (nom
complet des lignes) ; 4.1.3 (`LocStatut`, `LocCalcAlerte` pour une région polie). Contrastes, focus, cibles : écran de B.

**ADR-ACC-002 : « — » n'est pas « vide ».** Statut : proposé. Contexte : le tiret de T19 disait à la fois « aucun Oui » et
« personne n'a répondu » (M1-3). Décision : « — » est réservé au cas « aucun local existant » (sans objet) et son `Annonce`
le dit en toutes lettres ; « vide » = aucune réponse ; « 0 sur r » = r réponses, aucun Oui. Conséquence : un lecteur d'écran
et un œil lisent la même chose ; aucune case de risque n'affirme une sécurité qui n'a pas été vérifiée.

## 8. Données (database-reviewer)

- **Lectures** : trois sources, trois requêtes, toutes délégables ; aucune requête par ligne (pas de N+1) ; colonnes nommées
  (`ShowColumns`) pour les BU et l'index ; le journal est lu entier sur ses lignes postérieures au calcul (petite liste).
- **Types** : `TLoc` déclare chaque champ (texte, nombre, booléen, date-heure) ; la date du calcul reste une date-heure
  (affichée en heure locale) ; les comptes du flux sont des nombres, un vide (jamais calculé) devient 0 avec `NonCalc` = 1, pour
  ne jamais confondre « 0 » et « pas calculé ».
- **Contraintes vérifiées à chaque chargement** (défaut `incoherent`) : Oui ≤ réponses ≤ locaux pour les trois dangers,
  RF ≤ locaux, CR ≤ CA, CA ≥ 19 × N, m² > 0 si et seulement si au moins un local mesuré. Aucune n'est violée au 10/12 ; une
  ligne fautive est signalée et ses chiffres gardés tels que lus.
- **Clés** : l'étage est `Title` (« CHJ/A/N00 »), la même clé que l'index et que le journal (préfixe du code local) ; les
  codes de site sont uniques dans les BU (24 couples pôle-site, 24 codes).
- **Risque futur** : si le flux n'écrit plus que les lignes qui changent (proposition de C en T19), la date des autres lignes
  vieillira et `LocCalcEtat` dira « ecart » chaque nuit. Il faudra alors que le flux écrive la date sur toutes les lignes, ou
  une clé « Locaux.TotauxCalculesLe » dans les Paramètres : à trancher avec C avant ce changement.

## 9. Essai (`python3 -B rounds/T23/A/essai_t23a.py` : « Résultat : OK »)

0-1. v10 régénéré à l'identique par `tools/miha_t21.formules()` ; section ajoutée à la fin ; App.Formulas en et fr écrits ici.
2. `tools/fxcheck.py` et le `check` de `tools/miha_t15.py` (en, fr, 71 définitions) ; chaque définition analysée par
   l'interpréteur ; `tools/verif_studio.py` : OK.
3. Contrat : 71 noms, absents de v10 (App.Formulas et écrans) ; 66 fonctions appelées, toutes connues ; une lecture par
   source, filtres délégables ; IfError à branches booléennes ; leçons 2 (Ungroup avec identificateur), 4, 7 ; `CONTRAT.md`
   cite tous les noms.
4. Aucun des 214 nombres des données réelles dans la section ; nombres écrits : 0, 1, rangs, Char(160), seuils de la règle
   v2, 19 (règle du flux), dates des constats.
5. Simulation sur les 402 lignes (264 étages aux codes réels de `DONNEES_REELLES.md`, les autres en codes d'essai ; valeurs du
   bloc sur son premier étage, faute de valeurs par étage dans le fichier) : sommes du groupe, des 5 pôles, 24 sites et 114
   blocs identiques au fichier ; 7 cas de `LocPct` ; 22 cellules et détails de risque ; listes ; défauts ; phrases ; 154
   textes sans « 0,0 % », « BU seul », « aucune surface », « Groupe HELORA », « non RF » ; états : calcul manquant, dates
   différentes, étage jamais calculé, rien de calculé, panne puis relecture, lecture tronquée (2 000 lignes), liste vide,
   pseudo-bloc habité, contrainte violée, sans Liste des sites, `gLocNav` conservé ; services et changements sur des lignes
   d'essai **simulées** (l'index réel n'est pas exporté, le journal réel est vide), tuile.
Limites : l'interpréteur est un modèle (`rounds/T20/B/pfx.py`) ; ni Studio ni SharePoint n'ont été touchés.

## 10. Questions pour Anand
1. Constantinople : d'où viennent les réponses produits dangereux, RX et protection incendie identiques sur 382 locaux (import,
   valeur par défaut, relevé de terrain) ?
2. Le flux peut-il publier le nombre et les Id des locaux existants sans ligne BU (clé `Locaux.SansBU` de « MIHA - Paramètres ») ?
3. NA et TOUS dans les Business Units : que représentent-ils ? Les blocs sans local (Kennedy F, G, H, L, P, Q, R, U ; Jolimont
   EG, P, S, V, ZL ; Lobbes ADL, PKG ; Nivelles PKG ; Tubize E) : à inventorier ou hors périmètre ? Créer la BU « CHJ/PKG/S-2 » ?
4. Personnes, lits, fauteuils : vider les 0 posés par l'import de CON, puis compter 0 comme une réponse (règle v2) ?
5. Contrôlé et Surveillé : zones de radioprotection ? Si oui, deux paires de colonnes `MIHA_*` à ajouter au flux.
6. Le flux peut-il réécrire les lignes « Service » de l'index sur les seuls locaux « Oui » (M2-12 c) ?

## Résumé (10 lignes)
1. `t23_a.py` ajoute à App.Formulas (v10, lu sans écriture) 71 définitions `Loc*` : types, règles, fonctions, trois lectures.
2. `LocCharger()` lit une fois les 402 lignes BU (`ShowColumns`), calcule étages, blocs, sites, pôles et groupe par une seule fonction de somme.
3. Résultat réel : 10 419 locaux, 112 539 m² connus (7 248 / 10 419 mesurés), remplissage 16,1 %, RF 449, identiques au fichier.
4. Risques : Oui / Non / non renseigné à chaque niveau, « vide » sans réponse, « — » sans local, protection incendie à part.
5. CON : « 0 sur 382 · à confirmer », motif calculé par étage, jamais écrit en dur ; KEN : cases cochées partout, à vérifier.
6. Fraîcheur : « Totaux calculés le 10/12/2026 à 00:00 », alertes si le calcul manque, si des dates diffèrent, si un étage n'est pas calculé.
7. Défauts calculés à chaque ouverture (18 lignes : surfaces, champs, blocs et sites sans local, MAU, contraintes) et 4 constats datés.
8. Pour B : `gLoc` devient `gLocNav` (conflit avec v10) ; services rapprochés des BU, changements depuis le calcul, tuile du choix du pôle.
9. Réponses : M1 13 faits, 3 partiels ou plus tard, 1 refusé (valeur « Sans », hors calcul) ; M2 12 faits, 4 faits avec une part plus tard, 2 partiels ou plus tard ; seul refus, le plafond chiffré (nombre en dur).
10. Essai OK : syntaxe (fxcheck, miha_t15, verif_studio), contrat, aucun chiffre en dur, simulation sur les vraies données et 13 états.
