"""MIHA, T23, équipe C : essai automatique de l'intégration du tableau de bord « Locaux » (v10 + couche A + écran B).

0. Base : tools/miha_t21.py régénère v10 en mémoire, identique aux fichiers de v10/ (écrans, App.Formulas en et fr).
1. Assemblage par rounds/T23/C/t23_c.py (vrais modules de A et B s'ils existent, sinon bouchons de C, dit à l'écran) ;
   YAML valide ; formules en bloc |- ; fxcheck et conversion FR sur toutes les formules nouvelles ou modifiées.
2. tools/verif_studio.py sur toute l'appli produite (règles Studio 1 à 5 : « = », Ungroup identificateur, Char 1..255,
   SetFocus focalisable, rectangle de ligne dernier enfant) ; les écarts déjà présents dans v10 sont dits « hérités ».
3. Noms : contrôles uniques dans toute l'appli ; préfixe ltb_ réservé à Scr_LocauxTB ; contrôles ajoutés à un écran
   existant avec le préfixe de cet écran ; noms globaux de A et B (formules nommées, fonctions, variables, collections)
   libres dans v10 (gLoc, colLocaux, gLocalID… existent déjà).
4. Contrat : B n'emploie que des noms publiés par A (t23_a.CONTRAT, sinon rounds/T23/A/CONTRAT.md) ; ce contrat est
   tenu par A (chaque nom défini) ; B ne lit aucune source SharePoint ni colonne MIHA_* lui-même.
5. Navigation : vers des écrans existants ; entrée depuis Scr_Pole et depuis le rail ; clic vers la coupe ou l'étage
   précédé de gNav. Règle 6 (variables de contexte posées sur l'écran), règle 8 (contrôles classiques), accessibilité.
6. Lenteur (règle 7) : ForAll(Sequence(CountRows(…))), Index dans les Items, source SharePoint dans une galerie (erreurs) ;
   calculs de table recalculés par ligne de galerie (avertissements, avec le coût des fonctions de A appelées).
7. Aucun total ni date du relevé écrit en dur dans les formules de A ou de B.
8. Simulation (interpréteur rounds/T20/B/pfx.py, complété ici en mémoire) sur rounds/T23/data/bu_par_bloc.txt : les
   402 lignes BU reconstituées (sommes par bloc réelles ; leur répartition par étage est simulée, deux variantes) ;
   ouverture de Scr_LocauxTB (OnVisible) ; une seule lecture ; sommes groupe, site, bloc identiques au fichier et à la
   consigne ; états : pendant la lecture, prêt, calcul absent, calcul ancien, dates mêlées, étages sans date, bord de
   minuit (flux en cours), liste illisible (première lecture et relecture), colonne absente, lecture tronquée ; ce que
   l'écran affiche dans chaque état (aucun total quand il n'y a rien de sûr ; la date du calcul quand il y en a).
Chaque échec est rangé : « C » (chaîne, essai), « À A », « À B », « hérité de v10 ». Les avertissements ne comptent pas.
Usage : python3 -B rounds/T23/C/essai_t23.py [--bouchons] [--autotest] [--ecrit]
  --bouchons : force les bouchons de C ; --autotest : injecte 13 fautes connues et vérifie que l'essai les voit ;
  --ecrit : écrit aussi l'appli assemblée dans rounds/T23/C/sortie/.
N'écrit que dans rounds/T23/C/ (.essai/ pour verif_studio, sortie/ avec --ecrit)."""
import contextlib
import importlib.util
import io
import os
import re
import sys
from datetime import datetime, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
NORAH = '/home/claude/norah'
sys.path.insert(0, f'{NORAH}/tools')
DATA = f'{NORAH}/rounds/T23/data/bu_par_bloc.txt'
CONSIGNE = f'{NORAH}/rounds/T23/CONSIGNE.md'
CONTRAT_A_MD = f'{NORAH}/rounds/T23/A/CONTRAT.md'
SRC_BU = 'Helora - Business Units'
ECRAN = 'Scr_LocauxTB'
PREFIXE = 'ltb_'
# variables d'interface de toute l'appli que A et B peuvent poser (elles existent dans v10 et gardent leur type)
GLOBAUX_PARTAGES = {'gNav', 'gMsg', 'gCharge', 'gRail', 'gSombre', 'gPal', 'gAnim', 'gDlgMetier'}
# défauts du contrat v1 de A (CONTRAT.md) : utilisés si t23_a.py ne publie pas ESSAI
ESSAI_DEFAUT = {
    'source': f"'{SRC_BU}'", 'charger': 'LocCharger()',
    'etat': 'gLocEtat', 'etat_lecture': 'lecture', 'etat_pret': 'pret', 'etat_erreur': 'erreur', 'erreur': 'gLocErreur',
    'groupe': 'gLocGroupe', 'sites': 'colLocSite', 'blocs': 'colLocBloc', 'cle_pole': 'Pole', 'cle_site': 'Site', 'cle_bloc': 'Bloc',
    'champs': {k: k for k in ('N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF')},
    'non_calc': 'NonCalc', 'calc_etat': 'LocCalcEtat()', 'calc_ok': 'ok', 'calc_jamais': 'jamais', 'calc_manque': 'manque',
    'calc_ecart': 'ecart', 'calc_texte': 'LocCalcTexte()', 'calc_alerte': 'LocCalcAlerte()', 'statut': 'LocStatut()',
    'limite': 'ProjLimiteLignes',
}
# colonnes du fichier bu_par_bloc.txt -> colonne interne SharePoint ; noms affichés possibles et leur source
FICHIER = ['MIHA_NbLocaux', 'MIHA_M2', 'MIHA_NbSurface', 'MIHA_ChampsRenseignes', 'MIHA_ChampsApplicables', 'MIHA_AmianteOui',
           'MIHA_AmianteRenseigne', 'MIHA_DangereuxOui', 'MIHA_DangereuxRenseigne', 'MIHA_RXOui', 'MIHA_RXRenseigne', 'MIHA_RF']
CHAMP_DE = dict(zip(FICHIER, ('N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF')))
CANDIDATS = {
    'Title': [('Title', 'nom interne')], 'field_1': [('Pôle', 'v10 (colBU)')], 'field_2': [('Site', 'v10')], 'field_3': [('Bloc', 'v10')],
    'field_4': [('Etage', 'v10')],
    'MIHA_NbLocaux': [('Locaux existants', 'consigne')], 'MIHA_M2': [('Surface renseignée (m²)', 'consigne')],
    'MIHA_NbSurface': [('Locaux avec surface', 'consigne')], 'MIHA_ChampsRenseignes': [('Champs renseignés', 'consigne')],
    'MIHA_ChampsApplicables': [('Champs applicables', 'consigne')], 'MIHA_RF': [('Locaux RF', 'consigne')],
    'MIHA_CalculeLe': [('Totaux calculés le', 'journal T12')],
    'MIHA_AmianteOui': [('Amiante Oui', 'A, non relevé')], 'MIHA_AmianteRenseigne': [('Amiante renseigné', 'A, non relevé')],
    'MIHA_DangereuxOui': [('Produits dangereux Oui', 'A, non relevé')],
    'MIHA_DangereuxRenseigne': [('Produits dangereux renseigné', 'A, non relevé')],
    'MIHA_RXOui': [('RX Oui', 'A, non relevé')], 'MIHA_RXRenseigne': [('RX renseigné', 'A, non relevé')],
}
for _k in list(CANDIDATS):
    if _k.startswith('MIHA_'):
        CANDIDATS[_k].append((_k, 'nom interne'))

ERR, AVERT = [], []


def doit(c, m, qui='C'):
    if not c and (qui, m) not in ERR:
        ERR.append((qui, m))
        print(f'  ÉCHEC [{qui}] :', m)
    return c


def avert(m, qui='C'):
    AVERT.append((qui, m))
    print(f'  avertissement [{qui}] :', m)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()):
        s.loader.exec_module(m)
    return m


# ====================================================================== lecture des formules
def sans_chaines(f):
    return re.sub(r'"(?:[^"]|"")*"', '""', f)


def chaines(f):
    return [m.group(0)[1:-1] for m in re.finditer(r'"(?:[^"]|"")*"', f)]


def formules_yaml(y):
    """{(contrôle, propriété): formule sans « = »} et [(nom, type, galerie parente, propriétés)]."""
    import yaml
    d = yaml.safe_load(y)['Screens']
    (nom_e, e), = d.items()
    props, ctls = {}, []
    for k, v in (e.get('Properties') or {}).items():
        props[(nom_e, k)] = str(v)[1:] if str(v).startswith('=') else str(v)

    def parc(enfants, gal):
        for it in enfants or []:
            for n, c in it.items():
                p = c.get('Properties') or {}
                ctls.append((n, c.get('Control', ''), gal, p))
                for k, v in p.items():
                    props[(n, k)] = str(v)[1:] if str(v).startswith('=') else str(v)
                parc(c.get('Children'), n if c.get('Control', '').startswith('Gallery') else gal)
    parc(e.get('Children'), None)
    return nom_e, props, ctls


def blocs_app(en):
    out = {}
    for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en):
        b = '\n'.join(l for l in b.split('\n') if not l.lstrip().startswith('//')).strip()
        if not b:
            continue
        m = re.match(r'([A-Za-z]\w*)', b)
        if m:
            out[m.group(1)] = b
    return out


def record_cles(f, fonction):
    """Clés des enregistrements passés à UpdateContext({…}) (ou au 3e argument de Navigate)."""
    cles = set()
    for m in re.finditer(rf'\b{fonction}\(', f):
        i = f.find('{', m.end())
        if i < 0:
            continue
        if fonction == 'Navigate':
            seg = f[m.end():i]
            if seg.count(',') < 2:
                continue
        prof, j, cur = 0, i, ''
        while j < len(f):
            c = f[j]
            if c in '({[':
                prof += 1
                if prof == 1:
                    j += 1
                    continue
            elif c in ')}]':
                prof -= 1
                if prof == 0:
                    break
            if prof == 1 and c == ',':
                cles.update(re.findall(r'^\s*([A-Za-z_]\w*)\s*:', cur))
                cur = ''
            else:
                cur += c
            j += 1
        cles.update(re.findall(r'^\s*([A-Za-z_]\w*)\s*:', cur))
    return cles


