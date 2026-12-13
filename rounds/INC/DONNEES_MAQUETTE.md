# INC — Données pour la maquette (relevé du 12/12/2026, 12 h 15 à 12 h 45, lecture seule)

Complète `DONNEES.md`. Fichier de données : `maquette/chj_etages.json` (119 étages de Jolimont).

## Totaux par site (Helora - Business Units, colonnes MIHA_*, calculées le 12/12/2026 à 00 h, Bruxelles)
- Seul **CHJ** a des valeurs incendie : 119 étages, 4 426 locaux existants, **67 locaux RF**, produits dangereux 1 Oui sur
  1 renseigné, RX 1 Oui sur 1 renseigné.
- Tous les autres sites (KEN 892 locaux, CHN 1 436, CON 1 420, CHL 1 009, CHW 719, CHT 517, et les 17 sites sans locaux
  encodés) : RF 0, produits dangereux 0 renseigné, RX 0 renseigné.

## Relevé complémentaire (12/12/2026, 13 h 05, après le contrôle)
- **CHJ/PKG/S-2/011 « Compacteur 1 »** (ID 59006, Existe = Oui, BU texte CHJ/PKG/S-2 sans ligne dans Helora - Business Units,
  modifié le 08/12/2026) : RF 30, produits dangereux Non, RX Non. C'est la 3e réponse produits dangereux de DONNEES.md et la 69e fiche
  RF. Même trio « Non / Non / 30 » que 001.1 « TEST » et que les 382 fiches de CON vidées le 10/12 (origine inconnue, J.2) :
  **à confirmer**. Hors coupe (étage absent des BU).
