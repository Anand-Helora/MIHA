# INC — Données incendie relevées (12/12/2026, 11 h 50 à 12 h 20, API REST, lecture seule)

Aucune écriture. Site `https://helorabe.sharepoint.com/sites/masterplan`.

## Listes qui touchent à l'incendie
- **Helora - Extincteurs** (296) ; **HEL-Hydrants** (2) ; **HEL-ISE** (colonnes incendie) ; **Liste des sites** (responsables,
  « Statut Evac ») ; **HEL-ISE_Influences_Externes** (34 lignes, RGIE). Aucune liste pour : détection et centraux, éclairage de
  sécurité, portes RF, clapets, exutoires, exercices d'évacuation, rapports de la zone de secours, équipe de première intervention.

## Helora - Extincteurs (296)
- Colonnes : Titre, BU (recherche vers Helora - Business Units), Local (nombre), Type d'extincteur, Statut (Ok, Nok, Disparu),
  Date installation, Date de péremption, Date dernier contrôle (les trois en **texte**), Etat Physique (Valide, Coup, Percuté),
  Benor et Cartouche (Lisible, Illisible, Inconnu), Sous catégorie (Standard, 50 Kg, Anti-Magnétique, Fury), Expiré ? (Oui, Non),
  Picture, Photo_Benor, Commentaire, Équipement patrimonial (recherche vers HEL-Element).
- **Tous à Jolimont (CHJ)**, 63 étages (BU), 11 blocs : A 68, B 52, C 37, EBT 26, E 24, D 21, CU 18, AdG 14, EC 14, CH 13, CR 9.
  Aucune fiche pour les blocs F, G, H, M, N, P, S, T, V, ZL : **non relevés** (pas « sans extincteur »).
- **Relevé de juin 2026** : 296 fiches créées en juin 2026 ; 294 jamais modifiées depuis (1 en octobre, 1 en décembre).
- Statut : Nok 150, Ok 124, Disparu 22. Expiré ? : Oui 121, Non 175.
  - Statut × Expiré : Nok + expiré 121 ; Nok non expiré 29 ; Ok 124 (tous non expirés) ; Disparu 22 (tous « Non »).
  - Les 29 Nok non expirés, par motif visible : Benor illisible 13, Benor illisible et coup 1, cartouche illisible 12,
    percuté 1, Benor et cartouche inconnus 1, **aucun motif visible 1** (valide, Benor et cartouche lisibles).
  - Cohérence vérifiée : les 12 percutés sont tous Nok (11 expirés) ; les 124 Ok sont tous valides, Benor et cartouche lisibles.
    Les 22 disparus portent « Valide » en état physique : valeur par défaut, sans signification.
- Type : Mousse 138, Poudre 62, CO2 53, Inconnu 22, À vérifier 18, mixtes 3. Disparus : Inconnu 7, À vérifier 7, Mousse 4, Poudre 4.
- État physique : Valide 283, Percuté 12, Coup 1. Benor : Lisible 257, Illisible 16, Inconnu 23. Cartouche : Lisible 260,
  Illisible 13, Inconnu 23. Sous-catégorie : Standard 263, Fury 28, Anti-Magnétique 4, 50 Kg 1.
- **Dates** : 295 fiches sur 296 sans aucune date ; la seule remplie (CHJ/A/08/09/EXTIN03) porte des valeurs d'essai
  (« 123 », « 2028 », « 1950 », commentaire « test de commentaires »). Aucune échéance n'est calculable.
- Lien vers HEL-Element : 1 fiche sur 296.

## HEL-Hydrants (2)
- Colonnes toutes en texte : Titre, Date du contrôle, Statut, Test HP, Date du dernier Test HP, Commentaires, Équipement patrimonial.
- 2 fiches à CHJ/D/01 (HYD01, HYD02), créées le 04/11/2026, dont un commentaire manifestement d'essai : **données d'essai**.
  Le nom laisse penser à des dévidoirs ou hydrants intérieurs : à confirmer par Anand.

## HEL-ISE (57 626 fiches, 10 421 « Existe = Oui »)
- « Degré de protection incendie » (choix 30, 60, 90, 120) : 110 fiches renseignées, dont **69 existantes, toutes à CHJ**
  (60 : 99 fiches sur 110). Saisies surtout en mars et avril 2025. Sens exact à confirmer (paroi, porte, compartiment ?).
- Lits (NbLit) et fauteuils (NbFaut) : renseignés sur **les 892 locaux existants de KEN** (169 lits ; 0 = aucun, règle K.2),
  et sur 4 fiches de CHJ (0). « Nombre de personnes ? » : 2 fiches (CHJ).
- « Produit dangereux ? » : 3 réponses (CHJ : 1 Oui, 2 Non).
- Influences externes RGIE (dont la famille BE) : 2 locaux d'essai (CHJ/A/N00/001 et 002).

## Liste des sites (108, dont 103 « Actif » au 12/12 ; DECISIONS L.2 parlait de 97 sites actifs : écart à éclaircir)
- Responsable Prévention, Responsable Sécurité, Référent Signalisation : renseignés sur **39 sites actifs sur 103** (noms non relevés).
- « Statut Evac » (NA, Ok, NOk) et « Date statut Evac » : Ok 5 (datés du 06/04/2025 : CHN, CHT, CHL, CCB, BEA), NOk 35
  (34 centres de prélèvements, 1 laboratoire ; sans date), vide 63. **Sens à confirmer.**

## Plans d'évacuation (documents)
- PRISME : aucun type de document « plan d'évacuation » ni « rapport de prévention » parmi les 13 types (PLA, FT, DIA, SCH, NOT,
  LIS, PID, TE, FIL, FINT, FAC, PV, RAP).
- Bibliothèque Interne, `Existant/Sources/Maintenance/00 - Documentation` : dossier « Evacuation » pour CHJ (23 éléments),
  CHW (37), CHN (6), Pôle 5 Péronnes (4) et Régie (6). Aucun pour les autres sites de ce dossier. D'autres plans d'évacuation
  existent dans des dossiers de projets (ex. Espérance, CHJ local lave-endoscopes).
