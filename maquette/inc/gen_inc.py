# Maquette du module Sécurité incendie de MIHA (table ronde INC TR1, 12/12/2026). Lecture seule.
# Données : rounds/INC/DONNEES.md, rounds/INC/DONNEES_MAQUETTE.md, rounds/INC/maquette/*.json (relevés du 12/12/2026).
# Décisions de maquette : rounds/INC/TR1/DECISIONS_TR1.md.
import json, os, datetime
from base import *

ORA_T = '#F1D3B0'           # texte sur fond sombre, à côté d'un signe orange
TIRET = '#5E7C7F'           # tirets « non relevé » (>= 3:1, TR1 équipe C)
SEL_F = '#12393B'
OKB = '#4A6366'

# ------------------------------------------------------------------ données
ET = [r for r in DATA['etages'] if r['bloc'] not in ('NA', 'TOUS')]
assert len(ET) == 117
EX = [r for r in ET if r['extincteurs']]
def s(k): return sum(r['extincteurs'][k] for r in EX)
TOT, OK, NE, NA, DIS = s('total'), s('ok'), s('nok_expire'), s('nok_autre'), s('disparu')
assert (TOT, OK, NE, NA, DIS) == (296, 124, 121, 29, 22)
NOK = NE + NA; assert NOK == 150
N_REL = len(EX); N_SANS = len(ET) - N_REL; assert (N_REL, N_SANS) == (63, 54)
ET_DIS = sum(1 for r in EX if r['extincteurs']['disparu']); ET_NE = sum(1 for r in EX if r['extincteurs']['nok_expire'])
ET_NA = sum(1 for r in EX if r['extincteurs']['nok_autre']); ET_OKS = sum(1 for r in EX if r['extincteurs']['ok'] == r['extincteurs']['total'])
assert (ET_DIS, ET_NE, ET_NA, ET_OKS) == (10, 44, 23, 12)
BLOCS = ['A', 'AdG', 'Add', 'B', 'C', 'CH', 'CR', 'CU', 'D', 'E', 'EBT', 'EC', 'EG', 'F', 'G', 'H', 'M', 'N', 'P', 'S', 'T', 'V', 'ZL']
assert sorted(BLOCS) == sorted({r['bloc'] for r in ET})
NIV = ['N08', 'N07', 'N06', 'N05', 'N04', 'N03', 'N02b', 'N02', 'N01b', 'N01', 'N00', 'S-1', 'S-2', 'S-3']
BL_NR = [b for b in BLOCS if not any(r['extincteurs'] for r in ET if r['bloc'] == b)]; assert len(BL_NR) == 12
IDX = {(r['bloc'], r['etage']): r for r in ET}
RF_BRUT = sum(r['rf'] for r in ET); assert RF_BRUT == 67
RF_REEL = RF_BRUT - 2  # 001 et 002 de A/N00 sont des fiches de test (001.1 n'a pas de BU, déjà hors totaux)
LOC = sum(r['locaux'] for r in ET); assert LOC == 4426
CHN = json.load(open(os.path.join(D, '..', '..', 'rounds', 'INC', 'maquette', 'chn_plans.json'), encoding='utf-8'))['fichiers']
assert len(CHN) == 68

# ------------------------------------------------------------------ signes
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

def badge(kind, txt):
    if kind == 'dis':
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 1px 7px; background: {ORA}; color: #1A1206; font-weight: 600; font-size: 12px; white-space: nowrap">{ico(P_DIS, "#1A1206", 13, 2)}{txt}</span>'
    if kind in ('exp', 'nok'):
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 0 7px; border: 1px solid {ORA}; color: {ORA_T}; font-size: 12px; white-space: nowrap">{ico(P_EXP if kind == "exp" else P_NOK, ORA, 13, 2)}{txt}</span>'
    if kind == 'ok':
        return f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 0 7px; border: 1px solid {OKB}; color: {TXT}; font-size: 12px; white-space: nowrap">{ico(P_OK, ACC, 13, 2)}{txt}</span>'
    if kind == 'gris':
        return f'<span style="display: inline-block; padding: 0 7px; border: 1px dashed {TIRET}; color: {GRIS}; font-size: 12px; white-space: nowrap">{txt}</span>'
    if kind == 'essai':
        return f'<span style="display: inline-block; padding: 0 7px; border: 1px dotted {GRIS}; color: {GRIS}; font-size: 12px; white-space: nowrap">{txt}</span>'
    return f'<span style="display: inline-block; padding: 0 7px; border: 1px solid {OKB}; color: {TXT}; font-size: 12px; white-space: nowrap">{txt}</span>'

def nr(txt='non renseigné'):
    return f'<span style="color: {GRIS}">{txt}</span>'

def bande(txt, essai=False):
    fond, filet, coul = ('#2A2216', ORA, ORA_T) if essai else (PAN, BORD, SEC)
    return (f'<div role="note" style="position: absolute; left: 56px; top: 56px; width: 1310px; height: 30px; box-sizing: border-box; padding: 0 16px; '
            f'display: flex; align-items: center; gap: 10px; background: {fond}; border-bottom: 1px solid {filet}; color: {coul}; font-size: 12px; white-space: nowrap; overflow: hidden">'
            f'<span style="flex: 1; overflow: hidden; text-overflow: ellipsis">{txt}</span>'
            f'<span style="display: inline-flex; align-items: center; gap: 6px; color: {TXT}">{ico("<path d=\'M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z\'></path><circle cx=\'12\' cy=\'12\' r=\'3\'></circle>", ACC, 14)}'
            f'Lecture seule : MIHA consulte, n\'écrit rien</span></div>')

