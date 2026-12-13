"""INC-1, table A : banc d'essai, entièrement sur une COPIE du dépôt sous /tmp (rien n'est écrit hors de rounds/INC/CODE/A/ du dépôt réel,
sauf la copie elle-même).

  1. copie du dépôt (t25_assemble.copie_depot : chemins /home/claude/norah et /home/claude/miha réécrits vers la copie) ;
  2. correctifs de PATCH.md (correctifs_inc_a.applique) ;
  3. essai seulement : écrans de la table B remplacés par des écrans minimaux (Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee) s'ils
     manquent, pour que le contrôleur ne compte pas de Navigate vers un écran absent ;
  4. générateur de la table A dans la copie ; sorties recopiées dans rounds/INC/CODE/A/sortie/ ;
  5. tools/verif_studio.py sur la sortie de A ;
  6. assemblage complet dans la copie (t25_assemble --depot dans la copie : chaîne, passe finale, contrôleur, verif_studio, essais) ;
  7. constats du contrôleur comparés à ceux de l'appli de départ (même contrôleur corrigé, même liste des sources) ;
  8. budget en points de chaque écran touché.
Usage : python3 -B rounds/INC/CODE/A/essai_inc_a.py [--copie /tmp/inc_a_essai] [--sans-essais]"""
import argparse
import collections
import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
REEL = ICI.parents[3]


def charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


STUB = """Screens:
  {nom}:
    Properties:
      Fill: =gPal.Fond
    Children:
      - {p}_lblEssai:
          Control: Label@2.5.1
          Properties:
            Text: ="Écran de la table B (remplacé pour l'essai de la table A)"
            X: =72
            Y: =72
            Width: =600
            Height: =30
            Color: =gPal.Encre
"""
STUBS_AV = "    (app / 'App.Formulas.fr.pfx').write_text(mi.to_fr(en), encoding='utf-8')\n    return app\n"
STUBS_AP = ("    (app / 'App.Formulas.fr.pfx').write_text(mi.to_fr(en), encoding='utf-8')\n"
            "    # ESSAI A SEULEMENT (essai_inc_a.py) : écrans de la table B remplacés par des écrans minimaux\n"
            "    for nom, p in (('Scr_IncAccueil', 'ia1'), ('Scr_IncEtage', 'ie1'), ('Scr_IncTournee', 'it1')):\n"
            "        f = app / 'screens' / f'{nom}.yaml'\n"
            "        if not f.exists():\n"
            "            f.write_text(" + repr(STUB) + ".format(nom=nom, p=p), encoding='utf-8')\n"
            "    return app\n")

# capture, dans la copie seulement, de Scr_Pole, Scr_Site et App.Formulas.en.pfx tels que la chaîne les donne à la table A
CAPTE_AV = "    s.loader.exec_module(mi)\n    (app / 'screens' / f'{mi.ECRAN}.yaml')"
CAPTE_AP = ("    s.loader.exec_module(mi)\n"
            "    _b = racine / 'tmp_inc_a_base'  # ESSAI A SEULEMENT (essai_inc_a.py)\n"
            "    (_b / 'screens').mkdir(parents=True, exist_ok=True)\n"
            "    for _n in ('screens/Scr_Pole.yaml', 'screens/Scr_Site.yaml', 'App.Formulas.en.pfx'):\n"
            "        (_b / _n).write_text((app / _n).read_text(encoding='utf-8'), encoding='utf-8')\n"
            "    (app / 'screens' / f'{mi.ECRAN}.yaml')")


