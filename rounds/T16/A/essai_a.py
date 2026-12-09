"""MIHA, T16, table A : essai du module t16_a.py (palette « Historique du local », Scr_Historique, Scr_HistA4).

Régénère v7 en mémoire (comme tools/miha_t15.py : miha_t13 -> optim T14 -> types IfError -> t15_c -> t15 -> bloc |-), applique t16_a
après t15, puis vérifie :
  0. la régénération sans T16 redonne exactement v7/screens (écrans) ;
  1. YAML valide (yaml.safe_load) sur les 14 écrans ;
  2. fxcheck « ok » et conversion française (to_fr) sur toutes les formules nouvelles ou modifiées, et sur App.Formulas ;
  3. noms de contrôles uniques dans toute l'appli ;
  4. IfError : la branche d'erreur rend le même type que la branche normale (formules nouvelles ou modifiées) ;
  5. Concurrent : ni UpdateContext, ni variable ou collection affectée dans deux branches ;
  6. aucune formule sur une ligne YAML simple ne contient « : » ni « # » (bloc |- de miha_t14) ;
  7. contrôles propres à T16 : onglet Journal supprimé et plus référencé, plus de locVue, colHist identique dans les trois copies,
     aucune lecture SharePoint nouvelle, cache de la fiche intact, écrans non visés identiques à v7, géométrie de la colonne de
     droite, palette au même dessin que Éléments, en-tête et rail de Scr_Historique identiques à Scr_Elements, impression,
     rien par ligne de galerie, App.Formulas (noms libres, icônes), simulation du résumé et de la préparation sur
     rounds/T15/A/historique_001.json, largeur de « Avant » (une valeur courte n'est jamais coupée).
Usage : python3 -B rounds/T16/A/essai_a.py
"""
import contextlib
import importlib.util
import io
import json
import math
import os
import re
import sys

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


A = _charge('t16_a', os.path.join(ICI, 't16_a.py'))
E14 = _charge('essai_t14', '/home/claude/norah/rounds/T14/F/essai.py')     # controles, args_haut, verifie_concurrent
E15 = _charge('essai_t15', '/home/claude/norah/rounds/T15/F/essai.py')     # derniere, iferrors
import a_t13 as AT13  # noqa: E402  (RUBRIQUES de la fiche : libellé -> rubrique)

V7 = '/home/claude/norah/v7'
PAR_LIGNE = re.compile(r'\b(LookUp|Filter|CountIf|CountRows|Sum|Distinct|Sort|SortByColumns|ForAll|AddColumns|First|Last|Split|LargeurTexte|Text|'
                       r'Concat|Ico2C|IcoSvg)\(')
LISTES = ["'MIHA - Journal des locaux'", "'Heloise - Room Change Request Details'", "'HEL-ISE'", "'HEL-Element'", "'Liste des projets'",
          "'HEL-ISE_Influences_Externes'", "'REF_Influences_Externes_RGIE_COMPLETE'", 'PRISME', "'MIHA - Index de recherche'"]


# ------------------------------------------------------------------ outils de mesure (même estimation que LargeurTexte)
def largeur(t, taille, gras=False):
    w = 0
    for c in t:
        w += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * w)


def lignes_label(texte, w, taille):
    """Nombre de lignes d'un Label à retour à la ligne (coupure aux espaces, Char(10) respecté)."""
    n = 0
    for par in texte.split('\n'):
        cur = ''
        n += 1
        for mot in par.split(' '):
            essai = (cur + ' ' + mot).strip()
            if cur and largeur(essai, taille) > w:
                n += 1
                cur = mot
            else:
                cur = essai
    return n


# ------------------------------------------------------------------ simulation (Python) de la préparation de colHist et du résumé
LIB_RUB = {ch[1]: rt for _, rk, rt, champs in AT13.RUBRIQUES for ch in champs}