def onglets(actif, chiffres, y=98):
    defs = [('ext', f'Extincteurs <b style="font-weight: 600; margin-left: 6px">{chiffres.get("ext", "")}</b>', 'Coupe.dc.html'),
            ('loc', f'Locaux : RF, produits dangereux, RX <b style="font-weight: 600; margin-left: 6px">{chiffres.get("loc", "")}</b>', 'Locaux.dc.html'),
            ('plan', 'Plans d\'évacuation', 'Plans.dc.html')]
    h = f'<nav aria-label="Couches" style="position: absolute; left: 72px; top: {y}px; display: flex; align-items: center; gap: 0; border-bottom: 1px solid {BORD}; width: 1278px">'
    for k, t, href in defs:
        if k == actif:
            h += (f'<a href="{href}" aria-current="page" style="position: relative; display: inline-flex; align-items: center; height: 36px; padding: 0 16px; background: {SEL_F}; color: #FFFFFF; text-decoration: none; font-size: 13px">{t}'
                  f'<span style="position: absolute; left: 0; right: 0; bottom: -1px; height: 3px; background: {ACC}"></span></a>')
        else:
            h += f'<a href="{href}" style="display: inline-flex; align-items: center; height: 36px; padding: 0 16px; color: {TXT}; text-decoration: none; font-size: 13px">{t}</a>'
    h += (f'<span style="flex: 1"></span><span role="note" title="Non cliquable : aucune donnée réelle" style="display: inline-flex; align-items: center; gap: 8px; height: 28px; padding: 0 10px; margin-bottom: 4px; '
          f'border: 1px dashed {TIRET}; color: {GRIS}; font-size: 12px"><b style="color: {SEC}; font-weight: 600">Sans donnée réelle</b>'
          f'hydrants (2 fiches d\'essai) · centrales incendie (aucune liste)</span>')
    return h + '</nav>'

def puce(x, y, w, h, contenu, bord=BORD, fond='transparent', extra=''):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; border: 1px solid {bord}; background: {fond}; {extra}">{contenu}</div>'

def ligne_cle(k, v):
    return (f'<div style="display: flex; gap: 10px; padding: 5px 0; border-top: 1px solid {BORD}; font-size: 12px; line-height: 16px">'
            f'<span style="width: 132px; flex-shrink: 0; color: {SEC}">{k}</span><span style="min-width: 0">{v}</span></div>')

def chip(txt, actif=False):
    return (f'<button type="button" aria-pressed="{"true" if actif else "false"}" style="height: 28px; padding: 0 12px; font-size: 12px; '
            f'border: 1px solid {ACC if actif else "#35504F"}; background: {SEL_F if actif else "transparent"}; color: {TXT}">{txt}</button>')

FRAICH_EXT = (f'<b style="color: {TXT}; font-weight: 600">Extincteurs : état au relevé de juin 2026</b> · 294 fiches sur 296 non modifiées depuis · '
              f'aucune date de contrôle réelle encodée · lu le 12/12/2026 à 12 h 30')
FRAICH_LOC = (f'<b style="color: {TXT}; font-weight: 600">Locaux : degrés RF tels que saisis</b> (date dans la fiche de chaque local) · '
              f'comptés le 12/12/2026 à 00 h · fiches de test exclues · sens du degré à confirmer')

# ------------------------------------------------------------------ 1. choix du site (PO1)
SANS_PLAN = ('aucun plan dans la Documentation', 'gris', '')
SITES = [  # code, ville (Liste des sites), locaux existants (totaux BU), extincteurs, plans, RF
    ('CHJ', 'La Louvière', LOC - 2, 'rel', ('dossier sans plan (journaux AutoCAD)', 'gris', ''), RF_REEL),
    ('CHN', 'Nivelles', 1436, None, ('68 PDF le 12/12/2026', 'ok', ''), None),
    ('CHW', 'Boussu', 719, None, ('37 PDF le 12/12/2026', 'ok', ''), None),
    ('CHL', 'Lobbes', 1009, None, SANS_PLAN, None),
    ('CHT', 'Tubize', 517, None, SANS_PLAN, None),
    ('CON', 'Mons', 1420, None, SANS_PLAN, None),
    ('KEN', 'Mons', 892, None, SANS_PLAN, None),
    ('HDN', None, 0, None, SANS_PLAN, None),
]

