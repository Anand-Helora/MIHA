"""MIHA, feuille blanche : App.Formulas et écrans d'après la maquette (proposition 5).

Sorties dans /home/claude/norah/v4 :
  App.Formulas.en.pfx / .fr.pfx, App.OnStart.fr.pfx, screens/<Ecran>.yaml (YAML à coller dans Studio, en-US).
Les dessins fixes (page de garde, sigle, pictogrammes des pôles) sont calculés ici et rangés en texte déjà encodé.
"""
import os, sys, json, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from build import emit_screen as _emit_screen, C, fx_str, ICO_STYLE

# Propriétés refusées au collage par Studio (PA2108, 08/12) : on les retire avant d'écrire l'écran.
NON_PRISES = {
    'Rectangle@': {'RadiusTopLeft', 'RadiusTopRight', 'RadiusBottomLeft', 'RadiusBottomRight', 'HoverBorderColor'},
    'Label@': {'AccessibleLabel'},
    'Classic/DropDown@': {'Value'},  # sans Value, la liste affiche sa seule colonne texte (Bloc)
}


def _nettoie(enfants):
    for item in enfants or []:
        for ctl in item.values():
            for prefixe, refus in NON_PRISES.items():
                if ctl.get('Control', '').startswith(prefixe):
                    for k in refus:
                        ctl['Properties'].pop(k, None)
            _nettoie(ctl.get('Children'))


# Dans Studio, le dernier enfant est au premier plan : un rectangle cliquable suivi de son texte et de son
# pictogramme ne reçoit pas le clic posé sur eux (constaté en aperçu, 08/12). On remonte donc chaque zone
# cliquable au-dessus des éléments qu'elle contient ; son aspect (fond, bordure) reste dessous.
SURVOL = '=If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))'
APPUI = '=If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))'


def _nombre(v):
    try:
        return float(str(v).lstrip('='))
    except (TypeError, ValueError):
        return None


def _dedans(zone, ctl):
    """Vrai si ctl tient dans la hauteur de la zone (seules les ordonnées sont sûres : les largeurs sont souvent calculées)."""
    p = ctl['Properties']
    y0, h0 = _nombre(zone.get('Y')), _nombre(zone.get('Height'))
    y, h = _nombre(p.get('Y', '=0')), _nombre(p.get('Height', '=0'))
    if None in (y0, h0, y, h) or 'OnSelect' in p:
        return False
    return y0 - 8 <= y and y + h <= y0 + h0 + 8  # 8 px de marge : le nom de l'appli déborde du bouton de marque


def _premier_plan(enfants, noms):
    if not enfants:
        return
    for item in enfants:
        for ctl in item.values():
            _premier_plan(ctl.get('Children'), noms)
    i = 0
    while i < len(enfants):
        (nom, ctl), = enfants[i].items()
        p = ctl['Properties']
        if ctl['Control'].startswith('Rectangle@') and 'OnSelect' in p:
            j = i + 1
            while j < len(enfants) and _dedans(p, list(enfants[j].values())[0]):
                j += 1
            if j > i + 1:
                fond = {k: v for k, v in p.items() if k in ('X', 'Y', 'Width', 'Height', 'Fill', 'BorderColor', 'BorderThickness', 'BorderStyle', 'Visible')}
                garde_fond = fond.get('Fill', '=gPal.Transparent') != '=gPal.Transparent' or _nombre(fond.get('BorderThickness', '=0')) not in (None, 0.0) \
                    or (fond.get('BorderThickness') and _nombre(fond['BorderThickness']) is None)
                clic = dict(p, Fill='=gPal.Transparent', HoverFill=SURVOL, PressedFill=APPUI, BorderThickness='=0')
                clic.pop('BorderColor', None); clic.pop('BorderStyle', None)
                ctl['Properties'] = clic
                enfants.insert(j - 1, enfants.pop(i))  # après pop, l'élément j est passé en j - 1
                suivant = j
                if garde_fond:
                    nf = nom.replace('_btn', '_fond', 1).replace('_rect', '_fond', 1)
                    if nf == nom or nf in noms:
                        nf = nom + 'Fond'
                    noms.add(nf)
                    enfants.insert(i, {nf: C('Rectangle@2.3.0', fond)})
                    suivant += 1
                i = suivant
                continue
        i += 1


def _tous_noms(enfants, acc):
    for item in enfants or []:
        for n, c in item.items():
            acc.add(n)
            _tous_noms(c.get('Children'), acc)
    return acc


def emit_screen(nom, ecran):
    _nettoie(ecran.get('Children'))
    _premier_plan(ecran.get('Children'), _tous_noms(ecran.get('Children'), set()))
    return _emit_screen(nom, ecran)
from design import PAL, PAL_SOMBRE, VOILES, ICO
from fx_fr import to_fr

ROOT = '/home/claude/norah'
OUT = f'{ROOT}/v4'
os.makedirs(f'{OUT}/screens', exist_ok=True)
FONT = "=Font.'Segoe UI'"
W, H = 1366, 768

# ---------------------------------------------------------------- palette (sombre = maquette)
EXTRA_SOMBRE = {'Survol': '#1B2F32', 'Actif': '#173A3C', 'TraitFort': '#3A5457', 'Ligne': '#1E3134', 'Bouton': '#5E7C7F', 'Discret': '#4A6166'}
EXTRA_CLAIR = {'Survol': '#EAF1F1', 'Actif': '#E6F4F3',   # T25 AP-18 : Actif clair #E6F4F3 (accent 4,45 -> 4,60:1)
               'TraitFort': '#A9BCBE', 'Ligne': '#E3EAEB', 'Bouton': '#8DA3A6', 'Discret': '#8DA3A6'}


def urlsvg(svg):
    return 'data:image/svg+xml;utf8,' + urllib.parse.quote(svg, safe="/:=;,' ")


# ---------------------------------------------------------------- dessins fixes
def garde_svg():
    cx, cy = 869, 383
    F = "font-family='Segoe UI, system-ui, sans-serif'"
    M = [('Locaux', '#3D8FD6', '#2D6FB0', '#6AAEE6', '#FFFFFF', ICO['locaux']),
         ('Sécurité incendie', '#E2544A', '#B83E36', '#F08A80', '#FFFFFF', ICO['extincteur']),
         ('Entretien', '#E9B23A', '#C9921F', '#F5CC6E', '#5A3A0A', ICO['entretien']),
         ('Maintenance', '#8E9AA4', '#6E7A84', '#B5BFC7', '#FFFFFF', ICO['maintenance']),
         ('Environnement', '#4DAF62', '#3B8F4E', '#7CC98B', '#FFFFFF', ICO['environnement'])]
    liens = pts = objets = ''
    for i, m in enumerate(M):
        ox, top = 1160, 46 + i * 138
        oy, px, ex = top + 40, 951, ox - 48
        path = f'M{px} {cy}C{px + 60} {cy} {ex - 90} {oy} {ex} {oy}'
        liens += f"<path class='l' style='animation-delay:{0.9 + i * 0.15:.2f}s' d='{path}' stroke='#3B6E74' stroke-width='1.5' stroke-dasharray='3 6' fill='none'/>"
        od = ['58', '38', '30', '46', '62'][i] + '%'
        pts += (f"<circle class='p' r='6' fill='{m[1]}' style='offset-path:path(\"{path}\");offset-distance:{od};"
                f"animation-delay:{1.15 + i * 0.15:.2f}s'/>")
        objets += (f"<g class='b' style='animation-delay:{1.0 + i * 0.15:.2f}s'>"
                   f"<rect x='{ox - 48}' y='{top}' width='96' height='13' rx='4' fill='{m[2]}'/>"
                   f"<rect x='{ox - 15}' y='{top + 4}' width='30' height='4' rx='2' fill='#000000' fill-opacity='.28'/>"
                   f"<path d='M{ox - 43} {top + 13}h86l-3 66h-80z' fill='{m[1]}'/>"
                   f"<rect x='{ox - 29}' y='{top + 24}' width='58' height='46' rx='6' fill='{m[3]}'/>"
                   f"<g transform='translate({ox - 19.2:.1f} {top + 27.8:.1f}) scale(1.6)' fill='none' stroke='{m[4]}' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'><path d='{m[5]}'/></g>"
                   f"<text x='{ox}' y='{top + 104}' text-anchor='middle' {F} font-size='15' font-weight='600' fill='#FFFFFF'>{m[0]}</text></g>")
    css = ('<style>'
           '.o{transform-box:fill-box;transform-origin:center;animation:sc 1s cubic-bezier(.2,.7,.3,1) .1s 1 both}'
           '.r{transform-box:fill-box;transform-origin:left;animation:rx .45s cubic-bezier(.2,.7,.3,1) .1s 1 both}'
           '.t1{animation:up .6s cubic-bezier(.2,.7,.3,1) .2s 1 both}.t2{animation:up .6s cubic-bezier(.2,.7,.3,1) .35s 1 both}.t3{animation:up .6s cubic-bezier(.2,.7,.3,1) .5s 1 both}'
           '.t4{animation:up .5s cubic-bezier(.2,.7,.3,1) .65s 1 both}.t5{animation:up .5s cubic-bezier(.2,.7,.3,1) .75s 1 both}'
           '.s{transform-box:fill-box;transform-origin:center;animation:sc .6s cubic-bezier(.3,1.4,.5,1) .5s 1 both}'
           '.d{transform-box:fill-box;transform-origin:center;animation:tr 2.4s cubic-bezier(.3,0,.2,1) .6s 1 both}'
           '.l{animation:fa .5s ease-out 1 both}.p{animation:va .9s cubic-bezier(.4,0,.2,1) 1 backwards}.b{animation:rt .5s cubic-bezier(.2,.7,.3,1) 1 both}'
           '@keyframes rx{from{transform:scaleX(0)}}@keyframes up{from{opacity:0;transform:translateY(12px)}}@keyframes sc{from{opacity:0;transform:scale(.6)}}'
           '@keyframes tr{from{transform:rotate(-120deg);opacity:0}}@keyframes fa{from{opacity:0}}@keyframes rt{from{opacity:0;transform:translateX(18px)}}'
           '@keyframes va{from{opacity:0;offset-distance:0}}'
           '@media (prefers-reduced-motion:reduce){.o,.r,.t1,.t2,.t3,.t4,.t5,.s,.d,.l,.p,.b{animation:none}}</style>')

    def ring(r, o):
        return f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#2C7A78' stroke-opacity='{o}' stroke-width='1'/>"
    x0 = cx - 34
    g = f'M{x0} {cy}h56M{x0 + 28} {cy - 29}v58M{x0 + 68} {cy - 29}v58'

    def ini(l, reste):
        return f"<tspan fill='#3DDBAE' font-weight='600'>{l}</tspan>{reste}"
    return ("<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768'>" + css +
            f"<defs><radialGradient id='f' cx='{cx}' cy='{cy}' r='820' gradientUnits='userSpaceOnUse'><stop offset='0' stop-color='#135658'/><stop offset='.45' stop-color='#0C3A45'/><stop offset='1' stop-color='#07212E'/></radialGradient>"
            "<linearGradient id='d' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3DDBAE'/><stop offset='1' stop-color='#189F7F'/></linearGradient></defs>"
            "<rect width='1366' height='768' fill='url(#f)'/>"
            "<g fill='#7F9AA3' fill-opacity='.55'><circle cx='247' cy='4' r='2'/><circle cx='414' cy='4' r='2'/><circle cx='520' cy='4' r='2'/><circle cx='593' cy='4' r='2'/><circle cx='647' cy='4' r='2'/></g>"
            "<g class='o'>" + ring(190, .35) + ring(285, .28) + ring(400, .2) + ring(520, .14) + '</g>' + liens +
            f"<g class='s'><circle cx='{cx}' cy='{cy}' r='72' fill='none' stroke='#2BA68A' stroke-width='1.5'/><circle cx='{cx}' cy='{cy}' r='62' fill='url(#d)'/>"
            f"<path d='{g}' stroke='#FFFFFF' stroke-width='9' fill='none' stroke-linecap='round'/>"
            f"<circle cx='{cx + 82}' cy='{cy}' r='3' fill='#3DDBAE'/></g>"
            f"<circle class='d' cx='{cx}' cy='{cy}' r='100' fill='none' stroke='#3DDBAE' stroke-opacity='.7' stroke-width='1.5' stroke-dasharray='1 7' stroke-linecap='round'/>" +
            pts + objets +
            "<rect class='r' x='139' y='176' width='46' height='3' rx='1.5' fill='#3DDBAE'/>"
            f"<text class='t1' x='136' y='277' {F} font-size='76' font-weight='700' letter-spacing='11' fill='#FFFFFF'>HELORA</text>"
            f"<text class='t2' x='133' y='372' {F} font-size='100' font-weight='300' letter-spacing='8' fill='#3DDBAE'>MIHA</text>"
            f"<g class='t3'><text x='139' y='426' {F} font-size='23' fill='#FFFFFF'>" + ini('M', 'anagement de l’') + ini('I', 'nformation ') + ini('H', 'élora ') + ini('A', 'ugmenté') +
            "</text><path d='M139 452.5H655' stroke='#3B5964'/></g>"
            f"<text class='t4' x='139' y='494' {F} font-size='18' fill='#C3CED2'>BIM, numérique et intelligence artificielle</text>"
            f"<text class='t5' x='139' y='522' {F} font-size='18' fill='#C3CED2'>au service du patrimoine.</text>"
            '</svg>')


