"""T21 : v9 (T20) + module Projets lot 2 : couche de calcul, Pilotage (Scr_Projets), mise à jour (Scr_ProjMaj),
Planning, Atlas, File de travail (rounds/T21/F/t21_a.py puis rounds/T21/F/t21_b.py, copies figées des tables A et B
après le tour 3). Écrit v10/ ; v9 reste pour revenir en arrière."""
import os, sys, yaml
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t20 as M20
from miha_t15 import T, A as AN, check, bloc, _charge

T21A = _charge('t21a_fige', '/home/claude/norah/rounds/T21/F/t21_a.py')
T21B = _charge('t21b_fige', '/home/claude/norah/rounds/T21/F/t21_b.py')
OUT = '/home/claude/norah/v10'


def ecrans():
    out = {}
    for nom, y in M20.ecrans():
        out[nom] = bloc(T21B.ecran(nom, T21A.ecran(nom, y)))
    for nom, y in T21A.nouveaux() + T21B.nouveaux():
        out[nom] = bloc(y)
    return list(out.items())


def formules():
    return T21B.formules(T21A.formules(M20.formules()))


if __name__ == '__main__':
    os.makedirs(f'{OUT}/screens', exist_ok=True)
    en = formules()
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    for nom, y2 in ecrans():
        yaml.safe_load(y2)
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
        ko = [x[:80] for x in AN._formules(y2) if check(x) != 'ok']
        p = f'/home/claude/norah/v9/screens/{nom}.yaml'
        etat = 'nouveau' if not os.path.exists(p) else ('changé depuis v9' if open(p).read() != y2 else 'identique à v9')
        print(nom, etat, y2.count('Control:'), len(y2), ko[:2])
    v9 = open('/home/claude/norah/v9/App.Formulas.en.pfx').read()
    print('App.Formulas', 'changé' if v9 != en else 'identique', len(en))
