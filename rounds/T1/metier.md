# T1 — Siège métier (utilisateurs : intendance, SIPP, BIM/GED)

## 1. Constat

- **Trouver un local est lent.** Pour trouver un local, il faut renseigner 4 listes en cascade : `Scr_ISE.G_room.Items = Filter('HEL-ISE', BU=varSite&"/"&varBloc&"/"&varEtage)`. Aucun écran (ISE, Extincteurs, Prisme) ne permet de taper un code comme `CHJ/A/N00/001`. `G_extincteurs` exige le bloc (`StartsWith(BU.Value, varSite&"/"&varBloc&"/"&varEtage)`), donc impossible de lister un site entier. Pas d'export ni d'historique sur un local. `F_Room` n'a ni `OnSuccess` ni `OnFailure` : un enregistrement raté passe inaperçu.
- **Le changement de local Heloise est inaccessible et trompeur.** On n'arrive à `Scr_Home` que par `SCR_chargement Data Base` ← `Scr_Loading` ← `Scr_Preview` ← `Scr_modification` ← `Scr_Home` : la boucle est fermée, aucun menu n'y mène. `Scr_Loading.OnVisible` modifie HEL-ISE (`'Nom local'`, `Service`) tout de suite, alors que le mail (`Scr_Preview.Ic_Save`) annonce « en attente d'approbation SIPP ». Aucun champ statut n'existe. Les étapes « Création du backup » et « Envoi du récépissé » affichent « effectuée correctement » par un simple `Set(inventaire,true);Set(mailling,true)`. `Item_ID = CountRows(AddColumns(...))+1` n'est pas délégable : collision au-delà de 2000 lignes ou si deux personnes valident en même temps.
- **L'import TETRIS est dangereux.** `Scr_Import.ButtonCanvas4` filtre avec `Filter(TETRIS, StartsWith(Titre, CurrentElement.Titre))` : une ligne `…/001` écrase aussi `…/0010` à `…/0019`. Ni aperçu ni journal.
- **Indices et nomenclature ne sont pas fiables.** `ButtonCanvas3` lance `UpdateIf(... {Est_le_dernier:false})` puis `SubmitForm(Form4)` : si la soumission échoue, aucun indice n'est plus « dernier ». Le titre de document (`DataCardValue3.Value`, modifiable) suit l'ordre Projet-Phase-Pôle-Type-Disc-Tech-Site-Bloc-Étage. `Scr_Prisme.Subtitle2` affiche un autre ordre (Phase-Pôle-Site…). Aucun ne respecte PRISME (Pôle-Phase-Site-Bloc-Étage-Type-Discipline-Numéro_Indice_Date_Description). Le filtre site de `ComboBoxPhase_1` est figé sur `Pôle.Value = "PO1"`.
- **Les constats ne peuvent pas être saisis.** `Scr_Constat` (21 contrôles) ne contient ni Form ni AddMedia. L'écran de saisie `Scr_Entretien_constat` est orphelin (aucun `Navigate` vers lui). Son `G_room_1` lit `'Remarques Entretien'` sans filtre et son formulaire écrit dans HEL-ISE.
- **Neuf tuiles rouges et des routes fausses.**
  - Fond `Color.Red`/RGBA rouge : Scr_Select (BI, Billing), Scr_Intendance (Bio-Technique, Maintenance, Environnement), Scr_SIPP_Main (Centraux, Hydrants), File Type (Export), Entretien choix (`ImageContainer41_2`, la tuile Encodage pourtant fonctionnelle).
  - `OnSelect` vide : Environnement, Centraux incendie, Documentary Base Export. Absent : BI, Billing, Maintenance, les 2 Reporting.
  - Dans une même tuile, image et bouton divergent : Hydrants (bouton → Scr_ISE, image → Scr_BioTech_Choix), Plans d'évacuation (image → Entretien choix), ETMS (image → Scr_Intendance).
  - Le retour `Scr_Doc_Mngt.Icon9_4` mène à Scr_SIPP_Main, même quand on vient de Scr_ISE.

## 2. Propositions

