"""T22, table A : textes réels des nouveaux messages (interprète de l'essai, données de rounds/T17/data). N'écrit rien.
Usage : python3 -B rounds/T22/A/textes_t22.py"""
import contextlib, importlib.util, io, sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('essai_a', '/home/claude/norah/rounds/T21/A/essai_a.py')
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
with contextlib.redirect_stdout(io.StringIO()):
    G = E.genere(); I = E.interprete()
nb = lambda x: x.replace('\xa0', ' ')


def form(num, nature):
    m = E.Monde(G, I).ouvre('Scr_Projets', locProjet=num)
    m.clic('prj_btnVuMaj')
    m.clic('pmj_btnNat', m.ligne('pmj_galNat', Nom=nature))
    m.tape('pmj_txtEvt', '10/12/2026'); m.tape('pmj_txtMotif', 'essai')
    return m


def montre(m, titre):
    print(f'## {titre}\n  titre   : {m.txt("pmj_lblRes")}\n  message : {m.txt("pmj_lblManque")}' +
          (f'\n  à savoir: {m.txt("pmj_lblSavoir")}' if m.vis('pmj_lblSavoir') else ''))


m = form('000021', 'Révision de montant'); m.tape('pmj_txtMotif', ''); m.tape('pmj_txtBudget', 'abc'); m.tape('pmj_txtEstim', '-5'); m.tape('pmj_txtEvt', '31/02/2026')
montre(m, 'C07 : abc, -5, 31/02/2026, motif vide')
m = form('000021', 'Révision de montant'); m.tape('pmj_txtBudget', '150 000'); m.tape('pmj_txtEstim', '1 234,56')
montre(m, 'C08 : budget 150 000 et estimation 1 234,56')
m = form('000021', 'Dates du projet'); m.tape('pmj_txtDebut', '01/01/2027'); m.tape('pmj_txtFin', '31/12/2026')
montre(m, 'C11 : Début 01/01/2027, Fin 31/12/2026')
m = form('000021', 'Changement de phase'); m.rt.saisies[('pmj_ddPhase', None)] = 'Projet'; m.tape('pmj_txtDebut', '01/01/2027'); m.tape('pmj_txtFin', '31/12/2027')
montre(m, 'C10 : phase, Début et Fin, nature « Changement de phase »')
m.tape('pmj_txtBudget', '1 200 000')
montre(m, 'C10 bis : la même avec un budget')
m = E.Monde(G, I).ouvre('Scr_Projets')
for q in ('151', 'urgences', '3001202', 'zzzz'):
    m.tape('prj_txtAller', q)
    print(f'## Aller à « {q} » : {m.txt("prj_lblIndice")}')
m.clic('prj_btnTab', m.ligne('prj_galTab', Code='CHJ'))
print('## sous-titre, Jolimont choisi :', m.txt('prj_lblSous'))
