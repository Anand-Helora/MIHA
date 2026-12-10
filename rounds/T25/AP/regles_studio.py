#!/usr/bin/env python3
"""T25 AP : reproduit les trois règles d'accessibilité du vérificateur de Studio (comptes vérifiés contre le relevé du 10/12)
et sépare vrais défauts / bruit, par écran et par type. Lit inventaire_a11y.json (lancer inventaire_a11y.py avant).
Règles reconstituées (comptes du relevé retrouvés à l'unité, voir CONSTATS.md) :
  TAQUET   : Label, Rectangle, Image, Gallery dont TabIndex est absent (= -1) ou une constante < 0 ; Visible = false (constante)
             les exclut hors modèle de galerie ; TabIndex calculé non signalé. Saisies (TextInput, DropDown) : 0 par défaut.
  FOCUS    : Label dont FocusedBorderThickness vaut 0 (défaut des étiquettes), Visible différent de false hors galerie.
  ETIQUETTE: Image et Rectangle dont AccessibleLabel est absent ou "".
  ORDRE    : contrôle dont TabIndex > 0 (conseil)."""
import json, os, re, collections, sys
ICI = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(ICI, 'inventaire_a11y.json'), encoding='utf-8'))

def tabv(c):
    return c['tab'] if isinstance(c['tab'], float) else (None if c['tab'] is None else 'formule')

def num(v):
    try:
        return float(eval(v, {}, {})) if v and re.fullmatch(r'[\d\s+\-*/().]+', v) else None
    except Exception:
        return None

def taquet(c):
    if c['type'] not in ('Label', 'Rectangle', 'Image', 'Gallery'):
        return False
    if c['visible'] == 'false' and not c['galerie']:
        return False          # Visible = false (constante) hors modèle de galerie : ignoré par Studio
    t = tabv(c)
    if t == 'formule':
        return False          # TabIndex calculé : non signalé (ele_lblDetV)
    return not (isinstance(t, float) and t >= 0)

def focus(c):
    return c['type'] == 'Label' and c['fbt'] in (None, '0') and not (c['visible'] == 'false' and not c['galerie'])

def etiquette(c):
    return c['type'] in ('Image', 'Rectangle') and c['al'] in (None, '""')

def ordre(c):
    t = tabv(c)
    return isinstance(t, float) and t > 0

def focalisable(c):
    t = tabv(c)
    if c['type'] in ('Classic/TextInput', 'Classic/DropDown'):
        return t is None or (isinstance(t, float) and t >= 0)
    return isinstance(t, float) and t >= 0

def technique(c):  # étiquettes 1 x 1 cibles de Select()
    return c['type'] == 'Label' and c['onselect'] and c['Width'] == '1' and c['Height'] == '1'

def voile(c):      # fond d'écran cliquable qui ferme un panneau (TabIndex -1 voulu)
    return c['onselect'] and tabv(c) == -1.0 and (num(c['Width']) or 0) >= 1000

ecrans = sorted({c['ecran'] for c in L})
R = collections.OrderedDict()
for e in ecrans:
    C = [c for c in L if c['ecran'] == e]
    d = collections.OrderedDict()
    d['controles'] = len(C)
    d['hors_galerie'] = sum(1 for c in C if not c['galerie'])
    d['TAQUET'] = sum(map(taquet, C))
    d['FOCUS'] = sum(map(focus, C))
    d['ETIQUETTE'] = sum(map(etiquette, C))
    d['ORDRE'] = sum(map(ordre, C))
    inter = [c for c in C if c['interactif'] and c['type'] != 'Gallery']
    d['interactifs'] = len(inter)
    # vrais défauts
    d['def_sans_tab'] = [c['nom'] for c in inter if not focalisable(c) and not technique(c) and not voile(c)
                         and not (c['type'] == 'Label' and c['galerie'] and tabv(c) == -1.0)]
    d['def_focus_invisible'] = [c['nom'] for c in inter if focalisable(c) and c['type'] == 'Label' and c['fbt'] in (None, '0')]
    d['def_focus_reel'] = [c['nom'] for c in C if c['onselect'] and c['type'] in ('Label', 'Image') and c['fbt'] in (None, '0')
                           and (focalisable(c) or tabv(c) == 'formule')]
    d['def_sans_nom'] = [c['nom'] for c in inter if c['type'] in ('Image', 'Rectangle') and c['al'] in (None, '""') and not voile(c)]
    d['techniques_1x1'] = [c['nom'] for c in C if technique(c)]
    d['voiles'] = [c['nom'] for c in C if voile(c)]
    d['doublons_clic_lbl'] = [c['nom'] for c in C if c['type'] == 'Label' and c['onselect'] and c['galerie'] and tabv(c) == -1.0]
    # bruit
    d['bruit_TAQUET_statique'] = sum(1 for c in C if taquet(c) and not c['interactif'])
    d['bruit_ETIQUETTE_decor'] = sum(1 for c in C if etiquette(c) and not c['interactif'])
    d['bruit_FOCUS_statique'] = sum(1 for c in C if focus(c) and not focalisable(c))
    # coût d'un TabIndex 0 partout : arrêts de tabulation (modèle de galerie compté une fois)
    d['arrets_actuels'] = sum(1 for c in C if focalisable(c) and c['visible'] != 'false')
    d['arrets_si_tab0_partout'] = d['arrets_actuels'] + d['TAQUET']
    R[e] = d

tot = collections.Counter()
for e, d in R.items():
    for k, v in d.items():
        tot[k] += len(v) if isinstance(v, list) else v
json.dump({'ecrans': R, 'total': tot}, open(os.path.join(ICI, 'regles_studio.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cols = ['controles', 'hors_galerie', 'TAQUET', 'FOCUS', 'ETIQUETTE', 'ORDRE', 'interactifs', 'def_sans_tab', 'def_focus_invisible', 'def_focus_reel', 'def_sans_nom',
        'techniques_1x1', 'bruit_TAQUET_statique', 'bruit_ETIQUETTE_decor', 'arrets_actuels', 'arrets_si_tab0_partout']
print('| écran | ' + ' | '.join(cols) + ' |')
print('|' + '---|' * (len(cols) + 1))
for e, d in R.items():
    print(f'| {e} | ' + ' | '.join(str(len(d[k]) if isinstance(d[k], list) else d[k]) for k in cols) + ' |')
print('| **total** | ' + ' | '.join(str(tot[k]) for k in cols) + ' |')
if '-v' in sys.argv:
    for e, d in R.items():
        for k in ('def_sans_tab', 'def_focus_invisible', 'def_sans_nom', 'techniques_1x1', 'voiles', 'doublons_clic_lbl'):
            if d[k]:
                print(e, k, d[k])
