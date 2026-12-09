"""Revue ECC T16 : mesures de texte avec le modèle de l'essai F (largeur, coupe, lignes_label)."""
import sys, importlib.util, json, contextlib, io
sys.dont_write_bytecode = True
s = importlib.util.spec_from_file_location('ess', '/home/claude/norah/rounds/T16/F/essai.py'); E = importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()):
    s.loader.exec_module(E)
F = E.F
for t in ['59 changements · projet 000001', '14 changements · projet 000001', '14 changements · projet 000123', '28 changements · projet 000001']:
    print(repr(t), E.largeur(t, 11), '->', E.coupe(t, 11, F.LARGE))
d = json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json'))
h = E.colhist(d, {'Personnes': 'Usage'})
print('--- Pourquoi (page : 388 px, taille 10, 2 lignes dans 34 px) et A4 (Motif 300-8 px, taille 9)')
for r in h:
    print(E.lignes_label(r['Pourquoi'], 388, 10), E.lignes_label(r['Pourquoi'], 292 - 5, 9), '|', r['Pourquoi'][:90])
print('--- Avant / Après sur l\'A4 (182 px, taille 10, 2 lignes max)')
for r in h:
    print(E.lignes_label(r['Avant'], 182 - 5, 10), E.lignes_label(r['Apres'], 182 - 5, 10), '|', r['Avant'][:50], '->', r['Apres'][:50])
