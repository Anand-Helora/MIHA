"""T16 : v7 (T15) + palette et page Historique du local, fiche A4, colonne Projet du journal (rounds/T16/F/t16.py),
logo de la garde décalé de 5 px (tools/miha_t12.py). Écrit v8/ ; v7 reste pour revenir en arrière."""
import os, sys, yaml
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t15 as M15
from miha_t15 import M, O, C, F, T, A, check, types_iferror, bloc, _charge
T16 = _charge('t16', '/home/claude/norah/rounds/T16/F/t16.py')

OUT = '/home/claude/norah/v8'
import json
FIX = json.load(open('/home/claude/norah/rounds/T16/F/fix_resume.json'))

def resume_unique(nom, y):
    """T16 après test : résumé de la palette calculé une fois en fin de lecture (gHistResume), message effacé en quittant la fiche par une palette."""
    if nom != 'Scr_Local':
        return y
    for a, b, n in [(FIX['fast_a'], FIX['fast_b'], 1), (FIX['anc'], FIX['ins'], 3), (FIX['acc'], FIX['newacc'], 1), (FIX['txt'], FIX['newtxt'], 1),
                    ('=Set(gHistF, {Rub: "", Src: "", An: ""}); Navigate(Scr_Historique', '=Set(gMsg, ""); Set(gHistF, {Rub: "", Src: "", An: ""}); Navigate(Scr_Historique', 1),
                    ('OnSelect: =Navigate(Scr_Influences, ScreenTransition.None)', 'OnSelect: =Set(gMsg, ""); Navigate(Scr_Influences, ScreenTransition.None)', 1),
                    ('OnSelect: =Navigate(Scr_Elements, ScreenTransition.None)', 'OnSelect: =Set(gMsg, ""); Navigate(Scr_Elements, ScreenTransition.None)', 1)]:
        assert y.count(a) == n, (a[:60], y.count(a))
        y = y.replace(a, b)
    return y
os.makedirs(f'{OUT}/screens', exist_ok=True)

if __name__ == '__main__':
    en = T16.formules(F.formules(C.formules(O.formules(M.formulas()))))
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    ecrans = [(nom, bloc(resume_unique(nom, T16.ecran(nom, F.ecran(nom, C.ecran(nom, types_iferror(nom, O.ecran(nom, y)))))))) for nom, y in M.ecrans()]
    ecrans += [(nom, bloc(y)) for nom, y in T16.nouveaux()]
    for nom, y2 in ecrans:
        yaml.safe_load(y2)
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
        ko = [x[:80] for x in A._formules(y2) if check(x) != 'ok']
        p = f'/home/claude/norah/v7/screens/{nom}.yaml'
        etat = 'nouveau' if not os.path.exists(p) else ('changé depuis v7' if open(p).read() != y2 else 'identique à v7')
        print(nom, etat, y2.count('Control:'), len(y2), ko[:2])
    v7 = open('/home/claude/norah/v7/App.Formulas.en.pfx').read()
    print('App.Formulas', 'changé' if v7 != en else 'identique', len(en))
