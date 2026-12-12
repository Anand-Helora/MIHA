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

# ------------------------------------------------------------------ signes (décision Env 8)
def ico(path, coul, t=16, sw=1.6):
    return f'<svg aria-hidden="true" width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="{coul}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
P_DIS = '<circle cx="12" cy="12" r="8"></circle><path d="M6.5 17.5l11-11"></path>'
P_EXP = '<path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"></path>'
P_NOK = '<path d="M6 6l12 12M18 6L6 18"></path>'
P_OK = '<path d="M5 12.5l4.5 4.5L19 7.5"></path>'
P_PDF = '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h4"></path>'
P_EXT = '<path d="M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14"></path>'
P_LIEN = '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"></path>'
P_IMP = '<path d="M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z"></path>'
P_ALERT = '<path d="M12 3 2 20h20zM12 10v4M12 17v.5"></path>'
P_INFO = '<circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path>'
P_OEIL = '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"></path><circle cx="12" cy="12" r="3"></circle>'
P_CHEV = '<path d="M9 6l6 6-6 6"></path>'

def badge(kind, txt):
    if kind == 'dis':
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 1px 7px; background: {ORA}; color: #1A1206; font-weight: 600; font-size: 12px; white-space: nowrap">{ico(P_DIS, "#1A1206", 13, 2)}{txt}</span>'
    if kind in ('exp', 'nok'):
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 0 7px; border: 1px solid {ORA}; color: {ORA_T}; font-size: 12px; white-space: nowrap">{ico(P_EXP if kind == "exp" else P_NOK, ORA, 13, 2)}{txt}</span>'
    if kind == 'ok':
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 0 7px; border: 1px solid {OKB}; color: {TXT}; font-size: 12px; white-space: nowrap">{ico(P_OK, ACC, 13, 2)}{txt}</span>'
    return f'<span style="display: inline-block; padding: 0 7px; border: 1px solid {OKB}; color: {TXT}; font-size: 12px; white-space: nowrap">{txt}</span>'

def gris(txt): return f'<span style="color: {GRIS}">{txt}</span>'

def bande(fait, tech, alerte=False):
    fond, filet, coul = (ALERTE_F, ORA, ORA_T) if alerte else (PAN, BORD, SEC)
    return (f'<div role="note" style="position: absolute; left: 56px; top: 56px; width: 1310px; height: 30px; box-sizing: border-box; padding: 0 16px; '
            f'display: flex; align-items: center; gap: 10px; background: {fond}; border-bottom: 1px solid {filet}; color: {coul}; font-size: 12px; white-space: nowrap; overflow: hidden">'
            + (ico(P_ALERT, ORA, 14, 2) if alerte else '') +
            f'<span style="flex: 1; overflow: hidden; text-overflow: ellipsis"><b style="color: {"#FFFFFF" if alerte else TXT}; font-weight: 600">{fait}</b> · {tech}</span>'
            f'<a href="#" style="color: {SEC}; text-decoration: underline">Sources et définitions</a>'
            f'<span style="display: inline-flex; align-items: center; gap: 6px; color: {TXT}">{ico(P_OEIL, ACC, 14)}Lecture seule : MIHA consulte, n\'écrit rien</span></div>')

def onglets(actif, n_ext, y=130, hrefs=None):
    hrefs = hrefs or {}
    defs = [('ext', f'Extincteurs <span style="color: {SEC}; margin-left: 6px">{n_ext}</span>' if n_ext else 'Extincteurs'),
            ('loc', 'Locaux : RF, produits dangereux, RX'), ('plan', 'Plans d\'évacuation')]
    h = f'<nav aria-label="Couches" style="position: absolute; left: 72px; top: {y}px; display: flex; align-items: center; width: 1278px; border-bottom: 1px solid {BORD}">'
    for k, t in defs:
        href = hrefs.get(k, '#')
        if k == actif:
            h += (f'<a href="{href}" aria-current="page" style="position: relative; display: inline-flex; align-items: center; height: 36px; padding: 0 16px; background: {SEL_F}; color: #FFFFFF; text-decoration: none; font-size: 13px">{t}'
                  f'<span style="position: absolute; left: 0; right: 0; bottom: -1px; height: 3px; background: {ACC}"></span></a>')
        else:
            h += f'<a href="{href}" style="display: inline-flex; align-items: center; height: 36px; padding: 0 16px; color: {TXT}; text-decoration: none; font-size: 13px">{t}</a>'
    h += f'<span style="flex: 1"></span><span style="font-size: 12px; color: {GRIS}; padding-right: 4px">Sans donnée réelle : hydrants · centrales incendie</span>'
    return h + '</nav>'

def chip(txt, actif=False, off=False):
    st = 'opacity: .55; ' if off else ''
    return (f'<button type="button" aria-pressed="{"true" if actif else "false"}" style="{st}height: 28px; padding: 0 12px; font-size: 12px; '
            f'border: 1px solid {ACC if actif else TIRET}; background: {SEL_F if actif else "transparent"}; color: {TXT}">{txt}</button>')

