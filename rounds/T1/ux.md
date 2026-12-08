# T1 — Siège UX (parcours, navigation)

École ECC : *frontend-patterns* (un seul état partagé plutôt que des copies) et *loop-design-check* (acceptation décidable par machine, plus une borne).

## 1. Constat

- **Parcours profonds.** Depuis `Ecran de Démarrage` (clic obligatoire sur `Image4`) : local = 11 clics (tuile, 4 listes Pôle/Site/Bloc/Étage, local) ; extincteur = 13 clics, 5 écrans (`Scr_Select › Scr_Intendance › Scr_SIPP_Main › Scr_SIPP_Extincteur`) ; document PRISME = 11 clics, pôle figé par `ComboBoxPhase_1.Items` (`Pôle.Value = "PO1"`, digest l.1252).
- **Contexte perdu.** Les `OnVisible` de `Scr_ISE` (l.796), `Scr_SIPP_Extincteur` (l.1309), `Scr_Doc_Mngt` (l.280-288) vident les listes ; la chaîne Pôle→Étage existe en 6 copies. `Scr_Doc_Mngt` reçoit `varPole…varEtage` de `Scr_ISE.Icon2` mais ses listes n'ont pas de `Default` : filtre actif invisible.
- **« Accueil » imprévisible.** `Icon.Home` mène à 5 destinations plus `Back()` : `Scr_Select`, `Scr_Intendance`, `Scr_SIPP_Main` (même depuis `Scr_Doc_Mngt`, ouvert seulement depuis `Scr_ISE`), `Scr_Select_Building_info_modeling`, `Back()` (Prisme).
- **Tuiles mortes ou contradictoires.** 8 tuiles sur 29 sans action (BI Mastering, Billing, Maintenance, Environnement, Centraux incendie, Reporting ×2, Documentary Base Export). 5 tuiles où image et bouton divergent : Bio-Technique et Hydrants (image → `Scr_BioTech_Choix`, bouton → `Scr_ISE`), Plans d'évacuation (image → `Scr_Entretien choix`, bouton → `Scr_Prisme`), `ETMS`/`ETMS_1` (image → `Scr_Intendance`). 6 tuiles ouvrent SharePoint sans l'annoncer.
- **Aucun retour d'enregistrement.** `F_Room`, `F_Room_2`, `F_Room_3` sans `OnSuccess`/`OnFailure` ; `Icon5` = `SubmitForm(F_Room);Set(var_Edit,false)` : échec silencieux. `Ic_Expand` bascule aussi `var_Edit`. Aucun état vide, alors que `G_room` reste vide tant que les 4 filtres manquent.
- **Ni recherche ni langue unique.** Aucune saisie libre filtrante. « Building Inventory Management », « Doc's Type Management », « Update/Refresh/Upload/Reset », « LvL » ; « Nora », « NoraH », « Helo-ise » ; emojis en description.
- **9 écrans sur 24 inatteignables** depuis le démarrage : grappe `Scr_Home`/`Scr_modification`/`Scr_Preview`/`Scr_Loading`/`SCR_chargement`, plus `Scr_Creation_Bulk`, `Scr_Entretien_constat`, `Screen1`, `Screen2`.

## 2. Propositions

**[P1] Contexte persistant** — P1 · M · risque : filtre oublié.
Global `gCtx` {Pole, Site, Bloc, Etage} posé par `Set(gCtx, Patch(gCtx, {…}))` dans les `OnChange` ; `Default` des listes = `gCtx.*` ; plus de `Reset` en `OnVisible`. Bandeau « CHJ › Bloc A › Étage 2 » avec icône SVG « effacer ».
*Acceptation* : étage choisi dans Locaux, puis Extincteurs → liste déjà filtrée ; `Reset(Dropdown_` en `OnVisible` = 0.

**[P2] Barre latérale + fil d'Ariane** — P1 · L · risque : tout recoller ; garder les anciens menus jusque-là.
Rail gauche (64/220 px) : Locaux · Sécurité incendie (Extincteurs, Plans d'évacuation) · Entretien (Constats, Encodage) · Documents (Gestion documentaire, PRISME) · Référentiels (« ouvre SharePoint »). Galerie sur la table nommée `NavItems` (App.Formulas, FR), icônes SVG par UDF, `OnSelect = Switch(ThisItem.Cle, …)`, entrée active via `App.ActiveScreen.Name`, contrôles suffixés par écran. Fil d'Ariane en en-tête. Démarrage sans clic.
*Acceptation* : profondeur maximale ≤ 2 (4 aujourd'hui) ; « Accueil » = une seule destination ; extincteur d'un étage déjà choisi en ≤ 2 clics.

**[P3] Une tuile = une action** — P1 · S · risque faible.
Chaque carte restante = un seul `Image` SVG cliquable (`AccessibleLabel`, `HoverFill`), cible lue dans `NavItems` ; modules non livrés retirés.
*Acceptation* : 0 `OnSelect` vide ; 0 tuile à double cible ; chaque `Launch` annoncé.

**[P4] Retours d'enregistrement et états vides** — P1 · S · risque faible.
`OnSuccess` : `Set(var_Edit,false)` + `Notify("Local " & F_Room.LastSubmit.Titre & " enregistré", NotificationType.Success)` ; `OnFailure` : `Notify(F_Room.Error, NotificationType.Error)`, on reste en édition. `Ic_Expand` ne touche plus `var_Edit`. États vides qui disent quoi faire (`IsEmpty(G_room.AllItems)` → « Choisissez un étage »).
*Acceptation* : champ obligatoire vidé puis enregistrement → message, saisie conservée ; 0 galerie de données sans état vide.

**[P5] Recherche globale** — P2 · M · risque : préfixe seulement ; colonnes PRISME à vérifier.
Champ d'en-tête → `Scr_Recherche` en 3 blocs : `Filter('HEL-ISE', StartsWith(Titre, txt))`, idem Extincteurs et `PRISME` (délégable), 3 caractères minimum. Un résultat renseigne `gCtx` depuis `BU` et ouvre la fiche.
*Acceptation* : numéro de local connu → fiche en ≤ 3 actions, sans avertissement de délégation.

**[P6] Libellés français, nom unique « NoraH »** — P2 · S · risque : garder les sigles métier (BIM, GMAO).
*Acceptation* : 0 occurrence des libellés anglais cités, 0 emoji dans les `Text`.

## 3. Questions pour Anand

1. Les 9 écrans inatteignables : rattacher au rail, archiver ou supprimer en V3 ?
2. PRISME limité au pôle `PO1` : volontaire ou à ouvrir à tous les pôles ?

## 4. Ce que je contesterais

Un SVG animé ne raccourcit pas un parcours de 13 clics : redessiner les menus à tuiles en cascade sans les sortir de la navigation principale ne suffit pas.