def tuile_site(i, s_):
    code, ville, loc, ext, plan, rf = s_
    x = 72 + (i % 3) * 332; y = 150 + (i // 3) * 156
    sel = code == 'CHJ'
    titre = f'<b style="font-size: 17px; font-weight: 600">{code}</b>' + (f'<span style="font-size: 13px; color: {SEC}">{ville}</span>' if ville else '')
    loc_t = (f'{loc:,} locaux existants'.replace(',', ' ') if loc else 'aucun local encodé') + (' *' if code == 'CHJ' else '')
    if ext:
        l1 = f'{badge("dis", f"{DIS} disparus")} {badge("nok", f"{NOK} Nok")} {badge("ok", f"{OK} Ok")}'
        l1b = f'<span style="color: {SEC}">au relevé de juin 2026</span>'
    else:
        l1 = badge('gris', 'non relevé'); l1b = ''
    pl = badge(plan[1], plan[0]) if plan[1] != 'ok' else badge('', plan[0])
    rf_t = f'{rf} locaux <span style="color: {SEC}">· sur 2 étages sur 117</span>' if rf else nr()
    corps = (f'<div style="display: flex; align-items: baseline; gap: 8px">{titre}<span style="flex: 1"></span><span style="font-size: 12px; color: {SEC}">{loc_t}</span></div>'
             f'<div style="margin-top: 10px; display: grid; grid-template-columns: 76px 1fr; row-gap: 7px; font-size: 12px; line-height: 18px; align-items: center">'
             f'<span style="color: {SEC}">Extincteurs</span><span style="display: flex; gap: 5px; align-items: center; flex-wrap: wrap">{l1} {l1b}</span>'
             f'<span style="color: {SEC}">Plans</span><span>{pl}</span>'
             f'<span style="color: {SEC}">Locaux RF</span><span>{rf_t}</span></div>')
    st = f'border: 2px solid {ACC}; background: {SEL_F}' if sel else f'border: 1px solid {BORD}; background: {PAN}'
    tag = 'a href="Coupe.dc.html"' if sel else 'div'
    fin = 'a' if sel else 'div'
    return (f'<{tag} aria-label="Site {code}" style="position: absolute; left: {x}px; top: {y}px; width: 320px; height: 144px; box-sizing: border-box; padding: 12px 14px; {st}; color: {TXT}; text-decoration: none; display: block">{corps}</{fin}>')

tuiles = ''.join(tuile_site(i, s_) for i, s_ in enumerate(SITES))
direction = (f'<aside aria-label="Pour la direction" style="position: absolute; left: 1074px; top: 150px; width: 276px; height: 456px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
             f'<h2 style="margin: 0 0 4px; font-size: 15px; font-weight: 600">En 10 secondes</h2>'
             f'<p style="margin: 0 0 10px; font-size: 12px; color: {SEC}">Pôle hospitalier, lu le 12/12/2026</p>'
             + ''.join(f'<div style="padding: 8px 0; border-top: 1px solid {BORD}; font-size: 13px; line-height: 18px">{t}</div>' for t in [
                 f'<b style="font-weight: 600">Extincteurs</b> : 1 CHU relevé sur 7 (CHJ, juin 2026), 1 site sur 103 actifs.',
                 f'CHJ, {TOT} fiches : <b style="font-weight: 600">{DIS} disparus</b>, <b style="font-weight: 600">{NOK} Nok</b> dont {NE} expirés, {OK} Ok au relevé.',
                 f'<b style="font-weight: 600">Plans d\'évacuation</b> dans la Documentation : CHN, CHW, Péronnes, Régie. <span style="color: {SEC}">CHJ : aucun.</span>',
                 f'Hydrants : <b style="font-weight: 600">aucune donnée réelle</b>. Produits dangereux, RX : aucun « Oui » réel. Centrales : aucune source.'])
             + f'<p style="position: absolute; left: 16px; right: 16px; bottom: 14px; margin: 0; font-size: 12px; line-height: 16px; color: {SEC}">'
               f'« Ok » et « Nok » sont les statuts encodés au relevé : ce ne sont pas des verdicts de conformité.</p></aside>')
tete1 = (f'<h1 style="position: absolute; left: 72px; top: 98px; margin: 0; font-size: 24px; line-height: 30px; font-weight: 600">Sécurité incendie · choisir un site</h1>'
         f'<p style="position: absolute; left: 72px; top: 126px; margin: 0; font-size: 12px; color: {SEC}">Pôle hospitalier (PO1) · 8 sites avec des étages dans Helora - Business Units</p>')
pied1 = (f'<p style="position: absolute; left: 72px; top: 626px; width: 990px; margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">'
         f'Sources : Helora - Extincteurs, Helora - Business Units (totaux du 12/12/2026 à 00 h), bibliothèque Interne (dossiers Évacuation de la Documentation), Liste des sites. '
         f'« Locaux RF » : locaux existants avec un degré de protection incendie. * Fiches de test retirées (A/N00/001 et 002). Un clic sur CHJ ouvre sa coupe.</p>'
         f'<p style="position: absolute; left: 72px; top: 672px; width: 990px; margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">'
         f'Plans cherchés dans les dossiers Évacuation de 00 - Documentation (des plans existent aussi dans des dossiers de projets). Autres pôles : plans trouvés seulement au Pôle 5 (Péronnes 4 PDF, Régie 6 PDF) ; aucun extincteur relevé.</p>')
p_sites = page('Sécurité incendie, choix du site', chrome(fil(('Pôle hospitalier (PO1)', None))) + '\n' + bande(FRAICH_EXT) + tete1 + tuiles + direction + pied1)

# ------------------------------------------------------------------ 2. coupe de CHJ, couche Extincteurs
SEL = ('A', 'S-3')
CW, CH_, PX, PY = 37, 28, 39, 30
GX, GY = 72 + 48, 188 + 20
def case(b, n):
    r = IDX.get((b, n))
    x = GX + BLOCS.index(b) * PX; y = GY + NIV.index(n) * PY
    if not r:
        return ''
    e = r['extincteurs']
    lab = f'CHJ/{b}/{n}'
    if not e:
        nl = r['locaux']; nl_t = 'aucun local encodé' if not nl else ('1 local' if nl == 1 else f'{nl} locaux')
        return (f'<span title="{lab} : aucune fiche d\'extincteur ({nl_t})" style="position: absolute; left: {x}px; top: {y}px; width: {CW}px; height: {CH_}px; box-sizing: border-box; '
                f'border: 1px dashed {TIRET}; background: {HACH}"></span>')
    sel = (b, n) == SEL
    nok = e['nok_expire'] + e['nok_autre']
    at = nok + e['disparu']
    if e['disparu']:
        fond, coul, bord, bw = ORA, '#1A1206', ORA, 1
    elif nok:
        fond, coul, bord, bw = PAN, TXT, ORA, 2
    else:
        fond, coul, bord, bw = PAN, GRIS, OKB, 1
    txt = f'{at}/{e["total"]}' if at else f'Ok/{e["total"]}'
    sel_ring = f'outline: 2px solid {ACC}; outline-offset: 2px; ' if sel else ''
    def q(n, sg, pl): return 'aucun ' + sg if n == 0 else (f'1 {sg}' if n == 1 else f'{n} {pl}')
    aria = (f'{lab}, {q(e["total"], "extincteur relevé", "extincteurs relevés")} : {q(e["disparu"], "disparu", "disparus")}, '
            f'{q(e["nok_expire"], "Nok expiré", "Nok expirés")}, {q(e["nok_autre"], "Nok autre motif", "Nok autre motif")}, {q(e["ok"], "Ok", "Ok")}')
    return (f'<a href="Etage.dc.html" aria-label="{aria}" title="{aria}" style="position: absolute; left: {x}px; top: {y}px; width: {CW}px; height: {CH_}px; box-sizing: border-box; {sel_ring}'
            f'border: {bw}px solid {bord}; background: {fond}; color: {coul}; text-decoration: none; display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 600; letter-spacing: -0.2px">{txt}</a>')

# contrôle des catégories de cases (TR1, décision 2)
_c = [r['extincteurs'] for r in EX]
assert sum(1 for e in _c if e['disparu']) == 10
assert sum(1 for e in _c if not e['disparu'] and e['nok_expire'] + e['nok_autre']) == 41
assert sum(1 for e in _c if e['ok'] == e['total']) == 12

grille = ''
for i, b in enumerate(BLOCS):
    x = GX + i * PX
    gr = b in BL_NR
    grille += f'<span style="position: absolute; left: {x}px; top: {GY - 20}px; width: {CW}px; text-align: center; font-size: 11px; line-height: 16px; font-weight: 600; color: {GRIS if gr else TXT}">{b}</span>'
for j, n in enumerate(NIV):
    grille += f'<span style="position: absolute; left: 72px; top: {GY + j * PY}px; width: 42px; height: {CH_}px; display: flex; align-items: center; font-size: 11px; color: {SEC}">{n}</span>'
grille += ''.join(case(b, n) for b in BLOCS for n in NIV)
# repère du sol (N00 / S-1)
ysol = GY + NIV.index('S-1') * PY - 2
grille += f'<span style="position: absolute; left: {GX - 4}px; top: {ysol}px; width: {len(BLOCS) * PX + 2}px; height: 1px; background: #4A6366"></span>'

filtres = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 146px; display: flex; gap: 6px; align-items: center; font-size: 12px; color: {SEC}">'
           + chip('Tout', True) + f'<span style="margin-left: 10px">Extincteurs</span>' + chip(f'Disparus · {DIS}') + chip(f'Nok expirés · {NE}')
           + chip(f'Nok autre motif · {NA}') + f'<span style="margin-left: 10px">Étages</span>' + chip(f'Sans fiche · {N_SANS} sur {len(ET)}') + '</div>')

