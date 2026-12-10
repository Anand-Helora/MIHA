#!/usr/bin/env python3
"""T25 PA : IfError dont la branche d'erreur ne dit rien (ni Set de message, ni Notify, ni variable d'erreur)."""
import re, sys
from collections import defaultdict
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse

ecrans, toutes = pa_parse.charger()
fx = pa_parse.formules_app()


def args_appel(s, j):
    """s[j] == '(' ; renvoie la liste des arguments de niveau 1 et la fin."""
    prof = 0
    dans = False
    args = []
    debut = j + 1
    k = j
    while k < len(s):
        c = s[k]
        if c == '"':
            dans = not dans
        elif not dans:
            if c in "({[":
                prof += 1
            elif c in ")}]":
                prof -= 1
                if prof == 0:
                    args.append(s[debut:k])
                    return args, k
            elif c == "," and prof == 1:
                args.append(s[debut:k])
                debut = k + 1
        k += 1
    return args, k


def muet(a):
    a = a.strip()
    if re.fullmatch(r"(true|false|Blank\(\)|\"\"|0|-1|\d+)", a):
        return True
    # pas de message : aucun Set de g*Msg/Err/Erreur, pas de Notify, pas d'UpdateContext d'erreur
    if re.search(r"Notify\(|Set\(\s*g\w*(Msg|Err|Erreur|E\d)|UpdateContext\(\{\s*loc\w*(Msg|Err|Erreur|Lu)|Set\(\s*gE\d|FirstError", a):
        return False
    return "?"


res = []
def scan(texte, ou):
    for m in re.finditer(r"\bIfError\(", texte):
        args, _ = args_appel(texte, m.end() - 1)
        # IfError(v1, f1, v2, f2, …, [défaut])
        fallbacks = args[1::2] if len(args) % 2 == 0 else args[1:-1:2] + [args[-1]]
        for i, fb in enumerate(fallbacks):
            r = muet(fb)
            if r:
                res.append((ou, r, args[0][:160].replace("\n", " "), fb.strip()[:160].replace("\n", " ")))

for p in toutes:
    scan(p["f"], f'{p["ecran"]}/{p["ctrl"]}.{p["prop"]}:{p["ligne"]}')
for n, (l, t) in fx.items():
    scan(t, f"App.Formulas:{n}:{l}")

if __name__ == "__main__":
    vus = set()
    for ou, r, a, fb in res:
        cle = (ou.split(":")[0].split("/")[0], a[:80], fb)
        if cle in vus:
            continue
        vus.add(cle)
        print(f"{ou} | {'MUET' if r is True else 'à voir'} | {a} || -> {fb}")
