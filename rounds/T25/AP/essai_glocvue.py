#!/usr/bin/env python3
"""T25 AP (tour 2) : simulation sur une COPIE du correctif AP-5 (onglet dans gLocVue) appliqué au YAML produit, pour vérifier
que la liste d'éditions à la source (CONFRONTATION.md, A-7) couvre tous les emplois de gLocNav.Vue. Ne touche ni l'appli ni les
générateurs. Écrit essai_glocvue/screens/Scr_LocauxTB.yaml puis lance dependances_ltb.py et tools/verif_studio.py dessus."""
import os, re, shutil, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/claude/miha/rounds/T25/app'
DST = os.path.join(ICI, 'essai_glocvue')
os.makedirs(f'{DST}/screens', exist_ok=True)
shutil.copy(f'{SRC}/App.Formulas.en.pfx', f'{DST}/App.Formulas.en.pfx')
t = open(f'{SRC}/screens/Scr_LocauxTB.yaml', encoding='utf-8').read()

def fin_accolade(s, i):
    """i : index de '{' ; renvoie l'index de la '}' correspondante (hors chaînes)."""
    p, chaine = 0, False
    for j in range(i, len(s)):
        c = s[j]
        if c == '"':
            chaine = not chaine
        elif not chaine and c == '{':
            p += 1
        elif not chaine and c == '}':
            p -= 1
            if p == 0:
                return j
    raise ValueError('accolade')

def coupe_vue(champs):
    """'Site: a, Bloc: b, Vue: e' -> ('Site: a, Bloc: b', 'e') ; découpe au niveau 0."""
    k = champs.rfind('Vue: ')
    avant = champs[:k].rstrip().rstrip(',').rstrip()
    return avant, champs[k + 5:]

n = 0
# 1. Set(gLocNav, Patch(gLocNav, {…, Vue: e})) -> Set(gLocNav, Patch(gLocNav, {…})); Set(gLocVue, e)  |  {Vue: e} seul -> Set(gLocVue, e)
motif = 'Set(gLocNav, Patch(gLocNav, {'
pos = 0
while t.find(motif, pos) >= 0:
    i = t.find(motif, pos)
    a = i + len(motif) - 1
    b = fin_accolade(t, a)
    assert t[b + 1:b + 3] == '))', t[i:b + 5]
    if 'Vue: ' not in t[a + 1:b]:
        pos = b; continue
    avant, e = coupe_vue(t[a + 1:b])
    e = e.replace('gLocNav.Vue', 'gLocVue')
    neuf = (f'Set(gLocNav, Patch(gLocNav, {{{avant}}})); ' if avant else '') + f'Set(gLocVue, {e})'
    t = t[:i] + neuf + t[b + 3:]
    pos = i + len(neuf)
    n += 1
# 2. OnVisible : Set(gLocNav, {Site: …, Bloc: …, Vue: …}) -> Vue: "" ; Set(gLocVue, …)
motif = 'Set(gLocNav, {Site: Coalesce(gLocNav.Site, ""), Bloc: Coalesce(gLocNav.Bloc, ""), Vue: '
assert t.count(motif) == 1
i = t.index(motif); a = i + len('Set(gLocNav, '); b = fin_accolade(t, a)
avant, e = coupe_vue(t[a + 1:b])
t = t[:i] + f'Set(gLocNav, {{{avant}, Vue: ""}}); Set(gLocVue, {e.replace("gLocNav.Vue", "gLocVue")})' + t[b + 2:]
n += 1
# 3. lectures restantes
lect = t.count('gLocNav.Vue')
t = t.replace('gLocNav.Vue', 'gLocVue')
open(f'{DST}/screens/Scr_LocauxTB.yaml', 'w', encoding='utf-8').write(t)
print(f'écritures réécrites : {n} ; lectures remplacées : {lect}')
# contrôles
import yaml
yaml.safe_load(t)
bal = all(str(v).count('(') == str(v).count(')') for v in re.findall(r'=.*', t))
print('parenthèses équilibrées ligne à ligne :', bal)
r1 = subprocess.run([sys.executable, '-B', os.path.join(ICI, 'dependances_ltb.py'), DST], capture_output=True, text=True)
print(r1.stdout.strip())
r2 = subprocess.run([sys.executable, '-B', '/home/claude/miha/tools/verif_studio.py', f'{DST}/screens/Scr_LocauxTB.yaml', f'{DST}/App.Formulas.en.pfx'],
                    capture_output=True, text=True, cwd='/tmp')
print('verif_studio :', (r2.stdout + r2.stderr).strip()[-300:])
sys.exit(r1.returncode)