r = IDX[SEL]['extincteurs']
aside2 = (f'<aside aria-label="Étage sélectionné" style="position: absolute; left: 1074px; top: 146px; width: 276px; height: 532px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
          f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">CHJ/A/S-3</h2>'
          f'<p style="margin: 4px 0 12px; font-size: 12px; color: {SEC}">{r["disparu"] + r["nok_expire"] + r["nok_autre"]} à traiter sur {r["total"]} extincteurs relevés · {IDX[SEL]["locaux"]} locaux existants</p>'
          + ligne_cle('Disparus', badge('dis', str(r['disparu'])))
          + ligne_cle('Nok expirés', badge('exp', str(r['nok_expire'])))
          + ligne_cle('Nok autre motif', nr('aucun'))
          + ligne_cle('Ok au relevé', badge('ok', str(r['ok'])))
          + ligne_cle('Locaux RF', nr())
          + f'<div style="margin-top: 14px">{btn("Ouvrir l\'étage", "Etage.dc.html", True)}</div>'
          f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; padding-top: 12px; border-top: 1px solid {BORD}">'
          f'<div style="font-size: 12px; line-height: 17px; color: {SEC}; margin-bottom: 10px">Site CHJ : {TOT} fiches d\'extincteurs, {N_REL} étages relevés sur {len(ET)}, '
          f'{len(BL_NR)} blocs sans aucune fiche. Plans d\'évacuation : dossier présent, sans plan (39 journaux AutoCAD).</div>'
          f'<div style="display: flex; flex-direction: column; gap: 8px">{btn("Carte d\'identité du site", "#")}'
          f'{btn(ico(P_IMP, TXT) + "Imprimer la liste à traiter", "#")}</div></div></aside>')

def ech(fond, bord, bw, txt, coul, dash='solid'):
    return (f'<span style="width: 34px; height: 18px; box-sizing: border-box; border: {bw}px {dash} {bord}; background: {fond}; color: {coul}; font-size: 11px; font-weight: 600; '
            f'display: inline-flex; align-items: center; justify-content: center">{txt}</span>')
leg2 = (f'<div style="position: absolute; left: 72px; top: 638px; width: 990px; display: flex; flex-wrap: wrap; column-gap: 20px; row-gap: 6px; font-size: 12px; color: {SEC}">'
        f'<span style="display: flex; align-items: center; gap: 6px">{ech(ORA, ORA, 1, "10/11", "#1A1206")}au moins un disparu ({ET_DIS} étages)</span>'
        f'<span style="display: flex; align-items: center; gap: 6px">{ech(PAN, ORA, 2, "6/6", TXT)}au moins un Nok (41)</span>'
        f'<span style="display: flex; align-items: center; gap: 6px">{ech(PAN, OKB, 1, "Ok/3", GRIS)}que des Ok au relevé ({ET_OKS})</span>'
        f'<span style="display: flex; align-items: center; gap: 6px">{ech(HACH, TIRET, 1, "", GRIS, "dashed")}aucune fiche ({N_SANS})</span>'
        f'<span>chiffre = à traiter (disparus + Nok) / relevés</span></div>'
        f'<p style="position: absolute; left: 72px; top: 692px; width: 990px; margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">'
        f'Non relevé = aucune fiche, pas « aucun extincteur ». Un nombre relevé ne dit pas que l\'étage est complet. Case absente = aucune ligne d\'étage (BU) pour ce niveau ; bloc en gris = aucune fiche. '
        f'« Ok » et « Nok » sont les statuts encodés au relevé, pas des verdicts de conformité ; aucune échéance : aucune date réelle n\'est encodée.</p>')
