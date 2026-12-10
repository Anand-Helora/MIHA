#!/usr/bin/env python3
"""T25 AP (tour 2) : test d'AP-5. Ce que réévalue un clic d'onglet sur Scr_LocauxTB.
Compte les propriétés non comportementales de Scr_LocauxTB qui dépendent de gLocNav (directement ou par une UDF qui le lit),
celles qui lisent l'onglet (gLocNav.Vue ou gLocVue), et vérifie que ltb_btnOng.OnSelect n'écrit plus gLocNav.
Usage : python3 -B dependances_ltb.py [dossier_app]   (sortie 0 si le correctif gLocVue est en place, 1 sinon)."""
import sys, re, yaml
APP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/miha/rounds/T25/app'
y = yaml.safe_load(open(f'{APP}/screens/Scr_LocauxTB.yaml', encoding='utf-8'))
fx = open(f'{APP}/App.Formulas.en.pfx', encoding='utf-8').read()
udf = set()
lignes = fx.split('\n')
for l in lignes:
    m = re.match(r'^(\w+)\(', l)
    if m and 'gLocNav' in l:
        udf.add(m.group(1))
chg = True
while chg:
    chg = False
    for l in lignes:
        m = re.match(r'^(\w+)\(', l)
        if m and m.group(1) not in udf and any(re.search(rf'\b{u}\(', l) for u in udf):
            udf.add(m.group(1)); chg = True

def walk(ch, g=None):
    for it in ch or []:
        for n, c in it.items():
            yield n, c, g
            yield from walk(c.get('Children'), n if c['Control'].startswith('Gallery') else g)

dep, vue_nav, vue_var, items = 0, 0, 0, []
ong = ''
for n, c, g in walk(y['Screens']['Scr_LocauxTB']['Children']):
    for k, v in (c.get('Properties') or {}).items():
        v = str(v)
        if n == 'ltb_btnOng' and k == 'OnSelect':
            ong = v
        if k.startswith('On'):
            continue
        if 'gLocNav' in v or any(re.search(rf'\b{u}\(', v) for u in udf):
            dep += 1
            if c['Control'].startswith('Gallery') and k == 'Items':
                items.append(n)
        vue_nav += 'gLocNav.Vue' in v
        vue_var += bool(re.search(r'\bgLocVue\b', v))
ecrit_nav = 'Set(gLocNav' in ong
print(f'UDF lisant gLocNav : {sorted(udf)}')
print(f'propriétés dépendant de gLocNav : {dep} ; lisant gLocNav.Vue : {vue_nav} ; lisant gLocVue : {vue_var}')
print(f'Items de galerie dépendant de gLocNav : {len(items)} {items}')
print(f'ltb_btnOng.OnSelect écrit gLocNav : {ecrit_nav}')
ok = vue_nav == 0 and vue_var > 0 and not ecrit_nav
print('AP-5 gLocVue :', 'OK (un clic d\'onglet ne réévalue plus que les propriétés qui lisent gLocVue)' if ok else 'non appliqué')
sys.exit(0 if ok else 1)
