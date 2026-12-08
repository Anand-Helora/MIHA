"""Générateur NoraH V3 : App.Formulas (FR), Scr_Menu, Scr_Recherche, transformation des écrans V2."""
import re, os, glob, json, copy, sys
import yaml
sys.path.insert(0, os.path.dirname(__file__))
from design import PAL, PAL_SOMBRE, VOILES, ICO, CLASSIC, CLASSIC_LABEL
from fx_fr import to_fr

ROOT = '/home/claude/norah'
OUT = f'{ROOT}/v3'
os.makedirs(f'{OUT}/screens', exist_ok=True)


class L(yaml.SafeLoader):
    pass


L.add_constructor('tag:yaml.org,2002:value', lambda l, n: l.construct_scalar(n))


def load(p):
    return yaml.load(open(p), Loader=L)

# ---------------------------------------------------------------- émetteur YAML (style Studio)
SAFE = re.compile(r"^=[A-Za-z0-9_.()\s,+\-*/<>=!]*$")


def emit_val(v, ind):
    v = str(v)
    if '\n' not in v and SAFE.match(v) and ': ' not in v and not v.endswith(' '):
        return ' ' + v
    pad = ' ' * (ind + 2)
    return ' |-\n' + '\n'.join(pad + ln if ln else '' for ln in v.split('\n'))


def emit_ctrl(name, spec, ind):
    out = []
    pad = ' ' * ind
    out.append(f"{pad}- {qname(name)}:")
    p2 = ' ' * (ind + 4)
    for k in ('Control', 'Variant', 'MetadataKey', 'Layout', 'IsLocked', 'ComponentName', 'ComponentLibraryUniqueName'):
        if k in spec:
            out.append(f"{p2}{k}: {str(spec[k]).lower() if isinstance(spec[k], bool) else spec[k]}")
    if spec.get('Properties'):
        out.append(f"{p2}Properties:")
        for k, v in spec['Properties'].items():
            out.append(f"{p2}  {qname(k)}:{emit_val(v, ind + 6)}")
    if spec.get('Children'):
        out.append(f"{p2}Children:")
        for ch in spec['Children']:
            (n, s), = ch.items()
            out.extend(emit_ctrl(n, s, ind + 6))
    return out


def qname(n):
    return f'"{n}"' if re.search(r"[^\w]", n) else n


def emit_screen(name, spec):
    out = ['Screens:', f'  {qname(name)}:']
    if spec.get('Properties'):
        out.append('    Properties:')
        for k, v in spec['Properties'].items():
            out.append(f'      {k}:{emit_val(v, 6)}')
    if spec.get('Children'):
        out.append('    Children:')
        for ch in spec['Children']:
            (n, s), = ch.items()
            out.extend(emit_ctrl(n, s, 6))
    return '\n'.join(out) + '\n'


def C(control, props, children=None, variant=None):
    d = {'Control': control}
    if variant:
        d['Variant'] = variant
    d['Properties'] = props
    if children:
        d['Children'] = children
    return d

# ---------------------------------------------------------------- App.Formulas
def fx_str(s):
    return '"' + s.replace('"', '""') + '"'


ICO_STYLE = ("<style>path{stroke-dasharray:1;stroke-dashoffset:1;animation:d .32s cubic-bezier(.2,0,0,1) forwards}"
             "@keyframes d{to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){path{animation:none;stroke-dashoffset:0}}</style>")

