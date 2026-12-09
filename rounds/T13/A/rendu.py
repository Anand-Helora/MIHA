"""T13, table A : maquettes 1 366 x 768 (thème sombre) et planche des icônes, en SVG puis PNG (rsvg-convert).
Données : rounds/DONNEES_REELLES.md (étage CHJ/A/N00, local 004), rounds/T13/DONNEES.md, rounds/T12/SHAREPOINT.md.
Libellés RGIE des maquettes : grille publique (voir PROPOSITION.md) ; l'écran lit le référentiel.
Usage : python3 -I rounds/T13/A/rendu.py"""
import os, sys, math, subprocess, html
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(1, '/home/claude/norah/tools')
from design import PAL_SOMBRE, PAL, ICO
from a_t13 import ICONES2C, COLS, NLIG

X = {'Survol': '#1B2F32', 'Actif': '#173A3C', 'TraitFort': '#3A5457', 'Ligne': '#1E3134', 'Bouton': '#5E7C7F', 'Discret': '#4A6166',
     'SurAccent': '#0E1B1D', 'Barre': '#2C8A85'}
S = {**PAL_SOMBRE, **X}
F = "font-family='Segoe UI, Inter, Open Sans, sans-serif'"
EMB = {'locaux': ('M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
       'incendie': ('M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'),
       'entretien': ('M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11', 'M5 3v4M3 5h4'),
       'maintenance': ('M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z', 'M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'),
       'environnement': ('M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9')}
I2 = {k: (d, a) for k, t, d, a in ICONES2C}


def esc(t):
    return html.escape(str(t), quote=False)


def larg(t, taille, gras=False):
    s = 0
    for c in t:
        if c == ' ':
            w = .27
        elif c in "iljI'.,·:;|!":
            w = .25
        elif c in 'frt()-/':
            w = .36
        elif c in 'mwMW':
            w = .84
        elif c in '0123456789':
            w = .55
        elif c.upper() == c and c.lower() != c:
            w = .63
        else:
            w = .53
        s += w
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


class Svg:
    def __init__(s, w=1366, h=768, fond=S['Fond']):
        s.w, s.h = w, h
        s.o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>", f"<rect width='{w}' height='{h}' fill='{fond}'/>"]

    def r(s, x, y, w, h, fill='none', st=None, sw=1, rx=0, op=None, dash=None):
        a = f" stroke='{st}' stroke-width='{sw}'" if st else ''
        a += f" rx='{rx}'" if rx else ''
        a += f" opacity='{op}'" if op is not None else ''
        a += f" stroke-dasharray='{dash}'" if dash else ''
        if st:
            x, y, w, h = x + sw / 2, y + sw / 2, w - sw, h - sw
        s.o.append(f"<rect x='{x}' y='{y}' width='{max(w, 0)}' height='{max(h, 0)}' fill='{fill}'{a}/>")

    def t(s, x, y, w, h, txt, pt=11, c=None, gras=False, align='l', va='m', it=False, sous=False, wrap=False, pad=5, op=None, coupe=False):
        """Étiquette classique : marge gauche 0, marges haut et bas 5, alignement vertical au milieu par défaut."""
        c = c or S['Encre']
        px = pt * 4 / 3
        lignes = [str(txt)]
        if coupe and larg(str(txt), pt, gras) * 1.1 > w - 5:  # Wrap = false : Studio coupe en « … »
            t0 = str(txt)
            while t0 and larg(t0 + '…', pt, gras) * 1.1 > w - 5:
                t0 = t0[:-1]
            lignes = [t0.rstrip() + '…']
        if wrap:
            lignes, cur = [], ''
            for mot in str(txt).replace('\n', ' \n ').split(' '):
                if mot == '\n':
                    lignes.append(cur.strip()); cur = ''; continue
                if cur and larg(cur + ' ' + mot, pt, gras) > w - 4:
                    lignes.append(cur.strip()); cur = mot
                else:
                    cur = (cur + ' ' + mot) if cur else mot
            if cur:
                lignes.append(cur.strip())
        lh = px * 1.3
        if va == 'm':
            y0 = y + h / 2 - (len(lignes) - 1) * lh / 2 + px * .35
        else:
            y0 = y + pad + px * .95
        ax, anc = {'l': (x, 'start'), 'c': (x + w / 2, 'middle'), 'r': (x + w - 5, 'end')}[align]
        attr = f"{F} font-size='{px:.2f}' fill='{c}' text-anchor='{anc}'" + (" font-weight='600'" if gras else '') + (" font-style='italic'" if it else '') \
            + (" text-decoration='underline'" if sous else '') + (f" opacity='{op}'" if op is not None else '')
        for i, l in enumerate(lignes):
            s.o.append(f"<text x='{ax}' y='{y0 + i * lh:.1f}' {attr}>{esc(l)}</text>")

    def ico(s, x, y, taille, d, c, a=None, ca=None, sw=1.5, op=None):
        o = f" opacity='{op}'" if op is not None else ''
        s.o.append(f"<g transform='translate({x} {y}) scale({taille / 24:.4f})' fill='none' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round'{o}>"
                   f"<path d='{d}' stroke='{c}'/>" + (f"<path d='{a}' stroke='{ca}'/>" if a else '') + "</g>")

    def brut(s, x):
        s.o.append(x)

    def ecrire(s, nom):
        s.o.append('</svg>')
        p = os.path.join(ICI, nom + '.svg')
        open(p, 'w', encoding='utf-8').write(''.join(s.o))
        subprocess.run(['rsvg-convert', '-w', str(s.w), '-h', str(s.h), p, '-o', os.path.join(ICI, nom + '.png')], check=True)


# ---------------------------------------------------------------- pièces communes : en-tête, rail, bouton de retour, statut
def entete(g, fil):
    g.r(0, 0, 1366, 56, S['Marque'])
    g.brut("<g transform='translate(20 16) scale(.8824)'><path d='M2 14h22M13 3v22M30 3v22' stroke='#E4EEEE' stroke-width='3' fill='none' stroke-linecap='round'/></g>")
    g.t(58, 0, 66, 56, 'MIHA', 15, '#FFFFFF', True)
    g.r(132, 16, 1, 24, 'rgba(255,255,255,.25)')
    d, a = EMB['locaux']
    g.ico(146, 14, 28, d, '#FFFFFF', a, '#E39A4B')
    x, fin = 184, None
    for i, txt in enumerate(fil):
        der = i == len(fil) - 1
        if i:
            cx = fin + 2
            g.brut(f"<path d='M{cx + 1} 28h20M{cx + 1} 24v8M{cx + 21} 24v8' stroke='#E39A4B' stroke-width='1.2'/>")
            x = cx + 30
        w = min(280, round(larg(txt, 11, der) * 1.1) + 8)  # Inter (rendu) est plus large que Segoe UI
        g.t(x, 0, w, 56, txt, 11, '#FFFFFF' if der else S['SurMarque'], der)
        fin = x + w
    g.r(918, 10, 300, 36, S['Champ'], rx=4)
    g.ico(928, 19, 18, ICO['recherche'], X['Discret'])
    g.t(954, 10, 260, 36, 'Aller à : A +1, A/01/12, CHJ/A/N00/013', 11, '#5E7275')
    g.r(1230, 8, 128, 40, 'none', 'rgba(255,255,255,.35)')
    g.ico(1242, 19, 18, ICO['soleil'], '#FFFFFF')
    g.t(1268, 8, 86, 40, 'Thème clair', 11, '#FFFFFF')


def rail_(g):
    g.r(0, 56, 56, 712, S['Surface'])
    g.r(55, 56, 1, 712, S['Trait'])
    g.ico(17, 77, 22, 'M4 7h16M4 12h16M4 17h16', S['Encre2'])
    g.r(14, 116, 28, 1, S['Trait'])
    for i, k in enumerate(['locaux', 'incendie', 'entretien', 'maintenance', 'environnement', 'bim', 'elements']):
        y = 120 + i * 48
        if i == 5:
            g.r(12, y, 32, 1, S['Trait'])
        if k == 'locaux':
            g.r(0, y, 56, 48, X['Actif'])
            g.r(0, y, 3, 48, S['AccentTexte'])
        if k in EMB:
            d, a = EMB[k]
            g.ico(17, y + 13, 22, d, S['AccentTexte'] if k == 'locaux' else S['Encre2'], a, S['Chaud'])
        else:
            g.ico(17, y + 13, 22, ICO[k], S['Encre2'])


def retour(g, txt, op=None):
    w = round(larg(txt, 11) * 1.1) + 54
    g.r(72, 72, w, 40, 'none', X['Bouton'], op=op)
    g.ico(82, 84, 16, ICO['retour'], S['AccentTexte'], op=op)
    g.t(106, 72, w - 40, 40, txt, 11, S['Encre'], op=op)
    return 72 + w + 20


def action(g, edit, n=0):
    if edit:
        g.t(1030, 76, 96, 40, 'Annuler', 11, S['AccentTexte'], align='c', sous=True)
        g.r(1138, 76, 212, 40, S['AccentTexte'])
        g.ico(1152, 87, 18, ICO['valider'], X['SurAccent'])
        g.t(1178, 76, 164, 40, f'Relire · {n} changement' + ('s' if n > 1 else ''), 11, X['SurAccent'], True)
    else:
        g.r(1226, 76, 124, 40, 'none', X['Bouton'])
        g.ico(1240, 87, 18, ICO['modifier'], S['Encre'])
        g.t(1266, 76, 76, 40, 'Modifier', 11, S['Encre'])


def panneau(g, x, y, w, h, bord=None):
    g.r(x, y, w, h, S['Surface'], bord or S['Trait'])


# ---------------------------------------------------------------- fiche du local (004, données relevées)
FICHE_004 = {'nom': 'sas ascenseur', 'service': 'circulation', 'bu': 'CHJ/A/N00', 'surface': '41,2', 'type': 'Couloir', 'sol': 'Tapis', 'feu': '120'}
LISTE_N00 = [('003', 'asc'), ('004', 'sas ascenseur'), ('013', 'couloir'), ('015', "salle d'attente USI"), ('017', 'lits'), ('022', 'sas accès USI'),
             ('027', 'utility propre'), ('028', 'couloir'), ('030', 'déchocage'), ('032', 'lits')]


def plan_vignette(g, x, y, w, h):
    """Vignette PDF : feuille claire et traits d'un plan d'étage (illustration du rendu de la miniature PRISME)."""
    g.r(x, y, w, h, S['Fond'], S['Trait'])
    fx, fy, fw, fh = x + 26, y + 12, w - 52, h - 24
    g.r(fx, fy, fw, fh, '#F4F6F6')
    c = '#8C9A9C'
    g.r(fx + 14, fy + 18, fw - 64, fh - 52, 'none', c, 1.2)
    for i in range(1, 6):
        xx = fx + 14 + i * (fw - 64) / 6
        g.r(xx, fy + 18, .8, (fh - 52) * .42, c)
        g.r(xx, fy + 18 + (fh - 52) * .58, .8, (fh - 52) * .42, c)
    g.r(fx + 14, fy + 18 + (fh - 52) * .42, fw - 64, .8, c)
    g.r(fx + 14, fy + 18 + (fh - 52) * .58, fw - 64, .8, c)
    g.r(fx + fw - 44, fy + fh - 30, 36, 22, 'none', c, .8)


def fiche(g, valeurs, edit=None, focus=None):
    """Formulaire en trois colonnes de cartes ; edit = valeurs saisies (e) en modification."""
    e = dict(valeurs, **(edit or {}))
    for c, cells in COLS.items():
        x0 = 312 + (c - 1) * 228
        champs_rub = {}
        for cell in cells:
            if cell and cell[0] == 'champ':
                champs_rub.setdefault(cell[1], []).append(cell[2][0])
        for r, cell in enumerate(cells):
            y = 198 + r * 42
            if cell is None:
                continue
            g.r(x0 + 4, y, 220, 42, S['Fond'])
            if cell[0] == 'titre':
                rk, rt = cell[1], cell[2]
                d, a = I2[rk]
                g.ico(x0 + 16, y + 9, 22, d, S['Encre'], a, S['Chaud'])
                g.t(x0 + 46, y, 104, 38, rt, 11, S['Encre'], True)
                ks = champs_rub[rk]
                n, f = len(ks), sum(1 for k in ks if (e if edit is not None else valeurs).get(k))
                g.t(x0 + 150, y, 58, 38, f'{f} / {n}', 10, S['AccentTexte'] if f == n else S['Encre2'], align='r')
                g.r(x0 + 16, y + 38, 188, 2, S['Trait'])
                if f:
                    g.r(x0 + 16, y + 38, 188 * f / n, 2, X['Barre'])
                continue
            k, lib, typ, src, modif, col, u = cell[2]
            g.t(x0 + 16, y + 3, 184, 16, lib, 9, S['Encre2'], pad=0)
            v, ev = valeurs.get(k, ''), e.get(k, '')
            if edit is not None and modif:
                if ev != v:
                    g.r(x0 + 4, y, 3, 42, S['Chaud'])
                if typ in ('texte', 'nombre'):
                    wi = 228 - (70 if typ == 'nombre' else 36)
                    foc = k == focus
                    g.r(x0 + 14, y + 17, wi, 24, S['Champ'], S['Focus'] if foc else X['Bouton'], 2 if foc else 1, rx=3)
                    if ev:
                        g.t(x0 + 20, y + 17, wi - 8, 24, ev, 10, S['ChampTexte'], pad=0)
                    else:
                        g.t(x0 + 20, y + 17, wi - 8, 24, 'à compléter', 10, '#6E8184', pad=0)
                    if typ == 'nombre':
                        g.t(x0 + 176, y + 17, 32, 24, u, 10, S['Encre2'])
                elif typ == 'choix':
                    g.r(x0 + 14, y + 17, 192, 24, S['Champ'], X['Bouton'], rx=3)
                    g.t(x0 + 20, y + 17, 150, 24, ev, 10, S['ChampTexte'], pad=0)
                    g.brut(f"<path d='M{x0 + 188} {y + 26}l4 4 4-4' stroke='{S['ChampTexte']}' stroke-width='1.5' fill='none' stroke-linecap='round'/>")
                elif typ == 'ouinon':
                    bascule(g, x0 + 16, y + 19, ev)
                    g.t(x0 + 60, y + 18, 140, 22, ev or 'à compléter', 11, S['Encre'] if ev else S['Encre2'], it=not ev)
                continue
            gris = edit is not None and not modif
            txt = (v + (' ' + u if u else '')) if v else 'à compléter'
            g.t(x0 + 16, y + 18, 184, 22, txt, 11, S['Encre2'] if (not v or gris) else S['Encre'], it=not v)
            if typ == 'fige':
                d, a = I2['cadenas']
                g.ico(x0 + 200, y + 4, 12, d, S['Encre2'], a, S['Encre2'])


def bascule(g, x, y, etat, ech=1.0):
    t = f"<g transform='translate({x} {y}) scale({ech})'>"
    if etat == 'Oui':
        t += f"<rect x='1' y='1' width='34' height='18' rx='9' fill='{S['AccentTexte']}'/><circle cx='26' cy='10' r='6' fill='{X['SurAccent']}'/>"
    elif etat == 'Non':
        t += f"<rect x='1.75' y='1.75' width='32.5' height='16.5' rx='8.25' fill='none' stroke='{X['Bouton']}' stroke-width='1.5'/><circle cx='10' cy='10' r='5' fill='{S['Encre2']}'/>"
    else:
        t += f"<rect x='1.75' y='1.75' width='32.5' height='16.5' rx='8.25' fill='none' stroke='{X['Bouton']}' stroke-width='1.5' stroke-dasharray='3 3'/>"
    g.brut(t + '</g>')


def radio(g, x, y, on, ech=1.0):
    c = S['AccentTexte'] if on else X['Bouton']
    g.brut(f"<g transform='translate({x} {y}) scale({ech})' fill='none'><circle cx='10' cy='10' r='7.25' stroke='{c}' stroke-width='1.5'/>"
           + (f"<circle cx='10' cy='10' r='3.5' fill='{c}'/>" if on else '') + '</g>')


def tuile(g, y, cle, titre, texte, op=None, ct=None):
    g.r(1032, y, 302, 116, 'none', X['Bouton'])
    d, a = I2[cle]
    g.ico(1048, y + 18, 28, d, S['Encre'], a, S['Chaud'], op=op)
    g.t(1090, y + 14, 200, 26, titre, 13, S['Encre2'] if op else S['Encre'], True)
    g.t(1090, y + 42, 220, 60, texte, 11, ct or S['Encre2'], va='t', wrap=True)
    g.ico(1308, y + 50, 16, ICO['suivant'], S['Encre2'])


def ecran_fiche(nom, edit=None, focus=None):
    g = Svg()
    entete(g, ['Locaux', 'Pôle 1', 'Jolimont', 'Bloc A · N00', 'Local 004'])
    rail_(g)
    xt = retour(g, 'Bloc A · N00')
    g.t(xt, 62, 600, 36, '004 · sas ascenseur', 21, S['Encre'], True)
    g.t(xt, 98, 600, 22, 'CHJ/A/N00/004 · circulation · 41,2 m²', 11, S['Encre2'])
    n = sum(1 for k, v in (edit or {}).items() if v != FICHE_004.get(k, ''))
    action(g, edit is not None, n)
    g.r(56, 128, 1310, 1, S['Trait'])
    # liste de l'étage
    panneau(g, 72, 144, 220, 608)
    g.t(88, 152, 196, 24, "201 locaux à l'étage", 11, S['Encre2'], True)
    for i, (nu, no) in enumerate(LISTE_N00):
        y = 180 + i * 32
        if nu == '004':
            g.r(73, y, 218, 32, X['Actif'])
            g.r(73, y, 3, 32, S['Chaud'])
        g.t(87, y, 50, 32, nu, 11, S['AccentTexte'] if nu == '004' else S['Encre'], True)
        g.t(139, y, 144, 32, no, 10, S['Encre2'])
    g.r(285, 182, 4, 90, S['TraitFort'], rx=2)
    # fiche
    panneau(g, 304, 144, 700, 608)
    vals = dict(FICHE_004, **(edit or {}))
    nr = sum(1 for c in COLS.values() for x in c if x and x[0] == 'champ' and vals.get(x[2][0]))
    nt = sum(1 for c in COLS.values() for x in c if x and x[0] == 'champ')
    g.t(332, 150, 214, 38, f'Fiche · {nr} sur {nt} renseignés', 11, S['Encre'], True)
    g.t(568, 150, 114, 38, 'Journal · 0', 11, S['Encre2'])
    g.r(320, 186, 230, 2, S['AccentTexte'])
    if edit is not None:
        g.t(694, 150, 296, 38, 'Modification : les champs à cadenas restent figés', 10, S['Chaud'], align='r')
    else:
        g.t(694, 150, 296, 38, '« à compléter » : vide dans HEL-ISE · cadenas : figé', 10, S['Encre2'], align='r')
    g.r(305, 190, 698, 1, S['Trait'])
    fiche(g, FICHE_004, edit, focus)
    # droite
    panneau(g, 1016, 144, 334, 608)
    g.t(1032, 156, 302, 22, "Plan d'architecture", 13, S['Encre'], True)
    g.t(1032, 178, 302, 20, 'Indice B · 22/04/2014 · ARC-PAR', 10, S['Encre2'])
    plan_vignette(g, 1032, 202, 302, 232)
    g.t(1032, 438, 160, 24, 'Ouvrir le plan (PDF)', 11, S['AccentTexte'], sous=True)
    g.r(1032, 484, 302, 1, S['Trait'])
    op = .45 if edit is not None else None
    tuile(g, 500, 'influences', 'Influences externes', '17 familles RGIE, aucune encodée', op)
    tuile(g, 628, 'x_elements', 'Éléments', 'Aucun élément dans HEL-Element', op)
    g.ecrire(nom)


# ---------------------------------------------------------------- influences (CHJ/A/N00/001 : 17 familles, toutes normales ; 004 : aucune)
FAMS = [
    ('Environnement', 'AA', 'Température ambiante', 'AA4', '−5 à +40 °C'),
    ('Environnement', 'AD', "Présence d'eau", 'AD1', 'Négligeable (IPX0)'),
    ('Environnement', 'AE', 'Présence de corps solides étrangers', 'AE1', 'Négligeable'),
    ('Environnement', 'AF', 'Présence de substances corrosives ou polluantes', 'AF1', 'Négligeable'),
    ('Environnement', 'AN', 'Rayonnement solaire', 'AN1', 'Négligeable'),
    ('Contraintes', 'AG', 'Contraintes mécaniques : chocs', 'AG1', 'Faibles (1 J)'),
    ('Contraintes', 'AH', 'Contraintes mécaniques : vibrations', 'AH1', 'Faibles'),
    ('Biologique', 'AK', 'Présence de flore ou de moisissures', 'AK1', 'Négligeable'),
    ('Biologique', 'AL', 'Présence de faune', 'AL1', 'Négligeable'),
    ('Électrique', 'AM', 'Influences électromagnétiques, électrostatiques ou ionisantes', 'AM1', 'Négligeable'),
    ('Humain', 'BA', 'Compétence des personnes', 'BA1', 'Ordinaires'),
    ('Humain', 'BB', 'Résistance électrique du corps humain', 'BB1', 'Peau sèche'),
    ('Humain', 'BC', 'Contacts des personnes avec le potentiel de terre', 'BC1', 'Nul'),
    ('Sécurité', 'BD', "Conditions d'évacuation en cas d'urgence", 'BD1', 'Normale'),
    ('Exploitation', 'BE', 'Nature des matières traitées ou entreposées', 'BE1', 'Normal'),
    ('Bâtiment', 'CA', 'Matériaux de construction', 'CA1', 'Non combustibles'),
    ('Bâtiment', 'CB', 'Structure des bâtiments', 'CB1', 'Négligeable'),
]
AD = [('AD1', 'Négligeable (IPX0)', True), ('AD2', 'Temp. humide (IPX1)', False), ('AD3', 'Humide (IPX3)', False), ('AD4', 'Mouillé (IPX4)', False),
      ('AD5', 'Arrosé (IPX5)', False), ('AD6', "Paquets d'eau (IPX6)", False), ('AD7', 'Immergé (IPX7)', False), ('AD8', 'Submergé (IPX8)', False)]
CHG = {'AD': ('AD5', 'Arrosé (IPX5)'), 'BB': ('BB2', 'Peau mouillée')}


def ecran_infl(nom, local, saisi, edit=False, feuille=None):
    g = Svg()
    entete(g, ['Locaux', 'Jolimont', 'Bloc A · N00', f'Local {local}', 'Influences externes'])
    rail_(g)
    xt = retour(g, f'Local {local}', .45 if edit else None)
    g.t(xt, 62, 520, 36, 'Influences externes', 21, S['Encre'], True)
    resume = '17 familles encodées sur 17, toutes à la valeur normale' if saisi else '17 familles RGIE, aucune encodée'
    g.t(xt, 98, 720, 22, f'CHJ/A/N00/{local} · {resume}', 11, S['Encre2'])
    action(g, edit, len(CHG) if edit else 0)
    g.r(56, 128, 1310, 1, S['Trait'])
    panneau(g, 72, 144, 1278, 608)
    if edit:
        aide, ca = 'Modification : cliquez une famille, puis choisissez sa valeur dans la fiche de droite.', S['Chaud']
    elif saisi:
        aide, ca = 'Cliquez une famille pour voir ses valeurs, leurs conditions et des exemples.', S['Encre2']
    else:
        aide, ca = 'Aucune influence encodée : « Modifier », puis « Valeur normale pour les familles non encodées » ou famille par famille.', S['Encre2']
    g.t(88, 150, 1246, 32, aide, 10, ca)
    dom_vu = set()
    ouv = feuille is not None
    for i, (dom, fam, lib, code, val) in enumerate(FAMS):
        y = 184 + i * 32
        prem = dom not in dom_vu
        dom_vu.add(dom)
        mod = edit and fam in CHG
        if feuille == fam:
            g.r(73, y, 1276, 32, X['Actif'])
        g.r(73, y, 1276, 1, X['TraitFort'] if prem else X['Ligne'])
        if prem and not ouv:
            g.t(88, y, 150, 32, dom, 10, S['Encre2'], True)
        if mod:
            g.r(77 if ouv else 245, y + 6, 3, 20, S['Chaud'])
        g.t(88 if ouv else 257, y, 40, 32, fam, 11, S['AccentTexte'], True)
        g.t(133 if ouv else 301, y, 392 if ouv else 460, 32, lib, 11, S['Encre'], coupe=True)
        xv, wv = (533, 360) if ouv else (769, 400)
        if mod:
            code, val = CHG[fam]
        if saisi:
            g.t(xv, y, wv, 32, f'{code} · {val}', 11, S['Encre'], True, coupe=True)
            if not ouv:
                g.t(1177, y, 158, 32, f'modifiée · était {FAMS[i][3]}' if mod else 'valeur normale', 10, S['Chaud'] if mod else S['Encre2'], align='r')
        else:
            g.t(xv, y, wv, 32, 'non encodée', 11, S['Encre2'], it=True)
    if feuille:
        dom, fam, lib, code, val = [f for f in FAMS if f[1] == feuille][0]
        g.r(900, 144, 450, 608, S['Surface'], X['TraitFort'])
        g.t(916, 152, 380, 48, f'{fam} · {lib}', 15, S['Encre'], True, va='t', pad=2)
        g.ico(1311, 159, 18, ICO['fermer'], S['Encre'])
        g.t(916, 202, 418, 20, f'{dom} · {len(AD)} valeurs · encodée : {code} · {val}', 10, S['Encre2'])
        for j, (c, l, norm) in enumerate(AD):
            y = 228 + j * 34
            if c == CHG['AD'][0]:
                g.r(916, y, 418, 34, X['Actif'])
            radio(g, 926, y + 7, c == CHG['AD'][0])
            g.t(954, y, 46, 34, c, 11, S['Encre'], True)
            g.t(1002, y, 216, 34, l, 11, S['Encre'])
            tag = ('actuelle · normale' if c == code else 'normale') if norm else ''
            g.t(1220, y, 112, 34, tag, 10, S['Encre2'], align='r')
        g.r(916, 508, 418, 1, S['Trait'])
        g.t(916, 516, 418, 22, 'Conditions · AD5 · Arrosé (IPX5)', 10, S['Encre2'], True)
        g.t(916, 538, 418, 92, "Possibilité de jets d'eau dans toutes les directions.", 11, S['Encre'], va='t', wrap=True)
        g.t(916, 632, 418, 22, 'Exemples', 10, S['Encre2'], True)
        g.t(916, 654, 418, 90, 'Douches collectives ; emplacements lavés régulièrement au jet.', 11, S['Encre'], va='t', wrap=True)
    g.ecrire(nom)


def ecran_relire(nom):
    g = Svg()
    entete(g, ['Locaux', 'Jolimont', 'Bloc A · N00', 'Local 001', 'Relire'])
    rail_(g)
    g.t(72, 62, 700, 36, "Relire avant d'écrire", 21, S['Encre'], True)
    g.t(72, 98, 900, 22, 'CHJ/A/N00/001 · influences externes · 2 changements. Seuls ces champs seront écrits.', 11, S['Encre2'])
    g.r(56, 128, 1310, 1, S['Trait'])
    panneau(g, 72, 144, 1278, 396)
    for x, t in [(88, 'Champ'), (380, 'Avant'), (780, 'Après'), (1168, 'À savoir')]:
        g.t(x, 150, 200, 30, t, 10, S['Encre2'], True)
    lignes = [("AD · Présence d'eau", 'AD1 · Négligeable (IPX0)', 'AD5 · Arrosé (IPX5)'),
              ('BB · Résistance électrique du corps humain', 'BB1 · Peau sèche', 'BB2 · Peau mouillée')]
    for i, (l, av, ap) in enumerate(lignes):
        y = 182 + i * 44
        g.r(73, y, 1276, 1, S['Trait'])
        g.t(88, y, 280, 44, l, 11, S['Encre'], True, wrap=True)
        g.t(380, y, 360, 44, av, 11, S['Encre2'])
        g.t(748, y, 24, 44, '→', 13, S['Chaud'], align='c')
        g.t(780, y, 380, 44, ap, 11, S['Encre'], True)
        g.t(1168, y, 166, 44, 'hors valeur normale', 10, S['Chaud'])
    g.r(73, 270, 1276, 1, S['Trait'])
    g.t(72, 556, 320, 22, 'Motif', 11, S['Encre2'])
    g.r(72, 580, 320, 40, S['Champ'], X['Bouton'], rx=4)
    g.t(84, 580, 280, 40, 'Analyse des influences (RGIE)', 11, S['ChampTexte'])
    g.brut(f"<path d='M368 596l5 5 5-5' stroke='{S['ChampTexte']}' stroke-width='1.5' fill='none' stroke-linecap='round'/>")
    g.t(408, 556, 600, 22, 'Précision (obligatoire : sécurité, hors valeur normale ou « Autre »)', 11, S['Encre2'])
    g.r(408, 580, 600, 40, S['Champ'], S['Focus'], 2, rx=4)
    g.t(420, 580, 580, 40, "Local d'essai : douche collective simulée, remis ensuite à la valeur normale", 11, S['ChampTexte'])
    g.t(72, 630, 940, 40, "L'écriture s'arrête si quelqu'un a modifié ces données depuis leur ouverture. Chaque champ écrit laisse une ligne au journal MIHA "
        "(qui, quand, avant, après, motif) ; aucune demande Heloise n'est créée.", 10, S['Encre2'], va='t', wrap=True)
    g.r(72, 682, 360, 48, S['AccentTexte'])
    g.t(72, 682, 360, 48, 'Écrire 2 changements', 11, X['SurAccent'], True, align='c')
    g.r(444, 682, 260, 48, 'none', X['Bouton'])
    g.t(444, 682, 260, 48, 'Revenir à la saisie', 11, S['Encre'], align='c')
    g.ecrire(nom)


# ---------------------------------------------------------------- planche des icônes
def planche():
    cles = [k for k, t, d, a in ICONES2C]
    g = Svg(1240, 470, S['Fond'])
    for j, (P, y0, trait, acc, fond, nomt) in enumerate([(S, 0, S['Encre'], S['Chaud'], S['Fond'], 'Thème sombre'),
                                                          (PAL, 235, PAL['Marque'], PAL['Chaud'], PAL['Fond'], 'Thème clair')]):
        g.r(0, y0, 1240, 235, fond)
        g.t(20, y0 + 6, 300, 24, nomt + ' : trait ' + trait + ', accent ' + acc, 10, P['Encre2'])
        for i, (k, t, d, a) in enumerate(ICONES2C):
            x = 20 + i * 136
            g.ico(x, y0 + 40, 24, d, trait, a, acc)
            g.ico(x + 34, y0 + 40, 48, d, trait, a, acc)
            g.t(x, y0 + 96, 120, 20, t, 10, P['Encre'])
            g.t(x, y0 + 114, 120, 18, k, 9, P['Encre2'])
        yb = y0 + 150
        g.t(20, yb, 200, 24, 'Bascule Oui / Non / à compléter', 10, P['Encre2'])
        for i, etat in enumerate(['Oui', 'Non', '']):
            xx = 20 + i * 120
            bb = {'Oui': (P['AccentTexte'], P['Fond'] if j else X['SurAccent']), 'Non': None, '': None}
            if etat == 'Oui':
                g.brut(f"<g transform='translate({xx} {yb + 30}) scale(1.5)'><rect x='1' y='1' width='34' height='18' rx='9' fill='{P['AccentTexte']}'/>"
                       f"<circle cx='26' cy='10' r='6' fill='{'#0F2A2F' if j else X['SurAccent']}'/></g>")
            elif etat == 'Non':
                g.brut(f"<g transform='translate({xx} {yb + 30}) scale(1.5)'><rect x='1.75' y='1.75' width='32.5' height='16.5' rx='8.25' fill='none' "
                       f"stroke='{'#8DA3A6' if j else X['Bouton']}' stroke-width='1.5'/><circle cx='10' cy='10' r='5' fill='{P['Encre2']}'/></g>")
            else:
                g.brut(f"<g transform='translate({xx} {yb + 30}) scale(1.5)'><rect x='1.75' y='1.75' width='32.5' height='16.5' rx='8.25' fill='none' "
                       f"stroke='{'#8DA3A6' if j else X['Bouton']}' stroke-width='1.5' stroke-dasharray='3 3'/></g>")
            g.t(xx + 60, yb + 30, 60, 30, etat or 'vide', 10, P['Encre'])
        g.t(420, yb, 200, 24, 'Choix d\'une valeur (radio)', 10, P['Encre2'])
        for i, on in enumerate([True, False]):
            c = P['AccentTexte'] if on else ('#8DA3A6' if j else X['Bouton'])
            g.brut(f"<g transform='translate({420 + i * 80} {yb + 30}) scale(1.5)' fill='none'><circle cx='10' cy='10' r='7.25' stroke='{c}' stroke-width='1.5'/>"
                   + (f"<circle cx='10' cy='10' r='3.5' fill='{c}'/>" if on else '') + '</g>')
    g.ecrire('icones_planche')


if __name__ == '__main__':
    ecran_fiche('maquette_1_fiche_consultation')
    ecran_fiche('maquette_2_fiche_modification', edit={'existe': 'Oui', 'hsp': '2,9', 'amiante': 'Non'}, focus='hsp')
    ecran_infl('maquette_3_influences_consultation', '001', True)
    ecran_infl('maquette_4_influences_modification', '001', True, edit=True, feuille='AD')
    ecran_infl('maquette_5_influences_aucune', '004', False)
    ecran_relire('maquette_6_relecture')
    planche()
    print(sorted(f for f in os.listdir(ICI) if f.endswith('.png')))
