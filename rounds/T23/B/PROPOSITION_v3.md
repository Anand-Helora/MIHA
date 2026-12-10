# T23, équipe B, tour 3 : écran `Scr_LocauxTB` (tableau de bord des locaux), v3

10 décembre 2026, nuit. Base v10. Code : `t23_b.py` (`formules`, `ecran`, `nouveaux`). Contrôle : `controle_t23b.py`.
Maquettes : `rendu_t23b.py`, qui rend le YAML généré, pas un dessin à part. Demandes à A : `DEMANDES_A.md`.

**Lu** :
- `rounds/T23/CONSIGNE.md` ;
- mon travail de T19 : `PROPOSITION.md`, `CONFRONTATION.md`, `gen_b.py`, `maquette_B.html`, captures `v2_B*` ;
- T19 A et C : propositions, `v2_A7` ;
- avis métier `X/AVIS_M1_3.md` et `X/AVIS_M2_3.md` ;
- captures Projets T22 `C01`, `C03` ;
- générateurs `rounds/T21/{A,B,F}/*.py`, `tools/miha.py`, `tools/miha_t12.py`, `tools/miha_t21.py`, `rounds/T20/F/t20.py` ;
- `v10/App.Formulas.en.pfx` (dont `MenuMetiers`) et `v10/screens/*.yaml` ;
- `docs/FLUX_RECALCUL_BU.md` ;
- **contrat de A**, version 1 puis **version 2** (`rounds/T23/A/CONTRAT.md`, 04 h 15) ;
- essai de C (`rounds/T23/C/essai_t23.py`), lancé sans rien changer chez C.

## 0. Profils ECC appliqués

**`frontend-design-direction`**
- **But de l'écran** : voir le parc du groupe, descendre au site puis au bloc, et ouvrir la coupe ou l'étage existants pour agir.
- **Qui le lit, et quoi d'abord** :
  - direction : le tableau des sites et le bandeau ;
  - M1 (responsable technique) : les risques avec leurs trois états et la date ;
  - M2 (gestionnaire de patrimoine) : la surface connue (n/N) et la liste « À corriger ».
- **Ton** : outil calme, même grammaire que le pilotage par hôpital (`C01`, `C03`).
- **Détail mémorable** : la cote de surface, un trait de 2 px avec deux attaches, dans l'onglet Services.
- **Action principale** : clic sur un site, puis sur un bloc.
- **États** : tous rendus.
  - Lecture : voile, aucun total.
  - Vide : site sans local `v3_B8` ; jamais calculé `v3_B14b`.
  - Erreur : `v3_B14`.
  - Partiel : n/N, « vide », « à confirmer », calcul manquant `v3_B13`.
  - Succès et droits : sans objet. L'écran est en lecture seule et ne donne aucun droit particulier.
- **Registre de preuves** : `registre_preuves_v3.json`. Le script `check-evidence.js` répond « Evidence record complete ».

**`dashboard-builder`** : chaque panneau répond à une question.
- Le parc est-il décrit ? Tableau des sites et bandeau (locaux, surface connue n/N, remplissage).
- Où est le manque ? Onglet « À corriger », trié par locaux sans surface.
- Qu'est-ce qui a changé ? Onglet « Changements », journal depuis le calcul.
- Où sont les risques ? Onglet « Risques » et colonnes de risques à chaque niveau.
- Que faire ? Clic vers la coupe ou l'étage.

Retirés : la tuile « Réponses Oui à risque » (somme sans usage, M1-1), le sélecteur de période, les seuils colorés.

**`a11y-architect`** (WCAG 2.2 AA)
- **Contrastes mesurés** (sombre / clair) :
  - Encre sur Surface : 13,10 et 15,08:1 ;
  - Encre2 sur Surface : 7,47 et 6,58:1 ;
  - Encre2 sur Sélection : 6,05 et 5,83:1 ;
  - Alerte sur Surface : 7,28 et 5,43:1 ; Alerte sur Fond : 8,27 et 4,99:1 ;
  - AccentTexte sur Surface : 8,38 et 5,20:1 ;
  - jauge sur sa piste : 6,56 et 3,86:1 (graphique, 3:1 exigé).
