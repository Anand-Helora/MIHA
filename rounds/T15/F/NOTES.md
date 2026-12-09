# T15 — Fusion F : historique de l'étage (base B, frise A)

`t15.py` est autonome. Il est appliqué après `rounds/T14/F/optim.py` : `ecran(nom, yaml)`, plus `formules(en)` qui
vérifie que les noms sont libres. `essai.py` → **Résultat : OK**.

Intégration dans `tools/miha_t14.py` (ou un `miha_t15.py`) :
`y2 = bloc(types_iferror(nom, T15.ecran(nom, O.ecran(nom, y))))`. L'ordre avec `types_iferror` n'a pas d'effet (vérifié).

## Retenu de B
- Les tuiles de la Coupe posent **`gEtageMode`**. Rien n'est initialisé : sans choix, on est en mode Locaux.
- Lecture du journal et de Heloise (requêtes délégables) dans les 3 chemins de lecture d'étage.
  - Si l'étage est à relire, les deux lectures se font **dans le même `Concurrent`** que la lecture de HEL-ISE.
  - Si l'étage est en cache, journal et Heloise sont lus en `Concurrent` entre eux.
  - En mode Services, rien n'est lu.
- Cache `gHistCle` + `gHistQuand` (10 min). La clé n'est posée que si les deux lectures ont réussi.
- `eta_galServices.Items` = `If(gEtageMode = "services", <formule d'origine>)`. Le titre, le sous-titre et la galerie
  des services ne changent pas en mode Services ; ils sont simplement masqués en mode Locaux.
- Le clic reprend la mécanique de `eta_galLocaux` (`locSel` : bascule de la sélection, sinon fiche). La ligne est
  désactivée si le local n'est plus dans HEL-ISE (`ID` vide).

## Retenu de A
- La frise : fil, point en anneau (SVG clair/sombre), n° en accent dans la gouttière, Champ en gras, date à droite,
  Avant barré (sauf « vide ») → Après en gras, motif en italique 10 (sur 2 lignes depuis D1), ligne de 78 px.
- Le libellé Pourquoi : l'origine n'est écrite que pour « Changement d'utilisation » ; sinon motif, puis « demande … ».
- Pour Heloise, on n'affiche que ce qui change : « Nom et service », « Service » ou « Nom du local ».
- Le sous-titre : « n changements · dernier le jj/mm/aaaa · un clic ouvre la fiche », avec « lecture incomplète » ou
  « Historique non lu · Actualiser pour réessayer » selon le cas.

## Colonnes de `colHistEtage`, préparées une seule fois
Tri, Quand, Jour, Qui, Code, Num, Local, ID, Champ, Avant, **AvantW**, Apres, **Fin**, Quoi, Pourquoi.
- `AvantW` est calculé à la préparation (formule en D2 ci-dessous). `Jour` remplace le
  `Text(ThisItem.Tri…)` de A dans les lignes.
- Résultat : **aucun calcul par ligne** dans la galerie. L'essai interdit LookUp, Filter, Count…, Text,
  LargeurTexte, Split… dans les enfants.
- Seule exception : l'image du point (concaténation de texte avec `gPal`), qui ne parcourt aucune collection.

## Défauts corrigés
1. **IfError de la lecture d'étage**, 3 copies : OnVisible, `eta_btnVoir`, `eta_btnCharger`.
   - Avant : la branche normale finissait par `Clear(colTmp)`, une table.
   - Maintenant, les deux branches finissent par un booléen : `…; Clear(colTmp); Set(gEtageOk, true)` en temps normal,
     `Set(gMsg, …); Set(gEtageOk, false)` en cas d'erreur.
   - L'essai contrôle maintenant **tous** les IfError des formules touchées, pas seulement les nouveaux.
2. **« Réécrire le journal »** : `Set(gHistCle, "")` est ajouté dans Scr_Local (`loc_lblRejouer`) et dans
   Scr_Influences (`inf_lblRejouer`).
   - Les autres invalidations restent : entrée de Relire et d'Utilisation, Actualiser.

