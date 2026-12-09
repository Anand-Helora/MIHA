"""MIHA, T16, fusion F : essai du module t16.py (palette « Historique du local », Scr_Historique, Scr_HistA4).

Régénère v7 en mémoire comme tools/miha_t15.py (miha_t13 -> optim T14 -> types IfError -> t15_c -> t15), vérifie que c'est bien v7,
applique t16 après t15, passe le tout dans bloc() de miha_t14, puis réunit les contrôles des essais A et B :
  1. YAML valide (yaml.safe_load) de chaque écran, nouveaux compris ;
  2. fxcheck sur toutes les formules (écrans et App.Formulas), to_fr sur les formules nouvelles ou modifiées et sur App.Formulas ;
  3. noms de contrôles uniques dans toute l'appli ;
  4. IfError : la branche d'erreur rend le même type que la branche normale (formules nouvelles ou modifiées) ;
  5. Concurrent : ni UpdateContext, ni collection ou variable affectée dans deux branches ;
  6. aucune formule sur une ligne YAML simple contenant « : » ou « # » (bloc |-), avant et après bloc() ;
  7. Scr_Local : contrôles supprimés absents et plus référencés nulle part, plus de locVue, ajouts à la bonne place, liste fermée des
     propriétés changées, ajoutées, retirées ; titre « Fiche · n sur m », « Réécrire le journal » et lblNote ;
  8. colHist : texte identique dans les trois copies, mêmes colonnes (journal et Heloise), construite nulle part ailleurs, placée dans
     la lecture ; cache de la fiche intact ; formules de lecture changées seulement par colHist, IfError et locVue ;
  9. aucune lecture SharePoint nouvelle (compte par écran et par liste) ; invalidation conservée ;
 10. géométrie exacte de la colonne de droite (plan, lien, séparateur, trois palettes 302 x 96), sans chevauchement ; dessin de la
     palette Historique identique à Éléments ; hauteurs de texte (résumé 3 lignes, A4 2 lignes) ; textes actuels des palettes
     Influences et Éléments entiers ;
 11. Scr_Historique : en-tête, rail et retour identiques à Scr_Elements (comparaison propriété par propriété), Imprimer à la place
     de « Listing A4 », rien calculé par ligne de galerie, filtres et vue (une condition, gHistF posé en entier), voile ;
 12. Scr_HistA4 : Print, barre masquée, fond blanc, couleurs fixes, vue filtrée telle quelle, colonnes, pagination ;
 13. icônes : chaque clé d'IcoSvg et d'Ico2C de tous les écrans existe (Scr_Elements et Scr_Bordereau corrigés) ;
 14. Scr_Etage, Scr_Elements, Scr_Bordereau : seul le correctif attendu change ;
 15. simulation sur rounds/T15/A/historique_001.json : colHist (14 lignes, rubriques, contextes), filtres, numéros et fin de frise,
     texte exact du résumé de la palette dans tous ses cas, synthèse de la page, valeurs courtes jamais coupées, pagination A4.
Usage : python3 -B rounds/T16/F/essai.py     (doit finir par « Résultat : OK »)
"""
import contextlib
import importlib.util
import io
import json
import math
import os
import re
import sys
from datetime import datetime

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/tools')
import yaml  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t15 as M15  # noqa: E402  (M, O, C, F, types_iferror, bloc)
from fxcheck import check  # noqa: E402
from fx_fr import to_fr  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


F = _charge('t16_f', os.path.join(ICI, 't16.py'))
E14 = _charge('essai_t14', '/home/claude/norah/rounds/T14/F/essai.py')     # controles, args_haut, verifie_concurrent
M, O = M15.M, M15.O
V7 = '/home/claude/norah/v7'
DONNEES = '/home/claude/norah/rounds/T15/A/historique_001.json'
PAR_LIGNE = re.compile(r'\b(LookUp|Filter|CountIf|CountRows|Sum|Distinct|Sort|SortByColumns|ForAll|AddColumns|First|Last|Split|LargeurTexte|Text|'
                       r'Concat|Ico2C|IcoSvg|CoupeTexte)\(')
LISTES = ["'MIHA - Journal des locaux'", "'Heloise - Room Change Request Details'", "'HEL-ISE'", "'HEL-Element'", "'Liste des projets'",
          "'HEL-ISE_Influences_Externes'", "'REF_Influences_Externes_RGIE_COMPLETE'", 'PRISME', "'MIHA - Index de recherche'"]
SP = ("'HEL-", "'MIHA - ", "'Heloise", "'Liste des", "PRISME", "'BIM-", "'REF_", "Collect('", "Patch('", "Remove(", "SubmitForm")


# ---------------------------------------------------------------- mesures (copie exacte de LargeurTexte et de CoupeTexte)
def largeur(t, taille, gras=False):
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


def coupe(t, taille, w):
    l = largeur(t, taille)
    return t if l <= w else t[:max(1, int(len(t) * (w - 8) / l))] + '…'


def lignes_label(texte, w, taille):
    """Nombre de lignes d'un Label à retour à la ligne (coupure aux espaces, Char(10) respecté)."""
    n = 0
    for par in texte.split('\n'):
        cur, n = '', n + 1
        for mot in par.split(' '):
            e = (cur + ' ' + mot).strip()
            if cur and largeur(e, taille) > w:
                n, cur = n + 1, mot
            else:
                cur = e
    return n


def h_lignes(n, taille, pad=5):
    """Hauteur demandée par n lignes de texte (interligne 1,3, marge haute de l'étiquette)."""
    return math.ceil(pad + n * taille * 4 / 3 * 1.3)


# ---------------------------------------------------------------- outils de lecture de formules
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


def records_de(seg):
    """Enregistrements de colHist (journal puis Heloise) dans un segment de préparation."""
    out = []
    for var, fin in (('j', '}))'), ('h', '})))')):
        k = seg.index(f'As {var}, ')
        rec_fin = seg.index(fin, k)
        debut = seg.rfind(', {Id: ', k, rec_fin) + 2
        out.append(seg[debut:rec_fin + 1])
    return out


# ---------------------------------------------------------------- simulation Python des formules (miroirs exacts)
def colhist(donnees, fiche_libs, code='CHJ/A/N00/001', qui='Anand Reckem'):
    out = []
    for i, r in enumerate(donnees):
        t = datetime.fromisoformat(r['cree'])
        if r['liste'] == 'journal' and r['Title'] == code:
            a, b = r['Avant'] or 'vide', r['Apres'] or 'vide'
            if r['Champ'].startswith('Influence') or r['Origine'] == 'Influences externes':
                rub = 'Influences externes'
            else:
                rub = fiche_libs.get(r['Champ'], 'Autre')
            motif, m = r['Motif'] or '', (r['Motif'] or '').split(' : ')[0]
            if r['Demande']:
                ctx = 'Demande Heloise ' + r['Demande']
            elif not motif:
                ctx = r['Origine'] or ''
            elif m == 'Autre':
                ctx = motif[len(m) + 3:].strip() or 'Autre'
            else:
                ctx = m
            pq = (F.CU + (' · ' + motif if motif else '')) if r['Origine'] == F.CU else (motif or r['Origine'])
            ref = 'demande ' + r['Demande'] if r['Demande'] else ('lot ' + r['Lot'] if r['Lot'] else '')
            out.append(dict(Id=f'J{i}', Tri=t, Jour=t.strftime('%d/%m/%Y'), Heure=t.strftime('%H:%M'), An=t.strftime('%Y'), Qui=qui, Champ=r['Champ'],
                            Avant=a, Apres=b, Rubrique=rub, Source='MIHA', Ref=ref, Contexte=ctx, Pourquoi=pq, Projet=r.get('Projet') or ''))
        if r['liste'] == 'heloise' and r['Room_Number'] == code and not r['ID_Request'].startswith('M') and (
                (r['Room_Name'] or '') != (r['Room_Projete'] or '') or (r['Service_Name'] or '') != (r['Service_Projeté'] or '')):   # ECC D4
            rn, sn, rp, sp = (r[k] or 'vide' for k in ('Room_Name', 'Service_Name', 'Room_Projete', 'Service_Projeté'))
            dn, ds = rn != rp, sn != sp
            champ = 'Nom et service' if dn == ds else 'Service' if ds else 'Nom du local'
            av = f'{rn} · {sn}' if dn == ds else sn if ds else rn
            ap = f'{rp} · {sp}' if dn == ds else sp if ds else rp
            out.append(dict(Id=f'H{i}', Tri=t, Jour=t.strftime('%d/%m/%Y'), Heure='', An=t.strftime('%Y'), Qui=qui, Champ=champ, Avant=av, Apres=ap,
                            Rubrique='Nom et service Heloise', Source='Heloise V2', Ref='demande ' + r['ID_Request'],
                            Contexte='Demande Heloise ' + r['ID_Request'], Pourquoi='Demande Heloise (V2)', Projet=''))
    return sorted(out, key=lambda x: x['Tri'], reverse=True)


