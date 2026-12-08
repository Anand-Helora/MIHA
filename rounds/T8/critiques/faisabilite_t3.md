# T8 · Faisabilité Power Apps · tour 3

## Verdict

| | A « Planche » | B « Ascenseur » |
|---|---|---|
| Verdict | **PASSE** | **PASSE** |
| **Faisabilité** | **8/10** | **8/10** |
| Contrôles Accueil / Étage / Local | ~65 / ~75 / ~75, plus 8 dans `cmpCoupe` | ~60 / ~75 / ~72, plus 10 dans `cmpCoupe` |
| SVG accueil | 23 statiques de 0,5 ko, dont 1 animé | 23 de 0,4 à 0,8 ko, dont 1 animé |

- Budget de 80 contrôles par écran respecté ; effort comparable.
- Requêtes inchangées : 3 au démarrage, 0 par bloc, 1 par étage, 2 par écriture.

## Vetos du tour 1 : tous levés, chez A comme chez B

- **25 blocs.** 23 blocs sans défilement (42 px chez A, 40 px chez B) ; les 2 blocs sans étage sont signalés. Hauteurs vérifiées sur les captures.
- **« 013 »** n'est accepté que dans un étage ouvert.
- **« 4 locaux modifiés »** porte la mention « tous sites ».
- **Tab list** remplacée par des Buttons avec un Rectangle.
- **Data Grid** remplacée par des galeries.
- **Animation** : un seul SVG animé, coupé par `gAnim`.
- **`gCtx` et `cmpCoupe`** repris du socle (B abandonne `gLieu`).

## Réserves sans veto

1. **Focus sur l'étage choisi** (A et B).
   - `SetFocus` n'atteint pas un contrôle placé dans une galerie, un composant ou un conteneur.
   - Correction : focus sur le bouton « Ouvrir les locaux », hors conteneur, avec la galerie des étages juste après.
2. **B, les 23 blocs en un seul arrêt de tabulation, avec les flèches.**
   - Une appli canevas n'a ni `OnKeyDown` ni `tabindex` dynamique.
   - Correction : clavier natif de la galerie, à tester.
3. **A, survol de la façade** (`.blk:hover .f`).
   - Correction : `HoverFill` translucide du Button, comme chez B.
4. **Menu Modules** (A et B).
   - Coupé dans `cmpEntete` : le placer dans un conteneur d'écran.
5. **Combobox des blocs dans `cmpCoupe`.**
   - Liste bornée par le cadre : étendre le composant sur la colonne.
6. **« Tous sites »** : le socle filtre `colModif` par site et sur 7 jours.
   - Correction : `Modifié >= date` sans préfixe de site. Le filtre reste délégué.
7. **« EXTIN03 » seul** peut désigner plusieurs extincteurs.
   - Correction : lister les correspondances de `colExt`, sans ouvrir de fiche.

## Données

Aucun chiffre inventé.
- **Repères** : 172, 121, 295 sur 296.
- **Défauts par bloc** : A 35, B 21, C 20, D 18, CU 16, EBT 16, EC 12, CH 11, E 9, AdG 9, CR 5 (172).
- **Classement**
  - A S-3 : 15 sur 19 ;
  - C S-1 : 12 sur 15 ;
  - EC N00 : 10 sur 11 ;
  - B S-1 : 6 sur 12 ;
  - CU S-1 et CU S-2 : 6, avec un total « non détaillé ».
- **Signalé** : Ok du S-3 déduits ; expirés limités à A–E.

Source : https://learn.microsoft.com/power-platform/power-fx/reference/function-setfocus
