#!/usr/bin/env python3
"""T25, rôle CODE : produit et contrôle l'appli à coller, d'une seule commande.

Étapes (dans une COPIE du dépôt par défaut ; le dépôt réel n'est touché qu'avec --depot) :
  1. copie du dépôt (sans images) dans --copie, chemins absolus des générateurs réécrits vers la copie ;
  2. correctifs facultatifs : --correctifs fichier.py (fonction applique(racine) -> liste de lignes de compte rendu),
     appliqués aux GÉNÉRATEURS de la copie (jamais au YAML produit) ;
  3. régénération de la chaîne : tools/miha_t20.py (v9, base des essais T21), tools/miha_t21.py (v10),
     rounds/T23/C/t23_c.py (T23/C/sortie), tools/t23_phase1.py (T23/F1) ;
  4. assemblage de l'appli : v10/screens (20 écrans) puis T23/F1/screens par-dessus (Scr_Pole, Scr_Coupe, Scr_LocauxTB),
     App.Formulas de F1 -> <racine>/rounds/T25/app_genere/ (21 écrans + 2 App.Formulas) ;
  5. comparaison octet par octet avec --reference (par défaut l'appli collée rounds/T25/app/ du dépôt réel) ;
  6. barrière : rounds/T25/CODE/controle_complet.py --app app_genere (sortie 0 exigée : aucune règle bloquante) ;
  7. les 6 essais existants (CONSIGNE T25), lancés dans la racine, chacun doit finir sans erreur.
Code de sortie : 0 si la chaîne tourne, la barrière passe et les 6 essais passent ; 1 sinon ; 2 si refus.

Usage :
  python3 -B rounds/T25/CODE/t25_assemble.py                                # copie /tmp/t25_assemble, sans correctif
  python3 -B rounds/T25/CODE/t25_assemble.py --correctifs rounds/T25/CODE/correctifs_A.py --copie /tmp/t25_corr
  python3 -B rounds/T25/CODE/t25_assemble.py --depot    # coordinateur seulement : régénère DANS le dépôt réel
"""
from __future__ import annotations

import argparse
import filecmp
import importlib.util
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
REEL = Path('/home/claude/miha')
LIEN = '/home/claude/norah'
ICI = Path(__file__).resolve().parent
CONTROLEUR = ICI / 'controle_complet.py'
SOURCES = REEL / 'rounds/T25/data/colonnes_sources.txt'
CHAINE = ['tools/miha_t20.py', 'tools/miha_t21.py', 'rounds/T23/C/t23_c.py', 'tools/t23_phase1.py']
ESSAIS = [['tools/verif_studio.py', 'v10'],
          ['rounds/T21/A/essai_a.py'],
          ['rounds/T21/B/essai_b.py', '--avec-a'],
          ['rounds/T23/A/essai_t23a.py'],
          ['rounds/T23/B/controle_t23b.py'],
          ['rounds/T23/C/essai_t23.py', '--autotest']]
EXCLUS = ('.png', '.jpg', '.gif', '.pdf')


def copie_depot(source: Path, cible: Path) -> int:
    """Copie le dépôt sans images ni tmp/ ; réécrit les chemins absolus des .py et .sh. Rend le nombre de fichiers réécrits."""
    if cible.exists():
        shutil.rmtree(cible)
    cible.mkdir(parents=True)
    tmp = cible.parent / (cible.name + '.tar')

    def filtre(ti: tarfile.TarInfo) -> tarfile.TarInfo | None:
        nom = '/' + ti.name.lstrip('./') + '/'
        if ti.name.endswith(EXCLUS) or nom.startswith(('/tmp/', '/.git/')) or '/__pycache__/' in nom:
            return None
        return ti
    with tarfile.open(tmp, 'w') as t:
        t.add(str(source), arcname='.', filter=filtre)
    with tarfile.open(tmp) as t:
        t.extractall(cible, filter='data')
    tmp.unlink()
    n = 0
    for p in list(cible.rglob('*.py')) + list(cible.rglob('*.sh')):
        texte = p.read_text(encoding='utf-8', errors='surrogateescape')
        if LIEN in texte or str(REEL) in texte:
            p.write_text(texte.replace(LIEN, str(cible)).replace(str(REEL), str(cible)), encoding='utf-8', errors='surrogateescape')
            n += 1
    return n


def lance(cmd: list[str], racine: Path, journal: Path, delai: int = 900) -> tuple[int, str]:
    t0 = time.time()
    r = subprocess.run([sys.executable, '-B', *cmd], cwd=racine, capture_output=True, text=True, timeout=delai)
    journal.write_text(r.stdout + '\n--- stderr ---\n' + r.stderr, encoding='utf-8')
    fin = [l for l in (r.stdout + r.stderr).strip().splitlines() if l.strip()][-1:] or ['']
    return r.returncode, f'{time.time() - t0:5.1f} s  {fin[0][:150]}'


