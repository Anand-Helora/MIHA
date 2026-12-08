# T7 — Fiabilité : parcours qui écrivent, collage, recette

## 1. ECC appliqué
- `click-path-audit` : chaque bouton qui écrit, tracé état par état, à la recherche des annulations en chaîne.
- `silent-failure-hunter` : erreurs collectées sans être affichées, écritures partielles sans trace.

## 2. Audit des parcours qui écrivent

**A. Local, « Avant → Après » (Scr_ISE)**

Séquence cible : Modifier → champs changés → « Écrire n changements » (désactivé pendant l'écriture) → relecture de `Modifié` → Patch → lecture.

- `Scr_ISE:2273` : Ic_Expand bascule `var_Edit`. Agrandir le PDF pendant la saisie fait perdre la saisie, sans message. Correction : ne changer que `ViewPdf`.
- `:2227` : Annuler ne fait pas `ResetForm(F_Room)`, la saisie abandonnée réapparaît.
- `:2255` : ni verrou (double appui) ni contrôle de conflit.
- `:1426` : `Item = G_room.Selected` deviendra une copie de la collection. Correction : `LookUp('HEL-ISE'; ID = gLoc.ID)`.

Correction : `gEcriture` vrai → relire `s` → si `s.Modifié <> gLoc.Modifié`, refus nommant `s.'Modifié par'`, sinon `IfError(Set(gLoc; Patch(…)))` → `gEcriture` faux. Relecture et Patch ne sont pas atomiques.

**B. Heloise (Scr_Preview, Ic_Save)**
- `:6` : le numéro vaut max(ID)+1, calculé à l'affichage. La vérification `:236` laisse passer deux enregistrements simultanés. Correction : créer la demande, puis `Item_ID = Text(gReq.ID;"0000")`, puis le PDF.
- `:266-278` : HEL-ISE est écrit avant le Détail. Correction : Détail d'abord, sinon un local change sans trace.
- `:287` : aucun `Items` ne lit colErreursRCR, colErreursImport ni colErreursCreation: erreurs invisibles. Correction : galerie d'erreurs.
- `:289` : `Send2sharepoint.Run` n'échoue que si le flux répond à Power Apps (à vérifier). Ni verrou ni relecture de `Modifié`.

**C. Extincteur (Scr_SIPP_Extincteur)**
- `:1787` et `:1759` : mêmes défauts que A.
- `Scr_Recherche:391` : le filtre porte sur le Titre : « CHJ/A/N00 » rend 0.

**D. Documents et indices (Scr_Doc_Mngt)**
- **Critique.** `:1906-1910` : le Document prend d'abord `Form2.LastSubmit`, alors que le Titre `:1733` prend d'abord `GalDocs.Selected`. Après une création, l'indice d'un autre document s'accroche au premier. Correction : une seule `gDocCible`.
- `:656` « Ajouter » : `varEditIndice` passe à true puis à false, et `varEdit` est basculé au lieu d'être posé.
- `:1657` : « Créer » ouvre l'indice avant le succès de Form2. Correction : déplacer dans `OnSuccess` (`:1126`). `:2323` n'a pas de verrou.
- `:636-640` : l'indice n'est pas recalculé après un ajout, d'où deux « B ».
- `:1967/:1711` : si la case reste décochée, il n'y a plus de « dernier ». Correction : `Update: true`.

**E. Import TETRIS (Scr_Import)**
- `:523/:566` : `ForAll` et `CountRows` ne sont pas délégables: troncature muette. Correction : ClearCollect, refus à 2 000 lignes.
- `:569` : après succès, l'appli ouvre HEL-ISE et non TETRIS. Correction : libellé « … dans TETRIS », bilan sur place.

## 3. Garde-fous de collage (pour chaque écran)
1. Créer une version nommée `avant-<écran>`.
2. Coller, puis mettre à jour les contrôles modernes.
3. Copier l'écran depuis Studio vers `relu/<écran>.pa.yaml`.
4. `tools/compare_collage.py` (à écrire) le compare au YAML prévu, après normalisation. Il compte les écarts sur `ThisItem.*`, `DataField`, `DataSource`, `Item`, les contrôles absents ou renommés (`_1`) et les événements.
5. Vérificateur : 0 erreur ; seuls les avertissements de délégation attendus.
6. Recommitter chaque `Navigate(Scr_X…;{…})` appelant.
7. Sélectionner une ligne de galerie avant de juger les formules de position.

**Seuil d'annulation** : un seul écart du point 4 ou une seule erreur → restaurer la version nommée, sans retouche à la main. Jusqu'à 5 écarts cosmétiques : recoller.

## 4. Recette
Données :
- Écritures via une copie « V3-recette » sur TETRIS (seul écart : le nom de la source).
- HEL-ISE reste en lecture.
- Extincteurs, Documents, Heloise : fiches `TEST/…`, avec l'accord d'Anand.

Scénarios :
1. Accueil → CHJ/A/N00/003 : au plus 3 actions et 5 s.
2. Repère « CHJ/A/N00 » : 4 extincteurs, 4 Nok, 2 expirés.
3. Coupe A, rangée S-3 : « 19 extincteurs dont 15 en défaut ».
4. Files : Défaut 172, Expiré 121, « 1 sur 296 ».
5. A puis B écrivent le même local : B est refusé, avec le nom de A.
6. 3 changements dont 1 annulé : 2 lignes et libellé exact. À 0 changement, bouton désactivé.
7. Double appui sur Écrire : une seule nouvelle version SharePoint.
8. PDF agrandi pendant la saisie : saisie conservée. Annuler puis Modifier : valeurs du serveur.
9. Mode avion pendant l'écriture : message, bouton réactivé, rien d'écrit.
10. Heloise, 1 local inconnu sur 2 : erreur visible, pas de mail, Détail de l'autre présent.
11. 3 demandes : `Item_ID = Text(ID;"0000")`, et le même numéro dans le PDF.
12. Créer A, puis 2 indices sur B : les deux liés à B, lettres B puis C, un seul « dernier ».
13. Import de 10 lignes (Titre vide, Titre inconnu, « 12,5 ») : 8 mises à jour, 2 motifs affichés, valeur 12.5.
14. Import de 2 001 lignes : refus, aucune écriture.

## 5. Ordre (sûreté)
0. Versions nommées, V3-recette ; comparateur testé sur Scr_Menu (sans écriture).
1. **Corrections d'écriture sur les écrans actuels** (T2 R1–R3 et §2), avant toute refonte : la recette porte sur du code connu.
2. Socle App.Formulas (aucune écriture).
3. Écrans de lecture, validés par 1–4 avant qu'on écrive d'après leurs chiffres.
4. Fiche 360 sur TETRIS (scénarios 5 à 9), puis HEL-ISE.
5. Heloise (scénarios 10–11), après les réponses d'Anand.
6. Documents (12), puis Import (13–14).

Règles :
- coller l'écran cible avant ses appelants ;
- aucun écran qui écrit n'est relié au menu avant que sa recette soit verte.