tete2 = f'<h1 style="position: absolute; left: 0; top: 0; width: 1px; height: 1px; overflow: hidden; margin: 0">Coupe de CHJ, vue incendie</h1>'
p_coupe = page('Coupe de CHJ, vue incendie', chrome(fil(('PO1', 'Main.dc.html'), ('CHJ', None))) + '\n' + bande(FRAICH_EXT)
               + tete2 + onglets('ext', {'ext': TOT, 'loc': RF_REEL}) + filtres + grille + aside2 + leg2)

# ------------------------------------------------------------------ 3. étage CHJ/A/N00, extincteurs
EXT_N00 = [  # code, local, nom du local, type, statut, motif, modifiée
    ('CHJ/A/00/013/EXTIN03', '013', 'couloir', 'CO2', 'exp', 'expiré', '10/06/2026'),
    ('CHJ/A/00/028/EXTIN04', '028', 'couloir', 'CO2', 'exp', 'expiré', '10/06/2026'),
    ('CHJ/A/00/004/EXTIN01', '004', 'sas ascenseur', 'Mousse', 'nok', 'Benor et cartouche inconnus', '09/12/2026'),
    ('CHJ/A/00/004/EXTIN02', '004', 'sas ascenseur', 'Mousse', 'nok', 'Benor illisible', '10/06/2026'),
]
assert len(EXT_N00) == IDX[('A', 'N00')]['extincteurs']['total']
TETE_ETAGE = (f'<h1 style="position: absolute; left: 72px; top: 96px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 600">Étage CHJ/A/N00</h1>'
              f'<p style="position: absolute; left: 290px; top: 102px; margin: 0; font-size: 12px; color: {SEC}">65 locaux existants · 3 fiches de test non comptées · 4 extincteurs relevés</p>')

def rangee(i, e, sel):
    code, loc, nom, typ, k, motif, mod = e
    y = 236 + i * 40
    st = f'background: {SEL_F}; outline: 2px solid {ACC}; outline-offset: -2px' if sel else f'background: transparent'
    lab = 'Nok · ' + motif
    return (f'<a href="#" aria-label="{code}, {lab}" style="position: absolute; left: 72px; top: {y}px; width: 820px; height: 40px; box-sizing: border-box; padding: 0 12px; '
            f'display: flex; align-items: center; gap: 12px; border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px; {st}">'
            f'<span style="width: 250px">{badge(k, lab)}</span><span style="width: 90px; font-weight: 600">{code.split("/")[-1]}</span>'
            f'<span style="width: 190px">{loc} <span style="color: {SEC}">{nom}</span></span><span style="width: 80px">{typ}</span>'
            f'<span style="color: {SEC}; font-size: 12px; white-space: nowrap">fiche modifiée le {mod}</span></a>')

entete_liste = (f'<div style="position: absolute; left: 72px; top: 212px; width: 820px; height: 24px; box-sizing: border-box; padding: 0 12px; display: flex; gap: 12px; font-size: 12px; color: {SEC}">'
                f'<span style="width: 250px">Statut au relevé · motif</span><span style="width: 90px">Extincteur</span><span style="width: 190px">Local</span><span style="width: 80px">Type</span><span>Fiche</span></div>')
liste3 = entete_liste + ''.join(rangee(i, e, e[0].endswith('EXTIN01')) for i, e in enumerate(EXT_N00))
ordre = (f'<p style="position: absolute; left: 72px; top: 400px; width: 820px; margin: 0; font-size: 12px; color: {SEC}">'
         f'Ordre de la liste : disparus, puis Nok expirés, puis Nok pour un autre motif, puis Ok. Aucun disparu ni Ok sur cet étage.</p>')
sans_donnee = (f'<div style="position: absolute; left: 72px; top: 440px; width: 820px; box-sizing: border-box; padding: 12px 14px; border: 1px dashed {TIRET}; background: {HACH}; color: {GRIS}; font-size: 12px; line-height: 18px">'
               f'<b style="color: {TXT}; font-weight: 600; font-size: 13px">Plans, hydrants, centrales</b><br>'
               f'Plans d\'évacuation : dossier Évacuation de CHJ présent, sans plan (39 fichiers, tous des journaux AutoCAD ; lu le 12/12/2026).<br>'
               f'Hydrants : aucune fiche réelle d\'hydrant ni de dévidoir. Centrales incendie : aucune liste.</div>')
filtres3 = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 178px; display: flex; gap: 6px">'
            + chip('Tous · 4', True) + chip('Disparus · aucun') + chip('Nok · 4') + chip('Ok · aucun') + '</div>')

def cadre_photo(x, y, titre):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: 205px; height: 120px; box-sizing: border-box; border: 1px dashed {TIRET}; background: {HACH}; '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; color: {GRIS}; font-size: 12px; text-align: center">'
            f'{ico(P_EXT, GRIS, 22)}<span>{titre}</span><span style="font-size: 11px">non relevée pour la maquette ;<br>lue à l\'ouverture de la fiche</span></div>')

fiche3 = (f'<aside aria-label="Fiche de l\'extincteur" style="position: absolute; left: 904px; top: 178px; width: 446px; height: 540px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
          f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">EXTIN01</h2>'
          f'<p style="margin: 2px 0 8px; font-size: 12px; color: {SEC}">CHJ/A/00/004/EXTIN01 · fiche modifiée le 09/12/2026 · relevé de juin 2026</p>'
          f'<div style="margin-bottom: 8px">{badge("nok", "Nok · Benor et cartouche inconnus")}</div>'
          + cadre_photo(16, 102, 'Photo') + cadre_photo(225, 102, 'Photo Benor') +
          f'<div style="position: absolute; left: 16px; right: 16px; top: 230px">'
          + ligne_cle('Local', f'<a href="Locaux.dc.html">004 · sas ascenseur</a> <span style="color: {SEC}">· RF 120, sens à confirmer</span>')
          + ligne_cle('Type', 'Mousse · sous-catégorie Standard')
          + ligne_cle('Expiré ?', f'Non <span style="color: {SEC}">(tel qu\'encodé au relevé)</span>')
          + ligne_cle('État physique', 'Valide')
          + ligne_cle('Benor · cartouche', 'Inconnu · Inconnu')
          + ligne_cle('Installation', nr('non renseignée'))
          + ligne_cle('Péremption', nr('non renseignée'))
          + ligne_cle('Dernier contrôle', nr('non renseigné'))
          + ligne_cle('Commentaire', nr())
          + f'</div><div style="position: absolute; left: 16px; bottom: 16px">{btn(ico(P_LIEN, TXT) + "Ouvrir la fiche dans SharePoint", "#")}</div></aside>')
