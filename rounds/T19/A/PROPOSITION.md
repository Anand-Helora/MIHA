# T19, équipe A : Remplissage et risques (tableau de bord Locaux, niveau groupe)

> **Tour 2** : la règle de remplissage est remplacée par la **règle unique v2** de `CONFRONTATION.md` §2.3 (19 champs + 2
> conditionnels, groupe 16,2 %). Les chiffres de remplissage ci-dessous (18,0 %) sont ceux du tour 1. Les risques et les
> défauts restent valables ; la note « hors périmètre » devient un constat daté (voie 1d de C).

9 décembre 2026. Source unique des chiffres : `rounds/T19/data/locaux_agregats.json` (relevé du 09/12/2026 à 20 h 40,
lecture seule, 57 244 lignes). Chaque chiffre ci-dessous est recalculé par `calcul_a.py` (sortie : `calcul_a.json`) et,
dans la maquette, par le JavaScript de `maquette_A.html`. Rien n'est saisi à la main.
Livrables : ce fichier, `maquette_A.html` (générée par `gen_a.py`), 11 PNG 1366 × 768 rendus par `rendu_a.py` (Playwright).

## 0. Profils ECC lus et appliqués

| Profil | Ce qu'il impose | Où c'est appliqué ici |
|---|---|---|
| skill `product-lens` (`/home/claude/ecc/repo/skills/product-lens/SKILL.md`) | Mode 1, diagnostic en 7 questions ; mode 4, priorisation ICE ; « chaque recommandation a une étape suivante » | §1 (diagnostic, ICE), §9 (propositions avec critère d'acceptation) |
| agent `database-reviewer` (`agents/database-reviewer.md`) | Types justes (booléen, texte, horodatage), contraintes, pas de `SELECT *`, index sur les colonnes de filtre et de jointure, vérifier les hypothèses par la mesure | §2 (« renseigné » selon le type de colonne), §5 (défauts de données), §6 (colonnes à lire, jointure par identifiant, filtres) |
| agent `a11y-architect` (`agents/a11y-architect.md`) | WCAG 2.2 AA : POUR, contraste 4,5:1 et 3:1, cible ≥ 24 px, ordre de focus, nom-rôle-valeur, messages d'état, jamais la couleur seule ; livrer l'arbre d'accessibilité et la correspondance des critères ; ADR-ACC | §7 (arbre, focus, contrastes mesurés, ADR-ACC-001) |

Le profil `database-reviewer` est écrit pour PostgreSQL ; il est transposé à SharePoint et aux collections Power Apps
(pas d'`EXPLAIN` possible ici, pas de schéma modifié : DECISIONS G.6).

## 1. Diagnostic produit (product-lens, mode 1)

1. **Pour qui.** BIM (Anand : piloter l'encodage), techniciens (savoir quoi compléter sur leur site), direction (état de
   la donnée et locaux à risque). Anand : « plusieurs de ces publics ».
2. **La douleur, chiffrée.** Personne ne sait aujourd'hui ce que vaut une fiche. Mesure du 09/12 : **18,0 %** des champs
   applicables renseignés ; **1 747 locaux existants** (CHM, Warquignies) n'ont que le BU ; **aucune fiche complète**
   (Département vide partout) ; l'amiante n'a une réponse que sur **35 locaux sur 10 029**.
3. **Pourquoi maintenant.** MIHA rend la fiche modifiable (T12, T13) : il faut une mesure avant de lancer l'encodage, et
   la même mesure après.
4. **Version 10 étoiles.** Remplissage par bloc et par étage, évolution dans le temps, liste cliquable des locaux à
   compléter, objectif par site.
5. **MVP.** Deux panneaux calculés au chargement : Remplissage (par site, détail par champ) et Risques (Oui / Non /
   non renseigné, couverture, par bloc).
6. **Anti-objectifs.** Une note unique qui cache les trous ; un risque « 0 » là où rien n'est renseigné ; un délai
   réglable (Anand : « à jour, calculés au chargement ») ; toute écriture dans les listes.
7. **Comment savoir que ça marche.** Le taux par champ monte site par site entre deux chargements ; la couverture de
   l'amiante (35 / 10 029) monte. Le journal MIHA est vide aujourd'hui (0 ligne) : pas de courbe d'évolution possible.

**Priorisation ICE (mode 4)**, impact × confiance ÷ effort, de 1 à 5 :

| Élément de panneau | I | C | E | ICE | Décision |
|---|---|---|---|---|---|
| Taux par champ (groupe ou site) | 5 | 5 | 1 | 25 | P1 |
| Risques Oui / Non / non renseigné, avec couverture | 5 | 5 | 1 | 25 | P1 |
| Remplissage par site (liste cliquable) | 4 | 5 | 1 | 20 | P1 |
| Données à vérifier | 4 | 4 | 1 | 16 | P1 |
| Risques par bloc (clic sur un site) | 4 | 4 | 2 | 8 | P1 (déjà dans le relevé) |
| Vue tableau champs × sites | 3 | 5 | 2 | 7,5 | P2 (et jumeau accessible) |
| Remplissage par bloc | 4 | 3 | 2 | 6 | P2 (calculable dans l'appli, absent du relevé) |
| Nombre de « fiches complètes » | 1 | 5 | 1 | 5 | Écarté : 0 partout tant que Département est vide |
| Évolution dans le temps | 4 | 2 | 4 | 2 | Plus tard (journal vide) |

## 2. Le niveau de remplissage : définition proposée

**Population.** Les locaux dont `Existe?` (field_7, **texte**) vaut exactement « Oui » : **10 029**. Les 47 214 « Non »
et la ligne sans valeur sont hors calcul. Les 16 sites qui n'ont que des lignes « Non » (CHA, BUI, ESP, REG, MDJ, VIS,
ECA, MAU, PIT, RAM, NDF, CAN, MAL, NIV, ENF, PER ; 16 200 lignes) ne s'affichent pas à 0 % : une ligne les nomme.

**Formule.** `Remplissage = Σ champs renseignés ÷ Σ champs applicables`, sommés sur les locaux du site (ou du groupe).
Jamais une moyenne de pourcentages de sites. **Poids égal par champ** (variante par rubrique chiffrée au §3).

**Champs applicables : 17 par local, plus 2 conditionnels.** Rubriques de la fiche (`tools/miha_t12.py`, `COLS`).

| Rubrique | Champ (colonne HEL-ISE) | Type | Renseigné si |
|---|---|---|---|
| Identité | Nom du local (`Nom local`) | texte | non vide après `Trim`, et ni « NA », ni « 0 », ni « - » |
| Identité | Service | texte | idem |
| Identité | Département (`Nom du Département`) | texte | idem |
| Usage | Type de local | choix | une valeur |
| Usage | Type de sol (`Type de Sol`) | choix | une valeur |
| Dimensions | Surface | nombre | > 0 |
| Dimensions | Périmètre | nombre | > 0 |
| Dimensions | Hauteur sous plafond | nombre | > 0 |
| Dimensions | Personnes (`Nombre de personnes?`) | nombre | non vide (0 est une réponse) |
| Technique | Climatisé (`Climatisé?`) | Oui/Non | « Oui » ou « Non » |
| Sécurité | Protection électrique | choix (G0, G1, G2) | une valeur |
| Sécurité | Amiante, Produits dangereux, RX, Contrôlé, Surveillé | Oui/Non | « Oui » ou « Non » (un « Non » est une réponse) |
| Influences externes | `HEL-ISE_Influences_Externes`, jointure par `Local.Id` | 1 champ | vaut familles encodées ÷ 17 (17 familles RGIE du référentiel) |
| Technique, conditionnel | Groupe d'extraction (`Nom_GE`) | texte | compté **seulement si Extraction = vrai** |
| Technique, conditionnel | Groupe de pulsion (`Nom_GP`) | texte | compté **seulement si Pulsion = vrai** |

**Hors score, montrés à part** (et pourquoi) :
- **Extraction, Pulsion** : colonnes booléennes ; « faux » = non OU pas encodé, indiscernable. Preuve dans les données :
  à Jolimont, `Nom_GP` est rempli 10 fois pour 9 cases Pulsion cochées. Elles ne servent que de condition.
- **Protection incendie** : choix 30 / 60 / 90 / 120 sans valeur « sans » ; vide = pas de degré RF ou pas encodé.
  Elle va dans Risques (« locaux RF »), pas dans le score.
- **Lits, Fauteuils** : ne s'appliquent qu'à certains types de local ; le type de local est vide pour 99,6 % des
  locaux existants (37 / 10 029 renseignés), donc la condition n'est pas calculable aujourd'hui.
- **Titre HAP** : propre au projet HAP de Kennedy (892 / 892 à KEN, 0 ailleurs).
- **Projet** (`Project_Info`) : lien facultatif vers la Liste des projets.
- **Code, BU, Item_ID, Existe** : structure du code du local (BU rempli 10 029 / 10 029).

**Règles d'affichage.** « 100 % » seulement si rien ne manque (4 427 / 4 428 s'affiche 99,9 %) ; « 0 % » seulement si
rien n'est rempli (1 / 10 029 s'affiche « < 0,1 % ») ; la fraction est toujours à côté ; un champ sans local
applicable s'affiche « sans objet » ; un groupe encodé dont on ne sait pas s'il est sur un local coché s'affiche
« à croiser » (cas de la maquette seulement : l'appli calcule local par local).

## 3. Résultat réel (relevé du 09/12/2026, 20 h 40)

### Par site

| Site | Locaux existants | Champs applicables | Renseignés | **Par champ (retenu)** | Par rubrique | 27 colonnes brutes |
|---|---:|---:|---:|---:|---:|---:|
| **Groupe** | 10 029 | 171 405 | 30 832 | **18,0 %** | 15,1 % | 16,2 % |
| Lobbes (CHL) | 1 009 | 17 153 | 3 956 | **23,1 %** | 19,1 % | 18,2 % |
| Kennedy (KEN) | 892 | 16 056 | 3 567 | **22,2 %** | 19,4 % | 30,3 % |
| Tubize (CHT) | 517 | 8 789 | 1 941 | **22,1 %** | 18,3 % | 17,6 % |
| Jolimont (CHJ) | 4 428 | 75 296 | 16 291 | **21,6 %** | 18,2 % | 17,4 % |
| Nivelles (CHN) | 1 436 | 24 412 | 5 077 | **20,8 %** | 17,2 % | 16,8 % |
| CHM | 1 028 | 17 476 | 0 | **0 %** | 0 % | 3,7 % |
| Warquignies (CHW) | 719 | 12 223 | 0 | **0 %** | 0 % | 3,7 % |

- Jolimont : 21,6 % au moins, **21,7 % au plus** : le relevé ne croise pas « case cochée » et « groupe encodé »
  (10 groupes d'extraction pour 11 cases, 10 groupes de pulsion pour 9 cases). Au groupe, 18,0 % dans les deux cas
  (30 832 à 30 851 renseignés).
- La colonne « 27 colonnes brutes » montre pourquoi exclure les champs structurels : Kennedy y gagne 8 points (BU,
  Titre HAP, Projet, Extraction remplis d'office) et Warquignies affiche 3,7 % avec le seul BU.
- Kennedy, local par local (exact) : 891 locaux ont 4 champs sur 18 (nom, service, hauteur, surface ; 18 parce
  qu'Extraction est cochée partout), 1 local en a 3.
- **Locaux sans aucun champ compté : 1 747 à 1 955** (exactement tous ceux de CHM et Warquignies ; au plus 167 à
  Nivelles, 19 à Lobbes, 22 à Tubize, 0 à Jolimont et Kennedy).
- **Fiches complètes : 0** (Département vide dans les 10 029).

### Par champ, groupe (10 029 locaux existants)

| Champ | Renseignés | % | Champ | Renseignés | % |
|---|---:|---:|---|---:|---:|
| Nom du local | 8 074 | 80,5 % | Climatisé | 3 | < 0,1 % |
| Service | 8 073 | 80,5 % | Groupe d'extraction (si coché) | ≤ 10 / 903 | à croiser |
| Département | 0 | 0 % | Groupe de pulsion (si coché) | ≤ 9 / 9 | à croiser |
| Type de local | 37 | 0,4 % | Protection électrique | 36 | 0,4 % |
| Type de sol | 38 | 0,4 % | Amiante | 35 | 0,3 % |
| Surface | 7 248 | 72,3 % | Produits dangereux | 3 | < 0,1 % |
| Périmètre | 6 356 | 63,4 % | RX, Contrôlé, Surveillé | 3 chacun | < 0,1 % |
| Hauteur sous plafond | 917 | 9,1 % | Influences externes | 2 locaux | < 0,1 % |
| Personnes | 1 | < 0,1 % | | | |

Par rubrique (groupe) : Identité 53,7 % · Usage 0,4 % · Dimensions 36,2 % · Technique ≤ 0,2 % · Sécurité 0,1 % ·
Influences externes < 0,1 %. Le détail champ × site est dans `A4_remplissage_champs_x_sites.png`.

**Lecture.** Le remplissage se résume aujourd'hui à « nom, service, surface, périmètre » sur cinq sites ; Usage,
Technique, Sécurité et Influences sont vides presque partout. L'écart entre sites (20,8 à 23,1 %) est faible : c'est
le détail par champ, pas le pourcentage, qui dit quoi compléter.

## 4. Indicateurs de risque

**Définitions** (locaux existants) : Amiante = « Oui » ; Produits dangereux = « Oui » ; RX = « Oui » ; **locaux RF** :
tout local dont « Degré de protection incendie » a une valeur, quelle qu'elle soit (Anand). Chaque indicateur est
affiché avec **sa couverture** (sur combien de locaux la question a une réponse), et « vide » quand aucun local du site
n'a de réponse : jamais « 0 ».

| Indicateur | Oui | Non | Non renseigné | Couverture | Où |
|---|---:|---:|---:|---:|---|
| Amiante = Oui | **3** | 32 | 9 994 | 35 / 10 029 (0,3 %) | Jolimont : bloc A 1, bloc D 2 |
| Produits dangereux = Oui | **1** | 2 | 10 026 | 3 / 10 029 | Jolimont (bloc absent du relevé) |
| RX = Oui | **1** | 2 | 10 026 | 3 / 10 029 | Jolimont (bloc absent du relevé) |
| Locaux RF (tout degré) | **69** | sans valeur : 9 960 (non RF ou pas encodé) | | 69 / 10 029 (0,7 %) | Jolimont : bloc A 37, D 31, PKG 1 |

- Les six autres sites : les quatre champs sont **vides** dans tous leurs locaux. Le panneau le dit en toutes lettres
  (`A9_risques_nivelles_vide.png`) : « le tableau ne peut pas dire s'il y a des locaux à risque ».
- Degrés encodés dans HEL-ISE (toutes lignes, 110 valeurs) : 60 × 99, 30 × 5, 120 × 5, 90 × 1. La répartition sur les
  seuls 69 locaux existants n'est pas dans le relevé.
- **Pas de total « locaux à risque »** : un même local peut cumuler ; sans croisement, le nombre de locaux distincts est
  seulement borné (entre 69 et 74). L'appli le calcule local par local si on le veut ; la maquette ne l'invente pas.
- **Hors périmètre** (lignes dont `Existe?` n'est pas « Oui ») : 1 amiante = Oui et 41 degrés RF. Non comptés, signalés
  sous le tableau. Ils n'apparaissent que si le chargement lit toutes les lignes (voie de l'équipe C).
- Question ouverte : `Contrôlé?` et `Surveillé?` désignent-ils des zones de radioprotection ? Si oui, ils iraient avec RX.

## 5. Défauts de données qui faussent le tableau (database-reviewer)

Chacun a son texte d'écran (panneau « Données à vérifier », `A6_donnees_a_verifier.png`).

| # | Défaut (preuve) | Ce que le tableau affiche |
|---|---|---|
| D1 | **Département vide partout** : 0 / 10 029 | « Département : vide dans les 10 029 fiches. » Pas de graphique m² par département vide. |
| D2 | **Surfaces absentes** : 2 781 locaux existants sans surface (27,7 %), dont tout CHM (1 028) et Warquignies (719) ; bloc N de Jolimont 197 locaux, 0 m² | « 112 541 m² connus sur 7 248 locaux existants (sur 10 029) », jamais « surface du groupe ». m² existants : CHJ 54 660, KEN 20 515, CHN 16 877, CHL 14 977, CHT 5 512. |
| D3 | **Fiches réduites au BU** : CHM et Warquignies, aucun des 17 champs (1 747 locaux) | « BU seul » à côté du site, 0 % |
| D4 | **Services hétérogènes** : 108 services à Jolimont ; Tubize, service « 0 » = 5 512 m², toute la surface de ses locaux existants ; « circulation » (CHN 4 103 m², CHL 2 889, CHJ 2 016) et « zone technique » (CHJ 9 387) employés comme services ; variantes d'écriture à Nivelles (T13 : « Imagerie/radiologie » et « Imagerie/Radio ») | Services tels qu'encodés, non fusionnés ; « 0 » et « NA » comptés comme vides dans le remplissage |
| D5 | **Booléens Extraction, Pulsion** : « faux » indiscernable de « pas encodé » ; Jolimont 10 groupes de pulsion pour 9 cases ; **Kennedy : Extraction cochée sur 892 / 892, aucun groupe** | Hors score ; groupe compté seulement si la case est cochée ; Kennedy « à vérifier » |
| D6 | **Protection incendie sans valeur « sans »** | « 9 960 sans valeur », jamais « non RF » |
| D7 | **Données sur des lignes non existantes** : 606 lignes avec surface (7 082 m² ; CHJ 428, CHN 122, CHL 29, CHT 27), 1 amiante = Oui, 41 degrés RF, 1 ligne sans valeur dans `Existe?` | Note « hors périmètre » sous les risques ; rien d'additionné |
| D8 | **Bouche-trous** : le relevé du 09/12 compte « non vide » ; l'échantillon du 08/12 voyait 394 « NA » sur 1 028 lignes (Nom, Service) | Remplissage calculé sans « NA », « 0 », « - » : les taux de Nom et Service baisseront d'un écart **non mesuré ici** |
| D9 | **Influences externes** : 2 locaux encodés ; le titre « CHJ/N00/001 - AA » n'a pas le bloc (deux locaux de blocs différents auraient le même titre) | Jointure par `Local.Id`, jamais par le titre |
| D10 | **Code** : vide dans ce relevé, alors que l'échantillon du 08/12 voyait « NA » et « CHJ/A/00/001/0 » en field_6 | Hors score ; la colonne lue est à vérifier |
| D11 | **Code de site CHM** : absent de la Liste des sites et des Business Units (relevé du 08/12) ; ses blocs A, P, T sont ceux de **CON, Constantinople (Mons)** | « CHM » tel quel ; le lien vers la coupe attend la correspondance (à confirmer par Anand ; touche l'équipe B) |

Hypothèse à confirmer, non affichée comme un fait : le remplissage uniforme de Kennedy (Titre HAP, hauteur, Projet,
Extraction sur 892 / 892) ressemble à un import en masse.

## 6. Calcul dans l'appli (non testé : pas de Power Apps ici)

**Colonnes à lire** (pour l'équipe C, `ShowColumns`, 25 colonnes) : `ID`, Site, Bloc, `Existe?`, `Nom local`, Service,
`Nom du Département`, `Type de local`, `Type de Sol`, Surface, Périmètre, `Hauteur Sous plafond`, `Nombre de personnes?`,
`Climatisé?`, Extraction, Nom_GE, Pulsion, Nom_GP, `Degré de protection incendie`, `Degré de protection électrique`,
Amiante, `Produit Dangereux?`, `RX?`, `Contrôlé?`, `Surveillé?`. Plus la petite liste `HEL-ISE_Influences_Externes`
(34 lignes) et le nombre de familles du référentiel. Aucun filtre non délégable sur HEL-ISE : les agrégats se font
sur la collection chargée.

App.Formulas (locale FR) :
```
TxtRens(t: Text): Boolean = !IsBlank(Trim(t)) && !(Lower(Trim(t)) in ["na"; "0"; "-"]);
NbRens(n: Number): Boolean = !IsBlank(n) && n > 0;
```

Après le chargement (écran, syntaxe en-US ; `colLocEx` = locaux dont `'Existe?' = "Oui"`) :
```
Set(gNbFam, CountRows(Distinct(colRefInfl, CodeFamille)));
ClearCollect(colInflN, ForAll(Distinct(Filter(colInfl, !IsBlank(InfluenceSelectionnee.Id)), Local.Id) As l,
  {LocalId: l.Value, NbFam: CountRows(Distinct(Filter(colInfl, Local.Id = l.Value && !IsBlank(InfluenceSelectionnee.Id)), CodeInfluence))}));
ClearCollect(colRemp, AddColumns(colLocEx,
  App, 17 + If(Extraction, 1, 0) + If(Pulsion, 1, 0),
  Ren, If(TxtRens('Nom local'), 1, 0) + If(TxtRens(Service), 1, 0) + If(TxtRens('Nom du Département'), 1, 0)
     + If(!IsBlank('Type de local'.Value), 1, 0) + If(!IsBlank('Type de Sol'.Value), 1, 0)
     + If(NbRens(Surface), 1, 0) + If(NbRens(Périmètre), 1, 0) + If(NbRens('Hauteur Sous plafond'), 1, 0)
     + If(!IsBlank('Nombre de personnes?'), 1, 0) + If(!IsBlank('Climatisé?'.Value), 1, 0)
     + If(!IsBlank('Degré de protection électrique'.Value), 1, 0) + If(!IsBlank(Amiante.Value), 1, 0)
     + If(!IsBlank('Produit Dangereux?'.Value), 1, 0) + If(!IsBlank('RX?'.Value), 1, 0)
     + If(!IsBlank('Contrôlé?'.Value), 1, 0) + If(!IsBlank('Surveillé?'.Value), 1, 0)
     + Coalesce(LookUp(colInflN, LocalId = ID).NbFam, 0) / gNbFam
     + If(Extraction && TxtRens(Nom_GE), 1, 0) + If(Pulsion && TxtRens(Nom_GP), 1, 0)))
```
- Site : `Sum(Filter(colRemp, Site = s), Ren) / Sum(Filter(colRemp, Site = s), App)` ; groupe : mêmes sommes sans filtre.
- Champ × site : `CountIf(Filter(colRemp, Site = s), TxtRens(Service))` (17 colonnes × 8 portées).
- Risques : `CountIf(colRemp, Amiante.Value = "Oui")` et couverture `CountIf(colRemp, !IsBlank(Amiante.Value))` ; RF :
  `CountIf(colRemp, !IsBlank('Degré de protection incendie'.Value))` ; par bloc : même chose filtrée sur Bloc.
- Point à vérifier en Studio : la coercition des choix Oui/Non (`.Value`) et la syntaxe `AddColumns` sans guillemets
  (version de Power Fx de l'appli).

## 7. Accessibilité (a11y-architect)

**Plateforme** : Power Apps canevas, PC (DECISIONS G.7). La maquette HTML porte les mêmes noms et rôles que les
propriétés Power Apps visées (`AccessibleLabel`, `Role`, `Live`, `TabIndex`).

**Arbre d'accessibilité, panneau Remplissage** (ce qu'annonce un lecteur d'écran) :
1. Titre de niveau 1 « Tableau de bord des locaux » ; texte « 10 029 locaux existants sur 7 sites, calculé au chargement… ».
2. Onglets « Surfaces », « Remplissage, 18,0 %, sélectionné », « Risques », « Changements ».
3. Boutons à bascule « Par site » (enfoncé) / « Champs × sites » ; « Le calcul » ; « Données à vérifier, 11 ».
4. Région « Par site », titre 2 ; 8 boutons, par exemple « Lobbes, 1 009 locaux existants, 23,1 % des champs
   renseignés, 3 956 sur 17 153 », état enfoncé si choisi.
5. Région de détail, annoncée poliment (`Live.Polite`) : titre 2 « Groupe HELORA » ou du site ; figure « 18,0 % des
   champs applicables sont renseignés : 30 832 sur 171 405 » ; lignes « Nom du local, 8 074 sur 10 029, 80,5 % ».

**Panneau Risques** : même structure ; lignes de sites « Nivelles, 1 436 locaux existants. Amiante = Oui : champ vide
partout… » ; indicateurs « Amiante = Oui, 3 locaux ; Oui 3, Non 32, non renseigné 9 994 ; renseigné 35 sur 10 029 ».

**Focus et clavier** : ordre onglets, présentation, calcul, données à vérifier, liste des sites (haut en bas), puis
détail (croix, contenu). Entrée ou Espace choisit un site ; Échap ferme le détail et **rend le focus à la ligne du
site** ; la croix fait de même. Vérifié par `rendu_a.py` : 20 tabulations jusqu'à Lobbes, Entrée, détail « Lobbes »,
focus resté sur la ligne CHL. Ouvrir « Le calcul » ou « Données à vérifier » met le focus sur le titre du panneau.

**Contrastes mesurés** (WCAG, fond Surface sombre `#15272A`) : Encre 13,10:1 ; Encre2 7,47:1 ; « vide » `#8FA4A7`
5,93:1 (4,80:1 sur la ligne choisie) ; barre `#2BB5AF` 6,15:1 sur le fond et 4,81:1 sur sa piste ; Alerte 7,28:1.
Thème clair : barre `#007A75` (AccentTexte, et non l'Accent `#009E99` qui ne fait que 2,46:1 sur la piste) ; « vide »
5,77:1 ; Encre2 5,83:1 sur la sélection ; Danger 6,54:1. Rampe séquentielle de la vue tableau validée par
`validate_palette.js --ordinal` (sombre et clair : tous les contrôles passent).

**Correspondance WCAG 2.2** : 1.1.1 (icônes `aria-hidden`, sens porté par le texte) ; 1.3.1 (rôles table, ligne,
en-tête de ligne dans la vue tableau) ; **1.4.1** (aucune information par la seule couleur : chaque barre a son nombre,
« vide », « BU seul », « à croiser » sont des mots) ; 1.4.3 et 1.4.11 (mesures ci-dessus) ; 2.1.1 et 2.4.3 (clavier,
ordre) ; 2.4.7 et 2.4.11 (contour de focus 2 px `Focus`) ; 2.5.8 (lignes 46 px, boutons 36 px, croix 36 × 36) ; 4.1.2
(nom, rôle, état enfoncé) ; 4.1.3 (détail en `Live.Polite`). Aucune animation dans ces panneaux.

**ADR-ACC-001 : « non renseigné » s'écrit en mots.** Statut : proposé. Contexte : un risque à 0 et un champ vide se
ressemblent (1.4.1, 3.3.x). Décision : une cellule sans aucune réponse affiche « vide » (italique, `Vide`, 5,93:1), son
`AccessibleLabel` dit « champ vide dans les n locaux » ; un compte n'est affiché qu'avec sa couverture (« 3 sur 35 »).

## 8. Maquettes (1366 × 768, MIHA sombre, palette de `tools/design.py`)

`maquette_A.html` est autonome ; états par paramètres d'URL. Rendus par `rendu_a.py` : 0 erreur de console, 0 texte
coupé ou débordant (contrôle automatique sur chaque état), parcours souris et clavier vérifiés. Chaque PNG a été regardé.

| PNG | État |
|---|---|
| `A1_remplissage_groupe_sombre.png` | Remplissage, groupe : sites à gauche, détail par champ et hors score à droite |
| `A2_remplissage_jolimont_sombre.png` | Clic sur Jolimont : 21,6 % (au plus 21,7 %), groupes « à croiser » |
| `A3_remplissage_kennedy_sombre.png` | Kennedy : Extraction cochée sur les 892, groupe d'extraction 0 / 892 |
| `A4_remplissage_champs_x_sites.png` | Vue tableau champs × sites (jumeau accessible des barres) |
| `A5_remplissage_le_calcul.png` | « Le calcul » : définition et trois façons de compter |
| `A6_donnees_a_verifier.png` | Les 11 défauts et ce que l'écran affiche |
| `A7_risques_groupe_sombre.png` | Risques, groupe : 4 indicateurs avec couverture, hors périmètre |
| `A8_risques_jolimont_par_bloc.png` | Clic sur Jolimont : blocs A, D, PKG, lien vers la coupe |
| `A9_risques_nivelles_vide.png` | Site sans aucune réponse : « vide » et message explicite |
| `A1b_remplissage_groupe_clair.png`, `A7b_risques_groupe_clair.png` | Thème clair |

Le cadre (en-tête, rail, onglets Surfaces / Changements) reprend T18 à titre indicatif : l'écran d'ensemble est celui
de l'équipe B.

## 9. Propositions

| Id | Proposition | Prio | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [A1] | Définition du remplissage du §2 (17 champs + 2 conditionnels, poids égal, sommes de champs) | P1 | Sur les données du 09/12, groupe 18,0 %, CHL 23,1 %, KEN 22,2 %, CHT 22,1 %, CHJ 21,6–21,7 %, CHN 20,8 %, CHM et CHW 0 % (avant exclusion des bouche-trous, qui ne peut que les baisser) | S | Formule Power Fx non testée |
| [A2] | Règles d'affichage des pourcentages | P1 | 4 427 / 4 428 → « 99,9 % » ; 1 / 10 029 → « < 0,1 % » ; 0 → « 0 % » ; fraction visible | S | Aucun |
| [A3] | Panneau Remplissage (sites, détail par champ, hors score) | P1 | Clic sur un site : détail du site ; Échap : retour au groupe, focus sur la ligne | M | Densité à négocier avec B |
| [A4] | Indicateurs de risque avec couverture, « vide » au lieu de 0 | P1 | Nivelles affiche « vide » et la phrase « le tableau ne peut pas dire… », jamais 0 | S | Aucun |
| [A5] | Bouche-trous « NA », « 0 », « - » comptés vides | P1 | Le service « 0 » de Tubize ne compte pas comme renseigné | S | Liste des bouche-trous à compléter |
| [A6] | Panneau « Données à vérifier » | P2 | Les 11 défauts, chacun avec « Le tableau affiche » | S | Textes à tenir à jour |
| [A7] | Vue tableau champs × sites | P2 | Toute valeur des barres lisible en texte | S | Aucun |
| [A8] | Note « hors périmètre » (1 amiante, 41 RF) | P2 | Visible si le chargement lit toutes les lignes, absente sinon | S | Dépend de la voie de C |
| [A9] | Proposer à Anand : valeur « Sans » pour la protection incendie, Extraction et Pulsion en choix Oui/Non | P3 | Rien n'est changé sans son accord (DECISIONS G.6) | M | Modifie des listes |

## 10. Questions pour Anand

1. Poids égal par champ (18,0 %) ou par rubrique (15,1 %) ?
2. Titre HAP hors score (propre à Kennedy) : d'accord ?
3. Lits et Fauteuils hors score tant que le type de local est vide, puis comptés seulement pour certains types ?
4. Kennedy : Extraction cochée sur les 892 locaux, est-ce réel ?
5. Protection incendie : ajouter une valeur « Sans » pour l'intégrer au score ?
6. Contrôlé et Surveillé : zones de radioprotection, à joindre à RX ?
7. CHM dans HEL-ISE et CON dans la Liste des sites : même site ?

## Résumé (10 lignes)

1. Remplissage = champs renseignés ÷ champs applicables, sur les 10 029 locaux Existe = « Oui », poids égal par champ.
2. 17 champs par local (Identité 3, Usage 2, Dimensions 4, Climatisé, Sécurité 6, influences externes ÷ 17), plus 2
   conditionnels (groupes si Extraction ou Pulsion cochée) ; booléens, protection incendie, lits, HAP, structure hors score.
3. Résultat réel : groupe 18,0 % ; CHL 23,1, KEN 22,2, CHT 22,1, CHJ 21,6 (au plus 21,7), CHN 20,8, CHM et CHW 0 %.
4. Aucune fiche complète (Département vide partout) ; 1 747 locaux (CHM, Warquignies) n'ont que le BU.
5. Risques : amiante 3, produits dangereux 1, RX 1, locaux RF 69, tous à Jolimont (blocs A, D, PKG).
6. Chaque risque s'affiche avec sa couverture (amiante : 35 réponses sur 10 029) et « vide » au lieu de 0.
7. Onze défauts listés avec leur texte d'écran, dont surfaces absentes (2 781), services hétérogènes, KEN Extraction 892/892.
8. Nouveau : le code CHM de HEL-ISE n'existe pas dans la Liste des sites ; ses blocs A, P, T sont ceux de CON.
9. Maquette HTML et 11 PNG (sombre et clair), 0 erreur, 0 débordement, focus clavier conservé, contrastes mesurés.
10. Sept questions pour Anand, dont le poids des champs et l'ajout d'une valeur « Sans » à la protection incendie.
