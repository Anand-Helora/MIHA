# T23, tour 4 : confrontation de l'équipe B (écran `Scr_LocauxTB`)

**Lu :** A `CONTRAT.md` v3, `CONFRONTATION.md`, `PROPOSITION_v3.md` (points pour B) ; C `PROPOSITION_v3.md`, `DEMANDES.md`
(D-B1 à D-B4), `essai_t23.py` ; `X/AVIS_M1_4.md` (R1 à R13), `X/AVIS_M2_4.md` (P1 à P12). Les chiffres cités viennent des
maquettes v4, rendues depuis le YAML généré sur `rounds/T23/data/bu_par_bloc.txt`, ou des fichiers cités.

**Profils ECC, appliqués comme au tour 3 :**
- frontend-design-direction : registre de preuves `registre_preuves_v4.json`, vérifié par `check-evidence.js` (« Evidence record
  complete ») ;
- dashboard-builder : chaque chiffre répond à une question (« où sont les Oui ? », « quel chantier ouvrir ? ») ;
- a11y-architect : nom accessible sur tout ce qui se clique, couleur jamais seule, contrastes mesurés ;
- références dataviz : barres de couverture en deux segments nommés, pas de camembert.

**Fichiers du tour (tous dans `rounds/T23/B/`) :**
- `t23_b.py` (générateur), `controle_t23b.py`, `rendu_t23b.py` ;
- 28 maquettes `v4_B*.png`, `preuves_rendu_v4.json`, `registre_preuves_v4.json` ;
- `DEMANDES_A.md` (mis à jour : D9 à D11) ;
- copies des scripts du tour 3 dans `sortie/*_v3_sauvegarde.py`.

## 1. Ce qui change dans l'écran

La grille des écrans Projets est gardée : tableau des sites à gauche, panneau de détail à droite, onglets, même rail et même
en-tête. L'écran passe de 262 à 287 contrôles. `Scr_Pole` garde ses 80 contrôles ; seule la tuile change, et seulement pour
le métier Locaux.

