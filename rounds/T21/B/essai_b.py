"""MIHA, T21, table B, version 3 finale (tour 3) : essai du lot 2 de B (Scr_ProjPlanning, Scr_ProjAtlas, Scr_ProjFile) et maquettes PNG
rendues depuis le YAML (préfixe v3_).

0. Sans T21, tools/miha_t20.py (ecrans(), formules()) redonne exactement v9/ (16 écrans, App.Formulas en et fr).
1. Module appliqué : la vraie couche A (rounds/T21/A/t21_a.py, lue telle quelle ; plus aucun bouchon), puis t21_b.py ; mêmes étapes
   que miha_t20 (T20.ecran puis A.ecran puis B.ecran, puis bloc |-), écrans nouveaux de A et de B (même nom = remplacement).
2. YAML valide ; fxcheck sur toutes les formules ; to_fr sur les formules nouvelles ou modifiées et sur App.Formulas ; bloc |-.
3. Noms de contrôles uniques dans toute l'appli ; noms de B libres et préfixés (Pla, Atl, Fil ; pla_, atl_, fil_) ; fonctions connues.
4. IfError : branches de même type. Navigation : aucun écran inexistant ; ouverture d'un projet = Navigate(Scr_Projets, …, {locProjet,
   locOnglet, locRetour}) du contrat.
5. Contrat : B lit seulement les champs de colProj et de gProj du contrat et les fonctions Proj… du contrat ; B n'écrit rien (aucun
   Patch, Collect, Remove… sur une source ; Patch seulement d'un enregistrement en mémoire) ; aucun écran existant retouché.
6. Aucun montant ni compte écrit en dur (totaux de référence cherchés dans le code et dans les textes des formules) ; le planning ne
   montre aucun montant (ni champ de montant, ni ProjMontant, ni « € ») ; le mot « Lot » n'apparaît dans aucun texte de B.
7. Accessibilité : AccessibleLabel et TabIndex sur tout ce qui se clique, focus visible, un titre de niveau 1 par écran.
8. Simulation (interpréteur pfx de T20 B, étendu ici aux dates, à Ungroup, aux agrégats et aux fonctions à effets) sur les données
   réelles de rounds/T17/data : comptes du planning, de l'atlas et de la file retrouvés (totaux de référence), filtres, clics, états.
9. Les textes tiennent dans leur cadre (estimation LargeurTexte) sur les états rendus.
Données de simulation (lecture seule, aucune ne vient de A ni n'est écrite par B) :
  - rounds/T17/data/projets_actifs.json (119 projets en cours : n°, site, intitulé, phase, N° FM, 4 montants) ;
  - rounds/T17/data/dates_projets.json (Début et Fin des 37 projets datés), suivi_au.json (« Suivi budgétaire au » des 70 suivis) ;
  - rounds/T18/CONSIGNE.md (relevé de 20 h 55) : 53 projets Clôturé, dont un seul daté (000011, CHJ, du 31/12/2024 au 01/03/2025).
    Les 52 autres clôturés ne sont connus que par leur nombre : ils entrent ici SANS site, sans intitulé et sans date (n° « CLO-k »).
  - « MIHA - Paramètres » : rounds/T20/B/donnees_b.py ; journal, exports : listes vides (aucune ligne réelle connue).
Usage : python3 -B rounds/T21/B/essai_b.py            (doit finir par « Résultat : OK »)
        python3 -B rounds/T21/B/essai_b.py --rendu    (en plus : maquettes PNG v3_*.png dans rounds/T21/B/)"""
import calendar
import contextlib
import html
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
NORAH = '/home/claude/norah'
V9 = f'{NORAH}/v9'
sys.path.insert(0, ICI)
sys.path.insert(1, f'{NORAH}/tools')
W, H = 1366, 768
AUJ = datetime(2026, 12, 9)
MAINTENANT = datetime(2026, 12, 9, 23, 30)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


pfx = _charge('pfx_t20b', f'{NORAH}/rounds/T20/B/pfx.py')     # interpréteur de T20 B (lecture seule), étendu ci-dessous
DATA = f'{NORAH}/rounds/T17/data'
PHASES = ('Faisabilité', 'Programmation', 'Projet', 'Exécution')


# ====================================================================== listes simulées (voir l'en-tête)
def _d(v):
    return None if not v else datetime.strptime(v, '%Y-%m-%d')


def liste_projets():
    """Lignes de « Liste des projets » (noms affichés de Power Apps), nature Projet : 119 en cours + 53 clôturés."""
    projets = json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8'))
    dates = json.load(open(f'{DATA}/dates_projets.json', encoding='utf-8'))
    suivi = json.load(open(f'{DATA}/suivi_au.json', encoding='utf-8'))
    out = []
    for i, p in enumerate(projets, 1):
        d = dates.get(p['id'], {})
        out.append({'ID': float(i), 'Title': p['id'], 'NumFM': p['fm'] or None, 'Description': p['title'], 'Statut': {'Value': p['phase']},
                    'Site': {'Value': p['site']}, 'Budget TVAC': p['budget'], 'Estimation revue TVAC': p['revised'],
                    'Engagé réel TVAC': p['engaged'], 'Facturé TVAC': p['invoiced'], 'Début': _d(d.get('debut')), 'Fin': _d(d.get('fin')),
                    'Suivi budgétaire au': _d(suivi.get(p['id'])), 'Source du suivi': None, 'Nature de ligne': {'Value': 'Projet'},
                    'Modifié': datetime(2026, 12, 8, 14, 0)})
    # T22 (décision 2 de l'arbitre, ARBITRE_2.md) : centimes réels relevés par lecture REST de la liste (10/12, 04 h 28), perdus dans
    # rounds/T17/data : 000121 (facturé dépasse engagé de 0,01 €, au point C) et 000249 ; point C de référence = 3
    reel = {'000121': (6740.30, 6740.31), '000249': (68456.17, 75207.97)}
    for r in out:
        if r['Title'] in reel:
            r['Engagé réel TVAC'], r['Facturé TVAC'] = reel[r['Title']]
    n = len(out)
    out.append({'ID': float(n + 1), 'Title': '000011', 'NumFM': None, 'Description': 'A +3 : HDJ MED/CHIRURGICAL', 'Statut': {'Value': 'Clôturé'},
                'Site': {'Value': 'CHJ'}, 'Budget TVAC': None, 'Estimation revue TVAC': None, 'Engagé réel TVAC': None, 'Facturé TVAC': None,
                'Début': datetime(2024, 12, 31), 'Fin': datetime(2025, 3, 1), 'Suivi budgétaire au': None, 'Source du suivi': None,
                'Nature de ligne': {'Value': 'Projet'}, 'Modifié': datetime(2026, 12, 8, 14, 0)})
    for k in range(1, 53):
        out.append({'ID': float(n + 1 + k), 'Title': f'CLO-{k:02d}', 'NumFM': None, 'Description': None, 'Statut': {'Value': 'Clôturé'},
                    'Site': {'Value': None}, 'Budget TVAC': None, 'Estimation revue TVAC': None, 'Engagé réel TVAC': None, 'Facturé TVAC': None,
                    'Début': None, 'Fin': None, 'Suivi budgétaire au': None, 'Source du suivi': None, 'Nature de ligne': {'Value': 'Projet'},
                    'Modifié': datetime(2026, 12, 8, 14, 0)})
    return out


def liste_parametres(**chg):
    """« MIHA - Paramètres » (rounds/T20/B/donnees_b.py) ; chg : {clé : nouvelle valeur} pour les états d'essai."""
    out = _charge('donnees_t20b', f'{NORAH}/rounds/T20/B/donnees_b.py').lignes()
    for r in out:
        if r['Title'] in chg:
            r['Valeur'] = chg[r['Title']]
    return out


def tuiles_attendues(lignes, site=None, mois_clo=None):
    """Cases du bandeau recalculées en Python, sans passer par les formules (échéance de T18 B, fusion au-delà de T+2 : D17)."""
    tidx = lambda d: d.year * 4 + (d.month - 1) // 3 + 1  # noqa: E731
    c = {}
    for r in lignes:
        if r['Statut']['Value'] not in PHASES or (site and r['Site']['Value'] != site):
            continue
        deb, fin = r['Début'], r['Fin']
        k = 999999 if deb is None else 99998 if fin is None else 1 if fin < AUJ else min(13, 10 + tidx(fin) - tidx(AUJ))
        c[k] = c.get(k, 0) + 1
    # T22 : mêmes cases pour tous les hôpitaux, 0 compris (fin dépassée, trimestre en cours, T+1, T+2, après, fin non renseignée)
    out = [(k, c.get(k, 0)) for k in (1, 10, 11, 12, 13, 99998)] + [(999999, c.get(999999, 0))]
    if mois_clo is not None:
        lim = _ajoute_mois(AUJ, -mois_clo)
        out.append((99999, sum(1 for r in lignes if r['Statut']['Value'] == 'Clôturé' and (not site or r['Site']['Value'] == site)
                               and r['Fin'] is not None and r['Fin'] >= lim)))
    return out


# ====================================================================== interpréteur étendu
def _cle_tri(v):
    if v is None:
        return (0, 0, '')
    if isinstance(v, datetime):
        return (1, v.timestamp(), '')
    if isinstance(v, bool):
        return (1, float(v), '')
    if isinstance(v, (int, float)):
        return (1, float(v), '')
    return (2, 0, pfx.texte(v))


pfx._cle_tri = _cle_tri          # tri des dates par leur valeur (pfx les triait comme du texte jj/mm/aaaa)


def _ajoute_mois(d, n):
    m0 = d.month - 1 + int(n)
    y, m = d.year + m0 // 12, m0 % 12 + 1
    return d.replace(year=y, month=m, day=min(d.day, calendar.monthrange(y, m)[1]))


def _date(v):
    if v is None:
        return None
    if not isinstance(v, datetime):
        raise pfx.Err(f'date attendue, lu {v!r}')
    return v