def prepare(data, k='CHJ/A/N00/001'):
    lignes = []
    for r in data:
        if r['liste'] == 'journal' and r['Title'] == k:
            a, b = r['Avant'] or 'vide', r['Apres'] or 'vide'
            champ = r['Champ']
            rub = 'Influences externes' if champ.startswith('Influence') else LIB_RUB.get(champ, 'Autre')
            motif = r['Motif'] or ''
            m = motif.split(' : ')[0]
            if r['Demande']:
                c = 'Demande Heloise ' + r['Demande']
            elif not motif:
                c = r['Origine']
            elif m == 'Autre':
                c = motif[len(m) + 3:].strip() or 'Autre'
            else:
                c = m
            c = c if len(c) <= 36 else c[:35] + '…'
            pq = ("Changement d'utilisation · " if r['Origine'] == "Changement d'utilisation" else '') + (motif or r['Origine']) + \
                 (' · demande ' + r['Demande'] if r['Demande'] else '')
            jour = r['cree'][8:10] + '/' + r['cree'][5:7] + '/' + r['cree'][:4]
            lignes.append(dict(Tri=r['cree'], Jour=jour, Qui='Anand Reckem', Source='MIHA', Champ=champ, Rubrique=rub, Avant=a, Apres=b,
                               Pourquoi=pq, Contexte=c, An=r['cree'][:4]))
        if r['liste'] == 'heloise' and r['Room_Number'] == k and not r['ID_Request'].startswith('M'):
            dn, ds = r['Room_Name'] != r['Room_Projete'], r['Service_Name'] != r['Service_Projeté']
            champ = 'Nom et service' if dn and ds else 'Service' if ds else 'Nom du local'
            a = f"{r['Room_Name']} · {r['Service_Name']}" if dn and ds else r['Service_Name'] if ds else r['Room_Name']
            b = f"{r['Room_Projete']} · {r['Service_Projeté']}" if dn and ds else r['Service_Projeté'] if ds else r['Room_Projete']
            jour = r['cree'][8:10] + '/' + r['cree'][5:7] + '/' + r['cree'][:4]
            lignes.append(dict(Tri=r['cree'], Jour=jour, Qui='Anand Reckem', Source='Heloise V2', Champ=champ, Rubrique='Nom et service Heloise',
                               Avant=a or 'vide', Apres=b or 'vide', Pourquoi=f"Demande Heloise {r['ID_Request']} (V2)",
                               Contexte='Demande Heloise ' + r['ID_Request'], An=r['cree'][:4]))
    return sorted(lignes, key=lambda x: x['Tri'], reverse=True)


def resume(h, jl=True, hl=True, charge=False):
    """Miroir exact de t16_a.RESUME."""
    if not jl and not hl:
        return "Lecture de l'historique…" if charge else 'Historique non lu : rouvrez la fiche du local pour réessayer'
    x = 'incomplet : journal MIHA non lu' if not jl else 'incomplet : Heloise V2 non lu' if not hl else ''
    if not h:
        return 'Aucun changement enregistré\n' + (x or 'journal MIHA et Heloise V2')
    n, d = len(h), h[0]
    return f"{n}{' changements, dernier le' if n > 1 else ' changement, le'}\n{d['Jour']} par {d['Qui']}\n{x or d['Contexte']}"


def avant_w(a, b):
    """Miroir exact de t16_a.AVANT_W."""
    wa, wb = math.ceil(largeur(a, 11) * 1.08) + 12, largeur(b, 11, True) + 12
    return wa if wa <= 72 else min(wa, max(120, 382 - wb))


def derniere(b):
    """Type grossier de la dernière instruction (rounds/T15/F/essai.py), NbFr, Text et Concatenate rendant du texte."""
    t = E15.derniere(b)
    return 'texte' if re.match(r'^autre:(NbFr|Text|Concatenate)\(', t) else t


