"""MIHA, T23, table A, tour 3 : essai de la couche de calcul du tableau de bord « Locaux » (rounds/T23/A/t23_a.py).

0. Base : v10/App.Formulas.en.pfx lu (lecture seule) ; tools/miha_t21.formules() le redonne à l'identique (régénération en mémoire).
1. formules(v10) : section T23 A ajoutée ; App.Formulas en et fr écrits dans rounds/T23/A/ (jamais dans v10).
2. Syntaxe : tools/fxcheck.py et le check de tools/miha_t15.py sur App.Formulas (en, fr) et sur chaque définition de la section ;
   analyse complète de chaque définition par l'interpréteur (rounds/T20/B/pfx.py) ; tools/verif_studio.py sur l'App.Formulas produit.
3. Contrat : noms définis une fois et absents de v10 (App.Formulas et écrans), préfixes Loc / colLoc / gLoc, fonctions appelées connues,
   une lecture par source (BU dans LocCharger ; index et journal dans leurs fonctions, à la demande)
   (ShowColumns, aucun Filter ni LookUp sur la source), IfError à branches booléennes, leçons 2, 4, 7 ; CONTRAT.md cite tous les noms.
4. Aucun chiffre de données en dur : aucun nombre des données réelles (rounds/T23/data/bu_par_bloc.txt) dans la section, hors dates
   des constats et constante de la règle du flux (19).
5. Simulation : LocCharger() exécutée par l'interpréteur sur les 402 lignes reconstituées depuis bu_par_bloc.txt (une ligne par étage ;
   valeurs du bloc posées sur son premier étage, faute de valeurs par étage dans le fichier : seules les sommes et les comptes sont
   comparés) ; comparaison aux sommes du fichier, recalculées ici en Python sans aucune formule de MIHA (10 419 locaux, RF 449…) ;
   textes (table de vérité de M2, cellules de M1), défauts, phrases calculées, listes, fraîcheur ; états : calcul manquant, dates
   différentes, étage jamais calculé, rien de calculé, panne de lecture, lecture tronquée, liste vide, pseudo-bloc habité, Liste des
   sites absente, gLocNav déjà posé, relecture après erreur ; tuile du choix du pôle ; services (index) et changements
   (journal) sur des lignes d'essai SIMULÉES (index réel non exporté, journal réel vide).
Version 4 (tour 4) : bord de minuit, date lue en UTC, lecture de la veille (« relire »), LocOuvrir et LocRelire, gLocMs et Trace,
étage et bloc non calculés, rien de calculé (aucun nombre, aucun « sans local »), relecture en échec (chiffres gardés), réponses
« à confirmer » séparées, chantiers, étages hors pseudo-blocs, ville, doublon de la Liste des sites, journal entier, tuile.
Usage : python3 -B rounds/T23/A/essai_t23a.py     (doit finir par « Résultat : OK »)
Écrit seulement rounds/T23/A/App.Formulas.en.pfx et rounds/T23/A/App.Formulas.fr.pfx."""
import contextlib
import copy
import importlib.util
import io
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
NORAH = '/home/claude/norah'
V10 = f'{NORAH}/v10/App.Formulas.en.pfx'
DATA = f'{NORAH}/rounds/T23/data/bu_par_bloc.txt'
sys.path.insert(0, f'{NORAH}/tools')
sys.path.insert(0, ICI)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


ERR = []


def doit(c, m):
    if not c:
        ERR.append(m)
        print('  ÉCHEC :', m)
    return c


def egal(a, b, m):
    return doit(a == b, f'{m} : attendu {b!r}, obtenu {a!r}')


# ====================================================================== 0-1. base v10 et section
def genere():
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
    v10 = lit(V10)
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t21 as M21
        en_regen = M21.formules()
    doit(en_regen == v10, 'v10 : tools/miha_t21.formules() ne redonne pas v10/App.Formulas.en.pfx')
    import miha_t12 as T
    doit(T.to_fr(v10) == lit(f'{NORAH}/v10/App.Formulas.fr.pfx'), 'v10 : App.Formulas.fr différent de to_fr(en)')
    import t23_a as A
    en = A.formules(v10)
    fr = T.to_fr(en)
    doit(en.startswith(v10), 'la section doit être ajoutée à la fin, sans toucher au reste')
    doit(A.ecran('Scr_Pole', 'x') == 'x' and A.nouveaux() == [], 'A ne touche aucun écran')
    open(f'{ICI}/App.Formulas.en.pfx', 'w', encoding='utf-8').write(en)
    open(f'{ICI}/App.Formulas.fr.pfx', 'w', encoding='utf-8').write(fr)
    print(f'0-1. v10 régénéré à l\'identique ; section T23 A : {len(A.section())} caractères, {len(A.FX_NOMS)} noms ; '
          f'App.Formulas en {len(en)} / fr {len(fr)} écrits dans rounds/T23/A/')
    return dict(A=A, T=T, v10=v10, en=en, fr=fr)


def blocs(src):
    out = {}
    for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', src):
        b = '\n'.join(l for l in b.split('\n') if not l.lstrip().startswith('//')).strip()
        if b:
            out[re.match(r'([A-Za-z]\w*)', b).group(1)] = b
    return out


# ====================================================================== 2-4. syntaxe, contrat, nombres
def corps_de(b, corps):
    """Corps d'une définition, sans « ; » final ; accolades retirées pour une fonction de comportement (: Void)."""
    c = corps.strip().rstrip(';').strip()
    return c[1:-1] if re.match(r'\w+\([^)]*\)\s*:\s*Void\s*=', b) else c


INTEGRES = {  # fonctions Power Fx employées par la section (toutes existent dans Power Apps)
    'If', 'Switch', 'With', 'IfError', 'IsBlank', 'IsEmpty', 'Coalesce', 'Filter', 'LookUp', 'CountIf', 'CountRows', 'ForAll', 'Sum', 'Min',
    'Max', 'Concat', 'Distinct', 'Sort', 'GroupBy', 'Ungroup', 'Table', 'ShowColumns', 'Set', 'ClearCollect', 'Collect', 'Clear', 'Text',
    'Round', 'Substitute', 'Trim', 'Char', 'Blank', 'Date', 'DateTime', 'Year', 'Month', 'Day', 'Today', 'Now', 'Type', 'Match', 'Abs',
    'DateAdd', 'DateDiff', 'Patch', 'Trace'}


