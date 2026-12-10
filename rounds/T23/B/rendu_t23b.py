"""MIHA, T23, équipe B, tour 4 : maquettes PNG de Scr_LocauxTB rendues depuis le YAML réel (pas redessinées à la main).

Chaîne : v10/App.Formulas.en.pfx -> couche de A (rounds/T23/A/t23_a.py v3, formules ; ecran si présent) -> t23_b.py (formules, écran,
retouches de Scr_Pole). Les formules sont exécutées par l'interpréteur de T20 B (rounds/T20/B/pfx.py, lu tel quel), complété ici
comme le fait l'essai de C (rounds/T23/C/essai_t23.py, interprete : ShowColumns, GroupBy, Ungroup, dates, fonctions à effets), puis
posées en HTML (positions, tailles, couleurs du YAML) et photographiées par Chromium (Playwright), police Inter (Segoe UI absente ici,
Inter est un peu plus large : un texte qui tient ici tient dans Studio).
Troncature (M2-P2) : mesurée dans la page rendue (scrollWidth > clientWidth sur une ligne, hauteur du texte > hauteur de l'étiquette
sur plusieurs lignes), plus seulement estimée ; liste par maquette dans preuves_rendu_v4.json.

Données (lecture seule) :
  - rounds/T23/data/bu_par_bloc.txt : sommes réelles par bloc des 402 lignes « Helora - Business Units » (calcul du flux du
    2026-12-09T23:00:15Z). La répartition par étage n'est pas dans le fichier : chaque bloc reçoit ses sommes sur sa première ligne
    d'étage, ses autres lignes à 0 (même choix que la variante « premier » de C). Les listes par étage (risque -> étages) sont donc
    SIMULÉES quant à l'étage ; le bloc et les nombres sont réels.
  - Date du calcul présentée en heure de Bruxelles (10/12/2026 00:00:15), comme le connecteur SharePoint la rend à Power Apps.
  - Liste des sites : codes, pôles, statuts, noms et villes du relevé du 8/12 (rounds/DONNEES_REELLES.md) ; ID SIMULÉS (1, 2, 3…) ;
    les 55 sites du pôle 7, non détaillés dans le relevé, sont des lignes simulées « PO7-n » (seul leur nombre est réel).
  - Journal des locaux : vide (réel au 09/12), sauf dans les maquettes marquées « journal_essai » : les 4 lignes d'ESSAI de A
    (rounds/T23/A/essai_t23a.py, journal_simule), recopiées telles quelles.
  - États de panne (relecture en échec, étage sans date) : provoqués dans la simulation, marqués dans le nom du fichier.
Usage : python3 -B rounds/T23/B/rendu_t23b.py   (écrit les PNG v4_*.png et preuves_rendu_v4.json dans rounds/T23/B/)."""
import html
import importlib.util
import io
import json
import math
import contextlib
import os
import re
import sys
from datetime import datetime, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
NORAH = '/home/claude/norah'
sys.path.insert(0, f'{NORAH}/tools')
W, H = 1366, 768
CALC = datetime(2026, 12, 10, 0, 0, 15)
MAINTENANT = datetime(2026, 12, 10, 4, 30)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()):
        s.loader.exec_module(m)
    return m


pfx = _charge('pfx_t23b', f'{NORAH}/rounds/T20/B/pfx.py')
pfx.ENUMS.update({'TraceSeverity', 'TextRole', 'Live', 'Overflow'})
_fmt0 = pfx.fmt_nombre


def _fmt_nombre(x, f):
    s = _fmt0(x, f)
    if '#,##0' in f or '# ##0' in f:
        neg = s.startswith('-')
        ent, _, dec = s.lstrip('-').partition('.')
        s = ('-' if neg else '') + f'{int(ent):,}' + ('.' + dec if dec else '')
    return s


pfx.fmt_nombre = _fmt_nombre


def _ts(v):
    return v.timestamp() if isinstance(v, datetime) else pfx.nombre(v)