def sigle_svg(c):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='30' height='24' viewBox='0 0 34 28'><path d='M2 14h22M13 3v22M30 3v22' stroke='{c}' stroke-width='3' fill='none' stroke-linecap='round'/></svg>"


def cote_svg():
    return "<svg xmlns='http://www.w3.org/2000/svg' width='22' height='10' viewBox='0 0 22 10'><path d='M1 5h20M1 1v8M21 1v8' stroke='#E39A4B' stroke-width='1.2'/></svg>"


PICTOS = {
    'PO1': ['M8 42V14h20v28M28 22h12v20M4 42h40M13 20h4M13 27h4M13 34h4M20 20h3M20 27h3M32 28h4M32 35h4M18 42v-6h6v6', 'M34 6v10M29 11h10'],
    'PO2': ['M5 24L17 13l12 11M8 21.5V40h18V21.5M14 40v-8h6v8M3 40h42M31 31h11M31 35h11M32 35v5M41 35v5', 'M38 12c-1.6-2.4-5-1.5-5 1.2 0 2.6 5 5.3 5 5.3s5-2.7 5-5.3c0-2.7-3.4-3.6-5-1.2z'],
    'PO3': ['M5 28l10-8 10 8M7 26.5V40h16V26.5M12 40v-5a3 3 0 0 1 6 0v5M3 40h42', 'M36 6l5 6-5 6-5-6zM31 12h10M36 6v12M36 18c-2 3 2 5 0 8s2 5 0 8'],
    'PO4': ['M4 31h7l7 4h8a2.5 2.5 0 0 1 0 5H17M4 42h21l15-8a2.5 2.5 0 0 0-2.5-4.3L27 35', 'M24 30V14M24 19c0-5 4-8 9-8 0 5-4 8-9 8zM24 23c0-4-3-7-8-7 0 4 3 7 8 7z'],
    'PO5': ['M8 18h32M11 21v15M19 21v15M29 21v15M37 21v15M7 39h34M4 42h40', 'M6 18L24 8l18 10z'],
    'PO6': ['M13 6h-2v10a9 9 0 0 0 18 0V6h-2M20 25v5a9 9 0 0 0 18 0v-3', 'M34 23a4 4 0 1 0 8 0a4 4 0 1 0-8 0'],
    'PO7': ['M4 40h40M4 34h40M9 40v-6M39 40v-6M13 6v21a3.5 3.5 0 0 0 7 0V6M11 6h11M28 6v21a3.5 3.5 0 0 0 7 0V6M26 6h11', 'M13 18h7M28 14h7'],
    'HEL': ['M24 24L11 12M24 24l13-12M24 24L9 32M24 24l15 8M24 24v14M8 12a3 3 0 1 0 6 0a3 3 0 1 0-6 0M34 12a3 3 0 1 0 6 0a3 3 0 1 0-6 0M6 32a3 3 0 1 0 6 0a3 3 0 1 0-6 0M36 32a3 3 0 1 0 6 0a3 3 0 1 0-6 0M21 41a3 3 0 1 0 6 0a3 3 0 1 0-6 0', 'M19 24a5 5 0 1 0 10 0a5 5 0 1 0-10 0']}


def picto_svg(c, i, anim, trait, accent):
    p = PICTOS[c]
    d0, d1 = f'{0.15 + i * 0.08:.2f}', f'{0.6 + i * 0.08:.2f}'
    css = ('<style>path{stroke-dasharray:1;stroke-dashoffset:1;animation:t .7s cubic-bezier(.3,0,.2,1) ' + d0 + 's 1 forwards}'
           '.a{animation-duration:.45s;animation-delay:' + d1 + 's}@keyframes t{to{stroke-dashoffset:0}}'
           '@media (prefers-reduced-motion:reduce){path{animation:none;stroke-dashoffset:0}}</style>') if anim else ''
    return ("<svg xmlns='http://www.w3.org/2000/svg' width='48' height='48' viewBox='0 0 48 48' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>" + css +
            f"<path pathLength='1' d='{p[0]}' stroke='{trait}'/><path class='a' pathLength='1' d='{p[1]}' stroke='{accent}'/></svg>")


# ---------------------------------------------------------------- App.Formulas
METIERS = [
    ('locaux', 'Locaux', 'locaux', 'Inventaire des locaux, recherche et demandes de modification.', True, True, 1),
    ('incendie', 'Sécurité incendie', 'extincteur', "Extincteurs ; plans d'évacuation, hydrants et centraux à venir. En préparation.", True, False, 1),
    ('entretien', 'Entretien', 'entretien', "Constats, encodage des locaux et des sols, fiches d'entretien. En préparation.", True, False, 1),
    ('maintenance', 'Maintenance', 'maintenance', 'GMAO, documentation et gestion. En préparation.', True, False, 1),
    # tests du 12/12/2026 (R84) : la partie déchets (regard sur Melina) est livrée ; les compteurs restent à venir
    ('environnement', 'Environnement', 'environnement', 'Circuits de déchets de Melina, en lecture seule. Consommations et relevés de compteurs : en préparation.', True, True, 1),
    # T20 : module Projets, ordre 6, sans choix de pôle ni de site ; ouvre Scr_Projets (lot 1 : paramètres du module)
    ('projets', 'Projets', 'projets', 'Projets du patrimoine : paramètres du module ; pilotage, atlas, planning et file de travail en préparation.', False, True, 1),
    ('documents', 'Documents et BIM', 'bim', 'PRISME, documents et indices, référentiels documentaires. En préparation.', False, False, 2),
    ('elements', 'Éléments', 'elements', "Éléments et types d'éléments. En préparation.", False, False, 2)]

ICONES = ['recherche', 'fermer', 'suivant', 'retour', 'theme', 'soleil', 'locaux', 'extincteur', 'entretien', 'maintenance',
          'environnement', 'bim', 'elements', 'pilotage', 'actualiser', 'alerte', 'info']
ICO_PLUS = {'menu': 'M4 7h16M4 12h16M4 17h16', 'reduire': 'M15 6l-6 6 6 6', 'fleche': 'M3 8h9.5M8.5 4l4 4-4 4',
            'carte': 'M3 6h18v12H3zM6 10a2 2 0 1 0 4 0a2 2 0 1 0-4 0M5 15c.5-1.6 1.6-2.4 3-2.4s2.5.8 3 2.4M13 10h5M13 13h5'}


def pal_fx(P, V, X, nom, sombre):
    parts = []
    for k, v in {**P, **X}.items():
        parts.append(f'{k}: ColorValue("{v}")')
        parts.append(f'Hx{k}: "{v}"')
    for k, (r, g, b_, al) in V.items():
        parts.append(f'{k}: RGBA({r}, {g}, {b_}, {al})')
    parts += ['Transparent: RGBA(0, 0, 0, 0)', 'VoileClair: RGBA(255, 255, 255, 0.14)', f'Sombre: {"true" if sombre else "false"}']
    return nom + ' = {\n  ' + ',\n  '.join(parts) + '\n};'