- Noms exacts lus dans HEL-ISE pour CHJ/A/N00 (tels qu'encodés, fautes comprises) : 005 logette ; 006, 007, 008 « ascenceur » ;
  009 gaine technique ; 010 palier escalier ; 011 escalier ; 012 gaine technique ; 013 couloir ; 014 gaine technique ; 015 salle
  d'attente USI ; 016 gaine technique ; 017 lits ; 018 « gainte technique » ; 019 sanitaire ; 020, 021 « gainte technique » ; 022 sas
  accès USI ; 023 douche 8 - débarras ; 024 toilette ; 025 sanitaire ; 026 gaine technique ; 027 utility propre ; 028 couloir ;
  029 utility sale ; 030 déchocage ; 031 gaine technique ; 032 lits ; 033 gaine technique ; 034 chambre assistant ; 035 escalier.
- Commentaire des extincteurs : 295 fiches vides ; seule CHJ/A/08/09/EXTIN03 en a un (« test de commentaires »). Photos (Picture,
  Photo_Benor) : non relevées.
- Villes des sites : Liste des sites (relevé du 12/12, colonne ville) ; HDN : 4 étages, 0 local existant dans les totaux.

## Attention : produits dangereux et RX
Le seul « Oui » produits dangereux et le seul « Oui » RX de tout le groupe sont sur **CHJ/A/N00/001, nom « test »**, une fiche
de test (DECISIONS J.3). Les deux « Non » sont sur CHJ/A/N00/001.1 « TEST » (sans ligne BU). **Aucune donnée réelle de produits
dangereux ni de RX n'existe aujourd'hui.**

## Jolimont par étage (chj_etages.json)
- 63 étages ont au moins un extincteur ; 56 n'en ont aucun relevé (dont F, G, H, M, N, T entiers, et Add, EG, P, S, V, ZL).
- Totaux vérifiés : 296 extincteurs = Ok 124 + Nok expirés 121 + Nok autre motif 29 + disparus 22.
- Étages les plus chargés en défauts : A/S-3 (19 : 13 Nok expirés, 2 disparus), C/S-1 (15 : 11 Nok expirés), EC/N00
  (11 : 9 disparus), EBT/S-2 (11 : 5 Nok expirés), B/S-1 (12 : 2 expirés, 4 Nok autre).
- RF : A/N00 36 locaux, D/N01 31 locaux. Partout ailleurs 0.

## Étage de démonstration CHJ/A/N00 (HEL-ISE, 68 fiches « Oui », 67 avec BU)
- RF renseigné sur 37 fiches « Oui » :
  - 001 « test » (Couloir, 30, produits dangereux Oui, RX Oui, 87,1 m², modifié le 11/12/2026) — **fiche de test** ;
  - 002 « TEST » (Ascenseur, 30, 6,5 m², 11/12/2026) — **fiche de test** ;
  - 001.1 « TEST » (30, produits dangereux Non, RX Non, 08/12/2026) — **fiche de test, sans BU** ;
  - 003 asc (Ascenseur, 90, 6,5 m², 12/05/2026) ; 004 sas ascenseur (Couloir, 120, 41,2 m², 12/05/2026) ;
  - 036 à 067 : RF 60, saisis le 17/03/2025 (escalier, gaines techniques, lits, chambre 8, sas chambre 8, bureau chef
    inf., cyber café, bureau infirmier, bureau secrétariat, bureau archives et machine RX, sanitaire, lits 5 à 7, réserve,
    salle des familles ; 059 à 067 nommés « NA »).
- Sans RF : 005 à 035 (logette, ascenseurs, gaines, palier et escalier, couloirs, salle d'attente USI, lits, sanitaires,
  sas accès USI, douche 8 - débarras, toilette, utility propre, utility sale, déchocage, chambre assistant).
- Remarque SIPP probable : le local 048 s'appelle « bureau archives et machine RX » mais la colonne RX est vide.
- Extincteurs (4, tous Nok) :
  - CHJ/A/00/004/EXTIN01 : local 4, Mousse, Standard, Nok, non expiré, Benor et cartouche inconnus (modifié le 09/12/2026) ;
  - CHJ/A/00/004/EXTIN02 : local 4, Mousse, Standard, Nok, non expiré, Benor illisible, cartouche lisible (10/06/2026) ;
  - CHJ/A/00/013/EXTIN03 : local 13, CO2, Standard, Nok, expiré (10/06/2026) ;
  - CHJ/A/00/028/EXTIN04 : local 28, CO2, Standard, Nok, expiré (10/06/2026).

## CHJ/A/S-3 (19 extincteurs, extrait)
EXTIN08 et EXTIN10 local 1 Poudre (Fury / Standard) Nok expirés ; local 8 : EXTIN01 CO2 Ok, EXTIN02 Poudre Fury Nok expiré,
EXTIN03 Poudre disparu, EXTIN04 Poudre Fury Nok expiré, EXTIN05 « À vérifier » Ok, EXTIN06 « À vérifier » disparu ; …

## Plans d'évacuation (bibliothèque Interne, Existant/Sources/Maintenance/00 - Documentation)
- **CHJ** (« 09 - Evacuation ») : sous-dossiers par bloc et par étage, mais **39 fichiers qui sont tous des journaux AutoCAD**
  (plot.log, debug.log, acad.err). **Aucun plan d'évacuation utilisable.**
- **CHN** (« 09 - Evacuation ») : 68 PDF, par bloc (A 30, B 12, D 8, C 7, S 9, E 2), nommés « CHN_EVAC_C_+1 vue1 », etc.
- **CHW** (« 06 - Evacuation ») : 37 PDF nommés par zone (« Plan d'évacuation B2 vs SS », « … dialyse INT », « … A0 accueil »…).
- **Péronnes** (Pôle 5) : 4 PDF ; **Régie** (Pôle 5) : 6 PDF.
- Date des fichiers : 11/12/2024 pour tous (date de dépôt dans SharePoint, pas date du plan). La date du plan n'est pas connue.

## Liste des sites (7 CHU)
- CHJ, CHN, CHT, CHL, CHW, CON, KEN : Responsable Prévention, Responsable Sécurité et Référent Signalisation renseignés.
- « Statut Evac » : CHN Ok et CHT Ok (06/04/2025) ; CHJ, CHL, CHW, CON, KEN vides. (CHN a 68 plans, CHW 37 mais un statut
  vide : le sens de la colonne reste inconnu.)

## Hydrants (HEL-Hydrants) : 2 fiches d'essai à CHJ/D/N01 (locaux 03 et 14). Centrales incendie : aucune source.

## Relevé complémentaire 2 (12/12/2026, 13 h 10, pour la proposition 2)
- **Dates des fiches d'extincteurs** : les 296 ont été **créées le même jour, le 10/06/2026** (import en une fois). La date de la
  visite sur le terrain n'est encodée nulle part : « relevé de juin 2026 » était une inférence ; écrire « fiches créées le 10/06/2026 ».
  Modifiées depuis : 293 le 10/06, 1 le 11/06, 1 le 20/10 (CHJ/A/08/09/EXTIN03, valeurs d'essai), 1 le 09/12 (CHJ/A/00/004/EXTIN01).
- **Bloc A de CHJ complet** : `maquette/chj_blocA_extincteurs.json` (68 extincteurs, 12 étages : 4 disparus, 31 Nok, 33 Ok ; noms des
  locaux lus dans HEL-ISE). 3 extincteurs sont dans un local marqué « Existe = Non » : N04/039 « couloir 2 », N07/086 « gaine
  technique », S-1/058 « couloir ». Le Nok sans motif visible est CHJ/A/-2/24/EXTIN06 (Mousse, local S-2/024 « Circulation B »).
- **Liste des sites, CHJ** : nom complet « CHU HELORA - Hôpital de La Louvière - Site Jolimont » ; Responsable Prévention, Responsable
  Sécurité, Référent Signalisation, Responsables de site (2) et Responsable Maintenance renseignés (noms lus, non recopiés ici).
- Villes (Liste des sites, colonne ville, lue le 12/12/2026 vers 12 h 45) : CHJ La Louvière, CHN Nivelles, CHT Tubize, CHL Lobbes,
  CHW Boussu, CON Mons, KEN Mons. Sites du Pôle hospitalier avec des étages dans Helora - Business Units : 8 (CHJ, KEN, CHN, CHL, CHW,
  CON, CHT, HDN ; même relevé que les totaux de nuit, DONNEES_MAQUETTE en tête et rounds/ENV/DONNEES.md).

- **Locaux 001 à 012 de CHJ/A/N08** (P6), noms tels que l'étage les affiche dans Studio le 13/12/2026 (liste des locaux HEL-ISE, « existe » = oui) : 001 plateforme techni… (coupé à l'affichage), 002 sas, 003 local HVAC, 004 machinerie ascens… (coupé), 005 sas escalier, 006 NA, 007 gainte technique, 008 hvac, 009 couloir, 010 Local ascenseur, 011 couloir vestiaire, 012 local parents. 86 locaux existants à cet étage.
