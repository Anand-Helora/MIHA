"""T16, table A : maquettes 1 366 x 768 (thème sombre) de la palette, de Scr_Historique et de la fiche A4 (couleurs fixes), en SVG puis PNG.
Données : rounds/T15/A/historique_001.json (CHJ/A/N00/001, préparé comme colHist par essai_a.prepare). N'écrit que dans rounds/T16/A/.
Usage : python3 -B rounds/T16/A/rendu_a.py"""
import contextlib
import html
import importlib.util
import io
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/rounds/T13/B')
sys.path.insert(0, '/home/claude/norah/tools')
with contextlib.redirect_stdout(io.StringIO()):
    import t13b as B  # noqa: E402  (chrome, tx, rc, ico, largeur, S)
from design import ICO  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


with contextlib.redirect_stdout(io.StringIO()):
    E = _charge('essai_t16a', os.path.join(ICI, 'essai_a.py'))
A = E.A
S, tx, rc, ico, largeur, W, H = B.S, B.tx, B.rc, B.ico, B.largeur, 1366, 768
IC2 = {k: (d, a) for k, t, d, a in B.T.EMBLEMES} if hasattr(B.T, 'EMBLEMES') else {}
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
import a_t13 as AT  # noqa: E402
IC2.update({k: (d, a) for k, t, d, a in AT.ICONES2C})
IC2.update({k: (d, a) for k, d, a in A.ICONES})
H14 = E.prepare(json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json', encoding='utf-8')))
for x in H14:
    x['Sous'] = (x['Tri'][11:16] + ' · MIHA') if x['Source'] == 'MIHA' else 'Heloise V2'
    x['Quand'] = x['Jour'] + (' ' + x['Tri'][11:16] if x['Source'] == 'MIHA' else '')
    x['Ref'] = 'demande ' + x['Pourquoi'].split(' ')[2] if x['Source'] != 'MIHA' else ''
LOTS = {r['cree']: r['Lot'] for r in json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json', encoding='utf-8')) if r['liste'] == 'journal'}
for x in H14:
    if x['Source'] == 'MIHA' and LOTS.get(x['Tri']):
        x['Ref'] = 'lot ' + LOTS[x['Tri']]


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


# ------------------------------------------------------------------ palette (dans la colonne de droite de Scr_Local)
def palette(y, cle, titre, texte, chaud=False):
    s = [rc(1032, y, 302, 96, 'none', S['Bouton'], 1), ico2(cle, 1048, y + 12, 28, S['Encre'], S['Chaud']),
         tx(1090, y + 8, 200, 26, titre, 13, S['Encre'], 600)]
    s.append(tx(1090, y + 34, 220, 56, texte_coupe(texte, 215, 11), 11, S['Chaud'] if chaud else S['Encre2'], valign='top', lh=1.25))
    s.append(ico(ICO['suivant'], 1308, y + 40, 16, S['Encre2']))
    return s


def texte_coupe(t, w, taille):
    """Retour à la ligne aux espaces, comme un Label (3 lignes au plus)."""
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
    return '\n'.join(out[:3])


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
    # liste de gauche (schématique)
    s += [rc(72, 144, 220, 608, S['Surface'], S['Trait'], 1), tx(88, 152, 196, 24, 'Locaux à l\'étage', 11, S['Encre2'], 600)]
    for i, n in enumerate(['001', '002', '003', '004', '005', '006']):
        y = 180 + 32 * i
        if i == 0:
            s += [rc(73, y, 218, 32, S['Actif']), rc(73, y, 3, 32, S['Chaud'])]
        s.append(tx(87, y, 50, 32, n, 11, S['AccentTexte'] if i == 0 else S['Encre'], 600))
    # fiche : titre simple, plus d'onglet
    n_ok = sum(1 for _, rk, rt, ch in AT.RUBRIQUES for c in ch if c[0] in FICHE)
    n_t = sum(len(ch) for *_, ch in AT.RUBRIQUES)
    s += [rc(304, 144, 700, 608, S['Surface'], S['Trait'], 1), tx(332, 150, 214, 38, f'Fiche · {n_ok} sur {n_t} renseignés', 11, S['Encre'], 600),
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
    # colonne de droite : plan 192, lien, séparateur, trois palettes de 96
    s += [rc(1016, 144, 334, 608, S['Surface'], S['Trait'], 1), tx(1032, 156, 302, 22, "Plan d'architecture", 13, S['Encre'], 600),
          tx(1032, 178, 302, 20, 'Indice · date · ARC-PAR', 10, S['Encre2']), rc(1032, 202, 302, 192, S['Fond'], S['Trait'], 1)]
    for i in range(7):  # plan schématique
        s.append(rc(1052 + i * 38, 230, 30, 60 + (i % 3) * 18, 'none', S['Bouton'], 1))
    s += [rc(1052, 330, 262, 40, 'none', S['Bouton'], 1), tx(1032, 398, 160, 24, 'Ouvrir le plan (PDF)', 11, S['AccentTexte'], under=True),
          rc(1032, 428, 302, 1, S['Trait'])]
    s += palette(440, 'influences', 'Influences externes', '17 familles encodées sur 17, toutes à la valeur normale')
    s += palette(544, 'x_elements', 'Éléments', 'n éléments\nd disciplines · photos et fiches')
    s += palette(648, 'x_historique', 'Historique du local', E.resume(H14))
    # cotes de la répartition
    for y0, t in ((202, 'plan 202-394'), (440, 'Influences 440-536'), (544, 'Éléments 544-640'), (648, 'Historique 648-744')):
        s.append(tx(1352, y0 - 2, 14, 12, '', 8, S['Chaud']))
    return svg(s)


def planche_palette():
    """Les cas du résumé, palette seule, à l'échelle 1."""
    cas = [('Normal (données de test)', E.resume(H14), False), ('Un seul changement', E.resume(H14[-1:]), False),
           ('Aucun changement', E.resume([]), False), ('Lecture en cours', E.resume(H14, False, False, True), False),
           ('Journal et Heloise non lus', E.resume(H14, False, False), True), ('Heloise V2 non lu', E.resume(H14, True, False), True),
           ('Journal non lu, rien chez Heloise', E.resume([], False, True), True)]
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
          tx(xt, 98, 860, 22, 'CHJ/A/N00/001 · test · journal MIHA et demandes Heloise V2, lecture seule', 11, S['Encre2']),
          rc(1178, 74, 156, 40, 'none', S['Bouton'], 1), ico2('x_imprimer', 1190, 84, 20, S['Encre'], S['Chaud']), tx(1216, 74, 110, 40, 'Imprimer', 11, S['Encre'], 600),
          rc(56, 128, W - 56, 1, S['Trait'])]
    n, nm = len(H14), sum(1 for x in H14 if x['Source'] == 'MIHA')
    syn = [('Changements', f'{n} ({nm} MIHA, {n - nm} Heloise V2)'), ('Premier · dernier', f'{H14[-1]["Jour"]} · {H14[0]["Jour"]}'),
           ('Auteur', 'Anand Reckem'), ('Projet du local · N° FM', '000001')]
    s.append(rc(72, 140, 1278, 60, S['Surface'], S['Trait'], 1))
    for i, (l, v) in enumerate(syn):
        x = 72 + i * 319
        if i:
            s.append(rc(x, 152, 1, 36, S['Trait']))
        s += [tx(x + 16, 148, 287, 18, l, 10, S['Encre2']), tx(x + 16, 166, 287, 26, v, 13, S['Encre'], 600)]
    # rubriques
    rubs = [(k, t, i, n if not k else sum(1 for x in H14 if x['Rubrique'] == k)) for k, t, i in A.RUBRIQUES]
    rubs = [r for r in rubs if r[3] > 0 or not r[0]]
    for j, (k, t, ic, nn) in enumerate(rubs):
        y = 212 + 40 * j
        on = not k
        if on:
            s.append(rc(72, y, 196, 40, S['Actif']))
        s += [ico2(ic, 80, y + 7, 18, S['AccentTexte'] if on else S['Encre2'], S['Chaud']), tx(106, y + 2, 136, 26, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400),
              tx(242, y + 2, 22, 26, str(nn), 10, S['Encre2'], 600, 'right'), rc(106, y + 30, round(158 * nn / n), 3, S['Chaud'] if on else S['Barre'])]
    # source et année
    s.append(tx(284, 212, 52, 36, 'Source', 10, S['Encre2']))
    for j, (t, on) in enumerate([(f'Toutes · {n}', True), (f'MIHA · {nm}', False), (f'Heloise V2 · {n - nm}', False)]):
        x = 340 + 112 * j
        if on:
            s += [rc(x, 212, 104, 36, S['Actif']), rc(x + 8, 245, 88, 3, S['Chaud'])]
        s.append(tx(x, 212, 104, 33, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400, 'center'))
    s.append(tx(696, 212, 50, 36, 'Année', 10, S['Encre2']))
    ans = sorted({x['An'] for x in H14}, reverse=True)
    for j, (t, on) in enumerate([(f'Tout · {n}', True)] + [(f'{a} · {sum(1 for x in H14 if x["An"] == a)}', False) for a in ans]):
        x = 748 + 80 * j
        if on:
            s += [rc(x, 212, 72, 36, S['Actif']), rc(x + 8, 245, 56, 3, S['Chaud'])]
        s.append(tx(x, 212, 72, 33, t, 10, S['AccentTexte'] if on else S['Encre'], 600 if on else 400, 'center'))
    # en-têtes et frise
    FX = 284
    for x, w, t, al in ((36, 96, 'Date', 'left'), (140, 220, 'Champ · rubrique', 'left'), (372, 400, 'Avant → après · motif ou origine', 'left'),
                        (784, 256, 'Par · demande ou lot', 'right')):
        s.append(tx(FX + x, 256, w, 24, t, 10, S['Encre2'], 600, al))
    s.append("<clipPath id='fr'><rect x='284' y='282' width='1066' height='470'/></clipPath><g clip-path='url(#fr)'>")
    for i, x in enumerate(H14[:8]):
        y = 282 + 64 * i
        s.append(rc(FX + 19, y, 2, 64, S['Trait']))
        s.append(f"<circle cx='{FX + 20}' cy='{y + 13}' r='4' fill='{S['Fond']}' stroke='{S['AccentTexte']}' stroke-width='2'/>")
        s += [tx(FX + 36, y + 4, 96, 22, x['Jour'], 11, S['Encre'], 600), tx(FX + 36, y + 26, 96, 18, x['Sous'], 10, S['Encre2']),
              tx(FX + 140, y + 4, 220, 22, x['Champ'], 11, S['Encre'], 600, coupe=True), tx(FX + 140, y + 26, 220, 18, x['Rubrique'], 10, S['Encre2'])]
        aw = E.avant_w(x['Avant'], x['Apres'])
        it = x['Avant'] == 'vide'
        s.append(tx(FX + 372, y + 4, aw, 22, x['Avant'], 11, S['Encre2'], italic=it, coupe=largeur(x['Avant'], 11) + 12 > aw))
        if not it:
            s.append(barre(FX + 372, y + 16, min(aw - 4, largeur(x['Avant'], 11)), S['Encre2']))
        xf = FX + 372 + aw + 2
        s.append(tx(xf, y + 4, 16, 22, '→', 11, S['Encre2'], align='center'))
        s.append(tx(xf + 18, y + 4, FX + 772 - xf - 18, 22, x['Apres'], 11, S['Encre'], 600, coupe=True))
        s.append(tx(FX + 372, y + 26, 400, 34, texte_coupe(x['Pourquoi'], 395, 10).split('\n')[0] + ('…' if largeur(x['Pourquoi'], 10) > 790 else '')
                    + ('\n' + texte_coupe(x['Pourquoi'], 395, 10).split('\n')[1] if '\n' in texte_coupe(x['Pourquoi'], 395, 10) else ''),
                    10, S['Encre2'], italic=True, valign='top', lh=1.2))
        s += [tx(FX + 784, y + 4, 256, 22, x['Qui'], 11, S['Encre'], align='right'), tx(FX + 784, y + 26, 256, 18, x['Ref'], 10, S['Encre2'], align='right')]
    s.append('</g>')
    s.append(rc(1345, 286, 3, 220, S['TraitFort']))
    return svg(s)


# ------------------------------------------------------------------ Scr_HistA4 (feuille blanche, couleurs fixes de bordereau.py)
def maquette_a4():
    from bordereau import BLANC, ENCRE, ENCRE2, ACCENT, TRAIT
    s = [rc(0, 0, W, H, BLANC), rc(0, 0, W, 44, S['Marque']), ico(ICO['retour'], 22, 14, 16, '#FFFFFF'), tx(46, 4, 90, 36, 'Historique', 11, '#FFFFFF'),
         tx(160, 4, 640, 36, 'Imprimer en A4 paysage, « Ajuster à la page », marges minimales. Une page d\'écran par impression.', 10, '#FFFFFF'),
         rc(1196, 4, 158, 36, '#FFFFFF'), ico2('x_imprimer', 1208, 12, 20, S['Marque'], '#B8610F'), tx(1234, 4, 110, 36, 'Imprimer', 11, S['Marque'], 600)]
    n = len(H14)
    s += [tx(40, 54, 500, 20, 'HELORA · MIHA · HISTORIQUE DU LOCAL', 10, ACCENT, 600), tx(40, 74, 900, 34, 'Historique du local CHJ/A/N00/001', 18, ENCRE, 600),
          tx(40, 106, 940, 20, f'Journal MIHA et demandes Heloise V2 · {n} changements du {H14[-1]["Jour"]} au {H14[0]["Jour"]} · sans filtre', 10, ENCRE2),
          tx(1000, 56, 326, 72, 'Édité le jj/mm/aaaa à hh:mm\npar (utilisateur)\nPage 1 / 1', 10, ENCRE2, align='right', valign='top', lh=1.35),
          rc(40, 132, 1286, 2, ACCENT)]
    ident = [('Site', 'nom complet du site (CHJ)'), ('Adresse', 'liste des sites : rue, CP ville'), ('Bloc · niveau', 'Bloc A · N00'),
             ('Local', 'CHJ/A/N00/001 · test'), ('Service', 'test'), ('Type de local', 'Couloir'), ('Projet · N° FM', '000001'), ('Auteur', 'Anand Reckem')]
    for i, (l, v) in enumerate(ident):
        x, y = 40 + (i % 4) * 322, 142 + (i // 4) * 46
        s += [tx(x, y, 314, 16, l, 9, ENCRE2), tx(x, y + 16, 314, 22, v, 11, ENCRE, 600)]
    s += [rc(40, 236, 1286, 1, TRAIT), rc(40, 250, 1286, 28, ENCRE)]
    for t, x, w, *_ in A.COLS4:
        s.append(tx(x + 6, 250, w - 6, 28, t, 10, BLANC, 600))
    for i, r in enumerate(H14[:A.R4]):
        y = A.Y4 + i * A.HL4
        s.append(rc(40, y + A.HL4 - 1, 1286, 1, TRAIT))
        vals = [r['Quand'], r['Rubrique'], r['Champ'], r['Avant'], r['Apres'], r['Qui'], r['Pourquoi'], r['Ref']]
        for (t, x, w, _, taille, st), v in zip(A.COLS4, vals):
            lignes = texte_coupe(v, w - 8, taille).split('\n')[:2]
            col = ENCRE2 if st == 'avant' else ENCRE
            s.append(tx(x + 6, y, w - 8, A.HL4, '\n'.join(lignes), taille, col, 600 if st == 'g' else 400, italic=v == 'vide', lh=1.15))
            if st == 'avant' and v != 'vide':
                nl = len(lignes)
                for j, l in enumerate(lignes):
                    yy = y + A.HL4 / 2 - (nl - 1) * taille * 4 / 3 * 1.15 / 2 + j * taille * 4 / 3 * 1.15 - 2
                    s.append(barre(x + 6, round(yy, 1), largeur(l, taille), ENCRE2))
    s += [tx(40, A.Y4 + A.R4 * A.HL4 + 6, 1286, 20, "Valeur barrée : valeur avant le changement ; en gras : valeur après. Heloise V2 : demande de changement de nom ou de service faite dans l'ancienne application (date sans heure).", 9, ENCRE2),
          rc(40, 730, 1286, 1, TRAIT),
          tx(40, 734, 900, 28, 'Sources : listes SharePoint « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le jj/mm/aaaa. Document généré par MIHA, sans valeur contractuelle.', 9, ENCRE2),
          tx(1000, 734, 326, 28, 'Visa : ................................................', 10, ENCRE2, align='right')]
    return svg(s)


def planche_icones():
    s = [rc(0, 0, 760, 150, S['Fond']), rc(380, 0, 380, 150, '#F3F6F6')]
    for j, (k, d, a) in enumerate(A.ICONES):
        for sombre, x0 in ((True, 20), (False, 400)):
            tr, ac = ('#E4EEEE', '#E39A4B') if sombre else ('#044550', '#B8610F')
            x = x0 + j * 120
            s += [ico(d, x, 20, 24, tr, ac, a), ico(d, x + 40, 20, 48, tr, ac, a),
                  tx(x, 100, 110, 20, k, 10, '#A3B8BA' if sombre else '#4A6166')]
    return svg(s, 760, 150)


if __name__ == '__main__':
    rendre('maquette_1_local_palettes', maquette_local())
    c, w, h = planche_palette()
    rendre('maquette_2_palette_cas', c, w, h)
    rendre('maquette_3_historique', maquette_historique())
    rendre('maquette_4_fiche_a4', maquette_a4())
    rendre('icones_t16', planche_icones(), 760, 150)
    print('maquettes écrites dans', ICI)
