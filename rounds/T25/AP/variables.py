#!/usr/bin/env python3
"""T25 AP : variables globales (Set), de contexte (UpdateContext, Navigate) et collections posées / lues.
Lecture = toute occurrence du nom hors de la position « posée » (premier argument de Set/Collect/ClearCollect/Clear,
clé d'UpdateContext). Sortie : variables posées jamais lues, collections remplies jamais lues, avec leurs lieux."""
import re, glob, os, sys, yaml, collections, json
APP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/miha/rounds/T25/app'
FX = open(f'{APP}/App.Formulas.en.pfx', encoding='utf-8').read()

def walk(ch):
    for it in ch or []:
        for n, d in it.items():
            yield n, d
            yield from walk(d.get('Children'))

formules = []  # (lieu, texte)
formules.append(('App.Formulas', FX))
for f in sorted(glob.glob(f'{APP}/screens/*.yaml')):
    y = yaml.safe_load(open(f, encoding='utf-8'))
    for e, sd in y['Screens'].items():
        for k, v in (sd.get('Properties') or {}).items():
            formules.append((f'{e}.{k}', str(v)))
        for n, d in walk(sd.get('Children')):
            for k, v in (d.get('Properties') or {}).items():
                formules.append((f'{n}.{k}', str(v)))

def sans_chaines(t):
    return re.sub(r'"(?:[^"]|"")*"', '""', t)

pose = collections.defaultdict(set)
col_pose = collections.defaultdict(set)
for lieu, t in formules:
    t = sans_chaines(t)
    for m in re.finditer(r'\bSet\(\s*(\w+)\s*,', t):
        pose[m.group(1)].add(lieu)
    for m in re.finditer(r'\bUpdateContext\(\s*\{([^}]*)\}', t):
        for k in re.findall(r'(\w+)\s*:', m.group(1)):
            pose[k].add(lieu)
    for m in re.finditer(r'\b(?:ClearCollect|Collect)\(\s*(\w+)\s*,', t):
        col_pose[m.group(1)].add(lieu)

def lectures(nom):
    out = set()
    rx = re.compile(rf'\b{re.escape(nom)}\b')
    for lieu, t in formules:
        t = sans_chaines(t)
        # retirer les positions d'écriture
        t2 = re.sub(rf'\b(Set|ClearCollect|Collect|Clear|RemoveIf|Remove|Patch|UpdateIf)\(\s*{re.escape(nom)}\s*([,)])', r'\1(_\2', t)
        t2 = re.sub(rf'([{{,]\s*){re.escape(nom)}\s*:', r'\1_:', t2)
        if rx.search(t2):
            out.add(lieu)
    return out

res = {'variables_non_lues': {}, 'collections_non_lues': {}}
for v, lieux in sorted(pose.items()):
    if v in col_pose:
        continue
    if not lectures(v):
        res['variables_non_lues'][v] = sorted(lieux)
for c, lieux in sorted(col_pose.items()):
    lu = lectures(c)
    # Patch/RemoveIf/UpdateIf sur la collection : écritures, pas des lectures utiles
    if not lu:
        res['collections_non_lues'][c] = sorted(lieux)
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'variables.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, d in res.items():
    print(f'== {k} : {len(d)}')
    for n, l in d.items():
        print(f'  {n} <- {", ".join(l[:4])}{" …" if len(l) > 4 else ""}')
