# T15 — Confrontation de la table B sur le travail de A

`python3 rounds/T15/A/essai_a.py` → **Résultat : OK** (Scr_Etage : 12 contrôles ajoutés ; historique fictif : 14 lignes,
12 champs, 2 demandes Heloise). `essai_b.py` → OK.

## Ce que B retient de A
1. **La mise en forme entière** : la frise (fil de 2 px, point en anneau en SVG clair/sombre), le n° en gouttière en
   accent, la ligne « Avant barré → Après en gras », le motif en italique, la ligne de 62 px. C'est mieux que ma ligne sobre.
2. **Réemploi de `eta_lblServT` / `eta_lblServS`** (Text selon le mode) plutôt que deux labels en plus : moins de
   contrôles, même résultat. En mode Services, la valeur reste celle d'origine.
3. **Un seul `Concurrent` qui englobe tout le `If` du cache d'étage** : quand l'étage est en cache, la branche d'étage
   ne fait rien et l'historique est lu quand même dans le même appel. C'est plus simple que mon POST à deux chemins.
   Je le retiens.
4. **`; true` à la fin de la branche normale de la lecture d'étage** : retenu (voir la vérification plus bas).
5. **Invalidation après « Réécrire le journal » de Scr_Local** : je l'avais oubliée (je ne l'ai mise que sur
   Scr_Influences). `v6/screens/Scr_Local.yaml` contient bien 1 « Journal écrit. ». Défaut chez moi, A a raison.
6. Messages « lecture incomplète » et « non lu » distingués : retenu.

## Défauts relevés chez A
| # | Sujet | Constat | Proposition |
|---|---|---|---|
| 1 | Clic | `eta_btnHist.OnSelect` = `Set(gNav…); Navigate(…)` sans la branche `locSel`. En mode sélection (Changer l'utilisation), un clic sur l'historique quitte l'écran et la sélection est perdue (OnVisible fait `Clear(colSel)`). Ce n'est pas « la même mécanique que la liste ». | Reprendre l'OnSelect de B (`If(locSel, bascule ThisItem.ID dans colSel, ouvrir)`), avec la colonne `ID`. |
| 2 | Clic | Pas de garde quand le local n'existe plus dans HEL-ISE : on ouvre alors une fiche vide. | `DisplayMode` désactivé si `IsBlank(ThisItem.ID)` (`ID` posé à la préparation, chez B). |
| 3 | Perf | `lblHistAvant.Width = Min(LargeurTexte(ThisItem.Avant, 10, false) + 4, 120)`, et `Text(ThisItem.Tri, …)` dans les info-bulles : ce sont des calculs par ligne. Ils sont légers, mais contraires à la consigne. | Ajouter `AvantW` et `Quand` dans `colHistEtage` à la préparation ; Width = `ThisItem.AvantW`. |
| 4 | Perf | `eta_galServices.Items` (Distinct + Filter par service) reste calculé en mode Locaux, alors que la galerie est masquée. | `If(gEtageVue = "services", <formule d'origine>)` (fait chez B) : même valeur en Services, rien en Locaux. |
| 5 | Données | `colHistEtage` n'a pas de **Qui**, alors que la consigne demande le format de `colHist` (Tri, Quand, Qui, Quoi, Pourquoi). | Ajouter `Qui: 'Créé par'.DisplayName` (une colonne ; affichage au choix de A, l'info-bulle suffit). |
| 6 | Données | Heloise : si ni le nom ni le service ne changent (`dn` et `ds` faux), A affiche « Nom du local » avec Avant = Après. | Cas rare : garder, ou mettre « Demande sans changement ». |
| 7 | Variable | `gEtageVue` ne diffère que d'une lettre de `gEtageVu` (clé d'étage T14, présente sur 18 lignes des écrans v6). Une faute de frappe passe le contrôle de syntaxe et produit un comportement faux sans rien signaler. | **`gEtageMode`** (B). |
| 8 | Fraîcheur | Rien à redire : `gHistCle` est posée seulement si les deux lectures ont réussi, et le cache dure 10 min ; Actualiser, Relire, Utilisation et le journal (×2) l'invalident. | — |
| 9 | Concurrent / IfError | Branches disjointes (`colTmp`, `colLocaux`, `gMsg`… / `colJourEt`, `gHistJ` / `colHelEt`, `gHistH`) ; chaque IfError rend un booléen des deux côtés. Conforme. | — |
| 10 | Services | Mode Services : textes et Items d'origine, « Tout afficher » visible dans les deux modes (même choix que B). | — |

## Le correctif IfError de A sur la lecture d'étage est-il réel ?
Oui sur le texte. `v6/screens/Scr_Etage.yaml` contient 3 fois `…; Clear(colTmp), Set(gMsg, "Lecture impossible…")`
(OnVisible, `eta_btnVoir`, `eta_btnCharger`). La branche normale finit par une table et la branche d'erreur par un booléen.
**Ce n'est pourtant pas « le même défaut » que l'incident T14**. En T14, la branche normale était booléenne et c'est
la branche d'erreur qui rendait une table ; Studio refusait la formule. Ici l'ordre est inverse, et Studio l'accepte :
Scr_Etage a été collé et mesuré en T14 (« Local → Étage 1,0 s »). Le même motif existe 3 fois dans Scr_Local, qui
marche aussi. Le correctif reste sans risque et utile maintenant que la lecture passe dans un `Concurrent` :
**à garder dans la fusion**. Il faudra aligner Scr_Local plus tard, comme A le propose.

## Les 14 lignes de `historique_001.json` dans le `colHistEtage` de B
- **Journal (12)** : `Title` = CHJ/A/N00/001, donc `StartsWith(Title, "CHJ/A/N00/")` les prend. Champ, Avant, Apres,
  Motif, Origine et Demande sont tous lus. Avant vide (Groupe d'extraction, Protection incendie) donne « vide ».
  Origine « Influences externes » est la valeur réelle écrite par Scr_Relire.
- **Heloise (2)** : `Room_Number` = CHJ/A/N00/001, et `ID_Request` « 0101 » et « 0102 » ne commencent pas par
  « M », donc ils sont gardés. Les 2 en-têtes « heloise_demande » sont dans une autre liste, non lue (normal).
- **Nom** : il vient de `LookUp(f, Title = …)` sur les locaux de l'étage, ce qui donne « 001 · test ». Ma version ne
  dépend pas de `LocalID = 171`.
- **Tri** : par `'Créé'`, du plus récent au plus ancien. Cela suppose que l'architecte écrive bien `Created`
  (`ValidateUpdateListItem`, point 4 de A). Sinon les 14 lignes portent la date du jour et leur ordre est quelconque.
  Ex aequo voulus : Surface et Périmètre (14/03/2023), Type de local et Fauteuils (19/02/2024). Leur ordre relatif n'est
  pas garanti, ce qui est sans gêne.
- Résultat : les **14 lignes s'affichent** (12 avec « date heure », 2 avec la date seule, comme la fiche). La ligne 0101
  est longue (« Nom : … → … · Service : … → … ») : elle est coupée, et le texte entier est dans l'info-bulle.
  Le découpage Quoi / Avant / Après de A est plus lisible : **à reprendre dans la fusion**.

## Fusion proposée
Base de rendu **A** (frise, labels réemployés). Base de calcul **Concurrent unique de A** + colonnes de B
(`Qui`, `Local`, `ID`) + `AvantW` et `Quand` préparés. Clic et garde de B, `If` sur les Items des services de B,
variable `gEtageMode`. Invalidations de A (Scr_Local inclus), correctif `; true` de A.
