"""T23, équipe C : intégration du tableau de bord « Locaux » au-dessus de v10, sur le modèle de tools/miha_t21.py.

    v10 (régénéré en mémoire par tools/miha_t21.py, contrôlé identique aux fichiers de v10/)
      + couche de A   : rounds/T23/A/t23_a.py   formules(en) -> en ; facultatifs : ecran(nom, yaml), nouveaux()
      + écran de B    : rounds/T23/B/t23_b.py   nouveaux() -> [(nom, yaml)] ; ecran(nom, yaml) -> yaml ;
                                                facultatifs : formules(en) (après A), AU_PREMIER_PLAN {écran: [(galerie, bouton)]}
      + bloc |- (miha_t15.bloc), comme miha_t21.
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
    return dict(M21=M21, T=T, bloc=bloc, en=en, ecr=ecr, ecarts=ecarts)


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
    en = A.formules(base['en'])
    if hasattr(B, 'formules'):
        en = B.formules(en)
    ecr = {}
    for nom, y in base['ecr'].items():
        if hasattr(A, 'ecran'):
            y = A.ecran(nom, y)
        ecr[nom] = bloc(B.ecran(nom, y))
    nouv = (A.nouveaux() if hasattr(A, 'nouveaux') else []) + B.nouveaux()
    for nom, y in nouv:
        ecr[nom] = bloc(y)
    for nom, paires in getattr(B, 'AU_PREMIER_PLAN', {}).items():
        for g, b in paires:
            ecr[nom] = M21.premier_plan(ecr[nom], g, b)
    changes = sorted(n for n in ecr if n in base['ecr'] and ecr[n] != base['ecr'][n])
    return dict(en=en, fr=T.to_fr(en), ecr=ecr, base=base, A=A, B=B, ca=ca, cb=cb, nouveaux=[n for n, _ in nouv], changes=changes)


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
    m = ['T23 : v10 + couche A + écran B (rounds/T23/C/t23_c.py)',
         f'couche A : {r["ca"]}' + ('   (BOUCHON de C)' if 'bouchons' in r['ca'] else ''),
         f'écran B  : {r["cb"]}' + ('   (BOUCHON de C)' if 'bouchons' in r['cb'] else ''),
         'À coller dans Studio (le reste est identique à v10) :',
         '  App.Formulas (en-US : App.Formulas.en.pfx ; barre de formule FR : App.Formulas.fr.pfx)' if r['en'] != r['base']['en'] else '  App.Formulas : inchangé',
         *[f'  {n} (nouvel écran)' for n in r['nouveaux']],
         *[f'  {n} (changé depuis v10)' for n in r['changes']]]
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
    print('v10 régénéré en mémoire :', 'identique à v10/' if not base['ecarts'] else 'ÉCARTS ' + '; '.join(base['ecarts']))
    if base['ecarts']:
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
