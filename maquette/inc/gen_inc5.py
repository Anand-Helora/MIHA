# Proposition 5 de la maquette Sécurité incendie : arbitrage des trois tables TR4 (rounds/INC/TR4/DECISIONS_TR4.md), carte blanche d'Anand du 12/12/2026.
# Reprend gen_inc4 (qui reprend gen_inc3) et remplace ce que les décisions 1 à 14 changent. Les liens P3_ et P4_ deviennent P5_.
import json, os, re
import gen_inc4 as h
import anime, base
from base import D, P, ecrire
from icones import svg as _svg

g = h.g
S, C = g.S, g.C
sym, ech, EXT, PLANS, COUCHE = h.sym, h.ech, h.EXT, h.PLANS, h.COUCHE
def K(): return g.K
def p5(html): return html.replace('P3_', 'P5_').replace('P4_', 'P5_')

# ------------------------------------------------------------------ décision 1 : un seul code ?, X, V (et icônes en 16)
def ech(n, w=28, hh=24, t=16):
    st, coul = h.style_case(n)
    return f'<span style="width: {w}px; height: {hh}px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; {st}">{sym(n, coul, t)}</span>'
h.ech = ech
def mini(n): return ech(n, 22, 20, 16)

_ico = g.ico
def ico(nom, coul, t=16, acc=None, sw=1.5):
    if nom in ('disparu', 'nok', 'ok'):
        return sym({'disparu': '?', 'nok': 'X', 'ok': 'V'}[nom], coul, t, 2.4)
    return _ico(nom, coul, t, acc, sw)
g.ico = ico

_motif = g.motif                      # libellé encodé, gardé pour la feuille (« Statut encodé »)
def motif(r):
    k, lab = _motif(r)
    return k, ('disparu' if k == 'dis' else 'Ok' if k == 'ok' else lab.replace('Nok · ', ''))
g.motif = motif

def badge(kind, txt):
    k_ = K()
    if kind == 'dis':
        return (f'<span style="display: inline-flex; align-items: center; gap: 5px; height: 22px; padding: 0 8px 0 5px; box-sizing: border-box; background: {k_["ChaudFond"]}; '
                f'color: {k_["SurChaud"]}; font-weight: 600; font-size: 13px; white-space: nowrap">{sym("?", k_["SurChaud"], 16)}{txt}</span>')
    n = 'V' if kind == 'ok' else 'X'
    return (f'<span style="display: inline-flex; align-items: center; gap: 5px; height: 22px; padding: 0 8px 0 5px; box-sizing: border-box; border: 1px solid {k_["Bouton"]}; '
            f'color: {k_["Encre"]}; font-size: 13px; white-space: nowrap">{sym(n, k_["Encre"] if n == "X" else k_["Encre2"], 16)}{txt}</span>')
g.badge = badge

def resume_html(rs):
    k_ = K(); d, ne, na, ok = g.resume(rs); nk = ne + na; p = []
    if d: p.append(f'<span style="display: inline-flex; align-items: center; gap: 5px">{mini("?")}<b style="font-weight: 600">{d}</b></span>')
    if nk:
        t = (f'{nk} expiré{"s" if nk > 1 else ""}' if ne == nk else f'{nk}, dont {ne} expiré{"s" if ne > 1 else ""}' if ne else f'{nk} en défaut')
        p.append(f'<span style="display: inline-flex; align-items: center; gap: 5px">{mini("X")}{t}</span>')
    if ok: p.append(f'<span style="display: inline-flex; align-items: center; gap: 5px; color: {k_["Encre2"]}">{mini("V")}{ok}</span>')
    return '<span style="display: inline-flex; align-items: center; gap: 12px">' + ''.join(p) + '</span>'
g.resume_html = resume_html

