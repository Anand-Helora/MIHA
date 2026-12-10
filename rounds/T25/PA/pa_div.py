#!/usr/bin/env python3
"""T25 PA : divisions dans les formules (écrans + App.Formulas). Dénominateur relevé ; constantes et Max(…, ≥1) écartés."""
import re, sys
from collections import Counter
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse

ecrans, toutes = pa_parse.charger()
fx = pa_parse.formules_app()


def sans_chaines(f):
    return re.sub(r'"(?:[^"]|"")*"', lambda m: '"' + "x" * (len(m.group(0)) - 2) + '"', f)


def denominateur(s, i):
    """s[i] == '/' ; renvoie l'expression qui suit (atome, appel ou parenthèse)."""
    j = i + 1
    while j < len(s) and s[j] == " ":
        j += 1
    k = j
    if k < len(s) and s[k] == "(":
        prof = 0
        while k < len(s):
            if s[k] == "(":
                prof += 1
            elif s[k] == ")":
                prof -= 1
                if prof == 0:
                    return s[j:k + 1]
            k += 1
        return s[j:]
    m = re.match(r"[A-Za-z_][A-Za-z0-9_.']*", s[k:])
    if m:
        e = m.group(0)
        k2 = k + len(e)
        if k2 < len(s) and s[k2] == "(":
            prof = 0
            while k2 < len(s):
                if s[k2] == "(":
                    prof += 1
                elif s[k2] == ")":
                    prof -= 1
                    if prof == 0:
                        return s[j:k2 + 1]
                k2 += 1
        return e
    m = re.match(r"[0-9.]+", s[k:])
    return m.group(0) if m else s[k:k + 20]


def sure(d):
    d = d.strip()
    if re.fullmatch(r"\(?[0-9.]+\)?", d):
        return "constante"
    if re.match(r"\(?Max\(", d) and re.search(r",\s*[1-9][0-9.]*\s*\)\)?$", d):
        return "Max(…,≥1)"
    if re.match(r"^\(?Max\(\s*1\s*,", d):
        return "Max(1,…)"
    return ""


res = []
for p in toutes:
    s = sans_chaines(p["f"])
    for m in re.finditer(r"(?<![<'/*])/(?![/>*])", s):
        # ignorer les '/' dans des chaînes (déjà masquées) et commentaires
        d = denominateur(s, m.start())
        res.append((p["ecran"], p["ctrl"], p["prop"], p["ligne"], d, sure(d), s[max(0, m.start() - 60):m.start() + 40]))
for n, (l, t) in fx.items():
    s = sans_chaines(t)
    for m in re.finditer(r"(?<![<'/*])/(?![/>*])", s):
        d = denominateur(s, m.start())
        res.append(("App", n, "", l, d, sure(d), s[max(0, m.start() - 60):m.start() + 40]))

if __name__ == "__main__":
    c = Counter(r[5] or "à examiner" for r in res)
    print(c)
    dens = Counter((r[4]) for r in res if not r[5])
    print("\nDénominateurs à examiner (par fréquence) :")
    for d, n in dens.most_common():
        ou = [f"{r[0]}/{r[1]}.{r[2]}:{r[3]}" for r in res if r[4] == d and not r[5]]
        print(f"{n:4d}  {d[:110]}   <- {ou[:4]}{' …' if len(ou) > 4 else ''}")
