"""Revue ECC T16 : génère en mémoire v7 + t16 (F) et écrit la sortie dans rounds/T16/REVUE/out/ (lecture seule ailleurs)."""
import contextlib, io, os, sys, importlib.util
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t15 as M15
def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
F = _charge('t16_f', '/home/claude/norah/rounds/T16/F/t16.py')
OUT = '/home/claude/norah/rounds/T16/REVUE/out'
os.makedirs(OUT + '/screens', exist_ok=True)
M, O = M15.M, M15.O
en = F.formules(M15.F.formules(M15.C.formules(O.formules(M.formulas()))))
open(OUT + '/App.Formulas.en.pfx', 'w').write(en)
with contextlib.redirect_stdout(io.StringIO()):
    ecr = M.ecrans()
for nom, y in ecr:
    y2 = M15.bloc(F.ecran(nom, M15.F.ecran(nom, M15.C.ecran(nom, M15.types_iferror(nom, O.ecran(nom, y))))))
    open(f'{OUT}/screens/{nom}.yaml', 'w').write(y2)
for nom, y in F.nouveaux():
    open(f'{OUT}/screens/{nom}.yaml', 'w').write(M15.bloc(y))
print('ok')
