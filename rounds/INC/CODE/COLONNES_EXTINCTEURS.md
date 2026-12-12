# Helora - Extincteurs : colonnes (relevé API REST, lecture seule, 12/12/2026 23 h 40)

Liste `Helora - Extincteurs`, Id f7975f2d-b746-458d-a97a-7976e8e370ba, EntityTypeName `Helora_x0020__x0020_ExtincteursList`,
296 éléments, dernière modification d'un élément 09/12/2026 10:19 UTC. **Aucune colonne indexée** (296 lignes : lecture complète
sans risque de délégation sous la limite de 2 000).

| Nom affiché | Nom interne | Type | Choix |
|---|---|---|---|
| Titre | Title | Text | (code, ex. CHJ/A/08/09/EXTIN03) |
| BU | BU | Lookup vers « Helora - Business Units » (Title) | |
| Local | Local | Number | |
| Type d'extincteur | Typedextincteur | Choice | Inconnu, À vérifier, Mousse, CO2, Poudre |
| Statut | Statut | Choice | Ok, Nok, Disparu |
| Date installation | Dateinstallation | Text | |
| Date de péremption | Datedep_x00e9_remption | Text | |
| Date dernier contrôle | Datederniercontr_x00f4_le | Text | |
| Etat Physique | EtatPhysique | Choice | Valide, Coup, Percuté |
| Benor | Benor | Choice | Lisible, Illisible, Inconnu |
| Cartouche | Cartouche | Choice | Lisible, Illisible, Inconnu |
| Sous catégorie | Souscat_x00e9_gorie | Choice | Standard, 50 Kg, Anti-Magnétique, Fury |
| Expiré? | Expir_x00e9__x003f_ | Choice | Non, Oui |
| Picture | Picture | Thumbnail | |
| Photo_Benor | Photo_Benor | Thumbnail | |
| Commentaire | Commentaire | Note | |
| Équipement patrimonial | _x00c9_quipement_x0020_patrimoni | Lookup (HEL-Element) | |

Plus les colonnes système : ID, Created, Modified (date de création et de modification de la fiche).
Dans Power Apps, les noms affichés servent dans les formules : `'Type d''extincteur'.Value`, `Statut.Value`, `'Expiré?'.Value`,
`'Etat Physique'.Value`, `Benor.Value`, `Cartouche.Value`, `'Sous catégorie'.Value`, `BU.Id`, `BU.Value` (non vérifié dans Studio :
la source n'est pas encore ajoutée à l'appli).
