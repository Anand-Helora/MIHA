"""MIHA, T13, table C : bordereau imprimable des éléments d'un local (Scr_Bordereau) et bouton « Listing A4 » sur Scr_Elements.
Feuille blanche aux couleurs fixes (lisible imprimée, quel que soit le thème), A4 paysage, regroupement par discipline puis par type.
Power Apps imprime l'écran affiché (Print) : une page d'écran à la fois, la barre d'outils est masquée le temps de l'impression."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
import miha
import miha_t12 as T
from miha import C, lbl, img, rect, bouton, W, H, FONT

P = 'bor'
R = 24          # lignes par page
Y0, HL = 196, 22  # première ligne, hauteur de ligne
# couleurs fixes de la feuille
BLANC, ENCRE, ENCRE2, ACCENT, TRAIT, CHAUD, BANDE = ('#FFFFFF', '#14272A', '#4F6266', '#0F6B6E', '#C9D3D4', '#A4520B', '#EEF3F3')
cv = lambda h: f'=ColorValue("{h}")'
LOC = 'LookUp(colLocaux, Title = gCleLocal)'

# colonnes : (titre, x, largeur, champ, alignement)
COLS = [('Désignation (type)', 40, 262, 'Type', 'Left'), ('Qté', 306, 44, 'N', 'Right'), ('Codes', 364, 270, 'Codes', 'Left'),
        ('Marque · référence', 646, 180, 'Marque', 'Left'), ('Fournisseur', 838, 130, 'Fourn', 'Left'),
        ('Fin de garantie', 980, 150, 'Gar', 'Left'), ('Entretien', 1142, 184, 'Ent', 'Left')]

CONSTRUIT = (
    "ClearCollect(colBordT, ForAll(GroupBy(AddColumns(colElAff, TypeK, Coalesce('Type Element', \"Type non renseigné\"), "
    "EntFirme, With({cid: C_Entretien.Id}, LookUp(colEnt, ID = cid, Firme)), EntFin, With({cid: C_Entretien.Id}, LookUp(colEnt, ID = cid, Fin))), "
    "Disc, TypeK, Grp) As g, With({s: Sort(g.Grp, Lower(Title)), n: CountRows(g.Grp)}, "
    "{Disc: g.Disc, Type: g.TypeK, N: n, "
    "Codes: Concat(FirstN(s, 4), Title, \", \") & If(n > 4, \" … (+\" & (n - 4) & \")\", \"\"), "
    "Marque: Concat(Distinct(Filter(g.Grp, !IsBlank(Marque)), Marque), Value, \", \") & "
    "With({r: Concat(Distinct(Filter(g.Grp, !IsBlank(Référence)), Référence), Value, \", \")}, If(IsBlank(r), \"\", \" · \" & r)), "
    "Fourn: Concat(Distinct(Filter(g.Grp, !IsBlank(Fournisseur)), Fournisseur), Value, \", \"), "
    "GarMin: Min(Filter(g.Grp, !IsBlank(GarFin)), GarFin), NGar: CountIf(g.Grp, !IsBlank(GarFin)), "
    "Ent: Concat(Distinct(Filter(g.Grp, !IsBlank(EntFirme)), EntFirme), Value, \", \"), EntMin: Min(Filter(g.Grp, !IsBlank(EntFin)), EntFin)}))); "
    "Clear(colBordL); "
    "ForAll(Filter(ElDisc, !IsBlank(k) && k in colBordT.Disc) As d, "
    "Collect(colBordL, {typ: \"disc\", Type: d.t, N: Sum(Filter(colBordT, Disc = d.k), N), Codes: \"\", Marque: \"\", Fourn: \"\", Gar: \"\", Ent: \"\", Alerte: false}); "
    "ForAll(Sort(Filter(colBordT, Disc = d.k), Lower(Type)) As t, Collect(colBordL, {typ: \"type\", Type: t.Type, N: t.N, Codes: t.Codes, "
    "Marque: t.Marque, Fourn: t.Fourn, "
    "Gar: If(t.NGar = 0, \"\", If(t.GarMin < Today(), \"échue \", \"\") & Text(t.GarMin, \"dd/mm/yyyy\") & If(t.NGar < t.N, \" (\" & t.NGar & \"/\" & t.N & \")\", \"\")), "
    "Ent: If(IsBlank(t.Ent), \"\", t.Ent & If(IsBlank(t.EntMin), \"\", \" · \" & Text(t.EntMin, \"dd/mm/yyyy\"))), "
    "Alerte: t.NGar > 0 && t.GarMin < Today()}))); "
    f"UpdateContext({{locPage: 1, locImpr: false, locPages: Max(1, RoundUp(CountRows(colBordL) / {R}, 0)), locEdite: Now()}})")

LIGNES = f'ForAll(Sequence(Max(0, Min({R}, CountRows(colBordL) - (locPage - 1) * {R}))), Index(colBordL, (locPage - 1) * {R} + Value))'

SYNTH = ('=With({n: CountRows(colElAff), nt: CountRows(colBordT), nd: CountRows(Distinct(colBordT, Disc)), '
         'ni: CountIf(colElAff, IsBlank(Marque) || IsBlank(Référence)), nx: CountIf(colElAff, !IsBlank(GarFin) && GarFin < Today()), '
         'ng: CountIf(colElAff, !IsBlank(GarFin))}, '
         'n & If(n > 1, " éléments", " élément") & "   ·   " & nt & If(nt > 1, " types", " type") & "   ·   " & nd & If(nd > 1, " disciplines", " discipline") & '
         '"   ·   " & ng & If(ng > 1, " garanties liées", " garantie liée") & If(nx > 0, " dont " & nx & If(nx > 1, " échues", " échue"), "") & '
         '"   ·   " & ni & " fiche" & If(ni > 1, "s", "") & " sans marque ou référence")')


def ligne_tpl():
    disc = 'ThisItem.typ = "disc"'
    t = [{f'{P}_rectBande': rect(0, 0, 'Parent.TemplateWidth', HL, f'=If({disc}, ColorValue("{BANDE}"), ColorValue("{BLANC}"))')},
         {f'{P}_rectSep': rect(0, HL - 1, 'Parent.TemplateWidth', 1, cv(TRAIT))}]
    for titre, x, w, champ, al in COLS:
        val = f'ThisItem.{champ}'
        if champ == 'N':
            val = 'Text(ThisItem.N)'
        if champ == 'Type':
            texte = f'=If({disc}, Upper(ThisItem.Type), ThisItem.Type)'
        elif champ == 'Marque':
            texte = f'=If({disc}, "", Coalesce(ThisItem.Marque, "à compléter"))'
        else:
            texte = f'=If({disc} && "{champ}" <> "N", "", {val})'
        couleur = cv(ENCRE)
        if champ == 'Marque':
            couleur = f'=If(IsBlank(ThisItem.Marque), ColorValue("{ENCRE2}"), ColorValue("{ENCRE}"))'
        if champ == 'Gar':
            couleur = f'=If(ThisItem.Alerte, ColorValue("{CHAUD}"), ColorValue("{ENCRE}"))'
        if champ == 'Type':
            couleur = f'=If({disc}, ColorValue("{ACCENT}"), ColorValue("{ENCRE}"))'
        kw = dict(Align=f'=Align.{al}', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', VerticalAlign='=VerticalAlign.Middle',
                  Italic=f'=!({disc}) && IsBlank(ThisItem.Marque)' if champ == 'Marque' else '=false')
        poids = f'=If({disc} || "{champ}" = "N", FontWeight.Semibold, FontWeight.Normal)'
        t.append({f'{P}_lblC{champ}': lbl(texte, x - 40 + 8, 0, w, HL, 10 if champ in ('Codes', 'Ent', 'Fourn', 'Gar') else 11, couleur, poids, **kw)})
    return t


def scr_bordereau():
    entete = [  # barre d'outils (masquée à l'impression)
        {f'{P}_rectOutils': rect(0, 0, W, 44, '=gPal.Marque', Visible='=!locImpr')},
        {f'{P}_btnRetour': bouton(12, 4, 132, 36, '=Navigate(Scr_Elements, ScreenTransition.None)', '="Revenir aux éléments du local"',
                                  HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr')},
        {f'{P}_imgRetour': img('=IcoSvg("retour", "#FFFFFF", false)', 22, 14, 16, 16, Visible='=!locImpr')},
        {f'{P}_lblRetour': lbl('="Éléments"', 46, 4, 90, 36, 11, '=gPal.Blanc', Visible='=!locImpr')},
        {f'{P}_lblConseil': lbl('="Imprimer en A4 paysage, « Ajuster à la page », marges minimales. Une page d\'écran par impression."',
                                160, 4, 640, 36, 10, '=gPal.Blanc', Visible='=!locImpr', Wrap='=false')},
        {f'{P}_btnPrec': bouton(860, 4, 36, 36, '=UpdateContext({locPage: Max(1, locPage - 1)})', '="Page précédente"',
                                HoverFill='=gPal.MarqueSurvol', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr && locPages > 1 && locPage > 1')},
        {f'{P}_lblPrec': lbl('="‹"', 860, 4, 36, 36, 18, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr && locPages > 1 && locPage > 1')},
        {f'{P}_lblPages': lbl('="Page " & locPage & " / " & locPages', 900, 4, 120, 36, 11, '=gPal.Blanc', Align='=Align.Center',
                              Visible='=!locImpr && locPages > 1')},
        {f'{P}_btnSuiv': bouton(1024, 4, 36, 36, '=UpdateContext({locPage: Min(locPages, locPage + 1)})', '="Page suivante"',
                                HoverFill='=gPal.MarqueSurvol', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr && locPages > 1 && locPage < locPages')},
        {f'{P}_lblSuiv': lbl('="›"', 1024, 4, 36, 36, 18, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr && locPages > 1 && locPage < locPages')},
        {f'{P}_btnImprimer': bouton(1196, 4, 158, 36, '=UpdateContext({locImpr: true}); Print()', '="Imprimer cette page du bordereau"',
                                    Fill='=gPal.Blanc', HoverFill='=gPal.Blanc', PressedFill='=gPal.Blanc', FocusedBorderColor='=gPal.Chaud',
                                    Visible='=!locImpr')},
        {f'{P}_imgImprimer': img('=IcoSvg("pdf", gPal.HxMarque, false)', 1210, 14, 16, 16, Visible='=!locImpr')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', 1234, 4, 110, 36, 11, '=gPal.Marque', '=FontWeight.Semibold', Visible='=!locImpr')},
        {f'{P}_tmrImpr': C('Timer@2.1.0', {'Duration': '=4000', 'Start': '=locImpr', 'AutoStart': '=false', 'Repeat': '=false',
                                            'OnTimerEnd': '=UpdateContext({locImpr: false})', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]
    feuille = [
        {f'{P}_lblMarque': lbl('="HELORA · MIHA"', 40, 56, 300, 20, 10, cv(ACCENT), '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblTitre': lbl('="Bordereau des éléments du local " & gCleLocal', 40, 76, 820, 34, 18, cv(ENCRE), '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblLocal': lbl(f"=With({{l: {LOC}}}, Coalesce(l.'Nom local', \"Local sans nom\") & If(IsBlank(l.Service), \"\", \" · service \" & l.Service) & "
                              "If(IsBlank(l.Surface), \"\", \" · \" & NbFr(l.Surface) & \" m²\") & \" · bloc \" & gNav.Bloc & \", niveau \" & gNav.Etage)",
                              40, 110, 820, 22, 11, cv(ENCRE2), Wrap='=false')},
        {f'{P}_lblEdite': lbl('="Édité le " & Text(locEdite, "dd/mm/yyyy à hh:mm") & Char(10) & "par " & User().FullName & Char(10) & '
                              '"Page " & locPage & " / " & locPages', 1000, 58, 326, 72, 10, cv(ENCRE2), Align='=Align.Right',
                              VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_rectTitreBord': rect(40, 138, 1286, 2, cv(ACCENT))},
        {f'{P}_lblSynth': lbl(SYNTH, 40, 144, 1286, 24, 10, cv(ENCRE), Wrap='=false')},
        {f'{P}_rectEnTete': rect(40, 172, 1286, 24, cv(ENCRE))},
    ]
    for titre, x, w, champ, al in COLS:
        feuille.append({f'{P}_lblT{champ}': lbl(f'="{titre}"', x + 8, 172, w, 24, 10, cv(BLANC), '=FontWeight.Semibold', Align=f'=Align.{al}',
                                                 Wrap='=false', VerticalAlign='=VerticalAlign.Middle')})
    feuille += [
        {f'{P}_galLignes': C('Gallery@2.15.0', {'Items': '=' + LIGNES, 'X': '=40', 'Y': f'={Y0}', 'Width': '=1286', 'Height': f'={R * HL}',
                                                'TemplateSize': f'={HL}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': cv(BLANC),
                                                'BorderThickness': '=0', 'AccessibleLabel': '="Éléments du local regroupés par discipline et par type"'},
                             ligne_tpl(), 'Vertical')},
        {f'{P}_lblVide': lbl('="Aucun élément encodé pour ce local."', 40, Y0 + 10, 1286, 30, 12, cv(ENCRE2), Visible='=IsEmpty(colBordL)')},
        {f'{P}_rectPied': rect(40, 730, 1286, 1, cv(TRAIT))},
        {f'{P}_lblSource': lbl('="Source : liste SharePoint HEL-Element (et garanties, contrats d\'entretien liés), lue le " & Text(locEdite, "dd/mm/yyyy") & '
                               '". Document généré par MIHA, sans valeur contractuelle."', 40, 734, 820, 28, 9, cv(ENCRE2), Wrap='=false')},
        {f'{P}_lblVisa': lbl('="Visa : ................................................"', 1000, 734, 326, 28, 10, cv(ENCRE2), Align='=Align.Right')},
    ]
    vis = T.ecran_vis('Set(gRail, false)', CONSTRUIT)
    return miha.emit_screen('Scr_Bordereau', {'Properties': {'Fill': cv(BLANC), 'OnVisible': vis}, 'Children': feuille + entete})


def bouton_listing(P_el='ele'):
    """Bouton « Listing A4 » à droite du titre de Scr_Elements."""
    x, y, w, h = W - 32 - 156, 74, 156, 40
    vis = '=!IsEmpty(colElAff)'
    return [
        {f'{P_el}_btnListing': bouton(x, y, w, h, '=Navigate(Scr_Bordereau, ScreenTransition.None)',
                                      '="Listing A4 : bordereau imprimable des éléments du local"', BorderColor='=gPal.Bouton', BorderThickness='=1', Visible=vis)},
        {f'{P_el}_imgListing': img('=IcoSvg("rapports", gPal.HxAccentTexte, false)', x + 14, y + 12, 16, 16, Visible=vis)},
        {f'{P_el}_lblListing': lbl('="Listing A4"', x + 38, y, w - 46, h, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible=vis, Wrap='=false')},
    ]
