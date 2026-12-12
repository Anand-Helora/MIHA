# Parcours réel de l'Environnement en aperçu Studio — 12/12/2026, 08 h 30 à 08 h 45

Fait par Claude dans l'aperçu de Power Apps Studio (version enregistrée vers 08 h 10, après le lot de clôture).
Aucune écriture, aucune publication. Captures recadrées sur l'appli (1031 × 579 px), dans `captures/`.
Données relues le même matin : `DONNEES.md` (oracle pour recalculer les chiffres).

## Captures
| N° | Écran | Ce qu'on voit |
|---|---|---|
| E01 | Tableau de bord, sombre | état complet après chargement (lu à 08 h 29) |
| E02 | Tableau de bord, clair | même écran en thème clair |
| E03 | Coupe CHJ, clair | BU A/N05 restée choisie depuis une visite précédente |
| E04 | Coupe, filtre « Avec B2 (3) » | |
| E05 | Coupe, filtre « Avec flux, aucun B2 (5) » | |
| E06 | Coupe, filtre « Sans flux (109) » | le volet garde A/N05 (qui a des flux) |
| E07 | Coupe, case A/N03 choisie | 4 affectations, 3 « à vérifier » |
| E08 | Coupe, liste des sites ouverte | « CHJ · 8 BU avec flux sur 119 », KEN 0 sur 60… |
| E09 | Coupe de Kennedy (KEN), site non déployé | 59 BU, 0 avec flux |
| E10 | Fiche BU CHJ/A/N03 | 4 affectations, point 063, contrôles et propositions |
| E11 | Fiche flux « Déchets cytotoxiques et cytostatiques » | obligations B2 résumées |
| E12 | Circuits, onglet Actifs | CIR-CHJ-PMC-001, 2 écarts, dont lieu CHJ/PKG/S-2/011 |
| E13 | Circuits, onglet Brouillons (0) | état vide |
| E14 | Types, onglet Tous (12) | CYT choisi ; description « [TEST pire cas] à supprimer » |
| E15 | Types, onglet Non utilisés (1) | CHI |
| E16 | Propositions, En attente (12) | la plus ancienne en tête |
| E17 | Propositions, Refusées (6) | motifs longs |
| E18 | Propositions, Annulées (3) | |
| E19 | Propositions, Acceptées (8) | « Décision du 04/12/2026 » |
| E20 | Points de dépôt, onglet « B2 et autres flux (3) » | point CHJ/A/N00/029 |
| E21 | Points de dépôt, onglet Tous (9) | |
| E22 | Points de dépôt, CHJ/A/N04/057 choisi | ce point a « Existe = Non » dans HEL-ISE |
| E23 | Étage CHJ/A/N04, onglet Points de dépôt | « 33 locaux existants (166 fiches Existe = Non écartées) » |
| E24 | Étage CHJ/A/N04, onglet Tous les locaux (34) | |
| E25 | Qualité, « circuit d'un autre type » (12) | |
| E26 | Qualité, « sans circuit » (0) | état vide |
| E27 | Qualité, « Existe = Non » (2) | |
| E28 | Qualité, « Types actifs non classés » (10) | |
| E29 | Qualité, « BU hors coupe » (2) | CHJ/NA/NA, CHJ/TOUS/TOUS |
| E30 | Historique, Tous (19) | filtre circuit affiché en haut |
| E31 | Historique, Affectations (4) | même opération : 3 événements |
| E32 | Recherche « Aller à » : CHJ/A/N04/057 | suggestion « Entrée : Jolimont · Bloc A · N04 · local 057 » |
| E33 | Résultat de la recherche | mène à la coupe des Locaux (Jolimont), pas à l'Environnement |
| E34 | Coupe des Locaux, carte « Environnement » | message « Environnement à l'étage N04 du bloc A : en préparation » |
| E35 | Choix du pôle (Scr_Pole) depuis l'Environnement | sites par pôle, description du métier |
| E36 | Tableau de bord après « relire » | lu à 08 h 42 |
| E37 | Coupe, case B/N05 sans flux | texte du volet coupé en bas |
| E38 | Fiche BU CHJ/B/N05, sans flux | |
| E39 | Étage CHJ/B/N05, aucun point | ouvre directement « Tous les locaux (76) » |
| E40 | Qualité, thème clair, calcul en cours | après 10 s, seul un texte est affiché |
| E41 | Qualité, thème clair, calcul fini | |

## Temps mesurés (aperçu Studio, réseau Helora)
- Tableau de bord, premier affichage : moins de 30 s (ouverture de l'aperçu comprise).
- « relire » (bandeau) : entre 20 et 80 s (mesure imprécise : le navigateur ne répondait plus pendant la relecture).
- Qualité : calcul entre 10 et 15 s (E40 puis E41).
- Changement d'onglet, de filtre ou de case : 1 à 2 s.

## Observations de Claude (à confirmer, nuancer ou contredire)
- O01 La recherche « Aller à » lancée depuis l'Environnement ouvre la coupe des Locaux (E33). Sur cette coupe, la carte
  « Environnement » du panneau d'étage dit « en préparation » (E34), alors que l'écran Étage de l'Environnement existe.
- O02 Fil d'Ariane de l'étage ouvert depuis les points de dépôt : « Coupe · CHJ › Étage A/N04 » (E23), alors qu'on vient des points.
- O03 Le point CHJ/A/N04/057, « Existe = Non » dans HEL-ISE, n'est pas signalé sur l'écran des points de dépôt (E22) ;
  il l'est sur l'étage (E23) et en Qualité (E27).
- O04 Coupe, volet d'une BU sans flux : la phrase « Aucun flux renseigné dans Melina pour cette BU. » est coupée (E37).
- O05 Propositions refusées : le motif de la ligne CHJ/A/N01 (DASRI) est tronqué ; la date de décision n'y est pas visible (E17).
- O06 Coupe, filtre « Sans flux » : le volet garde la BU A/N05, qui a des flux (E06).
- O07 Le tableau de bord dit « 9 types utilisés sans classe », la Qualité « 10 types actifs non classés » (E01, E28) :
  la différence est CHI, actif mais non utilisé. Deux chiffres proches pour deux notions voisines.
- O08 Tuile « 8 BU sur 117 » et puce CHJ « 8/119 » sur le même écran (E01) : l'écart vient des 2 BU hors coupe.
- O09 Données : un local CHJ/A/N04/008 nommé « 0 » (E24) ; descriptions « [TEST pire cas] à supprimer » (E14, E15).
- O10 Historique : avec le filtre circuit affiché, l'onglet Tous montre 19 sur 19, dont des événements sans circuit (E30).
- O11 Le clavier (Tab) n'a pas pu être testé dans l'aperçu : le focus sort de l'appli vers l'en-tête de Studio.
  Le Narrateur non plus. Accessibilité à juger sur le code (TabIndex, AccessibleLabel, ordre, contrastes).
- O12 Vérificateur de Studio : 0 erreur, 10 avertissements de performance (« trop de contrôles sur un écran »),
  dont un nouveau sur Scr_EnvCoupe.
