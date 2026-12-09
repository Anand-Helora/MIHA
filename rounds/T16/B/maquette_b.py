"""MIHA, T16, table B : maquettes 1 366 x 768 (thème sombre, comme T13) et fiche A4 blanche, en SVG puis PNG (rsvg-convert).
Données : rounds/T15/A/historique_001.json (CHJ/A/N00/001), préparées par les fonctions de simulation d'essai_b.py.
Écrit seulement dans rounds/T16/B/. Usage : python3 rounds/T16/B/maquette_b.py"""
import contextlib
import io
import os
import subprocess
import sys
from datetime import datetime

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
sys.path.insert(0, '/home/claude/norah/tools')
with contextlib.redirect_stdout(io.StringIO()):
    import essai_b as E
    import rendu as R
from rendu import S, X, I2, ICO
B = E.B
I2.update(B.ICONES)


class Svg(R.Svg):
    def ecrire(s, nom):
        s.o.append('</svg>')
        p = os.path.join(ICI, nom + '.svg')
        open(p, 'w', encoding='utf-8').write(''.join(s.o))
        subprocess.run(['rsvg-convert', '-w', str(s.w), '-h', str(s.h), p, '-o', os.path.join(ICI, nom + '.png')], check=True)


def donnees():
    import json
    d = json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json', encoding='utf-8'))
    libs = {'Surface': 'Dimensions', 'Périmètre': 'Dimensions', 'Hauteur sous plafond': 'Dimensions', 'Type de local': 'Usage',
            'Type de sol': 'Usage', 'Fauteuils': 'Usage', "Groupe d'extraction": 'Technique', 'Protection incendie': 'Sécurité',
            'Amiante': 'Sécurité', 'RX': 'Sécurité'}
    return E.colhist(d, libs)


H = donnees()
MAINTENANT = datetime(2026, 12, 9, 16, 30)
FICHE_001 = {'nom': 'test', 'service': 'test', 'existe': 'Oui', 'code': '001', 'bu': 'CHJ/A/N00 · 171', 'surface': '87,1', 'perim': '37,6', 'hsp': '2,7',
             'type': 'Couloir', 'sol': 'Bois', 'nbfaut': '0', 'extr': 'Oui', 'ge': '07.1', 'feu': '30 min', 'amiante': 'Oui', 'rx': 'Oui', 'dang': 'Non'}


def coupe2(txt, w, pt, gras=False, n=2):
    """Retour à la ligne comme une étiquette Wrap = true de hauteur fixe : au plus n lignes, la suite est masquée."""
    lignes, cur = [], ''
    for mot in str(txt).split(' '):
        if cur and R.larg(cur + ' ' + mot, pt, gras) * 1.1 > w - 5:
            lignes.append(cur)
            cur = mot
        else:
            cur = (cur + ' ' + mot) if cur else mot
    lignes.append(cur)
    return lignes[:n]


def bloc(g, x, y, w, h, txt, pt, c, gras=False, it=False):
    ls = coupe2(txt, w, pt, gras)
    lh = pt * 4 / 3 * 1.3
    y0 = y + h / 2 - len(ls) * lh / 2
    for i, l in enumerate(ls):
        g.t(x, y0 + i * lh, w, lh, l, pt, c, gras, it=it, pad=0)


def palette(g, y, cle, titre, lignes, coul=None):
    gp = B.geo_palette(y)
    g.r(*gp['fond'], 'none', X['Bouton'])
    d, a = I2[cle]
    g.ico(gp['ico'][0], gp['ico'][1], 28, d, S['Encre'], a, S['Chaud'])
    g.t(*gp['titre'], titre, 13, S['Encre'], True)
    x, yy, w, h = gp['resume']
    for i, l in enumerate(lignes):
        g.t(x, yy + 5 + i * 19.5, w, 19.5, l, 11, coul or S['Encre2'], va='t', pad=0)
    g.ico(gp['chevron'][0], gp['chevron'][1], 16, ICO['suivant'], S['Encre2'])


