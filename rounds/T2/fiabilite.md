# T2 — Siège fiabilité (ECC silent-failure-hunter)

Sans `REPONSES_ANAND.md`. Formules complètes, invariant en-US, prêtes à coller : `T2/fiabilite_formules.yaml`.

## 1. Votes

- **metier [P3]** Import exact — POUR : c'est mon [P1], plus le rejet listé des Titre vides.
- **metier [P4]** Indice sûr — POUR SI le filtre porte sur `Document.Id` et `ID < LastSubmit.ID` : `Document.Value` touche les homonymes.
- **performance [P3]** Numérotation, écriture groupée — POUR SI chaque local garde ses `CB_Local`/`CB_Service` : le `With({vLocal…})` unique écrirait le même nom sur tous les locaux.
- **performance [P2]** Une requête par ligne — POUR SI `Titre = imp.Titre` : avec `StartsWith`, l'aperçu de `…/001` montre `…/0010`.
- **performance [P1]** Supprimer `alldata` — POUR : efface l'écart 70 000/72 000.
- **ux [P4]** Retours d'enregistrement — POUR : identique à mon [P3].
- **contradicteur [P4]** Contrôles modernes mis à jour d'abord — POUR : mes formules lisent `DropdownCanvas1.Selected.Value` ; une sortie renommée écrirait du vide.
- **design [P3]** Clic animé puis `Timer` — POUR SI aucun bouton qui écrit n'est différé.
- **architecte [P3]** Remplacement progressif — POUR SI le lot 0 ci-dessous précède le premier collage.

## 2. Conflits

1. **Refonte avant écritures** (architecte [P3] contre metier et contradicteur). Le lot 0 modifie les propriétés des écrans V3 actuels, sans recollage. *Critère* : sur le ré-export précédant le premier collage, `StartsWith(Titre, CurrentElement`, `UpdateIf('Helora - Documents Indice`, `Launch(EncodeUrl(` = 0 ; chaque `SubmitForm(X)` a `X.OnSuccess` et `X.OnFailure`.
2. **Clic animé contre double écriture** (design [P3] contre contradicteur [P6]). Boutons d'écriture : pas de `Timer`, `DisplayMode` désactivé pendant l'exécution. *Critère* : double clic sur « Créer », 3 lignes → TETRIS +3.
3. **Groupé contre ligne à ligne** (performance [P3]). Groupé pour les indices (valeur unique), ligne à ligne pour Heloise. *Critère* : 2 locaux aux noms différents → 2 noms dans HEL-ISE ; local introuvable listé.

## 3. Liste révisée — ordre d'application

Prérequis : version nommée, contrôles modernes à jour, ré-export, liste de test.

**Lot 0, avant toute refonte visuelle (écrans atteignables) :**

1. **[R1] Encodage neutralisé — S.** `F_Room_2` (`'HEL-ISE'`) reçoit `G_extincteurs.Selected` : `SubmitForm` écrit dans le local qui porte l'ID de l'extincteur.
   ```yaml
   F_Room_2.DisplayMode: =DisplayMode.View
   Icon5_7.Visible: =false
   ```
   *Critère* : aucun `SubmitForm(F_Room_2)` atteignable.
2. **[R2] Import exact — M.** `LookUp(TETRIS, Titre = e.Titre)`, rejet listé dans `colErreursImport`, `IfError` par ligne, `Project_Info` conservé sans projet, nombres `Value(Substitute(x, ",", "."), "en-US")`, navigation seulement sans erreur. *Critère* : `…/001` modifie 1 ligne ; Titre vide listé.
3. **[R3] Formulaires, indice, liens — S.**
   ```yaml
   F_Room.OnSuccess: |-
     =Set(var_Edit, false); Notify("Local " & F_Room.LastSubmit.Titre & " enregistré", NotificationType.Success)
   F_Room.OnFailure: |-
     =Notify("Échec de l'enregistrement, rien n'a été modifié. " & F_Room.Error, NotificationType.Error)
   Icon5.OnSelect: =SubmitForm(F_Room)
   ButtonCanvas3.OnSelect: =SubmitForm(Form4)
   ```
   Idem `F_Room_3`/`Icon5_8`. `Form4.OnSuccess` retire l'ancien « dernier » (`Patch` groupé sous `IfError`) ; `Image19` : `Launch` sans `EncodeUrl`, garde `IsBlank` ; `Ic_Mail` : `EncodeUrl`, `G_extincteurs`. *Critère* : champ obligatoire vidé → message rouge, édition conservée ; indice refusé → l'ancien reste « dernier ».

**Avant rattachement au menu (inatteignables aujourd'hui), sinon archivage :**

4. **[R4] Heloise — M.** Numéro `Text(max(ID)+1, "0000")` calculé une fois dans `Scr_Preview.OnVisible`, vérifié avant écriture ; écritures déplacées de `Scr_Loading.OnVisible` vers `Ic_Save` : demande, locaux, détails sous `IfError`, flux et mail seulement si tout réussit. *Critère* : PDF et `Item_ID` identiques ; revisiter `Scr_Loading` = 0 écriture.
5. **[R5] Création en masse — M.** QR depuis `e.Titre`, doublons refusés, projet obligatoire, `ButtonCanvas6_4` supprimé. *Critère* : 3 lignes → 3 QR distincts ; relance → 0 création.

Abandonnés : mon [P6] (repris par ux [P3]), l'aperçu avant import (refonte d'écran), `EstAdminBIM` (Q2).

## 4. Questions pour Anand

1. Une demande Heloise modifie-t-elle HEL-ISE **tout de suite** (le mail doit le dire) ou **après approbation SIPP** (le `Patch('HEL-ISE', …)` d'`Ic_Save` est retiré) ?
2. `TETRIS` est-elle la liste de production, et qui peut importer ?
