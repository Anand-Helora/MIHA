"""T13, table B : écran « Éléments » et coupe de site cliquable par case.
Lit tools/ sans l'écrire (pas de .pyc) ; écrit seulement dans rounds/T13/B/ :
  apercu/Scr_Elements.yaml, apercu/Scr_Coupe.yaml, apercu/formules_T13B.en.pfx (à coller par l'architecte),
  maquette_*.svg/.png (1 366 × 768, thème sombre).
Usage : python3 -B rounds/T13/B/t13b.py"""
import math, os, sys, subprocess, html
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t12 as T
import miha
from miha import C, lbl, img, rect, bouton, statut, W, H, FONT, METIER, POLE_NOM, SITE_NOM, fx_str
from design import ICO, PAL_SOMBRE, PAL
from fxcheck import check
from icones_t13b import DISC, sans_photo, g as gico

OUT = os.path.join(ICI, 'apercu')
os.makedirs(OUT, exist_ok=True)

# ====================================================================== 1. App.Formulas (en-US)
JETONS = {  # ajoutés à miha.EXTRA_SOMBRE / EXTRA_CLAIR
    'CaseSel': ('#E39A4B', '#FBE3C6'), 'CaseSelTexte': ('#0E1B1D', '#0F2A2F')}
VOILES = {'CaseSurvol': ((0, 0, 0, 0.18), (255, 255, 255, 0.35)), 'CaseAppui': ((0, 0, 0, 0.30), (255, 255, 255, 0.55))}

GEO = ('TGeo := Type({n: Number, H0: Number, L0: Number, P: Number, R: Number, X0: Number, T0: Number, YN: Number});\n'
       'GeoCoupe(b: TBlocs): TGeo = With({n: Max(CountRows(b), 1), H0: Max(Max(b, RangMax), 0), L0: Min(Min(b, RangMin), 0)}, '
       'With({P: Max(36, Min(120, RoundDown(860 / n, 0))), R: Max(20, Min(64, RoundDown(420 / (H0 - L0 + 1), 0)))}, '
       'With({T0: Max(14, Round((450 - (H0 - L0 + 1) * R) / 2, 0))}, '
       '{n: n, H0: H0, L0: L0, P: P, R: R, X0: Max(80, Round((986 - n * P) / 2, 0)), T0: T0, YN: T0 + (H0 - L0 + 1) * R + 16})));')

SVG24 = ('"<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke-width=\'1.5\' stroke-linecap=\'round\' stroke-linejoin=\'round\'>" & '
         '"<path d=\'" & e.d & "\' stroke=\'" & trait & "\'/><path d=\'" & e.a & "\' stroke=\'" & accent & "\'/></svg>"')
FORMULES = [
    '//=========== T13 B : éléments d\'un local (disciplines, vignettes) et coupe cliquable par case ===========',
    'ElDisc = Table(\n  ' + ',\n  '.join('{k: %s, t: %s, d: %s, a: %s}' % (fx_str(k), fx_str(t.replace(' (défaut)', '')), fx_str(d), fx_str(a))
                                         for k, t, d, a in DISC) + '\n);',
    'DiscCle(d: Text): Text = With({t: SansAccent(Trim(d))}, Switch(t, "mobilier mobile", "mobile", "mobilier fixe", "fixe", "electrique", "elec", '
    '"hydraulique", "hydro", "menuiserie", "menuis", "signalisation", "signal", "autre"));',
    'DiscNom(cle: Text): Text = Coalesce(LookUp(ElDisc, k = cle, t), "Autre");',
    'DiscSvg(cle: Text, trait: Text, accent: Text): Text = With({e0: LookUp(ElDisc, k = cle)}, With({e: If(IsBlank(e0), LookUp(ElDisc, k = "autre"), e0)}, '
    '"data:image/svg+xml;utf8," & EncodeUrl(' + SVG24 + ')));',
    'SansPhotoSvg(cle: Text, l: Number, h: Number, sombre: Boolean): Text = With({e0: LookUp(ElDisc, k = cle), c: If(sombre, "#5E7C7F", "#8DA3A6"), '
    'tr: If(sombre, "#A3B8BA", "#4A6166"), ac: If(sombre, "#E39A4B", "#B8610F")}, With({e: If(IsBlank(e0), LookUp(ElDisc, k = "autre"), e0)}, '
    '"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & l & "\' height=\'" & h & "\' viewBox=\'0 0 " & l & " " & h & "\'>" & '
    '"<rect x=\'.75\' y=\'.75\' width=\'" & Nb(l - 1.5) & "\' height=\'" & Nb(h - 1.5) & "\' rx=\'2\' fill=\'none\' stroke=\'" & c & "\' stroke-width=\'1.5\' stroke-dasharray=\'4 4\'/>" & '
    '"<g transform=\'translate(" & Nb((l - 48) / 2) & " " & Nb((h - 48) / 2) & ") scale(2)\' fill=\'none\' stroke-width=\'1.1\' stroke-linecap=\'round\' stroke-linejoin=\'round\'>" & '
    '"<path d=\'" & e.d & "\' stroke=\'" & tr & "\'/><path d=\'" & e.a & "\' stroke=\'" & ac & "\'/></g></svg>")));',
]


# ====================================================================== 2. Scr_Elements
def _n(lst):
    return sum(1 + _n(v.get('Children') or []) for it in lst for v in it.values())


# Codes des locaux qui ont des éléments (124 lignes) : lu une fois, partagé avec la fiche du local (bouton « Éléments · n »)
CODES = "If(!gElCodesLu, IfError(ClearCollect(colElCodes, ForAll('HEL-Element', {Code: 'Numéro du local GMAO'})); Set(gElCodesLu, true), Clear(colElCodes); false))"