def formulas_en():
    L = []
    L.append('//=========== MIHA : nom et signature de l’application, à un seul endroit ===========')
    L.append('Appli = {Nom: "MIHA", Developpe: "Management de l’Information Hélora Augmenté", '
             'Signature: "BIM, numérique et intelligence artificielle au service du patrimoine.", Editeur: "Helora BIM Support"};')
    L.append('//=========== Palettes : la sombre est celle de la maquette, la claire suit la charte Helora ===========')
    L.append(pal_fx(PAL, VOILES['clair'], EXTRA_CLAIR, 'PalClair', False))
    L.append(pal_fx(PAL_SOMBRE, VOILES['sombre'], EXTRA_SOMBRE, 'PalSombre', True))
    L.append('//=========== Icônes (tracés 24 x 24) ===========')
    ico = {k: ICO[k] for k in ICONES}
    ico.update(ICO_PLUS)
    L.append('IcoTab = Table(\n  ' + ',\n  '.join('{k: %s, d: %s}' % (fx_str(k), fx_str(v)) for k, v in ico.items()) + '\n);')
    L.append('IcoD(nom: Text): Text = LookUp(IcoTab, k = nom, d);')
    L.append('IcoSvg(nom: Text, coul: Text, anim: Boolean): Text = "data:image/svg+xml;utf8," & EncodeUrl('
             "\"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='\" & coul & \"' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>\" & "
             f'If(anim, {fx_str(ICO_STYLE)}, "") & '
             "\"<path pathLength='1' d='\" & IcoD(nom) & \"'/></svg>\");")
    L.append('//=========== Dessins fixes, déjà encodés : page de garde, sigle, séparateur du fil, pictogrammes des pôles ===========')
    L.append('GardeImg = ' + fx_str(urlsvg(garde_svg())) + ';')
    L.append('SigleImg = ' + fx_str(urlsvg(sigle_svg('#E4EEEE'))) + ';')
    L.append('CoteImg = ' + fx_str(urlsvg(cote_svg())) + ';')
    rows = []
    for i, c in enumerate(['PO1', 'PO2', 'PO3', 'PO4', 'PO5', 'PO6', 'PO7', 'HEL']):
        rows.append('{c: %s, Img: %s}' % (fx_str(c), fx_str(urlsvg(picto_svg(c, i, True, '#A3B8BA', '#5FD0CA')))))
    L.append('PolesImg = Table(\n  ' + ',\n  '.join(rows) + '\n);')
    L.append('//=========== Environnement : true tant que les listes Melina-* portent des données de test (bandeaux des 11 écrans) ===========')
    L.append('EnvDonneesTest = true;')   # tests du 12/12/2026 (R91) : un seul interrupteur
    L.append('//=========== Menu : métiers (choix du pôle et du site), puis pages directes ===========')
    L.append('MenuMetiers = Table(\n  ' + ',\n  '.join(
        '{Cle: %s, Titre: %s, Ico: %s, Desc: %s, Site: %s, Pret: %s, Groupe: %d, Ordre: %d}' % (
            fx_str(a), fx_str(b), fx_str(c), fx_str(d), 'true' if e else 'false', 'true' if f else 'false', g, i + 1)
        for i, (a, b, c, d, e, f, g) in enumerate(METIERS)) + '\n);')
    L.append('//=========== Types ===========')
    L.append('TNav := Type({Metier: Text, Pole: Text, Site: Text, SiteId: Number, Bloc: Text, Etage: Text, Local: Text});')
    L.append('TBloc := Type({Bloc: Text, RangMin: Number, RangMax: Number});')
    L.append('TBlocs := Type([TBloc]);')
    L.append('//=========== Fonctions pures (aucune requête) ===========')
    L.append('NavVide(): TNav = {Metier: "locaux", Pole: "", Site: "", SiteId: 0, Bloc: "", Etage: "", Local: ""};')
    # Text(x, "0.##") rend "40." pour un entier : le point final casse les tracés SVG (et s'affiche « 12. m² »)
    L.append('Nb(x: Number): Text = With({t: Text(Round(x, 2), "0.00", "en-US")}, '
             'If(EndsWith(t, ".00"), Left(t, Len(t) - 3), EndsWith(t, "0"), Left(t, Len(t) - 1), t));')
    L.append('NbFr(x: Number): Text = If(IsBlank(x), "", Substitute(Nb(x), ".", ","));')
    L.append('RangEtage(e: Text): Number = IfError(If(StartsWith(e, "S-"), -Value(Mid(e, 3, 2)), '
             'StartsWith(e, "N") && Len(e) >= 3, Value(Mid(e, 2, 2)) + If(EndsWith(e, "b"), 0.5, 0), Blank()), Blank());')
    L.append('CodeEtage(r: Number): Text = If(r < 0, "S" & Text(r), "N" & Text(r, "00"));')
    L.append('EtageHumain(e: Text): Text = If(e = "N00", "Rez-de-chaussée", EndsWith(e, "b"), "Niveau intermédiaire", '
             'With({n: Abs(RangEtage(e))}, If(n = 1, "1er", n & "e") & If(StartsWith(e, "S"), " sous-sol", " étage")));')
    L.append('NomCourt(n0: Text): Text = With({n: Trim(n0)}, With({p: Find(" - Site ", n), q: Find(" - ", n)}, If(!IsBlank(p), Mid(n, p + 8), !IsBlank(q), Mid(n, q + 3), n)));')
    # Largeur d'un texte Segoe UI, estimée caractère par caractère (exactin : sensible à la casse)
    L.append('LargeurTexte(t: Text, taille: Number, gras: Boolean): Number = RoundUp(taille * 1.3333 * If(gras, 1.06, 1) * '
             'Sum(ForAll(Split(t, ""), With({c: Value}, If(c = " ", 0.27, c exactin "iljI\'.,·:;|!", 0.25, c exactin "frt()-/", 0.36, '
             'c exactin "mwMW", 0.84, c exactin "0123456789", 0.55, Upper(c) = c && Lower(c) <> c, 0.63, 0.53))), Value), 0);')
    L.append('NomPole(c: Text): Text = If(c = "HEL", "HELORA", "Pôle " & Mid(c, 3));')
    # Distinct plutôt que GroupBy : dans App.Formulas, GroupBy(..., Bloc, ...) n'est pas reconnu (Studio, 08/12).
    L.append('BlocsDe(pole: Text, site: Text): TBlocs = With({lignes: Filter(colBU, Pôle = pole, Site = site, !IsBlank(RangEtage(Etage)))}, '
             'Sort(ForAll(Distinct(lignes, Bloc) As d, With({m: Filter(lignes, Bloc = d.Value)}, '
             '{Bloc: d.Value, RangMin: Min(m, RoundDown(RangEtage(Etage), 0)), RangMax: Max(m, RoundDown(RangEtage(Etage), 0))})), Bloc));')
    L.append('EtenduTexte(b: TBlocs): Text = If(IsEmpty(b), "aucun bloc encodé", CountRows(b) & " bloc" & If(CountRows(b) > 1, "s", "") & " · " & '
             'With({lo: Min(b, RangMin), hi: Max(b, RangMax)}, If(lo = hi, CodeEtage(lo), "de " & CodeEtage(lo) & " à " & CodeEtage(hi))));')
    # Silhouette d'un site : même échelle pour tous (étage 8 px, sol à 84 px), comme N_Site.
    L.append(
        'SilhouetteSvg(b: TBlocs, sombre: Boolean): Text = If(CountRows(b) = 0, "", '
        'With({n: CountRows(b), cs: If(sombre, "#0A1517", "#DCE5E6"), csous: If(sombre, "#3E5B5C", "#B7C7C9"), cc: If(sombre, "#2A4446", "#6E8A8D"), '
        'cr: If(sombre, "#748F91", "#9FB4B6"), cf: If(sombre, "#4D6C6E", "#C4D2D3"), cl: If(sombre, "#A3B8BA", "#4A6166")}, '
        'With({w: Min(26, RoundDown(247 / Max(n, 1), 0))}, With({X0: Round((262 - n * w) / 2, 0), lo: Min(0, Min(b, RangMin))}, '
        'With({x0: X0 - 6, x1: X0 + n * w + 6, t: ForAll(Sequence(n), With({r: Index(b, Value)}, '
        '{x: X0 + (Value - 1) * w, a: r.RangMin, z: r.RangMax, yT: 84 - (r.RangMax + 1) * 8, yB: 84 - r.RangMin * 8, pz: If(Value > 1, Index(b, Value - 1).RangMax, -99)}))}, '
        '"data:image/svg+xml;utf8," & EncodeUrl('
        '"<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'267\' height=\'120\' viewBox=\'0 0 267 120\'>" & '
        '"<path d=\'M" & x0 & " 84H" & x1 & "V114H" & x0 & "Z\' fill=\'" & cs & "\'/>" & '
        '"<path d=\'" & Concat(Filter(t, a < 0), "M" & x & " " & Max(84, yT) & "h" & w & "V" & yB & "h-" & w & "Z") & "\' fill=\'" & csous & "\'/>" & '
        'If(lo < -1, "<path d=\'" & Concat(Sequence(-lo - 1), "M" & x0 & " " & (84 + Value * 8) & "H" & x1) & "\' stroke=\'" & cs & "\' stroke-width=\'1.5\'/>", "") & '
        '"<path d=\'" & Concat(Filter(t, z >= 0), "M" & (x + w) & " 84V" & yT & "l5 -4V80Z") & "\' fill=\'" & cc & "\'/>" & '
        '"<path d=\'" & Concat(Filter(t, z >= 0), "M" & x & " " & yT & "l5 -4h" & w & "l-5 4Z") & "\' fill=\'" & cr & "\'/>" & '
        '"<path d=\'" & Concat(Filter(t, z >= 0), "M" & x & " " & yT & "h" & w & "V84h-" & w & "Z") & "\' fill=\'" & cf & "\'/>" & '
        '"<path d=\'" & Concat(Filter(t, z > 0), Concat(Sequence(z), "M" & (x + 2) & " " & Nb(yT + Value * 8 + 0.5) & "h" & (w - 3))) & "\' stroke=\'" & csous & "\'/>" & '
        '"<path d=\'" & Concat(Filter(t, z >= 0 && pz >= 0), "M" & Nb(x + 0.5) & " " & (84 - (Min(z, pz) + 1) * 8) & "V84") & "\' stroke=\'" & cc & "\'/>" & '
        '"<path d=\'M" & x0 & " 84.75H" & x1 & "\' stroke=\'" & cl & "\' stroke-width=\'1.5\'/></svg>"))))));')
    L.append(COUPE_UDF)
    return '\n'.join(L)


# ---------------------------------------------------------------- pièces communes des écrans
def T(text):
    return '=' + text


def lbl(text, x, y, w, h, size=11, color='=gPal.Encre', weight=None, **kw):
    p = {'Text': text, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'Font': FONT, 'Size': f'={size}', 'Color': color,
         'PaddingLeft': '=0'}
    if weight:
        p['FontWeight'] = weight
    p.update(kw)
    if 'OnSelect' in p and p.get('TabIndex', '=-1') != '=-1':
        p.setdefault('FocusedBorderThickness', '=2')
        p.setdefault('FocusedBorderColor', '=gPal.Focus')
    return C('Label@2.5.1', p)


def img(image, x, y, w, h, **kw):
    p = {'Image': image, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'ImagePosition': '=ImagePosition.Fit'}
    p.update(kw)
    if 'OnSelect' in p and p.get('TabIndex', '=-1') != '=-1':
        p.setdefault('FocusedBorderThickness', '=2')
        p.setdefault('FocusedBorderColor', '=gPal.Focus')
    return C('Image@2.2.3', p)


