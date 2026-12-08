# T2 — Contradicteur (ECC code-reviewer)

Chaque « POUR SI » est un test à passer sur `Screen2` avant tout collage.

## 1. Votes

- **ux [P2] rail partout** — POUR SI, à 1366×768 avec le rail déplié, `Dropdown_Etage` (X 1092 + 114) et `Ic_Annuler` (X 1267 + 63) de Scr_ISE restent entiers (conteneur ManualLayout de 1334 px, ~1100 avec le rail). Et : `F_Room` modifié puis clic sur le rail → avertissement ; `var_Edit` (global) faux à l'arrivée, sinon Scr_SIPP_Extincteur:1429 affiche Enregistrer.
- **architecte [P2] Scr_Menu unique** — POUR SI aucun `Back()` ne ramène sur un relais (boucle vers Scr_Menu). `gMenu` est posé par l'appelant, jamais dans `Scr_Menu.OnVisible`, que naviguer vers soi ne rejoue pas.
- **design [P3] `BtnSvg`** — POUR SI « Sécurité & incendie » s'affiche (un `&` non échappé donne une image vide, sans erreur). Cliquer la tuile 3 ne rejoue pas l'entrée des autres. Double clic : un seul `Navigate` au Moniteur. Après `Back()`, aucune tuile cochée. Signature figée avant le premier collage.
- **ux [P1] `gCtx`** — POUR SI :
  - Scr_SIPP_Extincteur lancé seul ne donne aucune erreur (`App.OnStart` est commenté) ;
  - `gCtx` garde le code (`GetCodeDuPôle`), la liste affiche le libellé ;
  - changer de pôle vide Site, Bloc, Étage ;
  - « Effacer » vide les 4 listes, ici et ensuite : `Reset` revient au `Default`, donc à `gCtx`, à vider d'abord.
- **design [P1] `Th`, architecte [P1] `PalHex`** — POUR SI une seule palette (chaque hex écrit une fois) et un grep incluant `App\.Theme` (310 références, invisibles pour `Color\.`). Test magenta : `Th.Marque = #FF00FF` ne laisse aucune surface verte.
- **architecte [P5] `My_*` source unique** — CONTRE : seul l'orphelin Scr_Entretien_constat les lit (l.80, 88), et `Active_BU` ne sert nulle part. `gCtx` remplace `My_*` et `varPole…varEtage`. Critère : grep V3 = 0.
- **accessibilité [P4] `#00807C`** — POUR SI un seul turquoise foncé, `#007A75` : blanc dessus 5,2:1, lui-même 4,78:1 sur le Fond. `#00807C` en texte tombe à 4,41:1.
- **design, focus `#009E99`** — CONTRE : 2,93:1 sur `#E6F4F3` ; POUR accessibilité [P2] (`#044550`, 9,43:1).
- **fiabilité [P1]–[P4], métier [P3]–[P4]** — POUR, avant tout recollage d'un écran qui écrit.
- **`NavItems` (ux), `Menu` (architecte), `Modules` (métier [P5])** — POUR SI une seule table.

## 2. Conflits

1. **Rail partout contre écritures d'abord.** Le rail force à recoller Scr_Import. Position : chaque écran reçoit le rail quand on le recolle pour lui-même ; avant, Accueil mène à Scr_Menu. Critère : chaque écran reste à 1 clic de Scr_Menu ; aucun écran d'écriture recollé avant ses tests.
2. **Rail et Scr_Menu, deux navigations.** Position : une table ; le rail porte les sections, Scr_Menu leurs tuiles. Critère : une ligne ajoutée apparaît aux deux endroits sans toucher un écran.
3. **Libellé dans le SVG ou un `Text`.** Le texte d'un SVG dépend des polices du poste et n'est pas lu. Position : pictogramme en SVG, libellé en `Text` Segoe UI. Critère : 0 `<text` ; libellé, icône et coins mènent à la même navigation.

## 3. Ma liste révisée

1. **[P1] Banc `Screen2`** (mes P1, P5 ; architecte [P3]). Critère : tests ci-dessus verts, puis aucun nouveau `_N`, App checker à 0.
2. **[P1] Contrôles modernes mis à jour, puis ré-export** (maintenu). Critère : Claude ne part que de ce ré-export.
3. **[P1] Écritures d'abord** (mon P6 → fiabilité [P1]–[P4]). Critère : double clic → N lignes.
4. **[P2] Une source par donnée** : navigation, `Th`, `gCtx`. Critère : greps à 0.
5. **[P2] Clic animé sans état fantôme** (mon P2 → design [P3]). Critère : tests `BtnSvg`.

Mon P3 (garder 7 menus) tombe si le test des relais passe.

## 4. Question pour Anand

1. Résolution réelle des postes : 1366×768 ou plus ? Elle décide si le rail est déplié par défaut.
