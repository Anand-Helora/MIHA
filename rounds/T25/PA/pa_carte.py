#!/usr/bin/env python3
"""T25 PA : carte de navigation lisible (sortie markdown), contrôles communs regroupés."""
import re, sys
from collections import defaultdict
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse
ecrans, toutes = pa_parse.charger()
COMMUN = [(r"_txtAller$", "recherche"), (r"_btn(Proj)?Res$", "résultat de recherche"), (r"_btnRail[MO]$", "rail"),
          (r"_btnMarque$", "marque"), (r"_btnFil\d$", "fil"), (r"_dlg", "dialogue métier")]
carte = defaultdict(lambda: defaultdict(set))
for p in toutes:
    f = p["f"]
    cibles = set(re.findall(r"Navigate\(\s*(Scr_\w+)", f))
    if "Back()" in f:
        cibles.add("Back()")
    for c in cibles:
        nom = p["ctrl"]
        for rx, lib in COMMUN:
            if re.search(rx, nom):
                nom = lib
                break
        carte[p["ecran"]][c].add(nom)
for e in sorted(ecrans):
    parts = []
    for c in sorted(carte[e]):
        parts.append(f"{c} ({', '.join(sorted(carte[e][c]))})")
    print(f"| {e} | " + " ; ".join(parts) + " |")