pied3 = (f'<p style="position: absolute; left: 72px; top: 690px; width: 820px; margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">'
         f'Le lien entre un extincteur et son local passe par l\'étage (BU) et le numéro du local, pas par le code (« 00 » au lieu de « N00 »).</p>'
         f'<div style="position: absolute; left: 72px; top: 722px; display: flex; gap: 10px">{btn("Retour à la coupe", "Coupe.dc.html")}{btn(ico(P_IMP, TXT) + "Imprimer la liste", "#")}</div>')
p_etage = page('Étage CHJ/A/N00, extincteurs', chrome(fil(('PO1', 'Main.dc.html'), ('CHJ', 'Coupe.dc.html'), ('A/N00', None))) + '\n' + bande(FRAICH_EXT)
               + TETE_ETAGE + onglets('ext', {'ext': 4, 'loc': 34}, y=130) + filtres3 + liste3 + ordre + sans_donnee + fiche3 + pied3)

# ------------------------------------------------------------------ 4. étage CHJ/A/N00, locaux (RF, produits dangereux, RX)
LOCAUX = [  # numéro, nom, RF, extincteurs (texte)
    ('003', 'asc', '90', ''), ('004', 'sas ascenseur', '120', '2 Nok'), ('005', 'logette', '', ''), ('006', 'ascenceur', '', ''),
    ('007', 'ascenceur', '', ''), ('008', 'ascenceur', '', ''), ('009', 'gaine technique', '', ''), ('010', 'palier escalier', '', ''),
    ('011', 'escalier', '', ''), ('012', 'gaine technique', '', ''), ('013', 'couloir', '', '1 Nok'),
]
def rangee_loc(i, l):
    num, nom, rf, ex = l
    y = 238 + i * 34
    sel = num == '004'
    st = f'background: {SEL_F}; outline: 2px solid {ACC}; outline-offset: -2px' if sel else 'background: transparent'
    rf_t = f'RF {rf}' if rf else nr()
    ex_t = badge('nok', ex) if ex else f'<span style="color: {GRIS}">—</span>'
    return (f'<a href="#" aria-label="Local {num} {nom}" style="position: absolute; left: 72px; top: {y}px; width: 820px; height: 34px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; '
            f'border-top: 1px solid {BORD}; color: {TXT}; text-decoration: none; font-size: 13px; {st}">'
            f'<span style="width: 60px; font-weight: 600">{num}</span><span style="width: 210px">{nom}</span><span style="width: 120px">{rf_t}</span>'
            f'<span style="width: 140px">{nr()}</span><span style="width: 110px">{nr()}</span><span>{ex_t}</span></a>')
entete_loc = (f'<div style="position: absolute; left: 72px; top: 214px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; gap: 12px; font-size: 12px; color: {SEC}">'
              f'<span style="width: 60px">Local</span><span style="width: 210px">Nom (tel qu\'encodé)</span><span style="width: 120px">Degré RF</span>'
              f'<span style="width: 140px">Produits dangereux</span><span style="width: 110px">RX</span><span>Extincteurs</span></div>')
essais = (f'<div style="position: absolute; left: 72px; top: 614px; width: 820px; height: 30px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 10px; '
          f'border-top: 1px solid {BORD}; color: {GRIS}; font-size: 12px">{ico("<path d=\'M9 6l6 6-6 6\'></path>", GRIS, 14)}'
          f'3 fiches de test exclues des comptes : A/N00/001, 002 et 001.1 (groupe replié, fin de liste)</div>')
liste4 = entete_loc + essais + ''.join(rangee_loc(i, l) for i, l in enumerate(LOCAUX))
filtres4 = (f'<div role="toolbar" aria-label="Filtres des locaux" style="position: absolute; left: 72px; top: 178px; display: flex; gap: 6px">'
            + chip('Tous · 65', True) + chip('Avec un degré RF · 34') + chip('Avec un extincteur · 3')
            + f'<span style="margin-left: 12px; font-size: 12px; color: {GRIS}">Produits dangereux et RX : aucun « Oui » réel dans le groupe</span></div>')
note4 = (f'<div style="position: absolute; left: 72px; top: 650px; width: 820px; font-size: 12px; line-height: 17px; color: {SEC}">'
         f'Produits dangereux et RX : colonnes toujours présentes. Dans le groupe, aucun « Oui » hors fiches de test, et une seule réponse « Non » (CHJ/PKG/S-2/011, à confirmer). Rien n\'est déduit du nom d\'un local. '
         f'Degré RF (30, 60, 90 ou 120) : sens à confirmer (paroi, porte ou compartiment). Liste complète : 65 lignes, défilement.</div>')
