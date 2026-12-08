# T1 — Siège contradicteur

## 1. Constat

- **Noms recopiés.** 603 des 1 143 contrôles portent un suffixe `_N`, trace de copies renommées par Studio. Le Patch de `Scr_Creation_Bulk:123` lit `DropdownCanvas1_1.Selected.Value`.
- **Couplages invisibles entre écrans.** `Scr_Entretien_Encodage:170` (`Item: =G_extincteurs.Selected`) dépend de `Scr_SIPP_Extincteur`. `Scr_modification:87` lit `T_Existe.Text` de `Scr_Import`.
- **Écritures sans filet.** 7 des 9 écrans qui écrivent n'ont ni `IfError`, ni `Errors`, ni `OnFailure`.
  - `Scr_Creation_Bulk:123` navigue sans condition après `ForAll(Patch(TETRIS…))`, et `statut` reste « En cours ».
  - Ligne 951 : `TextCanvas1.Text="Patching"` est une comparaison sans effet.
  - `Value(Substitute(Surface,".",","))` dépend de la langue du navigateur.
  - « Créer » et « Update » restent actifs pendant l'exécution.
- **Menus hétérogènes.** Les tuiles mêlent `Navigate`, `Launch(URL)` et contexte (`{varMode:false, mode:"Vues"}`, `Scr_SIPP_Main:420`), que `Scr_Prisme` ne lit jamais. 10 écrans non-menus mènent à un menu précis.
- **UDF dépendantes d'un état caché.** Les 6 UDF lisent `colPôles`, `colSites`…, chargées seulement par `Ecran de Démarrage.OnVisible`. Ailleurs, elles renvoient un vide sans erreur.
- **95 lectures de sorties de contrôles modernes** (29 `ComboBox.Selected`, 23 `DropDown.Selected`…). Aucun `Timer` aujourd'hui.

## 2. Propositions

**[P1] Collage YAML sous garde.** P1, coût S.
- *Échec* : renommer l'ancien écran en `_OLD` propage ce nom à tous les `Navigate`, que la suppression casse. Un `G_extincteurs` renommé ouvre l'Encodage à vide, sans message. Une carte sans `Update` n'écrit plus.
- *Détection* : un script liste avant collage les noms pris et ceux lus ailleurs. Après : App checker et ré-export.
- *Acceptation* : supprimer puis coller sans publier. Aucun nouveau `_N`, aucune nouvelle erreur, `DataField`/`Update` intacts.
- *Risque* : conflit de noms non documenté, à tester sur `Screen2`.

**[P2] SVG animés, mais sobres.** P2, coût M.
- *Échec* : une variable de clic globale change toutes les chaînes, et toutes les tuiles rejouent leur entrée. Une variable de `Timer` non remise à zéro relance la navigation au retour. Le texte d'un SVG dépend des polices du poste.
- *Détection* : deux allers-retours par tuile, recherche de `infinite`.
- *Acceptation* : libellé dans un `Text`, `AccessibleLabel` et `TabIndex` sur chaque `Image`. Entrée ≤ 300 ms jouée une fois, aucune boucle hors chargement. Chaque chaîne ne dépend que de sa tuile.
- *Risque* : faible.

**[P3] Fusionner le code des menus, pas les écrans.** P2, coût M.
- *Échec* : un écran unique oblige à recoller les 10 écrans qui y mènent, dont ISE (135 contrôles). Naviguer vers l'écran courant ne rejoue pas `OnVisible`. Une table figerait des paramètres morts.
- *Détection* : comparer le graphe de `summary.json` avant et après.
- *Acceptation* : les 7 écrans gardent leur nom, générés par un même gabarit. Aucun `Navigate` ne change hors menus.
- *Risque* : faible.

**[P4] Contrôles modernes mis à jour avant la refonte.** P1, coût M.
- *Échec* : une sortie renommée peut compiler et renvoyer un vide, et `Project_Info` est écrit à blanc sur tout un import. Un YAML préparé avant réintroduit `Text@0.0.51`.
- *Détection* : App checker par écran ; comparer les ré-exports.
- *Acceptation* : mise à jour écran par écran, ré-export aussitôt. Claude ne part que de l'export à jour.
- *Risque* : renommages non documentés.

**[P5] UDF pures et testées.** P2, coût S.
- *Échec* : chaque UDF ajoutée aggrave la dépendance à l'écran de démarrage. Le Monitor ne montre pas l'intérieur d'une UDF. Un `,` collé au lieu de `;` peut casser des définitions utilisées partout.
- *Détection* : `Screen2` en banc d'essai, un cas par UDF.
- *Acceptation* : aucune collection lue dans `App.Formulas` ; un `LookUp` raté renvoie une valeur explicite ; collage par petits blocs.
- *Risque* : faible.

**[P6] Écrans d'import refondus en dernier.** P1, coût M.
- *Échec* : un clic animé et différé laisse passer un double clic, et `Patch(Defaults)` crée 2N lignes.
- *Détection* : `CountRows` de la liste avant et après.
- *Acceptation* : écritures corrigées d'abord (`IfError`, confirmation, bouton désactivé, `Value(x, "en-US")`). Un double clic crée N lignes.
- *Risque* : exige une liste de test.

## 3. Questions pour Anand

1. `TETRIS` est-elle la liste de production ? Peut-on en créer une copie de test ?
2. Les boutons qui écrivent restent-ils sans animation différée ?

## 4. Ce que je contesterais

Avec un seul écran de menus, le `Back()` du siège métier ne remonte pas d'un menu à l'autre.
