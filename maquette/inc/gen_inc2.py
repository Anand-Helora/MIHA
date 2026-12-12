# Proposition 2 de la maquette Sécurité incendie (INC TR2, trois tables ECC challengées, 12/12/2026).
# Décisions : rounds/INC/TR2/DECISIONS_TR2.md. Données : rounds/INC/DONNEES*.md et rounds/INC/maquette/*.json (relevés du 12/12/2026).
# Les planches de la proposition 1 (gen_inc.py) sont gardées sur la page « Proposition 1 » du même canevas.
import json, os, datetime
from base import *

ORA_T, TIRET, SEL_F, OKB = '#F1D3B0', '#5E7C7F', '#12393B', '#4A6366'
ALERTE_F = '#2A2216'
R = os.path.join(D, '..', '..', 'rounds', 'INC', 'maquette')
ET = [r for r in DATA['etages'] if r['bloc'] not in ('NA', 'TOUS')]
IDX = {(r['bloc'], r['etage']): r for r in ET}
EX = [r for r in ET if r['extincteurs']]
def s(k): return sum(r['extincteurs'][k] for r in EX)
TOT, OK, NE, NA, DIS = s('total'), s('ok'), s('nok_expire'), s('nok_autre'), s('disparu')
NOK = NE + NA; ATR = NOK + DIS
assert (TOT, OK, NE, NA, DIS, ATR) == (296, 124, 121, 29, 22, 172)
N_SANS = len(ET) - len(EX); assert (len(ET), len(EX), N_SANS) == (117, 63, 54)
BLOCS = sorted({r['bloc'] for r in ET}, key=lambda b: b.lower())       # Sort(Bloc) de l'Env : A, Add, AdG, B…
assert BLOCS[:3] == ['A', 'Add', 'AdG'] and len(BLOCS) == 23
NIV = ['N08', 'N07', 'N06', 'N05', 'N04', 'N03', 'N02b', 'N02', 'N01b', 'N01', 'N00', 'S-1', 'S-2', 'S-3']
BLA = json.load(open(os.path.join(R, 'chj_blocA_extincteurs.json'), encoding='utf-8'))['extincteurs']
assert len(BLA) == 68
CHN = json.load(open(os.path.join(R, 'chn_plans.json'), encoding='utf-8'))['fichiers']
LU_EXT = 'lu le 12/12/2026 à 13 h 10'

# ------------------------------------------------------------------ signes (décision Env 8) et icônes (icones.py, format Ico2C)
from icones import svg as _svg, ICONES, GROUPES, nouvelles
def ico(nom, coul, t=16, sw=1.5, acc=None):
    return _svg(nom, coul, acc, t, sw)

def pastille(nom, t=36, fond=None, bord=None, trait=TXT, acc=None, ti=None, vide=False):
    """Icône posée sur un carré : repère de l'écran ou de la tuile. vide : sans donnée (contour en tirets, gris)."""
    if vide:
        return (f'<span aria-hidden="true" style="width: {t}px; height: {t}px; box-sizing: border-box; flex-shrink: 0; display: inline-flex; align-items: center; justify-content: center; '
                f'border: 1px dashed {TIRET}">{ico(nom, GRIS, ti or round(t * .58), 1.5, GRIS)}</span>')
    fond = fond or SEL_F; bord = bord or '#1F4F51'
    return (f'<span aria-hidden="true" style="width: {t}px; height: {t}px; box-sizing: border-box; flex-shrink: 0; display: inline-flex; align-items: center; justify-content: center; '
            f'background: {fond}; border: 1px solid {bord}">{ico(nom, trait, ti or round(t * .58), 1.5, acc)}</span>')

def badge(kind, txt):
    if kind == 'dis':
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 1px 7px; background: {ORA}; color: #1A1206; font-weight: 600; font-size: 12px; white-space: nowrap">{ico('disparu', "#1A1206", 13, 2)}{txt}</span>'
    if kind in ('exp', 'nok'):
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 0 7px; border: 1px solid {ORA}; color: {ORA_T}; font-size: 12px; white-space: nowrap">{ico("expire" if kind == "exp" else "nok", ORA, 13, 2)}{txt}</span>'
    if kind == 'ok':
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 0 7px; border: 1px solid {OKB}; color: {TXT}; font-size: 12px; white-space: nowrap">{ico('ok', ACC, 13, 2)}{txt}</span>'
    return f'<span style="display: inline-block; padding: 0 7px; border: 1px solid {OKB}; color: {TXT}; font-size: 12px; white-space: nowrap">{txt}</span>'

def gris(txt): return f'<span style="color: {GRIS}">{txt}</span>'

def bande(fait, tech, alerte=False, icone='date'):
    fond, filet, coul = (ALERTE_F, ORA, ORA_T) if alerte else (PAN, BORD, SEC)
    return (f'<div role="note" style="position: absolute; left: 56px; top: 56px; width: 1310px; height: 30px; box-sizing: border-box; padding: 0 16px; '
            f'display: flex; align-items: center; gap: 8px; background: {fond}; border-bottom: 1px solid {filet}; color: {coul}; font-size: 12px; white-space: nowrap; overflow: hidden">'
            + (ico('alerte', ORA, 15) if alerte else ico(icone, SEC, 14)) +
            f'<span style="flex: 1; overflow: hidden; text-overflow: ellipsis"><b style="color: {"#FFFFFF" if alerte else TXT}; font-weight: 600">{fait}</b> · {tech}</span>'
            f'<a href="#" style="display: inline-flex; align-items: center; gap: 5px; color: {SEC}; text-decoration: underline; margin-left: 4px">{ico("sources", SEC, 14)}Sources et définitions</a>'
            f'<span style="display: inline-flex; align-items: center; gap: 5px; color: {TXT}; margin-left: 8px">{ico("cadenas", TXT, 14)}Lecture seule : MIHA consulte, n\'écrit rien</span></div>')

ONG = {'ext': ('extincteur', 'Extincteurs'), 'loc': ('local', 'Locaux : RF, produits dangereux, RX'), 'plan': ('plan', 'Plans d\'évacuation')}
def onglets(actif, n_ext, y=130, hrefs=None):
    hrefs = hrefs or {}
    h = f'<nav aria-label="Couches" style="position: absolute; left: 72px; top: {y}px; display: flex; align-items: center; width: 1278px; border-bottom: 1px solid {BORD}">'
    for k, (ic, t) in ONG.items():
        href = hrefs.get(k, '#')
        if k == actif:
            h += (f'<a href="{href}" aria-current="page" style="position: relative; display: inline-flex; align-items: center; gap: 8px; height: 38px; padding: 0 16px 0 12px; background: {SEL_F}; color: #FFFFFF; text-decoration: none; font-size: 13px">{ico(ic, "#FFFFFF", 18)}{t}'
                  f'<span style="position: absolute; left: 0; right: 0; bottom: -1px; height: 3px; background: {ACC}"></span></a>')
        else:
            h += f'<a href="{href}" style="display: inline-flex; align-items: center; gap: 8px; height: 38px; padding: 0 16px 0 12px; color: {TXT}; text-decoration: none; font-size: 13px">{ico(ic, SEC, 18, 1.5, SEC)}{t}</a>'
    h += (f'<span style="flex: 1"></span><span style="display: inline-flex; align-items: center; gap: 8px; font-size: 12px; color: {GRIS}; padding-right: 4px">Sans donnée réelle :'
          f'<span style="display: inline-flex; align-items: center; gap: 4px">{ico("hydrant", GRIS, 16, 1.5, GRIS)}hydrants</span>'
          f'<span style="display: inline-flex; align-items: center; gap: 4px">{ico("centrale", GRIS, 16, 1.5, GRIS)}centrales incendie</span></span>')
    return h + '</nav>'

def chip(txt, actif=False, off=False, icone=None, coul=None):
    st = 'opacity: .55; ' if off else ''
    ic = ico(icone, coul or (ACC if actif else SEC), 14, 1.75, coul or (ACC if actif else SEC)) if icone else ''
    return (f'<button type="button" aria-pressed="{"true" if actif else "false"}" style="{st}height: 28px; padding: 0 11px; font-size: 12px; display: inline-flex; align-items: center; gap: 6px; '
            f'border: 1px solid {ACC if actif else TIRET}; background: {SEL_F if actif else "transparent"}; color: {TXT}">{ic}{txt}</button>')

def cle(k, v, w=132, icone=None, acc=None):
    ic = ico(icone, SEC, 16, 1.5, acc or SEC) if icone else '<span style="width: 16px; flex-shrink: 0"></span>'
    return (f'<div style="display: flex; align-items: flex-start; gap: 8px; padding: 5px 0; border-top: 1px solid {BORD}; font-size: 12px; line-height: 16px">'
            f'{ic}<span style="width: {w - 24}px; flex-shrink: 0; color: {SEC}">{k}</span><span style="min-width: 0">{v}</span></div>')

