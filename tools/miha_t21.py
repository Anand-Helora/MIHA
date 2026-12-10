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


# Studio (contrôles classiques) : une étiquette posée au-dessus d'un rectangle cliquable prend le clic. Dans ces modèles de
# galerie, la surface cliquable de la ligne doit être le DERNIER enfant (au premier plan), comme dans les écrans de v9.
# (Constaté en lecture le 10/12 à 03 h 25 : un clic sur « Jolimont » ne faisait rien.)
AU_PREMIER_PLAN = {'Scr_Projets': [('prj_galTab', 'prj_btnTab')]}


def premier_plan(y, galerie, bouton):
    L = y.split('\n')
    g = next(i for i, l in enumerate(L) if l.strip() == f'- {galerie}:')
    ind_g = len(L[g]) - len(L[g].lstrip())
    fin_g = next((i for i in range(g + 1, len(L)) if L[i].strip() and len(L[i]) - len(L[i].lstrip()) <= ind_g), len(L))
    b = next(i for i in range(g, fin_g) if L[i].strip() == f'- {bouton}:')
    ind_b = len(L[b]) - len(L[b].lstrip())
    fin_b = next((i for i in range(b + 1, fin_g) if L[i].strip() and len(L[i]) - len(L[i].lstrip()) <= ind_b), fin_g)
    # dernier enfant frère : on insère le bloc du bouton à la fin des enfants de la galerie (même indentation)
    dernier = max(i for i in range(b, fin_g) if len(L[i]) - len(L[i].lstrip()) == ind_b and L[i].lstrip().startswith('- '))
    fin_dernier = next((i for i in range(dernier + 1, fin_g) if L[i].strip() and len(L[i]) - len(L[i].lstrip()) <= ind_b), fin_g)
    if dernier == b:
        return y
    bloc_b = L[b:fin_b]
    reste = L[:b] + L[fin_b:fin_dernier] + bloc_b + L[fin_dernier:]
    return '\n'.join(reste)


def ecrans():
    out = {}
    for nom, y in M20.ecrans():
        out[nom] = bloc(T21B.ecran(nom, T21A.ecran(nom, y)))
    for nom, y in T21A.nouveaux() + T21B.nouveaux():
        out[nom] = bloc(y)
    for nom, paires in AU_PREMIER_PLAN.items():
        for g, b in paires:
            out[nom] = premier_plan(out[nom], g, b)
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
