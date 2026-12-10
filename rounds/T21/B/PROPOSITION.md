# T21, table B, tour 2 — Planning, Atlas, File de travail, version 2

10 décembre 2026, nuit. Livré dans `rounds/T21/B/` :
- `t21_b.py` version 2 (module : `Scr_ProjPlanning`, `Scr_ProjAtlas`, `Scr_ProjFile`) ;
- `essai_b.py` version 2 (essai avec la **vraie** couche A, plus aucun bouchon : `bouchon_a.py` est retiré du dossier) ;
- `REVUE_DE_A.md` (revue croisée du code de A, avec un suivi sur la version 2 de A) ;
- 17 maquettes `v2_*.png`, rendues depuis le YAML généré et toutes regardées ;
- ce document.

Les PNG `t21b_*.png` du tour 1 restent dans le dossier pour comparaison. Rien n'est collé dans Studio, rien n'est écrit dans
SharePoint, rien n'est publié.

`python3 -B rounds/T21/B/essai_b.py --rendu`, avec `rounds/T21/A/t21_a.py` de 01 h 02 (dernière version de A au moment du rendu), donne **Résultat : OK** :
- v9 régénéré à l'identique : 16 écrans, App.Formulas en et fr ;
- A puis B appliqués : 20 écrans, 2 537 noms de contrôles uniques ;
- 112 vérifications de simulation sur les données réelles ;
- 17 PNG, aucun texte qui déborde (estimation `LargeurTexte`).

L'essai charge le même module A que `t21_b.py` (une seule lecture) et affiche sa date de modification.

## 1. Arbitrage appliqué (décisions qui touchent B)

| Décision | Ce que fait B en version 2 | Où (t21_b.py) |
|---|---|---|
| 1. File visible par tous | « File de travail » est dans la barre pour tous (barre de A). La file n'écrit rien. Sans droit d'écriture, le pied dit « · lecture seule ». Testé avec `droit=False` : barre complète et file lisible. | `barre_vues`, `scr_file` |
| 2. Une barre, une table des hôpitaux, les fonctions de A | `barre_vues` de A importée, celle de B retirée. `lue_relire` de A aussi (« Liste lue le … · Relire », même endroit sur les 4 écrans). Noms, ordre, villes et bassins : `ProjSites` et `ProjTableau` de A. B garde seulement `AtlPositions` (Site, x, y, côté de l'étiquette ; clé = code). B emploie 24 fonctions de A au lieu de recalculer (liste au §3). | `barre_vues`, `perimetre`, `_atlas` |
| 3. Mots et formats uniques | « non renseigné » partout : `ProjMontant`, `ProjDate`, « FM non renseigné », « jamais suivi » ; « vide » n'apparaît plus (testé). Libellés Budget TVAC, Estimation revue, Engagé, Facturé. Montants : `ProjMontant` dans la file, `ProjCourt` dans la liste de l'atlas (comme les listes du pilotage, D7), `ProjEurSigne` pour les écarts. B n'affiche aucune somme, donc aucun arrondi de total. | `COUV`, `scr_file`, `scr_atlas` |
| 4. Ordre du cycle | Toutes les listes suivent `ProjOrdre` de A : phase du cycle, puis budget décroissant, puis n°. Cela vaut pour l'atlas, la vue « Sans dates » et les onglets de la file sans point d'attention. Le rang dans `ProjOrdre` est gardé (`I`) : un regroupement par hôpital ne le perd pas. Les onglets de phase vont dans l'ordre du cycle. | `_sans_dates`, `scr_atlas`, `scr_file` |
| 5. HEL · hors bassin | Le libellé vient de `ProjSites` de A (« HEL · hors bassin »). « Groupe HELORA » n'apparaît plus dans B (testé sur le planning et l'atlas). Atlas : « HEL · hors bassin, hors carte : 1 ». Liste des hôpitaux : HEL sans retrait. | `PlaSite`, `hors_carte` |
| 6. Aucun seuil en dur ; « non calculé », jamais 0 | B n'a aucun seuil. Point d'attention posé au pilotage mais illisible : puce « A · non calculé » (Danger). Les comptes de phase, de bassin et d'hôpital affichent « n.c. ». Le planning, l'atlas et la file montrent « Point d'attention A non calculé » et aucune liste, jamais « 0 projet » (testé). Onglet A ou C de la file non calculable : « n.c. » et aucune liste. | `REGLE_NC`, `nc()`, `ONG_NC` |
| 8. Point d'attention ouvert | **Atlas** : la colonne de droite prend le montant de la règle (`ProjAmpleur`) : « Engagé − budget », « Estimation − budget », « Montant en cause » ; D : « aucun montant ». Le budget s'écrit dessous et le motif est en info-bulle (`ProjRegleMotif`). Tri par ampleur (`ProjOrdreRegle`). **File**, onglets A et C : même tri. Note : « engagé − budget : +90 502 € », motif de C de A. | `R_MONTANT`, `items` de l'atlas et de la file |
| 10. Date du suivi | Sous-titre des trois écrans : portée, puis `ProjFraicheur(t)` de A, calculé sur les projets affichés. Exemple : « suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 · aucune mise à jour dans MIHA ». D'où vient la date : info-bulle `ProjFraicheurAide()`. | `haut`, `SUIVI` |
| 11. Export seulement au pilotage | Aucun bouton d'export dans les vues de B. | `barre_vues` |
| 12. Vue projet ouverte depuis B | B passe `locRetour` : "planning", "atlas" ou "file". A en tire le titre, le fil et la vue active. | `nav_projet` |
| 15. Limite 2000 | Côté A (`ProjLimiteLignes = 2000`). B ne lit aucune liste lui-même. | — |

