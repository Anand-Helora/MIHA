#!/usr/bin/env python3
"""T25 AP : contrastes texte/fond réellement utilisés (étiquettes et zones de saisie) dans PalClair et PalSombre.
Fond retenu pour une étiquette : son Fill s'il est opaque ; sinon le dernier contrôle opaque posé AVANT elle (dessous)
dans le même parent ou un parent, dont le cadre numérique contient le centre de l'étiquette ; sinon le Fill du modèle
de galerie ; sinon le Fill de l'écran. Les couleurs If(...) sont dépliées (chaque jeton gPal possible est testé).
Usage : python3 contrastes.py [dossier_app] -> contrastes.json + tableau."""
import sys, os, re, glob, json, collections
import yaml

APP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/miha/rounds/T25/app'
OUT = os.path.dirname(os.path.abspath(__file__))
FX = open(os.path.join(APP, 'App.Formulas.en.pfx'), encoding='utf-8').read()

def palette(nom):
    bloc = FX.split(f'\n{nom} = {{', 1)[1].split('\n};', 1)[0]
    P = {}
    for k, hx in re.findall(r'^\s*(\w+): ColorValue\("(#[0-9A-Fa-f]{6})"\)', bloc, re.M):
        P[k] = hx.upper()
    for k, r, g, b, a in re.findall(r'^\s*(\w+): RGBA\((\d+), (\d+), (\d+), ([\d.]+)\)', bloc, re.M):
        P[k] = (int(r), int(g), int(b), float(a))
    return P

PAL = {'clair': palette('PalClair'), 'sombre': palette('PalSombre')}

def rgb(hx):
    hx = hx.lstrip('#'); return tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4))

def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def couleurs(expr, pal):
    """Toutes les couleurs que peut prendre l'expression, sous forme de (jeton, (r,g,b,a))."""
    if expr is None:
        return []
    out = []
    for tok in re.findall(r'gPal\.(\w+)', expr):
        v = PAL[pal].get(tok)
        if isinstance(v, str):
            out.append(('gPal.' + tok, rgb(v) + (1.0,)))
        elif isinstance(v, tuple):
            out.append(('gPal.' + tok, v))
    for hx in re.findall(r'ColorValue\("(#[0-9A-Fa-f]{6})"\)', expr):
        out.append((hx.upper(), rgb(hx) + (1.0,)))
    for r, g, b, a in re.findall(r'RGBA\((\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)', expr):
        out.append((f'RGBA({r},{g},{b},{a})', (int(r), int(g), int(b), float(a))))
    return out

def opaque(expr, pal):
    cs = couleurs(expr, pal)
    return [c for c in cs if c[1][3] >= 0.99]

def num(v):
    if v is None:
        return None
    s = str(v).strip().lstrip('=').strip()
    if re.fullmatch(r'[\d\s+\-*/().]+', s):
        try:
            return float(eval(s, {}, {}))
        except Exception:
            return None
    return None

def props(d):
    return d.get('Properties', {}) or {}

def boite(p, souple=False):
    x, y, w, h = (num(p.get(k)) for k in ('X', 'Y', 'Width', 'Height'))
    if None in (y, h) or (not souple and None in (x, w)):
        return None
    return (x, y, w, h)

def contient(b, pt):
    x, y, w, h = b
    okx = pt[0] is None or x <= pt[0] <= x + w
    return okx and y <= pt[1] <= y + h

def fond_sous(freres, idx, pt, pal):
    """Dernier frère opaque avant idx dont la boîte contient pt."""
    for j in range(idx - 1, -1, -1):
        (n, d), = freres[j].items()
        p = props(d)
        t = d.get('Control', '')
        if not (t.startswith('Rectangle') or t.startswith('Label') or t.startswith('Gallery')):
            continue
        if str(p.get('Visible', '=true')).strip() == '=false':
            continue
        b = boite(p)
        if b and contient(b, pt):
            f = opaque(p.get('Fill'), pal)
            if f:
                return n, p.get('Fill')
    return None

