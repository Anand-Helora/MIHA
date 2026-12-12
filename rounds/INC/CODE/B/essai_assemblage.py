"""Essai de PATCH.md §1 et §3 dans la chaîne réelle, sur une COPIE (/tmp) : rounds/T25/CODE/t25_assemble.py, dont la fonction
assemble() est enveloppée pour faire ce que PATCH.md demande d'y écrire (écrans de B, rail vers Scr_IncAccueil), plus le bouchon
du contrat de la table A (essai_b.BOUCHON_EN, BOUCHON_COUPE) pour que la barrière trouve TInc, IncCharger, colIncExt, Scr_IncCoupe.
Usage : python3 -B rounds/INC/CODE/B/essai_assemblage.py [--sans-essais]   (copie dans /tmp/inc_b/assemble)"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REEL = Path('/home/claude/miha')
ICI = Path(__file__).resolve().parent


def charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


A = charge('t25_assemble', REEL / 'rounds/T25/CODE/t25_assemble.py')
EB = charge('essai_b', ICI / 'essai_b.py')
_orig = A.assemble


def assemble(racine):
    app = _orig(racine)
    # PATCH §1 : écrans de la table B (dans t25_assemble, ce bloc se place avant « pole = … », donc avant la passe finale, comme ici)
    mb = charge('inc_b', racine / 'rounds/INC/CODE/B/inc_b.py')
    for nom, f in mb.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mb.E.bloc(f()), encoding='utf-8')
    # PATCH §3 : rail des autres écrans vers l'accueil du module
    total = 0
    for p in sorted((app / 'screens').glob('*.yaml')):
        if p.stem not in mb.ECRANS:
            y, n = mb.rail_vers_accueil(p.read_text(encoding='utf-8'))
            p.write_text(y, encoding='utf-8')
            total += n
    print(f'   PATCH §3 : {total} rails modifiés')
    # bouchon du contrat de la table A (essai seulement, jamais collé)
    (app / 'screens' / 'Scr_IncCoupe.yaml').write_text(EB.BOUCHON_COUPE, encoding='utf-8')
    sys.path.insert(0, str(racine / 'tools'))
    from fx_fr import to_fr
    for nom, b in (('App.Formulas.en.pfx', EB.BOUCHON_EN), ('App.Formulas.fr.pfx', to_fr(EB.BOUCHON_EN))):
        p = app / nom
        p.write_text(p.read_text(encoding='utf-8').rstrip('\n') + '\n' + b + '\n', encoding='utf-8')
    return app


A.assemble = assemble
if __name__ == '__main__':
    sys.exit(A.main(['--copie', '/tmp/inc_b/assemble'] + (['--sans-essais'] if '--sans-essais' in sys.argv else [])))
