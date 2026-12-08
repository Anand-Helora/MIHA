# T12, table B : confrontation avec la proposition A

## 1. Ce que A fait mieux, et que B adopte
- **`ChaudSurMarque`** : j'avais mis `gPal.HxChaud` sur l'en-tête (A3). En thème clair, cela donne `#B8610F` sur `#044550`, soit 2,41:1, sous le seuil. On adopte le jeton `ChaudSurMarque`, qui vaut `#E39A4B` dans les deux palettes.
- **Emblèmes** : on garde le jeu de A, pour n'avoir qu'une source.
  - Environnement en « compteur à aiguille-feuille » : il dit le métier réel (consommations, relevés).
  - Locaux avec l'arc de battement en accent chaud : ma cote chaude se confondait avec le trait de cote qui marque l'entrée active (C.1).
  - Règle de A pour le menu : une entrée inactive est monochrome, le chaud est réservé à l'entrée active.
- **Pastille métier cliquable** dans l'en-tête (emblème, titre, trait chaud, retour au choix du pôle). Elle remplace mon image décorative et le premier segment du fil.
- **Dialogue** : pendant qu'il est ouvert, `TabIndex = If(IsBlank(gDlg.Cle), 0, -1)` hors du dialogue. Je l'avais laissé en risque ; A le traite.
- **Recherche** : on prend le découpage en jetons de A, qui accepte le site en préfixe (`KEN/B/+7`), et ses suggestions de blocs (« Bloc AdG · de S-2 à N02 »). Plus d'expression régulière ; ma grille de tests reste, avec « A-1 ».
- **Influences** : les 17 cases sont toujours affichées (« — » si la famille n'est pas saisie), avec un détail `Live` : conditions, exemples, référence RGIE. La lecture par `StartsWith(Title, CleInfl(...))`, puis `Local.Value = Title`, tient au-delà de 2 000 lignes, contrairement à mon chargement complet.
- **Sites sans bloc** : ils ouvrent la carte d'identité au lieu d'être une ligne morte.
- **Corrections diverses** : `cou_galEtages.Height` sans `Self.AllItems` ; minuteur de la garde sur `Start = gGardeGo` ; `Text(x, "#,##0", "fr-BE")` ; tailles {11, 13, 15, 21} dans le contrôle de style.

## 2. Les six divergences
**(a) Onglets ou trois colonnes : je cède.** Anand demande d'« afficher toutes les informations ». Les trois colonnes de A les montrent toutes, sans clic : 15 rangées de 32 px dans 480 px. J'ajoute « remplis/total » à chaque titre de section et une info-bulle sur les valeurs tronquées ; l'historique reste à part.

**(b) Services : je maintiens le panneau de droite.** L'intérêt des Services, c'est qu'un clic filtre la liste. Le filtre n'a de sens que si on voit les deux en même temps. Dans l'onglet de A, le clic ramène à la liste (`gVueEtage = "locaux"`) et cache les services qu'on vient de comparer. Le résumé du local sur `Scr_Etage` serait une deuxième fiche à tenir : la ligne ouvre directement `Scr_Local`. Le plan PRISME est une information de l'étage : il reste en haut de ce panneau, toujours visible. Chez A, il disparaît dès qu'un local est choisi.

**(c) Droits du journal : je maintiens.** Avec l'héritage conservé et les versions désactivées, tout contributeur du site peut modifier ou supprimer une ligne du journal sans laisser de trace. Ce n'est plus une preuve d'audit. Le coût : un niveau personnalisé et une liste à héritage cassé, consignés et réversibles. Si Anand refuse, le minimum est l'héritage conservé avec les versions activées : une réécriture se voit au moins.

**(d) Édition de toute la fiche : je cède sur la portée, je maintiens sur l'écriture.** Puisque la fiche est en colonnes, on modifie toute la fiche et on relit le différentiel. Mais A écrit **tous** les champs à partir des contrôles (`Surface: Value(LookUp(e, k = "surface").loc_txtVal.Text)`…). Une valeur héritée absente de `Choices`, ou une conversion texte vers nombre, réécrit alors un champ que personne n'a touché. On écrit seulement les champs de `colDiff` ; les autres reprennent la valeur relue juste avant l'écriture (`frais`).

Nom et service : nous sommes d'accord, ils se changent seulement par le circuit d'utilisation. Je refuse en revanche que `Scr_Usage` réécrive `Project_Info` et le type de local de tous les locaux cochés. Ces deux champs ne sont pas dans la relecture, ni dans les listes Heloise.

**(e) Plaques de la garde cliquables : je cède.** Le clic de A n'est jamais perdu : il pose le métier, et la garde part seule une fois le chargement fini. Condition : la plaque cliquée s'allume (contour plein) pour confirmer le choix.

**(f) `App.OnError` et `colErreurs` : j'adopte, avec deux garde-fous.**
- `OnError` se déclenche aussi pour les erreurs de propriété, recalculées à chaque élément de galerie. On limite donc `colErreurs` à 200 lignes et à une ligne par `Source`. Sinon, la collection gonfle et `gMsg` est réécrit sans arrêt.
- Pour la division par zéro, la cause est déjà nommée (`CoupeSvg`, `CONSTATS_SUPP.md`). `OnError` sert à la recette, pas à la trouver.

## 3. Risques Studio
- **Sous-estimé par A** : `sit_galSites.TemplateSize = If(locCompact, 64, 272)` et `WrapCount = If(locCompact, 3, 4)`. C'est exactement le défaut que A a lui-même diagnostiqué au menu : une galerie dont la géométrie change à l'exécution, alors que les enfants ont été collés dans un seul état. La silhouette et les libellés du modèle de 272 px seront ramenés ou débordés en mode compact. Il faut deux galeries de géométrie fixe, une seule visible.
- **Sous-estimé par B** : une galerie remet ses contrôles de saisie à leur `Default` quand ses `Items` changent. Avec ma « modification onglet par onglet », changer d'onglet en cours d'édition aurait effacé les saisies sans un mot. Raison de plus pour la fiche unique de A, `Items` figés pendant l'édition.
