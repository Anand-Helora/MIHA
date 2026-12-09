"""T14 : écrans T13 + optimisation fusionnée (rounds/T14/F/optim.py). Écrit v6/ ; v5/ (T13) reste intact pour revenir en arrière."""
import os, sys, re
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t13 as M
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
import optim as O
import miha_t12 as T
import a_t13 as A
import chargement as CH
from fxcheck import check

OUT = '/home/claude/norah/v6'
os.makedirs(f'{OUT}/screens', exist_ok=True)

if __name__ == '__main__':
    en = O.formules(M.formulas())
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    import yaml
    def bloc(y):
        """Une formule sur une ligne qui contient ': ' ou ' #' n'est pas un scalaire YAML valide : on la passe en bloc |-."""
        out = []
        for l in y.split('\n'):
            m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', l)
            if m and (': ' in m.group(3) or ' #' in m.group(3)):
                out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
            else:
                out.append(l)
        return '\n'.join(out)
    # IfError : la branche normale finit par un Set (booléen) depuis T14 ; la branche d'erreur doit rendre le même type.
    # Clear() rend une table -> erreur « Type d'argument non valide (Table). Valeur Boolean attendue » (Studio, 9/12).
    ERR = {'colInfl': 'gInflCle', 'colElem': 'gElemCle', 'colJournal': 'gJourCle', 'colHelDet': 'gHelCle'}
    def types_iferror(nom, y):
        for col, cle in ERR.items():
            a, b = f', Clear({col}))', f', Clear({col}); Set({cle}, ""))'
            n = y.count(a)
            assert nom != 'Scr_Local' or n == 3, (nom, col, n)
            y = y.replace(a, b)
        return y
    for nom, y in M.ecrans():
        y2 = bloc(types_iferror(nom, O.ecran(nom, y)))
        yaml.safe_load(y2)
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
        ko = [x[:80] for x in A._formules(y2) if check(x) != 'ok']
        print(nom, 'modifié' if y2 != y else 'identique', y2.count('Control:'), len(y2), ko[:2])
    print('encadrées :', CH.COMPTE)
