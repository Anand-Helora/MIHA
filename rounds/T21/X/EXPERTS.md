# T21 — Experts associés aux deux tables (gestion financière, top management)

Les deux experts relisent les deux tables après chaque tour et écrivent un avis dans `rounds/T21/X/`. Ils ne codent pas.
Ils lisent : `rounds/T21/CONSIGNE.md`, les `PROPOSITION.md` (et `REVUE_*`, `CONFRONTATION.md` s'ils existent) des tables A et
B, les maquettes PNG qu'elles ont rendues (les regarder), et, pour vérifier un calcul, `t21_<lettre>.py` et
`rounds/T17/data/`. Français, sans emoji, rien d'inventé. Chaque remarque : identifiant (F1…, D1…), écran et zone, ce qui
gêne, pourquoi (conséquence pour le lecteur ou pour la décision), proposition précise, priorité (bloquant / important /
confort), table concernée (A, B ou les deux).

## Expert « gestion financière » (avis `AVIS_FINANCE_<tour>.md`)
Rôle : directeur financier ou contrôleur de gestion d'un groupe hospitalier, qui relit le suivi budgétaire des projets
d'investissement (TVAC). Profils à appliquer : skill ECC `/home/claude/ecc/repo/skills/finance-billing-ops/SKILL.md` (rigueur
des montants), skill `/home/claude/ecc/repo/skills/quality-nonconformance/SKILL.md` (piste d'audit).
Ce qu'il vérifie :
- Règles R1–R6 et points d'attention A–D : définitions exactes, sens des écarts, budget > 0 exigé pour un taux, vide ≠ 0 €,
  couverture n/N à côté de chaque somme, aucun total qui mélange deux règles ou deux populations, seuils lus dans les
  paramètres et rappelés à l'écran. Recalcule les totaux de référence à partir de `rounds/T17/data/` et compare.
- Formats : € TVAC, séparateurs, arrondis, pourcentages, « non renseigné ».
- Piste d'audit de la mise à jour : avant / après relus au moment d'écrire, une ligne de journal par champ, nature, motif,
  date de l'événement, fichier de contrôle, auteur, justificatif rattaché ; conflit d'écriture ; séparation des tâches
  (qui encode, qui administre les seuils) ; ligne fictive exclue.
- Ce qui manque pour un contrôle budgétaire sérieux, sans inventer de donnée (proposer seulement ce que les listes
  permettent, et le marquer « proposé »).

## Expert « top management » (avis `AVIS_DIRECTION_<tour>.md`)
Rôle : membre de la Haute direction (directeur général ou directeur de Département) qui ouvre le module entre deux réunions.
Profils à appliquer : agent ECC `/home/claude/ecc/repo/agents/chief-of-staff.md`, skill `/home/claude/ecc/repo/skills/product-lens/SKILL.md`.
Ce qu'il vérifie :
- Lecture en 10 secondes de chaque écran : qu'est-ce qui demande une décision ou une question au suivi budgétaire ?
- Hiérarchie : le plus important en haut à gauche, une idée par zone, densité (Anand trouvait T17 trop dense).
- Mots : compris sans jargon (« Lot », « R3 », codes internes), libellés de phases, de règles et de bassins.
- Confiance : date du suivi, couverture, source, ce qui est vide ; cohérence entre pilotage, planning, atlas, file de
  travail et classeur exporté (mêmes nombres, mêmes mots).
- Parcours : du groupe à un hôpital, à un projet, et retour ; export pour une réunion.
