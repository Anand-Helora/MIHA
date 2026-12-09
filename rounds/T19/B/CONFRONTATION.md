# T19, équipe B, tour 2 : confrontation avec A et C, et v2 du tableau de bord

9 décembre 2026. J'ai lu :
- **A** : `PROPOSITION.md`, `CONFRONTATION.md` (règle v2), `calcul_v2.json`, PNG A1, A2, A6, A7 ;
- **C** : `PROPOSITION.md`, PNG C1, C2, C3.

Trois messages d'Anand sont arrivés pendant le tour, relayés par le coordinateur :
- 21 h 02 : les totaux iraient dans des colonnes de « Helora - Business Units », par étage ;
- 21 h 06 : **CHM = Constantinople (CON), confirmé** ;
- 21 h 06 : un premier chargement de 15 s puis 2 s est accepté, si la voie des Business Units n'est pas retenue.

La v2 est dans `maquette_B.html`, générée par `gen_b.py` et rendue par `rendu_b.py`. Les PNG `v2_*` (26 fichiers) sont la v2, tous regardés. La v1 reste dans `maquette_B_v1.html`, avec les PNG sans préfixe.

## 1. Ce que je reprends de A

**La règle v2 de A, telle quelle** (A/CONFRONTATION §2.3) :
- 19 champs par local, plus le groupe d'extraction ou de pulsion quand la case est cochée ;
- poids égal, sommes de champs, seulement les locaux Existe = « Oui » ;
- lits et fauteuils comptés, protection incendie hors score, influences « oui » si les 17 familles sont encodées.

Dans `gen_b.py`, elle tient dans les tableaux `RUB` et `LIES`.

**Contrôle automatique.** `rendu_b.py` compare les nombres de la page à `A/calcul_v2.json` (renseignés, borne haute, applicables) : ils sont **identiques pour les 7 sites, le groupe et les 6 rubriques**.

| Portée | v1 de B (20 champs, provisoire) | **v2 (règle de A)** |
|---|---:|---:|
| Groupe | 15,5 % | **16,2 %** (30 988 / 191 463) |
| Kennedy | 20,9 % | **20,9 %** |
| Lobbes | 19,6 % | **20,6 %** |
| Tubize | 18,8 % | **19,8 %** |
| Jolimont | 18,5 % | **19,4 %** (16 291 / 84 152) |
| Nivelles | 17,7 % | **18,6 %** |
| Constantinople (CHM), Warquignies | 0,0 % | **0 %**, « BU seul » |

**Règles d'affichage de A** :
- « 0 % » et jamais « 0,0 % » ; « 100 % » seulement si rien ne manque ; « < 0,1 % » ; 99,9 % ;
- la fraction sous chaque pourcentage (tableau, bandeau, chiffres du site) ;
- « BU seul » avec son icône ;
- « ≤ » quand la borne haute des groupes liés change l'arrondi (Technique : ≤ 0,2 % au groupe, ≤ 0,5 % à Jolimont) ;
- l'étiquette « provisoire » est retirée.

**Couverture des risques** : chaque ligne du panneau groupe la donne (« Amiante = Oui, 3 locaux · réponse sur 35 des 10 029 » ; RF « 9 960 sans valeur »).

**Données à vérifier** : un bouton dans l'en-tête ouvre la liste dans le panneau de droite (v2_B8b). Elle compte 12 défauts : les 11 de A, chacun avec « L'écran affiche », et un défaut ajouté par B, les locaux sans ligne de Business Units (§3).

**Nombres de lignes retirés** (« sur 19 952 », « 57 244 », « 16 200 », « 2 200 »). Ils exigent toutes les lignes, que ni la voie 1d de C ni les totaux par étage ne lisent. À la place :
- les blocs par site (« 19 blocs ») ;
- la structure des Business Units pour les sites vides (« 3 blocs · 11 étages ») ;
- un seul rappel daté, dans l'état vide des Buissonnets : « Relevé du 09/12 : 2 200 lignes, toutes Non ».

**Sites sans local existant** : ils viennent désormais des Business Units. On en compte 17 : Hôtel du Nord, sans ligne dans HEL-ISE (v2_B3b), et les 16 sites à lignes « Non ». Avant la réponse d'Anand, ils étaient 18, avec CON.

**Non repris** : la barre d'onglets de A en tête d'écran (Surfaces, Remplissage, Risques, Changements), son grand pourcentage, et la vue « Champs × sites ».
- Anand aime la structure du pilotage par hôpital : une seule table à gauche, le détail à droite. A le note lui-même : « l'écran d'ensemble est celui de l'équipe B ».
- Le détail de A entre dans cette structure : rubriques au panneau groupe, champ par champ dans l'onglet Remplissage d'un site.
- La vue « Champs × sites » (P2 chez A) reste à ajouter si Anand veut ce jumeau tabulaire.

## 2. Ce que je reprends de C