SECTIONS = [  # Cle, Titre, Ico, Desc
    ('locaux', 'Locaux', 'locaux', "Inventaire HEL-ISE, recherche et demandes de modification"),
    ('incendie', 'Sécurité incendie', 'incendie', "Extincteurs et plans d'évacuation"),
    ('entretien', 'Entretien et technique', 'entretien', "Constats, encodage des locaux et des sols"),
    ('documents', 'Documents et BIM', 'bim', "PRISME, gestion documentaire et mise à jour des locaux"),
    ('referentiels', 'Référentiels', 'referentiels', "Listes de référence du site masterplan"),
]
SP = 'https://helorabe.sharepoint.com/sites/masterplan'
MENU = [  # Cle, Section, Ordre, Titre, Desc, Ico, Cible, Url, Pret
    ('rech', 'locaux', 1, 'Rechercher un local', 'Par son code, ex. CHJ/A/N00/001', 'recherche', 'RECHERCHE', '', True),
    ('ise', 'locaux', 2, 'Inventaire des locaux', 'Par pôle, site, bloc et étage', 'locaux', 'ISE', '', True),
    ('heloise', 'locaux', 3, 'Demande de modification', 'Changer le nom ou le service d\'un local (Heloise)', 'demande', 'HELOISE', '', True),
    ('import', 'locaux', 4, 'Mise à jour des locaux', 'Import TETRIS, réservé à l\'équipe BIM', 'import', 'IMPORT', '', True),
    ('ext', 'incendie', 1, 'Extincteurs', 'Liste, états et échéances', 'extincteur', 'EXTINCTEURS', '', True),
    ('plans', 'incendie', 2, "Plans d'évacuation", 'Vues PRISME des plans affichés', 'evacuation', 'PLANS', '', True),
    ('hydrants', 'incendie', 3, 'Hydrants', '', 'hydrants', '', '', False),
    ('centraux', 'incendie', 4, 'Centraux incendie', '', 'centraux', '', '', False),
    ('constats', 'entretien', 1, 'Constats', "Insalubrité, incivisme ou travaux", 'constats', 'CONSTATS', '', True),
    ('encodage', 'entretien', 2, 'Encodage', 'Types de locaux et types de sols', 'encodage', 'ENCODAGE', '', True),
    ('fichent', 'entretien', 3, "Fiche d'entretien d'un local", 'Constats et données d\'entretien par local', 'constatentretien', 'FICHE_ENTRETIEN', '', True),
    ('maint', 'entretien', 4, 'Maintenance', '', 'maintenance', '', '', False),
    ('env', 'entretien', 5, 'Environnement', '', 'environnement', '', '', False),
    ('rapports', 'entretien', 6, 'Rapports', '', 'rapports', '', '', False),
    ('prisme', 'documents', 1, 'PRISME', 'Plans et documents structurés', 'prisme', 'PRISME', '', True),
    ('masse', 'documents', 2, 'Création en masse', 'Créer des locaux dans TETRIS', 'masse', 'MASSE', '', True),
    ('docessai', 'documents', 3, 'Documents et indices', 'Vue d\'essai par document', 'essai', 'DOCS_ESSAI', '', True),
    ('biblio', 'documents', 4, 'Bibliothèque PRISME', 'Ouvre SharePoint', 'lien', 'URL', f"{SP}/Olivia/Forms/AllItems.aspx", True),
    ('export', 'documents', 5, 'Export documentaire', '', 'exporter', '', '', False),
    ('elements', 'referentiels', 1, 'Éléments', 'Ouvre la liste HEL-Element', 'elements', 'URL', f"{SP}/Lists/HELElement/AllItems.aspx", True),
    ('typeselts', 'referentiels', 2, "Types d'éléments", 'Ouvre la liste HEL-Element Type', 'typeselements', 'URL', f"{SP}/Lists/HELElementType/AllItems.aspx", True),
    ('phases', 'referentiels', 3, 'Phases documentaires', 'Ouvre la liste Helora - Phases', 'phases', 'URL', f"{SP}/Lists/Helora%20%20Phases/AllItems.aspx", True),
    ('disc', 'referentiels', 4, 'Disciplines et techniques', 'Ouvre la liste correspondante', 'disciplines', 'URL', f"{SP}/Lists/Helora%20%20Disciplines%20et%20Techniques/AllItems.aspx", True),
    ('sites', 'referentiels', 5, 'Fiche des sites', 'Consulter et modifier un site', 'sites', 'SITES', '', True),
    ('bi', 'referentiels', 6, 'Tableaux de bord', '', 'pilotage', '', '', False),
    ('fact', 'referentiels', 7, 'Facturation', '', 'facturation', '', '', False),
]


