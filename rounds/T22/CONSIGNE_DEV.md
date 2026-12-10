# T22 — Tables rondes de développement sur les remarques des personas (3 tours) — nuit du 10/12/2026

Entrées : `rounds/T22/JOURNAL.md` (essais de l'arbitre, constats, défauts déjà corrigés), `rounds/T22/R_EXP.md`, `R_MAN.md`,
`R_TOP.md`, `R_ASM.md`, `R_BIM.md`, `R_BEA.md` (remarques des six personas), captures `rounds/T22/captures/C01…C16.jpg`.
Code : **`rounds/T21/A/t21_a.py`** (A) et **`rounds/T21/B/t21_b.py`** (B) — ils contiennent déjà les corrections de cette
nuit (Tooltip « = », `UniChar(8239)`, `locMsgErr` posé dans OnVisible ; `Ungroup(…, T)` ; SetFocus retiré sur Rectangle) ;
`tools/miha_t21.py` met `prj_btnTab` au premier plan (`AU_PREMIER_PLAN`). L'arbitre fige ensuite vos fichiers dans
`rounds/T21/F/` et régénère `v10/`. Essais : `rounds/T21/A/essai_a.py`, `rounds/T21/B/essai_b.py --avec-a` doivent finir OK.

## Leçons de Studio (règles, vérifiées cette nuit) — vérifiables par `python3 tools/verif_studio.py v10/screens/Scr_Proj*.yaml v10/App.Formulas.en.pfx`
1. Toute propriété YAML commence par « = » (collage refusé sinon).
2. `Ungroup(t, Colonne)` : identificateur, pas de chaîne.
3. Galerie : le rectangle cliquable de la ligne est le **dernier enfant** ; sinon les étiquettes prennent le clic.
4. `Char(n)` : 1 à 255 ; sinon `UniChar(n)`.
5. `SetFocus` : seulement un contrôle focalisable.
6. Variable de contexte lue sur un écran : posée sur cet écran (OnVisible), même si un Navigate la passe.
7. Lenteur : Studio fige 20 à 60 s après Enregistrer / Relire / arrivée sur Planning-File-Pilotage ; la File a mis 9 min à
   être analysée (galerie `ForAll(Sequence(CountRows(t)), Index(t, …))` + règles par ligne). Calculer une fois, afficher ensuite.
8. Le panneau « Remplacer » de Studio vide une formule quand le texte cherché contient « ;; » : l'arbitre colle par la
   barre de formule ; gardez les changements localisés (peu de formules touchées, noms de contrôles inchangés).

## Déroulé
- **Tour 1 (table ronde 1)** : A et B lisent tout (journal, six R_*.md, captures), classent chaque remarque (à faire cette
  nuit / plus tard / refusée, avec la raison), en se répartissant par propriété (A : couche de calcul, Pilotage, vue projet,
  Mise à jour ; B : Planning, Atlas, File), et écrivent `rounds/T22/A/TR1.md` ou `rounds/T22/B/TR1.md` + le code modifié
  (essai OK). Priorités : défauts bloquants et gênants communs à plusieurs personas ; rien de graphique non demandé.
- **Tour 2 (table ronde 2)** : revue croisée (chacun lit le TR1 et le code de l'autre) + experts finance et direction
  (`rounds/T22/X/AVIS_*_2.md`) ; corrections ; `TR2.md`.
- **Tour 3 (table ronde 3)** : confrontation finale sur les points ouverts ; `TR3.md` avec la liste exacte des formules et
  contrôles changés depuis v10 (pour le collage), essai OK. L'arbitre fige, colle, essaie, enregistre puis **publie**.
Interdits : SharePoint, Power Apps, navigateur ; écrire seulement dans vos dossiers (`rounds/T21/A|B/`, `rounds/T22/A|B|X/`).
Français, sans emoji, rien d'inventé.