def ecran_local(nom):
    g = Svg()
    R.entete(g, ['Locaux', 'Pôle Centre', 'Jolimont', 'Bloc A · N00', 'Local 001'])
    R.rail_(g)
    xt = R.retour(g, 'Bloc A · N00')
    g.t(xt, 62, 600, 36, '001 · test', 21, S['Encre'], True)
    g.t(xt, 98, 600, 22, 'CHJ/A/N00/001 · test · 87,1 m²', 11, S['Encre2'])
    R.action(g, False)
    g.r(56, 128, 1310, 1, S['Trait'])
    R.panneau(g, 72, 144, 220, 608)
    g.t(88, 152, 196, 24, "201 locaux à l'étage", 11, S['Encre2'], True)
    for i, (nu, no) in enumerate([('001', 'test')] + R.LISTE_N00[:9]):
        y = 180 + i * 32
        if nu == '001':
            g.r(73, y, 218, 32, X['Actif'])
            g.r(73, y, 3, 32, S['Chaud'])
        g.t(87, y, 50, 32, nu, 11, S['AccentTexte'] if nu == '001' else S['Encre'], True)
        g.t(139, y, 144, 32, no, 10, S['Encre2'])
    R.panneau(g, 304, 144, 700, 608)
    nr = sum(1 for c in R.COLS.values() for x in c if x and x[0] == 'champ' and FICHE_001.get(x[2][0]))
    nt = sum(1 for c in R.COLS.values() for x in c if x and x[0] == 'champ')
    g.t(332, 150, 340, 38, f'Fiche · {nr} sur {nt} renseignés', 11, S['Encre'], True)      # titre simple : plus d'onglet
    g.t(694, 150, 296, 38, '« à compléter » : vide dans HEL-ISE · cadenas : figé', 10, S['Encre2'], align='r')
    g.r(305, 190, 698, 1, S['Trait'])
    R.fiche(g, FICHE_001)
    # colonne de droite, nouvelle répartition
    R.panneau(g, 1016, 144, 334, 608)
    g.t(1032, 156, 302, 22, "Plan d'architecture", 13, S['Encre'], True)
    g.t(1032, 178, 302, 20, 'Indice B · 22/04/2014 · ARC-PAR', 10, S['Encre2'])
    R.plan_vignette(g, 1032, 202, 302, B.PLAN_H)
    g.t(1032, B.LIEN_Y, 160, 24, 'Ouvrir le plan (PDF)', 11, S['AccentTexte'], sous=True)
    g.r(1032, B.SEP_Y, 302, 1, S['Trait'])
    palette(g, B.PAL_Y[0], 'influences', 'Influences externes', ['17 familles encodées sur 17,', 'toutes à la valeur normale'])
    palette(g, B.PAL_Y[1], 'x_elements', 'Éléments', ['Aucun élément dans HEL-Element'])
    palette(g, B.PAL_Y[2], 'x_historique', 'Historique du local', E.resume_palette(H, True, True))
    g.ecrire(nom)