# ------------------------------------------------------------------ coupe : décisions 2, 3, 6, 7, 8
def cases():
    k_ = K(); G = g.G; P_, R, T, X0, H0 = G['P'], G['R'], G['T0'], G['X0'], G['H0']
    out = ''
    for i, b in enumerate(g.BLOCS):
        for e in b['Niveaux']:
            r = g.IDX[(b['Bloc'], e)]; rg = g.rang(e); demi = rg != int(rg)
            x = g.CL + X0 + i * P_ + 3; y = g.CT + T + (H0 - int(rg // 1)) * R + 1
            w_, h_ = P_ - 6, (R // 2 - 2 if demi else R - 2)
            lab = f'CHJ/{b["Bloc"]}/{e}'; ex = r['extincteurs']; sel = (b['Bloc'], e) == g.SEL
            if not ex:
                nl = r['locaux']
                info = f'{lab} ({g.humain(e)}) : état inconnu, aucune fiche d\'extincteur · ' + ('aucun local existant compté' if not nl else f'{nl} locaux existants')
                out += f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px"></a>'
                continue
            nok = ex['nok_expire'] + ex['nok_autre']; n = h.nature(ex); essai = (b['Bloc'], e) == ('A', 'N08')
            q = lambda v, s1, s2: f'1 {s1}' if v == 1 else f'{v} {s2}'
            parts = ([q(ex['disparu'], 'disparu', 'disparus')] if ex['disparu'] else []) + (
                [f'{nok} en défaut' + (f', dont {ex["nok_expire"]} expiré{"s" if ex["nok_expire"] > 1 else ""}' if ex['nok_expire'] else '')] if nok else []) + (
                [f'{ex["ok"]} Ok'] if ex['ok'] else [])
            av = nok + ex['disparu']
            info = (f'{lab} ({g.humain(e)}) : {q(ex["total"], "fiche", "fiches")}, ' + ('toutes Ok' if not av else f'{av} à vérifier : ' + ' · '.join(parts))
                    + (' · dont 1 disparu aux valeurs d\'essai' if essai else '') + ('. Étage choisi' if sel else ''))
            assert ' 0 ' not in info
            st, coul = h.style_case(n)
            if sel: st = st.split('; border')[0] + f'; border: 2px solid {k_["Encre"]}'
            if n == '?':
                assert ex['disparu'] <= 9
                corps = (f'<span style="display: inline-flex; align-items: center; gap: 1px">{sym("?", coul, 16)}'
                         f'<b style="font-size: 13px; line-height: 13px; font-weight: 600; color: {coul}">{ex["disparu"]}</b></span>')
            else:
                corps = sym(n, coul, 16)
            marque = (f'<span style="position: absolute; left: 1px; top: -1px; font-size: 11px; font-weight: 600; line-height: 12px; color: {coul}">*</span>' if essai else '')
            out += (f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px; box-sizing: border-box; {st}; '
                    f'display: flex; align-items: center; justify-content: center; text-decoration: none">{corps}{marque}</a>')
    return out

def coupe(sel_txt=True):
    k_ = K(); G = g.G; svg, SOL, x1 = g.coupe_svg(k_['sombre'])
    out = f'<div style="position: absolute; left: {g.CL}px; top: {g.CT}px; width: 986px; height: 460px">{svg}</div>'
    sb, se = g.SEL
    for j in range(G['H0'] - G['L0'] + 1):
        rg = G['H0'] - j; code = 'S' + str(rg) if rg < 0 else f'N{rg:02d}'; sel = code == se
        out += (f'<span style="position: absolute; left: {g.CL + G["X0"] - 50}px; top: {g.CT + G["T0"] + j * G["R"]}px; width: 40px; height: {G["R"]}px; display: flex; align-items: center; '
                f'justify-content: flex-end; font-size: {13 if sel else 11}px; font-weight: {700 if sel else 400}; color: {k_["Encre"] if sel else k_["Encre2"]}">{code}</span>')
    yb = g.CT + G['T0'] + (G['H0'] - G['L0'] + 1) * G['R'] + 12
    for i, b in enumerate(g.BLOCS):
        sans = not any(g.IDX[(b['Bloc'], e)]['extincteurs'] for e in b['Niveaux']); sel = b['Bloc'] == sb
        out += (f'<span style="position: absolute; left: {g.CL + G["X0"] + i * G["P"]}px; top: {yb}px; width: {G["P"]}px; text-align: center; font-size: {13 if sel else 11}px; line-height: 14px; '
                f'font-weight: {700 if sel else 600}; color: {k_["Encre2"] if sans else k_["Encre"]}' + (f'; text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 2px' if sel else '')
                + f'">{b["Bloc"]}</span>')
    out += f'<span style="position: absolute; left: {g.CL + x1 + 14}px; top: {g.CT + SOL - 16}px; font-size: 11px; color: {k_["Encre2"]}">sol</span>'
    return out + cases()

def legende():
    k_ = K()
    e = lambda s, t: f'<span style="display: inline-flex; align-items: center; gap: 7px">{s}{t}</span>'
    st, coul = h.style_case('X'); choisi = st.split('; border')[0] + f'; border: 2px solid {k_["Encre"]}'
    return (f'<div style="position: absolute; left: 72px; top: 672px; width: 990px; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: {k_["Encre2"]}">'
            + e(ech('?').replace(sym('?', h.style_case('?')[1], 16), f'<span style="display: inline-flex; align-items: center; gap: 1px">{sym("?", h.style_case("?")[1], 16)}<b style="font-size: 13px; color: {h.style_case("?")[1]}">2</b></span>'), 'au moins un disparu, et combien')
            + e(ech('X'), 'en défaut : expiré ou autre motif') + e(ech('V'), 'tout est Ok')
            + e(f'<span style="width: 28px; height: 24px; background: {"#4D6C6E" if k_["sombre"] else "#B7C7C9"}"></span>', 'façade nue : état inconnu, aucune fiche')
            + e(f'<span style="width: 28px; height: 24px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center; {choisi}">{sym("X", coul, 16)}</span>', 'étage choisi, nommé en gras sur les axes')
            + f'<span style="width: 100%">* A/N08 : le disparu est la fiche aux valeurs d\'essai {g.ESSAI}, comptée. Fiches dans 11 blocs sur 23 ; les 12 autres : état inconnu. '
              f'Coupe schématique, sans échelle ; le détail d\'une case est dans son infobulle.</span></div>')

def filtres():
    k_ = K()
    return (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 4px; align-items: center">'
            + g.ico('filtre', k_['Encre2'], 16, k_['Encre2']) + h.chip_s(None, 'Tout', True) + h.chip_s('?', f'Disparus · {g.DIS}, dont 1 d\'essai')
            + h.chip_s('X', f'Expirés · {g.NE}') + h.chip_s('X', f'Autre motif · {g.NA}') + h.chip_s('V', f'Ok · {g.OK}')
            + g.chip('Modifiées après le 10/06 · 3, dont 1 d\'essai', icone='date', coul=k_['Encre2']) + '</div>')

def pan_coupe():
    k_ = K(); r = g.IDX[g.SEL]; e = r['extincteurs']; nk = e['nok_expire'] + e['nok_autre']
    assert e['disparu'] + nk + e['ok'] == e['total'] == 19 and nk + e['disparu'] == 15
    def l(n, v, t):
        return (f'<div style="display: flex; align-items: center; gap: 12px; padding: 7px 0; border-top: 1px solid {k_["Trait"]}">{ech(n)}'
                f'<b style="width: 26px; font-size: 18px; font-weight: 600; text-align: right">{v}</b><span style="font-size: 13px; color: {k_["Encre2"]}">{t}</span></div>')
    corps = (f'<div style="font-size: 13px; color: {k_["Encre2"]}">Étage choisi</div>'
             f'<div style="display: flex; align-items: baseline; gap: 8px; margin: 2px 0 10px"><b style="font-size: 24px; font-weight: 600">A/S-3</b>'
             f'<span style="font-size: 13px; color: {k_["Encre2"]}">{g.humain("S-3")} · 15 à vérifier</span></div>'
             + l('?', e['disparu'], 'disparus') + l('X', nk, f'en défaut, dont {e["nok_expire"]} expirés') + l('V', e['ok'], 'Ok')
             + f'<p style="margin: 8px 0 10px; font-size: 13px; line-height: 18px; color: {k_["Encre2"]}">{e["total"]} fiches dans 7 des 33 locaux de l\'étage.</p>'
             + f'<a href="#" style="display: flex; align-items: center; gap: 8px; margin-bottom: 14px; font-size: 13px; text-decoration: none">{g.ico("filtre", k_["AccentTexte"], 16, k_["AccentTexte"])}'
               f'<span>Montrer les 10 étages avec un disparu</span></a>'
             + g.btn('Ouvrir l\'étage', 'P5_Etage.dc.html', True, 'etage', w=242)
             + f'<div style="margin-top: 14px; font-size: 13px; color: {k_["Encre2"]}">Tournée à imprimer · fiches à vérifier</div>'
             f'<div style="margin-top: 6px; display: flex; gap: 6px">{g.btn("cet étage · 15", "P5_Tournee.dc.html", w=118)}{g.btn("bloc A · 35", "P5_Tournee.dc.html", w=118)}</div>'
             f'<a href="P5_Tournee.dc.html" style="display: inline-block; margin-top: 8px; font-size: 13px; text-decoration: none">bloc A, toutes les fiches · 68</a>')
    return g.panneau(1074, 140, 276, 578, corps, 'Étage choisi')

def p_coupe(theme):
    g.cases, g.legende, g.filtres, g.pan_coupe, g.coupe = cases, legende, filtres, pan_coupe, coupe
    out = h.avec(EXT, g.p_coupe, theme)
    a = f'{g.ATR} à traiter sur {g.TOT} fiches, dont 1 aux valeurs d\'essai'
    assert out.count(a) == 1
    return out.replace(a, f'{g.ATR} à vérifier sur {g.TOT} fiches, dont 1 aux valeurs d\'essai · fiches dans 11 blocs sur 23')

# ------------------------------------------------------------------ étage et fiche : décision 1
def p_etage():
    out = h.avec(EXT, g.p_etage)
    assert out.count('dont 15 à traiter') == 1
    return out.replace('dont 15 à traiter', 'dont 15 à vérifier')
def p_etage_fiche(): return h.avec(EXT, g.p_etage_fiche)

# ------------------------------------------------------------------ pôle et site : décisions 3, 4, 5
LOC = {'CHJ': 4426, 'CHN': 1436, 'CON': 1420, 'CHL': 1009, 'KEN': 892, 'CHW': 719, 'CHT': 517, 'HDN': 0}   # DONNEES_MAQUETTE l.5-8, comptés le 12/12/2026 à 00 h
assert sum(v for k, v in LOC.items() if k != 'CHJ') == 5993
AVEC = {'PO1': 8, 'PO2': 6, 'PO3': 5, 'PO4': 2, 'PO5': 2, 'PO6': 0, 'PO7': 0, 'HEL': 0}                     # DONNEES_REELLES l.100-104
def blocs_txt(c, ns):
    n = AVEC[c]
    return 'aucun bloc encodé : pas de coupe' if n == 0 else 'tous avec blocs encodés' if n == ns else f'{n} avec blocs encodés'   # Scr_Pole l.118
def inconnu(k_, suite=' · aucune fiche lue'):
    return f'<span style="color: {k_["Encre"]}"><b style="font-weight: 600">État inconnu</b>{suite}</span>'

def p_pole(mode='ext'):
    k_ = K(); plans = mode == 'plans'; couche = PLANS if plans else EXT
    rows = ''
    for c, nom, num, ns in h.POLES:
        if plans:
            l2 = f'<span style="color: {k_["Encre"] if c in h.PLANS_POLE else k_["Encre2"]}">{h.PLANS_POLE.get(c, "aucun dossier Évacuation connu")}</span>'
        elif mode == 'nonlu':
            l2 = f'<span style="color: {k_["Encre2"]}">extincteurs non lus</span>'
        elif c == 'PO1':
            l2 = f'<span style="color: {k_["Encre"]}">{g.TOT} fiches d\'extincteurs, toutes à CHJ</span> · ' + inconnu(k_, ' sur 7 sites')
        else:
            l2 = inconnu(k_)
        txt = re.sub('<[^>]+>', '', l2)
        rows += (f'<a href="{"P5_SitePlans.dc.html" if plans else "P5_SiteNonLu.dc.html" if mode == "nonlu" else "P5_Site.dc.html"}" aria-label="{nom}, {num}, {ns} site{"s" if ns > 1 else ""}, {blocs_txt(c, ns)} : {txt}" '
                 f'style="position: relative; display: block; height: 72px; border-top: 1px solid {k_["Ligne"]}; color: {k_["Encre"]}; text-decoration: none">'
                 f'<img src="{h.PICTOS[c]}" alt="" width="48" height="48" style="position: absolute; left: 16px; top: 12px">'
                 f'<span style="position: absolute; left: 80px; top: 12px; font-size: 18px; line-height: 26px; font-weight: 600">{nom}</span>'
                 f'<span style="position: absolute; left: 80px; top: 40px; font-size: 13px; color: {k_["Encre2"]}">{num}</span>'
                 f'<span style="position: absolute; left: 416px; top: 13px; font-size: 15px">{ns} site{"s" if ns > 1 else ""}'
                 f'<span style="font-size: 13px; color: {k_["Encre2"]}"> · {blocs_txt(c, ns)}</span></span>'
                 f'<span style="position: absolute; left: 416px; top: 40px; font-size: 13px">{l2}</span>'
                 f'<span style="position: absolute; left: 886px; top: 28px">{g.ico("suivant", k_["Encre2"], 16)}</span></a>')
    liste = f'<nav aria-label="Pôles" style="position: absolute; left: 88px; top: 160px; width: 922px; border-bottom: 1px solid {k_["Ligne"]}">{rows}</nav>'
    titre = (f'<h1 style="position: absolute; left: 88px; top: 96px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">Choisissez un pôle</h1>'
             f'<p style="position: absolute; left: 88px; top: 132px; margin: 0; font-size: 13px; color: {k_["Encre2"]}">Le site se choisit à l\'écran suivant ; il reste choisi quand vous changez de métier.</p>')
    if mode == 'ext':
        titre += (f'<div style="position: absolute; right: 356px; top: 104px; display: flex; align-items: center; gap: 8px; font-size: 13px">{g.ico("extincteur", k_["Encre2"], 16)}'
                  f'<span>Fiches d\'extincteurs : <b style="font-weight: 600">1 site sur 103</b> ; ailleurs, l\'état est inconnu</span></div>')
    elif mode == 'nonlu':
        titre += (f'<div role="alert" style="position: absolute; right: 356px; top: 98px; display: flex; align-items: center; gap: 12px; font-size: 13px; color: {k_["Encre2"]}">'
                  f'Un pôle sans chiffre n\'est pas un pôle sans fiche.{g.btn("Réessayer", "#", True, "actualiser")}</div>')
    desc = ('Les dossiers Évacuation de la Documentation, par pôle puis par site. MIHA les liste et les ouvre ; il ne les modifie pas.' if plans else
            'Les fiches d\'extincteurs, par pôle puis par site, sur la coupe des bâtiments. La liste n\'est pas lue : MIHA ne montre aucun chiffre tant qu\'elle ne l\'est pas.' if mode == 'nonlu' else
            'Les fiches d\'extincteurs, par pôle puis par site, sur la coupe des bâtiments. Seul CHJ a des fiches ; ailleurs, l\'état est inconnu : aucune fiche n\'est encodée.')
    aside = (f'<aside aria-label="Métier" style="position: absolute; left: 1042px; top: 86px; width: 324px; height: 682px; box-sizing: border-box; padding: 22px 20px; '
             f'background: {k_["Surface"]}; border-left: 1px solid {k_["Trait"]}">'
             f'<div style="display: flex; align-items: center; gap: 10px">{anime.emblème("#E4EEEE" if k_["sombre"] else "#0F2A2F", k_["Chaud"], 20)}'
             f'<b style="font-size: 18px; font-weight: 600">Sécurité incendie</b></div>'
             f'<div style="margin-top: 16px; display: flex; align-items: center; gap: 14px">{anime.svg("plan" if plans else "extincteur", k_["Encre2"], k_["AccentTexte"], 48, .2, "asi")}'
             f'<b style="font-size: 15px; font-weight: 600">{couche[0]}</b></div>'
             f'<p style="margin: 14px 0 0; font-size: 13px; line-height: 19px; color: {k_["Encre2"]}">{desc}</p>'
             f'<p style="margin: 12px 0 0; font-size: 13px; line-height: 19px; color: {k_["Encre2"]}">Lecture seule : MIHA consulte, n\'écrit rien.</p>'
             f'<a href="P5_Accueil.dc.html" style="position: absolute; left: 20px; bottom: 22px; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; text-decoration: none">'
             f'<span style="display: inline-block; transform: scaleX(-1)">{g.ico("suivant", k_["AccentTexte"], 16)}</span>Changer de couche</a></aside>')
    b = {'plans': g.bande('Plans : dossiers constatés le 12/12/2026, hors MIHA', 'pôles et sites lus à l\'ouverture de MIHA', 'dossier'),
         'ext': g.bande('Extincteurs : ' + g.LU_COUPE, 'pôles et sites lus à l\'ouverture de MIHA', 'liste'),
         'nonlu': g.bande('Extincteurs non lus', 'la lecture de la liste a échoué · pôles et sites lus à l\'ouverture de MIHA', alerte=True)}[mode]
    COUCHE[:] = [couche[0], couche[1]]
    try:
        out = g.page('Choix du pôle, ' + couche[0] + (', non lus' if mode == 'nonlu' else ''), g.chrome(h.fil()) + '\n' + b + titre + liste + aside)
    finally:
        COUCHE[:] = [None, None]
    return p5(out.replace(f'<span style="color: #B9CCCD; text-decoration: none">{couche[0]}</span>', f'<span style="color: #FFFFFF; font-weight: 600">{couche[0]}</span>'))

def tuile_site(i, s, mode):
    k_ = K(); c, nom, ville, bl = s
    blocs = sorted(({'Bloc': b, 'RangMin': a, 'RangMax': z} for b, (a, z) in bl.items()), key=lambda x: x['Bloc'].lower())
    lo, hi = min(v[0] for v in bl.values()), max(v[1] for v in bl.values())
    l2 = (f'{len(bl)} bloc{"s" if len(bl) > 1 else ""} · ' + (h.code(lo) if lo == hi else f'de {h.code(lo)} à {h.code(hi)}')
          + (f' · {g.nb(LOC[c])} locaux' if LOC[c] else ' · aucun local compté'))
    x = 88 + (i % 4) * 316; y = 160 + (i // 4) * 272
    if mode == 'plans':
        n, t = h.PLANS_SITE.get(c, (None, 'aucun dossier Évacuation connu'))
        bas = (f'<span style="display: inline-flex; align-items: center; gap: 8px">{g.ico("pdf_plan" if n else ("dossier_vide" if c in h.PLANS_SITE else "dossier"), k_["Encre2"], 16, k_["Encre2"])}'
               f'<span style="color: {k_["Encre"] if n else k_["Encre2"]}">{t}</span></span>')
        href = 'P5_PlansCHN.dc.html' if c == 'CHN' else ('P5_PlansCHJ.dc.html' if c == 'CHJ' else '#')
    elif mode == 'nonlu':
        bas = f'<span style="color: {k_["Encre2"]}">extincteurs non lus</span>'; href = 'P5_Coupe.dc.html' if c == 'CHJ' else '#'
    elif c == 'CHJ':
        bas = (f'<span style="display: inline-flex; align-items: center; gap: 12px">' + ''.join(
            f'<span style="display: inline-flex; align-items: center; gap: 5px">{mini(n)}<b style="font-weight: 600">{v}</b></span>'
            for n, v in (('?', g.DIS), ('X', g.NOK), ('V', g.OK))) + f'<span style="color: {k_["Encre2"]}">sur {g.TOT}</span></span>')
        href = 'P5_Coupe.dc.html'
    else:
        bas = inconnu(k_); href = '#'
    etat = re.sub(' +', ' ', re.sub('<[^>]+>', ' ', bas)).strip()
    return (f'<a href="{href}" aria-label="{nom}, {ville}, {c}, {l2} : {etat}" style="position: absolute; left: {x}px; top: {y}px; width: 300px; height: 256px; box-sizing: border-box; '
            f'padding: 16px; background: {k_["Surface"]}; border: 1px solid {k_["Trait"]}; color: {k_["Encre"]}; text-decoration: none; display: flex; flex-direction: column">'
            f'<span style="height: 120px; display: block">{g.silhouette(blocs, k_["sombre"], 267, 120)}</span>'
            f'<span style="margin-top: 12px; font-size: 18px; line-height: 24px; font-weight: 600">{nom}</span>'
            f'<span style="margin-top: 2px; font-size: 13px; color: {k_["Encre2"]}">{ville} · {c}</span>'
            f'<span style="margin-top: 2px; font-size: 13px; color: {k_["Encre2"]}; white-space: nowrap">{l2}</span>'
            f'<span style="margin-top: auto; font-size: 13px">{bas}</span></a>')

def p_site(mode='ext'):
    k_ = K(); couche = PLANS if mode == 'plans' else EXT
    sous = {'ext': '8 sites · fiches d\'extincteurs à CHJ seulement, dont 1 disparu aux valeurs d\'essai ; sur les 7 autres sites, l\'état est inconnu',
            'nonlu': '8 sites · extincteurs non lus : aucun chiffre d\'extincteur',
            'plans': '8 sites · dossiers Évacuation : CHN, CHW ; CHJ sans plan'}[mode]
    titre = (f'<h1 style="position: absolute; left: 88px; top: 96px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">Pôle hospitalier</h1>'
             f'<p style="position: absolute; left: 88px; top: 132px; margin: 0; font-size: 13px; color: {k_["Encre2"]}">{sous}</p>')
    b = {'ext': g.bande('Extincteurs : fiches créées le 10/06/2026, date de la visite non encodée', g.LU_COUPE + ' · locaux ' + g.COMPTE, 'liste'),
         'nonlu': g.bande('Extincteurs non lus', 'la lecture de la liste a échoué · sites lus à l\'ouverture', alerte=True),
         'plans': g.bande('Plans : dossiers constatés le 12/12/2026, hors MIHA', 'locaux ' + g.COMPTE + ' · sites lus à l\'ouverture', 'dossier')}[mode]
    extra = ''
    if mode == 'nonlu':
        extra = (f'<div role="alert" style="position: absolute; left: 790px; top: 100px; display: flex; align-items: center; gap: 12px; font-size: 13px; color: {k_["Encre2"]}">'
                 f'Un site sans chiffre n\'est pas un site sans fiche.{g.btn("Réessayer", "#", True, "actualiser")}</div>')
    COUCHE[:] = [couche[0], couche[1]]
    try:
        out = g.page('Choix du site, ' + couche[0] + (', non lus' if mode == 'nonlu' else ''),
                     g.chrome(h.fil(('Pôle hospitalier', None))) + '\n' + b + titre + extra + ''.join(tuile_site(i, s, mode) for i, s in enumerate(h.SITES)))
    finally:
        COUCHE[:] = [None, None]
    out = out.replace('href="P4_Pole.dc.html"', 'href="P5_PoleNonLu.dc.html"') if mode == 'nonlu' else out
    return p5(out)

# ------------------------------------------------------------------ accueil : décisions 1, 12, 13
def p_accueil(nonlu=False):
    g.K = S
    m = lambda n, v, t: f'<span style="display: inline-flex; align-items: center; gap: 5px; white-space: nowrap">{mini(n)}{v} {t}</span>'
    lsym = f'<span style="display: flex; flex-wrap: wrap; gap: 6px 12px">{m("?", g.DIS, "disparus, dont 1 d&#39;essai")}{m("X", g.NOK, "en défaut")}{m("V", g.OK, "Ok")}</span>'
    ext = (g.tuile_couche(0, 'extincteur', ['La liste des extincteurs n\'a pas pu être lue.', 'Un chiffre absent n\'est pas « aucune fiche ».', 'Par pôle, puis par site'],
                          'Réessayer', '#', 'non lus') if nonlu else
           g.tuile_couche(0, 'extincteur', [f'{g.TOT} fiches, à CHJ seulement ; ailleurs, état inconnu', lsym, 'Par pôle, puis par site'], 'Choisir un pôle', 'P5_Pole.dc.html'))
    tu = (ext
          + g.tuile_couche(1, 'plan', ['Dossiers connus : CHN, CHW, Pôle 5 (Péronnes, Régie)', 'CHJ : dossier sans plan (constaté hors MIHA)',
                                        'Par pôle, puis par site ; dossiers à ouvrir dans SharePoint pour télécharger'], 'Choisir un pôle', 'P5_PolePlans.dc.html')
          + g.tuile_couche(2, 'hydrant', ['HEL-Hydrants : 2 fiches d\'essai', 'Dévidoirs et lances : emplacement et type à ajouter à HEL-Hydrants (proposé)'],
                           'Rien à consulter pour l\'instant', None, 'aucune donnée réelle')
          + g.tuile_couche(3, 'detecteur', ['Détecteurs de fumée et centrales incendie : un chantier à part, pas encore ouvert.'], 'Pas encore créée', None, 'section à venir'))
    loc = (f'<section aria-label="Locaux" style="position: absolute; left: 72px; top: 556px; width: 1276px; height: 92px; box-sizing: border-box; padding: 0 20px; '
           f'background: {S["Surface"]}; border: 1px solid {S["Trait"]}; display: flex; align-items: center; gap: 18px">'
           f'<span style="display: flex; gap: 8px">{g.pastille("rf", 40)}{g.pastille("produits", 40)}{g.pastille("rx", 40)}</span>'
           f'<div style="flex: 1; min-width: 0"><h2 style="margin: 0; font-size: 15px; line-height: 20px; font-weight: 600">Locaux : degré RF, produits dangereux, RX</h2>'
           f'<p style="margin: 3px 0 0; font-size: 13px; line-height: 18px; color: {S["Encre2"]}">Toujours consultables, étage par étage, depuis la coupe d\'un site. '
           f'CHJ : 67 locaux RF sur 2 étages, dont 2 fiches de test connues ; produits dangereux et RX : aucun « Oui » hors fiches de test.</p></div>'
           f'{g.lien("coupe", "Choisir un pôle", "P5_Pole.dc.html")}</section>')
    note = (f'<p style="position: absolute; left: 72px; top: 664px; width: 1276px; margin: 0; font-size: 13px; line-height: 18px; color: {S["Encre2"]}">'
            f'Les icônes se dessinent à l\'ouverture, bougent pendant 5 secondes au plus, puis restent sur le dessin complet ; « réduire les animations » du poste les fige d\'emblée.</p>')
    h.COUCHE[:] = [None, None]
    b = (g.bande('Extincteurs non lus', 'la lecture de la liste a échoué · plans constatés le 12/12/2026, hors MIHA', alerte=True) if nonlu else
         g.bande('Sécurité incendie : en lecture seule', f'extincteurs {g.LU_COUPE} · plans constatés le 12/12/2026, hors MIHA', 'liste'))
    return p5(g.page('Sécurité incendie, accueil' + (', extincteurs non lus' if nonlu else ''), g.chrome(h.fil()) + '\n' + b
                     + g.h1('Sécurité incendie', 'choisissez ce que vous voulez consulter ; le pôle et le site se choisissent ensuite', 'flamme') + tu + loc + note))

# ------------------------------------------------------------------ plans de CHN : décision 10, rien que ce qui est documenté
def p_plans_chn():
    k_ = S; g.K = S
    from collections import Counter
    cnt = Counter(f['bloc'] for f in g.CHN); ordb = ['A', 'B', 'S', 'D', 'C', 'E']
    assert sum(cnt.values()) == 68 and cnt['A'] == 30
    nav = (f'<nav aria-label="Blocs" style="position: absolute; left: 72px; top: 140px; width: 220px; height: 578px; background: {k_["Surface"]}; border: 1px solid {k_["Trait"]}; box-sizing: border-box; padding: 10px 0">'
           + ''.join(f'<a href="#" style="display: flex; align-items: center; gap: 10px; height: 36px; padding: 0 14px; color: {k_["Encre"]}; text-decoration: none; font-size: 13px; '
                     f'{"background: " + k_["Actif"] + "; box-shadow: inset 3px 0 0 " + k_["AccentTexte"] if b == "A" else ""}">{g.ico("dossier", k_["Encre2"], 16, k_["Encre2"])}<span style="flex: 1">Bloc {b}</span>'
                     f'<span style="color: {k_["Encre2"]}">{cnt[b]}</span></a>' for b in ordb)
           + f'<div style="display: flex; justify-content: space-between; padding: 8px 14px 0; margin-top: 6px; border-top: 1px solid {k_["Trait"]}; font-size: 13px"><span>Tous</span><b style="font-weight: 600">{len(g.CHN)} PDF</b></div>'
           + f'<p style="margin: 10px 14px 0; font-size: 13px; line-height: 18px; color: {k_["Encre2"]}">Le bloc S est rangé en dossiers d\'étage ; les autres, en un dossier par bloc.</p></nav>')
    corps = ''
    for e in g.ORD_CHN:
        fs = sorted(g.GR[e], key=lambda f: (0 if f['nom'].startswith('CHN') else 1, int(re.search(r'vue ?(\d)', f['nom']).group(1)))); ouvert = e == '+4'
        series = len({f['nom'].split('-')[0][:8] for f in fs})
        corps += (f'<a href="#" aria-expanded="{"true" if ouvert else "false"}" style="display: flex; align-items: center; gap: 10px; height: 34px; padding: 0 12px; border-top: 1px solid {k_["Trait"]}; '
                  f'font-size: 13px; color: {k_["Encre"]}; text-decoration: none; {"background: " + k_["Actif"] if ouvert else ""}">'
                  f'<span style="display: inline-block; {"transform: rotate(90deg)" if ouvert else ""}">{g.ico("suivant", k_["Encre2"], 16)}</span>'
                  f'<b style="width: 70px; font-weight: 600">Étage {e}</b><span style="color: {k_["Encre2"]}">{len(fs)} PDF' + (f' · {series} séries de noms' if series > 1 else '') + '</span></a>')
        if ouvert:
            corps += ''.join(f'<a href="#" aria-label="Ouvrir {f["nom"]} dans SharePoint" style="display: flex; align-items: center; gap: 12px; height: 32px; padding: 0 12px 0 40px; border-top: 1px solid {k_["Ligne"]}; '
                             f'color: {k_["Encre"]}; text-decoration: none; font-size: 13px">{g.ico("pdf_plan", k_["Encre"], 16)}<span style="flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{f["nom"]}</span>'
                             f'<span style="width: 60px; color: {k_["Encre2"]}; font-size: 13px; text-align: right">{f["ko"]} Ko</span>{g.ico("lien", k_["AccentTexte"], 16)}</a>' for f in fs)
    gal = (f'<section aria-label="Plans du bloc A par étage" style="position: absolute; left: 304px; top: 140px; width: 758px; height: 578px; background: {k_["Surface"]}; border: 1px solid {k_["Trait"]}; '
           f'box-sizing: border-box; padding-top: 12px; overflow: hidden">'
           f'<div style="padding: 0 12px 6px; display: flex; align-items: center; gap: 10px"><b style="font-size: 15px; font-weight: 600">Bloc A · 30 PDF · 7 étages</b>'
           f'<span style="flex: 1"></span>{g.btn("Ouvrir le dossier du bloc A", "#", False, "lien")}</div>'
           f'<p style="margin: 0 12px 8px; font-size: 13px; color: {k_["Encre2"]}">Étage lu dans le nom du fichier ; déposés le 11/12/2024 ; date des plans inconnue. '
           f'Deux séries de noms pour les mêmes vues : doublons possibles.</p>{corps}</section>')
    pan = g.panneau(1074, 140, 276, 578, g.titre('Dossier du site', None, None, 15)
                    + g.cle('Emplacement', '… › 00 - Documentation › Pôle 1 › CHN › 09 - Evacuation', 'dossier', 120)
                    + g.cle('Fichiers', '68 PDF, lus le 12/12/2026', 'pdf_plan', 120) + g.cle('Date des plans', g.gris('inconnue'), 'date', 120)
                    + f'<div style="margin-top: 14px">{g.btn("Ouvrir le dossier du site", "#", True, "lien", w=242)}</div>'
                    + f'<h3 style="margin: 16px 0 6px; display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600">{g.ico("telecharger", k_["Encre"], 16)}Pour télécharger un paquet</h3>'
                    + f'<p style="margin: 0; font-size: 13px; line-height: 18px; color: {k_["Encre2"]}">Dans SharePoint, choisir le dossier ou les fichiers, puis Télécharger : '
                      f'SharePoint en fait un fichier zip. MIHA n\'écrit rien. Un étage n\'est un dossier qu\'au bloc S ; ailleurs, ses PDF s\'ouvrent un par un.</p>', 'Dossier du site')
    COUCHE[:] = list(PLANS)
    try:
        out = g.page('Plans d\'évacuation de CHN', g.chrome(h.fil(g.FIL_PO1, ('CHN', None))) + '\n'
                     + g.bande('Plans, deuxième version (V2) : liste lue par un flux · 68 PDF lus le 12/12/2026', 'fichiers déposés le 11/12/2024 · date des plans inconnue', 'pdf_plan')
                     + g.h1('Plans d\'évacuation · CHN (V2)', 'PDF par bloc et par étage ; pour télécharger, ouvrir le dossier dans SharePoint', 'plan') + nav + gal + pan)
    finally:
        COUCHE[:] = [None, None]
    return p5(out.replace('href="P4_Site.dc.html"', 'href="P5_SitePlans.dc.html"'))

# ------------------------------------------------------------------ feuille de tournée : décision 9
NOIR, GR2, LIGNE = g.NOIR, g.GR2, g.LIGNE
IDENT = 'TOUR-CHJ-A-VERIF-20261212-1310'
DEF = ['Expiré', 'Percuté', 'Coup', 'Benor illisible', 'Cartouche illisible']
COLS = [30, 196, 168, 90, 170, 56, 56, 72, 46, 50, 46, 56, 64]
RH, FH, HMAX = 34, 26, 392
def statut_mots(r):
    k, lab = _motif(r)
    return 'Disparu · valeurs d\'essai' if r['titre'] == g.ESSAI else lab

def pages_tournee(etages=None, toutes=False):
    pages = [[]]; haut = 0; n = 0
    for e in (etages or g.ORDRE_ET):
        tous = [r for r in g.BLA if r['etage'] == e]; at = sorted([r for r in tous if toutes or r['statut'] != 'Ok'], key=lambda r: (r['local'], r['code']))
        nok = len(tous) - len(at)
        head = (e, len(tous), len(at), nok)
        if haut + FH + (RH if at else 0) > HMAX: pages.append([]); haut = 0
        pages[-1].append(('h', head, False)); haut += FH
        for r in at:
            if haut + RH > HMAX:
                pages.append([('h', head, True)]); haut = FH
            n += 1; pages[-1].append(('r', r, n)); haut += RH
    assert n == (68 if toutes else 15 if etages == ['S-3'] else 35)
    return pages

def case(t=22, c=NOIR): return f'<span style="display: inline-block; width: {t}px; height: {t}px; box-sizing: border-box; border: 2px solid {c}; vertical-align: middle"></span>'
def p_tournee():
    pages = pages_tournee(); N = len(pages)
    td = f'border-bottom: 1px solid {LIGNE}; padding: 0 6px; height: {RH}px; box-sizing: border-box; line-height: 15px'
    grp = lambda i: 'border-left: 2px solid ' + NOIR if i == 5 else ('border-right: 2px solid ' + NOIR if i == 7 else '')
    def cases_ligne(trouve=False):
        out = ''
        for i in range(5, 13):
            vide = trouve and i == 7
            out += f'<td style="{td}; width: {COLS[i]}px; padding: 0; text-align: center; {grp(i)}">{"" if vide else case(22)}</td>'
        return out
    corps = ''
    for kind, x, y in pages[0]:
        if kind == 'h':
            e, nt, na, nok = x
            reste = (f'{nt} fiches, toutes Ok à l\'encodage, non imprimées (portée : à vérifier)' if not na else
                     f'{nt} fiche{"s" if nt > 1 else ""} : {na} à vérifier' + (f' ; {nok} Ok à l\'encodage, non imprimée{"s" if nok > 1 else ""}' if nok else ''))
            corps += (f'<tr><td colspan="14" style="padding: 6px 6px 2px; height: {FH}px; box-sizing: border-box; border-bottom: 2px solid {NOIR}"><b style="font-weight: 600">{e} · {g.humain(e)}</b>'
                      f'{" (suite)" if y else ""} · <span>{reste}</span></td></tr>')
        else:
            r, n = x, y
            corps += (f'<tr><td style="{td}; font-weight: 600">{n:02d}</td>'
                      f'<td style="{td}; font-size: 15px; font-weight: 600; letter-spacing: .02em; white-space: nowrap">{r["titre"]}</td>'
                      f'<td style="{td}">{r["local"]:03d} {r["nom_local"]}' + (' (local « Existe = Non »)' if r['local_existe'] == 'Non' else '') + '</td>'
                      f'<td style="{td}">{r["type"]}' + (f' · {r["souscat"]}' if r['souscat'] != 'Standard' else '') + '</td>'
                      f'<td style="{td}; color: {GR2}">{statut_mots(r)}</td>' + cases_ligne()
                      + f'<td style="{td}; padding: 2px 0 2px 6px"><span style="display: block; height: 28px; box-sizing: border-box; border: 1px solid {GR2}"></span></td></tr>')
    champ = lambda w: f'<span style="display: block; width: {w}px; height: 26px; box-sizing: border-box; border: 1px solid {GR2}"></span>'
    trouve = (f'<tr><td colspan="14" style="padding: 8px 6px 2px; height: 26px; box-sizing: border-box; border-bottom: 2px solid {NOIR}"><b style="font-weight: 600">Trouvé sur place, absent de la liste</b>'
              f' · écrire le code lu sur l\'appareil, le local et le type</td></tr>'
              + ''.join(f'<tr><td style="{td}; font-weight: 600">+{i}</td><td style="{td}">{champ(184)}</td><td style="{td}">{champ(156)}</td><td style="{td}">{champ(78)}</td>'
                        f'<td style="{td}; color: {GR2}">non listé</td>' + cases_ligne(True)
                        + f'<td style="{td}; padding: 2px 0 2px 6px"><span style="display: block; height: 28px; box-sizing: border-box; border: 1px solid {GR2}"></span></td></tr>' for i in (1, 2)))
    gl = lambda s, mot: (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 1px">{sym(s, NOIR, 20).replace("display: block", "display: block")}'
                         f'<span style="font-size: 11px; font-weight: 600; line-height: 12px">{mot}</span></div>')
    th = lambda t, w, st='': f'<th style="{f"width: {w}px; " if w else ""}padding: 2px 6px; text-align: left; vertical-align: bottom; font-weight: 600; border-bottom: 2px solid {NOIR}; {st}">{t}</th>'
    tete = ('<tr>' + f'<th colspan="5"></th><th colspan="3" style="padding: 2px 0; font-size: 11px; font-weight: 600; border: 2px solid {NOIR}; border-bottom: 0">Une seule case</th>'
            f'<th colspan="5" style="padding: 2px 0; font-size: 11px; font-weight: 600; text-align: center">Si X : défaut constaté</th><th></th></tr><tr>'
            + th('N°', COLS[0]) + th('Extincteur', COLS[1]) + th('Local', COLS[2]) + th('Type', COLS[3]) + th('Statut encodé', COLS[4])
            + ''.join(th(gl(s, m), COLS[5 + i], 'padding: 2px 0; text-align: center; ' + grp(5 + i)) for i, (s, m) in enumerate([('V', 'présent'), ('X', 'défaut'), ('?', 'introuvable')]))
            + ''.join(th(f'<span style="display: block; font-size: 11px; line-height: 12px; text-align: center">{d}</span>', w, 'padding: 2px 2px') for d, w in zip(DEF, COLS[8:]))
            + th('Remarque (majuscules)', None) + '</tr>')
    colg = '<colgroup>' + ''.join(f'<col style="width: {w}px">' for w in COLS) + '<col></colgroup>'
    coin = lambda st: f'<span style="position: absolute; {st}; width: 22px; height: 22px; box-sizing: border-box"></span>'
    coins = (coin(f'left: 12px; top: 12px; border-left: 4px solid {NOIR}; border-top: 4px solid {NOIR}') + coin(f'right: 12px; top: 12px; border-right: 4px solid {NOIR}; border-top: 4px solid {NOIR}')
             + coin(f'left: 12px; bottom: 12px; border-left: 4px solid {NOIR}; border-bottom: 4px solid {NOIR}') + coin(f'right: 12px; bottom: 12px; border-right: 4px solid {NOIR}; border-bottom: 4px solid {NOIR}'))
    i = lambda s: sym(s, NOIR, 16).replace('display: block', 'display: inline-block; vertical-align: -3px')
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
<div style="width: 1366px; height: 768px; box-sizing: border-box; padding: 26px 40px; background: #FFFFFF; color: {NOIR}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px; position: relative">
{coins}
<div style="display: flex; align-items: flex-start; gap: 20px">
<div style="flex: 1; min-width: 0"><div style="font-size: 11px; color: {GR2}">MIHA · Sécurité incendie · Extincteurs · lecture seule</div>
<div style="display: flex; align-items: center; gap: 10px; margin-top: 2px">{_svg("tournee", NOIR, NOIR, 32, 1.5)}<h1 style="margin: 0; font-size: 24px; font-weight: 600">Tournée extincteurs · CHJ, bloc A</h1></div>
<p style="margin: 4px 0 0">Portée : <b style="font-weight: 600">à vérifier, 35 fiches sur 68</b> ; les Ok à l'encodage ne sont pas imprimés · fiches lues le 12/12/2026 à 13 h 10.</p>
<p style="margin: 2px 0 0; color: {GR2}">Encodé : 4 disparus, dont 1 aux valeurs d'essai, et 31 en défaut ; fiches créées le 10/06/2026, date de la visite non encodée.</p>
<p style="margin: 2px 0 0; color: {GR2}">Erreur : noircir la case entièrement, puis cocher la bonne. Statuts encodés, pas des verdicts.</p></div>
<div style="width: 404px; flex-shrink: 0; border: 2px solid {NOIR}; padding: 6px 12px">
<div style="display: flex; align-items: baseline; justify-content: space-between"><span style="font-size: 11px; color: {GR2}">Feuille</span><b style="font-size: 15px; font-weight: 700">page 1 sur {N}</b></div>
<div style="font-size: 18px; font-weight: 700; letter-spacing: .02em">{IDENT}</div>
<div style="margin-top: 4px; line-height: 22px">Faite le ____ / ____ / ________ · Visa ____________<br>Par (majuscules) ______________________________</div></div></div>
<div style="margin-top: 8px; padding: 6px 12px; border: 1px solid {NOIR}; line-height: 18px">
<b style="font-weight: 600">Par ligne, une marque dans une seule case :</b> {i("V")} présent, sans défaut · {i("X")} présent, avec un défaut : cocher aussi le défaut constaté · {i("?")} introuvable.</div>
<table style="margin-top: 6px; width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 13px">
{colg}
<thead>{tete}</thead>
<tbody>{corps}{trouve}</tbody>
</table>
<div style="position: absolute; left: 40px; right: 40px; bottom: 22px; padding-top: 6px; border-top: 1px solid {LIGNE}; font-size: 11px; color: {GR2}; display: flex; gap: 16px">
<span>Ordre : étage, du haut vers le bas, puis local.</span><span>Scan à remettre à : ______________________________</span><span style="flex: 1"></span>
<span style="font-weight: 700; color: {NOIR}">{IDENT} · page 1 sur {N}</span></div>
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

# ------------------------------------------------------------------ écriture, icônes de l'appli et canevas (page « Proposition 5 »)
def main():
    g.K = S
    FICH = [('P5_Accueil.dc.html', p_accueil()), ('P5_Pole.dc.html', p_pole('ext')), ('P5_PoleNonLu.dc.html', p_pole('nonlu')),
            ('P5_Site.dc.html', p_site('ext')), ('P5_Coupe.dc.html', p5(p_coupe(S))), ('P5_CoupeClair.dc.html', p5(p_coupe(C))),
            ('P5_Etage.dc.html', p5(p_etage())), ('P5_EtageFiche.dc.html', p5(p_etage_fiche())), ('P5_Tournee.dc.html', p_tournee()),
            ('P5_PolePlans.dc.html', p_pole('plans')), ('P5_SitePlans.dc.html', p_site('plans')), ('P5_PlansCHN.dc.html', p_plans_chn()),
            ('P5_PlansCHJ.dc.html', p5(h.avec(PLANS, g.p_plans_chj)).replace('href="P5_Site.dc.html"', 'href="P5_SitePlans.dc.html"')), ('P5_SiteNonLu.dc.html', p_site('nonlu')),
            ('P5_AccueilNonLu.dc.html', p_accueil(True))]
    for n, html in FICH:
        assert 'P3_' not in html and 'P4_' not in html, n
        for mot in ('à traiter', 'conforme', 'à jour', 'état actuel', 'rien à vérifier'):
            assert mot not in html, (n, mot)
        ecrire(n, html)
    print('proposition 5 :', len(FICH), 'planches · feuille :', len(pages_tournee()), 'pages ; étage S-3 :', len(pages_tournee(['S-3'])), '; bloc A, toutes :', len(pages_tournee(toutes=True)))
    # icônes animées de l'appli : boucle de 5 s (décision 13)
    open(os.path.join(D, 'icones', 'PictosInc.fr.pfx'), 'w', encoding='utf-8').write(g.pictos_pfx())
    for n in anime.ORDRE:
        open(os.path.join(D, 'icones', 'anime', n + '.svg'), 'w', encoding='utf-8').write(
            anime.svg(n, S['Encre2'], S['AccentTexte'], 48, .15, 'x').replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"', 1) + '\n')
    W, GA = 1366, 80
    pos = [['P5_Accueil', 'P5_Pole', 'P5_PoleNonLu'], ['P5_Site', 'P5_Coupe', 'P5_CoupeClair'], ['P5_Etage', 'P5_EtageFiche', 'P5_Tournee'],
           ['P5_PolePlans', 'P5_SitePlans', 'P5_PlansCHN'], ['P5_PlansCHJ', 'P5_SiteNonLu', 'P5_AccueilNonLu']]
    TIT = {'P5_Accueil': 'Accueil · mots et nombres alignés, boucle de 5 s', 'P5_Pole': 'Extincteurs · choisir un pôle, état inconnu en clair',
           'P5_PoleNonLu': 'Extincteurs · choisir un pôle, non lus', 'P5_Site': 'Extincteurs · choisir un site, état inconnu et locaux',
           'P5_Coupe': 'Coupe de CHJ · ?, X, V et nombre de disparus', 'P5_CoupeClair': 'Coupe de CHJ · thème clair', 'P5_Etage': 'Étage CHJ/A/S-3 · mêmes signes que la coupe',
           'P5_EtageFiche': 'Étage CHJ/A/N00 · fiche d\'un extincteur', 'P5_Tournee': 'Tournée · feuille à cases, prête pour un essai de scan',
           'P5_PolePlans': 'Plans · choisir un pôle', 'P5_SitePlans': 'Plans · choisir un site', 'P5_PlansCHN': 'Plans · CHN, dossiers à ouvrir pour télécharger',
           'P5_PlansCHJ': 'Plans · CHJ (dossier sans plan)', 'P5_SiteNonLu': 'Extincteurs · choisir un site, non lus', 'P5_AccueilNonLu': 'Accueil · extincteurs non lus'}
    cpath = os.path.join(P, 'canvas.json')
    c = json.load(open(cpath, encoding='utf-8'))
    if not any(p['id'] == 'p5' for p in c['pages']):
        c['pages'].append({'id': 'p5', 'name': 'Proposition 5'})
    for k in list(c['boards']):
        if k.startswith('P5_'): del c['boards'][k]
    ordre = []
    for r, ligne in enumerate(pos):
        for j, nom in enumerate(ligne):
            k = nom + '.dc.html'; ordre.append(k)
            c['boards'][k] = {'x': j * (W + GA), 'y': r * 1008, 'w': W, 'h': 768, 'title': TIT[nom], 'is_interactive': nom != 'P5_Tournee', 'page': 'p5'}
    c['order'] = [k for k in c['order'] if not k.startswith('P5_')] + ordre
    for k in list(c['notes']):
        if k.startswith('p5_'): del c['notes'][k]
    XN = 3 * (W + GA)
    c['notes'].update({
        'p5_titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · proposition 5 (trois tables rondes sur la proposition 4, arbitrage du 12/12/2026)', 'kind': 'title1', 'maxW': 4258, 'page': 'p5'},
        'p5_spec0': {'x': XN, 'y': 0, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p5', 'text':
            "Mots et nombres :\n- Un seul code dans tout le module : ? disparu, X en défaut (expiré ou autre motif), V Ok. « Nok » ne reste que comme valeur encodée.\n"
            "- « À vérifier » = disparus et en défaut : 172 sur la coupe, 15 à A/S-3, 35 au bloc A.\n"
            "- Pas de faux calme : « État inconnu · aucune fiche lue » sur chaque pôle et chaque site sans fiche ; « 1 site sur 103 ».\n"
            "- Une panne n'est jamais lue comme un fait : « non lus » sur l'accueil, le pôle et le site.\n- Écrans Pôle et Site : ceux de l'appli, avec une variable gCouche posée par la tuile de l'accueil ; l'alerte « Code … commun à n sites » reste (aucun code partagé au pôle 1).\n- Icônes : tout le mouvement tient en 5 s, puis le dessin reste complet."},
        'p5_spec1': {'x': XN, 'y': 1008, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p5', 'text':
            "Coupe :\n- Case ? : symbole et nombre de disparus (1 à 9). X et V : symbole seul ; le détail est dans l'infobulle et le panneau.\n"
            "- Étage choisi : cadre Encre 2 px, bloc et niveau en gras sur les axes.\n"
            "- Filtre « Modifiées après le relevé de juin · 2 » : MIHA relit la date de modification des fiches ; c'est ainsi qu'une tournée reportée se verra."},
        'p5_spec2': {'x': XN, 'y': 2016, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p5', 'text':
            "Feuille de tournée (à essayer : impression puis scan) :\n- V, X, ? seulement comme cases ; statut encodé en mots.\n- Si X, le défaut se coche : Expiré, Percuté, Coup, Benor illisible, Cartouche illisible.\n"
            "- Deux lignes « trouvé sur place, absent de la liste » par page.\n- Identifiant avec portée et heure de lecture, page n sur N, visa, « Scan à remettre à » vide.\n- Trois portées : bloc A, à vérifier (35 lignes, 5 pages, TOUR-CHJ-A-VERIF-…) ; étage S-3, à vérifier (15 lignes, 2 pages, TOUR-CHJ-A-S-3-VERIF-…) ; bloc A, toutes (68 lignes, 8 pages, TOUR-CHJ-A-TOUTES-…).\n"
            "- Le scan est lu hors MIHA (personne, ou AI Builder dans un flux : écriture hors MIHA, accord d'Anand)."},
        'p5_spec3': {'x': XN, 'y': 3024, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p5', 'text':
            "Plans :\n- « Ouvrir le dossier du bloc » et « Ouvrir le dossier du site » ; le téléchargement se fait dans SharePoint, qui fait le zip, sans écriture (support.microsoft.com, « Download files and folders from OneDrive or SharePoint »).\n"
            "- Aucun bouton « télécharger » en un clic : aucun mécanisme documenté."},
    })
    c['launch'] = {'view': 'canvas', 'page': 'p5'}
    json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('canevas :', len(c['boards']), 'planches,', [p['name'] for p in c['pages']])

if __name__ == '__main__':
    main()
