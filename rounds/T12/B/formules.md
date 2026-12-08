# Table B, T12 : annexe des formules (syntaxe en-US, comme les YAML de `v4/screens` ; App.Formulas passe par `to_fr`)

Préfixe `P_` = préfixe de l'écran (`pol`, `sit`, `cou`, `eta`, `loc`, `uti`) : `miha.py` génère chaque pièce pour chaque écran.

## A1. Emblèmes des métiers (App.Formulas)
```
Emblemes = Table(
  {k: "locaux",        d: "M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4", a: "M4 4.5h16M4 3v3M20 3v3"},
  {k: "incendie",      d: "M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14", a: "M9 15h6"},
  {k: "entretien",     d: "M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11", a: "M5 3v4M3 5h4"},
  {k: "maintenance",   d: "M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z", a: "M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z"},
  {k: "environnement", d: "M5 19C5 10 10 5 19 5c0 9-5 14-14 14z", a: "M5 19l9-9"});
EmblemeSvg(cle: Text, trait: Text, accent: Text): Text = With({e: LookUp(Emblemes, k = cle)},
  "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>" &
  "<path d='" & e.d & "' stroke='" & trait & "'/><path d='" & e.a & "' stroke='" & accent & "'/></svg>"));
```
Le paramètre s'appelle `cle` et non `k` : dans `LookUp`, `k` désignerait le champ de la table (masquage).

## A2. Thème : initialisation sur chaque écran, bouton libellé
- Première ligne de **chaque** `OnVisible` (générée par `miha.py`) : `If(IsBlank(gPal.Fond), Set(gSombre, true); Set(gPal, PalSombre));`
- `P_btnTheme` (Rectangle, 124 × 40, X 1230, Y 8) : `OnSelect = Set(gSombre, !gSombre); Set(gPal, If(gSombre, PalSombre, PalClair))`, `AccessibleLabel = If(gSombre, "Passer au thème clair", "Passer au thème sombre")`, `TabIndex = 0`.
- `P_imgTheme` 18 × 18 : `IcoSvg(If(gSombre, "soleil", "theme"), "#FFFFFF", false)` ; `P_lblTheme` : `If(gSombre, "Thème clair", "Thème sombre")`, Size 11, blanc.
- Palettes : ajouter `SurAccent` (sombre `#0E1B1D`, clair `#0F2A2F`) et `Voile` de dialogue `RGBA(4, 20, 22, 0.6)` ; `cou_btnTour.HoverFill/PressedFill` passent sur `gPal.Voile` / `gPal.VoileAppui` (seules couleurs en dur relevées par `verif_style.py`).

## A3. En-tête : emblème du métier et fil d'Ariane
- `P_imgMetier` : X 140, Y 14, 28 × 28, `Image = EmblemeSvg(gNav.Metier, "#FFFFFF", gPal.HxChaud)`, `AccessibleLabel = ""` (décoratif : le premier segment dit le métier).
- Segment i : `P_lblFil{i}.Width = LargeurTexte(<texte>, 11, <dernier>) + 2` ; `X` = 178 pour le premier, sinon `P_imgCote{i}.X + 22 + 8` ; `P_imgCote{i}.X = P_lblFil{i-1}.X + P_lblFil{i-1}.Width + 8`.
- `LargeurTexte` : celle de la copie de travail (21 h 01), table de chasses Segoe UI par classes de caractères, `exactin` sensible à la casse. Contrôle : « Pôle hospitalier » à 11 pt = 100,6 px calculés pour ≈ 100 px mesurés (`CONSTATS_SUPP.md`).
- Segments cliquables : un `bouton()` transparent de même X et largeur, posé au-dessus ; le libellé perd `OnSelect` (13 libellés cliquables relevés, sans rôle de bouton).

