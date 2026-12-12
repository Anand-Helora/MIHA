"""Lance le générateur de la table B dans une COPIE du dépôt (/tmp/inc_b/depot), puis rapporte les YAML dans B/sortie.
Raison : les générateurs de l'appli importent leurs briques par /home/claude/norah (absent ici) et tools/miha.py crée des dossiers
à l'import ; la copie de rounds/T25/CODE/t25_assemble.py (copie_depot) réécrit ces chemins vers la copie. Rien n'est écrit hors de
/tmp et de rounds/INC/CODE/B/sortie.
Usage : python3 -B rounds/INC/CODE/B/lance_b.py [--sans-copie]   (--sans-copie : réutilise la copie existante, B/ recopié)"""
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REEL = Path('/home/claude/miha')
ICI = Path(__file__).resolve().parent
COPIE = Path('/tmp/inc_b/depot')


def assembleur():
    s = importlib.util.spec_from_file_location('t25_assemble', REEL / 'rounds/T25/CODE/t25_assemble.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def main():
    if '--sans-copie' not in sys.argv or not COPIE.exists():
        n = assembleur().copie_depot(REEL, COPIE)
        print(f'copie du dépôt dans {COPIE} ; chemins réécrits dans {n} fichiers')
    else:
        dst = COPIE / 'rounds/INC/CODE/B'
        for f in ICI.glob('*.py'):
            shutil.copy2(f, dst / f.name)
    r = subprocess.run([sys.executable, '-B', 'rounds/INC/CODE/B/inc_b.py'], cwd=COPIE, capture_output=True, text=True)
    print(r.stdout, r.stderr[-3000:], sep='')
    if r.returncode:
        return r.returncode
    out = ICI / 'sortie'
    out.mkdir(exist_ok=True)
    for f in sorted((COPIE / 'rounds/INC/CODE/B/sortie').glob('*.yaml')):
        shutil.copy2(f, out / f.name)
        print('->', out / f.name)
    return 0


if __name__ == '__main__':
    sys.exit(main())