def cle(k, v, w=132):
    return (f'<div style="display: flex; gap: 10px; padding: 5px 0; border-top: 1px solid {BORD}; font-size: 12px; line-height: 16px">'
            f'<span style="width: {w}px; flex-shrink: 0; color: {SEC}">{k}</span><span style="min-width: 0">{v}</span></div>')

def h1(txt, sous='', y=96):
    return (f'<div style="position: absolute; left: 72px; top: {y}px; display: flex; align-items: baseline; gap: 14px; width: 1278px">'
            f'<h1 style="margin: 0; font-size: 24px; line-height: 30px; font-weight: 600; white-space: nowrap">{txt}</h1>'
            f'<span style="font-size: 13px; color: {SEC}">{sous}</span></div>')

def panneau(x, y, w, h, corps, label):
    return (f'<aside aria-label="{label}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {PAN}; '
            f'border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">{corps}</aside>')

FIL_CHJ = ('CHJ', 'P2_Coupe.dc.html')
BANDE_EXT = ('Extincteurs : fiches créées le 10/06/2026, date de la visite non encodée', f'293 fiches sur 296 jamais modifiées depuis · {LU_EXT}')

# ------------------------------------------------------------------ 1. choix du site
SANS = gris('aucun dossier connu')
SITES = [('CHJ', 'La Louvière', 4426, True, f'dossier sans plan <span style="color: {SEC}">(constaté hors MIHA)</span>', True),
         ('CHN', 'Nivelles', 1436, False, 'dossier Évacuation connu, non lu par MIHA', False),
         ('CHW', 'Boussu', 719, False, 'dossier Évacuation connu, non lu par MIHA', False),
         ('CHL', 'Lobbes', 1009, False, SANS, False), ('CHT', 'Tubize', 517, False, SANS, False),
         ('CON', 'Mons', 1420, False, SANS, False), ('KEN', 'Mons', 892, False, SANS, False), ('HDN', None, 0, False, SANS, False)]
def tuile(i, t):
    code, ville, loc, ext, plan, rf = t
    x = 72 + (i % 3) * 332; y = 180 + (i // 3) * 184
    sel = code == 'CHJ'
    locs = (f'{loc:,}'.replace(',', ' ') + ' existants' + (f'<span style="color: {SEC}">, dont 2 de test</span>' if sel else '')) if loc else gris('aucun local encodé')
    ex = (f'<span style="display: flex; gap: 5px; flex-wrap: wrap">{badge("dis", f"{DIS} disparus")}{badge("nok", f"{NOK} Nok")}{badge("ok", f"{OK} Ok")}</span>'
          if ext else gris('aucune fiche'))
    rft = f'67<span style="color: {SEC}">, dont 2 de test · 2 étages</span>' if rf else gris('non renseigné')
    st = f'border: 2px solid {ACC}; background: {SEL_F}' if sel else f'border: 1px solid {BORD}; background: {PAN}'
    return (f'<a href="{"P2_Coupe.dc.html" if sel else "#"}" aria-label="Site {code}, ouvrir sa coupe" style="position: absolute; left: {x}px; top: {y}px; width: 320px; height: 176px; '
            f'box-sizing: border-box; padding: 10px 14px; {st}; color: {TXT}; text-decoration: none; display: block">'
            f'<div style="display: flex; align-items: baseline; gap: 8px"><b style="font-size: 17px; font-weight: 600">{code}</b>'
            + (f'<span style="font-size: 13px; color: {SEC}">{ville}</span>' if ville else '') + '</div>'
            f'<div style="margin-top: 6px; display: grid; grid-template-columns: 74px 1fr; row-gap: 5px; column-gap: 8px; font-size: 12px; line-height: 18px; align-items: center">'
            f'<span style="color: {SEC}">Locaux</span><span>{locs}</span>'
            f'<span style="color: {SEC}">Extincteurs</span>{ex}'
            f'<span style="color: {SEC}">Plans</span><span>{plan}</span>'
            f'<span style="color: {SEC}">Locaux RF</span><span>{rft}</span></div></a>')
couv = (f'<div role="note" style="position: absolute; left: 72px; top: 140px; width: 990px; height: 30px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 8px; '
        f'background: {PAN}; border-left: 3px solid {ACC}; font-size: 13px">{ico(P_INFO, ACC, 15)}'
        f'<span>Extincteurs : des fiches à CHJ seulement. <span style="color: {SEC}">Les 7 autres sites n\'ont aucune fiche : leur état est inconnu.</span></span></div>')
direction = panneau(1074, 140, 276, 586, f'<h2 style="margin: 0 0 10px; font-size: 15px; font-weight: 600">Pour la direction</h2>'
    + ''.join(f'<div style="padding: 8px 0; border-top: 1px solid {BORD}; font-size: 13px; line-height: 18px">{t}</div>' for t in [
        f'<b style="font-weight: 600">Extincteurs</b> : fiches à CHJ seulement, créées le 10/06/2026 ; date de la visite non encodée.',
        f'CHJ, {TOT} fiches : <b style="font-weight: 600">{DIS} disparus</b>, <b style="font-weight: 600">{NOK} Nok</b> dont {NE} expirés, {OK} Ok.',
        f'<b style="font-weight: 600">Plans d\'évacuation</b> : dossiers connus à CHN et CHW (et au Pôle 5 : Péronnes, Régie). CHJ : dossier sans plan.',
        f'Hydrants : <b style="font-weight: 600">aucune donnée réelle</b>. Produits dangereux, RX : aucun « Oui » hors fiches de test. Centrales : aucune source.'])
    + f'<p style="position: absolute; left: 16px; right: 16px; bottom: 14px; margin: 0; font-size: 12px; line-height: 16px; color: {SEC}">'
      f'Ok et Nok sont des statuts encodés dans les fiches, pas des verdicts de conformité.</p>', 'Pour la direction')
p_main = page('Sécurité incendie, choix du site', chrome(fil(('Pôle hospitalier (PO1)', None))) + '\n' + bande(*BANDE_EXT)
              + h1('Sécurité incendie · choisir un site', 'Pôle hospitalier (PO1) · 8 sites') + couv
              + ''.join(tuile(i, t) for i, t in enumerate(SITES)) + direction)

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
    g += f'<span style="position: absolute; left: {GX - 4}px; top: {ysol}px; width: {len(BLOCS) * PX + 2}px; height: 1px; background: {TIRET}"></span>'
    yb = GY + len(NIV) * PY + 2
    for i, b in enumerate(BLOCS):
        sans = not any(IDX[(b, n)]['extincteurs'] for n in NIV if (b, n) in IDX)
        g += f'<span style="position: absolute; left: {GX + i * PX}px; top: {yb}px; width: {CW}px; text-align: center; font-size: 11px; line-height: 16px; font-weight: 600; color: {GRIS if sans else TXT}">{b}</span>'
    return g

filtres = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 178px; display: flex; gap: 6px; align-items: center; font-size: 12px; color: {SEC}">'
           + chip('Tout', True) + f'<span style="margin-left: 10px">Fiches</span>' + chip(f'Disparus · {DIS}') + chip(f'Nok expirés · {NE}')
           + chip(f'Nok autre motif · {NA}') + f'<span style="margin-left: 10px">Étages</span>' + chip(f'Sans fiche · {N_SANS} sur {len(ET)}') + '</div>')