def noms_poses(fs):
    """Variables globales, collections et variables de contexte posées par une liste de formules."""
    g, c, x = set(), set(), set()
    for f in fs:
        s = sans_chaines(f)
        g.update(re.findall(r'\bSet\(\s*([A-Za-z_]\w*)', s))
        c.update(re.findall(r'\b(?:ClearCollect|Collect|Clear|RemoveIf|UpdateIf)\(\s*([A-Za-z_]\w*)', s))
        x.update(record_cles(s, 'UpdateContext'))
    return g, c, x


# ====================================================================== 0-1. assemblage
def assemble(bouchons, base=None):
    C = _charge('t23_c_essai', f'{ICI}/t23_c.py')
    base = base or C.base_v10()    # une seule régénération par processus : la chaîne v10 n'est pas idempotente (crochet T13)
    if base['ecarts'] and base.get('retard'):
        avert(f'v10/ sur disque en retard sur la chaîne tools/miha_t21.py ({len(base["ecarts"])} écart(s)) : régénération attendue ; '
              'la chaîne fait foi', 'v10')
    else:
        for e in base['ecarts']:
            doit(False, f'v10 modifié hors chaîne : {e}', 'v10')
    print(f'0. base : chaîne tools/miha_t21.py relue ({len(base["ecr"])} écrans et App.Formulas en, fr)',
          'identique à v10/' if not base['ecarts'] else ('; v10/ en retard' if base.get('retard') else 'ÉCARTS'))
    r = C.construit(bouchons=bouchons, base=base)
    r['C'] = C
    A, B = r['A'], r['B']
    r['bouchonA'], r['bouchonB'] = 'bouchons' in r['ca'], 'bouchons' in r['cb']
    print(f'1. couche A : {os.path.relpath(r["ca"], NORAH)}' + ('  (BOUCHON de C : A n\'a pas livré t23_a.py)' if r['bouchonA'] else ''))
    print(f'   écran B  : {os.path.relpath(r["cb"], NORAH)}' + ('  (BOUCHON de C : B n\'a pas livré t23_b.py)' if r['bouchonB'] else ''))
    # couches séparées pour attribuer chaque formule à A ou à B
    enA = A.formules(base['en'])
    bA, b0 = blocs_app(enA), blocs_app(base['en'])
    r['blocsA'] = {k: v for k, v in bA.items() if b0.get(k) != v}
    bAB = blocs_app(r['en'])
    r['blocsB'] = {k: v for k, v in bAB.items() if bA.get(k) != v}
    ecrA = {n: (A.ecran(n, y) if hasattr(A, 'ecran') else y) for n, y in base['ecr'].items()}
    nouvA = dict(A.nouveaux()) if hasattr(A, 'nouveaux') else {}
    r['ecr_par'] = {}
    for n, y in r['ecr'].items():
        if n in base['ecr'] and y == base['ecr'][n]:
            continue
        qui = 'A' if (n in nouvA or (n in base['ecr'] and base['bloc'](ecrA[n]) == y)) else 'B'
        r['ecr_par'][n] = qui
    return r


def statiques_yaml(r):
    import yaml
    from fxcheck import check
    T = r['base']['T']
    nb = 0
    for nom, y in r['ecr'].items():
        try:
            d = yaml.safe_load(y)
            doit(list(d['Screens']) == [nom], f'{nom} : le YAML ne décrit pas l\'écran {nom}', r['ecr_par'].get(nom, 'C'))
        except Exception as e:  # noqa: BLE001
            doit(False, f'{nom} : YAML invalide {e}', r['ecr_par'].get(nom, 'C'))
        for ln in y.split('\n'):
            m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', ln)
            if m and (': ' in m.group(3) or ' #' in m.group(3)):
                doit(False, f'{nom} : formule hors bloc |- ({ln.strip()[:60]})', 'C')
    nouv_mod, avant = {}, {}
    for nom, qui in r['ecr_par'].items():
        _, p, _ = formules_yaml(r['ecr'][nom])
        p0 = formules_yaml(r['base']['ecr'][nom])[1] if nom in r['base']['ecr'] else {}
        pb = formules_yaml(r['avant_c'][nom])[1] if nom in r.get('avant_c', {}) else p
        for k, f in p.items():
            if p0.get(k) != f:
                nouv_mod[(nom,) + k] = (f, qui if pb.get(k) == f else 'C')
                avant[(nom,) + k] = p0.get(k, '')
    r['avant'] = avant
    for k, (f, qui) in nouv_mod.items():
        nb += 1
        doit(check(f) == 'ok', f'{k[0]}.{k[1]}.{k[2]} : fxcheck {check(f)}', qui)
        try:
            T.to_fr(f)
        except Exception as e:  # noqa: BLE001
            doit(False, f'{k} : conversion FR {e}', qui)
    for nom, b in {**r['blocsA'], **r['blocsB']}.items():
        doit(check(b) == 'ok', f'App.Formulas {nom} : fxcheck {check(b)}', 'A' if nom in r['blocsA'] else 'B')
    doit(check(r['en']) == 'ok', 'App.Formulas entier : fxcheck', 'C')
    r['nouv_mod'] = nouv_mod
    print(f'   {len(r["ecr"])} écrans, YAML valides ; nouveaux : {", ".join(r["nouveaux"]) or "aucun"} ; changés depuis v10 : '
          f'{", ".join(r["changes"]) or "aucun"} ; {nb} formules d\'écran nouvelles ou modifiées et '
          f'{len(r["blocsA"])} + {len(r["blocsB"])} formules d\'App.Formulas (A + B) : fxcheck et FR')


# ====================================================================== 2. verif_studio
def verif(r):
    V = _charge('verif_studio_essai', f'{ICI}/verif_studio_v2.py')
    tmp = f'{ICI}/.essai'

    def pose(d, ecr, en):
        os.makedirs(f'{d}/screens', exist_ok=True)
        for f in os.listdir(f'{d}/screens'):
            os.remove(f'{d}/screens/{f}')
        for n, y in ecr.items():
            open(f'{d}/screens/{n}.yaml', 'w', encoding='utf-8').write(y)
        open(f'{d}/App.Formulas.en.pfx', 'w', encoding='utf-8').write(en)
    pose(tmp, r['ecr'], r['en'])
    pose(f'{tmp}/base', r['base']['ecr'], r['base']['en'])

    def lance(fichiers):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ok = V.main(fichiers)
        return ok, [l[3:] for l in buf.getvalue().split('\n') if l.startswith(' - ')]
    v10 = f'{tmp}/base'     # base = la chaîne (v10 régénéré), pas les fichiers de v10/ qui peuvent être en retard
    _, e0 = lance([f'{v10}/screens/{f}' for f in sorted(os.listdir(f'{v10}/screens'))] + [f'{v10}/App.Formulas.en.pfx'])
    _, e1 = lance([f'{tmp}/screens/{f}' for f in sorted(os.listdir(f'{tmp}/screens'))] + [f'{tmp}/App.Formulas.en.pfx'])
    herites = [e for e in e1 if e in e0]
    nouveaux = [e for e in e1 if e not in e0]
    for e in herites:
        if any(e.startswith(g + ' ') for liste in r['C'].CORRECTIONS_C.values() for g, _, _ in liste):
            doit(False, f'verif_studio : écart que C devait corriger, encore là : {e}', 'C')
    ou = {c[0]: n for n, y in r['ecr'].items() for c in formules_yaml(y)[2]}
    ou.update({n: n for n in r['ecr']})
    for e in nouveaux:
        ctl = e.split(' ')[0].split('.')[0]
        qui = 'A' if 'App.Formulas' in e else r['ecr_par'].get(ou.get(ctl), 'C')
        doit(False, f'verif_studio : {e}', qui)
    corriges = [e for e in e0 if e not in e1]
    print(f'2. verif_studio_v2 : {len(nouveaux)} écart(s) nouveau(x) ; {len(herites)} hérité(s) de v10 (non comptés) ; '
          f'{len(corriges)} écart(s) de v10 corrigé(s) par C')
    for e in corriges:
        print('     corrigé :', e)
    for e in herites:
        print('     hérité de v10 :', e)
    r['herites'] = herites


# ====================================================================== 3-7. noms, contrat, navigation, lenteur, en dur
def contrat_de(r):
    """Noms publiés par A : CONTRAT (dict ou liste) de t23_a.py ; sinon CONTRAT_B + GLOBAUX + COLLECTIONS + FX_NOMS (forme de
    T21) ; plus les noms entre accents graves de rounds/T23/A/CONTRAT.md quand A est le vrai module."""
    A = r['A']
    noms, champs, src = set(), set(), []
    c = getattr(A, 'CONTRAT', None)
    if isinstance(c, dict):
        noms |= set(c)
        champs |= {f for v in c.values() for f in (v or [])}
        src.append('CONTRAT (dict)')
    elif c:
        noms |= set(c)
        src.append('CONTRAT')
    if getattr(A, 'CONTRAT_B', None):
        noms |= set(A.CONTRAT_B) | set(getattr(A, 'GLOBAUX', ())) | set(getattr(A, 'FX_NOMS', ()))
        noms |= {x for x in getattr(A, 'COLLECTIONS', ()) if not x.endswith('Src')}
        src.append('CONTRAT_B + GLOBAUX + COLLECTIONS (hors …Src) + FX_NOMS')
    if getattr(A, 'TLOC_CHAMPS', None):
        champs |= {k for k, _ in A.TLOC_CHAMPS}
    if not r['bouchonA'] and os.path.exists(CONTRAT_A_MD):
        t = open(CONTRAT_A_MD, encoding='utf-8').read()
        md = set()
        for b in re.findall(r'`([^`]+)`', t):
            md.update(re.findall(r'\b(Loc[A-Z]\w*|colLoc\w*|gLoc\w*|TLoc\w*)\b', b))
        r['contrat_md'] = md
        if not noms:
            noms = md
        src.append('CONTRAT.md')
    return noms, champs, ' + '.join(src) + ' de ' + os.path.basename(r['ca']) if src else 'aucun contrat publié'


