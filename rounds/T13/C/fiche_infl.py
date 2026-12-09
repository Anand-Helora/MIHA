"""MIHA, T13, table C : fiche A4 imprimable « local et influences externes » (Scr_FicheInfl), pour techniciens et ingénieurs.
Lit seulement des collections déjà chargées par Scr_Local et Scr_Influences (colFiche, colInflAff, colRefInfl, colSites) : aucune lecture SharePoint."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
sys.path.insert(0, '/home/claude/norah/rounds/T13/C')
import miha
import miha_t12 as T
from miha import C, lbl, img, rect, bouton, W, H
import a_t13 as A
from bordereau import BLANC, ENCRE, ENCRE2, ACCENT, TRAIT, CHAUD, BANDE, cv

P = 'fic'
SITE = 'LookUp(colSites, ID = gNav.SiteId)'
F = lambda k: f'LookUp(colFiche, k = "{k}")'
VAL = lambda k: f'With({{f: {F(k)}}}, If(IsBlank(f.v), "", f.v & If(IsBlank(f.u), "", " " & f.u)))'

# identification : (libellé, valeur Power Fx), 2 lignes de 4 cases
IDENT = [
    ('Site', f"With({{s: {SITE}}}, s.'nom complèt' & If(IsBlank(s.'Code Site'), \"\", \" (\" & s.'Code Site' & \")\"))"),
    ('Adresse', f'With({{s: {SITE}}}, Trim(s.rue) & If(IsBlank(s.ville), "", ", " & Trim(s.CP & " " & s.ville)))'),
    ('Bloc · niveau', '"Bloc " & gNav.Bloc & " · " & gNav.Etage'),
    ('Local', f'gCleLocal & With({{n: {F("nom")}.v}}, If(IsBlank(n), "", " · " & n))'),
    ('Service', VAL('service')),
    ('Type de local · sol', f'Concatenate({VAL("type")}, If(IsBlank({F("sol")}.v), "", " · " & {F("sol")}.v))'),
    ('Surface · hauteur sous plafond', f'Concatenate({VAL("surface")}, If(IsBlank({F("hsp")}.v), "", " · " & {VAL("hsp")}))'),
    ('Protection incendie · électrique', f'Concatenate({VAL("feu")}, If(IsBlank({F("elec")}.v), "", " · " & {VAL("elec")}))'),
]
# colonnes du tableau : (titre, x, largeur, texte, taille)
COLS = [('Domaine', 40, 128, None, 10), ('Code', 176, 48, 'ThisItem.Fam', 11), ('Famille d\'influence', 228, 240, 'ThisItem.Lib', 10),
        ('Classe', 476, 54, 'Coalesce(ThisItem.Code, "—")', 11), ('Désignation de la classe', 534, 250, 'Coalesce(ThisItem.Val, "non encodée")', 10),
        ('Conditions · caractéristiques', 792, 430, 'LookUp(colRefInfl, ID = ThisItem.RefID).Conditions', 9),
        ('État', 1228, 98, 'If(!ThisItem.Saisi, "non encodée", ThisItem.Normal, "normale", "hors normale")', 10)]
Y0, HL = 286, 25


def ligne_tpl():
    prem = 'ThisItem.OFam = Min(Filter(colInflAff, Dom = ThisItem.Dom), OFam)'
    hors = 'ThisItem.Saisi && !ThisItem.Normal'
    t = [{f'{P}_rectBande': rect(0, 0, 'Parent.TemplateWidth', HL, f'=If({hors}, ColorValue("#FBEFE3"), ColorValue("{BLANC}"))')},
         {f'{P}_rectSep': rect(0, HL - 1, 'Parent.TemplateWidth', 1, f'=If({prem}, ColorValue("{ENCRE2}"), ColorValue("{TRAIT}"))')}]
    for i, (titre, x, w, texte, taille) in enumerate(COLS):
        if texte is None:
            texte = f'If({prem}, ThisItem.Dom, "")'
            couleur, poids = cv(ACCENT), '=FontWeight.Semibold'
        elif titre == 'État':
            couleur, poids = f'=If({hors}, ColorValue("{CHAUD}"), ColorValue("{ENCRE2}"))', f'=If({hors}, FontWeight.Semibold, FontWeight.Normal)'
        elif titre in ('Code', 'Classe'):
            couleur, poids = cv(ENCRE), '=FontWeight.Semibold'
        else:
            couleur, poids = cv(ENCRE), '=FontWeight.Normal'
        cond = titre.startswith('Conditions')
        t.append({f'{P}_lblC{i}': lbl('=' + texte, x - 40 + 6, 0, w - 6, HL, taille, couleur, poids, Wrap='=true' if cond else '=false',
                                       VerticalAlign='=VerticalAlign.Middle', PaddingTop='=0', PaddingBottom='=0',
                                       Align='=Align.Right' if titre == 'État' else '=Align.Left')})
    return t


def scr_fiche():
    outils = [
        {f'{P}_rectOutils': rect(0, 0, W, 44, '=gPal.Marque', Visible='=!locImpr')},
        {f'{P}_btnRetour': bouton(12, 4, 170, 36, '=Navigate(Scr_Influences, ScreenTransition.None)', '="Revenir aux influences externes"',
                                  HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr')},
        {f'{P}_lblRetour': lbl('="←  Influences externes"', 22, 4, 160, 36, 11, '=gPal.Blanc', Visible='=!locImpr', Wrap='=false')},
        {f'{P}_lblConseil': lbl('="Imprimer en A4 paysage, « Ajuster à la page », marges minimales."', 200, 4, 640, 36, 10, '=gPal.Blanc',
                                Visible='=!locImpr', Wrap='=false')},
        {f'{P}_btnImprimer': bouton(1196, 4, 158, 36, '=UpdateContext({locImpr: true}); Print()', '="Imprimer la fiche"',
                                    Fill='=gPal.Blanc', HoverFill='=gPal.Blanc', PressedFill='=gPal.Blanc', FocusedBorderColor='=gPal.Chaud', Visible='=!locImpr')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', 1196, 4, 158, 36, 11, '=gPal.Marque', '=FontWeight.Semibold', Align='=Align.Center', Visible='=!locImpr')},
        {f'{P}_tmrImpr': C('Timer@2.1.0', {'Duration': '=4000', 'Start': '=locImpr', 'AutoStart': '=false', 'Repeat': '=false',
                                            'OnTimerEnd': '=UpdateContext({locImpr: false})', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]
    feuille = [
        {f'{P}_lblMarque': lbl('="HELORA · MIHA · FICHE TECHNIQUE"', 40, 54, 500, 20, 10, cv(ACCENT), '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblTitre': lbl('="Influences externes du local " & gCleLocal', 40, 74, 900, 34, 18, cv(ENCRE), '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblRef': lbl('="Classification des influences externes selon le RGIE, Livre 1 · " & ' + A.INFL_RESUME, 40, 106, 900, 20, 10, cv(ENCRE2), Wrap='=false')},
        {f'{P}_lblEdite': lbl('="Édité le " & Text(locEdite, "dd/mm/yyyy à hh:mm") & Char(10) & "par " & User().FullName', 1000, 56, 326, 44, 10,
                              cv(ENCRE2), Align='=Align.Right', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_rectTitreBord': rect(40, 132, 1286, 2, cv(ACCENT))},
    ]
    for i, (lib, val) in enumerate(IDENT):
        x, y = 40 + (i % 4) * 322, 142 + (i // 4) * 46
        feuille += [
            {f'{P}_lblIdL{i}': lbl(f'="{lib}"', x, y, 314, 16, 9, cv(ENCRE2), Wrap='=false')},
            {f'{P}_lblIdV{i}': lbl('=Coalesce(' + val + ', "non renseigné")', x, y + 16, 314, 22, 11, cv(ENCRE), '=FontWeight.Semibold', Wrap='=false',
                                   Tooltip='=' + val)},
        ]
    feuille += [
        {f'{P}_rectIdBord': rect(40, 236, 1286, 1, cv(TRAIT))},
        {f'{P}_rectEnTete': rect(40, 250, 1286, 36, cv(ENCRE))},
    ]
    for i, (titre, x, w, texte, taille) in enumerate(COLS):
        feuille.append({f'{P}_lblT{i}': lbl(f'="{titre}"', x + 6, 250, w - 6, 36, 10, cv(BLANC), '=FontWeight.Semibold', Wrap='=false',
                                             VerticalAlign='=VerticalAlign.Middle', Align='=Align.Right' if titre == 'État' else '=Align.Left')})
    feuille += [
        {f'{P}_galLignes': C('Gallery@2.15.0', {'Items': '=SortByColumns(colInflAff, "ODom", SortOrder.Ascending, "OFam", SortOrder.Ascending)',
                                                'X': '=40', 'Y': f'={Y0}', 'Width': '=1286', 'Height': f'={17 * HL}', 'TemplateSize': f'={HL}',
                                                'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': cv(BLANC), 'BorderThickness': '=0',
                                                'AccessibleLabel': '="Influences externes du local, par domaine"'}, ligne_tpl(), 'Vertical')},
        {f'{P}_lblLegende': lbl('="Fond orangé : classe hors valeur normale, à prendre en compte pour le choix et la mise en œuvre du matériel (indices IP, IK, etc.)."',
                                40, Y0 + 17 * HL + 6, 1286, 20, 9, cv(ENCRE2), Wrap='=false')},
        {f'{P}_rectPied': rect(40, 730, 1286, 1, cv(TRAIT))},
        {f'{P}_lblSource': lbl('="Sources : listes SharePoint HEL-ISE, HEL-ISE_Influences_Externes et REF_Influences_Externes_RGIE_COMPLETE, lues le " & '
                               'Text(locEdite, "dd/mm/yyyy") & ". Document généré par MIHA."', 40, 734, 900, 28, 9, cv(ENCRE2), Wrap='=false')},
        {f'{P}_lblVisa': lbl('="Visa : ................................................"', 1000, 734, 326, 28, 10, cv(ENCRE2), Align='=Align.Right')},
    ]
    vis = T.ecran_vis('Set(gRail, false)', 'UpdateContext({locImpr: false, locEdite: Now()})')
    return miha.emit_screen('Scr_FicheInfl', {'Properties': {'Fill': cv(BLANC), 'OnVisible': vis}, 'Children': feuille + outils})
