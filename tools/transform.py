"""Transforme les écrans V2 en V3 : en-tête commun, palette gPal, icônes SVG, navigation, correctifs, français."""
import re, os, sys, copy, json, glob
import yaml
sys.path.insert(0, os.path.dirname(__file__))
from build import load, emit_screen, header, C, L, OUT, ROOT
from design import CLASSIC, CLASSIC_LABEL

MENUS = {'Scr_Select': None, 'Scr_Intendance': 'entretien', 'Scr_SIPP_Main': 'incendie', 'Scr_Entretien choix': 'entretien',
         'Scr_BioTech_Choix': 'entretien', 'Scr_Select_Building_info_modeling': 'documents',
         'Scr_Select_File_Type_management': 'documents'}
SCREENS = {  # nom: (préfixe, fil d'Ariane, type d'en-tête)
    'Scr_ISE': ('ise', 'Locaux  ›  Inventaire des locaux', 'A'),
    'Scr_SIPP_Extincteur': ('ext', 'Sécurité incendie  ›  Extincteurs', 'A'),
    'Scr_Doc_Mngt': ('doc', 'Locaux  ›  Documents du local', 'A'),
    'Scr_Prisme': ('prs', 'Documents et BIM  ›  PRISME', 'A'),
    'Scr_Constat': ('cst', 'Entretien et technique  ›  Constats', 'A'),
    'Scr_Entretien_Encodage': ('enc', 'Entretien et technique  ›  Encodage', 'A'),
    'Scr_Entretien_constat': ('ent', "Entretien et technique  ›  Fiche d'entretien", 'A'),
    'Screen1': ('sit', 'Référentiels  ›  Fiche des sites', 'A'),
    'Screen2': ('dcs', 'Documents et BIM  ›  Documents et indices (essai)', 'A'),
    'Scr_Import': ('imp', 'Locaux  ›  Mise à jour des locaux (TETRIS)', 'B'),
    'Scr_Creation_Bulk': ('blk', 'Documents et BIM  ›  Création en masse (TETRIS)', 'B'),
    'Scr_Home': ('hel', 'Locaux  ›  Demande de modification  ›  Choix du site', 'B'),
    'Scr_modification': ('mod', 'Locaux  ›  Demande de modification  ›  Locaux à modifier', 'B'),
    'Scr_Loading': ('lod', 'Locaux  ›  Demande de modification  ›  Enregistrement', 'B'),
    'SCR_chargement Data Base': ('chg', 'Locaux  ›  Demande de modification  ›  Chargement', 'B'),
    'Scr_Preview': ('pre', '', 'C'),
}
FILE = lambda n: f"{ROOT}/src/screens/{re.sub(r'[^\w-]+', '_', n)}.pa.yaml"

TXT = {'"Nora"': 'Appli.Nom', '"Inventory Site Exploitation"': '"Inventaire des locaux"',
       '"Inventory Site Exploitation change"': '"Inventaire des locaux · modification"', '"Helo-ise"': '"Heloise"',
       '"Upload"': '"Téléverser"', '"Update"': '"Mettre à jour"', '"Reset"': '"Réinitialiser"', '"Refresh"': '"Actualiser"',
       '"Load"': '"Charger"', '"Project"': '"Projet"', '"User :"': '"Utilisateur :"', '"collect"': '"Collecter"',
       '"LvL"': '"Étage"', '"Reporting"': '"Rapports"', '"Survey | En construction"': '"En préparation"'}
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿️‍⭐⬆⬇⤴⤵⏩-⏺❌✅]')
NAVRE = re.compile(r"Navigate\(\s*('Scr_Entretien choix'|Scr_Select_Building_info_modeling|Scr_Select_File_Type_management|Scr_Select|Scr_Intendance|Scr_SIPP_Main|Scr_BioTech_Choix)\s*(,[^()]*(\([^()]*\))?[^()]*)?\)")
THEME = {'Primary': 'Marque', 'Darker10': 'MarqueSurvol', 'Darker20': 'MarqueSurvol', 'Darker30': 'Accent', 'Darker40': 'MarqueAppui',
         'Darker50': 'MarqueAppui', 'Darker60': 'MarqueAppui', 'Darker70': 'MarqueAppui',
         'Lighter10': 'Selection', 'Lighter20': 'Selection', 'Lighter30': 'Selection', 'Lighter40': 'Selection', 'Lighter50': 'Selection',
         'Lighter60': 'Fond', 'Lighter70': 'Fond', 'Lighter80': 'Fond'}
