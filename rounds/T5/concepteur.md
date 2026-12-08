# T5 — Concepteur génératif : trois NoraH au-delà du back-office

## 1. L'ECC appliqué
Lus : `gan-style-harness`, `gan-generator`, `gan-planner`.
- **Générer sans s'auto-noter** : la table 6 juge ; chaque concept porte un risque et un test vérifiable.
- **Ambition délibérée, flux explicites** : concepts nommés, « clique X, voit Y ».
- **La forme suit le contenu** (anti-slop) : bâtiment et échéances appellent coupe, règle, cartouche, pas une grille de tuiles.

## 2. Idées fortes (briques communes)
Données : `colExt` = les 296 extincteurs chargés une fois (agrégats exacts) ; HEL-ISE (57 244 locaux) n'est jamais agrégé, on charge un étage par `StartsWith(Titre; "CHJ/A/N00")` (Titre indexé). Tout SVG reçoit `gPal` (clair et sombre), sans `<text>`.

**[I1] Coupe générée.** Problème : la localisation est une suite de listes. On voit la coupe du site : blocs en colonnes, étages empilés (Helora - Business Units), chaque dalle marquée de ses extincteurs à la pire échéance ; clic sur une dalle = étage choisi. PA : galerie des blocs, galerie imbriquée des étages, Image `DalleSvg(...)`. Risque : ordre des codes d'étage (UDF `RangEtage`).

**[I2] Damier d'étage.** Locaux en cases ordonnées par Numéro ; calques Amiante, RX ?, Produit dangereux ?, Contrôlé ?, Climatisé ? ; la case choisie reçoit sa cote (surface, périmètre). PA : galerie `WrapCount`, `CelluleSvg(ThisItem; gCalque)`. Risque : HEL-ISE n'a pas de géométrie ; l'écran l'écrit : « schéma ».

**[I3] Règle du parc.** Tout le parc, pas un extincteur (T4) : jours (échu ‹ aujourd'hui › +60 j, seuil à valider), un trait par extincteur, chaud avant échéance, Danger une fois échu. Données : Date de péremption, Expiré ?, Statut. PA : UDF `RegleSvg`. Risque : SVG au-delà de 3 ko, regrouper par jour.

**[I4] Repère analysé.** UDF `Repere(texte): TLoc` reconnaît par `Match` un local (`CHJ/A/N00/003`), un BU, un extincteur (`…/EXTIN01`), un code document (`PEXP-PO2-SCH-SEC-EVA-BUI-A-N00`, lu par la fin). Risque : codes hors norme (8 ou 9 segments selon la phase).

**[I5] File « Suivant ».** Ouvrir un élément transmet le reste de la file (`Navigate(…; {File: …})`) ; Suivant enchaîne sans menu. Risque : « traité » ne vit qu'en session (aucune écriture SharePoint sans Anand).

## 3. Trois concepts
**A. Coupe** : on entre comme dans le bâtiment (I1, I2). **B. Vigie** : on entre par ce qui demande attention (I3, I5). **C. Repère** : on entre par le code (I4).

| | A · Coupe | B · Vigie | C · Repère |
|---|---|---|---|
| Accueil | Site (Combobox), coupe sur 70 % ; à droite, dernière localisation (`gCtx`), extincteurs échus du site. | « À traiter », effectifs réels : extincteurs échus, ≤ 60 j, Nok ; demandes Heloise 7 j ; locaux modifiés 7 j (`Modifié` indexé ; au-delà de 2 000, « 2 000 et plus ») ; indices déposés 7 j. Bascule Direction / BIM. | Un champ, `SetFocus` à l'arrivée ; repères de la session ; verbes Extincteurs, Documents, PRISME. |
| Navigation | Site → dalle → case ; mini-coupe cliquable dans l'en-tête = fil d'Ariane. | Chaque ligne ouvre l'écran, cause en bandeau ; Suivant. | Cartouche Site / Bloc / Étage / Local : chaque case remonte d'un niveau. |
| Inventaire | Damier + Data Grid ; clic case = fiche ; ligne choisie = case marquée (sens unique, `DefaultSelectedItems` ignoré). | Data Grid de l'étage, puce « modifiés 7 j ». | Data Grid filtrée par le préfixe tapé, fiche à droite. |
| Extincteurs | Pastilles sur la case de leur Local (Local ↔ Numéro, même BU) ; fiche photo, Benor, Cartouche. | File par échéance sous la règle du parc ; Contrôler → fiche → Suivant. | `EXTIN` ou un BU → onglets de statut à effectifs. |
| Documents | Effectif de documents par dalle (`BU: Etage`) ; clic → documents et plans PRISME de l'étage. | Fil des indices : document, ancien → nouvel indice, date, PDF. | Code document éclaté en puces (pôle, type, discipline, technique, site, bloc, étage) ; changer une puce relance. |
| Signature | Trait 1,5 px, dalles, cote verticale chaude sur l'étage choisi. | La règle : aiguille « aujourd'hui », graduations chaudes. | Le cartouche des plans ; segment reconnu = cote chaude. |
| Mouvement | Étages posés de bas en haut (40 ms) ; dalle épaissie, damier ouvert par numéro (Timer 180 ms). | Aiguille tracée une fois ; lignes par urgence ; traité = cote fermée en coche. | Cases remplies à la saisie ; résultats en fondu. |
| Power Apps | UDT `TEtage`, `TLoc` ; UDF `DalleSvg`, `CelluleSvg` ; galeries imbriquées ; composant `cmpMiniCoupe`. | UDT `TAlerte` {Source; Code; Raison; Niveau; Echeance; Cible} ; formule nommée `Alertes` ; galerie groupée. | UDF `Repere`, `CartoucheSvg` ; composant `cmpRepere` dans `cmpEntete` ; Tab list. |
| Risque | Damier pris pour un plan ; une requête par étage. | Seuils et bruit à valider ; « traité » non persistant. | Recherche par nom non délégable ; pas de raccourci clavier global. |
| Test | Accueil → fiche `CHJ/A/N00/003` en 3 clics, sans liste déroulante. | Chaque effectif de l'accueil = lignes ouvertes. | Un code document remplit les puces sans autre geste. |

Animations ≤ 300 ms, une fois, sans `infinite` ; `gAnim` faux = statique.

## 4. Ce que la table 4 a eu raison de faire
- Le trait de cote chaud, seule marque graphique (ici d'étage, de surface, de cartouche).
- Liste + fiche sans défilement horizontal à 1366 px.
- Écriture sûre : Modifier explicite, Enregistrer désactivé pendant l'écriture, `gCtx` mémorisé.