def ech(fond, bord, bw, txt, coul, dash='solid'):
    return (f'<span style="width: 30px; height: 18px; box-sizing: border-box; border: {bw}px {dash} {bord}; background: {fond}; color: {coul}; font-size: 11px; font-weight: 600; '
            f'display: inline-flex; align-items: center; justify-content: center">{txt}</span>')
leg = (f'<div style="position: absolute; left: 72px; top: 660px; width: 990px; display: flex; flex-wrap: wrap; column-gap: 18px; row-gap: 6px; font-size: 12px; color: {SEC}; align-items: center">'
       f'<span>Chiffre = fiches à traiter (disparus et Nok)</span>'
       f'<span style="display: flex; align-items: center; gap: 6px">{ech(ORA, ORA, 1, "10", "#1A1206")}au moins un disparu</span>'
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
tri = (f'<h2 style="margin: 0 0 2px; font-size: 15px; font-weight: 600">Étages triés</h2>'
       f'<p style="margin: 0 0 8px; font-size: 12px; color: {SEC}">Par nombre de fiches, sans pondération. Un clic ouvre l\'étage.</p>'
       f'<div style="font-size: 12px; color: {SEC}; margin: 4px 0">Disparus · {len(DIS_L)} étages</div>'
       + ''.join(ligne_tri(href_et(r), f'{r["bloc"]}/{r["etage"]}', r['extincteurs']['disparu'], r['extincteurs']['total'], 'dis') for r in DIS_L[:3])
       + f'<a href="#" style="display: block; padding: 5px 6px; border-top: 1px solid {BORD}; font-size: 12px">et 7 étages avec 1 disparu</a>'
       f'<div style="font-size: 12px; color: {SEC}; margin: 10px 0 4px">Nok expirés · {len(NE_L)} étages</div>'
       + ''.join(ligne_tri(href_et(r), f'{r["bloc"]}/{r["etage"]}', r['extincteurs']['nok_expire'], r['extincteurs']['total'], 'exp') for r in NE_L[:3])
       + f'<a href="#" style="display: block; padding: 5px 6px; border-top: 1px solid {BORD}; font-size: 12px">et 41 autres étages</a>'
       f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; padding-top: 10px; border-top: 1px solid {BORD}">'
       f'<div style="font-size: 12px; line-height: 17px; color: {SEC}; margin-bottom: 8px">Responsables du site : prévention, sécurité et signalisation renseignés.</div>'
       f'<div style="display: flex; flex-direction: column; gap: 8px">{btn("Carte d\'identité du site", "#")}'
       f'<span style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; box-sizing: border-box; border: 1px solid {TIRET}; color: {GRIS}; font-size: 13px">{ico(P_IMP, GRIS)}Tournée : choisir un étage</span></div></div>')
p_coupe = page('Coupe de CHJ, extincteurs', chrome(fil(('PO1', 'P2_Main.dc.html'), ('CHJ', None))) + '\n' + bande(*BANDE_EXT)
               + h1('Coupe de CHJ · extincteurs', f'{ATR} à traiter sur {TOT} fiches · cliquez une case pour ouvrir l\'étage')
               + onglets('ext', '', hrefs={'loc': 'P2_Locaux.dc.html', 'plan': 'P2_PlansCHJ.dc.html'})
               + filtres + grille() + leg + panneau(1074, 178, 276, 540, tri, 'Étages triés'))

# ------------------------------------------------------------------ 3. coupe, source non lue
nonlu = (f'<div role="alert" style="position: absolute; left: 72px; top: 222px; width: 990px; height: 200px; box-sizing: border-box; padding: 20px 24px; background: {ALERTE_F}; border: 1px solid {ORA}; '
         f'display: flex; gap: 16px">{ico(P_ALERT, ORA, 28, 2)}<div>'
         f'<div style="font-size: 17px; font-weight: 600; color: #FFFFFF">Extincteurs non lus : la coupe n\'affiche rien</div>'
         f'<div style="margin-top: 8px; font-size: 13px; line-height: 19px; color: {ORA_T}">La lecture de la liste des extincteurs a échoué.<br>'
         f'Les cases ne sont pas dessinées : une case vide ferait croire à un étage sans fiche.</div>'
         f'<div style="margin-top: 16px">{btn("Réessayer", "#", True)}</div></div></div>')
pan_nl = panneau(1074, 178, 276, 540,
                 f'<h2 style="margin: 0 0 8px; font-size: 15px; font-weight: 600">Étages triés</h2>'
                 f'<p style="margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">Indisponible tant que la liste n\'est pas lue en entier.</p>'
                 f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px"><span style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; '
                 f'box-sizing: border-box; border: 1px solid {TIRET}; color: {GRIS}; font-size: 13px">{ico(P_IMP, GRIS)}Impression désactivée</span></div>', 'Étages triés')
p_nonlu = page('Coupe de CHJ, extincteurs non lus', chrome(fil(('PO1', 'P2_Main.dc.html'), ('CHJ', None))) + '\n'
               + bande('Extincteurs : non lus', 'rien n\'est affiché', alerte=True)
               + h1('Coupe de CHJ · extincteurs', 'liste non lue')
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
def rangee(i, r, sel):
    k, lab = motif(r)
    y = 248 + i * 32
    st = f'background: {SEL_F}; outline: 2px solid {ACC}; outline-offset: -2px' if sel else 'background: transparent'
    typ = r['type'] + (f' <span style="color: {SEC}">{r["souscat"]}</span>' if r['souscat'] != 'Standard' else '')
    return (f'<a href="#" aria-label="{r["titre"]}, {lab}" style="position: absolute; left: 0; top: {y - 248}px; width: 806px; height: 32px; box-sizing: border-box; padding: 0 12px; '
            f'display: flex; align-items: center; gap: 12px; border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px; {st}">'
            f'<span style="width: 190px">{badge(k, lab)}</span><span style="width: 76px; font-weight: 600">{r["code"]}</span>'
            f'<span style="width: 190px">{r["local"]:03d} <span style="color: {SEC}">{r["nom_local"]}</span></span><span style="width: 130px">{typ}</span>'
            f'<span style="color: {SEC}; font-size: 12px; white-space: nowrap">créée le 10/06/2026</span></a>')
ent = (f'<div style="position: absolute; left: 72px; top: 224px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; gap: 12px; font-size: 12px; color: {SEC}">'
       f'<span style="width: 190px">Statut encodé · motif</span><span style="width: 76px">Extincteur</span><span style="width: 190px">Local</span><span style="width: 130px">Type</span><span>Fiche</span></div>')
liste = (f'<div role="list" aria-label="Extincteurs de l\'étage" style="position: absolute; left: 72px; top: 248px; width: 820px; height: 448px; overflow: hidden; border-bottom: 1px solid {BORD}">'
         + ''.join(rangee(i, r, r['code'] == 'EXTIN03') for i, r in enumerate(S3))
         + f'<span style="position: absolute; right: 2px; top: 4px; width: 4px; height: 300px; background: {TIRET}"></span></div>')
f3 = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 182px; display: flex; gap: 6px">'
      + chip('Tous · 19', True) + chip('Disparus · 2') + chip('Nok · 13') + chip('Ok · 4') + '</div>')
sel = next(r for r in S3 if r['code'] == 'EXTIN03')
def cadre(x, titre):
    return (f'<div style="position: absolute; left: {x}px; top: 96px; width: 205px; height: 104px; box-sizing: border-box; border: 1px solid {BORD}; background: {FOND}; '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; color: {GRIS}; font-size: 12px">{ico(P_EXT, GRIS, 20)}<span>{titre}</span>'
            f'<span style="font-size: 11px">lue à l\'ouverture de la fiche</span></div>')
fiche = panneau(904, 182, 446, 536,
    f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">{sel["code"]}</h2>'
    f'<p style="margin: 2px 0 8px; font-size: 12px; color: {SEC}">{sel["titre"]} · fiche créée le 10/06/2026, jamais modifiée</p>'
    f'<div>{badge("dis", "Disparu")}</div>' + cadre(16, 'Photo') + cadre(225, 'Photo Benor') +
    f'<div style="position: absolute; left: 16px; right: 16px; top: 214px">'
    + cle('Local', f'<a href="#">{sel["local"]:03d} · {sel["nom_local"]}</a>')
    + cle('Type', f'{sel["type"]} · {sel["souscat"]}')
    + cle('État physique, expiré', gris('— (sans objet : appareil disparu)'))
    + cle('Benor · cartouche', f'{sel["benor"]} · {sel["cartouche"]}')
    + cle('Installation', gris('non renseignée')) + cle('Péremption', gris('non renseignée'))
    + cle('Dernier contrôle', gris('non renseigné')) + cle('Commentaire', gris('non renseigné'))
    + f'</div><div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; gap: 8px; flex-wrap: wrap">'
      f'{btn(ico(P_IMP, "#06292D") + "Tournée : étage ou bloc A", "P2_Tournee.dc.html", True)}{btn(ico(P_LIEN, TXT) + "Consulter dans SharePoint (hors MIHA)", "#")}</div>', 'Fiche de l\'extincteur')
p_etage = page('Étage CHJ/A/S-3, extincteurs', chrome(fil(('PO1', 'P2_Main.dc.html'), FIL_CHJ, ('A/S-3', None))) + '\n' + bande(*BANDE_EXT)
               + h1('Étage CHJ/A/S-3', '33 locaux existants · 19 fiches d\'extincteurs, dont 15 à traiter')
               + onglets('ext', '', hrefs={'plan': 'P2_PlansCHJ.dc.html'}) + f3 + ent + liste + fiche)

# ------------------------------------------------------------------ 5. étage A/N00, locaux
LOCX = [('003', 'asc', '90', ''), ('004', 'sas ascenseur', '120', '2 Nok'), ('005', 'logette', '', ''), ('006', 'ascenceur', '', ''),
        ('007', 'ascenceur', '', ''), ('008', 'ascenceur', '', ''), ('009', 'gaine technique', '', ''), ('010', 'palier escalier', '', ''),
        ('011', 'escalier', '', ''), ('012', 'gaine technique', '', ''), ('013', 'couloir', '', '1 Nok'), ('014', 'gaine technique', '', '')]
def rl(i, l):
    num, nom, rf, ex = l
    sel = num == '004'
    st = f'background: {SEL_F}; outline: 2px solid {ACC}; outline-offset: -2px' if sel else 'background: transparent'
    return (f'<a href="#" aria-label="Local {num} {nom}" style="position: absolute; left: 0; top: {i * 32}px; width: 806px; height: 32px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; '
            f'border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px; {st}">'
            f'<span style="width: 50px; font-weight: 600">{num}</span><span style="width: 200px">{nom}</span><span style="width: 110px">{"RF " + rf if rf else gris("non renseigné")}</span>'
            f'<span style="width: 140px">{gris("non renseigné")}</span><span style="width: 110px">{gris("non renseigné")}</span><span>{badge("nok", ex) if ex else gris("—")}</span></a>')
entl = (f'<div style="position: absolute; left: 72px; top: 224px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; gap: 12px; font-size: 12px; color: {SEC}">'
        f'<span style="width: 50px">Local</span><span style="width: 200px">Nom, tel qu\'encodé</span><span style="width: 110px">Degré RF</span><span style="width: 140px">Produits dangereux</span>'
        f'<span style="width: 110px">RX</span><span>Extincteurs</span></div>')
listel = (f'<div role="list" aria-label="Locaux de l\'étage" style="position: absolute; left: 72px; top: 248px; width: 820px; height: 384px; overflow: hidden">'
          + ''.join(rl(i, l) for i, l in enumerate(LOCX))
          + f'<span style="position: absolute; right: 2px; top: 4px; width: 4px; height: 70px; background: {TIRET}"></span></div>'
          f'<a href="#" style="position: absolute; left: 72px; top: 636px; width: 820px; height: 32px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 8px; '
          f'border-top: 1px solid {BORD}; border-bottom: 1px solid {BORD}; color: {SEC}; text-decoration: none; font-size: 12px">{ico(P_CHEV, SEC, 14)}'
          f'Fiches de test · 3 : A/N00/001, 002 et 001.1 (comptées, valeurs non montrées)</a>')
f4 = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 182px; display: flex; gap: 6px; align-items: center">'
      + chip('Tous · 68', True) + chip('Avec un degré RF · 37') + chip('Avec un extincteur · 3')
      + f'<span style="margin-left: 10px; font-size: 12px; color: {GRIS}">Produits dangereux et RX : aucun « Oui » hors fiches de test</span></div>')
