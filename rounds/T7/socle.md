# T7 — Siège socle : UDT, UDF, composants, formules nommées

## 1. L'ECC appliqué
`type-design-analyzer` : chaque UDT a un seul producteur et ne stocke rien de recalculable (le pôle vient de `PoleDe`). `build.py` refuse les littéraux.
`code-architect` : on garde les conventions (EN converti par `fx_fr.py`, SVG `EncodeUrl`, paramètre `anim`). Ordre : types, logique, collections, composants, tests.

## 2. UDT
```
TLoc := Type({Genre: Text, Site: Text, Bloc: Text, Etage: Text, BU: Text, Num: Text, Local: Number, Objet: Text, Prefixe: Text});
TSignal := Type({Rang: Number, Mot: Text, Forme: Text, Teinte: Text});
TEtage := Type({BU: Text, Etage: Text, Rang: Number, Nb: Number, NbDefaut: Number, NbExpire: Number, Pire: TSignal, Nom: Text});
TEtages := Type([TEtage]);
TAlerte := Type({File: Text, ID: Number, Code: Text, BU: Text, Local: Number, Signal: TSignal, Motif: Text});
TExt := Type({ID: Number, Titre: Text, BU: Text, Local: Number, Statut: Text, Expire: Boolean, Peremption: Text});
```
UDT | Invariants | Producteur | Consommateurs
---|---|---|---
TLoc | `Genre` ∈ `Genres` ; étage canonique (jamais `00`) ; `BU` rempli pour BU, Local, Extincteur | `Repere`, `LocBU` | `gCtx`, composants
TSignal | une des 5 lignes de `Signaux` : forme et mot | `NiveauSecurite` | `MarqueSvg`
TEtage | `Rang` non vide, `Nom` non vide | `EtagesBloc` | `cmpCoupe`
TAlerte | `File` ∈ defaut, expire, acompleter, modifie | `Alertes` | À traiter
TExt | forme de `colExt` | `ChargerExt` | `Alertes`, bandeau

`gCtx` devient un TLoc. Ses 2 écritures (Recherche, ISE) passent par `Repere`.

## 3. UDF
Signature | Rôle
---|---
`EtageCanon(s: Text): Text` | `00` → `N00`, `n01b` → `N01b`
`Repere(t: Text): TLoc` | voir les règles ci-dessous
`LocBU(s: Text, b: Text, e: Text): TLoc` | `Repere(s&"/"&b&"/"&e)`
`RangEtage(e: Text): Number` | S-3 → -3, N00 → 0, N08 → 8, N01b → 1,5, NA et TOUS → Blank
`NiveauSecurite(statut: Text, expire: Boolean, peremption: Text): TSignal` | Nok ou Disparu → Défaut ; expiré → Échéance ; date vide → À compléter
`EtagesBloc(site: Text, bloc: Text): TEtages` | `colBU` croisée avec `colExt`, de N08 à S-3
`MarqueSvg(s: TSignal, sombre: Boolean, t: Number): Text` | marque pleine, demi, pointillée ou losange
`DalleSvg(e: TEtage, sel: Boolean, anim: Boolean, sombre: Boolean, l: Number): Text` | rangée de 40 px
`SilhouetteSvg(site: Text, bloc: Text, l: Number, h: Number): Text` | une colonne par bloc
`CoteSvg(l: Number, chaud: Boolean, anim: Boolean, sombre: Boolean): Text` | cote avec traits à 45°
`BoutonSvg(ico: Text, etat: Text, anim: Boolean, sombre: Boolean, l: Number, h: Number): Text` | navigation seulement

Toutes ces UDF sont **pures**. Sont **à effets** : `ChargerExt(): Void`, `ChargerLocaux(l: TLoc): Void` et `BasculerTheme(): Void`, de la forme `{ClearCollect…; Set…}`. Elles ne sont adoptées qu'après le test 13 ; si l'essai échoue, `build.py` met leur code en ligne.

**Règles de `Repere`** (`Upper(Trim)`, découpe sur `/`) :

Entrée | Genre | Résultat
---|---|---
`CHJ/A/N00` | BU | Prefixe `CHJ/A/N00/`
`CHJ/A/N00/003` | Local | Local 3, Prefixe = code
`CHJ/A/00/004/EXTIN01` | Extincteur | BU `CHJ/A/N00`, Local 4, Objet `EXTIN01`
`PEXP-PO2-SCH-SEC-EVA-BUI-A-N00` (sans `/`, au moins 8 segments) | Document | Bloc et Etage lus à la fin, Site vide (pris dans le BU de PRISME)
1 ou 2 segments | Site ou Bloc | Prefixe
autre | Inconnu | —

