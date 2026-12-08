# Table ronde 3 — Revue sur pièces du nouveau Menu et des boutons SVG

Les décisions des tables 1 et 2 sont dans `/home/claude/norah/rounds/DECISIONS.md` et les réponses d'Anand dans `/home/claude/norah/rounds/REPONSES_ANAND.md`.

Pièces à juger :
- Rendus 1366×768 (fidèles aux SVG que produira Power Apps ; seul le sigle Helora est simulé) dans `/home/claude/norah/rounds/T3/rendus/` : `menu_locaux.png`, `menu_incendie.png`, `menu_entretien.png` (avec tuiles « En préparation »), `menu_incendie_sombre.png` (thème sombre), `menu_entree_220ms.png` (pendant l'animation d'entrée), `menu_clic_inventaire.png` (état cliqué), `menu_documents_sans_anim.png` (animations réduites), `icones.png` (catalogue de 55 pictogrammes).
- Choix d'Anand intégrés depuis la table 2 (voir `DECISIONS.md` § G) : accent chaud `#B8610F` pour le trait de cote, thème clair/sombre via `gPal`, modules non prêts gardés en tuiles « En préparation », animations niveau 4, PC uniquement.
- Les 16 écrans de travail transformés : `/home/claude/norah/v3/screens/*.pa.yaml` (rapport : `/home/claude/norah/v3/rapport_transformation.json`, script : `/home/claude/norah/tools/transform.py`).
- Code réel à coller dans Studio : `/home/claude/norah/v3/screens/Scr_Menu.pa.yaml`, `/home/claude/norah/v3/screens/Scr_Recherche.pa.yaml`, et le socle `/home/claude/norah/v3/App.Formulas.en.pfx` (version en-US lisible ; la version collée est convertie en FR).
- Générateurs : `/home/claude/norah/tools/design.py`, `/home/claude/norah/tools/build.py`.

Ouvre les images avec l'outil Read. Écris `/home/claude/norah/rounds/T3/<siege>.md` (450 mots maximum, français) :
1. **Verdict** : GO, GO AVEC CORRECTIONS, ou NON — en une phrase.
2. **Défauts constatés** — au plus 6, chacun : où (fichier:ligne ou zone de l'image), pourquoi, correction précise (valeur, formule, coordonnée). Classe-les : bloquant / important / finition.
3. **Slop détecté** — tout ce qui ferait « gabarit générique » ou décoratif sans fonction.
4. **Ce qui est réussi et doit rester** — 2 puces maximum.

Règles : lecture seule hors de `/home/claude/norah/rounds/T3/`. Budget ~15 appels d'outils. Message final de 50 mots au plus.