- **Contrôles statiques** : les 28 cliquables de B ont un nom accessible, `TabIndex` 0 et un focus de 2 px. Il y a un `Heading1` et des `Heading2`. Les textes d'état sont en `Live.Polite`.
- **Couleur jamais seule** : un Oui a l'icône d'alerte et le gras ; « à confirmer » est écrit ; la sélection a une barre, un fond et un nom accessible.
- **Taille des cibles** : lignes de 40 à 48 px, onglets de 120 × 32. « Relire » (54 × 20) et « Lire l'index » (110 × 22) passent par l'espacement de 2.5.8.
- **Ce qu'un lecteur d'écran entend, dans l'ordre** :
  - titre de niveau 1 « Tableau de bord des locaux » ;
  - fraîcheur (annoncée) ;
  - « Données à vérifier, 18 points », « Méthode » ;
  - galerie « Sites… » : chaque ligne donne `LocLibelle` ;
  - « 17 sites sans local existant, liste repliée » ;
  - Total HELORA ;
  - titre de niveau 2 du panneau ;
  - chiffres ;
  - onglets ;
  - liste : chaque ligne dit tout en mots (`LocLibelle` et les quatre `Annonce` de A) puis l'action.
- **Non testé ici** : le parcours clavier réel dans Power Apps (à faire dans Studio).

**dataviz** (`/tmp/skills/dataviz/references`)
- Chiffres clés : rangée de tuiles, sans sparkline (pas de série dans le temps).
- Remplissage : une jauge d'une seule teinte, doublée du pourcentage et de la fraction.
- Surfaces par service : barres « cote » d'une seule teinte.
- « À corriger » : barres classées, la plus grande d'abord.
- La couleur d'alerte sert seulement au statut, toujours avec une icône ou un mot. Les nombres ne prennent jamais la couleur des données.
- Plus de 7 lignes : un tableau.

## 1. L'écran

**Grille** : celle du pilotage par hôpital (rounds/T21/F/t21_a.py).
- Tableau des sites : 72, 132, 472 × 620.
- Panneau : 560, 132, 790 × 620.
- En-tête, recherche et thème : ceux de `miha_t12.entete`. L'emblème est celui de Locaux. Le fil d'Ariane est « Locaux ⊢ Tableau de bord ⊢ portée ».
- Rail : `miha_t12.rail`, où « Tableau de bord » est l'entrée active.

**Haut de l'écran**
- Titre de niveau 1.
- Fraîcheur : « Totaux calculés le 10/12/2026 à 00:00 par le flux de nuit · locaux « Existe = Oui » de HEL-ISE ». Elle est remplacée par `LocCalcAlerte()` (icône, couleur Alerte) si le calcul manque, si les dates sont mêlées ou si rien n'a jamais été calculé.
- « Liste lue à hh:mm · Relire », comme dans Projets.
- Boutons « Données à vérifier n » et « Méthode ».

**Tableau des sites** (`LocSitesAvec("")`)
- Colonnes : nom (code · ville) | locaux (blocs) | surface connue (mesurés / locaux) | remplissage (jauge, %, champs r / a).
- Ligne repliée « 17 sites sans local existant », que l'on peut déplier (`LocSitesSans`).
- Replié : `LocPerimetre()`.
- Total HELORA toujours en bas.

**Panneau, selon `gLocNav`** (groupe, site ou bloc)
- Titre et sous-titre.
- « Ouvrir la coupe » (site ou bloc) et la croix pour remonter d'un niveau.
- Quatre chiffres : locaux, surface connue, remplissage, calcul des totaux.
- Onglets :
  - groupe : Sites · Risques · À corriger · Changements ;
  - site : Blocs · Risques · À corriger · Services · Changements ;
  - bloc : Étages · Risques · À corriger · Changements.

**Vues du panneau**
- **Lieux** (sites, blocs ou étages, une seule galerie).
  - Colonnes : locaux, surface connue n/N, remplissage, puis amiante, produits dangereux, RX, protection incendie (« 1 sur 2 », « vide », « 0 sur 382 » et « à confirmer », « aucun degré »).
  - Clic sur un site : ses blocs.
  - Clic sur un bloc : **`Scr_Coupe`**, bloc choisi. `gNav` est posé comme le fait `Scr_Site`. L'étage est N00 si le bloc le traverse, sinon le plus haut, comme la coupe le choisit elle-même.
  - Lien « Étages » d'un bloc : ses étages ici. Clic sur un étage : **`Scr_Etage`**.
  - Pied : blocs des Business Units sans local (« F, G, H, L, P, Q, R, U » à Kennedy) et pseudo-blocs hors comptes.