fiche4 = panneau(904, 182, 446, 536,
    f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">004 · sas ascenseur</h2>'
    f'<p style="margin: 2px 0 12px; font-size: 12px; color: {SEC}">CHJ/A/N00/004 · Couloir · 41,2 m² · fiche modifiée le 12/05/2026</p>'
    + cle('Degré RF', f'120 <span style="color: {SEC}">· sens à confirmer (paroi, porte ou compartiment)</span>')
    + cle('Produits dangereux', gris('non renseigné')) + cle('RX', gris('non renseigné'))
    + f'<h3 style="margin: 16px 0 6px; font-size: 13px; font-weight: 600">Extincteurs du local · 2 fiches</h3>'
    + cle('EXTIN01', badge('nok', 'Nok · Benor et cartouche inconnus'), 80) + cle('EXTIN02', badge('nok', 'Nok · Benor illisible'), 80)
    + f'<h3 style="margin: 16px 0 6px; font-size: 13px; font-weight: 600">Plan d\'évacuation</h3>'
    + f'<div style="font-size: 12px; color: {GRIS}">dossier de CHJ sans plan (constaté le 12/12/2026 hors MIHA)</div>'
    + f'<div style="position: absolute; left: 16px; bottom: 16px">{btn("Fiche complète (module Locaux)", "#")}</div>', 'Fiche du local')