def resume(h, jl=True, hl=True, charge=False, projet='000001', prete=True):
    """Miroir exact de t16.RESUME, lignes séparées par « \\n »."""
    L = F.LARGE
    if charge and not prete:                              # ECC D2 : fiche du local courant pas encore prête
        return "Lecture de l'historique…"
    if not jl and not hl:
        return "Lecture de l'historique…" if charge else 'Historique non lu\nRouvrez le local pour relire'
    x = 'incomplet : journal non lu' if not jl else 'incomplet : Heloise V2 non lu' if not hl else ''
    p = (h[0]['Projet'] if h else '') or projet          # projet du dernier changement, sinon projet actuel du local
    pj = 'projet ' + p if p else 'sans projet'
    if not h:
        return 'Aucun changement enregistré\n' + (x or 'journal MIHA et Heloise V2') + '\n' + coupe(pj, 11, L)
    n, d = len(h), h[0]
    c = f"{n}{' changements' if n > 1 else ' changement'}"
    l1 = f'{c} · {pj}' if largeur(f'{c} · {pj}', 11) <= L else coupe(f"{c} · {p or 'sans projet'}", 11, L)     # ECC D3 : repli
    return '\n'.join([l1, coupe(f"{d['Jour']} · {d['Qui']}", 11, L),
                      coupe(x or d['Contexte'], 11, L)])


def chaud(jl, hl, charge=False):
    return not (jl and hl) and not charge


def vue(h, f):
    v = [r for r in h if (not f['Rub'] or r['Rubrique'] == f['Rub']) and (not f['Src'] or r['Source'] == f['Src']) and (not f['An'] or r['An'] == f['An'])]
    for i, r in enumerate(v, 1):
        la, lb = math.ceil(largeur(r['Avant'], 11) * 1.1) + 6, math.ceil(largeur(r['Apres'], 11, True) * 1.1) + 6
        v[i - 1] = dict(r, N=i, Fin=i == len(v), AvantW=la if la <= F.AV_COURT else min(la, max(F.AV_COURT, F.ZONE - 20 - lb)))
    return v


def synthese(h, jo=True, ho=True, pr='000001', ps='En cours'):
    """Miroir de t16.SYNTHESE : [(libellé, valeur, détail)]."""
    n, nm = len(h), sum(1 for r in h if r['Source'] == 'MIHA')
    au = list(dict.fromkeys(r['Qui'] for r in h))
    st = 'revenez à la fiche pour relire' if not jo and not ho else 'journal MIHA non lu' if not jo else 'Heloise V2 non lu' if not ho else \
        f'{nm} MIHA · {n - nm} Heloise V2'
    return [('Changements', 'non lu' if not jo and not ho else 'aucun' if n == 0 else str(n), st),
            ('Dernier changement', h[0]['Jour'] if n else 'aucun', coupe(h[0]['Qui'], 10, F.SYN_TXT) if n else ''),
            ('Premier changement', h[-1]['Jour'] if n else 'aucun', coupe(h[-1]['Qui'], 10, F.SYN_TXT) if n else ''),
            ('Auteurs' if len(au) > 1 else 'Auteur', str(len(au)), coupe(', '.join(au), 10, F.SYN_TXT)),
            ('Projet actuel du local · N° FM', coupe(pr or 'aucun', 13, F.SYN_TXT - 12), ('pas de projet lié dans HEL-ISE' if not pr else ps))]


