# T7 — Arbitrage : l'ordre de mise en œuvre

Sièges : plan (`blueprint`, `planner`), fiabilité (`click-path-audit`, `silent-failure-hunter`), socle (`type-design-analyzer`, `code-architect`).

## Le désaccord
- Le plan met les écritures nouvelles en dernier (étape 8).
- La fiabilité veut corriger les écritures des écrans actuels avant toute refonte.

Les deux ne portent pas sur le même code : on garde les deux. Les correctifs d'écriture sur le code V3 actuel entrent dans l'étape 0. « Écrire, c'est relire » reste en 8, sur des écrans déjà stables.

## Ordre retenu (proposé à Anand, pas encore validé)

| Étape | Contenu | Dépend de | Risque |
|---|---|---|---|
| 0a | Garde-fous : version nommée `avant-<écran>`, `verif_collage.py` / `compare_collage.py`, seuil d'annulation (1 écart = restaurer) | — | faible |
| 0b | Correctifs sur les écrans actuels. Lecture : `rch_galExt` (Titre ou BU), R1, `GalVersions`. Écriture : indice de document (`gDocCible`, critique), `Ic_Expand` et Annuler + `ResetForm` (ISE), verrous sur les boutons qui écrivent, erreurs affichées, Import refusé au-delà de 2 000 lignes | 0a | moyen |
| 0c | Essai Data Grid sur `Scr_EssaiGrille` jetable | — | faible |
| 1 | Socle App.Formulas : UDT, UDF pures, `colExt` (voir `socle.md`) | — | faible |
| 2 | Composants `cmpEntete`, `cmpCartouche`, `cmpBandeauLocal`, `cmpCoupe` | 1 | moyen |
| 3 | Accueil « À traiter » | 1, 2 | faible |
| 4 | Recherche par repère | 0c, 1, 2 | faible |
| 5 | Extincteurs et coupe | 1, 2, 3 | moyen |
| 6 | Inventaire (galerie), fiche 360 | 0c, 2, 5 | élevé |
| 7 | Documents | 0b, 0c, 1, 2 | moyen |
| 8 | Écrire, c'est relire (ISE, puis Extincteurs) | 5, 6 | élevé |
| 9 | Écrans isolés : Import, Heloise (numéro après création), Création en masse, Constat | 2, 8, réponses d'Anand | élevé |

Chemin critique : 1 → 2 → 3 → 5 → 6 → 8 → 9. En parallèle : 0 et 1, puis 4 et 7 pendant 5 et 6.

## Règles de collage (fiabilité)
- Coller l'écran cible avant ses appelants.
- Aucun écran qui écrit n'est relié au menu avant que sa recette soit verte.
- ~~Écritures de recette sur la copie TETRIS~~ : TETRIS, c'est HEL-ISE (Anand, 8 décembre). Aucune écriture de recette sans fiches TEST ou accord d'Anand.

## Décisions attendues d'Anand
Bloquantes :
1. ~~Repli en galerie si l'essai Data Grid échoue (bloque 4, 6, 7).~~ Réglé par l'essai 0c : galerie. Voir `essai_grille/VERDICT.md`.
2. Fiches `TEST/…` et accord pour écrire dans HEL-ISE et les autres listes (bloque les recettes de 7, 8 et 9).
3. Colonne Motif sur la liste des extincteurs (bloque le motif saisi en 8).

Non bloquantes :
4. Seuil d'échéance : 60 ou 90 jours (295 dates manquent, donc sans effet aujourd'hui).
5. Champs obligatoires du contrôle d'étage.
6. Type de la colonne `Expiré?` et code site `BUI` (vérifiés à l'étape 0).