p_locaux = page('Étage CHJ/A/N00, locaux', chrome(fil(('PO1', 'P2_Main.dc.html'), FIL_CHJ, ('A/N00', None))) + '\n'
                + bande('Locaux : lus dans HEL-ISE le 12/12/2026', 'degrés RF tels que saisis, sens à confirmer')
                + h1('Étage CHJ/A/N00', '68 locaux existants, dont 3 fiches de test (1 sans ligne d\'étage) · 4 fiches d\'extincteurs')
                + onglets('loc', '', hrefs={'plan': 'P2_PlansCHJ.dc.html'}) + f4 + entl + listel + fiche4)

# ------------------------------------------------------------------ 6. feuille de tournée A4 (fond blanc)
NOIR, GR2, LIGNE = '#111111', '#4A4A4A', '#BDBDBD'
ORDRE_ET = ['N08', 'N07', 'N06', 'N05', 'N04', 'N03', 'N02', 'N01', 'N00', 'S-1', 'S-2', 'S-3']
AT = sorted([r for r in BLA if r['statut'] != 'Ok'], key=lambda r: (ORDRE_ET.index(r['etage']), r['local'], r['code']))
assert len(AT) == 35
PAGE1 = 35
def lt(r):
    k, lab = motif(r)
    marque = '<b>Disparu</b>' if k == 'dis' else lab
    hors = ' <span style="color: #4A4A4A">(local « Existe = Non »)</span>' if r['local_existe'] == 'Non' else ''
    return (f'<tr><td style="border-bottom: 1px solid {LIGNE}; padding: 3px 6px; width: 16px"><span style="display: inline-block; width: 11px; height: 11px; border: 1px solid {NOIR}"></span></td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 3px 6px">{r["etage"]}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 3px 6px">{r["local"]:03d} {r["nom_local"]}{hors}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 3px 6px; white-space: nowrap">{r["titre"]}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 3px 6px">{r["type"]}</td>'
            f'<td style="border-bottom: 1px solid {LIGNE}; padding: 3px 6px">{marque}</td></tr>')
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
<h1 style="margin: 14px 0 2px; font-size: 22px; font-weight: 600">Tournée extincteurs · CHJ, bloc A</h1>
<p style="margin: 0; font-size: 13px">{len(AT)} fiches à traiter sur 68 ({n_dis} disparus, {len(AT) - n_dis} Nok) · 12 étages · les 33 Ok ne sont pas imprimés</p>
<p style="margin: 8px 0 0; font-size: 11px; line-height: 16px; color: {GR2}">Fiches créées le 10/06/2026, date de la visite non encodée · lu le 12/12/2026 à 13 h 10 · imprimé le 12/12/2026.<br>
Ordre : étage, du haut vers le bas, puis local, puis extincteur. Statuts encodés dans les fiches, pas des verdicts de conformité.</p>
<table style="margin-top: 16px; width: 100%; border-collapse: collapse; font-size: 12px">
<thead><tr>{th}</tr></thead>
<tbody>{"".join(lt(r) for r in AT[:PAGE1])}</tbody>
</table>
<p style="position: absolute; left: 44px; right: 44px; bottom: 36px; margin: 0; padding-top: 8px; border-top: 1px solid {LIGNE}; font-size: 11px; color: {GR2}">
Étages du bloc A sans fiche : aucun.</p>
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
v1chj = (f'<section aria-label="Dossier Évacuation de CHJ" style="position: absolute; left: 72px; top: 182px; width: 990px; height: 220px; box-sizing: border-box; padding: 24px; border: 1px dashed {TIRET}; background: {HACH}">'
         f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">Aucun plan d\'évacuation dans le dossier du site</h2>'
         f'<p style="margin: 10px 0 0; font-size: 13px; line-height: 20px; color: {TXT}">Le dossier « 09 - Evacuation » de CHJ ne contient que des journaux AutoCAD '
         f'(plot.log, debug.log, acad.err), rangés par bloc et par étage. Constaté le 12/12/2026, hors MIHA.</p>'
         f'<p style="margin: 10px 0 0; font-size: 13px; color: {SEC}">MIHA ne lit pas ce dossier : il l\'ouvre dans SharePoint.</p>'
         f'<div style="margin-top: 20px">{btn(ico(P_LIEN, TXT) + "Ouvrir le dossier Évacuation (SharePoint, nouvel onglet)", "#")}</div></section>')
