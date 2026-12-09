"""T18 C : chaîne de vérification du classeur (à lancer après gen_classeur.py).
1. recalcul LibreOffice en locale française (FIXED() rend « 38 483 768 », pas « 38,483,768 ») : scripts/recalc.py du skill xlsx ;
2. conversion PDF avec un profil LibreOffice fr-FR (séparateurs français) ;
3. une image PNG par page, à regarder avant de livrer.
Usage : python3 rendu.py Projets_HELORA_modele.xlsx [dossier_png]"""
import os, sys, subprocess, pathlib, shutil, glob
sys.path.insert(0, '/mnt/skills/public/xlsx/scripts')
from office.soffice import run_soffice
ICI = pathlib.Path(__file__).resolve().parent
f = pathlib.Path(sys.argv[1]).resolve()
png = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else ICI / 'pages').resolve()
env = dict(os.environ, LC_ALL='fr_FR.UTF-8', LANG='fr_FR.UTF-8')
print(subprocess.run([sys.executable, '/mnt/skills/public/xlsx/scripts/recalc.py', str(f), '120'], env=env, capture_output=True, text=True).stdout)
prof = pathlib.Path('/tmp/t18c_profil_fr')
if not (prof / 'user' / 'registrymodifications.xcu').exists():
    run_soffice(['--headless', '--terminate_after_init', f'-env:UserInstallation={prof.as_uri()}'], capture_output=True, timeout=120)
x = prof / 'user' / 'registrymodifications.xcu'
t = x.read_text()
if 'ooSetupSystemLocale' not in t:
    t = t.replace('</oor:items>', '<item oor:path="/org.openoffice.Setup/L10N"><prop oor:name="ooSetupSystemLocale" oor:op="fuse"><value>fr-FR</value></prop></item></oor:items>')
    x.write_text(t)
run_soffice(['--headless', f'-env:UserInstallation={prof.as_uri()}', '--convert-to', 'pdf', '--outdir', str(f.parent), str(f)], capture_output=True, timeout=240)
pdf = f.with_suffix('.pdf')
png.mkdir(parents=True, exist_ok=True)
for old in glob.glob(str(png / (f.stem + '_p*.png'))):
    os.remove(old)
subprocess.run(['pdftoppm', '-r', '110', '-png', str(pdf), str(png / (f.stem + '_p'))], check=True)
print(pdf, len(glob.glob(str(png / (f.stem + '_p*.png')))), 'pages')