def h1(txt, sous='', y=94, icone=None):
    return (f'<div style="position: absolute; left: 72px; top: {y}px; display: flex; align-items: center; gap: 12px; width: 1278px">'
            + (pastille(icone, 32) if icone else '') +
            f'<h1 style="margin: 0; font-size: 24px; line-height: 30px; font-weight: 600; white-space: nowrap">{txt}</h1>'
            f'<span style="font-size: 13px; color: {SEC}; padding-top: 4px">{sous}</span></div>')

def titre_pan(txt, icone=None, sous=None):
    return (f'<h2 style="margin: 0 0 {2 if sous else 10}px; display: flex; align-items: center; gap: 8px; font-size: 15px; line-height: 20px; font-weight: 600">'
            + (ico(icone, TXT, 18) if icone else '') + f'{txt}</h2>'
            + (f'<p style="margin: 0 0 8px; font-size: 12px; line-height: 16px; color: {SEC}">{sous}</p>' if sous else ''))

def panneau(x, y, w, h, corps, label):
    return (f'<aside aria-label="{label}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {PAN}; '
            f'border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">{corps}</aside>')

FIL_CHJ = ('CHJ', 'P2_Coupe.dc.html')
BANDE_EXT = ('Extincteurs : fiches créées le 10/06/2026, date de la visite non encodée', f'293 sur 296 jamais modifiées depuis · {LU_EXT}')

# ------------------------------------------------------------------ 1. choix du site
SANS = gris('aucun dossier connu')
SITES = [('CHJ', 'La Louvière', 4426, True, f'dossier sans plan <span style="color: {SEC}">(constaté hors MIHA)</span>', True),
         ('CHN', 'Nivelles', 1436, False, 'dossier Évacuation connu, non lu par MIHA', False),
         ('CHW', 'Boussu', 719, False, 'dossier Évacuation connu, non lu par MIHA', False),
         ('CHL', 'Lobbes', 1009, False, SANS, False), ('CHT', 'Tubize', 517, False, SANS, False),
         ('CON', 'Mons', 1420, False, SANS, False), ('KEN', 'Mons', 892, False, SANS, False), ('HDN', None, 0, False, SANS, False)]

def barre(w, h=12):
    """Barre des statuts encodés de CHJ : mêmes signes que la coupe (disparu plein, Nok contour, Ok gris)."""
    seg = [(DIS, f'background: {ORA}'), (NOK, f'border: 2px solid {ORA}'), (OK, f'background: {OKB}')]
    return (f'<span role="img" aria-label="{DIS} disparus, {NOK} Nok, {OK} Ok sur {TOT} fiches" style="display: flex; gap: 2px; width: {w}px; height: {h}px">'
            + ''.join(f'<span style="flex: {n} 0 0; box-sizing: border-box; {st}"></span>' for n, st in seg) + '</span>')
def barre_vide(w=56, h=10):
    return f'<span aria-hidden="true" style="display: inline-block; width: {w}px; height: {h}px; box-sizing: border-box; border: 1px dashed {TIRET}; background: {HACH}"></span>'

def ligne_t(icone, lab, val, wl=74):
    return (f'<div style="display: flex; align-items: flex-start; gap: 8px; font-size: 12px; line-height: 18px">{ico(icone, SEC, 16, 1.5, SEC)}'
            f'<span style="width: {wl}px; flex-shrink: 0; color: {SEC}">{lab}</span><span style="min-width: 0">{val}</span></div>')

def entete_t(code, ville, sel):
    return (f'<div style="display: flex; align-items: center; gap: 10px">{pastille("site", 30, trait=TXT if sel else SEC, acc=ORA if sel else SEC, fond=SEL_F if sel else FOND)}'
            f'<b style="font-size: 17px; font-weight: 600">{code}</b>' + (f'<span style="font-size: 13px; color: {SEC}">{ville}</span>' if ville else '') + '</div>')

POS = {'CHJ': (72, 180, 652), 'CHN': (736, 180, 320), 'CHW': (72, 364, 320), 'CHL': (404, 364, 320), 'CHT': (736, 364, 320),
       'CON': (72, 548, 320), 'KEN': (404, 548, 320), 'HDN': (736, 548, 320)}
def tuile(t):
    code, ville, loc, ext, plan, rf = t
    x, y, w = POS[code]
    if code == 'CHJ':
        gauche = (f'<div style="width: 290px; flex-shrink: 0">'
                  f'<div style="display: flex; align-items: center; gap: 8px; font-size: 12px; color: {SEC}">{ico("extincteur", SEC, 16, 1.5, SEC)}Extincteurs'
                  f'<b style="margin-left: auto; color: {TXT}; font-size: 13px; font-weight: 600">{TOT} fiches</b></div>'
                  f'<div style="margin: 10px 0">{barre(290)}</div>'
                  f'<div style="display: flex; gap: 5px">{badge("dis", f"{DIS} disparus")}{badge("nok", f"{NOK} Nok")}{badge("ok", f"{OK} Ok")}</div></div>')
        droite = ('<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 7px">'
                  + ligne_t('local', 'Locaux', f'4 426 existants<span style="color: {SEC}">, dont 2 de test</span>')
                  + ligne_t('plan', 'Plans', plan)
                  + ligne_t('rf', 'Locaux RF', f'67<span style="color: {SEC}">, dont 2 de test · 2 étages</span>') + '</div>')
        corps = (f'<div style="display: flex; align-items: center">{entete_t(code, ville, True)}'
                 f'<span style="margin-left: auto; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; color: {ACC}">{ico("coupe", ACC, 18)}Ouvrir la coupe{ico("suivant", ACC, 14)}</span></div>'
                 f'<div style="display: flex; gap: 28px; margin-top: 14px">{gauche}<span style="width: 1px; background: {BORD}"></span>{droite}</div>')
        st = f'border: 2px solid {ACC}; background: {SEL_F}'
    else:
        locs = (f'{loc:,}'.replace(',', ' ') + ' existants') if loc else gris('aucun local encodé')
        corps = (entete_t(code, ville, False) + '<div style="margin-top: 12px; display: flex; flex-direction: column; gap: 6px">'
                 + ligne_t('local', 'Locaux', locs)
                 + ligne_t('extincteur', 'Extincteurs', f'<span style="display: inline-flex; align-items: center; gap: 8px">{barre_vide()}{gris("aucune fiche")}</span>')
                 + ligne_t('plan', 'Plans', plan) + ligne_t('rf', 'Locaux RF', gris('non renseigné')) + '</div>')
        st = f'border: 1px solid {BORD}; background: {PAN}'
    return (f'<a href="{"P2_Coupe.dc.html" if code == "CHJ" else "#"}" aria-label="Site {code}, ouvrir sa coupe" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: 176px; '
            f'box-sizing: border-box; padding: 12px 16px; {st}; color: {TXT}; text-decoration: none; display: block">{corps}</a>')

couv = (f'<div role="note" style="position: absolute; left: 72px; top: 140px; width: 984px; height: 30px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 8px; '
        f'background: {PAN}; border-left: 3px solid {ACC}; font-size: 13px">{ico("info", ACC, 16)}'
        f'<span>Extincteurs : des fiches à CHJ seulement. <span style="color: {SEC}">Les 7 autres sites n\'ont aucune fiche : leur état est inconnu.</span></span></div>')
def ligne_dir(pas, txt):
    return f'<div style="display: flex; gap: 12px; padding: 10px 0; border-top: 1px solid {BORD}; font-size: 13px; line-height: 18px">{pas}<div style="min-width: 0">{txt}</div></div>'
direction = panneau(1074, 140, 276, 586, titre_pan('Pour la direction')
    + ligne_dir(pastille('date', 30, acc=ORA), f'<b style="font-weight: 600">Extincteurs</b> : fiches à CHJ seulement, créées le 10/06/2026 ; date de la visite non encodée.')
    + ligne_dir(pastille('extincteur', 30, acc=ORA), f'CHJ, {TOT} fiches : <b style="font-weight: 600">{DIS} disparus</b>, <b style="font-weight: 600">{NOK} Nok</b> dont {NE} expirés, {OK} Ok.')
    + ligne_dir(pastille('plan', 30, acc=ORA), f'<b style="font-weight: 600">Plans d\'évacuation</b> : dossiers connus à CHN et CHW (et au Pôle 5 : Péronnes, Régie). CHJ : dossier sans plan.')
    + ligne_dir(pastille('hydrant', 30, vide=True), f'Hydrants : <b style="font-weight: 600">aucune donnée réelle</b>.')
    + ligne_dir(f'<span style="display: flex; flex-direction: column; gap: 4px">{pastille("produits", 30, vide=True)}{pastille("rx", 30, vide=True)}</span>',
                'Produits dangereux, RX : aucun « Oui » hors fiches de test.')
    + ligne_dir(pastille('centrale', 30, vide=True), 'Centrales : aucune source.')
    + f'<p style="position: absolute; left: 16px; right: 16px; bottom: 14px; margin: 0; font-size: 12px; line-height: 16px; color: {SEC}">'
      f'Ok et Nok sont des statuts encodés dans les fiches, pas des verdicts de conformité.</p>', 'Pour la direction')
