"""T16, fusion F : maquettes 1 366 x 768 (thème sombre) de la fiche avec les trois palettes, des cas du résumé, de Scr_Historique et de la
fiche A4 (couleurs fixes), en SVG puis PNG. Reprend rounds/T16/A/rendu_a.py, avec la géométrie et les textes de la fusion.
Données : rounds/T15/A/historique_001.json, préparées par les miroirs de essai.py (colhist, resume, vue, synthese).
N'écrit que dans rounds/T16/F/. Usage : python3 -B rounds/T16/F/rendu.py"""
import contextlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/rounds/T13/B')
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
sys.path.insert(0, '/home/claude/norah/tools')
with contextlib.redirect_stdout(io.StringIO()):
    import t13b as B  # noqa: E402  (chrome, tx, rc, ico, largeur, S)
from design import ICO  # noqa: E402
import a_t13 as AT  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


with contextlib.redirect_stdout(io.StringIO()):
    E = _charge('essai_t16f', os.path.join(ICI, 'essai.py'))
F = E.F
S, tx, rc, ico, largeur, W, H = B.S, B.tx, B.rc, B.ico, B.largeur, 1366, 768
IC2 = {k: (d, a) for k, t, d, a in AT.ICONES2C}
IC2.update({k: (d, a) for k, d, a in F.ICONES})
# libellé de la fiche -> titre de rubrique (comme colFiche)
LIBS = {ch[1]: rt for _, rk, rt, champs in AT.RUBRIQUES for ch in champs}
H14 = E.colhist(json.load(open(E.DONNEES, encoding='utf-8')), LIBS)
# lignes fictives du 001 dans SharePoint : Projet = 000001 sur les lignes du journal (ajout d'Anand, 16 h 45) ; Heloise V2 sans projet
for _r in H14:
    if _r['Source'] == 'MIHA':
        _r['Projet'] = '000001'
VUE = E.vue(H14, {'Rub': '', 'Src': '', 'An': ''})


def barre(x, y, w, col):
    return f"<line x1='{x}' y1='{y}' x2='{x + w}' y2='{y}' stroke='{col}' stroke-width='1'/>"


def ico2(k, x, y, t, col, acc):
    d, a = IC2[k]
    return ico(d, x, y, t, col, acc, a)


def svg(s, w=W, h=H):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>" + ''.join(s) + '</svg>'


def rendre(nom, contenu, w=W, h=H):
    p = os.path.join(ICI, nom)
    open(p + '.svg', 'w', encoding='utf-8').write(contenu)
    subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(h), '-o', p + '.png', p + '.svg'], check=True)


def texte_coupe(t, w, taille, n=3):
    """Retour à la ligne aux espaces, comme un Label (n lignes au plus)."""
    out = []
    for par in t.split('\n'):
        cur = ''
        for mot in par.split(' '):
            e = (cur + ' ' + mot).strip()
            if cur and largeur(e, taille) > w:
                out.append(cur)
                cur = mot
            else:
                cur = e
        out.append(cur)
    return '\n'.join(out[:n])


# ------------------------------------------------------------------ palette (géométrie de la fusion : 302 x 96)
def palette(y, cle, titre, texte, chaud=False):
    d = F.DEC
    return [rc(1032, y, 302, 96, 'none', S['Bouton'], 1), ico2(cle, 1048, y + d['imgT'], 28, S['Encre'], S['Chaud']),
            tx(1090, y + d['lblT'], 200, 26, titre, 13, S['Encre'], 600),
            tx(1090, y + d['lblN'] + 5, 220, F.RES_H - 5, texte_coupe(texte, 215, 11), 11, S['Chaud'] if chaud else S['Encre2'], valign='top', lh=1.25),
            ico(ICO['suivant'], 1308, y + d['imgC'], 16, S['Encre2'])]