- **Risques**.
  - Amiante, produits dangereux, RX : `Detail` de A (« 3 Oui · 31 Non · 10 385 non renseigné »), nombre, barre de couverture, `Couv`, « à confirmer ».
  - Protection incendie à part : bouclier, « une protection, pas un danger », sans couverture en %.
  - Phrase calculée `LocRisquesPhrase()`, puis la mise en garde `LocAvertRisques`.
- **À corriger**.
  - Groupe : `LocBlocsACorriger()` (CON/T 768, CON/P 356, CHW/C 317…). Site : blocs. Bloc : étages.
  - Colonnes : locaux, sans surface (barre classée), champs à renseigner, amiante sans réponse.
  - Clic : la coupe ou l'étage.
- **Services** (site).
  - `LocServicesCharger()` au premier affichage.
  - Rapprochement `LocServicesRappro().Texte` en tête.
  - Libellés tels qu'encodés, étages, « m² de l'index », cote.
  - En pied : `LocServicesSource()` et « par département : non calculable ».
- **Changements**.
  - `LocJournalCharger()` au premier affichage.
  - `LocChangementsTexte()` en tête.
  - `LocChangements()` : la sécurité et l'existence d'abord, avant → après, motif, auteur, date. Clic : l'étage.
- **Données à vérifier**, en panneau : `colLocDefauts`. Une ligne donne la famille, « calculé à l'ouverture » ou « constat du … », le texte, « L'écran affiche : … » et le nombre. Clic : le lieu, onglet À corriger.
- **Méthode** : `LocMethode`, texte qui défile, puis la mise en garde.

**États**
- Lecture et erreur : panneau d'état, aucun total. En erreur, bouton « Réessayer ».
- **Jamais calculé** : aucun chiffre, pas même 0. C'est corrigé après l'essai de C.
- Site sans local : explication et « Ouvrir la coupe ».

**Point d'entrée**
- Sur `Scr_Pole`, la tuile « Tableau de bord » devient active **pour le métier Locaux seulement** : bord plein, « Tableau de bord des locaux », `LocTuile()`, chevron, surface de clic. Elle mène au groupe.
- Pour les autres métiers, la tuile est inchangée (pointillés, « En préparation »).
- Rien d'autre ne change sur `Scr_Pole`, sauf le rail. Vérifié par `controle_t23b.py` : seuls les contrôles de la tuile diffèrent de v10.

**Rail** : il est piloté par `MenuMetiers`.
- Une ligne `{Cle: "tdblocaux", Titre: "Tableau de bord", Ico: "pilotage", Ordre: 1.5}` est ajoutée, sous Locaux.
- Sur les 16 écrans à rail : hauteur des galeries 384 → 432, et une branche `ThisItem.Cle = "tdblocaux"` qui ouvre `Scr_LocauxTB`.

**Contrôles** : 262 dans `Scr_LocauxTB` (Projets : 321), dont environ 50 d'en-tête, rail, message et voile communs. `Scr_Pole` passe de 78 à 80.

### Liste des contrôles (`ltb_`)
- **Haut** :
  - `lblTitre`, `imgAlerte`, `lblSous`, `lblLu` ;
  - `lblRelire` / `btnRelire` ;
  - `fondVerifier`, `imgVerifier`, `lblVerifier`, `btnVerifier` ;
  - `fondMethode`, `imgMethode`, `lblMethode`, `btnMethode`.
- **Tableau** :
  - `rectTab`, `lblTabH1` à `lblTabH4`, `rectTabSep` ;
  - `galSites` : `rectSiteFond`, `rectSiteBarre`, `rectSiteLigne`, `lblSiteNom`, `lblSiteSous`, `lblSiteN`, `lblSiteBlocs`, `lblSiteM2`, `lblSiteM2N`, `rectSiteJ`, `rectSiteJV`, `lblSitePct`, `lblSitePctN`, `btnSite` ;
  - `rectSansFond`, `lblSans`, `lblSansSous`, `lblSansVoir`, `btnSans` ;
  - `galSans` : `rectVideFond`, `lblVideNom`, `lblVideSous`, `btnVide` ;
  - `lblPerim` ;
  - `rectTotFond`, `rectTotBarre`, `rectTotSep`, `lblTotNom`, `lblTotSous`, `lblTotN`, `lblTotBlocs`, `lblTotM2`, `lblTotM2N`, `rectTotJ`, `rectTotJV`, `lblTotPct`, `lblTotPctN`, `btnTot`.
