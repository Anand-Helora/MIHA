# Table ronde 6 — Évaluation et convergence

## Rôle de cette table
La table 5 a divergé : quatre sièges ECC ont proposé des idées et des concepts pour une NoraH vraiment moderne (Anand a jugé la maquette T4 insuffisante : « tu peux mieux faire »). La table 6 **évalue, tranche et fait converger** vers **un seul concept** détaillé écran par écran, que le maquettiste dessinera. La table 7 planifiera ensuite l'ordre de mise en œuvre.

Validé par Anand : Data Grid moderne, contrôles modernes, UDF, UDT, composants.

## Pièces
- Table 5 : `/home/claude/norah/rounds/T5/*.md` (consigne et quatre contributions : `direction_artistique.md`, `produit.md`, `exploitation.md`, `concepteur.md`).
- Maquette T4 à dépasser : `/home/claude/norah/maquette/project/*.dc.html` ; table 4 : `/home/claude/norah/rounds/T4/*.md`.
- Captures V3 : `/home/claude/norah/rounds/T4/captures/*.jpg`.
- Contexte et contraintes : `/home/claude/norah/rounds/CONTEXTE.md`, `/home/claude/norah/rounds/DECISIONS.md` (§ G prioritaire), `/home/claude/norah/rounds/T5/CONSIGNE.md` (données réelles disponibles).
- Code V3 : `/home/claude/norah/v3/screens/*.pa.yaml`, `/home/claude/norah/v3/App.Formulas.en.pfx`.
- ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`. **Ton siège t'indique l'agent ou le skill ECC à lire et appliquer.**

## Grille commune (chaque idée ou concept est noté sur 5)
1. **Gain utilisateur mesurable** (temps, clics, erreurs évitées) pour la direction et l'équipe BIM.
2. **Modernité et signature** : identité propre à un outil de patrimoine hospitalier et de BIM, sans « slop ».
3. **Faisabilité Power Apps** (YAML collé, Data Grid, contrôles modernes, SVG par UDF, composants, délégation SharePoint, 57 244 locaux).
4. **Sûreté des données** (écritures dans HEL-ISE, Extincteurs, documents ; aucune liste modifiée sans accord).
5. **Accessibilité et lisibilité** (contrastes clair et sombre, clavier, lecteurs d'écran, pas de boucle d'animation).
6. **Coût** (S/M/L) et risque.

## Ce que tu rends
`/home/claude/norah/rounds/T6/<siege>.md`, français, **900 mots maximum** :
1. **L'ECC appliqué** (2 lignes).
2. **Évaluation** : tableau des idées/concepts de la table 5 notés sur la grille (une ligne par idée, notes et verdict : retenir / adapter / rejeter, avec la raison).
3. **Ta synthèse** : le concept unique que tu recommandes, écran par écran (Accueil, Recherche, Inventaire + fiche local, Extincteurs, Documents, et tout écran nouveau que tu justifies), avec pour chaque écran : zones et largeurs (base 1366 × 768), contrôles Power Apps, données, états (vide, chargement, erreur, sombre), interactions et mouvement.
4. **Points de désaccord** à arbitrer par l'architecte (au plus 4).

Lecture seule hors de `/home/claude/norah/rounds/T6/`. Budget ~20 appels d'outils. Message final de 60 mots au plus.
