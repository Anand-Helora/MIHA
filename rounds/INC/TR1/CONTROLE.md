# INC TR1 — Contrôle de traçabilité de la maquette Sécurité incendie (12/12/2026)

Contrôleur indépendant, lecture seule. Version contrôlée : `maquette/inc/project/*.dc.html` du 12/12 à 12 h 32 (`Sites.dc.html` renommé
`Main.dc.html` pendant le contrôle). Texte visible et attributs extraits par script ; chiffres recalculés en Python depuis les deux JSON.

## Verdict : accepté avec corrections

## Vérifié juste (recalculé)
- 117 étages réels (119 moins NA et TOUS) ; 296 = Ok 124 + Nok expirés 121 + Nok autre motif 29 + disparus 22 ; Nok 150.
- Coupe : les 117 cases sont justes (chiffre « à traiter / relevés », style et placement par bloc et niveau) : 10 en fond orange, 41 en contour,
  12 « Ok/n » en gris, 54 hachurées ; 63 étages relevés ; 12 blocs en gris (Add, EG, F, G, H, M, N, P, S, T, V, ZL) ; panneau A/S-3 juste.
- RF : 67 (A/N00 36, D/N01 31) moins 2 tests = 65, sur 2 étages. A/N00 : 65 locaux, 34 avec RF, 3 locaux avec extincteur, 4 extincteurs
  (codes, types, motifs et dates identiques à DONNEES_MAQUETTE l.35-39). Local 004 : Couloir, 41,2 m², RF 120, 12/05/2026.
- Plans CHN : 68 PDF (A 30, B 12, S 9, D 8, C 7, E 2) ; bloc A : 17 noms « CHN_EVAC_A » et 13 « Hôpitaux-CHN », les 8 noms et tailles
  affichés sont exacts, « 22 autres » est juste ; CHW 37, Péronnes 4, Régie 6, CHJ 39 journaux AutoCAD ; chemin et date de dépôt exacts.
- Panneau « En 10 secondes » identique à la décision 9 ; locaux par site (4 426, 1 436, 719, 1 009, 517, 1 420, 892) = DONNEES_MAQUETTE l.6-8.
- Aucune formulation interdite (« conformité » n'apparaît que dans « pas des verdicts de conformité ») ; aucun pourcentage, aucune échéance.
- Aucune écriture : pas de formulaire ; seulement le champ « Aller à », des filtres, « Imprimer » (D10) et des liens qui ouvrent SharePoint.
- Hydrants marqués « 2 fiches d'essai » ; produits dangereux et RX « aucune donnée réelle » ; dates d'essai d'A/N08/EXTIN03 non affichées.

## Écarts à corriger (écran · texte fautif → valeur juste · source)
1. Main, tuile CHJ · « 4 426 locaux existants » → 4 424, ou « 4 426 dont 2 fiches de test ». Le total de nuit compte A/N00/001 et 002 alors
   que l'étage affiche 65 sans elles : une donnée de test est comptée comme réelle · DONNEES_MAQUETTE l.6 et l.23-26 ; JSON A/N00 = 67 ; TR1 déc. 4.
2. Main, panneau · « CHJ : aucun plan. » ; Plans, sous-titre · « le site de démonstration (CHJ) n'a aucun plan PDF » → « aucun plan dans le
   dossier Évacuation de 00 - Documentation (39 journaux AutoCAD) » : un plan de CHJ existe dans un dossier de projet (local
   lave-endoscopes) · DONNEES.md l.53-54 ; TR1 déc. 6.
3. Locaux, lignes 006, 007 et 008 · « ascenceur » sous l'en-tête « Nom (tel qu'encodé) » → aucune source pour cette orthographe :
   DONNEES_MAQUETTE l.32 écrit « ascenseurs », les maquettes antérieures `maquette/project/R_Recherche.dc.html` et `Inventaire.dc.html`
   écrivent « ascenseur ». À relire dans HEL-ISE, sinon corriger.
