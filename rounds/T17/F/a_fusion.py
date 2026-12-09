"""T17, table A : maquettes du module Projets, angle « suivi budgétaire qui encode ».
Lit les vraies données (rounds/T17/data), écrit 3 pages HTML autonomes 1366 x 768 et les rend en PNG (Playwright).
Usage : python3 rounds/T17/A/a_t17.py"""
import json, re, math, os, sys
from collections import Counter, OrderedDict

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
from design import PAL, PAL_SOMBRE, ICO  # lecture seule
# copie de tools/miha_t12.py EMBLEMES (pas d'import : le module a des effets de bord)
EMBLEMES = [
    ('locaux', 'Locaux', 'M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
    ('incendie', 'Sécurité incendie', 'M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'),
    ('entretien', 'Entretien', 'M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11', 'M5 3v4M3 5h4'),
    ('maintenance', 'Maintenance', 'M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z',
     'M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'),
    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),
]

DATA = os.path.join(RACINE, 'rounds', 'T17', 'data')
PROJ = json.load(open(os.path.join(DATA, 'projets_actifs.json'), encoding='utf-8'))
SUIVI = json.load(open(os.path.join(DATA, 'suivi_au.json'), encoding='utf-8'))
DATES = json.load(open(os.path.join(DATA, 'dates_projets.json'), encoding='utf-8'))
POS = json.load(open(os.path.join(DATA, 'positions.json'), encoding='utf-8'))
CARTE = open(os.path.join(DATA, 'carte_gpt.svg'), encoding='utf-8').read()
N = len(PROJ)
MT = ['budget', 'revised', 'engaged', 'invoiced']
NOMS_MT = {'budget': 'Budget TVAC', 'revised': 'Estimation revue TVAC', 'engaged': 'Engagé TVAC', 'invoiced': 'Facturé TVAC'}
PHASES = ['Idée', 'Faisabilité', 'Programmation', 'Projet', 'Exécution', 'Clôturé']

# ---------------------------------------------------------------- icône du module Projets (proposition)
# Grue de chantier : mât, flèche, contre-flèche, haubans, câble ; détail chaud = la charge levée (le projet).
PROJETS_TRAIT = 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5'
PROJETS_CHAUD = 'M15 11.5h4V15h-4z'
EMB = [(k, t, d, a) for k, t, d, a in EMBLEMES] + [('projets', 'Projets', PROJETS_TRAIT, PROJETS_CHAUD)]


def theme(sombre):
    P = dict(PAL_SOMBRE if sombre else PAL)
    if sombre:
        P.update(Actif='#12393B', TraitFort='#3A5256', Bouton='#4A6468', Est='#2BB5AF', Ouest='#A99BE6', Panneau='#112124',
                 CarteFond='#0F2124', Commune='#17292C', CommuneT='#2A4044', Vide='#7E9497', SurAccent='#0E1B1D', Champ2='#0E1B1D')
    else:
        P.update(Actif='#E6F4F3', TraitFort='#B7C7C9', Bouton='#8FA3A6', Est='#007A75', Ouest='#6A5AB8', Panneau='#FFFFFF',
                 CarteFond='#E9EFEF', Commune='#F7F9F9', CommuneT='#C9D5D6', Vide='#6B7F83', SurAccent='#FFFFFF', Champ2='#FFFFFF')
    return P


def eur(v, vide='non renseigné'):
    if v is None:
        return f'<i class="vide">{vide}</i>'
    return f'{v:,.0f}'.replace(',', ' ') + ' €'


def meur(v):
    return f'{v / 1e6:.2f}'.replace('.', ',') + ' M€'


def pct(a, b):
    return f'{100 * a / b:.1f}'.replace('.', ',') + ' %'


def esc(s):
    return (s or '').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def svg_ico(d, a, trait, chaud, taille=22, w=1.5):
    s = (f'<svg width="{taille}" height="{taille}" viewBox="0 0 24 24" fill="none" stroke-width="{w}" stroke-linecap="round" '
         f'stroke-linejoin="round"><path d="{d}" stroke="{trait}"/>')
    if a:
        s += f'<path d="{a}" stroke="{chaud}"/>'
    return s + '</svg>'


def ico(nom, c, t=18):
    return svg_ico(ICO.get(nom, nom), None, c, c, t)


# ---------------------------------------------------------------- en-tête, rail
def entete(P, fil, sombre):
    sigle = '<svg width="30" height="24" viewBox="0 0 34 28"><path d="M2 14h22M13 3v22M30 3v22" stroke="#E4EEEE" stroke-width="3" fill="none" stroke-linecap="round"/></svg>'
    cote = '<svg width="22" height="10" viewBox="0 0 22 10"><path d="M1 5h20M1 1v8M21 1v8" stroke="#E39A4B" stroke-width="1.2"/></svg>'
    f = []
    for i, t in enumerate(fil):
        if i:
            f.append(f'<span class="cote">{cote}</span>')
        f.append(f'<span class="{"fd" if i == len(fil) - 1 else "fi"}">{esc(t)}</span>')
    th = ico('soleil' if sombre else 'theme', '#FFFFFF', 18)
    return f'''<header class="ent">
 <div class="marque">{sigle}<span>MIHA</span></div><div class="msep"></div>
 <div class="metier">{svg_ico(PROJETS_TRAIT, PROJETS_CHAUD, '#FFFFFF', '#E39A4B', 28)}</div>
 <nav class="fil">{''.join(f)}</nav>
 <div class="aller">{ico('recherche', '#4A6166', 18)}<span>Aller à : 000021, 24/3001202, urgences</span></div>
 <div class="btheme">{th}<span>{"Thème clair" if sombre else "Vert sombre"}</span></div>
</header>'''


def rail(P):
    h = [f'<aside class="rail"><div class="ri" style="top:8px">{ico("M4 7h16M4 12h16M4 17h16", P["Encre2"], 22)}</div>'
         '<div class="rsep" style="top:60px"></div>']
    items = EMB[:5] + [EMB[5]]
    y = 64
    for i, (k, t, d, a) in enumerate(items):
        act = k == 'projets'
        h.append(f'<div class="ri{" act" if act else ""}" style="top:{y}px" title="{t}">'
                 f'{svg_ico(d, a, P["AccentTexte"] if act else P["Encre2"], P["Chaud"], 22)}</div>')
        y += 48
    h.append(f'<div class="rsep" style="top:{y + 2}px"></div>')
    for nom in ['bim', 'elements']:
        h.append(f'<div class="ri" style="top:{y + 4}px">{ico(nom, P["Encre2"], 22)}</div>')
        y += 48
    h.append('</aside>')
    return ''.join(h)


def css(P):
    return f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1366px;height:768px;overflow:hidden;background:{P['Fond']};color:{P['Encre']};font-family:"Segoe UI","Segoe UI Variable",system-ui,"Noto Sans",sans-serif;font-size:13px;position:relative}}
