# Table A — Annexe : formules complètes (Power Fx, syntaxe en-US)

## Conventions
- **Syntaxe** : celle des YAML d'écran (`,` entre arguments, `;` pour enchaîner). `tools/fx_fr.py` convertit App.Formulas en locale FR.
- **Noms de colonnes** :
  - les colonnes système sont écrites sous leur nom logique (`Modified`, `Created`, `'Created By'`) ; Studio affiche `Modifié`, `Créé`, `Créé par` ;
  - les colonnes de HEL-ISE sont écrites sous leur nom affiché (voir `SHAREPOINT.md`).
- **À vérifier dans Studio avant collage**, marqué « (V) » dans le texte :
  - le type réel des colonnes Oui/Non (booléen ou choix) ;
  - la variante `Horizontal` de `Gallery@2.15.0` ;
  - `Split(t, "")` (découpe en caractères).

## A. Thème disponible partout (remarque 4)
```
// App.OnStart
Set(gSombre, true); Set(gPal, PalSombre); Set(gDiag, Param("diag") = "1");
Set(gToujoursRester, false); Set(gDlg, {Cle: "", Titre: ""})

// En tête de l'OnVisible de chaque écran (ajouté par ecran_travail)
If(IsBlank(gPal), Set(gSombre, true); Set(gPal, PalSombre));

// Bouton libellé de l'en-tête (Rectangle 136 x 40, image 20 px, Label)
ent_btnTheme.OnSelect      = Set(gSombre, !gSombre); Set(gPal, If(gSombre, PalSombre, PalClair))
ent_lblTheme.Text          = If(gSombre, "Thème clair", "Thème sombre")
ent_btnTheme.AccessibleLabel = If(gSombre, "Passer au thème clair", "Passer au thème sombre")
```
**Nouveaux jetons** (`tools/miha.py`, `EXTRA_*` et `VOILES`) :
- `ChaudSurMarque` vaut #E39A4B dans les deux palettes.
- `Scrim` vaut `RGBA(0, 0, 0, 0.45)` en sombre et `RGBA(15, 42, 47, 0.28)` en clair.

## B. Erreurs (remarques 4 et 19)
```
// App.OnError
Collect(colErreurs, {Quand: Now(), Ecran: App.ActiveScreen.Name, Source: FirstError.Source,
                     Vu: FirstError.Observed, Message: FirstError.Message});
If(gDiag, Error(FirstError), Set(gMsg, "Une opération a échoué : " & FirstError.Message))
```
- **En aperçu**, on pose `Set(gDiag, true)` à la main, on bascule le thème, puis on lit `colErreurs` : `Source` nomme le contrôle et la propriété qui divisent par zéro.
- **Garde-fous à appliquer de toute façon** :
  - `SilhouetteSvg` : `Min(26, RoundDown(247 / Max(n, 1), 0))` ;
  - `CoupeSvg` : `Max(36, Min(120, RoundDown(860 / Max(n, 1), 0)))`.

## C. Silhouette et coupe des grands sites (remarque 5)
**`SilhouetteSvg`** :
- Ajouter au `With` les termes `g: If(n > 10, 1, 0)` et `f: Min(8, RoundDown(64 / (Max(Max(b, RangMax), 0) + 1), 1))`.
- Remplacer `8` par `f` :

  | Avant | Après |
  |---|---|
  | `yT: 84 - (r.RangMax + 1) * 8` | `yT: 84 - (r.RangMax + 1) * f` |
  | `yB: 84 - r.RangMin * 8` | `yB: 84 - r.RangMin * f` |
  | lignes de niveau `yT + Value * 8` | `yT + Value * f` |
  | terre `84 + Value * 8` | `84 + Value * f` |

- Les façades et les sous-sols utilisent `h" & (w - g) & "` : un interstice de 1 px apparaît dès 10 blocs.
- Supprimer le terme `If(lo < -1, "<path … stroke-width='1.5'/>", "")` (miha.py:303), qui découpait les sous-sols.

**`CoupeSvg`** et **`locGeo`** :
- Ajouter `R: Min(36, RoundDown(440 / (H0 - L0 + 1), 0))`, puis remplacer chaque `* 36` par `* R`, et `+ 36` par `+ R` dans `SOL`, `BAS`, `yT`, `yB`, `pT`, `pB` et les lignes d'étage.
- Le cadre de l'étage choisi prend la hauteur `R - 6`.
- Sur Scr_Coupe : `locGeo.R` remplace 36 dans `cou_galTours`, `cou_lblN00`, `cou_rectBande`, `cou_galEtages`, `cou_rectSol`, et `TemplateSize = locGeo.R`.

```
cou_galTours:
  Control: Gallery@2.15.0
  Variant: Horizontal                       // (V)
  Items: =ForAll(Sequence(CountRows(gBlocs)), With({r: Index(gBlocs, Value)},
           {Bloc: r.Bloc, a: r.RangMin, z: r.RangMax,
            yT: 10 + (locGeo.H0 - r.RangMax) * locGeo.R, yB: 10 + (locGeo.H0 - r.RangMin + 1) * locGeo.R,
            iL: If(r.RangMin <= 0 && r.RangMax >= 0, locGeo.H0, locGeo.H0 - r.RangMax), iT: locGeo.H0 - r.RangMax}))
  X: =56 + locGeo.X0   Y: =178   Width: =CountRows(gBlocs) * locGeo.P   Height: =460
  TemplateSize: =locGeo.P   TemplatePadding: =0   ShowScrollbar: =false      // plus de WrapCount
cou_galEtages.Height = (LookUp(gBlocs, Bloc = gNav.Bloc, RangMax) - LookUp(gBlocs, Bloc = gNav.Bloc, RangMin) + 1) * locGeo.R
```
La deuxième ligne remplace `CountRows(Self.AllItems) * 36`, qui lisait la galerie elle-même.

