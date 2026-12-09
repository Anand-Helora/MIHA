"""MIHA, T20, table A : essai du lot 1 du module Projets (patch_tools.py + t20_a.py).

Régénère trois fois en mémoire, chacune dans un processus neuf (generation_a.py) : « base » (outils intacts, sans T20), « outils »
(outils patchés, sans t20_a) et « t20 » (outils patchés + t20_a), puis vérifie :
  0. base = v8 exactement (App.Formulas en et fr, 14 écrans) ; aucun fichier de tools/ ni de v8/ modifié par l'essai ;
  1. YAML valide (16 écrans et la variante des noms de colonnes) ;
  2. noms de contrôles uniques dans l'appli ; aucune variable à la fois globale (Set) et de contexte (UpdateContext) ;
  3. fxcheck sur toutes les formules (écrans, App.Formulas), to_fr sur les formules nouvelles ou modifiées et sur App.Formulas ;
  4. IfError : la branche d'erreur rend le même type que la branche normale (formules nouvelles ou modifiées, UDF T20) ;
  5. Concurrent : ni UpdateContext, ni double affectation (formules nouvelles ou modifiées) ;
  6. aucune formule sur une ligne YAML simple contenant « : » ou « # » (bloc |-) ;
  7. effet du patch des outils limité à la liste fermée (rails, garde, MenuMetiers, Emblemes, GardeImg) ; t20_a ne touche aucun
     écran existant ; App.Formulas = celle des outils + Icones2C.x_reglages + bloc T20 ;
  8. garde : 6 boutons 88 x 112 aux positions de -75 à +75 degrés (Projets en 943, 658), GardeImg identique au rendu de référence
     rounds/T17/C/garde_6_noeuds_pas30.svg, pas de coche ; Projets mène au module (clic et avance automatique) ;
  9. menus : 8 entrées, Projets à l'ordre 6 (groupe 1, Site false, Pret true), séparateur avant l'ordre 7, galeries de 384 px ;
     évalués avec l'interprète (fxmini) dans chaque écran à rail ;
 10. navigation : toute cible de Navigate est un écran ; tout Select vise un contrôle du même écran ; Projets ne vide pas gNav
     (simulé : rail de Scr_Etage, panneau ouvert, garde) ; sortie du module vers Scr_Pole ou Scr_Coupe, site gardé ;
 11. écritures : aucune nouvelle hors de Scr_ProjParam ; dans Scr_ProjParam, seul Patch('MIHA - Paramètres', …, {Valeur: …}) ;
     aucune lecture de « Liste des projets » ; « MIHA - Paramètres » lue seulement au chargement de Scr_ProjParam ;
 12. simulation de Scr_ProjParam sur les 10 lignes de la liste (interprète, formules du YAML et UDF d'App.Formulas) : groupes,
     valeurs affichées, validation (tableau de cas), enregistrement réussi, échec (valeur précédente rétablie), Rétablir, Annuler,
     lecture seule, règles fixes, vide permis seulement si le défaut est vide, lecture impossible, liste vide, lien Historique ;
 13. accessibilité : libellé accessible, TabIndex 0, focus visible (2 px ou plus) et cible de 24 px ou plus sur chaque contrôle
     interactif des deux écrans ; un titre de niveau 1 par écran ; contrastes (texte 4,5:1, focus et pastilles 3:1) dans les
     deux thèmes ; aucun texte coupé ni débordant (marge d'estimation de 10 %) dans les états simulés ;
 14. icônes : chaque clé d'IcoSvg et d'Ico2C existe ; x_reglages suit la charte (grille 24, deux calques, poids) ;
 15. variante des noms de colonnes ('Clé', ValeurParDefaut, TypeValeur, Unite) : seules ces références changent, formules valides.
Usage : python3 -B rounds/T20/A/essai_a.py     (doit finir par « Résultat : OK »)
        python3 -B rounds/T20/A/essai_a.py --liste   (pour l'arbitre : propriétés à remplacer dans Studio, en syntaxe française)
"""
import contextlib
import hashlib
import importlib.util
import io
import math
import os
import re
import sys
import urllib.parse

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = '/home/claude/norah'
sys.path.insert(0, ICI)
sys.path.insert(0, f'{RACINE}/tools')
import patch_tools  # noqa: E402
patch_tools.installe()                       # avant tout import du générateur : t20_a et l'essai T14 voient les outils patchés
import yaml  # noqa: E402
from fxcheck import check  # noqa: E402
from fx_fr import to_fr  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


with contextlib.redirect_stdout(io.StringIO()):
    E14 = _charge('essai_t14', f'{RACINE}/rounds/T14/F/essai.py')      # controles, args_haut, verifie_concurrent
import t20_a as A  # noqa: E402
import generation_a as G  # noqa: E402
import fxmini as FX  # noqa: E402
import rendu_a as R  # noqa: E402

V8 = f'{RACINE}/v8'
NOUVEAUX = ('Scr_Projets', 'Scr_ProjParam')
NB = ' '
SP_ECRIT = re.compile(r"\b(Patch|Collect|ClearCollect|Remove|RemoveIf|UpdateIf|SubmitForm)\(\s*'([^']+)'")


# ====================================================================== outils
def empreinte_dossiers():
    out = {}
    for d in (f'{RACINE}/tools', V8):
        for racine, _, fichiers in os.walk(d):
            for f in fichiers:
                p = os.path.join(racine, f)
                out[p] = hashlib.sha1(open(p, 'rb').read()).hexdigest()
    return out


def derniere(branche):
    """Type de la dernière expression d'une branche (chaînage « ; » au premier niveau)."""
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
    if re.match(r'^(Set|Navigate|Select|Reset|true|false|DataSourceInfo|IsBlank|IsEmpty)\b', s):
        return 'booléen'
    if re.match(r'^(Clear|ClearCollect|Collect|RemoveIf|UpdateIf|Patch)\(', s):
        return 'table'
    if s.startswith('"') or re.match(r'^(NbFr|Text|Concatenate|CoupeTexte)\(', s):
        return 'texte'
    if re.match(r'^(Value|ParamNum)\(', s):
        return 'nombre'
    if s == 'Blank()':
        return 'vide'
    return 'autre:' + s[:30]


def paires_iferror(fx):
    out = []
    for m in re.finditer(r'\bIfError\(', fx):
        br = E14.args_haut(fx, m.end() - 1)
        out.append(tuple(derniere(x) for x in br[:2]) if len(br) >= 2 else ('?', '!'))
    return out