# ------------------------------------------------------------------ essai
def main():
    err = []
    doit = lambda c, m: c or err.append(m)  # noqa: E731
    with contextlib.redirect_stdout(io.StringIO()):
        ecr = M15.M.ecrans()
    base, finaux = {}, {}
    for nom, y in ecr:
        y1 = M15.F.ecran(nom, M15.C.ecran(nom, M15.types_iferror(nom, M15.O.ecran(nom, y))))
        base[nom] = M15.bloc(y1)
        doit(base[nom] == open(f'{V7}/screens/{nom}.yaml').read(), f'{nom} : la régénération ne redonne pas v7')       # 0
        y2 = A.ecran(nom, y1)
        # 6. avant bloc : toute ligne simple nouvelle contenant « : » sera passée en bloc ; après bloc, plus aucune
        finaux[nom] = M15.bloc(y2)
        if nom not in A.TRAITE:
            doit(finaux[nom] == base[nom], f'{nom} : écran non visé modifié')
    for nom, y in A.nouveaux():
        finaux[nom] = M15.bloc(y)
    doit(len(finaux) == 14, f'{len(finaux)} écrans au lieu de 14')

    tous_noms, props_par_ecran = [], {}
    for nom, y in finaux.items():
        try:                                                                                                        # 1
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            err.append(f'{nom} : YAML invalide {e}')
            continue
        for ln in y.split('\n'):                                                                                    # 6
            m = re.match(r'^\s+[A-Za-z]+: (=.*)$', ln)
            if m and (': ' in m.group(1) or ' #' in m.group(1)):
                err.append(f'{nom} : formule sur une ligne simple avec « : » {ln.strip()[:60]}')
        ctl, props = E14.controles(y)
        props_par_ecran[nom] = (ctl, props)
        tous_noms += [n for n, _, _ in ctl]
        p0 = E14.controles(base[nom])[1] if nom in base else {}
        for k, fx in props.items():
            if p0.get(k) == fx:
                continue
            if check(fx) != 'ok':                                                                                   # 2
                err.append(f'{nom}.{k} : fxcheck {check(fx)}')
            try:
                to_fr(fx)
            except Exception as e:  # noqa: BLE001
                err.append(f'{nom}.{k} : to_fr {e}')
            for s in E15.iferrors(fx):                                                                              # 4
                br = E14.args_haut(s, len('IfError'))
                ty = [derniere(b) for b in br[:2]]
                if len(br) < 2 or ty[0] != ty[1]:
                    err.append(f'{nom}.{k} : IfError de types différents {ty}')
            err += [f'{nom}.{k} : {p}' for p in E14.verifie_concurrent(fx)]                                         # 5
    doubles = sorted({n for n in tous_noms if tous_noms.count(n) > 1})                                               # 3
    doit(not doubles, f'noms de contrôles en double : {doubles[:6]}')

    # ---------------------------------------------------------------- App.Formulas
    en0 = M15.F.formules(M15.C.formules(M15.O.formules(M15.M.formulas())))
    en = A.formules(en0)
    doit(en.startswith(en0.split('\nIcones2C = Table(')[0]), 'App.Formulas : début changé')
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en) if b.strip() and not b.startswith('//')]
    mauvais = [b[:50] for b in blocs if check(b.split('\n//')[0].rstrip().rstrip(';')) != 'ok']
    doit(not mauvais, f'App.Formulas déséquilibré : {mauvais[:3]}')
    try:
        to_fr(en)
    except Exception as e:  # noqa: BLE001
        err.append(f'App.Formulas : to_fr {e}')
    ico = re.search(r'Icones2C = Table\((.*?)\n\);', en, re.S).group(1)
    cles = re.findall(r'\{k: "([a-z_0-9]+)"', ico)
    doit(cles[-3:] == ['x_historique', 'x_heloise', 'x_imprimer'] and len(cles) == 12, f'Icones2C : {cles}')
    tab = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1))
    for nom in ('Scr_Local', 'Scr_Historique', 'Scr_HistA4'):     # icônes vides : clé absente de la table
        for k in re.findall(r'IcoSvg\("([a-z_]+)"', finaux[nom]):
            doit(k in tab, f'{nom} : IcoSvg("{k}") absente de IcoTab (icône vide)')
        for k in re.findall(r'Ico2C\("([a-z_]+)"', finaux[nom]):
            doit(k in cles, f'{nom} : Ico2C("{k}") absente de Icones2C')
    for k, t, i in A.RUBRIQUES:
        doit(i in cles, f'icône absente : {i}')
    doit(en.count('HistRubriques = Table(') == 1, 'HistRubriques absente')

    # ---------------------------------------------------------------- Scr_Etage : seul le défaut « N… » change
    _, pe0 = E14.controles(base['Scr_Etage'])
    _, pe1 = props_par_ecran['Scr_Etage']
    for k in set(pe0) | set(pe1):
        if pe0.get(k) != pe1.get(k):
            ok = k == ('eta_lblHistAvant', 'PaddingRight') and pe1[k] == '0'
            ok = ok or (k in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect'))
                        and pe1[k] == pe0[k].replace(A.AV_T15, A.AV_T16) and pe1[k].count(A.AV_T16) == 2)
            doit(ok, f'Scr_Etage.{k} : changé hors du correctif « N… »')
    for court in ('Non', 'Oui', 'vide', '30 min', 'AD1', 'G0'):
        la = math.ceil(largeur(court, 10) * 1.08) + 12
        doit(la <= 72 and la >= largeur(court, 10) + 8, f'Scr_Etage : « {court} » encore coupé')
    # ---------------------------------------------------------------- Scr_Local
    y0, y = base['Scr_Local'], finaux['Scr_Local']
    c0, p0 = E14.controles(y0)
    c1, p1 = props_par_ecran['Scr_Local']
    noms1 = [n for n, _, _ in c1]
    for n in A.SUPPRIMES + ['loc_rectHSep', 'loc_lblHQuand', 'loc_lblHQuoi', 'loc_lblHPourquoi']:
        doit(n not in noms1, f'{n} encore présent')
        for nom, yy in finaux.items():
            doit(not re.search(rf'\b{n}\b', yy), f'{nom} : référence à {n}')
    for nom, yy in finaux.items():
        doit('locVue' not in yy, f'{nom} : locVue encore présent')
        doit('"journal"' not in yy or nom != 'Scr_Local', f'{nom} : valeur « journal »')
    ajoutes = [n for n in noms1 if n not in [x for x, _, _ in c0]]
    doit(ajoutes == ['loc_fondTHist', 'loc_imgTHist', 'loc_lblTHist', 'loc_lblNHist', 'loc_imgCHist', 'loc_btnTHist'], f'ajouts : {ajoutes}')
    doit(len(c1) == len(c0) - 10 + 6, f'Scr_Local : {len(c0)} -> {len(c1)} contrôles')
    # colHist : trois copies identiques, colonnes attendues
    copies = [p1[('Scr_Local', 'OnVisible')], p1[('loc_btnExtra', 'OnSelect')], p1[('loc_btnVoir', 'OnSelect')]]
    for fx in copies:
        doit(fx.count(A.HIST_NOUVEAU) == 1 and fx.count('colHist,') == 1, 'colHist : copie absente ou double')
    cols = [re.findall(r'[{,]\s*(\w+): ', re.search(r'\{Id: .*?Fin: false\}', A.HIST_NOUVEAU.split('Collect(colHistBrut, ForAll(Filter')[i]).group(0))
            for i in (0, 1)]
    doit(cols[0][:len(A.COLONNES)] == A.COLONNES or set(A.COLONNES) <= set(cols[0]), f'colonnes journal : {cols[0]}')
    doit(set(A.COLONNES) <= set(cols[1]), f'colonnes Heloise : {cols[1]}')
    for c in ('Champ', 'Avant', 'Apres', 'Rubrique', 'Source', 'Motif', 'Origine', 'Demande', 'Lot', 'Jour', 'Qui', 'Contexte'):
        doit(c in A.COLONNES, f'colonne manquante : {c}')
    # aucune lecture SharePoint nouvelle, cache de la fiche intact
    for nom, yy in finaux.items():
        for l in LISTES:   # écrans nouveaux : seulement la recherche « Aller à » de l'en-tête, comme Scr_Elements (ou rien : fiche A4)
            n0 = base[nom].count(l) if nom in base else (base['Scr_Elements'].count(l) if nom == 'Scr_Historique' and 'Index' in l else 0)
            doit(yy.count(l) == n0, f'{nom} : lecture de {l} {n0} -> {yy.count(l)}')
    ov0, ov1 = p0[('Scr_Local', 'OnVisible')], p1[('Scr_Local', 'OnVisible')]
    cache = ov0[ov0.index('If(gFicheCle = CleLocal(gNav)'):ov0.index('Set(gLocalID, gLoc.ID)')]
    doit(cache in ov1, 'cache de la fiche (gFicheCle, 10 min) modifié')
    doit(ov1.replace(A.HIST_NOUVEAU, '§').replace('UpdateContext({locEdit: false})', 'UpdateContext({locEdit: false, locVue: "fiche"})')
         == ov0.replace(A.HIST_ANCIEN, '§').replace(A.ETAGE_ERR, A.ETAGE_OK), 'OnVisible : autre changement que colHist, locVue et IfError')
    for c, q in (('loc_btnExtra', 'OnSelect'), ('loc_btnVoir', 'OnSelect'), ('loc_btnCharger', 'OnSelect')):
        doit(p1[(c, q)].replace(A.HIST_NOUVEAU, '§') == p0[(c, q)].replace(A.HIST_ANCIEN, '§').replace(A.ETAGE_ERR, A.ETAGE_OK),
             f'{c}.{q} : autre changement que colHist et IfError')
    for c, q in (('Scr_Local', 'OnVisible'), ('loc_btnVoir', 'OnSelect'), ('loc_btnCharger', 'OnSelect')):
        doit(A.ETAGE_ERR not in p1[(c, q)] and p1[(c, q)].count(A.ETAGE_OK) == 1, f'{c}.{q} : IfError de la lecture d\'étage')
    # invalidation : Réécrire le journal relit la fiche (et donc colHist) ; Relire / Utilisation invalident comme avant
    doit(p1[('loc_lblRejouer', 'OnSelect')] == p0[('loc_lblRejouer', 'OnSelect')] and 'Select(loc_btnExtra)' in p1[('loc_lblRejouer', 'OnSelect')],
         'Réécrire le journal : changé')
    doit((p1[('loc_lblRejouer', 'X')], p1[('loc_lblRejouer', 'Y')], p1[('loc_lblRejouer', 'Visible')]) ==
         (p0[('loc_lblRejouer', 'X')], p0[('loc_lblRejouer', 'Y')], p0[('loc_lblRejouer', 'Visible')]), 'Réécrire le journal : déplacé')
    doit('Set(gFicheCle, ""); Set(gInflCle, "")' in finaux['Scr_Relire'] and 'Set(gFicheCle, ""); Set(gInflCle, "")' in finaux['Scr_Utilisation'],
         'invalidation Relire / Utilisation')
    # titre « Fiche · n sur m renseignés » à la même place
    for q in ('X', 'Y', 'Width', 'Height', 'Text', 'Size'):
        doit(p1[('loc_lblVueFiche', q)] == p0[('loc_lblVueFiche', q)], f'loc_lblVueFiche.{q} changé')
    doit((p1[('loc_lblVueFiche', 'Color')], p1[('loc_lblVueFiche', 'FontWeight')], p1[('loc_lblVueFiche', 'Role')]) ==
         ('gPal.Encre', 'FontWeight.Semibold', 'TextRole.Heading2'), 'titre de la fiche')
    doit(('loc_galFiche', 'Visible') not in p1, 'loc_galFiche.Visible doit disparaître')
    # propriétés changées : liste fermée
    permis = {('Scr_Local', 'OnVisible'), ('loc_btnExtra', 'OnSelect'), ('loc_btnVoir', 'OnSelect'), ('loc_btnCharger', 'OnSelect'), ('loc_lblVueFiche', 'Color'),
              ('loc_lblVueFiche', 'FontWeight'), ('loc_lblVueFiche', 'Role'), ('loc_lblNote', 'Text'), ('loc_galFiche', 'Visible'),
              ('loc_btnAction', 'OnSelect'), ('loc_imgPlan', 'Height'), ('loc_lblPlanOuvrir', 'Y'), ('loc_rectSepD', 'Y')}
    permis |= {(f'loc_{k}{n}', q) for n in ('Infl', 'Elem') for k in A.DEC for q in ('Y', 'Height')}
    for k in set(p0) | set(p1):
        if k[0] in ajoutes or k[0] in A.SUPPRIMES or k[0] in ('loc_rectHSep', 'loc_lblHQuand', 'loc_lblHQuoi', 'loc_lblHPourquoi'):
            continue
        if p0.get(k) != p1.get(k) and k not in permis:
            err.append(f'Scr_Local.{k} : changé hors liste')
    # géométrie : plan, séparateur, trois palettes de 96 px, écart de 8 px, dans la colonne x 1016-1350, y 144-752
    g = lambda c, q: int(p1[(c, q)])  # noqa: E731
    doit(g('loc_imgPlan', 'Y') + g('loc_imgPlan', 'Height') + 4 == g('loc_lblPlanOuvrir', 'Y'), 'plan : lien collé à l\'image')
    doit(g('loc_lblPlanOuvrir', 'Y') + g('loc_lblPlanOuvrir', 'Height') < g('loc_rectSepD', 'Y') < A.PALETTES[0][1], 'séparateur')
    prec = None
    for n, y0p in A.PALETTES:
        f = (g(f'loc_fondT{n}', 'X'), g(f'loc_fondT{n}', 'Y'), g(f'loc_fondT{n}', 'Width'), g(f'loc_fondT{n}', 'Height'))
        doit(f == (1032, y0p, 302, 96), f'palette {n} : {f}')
        doit(1016 <= f[0] and f[0] + f[2] <= 1350 and 144 <= f[1] and f[1] + f[3] <= 752, f'palette {n} hors colonne')
        doit(prec is None or f[1] - prec == 8, f'palette {n} : écart {f[1] - (prec or 0)}')
        prec = f[1] + f[3]
        for k in ('imgT', 'lblT', 'lblN', 'imgC'):
            doit(f[1] <= g(f'loc_{k}{n}', 'Y') and g(f'loc_{k}{n}', 'Y') + g(f'loc_{k}{n}', 'Height') <= f[1] + f[3], f'{k}{n} déborde')
        doit((g(f'loc_btnT{n}', 'Y'), g(f'loc_btnT{n}', 'Height')) == (y0p, 96), f'bouton {n}')
    doit(prec == 744, f'fin des palettes : {prec}')
    # même dessin : Historique = Éléments, sauf texte, image, ordonnées, action
    diff_ok = {'Y', 'Text', 'Image', 'OnSelect', 'AccessibleLabel', 'DisplayMode', 'Color'}
    for k in A.DEC:
        for (c, q), v in p1.items():
            if c == f'loc_{k}Elem' and q not in diff_ok:
                doit(p1.get((f'loc_{k}Hist', q)) == v, f'palette : loc_{k}Hist.{q} diffère de Éléments')
        doit({q for (c, q) in p1 if c == f'loc_{k}Hist'} == {q for (c, q) in p1 if c == f'loc_{k}Elem'}, f'palette : propriétés de loc_{k}Hist')
    doit(p1[('loc_btnTHist', 'OnSelect')].endswith('Navigate(Scr_Historique, ScreenTransition.None)'), 'palette : navigation')
    # ---------------------------------------------------------------- Scr_Historique : en-tête, rail, retour, impression, rien par ligne
    ch, ph = props_par_ecran['Scr_Historique']
    ce, pe = props_par_ecran['Scr_Elements']
    communs = 0
    for (c, q), v in pe.items():
        h = 'his_' + c[4:]
        if c.startswith('ele_') and (h, q) in ph and re.search(r'_(rectEntete|btnMarque|imgSigle|lblApp|rectMarqueSep|imgMetier|lblFil|imgCote|btnFil|'
                                                                r'txtAller|imgLoupe|btnTheme|imgTheme|lblTheme|rectIndice|lblIndice|rectRes|lblRes|galRes|'
                                                                r'btnRes|rectRail|btnRail|imgRail|galRail|lblRail|fondRail|rectMsg|lblMsg)', c):
            communs += 1
            attendu = v.replace('ele_', 'his_').replace('"Éléments"', '"Historique"')
            doit(ph[(h, q)] == attendu, f'en-tête ou rail : {h}.{q} diffère de Scr_Elements')
    doit(communs > 80, f'en-tête et rail : {communs} propriétés comparées seulement')
    print('en-tête et rail comparés à Scr_Elements :', communs, 'propriétés')
    for c in ('btnLocal', 'fondLocal', 'imgLocal', 'lblLocal'):
        a_ = {q: v for (cc, q), v in pe.items() if cc == 'ele_' + c}
        b_ = {q: v for (cc, q), v in ph.items() if cc == 'his_' + c}
        doit(a_ and a_ == b_, f'retour « Local 001 » : {c} diffère de Scr_Elements')
    doit(ph[('his_lblFil4', 'Text')] == '"Local " & gNav.Local' and ph[('his_lblFil5', 'Text')] == '"Historique"', 'fil d\'Ariane')
    doit(ph[('his_btnImprimer', 'OnSelect')] == 'Navigate(Scr_HistA4, ScreenTransition.None)', 'Imprimer -> Scr_HistA4')
    doit(ph[('his_galFrise', 'Items')] == 'colHistVue', 'frise : Items')
    gal = {n: gg for n, _, gg in ch}
    for nomE in ('Scr_Historique', 'Scr_HistA4'):
        cc, pp = props_par_ecran[nomE]
        gg = {n: x for n, _, x in cc}
        for (c, q), v in pp.items():
            if gg.get(c) and q not in ('OnSelect',) and PAR_LIGNE.search(v):
                err.append(f'{nomE}.{c}.{q} : calcul par ligne de galerie')
    # filtres : toutes les actions recalculent la vue, une seule formule
    for c in ('his_btnRub', 'his_btnSrc', 'his_btnAn', 'his_lblEffacer'):
        doit(ph[(c, 'OnSelect')].endswith(A.VUE), f'{c} : vue non recalculée')
    doit(A.VUE in ph[('Scr_Historique', 'OnVisible')], 'OnVisible : vue non calculée')
    doit('Set(gCharge' not in props_par_ecran['Scr_HistA4'][1][('Scr_HistA4', 'OnVisible')] and 'hia_imgCharge' not in finaux['Scr_HistA4'], 'A4 : voile de chargement (comme les fiches)')
    doit('his_imgCharge' in finaux['Scr_Historique'], 'Scr_Historique : voile de chargement absent (recherche de l\'en-tête)')
    # ---------------------------------------------------------------- Scr_HistA4 : même modèle que Scr_FicheInfl / Scr_Bordereau, filtrée comme l'écran
    ca, pa = props_par_ecran['Scr_HistA4']
    doit(pa[('hia_btnImprimer', 'OnSelect')] == 'UpdateContext({locImpr: true}); Print()', 'A4 : Print')
    doit(pa[('hia_galLignes', 'Items')] == A.LIGNES4 and 'colHistVue' in A.LIGNES4, 'A4 : lignes non filtrées comme à l\'écran')
    doit(pa[('hia_btnRetour', 'OnSelect')] == 'Navigate(Scr_Historique, ScreenTransition.None)', 'A4 : retour')
    doit(pa[('Scr_HistA4', 'Fill')] == 'ColorValue("#FFFFFF")', 'A4 : fond blanc')
    doit(all(pa[(c, 'Visible')] == '!locImpr' for c, _, _ in ca if c.startswith('hia_') and c[4:] in
             ('rectOutils', 'btnRetour', 'imgRetour', 'lblRetour', 'lblConseil', 'btnImprimer', 'imgImprimer', 'lblImprimer')), 'A4 : barre visible à l\'impression')
    for i, (lib, _) in enumerate(A.IDENT4[:6]):
        doit(pa[(f'hia_lblIdL{i}', 'Text')] == f'"{lib}"', f'A4 : identification {lib}')
    doit(sum(w for _, _, w, _, _, _ in A.COLS4) == 1286 and all(A.COLS4[i][1] + A.COLS4[i][2] == A.COLS4[i + 1][1] for i in range(len(A.COLS4) - 1)),
         'A4 : colonnes')
    doit(A.Y4 + A.R4 * A.HL4 + 6 + 20 <= 730, 'A4 : le tableau déborde sur le pied')
    # points d'entrée : la palette (comme Éléments), retour depuis la fiche A4
    tout = '\n'.join(finaux.values())
    doit(tout.count('Navigate(Scr_Historique') == 2 and tout.count('Navigate(Scr_Elements') == 2, 'points d\'entrée (palette, retour de la fiche A4)')
    doit(tout.count('Navigate(Scr_HistA4') == 1, 'entrée de la fiche A4')

    # ---------------------------------------------------------------- données fictives T15 (CHJ/A/N00/001), résumé, largeurs
    data = json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json', encoding='utf-8'))
    h = prepare(data)
    doit(len(h) == 14 and h[0]['Jour'] == '18/11/2026', f'préparation : {len(h)} lignes')
    doit(not [x for x in h if x['Rubrique'] == 'Autre'], 'rubrique « Autre » sur les données de test')
    doit({x['Rubrique'] for x in h} <= {k for k, _, _ in A.RUBRIQUES}, 'rubrique inconnue de HistRubriques')
    for x in h:
        doit(all(x[k] for k in ('Jour', 'Qui', 'Champ', 'Rubrique', 'Avant', 'Apres', 'Pourquoi', 'Contexte')), f'champ vide : {x}')
    cas = [('normal', resume(h)), ('un seul', resume(h[-1:])), ('aucun', resume([])), ('non lu', resume(h, False, False)),
           ('lecture en cours', resume(h, False, False, True)), ('incomplet (Heloise)', resume(h, True, False)),
           ('incomplet (journal), aucun', resume([], False, True))]
    for nom, t in cas:
        n = lignes_label(t, 220 - 5, 11)
        doit(n <= 3, f'résumé « {nom} » sur {n} lignes : {t!r}')
        print(f'résumé {nom:28} ({n} l.) : {t!r}')
    print('rubriques (données de test) :', ', '.join(f'{r} {sum(1 for x in h if x["Rubrique"] == r)}' for r in dict.fromkeys(x['Rubrique'] for x in h)))
    for k, t, _ in A.RUBRIQUES:
        doit(largeur(t, 10, True) <= 136, f'libellé de rubrique coupé : {t}')
    for x in h:
        w = avant_w(x['Avant'], x['Apres'])
        besoin = largeur(x['Avant'], 11) + 4
        if math.ceil(largeur(x['Avant'], 11) * 1.08) + 12 <= 72:
            doit(w >= besoin + 8, f'valeur courte coupée : {x["Avant"]} ({w} px)')
        doit(w + 18 + 40 <= 400 or w == 120, f'Avant trop large : {x["Avant"]}')
    for court in ('Non', 'Oui', 'vide', '30 min', '3', '0', 'AD1', 'G0'):
        doit(avant_w(court, 'Une valeur après vraiment très longue, qui dépasse la colonne') >= largeur(court, 11) + 12,
             f'valeur courte coupée : {court}')
    print('largeur de « Avant » : Non ->', avant_w('Non', 'Oui'), 'px ;', "« Salle d'attente consultations · Consultations externes » ->",
          avant_w("Salle d'attente consultations · Consultations externes", 'Dégagement · Circulations'), 'px')
    pal = int(props_par_ecran['Scr_Local'][1][('loc_lblNHist', 'Height')])
    doit(pal >= 3 * 18, f'résumé : hauteur {pal} pour 3 lignes')

    print('écrans :', len(finaux), '· contrôles : Scr_Local', len(c0), '->', len(c1), '· Scr_Historique', len(ch), '· Scr_HistA4', len(ca),
          '· noms uniques :', len(tous_noms))
    print('Résultat :', 'OK' if not err else f'{len(err)} problème(s)')
    for e in err[:40]:
        print('  ', e)
    return 0 if not err else 1


if __name__ == '__main__':
    sys.exit(main())
