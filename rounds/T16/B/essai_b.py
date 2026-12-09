"""MIHA, T16, essai de la table B (t16_b.py) : palette « Historique du local », Scr_Historique, Scr_HistA4.

Régénère v7 en mémoire comme tools/miha_t15.py (miha_t13 -> optim T14 -> types IfError -> t15_c -> t15), vérifie que c'est
bien v7, applique t16_b après t15, passe le tout dans bloc() de miha_t14, puis vérifie :
  1. YAML valide (yaml.safe_load) de chaque écran, nouveaux compris ;
  2. fxcheck sur toutes les formules de l'appli (écrans et App.Formulas), to_fr sur les formules nouvelles ou modifiées ;
  3. noms de contrôles uniques dans toute l'appli ;
  4. IfError : la branche d'erreur rend le même type que la branche normale (formules nouvelles ou modifiées) ;
  5. Concurrent : ni UpdateContext, ni collection ou variable affectée dans deux branches ;
  6. aucune formule sur une ligne YAML qui contient « : » ou « # » sans bloc |- ;
  7. contrôles supprimés réellement absents, plus aucune référence à locVue, loc_galHist… ; écrans non visés identiques ;
     Scr_Local : propriétés changées, ajoutées ou retirées limitées à une liste fermée ;
  8. colHist : colonnes identiques (journal et Heloise) dans les trois copies, copies identiques, construite nulle part ailleurs ;
  9. cache de la fiche et lectures : les 3 formules de lecture ne diffèrent que par la préparation de colHist ; aucune
     lecture SharePoint dans les nouveaux écrans ;
 10. invalidation après écriture (Relire, Utilisation, Réécrire le journal) conservée ;
 11. géométrie exacte de la colonne de droite (plan, séparateur, trois palettes), sans chevauchement ;
 12. aucune recherche de collection par ligne dans les galeries de l'historique (page et A4) ;
 13. simulation sur rounds/T15/A/historique_001.json : colHist (14 lignes, rubriques, contextes), filtres, résumé exact de la
     palette dans tous ses cas (largeur de chaque ligne), pagination A4, valeurs courtes jamais coupées (page et Scr_Etage) ;
 14. navigation : entrées et retours ; gHistF toujours posé en entier ; une seule condition de filtre.
Usage : python3 rounds/T16/B/essai_b.py
"""
import contextlib
import importlib.util
import io
import json
import math
import os
import re
import sys
from datetime import datetime, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/tools')
import yaml  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t15 as M15          # même chaîne que la production (miha_t13, optim, t15_c, t15, types_iferror, bloc)
M, O = M15.M, M15.O
from fxcheck import check  # noqa: E402
from fx_fr import to_fr  # noqa: E402
import a_t13 as A  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


E14 = _charge('essai_t14', '/home/claude/norah/rounds/T14/F/essai.py')   # controles, args_haut, verifie_concurrent
B = _charge('t16_b', os.path.join(ICI, 't16_b.py'))
V7 = '/home/claude/norah/v7'
PAR_LIGNE = re.compile(r'\b(LookUp|Filter|CountIf|CountRows|Sum|Distinct|Sort|SortByColumns|ForAll|AddColumns|First|Last|Split|LargeurTexte|Text|Concat)\(')
SP = ("'HEL-", "'MIHA - ", "'Heloise", "'Liste des", "PRISME", "'BIM-", "'REF_", "Collect('", "Patch('", "Remove(", "SubmitForm")


# ---------------------------------------------------------------- outils
def derniere(branche):
    parts, prof, cur, q = [], 0, '', None
    for c in branche:
        if q:
            cur += c
            q = None if c == q else q
            continue
        if c in '"\'':
            q = c
        elif c in '([{':
            prof += 1
        elif c in ')]}':
            prof -= 1
        elif c == ';' and prof == 0:
            parts.append(cur)
            cur = ''
            continue
        cur += c
    s = (cur if cur.strip() else parts[-1]).strip()
    if re.match(r'^(Set|Navigate|Select|Reset|true|false)\b', s):
        return 'booléen'
    if re.match(r'^(Clear|ClearCollect|Collect|RemoveIf|UpdateIf|Patch)\(', s):
        return 'table'
    if s.startswith('"') or re.match(r'^(NbFr|Text|Concatenate)\(', s):
        return 'texte'
    return 'autre:' + s[:30]


def cles_record(rec):
    """Clés de premier niveau d'un enregistrement Power Fx « {a: …, b: …} »."""
    assert rec.startswith('{') and rec.endswith('}')
    corps, cles, prof, q, cur = rec[1:-1], [], 0, None, ''
    for c in corps + ',':
        if q:
            q = None if c == q else q
            cur += c
            continue
        if c in '"\'':
            q = c
        elif c in '([{':
            prof += 1
        elif c in ')]}':
            prof -= 1
        if c == ',' and prof == 0:
            cles.append(cur.split(':', 1)[0].strip())
            cur = ''
            continue
        cur += c
    return cles