# ---------------------------------------------------------------- essai
def main():
    err = []
    doit = lambda c, m: c or err.append(m)  # noqa: E731
    with contextlib.redirect_stdout(io.StringIO()):
        ecr = M.ecrans()
    # 0. la régénération en mémoire est bien v7 (GardeImg exceptée : logo décalé par l'architecte dans miha_t12, pas encore régénéré)
    en0 = M15.F.formules(M15.C.formules(O.formules(M.formulas())))
    sans_garde = lambda t: [l for l in t.split('\n') if not l.startswith('GardeImg = ')]  # noqa: E731
    doit(sans_garde(en0) == sans_garde(open(f'{V7}/App.Formulas.en.pfx', encoding='utf-8').read()), 'App.Formulas régénérées différentes de v7')
    en1 = F.formules(en0)
    avant, apres = {}, {}
    for nom, y in ecr:
        y15 = M15.F.ecran(nom, M15.C.ecran(nom, M15.types_iferror(nom, O.ecran(nom, y))))
        avant[nom] = M15.bloc(y15)
        doit(avant[nom] == open(f'{V7}/screens/{nom}.yaml', encoding='utf-8').read(), f'{nom} : régénéré différent de v7')
        y16 = F.ecran(nom, y15)
        for ln in y16.split('\n'):            # 6 (sortie de t16, avant bloc) : aucune ligne nouvelle simple avec « : »
            m = re.match(r'^\s+([A-Za-z]+): =(.*)$', ln)
            if m and (': ' in m.group(2) or ' #' in m.group(2)) and ln not in y15:
                err.append(f'{nom} : formule nouvelle sur une ligne avec « : » {ln.strip()[:60]}')
        apres[nom] = M15.bloc(y16)
        if nom not in F.TRAITE:
            doit(apres[nom] == avant[nom], f'{nom} : écran non visé modifié')
    for nom, y in F.nouveaux():
        apres[nom] = M15.bloc(y)
    doit(len(apres) == 14 and set(F.TRAITE) <= set(avant), f'{len(apres)} écrans au lieu de 14')
    print('écrans régénérés identiques à v7 :', sum(1 for n in avant if avant[n] == open(f'{V7}/screens/{n}.yaml', encoding='utf-8').read()), '/', len(avant))

    # 1 à 6 sur chaque écran
    tous_noms, props = [], {}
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
        c1, p1 = E14.controles(y)
        props[nom] = (c1, p1)
        tous_noms += [nom] + [n for n, _, _ in c1]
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
            # IfError : types des deux branches ; on ne signale que les paires absentes de la même formule dans v7 (formules modifiées
            # seulement par l'ajout d'un champ, comme Scr_Relire et Scr_Utilisation, gardent leurs IfError d'origine)
            def paires(t):
                out = []
                for m in re.finditer(r'\bIfError\(', t):
                    br = E14.args_haut(t[m.start():], len('IfError'))
                    out.append(tuple(derniere(x) for x in br[:2]) if len(br) >= 2 else ('?', '!'))
                return out
            av = paires(p0.get(k, ''))
            for ty in paires(fx):
                if ty in av:
                    av.remove(ty)
                elif ty[0] != ty[1]:
                    err.append(f'{nom}.{k} : IfError de types différents {ty}')
            err += [f'{nom}.{k} : {p}' for p in E14.verifie_concurrent(fx)]
    doubles = sorted({n for n in tous_noms if tous_noms.count(n) > 1})                                                 # 3
    doit(not doubles, f'noms en double : {doubles[:6]}')

    # App.Formulas : équilibre, conversion, ajouts exacts, icônes
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en1) if b.strip() and not b.startswith('//')]
    mauvais = [b[:50] for b in blocs if check(b.split('\n//')[0].rstrip().rstrip(';')) != 'ok']
    doit(not mauvais, f'App.Formulas déséquilibré : {mauvais[:3]}')
    try:
        fr = to_fr(en1)
        doit('HistRubriques = Table(' in fr and 'CoupeTexte(t: Text; taille: Number; w: Number)' in fr, 'App.Formulas fr : ajouts absents')
    except Exception as e:  # noqa: BLE001
        err.append(f'to_fr App.Formulas : {e}')
    ico = re.search(r'Icones2C = Table\((.*?)\n\);', en1, re.S).group(1)
    cles2c = re.findall(r'\{k: "([a-z_0-9]+)"', ico)
    doit(cles2c[-3:] == ['x_historique', 'x_heloise', 'x_imprimer'] and len(cles2c) == 12, f'Icones2C : {cles2c}')
    doit(en1.startswith(en0.split('\nIcones2C = Table(')[0]) and en1.count('HistRubriques = Table(') == 1 and en1.count('CoupeTexte(t: Text') == 1,
         'App.Formulas : ajouts hors liste')
    doit(sans_garde(en1.replace(''.join(f',\n  {{k: "{k}", d: "{d}", a: "{a}"}}' for k, d, a in F.ICONES), '')) ==
         sans_garde(en0 + en1[len(en0) + len(''.join(f',\n  {{k: "{k}", d: "{d}", a: "{a}"}}' for k, d, a in F.ICONES)):]),
         'App.Formulas : autre changement que les icônes et la fin')
    for k, d, a in F.ICONES:
        svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' "
               f"stroke-linejoin='round'><path d='{d}' stroke='#E4EEEE'/><path d='{a}' stroke='#E39A4B'/></svg>")
        doit(len(svg) <= 360, f'icône {k} trop lourde ({len(svg)} octets)')
        doit(all(-9 <= float(x) <= 24 for x in re.findall(r'-?\d*\.?\d+', d + ' ' + a)), f'icône {k} hors grille')
    tab = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'IcoTab = Table\((.*?)\n\);', en1, re.S).group(1))
    for nom, y in apres.items():                                                                                          # 13
        for k in re.findall(r'IcoSvg\("([a-z_0-9]+)"', y):
            doit(k in tab, f'{nom} : IcoSvg("{k}") absente de IcoTab (icône vide)')
        for k in re.findall(r'Ico2C\("([a-z_0-9]+)"', y):
            doit(k in cles2c, f'{nom} : Ico2C("{k}") absente de Icones2C')
    for k, t, i in F.RUBRIQUES:
        doit(i in cles2c, f'icône de rubrique absente : {i}')

    # 14. Scr_Etage, Scr_Elements, Scr_Bordereau : seul le correctif attendu
    def diff(nom):
        c0, p0 = E14.controles(avant[nom])
        c1, p1 = props[nom]
        return c0 == c1, {k for k in set(p0) | set(p1) if p0.get(k) != p1.get(k)}, p0, p1
    same, d, pe0, pe1 = diff('Scr_Etage')
    doit(same and d == {('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect'), ('eta_lblHistAvant', 'PaddingRight')},
         f'Scr_Etage : changements hors du correctif {sorted(d)[:5]}')
    for k in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect')):
        doit(pe1[k] == pe0[k].replace(F.AV_T15, F.AV_T16) and pe1[k].count(F.AV_T16) == 2, f'Scr_Etage {k} : AvantW')
    for nom, ctl, ancien in (('Scr_Elements', 'ele_imgListing', 'IcoSvg("rapports"'), ('Scr_Bordereau', 'bor_imgImprimer', 'IcoSvg("pdf"')):
        same, d, p0, p1 = diff(nom)
        doit(same and d == {(ctl, 'Image')} and p0[(ctl, 'Image')].startswith(ancien) and p1[(ctl, 'Image')].startswith('Ico2C("x_imprimer"'),
             f'{nom} : changements hors de l\'icône Imprimer {sorted(d)[:4]}')

    # 7. Scr_Local
    c0, p0 = E14.controles(avant['Scr_Local'])
    c1, p1 = props['Scr_Local']
    n0, n1 = [n for n, _, _ in c0], [n for n, _, _ in c1]
    partis, venus = [n for n in n0 if n not in n1], [n for n in n1 if n not in n0]
    doit(sorted(partis) == sorted(F.SUPPRIMES + F.ENFANTS_SUPPRIMES), f'contrôles retirés : {partis}')
    doit(venus == list(F.NOUVEAUX_LOCAL), f'contrôles ajoutés : {venus}')
    doit(len(c1) == len(c0) - 10 + 6, f'Scr_Local : {len(c0)} -> {len(c1)} contrôles')
    doit([n for n in n1 if n in n0] == [n for n in n0 if n in n1], 'ordre des contrôles existants changé')
    doit(n1.index('loc_fondTHist') - 1 == n1.index('loc_btnTElem') and n1.index('loc_btnTHist') + 1 == n1.index('loc_btnCharger'),
         'palette Historique mal placée (après Éléments, bouton au premier plan)')
    tout = '\n'.join(apres.values())
    for mot in ('locVue',) + F.SUPPRIMES + F.ENFANTS_SUPPRIMES:
        doit(not re.search(rf'\b{mot}\b', tout), f'{mot} encore présent ou cité')
    doit('"journal"' not in apres['Scr_Local'], 'Scr_Local : valeur « journal » restante')
    geo = {('loc_imgPlan', 'Height'): F.PLAN_H, ('loc_lblPlanOuvrir', 'Y'): F.LIEN_Y, ('loc_rectSepD', 'Y'): F.SEP_Y}
    for suf in ('Infl', 'Elem'):
        for k, dd in F.DEC.items():
            geo[(f'loc_{k}{suf}', 'Y')] = F.PAL_Y[suf] + dd
        geo.update({(f'loc_fondT{suf}', 'Height'): F.PAL_H, (f'loc_btnT{suf}', 'Height'): F.PAL_H, (f'loc_lblN{suf}', 'Height'): F.RES_H})
    permis = set(geo) | {('Scr_Local', 'OnVisible'), ('loc_btnExtra', 'OnSelect'), ('loc_btnVoir', 'OnSelect'), ('loc_btnAction', 'OnSelect'),
                         ('loc_btnCharger', 'OnSelect'), ('loc_lblVueFiche', 'Color'), ('loc_lblVueFiche', 'FontWeight'), ('loc_lblVueFiche', 'Width'),
                         ('loc_lblNote', 'Text')}
    ajouts, retraits = {('loc_lblVueFiche', 'Role'), ('loc_lblVueFiche', 'Wrap')}, {('loc_galFiche', 'Visible')}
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
    for q in ('X', 'Y', 'Height', 'Text', 'Size'):
        doit(p1[('loc_lblVueFiche', q)] == p0[('loc_lblVueFiche', q)], f'titre « Fiche · n sur m » : {q} changé')
    doit((p1[('loc_lblVueFiche', 'Color')], p1[('loc_lblVueFiche', 'FontWeight')], p1[('loc_lblVueFiche', 'Role')], p1[('loc_lblVueFiche', 'Wrap')]) ==
         ('gPal.Encre', 'FontWeight.Semibold', 'TextRole.Heading2', 'false'), 'titre de la fiche')
    doit(332 + int(p1[('loc_lblVueFiche', 'Width')]) <= int(p1[('loc_lblRejouer', 'X')]), 'titre de la fiche : empiète sur « Réécrire le journal »')
    doit(math.ceil(1.1 * largeur('Fiche · 39 sur 39 renseignés', 11, True)) <= int(p1[('loc_lblVueFiche', 'Width')]) - 5, 'titre de la fiche coupé')
    doit(p1[('loc_lblNote', 'Text')] == 'If(locEdit, "Bascule en pointillés : non renseigné. Clic : Oui, puis Non, puis vide. Cadenas : figé.", '
         '"« à compléter » : vide dans HEL-ISE · cadenas : figé")', 'loc_lblNote')
    doit(all(p1[('loc_lblRejouer', q)] == p0[('loc_lblRejouer', q)] for q in ('X', 'Y', 'Width', 'Height', 'Visible', 'OnSelect', 'Text')),
         '« Réécrire le journal » déplacé ou changé')

    # 8. colHist et cache
    doit(tout.count('ClearCollect(colHist,') == 3 and apres['Scr_Local'].count('ClearCollect(colHist,') == 3, 'colHist construite ailleurs qu\'aux 3 copies')
    doit('Collect(colHist,' not in tout.replace('ClearCollect(colHist,', ''), 'ancien Collect(colHist… restant')
    segs = []
    for k in (('Scr_Local', 'OnVisible'), ('loc_btnExtra', 'OnSelect'), ('loc_btnVoir', 'OnSelect')):
        fx = p1[k]
        a = fx.index('ClearCollect(colHistBrut')
        b = fx.index('Clear(colHistBrut)') + len('Clear(colHistBrut)')
        segs.append(fx[a:b])
        attendu = (p0[k].replace(F.HIST_ANCIEN, F.HIST_NOUVEAU).replace(F.ETAGE_KO, F.ETAGE_OK)
                   .replace('UpdateContext({locEdit: false, locVue: "fiche"})', 'UpdateContext({locEdit: false})'))
        doit(fx == attendu, f'{k} : autre chose que colHist, IfError et locVue a changé')
        doit(fx.index('ClearCollect(colInflAff') < a < fx.index('Set(gFicheQuand, Now())'), f'{k} : colHist préparée hors de la lecture')
    doit(len(set(segs)) == 1 and segs[0] == F.HIST_NOUVEAU, 'les 3 copies de colHist diffèrent')
    for s in segs:
        rj, rh = records_de(s)
        doit(tuple(cles_record(rj)) == F.COLONNES and tuple(cles_record(rh)) == F.COLONNES, f'colonnes de colHist : {cles_record(rj)} / {cles_record(rh)}')
    for c in ('Id', 'An', 'Champ', 'Avant', 'Apres', 'Rubrique', 'Source', 'Motif', 'Origine', 'Demande', 'Lot', 'Jour', 'Heure', 'Qui', 'Ref', 'Contexte'):
        doit(c in F.COLONNES, f'colonne manquante : {c}')
    doit(len(F.COLONNES) == 21 and F.COLONNES[-1] == 'Projet', f'colHist : {len(F.COLONNES)} colonnes')
    doit('Projet: j.Projet.Value}' in F.HIST_NOUVEAU and 'Projet: ""}' in F.HIST_NOUVEAU, 'colHist : colonne Projet (journal : Projet.Value ; Heloise : vide)')

    # 8 bis. écriture du projet dans le journal (ajout d'Anand, 16 h 45) : chaque ligne écrite porte Projet, même schéma partout
    schema = None
    ecrits = []
    for nom in apres:
        for m in re.finditer(r"(?:ClearCollect|Collect)\((colJournalAttente|'MIHA - Journal des locaux'), ", apres[nom]):
            reste = apres[nom][m.end():]
            if reste.startswith('colJournalAttente)'):
                ecrits.append((nom, 'collection'))
                continue
            arg = E14.args_haut(apres[nom][m.start():], len(m.group(0)) - len(m.group(1)) - 3)[1]
            recs = re.findall(r"\{Title: (?:[^{}]|\{Id: [^{}]*\})*\}", arg)
            doit(recs, f'{nom} : ligne de journal introuvable')
            for rr in recs:
                k = cles_record(rr)
                schema = schema or k
                doit(k == schema and k[-1] == 'Projet', f'{nom} : schéma de ligne de journal {k}')
                ecrits.append((nom, rr[rr.index('Projet: '):] if 'Projet: ' in rr else rr[-60:]))
    doit(sorted({n for n, _ in ecrits}) == ['Scr_Influences', 'Scr_Local', 'Scr_Relire', 'Scr_Utilisation'], f'écritures du journal : {sorted({n for n, _ in ecrits})}')
    doit(sum(1 for n, e in ecrits if n == 'Scr_Relire' and e == f'Projet: {F.PROJET_FICHE}}}') == 2, 'Scr_Relire : Projet absent d\'une ligne en attente')
    doit(sum(1 for n, e in ecrits if n == 'Scr_Utilisation' and e == f'Projet: {F.PROJET_UTIL}}}') == 2, 'Scr_Utilisation : Projet absent')
    doit(schema == ['Title', 'LocalID', 'Site', 'Champ', 'Avant', 'Apres', 'Motif', 'Origine', 'Lot', 'Demande', 'Projet'], f'schéma du journal : {schema}')
    for nom in ('Scr_Relire', 'Scr_Utilisation'):                     # rien d'autre ne change dans ces deux écrans
        same, dd, q0, q1 = diff(nom)
        doit(same and all(q1[k] == q0[k].replace(F.J_FIN_RELIRE if nom == 'Scr_Relire' else F.J_FIN_UTIL,
                                                  (F.J_FIN_RELIRE if nom == 'Scr_Relire' else F.J_FIN_UTIL)[:-1] + ', Projet: '
                                                  + (F.PROJET_FICHE if nom == 'Scr_Relire' else F.PROJET_UTIL) + '}') for k in dd) and len(dd) >= 1,
             f'{nom} : autre changement que Projet {sorted(dd)[:3]}')
    fx_u = [v for v in props['Scr_Utilisation'][1].values() if 'Projet: ' + F.PROJET_UTIL in v][0]
    i_r, i_j = fx_u.index("With({r: IfError(Patch('HEL-ISE'"), fx_u.index("Collect('MIHA - Journal des locaux'")
    prof = 0
    for c in fx_u[i_r:i_j]:
        prof += (c == '(') - (c == ')')
    doit(i_r < i_j and prof > 0, 'Scr_Utilisation : r (local patché) hors de portée de la ligne de journal')
    doit(p1[('loc_btnCharger', 'OnSelect')] == p0[('loc_btnCharger', 'OnSelect')].replace(F.ETAGE_KO, F.ETAGE_OK), 'loc_btnCharger')
    for c, q in (('Scr_Local', 'OnVisible'), ('loc_btnVoir', 'OnSelect'), ('loc_btnCharger', 'OnSelect')):
        doit(F.ETAGE_KO not in p1[(c, q)] and p1[(c, q)].count(F.ETAGE_OK) == 1, f'{c}.{q} : IfError de la lecture d\'étage')
    doit(p1[('loc_btnAction', 'OnSelect')] == p0[('loc_btnAction', 'OnSelect')].replace('UpdateContext({locEdit: true, locVue: "fiche"})',
                                                                                      'UpdateContext({locEdit: true})'), 'loc_btnAction')
    ov0, ov1 = p0[('Scr_Local', 'OnVisible')], p1[('Scr_Local', 'OnVisible')]
    cache = ov0[ov0.index('If(gFicheCle = CleLocal(gNav)'):ov0.index('Set(gLocalID, gLoc.ID)')]
    doit(cache in ov1, 'cache de la fiche (gFicheCle, 10 min) modifié')
    rapide = ov1[ov1.index('If(gFicheCle = CleLocal(gNav)'):ov1.index('Set(gFicheCle, ""); Set(gInflCle, "")')]
    doit('colHist' not in rapide and 'Concurrent' not in rapide and "'MIHA" not in rapide, 'branche du cache : lecture ou préparation ajoutée')

    # 9. aucune lecture SharePoint nouvelle ; invalidation
    for nom, yy in apres.items():
        for l in LISTES:
            n_av = avant[nom].count(l) if nom in avant else (avant['Scr_Elements'].count(l) if nom == 'Scr_Historique' and 'Index' in l else 0)
            doit(yy.count(l) == n_av, f'{nom} : lecture de {l} {n_av} -> {yy.count(l)}')
    for nom in F.NOUVEAUX_ECRANS:
        sans_entete = apres[nom].replace("'MIHA - Index de recherche'", '')
        doit(not [s for s in SP if s in sans_entete], f'{nom} : lecture ou écriture SharePoint {[s for s in SP if s in sans_entete]}')
        doit('Patch(' not in apres[nom].replace('Patch(r, {N: i', '').replace('Patch(gNav', ''), f'{nom} : Patch inattendu')
    doit('Select(loc_btnExtra)' in p1[('loc_lblRejouer', 'OnSelect')] and 'Set(gHistCle, "")' in p1[('loc_lblRejouer', 'OnSelect')], 'Réécrire le journal')
    for nom in ('Scr_Relire', 'Scr_Utilisation'):
        doit(O.INVALIDE in apres[nom], f'{nom} : invalidation de la fiche absente')
    doit('Set(gFicheCle, ""); Set(gHistCle, "")' in apres['Scr_Influences'], 'Scr_Influences : Réécrire le journal')

    # 10. géométrie de la colonne de droite et dessin des palettes
    def boite(c):
        return tuple(int(p1[(c, q)]) for q in ('X', 'Y', 'Width', 'Height'))
    col = boite('loc_rectDroite')
    doit(col == (1016, 144, 334, 608), 'colonne de droite déplacée')
    doit(boite('loc_imgPlan') == (1032, 202, 302, 192) and boite('loc_lblPlanOuvrir')[1] == 398 and boite('loc_rectSepD')[1] == 428, 'plan, lien, séparateur')
    doit(boite('loc_imgPlan')[1] + boite('loc_imgPlan')[3] + 4 == boite('loc_lblPlanOuvrir')[1], 'lien du plan : plus à 4 px sous l\'image')
    pile = [boite('loc_lblPlanT'), boite('loc_lblPlanS'), boite('loc_imgPlan'), boite('loc_lblPlanOuvrir'), boite('loc_rectSepD'),
            boite('loc_fondTInfl'), boite('loc_fondTElem'), boite('loc_fondTHist')]
    for a, b in zip(pile, pile[1:]):
        doit(a[1] + a[3] <= b[1], f'chevauchement {a} / {b}')
    for b in pile:
        doit(col[0] <= b[0] and b[0] + b[2] <= col[0] + col[2] and col[1] <= b[1] and b[1] + b[3] <= col[1] + col[3], f'hors colonne {b}')
    for suf, y0 in F.PAL_Y.items():
        f, i, t, r, ch, bt = (boite(f'loc_{q}{suf}') for q in ('fondT', 'imgT', 'lblT', 'lblN', 'imgC', 'btnT'))
        doit(f == bt == (1032, y0, 302, 96), f'palette {suf} : cadre {f}')
        doit((i[0], i[1] - f[1], t[0], t[1] - f[1], r[0], r[1] - f[1], r[2], r[3], ch[0], ch[1] - f[1]) ==
             (1048, 12, 1090, 8, 1090, 30, 220, 64, 1308, 40), f'palette {suf} : dessin différent des autres')
        doit((i[1] + i[3] / 2) - (t[1] + t[3] / 2) == 5, f'palette {suf} : centres icône et titre pas à 5 px (v7)')
        doit(r[1] + r[3] <= f[1] + f[3], f'palette {suf} : résumé hors cadre')
    doit([y for y in F.PAL_Y.values()] == [440, 544, 648] and F.PAL_Y['Hist'] + 96 == 744, 'palettes : 440, 544, 648, fin à 744')
    diff_ok = {'Y', 'Text', 'Image', 'OnSelect', 'AccessibleLabel', 'DisplayMode', 'Color'}
    for k in F.DEC:
        for (c, q), v in p1.items():
            if c == f'loc_{k}Elem' and q not in diff_ok:
                doit(p1.get((f'loc_{k}Hist', q)) == v, f'palette : loc_{k}Hist.{q} diffère de Éléments')
        en_plus = {q for (c, q) in p1 if c == f'loc_{k}Hist'} - {q for (c, q) in p1 if c == f'loc_{k}Elem'}
        doit(en_plus <= ({'PaddingRight'} if k == 'lblN' else set()), f'palette : propriétés en plus sur loc_{k}Hist {en_plus}')
    doit(p1[('loc_btnTHist', 'OnSelect')] == F.OUVRIR and p1[('loc_lblTHist', 'Text')] == '"Historique du local"', 'palette : action ou titre')
    doit(p1[('loc_lblNHist', 'Text')] == F.RESUME and p1[('loc_btnTHist', 'DisplayMode')] == 'If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)',
         'palette : résumé ou désactivation')
    # hauteurs : trois lignes de taille 11 dans le résumé (B), avec la marge haute de 5 px
    doit(F.RES_H >= h_lignes(3, 11) and F.DEC['lblN'] + F.RES_H <= F.PAL_H, f'palette : 3 lignes demandent {h_lignes(3, 11)} px pour {F.RES_H}')
    # textes actuels des palettes Influences et Éléments : entiers dans 3 lignes au plus (largeur 215, marge d'estimation 10 %)
    for t in ('Lecture du référentiel…', '30 familles RGIE, aucune encodée', '1 famille encodée sur 30, toutes à la valeur normale',
              '17 familles encodées sur 17, toutes à la valeur normale', '28 familles encodées sur 30, dont 12 hors valeur normale',
              'Aucun élément dans HEL-Element', '128 éléments\n12 disciplines · photos et fiches'):
        doit(lignes_label(t, (220 - 5) / 1.1, 11) <= 3, f'palette Influences / Éléments : « {t} » sur plus de 3 lignes')

    # 11. Scr_Historique
    ch, ph = props['Scr_Historique']
    ce, pe = props['Scr_Elements']
    communs = 0
    for (c, q), v in pe.items():
        hh = 'his_' + c[4:]
        if c.startswith('ele_') and (hh, q) in ph and re.search(r'_(rectEntete|btnMarque|imgSigle|lblApp|rectMarqueSep|imgMetier|lblFil|imgCote|btnFil|'
                                                                 r'txtAller|imgLoupe|btnTheme|imgTheme|lblTheme|rectIndice|lblIndice|rectRes|lblRes|galRes|'
                                                                 r'btnRes|rectRail|btnRail|imgRail|galRail|lblRail|fondRail|rectMsg|lblMsg|imgCharge|tmrCharge)', c):
            communs += 1
            doit(ph[(hh, q)] == v.replace('ele_', 'his_').replace('"Éléments"', '"Historique"').replace('Lecture des éléments du local', "Préparation de l'historique"),
                 f'en-tête ou rail : {hh}.{q} diffère de Scr_Elements')
    doit(communs > 600, f'en-tête et rail : {communs} propriétés comparées seulement')
    for c in ('btnLocal', 'imgLocal', 'lblLocal'):
        a_ = {q: v for (cc, q), v in pe.items() if cc == 'ele_' + c}
        b_ = {q: v for (cc, q), v in ph.items() if cc == 'his_' + c}
        doit(a_ and a_ == b_, f'retour « Local 001 » : {c} diffère de Scr_Elements')
    doit(ph[('his_lblFil4', 'Text')] == '"Local " & gNav.Local' and ph[('his_lblFil5', 'Text')] == '"Historique"', 'fil d\'Ariane')
    doit(ph[('his_btnImprimer', 'X')] == pe[('ele_btnListing', 'X')] and ph[('his_btnImprimer', 'Y')] == pe[('ele_btnListing', 'Y')],
         'Imprimer : pas à la place de « Listing A4 »')
    doit(ph[('his_btnImprimer', 'OnSelect')] == 'Navigate(Scr_HistA4, ScreenTransition.None)', 'Imprimer -> Scr_HistA4')
    doit(ph[('his_galFrise', 'Items')] == 'colHistVue', 'frise : Items')
    for nomE in F.NOUVEAUX_ECRANS:                       # rien par ligne de galerie (exception : le point de la frise, concaténation avec gPal)
        cc, pp = props[nomE]
        gg = {n: x for n, _, x in cc}
        for (c, q), v in pp.items():
            if gg.get(c) and q != 'OnSelect' and PAR_LIGNE.search(v):
                err.append(f'{nomE}.{c}.{q} : calcul par ligne de galerie')
    for c in ('his_btnRub', 'his_btnSrc', 'his_btnAn', 'his_lblEffacer', 'his_lblRetirer'):
        doit(ph[(c, 'OnSelect')].endswith(F.VUE) and ph[(c, 'OnSelect')].startswith('Set(gHistF, {'), f'{c} : vue non recalculée')
    doit(F.VUE in ph[('Scr_Historique', 'OnVisible')] and 'Set(gHistF' not in ph[('Scr_Historique', 'OnVisible')],
         'OnVisible : vue non calculée, ou filtres remis à zéro au retour de la fiche A4')
    doit(tout.count(F.COND) == tout.count('ClearCollect(colHistVue') == 6, f'condition de filtre : {tout.count(F.COND)} / 6')
    sets = re.findall(r'Set\(gHistF, (\{[^}]*\})\)', tout)
    doit(len(sets) == 6 and all(cles_record(s) == ['Rub', 'Src', 'An'] for s in sets), f'gHistF posé incomplet : {sets}')
    doit(not re.search(r'\bgHist(Rub|Src|An|Per)\b', tout), 'variables de filtre autres que gHistF')
    doit('his_imgCharge' in apres['Scr_Historique'] and 'ha4_imgCharge' not in apres['Scr_HistA4'] and 'his_imgCharge' not in apres['Scr_HistA4'],
         'voile de chargement (page oui, fiche A4 non)')
    doit(ph[('his_galAn', 'ShowNavigation')] == 'CountRows(Self.AllItems) > 7' and 602 // 80 == 7, 'années : défilement visible au-delà de 7 puces')
    doit(int(ph[('his_lblAttente', 'Y')]) >= F.Y_FILTRES + 10 * 40 + 4 + 28 and int(ph[('his_lblAttente', 'Y')]) + int(ph[('his_lblAttente', 'Height')]) <= 752,
         'note « journal en attente » : chevauche la liste des rubriques ou sort de l\'écran')
    doit(F.FY + F.FH <= 752 and F.Y_COLS + 22 <= F.FY and F.Y_ETAT + 22 <= F.Y_COLS and F.Y_FILTRES + 36 <= F.Y_ETAT and 140 + 64 < F.Y_FILTRES,
         'page : bandes verticales qui se chevauchent')

    # ECC D5 : page vide exacte selon la source lue ; ECC D2 sur la page : « Lecture… » tant que la fiche n'est pas prête
    vt, vx = ph[('his_lblVideT', 'Text')], ph[('his_lblVideTexte', 'Text')]
    doit(vt.index('"Lecture de l\'historique…"') < vt.index('"Historique non lu"') < vt.index('"Aucun changement trouvé, lecture incomplète"')
         < vt.index('"Aucun changement enregistré pour ce local"'), 'ECC D5 : ordre des cas de la page vide')
    doit('!(gJourCle = gCleLocal && gHelCle = gCleLocal) && IsEmpty(colHist)' in vt and "Une des deux sources n'a pas pu être lue" in vx
         and vx.index("Une des deux sources") < vx.index('Ni le journal MIHA ni'), 'ECC D5 : texte de page vide, une seule source lue')
    doit(ph[('his_galFrise', 'Visible')].endswith('&& ' + F.PRET) and F.PRET in ph[('his_lblVideT', 'Visible')], 'ECC D2 : garde de lecture sur la page')
    # ECC D6 : « projet actuel » sur la page et l'A4, projet propre à chaque ligne
    doit('"Projet actuel du local · N° FM"' in ph[('his_galSyn', 'Items')] and F.IDENT4[6][0] == 'Projet actuel du local · N° FM', 'ECC D6 : libellé du projet actuel')
    doit('ThisItem.Projet' in ph[('his_lblRubL', 'Text')] and 'ThisItem.Projet' in props['Scr_HistA4'][1][('ha4_lblSrc', 'Text')], 'ECC D6 : projet de chaque ligne')
    # ECC D7 : icônes et libellés Imprimer identiques aux modèles (taille, place, couleur)
    for (en, cn), (mn, cm) in ((('Scr_Historique', 'his_imgImprimer'), ('Scr_Elements', 'ele_imgListing')),
                               (('Scr_Historique', 'his_lblImprimer'), ('Scr_Elements', 'ele_lblListing')),
                               (('Scr_HistA4', 'ha4_imgImprimer'), ('Scr_Bordereau', 'bor_imgImprimer')),
                               (('Scr_HistA4', 'ha4_lblImprimer'), ('Scr_Bordereau', 'bor_lblImprimer'))):
        a_ = {q: v for (c, q), v in props[en][1].items() if c == cn and q not in ('Visible', 'Text', 'Wrap')}
        b_ = {q: v for (c, q), v in props[mn][1].items() if c == cm and q not in ('Visible', 'Text', 'Wrap')}
        doit(a_ == b_, f'ECC D7 : {cn} diffère de {cm} {sorted(set(a_.items()) ^ set(b_.items()))[:4]}')
    # ECC D8 : A4, Avant / Après / Motif en trois lignes au plus (lignes de 48 px), sinon « … »
    pa4 = props['Scr_HistA4'][1]
    doit((pa4[('ha4_lblAvant', 'Text')], pa4[('ha4_lblApres', 'Text')], pa4[('ha4_lblMotif', 'Text')]) == ('ThisItem.Av4', 'ThisItem.Ap4', 'ThisItem.Mo4')
         and f'Av4: CoupeTexte(r.Avant, 9, {F.A4_AV})' in F.VUE and f'Mo4: CoupeTexte(r.Pourquoi, 9, {F.A4_MO})' in F.VUE, 'ECC D8 : textes A4 non préparés')
    longs = [("Salle d'attente consultations · Consultations externes", 9, 190, False, F.A4_AV),
             ('Salle de consultation pluridisciplinaire du service de médecine interne générale · Consultations externes du rez', 9, 190, False, F.A4_AV),
             ('Bureau médical et secrétariat du service de gériatrie aiguë · Gériatrie, revalidation et soins palliatifs', 9, 190, True, F.A4_AP),
             ("Changement d'utilisation · réorganisation complète du plateau de consultations pour accueillir la nouvelle unité de jour "
              "et le secrétariat commun aux trois services", 9, 308, False, F.A4_MO)]
    longs += [(r[k], t, w, g, m) for r in colhist(json.load(open(DONNEES, encoding='utf-8')), {}) for k, t, w, g, m in
              (('Avant', 9, 190, False, F.A4_AV), ('Apres', 9, 190, True, F.A4_AP), ('Pourquoi', 9, 308, False, F.A4_MO))]
    for t, taille, w, gras, wmax in longs:
        c = coupe(t, taille, wmax)
        n = lignes_label(c, (w - 13) / 1.1 / (1.06 if gras else 1), taille)
        doit(n <= F.A4_LIGNES and (c == t or c.endswith('…')), f'ECC D8 : A4 « {t[:40]}… » sur {n} lignes')

    # 12. Scr_HistA4
    ca, pa = props['Scr_HistA4']
    doit(pa[('ha4_btnImprimer', 'OnSelect')] == 'UpdateContext({locImpr: true}); Print()', 'A4 : Print')
    doit(pa[('ha4_galLignes', 'Items')] == F.LIGNES4 and 'colHistVue' in F.LIGNES4 and 'Filter(colHist' not in apres['Scr_HistA4'],
         'A4 : doit imprimer la vue filtrée telle quelle')
    doit(pa[('ha4_btnRetour', 'OnSelect')] == 'Navigate(Scr_Historique, ScreenTransition.None)', 'A4 : retour')
    doit(pa[('Scr_HistA4', 'Fill')] == 'ColorValue("#FFFFFF")', 'A4 : fond blanc')
    doit(all(pa[(c, 'Visible')].startswith('!locImpr') for c, _, _ in ca if c[4:] in
             ('rectOutils', 'btnRetour', 'imgRetour', 'lblRetour', 'lblConseil', 'btnImprimer', 'imgImprimer', 'lblImprimer', 'lblPages')), 'A4 : barre visible à l\'impression')
    feuille = [k for k in pa if k[0].startswith('ha4_') and not any(k[0].startswith(f'ha4_{x}') for x in
               ('rectOutils', 'btn', 'img', 'fond', 'lblRetour', 'lblConseil', 'lblPrec', 'lblSuiv', 'lblPages', 'lblImprimer', 'tmr'))]
    doit(not [k for k in feuille if 'gPal' in pa[k]], f'A4 : couleur de thème dans la feuille {[k for k in feuille if "gPal" in pa[k]][:3]}')
    for i, (lib, _) in enumerate(F.IDENT4):
        doit(pa[(f'ha4_lblIdL{i}', 'Text')] == f'"{lib}"', f'A4 : identification {lib}')
    doit([l for l, _ in F.IDENT4] == ['Site', 'Adresse', 'Bloc · niveau', 'Local', 'Service', 'Type de local', 'Projet actuel du local · N° FM', 'Auteurs'],
         'A4 : identification de A')
    doit(sum(w for _, _, w in F.COLS4) == 1286 and all(F.COLS4[i][1] + F.COLS4[i][2] == F.COLS4[i + 1][1] for i in range(len(F.COLS4) - 1)), 'A4 : colonnes')
    doit(F.Y4 + F.R4 * F.HL4 + 2 + 16 <= 730 and 232 < 242 and 242 + 28 == F.Y4, 'A4 : le tableau déborde')
    doit(F.HL4 >= math.ceil(F.A4_LIGNES * F.A4_TAILLE * 4 / 3 * 1.3) and F.Y4 + F.R4 * F.HL4 == 702, 'A4 : trois lignes de taille 9 ne tiennent pas dans une ligne du tableau')
    doit('gFicheQuand' in pa[('ha4_lblSource', 'Text')] and 'sans valeur contractuelle' in pa[('ha4_lblSource', 'Text')], 'A4 : pied')
    doit('sans valeur contractuelle' in avant['Scr_Bordereau'], 'A4 : « sans valeur contractuelle » sans modèle')
    doit('Anand Reckem' not in avant['Scr_Bordereau'] + avant['Scr_FicheInfl'] and 'Anand Reckem' not in apres['Scr_HistA4'], 'A4 : signature')
    for n in (0, 1, 8, 9, 10, 14, 59):                     # pagination A4 (modèle Scr_Bordereau)
        pages = max(1, math.ceil(n / F.R4))
        vus = []
        for page in range(1, pages + 1):
            k = max(0, min(F.R4, n - (page - 1) * F.R4))
            vus += list(range(1, n + 1))[:page * F.R4][-k:] if k else []
        doit(vus == list(range(1, n + 1)), f'pagination A4 : {n} lignes')

    # navigation
    doit(tout.count('Navigate(Scr_Historique,') == 2 and tout.count('Navigate(Scr_HistA4,') == 1 and tout.count('Navigate(Scr_Elements,') == 2,
         'entrées : palette (et retour de la fiche A4), comme Scr_Elements')
    cibles = set(re.findall(r'Navigate\((Scr_\w+)', tout))
    doit(cibles <= set(apres), f'Navigate vers un écran absent : {cibles - set(apres)}')
    doit(not re.search('[\U0001F000-\U0001FFFF☀-➿]', tout + en1[len(en0):]), 'emoji')

    # textes fixes des nouveaux écrans sur une ligne : jamais coupés (estimation + 10 %, marges)
    for nom in F.NOUVEAUX_ECRANS:
        c, p = props[nom]
        for n, typ, gal in c:
            t = p.get((n, 'Text'), '')
            t = t.replace('" & Text(gFicheQuand, "dd/mm/yyyy à hh:mm") & "', '09/12/2026 à 16:21')
            if not typ.startswith('Label') or not re.fullmatch(r'"[^"]*"', t) or p.get((n, 'Wrap')) != 'false' or not p[(n, 'Width')].isdigit():
                continue
            dispo = int(p[(n, 'Width')]) - int(p.get((n, 'PaddingLeft'), '5')) - int(p.get((n, 'PaddingRight'), '5'))
            besoin = math.ceil(1.1 * largeur(t[1:-1], float(p[(n, 'Size')]), 'Semibold' in p.get((n, 'FontWeight'), '')))
            doit(besoin <= dispo, f'{nom}.{n} : texte fixe coupé ({besoin} > {dispo}) {t[:50]}')
    for t, w, taille, g in [(r[1], 146, 10, True) for r in F.RUBRIQUES] + [
            ('Heloise V2 · 59', 104, 10, True), ('Toutes', 72, 10, True), ('2026 · 14', 72, 10, True),
            ('Sources : « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le 09/12/2026 à 16:21. '
             'Généré par MIHA, sans valeur contractuelle.', 950 - 5, 9, False),
            ('Avant barré : valeur remplacée. « vide » : champ non renseigné. Heure absente : demande Heloise de V2, dont seuls le nom et le '
             'service qui changent sont indiqués.', 1286 - 5, 9, False),
            ('59 sur 59 changements, du plus récent au plus ancien', 400 - 5, 10, False),
            ('Journal MIHA non lu : seules les demandes Heloise V2 sont affichées.', 650 - 5, 10, False),
            ('59 changements sur 60 du 14/03/2023 au 18/11/2026 · filtres : rubrique Nom et service Heloise, source Heloise V2, année 2026', 940 - 5, 10, False),
            ('lot 20260317-100600-171', 180 - 8 - 5, 9, False), ('lot 20260317-100600-171', 256 - 5, 10, False),
            ('Nom et service Heloise', 174 - 8 - 5, 9, False),
            ('Influences externes · projet 000001', F.CHW - 5, 10, False), ('Champ · rubrique · projet', F.CHW - 5, 10, True), ('MIHA · projet 000001', 180 - 8 - 5, 10, False), ('CHJ/A/N00/001 · Salle d\'attente consultations · journal MIHA et demandes Heloise V2, '
                                                                'lecture seule', 760 - 5, 11, False)]:
        doit(math.ceil(1.1 * largeur(t, taille, g)) <= w, f'texte coupé : {t[:60]} ({math.ceil(1.1 * largeur(t, taille, g))} > {w})')

    # 15. simulation sur les données de test (T15, table A)
    donnees = json.load(open(DONNEES, encoding='utf-8'))
    libs = {}
    for k, lib, rub in re.findall(r'\{k: "([a-z_]*)", lib: "([^"]*)", rub: "([a-z_]*)"', p1[('Scr_Local', 'OnVisible')]):
        libs.setdefault('titre:' + rub if k == rub else lib, lib if k == rub else rub)
    fiche_libs = {lib: libs.get('titre:' + rub, 'Autre') for lib, rub in libs.items() if not lib.startswith('titre:')}
    doit(fiche_libs.get('Nom du local') == 'Identité' and fiche_libs.get('Service') == 'Identité', 'Nom du local / Service : pas en Identité')
    h = colhist(donnees, fiche_libs)
    rubs = {r['Rubrique'] for r in h}
    doit(len(h) == 14 and rubs == {'Dimensions', 'Usage', 'Technique', 'Sécurité', 'Influences externes', 'Nom et service Heloise'},
         f'historique_001 : {len(h)} lignes, rubriques {sorted(rubs)}')
    doit(rubs <= {k for k, _, _ in F.RUBRIQUES}, 'rubrique inconnue de HistRubriques')
    doit(all(r[c] for r in h for c in ('Jour', 'Qui', 'Champ', 'Avant', 'Apres', 'Rubrique', 'Source', 'Ref', 'Contexte', 'Pourquoi')), 'champ vide')
    doit(h[0]['Jour'] == '18/11/2026' and h[0]['Champ'] == 'Nom et service' and h[0]['Avant'] == 'Dégagement · Circulations', 'ligne la plus récente')
    doit(not [r for r in h if r['Source'] == 'MIHA' and r['Ref'].startswith('demande') and 'demande' in r['Pourquoi']], 'demande répétée entre motif et réf.')
    print('historique_001.json :', len(h), 'lignes ; rubriques :', ', '.join(f'{x} {sum(r["Rubrique"] == x for r in h)}' for x, _, _ in F.RUBRIQUES if x in rubs))
    # cas particuliers des règles de colHist
    ex = [dict(liste='journal', cree='2026-12-01T10:00:00', Title='CHJ/A/N00/001', Champ='Nom du local', Avant='Bureau', Apres='Salle de soins',
               Motif='', Origine=F.CU, Lot='', Demande='M0012'),
          dict(liste='journal', cree='2026-12-02T10:00:00', Title='CHJ/A/N00/001', Champ='Type de sol', Avant='', Apres='Bois',
               Motif='Autre : panneau acoustique ajouté', Origine='Modification', Lot='20261202-100000-171', Demande=''),
          dict(liste='heloise', cree='2026-12-03T10:00:00', ID_Request='0103', Room_Number='CHJ/A/N00/001', Room_Name='', Service_Name='Circulations',
               Room_Projete='Local X', Service_Projeté='Circulations')]
    ex.append(dict(liste='heloise', cree='2026-12-04T10:00:00', ID_Request='0104', Room_Number='CHJ/A/N00/001', Room_Name='test',
                   Service_Name='test', Room_Projete='test', Service_Projeté='test'))       # ECC D4 : rien ne change
    hx = colhist(ex, fiche_libs)
    doit(len(hx) == 3 and not [r for r in hx if r['Ref'] == 'demande 0104'], 'ECC D4 : demande Heloise sans changement comptée')
    doit('Coalesce(Room_Name, "") <> Coalesce(Room_Projete, "") || Coalesce(Service_Name, "") <> Coalesce(\'Service_Projeté\', "")' in F.HIST_NOUVEAU,
         'ECC D4 : filtre des demandes sans changement absent')
    doit(hx[2]['Rubrique'] == 'Identité' and hx[2]['Contexte'] == 'Demande Heloise M0012' and hx[2]['Pourquoi'] == F.CU and hx[2]['Ref'] == 'demande M0012',
         f'changement d\'utilisation MIHA : {hx[2]}')
    doit(hx[1]['Contexte'] == 'panneau acoustique ajouté' and hx[1]['Avant'] == 'vide' and hx[1]['Rubrique'] == 'Usage', f'motif « Autre » : {hx[1]}')
    doit(hx[0]['Champ'] == 'Nom du local' and hx[0]['Avant'] == 'vide' and hx[0]['Apres'] == 'Local X', f'Heloise, « vide » par morceau : {hx[0]}')
    for frag in ('"Demande Heloise " & j.Demande', 'm = "Autre", Coalesce(Trim(Mid(j.Motif, Len(m) + 4)), "Autre")', 'Coalesce(h.Room_Name, "vide")',
                 '"Demande Heloise " & h.ID_Request', 'If(dn = ds, "Nom et service", ds, "Service", "Nom du local")'):
        doit(frag in F.HIST_NOUVEAU, f'colHist : règle absente de la formule {frag}')
    doit(f'j.Origine = "{F.CU}", "Nom et service Heloise"' not in F.HIST_NOUVEAU, 'changement d\'utilisation MIHA classé hors Identité')
    # vue filtrée : nombre de lignes, numéros, fin de frise
    for f, n in (({'Rub': '', 'Src': '', 'An': ''}, 14), ({'Rub': 'Dimensions', 'Src': '', 'An': ''}, 3), ({'Rub': '', 'Src': 'Heloise V2', 'An': ''}, 2),
                 ({'Rub': '', 'Src': '', 'An': '2026'}, 2), ({'Rub': 'Sécurité', 'Src': 'MIHA', 'An': ''}, 3), ({'Rub': 'Usage', 'Src': 'Heloise V2', 'An': ''}, 0)):
        v = vue(h, f)
        doit(len(v) == n and (not v or (v[-1]['Fin'] and sum(r['Fin'] for r in v) == 1 and [r['N'] for r in v] == list(range(1, n + 1)))),
             f'filtre {f} : {len(v)} lignes au lieu de {n}')
    print('années présentes :', ', '.join(f'{a} {sum(r["An"] == a for r in h)}' for a in sorted({r['An'] for r in h}, reverse=True)))
    # résumé de la palette : texte exact de chaque cas, 3 lignes au plus, chaque ligne <= LARGE, couleur
    mihas = [r for r in h if r['Source'] == 'MIHA']
    long = [dict(h[0], Qui='Marie-Christine Vandenberghe-Dupont')] + h[1:]
    cas = [('normal (données de test)', resume(h), chaud(True, True),
            '14 changements · 000001\n18/11/2026 · Anand Reckem\nDemande Heloise 0102'),
           ('sans projet', resume(h, projet=''), chaud(True, True), '14 changements · sans projet\n18/11/2026 · Anand Reckem\nDemande Heloise 0102'),
           ('un seul changement', resume(h[-1:]), chaud(True, True), '1 changement · projet 000001\n14/03/2023 · Anand Reckem\nRelevé sur place'),
           ('aucun changement', resume([]), chaud(True, True), 'Aucun changement enregistré\njournal MIHA et Heloise V2\nprojet 000001'),
           ('lecture en cours', resume(h, False, False, True), chaud(False, False, True), "Lecture de l'historique…"),
           ('journal et Heloise non lus', resume([], False, False), chaud(False, False), 'Historique non lu\nRouvrez le local pour relire'),
           ('incomplet : Heloise V2 non lu', resume(mihas, True, False), chaud(True, False),
            '12 changements · 000001\n17/03/2026 · Anand Reckem\nincomplet : Heloise V2 non lu'),
           ('incomplet : journal MIHA non lu', resume([r for r in h if r['Source'] != 'MIHA'], False, True), chaud(False, True),
            '2 changements · 000001\n18/11/2026 · Anand Reckem\nincomplet : journal non lu'),
           ('incomplet, rien trouvé', resume([], True, False), chaud(True, False), 'Aucun changement enregistré\nincomplet : Heloise V2 non lu\nprojet 000001'),
           ('nom très long', resume(long), chaud(True, True), None),
           ('dernier changement avec projet', resume([dict(r, Projet='000002') for r in mihas], True, True), chaud(True, True),
            '12 changements · 000002\n17/03/2026 · Anand Reckem\nRelevé sur place'),
           # ECC D2 : lecture d'un autre local en cours (colHist encore celle du local précédent), états intermédiaires du Concurrent
           ('lecture, journal lu, Heloise pas encore', resume(h, True, False, charge=True, prete=False), chaud(True, False, True), "Lecture de l'historique…"),
           ('lecture, les deux lus, colHist ancienne', resume(h, True, True, charge=True, prete=False), chaud(True, True, True), "Lecture de l'historique…"),
           ('recherche pendant une fiche prête', resume(h, True, True, charge=True, prete=True), chaud(True, True, True),
            '14 changements · 000001\n18/11/2026 · Anand Reckem\nDemande Heloise 0102')]
    for nom_cas, t, ch_, attendu in cas:
        ls = t.split('\n')
        doit(attendu is None or t == attendu, f'résumé « {nom_cas} » : {t!r}')
        doit(len(ls) <= 3 and all(math.ceil(1.1 * largeur(l, 11)) <= 220 for l in ls),          # ECC D3 : marge de 10 %
             f'résumé « {nom_cas} » trop large : {[(l, math.ceil(1.1 * largeur(l, 11))) for l in ls]}')
        doit(lignes_label(t, 220, 11) <= 3, f'résumé « {nom_cas} » sur plus de 3 lignes')
        print(f'  palette, {nom_cas:<32} [{"Chaud" if ch_ else "Encre2"}] : ' + ' / '.join(ls))
    doit(resume(long).split('\n')[2] == 'Demande Heloise 0102' and resume(long).split('\n')[1].endswith('…'), 'nom long : contexte chassé ou nom non coupé')
    doit(F.LARGE * 11 <= 2200 and F.RESUME.startswith('If(!IsBlank(gCharge) && gFicheCle <> gCleLocal, "Lecture de l\'historique…", '),
         'ECC D2 / D3 : garde de lecture ou largeur du résumé')
    doit('If(LargeurTexte(l1, 11, false) <= 200, l1, CoupeTexte(c & " · " & If(IsBlank(p), "sans projet", p), 11, 200))' in F.RESUME, 'ECC D3 : repli de la ligne 1')
    fv = p1[('Scr_Local', 'OnVisible')]
    doit(fv.index('Set(gFicheCle, ""); Set(gInflCle, "")') < fv.index('ClearCollect(colHist,') < fv.index('Set(gFicheCle, If('),
         'ECC D2 : gFicheCle doit être vidée avant la lecture et reposée après colHist')
    for l in ('Historique non lu', 'Rouvrez le local pour relire', "Lecture de l'historique…", 'incomplet : journal non lu', 'incomplet : Heloise V2 non lu',
              'sans projet', 'projet ', 'Aucun changement enregistré', 'journal MIHA et Heloise V2', ' changements', ' changement'):
        doit(f'"{l}"' in F.RESUME, f'résumé : « {l} » absent de la formule')
    doit('Historique du local' == p1[('loc_lblTHist', 'Text')].strip('"'), 'titre de la palette : pas de compte')
    # synthèse de la page sur les données de test : rien n'est coupé
    for (lib, v, s) in synthese(h) + synthese([], True, True, '', '') + synthese(h, False, True):
        doit(math.ceil(1.1 * largeur(lib, 10)) <= 225 and math.ceil(1.1 * largeur(v, 13, True)) <= 225 and math.ceil(1.1 * largeur(s, 10)) <= 225,
             f'synthèse : texte coupé {lib} / {v} / {s}')
        doit(not v.endswith('…') and not s.endswith('…'), f'synthèse coupée sur les données de test : {lib} {v} {s}')
    print('  synthèse :', ' | '.join(f'{l} : {v} ({s})' for l, v, s in synthese(h)))
    # valeurs courtes jamais coupées : page (taille 11, marge droite 0) et étage (taille 10) ; le défaut T15 est reproduit puis corrigé
    courtes = ['Non', 'Oui', 'vide', '3', '0', '84,6', '30 min', 'AD1', 'G0', 'Carrelage', "Salle d'attente", 'Dégagement · Circulations']
    for r in vue(h, {'Rub': '', 'Src': '', 'An': ''}) + [dict(Avant=a, Apres='AD1 · Négligeable (IPX0) en local technique') for a in courtes]:
        la = math.ceil(largeur(r['Avant'], 11) * 1.1) + 6
        lb = math.ceil(largeur(r['Apres'], 11, True) * 1.1) + 6
        w = la if la <= F.AV_COURT else min(la, max(F.AV_COURT, F.ZONE - 20 - lb))
        if la <= F.AV_COURT:
            doit(w >= math.ceil(1.1 * largeur(r['Avant'], 11)), f'page : « {r["Avant"]} » coupée')
        doit(w + 2 + 16 + 2 + 40 <= F.ZONE or w == F.AV_COURT or la <= F.AV_COURT, f'page : « {r["Avant"]} » ne laisse pas de place à Après')
    for a in courtes[:9]:
        l10 = largeur(a, 10)
        t15 = min(l10 + 4, 120, max(60, 224 - largeur('Oui', 10, True))) - 5
        la = math.ceil(l10 * 1.1) + 6
        t16 = la if la <= 92 else min(la, 120, max(92, 224 - largeur('Oui', 10, True)))
        doit(t16 >= math.ceil(1.1 * l10), f'étage : « {a} » encore coupée')
        if a == 'Non':
            doit(t15 < 1.1 * l10, 'le défaut T15 n\'est pas reproduit par le modèle (« Non »)')
    print('  largeur de « Avant » : Non ->', math.ceil(largeur('Non', 11) * 1.1) + 6, 'px (page),', math.ceil(largeur('Non', 10) * 1.1) + 6, 'px (étage)')
    print(f'pages A4 : 14 lignes -> {math.ceil(14 / F.R4)} pages ; 59 lignes -> {math.ceil(59 / F.R4)} pages ({F.R4} lignes de {F.HL4} px)')

    print(f'écrans : {len(apres)} ; Scr_Local {len(c0)} -> {len(c1)} contrôles ; Scr_Historique {len(ch)} ; Scr_HistA4 {len(ca)} ; '
          f'noms uniques : {len(set(tous_noms))} ; en-tête et rail comparés à Scr_Elements : {communs} propriétés')
    print('Résultat :', 'OK' if not err else f'{len(err)} problème(s)')
    for e in err[:60]:
        print('  ', e)
    return 0 if not err else 1


if __name__ == '__main__':
    sys.exit(main())