class RT(pfx.Runtime):
    """Runtime pfx + ce que la couche de A et l'écran de B emploient (repris de l'essai de C et de T21 B)."""

    def __init__(s, *a, **k):
        super().__init__(*a, **k)
        s.effets = set()
        vides = set(re.findall(r'^([A-Za-z]\w*)\([^)]*\)\s*:\s*Void\s*=', a[0], re.M))
        for nom, (params, corps) in list(s.udf.items()):
            c = corps.strip()
            if nom in vides and c.startswith('{') and c.endswith('}'):
                s.udf[nom] = (params, c[1:-1].strip().rstrip(';'))
                s.effets.add(nom)
        dyn = {n for n, src in s.blocs.items() if re.search(r'\b(g[A-Z]\w*|col[A-Z]\w*|loc[A-Z]\w*|Now|Today)\b', src)}
        while True:
            plus = {n for n, src in s.blocs.items() if n not in dyn and any(re.search(rf'\b{d}\b', src) for d in dyn)}
            if not plus:
                break
            dyn |= plus
        s.dyn = dyn
        s.navs = []

    def invalide(s):
        for n in s.dyn:
            s.nommees.pop(n, None)

    def membre(s, o, m):
        if isinstance(o, pfx.Proxy) and o.ctl is not None and o.ctl.galerie and o.ctl.variant == 'Horizontal':
            if m == 'TemplateWidth':
                return s.prop(o.ctl, 'TemplateSize', o.item)
            if m == 'TemplateHeight':
                return s.prop(o.ctl, 'Height', o.item)
        return super().membre(o, m)

    def appel(s, f, args, cx):
        E = lambda a, c=cx: s.eval(a, c)  # noqa: E731
        if f in s.effets:
            params, corps = s.udf[f]
            vals = [E(a) for a in args]
            r = s.eval(pfx.analyse(corps), pfx.Ctx(s, None, None, [dict(zip(params, vals))], True))
            s.invalide()
            return r
        if f in ('Min', 'Max') and len(args) == 2:
            t = s.eval(args[0][1], cx) if args[0][0] == 'as' else E(args[0])
            if isinstance(t, (list, pfx.Liste)):
                t = t.lire() if isinstance(t, pfx.Liste) else t
                nom = args[0][2] if args[0][0] == 'as' else None
                vals = [s.eval(args[1], c2) for r, c2 in s._par_ligne(t, nom, cx)]
                vals = [v for v in vals if v is not None and v != '']
                return (min if f == 'Min' else max)(vals, key=_ts) if vals else None
        if f == 'ShowColumns':
            src = E(args[0])
            t = src.lire() if isinstance(src, pfx.Liste) else pfx.table_de(src)
            cols = [a[1] for a in args[1:]]
            out = []
            for r in t:
                for c in cols:
                    if c not in r:
                        raise pfx.Err(f"La colonne « {c} » n'existe pas dans la source")
                out.append({c: r[c] for c in cols})
            return out
        if f == 'GroupBy':
            t = pfx.table_de(E(args[0]))
            cols = [a[1] for a in args[1:-1]]
            grp = args[-1][1]
            ordre, gr = [], {}
            for r in t:
                k = tuple(pfx.texte(r.get(c)) if not isinstance(r.get(c), (int, float)) else r.get(c) for c in cols)
                if k not in gr:
                    gr[k] = {**{c: r.get(c) for c in cols}, grp: []}
                    ordre.append(k)
                gr[k][grp].append({c: v for c, v in r.items() if c not in cols})
            return [gr[k] for k in ordre]
        if f == 'Ungroup':
            if args[1][0] == 'str':
                raise pfx.Err('Ungroup : la colonne doit être un identificateur (refusé par Studio)')
            return [dict(x) for g in pfx.table_de(E(args[0])) for x in pfx.table_de(g[args[1][1]])]
        if f == 'DropColumns':
            cols = {a[1] for a in args[1:]}
            return [{k: v for k, v in r.items() if k not in cols} for r in pfx.table_de(E(args[0]))]
        if f == 'Concurrent':
            for a in args:
                E(a)
            return True
        if f in ('Trace', 'SetFocus'):
            return True
        if f == 'Navigate':
            v = [E(a) for a in args]
            s.nav.append(str(v[0]))
            s.navs.append((str(v[0]), v[2] if len(v) > 2 else None))
            return True
        r = super().appel(f, args, cx)
        if f in ('Set', 'UpdateContext', 'ClearCollect', 'Collect', 'Clear', 'Patch', 'UpdateIf', 'RemoveIf'):
            s.invalide()
        return r

    def fn_simple(s, f, v):
        if f == 'Today':
            m = s.maintenant
            return datetime(m.year, m.month, m.day)
        if f == 'DateAdd':
            d, n = v[0], pfx.nombre(v[1])
            u = str(v[2]) if len(v) > 2 else 'TimeUnit.Days'
            if d is None:
                return None
            for k, p in {'Milliseconds': timedelta(milliseconds=1), 'Seconds': timedelta(seconds=1), 'Minutes': timedelta(minutes=1),
                         'Hours': timedelta(hours=1), 'Days': timedelta(days=1)}.items():
                if u.endswith(k):
                    return d + n * p
            raise pfx.Err(f'DateAdd : unité {u}')
        if f == 'DateDiff':
            a, b = v[0], v[1]
            u = str(v[2]) if len(v) > 2 else 'TimeUnit.Days'
            if a is None or b is None:
                return None
            if u.endswith('Days'):
                return float((b.date() - a.date()).days)
            sec = (b - a).total_seconds()
            for k, d in {'Milliseconds': 0.001, 'Seconds': 1, 'Minutes': 60, 'Hours': 3600}.items():
                if u.endswith(k):
                    return float(int(sec / d))
            raise pfx.Err(f'DateDiff : unité {u}')
        if f in ('Year', 'Month', 'Day', 'Hour', 'Minute'):
            return None if v[0] is None else float(getattr(v[0], f.lower()))
        if f == 'Date':
            return datetime(int(pfx.nombre(v[0])), int(pfx.nombre(v[1])), int(pfx.nombre(v[2])))
        if f == 'DateTime':
            return datetime(*(int(pfx.nombre(x)) for x in v[:6]))
        if f == 'IsToday':
            return v[0] is not None and v[0].date() == s.maintenant.date()
        return super().fn_simple(f, v)


