# T1 — Siège fiabilité

## 1. Constat (par gravité)

- **[CRITIQUE] Import en masse.** `Scr_Import.ButtonCanvas4` (l.354) applique `Patch` sur `Filter(TETRIS, StartsWith(Titre, CurrentElement.Titre))`. Un Titre vide prend toutes les lignes et écrase `Project_Info` (sans `Coalesce`), sans `IfError` ni bilan. Aucun contrôle d'accès : l'appli n'appelle jamais `User()`.
- **[CRITIQUE] Création en masse.** `Scr_Creation_Bulk.ButtonCanvas4_1`/`6_4` (l.123, 951) écrivent `QR_Code: NewQR.Image`. `NewQR` est dans la galerie `G_import_1` (l.730), donc toutes les lignes reçoivent le QR de la ligne sélectionnée (quickchart.io, service tiers). `TextCanvas1.Text="Patching"` est une comparaison sans effet. Rien n'empêche les doublons. L'import va jusqu'à Item_ID 72 000 (l.114), alors que `SCR_chargement Data Base` s'arrête à 70 000 (l.42) : ces locaux restent invisibles.
- **[ÉLEVÉ] Formulaires.** `SubmitForm(F_Room);Set(var_Edit,false)` (Scr_ISE l.1692, idem F_Room_1/2/3) : ces 4 formulaires n'ont ni `OnSuccess` ni `OnFailure`. Un échec passe inaperçu. `F_Room_2` (Scr_Entretien_Encodage l.168-170) a `'HEL-ISE'` pour DataSource, mais son Item vient de `G_extincteurs`, une galerie de la liste Extincteurs (mauvaise liste, à vérifier sur copie). `F_Room_1` n'a pas d'Item.
- **[ÉLEVÉ] Heloise.** `Scr_Preview.Ic_Save` envoie le récépissé et lance `Send2sharepoint.Run` sans vérifier le résultat, avant les `Patch` de `Scr_Loading.OnVisible`. Le numéro a 3 chiffres dans Scr_Preview (l.18) et 4 dans Scr_Loading (l.4) : le PDF `-042` ne correspond pas à l'Item_ID `0042`.
- **[ÉLEVÉ] Documents.** L'`UpdateIf` de `ButtonCanvas3` (Scr_Doc_Mngt l.1825) filtre sur `Document.Value` (le titre) : il touche aussi les documents homonymes. À la l.608, `Launch(EncodeUrl(...AbsoluteUri))` encode aussi `https://` : lien mort.
- **[MOYEN] Formules mortes.** `Scr_SIPP_Extincteur.Ic_Mail` appelle `Uri.EscapeDataString` (fonction C#) et `Gal_Extincteurs`, inexistants. Trois `OnSelect: =` sont vides (`FeatureItemButton51_1`, `1_6`, `51_3`); 11 `Launch` visent des URL en dur. Dans toute l'appli : 0 `Errors()`, 2 `IfError`.
- **[MOYEN] Démarrage.** `App.OnStart` est entièrement commenté. Les collections lues par les UDF (`colSites`…) ne sont chargées que dans `Ecran de Démarrage.OnVisible` ; ailleurs, `GetCodeDuSite()` renvoie vide sans erreur. `Screen1.Form1` est un formulaire de test branché sur la vraie liste `'Liste des sites'`.

## 2. Propositions

**[P1] Import sûr — P1, M.** Faire une correspondance exacte (`Titre = …`) et rejeter les Titre vides. Afficher un aperçu avant d'écrire. Chaque `Patch` passe dans `IfError(…, Collect(colErreurs, …))`, puis un `Notify` donne le bilan. Bouton réservé à `EstAdminBIM` (formule nommée FR).
*Critère* : une ligne `…/001` modifie exactement 1 ligne ; une ligne sans Titre est rejetée et listée. *Risque* : la cible TETRIS est ambiguë (Q1).

**[P2] Création en masse — P1, M.** Calculer le QR depuis `CurrentElement.Titre`. Ne pas créer une ligne si son Titre existe déjà. Remplacer `TextCanvas1.Text=` par une variable. La borne Item_ID devient une formule nommée commune avec le chargement.
*Critère* : 3 lignes donnent 3 QR distincts ; relancer l'import crée 0 doublon. *Risque* : faible.

**[P3] Formulaires — P1, S.** `Set(var_Edit,false)` passe dans `OnSuccess`, et `OnFailure` affiche un `Notify(F.Error)` rouge. Corriger l'Item de F_Room_1 et F_Room_2. Remettre `var_Edit` à false dans chaque `OnVisible`.
*Critère* : dans le YAML V3, tout formulaire soumis a `OnSuccess` et `OnFailure` ; champ obligatoire vidé → message rouge, formulaire toujours en édition. *Risque* : faible.

**[P4] Heloise fiable — P1, M.** Écritures hors de `OnVisible`, derrière une action explicite, avec `IfError` sur le flux et sur chaque `Patch`. Une UDF FR `FormatNumRequete(n: Number): Text = Text(n; "0000");;` sert aux deux écrans. Mail seulement si succès.
*Critère* : nom du PDF = Item_ID ; un flux en échec ne produit aucun récépissé ; revenir sur l'écran ne crée pas de doublon. *Risque* : moyen (Q2).

**[P5] Correctifs ponctuels — P2, S.** `Ic_Mail` : utiliser `EncodeUrl` et `G_extincteurs`. l.608 : sans `EncodeUrl`, avec garde `IsBlank`. `ButtonCanvas3` : l'`UpdateIf` passe dans `Form4.OnSuccess`, filtré sur `Document.Id`.
*Critère* : le vérificateur d'application affiche 0 erreur de formule.

**[P6] Hygiène — P2, S.** Mettre les URL dans des formules nommées. Un `OnSelect` vide affiche « Module en préparation ». Retirer Screen1 et Screen2.
*Critère* : `Launch("https` et `OnSelect: =` vide ne figurent plus dans le YAML.

## 3. Questions pour Anand

1. La liste **TETRIS** est-elle une liste de test ou la vraie cible ? Qui peut importer ?
2. Peut-on numéroter les demandes Heloise avec l'`ID` renvoyé par `Patch`, au lieu de `CountRows+1` (non délégable, risque de doublons) ?

## 4. Contestation

Recoller redessinés Scr_Import, Scr_Creation_Bulk ou Scr_Loading sans corriger leurs écritures recopierait des bugs destructeurs : P1 à P4 passent avant le design.
