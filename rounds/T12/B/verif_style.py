"""Table B, T12 : recette de style et de code, en lecture seule, sur les YAML générés (v4/screens).
Usage : python3 -I rounds/T12/B/verif_style.py [dossier_des_ecrans]
Ne modifie rien. Chaque règle renvoie des constats « Écran.contrôle.propriété : détail »."""
import os, re, sys, collections
import yaml

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/norah/v4/screens'
COULEURS = ('Fill', 'Color', 'BorderColor', 'HoverFill', 'PressedFill', 'HoverColor', 'FocusedBorderColor',
            'HoverBorderColor', 'ChevronFill', 'ChevronBackground', 'SelectionFill')
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿]')


def parcourir(enfants, ecran, chemin, acc):
    for item in enfants or []:
        for nom, ctl in item.items():
            acc.append((ecran, nom, ctl.get('Control', ''), ctl.get('Properties', {}) or {}, chemin))
            parcourir(ctl.get('Children'), ecran, chemin + [nom], acc)


def charger():
    tous = []
    for f in sorted(os.listdir(DOSSIER)):
        if not f.endswith('.yaml'):
            continue
        doc = yaml.safe_load(open(os.path.join(DOSSIER, f), encoding='utf-8'))
        for ecran, spec in doc['Screens'].items():
            parcourir(spec.get('Children'), ecran, [], tous)
    return tous


def main():
    ctl = charger()
    out = collections.defaultdict(list)
    par_ecran = collections.Counter(e for e, *_ in ctl)
    for e, n in par_ecran.items():
        if n > 80:
            out['R1 plus de 80 contrôles'].append(f'{e} : {n}')
    noms = collections.Counter(n for _, n, *_ in ctl)
    out['R8 noms en double'] = [n for n, k in noms.items() if k > 1]
    for e, n, c, p, chemin in ctl:
        cache = p.get('Width') == '=1' and p.get('Height') == '=1'
        s = p.get('Size')
        if s and not cache:
            try:
                v = float(str(s).lstrip('='))
                if v < 11:
                    out[f'R2 taille {v:g} (< 11, minimum de la charte C.3)'].append(f'{e}.{n}')
            except ValueError:
                pass
        if e != 'Scr_Garde':
            for k in COULEURS:
                v = str(p.get(k, ''))
                if ('ColorValue("#' in v or re.search(r'RGBA\(\s*\d', v)) and 'gSombre' not in v:
                    out['R3 couleur en dur hors gPal'].append(f'{e}.{n}.{k}')
        if 'OnSelect' in p and (c.startswith('Image@') or c.startswith('Rectangle@')) and 'AccessibleLabel' not in p:
            out['R4 cible cliquable sans AccessibleLabel'].append(f'{e}.{n}')
        if 'OnSelect' in p and c.startswith('Label@') and not cache:
            out['R5 libellé cliquable (pas de rôle bouton)'].append(f'{e}.{n}')
        for k, v in p.items():
            v = str(v)
            if re.search(r'Len\(.*\)\s*\*\s*8\.4', v):
                out['R6 largeur estimée Len * 8,4'].append(f'{e}.{n}.{k}')
            code = re.sub(r'"(?:[^"]|"")*"', '""', v)  # retire les chaînes : seules les divisions du code comptent
            for m in re.finditer(r'/\s*(?!Max\()([A-Za-z_(][\w.]*)', code):
                out['R7 division par une variable sans garde Max(…, 1)'].append(f'{e}.{n}.{k} : …{code[max(0, m.start() - 25):m.end()]}')
            if EMOJI.search(v):
                out['R9 emoji'].append(f'{e}.{n}.{k}')
            if k.startswith('Radius') and c.startswith('Rectangle@'):
                out['R11 Radius sur Rectangle (refusé au collage)'].append(f'{e}.{n}')
        if 'OnSelect' in p and not cache and str(p.get('TabIndex', '')) not in ('=0',):
            out['R12 cible cliquable hors tabulation'].append(f'{e}.{n} (TabIndex {p.get("TabIndex", "absent")})')
        if c.startswith('Label@') and 'Font' not in p and not cache:
            out['R10 police non précisée'].append(f'{e}.{n}')
    titres = collections.Counter(e for e, n, c, p, _ in ctl if 'Heading1' in str(p.get('Role', '')))
    for e in par_ecran:
        if titres[e] != 1:
            out['R13 titre Heading1 absent ou multiple'].append(f'{e} : {titres[e]}')
    print('Contrôles par écran :', dict(par_ecran))
    for r in sorted(out):
        if out[r]:
            liste = out[r]
            print(f'\n{r} ({len(liste)})')
            for x in liste[:40]:
                print('  -', x)
            if len(liste) > 40:
                print(f'  … et {len(liste) - 40} autres')


if __name__ == '__main__':
    main()
