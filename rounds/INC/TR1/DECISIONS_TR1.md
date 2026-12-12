# INC TR1 — Décisions de la table ronde Sécurité incendie (12/12/2026, arbitrage de Claude)

Cadre : DECISIONS M (lecture seule ; plans d'évacuation, hydrants, extincteurs, centrales ; locaux avec RF, produits dangereux, RX).
Intervenants réellement lancés : 3 équipes en passe 1 (A métier SIPP, B données et Power Apps, C ergonomie et design), puis
3 critiques croisées (A sur C, B sur A, C sur B). Contrôle distinct : lancé sur la maquette (voir CONTROLE.md).

## Écrans de la maquette (5 planches)
1. **Choix du site (PO1), vue incendie** : 8 tuiles (sites avec étages) ; panneau « En 10 secondes » pour la direction.
2. **Coupe de CHJ, couche Extincteurs** (couche par défaut, filtre « Tout ») ; étage A/S-3 sélectionné.
3. **Étage CHJ/A/N00, onglet Extincteurs** : liste « à traiter », fiche EXTIN01 en panneau (pas d'écran de plus, B).
4. **Étage CHJ/A/N00, onglet Locaux : RF, produits dangereux, RX** : fiche du local 004.
5. **Plans d'évacuation** : ce que fait la V1 (bouton qui ouvre le dossier) et, à part, la V2 (liste des PDF), exemple CHN.

## Décisions
1. **Onglets** : 3 onglets actifs, une seule couche à la fois (C, A) : Extincteurs · Locaux : RF, produits dangereux, RX ·
   Plans d'évacuation. Hydrants et centrales : un encadré non cliquable à droite des onglets (B, C), « Sans donnée réelle ».
   L'onglet Plans est gardé malgré A (Anand veut voir les plans) ; il ouvre le dossier du site, ce n'est pas une couche de la coupe.
2. **Coupe** (A sur C) : chiffre « à traiter / relevés » (à traiter = disparus + Nok) ; tous Ok : « Ok/n » en gris.
   Fond orange plein dès qu'un extincteur a disparu (10 étages) ; contour orange 2 px pour un Nok sans disparu (41) ; contour
   neutre si tout est Ok (12) ; hachures et tirets #5E7C7F si aucune fiche (54). 10 + 41 + 12 = 63 étages relevés sur 117.
3. **Filtres** aux unités séparées (A) : Extincteurs (disparus 22, Nok expirés 121, Nok autre motif 29) | Étages sans fiche 54.
4. **Fiches de test** (B, A, C) : exclues des comptes sans signe sur la coupe ; à l'étage, groupe replié en fin de liste
   « 3 fiches de test exclues des comptes : A/N00/001, 002 et 001.1 ». Une liste validée par Anand (`IncEssais`), pas une règle sur
   le nom. EXTIN03 de A/N08 reste compté : « statut réel ; dates et commentaire saisis pour essai, non affichés ».
5. **Chiffres** (B) : 117 étages réels (NA et TOUS exclus) ; 12 blocs non relevés (Add, EG compris) ; RF : 65 locaux réels
   (67 dans les totaux de nuit, dont 2 tests) ; A/N00 : 65 locaux, 34 avec un degré RF, 4 extincteurs.
6. **Plans** (C sur B) : V1 = bouton « Ouvrir le dossier Évacuation dans SharePoint (nouvel onglet) » et « MIHA ne lit pas ce
   dossier. Au relevé du 12/12/2026 : 68 PDF » ; la liste des PDF est montrée à part, titrée V2 (flux de lecture ou index de
   nuit : accord d'Anand, G.6, K.8). CHJ : « dossier présent, sans plan : 39 fichiers, tous des journaux AutoCAD ». Autres sites :
   « aucun plan dans 00 - Documentation » (des plans existent dans des dossiers de projets). « Statut Evac » et « type PRISME »
   retirés de l'écran (A) ; sur la carte d'identité : « Statut évacuation : non affiché, sens à fixer par le SIPP » (C).
7. **Fraîcheur** (C) : une bande par onglet, le fait d'abord, la date technique ensuite ; quatre verbes jamais mélangés :
   relevé (terrain), modifiée (fiche), lu (MIHA), compté (nuit). « Lecture seule : MIHA consulte, n'écrit rien » toujours à droite.
8. **Vocabulaire** (A, C) : « Nok · motif non renseigné » ; « aucune fiche réelle d'hydrant ni de dévidoir » ; disparu :
   « — (sans objet : appareil disparu) » pour l'état physique ; jamais conforme, à jour, état actuel, 0 extincteur, RF 0.
   Légende : « Non relevé = aucune fiche, pas « aucun extincteur ». » ; « Un nombre relevé ne dit pas que l'étage est complet. »
9. **Direction en 10 secondes** (B, A) : « 1 CHU relevé sur 7, 1 site sur 103 actifs » ; « CHJ, 296 fiches au relevé de juin
   2026 : 22 disparus, 150 Nok dont 121 expirés, 124 Ok » ; plans trouvés à CHN, CHW, Péronnes, Régie, aucun à CHJ ;
   hydrants, produits dangereux, RX : aucune donnée réelle ; centrales : aucune source.
10. **Imprimer** : oui (`Print()`). **Exporter** : rien de natif ; question à Anand (B).
11. **R ou BP** (B) : R seulement pour le contrôle par une personne compétente (livre IX) et les plans du dossier d'intervention ;
   le reste (ordre des signaux, centrales, lien plans / PUH) est BP.

## Objection la plus forte restante
Quatre contenus sur six n'ont aucune donnée réelle aujourd'hui (hydrants, centrales, produits dangereux, RX) et les plans
manquent sur le site de démonstration : la maquette montre un module dont la moitié attend ses données.
## Questions pour Anand
1. Liste des fiches de test à exclure (A/N00/001, 002, 001.1 ; dates d'EXTIN03 de A/N08) : à valider.
2. Plans : V1 (bouton) seulement, ou V2 (liste lue par un flux ou un index de nuit, donc une écriture SharePoint) ?
3. HEL-Hydrants : dévidoirs intérieurs ou bornes ? Centrales : quelle source ?
4. Sens du degré RF (paroi, porte, compartiment) et de « Statut Evac ».
5. 103 sites actifs (Liste des sites) ou 97 (L.2) ?
6. Un seul signe « non renseigné » pour l'Environnement et l'Incendie (tirets #5E7C7F, au-dessus de 3:1) ?
7. Export des listes : nécessaire ?

## Contrôle distinct (CONTROLE.md) : accepté avec corrections, corrections appliquées le 12/12 à 12 h 41
- Toutes les cases de la coupe et tous les totaux recalculés justes.
- Corrigé : locaux de CHJ 4 424 (2 fiches de test retirées) ; « aucun plan dans la Documentation » (un plan de CHJ existe dans un dossier
  de projet) ; infobulles sans « 0 locaux » ; onglet Locaux = locaux RF (65 sur la coupe, 34 à l'étage) ; « lu » pour MIHA, « relevé »
  pour le terrain ; légende « aucune ligne d'étage (BU) » ; photos « non relevées pour la maquette » ; pluriels et « aucun ».
- « ascenceur » (006 à 008) : orthographe vérifiée dans HEL-ISE, gardée telle qu'encodée (DONNEES_MAQUETTE, relevé complémentaire).
- Écart de sources résolu par un relevé à 13 h 05 : la 3e réponse produits dangereux et la 69e fiche RF sont CHJ/PKG/S-2/011
  « Compacteur 1 » (Non / Non / RF 30, étage sans ligne BU), même trio que les fiches de CON vidées : à confirmer. Produits dangereux et RX
  s'écrivent donc « aucun « Oui » réel » et non « aucune donnée réelle ».
- Maquette publiée : https://claude.ai/artifact/LS2pz88dWBLdAJ7H1Tugd6 (artefact Design, 5 planches ; générateur maquette/inc/gen_inc.py).