FICHE = {'nom': 'test', 'service': 'test', 'type': 'Couloir', 'sol': 'Bois', 'nbpers': '3', 'nblit': '0', 'nbfaut': '0', 'surface': '87,1 m²',
         'perim': '37,6 m', 'hsp': '2,7 m', 'feu': '30 min', 'elec': 'G0', 'amiante': 'Oui', 'dang': 'Oui', 'rx': 'Oui', 'ctrl': 'Non', 'surv': 'Non',
         'clim': 'Non', 'extr': 'Oui', 'ge': '07.1', 'puls': 'Oui', 'gp': '07.3', 'pid': '000001'}


def maquette_local():
    s = B.chrome(['Locaux', 'Pôle hospitalier', 'Jolimont', 'Bloc A · N00', 'Local 001'])
    wb = largeur('Bloc A · N00', 11) + 54
    s += [rc(72, 72, wb, 40, 'none', S['Bouton'], 1), ico(ICO['retour'], 82, 84, 16, S['AccentTexte']), tx(106, 72, wb - 40, 40, 'Bloc A · N00', 11, S['Encre'])]
    s += [tx(72 + wb + 20, 62, 600, 36, '001 · test', 21, S['Encre'], 600), tx(72 + wb + 20, 98, 600, 22, 'CHJ/A/N00/001 · test · 87,1 m²', 11, S['Encre2']),
          rc(1226, 76, 124, 40, 'none', S['Bouton'], 1), ico(ICO['modifier'], 1240, 87, 18, S['Encre']), tx(1266, 76, 80, 40, 'Modifier', 11, S['Encre']),
          rc(56, 128, W - 56, 1, S['Trait'])]
    s += [rc(72, 144, 220, 608, S['Surface'], S['Trait'], 1), tx(88, 152, 196, 24, 'Locaux à l\'étage', 11, S['Encre2'], 600)]
    for i, n in enumerate(['001', '002', '003', '004', '005', '006']):
        y = 180 + 32 * i
        if i == 0:
            s += [rc(73, y, 218, 32, S['Actif']), rc(73, y, 3, 32, S['Chaud'])]
        s.append(tx(87, y, 50, 32, n, 11, S['AccentTexte'] if i == 0 else S['Encre'], 600))
    # fiche : titre simple « Fiche · n sur m renseignés » à la place de l'onglet, plus d'onglet Journal
    n_ok = sum(1 for _, rk, rt, ch in AT.RUBRIQUES for c in ch if c[0] in FICHE)
    n_t = sum(len(ch) for *_, ch in AT.RUBRIQUES)
    s += [rc(304, 144, 700, 608, S['Surface'], S['Trait'], 1), tx(332, 150, 340, 38, f'Fiche · {n_ok} sur {n_t} renseignés', 11, S['Encre'], 600),
          tx(694, 150, 296, 38, '« à compléter » : vide dans HEL-ISE · cadenas : figé', 10, S['Encre2'], align='right'), rc(305, 190, 698, 1, S['Trait'])]
    for c, cell in AT.COLS.items():
        for r, x in enumerate(cell):
            if x is None:
                continue
            X, Y = 312 + (c - 1) * 228 + 4, 198 + r * 42
            s.append(rc(X, Y, 220, 42, S['Fond']))
            if x[0] == 'titre':
                s += [ico2(x[1], X + 12, Y + 9, 22, S['Encre'], S['Chaud']), tx(X + 42, Y, 140, 38, x[2], 11, S['Encre'], 600)]
            else:
                k, lib = x[2][0], x[2][1]
                v = FICHE.get(k)
                s += [tx(X + 12, Y + 3, 196, 16, lib, 9, S['Encre2']), tx(X + 12, Y + 18, 196, 22, v or 'à compléter', 11, S['Encre'] if v else S['Encre2'],
                                                                          italic=not v)]
    # colonne de droite : plan 302 x 192, lien à 398, séparateur à 428, palettes de 96 à 440, 544, 648 (fin 744)
    s += [rc(1016, 144, 334, 608, S['Surface'], S['Trait'], 1), tx(1032, 156, 302, 22, "Plan d'architecture", 13, S['Encre'], 600),
          tx(1032, 178, 302, 20, 'Indice · date · ARC-PAR', 10, S['Encre2']), rc(1032, 202, 302, F.PLAN_H, S['Fond'], S['Trait'], 1)]
    for i in range(7):
        s.append(rc(1052 + i * 38, 226, 30, 56 + (i % 3) * 16, 'none', S['Bouton'], 1))
    s += [rc(1052, 322, 262, 40, 'none', S['Bouton'], 1), tx(1032, F.LIEN_Y, 160, 24, 'Ouvrir le plan (PDF)', 11, S['AccentTexte'], under=True),
          rc(1032, F.SEP_Y, 302, 1, S['Trait'])]
    s += palette(F.PAL_Y['Infl'], 'influences', 'Influences externes', '17 familles encodées sur 17, toutes à la valeur normale')
    s += palette(F.PAL_Y['Elem'], 'x_elements', 'Éléments', '12 éléments\n4 disciplines · photos et fiches')
    s += palette(F.PAL_Y['Hist'], 'x_historique', 'Historique du local', E.resume(H14))
    return svg(s)