p_main = page('Sécurité incendie, choix du site', chrome(fil(('Pôle hospitalier (PO1)', None))) + '\n' + bande(*BANDE_EXT)
              + h1('Sécurité incendie · choisir un site', 'Pôle hospitalier (PO1) · 8 sites', icone='site') + couv
              + ''.join(tuile(t) for t in SITES) + direction)

# ------------------------------------------------------------------ 2. coupe de CHJ (chiffre seul, panneau « étages triés »)
CW, CH_, PX, PY = 37, 26, 39, 29
GX, GY = 72 + 48, 222
def case(b, n, filtre=None):
    r = IDX.get((b, n))
    x = GX + BLOCS.index(b) * PX; y = GY + NIV.index(n) * PY
    if not r:
        return ''
    e = r['extincteurs']; lab = f'CHJ/{b}/{n}'
    if not e:
        nl = r['locaux']; nl_t = 'aucun local encodé' if not nl else ('1 local' if nl == 1 else f'{nl} locaux')
        return (f'<span title="{lab} : aucune fiche d\'extincteur ({nl_t})" style="position: absolute; left: {x}px; top: {y}px; width: {CW}px; height: {CH_}px; '
                f'box-sizing: border-box; border: 1px dashed {TIRET}; background: {HACH}"></span>')
    nok = e['nok_expire'] + e['nok_autre']; at = nok + e['disparu']
    if e['disparu']:
        fond, coul, bord, bw = ORA, '#1A1206', ORA, 1
    elif nok:
        fond, coul, bord, bw = PAN, TXT, ORA, 2
    else:
        fond, coul, bord, bw = PAN, GRIS, OKB, 1
    txt = str(at) if at else 'Ok'
    if e['disparu']:
        txt = f'<span style="display: inline-flex; align-items: center; gap: 2px">{ico("disparu", "#1A1206", 10, 2.4)}{txt}</span>'
    def q(k, sg, pl): return 'aucun ' + sg if k == 0 else (f'1 {sg}' if k == 1 else f'{k} {pl}')
    aria = f'{lab} : {q(at, "à traiter", "à traiter")} sur {q(e["total"], "fiche", "fiches")} ({q(e["disparu"], "disparu", "disparus")}, {q(nok, "Nok", "Nok")})'
    return (f'<a href="{"P2_Etage.dc.html" if (b, n) == ("A", "S-3") else "#"}" aria-label="{aria}" title="{aria}" style="position: absolute; left: {x}px; top: {y}px; width: {CW}px; height: {CH_}px; box-sizing: border-box; '
            f'border: {bw}px solid {bord}; background: {fond}; color: {coul}; text-decoration: none; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600">{txt}</a>')
_c = [r['extincteurs'] for r in EX]
assert sum(1 for e in _c if e['disparu']) == 10 and sum(1 for e in _c if not e['disparu'] and e['nok_expire'] + e['nok_autre']) == 41 and sum(1 for e in _c if e['ok'] == e['total']) == 12

def grille():
    g = ''
    for j, n in enumerate(NIV):
        g += f'<span style="position: absolute; left: 72px; top: {GY + j * PY}px; width: 42px; height: {CH_}px; display: flex; align-items: center; font-size: 11px; color: {SEC}">{n}</span>'
    g += ''.join(case(b, n) for b in BLOCS for n in NIV)
    ysol = GY + NIV.index('S-1') * PY - 2
    xf = GX + len(BLOCS) * PX
    g += f'<span style="position: absolute; left: {GX - 6}px; top: {ysol - 1}px; width: {len(BLOCS) * PX + 44}px; height: 2px; background: {SEC}"></span>'
    g += (f'<svg aria-hidden="true" style="position: absolute; left: {xf + 2}px; top: {ysol + 1}px" width="38" height="9" viewBox="0 0 38 9" fill="none" stroke="{SEC}" stroke-width="1.2" stroke-linecap="round">'
          + ''.join(f'<path d="M{x} 7.5l3.5-5.5"></path>' for x in range(2, 36, 7)) + '</svg>'
          f'<span style="position: absolute; left: {xf + 4}px; top: {ysol - 17}px; font-size: 11px; color: {SEC}">sol</span>')
    yb = GY + len(NIV) * PY + 2
    for i, b in enumerate(BLOCS):
        sans = not any(IDX[(b, n)]['extincteurs'] for n in NIV if (b, n) in IDX)
        g += f'<span style="position: absolute; left: {GX + i * PX}px; top: {yb}px; width: {CW}px; text-align: center; font-size: 11px; line-height: 16px; font-weight: 600; color: {GRIS if sans else TXT}">{b}</span>'
    return g

filtres = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 180px; display: flex; gap: 6px; align-items: center; font-size: 12px; color: {SEC}">'
           + ico('filtre', SEC, 16) + chip('Tout', True) + f'<span style="margin-left: 10px">Fiches</span>' + chip(f'Disparus · {DIS}', icone='disparu', coul=ORA) + chip(f'Nok expirés · {NE}', icone='expire', coul=ORA)
           + chip(f'Nok autre motif · {NA}', icone='nok', coul=ORA) + f'<span style="margin-left: 10px">Étages</span>' + chip(f'Sans fiche · {N_SANS} sur {len(ET)}', icone='sans_fiche', coul=GRIS) + '</div>')
def ech(fond, bord, bw, txt, coul, dash='solid'):
    return (f'<span style="min-width: 30px; padding: 0 3px; height: 18px; box-sizing: border-box; border: {bw}px {dash} {bord}; background: {fond}; color: {coul}; font-size: 11px; font-weight: 600; '
            f'display: inline-flex; align-items: center; justify-content: center">{txt}</span>')
leg = (f'<div style="position: absolute; left: 72px; top: 660px; width: 990px; display: flex; flex-wrap: wrap; column-gap: 18px; row-gap: 6px; font-size: 12px; color: {SEC}; align-items: center">'
       f'<span>Chiffre = fiches à traiter (disparus et Nok)</span>'
       f'<span style="display: flex; align-items: center; gap: 6px">{ech(ORA, ORA, 1, f'<span style="display: inline-flex; align-items: center; gap: 2px">{ico("disparu", "#1A1206", 10, 2.4)}10</span>', "#1A1206")}au moins un disparu</span>'
       f'<span style="display: flex; align-items: center; gap: 6px">{ech(PAN, ORA, 2, "6", TXT)}des Nok</span>'
       f'<span style="display: flex; align-items: center; gap: 6px">{ech(PAN, OKB, 1, "Ok", GRIS)}tout Ok</span>'
       f'<span style="display: flex; align-items: center; gap: 6px">{ech(HACH, TIRET, 1, "", GRIS, "dashed")}aucune fiche</span></div>'
       f'<p style="position: absolute; left: 72px; top: 690px; width: 990px; margin: 0; font-size: 12px; color: {SEC}">'
       f'Aucune fiche ne veut pas dire « aucun extincteur ». Ok et Nok sont des statuts encodés, pas des verdicts de conformité.</p>')

def ligne_tri(href, et, val, total, k):
    return (f'<a href="{href}" style="display: flex; align-items: center; gap: 10px; height: 30px; padding: 0 6px; border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px">'
            f'<b style="width: 70px; font-weight: 600">{et}</b>{badge(k, str(val))}<span style="color: {SEC}; font-size: 12px">sur {total} fiches</span></a>')
DIS_L = sorted([r for r in EX if r['extincteurs']['disparu']], key=lambda r: (-r['extincteurs']['disparu'], r['bloc'], r['etage']))
NE_L = sorted([r for r in EX if r['extincteurs']['nok_expire']], key=lambda r: (-r['extincteurs']['nok_expire'], r['bloc'], r['etage']))
assert [(r['bloc'], r['etage']) for r in DIS_L[:3]] == [('EC', 'N00'), ('EBT', 'N00'), ('A', 'S-3')] and len(DIS_L) == 10
assert [(r['bloc'], r['etage']) for r in NE_L[:3]] == [('A', 'S-3'), ('C', 'S-1'), ('CU', 'S-1')] and len(NE_L) == 44
def href_et(r): return 'P2_Etage.dc.html' if (r['bloc'], r['etage']) == ('A', 'S-3') else '#'
def sous_t(icone, txt, m='4px 0'):
    return f'<div style="display: flex; align-items: center; gap: 6px; font-size: 12px; color: {SEC}; margin: {m}">{ico(icone, ORA, 14, 1.75)}{txt}</div>'