def formulas_en():
    L_ = []
    L_.append('//=========== NoraH V3 — socle design (palette, icônes, boutons SVG, menu) ===========')
    def rec(P, V, nom):
        parts = []
        for k, v in P.items():
            parts.append(f'{k}: ColorValue("{v}")')
            parts.append(f'Hx{k}: "{v}"')
        for k, (r, g, b_, al) in V.items():
            parts.append(f'{k}: RGBA({r}, {g}, {b_}, {al})')
        parts.append('Transparent: RGBA(0, 0, 0, 0)')
        parts.append('VoileClair: RGBA(255, 255, 255, 0.14)')
        parts.append(f'Sombre: {"true" if nom == "PalSombre" else "false"}')
        return nom + ' = {\n  ' + ',\n  '.join(parts) + '\n};'
    L_.append(rec(PAL, VOILES['clair'], 'PalClair'))
    L_.append(rec(PAL_SOMBRE, VOILES['sombre'], 'PalSombre'))
    rows = ',\n  '.join('{k: %s, d: %s}' % (fx_str(k), fx_str(v)) for k, v in ICO.items())
    L_.append('IcoTab = Table(\n  ' + rows + '\n);')
    L_.append('IcoD(nom: Text): Text = LookUp(IcoTab, k = nom, d);')
    L_.append('IcoSvg(nom: Text, coul: Text, anim: Boolean): Text = "data:image/svg+xml;utf8," & EncodeUrl('
              "\"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='\" & coul & \"' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>\" & "
              f'If(anim, {fx_str(ICO_STYLE)}, "") & '
              "\"<path pathLength='1' d='\" & IcoD(nom) & \"'/></svg>\");")
    clic_st = ("<style>.k{stroke-dasharray:30;stroke-dashoffset:30;animation:d .16s .06s ease-out forwards}"
               ".c{stroke-dasharray:272;stroke-dashoffset:272;animation:d .18s ease-out forwards}@keyframes d{to{stroke-dashoffset:0}}"
               "@media (prefers-reduced-motion:reduce){.k,.c{animation:none;stroke-dashoffset:0}}</style>")
    ent_a = "<style>.i path{stroke-dasharray:1;stroke-dashoffset:1;animation:d .42s "
    ent_b = "ms cubic-bezier(.2,0,0,1) forwards}.c{stroke-dasharray:272;stroke-dashoffset:272;animation:d .34s "
    ent_c = "ms cubic-bezier(.2,0,0,1) forwards}.t{animation:f .2s "
    ent_d = ("ms both}@keyframes f{from{opacity:0}}@keyframes d{to{stroke-dashoffset:0}}"
             "@media (prefers-reduced-motion:reduce){.i path,.c,.t{animation:none;stroke-dashoffset:0}}</style>")
    L_.append(
        'TuileSvg(nom: Text, rang: Number, clic: Boolean, anim: Boolean, pret: Boolean, ci: Text, cc: Text, cg: Text): Text = With({r: rang * 40}, "data:image/svg+xml;utf8," & EncodeUrl('
        "\"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 320 144' fill='none' stroke-linecap='round' stroke-linejoin='round'>\" & "
        "If(!pret, "
        "\"<g transform='translate(24 20) scale(1.5)' stroke='\" & cg & \"' stroke-width='1.5'><path d='\" & IcoD(nom) & \"'/></g><path d='M24 128H296' stroke='\" & cg & \"' stroke-width='1.5' stroke-dasharray='2 6'/>\", "
        f'If(anim, If(clic, {fx_str(clic_st)}, {fx_str(ent_a)} & r & {fx_str(ent_b)} & (r + 120) & {fx_str(ent_c)} & (r + 380) & {fx_str(ent_d)}), "") & '
        "\"<g class='i' transform='translate(24 20) scale(1.5)' stroke='\" & ci & \"' stroke-width='1.5'><path \" & If(clic, \"\", \"pathLength='1' \") & \"d='\" & IcoD(nom) & \"'/></g>\" & "
        "If(clic, \"<path class='c' d='M24 128H272' stroke='\" & cc & \"' stroke-width='2.5'/><path d='M20 132l8-8' stroke='\" & cc & \"' stroke-width='1.5'/><path class='k' d='M278 128l6 6 12-13' stroke='\" & cc & \"' stroke-width='2.5'/>\", "
        "\"<path class='c' d='M24 128H296' stroke='\" & cc & \"' stroke-width='1.5'/><path class='t' d='M20 132l8-8M292 132l8-8' stroke='\" & cc & \"' stroke-width='1.5'/>\")) & "
        '"</svg>"));')
    rail_st = ("<style>.v{stroke-dasharray:24;stroke-dashoffset:24;animation:d .22s cubic-bezier(.2,0,0,1) forwards}"
               "@keyframes d{to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){.v{animation:none;stroke-dashoffset:0}}</style>")
    L_.append(
        'RailSvg(nom: Text, actif: Boolean, anim: Boolean, ci: Text, ca: Text, cc: Text): Text = "data:image/svg+xml;utf8," & EncodeUrl('
        "\"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 232 44' fill='none' stroke-linecap='round' stroke-linejoin='round'>\" & "
        f'If(anim && actif, {fx_str(rail_st)}, "") & '
        "If(actif, \"<path class='v' d='M6 10v24' stroke='\" & cc & \"' stroke-width='2'/><path d='M3 13l6-6M3 37l6-6' stroke='\" & cc & \"' stroke-width='1.5'/>\", \"\") & "
        "\"<g transform='translate(20 10)' stroke='\" & If(actif, ca, ci) & \"' stroke-width='1.5'><path d='\" & IcoD(nom) & \"'/></g></svg>\");")
    L_.append('IndiceLettre(n: Number): Text = If(n <= 26, Char(64 + n), Char(64 + Int((n - 1) / 26)) & Char(65 + Mod(n - 1, 26)));')
    secs = ',\n  '.join('{Cle: %s, Titre: %s, Ico: %s, Desc: %s, Ordre: %d}' % (fx_str(a), fx_str(b), fx_str(c), fx_str(d), i + 1)
                        for i, (a, b, c, d) in enumerate(SECTIONS))
    L_.append('MenuSections = Table(\n  ' + secs + '\n);')
    rows = ',\n  '.join('{Cle: %s, Sec: %s, Ordre: %d, Titre: %s, Desc: %s, Ico: %s, Cible: %s, Url: %s, Pret: %s}' % (
        fx_str(a), fx_str(b), c, fx_str(d), fx_str(e), fx_str(f), fx_str(g), fx_str(h), 'true' if i else 'false')
        for (a, b, c, d, e, f, g, h, i) in MENU)
    L_.append('MenuEntrees = Table(\n  ' + rows + '\n);')
    return '\n'.join(L_)