def noms_et_contrat(r):
    base = r['base']
    # --- noms existants dans v10
    ctl10, f10 = {}, []
    for n, y in base['ecr'].items():
        _, p, cs = formules_yaml(y)
        for c in cs:
            ctl10[c[0]] = n
        f10 += list(p.values())
    b10 = blocs_app(base['en'])
    g10, c10, _ = noms_poses(f10 + list(b10.values()))
    # état d'interface posé de la même façon sur au moins 3 écrans de v10 (en-tête, recherche) : partagé, même type
    nb_ecr = {}
    for n, y in base['ecr'].items():
        g1, c1, _ = noms_poses(list(formules_yaml(y)[1].values()))
        for x in g1 | c1:
            nb_ecr[x] = nb_ecr.get(x, 0) + 1
    partages = {x for x, k in nb_ecr.items() if k >= 3} | GLOBAUX_PARTAGES
    exist = set(b10) | g10 | c10 | set(ctl10) | set(base['ecr'])
    # --- contrôles de toute l'appli
    tous, par_ecran = {}, {}
    for n, y in r['ecr'].items():
        _, p, cs = formules_yaml(y)
        par_ecran[n] = (p, cs)
        for c in cs:
            doit(c[0] not in tous, f'contrôle {c[0]} présent dans {tous.get(c[0])} et {n}', r['ecr_par'].get(n, 'C'))
            tous[c[0]] = n
    for n, (p, cs) in par_ecran.items():
        for c in cs:
            if n == ECRAN:
                doit(c[0].startswith(PREFIXE), f'{ECRAN} : contrôle {c[0]} sans le préfixe {PREFIXE}', 'B')
            else:
                doit(not c[0].startswith(PREFIXE), f'{n} : contrôle {c[0]} avec le préfixe {PREFIXE} réservé à {ECRAN}', r['ecr_par'].get(n, 'C'))
                if c[0] not in ctl10:
                    pre = re.match(r'([a-z]+_)', next(iter(k for k in ctl10 if ctl10[k] == n), 'x_')).group(1)
                    doit(c[0].startswith(pre), f'{n} : contrôle ajouté {c[0]} sans le préfixe {pre} de l\'écran', r['ecr_par'].get(n, 'C'))
    print(f'3. noms : {len(tous)} contrôles uniques dans {len(r["ecr"])} écrans ; préfixe {PREFIXE} seulement dans {ECRAN}')
    # --- noms globaux nouveaux de A et de B
    fA = list(r['blocsA'].values()) + [f for k, (f, q) in r['nouv_mod'].items() if q == 'A']
    fB = list(r['blocsB'].values()) + [f for k, (f, q) in r['nouv_mod'].items() if q == 'B']
    r['fA'], r['fB'] = fA, fB
    for qui in ('A', 'B'):
        blocs = r['blocsA'] if qui == 'A' else r['blocsB']
        g, c = set(), set()
        for k, (f, q) in r['nouv_mod'].items():
            if q == qui:
                g1, c1, _ = noms_poses([f])
                g0, c0, _ = noms_poses([r['avant'].get(k, '')])
                g |= g1 - g0
                c |= c1 - c0
        g1, c1, _ = noms_poses(list(blocs.values()))
        g0, c0, _ = noms_poses([b10.get(n, '') for n in blocs])
        g |= g1 - g0
        c |= c1 - c0
        for n in sorted(set(blocs) - set(b10)):
            doit(n not in exist, f'{qui} définit {n}, nom déjà employé dans v10', qui)
        for n in sorted(g - partages):
            if n == 'gLoc':
                doit(False, f'{qui} pose gLoc : ce nom existe dans v10 avec un autre type (Scr_Local : Set(gLoc, LookUp(colLocaux, '
                     'Title = gCleLocal)), 4 fois ; Scr_Relire lit gLoc.Project_Info) ; Studio refuse deux types pour une '
                     'variable globale : renommer (le code de A emploie gLocNav)', qui)
            elif n in g10:
                doit(False, f'{qui} pose {n}, variable globale déjà posée dans v10 (type à vérifier)', qui)
        for n in sorted(c - partages):
            doit(n not in c10, f'{qui} écrit la collection {n}, déjà employée dans v10', qui)
    # --- contrat
    noms_c, champs_c, src_c = contrat_de(r)
    r['contrat'] = (noms_c, champs_c, src_c)
    motif = r'\b(Loc[A-Z]\w*|colLoc\w*|gLoc\w*|TLoc\w*)\b'
    defA = set(r['blocsA']) | noms_poses(fA)[0] | noms_poses(fA)[1]
    defA |= {m.group(1) for b in r['blocsA'].values() for m in [re.match(r'(\w+)\s*:=', b)] if m}
    if noms_c:
        manquent = sorted(n for n in noms_c if n not in defA and n not in exist)
        doit(not manquent, f'contrat ({src_c}) : noms annoncés mais non définis par A : {manquent[:12]}', 'A')
    md = r.get('contrat_md', set())
    if md:
        absents = sorted(n for n in md if n not in defA and n not in exist and not n.endswith('Src'))
        doit(not absents, f'CONTRAT.md annonce des noms que t23_a.py ne définit pas : {absents[:12]}', 'A')
        t_md = open(CONTRAT_A_MD, encoding='utf-8').read()
        if 'gLoc' in md and not re.search(r'gLoc`?\*{0,2}\s+devient', t_md):
            doit(False, 'CONTRAT.md annonce gLoc (TLocNav) : gLoc existe dans v10 (enregistrement HEL-ISE de Scr_Local) ; '
                 'le code de A pose gLocNav : mettre CONTRAT.md à jour', 'A')
    utilises = set()
    for k, (f, q) in r['nouv_mod'].items():
        if q == 'B':
            utilises |= set(re.findall(motif, sans_chaines(f))) - set(re.findall(motif, sans_chaines(r['avant'].get(k, ''))))
    for b in r['blocsB'].values():
        utilises |= set(re.findall(motif, sans_chaines(b)))
    utilises -= (exist - {'gLoc'})
    hors = sorted(u for u in utilises if u not in noms_c)
    doit(not hors, f'B emploie des noms absents du contrat de A ({src_c}) : {hors}', 'B')
    # champs : ceux des types publiés par A (TLoc, TLocRisque, TLocDefaut…) et du contrat
    for b in r['blocsA'].values():
        m = re.match(r'(\w+)\s*:=\s*Type\((.*)\)\s*;?\s*$', b, re.S)
        if m:
            champs_c |= set(re.findall(r'(\w+)\s*:\s*\[?\w', m.group(2)))
    if champs_c:
        lus_g = set()
        for k, (f, q) in r['nouv_mod'].items():
            if q == 'B':
                lus_g |= set(re.findall(r'\b(gLoc\w*)\.(\w+)', sans_chaines(f)))
        for v in sorted(lus_g):
            if v[0] in noms_c:
                doit(v[1] in champs_c, f'B lit {v[0]}.{v[1]}, champ absent des types publiés par A', 'B')
        for n in [k for k, q in r['ecr_par'].items() if q == 'B']:
            p, cs = par_ecran[n]
            for g in [c for c in cs if c[1].startswith('Gallery')]:
                it = sans_chaines(p.get((g[0], 'Items'), ''))
                if (n, g[0], 'Items') not in {k[:3] for k in r['nouv_mod']} or re.search(r'\b(ForAll|AddColumns|Table|Ungroup|GroupBy)\(', it):
                    continue
                if not (set(re.findall(motif, it)) & noms_c):
                    continue
                lus = {x for c in cs if c[2] == g[0] for k, f in p.items() if k[0] == c[0] for x in re.findall(r'ThisItem\.(\w+)', f)}
                doit(lus <= champs_c, f'{g[0]} : ThisItem.{sorted(lus - champs_c)} hors des types publiés par A', 'B')
    direct = [f for f in fB if re.search(rf"'{SRC_BU}'|'HEL-ISE'|\bMIHA_\w+|\bcolBU\b", sans_chaines(f))]
    doit(not direct, f'B lit lui-même une source ou des colonnes de calcul ({len(direct)} formule(s)) : passer par la couche de A', 'B')
    print(f'4. contrat : {len(noms_c)} noms ({src_c}) ; B en emploie {len(utilises)} : '
          f'{", ".join(sorted(utilises)[:14])}{" …" if len(utilises) > 14 else ""}')
    # --- navigation et entrées
    ecrans = set(r['ecr'])
    for n, y in r['ecr'].items():
        for cible in re.findall(r'\bNavigate\(\s*([A-Za-z_]\w*)', sans_chaines(y)):
            doit(cible in ecrans, f'{n} : Navigate vers {cible}, écran inexistant', r['ecr_par'].get(n, 'C'))
    for cible in re.findall(r'\bNavigate\(\s*([A-Za-z_]\w*)', sans_chaines(r['en'])):
        doit(cible in ecrans, f'App.Formulas : Navigate vers {cible}, écran inexistant', 'A')
    vers = {n for n, y in r['ecr'].items() if re.search(rf'Navigate\(\s*{ECRAN}\b', sans_chaines(y))}
    doit(ECRAN in r['ecr'], f'{ECRAN} absent de l\'appli', 'B')
    doit('Scr_Pole' in vers, f'entrée : aucun Navigate({ECRAN}…) sur Scr_Pole', 'B')
    rail = vers - {'Scr_Pole', ECRAN}
    doit(bool(rail) or re.search(rf'Navigate\(\s*{ECRAN}\b', sans_chaines(r['en'])),
         f'entrée dans le rail : aucun écran (hors Scr_Pole) ne mène à {ECRAN}', 'B')
    if ECRAN in r['ecr']:
        p, cs = par_ecran[ECRAN]
        clics = [f for (c, k), f in p.items() if k == 'OnSelect' and re.search(r'Navigate\(\s*(Scr_Coupe|Scr_Etage)\b', f)]
        doit(bool(clics), f'{ECRAN} : aucun clic vers la coupe ou l\'étage (Scr_Coupe, Scr_Etage)', 'B')
        for f in clics:
            doit('Set(gNav' in f, f'{ECRAN} : clic vers la coupe sans Set(gNav, …) avant le Navigate', 'B')
        # règle 6 : variables de contexte lues sur l'écran, posées par UpdateContext sur ce même écran
        tout = ' '.join(sans_chaines(f) for f in p.values())
        lues = set(re.findall(r'\b(loc[A-Z]\w*)\b', tout))
        posees = record_cles(tout, 'UpdateContext')
        doit(lues <= posees, f'{ECRAN} : variables de contexte lues sans UpdateContext sur l\'écran : {sorted(lues - posees)}', 'B')
        # règle 8 : contrôles classiques ; propriétés refusées par Studio
        types10 = {c[1] for n in base['ecr'] for c in formules_yaml(base['ecr'][n])[2]}
        nv = {c[1] for c in cs} - types10
        doit(not nv, f'{ECRAN} : types de contrôle absents du reste de l\'appli : {sorted(nv)}', 'B')
        refus = {'Rectangle@': {'RadiusTopLeft', 'RadiusTopRight', 'RadiusBottomLeft', 'RadiusBottomRight', 'HoverBorderColor'},
                 'Label@': {'AccessibleLabel'}}
        for c in cs:
            for pre, ks in refus.items():
                if c[1].startswith(pre):
                    doit(not (ks & set(c[3])), f'{c[0]} : propriété(s) refusée(s) par Studio au collage : {sorted(ks & set(c[3]))}', 'B')
        # accessibilité
        for c in cs:
            if 'OnSelect' in c[3] and str(c[3]['OnSelect']).strip() != '=false' and c[1].startswith(('Rectangle', 'Image')):
                doit('AccessibleLabel' in c[3] and 'TabIndex' in c[3], f'{c[0]} : cliquable sans AccessibleLabel ou TabIndex', 'B')
        doit(any('Heading1' in str(c[3].get('Role', '')) for c in cs), f'{ECRAN} : aucun titre de niveau 1 (Role = TextRole.Heading1)', 'B')
        if not any('Live.' in str(c[3].get('Live', '')) for c in cs):
            avert(f'{ECRAN} : aucune région Live : l\'état de la lecture n\'est pas annoncé', 'B')
        noms_ch = [re.match(r'(\w+)\(', r['ES'][k]).group(1) for k in ('ouvrir', 'charger') if r['ES'].get(k)]
        doit(any(re.search(rf'\b{n}\(', p.get((ECRAN, 'OnVisible'), '')) for n in noms_ch),
             f'{ECRAN}.OnVisible n\'appelle ni {" ni ".join(noms_ch)} (chargement de A)', 'B')
    print(f'5. navigation : cibles existantes ; entrées vers {ECRAN} depuis {sorted(vers) or "aucun écran"}')
    # --- lenteur (règle 7)
    sources = {SRC_BU, 'HEL-ISE', 'Liste des sites', 'Liste des pôles', 'MIHA - Journal des locaux', 'MIHA - Index de recherche',
               'Heloise - Room Change Request', 'Heloise - Room Change Request Details', 'MIHA - Paramètres'}
    for f in f10 + list(b10.values()):
        sources.update(re.findall(r"(?:ClearCollect\(\s*\w+\s*,\s*(?:Filter\(|ShowColumns\(|Sort\()?\s*|LookUp\(|Filter\()'([^']+)'", f))
    lourdes = {}
    for nom, b in {**r['blocsA'], **r['blocsB']}.items():
        if re.search(r'\b(GroupBy|ForAll|Sequence|Sort|SortByColumns|AddColumns|Distinct)\(', b) and re.search(r'\b(colLocBU|colLocBloc|colLocSrc)\b', b):
            lourdes[nom] = True
    for qui, fs in (('A', fA), ('B', fB)):
        for f in fs:
            s = re.sub(r'\s+', '', sans_chaines(f))
            doit('ForAll(Sequence(CountRows(' not in s, f'{qui} : ForAll(Sequence(CountRows(…))) ({f[:70]}…)', qui)
    nb_par_ligne = 0
    nm = {(k[0], k[1], k[2]): q for k, (f, q) in r['nouv_mod'].items()}
    for n in r['ecr_par']:
        p, cs = par_ecran[n]
        gals = {c[0] for c in cs if c[1].startswith('Gallery')}
        parent = {c[0]: c[2] for c in cs}
        for (c, k), f in p.items():
            q = nm.get((n, c, k))
            if q is None:
                continue
            s = sans_chaines(f)
            if c in gals and k == 'Items':
                doit('Index(' not in s, f'{c}.Items : Index( dans les Items d\'une galerie', q)
                for src in sources:
                    doit(f"'{src}'" not in f, f"{c}.Items : source SharePoint '{src}' lue par la galerie (requête à chaque rendu)", q)
                if re.search(r'\b(GroupBy|Ungroup|AddColumns|ForAll)\(', s):
                    avert(f'{c}.Items : GroupBy, AddColumns ou ForAll dans les Items (à précalculer une fois)', q)
            if parent.get(c) is None or k in ('OnSelect', 'OnChange', 'OnVisible', 'OnTimerEnd'):
                continue
            for src in sources:
                doit(f"'{src}'" not in f, f"{c}.{k} : source SharePoint '{src}' lue à chaque ligne de {parent[c]}", q)
            t = re.sub(r'ThisItem\.\w+', 'x', s)
            if re.search(r'\b(Filter|LookUp|CountIf|Sum|GroupBy|AddColumns|Distinct|ForAll|Sort|Concat)\(\s*(col\w+|\w+\(\))', t):
                nb_par_ligne += 1
                avert(f'{c}.{k} : calcul de table à chaque ligne de {parent[c]} ({f[:60]}…)', q)
            for fn in set(re.findall(r'\b([A-Z]\w*)\(', s)):
                if fn in lourdes:
                    nb_par_ligne += 1
                    avert(f'{c}.{k} : {fn}() parcourt colLocBU ou colLocBloc à chaque ligne de {parent[c]}', q)
    print(f'6. lenteur : aucune ForAll(Sequence(CountRows…)) ni Index dans les Items ni source dans une galerie ; '
          f'{nb_par_ligne} calcul(s) par ligne signalés')
    # --- en dur (7)
    refs = references()
    for qui, fs in (('A', fA), ('B', fB)):
        for f in fs:
            s = re.sub(r'[\s  .,]', '', f)
            for nom, v in refs['nombres'].items():
                doit(v not in s, f'{qui} : total du relevé écrit en dur ({nom} = {v}) dans « {f[:60]}… »', qui)
            for ch in chaines(f):
                c2 = re.sub(r'[\s  ]', '', ch)
                for v in refs['petits']:
                    doit(not re.search(rf'(?<!\d){v}(?!\d)', c2), f'{qui} : nombre du relevé ({v}) écrit dans un texte « {ch[:50]} »', qui)
                if re.search(r'(?:10/12/2026|2026-12-10|2026-12-09T23)', ch) and not re.search(r'relevé|contrôle|Constat du', ch):
                    doit(False, f'{qui} : date du calcul de la nuit écrite dans un texte « {ch[:50]} »', qui)
    print('7. en dur : aucun total du relevé ni date du calcul dans les formules de A et B' if not [e for e in ERR if 'en dur' in e[1] or 'relevé (' in e[1]] else '7. en dur : écarts ci-dessus')