# ====================================================================== données
COLS = ['Locaux existants', 'Surface renseignée (m²)', 'Locaux avec surface', 'Champs renseignés', 'Champs applicables', 'Amiante Oui',
        'Amiante renseigné', 'Produits dangereux Oui', 'Produits dangereux renseigné', 'RX Oui', 'RX renseigné', 'Locaux RF']


def lignes_bu(calc=CALC, jamais=False, sans_date=()):
    out, i = [], 0
    for l in open(f'{NORAH}/rounds/T23/data/bu_par_bloc.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        pole, site, bloc, k, vals = l.strip().split('|')
        v = [float(x) for x in vals.split(',')]
        for j in range(int(k)):
            i += 1
            et = f'N{j:02d}'
            r = {'ID': float(i), 'Title': f'{site}/{bloc}/{et}', 'Pôle': pole, 'Site': site, 'Bloc': bloc, 'Etage': et}
            for c, x in zip(COLS, v):
                r[c] = None if jamais else (x if j == 0 else 0.0)      # jamais calculé : colonnes MIHA_* vides
            r['Totaux calculés le'] = None if jamais else calc
            if r['Title'] in sans_date:                               # étage jamais calculé (simulation) : colonnes MIHA_* vides
                r.update({c: None for c in COLS}, **{'Totaux calculés le': None})
            out.append(r)
    assert len(out) == 402 and (jamais or sans_date or sum(r['Locaux existants'] for r in out) == 10419)
    return out


def journal_essai():
    """Les 4 lignes d'ESSAI de « MIHA - Journal des locaux » de A (rounds/T23/A/essai_t23a.py, journal_simule), recopiées : une avant
    le calcul, trois après (dont un changement d'amiante sur le local de test CHJ/A/N00/001). Le journal réel est vide."""
    q = lambda t, ch, av, ap, le: {'ID': 0.0, 'Title': t, 'LocalID': 1.0, 'Site': t.split('/')[0], 'Champ': ch, 'Avant': av, 'Apres': ap,  # noqa: E731
                                   'Motif': 'essai', 'Origine': 'Modification', 'Créé': le, 'Créé par': {'DisplayName': 'Essai', 'Email': ''}}
    return [q('CHJ/A/N00/001', 'Service', 'x', 'y', datetime(2026, 12, 9, 22, 0)), q('CHJ/A/N00/001', 'Service', 'x', 'y', datetime(2026, 12, 10, 8, 0)),
            q('CHJ/A/N00/001', 'Amiante', 'Non', 'Oui', datetime(2026, 12, 10, 8, 1)), q('CHJ/B/N01/004', 'Nom du local', '', 'Bureau', datetime(2026, 12, 10, 9, 0))]


NOMS = {'CHJ': ('Jolimont', 'La Louvière'), 'CHN': ('Nivelles', 'Nivelles'), 'CHT': ('Tubize', 'Tubize'), 'CHL': ('Lobbes', 'Lobbes'),
        'CHW': ('Warquignies', 'Boussu'), 'CON': ('Constantinople', 'Mons'), 'KEN': ('Kennedy', 'Mons'), 'HDN': ('Hôtel du Nord', 'Lobbes'),
        'REG': ('Régie', 'Mons'), 'PER': ('Péronnes', 'La Louvière')}


def sites():
    """Liste des sites du relevé du 8/12 (DONNEES_REELLES.md) ; ID simulés ; pôle 7 : 55 lignes simulées."""
    t = open(f'{NORAH}/rounds/DONNEES_REELLES.md', encoding='utf-8').read()
    out, i = [], 0
    for pole, ligne in re.findall(r'^\s+- (PO\d|HEL) \(\d+[^)]*\) : (.*)$', t, re.M):
        if pole == 'PO7':
            codes = [(f'PO7-{n}', '') for n in range(1, 56)]
        elif pole == 'PO5':
            codes = [('REG', ''), ('PER', ''), ('DIR', '')]
        else:
            codes = re.findall(r'\b([A-Z]{2,4})\b(\*)?', ligne)
        for code, inactif in codes:
            i += 1
            nom, ville = NOMS.get(code, (None, None))
            out.append({'ID': float(i), 'Nom': code, 'Title': code, 'Pôle': {'Value': pole}, 'Statut': {'Value': 'Inactif' if inactif else 'Actif'},
                        'nom complèt': nom, 'ville': ville})
    return out


def poles():
    t = open(f'{NORAH}/rounds/DONNEES_REELLES.md', encoding='utf-8').read()
    m = re.search(r'Pôles : (.*?)\.\n', t)
    return [{'Title': a, 'Description': b.strip()} for a, b in re.findall(r'(PO\d|HEL) ([^,]+)', m.group(1))]


# ====================================================================== génération (v10 + A + B)
def genere():
    A = _charge('t23_a_rendu', f'{NORAH}/rounds/T23/A/t23_a.py')
    B = _charge('t23_b_rendu', os.path.join(ICI, 't23_b.py'))
    en = open(f'{NORAH}/v10/App.Formulas.en.pfx', encoding='utf-8').read()
    en = B.formules(A.formules(en))
    pole = open(f'{NORAH}/v10/screens/Scr_Pole.yaml', encoding='utf-8').read()
    if hasattr(A, 'ecran'):
        pole = A.ecran('Scr_Pole', pole)
    pole = B.ecran('Scr_Pole', pole)
    ecrs = {'Scr_Pole': pole}
    for nom, y in B.nouveaux():
        ecrs[nom] = y
    return en, ecrs, A, B


# ====================================================================== rendu HTML -> PNG (repris de rounds/T21/B/essai_b.py)
POIDS = {'FontWeight.Semibold': 600, 'FontWeight.Bold': 700, 'FontWeight.Normal': 400, 'FontWeight.Lighter': 300}


def largeur(t, taille, gras=False):
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


class Rendu:
    def __init__(s, rt, defile=None):
        s.rt = rt
        s.debords = []
        s.defile = defile or {}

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
                if dy > h + pas or dx > w + pas:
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
        net = txt.replace(' ', ' ')
        if net and not wrap and largeur(net, size, poids >= 600) > dispo + 1:
            s.debords.append((c.nom, net[:70], f'{largeur(net, size, poids >= 600)} > {dispo:.0f} px'))
        if net and wrap and 'Overflow.Scroll' not in str(s.p(c, 'Overflow', item, '')):
            lignes = 0
            for par in net.split('\n'):
                n, cur = 1, ''
                for mot in par.split(' '):
                    e = (cur + ' ' + mot).strip()
                    if cur and largeur(e, size, poids >= 600) > dispo:
                        n, cur = n + 1, mot
                    else:
                        cur = e
                lignes += n
            if lignes * taille * 1.22 > h - pad['Top'] - pad['Bottom'] + 3 and lignes > 1:
                s.debords.append((c.nom, net[:70], f'{lignes} lignes dans {h - pad["Top"] - pad["Bottom"]:.0f} px'))
        va = {'VerticalAlign.Top': 'flex-start', 'VerticalAlign.Bottom': 'flex-end'}.get(str(s.p(c, 'VerticalAlign', item, '')), 'center')
        al = {'Align.Right': 'right', 'Align.Center': 'center'}.get(str(s.p(c, 'Align', item, '')), 'left')
        deco = 'underline' if pfx.vrai(s.p(c, 'Underline', item, False)) else 'none'
        it = 'font-style:italic;' if pfx.vrai(s.p(c, 'Italic', item, False)) else ''
        blanc = 'pre-line' if wrap else 'pre'
        defile = 'overflow-y:auto;' if 'Overflow.Scroll' in str(s.p(c, 'Overflow', item, '')) else 'overflow:hidden;'
        return (f'<div style="{base}{fond}{bord}display:flex;align-items:{va};padding:{pad["Top"]}px {pad["Right"]}px {pad["Bottom"]}px {pad["Left"]}px;'
                f'{defile}color:{s.p(c, "Color", item) or "#000"};font-size:{taille:.2f}px;font-weight:{poids};{it}'
                f'text-decoration:{deco};line-height:1.22">'
                f'<span data-n="{c.nom}" data-w="{1 if wrap else 0}" style="display:block;width:100%;text-align:{al};white-space:{blanc};'
                f'overflow:hidden;text-overflow:ellipsis">'
                f'{html.escape(txt)}</span></div>')

    def page(s, ecran):
        e = s.rt.ecrans[ecran]
        out = []
        for c in e.enfants:
            s.ctl(c, None, out)
        fond = s.rt.prop(e, 'Fill') if 'Fill' in e.props else '#000'
        return ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;width:1366px;height:768px;position:relative;'
                f'overflow:hidden;background:{fond};font-family:Inter,"Segoe UI",sans-serif}}</style></head><body>' + ''.join(out) + '</body></html>')


