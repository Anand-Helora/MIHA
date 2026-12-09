# T15 — Table B (code-reviewer + performance-optimizer) : historique de l'étage

Livrables : `t15_b.py` (`ecran(nom, yaml) -> yaml`, remplacements exacts avec `assert`), `essai_b.py` (résultat : **OK**).
Mise en forme sobre ; le design revient à la table A (fusion sur les noms ci-dessous).

## 1. Bascule Locaux / Services (Scr_Coupe)
- `cou_btnAcces.OnSelect` : `If(ThisItem.pret, Set(gEtageMode, ThisItem.k); Navigate(Scr_Etage, …), …)`.
  `ThisItem.k` vaut déjà « locaux » ou « services » dans `cou_galAcces.Items` : aucune formule en plus dans la galerie.
- Les autres chemins (retour de la fiche, fil d'Ariane, « Aller à ») ne touchent pas `gEtageMode` : dernier choix gardé.
- Défaut **Locaux** sans initialisation : le test est `gEtageMode <> "services"` (vide = Locaux).

## 2. Lecture de l'historique (Scr_Etage)
Les trois chemins de lecture d'étage (OnVisible, `eta_btnVoir` = changement d'étage, `eta_btnCharger` = Actualiser)
reçoivent le même traitement (3 remplacements exacts) :
1. **Avant** : `gHistLire` = mode Locaux **et** pas de cache valable (`gHistCle = clé d'étage` et moins de 10 min).
2. **Lecture d'étage nécessaire** : `Concurrent(lecture HEL-ISE existante, journal, Heloise)` ; trois branches, aucune
   variable commune (`colTmp/colLocaux/colEtagesLus/gMsg` · `colHistJ/gHistE1` · `colHistD/gHistE2`), pas de UpdateContext.
3. **Étage en cache** : seule la lecture d'historique a lieu, journal et Heloise en `Concurrent`.
4. **Préparation, une fois** : `colHistEtage` (voir 3), puis `gHistQuand` ; `gHistCle` n'est posée que si les deux
   lectures ont réussi (sinon nouvel essai à la prochaine visite).

Requêtes délégables : `Filter('MIHA - Journal des locaux', StartsWith(Title, k))` et
`Filter('Heloise - Room Change Request Details', StartsWith(Room_Number, k))`.
En mode Services : aucune lecture d'historique (rien de plus qu'aujourd'hui).

IfError aux types cohérents (erreur T14) : chaque branche finit par un `Set` booléen
`IfError(ClearCollect(colHistJ, …); Set(gHistE1, false), Clear(colHistJ); Set(gHistE1, true))`.

**Invalidation** (`Set(gHistCle, "")`) : Actualiser de l'étage, entrée de Scr_Relire et de Scr_Utilisation (même endroit
que l'invalidation T14), et « Réécrire le journal » de Scr_Influences (même règle que `gFicheCle`).
Limite, comme T14 : un changement fait par un autre utilisateur peut apparaître jusqu'à 10 min plus tard.

## 3. Collection préparée `colHistEtage`
Format de `colHist` de la fiche (T13) : **Tri, Quand, Qui, Quoi, Pourquoi**, plus **Code** (code complet), **Num**
(numéro, pour `gNav.Local`), **Local** (« 001 · Nom du local »), **ID** (ID HEL-ISE, pour la sélection).
- Journal : `Quand` « dd/mm/yyyy hh:mm », `Quoi` « Champ : Avant → Après », `Pourquoi` Origine · Motif · demande.
- Heloise (hors demandes « M… », déjà dans le journal) : comme la fiche, « Demande Heloise … (V2) ».
- Nom du local : `LookUp` sur les seuls locaux de l'étage (`With({f: Filter(colLocaux, StartsWith(Title, k))}, …)`),
  fait **une fois par ligne d'historique à la préparation**, jamais dans la galerie.
- Tri : `SortByColumns(colHistTmp, "Tri", SortOrder.Descending)`, une fois ; `colHistTmp` vidée ensuite.

## 4. Zone x 1000–1340, y 372–744
Mode Locaux (Visible `gEtageMode <> "services"`) :

