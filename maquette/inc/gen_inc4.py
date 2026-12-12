# Proposition 4 de la maquette Sécurité incendie : retours d'Anand du 12/12/2026 à 17 h 41 sur la proposition 3.
# - Site : quelle que soit la page, on passe par le choix du pôle puis l'écran Site (comme Locaux), pour les extincteurs et pour les plans.
# - Coupe : symboles V, X, ? au lieu de « Ok » et des chiffres ; panneau de droite allégé.
# - Fil d'Ariane : Sécurité incendie, puis la couche (Extincteurs, Plans d'évacuation…).
# - Plans : paquets à télécharger. Lance redessinée. Feuille de tournée à cases, lisible par une IA sur un scan.
# - Détection (détecteurs de fumée, centrales) : section pas encore créée.
# Réutilise gen_inc3 (fonctions et données) ; les pages reçues de gen_inc3 voient leurs liens P3_ renvoyés vers P4_.
import json, os, re
import gen_inc3 as g
import base, anime
from base import D, P, ecrire
from icones import svg as _svg

S, C = g.S, g.C
COUCHE = [None, None]          # (nom, lien) de la couche affichée dans le fil d'Ariane

def fil(*parts):
    parts = list(parts)
    if COUCHE[0] and parts and parts[-1][0] == COUCHE[0]:
        parts = parts[:-1]                                     # la couche est déjà dans le fil
    if COUCHE[0]:
        parts = [(COUCHE[0], COUCHE[1] if parts else None)] + parts
    h = base.fil(*parts)
    if not parts:
        h = h.replace('<span>Sécurité incendie</span>', '<span style="color: #FFFFFF; font-weight: 600">Sécurité incendie</span>')
    else:
        h = h.replace('<span>Sécurité incendie</span>', '<a href="P4_Accueil.dc.html" style="color: #B9CCCD; text-decoration: none">Sécurité incendie</a>')
    return h if g.K['sombre'] else h.replace('#B9CCCD', '#D6E0E1')
g.fil = fil
g.FIL_PO1 = ('Pôle hospitalier', 'P4_Site.dc.html')
g.FIL_CHJ = ('CHJ', 'P4_Coupe.dc.html')
EXT = ('Extincteurs', 'P4_Pole.dc.html'); PLANS = ('Plans d\'évacuation', 'P4_PolePlans.dc.html')

def liens(h):
    return h.replace('P3_Main.dc.html', 'P4_Site.dc.html').replace('P3_', 'P4_')

def avec(couche, f, *a):
    COUCHE[:] = couche or [None, None]
    try:
        return liens(f(*a))
    finally:
        COUCHE[:] = [None, None]

def K(): return g.K

# ------------------------------------------------------------------ symboles de la coupe : V, X, ?
SYM = {'V': 'M5.5 12.6l4.2 4.2L18.5 7.5', 'X': 'M7 7l10 10M17 7L7 17', '?': 'M8.8 8.4a3.3 3.3 0 0 1 6.4 1.1c0 2.3-3.2 2.6-3.2 4.9M12 18.4v.2'}
def sym(k, coul, t=16, sw=2.6):
    return (f'<svg aria-hidden="true" width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="{coul}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round" style="display: block; flex-shrink: 0"><path d="{SYM[k]}"/></svg>')
def nature(ex):
    if ex['disparu']: return '?'
    if ex['nok_expire'] + ex['nok_autre']: return 'X'
    return 'V'
def style_case(k):
    k_ = K()
    if k == '?': return f'background: {k_["ChaudFond"]}; border: 1px solid {k_["Fond"]}', k_['SurChaud']
    if k == 'X': return f'background: {k_["Selection"]}; border: 1px solid {k_["Contour"]}', k_['Encre']
    return f'background: {k_["Selection"]}; border: 1px solid {k_["Contour"]}', k_['Encre2']