# ====================================================================== états
class Etat:
    def __init__(s, en, ecrs, sombre=True, lignes=None, maintenant=MAINTENANT, panne=False, jamais=False, journal=False, sans_date=()):
        s.bu = pfx.Liste('Helora - Business Units', lignes if lignes is not None else lignes_bu(jamais=jamais, sans_date=sans_date))
        s.bu.panne_lecture = 'Délai d\'attente dépassé (simulation)' if panne else None
        s.jour = pfx.Liste('MIHA - Journal des locaux', journal_essai() if journal else [])
        vides = [pfx.Liste(n, []) for n in ('MIHA - Index de recherche', 'HEL-ISE')]
        s.rt = RT(en, list(ecrs.values()), [s.bu, s.jour] + vides, maintenant=maintenant)
        rt = s.rt
        rt.glob.update({'gSombre': sombre, 'gPal': rt.nommee('PalSombre' if sombre else 'PalClair'), 'gAnim': True, 'gRail': False, 'gMsg': '',
                        'gCharge': '', 'gNav': rt.formule('NavVide()'), 'gDlgMetier': None, 'gRech': None})
        rt.cols['colRech'] = []
        rt.cols['colSites'] = sites()
        rt.cols['colPoles'] = poles()
        rt.cols['colBU'] = [dict(l) for l in s.bu.lignes]          # la garde lit la liste entière (Scr_Garde : ClearCollect(colBU, …))

    def ouvre(s, ecran):
        e = s.rt.ecrans[ecran]
        s.rt.loc = {}
        s.rt.eval(pfx.analyse(e.props['OnVisible'][1:]), pfx.Ctx(s.rt, comport=True))
        s.rt.invalide()
        return s

    def f(s, src):
        r = s.rt.formule(src, comport=True)
        s.rt.invalide()
        return r

    def clic(s, nom, item=None):
        s.rt.execute(s.rt.ctls[nom], 'OnSelect', item)
        s.rt.invalide()

    def ligne(s, gal, **cond):
        for it in s.rt.items(s.rt.ctls[gal]):
            if all(pfx.egal(it.get(k), v) for k, v in cond.items()):
                return it
        raise KeyError((gal, cond))


