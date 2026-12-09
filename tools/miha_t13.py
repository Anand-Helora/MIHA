"""T13 : assemblage des écrans T12 et des propositions des designers A (fiche, influences, relecture) et B (coupe par case, éléments).
Écrit v5/ : App.Formulas (en, fr) et un YAML par écran."""
import os, sys, re
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
sys.path.insert(0, '/home/claude/norah/rounds/T13/B')
import miha
import miha_t12 as T
import a_t13 as A
import t13b as B
sys.path.insert(0, '/home/claude/norah/rounds/T13/C')
import bordereau as BO
import chargement as CH
import fiche_infl as FI
from fxcheck import check

OUT = '/home/claude/norah/v5'
os.makedirs(f'{OUT}/screens', exist_ok=True)

# jetons et voiles de B dans les deux palettes
for k, (so, cl) in B.JETONS.items():
    miha.EXTRA_SOMBRE[k], miha.EXTRA_CLAIR[k] = so, cl
for k, (so, cl) in B.VOILES.items():
    miha.VOILES['sombre'][k], miha.VOILES['clair'][k] = so, cl


def formulas():
    en = T.formulas()
    assert en.count(T.GEO) == 1
    en = en.replace(T.GEO, B.GEO)
    out = [en, '//=========== T13 A : fiche du local, influences ==========='] + A.FORMULES_T13 + B.FORMULES + CH.FORMULES
    return '\n'.join(out)


def ecrans():
    CH.installe()
    co = B.scr_coupe_b()[0]
    el = B.scr_elements()
    el['Children'] += BO.bouton_listing()
    return [('Scr_Garde', T.scr_garde()), ('Scr_Pole', T.scr_pole()), ('Scr_Site', T.scr_site()),
            ('Scr_Coupe', miha.emit_screen('Scr_Coupe', co)), ('Scr_Etage', T.scr_etage()),
            ('Scr_Local', A.scr_local()), ('Scr_Influences', A.scr_influences()), ('Scr_Relire', A.scr_relire()),
            ('Scr_Elements', miha.emit_screen('Scr_Elements', el)), ('Scr_Utilisation', T.scr_utilisation()), ('Scr_Bordereau', BO.scr_bordereau()), ('Scr_FicheInfl', FI.scr_fiche())]


if __name__ == '__main__':
    en = formulas()
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en) if b.strip() and not b.startswith('//')]
    mauvais = [b[:60] for b in blocs if check(b.rstrip().rstrip(';')) != 'ok']
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    tailles = {}
    for nom, y in ecrans():
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y)
        noms = re.findall(r'^\s+- ([A-Za-z0-9_]+):\s*$', y, re.M)
        doubles = sorted({n for n in noms if noms.count(n) > 1})
        fx = A._formules(y)
        ko = [x[:80] for x in fx if check(x) != 'ok']
        tailles[nom] = (y.count('Control:'), len(y), doubles[:3], ko[:2])
    for k, v in tailles.items():
        print(k, v)
    print('encadrées :', CH.COMPTE)
    print('formules :', len(blocs), 'blocs, déséquilibrés :', mauvais or 'aucun', '| fr', os.path.getsize(f'{OUT}/App.Formulas.fr.pfx'))