class RT(pfx.Runtime):
    """Runtime pfx + dates (Today, Date, DateAdd, DateDiff, Year, Month), Ungroup, Min/Max d'une table, Sequence(n, début), Sqrt,
    Text(n, "#,##0"), fonctions à effets (« Void = { … } »), Navigate avec contexte, Parent.TemplateWidth d'une galerie horizontale,
    galeries mises en cache entre deux actions (comme AllItems dans Power Apps)."""

    def __init__(s, *a, **k):
        super().__init__(*a, **k)
        s.effets = set()
        vides = set(re.findall(r'^([A-Za-z]\w*)\([^)]*\)\s*:\s*Void\s*=', a[0], re.M))
        for nom, (params, corps) in list(s.udf.items()):
            c = corps.strip()
            if nom in vides and c.startswith('{') and c.endswith('}'):
                s.udf[nom] = (params, c[1:-1].strip().rstrip(';'))
                s.effets.add(nom)
        s.cache = {}
        s.contextes = []
        s.focus = None

    def touche(s):
        s.cache = {}

    def items(s, gal, item=None):
        if item is not None:
            return super().items(gal, item)
        if gal.nom not in s.cache:
            s.cache[gal.nom] = super().items(gal, item)
        return s.cache[gal.nom]

    def membre(s, o, m):
        if isinstance(o, pfx.Proxy) and o.ctl is not None and o.ctl.galerie and o.ctl.variant == 'Horizontal':
            if m == 'TemplateWidth':
                return s.prop(o.ctl, 'TemplateSize', o.item)
            if m == 'TemplateHeight':
                return s.prop(o.ctl, 'Height', o.item)
        return super().membre(o, m)

    def appel(s, f, args, cx):
        if f in s.effets:
            params, corps = s.udf[f]
            vals = [s.eval(a, cx) for a in args]
            s.touche()
            return s.eval(pfx.analyse(corps), pfx.Ctx(s, None, None, [dict(zip(params, vals))], True))
        if f in ('Min', 'Max') and len(args) == 2:
            t = s.eval(args[0][1], cx) if args[0][0] == 'as' else s.eval(args[0], cx)
            if isinstance(t, list):
                nom = args[0][2] if args[0][0] == 'as' else None
                vals = [s.eval(args[1], c2) for r, c2 in s._par_ligne(t, nom, cx)]
                vals = [v for v in vals if v is not None and v != '']
                if not vals:
                    return None
                return (min if f == 'Min' else max)(vals, key=_cle_tri)
        if f in ('Set', 'UpdateContext', 'ClearCollect', 'Collect', 'Clear', 'Patch', 'UpdateIf', 'RemoveIf'):
            r = super().appel(f, args, cx)
            if cx.comport:
                s.touche()
            return r
        if f == 'SetFocus':
            if not cx.comport:
                raise pfx.Err('SetFocus hors comportement')
            s.focus = args[0][1] if args[0][0] == 'id' else str(args[0])
            return True
        if f == 'Ungroup' and len(args) == 2 and args[1][0] == 'id':
            # Power Fx actuel : la colonne d'Ungroup est un identificateur (une chaîne est refusée par Studio)
            # comme Studio (T22, capture C12) : un groupe dont la table est vide rend une ligne vide (tous les champs vides) ; le
            # planning de Jolimont en tirait un groupe « Fin en T2 2024 · 1 projet » sans ligne
            t = pfx.table_de(s.eval(args[0], cx))
            out, vides = [], 0
            for g in t:
                sous = pfx.table_de(g[args[1][1]])
                out.extend(dict(r) for r in sous)
                vides += not sous
            cles = sorted({k for r in out for k in r})
            out.extend({k: None for k in cles} for _ in range(vides if cles else 0))
            return out
        if f == 'Ungroup' and len(args) == 2 and args[1][0] == 'str':
            raise pfx.Err('Ungroup : la colonne doit être un identificateur, pas une chaîne (refusé par Studio)')
        if f == 'Navigate':
            if not cx.comport:
                raise pfx.Err('Navigate hors comportement')
            v = [s.eval(a, cx) for a in args]
            s.nav.append(str(v[0]))
            s.contextes.append((str(v[0]), v[2] if len(v) > 2 else None))
            return True
        return super().appel(f, args, cx)

    def fn_simple(s, f, v):
        if f == 'Today':
            return datetime(s.maintenant.year, s.maintenant.month, s.maintenant.day)
        if f == 'Date':
            y, m, d = (int(pfx.nombre(x)) for x in v)
            base = _ajoute_mois(datetime(y, 1, 1), m - 1)
            return base + timedelta(days=d - 1)
        if f in ('Year', 'Month', 'Day'):
            d = _date(v[0])
            if d is None:
                return None
            return float({'Year': d.year, 'Month': d.month, 'Day': d.day}[f])
        if f == 'DateAdd':
            d, n = _date(v[0]), int(pfx.nombre(v[1]))
            u = str(v[2]) if len(v) > 2 else 'TimeUnit.Days'
            if d is None:
                return None
            if u.endswith('Months'):
                return _ajoute_mois(d, n)
            if u.endswith('Days'):
                return d + timedelta(days=n)
            raise pfx.Err(f'DateAdd : unité {u}')
        if f == 'DateDiff':
            a, b = _date(v[0]), _date(v[1])
            u = str(v[2]) if len(v) > 2 else 'TimeUnit.Days'
            if a is None or b is None:
                return None
            if not u.endswith('Days'):
                raise pfx.Err(f'DateDiff : unité {u}')
            return float((b.date() - a.date()).days)
        if f == 'Sequence':
            n = int(pfx.nombre(v[0]))
            d = pfx.nombre(v[1]) if len(v) > 1 else 1.0
            return [{'Value': float(d + i)} for i in range(n)]
        if f == 'Sqrt':
            return math.sqrt(pfx.nombre(v[0]))
        if f == 'DataSourceInfo' and isinstance(v[0], pfx.Liste) and str(v[1]) == 'DataSourceInfo.CreatePermission':
            return s.droit                               # droit d'ajouter au journal (gProjDroit de A) : même droit simulé
        if f == 'Text' and len(v) > 1 and isinstance(v[0], datetime) and 'yy' in pfx.texte(v[1]) and 'yyyy' not in pfx.texte(v[1]):
            return pfx.fmt_date(v[0], pfx.texte(v[1]).replace('yy', 'yyyy')).replace(str(v[0].year), str(v[0].year)[2:])
        if f in ('Min', 'Max') and any(isinstance(x, datetime) for x in v):
            xs = [x for x in v if x is not None]
            return (min if f == 'Min' else max)(xs, key=_cle_tri) if xs else None
        if f == 'Text' and len(v) > 1 and v[0] is not None and not isinstance(v[0], datetime) and '#,##0' in pfx.texte(v[1]):
            fmt = pfx.texte(v[1])                        # « #,##0 » ou « #,##0.00 » (en-US) : décimales gardées (T22, centimes)
            dec = len(fmt.split('.', 1)[1]) if '.' in fmt else 0
            return f'{pfx.nombre(v[0]):,.{dec}f}'
        return super().fn_simple(f, v)

    def binaire(s, op, a, b):
        if op in ('<', '>', '<=', '>=') and (isinstance(a, datetime) or isinstance(b, datetime)):
            if not (isinstance(a, datetime) and isinstance(b, datetime)):
                raise pfx.Err(f'comparaison d\'une date avec {a!r} / {b!r}')
        return super().binaire(op, a, b)


# ====================================================================== génération
def base():
    """v9 régénéré en mémoire par tools/miha_t20.py, sans T21, dans un processus à part (M.ecrans() n'est appelable qu'une fois
    par processus : le voile de chargement de T13 C s'ajouterait deux fois)."""
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t20 as G
    en = G.formules()
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
    ecr = dict(G.ecrans())
    print(json.dumps({'en': en == lit(f'{V9}/App.Formulas.en.pfx'), 'fr': G.T.to_fr(en) == lit(f'{V9}/App.Formulas.fr.pfx'),
                      'ecrans': {n: y == lit(f'{V9}/screens/{n}.yaml') for n, y in ecr.items()},
                      'v9': sorted(f[:-5] for f in os.listdir(f'{V9}/screens'))}))


def v9():
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
    return lit(f'{V9}/App.Formulas.en.pfx'), {f[:-5]: lit(f'{V9}/screens/{f}') for f in os.listdir(f'{V9}/screens')}


def couche_a():
    """La vraie couche A, celle que t21_b.py importe aussi (barre de vues) : un seul module chargé."""
    import t21_b as B
    A = B.couche_a()
    d = datetime.fromtimestamp(os.path.getmtime(B.A_CHEMIN)).strftime('%d/%m %H:%M')
    return A, f'A réel ({B.A_CHEMIN.replace(NORAH + "/", "")}, modifié le {d})'


def genere(G, A, B):
    """Comme miha_t20.ecrans() / formules(), avec A puis B appliqués avant bloc |-."""
    M16 = G.M16
    en = B.formules(A.formules(G.formules()))
    ecr = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for nom, y in G.M.ecrans():
            y20 = G.T20.ecran(nom, M16.resume_unique(nom, M16.T16.ecran(nom, G.F.ecran(nom, G.C.ecran(nom, G.types_iferror(nom, G.O.ecran(nom, y)))))))
            ecr[nom] = G.bloc(B.ecran(nom, A.ecran(nom, y20)))
        for nom, y in M16.T16.nouveaux() + G.T20.nouveaux() + A.nouveaux() + B.nouveaux():
            ecr[nom] = G.bloc(y)
    return en, ecr


# ====================================================================== lecture des formules (repris de T20 B)
def args_haut(src, debut):
    prof, i, cur, out, n = 0, debut, [], [], len(src)
    while i < n:
        c = src[i]
        if c == '"':
            j = i + 1
            while j < n and not (src[j] == '"' and (j + 1 >= n or src[j + 1] != '"')):
                j += 2 if src[j] == '"' else 1
            cur.append(src[i:j + 1])
            i = j + 1
            continue
        if c == "'":
            j = src.find("'", i + 1)
            cur.append(src[i:j + 1])
            i = j + 1
            continue
        if c in '([{':
            prof += 1
            if prof == 1:
                i += 1
                continue
        elif c in ')]}':
            prof -= 1
            if prof == 0:
                out.append(''.join(cur))
                return out
        elif c == ',' and prof == 1:
            out.append(''.join(cur))
            cur = []
            i += 1
            continue
        cur.append(c)
        i += 1
    return out


def chaine(branche):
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
    return [p.strip() for p in parts + [cur] if p.strip()]


def type_fin(branche):
    s = chaine(branche)[-1]
    if re.match(r"^DataSourceInfo\('[^']+', DataSourceInfo\.EditPermission\)$", s):
        return 'booléen'
    if re.match(r'^(Set|Navigate|Select|Reset|UpdateContext|Launch|true|false)\b', s):
        return 'booléen'
    if re.match(r'^(Clear|ClearCollect|Collect|RemoveIf|UpdateIf|Patch)\(', s):
        return 'table'
    if re.match(r'^(With|If)\(', s):
        nom = s[:s.index('(')]
        a = args_haut(s, len(nom))
        if nom == 'With':
            return type_fin(a[1])
        ty = {type_fin(x) for i, x in enumerate(a) if (i % 2 == 1 or i == len(a) - 1) and x.strip()}
        return ty.pop() if len(ty) == 1 else 'mélangé:' + ','.join(sorted(ty))
    if re.match(r'^Value\(', s):
        return 'nombre'
    if re.match(r'^Blank\(\)$', s):
        return 'vide'
    return 'autre:' + s[:30]