## A4. Menu en deux couches (fini le redimensionnement de galerie)
- Couche 1, toujours visible : `P_galRailIco` (X 0, Y 125, **Width 56 fixe**, TemplateSize 48, Items `Sort(MenuMetiers, Ordre)`), modèle : `bouton` 56 × 48 (Tooltip = titre), barre 3 px, image 22 px ; trait de 1 px en haut de la ligne `Ordre = 6` (séparateur de groupe, une galerie au lieu de deux).
- Couche 2, `Visible = gRail` et posée **en dernier** (premier plan) : `P_rectRailVoile` (X 232, Y 56, 1134 × 712, transparent, `OnSelect = Set(gRail, false)`, `TabIndex = -1`), `P_rectRailPanneau` (X 0, Y 56, 232 × 712, `gPal.Surface`, bord droit `gPal.TraitFort`), `P_galRailOuvert` (**Width 232 fixe**) dont le libellé est `X 53, Width 167, Wrap false`.
- Image d'un métier : `If(ThisItem.Groupe = 1, EmblemeSvg(ThisItem.Cle, If(ThisItem.Cle = gNav.Metier, gPal.HxAccentTexte, gPal.HxEncre2), gPal.HxChaud), IcoSvg(ThisItem.Ico, …, false))`.

## A5. Changement de métier avec un lieu choisi (Scr_Coupe, Scr_Etage, Scr_Local)
Rail, `OnSelect` du modèle :
```
=Set(gRail, false);
If(ThisItem.Cle = gNav.Metier, false,
   !ThisItem.Site, Set(gMsg, ThisItem.Titre & " s'ouvrira directement, sans choix de pôle ni de site. En préparation."),
   IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})),
   Set(gDlgMetier, ThisItem.Cle))
```
Dialogue (`Visible = !IsBlank(gDlgMetier)`, posé en tout dernier) : voile plein écran `gPal.Voile`, panneau 560 × 236 (X 403, Y 266), emblème du métier visé, titre `"Passer à " & LookUp(MenuMetiers, Cle = gDlgMetier).Titre` (Heading2), texte `"Vous êtes sur " & <site> & " · Bloc " & gNav.Bloc & " · " & gNav.Etage & "."`, trois **boutons classiques** (focus clavier natif) :
- `P_dlgRester` (« Rester sur Bloc A · N00 ») : `Set(gNav, Patch(gNav, {Metier: gDlgMetier})); Set(gDlgMetier, Blank()); If(gNav.Metier = "locaux" && !IsBlank(gNav.Etage), Navigate(Scr_Etage, ScreenTransition.None), App.ActiveScreen.Name = "Scr_Coupe", false, Navigate(Scr_Coupe, ScreenTransition.None))`
- `P_dlgSite` (« Choisir un autre site ») : `Set(gNav, Patch(gNav, {Metier: gDlgMetier, Site: "", SiteId: 0, Bloc: "", Etage: "", Local: ""})); Set(gDlgMetier, Blank()); Navigate(Scr_Site, ScreenTransition.None)`
- `P_dlgAnnuler` : `Set(gDlgMetier, Blank())`.
Sur la coupe, « Rester » ne navigue pas vers l'écran ouvert : tout ce qui dépend du métier lit `gNav.Metier` dans ses formules (D6 de T10).