def lum(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def blocs_formules(en):
    return [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en) if b.strip() and not b.startswith('//')]


def ecrans_de(y):
    return set(re.findall(r'\bNavigate\((\w+)', y))


# ====================================================================== essai
def main():
    err = []
    doit = lambda c, m: c or err.append(m)  # noqa: E731
    avant_fichiers = empreinte_dossiers()
    try:
        etapes(err, doit)
    except Exception as e:  # noqa: BLE001  une exception est un échec de l'essai, rapporté comme les autres
        import traceback
        err.append(f'exception {type(e).__name__} : {e} ({traceback.extract_tb(e.__traceback__)[-1].name})')
    doit(empreinte_dossiers() == avant_fichiers, 'tools/ ou v8/ modifié pendant l\'essai')
    print()
    if err:
        for e in err:
            print('ÉCHEC :', e)
        print(f'Résultat : {len(err)} échec(s)')
        sys.exit(1)
    print('Résultat : OK')


def etapes(err, doit):
    base, outils, t20 = G.lance('base'), G.lance('outils'), G.lance('t20')
    noms_ecrans = set(t20['ecrans'])

    # 0. base = v8
    doit(base['en'] == open(f'{V8}/App.Formulas.en.pfx', encoding='utf-8').read(), 'base : App.Formulas différente de v8')
    doit(to_fr(base['en']) == open(f'{V8}/App.Formulas.fr.pfx', encoding='utf-8').read(), 'base : App.Formulas fr différente de v8')
    idem = [n for n, y in base['ecrans'].items() if y == open(f'{V8}/screens/{n}.yaml', encoding='utf-8').read()]
    doit(len(idem) == 14 == len(base['ecrans']), f'base : {len(idem)} écrans sur 14 identiques à v8')
    print(f'0. régénération sans T20 : App.Formulas et {len(idem)}/14 écrans identiques à v8')

    # 1. YAML
    for n, y in list(t20['ecrans'].items()) + [('variante', t20['variante'])]:
        try:
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            err.append(f'{n} : YAML invalide {e}')
    doit(sorted(noms_ecrans) == sorted(list(base['ecrans']) + list(NOUVEAUX)), f'écrans : {sorted(noms_ecrans)}')

    # 2 à 6 : contrôles, formules
    props, tous_noms = {}, []
    globales, contexte = set(), set()
    nouv_ou_modif = 0
    for nom, y in t20['ecrans'].items():
        c1, p1 = E14.controles(y)
        props[nom] = (c1, p1)
        tous_noms += [nom] + [n for n, _, _ in c1]
        p0 = E14.controles(base['ecrans'][nom])[1] if nom in base['ecrans'] else {}
        for ln in y.split('\n'):
            m = re.match(r'^\s+([A-Za-z]+): (=.*)$', ln)
            if m and (': ' in m.group(2) or ' #' in m.group(2)):
                err.append(f'{nom} : formule sur une ligne simple avec « : » ou « # » : {ln.strip()[:60]}')
        for k, fx in p1.items():
            if check(fx) != 'ok':
                err.append(f'{nom}.{k} : fxcheck {check(fx)}')
            globales |= set(re.findall(r'\bSet\((\w+)', fx))
            for m in re.finditer(r'\bUpdateContext\(\{', fx):
                contexte |= set(re.findall(r'(\w+):', E14.args_haut(fx, m.end() - 2)[0]))
            if p0.get(k) == fx:
                continue
            nouv_ou_modif += 1
            try:
                to_fr(fx)
            except Exception as e:  # noqa: BLE001
                err.append(f'{nom}.{k} : to_fr {e}')
            av = paires_iferror(p0.get(k, ''))
            for ty in paires_iferror(fx):
                if ty in av:
                    av.remove(ty)
                elif ty[0] != ty[1] and 'vide' not in ty:
                    err.append(f'{nom}.{k} : IfError de types différents {ty}')
            err += [f'{nom}.{k} : {p}' for p in E14.verifie_concurrent(fx)]
    doubles = sorted({n for n in tous_noms if tous_noms.count(n) > 1})
    doit(not doubles, f'noms en double : {doubles[:6]}')
    contexte = {c for c in contexte if c[:1].islower()}
    doit(not (globales & contexte), f'variables à la fois globales et de contexte : {sorted(globales & contexte)}')
    en = t20['en']
    mauvais = [b[:50] for b in blocs_formules(en) if check(b.split('\n//')[0].rstrip().rstrip(';')) != 'ok']
    doit(not mauvais, f'App.Formulas déséquilibrée : {mauvais[:3]}')
    try:
        fr = to_fr(en)
        doit('ParamErreur(typ: Text; s: Text; vide: Boolean): Text = ' in fr and 'ParamLibelles = Table(' in fr, 'App.Formulas fr : bloc T20 absent')
    except Exception as e:  # noqa: BLE001
        err.append(f'to_fr App.Formulas : {e}')
    for udf in A.UDF:
        for ty in paires_iferror(udf):
            doit(ty[0] == ty[1] or 'vide' in ty, f'UDF : IfError de types différents {ty} : {udf[:40]}')
    print(f'1-6. 16 écrans YAML valides, {len(tous_noms)} noms uniques, {nouv_ou_modif} propriétés nouvelles ou modifiées : fxcheck, to_fr, '
          'IfError, Concurrent, blocs |-')

    # 7. effets limités : patch des outils (base -> outils), puis t20_a (outils -> t20)
    LISTE_FERMEE = {('galRail', 'Height'), ('galRailOuvert', 'Height'), ('rectRailSepG', 'Visible'), ('rectRailSepO', 'Visible'),
                    ('btnRailM', 'OnSelect'), ('btnRailO', 'OnSelect')}
    for nom, y0 in base['ecrans'].items():
        c0, p0 = E14.controles(y0)
        c1, p1 = E14.controles(outils['ecrans'][nom])
        diff = {k for k in set(p0) | set(p1) if p0.get(k) != p1.get(k)}
        if nom == 'Scr_Garde':
            nouveaux_ctl = [n for n, _, _ in c1 if n not in {m for m, _, _ in c0}]
            doit(nouveaux_ctl == ['gar_btnM_projets'], f'garde : contrôles ajoutés {nouveaux_ctl}')
            hors = {k for k in diff if k[0] != 'gar_btnM_projets' and not (k[0].startswith('gar_btnM_') and k[1] in ('X', 'Y')) and
                    k not in {('gar_tmrMin', 'OnTimerEnd'), ('gar_lblReessayer', 'OnSelect'), ('gar_btnCharger', 'OnSelect')}}
            doit(not hors, f'garde : changements hors liste {sorted(hors)[:4]}')
        else:
            doit([n for n, _, _ in c0] == [n for n, _, _ in c1], f'{nom} : contrôles changés par le patch des outils')
            hors = {k for k in diff if (k[0][4:], k[1]) not in LISTE_FERMEE}
            doit(not hors, f'{nom} : changements hors du rail {sorted(hors)[:4]}')
            doit(bool(diff) == (nom in A.AVEC_RAIL), f'{nom} : rail {"inchangé" if nom in A.AVEC_RAIL else "changé"}')
        doit(t20['ecrans'][nom] == outils['ecrans'][nom], f'{nom} : modifié par t20_a (attendu : inchangé)')
    lb, lo = base['en'].split('\n'), outils['en'].split('\n')
    import difflib
    chg = [l for l in difflib.unified_diff(lb, lo, n=0, lineterm='') if l[:1] in '+-' and not l.startswith(('+++', '---'))]
    cles = []
    for l in chg:
        m = re.match(r'[+-]\s*(?:\{Cle: "(\w+)"|\{k: "(\w+)"|(\w+) = )', l)
        cles.append((l[0], next(g for g in m.groups() if g)) if m else (l[0], l[:40]))
    # MenuMetiers : documents et elements renumérotés, projets ajouté ; Emblemes : virgule après environnement, projets ajouté ; GardeImg
    doit(sorted(cles) == sorted([('-', 'documents'), ('-', 'elements'), ('+', 'projets'), ('+', 'documents'), ('+', 'elements'),
                                 ('-', 'environnement'), ('+', 'environnement'), ('+', 'projets'), ('-', 'GardeImg'), ('+', 'GardeImg')]),
         f'App.Formulas (outils) : lignes changées {cles}')
    k, d, a = A.ICONE
    ico_ligne = f',\n  {{k: "{k}", d: "{d}", a: "{a}"}}'
    doit(t20['en'].replace(ico_ligne, '', 1) == outils['en'] + A._bloc_t20(), 'App.Formulas (t20) : autre chose que x_reglages et le bloc T20')
    print('7. patch des outils : rails de 10 écrans, garde, MenuMetiers, Emblemes, GardeImg ; t20_a : 2 écrans nouveaux, App.Formulas + bloc T20')

    # 8. garde
    _, pg = props['Scr_Garde']
    attendu = [('locaux', 943, 108), ('incendie', 1071, 181), ('entretien', 1144, 309), ('maintenance', 1144, 457),
               ('environnement', 1071, 585), ('projets', 943, 658)]
    noms_g = [n for n, _, _ in props['Scr_Garde'][0] if n.startswith('gar_btnM_')]
    doit(noms_g == [f'gar_btnM_{k}' for k, _, _ in attendu], f'garde : boutons {noms_g}')
    for k, x, y in attendu:
        b = f'gar_btnM_{k}'
        doit((pg[(b, 'X')], pg[(b, 'Y')], pg[(b, 'Width')], pg[(b, 'Height')]) == (str(x - 44), str(y - 40), '88', '112'),
             f'garde : {b} mal placé')
        cible = 'Scr_Projets' if k == 'projets' else 'Scr_Pole'
        doit(f'Navigate({cible}, ScreenTransition.Fade)' in pg[(b, 'OnSelect')] and pg[(b, 'OnSelect')].startswith(f'Set(gNav, Patch(gNav, {{Metier: "{k}"}}))'),
             f'garde : {b} OnSelect')
    for kk in (('gar_tmrMin', 'OnTimerEnd'), ('gar_lblReessayer', 'OnSelect'), ('gar_btnCharger', 'OnSelect')):
        doit(patch_tools.ENTREE in pg[kk] and 'Navigate(Scr_Pole' not in pg[kk].replace(patch_tools.ENTREE, ''), f'garde : avance automatique {kk}')
    garde = urllib.parse.unquote(re.search(r'\nGardeImg = "([^"]*)";', en).group(1))
    doit(garde.startswith('data:image/svg+xml;utf8,'), 'GardeImg : préfixe')
    garde = garde.split(',', 1)[1]
    doit(garde == open(f'{RACINE}/rounds/T17/C/garde_6_noeuds_pas30.svg', encoding='utf-8').read(), 'GardeImg différente du rendu de référence')
    centres = [(float(a), float(b)) for a, b in re.findall(r"<circle cx='([\d.]+)' cy='([\d.]+)' r='34'", garde)]
    doit(len(centres) == 6 and all(abs(cx - x) <= 0.5 and abs(cy - y) <= 0.5 for (cx, cy), (_, x, y) in zip(centres, attendu)),
         f'GardeImg : centres {centres}')
    doit("stroke='#E39A4B' stroke-width='1.5' stroke-linecap='round'/>" not in garde, 'GardeImg : coche de séparation présente')
    print('8. garde : 6 nœuds de -75 à +75 degrés, Projets en (943, 658), image identique au rendu de référence T17 C')

    # 9. menus (évalués)
    env = R.environnement(t20)
    mm = env.eval('Sort(MenuMetiers, Ordre)')
    doit([(m['Cle'], int(m['Ordre']), int(m['Groupe']), m['Site'], m['Pret']) for m in mm][5:] ==
         [('projets', 6, 1, False, True), ('documents', 7, 2, False, False), ('elements', 8, 2, False, False)] and len(mm) == 8, 'MenuMetiers')
    doit(env.eval('LookUp(Emblemes, k = "projets").a') == 'M15 11.5h4V15h-4z', 'Emblemes : grue')
    for nom in A.AVEC_RAIL + NOUVEAUX:
        c, p = props[nom]
        P = next(n for n, _, _ in c if n.endswith('_galRail'))[:3]
        e = R.Ecran(nom, t20['ecrans'][nom], R.environnement(t20))
        for g, sep in ((f'{P}_galRail', f'{P}_rectRailSepG'), (f'{P}_galRailOuvert', f'{P}_rectRailSepO')):
            its = e.items(e.index[g])
            doit(len(its) == 8 and p[(g, 'Height')] == '384' and int(p[(g, 'Y')]) + 384 <= 768, f'{nom} : {g}')
            vis = [it['Cle'] for it in its if e.visible(sep, it)]
            doit(vis == ['documents'], f'{nom} : séparateur visible pour {vis}')
        for b in (f'{P}_btnRailM', f'{P}_btnRailO'):
            fx = p[(b, 'OnSelect')]
            doit(fx.index('ThisItem.Cle = "projets"') < fx.index('!ThisItem.Site'), f'{nom} : {b} sans branche Projets en tête')
    print(f'9. menus : 8 entrées, Projets à l\'ordre 6, séparateur avant Documents et BIM, 2 galeries de 384 px dans {len(A.AVEC_RAIL) + 2} écrans')

    # 10. navigation et gNav
    for nom, y in t20['ecrans'].items():
        for cible in ecrans_de(y):
            doit(cible in noms_ecrans, f'{nom} : Navigate vers un écran inexistant {cible}')
        noms_ctl = {n for n, _, _ in props[nom][0]}
        for s in set(re.findall(r'\bSelect\((\w+)\)', y)):
            doit(s in noms_ctl, f'{nom} : Select({s}) hors de l\'écran')
        for fx in props[nom][1].values():
            if 'Navigate(Scr_Projets' in fx:
                sets = re.findall(r'Set\(gNav, ([^;]*?)\)\)?;', fx)
                doit('NavVide' not in fx.split('Navigate(Scr_Projets')[0][-200:] and
                     all(s.startswith('Patch(gNav, {Metier: ') for s in sets), f'{nom} : un chemin vers Projets modifie gNav au-delà du métier')
    nav0 = {'Metier': 'locaux', 'Pole': 'PO1', 'Site': 'CHJ', 'SiteId': 3.0, 'Bloc': 'A', 'Etage': 'N00', 'Local': '013'}
    for nom, ctl in (('Scr_Etage', 'eta_btnRailM'), ('Scr_Etage', 'eta_btnRailO'), ('Scr_Local', 'loc_btnRailO')):
        env = R.environnement(t20)
        env.glob['gNav'] = dict(nav0)
        e = R.Ecran(nom, t20['ecrans'][nom], env)
        e.agit(ctl, 'OnSelect', e.ligne(ctl.replace('btnRailM', 'galRail').replace('btnRailO', 'galRailOuvert'), Cle='projets'))
        doit(env.glob['gNav'] == dict(nav0, Metier='projets') and env.journal[-1] == ('Navigate', 'Scr_Projets') and env.glob.get('gDlgMetier') is None,
             f'{nom}.{ctl} : Projets {env.glob["gNav"]} {env.journal[-1:]}')
    env = R.environnement(t20)
    env.glob['gNav'] = dict(nav0)
    env.glob.update({'gC1': True, 'gC2': True, 'gC3': True})
    e = R.Ecran('Scr_Garde', t20['ecrans']['Scr_Garde'], env)
    e.agit('gar_btnM_projets')
    doit(env.glob['gNav'] == dict(nav0, Metier='projets') and env.journal[-1] == ('Navigate', 'Scr_Projets'), 'garde : Projets')
    env.glob.update({'gGardeAuto': False, 'gGardeMin': False})
    e.agit('gar_tmrMin', 'OnTimerEnd')
    doit(env.journal[-1] == ('Navigate', 'Scr_Projets'), 'garde : avance automatique avec Projets choisi pendant le chargement')
    for site, attendu_ecran in (('CHJ', 'Scr_Coupe'), ('', 'Scr_Pole')):
        env = R.environnement(t20)
        env.glob['gNav'] = dict(nav0, Metier='projets', Site=site)
        e = R.ouvre(t20, 'Scr_Projets', env)
        e.agit('prj_btnRailO', 'OnSelect', e.ligne('prj_galRailOuvert', Cle='locaux'))
        doit(env.glob['gNav'] == dict(nav0, Metier='locaux', Site=site) and env.journal[-1] == ('Navigate', attendu_ecran),
             f'Scr_Projets : sortie vers Locaux, site « {site} » : {env.journal[-1:]}')
        e.agit('prj_btnRailM', 'OnSelect', e.ligne('prj_galRail', Cle='documents'))
        doit('En préparation' in env.glob['gMsg'], 'Scr_Projets : Documents et BIM, message « en préparation »')
    env = R.environnement(t20)
    env.glob['gNav'] = dict(nav0)
    R.ouvre(t20, 'Scr_Projets', env)
    doit(env.glob['gNav'] == dict(nav0, Metier='projets'), 'Scr_Projets.OnVisible : seul le métier change')
    e = R.ouvre(t20, 'Scr_ProjParam', env)
    e.agit('prm_btnRailO', 'OnSelect', e.ligne('prm_galRailOuvert', Cle='projets'))
    doit(env.journal[-1] == ('Navigate', 'Scr_Projets') and env.glob['gNav'] == dict(nav0, Metier='projets'), 'Scr_ProjParam : rail Projets -> accueil')
    e = R.ouvre(t20, 'Scr_Projets', env)
    n0 = len(env.journal)
    e.agit('prj_btnRailM', 'OnSelect', e.ligne('prj_galRail', Cle='projets'))
    doit(len(env.journal) == n0, 'Scr_Projets : rail Projets (écran actuel) sans effet')
    for P in ('prj', 'prm'):
        fx = props['Scr_Projets' if P == 'prj' else 'Scr_ProjParam'][1][(f'{P}_txtAller', 'OnChange')]
        doit(A.RECH_AP in fx and A.RECH_AV not in fx, f'{P}_txtAller : « Aller à » repasse au métier Locaux')
    _, pp = props['Scr_ProjParam']
    doit(pp[('prm_btnRetour', 'OnSelect')] == 'Navigate(Scr_Projets, ScreenTransition.None)' and
         pp[('prm_btnFil0', 'OnSelect')] == 'Navigate(Scr_Projets, ScreenTransition.None)', 'Scr_ProjParam : retour vers Scr_Projets')
    _, pj = props['Scr_Projets']
    doit(pj[('prj_btnParam', 'OnSelect')] == pj[('prj_btnTParam', 'OnSelect')] == 'Navigate(Scr_ProjParam, ScreenTransition.None)', 'Scr_Projets : Paramètres')
    vues = [n for n, _, _ in props['Scr_Projets'][0] if n.startswith('prj_') and ('Vue' in n or 'Lot' in n and 'Lot2' not in n)]
    doit(all((n, 'OnSelect') not in pj and (n, 'TabIndex') not in pj for n in vues) and len(vues) == 10, f'barre des vues : cliquable ? {vues}')
    print('10. navigation : cibles existantes, Projets ne change que gNav.Metier (rail, garde, avance automatique), sortie du module, retours')

    # 11. écritures et lectures
    for nom in base['ecrans']:
        e0 = sorted(SP_ECRIT.findall(base['ecrans'][nom]))
        e1 = sorted(SP_ECRIT.findall(t20['ecrans'][nom]))
        doit(e0 == e1, f'{nom} : écritures SharePoint changées')
    doit(not SP_ECRIT.findall(t20['ecrans']['Scr_Projets']), 'Scr_Projets : écriture')
    ecr = SP_ECRIT.findall(t20['ecrans']['Scr_ProjParam'])
    doit(ecr == [('Patch', 'MIHA - Paramètres')], f'Scr_ProjParam : écritures {ecr}')
    for nom in NOUVEAUX:
        for fx in props[nom][1].values():
            for m in re.finditer(r'\bPatch\(', fx):
                a1 = E14.args_haut(fx, m.end() - 1)
                doit(a1[0].strip() == "'MIHA - Paramètres'" or (len(a1) == 2 and a1[0].strip() == 'gNav'), f'{nom} : Patch sur {a1[0][:30]}')
                if a1[0].strip() == "'MIHA - Paramètres'":
                    doit(a1[2].strip() == '{Valeur: v}', f'{nom} : Patch écrit {a1[2]}')
        doit("'Liste des projets'" not in t20['ecrans'][nom], f'{nom} : lit « Liste des projets »')
    lect = [k for k, fx in props['Scr_ProjParam'][1].items() if "'MIHA - Paramètres'" in fx]
    doit(sorted(lect) == [('Scr_ProjParam', 'OnVisible'), ('prm_btnCharger', 'OnSelect'), ('prm_btnEcrire', 'OnSelect')], f'lectures : {lect}')
    print("11. écritures : une seule, Patch('MIHA - Paramètres', …, {Valeur: v}) dans Scr_ProjParam ; aucune lecture de « Liste des projets »")

    # 12. simulation de Scr_ProjParam
    simulation(t20, doit)

    # 13. accessibilité
    accessibilite(t20, props, doit)

    # 14. icônes
    tab = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1))
    cles2c = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'Icones2C = Table\((.*?)\n\);', en, re.S).group(1))
    doit(cles2c[-1] == 'x_reglages' and len(cles2c) == 13, f'Icones2C : {cles2c}')
    for nom in NOUVEAUX:
        for k2 in re.findall(r'IcoSvg\("([a-z_0-9]+)"', t20['ecrans'][nom]):
            doit(k2 in tab, f'{nom} : IcoSvg("{k2}") absente')
        for k2 in re.findall(r'Ico2C\("([a-z_0-9]+)"', t20['ecrans'][nom]):
            doit(k2 in cles2c, f'{nom} : Ico2C("{k2}") absente')
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' "
           f"stroke-linejoin='round'><path d='{d}' stroke='#E4EEEE'/><path d='{a}' stroke='#E39A4B'/></svg>")
    nums = [float(x) for x in re.findall(r'-?\d*\.?\d+', d + ' ' + a)]
    doit(len(svg) <= 360 and all(-4 <= v <= 24 for v in nums), f'x_reglages : {len(svg)} octets')
    print(f'14. icônes : clés IcoSvg et Ico2C des deux écrans présentes ; x_reglages {len(svg)} octets, deux calques, grille 24')

    # 15. variante des noms de colonnes
    _, pv = E14.controles(t20['variante'])
    _, pn = props['Scr_ProjParam']
    rempl = [("r.'Clé'", 'r.Title'), ('r.ValeurParDefaut', "r.'Valeur par défaut'"), ('r.TypeValeur', 'r.Type'), ('r.Unite', "r.'Unité'")]
    for kk, fx in pv.items():
        doit(check(fx) == 'ok', f'variante {kk} : fxcheck')
        if fx != pn[kk]:
            g = fx
            for a1, b1 in rempl:
                g = g.replace(a1, b1)
            doit(g == pn[kk], f'variante {kk} : autre changement que les noms de colonnes')
            try:
                to_fr(fx)
            except Exception as e:  # noqa: BLE001
                err.append(f'variante {kk} : to_fr {e}')
    print("15. variante ('Clé', ValeurParDefaut, TypeValeur, Unite) : seules les références de colonnes changent, formules valides")


