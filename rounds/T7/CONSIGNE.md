# Table ronde 7 — Plan, socle et ordre de mise en œuvre

## Rôle de cette table
Les tables 5 (exploration) et 6 (évaluation) ont produit un concept unique pour moderniser NoraH. La table 7 transforme ce concept en **plan de réalisation** et **propose l'ordre de mise en œuvre** (Anand l'a demandé explicitement : « l'ordre devra être proposé par la table ronde »).

Validé par Anand : Data Grid moderne, contrôles modernes, UDF, UDT, composants. La V2 reste intacte ; le travail se fait dans la V3 (non publiée). Aucune liste SharePoint modifiée sans son accord.

## Pièces
- Table 6 : `/home/claude/norah/rounds/T6/*.md` et surtout `/home/claude/norah/rounds/T6/ARBITRAGE.md` (concept retenu par l'architecte).
- Table 5 : `/home/claude/norah/rounds/T5/*.md`.
- Contexte et contraintes de mise en œuvre : `/home/claude/norah/rounds/CONTEXTE.md` (§ « Contraintes techniques »), `/home/claude/norah/rounds/DECISIONS.md`.
- Code V3 : `/home/claude/norah/v3/screens/*.pa.yaml`, socle `/home/claude/norah/v3/App.Formulas.en.pfx`, générateurs `/home/claude/norah/tools/build.py`, `transform.py`, `design.py` ; correctifs d'écriture `/home/claude/norah/rounds/T2/fiabilite_formules.yaml`.
- Leçons du collage en Studio (à intégrer au plan) : un écran se remplace en bloc par YAML ; les noms de contrôles sont uniques dans l'appli ; après collage, Studio a parfois **réattribué les champs `ThisItem.*` d'une galerie** (15 colonnes de l'inventaire) : chaque collage doit être suivi d'un contrôle automatique (copie de l'écran depuis Studio, comparaison avec le YAML prévu) ; les variables de contexte passées par `Navigate` doivent être recommitées si l'écran cible est collé après ; les formules de position qui pointent vers des contrôles de galerie ne s'évaluent que si la galerie a une sélection.
- ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`. **Ton siège t'indique l'agent ou le skill ECC à lire et appliquer.**

## Ce que tu rends
`/home/claude/norah/rounds/T7/<siege>.md`, français, **900 mots maximum**, au format que ton siège précise. Toujours : l'ECC appliqué (2 lignes), des éléments vérifiables (critères d'acceptation, mesures), aucune généralité.

Lecture seule hors de `/home/claude/norah/rounds/T7/`. Budget ~20 appels d'outils. Message final de 60 mots au plus.