## D. Tuiles d'accès de la coupe (remarque 18)
```
cou_galAcces.Items = Filter(Table(
  {k: "locaux", t: "Locaux", pret: true,
   sub: With({e: LookUp(colEtagesLus, Cle = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/")}, If(IsBlank(e), "liste de l'étage", e.N & " locaux"))},
  {k: "services", t: "Services", pret: true,
   sub: With({e: LookUp(colEtagesLus, Cle = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/")},
          If(IsBlank(e), "m² par service", CountRows(Distinct(Filter(colLocaux, StartsWith(Title, e.Cle)), Service)) & " services"))},
  If(gNav.Metier <> "locaux", {k: gNav.Metier, t: LookUp(MenuMetiers, Cle = gNav.Metier).Titre, pret: false, sub: "en préparation"})),
  !IsBlank(k))
cou_galAcces.WrapCount = If(gNav.Metier = "locaux", 2, 3)        // 1 rangée, hauteur 52 inchangée
cou_btnAcces.OnSelect = If(ThisItem.pret, Set(gVueEtage, ThisItem.k); Navigate(Scr_Etage, ScreenTransition.None),
                           Set(gMsg, ThisItem.t & " à l'étage " & gNav.Etage & " du bloc " & gNav.Bloc & " : en préparation."))
```

## E. Largeur de texte (remarque 15)
```
LargeurTexte(t: Text, taille: Number, gras: Boolean): Number =
  RoundUp(taille * 4 / 3 * If(gras, 1.05, 1) *
    Sum(ForAll(Split(t, "") As c,                               // (V) un caractère par ligne
      If(!IsBlank(Find(c.Value, "ijlIíìîï.,:;|!'’")), 0.25,
         !IsBlank(Find(c.Value, " frt()/-·")), 0.36,
         !IsBlank(Find(c.Value, "mwMW")), 0.84,
         Upper(c.Value) = c.Value && Lower(c.Value) <> c.Value, 0.64,
         IsMatch(c.Value, "\d"), 0.56,
         0.53)), Value), 0);
Tronque(t: Text, maxi: Number, taille: Number, gras: Boolean): Text =
  With({l: LargeurTexte(t, taille, gras)}, If(l <= maxi, t, Left(t, RoundDown(Len(t) * maxi / l, 0) - 1) & "…"));
```
- **Calibrage** (Segoe UI 11) :
  - « Pôle hospitalier » donne 102 px, contre 140 px avec `Len * 8.4 + 6` ;
  - chaque segment reçoit `Width = LargeurTexte(…) + 4` et `Wrap = false`.
- **Test** : poser en aperçu un rectangle témoin de largeur `LargeurTexte("Pôle hospitalier", 11, false)` sous le Label. L'écart visible doit rester sous 4 px pour « Pôle hospitalier », « Pôle Prélèvements - Laboratoire » et « Bloc AdG · S-2 ».

## F. En-tête (remarques 2, 4, 13, 15) : positions
`ent_` est le préfixe de l'écran (`pol_`, `sit_`, `cou_`, `eta_`, `loc_`, `usa_`) posé par le générateur.

| Contrôle | X | Y | Largeur × hauteur | Rôle |
|---|---|---|---|---|
| `ent_btnMarque` | 8 | 8 | 118 × 40 | inchangé |
| `ent_rectSep` | 134 | 16 | 1 × 24 | `gPal.SurMarque` |
| `ent_btnMetier` | 144 | 8 | `LargeurTexte(m, 11, true) + 54` × 40 | `Navigate(Scr_Pole)` ; `AccessibleLabel "Métier : " & m & ". Revenir au choix du pôle"` |
| `ent_imgMetier` | 154 | 16 | 24 × 24 | `EmbSvg(gNav.Metier, gPal.HxBlanc, gPal.HxChaudSurMarque)` |
| `ent_lblMetier` | 186 | 0 | `LargeurTexte(m, 11, true) + 4` × 56 | 11 semibold, blanc |
| `ent_rectMetier` | 154 | 46 | `LargeurTexte(m, 11, true) + 36` × 2 | `gPal.ChaudSurMarque` (trait de cote) |
| fil, segment i : `ent_imgCote{i}` | `préc.X + préc.Width + 8` | 23 | 22 × 10 | trait de cote |
| fil, segment i : `ent_lblFil{i}` | `ent_imgCote{i}.X + 30` | — | `LargeurTexte(Tronque(t, 220, 11, dernier), 11, dernier) + 4` | texte du segment |
| `ent_txtAller` | 906 | 10 | 300 × 36 | `HintText` ci-dessous |
| `ent_galSugg` | 906 | 52 | 360 de large | suggestions (section G) |
| `ent_btnTheme` | 1218 | 8 | 136 × 40 | icône à X 1228, libellé à X 1256 |

Indication du champ de recherche : `ent_txtAller.HintText = If(IsBlank(gNav.Site), "Aller à : CHJ/A/+1, CHJ/A/N00/013", "Ex. : A +1 · A/01/12 · 013")`.

## G. Recherche (remarque 13)
```
TCible := Type({Pole: Text, Site: Text, SiteId: Number, Bloc: Text, Etage: Text, Local: Text, Msg: Text});
EtageSaisi(x: Text): Text = With({u: Upper(Substitute(x, "+", ""))},
  If(u in ["RDC", "REZ", "0", "00", "N0", "N00"], "N00",
     IsMatch(u, "\d{1,2}B?"), "N" & Text(Value(Substitute(u, "B", "")), "00") & If(EndsWith(u, "B"), "b", ""),
     IsMatch(u, "N\d{2}B?"), "N" & Mid(u, 2, 2) & If(EndsWith(u, "B"), "b", ""),
     IsMatch(u, "-\d"), "S" & u,
     IsMatch(u, "S-?\d"), "S-" & Right(u, 1),
     ""));
LocalSaisi(x: Text): Text = If(IsMatch(x, "\d{1,3}(\.\d+)?"),
  Text(Value(First(Split(x, ".")).Value), "000") & If("." in x, "." & Last(Split(x, ".")).Value, ""), x);
Cible(saisie: Text, nav: TNav): TCible =
 With({t: Filter(Split(Substitute(Substitute(Upper(Trim(saisie)), "/", " "), "+", " +"), " "), !IsBlank(Value))},
 With({s: LookUp(colSites, Upper(Nom) = First(t).Value && Statut.Value = "Actif")},
 With({pole: If(IsBlank(s), nav.Pole, s.Pôle.Value), site: If(IsBlank(s), nav.Site, s.Nom), sid: If(IsBlank(s), nav.SiteId, s.ID),
       r: If(IsBlank(s), t, LastN(t, CountRows(t) - 1))},
 With({b: LookUp(BlocsDe(pole, site), Upper(Bloc) = First(r).Value)},
 With({bloc: If(IsBlank(b), nav.Bloc, b.Bloc), r2: If(IsBlank(b), r, LastN(r, CountRows(r) - 1))},
 With({seul3: CountRows(r2) = 1 && IsMatch(First(r2).Value, "\d{3}(\.\d+)?")},
 With({e: If(IsEmpty(r2) || seul3, nav.Etage, EtageSaisi(First(r2).Value)),
       l: If(seul3, LocalSaisi(First(r2).Value), CountRows(r2) >= 2, LocalSaisi(Index(r2, 2).Value), "")},
 With({rb: LookUp(BlocsDe(pole, site), Bloc = bloc)},
  {Pole: pole, Site: site, SiteId: sid, Bloc: bloc, Etage: e, Local: l,
   Msg: If(IsEmpty(t), "",
     IsBlank(site), "Tapez d'abord le code du site, par exemple CHJ/A/+1.",
     IsBlank(bloc), "« " & First(r).Value & " » n'est pas un bloc de " & site & ".",
     !IsEmpty(r2) && !seul3 && IsBlank(e), "« " & First(r2).Value & " » : étage non reconnu (exemples : +1, -2, RDC, N01).",
     !IsBlank(e) && (RangEtage(e) < rb.RangMin || RangEtage(e) > rb.RangMax),
       "Le bloc " & bloc & " va de " & CodeEtage(rb.RangMin) & " à " & CodeEtage(rb.RangMax) & ".",
     CountRows(r2) > 2, "Au plus : site, bloc, étage, local.",
     "")}))))))));
```
**Exemples à Jolimont** (site courant CHJ) :

