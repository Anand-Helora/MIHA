"""Vérifications avant collage dans Studio (leçons de la nuit du 10/12/2026) sur des écrans YAML et un App.Formulas.
Usage : python3 tools/verif_studio.py v10/screens/Scr_Proj*.yaml v10/App.Formulas.en.pfx
Version 2 (T23, équipe C, rounds/T23/C/verif_studio_v2.py, copie de tools/verif_studio.py du 10/12 03 h 43) : en plus, une
propriété qui commence par « == » est refusée (demande de B, T23 tour 4 : la formule collée commencerait par « = », refusée
par Studio). Tout le reste est inchangé, messages compris."""
import sys, re, yaml

def props(enfants, chemin=()):
    for c in enfants or []:
        for n, v in c.items():
            yield chemin + (n,), v
            yield from props(v.get('Children'), chemin + (n,))

def verifie_formule(t, ou, err, focusables):
    for m in re.finditer(r'\bChar\((\d+)\)', t):
        if not 1 <= int(m.group(1)) <= 255: err.append(f'{ou} : Char({m.group(1)}) hors 1..255 (UniChar)')
    for m in re.finditer(r'Ungroup\(', t):
        i, d, q = m.end(), 1, False
        while d and i < len(t):
            ch = t[i]
            if ch == '"': q = not q
            elif not q:
                d += ch == '('; d -= ch == ')'
            i += 1
        if t[i - 4:i - 1].endswith('"') or re.search(r',\s*"[^"]*"\)$', t[m.start():i]):
            err.append(f'{ou} : Ungroup avec une chaîne (identificateur attendu)')
    for m in re.finditer(r'SetFocus\(([A-Za-z_][A-Za-z0-9_]*)\)', t):
        if focusables is not None and m.group(1) in focusables and not focusables[m.group(1)]:
            err.append(f'{ou} : SetFocus({m.group(1)}) sur un contrôle non focalisable')

def main(fichiers):
    err = []
    ctl_type = {}
    ecrans = []
    for f in fichiers:
        if f.endswith('.yaml'):
            d = yaml.safe_load(open(f, encoding='utf-8'))
            ecrans.append((f, d))
            for nom, e in d['Screens'].items():
                for ch, v in props(e.get('Children')):
                    ctl_type[ch[-1]] = v.get('Control', '')
    focusables = {n: not t.startswith(('Rectangle@', 'Label@', 'Image@', 'Gallery@', 'Group')) for n, t in ctl_type.items()}
    for f, d in ecrans:
        for nom, e in d['Screens'].items():
            for k, v in (e.get('Properties') or {}).items():
                if not str(v).startswith('='): err.append(f'{nom}.{k} : sans « = »')
                elif str(v).startswith('=='): err.append(f'{nom}.{k} : commence par « == »')
                verifie_formule(str(v), f'{nom}.{k}', err, focusables)
            for ch, v in props(e.get('Children')):
                for k, val in (v.get('Properties') or {}).items():
                    if not str(val).startswith('='): err.append(f'{ch[-1]}.{k} : sans « = »')
                    elif str(val).startswith('=='): err.append(f'{ch[-1]}.{k} : commence par « == »')
                    verifie_formule(str(val), f'{ch[-1]}.{k}', err, focusables)
                if v.get('Control', '').startswith('Gallery'):
                    kids = [(list(x)[0], list(x.values())[0]) for x in v.get('Children') or []]
                    clic = [i for i, (n, c) in enumerate(kids) if 'OnSelect' in (c.get('Properties') or {})
                            and str(c['Properties']['OnSelect']).strip() != '=false' and c.get('Control', '').startswith('Rectangle')]
                    for i in clic:
                        w = str(kids[i][1]['Properties'].get('Width', ''))
                        pleine = 'TemplateWidth' in w or (re.fullmatch(r'=\d+', w) and int(w[1:]) >= 300)
                        def boite(c):
                            q = c.get('Properties') or {}
                            try:
                                x, y, w2, h = (float(str(q[k])[1:]) for k in ('X', 'Y', 'Width', 'Height'))
                                return x, y, x + w2, y + h
                            except Exception:
                                return None
                        b0 = boite(kids[i][1])
                        def recouvre(c):
                            b = boite(c)
                            return b is None or b0 is None or not (b[0] >= b0[2] or b[2] <= b0[0] or b[1] >= b0[3] or b[3] <= b0[1])
                        apres = [n for n, c in kids[i + 1:] if 'OnSelect' not in (c.get('Properties') or {}) and recouvre(c)]
                        if pleine and apres:
                            err.append(f'{ch[-1]} : rectangle de ligne {kids[i][0]} sous {len(apres)} décor(s) ({", ".join(apres[:3])}…)')
    for f in fichiers:
        if f.endswith('.pfx'):
            verifie_formule(open(f, encoding='utf-8').read(), f.split('/')[-1], err, focusables)
    for e in err: print(' -', e)
    print('verif_studio :', 'OK' if not err else f'{len(err)} écart(s)')
    return not err

if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) else 1)
