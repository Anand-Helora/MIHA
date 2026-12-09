# T15 — Relecture de la fusion F par la table A

J'ai lancé `essai.py` de F : **OK**. J'ai aussi passé la sortie de F aux contrôles de `essai_a.py` :
- YAML valide ;
- aucune ligne simple contenant « : » ;
- types des IfError et Concurrent vérifiés sur toutes les formules changées ;
- relevé de toutes les propriétés changées hors de la frise ;
- noms de contrôles en double.

Aucun problème sur ces points. Pour la lisibilité, j'ai **estimé** la largeur de chaque texte de la frise sur les 14 lignes
de `historique_001.json`, avec la même formule que `LargeurTexte`. Ce n'est pas une mesure en aperçu.

## Conforme
- **IfError** : la lecture d'étage finit maintenant par `Set(gEtageOk, true)` dans la branche normale et par
  `Set(gEtageOk, false)` dans la branche d'erreur (3 copies). Les lectures du journal et de Heloise finissent par un
  `Set` booléen dans les deux branches.
- **Concurrent** : les trois branches n'ont aucune variable en commun (étage : colTmp, colLocaux, gMsg, gEtageOk ;
  journal : colHistJ, gHistE1 ; Heloise : colHistD, gHistE2), et il n'y a pas d'UpdateContext. Quand l'étage est en
  cache, journal et Heloise sont lus en parallèle entre eux. `gHistLuCle` évite une deuxième lecture.
- **Invalidations** : une seule `Set(gHistCle, "")` par endroit :
  - entrée de Scr_Relire et de Scr_Utilisation ;
  - « Réécrire le journal » sur la fiche (`loc_lblRejouer`) et sur les influences (`inf_lblRejouer`) ;
  - Actualiser (`eta_btnCharger`), placée avant `gHistLire`.
  La clé et la durée de 10 min sont cohérentes : `gHistCle` est comparée à la clé d'étage avant lecture et reçoit
  `gEtageVu` après.
- **Clic** : `locSel` bascule la sélection comme dans `eta_galLocaux`. Sinon, le clic ouvre la fiche. La ligne est
  désactivée et l'AccessibleLabel l'annonce (« Local absent de HEL-ISE ») quand `ID` est vide.
- **Mode Services** : titre, sous-titre et galerie gardent leurs formules d'origine ; seule leur propriété `Visible`
  est ajoutée. `Items` passe sous `If(services, origine)`, donc la valeur est la même en mode Services.
- **Hors zone, rien ne change** : seuls ont bougé `cou_btnAcces.OnSelect`, les 3 lectures d'étage, `loc_lblRejouer`,
  `inf_lblRejouer` et les OnVisible de Relire et d'Utilisation. Les 6 autres écrans sont identiques.
- **Aucun calcul par ligne** : `AvantW`, `Jour` et `Local` sont préparés une seule fois. C'est mieux que ma version.

## Défauts

### D1 — Majeur : le motif est coupé sur presque toutes les lignes (ma mise en forme, reprise telle quelle)
Le motif tient sur une seule ligne de 248 px en taille 10. Les motifs réels de 001 font environ 315 à 545 px, et
**12 lignes sur 14 sont coupées** (seules les deux demandes Heloise passent). L'info-bulle ne suffit pas sur une frise
qu'on lit en la parcourant.

Correction exacte dans `zone_hist()` :
- le motif passe sous la gouttière, sur 2 lignes : 290 px × 2, ce qui laisse de la place même pour le plus long (545) ;
- la ligne de galerie passe à 78 px, soit 4 lignes visibles.

```python
H_LIGNE = 78
label('eta_lblHistMotif', 'ThisItem.Pourquoi', 32, 41, 290, 34, 10, 'gPal.Encre2', i, ('Italic', 'true'), ('Wrap', 'true'),
      ('VerticalAlign', 'VerticalAlign.Top'), ('Tooltip', 'ThisItem.Pourquoi')),
```
Il n'y a rien d'autre à changer : `eta_rectHistFil` et `eta_btnHist` utilisent déjà `H_LIGNE`.