def rect(x, y, w, h, fill, **kw):
    p = {'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'Fill': fill}
    p.update(kw)
    return C('Rectangle@2.3.0', p)


def bouton(x, y, w, h, onselect, label, **kw):
    """Surface cliquable transparente (rectangle), survol discret, focus visible."""
    p = {'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'Fill': '=gPal.Transparent', 'HoverFill': '=gPal.Survol',
         'PressedFill': '=gPal.Actif', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'OnSelect': onselect,
         'AccessibleLabel': label, 'TabIndex': '=0'}
    p.update(kw)
    return C('Rectangle@2.3.0', p)


def entete(P, fil):
    """fil : liste de (texte_fx, onselect_fx ou None). Le dernier est l'écran actuel."""
    ch = [{f'{P}_rectEntete': rect(0, 0, W, 56, '=gPal.Marque')},
          {f'{P}_btnMarque': bouton(8, 8, 118, 40, '=Navigate(Scr_Garde, ScreenTransition.Fade)', '=Appli.Nom & ", page de garde"',
                                    HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc',
                                    RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4')},
          {f'{P}_imgSigle': img('=SigleImg', 20, 16, 30, 24, DisplayMode='=DisplayMode.View')},
          {f'{P}_lblApp': lbl('=Appli.Nom', 58, 0, 66, 56, 15, '=gPal.Blanc', '=FontWeight.Semibold')}]
    x = '140'
    for i, (txt, sel) in enumerate(fil):
        last = i == len(fil) - 1
        if i > 0:
            ch.append({f'{P}_imgCote{i}': img('=CoteImg', f'{x} + 10', 23, 22, 10)})
            x = f'{x} + 42'
        wfx = f'Len({txt}) * 8.4 + 6'
        props = {'TabIndex': '=-1' if last else '=0'}
        if not last:
            props['OnSelect'] = sel
            props['HoverColor'] = '=gPal.Blanc'
            props['Underline'] = '=false'
        ch.append({f'{P}_lblFil{i}': lbl(f'={txt}', x, 0, wfx, 56, 11, '=gPal.Blanc' if last else '=gPal.SurMarque',
                                         '=FontWeight.Semibold' if last else None, **props)})
        x = f'{P}_lblFil{i}.X + {P}_lblFil{i}.Width'
    rch = (f'=With({{c: Upper(Trim({P}_txtAller.Text))}}, With({{p: Split(c, "/")}}, '
           'If(CountRows(p) >= 3, '
           'With({s: LookUp(colSites, Nom = Index(p, 1).Value)}, If(IsBlank(s), Set(gMsg, "Site inconnu : " & Index(p, 1).Value), '
           'Set(gNav, Patch(gNav, {Metier: "locaux", Pole: s.Pôle.Value, Site: s.Nom, SiteId: s.ID, Bloc: Index(p, 2).Value, '
           'Etage: EtageNorme(Index(p, 3).Value), Local: If(CountRows(p) >= 4, Index(p, 4).Value, "")})); '
           'Reset(' + P + '_txtAller); Navigate(Scr_Etage, ScreenTransition.None)' + ('; Select(eta_btnVoir)' if P == 'eta' else '') + ')), '
           'CountRows(p) = 1 && Len(c) >= 3, With({s: LookUp(colSites, Nom = c)}, If(IsBlank(s), Set(gMsg, "Site inconnu : " & c), '
           'Set(gNav, Patch(gNav, {Pole: s.Pôle.Value, Site: s.Nom, SiteId: s.ID, Bloc: "", Etage: "", Local: ""})); Reset(' + P + '_txtAller); '
           'Navigate(Scr_Coupe, ScreenTransition.None))), '
           'Set(gMsg, "Code attendu : site, ou site/bloc/étage, ou site/bloc/étage/local. Exemple : CHJ/A/N00/013"))))')
    ch += [{f'{P}_txtAller': C('Classic/TextInput@2.3.2', {
        'X': f'={W - 12 - 40 - 8 - 300}', 'Y': '=10', 'Width': '=300', 'Height': '=36', 'Default': '=""', 'HintText': '="Aller à : CHJ/A/N00/013"',
        'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Champ', 'BorderThickness': '=0',
        'HoverBorderColor': '=gPal.Accent', 'FocusedBorderColor': '=gPal.Blanc', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=36',
        'RadiusTopLeft': '=4', 'RadiusTopRight': '=4', 'RadiusBottomLeft': '=4', 'RadiusBottomRight': '=4', 'DelayOutput': '=true',
        'AccessibleLabel': '="Aller à un site, un étage ou un local, par son code"', 'OnChange': rch})},
        {f'{P}_imgLoupe': img('=IcoSvg("recherche", gPal.HxDiscret, false)', W - 12 - 40 - 8 - 300 + 10, 19, 18, 18)},
        {f'{P}_imgTheme': img('=IcoSvg(If(gSombre, "soleil", "theme"), gPal.HxEncre, false)', W - 12 - 40, 8, 40, 40,
                              PaddingTop='=10', PaddingBottom='=10', PaddingLeft='=10', PaddingRight='=10', Fill='=gPal.Transparent',
                              HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc', FocusedBorderThickness='=2',
                              RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4', TabIndex='=0',
                              AccessibleLabel='=If(gSombre, "Thème sombre, passer au thème clair", "Thème clair, passer au thème sombre")',
                              Tooltip='=If(gSombre, "Thème clair", "Thème sombre")',
                              OnSelect='=Set(gSombre, !gSombre); Set(gPal, If(gSombre, PalSombre, PalClair))')}]
    return ch


def rail(P, apres_choix):
    """Menu de gauche, réduit à ses icônes (56 px), ouvert au clic (232 px), refermé après un choix.
    apres_choix : formule exécutée après le choix d'un métier (rester sur l'écran ou naviguer)."""
    w = 'If(gRail, 232, 56)'
    tpl_items = lambda g: [
        {f'{P}_rectRail{g}': bouton(0, 0, 'Parent.TemplateWidth', 48,
                                    '=If(ThisItem.Site, Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gRail, false); Set(gMsg, ""); ' + apres_choix + ', '
                                    'Set(gRail, false); Set(gMsg, ThisItem.Titre & " s\'ouvrira directement, sans choix de pôle ni de site. En préparation."))',
                                    '=ThisItem.Titre & If(ThisItem.Cle = gNav.Metier, ", écran actuel", "")',
                                    Fill='=If(ThisItem.Cle = gNav.Metier, gPal.Actif, gPal.Transparent)', Tooltip='=ThisItem.Titre')},
        {f'{P}_rectBarre{g}': rect(0, 0, 3, 48, '=If(ThisItem.Cle = gNav.Metier, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_imgRail{g}': img('=IcoSvg(ThisItem.Ico, If(ThisItem.Cle = gNav.Metier, gPal.HxAccentTexte, gPal.HxEncre2), false)', 17, 13, 22, 22)},
        {f'{P}_lblRail{g}': lbl('=ThisItem.Titre', 'If(gRail, 53, 0)', 0, 'If(gRail, 170, 0)', 48, 11, '=If(ThisItem.Cle = gNav.Metier, gPal.Blanc, gPal.Encre)',
                                '=If(ThisItem.Cle = gNav.Metier, FontWeight.Semibold, FontWeight.Normal)', Visible='=gRail')}]
    gal = lambda g, y, n: {f'{P}_galRail{g}': C('Gallery@2.15.0', {
        'Items': f'=Sort(Filter(MenuMetiers, Groupe = {g}), Ordre)', 'X': '=0', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={n * 48}',
        'TemplateSize': '=48', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
        'AccessibleLabel': '="Métiers"' if g == 1 else '="Pages directes"'}, tpl_items(g), 'Vertical')}
    return [
        {f'{P}_rectRailFond': rect(0, 56, w, H - 56, '=gPal.Surface')},
        {f'{P}_rectRailBord': rect(f'{w} - 1', 56, 1, H - 56, '=If(gRail, gPal.TraitFort, gPal.Trait)')},
        {f'{P}_btnRail': bouton(0, 64, w, 48, '=Set(gRail, !gRail)', '=If(gRail, "Réduire le menu", "Ouvrir le menu")', Tooltip='=If(gRail, "Réduire le menu", "Ouvrir le menu")')},
        {f'{P}_imgRail': img('=IcoSvg(If(gRail, "reduire", "menu"), gPal.HxEncre2, false)', 17, 77, 22, 22)},
        {f'{P}_lblRail': lbl('="Réduire le menu"', 53, 64, 170, 48, 11, '=gPal.Encre2', Visible='=gRail')},
        {f'{P}_rectRailSep1': rect(14, 116, f'{w} - 28', 1, '=gPal.Trait')},
        gal(1, 125, 5),
        {f'{P}_rectRailSep2': rect(14, 125 + 240 + 8, f'{w} - 28', 1, '=gPal.Trait')},
        gal(2, 125 + 240 + 17, 2)]


def statut(P, x_right=32, y=76):
    """Message d'état en haut à droite, comme la maquette (STATUT)."""
    return [
        {f'{P}_rectMsg': rect(f'{W} - {x_right} - 520', y, 520, 56, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                              Visible='=!IsBlank(gMsg)')},
        {f'{P}_lblMsg': lbl('=gMsg', f'{W} - {x_right} - 506', y + 6, 420, 44, 10, '=gPal.Encre', Visible='=!IsBlank(gMsg)', Live='=Live.Polite',
                            VerticalAlign='=VerticalAlign.Middle')},
        {f'{P}_lblMsgFermer': lbl('="Fermer"', f'{W} - {x_right} - 74', y + 6, 60, 44, 10, '=gPal.AccentTexte', Visible='=!IsBlank(gMsg)',
                                  Underline='=true', OnSelect='=Set(gMsg, "")', TabIndex='=0', Align='=Align.Right')}]


METIER = 'LookUp(MenuMetiers, Cle = gNav.Metier)'
POLE_NOM = 'LookUp(colPoles, Title = gNav.Pole, Description)'
SITE_NOM = 'NomCourt(LookUp(colSites, ID = gNav.SiteId, \'nom complèt\'))'


# ---------------------------------------------------------------- Scr_Garde
def scr_garde():
    P = 'gar'
    charge = (
        '=Set(gT0, Now()); Set(gC1, false); Set(gC2, false); Set(gC3, false); Set(gE1, false); Set(gE2, false); Set(gE3, false);\n'
        'Concurrent(\n'
        # Collections entières, comme l'ancien OnStart : ShowColumns perd les noms d'affichage (field_N), et un
        # ForAll(..., {Bloc: ThisRecord.Bloc}) revient vide pour ces colonnes (constaté en aperçu, 08/12).
        "    IfError(ClearCollect(colPoles, 'Liste des pôles'); Set(gC1, true), Set(gE1, true)),\n"
        "    IfError(ClearCollect(colSites, 'Liste des sites'); Set(gC2, true), Set(gE2, true)),\n"
        "    IfError(ClearCollect(colBU, 'Helora - Business Units'); Set(gC3, true), Set(gE3, true))\n"
        ');\n'
        'Set(gMsCharge, DateDiff(gT0, Now(), TimeUnit.Milliseconds));\n'
        'If(gC1 && gC2 && gC3 && gGardeMin, Navigate(Scr_Pole, ScreenTransition.Fade))')
    n = 'If(gC1, 1, 0) + If(gC2, 1, 0) + If(gC3, 1, 0)'
    err = 'gE1 || gE2 || gE3'
    ch = [
        {f'{P}_imgGarde': img('=GardeImg', 0, 0, W, H,
                              AccessibleLabel='="HELORA " & Appli.Nom & " : " & Appli.Developpe & ". " & Appli.Signature')},
        {f'{P}_rectBarreFond': rect(139, 596, 342, 3, '=ColorValue("#2F545F")')},
        {f'{P}_rectBarre': rect(139, 596, f'342 * ({n}) / 3', 3, '=ColorValue("#3DDBAE")')},
        {f'{P}_lblEtat': lbl(f'=If({err}, "CHARGEMENT INTERROMPU", ({n}) = 3, "PRÊT", "CHARGEMENT")', 139, 612, 220, 24, 9, '=ColorValue("#8FA3AA")',
                             Live='=Live.Polite')},
        {f'{P}_cercle': C('Circle@2.3.0', {'X': '=420', 'Y': '=619', 'Width': '=9', 'Height': '=9', 'Fill': '=ColorValue("#1F4A55")'})},
        {f'{P}_lblErreur': lbl('="Chargement impossible : " & Concat(Filter(Table({l: "Liste des pôles", e: gE1}, {l: "Liste des sites", e: gE2}, '
                               '{l: "Business Units", e: gE3}), e), l, ", ") & "."', 139, 640, 520, 24, 11, '=ColorValue("#F2867D")', Visible=f'={err}')},
        {f'{P}_lblReessayer': lbl('="Réessayer"', 139, 666, 100, 30, 11, '=ColorValue("#3DDBAE")', Underline='=true', Visible=f'={err}',
                                  OnSelect=f'=Select({P}_btnCharger)', TabIndex='=0')},
        {f'{P}_lblSignature': lbl('="Anand Reckem - BIM Support"', 139, 706, 400, 24, 10, '=ColorValue("#8FA3AA")')},
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=charge)},
        {f'{P}_tmrMin': C('Timer@2.1.0', {'Duration': '=2000', 'AutoStart': '=true', 'Repeat': '=false', 'Visible': '=false',
                                          'OnTimerStart': '=Set(gGardeMin, false)',
                                          'OnTimerEnd': f'=Set(gGardeMin, true); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))'})},
    ]
    vis = ('=If(!gInit, Set(gSombre, true); Set(gPal, PalSombre); Set(gAnim, true); Set(gRail, false); Set(gNav, NavVide()); Set(gInit, true));\n'
           'Set(gMsg, ""); Reset(gar_tmrMin);\n'
           f'If(IsEmpty(colSites) || IsEmpty(colBU) || IsEmpty(colPoles), Select({P}_btnCharger))')
    return emit_screen('Scr_Garde', {'Properties': {'Fill': '=ColorValue("#07212E")', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Pole
def scr_pole():
    P = 'pol'
    items = ('=SortByColumns(AddColumns(colPoles, Ordre, If(Title = "HEL", 99, Value(Mid(Title, 3))), '
             'NbSites, With({c: ThisRecord.Title}, CountIf(colSites, Pôle.Value = c && Statut.Value = "Actif")), '
             'NbAvec, With({c: ThisRecord.Title}, With({s: Filter(colBU, Pôle = c, !IsBlank(RangEtage(Etage))).Site}, '
             'CountRows(Filter(colSites, Pôle.Value = c && Statut.Value = "Actif" && Nom in s))))), "Ordre")')
    tpl = [
        {f'{P}_rectLigne': rect(0, 0, 922, 1, '=gPal.Ligne')},
        {f'{P}_btnPole': bouton(0, 1, 922, 71,
                                '=Set(gNav, Patch(gNav, {Pole: ThisItem.Title, Site: "", SiteId: 0, Bloc: "", Etage: "", Local: ""})); Set(gMsg, ""); Navigate(Scr_Site, ScreenTransition.None)',
                                '=ThisItem.Description & ", " & NomPole(ThisItem.Title) & ", " & ThisItem.NbSites & " sites, " & ThisItem.NbAvec & " avec blocs encodés"')},
        {f'{P}_imgPicto': img('=With({i: LookUp(PolesImg, c = ThisItem.Title, Img)}, If(gSombre, i, Substitute(Substitute(i, "%23A3B8BA", "%234A6166"), "%235FD0CA", "%23007A75")))', 16, 12, 48, 48)},
        {f'{P}_lblNom': lbl('=ThisItem.Description', 80, 12, 320, 28, 15, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblNum': lbl('=NomPole(ThisItem.Title)', 80, 40, 320, 20, 10, '=gPal.Encre2')},
        {f'{P}_lblSites': lbl('=ThisItem.NbSites & " site" & If(ThisItem.NbSites > 1, "s", "")', 416, 14, 236, 22, 11, '=gPal.Encre')},
        {f'{P}_lblAvec': lbl('=If(ThisItem.NbAvec = 0, "aucun bloc encodé : pas de coupe", ThisItem.NbAvec = ThisItem.NbSites, "tous avec blocs encodés", '
                             'ThisItem.NbAvec & " avec blocs encodés")', 416, 38, 300, 20, 10, '=gPal.Encre2')},
        {f'{P}_imgChevron': img('=IcoSvg("suivant", If(ThisItem.NbAvec > 0, gPal.HxAccentTexte, gPal.HxDiscret), false)', 886, 28, 16, 16)},
    ]
    ch = [
        {f'{P}_lblTitre': lbl('="Choisissez un pôle"', 88, 76, 900, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl('="Le site se choisit à l\'écran suivant ; il reste choisi quand vous changez de métier."', 88, 114, 900, 22, 11, '=gPal.Encre2')},
        {f'{P}_galPoles': C('Gallery@2.15.0', {'Items': items, 'X': '=88', 'Y': '=160', 'Width': '=922', 'Height': '=576', 'TemplateSize': '=72',
                                               'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'AccessibleLabel': '="Pôles"'}, tpl, 'Vertical')},
        {f'{P}_rectFinListe': rect(88, f'160 + {P}_galPoles.AllItemsCount * 72', 922, 1, '=gPal.Ligne')},
        # Panneau du métier
        {f'{P}_rectAside': rect(1042, 56, 324, H - 56, '=gPal.Surface')},
        {f'{P}_rectAsideBord': rect(1042, 56, 1, H - 56, '=gPal.Trait')},
        {f'{P}_lblMetier': lbl(f'={METIER}.Titre', 1062, 78, 284, 26, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_lblMetierDesc': lbl(f'={METIER}.Desc', 1062, 110, 284, 66, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_rectTdbSep': rect(1062, 664, 284, 1, '=gPal.Trait')},
        {f'{P}_rectTdb': rect(1062, 680, 284, 64, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1', BorderStyle='=BorderStyle.Dashed',
                              AccessibleLabel='="Tableau de bord, en préparation"')},
        {f'{P}_imgTdb': img('=IcoSvg("pilotage", gPal.HxEncre2, false)', 1076, 701, 22, 22)},
        {f'{P}_lblTdb': lbl('="Tableau de bord"', 1110, 690, 220, 22, 11, '=gPal.Encre')},
        {f'{P}_rectTdbPrep': rect(1110, 721, 8, 8, '=gPal.Chaud')},
        {f'{P}_lblTdbPrep': lbl('="En préparation"', 1124, 714, 200, 20, 10, '=gPal.Encre2')},
    ] + statut(P) + entete(P, [(f'{METIER}.Titre', None)]) + rail(P, 'true')
    return emit_screen('Scr_Pole', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': '=Set(gRail, false)'}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Site
def scr_site():
    P = 'sit'
    items = ('=SortByColumns(Filter(colSites, Pôle.Value = gNav.Pole && Statut.Value = "Actif"), "ID")')
    blocs = 'BlocsDe(gNav.Pole, ThisItem.Nom)'
    tpl = [
        {f'{P}_btnTuile': bouton(0, 0, 'Parent.TemplateWidth - 16', 256,
                                 f'=If(IsEmpty({blocs}), Set(gMsg, "Aucun bloc encodé pour " & NomCourt(ThisItem.\'nom complèt\') & " : la coupe ne peut pas être dessinée."), '
                                 'Set(gNav, Patch(gNav, {Site: ThisItem.Nom, SiteId: ThisItem.ID, Bloc: "", Etage: "", Local: ""})); Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None))',
                                 f'=NomCourt(ThisItem.\'nom complèt\') & ", " & ThisItem.ville & ", " & EtenduTexte({blocs}) & If(IsEmpty({blocs}), "", ". Ouvrir la coupe")',
                                 BorderColor='=gPal.Trait', BorderThickness='=1', HoverBorderColor='=gPal.Encre2',
                                 RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4')},
        {f'{P}_imgSil': img(f'=SilhouetteSvg({blocs}, gSombre)', 16, 16, 'Parent.TemplateWidth - 48', 120)},
        {f'{P}_lblNom': lbl('=NomCourt(ThisItem.\'nom complèt\')', 16, 148, 'Parent.TemplateWidth - 48', 26, 15, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblL1': lbl('=ThisItem.ville & " · " & ThisItem.Nom', 16, 176, 'Parent.TemplateWidth - 48', 18, 10, '=gPal.Encre2')},
        {f'{P}_lblL2': lbl(f'=EtenduTexte({blocs})', 16, 194, 'Parent.TemplateWidth - 48', 18, 10, '=gPal.Encre2')},
        {f'{P}_lblBas': lbl(f'=If(IsEmpty({blocs}), "Pas de coupe", "Ouvrir la coupe")', 16, 222, 'Parent.TemplateWidth - 48', 22, 11,
                            f'=If(IsEmpty({blocs}), gPal.Encre2, gPal.Encre)')},
    ]
    ch = [
        {f'{P}_lblTitre': lbl(f'={POLE_NOM}', 88, 76, 900, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl('="Choisissez un site : sa coupe s\'ouvre avec les informations du métier."', 88, 114, 900, 22, 11, '=gPal.Encre2')},
        {f'{P}_galSites': C('Gallery@2.15.0', {'Items': items, 'X': '=88', 'Y': '=160', 'Width': '=1262', 'Height': f'={H - 160 - 8}', 'TemplateSize': '=272',
                                               'TemplatePadding': '=0', 'WrapCount': '=4', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'AccessibleLabel': f'="Sites du " & Lower({POLE_NOM})'}, tpl, 'Vertical')},
        {f'{P}_lblVide': lbl('="Aucun site actif dans ce pôle."', 88, 160, 900, 24, 11, '=gPal.Encre2', Visible=f'=IsEmpty({P}_galSites.AllItems)')},
    ] + statut(P) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'), (POLE_NOM, None)]) + rail(P, 'true')
    return emit_screen('Scr_Site', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': '=Set(gRail, false)'}, 'Children': ch})



# ---------------------------------------------------------------- Coupe : dessin (UDF) et écran
COUPE_UDF = (
    'CoupeSvg(b: TBlocs, sel: Text, et: Text, sombre: Boolean): Text = If(CountRows(b) = 0, "", '
    'With({n: CountRows(b), H0: Max(Max(b, RangMax), 0), L0: Min(Min(b, RangMin), 0), '
    'k1: If(sombre, "#22373A", "#D3DEDF"), k2: If(sombre, "#15272A", "#E3EAEB"), k3: If(sombre, "#0A1517", "#C9D6D7"), '
    'lc: If(sombre, "#2A4446", "#6E8A8D"), sc: If(sombre, "#2C8A85", "#007A75"), lr: If(sombre, "#748F91", "#9FB4B6"), sr: If(sombre, "#45B1AB", "#2BB5AF"), '
    'lf: If(sombre, "#4D6C6E", "#B7C7C9"), sf: If(sombre, "#5FD0CA", "#009E99"), ld: If(sombre, "#3E5B5C", "#8DA3A6"), sd: If(sombre, "#3FA9A3", "#007A75"), '
    'cl: If(sombre, "#A3B8BA", "#4A6166"), ci: If(sombre, "#0E1B1D", "#F3F6F6")}, '
    'With({P: Max(36, Min(120, RoundDown(860 / Max(n, 1), 0)))}, '
    'With({X0: Max(80, Round((986 - n * P) / 2, 0)), SOL: 10 + (H0 + 1) * 36, BAS: 10 + (H0 - L0 + 1) * 36 + 10}, '
    'With({x0: X0 - 12, x1: X0 + n * P + 12, '
    't: ForAll(Sequence(n), With({r: Index(b, Value)}, {x: X0 + (Value - 1) * P, S: r.Bloc = sel, iT: H0 - r.RangMax, iB: H0 - r.RangMin, '
    'yT: 10 + (H0 - r.RangMax) * 36, yB: 10 + (H0 - r.RangMin + 1) * 36, '
    'pT: If(Value > 1, 10 + (H0 - Index(b, Value - 1).RangMax) * 36, 0), pB: If(Value > 1, 10 + (H0 - Index(b, Value - 1).RangMin + 1) * 36, 0)}))}, '
    '"data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'986\' height=\'460\' viewBox=\'0 0 986 460\'>" & '
    '"<path d=\'M" & x0 & " " & SOL & "l10 -7H" & (x1 + 10) & "l-10 7Z\' fill=\'" & k1 & "\'/>" & '
    '"<path d=\'M" & x1 & " " & SOL & "l10 -7V" & (BAS - 7) & "l-10 7Z\' fill=\'" & k2 & "\'/>" & '
    '"<path d=\'M" & x0 & " " & SOL & "H" & x1 & "V" & BAS & "H" & x0 & "Z\' fill=\'" & k3 & "\'/>" & '
    'Concat(Table({s: false, c: lc}, {s: true, c: sc}), "<path d=\'" & Concat(Filter(t, S = s && yT < SOL), "M" & (x + P) & " " & Min(yB, SOL) & "V" & yT & "l10 -7V" & (Min(yB, SOL) - 7) & "Z") & "\' fill=\'" & c & "\'/>") & '
    'Concat(Table({s: false, c: lr}, {s: true, c: sr}), "<path d=\'" & Concat(Filter(t, S = s && yT < SOL), "M" & x & " " & yT & "l10 -7h" & P & "l-10 7Z") & "\' fill=\'" & c & "\'/>") & '
    'Concat(Table({s: false, c: lf}, {s: true, c: sf}), "<path d=\'" & Concat(Filter(t, S = s), "M" & x & " " & yT & "h" & P & "V" & yB & "h-" & P & "Z") & "\' fill=\'" & c & "\'/>") & '
    'Concat(Table({s: false, c: ld}, {s: true, c: sd}), "<path d=\'" & Concat(Filter(t, S = s && Min(iB, H0) > iT), '
    'Concat(Sequence(Min(iB, H0) - iT), "M" & (x + 3) & " " & Nb(10 + (iT + Value) * 36 + 0.5) & "h" & (P - 5))) & "\' stroke=\'" & c & "\'/>") & '
    '"<path d=\'" & Concat(Filter(t, pB > 0 && Min(yB, pB) > Max(yT, pT)), "M" & Nb(x + 0.5) & " " & Max(yT, pT) & "V" & Min(yB, pB)) & "\' stroke=\'" & lc & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, iB >= Max(iT + 1, H0 + 2)), Concat(Sequence(iB - Max(iT + 1, H0 + 2) + 1), "M" & x & " " & (10 + (Max(iT + 1, H0 + 2) + Value - 1) * 36) & "h" & P)) & "\' stroke=\'" & k3 & "\' stroke-width=\'2\'/>" & '
    '"<path d=\'M" & x0 & " " & (SOL + 1) & "H" & x1 & "\' stroke=\'" & cl & "\' stroke-width=\'2\'/>" & '
    'If(IsBlank(et) || IsBlank(sel), "", With({r: LookUp(t, S)}, If(IsBlank(r), "", "<rect x=\'" & (r.x + 3) & "\' y=\'" & (10 + (H0 - RoundDown(RangEtage(et), 0)) * 36 + 3) & "\' width=\'" & (P - 6) & "\' height=\'30\' fill=\'" & ci & "\'/>"))) & '
    '"</svg>"))))));')


def scr_coupe():
    P = 'cou'
    B = 'gBlocs'
    geo = ('With({n: CountRows(gBlocs), H0: Max(Max(gBlocs, RangMax), 0), L0: Min(Min(gBlocs, RangMin), 0)}, '
           'With({P: Max(36, Min(120, RoundDown(860 / Max(n, 1), 0)))}, With({X0: Max(80, Round((986 - n * P) / 2, 0))}, {n: n, H0: H0, L0: L0, P: P, X0: X0})))')
    choisir = lambda bloc, etage: ('Set(gNav, Patch(gNav, {Bloc: ' + bloc + ', Etage: ' + etage + ', Local: ""})); Set(gMsg, "")')
    tours_items = ('=ForAll(Sequence(CountRows(gBlocs)), With({r: Index(gBlocs, Value)}, '
                   '{Bloc: r.Bloc, a: r.RangMin, z: r.RangMax, yT: 10 + (locGeo.H0 - r.RangMax) * 36, yB: 10 + (locGeo.H0 - r.RangMin + 1) * 36, '
                   'iL: If(r.RangMin <= 0 && r.RangMax >= 0, locGeo.H0, locGeo.H0 - r.RangMax), iT: locGeo.H0 - r.RangMax}))')
    premier = 'If(ThisItem.a <= 0 && ThisItem.z >= 0, "N00", CodeEtage(ThisItem.z))'
    tour_tpl = [
        {f'{P}_btnTour': C('Rectangle@2.3.0', {
            'X': '=0', 'Y': '=ThisItem.yT', 'Width': '=locGeo.P', 'Height': '=ThisItem.yB - ThisItem.yT', 'Fill': '=gPal.Transparent',
            'HoverFill': '=RGBA(255, 255, 255, 0.08)', 'PressedFill': '=RGBA(255, 255, 255, 0.14)', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2',
            'BorderColor': '=gPal.Encre2', 'HoverBorderColor': '=gPal.Encre2', 'BorderThickness': '=0',
            'OnSelect': '=' + choisir('ThisItem.Bloc', f'If(gNav.Bloc = ThisItem.Bloc && !IsBlank(gNav.Etage), gNav.Etage, {premier})'),
            'AccessibleLabel': '="Bloc " & ThisItem.Bloc & ", " & (ThisItem.z - ThisItem.a + 1) & " niveaux, de " & CodeEtage(ThisItem.a) & " à " & CodeEtage(ThisItem.z) & If(gNav.Bloc = ThisItem.Bloc, ", choisi", "")',
            'TabIndex': '=0'})},
        {f'{P}_lblTour': lbl('=ThisItem.Bloc', 0, 'ThisItem.yT + (ThisItem.iL - ThisItem.iT) * 36 + 10', 'locGeo.P', 18, 10,
                             '=If(gNav.Bloc = ThisItem.Bloc, gPal.Fond, gPal.Encre)', '=FontWeight.Semibold', Align='=Align.Center')},
    ]
    # Étages du bloc choisi, alignés sur les rangées de la coupe
    et_items = ('=With({r: LookUp(gBlocs, Bloc = gNav.Bloc)}, If(IsBlank(r), Blank(), '
                'ForAll(Sequence(r.RangMax - r.RangMin + 1), {Rang: r.RangMax - Value + 1, Code: CodeEtage(r.RangMax - Value + 1)})))')
    cle = 'gNav.Site & "/" & gNav.Bloc & "/" & ThisItem.Code & "/"'
    et_tpl = [
        {f'{P}_btnEtage': bouton(0, 0, 323, 34, '=' + choisir('gNav.Bloc', 'ThisItem.Code'),
                                 '="Étage " & ThisItem.Code & ", " & Lower(EtageHumain(ThisItem.Code)) & If(gNav.Etage = ThisItem.Code, ", choisi", "")',
                                 Fill='=If(gNav.Etage = ThisItem.Code, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectEtageBarre': rect(0, 0, 3, 34, '=If(gNav.Etage = ThisItem.Code, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_lblEtageCode': lbl('=ThisItem.Code', 20, 0, 60, 34, 11, '=If(gNav.Etage = ThisItem.Code, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold')},
        {f'{P}_lblEtageN': lbl(f'=With({{e: LookUp(colEtagesLus, Cle = {cle})}}, If(IsBlank(e), "", e.N & " locaux"))', 160, 0, 143, 34, 10, '=gPal.Encre2',
                               Align='=Align.Right')},
    ]
    acces_items = ('=Filter(Table({k: "locaux", t: "Locaux", sub: With({e: LookUp(colEtagesLus, Cle = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/")}, '
                   'If(IsBlank(e), "liste de l\'étage", e.N & " locaux")), pret: true}, '
                   f'{{k: gNav.Metier, t: {METIER}.Titre, sub: "en préparation", pret: false}}), k = "locaux" || gNav.Metier <> "locaux")')
    acces_tpl = [
        {f'{P}_btnAcces': bouton(0, 0, 138, 52,
                                 '=If(ThisItem.pret, Navigate(Scr_Etage, ScreenTransition.None), Set(gMsg, ThisItem.t & " à l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc & " : en préparation."))',
                                 '=ThisItem.t & " de l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc & ", " & ThisItem.sub',
                                 BorderColor='=gPal.Bouton', HoverBorderColor='=gPal.Encre2', BorderThickness='=1',
                                 RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4')},
        {f'{P}_lblAccesT': lbl('=ThisItem.t', 12, 7, 100, 22, 11, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblAccesS': lbl('=ThisItem.sub', 12, 28, 100, 18, 10, '=gPal.Encre2')},
        {f'{P}_imgAcces': img('=IcoSvg("suivant", If(ThisItem.pret, gPal.HxAccentTexte, gPal.HxDiscret), false)', 112, 18, 16, 16)},
    ]
    carte_rows = (
        '=With({s: gCarte}, Filter(Table('
        '{l: "Code site", v: s.\'Code Site\' & If(IsBlank(s.\'Numero Site\'), "", " · n° " & s.\'Numero Site\'), sep: true}, '
        '{l: "Catégorie", v: s.Catégorie.Value, sep: false}, '
        f'{{l: "Pôle", v: {POLE_NOM}, sep: false}}, '
        '{l: "Statut", v: s.Statut.Value, sep: false}, '
        '{l: "Lieu-dit", v: s.Lieu_dit, sep: false}, '
        '{l: "Site parent", v: s.\'Site Parent\'.Value, sep: false}, '
        '{l: "Adresse", v: s.rue, sep: true}, '
        '{l: "Localité", v: Trim(s.CP & " " & s.ville) & If(IsBlank(s.pays), "", ", " & s.pays), sep: false}, '
        '{l: "Responsable de site", v: Concat(s.\'Responsable de Site\', DisplayName, ", "), sep: true}, '
        '{l: "Prévention", v: s.\'Responsable Prévention\'.DisplayName, sep: false}, '
        '{l: "Maintenance", v: s.\'Responsable Maintenance\'.DisplayName, sep: false}, '
        '{l: "Sécurité", v: s.\'Responsable Sécurité\'.DisplayName, sep: false}, '
        '{l: "Signalisation", v: s.\'Référent Signalisation\'.DisplayName, sep: false}, '
        '{l: "BIM", v: Concat(s.\'Responsable BIM\', DisplayName, ", "), sep: false}, '
        '{l: "Pharmacie", v: s.Pharmacie, sep: true}, '
        '{l: "Dispatching maintenance", v: s.\'Dispatching Maintenance\'.Value, sep: false}, '
        '{l: "Évacuation", v: If(IsBlank(s.\'Statut Evac\'.Value), "", s.\'Statut Evac\'.Value & If(IsBlank(s.\'Date statut Evac\'), "", ", depuis le " & Text(s.\'Date statut Evac\', "d mmmm yyyy"))), sep: true}'
        '), !(l = "Site parent" && IsBlank(v))))')
    carte_tpl = [
        {f'{P}_rectCarteSep': rect(0, 0, 480, 1, '=gPal.Trait', Visible='=ThisItem.sep')},
        {f'{P}_lblCarteL': lbl('=ThisItem.l', 0, 4, 172, 22, 10, '=gPal.Encre2')},
        {f'{P}_lblCarteV': lbl('=Coalesce(ThisItem.v, "Non renseigné")', 178, 4, 302, 22, 11, '=If(IsBlank(ThisItem.v), gPal.Encre2, gPal.Encre)')},
    ]
    ouvrir_carte = ('=If(locCarte, UpdateContext({locCarte: false}), Set(gT2, Now()); Set(gCarte, LookUp(\'Liste des sites\', ID = gNav.SiteId)); '
                    'Set(gMsCarte, DateDiff(gT2, Now(), TimeUnit.Milliseconds)); UpdateContext({locCarte: true}))')
    ch = [
        {f'{P}_lblTitre': lbl(f'={SITE_NOM}', 88, 76, 700, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl('=LookUp(colSites, ID = gNav.SiteId, ville) & " · " & gNav.Site & " · " & EtenduTexte(gBlocs)', 88, 114, 740, 22, 11, '=gPal.Encre2')},
        {f'{P}_lblAucun': lbl('="Choisissez un bloc : ses étages s\'ouvrent à droite."', 88, 148, 700, 24, 11, '=gPal.Encre', Visible='=IsBlank(gNav.Bloc)')},
        {f'{P}_imgCoupe': img('=CoupeSvg(gBlocs, gNav.Bloc, gNav.Etage, gSombre)', 56, 178, 986, 460, ImagePosition='=ImagePosition.Fill',
                              AccessibleLabel='="Coupe schématique de " & ' + SITE_NOM)},
        {f'{P}_galTours': C('Gallery@2.15.0', {'Items': tours_items, 'X': '=56 + locGeo.X0', 'Y': '=178', 'Width': '=CountRows(gBlocs) * locGeo.P',
                                               'Height': '=460', 'TemplateSize': '=locGeo.P', 'TemplatePadding': '=0',
                                               'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'AccessibleLabel': '="Blocs de " & ' + SITE_NOM + ' & ", par ordre alphabétique"'}, tour_tpl, 'Horizontal')},
        {f'{P}_lblN00': lbl('="N00"', '56 + locGeo.X0 - 56', '178 + 10 + (locGeo.H0 + 1) * 36 - 19', 40, 16, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblLegende': lbl('="Coupe sans échelle, blocs par ordre alphabétique"', 88, 656, 700, 20, 10, '=gPal.Encre2')},
        # Carte d'identité
        {f'{P}_btnCarte': bouton(840, 78, 170, 40, ouvrir_carte, '=If(locCarte, "Fermer la carte d\'identité", "Carte d\'identité du site")',
                                 BorderColor='=gPal.Bouton', HoverBorderColor='=gPal.Encre2', BorderThickness='=1',
                                 RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4')},
        {f'{P}_imgCarte': img('=IcoSvg("carte", gPal.HxEncre, false)', 854, 88, 20, 20)},
        {f'{P}_lblCarte': lbl('="Carte d\'identité"', 882, 78, 124, 40, 11, '=gPal.Encre')},
        # Panneau de droite
        {f'{P}_rectAside': rect(1042, 56, 324, H - 56, '=gPal.Surface')},
        {f'{P}_rectAsideBord': rect(1042, 56, 1, H - 56, '=gPal.Trait')},
        {f'{P}_lblRienT': lbl(f'={METIER}.Titre', 1062, 78, 284, 26, 15, '=gPal.Encre', '=FontWeight.Semibold', Visible='=IsBlank(gNav.Bloc)', Role='=TextRole.Heading2')},
        {f'{P}_lblRien1': lbl(f'={METIER}.Desc', 1062, 112, 284, 66, 11, '=gPal.Encre', Visible='=IsBlank(gNav.Bloc)', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblRien2': lbl(f'=If({METIER}.Pret, "Choisissez un bloc sur la coupe, puis un étage : ses locaux s\'ouvrent en une seule lecture.", '
                              '"Le calque de ce métier sur la coupe est en préparation. Les locaux de chaque étage restent accessibles.")',
                              1062, 184, 284, 60, 10, '=gPal.Encre2', Visible='=IsBlank(gNav.Bloc)', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblBlocT': lbl('="Bloc " & gNav.Bloc & " · " & gNav.Etage', 1062, 76, 220, 26, 15, '=gPal.Encre', '=FontWeight.Semibold',
                              Visible='=!IsBlank(gNav.Bloc)', Role='=TextRole.Heading2')},
        {f'{P}_lblFermer': lbl('="Fermer"', 1290, 76, 56, 26, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Right', Visible='=!IsBlank(gNav.Bloc)',
                               OnSelect='=Set(gNav, Patch(gNav, {Bloc: "", Etage: "", Local: ""}))', TabIndex='=0')},
        {f'{P}_lblHumain': lbl('=EtageHumain(gNav.Etage)', 1062, 104, 284, 22, 11, '=gPal.Encre2', Visible='=!IsBlank(gNav.Bloc)')},
        {f'{P}_galAcces': C('Gallery@2.15.0', {'Items': acces_items, 'X': '=1062', 'Y': '=130', 'Width': '=292', 'Height': '=52', 'TemplateSize': '=52',
                                               'TemplatePadding': '=0', 'WrapCount': '=2', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': '=!IsBlank(gNav.Bloc)', 'AccessibleLabel': '="Accès à l\'étage"'}, acces_tpl, 'Vertical')},
        {f'{P}_rectBande': rect(1043, '56 + 123 + 10 + (locGeo.H0 + 1) * 36', 323, '(locGeo.H0 - locGeo.L0 - locGeo.H0) * 36 + 9',
                                '=If(gSombre, ColorValue("#0A1517"), ColorValue("#E3EAEB"))', Visible='=!IsBlank(gNav.Bloc) && locGeo.L0 < 0')},
        {f'{P}_galEtages': C('Gallery@2.15.0', {'Items': et_items, 'X': '=1043',
                                                'Y': '=56 + 123 + 10 + (locGeo.H0 - LookUp(gBlocs, Bloc = gNav.Bloc, RangMax)) * 36',
                                                'Width': '=323', 'Height': '=CountRows(Self.AllItems) * 36', 'TemplateSize': '=36', 'TemplatePadding': '=0',
                                                'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': '=!IsBlank(gNav.Bloc)',
                                                'AccessibleLabel': '="Étages du bloc " & gNav.Bloc & ", du plus haut au plus bas"'}, et_tpl, 'Vertical')},
        {f'{P}_rectSol': rect(1043, '56 + 121 + 10 + (locGeo.H0 + 1) * 36', 323, 2, '=gPal.Encre2', Visible='=!IsBlank(gNav.Bloc)')},
        # Carte d'identité (au-dessus de la coupe)
        {f'{P}_rectCarteFond': rect(498, 128, 520, 'Min(620, 92 + CountRows(cou_galCarte.AllItems) * 28)', '=gPal.Surface', BorderColor='=gPal.TraitFort',
                                    BorderThickness='=1', Visible='=locCarte')},
        {f'{P}_lblCarteOv': lbl('="Carte d\'identité · Liste des sites"', 518, 144, 430, 18, 10, '=gPal.Encre2', '=FontWeight.Semibold', Visible='=locCarte')},
        {f'{P}_lblCarteNom': lbl("=Coalesce(gCarte.'nom complèt', " + SITE_NOM + ')', 518, 164, 440, 44, 13, '=gPal.Encre', '=FontWeight.Semibold',
                                 Visible='=locCarte', Role='=TextRole.Heading2', VerticalAlign='=VerticalAlign.Top')},  # nom long : deux lignes
        {f'{P}_imgCarteFermer': img('=IcoSvg("fermer", gPal.HxEncre, false)', 968, 140, 36, 36, Visible='=locCarte', PaddingTop='=9', PaddingBottom='=9',
                                    PaddingLeft='=9', PaddingRight='=9', HoverFill='=gPal.Survol', OnSelect='=UpdateContext({locCarte: false})',
                                    AccessibleLabel='="Fermer la carte d\'identité"', TabIndex='=0')},
        {f'{P}_galCarte': C('Gallery@2.15.0', {'Items': carte_rows, 'X': '=518', 'Y': '=212', 'Width': '=480', 'Height': '=Min(520, CountRows(Self.AllItems) * 28)',
                                               'TemplateSize': '=28', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': '=locCarte', 'AccessibleLabel': '="Carte d\'identité du site"'}, carte_tpl, 'Vertical')},
    ] + statut(P, 32, 128) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                        (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'), (SITE_NOM, None)]) + rail(P, 'true')
    vis = ('=Set(gRail, false); UpdateContext({locCarte: false}); Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); '
           f'UpdateContext({{locGeo: {geo}}})')
    return emit_screen('Scr_Coupe', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- Locaux : étage, puis local (lecture seule)
def scr_etage():
    P = 'eta'
    cle = 'gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"'
    charge = ('=With({k: ' + cle + '}, Set(gT1, Now()); Set(gChargeEtage, true); '
              'If(CountRows(colLocaux) > 3000, Clear(colLocaux); Clear(colEtagesLus)); '
              # Lignes entières de HEL-ISE (voir la garde) ; la clé de l'étage est le début du titre.
              # La clé passe par une variable globale : avec k (variable de With), StartsWith n'est pas délégué (avertissement Studio).
              'Set(gCleEtage, k); '
              'IfError(ClearCollect(colTmp, Filter(\'HEL-ISE\', StartsWith(Title, gCleEtage))); RemoveIf(colLocaux, StartsWith(Title, k)); Collect(colLocaux, colTmp); '
              'RemoveIf(colEtagesLus, Cle = k); Collect(colEtagesLus, {Cle: k, Quand: Now(), N: CountRows(colTmp), Ms: DateDiff(gT1, Now(), TimeUnit.Milliseconds)}); Clear(colTmp), '
              'Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser.")); '
              'Set(gMsEtage, DateDiff(gT1, Now(), TimeUnit.Milliseconds)); Set(gChargeEtage, false); Set(gEtageVu, k))')
    lus = f'LookUp(colEtagesLus, Cle = {cle})'
    # Lignes filtrées : comptes et surface se calculent sur elles, pas sur AllItems (une galerie ne charge ses éléments que par paquets).
    filt = (f'Filter(colLocaux, StartsWith(Title, {cle}) && (IsBlank({P}_txtFiltre.Text) || {P}_txtFiltre.Text in Title || '
            f"{P}_txtFiltre.Text in 'Nom local' || {P}_txtFiltre.Text in Service))")
    lignes = f'=SortByColumns({filt}, "Title")'
    num = 'Last(Split(ThisItem.Title, "/")).Value'
    row_tpl = [
        {f'{P}_btnLigne': bouton(0, 0, 'Parent.TemplateWidth', 36, f'=Set(gNav, Patch(gNav, {{Local: {num}}}))',
                                 f'="Local " & {num} & ", " & Coalesce(ThisItem.\'Nom local\', "sans nom") & ", " & Coalesce(ThisItem.Service, "sans service") & If(gNav.Local = {num}, ", ouvert", "")',
                                 Fill=f'=If(gNav.Local = {num}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectLigneSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblNum': lbl(f'={num}', 24, 0, 48, 36, 11, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblNomL': lbl("=ThisItem.'Nom local'", 84, 0, 210, 36, 11, '=gPal.Encre')},
        {f'{P}_lblServ': lbl('=ThisItem.Service', 306, 0, 210, 36, 11, '=gPal.Encre2')},
        {f'{P}_lblM2': lbl('=If(IsBlank(ThisItem.Surface), "", Text(ThisItem.Surface, If(Mod(ThisItem.Surface, 1) = 0, "0", "0.0")))', 528, 0, 52, 36, 11, '=gPal.Encre', Align='=Align.Right')},
    ]
    local = f'LookUp(colLocaux, StartsWith(Title, {cle}) && Last(Split(Title, "/")).Value = gNav.Local)'
    champs = (f'=With({{l: {local}}}, Table('
              '{c: "Surface", v: If(IsBlank(l.Surface), "", Text(l.Surface, If(Mod(l.Surface, 1) = 0, "0", "0.0")) & " m²")}, '
              '{c: "Périmètre", v: If(IsBlank(l.Périmètre), "", Text(l.Périmètre, If(Mod(l.Périmètre, 1) = 0, "0", "0.0")) & " m")}, '
              "{c: \"Département\", v: l.'Nom du Département'}, "
              "{c: \"Existe\", v: l.'Existe?'}, "
              '{c: "Code", v: l.Code}, {c: "Service", v: l.Service}))')
    champ_tpl = [
        {f'{P}_lblChampC': lbl('=ThisItem.c', 0, 0, 148, 18, 10, '=gPal.Encre2')},
        {f'{P}_lblChampV': lbl('=Coalesce(ThisItem.v, "Non renseigné")', 0, 18, 148, 24, 11, '=If(IsBlank(ThisItem.v), gPal.Encre2, gPal.Encre)')},
    ]
    blocs_dd = 'gBlocs'
    niv_items = ('=With({r: LookUp(gBlocs, Bloc = gNav.Bloc)}, If(IsBlank(r), Blank(), '
                 'ForAll(Sequence(r.RangMax - r.RangMin + 1), {Code: CodeEtage(r.RangMax - Value + 1)})))')
    niv_cle = 'gNav.Site & "/" & gNav.Bloc & "/" & ThisItem.Code & "/"'
    niv_tpl = [
        {f'{P}_btnNiv': bouton(0, 0, 270, 36, '=Set(gNav, Patch(gNav, {Etage: ThisItem.Code, Local: ""})); Reset(' + P + '_txtFiltre); Select(' + P + '_btnVoir)',
                               '="Étage " & ThisItem.Code & ", " & Lower(EtageHumain(ThisItem.Code)) & If(gNav.Etage = ThisItem.Code, ", ouvert", "")',
                               Fill='=If(gNav.Etage = ThisItem.Code, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectNivBarre': rect(0, 0, 3, 36, '=If(gNav.Etage = ThisItem.Code, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_lblNivCode': lbl('=ThisItem.Code', 16, 0, 60, 36, 11, '=If(gNav.Etage = ThisItem.Code, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold')},
        {f'{P}_lblNivH': lbl('=EtageHumain(ThisItem.Code)', 76, 0, 110, 36, 10, '=gPal.Encre2')},
        {f'{P}_lblNivN': lbl(f'=With({{e: LookUp(colEtagesLus, Cle = {niv_cle})}}, If(IsBlank(e), "", e.N & ""))', 190, 0, 66, 36, 10, '=gPal.Encre2',
                             Align='=Align.Right')},
    ]
    pn = lambda nom, x, w: {f'{P}_rect{nom}': rect(x, 144, w, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1',
                                                    RadiusTopLeft='=6', RadiusTopRight='=6', RadiusBottomLeft='=6', RadiusBottomRight='=6')}
    vu = (f'=Set(gRail, false); If(IsBlank(gBlocs) || IsEmpty(gBlocs) || !(gNav.Bloc in gBlocs.Bloc), Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site))); '
          f'Select({P}_btnVoir)')
    ch = [
        # Lieu
        {f'{P}_btnSite': bouton(72, 72, f'Len({SITE_NOM}) * 8.4 + 46', 40, '=Navigate(Scr_Coupe, ScreenTransition.None)', '="Revenir à la coupe de " & ' + SITE_NOM,
                                BorderColor='=gPal.Bouton', HoverBorderColor='=gPal.Encre2', BorderThickness='=1',
                                RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4')},
        {f'{P}_imgSite': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblSite': lbl(f'={SITE_NOM}', 106, 72, f'Len({SITE_NOM}) * 8.4 + 4', 40, 11, '=gPal.Encre')},
        {f'{P}_lblLieu': lbl('="Bloc " & gNav.Bloc & " · " & gNav.Etage', f'{P}_btnSite.X + {P}_btnSite.Width + 20', 64, 400, 34, 21, '=gPal.Encre',
                             '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblLieuH': lbl('=EtageHumain(gNav.Etage)', f'{P}_btnSite.X + {P}_btnSite.Width + 20', 98, 400, 20, 10, '=gPal.Encre2')},
        {f'{P}_lblLu': lbl(f'=If(gChargeEtage, "Lecture en cours…", With({{e: {lus}}}, If(IsBlank(e), "", e.N & " locaux · lus à " & Text(e.Quand, "hh:mm"))))',
                           900, 72, 300, 40, 10, '=gPal.Encre2', Align='=Align.Right', Live='=Live.Polite')},
        {f'{P}_lblActualiser': lbl('="Actualiser"', 1216, 72, 90, 40, 11, '=gPal.AccentTexte', Underline='=true', OnSelect=f'=Select({P}_btnCharger)',
                                   TabIndex='=0', DisplayMode='=If(gChargeEtage, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # Panneau des étages
        pn('Nav', 72, 272),
        {f'{P}_lblBloc': lbl('="Bloc"', 88, 160, 60, 36, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_ddBloc': C('Classic/DropDown@2.3.1', {
            'Items': f'={blocs_dd}', 'Value': '=Bloc', 'Default': '=gNav.Bloc', 'X': '=150', 'Y': '=160', 'Width': '=178', 'Height': '=36',
            'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'ChevronBackground': '=gPal.Fond', 'ChevronFill': '=gPal.Encre2', 'HoverFill': '=gPal.Survol', 'SelectionFill': '=gPal.Actif',
            'PressedFill': '=gPal.Actif', 'AccessibleLabel': '="Bloc"',
            'OnChange': '=Set(gNav, Patch(gNav, {Bloc: Self.Selected.Bloc, Etage: If(Self.Selected.RangMin <= 0 && Self.Selected.RangMax >= 0, "N00", '
                        'CodeEtage(Self.Selected.RangMax)), Local: ""})); Select(' + P + '_btnVoir)'})},
        {f'{P}_galNiv': C('Gallery@2.15.0', {'Items': niv_items, 'X': '=73', 'Y': '=210', 'Width': '=270', 'Height': '=536', 'TemplateSize': '=36',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'AccessibleLabel': '="Étages du bloc " & gNav.Bloc & ", du plus haut au plus bas"'}, niv_tpl, 'Vertical')},
        # Liste des locaux
        pn('Liste', 360, 614),
        {f'{P}_lblListeT': lbl(f'=With({{e: {lus}}}, If(IsBlank(e), "Locaux de l\'étage", e.N & " locaux"))', 384, 162, 330, 26, 15, '=gPal.Encre', '=FontWeight.Semibold',
                               Role='=TextRole.Heading2')},
        {f'{P}_lblListeD': lbl(f'=If({lus}.N >= 2000, "Liste incomplète : plus de 2 000 locaux. Choisissez un étage plus précis.", '
                               f'If(IsBlank({P}_txtFiltre.Text), "Triés par numéro", CountRows({filt}) & " correspondent au filtre"))',
                               384, 188, 330, 20, 10, f'=If({lus}.N >= 2000, gPal.Danger, gPal.Encre2)')},
        {f'{P}_txtFiltre': C('Classic/TextInput@2.3.2', {
            'X': '=714', 'Y': '=164', 'Width': '=236', 'Height': '=36', 'Default': '=""', 'HintText': '="Filtrer : numéro, nom, service"', 'Font': FONT, 'Size': '=11',
            'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'HoverBorderColor': '=gPal.Encre2',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=12', 'DelayOutput': '=true',
            'RadiusTopLeft': '=4', 'RadiusTopRight': '=4', 'RadiusBottomLeft': '=4', 'RadiusBottomRight': '=4', 'AccessibleLabel': '="Filtrer les locaux de l\'étage"'})},
        {f'{P}_rectEntetes': rect(361, 220, 612, 34, '=gPal.Transparent', BorderColor='=gPal.Trait', BorderThickness='=0')},
        {f'{P}_lblHNum': lbl('="N°"', 384, 220, 48, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblHNom': lbl('="Nom"', 444, 220, 210, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblHServ': lbl('="Service"', 666, 220, 210, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblHM2': lbl('="m²"', 888, 220, 52, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right')},
        {f'{P}_galLocaux': C('Gallery@2.15.0', {'Items': lignes, 'X': '=361', 'Y': '=254', 'Width': '=612', 'Height': '=460', 'TemplateSize': '=36',
                                                'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                                'AccessibleLabel': '="Locaux de l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc'}, row_tpl, 'Vertical')},
        {f'{P}_lblVide': lbl(f'=If(gChargeEtage, "Lecture des locaux de l\'étage…", "Aucun local encodé à cet étage dans HEL-ISE.")', 384, 270, 560, 24, 11,
                             '=gPal.Encre2', Visible=f'=IsEmpty({P}_galLocaux.AllItems) && IsBlank({P}_txtFiltre.Text)')},
        {f'{P}_lblPied': lbl(f'="Surface totale : " & Text(Sum({filt}, Surface), "# ##0") & " m²" & With({{e: {lus}}}, If(IsBlank(e.Ms), "", " · lecture en " & e.Ms & " ms"))', 384, 718, 560, 22, 10,
                             '=gPal.Encre2', Visible=f'=!IsEmpty({P}_galLocaux.AllItems)')},
        # Fiche du local
        pn('Fiche', 990, 360),
        {f'{P}_lblFicheVide': lbl('="Choisissez un local dans la liste : sa fiche s\'ouvre ici."', 1014, 168, 312, 44, 11, '=gPal.Encre2',
                                  Visible=f'=IsBlank({local})')},
        {f'{P}_lblFicheCode': lbl(f'={local}.Title', 1014, 162, 312, 20, 10, '=gPal.Encre2', Visible=f'=!IsBlank({local})')},
        {f'{P}_lblFicheNom': lbl(f'=gNav.Local & " · " & Coalesce({local}.\'Nom local\', "sans nom")', 1014, 184, 312, 52, 15, '=gPal.Encre', '=FontWeight.Semibold',
                                 Visible=f'=!IsBlank({local})', Role='=TextRole.Heading2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_galChamps': C('Gallery@2.15.0', {'Items': champs, 'X': '=1014', 'Y': '=244', 'Width': '=320', 'Height': '=3 * 52', 'TemplateSize': '=52',
                                                'TemplatePadding': '=0', 'WrapCount': '=2', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                                'BorderThickness': '=0', 'Visible': f'=!IsBlank({local})', 'AccessibleLabel': '="Fiche du local"'}, champ_tpl, 'Vertical')},
        {f'{P}_btnConstat': bouton(1014, 420, 148, 40, '=Set(gMsg, "Noter un constat : module Entretien, en préparation.")', '="Noter un constat, en préparation"',
                                   Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4',
                                   RadiusBottomRight='=4', Visible=f'=!IsBlank({local})')},
        {f'{P}_lblConstat': lbl('="Noter un constat"', 1014, 420, 148, 40, 11, '=gPal.Fond', '=FontWeight.Semibold', Align='=Align.Center',
                                Visible=f'=!IsBlank({local})')},
        {f'{P}_btnDemande': bouton(1170, 420, 156, 40, '=Set(gMsg, "Demander un changement : la demande Heloise arrive avec le module Locaux, étape suivante.")',
                                   '="Demander un changement, en préparation"', BorderColor='=gPal.Bouton', HoverBorderColor='=gPal.Encre2', BorderThickness='=1',
                                   RadiusTopLeft='=4', RadiusTopRight='=4', RadiusBottomLeft='=4', RadiusBottomRight='=4', Visible=f'=!IsBlank({local})')},
        {f'{P}_lblDemande': lbl('="Demander un changement"', 1170, 420, 156, 40, 10, '=gPal.Encre', Align='=Align.Center',
                                Visible=f'=!IsBlank({local})')},
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=charge)},
        # Lecture de l'étage : appelée à l'ouverture de l'écran et à chaque changement d'étage ou de bloc.
        # (Un minuteur dont Start vaut déjà vrai à l'ouverture ne démarre pas : constaté en aperçu, 08/12.)
        {f'{P}_btnVoir': lbl('=""', 1, 0, 1, 1, 8, '=gPal.Transparent',
                             OnSelect=f'=If(IsBlank(LookUp(colEtagesLus, Cle = {cle} && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), '
                                      f'Select({P}_btnCharger), Set(gEtageVu, {cle}))')},
    ] + statut(P, 32, 76) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                       (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
                                       (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
                                       ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', None)]) + rail(P, 'If(gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None))')
    return emit_screen('Scr_Etage', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vu, 'OnHidden': f'=Reset({P}_txtFiltre)'}, 'Children': ch})


if __name__ == '__main__':
    en = formulas_en()
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(to_fr(en))
    for nom, f in [('Scr_Garde', scr_garde), ('Scr_Pole', scr_pole), ('Scr_Site', scr_site), ('Scr_Coupe', scr_coupe), ('Scr_Etage', scr_etage)]:
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(f())
    print({p: os.path.getsize(f'{OUT}/{p}') for p in ['App.Formulas.fr.pfx']}, os.listdir(f'{OUT}/screens'))