tri = (titre_pan('Étages triés', 'tri', 'Par nombre de fiches, sans pondération. Un clic ouvre l\'étage.')
       + sous_t('disparu', f'Disparus · {len(DIS_L)} étages')
       + ''.join(ligne_tri(href_et(r), f'{r["bloc"]}/{r["etage"]}', r['extincteurs']['disparu'], r['extincteurs']['total'], 'dis') for r in DIS_L[:3])
       + f'<a href="#" style="display: block; padding: 5px 6px; border-top: 1px solid {BORD}; font-size: 12px">et 7 étages avec 1 disparu</a>'
       + sous_t('expire', f'Nok expirés · {len(NE_L)} étages', '10px 0 4px')
       + ''.join(ligne_tri(href_et(r), f'{r["bloc"]}/{r["etage"]}', r['extincteurs']['nok_expire'], r['extincteurs']['total'], 'exp') for r in NE_L[:3])
       + f'<a href="#" style="display: block; padding: 5px 6px; border-top: 1px solid {BORD}; font-size: 12px">et 41 autres étages</a>'
       + f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; padding-top: 10px; border-top: 1px solid {BORD}">'
       f'<div style="display: flex; gap: 8px; font-size: 12px; line-height: 17px; color: {SEC}; margin-bottom: 10px">{ico("responsables", SEC, 16, 1.5, SEC)}<span>Responsables du site : prévention, sécurité et signalisation renseignés.</span></div>'
       f'<div style="display: flex; flex-direction: column; gap: 8px">{btn(ico("carte_site", TXT, 16) + "Carte d\'identité du site", "#")}'
       f'<span style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; box-sizing: border-box; border: 1px dashed {TIRET}; color: {GRIS}; font-size: 13px">{ico("tournee", GRIS, 16, 1.5, GRIS)}Tournée : choisir un étage</span></div></div>')
p_coupe = page('Coupe de CHJ, extincteurs', chrome(fil(('PO1', 'P2_Main.dc.html'), ('CHJ', None))) + '\n' + bande(*BANDE_EXT)
               + h1('Coupe de CHJ · extincteurs', f'{ATR} à traiter sur {TOT} fiches · cliquez une case pour ouvrir l\'étage', icone='coupe')
               + onglets('ext', '', hrefs={'loc': 'P2_Locaux.dc.html', 'plan': 'P2_PlansCHJ.dc.html'})
               + filtres + grille() + leg + panneau(1074, 178, 276, 540, tri, 'Étages triés'))

# ------------------------------------------------------------------ 3. coupe, source non lue
nonlu = (f'<div role="alert" style="position: absolute; left: 72px; top: 222px; width: 990px; height: 200px; box-sizing: border-box; padding: 20px 24px; background: {ALERTE_F}; border: 1px solid {ORA}; '
         f'display: flex; gap: 20px">{pastille("liste_non_lue", 56, fond="#3A2A14", bord=ORA, trait=ORA_T, acc=ORA)}<div>'
         f'<div style="font-size: 17px; font-weight: 600; color: #FFFFFF">Extincteurs non lus : la coupe n\'affiche rien</div>'
         f'<div style="margin-top: 8px; font-size: 13px; line-height: 19px; color: {ORA_T}">La lecture de la liste des extincteurs a échoué.<br>'
         f'Les cases ne sont pas dessinées : une case vide ferait croire à un étage sans fiche.</div>'
         f'<div style="margin-top: 16px">{btn(ico("actualiser", "#06292D", 16) + "Réessayer", "#", True)}</div></div></div>')
pan_nl = panneau(1074, 178, 276, 540,
                 titre_pan('Étages triés', 'tri', 'Indisponible tant que la liste n\'est pas lue en entier.') +
                 f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px"><span style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; '
                 f'box-sizing: border-box; border: 1px dashed {TIRET}; color: {GRIS}; font-size: 13px">{ico("imprimer", GRIS, 16, 1.5, GRIS)}Impression désactivée</span></div>', 'Étages triés')
p_nonlu = page('Coupe de CHJ, extincteurs non lus', chrome(fil(('PO1', 'P2_Main.dc.html'), ('CHJ', None))) + '\n'
               + bande('Extincteurs : non lus', 'rien n\'est affiché', alerte=True)
               + h1('Coupe de CHJ · extincteurs', 'liste non lue', icone='coupe')
               + onglets('ext', '', hrefs={'loc': 'P2_Locaux.dc.html', 'plan': 'P2_PlansCHJ.dc.html'}) + nonlu + pan_nl)

# ------------------------------------------------------------------ 4. étage A/S-3, extincteurs
S3 = [r for r in BLA if r['etage'] == 'S-3']
ORDRE = {'Disparu': 0, 'Nok': 1, 'Ok': 3}
def rang(r): return (ORDRE[r['statut']] + (0 if r['statut'] != 'Nok' or r['expire'] == 'Oui' else 1), r['local'], r['code'])
S3.sort(key=rang)
assert len(S3) == 19 and sum(r['statut'] == 'Disparu' for r in S3) == 2 and sum(r['statut'] == 'Nok' for r in S3) == 13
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
AGENT = {'Poudre': 'poudre', 'CO2': 'co2', 'Mousse': 'mousse', 'Mousse / CO2': 'mousse', 'À vérifier': 'inconnu', 'Inconnu': 'inconnu'}
def typ_ico(r, coul=TXT):
    return (f'<span style="display: inline-flex; align-items: center; gap: 7px">{ico(AGENT[r["type"]], SEC if r["type"] in ("À vérifier", "Inconnu") else coul, 16)}'
            f'<span style="color: {SEC if r["type"] in ("À vérifier", "Inconnu") else coul}">{r["type"]}</span>'
            + (f'<span style="color: {SEC}">{r["souscat"]}</span>' if r['souscat'] != 'Standard' else '') + '</span>')
def rangee(i, r, sel):
    k, lab = motif(r)
    y = 248 + i * 32
    st = f'background: {SEL_F}; outline: 2px solid {ACC}; outline-offset: -2px' if sel else 'background: transparent'
    typ = typ_ico(r)
    return (f'<a href="#" aria-label="{r["titre"]}, {lab}" style="position: absolute; left: 0; top: {y - 248}px; width: 806px; height: 32px; box-sizing: border-box; padding: 0 12px; '
            f'display: flex; align-items: center; gap: 12px; border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px; {st}">'
            f'<span style="width: 190px">{badge(k, lab)}</span><span style="width: 76px; font-weight: 600">{r["code"]}</span>'
            f'<span style="width: 172px">{r["local"]:03d} <span style="color: {SEC}">{r["nom_local"]}</span></span><span style="width: 148px">{typ}</span>'
            f'<span style="color: {SEC}; font-size: 12px; white-space: nowrap">créée le 10/06/2026</span></a>')
def th_i(w, icone, txt):
    return f'<span style="width: {w}px; display: inline-flex; align-items: center; gap: 6px">' + (ico(icone, SEC, 14, 1.5, SEC) if icone else '') + f'{txt}</span>'
ent = (f'<div style="position: absolute; left: 72px; top: 224px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; font-size: 12px; color: {SEC}">'
       + th_i(190, None, 'Statut encodé · motif') + th_i(76, 'extincteur', 'Extincteur') + th_i(172, 'local', 'Local') + th_i(148, None, 'Type') + th_i(120, 'date', 'Fiche') + '</div>')
liste = (f'<div role="list" aria-label="Extincteurs de l\'étage" style="position: absolute; left: 72px; top: 248px; width: 820px; height: 448px; overflow: hidden; border-bottom: 1px solid {BORD}">'
         + ''.join(rangee(i, r, r['code'] == 'EXTIN03') for i, r in enumerate(S3))
         + f'<span style="position: absolute; right: 2px; top: 4px; width: 4px; height: 300px; background: {TIRET}"></span></div>')
f3 = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 182px; display: flex; align-items: center; gap: 6px">'
      + ico('filtre', SEC, 16) + chip('Tous · 19', True) + chip('Disparus · 2', icone='disparu', coul=ORA) + chip('Nok · 13', icone='nok', coul=ORA) + chip('Ok · 4', icone='ok', coul=ACC) + '</div>')
