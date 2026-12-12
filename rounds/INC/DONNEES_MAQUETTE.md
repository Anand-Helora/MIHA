# INC — Données pour la maquette (relevé du 12/12/2026, 12 h 15 à 12 h 45, lecture seule)

Complète `DONNEES.md`. Fichier de données : `maquette/chj_etages.json` (119 étages de Jolimont).

## Totaux par site (Helora - Business Units, colonnes MIHA_*, calculées le 12/12/2026 à 00 h, Bruxelles)
- Seul **CHJ** a des valeurs incendie : 119 étages, 4 426 locaux existants, **67 locaux RF**, produits dangereux 1 Oui sur
  1 renseigné, RX 1 Oui sur 1 renseigné.
- Tous les autres sites (KEN 892 locaux, CHN 1 436, CON 1 420, CHL 1 009, CHW 719, CHT 517, et les 17 sites sans locaux
  encodés) : RF 0, produits dangereux 0 renseigné, RX 0 renseigné.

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