autres = panneau(1074, 182, 276, 536,
    f'<h2 style="margin: 0 0 8px; font-size: 15px; font-weight: 600">Dossiers Évacuation connus</h2>'
    f'<p style="margin: 0 0 8px; font-size: 12px; color: {SEC}">Dans 00 - Documentation, constaté le 12/12/2026</p>'
    + cle('CHN', '<a href="P2_PlansCHN.dc.html">dossier par bloc et étage</a>', 80) + cle('CHW', 'dossier par zone', 80)
    + cle('Péronnes', 'dossier connu', 80) + cle('Régie', 'dossier connu', 80) + cle('CHJ', gris('dossier sans plan'), 80)
    + cle('Autres', gris('aucun dossier connu'), 80), 'Dossiers connus')
p_pchj = page('Plans d\'évacuation de CHJ', chrome(fil(('PO1', 'P2_Main.dc.html'), FIL_CHJ, ('Plans d\'évacuation', None))) + '\n'
              + bande('Plans : MIHA ne lit pas ce dossier', 'état constaté le 12/12/2026, hors MIHA')
              + h1('Plans d\'évacuation · CHJ', 'dossier du site')
              + onglets('plan', '', hrefs={'ext': 'P2_Coupe.dc.html', 'loc': 'P2_Locaux.dc.html'}) + v1chj + autres)