sel = next(r for r in S3 if r['code'] == 'EXTIN03')
def cadre(x, titre, icone='photo'):
    return (f'<div style="position: absolute; left: {x}px; top: 70px; width: 205px; height: 84px; box-sizing: border-box; border: 1px solid {BORD}; background: {FOND}; '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; color: {GRIS}; font-size: 12px">{ico(icone, GRIS, 26, 1.5, GRIS)}<span>{titre}</span>'
            f'<span style="font-size: 11px">lue à l\'ouverture de la fiche</span></div>')
fiche = panneau(904, 182, 446, 536,
    f'<div style="display: flex; align-items: center; gap: 12px">{pastille("extincteur", 40, acc=ORA)}<div style="min-width: 0">'
    f'<div style="display: flex; align-items: center; gap: 10px"><h2 style="margin: 0; font-size: 17px; font-weight: 600">{sel["code"]}</h2>{badge("dis", "Disparu")}</div>'
    f'<p style="margin: 3px 0 0; font-size: 12px; color: {SEC}">{sel["titre"]} · fiche créée le 10/06/2026, jamais modifiée</p></div></div>'
    + cadre(16, 'Photo') + cadre(225, 'Photo Benor', 'benor') +
    f'<div style="position: absolute; left: 16px; right: 16px; top: 166px">'
    + cle('Local', f'<a href="#">{sel["local"]:03d} · {sel["nom_local"]}</a>', 172, icone='local')
    + cle('Type', f'{sel["type"]} · {sel["souscat"]}', 172, icone=AGENT[sel['type']])
    + cle('État physique, expiré', gris('— (sans objet : appareil disparu)'), 172, icone='expire')
    + cle('Benor · cartouche', f'{sel["benor"]} · {sel["cartouche"]}', 172, icone='benor')
    + cle('Installation', gris('non renseignée'), 172, icone='date') + cle('Péremption', gris('non renseignée'), 172, icone='date')
    + cle('Dernier contrôle', gris('non renseigné'), 172, icone='date') + cle('Commentaire', gris('non renseigné'), 172, icone='sources')
    + f'</div><div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; gap: 8px; flex-wrap: wrap">'
      f'{btn(ico("tournee", "#06292D", 16, 1.5, "#06292D") + "Tournée : étage ou bloc A", "P2_Tournee.dc.html", True)}{btn(ico("lien", TXT, 16) + "Consulter dans SharePoint (hors MIHA)", "#")}</div>', 'Fiche de l\'extincteur')
p_etage = page('Étage CHJ/A/S-3, extincteurs', chrome(fil(('PO1', 'P2_Main.dc.html'), FIL_CHJ, ('A/S-3', None))) + '\n' + bande(*BANDE_EXT)
               + h1('Étage CHJ/A/S-3', '33 locaux existants · 19 fiches d\'extincteurs, dont 15 à traiter', icone='etage')
               + onglets('ext', '', hrefs={'plan': 'P2_PlansCHJ.dc.html'}) + f3 + ent + liste + fiche)

# ------------------------------------------------------------------ 5. étage A/N00, locaux
LOCX = [('003', 'asc', '90', ''), ('004', 'sas ascenseur', '120', '2 Nok'), ('005', 'logette', '', ''), ('006', 'ascenceur', '', ''),
        ('007', 'ascenceur', '', ''), ('008', 'ascenceur', '', ''), ('009', 'gaine technique', '', ''), ('010', 'palier escalier', '', ''),
        ('011', 'escalier', '', ''), ('012', 'gaine technique', '', ''), ('013', 'couloir', '', '1 Nok'), ('014', 'gaine technique', '', '')]
def rf_chip(rf):
    return (f'<span style="display: inline-flex; align-items: center; gap: 5px; height: 22px; padding: 0 8px 0 5px; box-sizing: border-box; border: 1px solid #35504F; background: {FOND}; font-size: 12px">'
            f'{ico("rf", TXT, 15)}RF {rf}</span>')
def rl(i, l):
    num, nom, rf, ex = l
    sel = num == '004'
    st = f'background: {SEL_F}; outline: 2px solid {ACC}; outline-offset: -2px' if sel else 'background: transparent'
    return (f'<a href="#" aria-label="Local {num} {nom}" style="position: absolute; left: 0; top: {i * 32}px; width: 806px; height: 32px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; '
            f'border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px; {st}">'
            f'<span style="width: 50px; font-weight: 600">{num}</span><span style="width: 200px">{nom}</span><span style="width: 110px">{rf_chip(rf) if rf else gris("non renseigné")}</span>'
            f'<span style="width: 140px">{gris("non renseigné")}</span><span style="width: 110px">{gris("non renseigné")}</span><span>{badge("nok", ex) if ex else gris("—")}</span></a>')
entl = (f'<div style="position: absolute; left: 72px; top: 224px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; font-size: 12px; color: {SEC}">'
        + th_i(50, 'local', 'Local') + th_i(200, None, 'Nom, tel qu\'encodé') + th_i(110, 'rf', 'Degré RF') + th_i(140, 'produits', 'Produits dangereux')
        + th_i(110, 'rx', 'RX') + th_i(120, 'extincteur', 'Extincteurs') + '</div>')
listel = (f'<div role="list" aria-label="Locaux de l\'étage" style="position: absolute; left: 72px; top: 248px; width: 820px; height: 384px; overflow: hidden">'
          + ''.join(rl(i, l) for i, l in enumerate(LOCX))
          + f'<span style="position: absolute; right: 2px; top: 4px; width: 4px; height: 70px; background: {TIRET}"></span></div>'
          f'<a href="#" style="position: absolute; left: 72px; top: 636px; width: 820px; height: 32px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 8px; '
          f'border-top: 1px solid {BORD}; border-bottom: 1px solid {BORD}; color: {SEC}; text-decoration: none; font-size: 12px">{ico('suivant', SEC, 14)}'
          f'Fiches de test · 3 : A/N00/001, 002 et 001.1 (comptées, valeurs non montrées)</a>')
f4 = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 182px; display: flex; gap: 6px; align-items: center">'
      + ico('filtre', SEC, 16) + chip('Tous · 68', True) + chip('Avec un degré RF · 37', icone='rf', coul=SEC) + chip('Avec un extincteur · 3', icone='extincteur', coul=SEC) + '</div>'
      + f'<div style="position: absolute; left: 84px; top: 680px; display: inline-flex; align-items: center; gap: 6px; font-size: 12px; color: {GRIS}">{ico("produits", GRIS, 16, 1.5, GRIS)}{ico("rx", GRIS, 16, 1.5, GRIS)}'
        f'Produits dangereux et RX : aucun « Oui » hors fiches de test</div>')
def h3_i(icone, txt):
    return f'<h3 style="margin: 18px 0 6px; display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600">{ico(icone, TXT, 17)}{txt}</h3>'
fiche4 = panneau(904, 182, 446, 536,
    f'<div style="display: flex; align-items: center; gap: 12px; margin-bottom: 14px">{pastille("local", 40, acc=ORA)}<div>'
    f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">004 · sas ascenseur</h2>'
    f'<p style="margin: 3px 0 0; font-size: 12px; color: {SEC}">CHJ/A/N00/004 · Couloir · 41,2 m² · fiche modifiée le 12/05/2026</p></div></div>'
    + cle('Degré RF', f'{rf_chip("120")} <span style="color: {SEC}">sens à confirmer (paroi, porte ou compartiment)</span>', icone='rf')
    + cle('Produits dangereux', gris('non renseigné'), icone='produits') + cle('RX', gris('non renseigné'), icone='rx')
    + h3_i('extincteur', 'Extincteurs du local · 2 fiches')
    + cle('EXTIN01', badge('nok', 'Nok · Benor et cartouche inconnus'), 88) + cle('EXTIN02', badge('nok', 'Nok · Benor illisible'), 88)
    + h3_i('plan', 'Plan d\'évacuation')
    + f'<div style="display: flex; align-items: center; gap: 8px; font-size: 12px; color: {GRIS}">{ico("dossier_vide", GRIS, 16, 1.5, GRIS)}dossier de CHJ sans plan (constaté le 12/12/2026 hors MIHA)</div>'
    + f'<div style="position: absolute; left: 16px; bottom: 16px">{btn(ico("local", TXT, 16) + "Fiche complète (module Locaux)", "#")}</div>', 'Fiche du local')