def site(E, code, vue=None):
    E.clic('ltb_btnTot')
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site=code)) if code in [r['Site'] for r in E.rt.items(E.rt.ctls['ltb_galSites'])] else \
        E.clic('ltb_btnVide', E.ligne('ltb_galSans', Site=code))
    if vue:
        E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle=vue))


J11 = datetime(2026, 12, 11, 8, 15)
ETATS = [  # (fichier, écran, options, actions) ; tour 4 : toutes les maquettes du panneau bougent (bande des chiffres de 74 px)
    ('v4_B1_groupe_sites_sombre.png', 'Scr_LocauxTB', {}, []),
    ('v4_B1b_groupe_sites_clair.png', 'Scr_LocauxTB', {'sombre': False}, []),
    ('v4_B2_groupe_risques_sombre.png', 'Scr_LocauxTB', {}, [('vue', 'risques')]),
    ('v4_B2b_groupe_risques_clair.png', 'Scr_LocauxTB', {'sombre': False}, [('vue', 'risques')]),
    ('v4_B3_jolimont_blocs_sombre.png', 'Scr_LocauxTB', {}, [('site', 'CHJ')]),
    ('v4_B3b_jolimont_blocs_clair.png', 'Scr_LocauxTB', {'sombre': False}, [('site', 'CHJ')]),
    ('v4_B4_constantinople_blocs_sombre.png', 'Scr_LocauxTB', {}, [('site', 'CON')]),
    ('v4_B5_jolimont_risques_sombre.png', 'Scr_LocauxTB', {}, [('site', 'CHJ', 'risques')]),
    ('v4_B5b_constantinople_risques_clair.png', 'Scr_LocauxTB', {'sombre': False}, [('site', 'CON', 'risques')]),
    ('v4_B6_groupe_a_corriger_sombre.png', 'Scr_LocauxTB', {}, [('vue', 'corriger')]),
    ('v4_B6b_constantinople_a_corriger_clair.png', 'Scr_LocauxTB', {'sombre': False}, [('site', 'CON', 'corriger')]),
    ('v4_B7_kennedy_blocs_clair.png', 'Scr_LocauxTB', {'sombre': False}, [('site', 'KEN')]),
    ('v4_B8_site_sans_local_bui_sombre.png', 'Scr_LocauxTB', {}, [('sans',), ('site', 'BUI')]),
    ('v4_B9_donnees_a_verifier_sombre.png', 'Scr_LocauxTB', {}, [('clic', 'ltb_btnVerifier')]),
    ('v4_B10_methode_clair.png', 'Scr_LocauxTB', {'sombre': False}, [('clic', 'ltb_btnMethode')]),
    # index de recherche : pas de copie réelle dans le dépôt ; l'état rendu est celui d'avant la lecture (aucun chiffre inventé)
    ('v4_B11_jolimont_services_avant_lecture_sombre.png', 'Scr_LocauxTB', {}, [('site', 'CHJ'), ('vue_sans_lire', 'services')]),
    # journal des locaux : les 4 lignes d'essai de A (le journal réel est vide), lues à l'ouverture
    ('v4_B12_groupe_changements_journal_essai_clair.png', 'Scr_LocauxTB', {'sombre': False, 'journal': True,
                                                                           'maintenant': datetime(2026, 12, 10, 9, 30)}, [('vue', 'changements')]),
    ('v4_B13_calcul_de_la_nuit_manquant_sombre.png', 'Scr_LocauxTB', {'maintenant': J11}, [('vue', 'risques')]),
    ('v4_B14_lecture_impossible_sombre.png', 'Scr_LocauxTB', {'panne': True}, []),
    ('v4_B14b_jamais_calcule_clair.png', 'Scr_LocauxTB', {'sombre': False, 'jamais': True}, []),
    ('v4_B15_point_entree_choix_du_pole_sombre.png', 'Scr_Pole', {}, []),
    ('v4_B15b_point_entree_calcul_manquant_clair.png', 'Scr_Pole', {'sombre': False, 'maintenant': J11}, []),
    # nouveaux du tour 4
    ('v4_B16_groupe_amiante_etages_repartition_simulee_sombre.png', 'Scr_LocauxTB', {}, [('vue', 'risques'), ('risque', 'amiante')]),
    ('v4_B16b_constantinople_protection_incendie_etages_repartition_simulee_clair.png', 'Scr_LocauxTB', {'sombre': False},
     [('site', 'CON', 'risques'), ('risque', 'rf')]),
    ('v4_B17_relecture_impossible_chiffres_gardes_clair.png', 'Scr_LocauxTB', {'sombre': False},
     [('site', 'CHJ'), ('relire_panne', datetime(2026, 12, 10, 4, 50))]),
    ('v4_B18_lecture_de_la_veille_a_relire_sombre.png', 'Scr_LocauxTB', {}, [('avance', J11)]),
    ('v4_B19_jolimont_risques_journal_essai_sombre.png', 'Scr_LocauxTB', {'journal': True, 'maintenant': datetime(2026, 12, 10, 9, 30)},
     [('site', 'CHJ', 'risques')]),
    ('v4_B20_jolimont_bloc_A_sans_date_simule_clair.png', 'Scr_LocauxTB', {'sombre': False, 'sans_date': ('CHJ/A/N00',)}, [('site', 'CHJ')]),
]


