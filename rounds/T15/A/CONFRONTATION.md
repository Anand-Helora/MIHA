# T15 — Confrontation de la table A sur le travail de B

`essai_b.py` : **OK** (4 contrôles dans la zone, 6 par ligne). J'ai aussi passé le contrôle IfError de `essai_a.py` sur la
sortie de B (voir défaut 1).

## Ce que je retiens de B
- **Lecture** : mêmes requêtes délégables, et la même idée que A : un `Concurrent` à trois branches (HEL-ISE, journal, Heloise).
  Quand l'étage est en cache, B lit le journal et Heloise en `Concurrent` dans `POST`, sans passer par une branche d'étage
  vide. A obtient le même effet. Égalité.
- **Cache** : clé et 10 min, et `gHistCle` posé seulement si les deux lectures ont réussi. Identique à A.
- **Perf, à retenir** : `eta_galServices.Items = If(gEtageMode = "services", <formule d'origine>)`. En mode Locaux, la
  formule la plus lourde de la zone n'est plus calculée, et le mode Services garde la même valeur. A ne l'avait pas fait
  (voir « Non retenu » §5).
- **Clic, à retenir** : il suit `locSel` comme `eta_galLocaux`, et la ligne est désactivée si le local n'existe plus
  (`ID` vide). Chez A, le clic ouvre toujours la fiche, même en mode sélection.
- **Colonne `Local`** (« 001 · nom du local ») préparée une seule fois (un LookUp par ligne d'historique sur les locaux de
  l'étage). Elle est utile au clic et à l'accessibilité.
- **Mode Services intact** : `eta_lblServT`, `eta_lblServS` et `eta_galServices` ne reçoivent qu'un `Visible`, et le titre
  propre `eta_lblHistT` est séparé. C'est plus lisible au diff que la réutilisation du titre par A ; les deux se valent.

## Défauts
1. **Type des branches IfError (le défaut de T14)** : la lecture d'étage passe dans un `Concurrent` sans être corrigée.
   La branche normale finit par `Clear(colTmp)` (une table), la branche d'erreur par `Set(gMsg…)` (un booléen). Le contrôle
   de A le signale sur 3 formules : OnVisible, `eta_btnVoir`, `eta_btnCharger`. B le note comme risque 3 et l'accepte.
   Correctif de A, à reprendre : `Clear(colTmp); true, Set(gMsg, …)`. Il ne coûte rien, et c'est exactement l'erreur que
   Studio a refusée en T14.
2. **Fraîcheur** : B n'invalide pas « Réécrire le journal » de **Scr_Local**
   (`Set(gMsg, "Journal écrit."); Select(loc_btnExtra)`), seulement celui de Scr_Influences. Après une reprise du journal
   depuis la fiche, l'étage peut montrer un historique vieux de 10 min au plus. A couvre les deux écrans.
3. **Concurrent** : rien à redire. Pas de variable commune, pas d'UpdateContext, et les branches journal et Heloise rendent
   chacune un booléen.
4. **Lisibilité de la zone** :
   - `Quoi` réunit tout sur une seule ligne de 10 px : « Champ : Avant → Après ». Dans 308 px, les influences
     (« Influence AH : AH2 · Moyennes → AH1 · Faibles ») et surtout les demandes Heloise
     (« Nom : … → … · Service : … → … ») sont coupées. Rien ne distingue l'ancienne valeur de la nouvelle.
   - `Pourquoi & " · " & Qui` est en taille 9 : plus petit que tout le reste de l'appli, où le minimum est 10. « Qui » vaut
     presque toujours Anand : c'est du bruit, mieux placé en info-bulle.
   - `Pourquoi` commence toujours par l'origine (« Modification · … »), ce qui rallonge le texte sans rien apprendre.
   - Le sous-titre ne donne pas la date du dernier changement, qui est pourtant l'information utile d'un coup d'œil.
   - Il n'y a pas de repère de frise : la liste ressemble aux services, et on lit mal qu'il s'agit d'une chronologie.
5. **Nom de variable** : B utilise `gEtageMode`, A `gEtageVue`. Il faut en garder un seul. Je propose `gEtageMode`, le nom
   de B, plus parlant.

## Greffer la frise A sur `colHistEtage` de B : oui, avec 3 colonnes de plus
| Frise A | Colonne de B | À faire |
|---|---|---|
| `Tri` (tri, date affichée `Text(Tri, "dd/mm/yyyy")`) | `Tri` (et `Quand`) | rien |
| `Num` (gouttière accent, clic) | `Num` | rien |
| `Quoi` = libellé du champ seul | `Quoi` = « Champ : Avant → Après » | ajouter **`Champ`** (`j.Champ` ; Heloise : « Nom et service », « Nom du local » ou « Service ») |
| `Avant` (barré), `Apres` (semibold) | absents | ajouter **`Avant`**, **`Apres`** (`Coalesce(j.Avant, "vide")`… ; Heloise : seulement ce qui change, comme `PREPARE` de A) |
| `Pourquoi` (italique 10) | `Pourquoi` (origine toujours en tête) | garder la colonne de B, ou prendre la règle de A (origine seulement pour « Changement d'utilisation ») |
| info-bulle, accessibilité | `Quoi`, `Qui`, `Local`, `ID` | garder ceux de B pour l'info-bulle et `DisplayMode` |

Le coût est de 3 champs texte de plus par ligne, une seule fois, à la préparation. La galerie reste sans aucun calcul par
ligne : la seule exception est `LargeurTexte(ThisItem.Avant)`, qui ne parcourt pas de collection.

## Fusion proposée
- Base **t15_b.py** : lecture, `POST`, `Items` des services sous `If`, clic `locSel` et `DisplayMode`, titre séparé,
  `gEtageMode`.
- Plus, depuis A :
  - le correctif IfError `; true` (défaut 1) ;
  - l'invalidation de Scr_Local (défaut 2) ;
  - les colonnes `Champ`, `Avant`, `Apres` ;
  - les enfants de ligne de la frise : fil, point, n° en accent, Avant barré → Après, motif en italique 10 ;
  - le sous-titre « n changements · dernier le … · lecture incomplète ».
- `essai_b.py` étendu avec les contrôles IfError et Scr_Local de `essai_a.py`, ainsi que la vérification de
  `historique_001.json`.