## Relecture de A (RELECTURE_F.md) : corrections appliquées
Chaque correction a son contrôle dans `essai.py`.
- **D1** : le motif passe sous la gouttière, sur 2 lignes (x 32, 290 × 34, retour à la ligne, aligné en haut). La
  ligne fait maintenant **78 px**, soit 4 lignes visibles.
- **D2** : `AvantW` = `Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true)))`. C'est
  l'ancienne valeur qui cède la place à la nouvelle ; le calcul est fait à la préparation.
- **D3** : `eta_lblServEff` garde son `Visible` d'origine. Avec un filtre de service actif, il s'affiche donc dans
  les deux modes.
  - En mode Locaux : « Retirer le filtre », x 1210, largeur 120.
  - En mode Services : `If(...)` rend « Tout afficher », 1240 et 90, les valeurs d'origine.
  - Le filtre venu de « Aller à » se retire donc sur place.
- **D4** : colonne `Fin`, `false` à la préparation, puis `Patch(colHistEtage, Last(colHistEtage), {Fin: true})` une
  fois. `eta_rectHistFil.Height` = `If(ThisItem.Fin, 13, 78)` : le fil s'arrête au dernier point.
- **D5 non appliqué** : la sélection visible dans la frise demanderait un `in colSel` par ligne, contraire à la règle
  « aucun calcul par ligne ». La sélection reste visible dans la liste centrale.

## Données réelles (écrites par l'architecte, « Créé » dans le passé)
- **Journal, 12 lignes 2023-2026 de CHJ/A/N00/001** :
  - `StartsWith(Title, "CHJ/A/N00/")` les prend ;
  - Avant vide donne « vide » ;
  - tri par `'Créé'` décroissant.
- **12 lignes de tests de déc. 2026** : affichées aussi si leur `Title` est à cet étage. Ce sont de vraies lignes du
  journal, la plus récente en tête.
- **Heloise 0101 et 0102** : `Room_Number` = CHJ/A/N00/001 et `ID_Request` sans « M », donc affichées.
  - 0102 est le plus récent du jeu (18/11/2026, « Nom et service : Dégagement · Circulations → test · test ») ;
    les tests de décembre passent devant s'ils sont sur cet étage.
- **0005 et 0011 (anciennes V2)** : affichées sur l'étage de leur `Room_Number`, car leur ID ne commence pas par « M ».
- **Contrôle de l'essai** : simulation des filtres et de la préparation sur `rounds/T15/A/historique_001.json`.
  Résultat : 14 lignes (12 + 2), aucun champ vide, la plus récente au 18/11/2026.
- **Nom du local** : `LookUp` par `Title` sur les locaux de l'étage, ce qui donne « 001 · test ». Cela ne dépend pas
  de `LocalID`.

## Table C (niveaux « N01b »)
- Non touchés : `BlocsDe`, `eta_galNiv`, `eta_ddBloc`, et tous les contrôles de Scr_Coupe sauf `cou_btnAcces.OnSelect`.
  L'essai le vérifie : appels `BlocsDe(…)` identiques, propriétés de ces contrôles identiques.
- Les 3 formules de lecture d'étage sont réécrites en bloc `|-`, avec le même texte autour des parties insérées. Si C
  remplace un texte dans ces formules, l'appliquer **avant** t15, ou viser un passage hors de `ETAGE_LIT` et de
  `TEST_ETAGE`.

## Limites
- **Délégation** : au-delà de la limite de lignes de l'appli pour un même étage (500 ou 2000), le journal serait
  tronqué.
- **Fraîcheur** : un changement fait par un autre utilisateur peut apparaître jusqu'à 10 min plus tard (même règle
  que T14).
- **Non mesuré** : à faire en aperçu avec la sonde T14 (Coupe → Locaux, étage non lu puis lu ; Étage → fiche → retour).