p_locaux = page('Étage CHJ/A/N00, locaux', chrome(fil(('PO1', 'P2_Main.dc.html'), FIL_CHJ, ('A/N00', None))) + '\n'
                + bande('Locaux : lus dans HEL-ISE le 12/12/2026', 'degrés RF tels que saisis, sens à confirmer', icone='liste')
                + h1('Étage CHJ/A/N00', '68 locaux existants, dont 3 fiches de test (1 sans ligne d\'étage) · 4 fiches d\'extincteurs', icone='etage')
                + onglets('loc', '', hrefs={'plan': 'P2_PlansCHJ.dc.html'}) + f4 + entl + listel + fiche4)

# ------------------------------------------------------------------ 6. feuille de tournée A4 (fond blanc)
NOIR, GR2, LIGNE = '#111111', '#4A4A4A', '#BDBDBD'
ORDRE_ET = ['N08', 'N07', 'N06', 'N05', 'N04', 'N03', 'N02', 'N01', 'N00', 'S-1', 'S-2', 'S-3']
AT = sorted([r for r in BLA if r['statut'] != 'Ok'], key=lambda r: (ORDRE_ET.index(r['etage']), r['local'], r['code']))
assert len(AT) == 35
PAGE1 = 35
def lt(r):
    k, lab = motif(r)
    ic = {'dis': 'disparu', 'exp': 'expire', 'nok': 'nok'}[k]
    marque = (f'<span style="display: inline-flex; align-items: center; gap: 5px; white-space: nowrap">{ico(ic, NOIR, 13, 1.75)}'
              + ('<b>Disparu</b>' if k == 'dis' else lab) + '</span>')
    hors = ' <span style="color: #4A4A4A">(local « Existe = Non »)</span>' if r['local_existe'] == 'Non' else ''
    return (f'<tr><td style="border-bottom: 1px solid {LIGNE}; padding: 2px 6px; width: 16px"><span style="display: inline-block; width: 11px; height: 11px; border: 1px solid {NOIR}"></span></td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 2px 6px">{r["etage"]}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 2px 6px">{r["local"]:03d} {r["nom_local"]}{hors}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 2px 6px; white-space: nowrap">{r["titre"]}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 2px 6px">{r["type"]}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 2px 6px">{marque}</td></tr>')