- **Panneau** :
  - `rectPan`, `lblPanT`, `lblPanS` ;
  - `fondCoupe`, `imgCoupe`, `lblCoupe`, `btnCoupe` ;
  - `imgFermer`, `btnFermer` ;
  - `rectKpiH`, `rectKpiB` ;
  - `galKpi` : `rectKpiSep`, `lblKpiL`, `lblKpiV`, `lblKpiD` ;
  - `galOng` : `lblOng`, `rectOng`, `btnOng` ;
  - `rectOngSep`.
- **Lieux** :
  - `lblLHLieu`, `lblLHN`, `lblLHM2`, `lblLHPct`, `lblLHAm`, `lblLHPd`, `lblLHRx`, `lblLHRf`, `rectLHSep` ;
  - `galLieux` : `rectLieuLigne`, `lblLieu1`, `lblLieu2`, `lblLieuN`, `lblLieuM2`, `lblLieuM2N`, `lblLieuPct`, puis `img`, `lbl` et `lblC` pour Am, Pd et Rx, `lblLieuRf`, `lblLieuRfC`, `lblLieuEt`, `imgLieuSuite`, `btnLieu`, `btnLieuEt` ;
  - `lblLieuxPied1`, `lblLieuxPied2`.
- **Risques** :
  - `lblRisqH` ;
  - `galRisq` : `rectRisqLigne`, `imgRisq`, `lblRisqT`, `lblRisqAC`, `lblRisqD`, `lblRisqC`, `rectRisqP`, `rectRisqB`, `lblRisqN` ;
  - `lblRisqPhrase`, `imgRisqAvert`, `lblRisqAvert`.
- **À corriger** :
  - `lblCorH`, `lblCHLieu`, `lblCHN`, `lblCHSS`, `lblCHCh`, `lblCHAm`, `rectCHSep` ;
  - `galCor` : `rectCorLigne`, `lblCorLieu`, `lblCorN`, `lblCorSS`, `rectCorB`, `lblCorCh`, `lblCorAm`, `imgCorSuite`, `btnCor` ;
  - `lblCorPied`.
- **Services** :
  - `lblServH`, `lblServLire` / `btnServLire`, `lblSHNom`, `lblSHEt`, `lblSHM2`, `rectSHSep` ;
  - `galServ` : `rectServLigne`, `lblServNom`, `lblServEt`, `lblServM2`, `rectServCote`, `rectServA1`, `rectServA2` ;
  - `lblServPied`.
- **Changements** :
  - `lblChgH`, `lblChgLire` / `btnChgLire`, `rectChgSep` ;
  - `galChg` : `rectChgLigne`, `imgChg`, `lblChg1`, `lblChgLe`, `lblChg2`, `imgChgSuite`, `btnChg` ;
  - `lblChgPied`.
- **États** :
  - `lblEtatT`, `lblEtatTx` ;
  - `fondReessayer`, `imgReessayer`, `lblReessayer`, `btnReessayer` ;
  - `lblVideT`, `lblVideTx`.
- **Panneaux ouverts** :
  - `rectOv`, `lblOvT`, `lblOvS`, `imgOvFermer`, `btnOvFermer`, `rectOvSep` ;
  - `galVer` : `rectVerLigne`, `lblVerFam`, `lblVerLe`, `lblVerTx`, `lblVerAff`, `lblVerNb`, `imgVerSuite`, `btnVer` ;
  - `lblMet`.
- **Commun** : `rectMsg`, `lblMsg`, `lblMsgFermer`, l'en-tête (`rectEntete` … `galRes`), le rail (`rectRailFond` … `galRailOuvert`), `imgCharge`, `tmrCharge`.

**Dans chaque galerie, le rectangle cliquable est le dernier enfant.** Seule exception : `btnLieuEt`, cliquable lui aussi, placé après `btnLieu` et hors de sa largeur.

