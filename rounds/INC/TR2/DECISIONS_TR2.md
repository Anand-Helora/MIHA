# INC TR2 — Arbitrage des trois tables ECC et contenu de la proposition 2 (Claude, 12/12/2026, 13 h 20)

Sources : `T1_A_terrain.md`, `T1_B_donnees.md`, `T1_C_ux.md` (tour 1), `CHALLENGE.md`, `T2_*.md` (tour 2, réponses au challenge et
positions croisées), relevés complémentaires de `DONNEES_MAQUETTE.md` (13 h 05 et 13 h 10).

## Ce que le challenge a changé
- **« Relevé de juin 2026 » était une inférence** (objection B3, admise par les trois tables, confirmée par le relevé de 13 h 10) :
  les 296 fiches ont toutes été créées le 10/06/2026 ; la date de la visite n'est encodée nulle part. Partout : « fiches créées le
  10/06/2026 · date de la visite non encodée » ; « statut encodé » au lieu de « au relevé ».
- **« 15/19 » se lisait comme une date** (C1) : la case porte le chiffre seul, le nombre à traiter ; « Ok » en gris si tout est Ok ;
  le total va au panneau et au nom accessible.
- **Pas de 4e signe « non lu » par case** (B1) : la grille est remplacée par un bandeau Alerte avec Réessayer, comme l'Env.
- **Pas de soustraction des fiches de test** (B2) : une seule règle (L.9), tout compter et nommer la part de test sur la même ligne.

## Décisions (proposition 2)
1. **Coupe** : titre visible « Coupe de CHJ · extincteurs » et « 172 à traiter sur 296 fiches » ; consigne de clic ; chiffre seul ;
   fond orange = au moins un disparu (10 étages) ; contour orange 2 px = Nok sans disparu (41) ; « Ok » gris (12) ; hachures = aucune
   fiche (54) ; blocs dans l'ordre de l'Env (`Sort(Bloc)` : A, Add, AdG…), noms en pied (C4 vérifié).
2. **Panneau par défaut de la coupe** : deux listes courtes, ordre écrit, chaque ligne cliquable (chemin clavier) : « Disparus »
   (EC/N00 9, EBT/N00 4, A/S-3 2, puis 7 étages à 1) et « Nok expirés » (A/S-3 13, C/S-1 11, CU/S-1 6, puis…). Retenu contre un
   classement unique (A) : un seul tri cache C/S-1.
3. **Source non lue** : bandeau Alerte qui remplace la grille ou la liste, Réessayer ; Imprimer désactivé tant que la lecture n'est pas
   complète (garde 2 000 comprise). Planche dédiée.