4. Coupe, infobulles de 16 cases hachurées · « (0 locaux) » (14 fois), « (1 locaux) » (2 fois) → « aucun local encodé » et « 1 local »,
   comme l'écran Main pour HDN · règle « jamais 0 pour une donnée vide » ; TR1 déc. 8.
5. Étage et Locaux, onglet · « Locaux : RF, produits dangereux, RX 65 » → sur la coupe, 65 = locaux RF du site ; sur l'étage, 65 = locaux
   existants (RF = 34). Même pastille avec deux sens : afficher 34 sur l'étage, ou nommer la pastille · gen_inc.py l.240, 301, 347 ; TR1 déc. 5.
6. Main, titre du panneau · « Pôle hospitalier, relevé du 12/12/2026 » → « lu le 12/12/2026 » : les extincteurs sont relevés en juin 2026 et
   « relevé » est réservé au terrain · TR1 déc. 7. (Plans et Étage écrivent « relevé du 12/12/2026 » pour les dossiers comme le prescrit
   la déc. 6 : la contradiction entre les déc. 6 et 7 est à arbitrer.)
7. Main, tuiles CHL, CHT, CON, KEN, HDN · « aucun plan trouvé » → « aucun plan dans 00 - Documentation », comme sur l'écran Plans · TR1 déc. 6.
8. Coupe, légende · « Case absente = niveau inexistant dans le bloc » → « aucune ligne d'étage (BU) pour ce niveau » : l'absence de BU ne
   prouve pas que le niveau n'existe pas · chj_etages.json ne contient que les BU.
9. Plans, note · « La date d'un plan n'est connue nulle part » → « La date des plans n'est pas connue au relevé » · DONNEES_MAQUETTE l.51.
10. Étage, fiche EXTIN01 · « Commentaire : non renseigné » → non établi par les sources désignées (seul le commentaire d'essai
    d'A/N08/EXTIN03 est décrit), à sourcer ; « Photo : lue à l'ouverture de la fiche » ne dit pas si une photo existe · DONNEES.md l.27-28.
11. Étage, titre d'encadré · « Pas encore de donnée réelle pour cet étage » au-dessus d'un fait réel (dossier présent, 39 journaux)
    → « Plans, hydrants, centrales » ; « pas encore » annonce une donnée que rien n'annonce.
12. Coupe, aria-label · « 1 disparus », « 1 extincteurs relevés », « 0 Nok autre motif » → singulier et « aucun », comme le panneau latéral ;
    idem pour les filtres de l'Étage « Disparus · 0 » et « Ok · 0 » (zéros vrais, mais écrits autrement que sur la coupe).

## Faits justes, mais pris hors des sources désignées (à citer dans DONNEES_MAQUETTE ou dans le générateur)
- Villes (La Louvière, Nivelles, Boussu, Lobbes, Tubize, Mons) : `maquette/gen/sites_id.json` (Liste des sites).
- HDN et « 8 sites avec des étages » : `rounds/ENV/DONNEES.md` l.6 (PO1 : 8 sites avec BU). « aucun local encodé » pour HDN : invérifiable
  ici (DONNEES_MAQUETTE ne nomme pas les 17 sites sans locaux).
- Noms des locaux 005 à 013, et « couloir » pour 013 et 028 : `maquette/project/R_Recherche.dc.html` et `rounds/T13/A/rendu.py` l.181-182 ;
  DONNEES_MAQUETTE donne les noms sans leur numéro.

## Écarts entre les sources (pas des fautes de la maquette)
- Produits dangereux : DONNEES.md l.41 compte 3 réponses (1 Oui, 2 Non), alors que DONNEES_MAQUETTE l.12-13 n'en situe que sur 001 et 001.1.
  Une réponse « Non » n'est pas localisée : à vérifier avant d'afficher « aucune donnée réelle ».
- RF : DONNEES.md l.37 compte 69 fiches existantes avec un degré. Or 67 (BU) + 001.1 (sans BU) = 68 : il reste une fiche, peut-être sans BU,
  qui n'apparaît pas sur la coupe.
- Plans V2 : un index de nuit serait une écriture SharePoint (TR1, question 2) ; l'écran V2 ne le dit pas.