TXTPROPS = ('FontColor', 'Color', 'HoverColor', 'PressedColor', 'DisabledColor')
stats = {}


def st(k, n=1):
    stats[k] = stats.get(k, 0) + n


def nearest(r, g, b, prop):
    txt = prop in TXTPROPS
    if r >= 240 and g >= 240 and b >= 240:
        return 'Blanc' if txt else 'Surface'
    mx, mn = max(r, g, b), min(r, g, b)
    if mx - mn < 24:  # gris
        lum = (r + g + b) / 3
        if lum < 90:
            return 'Encre'
        if lum < 170:
            return 'Encre2'
        return 'Trait' if not txt else 'Encre2'
    cands = {'Marque': (4, 69, 80), 'Accent': (0, 158, 153), 'Selection': (230, 244, 243), 'Fond': (214, 221, 224),
             'Danger': (215, 58, 60), 'Succes': (30, 123, 74), 'MarqueNavy': (9, 33, 98)}
    best, bd = None, 1e9
    for k, (a, b2, c) in cands.items():
        d = ((r - a) ** 2 + (g - b2) ** 2 + (b - c) ** 2) ** .5
        if d < bd:
            best, bd = k, d
    if bd < 55:
        return 'Marque' if best == 'MarqueNavy' else best
    return None


def recolor(prop, v):
    if not isinstance(v, str):
        return v
    def th(m):
        k = m.group(1)
        if k == 'PrimaryForeground':
            st('theme')
            return 'gPal.' + ('Blanc' if prop in TXTPROPS else 'Surface')
        if k in THEME:
            st('theme')
            return 'gPal.' + THEME[k]
        return m.group(0)
    v = re.sub(r"App\.Theme\.Colors\.(\w+)", th, v)
    named = {'Red': 'Danger', 'Green': 'Succes', 'Black': 'Encre', 'Orange': 'Alerte', 'Yellow': 'Alerte', 'Gold': 'Alerte',
             'Gray': 'Encre2', 'Grey': 'Encre2', 'DarkGray': 'Encre2', 'LightGray': 'Trait', 'Transparent': 'Transparent',
             'DarkGreen': 'Succes', 'DarkRed': 'Danger'}
    def cn(m):
        k = m.group(1)
        if k == 'White':
            st('named')
            return 'gPal.' + ('Blanc' if prop in TXTPROPS else 'Surface')
        if k in named:
            st('named')
            return 'gPal.' + named[k]
        return m.group(0)
    v = re.sub(r"\bColor\.(\w+)", cn, v)
    def rg(m):
        r, g, b, a = [float(x) for x in re.split(r'\s*,\s*', m.group(1))]
        if a == 0:
            st('rgba')
            return 'gPal.Transparent'
        k = nearest(r, g, b, prop)
        if not k:
            return m.group(0)
        st('rgba')
        return 'gPal.' + k if a >= 0.999 else f'ColorValue(gPal.Hx{k} & "{round(a * 255):02X}")'
    v = re.sub(r"RGBA\(\s*([\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+)\s*\)", rg, v)
    return v


def walk(node, parent=None):
    for i, ch in enumerate(node.get('Children') or []):
        (n, s), = ch.items()
        yield n, s, node, i
        yield from walk(s, node)