fiche4 = (f'<aside aria-label="Fiche du local" style="position: absolute; left: 904px; top: 178px; width: 446px; height: 540px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
          f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">004 · sas ascenseur</h2>'
          f'<p style="margin: 2px 0 12px; font-size: 12px; color: {SEC}">CHJ/A/N00/004 · Couloir · 41,2 m² · fiche modifiée le 12/05/2026</p>'
          + ligne_cle('Degré RF', f'120 <span style="color: {SEC}">· sens à confirmer</span>')
          + ligne_cle('Produits dangereux', nr())
          + ligne_cle('RX', nr())
          + f'<h3 style="margin: 16px 0 6px; font-size: 13px; font-weight: 600">Extincteurs du local · 2</h3>'
          + ligne_cle('EXTIN01', badge('nok', 'Nok · Benor et cartouche inconnus'))
          + ligne_cle('EXTIN02', badge('nok', 'Nok · Benor illisible'))
          + f'<h3 style="margin: 16px 0 6px; font-size: 13px; font-weight: 600">Plan d\'évacuation</h3>'
          + f'<div style="font-size: 12px; color: {GRIS}">dossier Évacuation de CHJ sans plan (journaux AutoCAD)</div>'
          + f'<div style="position: absolute; left: 16px; bottom: 16px; display: flex; gap: 8px">{btn("Fiche complète (module Locaux)", "#")}</div></aside>')
pied4 = f'<div style="position: absolute; left: 72px; top: 722px; display: flex; gap: 10px">{btn("Retour à la coupe", "Coupe.dc.html")}{btn(ico(P_IMP, TXT) + "Imprimer la liste", "#")}</div>'
p_locaux = page('Étage CHJ/A/N00, locaux', chrome(fil(('PO1', 'Main.dc.html'), ('CHJ', 'Coupe.dc.html'), ('A/N00', None))) + '\n' + bande(FRAICH_LOC)
                + TETE_ETAGE + onglets('loc', {'ext': 4, 'loc': 34}, y=130) + filtres4 + liste4 + note4 + fiche4 + pied4)

# ------------------------------------------------------------------ 5. plans d'évacuation de CHN (V1 bouton, V2 liste)
from collections import Counter
CNT = Counter(f['bloc'] for f in CHN)
ORD = ['A', 'B', 'S', 'D', 'C', 'E']
assert [CNT[b] for b in ORD] == [30, 12, 9, 8, 7, 2]
v1 = (f'<section aria-label="Première version" style="position: absolute; left: 72px; top: 146px; width: 990px; height: 112px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 14px 16px">'
      f'<div style="display: flex; align-items: center; gap: 10px"><span style="padding: 1px 8px; border: 1px solid {ACC}; color: {ACC}; font-size: 12px; font-weight: 600">V1</span>'
      f'<h2 style="margin: 0; font-size: 15px; font-weight: 600">Ce que fait l\'appli : ouvrir le dossier du site</h2></div>'
      f'<div style="margin-top: 12px; display: flex; align-items: center; gap: 16px">'
      f'{btn(ico(P_LIEN, "#06292D") + "Ouvrir le dossier Évacuation (SharePoint, nouvel onglet)", "#", True)}'
      f'<div style="font-size: 12px; line-height: 17px; color: {SEC}">… › 00 - Documentation › Pôle 1 › CHN › 09 - Evacuation<br>'
      f'MIHA ne lit pas ce dossier. Le 12/12/2026, il contenait <span style="color: {TXT}">68 PDF</span> (bloc A 30, B 12, S 9, D 8, C 7, E 2).</div></div></section>')
dossiers = (f'<nav aria-label="Dossiers" style="position: absolute; left: 88px; top: 318px; width: 200px; height: 352px; box-sizing: border-box; padding: 0; border-right: 1px solid {BORD}">'
            + ''.join(f'<a href="#" style="display: flex; justify-content: space-between; height: 34px; align-items: center; padding: 0 14px; color: {TXT}; text-decoration: none; font-size: 13px; '
                      f'{"background: " + SEL_F + "; box-shadow: inset 3px 0 0 " + ACC if b == "A" else ""}"><span>{"Bloc " + b}</span><span style="color: {SEC}">{CNT[b]}</span></a>' for b in ORD)
            + f'<div style="display: flex; justify-content: space-between; padding: 8px 14px 0; margin-top: 6px; border-top: 1px solid {BORD}; font-size: 13px"><span>Tous</span><b style="font-weight: 600">{len(CHN)} PDF</b></div></nav>')
A = sorted([f for f in CHN if f['bloc'] == 'A'], key=lambda f: f['nom'])
assert len(A) == 30
fichiers = ''.join(
    f'<div style="display: flex; align-items: center; gap: 12px; height: 30px; padding: 0 12px; border-top: 1px solid {BORD}; font-size: 13px">'
    f'{ico(P_PDF, SEC)}<span style="flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{f["nom"]}</span>'
    f'<span style="width: 60px; color: {SEC}; font-size: 12px; text-align: right">{f["ko"]} Ko</span>'
    f'<a href="#" style="font-size: 12px">Ouvrir</a></div>' for f in A[:8])
v2 = (f'<section aria-label="Proposition V2" style="position: absolute; left: 72px; top: 270px; width: 990px; height: 408px; box-sizing: border-box; border: 1px dashed {TIRET}; padding: 12px 16px">'
      f'<div style="display: flex; align-items: center; gap: 10px"><span style="padding: 0 8px; border: 1px dashed {TIRET}; color: {GRIS}; font-size: 12px; font-weight: 600">V2</span>'
      f'<h2 style="margin: 0; font-size: 15px; font-weight: 600">Si Anand accepte un flux de lecture, ou un index de nuit (écriture dans SharePoint) : la liste des PDF</h2></div>'
      f'<div style="position: absolute; left: 232px; top: 48px; width: 742px">'
      f'<div style="padding: 0 12px 6px; display: flex; justify-content: space-between; font-size: 13px"><b style="font-weight: 600">Bloc A · 30 PDF</b>'
      f'<span style="font-size: 12px; color: {SEC}">noms tels que déposés · déposés le 11/12/2024 · date des plans inconnue</span></div>'
      f'<div style="margin: 0 12px 6px; padding: 5px 10px; border: 1px solid {ORA}; color: {ORA_T}; font-size: 12px">'
      f'Deux séries de noms pour les mêmes vues : 17 « CHN_EVAC_A_… » et 13 « Hôpitaux-CHN Nivelles-… ». Doublons possibles, à vérifier.</div>'
      f'{fichiers}<div style="padding: 6px 12px; font-size: 12px; color: {SEC}; border-top: 1px solid {BORD}">… 22 autres fichiers (défilement)</div></div></section>')