# ====================================================================== données réelles
def references():
    """Totaux tirés de la consigne et du fichier (jamais écrits dans ce script)."""
    t = re.sub(r'\s+', ' ', open(CONSIGNE, encoding='utf-8').read())
    m = re.search(r'Sommes au 10/12 00 h : ([\d  ]+) locaux, ([\d  ,]+) m², ([\d  ]+) avec surface, champs ([\d  ]+) / ([\d  ]+) '
                  r'\(([\d,]+) %\), Amiante Oui (\d+), Dangereux Oui (\d+), RX Oui (\d+), RF (\d+)', t)
    n = lambda x: re.sub(r'[^\d,]', '', x)  # noqa: E731
    g = [n(x) for x in m.groups()]
    cons = {'N': float(g[0]), 'M2': float(g[1].replace(',', '.')), 'NSurf': float(g[2]), 'CR': float(g[3]), 'CA': float(g[4]),
            'AmO': float(g[6]), 'PdO': float(g[7]), 'RxO': float(g[8]), 'RF': float(g[9])}
    lignes = int(re.search(r'\((\d+) lignes, une par étage', t).group(1))
    nombres = {'locaux': g[0], 'm2': g[1].split(',')[0], 'surface': g[2], 'champs': g[3], 'applicables': g[4]}
    return {'consigne': cons, 'lignes': lignes, 'nombres': nombres, 'petits': [g[9], str(lignes)]}


