"""T23, équipe C : intégration du tableau de bord « Locaux » au-dessus de v10, sur le modèle de tools/miha_t21.py.

    v10 (régénéré en mémoire par tools/miha_t21.py, contrôlé identique aux fichiers de v10/)
      + couche de A   : rounds/T23/A/t23_a.py   formules(en) -> en ; facultatifs : ecran(nom, yaml), nouveaux()
      + écran de B    : rounds/T23/B/t23_b.py   nouveaux() -> [(nom, yaml)] ; ecran(nom, yaml) -> yaml ;
                                                facultatifs : formules(en) (après A), AU_PREMIER_PLAN {écran: [(galerie, bouton)]}
      + bloc |- (miha_t15.bloc), comme miha_t21
      + corrections de C (CORRECTIONS_C) : Scr_Coupe, cou_galEtages, rectangles cliquables des étages au premier plan
        (règle 3 de la consigne ; le tableau de bord ouvre la coupe au clic sur un bloc).
La base est la CHAÎNE tools/miha_t21.py (ecrans(), formules()), relue à chaque lancement : quand l'arbitre fige T22 dans
rounds/T21/F/ puis régénère v10/, t23_c.py reprend ces changements sans copie à refaire. Si v10/ sur disque est plus
ancien que la chaîne (régénération pas encore faite), c'est dit et la chaîne fait foi ; s'il en diffère alors qu'il est
plus récent, c'est une erreur (v10/ modifié hors chaîne).
Tant que A ou B n'ont pas livré, les bouchons de rounds/T23/C/bouchons/ prennent leur place (et c'est écrit à l'écran).

Usage :
    python3 -B rounds/T23/C/t23_c.py [dossier_de_sortie] [--bouchons] [--a chemin_t23_a.py] [--b chemin_t23_b.py]
Sortie par défaut : rounds/T23/C/sortie/ (App.Formulas.en.pfx, App.Formulas.fr.pfx, screens/*.yaml, MANIFESTE.txt).
Refus d'écrire dans un dossier de version existant (v3 à v10) : v10 reste la base intacte."""
import contextlib
import importlib.util
import io
import os
import sys

sys.dont_write_bytecode = True
NORAH = '/home/claude/norah'
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f'{NORAH}/tools')
V10 = f'{NORAH}/v10'
SORTIE = f'{ICI}/sortie'
A_REEL = f'{NORAH}/rounds/T23/A/t23_a.py'
B_REEL = f'{NORAH}/rounds/T23/B/t23_b.py'
A_BOUCHON = f'{ICI}/bouchons/t23_a_bouchon.py'
B_BOUCHON = f'{ICI}/bouchons/t23_b_bouchon.py'
INTERDITS = [f'{NORAH}/v{i}' for i in range(3, 11)]


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()):
        s.loader.exec_module(m)
    return m


def base_v10():
    """v10 régénéré en mémoire par miha_t21 (ecrans(), formules()), comparé aux fichiers de v10/ (lecture seule)."""
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t21 as M21
        ecr = dict(M21.ecrans())
        en = M21.formules()
    from miha_t15 import T, bloc
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
    ecarts = []
    disque = sorted(f[:-5] for f in os.listdir(f'{V10}/screens') if f.endswith('.yaml'))
    if sorted(ecr) != disque:
        ecarts.append(f'liste des écrans : mémoire {sorted(ecr)} / disque {disque}')
    for nom, y in ecr.items():
        p = f'{V10}/screens/{nom}.yaml'
        if not os.path.exists(p) or lit(p) != y:
            ecarts.append(f'{nom} : régénéré différent de v10/')
    if lit(f'{V10}/App.Formulas.en.pfx') != en:
        ecarts.append('App.Formulas.en : régénéré différent de v10/')
    if lit(f'{V10}/App.Formulas.fr.pfx') != T.to_fr(en):
        ecarts.append('App.Formulas.fr : régénéré différent de v10/')
    # v10/ en retard sur la chaîne (l'arbitre n'a pas encore régénéré) ou modifié hors chaîne ?
    import glob
    sources = glob.glob(f'{NORAH}/rounds/T21/F/*.py') + glob.glob(f'{NORAH}/rounds/T20/F/*.py') + glob.glob(f'{NORAH}/tools/miha_t*.py')
    plus_recent_source = max(os.path.getmtime(f) for f in sources)
    plus_ancien_v10 = min(os.path.getmtime(f) for f in glob.glob(f'{V10}/screens/*.yaml') + glob.glob(f'{V10}/App.Formulas.*.pfx'))
    retard = bool(ecarts) and plus_recent_source > plus_ancien_v10
    return dict(M21=M21, T=T, bloc=bloc, en=en, ecr=ecr, ecarts=ecarts, retard=retard)


