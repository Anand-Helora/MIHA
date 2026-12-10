#!/usr/bin/env python3
"""T25 AP : inventaire accessibilité des 21 écrans YAML (lecture seule).
Usage : python3 inventaire_a11y.py [dossier_app]  -> écrit inventaire_a11y.json + affiche les comptes."""
import sys, os, json, re, glob, collections
import yaml

APP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/miha/rounds/T25/app'
OUT = os.path.dirname(os.path.abspath(__file__))

def val(p, k):
    v = p.get(k)
    if v is None:
        return None
    s = str(v).strip()
    if s.startswith('='):
        s = s[1:].strip()
    return s

def walk(children, ecran, parent=None, galerie=None, prof=0):
    for ch in children or []:
        for nom, d in ch.items():
            ctl = d.get('Control', '')
            p = d.get('Properties', {}) or {}
            yield dict(ecran=ecran, nom=nom, type=ctl.split('@')[0], parent=parent,
                       galerie=galerie, props=p, prof=prof)
            g = nom if ctl.startswith('Gallery') else galerie
            yield from walk(d.get('Children'), ecran, nom, g, prof + 1)

def ctrls():
    for f in sorted(glob.glob(os.path.join(APP, 'screens', '*.yaml'))):
        y = yaml.safe_load(open(f, encoding='utf-8'))
        for ecran, sd in y['Screens'].items():
            yield from walk(sd.get('Children'), ecran)

TRIVIAL = {'', 'false', 'true'}
def onselect_reel(p):
    v = val(p, 'OnSelect')
    return v is not None and v not in TRIVIAL

def tabindex(p):
    v = val(p, 'TabIndex')
    if v is None:
        return None
    try:
        return float(v)
    except ValueError:
        return v  # formule

def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None

if __name__ == '__main__':
    L = list(ctrls())
    for c in L:
        p = c['props']
        c['onselect'] = onselect_reel(p)
        c['tab'] = tabindex(p)
        c['al'] = val(p, 'AccessibleLabel')
        c['fbt'] = val(p, 'FocusedBorderThickness')
        c['visible'] = val(p, 'Visible')
        c['saisie'] = c['type'] in ('Classic/TextInput', 'Classic/DropDown')
        c['interactif'] = c['onselect'] or c['saisie'] or c['type'] == 'Gallery'
        for k in ('X', 'Y', 'Width', 'Height', 'Fill', 'Color', 'Text', 'Role', 'Live', 'DisplayMode'):
            c[k] = val(p, k)
    json.dump([{k: v for k, v in c.items() if k != 'props'} for c in L],
              open(os.path.join(OUT, 'inventaire_a11y.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('contrôles :', len(L))
    print(collections.Counter(c['type'] for c in L))