def cases():
    k_ = K(); G = g.G; P_, R, T, X0, H0 = G['P'], G['R'], G['T0'], G['X0'], G['H0']
    h = ''
    for i, b in enumerate(g.BLOCS):
        for e in b['Niveaux']:
            r = g.IDX[(b['Bloc'], e)]; rg = g.rang(e); demi = rg != int(rg)
            x = g.CL + X0 + i * P_ + 3; y = g.CT + T + (H0 - int(rg // 1)) * R + 1
            w_, h_ = P_ - 6, (R // 2 - 2 if demi else R - 2)
            lab = f'CHJ/{b["Bloc"]}/{e}'; ex = r['extincteurs']; sel = (b['Bloc'], e) == g.SEL
            if not ex:
                nl = r['locaux']
                info = f'{lab} ({g.humain(e)}) : aucune fiche d\'extincteur · ' + ('aucun local existant compté' if not nl else f'{nl} locaux existants')
                h += f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px"></a>'
                continue
            nok = ex['nok_expire'] + ex['nok_autre']; n = nature(ex); essai = (b['Bloc'], e) == ('A', 'N08')
            q = lambda v, s1, s2: f'1 {s1}' if v == 1 else f'{v} {s2}'
            info = (f'{lab} ({g.humain(e)}) : {q(ex["total"], "fiche", "fiches")} · {q(ex["disparu"], "disparu", "disparus")} · {nok} Nok '
                    f'({ex["nok_expire"]} expirés) · {ex["ok"]} Ok' + (' · dont 1 disparu aux valeurs d\'essai' if essai else '') + ('. Étage choisi' if sel else ''))
            st, coul = style_case(n)
            if sel:
                st = st.split('; border')[0] + f'; border: 2px solid {k_["Encre"]}'
            marque = (f'<span style="position: absolute; right: 2px; top: 0; font-size: 11px; font-weight: 600; line-height: 12px; color: {coul}">*</span>' if essai else '')
            h += (f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px; box-sizing: border-box; {st}; '
                  f'display: flex; align-items: center; justify-content: center; text-decoration: none">{sym(n, coul, 16)}{marque}</a>')
    return h

def ech(n):
    st, coul = style_case(n)
    return f'<span style="width: 28px; height: 24px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center; {st}">{sym(n, coul, 15)}</span>'
def legende():
    k_ = K()
    e = lambda s, t: f'<span style="display: inline-flex; align-items: center; gap: 7px">{s}{t}</span>'
    return (f'<div style="position: absolute; left: 72px; top: 672px; width: 990px; display: flex; flex-wrap: wrap; gap: 6px 20px; font-size: 13px; color: {k_["Encre2"]}">'
            + e(ech('?'), 'au moins un disparu') + e(ech('X'), 'à traiter : expiré ou autre motif') + e(ech('V'), 'tout est Ok')
            + e(f'<span style="width: 28px; height: 24px; background: {"#4D6C6E" if k_["sombre"] else "#B7C7C9"}"></span>', 'façade nue : aucune fiche')
            + e(f'<span style="width: 28px; height: 24px; box-sizing: border-box; background: {k_["Selection"]}; border: 2px solid {k_["Encre"]}"></span>', 'étage choisi')
            + f'<span style="width: 100%">* A/N08 : le disparu est la fiche aux valeurs d\'essai {g.ESSAI}, comptée. Coupe schématique, blocs par ordre alphabétique, sans échelle. '
              f'Le détail de chaque case est dans son infobulle.</span></div>')

def chip_s(n, txt, actif=False):
    k_ = K()
    return (f'<button type="button" aria-pressed="{"true" if actif else "false"}" style="height: 30px; padding: 0 11px 0 8px; font-size: 13px; display: inline-flex; align-items: center; gap: 7px; '
            f'border: 1px solid {k_["AccentTexte"] if actif else k_["Bouton"]}; background: {k_["Actif"] if actif else "transparent"}; color: {k_["Encre"]}">'
            + (ech(n).replace('width: 28px; height: 24px', 'width: 22px; height: 20px') if n else '') + f'{txt}</button>')
def filtres():
    k_ = K()
    return (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center">'
            + g.ico('filtre', k_['Encre2'], 16, k_['Encre2']) + chip_s(None, 'Tout', True) + chip_s('?', f'Disparus · {g.DIS}, dont 1 d\'essai')
            + chip_s('X', f'Expirés · {g.NE}') + chip_s('X', f'Autre motif · {g.NA}') + chip_s('V', f'Ok · {g.OK}') + '</div>')

def pan_coupe():
    k_ = K(); r = g.IDX[g.SEL]; e = r['extincteurs']
    def l(n, v, t):
        return (f'<div style="display: flex; align-items: center; gap: 12px; padding: 7px 0; border-top: 1px solid {k_["Trait"]}">{ech(n)}'
                f'<b style="width: 30px; font-size: 18px; font-weight: 600; text-align: right">{v}</b><span style="font-size: 13px; color: {k_["Encre2"]}">{t}</span></div>')
    corps = (f'<div style="font-size: 13px; color: {k_["Encre2"]}">Étage choisi</div>'
             f'<div style="display: flex; align-items: baseline; gap: 8px; margin: 2px 0 12px"><b style="font-size: 24px; font-weight: 600">A/S-3</b>'
             f'<span style="font-size: 13px; color: {k_["Encre2"]}">{g.humain("S-3")}</span></div>'
             + l('?', e['disparu'], 'disparus') + l('X', e['nok_expire'], 'expirés') + l('V', e['ok'], 'Ok')
             + f'<p style="margin: 10px 0 16px; font-size: 13px; line-height: 18px; color: {k_["Encre2"]}">{e["total"]} fiches dans 7 des 33 locaux de l\'étage.</p>'
             + g.btn('Ouvrir l\'étage', 'P4_Etage.dc.html', True, 'etage', w=242)
             + f'<div style="margin-top: 14px; font-size: 13px; color: {k_["Encre2"]}">Tournée à imprimer</div>'
             f'<div style="margin-top: 6px; display: flex; gap: 6px">{g.btn("cet étage · 15", "P4_Tournee.dc.html", w=118)}{g.btn("bloc A · 35", "P4_Tournee.dc.html", w=118)}</div>'
             f'<a href="#" style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; align-items: center; gap: 8px; font-size: 13px; text-decoration: none">'
             f'{ech("?")}<span>Montrer les 10 étages avec un disparu</span></a>')
    return g.panneau(1074, 140, 276, 578, corps, 'Étage choisi')

def p_coupe(theme):
    g.cases, g.legende, g.filtres, g.pan_coupe = cases, legende, filtres, pan_coupe
    return avec(EXT, g.p_coupe, theme)

# ------------------------------------------------------------------ choix du pôle, puis du site (écrans Scr_Pole et Scr_Site de l'appli)
APP = os.path.join(D, '..', '..', 'v10', 'App.Formulas.fr.pfx')
PICTOS = dict(re.findall(r'\{c: "(PO\d|HEL)"; Img: "(data:[^"]+)"\}', open(APP, encoding='utf-8').read()))
assert len(PICTOS) == 8
# maquette/gen/n_commun.py (Liste des pôles, Liste des sites, Business Units, lues le 8 décembre 2026)
POLES = [('PO1', 'Pôle hospitalier', 'Pôle 1', 8), ('PO2', 'Pôle Seniors', 'Pôle 2', 11), ('PO3', 'Pôle Enfance', 'Pôle 3', 6), ('PO4', 'Pôle Assuétudes', 'Pôle 4', 3),
         ('PO5', 'Pôle Intendance', 'Pôle 5', 3), ('PO6', 'Pôle Dispensaire', 'Pôle 6', 16), ('PO7', 'Pôle Prélèvements - Laboratoire', 'Pôle 7', 55), ('HEL', 'Réseau hospitalier', 'HELORA', 1)]
assert sum(p[3] for p in POLES) == 103
SITES = [('CHJ', 'Jolimont', 'La Louvière', {'A': [-3, 8], 'Add': [-2, 1], 'AdG': [-2, 2], 'B': [-3, 8], 'C': [-1, 3], 'CH': [-1, 3], 'CR': [-1, 2], 'CU': [-2, 1], 'D': [-2, 4], 'E': [-1, 4], 'EBT': [-3, 1], 'EC': [-2, 1], 'EG': [-1, 0], 'F': [-3, 0], 'G': [-3, 6], 'H': [-3, 3], 'M': [-3, -3], 'N': [-2, 4], 'P': [-1, -1], 'S': [0, 0], 'T': [-3, 1], 'V': [-1, 1], 'ZL': [-2, -2]}),
         ('CHN', 'Nivelles', 'Nivelles', {'A': [-1, 5], 'B': [-1, 5], 'C': [-1, 2], 'CEP': [0, 0], 'D': [-1, 2], 'E': [0, 1], 'F': [-2, 4], 'PKG': [-1, -1], 'S': [-1, 2]}),
         ('CHT', 'Tubize', 'Tubize', {'E': [0, 0], 'T': [-1, 5]}),
         ('CHL', 'Lobbes', 'Lobbes', {'A': [0, 5], 'ADL': [-1, 0], 'B': [0, 3], 'C': [0, 3], 'D': [0, 5], 'E': [0, 0], 'SU': [0, 0], 'T': [0, 1]}),
         ('CHW', 'Warquignies', 'Boussu', {'A': [-2, 2], 'B': [-1, 4], 'C': [-2, 3], 'D': [-1, 2]}),
         ('CON', 'Constantinople', 'Mons', {'A': [0, 3], 'P': [-1, 3], 'T': [-1, 8]}),
         ('KEN', 'Kennedy', 'Mons', {'A': [-1, 6], 'AB': [0, 0], 'B': [-1, 7], 'C': [-1, 6], 'D': [-2, 7], 'F': [-2, 3], 'G': [-1, 3], 'H': [-1, 4], 'L': [-1, 0], 'P': [-1, -1], 'Q': [-1, -1], 'R': [-1, -1], 'U': [-1, 0]}),
         ('HDN', 'Hôtel du Nord', 'Lobbes', {'A': [-2, 1]})]
assert [len(s[3]) for s in SITES] == [23, 9, 2, 8, 4, 3, 13, 1]
# dossiers Évacuation constatés hors MIHA le 12/12/2026 (rounds/INC/DONNEES.md)
PLANS_SITE = {'CHJ': (0, 'dossier sans plan : 39 journaux AutoCAD'), 'CHN': (68, '68 PDF par bloc et étage'), 'CHW': (37, '37 PDF par zone')}
PLANS_POLE = {'PO1': 'dossiers Évacuation : CHN, CHW ; CHJ sans plan', 'PO5': 'dossiers Évacuation : Péronnes, Régie'}

def code(r): return f'S{r}' if r < 0 else f'N{r:02d}'

def p_pole(plans=False):
    k_ = K(); couche = PLANS if plans else EXT
    rows = ''
    for c, nom, num, ns in POLES:
        if plans:
            l2 = PLANS_POLE.get(c, 'aucun dossier Évacuation connu')
        else:
            l2 = f'{g.TOT} fiches d\'extincteurs, à CHJ seulement' if c == 'PO1' else 'aucune fiche d\'extincteur'
        fort = (c in PLANS_POLE) if plans else c == 'PO1'
        rows += (f'<a href="{"P4_SitePlans.dc.html" if plans else "P4_Site.dc.html"}" aria-label="{nom}, {num}, {ns} site{"s" if ns > 1 else ""} : {l2}" '
                 f'style="position: relative; display: block; height: 72px; border-top: 1px solid {k_["Ligne"]}; color: {k_["Encre"]}; text-decoration: none">'
                 f'<img src="{PICTOS[c]}" alt="" width="48" height="48" style="position: absolute; left: 16px; top: 12px">'
                 f'<span style="position: absolute; left: 80px; top: 12px; font-size: 18px; line-height: 26px; font-weight: 600">{nom}</span>'
                 f'<span style="position: absolute; left: 80px; top: 40px; font-size: 13px; color: {k_["Encre2"]}">{num}</span>'
                 f'<span style="position: absolute; left: 416px; top: 14px; font-size: 15px">{ns} site{"s" if ns > 1 else ""}</span>'
                 f'<span style="position: absolute; left: 416px; top: 40px; font-size: 13px; color: {k_["Encre"] if fort else k_["Encre2"]}">{l2}</span>'
                 f'<span style="position: absolute; left: 886px; top: 28px">{g.ico("suivant", k_["Encre2"], 16)}</span></a>')
    liste = f'<nav aria-label="Pôles" style="position: absolute; left: 88px; top: 160px; width: 922px; border-bottom: 1px solid {k_["Ligne"]}">{rows}</nav>'
    titre = (f'<h1 style="position: absolute; left: 88px; top: 96px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">Choisissez un pôle</h1>'
             f'<p style="position: absolute; left: 88px; top: 132px; margin: 0; font-size: 13px; color: {k_["Encre2"]}">Le site se choisit à l\'écran suivant ; il reste choisi quand vous changez de métier.</p>')
    nom_c = couche[0]
    desc = ('Les dossiers « 09 - Evacuation » de la Documentation, par pôle puis par site. MIHA les liste et les ouvre ; il ne les modifie pas.' if plans else
            'Les fiches d\'extincteurs, par pôle puis par site, sur la coupe des bâtiments. Seul CHJ a des fiches ; ailleurs, l\'état est inconnu.')
    aside = (f'<aside aria-label="Métier" style="position: absolute; left: 1042px; top: 86px; width: 324px; height: 682px; box-sizing: border-box; padding: 22px 20px; '
             f'background: {k_["Surface"]}; border-left: 1px solid {k_["Trait"]}">'
             f'<div style="display: flex; align-items: center; gap: 10px">{anime.emblème("#E4EEEE" if k_["sombre"] else "#0F2A2F", k_["Chaud"], 24)}'
             f'<b style="font-size: 18px; font-weight: 600">Sécurité incendie</b></div>'
             f'<div style="margin-top: 14px; display: flex; align-items: center; gap: 14px">{anime.svg("plan" if plans else "extincteur", k_["Encre2"], k_["AccentTexte"], 64, .2, "asi")}'
             f'<b style="font-size: 15px; font-weight: 600">{nom_c}</b></div>'
             f'<p style="margin: 12px 0 0; font-size: 13px; line-height: 19px; color: {k_["Encre2"]}">{desc}</p>'
             f'<p style="margin: 12px 0 0; font-size: 13px; line-height: 19px; color: {k_["Encre2"]}">Lecture seule : MIHA consulte, n\'écrit rien.</p>'
             f'<a href="P4_Accueil.dc.html" style="position: absolute; left: 20px; bottom: 22px; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; text-decoration: none">'
             f'<span style="display: inline-block; transform: scaleX(-1)">{g.ico("suivant", k_["AccentTexte"], 16)}</span>Changer de couche</a></aside>')
    b = (g.bande('Plans : dossiers constatés le 12/12/2026, hors MIHA', 'pôles et sites lus le 8/12/2026', 'dossier') if plans else
         g.bande('Extincteurs : ' + g.LU_COUPE, 'pôles et sites lus le 8/12/2026', 'liste'))
    COUCHE[:] = [couche[0], couche[1]]
    try:
        out = g.page('Choix du pôle, ' + nom_c, g.chrome(fil()) + '\n' + b + titre + liste + aside)
    finally:
        COUCHE[:] = [None, None]
    return out.replace(f'<span style="color: #B9CCCD; text-decoration: none">{nom_c}</span>', f'<span style="color: #FFFFFF; font-weight: 600">{nom_c}</span>')

def tuile_site(i, s, mode):
    k_ = K(); c, nom, ville, bl = s
    blocs = sorted(({'Bloc': b, 'RangMin': a, 'RangMax': z} for b, (a, z) in bl.items()), key=lambda x: x['Bloc'].lower())
    lo, hi = min(v[0] for v in bl.values()), max(v[1] for v in bl.values())
    l2 = f'{len(bl)} bloc{"s" if len(bl) > 1 else ""} · ' + (code(lo) if lo == hi else f'de {code(lo)} à {code(hi)}')
    x = 88 + (i % 4) * 316; y = 160 + (i // 4) * 272
    if mode == 'plans':
        n, t = PLANS_SITE.get(c, (None, 'aucun dossier Évacuation connu'))
        bas = (f'<span style="display: inline-flex; align-items: center; gap: 8px">{g.ico("pdf_plan" if n else ("dossier_vide" if c in PLANS_SITE else "dossier"), k_["Encre2"], 16, k_["Encre2"])}'
               f'<span style="color: {k_["Encre"] if n else k_["Encre2"]}">{t}</span></span>')
        href = 'P4_PlansCHN.dc.html' if c == 'CHN' else ('P4_PlansCHJ.dc.html' if c == 'CHJ' else '#')
    elif mode == 'nonlu':
        bas = f'<span style="color: {k_["Encre2"]}">extincteurs non lus</span>'; href = 'P4_Coupe.dc.html'
    else:
        if c == 'CHJ':
            bas = (f'<span style="display: inline-flex; align-items: center; gap: 12px">' + ''.join(
                f'<span style="display: inline-flex; align-items: center; gap: 5px">{ech(n).replace("width: 28px; height: 24px", "width: 22px; height: 20px")}<b style="font-weight: 600">{v}</b></span>'
                for n, v in (('?', g.DIS), ('X', g.NOK), ('V', g.OK))) + f'<span style="color: {k_["Encre2"]}">sur {g.TOT}</span></span>')
        else:
            bas = f'<span style="color: {k_["Encre2"]}">aucune fiche d\'extincteur</span>'
        href = 'P4_Coupe.dc.html' if c == 'CHJ' else '#'
    return (f'<a href="{href}" aria-label="{nom}, {ville}, {c}, {l2}" style="position: absolute; left: {x}px; top: {y}px; width: 300px; height: 256px; box-sizing: border-box; '
            f'padding: 16px; background: {k_["Surface"]}; border: 1px solid {k_["Trait"]}; color: {k_["Encre"]}; text-decoration: none; display: flex; flex-direction: column">'
            f'<span style="height: 120px; display: block">{g.silhouette(blocs, k_["sombre"], 267, 120)}</span>'
            f'<span style="margin-top: 12px; font-size: 18px; line-height: 24px; font-weight: 600">{nom}</span>'
            f'<span style="margin-top: 2px; font-size: 13px; color: {k_["Encre2"]}">{ville} · {c}</span>'
            f'<span style="margin-top: 2px; font-size: 13px; color: {k_["Encre2"]}">{l2}</span>'
            f'<span style="margin-top: auto; font-size: 13px">{bas}</span></a>')

def p_site(mode='ext'):
    k_ = K(); couche = PLANS if mode == 'plans' else EXT
    sous = {'ext': f'8 sites · fiches d\'extincteurs à CHJ seulement : ailleurs, l\'état est inconnu',
            'nonlu': '8 sites · extincteurs non lus : rien n\'est compté',
            'plans': '8 sites · dossiers Évacuation : CHN, CHW ; CHJ sans plan'}[mode]
    titre = (f'<h1 style="position: absolute; left: 88px; top: 96px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">Pôle hospitalier</h1>'
             f'<p style="position: absolute; left: 88px; top: 132px; margin: 0; font-size: 13px; color: {k_["Encre2"]}">{sous}</p>')
    b = {'ext': g.bande('Extincteurs : fiches créées le 10/06/2026, date de la visite non encodée', g.LU_COUPE + ' · sites lus le 8/12/2026', 'liste'),
         'nonlu': g.bande('Extincteurs non lus', 'la lecture de la liste a échoué · sites lus le 8/12/2026', alerte=True),
         'plans': g.bande('Plans : dossiers constatés le 12/12/2026, hors MIHA', 'sites lus le 8/12/2026', 'dossier')}[mode]
    extra = ''
    if mode == 'nonlu':
        extra = (f'<div role="alert" style="position: absolute; left: 790px; top: 100px; display: flex; align-items: center; gap: 12px; font-size: 13px; color: {k_["Encre2"]}">'
                 f'Un site sans chiffre ne veut pas dire « aucune fiche ».{g.btn("Réessayer", "#", True, "actualiser")}</div>')
    COUCHE[:] = [couche[0], couche[1]]
    try:
        out = g.page('Choix du site, ' + couche[0] + (', non lus' if mode == 'nonlu' else ''),
                     g.chrome(fil(('Pôle hospitalier', None))) + '\n' + b + titre + extra + ''.join(tuile_site(i, s, mode) for i, s in enumerate(SITES)))
    finally:
        COUCHE[:] = [None, None]
    return out

# ------------------------------------------------------------------ accueil : détection pas encore créée
def p_accueil():
    g.K = S
    m = lambda k, v, t: f'<span style="display: inline-flex; align-items: center; gap: 4px; white-space: nowrap">{ech(k).replace("width: 28px; height: 24px", "width: 20px; height: 18px")}{v} {t}</span>'
    lsym = f'<span style="display: flex; flex-wrap: wrap; gap: 6px 12px">{m("?", g.DIS, "disparus, dont 1 d\'essai")}{m("X", g.NOK, "à traiter")}{m("V", g.OK, "Ok")}</span>'
    tu = (g.tuile_couche(0, 'extincteur', [f'{g.TOT} fiches, à CHJ seulement', lsym,
                                            'Par pôle, puis par site'], 'Choisir un pôle', 'P4_Pole.dc.html')
          + g.tuile_couche(1, 'plan', ['Dossiers connus : CHN, CHW, Pôle 5 (Péronnes, Régie)', 'CHJ : dossier sans plan (constaté hors MIHA)',
                                        'Par pôle, puis par site ; paquets de plans à télécharger'], 'Choisir un pôle', 'P4_PolePlans.dc.html')
          + g.tuile_couche(2, 'hydrant', ['HEL-Hydrants : 2 fiches d\'essai', 'Dévidoirs et lances : emplacement et type à ajouter à la liste (modification P3 proposée)'],
                           'Rien à consulter pour l\'instant', None, 'aucune donnée réelle')
          + g.tuile_couche(3, 'detecteur', ['Détecteurs de fumée et centrales incendie : un chantier à part, pas encore ouvert.'],
                           'Pas encore créée', None, 'section à venir'))
    loc = (f'<section aria-label="Locaux" style="position: absolute; left: 72px; top: 556px; width: 1276px; height: 92px; box-sizing: border-box; padding: 0 20px; '
           f'background: {S["Surface"]}; border: 1px solid {S["Trait"]}; display: flex; align-items: center; gap: 18px">'
           f'<span style="display: flex; gap: 8px">{g.pastille("rf", 40)}{g.pastille("produits", 40)}{g.pastille("rx", 40)}</span>'
           f'<div style="flex: 1; min-width: 0"><h2 style="margin: 0; font-size: 15px; line-height: 20px; font-weight: 600">Locaux : degré RF, produits dangereux, RX</h2>'
           f'<p style="margin: 3px 0 0; font-size: 13px; line-height: 18px; color: {S["Encre2"]}">Toujours consultables, étage par étage, depuis la coupe d\'un site. '
           f'CHJ : 67 locaux RF sur 2 étages ; produits dangereux et RX : aucun « Oui » hors fiches de test.</p></div>'
           f'{g.lien("coupe", "Choisir un pôle", "P4_Pole.dc.html")}</section>')
    note = (f'<p style="position: absolute; left: 72px; top: 664px; width: 1276px; margin: 0; font-size: 13px; line-height: 18px; color: {S["Encre2"]}">'
            f'Les icônes se dessinent à l\'ouverture, puis bougent en boucle discrète ; le réglage « réduire les animations » du poste les fige.</p>')
    return g.page('Sécurité incendie, accueil', g.chrome(fil()) + '\n' + g.bande('Sécurité incendie : en lecture seule', f'extincteurs {g.LU_COUPE} · plans constatés le 12/12/2026, hors MIHA', 'liste')
                  + g.h1('Sécurité incendie', 'choisissez ce que vous voulez consulter ; le pôle et le site se choisissent ensuite', 'flamme') + tu + loc + note)

# ------------------------------------------------------------------ plans de CHN : paquets à télécharger
def p_plans_chn():
    k_ = S; g.K = S
    from collections import Counter
    cnt = Counter(f['bloc'] for f in g.CHN); ordb = ['A', 'B', 'S', 'D', 'C', 'E']
    tel = lambda txt, n: (f'<a href="#" aria-label="Télécharger {txt} : {n} PDF dans un fichier zip" style="display: inline-flex; align-items: center; gap: 6px; font-size: 13px; '
                          f'color: {k_["AccentTexte"]}; text-decoration: none; white-space: nowrap">{g.ico("telecharger", k_["AccentTexte"], 16, k_["AccentTexte"])}{txt}</a>')
    nav = (f'<nav aria-label="Blocs" style="position: absolute; left: 72px; top: 140px; width: 220px; height: 578px; background: {k_["Surface"]}; border: 1px solid {k_["Trait"]}; box-sizing: border-box; padding: 10px 0">'
           + ''.join(f'<a href="#" style="display: flex; align-items: center; gap: 10px; height: 36px; padding: 0 14px; color: {k_["Encre"]}; text-decoration: none; font-size: 13px; '
                     f'{"background: " + k_["Actif"] + "; box-shadow: inset 3px 0 0 " + k_["AccentTexte"] if b == "A" else ""}">{g.ico("dossier", k_["Encre2"], 16, k_["Encre2"])}<span style="flex: 1">Bloc {b}</span>'
                     f'<span style="color: {k_["Encre2"]}">{cnt[b]}</span></a>' for b in ordb)
           + f'<div style="display: flex; justify-content: space-between; padding: 8px 14px 0; margin-top: 6px; border-top: 1px solid {k_["Trait"]}; font-size: 13px"><span>Tous</span><b style="font-weight: 600">{len(g.CHN)} PDF</b></div></nav>')
    corps = ''
    for e in g.ORD_CHN:
        fs = sorted(g.GR[e], key=lambda f: (0 if f['nom'].startswith('CHN') else 1, int(re.search(r'vue ?(\d)', f['nom']).group(1)))); ouvert = e == '+4'
        series = len({f['nom'].split('-')[0][:8] for f in fs})
        corps += (f'<div style="display: flex; align-items: center; gap: 10px; height: 34px; padding: 0 12px; border-top: 1px solid {k_["Trait"]}; font-size: 13px; {"background: " + k_["Actif"] if ouvert else ""}">'
                  f'<a href="#" aria-expanded="{"true" if ouvert else "false"}" style="display: flex; align-items: center; gap: 10px; flex: 1; color: {k_["Encre"]}; text-decoration: none">'
                  f'<span style="display: inline-block; {"transform: rotate(90deg)" if ouvert else ""}">{g.ico("suivant", k_["Encre2"], 16)}</span>'
                  f'<b style="width: 70px; font-weight: 600">Étage {e}</b><span style="color: {k_["Encre2"]}">{len(fs)} PDF' + (f' · {series} séries de noms' if series > 1 else '') + '</span></a>'
                  + tel(f'étage {e}', len(fs)) + '</div>')
        if ouvert:
            corps += ''.join(f'<a href="#" aria-label="Ouvrir {f["nom"]} dans SharePoint" style="display: flex; align-items: center; gap: 12px; height: 32px; padding: 0 12px 0 40px; border-top: 1px solid {k_["Ligne"]}; '
                             f'color: {k_["Encre"]}; text-decoration: none; font-size: 13px">{g.ico("pdf_plan", k_["Encre"], 16)}<span style="flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{f["nom"]}</span>'
                             f'<span style="width: 60px; color: {k_["Encre2"]}; font-size: 13px; text-align: right">{f["ko"]} Ko</span>{g.ico("lien", k_["AccentTexte"], 16)}</a>' for f in fs)
    ko_a = sum(f['ko'] for f in g.A30)
    gal = (f'<section aria-label="Plans du bloc A par étage" style="position: absolute; left: 304px; top: 140px; width: 758px; height: 578px; background: {k_["Surface"]}; border: 1px solid {k_["Trait"]}; '
           f'box-sizing: border-box; padding-top: 12px; overflow: hidden">'
           f'<div style="padding: 0 12px 6px; display: flex; align-items: center; gap: 10px"><b style="font-size: 15px; font-weight: 600">Bloc A · 30 PDF · 7 étages</b>'
           f'<span style="flex: 1"></span>{g.btn(f"Télécharger le bloc A · 30 PDF", "#", False, "telecharger")}</div>'
           f'<p style="margin: 0 12px 8px; font-size: 13px; color: {k_["Encre2"]}">Étage lu dans le nom du fichier ; déposés le 11/12/2024 ; date des plans inconnue. '
           f'Deux séries de noms pour les mêmes vues : doublons possibles.</p>{corps}</section>')
    pan = g.panneau(1074, 140, 276, 578, g.titre('Dossier du site', None, None, 15)
                    + g.cle('Emplacement', '… › 00 - Documentation › Pôle 1 › CHN › 09 - Evacuation', 'dossier', 120)
                    + g.cle('Fichiers', '68 PDF, lus le 12/12/2026', 'pdf_plan', 120) + g.cle('Date des plans', g.gris('inconnue'), 'date', 120)
                    + f'<div style="margin-top: 14px; display: flex; flex-direction: column; gap: 8px">{g.btn("Télécharger tout · 68 PDF", "#", True, "telecharger", w=242)}'
                    f'{g.btn("Ouvrir le dossier", "#", False, "lien", w=242)}</div>'
                    + f'<p style="margin: 14px 0 0; font-size: 13px; line-height: 18px; color: {k_["Encre2"]}">Un paquet = un fichier zip des PDF choisis, fait par SharePoint '
                      f'au téléchargement. Rien n\'est écrit dans le dossier.</p>', 'Dossier du site')
    COUCHE[:] = list(PLANS)
    try:
        out = g.page('Plans d\'évacuation de CHN', g.chrome(fil(g.FIL_PO1, ('CHN', None))) + '\n'
                     + g.bande('Plans, deuxième version (V2) : liste lue par un flux · 68 PDF lus le 12/12/2026', 'fichiers déposés le 11/12/2024 · date des plans inconnue', 'pdf_plan')
                     + g.h1('Plans d\'évacuation · CHN (V2)', 'PDF par bloc et par étage ; paquets à télécharger', 'plan') + nav + gal + pan)
    finally:
        COUCHE[:] = [None, None]
    return out.replace('href="P4_Site.dc.html"', 'href="P4_SitePlans.dc.html"')

# ------------------------------------------------------------------ feuille de tournée lisible par une IA sur un scan
NOIR, GR2, LIGNE = g.NOIR, g.GR2, g.LIGNE
def p_tournee():
    td = f'border-bottom: 1px solid {LIGNE}; padding: 0 8px; height: 31px'
    case = lambda: f'<span style="display: inline-block; width: 18px; height: 18px; box-sizing: border-box; border: 2px solid {NOIR}"></span>'
    corps = ''; haut = 0; HMAX = 470; n = 0
    for e in g.ORDRE_ET:
        tous = [r for r in g.BLA if r['etage'] == e]; at = sorted([r for r in tous if r['statut'] != 'Ok'], key=lambda r: (r['local'], r['code']))
        if haut + 26 + 31 > HMAX: break
        haut += 26
        corps += (f'<tr><td colspan="9" style="padding: 7px 8px 3px; border-bottom: 2px solid {NOIR}; font-weight: 600">{e} · {g.humain(e)} · '
                  f'<span style="font-weight: 400">{len(tous)} fiches, ' + (f'{len(at)} à vérifier' if at else 'toutes Ok, rien à vérifier') + '</span></td></tr>')
        for r in at:
            if haut + 31 > HMAX: break
            haut += 31; n += 1
            k, lab = g.motif(r); s_ = '?' if k == 'dis' else 'X'
            essai = r['titre'] == g.ESSAI
            corps += (f'<tr><td style="{td}; width: 30px; font-weight: 600">{n:02d}</td>'
                      f'<td style="{td}; font-size: 15px; font-weight: 600; letter-spacing: .02em; white-space: nowrap">{r["titre"]}</td>'
                      f'<td style="{td}">{r["local"]:03d} {r["nom_local"]}' + (' (local « Existe = Non »)' if r['local_existe'] == 'Non' else '') + '</td>'
                      f'<td style="{td}; white-space: nowrap">{r["type"]}' + (f' · {r["souscat"]}' if r['souscat'] != 'Standard' else '') + '</td>'
                      f'<td style="{td}; white-space: nowrap; color: {GR2}"><span style="display: inline-flex; align-items: center; gap: 5px">{sym(s_, GR2, 13, 2.4)}'
                      + ('disparu · valeurs d\'essai' if essai else ('disparu' if k == 'dis' else lab.replace('Nok · ', ''))) + '</span></td>'
                      + ''.join(f'<td style="{td}; width: 34px; text-align: center">{case()}</td>' for _ in range(3))
                      + f'<td style="{td}; width: 230px"><span style="display: block; height: 20px; border: 1px solid {GR2}"></span></td></tr>')
    th = (''.join(f'<th style="text-align: left; padding: 4px 8px; border-bottom: 2px solid {NOIR}; font-weight: 600">{t}</th>' for t in ['N°', 'Extincteur', 'Local', 'Type', 'Statut encodé'])
          + ''.join(f'<th style="padding: 4px 0; border-bottom: 2px solid {NOIR}; text-align: center">{sym(s, NOIR, 18, 2.6).replace("display: block", "display: inline-block")}</th>' for s in 'VX?')
          + f'<th style="text-align: left; padding: 4px 8px; border-bottom: 2px solid {NOIR}; font-weight: 600">Remarque (majuscules)</th>')
    coin = lambda st: f'<span style="position: absolute; {st}; width: 22px; height: 22px; box-sizing: border-box"></span>'
    coins = (coin(f'left: 14px; top: 14px; border-left: 4px solid {NOIR}; border-top: 4px solid {NOIR}') + coin(f'right: 14px; top: 14px; border-right: 4px solid {NOIR}; border-top: 4px solid {NOIR}')
             + coin(f'left: 14px; bottom: 14px; border-left: 4px solid {NOIR}; border-bottom: 4px solid {NOIR}') + coin(f'right: 14px; bottom: 14px; border-right: 4px solid {NOIR}; border-bottom: 4px solid {NOIR}'))
    ident = 'TOUR-CHJ-A-20261212'
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Tournée extincteurs, CHJ bloc A, feuille à cases</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1366px; height: 768px; box-sizing: border-box; padding: 30px 44px; background: #FFFFFF; color: {NOIR}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px; position: relative">
{coins}
<div style="display: flex; align-items: flex-start; gap: 20px">
<div style="flex: 1"><div style="font-size: 11px; color: {GR2}">MIHA · Sécurité incendie · Extincteurs · lecture seule</div>
<div style="display: flex; align-items: center; gap: 10px; margin-top: 4px">{_svg("tournee", NOIR, NOIR, 32, 1.5)}<h1 style="margin: 0; font-size: 24px; font-weight: 600">Tournée extincteurs · CHJ, bloc A</h1></div>
<p style="margin: 4px 0 0; font-size: 13px">35 fiches à vérifier sur 68 · imprimé le 12/12/2026 · extincteurs lus le 12/12/2026 à 13 h 10 · statuts encodés, pas des verdicts.</p></div>
<div style="width: 370px; border: 2px solid {NOIR}; padding: 8px 12px">
<div style="font-size: 11px; color: {GR2}">Feuille</div><div style="font-size: 18px; font-weight: 700; letter-spacing: .04em">{ident} · page 1</div>
<div style="margin-top: 6px; font-size: 13px; line-height: 24px">Faite le ____ / ____ / ________<br>Par ________________________________</div></div></div>
<div style="margin-top: 10px; padding: 8px 12px; border: 1px solid {NOIR}; display: flex; align-items: center; gap: 18px; font-size: 13px">
<b style="font-weight: 600">Une seule case par ligne :</b>
<span style="display: inline-flex; align-items: center; gap: 6px">{sym("V", NOIR, 16).replace("display: block", "display: inline-block")}présent, sans défaut</span>
<span style="display: inline-flex; align-items: center; gap: 6px">{sym("X", NOIR, 16).replace("display: block", "display: inline-block")}présent, avec un défaut</span>
<span style="display: inline-flex; align-items: center; gap: 6px">{sym("?", NOIR, 16).replace("display: block", "display: inline-block")}introuvable</span>
<span style="color: {GR2}">Croix nette au stylo noir, dans la case.</span></div>
<table style="margin-top: 8px; width: 100%; border-collapse: collapse; font-size: 13px">
<thead><tr>{th}</tr></thead>
<tbody>{corps}</tbody>
</table>
<div style="position: absolute; left: 44px; right: 44px; bottom: 26px; padding-top: 6px; border-top: 1px solid {LIGNE}; font-size: 11px; color: {GR2}; display: flex; gap: 16px">
<span>Ordre : étage, du haut vers le bas, puis local. Suite page suivante.</span><span style="flex: 1"></span><span style="font-weight: 600; color: {NOIR}">{ident} · page 1</span></div>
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

# ------------------------------------------------------------------ écriture et canevas (page « Proposition 4 »)
def main():
    g.K = S
    FICH = [('P4_Accueil.dc.html', liens(p_accueil())),
            ('P4_Animations.dc.html', liens(g.p_animations())),
            ('P4_Pole.dc.html', p_pole()), ('P4_Site.dc.html', p_site('ext')),
            ('P4_Coupe.dc.html', p_coupe(S)), ('P4_CoupeClair.dc.html', p_coupe(C)),
            ('P4_Etage.dc.html', avec(EXT, g.p_etage)), ('P4_EtageFiche.dc.html', avec(EXT, g.p_etage_fiche)), ('P4_Tournee.dc.html', p_tournee()),
            ('P4_PolePlans.dc.html', p_pole(True)), ('P4_SitePlans.dc.html', p_site('plans')), ('P4_PlansCHN.dc.html', p_plans_chn()),
            ('P4_PlansCHJ.dc.html', avec(PLANS, g.p_plans_chj).replace('href="P4_Site.dc.html"', 'href="P4_SitePlans.dc.html"')), ('P4_SiteNonLu.dc.html', p_site('nonlu'))]
    for n, h in FICH:
        assert 'P3_' not in h, n
        ecrire(n, h)
    print('proposition 4 :', len(FICH), 'planches')
    W, GA = 1366, 80
    pos = [['P4_Accueil', 'P4_Animations', 'P4_Pole'], ['P4_Site', 'P4_Coupe', 'P4_CoupeClair'], ['P4_Etage', 'P4_EtageFiche', 'P4_Tournee'],
           ['P4_PolePlans', 'P4_SitePlans', 'P4_PlansCHN'], ['P4_PlansCHJ', 'P4_SiteNonLu']]
    TIT = {'P4_Accueil': 'Accueil · quatre couches (détection à venir)', 'P4_Animations': 'Icônes animées · lance redessinée',
           'P4_Pole': 'Extincteurs · choisir un pôle (Scr_Pole)', 'P4_Site': 'Extincteurs · choisir un site (Scr_Site)',
           'P4_Coupe': 'Coupe de CHJ · symboles V, X, ?', 'P4_CoupeClair': 'Coupe de CHJ · thème clair', 'P4_Etage': 'Étage CHJ/A/S-3 · locaux et extincteurs',
           'P4_EtageFiche': 'Étage CHJ/A/N00 · fiche d\'un extincteur', 'P4_Tournee': 'Tournée · feuille à cases, lisible sur un scan',
           'P4_PolePlans': 'Plans · choisir un pôle', 'P4_SitePlans': 'Plans · choisir un site', 'P4_PlansCHN': 'Plans · CHN par étage, paquets à télécharger (V2)',
           'P4_PlansCHJ': 'Plans · CHJ (dossier sans plan)', 'P4_SiteNonLu': 'Extincteurs · choix du site, non lus'}
    cpath = os.path.join(P, 'canvas.json')
    c = json.load(open(cpath, encoding='utf-8'))
    if not any(p['id'] == 'p4' for p in c['pages']):
        c['pages'].append({'id': 'p4', 'name': 'Proposition 4'})
    for k in list(c['boards']):
        if k.startswith('P4_'): del c['boards'][k]
    ordre = []
    for r, ligne in enumerate(pos):
        for j, nom in enumerate(ligne):
            k = nom + '.dc.html'; ordre.append(k)
            c['boards'][k] = {'x': j * (W + GA), 'y': r * 1008, 'w': W, 'h': 768, 'title': TIT[nom], 'is_interactive': nom not in ('P4_Tournee', 'P4_Animations'), 'page': 'p4'}
    c['order'] = [k for k in c['order'] if not k.startswith('P4_')] + ordre
    for k in list(c['notes']):
        if k.startswith('p4_'): del c['notes'][k]
    XN = 3 * (W + GA)
    c['notes'].update({
        'p4_titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · proposition 4 (retours d\'Anand du 12/12/2026 sur la proposition 3)', 'kind': 'title1', 'maxW': 4258, 'page': 'p4'},
        'p4_spec0': {'x': XN, 'y': 0, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p4', 'text':
            "Navigation :\n- Accueil → couche → Choisissez un pôle (Scr_Pole) → pôle → site (Scr_Site) → coupe ou plans, comme le module Locaux.\n"
            "- Fil d'Ariane : Sécurité incendie › couche › pôle › site › étage ; un clic sur la couche ramène au choix du pôle, sur le pôle au choix du site.\n"
            "- Détection (détecteurs de fumée, centrales) : section pas encore créée, tuile « à venir ».\n- Lance redessinée : raccord, cône, levier de vanne, eau en éventail."},
        'p4_spec1': {'x': XN, 'y': 1008, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p4', 'text':
            "Coupe :\n- Une case = un symbole : ? au moins un disparu (orange plein), X à traiter (expiré ou autre motif), V tout est Ok ; façade nue = aucune fiche.\n"
            "- Les nombres sont dans l'infobulle de la case et dans le panneau de l'étage choisi.\n- Panneau allégé : l'étage choisi, ses trois nombres, l'ouvrir, la tournée ; un lien montre les étages avec un disparu."},
        'p4_spec2': {'x': XN, 'y': 2016, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p4', 'text':
            "Feuille de tournée (à travailler) :\n- Une seule case par ligne : V présent sans défaut, X présent avec un défaut, ? introuvable ; remarque en majuscules.\n"
            "- Repères aux quatre coins, identifiant de feuille en haut et en bas, numéro de ligne et code complet de l'extincteur : une IA peut lire un scan et rattacher chaque case.\n"
            "- MIHA imprime et n'écrit rien : qui lit le scan et où va le résultat reste à décider."},
        'p4_spec3': {'x': XN, 'y': 3024, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p4', 'text':
            "Plans :\n- Par pôle, puis par site.\n- Paquets : télécharger un étage, un bloc ou tout le dossier d'un site.\n"
            "- Mécanisme à valider : le zip que SharePoint fabrique au téléchargement de plusieurs fichiers n'écrit rien ; un flux qui fabriquerait un zip écrirait un fichier, contraire à la lecture seule."},
    })
    c['launch'] = {'view': 'canvas', 'page': 'p4'}
    json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('canevas :', len(c['boards']), 'planches,', [p['name'] for p in c['pages']])

if __name__ == '__main__':
    main()