| Saisie | Résultat |
|---|---|
| `A +1` | A, N01 |
| `a/01/12` | A, N01, local 012 |
| `adg 0` | AdG, N00 |
| `N 1b` | N, N01b |
| `CHJ/A/N00/013` | inchangé |
| `013` (sur l'étage A/N00) | local 013 |
| `C +5` | « Le bloc C va de S-1 à N03. » |

```
// Suggestions sous le champ (galerie, 5 lignes au plus, Label Live)
ent_galSugg.Items = With({c: Cible(ent_txtAller.Text, gNav), tok: Upper(Trim(ent_txtAller.Text))}, Filter(Table(
   If(!IsBlank(tok) && IsBlank(c.Msg), {Lib: NomCourt(LookUp(colSites, ID = c.SiteId, 'nom complèt')) & " · bloc " & c.Bloc &
        If(IsBlank(c.Etage), "", " · " & EtageHumain(c.Etage) & " (" & c.Etage & ")") & If(IsBlank(c.Local), "", " · local " & c.Local), Ok: true, Bloc: ""}),
   If(!IsBlank(c.Msg), {Lib: c.Msg, Ok: false, Bloc: ""}),
   ForAll(FirstN(Filter(BlocsDe(gNav.Pole, gNav.Site), StartsWith(Upper(Bloc), tok) && Upper(Bloc) <> tok), 3) As b,
     {Lib: "Bloc " & b.Bloc & " · de " & CodeEtage(b.RangMin) & " à " & CodeEtage(b.RangMax), Ok: true, Bloc: b.Bloc})), !IsBlank(Lib)))
ent_galSugg.Visible = !IsBlank(Trim(ent_txtAller.Text))
// Aller (clic sur la 1re suggestion, ou OnChange du champ si la cible est complète)
With({c: Cible(ent_txtAller.Text, gNav)},
 If(!IsBlank(c.Msg), Set(gMsg, c.Msg),
  Set(gNav, Patch(gNav, {Pole: c.Pole, Site: c.Site, SiteId: c.SiteId, Bloc: c.Bloc, Etage: c.Etage, Local: c.Local,
                         Metier: If(!IsBlank(c.Local), "locaux", gNav.Metier)}));
  Reset(ent_txtAller);
  If(gNav.Metier = "locaux" && !IsBlank(c.Etage), Navigate(Scr_Etage, ScreenTransition.None), Navigate(Scr_Coupe, ScreenTransition.None))))
```
- **Sur Scr_Etage**, ajouter `Select(eta_btnVoir)` : `Navigate` vers l'écran déjà ouvert ne relance pas `OnVisible`.
- **Garde-fou** : si une pause de `DelayOutput` déclenche `OnChange` au milieu de la frappe, `OnChange` ne fait plus que `false`, et l'on n'avance qu'au clic sur la suggestion.

## H. Menu à deux couches (remarque 3)
### Rail replié (toujours visible)
| Contrôle | X, Y | Taille | Contenu |
|---|---|---|---|
| `P_rectRailFond` | 0, 56 | 56 × 712 | `gPal.Surface` |
| `P_rectRailBord` | 55, 56 | 1 × 712 | `gPal.Trait` |
| `P_btnRail` | 0, 64 | 56 × 48 | `Set(gRail, true)` ; « Ouvrir le menu » |
| `P_imgRail` | 17, 77 | 22 × 22 | `IcoSvg("menu", gPal.HxEncre2, false)` |
| `P_galRail` | 0, 120 | 56 × 336 | `Items = Sort(MenuMetiers, Ordre)`, `TemplateSize 48` |

Modèle de `P_galRail` :
- `P_btnRailE` : `ChoixMetier`, `Tooltip ThisItem.Titre`, `Fill If(actif, gPal.Actif, gPal.Transparent)` ;
- `P_rectRailE` : 3 × 48, accent si actif ;
- `P_imgRailE` : X 16, Y 12, 24 × 24, `EmbSvg(ThisItem.Cle, If(actif, gPal.HxAccentTexte, gPal.HxEncre2), If(actif, gPal.HxChaud, gPal.HxEncre2))` ;
- `P_rectRailSepE` : X 12, Y 0, 32 × 1, `Visible ThisItem.Ordre = 6`.

### Panneau ouvert
Tout le panneau a `Visible = gRail` et vient en dernier dans la liste, donc au premier plan.

| Contrôle | X, Y | Taille | Contenu |
|---|---|---|---|
| `P_rectMenuVoile` | 248, 56 | 1118 × 712 | `gPal.Scrim`, `OnSelect Set(gRail, false)`, `TabIndex -1` |
| `P_rectMenuFond` | 0, 56 | 248 × 712 | `gPal.Surface` |
| `P_rectMenuBord` | 247, 56 | 1 × 712 | `gPal.TraitFort` |
| `P_btnMenuReduire` | 0, 64 | 248 × 48 | « Réduire le menu », avec `P_imgMenuReduire` et `P_lblMenuReduire` |
| `P_galMenu` | 0, 120 | 248 × 364 | `TemplateSize 52` |

Modèle de `P_galMenu` :
- `P_btnMenuE` : `AccessibleLabel = ThisItem.Titre & If(!ThisItem.Pret, ", en préparation", "") & If(actif, ", métier actuel", "")` ;
- `P_imgMenuE` : X 16, Y 14 ;
- `P_lblMenuE` : X 56, Y 7, `Width = Parent.TemplateWidth - 68`, `Wrap = false`, 11, semibold si actif ;
- `P_rectMenuPrep` : X 56, Y 33, 6 × 6, `gPal.Chaud`, `Visible = !ThisItem.Pret` ;
- `P_lblMenuSub` : X 70, Y 27, « En préparation », 11, `gPal.Encre2`, `Visible = !ThisItem.Pret` ;
- `P_rectMenuSepE` : `Visible = ThisItem.Ordre = 6`.

```
// ChoixMetier (avec_dialogue vaut true sur Scr_Coupe et Scr_Etage)
Set(gRail, false);
If(ThisItem.Cle = gNav.Metier, false,
   !ThisItem.Site, Set(gMsg, ThisItem.Titre & " s'ouvrira directement, sans choix de pôle ni de site. En préparation."),
   !<avec_dialogue> || IsBlank(gNav.Site) || gToujoursRester,
      Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); <apres_choix>,
   Set(gDlg, {Cle: ThisItem.Cle, Titre: ThisItem.Titre}); SetFocus(<P>_imgDlgRester))
```

## I. Dialogue « rester ou changer de site » (remarque 6)
Il compte 11 contrôles, et tous ont `Visible = !IsBlank(gDlg.Cle)`. Il est posé après le menu, donc tout au premier plan.

| Contrôle | X, Y | Taille | Contenu |
|---|---|---|---|
| `P_rectDlgVoile` | 0, 0 | 1366 × 768 | `gPal.Scrim`, `OnSelect false`, `TabIndex -1` |
| `P_rectDlg` | 423, 266 | 520 × 236 | `gPal.Surface`, bordure `gPal.TraitFort` 1 |
| `P_lblDlgT` | 447, 286 | 472 × 30 | `"Ouvrir " & gDlg.Titre`, 15 semibold, `Role Heading2` |
| `P_lblDlgTxt` | 447, 318 | 472 × 44 | texte ci-dessous, `Live Polite` |
| `P_imgDlgCase` | 447, 378 | 20 × 20 | case à cocher (voir après) |
| `P_lblDlgCase` | 475, 372 | 440 × 32 | « Toujours garder l'emplacement pendant cette session » |
| `P_lblDlgRester` | 447, 422 | 190 × 44 | `Fill gPal.AccentTexte`, `Color gPal.Fond`, « Rester ici » |
| `P_imgDlgRester` | 447, 422 | 190 × 44 | cible transparente, `HoverFill gPal.Voile`, focus 3 px, `TabIndex 0`, action Rester |
| `P_lblDlgAutre` | 649, 422 | 190 × 44 | bordure `gPal.Bouton`, « Choisir un autre site » |
| `P_imgDlgAutre` | 649, 422 | 190 × 44 | cible transparente, action Autre site |
| `P_lblDlgAnnuler` | 851, 422 | 68 × 44 | « Annuler », souligné, `OnSelect Set(gDlg, {Cle: "", Titre: ""})`, `TabIndex 0` |

Texte de `P_lblDlgTxt` :
```
"Vous êtes sur " & NomCourt(LookUp(colSites, ID = gNav.SiteId, 'nom complèt')) &
If(IsBlank(gNav.Bloc), "", ", bloc " & gNav.Bloc & If(IsBlank(gNav.Etage), "", ", " & Lower(EtageHumain(gNav.Etage)))) &
". Garder cet emplacement ?"
```
Case à cocher (`P_imgDlgCase`) :
- `Image If(locToujours, IcoSvg("valider", gPal.HxAccentTexte, false), "")` ;
- bordure `gPal.Encre2` 1 ;
- `OnSelect UpdateContext({locToujours: !locToujours})` ;
- `AccessibleLabel "Toujours garder l'emplacement pendant cette session, " & If(locToujours, "coché", "non coché")`.

```
// Rester ici
Set(gNav, Patch(gNav, {Metier: gDlg.Cle})); Set(gToujoursRester, locToujours); Set(gDlg, {Cle: "", Titre: ""}); Set(gMsg, "");
If(gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None))     // Scr_Etage seulement
// Choisir un autre site
Set(gNav, Patch(gNav, {Metier: gDlg.Cle, Site: "", SiteId: 0, Bloc: "", Etage: "", Local: ""}));
Set(gDlg, {Cle: "", Titre: ""}); Navigate(Scr_Site, ScreenTransition.None)
```
**Piège du focus** : sur les écrans qui portent le dialogue, le générateur remplace chaque `TabIndex: =0` hors du dialogue par `=If(IsBlank(gDlg.Cle), 0, -1)`.

## J. Fiche complète, Scr_Local (remarque 7)
```
ChampsLocal = Table(
 {k: "", lib: "Identité", typ: "titre", edit: false, col: 1, rg: 1},
 {k: "nom", lib: "Nom du local", typ: "texte", edit: false, col: 1, rg: 2},
 {k: "service", lib: "Service", typ: "texte", edit: false, col: 1, rg: 3},
 {k: "dep", lib: "Département", typ: "texte", edit: true, col: 1, rg: 4},
 {k: "bu", lib: "BU", typ: "texte", edit: false, col: 1, rg: 5},
 {k: "code", lib: "Code", typ: "texte", edit: false, col: 1, rg: 6},
 {k: "existe", lib: "Existe ?", typ: "texte", edit: true, col: 1, rg: 7},
 {k: "itemid", lib: "Item_ID", typ: "texte", edit: false, col: 1, rg: 8},
 {k: "", lib: "Dimensions", typ: "titre", edit: false, col: 1, rg: 9},
 {k: "surface", lib: "Surface (m²)", typ: "nombre", edit: true, col: 1, rg: 10},
 {k: "perim", lib: "Périmètre (m)", typ: "nombre", edit: true, col: 1, rg: 11},
 {k: "hsp", lib: "Hauteur sous plafond (m)", typ: "nombre", edit: true, col: 1, rg: 12},
 {k: "nblit", lib: "Lits", typ: "nombre", edit: true, col: 1, rg: 13},
 {k: "nbfaut", lib: "Fauteuils", typ: "nombre", edit: true, col: 1, rg: 14},
 {k: "nbpers", lib: "Personnes", typ: "nombre", edit: true, col: 1, rg: 15},
 {k: "", lib: "Usage", typ: "titre", edit: false, col: 2, rg: 1},
 {k: "type", lib: "Type de local", typ: "choix", edit: true, col: 2, rg: 2},
 {k: "sol", lib: "Type de sol", typ: "choix", edit: true, col: 2, rg: 3},
 {k: "", lib: "Sécurité", typ: "titre", edit: false, col: 2, rg: 4},
 {k: "feu", lib: "Protection incendie", typ: "choix", edit: true, col: 2, rg: 5},
 {k: "elec", lib: "Protection électrique", typ: "choix", edit: true, col: 2, rg: 6},
 {k: "amiante", lib: "Amiante", typ: "ouinon", edit: true, col: 2, rg: 7},
 {k: "hap", lib: "HAP", typ: "texte", edit: true, col: 2, rg: 8},
 {k: "dang", lib: "Produits dangereux", typ: "ouinon", edit: true, col: 2, rg: 9},
 {k: "rx", lib: "RX", typ: "ouinon", edit: true, col: 2, rg: 10},
 {k: "ctrl", lib: "Contrôlé", typ: "ouinon", edit: true, col: 2, rg: 11},
 {k: "surv", lib: "Surveillé", typ: "ouinon", edit: true, col: 2, rg: 12},
 {k: "", lib: "Techniques", typ: "titre", edit: false, col: 3, rg: 1},
 {k: "clim", lib: "Climatisé", typ: "ouinon", edit: true, col: 3, rg: 2},
 {k: "extr", lib: "Extraction", typ: "ouinon", edit: true, col: 3, rg: 3},
 {k: "ge", lib: "Groupe d'extraction", typ: "texte", edit: true, col: 3, rg: 4},
 {k: "puls", lib: "Pulsion", typ: "ouinon", edit: true, col: 3, rg: 5},
 {k: "gp", lib: "Groupe de pulsion", typ: "texte", edit: true, col: 3, rg: 6},
 {k: "", lib: "Projet", typ: "titre", edit: false, col: 3, rg: 7},
 {k: "pid", lib: "Projet", typ: "texte", edit: false, col: 3, rg: 8},
 {k: "numfm", lib: "N° FM", typ: "texte", edit: false, col: 3, rg: 9},
 {k: "pdesc", lib: "Description", typ: "texte", edit: false, col: 3, rg: 10}
);
```
La galerie `loc_galFiche` est rangée en colonnes. Elle mesure X 72, Y 140, 900 × 480, avec `WrapCount 3` et `TemplateSize 32`.
```
loc_galFiche.Items = With({n: Max(ChampsLocal, rg)}, AddColumns(
  ForAll(Sequence(n * 3) As i, With({c: Mod(i.Value - 1, 3) + 1, r: RoundUp(i.Value / 3, 0)},
    With({x: LookUp(ChampsLocal, col = c && rg = r)}, If(IsBlank(x), {k: "", lib: "", typ: "vide", edit: false, col: c, rg: r}, x)))),
  v, With({l: gLocal}, Switch(k,
    "nom", l.'Nom local', "service", l.Service, "dep", l.'Nom du Département', "bu", l.BU, "code", l.Code,
    "existe", l.'Existe?', "itemid", Text(l.Item_ID),
    "surface", Text(l.Surface), "perim", Text(l.Périmètre), "hsp", Text(l.'Hauteur Sous plafond'),
    "nblit", Text(l.NbLit), "nbfaut", Text(l.NbFaut), "nbpers", Text(l.'Nombre de personnes?'),
    "type", l.'Type de local'.Value, "sol", l.'Type de Sol'.Value,
    "feu", l.'Degré de protection incendie'.Value, "elec", l.'Degré de protection électrique'.Value,
    "amiante", l.Amiante.Value, "hap", l.Titre_HAP,                      // (V) .Value si choix ; If(x, "Oui", "Non") si booléen
    "dang", l.'Produit Dangereux?'.Value, "rx", l.'RX?'.Value, "ctrl", l.'Contrôlé?'.Value, "surv", l.'Surveillé?'.Value,
    "clim", l.'Climatisé?'.Value, "extr", If(IsBlank(l.Extraction), "", If(l.Extraction, "Oui", "Non")), "ge", l.Nom_GE,
    "puls", If(IsBlank(l.Pulsion), "", If(l.Pulsion, "Oui", "Non")), "gp", l.Nom_GP,
    "pid", gProjet.Project_ID & "", "numfm", gProjet.NumFM & "", "pdesc", gProjet.Description, ""))))
```
Modèle de la galerie :
- **`loc_lblSec`** : `Visible typ = "titre"`, 13 semibold, `Role Heading2`.
- **`loc_lblLib`** : X 0, largeur 128, 11, `gPal.Encre2`.
- **`loc_lblVal`** :
  - X 134, largeur 158 ;
  - texte `Coalesce(ThisItem.v, "à compléter")`, en italique si vide ;
  - `Visible (!locEdit || !ThisItem.edit) && typ <> "titre"`.
- **`loc_txtVal`** :
  - Classic/TextInput, `Default ThisItem.v` ;
  - `Visible locEdit && edit && typ in ["texte", "nombre"]`.
- **`loc_ddVal`** :
  - Classic/DropDown, `Default ThisItem.v` ;
  - `Visible locEdit && edit && typ in ["choix", "ouinon"]` ;
  - `Items` donné ci-dessous.

```
loc_ddVal.Items = Switch(ThisItem.k,
  "type", ForAll(Choices('HEL-ISE'.'Type de local'), {Value: ThisRecord.Value}),
  "sol",  ForAll(Choices('HEL-ISE'.'Type de Sol'), {Value: ThisRecord.Value}),
  "feu",  ForAll(Choices('HEL-ISE'.'Degré de protection incendie'), {Value: ThisRecord.Value}),
  "elec", ForAll(Choices('HEL-ISE'.'Degré de protection électrique'), {Value: ThisRecord.Value}),
  ["", "Oui", "Non"])
// Lecture de la fiche, à l'ouverture de Scr_Local (gLocal = la ligne de colLocaux)
Set(gCleLocal, gLocal.Title); Set(gCleInfl, CleInfl(gLocal.Title));
Concurrent(
  If(IsEmpty(colRefInfl), ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE')),
  IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))), Clear(colInfl); Set(gInflKo, true)),
  ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)),
  ClearCollect(colHeloise, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)),
  Set(gProjet, If(IsBlank(gLocal.Project_Info.Id), Blank(), LookUp('Liste des projets', ID = gLocal.Project_Info.Id))))
CleInfl(code: Text): Text = IfError(With({p: Split(code, "/")}, Index(p, 1).Value & "/" & Index(p, 3).Value & "/" & Index(p, 4).Value & " - "), "");
```
- `Existe?` est un texte : on affiche sa valeur brute, sans le traiter comme un booléen. Cela corrige miha.py:759.
- `QR_Code` : Image 96 × 96 sous la colonne 3, `Image = gLocal.QR_Code`.

## K. Influences externes (remarque 8)
```
loc_galInfl.Items = SortByColumns(ForAll(Distinct(colRefInfl, CodeFamille) As f,
  With({ref: LookUp(colRefInfl, CodeFamille = f.Value), sel: LookUp(colInfl, CodeInfluence = f.Value && Local.Value = gLocal.Title)},
  With({v: LookUp(colRefInfl, ID = sel.InfluenceSelectionnee.Id)},
    {Fam: f.Value, Famille: ref.LibelléFamille, Ordre: Min(Filter(colRefInfl, CodeFamille = f.Value), OrdreAffichage),
     Saisi: !IsBlank(v), IdVal: v.ID, Code: v.CodeComplet, Court: v.LibelléCourt, Normal: v.EstValeurNormale,   // (V) booléen ou choix
     Cond: v.Conditions, Ex: v.Exemples, Ref: v.Ref_RGIE_Livre1}))), "Ordre")
```
Galerie : X 990, Y 172, 352 × 300, `WrapCount 3`, `TemplateSize 50`.

Chaque case comprend :
- le code, en 15 semibold (« — » si la famille n'est pas saisie) ;
- la famille, en 11, `gPal.Encre2` ;
- le libellé court, en 11 ;
- une barre de 3 px à gauche, `gPal.Chaud`, `Visible = Saisi && !Normal`.

Le clic fait `UpdateContext({locCase: ThisItem.Fam})`. Un Label `Live` montre alors :
```
With({c: LookUp(loc_galInfl.AllItems, Fam = locCase)}, c.Famille & " " & c.Code & " : " & c.Court & ". " & c.Cond & If(IsBlank(c.Ex), "", " Exemples : " & c.Ex) & " (RGIE " & c.Ref & ")")
```
- En-tête de la carte : `If(IsEmpty(Filter(loc_galInfl.AllItems, Saisi)), "Aucune influence saisie pour ce local (saisies pour 2 locaux seulement, CHJ/A/N00/001 et 002)", CountRows(Filter(loc_galInfl.AllItems, Saisi && !Normal)) & " hors valeur normale sur 17")`.
- En édition, un Classic/DropDown `Items = Filter(colRefInfl, CodeFamille = ThisItem.Fam)` montre `TexteAffiché`.

## L. Édition, vérification, enregistrement (remarques 10 et 14)
```
// Vérifier
ClearCollect(colDiff, Filter(ForAll(Filter(loc_galFiche.AllItems, edit) As f,
  With({ap: If(f.typ in ["choix", "ouinon"], f.loc_ddVal.Selected.Value, Trim(f.loc_txtVal.Text))},
    If(Coalesce(f.v, "") <> Coalesce(ap, ""), {k: f.k, typ: f.typ, Champ: f.lib, Avant: f.v, Apres: ap}))), !IsBlank(k)));
UpdateContext({locFautifs: Concat(Filter(colDiff, typ = "nombre" && !IsBlank(Apres) && IsError(Value(Apres))), Champ, ", ")});
If(IsEmpty(colDiff), Set(gMsg, "Aucun changement."), !IsBlank(locFautifs), Set(gMsg, "Nombre attendu : " & locFautifs & "."),
   UpdateContext({locRelire: true}))        // panneau « Relire » : colDiff (avant → après) + loc_txtMotif obligatoire

// Enregistrer (DisplayMode : Disabled si locEcrit ou motif vide)
UpdateContext({locEcrit: true});
With({frais: LookUp('HEL-ISE', ID = gLocal.ID), lot: Text(GUID()), e: loc_galFiche.AllItems},
 If(frais.Modified > gLocal.Modified,
  Set(gMsg, "Ce local a été modifié le " & Text(frais.Modified, "dd/mm/yyyy hh:mm") & " par " & frais.'Modified By'.DisplayName & ". Rien n'a été écrit : rechargez la fiche."),
  IfError(
   With({r: Patch('HEL-ISE', frais, {
      'Nom du Département': LookUp(e, k = "dep").loc_txtVal.Text,
      'Existe?': LookUp(e, k = "existe").loc_txtVal.Text,
      Surface: Value(LookUp(e, k = "surface").loc_txtVal.Text),
      'Type de Sol': With({s: LookUp(e, k = "sol").loc_ddVal.Selected.Value}, If(IsBlank(s), Blank(), {Value: s})),
      Extraction: With({s: LookUp(e, k = "extr").loc_ddVal.Selected.Value}, If(IsBlank(s), Blank(), s = "Oui"))
      /* … un terme par ligne edit = true de ChampsLocal, écrit par le générateur selon le type vérifié (V) … */ })},
    Patch(colLocaux, LookUp(colLocaux, ID = r.ID), r); Set(gLocal, r);
    IfError(
     Collect('MIHA - Journal des locaux', ForAll(colDiff As d, {Title: r.Title, ItemIdLocal: r.ID, Champ: d.Champ, Avant: d.Avant,
        Apres: d.Apres, Motif: loc_txtMotif.Text, Lot: lot, Origine: {Value: "Modification"}}));
     Clear(colDiff); UpdateContext({locEdit: false, locRelire: false}); Set(gMsg, "Enregistré. Le journal est à jour."),
     UpdateContext({locReprendre: true});
     Set(gMsg, "Le local est enregistré, mais le journal n'a pas pu être écrit (" & FirstError.Message & "). Utilisez Reprendre."))),
   Set(gMsg, "Rien n'a été enregistré : " & FirstError.Message))));
UpdateContext({locEcrit: false})
```
- **Visibilité** : `loc_btnModifier.Visible = DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission)`. Pour les autres, un texte en 11 : « Lecture seule : droits SharePoint ».
- **Reprendre** : refait le seul `Collect` du journal avec `colDiff`, qui a été gardé.

## M. Journal fusionné (remarque 14)
```
loc_galJournal.Items = SortByColumns(Table(
  ForAll(colJournal, {Quand: Created, Qui: 'Created By'.DisplayName,
     Quoi: Champ & " : " & Coalesce(Avant, "vide") & " → " & Coalesce(Apres, "vide"), Pourquoi: Motif}),
  ForAll(Filter(colHeloise, !(ID_Request in colJournal.Demande)), {Quand: Created, Qui: 'Created By'.DisplayName,
     Quoi: "Nom : " & Room_Name & " → " & Room_Projete & " ; service : " & Service_Name & " → " & 'Service_Projeté',
     Pourquoi: "Demande Heloise " & ID_Request})), "Quand", SortOrder.Descending)
```
- Le filtre sur `colJournal.Demande` empêche un changement d'utilisation fait par MIHA de paraître deux fois. Les demandes V2 apparaissent telles quelles.
- Chaque ligne affiche `Text(Quand, "d mmm yyyy, hh:mm")`, `Qui`, `Quoi` et `Pourquoi`.

## N. Plan PRISME de l'étage (remarque 12)
```
// eta_btnCharger.OnSelect : la lecture de l'étage et celle de PRISME partent ensemble
// (Select() ne fait que mettre un OnSelect en file : il ne sert à rien dans Concurrent)
Concurrent(
  IfError(ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, gCleEtage))), Set(gEtageKo, true)),
  If(IsEmpty(colPrisme) && !gPrismeLu,
     IfError(ClearCollect(colPrisme, Filter(PRISME, 'Est le dernier' = true)); Set(gPrismeLu, true), Set(gPrismeKo, true))));  // (V) booléen ou .Value = "Oui"
// … puis la suite actuelle (RemoveIf / Collect dans colLocaux, colEtagesLus), et :
Set(gPlan, First(Sort(Filter(colPrisme, BU.Value = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage && Disc_Type.Value in ["ARC-PAR", "ARC-SER"]),
                      If(Disc_Type.Value = "ARC-PAR", 0, 1))))
```
Le second `Set` est aussi refait à chaque changement d'étage.

Panneau « L'étage », visible quand aucun local n'est choisi (X 990, largeur 360) :
- **`eta_lblPlanAbsent`** (sous l'image) : « Aperçu indisponible : ouvrez le PDF ». Si la vignette existe, l'image le recouvre ; aucune détection n'est nécessaire.
- **`eta_imgPlan`** : X 1014, Y 196, 312 × 200, `Image gPlan.Thumbnail.Large`, `ImagePosition Fit`, `Fill gPal.Fond`.
- **`eta_lblPlan`** :
  ```
  If(gPrismeKo, "PRISME n'a pas pu être lu.", IsBlank(gPlan),
     "Aucun plan d'architecture « dernier indice » dans PRISME pour " & gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & ".",
     "Plan d'architecture · " & gPlan.Disc_Type.Value & " · indice " & gPlan.Indice &
     If(IsBlank(gPlan.'Date de l''indice'), "", " · " & Text(gPlan.'Date de l''indice', "d mmmm yyyy")))
  ```
- **`eta_btnPlan`** : « Ouvrir le PDF », `OnSelect Launch(gPlan.'{Link}')`, `Visible !IsBlank(gPlan)`.
- **Les trois premiers services** de `colServices` (section O), et en pied : `Text(gTotM2, "#,##0", "fr-BE") & " m² · " & CountRows(...) & " locaux"`.

## O. Services de l'étage (remarque 18)
```
// Après chaque lecture ou changement d'étage
ClearCollect(colServices, SortByColumns(AddColumns(GroupBy(Filter(colLocaux, StartsWith(Title, gCleEtage)), Service, L),
   N, CountRows(L), M2, Sum(L, Surface), SansM2, CountIf(L, IsBlank(Surface))), "M2", SortOrder.Descending));
Set(gTotM2, Sum(colServices, M2)); Set(gMaxM2, Max(1, Max(colServices, M2)))
```
Chaque ligne de `eta_galServices` (hauteur 44) affiche :
- `Coalesce(ThisItem.Service, "Sans service")` ;
- `ThisItem.N & If(ThisItem.N > 1, " locaux", " local")` ;
- `Text(ThisItem.M2, "#,##0", "fr-BE") & " m²"` ;
- `Round(100 * ThisItem.M2 / Max(gTotM2, 1), 0) & " %"` ;
- une barre `Rectangle` de hauteur 4, `Width = 160 * ThisItem.M2 / gMaxM2`, `gPal.Accent` ;
- la surface moyenne : `If(ThisItem.N - ThisItem.SansM2 > 0, Text(ThisItem.M2 / (ThisItem.N - ThisItem.SansM2), "0.0") & " m² en moyenne", "")` ;
- en pied : `Sum(colServices, SansM2) & " locaux sans surface"`.

Le clic fait `Set(gFiltreService, Coalesce(ThisItem.Service, "(sans)")); Set(gVueEtage, "locaux")`. La liste des locaux ajoute alors le filtre `&& (IsBlank(gFiltreService) || Coalesce(Service, "(sans)") = gFiltreService)`, et une puce « Service : … » permet de le retirer.

Onglets : deux Labels, « Locaux · n » et « Services · m », soulignés en accent quand ils sont actifs. Leurs cibles portent `AccessibleLabel "Onglet Services, " & m & " services" & If(gVueEtage = "services", ", affiché", "")`.

## P. Sélection et changement d'utilisation (remarque 11)
```
// Scr_Etage
eta_btnSelection.OnSelect = UpdateContext({locSel: !locSel}); If(!locSel, Clear(colSel))
eta_btnLigne.OnSelect = If(locSel, If(IsBlank(LookUp(colSel, ID = ThisItem.ID)), Collect(colSel, ThisItem), RemoveIf(colSel, ID = ThisItem.ID)),
                                   Set(gNav, Patch(gNav, {Local: Last(Split(ThisItem.Title, "/")).Value})))
eta_btnChanger.OnSelect = Navigate(Scr_Usage, ScreenTransition.None)     // barre basse : CountRows(colSel) & " locaux sélectionnés"
// Scr_Local : un seul local
ClearCollect(colSel, gLocal); Navigate(Scr_Usage, ScreenTransition.None)

// Scr_Usage.OnVisible
If(IsEmpty(colProjets), ClearCollect(colProjets, Filter('Liste des projets', Statut.Value = "Exécution")))
usa_ddProjet.Items = Sort(Filter(colProjets, Site.Value = gNav.Site || Site.Value = "HEL"), Description)     // comme V2

// Enregistrer (une action, bouton désactivé pendant l'écriture)
UpdateContext({locEcrit: true});
IfError(
 With({num: Text(First(Sort('Heloise - Room Change Request', ID, SortOrder.Descending)).ID + 1, "0000"), p: usa_ddProjet.Selected, lot: Text(GUID())},
  Patch('Heloise - Room Change Request', Defaults('Heloise - Room Change Request'),
     {Item_ID: num, Date: Text(Today(), "dd/mm/yyyy"), Emetteur: User().Email, Raison: p.Description,
      'Numéro de raison': "BIM-" & p.Project_ID, Site: gNav.Site});
  ForAll(usa_galSel.AllItems As s,
   With({nom: Coalesce(Trim(s.usa_txtNom.Text), s.'Nom local'),
         serv: Coalesce(Trim(s.usa_cbServ.SearchText), s.usa_cbServ.Selected.Value, Trim(usa_txtServTous.Text), s.Service)},
    Patch('Heloise - Room Change Request Details', Defaults('Heloise - Room Change Request Details'),
       {Id: num, ID_Request: num, Room_Number: s.Title, Room_Name: s.'Nom local', Service_Name: s.Service,
        Room_Projete: nom, Service_Projeté: serv, Site: gNav.Site});
    With({r: Patch('HEL-ISE', LookUp(colLocaux, ID = s.ID), {'Nom local': nom, Service: serv, Project_Info: {Id: p.ID, Value: Text(p.Project_ID)}})},
      Patch(colLocaux, LookUp(colLocaux, ID = r.ID), r));
    Collect('MIHA - Journal des locaux', Table(
       {Title: s.Title, ItemIdLocal: s.ID, Champ: "Nom du local", Avant: s.'Nom local', Apres: nom, Motif: p.Description, Lot: lot, Origine: {Value: "Changement d'utilisation"}, Demande: num},
       {Title: s.Title, ItemIdLocal: s.ID, Champ: "Service", Avant: s.Service, Apres: serv, Motif: p.Description, Lot: lot, Origine: {Value: "Changement d'utilisation"}, Demande: num}))));
  Set(gMsg, "Demande " & num & " enregistrée : " & CountRows(usa_galSel.AllItems) & " locaux mis à jour.")),
 Set(gMsg, "Échec : " & FirstError.Message & ". Ce qui a été écrit figure au journal."));
UpdateContext({locEcrit: false})
```
- **Format V2** : `Item_ID` et `Id` sont les noms affichés du `Title` des deux listes Heloise. Les mêmes champs sont écrits que dans `Scr_Loading` V2 (`Room_Number` = code complet), donc V2 relit les demandes MIHA.
- **Type de local** : ce champ facultatif est absent des listes Heloise. Il est écrit dans HEL-ISE et au journal seulement.

## Q. Silhouettes : liste compacte pour les pôles sans blocs (remarque 17)
```
// Scr_Site.OnVisible
UpdateContext({locCompact: IsEmpty(Filter(colBU, Pôle = gNav.Pole && !IsBlank(RangEtage(Etage))))})
sit_galSites.Items = SortByColumns(AddColumns(Filter(colSites, Pôle.Value = gNav.Pole && Statut.Value = "Actif"),
                       NbBlocs, CountRows(BlocsDe(gNav.Pole, Nom))), "NbBlocs", SortOrder.Descending, "Nom", SortOrder.Ascending)
sit_galSites.TemplateSize = If(locCompact, 64, 272)   WrapCount = If(locCompact, 3, 4)
sit_btnTuile.OnSelect = Set(gNav, Patch(gNav, {Site: ThisItem.Nom, SiteId: ThisItem.ID, Bloc: "", Etage: "", Local: ""})); Navigate(Scr_Coupe, ScreenTransition.None)
// Scr_Coupe.OnVisible (ajout) : site sans bloc = carte d'identité ouverte, pas d'impasse
If(IsEmpty(gBlocs), Select(cou_btnCarte); Set(gMsg, "Aucun bloc encodé dans Business Units pour ce site : pas de coupe. Voici sa carte d'identité."))
```

## R. Contrôle de style (`tools/lint_miha.py`, à créer ; remarque 16)
Il lit chaque YAML de `v4/screens` et échoue si l'une de ces conditions est vraie :
1. `ColorValue("#` ou `RGBA(` apparaît hors de Scr_Garde : toute couleur passe par `gPal.*`.
2. `Font` diffère de `Font.'Segoe UI'`, ou `Size` n'appartient pas à {11, 13, 15, 21} (titres d'écran 21, comme aujourd'hui).
3. Un `Rectangle` ou une `Image` porte `OnSelect` sans `AccessibleLabel`, ou avec un `TabIndex` autre que 0 ou que la formule du dialogue.
4. Un caractère emoji apparaît (plages Unicode 1F300 à 1FAFF et 2600 à 27BF).
5. Une propriété de `NON_PRISES` est présente après `_nettoie`, signe d'une erreur de générateur.
6. Un écran ne commence pas par `entete`, `rail` et `statut`, ou n'a pas de Label `Role Heading1`.
7. Le budget de contrôles est dépassé : 80 en général, 115 pour Scr_Etage et Scr_Local, à réduire plus tard avec les composants `cmpEntete` et `cmpMenu` (T10, étape 3).