## A6. Coupe et silhouettes : une seule géométrie
```
TGeo := Type({n: Number, H0: Number, L0: Number, P: Number, R: Number, X0: Number, T0: Number});
GeoCoupe(b: TBlocs): TGeo = With({n: Max(CountRows(b), 1), H0: Max(Max(b, RangMax), 0), L0: Min(Min(b, RangMin), 0)},
  With({P: Max(36, Min(120, RoundDown(860 / n, 0))), R: Min(64, RoundDown(440 / (H0 - L0 + 1), 0))},
    {n: n, H0: H0, L0: L0, P: P, R: R, X0: Max(80, Round((986 - n * P) / 2, 0)), T0: Round((460 - (H0 - L0 + 1) * R) / 2, 0)}));
```
- `CoupeSvg(b: TBlocs, g: TGeo, sel: Text, et: Text, sombre: Boolean)` : tous les `36` deviennent `g.R`, les `10 +` deviennent `g.T0 +`. `Scr_Coupe.OnVisible` : `UpdateContext({locGeo: GeoCoupe(gBlocs)})` ; `cou_imgCoupe.Image = CoupeSvg(gBlocs, locGeo, gNav.Bloc, gNav.Etage, gSombre)` ; `cou_galTours` (horizontale, `TemplateSize = locGeo.P`), `cou_galEtages.TemplateSize = locGeo.R`, `cou_rectSol`, `cou_rectBande`, `cou_lblN00` : mêmes `locGeo.R`, `locGeo.T0`. Le dessin et les zones cliquables ne peuvent plus diverger.
- Étage choisi : le rectangle plein `ci` devient un contour `stroke` chaud de 2 px (`#E39A4B` / `#B8610F`), sans remplissage ; libellé du bloc choisi en `gPal.SurAccent` (contraste 9,4:1 en sombre, 4,5:1 en clair).
- `SilhouetteSvg` : largeur de bloc `w = Min(40, (247 - (n - 1) * 2) / n)` écrite avec `Nb()` (décimales), hauteur d'étage `h = Min(14, 70 / (H0 + 1), 30 / Max(-L0, 1))` au lieu de 8 ; les lignes de niveaux des sous-sols se tracent **dans chaque bloc** (comme au-dessus du sol) et non plus sur toute la largeur en couleur de terre (cause des « sous-sols en morceaux »).
- `Scr_Site.OnVisible` : `UpdateContext({locSites: AddColumns(Filter(colSites, Pôle.Value = gNav.Pole && Statut.Value = "Actif"), Blocs, BlocsDe(gNav.Pole, Nom))})` (une fois, plus par tuile). `sit_galSites.Items = Filter(locSites, !IsEmpty(Blocs))` (X 88, W 946, 3 par rangée) ; colonne de droite `sit_galSansBloc.Items = Filter(locSites, IsEmpty(Blocs))` (X 1050, W 300, TemplateSize 44, nom court + ville, non cliquable), titre `"Sans bloc encodé : " & CountRows(sit_galSansBloc.AllItems) & " sites"` ; si aucun site n'a de bloc : `"Aucun site de ce pôle n'a de bloc dans les Business Units : pas de coupe."`.
- Code de site partagé (CHA deux fois au pôle 2 ; les Business Units ne distinguent que le code) : `sit_lblPartage.Text = If(CountIf(locSites, Nom = ThisItem.Nom) > 1, "Code " & ThisItem.Nom & " partagé par deux sites : mêmes blocs affichés", "")`, en `gPal.Alerte`, dans la tuile.

