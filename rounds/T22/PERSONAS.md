# T22 — Essais d'utilisation du module Projets par six personas (étape E3 du plan de nuit)

Instruction d'Anand (22 h 28) : « une fois tous les modules implémentés, tu effectues tous les tests d'encodage et
d'utilisation possibles. Pour ça tu prends des agents d'orientation différentes : l'expert, le manager, le top manager,
l'assistant manager, le BIM manager ainsi que le chef de bureau d'études architecture (gestionnaire de projet), et tu les
fais utiliser l'application projet dans tous les sens. Tu notes leurs remarques en leur demandant ce qui les dérange. »

## Méthode
1. Chaque persona écrit d'abord ses scénarios (ce qu'il essaie, dans quel ordre, ce qu'il s'attend à voir) : `S_<persona>.md`.
2. L'arbitre (Claude) exécute les scénarios dans Studio, en mode lecture (aperçu), sur l'appli enregistrée, et capture
   chaque étape (PNG dans `captures/`, nommés `<persona>_<n>_<étape>.png`), avec ce qui s'est passé (journal `JOURNAL.md`).
3. Les écritures d'essai (mise à jour, journal) se font **uniquement** sur un projet de test créé pour l'occasion dans
   « Liste des projets » (n° TEST, intitulé « TEST MIHA – essai de nuit, à supprimer »), puis remis à la corbeille avec ses
   lignes de journal ; tout est noté dans `docs/T12_journal_sharepoint.md`. Aucune écriture dans HEL-ISE (TETRIS).
4. Chaque persona regarde ses captures et répond : « qu'est-ce qui vous dérange ? » → `R_<persona>.md` (remarques
   numérotées, écran, gravité, proposition).
5. Synthèse des remarques → entrée des tables rondes T22 (deux équipes de développement, trois tours).

## Les six personas
| Code | Persona | Ce qu'il fait du module |
|---|---|---|
| EXP | Expert (suivi budgétaire, encodeur) | reporte le fichier de contrôle budgétaire, met à jour montants, phases, dates ; dépose des justificatifs |
| MAN | Manager (directeur de Département) | suit son bassin ou son hôpital : écarts, dépassements, projets qui bougent |
| TOP | Top manager (Haute direction) | lit le groupe en 10 secondes ; exporte pour une réunion |
| ASM | Assistant manager | prépare les réunions : retrouve un projet, vérifie une date, lance l'export, cherche un justificatif |
| BIM | BIM manager | relie projets et patrimoine (sites, blocs) ; vérifie la cohérence avec Locaux ; règles et paramètres |
| BEA | Chef du bureau d'études architecture (gestionnaire de projet) | ses projets : phase, dates, échéances, fin dépassée, planning, justificatifs de ses avenants |

## Consigne commune aux six agents personas (étape 1 : scénarios)
Tu incarnes un utilisateur réel d'Helora (voir ton code et ton rôle ci-dessus). Le module Projets de MIHA va être collé
dans l'appli cette nuit ; il est décrit par `rounds/T21/A/PROPOSITION.md` (pilotage par hôpital, vue projet, mise à jour,
export) et `rounds/T21/B/PROPOSITION.md` (planning, atlas, file de travail), et montré par leurs maquettes
(`rounds/T21/A/v2_*.png`, `rounds/T21/B/v2_*.png`, et `v3_*` quand elles existent). Les données sont réelles
(`rounds/T17/data/`). Lis-les comme un utilisateur, pas comme un développeur.
Écris `rounds/T22/S_<CODE>.md` : 8 à 12 scénarios numérotés que tu veux faire dans l'appli, « dans tous les sens » (y compris
ce qu'un utilisateur pressé ou maladroit ferait : mauvais clic, retour arrière, filtre oublié, saisie fausse, double clic,
thème clair, clavier seul). Pour chacun : but (ce que tu cherches à savoir ou à faire), étapes concrètes (écran, clic,
saisie exacte), ce que tu t'attends à voir, ce qui te ferait dire « ça me dérange ». Les encodeurs (EXP, BEA) incluent des
saisies sur le projet de test « TEST MIHA » (montants, phase, dates, nature, motif, fichier de contrôle) et des erreurs de
saisie volontaires. N'écris que ce fichier. Français, sans emoji. Termine par un résumé de 5 lignes.