def joue(E, actions):
    for a in actions:
        if a[0] == 'vue':
            E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle=a[1]))
        elif a[0] == 'site':
            site(E, a[1], a[2] if len(a) > 2 else None)
        elif a[0] == 'vue_sans_lire':
            E.rt.glob['gLocNav'] = {**E.rt.glob['gLocNav'], 'Vue': a[1]}
            E.rt.invalide()
        elif a[0] == 'sans':
            E.clic('ltb_btnSans')
        elif a[0] == 'clic':
            E.clic(a[1])
        elif a[0] == 'risque':                               # clic sur une ligne de risque : ses étages (M1-R6)
            E.clic('ltb_btnRisq', E.ligne('ltb_galRisq', Cle=a[1]))
        elif a[0] == 'relire_panne':                         # relecture en échec après une lecture réussie : chiffres gardés (A, gLocGarde)
            E.bu.panne_lecture = 'Délai d\'attente dépassé (simulation)'
            E.rt.maintenant = a[1]
            E.clic('ltb_btnRelire')
        elif a[0] == 'avance':                               # l'écran reste ouvert, sans relecture (M1-R3 : lecture de la veille)
            E.rt.maintenant = a[1]
            E.rt.invalide()


def main():
    from playwright.sync_api import sync_playwright
    en, ecrs, A, B = genere()
    faits, debords = [], {}
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page(viewport={'width': W, 'height': H})
        for fichier, ecran, opts, actions in ETATS:
            E = Etat(en, ecrs, **opts)
            if ecran == 'Scr_Pole':
                E.rt.glob['gNav'] = E.f('Patch(NavVide(), {Metier: "locaux"})')
                E.ouvre('Scr_LocauxTB')                      # totaux déjà lus : la tuile montre ses chiffres
                E.ouvre('Scr_Pole')
            else:
                E.ouvre(ecran)
            joue(E, actions)
            R = Rendu(E.rt)
            pg.set_content(R.page(ecran))
            pg.wait_for_timeout(1800 if ecran == 'Scr_Pole' else 250)      # pictogrammes des pôles : tracé animé (1,5 s)
            pg.screenshot(path=os.path.join(ICI, fichier))
            faits.append(fichier)
            coupes = pg.evaluate(MESURE)
            debords[fichier] = {'estimes': R.debords, 'coupes': coupes}
            print(fichier, 'coupés (mesure) :', len(coupes), '; estimés :', len(R.debords))
            for d in coupes[:8]:
                print('   ', d)
        nav.close()
    json.dump({'faits': faits, 'debordements': debords, 'regle': 'coupé = texte plus large (une ligne) ou plus haut (plusieurs lignes) que '
               'son étiquette, mesuré par Chromium avec Inter'}, open(os.path.join(ICI, 'preuves_rendu_v4.json'), 'w'), ensure_ascii=False, indent=1)