## A7. Recherche : « A +1 », « A/01/12 », « 12 »
```
TCible := Type({Ok: Boolean, Bloc: Text, Etage: Text, Local: Text, Msg: Text});
Refus(m: Text): TCible = {Ok: false, Bloc: "", Etage: "", Local: "", Msg: m};
CleLocal(n: TNav): Text = n.Site & "/" & n.Bloc & "/" & n.Etage & "/" & n.Local;
EtageSaisi(e: Text): Text = With({t: Upper(Substitute(e, " ", ""))},
  If(IsBlank(t), "", t = "RDC" || t = "REZ", "N00",
     IsMatch(t, "^(S-?|-)[1-9]$"), "S-" & Right(t, 1),
     IsMatch(t, "^\+?[0-9]{1,2}B?$"), "N" & Text(Value(Substitute(Substitute(t, "+", ""), "B", "")), "00") & If(EndsWith(t, "B"), "b", ""),
     IsMatch(t, "^N[0-9]{2}B?$"), "N" & Mid(t, 2, 2) & If(EndsWith(t, "B"), "b", ""), "?"));
NumLocal(l: Text): Text = With({p: Split(l, ".")}, Text(Value(First(p).Value), "000") & If(CountRows(p) > 1, "." & Last(p).Value, ""));
Cible(s: Text, nav: TNav): TCible = With({t: Trim(s)},
  If(IsBlank(nav.Site), Refus("Choisissez d'abord un site, ou tapez le code complet : CHJ/A/N01/012."),
     IsMatch(t, "[0-9]{1,4}(\.[0-9]{1,2})?"),
       If(IsBlank(nav.Etage), Refus("Ouvrez d'abord un étage, ou tapez par exemple A +1 12."),
          {Ok: true, Bloc: nav.Bloc, Etage: nav.Etage, Local: NumLocal(t), Msg: ""}),
     With({m: Match(t, "(?<b>[A-Za-z]{1,4})?\s*/?\s*(?<e>[+-]\s*[0-9]{1,2}[bB]?|[sS]\s*-?\s*[0-9]|[nN][0-9]{2}[bB]?|[0-9]{1,2}[bB]?|rdc|rez)?(\s*[/ ]\s*(?<l>[0-9]{1,4}(\.[0-9]{1,2})?))?",
                    MatchOptions.Complete & MatchOptions.IgnoreCase)},
       With({bl: LookUp(BlocsDe(nav.Pole, nav.Site), Upper(Bloc) = Upper(Coalesce(m.b, nav.Bloc))), e: EtageSaisi(m.e)},
         If(IsBlank(m), Refus("Saisie non comprise. Exemples : A +1, A -1, A/01/12, 12, CHJ/A/N00/013."),
            IsBlank(bl), Refus("Bloc " & Coalesce(m.b, "?") & " inconnu sur ce site."),
            e = "?" || (!IsBlank(e) && (RangEtage(e) < bl.RangMin || RangEtage(e) > bl.RangMax + 0.5)),
              Refus("Le bloc " & bl.Bloc & " va de " & CodeEtage(bl.RangMin) & " à " & CodeEtage(bl.RangMax) & "."),
            {Ok: true, Bloc: bl.Bloc, Etage: Coalesce(e, If(bl.RangMin <= 0 && bl.RangMax >= 0, "N00", CodeEtage(bl.RangMax))),
             Local: If(IsBlank(m.l), "", NumLocal(m.l)), Msg: ""})))));
```
Règles lisibles par l'utilisateur : nombre seul = local de l'étage ouvert ; après un bloc, le premier nombre est l'étage (+1, 1, 01 = N01 ; -1, S1, S-1 = S-1 ; 0, RDC = N00) ; le second, le local. « S-1 » seul vise le bloc S (il existe à Jolimont) : l'indice affiche l'interprétation avant Entrée.
- `P_lblIndice` (sous le champ, X 926, Y 56, 300 × 32, `gPal.Surface`, bord `gPal.TraitFort`, `Visible = !IsBlank(P_txtAller.Text)`, `Live = Live.Polite`) : `With({c: Cible(P_txtAller.Text, gNav)}, If(c.Ok, "Entrée : Bloc " & c.Bloc & " · " & c.Etage & If(IsBlank(c.Local), "", " · local " & c.Local), c.Msg))`.
- `P_txtAller.OnChange` : le chemin « code complet » actuel reste en premier (`CountRows(Split(…, "/")) >= 3` et premier segment = code de site) ; sinon `With({c: Cible(Self.Text, gNav)}, If(c.Ok, Set(gNav, Patch(gNav, {Bloc: c.Bloc, Etage: c.Etage, Local: c.Local})); Reset(P_txtAller); If(gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None), IsBlank(c.Local), Navigate(Scr_Etage, ScreenTransition.None), Navigate(Scr_Local, ScreenTransition.None)), Set(gMsg, c.Msg)))`. Le métier n'est plus forcé à « locaux ». Sur `Scr_Etage` et `Scr_Local`, la navigation vers l'écran ouvert est remplacée par `Select(P_btnVoir)`.
- `HintText` : `"Aller à : A +1, A/01/12, CHJ/A/N00/013"`.