def icon_to_image(name, spec, keep_onselect=True):
    p = spec.get('Properties') or {}
    ic = (p.get('Icon') or '').strip()
    m = re.fullmatch(r'=Icon\.(\w+)', ic)
    if not m or m.group(1) not in CLASSIC:
        return None
    nom = CLASSIC[m.group(1)]
    col = recolor('Color', p.get('Color', '=gPal.Picto'))
    hx = 'gPal.HxBlanc' if 'Blanc' in col or 'Surface' in col else 'gPal.HxPicto'
    has_sel = bool((p.get('OnSelect') or '').strip().strip('='))
    w = p.get('Width', '=64'); h = p.get('Height', '=64')
    np_ = {}
    for k in ('X', 'Y', 'Width', 'Height', 'Visible', 'DisplayMode', 'Tooltip', 'AlignInContainer', 'FillPortions', 'LayoutMinWidth',
              'LayoutMinHeight'):
        if k in p:
            np_[k] = p[k]
    np_['Image'] = f'=IcoSvg("{nom}", {hx}, gAnim)'
    pad = '=Min(Self.Width, Self.Height) * 0.22'
    for k in ('PaddingTop', 'PaddingBottom', 'PaddingLeft', 'PaddingRight'):
        np_[k] = pad
    np_['Fill'] = '=gPal.Transparent'
    lab = (p.get('AccessibleLabel') or '').strip()
    if not lab or lab == '=':
        lab = f'="{CLASSIC_LABEL.get(nom, nom.capitalize())}"'
    np_['AccessibleLabel'] = lab
    if has_sel and keep_onselect:
        np_['OnSelect'] = p['OnSelect']
        np_.update({'HoverFill': '=gPal.VoileClair' if hx == 'gPal.HxBlanc' else '=gPal.Voile',
                    'PressedFill': '=gPal.VoileAppui', 'RadiusTopLeft': '=8', 'RadiusTopRight': '=8',
                    'RadiusBottomLeft': '=8', 'RadiusBottomRight': '=8', 'FocusedBorderColor': '=gPal.Focus',
                    'FocusedBorderThickness': '=3', 'TabIndex': '=0'})
        if 'Tooltip' not in np_:
            np_['Tooltip'] = lab
    else:
        np_['TabIndex'] = '=-1'
    st('icones')
    return {'Control': 'Image@2.2.3', 'Properties': np_}


LABELS = {'Ic_Expand': '=If(ViewPdf, "Réduire l\'aperçu PDF", "Agrandir l\'aperçu PDF")',
          'Image19': '="Ouvrir la pièce jointe de cet indice"', 'NewQR': '="QR code du local"'}


def is_home(spec):
    p = spec.get('Properties') or {}
    return (p.get('Icon') or '').strip() == '=Icon.Home'


SECS = {'Locaux': 'locaux', 'Sécurité incendie': 'incendie', 'Entretien et technique': 'entretien', 'Documents et BIM': 'documents',
        'Référentiels': 'referentiels'}