## 4. Composants
Réglage `AccessAppScope = true`. Les entrées TLoc sont de type Record, avec `Repere("")` par défaut. On définit les 26 propriétés à la main dans Studio, puis on colle les enfants en YAML.

Composant | Entrées | Sorties | Événements
---|---|---|---
`cmpEntete` | Fil | Lieu, Saisie | OnRepere, OnTheme, OnAnim
`cmpCartouche` | Lieu, Effectif | FilChoisi | OnFil, OnChangerLieu
`cmpBandeauLocal` | Lieu, Ext | — | —
`cmpCoupe` | Site, Etages, Silhouette, Replie, Anim | BlocChoisi, EtageChoisi | OnBloc, OnEtage

Ne peuvent pas être des composants :
- la fiche 360 et le panneau « Avant → Après », qui contiennent un formulaire : ce seront des conteneurs ;
- les lignes « À traiter », Extincteurs et le rail, qui sont dans une galerie ;
- la Data Grid.

## 5. Formules nommées et collections
Nom | Remplie par | Délégation
---|---|---
`colExt` | `ForAll('Helora - Extincteurs', {…BU: BU.Value…})` | non déléguée, mais 296 < limite de lignes, à fixer à 2 000. Type de `Expiré?` à fixer à l'étape 0
`colLocaux` | `Filter('HEL-ISE', StartsWith(Titre, gCtx.Prefixe))`, **seulement si `gCtx.Genre` = BU** (mesure 0c : un étage = 201 lignes en 1,1 s ; le bloc A entier = 2 000 tronquées en 7,3 s) | déléguée (indexé) ; au-dessus d'un étage, galerie liée à la source sans collection ; avertissement si 2 000 atteint
`colModif` | `Filter('HEL-ISE', StartsWith(Titre, gCtx.Site&"/") && Modifié >= DateAdd(Today(), -7))` | déléguée ; « 2 000 et plus »
`Alertes`, `Files`, `Completude` | dérivées de `colExt` et `colModif` | 0 requête
`SeuilEcheance = 60` | provisoire, choix du SIPP | —
`Mvt = {Descendre: ScreenTransition.Cover, Remonter: ScreenTransition.UnCoverRight, Module: ScreenTransition.Fade}` | appel : `If(gAnim, Mvt.Descendre, ScreenTransition.None)` | —

## 6. Tests d'acceptation (Studio, résultat attendu `true`)
1. `Repere("CHJ/A/N00/003").Etage = "N00"` et `.Local = 3`
2. `Repere("CHJ/A/N00").Prefixe = "CHJ/A/N00/"`
3. `Repere("CHJ/A/00/004/EXTIN01").BU = "CHJ/A/N00"`
4. `Repere("PEXP-PO2-SCH-SEC-EVA-BUI-A-N00").Etage = "N00"`
5. `Repere(" chj/n/n01b ").Etage = "N01b"`
6. `RangEtage("S-3") = -3 && RangEtage("N01b") = 1.5 && IsBlank(RangEtage("TOUS"))`
7. `CountRows(colExt) = 296` ; `CountRows(Filter(colExt, Repere(Titre).BU <> BU)) = 0`
8. Effectifs des files d'`Alertes` : defaut 172, expire 121, acompleter 295
9. L'étage N00 de `EtagesBloc("CHJ", "A")` a `Nb = 4`, `NbDefaut = 4`, `NbExpire = 2`, avec le `Nom` « Étage N00, 4 extincteurs dont 4 en défaut »
10. `CountRows(EtagesBloc("CHJ", "A")) = 12` ; `Sum(…, Nb) = 68`
11. `Completude = "Dates de péremption : 1 sur 296"`
12. `IsBlank(Find("%3Cstyle", DalleSvg(e, false, false, false, 264)))`
13. Un bouton appelle `EssaiEffet(): Void = {Set(gEssai, Now())}` : l'heure doit s'afficher
14. `build.py` ne trouve aucun littéral `{Genre:` ; le FR contient `Type({Genre: Text;`
15. Dans l'omnibox, « CHJ/A/N00 » puis Entrée affiche 4 extincteurs