# ====================================================================== 12. simulation
def simulation(t20, doit):
    env = R.environnement(t20)
    e = R.ouvre(t20, 'Scr_ProjParam', env)
    col = env.glob['colPrm']
    doit(env.glob['gPrmEtat'] == 'lu' and len(col) == 10 and env.glob['gPrmEdit'] is True, 'chargement : 10 lignes, droit de modification')
    gr = [(g['Groupe'], int(g['N']), int(g['Fixes'])) for g in env.glob['colPrmGr']]
    doit(gr == [("Points d'attention", 4, 1), ('Suivi et planning', 3, 0), ('Journal', 2, 1), ('Export', 1, 0)], f'groupes : {gr}')
    doit(env.ctx['locPrmGroupe'] == "Points d'attention", 'groupe affiché au départ')
    doit(e.texte('prm_lblSous') == '10 réglages · tous à leur valeur par défaut', f'sous-titre : {e.texte("prm_lblSous")}')
    doit(e.texte('prm_lblGrS') == '4 réglages · 1 règle fixe', 'sous-titre du groupe')
    aff = {r['Cle'].split('.')[1]: e.env.eval('ParamTexte(Typ, Val, Unite)', **r) for r in col}
    attendu = {'SeuilEstimation': f'10{NB}%', 'SeuilEngage': f'0{NB}%', 'FactureSupEngage': 'Oui', 'Budget0AVerifier': 'Oui',
               'SuiviAncienJours': 'désactivé', 'PlanningHorizonMois': f'0{NB}mois', 'ClotureRecenteMois': f'12{NB}mois',
               'Justificatif': 'Demandé', 'LignesFictives': 'Exclues', 'AdresseMIHA': 'non renseigné'}
    doit(aff == attendu, f'valeurs affichées : {aff}')
    doit([r['Lib'] for r in col] == [t for _, t, _ in A.LIBELLES], 'libellés lisibles, ordre des libellés')
    doit({r['Cle']: r['Ed'] for r in col}['Projets.Justificatif'] == 'choix' and {r['Cle']: r['Ed'] for r in col}['Projets.FactureSupEngage'] == 'ouinon',
         'éditeurs par type')
    # validation : (type, saisie, vide permis) -> (erreur ?, texte stocké)
    cas = [('Pourcentage', '10', False, '', '0.10'), ('Pourcentage', '12,5', False, '', '0.125'), ('Pourcentage', '12.5', False, '', '0.125'),
           ('Pourcentage', '0', False, '', '0.00'), ('Pourcentage', '100', False, '', '1.00'), ('Pourcentage', '100,5', False, 'entre 0 et 100', None),
           ('Pourcentage', '-1', False, 'un nombre de 0 à 100', None), ('Pourcentage', '12,345', False, 'deux décimales', None),
           ('Pourcentage', 'abc', False, 'un nombre de 0 à 100', None), ('Pourcentage', '', False, 'ne peut pas être vide', None),
           ('Pourcentage', ' 15 ', False, '', '0.15'), ('Nombre', '30', True, '', '30'), ('Nombre', '', True, '', ''),
           ('Nombre', '', False, 'ne peut pas être vide', None), ('Nombre', '3,5', False, 'entier', None), ('Nombre', '1e3', False, 'entier', None),
           ('Nombre', '-2', False, 'entier', None), ('Texte', 'x' * 255, True, '', 'x' * 255), ('Texte', 'x' * 256, True, '255 caractères', None),
           ('Oui/Non', 'Non', False, '', 'Non'), ('Choix', 'Désactivé', False, '', 'Désactivé')]
    for typ, s, vide, err_attendue, sto in cas:
        er = env.eval('ParamErreur(t, s, v)', t=typ, s=s, v=vide)
        doit((err_attendue in er) if err_attendue else er == '', f'ParamErreur({typ}, {s[:12]!r}) = {er!r}')
        if sto is not None:
            doit(env.eval('ParamSto(t, s)', t=typ, s=s) == sto, f'ParamSto({typ}, {s[:12]!r}) = {env.eval("ParamSto(t, s)", t=typ, s=s)!r}')
            doit(not env.eval('ParamModifie(t, s, v, vi)', t=typ, s=s, v=sto, vi=vide), f'ParamModifie({typ}, {s[:12]!r}) après stockage')
    for typ, a, b, eq in (('Pourcentage', '0', '0.00', True), ('Pourcentage', '0.1', '0.10', True), ('Pourcentage', '0.1', '0.15', False),
                          ('Nombre', '', '', True), ('Nombre', '0', '', False), ('Texte', 'Exclues', 'Exclues ', True)):
        doit(env.eval('ParamEgal(t, a, b)', t=typ, a=a, b=b) == eq, f'ParamEgal({typ}, {a!r}, {b!r})')
    for typ, v, a in (('Pourcentage', '0.10', '10'), ('Pourcentage', '0.125', '12,5'), ('Pourcentage', 'abc', 'abc'), ('Nombre', '12', '12'), ('Nombre', '', '')):
        doit(env.eval('ParamAff(t, v)', t=typ, v=v) == a, f'ParamAff({typ}, {v!r})')
    # état initial d'une ligne : rien à enregistrer, pas de « Rétablir »
    r1 = e.ligne('prm_galReglages', Cle='Projets.SeuilEstimation')
    vis = lambda n, r: e.visible(n, r)  # noqa: E731
    doit(vis('prm_txtValeur', r1) and not vis('prm_btnEcrire', r1) and not vis('prm_btnAnnuler', r1) and not vis('prm_btnRetablir', r1)
         and not vis('prm_lblValeur', r1), 'ligne au repos (administrateur)')
    # enregistrement réussi
    e.tape('prm_txtValeur', r1, '15')
    doit(vis('prm_btnEcrire', r1) and vis('prm_btnAnnuler', r1) and e.texte('prm_lblEnCours') == '1 modification non enregistrée', 'saisie valide')
    n0 = len(env.journal)
    e.agit('prm_btnEcrire', 'OnSelect', r1)
    patchs = [j for j in env.journal[n0:] if j[0] == 'Patch']
    doit(patchs == [('Patch', 'MIHA - Paramètres', {'Valeur': '0.15'})], f'Patch : {patchs}')
    r1 = e.ligne('prm_galReglages', Cle='Projets.SeuilEstimation')
    sp = next(x for x in env.sources['MIHA - Paramètres'] if x['Title'] == 'Projets.SeuilEstimation')
    doit(sp['Valeur'] == '0.15' and r1['Val'] == '0.15' and r1['Aff'] == '15' and r1['Saisie'] == '15' and not r1['Err'], 'après enregistrement')
    doit(r1['Msg'] == f'Enregistré à 21:30 : 15{NB}%.' and e.texte('prm_lblLigneMsg', r1) == r1['Msg'], f'message : {r1["Msg"]!r}')
    doit(('prm_txtValeur', r1['ID']) not in e.saisies and not vis('prm_btnEcrire', r1) and vis('prm_btnRetablir', r1), 'après : Rétablir proposé')
    doit(e.texte('prm_lblSous') == '10 réglages · 1 diffère de sa valeur par défaut' and env.glob['gMsg'] == '', 'sous-titre après')
    doit(e.texte('prm_lblMeta', r1).startswith('Modifié le 09/12/2026 à 21:30 par Anand Reckem'), 'modifié le / par mis à jour')
    # Rétablir puis Enregistrer : retour au défaut
    e.agit('prm_btnRetablir', 'OnSelect', r1)
    r1 = e.ligne('prm_galReglages', Cle='Projets.SeuilEstimation')
    doit(r1['Saisie'] == '10' and e.valeur(e.index['prm_txtValeur'], 'Text', r1) == '10' and vis('prm_btnEcrire', r1), 'Rétablir : champ au défaut')
    e.agit('prm_btnEcrire', 'OnSelect', r1)
    doit(sp['Valeur'] == '0.10', 'Rétablir + Enregistrer : 0.10 écrit')
    doit([j for j in env.journal if j[0] == 'Patch'][-1] == ('Patch', 'MIHA - Paramètres', {'Valeur': '0.10'}), 'dernier Patch : défaut')
    # saisie invalide : pas d'enregistrement possible, message près du champ, bordure Danger
    r2 = e.ligne('prm_galReglages', Cle='Projets.SeuilEngage')
    e.tape('prm_txtValeur', r2, '120')
    doit(not vis('prm_btnEcrire', r2) and vis('prm_btnAnnuler', r2) and e.texte('prm_lblLigneMsg', r2) == 'Pourcentage attendu entre 0 et 100.'
         and e.valeur(e.index['prm_txtValeur'], 'BorderColor', r2) == env.eval('gPal.Danger'), 'saisie invalide')
    doit('Erreur : Pourcentage attendu entre 0 et 100.' in FX.texte(e.valeur(e.index['prm_txtValeur'], 'AccessibleLabel', r2)), 'erreur dans le libellé accessible')
    e.agit('prm_btnAnnuler', 'OnSelect', r2)
    r2 = e.ligne('prm_galReglages', Cle='Projets.SeuilEngage')
    doit(r2['Saisie'] == '0' and ('prm_txtValeur', r2['ID']) not in e.saisies and not vis('prm_btnAnnuler', r2), 'Annuler')
    # « 0,00 » pour 0 : pas une modification
    e.tape('prm_txtValeur', r2, '0,00')
    doit(not vis('prm_btnEcrire', r2) and not vis('prm_btnAnnuler', r2), '0,00 = 0 : rien à enregistrer')
    # bascule Oui/Non (défaut non vide : Oui <-> Non seulement)
    r3 = e.ligne('prm_galReglages', Cle='Projets.FactureSupEngage')
    e.agit('prm_imgBascule', 'OnSelect', r3)
    r3 = e.ligne('prm_galReglages', Cle='Projets.FactureSupEngage')
    e.agit('prm_imgBascule', 'OnSelect', r3)
    r3 = e.ligne('prm_galReglages', Cle='Projets.FactureSupEngage')
    doit(r3['Saisie'] == 'Oui' and not vis('prm_btnEcrire', r3), 'bascule : Oui -> Non -> Oui, jamais vide')
    # échec d'écriture : valeur précédente rétablie, messages
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe='Journal'))
    rj = e.ligne('prm_galReglages', Cle='Projets.Justificatif')
    e.saisies[('prm_ddChoix', rj['ID'])] = 'Désactivé'
    e.agit('prm_ddChoix', 'OnChange', rj)
    env.echec_ecriture = "Accès refusé. Vous n'avez pas l'autorisation d'effectuer cette action."
    rj = e.ligne('prm_galReglages', Cle='Projets.Justificatif')
    e.agit('prm_btnEcrire', 'OnSelect', rj)
    rj = e.ligne('prm_galReglages', Cle='Projets.Justificatif')
    spj = next(x for x in env.sources['MIHA - Paramètres'] if x['Title'] == 'Projets.Justificatif')
    doit(spj['Valeur'] == 'Demandé' and rj['Saisie'] == 'Demandé' and rj['Err'] and ('prm_ddChoix', rj['ID']) not in e.saisies, 'échec : valeur rétablie')
    doit(rj['Msg'].startswith('Échec de l\'enregistrement : valeur précédente rétablie (Demandé). Détail : Accès refusé.'), f'échec : {rj["Msg"]!r}')
    doit(env.glob['gMsg'].startswith("Justificatif d'une mise à jour : échec de l'enregistrement. Accès refusé.") and
         e.valeur(e.index['prm_lblLigneMsg'], 'Color', rj) == env.eval('gPal.Danger'), f'gMsg : {env.glob["gMsg"]!r}')
    env.echec_ecriture = None
    # règles fixes : verrouillées même pour l'administrateur
    rf = e.ligne('prm_galReglages', Cle='Projets.LignesFictives')
    doit(not any(vis(n, rf) for n in ('prm_txtValeur', 'prm_ddChoix', 'prm_imgBascule', 'prm_btnEcrire', 'prm_btnRetablir', 'prm_lblDefaut')) and
         vis('prm_imgCadenas', rf) and vis('prm_lblFixe', rf) and e.texte('prm_lblValeur', rf) == 'Exclues', 'règle fixe')
    # vide permis seulement si le défaut est vide
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe='Suivi et planning'))
    rs = e.ligne('prm_galReglages', Cle='Projets.SuiviAncienJours')
    rh = e.ligne('prm_galReglages', Cle='Projets.PlanningHorizonMois')
    e.tape('prm_txtValeur', rs, '30')
    doit(vis('prm_btnEcrire', rs), 'suivi ancien : 30 jours')
    e.tape('prm_txtValeur', rs, '')
    doit(not vis('prm_btnEcrire', rs) and not vis('prm_btnAnnuler', rs), 'suivi ancien : vide = désactivé, accepté')
    e.tape('prm_txtValeur', rh, '')
    doit(not vis('prm_btnEcrire', rh) and 'ne peut pas être vide' in e.texte('prm_lblLigneMsg', rh), 'horizon : vide refusé')
    # lien Historique : masqué sans identifiant de liste ; adresse exacte avec
    doit(not vis('prm_btnHist', rs), 'Historique masqué tant que ParamListe.Id est vide')
    env.cache_nom['ParamListe'] = dict(env.eval('ParamListe'), Id='1234')
    e.agit('prm_btnHist', 'OnSelect', rs)
    doit(env.journal[-1] == ('Launch', 'https://helorabe.sharepoint.com/sites/masterplan/_layouts/15/Versions.aspx?list=%7B1234%7D&ID=5'),
         f'Historique : {env.journal[-1]}')
    # lecture seule
    env = R.environnement(t20, droit=False)
    e = R.ouvre(t20, 'Scr_ProjParam', env)
    edit = ('prm_txtValeur', 'prm_ddChoix', 'prm_imgBascule', 'prm_btnEcrire', 'prm_btnAnnuler', 'prm_btnRetablir', 'prm_lblUnite', 'prm_lblBascule')
    for g in env.glob['colPrmGr']:
        e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe=g['Groupe']))
        for r in e.items(e.index['prm_galReglages']):
            doit(not any(e.visible(n, r) for n in edit) and e.visible('prm_lblValeur', r), f'lecture seule : {r["Cle"]}')
    doit(not e.visible('prm_lblQAuj') and e.texte('prm_lblSous').endswith('· lecture seule') and
         e.texte('prm_lblQAcces').startswith('Lecture seule'), 'lecture seule : textes')
    # lecture impossible, liste vide
    env = R.environnement(t20)
    env.sources['MIHA - Paramètres'] = R.Panne()
    e = R.ouvre(t20, 'Scr_ProjParam', env)
    doit(env.glob['gPrmEtat'] == 'erreur' and not env.glob['colPrm'] and e.texte('prm_lblEtatT') == 'Lecture impossible' and
         e.visible('prm_btnReessayer') and not e.visible('prm_galReglages') and 'ne répond pas' in e.texte('prm_lblEtatX'), 'lecture impossible')
    env.sources['MIHA - Paramètres'] = R.liste_parametres()
    e.agit('prm_btnReessayer')
    doit(env.glob['gPrmEtat'] == 'lu' and len(env.glob['colPrm']) == 10 and e.visible('prm_galReglages'), 'Réessayer')
    env = R.environnement(t20)
    env.sources['MIHA - Paramètres'] = [dict(x, Module={'Value': 'Autre'}) for x in R.liste_parametres()]
    e = R.ouvre(t20, 'Scr_ProjParam', env)
    doit(e.texte('prm_lblEtatT') == 'Aucun réglage pour le module Projets' and not e.visible('prm_btnReessayer'), 'liste sans ligne Projets')
    print('12. simulation : chargement, 4 groupes, 10 valeurs, 21 cas de validation, enregistrement, Rétablir, Annuler, échec (valeur '
          'rétablie), règles fixes, vide permis, Historique, lecture seule, lecture impossible, liste vide')


