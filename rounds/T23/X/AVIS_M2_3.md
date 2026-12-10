# T23, tour 3 : avis de l'expert métier M2

**Profil** : gestionnaire de patrimoine immobilier hospitalier et planificateur des espaces (space planner), et référent
qualité des données (data steward) du référentiel des locaux. Mon usage du tableau : tenir l'inventaire des surfaces par
site, bloc, étage et service ; préparer des arbitrages d'espace ; mesurer la complétude du référentiel ; savoir qui doit
corriger quoi, et où.

**Lu** : `rounds/T23/CONSIGNE.md` ; T19 : `CONSIGNE.md`, `A/PROPOSITION.md`, `A/CONFRONTATION.md`, `B/PROPOSITION.md`,
`B/CONFRONTATION.md`, `C/PROPOSITION_v2.md` (et `C/PROPOSITION.md` pour l'index de recherche) ; captures regardées :
`v2_B1`, `v2_B2`, `v2_B2c`, `v2_B2d`, `v2_B3`, `v2_B3b`, `v2_B4`, `v2_B5`, `v2_B6`, `v2_B7`, `v2_B8`, `v2_B8b`, `v2_B9e`,
`v2_B10`, `v2_B12`, `v2_B12b`, `v2_A4`, `v2_A5`, `v2_A6c`, `v2_C4`. Données : `rounds/T23/data/bu_par_bloc.txt` (calcul
de nuit du 2026-12-09T23:00:15Z), `rounds/T19/data/locaux_agregats.json` (relevé du 09/12/2026 à 20 h 40) ; pour vérifier
des faits cités : `docs/FLUX_RECALCUL_BU.md`, `docs/T12_journal_sharepoint.md`, `docs/T13_journal_sharepoint.md`,
`rounds/DONNEES_REELLES.md`.

**Chiffres** : tous viennent de ces fichiers. Les différences, sommes et pourcentages que j'ajoute sont calculés sur
`bu_par_bloc.txt` (402 lignes, 114 blocs), sauf mention contraire. Les captures de T19 montrent le relevé du 09/12 à
20 h 40 (10 029 locaux) ; la v3 lira le calcul de nuit (10 419 locaux). Les écarts entre les deux sont la matière de
plusieurs remarques.

---

## Remarques

### 1. « Non renseigné » et « 0 » : une seule règle, calculée depuis les colonnes BU

- **Écran** : tout `Scr_LocauxTB` : bandeau, tableau des sites, liste des blocs, étages, risques.
- **Constat** : le flux écrit **0, jamais vide**, dans les 13 colonnes d'une BU sans local « Oui »
  (`docs/FLUX_RECALCUL_BU.md`). Dans les 402 lignes, `MIHA_M2` = 0 veut donc dire trois choses différentes :
  aucun local (68 blocs, 145 lignes d'étage), des locaux sans aucune surface (CHW, CON, CHJ/N), ou un vrai total. En v2, le
  pied de la liste des blocs de Jolimont dit « Tiret : aucun « Oui » parmi les fiches renseignées (amiante : 35…) »
  (`v2_B2`, `v2_B7`). Or, d'après les BU, l'amiante n'a de réponse que dans les blocs A (2 réponses) et D (32) : dans
  les 16 autres blocs habités de Jolimont, le tiret recouvre « personne n'a répondu ». Les sites vides dépliés affichent « 0 » locaux (`v2_B3`), ce
  qui est un vrai zéro.
- **Pourquoi c'est un problème** : un 0 m² lu comme un fait fausse tout arbitrage d'espace (un bloc de 197 locaux
  paraît vide). Un tiret de risque lu comme « Non » est une fausse assurance. Pour la qualité des données, il faut
  distinguer ce qui est **mesuré à zéro** de ce qui **n'est pas mesuré**.
- **Gravité** : bloquant.
- **Proposition** : une table de vérité unique, codée une fois (couche A), appliquée partout par B.

| Condition sur la ligne agrégée (étage, bloc, site) | Affichage |
|---|---|
| `NbLocaux = 0` | « aucun local existant » ; m², %, risques : « — » (sans objet) |
| `NbLocaux > 0` et `NbSurface = 0` | « surface non renseignée · 0 / n locaux mesurés » (jamais « 0 m² », jamais « aucune surface ») |
| `0 < NbSurface < NbLocaux` | « x m² connus · n / N locaux mesurés » |
| `NbSurface = NbLocaux` | « x m² » |
| `ChampsRenseignes = 0` (avec locaux) | « 0 % · 0 / a » : vrai zéro mesuré, avec « aucun des 19 champs » |
| `AmianteRenseigne = 0` (idem Dangereux, RX) | « non renseigné » (italique) |
| `AmianteOui = 0` et `AmianteRenseigne > 0` | « 0 Oui sur r réponses » |
| `RF = 0` | « aucun degré encodé » (la liste n'a pas de valeur « sans » : jamais « aucun local RF ») |
| `MIHA_CalculeLe` vide | « jamais calculé » |

  Le libellé « aucune surface » de `v2_B1` et `v2_B12` est à remplacer : un gestionnaire le lit « le site n'a pas de
  surface ».

### 2. Les phrases écrites en dur sont devenues fausses en une nuit (Constantinople)

- **Écran** : tableau des sites, détail de Constantinople (`v2_B12`, `v2_B12b`), panneau groupe, « Données à vérifier »
  (`v2_B8b`), « Méthode » (`v2_B8`).
- **Constat** : au relevé du 09/12 à 20 h 40, CON (codé CHM) avait 1 028 locaux (A 61, P 290, T 677) et aucun champ.
  Au calcul de nuit : **1 420 locaux** (A 296, P 356, T 768), **3 168 champs renseignés sur 27 362**, produits
  dangereux et RX renseignés sur 382 locaux, **382 locaux RF**. Les textes de T19 affichent encore « BU seul », « À risque
  : non renseigné », « Amiante et protection incendie : renseignés sur aucun local du site », « Ces quatre champs ne sont
  renseignés qu'à Jolimont », « 2 781 locaux existants sans surface » (au calcul de nuit : 3 171). Entre-temps, le calcul
  de 21 h 08 donnait déjà d'autres valeurs (10 212 locaux, 244 RF : `C/PROPOSITION_v2.md`).
- **Pourquoi c'est un problème** : un référentiel qui bouge (175 locaux CON ajoutés le soir du 09/12, journal T12) rend
  faux tout constat rédigé à la main. Un tableau qui se contredit perd sa crédibilité dès la première réunion
  d'arbitrage.
- **Gravité** : bloquant.
- **Proposition** : chaque phrase de constat est une formule sur les agrégats (`colLoc…`). Exemples : « BU seul »
  devient « aucun des 19 champs » quand `ChampsRenseignes = 0` (aujourd'hui CHW seulement) ; la phrase sur les risques
  liste les sites où `AmianteRenseigne + DangereuxRenseigne + RXRenseigne + RF > 0` (aujourd'hui CHJ et CON). Un fait
  qui ne vient pas des BU (relevé du 09/12, journal) porte sa date. « Données à vérifier » calcule ses nombres.

### 3. Il manque la liste qui permet d'agir : les corrections par site, bloc et étage

- **Écran** : « Données à vérifier » (`v2_B8b`, `v2_A6c`) ; panneau d'un site.
- **Constat** : la v2 décrit 12 défauts en phrases, sans dire **où** corriger ni **combien** par endroit. Les colonnes
  BU par étage le permettent maintenant. Locaux sans surface au calcul de nuit : **3 171 sur 10 419**. Par site : CON
  1 420, CHJ 802, CHW 719, CHN 167, CHT 41, CHL 21, KEN 1. Par bloc, les plus gros : CON/T 768, CON/P 356, CHW/C 317,
  CHW/B 312, CON/A 296, CHJ/N 197. **Ces 6 blocs font 2 246 des 3 171 locaux sans surface (70,8 %)** ; avec CHJ/B 136,
  CHJ/A 85, CHN/B 73 et CHW/D 65, les 10 premiers en font 2 605 (82,2 %).
- **Pourquoi c'est un problème** : pour le référent qualité, un taux ne dit pas par où commencer. Une liste triée par
  volume le dit, et permet de répartir le travail : six chantiers de relevé couvrent 71 % du manque.
- **Gravité** : bloquant (c'est l'usage premier pour mon métier).
- **Proposition** : un onglet « À corriger » dans le panneau de droite, dans la grammaire des écrans Projets (liste à
  gauche, détail à droite). Au groupe, une ligne par site ; sur un site, une ligne par bloc ; sur un bloc, une ligne par
  étage. Colonnes calculées une fois au chargement, sur `colLoc…` (environ 257 lignes d'étage dans des blocs habités) :
  - `SansSurface = MIHA_NbLocaux − MIHA_NbSurface` ;
  - `ChampsManquants = MIHA_ChampsApplicables − MIHA_ChampsRenseignes` ;
  - `AmianteSansReponse = MIHA_NbLocaux − MIHA_AmianteRenseigne` (pour M1).

  Tri par `SansSurface` décroissant. Le clic sur un étage ouvre l'étage existant de MIHA, où l'on corrige. Une colonne
  « à qui » reprend le responsable du site de la Liste des sites (déjà lue pour la carte d'identité, DECISIONS H.9).
  Familles de correction proposées, à valider par Anand : référentiel (BU, codes : administrateur) ; métré (surface :
  BIM, plans) ; identification et usage (nom, service, type de local, département : site et space planner) ; sécurité
  (amiante, produits, RX, RF : conseiller en prévention).

### 4. Warquignies et Constantinople : deux sites sans surface, mais pas le même chantier

- **Écran** : bandeau « Surface renseignée », tableau des sites (`v2_B1`).
- **Constat** : CHW, 719 locaux, **0 champ renseigné sur 13 661** : ni nom, ni service, ni surface (relevé du 09/12 :
  seul le BU est rempli). CON, 1 420 locaux, 0 m² mais 3 168 champs. À eux deux, **2 139 locaux, 20,5 % des locaux
  existants**, sans aucun m². La surface connue du groupe (112 538,6 m²) porte sur **7 248 locaux sur 10 419 (69,6 %)**.
- **Pourquoi c'est un problème** : comparer CHW ou CON aux autres sites en m² n'a pas de sens. Et le plan d'action
  diffère : à CHW, tout l'inventaire est à faire (identification puis métré) ; à CON, le métré seulement, et l'import
  est à vérifier (remarque 11).
- **Gravité** : gênant (la v2 le dit en partie avec n/N).
- **Proposition** : bandeau « 112 539 m² connus · 7 248 / 10 419 locaux mesurés (69,6 %) · 2 sites sans aucune
  surface » ; dans le tableau, la couverture de surface en barre (n/N), car c'est l'indicateur d'inventaire, et le m²
  en texte à côté. Sur CHW : « aucun des 19 champs · inventaire à faire ». **Aucune extrapolation** (m² moyen × locaux) :
  ce serait un chiffre inventé.

### 5. La liste des blocs ne montre ni la couverture de surface ni le remplissage par bloc

- **Écran** : détail d'un site, onglet Blocs (`v2_B2`, `v2_B12`).
- **Constat** : chaque bloc montre locaux, m² en cote, RF et amiante. Pas de n/N, pas de %. À Jolimont, le bloc N a
  **197 locaux, 0 m², 94 champs sur 3 743 (2,5 %)** ; sa cote serait vide, à côté de blocs bien mesurés. Il porte
  24,6 % des 802 locaux sans surface de Jolimont. Remplissage par bloc au calcul de nuit, du plus bas : CHW/A à D 0 %,
  CHJ/N 2,5 %, CHJ/M 5,3 %, CON/T 5,4 %, CON/P 8,8 %, CHJ/Add 11,8 % ; du plus haut : CON/A 30,3 %, CHJ/D 23,2 %.
- **Pourquoi c'est un problème** : sans n/N, un bloc à moitié mesuré paraît petit ; on arbitre sur une surface fausse.
- **Gravité** : gênant.
- **Proposition** : colonnes Bloc | Locaux | Surface (m² et n/N, règle de la remarque 1) | Remplissage (% et r/a) | RF |
  Amiante (Oui sur réponses). Tri alphabétique gardé (ordre de la coupe), avec la mention « n sans surface » en texte
  sur les lignes concernées. Mêmes colonnes au niveau étage (`v2_B2c`), dont les cases « maquette » se remplissent
  maintenant avec les BU.

### 6. Les pseudo-blocs « NA » et « TOUS » : à sortir des comptes, mais à surveiller

- **Écran** : liste des blocs, compte « n blocs » des sites, Total (« 47 blocs », `v2_B1`).
- **Constat** : 26 pseudo-blocs dans les BU, sur 35 lignes d'étage : « NA » dans 23 sites (tous sauf HDN), « TOUS » à CHJ
  (1 ligne), CHL (2), CHN (9). **0 local partout**. Il reste 88 blocs réels, dont 46 avec des locaux (la v2 en
  comptait 47 avec PKG de Jolimont, qui n'a pas de ligne BU).
- **Pourquoi c'est un problème** : comptés comme blocs, ils gonflent la structure et apparaîtraient comme « blocs à
  inventorier ». Mais un local rattaché un jour à une BU « NA » ou « TOUS » serait un local **non localisé** : un défaut
  à corriger, pas un bloc de plus.
- **Gravité** : gênant.
- **Proposition** : exclure `field_3 in ["NA"; "TOUS"]` des listes de blocs et du compte de blocs (Total : « 46 blocs
  avec des locaux »). Dans « À corriger », une ligne « locaux non localisés (BU NA ou TOUS) » qui n'apparaît que si leur
  `MIHA_NbLocaux > 0` (aujourd'hui 0).

### 7. Blocs réels sans aucun local dans des sites habités : à inventorier ou hors périmètre ?

- **Écran** : onglet Blocs d'un site.
- **Constat** : 17 blocs réels, 37 lignes d'étage, sans aucun local dans des sites qui en ont : Kennedy F (6 lignes),
  G (5), H (6), L (2), P, Q, R (1 chacun), U (2), soit **24 lignes d'étage à Kennedy** ; Jolimont EG (2), P, S, V (3), ZL ;
  Lobbes ADL (2), PKG ; Nivelles PKG ; Tubize E. Par ailleurs, Jolimont a un local existant au parking
  (« Compacteur 1 », BU « CHJ/PKG/S-2 ») mais pas de bloc PKG dans les BU, alors que CHL/PKG et CHN/PKG y sont.
- **Pourquoi c'est un problème** : un bloc de six niveaux sans local est un trou d'inventaire, ou un bâtiment sorti du
  patrimoine. La v2 filtre `N > 0` (`C/PROPOSITION_v2.md` §6.3) : ces blocs disparaissent, et le trou avec eux.
- **Gravité** : gênant.
- **Proposition** : sous la liste des blocs, une ligne repliée « 8 blocs des Business Units sans local encodé : F, G, H,
  L, P, Q, R, U » (Kennedy), dépliable. Question à Anand, bloc par bloc : à inventorier ou hors périmètre. Créer la BU
  « CHJ/PKG/S-2 » (accord d'Anand), comme pour Lobbes et Nivelles.

### 8. Les 2 locaux sans BU disparaissent sans bruit, avec des réponses de risque

- **Écran** : bandeau « Locaux existants », Total, « Données à vérifier ».
- **Constat** : HEL-ISE compte 10 421 locaux « Oui », les BU 10 419. Les 2 autres : Id 59004 « TEST » (BU « 29 ») et
  Id 59006 « Compacteur 1 » (BU « CHJ/PKG/S-2 »). Entre le relevé du 09/12 et les BU, Jolimont perd exactement 2
  locaux (4 428 → 4 426), 2 RF (69 → 67), 2 réponses produits dangereux (3 → 1), 2 réponses RX (3 → 1) et 1 réponse
  amiante (35 → 34). Ce sont probablement ces 2 locaux : à vérifier.
- **Pourquoi c'est un problème** : un local hors BU sort de l'inventaire, de la surface et des risques sans que
  personne le voie. « TEST » est soit à supprimer, soit à corriger ; « Compacteur 1 » est un vrai local.
- **Gravité** : gênant.
- **Proposition** : le flux connaît ce nombre (son contrôle « répartis + sans BU = Oui »). Qu'il l'écrive dans la liste
  existante « MIHA - Paramètres » (clé `Locaux.SansBU`, avec les Id), accord d'Anand. Le bandeau dit « 10 419 rangés ·
  2 sans BU » et « À corriger » les liste en famille « référentiel ». Tant que la clé n'existe pas : « locaux sans BU :
  non suivis par le tableau », jamais rien.

### 9. Taux de remplissage : la règle affichée n'est pas la règle calculée, et 100 % est hors d'atteinte

- **Écran** : « La règle » (`v2_A5`), « Méthode » (`v2_B8`), colonne Remplissage.
- **Constat** :
  - `v2_A5` dit « Personnes, lits, fauteuils : 0 compte ». Le flux les compte **seulement s'ils sont > 0**, parce que
    les locaux CON importés ont 0 par défaut (journal T12). Conséquence : un bureau parfaitement décrit, sans lit ni
    fauteuil, plafonne à **17/19 = 89,5 %** ; un local technique sans occupant à **16/19 = 84,2 %**.
  - `v2_B8` dit « NA, 0, - comptent vides (maquette : pas encore retirés) ». Le flux les retire. Effet réel, même
    dénominateur : Tubize passe de 19,8 % (1 941 / 9 823, maquette v2) à **14,6 % (1 437 / 9 823)**. L'écart de 504
    champs vient pour l'essentiel du service « 0 » de Tubize (5 512 m², toute la surface du site). Jolimont passe de
    19,4 % à **17,6 % (14 780 / 84 113)**, écart non détaillé dans nos fichiers.
  - Au calcul de nuit : KEN 20,9 %, CHL 20,6 %, CHN 18,6 %, CHJ 17,6 %, CHT 14,6 %, CON 11,6 %, CHW 0 % ; groupe
    16,1 % (32 138 / 199 254).
- **Pourquoi c'est un problème** : un indicateur de complétude qui ne peut pas atteindre 100 % décourage ceux qui
  corrigent, et une méthode qui ne dit pas ce qui est calculé ne se défend pas.
- **Gravité** : gênant.
- **Proposition** : « Méthode » reprend mot pour mot la règle de `docs/FLUX_RECALCUL_BU.md` (une seule source). Elle
  dit le plafond : « sans lit ni fauteuil : 89,5 % au plus ». À côté du %, le reste à faire en nombre : « 167 116 champs
  à renseigner » au groupe (CHJ 69 333, CON 24 194, CHN 22 207, CHL 15 218, KEN 14 117, CHW 13 661, CHT 8 386).
  Question à Anand : vider les 0 posés par l'import, puis compter 0 comme une réponse (règle A v2).

### 10. Le détail champ par champ disparaît avec les BU : en garder ce qui est calculable

- **Écran** : onglet Remplissage d'un site (`v2_B5`), vue « Champs × sites » (`v2_A4`).
- **Constat** : les BU ne donnent que deux totaux (`ChampsRenseignes`, `ChampsApplicables`), pas le détail par
  champ. La vue `v2_A4` montrait par exemple « Service, Tubize 95,7 % », alors que toute la surface du
  site est rangée sous le service « 0 ». Quatre champs
  restent connus un par un, par étage : surface (`NbSurface`), amiante, produits dangereux, RX (`…Renseigne`).
- **Pourquoi c'est un problème** : « quel champ compléter » compte plus que le %. Garder une vue du 09/12 serait
  afficher des chiffres faux.
- **Gravité** : gênant.
- **Proposition** : sur chaque site, 4 lignes exactes + 1 ligne « autres champs » =
  `(ChampsRenseignes − NbSurface − AmianteRenseigne − DangereuxRenseigne − RXRenseigne) / (ChampsApplicables − 4 ×
  NbLocaux)`. Au calcul de nuit, par exemple : CON surface 0 / 1 420, amiante 0, produits dangereux 382, RX 382,
  autres 11,1 % ; CHJ surface 3 624 / 4 426, amiante 34, produits dangereux 1, RX 1, autres 16,7 % ; KEN surface
  891 / 892, autres 19,8 %. Retirer `v2_A4` et le détail de `v2_B5` tant que la colonne `MIHA_Champs` proposée par C
  n'existe pas (accord d'Anand).

### 11. Des valeurs posées en masse gonflent la complétude : les signaler

- **Écran** : « Données à vérifier », Remplissage, Risques.
- **Constat** : à Constantinople, trois champs distincts ont exactement les mêmes comptes par bloc : RF, produits
  dangereux renseignés et RX renseignés valent A 234, P 66, T 82. Et `ChampsApplicables − 19 × NbLocaux` donne aussi
  234 / 66 / 82, soit autant de cases Extraction ou Pulsion cochées. Il y a 0 « Oui », 0 réponse amiante, 0 m².
  Résultat : **CON/A est le bloc le mieux rempli du groupe (30,3 %) sans un seul m²**. Même motif à Kennedy : 17 840 =
  20 × 892 (Extraction cochée sur les 892 locaux, déjà noté en T19, défaut D5).
- **Pourquoi c'est un problème** : si ce sont des valeurs par défaut d'import, la couverture des produits dangereux
  (383 réponses au groupe, dont 382 à CON) et le remplissage de CON mesurent l'import, pas le terrain.
- **Gravité** : gênant.
- **Proposition** : un contrôle calculé dans « Données à vérifier » : par bloc, `DangereuxRenseigne = RXRenseigne = RF
  > 0` ou `ChampsApplicables = 20 × NbLocaux` → « motif uniforme, possible valeur par défaut d'import : à confirmer ».
  À confirmer auprès de l'auteur de l'import (175 locaux CON ajoutés le 09/12 au soir, journal T12). Le tableau ne
  retire rien de lui-même.

### 12. Surface par service : l'index de recherche ne se rapproche pas des surfaces des BU

- **Écran** : onglet « Surface par service » (`v2_B4`).
- **Constat** : la consigne prend les services dans « MIHA - Index de recherche » (6 051 lignes). D'après le journal
  T13 et l'analyse de C (T19), il a été calculé le 09/12 entre 6 h 40 et 7 h 05 sur **53 943 lignes, sans filtre
  Existe** : les lignes « Non » y sont. Au relevé du 09/12, 606 lignes non existantes portaient 7 082 m². Ses `N`
  comptent des lignes, pas des locaux existants. Les lignes de Constantinople, alors codées CHM et hors des 402 BU, n'y
  étaient pas. Depuis, il n'est tenu à jour que par les écritures de MIHA.
- **Pourquoi c'est un problème** : sur un même écran, les m² par service ne s'additionneraient pas aux m² du site ou de
  l'étage. Deux vérités en réunion d'arbitrage, c'est la fin de la confiance. Constantinople n'aurait aucun service.
- **Gravité** : bloquant pour le panneau services.
- **Proposition** :
  - (a) rapprochement par étage, calculé une fois : `Σ M2 de l'index (Nature = Service)` comparé à `MIHA_M2` de la même
    BU. L'onglet affiche l'écart du site (« services : x m², surfaces des BU : y m², écart z m² ») et la date de l'index ;
  - (b) ne jamais afficher le `N` de l'index comme un nombre de locaux ;
  - (c) demander que le flux de nuit, qui lit déjà toute la liste, réécrive les lignes « Service » de l'index sur les
    seuls locaux « Oui » (accord d'Anand). L'écart tombe alors à 0, et CON y entre.

### 13. Libellés de services : ce ne sont pas encore des services au sens de l'espace

- **Écran** : onglet « Surface par service ».
- **Constat** : premier « service » de Jolimont : « zone technique » 9 387 m² ; « circulation » à CHN (4 103 m²), CHL
  (2 889) et CHJ (2 016) ; « Vide ventilé » à CHN ; Tubize : un seul libellé « 0 » pour 5 512 m² ; variantes
  « Imagerie/radiologie » et « Imagerie/Radio » à Nivelles ; « Nom du Département » vide partout. Le type de local, qui
  distinguerait circulation, technique et locaux de service, n'était renseigné que sur 37 locaux au relevé du 09/12.
- **Pourquoi c'est un problème** : un arbitrage d'espace porte sur les surfaces occupées par un service. Circulations et
  locaux techniques n'appartiennent à personne. Les mélanger fausse les ratios.
- **Gravité** : gênant.
- **Proposition** : garder les libellés tels qu'encodés (pas de fusion automatique), mais ajouter pour le référent un
  « dictionnaire des libellés » par site : libellé, nombre d'étages où il apparaît, m² (index rapproché, remarque 12),
  et un repère sur les bouche-trous (« 0 », « NA », « - »). C'est la liste de normalisation à faire valider. Garder le
  message « Par département : non calculable » (`v2_B4`) : c'est juste.

### 14. « Tout le groupe » : le tableau couvre 24 sites, la Liste des sites en compte 103 actifs

- **Écran** : titre, Total HELORA (« 24 sites »), tuile de `Scr_Pole` (`v2_B10`).
- **Constat** : l'écran du choix du pôle (`v2_B10`) compte 8 + 11 + 6 + 3 + 3 + 16 + 55 + 1 = **103 sites**. Les BU
  n'en structurent que 24, tous des pôles 1 à 5 : **aucune BU pour le Pôle Dispensaire (16) ni pour le Pôle Prélèvements
  - Laboratoire (55)**. Et MAU a des BU mais n'est pas dans la Liste des sites (`DONNEES_REELLES.md`).
- **Pourquoi c'est un problème** : pour la direction, « Total HELORA » se lit comme le patrimoine du groupe. Le
  patrimoine non structuré est invisible, alors qu'il pèse dans les arbitrages (sites loués, centres de prélèvement).
- **Gravité** : gênant (le correctif est un libellé et un compte).
- **Proposition** : sous-titre « 24 sites structurés dans les Business Units, sur 103 sites actifs de la Liste des
  sites », calculé depuis `colSites` et `colBU`, déjà en mémoire. Une ligne repliée « sites sans structure BU », par
  pôle. Dans « À corriger », famille référentiel : MAU absent de la Liste des sites.

### 15. Fraîcheur et changements : dire de quand datent les chiffres, et ce qui a changé depuis

- **Écran** : sous-titre (« calculé le 09/12/2026 à 20:40 », `v2_B1`), bandeau « Changements », onglet Changements
  (`v2_B6`).
- **Constat** : `MIHA_CalculeLe` = 2026-12-09T23:00:15Z sur les 402 lignes, soit **le 10/12/2026 à 00:00 à
  Bruxelles**. La v2 affiche l'heure du relevé de T19. Le journal MIHA comptait 0 ligne après le nettoyage du 09/12.
  Les demandes Heloise (24) portent « le site CHJ ou aucun site ».
- **Pourquoi c'est un problème** : le référent doit savoir si une correction faite ce matin est déjà dans les totaux.
  Une demande sans site ne se range nulle part et sort des comptes par site.
- **Gravité** : gênant.
- **Proposition** :
  - « Totaux de la nuit du 10/12/2026 à 00:00 », en heure locale ; si `Min ≠ Max` de `MIHA_CalculeLe`, « n étages d'un
    calcul plus ancien » ; si la date a plus d'une nuit, « le calcul de nuit n'a pas tourné » ;
  - dans Changements, « modifié depuis le calcul : pas encore compté » = lignes du journal dont `Créé > MIHA_CalculeLe`,
    par site, bloc et champ. On y voit avancer la campagne de corrections (par exemple, les surfaces saisies) ;
  - Heloise : « n demandes sans site, non rangées », au lieu de les perdre.

### 16. Arrondis : le total ne fait pas la somme des lignes affichées

- **Écran** : tableau des sites, Total.
- **Constat** : m² par site au calcul de nuit : 54 660,6 ; 20 514,6 ; 16 875,9 ; 14 975,6 ; 5 511,9. Arrondis, ils
  font 112 540 ; le total arrondi fait 112 539 (112 538,6).
- **Pourquoi c'est un problème** : le premier lecteur qui additionne trouve 1 m² d'écart et doute du reste.
- **Gravité** : confort.
- **Proposition** : sommer les valeurs brutes, arrondir à l'affichage seulement, et le dire dans « Méthode » (« totaux
  arrondis après addition, écart possible de 1 m² »).

### 17. Étages : ordre du bâtiment, niveaux intermédiaires, étages sans local

- **Écran** : étages d'un bloc (`v2_B2c`, `v2_B12b`).
- **Constat** : `field_4` (Etage) est du texte. Les niveaux vont de S-3 à N08, et Jolimont a des niveaux
  intermédiaires au bloc N (N01b, N02b, `DONNEES_REELLES.md`). La v2 montre des cases vides « maquette ».
- **Pourquoi c'est un problème** : l'inventaire par étage se lit dans l'ordre vertical du bâtiment. Un tri
  alphabétique mélange sous-sols et étages ; un étage sans local ne doit pas afficher « 0 m² ».
- **Gravité** : confort.
- **Proposition** : une clé de tri numérique calculée une fois (S-n négatif, N00 = 0, suffixe « b » juste après son
  niveau), du plus haut au plus bas comme la coupe ; étages sans local : « aucun local existant » (remarque 1).

### 18. Atouts de la v2 à garder

- **Écran** : ensemble.
- **Constat et intérêt pour mon métier** :
  - n/N sous chaque m² et fraction sous chaque % (`v2_B1`) ;
  - « Département vide partout : surface par site, bloc et service, pas par département » (`v2_B1`, `v2_B4`) ;
  - sites sans local en « sans objet », jamais 0 % (`v2_B3`, `v2_B3b`) ;
  - risques donnés avec leur couverture (« réponse sur 35 des 10 029 ») ;
  - parcours groupe → site → bloc → étage → étage de MIHA, dans le style Projets. Les BU donnent maintenant le bloc
    du local « Produits dangereux = Oui » et du local « RX = Oui » (CHJ/A), que la v2 ne connaissait pas.
- **Gravité** : atout.
- **Proposition** : garder ces cinq points tels quels dans la v3, avec les valeurs du calcul de nuit.

---

## Résumé (10 lignes)

1. Les BU écrivent 0 partout où il n'y a rien : la v3 doit dériver « non renseigné », « sans objet » et « vrai zéro » d'une seule table de vérité.
2. Les phrases de T19 sont déjà fausses (CON : 1 420 locaux, 3 168 champs, 382 RF) : tout constat doit être calculé ou daté.
3. Il manque une liste de corrections triée : 6 blocs portent 71 % des 3 171 locaux sans surface (CON/T, CON/P, CHW/C, CHW/B, CON/A, CHJ/N).
4. CHW (inventaire entier à faire) et CON (métré à faire, import à vérifier) : 2 139 locaux, 20,5 % du parc, sans aucun m².
5. Pseudo-blocs NA et TOUS (26 blocs, 0 local) hors des comptes ; 17 blocs réels sans local (dont 8 à Kennedy) à montrer, pas à cacher.
6. 2 locaux sans BU (TEST, Compacteur 1) sortent des totaux avec 2 RF : le flux doit publier ce compte.
7. Remplissage : la méthode affichée doit être celle du flux (> 0, bouche-trous exclus) ; plafond de 89,5 % sans lit ni fauteuil.
8. Le détail par champ n'existe plus : garder les 4 champs connus par étage et une ligne « autres ».
9. Index de recherche non filtré sur Existe et sans CON : m² par service à rapprocher des BU, ou à recalculer par le flux.
10. Périmètre : 24 sites structurés sur 103 actifs ; fraîcheur en heure locale (10/12 à 00:00) et changements depuis le calcul.

## Mes 5 priorités

1. **Vide n'est pas 0** (remarques 1 et 2) : une table de vérité codée une fois, appliquée à toutes les cases. Aucune
   phrase de constat écrite en dur : chacune est calculée sur les BU, ou datée.
2. **La liste « À corriger »** (remarques 3, 4 et 5) : par site, bloc et étage, triée par locaux sans surface, avec les
   champs manquants, le clic vers l'étage de MIHA et le responsable du site. CHW, CON et CHJ/N en tête.
3. **Des m² par service qui tombent juste** (remarques 12 et 13) : ne pas afficher l'index tant qu'il n'est pas
   rapproché des BU par étage, et demander au flux de le recalculer sur les seuls locaux existants.
4. **Une méthode identique au calcul** (remarques 9, 10 et 11) : règle du flux mot pour mot, plafond dit, reste à
   faire en nombre, motifs d'import signalés comme « à confirmer ».
5. **Le périmètre du référentiel dit honnêtement** (remarques 6, 7, 8 et 14) : 24 sites sur 103, pseudo-blocs exclus,
   blocs sans local visibles, 2 locaux sans BU comptés. Les décisions de référentiel (CHJ/PKG/S-2, « TEST », blocs de
   Kennedy, MAU) reviennent à Anand.
