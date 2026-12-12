# Proposition 3 de la maquette Sécurité incendie (INC TR3 : trois tables ECC sur la proposition 2 illustrée, 12/12/2026).
# Décisions : rounds/INC/TR3/DECISIONS_TR3.md. Données : rounds/INC/DONNEES*.md et rounds/INC/maquette/*.json.
# Couleurs : uniquement celles de gPal (PalSombre, PalClair, v10/App.Formulas.fr.pfx l.4-160).
# Coupe : portage fidèle de BlocsDe, GeoCoupe, CoupeSvg et SilhouetteSvg (l.237, 242, 243, 239).
import json, os, re
from collections import defaultdict
import base
from base import D, P, DATA, ecrire
from icones import svg as _svg, ICONES, GROUPES, nouvelles, REPRISES
import anime

S = dict(Fond='#0E1B1D', Surface='#15272A', Trait='#26393C', Selection='#12393B', Actif='#173A3C', Encre='#E4EEEE', Encre2='#A3B8BA',
         AccentTexte='#5FD0CA', Picto='#8FD6D1', Chaud='#E39A4B', ChaudFond='#E39A4B', SurChaud='#0E1B1D', Alerte='#E0A84A', Bouton='#5E7C7F',
         Inactif='#1B2E31', Focus='#5FD0CA', Discret='#4A6166', Barre='#2C8A85', Ligne='#1E3134', SurAccent='#0E1B1D', Accent='#2BB5AF', Contour='#5FD0CA', sombre=True)
C = dict(Fond='#F3F6F6', Surface='#FFFFFF', Trait='#D6E0E1', Selection='#E6F4F3', Actif='#E6F4F3', Encre='#0F2A2F', Encre2='#4A6166',
         AccentTexte='#007A75', Picto='#044550', Chaud='#B8610F', ChaudFond='#A4520B', SurChaud='#FFFFFF', Alerte='#9A5B00', Bouton='#8DA3A6',
         Inactif='#EEF2F2', Focus='#044550', Discret='#8DA3A6', Barre='#009E99', Ligne='#E3EAEB', SurAccent='#FFFFFF', Accent='#009E99', Contour='#044550', sombre=False)
K = S

# ------------------------------------------------------------------ données
R_ = os.path.join(D, '..', '..', 'rounds', 'INC', 'maquette')
ET = [r for r in DATA['etages'] if r['bloc'] not in ('NA', 'TOUS')]
IDX = {(r['bloc'], r['etage']): r for r in ET}
EX = [r for r in ET if r['extincteurs']]
def s_(k): return sum(r['extincteurs'][k] for r in EX)
TOT, OK, NE, NA, DIS = s_('total'), s_('ok'), s_('nok_expire'), s_('nok_autre'), s_('disparu')
NOK = NE + NA; ATR = NOK + DIS
assert (TOT, OK, NE, NA, DIS, ATR) == (296, 124, 121, 29, 22, 172)
BLA = json.load(open(os.path.join(R_, 'chj_blocA_extincteurs.json'), encoding='utf-8'))['extincteurs']
CHN = json.load(open(os.path.join(R_, 'chn_plans.json'), encoding='utf-8'))['fichiers']
ESSAI = 'CHJ/A/08/09/EXTIN03'           # valeurs d'essai (DONNEES.md l.27-28) : comptée et nommée (L.9, AVIS_SIPP l.65)
assert any(r['titre'] == ESSAI and r['statut'] == 'Disparu' for r in BLA)
LU_COUPE, LU_BLOC, COMPTE = 'lus le 12/12/2026 à 12 h 30', 'lus le 12/12/2026 à 13 h 10', 'comptés le 12/12/2026 à 00 h'

def rang(e):
    try:
        if e.startswith('S-'): return -int(e[2:4])
        if e.startswith('N') and len(e) >= 3: return int(e[1:3]) + (.5 if e.endswith('b') else 0)
    except Exception: return None
def humain(e):
    if e == 'N00': return 'rez-de-chaussée'
    if e.endswith('b'): return 'niveau intermédiaire'
    n = abs(int(rang(e)))
    return ('1er' if n == 1 else f'{n}e') + (' sous-sol' if e.startswith('S') else ' étage')