def constats(rapport: Path):
    """Constats du rapport détaillé : (règle, texte sans numéro de ligne)."""
    out = collections.Counter()
    regle = None
    for l in rapport.read_text(encoding='utf-8').splitlines():
        m = re.match(r'\[(\w+)\] ', l)
        if m:
            regle = m.group(1)
        elif l.startswith('  - ') and regle:
            out[(regle, re.sub(r':\d+', ':n', l[4:]))] += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--copie', type=Path, default=Path('/tmp/inc_a_essai'))
    ap.add_argument('--sans-essais', action='store_true')
    a = ap.parse_args()
    assert str(a.copie.resolve()).startswith('/tmp/')
    racine = a.copie.resolve()
    ta = charge('t25_assemble_reel', REEL / 'rounds/T25/CODE/t25_assemble.py')
    n = ta.copie_depot(REEL, racine)
    print(f'1. copie de {REEL} dans {racine} ({n} fichiers aux chemins réécrits)')
    f = racine / 'rounds/T25/CODE/t25_assemble.py'
    t = f.read_text(encoding='utf-8')
    base = None
    if 'rounds/INC/CODE/A/inc_a.py' in t:
        # depuis l'intégration par le coordinateur, la chaîne réelle importe déjà inc_a.py et inc_b.py : ni correctif ni écran minimal ;
        # app_genere contenant déjà INC-1, la base du générateur A est captée dans la COPIE juste avant l'étape de la table A
        print('2. correctifs de PATCH.md : déjà dans la chaîne réelle (t25_assemble importe inc_a.py), rien à appliquer')
        print('3. écrans de la table B : les vrais (la chaîne importe inc_b.py : ' + ('oui' if 'rounds/INC/CODE/B/inc_b.py' in t else 'non') + ')')
        assert t.count(CAPTE_AV) == 1
        f.write_text(t.replace(CAPTE_AV, CAPTE_AP), encoding='utf-8')
        base = racine / 'tmp_inc_a_base'
        r = subprocess.run([sys.executable, '-B', 'rounds/T25/CODE/t25_assemble.py', '--sans-essais', '--depot'], cwd=racine, capture_output=True, text=True, timeout=1500)
        print('   base du générateur A captée dans la copie :', 'ok' if (base / 'App.Formulas.en.pfx').exists() else f'ÉCHEC (code {r.returncode})')
        f.write_text(t, encoding='utf-8')
    else:
        cor = charge('correctifs_inc_a', ICI / 'correctifs_inc_a.py')
        for l in cor.applique(racine):
            print('2.', l)
        t = f.read_text(encoding='utf-8')
        assert t.count(STUBS_AV) == 1
        f.write_text(t.replace(STUBS_AV, STUBS_AP), encoding='utf-8')
        b = sorted(p.name for p in (REEL / 'rounds/INC/CODE/B/sortie').glob('*.yaml'))
        print('3. écrans de la table B : remplacés par des écrans minimaux pour l\'essai (sortie de B lue : ' + (', '.join(b) or 'vide') + ')')
    r = subprocess.run([sys.executable, '-B', str(racine / 'rounds/INC/CODE/A/inc_a.py')] + ([str(base)] if base else []), cwd=racine, capture_output=True, text=True)
    print('4. générateur A :', 'ok' if r.returncode == 0 else 'ÉCHEC')
    print('   ' + '\n   '.join((r.stdout + r.stderr).strip().splitlines()[-8:]))
    if r.returncode:
        return 1
    sortie = ICI / 'sortie'
    sortie.mkdir(exist_ok=True)
    for p in sorted((racine / 'rounds/INC/CODE/A/sortie').iterdir()):
        shutil.copy2(p, sortie / p.name)
    fich = [str(racine / 'rounds/INC/CODE/A/sortie' / n) for n in ('Scr_IncCoupe.yaml', 'Scr_Pole.yaml', 'Scr_Site.yaml', 'App.Formulas.en.pfx')]
    r = subprocess.run([sys.executable, '-B', 'tools/verif_studio.py', *fich], cwd=racine, capture_output=True, text=True)
    print('5. verif_studio sur la sortie de A :', (r.stdout + r.stderr).strip().splitlines()[-1], f'(code {r.returncode})')
    for l in (r.stdout + r.stderr).strip().splitlines()[:-1][:20]:
        print('   ', l)
    # « ==If » passé inaperçu de verif_studio et du contrôleur, relevé par Studio au collage du 13/12 : toute valeur qui commence par « == »
    import yaml as _y

    def _vals(ch):
        for it in ch or []:
            for k, c in it.items():
                for pp, v in (c.get('Properties') or {}).items():
                    yield k, pp, str(v)
                yield from _vals(c.get('Children'))
    dbl = [f'{e}.{k}.{pp}' for e in ('Scr_IncCoupe', 'Scr_Pole', 'Scr_Site')
           for s in _y.safe_load((racine / 'rounds/INC/CODE/A/sortie' / f'{e}.yaml').read_text(encoding='utf-8'))['Screens'].values()
           for k, pp, v in _vals(s.get('Children')) if v.lstrip().startswith('==')]
    print('5b. valeurs commençant par « == » :', len(dbl), ', '.join(dbl[:6]))
    cmd = [sys.executable, '-B', 'rounds/T25/CODE/t25_assemble.py', '--depot'] + (['--sans-essais'] if a.sans_essais else [])
    r = subprocess.run(cmd, cwd=racine, capture_output=True, text=True, timeout=1500)
    journal = ICI / 'essai_assemblage.txt'
    journal.write_text(r.stdout + '\n--- stderr ---\n' + r.stderr, encoding='utf-8')
    print(f'6. assemblage complet dans la copie : code {r.returncode} (journal : {journal})')
    for l in r.stdout.splitlines():
        if l.startswith(('3.', '4.', '5b.', '6', '7', 'Résultat', '   ok', '   KO', '     R', '     S', '     P', '     D', '     A', '     F')) or 'constats' in l:
            print('   ', l[:170])
    # 7. comparaison des constats : appli de départ (dépôt réel) et appli augmentée, même contrôleur et mêmes sources (corrigés)
    ctl = racine / 'rounds/T25/CODE/controle_complet.py'
    src = racine / 'rounds/T25/data/colonnes_sources.txt'
    dep = racine / 'tmp_inc_depart_rapport.txt'
    subprocess.run([sys.executable, '-B', str(ctl), '--app', str(REEL / 'rounds/T25/app_genere'), '--sources', str(src), '--sortie', str(dep)],
                   cwd=racine, capture_output=True, text=True)
    neuf = racine / 'rounds/T25/rapport_genere.txt'
    c0, c1 = constats(dep), constats(neuf)
    plus = c1 - c0
    moins = c0 - c1
    print(f'7. contrôleur : {sum(c0.values())} constats au départ, {sum(c1.values())} après ; nouveaux {sum(plus.values())}, disparus {sum(moins.values())}')
    par = collections.Counter(k[0] for k in plus.elements())
    print('   nouveaux par règle :', dict(sorted(par.items())))
    for (rg, l), k in sorted(plus.items()):
        print(f'   + [{rg}] {l[:190]}' + (f' (x{k})' if k > 1 else ''))
    for (rg, l), k in sorted(moins.items()):
        print(f'   - [{rg}] {l[:190]}' + (f' (x{k})' if k > 1 else ''))
    # 8. budget
    import yaml

    def pts(enfants, prof):
        tt = 0
        for it in enfants or []:
            for _, c in it.items():
                poids = (1, 5, 25)[min(prof, 2)]
                tt += (6 * poids + pts(c.get('Children'), prof + 1)) if c.get('Control', '').startswith('Gallery') else (poids + pts(c.get('Children'), prof))
        return tt
    app = racine / 'rounds/T25/app_genere/screens'
    print('8. budget (règle mesurée : 1 par contrôle, 6 par galerie, x5 dans une galerie, x25 imbriquée ; seuil 300)')
    for nom in ('Scr_IncCoupe', 'Scr_Pole', 'Scr_Site'):
        for lieu, d in (('départ', REEL / 'rounds/T25/app_genere/screens'), ('après', app)):
            p = d / f'{nom}.yaml'
            if p.exists():
                e = next(iter(yaml.safe_load(p.read_text(encoding='utf-8'))['Screens'].values()))
                print(f'   {nom:14} {lieu:7} {pts(e.get("Children"), 0):4} points, {len(e.get("Children") or []):3} contrôles de 1er niveau, '
                      f'{p.read_text(encoding="utf-8").count("Control:"):3} contrôles')
    return 0


if __name__ == '__main__':
    sys.exit(main())
