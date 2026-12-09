"""T15 : v6 (T14) + niveaux intermédiaires (rounds/T15/C/t15_c.py) + historique de l'étage (rounds/T15/F/t15.py). Écrit v7/ ; v6 reste pour revenir en arrière.
Ordre : miha_t13 -> optim T14 -> types IfError (miha_t14) -> t15_c -> t15 -> bloc |- (miha_t14)."""
import os, sys, re, yaml
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t13 as M
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
import optim as O
import importlib.util
def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
C = _charge('t15_c', '/home/claude/norah/rounds/T15/C/t15_c.py')
F = _charge('t15', '/home/claude/norah/rounds/T15/F/t15.py')
import miha_t12 as T
import a_t13 as A
from fxcheck import check

OUT = '/home/claude/norah/v7'
os.makedirs(f'{OUT}/screens', exist_ok=True)
ERR = {'colInfl': 'gInflCle', 'colElem': 'gElemCle', 'colJournal': 'gJourCle', 'colHelDet': 'gHelCle'}

def types_iferror(nom, y):
    for col, cle in ERR.items():
        a, b = f', Clear({col}))', f', Clear({col}); Set({cle}, ""))'
        assert nom != 'Scr_Local' or y.count(a) == 3, (nom, col)
        y = y.replace(a, b)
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

if __name__ == '__main__':
    en = F.formules(C.formules(O.formules(M.formulas())))
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    for nom, y in M.ecrans():
        y2 = bloc(F.ecran(nom, C.ecran(nom, types_iferror(nom, O.ecran(nom, y)))))
        yaml.safe_load(y2)
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
        ko = [x[:80] for x in A._formules(y2) if check(x) != 'ok']
        v6 = open(f'/home/claude/norah/v6/screens/{nom}.yaml').read()
        print(nom, 'changé depuis v6' if v6 != y2 else 'identique à v6', y2.count('Control:'), len(y2), ko[:2])