def ctl_props(y):
    out, props, pile, cur = [], {}, [], None
    lignes = y.split('\n')
    i = 0
    while i < len(lignes):
        ln = lignes[i]
        ind = len(ln) - len(ln.lstrip())
        m = re.match(r'^(\s+)- ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            while pile and pile[-1][0] >= ind:
                pile.pop()
            cur = m.group(2)
            typ = lignes[i + 1].strip().split(':', 1)[1].strip() if 'Control:' in lignes[i + 1] else ''
            gal = next((n for _, n, t in reversed(pile) if t.startswith('Gallery')), None)
            out.append((cur, typ, gal))
            pile.append((ind, cur, typ))
            i += 1
            continue
        m = re.match(r'^  ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            cur = m.group(1)
            i += 1
            continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*=(.*)$', ln)
        if m:
            props[(cur, m.group(2))] = m.group(3)
            i += 1
            continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*\|-?$', ln)
        if m:
            j, buf = i + 1, []
            while j < len(lignes) and lignes[j].strip() and len(lignes[j]) - len(lignes[j].lstrip()) > ind:
                buf.append(lignes[j].strip())
                j += 1
            props[(cur, m.group(2))] = ' '.join(buf)[1:]
            i = j
            continue
        i += 1
    return out, props


def chaines(fx):
    """Littéraux texte d'une formule."""
    return [m.group(1).replace('""', '"') for m in re.finditer(r'"((?:[^"]|"")*)"', fx)]


def largeur(t, taille, gras=False):
    """Copie de LargeurTexte (App.Formulas)."""
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


FONCTIONS_FX = set('''If Switch With IfError IsError IsBlank IsEmpty Coalesce CountRows CountIf Sum Min Max Round RoundDown RoundUp Mod Abs
Value Text Len Left Right Mid Find Substitute Trim Upper Lower StartsWith EndsWith Split Concat Concatenate Char UniChar EncodeUrl Table ForAll
Filter LookUp Sort SortByColumns Distinct First Last FirstN LastN Index Sequence AddColumns IsMatch Match RGBA ColorValue Now Today
DateDiff User DataSourceInfo Launch Navigate Set UpdateContext Select Reset ClearCollect Collect Clear UpdateIf RemoveIf Patch Back
Print Notify Blank Not And Or Int Ungroup Date DateAdd Year Month Day Sqrt Param SetFocus'''.split())


# ====================================================================== rendu HTML -> PNG (repris de T20 B, rendu_b.py)
POIDS = {'FontWeight.Semibold': 600, 'FontWeight.Bold': 700, 'FontWeight.Normal': 400, 'FontWeight.Lighter': 300}


class Rendu:
    def __init__(s, rt, defile=None):
        s.rt = rt
        s.debords = []
        s.defile = defile or {}                     # galerie : premières lignes sautées au rendu (défilement), AllItems intact

    def p(s, c, prop, item, defaut=None):
        if prop not in c.props:
            return defaut
        return s.rt.prop(c, prop, item)

    def n(s, c, prop, item, defaut=0):
        v = s.p(c, prop, item, None)
        return defaut if v is None else float(v)

    def ctl(s, c, item, out):
        if c.type.startswith('Timer@'):
            return
        if 'Visible' in c.props and not pfx.vrai(s.p(c, 'Visible', item)):
            return
        x, y, w, h = (s.n(c, k, item) for k in ('X', 'Y', 'Width', 'Height'))
        base = f'position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{max(w, 0):.1f}px;height:{max(h, 0):.1f}px;box-sizing:border-box;'
        bt = s.n(c, 'BorderThickness', item, 0)
        bord = (f'border:{bt}px {"dashed" if "Dashed" in str(s.p(c, "BorderStyle", item, "")) else "solid"} {s.p(c, "BorderColor", item) or "transparent"};'
                if bt else '')
        fond = f'background:{s.p(c, "Fill", item) or "transparent"};' if 'Fill' in c.props else ''
        t = c.type
        if t.startswith('Rectangle@') or t.startswith('Circle@'):
            out.append(f'<div style="{base}{fond}{bord}"></div>')
        elif t.startswith('Label@'):
            out.append(s.label(c, item, base, fond, bord, w, h))
        elif t.startswith('Image@'):
            src = pfx.texte(s.p(c, 'Image', item, ''))
            pad = ''.join(f'padding-{k.lower()}:{s.n(c, "Padding" + k, item)}px;' for k in ('Top', 'Bottom', 'Left', 'Right'))
            fit = 'fill' if 'Fill' in str(s.p(c, 'ImagePosition', item, '')) else 'contain'
            if src:
                out.append(f'<div style="{base}{fond}{bord}{pad}"><img src="{html.escape(src, quote=True)}" '
                           f'style="width:100%;height:100%;object-fit:{fit};display:block"></div>')
        elif t.startswith('Classic/TextInput@'):
            txt = pfx.texte(s.rt.prop(c, 'Text', item))
            indice = not txt
            if indice:
                txt = pfx.texte(s.p(c, 'HintText', item, ''))
            taille = s.n(c, 'Size', item, 11) * 4 / 3
            pl = s.n(c, 'PaddingLeft', item, 5)
            out.append(f'<div style="{base}{fond}{bord}display:flex;align-items:center;padding:0 5px 0 {pl}px;font-size:{taille:.2f}px;'
                       f'color:{s.p(c, "Color", item)};{"opacity:.6;" if indice else ""}"><span style="white-space:nowrap;overflow:hidden">'
                       f'{html.escape(txt)}</span></div>')
        elif c.galerie:
            out.append(f'<div style="{base}{fond}{bord}overflow:hidden">')
            pas = s.n(c, 'TemplateSize', item, 40) + s.n(c, 'TemplatePadding', item, 0)
            horiz = c.variant == 'Horizontal'
            for i, it in enumerate(s.rt.items(c, item)[s.defile.get(c.nom, 0) if item is None else 0:]):
                dx, dy = (i * pas, 0) if horiz else (0, i * pas)
                if dy > h + pas:
                    break
                out.append(f'<div style="position:absolute;left:{dx}px;top:{dy}px;width:{pas if horiz else w}px;height:{h if horiz else pas}px">')
                for e in c.enfants:
                    s.ctl(e, it, out)
                out.append('</div>')
            out.append('</div>')
        else:
            raise ValueError(f'type non rendu : {t} ({c.nom})')

    def label(s, c, item, base, fond, bord, w, h):
        txt = pfx.texte(s.p(c, 'Text', item, ''))
        size = s.n(c, 'Size', item, 13)
        taille = size * 4 / 3
        wrap = pfx.vrai(s.p(c, 'Wrap', item, True))
        pad = {k: s.n(c, 'Padding' + k, item, 5) for k in ('Top', 'Bottom', 'Left', 'Right')}
        poids = POIDS.get(str(s.p(c, 'FontWeight', item, 'FontWeight.Normal')), 400)
        dispo = w - pad['Left'] - pad['Right']
        txt_net = txt.replace(' ', ' ')
        if txt_net and not wrap and largeur(txt_net, size, poids >= 600) > dispo + 1:
            s.debords.append((c.nom, txt_net[:70], f'{largeur(txt_net, size, poids >= 600)} > {dispo:.0f} px'))
        if txt_net and wrap:
            n, cur = 1, ''
            for mot in txt_net.split(' '):
                e = (cur + ' ' + mot).strip()
                if cur and largeur(e, size, poids >= 600) > dispo:
                    n, cur = n + 1, mot
                else:
                    cur = e
            if n * taille * 1.22 > h - pad['Top'] - pad['Bottom'] + 3 and n > 1:
                s.debords.append((c.nom, txt_net[:70], f'{n} lignes dans {h - pad["Top"] - pad["Bottom"]:.0f} px'))
        va = {'VerticalAlign.Top': 'flex-start', 'VerticalAlign.Bottom': 'flex-end'}.get(str(s.p(c, 'VerticalAlign', item, '')), 'center')
        al = {'Align.Right': 'right', 'Align.Center': 'center'}.get(str(s.p(c, 'Align', item, '')), 'left')
        deco = 'underline' if pfx.vrai(s.p(c, 'Underline', item, False)) else 'none'
        it = 'font-style:italic;' if pfx.vrai(s.p(c, 'Italic', item, False)) else ''
        blanc = 'normal' if wrap else 'pre'
        return (f'<div style="{base}{fond}{bord}display:flex;align-items:{va};padding:{pad["Top"]}px {pad["Right"]}px {pad["Bottom"]}px {pad["Left"]}px;'
                f'overflow:hidden;color:{s.p(c, "Color", item) or "#000"};font-size:{taille:.2f}px;font-weight:{poids};{it}'
                f'text-decoration:{deco};line-height:1.22">'
                f'<span style="display:block;width:100%;text-align:{al};white-space:{blanc};overflow:hidden;text-overflow:ellipsis">'
                f'{html.escape(txt)}</span></div>')

    def page(s, ecran):
        e = s.rt.ecrans[ecran]
        out = []
        for c in e.enfants:
            s.ctl(c, None, out)
        fond = s.rt.prop(e, 'Fill') if 'Fill' in e.props else '#000'
        return ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;width:1366px;height:768px;position:relative;'
                f'overflow:hidden;background:{fond};font-family:Inter,"Segoe UI",sans-serif}}</style></head><body>' + ''.join(out) + '</body></html>')


# ====================================================================== états simulés
class Etat:
    def __init__(s, en, ecr, A, sombre=True, droit=True, panne=None, params=None, projets=None, panne_param=None):
        s.liste = pfx.Liste('Liste des projets', liste_projets() if projets is None else projets)
        s.liste.panne_lecture = panne
        s.param = pfx.Liste('MIHA - Paramètres', liste_parametres(**(params or {})))
        s.param.panne_lecture = panne_param
        vides = [pfx.Liste(n, []) for n in ('Journal des modifications des projets', 'Exports MIHA', 'Journal des exports')]
        noms = ['Scr_ProjPlanning', 'Scr_ProjAtlas', 'Scr_ProjFile']
        s.rt = RT(en, [ecr[n] for n in noms], [s.liste, s.param] + vides, maintenant=MAINTENANT, droit=droit)
        rt = s.rt
        rt.glob.update({'gSombre': sombre, 'gPal': rt.nommee('PalSombre' if sombre else 'PalClair'), 'gAnim': True, 'gRail': False, 'gMsg': '',
                        'gCharge': '', 'gNav': rt.formule('NavVide()'), 'gDlgMetier': None, 'gRech': None})
        rt.cols['colRech'] = []

    def ouvre(s, ecran, contexte=None):
        """OnVisible de l'écran ; contexte : variables passées par Navigate(…, {…})."""
        e = s.rt.ecrans[ecran]
        s.rt.loc = dict(contexte or {})
        s.rt.eval(pfx.analyse(e.props['OnVisible'][1:]), pfx.Ctx(s.rt, comport=True))
        s.rt.touche()
        return s

    def clic(s, nom, item=None):
        s.rt.execute(s.rt.ctls[nom], 'OnSelect', item)
        s.rt.touche()

    def items(s, gal):
        return s.rt.items(s.rt.ctls[gal])

    def ligne(s, gal, **cond):
        for it in s.items(gal):
            if all(pfx.egal(it.get(k), v) for k, v in cond.items()):
                return it
        raise KeyError((gal, cond))

    def txt(s, nom, item=None):
        return pfx.texte(s.rt.prop(s.rt.ctls[nom], 'Text', item)).replace(' ', ' ')

    def vis(s, nom, item=None):
        c = s.rt.ctls[nom]
        return 'Visible' not in c.props or pfx.vrai(s.rt.prop(c, 'Visible', item))

    def textes(s, ecran):
        """Tous les textes visibles de l'écran (galeries comprises)."""
        out = []

        def parc(c, item):
            if 'Visible' in c.props and not pfx.vrai(s.rt.prop(c, 'Visible', item)):
                return
            if c.galerie:
                for it in s.rt.items(c, item):
                    for e in c.enfants:
                        parc(e, it)
                return
            for p in ('Text', 'Tooltip', 'AccessibleLabel'):
                if p in c.props:
                    out.append(pfx.texte(s.rt.prop(c, p, item)))
            for e in c.enfants:
                parc(e, item)
        for c in s.rt.ecrans[ecran].enfants:
            parc(c, None)
        return [t.replace(' ', ' ') for t in out]


# ====================================================================== essai
def main():
    rendu = '--rendu' in sys.argv
    err = []
    doit = lambda c, m: c or err.append(m)  # noqa: E731
    from fxcheck import check
    from fx_fr import to_fr

    # 0. base
    import subprocess
    r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--base'], capture_output=True, text=True)
    doit(r.returncode == 0, f'base : {r.stderr[-400:]}')
    b0 = json.loads(r.stdout.strip().split('\n')[-1]) if r.returncode == 0 else {'en': False, 'fr': False, 'ecrans': {}, 'v9': []}
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t20 as G
    en0, ecr0 = v9()
    doit(b0['en'] and b0['fr'], 'base : App.Formulas régénérées différentes de v9')
    doit(len(b0['ecrans']) == 16 and all(b0['ecrans'].values()) and sorted(b0['ecrans']) == b0['v9'], f'base : écrans différents de v9 {b0["ecrans"]}')
    print('0. sans T21 : régénération identique à v9 :', sum(b0['ecrans'].values()), '/ 16 écrans, App.Formulas en', b0['en'], 'fr', b0['fr'])

    # 1. module
    A, quelle_a = couche_a()
    import t21_b as B
    en, ecr = genere(G, A, B)
    nouveaux_a = [n for n, _ in A.nouveaux()]
    attendus = sorted(set(ecr0) | set(B.ECRANS) | set(nouveaux_a))
    doit(sorted(ecr) == attendus, f'écrans : {sorted(ecr)}')
    print('1. couche :', quelle_a, '; écrans :', len(ecr), '(+', ', '.join(B.ECRANS), ')')

    # 2. YAML, fxcheck, to_fr, bloc
    import yaml
    cp = {}
    for nom, y in ecr.items():
        try:
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            err.append(f'{nom} : YAML invalide {e}')
        for ln in y.split('\n'):
            m = re.match(r'^\s+([A-Za-z]+): (=.*)$', ln)
            if m and (': ' in m.group(2) or ' #' in m.group(2)):
                err.append(f'{nom} : formule sur une ligne avec « : » {ln.strip()[:60]}')
        cp[nom] = ctl_props(y)
    nouv = {}
    for nom, (c1, p1) in cp.items():
        p0 = ctl_props(ecr0[nom])[1] if nom in ecr0 and nom not in nouveaux_a else {}
        for k, fx in p1.items():
            if check(fx) != 'ok':
                err.append(f'{nom}.{k} : fxcheck {check(fx)}')
            if p0.get(k) != fx:
                nouv[(nom,) + k] = fx
                try:
                    to_fr(fx)
                except Exception as e:  # noqa: BLE001
                    err.append(f'{nom}.{k} : to_fr {e}')
    section_b = en[en.index('\n//=========== T21 B'):]
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en) if b.strip() and not b.startswith('//')]
    mauvais = [b[:50] for b in blocs if check('\n'.join(l for l in b.split('\n') if not l.lstrip().startswith('//')).rstrip().rstrip(';')) != 'ok']
    doit(not mauvais, f'App.Formulas déséquilibré : {mauvais[:3]}')
    fr = to_fr(en)
    doit('PlaSvgLigne(debut: Date; fin: Date; D0: Date' in fr and 'AtlRayon(n: Number): Number = Round(9 + 2,2 * Sqrt(n); 0);;' in fr,
         'App.Formulas fr : conversion de la section B')
    print('2. YAML, fxcheck, to_fr, bloc |- :', len(ecr), 'écrans ;', len(nouv), 'formules nouvelles ou modifiées ; App.Formulas',
          len(en), 'car. (section B :', len(section_b), ')')

    # 3. noms
    tous = []
    for nom, (c1, p1) in cp.items():
        tous += [nom] + [n for n, _, _ in c1]
    doubles = sorted({n for n in tous if tous.count(n) > 1})
    doit(not doubles, f'noms de contrôles en double : {doubles[:6]}')
    for nom in B.ECRANS:
        p = {'Scr_ProjPlanning': 'pla', 'Scr_ProjAtlas': 'atl', 'Scr_ProjFile': 'fil'}[nom]
        hors = [n for n, _, _ in cp[nom][0] if not n.startswith(p + '_')]
        doit(not hors, f'{nom} : contrôles hors préfixe {p}_ : {hors[:4]}')
    for nom in ecr0:
        if nom not in nouveaux_a:
            doit(all(not n.startswith(PRE) for n, _, _ in cp[nom][0] for PRE in ('pla_', 'atl_', 'fil_')), f'{nom} : préfixe de B déjà pris')
    defs = re.findall(r'^([A-Za-z]\w*)\s*(?:\(|=|:=)', section_b, re.M)
    doit(all(d.startswith(('Pla', 'Atl', 'Fil')) for d in defs) and sorted(defs) == sorted(B.FX), f'section B : noms {sorted(set(defs) ^ set(B.FX))}')
    for n in B.FX:
        doit(len(re.findall(rf'^{n}\s*(?:\(|=|:=)', en, re.M)) == 1, f'{n} défini plusieurs fois')
    udf = set(re.findall(r'^([A-Za-z]\w*)\(', en, re.M))
    for (nom, c, p), fx in nouv.items():
        if nom not in B.ECRANS:
            continue
        try:
            fs = pfx.fonctions_appelees(fx)
        except SyntaxError as e:
            err.append(f'{nom}.{c}.{p} : lecture impossible {e}')
            continue
        doit(not (fs - FONCTIONS_FX - udf), f'{nom}.{c}.{p} : fonctions inconnues {fs - FONCTIONS_FX - udf}')
    ico_tab = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1))
    for nom in B.ECRANS:
        for k in re.findall(r'IcoSvg\("([a-z_0-9]+)"', ecr[nom]):
            doit(k in ico_tab, f'{nom} : IcoSvg("{k}") absente')
    print('3. noms uniques (', len(tous), ') ; préfixes pla_, atl_, fil_ ; App.Formulas : Pla, Atl, Fil seulement (', len(defs), ') ; fonctions connues')

    # 4. IfError, navigation
    n_ife = 0
    for (nom, c, p), fx in nouv.items():
        if nom not in B.ECRANS:
            continue
        for m in re.finditer(r'\bIfError\(', fx):
            a = args_haut(fx[m.start():], len('IfError'))
            ty = [type_fin(x) for x in a[:2]]
            n_ife += 1
            doit(len(ty) == 2 and ty[0] == ty[1] and not ty[0].startswith(('autre', 'mélangé')), f'{nom}.{c}.{p} : IfError {ty}')
    tout_b = '\n'.join(ecr[n] for n in B.ECRANS) + section_b
    cibles = set(re.findall(r'Navigate\((Scr_\w+)', '\n'.join(ecr.values()) + en))
    doit(cibles <= set(ecr), f'navigation vers un écran inexistant : {sorted(cibles - set(ecr))}')
    nav_proj = re.findall(r'Navigate\(Scr_Projets, ScreenTransition\.None, \{([^}]*)\}\)', tout_b)
    # ouverture par une ligne de B, ou par la recherche de l'en-tête (aller_projets de A : locProjet p.Num, locRetour = la vue de B)
    doit(nav_proj and all(re.fullmatch(r'locProjet: (ThisItem\.Num|""), locOnglet: .+, locRetour: "(planning|atlas|file|)"', x) or
                          re.fullmatch(r'locProjet: p\.Num, locRetour: "(planning|atlas|file)", locOnglet: "dates", locMsg: "", locMsgErr: false', x)
                          for x in nav_proj),
         f'ouverture d\'un projet hors contrat : {set(nav_proj)}')
    # retour au pilotage sans contexte : seulement la barre de vues de A (Scr_Projets.OnHidden de A vide locProjet et locRetour)
    sans_ctx = [(nom, c) for nom in B.ECRANS for (c, k), fx in cp[nom][1].items() if 'Navigate(Scr_Projets, ScreenTransition.None)' in fx]
    doit(all(re.search(r'_btnVue\d$', c) for _, c in sans_ctx), f'retour au pilotage sans contexte hors barre de A : {sans_ctx[:3]}')
    cache = re.search(r'OnHidden: (?:\|-\n\s+)?(=.*)', ecr['Scr_Projets'])
    doit(bool(cache) and 'locProjet: ""' in cache.group(1), 'A : Scr_Projets.OnHidden ne vide plus locProjet (la barre de vues rouvrirait un projet)')
    print('4. IfError :', n_ife, 'paire(s) de même type ; navigation vers', len(cibles), 'écrans existants ;', len(nav_proj),
          'Navigate(Scr_Projets, …, {locProjet, locOnglet, locRetour})')

    # 5. contrat
    lus = set(re.findall(r'\b(?:p|ThisRecord|r)\.(\w+)', tout_b))
    champs_proj = {'Num', 'FM', 'Intitule', 'Phase', 'Site', 'Bassin', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin', 'SuiviAu'}
    doit(champs_proj <= set(B.CHAMPS_PROJ), 'champs de colProj hors contrat')
    for c in re.findall(r'\bgProj\.(\w+)', tout_b):
        doit(c in B.CHAMPS_GPROJ, f'gProj.{c} hors contrat')
    proj_fx = set(re.findall(r'\b(Proj[A-Z]\w*)\(', tout_b))
    doit(proj_fx <= set(B.CONTRAT_FX), f'fonctions de A hors contrat : {proj_fx - set(B.CONTRAT_FX)}')
    globs = set(re.findall(r'\bgProj\w*', tout_b))
    doit(globs <= {'gProj', 'gProjLu', 'gProjEtat', 'gProjDroit', 'gProjParamErreur'}, f'variables gProj… hors contrat : {globs}')
    cols = set(re.findall(r'\b(col[A-Z]\w*)', tout_b))
    doit(cols <= {'colProj', 'colParam', 'colRech', 'colSites', 'colIdx', 'colIdxLus', 'colIdxServ', 'colFil', 'colProjRech'}, f'collections : {cols}')
    ecr_b = re.findall(r"\b(Collect|ClearCollect|Clear|Remove|RemoveIf|UpdateIf|Patch)\((\w+)", section_b)
    doit(ecr_b == [('ClearCollect', 'colFil')], f'section B : seule écriture permise ClearCollect(colFil, …) : {ecr_b}')
    ecrit = re.compile(r"\b(Collect|ClearCollect|Clear|Remove|RemoveIf|UpdateIf|SubmitForm|Defaults)\(")
    for nom in B.ECRANS:
        y = ecr[nom]
        en_tete = {'Clear(colRech)', 'ClearCollect(colRech', 'Collect(colIdx', 'ClearCollect(colIdxServ', 'Collect(colIdxLus', 'Clear(colProjRech)',
                   'ClearCollect(colProjRech'}            # recherche de l'en-tête (T12) et des projets (aller_projets de A, T22)
        for m in ecrit.finditer(y):
            ctx = y[m.start():m.start() + 24]
            doit(any(ctx.startswith(e) for e in en_tete), f'{nom} : écriture {ctx}')
        for m in re.finditer(r'\bPatch\(([^,]+),', y):
            doit(m.group(1) in ('gProj', 'gNav', 'r', 'First(Filter(v'), f'{nom} : Patch({m.group(1)}, …)')
        sets = set(re.findall(r'\bSet\((\w+)', y))
        doit(sets <= {'gProj', 'gMsg', 'gCharge', 'gRail', 'gSombre', 'gPal', 'gNav', 'gAnim', 'gFiltre', 'gRech'}, f'{nom} : Set {sets}')
        ctx_vars = set(re.findall(r'(\w+): ', ' '.join(re.findall(r'UpdateContext\(\{([^}]*)\}', y))))
        doit(ctx_vars <= set(B.VARS), f'{nom} : variables de contexte hors liste {ctx_vars - set(B.VARS)}')
        doit("'Liste des projets'" not in y.replace("DataSourceInfo('Liste des projets'", ''), f'{nom} : lecture directe de la Liste des projets')
    for nom in ecr0:                                    # B.ecran rend chaque écran existant tel quel (il vérifie seulement ses noms)
        doit(B.ecran(nom, ecr0[nom]) == ecr0[nom], f'{nom} : écran existant retouché par B')
    doit(en.startswith(A.formules(en0)), 'App.Formulas : B retouche ce qui précède sa section')
    print('5. contrat : colProj', len(champs_proj), 'champs lus, gProj', sorted(set(re.findall(r'\bgProj\.(\w+)', tout_b))), ', fonctions',
          sorted(proj_fx), '; aucune écriture ; écrans existants intacts')

    # 6. rien en dur, aucun montant au planning, pas de « Lot »
    src = open(f'{ICI}/t21_b.py', encoding='utf-8').read()
    ref_montants = ['38483768', '38 483 768', '19558928', '19 558 928', '18159750', '18 159 750', '5123562', '5 123 562', '5744718',
                    '5 744 718', '57,5', '57.5', '15,5', '15.5', '38,48', '19,56', '18,16', '5,12', '2925300', '2 925 300']
    for r in ref_montants:
        doit(r not in src and r not in tout_b.replace(B.CARTE['fond'], ''), f'montant de référence écrit en dur : {r}')
    comptes = {'119', '82', '62', '49', '46', '37', '32', '53', '57', '41', '45', '24', '58', '60', '70', '33', '25', '17', '13', '12', '10', '3', '2'}
    trouves = set()
    for (nom, c, p), fx in nouv.items():
        if nom in B.ECRANS:
            if re.search(r'_(txtAller|lblIndice|lblRes|btnRes|lblProjRes|btnProjRes|galProjRes|lblMsg|lblFil|btnFil|lblTheme|btnTheme|imgCharge|lblRail|btnRail)', c):
                continue                                         # en-tête, rail et statut communs (T12, T20)
            for t in chaines(fx):
                if '<' in t or "='" in t or 'yyyy' in t or t.startswith(('#', 'M')):
                    continue
                for n in re.findall(r'(?<![\w#.,])(\d+)(?![\w.,]\d)', t):
                    if n in comptes and not t.startswith('1 a une'):
                        trouves.add((c, t[:40]))
    for b in B.FIL:
        for n in re.findall(r'\d+', b[2]):
            if n != '0':                                         # « budget à 0 € » : seuil de la règle, pas un compte
                trouves.add(('FilOnglets', n))
    doit(not trouves, f'compte écrit en dur dans un texte : {sorted(trouves)[:5]}')
    pl = ecr['Scr_ProjPlanning']
    doit(not re.search(r'\b(Budget|Estim|Engage|Facture|ProjMontant)\b', pl) and '€' not in pl, 'planning : montant référencé')
    for nom in B.ECRANS:
        for t in chaines(ecr[nom]) + chaines(section_b):
            doit(not re.search(r'\bLot\b', t), f'{nom} : mot « Lot » à l\'écran ({t[:40]})')
    retard = [t for t in chaines(tout_b) if 'retard' in t]
    doit(all('ce n\'est pas forcément un retard' in t for t in retard), f'« retard » hors de la phrase d\'Anand : {retard}')
    print('6. aucun montant de référence ni compte en dur ; planning sans montant ; « Lot » absent ; « retard » seulement dans',
          '« date à vérifier, ce n\'est pas forcément un retard »')

    # 7. accessibilité
    for nom in B.ECRANS:
        c1, p1 = cp[nom]
        for n, t, g in c1:
            if (n, 'OnSelect') in p1 and p1[(n, 'OnSelect')] != 'false':
                if t.startswith(('Rectangle', 'Image')):
                    doit((n, 'AccessibleLabel') in p1, f'{nom}.{n} : AccessibleLabel')
                    doit(p1.get((n, 'FocusedBorderThickness')) in ('2', '3') or p1.get((n, 'TabIndex')) == '-1' or n.endswith('_imgCharge'),
                         f'{nom}.{n} : focus visible')
                doit(p1.get((n, 'TabIndex')) in ('0', '-1') or n.endswith(('_imgCharge', 'RailVoile')), f'{nom}.{n} : TabIndex')
                if t.startswith('Label') and not re.search(r'_(lblMsgFermer|lblResFermer|lblProjResFermer)$', n):
                    doit(p1.get((n, 'TabIndex')) == '-1', f'{nom}.{n} : étiquette cliquable hors voile')
        doit(sum(1 for k, v in p1.items() if k[1] == 'Role' and v == 'TextRole.Heading1') == 1, f'{nom} : un titre de niveau 1')
        doit(all(p1.get((n, 'AccessibleLabel')) for n, t, g in c1 if t.startswith('Gallery')), f'{nom} : galerie sans libellé')
    print('7. accessibilité : libellés, tabulation, focus visible, un titre de niveau 1 par écran, galeries nommées')

    # 8. simulation
    nsim = simulation(en, ecr, A, doit)
    print('8. simulation sur les données réelles :', nsim, 'vérifications')

    # 9. maquettes
    if rendu:
        faits, debords = maquettes(en, ecr, A)
        for f, d in debords:
            doit(not d, f'{f} : textes qui débordent {d[:3]}')
        print('9. maquettes :', len(faits), 'PNG ;', sum(len(d) for _, d in debords), 'débordement(s)')
    else:
        print('9. maquettes : non rendues (option --rendu)')

    if err:
        print('\nÉCARTS :')
        for e in err:
            print(' -', e)
        print('Résultat : ÉCHEC')
        sys.exit(1)
    print('Résultat : OK')


# ====================================================================== simulation
def simulation(en, ecr, A, doit):
    n = [0]

    def ok(c, m):
        n[0] += 1
        doit(c, m)

    def tuiles(E):
        return [(int(t['K']), None if t['N'] is None else int(t['N'])) for t in E.items('pla_galTuiles')]

    def lignes(E):
        return [r for r in E.items('pla_galLignes') if r['E'] == 1]

    def gproj(E, **kw):
        E.rt.glob['gProj'] = dict({'Site': '', 'Bassin': '', 'Phase': '', 'Regle': '', 'Vue': ''}, **kw)
        E.rt.touche()

    import urllib.parse
    d = lambda s: datetime.strptime(s, '%d/%m/%Y')  # noqa: E731
    nb = lambda x: pfx.texte(x).replace('\u00a0', ' ')  # noqa: E731     (E.txt rend les espaces insécables en espaces)
    LP = liste_projets()

    # --- planning, vue par défaut
    E = Etat(en, ecr, A).ouvre('Scr_ProjPlanning')
    rt = E.rt
    ok(rt.glob['gProjEtat'] == 'pret' and len(rt.cols['colProj']) == 172, f'chargement : {rt.glob.get("gProjEtat")} {len(rt.cols.get("colProj", []))}')
    ok(rt.glob.get('gProjParamErreur') in ('', None) and rt.glob.get('gProjDroit') is True, 'A : paramètres lus, droit simulé')
    # totaux de référence (rounds/T17/ARBITRAGE.md §4), recalculés sur colProj chargée par A : la couche A et les données concordent
    f = lambda x: rt.formule(x)  # noqa: E731
    comp = 'Filter(colProj, ProjEnCours(Phase) && !IsBlank(Budget) && Budget > 0 && !IsBlank({c}))'
    ref = (f(f'Sum({comp.format(c="Estim")}, Estim - Budget)'), f(f'CountRows({comp.format(c="Estim")})'),
           round(f(f'Sum({comp.format(c="Engage")}, Engage) / Sum({comp.format(c="Engage")}, Budget)') * 100, 1), f(f'CountRows({comp.format(c="Engage")})'),
           round(f(f'Sum({comp.format(c="Facture")}, Facture) / Sum({comp.format(c="Facture")}, Budget)') * 100, 1), f(f'CountRows({comp.format(c="Facture")})'),
           [f(f'CountRows(Filter(colProj, ProjEnCours(Phase) && ProjRegle("{l}", ThisRecord)))') for l in 'ABCD'])
    ok(ref == (5744718, 12, 57.5, 41, 15.5, 45, [3, 10, 3, 13]), f'totaux de référence (point C à 3 avec les centimes réels de 000121) : {ref}')
    att = tuiles_attendues(LP, mois_clo=12)
    ok(tuiles(E) == att, f'tuiles : {tuiles(E)} au lieu de {att}')
    ok(att == [(1, 3), (10, 7), (11, 12), (12, 8), (13, 2), (99998, 5), (999999, 82), (99999, 0)], f'tuiles recalculées : {att}')
    clo = E.ligne('pla_galTuiles', K=99999)
    ok((clo['S'], clo['D']) == (53, 1) and E.txt('pla_lblTuileS', clo) == '53 clôturés, 1 daté', f'clôturés : {E.txt("pla_lblTuileS", clo)}')
    ok(E.txt('pla_lblTuileS', E.ligne('pla_galTuiles', K=1)) == 'à vérifier' and
       E.txt('pla_lblTuileS', E.ligne('pla_galTuiles', K=999999)) == 'non dessinés', 'cases : « à vérifier », « non dessinés » (D17, D21)')
    ok(E.txt('pla_lblTuile', E.ligne('pla_galTuiles', K=13)) == 'Fin après le 30/06/27', f'case fusionnée : {E.txt("pla_lblTuile", E.ligne("pla_galTuiles", K=13))}')
    import t21_b as B
    sous_att = lambda t: nb(rt.formule(B.SUIVI.format(t=t)))  # noqa: E731     (phrase de fraîcheur de A, évaluée : B9)
    EN = 'Filter(colProj, ProjEnCours(Phase))'
    ok(E.txt('pla_lblSous') == sous_att(EN) and '08/12/2026' in E.txt('pla_lblSous'), f'sous-titre commun : {E.txt("pla_lblSous")}')
    ok(len(E.txt('pla_lblSous')) <= 110, f'sous-titre court (D24) : {len(E.txt("pla_lblSous"))} caractères')
    ok([E.txt(f'pla_lblFil{i}') for i in range(3)] == ['Projets', 'Planning', 'Total HELORA'], 'fil : Total HELORA (arbitrage 8)')
    ok(rt.glob['gProj']['Vue'] == 'planning' and 'Set(gProj, {' not in open(f'{ICI}/t21_b.py', encoding='utf-8').read(),
       'gProj créé par ProjetsCharger de A, B ne pose que la vue (B2)')
    li = E.items('pla_galLignes')
    ok(li[0]['E'] == 0 and li[0]['G'] == 1 and li[0]['N'] == 3 and li[1]['Num'] == '000210', 'planning : 000210 en tête, sous « Fin dépassée »')
    ok([r['Num'] for r in li if r['E'] == 1 and r['Dep']] == ['000210', '000231', '000103'], 'fins dépassées (ProjFinDepassee de A)')
    ok(len(lignes(E)) == 37 and sum(1 for r in li if r['E'] == 0) == 6, f'lignes : {len(lignes(E))} projets, groupes {sum(1 for r in li if r["E"] == 0)}')
    ok((li[0]['D0'], li[0]['D1']) == (d('01/07/2024'), d('31/12/2027')), f'horizon : {li[0]["D0"]} -> {li[0]["D1"]}')
    ok([r['Num'] for r in li if r['K'] == 99998 and r['E'] == 1] == ['000198', '000204', '000235', '000096', '000234'],
       f'début sans fin : {[r["Num"] for r in li if r["K"] == 99998 and r["E"] == 1]}')
    ok(E.txt('pla_lblGroupe', li[0]) == 'Fin du projet dépassée, projet toujours en cours' and
       E.txt('pla_lblGroupeN', li[0]) == '3 projets · date à vérifier, ce n\'est pas forcément un retard', 'en-tête fin dépassée')
    g13 = E.ligne('pla_galLignes', E=0, G=13)
    ok(E.txt('pla_lblGroupe', g13) == 'Fin après le 30/06/2027' and g13['N'] == 2, f'groupe fusionné : {E.txt("pla_lblGroupe", g13)} ({g13["N"]})')
    pied = E.txt('pla_lblPied')
    ok(pied.endswith('Jolimont 21, Lobbes 11, Nivelles 10, Tubize 7, Kennedy 8, Constantinople 9, Warquignies 14, Labo de Nimy 1, '
                     + nb(rt.formule('ProjSiteNom("HEL")')) + ' 1') and 'Groupe HELORA' not in pied, f'pied (ProjSites de A, arbitrage 5) : {pied}')
    r210 = li[1]
    s210 = urllib.parse.unquote(pfx.texte(rt.prop(rt.ctls['pla_imgLigne'], 'Image', r210)))
    ok(rt.glob['gPal']['HxDanger'] in s210 and s210.count('<rect') == 3, f'000210 : barre, trait Danger, butée Danger ({s210.count("<rect")})')
    ok(E.txt('pla_lblFin', r210) == '30/10/2026' and E.vis('pla_imgFin', r210), '000210 : date et icône')
    ok(nb(rt.prop(rt.ctls['pla_imgCran'], 'AccessibleLabel', r210)) == nb(rt.formule('ProjCransTexte("' + r210['Phase'] + '")')),
       'crans : ProjCransSvg et ProjCransTexte de A')
    tout = ' '.join(E.textes('Scr_ProjPlanning'))
    ok('€' not in tout and 'Lot' not in tout.split(), 'planning : aucun « € » ni « Lot » à l\'écran')
    ok('Groupe HELORA' not in tout and 'vide' not in tout.replace('vides', '').split(), 'planning : ni « Groupe HELORA » ni « vide »')
    ok(not E.vis('pla_rectRegle'), 'pas de puce de point d\'attention sans filtre')
    ok(E.vis('pla_btnVue3') and E.txt('pla_lblVue3') == 'File de travail', 'barre de vues de A : File de travail visible')
    # clic sur 000210
    E.clic('pla_btnLigne', r210)
    ok(rt.contextes[-1] == ('Scr_Projets', {'locProjet': '000210', 'locOnglet': 'dates', 'locRetour': 'planning'}), f'clic : {rt.contextes[-1:]}')
    # case « Fin en T1 2027 », puis retrait ; case fusionnée « Fin après le … »
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=11))
    li = E.items('pla_galLignes')
    ok(len(lignes(E)) == 12 and li[0]['D1'] == d('31/03/2027'), f'case T1 2027 : {len(lignes(E))} lignes, fin d\'axe {li[0]["D1"]}')
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=11))
    ok(len(lignes(E)) == 37, 'second clic : retour à 37')
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=13))
    ok(len(lignes(E)) == 2 and {r['K'] for r in lignes(E)} == {13, 14}, f'case « Fin après le » : {[(r["Num"], r["K"]) for r in lignes(E)]}')
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=13))
    # regroupement par hôpital : ordre de ProjSites
    E.clic('pla_btnGrpHop')
    hdr = [r['Site'] for r in E.items('pla_galLignes') if r['E'] == 0]
    ordre = [r['Code'] for r in sorted(rt.nommee('ProjSites'), key=lambda r: r['Ordre'])]
    ok(hdr == sorted(hdr, key=ordre.index) and len(lignes(E)) == 37, f'par hôpital : {hdr}')
    ok(not E.vis('pla_lblHopital', lignes(E)[0]), 'par hôpital : colonne Hôpital masquée')
    E.clic('pla_btnGrpEch')
    # vue « sans dates » : ordre hôpital, puis ProjOrdre de A
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=999999))
    sd = E.items('pla_galSans')
    ok(len(sd) == 82 and not E.vis('pla_galLignes'), 'vue sans dates : 82 lignes')
    att = []
    for code in ordre:
        att += [r['Num'] for r in rt.formule(f'ProjOrdre(Filter(colProj, ProjEnCours(Phase) && IsBlank(Debut) && Site = "{code}"))')]
    ok([r['Num'] for r in sd] == att, 'sans dates : hôpital puis ProjOrdre (phase du cycle, budget décroissant)')
    ok(E.txt('pla_lblSansS').startswith('33 avec un suivi budgétaire, 49 sans aucun suivi budgétaire.'), f'sans dates : {E.txt("pla_lblSansS")}')
    fm = {E.txt('pla_lblSansFM', r) for r in sd}
    ok('non renseigné' in fm and any(t.endswith(' · provisoire') for t in fm) and 'vide' not in fm, f'N° FM : {sorted(fm)[:4]}')
    E.clic('pla_btnSans', sd[0])
    ok(rt.contextes[-1][1]['locOnglet'] == 'dates', 'sans dates : vue projet, onglet Dates et suivi')
    # T22, tour 2 (BEA R6) : « Poser les dates » ouvre la mise à jour de A, nature « Dates du projet » déjà choisie (poser_dates de A)
    ok(all(E.vis('pla_btnPoserSans', r) and E.vis('pla_lblPoserSans', r) for r in sd), 'sans dates : « Poser les dates » sur chaque ligne')
    E.clic('pla_btnPoserSans', sd[0])
    ok(rt.contextes[-1] == ('Scr_ProjMaj', {'locMajProjet': sd[0]['Num'], 'locMajMode': 'maj', 'locMajRetour': 'planning',
                                            'locMajNatureInit': 'Dates du projet'}), f'poser les dates : {rt.contextes[-1:]}')
    E.clic('pla_btnRetourPlanning')
    ok(E.vis('pla_galLignes') and not E.vis('pla_galSans'), 'retour au planning')
    # case « Clôturés depuis peu » : la liste de tous les clôturés du périmètre (T22 : comptés mais introuvables, BIM 8)
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=99999))
    cl = E.items('pla_galSans')
    ok(E.vis('pla_galSans') and not E.vis('pla_galLignes') and len(cl) == 53 and cl[0]['Num'] == '000011' and
       E.txt('pla_lblSansT') == '53 projets clôturés, dont 1 avec une Fin du projet.' and E.txt('pla_lblSansSuivi', cl[0]) == '01/03/2025'
       and E.txt('pla_lblSansCol4') == 'Fin du projet', f'clôturés : {len(cl)} {E.txt("pla_lblSansT")}')
    E.clic('pla_btnSans', cl[0])
    ok(rt.contextes[-1][1] == {'locProjet': '000011', 'locOnglet': 'dates', 'locRetour': 'planning'}, 'clôturé : vue projet')
    ok(not any(E.vis('pla_btnPoserSans', r) for r in cl), 'clôturés (lecture seule) : pas de « Poser les dates »')
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=99999))
    ok(E.vis('pla_galLignes') and not E.vis('pla_galSans'), 'second clic : retour au planning')
    # liste des hôpitaux (D16) : ProjTableau de A, bassin puis ses hôpitaux en retrait, HEL sans retrait
    E.clic('pla_btnPerim')
    gp = E.items('pla_galPerim')
    ok(E.vis('pla_galPerim') and [(r['Lib'], int(r['Niv'])) for r in gp] == [('Total HELORA', 0), ('Bassin Est', 0), ('Jolimont', 1), ('Lobbes', 1),
       ('Nivelles', 1), ('Tubize', 1), ('Bassin Ouest', 0), ('Kennedy', 1), ('Constantinople', 1), ('Warquignies', 1), ('Labo de Nimy', 1),
       ('HEL · hors bassin', 0)], f'liste des hôpitaux : {[(r["Lib"], r["Niv"]) for r in gp]}')
    ok(pfx.texte(rt.prop(rt.ctls['pla_btnPerim'], 'AccessibleLabel')).endswith('liste ouverte : choisir une ligne, ou appuyer ici pour la fermer'),
       'liste « Hôpital » : état ouvert annoncé (B3)')
    E.clic('pla_btnPerimL', E.ligne('pla_galPerim', Site='KEN'))
    ok(rt.glob['gProj']['Site'] == 'KEN' and not E.vis('pla_galPerim'), 'Kennedy choisi, liste fermée (B3 ; pas de SetFocus : un Rectangle ne reçoit pas le focus dans Studio)')
    ok(E.txt('pla_lblSous') == sous_att(EN.replace('Phase)', 'Phase) && Site = "KEN"')), f'Kennedy : {E.txt("pla_lblSous")}')
    ok([E.txt(f'pla_lblFil{i}') for i in range(3)][-1:] == ['Kennedy'] if 'pla_lblFil2' in rt.ctls else True, 'fil d\'Ariane : Kennedy')
    ok(E.txt('pla_lblTitre') == 'Planning des projets · Kennedy', f'titre avec la portée (TOP R6) : {E.txt("pla_lblTitre")}')
    att = tuiles_attendues(LP, site='KEN', mois_clo=12)
    ok(tuiles(E) == att, f'Kennedy : tuiles {tuiles(E)} au lieu de {att}')
    li = E.items('pla_galLignes')
    ok((li[0]['D0'], li[0]['D1']) == (d('01/10/2024'), d('30/09/2027')), f'Kennedy : horizon {li[0]["D0"]} -> {li[0]["D1"]}')
    ok(not E.vis('pla_lblCol2'), 'Kennedy : colonne Hôpital masquée')
    # Tubize : aucun projet daté
    gproj(E, Site='CHT')
    ok(E.vis('pla_lblVideT') and E.txt('pla_lblVideT') == 'Aucun projet daté pour Tubize' and E.txt('pla_lblVideAction') == 'Afficher les 7 projets sans dates',
       f'Tubize : {E.txt("pla_lblVideT")} / {E.txt("pla_lblVideAction")}')
    # phase Projet : pas de clôturés, comptes de phase dans l'ordre du cycle
    gproj(E)
    E.clic('pla_btnOngPhase3')
    ok(rt.glob['gProj']['Phase'] == 'Projet' and all(t[0] != 99999 for t in tuiles(E)), 'phase Projet : case des clôturés retirée')
    gproj(E)
    ok([E.txt(f'pla_lblOngPhase{i}') for i in range(5)] == ['Toutes', 'Faisabilité', 'Programmation', 'Projet', 'Exécution'] and
       [E.txt(f'pla_lblOngPhaseN{i}') for i in range(5)] == ['119', '26', '18', '26', '49'], 'onglets de phase : ordre du cycle, 119, 26, 18, 26, 49')
    # point d'attention posé au pilotage : visible et retirable
    gproj(E, Regle='A')
    ok(E.vis('pla_rectRegle') and E.txt('pla_lblRegle') == 'A · ' + nb(rt.formule('ProjRegleTitre("A")')), f'point A : {E.txt("pla_lblRegle")}')
    ok(len(lignes(E)) == rt.formule('CountRows(Filter(colProj, ProjEnCours(Phase) && !IsBlank(Debut) && ProjRegle("A", ThisRecord)))'), 'point A : lignes')
    E.clic('pla_btnRegle')
    ok(rt.glob['gProj']['Regle'] == '', 'point d\'attention retiré')
    # point d'attention non calculable (seuil illisible) : « non calculé », jamais une liste vide présentée comme « aucun projet »
    E = Etat(en, ecr, A, params={'Projets.SeuilEngage': '10 %'}).ouvre('Scr_ProjPlanning')
    gproj(E, Regle='A')
    ok(E.txt('pla_lblRegle') == 'A · non calculé' and E.txt('pla_lblVideT') == 'Point d\'attention A non calculé' and not E.vis('pla_galTuiles')
       and E.txt('pla_lblOngPhaseN0') == 'n. c.' and nb(E.rt.prop(E.rt.ctls['pla_btnOngPhase0'], 'Tooltip')) == 'Toutes : non calculé'
       and E.txt('pla_lblSous') == 'Point d\'attention A non calculé : réglage illisible', f'A non calculé : {E.txt("pla_lblVideT")} / {E.txt("pla_lblSous")}')
    tx = ' '.join(E.textes('Scr_ProjPlanning'))
    ok(not re.search(r'\b0 projet', tx) and 'n.c.' not in tx, 'A non calculé : aucun « 0 projet », aucun « n.c. »')
    # réglages : clôturés 24 mois, horizon 18 mois, valeurs illisibles, paramètres non lus
    E = Etat(en, ecr, A, params={'Projets.ClotureRecenteMois': '24', 'Projets.PlanningHorizonMois': '18'}).ouvre('Scr_ProjPlanning')
    li = E.items('pla_galLignes')
    ok([r['Num'] for r in li if r['Clo'] and r['E'] == 1] == ['000011'] and E.ligne('pla_galTuiles', K=99999)['N'] == 1, '24 mois : 000011 listé')
    ok(li[0]['D0'] == d('01/04/2025'), f'18 mois : départ {li[0]["D0"]}')
    coupes = [r['Num'] for r in li if r['E'] == 1 and r['Debut'] is not None and r['Debut'] < li[0]['D0'] and not r['Clo']]
    ok(sorted(coupes) == ['000074', '000103', '000231'], f'18 mois : barres coupées {coupes}')
    ok(E.txt('pla_lblHorizon') == 'Horizon : les 18 derniers mois (Paramètres)', 'horizon affiché')
    E = Etat(en, ecr, A, params={'Projets.ClotureRecenteMois': 'douze', 'Projets.PlanningHorizonMois': '1,5'}).ouvre('Scr_ProjPlanning')
    t = E.ligne('pla_galTuiles', K=99999)
    ok(t['N'] is None and E.txt('pla_lblTuileS', t) == 'réglage illisible' and E.txt('pla_lblTuileN', t) == 'n. c.' and
       nb(E.rt.prop(E.rt.ctls['pla_btnTuile'], 'Tooltip', t)) == 'Clôturés depuis peu : non calculé', 'clôturés : réglage illisible')
    ok(E.txt('pla_lblHorizon').startswith('Horizon : réglage illisible') and E.items('pla_galLignes')[0]['D0'] == d('01/07/2024'),
       'horizon illisible : calé sur les dates, et dit')
    E = Etat(en, ecr, A, panne_param='Liste introuvable : MIHA - Paramètres.').ouvre('Scr_ProjPlanning')
    ok(E.rt.glob['gProjEtat'] == 'pret' and E.rt.glob.get('gProjParamErreur') and
       E.txt('pla_lblHorizon') == 'Paramètres non lus : horizon calé sur les dates', f'paramètres non lus : {E.txt("pla_lblHorizon")}')
    ok(E.txt('pla_lblTuileS', E.ligne('pla_galTuiles', K=99999)) == 'paramètres non lus', 'paramètres non lus : case des clôturés')
    # états : erreur de lecture, lecture en cours, droits
    E = Etat(en, ecr, A, panne='Liste introuvable : Liste des projets.').ouvre('Scr_ProjPlanning')
    ok(E.rt.glob['gProjEtat'] == 'erreur' and E.vis('pla_lblEtatT') and E.txt('pla_lblEtatT') == 'Lecture impossible', 'erreur de lecture')
    ok(not E.vis('pla_galTuiles') and not E.vis('pla_galLignes') and E.txt('pla_lblSous') == 'Liste des projets : lecture impossible',
       'erreur : aucun nombre affiché')
    ok(not re.search(r'\d+ projets', ' '.join(E.textes('Scr_ProjPlanning'))), 'erreur : aucun compte de projets à l\'écran')
    E.liste.panne_lecture = None
    E.clic('pla_btnReessayer')
    ok(E.rt.glob['gProjEtat'] == 'pret' and E.vis('pla_galLignes'), 'Réessayer : lecture faite')
    # T22 (C12) : Jolimont, aucun clôturé récent. L'Ungroup de Studio rend alors une ligne vide (émulée ici) : sans filtre, elle faisait un
    # groupe « Fin en T2 2024 · 1 projet » sans ligne ; avec le filtre !IsBlank(K), chaque groupe a ses lignes
    E = Etat(en, ecr, A).ouvre('Scr_ProjPlanning')
    gproj(E, Site='CHJ')
    brut = E.rt.formule('With({auj: Today(), mc: PlaParamMois("Projets.ClotureRecenteMois")}, Ungroup(Table({T: Filter(colProj, Site = "CHJ" && '
                        '!IsBlank(Debut))}, {T: Filter(colProj, Site = "CHJ" && Phase = "Clôturé" && !IsBlank(Fin) && Fin >= DateAdd(auj, -mc, '
                        'TimeUnit.Months))}), T))')
    ok(any(r['Num'] is None for r in brut), 'émulation de Studio : Ungroup avec une table vide rend une ligne vide (cause de C12)')
    li = E.items('pla_galLignes')
    hd = [r for r in li if r['E'] == 0]
    ok(all(r['K'] is not None and r['H'] is not None for r in li) and
       all(sum(1 for x in li if x['E'] == 1 and x['G'] == h['G']) == h['N'] > 0 for h in hd), f'Jolimont : chaque groupe montre ses lignes ({[(h["G"], h["N"]) for h in hd]})')
    tl = tuiles(E)
    ok(tl == tuiles_attendues(LP, site='CHJ', mois_clo=12) and (1, 0) in tl and all(k is not None for k, _ in tl),
       f'Jolimont : bandeau complet, cases à 0 gardées ({tl})')
    # T22 (C11, C12) : fin avant le début, signalée au planning (ProjDatesKo, ProjDatesTexte de A)
    test = dict(LP[0], ID=999.0, Title='TEST', NumFM=None, Description='TEST MIHA – essai de nuit, à supprimer', Statut={'Value': 'Faisabilité'},
                Site={'Value': 'CHJ'}, **{'Budget TVAC': None, 'Estimation revue TVAC': None, 'Engagé réel TVAC': None, 'Facturé TVAC': None,
                                           'Début': d('01/01/2027'), 'Fin': d('31/12/2026'), 'Suivi budgétaire au': None})
    E = Etat(en, ecr, A, projets=LP + [test]).ouvre('Scr_ProjPlanning')
    gproj(E, Site='CHJ')
    rT = E.ligne('pla_galLignes', Num='TEST', E=1)
    kt = nb(E.rt.formule('ProjDatesTexte(LookUp(colProj, Num = "TEST"))'))
    ok(rT['Ko'] and kt.startswith('fin 31/12/2026 avant le début 01/01/2027') and not E.vis('pla_imgFin', rT) and
       E.txt('pla_lblFin', rT) == '31/12/2026 avant le début' and
       E.rt.prop(E.rt.ctls['pla_lblFin'], 'Color', rT) == E.rt.glob['gPal']['Danger'] and
       nb(E.rt.prop(E.rt.ctls['pla_lblFin'], 'Tooltip', rT)) == 'Dates à vérifier : ' + kt and
       kt in nb(E.rt.prop(E.rt.ctls['pla_btnLigne'], 'AccessibleLabel', rT)), f'TEST : dates incohérentes signalées ({kt}) {rT["Ko"]} '
       f'{E.vis("pla_imgFin", rT)} {E.rt.prop(E.rt.ctls["pla_lblFin"], "Color", rT)} / {E.rt.glob["gPal"]["Danger"]} '
       f'{nb(E.rt.prop(E.rt.ctls["pla_lblFin"], "Tooltip", rT))!r}')
    ok(not any(r['Ko'] for r in lignes(E) if r['Num'] != 'TEST'), 'les autres projets de Jolimont ne sont pas marqués')
    E = Etat(en, ecr, A, projets=LP + [test]).ouvre('Scr_ProjFile')
    gproj(E, Site='CHJ')
    E.clic('fil_btnOnglet4')
    cT = [r['Num'] for r in E.items('fil_galLignes')]
    att = E.rt.formule('CountRows(Filter(colProj, ProjEnCours(Phase) && Site = "CHJ" && ProjRegle("C", ThisRecord)))')
    ok(len(cT) == att and ('TEST' in cT) == bool(E.rt.formule('ProjRegle("C", LookUp(colProj, Num = "TEST"))')),
       f'File, point C : mêmes projets que ProjRegle("C") de A, TEST compris si A le porte ({cT})')
    if 'TEST' in cT:
        E.clic('fil_btnLigne', E.ligne('fil_galLignes', Num='TEST'))
        ok(E.rt.contextes[-1][1]['locOnglet'] == 'dates', 'point C, dates incohérentes : onglet Dates et suivi')
    for nom in B.ECRANS:
        ok(re.search(r'OnHidden: (?:\|-\n\s+)?=Clear\(colProjRech\)', ecr[nom]) is not None, f'{nom} : colProjRech vidée en quittant l\'écran')
    # T22 (C13) : la surface du dernier onglet de la barre ne couvre plus son libellé au survol ni à l'appui
    for nom in B.ECRANS:
        pp = ctl_props(ecr[nom])[1]
        btn = {(c, k): v for (c, k), v in pp.items() if re.search(r'_btnVue\d$', c) and k in ('HoverFill', 'PressedFill')}
        ok(len(btn) == 8 and all(v.startswith('If(gSombre, RGBA(') for v in btn.values()), f'{nom} : survol et appui translucides de la barre ({btn})')
    # T22 (remarque commune 5) : « Aller à » trouve les projets sur les écrans de B (aller_projets et ProjCherche de A)
    for scr, P, vue in (('Scr_ProjPlanning', 'pla', 'planning'), ('Scr_ProjAtlas', 'atl', 'atlas'), ('Scr_ProjFile', 'fil', 'file')):
        E = Etat(en, ecr, A).ouvre(scr)
        rt2 = E.rt
        rt2.cols.setdefault('colProjRech', [])

        def cherche(q):
            rt2.saisies[(f'{P}_txtAller', None)] = q
            rt2.execute(rt2.ctls[f'{P}_txtAller'], 'OnChange')
            rt2.touche()
        cherche('151')
        ok(rt2.contextes and rt2.contextes[-1][0] == 'Scr_Projets' and rt2.contextes[-1][1].get('locProjet') == '000151' and
           rt2.contextes[-1][1].get('locRetour') == vue and rt2.contextes[-1][1].get('locOnglet') == 'dates',
           f'{scr} : « 151 » ouvre 000151 sur Dates et suivi ({rt2.contextes[-1:]})')
        cherche('24/3001202')
        ok(sorted(r['Num'] for r in rt2.cols['colProjRech']) == ['000021', '000139'] and E.vis(f'{P}_galProjRes'),
           f'{scr} : N° FM partagé, deux projets listés ({[r["Num"] for r in rt2.cols["colProjRech"]]})')
    E = Etat(en, ecr, A, droit=False).ouvre('Scr_ProjPlanning')
    ok(E.rt.glob['gProjDroit'] is False and E.vis('pla_btnVue3') and E.vis('pla_lblVue3'), 'sans droit d\'écriture : File de travail visible (arbitrage 1)')
    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=999999))
    ok(E.items('pla_galSans') and not any(E.vis('pla_btnPoserSans', r) or E.vis('pla_lblPoserSans', r) for r in E.items('pla_galSans')),
       'sans droit d\'écriture : pas de « Poser les dates » (planning)')
    E = Etat(en, ecr, A).ouvre('Scr_ProjPlanning')
    E.clic('pla_btnFil0')
    ok(E.rt.contextes[-1] == ('Scr_Projets', {'locProjet': '', 'locOnglet': '', 'locRetour': ''}), 'fil d\'Ariane : Pilotage sans projet ouvert')
    E.clic('pla_btnVue0')
    ok(E.rt.nav[-1] == 'Scr_Projets' and E.rt.glob['gProj']['Vue'] == 'pilotage', 'barre de vues de A : Pilotage')
    ok(E.rt.glob['gNav']['Metier'] == 'locaux', 'gNav intact')

    # --- atlas
    E = Etat(en, ecr, A).ouvre('Scr_ProjAtlas')
    rt = E.rt
    t = {r['Site']: int(r['N']) for r in rt.formule(re.sub(r'^=', '', _prop(ecr, 'Scr_ProjAtlas', 'atl_imgCarte', 'Image'))
                                                      .split('AtlCarteSvg(', 1)[1].rsplit(', Coalesce(gProj.Site', 1)[0])}
    ok(t == {'CHJ': 25, 'CHL': 13, 'CHN': 13, 'CHT': 7, 'KEN': 25, 'CON': 14, 'CHW': 20, 'LNI': 1}, f'bulles : {t}')
    ok(E.txt('atl_lblSous') == nb(rt.formule(B.SUIVI.format(t='Filter(colProj, ProjEnCours(Phase))'))), f'atlas : {E.txt("atl_lblSous")}')
    bul = [n[len('atl_btnBulle'):] for n in rt.ctls if n.startswith('atl_btnBulle')]
    ok(bul == [r['Code'] for r in sorted(rt.nommee('ProjSites'), key=lambda r: r['Ordre']) if r['Code'] in bul],
       f'bulles dans l\'ordre de ProjSites (B8) : {bul}')
    gal = E.items('atl_galProjets')
    ok(len(gal) == 119 and E.txt('atl_lblSelT') == 'Total HELORA', 'atlas : 119 projets listés, Total HELORA')
    att = []
    for code in ordre:
        att += [r['Num'] for r in rt.formule(f'ProjOrdre(Filter(colProj, ProjEnCours(Phase) && Site = "{code}"))')]
    ok([r['Num'] for r in gal] == att, 'atlas : hôpital, puis ProjOrdre de A (phase du cycle, budget décroissant)')
    r0 = gal[0]
    ok(E.txt('atl_lblBudget', r0) == nb(rt.formule(f'ProjMontant(LookUp(colProj, Num = "{r0["Num"]}").Budget)')) and
       all('k€' not in E.txt('atl_lblBudget', r) and 'M€' not in E.txt('atl_lblBudget', r) for r in gal), 'atlas : euros entiers (ProjMontant, B1)')
    ok([E.txt(f'atl_lblCouvN{i}') for i in range(6)] == ['57/119 renseignés', '24/119 renseignés', '41/119 renseignés', '45/119 renseignés',
                                                        '37/119 renseignés', '70/119 renseignés'], f'couverture : {[E.txt(f"atl_lblCouvN{i}") for i in range(6)]}')
    E.clic('atl_btnBulleKEN')
    ok(rt.glob['gProj']['Site'] == 'KEN' and len(E.items('atl_galProjets')) == 25 and E.txt('atl_lblCouvN0') == '19/25 renseignés',
       f'clic KEN : {len(E.items("atl_galProjets"))} / {E.txt("atl_lblCouvN0")}')
    ok(E.txt('atl_lblSelT') == 'Kennedy' and E.txt('atl_lblSelS') == 'KEN · Mons · Bassin Ouest · 25 projets en cours',
       f'sélection KEN : {E.txt("atl_lblSelT")} / {E.txt("atl_lblSelS")}')
    svg = urllib.parse.unquote(pfx.texte(rt.prop(rt.ctls['atl_imgCarte'], 'Image')))
    ok("stroke-width='3'" in svg and svg.count("fill-opacity='.5'") == 7, 'carte : KEN sélectionné, les 7 autres atténués')
    E.clic('atl_btnBulleKEN')
    ok(rt.glob['gProj']['Site'] == '' and len(E.items('atl_galProjets')) == 119, 'second clic : filtre retiré')
    E.clic('atl_btnOngPhase4')
    E.clic('atl_btnBulleCHJ')
    ok(len(E.items('atl_galProjets')) == 11, f'CHJ en exécution : {len(E.items("atl_galProjets"))}')
    E.clic('atl_btnBassin0')
    ok(rt.glob['gProj']['Bassin'] == 'Est' and rt.glob['gProj']['Site'] == '', 'bassin Est : hôpital retiré')
    E.clic('atl_btnBassin0')
    ok(rt.glob['gProj']['Bassin'] == '', 'bassin Est : second clic, filtre retiré')
    gproj(E)
    ok([E.txt(f'atl_lblBassinN{i}') for i in range(2)] == ['58', '60'], 'bassins : 58, 60')
    ok(E.txt('atl_lblHel') == nb(rt.formule('ProjSiteNom("HEL")')) + ' : 1 projet, hors carte', f'HEL : {E.txt("atl_lblHel")}')
    E.clic('atl_btnHel')
    ok(rt.glob['gProj']['Site'] == 'HEL' and len(E.items('atl_galProjets')) == 1 and E.txt('atl_lblSelT') == nb(rt.formule('ProjSiteNom("HEL")')),
       'HEL hors carte : 1 projet')
    E.clic('atl_btnLigne', E.items('atl_galProjets')[0])
    ok(rt.contextes[-1] == ('Scr_Projets', {'locProjet': '000000', 'locOnglet': 'dates', 'locRetour': 'atlas'}), f'atlas : clic {rt.contextes[-1:]}')
    # point d'attention B : le montant de sa règle (ProjAmpleur), du plus fort au plus faible (ProjOrdreRegle) (arbitrage 8)
    gproj(E, Regle='B')
    gb = E.items('atl_galProjets')
    amp = [f(f'ProjAmpleur("B", LookUp(colProj, Num = "{r["Num"]}"))') for r in gb]
    ok(len(gb) == 10 and amp == sorted(amp, reverse=True) and E.txt('atl_lblListeCol2').startswith('Estimation − budget'), f'point B : {len(gb)} {amp[:3]}')
    ok(E.txt('atl_lblBudget', gb[0]) == nb(rt.formule(f'With({{p: LookUp(colProj, Num = "{gb[0]["Num"]}")}}, ProjEcartTexte(p.Estim, p.Budget))'))
       and '%' in E.txt('atl_lblBudget', gb[0]) and
       E.txt('atl_lblBudget2', gb[0]).startswith('budget '), f'point B : {E.txt("atl_lblBudget", gb[0])} / {E.txt("atl_lblBudget2", gb[0])}')
    gproj(E, Regle='C')
    r121 = E.ligne('atl_galProjets', Num='000121')
    ok(E.txt('atl_lblBudget', r121) == '+0,01 €' and E.txt('atl_lblBudget2', r121) == 'facturé > engagé',
       f'atlas, point C : 000121 au centime ({E.txt("atl_lblBudget", r121)})')
    svgv = Etat(en, ecr, A).ouvre('Scr_ProjAtlas')
    svgv.clic('atl_btnOngPhase1')
    sv = urllib.parse.unquote(pfx.texte(svgv.rt.prop(svgv.rt.ctls['atl_imgCarte'], 'Image')))
    ok('stroke-dasharray' in sv, 'carte : bulle en pointillé quand aucun montant n\'est renseigné')
    tout = ' '.join(svgv.textes('Scr_ProjAtlas'))
    ok('Groupe HELORA' not in tout, 'atlas : jamais « Groupe HELORA »')
    E = Etat(en, ecr, A, params={'Projets.SeuilEstimation': ''}).ouvre('Scr_ProjAtlas')
    gproj(E, Regle='B')
    ok(E.vis('atl_lblNcT') and not E.vis('atl_galProjets') and E.txt('atl_lblListeVide').startswith('Point d\'attention B non calculé'),
       'atlas : point B non calculé, aucune liste')

    # --- file de travail (T22 : colFil calculée une fois ; onglets A, B, C, D comme au pilotage)
    E = Etat(en, ecr, A).ouvre('Scr_ProjFile')
    rt = E.rt
    FILC = ['budget', 'suivi', 'depasse', 'ecart', 'verifier', 'sansmontant', 'dates', 'fm', 'tous']
    ok(len(rt.cols.get('colFil', [])) == 119, f'colFil : {len(rt.cols.get("colFil", []))} lignes (projets en cours)')
    ok([E.txt(f'fil_lblOnglet{i}') for i in range(9)] == ['Budget à encoder', 'Aucun suivi', 'A · Engagé', 'B · Estimation', 'C · À vérifier',
                                                          'D · Sans montant', 'Sans dates', 'FM provisoire', 'Tous'], 'onglets : lettres A à D')
    comptes = {k: int(E.txt(f'fil_lblOngletN{i}')) for i, k in enumerate(FILC)}
    regles = {k: f(f'CountRows(Filter(colProj, ProjEnCours(Phase) && ProjRegle("{r}", ThisRecord)))') for k, r in B.REGLE_FIL.items()}
    ok(comptes == dict({'budget': 62, 'suivi': 49, 'dates': 82, 'fm': 46, 'tous': 119}, **regles) and
       (regles['depasse'], regles['ecart'], regles['sansmontant']) == (3, 10, 13), f'file : {comptes} (points : {regles})')
    ok(nb(rt.prop(rt.ctls['fil_btnOnglet3'], 'Tooltip')) == 'B · ' + nb(f('ProjRegleTitre("B")')) and
       nb(rt.prop(rt.ctls['fil_btnOnglet3'], 'AccessibleLabel')).startswith('File B · ' + nb(f('ProjRegleTitre("B")')) + ' : 10'),
       'onglet B : titre complet de A au survol et au nom accessible')
    ok(E.txt('fil_lblSous') == nb(rt.formule(B.SUIVI.format(t='Filter(colProj, ProjEnCours(Phase))'))), f'file : sous-titre {E.txt("fil_lblSous")}')
    gl = _prop(ecr, 'Scr_ProjFile', 'fil_galLignes', 'Items')
    ok(not re.search(r'\b(Sequence|Index|ForAll|ProjRegle|ProjOrdre)\(', gl), f'galerie de la File : rien de recalculé par ligne ({gl[:80]})')
    for scr, g in (('Scr_ProjAtlas', 'atl_galProjets'), ('Scr_ProjPlanning', 'pla_galSans')):
        ok(not re.search(r'\b(Sequence|Index)\(', _prop(ecr, scr, g, 'Items')), f'{g} : plus de ForAll(Sequence(…), Index(…)) (lenteur)')
    ok(_prop(ecr, 'Scr_ProjFile', 'fil_btnReessayer', 'OnSelect').endswith('FilCharger()') and 'FilCharger()' in
       _prop(ecr, 'Scr_ProjFile', 'fil_btnRelire', 'OnSelect') and _prop(ecr, 'Scr_ProjFile', 'Scr_ProjFile', 'OnVisible').rstrip().endswith('FilCharger()')
       if ('Scr_ProjFile', 'OnVisible') in ctl_props(ecr['Scr_ProjFile'])[1] else 'FilCharger()' in ecr['Scr_ProjFile'].split('OnVisible')[1][:2000],
       'colFil recalculée à l\'ouverture, après « Relire » et « Réessayer »')
    l = E.items('fil_galLignes')
    ne = sum(1 for r in l if r['Estim'] is not None)
    est = [r['Estim'] for r in l[:ne]]
    ok(len(l) == 62 and ne > 0 and est == sorted(est, reverse=True) and all(r['Estim'] is None for r in l[ne:]), f'Budget à encoder : estimations d\'abord ({ne})')
    reste = [r['Num'] for r in l[ne:]]
    ok(reste == [r['Num'] for r in f('ProjOrdre(Filter(colProj, ProjEnCours(Phase) && IsBlank(Budget) && IsBlank(Estim)))')],
       'Budget à encoder, sans estimation : ordre de A (ProjOrdre)')
    ok(E.txt('fil_lblAide') == f'Budget TVAC non renseigné : 62 projets ; les {ne} qui ont une estimation revue en tête, de la plus forte à la '
       'plus faible · budget à 0 € avec une estimation : 000209 (point C).', f'aide : {E.txt("fil_lblAide")}')
    v4 = [r for r in l if r['Vide4']]
    ok(v4 and E.vis('fil_lblVide4', v4[0]) and not E.vis('fil_lblBudget', v4[0]), 'quatre montants vides : une seule mention (D18)')
    ok(E.txt('fil_lblPied').startswith('62 projets · montants TVAC · renseignés : Budget TVAC 0/62'), f'pied : {E.txt("fil_lblPied")}')
    sm = {r['Num']: E.txt('fil_lblNote', r) for r in l if E.txt('fil_lblNote', r)}
    ok(sm == {'000110': 'suivi au 07/12/2026 sans aucun montant repris', '000251': 'suivi au 08/12/2026 sans aucun montant repris'},
       f'suivi daté sans montant (F12) : {sm}')
    E.clic('fil_btnLigne', l[0])
    ok(rt.contextes[-1][1] == {'locProjet': l[0]['Num'], 'locOnglet': 'dates', 'locRetour': 'file'},
       'file : vue projet, onglet Dates et suivi (décision 3 de l\'arbitre)')
    # T22, tour 2 (BEA R6) : « Poser les dates » sous la date de suivi, seulement pour un projet sans Début ou aux dates incohérentes
    E.clic(f'fil_btnOnglet{FILC.index("dates")}')
    ld = E.items('fil_galLignes')
    ok(len(ld) == 82 and all(E.vis('fil_btnPoser', r) for r in ld), f'file, sans dates : « Poser les dates » sur les {len(ld)} lignes')
    E.clic('fil_btnPoser', ld[0])
    ok(rt.contextes[-1] == ('Scr_ProjMaj', {'locMajProjet': ld[0]['Num'], 'locMajMode': 'maj', 'locMajRetour': 'file',
                                            'locMajNatureInit': 'Dates du projet'}), f'file : poser les dates {rt.contextes[-1:]}')
    E.clic(f'fil_btnOnglet{FILC.index("tous")}')
    lt = E.items('fil_galLignes')
    ok(sorted(r['Num'] for r in lt if E.vis('fil_btnPoser', r)) == sorted(r['Num'] for r in lt if r['Debut'] is None or r['Ko']),
       'file, tous : le lien seulement sans Début ou dates incohérentes')
    E.clic(f'fil_btnOnglet{FILC.index("budget")}')
    # points A, B, C, D : même ordre que ProjOrdreRegle de A, montant ou motif de A
    for i, (k, r) in enumerate(B.REGLE_FIL.items()):
        E.clic(f'fil_btnOnglet{FILC.index(k)}')
        l = E.items('fil_galLignes')
        att = [x['Num'] for x in f(f'ProjOrdreRegle(Filter(colProj, ProjEnCours(Phase) && ProjRegle("{r}", ThisRecord)), "{r}")')]
        ok([x['Num'] for x in l] == att, f'point {r} : ordre de ProjOrdreRegle ({[x["Num"] for x in l][:4]} / {att[:4]})')
        ok(E.txt('fil_lblAide').startswith(f'Point d\'attention {r} · ' + nb(f(f'ProjRegleTitre("{r}")')) + ' : ' + nb(f(f'ProjRegleTexte("{r}")'))),
           f'point {r} : aide {E.txt("fil_lblAide")[:80]}')
        notes = [E.txt('fil_lblNote', x) for x in l]
        q = {'A': 'With({{p: LookUp(colProj, Num = "{n}")}}, "engagé − budget : " & ProjEcartTexte(p.Engage, p.Budget))',
             'B': 'With({{p: LookUp(colProj, Num = "{n}")}}, "écart " & ProjEcartTexte(p.Estim, p.Budget))',
             'C': 'ProjRegleMotif("C", LookUp(colProj, Num = "{n}"))',
             # T22, tour 3 : sur l'onglet D, le motif de A (« aucun suivi budgétaire », « suivi budgétaire au … ») répétait la colonne
             # « Suivi budgétaire » de la ligne ; la note y est celle des autres onglets (suivi daté sans montant repris, sinon rien)
             'D': 'With({{p: LookUp(colProj, Num = "{n}")}}, If(IsBlank(p.SuiviAu), "", "suivi au " & ProjDate(p.SuiviAu) & '
                  '" sans aucun montant repris"))'}[r]
        ok(notes == [nb(f(q.format(n=x['Num']))) for x in l] and (all(notes) or r == 'D'), f'point {r} : note ({notes[:2]})')
        if r == 'D':
            ok(not any(E.txt('fil_lblNote', x) and E.txt('fil_lblNote', x) == E.txt('fil_lblSuivi', x) for x in l) and
               'aucun suivi budgétaire' not in notes, f'point D : la note ne répète plus la colonne Suivi budgétaire ({notes[:3]})')
    E.clic(f'fil_btnOnglet{FILC.index("ecart")}')
    ok(E.items('fil_galLignes')[0]['Num'] == '000180' and E.txt('fil_lblNote', E.items('fil_galLignes')[0]).startswith('écart +2 925 300 €') and
       E.vis('fil_lblEcarts') and E.txt('fil_lblEcarts') == 'Voir les 12 écarts calculables', f'point B : {E.txt("fil_lblEcarts")}')
    # F4 et décision 9 de l'arbitre : les baisses restent listées (tous les écarts calculables, depuis l'onglet B)
    E.clic('fil_btnEcarts')
    le = E.items('fil_galLignes')
    ec = [x['Ec'] for x in le]
    ok(len(le) == 12 and ec == sorted(ec, reverse=True) and le[-1]['Num'] == '000165' and ec[-1] < 0 and
       E.txt('fil_lblNote', le[-1]).startswith('écart −470 700 €') and E.txt('fil_lblAide').startswith('Écarts calculables') and
       ' · dont 10 au point B.' in E.txt('fil_lblAide') and E.txt('fil_lblOngletN3') == '10' and E.txt('fil_lblEcarts') == 'Revenir au point B',
       f'écarts calculables : {[x["Num"] for x in le][-2:]} {E.txt("fil_lblAide")}')
    E.clic('fil_btnEcarts')
    ok(len(E.items('fil_galLignes')) == 10, 'retour au point B')
    E.clic('fil_btnEcarts')
    E.clic(f'fil_btnOnglet{FILC.index("depasse")}')
    E.clic(f'fil_btnOnglet{FILC.index("ecart")}')
    ok(len(E.items('fil_galLignes')) == 10, 'changer d\'onglet remet le point B')
    # décision 1 et 2 de l'arbitre : 000121 au centime (facturé 6 740,31 € > engagé 6 740,30 €)
    E.clic(f'fil_btnOnglet{FILC.index("verifier")}')
    r121 = E.ligne('fil_galLignes', Num='000121')
    ok(E.txt('fil_lblEngage', r121) == '6 740,30 €' and E.txt('fil_lblFacture', r121) == '6 740,31 €' and
       E.txt('fil_lblNote', r121) == nb(f('ProjRegleMotif("C", LookUp(colProj, Num = "000121"))')) and
       'facturé 6 740,31 € > engagé 6 740,30 €' in E.txt('fil_lblNote', r121),
       f'000121 au centime : {E.txt("fil_lblEngage", r121)} / {E.txt("fil_lblFacture", r121)} · {E.txt("fil_lblNote", r121)}')
    rt.glob['gProj'] = {'Site': 'LNI', 'Bassin': '', 'Phase': '', 'Regle': '', 'Vue': 'file'}
    E.clic(f'fil_btnOnglet{FILC.index("depasse")}')
    ok(E.vis('fil_lblVide') and E.txt('fil_lblVide') == 'Aucun projet dans la file « A · Engagé » pour Labo de Nimy.', f'vide : {E.txt("fil_lblVide")}')
    rt.glob['gProj'] = {'Site': 'CHJ', 'Bassin': '', 'Phase': 'Exécution', 'Regle': 'B', 'Vue': 'file'}
    rt.touche()
    att = f('CountRows(Filter(colProj, ProjEnCours(Phase) && Site = "CHJ" && Phase = "Exécution" && ProjRegle("B", ThisRecord)))')
    ok(int(E.txt(f'fil_lblOngletN{FILC.index("tous")}')) == att, f'filtres hôpital, phase et point B posés : {att}')
    E = Etat(en, ecr, A).ouvre('Scr_ProjFile', {'locFilOnglet': 'ecart'})
    ok(E.rt.loc['locFilOnglet'] == 'ecart' and len(E.items('fil_galLignes')) == 10, 'entrée par Navigate(…, {locFilOnglet: "ecart"}) : point B')
    # F4 (option offerte à A) : « 1 baisse » du pilotage peut ouvrir directement la liste des écarts calculables
    E = Etat(en, ecr, A).ouvre('Scr_ProjFile', {'locFilOnglet': 'ecart', 'locFilEcarts': True})
    le = E.items('fil_galLignes')
    ok(len(le) == 12 and le[-1]['Num'] == '000165' and E.txt('fil_lblEcarts') == 'Revenir au point B',
       'entrée par Navigate(…, {locFilOnglet: "ecart", locFilEcarts: true}) : les 12 écarts, baisse comprise')
    E = Etat(en, ecr, A).ouvre('Scr_ProjFile', {'locFilOnglet': 'inconnu'})
    ok(E.rt.loc['locFilOnglet'] == 'budget', 'onglet inconnu : Budget à encoder')
    E = Etat(en, ecr, A, params={'Projets.SeuilEngage': 'dix'}).ouvre('Scr_ProjFile')
    ok(E.txt('fil_lblOngletN2') == 'n. c.' and E.txt('fil_lblOngletN4') == '3' and
       nb(E.rt.prop(E.rt.ctls['fil_btnOnglet2'], 'Tooltip')) == 'A · ' + nb(E.rt.formule('ProjRegleTitre("A")')) + ' : non calculé',
       'A illisible : « n. c. » avec info-bulle, C compté')
    E.clic('fil_btnOnglet2')
    ok(E.vis('fil_lblNcT') and not E.vis('fil_galLignes') and E.txt('fil_lblAide').startswith('Point d\'attention A non calculé'),
       'A illisible : aucune liste, « non calculé »')
    E = Etat(en, ecr, A, droit=False).ouvre('Scr_ProjFile')
    ok(len(E.items('fil_galLignes')) == 62 and E.txt('fil_lblPiedClic').endswith(' · lecture seule'), 'file en lecture seule (arbitrage 1)')
    ok(not any(E.vis('fil_btnPoser', r) for r in E.items('fil_galLignes')), 'sans droit d\'écriture : pas de « Poser les dates » (file)')
    E = Etat(en, ecr, A, panne='Réseau indisponible.').ouvre('Scr_ProjFile')
    ok(not E.vis('fil_lblOngletN0') and not E.vis('fil_galLignes') and E.vis('fil_lblEtatT'), 'file : erreur de lecture, aucun compte')
    return n[0]


