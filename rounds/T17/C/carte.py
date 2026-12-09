"""T17, table C : simplification de la carte GPT pour Power Apps.
Lit rounds/T17/data/carte_gpt.svg (lecture seule), écrit dans rounds/T17/C/ :
  carte_simplifiee.json (fond fusionné + 6 communes à projets + positions des sites), carte_mesures.txt,
  CarteProjetsSvg.fr.pfx (formules nommées et fonction Power Fx, syntaxe FR).
Usage : python3 rounds/T17/C/carte.py"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
SRC = open(os.path.join(DATA, 'carte_gpt.svg'), encoding='utf-8').read()
POS = json.load(open(os.path.join(DATA, 'positions.json'), encoding='utf-8'))
EPS = float(sys.argv[1]) if len(sys.argv) > 1 else 1.1   # tolérance Douglas-Peucker, en px de la vue 720 x 430


def anneaux(d):
    out, cur = [], []
    for cmd, x, y in re.findall(r'([MLZ])\s*(?:(-?[\d.]+),(-?[\d.]+))?', d):
        if cmd == 'M':
            if cur: out.append(cur)
            cur = [(float(x), float(y))]
        elif cmd == 'L':
            cur.append((float(x), float(y)))
        elif cmd == 'Z':
            if cur: out.append(cur)
            cur = []
    if cur: out.append(cur)
    return out


def dp(pts, eps):
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** .5
    best, bi = -1, 0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        dd = abs(dy * px - dx * py + x2 * y1 - y2 * x1) / n if n else ((px - x1) ** 2 + (py - y1) ** 2) ** .5
        if dd > best: best, bi = dd, i
    if best <= eps: return [pts[0], pts[-1]]
    return dp(pts[:bi + 1], eps)[:-1] + dp(pts[bi:], eps)


def simp(ring, eps):
    # anneau fermé : on coupe au point le plus éloigné du premier pour garder la forme
    if ring[0] == ring[-1]: ring = ring[:-1]
    if len(ring) < 4: return ring
    far = max(range(len(ring)), key=lambda i: (ring[i][0] - ring[0][0]) ** 2 + (ring[i][1] - ring[0][1]) ** 2)
    a = dp(ring[:far + 1], eps)
    b = dp(ring[far:] + [ring[0]], eps)
    r = a[:-1] + b[:-1]
    q = []
    for x, y in r:
        p = (round(x), round(y))
        if not q or q[-1] != p: q.append(p)
    return q


def code(ring):
    """Chemin relatif entier : M x y puis l dx dy ... z (le plus court que Power Fx et le SVG acceptent)."""
    if len(ring) < 3: return ''
    s = f'M{ring[0][0]} {ring[0][1]}l'
    px, py = ring[0]
    parts = []
    for x, y in ring[1:]:
        dx, dy = x - px, y - py
        parts.append(f'{dx}' + (f' {dy}' if dy < 0 else f' {dy}'))
        px, py = x, y
    # séparateurs minimaux : un signe moins sert de séparateur
    t = ''
    for p in parts:
        a, b = p.split(' ')
        seg = a + (b if b.startswith('-') else ' ' + b)
        t += (seg if (seg.startswith('-') or not t) else ' ' + seg)
    return s + t + 'z'


def dedans(ring):
    xs = [p[0] for p in ring]; ys = [p[1] for p in ring]
    return max(xs) > 0 and min(xs) < 720 and max(ys) > 0 and min(ys) < 430


def contient(ring, x, y):
    c = False
    for i in range(len(ring)):
        (x1, y1), (x2, y2) = ring[i], ring[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c


paths = re.findall(r'<path fill="(#[0-9a-f]{6})" fill-rule="evenodd" d="([^"]*)"', SRC)
fond, communes, brut = [], {}, 0
for fill, d in paths:
    brut += len(d)
    rs = [r for r in anneaux(d) if dedans(r)]
    if not rs: continue
    proj = fill in ('#215553', '#454861')
    sd = ''.join(code(simp(r, EPS)) for r in rs)
    if proj:
        ville = next(v for v, (x, y) in POS.items() if v != 'Nimy' and contient(rs[0], x, y))
        communes[ville] = {'Bassin': 'Est' if fill == '#215553' else 'Ouest', 'd': sd}
    else:
        fond.append(sd)
fond_d = ''.join(fond)

# Sites sur la carte : une bulle par hôpital (Mons : Kennedy et Constantinople séparés, positions schématiques dans la commune)
SITES = [  # Site, Ville, x, y (centre de bulle), côté du libellé
    ('CHJ', 'La Louvière', 405, 292, 'd', 'Est'), ('KEN', 'Mons', 232, 300, 'g', 'Ouest'), ('CON', 'Mons', 262, 320, 'd', 'Ouest'),
    ('LNI', 'Nimy', 246, 270, 'd', 'Ouest'), ('CHW', 'Boussu', 136, 339, 'g', 'Ouest'), ('CHL', 'Lobbes', 458, 396, 'd', 'Est'),
    ('CHN', 'Nivelles', 503, 164, 'd', 'Est'), ('CHT', 'Tubize', 415, 53, 'd', 'Est')]

json.dump({'eps': EPS, 'fond': fond_d, 'communes': communes,
           'sites': [dict(zip(('Site', 'Ville', 'x', 'y', 'cote', 'Bassin'), s)) for s in SITES]},
          open(os.path.join(ICI, 'carte_simplifiee.json'), 'w', encoding='utf-8'), ensure_ascii=False)

# ------------------------------------------------------------------ Power Fx (syntaxe FR : ; et ;;)
def fx(s): return '"' + s.replace('"', '""') + '"'

com_tab = 'CommunesProjets = Table(\n  ' + ';\n  '.join(
    '{Ville: %s; Bassin: %s; d: %s}' % (fx(v), fx(c['Bassin']), fx(c['d'])) for v, c in communes.items()) + '\n);;'
sites_tab = 'SitesCarte = Table(\n  ' + ';\n  '.join(
    '{Site: %s; Ville: %s; Bassin: %s; x: %d; y: %d; g: %s}' % (fx(s), fx(v), fx(b), x, y, 'true' if c == 'g' else 'false') for s, v, x, y, c, b in SITES) + '\n);;'
fonc = r"""// Carte du module Projets (table C, T17). Deux couches superposées, même X/Y/Width/Height (720 x 430) :
//  1. imgCarteFond   Image = If(gSombre; CarteFondSombre; CarteFondClair)   -> constante, encodée une seule fois (formule nommée en cache)
//  2. imgCarteProj   Image = CarteProjetsSvg(colCarteN; gProj.Site; gProj.Ville; gSombre)   -> ne contient que 6 communes et 8 bulles
TCarte := Type([{Site: Text; N: Number}]);;
CarteFondD = %s;;
CarteFondSombre = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 720 430'><rect width='720' height='430' fill='#122326'/><path d='" & CarteFondD & "' fill='#1A3034' stroke='#2C4448' stroke-width='.8' stroke-linejoin='round'/></svg>");;
CarteFondClair = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 720 430'><rect width='720' height='430' fill='#EEF3F3'/><path d='" & CarteFondD & "' fill='#DDE6E7' stroke='#FFFFFF' stroke-width='.8' stroke-linejoin='round'/></svg>");;
%s
%s
CarteProjetsSvg(t: TCarte; selSite: Text; selVille: Text; sombre: Boolean): Text =
  With({bo: If(sombre; "#2C4448"; "#FFFFFF"); ce: If(sombre; "#1F5A57"; "#BFE3E0"); co: If(sombre; "#2E4A66"; "#C9D8EC");
        be: If(sombre; "#2BB5AF"; "#007A75"); bw: If(sombre; "#8FB3E0"; "#3F6FA8");
        tx: If(sombre; "#E4EEEE"; "#0F2A2F"); ch: If(sombre; "#E39A4B"; "#B8610F"); su: If(sombre; "#0E1B1D"; "#FFFFFF")};
  "data:image/svg+xml;utf8," & EncodeUrl(
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 720 430' font-family='Segoe UI' font-size='12' stroke-linejoin='round'>" &
    Concat(CommunesProjets; "<path d='" & d & "' fill='" & If(Bassin = "Est"; ce; co) & "' fill-opacity='" &
      If(IsBlank(selVille) || Ville = selVille; "1"; ".45") & "' stroke='" & If(Ville = selVille; ch; bo) & "' stroke-width='" &
      If(Ville = selVille; "2"; ".8") & "'/>") &
    Concat(SitesCarte As c;
      With({n: Coalesce(LookUp(t; Site = c.Site; N); 0); s: c.Site = selSite};
        If(n = 0; "";
          With({r: Round(9 + 2,2 * Sqrt(n); 0)};
            "<circle cx='" & c.x & "' cy='" & c.y & "' r='" & r & "' fill='" & If(c.Bassin = "Est"; be; bw) &
            "' fill-opacity='" & If(IsBlank(selSite) || s; "1"; ".5") & "' stroke='" & If(s; ch; su) & "' stroke-width='" & If(s; "3"; "1.5") & "'/>" &
            "<text x='" & c.x & "' y='" & (c.y + 4) & "' text-anchor='middle' font-weight='700' fill='" & su & "'>" & n & "</text>" &
            "<text x='" & If(c.g; c.x - r - 5; c.x + r + 5) & "' y='" & (c.y + 4) & "' text-anchor='" & If(c.g; "end"; "start") &
            "' font-weight='600' fill='" & tx & "'>" & c.Site & "</text>"))));
      "") &
    "</svg>"));;""" % (fx(fond_d), com_tab, sites_tab)
open(os.path.join(ICI, 'CarteProjetsSvg.fr.pfx'), 'w', encoding='utf-8').write(fonc + '\n')

pts_brut = len(re.findall(r'[\d.]+,[\d.]+', ''.join(d for _, d in paths)))
pts = len(re.findall(r'[lM]', fond_d)) + sum(len(c['d']) for c in communes.values()) // 6
com_len = sum(len(c['d']) for c in communes.values())
mes = (f'tolérance {EPS} px ; source : {len(paths)} communes, {len(SRC)} octets de SVG, {brut} octets de tracés\n'
       f'fond fusionné (communes sans projet, un seul <path>) : {len(fond_d.encode())} octets\n'
       f'6 communes à projets : {com_len} octets\n'
       f'fichier CarteProjetsSvg.fr.pfx complet : {len(fonc.encode())} octets\n')
open(os.path.join(ICI, 'carte_mesures.txt'), 'w', encoding='utf-8').write(mes)
print(mes)