**L'avancement réel, sans chiffre partiel** :
- quatre étapes ;
- la jauge en cote, avec deux attaches chaudes et la vague en cours hachurée ;
- la grille des 34 tranches (lue, en cours, à lire, pleine, en échec) ;
- « Arrêter » (« Ne plus attendre » pour le flux) ;
- le temps écoulé compté en direct ;
- le budget de 15 s ;
- le repli par flux, sans pourcentage, avec la limite de 120 s.

**Où il s'affiche** : dans le panneau de droite, comme C l'a dessiné. Avec la proposition d'Anand (§3), il sert au **recalcul** plutôt qu'à l'ouverture.

**« Refetch keeps the frame »** : pendant un recalcul, le bandeau et le tableau gardent les chiffres précédents, grisés. Le sous-titre dit « Recalcul en cours · chiffres affichés : calculés le 09/12/2026 à 20:40 ».

**Le cadre tiré des Business Units, déjà en mémoire** (8 sites du pôle 1, « Pôles 2 à 5 », Groupe HELORA) : je le garde seulement pour l'état « aucun total encore calculé » (v2_B9d, v2_B9e).

**Les changements** : le journal MIHA et les deux listes Heloise restent lus à l'ouverture. Ce sont de petites listes, et ce n'est pas une donnée de HEL-ISE. Le bandeau les affiche même quand aucun total n'est calculé.

**Désaccord, réglé par Anand** : pendant le premier chargement, C dessinait les 8 sites des Business Units (CON et HDN compris) ; B, les 7 sites de HEL-ISE (CHM compris). La réponse « CHM = CON » et la voie des Business Units mettent tout le monde d'accord : le tableau part des Business Units, et CHM est rangé sous CON.

## 3. La proposition d'Anand (totaux dans les Business Units) : ce qu'elle change sur l'écran

| Avant (voie 1d de C) | v2 (totaux par étage dans les Business Units) |
|---|---|
| 12 à 48 s de lecture à la première ouverture (EST. de C), puis rattrapage | ouverture sans lecture de HEL-ISE : `colBU` est déjà chargée à la page de garde ; seuls le journal et Heloise sont lus |
| « calculé au chargement » | **« calculé le 09/12/2026 à 20:40 »** : date du dernier recalcul, lue dans la colonne date des Business Units |
| « Actualiser » pour tous | **« Recalculer », administrateurs seulement** (v2_B9, `?role=admin`). Les autres n'ont pas de bouton (v2_B1) |
| clic sur un bloc = la coupe | **clic sur un bloc = ses étages** (v2_B2c), puis « Ouvrir la coupe » (bloc choisi) ou clic sur un étage (`Scr_Etage`) |

**Étapes du recalcul** (v2_B9, v2_B9b) :
1. bornes ;
2. tranches de C ;
3. totaux par étage ;
4. écriture des 402 lignes avec la date.

Tant que les dates diffèrent d'une ligne à l'autre, le tableau dit « recalcul en cours ». Il ne mélange jamais deux dates sans le dire. Pour la règle : `Min` et `Max` de la colonne date sur `colBU`.

**États ajoutés** :
- « jamais calculé » : l'administrateur voit « Lancer le premier recalcul » ; le lecteur lit l'explication (v2_B9d, v2_B9e) ;
- droits : lecteur ou administrateur. Le contrôle des droits du skill passe désormais : il n'était pas applicable en v1.