def fin_appel(s, i):
    """Indice juste après la parenthèse fermante de l'appel dont la parenthèse ouvrante est s[i]."""
    prof, q = 0, None
    while i < len(s):
        c = s[i]
        if q:
            q = None if c == q else q
        elif c in '"\'':
            q = c
        elif c in '([{':
            prof += 1
        elif c in ')]}':
            prof -= 1
            if prof == 0:
                return i + 1
        i += 1
    raise ValueError


def records_de(seg):
    """Le dernier argument de chaque With(...) qui suit « ForAll(…As j » et « ForAll(…As h » : l'enregistrement de colHist."""
    out = []
    for var in ('j', 'h'):
        k = seg.index(f'As {var}, ')
        rec_fin = seg.index('}))', k) if var == 'j' else seg.index('})))', k)
        debut = seg.rfind(', {Tri: ', k, rec_fin) + 2
        out.append(seg[debut:rec_fin + 1])
    return out


def largeur(t, taille, gras=False):
    """Copie exacte de la fonction LargeurTexte d'App.Formulas."""
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


def coupe(t, taille, w):
    """Copie de l'UDF CoupeTexte."""
    l = largeur(t, taille)
    return t if l <= w else t[:max(1, int(len(t) * (w - 8) / l))] + '…'


# ---------------------------------------------------------------- simulation des formules sur des données réelles
def colhist(donnees, fiche_libs):
    """Préparation de colHist (NOUVEAU_HIST) : journal du local puis Heloise V2 (hors « M… »), tri décroissant."""
    code = 'CHJ/A/N00/001'
    out = []
    for r in donnees:
        if r['liste'] == 'journal' and r['Title'] == code:
            a, b = r['Avant'] or 'vide', r['Apres'] or 'vide'
            if r['Champ'].startswith('Influence') or r['Origine'] == 'Influences externes':
                rub = 'Influences externes'
            elif r['Origine'] == B.CU:
                rub = 'Nom et service Heloise'
            else:
                rub = fiche_libs.get(r['Champ'], 'Autre')
            ctx = ('demande Heloise ' + r['Demande'] if r['Demande'] else r['Motif'].split(' : ')[0] if r['Motif'] else r['Origine'] or '')
            pq = (B.CU + (' · ' + r['Motif'] if r['Motif'] else '')) if r['Origine'] == B.CU else (r['Motif'] or r['Origine'])
            ref = 'demande ' + r['Demande'] if r['Demande'] else ('lot ' + r['Lot'] if r['Lot'] else '')
            t = datetime.fromisoformat(r['cree'])
            out.append(dict(Tri=t, Jour=t.strftime('%d/%m/%Y'), Heure=t.strftime('%H:%M'), Qui='Anand Reckem', Champ=r['Champ'], Avant=a, Apres=b,
                            Rubrique=rub, Source='MIHA', Ref=ref, Contexte=ctx, Pourquoi=pq))
        if r['liste'] == 'heloise' and r['Room_Number'] == code and not r['ID_Request'].startswith('M'):
            rn, sn, rp, sp = (r[k] or 'vide' for k in ('Room_Name', 'Service_Name', 'Room_Projete', 'Service_Projeté'))
            dn, ds = rn != rp, sn != sp
            champ = 'Nom et service' if dn == ds else 'Service' if ds else 'Nom du local'
            av = f'{rn} · {sn}' if dn == ds else sn if ds else rn
            ap = f'{rp} · {sp}' if dn == ds else sp if ds else rp
            t = datetime.fromisoformat(r['cree'])
            out.append(dict(Tri=t, Jour=t.strftime('%d/%m/%Y'), Heure='', Qui='Anand Reckem', Champ=champ, Avant=av, Apres=ap,
                            Rubrique='Nom et service Heloise', Source='Heloise V2', Ref='demande ' + r['ID_Request'],
                            Contexte='demande Heloise ' + r['ID_Request'] + ' (V2)', Pourquoi='Demande Heloise (V2)'))
    return sorted(out, key=lambda x: x['Tri'], reverse=True)


def resume_palette(h, jo, ho):
    """Texte exact de loc_lblNHist (RESUME), ligne par ligne."""
    n = len(h)
    if not jo and not ho:
        return ['Historique non lu', 'Rouvrez le local pour relire']
    if n == 0 and jo and ho:
        return ['Aucun changement', 'ni dans le journal MIHA', 'ni dans Heloise V2']
    if n == 0:
        return ['Aucun changement lu', 'Heloise V2 non lu' if jo else 'Journal MIHA non lu']
    d = h[0]
    return [f'{n} changement' + ('s' if n > 1 else '') + ', dernier le', coupe(d['Jour'] + ' · ' + d['Qui'], 11, B.LARGE),
            coupe(d['Contexte'], 11, B.LARGE) if jo and ho else ('Heloise V2 non lu' if jo else 'Journal MIHA non lu')]


