# T25 — Tour 3 — Intégration (rôle CODE)

## Commande et résultat
```
python3 -B rounds/T25/CODE/t25_assemble.py --copie /tmp/t25_final --correctifs rounds/T25/CODE/correctifs_T25.py
```
Compte rendu complet : `/tmp/t25_final.out` ; journaux : `/tmp/t25_final/rounds/T25/journaux_assemble/` ; rapport du contrôleur :
`/tmp/t25_final/rounds/T25/rapport_genere.txt`. **Appli finale à coller : `/tmp/t25_final/rounds/T25/app_genere/`** (21 écrans,
`App.Formulas.en.pfx`, `App.Formulas.fr.pfx`).

Résultat (10/12, dernière exécution, sortie 0) : chaîne OK (miha_t20 -> v9, miha_t21 -> v10, t23_c, t23_phase1) ; 23 fichiers
différents de `rounds/T25/app` ; passe finale : 9 formes de lectures entières (24 occurrences) et 2 623 actions de la recette ;
**barrière OK** (0 règle bloquante ; S01, S02, S03, S04, R09, R10, P01, P02, P04, P09 = 0) ; **verif_studio OK** sur l'appli
assemblée ; **6 essais OK** (verif_studio v10, essai_a 71 s, essai_b 18 s, essai_t23a 11 s, controle_t23b 10 s, essai_t23 216 s),
dont 2 mis à jour et justifiés : `controle_t23b.py` (4 attentes : l'onglet passe de gLocNav.Vue à gLtbVue, AP A-7) et le contrat
`rounds/T23/A/CONTRAT.md` + GLOBAUX de `t23_a.py` (gLocIdxMs publiée, AP A-6). Copie du compte rendu :
`rounds/T25/CODE/compte_rendu_t25_final.txt`.

## Chaîne de correctifs (`correctifs_T25.py`, fonction `applique(racine)`, 115 remplacements exacts comptés + 1 ajout, 17 fichiers de la copie)
1. SP puis PA, par `rounds/T25/PA/pa_correctifs.py` (`appliquer(racine, True)`, utilisé tel quel) : SP-1a/b/c, SP-2a–f, SP-3, SP-4a/b/c,
   SP-5a/b, A6b, SP-6, PA-1i (idx_maj de PA), PA-1e-a/b/c, PA-1u-a/c, PA-14a/b, PA-4a–d, PA-5, PA-6a–f, PA-7, PA-8a–d, PA-17, PA-20,
   CODE-8, PA-D1–D6, COORD-1a–k (version PA : AutoHeight + VariableHeight ; A-8 d'AP non appliqué).
2. CODE (`correctifs_A.py`) sans doublon : A2 (AllItemsCount ×7), A4 (rail 384), A5 (gAnim, gProjExportLu ; GLOBAUX), A7 (DelayOutput
   des 6 pmj_txt*), A8 (TabIndex 1 à 16 retirés), A9 (mesures lues par Trace, gEtageOk retiré, gProjJustifPartiel affiché), A10
   (colServSite -> With). Retirés car faits par SP/PA : A1, A3, A6a–g, SP-1, SP-6, PA-7, PA-8.
3. AP : A-1 (focus des 6 boutons), A-2 (focus des étiquettes et images cliquables dans `lbl()`/`img()`, couleur de gar_lblReessayer),
   A-6 (gLocIdxMs, ajoutée à GLOBAUX de A et à `rounds/T23/A/CONTRAT.md` : `essai_t23a.py` exige les deux), A-7 (onglet du tableau de bord dans sa propre
   variable, **nommée `gLtbVue`** au lieu de `gLocVue` : tout nom `gLoc*` employé par B doit être publié par A et figurer dans
   `rounds/T23/A/CONTRAT.md`, contrôle de `controle_t23b.py` ; l'onglet appartient à B ; 4 attentes de `controle_t23b.py` mises à jour).
   A-3 = A8, A-4 = passe finale, A-5 = A2.
4. Formules nommées mortes retirées : `EtageNorme` (tools/miha.py), type `TLocDefauts` (rounds/T23/A/t23_a.py).
5. Chemin absolu inséré par SP-3 (`/home/claude/norah/rounds/T13/A`) ramené à la copie (sinon la copie importerait a_t13 du dépôt réel).

Passe finale (`t25_assemble.py`, sur l'appli assemblée) :
- 5a. 24 lectures entières (SP, `passe_finale_sp.py`) : `ClearCollect(col, Filter('Liste', StartsWith(Title, "")))` pour les 9 listes
  (essai E-SP4 du coordinateur : mêmes comptes ; consigne d'Anand).
- 5b. recette d'accessibilité (COORD/ESSAIS_STUDIO.md). Non touchés : 25 contrôles `Visible = false` en dur, 28 contrôles dont
  DisplayMode est déjà posé par une formule (boutons et saisies à état). **Exception assumée** : 97 contrôles statiques à
  `DisplayMode: =DisplayMode.View` littéral passent à Disabled, comme `gar_imgGarde` dans l'essai 2 du coordinateur (alertes
  disparues, rendu identique). Variante littérale : `--displaymode-strict` (ces 97 gardent alors ~97 taquets et ~70 étiquettes).
  `DisabledBorderColor` non posé sur les Rectangle (refus probable au collage, cf. `HoverBorderColor`, PA2108) ; aucun Label ni
  Image statique n'a de bordure. 3 déclencheurs morts retirés, 7 déclencheurs appelés par `Select()` passent `Visible = false`.

## Fichiers changés par rapport à `rounds/T25/app/`
Tous : `App.Formulas.en.pfx`, `App.Formulas.fr.pfx` et les 21 écrans (Scr_Bordereau, Scr_Coupe, Scr_Elements, Scr_Etage,
Scr_FicheInfl, Scr_Garde, Scr_HistA4, Scr_Historique, Scr_Influences, Scr_Local, Scr_LocauxTB, Scr_Pole, Scr_ProjAtlas,
Scr_ProjFile, Scr_ProjMaj, Scr_ProjParam, Scr_ProjPlanning, Scr_Projets, Scr_Relire, Scr_Site, Scr_Utilisation) : la recette
touche chaque écran.

## Comptes attendus du vérificateur (règles calées du contrôleur ; à confirmer par « Revérifier tout »)
| Catégorie / règle Studio | Avant (10/12) | Attendu | Règle du contrôleur |
|---|---|---|---|
| Formules : délégation + prédicat littéral | 65 | 0 | P09 |
| Accessibilité : étiquette manquante | 1 037 | 0 | S01 |
| Accessibilité : taquet manquant | 2 340 | 0 | S02 |
| Accessibilité : focus non visible | 1 204 | 0 | S03 |
| Accessibilité : conseil ordre des éléments | 16 | 0 | S04 |
| Performances : variable non utilisée | 8 | 0 | R09 |
| Performances : lignes récupérées | 24 | 0 | P04 |
| Performances : AllItemsCount | 16 | 0 | P01 |
| Performances : entrée de texte inefficace | 6 | 0 | P02 |
| Performances : trop de contrôles | 9 | **9** | P03 (seuil 84–90, contrôles de 1er niveau) |
| Performances : groupe de 6 (titre non relu) | 6 | **8** si c'est la règle P07 | P07 |
| Performances : collection jamais utilisée | 7 | **≤ 6** (non calé ; hypothèse : 5) | — |
| Performances : médias inutilisés | 22 | 0 après retrait par le coordinateur | — |
| Sources inutilisées 18, flux inutilisés 7 | 25 | 0 après retrait (aucun n'est cité dans le code : D04 = 0) | D04 |

## Ce qui restera, et pourquoi
- **Trop de contrôles (9)** : Projets 238, ProjAtlas 174, LocauxTB 172, ProjFile 165, ProjPlanning 160, ProjMaj 150, Local 114,
  Étage 110, Coupe 90 contrôles de 1er niveau. 0 exige un composant d'en-tête/rail (−46 par écran : Local, Étage, Coupe passent)
  puis la scission des 6 écrans de données : restructuration, pas un correctif (D).
- **ForAll qui écrit (P07 : 8)** : Bordereau, inf_lblNormales, inf_lblRejouer, loc_lblRejouer, pmj_btnRejouer, pmj_btnEnregistrer,
  rel_btnEcrire, uti_btnGo. Les deux nouveaux (`*_lblRejouer`) viennent de SP-2 : le journal est écrit ligne par ligne pour ne
  garder en attente que les lignes refusées ; remplacer par un `Patch` de table perdrait ce détail (perte de données possible).
  Titre exact de l'avertissement à relire dans Studio.
- **Collection jamais utilisée** : règle de Studio non reproduite. `colServSite` (loc_btnAction) supprimée (A10). Candidates
  (posées dans une portée, lues dans une autre) : `colUtil` (Étage -> Utilisation, `Items` d'une galerie), `colFil`, `colLocDefauts`,
  `colLocJourLieux`, `colProjJustif` (App.Formulas -> un écran). Toutes réellement lues : rien de sûr à retirer.
- R14 (3 UDF non appelées dans l'appli : `LocEtage`, `LocPole`, `LocPoles`) : exigées par le contrat T23 et `essai_t23a.py` ;
  Studio ne compte pas les UDF (ses 8 « variables » étaient les 8 globales).

## Essais à faire au collage (coordinateur)
1. Coller d'abord **Scr_Garde** : propriétés acceptées (DisabledColor, DisabledFill, TabIndex, FocusedBorderThickness), rendu identique.
2. **E3** : Étage -> le chargement passe par `Select(eta_btnVoir)` sur un contrôle masqué (`Visible = false`) : les locaux
   s'affichent. Si non : remettre `Visible` sur les 7 (`cou_btnVoir`, `eta_btnCharger`, `eta_btnVoir`, `loc_btnExtra`,
   `loc_btnVoir`, `prm_btnCharger`, `uti_btnGo`) ; 14 alertes reviendraient.
3. Clic sur une ligne de galerie dont les étiquettes sont désactivées (ex. Pôles) : la ligne doit toujours se choisir.
4. Tableau de bord des locaux : changer d'onglet, aller à la coupe et revenir : même onglet (A-7).

## Limites connues
- Les essais `rounds/T21/A/essai_a.py` et `essai_b.py` éprouvent `rounds/T21/A/t21_a.py` et `rounds/T21/B/t21_b.py` ; la chaîne
  emploie les copies figées `rounds/T21/F/` : les correctifs portés sur `F` (PA-20, PA-D2 à D6, A2, A5, A7, A8, A9) ne sont
  couverts que par la barrière (`controle_complet.py`), `verif_studio.py` et la comparaison des comptes, pas par ces deux essais.
- Comptes « attendus » : règles déduites et calées sur le relevé du 10/12, pas lues dans Studio.
- YAML +25 % (Scr_Projets ~280 ko) : limite de collage non connue.
