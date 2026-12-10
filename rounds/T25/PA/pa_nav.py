#!/usr/bin/env python3
"""T25 PA : carte de navigation (Navigate / Back) écran par écran, avec contrôle et ligne."""
import re, sys
from collections import defaultdict
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse

ecrans, toutes = pa_parse.charger()
fx = pa_parse.formules_app()
noms = set(ecrans)
RX_NAV = re.compile(r'Navigate\(\s*([A-Za-z0-9_]+|If\(|Switch\()')
RX_NAV_ANY = re.compile(r'Navigate\(')

carte = defaultdict(list)
inconnus = []
for p in toutes:
    f = p["f"]
    for m in RX_NAV_ANY.finditer(f):
        tail = f[m.end():m.end() + 300]
        cible = re.match(r'\s*([A-Za-z0-9_]+)', tail)
        c = cible.group(1) if cible else "?"
        if c in ("If", "Switch"):
            # cibles possibles : tous les Scr_ dans la sous-chaîne
            cs = sorted(set(re.findall(r'(Scr_[A-Za-z0-9]+)', tail)))
            c = "|".join(cs) + " (conditionnel)"
        carte[p["ecran"]].append((c, p["ctrl"], p["prop"], p["ligne"]))
        for s in re.findall(r'(Scr_[A-Za-z0-9]+)', c):
            if s not in noms:
                inconnus.append((p["ecran"], p["ctrl"], p["ligne"], s))
    if "Back(" in f:
        carte[p["ecran"]].append(("Back()", p["ctrl"], p["prop"], p["ligne"]))

# formules nommées qui naviguent
for n, (l, t) in fx.items():
    if "Navigate(" in t or "Back(" in t:
        print("FORMULE NOMMEE NAVIGUE :", n, l)

for e in sorted(ecrans):
    print("==", e)
    vus = defaultdict(list)
    for c, ctrl, prop, l in carte[e]:
        vus[c].append(f"{ctrl}.{prop}:{l}")
    for c in sorted(vus):
        print("   ->", c, " : ", ", ".join(vus[c][:12]), ("(+%d)" % (len(vus[c]) - 12) if len(vus[c]) > 12 else ""))
print("\nCibles inexistantes :", inconnus)

# écrans atteignables depuis Scr_Garde
adj = defaultdict(set)
for e in carte:
    for c, *_ in carte[e]:
        for s in re.findall(r'(Scr_[A-Za-z0-9]+)', c):
            adj[e].add(s)
vu = {"Scr_Garde"}
pile = ["Scr_Garde"]
while pile:
    x = pile.pop()
    for y in adj[x]:
        if y not in vu:
            vu.add(y); pile.append(y)
print("\nAtteignables depuis Scr_Garde :", len(vu), sorted(vu))
print("Non atteignables :", sorted(noms - vu))
print("\nEntrées par écran (qui y mène) :")
for e in sorted(noms):
    src = sorted({a for a in adj if e in adj[a]})
    print("  ", e, "<-", src)