th = ''.join(f'<th style="text-align: left; padding: 4px 6px; border-bottom: 2px solid {NOIR}; font-weight: 600">{t}</th>' for t in ['', 'Étage', 'Local', 'Extincteur', 'Type', 'Statut encodé · motif'])
n_dis = sum(r['statut'] == 'Disparu' for r in AT); assert n_dis == 4
tournee = f'''<!doctype html>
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
a{{color:#00544F}}a:hover{{color:#111111}}
</style>
</helmet>
<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 40px 44px; background: #FFFFFF; color: {NOIR}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 12px; position: relative">
<div style="display: flex; justify-content: space-between; font-size: 11px; color: {GR2}"><span>MIHA · Sécurité incendie · lecture seule</span><span>Page 1</span></div>
<div style="display: flex; align-items: center; gap: 10px; margin: 14px 0 2px">{ico("tournee", NOIR, 28, 1.5, NOIR)}<h1 style="margin: 0; font-size: 22px; font-weight: 600">Tournée extincteurs · CHJ, bloc A</h1></div>
<p style="margin: 0; font-size: 13px">{len(AT)} fiches à traiter sur 68 ({n_dis} disparus, {len(AT) - n_dis} Nok) · 12 étages · les 33 Ok ne sont pas imprimés</p>
<p style="margin: 8px 0 0; font-size: 11px; line-height: 16px; color: {GR2}">Fiches créées le 10/06/2026, date de la visite non encodée · lu le 12/12/2026 à 13 h 10 · imprimé le 12/12/2026.<br>
Ordre : étage, du haut vers le bas, puis local, puis extincteur. Statuts encodés dans les fiches, pas des verdicts de conformité.</p>
<table style="margin-top: 16px; width: 100%; border-collapse: collapse; font-size: 12px">
<thead><tr>{th}</tr></thead>
<tbody>{"".join(lt(r) for r in AT[:PAGE1])}</tbody>
</table>
<div style="position: absolute; left: 44px; right: 44px; bottom: 36px; padding-top: 8px; border-top: 1px solid {LIGNE}; font-size: 11px; color: {GR2}; display: flex; align-items: center; gap: 16px">
<span>Étages du bloc A sans fiche : aucun.</span><span style="flex: 1"></span>
<span style="display: inline-flex; align-items: center; gap: 4px">{ico("disparu", GR2, 12, 1.75)}disparu</span>
<span style="display: inline-flex; align-items: center; gap: 4px">{ico("expire", GR2, 12, 1.75)}Nok expiré</span>
<span style="display: inline-flex; align-items: center; gap: 4px">{ico("nok", GR2, 12, 1.75)}Nok, autre motif</span>
<span style="display: inline-flex; align-items: center; gap: 4px"><span style="display: inline-block; width: 9px; height: 9px; border: 1px solid {NOIR}"></span>à cocher sur place</span></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ 7. plans, CHJ (V1) et CHN (V2)
def journal(n):
    return (f'<span style="display: inline-flex; align-items: center; gap: 6px; height: 28px; padding: 0 10px 0 7px; box-sizing: border-box; border: 1px solid {BORD}; background: {FOND}; font-size: 12px; color: {SEC}">'
            f'{ico("fichier", SEC, 16)}{n}</span>')
v1chj = (f'<section aria-label="Dossier Évacuation de CHJ" style="position: absolute; left: 72px; top: 182px; width: 990px; height: 268px; box-sizing: border-box; padding: 28px 28px 28px 148px; border: 1px dashed {TIRET}; background: {HACH}">'
         f'<span style="position: absolute; left: 28px; top: 28px; width: 96px; height: 96px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; background: {FOND}; border: 1px dashed {TIRET}">'
         f'{ico("dossier_vide", SEC, 56, 1.3)}</span>'
         f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">Aucun plan d\'évacuation dans le dossier du site</h2>'
         f'<p style="margin: 10px 0 0; font-size: 13px; line-height: 20px; color: {TXT}">Le dossier « 09 - Evacuation » de CHJ ne contient que des journaux AutoCAD '
         f'(plot.log, debug.log, acad.err), rangés par bloc et par étage. Constaté le 12/12/2026, hors MIHA.</p>'
         f'<div style="margin-top: 12px; display: flex; align-items: center; gap: 8px; font-size: 12px; color: {SEC}">Exemples de noms : {journal("plot.log")}{journal("debug.log")}{journal("acad.err")}</div>'
         f'<p style="margin: 12px 0 0; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {SEC}">{ico("cadenas", SEC, 16, 1.5, SEC)}MIHA ne lit pas ce dossier : il l\'ouvre dans SharePoint.</p>'
         f'<div style="margin-top: 16px">{btn(ico("lien", TXT, 16) + "Ouvrir le dossier Évacuation (SharePoint, nouvel onglet)", "#")}</div></section>')
autres = panneau(1074, 182, 276, 536,
    titre_pan('Dossiers Évacuation connus', 'dossier', 'Dans 00 - Documentation, constaté le 12/12/2026')
    + cle('CHN', '<a href="P2_PlansCHN.dc.html">dossier par bloc et étage</a>', 96, 'dossier') + cle('CHW', 'dossier par zone', 96, 'dossier')
    + cle('Péronnes', 'dossier connu', 96, 'dossier') + cle('Régie', 'dossier connu', 96, 'dossier') + cle('CHJ', gris('dossier sans plan'), 96, 'dossier_vide')
    + cle('Autres', gris('aucun dossier connu'), 96, 'sans_fiche'), 'Dossiers connus')
p_pchj = page('Plans d\'évacuation de CHJ', chrome(fil(('PO1', 'P2_Main.dc.html'), FIL_CHJ, ('Plans d\'évacuation', None))) + '\n'
              + bande('Plans : MIHA ne lit pas ce dossier', 'état constaté le 12/12/2026, hors MIHA', icone='dossier')
              + h1('Plans d\'évacuation · CHJ', 'dossier du site', icone='plan')
              + onglets('plan', '', hrefs={'ext': 'P2_Coupe.dc.html', 'loc': 'P2_Locaux.dc.html'}) + v1chj + autres)

from collections import Counter
CNT = Counter(f['bloc'] for f in CHN); ORD = ['A', 'B', 'S', 'D', 'C', 'E']
assert [CNT[b] for b in ORD] == [30, 12, 9, 8, 7, 2]
A30 = sorted([f for f in CHN if f['bloc'] == 'A'], key=lambda f: f['nom'])
dossiers = (f'<nav aria-label="Dossiers" style="position: absolute; left: 72px; top: 182px; width: 220px; height: 536px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 10px 0">'
            + ''.join(f'<a href="#" style="display: flex; align-items: center; gap: 10px; height: 36px; padding: 0 14px; color: {TXT}; text-decoration: none; font-size: 13px; '
                      f'{"background: " + SEL_F + "; box-shadow: inset 3px 0 0 " + ACC if b == "A" else ""}">{ico("dossier", ACC if b == "A" else SEC, 17)}<span style="flex: 1">Bloc {b}</span><span style="color: {SEC}">{CNT[b]}</span></a>' for b in ORD)
            + f'<div style="display: flex; justify-content: space-between; padding: 8px 14px 0; margin-top: 6px; border-top: 1px solid {BORD}; font-size: 13px"><span>Tous</span><b style="font-weight: 600">{len(CHN)} PDF</b></div></nav>')
fich = ''.join(f'<a href="#" aria-label="Ouvrir {f["nom"]} dans SharePoint" style="display: flex; align-items: center; gap: 12px; height: 34px; padding: 0 12px; border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px">'
               f'{ico("pdf_plan", TXT, 18)}<span style="flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{f["nom"]}</span>'
               f'<span style="width: 60px; color: {SEC}; font-size: 12px; text-align: right">{f["ko"]} Ko</span>{ico("lien", ACC, 15)}</a>' for f in A30[:12])
gal = (f'<section aria-label="Plans du bloc A" style="position: absolute; left: 304px; top: 182px; width: 758px; height: 536px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding-top: 12px; overflow: hidden">'
       f'<div style="padding: 0 12px 8px; display: flex; align-items: center; gap: 8px; font-size: 13px">{ico("dossier", TXT, 18)}<b style="font-weight: 600; flex: 1">Bloc A · 30 PDF</b>'
       f'<span style="font-size: 12px; color: {SEC}">noms tels que déposés · déposés le 11/12/2024 · date des plans inconnue</span></div>'
       f'<div style="margin: 0 12px 8px; display: flex; align-items: center; gap: 8px; font-size: 12px; color: {SEC}">{ico('info', SEC, 14)}'
       f'Deux séries de noms pour les mêmes vues (17 « CHN_EVAC_A_… », 13 « Hôpitaux-CHN Nivelles-… ») : doublons possibles.</div>{fich}</section>')
pan5 = panneau(1074, 182, 276, 536,
    titre_pan('Dossier du site', 'dossier')
    + cle('Emplacement', '… › 00 - Documentation › Pôle 1 › CHN › 09 - Evacuation', 112, 'dossier')
    + cle('Fichiers', '68 PDF, lus le 12/12/2026', 112, 'pdf_plan') + cle('Date des plans', gris('inconnue'), 112, 'date')
    + f'<div style="margin-top: 14px">{btn(ico("lien", TXT, 16) + "Ouvrir le dossier", "#")}</div>', 'Dossier du site')
p_pchn = page('Plans d\'évacuation de CHN', chrome(fil(('PO1', 'P2_Main.dc.html'), ('CHN', None), ('Plans d\'évacuation', None))) + '\n'
              + bande('Plans : 68 PDF lus le 12/12/2026', 'fichiers déposés le 11/12/2024 · date des plans inconnue', icone='pdf_plan')
              + h1('Plans d\'évacuation · CHN', 'liste des PDF par bloc', icone='plan')
              + onglets('plan', '', hrefs={}) + dossiers + gal + pan5)

# ------------------------------------------------------------------ 8. modifications de listes proposées (planche de canevas, pas un écran)
PROP = [('P1', 'Helora - Extincteurs', 'Installation, péremption, dernier contrôle en colonnes Date ; ajouter « Date de la visite »', 'Échéances et fraîcheur calculables ; 295 fiches sur 296 sans aucune date'),
        ('P2', 'Helora - Extincteurs', 'Pas de valeur par défaut pour État physique, Benor, Cartouche ; colonne « Code local »', '22 disparus portent « Valide » par défaut ; jointure au local sans calcul'),
        ('P3', 'HEL-Hydrants', 'Étage (BU), code local, type (dévidoir, borne, hydrant), dates en Date, statut en choix', 'Couche hydrants possible ; aujourd\'hui 2 fiches d\'essai, colonnes en texte'),
        ('P4', 'PRISME', 'Types « Plan d\'évacuation » et « Rapport de prévention », avec étage et date du plan', 'Plans par étage et datés, sans lire la bibliothèque Interne'),
        ('P5', 'Flux de nuit', 'Totaux d\'extincteurs par étage ; nombre de fiches « Oui » sans ligne d\'étage', 'Coupe sans relire les extincteurs ; écarts visibles'),
        ('P6', 'HEL-ISE', 'Fiches de test en « Existe = Non » (J.3) ; ligne d\'étage CHJ/PKG/S-2', 'Plus de part de test à nommer ; local du compacteur dans la coupe'),
        ('P7', 'Liste des sites', 'Sens de « Statut Evac » écrit dans la description de la colonne', 'Colonne affichable')]
ICO_P = {'P1': 'extincteur', 'P2': 'extincteur', 'P3': 'hydrant', 'P4': 'pdf_plan', 'P5': 'flux', 'P6': 'local', 'P7': 'site'}
lignes = ''.join(f'<tr><td style="padding: 8px 10px; border-top: 1px solid {BORD}; font-weight: 600">{c}</td>'
                 f'<td style="padding: 8px 10px; border-top: 1px solid {BORD}"><span style="display: inline-flex; align-items: center; gap: 8px; white-space: nowrap">{ico(ICO_P[c], TXT, 18)}{l}</span></td>'
                 f'<td style="padding: 8px 10px; border-top: 1px solid {BORD}">{m}</td><td style="padding: 8px 10px; border-top: 1px solid {BORD}; color: {SEC}">{e}</td></tr>' for c, l, m, e in PROP)
p_listes = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Modifications de listes proposées</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1366px; height: 440px; box-sizing: border-box; padding: 40px 48px; background: {FOND}; color: {TXT}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px">
<h1 style="margin: 0; font-size: 24px; font-weight: 600">Modifications de listes proposées à Anand</h1>
<p style="margin: 6px 0 20px; color: {SEC}">Aucune n'est faite. Elles rendraient le module utile au-delà des données lues le 12/12/2026. Chacune demande son accord (G.6, K.8).</p>
<table style="width: 100%; border-collapse: collapse; background: {PAN}; border: 1px solid {BORD}">
<thead><tr>{"".join(f'<th style="text-align: left; padding: 8px 10px; color: {SEC}; font-weight: 600; font-size: 12px">{t}</th>' for t in ["", "Liste", "Changement proposé", "Ce que cela permet"])}</tr></thead>
<tbody>{lignes}</tbody>
</table>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":440}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ 9. jeu d'icônes (planche de canevas, pas un écran)
def item_ico(k):
    lab, usage, d, a, orig = ICONES[k]
    acc = GRIS if k == 'sans_fiche' else ORA
    app = not orig.startswith('nouvelle')
    etiq = 'appli, accent ajouté' if ' accent' in orig else ('déjà dans l\'appli' if app else 'nouvelle')
    return (f'<div title="{usage}" style="width: 112px; display: flex; flex-direction: column; align-items: center; gap: 6px">'
            f'<span style="width: 56px; height: 56px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; background: {PAN}; border: 1px solid {BORD}">{ico(k, TXT, 32, 1.5, acc)}</span>'
            f'<span style="font-size: 12px; line-height: 15px; text-align: center">{lab}</span>'
            f'<span style="font-size: 11px; line-height: 13px; color: {ORA_T if etiq != "déjà dans l\'appli" else SEC}">{etiq}</span></div>')
rangs = ''.join(f'<div style="display: flex; gap: 16px; padding: 12px 0; border-top: 1px solid {BORD}">'
                f'<div style="width: 170px; flex-shrink: 0; padding-top: 18px; font-size: 13px; font-weight: 600">{g}<div style="margin-top: 4px; font-size: 12px; font-weight: 400; color: {SEC}">{len(ks)} icônes</div></div>'
                f'<div style="display: flex; flex-wrap: wrap; gap: 8px">{"".join(item_ico(k) for k in ks)}</div></div>' for g, ks in GROUPES)
N_ICO, N_NOUV = len(ICONES), len(nouvelles())
regle = lambda t, v: f'<span style="display: inline-flex; gap: 6px"><span style="color: {SEC}">{t}</span>{v}</span>'
p_icones = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Jeu d'icônes, sécurité incendie</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1366px; height: 1140px; box-sizing: border-box; padding: 36px 48px; background: {FOND}; color: {TXT}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px">
<div style="display: flex; align-items: center; gap: 14px">{pastille('extincteur', 44, acc=ORA)}<h1 style="margin: 0; font-size: 24px; font-weight: 600">Jeu d'icônes · sécurité incendie</h1>
<span style="color: {SEC}">{N_ICO} icônes : {N_NOUV} nouvelles ou complétées, {N_ICO - N_NOUV} reprises de l'appli sans changement</span></div>
<div style="margin: 16px 0 14px; display: flex; flex-wrap: wrap; gap: 8px 28px; font-size: 12px">
{regle('Format', 'celui de Ico2C : grille 24, trait 1,5, extrémités rondes, deux tracés (trait et accent), aucun remplissage')}
{regle('Accent', f'<span style="color: {ORA_T}">orange de l\'appli, sur le seul détail qui compte</span> : chemin d\'évacuation, sorties de l\'hydrant, voyants, flamme RF, étage choisi')}
{regle('Statuts', 'une seule couleur, celle de la pastille (disparu sur fond orange, Nok en orange, Ok en turquoise)')}
{regle('Sans donnée', 'gris, dans un contour en tirets, comme les cases sans fiche')}</div>
{rangs}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":1140}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

# ------------------------------------------------------------------ écriture et canevas (deux pages)
FICH = [('P2_Main.dc.html', p_main), ('P2_Coupe.dc.html', p_coupe), ('P2_CoupeNonLue.dc.html', p_nonlu), ('P2_Etage.dc.html', p_etage),
        ('P2_Locaux.dc.html', p_locaux), ('P2_Tournee.dc.html', tournee), ('P2_PlansCHJ.dc.html', p_pchj), ('P2_PlansCHN.dc.html', p_pchn),
        ('P2_Listes.dc.html', p_listes), ('P2_Icones.dc.html', p_icones)]
for n, h in FICH:
    ecrire(n, h)
print('proposition 2 :', len(FICH), 'planches')

W, G = 1366, 80
Y2, Y3 = 768 + 240, 768 + 240 + 1123 + 240
B2 = {'P2_Main.dc.html': (0, 0, W, 768, 'Choix du site (PO1)'), 'P2_Coupe.dc.html': (W + G, 0, W, 768, 'Coupe de CHJ · extincteurs'),
      'P2_CoupeNonLue.dc.html': (2 * (W + G), 0, W, 768, 'Coupe · liste des extincteurs non lue'),
      'P2_Etage.dc.html': (0, Y2, W, 768, 'Étage CHJ/A/S-3 · extincteurs'), 'P2_Locaux.dc.html': (W + G, Y2, W, 768, 'Étage CHJ/A/N00 · locaux'),
      'P2_Tournee.dc.html': (2 * (W + G), Y2, 794, 1123, 'Feuille de tournée A4 · bloc A'),
      'P2_PlansCHJ.dc.html': (0, Y3, W, 768, 'Plans · CHJ (V1)'), 'P2_PlansCHN.dc.html': (W + G, Y3, W, 768, 'Plans · CHN (V2)'),
      'P2_Listes.dc.html': (2 * (W + G), Y3, W, 440, 'Modifications de listes proposées (pour Anand)'),
      'P2_Icones.dc.html': (0, Y3 + 768 + 240, W, 1140, 'Jeu d\'icônes · sécurité incendie')}
cpath = os.path.join(P, 'canvas.json')
c = json.load(open(cpath, encoding='utf-8'))
c['pages'] = [{'id': 'p1', 'name': 'Proposition 1'}, {'id': 'p2', 'name': 'Proposition 2'}]
for k, v in c['boards'].items():
    if not k.startswith('P2_'):
        v['page'] = 'p1'
for k in list(c['boards']):
    if k.startswith('P2_'):
        del c['boards'][k]
for k, (x, y, w, h, t) in B2.items():
    c['boards'][k] = {'x': x, 'y': y, 'w': w, 'h': h, 'title': t, 'is_interactive': k not in ('P2_Tournee.dc.html', 'P2_Listes.dc.html', 'P2_Icones.dc.html'), 'page': 'p2'}
c['order'] = [k for k in c['order'] if not k.startswith('P2_')] + list(B2)
for k, v in c['notes'].items():
    if not k.startswith('p2_'):
        v['page'] = 'p1'
XN = 4338
c['notes'].update({
    'p2_titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · proposition 2 (3 tables ECC challengées, 12/12/2026)', 'kind': 'title1', 'maxW': 4258, 'page': 'p2'},
    'p2_spec1': {'x': XN, 'y': 0, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p2', 'text':
        "Spécification, rangée 1 :\n- Choix du site : un clic sur une tuile ouvre la coupe du site ; la ligne de couverture dit ce qui n'est pas mesuré.\n"
        "- Coupe : chiffre = fiches à traiter (disparus + Nok) ; total au panneau et au nom accessible ; blocs dans l'ordre Sort(Bloc) de l'Env, noms en pied.\n"
        "- Panneau par défaut : deux listes triées par nombre (disparus, Nok expirés), sans pondération ; chaque ligne est un chemin clavier vers l'étage.\n"
        "- Source non lue (ou lue en partie, garde 2 000) : la grille est remplacée par le bandeau, Imprimer désactivé.\n"
        "- Focus : anneau blanc 3 px, distinct de la sélection turquoise.\n- Planche « non lue » : scénario d'exemple (la lecture du 12/12 à 13 h 10 a réussi)."},
    'p2_spec2': {'x': XN - 1446 + 794 + 80, 'y': Y2, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p2', 'text':
        "Spécification, rangée 2 :\n- Étage : un seul écran, galerie et panneau partagés par les onglets (environ 60 contrôles, à compter dans Studio).\n"
        "- Ordre de la liste : disparus, Nok expirés, Nok autre motif, Ok ; puis local, puis extincteur.\n"
        "- Jointure extincteur → local par l'étage (BU) et le numéro du local, jamais par le code (« -3 » au lieu de « S-3 »).\n"
        "- Photos lues à l'ouverture de la fiche (non relevées pour la maquette).\n"
        "- Locaux : 68 lignes, défilement ; fiches de test dans un groupe replié en fin de liste ; colonnes produits dangereux et RX toujours présentes (M.2).\n"
        "- Tournée : écran A4 fond blanc, portée étage ou bloc, un Print() par page ; lignes par page et nombre de pages à mesurer dans Studio (Scr_HistA4 : 9).\n"
        "- Les deux planches d'étage montrent deux étages (A/S-3 pour les extincteurs, A/N00 pour les locaux) : dans l'appli, changer d'onglet garde l'étage."},
    'p2_spec3': {'x': XN, 'y': Y3, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p2', 'text':
        "Spécification, rangée 3 :\n- Plans · CHJ = première version (V1) : bouton qui ouvre le dossier du site (Launch) ; MIHA ne lit rien, aucun nombre affiché.\n"
        "- Plans · CHN = deuxième version (V2) : la liste des PDF par bloc.\n"
        "- Plans V2 : seulement si Anand accepte un flux de lecture (verbe « lu ») ou un index de nuit (verbe « compté », écriture SharePoint).\n"
        "- Modifications de listes : planche pour Anand, jamais un écran de l'appli."},
    'p2_icones': {'x': W + G, 'y': Y3 + 768 + 240, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p2', 'text':
        "Icônes dans l'appli :\n- Les nouvelles sont au format de Icones2C (deux tracés d et a) : une table IconesInc et une fonction IcoInc(cle; trait; accent), "
        "même rendu que Ico2C. Fichier prêt à coller : maquette/inc/icones/IconesInc.fr.pfx (non collé dans Studio).\n"
        "- Les reprises gardent leur source : Emblemes (incendie, locaux), IcoTab (calendrier, fichier, lien, info, alerte, recherche, actualiser, suivant, annuler), "
        "Icones2C (x_imprimer, r_identite, cadenas).\n- Chaque icône est un contrôle Image : dans une galerie, elle ne compte qu'une fois par modèle.\n"
        "- Les SVG un par un sont dans maquette/inc/icones/."},
    'p2_questions': {'x': XN, 'y': Y2 + 800, 'w': 460, 'size': 's', 'fill': 'orange', 'page': 'p2', 'text':
        "Questions pour Anand :\n1. Les 296 fiches d'extincteurs ont-elles été saisies sur place ? Quand, par qui ?\n"
        "2. Plans : V1 seulement, ou V2 (flux de lecture, ou types PRISME) ?\n3. Fiches de test : valider la liste et les passer en « Existe = Non » ?\n"
        "4. Hydrants (dévidoirs ou bornes), centrales (quelle source), sens du degré RF et de « Statut Evac ».\n5. Modifications P1 à P7 : lesquelles ?"},
})
c['launch'] = {'view': 'canvas', 'page': 'p2'}
json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('canvas ok', len(c['boards']), 'planches')
