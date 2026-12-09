"""T20 : v8 (T16) + module Projets lot 1 : garde à 6 nœuds, menus (Projets ordre 6), Scr_Projets, Scr_ProjParam
(rounds/T20/F/t20.py, base table B, corrections de l'arbitrage). Les outils (tools/miha.py, tools/miha_t12.py) ont reçu
rounds/T20/B/patch_tools.py. Écrit v9/ ; v8 reste pour revenir en arrière."""
import os, sys, yaml
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t16 as M16
from miha_t15 import M, O, C, F, T, A, check, types_iferror, bloc, _charge
T20 = _charge('t20', '/home/claude/norah/rounds/T20/F/t20.py')

OUT = '/home/claude/norah/v9'
os.makedirs(f'{OUT}/screens', exist_ok=True)


def ecrans():
    out = [(nom, bloc(T20.ecran(nom, M16.resume_unique(nom, M16.T16.ecran(nom, F.ecran(nom, C.ecran(nom, types_iferror(nom, O.ecran(nom, y))))))))) for nom, y in M.ecrans()]
    out += [(nom, bloc(y)) for nom, y in M16.T16.nouveaux() + T20.nouveaux()]
    return out


def formules():
    return T20.formules(M16.T16.formules(F.formules(C.formules(O.formules(M.formulas())))))


if __name__ == '__main__':
    en = formules()
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    for nom, y2 in ecrans():
        yaml.safe_load(y2)
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
        ko = [x[:80] for x in A._formules(y2) if check(x) != 'ok']
        p = f'/home/claude/norah/v8/screens/{nom}.yaml'
        etat = 'nouveau' if not os.path.exists(p) else ('changé depuis v8' if open(p).read() != y2 else 'identique à v8')
        print(nom, etat, y2.count('Control:'), len(y2), ko[:2])
    v8 = open('/home/claude/norah/v8/App.Formulas.en.pfx').read()
    print('App.Formulas', 'changé' if v8 != en else 'identique', len(en))
