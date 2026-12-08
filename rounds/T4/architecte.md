# T4 — Siège architecte (contrôles modernes)

## 0. État des contrôles modernes (Learn, déc. 2026)
| Contrôle | YAML | Statut | Ce qui compte ici |
|---|---|---|---|
| Table | — | **Déprécié** : plus développé, migration avant le 01/06/2027 | Ne pas l'utiliser |
| Data Grid | `ModernDataGrid@1.8.0` + `ModernDataGridColumn@1.2.0` (Variant `Textual`) | GA (août 2026) | Items : Dataverse, collection, table en ligne (SharePoint non cité). Tri, recherche (`DelegateSearch` + `SearchText`), pagination Auto/Number, virtualisation au-delà de 2 000 lignes, largeur de colonne en px. **Pas** de couleur par colonne, de zébrure ni de hauteur variable ; style : `BasePaletteColor`, `Font`, `Size`, `Color`. `Selected` oui, `OnSelect` non documenté, `DefaultSelectedItems` ignoré après le 1er chargement ; retour à la ligne = plus de virtualisation |
| Combobox | `ModernCombobox@1.1.2` | non preview | `SelectMultiple` vrai par défaut, `OnChange` à chaque choix, `Fill`/`Color`/`BorderColor` (sombre maîtrisable) |
| Dropdown | — | **preview** | → Combobox `SelectMultiple = false` |
| Tab list | — | non preview | `Items`, `Default`, `Selected`, `OnChange`, `Appearance.Underline`, `Color` ; pas de défilement ; affichage à notre charge |
| Header | — | — | Couleurs non personnalisables, pas de navigation : **garder notre en-tête** |
| Text input | — | non preview | Depuis 2026, `OnChange` seulement à la perte de focus |
| Badge, Info button, Spinner, Toggle, Date picker, Form | — | non preview | Badge : `Intent` (ex-`ThemeColor`) |

Mise à jour 2026 : `FontColor`→`Color`, `FontSize`→`Size`, `BorderRadius`→`Radius*`, énumérations (`FontWeight.Bold`). `App.Theme` (16 teintes, YAML collable) se choisit en conception ; aucune bascule à l'exécution documentée → `gPal` reste la source, chaque contrôle moderne reçoit `Color`, `Fill`, `BasePaletteColor = gPal.Marque`.

## 1. Diagnostic
- **03, tableau** : 5 colonnes sur 13 (Pôle, Site, Bloc, Étage, BU) répètent le filtre ; `G_room` (`Width = 1334` fixe) coupe « Hs » ; la ligne 006 est décalée.
- **03/03b, barre de filtres** : 3 listes sans libellé, la 3e est coupée à droite.
- **04, liste** : « Nok » en texte noir, « Dernier contrôle: » sans valeur, colonne de droite tronquée.
- **05, filtres** : 2 rangées de listes aux invites tronquées (« Sélectionnez un Bloc ») ; titres coupés, défilement horizontal.
- **Code** : 67 `Text@0.0.51` sur Scr_ISE ; `Classic/TextInput@2.3.2` sur Scr_Recherche.

## 2. Propositions
**[P1] Essai préalable (S, P1)** sur un écran jetable `Scr_EssaiGrille` : Data Grid sur `Filter('HEL-ISE', BU = "CHJ/A/N00")` directement, puis via une collection ; rendu avec `gSombre` ; relever dans Studio la ligne `Control:` exacte de chaque contrôle moderne (jamais de mémoire). Recette : choix écrit « SharePoint direct » ou « collection », contraste ≥ 4,5:1 en sombre.

**[P2] Scr_Recherche (S)** : Text input moderne (`Items` lit `.Value`, pas `OnChange`), Tab list « Locaux | Extincteurs | PRISME », une Data Grid. `StartsWith(Titre, …)` reste délégable. Risque faible (lecture seule).

**[P3] Scr_ISE (L)** : 4 Combobox libellées, Spinner au chargement, Data Grid `Grd_Locaux` sans les colonnes du filtre. Si collection : `ClearCollect(colLocaux, ShowColumns(Filter('HEL-ISE', BU = …), ID, Titre, …))`. Le filtre sur 57 244 locaux ne change pas (BU non indexée, il fonctionne aujourd'hui) : aucun `Sort`/`AddColumns` en plus ; vérifier que le plus gros étage reste sous 2 000 lignes. La fiche garde `Form@2.4.4`, `Item = LookUp('HEL-ISE', ID = Grd_Locaux.Selected.ID)`, sinon `gSelTitre` (sélection par défaut ignorée). `OnSuccess` recharge l'étage.

**[P4] Scr_SIPP_Extincteur (M)** : galerie conservée (photo et statut coloré impossibles en grille) ; Badge `Intent` pour le statut, Badge chaud si péremption < 90 jours ; Combobox pour les filtres ; pastille SVG `gPal` si les couleurs du Badge ne s'alignent pas.

**[P5] Scr_Doc_Mngt (L)** : Data Grid pour la liste ; écritures (`SubmitForm(Form2/Form4)`, `Patch` des indices) intactes ; migré en dernier.

**[P6] Scr_Menu (0)** : rien à moderniser.

**Risque `ThisItem.*`** : la grille supprime les libellés libres mal rattachés (colonne = `FieldDisplayName` + `Text: =ThisItem.Champ`), mais changer `Items` régénère les colonnes : le risque **change de forme sans disparaître**. Parade : schéma figé par `ShowColumns`, ré-export YAML après collage ; recette : 0 écart entre `FieldDisplayName` et `Text` d'une colonne.

**Ordre** : P1 → P2 → P3 → P4 → P5 ; on ne touche pas à P6.

## 3. Spécification de maquette (1366 × 768)
En-tête existant 56 px, marges 16, libellés Text 11 au-dessus des champs, titres 18 semibold.
- **Menu** : inchangé.
- **Recherche** : champ 480 × 40 (y 72) ; Tab list 360 × 40 ; grille 1334 × 560 (Code 160, Nom 260, Service 220, BU 120) ; état vide sous 3 caractères.
- **Inventaire** : filtres 64 px (4 Combobox 200 × 32, Spinner 24) ; grille 860 px (Code 130, N° 48, Nom 190, Service 160, Type 150, Surface m² 80, Amiante 90) ; panneau droit 458 px, Tab list « Fiche | Éléments techniques », fiche en lecture + « Modifier ».
- **Extincteurs** : mêmes filtres ; lignes 56 px (photo 40, code 15 semibold, Badges statut/échéance, dernier contrôle) ; à droite photo 458 × 200 puis fiche.
- **Documents** : 5 Combobox sur une rangée (Site, Bloc, Étage, Discipline, Type) + « Plus de filtres » ; grille 860 px (Code 230, Titre 380, Indice 60, Phase 80, Date 100) ; à droite versions + « Ouvrir le PDF ».

## 4. À ne pas faire
- Utiliser Table (déprécié), Dropdown (preview) ou Header (couleurs figées).
- Activer le retour à la ligne dans les colonnes, ou brancher une grille sur une formule non délégable.
- Remplacer les formulaires qui écrivent dans cette passe.

## Sources
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-controls-reference
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-table
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-data-grid
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-updates
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-combobox
- https://learn.microsoft.com/en-ca/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-tabs-or-tabs-list
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-controls-header
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-theming
- https://windowsforum.com/news/power-apps-data-grid-reaches-ga-replaces-table-control.441844/
