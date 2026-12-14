# Hydrants : relevé des données réelles (API REST, lecture seule, 14/12/2026 vers 12 h 35)

## HEL-Hydrants
- Id e4b5fb0e-0cc9-4825-b16d-da16538106e8, adresse /Lists/HELHydrants, créée le 04/11/2026, historique des versions actif.
- 2 éléments, dernière modification d'un élément le 09/12/2026 à 10 h 07 UTC.
- Colonnes : Titre (Text), Date du contrôle (Text), Statut (Text), Test HP (Text), Date du dernier Test HP (Text),
  Commentaires (Text), Équipement patrimonial (Lookup vers la liste {99e83434-c101-4275-b244-6aa5bfabe48e}, champ HEL_EQ).
- Aucune colonne BU, Local, type ou famille.

| ID | Titre | Date du contrôle | Statut | Test HP | Date du dernier test HP | Commentaires | Créé |
|---|---|---|---|---|---|---|---|
| 1 | CHJ/D/01/14/HYD02 | 04-11-26 | OK | OK | 04-11-20 | (vide) | 04/11/2026 |
| 2 | CHJ/D/01/03/HYD01 | 04-11-26 | HSH | Nok | (vide) | « T'es Juan » | 04/11/2026 |

Lecture : deux fiches d'essai (statut « HSH », commentaire sans rapport, test HP « 04-11-20 » ambigu : 2020 ou 20/11 ?).

## Étage CHJ/D/N01 dans HEL-ISE
- BU « CHJ/D/N01 » (Helora - Business Units, ID 78). Le code « CHJ/D/01/03/… » suit la forme des extincteurs (étage sans N).
- 200 lignes, 41 locaux « Existe = Oui » (field_7), nom en field_8.
- Local 003 : couloir. Local 014 : Couloir Maintenance.
- Liste complète des 41 locaux : rounds/HYD/chj_D_N01_locaux.json.