def _prop(ecr, ecran, ctl, prop):
    return '=' + ctl_props(ecr[ecran])[1][(ctl, prop)]


# ====================================================================== maquettes
GP = {'Site': '', 'Bassin': '', 'Phase': '', 'Regle': '', 'Vue': ''}
# projet d'essai de la nuit du 10/12 (C11) : fin avant le début, à Jolimont
TEST_C11 = {'ID': 999.0, 'Title': 'TEST', 'NumFM': None, 'Description': 'TEST MIHA – essai de nuit, à supprimer', 'Statut': {'Value': 'Faisabilité'},
            'Site': {'Value': 'CHJ'}, 'Budget TVAC': None, 'Estimation revue TVAC': None, 'Engagé réel TVAC': None, 'Facturé TVAC': None,
            'Début': datetime(2027, 1, 1), 'Fin': datetime(2026, 12, 31), 'Suivi budgétaire au': None, 'Source du suivi': None,
            'Nature de ligne': {'Value': 'Projet'}, 'Modifié': datetime(2026, 12, 10, 3, 30)}
ETATS = [  # (fichier, écran, options, actions) ; T22, table ronde 1 : préfixe t22b_ (les v3_ du tour précédent restent)
    ('t22b_1_planning_jolimont_TEST_sombre.png', 'Scr_ProjPlanning', {'projets': 'TEST'}, [('glob', {'gProj': dict(GP, Site='CHJ')})]),
    ('t22b_2_planning_clotures_liste_clair.png', 'Scr_ProjPlanning', {'sombre': False}, [('tuile', 99999)]),
    ('t22b_3_file_B_sombre.png', 'Scr_ProjFile', {}, [('onglet', 'ecart')]),
    ('t22b_4_file_D_jolimont_clair.png', 'Scr_ProjFile', {'sombre': False}, [('glob', {'gProj': dict(GP, Site='CHJ')}), ('onglet', 'sansmontant')]),
    ('t22b_5_file_C_jolimont_TEST_sombre.png', 'Scr_ProjFile', {'projets': 'TEST'}, [('glob', {'gProj': dict(GP, Site='CHJ')}),
                                                                                      ('onglet', 'verifier')]),
    ('t22b_6_planning_recherche_FM_sombre.png', 'Scr_ProjPlanning', {}, [('cherche', 'pla', '24/3001202')]),
    # T22, tour 2 : « Poser les dates » sur la liste « Sans dates » (BEA R6, poser_dates de A)
    ('t22b_7_planning_sans_dates_poser_clair.png', 'Scr_ProjPlanning', {'sombre': False}, [('tuile', 999999)]),
]