## A8. Fiche complète (Scr_Local), influences, plan PRISME
- Local courant, **dérivé et jamais stocké** : `LookUp(colLocaux, Title = CleLocal(gNav))` (écrit `LOCAL` ci-dessous ; recalculé après toute écriture dans le cache).
- `loc_galChamps.Items = Filter(<CHAMPS>, Onglet = locOnglet)` ; `<CHAMPS>` est une `Table(...)` générée depuis une seule liste Python, par exemple `{Onglet: "Identité", c: "Existe", v: LOCAL.'Existe?'}`, `{Onglet: "Surfaces et usage", c: "Surface", v: If(IsBlank(LOCAL.Surface), "", Text(LOCAL.Surface, "0.##") & " m²")}`, `{Onglet: "Sécurité", c: "Amiante", v: LOCAL.Amiante.Value}`, `{Onglet: "Technique", c: "Extraction", v: If(LOCAL.Extraction, "Oui", "Non") & If(IsBlank(LOCAL.Nom_GE), "", " · " & LOCAL.Nom_GE)}`, `{Onglet: "Projet", c: "Projet", v: LOCAL.Project_Info.Value}`. Valeur vide : `"à compléter"` en `gPal.Encre2`, italique. Onglet : `o & " · " & CountIf(<CHAMPS>, Onglet = o && !IsBlank(v)) & "/" & CountIf(<CHAMPS>, Onglet = o)`.
- QR : `loc_imgQR.Image = LOCAL.QR_Code.Large` (colonne image ; sous-champ à confirmer dans le volet Données).
- Influences, chargées à la première ouverture de l'onglet : `If(!gInflLu, IfError(Concurrent(ClearCollect(colInfl, 'HEL-ISE_Influences_Externes'), ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE')); Set(gInflLu, true), Set(gMsg, "Influences externes non chargées : " & FirstError.Message)))`. `loc_galInfl.Items` (WrapCount 3, TemplateSize 56) :
  `Sort(ForAll(Filter(colInfl, Local.Id = LOCAL.ID) As i, With({r: LookUp(colRefInfl, ID = i.InfluenceSelectionnee.Id)}, {Code: r.CodeComplet, Famille: r.'LibelléFamille', Valeur: r.'LibelléCourt', Normal: r.EstValeurNormale.Value = "Oui", Ordre: r.OrdreAffichage})), Ordre)`. Marque gauche 3 px : `If(ThisItem.Normal, gPal.Trait, gPal.Chaud)`. Vide : « Aucune influence externe encodée pour ce local. »
- Plan : `Scr_Etage.OnVisible` ajoute `If(!gPrismeLu, IfError(ClearCollect(colPrisme, Filter(PRISME, 'Est le dernier'.Value = "Oui")); Set(gPrismeLu, true), Set(gMsg, "PRISME non lu : " & FirstError.Message)))`. Plan de l'étage (dans `P_btnVoir`) : `Set(gPlan, With({x: Filter(colPrisme, BU.Value = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage)}, With({a: First(Sort(Filter(x, Disc_Type.Value = "ARC-PAR"), 'Date de l''indice', SortOrder.Descending))}, If(IsBlank(a), First(Sort(Filter(x, Disc_Type.Value = "ARC-SER"), 'Date de l''indice', SortOrder.Descending)), a))))`. Vignette `gPlan.Thumbnail.Large` (160 × 104), libellé `"Plan d'architecture · indice " & gPlan.Indice & " · " & Text(gPlan.'Date de l''indice', "dd/mm/yyyy")`, ouverture `Launch(gPlan.'Link to item')`. Vide : « Pas de plan d'architecture « dernier indice » dans PRISME pour cet étage. »

## A9. Modifier les informations (onglet par onglet) et journal
- Droits : `loc_btnModifier.DisplayMode = If(DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission), DisplayMode.Edit, DisplayMode.Disabled)` ; info-bulle « Droit de modification sur HEL-ISE requis ».
- Ouverture : `ClearCollect(colEdit, Filter(Table({Onglet: "Surfaces et usage", Lib: "Surface (m²)", Type: "nombre", Secu: false, Options: "", Avant: If(IsBlank(LOCAL.Surface), "", Text(LOCAL.Surface, "0.##"))}, {Onglet: "Sécurité", Lib: "Amiante", Type: "choix", Secu: true, Options: Concat(Choices([@'HEL-ISE'].Amiante), Value, ";"), Avant: LOCAL.Amiante.Value}, {Onglet: "Technique", Lib: "Extraction", Type: "ouinon", Secu: false, Options: "", Avant: If(LOCAL.Extraction, "Oui", "Non")}, …), Onglet = locOnglet)); UpdateContext({locMode: "edition"})`.
- `loc_galEdit` : `loc_txtVal` (Visible `Type in ["texte", "nombre"]`, Default `ThisItem.Avant`), `loc_ddVal` (Visible `Type = "choix"`, Items `Split(ThisItem.Options, ";")`, Default `ThisItem.Avant`, AllowEmptySelection true), `loc_tglVal` (Visible `Type = "ouinon"`, Default `ThisItem.Avant = "Oui"`).
- Relire : `ClearCollect(colDiff, Filter(ForAll(loc_galEdit.AllItems, {Lib: Lib, Secu: Secu, Avant: Avant, Apres: Switch(Type, "choix", loc_ddVal.Selected.Value, "ouinon", If(loc_tglVal.Value, "Oui", "Non"), "nombre", If(IsBlank(Trim(loc_txtVal.Text)), "", IfError(Text(Value(Substitute(loc_txtVal.Text, ",", "."), "en-US"), "0.##"), "#erreur")), Trim(loc_txtVal.Text))}), Avant <> Apres))` ; bloque si `"#erreur"` ; panneau Avant → Après ; motif `loc_ddMotif` (Correction d'une erreur, Relevé sur place, Mise à jour d'après plan, Fin de travaux ; défaut le premier) ; `loc_txtPrecision` obligatoire si `CountIf(colDiff, Secu) > 0`.
- Écrire (bouton « Écrire n changements dans HEL-ISE », désactivé pendant l'écriture) :
```
UpdateContext({locEcrit: true}); Set(gErr, "");
With({frais: LookUp('HEL-ISE', ID = LOCAL.ID), lot: Text(GUID())},
  If(frais.Modified <> LOCAL.Modified,
     Set(gMsg, "Modifié par " & frais.'Modified By'.DisplayName & " à " & Text(frais.Modified, "hh:mm") & " pendant votre saisie : rechargez le local, puis recommencez."),
     With({r: IfError(Patch('HEL-ISE', frais, {
              Surface: With({d: LookUp(colDiff, Lib = "Surface (m²)")}, If(IsBlank(d), frais.Surface, IsBlank(d.Apres), Blank(), Value(Substitute(d.Apres, ",", "."), "en-US"))),
              Amiante: With({d: LookUp(colDiff, Lib = "Amiante")}, If(IsBlank(d), frais.Amiante, {Value: d.Apres})),
              Extraction: With({d: LookUp(colDiff, Lib = "Extraction")}, If(IsBlank(d), frais.Extraction, d.Apres = "Oui"))
              /* … une ligne par champ modifiable, générée */ }), Set(gErr, FirstError.Message); Blank())},
       If(IsBlank(r), Set(gMsg, "HEL-ISE n'a pas été modifié : " & gErr),
          Patch(colLocaux, LookUp(colLocaux, ID = r.ID), r); UpdateContext({locMode: "lecture"});
          IfError(Collect('MIHA - Journal des locaux', ForAll(colDiff, {Title: r.Title, LocalID: r.ID, Champ: Lib, Avant: Avant, Apres: Apres,
                    Motif: loc_ddMotif.Selected.Value & If(IsBlank(loc_txtPrecision.Text), "", " : " & loc_txtPrecision.Text),
                    Categorie: {Value: If(CountIf(colDiff, Secu) > 0, "Sécurité", "Correction")}, Demande: "", Lot: lot})),
                  ClearCollect(colJournalEnAttente, colDiff); Set(gMsg, "Local modifié, journal non écrit (" & FirstError.Message & ") : « Réécrire le journal »."),
                  Set(gMsg, CountRows(colDiff) & " changement(s) écrit(s) dans HEL-ISE et au journal."))))));