def build_formulas():
    old = open(f'{ROOT}/src/App.Formulas.fr.pfx').read().rstrip()
    # ajout d'un point-virgule double manquant éventuel en fin
    new_fr = to_fr(formulas_en())
    txt = old + '\n\n' + new_fr + '\n'
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(txt)
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(formulas_en())
    return txt

# ---------------------------------------------------------------- en-tête commun
def header(pfx, titre_fx, height=56, recherche=False, retour_menu=True):
    """Conteneur AutoLayout horizontal : sigle, NoraH, fil d'Ariane, (recherche), animations, accueil."""
    ch = []
    ch.append({f'{pfx}_imgSigle': C('Image@2.2.3', {
        'Image': '=HELORA_logo_sigle_neg', 'Height': '=32', 'Width': '=40', 'AlignInContainer': '=AlignInContainer.Center',
        'AccessibleLabel': '="Helora"', 'TabIndex': '=-1'})})
    ch.append({f'{pfx}_lblApp': C('Label@2.5.1', {
        'Text': '="NoraH"', 'Color': '=gPal.Blanc', 'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold',
        'Size': '=15', 'Height': f'={height}', 'Width': '=74', 'PaddingLeft': '=8'})})
    ch.append({f'{pfx}_lblFil': C('Label@2.5.1', {
        'Text': titre_fx, 'Color': '=gPal.SurMarque', 'Font': "=Font.'Segoe UI'", 'Size': '=11',
        'Height': f'={height}', 'FillPortions': '=1', 'LayoutMinWidth': '=200', 'Role': '=TextRole.Heading1',
        'Live': '=Live.Off'})})
    if recherche:
        ch.append({f'{pfx}_txtRecherche': C('Classic/TextInput@2.3.2', {
            'HintText': '="Code d\'un local, ex. CHJ/A/N00/001"', 'Default': '=""', 'Height': '=32', 'Width': '=300',
            'AlignInContainer': '=AlignInContainer.Center', 'Font': "=Font.'Segoe UI'", 'Size': '=11',
            'Fill': '=gPal.Surface', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Surface', 'HoverBorderColor': '=gPal.Accent',
            'FocusedBorderColor': '=gPal.Accent', 'FocusedBorderThickness': '=2', 'RadiusTopLeft': '=6', 'RadiusTopRight': '=6',
            'RadiusBottomLeft': '=6', 'RadiusBottomRight': '=6', 'PaddingLeft': '=10',
            'AccessibleLabel': '="Rechercher un local par son code"',
            'OnChange': '=If(Len(Self.Text) >= 3, Set(gRecherche, Self.Text); Navigate(Scr_Recherche, ScreenTransition.None))'})})
    def ibtn(n, ico, label, onsel, tip=None):
        return {f'{pfx}_{n}': C('Image@2.2.3', {
            'Image': f'=IcoSvg("{ico}", gPal.HxBlanc, gAnim)', 'Height': '=40', 'Width': '=40',
            'PaddingTop': '=9', 'PaddingBottom': '=9', 'PaddingLeft': '=9', 'PaddingRight': '=9',
            'AlignInContainer': '=AlignInContainer.Center', 'Fill': '=gPal.Transparent', 'HoverFill': '=gPal.VoileClair',
            'PressedFill': '=gPal.MarqueAppui', 'RadiusTopLeft': '=8', 'RadiusTopRight': '=8', 'RadiusBottomLeft': '=8',
            'RadiusBottomRight': '=8', 'FocusedBorderColor': '=gPal.Blanc', 'FocusedBorderThickness': '=2',
            'AccessibleLabel': f'="{label}"', 'Tooltip': f'="{tip or label}"', 'TabIndex': '=0', 'OnSelect': onsel})}
    ch.append(ibtn('btnAnim', 'animation', 'Animations activées ou désactivées',
                   '=Set(gAnim, !gAnim); Notify(If(gAnim, "Animations activées", "Animations réduites"), NotificationType.Information, 1500)',
                   'Activer ou réduire les animations'))
    ch.append(ibtn('btnTheme', 'theme', 'Thème clair ou sombre',
                   '=Set(gSombre, !gSombre); Set(gPal, If(gSombre, PalSombre, PalClair))', 'Basculer entre thème clair et sombre'))
    if retour_menu:
        ch.append(ibtn('btnAccueil', 'accueil', 'Accueil', '=Set(ViewPdf, false); Navigate(Scr_Menu, ScreenTransition.None)'))
    return {f'{pfx}_conEntete': C('GroupContainer@1.5.0', {
        'Fill': '=gPal.Marque', 'Height': f'={height}', 'Width': '=Parent.Width', 'FillPortions': '=0',
        'LayoutDirection': '=LayoutDirection.Horizontal', 'LayoutAlignItems': '=LayoutAlignItems.Center',
        'LayoutGap': '=8', 'PaddingLeft': '=16', 'PaddingRight': '=12', 'DropShadow': '=DropShadow.None',
        'RadiusTopLeft': '=0', 'RadiusTopRight': '=0', 'RadiusBottomLeft': '=0', 'RadiusBottomRight': '=0',
        'LayoutMinHeight': f'={height}'}, ch, 'AutoLayout')}