def vue(h, f, maintenant):
    v = [r for r in h if (not f['Rub'] or r['Rubrique'] == f['Rub']) and (not f['Src'] or r['Source'] == f['Src'])
         and (not f['Per'] or r['Tri'] >= maintenant - timedelta(days=30.44 * f['Per']))]
    for i, r in enumerate(v, 1):
        la, lb = math.ceil(largeur(r['Avant'], 11) * 1.1) + 6, math.ceil(largeur(r['Apres'], 11, True) * 1.1) + 6
        r = dict(r, N=i, Fin=i == len(v), AvantW=la if la <= B.AV_COURT else min(la, max(B.AV_COURT, B.ZONE - 20 - lb)))
        v[i - 1] = r
    return v


# ---------------------------------------------------------------- essai
def main():
    err = []
    doit = lambda c, m: c or err.append(m)  # noqa: E731
    with contextlib.redirect_stdout(io.StringIO()):
        ecr = M.ecrans()
    # 0. la régénération en mémoire est bien v7 (seule GardeImg, dessin calculé, peut varier d'un tirage à l'autre)
    en0 = M15.F.formules(M15.C.formules(O.formules(M.formulas())))
    sans_garde = lambda t: [l for l in t.split('\n') if not l.startswith('GardeImg = ')]  # noqa: E731
    doit(sans_garde(en0) == sans_garde(open(f'{V7}/App.Formulas.en.pfx', encoding='utf-8').read()), 'App.Formulas régénérées différentes de v7')
    en1 = B.formules(en0)
    avant, apres = {}, {}
    for nom, y in ecr:
        y15 = M15.F.ecran(nom, M15.C.ecran(nom, M15.types_iferror(nom, O.ecran(nom, y))))
        avant[nom] = M15.bloc(y15)
        doit(avant[nom] == open(f'{V7}/screens/{nom}.yaml', encoding='utf-8').read(), f'{nom} : régénéré différent de v7')
        y16 = B.ecran(nom, y15)
        # 6 (sortie de t16 avant bloc) : toute ligne nouvelle « Prop: =… » avec « : » serait refusée sans bloc
        for ln in y16.split('\n'):
            m = re.match(r'^\s+([A-Za-z]+): =(.*)$', ln)
            if m and (': ' in m.group(2) or ' #' in m.group(2)) and ln not in y15:
                err.append(f'{nom} : formule nouvelle sur une ligne avec « : » {ln.strip()[:60]}')
        apres[nom] = M15.bloc(y16)
    for nom, y in B.nouveaux():
        apres[nom] = M15.bloc(y)
        doit(apres[nom] == y, f'{nom} : bloc() a dû réécrire une ligne (le générateur doit déjà émettre |-)')

    # 1, 2, 4, 5, 6 sur chaque écran
    tous_noms = []
    for nom, y in apres.items():
        try:
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            err.append(f'{nom} : YAML invalide {e}')
            continue
        for ln in y.split('\n'):
            m = re.match(r'^\s+([A-Za-z]+): (=.*)$', ln)
            if m and (': ' in m.group(2) or ' #' in m.group(2)):
                err.append(f'{nom} : ligne simple avec « : » {ln.strip()[:60]}')
        tous_noms += [nom] + re.findall(r'^\s+- ([A-Za-z0-9_]+):\s*$', y, re.M)
        c1, p1 = E14.controles(y)
        p0 = E14.controles(avant[nom])[1] if nom in avant else {}
        for k, fx in p1.items():
            if check(fx) != 'ok':
                err.append(f'{nom}.{k} : fxcheck {check(fx)}')
            if p0.get(k) == fx:
                continue
            try:
                to_fr(fx)
            except Exception as e:  # noqa: BLE001
                err.append(f'{nom}.{k} : to_fr {e}')
            for m in re.finditer(r'\bIfError\(', fx):
                br = E14.args_haut(fx[m.start():], len('IfError'))
                ty = [derniere(b) for b in br[:2]]
                if len(br) < 2 or ty[0] != ty[1]:
                    err.append(f'{nom}.{k} : IfError de types différents {ty}')
            err += [f'{nom}.{k} : {p}' for p in E14.verifie_concurrent(fx)]
    # App.Formulas
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en1) if b.strip() and not b.startswith('//')]
    doit(not [b[:50] for b in blocs if check(b.rstrip().rstrip(';')) != 'ok'], 'App.Formulas : bloc déséquilibré')
    try:
        fr = to_fr(en1)
        doit('RubHist = Table(' in fr and 'CoupeTexte(t: Text; taille: Number; w: Number)' in fr, 'App.Formulas fr : ajouts absents')
    except Exception as e:  # noqa: BLE001
        err.append(f'to_fr App.Formulas : {e}')
    ajout = ''.join(f',\n  {{k: "{k}", d: "{d}", a: "{a}"}}' for k, (d, a) in B.ICONES.items())
    doit(en1 == en0.replace(B.FIN_ICONES, B.FIN_ICONES[:-3] + ajout + '\n);') + '\n' + '\n'.join(B.FORMULES), 'App.Formulas : ajouts hors liste')
    doit(en1.count('{k: "x_historique"') == 1 and en1.count('{k: "x_imprimer"') == 1, 'icônes absentes')
    for k, (d, a) in B.ICONES.items():
        svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' "
               f"stroke-linejoin='round'><path d='{d}' stroke='#E4EEEE'/><path d='{a}' stroke='#E39A4B'/></svg>")
        doit(len(svg) <= 360, f'icône {k} trop lourde ({len(svg)} octets)')
        nums = [float(x) for x in re.findall(r'-?\d*\.?\d+', d + ' ' + a)]
        doit(all(-9 <= x <= 24 for x in nums), f'icône {k} hors grille')
    # 3. noms uniques
    doubles = sorted({n for n in tous_noms if tous_noms.count(n) > 1})
    doit(not doubles, f'noms en double : {doubles[:6]}')

    # 7. suppression, références, écrans non visés
    for nom in apres:
        if nom in avant and nom not in B.TRAITE:
            doit(apres[nom] == avant[nom], f'{nom} : écran non visé modifié')
        for mot in ('locVue',) + B.SUPPRIMES + ('loc_rectHSep', 'loc_lblHQuand', 'loc_lblHQuoi', 'loc_lblHPourquoi'):
            doit(not re.search(rf'\b{mot}\b', apres[nom]), f'{nom} : {mot} encore présent')
    c0, p0 = E14.controles(avant['Scr_Local'])
    c1, p1 = E14.controles(apres['Scr_Local'])
    n0, n1 = [n for n, _, _ in c0], [n for n, _, _ in c1]
    partis = [n for n in n0 if n not in n1]
    venus = [n for n in n1 if n not in n0]
    doit(sorted(partis) == sorted(B.SUPPRIMES + ('loc_rectHSep', 'loc_lblHQuand', 'loc_lblHQuoi', 'loc_lblHPourquoi')), f'contrôles retirés : {partis}')
    doit(venus == ['loc_fondTHist', 'loc_imgTHist', 'loc_lblTHist', 'loc_lblNHist', 'loc_imgCHist', 'loc_btnTHist'], f'contrôles ajoutés : {venus}')
    doit([n for n in n1 if n in n0] == [n for n in n0 if n in n1], 'ordre des contrôles existants changé')
    doit(n1.index('loc_btnTHist') + 1 == n1.index('loc_btnCharger') and n1.index('loc_fondTHist') - 1 == n1.index('loc_btnTElem'),
         'palette Historique mal placée (après Éléments, bouton au premier plan)')
    geo = {}
    for suf, y in (('Infl', B.PAL_Y[0]), ('Elem', B.PAL_Y[1])):
        g = B.geo_palette(y)
        geo.update({(f'loc_fondT{suf}', 'Y'): g['fond'][1], (f'loc_fondT{suf}', 'Height'): 100, (f'loc_btnT{suf}', 'Y'): g['bouton'][1],
                    (f'loc_btnT{suf}', 'Height'): 100, (f'loc_imgT{suf}', 'Y'): g['ico'][1], (f'loc_lblT{suf}', 'Y'): g['titre'][1],
                    (f'loc_lblN{suf}', 'Y'): g['resume'][1], (f'loc_lblN{suf}', 'Height'): 64, (f'loc_imgC{suf}', 'Y'): g['chevron'][1]})
    geo.update({('loc_imgPlan', 'Height'): 164, ('loc_lblPlanOuvrir', 'Y'): 370, ('loc_rectSepD', 'Y'): 406})
    permis = set(geo) | {('Scr_Local', 'OnVisible'), ('loc_btnExtra', 'OnSelect'), ('loc_btnVoir', 'OnSelect'), ('loc_btnAction', 'OnSelect'),
                         ('loc_btnCharger', 'OnSelect'),
                         ('loc_lblVueFiche', 'Color'), ('loc_lblVueFiche', 'FontWeight'), ('loc_lblVueFiche', 'Width'), ('loc_lblNote', 'Text')}
    ajouts = {('loc_lblVueFiche', 'Role'), ('loc_lblVueFiche', 'Wrap')}
    retraits = {('loc_galFiche', 'Visible')}
    for k in set(p0) | set(p1):
        if k[0] in venus or k[0] in partis:
            continue
        if k not in p1:
            doit(k in retraits, f'Scr_Local.{k} : propriété retirée hors liste')
        elif k not in p0:
            doit(k in ajouts, f'Scr_Local.{k} : propriété ajoutée hors liste')
        elif p0[k] != p1[k]:
            doit(k in permis, f'Scr_Local.{k} : propriété changée hors liste')
    for k, v in geo.items():
        doit(p1[k] == str(v), f'géométrie {k} : {p1[k]} au lieu de {v}')
    doit(p1[('loc_lblVueFiche', 'Text')] == p0[('loc_lblVueFiche', 'Text')] and (p1[('loc_lblVueFiche', 'X')], p1[('loc_lblVueFiche', 'Y')]) == ('332', '150'),
         'titre « Fiche · n sur m » déplacé ou changé')
    doit(p1[('loc_lblNote', 'Text')] == 'If(locEdit, "Bascule en pointillés : non renseigné. Clic : Oui, puis Non, puis vide. Cadenas : figé.", '
         '"« à compléter » : vide dans HEL-ISE · cadenas : figé")', 'loc_lblNote')
    doit(all(p1[('loc_lblRejouer', q)] == p0[('loc_lblRejouer', q)] for q in ('X', 'Y', 'Width', 'Visible', 'OnSelect', 'Text')),
         '« Réécrire le journal » déplacé ou changé')
    # Scr_Etage : seul le défaut T15
    ce0, pe0 = E14.controles(avant['Scr_Etage'])
    ce1, pe1 = E14.controles(apres['Scr_Etage'])
    diff = {k for k in set(pe0) | set(pe1) if pe0.get(k) != pe1.get(k)}
    doit(ce0 == ce1 and diff == {('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect'), ('eta_lblHistAvant', 'PaddingRight')},
         f'Scr_Etage : changements hors du correctif {sorted(diff)[:5]}')
    for k in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect')):
        doit(pe1[k] == pe0[k].replace(B.AV_T15, B.AV_T16) and pe1[k].count(B.AV_T16) == 2, f'Scr_Etage {k} : AvantW')

    # 8. colHist
    tout = '\n'.join(apres.values())
    doit(tout.count('ClearCollect(colHist,') == 3 and apres['Scr_Local'].count('ClearCollect(colHist,') == 3, 'colHist construite ailleurs qu\'aux 3 copies')
    doit('Collect(colHist,' not in tout.replace('ClearCollect(colHist,', ''), 'ancien Collect(colHist… restant')
    segs = []
    for k in (('Scr_Local', 'OnVisible'), ('loc_btnExtra', 'OnSelect'), ('loc_btnVoir', 'OnSelect')):
        fx = p1[k]
        a = fx.index('ClearCollect(colHistBrut')
        b = fx.index('Clear(colHistBrut)') + len('Clear(colHistBrut)')
        segs.append(fx[a:b])
        # 9. seule la préparation de colHist (et locVue) change : cache, lectures, clés, invalidations identiques
        attendu = (p0[k].replace(B.ANCIEN_HIST, B.NOUVEAU_HIST).replace(B.ETAGE_KO, B.ETAGE_OK)
                   .replace('UpdateContext({locEdit: false, locVue: "fiche"})', 'UpdateContext({locEdit: false})'))
        doit(fx == attendu, f'{k} : autre chose que la préparation de colHist a changé')
        doit(fx.index('ClearCollect(colInflAff') < a < fx.index('Set(gFicheQuand, Now())'), f'{k} : colHist préparée hors de la lecture')
    doit(len(set(segs)) == 1, 'les 3 copies de colHist diffèrent')
    for s in segs:
        rj, rh = records_de(s)
        doit(tuple(cles_record(rj)) == B.COLONNES and tuple(cles_record(rh)) == B.COLONNES, f'colonnes de colHist : {cles_record(rj)} / {cles_record(rh)}')
    doit(p1[('loc_btnCharger', 'OnSelect')] == p0[('loc_btnCharger', 'OnSelect')].replace(B.ETAGE_KO, B.ETAGE_OK), 'loc_btnCharger')
    doit(p1[('loc_btnAction', 'OnSelect')] == p0[('loc_btnAction', 'OnSelect')].replace('UpdateContext({locEdit: true, locVue: "fiche"})',
                                                                                      'UpdateContext({locEdit: true})'), 'loc_btnAction')
    # cache : la branche rapide (cache valide) ne relit ni ne reconstruit rien
    ov = p1[('Scr_Local', 'OnVisible')]
    rapide = ov[ov.index('If(gFicheCle = CleLocal(gNav)'):ov.index('Set(gFicheCle, ""); Set(gInflCle, "")')]
    doit('colHist' not in rapide and 'Concurrent' not in rapide and "'MIHA" not in rapide, 'branche du cache : lecture ou préparation ajoutée')
    sources = lambda y: sorted(set(re.findall(r"'(?:HEL-[^']*|MIHA - [^']*|Heloise - [^']*|Liste des [^']*|REF_[^']*|BIM-[^']*)'", y)))  # noqa: E731
    doit(sources(avant['Scr_Local']) == sources(apres['Scr_Local']), 'Scr_Local : sources SharePoint changées')
    for nom in B.NOUVEAUX_ECRANS:
        sans_entete = apres[nom].replace("'MIHA - Index de recherche'", '')   # recherche « Aller à » de l'en-tête commun
        doit(not [s for s in SP if s in sans_entete], f'{nom} : lecture ou écriture SharePoint {[s for s in SP if s in sans_entete]}')
        doit('Patch(' not in apres[nom].replace('Patch(r, {N: i', '').replace('Patch(gNav', ''), f'{nom} : Patch inattendu')

    # 10. invalidation
    doit('Select(loc_btnExtra)' in p1[('loc_lblRejouer', 'OnSelect')] and 'Set(gHistCle, "")' in p1[('loc_lblRejouer', 'OnSelect')], 'Réécrire le journal')
    for nom in ('Scr_Relire', 'Scr_Utilisation'):
        doit(O.INVALIDE in apres[nom], f'{nom} : invalidation de la fiche absente')
    doit('Set(gFicheCle, ""); Set(gHistCle, "")' in apres['Scr_Influences'], 'Scr_Influences : Réécrire le journal')

    # 11. géométrie de la colonne de droite
    def boite(c):
        return tuple(int(p1[(c, q)]) for q in ('X', 'Y', 'Width', 'Height'))
    col = boite('loc_rectDroite')
    doit(col == (1016, 144, 334, 608), 'colonne de droite déplacée')
    pile = [boite('loc_lblPlanT'), boite('loc_lblPlanS'), boite('loc_imgPlan'), boite('loc_lblPlanOuvrir'), boite('loc_rectSepD'),
            boite('loc_fondTInfl'), boite('loc_fondTElem'), boite('loc_fondTHist')]
    for a, b in zip(pile, pile[1:]):
        doit(a[1] + a[3] <= b[1], f'chevauchement {a} / {b}')
    for b in pile:
        doit(col[0] <= b[0] and b[0] + b[2] <= col[0] + col[2] and col[1] <= b[1] and b[1] + b[3] <= col[1] + col[3], f'hors colonne {b}')
    doit(boite('loc_fondTHist')[1] + 100 == 744, 'la dernière palette doit finir à 744 comme avant')
    for suf in ('Infl', 'Elem', 'Hist'):
        f, i, t, r, ch, bt = (boite(f'loc_{p}{suf}') for p in ('fondT', 'imgT', 'lblT', 'lblN', 'imgC', 'btnT'))
        doit(f == bt and (i[0], i[1] - f[1], t[0], t[1] - f[1], r[0], r[1] - f[1], r[3], ch[0], ch[1] - f[1]) ==
             (1048, 18, 1090, 10, 1090, 36, 64, 1308, 42), f'palette {suf} : dessin différent des autres')
        doit(r[1] + r[3] <= f[1] + f[3], f'palette {suf} : résumé hors cadre')
    doit(p1[('loc_btnTHist', 'OnSelect')] == B.OUVRIR, 'palette : OnSelect')

    # 12. rien par ligne dans les galeries de l'historique
    for nom, gal in (('Scr_Historique', 'his_galLignes'), ('Scr_HistA4', 'ha4_galLignes')):
        c, p = E14.controles(apres[nom])
        enf = [n for n, _, g in c if g == gal]
        doit(len(enf) >= 10, f'{gal} : enfants introuvables')
        for (n, q), fx in p.items():
            if n in enf and q != 'OnSelect' and PAR_LIGNE.search(fx):
                err.append(f'{nom}.{n}.{q} : calcul par ligne')
        doit(p[(gal, 'Items')] in ('colHistVue', B.LIGNES4), f'{gal} : Items')

    # 14. navigation, gHistF, condition unique
    doit(tout.count('Navigate(Scr_Historique,') == 2 and tout.count('Navigate(Scr_HistA4,') == 1, 'entrées et retours de l\'historique')
    ecrans = set(apres)
    cibles = set(re.findall(r'Navigate\((Scr_\w+)', tout))
    doit(cibles <= ecrans, f'Navigate vers un écran absent : {cibles - ecrans}')
    sets = re.findall(r'Set\(gHistF, (\{[^}]*\})\)', tout)
    doit(sets and all(cles_record(s) == ['Rub', 'Src', 'Per'] for s in sets), f'gHistF posé incomplet : {sets}')
    doit(tout.count(B.COND) == tout.count('ClearCollect(colHistVue') == 5, f'condition de filtre : {tout.count(B.COND)} / 5')
    doit(apres['Scr_HistA4'].count('colHistVue') >= 3 and 'Filter(colHist' not in apres['Scr_HistA4'], 'A4 : doit imprimer la vue filtrée telle quelle')
    doit(not re.search('[\U0001F000-\U0001FFFF☀-➿]', tout + en1[len(en0):]), 'emoji')
    _, pa = E14.controles(apres['Scr_HistA4'])
    feuille = [k for k in pa if k[0].startswith('ha4_') and not any(k[0].startswith(f'ha4_{x}') for x in
               ('rectOutils', 'btn', 'img', 'lblRetour', 'lblConseil', 'lblPrec', 'lblSuiv', 'lblPages', 'lblImprimer', 'tmr', 'fond'))]
    doit(not [k for k in feuille if 'gPal' in pa[k]], f'A4 : couleur de thème dans la feuille {[k for k in feuille if "gPal" in pa[k]][:3]}')

    # textes fixes des nouveaux écrans sur une ligne : jamais coupés (estimation + 10 %, marge droite 5 sauf PaddingRight)
    for nom in B.NOUVEAUX_ECRANS:
        c, p = E14.controles(apres[nom])
        for n, typ, gal in c:
            t = p.get((n, 'Text'), '')
            t = t.replace('" & Text(gFicheQuand, "dd/mm/yyyy à hh:mm") & "', '09/12/2026 à 16:21')
            if not typ.startswith('Label') or not re.fullmatch(r'"[^"]*"', t) or p.get((n, 'Wrap')) != 'false' or not p[(n, 'Width')].isdigit():
                continue
            dispo = int(p[(n, 'Width')]) - int(p.get((n, 'PaddingLeft'), '5')) - int(p.get((n, 'PaddingRight'), '5'))
            besoin = math.ceil(1.1 * largeur(t[1:-1], float(p[(n, 'Size')]), 'Semibold' in p.get((n, 'FontWeight'), '')))
            doit(besoin <= dispo, f'{nom}.{n} : texte fixe coupé ({besoin} > {dispo}) {t[:50]}')
    for t, w, taille in (('Heloise (nom, service)', 184 - 34, 10), ('3 dernières années', 184 - 54, 10), ('Toute la période', 184 - 54, 10),
                         ('Heloise V2', 130 - 54, 10), ('Influences externes', 184 - 34, 10), ('12 derniers mois', 184 - 54, 10), ('lot 20260317-100600-171', B.CX['ref'][1] - 5, 10),
                         ('lot 20260317-100600-171', 180 - 8 - 5, 9), ('14 sur 14 · 14/03/2023 → 18/11/2026', 314 - 5, 11),
                         ('59 changements, du plus récent au plus ancien', 400 - 5, 10)):
        doit(math.ceil(1.1 * largeur(t, taille)) <= w, f'texte coupé : {t} ({math.ceil(1.1 * largeur(t, taille))} > {w})')

    # 13. simulation sur les données réelles de la table A (T15)
    donnees = json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json', encoding='utf-8'))
    libs = {}
    for k, lib, rub in re.findall(r'\{k: "([a-z_]*)", lib: "([^"]*)", rub: "([a-z_]*)"', p1[('Scr_Local', 'OnVisible')]):
        libs.setdefault('titre:' + rub if k == rub else lib, lib if k == rub else rub)
    fiche_libs = {lib: libs.get('titre:' + rub, 'Autre') for lib, rub in libs.items() if not lib.startswith('titre:')}
    h = colhist(donnees, fiche_libs)
    rubs = {r['Rubrique'] for r in h}
    doit(len(h) == 14 and rubs == {'Dimensions', 'Usage', 'Technique', 'Sécurité', 'Influences externes', 'Nom et service Heloise'},
         f'historique_001 : {len(h)} lignes, rubriques {sorted(rubs)}')
    doit(all(r[c] for r in h for c in ('Jour', 'Qui', 'Champ', 'Avant', 'Apres', 'Rubrique', 'Source', 'Ref', 'Contexte', 'Pourquoi')), 'champ vide')
    doit(h[0]['Jour'] == '18/11/2026' and h[0]['Champ'] == 'Nom et service' and h[0]['Avant'] == 'Dégagement · Circulations', 'ligne la plus récente')
    print(f'historique_001.json : {len(h)} lignes ; rubriques : ' + ', '.join(f'{x} {sum(r["Rubrique"] == x for r in h)}' for x in B.RUBRIQUES if x in rubs))
    maintenant = datetime(2026, 12, 9, 16, 30)
    for f, n in (({'Rub': '', 'Src': '', 'Per': 0}, 14), ({'Rub': 'Dimensions', 'Src': '', 'Per': 0}, 3), ({'Rub': '', 'Src': 'Heloise V2', 'Per': 0}, 2),
                 ({'Rub': '', 'Src': '', 'Per': 12}, 2), ({'Rub': 'Sécurité', 'Src': 'MIHA', 'Per': 36}, 3), ({'Rub': 'Usage', 'Src': 'Heloise V2', 'Per': 0}, 0)):
        v = vue(h, f, maintenant)
        doit(len(v) == n and (not v or (v[-1]['Fin'] and sum(r['Fin'] for r in v) == 1 and [r['N'] for r in v] == list(range(1, n + 1)))),
             f'filtre {f} : {len(v)} lignes au lieu de {n}')
    # résumé de la palette : texte exact, 3 lignes au plus, chaque ligne <= LARGE
    cas = {'complet': (h, True, True), 'journal non lu': ([r for r in h if r['Source'] != 'MIHA'], False, True),
           'Heloise non lu': ([r for r in h if r['Source'] == 'MIHA'], True, False), 'rien de lu': ([], False, False),
           'aucun changement': ([], True, True), 'vide, Heloise non lu': ([], True, False),
           'nom long': ([dict(h[0], Qui='Marie-Christine Vandenberghe-Dupont')] + h[1:], True, True)}
    textes = {}
    for nom_cas, (hh, jo, ho) in cas.items():
        t = resume_palette(hh, jo, ho)
        textes[nom_cas] = t
        doit(len(t) <= 3 and all(largeur(l, 11) <= B.LARGE for l in t), f'résumé « {nom_cas} » trop large : {[(l, largeur(l, 11)) for l in t]}')
    doit(textes['complet'] == ['14 changements, dernier le', '18/11/2026 · Anand Reckem', 'demande Heloise 0102 (V2)'], f'résumé complet {textes["complet"]}')
    doit(textes['Heloise non lu'] == ['12 changements, dernier le', '17/03/2026 · Anand Reckem', 'Heloise V2 non lu'], f'résumé Heloise {textes["Heloise non lu"]}')
    for k, t in textes.items():
        print(f'  palette, {k:<22} : ' + ' / '.join(t))
    # le texte simulé correspond bien à la formule (mêmes chaînes)
    for l in ('Historique non lu', 'Rouvrez le local pour relire', 'Aucun changement', 'ni dans le journal MIHA', 'ni dans Heloise V2',
              'Aucun changement lu', 'Heloise V2 non lu', 'Journal MIHA non lu', ', dernier le'):
        doit(f'"{l}"' in B.RESUME, f'résumé : « {l} » absent de la formule')
    # valeurs courtes jamais coupées : page (taille 11) et étage (taille 10), marge droite 0, écart d'estimation 10 %
    courtes = ['Non', 'Oui', 'vide', '3', '0', '84,6', '30 min', 'AH2 · Moyennes', 'Carrelage', "Salle d'attente", 'Dégagement · Circulations']
    for r in vue(h, {'Rub': '', 'Src': '', 'Per': 0}, maintenant) + [dict(Avant=a, Apres='AD1 · Négligeable (IPX0) en local technique', AvantW=None) for a in courtes]:
        la = math.ceil(largeur(r['Avant'], 11) * 1.1) + 6
        lb = math.ceil(largeur(r['Apres'], 11, True) * 1.1) + 6
        w = r['AvantW'] if r['AvantW'] is not None else (la if la <= B.AV_COURT else min(la, max(B.AV_COURT, B.ZONE - 20 - lb)))
        if la <= B.AV_COURT:
            doit(w >= math.ceil(1.1 * largeur(r['Avant'], 11)), f'page : « {r["Avant"]} » coupée')
    for a in courtes[:8]:
        l10 = largeur(a, 10)
        t15 = min(l10 + 4, 120, max(60, 224 - largeur('Oui', 10, True))) - 5          # T15 : marge droite par défaut de 5
        la = math.ceil(l10 * 1.1) + 6
        t16 = la if la <= 92 else min(la, 120, max(92, 224 - largeur('Oui', 10, True)))
        doit(t16 >= math.ceil(1.1 * l10), f'étage : « {a} » encore coupée')
        if a == 'Non':
            doit(t15 < 1.1 * l10, 'le défaut T15 n\'est pas reproduit par le modèle (« Non »)')
    # pagination A4 (modèle Scr_Bordereau)
    for n in (0, 1, 13, 14, 59):
        pages = max(1, math.ceil(n / B.R4))
        vus = []
        for page in range(1, pages + 1):
            k = max(0, min(B.R4, n - (page - 1) * B.R4))
            vus += list(range(1, n + 1))[:page * B.R4][-k:] if k else []
        doit(vus == list(range(1, n + 1)), f'pagination A4 : {n} lignes')
    doit(B.Y4 + B.R4 * B.HL4 + 18 <= 730, 'A4 : le tableau déborde sur le pied')
    doit(B.HL4 >= math.ceil(2 * 10 * 4 / 3 * 1.3), 'A4 : deux lignes de taille 10 ne tiennent pas dans une ligne du tableau')
    doit(B.D_RES + B.H_RES <= B.PAL_H and B.H_RES >= math.ceil(5 + 3 * 11 * 4 / 3 * 1.3), 'palette : trois lignes de taille 11 ne tiennent pas')
    print(f'pages A4 : 14 lignes -> {math.ceil(14 / B.R4)} pages ; 59 lignes -> {math.ceil(59 / B.R4)} pages ({B.R4} lignes de {B.HL4} px)')

    n_his = apres['Scr_Historique'].count('Control:')
    n_a4 = apres['Scr_HistA4'].count('Control:')
    print(f'écrans : Scr_Local {c0.__len__()} -> {len(c1)} contrôles ; Scr_Historique {n_his} ; Scr_HistA4 {n_a4} ; noms uniques : {len(set(tous_noms))}')
    print('Résultat :', 'OK' if not err else f'{len(err)} problème(s)')
    for e in err[:40]:
        print('  ', e)
    return 0 if not err else 1


if __name__ == '__main__':
    sys.exit(main())
