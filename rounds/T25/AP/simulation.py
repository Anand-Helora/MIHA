#!/usr/bin/env python3
"""T25 AP : simulation, sur l'inventaire (pas sur le YAML), des correctifs proposés et de leur effet sur les règles de Studio
reconstituées dans regles_studio.py. Étapes cumulées : A (sûr), B (à essayer dans Studio), C (conversion des rectangles décoratifs)."""
import json, os, copy, importlib.util, collections
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r', os.path.join(ICI, 'regles_studio.py'))
import io, sys
_o = sys.stdout; sys.stdout = io.StringIO(); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R); sys.stdout = _o
L0 = json.load(open(os.path.join(ICI, 'inventaire_a11y.json'), encoding='utf-8'))
MORTS = {'gar_btnCharger', 'loc_btnCharger', 'inf_btnVoir'}

def compte(L):
    return dict(TAQUET=sum(map(R.taquet, L)), FOCUS=sum(map(R.focus, L)), ETIQUETTE=sum(map(R.etiquette, L)), ORDRE=sum(map(R.ordre, L)),
                controles=len(L), arrets=sum(1 for c in L if R.focalisable(c) and c['visible'] != 'false'))

def etape_A(L):
    L = [copy.deepcopy(c) for c in L if c['nom'] not in MORTS]                       # A3 contrôles morts
    for c in L:
        if c['type'] == 'Label' and c['fbt'] in (None, '0'):
            c['fbt'] = '2'                                                            # A1 focus visible sur toutes les étiquettes
        if isinstance(c['tab'], float) and c['tab'] > 0:
            c['tab'] = 0.0                                                            # A2 plus de TabIndex > 0
    return L

def etape_B(L):
    L = [copy.deepcopy(c) for c in L]
    for c in L:
        if c['type'] == 'Gallery' and c['tab'] is None:
            c['tab'] = 0.0                                                            # B1 galeries TabIndex 0
        if R.technique(c):
            c['visible'] = 'false'                                                    # B2 cibles de Select masquées
    return L

def etape_C(L):
    L = [copy.deepcopy(c) for c in L]
    for c in L:
        if c['type'] == 'Rectangle' and not c['onselect'] and c['al'] in (None, '""'):
            c['type'] = 'Label'; c['fbt'] = '2'                                       # C rectangle décoratif -> étiquette vide
    return L

A = etape_A(L0); B = etape_B(A); C = etape_C(B)
res = collections.OrderedDict([('actuel', compte(L0)), ('A (sûr)', compte(A)), ('A+B (à essayer)', compte(B)), ('A+B+C', compte(C))])
json.dump(res, open(os.path.join(ICI, 'simulation.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('| étape | contrôles | taquet manquant | focus non visible | étiquette manquante | ordre (conseil) | arrêts de tabulation |')
print('|---|---|---|---|---|---|---|')
for k, v in res.items():
    print(f"| {k} | {v['controles']} | {v['TAQUET']} | {v['FOCUS']} | {v['ETIQUETTE']} | {v['ORDRE']} | {v['arrets']} |")
