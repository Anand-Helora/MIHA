# Helora - Hydrants : colonnes (après la refonte du 14/12/2026, relevé REST)

Liste e4b5fb0e-0cc9-4825-b16d-da16538106e8, /Lists/HELHydrants, entité SP.Data.HELHydrantsListItem, 2 éléments (essai), versions actives.

| Nom affiché | Nom interne | Type | Valeurs |
|---|---|---|---|
| Titre | Title | Text | code : CHJ/D/01/03/HYD01 ; extérieur CHJ/EXT/HYD01 |
| Famille | Famille | Choice, obligatoire | Dévidoir mural, Hydrant extérieur |
| BU | BU | Lookup Helora - Business Units (Title) | vide à l'extérieur |
| Local | Local | Number | vide à l'extérieur |
| Emplacement | Emplacement | Text | obligatoire à l'extérieur (règle MIHA) |
| Statut | StatutH | Choice | Ok, Nok, Disparu |
| Test HP | TestHPH | Choice | Ok, Nok, Non fait |
| Date dernier contrôle | Dateducontr_x00f4_le | Text | jj/mm/aaaa |
| Date dernier test HP | DatedudernierTestHP | Text | jj/mm/aaaa |
| Diamètre | Diametre | Choice | DN 19, DN 25, DN 33, DN 80, DN 100, Inconnu |
| Type de borne | TypeBorne | Choice | Aérienne, Enterrée, Inconnu |
| Accès | Acces | Choice | Dégagé, Encombré, Inconnu |
| Signalisation | Signalisation | Choice | Lisible, Illisible, Absente |
| Commentaire | Commentaire | Note | |
| Photo | Photo | Thumbnail | |
| Équipement patrimonial | _x00c9_quipement_x0020_patrimoni | Lookup HEL-Element | |
| Statut (ancien), Test HP (ancien), Commentaires (ancien) | Statut, TestHP, Commentaires | Text | valeurs d'origine, hors vue, ne pas utiliser |

Attention Power Apps : les noms affichés « Statut » et « Test HP » sont les colonnes choix (StatutH, TestHPH) ; les anciennes s'appellent « (ancien) ».