# ====================================================================== 13. accessibilité
def accessibilite(t20, props, doit):
    import miha
    import chargement as CH
    communs = set()
    for P in ('prj', 'prm'):
        for bloc in (A.T.entete(P, [('"x"', '=true'), ('"y"', None)]), A.rail_module(P), miha.statut(P, 32, 72), CH.voile(P)):
            communs |= set(R.Ecran._noms(bloc))
    for nom in NOUVEAUX:
        c, p = props[nom]
        doit(sum(1 for (n, k), v in p.items() if k == 'Role' and v == 'TextRole.Heading1') == 1, f'{nom} : un seul titre de niveau 1')
        for n, typ, gal in c:
            if n in communs:
                continue
            inter = (n, 'OnSelect') in p or typ.startswith(('Classic/TextInput', 'Classic/DropDown'))
            if not inter or typ.startswith('Label'):
                doit(not (inter and typ.startswith('Label') and n != 'prm_btnCharger'), f'{nom}.{n} : étiquette cliquable (pas de focus visible)')
                continue
            doit(bool(p.get((n, 'AccessibleLabel'), '').strip('"')), f'{nom}.{n} : libellé accessible')
            if not typ.startswith(('Classic/TextInput', 'Classic/DropDown')):
                doit(p.get((n, 'TabIndex')) == '0', f'{nom}.{n} : TabIndex 0')
            ep = p.get((n, 'FocusedBorderThickness'), '0')
            doit(ep.isdigit() and int(ep) >= 2, f'{nom}.{n} : focus visible ({ep})')
            for dim in ('Width', 'Height'):
                v = p.get((n, dim), '0')
                doit(not v.lstrip('-').isdigit() or int(v) >= 24, f'{nom}.{n} : cible {dim} {v} < 24')
    # contrastes (WCAG 1.4.3 texte, 1.4.11 composants et focus)
    env_s, env_c = R.environnement(t20), R.environnement(t20, sombre=False)
    paires = [('Encre', 'Surface', 4.5), ('Encre2', 'Surface', 4.5), ('Encre2', 'Fond', 4.5), ('AccentTexte', 'Surface', 4.5),
              ('Danger', 'Surface', 4.5), ('ChampTexte', 'Champ', 4.5), ('Encre', 'Actif', 4.5), ('Chaud', 'Surface', 3.0), ('Chaud', 'Fond', 3.0),
              ('TraitFort', 'Fond', 1.0)]
    for env in (env_s, env_c):
        pal = env.glob['gPal']
        theme = 'sombre' if pal['Sombre'] else 'clair'
        for a1, b1, mini in paires:
            rr = ratio(pal['Hx' + a1], pal['Hx' + b1])
            doit(rr >= mini, f'contraste {theme} {a1}/{b1} : {rr:.2f} < {mini}')
        bouton_txt = pal['HxSurAccent'] if pal['Sombre'] else pal['HxBlanc']
        doit(ratio(bouton_txt, pal['HxAccentTexte']) >= 4.5, f'contraste {theme} : texte du bouton Enregistrer {ratio(bouton_txt, pal["HxAccentTexte"]):.2f}')
        doit(ratio(pal['HxFocus'], pal['HxSurface']) >= 3, f'contraste {theme} : focus sur Surface')
        bord = pal['HxBouton'] if pal['Sombre'] else pal['HxEncre2']
        doit(ratio(bord, pal['HxSurface']) >= 3, f'contraste {theme} : bord des champs d\'édition {ratio(bord, pal["HxSurface"]):.2f}')
    # textes : aucun débordement dans les états simulés (marge d'estimation 10 %)
    ecrans = []
    orig = R.Ecran.__init__

    def init(self, *a, **k):
        orig(self, *a, **k)
        self.marge = 1.1
        ecrans.append(self)
    R.Ecran.__init__ = init
    try:
        res = R.scenarios(t20)
    finally:
        R.Ecran.__init__ = orig
    for nom_sc, _, er in res:
        doit(not er, f'maquette {nom_sc} : formules non évaluées {er[:2]}')
    vus = set()
    for e in ecrans:
        for n, txt, motif in e.depassements:
            if n[:4] in ('prj_', 'prm_') and n not in communs and (n, motif) not in vus:
                vus.add((n, motif))
                doit(False, f'{e.nom}.{n} : texte trop long ({motif}) : {txt[:50]!r}')
    print(f'13. accessibilité : libellés, TabIndex, focus 2 px et plus, cibles de 24 px, titres, contrastes des deux thèmes ; textes sans '
          f'débordement dans {len(res)} états')


