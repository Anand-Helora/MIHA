"""MIHA, T20, table A : génération en mémoire, dans un processus neuf (appelé par essai_a.py et rendu_a.py en sous-processus).

  python3 -B generation_a.py base    v8 tel que tools/miha_t16.py le produit (outils intacts, sans T20)
  python3 -B generation_a.py outils  outils patchés (patch_tools.py), sans le module T20 (pour isoler l'effet du patch)
  python3 -B generation_a.py t20     outils patchés + t20_a.py (formules, ecran, nouveaux), puis bloc |- ; plus la variante des
                                    noms de colonnes de Scr_ProjParam (clé « variante »)
Sortie : JSON sur la sortie standard {"en": App.Formulas en-US, "ecrans": {nom: yaml}, "avant_bloc": {nom: yaml}, "compte": {...}}.
Rien n'est écrit sur disque (ni tools/, ni v8/) ; -B : pas de __pycache__.
"""
import contextlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))


def genere(mode):
    sys.path.insert(0, ICI)
    sys.path.insert(0, '/home/claude/norah/tools')
    if mode in ('outils', 't20'):
        import patch_tools
        patch_tools.installe()
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t16 as G
    M, O, C, F, T16 = G.M, G.O, G.C, G.F, G.T16
    en = T16.formules(F.formules(C.formules(O.formules(M.formulas()))))
    A = None
    if mode == 't20':
        import t20_a as A
        en = A.formules(en)
    ecrans, avant = {}, {}
    with contextlib.redirect_stdout(io.StringIO()):
        for nom, y in M.ecrans():
            y16 = G.resume_unique(nom, T16.ecran(nom, F.ecran(nom, C.ecran(nom, G.types_iferror(nom, O.ecran(nom, y))))))
            y20 = A.ecran(nom, y16) if A else y16
            avant[nom] = y20
            ecrans[nom] = G.bloc(y20)
        nouveaux = T16.nouveaux() + (A.nouveaux() if A else [])
        for nom, y in nouveaux:
            avant[nom] = y
            ecrans[nom] = G.bloc(y)
    import chargement as CH
    out = {'en': en, 'ecrans': ecrans, 'avant_bloc': avant, 'compte': dict(CH.COMPTE)}
    if A:
        # variante des noms de colonnes (Title -> 'Clé', noms internes) : même écran, autres noms ; l'essai la vérifie aussi
        out['variante'] = G.bloc(A.renomme_voile(A.scr_projparam(A.COL_VARIANTE), A.P2))
    return out


def lance(mode):
    """Appel depuis un autre script : sous-processus neuf (les modules du générateur gardent un état global)."""
    import subprocess
    r = subprocess.run([sys.executable, '-B', os.path.join(ICI, 'generation_a.py'), mode], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f'génération {mode} : ' + r.stderr[-3000:])
    return json.loads(r.stdout)


if __name__ == '__main__':
    out = genere(sys.argv[1])
    sys.stdout.write(json.dumps(out, ensure_ascii=False))