UpdateContext({locEcrit: false})
```
Non modifiables ici : Title, Pôle, Site, Bloc, Etage, Numéro, Code, BU, Item_ID (clé du local : extincteurs, influences et PRISME s'y rattachent), Code_Site, Project_Info ; Nom local et Service passent par A10.
- « Réécrire le journal » (`Visible = !IsEmpty(colJournalEnAttente)`) : `IfError(Collect('MIHA - Journal des locaux', ForAll(colJournalEnAttente, {Title: LOCAL.Title, LocalID: LOCAL.ID, Champ: Lib, Avant: Avant, Apres: Apres, Motif: "Journal réécrit : " & loc_ddMotif.Selected.Value, Categorie: {Value: If(Secu, "Sécurité", "Correction")}, Demande: "", Lot: "reprise"})); Clear(colJournalEnAttente); Set(gMsg, "Journal écrit."), Set(gMsg, "Journal toujours non écrit : " & FirstError.Message))`.
- Onglet Historique : `Sort(Filter('MIHA - Journal des locaux', LocalID = LOCAL.ID), Created, SortOrder.Descending)` (délégué : `=` sur nombre indexé), plus les demandes de V2 : `Filter('Heloise - Room Change Request Details', Room_Number = LOCAL.Title)`. Ligne : `Text(ThisItem.Created, "dd/mm/yyyy hh:mm") & " · " & ThisItem.'Created By'.DisplayName` puis `ThisItem.Champ & " : " & Coalesce(ThisItem.Avant, "vide") & " → " & Coalesce(ThisItem.Apres, "vide") & " · " & ThisItem.Motif`.

## A10. Changer l'utilisation (circuit Heloise, écran Scr_Utilisation)
Entrée : un local (`Scr_Local`) ou plusieurs cochés (`Scr_Etage`, mode sélection, `colSel`). `colUtil` = lignes {ID, Code, NomAvant, ServAvant, NomApres, ServApres} ; service choisi dans une liste déroulante des services déjà présents dans les étages lus du site (`Sort(Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & "/")), Service), Value)`) ou saisi après le choix « Autre service ». Raison obligatoire ; dossier dans la Liste des projets (colonne `Nom`, « BIM-000029 », comme V2).
```
UpdateContext({locEcrit: true}); Clear(colRes); Set(gErr, "");
With({dem: IfError(Patch('Heloise - Room Change Request', Defaults('Heloise - Room Change Request'),
        {Item_ID: "en cours", 'Date': Text(Today(), "dd/mm/yyyy"), Emetteur: User().Email, Raison: uti_txtRaison.Text,
         'Numéro de raison': uti_cbDossier.Selected.Nom, Site: gNav.Site}), Set(gErr, FirstError.Message); Blank())},
  If(IsBlank(dem), Set(gMsg, "Demande non créée : " & gErr & ". Aucun local modifié."),
     With({num: "M" & Text(dem.ID, "0000"), lot: Text(GUID())},
       Patch('Heloise - Room Change Request', dem, {Item_ID: num});
       ForAll(Filter(colUtil, NomApres <> NomAvant || ServApres <> ServAvant) As u,
         With({r: IfError(Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres}), Blank())},
           If(IsBlank(r), Collect(colRes, {Code: u.Code, Ok: false, Note: "HEL-ISE non modifié"}),
              Patch(colLocaux, LookUp(colLocaux, ID = r.ID), r);
              Collect(colRes, {Code: u.Code, Ok: true, Note: ""});
              IfError(Collect('Heloise - Room Change Request Details', {Id: num & "-" & u.Code, ID_Request: num, Room_Number: u.Code, Room_Name: u.NomAvant,
                        Service_Name: u.ServAvant, Room_Projete: u.NomApres, 'Service_Projeté': u.ServApres, Site: gNav.Site});
                      Collect('MIHA - Journal des locaux', Filter(Table(
                        {Title: u.Code, LocalID: u.ID, Champ: "Nom local", Avant: u.NomAvant, Apres: u.NomApres, Motif: uti_txtRaison.Text, Categorie: {Value: "Utilisation"}, Demande: num, Lot: lot},
                        {Title: u.Code, LocalID: u.ID, Champ: "Service", Avant: u.ServAvant, Apres: u.ServApres, Motif: uti_txtRaison.Text, Categorie: {Value: "Utilisation"}, Demande: num, Lot: lot}), Avant <> Apres)),
                      Patch(colRes, LookUp(colRes, Code = u.Code), {Note: "trace incomplète : " & FirstError.Message})))));
       Set(gMsg, "Demande " & num & " : " & CountIf(colRes, Ok) & " local(aux) modifié(s) sur " & CountRows(colRes) & ".")));