# ------------------------------------------------------------------ coupe et silhouette de l'appli
def blocs_de(rows):
    B = defaultdict(list)
    for r in rows:
        if rang(r['etage']) is not None: B[r['bloc']].append(r)
    out = [{'Bloc': b, 'RangMin': min(int(rang(r['etage']) // 1) for r in m), 'RangMax': max(int(rang(r['etage']) // 1) for r in m),
            'Niveaux': [r['etage'] for r in m]} for b, m in B.items()]
    return sorted(out, key=lambda x: x['Bloc'].lower())
BLOCS = blocs_de(ET)
def geo(b):
    n = max(len(b), 1); H0 = max(max(x['RangMax'] for x in b), 0); L0 = min(min(x['RangMin'] for x in b), 0)
    P_ = max(36, min(120, 860 // n)); R = max(20, min(64, 420 // (H0 - L0 + 1)))
    T0 = max(14, round((450 - (H0 - L0 + 1) * R) / 2))
    return dict(n=n, H0=H0, L0=L0, P=P_, R=R, X0=max(80, round((986 - n * P_) / 2)), T0=T0, YN=T0 + (H0 - L0 + 1) * R + 16)
G = geo(BLOCS)
assert (G['n'], G['P'], G['R'], G['H0'], G['L0']) == (23, 37, 35, 8, -3) and [b['Bloc'] for b in BLOCS][:3] == ['A', 'Add', 'AdG']

def coupe_svg(sombre):
    b, g = BLOCS, G
    n, H0, L0, P_, R, T, X0 = g['n'], g['H0'], g['L0'], g['P'], g['R'], g['T0'], g['X0']
    k1, k2, k3, lc, lr, lf, ld, cl = (('#22373A', '#15272A', '#0A1517', '#2A4446', '#748F91', '#4D6C6E', '#3E5B5C', '#A3B8BA') if sombre else
                                      ('#D3DEDF', '#E3EAEB', '#C9D6D7', '#6E8A8D', '#9FB4B6', '#B7C7C9', '#8DA3A6', '#4A6166'))
    SOL = T + (H0 + 1) * R; BAS = T + (H0 - L0 + 1) * R + 10; x0 = X0 - 12; x1 = X0 + n * P_ + 12
    t = []
    for i, r in enumerate(b):
        d = dict(x=X0 + i * P_, iT=H0 - r['RangMax'], iB=H0 - r['RangMin'], yT=T + (H0 - r['RangMax']) * R, yB=T + (H0 - r['RangMin'] + 1) * R, pT=0, pB=0)
        if i: d['pT'] = T + (H0 - b[i - 1]['RangMax']) * R; d['pB'] = T + (H0 - b[i - 1]['RangMin'] + 1) * R
        t.append(d)
    s = f'<svg aria-hidden="true" width="986" height="460" viewBox="0 0 986 460" style="position: absolute; left: 0; top: 0">'
    s += f'<path d="M{x0} {SOL}l10 -7H{x1 + 10}l-10 7Z" fill="{k1}"/><path d="M{x1} {SOL}l10 -7V{BAS - 7}l-10 7Z" fill="{k2}"/><path d="M{x0} {SOL}H{x1}V{BAS}H{x0}Z" fill="{k3}"/>'
    s += '<path d="' + ''.join(f"M{d['x'] + P_} {min(d['yB'], SOL)}V{d['yT']}l10 -7V{min(d['yB'], SOL) - 7}Z" for d in t if d['yT'] < SOL) + f'" fill="{lc}"/>'
    s += '<path d="' + ''.join(f"M{d['x']} {d['yT']}l10 -7h{P_}l-10 7Z" for d in t if d['yT'] < SOL) + f'" fill="{lr}"/>'
    s += '<path d="' + ''.join(f"M{d['x']} {d['yT']}h{P_}V{d['yB']}h-{P_}Z" for d in t) + f'" fill="{lf}"/>'
    s += '<path d="' + ''.join(''.join(f"M{d['x'] + 3} {T + (d['iT'] + v) * R + .5}h{P_ - 5}" for v in range(1, min(d['iB'], H0) - d['iT'] + 1)) for d in t if min(d['iB'], H0) > d['iT']) + f'" stroke="{ld}"/>'
    s += '<path d="' + ''.join(f"M{d['x'] + .5} {max(d['yT'], d['pT'])}V{min(d['yB'], d['pB'])}" for d in t if d['pB'] > 0 and min(d['yB'], d['pB']) > max(d['yT'], d['pT'])) + f'" stroke="{lc}"/>'
    s += '<path d="' + ''.join(''.join(f"M{d['x']} {T + (max(d['iT'] + 1, H0 + 2) + v - 1) * R}h{P_}" for v in range(1, d['iB'] - max(d['iT'] + 1, H0 + 2) + 2)) for d in t if d['iB'] >= max(d['iT'] + 1, H0 + 2)) + f'" stroke="{k3}" stroke-width="2"/>'
    s += f'<path d="M{x0} {SOL + 1}H{x1}" stroke="{cl}" stroke-width="2"/></svg>'
    return s, SOL, x1

def silhouette(b, sombre=True, w=534, h=240):
    n = max(len(b), 1); H0 = max(max(x['RangMax'] for x in b), 0); L0 = min(min(x['RangMin'] for x in b), 0)
    cs, csous, cc, cr, cf, cl = ('#0A1517', '#3E5B5C', '#2A4446', '#748F91', '#4D6C6E', '#A3B8BA') if sombre else ('#DCE5E6', '#B7C7C9', '#6E8A8D', '#9FB4B6', '#C4D2D3', '#4A6166')
    w_ = min(40, 247 / n); h_ = min(14, 66 / (H0 + 1), 24 / -L0 if L0 < 0 else 14); d = min(5, w_ / 3); X0 = (262 - n * w_) / 2
    x0, x1 = X0 - 6, X0 + n * w_ + 6
    t = []
    for i, r in enumerate(b):
        t.append(dict(x=X0 + i * w_, a=r['RangMin'], z=r['RangMax'], yT=84 - (r['RangMax'] + 1) * h_, yB=84 - r['RangMin'] * h_, pz=b[i - 1]['RangMax'] if i else -99))
    f = lambda v: f'{v:.2f}'.rstrip('0').rstrip('.')
    s = f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 267 120">'
    s += f'<path d="M{f(x0)} 84H{f(x1)}V{f(min(118, 84 + max(-L0, 1) * h_ + 6))}H{f(x0)}Z" fill="{cs}"/>'
    s += '<path d="' + ''.join(f"M{f(q['x'])} 84h{f(w_)}V{f(q['yB'])}h-{f(w_)}Z" for q in t if q['a'] < 0) + f'" fill="{csous}"/>'
    s += '<path d="' + ''.join(''.join(f"M{f(q['x'] + 1)} {f(84 + v * h_)}h{f(w_ - 2)}" for v in range(1, -q['a'])) for q in t if q['a'] < -1) + f'" stroke="{cs}"/>'
    s += '<path d="' + ''.join(f"M{f(q['x'] + .5)} 84V{f(q['yB'])}" for q in t if q['a'] < 0 and n > 1) + f'" stroke="{cs}"/>'
    s += '<path d="' + ''.join(f"M{f(q['x'] + w_)} 84V{f(q['yT'])}l{f(d)} -{f(d * .8)}V{f(84 - d * .8)}Z" for q in t if q['z'] >= 0) + f'" fill="{cc}"/>'
    s += '<path d="' + ''.join(f"M{f(q['x'])} {f(q['yT'])}l{f(d)} -{f(d * .8)}h{f(w_)}l-{f(d)} {f(d * .8)}Z" for q in t if q['z'] >= 0) + f'" fill="{cr}"/>'
    s += '<path d="' + ''.join(f"M{f(q['x'])} {f(q['yT'])}h{f(w_)}V84h-{f(w_)}Z" for q in t if q['z'] >= 0) + f'" fill="{cf}"/>'
    s += '<path d="' + ''.join(''.join(f"M{f(q['x'] + 1)} {f(q['yT'] + v * h_ + .5)}h{f(w_ - 2)}" for v in range(1, q['z'] + 1)) for q in t if q['z'] > 0) + f'" stroke="{csous}"/>'
    s += '<path d="' + ''.join(f"M{f(q['x'] + .5)} {f(84 - (min(q['z'], q['pz']) + 1) * h_)}V84" for q in t if q['z'] >= 0 and q['pz'] >= 0) + f'" stroke="{cc}"/>'
    s += f'<path d="M{f(x0)} 84.75H{f(x1)}" stroke="{cl}" stroke-width="1.5"/></svg>'
    return s

# ------------------------------------------------------------------ socle visuel (gPal)
def ico(nom, coul, t=16, acc=None, sw=1.5):
    return _svg(nom, coul, acc or K['Picto'], t, sw)
def gris(txt): return f'<span style="color: {K["Encre2"]}">{txt}</span>'
def nb(n): return f'{n:,}'.replace(',', ' ')

def chrome(fil_html):
    e = re.sub(r'(<nav aria-label="Fil d\'Ariane"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + '\n  ' + fil_html + '\n ' + m.group(3), base.entete, flags=re.S)
    e = e.replace('Aller à : site, étage, local, extincteur', 'Aller à : A +1, CHN reva, CHJ/A/N00/013').replace('#2E5A60', 'rgba(255, 255, 255, 0.35)')
    r = base.rail
    if not K['sombre']:
        for a, b in (('#073A43', '#044550'), ('#B9CCCD', '#D6E0E1'), ('#DCE6E7', '#FFFFFF'), ('Thème clair', 'Vert sombre')):
            e = e.replace(a, b)
        for a, b in (('#15272A', '#FFFFFF'), ('#26393C', '#D6E0E1'), ('#A3B8BA', '#4A6166'), ('#12393B', '#E6F4F3'), ('#5FD0CA', '#007A75'), ('#E39A4B', '#B8610F')):
            r = r.replace(a, b)
    out = e + '\n\n' + r
    out = out.replace(f'd="{anime.EXT_D}"', f'd="{anime.FLAMME_D}"').replace('d="M9 15h6"', f'd="{anime.FLAMME_A}"')
    return out

def page(titre, corps, w=1366, h=768):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
a{{color:{K['AccentTexte']}}}
.mi button{{font-family:inherit;cursor:pointer}}
.mi a:focus-visible,.mi button:focus-visible{{outline:2px solid {K['Focus']};outline-offset:1px}}
</style>
</helmet>
<div class="mi" style="width: {w}px; height: {h}px; position: relative; overflow: hidden; background: {K['Fond']}; color: {K['Encre']}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px; font-variant-numeric: tabular-nums">
{corps}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

def bande(fait, tech, icone='date', alerte=False):
    return (f'<div role="{"alert" if alerte else "note"}" style="position: absolute; left: 56px; top: 56px; width: 1310px; height: 30px; box-sizing: border-box; padding: 0 16px; '
            f'display: flex; align-items: center; gap: 8px; background: {K["Surface"]}; border-bottom: 1px solid {K["Bouton"] if alerte else K["Trait"]}; color: {K["Encre2"]}; font-size: 11px; white-space: nowrap; overflow: hidden">'
            + (ico('alerte', K['Encre'], 16) if alerte else ico(icone, K['Encre2'], 16)) +
            f'<span style="flex: 1; overflow: hidden; text-overflow: ellipsis"><b style="color: {K["Encre"]}; font-weight: 600">{fait}</b> · {tech}</span>'
            f'<a href="#" style="display: inline-flex; align-items: center; gap: 5px; color: {K["Encre2"]}; text-decoration: underline">{ico("sources", K["Encre2"], 16)}Sources et définitions</a>'
            f'<span style="display: inline-flex; align-items: center; gap: 5px; color: {K["Encre"]}; margin-left: 10px">{ico("cadenas", K["Encre"], 16)}Lecture seule : MIHA consulte, n\'écrit rien</span></div>')

def pastille(nom, t=32, vide=False):
    if vide:
        return (f'<span aria-hidden="true" style="width: {t}px; height: {t}px; box-sizing: border-box; flex-shrink: 0; display: inline-flex; align-items: center; justify-content: center; '
                f'border: 1px solid {K["Trait"]}">{ico(nom, K["Encre2"], 20, K["Encre2"])}</span>')
    return (f'<span aria-hidden="true" style="width: {t}px; height: {t}px; box-sizing: border-box; flex-shrink: 0; display: inline-flex; align-items: center; justify-content: center; '
            f'background: {K["Selection"]}">{ico(nom, K["Encre"], 20 if t < 40 else 32)}</span>')

def h1(txt, sous, icone, droite=''):
    return (f'<div style="position: absolute; left: 72px; top: 96px; display: flex; align-items: center; gap: 12px; width: 1278px; height: 32px">{pastille(icone, 32)}'
            f'<h1 style="margin: 0; font-size: 24px; line-height: 30px; font-weight: 600; white-space: nowrap">{txt}</h1>'
            f'<span style="font-size: 13px; color: {K["Encre2"]}; padding-top: 4px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{sous}</span>'
            f'<span style="flex: 1"></span>{droite}</div>')

def lien(icone, txt, href='#'):
    return f'<a href="{href}" style="display: inline-flex; align-items: center; gap: 6px; font-size: 13px; color: {K["AccentTexte"]}; text-decoration: none; white-space: nowrap">{ico(icone, K["AccentTexte"], 16, K["AccentTexte"])}{txt}</a>'

def btn(txt, href='#', prim=False, icone=None, inactif=False, w=None):
    if inactif:
        st = f'background: {K["Inactif"]}; color: {K["Encre2"]}; border: 1px solid {K["Inactif"]}'; c = K['Encre2']
    elif prim:
        st = f'background: {K["AccentTexte"]}; color: {K["SurAccent"]}; border: 1px solid {K["AccentTexte"]}; font-weight: 600'; c = K['SurAccent']
    else:
        st = f'background: transparent; color: {K["Encre"]}; border: 1px solid {K["Bouton"]}'; c = K['Encre']
    ic = ico(icone, c, 16, c) if icone else ''
    return (f'<a href="{href}"{" aria-disabled=\"true\"" if inactif else ""} style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; box-sizing: border-box; '
            f'text-decoration: none; font-size: 13px; white-space: nowrap; {"width: " + str(w) + "px; justify-content: center; padding: 0 8px; " if w else ""}{st}">{ic}{txt}</a>')

def chip(txt, actif=False, icone=None, coul=None, inactif=False):
    if inactif:
        return f'<span aria-disabled="true" style="height: 28px; padding: 0 11px; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; background: {K["Inactif"]}; color: {K["Encre2"]}">{txt}</span>'
    ic = ico(icone, coul or K['Encre2'], 16, coul or K['Encre2']) if icone else ''
    return (f'<button type="button" aria-pressed="{"true" if actif else "false"}" style="height: 28px; padding: 0 11px; font-size: 13px; display: inline-flex; align-items: center; gap: 6px; '
            f'border: 1px solid {K["AccentTexte"] if actif else K["Bouton"]}; background: {K["Actif"] if actif else "transparent"}; color: {K["Encre"]}">{ic}{txt}</button>')

def badge(kind, txt):
    if kind == 'dis':
        return (f'<span style="display: inline-flex; align-items: center; gap: 5px; height: 22px; padding: 0 8px; box-sizing: border-box; background: {K["ChaudFond"]}; color: {K["SurChaud"]}; '
                f'font-weight: 600; font-size: 13px; white-space: nowrap">{ico("disparu", K["SurChaud"], 16, None, 2)}{txt}</span>')
    nom = {'exp': 'expire', 'nok': 'nok', 'ok': 'ok'}[kind]
    coul = K['Chaud'] if kind in ('exp', 'nok') else K['AccentTexte']
    return (f'<span style="display: inline-flex; align-items: center; gap: 5px; height: 22px; padding: 0 8px; box-sizing: border-box; border: 1px solid {K["Bouton"]}; color: {K["Encre"]}; '
            f'font-size: 13px; white-space: nowrap">{ico(nom, coul, 16, None, 2)}{txt}</span>')

def cle(k, v, icone=None, w=150):
    ic = ico(icone, K['Encre2'], 16, K['Encre2']) if icone else '<span style="width: 16px; flex-shrink: 0"></span>'
    return (f'<div style="display: flex; align-items: flex-start; gap: 8px; padding: 6px 0; border-top: 1px solid {K["Trait"]}; font-size: 13px; line-height: 18px">'
            f'{ic}<span style="width: {w - 24}px; flex-shrink: 0; color: {K["Encre2"]}">{k}</span><span style="min-width: 0">{v}</span></div>')

def panneau(x, y, w, h, corps, label, pad=16):
    return (f'<aside aria-label="{label}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {K["Surface"]}; '
            f'border: 1px solid {K["Trait"]}; box-sizing: border-box; padding: {pad}px; overflow: hidden">{corps}</aside>')

def titre(txt, icone=None, sous=None, t=18):
    return (f'<h2 style="margin: 0 0 {4 if sous else 10}px; display: flex; align-items: center; gap: 8px; font-size: {t}px; line-height: 24px; font-weight: 600">'
            + (ico(icone, K['Encre'], 20) if icone else '') + f'{txt}</h2>'
            + (f'<p style="margin: 0 0 10px; font-size: 13px; line-height: 16px; color: {K["Encre2"]}">{sous}</p>' if sous else ''))

def ligne_sel(corps, sel=False, h=34, href='#', label=''):
    st = f'background: {K["Actif"]}; box-shadow: inset 3px 0 0 {K["AccentTexte"]}' if sel else ''
    return (f'<a href="{href}" aria-label="{label}"{" aria-current=\"true\"" if sel else ""} style="display: flex; align-items: center; gap: 12px; height: {h}px; padding: 0 12px; box-sizing: border-box; '
            f'border-top: 1px solid {K["Trait"]}; color: {K["Encre"]}; text-decoration: none; font-size: 13px; {st}">{corps}</a>')

FIL_PO1 = ('PO1', 'P3_Main.dc.html'); FIL_CHJ = ('CHJ', 'P3_Coupe.dc.html')
def fil(*parts):
    h = base.fil(*parts)
    if not parts:
        h = h.replace('<span>Sécurité incendie</span>', '<span style="color: #FFFFFF; font-weight: 600">Sécurité incendie</span>')
    elif 'P3_Accueil' not in h:
        h = h.replace('<span>Sécurité incendie</span>', '<a href="P3_Accueil.dc.html" style="color: #B9CCCD; text-decoration: none">Sécurité incendie</a>')
    return h if K['sombre'] else h.replace('#B9CCCD', '#D6E0E1')
BANDE_COUPE = ('Extincteurs : fiches créées le 10/06/2026, date de la visite non encodée', f'{LU_COUPE} · locaux {COMPTE}')

# ------------------------------------------------------------------ 1. choix du site (modèle Scr_Site)
SITES = [('CHN', 'Nivelles', 1436, 'dossier Évacuation connu, non lu par MIHA'), ('CHW', 'Boussu', 719, 'dossier Évacuation connu, non lu par MIHA'),
         ('CHL', 'Lobbes', 1009, None), ('CHT', 'Tubize', 517, None), ('CON', 'Mons', 1420, None), ('KEN', 'Mons', 892, None), ('HDN', None, 0, None)]

def barre(w):
    seg = [(DIS, K['ChaudFond']), (NOK, K['Encre2']), (OK, K['Barre'])]
    return (f'<span role="img" aria-label="{DIS} disparus, {NOK} Nok, {OK} Ok sur {TOT} fiches" style="display: flex; gap: 2px; width: {w}px; height: 14px">'
            + ''.join(f'<span style="flex: {n} 0 0; background: {c}"></span>' for n, c in seg) + '</span>')
def pastel(c): return f'<span style="width: 10px; height: 10px; background: {c}; flex-shrink: 0"></span>'

def tuile_chj(nonlu=False):
    entete = (f'<div style="display: flex; align-items: center; gap: 10px">{pastille("site", 32)}<b style="font-size: 18px; font-weight: 600">CHJ</b>'
              f'<span style="font-size: 13px; color: {K["Encre2"]}">La Louvière · 23 blocs, de S-3 à N08</span><span style="flex: 1"></span>{lien("coupe", "Ouvrir la coupe", "P3_Coupe.dc.html")}</div>')
    sil = f'<div style="margin: 8px 0 0 3px; height: 240px">{silhouette(BLOCS, K["sombre"])}</div>'
    if nonlu:
        ext = (f'<div role="alert" style="display: flex; gap: 12px; padding: 12px 14px; border: 1px solid {K["Bouton"]}; background: {K["Fond"]}">{ico("liste_non_lue", K["Encre2"], 32, K["Encre2"])}'
               f'<div style="flex: 1"><div style="font-size: 15px; font-weight: 600">Extincteurs non lus</div>'
               f'<div style="margin-top: 4px; font-size: 13px; color: {K["Encre2"]}">La lecture de la liste a échoué. Rien n\'est compté : un site sans chiffre ne veut pas dire « aucune fiche ».</div>'
               f'<div style="margin-top: 10px">{btn("Réessayer", "#", True, "actualiser")}</div></div></div>')
    else:
        ext = (f'<div style="display: flex; align-items: center; gap: 8px; font-size: 13px">{ico("extincteur", K["Encre2"], 16, K["Encre2"])}<span style="color: {K["Encre2"]}">Extincteurs</span>'
               f'<b style="margin-left: auto; font-size: 15px; font-weight: 600">{TOT} fiches</b></div>'
               f'<div style="margin: 10px 0 8px">{barre(524)}</div>'
               f'<div style="display: flex; gap: 18px; font-size: 13px; align-items: center">'
               f'<span style="display: inline-flex; align-items: center; gap: 6px">{pastel(K["ChaudFond"])}<b style="font-weight: 600">{DIS} disparus</b></span>'
               f'<span style="display: inline-flex; align-items: center; gap: 6px">{pastel(K["Encre2"])}{NOK} Nok, dont {NE} expirés</span>'
               f'<span style="display: inline-flex; align-items: center; gap: 6px">{pastel(K["Barre"])}{OK} Ok</span></div>'
               f'<div style="margin-top: 6px; font-size: 13px; color: {K["Encre2"]}">Dont 1 disparu aux valeurs d\'essai ({ESSAI}). Statuts encodés, pas des verdicts de conformité.</div>')
    lignes = (f'<div style="margin-top: 14px; display: grid; grid-template-columns: 1fr 1fr; gap: 10px 24px; font-size: 13px; line-height: 18px">'
              f'<div style="display: flex; gap: 8px">{ico("local", K["Encre2"], 16, K["Encre2"])}<span>4 426 locaux existants<span style="color: {K["Encre2"]}">, dont 2 fiches de test connues · {COMPTE}</span></span></div>'
              f'<div style="display: flex; gap: 8px">{ico("rf", K["Encre2"], 16, K["Encre2"])}<span>67 locaux RF<span style="color: {K["Encre2"]}">, dont 2 fiches de test connues · sur 2 étages</span></span></div>'
              f'<div style="display: flex; gap: 8px">{ico("dossier_vide", K["Encre2"], 16, K["Encre2"])}<span>Plans : dossier Évacuation sans plan<span style="color: {K["Encre2"]}"> (constaté hors MIHA)</span></span></div>'
              f'<div style="display: flex; gap: 8px">{ico("carte_site", K["Encre2"], 16, K["Encre2"])}<a href="#" style="text-decoration: none">Carte d\'identité du site</a></div></div>')
    return (f'<section aria-label="Site CHJ, La Louvière : {TOT} fiches d\'extincteurs, {DIS} disparus, {NOK} Nok, {OK} Ok" '
            f'style="position: absolute; left: 72px; top: 140px; width: 600px; height: 578px; box-sizing: border-box; padding: 16px 20px; background: {K["Surface"]}; '
            f'border: 1px solid {K["Trait"]}; color: {K["Encre"]}">{entete}<a href="P3_Coupe.dc.html" aria-label="Ouvrir la coupe de CHJ" style="display: block">{sil}</a>'
            f'<div style="margin-top: 10px">{ext}</div>{lignes}</section>')

def liste_sites(nonlu=False):
    t = 'Non lus · 7 autres sites' if nonlu else 'État inconnu · 7 sites'
    s = 'Extincteurs non lus : comme à CHJ, rien n\'est compté.' if nonlu else 'Aucune fiche d\'extincteur n\'y est encodée : leur état est inconnu.'
    corps = titre(t, None, s, 15)
    for code, ville, loc, plan in SITES:
        locs = f'{nb(loc)} locaux existants' if loc else 'aucun local existant compté'
        corps += (f'<a href="#" style="display: block; padding: 8px 0; border-top: 1px solid {K["Trait"]}; color: {K["Encre"]}; text-decoration: none">'
                  f'<div style="display: flex; align-items: baseline; gap: 8px"><b style="font-size: 13px; font-weight: 600">{code}</b>'
                  + (f'<span style="font-size: 13px; color: {K["Encre2"]}">{ville}</span>' if ville else '') +
                  f'<span style="margin-left: auto; font-size: 13px; color: {K["Encre2"]}">{"non lus" if nonlu else "aucune fiche"}</span></div>'
                  f'<div style="margin-top: 2px; font-size: 13px; color: {K["Encre2"]}">{locs} · {plan or "aucun dossier Évacuation connu"}</div></a>')
    corps += f'<p style="margin: 6px 0 0; font-size: 13px; color: {K["Encre2"]}">Locaux {COMPTE}.</p>'
    return panneau(684, 140, 378, 578, corps, t)

def hors():
    def l(ic, t, v): return (f'<div style="display: flex; gap: 12px; padding: 10px 0; border-top: 1px solid {K["Trait"]}">{pastille(ic, 32, vide=True)}'
                             f'<div style="font-size: 13px; line-height: 18px"><b style="font-weight: 600">{t}</b><br><span style="color: {K["Encre2"]}">{v}</span></div></div>')
    return panneau(1074, 140, 276, 578, titre('Autres couches', None, 'Ce que MIHA ne peut pas encore montrer.', 15)
                   + l('hydrant', 'Hydrants', 'aucune donnée réelle : 2 fiches d\'essai')
                   + l('centrale', 'Centrales incendie', 'aucune source')
                   + l('produits', 'Produits dangereux', 'aucun « Oui » hors fiches de test')
                   + l('rx', 'RX', 'aucun « Oui » hors fiches de test'), 'Autres couches')

def p_main(nonlu=False):
    b = (bande('Extincteurs non lus', 'la lecture de la liste a échoué · locaux ' + COMPTE, alerte=True) if nonlu else bande(*BANDE_COUPE))
    return page('Sécurité incendie, choix du site' + (', extincteurs non lus' if nonlu else ''),
                chrome(fil(('Pôle hospitalier (PO1)', None))) + '\n' + b + h1('Sécurité incendie · choisir un site', 'Pôle hospitalier (PO1) · 8 sites', 'site')
                + tuile_chj(nonlu) + liste_sites(nonlu) + hors())

# ------------------------------------------------------------------ 2. coupe de CHJ (bâtiment de l'appli)
SEL = ('A', 'S-3')
DIS_L = sorted([r for r in EX if r['extincteurs']['disparu']], key=lambda r: (-r['extincteurs']['disparu'], r['bloc'], r['etage']))
NE_L = sorted([r for r in EX if r['extincteurs']['nok_expire']], key=lambda r: (-r['extincteurs']['nok_expire'], r['bloc'], r['etage']))
assert [(r['bloc'], r['etage'], r['extincteurs']['disparu']) for r in DIS_L[:3]] == [('EC', 'N00', 9), ('EBT', 'N00', 4), ('A', 'S-3', 2)] and len(DIS_L) == 10
assert [(r['bloc'], r['etage']) for r in NE_L[:3]] == [('A', 'S-3'), ('C', 'S-1'), ('CU', 'S-1')] and len(NE_L) == 44
assert ('A', 'N08') in [(r['bloc'], r['etage']) for r in DIS_L[3:]]
CL, CT = 72, 180           # position de la coupe (image 986 × 460)

def cases():
    g = G; P_, R, T, X0, H0 = g['P'], g['R'], g['T0'], g['X0'], g['H0']
    h = ''
    for i, b in enumerate(BLOCS):
        for e in b['Niveaux']:
            r = IDX[(b['Bloc'], e)]; rg = rang(e)
            demi = rg != int(rg)
            x = CL + X0 + i * P_ + 3; y = CT + T + (H0 - int(rg // 1)) * R + 1
            w_, h_ = P_ - 6, (R // 2 - 2 if demi else R - 2)
            lab = f'CHJ/{b["Bloc"]}/{e}'
            ex = r['extincteurs']; sel = (b['Bloc'], e) == SEL
            if not ex:
                nl = r['locaux']
                info = f'{lab} ({humain(e)}) : aucune fiche d\'extincteur · ' + ('aucun local existant compté' if not nl else f'{nl} locaux existants')
                h += f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px"></a>'
                continue
            nok = ex['nok_expire'] + ex['nok_autre']; at = nok + ex['disparu']
            def q(k, sg, pl): return f'aucun {sg}' if k == 0 else (f'1 {sg}' if k == 1 else f'{k} {pl}')
            info = (f'{lab} ({humain(e)}) : {q(at, "à traiter", "à traiter")} sur {q(ex["total"], "fiche", "fiches")} ({q(ex["disparu"], "disparu", "disparus")}, {q(nok, "Nok", "Nok")})'
                    + (', dont 1 disparu aux valeurs d\'essai' if (b['Bloc'], e) == ('A', 'N08') else '') + ('. Étage choisi' if sel else ''))
            essai = (b['Bloc'], e) == ('A', 'N08')
            if ex['disparu']:
                st = f'background: {K["ChaudFond"]}; color: {K["SurChaud"]}; border: 1px solid {K["Fond"]}'
                txt = f'<span style="display: inline-flex; align-items: center; gap: 1px">{ico("disparu", K["SurChaud"], 13, None, 2.2)}{at}{"*" if essai else ""}</span>'
            elif at:
                st = f'background: {K["Selection"]}; color: {K["Encre"]}; border: 1px solid {K["Contour"]}'; txt = str(at)
            else:
                st = f'background: {K["Selection"]}; color: {K["Encre2"]}; border: 1px solid {K["Contour"]}; font-weight: 400'; txt = 'Ok'
            if sel:
                st += f'; border: 2px solid {K["Encre"]}'
            h += (f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px; box-sizing: border-box; {st}; '
                  f'text-decoration: none; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 600">{txt}</a>')
    return h

def coupe(sel_txt=True):
    svg, SOL, x1 = coupe_svg(K['sombre'])
    g = G
    h = f'<div style="position: absolute; left: {CL}px; top: {CT}px; width: 986px; height: 460px">{svg}</div>'
    for j in range(g['H0'] - g['L0'] + 1):
        rg = g['H0'] - j; code = 'S' + str(rg) if rg < 0 else f'N{rg:02d}'
        h += (f'<span style="position: absolute; left: {CL + g["X0"] - 50}px; top: {CT + g["T0"] + j * g["R"]}px; width: 40px; height: {g["R"]}px; display: flex; align-items: center; '
              f'justify-content: flex-end; font-size: 11px; color: {K["Encre2"]}">{code.replace("S-", "S-")}</span>')
    yb = CT + g['T0'] + (g['H0'] - g['L0'] + 1) * g['R'] + 12
    for i, b in enumerate(BLOCS):
        sans = not any(IDX[(b['Bloc'], e)]['extincteurs'] for e in b['Niveaux'])
        h += (f'<span style="position: absolute; left: {CL + g["X0"] + i * g["P"]}px; top: {yb}px; width: {g["P"]}px; text-align: center; font-size: 11px; line-height: 14px; '
              f'font-weight: 600; color: {K["Encre2"] if sans else K["Encre"]}">{b["Bloc"]}</span>')
    h += f'<span style="position: absolute; left: {CL + x1 + 14}px; top: {CT + SOL - 16}px; font-size: 11px; color: {K["Encre2"]}">sol</span>'
    return h + cases()

def ech(st, txt):
    return f'<span style="min-width: 28px; height: 22px; padding: 0 4px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 600; {st}">{txt}</span>'
def legende():
    e = lambda s, t: f'<span style="display: inline-flex; align-items: center; gap: 6px">{s}{t}</span>'
    return (f'<div style="position: absolute; left: 72px; top: 672px; width: 990px; display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 13px; color: {K["Encre2"]}">'
            + e(ech(f'background: {K["ChaudFond"]}; color: {K["SurChaud"]}', f'<span style="display: inline-flex; align-items: center; gap: 1px">{ico("disparu", K["SurChaud"], 13, None, 2.2)}9</span>'), 'au moins un disparu')
            + e(ech(f'background: {K["Selection"]}; color: {K["Encre"]}; border: 1px solid {K["Contour"]}', '6'), 'à traiter (Nok)')
            + e(ech(f'background: {K["Selection"]}; color: {K["Encre2"]}; border: 1px solid {K["Contour"]}; font-weight: 400', 'Ok'), 'toutes Ok')
            + e(ech(f'background: {"#4D6C6E" if K["sombre"] else "#B7C7C9"}', ''), 'façade nue : aucune fiche (pas « aucun extincteur »)')
            + e(ech(f'background: {K["Selection"]}; border: 2px solid {K["Encre"]}', ''), 'étage choisi')
            + f'<span style="width: 100%">* A/N08 : le disparu est la fiche aux valeurs d\'essai {ESSAI}, comptée. Chiffre = disparus et Nok. Coupe schématique : blocs par ordre alphabétique, '
              f'sans échelle. {TOT} fiches sur {TOT} placées.</span></div>')

def filtres():
    return (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center; font-size: 13px; color: {K["Encre2"]}">'
            + ico('filtre', K['Encre2'], 16, K['Encre2']) + chip('Tout', True) + chip(f'Disparus · {DIS}, dont 1 d\'essai', icone='disparu', coul=K['Chaud'])
            + chip(f'Nok expirés · {NE}', icone='expire', coul=K['Chaud']) + chip(f'Nok, autre motif · {NA}', icone='nok', coul=K['Chaud']) + '</div>')

def ligne_tri(et, k, v, total, sel=False):
    return ligne_sel(f'<b style="width: 56px; font-weight: 600">{et}</b>{badge(k, str(v))}<span style="color: {K["Encre2"]}; font-size: 13px; white-space: nowrap">sur {total} fiches</span>',
                     sel, 26, '#', f'{et}, {v} sur {total} fiches')

def pan_coupe():
    r = IDX[SEL]; e = r['extincteurs']
    choisi = (f'<div style="font-size: 13px; color: {K["Encre2"]}; margin-bottom: 4px">Étage choisi</div>'
              f'<div style="display: flex; align-items: baseline; gap: 8px"><b style="font-size: 18px; font-weight: 600">A/S-3</b><span style="font-size: 13px; color: {K["Encre2"]}">{humain("S-3")}</span></div>'
              f'<div style="margin-top: 8px; display: flex; flex-wrap: wrap; gap: 6px">{badge("dis", f"{e["disparu"]} disparus")}{badge("exp", f"{e["nok_expire"]} Nok expirés")}{badge("ok", f"{e["ok"]} Ok")}</div>'
              f'<div style="margin-top: 4px; font-size: 13px; line-height: 16px; color: {K["Encre2"]}">sur {e["total"]} fiches · 7 locaux sur 33 avec un extincteur</div>'
              f'<div style="margin-top: 10px">{btn("Ouvrir l\'étage", "P3_Etage.dc.html", True, "etage", w=242)}</div>'
              f'<div style="margin-top: 8px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: {K["Encre2"]}">{ico("tournee", K["Encre2"], 16, K["Encre2"])}Tournée à imprimer</div>'
              f'<div style="margin-top: 4px; display: flex; gap: 6px">{btn("cet étage · 15", "P3_Tournee.dc.html", w=118)}{btn("bloc A · 35", "P3_Tournee.dc.html", w=118)}</div>')
    tri = (f'<div style="margin-top: 10px; padding-top: 8px; border-top: 1px solid {K["Trait"]}">' + titre('Étages triés', 'tri', None, 15)
           + f'<div style="font-size: 13px; color: {K["Encre2"]}; margin: 0 0 2px">Disparus · {len(DIS_L)} étages</div>'
           + ''.join(ligne_tri(f'{x["bloc"]}/{x["etage"]}', 'dis', x['extincteurs']['disparu'], x['extincteurs']['total'], (x['bloc'], x['etage']) == SEL) for x in DIS_L[:3])
           + f'<a href="#" style="display: block; padding: 4px 12px; border-top: 1px solid {K["Trait"]}; font-size: 13px; line-height: 16px">et 7 étages avec 1 disparu, dont A/N08 : valeurs d\'essai</a>'
           + f'<div style="font-size: 13px; color: {K["Encre2"]}; margin: 8px 0 2px">Nok expirés · {len(NE_L)} étages</div>'
           + ''.join(ligne_tri(f'{x["bloc"]}/{x["etage"]}', 'exp', x['extincteurs']['nok_expire'], x['extincteurs']['total'], (x['bloc'], x['etage']) == SEL) for x in NE_L[:3])
           + f'<a href="#" style="display: block; padding: 4px 12px; border-top: 1px solid {K["Trait"]}; font-size: 13px">et 41 autres étages</a></div>')
    return panneau(1074, 140, 276, 578, choisi + tri, 'Étage choisi et étages triés')

def p_coupe(theme):
    global K
    K = theme
    out = page('Coupe de CHJ, extincteurs' + ('' if theme['sombre'] else ', thème clair'),
               chrome(fil(FIL_PO1, ('CHJ', None))) + '\n' + bande(*BANDE_COUPE)
               + h1('Coupe de CHJ · extincteurs', f'{ATR} à traiter sur {TOT} fiches, dont 1 aux valeurs d\'essai', 'coupe', lien('plan', 'Plans d\'évacuation', 'P3_PlansCHJ.dc.html') + '<span style="width: 16px"></span>' + lien('carte_site', 'Carte d\'identité'))
               + filtres() + coupe() + legende() + pan_coupe())
    K = S
    return out

# ------------------------------------------------------------------ 3. étage sans onglets
def motif(r):
    if r['statut'] == 'Disparu': return ('dis', 'Disparu')
    if r['statut'] == 'Ok': return ('ok', 'Ok')
    if r['expire'] == 'Oui':
        ex = [x for x, c in [('percuté', r['etat'] == 'Percuté'), ('coup', r['etat'] == 'Coup')] if c]
        return ('exp', 'Nok · expiré' + (', ' + ', '.join(ex) if ex else ''))
    inc = r['benor'] == 'Inconnu' and r['cartouche'] == 'Inconnu'
    m = [x for x, c in [('Benor et cartouche inconnus', inc), ('Benor illisible', r['benor'] == 'Illisible'), ('Benor inconnu', r['benor'] == 'Inconnu' and not inc),
                         ('cartouche illisible', r['cartouche'] == 'Illisible'), ('cartouche inconnue', r['cartouche'] == 'Inconnu' and not inc),
                         ('percuté', r['etat'] == 'Percuté'), ('coup', r['etat'] == 'Coup')] if c]
    return ('nok', 'Nok · ' + (', '.join(m) if m else 'aucun motif visible'))
def typ(r): return r['type'] + (f' <span style="color: {K["Encre2"]}">{r["souscat"]}</span>' if r['souscat'] != 'Standard' else '')

def locaux_de(etage):
    g = defaultdict(list)
    for r in BLA:
        if r['etage'] == etage: g[(r['local'], r['nom_local'], r['local_existe'])].append(r)
    return g
S3 = locaux_de('S-3')
assert len(S3) == 7 and sum(len(v) for v in S3.values()) == 19
def resume(rs):
    d = sum(r['statut'] == 'Disparu' for r in rs); ne = sum(r['statut'] == 'Nok' and r['expire'] == 'Oui' for r in rs)
    na = sum(r['statut'] == 'Nok' and r['expire'] != 'Oui' for r in rs); ok = sum(r['statut'] == 'Ok' for r in rs)
    return d, ne, na, ok
def resume_html(rs):
    d, ne, na, ok = resume(rs)
    p = []
    if d: p.append(badge('dis', str(d)))
    if ne: p.append(f'<span>{ne} Nok expiré{"s" if ne > 1 else ""}</span>')
    if na: p.append(f'<span>{na} Nok</span>')
    if ok: p.append(f'<span style="color: {K["Encre2"]}">{ok} Ok</span>')
    return '<span style="display: inline-flex; align-items: center; gap: 10px">' + ''.join(p) + '</span>'
ORD_S3 = sorted(S3, key=lambda k: (-resume(S3[k])[0], -resume(S3[k])[1], k[0]))
assert [k[0] for k in ORD_S3] == [8, 19, 20, 1, 18, 27, 15]
COLS = [(52, 'local', 'Local'), (124, None, 'Nom, tel qu\'encodé'), (196, 'extincteur', 'Extincteurs'), (100, 'rf', 'Degré RF'), (152, 'produits', 'Produits dangereux'), (96, 'rx', 'RX')]
def entete_cols():
    return (f'<div style="position: absolute; left: 72px; top: 182px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; font-size: 13px; color: {K["Encre2"]}">'
            + ''.join(f'<span style="width: {w}px; display: inline-flex; align-items: center; gap: 6px">' + (ico(i, K['Encre2'], 16, K['Encre2']) if i else '') + f'{t}</span>' for w, i, t in COLS) + '</div>')
def rangee_local(num, nom, ext_html, rf, pd, rx, sel=False):
    cells = [f'<b style="font-weight: 600">{num}</b>', nom, ext_html, rf, pd, rx]
    return ligne_sel(''.join(f'<span style="width: {w}px; flex-shrink: 0; overflow: hidden; white-space: nowrap; text-overflow: ellipsis">{c}</span>' for (w, _, _), c in zip(COLS, cells)), sel, 36, '#', f'Local {num} {nom}')
def rf_txt(rf):
    return (f'<span style="display: inline-flex; align-items: center; gap: 5px">{ico("rf", K["Encre2"], 16, K["Encre2"])}RF {rf}</span>' if rf else gris('non renseigné'))

def fiche_ext_ligne(r, sel=False):
    k, lab = motif(r)
    essai = r['titre'] == ESSAI
    return ligne_sel(f'<b style="width: 64px; font-weight: 600">{r["code"]}</b><span style="flex: 1; min-width: 0">{badge(k, lab)}</span>'
                     f'<span style="width: 104px; font-size: 13px; color: {K["Encre2"]}; overflow: hidden; white-space: nowrap; text-overflow: ellipsis">{r["type"]}' + (f' · {r["souscat"]}' if r['souscat'] != 'Standard' else '') + f'</span>{ico("suivant", K["Encre2"], 16)}',
                     sel, 38, '#', f'{r["titre"]}, {lab}' + (', valeurs d\'essai' if essai else ''))

def p_etage():
    rows = ''.join(rangee_local(f'{k[0]:03d}', k[1], resume_html(S3[k]), gris('non renseigné'), gris('non renseigné'), gris('non renseigné'), k[0] == 8) for k in ORD_S3)
    liste = (f'<div role="list" aria-label="Locaux de l\'étage avec un extincteur" style="position: absolute; left: 72px; top: 206px; width: 820px; border-bottom: 1px solid {K["Trait"]}">{rows}</div>'
             f'<p style="position: absolute; left: 84px; top: {206 + 7 * 36 + 12}px; width: 800px; margin: 0; font-size: 13px; line-height: 18px; color: {K["Encre2"]}">'
             f'Les 19 fiches de l\'étage sont rattachées à un local existant. Degré RF, produits dangereux, RX : aucun des 33 locaux de l\'étage n\'est renseigné '
             f'(locaux {COMPTE}).</p>')
    f = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center">'
         + ico('filtre', K['Encre2'], 16, K['Encre2']) + chip('Avec un extincteur · 7', True, 'extincteur', K['AccentTexte']) + chip('Tous les locaux · 33')
         + chip('Avec un disparu · 1', icone='disparu', coul=K['Chaud']) + chip('Avec un degré RF : aucun', inactif=True) + '</div>')
    rs = sorted(S3[(8, 'couloir', 'Oui')], key=lambda r: ({'Disparu': 0, 'Nok': 1, 'Ok': 2}[r['statut']], r['code']))
    pan = (f'<div style="display: flex; align-items: center; gap: 12px">{pastille("local", 40)}<div><h2 style="margin: 0; font-size: 18px; font-weight: 600">008 · couloir</h2>'
           f'<p style="margin: 2px 0 0; font-size: 13px; color: {K["Encre2"]}">CHJ/A/S-3/008 · local existant</p></div></div>'
           f'<div style="margin-top: 12px">' + cle('Degré RF', gris('non renseigné'), 'rf') + cle('Produits dangereux', gris('non renseigné'), 'produits') + cle('RX', gris('non renseigné'), 'rx') + '</div>'
           + f'<h3 style="margin: 14px 0 6px; display: flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600">{ico("extincteur", K["Encre"], 20)}Extincteurs du local · 6 fiches</h3>'
           + ''.join(fiche_ext_ligne(r) for r in rs)
           + f'<div style="margin-top: 10px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {K["Encre2"]}">{ico("dossier_vide", K["Encre2"], 16, K["Encre2"])}Plan d\'évacuation : dossier de CHJ sans plan (constaté hors MIHA)</div>'
           + f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px"><div style="display: flex; align-items: center; gap: 6px; font-size: 13px; color: {K["Encre2"]}">{ico("tournee", K["Encre2"], 16, K["Encre2"])}Tournée à imprimer</div>'
             f'<div style="margin-top: 4px; display: flex; gap: 6px">{btn("cet étage · 15", "P3_Tournee.dc.html", w=150)}{btn("bloc A · 35", "P3_Tournee.dc.html", w=150)}</div></div>')
    return page('Étage CHJ/A/S-3', chrome(fil(FIL_PO1, FIL_CHJ, ('A/S-3', None))) + '\n'
                + bande('Étage : extincteurs et noms des locaux ' + LU_BLOC, f'fiches créées le 10/06/2026 · locaux {COMPTE}', 'liste')
                + h1('Étage CHJ/A/S-3', f'{humain("S-3")} · 33 locaux existants · 19 fiches dans 7 locaux, dont 15 à traiter', 'etage', lien('plan', 'Plans d\'évacuation', 'P3_PlansCHJ.dc.html'))
                + f + entete_cols() + liste + panneau(904, 140, 446, 578, pan, 'Local 008 et ses extincteurs'))

LOCX = [('003', 'asc', '90', []), ('004', 'sas ascenseur', '120', ['EXTIN01', 'EXTIN02']), ('005', 'logette', '', []), ('006', 'ascenceur', '', []),
        ('007', 'ascenceur', '', []), ('008', 'ascenceur', '', []), ('009', 'gaine technique', '', []), ('010', 'palier escalier', '', []),
        ('011', 'escalier', '', []), ('012', 'gaine technique', '', []), ('013', 'couloir', '', ['EXTIN03']), ('014', 'gaine technique', '', [])]
N00 = {r['code']: r for r in BLA if r['etage'] == 'N00'}
assert len(N00) == 4 and N00['EXTIN01']['local'] == 4 and N00['EXTIN03']['local'] == 13
def p_etage_fiche():
    rows = ''.join(rangee_local(n, nom, resume_html([N00[c] for c in ex]) if ex else gris('—'), rf_txt(rf), gris('non renseigné'), gris('non renseigné'), n == '004') for n, nom, rf, ex in LOCX)
    liste = (f'<div role="list" aria-label="Locaux de l\'étage" style="position: absolute; left: 72px; top: 206px; width: 820px; height: 434px; overflow: hidden; border-bottom: 1px solid {K["Trait"]}">{rows}'
             f'<span style="position: absolute; right: 2px; top: 4px; width: 4px; height: 70px; background: {K["Bouton"]}"></span></div>'
             f'<a href="#" style="position: absolute; left: 72px; top: 646px; width: 820px; height: 32px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 8px; '
             f'border-bottom: 1px solid {K["Trait"]}; color: {K["Encre2"]}; text-decoration: none; font-size: 13px">{ico("suivant", K["Encre2"], 16)}'
             f'Fiches de test · 3 : A/N00/001, 002 et 001.1 (incluses dans les 68 lues, valeurs non montrées)</a>'
             f'<p style="position: absolute; left: 84px; top: 688px; margin: 0; font-size: 13px; color: {K["Encre2"]}">Produits dangereux et RX : aucun « Oui » hors fiches de test. '
             f'Les 4 fiches de l\'étage sont rattachées à un local existant.</p>')
    f = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center">'
         + ico('filtre', K['Encre2'], 16, K['Encre2']) + chip('Tous les locaux · 68', True) + chip('Avec un extincteur · 3', icone='extincteur', coul=K['Encre2'])
         + chip('Avec un degré RF · 37', icone='rf', coul=K['Encre2']) + '</div>')
    r = N00['EXTIN01']; k, lab = motif(r)
    pan = (f'<a href="#" style="display: inline-flex; align-items: center; gap: 6px; font-size: 13px; text-decoration: none; color: {K["AccentTexte"]}">'
           f'<span style="display: inline-block; transform: scaleX(-1)">{ico("suivant", K["AccentTexte"], 16)}</span>004 · sas ascenseur · 2 extincteurs</a>'
           f'<div style="margin-top: 12px; display: flex; align-items: center; gap: 12px">{pastille("extincteur", 40)}<div style="min-width: 0">'
           f'<div style="display: flex; align-items: center; gap: 10px"><h2 style="margin: 0; font-size: 18px; font-weight: 600">{r["code"]}</h2>{badge(k, lab)}</div>'
           f'<p style="margin: 3px 0 0; font-size: 13px; color: {K["Encre2"]}">{r["titre"]} · créée le 10/06/2026, modifiée le {r["modifie"]}</p></div></div>'
           f'<div style="margin-top: 12px">'
           + cle('Type', f'{r["type"]} · {r["souscat"]}', AGENT[r['type']]) + cle('Statut encodé', 'Nok', 'nok') + cle('Expiré', 'Non', 'expire')
           + cle('État physique', r['etat'], None) + cle('Benor', r['benor'], 'benor') + cle('Cartouche', r['cartouche'], 'cartouche')
           + cle('Installation, péremption, dernier contrôle', gris('non renseignés'), 'date') + cle('Commentaire', gris('non renseigné'), 'sources') + '</div>'
           + f'<div style="margin-top: 10px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {K["Encre2"]}">{ico("photo", K["Encre2"], 16, K["Encre2"])}Photo et photo Benor : présence non relevée ; lues à l\'ouverture de la fiche</div>'
           + f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px">{btn("Consulter dans SharePoint (hors MIHA)", "#", False, "lien")}</div>')
    return page('Étage CHJ/A/N00, fiche d\'un extincteur', chrome(fil(FIL_PO1, FIL_CHJ, ('A/N00', None))) + '\n'
                + bande('Étage : locaux lus dans HEL-ISE le 12/12/2026, extincteurs à 13 h 10', 'degrés RF tels que saisis, sens à confirmer · totaux ' + COMPTE, 'liste')
                + h1('Étage CHJ/A/N00', 'rez-de-chaussée · 68 locaux existants, dont 3 fiches de test (1 sans ligne d\'étage) · 4 fiches dans 3 locaux', 'etage')
                + f + entete_cols() + liste + panneau(904, 140, 446, 578, pan, 'Fiche de l\'extincteur'))
AGENT = {'Poudre': 'poudre', 'CO2': 'co2', 'Mousse': 'mousse', 'Mousse / CO2': 'mousse', 'À vérifier': 'inconnu', 'Inconnu': 'inconnu'}

# ------------------------------------------------------------------ 4. feuille de tournée (1366 × 768, gabarit Scr_HistA4)
NOIR, GR2, LIGNE = '#14272A', '#4F6266', '#C9D3D4'      # couleurs de Scr_HistA4 (l.39, l.57)
ORDRE_ET = ['N08', 'N07', 'N06', 'N05', 'N04', 'N03', 'N02', 'N01', 'N00', 'S-1', 'S-2', 'S-3']
assert sorted({r['etage'] for r in BLA}, key=ORDRE_ET.index) == ORDRE_ET
AT = [r for r in BLA if r['statut'] != 'Ok']
assert len(AT) == 35 and sum(r['statut'] == 'Disparu' for r in AT) == 4
def p_tournee():
    td = f'border-bottom: 1px solid {LIGNE}; padding: 0 8px; height: 25px'
    corps = ''; n = 0; LIM = 99; haut = 0; HMAX = 520
    for e in ORDRE_ET:
        tous = [r for r in BLA if r['etage'] == e]; at = sorted([r for r in tous if r['statut'] != 'Ok'], key=lambda r: (r['local'], r['code']))
        if haut + 27 + 26 > HMAX: break
        haut += 27
        corps += (f'<tr><td colspan="6" style="padding: 8px 8px 3px; border-bottom: 1px solid {NOIR}; font-weight: 600">{e} · {humain(e)} · '
                  f'<span style="font-weight: 400">{len(tous)} fiches, ' + (f'{len(at)} à traiter' if at else 'toutes Ok, rien à imprimer') + '</span></td></tr>')
        for r in at:
            if haut + 26 > HMAX: break
            haut += 26
            k, lab = motif(r); ic = {'dis': 'disparu', 'exp': 'expire', 'nok': 'nok'}[k]
            essai = r['titre'] == ESSAI
            hors_ = ' <span style="color: #4A4A4A">(local « Existe = Non »)</span>' if r['local_existe'] == 'Non' else ''
            corps += (f'<tr><td style="{td}; width: 34px"><span style="display: inline-block; width: 12px; height: 12px; border: 1px solid {NOIR}"></span></td>'
                      f'<td style="{td}">{r["local"]:03d} {r["nom_local"]}{hors_}</td><td style="{td}; white-space: nowrap">{r["titre"]}</td>'
                      f'<td style="{td}; white-space: nowrap">{r["type"]}' + (f' · {r["souscat"]}' if r['souscat'] != 'Standard' else '') + '</td>'
                      f'<td style="{td}; white-space: nowrap"><span style="display: inline-flex; align-items: center; gap: 5px">{_svg(ic, NOIR, NOIR, 16, 1.75)}'
                      + ('<b>Disparu</b> · valeurs d\'essai : voir sur place si l\'appareil existe' if essai else ('<b>Disparu</b>' if k == 'dis' else lab)) + '</span></td>'
                      f'<td style="{td}; width: 250px; border-bottom: 1px dotted {GR2}"></td></tr>')
            n += 1
    th = ''.join(f'<th style="text-align: left; padding: 4px 8px; border-bottom: 2px solid {NOIR}; font-weight: 600">{t}</th>' for t in ['Vu', 'Local', 'Extincteur', 'Type · sous-catégorie', 'Statut encodé · motif', 'Remarque'])
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Tournée extincteurs, CHJ bloc A</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1366px; height: 768px; box-sizing: border-box; padding: 28px 40px; background: #FFFFFF; color: {NOIR}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px; position: relative">
<div style="display: flex; justify-content: space-between; font-size: 11px; color: {GR2}"><span>MIHA · Sécurité incendie · lecture seule</span><span>Page 1</span></div>
<div style="display: flex; align-items: flex-start; gap: 24px; margin-top: 10px">
<div style="flex: 1"><div style="display: flex; align-items: center; gap: 10px">{_svg("tournee", NOIR, NOIR, 32, 1.5)}<h1 style="margin: 0; font-size: 24px; font-weight: 600">Tournée extincteurs · CHJ, bloc A · fiches à traiter</h1></div>
<p style="margin: 4px 0 0; font-size: 13px">35 fiches à traiter sur 68 (4 disparus, dont 1 aux valeurs d'essai ; 31 Nok) · 12 étages, dont N06 et N05 sans fiche à traiter</p>
<p style="margin: 4px 0 0; font-size: 11px; color: {GR2}">Fiches créées le 10/06/2026, date de la visite non encodée · extincteurs et noms des locaux {LU_BLOC} · imprimé le 12/12/2026 · statuts encodés, pas des verdicts de conformité.</p></div>
<div style="width: 330px; border: 1px solid {NOIR}; padding: 8px 12px; font-size: 13px; line-height: 26px">Tournée faite le ……………………………<br>par …………………………………………</div></div>
<table style="margin-top: 10px; width: 100%; border-collapse: collapse; font-size: 13px">
<thead><tr>{th}</tr></thead>
<tbody>{corps}</tbody>
</table>
<div style="position: absolute; left: 40px; right: 40px; bottom: 22px; padding-top: 6px; border-top: 1px solid {LIGNE}; font-size: 11px; color: {GR2}; display: flex; align-items: center; gap: 16px">
<span>Ordre : étage, du haut vers le bas, puis local, puis extincteur. Suite page suivante.</span><span style="flex: 1"></span>
<span style="display: inline-flex; align-items: center; gap: 4px">{_svg("disparu", GR2, GR2, 16, 1.75)}disparu</span>
<span style="display: inline-flex; align-items: center; gap: 4px">{_svg("expire", GR2, GR2, 16, 1.75)}Nok expiré</span>
<span style="display: inline-flex; align-items: center; gap: 4px">{_svg("nok", GR2, GR2, 16, 1.75)}Nok, autre motif</span>
<span style="display: inline-flex; align-items: center; gap: 4px"><span style="display: inline-block; width: 9px; height: 9px; border: 1px solid {NOIR}"></span>vu sur place</span></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":768}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ 5. plans
def p_plans_chj():
    sec = (f'<section aria-label="Dossier Évacuation de CHJ" style="position: absolute; left: 72px; top: 140px; width: 990px; height: 250px; box-sizing: border-box; padding: 28px 28px 28px 136px; '
           f'background: {K["Surface"]}; border: 1px solid {K["Trait"]}">'
           f'<span style="position: absolute; left: 40px; top: 30px; width: 64px; height: 64px; display: flex; align-items: center; justify-content: center; background: {K["Selection"]}">{ico("dossier_vide", K["Encre2"], 32, K["Encre2"])}</span>'
           f'<h2 style="margin: 0; font-size: 18px; font-weight: 600">Aucun plan d\'évacuation dans le dossier du site</h2>'
           f'<p style="margin: 10px 0 0; font-size: 13px; line-height: 20px">Le dossier « 09 - Evacuation » de CHJ ne contient que 39 journaux AutoCAD, rangés par bloc et par étage '
           f'(noms du type plot.log, debug.log, acad.err). Constaté le 12/12/2026, hors MIHA.</p>'
           f'<p style="margin: 8px 0 0; font-size: 13px; color: {K["Encre2"]}">MIHA ne lit pas ce dossier : il l\'ouvre dans SharePoint.</p>'
           f'<div style="margin-top: 18px">{btn("Ouvrir le dossier Évacuation (SharePoint, nouvel onglet)", "#", False, "lien")}</div></section>')
    def l(code, v, ic, ok=True):
        return (f'<div style="display: flex; align-items: center; gap: 10px; padding: 8px 0; border-top: 1px solid {K["Trait"]}; font-size: 13px">{ico(ic, K["Encre2"], 16, K["Encre2"])}'
                f'<b style="width: 72px; font-weight: 600">{code}</b><span style="color: {K["Encre"] if ok else K["Encre2"]}">{v}</span></div>')
    pan = panneau(1074, 140, 276, 578, titre('Dossiers Évacuation connus', None, 'Dans 00 - Documentation, constaté le 12/12/2026.', 15)
                  + l('CHN', '<a href="P3_PlansCHN.dc.html">par bloc et étage</a>', 'dossier') + l('CHW', 'par zone', 'dossier') + l('Péronnes', 'connu', 'dossier')
                  + l('Régie', 'connu', 'dossier') + l('CHJ', 'sans plan', 'dossier_vide', False) + l('Autres', 'aucun dossier connu', 'dossier', False), 'Dossiers connus')
    return page('Plans d\'évacuation de CHJ', chrome(fil(FIL_PO1, FIL_CHJ, ('Plans d\'évacuation', None))) + '\n'
                + bande('Plans : MIHA ne lit pas ce dossier', 'état constaté le 12/12/2026, hors MIHA', 'dossier')
                + h1('Plans d\'évacuation · CHJ', 'dossier du site', 'plan') + sec + pan)

A30 = [f for f in CHN if f['bloc'] == 'A']
def etage_nom(n):
    m = re.search(r'A_?([+-]\d|00)', n)
    return m.group(1)
GR = defaultdict(list)
for f in A30: GR[etage_nom(f['nom'])].append(f)
ORD_CHN = ['+5', '+4', '+3', '+2', '+1', '00', '-1']
assert sorted(GR, key=ORD_CHN.index) == ORD_CHN and [len(GR[e]) for e in ORD_CHN] == [1, 6, 6, 2, 3, 6, 6]
def p_plans_chn():
    from collections import Counter
    cnt = Counter(f['bloc'] for f in CHN); ordb = ['A', 'B', 'S', 'D', 'C', 'E']
    assert [cnt[b] for b in ordb] == [30, 12, 9, 8, 7, 2]
    nav = (f'<nav aria-label="Blocs" style="position: absolute; left: 72px; top: 140px; width: 220px; height: 578px; background: {K["Surface"]}; border: 1px solid {K["Trait"]}; box-sizing: border-box; padding: 10px 0">'
           + ''.join(f'<a href="#" style="display: flex; align-items: center; gap: 10px; height: 36px; padding: 0 14px; color: {K["Encre"]}; text-decoration: none; font-size: 13px; '
                     f'{"background: " + K["Actif"] + "; box-shadow: inset 3px 0 0 " + K["AccentTexte"] if b == "A" else ""}">{ico("dossier", K["Encre2"], 16, K["Encre2"])}<span style="flex: 1">Bloc {b}</span>'
                     f'<span style="color: {K["Encre2"]}">{cnt[b]}</span></a>' for b in ordb)
           + f'<div style="display: flex; justify-content: space-between; padding: 8px 14px 0; margin-top: 6px; border-top: 1px solid {K["Trait"]}; font-size: 13px"><span>Tous</span><b style="font-weight: 600">{len(CHN)} PDF</b></div></nav>')
    corps = ''
    for e in ORD_CHN:
        fs = sorted(GR[e], key=lambda f: (0 if f['nom'].startswith('CHN') else 1, int(re.search(r'vue ?(\d)', f['nom']).group(1)))); ouvert = e == '+4'
        series = len({f['nom'].split('-')[0][:8] for f in fs})
        corps += (f'<a href="#" aria-expanded="{"true" if ouvert else "false"}" style="display: flex; align-items: center; gap: 10px; height: 34px; padding: 0 12px; border-top: 1px solid {K["Trait"]}; '
                  f'color: {K["Encre"]}; text-decoration: none; font-size: 13px; {"background: " + K["Actif"] if ouvert else ""}">'
                  f'<span style="display: inline-block; {"transform: rotate(90deg)" if ouvert else ""}">{ico("suivant", K["Encre2"], 16)}</span>'
                  f'<b style="width: 70px; font-weight: 600">Étage {e}</b><span style="color: {K["Encre2"]}">{len(fs)} PDF' + (f' · {series} séries de noms' if series > 1 else '') + '</span></a>')
        if ouvert:
            corps += ''.join(f'<a href="#" aria-label="Ouvrir {f["nom"]} dans SharePoint" style="display: flex; align-items: center; gap: 12px; height: 32px; padding: 0 12px 0 40px; border-top: 1px solid {K["Ligne"]}; '
                             f'color: {K["Encre"]}; text-decoration: none; font-size: 13px">{ico("pdf_plan", K["Encre"], 16)}<span style="flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{f["nom"]}</span>'
                             f'<span style="width: 60px; color: {K["Encre2"]}; font-size: 13px; text-align: right">{f["ko"]} Ko</span>{ico("lien", K["AccentTexte"], 16)}</a>' for f in fs)
    gal = (f'<section aria-label="Plans du bloc A par étage" style="position: absolute; left: 304px; top: 140px; width: 758px; height: 578px; background: {K["Surface"]}; border: 1px solid {K["Trait"]}; '
           f'box-sizing: border-box; padding-top: 12px; overflow: hidden">'
           f'<div style="padding: 0 12px 6px; display: flex; align-items: baseline; gap: 10px"><b style="font-size: 15px; font-weight: 600">Bloc A · 30 PDF · 7 étages</b>'
           f'<span style="font-size: 13px; color: {K["Encre2"]}">étage lu dans le nom du fichier · déposés le 11/12/2024 · date des plans inconnue</span></div>'
           f'<p style="margin: 0 12px 8px; font-size: 13px; color: {K["Encre2"]}">Deux séries de noms pour les mêmes vues (17 « CHN_EVAC_A_… », 13 « Hôpitaux-CHN Nivelles-… ») : doublons possibles. '
           f'Rapprochement avec les étages des BU non vérifié.</p>{corps}</section>')
    pan = panneau(1074, 140, 276, 578, titre('Dossier du site', None, None, 15)
                  + cle('Emplacement', '… › 00 - Documentation › Pôle 1 › CHN › 09 - Evacuation', 'dossier', 120)
                  + cle('Fichiers', '68 PDF, lus le 12/12/2026', 'pdf_plan', 120) + cle('Date des plans', gris('inconnue'), 'date', 120)
                  + f'<div style="margin-top: 14px">{btn("Ouvrir le dossier", "#", False, "lien")}</div>', 'Dossier du site')
    return page('Plans d\'évacuation de CHN', chrome(fil(FIL_PO1, ('CHN', None), ('Plans d\'évacuation', None))) + '\n'
                + bande('Plans, deuxième version (V2) : liste lue par un flux · 68 PDF lus le 12/12/2026', 'fichiers déposés le 11/12/2024 · date des plans inconnue', 'pdf_plan')
                + h1('Plans d\'évacuation · CHN (V2)', 'PDF par bloc et par étage', 'plan') + nav + gal + pan)

# ------------------------------------------------------------------ 6. jeu d'icônes
def p_icones():
    def item(k):
        lab, usage, d, a, orig = ICONES[k]
        app = not orig.startswith('nouvelle'); etiq = 'appli, accent ajouté' if ' accent' in orig else ('déjà dans l\'appli' if app else 'nouvelle')
        coul = {'disparu': K['Chaud'], 'expire': K['Chaud'], 'nok': K['Chaud'], 'ok': K['AccentTexte']}.get(k, K['Encre'])
        return (f'<div title="{usage}" style="width: 112px; display: flex; flex-direction: column; align-items: center; gap: 5px">'
                f'<span style="height: 44px; display: flex; align-items: center; gap: 10px">{_svg(k, coul, K["Picto"], 16, 1.5)}{_svg(k, coul, K["Picto"], 20, 1.5)}{_svg(k, coul, K["Picto"], 32, 1.5)}</span>'
                f'<span style="font-size: 13px; line-height: 15px; text-align: center">{lab}</span>'
                f'<span style="font-size: 11px; color: {K["Encre2"]}">{etiq}</span></div>')
    rangs = ''.join(f'<div style="display: flex; gap: 16px; padding: 10px 0; border-top: 1px solid {K["Trait"]}">'
                    f'<div style="width: 160px; flex-shrink: 0; padding-top: 12px; font-size: 13px; font-weight: 600">{g}<div style="margin-top: 4px; font-size: 13px; font-weight: 400; color: {K["Encre2"]}">{len(ks)} icônes</div></div>'
                    f'<div style="display: flex; flex-wrap: wrap; gap: 10px 8px">{"".join(item(k) for k in ks)}</div></div>' for g, ks in GROUPES)
    n_n = len(nouvelles())
    regle = lambda t, v: f'<span style="display: inline-flex; gap: 6px"><span style="color: {K["Encre2"]}">{t}</span>{v}</span>'
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Jeu d'icônes, sécurité incendie (proposition 3)</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1366px; height: 960px; box-sizing: border-box; padding: 36px 48px; background: {K['Fond']}; color: {K['Encre']}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px">
<div style="display: flex; align-items: center; gap: 14px">{pastille('flamme', 44)}<h1 style="margin: 0; font-size: 24px; font-weight: 600">Jeu d'icônes · sécurité incendie</h1>
<span style="color: {K['Encre2']}">{len(ICONES)} icônes : {n_n} nouvelles ou complétées, {len(ICONES) - n_n} reprises de l'appli · chaque icône en 16, 20 et 32 px</span></div>
<div style="margin: 14px 0 12px; display: flex; flex-wrap: wrap; gap: 6px 28px; font-size: 13px">
{regle('Format', 'celui de Ico2C : grille 24, trait 1,5, deux tracés (trait et accent), aucun remplissage')}
{regle('Accent', 'Picto (#8FD6D1 en sombre, #044550 en clair) dans le corps des écrans ; l\'orange reste au fil d\'Ariane et aux statuts')}
{regle('Statuts', 'disparu, Nok et Nok expiré en orange ; Ok en turquoise ; « disparu » en 4 tirets épais, lisible à 13 px')}
{regle('Dans l\'appli', 'IcoInc(cle; trait; accent; ep) : épaisseur, accent omis s\'il est vide, repli sur Ico2C et IcoMetier pour les reprises')}</div>
{rangs}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":960}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ 0. accueil du module : quatre couches, icônes animées
def tuile_couche(i, nom, lignes, cta, href, vide=False):
    x = 72 + i * 322
    ic = anime.svg(nom, K['Encre2'], K['AccentTexte'], 128, .15 + .08 * i, f'acc{i}')
    etat = (f'<span style="display: inline-flex; align-items: center; gap: 6px; height: 24px; padding: 0 8px; border: 1px solid {K["Bouton"]}; color: {K["Encre2"]}; font-size: 13px; white-space: nowrap">{ico("info", K["Encre2"], 16)}{vide}</span>'
            if vide else '')
    bas = (f'<a href="{href}" style="display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 600; color: {K["AccentTexte"]}; text-decoration: none">'
           f'{cta}{ico("suivant", K["AccentTexte"], 16)}</a>' if href else f'<span style="font-size: 13px; color: {K["Encre2"]}">{cta}</span>')
    return (f'<section aria-label="{anime.ICONES[nom]["titre"]}" style="position: absolute; left: {x}px; top: 140px; width: 310px; height: 404px; box-sizing: border-box; '
            f'background: {K["Surface"]}; border: 1px solid {K["Trait"]}; display: flex; flex-direction: column">'
            f'<div style="height: 184px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: {K["Fond"]}; border-bottom: 1px solid {K["Trait"]}">{ic}</div>'
            f'<div style="flex: 1; padding: 16px 18px; display: flex; flex-direction: column; gap: 8px">'
            f'<h2 style="margin: 0; font-size: 18px; line-height: 24px; font-weight: 600">{anime.ICONES[nom]["titre"]}</h2>' + (f'<div>{etat}</div>' if etat else '')
            + ''.join(f'<p style="margin: 0; font-size: 13px; line-height: 18px; color: {K["Encre"] if j == 0 and not vide else K["Encre2"]}">{l}</p>' for j, l in enumerate(lignes))
            + f'<span style="flex: 1"></span>{bas}</div></section>')

def p_accueil(theme):
    global K
    K = theme
    tuiles = (tuile_couche(0, 'extincteur', [f'{TOT} fiches, à CHJ seulement',
                                             f'{DIS} disparus, dont 1 aux valeurs d\'essai · {NOK} Nok · {OK} Ok',
                                             '7 autres sites sans fiche : état inconnu'], 'Choisir un site', 'P3_Main.dc.html')
              + tuile_couche(1, 'plan', ['Dossiers connus : CHN, CHW, Pôle 5 (Péronnes, Régie)', 'CHJ : dossier sans plan (constaté hors MIHA)',
                                         'MIHA ouvre les dossiers dans SharePoint, sans les lire'], 'Voir les dossiers', 'P3_PlansCHJ.dc.html')
              + tuile_couche(2, 'hydrant', ['HEL-Hydrants : 2 fiches d\'essai', 'Dévidoirs et lances : emplacement et type à ajouter à la liste (modification P3 proposée)'],
                             'Rien à consulter pour l\'instant', None, 'aucune donnée réelle')
              + tuile_couche(3, 'detecteur', ['Détecteurs de fumée et centrales incendie : aucune liste connue', 'Source à désigner'],
                             'Rien à consulter pour l\'instant', None, 'aucune source'))
    loc = (f'<section aria-label="Locaux" style="position: absolute; left: 72px; top: 556px; width: 1276px; height: 92px; box-sizing: border-box; padding: 0 20px; '
           f'background: {K["Surface"]}; border: 1px solid {K["Trait"]}; display: flex; align-items: center; gap: 18px">'
           f'<span style="display: flex; gap: 8px">{pastille("rf", 40)}{pastille("produits", 40)}{pastille("rx", 40)}</span>'
           f'<div style="flex: 1; min-width: 0"><h2 style="margin: 0; font-size: 15px; line-height: 20px; font-weight: 600">Locaux : degré RF, produits dangereux, RX</h2>'
           f'<p style="margin: 3px 0 0; font-size: 13px; line-height: 18px; color: {K["Encre2"]}">Toujours consultables, étage par étage, depuis la coupe d\'un site. '
           f'CHJ : 67 locaux RF sur 2 étages ; produits dangereux et RX : aucun « Oui » hors fiches de test.</p></div>'
           f'{lien("coupe", "Ouvrir la coupe de CHJ", "P3_Coupe.dc.html")}</section>')
    note = (f'<p style="position: absolute; left: 72px; top: 664px; width: 1276px; margin: 0; font-size: 13px; line-height: 18px; color: {K["Encre2"]}">'
            f'Les icônes se dessinent à l\'ouverture, puis bougent en boucle discrète ; le réglage « réduire les animations » du poste les fige. '
            f'Ok et Nok sont des statuts encodés dans les fiches, pas des verdicts de conformité.</p>')
    out = page('Sécurité incendie, accueil' + ('' if theme['sombre'] else ', thème clair'),
               chrome(fil()) + '\n' + bande('Sécurité incendie : quatre couches, en lecture seule', f'extincteurs {LU_COUPE} · plans constatés le 12/12/2026, hors MIHA', 'liste')
               + h1('Sécurité incendie', 'Pôle hospitalier (PO1) · choisissez ce que vous voulez consulter', 'flamme') + tuiles + loc + note)
    K = S
    return out

def fige(nom, trait, accent, t):
    i = anime.ICONES[nom]
    b = ''.join(f'<path d="{d}" stroke="{trait if k == "t" else accent}"' + (' stroke-dasharray="2.5 2.5"' if c in ('r', 'j1', 'j2') else '') + '/>'
                for c, d, k in i['b'] if c not in ('p', 'o2', 'f2', 'd1'))
    return (f'<svg aria-hidden="true" width="{t}" height="{t}" viewBox="0 0 48 48" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" style="display: block">'
            f'<path d="{i["t"]}" stroke="{trait}"/><path d="{i["a"]}" stroke="{accent}"/>{b}</svg>')

def p_animations():
    col = ''
    for j, n in enumerate(anime.ORDRE):
        i = anime.ICONES[n]
        col += (f'<div style="width: 296px; display: flex; flex-direction: column; gap: 10px">'
                f'<div style="height: 200px; display: flex; align-items: center; justify-content: center; background: {K["Surface"]}; border: 1px solid {K["Trait"]}">'
                f'{anime.svg(n, K["Encre2"], K["AccentTexte"], 160, .15 + .08 * j, f"spe{j}")}</div>'
                f'<div style="display: flex; align-items: center; gap: 12px"><div style="width: 64px; height: 64px; display: flex; align-items: center; justify-content: center; border: 1px solid {K["Trait"]}">'
                f'{fige(n, K["Encre2"], K["AccentTexte"], 48)}</div><div style="font-size: 13px; line-height: 18px"><b style="font-weight: 600">{i["titre"]}</b><br>'
                f'<span style="color: {K["Encre2"]}">Boucle : {i["boucle"]}.</span></div></div></div>')
    rail_ex = (f'<div style="display: flex; align-items: center; gap: 24px">'
               f'<div style="width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; background: #12393B; box-shadow: inset 3px 0 0 #5FD0CA">{anime.emblème("#E4EEEE", "#E39A4B", 22)}</div>'
               f'<div style="width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; background: #15272A">{anime.emblème("#A3B8BA", "#E39A4B", 22)}</div>'
               f'<div style="height: 48px; padding: 0 14px; display: flex; align-items: center; gap: 8px; background: #073A43; color: #FFFFFF; font-size: 15px">{anime.emblème("#B9CCCD", "#E39A4B", 22)}Sécurité incendie</div>'
               f'{anime.emblème("#A3B8BA", "#E39A4B", 48)}{anime.emblème("#A3B8BA", "#E39A4B", 96)}</div>')
    corps = (f'<div style="width: 1366px; height: 768px; box-sizing: border-box; padding: 36px 48px; background: {K["Fond"]}; color: {K["Encre"]}; font-family: \'Segoe UI\', system-ui, sans-serif; font-size: 13px">'
             f'<div style="display: flex; align-items: center; gap: 14px">{pastille("flamme", 44)}<h1 style="margin: 0; font-size: 24px; font-weight: 600">Icônes animées · accueil Sécurité incendie</h1>'
             f'<span style="color: {K["Encre2"]}">format des pictogrammes PO1 à PO7 de l\'écran Pôle : 48 × 48, trait 1,5, tracé qui se dessine</span></div>'
             f'<div style="margin-top: 22px; display: flex; gap: 14px">{col}</div>'
             f'<div style="margin-top: 26px; padding-top: 16px; border-top: 1px solid {K["Trait"]}; display: flex; gap: 40px; align-items: center">'
             f'<div style="width: 420px; font-size: 13px; line-height: 19px"><b style="font-size: 15px; font-weight: 600">Emblème du menu : une flamme</b><br>'
             f'<span style="color: {K["Encre2"]}">Remplace l\'extincteur de l\'emblème « incendie » (table Emblemes) : même format, trait et accent orange, '
             f'comme les autres entrées du menu. Menu actif, menu inactif, fil d\'Ariane, 48 et 96 px.</span></div>{rail_ex}</div>'
             f'<p style="margin: 22px 0 0; font-size: 13px; line-height: 19px; color: {K["Encre2"]}">Dans l\'appli : une Image par tuile, Image = la data URI de la table PictosInc '
             f'(maquette/inc/icones/PictosInc.fr.pfx), comme Pictos pour l\'écran Pôle. Le dessin dure 1,15 s, décalé de 0,08 s d\'une tuile à l\'autre ; la boucle suit. '
             f'Avec « réduire les animations », l\'image reste figée dans l\'état du cadre de gauche.</p></div>')
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Icônes animées, accueil Sécurité incendie</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
{corps}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":768}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

def pictos_pfx():
    lignes = [f'  {{c: "{n}"; Sombre: "{anime.data_uri(n, S["Encre2"], S["AccentTexte"])}"; Clair: "{anime.data_uri(n, C["Encre2"], C["AccentTexte"])}"}}' for n in anime.ORDRE]
    return ('//=========== Sécurité incendie : quatre icônes animées de l\'accueil (format de Pictos), proposition du 12/12/2026, non collée ===========\n'
            '// Image d\'une tuile : If(gSombre; LookUp(PictosInc; c = "extincteur").Sombre; LookUp(PictosInc; c = "extincteur").Clair)\n'
            '// Emblème du menu : dans Emblemes, la ligne {k: "incendie"; …} prend d = flamme, a = flamme intérieure (voir IconesInc, clé i_flamme).\n'
            'PictosInc = Table(\n' + ';\n'.join(lignes) + '\n);;\n')

# ------------------------------------------------------------------ écriture et canevas (page « Proposition 3 »)
def main():
    FICH = [('P3_Accueil.dc.html', p_accueil(S)), ('P3_AccueilClair.dc.html', p_accueil(C)), ('P3_Animations.dc.html', p_animations()),
            ('P3_Main.dc.html', p_main()), ('P3_MainNonLu.dc.html', p_main(True)), ('P3_Coupe.dc.html', p_coupe(S)), ('P3_CoupeClair.dc.html', p_coupe(C)),
            ('P3_Etage.dc.html', p_etage()), ('P3_EtageFiche.dc.html', p_etage_fiche()), ('P3_Tournee.dc.html', p_tournee()),
            ('P3_PlansCHJ.dc.html', p_plans_chj()), ('P3_PlansCHN.dc.html', p_plans_chn()), ('P3_Icones.dc.html', p_icones())]
    for n, h in FICH:
        ecrire(n, h)
    print('proposition 3 :', len(FICH), 'planches')
    os.makedirs(os.path.join(D, 'icones', 'anime'), exist_ok=True)
    open(os.path.join(D, 'icones', 'PictosInc.fr.pfx'), 'w', encoding='utf-8').write(pictos_pfx())
    for n in anime.ORDRE:
        open(os.path.join(D, 'icones', 'anime', n + '.svg'), 'w', encoding='utf-8').write(
            anime.svg(n, S['Encre2'], S['AccentTexte'], 48, .15, 'x').replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"', 1) + '\n')
    open(os.path.join(D, 'icones', 'anime', 'flamme.svg'), 'w', encoding='utf-8').write(
        anime.emblème('#A3B8BA', '#E39A4B', 24).replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"', 1) + '\n')

    W, GA = 1366, 80
    Y = [1008, 2016, 3024, 4032]
    B3 = {'P3_Accueil.dc.html': (0, 0, W, 768, 'Accueil du module · quatre couches, icônes animées'),
          'P3_AccueilClair.dc.html': (W + GA, 0, W, 768, 'Accueil du module · thème clair'),
          'P3_Animations.dc.html': (2 * (W + GA), 0, W, 768, 'Icônes animées et emblème du menu'),
          'P3_Main.dc.html': (0, Y[0], W, 768, 'Choix du site (modèle de Scr_Site)'), 'P3_Coupe.dc.html': (W + GA, Y[0], W, 768, 'Coupe de CHJ · bâtiment de l\'appli · thème sombre'),
          'P3_CoupeClair.dc.html': (2 * (W + GA), Y[0], W, 768, 'Coupe de CHJ · thème clair'),
          'P3_Etage.dc.html': (0, Y[1], W, 768, 'Étage CHJ/A/S-3 · locaux et leurs extincteurs'), 'P3_EtageFiche.dc.html': (W + GA, Y[1], W, 768, 'Étage CHJ/A/N00 · fiche d\'un extincteur'),
          'P3_Tournee.dc.html': (2 * (W + GA), Y[1], W, 768, 'Feuille de tournée · 1366 × 768 · page 1'),
          'P3_MainNonLu.dc.html': (0, Y[2], W, 768, 'Choix du site · extincteurs non lus'), 'P3_PlansCHJ.dc.html': (W + GA, Y[2], W, 768, 'Plans · CHJ (dossier sans plan)'),
          'P3_PlansCHN.dc.html': (2 * (W + GA), Y[2], W, 768, 'Plans · CHN par étage (V2)'),
          'P3_Icones.dc.html': (0, Y[3], W, 960, 'Jeu d\'icônes · proposition 3')}
    cpath = os.path.join(P, 'canvas.json')
    c = json.load(open(cpath, encoding='utf-8'))
    if not any(p['id'] == 'p3' for p in c['pages']):
        c['pages'].append({'id': 'p3', 'name': 'Proposition 3'})
    for k in list(c['boards']):
        if k.startswith('P3_'): del c['boards'][k]
    for k, (x, y, w, h, t) in B3.items():
        c['boards'][k] = {'x': x, 'y': y, 'w': w, 'h': h, 'title': t, 'is_interactive': k not in ('P3_Tournee.dc.html', 'P3_Icones.dc.html', 'P3_Animations.dc.html'), 'page': 'p3'}
    c['order'] = [k for k in c['order'] if not k.startswith('P3_')] + list(B3)
    for k in list(c['notes']):
        if k.startswith('p3_'): del c['notes'][k]
    XN = 3 * (W + GA)
    c['notes'].update({
        'p3_titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · proposition 3 (trois tables ECC sur la proposition 2 illustrée, 12/12/2026)', 'kind': 'title1', 'maxW': 4258, 'page': 'p3'},
        'p3_spec0': {'x': XN, 'y': 0, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p3', 'text':
            "Rangée d'accueil (demande d'Anand du 12/12 à 17 h 21) :\n- Le menu prend une flamme (emblème « incendie » de Emblemes, même format).\n"
            "- Un clic sur le menu ouvre l'accueil : quatre couches avec leur icône animée (extincteur, plan, hydrant, détecteur de fumée), chacune avec son état réel ; "
            "hydrants et détection disent qu'ils n'ont pas de donnée.\n- Les locaux (RF, produits dangereux, RX) restent en bandeau sous les tuiles (décision M).\n"
            "- Icônes au format Pictos (écran Pôle) : table PictosInc prête à coller, non collée."},
        'p3_spec1': {'x': XN, 'y': Y[0], 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p3', 'text':
            "Rangée 1 :\n- Choix du site sur le modèle de Scr_Site : CHJ avec sa silhouette (SilhouetteSvg), les 7 sites sans fiche en liste « état inconnu », "
            "un panneau pour ce que MIHA ne montre pas encore.\n- Coupe : CoupeSvg(gBlocs; geo; \"\"; \"\"; gSombre) comme la coupe Env codée ; cases à plat posées dessus "
            "(galerie à plat, case visible si sa BU existe). Orange plein et ⊘ = disparu ; chiffre encadré AccentTexte = à traiter ; « Ok » ; façade nue = aucune fiche ; "
            "cadre Encre 2 px dans la case = étage choisi (Chaud y serait invisible sur une case orange, contrôle P3 n° 2).\n- * : case comptant la fiche aux valeurs d'essai.\n- Un clic choisit l'étage ; le panneau le résume, ouvre l'étage et lance une des deux tournées.\n"
            "- Toutes les couleurs viennent de gPal : la même planche en thème clair à droite.\n- Budget : 300 points (règle mesurée dans Studio), à compter sur le YAML."},
        'p3_spec2': {'x': XN, 'y': Y[1], 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p3', 'text':
            "Rangée 2 :\n- Étage sans onglets : une galerie des locaux (RF, produits dangereux, RX, résumé des extincteurs) ; filtre par défaut « Avec un extincteur ».\n"
            "- Panneau : le local et ses extincteurs ; un clic ouvre la fiche, avec retour au local. Pas de liste imbriquée (×25 points).\n"
            "- Une ligne dit si des extincteurs sont hors des locaux listés (bloc A : N04/039, N07/086, S-1/058).\n"
            "- Tournée au gabarit Scr_HistA4 (1366 × 768, un Print() par page) ; lignes par page à mesurer dans Studio ; noms des locaux lus étage par étage.\n"
            "- La feuille revient remplie à la main : MIHA imprime des cases vides, n'écrit rien."},
        'p3_spec3': {'x': XN, 'y': Y[2], 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p3', 'text':
            "Rangée 3 :\n- Non lu : la tuile de CHJ et la liste disent « non lus », jamais « aucune fiche » ; cadre neutre, sans orange.\n"
            "- Plans CHN : PDF rangés par étage lu dans le nom (+5, +4, +3, +2, +1, 00, -1) ; rapprochement avec les BU non vérifié.\n"
            "- Plans CHJ : un cadre, MIHA ouvre le dossier sans le lire."},
        'p3_questions': {'x': XN, 'y': Y[3], 'w': 460, 'size': 's', 'fill': 'orange', 'page': 'p3', 'text':
            "Questions pour Anand :\n1. Les 296 fiches ont-elles été saisies sur place ? Quand, par qui ?\n2. Qui reporte la feuille de tournée dans SharePoint ?\n"
            "3. Tablette sur le terrain : une seconde appli, ou jamais (I.6) ?\n4. « Aller à » : accepter le code d'un extincteur dans toute l'appli ?\n"
            "5. Fiches de test (dont EXTIN03 de A/N08) : les passer en « Existe = Non » ?\n6. Plans : V1 seulement, ou V2 ?\n7. Modifications P1 à P7 : lesquelles ?"},
    })
    c['launch'] = {'view': 'canvas', 'page': 'p3'}
    json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('canevas :', len(c['boards']), 'planches,', [p['name'] for p in c['pages']])


if __name__ == '__main__':
    main()