from collections import Counter
CNT = Counter(f['bloc'] for f in CHN); ORD = ['A', 'B', 'S', 'D', 'C', 'E']
assert [CNT[b] for b in ORD] == [30, 12, 9, 8, 7, 2]
A30 = sorted([f for f in CHN if f['bloc'] == 'A'], key=lambda f: f['nom'])
dossiers = (f'<nav aria-label="Dossiers" style="position: absolute; left: 72px; top: 182px; width: 220px; height: 536px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 10px 0">'
            + ''.join(f'<a href="#" style="display: flex; justify-content: space-between; height: 34px; align-items: center; padding: 0 14px; color: {TXT}; text-decoration: none; font-size: 13px; '
                      f'{"background: " + SEL_F + "; box-shadow: inset 3px 0 0 " + ACC if b == "A" else ""}"><span>Bloc {b}</span><span style="color: {SEC}">{CNT[b]}</span></a>' for b in ORD)
            + f'<div style="display: flex; justify-content: space-between; padding: 8px 14px 0; margin-top: 6px; border-top: 1px solid {BORD}; font-size: 13px"><span>Tous</span><b style="font-weight: 600">{len(CHN)} PDF</b></div></nav>')
fich = ''.join(f'<a href="#" aria-label="Ouvrir {f["nom"]} dans SharePoint" style="display: flex; align-items: center; gap: 12px; height: 34px; padding: 0 12px; border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px">'
               f'{ico(P_PDF, SEC)}<span style="flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{f["nom"]}</span>'
               f'<span style="width: 60px; color: {SEC}; font-size: 12px; text-align: right">{f["ko"]} Ko</span>{ico(P_LIEN, ACC, 14)}</a>' for f in A30[:12])
gal = (f'<section aria-label="Plans du bloc A" style="position: absolute; left: 304px; top: 182px; width: 758px; height: 536px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding-top: 12px; overflow: hidden">'
       f'<div style="padding: 0 12px 8px; display: flex; justify-content: space-between; font-size: 13px"><b style="font-weight: 600">Bloc A · 30 PDF</b>'
       f'<span style="font-size: 12px; color: {SEC}">noms tels que déposés · déposés le 11/12/2024 · date des plans inconnue</span></div>'
       f'<div style="margin: 0 12px 8px; display: flex; align-items: center; gap: 8px; font-size: 12px; color: {SEC}">{ico(P_INFO, SEC, 14)}'
       f'Deux séries de noms pour les mêmes vues (17 « CHN_EVAC_A_… », 13 « Hôpitaux-CHN Nivelles-… ») : doublons possibles.</div>{fich}</section>')