# Corrections de C sur des écrans de v10 (écran, galerie, rectangle cliquable, nom du fond créé). verif_studio relevait, dans
# v10, les rectangles d'étage de la coupe sous leurs étiquettes (cou_galEtages), comme prj_btnTab avant T22.
CORRECTIONS_C = {'Scr_Coupe': [('cou_galEtages', 'cou_btnEtageB', 'cou_fondEtageB'), ('cou_galEtages', 'cou_btnEtage', 'cou_fondEtage')]}
SURVOL = '=If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))'      # comme tools/miha.py : survol semi-transparent
APPUI = '=If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))'


def premier_plan_fond(y, galerie, bouton, fond):
    """Met le rectangle cliquable `bouton` en dernier enfant de `galerie` (au premier plan), transparent, survol et appui
    semi-transparents ; son aspect (Fill de sélection, position, visibilité) reste dessous dans un rectangle `fond` sans
    OnSelect, à sa place d'origine. Même principe que tools/miha.py (_premier_plan) ; texte YAML touché seulement là."""
    import yaml
    from build import emit_ctrl
    assert not __import__('re').search(rf'\b{fond}\b', y), f'{fond} existe déjà'
    L = y.split('\n')
    ind = lambda l: len(l) - len(l.lstrip())  # noqa: E731
    g = next(i for i, l in enumerate(L) if l.strip() == f'- {galerie}:')
    fin_g = next((i for i in range(g + 1, len(L)) if L[i].strip() and ind(L[i]) <= ind(L[g])), len(L))
    b = next(i for i in range(g, fin_g) if L[i].strip() == f'- {bouton}:')
    ib = ind(L[b])
    fin_b = next((i for i in range(b + 1, fin_g) if L[i].strip() and ind(L[i]) <= ib), fin_g)
    spec = yaml.safe_load('\n'.join(l[ib:] for l in L[b:fin_b]))[0][bouton]
    p = spec['Properties']
    fond_p = {k: p[k] for k in ('X', 'Y', 'Width', 'Height', 'Fill', 'Visible') if k in p}
    clic_p = dict(p, Fill='=gPal.Transparent', HoverFill=SURVOL, PressedFill=APPUI, BorderThickness='=0')
    clic_p.pop('BorderColor', None)
    clic_p.pop('BorderStyle', None)
    lignes_fond = emit_ctrl(fond, {'Control': spec['Control'], 'Properties': fond_p}, ib)
    lignes_clic = emit_ctrl(bouton, {'Control': spec['Control'], 'Properties': clic_p}, ib)
    return '\n'.join(L[:b] + lignes_fond + L[fin_b:fin_g] + lignes_clic + L[fin_g:])


def modules(chemin_a=None, chemin_b=None, bouchons=False):
    """Couche A et écran B : les vrais s'ils existent (ou les chemins donnés), sinon les bouchons de C."""
    ca = chemin_a or (A_BOUCHON if bouchons or not os.path.exists(A_REEL) else A_REEL)
    cb = chemin_b or (B_BOUCHON if bouchons or not os.path.exists(B_REEL) else B_REEL)
    A = _charge('t23_a_integre', ca)
    B = _charge('t23_b_integre', cb)
    return A, B, ca, cb