RES = []

def parcourt(freres, ecran, pile, pal, ecran_fill):
    for i, it in enumerate(freres or []):
        (n, d), = it.items()
        p = props(d)
        t = d.get('Control', '').split('@')[0]
        if t in ('Label', 'Classic/TextInput', 'Classic/DropDown'):
            b = boite(p, souple=True)
            pt = ((b[0] + b[2] / 2) if None not in (b[0], b[2]) else None, b[1] + b[3] / 2) if b else None
            fond = None
            if opaque(p.get('Fill'), pal):
                fond = (n + '.Fill', p.get('Fill'))
            if not fond and pt:
                r = fond_sous(freres, i, pt, pal)
                if r:
                    fond = (r[0] + '.Fill', r[1])
            if not fond:
                for (pn, pfill, pfreres, pidx, ppt) in reversed(pile):
                    if pfill:
                        fond = (pn, pfill); break
                    if ppt:
                        r = fond_sous(pfreres, pidx, ppt, pal)
                        if r:
                            fond = (r[0] + '.Fill', r[1]); break
            if not fond:
                fond = (ecran + '.Fill', ecran_fill)
            cc, ff = couleurs(p.get('Color'), pal), opaque(fond[1], pal) or []
            # Color et Fill sur la même condition If(c, a, b) : on apparie branche à branche
            meme = fond[0] == n + '.Fill' and len(cc) == len(ff) > 1 and \
                str(p.get('Color')).split(',')[0] == str(p.get('Fill')).split(',')[0]
            paires = list(zip(cc, ff)) if meme else [(x, y) for x in cc for y in ff]
            for (jt, c), (bj, bc) in paires:
                if True:
                    if c[3] < 0.99:
                        continue
                    taille = num(p.get('Size')) or 13
                    gras = 'Bold' in str(p.get('FontWeight', '')) or 'Semibold' in str(p.get('FontWeight', ''))
                    RES.append(dict(ecran=ecran, ctl=n, type=t, pal=pal, texte=jt, fond=bj, via=fond[0],
                                    ratio=round(ratio(c[:3], bc[:3]), 2), taille=taille, gras=gras,
                                    visible=str(p.get('Visible', '=true'))[:60]))
        enf = d.get('Children')
        if enf:
            b = boite(p)
            pfill = None
            if t == 'Gallery':
                pfill = next((p.get(k) for k in ('TemplateFill', 'Fill') if opaque(p.get(k), pal)), None)
                pfill = (n + '.Fill', pfill) if pfill else None
            pt = (b[0] + b[2] / 2, b[1] + 10) if b else None
            pile.append((pfill[0] if pfill else None, pfill[1] if pfill else None, freres, i, pt))
            parcourt(enf, ecran, pile, pal, ecran_fill)
            pile.pop()

if __name__ == '__main__':
    for f in sorted(glob.glob(os.path.join(APP, 'screens', '*.yaml'))):
        y = yaml.safe_load(open(f, encoding='utf-8'))
        for ecran, sd in y['Screens'].items():
            for pal in ('clair', 'sombre'):
                parcourt(sd.get('Children'), ecran, [], pal, props(sd).get('Fill', '=gPal.Fond'))
    json.dump(RES, open(os.path.join(OUT, 'contrastes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    paires = collections.defaultdict(list)
    for r in RES:
        paires[(r['pal'], r['texte'], r['fond'], r['ratio'])].append(r)
    print(f"{'palette':7} {'texte':22} {'fond':22} {'ratio':>6} {'nb':>4}  exemples")
    for (pal, tx, fd, ra), v in sorted(paires.items(), key=lambda kv: kv[0][3]):
        flag = 'ECHEC' if ra < 4.5 else ''
        ex = ', '.join(sorted({r['ctl'] for r in v})[:4])
        print(f"{pal:7} {tx:22} {fd:22} {ra:6.2f} {len(v):4}  {flag} {ex}")