| # | Changement | Demandé par | Maquette |
|---|---|---|---|
| 1 | `OnVisible` : `LocOuvrir()` (BU **et journal** lus si rien n'est prêt ou si la lecture a plus de 10 min). « Relire » et « Réessayer » : `LocRelire()`. Le journal n'est plus lu au clic sur Changements. | contrat v3, D-A3 de C, M1-R3, M1-R10 | v4_B18, v4_B19 |
| 2 | Relecture en échec avec des chiffres déjà lus (`gLocGarde`) : les chiffres restent ; `LocStatut()` en tête (alerte, deux lignes au plus) ; valeurs de la bande des chiffres estompées ; « lus à 04:30 · relecture impossible » ; aucun panneau d'erreur. | contrat v3, M2-P12 | v4_B17 |
| 3 | « non calculé » au lieu de 0 ou « — » : Total du tableau, nombre de locaux d'un lieu non calculé, cases de risque (9 pt). Liste des sites masquée tant que rien n'est calculé. Un compte partiel (étages non calculés) s'affiche en couleur d'alerte, avec la portée de A en info-bulle. | M1-R4, M1-R5, M2-P1 | v4_B14b, v4_B20 (simulé) |
| 4 | Risques : grand chiffre = réponses hors « à confirmer » (`RepNet`) ; « + 382 à confirmer » dessous, en couleur d'alerte ; barre en deux segments (réponses, puis « à confirmer ») ; « 382 à confirmer » en grand quand tout est à confirmer (CON). | M1-R7 | v4_B2, v4_B5b |
| 5 | Clic sur un danger qui a des Oui (ou sur la protection incendie qui a des degrés) : panneau des **étages** concernés (`LocEtagesAvec`, dans la portée affichée), triés du plus grand nombre ; clic sur un étage : `Scr_Etage`. Ligne sans Oui : non cliquable. | M1-R6 | v4_B16, v4_B16b (étage simulé) |
| 6 | En tête des Risques : `LocSecuDepuis(site)` (« Au moins 1 changement de sécurité ou d'existence depuis le calcul… »), toute la ligne ouvre Changements. | M1-R10 | v4_B19 (journal d'essai) |
| 7 | Constats datés du site (`Filter(colLocDefauts, Site = s && !IsBlank(Le))`) en pied des onglets Blocs et Risques du site : Compacteur 1 et TEST à Jolimont, motif uniforme à Constantinople. | M1-R9, contrat v3 §5 | v4_B3, v4_B4, v4_B5b |
| 8 | Cases de risque des listes : « 1 sur 1 » puis « + n à confirmer » ; à CON « 382 » puis « à confirmer » (la Cellule de A lue sur deux lignes). | M1-R7 | v4_B1, v4_B4 |
| 9 | Surface dans les listes : « non renseignée » (l'en-tête dit « Surface connue ») ; la phrase entière de A reste dans le nom accessible. | M2-P2 | v4_B1, v4_B4 |
| 10 | Remplissage : « à confirmer » sous le pourcentage d'un site ou d'un bloc dont des réponses suivent le motif uniforme ; tuile « 3 168 / 27 362 champs » puis « dont 764 à confirmer », en couleur d'alerte ; détail par champ (`LocChamps`) en info-bulle de la tuile. | M2-P5, M2-P6 | v4_B4 |
| 11 | Bande des chiffres : 64 -> 74 px (détail sur deux lignes) ; onglets et vues descendent de 10 px. Site : « 5 blocs · 35 étages avec des locaux » (`NbEtagesAvec`) ; site sans local : « 3 blocs · 11 étages sans local ». | M2-P5, M2-P8 | v4_B7, v4_B8 |
| 12 | Pied des blocs d'un site : « 8 blocs des Business Units sans local encodé (24 étages) : F, G… ». | M2-P8 | v4_B7 |
| 13 | À corriger : chantier sous chaque lieu (`LocChantier`, en alerte s'il y a des réponses à confirmer) ; bande « remplissage par champ » (5 champs de `LocChamps`) ; colonne « Amiante sans réponse » retirée ; pied « 38 blocs avec des locaux sans surface, les plus nombreux d'abord ; faire défiler ». | M2-P4, M2-P6 | v4_B6, v4_B6b |
| 14 | Changements : « pas encore compté » sur chaque ligne postérieure au calcul (`Depuis`) ; au groupe, « Par site et bloc : CHJ/A 3, CHJ/B 1 » (`colLocJourLieux`). | M2-P9 | v4_B12 (journal d'essai) |
| 15 | Services : texte du rapprochement en couleur d'alerte si l'écart index / BU n'est pas nul. | M2-P7 | (index non lu ici) |
| 16 | Ville : `TLoc.Ville` (D6 de A) dans le tableau des sites et le sous-titre du panneau ; plus aucun `LookUp(colSites, …)` par ligne. | D-B2 de C | v4_B1 |
| 17 | Données à vérifier : lignes de 110 px (le texte de CON touchait « L'écran affiche »). | M2-P12 | v4_B9 |
| 18 | Tuile de `Scr_Pole` : 64 -> 76 px de haut et sous-titre en 9 pt pour le métier Locaux, pour que « · calcul de la nuit manquant » (ajouté par A) tienne en trois lignes. | M1-R13 | v4_B15b |

## 2. Contrat v3 de A : retenu ou refusé
| Point du contrat v3 | Décision de B | Raison |
|---|---|---|
| `LocOuvrir()` dans `OnVisible`, `LocRelire()` pour Relire | **retenu** | voir §1, n° 1. Risque Studio noté par A (une fonction de comportement en appelle une autre) : D11 à A et C |
| État de fraîcheur `"relire"` | **retenu** | le texte de A remplace l'alerte en tête, à côté du lien « Relire » ; tuile « lecture à relire » (v4_B18) |
| `"manque"` jugé sur une durée | rien à faire pour B | B affiche `LocCalcEtat` et `LocCalcAlerte` tels quels |
| `Etat` `"noncalc"`, « non calculé » partout | **retenu** | ajouté aux états discrets (italique, 9 pt) des cases de risque |
| `RepNet`, `Cellule` et `Couv` avec « + n à confirmer » | **retenu** | §1, n° 4 et 8. Dans les cases étroites (72 px), la Cellule est lue sur deux lignes |
| `gLocGarde` : chiffres gardés, « estompés » | **retenu, en partie** | valeurs de la bande estompées, alerte en tête. **Refusé :** un voile sur tout le panneau, parce qu'il prendrait les clics et empêcherait de naviguer dans des chiffres encore justes à l'heure dite |
| `TLoc.Ville`, `NbEtagesAvec`, `NbEtages` hors pseudo-blocs | **retenu** | §1, n° 11, 12, 16 |
| `LocChantier`, `LocChamps`, `LocEtagesAvec`, `LocSecuDepuis`, `LocNonCalc` | **retenu** | §1 |
| `TLocJournal.Depuis`, `colLocJourLieux` | **retenu** | §1, n° 14 |
| `LocRemplCouv` « dont 764 réponses à confirmer » | **retenu, écrit sur deux lignes** | dans la tuile (178 px), « · » devient un retour à la ligne et « réponses à confirmer » devient « à confirmer » ; mesuré : le texte entier prenait trois lignes. Ailleurs (info-bulles), texte de A intact |
| `colLocDefauts` déjà ordonné (sécurité d'abord) | **retenu** | B garde `Sort(…, Ordre)`, sans effet sur l'ordre de A |
| `LocCalcAttendu`, `gLocMs`, `gLocJourPartiel`, constantes | non employés | la fraîcheur passe par `LocCalcEtat` ; la limite du journal est déjà dite par `LocChangementsTexte` |
| D8 refusé par A | **accepté** | §3 |

## 3. Demandes de C (D-B2 à D-B4) et essai de C
**D-B2, ville lue ligne par ligne : réglé.** A livre `Ville` (D6). `ltb_lblSiteSous` et `ltb_lblPanS` lisent le champ.
L'essai de C dit maintenant « 0 calcul(s) par ligne signalés ».

**D-B2, `AddColumns` dans les galeries : gardés, sans risque mesurable.** Les galeries concernées sont `galLieux`, `galCor`,
`galServ` et `galRE` (nouvelle). Raisons :
1. `AddColumns` est évalué une fois par calcul des `Items` (au changement de portée ou d'onglet), pas à chaque ligne affichée.
   Les lignes lisent ensuite des champs.
2. Les tables sont petites :
   - `galLieux` : au plus 18 blocs (Jolimont), 7 sites, 12 étages (CHJ/A, CHJ/B) ;
   - `galCor` : 38 blocs au plus (groupe) ;
   - `galServ` : services d'un seul site (l'index compte 489 lignes de services pour tout le groupe au 9/12) ;
   - `galRE` : seulement les étages qui ont un Oui ou un degré, dans la portée (au groupe aujourd'hui : 2 pour l'amiante).
3. Aucune ne part de `colLocBU` entier : `galRE` part de `LocEtagesAvec`, déjà filtré par A sur une collection en mémoire,
   sans lecture.
4. A a refusé le précalcul (D8) pour ne pas doubler le contrat.

À revoir si C mesure une lenteur au Moniteur.

**D-B3 (collage) : inchangé au tour 4.** Mêmes 15 écrans à rail (4 propriétés chacun). `Scr_Pole` : la tuile seulement, avec
trois propriétés de plus (`pol_rectTdb.Height`, `pol_imgTdb.Y`, `pol_lblTdbPrep.Size`).

**D-B4 (voile du crochet T13) : gardé.** `T20._voile` est toujours employé ; noms uniques (contrôle de B et essai de C).

**Essai de C (`python3 -B rounds/T23/C/essai_t23.py`) :**
- **Sortie brute : 1 échec attribué à B :** « Scr_LocauxTB.OnVisible n'appelle pas LocCharger ». Ce contrôle date du fichier
  de 04 h 27, écrit sur le contrat v2. Le contrat v3 de A (04 h 58) demande `LocOuvrir()` à la place, et `LocOuvrir` appelle
  `LocCharger`.
- **Même essai, lancé en mémoire depuis B avec ce seul contrôle relâché** (aucun fichier écrit chez C) : « aucun échec ;
  5 avertissement(s) », dont les 4 `AddColumns` ci-dessus et un de A. Il montre aussi les deux effets attendus :
  - « à +15 min : 1 relecture(s) » (0 au tour 3) ;
  - « relecture en échec : anciens chiffres gardés ».
- **Demande à C :** lire `ESSAI['ouvrir']`, que A publie, quand il existe.

## 4. Avis M1 du tour 4
| # | Décision de B | Détail |
|---|---|---|
| R1 fuseau | à C | B n'interprète pas la date : il affiche `LocCalcTexte` et `LocCalcAlerte` |
| R2 alerte de minuit | à A (fait) | — |
| R3 lecture ancienne | **fait** | texte de A « Chiffres lus le 10/12/2026 à 04:30 : le calcul de la nuit a pu avoir lieu depuis. Relire pour l'avoir. », lien « Relire » sur la même ligne, tuile « lecture à relire » (v4_B18) |
| R4 zéro et tiret sans calcul | **fait** | Total « non calculé » ; aucune ligne de site tant que rien n'est calculé (avec la v3 de A, la liste aurait montré 8 sites à « 0 » : vu au premier rendu de v4_B14b, corrigé) |
| R5 étage jamais calculé | **fait** (avec A) | bloc A de Jolimont sans date (simulé) : « non calculé » dans toutes les colonnes ; comptes partiels en alerte (v4_B20) |
| R6 du compte au lieu | **fait** | clic sur un danger -> étages -> `Scr_Etage` (v4_B16 : CHJ/D/N00 « 2 sur 32 », CHJ/A/N00 « 1 sur 2 » ; **l'étage est simulé** : le fichier ne donne que des sommes par bloc). La liste des locaux eux-mêmes : plus tard (une requête par étage, chiffrée par C) |
| R7 « à confirmer » dans les grands chiffres | **fait** | « 1 sur 1 », « + 382 à confirmer », barre en deux segments, RF « 67 » puis « + 382 à confirmer ». **Refusé : les hachures.** Un rectangle Power Apps n'a pas de motif, et une hachure ne se lit pas sur 4 px. Le segment est en couleur d'alerte et nommé en toutes lettres dessus |
| R8 drapeau durable | à A (fait : constat `unif-constat`) | B l'affiche en pied des blocs et des risques de CON |
| R9 compacteur hors BU | **fait** | constat daté en pied de Blocs et Risques de Jolimont (v4_B3, v4_B19) |
| R10 sécurité dans Risques | **fait** | ligne en tête, ouvre Changements (v4_B19, sur les lignes d'essai de A) |
| R11 parcours jusqu'à l'étage | à C | `cou_galEtages` (v10) reste signalé par `verif_studio` ; B n'y touche pas |
| R12 ordre des défauts | à A (fait) | B garde l'ordre |
| R13 tuile et calcul manquant | **fait** (avec A) | tuile agrandie pour trois lignes (v4_B15b) |

## 5. Avis M2 du tour 4
| # | Décision de B | Détail |
|---|---|---|
| P1 vide redevenu 0 | **fait** pour l'écran | §4, R4 et R5 ; le reste est à A |
| P2 « surface non renseig… » | **fait** | « non renseignée » dans les listes. **Contrôle ajouté :** troncature **mesurée** par Chromium dans chaque maquette (largeur ou hauteur du texte comparée à son étiquette) ; 0 sur 28 maquettes. Elle a trouvé 11 coupures que l'estimation du tour 3 ne voyait pas, toutes corrigées : détail de la tuile de remplissage (3 lignes), détails de la bande sur deux lignes (1 px), « Autres champs comptés », pied d'« À corriger », ligne de sécurité, « non calculé » en 10 pt, « sans objet » du tableau quand rien n'est calculé, en-tête des changements, date et « L'écran affiche » des défauts, sous-titre de la tuile de `Scr_Pole` quand le calcul manque |
| P3 fraîcheur au calendrier | à A et C | — |
| P4 chantier | **fait** | chantier sous le lieu, colonne amiante retirée (M1 ne la demande pas à ce niveau), pied « 38 blocs … faire défiler » |
| P5 remplissage de CON | **fait** | « à confirmer » sous le % (sites, blocs), tuile en alerte. **Pas dans le tableau de gauche :** la colonne fait 100 px et tient déjà deux lignes ; le site choisi le dit dans la tuile |
| P6 détail par champ | **fait** | info-bulle de la tuile, et bande de 5 champs en tête de « À corriger ». Une bande plutôt que cinq lignes : même contenu sur 44 px au lieu de 90, pour garder 7 lignes visibles |
| P7 services | **fait** : écart en alerte. **Refusé :** l'étiquette « à vérifier » permanente sur l'onglet | la vérification sur l'index réel est une étape du collage (C) et non un état des données : l'étiquette resterait après la vérification. Le texte « non indexés (index du 09/12) » pour CON est demandé à A (D10) |
| P8 étages | **fait** | « 5 blocs · 35 étages avec des locaux » ; « (24 étages) » en pied. La vue d'étage réelle reste à voir dans Studio (C) |
| P9 changements | **fait en partie** | « pas encore compté », compte par site et bloc. **Heloise : plus tard.** Ce n'est pas au contrat de A (24 demandes, lecture au premier clic) |
| P10 tuile, rail, CHA | à C et A | doublon CHA : défaut `doublon-liste` de A, déjà affiché dans « Données à vérifier » |
| P11 constats figés | à A | B affiche « constat du jj/mm/aaaa » (`Le`) sur chaque constat |
| P12 finitions | **fait** pour CON dans « Données à vérifier » et pour la relecture en échec. **Refusé :** « Thème clair » sur deux lignes et « Tableau de bo… » | ils viennent de l'en-tête commun aux 20 écrans (`miha_t12.entete`), et l'écart vient de la police : Inter, employée ici, est plus large que Segoe UI. Dans Studio, la capture T22 `C01_pilotage_total.jpg` montre « Thème clair » sur une ligne |

## 6. Contrôles
| Contrôle | Résultat |
|---|---|
| `python3 -B rounds/T23/B/controle_t23b.py` | **Résultat : OK**. Sept parties ; la 7e, nouvelle, fait 20 vérifications du tour 4 : `LocOuvrir`, BU et journal lus une fois, pas de relecture à +2 min, ville, « 1 sur 1 » / « + 382 à confirmer », Amiante -> 2 étages -> `Scr_Etage`, ligne vide non cliquable, CON, 38 chantiers, Kennedy 35/24 étages, chiffres gardés, jamais calculé, bloc sans date, sécurité en tête, « pas encore compté », 0 texte coupé |
| `verif_studio` (Scr_LocauxTB, Scr_Pole, App.Formulas) | **OK** ; appli entière : 2 écarts hérités de v10 (`cou_galEtages`), aucun nouveau |
| Essai de C | brut : 1 échec [B], le contrôle périmé du §3 ; ce seul contrôle relâché : aucun échec, 5 avertissements |
| Accessibilité | 31 cliquables, chacun avec `AccessibleLabel`, `TabIndex` 0 et un focus de 2 px ; lignes de risque sans Oui en `DisplayMode.View` |
| Contrastes (sombre / clair) | Alerte/Sélection 5,90 / 4,81 (compte partiel sur la ligne choisie) ; Alerte/Surface 7,28 / 5,43 ; Encre2/Surface 7,47 / 6,58 ; Danger/Fond 7,11 / 6,01 ; segment « à confirmer » Alerte/Trait 5,70 / 4,03 (graphique, seuil 3:1) |
| Registre de preuves | `check-evidence.js registre_preuves_v4.json` : « Evidence record complete » |

## 7. Maquettes v4 (28, toutes regardées)
| Maquettes | Ce qu'elles montrent |
|---|---|
| B1 à B15 | les états du tour 3, rendus de nouveau (toutes bougent : bande des chiffres de 74 px) |
| B6b | remplace l'« À corriger » de Jolimont du tour 3 par celui de Constantinople (chantier « métré, et réponses à confirmer ») |
| B15b | tuile du choix du pôle quand le calcul manque |
| B16, B16b | risque -> étages |
| B17 | chiffres gardés |
| B18 | lecture de la veille |
| B19 | sécurité en tête des Risques |
| B20 | bloc sans date |

**Simulé, et dit dans le nom du fichier :**
- la répartition par étage (`…repartition_simulee`) : les sommes réelles de chaque bloc sont posées sur son premier étage ;
- le journal (`…journal_essai`) : les 4 lignes d'essai de A, recopiées ;
- l'étage sans date (`…sans_date_simule`) ;
- les pannes de lecture.

Le reste vient des vraies sommes par bloc.

## 8. Questions pour Anand
1. **Constantinople :** les produits dangereux, RX et protection incendie posés en même nombre, sans aucun Oui (382 locaux),
   ont-ils été posés en masse ? Le constat « à confirmer » ne se lève que sur votre réponse.
2. **Protection incendie :** faut-il ajouter une valeur « Sans » à la liste ? Aujourd'hui, l'écran dit « avec un degré » ou
   « sans valeur », jamais « non RF ».
3. **Contrôlé et Surveillé :** que veulent-ils dire ? Faut-il les compter parmi les risques ? Ils sont hors comptes pour le
   moment.
4. **Locaux sans ligne BU :** pour « TEST » et « Compacteur 1 » (CHJ/PKG/S-2), faut-il créer la BU ou corriger le local ?
5. **Blocs des BU sans local encodé** (Kennedy F, G, H, L, P, Q, R, U ; Jolimont EG, P, S, V, ZL…) : sont-ils à inventorier ou
   hors périmètre ?
6. **Durée réelle du flux de nuit :** la marge de 30 min est provisoire ; elle sera fixée par la mesure M5.
7. **CHA :** il figure deux fois, actif, dans le pôle 2 de la Liste des sites. Lequel garder ?
8. **Heloise :** voulez-vous voir les demandes Heloise (24 au 9/12) dans l'onglet Changements, par site ?

## 9. Demandes
- **À A** (`DEMANDES_A.md`) :
  - D9 : ponctuation de `LocStatut()` en relecture en échec ;
  - D10 : texte « non indexés (index du 09/12) » pour un site absent de l'index ;
  - D11 : si Studio refuse `LocOuvrir` -> `LocCharger`, publier la condition (`LocALire()`) pour que B ne recopie pas la règle.
- **À C :**
  - l'essai doit accepter `ESSAI['ouvrir']` dans `OnVisible` (§3) ;
  - dans l'aperçu Studio :
    - vérifier que `LocOuvrir` s'enregistre (une fonction de comportement en appelle une autre) ;
    - vérifier le clic sur une ligne de risque -> étage, sur Jolimont ;
    - vérifier la ligne de sécurité en tête des Risques, avec la modification d'essai de CHJ/A/N00/001 (M1-R10).

## Résumé (10 lignes)
1. Contrat v3 de A appliqué : `LocOuvrir` à l'ouverture (BU et journal), `LocRelire` pour Relire, chiffres gardés si la relecture échoue.
2. « non calculé » partout où l'écran affichait 0 ou « — » sans calcul ; plus aucune ligne de site tant que rien n'est calculé.
3. Risques : grand chiffre sans les réponses « à confirmer », « + 382 à confirmer » dessous, barre en deux segments (hachures refusées : 4 px).
4. Clic sur un danger : les étages concernés, puis l'écran de l'étage ; sécurité depuis le calcul en tête ; constats datés du site en pied.
5. À corriger : le chantier sous chaque lieu, remplissage par champ, colonne amiante retirée, « 38 blocs … faire défiler ».
6. CON : « non renseignée » entier, « à confirmer » sous le remplissage ; Kennedy « 35 étages avec des locaux », « (24 étages) » sans local.
7. D-B2 de C : ville lue dans `TLoc.Ville` (plus de LookUp par ligne) ; 4 `AddColumns` gardés : une évaluation par liste, 38 lignes au plus.
8. Troncature désormais mesurée par Chromium : 11 coupures trouvées et corrigées, 0 sur les 28 maquettes v4 (étages et journal simulés, dits).
9. `controle_t23b.py` OK, `verif_studio` OK ; essai de C : 1 échec [B] sur un contrôle d'avant le contrat v3 (LocCharger), OK sans lui.
10. Refusés avec raison : voile de chiffres gardés, hachures, « à vérifier » permanent sur Services, en-tête commun ; 8 questions pour Anand.
