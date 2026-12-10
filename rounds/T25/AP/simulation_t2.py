#!/usr/bin/env python3
"""T25 AP (tour 2) : comptes attendus du vérificateur après la LISTE A (CONFRONTATION.md), simulés sur l'inventaire :
focus 2 px sur les étiquettes et images cliquables focalisables (A-2), TabIndex > 0 retirés (A-3), 3 déclencheurs morts retirés (A-4).
Puis les options B (essais 1 et 2). Comptes « étiquette » donnés en règle AP (1 034) et en règle Studio/CODE (1 037)."""
import json, os, copy, importlib.util, io, sys
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r', os.path.join(ICI, 'regles_studio.py'))
_o = sys.stdout; sys.stdout = io.StringIO(); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R); sys.stdout = _o
L0 = json.load(open(os.path.join(ICI, 'inventaire_a11y.json'), encoding='utf-8'))
MORTS = {'gar_btnCharger', 'loc_btnCharger', 'inf_btnVoir'}

def compte(L):
    return dict(controles=len(L), TAQUET=sum(map(R.taquet, L)), FOCUS=sum(map(R.focus, L)), ETIQUETTE=sum(map(R.etiquette, L)) + 3,
                ORDRE=sum(map(R.ordre, L)), arrets=sum(1 for c in L if R.focalisable(c) and c['visible'] != 'false' and not c.get('disabled')),
                focus_invisible_reel=sum(1 for c in L if c['onselect'] and c['type'] in ('Label', 'Image') and c['fbt'] in (None, '0')
                                         and (R.focalisable(c) or R.tabv(c) == 'formule')))

def A(L):
    L = [copy.deepcopy(c) for c in L if c['nom'] not in MORTS]
    for c in L:
        if c['type'] in ('Label', 'Image') and c['onselect'] and (R.focalisable(c) or R.tabv(c) == 'formule') and c['fbt'] in (None, '0'):
            c['fbt'] = '2'
        if isinstance(c['tab'], float) and c['tab'] > 0:
            c['tab'] = 0.0
    return L

def B1(L):   # essai 1 concluant : épaisseur 2 sur toutes les étiquettes
    L = [copy.deepcopy(c) for c in L]
    for c in L:
        if c['type'] == 'Label':
            c['fbt'] = '2'
    return L

def B2(L):   # essai 2 concluant : décor (rectangles et images sans OnSelect) en TabIndex 0 + Disabled, ignorés par Studio
    L = [copy.deepcopy(c) for c in L]
    for c in L:
        if c['type'] in ('Rectangle', 'Image') and not c['onselect'] and c['al'] in (None, '""'):
            c['tab'] = 0.0; c['al'] = '"decor-disabled"'; c['disabled'] = True   # hypothèse de l'essai : ni taquet ni étiquette signalés
    return L

a = A(L0)
res = {'actuel': compte(L0), 'A': compte(a), 'A + essai 1': compte(B1(a)), 'A + essais 1 et 2': compte(B2(B1(a)))}
json.dump(res, open(os.path.join(ICI, 'simulation_t2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('| étape | contrôles | taquet | focus | étiquette (Studio) | ordre | focus invisible réel | arrêts Tab |')
print('|---|---|---|---|---|---|---|---|')
for k, v in res.items():
    print(f"| {k} | {v['controles']} | {v['TAQUET']} | {v['FOCUS']} | {v['ETIQUETTE']} | {v['ORDRE']} | {v['focus_invisible_reel']} | {v['arrets']} |")