aside5 = (f'<aside aria-label="Autres sites" style="position: absolute; left: 1074px; top: 146px; width: 276px; height: 532px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
          f'<h2 style="margin: 0 0 8px; font-size: 15px; font-weight: 600">Plans, site par site</h2>'
          f'<p style="margin: 0 0 8px; font-size: 12px; color: {SEC}">Dossiers Évacuation de 00 - Documentation, lus le 12/12/2026</p>'
          + ligne_cle('CHN', '68 PDF, par bloc et par étage')
          + ligne_cle('CHW', '37 PDF, nommés par zone')
          + ligne_cle('Péronnes', '4 PDF · chemin à relever')
          + ligne_cle('Régie', '6 PDF · chemin à relever')
          + ligne_cle('CHJ', f'<span style="color: {GRIS}">dossier présent, sans plan : 39 fichiers, tous des journaux AutoCAD</span>')
          + ligne_cle('CHL, CHT, CON, KEN, HDN', nr('aucun plan dans 00 - Documentation'))
          + f'<p style="position: absolute; left: 16px; right: 16px; bottom: 14px; margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">'
            f'Des plans existent aussi dans des dossiers de projets (dont un à CHJ) ; ils ne sont pas repris ici. La date des plans n\'est pas connue : seule la date de dépôt est lue.</p></aside>')
tete5 = (f'<h1 style="position: absolute; left: 72px; top: 98px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 600">Plans d\'évacuation · CHN</h1>'
         f'<p style="position: absolute; left: 400px; top: 104px; margin: 0; font-size: 12px; color: {SEC}">Exemple de Nivelles : le dossier Évacuation du site de démonstration (CHJ) ne contient aucun plan.</p>')
pied5 = f'<div style="position: absolute; left: 72px; top: 712px">{btn("Retour à la coupe", "Coupe.dc.html")}</div>'
FRAICH_PLAN = (f'<b style="color: {TXT}; font-weight: 600">Plans : dossiers lus le 12/12/2026</b> · fichiers déposés dans SharePoint le 11/12/2024 · date des plans inconnue')
p_plans = page('Plans d\'évacuation de CHN', chrome(fil(('PO1', 'Main.dc.html'), ('CHN', None), ('Plans d\'évacuation', None))) + '\n' + bande(FRAICH_PLAN)
               + tete5 + v1 + v2 + dossiers + aside5 + pied5)

# ------------------------------------------------------------------ écriture
for n, h in [('Main.dc.html', p_sites), ('Coupe.dc.html', p_coupe), ('Etage.dc.html', p_etage), ('Locaux.dc.html', p_locaux), ('Plans.dc.html', p_plans)]:
    ecrire(n, h)
print('écrans ok')

W, G = 1366, 80
B = {'Main.dc.html': (0, 0, 'Choix du site (PO1), vue incendie'), 'Coupe.dc.html': (W + G, 0, 'Coupe de CHJ, couche Extincteurs'),
     'Plans.dc.html': (2 * (W + G), 0, 'Plans d\'évacuation de CHN'),
     'Etage.dc.html': (0, 768 + 240, 'Étage CHJ/A/N00, extincteurs'), 'Locaux.dc.html': (W + G, 768 + 240, 'Étage CHJ/A/N00, locaux : RF, produits dangereux, RX')}
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},
          'title': 'MIHA · Sécurité incendie · maquette', 'launch': {'view': 'canvas'}, 'pages': [],
          'boards': {k: {'x': x, 'y': y, 'w': W, 'h': 768, 'title': t, 'is_interactive': True} for k, (x, y, t) in B.items()},
          'order': list(B.keys()), 'designSystems': [],
          'notes': {
              'titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · lecture seule (table ronde du 12/12/2026)', 'kind': 'title1', 'maxW': 4258},
              'regles': {'x': 4338, 'y': 0, 'w': 440, 'size': 's', 'fill': 'teal', 'text':
                  "Décisions de la table ronde (rounds/INC/TR1/DECISIONS_TR1.md) :\n"
                  "- lecture seule : aucun formulaire, aucune écriture ;\n"
                  "- 3 onglets avec données (extincteurs ; locaux : RF, produits dangereux, RX ; plans), hydrants et centrales dans un encadré « sans donnée réelle » ;\n"
                  "- coupe : à traiter / relevés, orange plein = au moins un disparu, contour orange = Nok, hachures = aucune fiche ;\n"
                  "- « au relevé de juin 2026 », jamais « état actuel » ni « conforme » ; aucune échéance (aucune date réelle) ;\n"
                  "- fiches de test exclues des comptes (A/N00/001, 002, 001.1) ;\n"
                  "- plans : V1 = bouton qui ouvre le dossier, V2 = liste (accord d'Anand)."},
              'questions': {'x': 4338, 'y': 1008, 'w': 440, 'size': 's', 'fill': 'orange', 'text':
                  "Questions pour Anand :\n"
                  "1. Valider la liste des fiches de test à exclure.\n"
                  "2. Plans : V1 (bouton) seulement, ou V2 (liste par un flux ou un index de nuit) ?\n"
                  "3. HEL-Hydrants : dévidoirs intérieurs ou bornes ? Centrales : quelle source ?\n"
                  "4. Sens du degré RF et de « Statut Evac ».\n"
                  "5. 103 sites actifs (Liste des sites) ou 97 (L.2) ?\n"
                  "6. Un seul signe « non renseigné » pour l'Environnement et l'Incendie ?\n"
                  "7. Export des listes : nécessaire ?"},
          }}
json.dump(canvas, open(os.path.join(P, 'canvas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('canvas ok')