def cas_palette(nom):
    """Planche : la palette dans chacun de ses cas (texte exact de la formule)."""
    cas = [('Complet', H, True, True), ('Journal MIHA non lu', [r for r in H if r['Source'] != 'MIHA'], False, True),
           ('Heloise V2 non lu', [r for r in H if r['Source'] == 'MIHA'], True, False), ('Rien de lu', [], False, False),
           ('Aucun changement', [], True, True), ('Vide, Heloise non lu', [], True, False)]
    g = Svg(1060, 300)
    for i, (t, h, jo, ho) in enumerate(cas):
        x, y = 16 + (i % 3) * 348, 34 + (i // 3) * 140
        g.t(x, y - 28, 320, 24, t, 11, S['Encre2'], True)
        g.brut(f"<g transform='translate({x - 1032} {y - B.PAL_Y[2]})'>")
        palette(g, B.PAL_Y[2], 'x_historique', 'Historique du local', E.resume_palette(h, jo, ho), None if (jo and ho) else S['Chaud'])
        g.brut('</g>')
    g.ecrire(nom)


def ecran_historique(nom, f=None):
    f = f or {'Rub': '', 'Src': '', 'Per': 0}
    v = E.vue(H, f, MAINTENANT)
    g = Svg()
    R.entete(g, ['Locaux', 'Pôle Centre', 'Jolimont', 'Bloc A · N00', 'Local 001', 'Historique'])
    R.rail_(g)
    xt = R.retour(g, 'Local 001')
    g.t(xt, 62, 640, 36, 'Historique du local 001', 21, S['Encre'], True)
    g.t(xt, 98, 760, 22, 'CHJ/A/N00/001 · test · journal MIHA et demandes Heloise de V2, lecture seule', 11, S['Encre2'])
    g.r(1194, 74, 156, 40, 'none', X['Bouton'])
    d, a = I2['x_imprimer']
    g.ico(1208, 84, 20, d, S['Encre'], a, S['Chaud'])
    g.t(1238, 74, 104, 40, 'Imprimer', 11, S['Encre'], True)
    g.r(56, 128, 1310, 1, S['Trait'])
    # synthèse
    g.r(72, 140, 1278, 64, S['Surface'], S['Trait'])
    nm = sum(r['Source'] == 'MIHA' for r in H)
    au = sorted({r['Qui'] for r in H})
    cases = [('Changements', str(len(H)), f'{nm} MIHA · {len(H) - nm} Heloise V2'), ('Dernier changement', H[0]['Jour'], H[0]['Qui'] + ' · ' + H[0]['Contexte']),
             ('Premier changement', H[-1]['Jour'], H[-1]['Qui']), ('Auteur' + ('s' if len(au) > 1 else ''), str(len(au)), ', '.join(au)),
             ('Projet du local', 'aucun', 'pas de projet lié dans HEL-ISE')]
    for i, (c, val, s) in enumerate(cases):
        x = 72 + i * 255
        if i:
            g.r(x, 152, 1, 40, S['Trait'])
        g.t(x + 14, 146, 230, 16, c, 10, S['Encre2'], pad=0)
        g.t(x + 14, 162, 230, 22, val, 13, S['Encre'], True, pad=0)
        g.t(x + 14, 184, 230, 16, s, 10, S['Encre2'], pad=0, coupe=True)
    # filtres
    g.t(72, 216, 184, 24, 'Rubrique', 10, S['Encre2'], True)
    rubs = [('', 'Toutes', len(H))] + [(r, 'Heloise (nom, service)' if r == 'Nom et service Heloise' else r, sum(x['Rubrique'] == r for x in H))
                                     for r in B.RUBRIQUES if any(x['Rubrique'] == r for x in H)]
    yy = 242
    for k, t, n in rubs:
        on = f['Rub'] == k
        if on:
            g.r(72, yy, 184, 30, X['Actif'])
        g.t(84, yy, 150, 30, t, 10, S['AccentTexte'] if on else S['Encre'], on)
        g.t(234, yy, 18 + 5, 30, str(n), 10, S['Encre2'], True, align='r')
        yy += 30
    if f != {'Rub': '', 'Src': '', 'Per': 0}:
        g.t(72, yy + 8, 184, 30, 'Effacer les filtres', 10, S['AccentTexte'], sous=True)

    def puces(x0, titre, items, cle, w):
        g.t(268 if titre == 'Source' else 726, 212, 58, 32, titre, 10, S['Encre2'], True)
        for i, (k, t, n) in enumerate(items):
            on = f[cle] == k
            x = x0 + i * w
            g.r(x, 212, w - 4, 32, X['Actif'] if on else 'none', S['AccentTexte'] if on else S['Trait'])
            g.t(x + 12, 212, w - 54, 32, t, 10, S['AccentTexte'] if on else S['Encre'], on)
            g.t(x + w - 42, 212, 30 + 5, 32, str(n), 10, S['Encre2'], True, align='r')
    puces(322, 'Source', [('', 'Toutes', len(H)), ('MIHA', 'MIHA', nm), ('Heloise V2', 'Heloise V2', len(H) - nm)], 'Src', 130)
    puces(784, 'Période', [(k, t, len(E.vue(H, {'Rub': '', 'Src': '', 'Per': k}, MAINTENANT))) for k, t in B.PERIODES], 'Per', 184)
    if v:
        g.t(B.GX, 250, 400, 24, (f'{len(v)} sur {len(H)} changements' if len(v) != len(H) else f'{len(H)} changements') + ', du plus récent au plus ancien',
            10, S['Encre2'])
    # frise
    x0, y0 = B.GX, B.GY
    for i, r in enumerate(v[:8]):
        y = y0 + i * B.HL
        cx = B.CX
        g.r(x0 + 19, y, 2, 13 if r['Fin'] else min(B.HL, y0 + B.GH - y), S['Trait'])
        g.brut(f"<circle cx='{x0 + 20}' cy='{y + 13}' r='4' fill='{S['Fond']}' stroke='{S['AccentTexte']}' stroke-width='2'/>")
        g.t(x0 + cx['date'][0], y + 2, cx['date'][1], 22, r['Jour'], 11, S['Encre'], True)
        g.t(x0 + cx['date'][0], y + 24, cx['date'][1], 18, r['Heure'], 10, S['Encre2'])
        g.t(x0 + cx['champ'][0], y + 2, cx['champ'][1], 22, r['Champ'], 11, S['Encre'], True, coupe=True)
        g.t(x0 + cx['champ'][0], y + 24, cx['champ'][1], 18, r['Rubrique'], 10, S['Encre2'], coupe=True)
        xa = x0 + cx['chg'][0]
        g.t(xa, y + 2, r['AvantW'], 22, r['Avant'], 11, S['Encre2'], coupe=True)
        if r['Avant'] != 'vide':
            lw = min(R.larg(r['Avant'], 11) * 1.08, r['AvantW'] - 2)
            g.r(xa, y + 14, lw, 1, S['Encre2'])
        xf = xa + r['AvantW'] + 2
        g.t(xf, y + 2, 18, 22, '→', 11, S['Encre2'], align='c')
        g.t(xf + 20, y + 2, x0 + cx['chg'][0] + cx['chg'][1] - xf - 20, 22, r['Apres'], 11, S['Encre'], True, coupe=True)
        for k, l in enumerate(coupe2(r['Pourquoi'], cx['chg'][1], 10)):
            g.t(xa, y + 24 + k * 17, cx['chg'][1], 17, l, 10, S['Encre2'], it=True, pad=0)
        g.t(x0 + cx['qui'][0], y + 2, cx['qui'][1], 22, r['Qui'], 11, S['Encre'])
        g.t(x0 + cx['qui'][0], y + 24, cx['qui'][1], 18, r['Source'], 10, S['Encre2'])
        g.t(x0 + cx['ref'][0], y + 2, cx['ref'][1], 22, r['Ref'], 10, S['Encre2'], coupe=True)
        g.r(x0 + 32, y + B.HL - 1, B.GW - 48, 1, X['Ligne'])
    if len(v) > 8:
        g.r(x0 + B.GW - 8, y0 + 4, 4, 120, X['TraitFort'], rx=2)
    if not v:
        g.t(x0, 330, B.GW, 32, 'Aucun changement ne correspond aux filtres', 15, S['Encre'], True, align='c')
        g.t(x0 + 200, 366, B.GW - 400, 40, 'Choisissez « Toutes » ou effacez les filtres.', 11, S['Encre2'], align='c')
    g.ecrire(nom)


def fiche_a4(nom, f=None, page=1):
    f = f or {'Rub': '', 'Src': '', 'Per': 0}
    v = E.vue(H, f, MAINTENANT)
    pages = max(1, -(-len(v) // B.R4))
    BL, EN, E2, AC, TR = B.BLANC, B.ENCRE, B.ENCRE2, B.ACCENT, B.TRAIT
    g = Svg(fond=BL)
    # barre d'outils (masquée à l'impression)
    g.r(0, 0, 1366, 44, S['Marque'])
    g.ico(22, 14, 16, ICO['retour'], '#FFFFFF')
    g.t(46, 4, 100, 36, 'Historique', 11, '#FFFFFF')
    g.t(170, 4, 660, 36, "Imprimer en A4 paysage, « Ajuster à la page », marges minimales. Une page d'écran par impression.", 10, '#FFFFFF')
    if pages > 1:
        g.t(900, 4, 120, 36, f'Page {page} / {pages}', 11, '#FFFFFF', align='c')
        g.t(1024, 4, 36, 36, '›', 18, '#FFFFFF', align='c')
    g.r(1196, 4, 158, 36, '#FFFFFF')
    d, a = I2['x_imprimer']
    g.ico(1210, 12, 20, d, S['Marque'], a, '#B8610F')
    g.t(1238, 4, 106, 36, 'Imprimer', 11, S['Marque'], True)
    # feuille
    g.t(40, 54, 500, 20, 'HELORA · MIHA · HISTORIQUE DU LOCAL', 10, AC, True)
    g.t(40, 74, 900, 34, 'Historique du local CHJ/A/N00/001', 18, EN, True)
    g.t(40, 106, 900, 20, f'{len(v)} changements · 1 auteur : Anand Reckem', 10, E2)
    g.t(1000, 56, 326, 66, 'Édité le 09/12/2026 à 16:30', 10, E2, align='r', va='t')
    g.t(1000, 72, 326, 66, 'par Anand Reckem', 10, E2, align='r', va='t')
    g.t(1000, 88, 326, 66, f'Page {page} / {pages}', 10, E2, align='r', va='t')
    g.r(40, 132, 1286, 2, AC)
    filtre = ' · '.join(x for x in ((f"rubrique {f['Rub']}" if f['Rub'] else ''), (f"source {f['Src']}" if f['Src'] else ''),
                                    dict(B.PERIODES)[f['Per']] if f['Per'] else '') if x) or 'aucun, historique complet'
    ident = [('Site', 'CHU Jolimont (CHJ)'), ('Adresse', 'Rue Ferrer 159, 7100 Haine-Saint-Paul'), ('Bloc · niveau', 'Bloc A · N00'),
             ('Local', 'CHJ/A/N00/001 · test'), ('Service', 'test'), ('Projet · N° FM', 'non renseigné'),
             ('Changements imprimés', f'{len(v)} sur {len(H)} · {v[-1]["Jour"]} → {v[0]["Jour"]}' if v else 'aucun'), ('Filtre', filtre)]
    for i, (lib, val) in enumerate(ident):
        x, y = 40 + (i % 4) * 322, 142 + (i // 4) * 44
        g.t(x, y, 314, 16, lib, 9, E2)
        g.t(x, y + 16, 314, 22, val, 11, EN, True, coupe=True)
    g.r(40, 232, 1286, 1, TR)
    g.r(40, 242, 1286, 28, EN)
    for t, x, w in B.COLS4:
        g.t(x + 6, 242, w - 8, 28, t, 10, BL, True)
    lignes = v[(page - 1) * B.R4: page * B.R4]
    c = {t: (x + 6, w - 8) for t, x, w in B.COLS4}
    for i, r in enumerate(lignes):
        y = B.Y4 + i * B.HL4
        g.r(40, y + B.HL4 - 1, 1286, 1, TR)
        g.t(*c['N°'][:1], y, c['N°'][1], B.HL4, str(r['N']), 10, E2, pad=0)
        g.t(c['Date'][0], y + 3, c['Date'][1], 16, r['Jour'], 10, EN, True, pad=0)
        g.t(c['Date'][0], y + 19, c['Date'][1], 14, r['Heure'], 9, E2, pad=0)
        g.t(c['Champ · rubrique'][0], y + 3, c['Champ · rubrique'][1], 16, r['Champ'], 10, EN, True, pad=0, coupe=True)
        g.t(c['Champ · rubrique'][0], y + 19, c['Champ · rubrique'][1], 14, r['Rubrique'], 9, E2, pad=0, coupe=True)
        bloc(g, c['Avant'][0], y, c['Avant'][1], B.HL4, r['Avant'], 10, E2)
        if r['Avant'] != 'vide':
            ls = coupe2(r['Avant'], c['Avant'][1], 10)
            lh = 10 * 4 / 3 * 1.3
            for k, l in enumerate(ls):
                g.r(c['Avant'][0], y + B.HL4 / 2 - len(ls) * lh / 2 + k * lh + lh / 2, R.larg(l, 10) * 1.08, 1, E2)
        bloc(g, c['Après'][0], y, c['Après'][1], B.HL4, r['Apres'], 10, EN, True)
        bloc(g, c['Par'][0], y, c['Par'][1], B.HL4, r['Qui'], 10, EN)
        g.t(c['Source · réf.'][0], y + 3, c['Source · réf.'][1], 16, r['Source'], 10, EN, pad=0)
        g.t(c['Source · réf.'][0], y + 19, c['Source · réf.'][1], 14, r['Ref'], 9, E2, pad=0, coupe=True)
        bloc(g, c['Motif · origine'][0], y, c['Motif · origine'][1], B.HL4, r['Pourquoi'], 9, E2, it=True)
    g.t(40, B.Y4 + B.R4 * B.HL4 + 2, 1286, 16, 'Avant barré : valeur remplacée. « vide » : champ non renseigné. Heure absente : demande Heloise de V2, '
        'dont seuls le nom et le service qui changent sont indiqués.', 9, E2, pad=0)
    g.r(40, 730, 1286, 1, TR)
    g.t(40, 734, 900, 28, 'Sources : « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le '
        '09/12/2026 à 16:21. Généré par MIHA.', 9, E2)
    g.t(1000, 734, 326, 28, 'Visa : ................................................', 10, E2, align='r')
    g.ecrire(nom)


def icones(nom):
    g = Svg(360, 120)
    for j, (fond, tr, ac) in enumerate(((S['Fond'], S['Encre'], S['Chaud']), ('#FFFFFF', '#044550', '#B8610F'))):
        g.r(j * 180, 0, 180, 120, fond)
        for i, k in enumerate(('x_historique', 'x_imprimer')):
            d, a = I2[k]
            g.ico(j * 180 + 20 + i * 80, 20, 48, d, tr, a, ac)
            g.ico(j * 180 + 34 + i * 80, 80, 24, d, tr, a, ac)
    g.ecrire(nom)


if __name__ == '__main__':
    ecran_local('maquette_1_local_palettes')
    cas_palette('maquette_2_palette_cas')
    ecran_historique('maquette_3_historique')
    ecran_historique('maquette_4_historique_filtre', {'Rub': 'Sécurité', 'Src': 'MIHA', 'Per': 0})
    fiche_a4('maquette_5_fiche_a4_page1')
    icones('icones_t16')
    print(sorted(f for f in os.listdir(ICI) if f.endswith('.png')))