UpdateContext({locEcrit: false})
```
Noms de colonnes : noms affichés relevés le 8 décembre (`Item_ID` = Title de la demande, `Id` = Title du détail), à confirmer dans le volet Données au premier collage. Le numéro vient de l'ID (plus de `CountRows(…) + 1`) et porte le préfixe M : aucun doublon possible avec la numérotation de V2 (0002 à 0024). Le mail récapitulatif (`Office365Outlook.SendEmailV2`) dit « changement appliqué », jamais « en attente d'approbation ».

## A11. Services de l'étage (Scr_Etage, panneau de droite)
```
eta_galServices.Items =
With({f: Filter(colLocaux, StartsWith(Title, gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"))},
  With({tot: Sum(f, Surface)},
    SortByColumns(ForAll(Distinct(f, Coalesce(Service, "(sans service)")) As s,
      With({m: Filter(f, Coalesce(Service, "(sans service)") = s.Value)},
        {Service: s.Value, N: CountRows(m), M2: Sum(m, Surface), SansM2: CountIf(m, IsBlank(Surface)), Part: Sum(m, Surface) / Max(tot, 1)})),
      "M2", SortOrder.Descending)))
```
`Distinct` plutôt que `GroupBy`, comme `BlocsDe` (motif déjà éprouvé). Ligne : service, `N & " locaux"`, `Text(M2, "# ##0") & " m²"`, barre `Width = 120 * ThisItem.Part` en `gPal.Accent`, et `If(ThisItem.SansM2 > 0, ThisItem.SansM2 & " sans surface", "")`. En-tête : `CountRows(Self.AllItems) & " services · " & Text(Sum(f, Surface), "# ##0") & " m² renseignés"`. Clic : `UpdateContext({locService: ThisItem.Service})` ; la liste ajoute `&& (IsBlank(locService) || Coalesce(Service, "(sans service)") = locService)`.
Tuiles de la coupe (`cou_galAcces.Items`) : `Filter(Table({k: "locaux", t: "Locaux", …, pret: true}, {k: "services", t: "Services", sub: "m² et locaux par service", pret: true}, {k: "metier", t: LookUp(MenuMetiers, Cle = gNav.Metier).Titre, sub: "en préparation", pret: false}), k <> "metier" || gNav.Metier <> "locaux")`.