def statique(G, pfx):
    A, en, fr = G['A'], G['en'], G['fr']
    from fxcheck import check
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t15
    sec = A.section()
    B = blocs(sec)
    egal(check(en), 'ok', 'fxcheck App.Formulas en')
    egal(check(fr), 'ok', 'fxcheck App.Formulas fr')
    egal(miha_t15.check(en), 'ok', 'miha_t15.check App.Formulas en')
    ko = [n for n, b in B.items() if check(b) != 'ok' or miha_t15.check(b) != 'ok' or check(G['T'].to_fr(b)) != 'ok']
    egal(ko, [], 'définitions déséquilibrées')
    # analyse complète par l'interpréteur (corps de chaque définition)
    mal = []
    for n, b in B.items():
        corps = b.split(':=', 1)[1] if re.match(r'\w+\s*:=', b) else b.split('=', 1)[1]
        try:
            pfx.analyse(corps_de(b, corps))
        except SyntaxError as e:
            mal.append(f'{n} : {e}')
    egal(mal, [], 'définitions non analysables')
    r = subprocess.run([sys.executable, '-B', f'{NORAH}/tools/verif_studio.py', f'{ICI}/App.Formulas.en.pfx'], capture_output=True, text=True)
    doit(r.returncode == 0 and 'verif_studio : OK' in r.stdout, f'verif_studio : {r.stdout.strip()[-300:]}')
    print(f'2. syntaxe : fxcheck et miha_t15.check OK (en, fr, {len(B)} définitions) ; interpréteur : {len(B) - len(mal)}/{len(B)} analysées ; '
          f'verif_studio : {r.stdout.strip().splitlines()[-1]}')

    # ---- 3. contrat
    egal(sorted(B), sorted(A.FX_NOMS), 'noms de la section = FX_NOMS')
    egal(len(set(A.FX_NOMS)), len(A.FX_NOMS), 'noms en double')
    v10b = blocs(G['v10'])
    egal([n for n in A.FX_NOMS if n in v10b], [], 'noms déjà dans v10')
    doit(all(n.startswith(('Loc', 'TLoc')) for n in A.FX_NOMS), 'préfixe Loc / TLoc')
    doit(set(A.CONTRAT_B) <= set(A.FX_NOMS), f'contrat B non défini : {set(A.CONTRAT_B) - set(A.FX_NOMS)}')
    cols = set(re.findall(r'\bcol[A-Z]\w*', sec))
    egal(sorted(c for c in cols if not c.startswith('colLoc')), ['colSites'], 'collections hors colLoc* (lecture seule : colSites ; colBU plus lue, Studio 10/12)')
    egal(sorted(c for c in cols if c.startswith('colLoc')), sorted(A.COLLECTIONS), 'collections colLoc*')
    glob = set(re.findall(r'\bg[A-Z]\w*', sec))
    egal(sorted(glob), sorted(A.GLOBAUX), 'variables globales')
    appelees = set()
    for n, b in B.items():
        if re.match(r'\w+\s*:=', b):
            continue
        corps = b.split('=', 1)[1]
        appelees |= pfx.fonctions_appelees(corps_de(b, corps))
    inconnues = sorted(f for f in appelees if f not in INTEGRES and f not in B and f not in v10b)
    egal(inconnues, [], 'fonctions appelées inconnues')
    egal((sec.count(A.SOURCE), sec.count(A.IDX), sec.count(A.JOUR)), (1, 1, 1), 'chaque source lue à un seul endroit')
    doit(A.SOURCE in B['LocCharger'] and A.IDX in B['LocServicesCharger'] and A.JOUR in B['LocJournalCharger'], 'lectures dans les trois fonctions')
    doit(f"Filter({A.IDX}, Nature = \"Service\")" in sec and f"Sort({A.JOUR}, ID, SortOrder.Descending)" in sec,
         'index et journal : requêtes délégables (colonne indexée Nature ; tri sur ID, limite contrôlée)')
    import glob as _g
    ecr = ''.join(open(x, encoding='utf-8').read() for x in _g.glob(f'{NORAH}/v10/screens/*.yaml'))
    pris = [n for n in A.FX_NOMS + A.COLLECTIONS + A.GLOBAUX if re.search(rf'\b{n}\b', ecr)]
    egal(pris, [], 'noms déjà employés dans les écrans de v10 (gLoc y est un enregistrement de HEL-ISE : d\'où gLocNav)')
    doit(re.search(r"ClearCollect\(colLocSrc, 'Helora - Business Units'\)", sec) is not None, 'lecture de la source entière (noms d\'affichage, Studio 10/12)')
    doit(not re.search(r"(Filter|LookUp|Search|First)\('Helora - Business Units'", sec), 'aucune requête filtrée sur la source')
    nb_iferror = 0
    for nf in ('LocCharger', 'LocServicesCharger', 'LocJournalCharger'):
        ch = B[nf]
        for m in re.finditer(r'IfError\(', ch):
            i, d, q = m.end(), 1, False
            while d:
                c = ch[i]
                q = (not q) if c == '"' else q
                if not q:
                    d += c == '('
                    d -= c == ')'
                i += 1
            corps = ch[m.end():i - 1]
            nb_iferror += 1
            doit(re.search(r'; true, ', corps) and corps.rstrip().endswith('false'), f'{nf} : IfError à branches true / false')
    egal(nb_iferror, 4, 'IfError des trois lectures')
    for nf in ('LocUnifChamps', 'LocFluxPeriodeHeures', 'LocFluxMargeMinutes', 'LocRelireMinutes', 'LocChampsFixes'):
        egal(len(re.findall(rf'^{nf} = \d+;', sec, re.M)), 1, f'constante {nf} définie une fois')
    doit('PROVISOIRE, à confirmer par Anand' in sec, 'la marge du flux est dite provisoire dans App.Formulas')
    doit('Sequence(CountRows' not in sec, 'leçon 7 : pas de ForAll(Sequence(CountRows(…)), Index(…))')
    ung = []

    def parc(n):
        if isinstance(n, tuple):
            if n and n[0] == 'call' and n[1] == 'Ungroup':
                ung.append(n[2][1][0])
            for x in n[1:]:
                parc(x)
        elif isinstance(n, list):
            for x in n:
                parc(x)
    for n, b in B.items():
        if not re.match(r'\w+\s*:=', b):
            parc(pfx.analyse(corps_de(b, b.split('=', 1)[1])))
    doit(ung and set(ung) == {'id'}, f'leçon 2 : Ungroup avec identificateur ({ung})')
    doit(all(1 <= int(x) <= 255 for x in re.findall(r'\bChar\((\d+)\)', sec)), 'leçon 4 : Char 1..255')
    contrat = open(f'{ICI}/CONTRAT.md', encoding='utf-8').read()
    absents = [n for n in A.CONTRAT_B + A.COLLECTIONS[1:] + A.GLOBAUX if n not in contrat]
    egal(absents, [], 'noms absents de CONTRAT.md')
    print(f'3. contrat : {len(A.FX_NOMS)} noms, {len(A.CONTRAT_B)} pour B ; {len(A.COLLECTIONS)} collections, {len(A.GLOBAUX)} variables ; '
          f'{len(appelees)} fonctions appelées, toutes connues ; une lecture (ShowColumns) ; IfError, leçons 2, 4, 7 : OK')

    # ---- 4. aucun nombre des données
    donnees = set()
    for l in open(DATA, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        *_, n, v = l.strip().split('|')
        for x in [n] + v.split(','):
            if float(x) >= 10:
                donnees.add(x)
    somme = sommes_fichier()
    for k, v in somme['groupe'].items():
        donnees.add(str(round(v, 1)).rstrip('0').rstrip('.'))
    donnees |= {'10419', '10421', '112538', '112539', '4573', '3171', '402', '114', '88', '46', '17', '26', '24', '103', '2246', '167116',
                '9970', '10385', '10036', '1038'}
    lit = lambda x: {y.strip() for y in re.findall(r'(?<![\w.])\d[\d ]*(?:[.,]\d+)?(?![\w])', x)}  # noqa: E731
    sec_sans_comm = re.sub(r'^//.*$', '', sec, flags=re.M)      # les commentaires ne sont pas des formules
    # dates des constats et identifiants cités (« CHJ/PKG/S-2 », « Compacteur 1 ») retirés : ce ne sont pas des mesures
    propre = re.sub(r'DateTime\(2026, 12, \d+, \d+, \d+, \d+\)', 'DATE', sec_sans_comm)
    propre = re.sub(r'\d{2}/12/2026 à \d{2} h \d{2}|\d{2}/12/2026|\d{2} h \d{2}', 'DATE', propre)
    propre = propre.replace('CHJ/PKG/S-2', 'IDENT').replace('Compacteur 1', 'IDENT').replace('ID 59007 à 59388', 'IDENT').replace('ID 59004', 'IDENT').replace('ID 59006', 'IDENT')
    # constantes nommées (une seule définition chacune, commentée dans t23_a.py) : règle du flux, période et marge du flux, relecture
    propre = re.sub(r'Ordre: \d+|LocDefaut\(\d+,|Char\(160\)|LocChampsFixes = 19;|LocUnifChamps = 2;|LocFluxPeriodeHeures = 24;|'
                    r'LocFluxMargeMinutes = 30;|LocRelireMinutes = 10;', 'CODE', propre)
    trouves = sorted(lit(propre) & {d for d in donnees if float(d.replace(',', '.')) >= 13})
    egal(trouves, [], 'nombres des données réelles (13 et plus) dans la section')
    # tous les autres nombres écrits sont des constantes de code : 0 et 1, rangs (Ordre, LocDefaut), Char(160), seuils d'affichage
    # de la règle v2 (100, 0.1, « 0,1 », « 99,9 », format « 0.0 »), règle du flux (19)
    reste = sorted(lit(propre) - {'0', '1', '100', '0.1', '0,1', '99,9', '0.0'})
    egal(reste, [], 'nombres écrits hors constantes de code')
    print(f'4. aucun des {len(donnees)} nombres des données dans la section ; nombres écrits : 0, 1, rangs, Char(160), seuils de la règle '
          f'v2 (100, 0,1, 99,9), règle du flux (19), dates des constats : {"OK" if not trouves and not reste else (trouves, reste)}')


# ====================================================================== données réelles (fichier) et fixture des 402 lignes
CLES = ['N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF']


def lire_fichier():
    L = []
    for l in open(DATA, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        p, s, b, n, v = l.strip().split('|')
        L.append((p, s, b, int(n), dict(zip(CLES, (float(x) for x in v.split(','))))))
    return L


def sommes_fichier():
    """Sommes par bloc, site, pôle, groupe : calculées ici, sans aucune formule de MIHA."""
    out = {'bloc': {}, 'site': {}, 'pole': {}, 'groupe': dict.fromkeys(CLES, 0.0)}
    for p, s, b, n, v in lire_fichier():
        out['bloc'][(s, b)] = dict(v, NbEtages=n)
        for niv, k in (('site', s), ('pole', p)):
            d = out[niv].setdefault(k, dict.fromkeys(CLES, 0.0))
            for c in CLES:
                d[c] += v[c]
        for c in CLES:
            out['groupe'][c] += v[c]
    return out


def _plage(bas, haut, extra=()):
    et = [f'S-{-r}' if r < 0 else f'N{r:02d}' for r in range(bas, haut + 1)]
    return sorted(et + list(extra), key=lambda e: (-int(e[2:]) if e.startswith('S-') else int(e[1:3]) + (0.5 if e.endswith('b') else 0)))


# étages réels connus (rounds/DONNEES_REELLES.md, Business Units lues le 8/12) ; utilisés seulement si leur nombre est celui du fichier
PLAGES = {('CHJ', 'A'): (-3, 8), ('CHJ', 'B'): (-3, 8), ('CHJ', 'G'): (-3, 6), ('CHJ', 'H'): (-3, 3), ('CHJ', 'N'): (-2, 4, ('N01b', 'N02b')),
          ('CHJ', 'D'): (-2, 4), ('CHJ', 'E'): (-1, 4), ('CHJ', 'C'): (-1, 3), ('CHJ', 'CH'): (-1, 3), ('CHJ', 'AdG'): (-2, 2),
          ('CHJ', 'CR'): (-1, 2), ('CHJ', 'Add'): (-2, 1), ('CHJ', 'CU'): (-2, 1), ('CHJ', 'EC'): (-2, 1), ('CHJ', 'EBT'): (-3, 1),
          ('CHJ', 'T'): (-3, 1), ('CHJ', 'V'): (-1, 1), ('CHJ', 'F'): (-3, 0), ('CHJ', 'EG'): (-1, 0), ('CHJ', 'S'): (0, 0), ('CHJ', 'M'): (-3, -3),
          ('CHJ', 'P'): (-1, -1), ('CHJ', 'ZL'): (-2, -2), ('CHN', 'A'): (-1, 5), ('CHN', 'B'): (-1, 5), ('CHN', 'C'): (-1, 2), ('CHN', 'CEP'): (0, 0),
          ('CHN', 'D'): (-1, 2), ('CHN', 'E'): (0, 1), ('CHN', 'F'): (-2, 4), ('CHN', 'S'): (-1, 2), ('CHN', 'PKG'): (-1, -1), ('KEN', 'AB'): (0, 0),
          ('KEN', 'A'): (-1, 6), ('KEN', 'B'): (-1, 7), ('KEN', 'C'): (-1, 6), ('KEN', 'D'): (-2, 7), ('KEN', 'F'): (-2, 3), ('KEN', 'G'): (-1, 3),
          ('KEN', 'H'): (-1, 4), ('KEN', 'L'): (-1, 0), ('KEN', 'P'): (-1, -1), ('KEN', 'Q'): (-1, -1), ('KEN', 'R'): (-1, -1), ('KEN', 'U'): (-1, 0),
          ('CHL', 'A'): (0, 5), ('CHL', 'B'): (0, 3), ('CHL', 'C'): (0, 3), ('CHL', 'D'): (0, 5), ('CHL', 'E'): (0, 0), ('CHL', 'SU'): (0, 0),
          ('CHL', 'T'): (0, 1), ('CHL', 'ADL'): (-1, 0), ('CHW', 'A'): (-2, 2), ('CHW', 'B'): (-1, 4), ('CHW', 'C'): (-2, 3), ('CHW', 'D'): (-1, 2),
          ('CON', 'A'): (0, 3), ('CON', 'P'): (-1, 3), ('CON', 'T'): (-1, 8), ('CHT', 'T'): (-1, 5), ('CHT', 'E'): (0, 0), ('HDN', 'A'): (-2, 1)}
CALC = datetime(2026, 12, 10, 0, 0, 15)     # 2026-12-09T23:00:15Z, affiché par Power Apps en heure de Bruxelles (UTC+1 en décembre)


def fixture():
    """402 lignes « Helora - Business Units » (noms d'affichage) ; étages réels quand le nombre concorde, sinon codes « E1… » (illisibles)."""
    lignes, i, reels = [], 0, 0
    for p, s, b, n, v in lire_fichier():
        pl = PLAGES.get((s, b))
        et = _plage(pl[0], pl[1], pl[2] if len(pl) > 2 else ()) if pl else []
        if len(et) != n:
            et = [f'E{k}' for k in range(1, n + 1)]
        else:
            reels += n
        for k, e in enumerate(et):
            i += 1
            val = v if k == 0 else dict.fromkeys(CLES, 0.0)
            lignes.append({'ID': float(i), 'Title': f'{s}/{b}/{e}', 'Pôle': p, 'Site': s, 'Bloc': b, 'Etage': e,
                           'Locaux existants': val['N'], 'Surface renseignée (m²)': val['M2'], 'Locaux avec surface': val['NSurf'],
                           'Champs renseignés': val['CR'], 'Champs applicables': val['CA'], 'Amiante Oui': val['AmO'],
                           'Amiante renseigné': val['AmR'], 'Produits dangereux Oui': val['PdO'], 'Produits dangereux renseigné': val['PdR'],
                           'RX Oui': val['RxO'], 'RX renseigné': val['RxR'], 'Locaux RF': val['RF'], 'Totaux calculés le': CALC,
                           'Modifié': CALC})
    return lignes, reels


def sites_fixture():
    """« Liste des sites » réduite (rounds/DONNEES_REELLES.md, lue le 8/12) : noms courts du pôle 1 connus ; ailleurs le code ; les 55 sites
    du pôle 7 et les codes du pôle 6 ne servent qu'au compte des sites actifs (codes du pôle 7 non relevés : « PO7-n », essai seulement)."""
    noms = {'CHJ': 'Jolimont', 'CHN': 'Nivelles', 'CHT': 'Tubize', 'CHL': 'Lobbes', 'CHW': 'Warquignies', 'CON': 'Constantinople',
            'KEN': 'Kennedy', 'HDN': 'Hôtel du Nord'}
    villes = {'CHJ': 'La Louvière', 'CHN': 'Nivelles', 'CHT': 'Tubize', 'CHL': 'Lobbes', 'CHW': 'Boussu', 'CON': 'Mons', 'KEN': 'Mons',
              'HDN': 'Lobbes'}     # DONNEES_REELLES.md et rounds/T21/A/t21_a.py (SITES)
    poles = {'PO1': ['CHJ', 'CHN', 'CHT', 'CHL', 'CHW', 'CON', 'KEN', 'HDN'],
             'PO2': ['BUI', 'NDF', 'VIS', 'LON', 'CHA', 'ECA', 'RAM', 'PLA', 'CHA', 'LOB', 'HAV'],
             'PO3': ['MAL', 'CAN', 'NIV', 'NID', 'MDJ', 'ENF'], 'PO4': ['ESP', 'CDS', 'PIT', 'CHP*'], 'PO5': ['REG', 'PER', 'DIR'],
             'PO6': ['CCRA', 'CCB', 'CMS', 'BEA', 'ERQ*', 'AND', 'DOD', 'CSF*', 'ALL', 'JEM', 'BOU*', 'MSM', 'CPM', 'CCF', 'DEH', 'VIT', 'CCC',
                     'CCQ', 'POL'],
             'PO7': [f'PO7-{k}' for k in range(1, 56)], 'HEL': ['HEL', 'PRO*']}
    out, i = [], 0
    for p, cs in poles.items():
        for c in cs:
            i += 1
            out.append({'ID': float(i), 'Nom': c.rstrip('*'), 'Pôle': {'Value': p}, 'Statut': {'Value': 'Inactif' if c.endswith('*') else 'Actif'},
                        "nom complèt": f'CHU Helora - Site {noms[c]}' if c in noms else None, 'ville': villes.get(c)})
    return out


# ====================================================================== interpréteur (rounds/T20/B/pfx.py, complété en mémoire comme T21 A)
def interprete():
    pfx = _charge('pfx_t20b_t23a', f'{NORAH}/rounds/T20/B/pfx.py')
    fmt_n0 = pfx.fmt_nombre

    def fmt_nombre(x, f):
        if f.startswith('#,##0'):
            s = fmt_n0(x, f.replace('#,##0', '0'))
            ent, _, dec = s.lstrip('-').partition('.')
            return ('-' if s.startswith('-') else '') + f'{int(ent):,}' + ('.' + dec if dec else '')
        return fmt_n0(x, f)
    pfx.fmt_nombre = fmt_nombre
    pfx.ENUMS.add('TraceSeverity')

    class RT(pfx.Runtime):
        def __init__(s, *a, **k):
            super().__init__(*a, **k)
            s.void = set(re.findall(r'^(\w+)\([^)]*\)\s*:\s*Void\s*=', a[0], re.M))
            s.lectures = []
            s.traces = []

        def appel(s, f, args, cx):
            E = lambda a, c=cx: s.eval(a, c)  # noqa: E731
            if f in s.void:
                params, corps = s.udf[f]
                corps = corps.strip()
                assert corps.startswith('{') and corps.endswith('}'), f
                return s.eval(pfx.analyse(corps[1:-1]), pfx.Ctx(s, None, None, [dict(zip(params, [E(a) for a in args]))], True)) or True
            if f == 'Trace':
                if not cx.comport:
                    raise pfx.Err('Trace hors comportement')
                s.traces.append([E(a) for a in args])
                return True
            if f == 'ShowColumns':
                src = E(args[0])
                lignes = src.lire() if isinstance(src, pfx.Liste) else pfx.table_de(src)
                s.lectures.append(getattr(src, 'nom', '?'))
                noms = [a[1] for a in args[1:]]
                for r in lignes:
                    for c in noms:
                        if c not in r:
                            raise pfx.Err(f'ShowColumns : colonne absente {c}')
                return [{c: r[c] for c in noms} for r in lignes]
            if f == 'GroupBy':
                src = pfx.table_de(E(args[0]))
                noms, g = [a[1] for a in args[1:-1]], args[-1][1]
                grp = {}
                for r in src:
                    k = tuple(r[c] for c in noms)
                    grp.setdefault(k, []).append({c: v for c, v in r.items() if c not in noms})
                return [dict(zip(noms, k), **{g: v}) for k, v in grp.items()]
            if f == 'Ungroup':
                t = pfx.table_de(E(args[0]))
                if args[1][0] != 'id':
                    raise pfx.Err('Ungroup : identificateur attendu (leçon 2)')
                return [dict(r) for x in t for r in pfx.table_de(x[args[1][1]])]
            if f in ('Max', 'Min') and len(args) == 2 and (args[0][0] == 'as' or isinstance(E(args[0]), (list, pfx.Liste))):
                src, nom = s._src_as(args[0], cx)
                vals = [s.eval(args[1], c2) for r, c2 in s._par_ligne(src, nom, cx)]
                vals = [v for v in vals if v is not None and v != '']
                return (max if f == 'Max' else min)(vals) if vals else None
            return super().appel(f, args, cx)

        def fn_simple(s, f, v):
            if f == 'Today':
                m = s.maintenant
                return datetime(m.year, m.month, m.day)
            if f == 'Date':
                y, mo, d = (int(pfx.nombre(x)) for x in v)
                return datetime(y, mo, 1) + timedelta(days=d - 1)
            if f == 'DateTime':
                return datetime(*(int(pfx.nombre(x)) for x in v))
            if f in ('Year', 'Month', 'Day'):
                return None if v[0] is None else float(getattr(v[0], f.lower()))
            if f in ('DateAdd', 'DateDiff'):
                u = str(v[2])
                pas = next(p for k, p in (('Milliseconds', timedelta(milliseconds=1)), ('Minutes', timedelta(minutes=1)),
                                          ('Hours', timedelta(hours=1)), ('Days', timedelta(days=1))) if u.endswith(k))
                if v[0] is None or v[1] is None:
                    return None
                if f == 'DateAdd':
                    return v[0] + pfx.nombre(v[1]) * pas
                return float(int((v[1] - v[0]) / pas))
            return super().fn_simple(f, v)
    return pfx, RT


class Monde:
    def __init__(s, G, I, lignes=None, sites=True, maintenant=datetime(2026, 12, 10, 3, 40), panne=None, index=(), journal=()):
        pfx, RT = I
        s.pfx = pfx
        s.bu = pfx.Liste('Helora - Business Units', lignes if lignes is not None else fixture()[0])
        s.bu.panne_lecture = panne
        s.idx = pfx.Liste('MIHA - Index de recherche', list(index))
        s.jour = pfx.Liste('MIHA - Journal des locaux', list(journal))
        s.rt = RT(G['en'], [], [s.bu, s.idx, s.jour], maintenant=maintenant)
        s.rt.cols['colSites'] = sites_fixture() if sites else []
        s.rt.cols['colBU'] = copy.deepcopy(s.bu.lignes)      # lue entière à la garde (Scr_Garde), colonnes des totaux comprises

    def charge(s, quoi='LocCharger()'):
        t0 = time.time()
        s.rt.eval(s.pfx.analyse(quoi), s.pfx.Ctx(s.rt, comport=True))
        s.duree = time.time() - t0
        return s

    def f(s, src):
        return s.rt.formule(src)

    def g(s, n):
        return s.rt.glob.get(n)

    def col(s, n):
        return s.rt.cols.get(n, [])


# ====================================================================== 5. simulation
def simulation(G, I):
    S = sommes_fichier()
    lignes, reels = fixture()
    M = Monde(G, I, lignes).charge()
    f, col = M.f, M.col
    egal(M.g('gLocEtat'), 'pret', 'état après lecture')
    egal(M.g('gLocErreur'), '', 'erreur après lecture')
    egal((M.bu.lectures, M.rt.lectures), (1, []), 'une seule lecture de la source, entière (aucun ShowColumns)')
    egal(col('colLocSrc'), [], 'colLocSrc vidée')
    egal((len(col('colLocBU')), len(col('colLocBloc')), len(col('colLocSite')), len(col('colLocPole'))), (402, 114, 24, 5),
         'lignes de colLocBU, colLocBloc, colLocSite, colLocPole')
    champs = [k for k, _ in G['A'].TLOC_CHAMPS]
    for n in ('colLocBU', 'colLocBloc', 'colLocSite', 'colLocPole'):
        doit(all(list(r) == champs for r in col(n)), f'{n} : forme TLoc exacte')
    doit(list(M.g('gLocGroupe')) == champs, 'gLocGroupe : forme TLoc')
    print(f'5. simulation : LocCharger() en {M.duree:.1f} s (interpréteur Python) ; 402 lignes ({reels} étages aux codes réels), '
          '114 blocs, 24 sites, 5 pôles, forme TLoc partout')

    # ---- sommes : groupe, pôles, sites, blocs contre le fichier
    gr = M.g('gLocGroupe')
    ecarts = [k for k in CLES if abs(gr[k] - S['groupe'][k]) > 1e-6]
    egal(ecarts, [], 'groupe : sommes')
    for k, v in (('N', 10419), ('M2', 112538.6), ('NSurf', 7248), ('CR', 32138), ('CA', 199254), ('AmO', 3), ('AmR', 34), ('PdO', 1),
                 ('PdR', 383), ('RxO', 1), ('RxR', 383), ('RF', 449)):
        doit(abs(gr[k] - v) < 1e-6, f'groupe {k} = {v} (CONSIGNE) : {gr[k]}')
    reels_f = [(s_, b_, n_, v_) for p_, s_, b_, n_, v_ in lire_fichier() if b_ not in ('NA', 'TOUS')]
    et_reels, et_hab = sum(n_ for *_, n_, v_ in reels_f), sum(n_ for *_, n_, v_ in reels_f if v_['N'] > 0)
    egal((gr['NbEtages'], gr['NbEtagesAvec'], gr['NbSites'], gr['NbSitesAvec'], gr['NbBlocs'], gr['NbBlocsAvec'], gr['Unif'], gr['NonCalc'],
          gr['Ancien']), (et_reels, et_hab, 24, 7, 88, 46, 382, 0, 0), 'groupe : étages (hors NA, TOUS), sites, blocs, à confirmer, fraîcheur')
    egal(402 - et_reels, 35, 'pseudo-blocs : 35 lignes (M2-6)')
    for s_, att in (('KEN', (59, 35)), ('BUI', (11, 0)), ('CHJ', (117, 109))):
        egal((M.f(f'LocSite("{s_}").NbEtages'), M.f(f'LocSite("{s_}").NbEtagesAvec')), att, f'{s_} : étages hors pseudo-blocs, étages habités (D7, M2-P8)')
    egal((M.f('LocBloc("CHN", "TOUS").NbEtages'), M.f('LocBloc("CHN", "TOUS").NbEtagesAvec')), (9.0, 0.0), 'pseudo-bloc : ses lignes, aucune habitée')
    egal((M.pfx.texte(M.f('LocSite("CHJ").Ville')), M.pfx.texte(M.f('LocBloc("CHJ", "A").Ville')), M.pfx.texte(M.f('LocSite("MAU").Ville'))),
         ('La Louvière', 'La Louvière', ''), 'ville du site (D6)')
    egal((gr['Niveau'], gr['Nom'], gr['CalcMin'], gr['CalcMax']), ('groupe', 'Total HELORA', CALC, CALC), 'groupe : nom et dates')
    for niv, c, cle in (('pole', 'colLocPole', 'Pole'), ('site', 'colLocSite', 'Site')):
        for r in col(c):
            ref = S[niv][r[cle]]
            doit(all(abs(r[k] - ref[k]) < 1e-6 for k in CLES), f'{niv} {r[cle]} : sommes')
    for r in col('colLocBloc'):
        ref = S['bloc'][(r['Site'], r['Bloc'])]
        doit(all(abs(r[k] - ref[k]) < 1e-6 for k in CLES) and r['NbEtages'] == ref['NbEtages'], f'bloc {r["Cle"]} : sommes et étages')
    unif = {r['Cle']: r['Unif'] for r in col('colLocBloc') if r['Unif']}
    egal(unif, {'CON/A': 234.0, 'CON/P': 66.0, 'CON/T': 82.0}, 'à confirmer (motif uniforme) par bloc')
    print('   sommes : groupe (10 419 locaux, 112 538,6 m², 7 248 avec surface, 32 138 / 199 254 champs, amiante 3/34, produits '
          'dangereux 1/383, RX 1/383, RF 449), 5 pôles, 24 sites, 114 blocs : identiques au fichier ; à confirmer : CON A 234, P 66, T 82')

    # ---- textes : règle d'affichage v2 et table de vérité
    nb = ' '
    for (r, a), att in (((32138, 199254), '16,1 %'), ((0, 10), '0 %'), ((10, 10), '100 %'), ((1, 10029), '< 0,1 %'), ((4427, 4428), '99,9 %'),
                        ((5, 0), 'sans objet'), ((7, 1000), '0,7 %')):
        egal(f(f'LocPct({r}, {a})').replace(nb, ' '), att, f'LocPct({r}, {a})')
    t = lambda src: M.pfx.texte(f(src)).replace(nb, ' ')  # noqa: E731
    remp = {s: t(f'LocRemplissage(LocSite("{s}"))') for s in ('KEN', 'CHL', 'CHN', 'CHJ', 'CHT', 'CON', 'CHW')}
    egal(remp, {'KEN': '20,9 %', 'CHL': '20,6 %', 'CHN': '18,6 %', 'CHJ': '17,6 %', 'CHT': '14,6 %', 'CON': '11,6 %', 'CHW': '0 %'},
         'remplissage par site (M2-9)')
    egal(t('LocRemplissage(LocGroupe())'), '16,1 %', 'remplissage du groupe')
    egal(t('LocRemplCouv(LocGroupe())'), '32 138 / 199 254 champs · dont 764 réponses à confirmer', 'fraction du groupe')
    egal(t('LocRemplCouv(LocSite("CHW"))'), 'aucun des 19 champs renseigné', 'CHW : aucun champ')
    egal(t('LocRemplCouv(LocSite("CON"))'), '3 168 / 27 362 champs · dont 764 réponses à confirmer', 'CON : réponses à confirmer dans le remplissage (M2-P5)')
    egal(t('LocRemplCouv(LocBloc("CON", "A"))'), '1 777 / 5 858 champs · dont 468 réponses à confirmer', 'CON/A (M2-P5)')
    for src, att in (('LocSurface(LocGroupe())', '112 539 m² connus'), ('LocSurfaceCouv(LocGroupe())', '7 248 / 10 419 locaux mesurés'),
                     ('LocSurface(LocSite("CHW"))', 'surface non renseignée'), ('LocSurfaceCouv(LocSite("CHW"))', '0 / 719 locaux mesurés'),
                     ('LocSurface(LocSite("KEN"))', '20 515 m² connus'), ('LocSurface(LocBloc("CHL", "B"))', '1 495 m²'),
                     ('LocSurface(LocSite("BUI"))', 'aucun local existant'), ('LocSurfaceCouv(LocSite("BUI"))', ''),
                     ('LocRemplissage(LocSite("BUI"))', 'sans objet'), ('LocSurface(LocBloc("CHJ", "N"))', 'surface non renseignée')):
        egal(t(src), att, src)
    egal(sum(round(r['M2']) for r in col('colLocSite') if r['N'] > 0), 112540, 'M2-16 : la somme des sites arrondis fait 112 540')
    print('   textes : LocPct (7 cas), remplissage KEN 20,9 · CHL 20,6 · CHN 18,6 · CHJ 17,6 · CHT 14,6 · CON 11,6 · CHW 0 % ; groupe 16,1 % ; '
          'surfaces (« m² connus », « surface non renseignée », « aucun local existant ») ; total brut 112 539 m² (sites arrondis : 112 540)')

    # ---- risques : trois états, couverture, vide, à confirmer, RF à part
    R = lambda a, r, c: t(f'LocRisque({a}, "{r}").{c}')  # noqa: E731
    cas = [('LocGroupe()', 'amiante', 'Detail', '3 Oui · 31 Non · 10 385 sans réponse'),
           ('LocGroupe()', 'amiante', 'Cellule', '3 sur 34'),
           ('LocGroupe()', 'amiante', 'Couv', '34 / 10 419 renseignés'),
           ('LocGroupe()', 'dangereux', 'Detail', '1 Oui · 382 Non, dont 382 à confirmer · 10 036 sans réponse'),
           ('LocGroupe()', 'dangereux', 'Couv', '1 / 10 419 renseignés · + 382 à confirmer'),
           ('LocGroupe()', 'rx', 'Cellule', '1 sur 1 · + 382 à confirmer'),
           ('LocGroupe()', 'rx', 'RepNet', '1'),
           ('LocGroupe()', 'rf', 'Cellule', '67 · + 382 à confirmer'),
           ('LocGroupe()', 'rf', 'Detail', '67 avec un degré · + 382 à confirmer · 9 970 sans valeur'),
           ('LocSite("CON")', 'dangereux', 'Cellule', '382 locaux à confirmer'),
           ('LocSite("CON")', 'dangereux', 'Detail', '0 Oui · 382 Non, dont 382 à confirmer · 1 038 sans réponse'),
           ('LocSite("CON")', 'dangereux', 'Annonce', 'Produits dangereux : 0 Oui sur 382 réponses, dont 382 à confirmer (réponses identiques par étage), '
                                                       '1 038 locaux sans réponse'),
           ('LocSite("CON")', 'dangereux', 'Etat', 'non'),
           ('LocSite("CON")', 'amiante', 'Cellule', 'vide'),
           ('LocSite("CON")', 'rf', 'Cellule', '382 locaux à confirmer'),
           ('LocBloc("CHJ", "A")', 'amiante', 'Cellule', '1 sur 2'),
           ('LocBloc("CHJ", "A")', 'amiante', 'Annonce', 'Amiante : 1 Oui sur 2 réponses, 821 locaux sans réponse'),
           ('LocBloc("CHJ", "D")', 'amiante', 'Cellule', '2 sur 32'),
           ('LocBloc("CHJ", "B")', 'amiante', 'Cellule', 'vide'),
           ('LocBloc("CHJ", "B")', 'amiante', 'Etat', 'vide'),
           ('LocBloc("CHJ", "B")', 'amiante', 'Detail', 'aucune réponse sur 736 locaux'),
           ('LocSite("CHL")', 'rf', 'Cellule', 'non encodé'),
           ('LocSite("CHL")', 'rf', 'Etat', 'aucun'),
           ('LocSite("BUI")', 'amiante', 'Cellule', '—'),
           ('LocSite("BUI")', 'amiante', 'Etat', 'sansobjet'),
           ('LocSite("BUI")', 'rf', 'Cellule', '—')]
    for a, r, c, att in cas:
        egal(R(a, r, c), att, f'LocRisque({a}, {r}).{c}')
    egal(f('CountRows(LocRisques(LocGroupe()))'), 3.0, 'LocRisques : 3 dangers, sans la protection incendie')
    egal(t('LocRF(LocGroupe()).Titre'), 'Protection incendie', 'LocRF à part')
    egal(t('Concat(LocRisques(LocGroupe()), Titre, ", ")'), 'Amiante, Produits dangereux, RX', 'titres des dangers')
    egal(t('LocRF(LocSite("CHJ")).Annonce'), 'Protection incendie : 67 locaux avec un degré, 4 359 sans valeur', 'annonce RF de CHJ')
    print(f'   risques : {len(cas)} cellules et détails contrôlés (Oui / Non / non renseigné, « vide », « — », « 1 sur 1 · + 382 à confirmer », '
          'bloc A « 1 Oui sur 2 réponses, 821 locaux non renseignés »), RF à part')

    # ---- champs connus un par un (M2-10)
    for s, att in (('CON', ['0 %', '0 %', '26,9 %', '26,9 %', '11,1 %']), ('CHJ', ['81,9 %', '0,8 %', '< 0,1 %', '< 0,1 %', '16,7 %']),
                   ('KEN', ['99,9 %', '0 %', '0 %', '0 %', '19,8 %'])):
        egal([x.replace(nb, ' ') for x in [r['Pct'] for r in f(f'LocChamps(LocSite("{s}"))')]], att, f'LocChamps {s}')
    egal(t('Last(LocChamps(LocSite("CON"))).Annonce'), 'Autres champs comptés : 11,1 %, 2 404 / 21 682 champs', 'annonce « autres champs »')

    # ---- listes
    noms = lambda src: [r['Cle'] for r in f(src)]  # noqa: E731
    egal(noms('LocSitesAvec("")'), ['CHJ', 'CHN', 'CON', 'CHL', 'KEN', 'CHW', 'CHT'], 'sites avec locaux, du plus grand')
    egal(len(f('LocSitesSans("")')), 17, 'sites sans local')
    egal(len(f('LocSitesAvec("PO2")')) + len(f('LocSitesSans("PO2")')), 6, 'sites du pôle 2')
    egal(len(f('LocBlocs("CHJ")')), 18, 'CHJ : blocs avec locaux')
    egal([r['Bloc'] for r in f('LocBlocsSans("KEN")')], ['F', 'G', 'H', 'L', 'P', 'Q', 'R', 'U'], 'KEN : blocs sans local')
    egal(sum(r['NbEtages'] for r in f('LocBlocsSans("KEN")')), 24, 'KEN : étages des blocs sans local')
    egal([r['Bloc'] for r in f('LocPseudos("CHN")')], ['NA', 'TOUS'], 'CHN : pseudo-blocs')
    egal([r['Etage'] for r in f('LocEtages("CHJ", "N")')], ['N04', 'N03', 'N02b', 'N02', 'N01b', 'N01', 'N00', 'S-1', 'S-2'], 'CHJ/N : étages, haut en bas')
    egal(len(f('LocEtages("CHN", "TOUS")')), 9, 'CHN/TOUS : 9 lignes')
    egal([(r['Cle'], r['N'] - r['NSurf']) for r in f('LocACorriger("", "")')],
         [('CON', 1420), ('CHJ', 802), ('CHW', 719), ('CHN', 167), ('CHT', 41), ('CHL', 21), ('KEN', 1)], 'à corriger : sites (M2-3)')
    top = [(r['Cle'], r['N'] - r['NSurf']) for r in f('LocBlocsACorriger()')][:6]
    egal(top, [('CON/T', 768), ('CON/P', 356), ('CHW/C', 317), ('CHW/B', 312), ('CON/A', 296), ('CHJ/N', 197)], 'à corriger : 6 premiers blocs')
    egal(sum(n for _, n in top), 2246, 'les 6 blocs : 2 246 locaux sans surface')
    egal(noms('LocACorriger("CHJ", "")')[0], 'CHJ/N', 'à corriger dans CHJ : bloc N en tête')
    egal(len(f('LocBlocsACorriger()')), 38, 'blocs avec des locaux sans surface (M2-P4)')
    egal([t(f'LocChantier(LocBloc("{s_}", "{b_}"))') for s_, b_ in (('CHW', 'C'), ('CON', 'T'), ('CHJ', 'N'), ('KEN', 'D'))],
         ['fiches entières à remplir', 'à mesurer, réponses à confirmer', 'surfaces à mesurer', 'surfaces à mesurer'], 'chantier par ligne (M2-P4)')
    egal(t('LocChantier(LocBloc("CHL", "B"))'), 'champs à compléter', 'chantier d\'un bloc entièrement mesuré')
    doit(all(r['Site'] == 'CHJ' for r in f('LocEtagesAvec("amiante", true)')) and len(f('LocEtagesAvec("amiante", true)')) >= 1,
         'étages à relire pour l\'amiante : CHJ seulement')
    egal(sorted({r['Site'] for r in f('LocEtagesAvec("dangereux", false)')}), ['CHJ', 'CON'], 'étages avec réponse produits dangereux')
    print('   listes : sites (ordre, 17 sans local), blocs (CHJ 18, KEN 8 sans local, 24 étages), pseudo-blocs, étages de CHJ/N dans '
          'l\'ordre de la coupe, à corriger (CON 1 420, CHJ 802, CHW 719… ; CON/T, CON/P, CHW/C, CHW/B, CON/A, CHJ/N = 2 246)')

    # ---- portée, noms, phrases
    egal((t('LocSite("CHJ").Nom'), t('LocSite("MAU").Nom'), f('LocSite("MAU").SiteId')), ('Jolimont', 'MAU', 0.0), 'noms de la Liste des sites')
    doit(f('LocSite("CHJ").SiteId') > 0 and f('LocBloc("CHJ", "A").SiteId') == f('LocSite("CHJ").SiteId'), 'SiteId du site et du bloc')
    egal(M.g('gLocNav'), {'Site': '', 'Bloc': '', 'Vue': ''}, 'gLocNav initialisé')
    egal(t('LocPortee().Niveau'), 'groupe', 'portée sans filtre')
    M.rt.glob['gLocNav'] = {'Site': 'CHJ', 'Bloc': '', 'Vue': ''}
    egal(t('LocPortee().Cle'), 'CHJ', 'portée site')
    M.rt.glob['gLocNav'] = {'Site': 'CHJ', 'Bloc': 'A', 'Vue': ''}
    egal(t('LocPortee().Cle'), 'CHJ/A', 'portée bloc')
    egal(t('LocRisquesPhrase()'), 'Amiante, produits dangereux, RX ou protection incendie renseignés dans 2 sites sur 24 : CHJ, CON. '
         'Aucune réponse dans 5 sites qui ont des locaux (4 573 locaux) : CHL, CHN, CHT, CHW, KEN. Les 17 sites sans local n\'ont aucune donnée.',
         'phrase des risques (M1-4)')
    egal(t('LocPerimetre()'), '24 sites dans les Business Units (référentiel des étages), dont 7 avec des locaux ; 88 blocs, dont 46 avec des '
         'locaux ; Liste des sites : 103 sites actifs.', 'périmètre (M2-14)')
    egal(t('LocCalcTexte()'), 'Totaux calculés le 10/12/2026 à 00:00', 'fraîcheur en heure locale')
    egal((t('LocCalcEtat()'), t('LocCalcAlerte()'), t('LocCalcPortee(LocSite("CHJ"))')), ('ok', '', ''), 'calcul de la nuit présent')
    egal(t('LocStatut()'), 'Totaux lus : 402 étages, 10 419 locaux existants. Totaux calculés le 10/12/2026 à 00:00.', 'statut')
    lib = t('LocLibelle(LocSite("CHJ"))')
    doit(lib.startswith('Jolimont (CHJ), 4 426 locaux existants, surface 54 661 m² connus, 3 624 / 4 426 locaux mesurés, remplissage 17,6 %')
         and 'Amiante : 3 Oui sur 34 réponses' in lib and lib.endswith('Protection incendie : 67 locaux avec un degré, 4 359 sans valeur'),
         f'libellé accessible de CHJ : {lib}')
    egal(t('LocLibelle(LocSite("BUI"))'), 'BUI, aucun local existant', 'libellé d\'un site sans local')

    # ---- défauts
    D = col('colLocDefauts')
    par = {}
    for d in D:
        par.setdefault(d['Code'], []).append(d)
    egal([d['Code'] for d in D], ['unif', 'unif-constat', 'risques-vide', 'sansbu', 'surface-site', 'surface-site', 'surface-bloc', 'champs0',
                                   'cases', 'blocs-sans', 'blocs-sans', 'blocs-sans', 'blocs-sans', 'blocs-sans', 'sites-sans', 'hors-liste',
                                   'doublon-liste', 'dept', 'regle', 'index'], 'défauts, dans l\'ordre (sécurité d\'abord, M1-R12)')
    egal([d['Famille'] for d in D[:3]], ['sécurité'] * 3, 'trois premiers : sécurité')
    egal([d['Ordre'] for d in D], sorted(d['Ordre'] for d in D), 'collection déjà dans l\'ordre')
    egal((par['sansbu'][0]['Site'], par['unif-constat'][0]['Site']), ('CHJ', 'CON'), 'constats rattachés à leur site (M1-R9, M1-R8)')
    egal([(d['Site'], d['Nb']) for d in par['doublon-liste']], [('CHA', 2.0)], 'doublon dans la Liste des sites (M2-P10)')
    doit(all(d['Texte'].startswith('Constat du ') and ', non recalculé : ' in d['Texte'] for d in D if d['Le'] is not None),
         'constats datés : « Constat du …, non recalculé » (M2-P11)')
    egal([d['Site'] for d in par['surface-site']], ['CHW', 'CON'], 'sites sans surface')
    egal([(d['Site'], d['Bloc']) for d in par['surface-bloc']], [('CHJ', 'N')], 'bloc sans surface dans un site mesuré')
    egal([d['Site'] for d in par['champs0']], ['CHW'], 'aucun champ')
    egal([d['Site'] for d in par['cases']], ['KEN'], 'cases Extraction ou Pulsion partout')
    egal([(d['Site'], d['Nb']) for d in par['blocs-sans']], [('CHJ', 5), ('CHL', 2), ('CHN', 1), ('CHT', 1), ('KEN', 8)], 'blocs sans local')
    egal([d['Site'] for d in par['hors-liste']], ['MAU'], 'site absent de la Liste des sites')
    egal(par['sites-sans'][0]['Nb'], 17, 'sites sans local')
    u = par['unif'][0]['Texte'].replace(nb, ' ')
    egal(u, 'Constantinople (CON) : produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun Oui, sur 382 '
         'locaux (A 234, P 66, T 82) ; amiante : aucune réponse, surface : aucun local mesuré : réponses identiques, peut-être posées d\'office '
         'à la création des fiches ; à vérifier',
         'texte « à confirmer » de CON')
    egal(par['risques-vide'][0]['Texte'].replace(nb, ' '), 'Aucune réponse amiante, produits dangereux, RX ni protection incendie dans 5 sites '
         'qui ont des locaux (4 573 locaux) : CHL, CHN, CHT, CHW, KEN', 'texte des sites sans réponse de risque')
    egal(par['blocs-sans'][-1]['Texte'].replace(nb, ' '), 'Kennedy (KEN) : 8 blocs des Business Units sans local encodé (F, G, H, L, P, Q, R, U ; '
         '24 étages) : à inventorier ou hors périmètre ?', 'texte des blocs sans local de KEN')
    egal(par['surface-site'][0]['Texte'].replace(nb, ' '), 'Warquignies (CHW) : surface non renseignée sur 719 locaux existants', 'texte CHW')
    CONST = ('dept', 'sansbu', 'regle', 'index', 'unif-constat')
    doit(all(d['Le'] is None for d in D if d['Code'] not in CONST), 'défauts calculés : sans date (calcul du jour)')
    doit(all(isinstance(d['Le'], datetime) for d in D if d['Code'] in CONST), 'constats datés')
    doit(all(d['Texte'] and d['Affiche'] and d['Famille'] for d in D), 'chaque défaut dit ce que l\'écran affiche')
    print(f'   défauts : {len(D)} lignes, {len(par)} codes (CHW et CON sans surface, CHJ/N, CHW aucun champ, CON à confirmer, KEN cases, '
          '5 sites sans réponse de risque, blocs sans local, 17 sites sans local, MAU hors liste, doublon CHA, 5 constats datés)')

    # ---- mots et formes interdits dans tous les textes produits
    textes = [M.pfx.texte(x) for d in D for x in (d['Texte'], d['Affiche'])]
    for a in ('LocGroupe()', 'LocSite("CHJ")', 'LocSite("CON")', 'LocSite("CHW")', 'LocSite("BUI")', 'LocBloc("CHJ", "A")', 'LocBloc("CHJ", "B")'):
        textes += [t(f'LocLibelle({a})'), t(f'LocSurface({a})'), t(f'LocRemplCouv({a})')]
        textes += [M.pfx.texte(r[k]) for r in f(f'Table(LocRisque({a}, "amiante"), LocRisque({a}, "dangereux"), LocRisque({a}, "rx"), LocRF({a}))')
                   for k in ('Cellule', 'Detail', 'Annonce')]
    textes += [t('LocRisquesPhrase()'), t('LocPerimetre()'), t('LocStatut()')] + [M.pfx.texte(r['Texte']) for r in f('LocMethode')]
    interdits = ['0,0 %', 'BU seul', 'aucune surface', 'Groupe HELORA', 'non RF', 'locaux à risque', 'sans risque.', 'undefined', 'None']
    vus = sorted({m for x in textes for m in interdits if m in x})
    egal(vus, [], 'mots interdits dans les textes')
    print(f'   {len(textes)} textes produits : aucun « 0,0 % », « BU seul », « aucune surface », « Groupe HELORA », « non RF »')
    return M


def etats(G, I):
    lignes0, _ = fixture()
    T_ = lambda M, src: M.pfx.texte(M.f(src)).replace('\u00a0', ' ')  # noqa: E731
    # calcul de la nuit manquant (11/12 à 08:00 : 32 h après le calcul, au-delà de 24 h + marge)
    M = Monde(G, I, maintenant=datetime(2026, 12, 11, 8, 0)).charge()
    egal(T_(M, 'LocCalcEtat()'), 'manque', 'le 11/12 à 08:00 : calcul manquant')
    egal(T_(M, 'LocCalcAlerte()'), 'Le calcul de cette nuit manque : chiffres du 10/12/2026 à 00:00. Les fiches modifiées depuis n\'y sont pas.',
         'alerte de calcul manquant')
    # bord de minuit (D-A1) : calcul du 09/12 à 00:00:15, lecture le 10/12 à 00:02, flux en cours -> pas d'alerte
    L = copy.deepcopy(lignes0)
    for r in L:
        r['Totaux calculés le'] = datetime(2026, 12, 9, 0, 0, 15)
    for quand, att in ((datetime(2026, 12, 10, 0, 2), 'ok'), (datetime(2026, 12, 10, 0, 29), 'ok'), (datetime(2026, 12, 10, 0, 31), 'manque')):
        M = Monde(G, I, L, maintenant=quand).charge()
        egal(T_(M, 'LocCalcEtat()'), att, f'bord de minuit, lecture le {quand:%d/%m %H:%M} (marge provisoire)')
    # date lue en UTC (M1-R1, M2-P3) : 09/12 23:00:15 au lieu du 10/12 00:00:15 -> pas d'alerte dans la journée du 10/12
    L = copy.deepcopy(lignes0)
    for r in L:
        r['Totaux calculés le'] = datetime(2026, 12, 9, 23, 0, 15)
    egal(T_(Monde(G, I, L, maintenant=datetime(2026, 12, 10, 16, 0)).charge(), 'LocCalcEtat()'), 'ok', 'date lue en UTC : pas d\'alerte le jour même')
    # lecture plus ancienne que le calcul attendu (M1-R3) : lue le 10/12 à 23:50, regardée le 11/12 à 08:00 sans relire -> « relire »
    M = Monde(G, I, maintenant=datetime(2026, 12, 10, 23, 50)).charge()
    M.rt.maintenant = datetime(2026, 12, 11, 8, 0)
    egal(T_(M, 'LocCalcEtat()'), 'relire', 'lecture de la veille : relire, pas « manque »')
    egal(T_(M, 'LocCalcAlerte()'), 'Chiffres lus le 10/12/2026 à 23:50 : le calcul de la nuit a pu avoir lieu depuis. Relire pour l\'avoir.',
         'alerte « relire »')
    # LocOuvrir (D-A3) : pas de relecture à +2 min, relecture à +15 min (règle T14) ; le journal est relu avec les BU
    M = Monde(G, I, maintenant=datetime(2026, 12, 10, 8, 0)).charge('LocOuvrir()')
    egal((M.bu.lectures, M.jour.lectures), (1, 1), 'LocOuvrir : BU et journal lus')
    M.rt.maintenant = datetime(2026, 12, 10, 8, 2)
    M.charge('LocOuvrir()')
    egal(M.bu.lectures, 1, 'LocOuvrir à +2 min : pas de relecture')
    M.rt.maintenant = datetime(2026, 12, 10, 8, 15)
    M.charge('LocOuvrir()')
    egal((M.bu.lectures, M.jour.lectures), (2, 2), 'LocOuvrir à +15 min : relecture')
    M.charge('LocRelire()')
    egal((M.bu.lectures, M.jour.lectures), (3, 3), 'LocRelire : relecture immédiate')
    # mesure (D-A4) : gLocMs et Trace
    ms = M.g('gLocMs')
    egal((sorted(ms), ms['Lignes']), (['Calcul', 'Le', 'Lecture', 'Lignes'], 402.0), 'gLocMs')
    tr = M.rt.traces[-1]
    egal((tr[0], str(tr[1]), sorted(tr[2])), ('MIHA Locaux : lecture des Business Units', 'TraceSeverity.Information',
                                              ['etat', 'garde', 'lignes', 'msCalcul', 'msLecture']), 'Trace au Moniteur')
    # dates différentes (3 étages d'un calcul plus ancien, dont CHJ/A au premier étage)
    L = copy.deepcopy(lignes0)
    ancien = datetime(2026, 12, 9, 0, 0, 12)
    for r in [r for r in L if r['Site'] == 'CHJ' and r['Bloc'] == 'A'][:3]:
        r['Totaux calculés le'] = ancien
    M = Monde(G, I, L).charge()
    gr = M.g('gLocGroupe')
    egal((gr['Ancien'], gr['CalcMin'], gr['CalcMax']), (3, ancien, CALC), 'dates différentes : 3 étages plus anciens')
    egal(T_(M, 'LocCalcEtat()'), 'ecart', 'état écart')
    egal(T_(M, 'LocCalcAlerte()'), '3 étages calculés plus tôt (le plus ancien le 09/12/2026 à 00:00).', 'alerte écart')
    egal(T_(M, 'LocCalcPortee(LocBloc("CHJ", "A"))'), 'calcul plus ancien que le reste : 09/12/2026 à 00:00', 'portée plus ancienne')
    doit(any(d['Code'] == 'ancien' and d['Nb'] == 3 for d in M.col('colLocDefauts')), 'défaut « ancien »')
    egal(gr['N'], 10419.0, 'les étages anciens restent comptés')
    # un étage jamais calculé (ligne vide) : « non calculé », jamais « aucun local » (M1-R5)
    L = copy.deepcopy(lignes0)
    r = next(x for x in L if x['Site'] == 'HDN')
    for k in list(r):
        if k not in ('ID', 'Title', 'Pôle', 'Site', 'Bloc', 'Etage', 'Modifié'):
            r[k] = None
    M = Monde(G, I, L).charge()
    gr = M.g('gLocGroupe')
    egal((gr['NonCalc'], gr['N'], T_(M, 'LocCalcEtat()')), (1, 10419.0, 'ecart'), 'un étage jamais calculé')
    egal(T_(M, 'LocCalcAlerte()'), '1 étage jamais calculé : ses locaux ne sont pas comptés.', 'alerte jamais calculé')
    doit(any(d['Code'] == 'jamais' and r['Title'] in d['Texte'] for d in M.col('colLocDefauts')), 'défaut « jamais » avec la clé de l\'étage')
    cle = r['Title']
    egal([T_(M, f'LocSurface(LocEtage("{cle}"))'), T_(M, f'LocRemplissage(LocEtage("{cle}"))'), T_(M, f'LocRisque(LocEtage("{cle}"), "amiante").Cellule'),
          T_(M, f'LocRF(LocEtage("{cle}")).Cellule'), T_(M, f'LocRisque(LocEtage("{cle}"), "rx").Etat')],
         ['non calculé', 'non calculé', 'non calculé', 'non calculé', 'noncalc'], 'étage jamais calculé : cases « non calculé »')
    doit(T_(M, f'LocLibelle(LocEtage("{cle}"))').endswith('non calculé (1 étage sans date de calcul)'), 'libellé d\'un étage non calculé')
    egal(T_(M, 'LocStatut()'), 'Totaux lus : 402 étages, au moins 10 419 locaux existants (1 étage non calculé). Totaux calculés le 10/12/2026 à 00:00.',
         'statut : « au moins »')
    egal((len(M.f('LocSitesSans("")')), [x['Cle'] for x in M.f('LocSitesAvec("PO1")')][-1]), (16, 'HDN'),
         'site non calculé : ni « sans local », listé avec les sites (M2-P1)')
    # un bloc entier sans date (KEN/F, sans local au calcul) : jamais « bloc sans local » (M2-P1)
    L = copy.deepcopy(lignes0)
    for x in L:
        if x['Site'] == 'KEN' and x['Bloc'] == 'F':
            x['Totaux calculés le'] = None
            x['Locaux existants'] = None
    M = Monde(G, I, L).charge()
    egal([x['Bloc'] for x in M.f('LocBlocsSans("KEN")')], ['G', 'H', 'L', 'P', 'Q', 'R', 'U'], 'bloc non calculé hors des blocs sans local')
    doit('F' in [x['Bloc'] for x in M.f('LocBlocs("KEN")')], 'bloc non calculé dans la liste des blocs')
    egal(T_(M, 'LocSurface(LocBloc("KEN", "F"))'), 'non calculé', 'bloc non calculé : « non calculé »')
    doit(next(d for d in M.col('colLocDefauts') if d['Code'] == 'blocs-sans' and d['Site'] == 'KEN')['Nb'] == 7, 'défaut blocs-sans : 7 à KEN')
    # rien de calculé (D-A2, M1-R4, M2-P1) : aucun nombre de locaux, aucun « sans local »
    L = copy.deepcopy(lignes0)
    for x in L:
        for k in list(x):
            if k not in ('ID', 'Title', 'Pôle', 'Site', 'Bloc', 'Etage', 'Modifié'):
                x[k] = None
    M = Monde(G, I, L).charge()
    egal((T_(M, 'LocCalcEtat()'), T_(M, 'LocCalcTexte()')), ('jamais', 'Totaux jamais calculés'), 'jamais calculé')
    egal(T_(M, 'LocStatut()'), 'Business Units lues (402 étages) : aucun total calculé.', 'statut sans aucun nombre de locaux (D-A2)')
    doit(not re.search(r'(?<!\d)0 loca', T_(M, 'LocStatut()')), 'statut : pas de « 0 local »')
    doit(T_(M, 'LocCalcAlerte()').startswith('Aucun total n\'a encore été calculé'), 'alerte : jamais calculé')
    codes = [d['Code'] for d in M.col('colLocDefauts')]
    doit('sites-sans' not in codes and 'blocs-sans' not in codes and 'risques-vide' not in codes, f'rien de calculé : ni sites ni blocs sans local ({codes})')
    egal(next(d for d in M.col('colLocDefauts') if d['Code'] == 'jamais')['Texte'], 'Aucun étage des Business Units n\'a de date de calcul : '
         'le flux n\'y a encore rien écrit', 'défaut « jamais » : une phrase, pas 402 clés')
    egal((T_(M, 'LocSurface(LocGroupe())'), T_(M, 'LocRisque(LocGroupe(), "amiante").Cellule'), T_(M, 'LocLibelle(LocSite("CHJ"))')),
         ('non calculé', 'non calculé', 'Jolimont (CHJ), non calculé (119 étages sans date de calcul)'), 'rien de calculé : « non calculé » partout')
    egal(T_(M, 'LocTuile()'), '', 'tuile : rien plutôt qu\'une phrase fausse (M2-P10)')
    # panne de lecture sans chiffres précédents, puis relecture, puis relecture en échec : chiffres gardés (D-A7)
    M = Monde(G, I, panne='Délai dépassé (simulé).').charge()
    egal((M.g('gLocEtat'), len(M.col('colLocBU')), len(M.col('colLocSite')), M.g('gLocGroupe'), M.g('gLocGarde')), ('erreur', 0, 0, None, False),
         'panne : aucun total')
    doit(M.g('gLocErreur').startswith('La liste « Helora - Business Units » n\'a pas pu être lue. Détail : Délai dépassé'), 'panne : message')
    egal(T_(M, 'LocStatut()'), M.g('gLocErreur'), 'panne : statut = message')
    egal((T_(M, 'LocRisquesPhrase()'), T_(M, 'LocPerimetre()')), ('', ''), 'panne : aucune phrase')
    M.bu.panne_lecture = None
    M.charge()
    egal((M.g('gLocEtat'), len(M.col('colLocBU'))), ('pret', 402), 'relecture après panne')
    lu = M.g('gLocLu')
    M.bu.panne_lecture = 'Erreur réseau (simulée).'
    M.rt.maintenant = datetime(2026, 12, 10, 4, 0)
    M.charge()
    egal((M.g('gLocEtat'), M.g('gLocGarde'), len(M.col('colLocBU')), M.g('gLocGroupe')['N'], M.g('gLocLu')), ('erreur', True, 402, 10419.0, lu),
         'relecture en échec : chiffres gardés, date de lecture inchangée (D-A7)')
    egal(T_(M, 'LocStatut()'), 'Relecture impossible. La liste « Helora - Business Units » n\'a pas pu être lue. Détail : Erreur réseau (simulée). '
         'Chiffres lus le 10/12/2026 à 03:40, gardés.', 'relecture en échec : statut')
    # lecture tronquée (2 000 lignes, la limite de l'appli) et liste vide
    L = [dict(lignes0[i % 402], ID=float(i + 1), Title=f'X/{i}') for i in range(2000)]
    M = Monde(G, I, L).charge()
    egal((M.g('gLocEtat'), len(M.col('colLocBU'))), ('erreur', 0), 'lecture tronquée : aucun total')
    doit('a renvoyé 2000 lignes, la limite de lecture de l\'appli' in M.g('gLocErreur'), 'lecture tronquée : message')
    M = Monde(G, I, []).charge()
    egal(M.g('gLocEtat'), 'erreur', 'liste vide : erreur')
    doit('aucune ligne' in M.g('gLocErreur'), 'liste vide : message')
    # pseudo-bloc habité : compté dans les locaux, pas dans les blocs, signalé
    L = copy.deepcopy(lignes0)
    r = next(x for x in L if x['Site'] == 'CHJ' and x['Bloc'] == 'NA')
    r['Locaux existants'] = 2.0
    M = Monde(G, I, L).charge()
    gr = M.g('gLocGroupe')
    egal((gr['N'], gr['NbBlocsAvec']), (10421.0, 46), 'pseudo-bloc habité : 2 locaux de plus, aucun bloc de plus')
    doit(any(d['Code'] == 'pseudo' and d['Bloc'] == 'NA' for d in M.col('colLocDefauts')), 'défaut « pseudo »')
    doit(any(d['Code'] == 'incoherent' and r['Title'] in d['Texte'] for d in M.col('colLocDefauts')),
         'pseudo-bloc habité sans champs applicables : étage incohérent signalé')
    egal(len(M.f('LocBlocs("CHJ")')), 18, 'pseudo-bloc absent de la liste des blocs')
    # contraintes : plus de Oui que de réponses sur un étage -> signalé, chiffres gardés tels que lus
    L = copy.deepcopy(lignes0)
    r = next(x for x in L if x['Site'] == 'CHJ' and x['Bloc'] == 'D' and x['Locaux existants'] > 0)
    r['Amiante Oui'] = r['Amiante renseigné'] + 1
    M = Monde(G, I, L).charge()
    inc = [d for d in M.col('colLocDefauts') if d['Code'] == 'incoherent']
    egal([(d['Nb'], r['Title'] in d['Texte']) for d in inc], [(1, True)], 'étage incohérent signalé')
    egal(M.g('gLocGroupe')['AmO'], 1.0 + 33.0, 'chiffres gardés tels que lus (CHJ/A 1 + CHJ/D 33)')
    # Liste des sites absente : codes, pas de défaut « hors-liste » ni « doublon »
    M = Monde(G, I, sites=False).charge()
    egal(M.pfx.texte(M.f('LocSite("CHJ").Nom')), 'CHJ', 'sans Liste des sites : le code')
    doit(not any(d['Code'] in ('hors-liste', 'doublon-liste') for d in M.col('colLocDefauts')), 'sans Liste des sites : aucun « hors liste »')
    doit(M.pfx.texte(M.f('LocPerimetre()')).endswith('46 avec des locaux.'), 'sans Liste des sites : périmètre sans le compte des sites actifs')
    # gLocNav déjà posé (entrée depuis Scr_Pole avec un site) : LocCharger n'y touche pas
    M = Monde(G, I)
    M.rt.glob['gLocNav'] = {'Site': 'KEN', 'Bloc': '', 'Vue': 'lieux'}
    M.charge()
    egal(M.g('gLocNav'), {'Site': 'KEN', 'Bloc': '', 'Vue': 'lieux'}, 'gLocNav conservé')
    print('   états : calcul manquant, bord de minuit (00:02, 00:29 ok ; 00:31 manque), date lue en UTC, lecture de la veille (« relire »), '
          'LocOuvrir (+2 min, +15 min), gLocMs et Trace, dates différentes, étage et bloc non calculés, rien de calculé, panne, relecture '
          'en échec (chiffres gardés), lecture tronquée, liste vide, pseudo-bloc habité, contrainte violée, sans Liste des sites, gLocNav : OK')


def index_simule():
    """Lignes d'ESSAI de « MIHA - Index de recherche » (l'index réel n'est pas exporté ici) : valeurs inventées pour l'essai seulement,
    jamais montrées comme des faits ; elles vérifient le regroupement, le filtre Nature et le rapprochement."""
    c = datetime(2026, 12, 9, 6, 40)
    L = [('CHT/T/S-1', 'Service', '0', 5000.0), ('CHT/T/N00', 'Service', '0', 600.0), ('CHT/T/N00', 'Service', 'Accueil', 100.0),
         ('CHT/T/N00', 'Nom', 'Hall', 100.0), ('CHT/X/N00', 'Service', 'Accueil', 50.0), ('CHJ/A/S-3', 'Service', 'zone technique', 300.0)]
    return [{'ID': float(i + 1), 'Title': t, 'Site': t.split('/')[0], 'Bloc': t.split('/')[1], 'Etage': t.split('/')[2], 'Nature': n, 'Valeur': v,
             'N': 1.0, 'M2': m, 'Lot': 1.0, 'Créé': c, 'Modifié': c + timedelta(hours=i)} for i, (t, n, v, m) in enumerate(L)]


def journal_simule():
    """Lignes d'ESSAI de « MIHA - Journal des locaux » (le journal réel est vide) : une avant le calcul (exclue), trois après."""
    q = lambda t, ch, av, ap, le: {'ID': 0.0, 'Title': t, 'LocalID': 1.0, 'Site': t.split('/')[0], 'Champ': ch, 'Avant': av, 'Apres': ap,  # noqa: E731
                                   'Motif': 'essai', 'Origine': 'Modification', 'Créé': le, 'Créé par': {'DisplayName': 'Essai', 'Email': ''}}
    return [q('CHJ/A/N00/001', 'Service', 'x', 'y', datetime(2026, 12, 9, 22, 0)), q('CHJ/A/N00/001', 'Service', 'x', 'y', datetime(2026, 12, 10, 8, 0)),
            q('CHJ/A/N00/001', 'Amiante', 'Non', 'Oui', datetime(2026, 12, 10, 8, 1)), q('CHJ/B/N01/004', 'Nom du local', '', 'Bureau', datetime(2026, 12, 10, 9, 0))]


def services_journal(G, I):
    nb = '\u00a0'
    M = Monde(G, I, index=index_simule(), journal=journal_simule()).charge()
    t = lambda src: M.pfx.texte(M.f(src)).replace(nb, ' ')  # noqa: E731
    egal(t('LocTuile()'), '10 419 locaux existants · totaux du 10/12/2026 à 00:00', 'tuile du choix du pôle (dernière lecture)')
    egal(Monde(G, I).pfx.texte(Monde(G, I).f('LocTuile()')), '', 'tuile avant toute lecture : rien (texte de repli de Scr_Pole)')
    egal((t('LocServicesRappro("CHT").Etat'), t('LocServicesSource()'), t('LocChangementsTexte("")')),
         ('nonlu', '', 'Journal des locaux pas encore lu.'), 'avant les lectures à la demande')
    M.rt.eval(M.pfx.analyse('LocServicesCharger()'), M.pfx.Ctx(M.rt, comport=True))
    egal((M.g('gLocIdxEtat'), M.col('colLocIdxSrc')), ('pret', []), 'index lu')
    egal([(r['Service'], r['M2'], r['NbEtages']) for r in M.f('LocServices("CHT")')], [('0', 5600.0, 2.0), ('Accueil', 100.0, 1.0)],
         'services de CHT : libellés tels quels, étages des BU seulement, m² décroissants')
    r = M.f('LocServicesRappro("CHT")')
    egal((r['M2Index'], r['M2BU'], round(r['Ecart'], 1), r['EtagesSansIndex'], r['HorsBU'], r['Etat']), (5700.0, 5511.9, 188.1, 0.0, 1.0, 'ok'),
         'rapprochement CHT')
    egal(t('LocServicesRappro("CHT").Texte'), 'Services de l\'index : 5 700 m² ; surfaces des Business Units : 5 512 m² ; écart +188 m² ; '
         '1 étage de l\'index absent des Business Units.', 'texte du rapprochement')
    egal(t('LocServicesRappro("CON").Etat'), 'absent', 'CON absent de l\'index')
    doit(t('LocServicesRappro("CHJ").Texte').endswith('étages avec des locaux absents de l\'index.'), 'CHJ : étages absents de l\'index')
    doit(t('LocServicesSource()').startswith('Index de recherche créé le 09/12/2026 à 06:40, modifié pour la dernière fois le 09/12/2026 à 11:40. '
         'Calculé sur les lignes de HEL-ISE'), f'source de l\'index, datée par ses colonnes : {t("LocServicesSource()")}')
    egal(M.idx.lectures, 1, 'index lu une fois')
    egal(t('LocSecuDepuis("CHJ")'), '', 'journal pas encore lu : rien en tête des Risques')
    M.rt.eval(M.pfx.analyse('LocJournalCharger()'), M.pfx.Ctx(M.rt, comport=True))
    egal([(x['Local'], x['Champ'], x['Securite'], x['Depuis']) for x in M.f('LocChangements("", "")')],
         [('CHJ/A/N00/001', 'Amiante', True, True), ('CHJ/B/N01/004', 'Nom du local', False, True), ('CHJ/A/N00/001', 'Service', False, True),
          ('CHJ/A/N00/001', 'Service', False, False)], 'tout le journal : sécurité d\'abord, puis du plus récent ; Depuis = après le calcul')
    egal([x['Bloc'] for x in M.f('LocChangements("CHJ", "B")')], ['B'], 'changements d\'un bloc')
    egal(t('LocChangementsTexte("CHJ")'), 'Au moins 3 changements de champ enregistrés par MIHA sur 2 locaux depuis le calcul, dont 1 sur la '
         'sécurité ou l\'existence : pas encore comptés. 4 changements de champ au journal. Les modifications faites ailleurs que dans MIHA '
         'n\'apparaissent pas ici.', 'texte des changements')
    egal(t('LocChangementsTexte("KEN")'), 'Aucun changement enregistré par MIHA depuis le calcul. Journal des locaux vide. Les modifications '
         'faites ailleurs que dans MIHA n\'apparaissent pas ici.', 'aucun changement')
    egal(t('LocSecuDepuis("CHJ")'), 'Au moins 1 changement de sécurité ou d\'existence depuis le calcul : chiffres à revoir (voir Changements).',
         'en tête des Risques (M1-R10)')
    egal(t('LocSecuDepuis("KEN")'), '', 'aucun changement de sécurité à KEN')
    egal([(x['Site'], x['Bloc'], x['Nb'], x['NbDepuis'], x['NbSecu'], x['Locaux']) for x in M.col('colLocJourLieux')],
         [('CHJ', 'A', 3.0, 2.0, 1.0, 1.0), ('CHJ', 'B', 1.0, 1.0, 0.0, 1.0)], 'changements regroupés par site et bloc (M2-P9)')
    # pannes
    M.idx.panne_lecture = 'Refusé (simulé).'
    M.jour.panne_lecture = 'Refusé (simulé).'
    M.rt.eval(M.pfx.analyse('LocServicesCharger()'), M.pfx.Ctx(M.rt, comport=True))
    M.rt.eval(M.pfx.analyse('LocJournalCharger()'), M.pfx.Ctx(M.rt, comport=True))
    egal((M.g('gLocIdxEtat'), M.col('colLocServ'), t('LocServicesRappro("CHT").Etat')), ('erreur', [], 'erreur'), 'index illisible')
    egal((M.g('gLocJourEtat'), M.col('colLocJournal')), ('erreur', []), 'journal illisible')
    doit(t('LocChangementsTexte("")').startswith('Le journal des locaux n\'a pas pu être lu.'), 'journal illisible : message')
    # journal sans date de calcul : lu, tout est « pas encore compté »
    L = fixture()[0]
    for x in L:
        x['Totaux calculés le'] = None
    M2 = Monde(G, I, L, journal=journal_simule()).charge()
    M2.rt.eval(M2.pfx.analyse('LocJournalCharger()'), M2.pfx.Ctx(M2.rt, comport=True))
    egal((M2.g('gLocJourEtat'), M2.jour.lectures, all(x['Depuis'] for x in M2.col('colLocJournal'))), ('pret', 1, True),
         'sans date de calcul : journal lu, tout « pas encore compté »')
    # tuile : calcul de la nuit manquant (M1-R13)
    M3 = Monde(G, I, maintenant=datetime(2026, 12, 11, 8, 0)).charge()
    egal(M3.pfx.texte(M3.f('LocTuile()')).replace(nb, ' '), '10 419 locaux existants · totaux du 10/12/2026 à 00:00 · calcul de la nuit manquant',
         'tuile : calcul manquant')
    print('   services (lignes d\'essai simulées) : regroupement par libellé, étages des BU seulement, rapprochement, source datée par '
          'l\'index ; changements (lignes simulées) : depuis le calcul, sécurité d\'abord, « au moins » ; tuile ; pannes : OK')


if __name__ == '__main__':
    G = genere()
    I = interprete()
    statique(G, I[0])
    simulation(G, I)
    etats(G, I)
    services_journal(G, I)
    print('Résultat :', 'OK' if not ERR else f'{len(ERR)} échec(s)')
    sys.exit(1 if ERR else 0)