NAV = ('Switch(c.Cible, '
       '"RECHERCHE", Navigate(Scr_Recherche, ScreenTransition.None), '
       '"ISE", Navigate(Scr_ISE, ScreenTransition.None), '
       '"HELOISE", Navigate(Scr_Home, ScreenTransition.None), '
       '"IMPORT", Navigate(Scr_Import, ScreenTransition.None), '
       '"EXTINCTEURS", Navigate(Scr_SIPP_Extincteur, ScreenTransition.None), '
       '"PLANS", Navigate(Scr_Prisme, ScreenTransition.None, {varMode: false, mode: "Vues"}), '
       '"CONSTATS", Navigate(Scr_Constat, ScreenTransition.None), '
       '"ENCODAGE", Navigate(Scr_Entretien_Encodage, ScreenTransition.None), '
       '"FICHE_ENTRETIEN", Navigate(Scr_Entretien_constat, ScreenTransition.None), '
       '"PRISME", Navigate(Scr_Prisme, ScreenTransition.None, {varMode: true}), '
       '"MASSE", Navigate(Scr_Creation_Bulk, ScreenTransition.None), '
       '"DOCS_ESSAI", Navigate(Screen2, ScreenTransition.None), '
       '"SITES", Navigate(Screen1, ScreenTransition.None))')