.ent{{position:absolute;left:0;top:0;width:1366px;height:56px;background:{P['Marque']};color:#fff}}
.marque{{position:absolute;left:20px;top:0;height:56px;display:flex;align-items:center;gap:8px;font-size:20px;font-weight:600}}
.msep{{position:absolute;left:132px;top:16px;width:1px;height:24px;background:rgba(255,255,255,.25)}}
.metier{{position:absolute;left:146px;top:14px}}
.fil{{position:absolute;left:184px;top:0;height:56px;display:flex;align-items:center;gap:8px;font-size:15px}}
.fil .fi{{color:{P['SurMarque']}}}.fil .fd{{font-weight:600}}.cote{{display:flex;margin:0 2px}}
.aller{{position:absolute;left:918px;top:10px;width:300px;height:36px;background:{P['Champ']};color:#4A6166;display:flex;align-items:center;gap:8px;padding-left:10px;font-size:14px}}
.btheme{{position:absolute;left:1230px;top:8px;width:128px;height:40px;border:1px solid rgba(255,255,255,.35);display:flex;align-items:center;gap:8px;padding-left:12px;font-size:14px}}
.rail{{position:absolute;left:0;top:56px;width:56px;height:712px;background:{P['Surface']};border-right:1px solid {P['Trait']}}}
.ri{{position:absolute;left:0;width:56px;height:48px;display:flex;align-items:center;justify-content:center}}
.ri.act{{background:{P['Actif']};box-shadow:inset 3px 0 {P['AccentTexte']}}}
.rsep{{position:absolute;left:14px;width:28px;height:1px;background:{P['Trait']}}}
.z{{position:absolute}}
.pan{{background:{P['Surface']};border:1px solid {P['Trait']}}}
h1{{font-size:28px;font-weight:600;line-height:34px}}
.sous{{color:{P['Encre2']};font-size:14px}}
.vide{{color:{P['Vide']};font-style:italic;font-weight:400}}
.btn{{position:absolute;height:40px;border:1px solid {P['Bouton']};display:flex;align-items:center;gap:8px;padding:0 14px;font-size:14px;color:{P['Encre']};background:transparent;cursor:pointer}}
.btn svg{{flex-shrink:0}}.btn.pri{{background:{P['AccentTexte']};border-color:{P['AccentTexte']};color:{P['SurAccent']};font-weight:600}}
.btn.off{{opacity:.45;cursor:default}}
.band{{display:flex}}.band>div{{flex:1;padding:8px 14px;border-left:1px solid {P['Trait']}}}.band>div:first-child{{border-left:0}}
.band .l{{color:{P['Encre2']};font-size:12.5px}}.band .v{{font-size:19px;font-weight:600;line-height:24px}}.band .s{{color:{P['Encre2']};font-size:12px}}
.cov{{height:3px;background:{P['Trait']};margin-top:5px;position:relative}}.cov i{{position:absolute;left:0;top:0;height:3px;background:{P['AccentTexte']}}}
.tabs{{display:flex;gap:0;font-size:12px}}.tabs a{{padding:7px 5px 8px;color:{P['Encre2']};cursor:pointer;border-bottom:2px solid transparent;white-space:nowrap}}
.tabs a.on{{color:{P['AccentTexte']};border-bottom-color:{P['AccentTexte']};background:{P['Actif']};font-weight:600}}
.tabs a b{{font-weight:600;color:{P['Encre']};margin-left:4px}}.tabs a.on b{{color:{P['AccentTexte']}}}
.chip{{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 10px;border:1px solid {P['TraitFort']};font-size:12.5px;color:{P['Encre']}}}
.pt{{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px}}
.kbd{{font-variant-numeric:tabular-nums}}
::-webkit-scrollbar{{width:6px}}::-webkit-scrollbar-thumb{{background:{P['TraitFort']}}}
'''


def page(P, sombre, fil, corps, titre):
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{esc(titre)}</title>'
            f'<style>{css(P)}</style></head><body>{entete(P, fil, sombre)}{rail(P)}{corps}</body></html>')


# ---------------------------------------------------------------- carte
def _poly(d):
    pts = [tuple(map(float, m)) for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)', d.split('Z')[0])]
    return pts


def _dans(x, y, pts):
    c = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]; xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi:
            c = not c
        j = i
    return c


SITES = OrderedDict()  # code -> infos, une bulle par hôpital
DECAL = {'KEN': (-18, 10), 'CON': (21, 9), 'LNI': (0, -12)}  # Mons regroupe deux hôpitaux : deux bulles
for p in PROJ:
    s = SITES.setdefault(p['site'], {'site': p['site'], 'ville': p['city'], 'bassin': p['basin'], 'n': 0, 'nb': 0, 'b': 0, 'vide': 0})
    s['n'] += 1
    if p['budget'] is not None:
        s['nb'] += 1; s['b'] += p['budget']
    if all(p[k] is None for k in MT):
        s['vide'] += 1


def carte(P, w, h, vb=(70, 14, 540, 420)):
    inner = re.sub(r'^<svg[^>]*>', '', CARTE).replace('</svg>', '')
    inner = inner.replace('<g id="markers"></g>', '')
    # communes des villes à projets : data-ville, cliquables
    villes_pos = {v: POS[v] for v in POS if v != 'Nimy'}
    def tag(m):
        d = re.search(r' d="([^"]+)"', m.group(0)).group(1)
        pts = _poly(d)
        for v, (x, y) in villes_pos.items():
            if _dans(x, y, pts):
                b = 'Est' if v in ('La Louvière', 'Nivelles', 'Tubize', 'Lobbes') else 'Ouest'
                return (f'<path class="com sel" data-ville="{v}" fill="{P[b]}" fill-opacity="{.16 if P is not None else 0}" '
                        f'd="{d}"><title>{v}</title></path>')
        return f'<path class="com" fill="{P["Commune"]}" d="{d}"/>'
    inner = re.sub(r'<path fill="#[0-9a-f]{6}" fill-rule="evenodd" d="[^"]+"/>', tag, inner)
    inner = inner.replace('fill="#192d3c"', f'fill="{P["CarteFond"]}"').replace('stroke="#68828f" stroke-opacity=".46"', f'stroke="{P["CommuneT"]}" stroke-opacity="1"')
    inner = inner.replace('stroke="#88a8ac" stroke-opacity=".09"', f'stroke="{P["CommuneT"]}" stroke-opacity=".35"')
    inner = inner.replace('fill="#e0e9e9"', f'fill="{P["Encre2"]}"').replace('stroke="#d2dedc"', f'stroke="{P["Encre2"]}"')
    bul = []
    for code, s in SITES.items():
        if not s['ville']:
            continue
        x, y = POS['Mons' if code in ('KEN', 'CON') else s['ville']]
        dx, dy = DECAL.get(code, (0, 0)); x += dx; y += dy
        r = 9 + 2.3 * math.sqrt(s['n'])
        c = P[s['bassin']]
        part = s['nb'] / s['n']
        circ = 2 * math.pi * (r + 4)
        lx, ly, anc = x + r + 8, y + 5, 'start'
        if code in ('KEN', 'CHW'):
            lx, ly, anc = x, y + r + 20, 'middle'
        if code == 'CON':
            ly = y + 5
        if code == 'LNI':
            lx, ly, anc = x - r - 6, y + 5, 'end'
        bul.append(
            f'<g class="bul" data-site="{code}" onclick="filtreSite(\'{code}\')" style="cursor:pointer">'
            f'<title>{code} · {s["ville"]} : {s["n"]} projets en cours, Budget TVAC renseigné pour {s["nb"]}</title>'
            f'<circle class="halo" cx="{x:.1f}" cy="{y:.1f}" r="{r + 9:.1f}" fill="{c}" fill-opacity="0"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 4:.1f}" fill="none" stroke="{P["TraitFort"]}" stroke-width="3"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 4:.1f}" fill="none" stroke="{P["Chaud"]}" stroke-width="3" '
            f'stroke-dasharray="{circ * part:.1f} {circ:.1f}" transform="rotate(-90 {x:.1f} {y:.1f})"/>'
            f'<circle class="corps" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{P["Surface"]}" stroke="{c}" stroke-width="2"/>'
            f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{P["Encre"]}">{s["n"]}</text>'
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}" font-size="13" font-weight="600" fill="{P["Encre"]}" class="lab">{code}'
            f'<tspan font-weight="400" fill="{P["Encre2"]}"> {s["ville"]}</tspan></text></g>')
    st = (f'<style>.province text{{font-size:11px;letter-spacing:3px;fill:{P["Encre2"]};opacity:.7}}'
          f'.context-city circle{{fill:{P["Vide"]}}}.context-city text{{font-size:10.5px;fill:{P["Vide"]}}}'
          f'.geo-meta text{{font-size:10px;fill:{P["Encre2"]}}}.com.sel{{cursor:pointer}}.com.sel:hover{{fill-opacity:.3}}'
          f'.lab{{paint-order:stroke;stroke:{P["CarteFond"]};stroke-width:3px}}'
          f'.bul.on .halo{{fill-opacity:.25}}.bul.on .corps{{stroke-width:4}}.bul.off{{opacity:.35}}</style>')
    mons = (f'<text x="{POS["Mons"][0]:.0f}" y="{POS["Mons"][1] + 46:.0f}" text-anchor="middle" font-size="12" fill="{P["Encre2"]}" class="lab">Mons · Nimy</text>')
    return (f'<svg id="carte" width="{w}" height="{h}" viewBox="{" ".join(map(str, vb))}" font-family="Segoe UI, system-ui, sans-serif">'
            f'{st}{inner}{"".join(bul)}</svg>')


# ---------------------------------------------------------------- calculs partagés
def tot(k, L=PROJ):
    v = [p[k] for p in L if p[k] is not None]
    return len(v), sum(v)


def files():
    sans_budget = [p for p in PROJ if p['budget'] is None]
    aucun = [p for p in PROJ if all(p[k] is None for k in MT)]
    ecart = sorted([p for p in PROJ if p['budget'] and p['revised'] is not None],
                   key=lambda p: -abs(p['revised'] - p['budget']))
    depass = [p for p in PROJ if p['budget'] and p['engaged'] and p['engaged'] > p['budget']]
    verif = [p for p in PROJ if (p['budget'] == 0 and p['revised']) or (p['engaged'] and p['invoiced'] and p['invoiced'] > p['engaged'])]
    jamais = [p for p in PROJ if p['id'] not in SUIVI]
    sansdates = [p for p in PROJ if p['id'] not in DATES]
    fm = [p for p in PROJ if not p['fm'] or 'X' in p['fm']]
    return OrderedDict([('budget', ('Budget à encoder', sans_budget)), ('jamais', ('Jamais suivi', jamais)),
                        ('ecart', ('Écarts', ecart)), ('depass', ('Dépassements', depass)), ('verif', ('À vérifier', verif)),
                        ('dates', ('Sans dates', sansdates)), ('fm', ('FM provisoire', fm)), ('tous', ('Tous', list(PROJ)))])


ORD_PH = {'Exécution': 0, 'Projet': 1, 'Programmation': 2, 'Faisabilité': 3}


# ================================================================ écran 1 : file de travail (sombre)
def ecran1(sombre=True):
    P = theme(sombre)
    F = files()
    # bandeau
    cells = [f'<div><div class="l">Projets en cours</div><div class="v kbd" id="v_n">{N}</div><div class="s" id="s_n">Faisabilité à Exécution · nature Projet</div></div>']
    for k in MT:
        n, s = tot(k)
        cells.append(f'<div><div class="l">{NOMS_MT[k]}</div><div class="v kbd" id="v_{k}" title="{eur(s)}">{meur(s)}</div>'
                     f'<div class="s" id="s_{k}">{n} / {N} renseignés</div><div class="cov"><i id="c_{k}" style="width:{100 * n / N:.1f}%"></i></div></div>')
    band = f'<div class="z pan band" style="left:72px;top:132px;width:1278px;height:68px">{"".join(cells)}</div>'

    data = json.dumps([{**p, 'k': [c for c, (_, L) in F.items() if p in L]} for p in PROJ], ensure_ascii=False)
    sites_js = json.dumps({c: s for c, s in SITES.items()}, ensure_ascii=False)
    tabs = ''.join(f'<a data-f="{c}" class="{"on" if c == "budget" else ""}" onclick="choisirFile(\'{c}\')">{t}<b class="kbd" id="n_{c}">{len(L)}</b></a>'
                   for c, (t, L) in F.items())

    ecarts_txt = f'sur les {len(F["ecart"][1])} projets ayant une Estimation revue et un Budget TVAC supérieur à 0 (000209, budget 0 €, est dans « À vérifier »)'
    corps = f'''
<div class="z" style="left:72px;top:64px;width:860px;height:62px">
 <h1>Suivi budgétaire</h1>
 <div class="sous">{N} projets en cours · dernier fichier de contrôle : CB_P1 7 sites_TR 2026 3.xlsx · suivi au 08/12/2026</div></div>
<div class="btn" style="left:946px;top:74px;width:238px">{svg_ico(ICO['import'], None, P['Encre'], P['Chaud'], 18)}Saisie en série par fichier</div>
<div class="btn" style="left:1196px;top:74px;width:154px">{ico('pdf', P['Encre'], 18)}Synthèse A4</div>
{band}
<div class="z pan" style="left:72px;top:208px;width:500px;height:544px">
 <div style="position:absolute;left:14px;top:10px;font-size:15px;font-weight:600">Carte des projets en cours</div>
 <div style="position:absolute;left:14px;top:32px;font-size:12.5px;color:{P['Encre2']}">Clic sur une bulle ou une commune : filtre la file de travail</div>
 <div style="position:absolute;left:0;top:56px">{carte(P, 498, 387)}</div>
 <div style="position:absolute;left:14px;top:450px;right:14px;font-size:12.5px;color:{P['Encre2']};display:flex;gap:14px;align-items:center">
  <span><i class="pt" style="background:{P['Est']}"></i>Bassin Est · 58</span><span><i class="pt" style="background:{P['Ouest']}"></i>Bassin Ouest · 60</span>
  <span style="display:flex;align-items:center;gap:6px"><svg width="22" height="12"><path d="M2 6a5 5 0 0 1 10 0" stroke="{P['Chaud']}" stroke-width="3" fill="none"/><path d="M12 6a5 5 0 0 1-10 0" stroke="{P['TraitFort']}" stroke-width="3" fill="none"/></svg>part avec Budget TVAC</span></div>
 <div style="position:absolute;left:14px;top:476px;right:14px;font-size:12.5px;color:{P['Encre2']}">Hors carte : HEL · transversal groupe, 1 projet (000000, non ventilé)</div>
 <div id="filtre" style="position:absolute;left:14px;top:504px;right:14px;white-space:nowrap;display:flex;gap:8px;align-items:center;font-size:12.5px;color:{P['Encre2']}">Filtre : <span class="chip">Tous les sites</span></div>
</div>
<div class="z pan" style="left:584px;top:208px;width:766px;height:544px">
 <div style="position:absolute;left:14px;top:8px;right:8px" class="tabs">{tabs}</div>
 <div style="position:absolute;left:0;right:0;top:44px;height:1px;background:{P['Trait']}"></div>
 <div id="aide" style="position:absolute;left:14px;top:52px;right:14px;height:22px;font-size:12.5px;color:{P['Encre2']}"></div>
 <div class="tete" style="position:absolute;left:0;right:0;top:76px;height:26px">
  <span style="left:14px">Projet · intitulé</span><span style="left:300px">Site · phase</span>
  <span style="left:406px;width:86px;text-align:right">Budget</span><span style="left:494px;width:86px;text-align:right">Estimation</span>
  <span style="left:582px;width:80px;text-align:right">Engagé</span><span style="left:664px;width:80px;text-align:right">Facturé</span></div>
 <div id="liste" style="position:absolute;left:0;right:0;top:104px;bottom:44px;overflow-y:auto"></div>
 <div style="position:absolute;left:0;right:0;bottom:0;height:44px;border-top:1px solid {P['Trait']};display:flex;align-items:center;padding:0 14px;gap:10px;font-size:12.5px;color:{P['Encre2']}">
  <span id="pied"></span><span style="margin-left:auto">Clic sur une ligne : fiche du projet · Entrée : mettre à jour</span></div>
</div>
<style>
.tete span{{position:absolute;top:4px;font-size:12px;color:{P['Encre2']}}}
.lg{{position:relative;height:46px;border-bottom:1px solid {P['Trait']};cursor:pointer;font-size:13px}}
.lg:hover{{background:{P['Actif']}}}.lg.sel{{background:{P['Actif']};box-shadow:inset 3px 0 {P['AccentTexte']}}}
.lg>*{{position:absolute}}.lg .id{{left:14px;top:5px;font-weight:600}}.lg .fm{{left:72px;top:5px;color:{P['Encre2']};font-size:12px}}
.lg .ti{{left:14px;top:24px;width:276px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:{P['Encre2']}}}
.lg .si{{left:300px;top:5px}}.lg .ph{{left:300px;top:24px;color:{P['Encre2']};font-size:12px}}
.lg .m{{top:14px;text-align:right;font-variant-numeric:tabular-nums}}
.lg .m i{{font-size:12px}}
.lg .ec{{position:absolute;top:30px;font-size:11.5px;text-align:right}}
.bdg{{display:inline-block;font-size:11px;padding:0 5px;border:1px solid {P['Chaud']};color:{P['Chaud']};margin-left:6px;line-height:15px}}
</style>
<script>
const P={json.dumps(P)};
const D={data};
const S={sites_js};
const AIDE={{budget:"Projets sans Budget TVAC : à reprendre depuis le fichier de contrôle. Tri : Exécution d'abord.",
 jamais:"Aucune date de suivi budgétaire : absents du dernier fichier de contrôle (49 sur 51 n'ont aussi aucun montant).",
 verif:"Données incohérentes : budget à 0 € avec une estimation (000209), ou facturé supérieur à l'engagé (000249).",
 dates:"Ni Début ni Fin : le projet n'apparaît pas dans le planning. Début et Fin s'encodent dans le panneau Mettre à jour.",
 ecart:"Écart = Estimation revue − Budget TVAC, {ecarts_txt}. Tri : écart absolu décroissant.",
 depass:"Engagé supérieur au Budget TVAC : à expliquer avant la synthèse direction.",
 fm:"N° FM « XX/XXXXXXX » ou vide : le rapprochement avec le fichier de contrôle se fera par n° de projet.",
 tous:"Les {N} projets en cours. Tri : phase (Exécution d'abord), puis n° de projet."}};
let F='budget', SITE=null;
const ORD={{'Exécution':0,'Projet':1,'Programmation':2,'Faisabilité':3}};
function eur(v){{return v==null?'<i class="vide">vide</i>':v.toLocaleString('fr-BE').replace(/\\s/g,'\\u202f')+'\\u202f€'}}
function rendre(){{
 let L=D.filter(p=>p.k.includes(F)&&(!SITE||p.site===SITE||(SITE.startsWith('v:')&&p.city===SITE.slice(2))));
 if(F!=='ecart')L.sort((a,b)=>(ORD[a.phase]-ORD[b.phase])||a.id.localeCompare(b.id));
 document.getElementById('liste').innerHTML=L.map(p=>{{
  let ec='';
  if(p.budget!=null&&p.revised!=null){{const e=p.revised-p.budget;ec=`<span class="ec" style="left:494px;width:86px;color:${{e>0?P.Alerte:P.Succes}}">${{e>0?'+':'−'}}${{Math.abs(e).toLocaleString('fr-BE').replace(/\\s/g,'\\u202f')}}\\u202f€</span>`}}
  let dep=(p.budget&&p.engaged&&p.engaged>p.budget)?'<span class="bdg">engagé &gt; budget</span>':(p.engaged&&p.invoiced&&p.invoiced>p.engaged)?'<span class="bdg">facturé &gt; engagé</span>':'';
  return `<div class="lg${{p.id==='000021'?' sel':''}}" title="${{p.title}}"><span class="id">${{p.id}}</span><span class="fm">${{p.fm||'N° FM vide'}}</span>
  <span class="ti">${{p.title}}</span><span class="si">${{p.site}} <span style="color:${{P.Encre2}}">${{p.city||'groupe'}}</span>${{dep}}</span><span class="ph">${{p.phase}}</span>
  <span class="m" style="left:406px;width:86px">${{eur(p.budget)}}</span><span class="m" style="left:494px;width:86px;top:${{ec?6:14}}px">${{eur(p.revised)}}</span>${{ec}}
  <span class="m" style="left:582px;width:80px">${{eur(p.engaged)}}</span><span class="m" style="left:664px;width:80px">${{eur(p.invoiced)}}</span></div>`}}).join('');
 document.getElementById('aide').textContent=AIDE[F];
 const nb=L.filter(p=>p.budget!=null).length;
 document.getElementById('pied').textContent=`${{L.length}} projet${{L.length>1?'s':''}} dans la file`+(SITE?` · ${{SITE.startsWith('v:')?SITE.slice(2):SITE}}`:'')+` · Budget TVAC renseigné : ${{nb}} / ${{L.length}}`;
 for(const c of Object.keys(AIDE)){{document.getElementById('n_'+c).textContent=D.filter(p=>p.k.includes(c)&&(!SITE||p.site===SITE||(SITE.startsWith('v:')&&p.city===SITE.slice(2)))).length}}
 document.querySelectorAll('.bul').forEach(b=>{{b.classList.toggle('on',b.dataset.site===SITE);b.classList.toggle('off',!!SITE&&!SITE.startsWith('v:')&&b.dataset.site!==SITE)}});
 const s=SITE?(SITE.startsWith('v:')?SITE.slice(2):SITE+' · '+S[SITE].ville):'Tous les sites';
 document.getElementById('filtre').innerHTML='Filtre : <span class="chip">'+s+(SITE?' <b style="cursor:pointer" onclick="filtreSite(null)">×</b>':'')+'</span>'+(SITE&&!SITE.startsWith('v:')?' <span>'+S[SITE].nb+' / '+S[SITE].n+' avec budget · '+S[SITE].vide+' sans montant</span>':'');
}}
function bande(){{
 const L=D.filter(p=>!SITE||p.site===SITE||(SITE.startsWith('v:')&&p.city===SITE.slice(2)));
 document.getElementById('v_n').textContent=L.length;
 document.getElementById('s_n').textContent=SITE?'périmètre filtré par la carte':'Faisabilité à Exécution · nature Projet';
 for(const k of ['budget','revised','engaged','invoiced']){{const v=L.filter(p=>p[k]!=null);const t=v.reduce((a,p)=>a+p[k],0);
  document.getElementById('v_'+k).textContent=(t/1e6).toFixed(2).replace('.',',')+'\u202fM€';
  document.getElementById('s_'+k).textContent=v.length+' / '+L.length+' renseignés';
  document.getElementById('c_'+k).style.width=(L.length?100*v.length/L.length:0)+'%'}}
}}
function choisirFile(c){{F=c;document.querySelectorAll('.tabs a[data-f]').forEach(a=>a.classList.toggle('on',a.dataset.f===c));rendre()}}
function filtreSite(c){{SITE=(SITE===c)?null:c;rendre();bande()}}
document.querySelectorAll('.com.sel').forEach(e=>e.addEventListener('click',()=>filtreSite('v:'+e.dataset.ville)));
const q=new URLSearchParams(location.search);if(q.get('site'))SITE=q.get('site');if(q.get('f'))F=q.get('f');
choisirFile(F);bande();
</script>'''
    return page(P, sombre, ['Projets', 'Suivi budgétaire', 'File de travail'], corps, 'MIHA · Projets · File de travail')


# ================================================================ écran 2 : fiche projet + panneau d'encodage (sombre)
def ecran2(sombre=True, pid='000021'):
    P = theme(sombre)
    p = next(x for x in PROJ if x['id'] == pid)
    b, r, e, f = (p[k] for k in MT)
    # montants
    def cell(lbl, v, sous):
        return f'<div><div class="l">{lbl}</div><div class="v kbd">{eur(v)}</div><div class="s">{sous}</div></div>'
    band = (cell('Budget TVAC', b, 'référence des calculs') +
            cell('Estimation revue TVAC', r, 'écart non calculable' if r is None else '') +
            cell('Engagé TVAC', e, f'{pct(e, b)} du budget' if b and e is not None else '') +
            cell('Facturé TVAC', f, f'{pct(f, e)} de l\'engagé' if b and e and f is not None else ''))
    # barre budgétaire
    W = 704
    barre = ''
    if b:
        we, wf = W * e / b, W * f / b
        barre = f'''<svg width="{W + 2}" height="46" style="position:absolute;left:14px;top:30px">
 <rect x="1" y="8" width="{W}" height="14" fill="none" stroke="{P['TraitFort']}"/>
 <rect x="1" y="8" width="{we:.1f}" height="14" fill="{P['AccentTexte']}" fill-opacity=".35"/>
 <rect x="1" y="8" width="{wf:.1f}" height="14" fill="{P['AccentTexte']}"/>
 <path d="M{W + 1} 2v26" stroke="{P['Chaud']}" stroke-width="1.5"/>
 <text x="1" y="40" font-size="11.5" fill="{P['Encre2']}">0</text>
 <text x="{wf:.0f}" y="40" font-size="11.5" fill="{P['Encre']}" text-anchor="middle">Facturé {pct(f, b)}</text>
 <text x="{we:.0f}" y="40" font-size="11.5" fill="{P['Encre']}" text-anchor="middle">Engagé {pct(e, b)}</text>
 <text x="{W}" y="40" font-size="11.5" fill="{P['Chaud']}" text-anchor="end">Budget 100 %</text></svg>'''
    # phases
    ph = []
    x = 14
    for i, nom in enumerate(PHASES):
        cur = nom == p['phase']
        passe = PHASES.index(nom) < PHASES.index(p['phase'])
        col = P['AccentTexte'] if cur else (P['Encre2'] if passe else P['Vide'])
        ph.append(f'<div style="position:absolute;left:{x}px;top:6px;width:116px;font-size:12.5px;color:{col};{"font-weight:600" if cur else ""}">'
                  f'<div style="height:3px;background:{col if (cur or passe) else P["Trait"]};margin-bottom:6px"></div>{nom}</div>')
        x += 120
    # journal
    ex = (f'<span class="bdg" style="border-color:{P["AccentTexte"]};color:{P["AccentTexte"]}">aperçu, non enregistré</span>')
    fict = f'<span class="bdg">FICTIF</span>'
    journal = f'''
 <div class="jl">
  <i class="pt2" style="border-color:{P['AccentTexte']};border-style:dashed"></i>
  <div class="jd">à l'enregistrement<br>{ex}</div>
  <div class="jc">Estimation revue TVAC<br><span>CB_P1 7 sites_TR 2026 3.xlsx</span></div>
  <div class="jv"><i class="vide">vide</i> → <b>135&#8239;000&#8239;€</b> <span style="font-size:11.5px;color:{P['Encre2']}">exemple</span><br><span><i class="vide">motif à saisir</i></span></div>
  <div class="jp">Anand Reckem<br><span>événement : à saisir</span></div></div>
 <div class="jl">
  <i class="pt2"></i>
  <div class="jd">03/12/2026<br><span>date du fichier</span> {fict}</div>
  <div class="jc">Estimation revue TVAC<br><span>DEMO_CHJ_Controle_budgetaire_2026-12-03.xlsx</span></div>
  <div class="jv"><s>120&#8239;000&#8239;€</s> → <b>135&#8239;000&#8239;€</b><br><span><i>Simulation de révision après adaptation du phasage des travaux</i></span></div>
  <div class="jp">Anand Reckem<br><span>FICTIF – CHJ – Révision de l'estimation des urgences</span></div></div>
 <div style="position:absolute;left:14px;top:186px;right:14px;font-size:12px;color:{P['Encre2']};line-height:17px">
  La ligne fictive dit 120&#8239;000 € avant, alors que la liste n'a pas d'estimation revue pour 000021 : un vrai journal ne doit pas pouvoir écrire un « avant » différent de la valeur lue.
  La deuxième ligne fictive du journal (autre projet) n'apparaît pas ici.</div>'''
    # panneau d'encodage
    champs = [('Budget TVAC', eur(b), '', False), ('Estimation revue', eur(r, 'vide'), '135 000', True),
              ('Engagé TVAC', eur(e), '', False), ('Facturé TVAC', eur(f), '', False)]
    lignes = []
    y = 0
    for lbl, av, nv, chg in champs:
        lignes.append(f'''<div class="ch" style="top:{y}px">
  <div class="chl">{lbl}</div><div class="cha kbd">{av}</div><div class="chf">→</div>
  <div class="chi{" mod" if chg else ""}">{nv + "&#8239;€" if nv else '<span class="ph2">inchangé</span>'}</div>
  {f'<div class="chx">exemple</div>' if chg else ''}</div>''')
        y += 44
    lignes.append(f'''<div class="ch" style="top:{y}px"><div class="chl">Phase</div><div class="cha">{p['phase']}</div><div class="chf">→</div>
  <div class="chi sel2"><span class="ph2">inchangée</span><svg width="12" height="12" style="position:absolute;right:8px;top:13px"><path d="M2 4l4 4 4-4" stroke="{P['Encre2']}" stroke-width="1.5" fill="none"/></svg></div></div>''')
    y += 44
    lignes.append(f'''<div class="ch" style="top:{y}px"><div class="chl">Suivi budgétaire au</div><div class="cha"><i class="vide">non relevé</i></div><div class="chf">→</div>
  <div class="chi"><span>08/12/2026</span></div><div class="chx" style="color:{P['Encre2']};border-color:{P['TraitFort']}">auto</div></div>''')
    panneau = f'''
<div class="z" style="left:886px;top:64px;width:480px;height:704px;background:{P['Panneau']};border-left:1px solid {P['TraitFort']};box-shadow:-12px 0 24px rgba(0,0,0,{.35 if sombre else .08})">
 <div style="position:absolute;left:20px;top:14px;font-size:18px;font-weight:600">Mettre à jour le projet {pid}</div>
 <div style="position:absolute;left:20px;top:40px;font-size:12.5px;color:{P['Encre2']}">Chaque champ changé écrit une ligne dans le journal des modifications.</div>
 <div style="position:absolute;right:14px;top:14px">{ico('fermer', P['Encre2'], 20)}</div>
 <div class="sec" style="top:70px">1 · Source</div>
 <div class="lab2" style="left:20px;top:96px">Fichier de contrôle budgétaire</div>
 <div class="inp" style="left:20px;top:114px;width:440px">CB_P1 7 sites_TR 2026 3.xlsx<svg width="12" height="12" style="position:absolute;right:10px;top:13px"><path d="M2 4l4 4 4-4" stroke="{P['ChampTexte']}" stroke-width="1.5" fill="none"/></svg></div>
 <div class="lab2" style="left:20px;top:156px">Onglet · ligne</div>
 <div class="inp" style="left:20px;top:174px;width:140px">Bassin Est</div><div class="inp" style="left:166px;top:174px;width:60px"><span class="ph2">n°</span></div>
 <div class="lab2" style="left:238px;top:156px">Date du fichier</div><div class="inp" style="left:238px;top:174px;width:106px">08/12/2026</div>
 <div class="lab2" style="left:354px;top:156px">Date de l'événement</div><div class="inp req" style="left:354px;top:174px;width:106px"><span class="ph2">jj/mm/aaaa</span></div>
 <div class="sec" style="top:222px">2 · Valeurs <span style="font-weight:400;color:{P['Encre2']}">actuelle → nouvelle</span></div>
 <div style="position:absolute;left:20px;top:248px;width:440px;height:264px">{''.join(lignes)}</div>
 <div class="sec" style="top:520px">3 · Motif <span style="font-weight:400;color:{P['Danger']}">obligatoire</span></div>
 <div class="inp req" style="left:20px;top:544px;width:440px;height:52px;align-items:flex-start;padding-top:8px"><span class="ph2">Pourquoi ce changement ? Ex. révision après adaptation du phasage</span></div>
 <div style="position:absolute;left:20px;top:604px;display:flex;gap:6px;white-space:nowrap">
  <span class="chip">Contrôle budgétaire</span><span class="chip">Révision d'estimation</span><span class="chip">Correction d'encodage</span></div>
 <div style="position:absolute;left:0;right:0;top:640px;height:1px;background:{P['Trait']}"></div>
 <div style="position:absolute;left:20px;top:650px;width:220px;font-size:12.5px;line-height:17px"><b>1 champ changé → 1 ligne de journal</b><br>
  <span style="color:{P['Danger']}">Manque : motif, date de l'événement</span></div>
 <div class="btn" style="left:248px;top:652px;width:84px;justify-content:center">Annuler</div>
 <div class="btn pri off" style="left:340px;top:652px;width:120px;justify-content:center">Enregistrer</div>
</div>'''
    corps = f'''
<div class="btn" style="left:72px;top:72px;width:52px;justify-content:center">{ico('retour', P['Encre'], 18)}</div>
<div class="z" style="left:138px;top:64px;width:740px">
 <h1 style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{pid} · {esc(p['title'])}</h1>
 <div class="sous">N° FM {p['fm']} · {p['site']} {p['city']} · Bassin {p['basin']} · Pôle {p['pole']}</div></div>
<div class="z pan band" style="left:72px;top:132px;width:800px;height:68px">{band}</div>
<div class="z pan" style="left:72px;top:208px;width:800px;height:132px">
 <div style="position:absolute;left:14px;top:8px;font-size:14px;font-weight:600">Consommation du budget</div>
 <div style="position:absolute;right:14px;top:9px;font-size:12px;color:{P['Encre2']}">taux = montant / Budget TVAC, si les deux existent</div>
 {barre}
 <div style="position:absolute;left:0;top:84px;width:800px;height:48px;border-top:1px solid {P['Trait']}">{''.join(ph)}</div>
</div>
<div class="z pan" style="left:72px;top:348px;width:800px;height:404px">
 <div style="position:absolute;left:14px;top:8px;font-size:14px;font-weight:600">Journal des modifications</div>
 <div style="position:absolute;left:220px;top:9px;font-size:12.5px;color:{P['Encre2']}">1 ligne pour ce projet, fictive · du plus récent au plus ancien</div>
 <div class="tete2" style="top:36px"><span style="left:40px">Date · source</span><span style="left:196px">Champ · fichier</span><span style="left:430px">Avant → après · motif</span><span style="left:640px">Par · titre</span></div>
 <div style="position:absolute;left:0;right:0;top:60px;height:160px">
  <div style="position:absolute;left:23px;top:14px;width:1px;height:100px;background:{P['TraitFort']}"></div>{journal}</div>
</div>
{panneau}
<style>
.tete2{{position:absolute;left:0;right:0;height:20px}}.tete2 span{{position:absolute;font-size:12px;color:{P['Encre2']}}}
.jl{{position:relative;height:76px;font-size:13px}}.jl>div{{position:absolute;top:8px;line-height:18px}}.jl span{{color:{P['Encre2']};font-size:12px}}
.pt2{{position:absolute;left:18px;top:12px;width:11px;height:11px;border-radius:50%;border:2px solid {P['AccentTexte']};background:{P['Surface']}}}
.jd{{left:40px;width:150px}}.jc{{left:196px;width:228px}}.jv{{left:430px;width:204px}}.jp{{left:640px;width:150px}}
.jc span{{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.jl s{{color:{P['Encre2']}}}
.bdg{{display:inline-block;font-size:10.5px;padding:0 5px;border:1px solid {P['Chaud']};color:{P['Chaud']};line-height:15px;font-style:normal}}
.sec{{position:absolute;left:20px;font-size:14px;font-weight:600}}
.lab2{{position:absolute;font-size:12px;color:{P['Encre2']}}}
.inp{{position:absolute;height:36px;background:{P['Champ']};color:{P['ChampTexte']};display:flex;align-items:center;padding:0 10px;font-size:13.5px}}
.inp.req{{box-shadow:inset 0 0 0 2px {P['Danger']}}}
.ph2{{color:#6B7F83;font-style:italic}}
.ch{{position:absolute;left:0;width:440px;height:40px}}.ch>div{{position:absolute;top:0;height:36px;display:flex;align-items:center}}
.chl{{left:0;width:132px;font-size:12.5px;color:{P['Encre2']}}}.cha{{left:132px;width:112px;justify-content:flex-end;font-size:13px}}
.chf{{left:250px;color:{P['Chaud']}}}.chi{{left:268px;width:172px;background:{P['Champ']};color:{P['ChampTexte']};padding:0 10px;font-size:13.5px;justify-content:flex-end}}
.chi.sel2{{justify-content:flex-start}}
.chi.mod{{box-shadow:inset 3px 0 {P['Chaud']};font-weight:600}}
.chx{{left:376px;top:-9px!important;height:14px!important;font-size:10px;padding:0 4px;border:1px solid {P['Chaud']};color:{P['Chaud']};background:{P['Panneau']}}}
</style>'''
    return page(P, sombre, ['Projets', 'Bassin Est', 'CHJ La Louvière', pid], corps, f'MIHA · Projet {pid}')


# ================================================================ écran 3 : saisie en série par fichier (clair)
def ecran3(sombre=False):
    P = theme(sombre)
    est = [p for p in PROJ if p['basin'] == 'Est']
    est.sort(key=lambda p: (p['site'], ORD_PH[p['phase']], p['id']))
    par_site = Counter(p['site'] for p in est)
    rows = []
    for p in est:
        mod = p['id'] == '000021'
        def c(k):
            v = p[k]
            nv = ''
            if mod and k == 'revised':
                nv = '<span class="nvx">135&#8239;000&#8239;€</span><span class="ex">exemple</span>'
            return (f'<td class="av">{eur(v, "vide")}</td><td class="nv{" m" if nv else ""}">{nv}</td>')
        etat = ('<span style="color:%s">1 champ</span>' % P['Chaud']) if mod else ''
        rows.append(f'<tr class="{"m" if mod else ""}"><td class="pr"><b>{p["id"]}</b> <span class="fm">{p["fm"]}</span><br>'
                    f'<span class="ti">{esc(p["title"])}</span></td><td class="st">{p["site"]}<br><span class="fm">{p["phase"]}</span></td>'
                    f'<td class="li"><span class="ph2">n°</span></td>{"".join(c(k) for k in MT)}<td class="et">{etat}</td></tr>')
    chips = ''.join(f'<span class="chip{" on" if i == 0 else ""}">{s} · {n}</span>' for i, (s, n) in enumerate([('Tous', len(est))] + sorted(par_site.items())))
    etapes = ''.join(f'<div class="et2{" on" if i <= 2 else ""}"><b>{i + 1}</b>{t}</div>' for i, t in enumerate(
        ['Fichier', 'Onglet', 'Valeurs', 'Motif']))
    corps = f'''
<div class="btn" style="left:72px;top:72px;width:52px;justify-content:center">{ico('retour', P['Encre'], 18)}</div>
<div class="z" style="left:138px;top:64px;width:700px"><h1>Saisie en série par fichier</h1>
 <div class="sous">Reporter un onglet du fichier de contrôle budgétaire, projet par projet, avec un motif commun</div></div>
<div class="z" style="left:1010px;top:78px;display:flex;gap:4px">{etapes}</div>
<div class="z pan" style="left:72px;top:132px;width:1278px;height:64px">
 <div class="lab2" style="left:14px;top:6px">Fichier de contrôle budgétaire</div><div class="inp" style="left:14px;top:22px;width:300px;border:1px solid {P['TraitFort']}">CB_P1 7 sites_TR 2026 3.xlsx</div>
 <div class="lab2" style="left:326px;top:6px">Date du fichier</div><div class="inp" style="left:326px;top:22px;width:120px;border:1px solid {P['TraitFort']}">08/12/2026</div>
 <div class="lab2" style="left:458px;top:6px">Onglet</div>
 <div style="position:absolute;left:458px;top:22px" class="tabs"><a class="on">Bassin Est<b>58</b></a><a>Bassin Ouest<b>60</b></a><a>Non ventilé<b>1</b></a></div>
 <div class="btn" style="left:784px;top:12px;width:268px;white-space:nowrap">{ico('import', P['Encre'], 18)}Coller les colonnes depuis Excel</div>
 <div style="position:absolute;left:1060px;top:10px;width:206px;font-size:11.5px;color:{P['Encre2']};line-height:15px">Colonnes : n° projet ou N° FM, Budget, Estimation, Engagé, Facturé</div>
</div>
<div class="z" style="left:72px;top:206px;display:flex;gap:6px;align-items:center;font-size:12.5px;color:{P['Encre2']}">Site : {chips}
 <span style="margin-left:18px">Colonne grise : valeur actuelle dans la liste · colonne blanche : nouvelle valeur (vide = inchangé)</span></div>
<div class="z pan" style="left:72px;top:242px;width:1278px;height:450px;overflow:hidden">
 <table><colgroup><col style="width:280px"><col style="width:86px"><col style="width:52px"><col style="width:100px"><col style="width:100px"><col style="width:100px"><col style="width:100px"><col style="width:100px"><col style="width:100px"><col style="width:100px"><col style="width:100px"><col style="width:60px"></colgroup><thead><tr><th class="pr">Projet · N° FM · intitulé</th><th class="st">Site · phase</th><th class="li">Ligne</th>
 <th colspan="2">Budget TVAC</th><th colspan="2">Estimation revue TVAC</th><th colspan="2">Engagé TVAC</th><th colspan="2">Facturé TVAC</th><th class="et">État</th></tr>
 <tr class="sub"><th></th><th></th><th></th>{'<th>actuel</th><th>nouveau</th>' * 4}<th></th></tr></thead>
 <tbody>{''.join(rows)}</tbody></table>
</div>
<div class="z pan" style="left:72px;top:700px;width:1278px;height:56px;display:flex;align-items:center;gap:14px;padding:0 14px;font-size:13px">
 <div><b>1 changement sur 1 projet</b> → 1 ligne de journal<br><span style="color:{P['Encre2']};font-size:12px">58 projets dans l'onglet · 57 inchangés</span></div>
 <div class="inp req" style="position:relative;width:390px;border:1px solid {P['TraitFort']}"><span class="ph2">Motif commun obligatoire, repris sur chaque ligne</span></div>
 <div class="inp req" style="position:relative;width:180px;white-space:nowrap;border:1px solid {P['TraitFort']}"><span class="ph2">Date de l'événement</span></div>
 <div class="btn" style="position:relative;margin-left:auto">Vérifier</div>
 <div class="btn pri off" style="position:relative">Enregistrer 1 changement</div>
</div>
<style>
.lab2{{position:absolute;font-size:12px;color:{P['Encre2']}}}
.inp{{position:absolute;height:34px;background:{P['Champ2']};color:{P['Encre']};display:flex;align-items:center;padding:0 10px;font-size:13.5px}}
.inp.req{{box-shadow:inset 3px 0 {P['Danger']}}}
.ph2{{color:{P['Vide']};font-style:italic}}
.tabs a{{padding:6px 10px 7px}}
.chip.on{{border-color:{P['AccentTexte']};color:{P['AccentTexte']};background:{P['Actif']};font-weight:600}}
.et2{{display:flex;align-items:center;gap:6px;font-size:12.5px;color:{P['Encre2']};padding:6px 8px;border-bottom:2px solid {P['Trait']}}}
.et2 b{{display:inline-flex;width:20px;height:20px;border-radius:50%;border:1.5px solid {P['Encre2']};align-items:center;justify-content:center;font-size:11px}}
.et2.on{{color:{P['Encre']};border-bottom-color:{P['AccentTexte']}}}.et2.on b{{border-color:{P['AccentTexte']};color:{P['AccentTexte']}}}
table{{border-collapse:collapse;width:100%;font-size:12.5px;table-layout:fixed}}
th{{text-align:right;font-weight:400;color:{P['Encre2']};font-size:12px;padding:6px 8px 2px;border-bottom:0}}
tr.sub th{{font-size:11px;padding:0 8px 5px;border-bottom:1px solid {P['TraitFort']}}}
th.pr,th.st,th.li{{text-align:left}}th[colspan]{{text-align:center;border-bottom:1px solid {P['Trait']};color:{P['Encre']};font-weight:600}}
td{{padding:4px 8px;border-bottom:1px solid {P['Trait']};text-align:right;font-variant-numeric:tabular-nums;height:42px;vertical-align:middle}}
td.pr,td.st,td.li{{text-align:left}}td{{overflow:hidden}}
.pr .ti{{color:{P['Encre2']};white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block;max-width:262px}}.fm{{color:{P['Encre2']};font-size:11.5px}}
col.pr{{width:300px}}
td.av{{background:{P['Fond']};color:{P['Encre2']}}}
td.nv{{box-shadow:inset 0 0 0 1px {P['Trait']};background:{P['Champ2']}}}
td.nv.m{{box-shadow:inset 3px 0 {P['Chaud']},inset 0 0 0 1px {P['Chaud']};font-weight:600;color:{P['Encre']};position:relative}}
.ex{{position:absolute;right:4px;top:2px;font-size:9.5px;font-weight:400;color:{P['Chaud']}}}
.nvx{{position:relative;top:4px}}
td.et{{text-align:left;font-size:12px}}
tr.m td.pr{{box-shadow:inset 3px 0 {P['Chaud']}}}
</style>'''
    return page(P, sombre, ['Projets', 'Suivi budgétaire', 'Saisie en série'], corps, 'MIHA · Projets · Saisie en série')


# ---------------------------------------------------------------- écriture et rendu
def main():
    pages = [('maquette_1_file_de_travail_sombre', ecran1(True)),
             ('maquette_2_fiche_encodage_sombre', ecran2(True)),
             ('maquette_3_saisie_serie_clair', ecran3(False))]
    for nom, html in pages:
        open(os.path.join(ICI, nom + '.html'), 'w', encoding='utf-8').write(html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={'width': 1366, 'height': 768})
        for nom, _ in pages:
            pg.goto('file://' + os.path.join(ICI, nom + '.html'))
            pg.wait_for_timeout(200)
            pg.screenshot(path=os.path.join(ICI, nom + '.png'))
        # état filtré par la carte (preuve du clic)
        pg.goto('file://' + os.path.join(ICI, 'maquette_1_file_de_travail_sombre.html'))
        pg.click('g.bul[data-site="KEN"]')
        pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(ICI, 'maquette_1b_carte_filtre_KEN.png'))
        b.close()


if __name__ == '__main__':
    main()