def _noms(bloc):
    out = []
    for it in bloc:
        for n, c in it.items():
            out.append(n)
            out += _noms(c.get('Children') or [])
    return out


R.Ecran._noms = staticmethod(_noms)

def liste_studio():
    """Pour l'arbitre : propriétés à remplacer dans les écrans existants (syntaxe française, prête à coller), contrôles ajoutés."""
    base, t20 = G.lance('base'), G.lance('t20')
    for nom, y0 in base['ecrans'].items():
        c0, p0 = E14.controles(y0)
        c1, p1 = E14.controles(t20['ecrans'][nom])
        diff = sorted(k for k in set(p0) | set(p1) if p0.get(k) != p1.get(k))
        if not diff:
            continue
        ajoutes = [n for n, _, _ in c1 if n not in {m for m, _, _ in c0}]
        print(f'## {nom} : {len(diff)} propriété(s)' + (f', contrôle(s) ajouté(s) : {", ".join(ajoutes)} (coller l\'écran entier)' if ajoutes else ''))
        for ctl, prop in diff:
            if ctl in ajoutes:
                continue
            print(f'- {ctl}.{prop} = {to_fr(p1[(ctl, prop)])}')


if __name__ == '__main__':
    if '--liste' in sys.argv:
        liste_studio()
    else:
        main()
