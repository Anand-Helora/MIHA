# T1 — Siège métier (intendance, SIPP, BIM/GED)

## 1. Constat

- **Trouver un local prend 4 listes.** `Scr_ISE.G_room.Items = Filter('HEL-ISE', BU=varSite&"/"&varBloc&"/"&varEtage)`. Aucune recherche par code dans ISE, Extincteurs ou Prisme. `G_extincteurs` exige le bloc. Ni export ni historique d'un local. `F_Room` n'a ni `OnSuccess` ni `OnFailure`.
- **Heloise est inaccessible et trompeur.** On atteint `Scr_Home` seulement par la boucle `Scr_modification` → `Scr_Preview` → `Scr_Loading` → `SCR_chargement Data Base` → `Scr_Home` : aucun menu n'y mène.
  - `Scr_Loading.OnVisible` modifie HEL-ISE tout de suite, alors que le mail (`Ic_Save`) annonce « en attente d'approbation SIPP ».
  - « Backup » et « Récépissé » affichent « effectuée correctement » par un simple `Set(inventaire,true);Set(mailling,true)`.
  - `Item_ID = CountRows(...)+1` : non délégable, doublons possibles.
- **L'import TETRIS est dangereux.** `Scr_Import.ButtonCanvas4` filtre avec `StartsWith(Titre, CurrentElement.Titre)` : la ligne `…/001` écrase aussi `…/0010-0019`. Ni aperçu ni journal.
- **Indices et nomenclature ne sont pas fiables.**
  - `ButtonCanvas3` lance `UpdateIf(...{Est_le_dernier:false})` puis `SubmitForm(Form4)` : en cas d'échec, plus aucun indice n'est « dernier ».
  - Le titre de document (`DataCardValue3`, modifiable) suit l'ordre Projet-Phase-Pôle-Type-…, et `Scr_Prisme.Subtitle2` un autre ordre. Aucun ne respecte PRISME.
  - `ComboBoxPhase_1` est figé sur `Pôle.Value = "PO1"`.
- **Constats non saisissables.** `Scr_Constat` n'a ni Form ni AddMedia ; `Scr_Entretien_constat` est orphelin et son formulaire écrit dans HEL-ISE.
- **Neuf tuiles rouges et des routes fausses.**
  - Rouges : BI, Billing, Bio-Technique, Maintenance, Environnement, Centraux, Hydrants, Export, et Encodage (`ImageContainer41_2`), pourtant fonctionnel.
  - 8 boutons ont un `OnSelect` vide ou absent.
  - Image et bouton divergent : Hydrants (bouton → ISE, image → BioTech), Plans d'évacuation.
  - `Scr_Doc_Mngt.Icon9_4` renvoie toujours vers SIPP_Main.

## 2. Propositions

**[P1] Recherche par code et fiche local complète.** P1.
- Une UDF FR de recherche `StartsWith(Titre; txt)` (délégable), réutilisée dans ISE, Extincteurs et Docs.
- La fiche affiche « modifié le/par » et les demandes Heloise du local.
- **Critère** : taper `CHJ/A/N00/001` ouvre la fiche sans passer par les listes, sans avertissement de délégation.
- **Coût** S. **Risque** : seuil de 5000 éléments si `Titre` n'est pas indexé.

**[P2] Un flux Heloise accessible et honnête.** P1.
- Tuile d'entrée ; ID tiré de `Set(rec; Patch(...))`.
- Chaque étape sous `IfError` ; étape « backup » factice supprimée.
- Texte du mail aligné sur le comportement réel.
- **Critère** : deux demandes reçoivent des ID distincts, et une écriture refusée n'affiche jamais « correctement ».
- **Coût** M. **Risque** : dépend de la question 1.

**[P3] Import TETRIS exact.** P1.
- Correspondance par `Titre = CurrentElement.Titre`.
- Aperçu « N locaux modifiés », puis confirmation.
- **Critère** : importer `…/001` modifie exactement 1 enregistrement.
- **Coût** S. **Risque** : faible.

**[P4] Une seule fonction de nom PRISME et un indice sûr.** P1.
- UDF `NomPRISME(...)` dans App.Formulas, utilisée en création (champ en lecture seule) et en affichage.
- Le `UpdateIf` passe dans `Form4.OnSuccess` en excluant `LastSubmit.ID`.
- **Critère** : après un échec, l'ancien indice reste « dernier ». Après un succès, il y a exactement un « dernier » par document.
- **Coût** S. **Risque** : les titres existants ne sont pas renommés.

**[P5] Des menus sans tuile morte.** P2.
- Une table nommée `Modules` {Clé; Écran; Statut}.
- Un seul SVG cliquable par tuile, généré par une UDF.
- « En préparation » s'affiche en gris et inactif, jamais en rouge.
- Le retour se fait par `Back()`.
- **Critère** : dans le YAML V3, 0 `OnSelect` vide, 0 Fill rouge.
- **Coût** M. **Risque** : les destinations de Hydrants et Évacuation sont à confirmer.

**[P6] Constats saisissables, extincteurs par échéance.** P2.
- Formulaire avec photo sur Scr_Constat.
- Extincteurs : vue par site, tri par péremption, filtre « ≤ 30 j / périmé ».
- **Critère** : constat avec photo créé en 3 clics ; le site seul liste les extincteurs, périmés en tête.
- **Coût** M. **Risque** : les colonnes de 'Remarques Entretien' ne sont pas vérifiées.

## 3. Questions pour Anand

1. Une demande Heloise doit-elle modifier HEL-ISE **tout de suite** ou **après approbation SIPP** ? La seconde option demande une colonne Statut dans la liste.
2. Les 8 modules sans écran : faut-il les afficher « En préparation » ou les masquer ?

## 4. Ce que je contesterais

Je contesterais tout siège qui fait passer les SVG animés avant la correction des écritures (`Scr_Loading`, `Scr_Import`, `ButtonCanvas3`) : une belle tuile menant à un faux succès ruine la confiance.