**Colonnes à ajouter à Business Units**, si Anand confirme (aucune n'est créée ici) :
- `LocExist`, `M2`, `NSurf` ;
- `Rens`, `Appl`, qui donnent le remplissage ;
- `NAmiante`, `NAmR`, `NPD`, `NPDR`, `NRX`, `NRXR` : chaque risque avec sa couverture, demande de A ;
- `NRF` ;
- `DateCalcul`.

Avec `Rens` et `Appl` par étage, **le remplissage par bloc et par étage devient gratuit**.

**Trois limites à dire à Anand** :
1. **Un local sans ligne de Business Units n'a pas de case où être compté.**
   - Aujourd'hui, c'est le bloc PKG de Jolimont : 1 local, qui porte un degré RF (v2_B2d).
   - CHM l'aurait été sans la réponse de 21 h 06. Il est désormais rangé sous CON par `SiteAlias` au moment du recalcul.
   - Il faut décider : ajouter PKG aux Business Units, ou garder un compteur « hors Business Units ».
2. **La surface par service ne tient pas dans une ligne d'étage** : un étage a plusieurs services. L'onglet porte « source à trancher (équipe C) ».
3. **Les totaux par étage ne sont pas dans le relevé du 9/12**, qui n'a que les blocs. La liste des étages est réelle : bornes S-3 à N08 de chaque bloc, dans DONNEES_REELLES. Ses cases chiffrées sont vides et marquées « maquette » ; rien n'y est inventé.

## 4. CHM = Constantinople (CON), confirmé

**Affichage** :
- « Constantinople », code « CON (CHM) », Mons, Pôle hospitalier ;
- en tête du panneau : « locaux codés CHM dans HEL-ISE ».

**Alias dans les deux sens** (A §4, `SiteAlias = Table({HelIse: "CHM", Ref: "CON"})`) :
- coupe et étages de CON (blocs A, P, T ; v2_B12, v2_B12b) ;
- un clic sur un étage annonce « Ouvre l'étage CON/A/N00 ; ses locaux sont lus sous CHM/A/N00 (SiteAlias) ». C'est le point que A signale pour l'écran Étage existant : à faire là aussi.

**Avant la réponse** : `?chm=hors` montre l'ancien affichage (v2_B12c, « CHM » hors Liste des sites, 18 sites sans local).

**Les chiffres ne changent pas** : 1 028 locaux existants, BU seul, 0 %, risques non renseignés.

## 5. Ce qui reste à décider (pour Anand)

1. **Qui recalcule, et quand.** Proposition de B :
   - le bouton des administrateurs ;
   - MIHA réécrit la ligne de l'étage après chaque écriture d'un local, ce qui ne recalcule qu'un étage ;
   - un flux planifié seulement si Anand le veut.
   
   Le choix revient à C pour les mesures, et à Anand.
2. Le bloc PKG : l'ajouter aux Business Units ?
3. La surface par service : une petite liste à part, écrite par le recalcul, ou un calcul sur clic ? Décision de C.
4. Les 15 s puis 2 s acceptés restent le repli si la voie des Business Units n'est pas retenue. L'écran le prévoit déjà : panneau d'avancement de C et chiffres gardés.

## 6. Contrôles de la v2

- 25 états, plus le test clavier, rendus en 1366 × 768 et regardés : 0 erreur de console, 0 débordement de texte (contrôle automatique).
- Souris : Jolimont affiche 19 blocs ; le bloc A affiche 12 étages ; N00 ouvre l'étage CHJ/A/N00 ; « Ouvrir la coupe » ouvre la coupe du bloc A ; Échap revient aux blocs ; le bloc PKG affiche « pas de ligne dans les Business Units » ; deux fois Échap reviennent au groupe.
- Clavier : 18 tabulations jusqu'à Kennedy ; Entrée l'ouvre ; le focus reste sur la ligne.
- Contrastes : les cases de tranche lues font 9,52:1 en sombre et 5,20:1 en clair ; les autres paires sont inchangées depuis la v1.
- `check-evidence.js` : registre complet.

| PNG v2 | État |
|---|---|
| `v2_B1_groupe_sombre`, `v2_B1b_groupe_clair` | Groupe, lecteur, « calculé le … », 16,2 % |
| `v2_B2_…blocs`, `v2_B2b_…clair`, `v2_B2c_…bloc_A_etages`, `v2_B2d_…PKG_hors_BU` | Jolimont, ses blocs, les étages du bloc A, PKG |
| `v2_B3_…buissonnets`, `v2_B3b_…hotel_du_nord` | Sites sans local existant (lignes « Non » ; sans ligne dans HEL-ISE) |
| `v2_B4` à `v2_B7` | Services (source à trancher), remplissage (Jolimont, Kennedy), changements, filtre amiante |
| `v2_B8_methode`, `v2_B8b_donnees_a_verifier` | Méthode ; 12 défauts |
| `v2_B9` à `v2_B9f` | Recalcul (lecture, écriture, flux), jamais calculé (administrateur, lecteur), Heloise non lu |
| `v2_B10`, `v2_B11` | Point d'entrée ; focus clavier |
| `v2_B12`, `v2_B12b`, `v2_B12c` | Constantinople CON (CHM) : blocs, étages du bloc T ; affichage d'avant la réponse |

## Résumé (8 lignes)

1. Remplissage : règle v2 de A, vérifiée identique à son calcul (7 sites, groupe, 6 rubriques). Groupe 16,2 %, « 0 % », fractions, « BU seul », plus de « provisoire ».
2. Risques avec leur couverture ; « Données à vérifier » (12 défauts) ; nombres de lignes retirés au profit des blocs et de la structure des Business Units.
3. Proposition d'Anand : totaux par étage dans les Business Units. L'ouverture ne lit plus HEL-ISE et affiche « calculé le 09/12/2026 à 20:40 ».
4. « Recalculer » est réservé aux administrateurs. L'avancement de C (tranches, cote, arrêt, budget) passe au recalcul, avec l'écriture des 402 lignes ; les chiffres précédents restent affichés, grisés.
5. Clic sur un bloc → ses étages, puis la coupe ou l'étage. Cases d'étage vides et marquées « maquette » : le relevé n'a que les blocs.
6. CHM = Constantinople, CON (CHM) : coupe et étages de CON, locaux lus sous CHM par `SiteAlias` ; ancien affichage gardé sous `?chm=hors`.
7. Limites signalées : PKG (1 local) n'a pas de ligne de Business Units ; la surface par service ne tient pas dans un étage (source à trancher par C).
8. 25 états et le test clavier rendus et regardés : 0 erreur, 0 débordement ; parcours souris et clavier vérifiés ; registre de preuves complet.