def transform(sname):
    pfx, fil, typ = SCREENS[sname]
    sec = SECS.get(fil.split('  ›  ')[0])
    d = load(FILE(sname))
    (sn, sp), = d['Screens'].items()
    assert sn == sname
    sp.setdefault('Properties', {})
    # ---- correctifs fiabilité
    fix = load(f'{ROOT}/rounds/T2/fiabilite_formules.yaml').get(sname) or {}
    applied = []
    ctrl_index = {n: s for n, s, _, _ in walk(sp)}
    for cname, props in fix.items():
        if isinstance(props, str):
            sp['Properties'][cname] = props; applied.append(f'{sname}.{cname}'); continue
        if cname not in ctrl_index:
            applied.append(f'!! {cname} absent'); continue
        ctrl_index[cname].setdefault('Properties', {}).update(props)
        applied.extend(f'{cname}.{k}' for k in props)
    # ---- parcours des contrôles
    to_remove = []
    for n, s, parent, i in list(walk(sp)):
        p = s.get('Properties') or {}
        ctl = s.get('Control', '')
        if ctl.startswith('Classic/Icon'):
            if is_home(s) and typ in ('A', 'B'):
                to_remove.append((parent, n)); st('accueil_retire'); continue
            img = icon_to_image(n, s)
            if img:
                s.clear(); s.update(img); p = s['Properties']
        for k in list(p.keys()):
            v = p[k]
            if not isinstance(v, str):
                continue
            v2 = recolor(k, v)
            if k in ('Text', 'HintText', 'Tooltip', 'AccessibleLabel', 'OnSelect', 'OnSuccess', 'OnVisible', 'OnChange') or 'Notify' in v2:
                for a, b in TXT.items():
                    if v2.strip() == '=' + a:
                        v2 = '=' + b; st('trad')
                if EMOJI.search(v2):
                    v2 = EMOJI.sub('', v2); st('emoji')
            if 'Navigate(' in v2:
                def nav(m):
                    scr = m.group(1).strip("'")
                    sec = MENUS.get(scr)
                    st('nav')
                    return (f'Set(gMenu, "{sec}"); ' if sec else '') + 'Navigate(Scr_Menu, ScreenTransition.None)'
                v2 = NAVRE.sub(nav, v2)
            if k == 'Font' and re.search(r"Lato|Georgia|Arial|Open Sans", v2):
                v2 = "=Font.'Segoe UI'"; st('police')
            if k == 'Size' and v2.strip() in ('=8', '=9'):
                v2 = '=10'; st('taille')
            p[k] = v2
        if s.get('Control', '').startswith('Classic/Icon') and 'Color' not in p:
            p['Color'] = '=gPal.Picto'; st('icone_couleur')
        if s.get('Control', '').startswith(('Image@', 'Classic/Icon')) and (p.get('OnSelect') or '').strip() not in ('', '='):
            lab = (p.get('AccessibleLabel') or '').strip()
            if lab in ('', '='):
                if (p.get('OnSelect') or '').strip().replace(' ', '') == '=Select(Parent)':
                    p['TabIndex'] = '=-1'
                else:
                    p['AccessibleLabel'] = LABELS.get(n, p.get('Tooltip') or f'="{n}"'); st('libelle')
        if 'FocusedBorderColor' in p and 'gPal.Marque' in str(p['FocusedBorderColor']):
            p['FocusedBorderColor'] = '=gPal.Focus'
        # lisibilité en thème sombre
        if ctl.startswith('Text@') and 'FontColor' not in p:
            p['FontColor'] = '=gPal.Encre'; st('fontcolor')
        if ctl.startswith('Label@') and 'Color' not in p:
            p['Color'] = '=gPal.Encre'; st('color')
    for parent, n in to_remove:
        parent['Children'] = [c for c in parent['Children'] if list(c.keys())[0] != n]
    # ---- textes spécifiques
    txt = yaml.dump(sp, allow_unicode=True)  # non utilisé, simple contrôle
    def replace_all(old, new):
        cnt = 0
        for n, s, _, _ in walk(sp):
            for k, v in (s.get('Properties') or {}).items():
                if isinstance(v, str) and old in v:
                    s['Properties'][k] = v.replace(old, new); cnt += 1
        for k, v in sp['Properties'].items():
            if isinstance(v, str) and old in v:
                sp['Properties'][k] = v.replace(old, new); cnt += 1
        return cnt
    if sname == 'Scr_Prisme':
        st('po1', replace_all("Distinct(Filter(colSites, Pôle.Value = \"PO1\"),'nom complèt')", "Distinct(colSites, 'nom complèt')"))
    if sname == 'Scr_SIPP_Extincteur':
        # Ic_Mail : galerie renommée et fonction .NET inexistante en Power Fx (48 erreurs héritées de la V2)
        st('mail_ext', replace_all('Gal_Extincteurs.AllItems', 'G_extincteurs.AllItems') + replace_all('Uri.EscapeDataString(', 'EncodeUrl('))
        # Colonnes Firme et Capture absentes de la liste SharePoint (vérifié par l'API) : la carte Firme est retirée,
        # la photo passe sur la colonne image « Picture ».
        for n, s_, parent, i in list(walk(sp)):
            if n == 'Firme_DataCard1':
                parent['Children'] = [c for c in parent['Children'] if list(c.keys())[0] != n]
                st('firme_retiree')
            elif n == 'Capture_DataCard1':
                s_['Properties'].update({'DataField': '="Picture"', 'Default': '=ThisItem.Picture', 'DisplayName': '="Photo"'})
                st('photo_picture')
            elif n == 'Image12':
                s_['Properties']['Image'] = '=ThisItem.Picture'
    if sname == 'Scr_Creation_Bulk':
        # R5 : bouton d'essai en double (collecte dans « Test »), retiré
        for n, s_, parent, i in list(walk(sp)):
            if n == 'ButtonCanvas6_4':
                parent['Children'] = [c for c in parent['Children'] if list(c.keys())[0] != n]
                st('essai_retire')
                break
    if sname == 'Scr_Preview':
        st('mail', replace_all("vos modifications en attente d'approbation SIPP.<br><br> Un mail de confirmation vous sera envoyé dès approbation de cette dernière.",
                               "le récapitulatif de vos modifications, enregistrées dans l'inventaire des locaux HEL-ISE."))
    if sname == 'Scr_ISE':
        ov = sp['Properties'].get('OnVisible', '=').strip()[1:]
        sp['Properties']['OnVisible'] = ('=If(IsBlank(gCtx.Titre),\n    ' + ov.strip().rstrip(';') + '; Set(gSelTitre, Blank()),\n'
                                         '    Reset(Dropdown_Pole); Reset(Dropdown_Site); Reset(Dropdown_Bloc); Reset(Dropdown_Etage);\n'
                                         '    UpdateContext({varPole: gCtx.Pole, varSite: gCtx.Site, varBloc: gCtx.Bloc, varEtage: gCtx.Etage});\n'
                                         '    Set(gSelTitre, gCtx.Titre); Set(gCtx, Patch(gCtx, {Titre: Blank()}))\n)')
        for n, s, _, _ in walk(sp):
            if n == 'G_room':
                s['Properties']['Default'] = "=If(IsBlank(gSelTitre), {}, LookUp('HEL-ISE', Titre = gSelTitre))"
    if sname == 'Scr_Prisme':
        # l'ancien bandeau « HELORA · PRISME » devient un simple titre de page (le nouvel en-tête porte déjà la marque)
        for n, s, parent, i in list(walk(sp)):
            if n == 'HeaderContainer2':
                s['Properties'].update({'Fill': '=gPal.Fond', 'PaddingLeft': '=4', 'PaddingTop': '=0', 'PaddingBottom': '=0'})
                s['Children'] = [c for c in s['Children'] if list(c.keys())[0] not in ('Image7_9', 'TextCanvas6_19')]
            if n == 'TextCanvas6_18':
                s['Properties'].update({'Text': '="PRISME · plans et documents diffusés"', 'Size': '=20', 'Color': '=gPal.Encre',
                                        'Fill': '=gPal.Fond', 'Align': '=Align.Left', 'VerticalAlign': '=VerticalAlign.Middle',
                                        'LayoutMinWidth': '=200'})
                st('bandeau')
    # ---- pictos blancs posés sur un fond clair : couleur de pictogramme
    CLAIRS = ('=gPal.Fond', '=gPal.Surface', '=gPal.Selection', '=gPal.Blanc', '=Color.White')
    def pictos(node, fond):
        for item in node.get('Children') or []:
            (n, s), = item.items()
            pr = s.get('Properties') or {}
            f = (pr.get('TemplateFill') or pr.get('Fill') or '').strip() if s.get('Control', '').startswith(('GroupContainer', 'Gallery')) else ''
            f = f if f and f != '=gPal.Transparent' else fond
            if s.get('Control', '').startswith('Image@') and 'gPal.HxBlanc' in str(pr.get('Image', '')) and fond in CLAIRS:
                pr['Image'] = pr['Image'].replace('gPal.HxBlanc', 'gPal.HxPicto'); st('picto_clair')
            # texte blanc posé sur un fond clair (en-têtes de tableaux hérités de la V2) : encre secondaire
            own = (pr.get('Fill') or '').strip()
            if s.get('Control', '').startswith(('Text@', 'Label@', 'ModernText@')) and fond in CLAIRS and own in ('', '=gPal.Transparent', '=gPal.Fond', '=gPal.Surface', '=gPal.Selection'):
                for k in ('FontColor', 'Color'):
                    if (pr.get(k) or '').strip() == '=gPal.Blanc':
                        pr[k] = '=gPal.Encre2'; st('texte_clair')
            pictos(s, f)
    pictos(sp, '')
    # ---- fond d'écran
    sp['Properties']['Fill'] = '=gPal.Fond'
    # ---- en-tête
    if typ in ('A', 'B'):
        hdr_name, hdr = list(header(pfx, f'="Accueil  ›  {fil}"', sec=sec).items())[0]
        kids = sp.get('Children') or []
        if typ == 'A':
            first, fs = list(kids[0].items())[0] if kids else (None, None)
            if sname == 'Screen1':
                for n, s, parent, i in list(walk(sp)):
                    if n == 'HeaderContainer1':
                        parent['Children'] = [c for c in parent['Children'] if list(c.keys())[0] != n]
                        break
            if fs and fs.get('Control', '').startswith('GroupContainer') and str(fs['Properties'].get('Height', '')).strip() == '=Parent.Height':
                fs['Properties']['Y'] = '=56'
                fs['Properties']['Height'] = '=Parent.Height - 56'
            else:
                for c in kids:
                    (n, s), = c.items()
                    y = str((s.get('Properties') or {}).get('Y', '=0')).strip()
                    if re.fullmatch(r'=\d+', y) and int(y[1:]) < 56:
                        s['Properties']['Y'] = '=72'
            hdr['Properties']['Width'] = '=Parent.Width'
            sp['Children'] = [{hdr_name: hdr}] + kids
        else:
            for idx, c in enumerate(kids):
                (n, s), = c.items()
                pr = s.get('Properties') or {}
                if s.get('Control', '').startswith('GroupContainer') and str(pr.get('Y', '=0')).strip() in ('=0', '') and \
                        re.fullmatch(r'=(\d+)', str(pr.get('Height', '')).strip()) and int(str(pr['Height']).strip()[1:]) <= 80:
                    h = int(str(pr['Height']).strip()[1:])
                    # boutons d'action de l'ancien en-tête (hors accueil) conservés dans le nouveau
                    extra = []
                    for n2, s2, _, _ in walk(s):
                        if s2.get('Control') == 'Image@2.2.3' and (s2.get('Properties') or {}).get('OnSelect') and \
                                'Navigate(Scr_Menu' not in s2['Properties']['OnSelect']:
                            s2['Properties'].pop('X', None); s2['Properties'].pop('Y', None)
                            s2['Properties'].update({'Width': '=40', 'Height': '=40', 'AlignInContainer': '=AlignInContainer.Center',
                                                     'Image': s2['Properties']['Image'].replace('gPal.HxPicto', 'gPal.HxBlanc'),
                                                     'HoverFill': '=gPal.VoileClair', 'FocusedBorderColor': '=gPal.Blanc'})
                            extra.append({n2: s2})
                    hh = list(header(pfx, f'="Accueil  ›  {fil}"', height=h, sec=sec).items())[0][1]
                    hh['Properties']['Width'] = '=Parent.Width'
                    hch = hh['Children']
                    hh['Children'] = hch[:3] + extra + hch[3:]
                    kids[idx] = {n: hh}  # même nom de conteneur : les références restent valides
                    break
            else:
                sp['Children'] = [{hdr_name: hdr}] + kids
    out = emit_screen(sname, sp)
    yaml.load(out, Loader=L)
    open(f"{OUT}/screens/{re.sub(r'[^\w-]+', '_', sname)}.pa.yaml", 'w').write(out)
    return applied


if __name__ == '__main__':
    rep = {}
    for s in SCREENS:
        stats.clear()
        a = transform(s)
        rep[s] = {'stats': dict(stats), 'correctifs': a}
        print(f"{s:28s} {json.dumps(stats, ensure_ascii=False)}  correctifs:{len(a)}")
    json.dump(rep, open(f'{OUT}/rapport_transformation.json', 'w'), ensure_ascii=False, indent=1)