**Ajouts à App.Formulas (B)** :
- `LtbOnglets` (table des onglets par niveau) ;
- `LtbNiveau()` ;
- `LtbVueDe(n, v)` : garde l'onglet d'un site à l'autre, sinon « lieux » ;
- `LtbSiteVide()` ;
- icône `bouclier` ;
- la ligne `tdblocaux` de `MenuMetiers`.

**Variables de contexte** : `locLtbSans` et `locLtbPanneau`, posées dans `OnVisible`. `gLocNav.Vue` prend les valeurs de B : "lieux", "risques", "corriger", "services", "changements".

## 2. Réponses aux avis du tour 3

### M1 (responsable technique, prévention)
| N° | Remarque | Réponse | Où, et pourquoi |
|---|---|---|---|
| 1 | Risques additionnés, RF « à risque » | **Fait** | Plus de tuile « Oui à risque ». Les 3 dangers sont séparés, chacun avec sa couverture. La protection incendie est à part (bouclier, « une protection, pas un danger »), sans couverture en %. `v3_B2`. |
| 2 | Oui / Non / non renseigné perdus | **Fait** | `Detail` de A à chaque niveau (groupe, site, bloc), onglet Risques. Dans les listes, la case vaut « o sur r » ; la phrase complète `Annonce` est dans le nom accessible de la ligne, `Detail` en info-bulle. |
| 3 | Tiret trompeur, « 1 » sans couverture | **Fait** | Plus de tiret. « vide » en italique quand personne n'a répondu, « 1 sur 2 » avec l'icône, « — » seulement quand il n'y a aucun local. `v3_B3` : le bloc A affiche « 1 sur 2 ». |
| 4 | Couverture par site, phrase en dur fausse | **Fait** | Onglet Sites du groupe : une ligne par site, 4 colonnes de risques. Phrase calculée en pied : « … dans 2 sites sur 24 : CHJ, CON. Aucune réponse dans 5 sites… (4 573 locaux) ». `v3_B1`. |
| 5 | CON : 382 « Non » d'origine inconnue | **Fait** | « à confirmer » (A, `Unif`) sur les cases de CON, dans l'onglet Risques, avec une phrase d'explication, et entrée « sécurité » dans Données à vérifier (`v3_B4`, `v3_B5b`, `v3_B9`). La question de l'origine reste pour Anand. |
| 6 | Date du calcul, retard, changements depuis | **Fait** | Date dans le sous-titre, dans la tuile « Calcul des totaux » et en tête des Risques. Alerte si le calcul manque, si les dates sont mêlées, ou s'il n'y a jamais eu de calcul (`v3_B13`, `v3_B14b`). « Au moins n changements… » dans l'onglet Changements. La marge pour la durée du flux est pour A : l'essai de C relève un échec « bord de minuit ». |
| 7 | 2 locaux sans BU | **En partie** | Le constat daté de A est dans Données à vérifier. L'affichage « 10 419 comptés · 2 sans BU » dans le bandeau viendra **plus tard** : il attend que le flux écrive la clé `Locaux.SansBU` (accord d'Anand). |
| 8 | Colonnes de risque par étage | **Fait** | Lien « Étages » sur chaque bloc : les étages, du plus haut au plus bas, avec les mêmes colonnes. Clic sur un étage : `Scr_Etage`. |
| 9 | Liste des locaux d'un risque | **Plus tard** | A publie `LocEtagesAvec(r, oui)` (les seuls étages à relire). La lecture de HEL-ISE par étage et sa liste sont pour le tour 4, quand C aura mesuré. En attendant : bloc → coupe → étage → locaux. |
| 10 | Ce n'est pas l'inventaire | **Fait** | `LocAvertRisques` sous les risques et dans Méthode. |
| 11 | Contrôlé, Surveillé | **Fait (texte)** | La Méthode (A) dit qu'ils ne sont pas comptés et que leur sens est à confirmer. Des colonnes : plus tard, avec l'accord d'Anand. |
| 12 | Valeur « Sans » du RF | **Refusé à l'écran** | Pas de modification de liste sans Anand. L'écran dit « avec un degré / sans valeur » ou « aucun degré », jamais de % de couverture RF. |
| 13 | Blocs sans local | **Fait** | En pied de la liste des blocs : « n blocs des Business Units sans local encodé : … (à inventorier ou hors périmètre) ». NA et TOUS sont hors comptes. Aussi dans Données à vérifier. `v3_B7` (Kennedy). |
| 14 | Changements de sécurité d'abord | **Fait** | `LocChangements` : sécurité et existence d'abord, icône, avant → après, motif, auteur, date. Clic : l'étage. Heloise : plus tard (A). |
| 15 | Index par service sans mention | **Fait** | L'onglet Services affiche d'abord le rapprochement (m² de l'index contre les BU, écart), puis la source et sa limite. Colonne « m² de l'index ». Le N de l'index n'est jamais affiché. |
| 16 | Pistes de visite | **Plus tard** | Le croisement de l'index avec les réponses est un calcul de A (mots-clés en formule nommée). Rien dans ce tour. |
| 17 | Données à vérifier et Méthode figées à T19 | **Fait** | Les deux viennent de A : calculées à l'ouverture, ou constats avec leur date. Plus aucune phrase de T19. `v3_B9`, `v3_B10`. |

### M2 (patrimoine, qualité des données)
| N° | Remarque | Réponse | Où, et pourquoi |
|---|---|---|---|
| 1 | Table de vérité vide ≠ 0 | **Fait** | Codée par A, appliquée partout par B : « aucun local existant », « surface non renseignée », « x m² connus », « sans objet », « vide », « aucun degré ». Jamais calculé : aucun chiffre, pas même 0. Plus de « aucune surface ». |
| 2 | Phrases devenues fausses | **Fait** | Chaque phrase de constat vient de A (calculée) ou porte sa date. L'essai de C le vérifie : aucun total ni date du relevé écrit en dur dans B. |
| 3 | Liste « À corriger » | **Fait** | Onglet À corriger. Groupe : les blocs triés (CON/T, CON/P, CHW/C, CHW/B, CON/A, CHJ/N en tête, `v3_B6`). Site : blocs. Bloc : étages. Clic : la coupe ou l'étage. La colonne « à qui » viendra **plus tard** : les familles de correction sont à valider par Anand. |
| 4 | CHW et CON, deux chantiers | **En partie** | Surface connue avec n/N partout, fraction « 7 248 / 10 419 locaux mesurés » dans le bandeau. Données à vérifier sépare CHW (inventaire entier) et CON (métré, import à vérifier). Aucune extrapolation. La barre de couverture de surface dans le tableau est **refusée** : une seule jauge par ligne, celle du remplissage, sinon deux barres se disputent la ligne ; la fraction n/N est écrite. |
| 5 | Blocs sans n/N ni remplissage | **Fait** | Colonnes surface (m² et n/N) et remplissage (%, r/a en info-bulle et dans le nom accessible), par bloc et par étage. |
| 6 | Pseudo-blocs NA et TOUS | **Fait** | Hors des listes et des comptes (A), cités en pied. |
| 7 | Blocs réels sans local | **Fait** | Voir M1-13. |
| 8 | 2 locaux sans BU | **En partie** | Voir M1-7. |
| 9 | Méthode identique au flux, plafond, reste à faire | **Fait** | `LocMethode` de A, mot pour mot, avec le plafond (sans lit ni fauteuil, 100 % impossible). Reste à faire en nombre : « 167 116 champs à renseigner » (À corriger) et la fraction des champs. |
| 10 | Détail champ par champ | **Plus tard** | A publie `LocChamps` (4 champs connus et « autres »). L'onglet « Remplissage » (5 lignes) est proposé au tour 4 : nombre de contrôles et place. |
| 11 | Valeurs posées en masse | **Fait** | A calcule `unif` et `cases` ; B affiche « à confirmer » et Données à vérifier. |
| 12 | Index non rapproché | **Fait** | Rapprochement en tête (a) ; N de l'index jamais montré (b). La réécriture de l'index par le flux (c) est à décider par Anand. |
| 13 | Libellés de services | **En partie** | Libellés tels qu'encodés, sans fusion, avec le nombre d'étages. Le « dictionnaire des libellés » et le repère des bouche-trous viendront plus tard. |
| 14 | 24 sites sur 103 | **Fait** | `LocPerimetre()` sous le tableau : « 24 sites structurés… ; Liste des sites : 103 sites actifs ». La liste par pôle des sites sans BU viendra plus tard (pas au contrat). |
| 15 | Fraîcheur, changements depuis | **Fait** | Voir M1-6 et M1-14. Les demandes Heloise sans site viendront plus tard (A). |
| 16 | Arrondis | **Fait** | Par A : sommes brutes, arrondi à l'affichage, dit dans Méthode (« Surfaces »). |
| 17 | Ordre des étages | **Fait** | `LocEtages` va du plus haut au plus bas, niveaux illisibles à la fin. « Rez-de-chaussée », « niveau illisible ». Étage sans local : « — » et « aucun local existant ». |
| 18 | Atouts à garder | **Gardés** | n/N, sans objet, couverture, parcours groupe → site → bloc → étage, département dit non calculable. |

## 3. Contrôles faits
- **`python3 -B rounds/T23/B/controle_t23b.py` → « Résultat : OK »**. Il couvre :
  - `verif_studio` sur `Scr_LocauxTB`, `Scr_Pole` et App.Formulas : **OK** ;
  - sur toute l'appli : **2 écarts hérités de v10** (`cou_galEtages` dans `Scr_Coupe`), aucun nouveau ;
  - les 2 802 propriétés de B (écran et retouches de `Scr_Pole`) se lisent avec l'analyseur `pfx` ; « = » partout, jamais « == » ;
  - 2 782 noms de contrôles, uniques ; `ltb_` seulement dans `Scr_LocauxTB` ;
  - les variables de contexte lues sont posées dans `OnVisible` ;
  - aucun `ForAll(Sequence(CountRows…))`, aucun `SetFocus` ; aucune source SharePoint lue par B, hors la recherche commune de l'en-tête ;
  - 47 noms de A employés, tous publiés ; aucun total en dur ;
  - simulation :
    - clic sur le bloc A de Jolimont : `Scr_Coupe`, `gNav` = PO1 / CHJ / A / N00 ;
    - « Étages » : 12 lignes ; clic sur un étage : `Scr_Etage` ;
    - tuile de `Scr_Pole` : groupe ; rail : 9 entrées, « Tableau de bord » ouvre l'écran ;
    - CON « à confirmer » ; Kennedy : blocs sans local cités.
- **Essai de C** (`essai_t23.py`, rien écrit chez C) :
  - au premier passage : **1 échec « À B »**. En « calcul absent », le panneau disait « 0 locaux existants ». **Corrigé** : `CHIF` = liste lue **et** au moins une date de calcul ;
  - au dernier passage : **0 échec À B** ; 2 échecs « À A » (`LocStatut` en calcul absent ; bord de minuit) ;
  - 4 avertissements B, non bloquants :
    - `LookUp` de la ville par ligne de site (demande D6 à A) ;
    - `AddColumns` dans 3 `Items`, calculés une fois par affichage, 18 lignes au plus (D8 facultative).
- **Maquettes** : 21 états rendus depuis le YAML ; débordements mesurés : 0 ; toutes regardées.

| PNG | État |
|---|---|
| `v3_B1_groupe_sites_sombre`, `v3_B1b_…clair` | Groupe, onglet Sites (vue par défaut) |
| `v3_B2_groupe_risques_sombre`, `v3_B2b_…clair` | Risques du groupe |
| `v3_B3_jolimont_blocs_sombre`, `v3_B3b_…clair` | Jolimont, blocs |
| `v3_B4_constantinople_blocs_sombre`, `v3_B5b_constantinople_risques_clair` | CON, « à confirmer » |
| `v3_B5_jolimont_risques_sombre` | Risques d'un site |
| `v3_B6_groupe_a_corriger_sombre`, `v3_B6b_jolimont_a_corriger_clair` | À corriger |
| `v3_B7_kennedy_blocs_clair` | 8 blocs sans local cités |
| `v3_B8_site_sans_local_bui_sombre` | Site sans local, liste dépliée |
| `v3_B9_donnees_a_verifier_sombre`, `v3_B10_methode_clair` | Panneaux |
| `v3_B11_jolimont_services_avant_lecture_sombre` | Services, avant la lecture de l'index |
| `v3_B12_groupe_changements_journal_vide_simule_clair` | Journal vide (simulé) |
| `v3_B13_calcul_de_la_nuit_manquant_sombre`, `v3_B14_lecture_impossible_sombre`, `v3_B14b_jamais_calcule_clair` | États |
| `v3_B15_point_entree_choix_du_pole_sombre` | Tuile active et rail |

**Ce que la simulation suppose** (dit dans `rendu_t23b.py`) :
- Le fichier ne donne que des sommes par bloc : chaque bloc les reçoit sur sa première ligne d'étage. C'est pourquoi aucune vue d'étage n'est rendue.
- Date du calcul : heure de Bruxelles, comme le connecteur la donne à Power Apps.
- Liste des sites : noms et villes du relevé du 8/12, ID simulés ; les 55 sites du pôle 7 sont des lignes simulées (seul leur nombre est réel).
- Index de recherche : pas de copie réelle dans le dépôt. Il n'est donc pas lu dans les maquettes, et aucun m² par service n'est inventé.
- Police : Inter (Segoe UI absente ici), un peu plus large.

## 4. Demandes

**À A** (`DEMANDES_A.md`) : D0 à D3 et D5 sont faits dans le contrat v2. Restent :
- D6 : `Ville` dans les lignes de site ;
- D7 : `NbEtages` d'un site compte la ligne « NA » (KEN 60 au lieu de 59, BUI 12 au lieu de 11) ;
- D8 (facultatif) : risques précalculés par ligne ;
- au tour 4 : lecture des locaux d'un risque (`LocEtagesAvec`) et onglet Remplissage (`LocChamps`).

**À C** :
1. Coller ensemble App.Formulas et **les 16 écrans à rail**.
   - La ligne `tdblocaux` de `MenuMetiers` change tous les rails.
   - Un écran non recollé garde des galeries de 384 px, qui cachent la 9e entrée (Éléments).
   - Son clic sur « Tableau de bord » affiche « en préparation ».
2. Ajouter à `verif_studio` ou à l'essai un contrôle « `==` en tête de propriété ». J'en ai eu 4 (`Size: ==If(…)`), que `verif_studio` ne voyait pas. Corrigés.
3. Dans Studio :
   - actualiser la source « Helora - Business Units » (A) ;
   - vérifier le parcours clavier, le label `Overflow.Scroll` de Méthode et les deux galeries horizontales (chiffres, onglets) ;
   - mesurer l'ouverture et le premier clic sur Services et sur Changements.

**Questions pour Anand** (reprises des experts) :
- origine des 382 réponses de CON ;
- valeur « Sans » du RF ;
- sens de Contrôlé et Surveillé ;
- clé `Locaux.SansBU` écrite par le flux ;
- blocs sans local : à inventorier, ou hors périmètre ?

## Résumé (10 lignes)
1. `t23_b.py` génère `Scr_LocauxTB` (262 contrôles, préfixe `ltb_`) dans la grille Projets : tableau des sites à gauche, détail à droite, sombre et clair.
2. Il lit seulement les 47 noms publiés par A (contrat v2) ; `gLocNav` remplace `gLoc`, qui existait déjà dans v10 (demande D0, faite par A).
3. Parcours : groupe → site → bloc. Clic sur un bloc : la coupe existante, bloc choisi. « Étages » : les étages ici ; clic sur un étage : l'écran Étage.
4. Risques : Oui / Non / non renseigné, couverture, « vide » au lieu du tiret, protection incendie à part, « à confirmer » pour CON.
5. Surface : m² connus et n/N par site, bloc et étage. Par service : index rapproché des BU, lu au premier clic, source et limite dites.
6. À corriger : les blocs triés par locaux sans surface. Changements : journal depuis le calcul, sécurité d'abord. Données à vérifier et Méthode : de A.
7. Fraîcheur : date du calcul en tête et alerte si elle manque. Jamais calculé : aucun chiffre, pas même 0 (corrigé après l'essai de C).
8. Point d'entrée : tuile active sur `Scr_Pole` pour Locaux seulement, et entrée « Tableau de bord » du rail (`MenuMetiers`, 16 écrans retouchés).
9. Contrôles : `verif_studio` OK (2 écarts hérités de v10) ; `controle_t23b.py` OK ; essai de C, 0 échec à B ; 21 maquettes, 0 débordement.
10. M1 et M2 : 26 remarques faites, 4 en partie, 3 plus tard, 1 refusée (plus un refus partiel), chacune avec sa raison. Demandes ouvertes : A (D6 à D8), C (collage des 16 rails, contrôle « == », essais dans Studio).
