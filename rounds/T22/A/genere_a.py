"""T22, table A : régénère l'appli comme tools/miha_t21.py (v9 + A + B, prj_btnTab au premier plan), mais depuis les fichiers de
travail rounds/T21/A/t21_a.py et rounds/T21/B/t21_b.py, dans rounds/T22/A/sortie/ (jamais v10/) ; puis vérifie les règles de Studio
(tools/verif_studio.py) sur les écrans Projets et App.Formulas, et liste ce qui a changé depuis v10/ (formules nommées, contrôles,
propriétés). Usage : python3 -B rounds/T22/A/genere_a.py [--detail]"""
import os, re, subprocess, sys, yaml
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t20 as M20
from miha_t15 import T, bloc, _charge
import miha_t21 as M21

ROOT = '/home/claude/norah'
OUT = f'{ROOT}/rounds/T22/A/sortie'
A = _charge('t21a_t22', f'{ROOT}/rounds/T21/A/t21_a.py')
B = _charge('t21b_t22', f'{ROOT}/rounds/T21/B/t21_b.py')


def construit():
    os.makedirs(f'{OUT}/screens', exist_ok=True)
    en = B.formules(A.formules(M20.formules()))
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(T.to_fr(en))
    out = {}
    for nom, y in M20.ecrans():
        out[nom] = bloc(B.ecran(nom, A.ecran(nom, y)))
    for nom, y in A.nouveaux() + B.nouveaux():
        out[nom] = bloc(y)
    for nom, paires in M21.AU_PREMIER_PLAN.items():
        for g, b in paires:
            out[nom] = M21.premier_plan(out[nom], g, b)
    for nom, y in out.items():
        yaml.safe_load(y)
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(y)
    return en, out


def formules_nommees(txt):
    """App.Formulas : nom -> définition (une définition se termine par « ; » en fin de ligne)."""
    d, cur, nom = {}, [], None
    for l in txt.split('\n'):
        m = re.match(r'^([A-Za-z_][A-Za-z0-9_]*)\s*(\(|:=|=)', l)
        if m and nom is None:
            nom = m.group(1)
        if nom:
            cur.append(l)
            if l.rstrip().endswith(';'):
                d[nom] = '\n'.join(cur); cur, nom = [], None
    return d


def controles(y):
    d = yaml.safe_load(y)
    res = {}
    for ecran, e in d['Screens'].items():
        res[(ecran, '(écran)')] = {k: v for k, v in (e.get('Properties') or {}).items()}

        def tous(enf):
            for c in enf or []:
                for n, v in c.items():
                    res[(ecran, n)] = dict(v.get('Properties') or {}, __type=v.get('Control'))
                    tous(v.get('Children'))
        tous(e.get('Children'))
    return res


if __name__ == '__main__':
    en, ecr = construit()
    projets = sorted(f'{OUT}/screens/{n}.yaml' for n in ecr if n.startswith('Scr_Proj'))
    r = subprocess.run(['python3', '-B', f'{ROOT}/tools/verif_studio.py', *projets, f'{OUT}/App.Formulas.en.pfx'], capture_output=True, text=True)
    print('verif_studio :', (r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else r.returncode)
    if r.returncode:
        print(r.stdout, r.stderr)
    f10, f22 = formules_nommees(open(f'{ROOT}/v10/App.Formulas.en.pfx').read()), formules_nommees(en)
    nouv = sorted(set(f22) - set(f10)); chg = sorted(n for n in set(f22) & set(f10) if f22[n] != f10[n]); sup = sorted(set(f10) - set(f22))
    print(f'App.Formulas : {len(nouv)} nouvelles {nouv} ; {len(chg)} modifiées {chg} ; {len(sup)} retirées {sup}')
    for nom in sorted(ecr):
        p10 = f'{ROOT}/v10/screens/{nom}.yaml'
        if not os.path.exists(p10):
            print(nom, ': nouvel écran'); continue
        c10, c22 = controles(open(p10).read()), controles(ecr[nom])
        n_ = sorted(k[1] for k in set(c22) - set(c10)); s_ = sorted(k[1] for k in set(c10) - set(c22))
        m_ = sorted((k[1], sorted(p for p in set(c22[k]) | set(c10[k]) if c22[k].get(p) != c10[k].get(p))) for k in set(c22) & set(c10) if c22[k] != c10[k])
        if n_ or s_ or m_:
            print(f'{nom} : {len(n_)} contrôles nouveaux {n_} ; {len(s_)} retirés {s_} ; {len(m_)} modifiés')
            if '--detail' in sys.argv or True:
                for n, props in m_:
                    print(f'   {n} : {", ".join(props)}')