# texte coupé, mesuré dans la page (M2-P2) : une ligne : largeur du texte > largeur de l'étiquette ; plusieurs lignes : hauteur du texte >
# hauteur utile de l'étiquette. Seules les étiquettes visibles dans l'écran comptent (lignes de galerie sous le bord exclues).
MESURE = '''() => { const out = []; const H = 768, W = 1366;
  for (const s of document.querySelectorAll('span[data-n]')) {
    const d = s.parentElement, r = d.getBoundingClientRect();
    if (r.top >= H || r.left >= W || r.bottom <= 0) continue;
    let g = d.parentElement, cache = false;
    while (g && g !== document.body) { const cs = getComputedStyle(g); if (cs.overflow === 'hidden') { const gr = g.getBoundingClientRect();
      if (r.top >= gr.bottom - 1 || r.bottom <= gr.top + 1) { cache = true; break; } } g = g.parentElement; }
    if (cache || !s.textContent.trim()) continue;
    const sr = s.getBoundingClientRect();
    if (s.dataset.w === '0' && s.scrollWidth > s.clientWidth + 1) out.push([s.dataset.n, s.textContent.slice(0, 80), 'largeur ' + s.scrollWidth + ' > ' + s.clientWidth]);
    else if (s.dataset.w === '1' && d.style.overflowY !== 'auto' && (sr.bottom > r.bottom + 1 || sr.top < r.top - 1))
      out.push([s.dataset.n, s.textContent.slice(0, 80), 'hauteur ' + Math.round(sr.height) + ' > ' + Math.round(r.height)]);
  }
  return out; }'''


if __name__ == '__main__':
    main()