pan5 = panneau(1074, 182, 276, 536,
    f'<h2 style="margin: 0 0 8px; font-size: 15px; font-weight: 600">Dossier du site</h2>'
    + cle('Emplacement', '… › 00 - Documentation › Pôle 1 › CHN › 09 - Evacuation', 90)
    + cle('Fichiers', '68 PDF, lus le 12/12/2026', 90) + cle('Date des plans', gris('inconnue'), 90)
    + f'<div style="margin-top: 14px">{btn(ico(P_LIEN, TXT) + "Ouvrir le dossier", "#")}</div>', 'Dossier du site')
p_pchn = page('Plans d\'évacuation de CHN', chrome(fil(('PO1', 'P2_Main.dc.html'), ('CHN', None), ('Plans d\'évacuation', None))) + '\n'
              + bande('Plans : 68 PDF lus le 12/12/2026', 'fichiers déposés le 11/12/2024 · date des plans inconnue')
              + h1('Plans d\'évacuation · CHN', 'liste des PDF par bloc')
              + onglets('plan', '', hrefs={}) + dossiers + gal + pan5)

# ------------------------------------------------------------------ 8. modifications de listes proposées (planche de canevas, pas un écran)
PROP = [('P1', 'Helora - Extincteurs', 'Installation, péremption, dernier contrôle en colonnes Date ; ajouter « Date de la visite »', 'Échéances et fraîcheur calculables ; 295 fiches sur 296 sans aucune date'),
        ('P2', 'Helora - Extincteurs', 'Pas de valeur par défaut pour État physique, Benor, Cartouche ; colonne « Code local »', '22 disparus portent « Valide » par défaut ; jointure au local sans calcul'),
        ('P3', 'HEL-Hydrants', 'Étage (BU), code local, type (dévidoir, borne, hydrant), dates en Date, statut en choix', 'Couche hydrants possible ; aujourd\'hui 2 fiches d\'essai, colonnes en texte'),
        ('P4', 'PRISME', 'Types « Plan d\'évacuation » et « Rapport de prévention », avec étage et date du plan', 'Plans par étage et datés, sans lire la bibliothèque Interne'),
        ('P5', 'Flux de nuit', 'Totaux d\'extincteurs par étage ; nombre de fiches « Oui » sans ligne d\'étage', 'Coupe sans relire les extincteurs ; écarts visibles'),
        ('P6', 'HEL-ISE', 'Fiches de test en « Existe = Non » (J.3) ; ligne d\'étage CHJ/PKG/S-2', 'Plus de part de test à nommer ; local du compacteur dans la coupe'),
        ('P7', 'Liste des sites', 'Sens de « Statut Evac » écrit dans la description de la colonne', 'Colonne affichable')]
lignes = ''.join(f'<tr><td style="padding: 8px 10px; border-top: 1px solid {BORD}; font-weight: 600">{c}</td><td style="padding: 8px 10px; border-top: 1px solid {BORD}">{l}</td>'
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

# ------------------------------------------------------------------ écriture et canevas (deux pages)
FICH = [('P2_Main.dc.html', p_main), ('P2_Coupe.dc.html', p_coupe), ('P2_CoupeNonLue.dc.html', p_nonlu), ('P2_Etage.dc.html', p_etage),
        ('P2_Locaux.dc.html', p_locaux), ('P2_Tournee.dc.html', tournee), ('P2_PlansCHJ.dc.html', p_pchj), ('P2_PlansCHN.dc.html', p_pchn),
        ('P2_Listes.dc.html', p_listes)]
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
      'P2_Listes.dc.html': (2 * (W + G), Y3, W, 440, 'Modifications de listes proposées (pour Anand)')}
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
    c['boards'][k] = {'x': x, 'y': y, 'w': w, 'h': h, 'title': t, 'is_interactive': k not in ('P2_Tournee.dc.html', 'P2_Listes.dc.html'), 'page': 'p2'}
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
    'p2_questions': {'x': XN, 'y': Y2 + 800, 'w': 460, 'size': 's', 'fill': 'orange', 'page': 'p2', 'text':
        "Questions pour Anand :\n1. Les 296 fiches d'extincteurs ont-elles été saisies sur place ? Quand, par qui ?\n"
        "2. Plans : V1 seulement, ou V2 (flux de lecture, ou types PRISME) ?\n3. Fiches de test : valider la liste et les passer en « Existe = Non » ?\n"
        "4. Hydrants (dévidoirs ou bornes), centrales (quelle source), sens du degré RF et de « Statut Evac ».\n5. Modifications P1 à P7 : lesquelles ?"},
})
c['launch'] = {'view': 'canvas', 'page': 'p2'}
json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('canvas ok', len(c['boards']), 'planches')