4. **Comptage** : « 4 426 locaux existants, dont 2 fiches de test » ; « Locaux RF : 67, dont 2 fiches de test » ; à l'étage A/N00
   « 68 locaux existants, dont 3 fiches de test (1 sans ligne d'étage) ». Produits dangereux et RX : « aucun « Oui » hors fiches de test ».
5. **Plans** : V1 = bouton qui ouvre le dossier ; tuiles sans nombre : « dossier Évacuation connu, non lu par MIHA » (CHN, CHW), « dossier
   sans plan, constaté le 12/12/2026 hors MIHA » (CHJ), « aucun dossier connu » (autres). Deux planches, chacune depuis son site : Plans · CHJ
   (V1) et Plans · CHN (V2, liste lue par un flux : « 68 PDF · lus le … »). Verbe tranché : « constaté hors MIHA » (A) ; « relevé » est
   réservé au terrain (C), « lu » à MIHA (B).
6. **Étage** : un écran, galerie et panneau partagés entre onglets (B5, environ 60 contrôles estimés). Planche Extincteurs sur A/S-3
   (19 fiches relevées à 13 h 10 : disparus, Nok, Ok, 6 extincteurs au local 8) ; planche Locaux sur A/N00 (RF).
7. **Feuille de tournée** : un écran A4 fond blanc, portée étage ou bloc (pas le site), tri étage › local, ordre écrit en tête, code
   complet, statut encodé et motif ; étages sans fiche « à vérifier sur place » ; date de création des fiches. Planche : bloc A, page 1.
   Lignes par page : à mesurer dans Studio (Scr_HistA4 en met 9).
8. **Qui appeler** : noms, fonction et contact tels qu'encodés dans la Liste des sites, sur la carte d'identité (H.9, minimisation : ces
   champs seulement ; aucun nom de l'équipe d'intervention). La coupe montre les fonctions renseignées et ouvre la carte.
9. **Signes d'absence de l'Env** (décision Env 8) : hachures pour une surface, texte gris pour un mot, bandeau pour un écran, « — » pour
   « sans objet ». Plus d'encadrés en tirets pour l'absence. « Sans donnée réelle » en texte gris dans la barre d'onglets.
10. **Appli et maquette séparées** : les annotations sortent des planches (notes « Spécification » du canevas) ; dans l'appli, un bouton
    « Sources et définitions ». Onglets avec leur unité (« Extincteurs · 296 fiches »).
11. **Modifications de listes proposées à Anand** (P1 à P7, dont la date de visite) : planche du canevas, aucune faite.

## Questions pour Anand
1. Les 296 fiches d'extincteurs ont-elles été saisies sur place ? Quand et par qui (date de la visite) ?
2. Plans : V1 seulement, ou V2 (flux de lecture, ou types PRISME « Plan d'évacuation ») ?
3. Fiches de test : valider la liste, et les passer en « Existe = Non » (J.3) avant la mise en service ?
4. Hydrants (dévidoirs ou bornes), centrales (quelle source), sens du degré RF et de « Statut Evac ».
5. Modifications de listes P1 à P7 : lesquelles accepter ?

## Contrôle distinct (CONTROLE_P2.md) : accepté avec corrections, appliquées et republiées le 12/12 à 13 h 15
- Chiffres de fond recalculés exacts (172, cases 10/41/12/54, listes du panneau, A/S-3, tournée de 35 lignes, A/N00, CHN).
- Corrigé : 293 fiches (et non 294) jamais modifiées depuis le 10/06 ; « expiré, percuté » ; « aucun motif visible » ; heures de lecture
  retirées là où la source n'en donne pas ; tuile CHJ « constaté hors MIHA » ; V1 de CHJ sans nombre ; « (1 sans ligne d'étage) » ;
  photos en cadre neutre « lue à l'ouverture » ; consigne de la coupe ; onglets qui ne changent plus d'étage ; annotations V1 / V2 et
  lignes par page passées en notes ; « Page 1 » ; « Constats à reporter » retiré ; planche des listes reformulée ; onglets sans nombre ;
  scénario « non lu » sans heure ; villes et « 8 sites » sourcés (DONNEES_MAQUETTE).
- Décision 9 précisée (non changée) : une surface sans donnée = hachures avec contour en tirets #5E7C7F (au-dessus de 3:1, table C).

## Icônes (demande d'Anand du 12/12 à 13 h 18 : « ça manque d'icônes »)
- Jeu de 46 icônes au format de l'appli (Ico2C : grille 24, trait 1,5, deux tracés trait et accent, aucun remplissage).
  13 reprises sans changement (Emblemes incendie et locaux ; IcoTab ; Icones2C x_imprimer, r_identite, cadenas), 33 nouvelles ou complétées.
- Accent orange de l'appli sur le seul détail qui compte (chemin d'évacuation, sorties de l'hydrant, voyants, flamme RF, étage choisi).
  Statuts en une couleur ; sans donnée en gris dans un contour en tirets (décision Env 8 inchangée).
- Choix du site : CHJ, seul site avec des fiches, en carte large avec une barre des statuts (mêmes signes que la coupe).
- Coupe : repère « disparu » dans les cases en plus de la couleur ; ligne de sol marquée.
- Planche « Jeu d'icônes » ajoutée sur la page Proposition 2. Fichier prêt à coller : maquette/inc/icones/IconesInc.fr.pfx (non collé dans Studio).
- Aucun chiffre ni libellé validé n'a changé, sauf le bandeau : « 293 sur 296 jamais modifiées depuis » (place).