def construit(chemin_a=None, chemin_b=None, bouchons=False, base=None):
    """Assemble en mémoire ; rien n'est écrit. Rend {en, fr, ecr, base, A, B, ca, cb, nouveaux, changes}."""
    base = base or base_v10()
    A, B, ca, cb = modules(chemin_a, chemin_b, bouchons)
    bloc, T, M21 = base['bloc'], base['T'], base['M21']
    def etape(qui, quoi, f, *a):
        try:
            return f(*a)
        except Exception as e:  # noqa: BLE001
            raise SystemExit(f'{qui}.{quoi} a échoué : {type(e).__name__} {e}\n(si la chaîne v10 vient de changer, par exemple '
                             f'T22 figé dans rounds/T21/F/, le texte que {qui} retouche a peut-être bougé)')
    en = etape('A', 'formules', A.formules, base['en'])
    if hasattr(B, 'formules'):
        en = etape('B', 'formules', B.formules, en)
    ecr = {}
    for nom, y in base['ecr'].items():
        if hasattr(A, 'ecran'):
            y = etape('A', f'ecran({nom})', A.ecran, nom, y)
        ecr[nom] = bloc(etape('B', f'ecran({nom})', B.ecran, nom, y))
    nouv = (etape('A', 'nouveaux', A.nouveaux) if hasattr(A, 'nouveaux') else []) + etape('B', 'nouveaux', B.nouveaux)
    for nom, y in nouv:
        ecr[nom] = bloc(y)
    for nom, paires in getattr(B, 'AU_PREMIER_PLAN', {}).items():
        for g, b in paires:
            ecr[nom] = M21.premier_plan(ecr[nom], g, b)
    avant_c = dict(ecr)
    corrections = []
    for nom, liste in CORRECTIONS_C.items():
        for g, b, f in liste:
            ecr[nom] = bloc(premier_plan_fond(ecr[nom], g, b, f))
            corrections.append(f'{nom} : {g}, {b} au premier plan (transparent, survol semi-transparent), aspect gardé dessous dans {f}')
    changes = sorted(n for n in ecr if n in base['ecr'] and ecr[n] != base['ecr'][n])
    return dict(en=en, fr=T.to_fr(en), ecr=ecr, base=base, A=A, B=B, ca=ca, cb=cb, nouveaux=[n for n, _ in nouv], changes=changes,
                avant_c=avant_c, corrections=corrections)