def planche_palette():
    mihas = [r for r in H14 if r['Source'] == 'MIHA']
    cas = [('Normal (données de test)', E.resume(H14), False), ('Local sans projet', E.resume(H14, projet=''), False),
           ('Un seul changement', E.resume(H14[-1:]), False), ('Aucun changement', E.resume([]), False),
           ('Lecture en cours', E.resume(H14, False, False, True), False), ('Journal et Heloise non lus', E.resume([], False, False), True),
           ('Heloise V2 non lu', E.resume(mihas, True, False), True), ('Journal MIHA non lu', E.resume([r for r in H14 if r['Source'] != 'MIHA'], False, True), True),
           ('Heloise non lu, rien dans le journal', E.resume([], True, False), True),
           ('Nom d\'auteur très long', E.resume([dict(H14[0], Qui='Marie-Christine Vandenberghe-Dupont')] + H14[1:]), False)]
    hh = 70 + 128 * ((len(cas) + 1) // 2)
    s = [rc(0, 0, 720, hh, S['Fond'])]
    s.append(tx(24, 12, 680, 28, 'Palette « Historique du local » : résumé exact selon le cas (302 × 96)', 12, S['Encre'], 600))
    for i, (nom, t, ch) in enumerate(cas):
        x0, y0 = 24 + (i % 2) * 350, 52 + (i // 2) * 128
        s.append(tx(x0, y0, 330, 16, nom, 9, S['Encre2']))
        s += [f"<g transform='translate({x0 - 1032 + 8} {y0 + 24 - 648})'>", rc(1024, 640, 318, 112, S['Surface'])]
        s += palette(648, 'x_historique', 'Historique du local', t, ch) + ['</g>']
    return svg(s, 720, hh), 720, hh


# ------------------------------------------------------------------ Scr_Historique
def maquette_historique():
    s = B.chrome(['Locaux', 'Pôle hospitalier', 'Jolimont', 'Bloc A · N00', 'Local 001', 'Historique'])
    wb = largeur('Local 001', 11) + 54
    s += [rc(72, 72, wb, 40, 'none', S['Bouton'], 1), ico(ICO['retour'], 82, 84, 16, S['AccentTexte']), tx(106, 72, wb - 40, 40, 'Local 001', 11, S['Encre'])]
    xt = 72 + wb + 20
    s += [tx(xt, 62, 560, 36, 'Historique du local 001', 21, S['Encre'], 600),
          tx(xt, 98, 760, 22, 'CHJ/A/N00/001 · test · journal MIHA et demandes Heloise V2, lecture seule', 11, S['Encre2']),
          rc(1178, 74, 156, 40, 'none', S['Bouton'], 1), ico2('x_imprimer', 1192, 86, 16, S['AccentTexte'], S['Chaud']), tx(1216, 74, 110, 40, 'Imprimer', 11, S['Encre'], 600),
          rc(56, 128, W - 56, 1, S['Trait'])]
    # synthèse en 5 cases
    s.append(rc(72, 140, 1278, 64, S['Surface'], S['Trait'], 1))
    for i, (l, v, d) in enumerate(E.synthese(H14)):
        x = 72 + i * F.SYN_W
        if i:
            s.append(rc(x, 152, 1, 40, S['Trait']))
        s += [tx(x + 14, 146, 230, 16, l, 10, S['Encre2']), tx(x + 14, 162, 230, 22, v, 13, S['Encre'], 600), tx(x + 14, 184, 230, 16, d, 10, S['Encre2'])]
    # rubriques (filtre « Toutes » choisi)
    n = len(H14)
    rubs = [(k, t, i, n if not k else sum(1 for x in H14 if x['Rubrique'] == k)) for k, t, i in F.RUBRIQUES]
    rubs = [r for r in rubs if r[3] > 0 or not r[0]]
    for j, (k, t, ic, nn) in enumerate(rubs):
        y = F.Y_FILTRES + 40 * j
        on = not k
        if on:
            s.append(rc(72, y, 196, 40, S['Actif']))
        s += [ico2(ic, 78, y + 7, 18, S['AccentTexte'] if on else S['Encre2'], S['Chaud']),
              tx(102, y + 2, 146, 26, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400),
              tx(248, y + 2, 18, 26, str(nn), 10, S['Encre2'], 600, 'right'), rc(102, y + 30, round(158 * nn / n), 3, S['Chaud'] if on else S['Barre'])]
    # source et année
    nm = sum(1 for x in H14 if x['Source'] == 'MIHA')
    s.append(tx(284, F.Y_FILTRES, 52, 36, 'Source', 10, S['Encre2']))
    for j, (t, on) in enumerate([(f'Toutes · {n}', True), (f'MIHA · {nm}', False), (f'Heloise V2 · {n - nm}', False)]):
        x = 340 + 112 * j
        if on:
            s += [rc(x, F.Y_FILTRES, 104, 36, S['Actif']), rc(x + 8, F.Y_FILTRES + 33, 88, 3, S['Chaud'])]
        s.append(tx(x, F.Y_FILTRES, 104, 33, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400, 'center'))
    s.append(tx(696, F.Y_FILTRES, 50, 36, 'Année', 10, S['Encre2']))
    ans = sorted({x['An'] for x in H14}, reverse=True)
    for j, (t, on) in enumerate([('Toutes', True)] + [(f'{a} · {sum(1 for x in H14 if x["An"] == a)}', False) for a in ans]):
        x = 748 + 80 * j
        if on:
            s += [rc(x, F.Y_FILTRES, 72, 36, S['Actif']), rc(x + 8, F.Y_FILTRES + 33, 56, 3, S['Chaud'])]
        s.append(tx(x, F.Y_FILTRES, 72, 33, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400, 'center'))
    # compte, en-têtes de colonnes, frise
    FX = F.FX
    s.append(tx(FX, F.Y_ETAT, 400, 22, f'{n} changements, du plus récent au plus ancien', 10, S['Encre2']))
    for x, w, t, al in ((36, 96, 'Date', 'left'), (140, F.CHW, 'Champ · rubrique · projet', 'left'), (F.AVX, F.ZONE, 'Avant → après · motif ou origine', 'left'),
                        (784, 256, 'Par · demande ou lot', 'right')):
        s.append(tx(FX + x, F.Y_COLS, w, 22, t, 10, S['Encre2'], 600, al))
    s.append(f"<clipPath id='fr'><rect x='{FX}' y='{F.FY}' width='{F.FW}' height='{F.FH}'/></clipPath><g clip-path='url(#fr)'>")
    for i, x in enumerate(VUE[:8]):
        y = F.FY + F.HL * i
        s.append(rc(FX + 19, y, 2, 13 if x['Fin'] else F.HL, S['Trait']))
        s.append(f"<circle cx='{FX + 20}' cy='{y + 13}' r='4' fill='{S['Fond']}' stroke='{S['AccentTexte']}' stroke-width='2'/>")
        sous = x['Source'] if not x['Heure'] else f"{x['Heure']} · {x['Source']}"
        s += [tx(FX + 36, y + 4, 96, 22, x['Jour'], 11, S['Encre'], 600), tx(FX + 36, y + 26, 96, 18, sous, 10, S['Encre2']),
              tx(FX + 140, y + 4, F.CHW, 22, x['Champ'], 11, S['Encre'], 600, coupe=True),
              tx(FX + 140, y + 26, F.CHW, 18, x['Rubrique'] + (' · projet ' + x['Projet'] if x['Projet'] else ''), 10, S['Encre2'])]
        aw, it = x['AvantW'], x['Avant'] == 'vide'
        s.append(tx(FX + F.AVX, y + 4, aw, 22, x['Avant'], 11, S['Encre2'], italic=it, coupe=largeur(x['Avant'], 11) + 6 > aw))
        if not it:
            s.append(barre(FX + F.AVX, y + 16, min(aw - 4, largeur(x['Avant'], 11)), S['Encre2']))
        xf = FX + F.AVX + aw + 2
        s.append(tx(xf, y + 4, 16, 22, '→', 11, S['Encre2'], align='center'))
        s.append(tx(xf + 18, y + 4, FX + 772 - xf - 18, 22, x['Apres'], 11, S['Encre'], 600, italic=x['Apres'] == 'vide', coupe=True))
        s.append(tx(FX + F.AVX, y + 26, F.ZONE, 34, texte_coupe(x['Pourquoi'], F.ZONE - 5, 10, 2), 10, S['Encre2'], italic=True, valign='top', lh=1.2))
        s += [tx(FX + 784, y + 4, 256, 22, x['Qui'], 11, S['Encre'], align='right'), tx(FX + 784, y + 26, 256, 18, x['Ref'], 10, S['Encre2'], align='right')]
    s.append('</g>')
    s.append(rc(1345, F.FY + 4, 3, 220, S['TraitFort']))
    return svg(s)


# ------------------------------------------------------------------ Scr_HistA4 (feuille blanche, couleurs fixes de Scr_Bordereau)
def maquette_a4():
    BLANC, ENCRE, ENCRE2, ACCENT, TRAIT = F.BLANC, F.ENCRE, F.ENCRE2, F.ACCENT, F.TRAIT
    s = [rc(0, 0, W, H, BLANC), rc(0, 0, W, 44, S['Marque']), ico(ICO['retour'], 22, 14, 16, '#FFFFFF'), tx(46, 4, 100, 36, 'Historique', 11, '#FFFFFF'),
         tx(170, 4, 660, 36, 'Imprimer en A4 paysage, « Ajuster à la page », marges minimales. Une page d\'écran par impression.', 10, '#FFFFFF'),
         tx(860, 4, 36, 36, '', 18, '#FFFFFF'), tx(900, 4, 120, 36, 'Page 1 / 2', 11, '#FFFFFF', align='center'), tx(1024, 4, 36, 36, '›', 18, '#FFFFFF', align='center'),
         rc(1196, 4, 158, 36, '#FFFFFF'), ico2('x_imprimer', 1210, 14, 16, S['Marque'], '#B8610F'), tx(1234, 4, 110, 36, 'Imprimer', 11, S['Marque'], 600)]
    n = len(VUE)
    s += [tx(40, 54, 500, 20, 'HELORA · MIHA · HISTORIQUE DU LOCAL', 10, ACCENT, 600), tx(40, 74, 900, 34, 'Historique du local CHJ/A/N00/001', 18, ENCRE, 600),
          tx(40, 106, 940, 20, f'{n} changements du {VUE[-1]["Jour"]} au {VUE[0]["Jour"]} · sans filtre', 10, ENCRE2),
          tx(1000, 56, 326, 66, 'Édité le 09/12/2026 à 16:40\npar (utilisateur)\nPage 1 / 2', 10, ENCRE2, align='right', valign='top', lh=1.35),
          rc(40, 132, 1286, 2, ACCENT)]
    ident = [('Site', 'nom complet du site (CHJ)'), ('Adresse', 'rue, CP ville (liste des sites)'), ('Bloc · niveau', 'Bloc A · N00'),
             ('Local', 'CHJ/A/N00/001 · test'), ('Service', 'test'), ('Type de local', 'Couloir'), ('Projet actuel du local · N° FM', '000001'), ('Auteurs', 'Anand Reckem')]
    for i, (l, v) in enumerate(ident):
        x, y = 40 + (i % 4) * 322, 142 + (i // 4) * 44
        s += [tx(x, y, 314, 16, l, 9, ENCRE2), tx(x, y + 16, 314, 22, v, 11, ENCRE, 600)]
    s += [rc(40, 232, 1286, 1, TRAIT), rc(40, 242, 1286, 28, ENCRE)]
    for t, x, w in F.COLS4:
        s.append(tx(x + 6, 242, w - 8, 28, t, 10, BLANC, 600))
    cx = {t: (x + 6, w - 8) for t, x, w in F.COLS4}
    for i, r in enumerate(VUE[:F.R4]):
        y = F.Y4 + i * F.HL4
        s.append(rc(40, y + F.HL4 - 1, 1286, 1, TRAIT))
        s.append(tx(cx['N°'][0], y, cx['N°'][1], F.HL4, str(r['N']), 10, ENCRE2))
        s += [tx(cx['Date'][0], y + 9, cx['Date'][1], 16, r['Jour'], 10, ENCRE, 600), tx(cx['Date'][0], y + 25, cx['Date'][1], 14, r['Heure'], 9, ENCRE2)]
        s += [tx(cx['Champ · rubrique'][0], y + 9, cx['Champ · rubrique'][1], 16, r['Champ'], 10, ENCRE, 600, coupe=True),
              tx(cx['Champ · rubrique'][0], y + 25, cx['Champ · rubrique'][1], 14, r['Rubrique'], 9, ENCRE2)]
        for col, v, coul, wt, tl, wm in (('Avant', E.coupe(r['Avant'], 9, F.A4_AV), ENCRE2, 400, 9, 3), ('Après', E.coupe(r['Apres'], 9, F.A4_AP), ENCRE, 600, 9, 3),
                                         ('Par', r['Qui'], ENCRE, 400, 10, 2)):
            x0, w0 = cx[col]
            lignes = texte_coupe(v, w0 - 4, tl, wm).split('\n')
            s.append(tx(x0, y, w0, F.HL4, '\n'.join(lignes), tl, coul, wt, italic=v == 'vide', lh=1.2))
            if col == 'Avant' and v != 'vide':
                px = tl * 4 / 3
                for j, l in enumerate(lignes):
                    yy = y + F.HL4 / 2 - (len(lignes) - 1) * px * 1.2 / 2 + j * px * 1.2 - 1
                    s.append(barre(x0, round(yy, 1), largeur(l, tl), ENCRE2))
        k = 'Source · projet · réf.'
        s += [tx(cx[k][0], y + 9, cx[k][1], 16, r['Source'] + (' · projet ' + r['Projet'] if r['Projet'] else ''), 10, ENCRE),
              tx(cx[k][0], y + 25, cx[k][1], 14, r['Ref'], 9, ENCRE2)]
        x0, w0 = cx['Motif · origine']
        s.append(tx(x0, y, w0, F.HL4, texte_coupe(E.coupe(r['Pourquoi'], 9, F.A4_MO), w0 - 4, 9, 3), 9, ENCRE2, italic=True, lh=1.2))
    leg = re.sub(r'^"|"$', '', F.LEGENDE4)
    s += [tx(40, F.Y4 + F.R4 * F.HL4 + 2, 1286, 16, leg, 9, ENCRE2), rc(40, 730, 1286, 1, TRAIT),
          tx(40, 734, 950, 28, 'Sources : « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le 09/12/2026 à 16:21. '
                               'Généré par MIHA, sans valeur contractuelle.', 9, ENCRE2),
          tx(1000, 734, 326, 28, 'Visa : ................................................', 10, ENCRE2, align='right')]
    return svg(s)


if __name__ == '__main__':
    rendre('maquette_1_local_palettes', maquette_local())
    c, w, h = planche_palette()
    rendre('maquette_2_palette_cas', c, w, h)
    rendre('maquette_3_historique', maquette_historique())
    rendre('maquette_4_fiche_a4', maquette_a4())
    print('maquettes écrites dans', ICI)
