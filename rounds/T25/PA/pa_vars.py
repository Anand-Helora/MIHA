#!/usr/bin/env python3
"""T25 PA : variables globales (Set), de contexte (UpdateContext, Navigate {…}) et collections : posées / lues, par écran."""
import re, sys, json
from collections import defaultdict
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse

ecrans, toutes = pa_parse.charger()
fx = pa_parse.formules_app()


def sans_chaines(f):
    return re.sub(r'"(?:[^"]|"")*"', '""', f)


def champs_record(s, i):
    """s[i] == '{' : renvoie les noms de champs de niveau 1 et l'index de fin."""
    prof = 0
    noms = []
    j = i
    debut_champ = i + 1
    while j < len(s):
        c = s[j]
        if c in "({[":
            prof += 1
        elif c in ")}]":
            prof -= 1
            if prof == 0:
                break
        if prof == 1 and c in "{,":
            m = re.match(r'\s*([A-Za-z_][A-Za-z0-9_]*)\s*:', s[j + 1:])
            if m:
                noms.append(m.group(1))
        j += 1
    return noms, j


glob_set = defaultdict(list)
ctx_set = defaultdict(lambda: defaultdict(list))  # écran -> var -> où
nav_ctx = defaultdict(lambda: defaultdict(list))  # écran cible -> var -> où
coll_set = defaultdict(list)

def analyse_pose(f, ou, ecran):
    s = sans_chaines(f)
    for m in re.finditer(r'\bSet\(\s*([A-Za-z_][A-Za-z0-9_]*)', s):
        glob_set[m.group(1)].append(ou)
    for m in re.finditer(r'\bUpdateContext\(\s*\{', s):
        noms, _ = champs_record(s, m.end() - 1)
        for n in noms:
            ctx_set[ecran][n].append(ou)
    for m in re.finditer(r'\bNavigate\(\s*([A-Za-z0-9_]+)\s*,[^,{]*,\s*\{', s):
        noms, _ = champs_record(s, m.end() - 1)
        for n in noms:
            nav_ctx[m.group(1)][n].append(ou)
    for m in re.finditer(r'\b(?:ClearCollect|Collect)\(\s*([A-Za-z_][A-Za-z0-9_]*)', s):
        coll_set[m.group(1)].append(ou)


for p in toutes:
    analyse_pose(p["f"], f'{p["ecran"]}/{p["ctrl"]}.{p["prop"]}:{p["ligne"]}', p["ecran"])
for n, (l, t) in fx.items():
    analyse_pose(t, f'App.Formulas:{n}:{l}', "App")

# identifiants lus
def idents(f):
    s = sans_chaines(f)
    s = re.sub(r"'[^']*'", "''", s)
    return set(re.findall(r'\b([A-Za-z_][A-Za-z0-9_]*)\b', s))

lus_par_ecran = defaultdict(lambda: defaultdict(list))
for p in toutes:
    for i in idents(p["f"]):
        lus_par_ecran[p["ecran"]][i].append(f'{p["ctrl"]}.{p["prop"]}:{p["ligne"]}')
lus_fx = defaultdict(list)
for n, (l, t) in fx.items():
    for i in idents(t):
        lus_fx[i].append(n)

if __name__ == "__main__":
    tous_ctx = set()
    for e in ctx_set: tous_ctx |= set(ctx_set[e])
    for e in nav_ctx: tous_ctx |= set(nav_ctx[e])
    print("== Variables de contexte : lues sur un écran sans UpdateContext sur cet écran")
    for e in sorted(ecrans):
        for v in sorted(tous_ctx):
            if v in lus_par_ecran[e] and v not in ctx_set[e]:
                # exclure si c'est une colonne courante (heuristique : apparaît aussi comme global)
                src = "Navigate" if v in nav_ctx[e] else "AUCUNE"
                print(f"  {e}: {v} lue ({lus_par_ecran[e][v][:3]}) ; posée par {src} {nav_ctx[e].get(v, [])[:3]}")
    print("\n== Navigate vers un écran avec un enregistrement de contexte")
    for e in sorted(nav_ctx):
        for v in sorted(nav_ctx[e]):
            print(f"  -> {e}: {v} posée par {nav_ctx[e][v][:4]} ; UpdateContext sur l'écran : {'oui' if v in ctx_set[e] else 'NON'} ; lue : {'oui' if v in lus_par_ecran[e] else 'non'}")
    print("\n== Globales posées : nombre", len(glob_set))
    # globales lues mais jamais posées
    tous_lus = set()
    for e in lus_par_ecran: tous_lus |= set(lus_par_ecran[e])
    tous_lus |= set(lus_fx)
    gl = sorted(v for v in tous_lus if re.match(r'^g[A-Z]', v) and v not in glob_set)
    print("Globales (g…) lues jamais posées :", gl)
    for v in gl:
        print("   ", v, [ (e, lus_par_ecran[e][v][:2]) for e in lus_par_ecran if v in lus_par_ecran[e]][:4], lus_fx.get(v, [])[:4])
    # globales posées jamais lues
    gp = sorted(v for v in glob_set if v not in tous_lus)
    print("Globales posées jamais lues :", gp)
    for v in gp:
        print("   ", v, glob_set[v][:3])
    # collections
    cl = sorted(v for v in coll_set if v not in tous_lus - set())
    print("\n== Collections posées : ", len(coll_set))
    lus_c = defaultdict(int)
    for v in coll_set:
        n = 0
        for e in lus_par_ecran:
            n += len(lus_par_ecran[e].get(v, []))
        n += len(lus_fx.get(v, []))
        lus_c[v] = n
    for v in sorted(coll_set):
        # lecture = occurrences hors ClearCollect/Collect/Clear
        print(f"   {v}: posée {len(coll_set[v])} fois ({coll_set[v][:2]}), occurrences {lus_c[v]}")
    json.dump({"glob_set": {k: v for k, v in glob_set.items()}}, open("/home/claude/miha/rounds/T25/PA/vars_glob.json", "w"), ensure_ascii=False, indent=0)