def ecrit(r, out):
    out = os.path.realpath(out)
    for d in INTERDITS:
        if out == os.path.realpath(d) or out.startswith(os.path.realpath(d) + os.sep):
            raise SystemExit(f'refus : {out} est un dossier de version existant ({d}) ; v10 reste la base intacte')
    import yaml
    os.makedirs(f'{out}/screens', exist_ok=True)
    for f in os.listdir(f'{out}/screens'):
        if f.endswith('.yaml') and f[:-5] not in r['ecr']:
            os.remove(f'{out}/screens/{f}')
    open(f'{out}/App.Formulas.en.pfx', 'w', encoding='utf-8').write(r['en'])
    open(f'{out}/App.Formulas.fr.pfx', 'w', encoding='utf-8').write(r['fr'])
    for nom, y in r['ecr'].items():
        yaml.safe_load(y)
        open(f'{out}/screens/{nom}.yaml', 'w', encoding='utf-8').write(y)
    def props(y):
        d = yaml.safe_load(y)['Screens']
        (_, e), = d.items()
        out, ctl = {}, set()

        def parc(ch):
            for it in ch or []:
                for n, c in it.items():
                    ctl.add(n)
                    for k, v in (c.get('Properties') or {}).items():
                        out[(n, k)] = str(v)
                    parc(c.get('Children'))
        for k, v in (e.get('Properties') or {}).items():
            out[('(écran)', k)] = str(v)
        parc(e.get('Children'))
        return out, ctl
    detail = {}
    for n in r['changes']:
        p0, c0 = props(r['base']['ecr'][n])
        p1, c1 = props(r['ecr'][n])
        diff = sorted(k for k in set(p0) | set(p1) if p0.get(k) != p1.get(k))
        detail[n] = (diff, sorted(c1 - c0), sorted(c0 - c1))
    m = ['T23 : v10 + couche A + écran B + corrections de C (rounds/T23/C/t23_c.py)',
         'base : chaîne tools/miha_t21.py relue au lancement' + (' (v10/ sur disque en retard sur la chaîne : régénération attendue)'
                                                                 if r['base'].get('retard') else ' (identique à v10/)'),
         f'couche A : {r["ca"]}' + ('   (BOUCHON de C)' if 'bouchons' in r['ca'] else ''),
         f'écran B  : {r["cb"]}' + ('   (BOUCHON de C)' if 'bouchons' in r['cb'] else ''),
         'À coller dans Studio (le reste est identique à v10) :',
         '  App.Formulas (en-US : App.Formulas.en.pfx ; barre de formule FR : App.Formulas.fr.pfx)' if r['en'] != r['base']['en'] else '  App.Formulas : inchangé',
         *[f'  {n} (nouvel écran)' for n in r['nouveaux']],
         *[f'  {n} (changé depuis v10) : ' + (f'{len(detail[n][0])} propriété(s) ; contrôles ajoutés {detail[n][1]}, retirés {detail[n][2]} : recoller l\'écran'
                                              if detail[n][1] or detail[n][2] or len(detail[n][0]) > 8 else
                                              'retouche à la main possible (' + ', '.join(f'{c}.{k}' for c, k in detail[n][0]) + ') ou recoller l\'écran')
           for n in r['changes']],
         'Corrections de C (comprises dans les écrans ci-dessus) :',
         *[f'  {c}' for c in r.get('corrections', [])],
         'Contrôle : python3 -B rounds/T23/C/essai_t23.py (verif_studio_v2 : 0 écart, aucun hérité de v10).']
    open(f'{out}/MANIFESTE.txt', 'w', encoding='utf-8').write('\n'.join(m) + '\n')
    return out


def main(argv):
    args, chemin_a, chemin_b, bouchons = [], None, None, False
    it = iter(argv)
    for a in it:
        if a == '--bouchons':
            bouchons = True
        elif a == '--a':
            chemin_a = next(it)
        elif a == '--b':
            chemin_b = next(it)
        else:
            args.append(a)
    out = args[0] if args else SORTIE
    base = base_v10()
    if not base['ecarts']:
        print('base : chaîne tools/miha_t21.py, identique à v10/')
    elif base['retard']:
        print('base : chaîne tools/miha_t21.py ; v10/ sur disque est en retard sur la chaîne (régénération attendue) :',
              len(base['ecarts']), 'écart(s) ; la chaîne fait foi')
    else:
        print('base : ÉCARTS entre la chaîne et v10/ plus récent (v10/ modifié hors chaîne ?) :', '; '.join(base['ecarts']))
        return 1
    r = construit(chemin_a, chemin_b, bouchons, base)
    print('couche A :', os.path.relpath(r['ca'], NORAH), '(BOUCHON)' if 'bouchons' in r['ca'] else '')
    print('écran B  :', os.path.relpath(r['cb'], NORAH), '(BOUCHON)' if 'bouchons' in r['cb'] else '')
    from fxcheck import check
    from miha_t15 import A as AN
    for nom in r['nouveaux'] + r['changes']:
        y = r['ecr'][nom]
        ko = [x[:80] for x in AN._formules(y) if check(x) != 'ok']
        print(f'  {nom} :', 'nouveau' if nom in r['nouveaux'] else 'changé depuis v10', y.count('Control:'), 'contrôles,', len(y), 'car.', ko[:2])
    print('  App.Formulas :', len(r['base']['en']), '->', len(r['en']), 'car.', 'fxcheck', check(r['en']))
    d = ecrit(r, out)
    print('écrit dans', d)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