def maquettes(en, ecr, A):
    from playwright.sync_api import sync_playwright
    faits, debords = [], []
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page(viewport={'width': W, 'height': H})
        for fichier, ecran, opts, actions in ETATS:
            o2 = dict(opts)
            if o2.get('projets') == 'TEST':
                o2['projets'] = liste_projets() + [TEST_C11]
            E = Etat(en, ecr, A, **o2).ouvre(ecran)
            defile = {}
            for a in actions:
                if a[0] == 'glob':
                    E.rt.glob.update(a[1])
                    E.rt.touche()
                elif a[0] == 'clic':
                    E.clic(a[1], a[2])
                elif a[0] == 'tuile':
                    E.clic('pla_btnTuile', E.ligne('pla_galTuiles', K=a[1]))
                elif a[0] == 'phase':
                    E.clic(f'{a[1]}_btnOngPhase{["", "Faisabilité", "Programmation", "Projet", "Exécution"].index(a[2])}')
                elif a[0] == 'onglet':
                    E.clic(f"fil_btnOnglet{['budget', 'suivi', 'depasse', 'ecart', 'verifier', 'sansmontant', 'dates', 'fm', 'tous'].index(a[1])}")
                elif a[0] == 'cherche':
                    E.rt.cols.setdefault('colProjRech', [])
                    E.rt.saisies[(f'{a[1]}_txtAller', None)] = a[2]
                    E.rt.execute(E.rt.ctls[f'{a[1]}_txtAller'], 'OnChange')
                    E.rt.touche()
                elif a[0] == 'defile':
                    defile[a[1]] = a[2]
                elif a[0] == 'defile_clo':                 # jusqu'aux clôturés depuis peu, 8 lignes au-dessus
                    it = E.items(a[1])
                    defile[a[1]] = max(0, next(i for i, r in enumerate(it) if r['Clo']) - 8)
            R = Rendu(E.rt, defile)
            pg.set_content(R.page(ecran))
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(ICI, fichier))
            faits.append(fichier)
            debords.append((fichier, R.debords))
        nav.close()
    return faits, debords


if __name__ == '__main__':
    if '--base' in sys.argv:
        base()
    else:
        main()