def assemble(racine: Path) -> Path:
    app = racine / 'rounds/T25/app_genere'
    if app.exists():
        shutil.rmtree(app)
    (app / 'screens').mkdir(parents=True)
    for f in sorted((racine / 'v10/screens').glob('*.yaml')):
        shutil.copy2(f, app / 'screens' / f.name)
    f1 = racine / 'rounds/T23/F1'
    for f in sorted((f1 / 'screens').glob('*.yaml')):
        shutil.copy2(f, app / 'screens' / f.name)
    for nom in ('App.Formulas.en.pfx', 'App.Formulas.fr.pfx'):
        shutil.copy2(f1 / nom, app / nom)
    return app


def compare(app: Path, reference: Path) -> list[str]:
    ecarts = []
    for rel in sorted({p.relative_to(app).as_posix() for p in app.rglob('*') if p.is_file()} |
                      {p.relative_to(reference).as_posix() for p in reference.rglob('*') if p.is_file()}):
        a, b = app / rel, reference / rel
        if not a.exists() or not b.exists():
            ecarts.append(f'{rel} : présent d\'un seul côté')
        elif not filecmp.cmp(a, b, shallow=False):
            ecarts.append(f'{rel} : différent')
    return ecarts


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--copie', type=Path, default=Path('/tmp/t25_assemble'))
    ap.add_argument('--depuis', type=Path, default=REEL, help='dépôt à copier (par défaut le dépôt réel, en lecture)')
    ap.add_argument('--correctifs', type=Path, help='script Python : applique(racine) -> list[str]')
    ap.add_argument('--reference', type=Path, default=REEL / 'rounds/T25/app')
    ap.add_argument('--sans-essais', action='store_true')
    ap.add_argument('--depot', action='store_true', help='travailler DANS le dépôt réel (coordinateur seulement)')
    a = ap.parse_args(argv)
    if a.depot:
        racine = REEL
        print('ATTENTION : régénération dans le dépôt réel', racine)
    else:
        if not str(a.copie.resolve()).startswith('/tmp/'):
            print('refus : la copie doit être sous /tmp', file=sys.stderr)
            return 2
        racine = a.copie.resolve()
        n = copie_depot(a.depuis.resolve(), racine)
        print(f'1. copie de {a.depuis} dans {racine} ; chemins réécrits dans {n} fichiers')
    journaux = racine / 'rounds/T25/journaux_assemble'
    journaux.mkdir(parents=True, exist_ok=True)
    if a.correctifs:
        if a.depot:
            print('refus : --correctifs seulement sur une copie (les correctifs retenus s\'appliquent à la main, revus)')
            return 2
        s = importlib.util.spec_from_file_location('correctifs', a.correctifs)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        print('2. correctifs :', a.correctifs)
        for ligne in m.applique(racine):
            print('   ', ligne)
    else:
        print('2. aucun correctif')
    ok = True
    print('3. régénération de la chaîne')
    for cmd in CHAINE:
        code, fin = lance([cmd], racine, journaux / (Path(cmd).stem + '.log'))
        print(f'   {"ok " if code == 0 else "KO "} {cmd:28} {fin}')
        if code != 0:
            print('   arrêt : la chaîne ne tourne pas (journal dans', journaux, ')')
            return 1
    app = assemble(racine)
    print(f'4. appli assemblée : {app} ({len(list((app / "screens").glob("*.yaml")))} écrans)')
    ecarts = compare(app, a.reference)
    print(f'5. comparaison à {a.reference} :', 'identique' if not ecarts else f'{len(ecarts)} fichier(s) différent(s)')
    for e in ecarts:
        print('   ', e)
    rapport = racine / 'rounds/T25/rapport_genere.txt'
    code, fin = lance([str(CONTROLEUR), '--app', str(app), '--sources', str(SOURCES), '--sortie', str(rapport)], racine,
                      journaux / 'controle_complet.log')
    print(f'6. barrière (controle_complet) : {"OK" if code == 0 else "KO"} ; rapport {rapport}')
    print('   ' + '\n   '.join((journaux / 'controle_complet.log').read_text(encoding='utf-8').split('--- stderr')[0].strip().splitlines()))
    ok &= code == 0
    if not a.sans_essais:
        print('7. essais existants')
        for cmd in ESSAIS:
            code, fin = lance(cmd, racine, journaux / (Path(cmd[0]).stem + '.log'))
            print(f'   {"ok " if code == 0 else "KO "} {" ".join(cmd):40} {fin}')
            ok &= code == 0
    print('Résultat :', 'OK' if ok else 'KO')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