Les décisions 7, 9, 13 et 14 concernent seulement A.

## 2. Remarques des experts : ce que B a fait

Bloquante : **D9**, faite. Les « 5 à traiter en premier » qui touchent B :
- Direction : D9 et D7 ;
- Finance : F3 et F4 (part de B), F5 (B affiche la phrase de A).

| Remarque | Fait ? | Ce qui a été fait, ou pourquoi non |
|---|---|---|
| D5 « Groupe HELORA » | oui | `ProjSites` de A : « HEL · hors bassin » partout dans B. |
| D6 sens des phases | remplacée | L'arbitrage 4 tranche pour l'ordre du cycle : `ProjOrdre` de A partout. |
| D7 un montant, un mot, un format | oui | « non renseigné » partout. Atlas en `ProjCourt` (« 1,36 M€ », comme le pilotage), avec le montant exact en euros en info-bulle et dans le libellé accessible (F13). File en euros entiers (`ProjMontant`). |
| D8 noms de la file | oui, sauf un mot | Onglets « A · Engagé > budget » et « C · Donnée à vérifier » (lettres et titres du pilotage). Définitions calculées (`ProjRegleTexte`). Écarts : « … 12 écarts, des plus fortes hausses aux plus fortes baisses. Le point B en retient 10 (estimation revue > budget + 10 %, seuil réglable). » `locFilOnglet` est accepté à l'entrée (testé : `{locFilOnglet: "ecart"}` ouvre les écarts ; une clé inconnue revient à « Budget à encoder »). **Non fait** : le libellé « Écarts estimation − budget ». La barre fait déjà 1 337 px sur 1 348, et la définition dit « Estimation revue et budget ». |
| D9 qui voit la file | oui | Visible par tous (arbitrage 1). |
| D10 haut commun | oui | Barre de A (732, 68), « Liste lue le … · Relire » de A (1100, 102), Paramètres (1314, 68), sous-titre (72, 102). Fil : « Projets ⊢ Planning ⊢ Kennedy » (la portée est le dernier élément ; un clic sur « Planning » retire le filtre d'hôpital). Pas d'export (arbitrage 11). |
| D11 date du suivi | oui | `ProjFraicheur` dans les trois sous-titres, planning compris (arbitrage 10). |
| D14 onglet d'arrivée | oui | Atlas et file ouvrent la vue projet sur « Dates et suivi », comme le planning. |
| D16 liste des hôpitaux | oui | Ordre et retraits de `ProjTableau` : Bassin Est et ses 4 hôpitaux en retrait, Bassin Ouest et ses 4, HEL sans retrait (`v2_6`, testé). |
| D17 bandeau | oui | « Fin dépassée » suivie de « à vérifier ». « Clôturés depuis peu 0 » avec « 53 clôturés, 1 daté ». Au-delà de T2 2027, une case « Fin après le 30/06/27 » (2 projets) et un groupe « Fin après le 30/06/2027 ». La limite est calculée : fin du trimestre d'aujourd'hui + 6 mois (`PlaEchGroupe`). |
| D18 mur de « non renseigné » | oui | Si les quatre montants sont vides : une seule mention en italique, « aucun des quatre montants renseigné » (`v2_13`). |
| D19 note des écarts | oui | Note sous Budget et Estimation, en euros seulement : « écart +2 925 300 € ». Plus de pourcentage dans la liste. |
| D20 atlas | oui | Rien d'ajouté. CON décalé de (262, 320) à (268, 326) : KEN et CON ne se recouvrent plus. Jauges de couverture gardées. |
| D21 mots | oui | « non dessinés » sous « Sans dates » ; « Liste lue le » (A). |
| F3 Budget à encoder | oui | D'abord les projets qui ont une estimation revue, de la plus forte à la plus faible. Définition : « Budget TVAC non renseigné : 62 projets, dont 11 avec une estimation revue, en tête … ». |
| F4 montant de la règle | oui | Voir l'arbitrage 8. Lettres et textes de A (`ProjRegleTitre`, `ProjRegleTexte`). |
| F6 jamais « 0 » | oui | Voir l'arbitrage 6. Testé avec `Projets.SeuilEngage` = « 10 % » et « dix », et avec `Projets.SeuilEstimation` vide. |
| F10 file pour tous | oui | Arbitrage 1. |
| F12 contrôles de données | en partie | **Fait** : note « suivi au 07/12/2026 sans aucun montant repris » (000110, 000251 ; testé). **Non fait** : l'onglet « N° FM partagé ». Il n'y a plus de place dans la barre, et la règle (avec « 00-0000000 ») est à valider par Anand. `ProjFmProvisoire` est à A (R9 de la revue). |
| F13 formats | oui | Euros entiers dans la file ; même signe « − » (`ProjEur`) ; « montants TVAC » dans le sous-titre de la file ; montant exact en info-bulle dans l'atlas ; aucun pourcentage dans les listes de B. |
| F15 hiérarchie des bassins | oui | Comme D16. |

## 3. Contrat avec A (version 2)

**Lus** :
- dans `colProj`, 13 champs : Num, FM, Intitule, Phase, Site, Bassin, Budget, Estim, Engage, Facture, Debut, Fin, SuiviAu ;
- `gProj.Site`, `Bassin`, `Phase` et `Regle` ;
- `gProjEtat`, `gProjDroit`, `gProjParamErreur` (et `gProjLu`, par `lue_relire`) ;
- dans `colParam`, deux réglages du planning (`Projets.ClotureRecenteMois`, `Projets.PlanningHorizonMois`).

**Fonctions de A employées (24)** :
- phases et sites : `ProjEnCours`, `ProjSiteNom`, `ProjSiteSous`, `ProjBassin`, `ProjCransSvg`, `ProjCransTexte` ;
- règles : `ProjRegle`, `ProjRegleOk`, `ProjRegleTitre`, `ProjRegleTexte`, `ProjRegleMotif`, `ProjAmpleur` ;
- ordre : `ProjOrdre`, `ProjOrdreRegle` ;
- montants et dates : `ProjMontant`, `ProjEurSigne`, `ProjCourt`, `ProjCouv`, `ProjDate`, `ProjFinDepassee`, `ProjFmProvisoire` ;
- fraîcheur : `ProjFraicheur`, `ProjFraicheurAide` ;
- lecture : `ProjetsCharger` (par `LIRE`, `LIRE_SI` et le lien « Relire »).

En Python, `barre_vues`, `lue_relire` et `SITES` de A (ce dernier pour trouver le code hors carte).

**Ce que B définit (28 noms)** :
- `Pla*` : échéance, horizon, SVG du planning, `PlaSite` (« hôpital non renseigné » si le site est vide, sinon `ProjSiteNom`) ;
- `Atl*` : positions et fond de carte, couche vivante ;
- `FilOnglets` : clés, libellés et aides fixes de la file.

**Garde-fous** :
- `formules()` refuse de générer si une fonction ou une table du contrat manque, ou si les codes de `ProjSites` ne sont plus les
  8 positions de la carte plus une entité hors carte. Aucun repli muet.
- L'essai vérifie que toute fonction `Proj…` appelée par B est au contrat.

**Navigation** :
- un projet s'ouvre par `Navigate(Scr_Projets, ScreenTransition.None, {locProjet: ThisItem.Num, locOnglet: "dates", locRetour: …})` ;
- « Projets » du fil et du rail ouvre le pilotage sans projet (`{locProjet: "", …}`) ;
- la barre de A navigue sans contexte. Elle compte sur `Scr_Projets.OnHidden` de A, qui vide `locProjet` et `locRetour`. L'essai vérifie
  ce `OnHidden` à chaque passage.

**Écrits** : seulement `gProj` (filtres) et les variables de contexte de B. Aucune source, aucune collection (contrôle 5 de l'essai).

## 4. Géométrie (1366 × 768) et textes

### Commun aux trois écrans
| Zone | x, y, w, h | Contenu |
|---|---|---|
| En-tête, rail | 0,0,1366,56 ; 0,56,56,712 | Fil « Projets ⊢ Planning ⊢ Tous les hôpitaux » (dernier élément : `PERIM_LIB`). « Projets » mène au pilotage sans projet. |
| Titre | 72,62,640,36 | 21 pt semi-gras, titre de niveau 1 |
| Barre des vues | 732,68,330,36 | `barre_vues` de A |
| Paramètres | 1314,68,36,36 | icône réglages |
| Sous-titre | 72,102,1022,20 | portée « Kennedy : », compte, puis `ProjFraicheur` ; info-bulle `ProjFraicheurAide` |
| Lecture | 1100,102,250,20 | `lue_relire` de A |
| Filtres (`YR` = 122) | 72..784 ; 798 ; 858,122,200,30 ; puce 1068,124,282,26 | Onglets de phase (ordre du cycle, comptes ou « n.c. »). « Hôpital » et la liste `ProjTableau` (858, 154, 262, 12 × 30). Puce « B · Estimation revue au-delà du budget » ou « A · non calculé », avec croix. |

### Scr_ProjPlanning
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Sous-titre | 72,102 | « 37 projets datés sur 119 en cours · suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 · aucune mise à jour dans MIHA » |
| Bandeau | 72,156,1278,56 | « Fin dépassée 3 à vérifier » · « Fin d'ici au 31/12 7 » · « Fin en T1 2027 12 » · « Fin en T2 2027 8 » · « Fin après le 30/06/27 2 » · « Fin non renseignée 5 » · « Sans dates 82 non dessinés » · « Clôturés depuis peu 0 53 clôturés, 1 daté » (« réglage illisible » ou « paramètres non lus » : « n.c. »). Bandeau masqué si le point d'attention posé n'est pas calculable. |
| Outils | 88,228 | « Regrouper par » Échéance / Hôpital ; horizon : « calé sur les dates affichées », « les 18 derniers mois (Paramètres) », « réglage illisible … », « Paramètres non lus : horizon calé sur les dates » |
| Lignes | 72,284,1278,400 ; ligne 36 | Groupes : « Fin du projet dépassée, projet toujours en cours » + « 3 projets · date à vérifier, ce n'est pas forcément un retard » ; … ; « Fin après le 30/06/2027 ». Ligne : n°, intitulé, hôpital, crans (`ProjCransSvg`), phase, fin (`ProjDate`, en Danger avec icône si `ProjFinDepassee`), barre SVG. |
| Pied | 88,686,1090,34 | « Sans dates : 82 projets sans Début du projet, comptés, jamais dessinés · Jolimont 21, …, Labo de Nimy 1, HEL · hors bassin 1 » (ordre de `ProjSites`) |
| Vue « Sans dates » | 88,228 | « 82 projets en cours sans Début du projet : aucune barre n'est possible. » ; « 33 avec un suivi budgétaire, 49 jamais suivis. Tri : hôpital, puis phase du cycle, puis budget décroissant. » ; colonnes N°, Intitulé, Hôpital, Phase actuelle, Suivi budgétaire, N° FM (« non renseigné », « … · provisoire ») |

### Scr_ProjAtlas
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Sous-titre | 72,102 | « 119 projets en cours sur 9 sites · suivi budgétaire au … » ; « Kennedy : 25 projets en cours · suivi budgétaire au 08/12/2026 pour 20 projets, aucun pour 5 · … » |
| Bassin | 798 ; 848… | « Bassin » Est 58 · Ouest 60, en bascule (un second clic retire le filtre). « Tous » est retiré : la puce prend la place. |
| Carte | 72,160,720,430 | Bulles sur `AtlPositions`, noms `ProjSiteNom`. Si le point d'attention n'est pas calculable : panneau « Point d'attention B non calculé » et « Retirer le filtre du point d'attention ». |
| Aide, HEL | 98,628 ; 532,628,260,28 | « HEL · hors bassin, hors carte : 1 » |
| Panneau droit | 808,156,542,596 | Titre « Kennedy », sous-titre « KEN · Mons · bassin Ouest · 25 projets en cours ». « Ce que la liste renseigne sur ces 25 projets » et 6 jauges `ProjCouv`. Liste : n°, intitulé, crans, « phase · hôpital », montant compact. Sous un point d'attention : colonne « Estimation − budget » (etc.), « budget 15 k€ » dessous, tri par ampleur. Pied : « … clic sur une ligne : vue du projet, onglet Dates et suivi ». |

### Scr_ProjFile
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Sous-titre | 72,102 | « 119 projets en cours · montants TVAC · suivi budgétaire au … » |
| Onglets | 72,156,1278,40 | Budget à encoder 62 · Jamais suivi 49 · Écarts 12 · A · Engagé > budget 3 · C · Donnée à vérifier 2 · Sans dates 82 · FM provisoire 46 · Tous 119 (« n.c. » si la règle n'est pas calculable) |
| Définition | 88,198,1262,26 | calculée (§2, D8 et F3) ; en Danger si non calculé |
| Liste | 72,256,1278,460 ; ligne 46 | N° et N° FM ; intitulé ; hôpital, crans et phase ; 4 montants (`ProjMontant`) ou « aucun des quatre montants renseigné » ; suivi (« au 08/12/2026 », « jamais suivi ») ; note sous les colonnes comparées : écart (260 px sous Budget et Estimation), « engagé − budget : +90 502 € » (jusqu'à Engagé), motif de C, « suivi au … sans aucun montant repris » |
| Pied | 88,724,760,26 ; 852,724,482,26 | couverture n/N de la file ; « Clic sur une ligne : vue du projet, onglet Dates et suivi » (+ « · lecture seule ») |

## 5. États

| État | Planning | Atlas | File |
|---|---|---|---|
| Lecture en cours, erreur, jamais lue | Panneau « Lecture impossible » ou « Lecture de la liste des projets… », « Réessayer ». Aucun nombre (testé). | idem, sur la carte | idem |
| Point d'attention posé, non calculable | Puce « A · non calculé ». Comptes « n.c. ». Titre « Point d'attention A non calculé », texte, lien « Retirer le filtre » (`v2_7`). | Panneau sur la carte et texte à la place de la liste | Onglets « n.c. », texte à la place de la liste |
| Onglet A ou C non calculable | — | — | « n.c. » dans l'onglet ; aide en Danger ; « Non calculé : A · Engagé > budget » (`v2_17`) |
| Paramètres non lus (`gProjParamErreur`) | Horizon « Paramètres non lus : … » ; clôturés « n.c. · paramètres non lus » | règles « n.c. » (par `ProjRegleOk`) | idem |
| Réglage illisible | clôturés « n.c. · réglage illisible », explication ; horizon dit | — | — |
| Vide | Tubize : « Aucun projet daté pour Tubize » et « Afficher les 7 projets sans dates » ; case vidée par un filtre ; clôturés expliqués | « Aucun projet en cours dans ce filtre. » | « Aucun projet dans la file « A · Engagé > budget » pour Labo de Nimy. » |
| Lecture seule | Barre complète. B n'écrit rien. | idem | pied « · lecture seule » (`v2_16`) |

## 6. Calculs vérifiés par l'essai (données de `rounds/T17/data/`, couche A réelle)

- **Totaux de référence**, recalculés sur `colProj` lue par A :
  - écart +5 744 718 € sur 12 ;
  - engagement 57,5 % sur 41 ; facturation 15,5 % sur 45 ;
  - points d'attention A 3, B 10, C 2, D 13.
  Aucun de ces nombres n'est écrit dans `t21_b.py` ni dans les formules générées (l'essai les cherche).
- **Bandeau** : les cases sont recalculées en Python par `tuiles_attendues`, sans passer par les formules, et comparées à l'écran.
  - Tous : 3 / 7 / 12 / 8 / 2 / 5 / 82 / 0.
  - Kennedy : 1 / 3 / 6 / 4 / 1 / 2 / 8 / 0.
  - Fins dépassées (`ProjFinDepassee`) : 000210, 000231, 000103. Horizon du 01/07/2024 au 31/12/2027.
  - Avec 24 mois de clôture : 000011 listé. Avec 18 mois d'horizon : départ le 01/04/2025, 3 barres coupées.
- **Listes** : la vue « Sans dates » et la liste de l'atlas suivent exactement les hôpitaux (ordre de `ProjSites`), puis
  `ProjOrdre` de A (testé ligne à ligne).
- **Atlas** :
  - bulles CHJ 25, CHL 13, CHN 13, CHT 7, KEN 25, CON 14, CHW 20, LNI 1 ; HEL 1 hors carte ;
  - couverture 57/119, 24/119, 41/119, 45/119, 37/119, 70/119 ;
  - point B : 10 projets, ampleur décroissante, 000180 en tête (+2,93 M€, budget 15 k€).
- **File** :
  - comptes 62, 49, 12, 3, 2, 82, 46, 119 ;
  - Budget à encoder : 11 estimations en tête, décroissantes ;
  - Écarts : 000180 en tête (« écart +2 925 300 € ») ;
  - A : 000199, 000068, 000234 (« engagé − budget : +90 502 € » d'après `ProjAmpleur`) ;
  - C : 000209 et 000249 avec le motif de A.

## 7. Décisions prises sans Anand (option la plus prudente, à confirmer)

1. **Sous-titre = portée + phrase de fraîcheur de A**, sur les trois écrans, planning compris. L'arbitrage 10 l'emporte sur D11, qui
   laissait le planning tel quel. Les comptes « dont n avec une Fin » quittent le sous-titre du planning : ils sont dans le bandeau.
2. **Bassins de l'atlas en bascule**, sans « Tous » : la puce du point d'attention a besoin de la place.
3. **Puce non calculée courte** : « A · non calculé » ; le titre de la règle et la raison sont dans l'info-bulle.
4. **Atlas compact** (`ProjCourt`, comme les listes du pilotage : D7), avec le montant exact en info-bulle (F13).
   La file reste en euros entiers.
5. **Libellé « Écarts » gardé court**. La définition écrite dessous dit ce qu'il compte et combien le point B en retient.
6. **Pas d'onglet « N° FM partagé »** (F12). La barre n'a plus de place, et la règle demande l'avis d'Anand.
7. **Liste de l'atlas groupée par hôpital** avant `ProjOrdre` (l'atlas est une vue par lieu). Sous un point d'attention, tri par
   ampleur seulement.
8. **Les 52 clôturés sans site** (données d'essai) ne comptent qu'au total. Avec un filtre d'hôpital : « aucun clôturé ».
9. Décisions du tour 1 maintenues :
   - bulle = nombre de projets, jamais un montant ;
   - bassins écrits sur la carte, pas colorés (le validateur dataviz refuse la paire de T17) ;
   - pas de clic sur une commune ;
   - clôturés montrés seulement sans filtre de phase ni de règle ;
   - horizon illisible : calé sur les dates, et dit ;
   - `gProj` initialisé s'il est vide.

## 8. Risques

- **Dépendance à A** : 24 fonctions et 3 éléments Python de A. Si A renomme ou retire l'un d'eux, la génération s'arrête avec le nom
  manquant (`formules()`) et l'essai échoue : jamais un écran faux en silence. À la fusion, A et B doivent être pris à la même heure.
- **Fonctions à effets** (`ProjetsCharger: Void`) et types définis par l'utilisateur : acceptés par Studio (relevés de `CONSIGNE.md`).
- **Syntaxe ancienne des colonnes** : `Ungroup(…, "T")`, `SortByColumns(…, "G", …)`, `Distinct(…).Value`. C'est le même style que T20,
  accepté le 9/12. `Patch(r, {…})` sert à étendre un enregistrement. `ForAll(Sequence(CountRows(t)) As i, Index(t, i.Value))` garde le
  rang de `ProjOrdre` ; `Sequence(0)` donne une table vide.
- **Longueur du sous-titre** : `ProjFraicheur` et la portée peuvent dépasser 1 022 px sur un nom long : la fin est coupée (« … »). La
  phrase entière reste dans l'info-bulle et `Live`.
- **Performance** : tout est en mémoire (≤ 2000 lignes). `ProjOrdre` et `ProjOrdreRegle` trient au plus 119 lignes. Chaque bulle de
  l'atlas recompte ses projets dans 7 propriétés (8 bulles × 7 filtres) : acceptable. Une surface fixe casserait au-delà de 25 projets.
- **Taille du YAML** : planning 123 Ko (206 contrôles), atlas 132 Ko (195), file 116 Ko (191). Section B d'App.Formulas : 30,6 Ko.
- **Polices** : les maquettes sont en Inter (Segoe UI absente ici). L'estimation `LargeurTexte` sous-estime un peu Inter : deux
  coupures vues sur les PNG ont été corrigées (« 53 clôturés, 1 daté », « non renseignée » du planning).

## 9. Revue croisée et relecture de mon code

**Revue du code de A** (`REVUE_DE_A.md`), faite sur la version de 00 h 04 :
- 1 HIGH (R1 : erreur après le Patch du projet, journal perdu en silence) ;
- 6 MEDIUM (R2 à R7) ;
- 4 LOW (R8 à R11) ;
- verdict WARNING.

Suivi sur la version 2 de A (00 h 58) : A a traité R1 (écriture « annoncée avant »), R2, R3, R4, R5, R6, R8 et R10. R9 (« 00-0000000 »)
reste ouvert ; R7 et R11 ne sont pas vérifiés.

**Relecture de B** (code-reviewer, silent-failure-hunter) :

| Gravité | Constat | Suite |
|---|---|---|
| MEDIUM | Compte d'une bulle recalculé dans 7 propriétés | accepté (§8) |
| MEDIUM (corrigé) | Tour 1 : barre, noms d'hôpitaux, fin dépassée, N° FM provisoire et ordre recalculés par B | fonctions de A |
| MEDIUM (corrigé) | Tour 1 : point d'attention illisible affiché comme « 0 projet » | « n.c. » et « non calculé » partout |
| LOW (corrigé) | « Ce que la liste renseigne sur 119 ces 119 projets » (`PlaPluriel` mal employé, vu sur le PNG) | `If(n = 1, …)` |
| LOW (corrigé) | Défilement simulé qui changeait `AllItems` et donc le pied (« 56 projets ») | décalage de rendu seulement |
| LOW | Sous-titre coupé si la portée et la fraîcheur sont très longues | info-bulle |

Aucun CRITICAL, aucun HIGH : **APPROVE**. Défaillances silencieuses cherchées, chacune avec son texte à l'écran et son test :
- lecture (3 états) ;
- paramètres non lus ;
- réglage illisible ;
- point d'attention non calculable ;
- onglet inconnu à l'entrée ;
- périmètre vide ;
- hôpital inconnu ;
- suivi daté sans montant.

## 10. Ce que l'arbitre doit faire dans Studio

1. **Sources** : rien de nouveau pour B.
2. **App.Formulas** : le texte FR complet (T20, section A, section « T21 B »), une seule fois.
3. **Écrans** : coller `Scr_ProjPlanning`, `Scr_ProjAtlas` et `Scr_ProjFile` avant le `Scr_Projets` de A. Générer A et B **à la même
   heure** (B importe la barre de A).
4. **Contrôler** :
   - aucune erreur sur `pla_galLignes.Items`, `atl_galProjets.Items` (`ProjOrdreRegle`) et `fil_galLignes.Items` ;
   - la barre de vues mène aux quatre écrans ;
   - « ‹ Planning » ramène au planning avec les mêmes filtres ;
   - Ctrl+S, sans publier.

## 11. Maquettes version 2 (rendues depuis le YAML, couche A réelle, regardées)

| Fichier | État |
|---|---|
| `v2_1_planning_sombre.png`, `v2_2_planning_clair.png` | Défaut : bandeau de 8 cases (« à vérifier », « Fin après le 30/06/27 », « 53 clôturés, 1 daté »), phrase de fraîcheur |
| `v2_3_planning_kennedy_par_hopital_sombre.png` | Kennedy, par hôpital ; fil « Projets ⊢ Planning ⊢ Kennedy » |
| `v2_4_planning_sans_dates_sombre.png` | 82 sans dates, ordre hôpital puis cycle ; N° FM « … · provisoire » |
| `v2_5_planning_clotures_24mois_horizon18_clair.png` | Réglages 24 et 18 mois : 000011 dans « Clôturés depuis peu », début sans fin |
| `v2_6_planning_liste_hopitaux_sombre.png` | Liste des hôpitaux groupée par bassin (D16), HEL · hors bassin sans retrait |
| `v2_7_planning_point_A_non_calcule_sombre.png` | Point A posé, seuil illisible : « n.c. » partout, aucune liste |
| `v2_8_planning_erreur_lecture_clair.png` | Lecture impossible, aucun nombre |
| `v2_9_atlas_sombre.png` | Atlas, tous les hôpitaux, liste dans l'ordre du cycle, montants compacts |
| `v2_10_atlas_kennedy_clair.png` | Kennedy choisi ; KEN et CON séparés |
| `v2_11_atlas_point_B_sombre.png` | Point B : « Estimation − budget », tri par ampleur, budget dessous |
| `v2_12_atlas_faisabilite_sombre.png` | Faisabilité : bulles en pointillé (aucun montant) |
| `v2_13_file_budget_a_encoder_sombre.png` | Budget à encoder, défilé : fin des estimations, puis « aucun des quatre montants renseigné » |
| `v2_14_file_ecarts_clair.png` | Écarts : note sous Budget et Estimation, définition avec le point B |
| `v2_15_file_C_donnee_a_verifier_sombre.png` | C : motif de A sur chaque ligne |
| `v2_16_file_A_lecture_seule_sombre.png` | A, sans droit d'écriture : file lisible, « · lecture seule » |
| `v2_17_file_A_non_calcule_clair.png` | Seuil A illisible : « n.c. », aucune liste, texte en Danger |

## Résumé (10 lignes)

1. Version 2 livrée : `t21_b.py`, `essai_b.py` (vraie couche A, plus de bouchon), `REVUE_DE_A.md`, 17 PNG `v2_*` regardés.
2. Essai avec `t21_a.py` de 01 h 02 : v9 identique, 20 écrans, 112 vérifications, aucun débordement, **Résultat : OK**.
3. Arbitrage appliqué : barre de vues et « Liste lue le » de A ; `ProjSites`, `ProjTableau` ; 24 fonctions de A au lieu de recalculer.
4. La File est visible par tous ; HEL devient « HEL · hors bassin » ; l'ordre du cycle (`ProjOrdre`) vaut dans toutes les listes.
5. Point d'attention illisible : « n.c. » ou « non calculé » partout, aucune liste, jamais 0 (testé sur les 3 écrans).
6. Point d'attention ouvert : montant de la règle (`ProjAmpleur`), tri par ampleur (`ProjOrdreRegle`), motif de A.
7. La date du suivi (`ProjFraicheur`) est dans les trois sous-titres ; « montants TVAC » dans la file.
8. Experts : D16, D17, D18, D19, F3 et F12 (en partie) sont faits ; seuls le libellé long des écarts et l'onglet « FM partagé » sont
   écartés, faute de place.
9. Revue de A : 1 HIGH, 6 MEDIUM, 4 LOW. A en a traité 8 dans sa version 2 ; R9 (« 00-0000000 ») reste ouvert.
10. Risque principal : A et B sont liés par 24 fonctions ; la génération s'arrête si l'une manque. Il faut les générer ensemble.