def scr_elements():
    P = 'ele'
    LOC = 'LookUp(colLocaux, Title = gCleLocal)'
    nomf = "'{FilenameWithExtension}'"
    lien = "'{Link}'"
    voir = (
        'Set(gCleLocal, CleLocal(gNav)); Set(gPrefFich, Substitute(gCleLocal, "/", "_")); Set(gElLecture, true); Set(gT3, Now()); '
        "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); true, Clear(colElem); Set(gMsg, \"HEL-Element n'a pas pu être lu : \" & FirstError.Message)); "
        "If(!gElRefLu, IfError(ClearCollect(colGar, 'BIM-Garanties'); ClearCollect(colEnt, 'BIM-Entretien'); ClearCollect(colElSheet, 'BIM-DataSheet'); "
        "ClearCollect(colElTypes, 'HEL-Element-Type'); ClearCollect(colElFich, 'HEL-ELEMENT-FILES'); Set(gElRefLu, true), "
        'Set(gMsg, "Garanties, entretien, types ou fichiers des éléments non lus : " & FirstError.Message))); '
        + CODES + '; '
        'ClearCollect(colElAff, AddColumns(colElem, Disc, DiscCle(Discipline), SansPhoto, IsBlank(Photo), '
        "GarFin, With({gid: Garantie.Id}, LookUp(colGar, ID = gid, 'Date de fin')), "
        "Cherche, Lower(Title & \" \" & 'Type Element' & \" \" & Marque & \" \" & Fournisseur & \" \" & Référence & \" \" & 'Préfixe GMAO'))); "
        f'UpdateContext({{locEl: First(Sort(colElAff, Lower(Title))), locDisc: ""}}); Reset({P}_txtCherche); '
        f'Set(gListing, First(Filter(colElFich, StartsWith(Lower({nomf}), "listing") && EndsWith(Lower({nomf}), Lower(gPrefFich) & ".pdf")))); '
        'Set(gElLecture, false); Set(gMsEl, DateDiff(gT3, Now(), TimeUnit.Milliseconds)); Trace("MIHA mesure : éléments du local", TraceSeverity.Information, {ms: gMsEl})')
    vide = '(!gElLecture && IsEmpty(colElAff))'
    cherche = f'Lower(Trim({P}_txtCherche.Text))'
    cartes = f'Sort(Filter(colElAff, (IsBlank(locDisc) || Disc = locDisc) && (IsBlank({cherche}) || {cherche} in Cherche)), Lower(Title))'
    sel_carte = 'locEl.ID = ThisItem.ID'
    # ---------- résumé
    resume = ('=With({n: CountRows(colElAff), nf: CountIf(colElAff, SansPhoto), ng: CountIf(colElAff, !IsBlank(GarFin)), '
              'ne: CountIf(colElAff, !IsBlank(GarFin) && GarFin >= Today() && GarFin <= DateAdd(Today(), 90, TimeUnit.Days)), '
              'nx: CountIf(colElAff, !IsBlank(GarFin) && GarFin < Today()), ni: CountIf(colElAff, IsBlank(Marque) || IsBlank(Référence)), '
              "nt: CountRows(Distinct(colElAff, 'Type Element')), nd: CountRows(Distinct(colElAff, Disc))}, Table("
              '{n: Text(n), t: If(n > 1, "éléments", "élément"), s: nt & If(nt > 1, " types · ", " type · ") & nd & If(nd > 1, " disciplines", " discipline"), alerte: false}, '
              '{n: Text(nf), t: "sans photo", s: If(nf = 0, "toutes ont une photo", "à photographier"), alerte: nf > 0}, '
              '{n: Text(ne), t: If(ne > 1, "garanties à échéance", "garantie à échéance"), '
              's: If(ng = 0, "aucune garantie liée", "d\'ici 90 jours · " & ng & If(ng > 1, " liées", " liée") & If(nx > 0, " · " & nx & " échue" & If(nx > 1, "s", ""), "")), '
              'alerte: ne + nx > 0}, '
              '{n: Text(ni), t: If(ni > 1, "fiches à compléter", "fiche à compléter"), s: "marque ou référence", alerte: false}))')
    res_tpl = [
        {f'{P}_lblKpiN': lbl('=ThisItem.n', 12, 0, 50, 60, 21, '=If(ThisItem.alerte, gPal.Chaud, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblKpiT': lbl('=ThisItem.t & Char(10) & ThisItem.s', 66, 6, 142, 48, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Middle',
                             PaddingTop='=0', PaddingBottom='=0')},
    ]
    # ---------- disciplines : répartition et filtre
    disc_items = ('=Sort(Filter(ForAll(ElDisc As d, {k: d.k, t: d.t, N: If(IsBlank(d.k), CountRows(colElAff), CountIf(colElAff, Disc = d.k))}), N > 0), '
                  'If(IsBlank(k), 1000000, N), SortOrder.Descending)')
    sel_disc = 'locDisc = ThisItem.k'
    disc_tpl = [
        {f'{P}_btnDisc': bouton(0, 0, 184, 40,
                                '=UpdateContext({locDisc: ThisItem.k}); If(!IsBlank(ThisItem.k) && locEl.Disc <> ThisItem.k, '
                                'UpdateContext({locEl: First(Sort(Filter(colElAff, Disc = ThisItem.k), Lower(Title)))}))',
                                '=ThisItem.t & ", " & ThisItem.N & If(ThisItem.N > 1, " éléments", " élément") & If(' + sel_disc + ', ", filtre actif", ", filtrer")',
                                Fill=f'=If({sel_disc}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_imgDisc': img(f'=DiscSvg(ThisItem.k, If({sel_disc}, gPal.HxAccentTexte, gPal.HxEncre2), gPal.HxChaud)', 8, 7, 18, 18)},
        {f'{P}_lblDisc': lbl('=ThisItem.t', 34, 2, 108, 26, 10, f'=If({sel_disc}, gPal.AccentTexte, gPal.Encre)',
                             f'=If({sel_disc}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
        {f'{P}_lblDiscN': lbl('=ThisItem.N', 142, 2, 34, 26, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right', PaddingRight='=0')},
        {f'{P}_rectDiscPart': rect(34, 30, '142 * ThisItem.N / Max(CountRows(colElAff), 1)', 3, f'=If({sel_disc}, gPal.Chaud, gPal.Barre)')},
    ]
    # ---------- cartes
    carte_lab = ('=ThisItem.Title & ", " & Coalesce(ThisItem.\'Type Element\', "type à compléter") & ", " & DiscNom(ThisItem.Disc) & '
                 f'If(ThisItem.SansPhoto, ", sans photo", "") & If({sel_carte}, ", affiché à droite", "")')
    carte_tpl = [
        {f'{P}_btnCarte': bouton(0, 0, 152, 200, '=UpdateContext({locEl: ThisItem})', carte_lab, Fill='=gPal.Surface',
                                 BorderColor=f'=If({sel_carte}, gPal.Chaud, gPal.Trait)', BorderThickness=f'=If({sel_carte}, 2, 1)')},
        {f'{P}_imgPhoto': img('=ThisItem.Photo', 8, 8, 136, 136, ImagePosition='=ImagePosition.Fill', Fill='=gPal.Fond', Visible='=!ThisItem.SansPhoto')},
        {f'{P}_imgSans': img('=SansPhotoSvg(ThisItem.Disc, 136, 136, gSombre)', 8, 8, 136, 136, Visible='=ThisItem.SansPhoto')},
        {f'{P}_lblCode': lbl('=ThisItem.Title', 8, 150, 136, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_imgCarteDisc': img('=DiscSvg(ThisItem.Disc, gPal.HxEncre2, gPal.HxChaud)', 8, 175, 16, 16, Tooltip='=DiscNom(ThisItem.Disc)')},
        {f'{P}_lblType': lbl('=Coalesce(ThisItem.\'Type Element\', "type à compléter")', 30, 172, 114, 22, 10, '=gPal.Encre2', Wrap='=false',
                             Italic="=IsBlank(ThisItem.'Type Element')", Tooltip="=ThisItem.'Type Element'")},
    ]
    # ---------- détail : lignes (titre, ligne, doc), liens
    lignes = (
        "=With({e: locEl}, With({g: LookUp(colGar, ID = e.Garantie.Id), c: LookUp(colEnt, ID = e.C_Entretien.Id), s: LookUp(colElSheet, ID = e.Data_Sheet.Id), "
        f"y: LookUp(colElTypes, ID = e.BIM.Id), p: Lower(gPrefFich & \"_\" & e.Title)}}, With({{docs: Filter(colElFich, StartsWith(Lower({nomf}), p)), nl: If(IsBlank(gListing), 0, 1)}}, "
        'Ungroup(Filter(Table('
        '{r: Table('
        '{typ: "titre", l: "Identification", v: "", url: "", w: false}, '
        "{typ: \"ligne\", l: \"Préfixe GMAO\", v: e.'Préfixe GMAO', url: \"\", w: false}, "
        '{typ: "ligne", l: "Marque", v: e.Marque, url: "", w: false}, '
        '{typ: "ligne", l: "Fournisseur", v: e.Fournisseur, url: "", w: false}, '
        '{typ: "ligne", l: "Référence", v: e.Référence, url: "", w: false}, '
        '{typ: "titre", l: "Garantie et entretien", v: "", url: "", w: false}, '
        f"{{typ: \"ligne\", l: \"Garantie\", v: If(IsBlank(g), \"\", g.Firme & \" · fin \" & Text(g.'Date de fin', \"dd/mm/yyyy\")), url: g.{lien}, "
        "w: !IsBlank(g.'Date de fin') && g.'Date de fin' <= DateAdd(Today(), 90, TimeUnit.Days)}, "
        f"{{typ: \"ligne\", l: \"Entretien\", v: If(IsBlank(c), \"\", c.Firme & \" · n° \" & c.'numero contrat' & \" · fin \" & Text(c.Fin, \"dd/mm/yyyy\")), url: c.{lien}, "
        'w: !IsBlank(c.Fin) && c.Fin <= DateAdd(Today(), 90, TimeUnit.Days)}, '
        '{typ: "titre", l: "Documents · " & If(CountRows(docs) + nl = 0, "aucun", Text(CountRows(docs) + nl)), v: "", url: "", w: false})}, '
        f'{{r: ForAll(docs, {{typ: "doc", l: "PDF", v: {nomf}, url: {lien}, w: false}})}}, '
        f'{{r: Filter(Table({{typ: "doc", l: "Listing du local", v: gListing.{nomf}, url: gListing.{lien}, w: false}}), nl = 1)}}, '
        '{r: Table('
        '{typ: "titre", l: "BIM", v: "", url: "", w: false}, '
        '{typ: "ligne", l: "Type BIM", v: e.BIM.Value, url: "", w: false}, '
        "{typ: \"ligne\", l: \"Famille Revit\", v: Trim(y.'Revit Family' & \" \" & y.'Revit Family Type'), url: \"\", w: false}, "
        '{typ: "ligne", l: "IFC · OmniClass", v: Trim(y.IFC & If(IsBlank(y.OmniClass), "", " · " & y.OmniClass)), url: "", w: false}, '
        "{typ: \"ligne\", l: \"Fiche BIM\", v: If(IsBlank(e.'Fiche BIM'), \"\", \"Ouvrir la fiche BIM\"), url: e.'Fiche BIM', w: false}, "
        f'{{typ: "ligne", l: "Fiche technique", v: s.Title, url: s.{lien}, w: false}}, '
        '{typ: "titre", l: "Projet et position", v: "", url: "", w: false}, '
        '{typ: "ligne", l: "Projet", v: e.Projet.Value, url: "", w: false}, '
        '{typ: "ligne", l: "Coordonnées", v: If(IsBlank(e.Latitude), "", e.Latitude & " · " & e.Longitude & If(IsBlank(e.Altitude), "", " · alt. " & e.Altitude)), url: "", w: false})}'
        '), !IsEmpty(r)), r))))')
    det_tpl = [
        {f'{P}_lblDetL': lbl('=ThisItem.l', 0, 0, 'If(ThisItem.typ = "titre", 384, 124)', 26, 10, '=If(ThisItem.typ = "titre", gPal.AccentTexte, gPal.Encre2)',
                             '=If(ThisItem.typ = "titre", FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
        {f'{P}_lblDetV': lbl('=Coalesce(ThisItem.v, "à compléter")', 128, 0, 252, 26, 11,
                             '=If(!IsBlank(ThisItem.url), gPal.AccentTexte, ThisItem.w, gPal.Chaud, IsBlank(ThisItem.v), gPal.Encre2, gPal.Encre)',
                             Italic='=IsBlank(ThisItem.v)', Underline='=!IsBlank(ThisItem.url)', Wrap='=false', Tooltip='=ThisItem.v',
                             Visible='=ThisItem.typ <> "titre"', OnSelect='=If(!IsBlank(ThisItem.url), Launch(ThisItem.url))',
                             TabIndex='=If(IsBlank(ThisItem.url), -1, 0)', HoverColor='=If(IsBlank(ThisItem.url), Self.Color, gPal.Encre)')},
    ]
    # ---------- vide : locaux de l'étage qui ont des éléments
    voisins = (f'=Sort(Filter(ForAll(Distinct(Filter(colElCodes, StartsWith(Code, {T.CLE_ETAGE})), Code) As c, '
               '{Code: c.Value, N: CountIf(colElCodes, Code = c.Value)}), Code <> gCleLocal), Code)')
    num = 'Last(Split(ThisItem.Code, "/")).Value'
    vois_tpl = [
        {f'{P}_lblVoisin': lbl(f'="Local " & {num} & " · " & ThisItem.N & If(ThisItem.N > 1, " éléments", " élément")', 0, 0, 256, 32, 11, '=gPal.AccentTexte',
                               Underline='=true', Align='=Align.Center', HoverColor='=gPal.Encre', TabIndex='=0',
                               OnSelect=f'=Set(gNav, Patch(gNav, {{Local: {num}}})); ' + voir)},
    ]
    sites_el = ('With({s: Distinct(colElCodes, First(Split(Code, "/")).Value)}, If(CountRows(s) = 1, ", tous à " & '
                "NomCourt(LookUp(colSites, Nom = First(s).Value, 'nom complèt')), \"\"))")
    vide_txt = (f'=If({vide}, "HEL-Element ne lie aucun élément au local " & gCleLocal & " (colonne « Numéro du local GMAO »). " & '
                f'If(gElCodesLu, CountRows(Distinct(colElCodes, Code)) & " locaux ont des éléments" & {sites_el} & ".", '
                f'"Liste des locaux ayant des éléments non lue.") & '
                f'If(IsEmpty({P}_galVoisins.AllItems), " Aucun local de cet étage n\'en a.", " Sur cet étage :"), '
                '"Effacez la recherche ou choisissez « Toutes ».")')
    vide_vis = f'={vide} || (!gElLecture && IsEmpty({P}_galCartes.AllItems))'
    lab_btn = '"Local " & gNav.Local'
    pas_vide = f'=!{vide}'
    ch = [
        # Lieu et titre (même gabarit que la fiche du local)
        {f'{P}_btnLocal': bouton(72, 72, f'LargeurTexte({lab_btn}, 11, false) + 54', 40, '=Navigate(Scr_Local, ScreenTransition.None)',
                                 '="Revenir à la fiche du local " & gNav.Local', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgLocal': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblLocal': lbl(f'={lab_btn}', 106, 72, f'LargeurTexte({lab_btn}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTitre': lbl('="Éléments du local " & gNav.Local', f'{P}_btnLocal.X + {P}_btnLocal.Width + 20', 62, 560, 36, 21, '=gPal.Encre',
                              '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl(f"=gCleLocal & With({{n: {LOC}.'Nom local'}}, If(IsBlank(n), \"\", \" · \" & n)) & \" · lecture seule, liste HEL-Element\"",
                             f'{P}_btnLocal.X + {P}_btnLocal.Width + 20', 98, 560, 22, 11, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # Résumé
        {f'{P}_galResume': C('Gallery@2.15.0', {'Items': resume, 'X': '=72', 'Y': '=140', 'Width': '=848', 'Height': '=60', 'TemplateSize': '=212',
                                                'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Surface', 'BorderColor': '=gPal.Trait',
                                                'BorderThickness': '=1', 'Visible': pas_vide, 'AccessibleLabel': '="Résumé des éléments du local"'}, res_tpl, 'Horizontal')},
        # Disciplines (répartition + filtre)
        {f'{P}_galDisc': C('Gallery@2.15.0', {'Items': disc_items, 'X': '=72', 'Y': '=212', 'Width': '=184', 'Height': '=CountRows(Self.AllItems) * 40',
                                              'TemplateSize': '=40', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                              'BorderThickness': '=0', 'Visible': pas_vide,
                                              'AccessibleLabel': '="Disciplines : nombre d\'éléments et filtre"'}, disc_tpl, 'Vertical')},
        # Recherche et cartes
        {f'{P}_txtCherche': C('Classic/TextInput@2.3.2', {
            'X': '=268', 'Y': '=212', 'Width': '=648', 'Height': '=36', 'Default': '=""', 'HintText': '="Rechercher : code, type, marque, fournisseur, référence"',
            'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=12', 'DelayOutput': '=true', 'Visible': pas_vide,
            'AccessibleLabel': '="Rechercher parmi les éléments du local"'})},
        {f'{P}_galCartes': C('Gallery@2.15.0', {'Items': '=' + cartes, 'X': '=268', 'Y': '=256', 'Width': '=648', 'Height': '=496', 'TemplateSize': '=210',
                                                'TemplatePadding': '=0', 'WrapCount': '=4', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                                'BorderThickness': '=0', 'Visible': pas_vide,
                                                'AccessibleLabel': '="Éléments du local, par code"'}, carte_tpl, 'Vertical')},
        # Détail de l'élément choisi
        {f'{P}_rectDet': rect(934, 140, 416, 612, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible='=!IsBlank(locEl)')},
        {f'{P}_imgDetPhoto': img('=locEl.Photo.Full', 950, 156, 384, 208, Fill='=gPal.Fond', Visible='=!IsBlank(locEl) && !locEl.SansPhoto',
                                 AccessibleLabel='="Photo de " & locEl.Title')},
        {f'{P}_imgDetSans': img('=SansPhotoSvg(locEl.Disc, 384, 208, gSombre)', 950, 156, 384, 208, Visible='=!IsBlank(locEl) && locEl.SansPhoto',
                                AccessibleLabel='="Pas de photo pour " & locEl.Title')},
        {f'{P}_imgDetDisc': img('=DiscSvg(locEl.Disc, gPal.HxEncre, gPal.HxChaud)', 950, 378, 22, 22, Visible='=!IsBlank(locEl)')},
        {f'{P}_lblDetCode': lbl('=locEl.Title', 980, 372, 354, 34, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                                Visible='=!IsBlank(locEl)', Wrap='=false')},
        {f'{P}_lblDetType': lbl("=Coalesce(locEl.'Type Element', \"type à compléter\") & \" · \" & DiscNom(locEl.Disc) & If(locEl.SansPhoto, \" · pas de photo\", \"\")",
                                950, 404, 384, 22, 11, '=gPal.Encre2', Visible='=!IsBlank(locEl)', Wrap='=false')},
        {f'{P}_galDet': C('Gallery@2.15.0', {'Items': lignes, 'X': '=950', 'Y': '=432', 'Width': '=384', 'Height': '=312', 'TemplateSize': '=26',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'Visible': '=!IsBlank(locEl)', 'AccessibleLabel': '="Informations de l\'élément " & locEl.Title'}, det_tpl, 'Vertical')},
        # Vide (local sans élément) ou filtre sans résultat
        {f'{P}_imgVide': img('=SansPhotoSvg("autre", 96, 96, gSombre)', 663, 188, 96, 96, Visible=f'={vide}')},
        {f'{P}_lblVideT': lbl(f'=If(gElLecture, "Lecture des éléments…", {vide}, "Aucun élément encodé pour ce local", "Aucun élément ne correspond")',
                              f'If({vide}, 431, 268)', f'If({vide}, 300, 316)', f'If({vide}, 560, 648)', 32, 15, '=gPal.Encre', '=FontWeight.Semibold',
                              Align='=Align.Center', Visible=f'=gElLecture || {vide_vis[1:]}', Live='=Live.Polite')},
        {f'{P}_lblVideTexte': lbl(vide_txt, f'If({vide}, 431, 268)', f'If({vide}, 336, 352)', f'If({vide}, 560, 648)', 70, 11, '=gPal.Encre2',
                                  Align='=Align.Center', VerticalAlign='=VerticalAlign.Top', Visible=vide_vis)},
        {f'{P}_galVoisins': C('Gallery@2.15.0', {'Items': voisins, 'X': '=583', 'Y': '=412', 'Width': '=256', 'Height': '=Min(6, CountRows(Self.AllItems)) * 32',
                                                 'TemplateSize': '=32', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                                 'BorderThickness': '=0', 'Visible': f'={vide}',
                                                 'AccessibleLabel': '="Locaux de cet étage qui ont des éléments"'}, vois_tpl, 'Vertical')},
    ] + statut(P, 32, 128) + T.entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                          (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
                                          (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
                                          ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
                                          ('"Local " & gNav.Local', '=Navigate(Scr_Local, ScreenTransition.None)'),
                                          ('"Éléments"', None)]) + T.rail(P, 'true', 'coupe')
    vis = T.ecran_vis('Set(gRail, false)', voir)
    return {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch}


# ====================================================================== 3. Scr_Coupe : patch de l'écran actuel
def _trouve(enfants, nom):
    for i, it in enumerate(enfants):
        if nom in it:
            return i
    raise KeyError(nom)


def coupe_tours():
    """Galerie des tours : une galerie de niveaux par tour (cases), nom du bloc sous le dernier sous-sol."""
    P, G = 'cou', 'locGeo'
    sel = '!IsBlank(gNav.Etage) && gNav.Bloc = ThisItem.Bloc && RoundDown(RangEtage(gNav.Etage), 0) = ThisItem.Rang'
    choisir = '=Set(gNav, Patch(gNav, {Bloc: ThisItem.Bloc, Etage: ThisItem.Code, Local: ""})); Set(gMsg, "")'
    taille = f'=If({G}.P >= 64 && {G}.R >= 44, 13, {G}.R >= 26, 10, 9)'
    case_tpl = [
        # dessous : la zone du clavier et du lecteur d'écran (focus visible sur 2 px autour de l'étiquette)
        {f'{P}_btnCase': C('Rectangle@2.3.0', {
            'X': '=0', 'Y': '=0', 'Width': f'={G}.P', 'Height': f'={G}.R', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'OnSelect': choisir, 'TabIndex': '=0', 'Visible': '=ThisItem.Dans',
            'AccessibleLabel': '="Bloc " & ThisItem.Bloc & ", " & ThisItem.Code & ", " & Lower(EtageHumain(ThisItem.Code)) & If(' + sel + ', ", choisi", "")'})},
        # dessus : l'étiquette porte le dessin (code, sélection, survol) et reçoit le clic de la souris
        {f'{P}_lblCase': lbl('=ThisItem.Code', 2, 2, f'{G}.P - 4', f'{G}.R - 4', taille[1:],
                             f'=If({sel}, gPal.CaseSelTexte, gNav.Bloc = ThisItem.Bloc, gPal.SurAccent, gPal.Encre)',
                             f'=If({sel}, FontWeight.Bold, FontWeight.Semibold)',
                             Align='=Align.Center', VerticalAlign='=VerticalAlign.Middle', Wrap='=false',
                             PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0',
                             Fill=f'=If({sel}, gPal.CaseSel, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.Chaud, gPal.Transparent)', BorderThickness='=2',
                             HoverFill=f'=If({sel}, gPal.CaseSel, gPal.CaseSurvol)', PressedFill='=gPal.CaseAppui',
                             HoverBorderColor=f'=If({sel}, gPal.Chaud, gNav.Bloc = ThisItem.Bloc, gPal.SurAccent, gPal.Encre)',
                             HoverColor=f'=If({sel}, gPal.CaseSelTexte, gNav.Bloc = ThisItem.Bloc, gPal.SurAccent, gPal.Encre)',
                             Visible=f'=ThisItem.Dans && {G}.P >= 30 && {G}.R >= 16', OnSelect=choisir, TabIndex='=-1',
                             Tooltip='="Bloc " & ThisItem.Bloc & " · " & ThisItem.Code & " · " & EtageHumain(ThisItem.Code)')},
    ]
    niv = {f'{P}_galNiv': C('Gallery@2.15.0', {
        'Items': f'=With({{t: ThisItem}}, ForAll(Sequence({G}.H0 - {G}.L0 + 1), With({{rg: {G}.H0 - Value + 1}}, {{Bloc: t.Bloc, Rang: rg, Code: CodeEtage(rg), Dans: rg >= t.a && rg <= t.z}})))',
        'X': '=0', 'Y': f'={G}.T0', 'Width': f'={G}.P', 'Height': f'=({G}.H0 - {G}.L0 + 1) * {G}.R', 'TemplateSize': f'={G}.R',
        'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
        'AccessibleLabel': '="Bloc " & ThisItem.Bloc & ", " & (ThisItem.z - ThisItem.a + 1) & " niveaux, de " & CodeEtage(ThisItem.z) & " à " & CodeEtage(ThisItem.a)'},
        case_tpl, 'Vertical')}
    sb = 'gNav.Bloc = ThisItem.Bloc'
    nom = {f'{P}_lblNom': lbl('=ThisItem.Bloc', 0, f'{G}.YN', f'{G}.P', 20, f'If(LargeurTexte(ThisItem.Bloc, 10, true) <= {G}.P - 6, 10, 9)',
                              f'=If({sb}, gPal.Encre, gPal.Encre2)', f'=If({sb}, FontWeight.Bold, FontWeight.Semibold)',
                              Fill=f'=If({sb}, gPal.Actif, gPal.Transparent)', Align='=Align.Center', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                              PaddingRight='=0', Tooltip='="Bloc " & ThisItem.Bloc & " · de " & CodeEtage(ThisItem.a) & " à " & CodeEtage(ThisItem.z)')}
    items = ('=ForAll(Sequence(CountRows(gBlocs)), With({r: Index(gBlocs, Value)}, '
             f'{{Bloc: r.Bloc, a: r.RangMin, z: r.RangMax, yT: {G}.T0 + ({G}.H0 - r.RangMax) * {G}.R}}))')
    return {f'{P}_galTours': C('Gallery@2.15.0', {
        'Items': items, 'X': f'=56 + {G}.X0', 'Y': '=178', 'Width': f'=Max(1, CountRows(gBlocs)) * {G}.P', 'Height': f'={G}.YN + 22',
        'TemplateSize': f'={G}.P', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
        'Visible': '=!(CountRows(gBlocs) = 0)', 'AccessibleLabel': '="Blocs de " & ' + SITE_NOM + ' & ", par ordre alphabétique, puis leurs niveaux"'},
        [niv, nom], 'Horizontal')}


def scr_coupe_b():
    capt = {}
    orig = T.emit_screen
    T.emit_screen = lambda nom, ecran: capt.setdefault('e', ecran)
    try:
        T.scr_coupe()
    finally:
        T.emit_screen = orig
    e = capt['e']
    ch = e['Children']
    avant = _n(ch)
    for nom in ('cou_lblN00', 'cou_lblLegende', 'cou_rectAsideBord'):
        ch.pop(_trouve(ch, nom))
    ch[_trouve(ch, 'cou_galTours')] = coupe_tours()
    p = ch[_trouve(ch, 'cou_imgCoupe')]['cou_imgCoupe']['Properties']
    p['Image'] = '=CoupeSvg(gBlocs, locGeo, gNav.Bloc, "", gSombre)'  # l'étage n'est plus dessiné : pas de nouveau SVG à chaque case
    p = ch[_trouve(ch, 'cou_lblAucun')]['cou_lblAucun']['Properties']
    p['Text'] = ('=If(CountRows(gBlocs) = 0, "Aucun bloc encodé pour ce site dans les Business Units : pas de coupe. Sa carte d\'identité est ouverte.", '
                 '"Cliquez une case : son bloc et son étage s\'ouvrent à droite. Coupe sans échelle, blocs par ordre alphabétique.")')
    p['Color'] = '=gPal.Encre2'
    p.pop('Visible', None)
    p = ch[_trouve(ch, 'cou_lblSous')]['cou_lblSous']['Properties']
    p['Text'] = '=With({v: Trim(LookUp(colSites, ID = gNav.SiteId, ville))}, If(IsBlank(v), "", v & " · ")) & gNav.Site & " · " & EtenduTexte(gBlocs)'
    p = ch[_trouve(ch, 'cou_rectAside')]['cou_rectAside']['Properties']
    p.update({'Width': '=325', 'Height': f'={H - 55}', 'BorderColor': '=gPal.Trait', 'BorderThickness': '=1'})
    p = ch[_trouve(ch, 'cou_lblHumain')]['cou_lblHumain']['Properties']
    p['Text'] = ('=EtageHumain(gNav.Etage) & With({r: LookUp(gBlocs, Bloc = gNav.Bloc)}, If(IsBlank(r), "", " · bloc de " & CodeEtage(r.RangMin) & " à " & '
                 'CodeEtage(r.RangMax)))')
    return e, avant, _n(ch)


# ====================================================================== 4. contrôles
def verifie(enfants, chemin=''):
    err = []
    for it in enfants:
        for nom, c in it.items():
            for k, v in c['Properties'].items():
                if isinstance(v, str) and v.startswith('='):
                    r = check(v[1:])
                    if r != 'ok':
                        err.append(f'{nom}.{k}: {r}')
            err += verifie(c.get('Children') or [])
    return err


def lum(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def mix(fond, rgba):
    r, g, b, a = rgba
    f = fond.lstrip('#')
    v = [int(f[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(round(x * (1 - a) + y * a) for x, y in zip(v, (r, g, b)))


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def contrastes():
    lignes = []
    for th, i, lf, sf in [('sombre', 0, '#4D6C6E', '#5FD0CA'), ('clair', 1, '#B7C7C9', '#009E99')]:
        P = PAL_SOMBRE if i == 0 else PAL
        enc, sur = P['Encre'], ('#0E1B1D' if i == 0 else '#0F2A2F')
        sv = VOILES['CaseSurvol'][i]
        lignes += [
            (th, 'code sur tour', enc, lf), (th, 'code sur tour, survol', enc, mix(lf, sv)),
            (th, 'code sur bloc choisi', sur, sf), (th, 'code sur bloc choisi, survol', sur, mix(sf, sv)),
            (th, 'case choisie', JETONS['CaseSelTexte'][i], JETONS['CaseSel'][i]),
            (th, 'contour de survol sur tour', enc, lf), (th, 'contour de survol sur bloc choisi', sur, sf),
            (th, 'nom de bloc', P['Encre2'], P['Fond']), (th, 'nom du bloc choisi', P['Encre'], miha.EXTRA_SOMBRE['Actif'] if i == 0 else miha.EXTRA_CLAIR['Actif']),
        ]
    return [(t, n, a, b, ratio(a, b)) for t, n, a, b in lignes]


# ====================================================================== 5. maquettes (SVG 1 366 × 768, thème sombre)
S = {**PAL_SOMBRE, **miha.EXTRA_SOMBRE, **{k: v[0] for k, v in JETONS.items()}, 'Barre': '#2C8A85', 'SurAccent': '#0E1B1D'}
FF = "font-family='Segoe UI, Open Sans, sans-serif'"
esc = lambda s: html.escape(str(s), quote=False)


def largeur(t, taille, gras=False):
    w = 0
    for c in t:
        w += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * w)


def tx(x, y, w, h, s, size, col, weight=400, align='left', valign='middle', italic=False, under=False, lh=1.3, coupe=False):
    px = size * 4 / 3
    if coupe:
        s = str(s)
        while len(s) > 3 and largeur(s, size * 1.06, weight >= 600) > w - 4:
            s = s[:-2] + '…'
    lines = str(s).split('\n')
    n = len(lines)
    if valign == 'middle':
        b0 = y + h / 2 - (n - 1) * px * lh / 2 + px * 0.36
    else:
        b0 = y + px * 0.95
    ax, an = (x, 'start') if align == 'left' else ((x + w / 2, 'middle') if align == 'center' else (x + w - 2, 'end'))
    st = (" font-style='italic'" if italic else '') + (" text-decoration='underline'" if under else '')
    return ''.join(f"<text x='{ax:.1f}' y='{b0 + i * px * lh:.1f}' font-size='{px:.2f}' font-weight='{weight}' fill='{col}' text-anchor='{an}' {FF}{st}>{esc(l)}</text>"
                   for i, l in enumerate(lines))


def rc(x, y, w, h, fill='none', stroke=None, sw=1, dash=None, op=None):
    s = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{fill}'"
    if stroke:
        o = sw / 2
        s = f"<rect x='{x + o}' y='{y + o}' width='{w - sw}' height='{h - sw}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'"
        if dash:
            s += f" stroke-dasharray='{dash}'"
    if op is not None:
        s += f" fill-opacity='{op}'"
    return s + '/>'


def ico(d, x, y, taille, col, accent=None, a=None):
    s = taille / 24
    out = f"<g transform='translate({x} {y}) scale({s})' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='{d}' stroke='{col}'/>"
    if a:
        out += f"<path d='{a}' stroke='{accent}'/>"
    return out + '</g>'


EMB = {k: (d, a) for k, t, d, a in T.EMBLEMES}


def chrome(fil, metier='locaux'):
    """En-tête, fil d'Ariane coté, recherche, thème, rail de 56 px (comme le générateur)."""
    s = [rc(0, 0, W, H, S['Fond']), rc(0, 0, W, 56, S['Marque'])]
    s.append("<g transform='translate(20 16) scale(0.882)'><path d='M2 14h22M13 3v22M30 3v22' stroke='#E4EEEE' stroke-width='3' fill='none' stroke-linecap='round'/></g>")
    s.append(tx(58, 0, 66, 56, 'MIHA', 15, '#FFFFFF', 600))
    s.append(rc(132, 16, 1, 24, 'rgba(255,255,255,0.25)'))
    d, a = EMB[metier]
    s.append(ico(d, 146, 14, 28, '#FFFFFF', '#E39A4B', a))
    x = 184
    for i, t in enumerate(fil):
        last = i == len(fil) - 1
        if i:
            s.append("<g transform='translate(%d 23)'><path d='M1 5h20M1 1v8M21 1v8' stroke='#E39A4B' stroke-width='1.2'/></g>" % (x + 2))
            x += 32
        w = min(280, largeur(t, 11, last) + 8)
        s.append(tx(x, 0, w, 56, t, 11, '#FFFFFF' if last else S['SurMarque'], 600 if last else 400))
        x += w
    xs = 918
    s.append(rc(xs, 10, 300, 36, S['Champ']))
    s.append(ico(ICO['recherche'], xs + 10, 19, 18, S['Discret']))
    s.append(tx(xs + 36, 10, 260, 36, 'Aller à : A +1, CHN reva, CHJ/A/N00/013', 11, '#6E8487'))
    s.append(rc(1230, 8, 128, 40, 'none', 'rgba(255,255,255,0.35)', 1))
    s.append(ico(ICO['soleil'], 1242, 19, 18, '#FFFFFF'))
    s.append(tx(1268, 8, 86, 40, 'Thème clair', 11, '#FFFFFF'))
    # rail
    s += [rc(0, 56, 56, H - 56, S['Surface']), rc(55, 56, 1, H - 56, S['Trait']), ico('M4 7h16M4 12h16M4 17h16', 17, 77, 22, S['Encre2']),
          rc(14, 116, 28, 1, S['Trait'])]
    y = 120
    for k, ic in [('locaux', None), ('incendie', None), ('entretien', None), ('maintenance', None), ('environnement', None), ('documents', 'bim'), ('elements', 'elements')]:
        if k == 'documents':
            s.append(rc(12, y, 32, 1, S['Trait']))
        act = k == metier
        if act:
            s += [rc(0, y, 56, 48, S['Actif']), rc(0, y, 3, 48, S['AccentTexte'])]
        c = S['AccentTexte'] if act else S['Encre2']
        if ic:
            s.append(ico(ICO[ic], 17, y + 13, 22, c))
        else:
            d, a = EMB[k]
            s.append(ico(d, 17, y + 13, 22, c, S['Chaud'], a))
        y += 48
    return s


# ---------------------------------------------------------------- coupe (port de CoupeSvg, sombre)
def geo(blocs):
    n = max(len(blocs), 1)
    H0 = max(max(z for _, a, z in blocs), 0)
    L0 = min(min(a for _, a, z in blocs), 0)
    P = max(36, min(120, 860 // n))
    rows = H0 - L0 + 1
    R = max(20, min(64, 420 // rows))
    T0 = max(14, math.floor((450 - rows * R) / 2 + 0.5))
    X0 = max(80, math.floor((986 - n * P) / 2 + 0.5))
    return dict(n=n, H0=H0, L0=L0, P=P, R=R, X0=X0, T0=T0, YN=T0 + rows * R + 16)


COUL_COUPE = {True: ('#22373A', '#15272A', '#0A1517', '#2A4446', '#2C8A85', '#748F91', '#45B1AB', '#4D6C6E', '#5FD0CA', '#3E5B5C', '#3FA9A3', '#A3B8BA'),
              False: ('#D3DEDF', '#E3EAEB', '#C9D6D7', '#6E8A8D', '#007A75', '#9FB4B6', '#2BB5AF', '#B7C7C9', '#009E99', '#8DA3A6', '#007A75', '#4A6166')}


def coupe_svg(blocs, g, sel, sombre=True, ox=56, oy=178):
    """Même tracé que CoupeSvg (T12), décalé en (ox, oy) ; l'étage n'y est plus dessiné."""
    k1, k2, k3, lc, sc, lr, sr, lf, sf, ld, sd, cl = COUL_COUPE[sombre]
    n, H0, L0, P, R, T_, X0 = g['n'], g['H0'], g['L0'], g['P'], g['R'], g['T0'], g['X0']
    SOL, BAS = T_ + (H0 + 1) * R, T_ + (H0 - L0 + 1) * R + 10
    x0, x1 = X0 - 12, X0 + n * P + 12
    t = []
    for i, (b, a, z) in enumerate(blocs):
        pa, pz = (blocs[i - 1][1], blocs[i - 1][2]) if i else (None, None)
        t.append(dict(x=X0 + i * P, S=b == sel, iT=H0 - z, iB=H0 - a, yT=T_ + (H0 - z) * R, yB=T_ + (H0 - a + 1) * R,
                      pT=T_ + (H0 - pz) * R if i else 0, pB=T_ + (H0 - pa + 1) * R if i else 0))
    s = [f"<g transform='translate({ox} {oy})'>",
         f"<path d='M{x0} {SOL}l10 -7H{x1 + 10}l-10 7Z' fill='{k1}'/>",
         f"<path d='M{x1} {SOL}l10 -7V{BAS - 7}l-10 7Z' fill='{k2}'/>",
         f"<path d='M{x0} {SOL}H{x1}V{BAS}H{x0}Z' fill='{k3}'/>"]
    for flag, c in [(False, lc), (True, sc)]:
        s.append("<path d='" + ''.join(f"M{u['x'] + P} {min(u['yB'], SOL)}V{u['yT']}l10 -7V{min(u['yB'], SOL) - 7}Z" for u in t if u['S'] == flag and u['yT'] < SOL) + f"' fill='{c}'/>")
    for flag, c in [(False, lr), (True, sr)]:
        s.append("<path d='" + ''.join(f"M{u['x']} {u['yT']}l10 -7h{P}l-10 7Z" for u in t if u['S'] == flag and u['yT'] < SOL) + f"' fill='{c}'/>")
    for flag, c in [(False, lf), (True, sf)]:
        s.append("<path d='" + ''.join(f"M{u['x']} {u['yT']}h{P}V{u['yB']}h-{P}Z" for u in t if u['S'] == flag) + f"' fill='{c}'/>")
    for flag, c in [(False, ld), (True, sd)]:
        s.append("<path d='" + ''.join(''.join(f"M{u['x'] + 3} {T_ + (u['iT'] + v) * R + 0.5}h{P - 5}" for v in range(1, min(u['iB'], H0) - u['iT'] + 1))
                                       for u in t if u['S'] == flag and min(u['iB'], H0) > u['iT']) + f"' stroke='{c}'/>")
    s.append("<path d='" + ''.join(f"M{u['x'] + 0.5} {max(u['yT'], u['pT'])}V{min(u['yB'], u['pB'])}" for u in t if u['pB'] > 0 and min(u['yB'], u['pB']) > max(u['yT'], u['pT']))
             + f"' stroke='{lc}'/>")
    s.append("<path d='" + ''.join(''.join(f"M{u['x']} {T_ + (max(u['iT'] + 1, H0 + 2) + v - 1) * R}h{P}" for v in range(1, u['iB'] - max(u['iT'] + 1, H0 + 2) + 2))
                                   for u in t if u['iB'] >= max(u['iT'] + 1, H0 + 2)) + f"' stroke='{k3}' stroke-width='2'/>")
    s.append(f"<path d='M{x0} {SOL + 1}H{x1}' stroke='{cl}' stroke-width='2'/></g>")
    return ''.join(s)


def code_etage(r):
    return f'S{r}' if r < 0 else f'N{r:02d}'


def humain(c):
    if c == 'N00':
        return 'Rez-de-chaussée'
    n = abs(int(c[1:]))
    return ('1er' if n == 1 else f'{n}e') + (' sous-sol' if c.startswith('S') else ' étage')


def maquette_coupe(titre, sous, pole, blocs, sel, etage, survol, lus):
    g = geo(blocs)
    P, R = g['P'], g['R']
    s = chrome(['Locaux', pole, titre])
    s.append(tx(88, 76, 700, 36, titre, 21, S['Encre'], 600))
    s.append(tx(88, 114, 740, 22, sous, 11, S['Encre2']))
    s.append(tx(88, 148, 760, 24, "Cliquez une case : son bloc et son étage s'ouvrent à droite. Coupe sans échelle, blocs par ordre alphabétique.", 11, S['Encre2']))
    s += [rc(840, 78, 170, 40, 'none', S['Bouton'], 1), ico(T.miha.ICO_PLUS['carte'], 854, 88, 20, S['Encre']), tx(882, 78, 124, 40, "Carte d'identité", 11, S['Encre'])]
    s.append(coupe_svg(blocs, g, sel))
    gx, gy = 56 + g['X0'], 178
    taille = 13 if (P >= 64 and R >= 44) else 10 if R >= 26 else 9
    tip = None
    for j, (b, a, z) in enumerate(blocs):
        x = gx + j * P
        for rang in range(z, a - 1, -1):
            y = gy + g['T0'] + (g['H0'] - rang) * R
            c = code_etage(rang)
            est_sel = b == sel and c == etage
            est_sur = (b, c) == survol
            if est_sel:
                s.append(rc(x + 2, y + 2, P - 4, R - 4, S['CaseSel'], S['Chaud'], 2))
                col = S['CaseSelTexte']
            else:
                col = S['SurAccent'] if b == sel else S['Encre']
                if est_sur:
                    s.append(rc(x + 2, y + 2, P - 4, R - 4, '#000000', None, op=0.18))
                    s.append(rc(x + 2, y + 2, P - 4, R - 4, 'none', S['SurAccent'] if b == sel else S['Encre'], 2))
                    tip = (x + P - 6, y + R - 4, f'Bloc {b} · {c} · {humain(c)}')
            s.append(tx(x + 2, y + 2, P - 4, R - 4, c, taille, col, 700 if est_sel else 600, 'center'))
        ny = gy + g['YN']
        if b == sel:
            s.append(rc(x, ny, P, 20, S['Actif']))
        s.append(tx(x, ny, P, 20, b, 10 if largeur(b, 10, True) <= P - 6 else 9, S['Encre'] if b == sel else S['Encre2'], 700 if b == sel else 600, 'center'))
    # panneau de droite
    s += [rc(1042, 56, 325, H - 55, S['Surface'], S['Trait'], 1)]
    bl = [x for x in blocs if x[0] == sel][0]
    s.append(tx(1062, 70, 220, 26, f'Bloc {sel} · {etage}', 15, S['Encre'], 600))
    s.append(tx(1290, 70, 56, 26, 'Fermer', 11, S['AccentTexte'], align='right', under=True))
    s.append(tx(1062, 96, 284, 22, f'{humain(etage)} · bloc de {code_etage(bl[1])} à {code_etage(bl[2])}', 11, S['Encre2']))
    for i, (t, sub) in enumerate([('Locaux', lus.get(etage, "liste de l'étage")), ('Services', 'm² et locaux')]):
        x = 1062 + i * 147
        s += [rc(x, 122, 141, 52, 'none', S['Bouton'], 1), tx(x + 10, 129, 110, 22, t, 11, S['Encre'], 600), tx(x + 10, 150, 110, 18, sub, 10, S['Encre2']),
              ico(ICO['suivant'], x + 121, 140, 16, S['AccentTexte'])]
    if g['L0'] < 0:
        s.append(rc(1043, 179 + g['T0'] + (g['H0'] + 1) * R, 323, -g['L0'] * R + 9, '#0A1517'))
    y = 178 + g['T0'] + (g['H0'] - bl[2]) * R
    for rang in range(bl[2], bl[1] - 1, -1):
        c = code_etage(rang)
        on = c == etage
        if on:
            s += [rc(1043, y, 323, R, S['Actif']), rc(1043, y, 3, R, S['Chaud'])]
        s.append(tx(1063, y, 60, R, c, 11, S['AccentTexte'] if on else S['Encre'], 600))
        if R >= 30:
            s.append(tx(1123, y, 120, R, humain(c), 10, S['Encre2']))
        if c in lus:
            s.append(tx(1243, y, 103, R, lus[c], 10, S['Encre2'], align='right'))
        y += R
    s.append(rc(1043, 177 + g['T0'] + (g['H0'] + 1) * R, 323, 2, S['Encre2']))
    if tip:
        x, y, t = tip
        w = largeur(t, 9) + 16
        s += ["<path d='M%d %dl0 15 4-4 3 6 2-1-3-6h5z' fill='#FFFFFF' stroke='#0E1B1D' stroke-width='1'/>" % (x - 10, y - 14),
              rc(x + 2, y + 6, w, 24, '#2B2B2B'), tx(x + 10, y + 6, w, 24, t, 9, '#FFFFFF')]
    return "<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768'>" + ''.join(s) + '</svg>'


# ---------------------------------------------------------------- éléments : photos simulées (gabarit de maquette)
def photo(kind, x, y, w, h, v=0):
    cid = f'c{x}_{y}'
    murs = [('#C9CFD1', '#A9B1B4'), ('#D3CEC6', '#B4ADA3'), ('#BFC8CC', '#9DA8AD')][v % 3]
    s = [f"<clipPath id='{cid}'><rect x='{x}' y='{y}' width='{w}' height='{h}'/></clipPath><g clip-path='url(#{cid})'>",
         f"<defs><linearGradient id='g{cid}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{murs[0]}'/><stop offset='1' stop-color='{murs[1]}'/></linearGradient></defs>",
         f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='url(#g{cid})'/>",
         f"<rect x='{x}' y='{y + h * 0.72}' width='{w}' height='{h * 0.28}' fill='#8E9192'/>"]
    k = min(w, h) / 100
    cx = x + w / 2 - 50 * k
    cy = y + h - 100 * k

    def P(d, fill, op=1):
        return f"<path transform='translate({cx:.1f} {cy:.1f}) scale({k:.3f})' d='{d}' fill='{fill}' fill-opacity='{op}'/>"
    if kind == 'chaise':
        c = ['#2B2F33', '#3A3F47', '#1F3A55'][v % 3]
        s += [P('M50 92 26 97M50 92 74 97M50 92 38 99M50 92 62 99', 'none'),
              f"<g transform='translate({cx:.1f} {cy:.1f}) scale({k:.3f})' stroke='#26292C' stroke-width='3' stroke-linecap='round'><path d='M50 90 27 96M50 90 73 96M50 90 39 98M50 90 61 98'/></g>",
              P('M36 12h28a4 4 0 0 1 4 4v30H32V16a4 4 0 0 1 4-4z', c), P('M28 50h44a3 3 0 0 1 3 3v6H25v-6a3 3 0 0 1 3-3z', c),
              P('M47 59h6v31h-6z', '#5D6166'), P('M30 26h5v22h-5zM65 26h5v22h-5z', '#000', 0.15)]
    elif kind == 'armoire':
        s += [P('M26 6h48v88H26z', '#D9D2C2'), P('M49.5 6h1v88h-1z', '#9C9483'), P('M45 44h2v12h-2zM53 44h2v12h-2z', '#6E675C'), P('M26 6h48v3H26z', '#000', 0.08)]
    elif kind == 'bac':
        s += [P('M28 52h44l-4 42H32z', '#2F6FB0'), P('M28 52h44v5H28z', '#255A8F'), P('M40 54h20v2H40z', '#163D63')]
    return ''.join(s) + '</g>'


ELEMENTS_042 = (  # exemple plausible pour la maquette (seul le total de 34 est réel)
    [('ARM001', 'Armoire haute', 'fixe', 'armoire', True), ('ARM002', 'Armoire haute', 'fixe', 'armoire', True),
     ('BAC001', 'Bac à papier', 'mobile', 'bac', True), ('BAC002', 'Bac à papier', 'mobile', 'bac', False)]
    + [(f'Ch-bur{i:03d}', 'Chaise de bureau', 'mobile', 'chaise', i != 3) for i in range(1, 10)])
DISC_042 = [('', 'Toutes', 34), ('mobile', 'Mobilier mobile', 14), ('elec', 'Électrique', 10), ('hydro', 'Hydraulique', 6), ('fixe', 'Mobilier fixe', 2),
            ('menuis', 'Menuiserie', 2)]
DD = {k: (d, a) for k, t, d, a in DISC}


def entete_elements(local, cle, sous_nom, bloc_et):
    s = chrome(['Locaux', 'Pôle hospitalier', 'Jolimont', bloc_et, f'Local {local}', 'Éléments'])
    lab = f'Local {local}'
    wb = largeur(lab, 11) + 54
    s += [rc(72, 72, wb, 40, 'none', S['Bouton'], 1), ico(ICO['retour'], 82, 84, 16, S['AccentTexte']), tx(106, 72, wb - 40, 40, lab, 11, S['Encre'])]
    xt = 72 + wb + 20
    s.append(tx(xt, 62, 560, 36, f'Éléments du local {local}', 21, S['Encre'], 600))
    s.append(tx(xt, 98, 560, 22, cle + (f' · {sous_nom}' if sous_nom else '') + ' · lecture seule, liste HEL-Element', 11, S['Encre2']))
    s.append(rc(56, 128, W - 56, 1, S['Trait']))
    return s


def maquette_elements():
    s = entete_elements('042', 'CHJ/D/N01/042', '', 'Bloc D · N01')
    # résumé
    s.append(rc(72, 140, 848, 60, S['Surface'], S['Trait'], 1))
    for i, (n, t, sub, al) in enumerate([('34', 'éléments', '12 types · 5 disciplines', False), ('2', 'sans photo', 'à photographier', True),
                                         ('1', 'garantie à échéance', "d'ici 90 jours · 2 liées", True), ('30', 'fiches à compléter', 'marque ou référence', False)]):
        x = 72 + i * 212
        s.append(tx(x + 12, 140, 50, 60, n, 21, S['Chaud'] if al else S['Encre'], 600))
        s.append(tx(x + 66, 146, 142, 48, f'{t}\n{sub}', 10, S['Encre2']))
    # disciplines
    for i, (k, t, n) in enumerate(DISC_042):
        y = 212 + i * 40
        on = k == ''
        if on:
            s.append(rc(72, y, 184, 40, S['Actif']))
        d, a = DD[k]
        s.append(ico(d, 80, y + 7, 18, S['AccentTexte'] if on else S['Encre2'], S['Chaud'], a))
        s.append(tx(106, y + 2, 108, 26, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400))
        s.append(tx(214, y + 2, 34, 26, str(n), 10, S['Encre2'], 600, 'right'))
        s.append(rc(106, y + 30, round(142 * n / 34, 1), 3, S['Chaud'] if on else S['Barre']))
    # note de maquette
    s.append(rc(72, 470, 184, 150, 'none', S['Chaud'], 1, '3 3'))
    s.append(tx(82, 478, 166, 140, "Maquette. Réel : 34 éléments\nau local CHJ/D/N01/042\n(HEL-Element).\nExemples : répartition,\ncodes, photos simulées,\ngarantie, fichiers, listing.", 9,
                S['Encre2'], italic=True, valign='top'))
    # recherche
    s += [rc(268, 212, 648, 36, S['Fond'], S['Bouton'], 1), tx(280, 212, 600, 36, 'Rechercher : code, type, marque, fournisseur, référence', 11, '#6E8487')]
    # cartes
    s.append("<clipPath id='galc'><rect x='268' y='256' width='648' height='496'/></clipPath><g clip-path='url(#galc)'>")
    for i, (code, typ, dk, kind, ph) in enumerate(ELEMENTS_042[:12]):
        x, y = 268 + (i % 4) * 162, 256 + (i // 4) * 210
        on = code == 'Ch-bur001'
        s.append(rc(x, y, 152, 200, S['Surface'], S['Chaud'] if on else S['Trait'], 2 if on else 1))
        if ph:
            s.append(photo(kind, x + 8, y + 8, 136, 136, i))
        else:
            d, a = DD[dk]
            s.append(f"<rect x='{x + 8}' y='{y + 8}' width='136' height='136' fill='{S['Surface']}'/>")
            s.append(sans_photo(d, a, x + 8, y + 8, 136, 136, {'cadre': S['Bouton'], 'discret': S['Encre2'], 'accent': S['Chaud']}))
        s.append(tx(x + 8, y + 150, 136, 22, code, 11, S['Encre'], 600))
        d, a = DD[dk]
        s.append(ico(d, x + 8, y + 175, 16, S['Encre2'], S['Chaud'], a))
        s.append(tx(x + 30, y + 172, 114, 22, typ, 10, S['Encre2']))
    s.append('</g>')
    s.append(rc(911, 262, 3, 180, S['TraitFort']))  # barre de défilement
    # détail
    s.append(rc(934, 140, 416, 612, S['Surface'], S['Trait'], 1))
    s.append(f"<rect x='950' y='156' width='384' height='208' fill='{S['Fond']}'/>")
    s.append(photo('chaise', 1038, 156, 208, 208, 0))
    d, a = DD['mobile']
    s.append(ico(d, 950, 378, 22, S['Encre'], S['Chaud'], a))
    s.append(tx(980, 372, 354, 34, 'Ch-bur001', 15, S['Encre'], 600))
    s.append(tx(950, 404, 384, 22, 'Chaise de bureau · Mobilier mobile', 11, S['Encre2']))
    rows = [('titre', 'Identification', ''), ('ligne', 'Préfixe GMAO', 'Ch-bur'), ('ligne', 'Marque', ''), ('ligne', 'Fournisseur', ''), ('ligne', 'Référence', ''),
            ('titre', 'Garantie et entretien', ''), ('warm', 'Garantie', 'Firme (exemple) · fin 28/02/2027'), ('ligne', 'Entretien', ''),
            ('titre', 'Documents · 2', ''), ('doc', 'PDF', 'CHJ_D_N01_042_Ch-bur001.pdf'), ('doc', 'Listing du local', 'Listing Equipements CHJ_D_N01_042.pdf')]
    y = 432
    for typ, l, v in rows:
        if typ == 'titre':
            s.append(tx(950, y, 384, 26, l, 10, S['AccentTexte'], 600))
        else:
            s.append(tx(950, y, 124, 26, l, 10, S['Encre2']))
            if typ == 'doc':
                s.append(tx(1078, y, 252, 26, v, 11, S['AccentTexte'], under=True, coupe=True))
            elif typ == 'warm':
                s.append(tx(1078, y, 252, 26, v, 11, S['Chaud']))
            else:
                s.append(tx(1078, y, 252, 26, v or 'à compléter', 11, S['Encre'] if v else S['Encre2'], italic=not v))
        y += 26
    s.append(rc(1345, 436, 3, 180, S['TraitFort']))
    return "<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768'>" + ''.join(s) + '</svg>'


def maquette_vide():
    s = entete_elements('003', 'CHJ/A/N00/003', 'asc', 'Bloc A · N00')
    d, a = DD['autre']
    s.append(sans_photo(d, a, 663, 188, 96, 96, {'cadre': S['Bouton'], 'discret': S['Encre2'], 'accent': S['Chaud']}))
    s.append(tx(431, 300, 560, 32, 'Aucun élément encodé pour ce local', 15, S['Encre'], 600, 'center'))
    s.append(tx(431, 336, 560, 70, "HEL-Element ne lie aucun élément au local CHJ/A/N00/003\n(colonne « Numéro du local GMAO »). 9 locaux ont des éléments,\ntous à Jolimont. Sur cet étage :",
                11, S['Encre2'], align='center', valign='top'))
    s.append(tx(583, 412, 256, 32, 'Local 001 · 4 éléments', 11, S['AccentTexte'], align='center', under=True))
    return "<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768'>" + ''.join(s) + '</svg>'


JOLIMONT = [('A', -3, 8), ('Add', -2, 1), ('AdG', -2, 2), ('B', -3, 8), ('C', -1, 3), ('CH', -1, 3), ('CR', -1, 2), ('CU', -2, 1), ('D', -2, 4), ('E', -1, 4),
            ('EBT', -3, 1), ('EC', -2, 1), ('EG', -1, 0), ('F', -3, 0), ('G', -3, 6), ('H', -3, 3), ('M', -3, -3), ('N', -2, 4), ('P', -1, -1), ('S', 0, 0),
            ('T', -3, 1), ('V', -1, 1), ('ZL', -2, -2)]
CANAILLES = [('A', 0, 2)]


def rendre(nom, svg):
    p = os.path.join(ICI, nom)
    open(p + '.svg', 'w', encoding='utf-8').write(svg)
    subprocess.run(['rsvg-convert', '-w', '1366', '-h', '768', '-o', p + '.png', p + '.svg'], check=True)


if __name__ == '__main__':
    # jetons ajoutés (pour l'aperçu YAML uniquement : la palette de l'appli est écrite par l'architecte)
    for k, (so, cl) in JETONS.items():
        miha.EXTRA_SOMBRE[k], miha.EXTRA_CLAIR[k] = so, cl
    el = scr_elements()
    co, avant, apres = scr_coupe_b()
    rapport = []
    for nom, e in [('Scr_Elements', el), ('Scr_Coupe', co)]:
        err = verifie(e['Children']) + [f'OnVisible: {check(e["Properties"]["OnVisible"][1:])}'] if check(e["Properties"]["OnVisible"][1:]) != 'ok' else verifie(e['Children'])
        yaml = miha.emit_screen(nom, e)
        open(os.path.join(OUT, nom + '.yaml'), 'w', encoding='utf-8').write(yaml)
        import re as _re
        noms = _re.findall(r'^\s+- ([A-Za-z0-9_]+):', yaml, _re.M)
        doubles = sorted({n for n in noms if noms.count(n) > 1})
        rapport.append(f'{nom}: {yaml.count("Control:")} contrôles, parenthèses : {"ok" if not err else err}, noms en double : {doubles or "aucun"}')
    rapport.append(f'Scr_Coupe avant patch : {avant} contrôles (avant les fonds ajoutés par emit_screen)')
    pfx = '\n'.join([GEO] + FORMULES)
    open(os.path.join(OUT, 'formules_T13B.en.pfx'), 'w', encoding='utf-8').write(pfx + '\n')
    rapport += [f'formule {i}: {check(f)}' for i, f in enumerate([GEO] + FORMULES)]
    print('\n'.join(rapport))
    print('\nContrastes (WCAG) :')
    for t, n, a, b, r in contrastes():
        print(f'  {t:6s} {n:36s} {a} sur {b} : {r:.2f}')
    print('\nGéométrie :', 'Jolimont', geo(JOLIMONT), '| Canailles', geo(CANAILLES))
    rendre('maquette_elements', maquette_elements())
    rendre('maquette_elements_vide', maquette_vide())
    rendre('maquette_coupe_jolimont', maquette_coupe('Jolimont', 'La Louvière · CHJ · 23 blocs · de S-3 à N08', 'Pôle hospitalier', JOLIMONT, 'A', 'N01', ('D', 'N03'),
                                                     {'N00': '201 locaux'}))
    rendre('maquette_coupe_canailles', maquette_coupe('Les Petites Canailles', 'CAN · 1 bloc · de N00 à N02', 'Pôle Enfance', CANAILLES, 'A', 'N00', ('A', 'N02'), {}))


# ---------------------------------------------------------------- planche des états de case (sombre et clair, deux tailles)
def etats_cases():
    import copy
    blocs = [('A', -1, 1), ('B', -1, 1), ('C', -1, 1)]
    out = ["<svg xmlns='http://www.w3.org/2000/svg' width='1180' height='520' viewBox='0 0 1180 520'>"]
    for col, sombre in [(0, True), (590, False)]:
        Pp = {**(PAL_SOMBRE if sombre else PAL), **(miha.EXTRA_SOMBRE if sombre else miha.EXTRA_CLAIR)}
        sel_f, sel_t = JETONS['CaseSel'][0 if sombre else 1], JETONS['CaseSelTexte'][0 if sombre else 1]
        sur = '#0E1B1D' if sombre else '#0F2A2F'
        sv = VOILES['CaseSurvol'][0 if sombre else 1]
        out.append(rc(col, 0, 590, 520, Pp['Fond']))
        out.append(tx(col + 20, 10, 560, 24, ('Thème vert sombre' if sombre else 'Thème clair') + ' · bloc B choisi, case B · N00 choisie, survol sur A · N01 et B · N01', 10,
                      Pp['Encre'], 600))
        for row, (P_, R_, nom) in enumerate([(37, 35, 'Jolimont : P 37, R 35, texte 10'), (36, 20, 'Minimum de GeoCoupe : P 36, R 20, texte 9')]):
            g = dict(n=3, H0=1, L0=-1, P=P_, R=R_, X0=0, T0=14)
            ox, oy = col + 60, 60 + row * 230
            out.append(tx(col + 20, oy - 26, 500, 20, nom, 10, Pp['Encre2']))
            out.append(coupe_svg(blocs, g, 'B', sombre, ox, oy))
            taille = 13 if (P_ >= 64 and R_ >= 44) else 10 if R_ >= 26 else 9
            for j, (b, a, z) in enumerate(blocs):
                x = ox + j * P_
                for rang in range(z, a - 1, -1):
                    y = oy + 14 + (1 - rang) * R_
                    c = code_etage(rang)
                    on = b == 'B' and c == 'N00'
                    hov = c == 'N01' and b in ('A', 'B')
                    if on:
                        out.append(rc(x + 2, y + 2, P_ - 4, R_ - 4, sel_f, Pp['Chaud'], 2))
                        tc = sel_t
                    else:
                        tc = sur if b == 'B' else Pp['Encre']
                        if hov:
                            r_, g_, b_, a_ = sv
                            out.append(rc(x + 2, y + 2, P_ - 4, R_ - 4, f'rgb({r_},{g_},{b_})', None, op=a_))
                            out.append(rc(x + 2, y + 2, P_ - 4, R_ - 4, 'none', tc, 2))
                    out.append(tx(x + 2, y + 2, P_ - 4, R_ - 4, c, taille, tc, 700 if on else 600, 'center'))
                yn = oy + 14 + 3 * R_ + 16
                if b == 'B':
                    out.append(rc(x, yn, P_, 20, Pp['Actif']))
                out.append(tx(x, yn, P_, 20, b, 10, Pp['Encre'] if b == 'B' else Pp['Encre2'], 700 if b == 'B' else 600, 'center'))
            lg = [('normal', 'Encre sur façade'), ('bloc choisi', 'SurAccent sur façade claire'), ('survol', 'voile CaseSurvol + contour 2 px'),
                  ('case choisie', 'CaseSel + bord Chaud 2 px, gras')]
            for i, (a_, b_) in enumerate(lg):
                out.append(tx(col + 250, oy + 6 + i * 26, 320, 22, f'{a_} : {b_}', 10, Pp['Encre2']))
    out.append('</svg>')
    return ''.join(out)


if __name__ == '__main__':
    rendre_libre = lambda nom, svg: (open(os.path.join(ICI, nom + '.svg'), 'w', encoding='utf-8').write(svg),
                                     subprocess.run(['rsvg-convert', '-o', os.path.join(ICI, nom + '.png'), os.path.join(ICI, nom + '.svg')], check=True))
    rendre_libre('coupe_etats_cases', etats_cases())
