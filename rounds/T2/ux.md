# T2 — Siège UX (parcours, navigation)

École ECC *frontend-patterns* : un seul état partagé, des vues composées ; seule la zone de travail change d'un écran à l'autre.

## 1. Votes

- architecte [P1] socle App.Formulas — **POUR** : sa table `Menu` remplace ma `NavItems` ; rail, tuiles et fil d'Ariane la lisent.
- architecte [P2] `Scr_Menu` — **POUR SI** il n'est que l'Accueil : les sous-menus deviennent des sections du rail (profondeur ≤ 2).
- architecte [P5] `My_*` seule source — **POUR** : j'abandonne `gCtx`, car `My_*` et `Active_BU` existent déjà (App.Formulas l.15).
- contradicteur [P1] collage sous garde — **POUR** : squelette généré depuis un gabarit préfixé par script, jamais recopié.
- contradicteur [P3] garder les 7 écrans — **POUR SI** transitoire : relais jusqu'au recollage de leurs appelants, aucun atteignable depuis le rail à la fin.
- design [P3] `BtnSvg` — **POUR SI** ni le rail ni un bouton d'écriture n'attend un `Timer`.
- design [P5] grille — **POUR SI** elle compte le rail : 1366 − 200 − 48 = 1 118 px, soit 3 tuiles de 360 (4 feraient 267 < 280).
- accessibilité [P2] ordre clavier — **POUR** : en-tête → rail → bandeau → travail, `SetFocus` du premier champ en `OnVisible`.
- métier [P5] retour par `Back()` — **CONTRE** : après une recherche, `Back()` ramène à la recherche ; le retour passe par le rail.
- performance [P6] ≤ 80 contrôles par écran — **POUR SI** le squelette y est compté (23).

## 2. Conflits à trancher

1. **Rail contre menus** (architecte [P2], contradicteur [P3], métier [P5]). Rail dans chaque écran, `Scr_Menu` = Accueil, anciens noms en relais pendant la migration. *Critère* : dans le graphe final, tout module à 1 clic de n'importe quel écran ; une seule destination « Accueil » (5 aujourd'hui).
2. **Contexte persistant contre collage.** Un état, des contrôles copiés : les 4 listes du bandeau existent par écran (`ise_Pole`, `ext_Pole`…), avec `Default = My_*` et `OnChange = Set(My_…)`. *Critère* : 0 `Reset(` de liste de contexte en `OnVisible` (V2 : 43 `Reset(` de listes) ; 0 `Set(My_…,"")` hors « effacer » ; étage choisi dans Locaux → Extincteurs déjà filtré.
3. **Trait de cote contre performance et contradicteur.** Aucun `Timer`, navigation immédiate ; seule la cote de l'entrée active se trace (200 ms) à l'arrivée ; aucun SVG du squelette ne lit `My_*`. *Critère* : changer d'étage ne rejoue aucune animation ; `Timer` dans le gabarit = 0.

## 3. Liste révisée

**[P1] Squelette commun** — P1 · M (fusion de mes P1 et P2).

| Zone | 1366×768 | Contenu |
|---|---|---|
| En-tête | 1366 × 56, `#044550` | sigle 32 ; « NoraH » 18 blanc ; fil d'Ariane 13 `#D6E0E1` (7,9:1) ; recherche 320 × 32 ; bascule animations ; initiales |
| Rail | 200 (replié 64) × 712, blanc | galerie `Menu` : sections 24, entrées 40 (icône 24 + libellé 13) ; entrée active : fond `#E6F4F3`, cote verticale et libellé `#007A75` (4,6:1 ; `#009E99` n'y fait que 2,9:1) |
| Bandeau | 1166 × 48, blanc | titre H1 24 ; Pôle 140, Site 240, Bloc 104, Étage 104, effacer 32 |
| Travail | 1166 × 664, `#F3F6F6`, marges 24 | 1 118 × 616 utiles ; seules les galeries défilent |

23 contrôles préfixés ; entrée active = clé littérale du gabarit ; arrive avec chaque écran, dans l'ordre de l'architecte [P3]. *Critère* : captures 1366×768 et 1920×1080 sans troncature ; 0 référence à un autre écran.

**[P2] Contexte unique `My_*`** — P1 · S. *Critère* : celui du conflit 2.

**[P3] Retours d'enregistrement, états vides** — P1 · S, avec fiabilité [P3]. *Critère* : champ obligatoire vidé → message, saisie conservée ; 0 galerie sans état vide.

**[P4] Recherche par code** — P2 · M, avec métier [P1]. *Critère* : `CHJ/A/N00/001` → fiche en ≤ 3 actions, contexte renseigné, sans avertissement de délégation.

**[P5] Une entrée = une action, en français** — P2 · S, mes P3 et P6 dans `Menu`. *Critère* : 0 `OnSelect` vide, 0 double cible, 0 libellé anglais.

## 4. À demander à Anand

1. « Ajuster à l'écran » est-il activé (Paramètres › Affichage), et sur quels postes ? Sur un portable 1366×768, Edge laisse environ 620 px de haut : le corps 11 tomberait vers 9 px, il faudrait le désactiver.