**[P1] Recherche par code et fiche local complète.** P1.
- Ajouter dans Scr_ISE une zone de recherche `StartsWith(Titre; txt)` (délégable). La cascade devient facultative.
- La fiche affiche « modifié le/par » et les demandes du local (`Filter('Heloise - Room Change Request Details'; Room_Number=Titre)`).
- Mutualiser la recherche par une UDF FR réutilisée dans Extincteurs et Docs.
- **Critère** : taper `CHJ/A/N00/001` ouvre la fiche sans toucher aux listes, sans avertissement de délégation.
- **Coût** S. **Risque** : seuil de 5000 éléments si `Titre` n'est pas indexé (index à demander à Anand).

**[P2] Un flux Heloise accessible et honnête.** P1.
- Ajouter une tuile d'entrée (BIM ou Scr_ISE).
- Prendre l'ID depuis l'enregistrement que `Patch` renvoie : `Set(rec; Patch(...))`, puis `Text(rec.ID; "0000")`.
- Encadrer chaque étape par `IfError` : une étape en échec s'affiche en rouge.
- Supprimer l'étape « backup » ou la réaliser vraiment.
- Aligner le texte du mail sur le comportement réel.
- **Critère** : deux demandes consécutives reçoivent des ID distincts, et une écriture refusée n'affiche jamais « correctement ».
- **Coût** M. **Risque** : dépend de la question 1.

**[P3] Import TETRIS exact.** P1.
- Correspondance par `Titre = CurrentElement.Titre`.
- Écran d'aperçu : « N locaux modifiés », avec confirmation.
- Collection de journal exportable.
- **Critère** : importer `…/001` modifie exactement 1 enregistrement.
- **Coût** S. **Risque** : faible.

**[P4] Une seule fonction de nom PRISME et un indice courant sûr.** P1.
- Une UDF `NomPRISME(pôle; phase; site; bloc; étage; type; disc; num)` dans App.Formulas, utilisée en création (champ en lecture seule) et en affichage.
- Le `UpdateIf` passe dans `Form4.OnSuccess` en excluant `Form4.LastSubmit.ID`.
- Les versions sont triées par `IndiceNum`.
- **Critère** : après un échec forcé, l'ancien indice reste « dernier ». Après un succès, il y a exactement un « dernier » par document.
- **Coût** S. **Risque** : les titres existants ne sont pas renommés.

**[P5] Des menus déclaratifs, sans tuile morte.** P2.
- Une table nommée `Modules` {Clé; Titre; Écran; Statut}.
- Image SVG et clic générés par une seule UDF : image et bouton ne peuvent plus diverger.
- Une tuile « En préparation » est grise et inactive, jamais rouge.
- Le retour se fait par `Back()`.
- **Critère** : dans le YAML V3, 0 `OnSelect` vide, 0 `Color.Red` en Fill, un seul `OnSelect` par tuile.
- **Coût** M. **Risque** : les destinations de Hydrants et Plans d'évacuation sont à confirmer.

**[P6] Constats saisissables, extincteurs par échéance.** P2.
- Brancher la saisie (Form `'Remarques Entretien'` + photo) sur Scr_Constat.
- Extincteurs : vue site entier, tri par péremption croissante, filtre « ≤ 30 j / périmé », couleur selon `DateDiff`.
- **Critère** : un constat avec photo se crée en 3 clics et apparaît en tête de `Gallery5`, et choisir le seul site liste tous ses extincteurs, les périmés en premier.
- **Coût** M. **Risque** : les colonnes de 'Remarques Entretien' ne sont pas vérifiées.

## 3. Questions pour Anand

1. Une demande Heloise doit-elle modifier HEL-ISE **tout de suite** (comportement actuel) ou **seulement après approbation SIPP** ? La seconde option demande une colonne Statut dans `'Heloise - Room Change Request'`.
2. Les 8 modules sans écran (BI, Billing, Maintenance, Environnement, Centraux, Hydrants, Reporting, Export) : faut-il les afficher « En préparation » ou les masquer en V3 ?

## 4. Ce que je contesterais

Je contesterais tout siège qui fait passer les boutons SVG animés avant la correction des écritures (`Scr_Loading`, `Scr_Import`, `ButtonCanvas3`) : une belle tuile qui mène à un faux « effectuée correctement » ruine la confiance des gestionnaires.
