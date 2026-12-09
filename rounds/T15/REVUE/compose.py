"""T15, revue ECC : compose optim (T14) -> t15_c (C) -> t15 (F) sur chaque écran et sur App.Formulas, sans écrire v6/.
Vérifie : aucun assert ne casse, YAML valide, pas de ligne simple « prop: =... : ... », fxcheck, noms de contrôles uniques,
et que la composition C puis F == F puis C (aucun recouvrement). Écrit les sorties dans rounds/T15/REVUE/out/.
Usage : python3 rounds/T15/REVUE/compose.py"""
import io, os, re, sys, contextlib
sys.dont_write_bytecode = True
for p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T14/F', '/home/claude/norah/rounds/T15/C',
          '/home/claude/norah/rounds/T15/F'):
    sys.path.insert(0, p)
import yaml
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
    import miha_t12 as T12
import optim as O
import t15_c as C
import t15 as F
from fxcheck import check
import a_t13 as A

OUT = '/home/claude/norah/rounds/T15/REVUE/out'
os.makedirs(f'{OUT}/screens', exist_ok=True)
ERR = {'colInfl': 'gInflCle', 'colElem': 'gElemCle', 'colJournal': 'gJourCle', 'colHelDet': 'gHelCle'}


def types_iferror(y):
    for col, cle in ERR.items():
        y = y.replace(f', Clear({col}))', f', Clear({col}); Set({cle}, ""))')
    return y


def bloc(y):
    out = []
    for l in y.split('\n'):
        m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', l)
        if m and (': ' in m.group(3) or ' #' in m.group(3)):
            out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
        else:
            out.append(l)
    return '\n'.join(out)


ok = True
en = F.formules(C.formules(O.formules(M.formulas())))
en2 = C.formules(F.formules(O.formules(M.formulas())))
assert en == en2, 'App.Formulas : ordre C/F non commutatif'
ko = [x for x in [en] if check(x) != 'ok']
print('App.Formulas', 'fxcheck', 'ok' if not ko else check(en))
open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
for nom, y in M.ecrans():
    y0 = O.ecran(nom, y)
    try:
        ycf = F.ecran(nom, C.ecran(nom, y0))
    except AssertionError as e:
        print(nom, 'ASSERT C->F', e); ok = False; continue
    try:
        yfc = C.ecran(nom, F.ecran(nom, y0))
        commute = (yfc == ycf)
    except AssertionError as e:
        commute = f'assert F->C : {e}'
    y2 = bloc(types_iferror(ycf))
    yaml.safe_load(y2)
    simples = [l.strip()[:90] for l in y2.split('\n') if re.match(r'^\s+[A-Za-z]+: =.*: ', l)]
    noms = re.findall(r'^\s+- ([A-Za-z_0-9]+):\s*$', y2, re.M)
    dbl = sorted({n for n in noms if noms.count(n) > 1})
    fx = [x[:80] for x in A._formules(y2) if check(x) != 'ok']
    if simples or dbl or fx or commute is not True:
        ok = False
    open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
    print(nom, 'modifié' if ycf != y0 else 'identique', 'commute' if commute is True else commute,
          'simples', len(simples), 'doublons', dbl, 'fx', fx[:2])
print('Résultat :', 'OK' if ok else 'KO')
