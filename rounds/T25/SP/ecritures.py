# -*- coding: utf-8 -*-
"""Toutes les écritures vers une source SharePoint (Patch, Collect, Remove, RemoveIf, UpdateIf, SubmitForm, flux .Run)
avec la propriété qui les porte. Sortie : SP/ecritures.txt"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx
ECR = {'Patch', 'Collect', 'Remove', 'RemoveIf', 'UpdateIf', 'SubmitForm', 'ClearCollect'}
fs = fx.charger()
sources = set(fx.colonnes()) | set(fx.listes_site())
out = []
for f in fs:
    for a in fx.appels(f.tk):
        if a.f in ECR and a.args and len(a.args[0]) == 1 and a.args[0][0].v in sources:
            cols = []
            if a.f == 'Patch' and len(a.args) >= 3:
                arg = a.args[2]; prof = 0
                for i, t in enumerate(arg):
                    if t.v in '([{': prof += 1
                    elif t.v in ')]}': prof -= 1
                    elif prof == 1 and t.t in ('id', 'qid') and i + 1 < len(arg) and arg[i + 1].v == ':': cols.append(t.v)
            out.append(f'{a.args[0][0].v} | {a.f} | {f.fichier}:{a.l} | {f.ou} | colonnes : {", ".join(cols) if cols else "-"}')
    for k, t in enumerate(f.tk):
        if t.t == 'id' and t.v == 'Run' and k > 1 and f.tk[k - 1].v == '.':
            out.append(f'FLUX {f.tk[k-2].v} | Run | {f.fichier}:{t.l} | {f.ou}')
with open('ecritures.txt', 'w', encoding='utf-8') as w:
    w.write('\n'.join(out) + '\n')
print('\n'.join(out))
