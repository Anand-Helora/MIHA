"""Intégration d'essai des tours de T21 (A puis B) au-dessus de v9 : écrit dans le dossier donné (sans toucher v9)."""
import os, sys, yaml
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t20 as M20
from miha_t15 import T, A as AN, check, bloc, _charge

def construit(chemin_a, chemin_b, out):
    TA = _charge('t21_a', chemin_a)
    TB = _charge('t21_b', chemin_b)
    en = TB.formules(TA.formules(M20.formules()))
    os.makedirs(f'{out}/screens', exist_ok=True)
    open(f'{out}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{out}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    ecr = {}
    for nom, y in M20.ecrans():
        ecr[nom] = bloc(TB.ecran(nom, TA.ecran(nom, y)))
    for nom, y in TA.nouveaux() + TB.nouveaux():
        ecr[nom] = bloc(y)
    for nom, y in ecr.items():
        yaml.safe_load(y)
        p9 = f'/home/claude/norah/v9/screens/{nom}.yaml'
        etat = 'nouveau' if not os.path.exists(p9) else ('changé' if open(p9).read() != y else 'identique')
        open(f'{out}/screens/{nom}.yaml', 'w').write(y)
        ko = [x[:80] for x in AN._formules(y) if check(x) != 'ok']
        print(nom, etat, y.count('Control:'), len(y), ko[:2])
    print('App.Formulas', len(en))

if __name__ == '__main__':
    construit(sys.argv[1], sys.argv[2], sys.argv[3])
