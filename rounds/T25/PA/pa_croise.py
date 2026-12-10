#!/usr/bin/env python3
"""T25 PA : références à un contrôle d'un autre écran ; Select/Reset/SetFocus sur contrôles d'autres écrans ; noms dupliqués."""
import re, sys
from collections import defaultdict
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse
ecrans, toutes = pa_parse.charger()
proprio = {}
doublons = []
for e, d in ecrans.items():
    for c in d["types"]:
        if c in proprio:
            doublons.append((c, proprio[c], e))
        proprio[c] = e
print("Noms de contrôles en double :", doublons)
rx = re.compile(r"\b([a-z]{3}_[A-Za-z0-9_]+)\b")
n = 0
for p in toutes:
    s = re.sub(r'"(?:[^"]|"")*"', '""', p["f"])
    for m in rx.finditer(s):
        c = m.group(1)
        if c in proprio and proprio[c] != p["ecran"]:
            n += 1
            print(f'{p["ecran"]}/{p["ctrl"]}.{p["prop"]}:{p["ligne"]} lit {c} (écran {proprio[c]})')
print("références croisées :", n)