def lit_fichier():
    blocs = []
    for l in open(DATA, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        pole, site, bloc, k, vals = l.strip().split('|')
        v = [float(x) for x in vals.split(',')]
        blocs.append({'Pole': pole, 'Site': site, 'Bloc': bloc, 'k': int(k), **dict(zip(FICHIER, v))})
    ent = open(DATA, encoding='utf-8').read()
    tot = re.search(r'Totaux : (\d+) lignes, ([\d  ]+) locaux', ent)
    return blocs, int(tot.group(1)), float(re.sub(r'\D', '', tot.group(2)))


def colonnes_de_A(r):
    """Noms des colonnes de la BU que lit la couche de A (ShowColumns), rapprochés des noms relevés."""
    fA = ' '.join(r['blocsA'].values())
    m = re.search(rf"ShowColumns\(\s*'{re.escape(SRC_BU)}'\s*,", fA)
    noms_a = []
    if m:
        i, prof, cur = m.end(), 1, ''
        while i < len(fA) and prof:
            c = fA[i]
            if c == "'":
                j = fA.find("'", i + 1)
                cur += fA[i:j + 1]
                i = j + 1
                continue
            if c == '(':
                prof += 1
            elif c == ')':
                prof -= 1
                if prof == 0:
                    break
            if c == ',' and prof == 1:
                noms_a.append(cur.strip().strip("'"))
                cur = ''
            else:
                cur += c
            i += 1
        noms_a.append(cur.strip().strip("'"))
    else:
        avert(f"A ne lit pas « {SRC_BU} » par ShowColumns (toutes les colonnes : requête plus lourde, et colonnes MIHA_* "
              "peut-être absentes avec la sélection explicite des colonnes de Power Apps)", 'A')
    choix, inconnus, sources = {}, [], {}
    tous = {nm: (k, s) for k, cs in CANDIDATS.items() for nm, s in cs}
    for nm in noms_a:
        if nm in tous:
            k, s = tous[nm]
            choix[k] = nm
            sources[nm] = s
        else:
            inconnus.append(nm)
    for k, cs in CANDIDATS.items():
        choix.setdefault(k, cs[0][0])
    doit(not inconnus, f'A lit des colonnes inconnues des relevés : {inconnus}', 'A')
    non_rel = sorted(nm for nm, s in sources.items() if 'non relevé' in s)
    if non_rel:
        avert(f'noms affichés lus par A sans relevé dans le dépôt (à relever dans Studio) : {non_rel}', 'A')
    return choix, noms_a


def lignes_bu(blocs, choix, variante='premier', calc=None, sans_date=(), sans_col=None):
    """402 lignes BU reconstituées : sommes par bloc réelles ; répartition par étage SIMULÉE (variante)."""
    out, i = [], 0
    for b in blocs:
        k = b['k']
        parts = [dict.fromkeys(FICHIER, 0.0) for _ in range(k)]
        for c in FICHIER:
            v = b[c]
            if variante == 'premier' or k == 1:
                parts[0][c] = v
            elif variante == 'dernier':
                parts[-1][c] = v
            else:   # moitiés : arrondi bas / haut, sans jamais Oui > renseigné
                if c == 'MIHA_M2':
                    continue
                parts[0][c], parts[1][c] = v - v // 2, v // 2
        if variante == 'moities' and k > 1:
            m2 = b['MIHA_M2']
            if parts[1]['MIHA_NbSurface'] == 0:
                parts[0]['MIHA_M2'] = m2
            else:
                parts[1]['MIHA_M2'] = round(m2 / 2, 1)
                parts[0]['MIHA_M2'] = round(m2 - parts[1]['MIHA_M2'], 1)
        for j in range(k):
            i += 1
            etage = f'N{j:02d}'
            row = {'ID': float(i), choix['Title']: f"{b['Site']}/{b['Bloc']}/{etage}", choix['field_1']: b['Pole'],
                   choix['field_2']: b['Site'], choix['field_3']: b['Bloc'], choix['field_4']: etage}
            nd = (b['Site'], b['Bloc'], j) in sans_date
            for c in FICHIER:
                row[choix[c]] = None if (calc is None or nd) else parts[j][c]
            row[choix['MIHA_CalculeLe']] = None if nd else (calc(i) if callable(calc) else calc)
            if sans_col:
                row.pop(choix[sans_col], None)
            out.append(row)
    return out


# ====================================================================== 8. interpréteur
def interprete():
    pfx = _charge('pfx_t23c', f'{NORAH}/rounds/T20/B/pfx.py')
    pfx.ENUMS.update({'TraceSeverity', 'TextRole', 'Live'})
    fmt0 = pfx.fmt_nombre

    def fmt_nombre(x, f):
        s = fmt0(x, f)
        if '#,##0' in f or '# ##0' in f:
            neg = s.startswith('-')
            ent, _, dec = s.lstrip('-').partition('.')
            s = ('-' if neg else '') + f'{int(ent):,}'.replace(',', ' ') + (',' + dec if dec else '')
        return s
    pfx.fmt_nombre = fmt_nombre

    class Liste(pfx.Liste):
        def __init__(s, nom, lignes, crochet=None):
            super().__init__(nom, lignes)
            s.crochet = crochet

        def lire(s):
            if s.crochet:
                s.crochet()
            return super().lire()

    def ts(v):
        return v.timestamp() if isinstance(v, datetime) else pfx.nombre(v)

    class RT(pfx.Runtime):
        def __init__(s, *a, **k):
            super().__init__(*a, **k)
            s.effets, s.traces, s.navs, s.focus = set(), [], [], None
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

        def invalide(s):
            for n in s.dyn:
                s.nommees.pop(n, None)

        def appel(s, f, args, cx):
            E = lambda a, c=cx: s.eval(a, c)  # noqa: E731
            if f in s.effets:
                params, corps = s.udf[f]
                vals = [E(a) for a in args]
                r = s.eval(pfx.analyse(corps), pfx.Ctx(s, None, None, [dict(zip(params, vals))], True))
                s.invalide()
                return r
            if f in ('Min', 'Max', 'Average') and len(args) == 2:
                t = s.eval(args[0][1], cx) if args[0][0] == 'as' else E(args[0])
                if isinstance(t, (list, pfx.Liste)):
                    t = t.lire() if isinstance(t, pfx.Liste) else t
                    nom = args[0][2] if args[0][0] == 'as' else None
                    vals = [s.eval(args[1], c2) for r, c2 in s._par_ligne(t, nom, cx)]
                    vals = [v for v in vals if v is not None and v != '']
                    if not vals:
                        return None
                    if f == 'Average':
                        return sum(pfx.nombre(v) for v in vals) / len(vals)
                    return (min if f == 'Min' else max)(vals, key=ts)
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
            if f == 'RenameColumns':
                t = pfx.table_de(E(args[0]))
                m = {args[i][1]: args[i + 1][1] for i in range(1, len(args) - 1, 2)}
                return [{m.get(k, k): v for k, v in r.items()} for r in t]
            if f == 'Concurrent':
                for a in args:
                    E(a)
                return True
            if f == 'Trace':
                s.traces.append([E(a) for a in args])
                return True
            if f == 'SetFocus':
                s.focus = args[0][1]
                return True
            if f == 'Navigate':
                if not cx.comport:
                    raise pfx.Err('Navigate hors comportement')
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
                pas = {'Milliseconds': timedelta(milliseconds=1), 'Seconds': timedelta(seconds=1), 'Minutes': timedelta(minutes=1),
                       'Hours': timedelta(hours=1), 'Days': timedelta(days=1)}
                for k, p in pas.items():
                    if u.endswith(k):
                        return d + n * p
                raise pfx.Err(f'DateAdd : unité {u} non simulée')
            if f == 'DateDiff':
                a, b = v[0], v[1]
                u = str(v[2]) if len(v) > 2 else 'TimeUnit.Days'
                if a is None or b is None:
                    return None
                if u.endswith('Days'):
                    return float((b.date() - a.date()).days)
                sec = (b - a).total_seconds()
                div = {'Milliseconds': 0.001, 'Seconds': 1, 'Minutes': 60, 'Hours': 3600}
                for k, d in div.items():
                    if u.endswith(k):
                        return float(int(sec / d))
                raise pfx.Err(f'DateDiff : unité {u} non simulée')
            if f in ('Year', 'Month', 'Day', 'Hour', 'Minute'):
                return None if v[0] is None else float(getattr(v[0], f.lower()))
            if f == 'Date':
                return datetime(int(pfx.nombre(v[0])), int(pfx.nombre(v[1])), int(pfx.nombre(v[2])))
            if f == 'DateTime':
                x = [int(pfx.nombre(a)) for a in v] + [0] * (6 - len(v))
                return datetime(*x[:6])
            if f == 'Time':
                x = [int(pfx.nombre(a)) for a in v] + [0] * (3 - len(v))
                return timedelta(hours=x[0], minutes=x[1], seconds=x[2])
            if f == 'DateTimeValue' or f == 'DateValue':
                if v[0] in (None, ''):
                    return None
                try:
                    return datetime.fromisoformat(pfx.texte(v[0]).replace('Z', ''))
                except ValueError:
                    raise pfx.Err(f'{f} : « {v[0]} » illisible')
            if f == 'IsToday':
                return v[0] is not None and v[0].date() == s.maintenant.date()
            if f == 'Sqrt':
                return pfx.nombre(v[0]) ** 0.5
            return super().fn_simple(f, v)

    return pfx, Liste, RT


class Sim:
    """Une ouverture de Scr_LocauxTB sur des lignes BU données."""

    def __init__(s, r, I, lignes, maintenant, crochet=None):
        s.r, s.ES = r, r['ES']
        s.pfx, Liste, RT = I
        s.bu = Liste(SRC_BU, lignes, crochet)
        vides = [Liste(n, []) for n in ('MIHA - Journal des locaux', 'Heloise - Room Change Request', 'Heloise - Room Change Request Details',
                                         'MIHA - Index de recherche', 'HEL-ISE')]
        ecr = [r['ecr'][ECRAN]] if ECRAN in r['ecr'] else []
        s.rt = RT(r['en'], ecr, [s.bu] + vides, maintenant=maintenant)
        rt = s.rt
        rt.glob['gSombre'] = True
        rt.glob['gPal'] = rt.nommee('PalSombre')
        rt.glob['gNav'] = rt.formule('NavVide()')
        rt.glob['gCharge'] = ''
        rt.glob['gMsg'] = ''
        rt.cols['colSites'] = SITES_SIMULES()
        rt.cols['colPoles'] = POLES_SIMULES()
        rt.cols['colBU'] = [{'Pôle': l.get('Pôle'), 'Site': l.get('Site'), 'Bloc': l.get('Bloc'), 'Etage': l.get('Etage'), 'Title': l.get('Title')}
                            for l in lignes]

    def ouvre(s):
        e = s.rt.ecrans[ECRAN]
        s.rt.eval(s.pfx.analyse(e.props['OnVisible'][1:]), s.pfx.Ctx(s.rt, comport=True))
        s.rt.invalide()

    def charge(s):
        s.rt.formule(s.ES['charger'], comport=True)
        s.rt.invalide()

    def val(s, expr):
        return s.rt.formule(expr)

    def etat(s):
        return s.val(s.ES['etat'])

    def groupe(s):
        return s.val(s.ES['groupe'])

    def textes(s):
        """Textes visibles de Scr_LocauxTB (étiquettes, y compris dans les galeries), et erreurs de rendu."""
        rt, pfx = s.rt, s.pfx
        out, err = [], []

        def visible(c, item):
            if 'Visible' not in c.props:
                return True
            return pfx.vrai(rt.prop(c, 'Visible', item))

        def parc(c, item):
            try:
                if not visible(c, item):
                    return
                if c.galerie and item is None:
                    for it in rt.items(c)[:80]:
                        for e in c.enfants:
                            parc(e, it)
                    return
                if 'Text' in c.props and c.type.startswith(('Label', 'Classic/Button', 'Text')):
                    out.append((c.nom, pfx.texte(rt.prop(c, 'Text', item)).replace(' ', ' ')))
                for e in c.enfants:
                    if not c.galerie:
                        parc(e, item)
            except pfx.Err as x:
                err.append(f'{c.nom} : {x}')
        if ECRAN in rt.ecrans:
            for c in rt.ecrans[ECRAN].enfants:
                parc(c, None)
        return out, err


def SITES_SIMULES():
    """Liste des sites : codes et pôles de rounds/DONNEES_REELLES.md (8/12) ; ID et nom complet non relevés (vides)."""
    t = open(f'{NORAH}/rounds/DONNEES_REELLES.md', encoding='utf-8').read()
    out = []
    for pole, ligne in re.findall(r'^\s+- (PO\d|HEL) \(\d+[^)]*\) : (.*)$', t, re.M):
        for code in re.findall(r'\b([A-Z]{2,4})\b(\*)?', ligne):
            out.append({'ID': None, 'Nom': code[0], 'Pôle': {'Value': pole}, 'Statut': {'Value': 'Inactif' if code[1] else 'Actif'},
                        'nom complèt': None, 'Title': code[0]})
    return out


def POLES_SIMULES():
    t = open(f'{NORAH}/rounds/DONNEES_REELLES.md', encoding='utf-8').read()
    m = re.search(r'Pôles : (.*?)\.\n', t)
    return [{'Title': a, 'Description': b.strip()} for a, b in re.findall(r'(PO\d|HEL) ([^,]+)', m.group(1))]


def nb_motif(x):
    s = f'{int(round(x)):d}'
    if len(s) <= 3:
        return rf'(?<![\d,.]){s}(?![\d])'
    return rf'(?<![\d,.]){s[:-3]}\D{{0,2}}{s[-3:]}(?![\d])'


def simulation(r, I):
    ES = r['ES']
    blocs, nlig, ntot = lit_fichier()
    r['nlig'] = nlig
    refs = references()
    choix, noms_a = colonnes_de_A(r)
    f = {c: sum(b[c] for b in blocs) for c in FICHIER}
    print(f'8. simulation : {os.path.relpath(DATA, NORAH)} : {len(blocs)} blocs, {sum(b["k"] for b in blocs)} lignes BU, '
          f'{int(f["MIHA_NbLocaux"])} locaux (en-tête : {nlig} lignes, {int(ntot)} locaux)')
    doit(sum(b['k'] for b in blocs) == nlig == refs['lignes'], 'fichier : nombre de lignes BU ≠ en-tête ou consigne', 'C')
    doit(f['MIHA_NbLocaux'] == ntot, 'fichier : somme des locaux ≠ en-tête', 'C')
    for k, v in refs['consigne'].items():
        c = [x for x in FICHIER if CHAMP_DE[x] == k][0]
        doit(abs(f[c] - v) < 0.05, f'fichier ≠ consigne pour {k} : {f[c]} / {v}', 'C')
    champs = ES['champs']
    noms_c = r.get('contrat', (set(),))[0]
    cs, cb, cp = ES['cle_site'], ES['cle_bloc'], ES['cle_pole']
    calc = datetime(2026, 12, 10, 0, 0, 15)   # MIHA_CalculeLe 2026-12-09T23:00:15Z, heure de Bruxelles (UTC+1 en décembre)
    matin = datetime(2026, 12, 10, 8, 0)
    attendu_site, attendu_bloc = {}, {}
    for b in blocs:
        for c in FICHIER:
            attendu_site.setdefault((b['Pole'], b['Site']), dict.fromkeys(FICHIER, 0.0))[c] += b[c]
            attendu_bloc[(b['Pole'], b['Site'], b['Bloc'])] = b

    def compare(obt, att, ou, qui='A'):
        ok = True
        for c in FICHIER:
            k = champs.get(CHAMP_DE[c])
            if k is None:
                continue
            v = obt.get(k) if isinstance(obt, dict) else None
            ok &= doit(v is not None and abs(s_nb(v) - att[c]) < 0.05, f'{ou} : {k} = {v} au lieu de {att[c]}', qui)
        return ok

    def s_nb(v):
        return float(v) if isinstance(v, (int, float)) else float('nan')

    def montre_n(s, n):
        t, e = s.textes()
        return any(re.search(nb_motif(n), x) for _, x in t), t, e

    # --- pendant la lecture (première ouverture)
    vu = {}

    def pendant():
        S = vu['S']
        vu['etat'] = S.etat()
        vu['charge'] = S.rt.glob.get('gCharge')
        vu['montre'], vu['textes'], vu['err'] = montre_n(S, f['MIHA_NbLocaux'])
    for variante in ('premier', 'moities', 'dernier'):
        L = lignes_bu(blocs, choix, variante, calc)
        S = Sim(r, I, L, matin, pendant if variante == 'premier' else None)
        vu['S'] = S
        try:
            S.ouvre()
        except Exception as e:  # noqa: BLE001
            doit(False, f'ouverture de {ECRAN} ({variante}) : {type(e).__name__} {e}', 'B' if ECRAN in str(e) or 'ltb_' in str(e) else 'A')
            continue
        doit(S.bu.lectures == 1, f'{variante} : {S.bu.lectures} lecture(s) de « {SRC_BU} » à l\'ouverture (1 attendue)', 'A')
        doit(S.etat() == ES['etat_pret'], f'{variante} : état {S.etat()!r} après lecture (attendu {ES["etat_pret"]!r}) ; erreur : '
             f'{S.val(ES["erreur"])!r}', 'A')
        g = S.groupe()
        ok = compare(g, f, f'{variante}, groupe')
        sites = {(x.get(cp), x.get(cs)): x for x in S.val(ES['sites']) or []}
        blocs_o = {(x.get(cp), x.get(cs), x.get(cb)): x for x in S.val(ES['blocs']) or []}
        doit(set(sites) == set(attendu_site), f'{variante} : sites {len(sites)} au lieu de {len(attendu_site)}', 'A')
        for k, att in attendu_site.items():
            ok &= compare(sites.get(k, {}), att, f'{variante}, site {k[1]}')
        manquants = [k for k in attendu_bloc if k not in blocs_o]
        doit(all(attendu_bloc[k]['MIHA_NbLocaux'] == 0 for k in manquants),
             f'{variante} : blocs avec des locaux absents de {ES["blocs"]} : {[k for k in manquants if attendu_bloc[k]["MIHA_NbLocaux"]][:5]}', 'A')
        for k, att in attendu_bloc.items():
            if k in blocs_o:
                ok &= compare(blocs_o[k], att, f'{variante}, bloc {k[1]}/{k[2]}')
        if variante == 'premier':
            ce = S.val(ES['calc_etat'])
            doit(ce == ES['calc_ok'], f'calcul de la nuit : état {ce!r} (attendu {ES["calc_ok"]!r})', 'A')
            ct = S.val(ES['calc_texte'])
            doit('10/12/2026' in ct and '00:00' in ct, f'date du calcul : « {ct} » (attendu le 10/12/2026 à 00:00, heure locale)', 'A')
            doit(not S.val(ES['calc_alerte']), f'alerte de fraîcheur inattendue : « {S.val(ES["calc_alerte"])} »', 'A')
            if ES.get('non_calc') and isinstance(g, dict):
                doit(g.get(ES['non_calc']) == 0, f'{ES["non_calc"]} = {g.get(ES["non_calc"])} (0 attendu)', 'A')
            m, t, e = montre_n(S, f['MIHA_NbLocaux'])
            for x in e:
                doit(False, f'rendu (prêt) : {x}', 'B')
            doit(m, f'prêt : le total du groupe ({int(f["MIHA_NbLocaux"])} locaux) n\'est visible dans aucun texte de {ECRAN}', 'B')
            doit(any('10/12/2026' in x for _, x in t), f'prêt : la date du calcul n\'est visible dans aucun texte de {ECRAN}', 'B')
            # pendant la lecture
            doit(vu.get('etat') == ES['etat_lecture'], f'pendant la lecture : état {vu.get("etat")!r} (attendu {ES["etat_lecture"]!r})', 'A')
            dit = bool(vu.get('charge')) or any(re.search(r'[Ll]ecture', x) for _, x in vu.get('textes', []))
            doit(dit, 'pendant la lecture : ni voile (gCharge) ni texte « Lecture… » visible', 'B')
            r['sim_voile'] = bool(vu.get('charge'))
            lec = [x for _, x in vu.get('textes', []) if re.search(r'[Ll]ecture', x)]
            print(f'   pendant la lecture : état {vu.get("etat")!r} ; voile gCharge {"oui" if vu.get("charge") else "non"} ; '
                  f'{len(vu.get("textes", []))} textes visibles, aucun total ; « {lec[0][:80] if lec else ""} »')
            doit(not vu.get('montre'), 'pendant la première lecture : un total du groupe est déjà affiché', 'B')
            for x in vu.get('err', []):
                doit(False, f'rendu (lecture) : {x}', 'B')
            r['sim_pret'] = dict(textes=t, traces=S.rt.traces, groupe=g, nsites=len(sites), nblocs=len(blocs_o),
                                 ms=S.val(ES['mesure']) if ES.get('mesure') else None)
            # deuxième ouverture dans la session (2 min plus tard), puis Relire
            S.rt.maintenant = matin + timedelta(minutes=2)
            S.ouvre()
            r['sim_reouv'] = S.bu.lectures - 1
            S.rt.maintenant = matin + timedelta(minutes=15)
            S.ouvre()
            r['sim_reouv15'] = S.bu.lectures - 1 - r['sim_reouv']
        print(f'   {variante:8s} : 1 lecture, groupe, {len(sites)} sites et {len(blocs_o)} blocs', 'identiques au fichier' if ok else 'ÉCARTS')
    # --- états de fraîcheur
    def scenario(nom, lignes, maintenant, attendu_calc=None, montre=None, qui='A', crochet=None):
        S = Sim(r, I, lignes, maintenant, crochet)
        try:
            S.ouvre()
        except Exception as e:  # noqa: BLE001
            doit(False, f'{nom} : {type(e).__name__} {e}', qui)
            return None
        ce = S.val(ES['calc_etat']) if S.etat() == ES['etat_pret'] else None
        if attendu_calc is not None:
            doit(ce == attendu_calc, f'{nom} : état du calcul {ce!r} (attendu {attendu_calc!r}) ; alerte « {S.val(ES["calc_alerte"]) if ce else ""} »', qui)
        m, t, e = montre_n(S, f['MIHA_NbLocaux'])
        for x in e:
            doit(False, f'rendu ({nom}) : {x}', 'B')
        if montre is not None:
            doit(m == montre, f'{nom} : total du groupe {"absent" if montre else "affiché"} à l\'écran', 'B')
        stat = S.val(ES['statut']) if ES.get('statut') else ''
        print(f'   {nom:24s} : état {S.etat()!r}, calcul {ce!r} ; statut « {stat[:110]} »')
        return S, t
    L0 = lignes_bu(blocs, choix, 'premier', None)
    Sa = scenario('calcul absent', L0, matin, ES['calc_jamais'], montre=False)
    if Sa:
        z = r'(?<!\d)(?<!\d )(?<!\d\u202f)(?<!\d\u00a0)0 loca(?:l|ux) existants?'
        st = Sa[0].val(ES['statut']) or ''
        doit(not re.search(z, st), f'calcul absent : {ES["statut"]} dit « 0 local existant » alors que rien n\'est calculé (« {st[:70]} »)', 'A')
        for c, x in Sa[1]:
            if re.search(z, x) and x != st:
                doit(False, f'calcul absent : {c} affiche « 0 locaux existants » alors que rien n\'est calculé (« {x[:60]} »)', 'B')
        if 'colLocDefauts' in noms_c:
            codes = sorted({d.get('Code') for d in Sa[0].val('colLocDefauts') or []})
            mauvais = [c for c in codes if c in ('sites-sans', 'blocs-sans', 'risques-vide')]
            doit(not mauvais, f'calcul absent : « Données à vérifier » annonce {mauvais} alors que rien n\'est calculé (M2-P1)', 'A')
            print(f'   {"":24s}   défauts annoncés : {", ".join(c for c in codes if c) or "aucun"}')
    S_t = scenario('calcul ancien', lignes_bu(blocs, choix, 'premier', datetime(2026, 12, 8, 0, 0, 15)), matin, ES['calc_manque'])
    if S_t:
        doit(any('08/12/2026' in x for _, x in S_t[1]), 'calcul ancien : la date du 08/12/2026 n\'est visible dans aucun texte', 'B')
    scenario('dates mêlées', lignes_bu(blocs, choix, 'premier', lambda i: calc if i % 2 else datetime(2026, 12, 9, 0, 0, 15)), matin,
             ES['calc_ecart'])
    scenario('bord de minuit (flux)', lignes_bu(blocs, choix, 'premier', datetime(2026, 12, 9, 0, 0, 15)),
             datetime(2026, 12, 10, 0, 2), ES['calc_ok'])
    nd = {(b['Site'], b['Bloc'], 0) for b in blocs if (b['Site'], b['Bloc']) in (('KEN', 'D'), ('CHN', 'TOUS'), ('BUI', 'A'))}
    Sp = scenario('3 étages sans date', lignes_bu(blocs, choix, 'premier', calc, sans_date=nd), matin)
    if Sp and ES.get('non_calc'):
        g = Sp[0].groupe()
        doit(isinstance(g, dict) and g.get(ES['non_calc']) == 3, f'3 étages sans date : {ES["non_calc"]} = {(g or {}).get(ES["non_calc"])}', 'A')
        kd = [b for b in blocs if (b['Site'], b['Bloc']) == ('KEN', 'D')][0]
        doit(isinstance(g, dict) and abs(s_nb(g.get(champs['N'])) - (f['MIHA_NbLocaux'] - kd['MIHA_NbLocaux'])) < 0.05,
             '3 étages sans date : le total ne retire pas exactement les étages sans calcul', 'A')
    if Sp and {'LocSurface', 'LocEtage'} <= noms_c:
        for (si, bl, j) in sorted(nd):
            t = Sp[0].val(f'LocSurface(LocEtage("{si}/{bl}/N{j:02d}"))') or ''
            doit('aucun local' not in t.lower(), f'étage {si}/{bl}/N{j:02d} jamais calculé : LocSurface dit « {t} » (M1-R5)', 'A')
    kd = [b for b in blocs if (b['Site'], b['Bloc']) == ('KEN', 'D')][0]
    tout_kd = {('KEN', 'D', j) for j in range(kd['k'])}
    Sb = scenario('bloc KEN/D sans date', lignes_bu(blocs, choix, 'premier', calc, sans_date=tout_kd), matin)
    if Sb:
        S0 = Sb[0]
        if 'LocBlocsSans' in noms_c:
            sans = [x.get('Bloc') for x in S0.val('LocBlocsSans("KEN")') or []]
            doit('D' not in sans, f'bloc KEN/D jamais calculé rangé parmi les blocs sans local : {sans} (M2-P1)', 'A')
        if {'LocSurface', 'LocBloc'} <= noms_c:
            t = S0.val('LocSurface(LocBloc("KEN", "D"))') or ''
            doit('aucun local' not in t.lower(), f'bloc KEN/D jamais calculé : LocSurface dit « {t} » (M1-R5)', 'A')
        if 'colLocDefauts' in noms_c:
            for d in S0.val('colLocDefauts') or []:
                if d.get('Code') in ('blocs-sans', 'sites-sans') and d.get('Site') in ('KEN', '') and re.search(r'(?<![\w/])D(?![\w/])', d.get('Texte') or ''):
                    doit(False, f'bloc KEN/D jamais calculé annoncé « sans local » : « {(d.get("Texte") or "")[:80]} » (M2-P1)', 'A')
    scenario('date lue en UTC (23:00)', lignes_bu(blocs, choix, 'premier', datetime(2026, 12, 9, 23, 0, 15)), matin, ES['calc_ok'])
    if ES.get('calc_relire'):
        L = lignes_bu(blocs, choix, 'premier', datetime(2026, 12, 9, 0, 0, 15))
        S = Sim(r, I, L, datetime(2026, 12, 9, 23, 50))
        S.ouvre()
        S.rt.maintenant = matin
        ce = S.val(ES['calc_etat'])
        doit(ce == ES['calc_relire'], f'lecture de la veille (lue le 09/12 à 23:50, ouverte le 10/12 à 08:00) : état {ce!r} '
             f'(attendu {ES["calc_relire"]!r}, M1-R3)', 'A')
        for row in S.bu.lignes:
            row[choix['MIHA_CalculeLe']] = calc                       # le flux de la nuit a tourné entre-temps
        S.ouvre()
        ce2 = S.val(ES['calc_etat'])
        doit(S.bu.lectures == 2 and ce2 == ES['calc_ok'], f'lecture de la veille puis ouverture à 08:00 : {S.bu.lectures} lecture(s), '
             f'état {ce2!r} (attendu : relu, {ES["calc_ok"]!r})', 'A')
        print(f'   {"lecture de la veille":24s} : état {ce!r} avant ouverture ; après ouverture : {S.bu.lectures - 1} relecture, état {ce2!r}')
    # --- liste illisible
    S = Sim(r, I, lignes_bu(blocs, choix, 'premier', calc), matin)
    S.bu.panne_lecture = 'Erreur réseau (simulée)'
    S.ouvre()
    doit(S.etat() == ES['etat_erreur'], f'liste illisible : état {S.etat()!r} (attendu {ES["etat_erreur"]!r})', 'A')
    doit('Erreur réseau' in (S.val(ES['erreur']) or ''), f'liste illisible : le message d\'erreur ne remonte pas ({S.val(ES["erreur"])!r})', 'A')
    m, t, e = montre_n(S, f['MIHA_NbLocaux'])
    doit(not m, 'liste illisible : un total du groupe est affiché', 'B')
    for x in e:
        doit(False, f'rendu (illisible) : {x}', 'B')
    print(f'   {"liste illisible":24s} : état {S.etat()!r} ; statut « {(S.val(ES["statut"]) or "")[:110]} »')
    S.bu.panne_lecture = None
    S.charge()
    doit(S.etat() == ES['etat_pret'], 'liste illisible puis Relire : pas revenu à l\'état prêt', 'A')
    S.bu.panne_lecture = 'Délai dépassé (simulé)'
    S.charge()
    m2, _, _ = montre_n(S, f['MIHA_NbLocaux'])
    r['sim_relecture_ko'] = (S.etat(), m2)
    if ES.get('garde'):
        g = S.groupe()
        doit(S.val(ES['garde']) is True and isinstance(g, dict) and abs(s_nb(g.get(champs['N'])) - f['MIHA_NbLocaux']) < 0.05,
             'relecture en échec : la couche de A ne garde pas les chiffres lus avant (D-A7)', 'A')
    print(f'   {"relecture en échec":24s} : état {S.etat()!r} ; anciens chiffres {"gardés" if m2 else "retirés"} ; statut « {(S.val(ES["statut"]) or "")[:90]} »')
    # --- colonne absente (renommée ou supprimée dans SharePoint)
    if noms_a:
        S = Sim(r, I, lignes_bu(blocs, choix, 'premier', calc, sans_col='MIHA_RF'), matin)
        try:
            S.ouvre()
            doit(S.etat() == ES['etat_erreur'], f'colonne « {choix["MIHA_RF"]} » absente : état {S.etat()!r} (erreur attendue)', 'A')
            doit(not montre_n(S, f['MIHA_NbLocaux'])[0], 'colonne absente : un total du groupe est affiché', 'B')
            print(f'   {"colonne absente":24s} : état {S.etat()!r} ; « {(S.val(ES["erreur"]) or "")[:80]} »')
        except Exception as e:  # noqa: BLE001
            doit(False, f'colonne absente : exception non rattrapée {e}', 'A')
    # --- lecture tronquée (limite abaissée sous 402 pour l'essai)
    S = Sim(r, I, lignes_bu(blocs, choix, 'premier', calc), matin)
    S.rt.blocs[ES['limite']] = str(nlig - 2)
    S.rt.nommees.pop(ES['limite'], None)
    S.ouvre()
    m, _, _ = montre_n(S, f['MIHA_NbLocaux'])
    doit(S.etat() != ES['etat_pret'] or not m, f'lecture tronquée ({nlig} lignes pour une limite de {nlig - 2}) : totaux affichés comme complets', 'A')
    print(f'   {"lecture tronquée":24s} : état {S.etat()!r} ; « {(S.val(ES["erreur"]) or "")[:90]} »')


# ====================================================================== autotest : fautes injectées
def autotest(r):
    """Injecte des fautes connues dans une copie de l'assemblage et vérifie que les contrôles statiques les voient."""
    global ERR, AVERT
    fautes = [
        ('« = » manquant', lambda x: _yb(x, 'Text: =LocStatut()', 'Text: LocStatut()'), 'sans « = »'),
        ('« == » en tête', lambda x: _yb(x, 'Text: =LocStatut()', 'Text: ==LocStatut()'), 'commence par « == »'),
        ('Ungroup avec une chaîne', lambda x: _yb(x, 'Text: =LocStatut()', 'Text: =LocStatut() & Concat(Ungroup(colLocSite, "B"), Site)'), 'Ungroup'),
        ('Char(8239)', lambda x: _yb(x, 'Text: =LocStatut()', 'Text: =LocStatut() & Char(8239)'), 'Char(8239)'),
        ('SetFocus sur un rectangle', lambda x: _yb(x, 'OnSelect: =LocCharger()', 'OnSelect: =LocCharger(); SetFocus(ltb_btnRetour)'), 'SetFocus'),
        ('rectangle de ligne sous ses étiquettes', _rect_avant, 'rectangle de ligne'),
        ('nom de contrôle en double', lambda x: _yb(x, '- ltb_lblRetour:', '- pol_lblTdb:'), 'présent dans'),
        ('gLoc réutilisé', lambda x: _yb(x, 'UpdateContext({locSite: "", locPole: ""})', 'UpdateContext({locSite: "", locPole: ""}); Set(gLoc, {Site: ""})'), 'gLoc'),
        ('nom hors contrat', lambda x: _yb(x, 'Text: =LocStatut()', 'Text: =LocStatut() & LocInconnu()'), 'absents du contrat'),
        ('Navigate vers un écran absent', lambda x: _yb(x, 'Navigate(Scr_Pole,', 'Navigate(Scr_Inexistant,'), 'écran inexistant'),
        ('ForAll(Sequence(CountRows))', lambda x: _yb(x, "=Sort(Filter(colLocBloc,", "=ForAll(Sequence(CountRows(colLocBloc)), Index(colLocBloc, Value)) & Sort(Filter(colLocBloc,"), 'ForAll(Sequence'),
        ('total écrit en dur', lambda x: _yb(x, 'Text: =LocStatut()', 'Text: =LocStatut() & "10 419 locaux"'), 'en dur'),
        ('source lue par une galerie', lambda x: _yb(x, "=Sort(Filter(colLocBloc,", "=Sort(Filter('Helora - Business Units',"), 'source SharePoint'),
    ]
    vus = 0
    for nom, inj, cle in fautes:
        x = {k: v for k, v in r.items() if k in ('ecr', 'en', 'base', 'A', 'B', 'ca', 'cb', 'nouveaux', 'changes', 'blocsA',
                                                   'blocsB', 'ecr_par', 'bouchonA', 'bouchonB', 'ES', 'avant_c', 'C', 'corrections')}
        x['ecr'] = dict(r['ecr'])
        try:
            inj(x)
            x['avant_c'] = dict(r.get('avant_c', {}), **{ECRAN: x['ecr'][ECRAN]})   # la faute injectée est une faute de B
        except AssertionError as e:
            print(f'   autotest {nom} : injection impossible ({e})')
            continue
        e0, a0 = ERR, AVERT
        ERR, AVERT = [], []
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                statiques_yaml(x)
                verif(x)
                noms_et_contrat(x)
            except Exception as ex:  # noqa: BLE001
                ERR.append(('C', f'exception {ex}'))
        trouve = [m for q, m in ERR if cle in m]
        ERR, AVERT = e0, a0
        vus += bool(trouve)
        doit(bool(trouve), f'autotest : faute « {nom} » non détectée', 'C')
        print(f'   autotest {nom:42s} : {"détectée" if trouve else "NON DÉTECTÉE"}' + (f' ({trouve[0][:70]})' if trouve else ''))
    print(f'   autotest : {vus}/{len(fautes)} fautes détectées')


def _yb(x, a, b):
    y = x['ecr'][ECRAN]
    assert a in y, a
    x['ecr'][ECRAN] = y.replace(a, b, 1)


def _rect_avant(x):
    y = x['ecr'][ECRAN]
    L = y.split('\n')
    i = next(k for k, l in enumerate(L) if l.strip() == '- ltb_btnSite:')
    ind = len(L[i]) - len(L[i].lstrip())
    j = next(k for k in range(i + 1, len(L)) if L[k].strip() and len(L[k]) - len(L[k].lstrip()) <= ind)
    bloc = L[i:j]
    reste = L[:i] + L[j:]
    k = next(k for k, l in enumerate(reste) if l.strip() == '- ltb_lblSite:')
    x['ecr'][ECRAN] = '\n'.join(reste[:k] + bloc + reste[k:])


# ====================================================================== principal
def main(argv):
    global ERR, AVERT
    bouchons = '--bouchons' in argv
    r = assemble(bouchons)
    ES = dict(ESSAI_DEFAUT)
    if hasattr(r['A'], 'ESSAI'):
        ES.update(r['A'].ESSAI)
    else:
        avert('A ne publie pas ESSAI dans t23_a.py : essai fait avec les noms de rounds/T23/A/CONTRAT.md v1 (DEMANDES.md, D-A5)', 'A')
    r['ES'] = ES
    statiques_yaml(r)
    verif(r)
    noms_et_contrat(r)
    I = interprete()
    try:
        simulation(r, I)
    except Exception as e:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        doit(False, f'simulation interrompue : {type(e).__name__} {e}', 'C')
    if r.get('sim_pret'):
        sp = r['sim_pret']
        ms = sp.get('ms')
        print(f'   mesure simulée : traces {len(sp["traces"])} ; {r["ES"].get("mesure", "mesure")} = '
              f'{ {k: v for k, v in ms.items() if k != "Le"} if isinstance(ms, dict) else ms} ; '
              f'deuxième ouverture à +2 min : {r.get("sim_reouv")} relecture(s) ; à +15 min : {r.get("sim_reouv15")} relecture(s)')
        if r['ES'].get('mesure'):
            doit(isinstance(ms, dict) and ms.get('Lignes') == float(r.get('nlig', -1)),
                 f'mesure : {r["ES"]["mesure"]}.Lignes ne vaut pas le nombre de lignes lues', 'A')
    if '--autotest' in argv:
        print('9. autotest (fautes injectées dans un assemblage à part, sur les bouchons de C ; l\'essai ci-dessus n\'est pas touché) :')
        e0, a0 = ERR, AVERT
        ERR, AVERT = [], []
        with contextlib.redirect_stdout(io.StringIO()):
            rb = r if r['bouchonB'] else assemble(True, r['base'])
            rb['ES'] = dict(ESSAI_DEFAUT, **getattr(rb['A'], 'ESSAI', {}))
            statiques_yaml(rb)
        ERR, AVERT = e0, a0
        autotest(rb)
    if '--ecrit' in argv:
        print('écrit :', r['C'].ecrit(r, f'{ICI}/sortie'))
    par = {}
    for q, _ in ERR:
        par[q] = par.get(q, 0) + 1
    print('\nRésumé :', ', '.join(f'{q} {n}' for q, n in sorted(par.items())) or 'aucun échec', f'; {len(AVERT)} avertissement(s)',
          '; bouchon A' if r['bouchonA'] else '', '; bouchon B' if r['bouchonB'] else '')
    print('Résultat :', 'OK' if not ERR else f'ÉCHEC ({len(ERR)})')
    return 0 if not ERR else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