def scr_menu():
    P = 'mnu'
    onvis = ('=UpdateContext({locClic: Blank()});\n'
             'If(IsBlank(gMenu), Set(gMenu, "locaux"));\n'
             'If(!gInit, Set(gAnim, true); Set(gSombre, false); Set(gPal, PalClair); Set(gInit, true));\n'
             'If(IsEmpty(colSites),\n'
             "    Concurrent(\n"
             "        ClearCollect(colPôles, 'Liste des pôles'),\n"
             "        ClearCollect(colSites, 'Liste des sites'),\n"
             "        ClearCollect(colBU, 'Helora - Business Units'),\n"
             "        ClearCollect(colPhase, 'Helora - Phases'),\n"
             "        ClearCollect(colTypeDocs, 'Helora - Types de documents'),\n"
             "        ClearCollect(colDiscAndTechniques, 'Helora - Disciplines et Techniques')\n"
             "    )\n)")
    sec_titre = '=LookUp(MenuSections, Cle = gMenu, Titre)'
    rail_tpl = [
        {f'{P}_rectRailFond': C('Rectangle@2.3.0', {
            'Fill': '=If(ThisItem.Cle = gMenu, gPal.Selection, gPal.Transparent)', 'Height': '=Parent.TemplateHeight',
            'Width': '=Parent.TemplateWidth', 'TabIndex': '=-1'})},
        {f'{P}_lblRail': C('Label@2.5.1', {
            'Text': '=ThisItem.Titre', 'X': '=56', 'Height': '=Parent.TemplateHeight', 'Width': '=Parent.TemplateWidth - 64',
            'Color': '=If(ThisItem.Cle = gMenu, gPal.AccentTexte, gPal.Encre)', 'Font': "=Font.'Segoe UI'", 'Size': '=11',
            'FontWeight': '=If(ThisItem.Cle = gMenu, FontWeight.Semibold, FontWeight.Normal)', 'TabIndex': '=-1'})},
        {f'{P}_imgRail': C('Image@2.2.3', {
            'Image': '=RailSvg(ThisItem.Ico, ThisItem.Cle = gMenu, gAnim, gPal.HxEncre2, gPal.HxAccentTexte, gPal.HxChaud)', 'Height': '=Parent.TemplateHeight',
            'Width': '=Parent.TemplateWidth', 'ImagePosition': '=ImagePosition.Fill', 'Fill': '=gPal.Transparent',
            'HoverFill': '=gPal.Voile', 'PressedFill': '=gPal.VoileAppui', 'FocusedBorderColor': '=gPal.Marque',
            'FocusedBorderThickness': '=3', 'AccessibleLabel': '=ThisItem.Titre & If(ThisItem.Cle = gMenu, ", section ouverte", "")',
            'TabIndex': '=0', 'OnSelect': '=Set(gMenu, ThisItem.Cle); UpdateContext({locClic: Blank()})'})},
    ]
    tile_tpl = [
        {f'{P}_imgTuileFond': C('Image@2.2.3', {
            'Height': '=144', 'Width': '=320', 'Fill': '=gPal.Surface', 'BorderColor': '=gPal.Trait', 'BorderThickness': '=1',
            'RadiusTopLeft': '=8', 'RadiusTopRight': '=8', 'RadiusBottomLeft': '=8', 'RadiusBottomRight': '=8', 'TabIndex': '=-1'})},
        {f'{P}_lblTuileTitre': C('Label@2.5.1', {
            'Text': '=ThisItem.Titre', 'X': '=24', 'Y': '=70', 'Height': '=26', 'Width': '=272', 'Color': '=If(ThisItem.Pret, gPal.Encre, gPal.Encre2)',
            'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold', 'Size': '=13', 'TabIndex': '=-1'})},
        {f'{P}_lblTuileDesc': C('Label@2.5.1', {
            'Text': '=If(ThisItem.Pret, ThisItem.Desc, "Module en préparation")', 'X': '=24', 'Y': '=94', 'Height': '=24', 'Width': '=272', 'Color': '=gPal.Encre2',
            'Font': "=Font.'Segoe UI'", 'Size': '=10', 'TabIndex': '=-1'})},
        {f'{P}_lblTuileEtat': C('Label@2.5.1', {
            'Text': '="En préparation"', 'X': '=184', 'Y': '=18', 'Height': '=24', 'Width': '=116', 'Align': '=Align.Right',
            'Color': '=gPal.Encre2', 'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold', 'Size': '=9',
            'Visible': '=!ThisItem.Pret', 'TabIndex': '=-1'})},
        {f'{P}_imgTuile': C('Image@2.2.3', {
            'Image': '=TuileSvg(ThisItem.Ico, ThisItem.Ordre, ThisItem.Cle = locClic, gAnim, ThisItem.Pret, gPal.HxPicto, gPal.HxChaud, gPal.HxEncre2)', 'Height': '=144', 'Width': '=320',
            'ImagePosition': '=ImagePosition.Fill', 'Fill': '=gPal.Transparent', 'HoverFill': '=gPal.Voile', 'PressedFill': '=gPal.VoileAppui',
            'BorderColor': '=gPal.Transparent', 'BorderThickness': '=1', 'HoverBorderColor': '=gPal.Accent',
            'RadiusTopLeft': '=8', 'RadiusTopRight': '=8', 'RadiusBottomLeft': '=8', 'RadiusBottomRight': '=8',
            'FocusedBorderColor': '=gPal.Marque', 'FocusedBorderThickness': '=3', 'TabIndex': '=If(ThisItem.Pret, 0, -1)',
            'DisplayMode': '=If(ThisItem.Pret, DisplayMode.Edit, DisplayMode.Disabled)', 'DisabledFill': '=gPal.Transparent',
            'DisabledBorderColor': '=gPal.Transparent',
            'AccessibleLabel': '=ThisItem.Titre & If(ThisItem.Pret, ". " & ThisItem.Desc, ", en préparation") & If(ThisItem.Cible = "URL", ". Ouvre SharePoint dans un nouvel onglet", "")',
            'Tooltip': '=If(ThisItem.Cible = "URL", "Ouvre SharePoint", "")',
            'OnSelect': ('=If(IsBlank(locClic),\n'
                         '    If(ThisItem.Cible = "URL",\n'
                         '        Launch(ThisItem.Url),\n'
                         '        UpdateContext({locClic: ThisItem.Cle})\n'
                         '    )\n'
                         ')')})},
    ]
    children = [
        header(P, '="Accueil  ›  " & ' + sec_titre[1:], recherche=True, retour_menu=False),
        {f'{P}_galRail': C('Gallery@2.15.0', {
            'Items': '=SortByColumns(MenuSections, "Ordre")', 'X': '=0', 'Y': '=56', 'Width': '=232', 'Height': '=Parent.Height - 56',
            'TemplateSize': '=44', 'TemplatePadding': '=0', 'Fill': '=gPal.Surface', 'BorderColor': '=gPal.Trait', 'BorderThickness': '=0',
            'ShowScrollbar': '=false', 'AccessibleLabel': '="Sections"', 'PaddingTop': '=12'}, rail_tpl, 'Vertical')},
        {f'{P}_rectRailBord': C('Rectangle@2.3.0', {'X': '=232', 'Y': '=56', 'Width': '=1', 'Height': '=Parent.Height - 56', 'Fill': '=gPal.Trait'})},
        {f'{P}_lblVersion': C('Label@2.5.1', {
            'Text': '="NoraH V3 · Helora BIM Support"', 'X': '=20', 'Y': '=Parent.Height - 40', 'Width': '=200', 'Height': '=28',
            'Color': '=gPal.Encre2', 'Font': "=Font.'Segoe UI'", 'Size': '=9'})},
        {f'{P}_lblTitre': C('Label@2.5.1', {
            'Text': sec_titre, 'X': '=264', 'Y': '=80', 'Width': '=760', 'Height': '=40', 'Color': '=gPal.Encre',
            'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold', 'Size': '=18', 'Role': '=TextRole.Heading1'})},
        {f'{P}_lblDesc': C('Label@2.5.1', {
            'Text': '=LookUp(MenuSections, Cle = gMenu, Desc)', 'X': '=264', 'Y': '=118', 'Width': '=760', 'Height': '=24',
            'Color': '=gPal.Encre2', 'Font': "=Font.'Segoe UI'", 'Size': '=11'})},
        {f'{P}_galTuiles': C('Gallery@2.15.0', {
            'Items': '=SortByColumns(Filter(MenuEntrees, Sec = gMenu), "Ordre")', 'X': '=264', 'Y': '=160',
            'Width': '=1008', 'Height': '=Parent.Height - 176', 'WrapCount': '=3', 'TemplateSize': '=160',
            'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'AccessibleLabel': '=LookUp(MenuSections, Cle = gMenu, Titre) & ", modules"',
            'Transition': '=Transition.None'}, tile_tpl, 'Vertical')},
        {f'{P}_tmrNav': C('Timer@2.1.0', {
            'Duration': '=If(gAnim, 180, 1)', 'Start': '=!IsBlank(locClic)', 'Visible': '=false', 'AutoStart': '=false',
            'OnTimerEnd': '=With({c: LookUp(MenuEntrees, Cle = locClic)}, UpdateContext({locClic: Blank()}); ' + NAV + ')'})},
    ]
    return emit_screen('Scr_Menu', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': onvis}, 'Children': children})


def scr_recherche():
    P = 'rch'
    def col(n, x, w, txt, bold=False):
        return {f'{P}_{n}': C('Label@2.5.1', {'Text': txt, 'X': f'={x}', 'Y': '=0', 'Width': f'={w}', 'Height': '=Parent.TemplateHeight',
                                              'Color': '=gPal.Encre', 'Font': "=Font.'Segoe UI'", 'Size': '=11',
                                              'FontWeight': '=FontWeight.Semibold' if bold else '=FontWeight.Normal', 'TabIndex': '=-1'})}
    loc_tpl = [
        col('lblLocTitre', 16, 190, '=ThisItem.Titre', True),
        col('lblLocNom', 210, 300, "=ThisItem.'Nom local'"),
        col('lblLocServ', 514, 300, '=ThisItem.Service'),
        col('lblLocSurf', 818, 90, '=If(IsBlank(ThisItem.Surface), "", Text(ThisItem.Surface) & " m²")'),
        {f'{P}_imgLocOuvrir': C('Image@2.2.3', {
            'Image': '=IcoSvg("suivant", gPal.HxPicto, false)', 'X': '=Parent.TemplateWidth - 48', 'Y': '=4', 'Width': '=36', 'Height': '=36',
            'PaddingTop': '=8', 'PaddingBottom': '=8', 'PaddingLeft': '=8', 'PaddingRight': '=8', 'TabIndex': '=-1'})},
        {f'{P}_rectLocSep': C('Rectangle@2.3.0', {'Y': '=Parent.TemplateHeight - 1', 'Height': '=1', 'Width': '=Parent.TemplateWidth', 'Fill': '=gPal.Trait'})},
        {f'{P}_imgLocCible': C('Image@2.2.3', {
            'Width': '=Parent.TemplateWidth', 'Height': '=Parent.TemplateHeight', 'Fill': '=gPal.Transparent', 'HoverFill': '=gPal.Voile',
            'PressedFill': '=gPal.VoileAppui', 'FocusedBorderColor': '=gPal.Marque', 'FocusedBorderThickness': '=3', 'TabIndex': '=0',
            'AccessibleLabel': '="Ouvrir le local " & ThisItem.Titre & " dans l\'inventaire"',
            'OnSelect': '=Set(gCtx, {Site: ThisItem.Site, Bloc: ThisItem.Bloc, Etage: ThisItem.Etage, Titre: ThisItem.Titre}); Navigate(Scr_ISE, ScreenTransition.None)'})},
    ]
    ext_tpl = [
        col('lblExtTitre', 16, 190, '=ThisItem.Titre', True),
        col('lblExtLocal', 210, 300, '=ThisItem.Local'),
        col('lblExtPer', 514, 220, '=If(IsBlank(ThisItem.\'Date de péremption\'), "", "Péremption : " & Text(ThisItem.\'Date de péremption\', "dd/mm/yyyy"))'),
        {f'{P}_rectExtSep': C('Rectangle@2.3.0', {'Y': '=Parent.TemplateHeight - 1', 'Height': '=1', 'Width': '=Parent.TemplateWidth', 'Fill': '=gPal.Trait'})},
    ]
    q = 'Len(gRecherche) >= 3'
    children = [
        header(P, '="Accueil  ›  Rechercher un local"'),
        {f'{P}_lblTitre': C('Label@2.5.1', {'Text': '="Rechercher par code"', 'X': '=32', 'Y': '=76', 'Width': '=600', 'Height': '=36',
                                             'Color': '=gPal.Encre', 'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold', 'Size': '=18',
                                             'Role': '=TextRole.Heading1'})},
        {f'{P}_txtCode': C('Classic/TextInput@2.3.2', {
            'Default': '=gRecherche', 'X': '=32', 'Y': '=120', 'Width': '=420', 'Height': '=40', 'Font': "=Font.'Segoe UI'", 'Size': '=12',
            'HintText': '="Début du code, ex. CHJ/A/N00"', 'BorderColor': '=gPal.Encre2', 'FocusedBorderColor': '=gPal.Marque',
            'FocusedBorderThickness': '=2', 'HoverBorderColor': '=gPal.Accent', 'Color': '=gPal.Encre', 'DelayOutput': '=true',
            'RadiusTopLeft': '=6', 'RadiusTopRight': '=6', 'RadiusBottomLeft': '=6', 'RadiusBottomRight': '=6', 'PaddingLeft': '=12',
            'AccessibleLabel': '="Code du local ou de l\'extincteur"', 'OnChange': '=Set(gRecherche, Trim(Self.Text))'})},
        {f'{P}_lblAide': C('Label@2.5.1', {
            'Text': '=If(' + q + ', CountRows(rch_galLocaux.AllItems) & " local(aux), " & CountRows(rch_galExt.AllItems) & " extincteur(s) dont le code commence par « " & gRecherche & " »", "Tapez au moins 3 caractères du code.")',
            'X': '=470', 'Y': '=120', 'Width': '=800', 'Height': '=40', 'Color': '=gPal.Encre2', 'Font': "=Font.'Segoe UI'", 'Size': '=11',
            'Live': '=Live.Polite'})},
        {f'{P}_lblLocaux': C('Label@2.5.1', {'Text': '="Locaux (HEL-ISE)"', 'X': '=32', 'Y': '=176', 'Width': '=600', 'Height': '=28',
                                              'Color': '=gPal.AccentTexte', 'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold', 'Size': '=12',
                                              'Role': '=TextRole.Heading2'})},
        {f'{P}_galLocaux': C('Gallery@2.15.0', {
            'Items': "=If(" + q + ", Filter('HEL-ISE', StartsWith(Titre, gRecherche)), Blank())", 'X': '=32', 'Y': '=208', 'Width': '=1302',
            'Height': '=300', 'TemplateSize': '=44', 'TemplatePadding': '=0', 'Fill': '=gPal.Surface', 'BorderColor': '=gPal.Trait',
            'BorderThickness': '=1', 'AccessibleLabel': '="Locaux trouvés"'}, loc_tpl, 'Vertical')},
        {f'{P}_lblExt': C('Label@2.5.1', {'Text': '="Extincteurs"', 'X': '=32', 'Y': '=520', 'Width': '=600', 'Height': '=28',
                                           'Color': '=gPal.AccentTexte', 'Font': "=Font.'Segoe UI'", 'FontWeight': '=FontWeight.Semibold', 'Size': '=12',
                                           'Role': '=TextRole.Heading2'})},
        {f'{P}_galExt': C('Gallery@2.15.0', {
            'Items': "=If(" + q + ", Filter('Helora - Extincteurs', StartsWith(Titre, gRecherche)), Blank())", 'X': '=32', 'Y': '=552',
            'Width': '=1302', 'Height': '=188', 'TemplateSize': '=40', 'TemplatePadding': '=0', 'Fill': '=gPal.Surface',
            'BorderColor': '=gPal.Trait', 'BorderThickness': '=1', 'AccessibleLabel': '="Extincteurs trouvés"'}, ext_tpl, 'Vertical')},
    ]
    return emit_screen('Scr_Recherche', {'Properties': {'Fill': '=gPal.Fond'}, 'Children': children})