| Contrôle | Position | Contenu |
|---|---|---|
| `eta_rectServSepH` (existant) | 1006, 372 | trait, inchangé, commun aux deux modes |
| `eta_lblHistT` | 1010, 384, 220 × 24 | « Historique de l'étage » (Heading2) |
| `eta_lblServEff` (existant) | 1240, 384 | « Tout afficher », inchangé (voir risque 2) |
| `eta_lblHistS` | 1010, 408, 320 × 20 | « n changements · plus récents d'abord · un clic ouvre la fiche » |
| `eta_galHist` | 1000, 434, 340 × 310, ligne 62 | Items = `colHistEtage` |
| `eta_lblHistVide` | 1010, 440, 320 × 40 | « Aucun changement enregistré pour cet étage » (ou « Historique non lu… ») |

Ligne de `eta_galHist` : `eta_lblHistLoc` (Local, gras), `eta_lblHistQuand` (à droite), `eta_lblHistQuoi`,
`eta_lblHistPq` (Pourquoi · Qui), `eta_btnHist` (clic, info-bulle). **Aucun calcul par ligne** : que des `ThisItem.x`
(vérifié par l'essai : ni LookUp, Filter, CountRows, Split… dans les enfants hors OnSelect).

Clic : même mécanique que `eta_galLocaux` (`eta_btnLigne.OnSelect`) :
`If(locSel, bascule de ThisItem.ID dans colSel, Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, …))`.
Ligne désactivée si le local n'existe plus dans HEL-ISE (`ID` vide).

Mode Services : `eta_lblServT`, `eta_lblServS`, `eta_galServices` reçoivent `Visible: gEtageMode = "services"` ;
`eta_galServices.Items` devient `If(gEtageMode = "services", <formule d'origine>)` : **même valeur en mode Services**,
et en mode Locaux le regroupement par service (Distinct + Filter par service) n'est plus calculé du tout.

## 5. Performance (estimation, non mesurée)
- Aucun aller-retour SharePoint en plus quand l'étage est lu : les deux lectures d'historique partent en même temps que
  HEL-ISE. Étage en cache : une attente (journal ∥ Heloise), puis rien pendant 10 min.
- Préparation : N lignes d'historique × LookUp sur ~200 locaux de l'étage, une fois. Galerie : coût d'affichage seul.
- Gain en mode Locaux : la galerie des services (la plus lourde de la zone) n'est plus évaluée.
- À mesurer en aperçu (sonde T14) : Coupe → Locaux (étage non lu, puis lu), Étage → local → retour (cache).

## 6. Revue (code-reviewer) — risques connus
1. **Plafond de délégation** : un étage avec plus de lignes de journal que la limite de l'appli (500 ou 2000) serait
   tronqué. Peu probable à court terme ; sinon ajouter `'Créé' >= Today() - 1095` (délégable) au filtre.
2. **Filtre de service venu de « Aller à »** en mode Locaux : la liste centrale est filtrée ; « Tout afficher »
   (`eta_lblServEff`, inchangé) reste visible à droite du titre de l'historique pour l'enlever. À confirmer avec A.
3. IfError existant de la lecture HEL-ISE (branche normale finit par `Clear(colTmp)`, erreur par `Set(gMsg)`) :
   inchangé, accepté par Studio en T14 ; il est maintenant dans un `Concurrent` (non modifié en lui-même).
4. `'Créé'` et `'Créé par'` de la liste Heloise Details : mêmes noms que la fiche T13 (déjà en service).
5. Rien d'écrit ici dans v6/ : intégration = une ligne dans `tools/miha_t14.py` (ou T15),
   `y2 = bloc(T15.ecran(nom, types_iferror(nom, O.ecran(nom, y))))` ; l'ordre avec `types_iferror` est indifférent
   (vérifié par l'essai).

## 7. Ce que vérifie `essai_b.py`
YAML valide (`yaml.safe_load`) après le passage en bloc de miha_t14 ; fxcheck et `to_fr` sur toute formule nouvelle
ou modifiée ; aucune formule nouvelle sur une ligne avec « : » ; types des branches des IfError nouveaux ;
Concurrent (UpdateContext, double affectation) ; contrôles existants identiques (noms, ordre, types) ; propriétés
changées limitées à une liste fermée de 8, ajoutées à 3 ; 4 contrôles ajoutés, tous dans la zone ; écrans non visés
identiques ; mode Services = formule d'origine ; lecture parallèle, cache 10 min, invalidations, bascule de la Coupe.

## Non fait
L'historique fictif de CHJ/A/N00/001 (hors du périmètre confié à la table B).