### D2 — Moyen : la valeur « Après » est coupée quand « Avant » est long
`AvantW` est plafonné à 120, mais il ne tient pas compte de la place que demande « Après ». Deux lignes sont touchées :
- Heloise 0101 : « Dégagement · Circulations » demande environ 165 px, et il n'en reste que 108 ;
- Influence AD : « AD1 · Négligeable (IPX0) » demande environ 152 px, pour 108 disponibles.

La nouvelle valeur est la plus importante : c'est l'ancienne qui doit céder la place.

Correction exacte dans `_ligne` (la largeur utile d'« Après » vaut `228 - AvantW`) :
```python
'Champ: c, Avant: a, AvantW: Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true))), Apres: b, '
```
Avec cette formule, 0101 donne Avant 60 / Après 168, et AD donne Avant 72 / Après 156. Les 14 lignes tiennent en
entier ; l'ancienne valeur est coupée (barrée, info-bulle) seulement pour 0101 et 0102.

### D3 — Majeur (point signalé par B) : impossible de retirer un filtre de service en mode Locaux
`eta_lblServEff.Visible = gEtageMode = "services" && !IsBlank(locService)`. Si on arrive par « Aller à » avec un service
cherché (`gFiltre.Nature = "Service"`), ou si on le fait depuis Scr_Etage (`eta_btnVoir`), la liste centrale est filtrée
(« Service : … » dans `eta_lblListeD`), mais le seul moyen de retirer le filtre est masqué.

NOTES dit que le filtre « disparaît à la visite suivante ». C'est exact (`gFiltre` est remis à vide après usage), mais
il faut alors quitter l'écran et revenir, ou changer d'étage : on ne peut pas le retirer sur place.

Correction exacte : le lien redevient visible dans les deux modes, avec un libellé non ambigu en mode Locaux (« Tout
afficher » à côté de « Historique de l'étage » se lirait « tout l'historique »). En mode Services, les valeurs restent
celles d'origine.
```python
# _etage : remplacer la ligne remplace_prop(... 'eta_lblServEff', 'Visible' ...) par :
y = remplace_prop(y, 'eta_lblServEff', 'Text', f'If({SERVICES}, "Tout afficher", "Retirer le filtre")')
y = remplace_prop(y, 'eta_lblServEff', 'X', f'If({SERVICES}, 1240, 1210)')
y = remplace_prop(y, 'eta_lblServEff', 'Width', f'If({SERVICES}, 90, 120)')
```
- `Visible` reste `!IsBlank(locService)`, la formule d'origine.
- Le texte « Retirer le filtre » fait environ 105 px (dans 120) et commence à x 1210. Le titre « Historique de l'étage »
  (13 px semibold, environ 150 px) se termine vers x 1160, donc rien ne se chevauche.
- Dans `essai.py`, la liste fermée doit inclure `eta_lblServEff` Text, X et Width, et ne plus contenir Visible.
  Contrôle à ajouter : en mode Services, chaque `If` rend la valeur d'origine.

### D4 — Mineur : le fil de la frise dépasse sous le dernier point
`eta_rectHistFil` occupe toute la hauteur de chaque ligne, y compris la dernière.
Correction possible sans calcul par ligne : préparer une colonne `Fin` (vraie pour la plus ancienne ligne) après le
`SortByColumns`, puis écrire `Height: If(ThisItem.Fin, 13, H_LIGNE)`. Le coût est un `Patch(colHistEtage,
Last(colHistEtage), {Fin: true})` au moment de la préparation, avec `Fin: false` ajouté dans `_ligne`. Le défaut est
seulement esthétique : on peut s'en passer.

### D5 — Mineur : rien ne montre la sélection dans la frise
En mode sélection, un clic sur la frise coche ou décoche le local sans retour visuel sur la ligne. La case se voit dans
la liste centrale. Option : `Fill` de `eta_btnHist` = `If(locSel && ThisItem.ID in colSel.ID, gPal.Actif, gPal.Transparent)`.
Cette formule demande un `in` par ligne sur `colSel` (quelques éléments) : c'est acceptable, mais à juger.

## Verdict
F est sûr côté types, Concurrent, cache et invalidations, et le mode Services est strictement inchangé.
Avant collage, appliquer **D1, D2 et D3** : 1 constante, 1 label, 1 formule et 3 remplacements de propriété.
D4 et D5 sont facultatifs.
