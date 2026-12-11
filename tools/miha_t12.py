"""MIHA, T12 (8 décembre 2026, soir) : remarques d'Anand, arbitrage rounds/T12/ARBITRAGE.md.
Complète tools/miha.py : socle (emblèmes, géométrie de la coupe, recherche), en-tête, menu, dialogue,
garde, sites, coupe, étage, fiche du local (Scr_Local), changement d'utilisation (Scr_Utilisation).
Sortie : v4/App.Formulas.*.pfx et v4/screens/*.yaml.  Usage : python3 tools/miha_t12.py"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import miha
from miha import (C, fx_str, urlsvg, lbl, img, rect, bouton, emit_screen, statut, W, H, FONT, OUT, ROOT,
                  METIER, POLE_NOM, SITE_NOM)
from fx_fr import to_fr

# ---------------------------------------------------------------- palettes : jetons ajoutés
# T25 AP-4 : ChaudTexte = orange du texte (sombre identique à Chaud ; clair #A4520B, 5,1:1 au moins sur les fonds clairs)
miha.EXTRA_SOMBRE.update({'SurAccent': '#0E1B1D', 'ChaudSurMarque': '#E39A4B', 'Barre': '#2C8A85', 'ChaudTexte': '#E39A4B'})
# T25 AP-2 : SurAccent clair blanc (texte des boutons verts : 2,90:1 -> 5,20:1)
miha.EXTRA_CLAIR.update({'SurAccent': '#FFFFFF', 'ChaudSurMarque': '#E39A4B', 'Barre': '#009E99', 'ChaudTexte': '#A4520B'})
miha.VOILES['clair']['Scrim'] = (4, 20, 22, 0.6)
miha.VOILES['sombre']['Scrim'] = (2, 10, 12, 0.7)

# ---------------------------------------------------------------- emblèmes des métiers (table B, A1)
EMBLEMES = [
    ('locaux', 'Locaux', 'M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
    ('incendie', 'Sécurité incendie', 'M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'),
    ('entretien', 'Entretien', 'M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11', 'M5 3v4M3 5h4'),
    ('maintenance', 'Maintenance', 'M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z',
     'M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'),
    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),
    ('projets', 'Projets', 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z'),
]
# T20 : orbite de la garde, un nœud par emblème de -75° à +75° par pas de 30° (Projets en dernier, en 943, 658)
A0, PAS = -75, 30
EMB = {k: (t, d, a) for k, t, d, a in EMBLEMES}


# ---------------------------------------------------------------- page de garde (composition de la table B, animée)
def garde_svg():
    cx, cy, R = 869, 383, 285
    F = "font-family='Segoe UI, system-ui, sans-serif'"
    css = ('<style>'
           '.o{transform-box:fill-box;transform-origin:center;animation:sc 1s cubic-bezier(.2,.7,.3,1) .1s 1 both}'
           '.r{transform-box:fill-box;transform-origin:left;animation:rx .45s cubic-bezier(.2,.7,.3,1) .1s 1 both}'
           '.t1{animation:up .6s cubic-bezier(.2,.7,.3,1) .2s 1 both}.t2{animation:up .6s cubic-bezier(.2,.7,.3,1) .35s 1 both}'
           '.t3{animation:up .6s cubic-bezier(.2,.7,.3,1) .5s 1 both}.t4{animation:up .5s cubic-bezier(.2,.7,.3,1) .65s 1 both}'
           '.s{transform-box:fill-box;transform-origin:center;animation:sc .6s cubic-bezier(.3,1.4,.5,1) .5s 1 both}'
           '.d{transform-box:fill-box;transform-origin:center;animation:tr 2.4s cubic-bezier(.3,0,.2,1) .6s 1 both}'
           '.l{animation:fa .5s ease-out 1 both}.b{transform-box:fill-box;transform-origin:center;animation:sc .5s cubic-bezier(.2,.7,.3,1) 1 both}'
           '.e{stroke-dasharray:1;stroke-dashoffset:1;animation:tc .8s cubic-bezier(.3,0,.2,1) 1 forwards}'
           '@keyframes rx{from{transform:scaleX(0)}}@keyframes up{from{opacity:0;transform:translateY(12px)}}'
           '@keyframes sc{from{opacity:0;transform:scale(.6)}}@keyframes tr{from{transform:rotate(-120deg);opacity:0}}'
           '@keyframes fa{from{opacity:0}}@keyframes tc{to{stroke-dashoffset:0}}'
           '@media (prefers-reduced-motion:reduce){.o,.r,.t1,.t2,.t3,.t4,.s,.d,.l,.b{animation:none}.e{animation:none;stroke-dashoffset:0}}</style>')
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768'>", css,
         f"<defs><radialGradient id='f' cx='{cx}' cy='{cy}' r='820' gradientUnits='userSpaceOnUse'>"
         "<stop offset='0' stop-color='#0D4A52'/><stop offset='.45' stop-color='#0A2F36'/><stop offset='1' stop-color='#0E1B1D'/></radialGradient></defs>",
         "<rect width='1366' height='768' fill='url(#f)'/><g class='o'>"]
    for r, o in [(190, .22), (R, .30), (400, .14), (520, .09)]:
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#5FD0CA' stroke-opacity='{o}'/>")
    s.append('</g>')
    s.append(f"<circle class='d' cx='{cx}' cy='{cy}' r='100' fill='none' stroke='#5FD0CA' stroke-opacity='.6' stroke-width='1.5' "
             "stroke-dasharray='1 7' stroke-linecap='round'/>")
    for i, (k, t, d, a) in enumerate(EMBLEMES):
        th = math.radians(A0 + i * PAS)
        c, si = math.cos(th), math.sin(th)
        nx, ny = cx + R * c, cy + R * si
        x1, y1, x2, y2 = cx + 104 * c, cy + 104 * si, cx + (R - 38) * c, cy + (R - 38) * si
        dl = f'{0.9 + i * 0.12:.2f}'
        s.append(f"<path class='l' style='animation-delay:{dl}s' d='M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}' stroke='#3B6E74' stroke-width='1.5' stroke-dasharray='3 6'/>")
        pd = [.58, .38, .30, .30, .46, .50][i]
        s.append(f"<circle class='l' style='animation-delay:{dl}s' cx='{x1 + (x2 - x1) * pd:.1f}' cy='{y1 + (y2 - y1) * pd:.1f}' r='4' fill='#E39A4B'/>")
        s.append(f"<g class='b' style='animation-delay:{1.0 + i * 0.12:.2f}s'><circle cx='{nx:.1f}' cy='{ny:.1f}' r='34' fill='#0B2C33' stroke='#5FD0CA' stroke-width='1.5'/>"
                 f"<g transform='translate({nx - 22.8:.1f} {ny - 22.8:.1f}) scale(1.9)' fill='none' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'>"
                 f"<path class='e' style='animation-delay:{1.2 + i * 0.12:.2f}s' pathLength='1' d='{d}' stroke='#E4EEEE'/>"
                 f"<path class='e' style='animation-delay:{1.6 + i * 0.12:.2f}s' pathLength='1' d='{a}' stroke='#E39A4B'/></g>"
                 f"<text x='{nx:.1f}' y='{ny + 58:.1f}' text-anchor='middle' {F} font-size='15' font-weight='600' fill='#FFFFFF'>{t}</text></g>")
    x0 = cx - 39  # T16 : logo décalé de 5 px à gauche (demande Anand)
    s.append(f"<g class='s'><circle cx='{cx}' cy='{cy}' r='72' fill='none' stroke='#5FD0CA' stroke-width='1.5'/><circle cx='{cx}' cy='{cy}' r='62' fill='#009E99'/>"
             f"<path d='M{x0} {cy}h56M{x0 + 28} {cy - 29}v58M{x0 + 68} {cy - 29}v58' stroke='#FFFFFF' stroke-width='9' fill='none' stroke-linecap='round'/>"
             f"<circle cx='{cx + 82}' cy='{cy}' r='3' fill='#E39A4B'/></g>")
    s.append("<path class='r' d='M139 177h46M139 172v10M185 172v10' stroke='#E39A4B' stroke-width='2' stroke-linecap='round'/>")
    s.append(f"<text class='t1' x='136' y='277' {F} font-size='76' font-weight='700' letter-spacing='11' fill='#FFFFFF'>HELORA</text>")
    s.append(f"<text class='t2' x='133' y='372' {F} font-size='100' font-weight='300' letter-spacing='8' fill='#5FD0CA'>MIHA</text>")
    ini = lambda l, r: f"<tspan fill='#5FD0CA' font-weight='600'>{l}</tspan>{r}"
    s.append(f"<g class='t3'><text x='139' y='426' {F} font-size='23' fill='#FFFFFF'>" + ini('M', 'anagement de l’') + ini('I', 'nformation ') +
             ini('H', 'élora ') + ini('A', 'ugmenté') + "</text><path d='M139 452.5H655' stroke='#26393C'/></g>")
    s.append(f"<g class='t4'><text x='139' y='494' {F} font-size='18' fill='#A3B8BA'>BIM, numérique et intelligence artificielle</text>"
             f"<text x='139' y='522' {F} font-size='18' fill='#A3B8BA'>au service du patrimoine.</text></g>")
    s.append('</svg>')
    return ''.join(s)


def noeuds_garde():
    cx, cy, R = 869, 383, 285
    out = []
    for i, (k, t, d, a) in enumerate(EMBLEMES):
        th = math.radians(A0 + i * PAS)
        out.append((k, t, round(cx + R * math.cos(th)), round(cy + R * math.sin(th))))
    return out


# ---------------------------------------------------------------- formules ajoutées ou remplacées
GEO = ('TGeo := Type({n: Number, H0: Number, L0: Number, P: Number, R: Number, X0: Number, T0: Number});\n'
       'GeoCoupe(b: TBlocs): TGeo = With({n: Max(CountRows(b), 1), H0: Max(Max(b, RangMax), 0), L0: Min(Min(b, RangMin), 0)}, '
       'With({P: Max(36, Min(120, RoundDown(860 / n, 0))), R: Max(20, Min(64, RoundDown(420 / (H0 - L0 + 1), 0)))}, '
       '{n: n, H0: H0, L0: L0, P: P, R: R, X0: Max(80, Round((986 - n * P) / 2, 0)), T0: Max(14, Round((450 - (H0 - L0 + 1) * R) / 2, 0))}));')

COUPE = (
    'CoupeSvg(b: TBlocs, g: TGeo, sel: Text, et: Text, sombre: Boolean): Text = If(Coalesce(CountRows(b), 0) = 0, "", '
    'With({n: Max(Coalesce(CountRows(b), 0), 1), H0: g.H0, L0: g.L0, P: g.P, R: g.R, T: g.T0, X0: g.X0, '
    'k1: If(sombre, "#22373A", "#D3DEDF"), k2: If(sombre, "#15272A", "#E3EAEB"), k3: If(sombre, "#0A1517", "#C9D6D7"), '
    'lc: If(sombre, "#2A4446", "#6E8A8D"), sc: If(sombre, "#2C8A85", "#007A75"), lr: If(sombre, "#748F91", "#9FB4B6"), sr: If(sombre, "#45B1AB", "#2BB5AF"), '
    'lf: If(sombre, "#4D6C6E", "#B7C7C9"), sf: If(sombre, "#5FD0CA", "#009E99"), ld: If(sombre, "#3E5B5C", "#8DA3A6"), sd: If(sombre, "#3FA9A3", "#007A75"), '
    'cl: If(sombre, "#A3B8BA", "#4A6166"), ch: If(sombre, "#E39A4B", "#B8610F")}, '
    'With({SOL: T + (H0 + 1) * R, BAS: T + (H0 - L0 + 1) * R + 10}, '
    'With({x0: X0 - 12, x1: X0 + n * P + 12, '
    't: ForAll(Sequence(n), With({r: Index(b, Value)}, {x: X0 + (Value - 1) * P, S: r.Bloc = sel, iT: H0 - r.RangMax, iB: H0 - r.RangMin, '
    'yT: T + (H0 - r.RangMax) * R, yB: T + (H0 - r.RangMin + 1) * R, '
    'pT: If(Value > 1, T + (H0 - Index(b, Value - 1).RangMax) * R, 0), pB: If(Value > 1, T + (H0 - Index(b, Value - 1).RangMin + 1) * R, 0)}))}, '
    '"data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'986\' height=\'460\' viewBox=\'0 0 986 460\'>" & '
    '"<path d=\'M" & x0 & " " & SOL & "l10 -7H" & (x1 + 10) & "l-10 7Z\' fill=\'" & k1 & "\'/>" & '
    '"<path d=\'M" & x1 & " " & SOL & "l10 -7V" & (BAS - 7) & "l-10 7Z\' fill=\'" & k2 & "\'/>" & '
    '"<path d=\'M" & x0 & " " & SOL & "H" & x1 & "V" & BAS & "H" & x0 & "Z\' fill=\'" & k3 & "\'/>" & '
    'Concat(Table({s: false, c: lc}, {s: true, c: sc}), "<path d=\'" & Concat(Filter(t, S = s && yT < SOL), "M" & (x + P) & " " & Min(yB, SOL) & "V" & yT & "l10 -7V" & (Min(yB, SOL) - 7) & "Z") & "\' fill=\'" & c & "\'/>") & '
    'Concat(Table({s: false, c: lr}, {s: true, c: sr}), "<path d=\'" & Concat(Filter(t, S = s && yT < SOL), "M" & x & " " & yT & "l10 -7h" & P & "l-10 7Z") & "\' fill=\'" & c & "\'/>") & '
    'Concat(Table({s: false, c: lf}, {s: true, c: sf}), "<path d=\'" & Concat(Filter(t, S = s), "M" & x & " " & yT & "h" & P & "V" & yB & "h-" & P & "Z") & "\' fill=\'" & c & "\'/>") & '
    'Concat(Table({s: false, c: ld}, {s: true, c: sd}), "<path d=\'" & Concat(Filter(t, S = s && Min(iB, H0) > iT), '
    'Concat(Sequence(Min(iB, H0) - iT), "M" & (x + 3) & " " & Nb(T + (iT + Value) * R + 0.5) & "h" & (P - 5))) & "\' stroke=\'" & c & "\'/>") & '
    '"<path d=\'" & Concat(Filter(t, pB > 0 && Min(yB, pB) > Max(yT, pT)), "M" & Nb(x + 0.5) & " " & Max(yT, pT) & "V" & Min(yB, pB)) & "\' stroke=\'" & lc & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, iB >= Max(iT + 1, H0 + 2)), Concat(Sequence(iB - Max(iT + 1, H0 + 2) + 1), "M" & x & " " & (T + (Max(iT + 1, H0 + 2) + Value - 1) * R) & "h" & P)) & "\' stroke=\'" & k3 & "\' stroke-width=\'2\'/>" & '
    '"<path d=\'M" & x0 & " " & (SOL + 1) & "H" & x1 & "\' stroke=\'" & cl & "\' stroke-width=\'2\'/>" & '
    'If(IsBlank(et) || IsBlank(sel), "", With({r: LookUp(t, S)}, If(IsBlank(r), "", "<rect x=\'" & (r.x + 3) & "\' y=\'" & (T + (H0 - RoundDown(RangEtage(et), 0)) * R + 3) & '
    '"\' width=\'" & (P - 6) & "\' height=\'" & (R - 6) & "\' fill=\'none\' stroke=\'" & ch & "\' stroke-width=\'2\'/>"))) & '
    '"</svg>")))));')

# Silhouette ajustée à la tuile : largeur de bloc ≤ 40, hauteur d'étage ≤ 14, sous-sols tracés bloc par bloc.
SIL = (
    'SilhouetteSvg(b: TBlocs, sombre: Boolean): Text = If(Coalesce(CountRows(b), 0) = 0, "", '
    'With({n: Max(Coalesce(CountRows(b), 0), 1), H0: Max(Max(b, RangMax), 0), L0: Min(Min(b, RangMin), 0), cs: If(sombre, "#0A1517", "#DCE5E6"), csous: If(sombre, "#3E5B5C", "#B7C7C9"), '
    'cc: If(sombre, "#2A4446", "#6E8A8D"), cr: If(sombre, "#748F91", "#9FB4B6"), cf: If(sombre, "#4D6C6E", "#C4D2D3"), cl: If(sombre, "#A3B8BA", "#4A6166")}, '
    'With({w: Min(40, 247 / n), h: Min(14, 66 / (H0 + 1), If(L0 < 0, 24 / -L0, 14))}, '
    'With({d: Min(5, w / 3), X0: (262 - n * w) / 2}, '
    'With({x0: X0 - 6, x1: X0 + n * w + 6, t: ForAll(Sequence(n), With({r: Index(b, Value)}, '
    '{x: X0 + (Value - 1) * w, a: r.RangMin, z: r.RangMax, yT: 84 - (r.RangMax + 1) * h, yB: 84 - r.RangMin * h, pz: If(Value > 1, Index(b, Value - 1).RangMax, -99)}))}, '
    '"data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'267\' height=\'120\' viewBox=\'0 0 267 120\'>" & '
    '"<path d=\'M" & Nb(x0) & " 84H" & Nb(x1) & "V" & Nb(Min(118, 84 + Max(-L0, 1) * h + 6)) & "H" & Nb(x0) & "Z\' fill=\'" & cs & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, a < 0), "M" & Nb(x) & " 84h" & Nb(w) & "V" & Nb(yB) & "h-" & Nb(w) & "Z") & "\' fill=\'" & csous & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, a < -1), Concat(Sequence(-a - 1), "M" & Nb(x + 1) & " " & Nb(84 + Value * h) & "h" & Nb(w - 2))) & "\' stroke=\'" & cs & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, a < 0 && n > 1), "M" & Nb(x + 0.5) & " 84V" & Nb(yB)) & "\' stroke=\'" & cs & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, z >= 0), "M" & Nb(x + w) & " 84V" & Nb(yT) & "l" & Nb(d) & " -" & Nb(d * 0.8) & "V" & Nb(84 - d * 0.8) & "Z") & "\' fill=\'" & cc & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, z >= 0), "M" & Nb(x) & " " & Nb(yT) & "l" & Nb(d) & " -" & Nb(d * 0.8) & "h" & Nb(w) & "l-" & Nb(d) & " " & Nb(d * 0.8) & "Z") & "\' fill=\'" & cr & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, z >= 0), "M" & Nb(x) & " " & Nb(yT) & "h" & Nb(w) & "V84h-" & Nb(w) & "Z") & "\' fill=\'" & cf & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, z > 0), Concat(Sequence(z), "M" & Nb(x + 1) & " " & Nb(yT + Value * h + 0.5) & "h" & Nb(w - 2))) & "\' stroke=\'" & csous & "\'/>" & '
    '"<path d=\'" & Concat(Filter(t, z >= 0 && pz >= 0), "M" & Nb(x + 0.5) & " " & Nb(84 - (Min(z, pz) + 1) * h) & "V84") & "\' stroke=\'" & cc & "\'/>" & '
    '"<path d=\'M" & Nb(x0) & " 84.75H" & Nb(x1) & "\' stroke=\'" & cl & "\' stroke-width=\'1.5\'/></svg>"))))));')

# Recherche « Aller à » : A +1, A -1, A S-1, A/01/12, 12, CHJ/A/N00/013, CHJ
RX = (r'\s*(?:(?<s>[A-Za-z]{2,6})\s*/\s*)?(?<b>[A-Za-z]{1,4})?\s*/?\s*'
      r'(?<e>[+-]\s*[0-9]{1,2}[bB]?|[sS]\s*-?\s*[0-9]|[nN]\s*[0-9]{1,2}[bB]?|[0-9]{1,2}[bB]?|rdc|rez)?'
      r'(?:\s*[/ ]\s*(?<l>[0-9]{1,4}(?:\.[0-9]{1,2})?))?\s*')
CIBLE = [
    'TCible := Type({Ok: Boolean, Pole: Text, Site: Text, SiteId: Number, Bloc: Text, Etage: Text, Local: Text, Msg: Text});',
    'Refus(m: Text): TCible = {Ok: false, Pole: "", Site: "", SiteId: 0, Bloc: "", Etage: "", Local: "", Msg: m};',
    'CleLocal(n: TNav): Text = n.Site & "/" & n.Bloc & "/" & n.Etage & "/" & n.Local;',
    'CleInfl(code: Text): Text = IfError(With({p: Split(code, "/")}, Index(p, 1).Value & "/" & Index(p, 3).Value & "/" & Index(p, 4).Value & " - "), "");',
    'EtageSaisi(e: Text): Text = With({t: Upper(Substitute(e, " ", ""))}, If(IsBlank(t), "", t = "RDC" || t = "REZ", "N00", '
    'IsMatch(t, "(S-?|-)[1-9]"), "S-" & Right(t, 1), '
    'IsMatch(t, "N?\\+?[0-9]{1,2}B?"), With({v: Value(Substitute(Substitute(Substitute(t, "N", ""), "+", ""), "B", ""))}, "N" & Text(v, "00") & If(EndsWith(t, "B"), "b", "")), "?"));',
    'NumLocal(l: Text): Text = With({p: Split(l, ".")}, Text(Value(First(p).Value), "000") & If(CountRows(p) > 1, "." & Last(p).Value, ""));',
    'Cible(s: Text, nav: TNav): TCible = With({t: Trim(s)}, If(IsBlank(t), Refus(""), '
    'IsMatch(t, "[0-9]{1,4}(?:\\.[0-9]{1,2})?"), If(IsBlank(nav.Etage), Refus("Ouvrez d\'abord un étage, ou tapez par exemple A +1 12."), '
    '{Ok: true, Pole: nav.Pole, Site: nav.Site, SiteId: nav.SiteId, Bloc: nav.Bloc, Etage: nav.Etage, Local: NumLocal(t), Msg: ""}), '
    'With({m: Match(t, ' + fx_str(RX) + ', MatchOptions.Complete & MatchOptions.IgnoreCase)}, '
    'If(IsBlank(m), Refus("Saisie non comprise. Exemples : A +1, A -1, A/01/12, 12, CHJ/A/N00/013."), '
    'With({sx: If(IsBlank(m.s), Blank(), LookUp(colSites, Upper(Nom) = Upper(m.s) && Statut.Value = "Actif"))}, '
    'With({bt: If(!IsBlank(m.s) && IsBlank(sx), m.s, m.b), site: If(IsBlank(sx), nav.Site, sx.Nom), pole: If(IsBlank(sx), nav.Pole, sx.Pôle.Value), '
    'sid: If(IsBlank(sx), nav.SiteId, sx.ID)}, '
    'With({bl: If(IsBlank(site), Blank(), LookUp(BlocsDe(pole, site), Upper(Bloc) = Upper(Coalesce(bt, If(site = nav.Site, nav.Bloc, ""))))), '
    'sb: If(IsBlank(m.e) && IsBlank(m.l) && !IsBlank(bt), LookUp(colSites, Upper(Nom) = Upper(bt) && Statut.Value = "Actif"))}, '
    'If(IsBlank(bl) && !IsBlank(sb), {Ok: true, Pole: sb.Pôle.Value, Site: sb.Nom, SiteId: sb.ID, Bloc: "", Etage: "", Local: "", Msg: ""}, '
    'IsBlank(site), Refus("Choisissez d\'abord un site, ou tapez le code complet : CHJ/A/N01/012."), '
    'IsBlank(bl), Refus("Bloc " & Coalesce(bt, "?") & " inconnu sur " & site & "."), '
    'With({e: EtageSaisi(m.e)}, If(e = "?" || (!IsBlank(e) && (RangEtage(e) < bl.RangMin || RangEtage(e) > bl.RangMax + 0.5)), '
    'Refus("Le bloc " & bl.Bloc & " de " & site & " va de " & CodeEtage(bl.RangMin) & " à " & CodeEtage(bl.RangMax) & "."), '
    '{Ok: true, Pole: pole, Site: site, SiteId: sid, Bloc: bl.Bloc, Etage: Coalesce(e, If(bl.RangMin <= 0 && bl.RangMax >= 0, "N00", CodeEtage(bl.RangMax))), '
    'Local: If(IsBlank(m.l), "", NumLocal(m.l)), Msg: ""}))))))))));',
    'SansAccent(t: Text): Text = Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Lower(t), "é", "e"), "è", "e"), "ê", "e"), "ë", "e"), "à", "a"), "â", "a"), "î", "i"), "ï", "i"), "ô", "o"), "û", "u"), "ù", "u"), "ç", "c");',
    'TRech := Type({SiteR: Text, Q: Text});',
    'RechCle(s: Text, nav: TNav): TRech = With({t: Split(Trim(s), " ")}, With({sx: If(CountRows(t) > 1, LookUp(colSites, Upper(Nom) = Upper(First(t).Value) && Statut.Value = "Actif"))}, '
    'If(IsBlank(sx), {SiteR: nav.Site, Q: SansAccent(Trim(s))}, {SiteR: sx.Nom, Q: SansAccent(Trim(Mid(Trim(s), Len(First(t).Value) + 1)))})));',
    'Emblemes = Table(\n  ' + ',\n  '.join('{k: %s, d: %s, a: %s}' % (fx_str(k), fx_str(d), fx_str(a)) for k, t, d, a in EMBLEMES) + '\n);',
    'EmblemeSvg(cle: Text, trait: Text, accent: Text): Text = With({e: LookUp(Emblemes, k = cle)}, "data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke-width=\'1.5\' stroke-linecap=\'round\' stroke-linejoin=\'round\'>" & '
    '"<path d=\'" & e.d & "\' stroke=\'" & trait & "\'/><path d=\'" & e.a & "\' stroke=\'" & accent & "\'/></svg>"));',
    'IcoMetier(cle: Text, ico: Text, trait: Text, accent: Text): Text = If(IsBlank(LookUp(Emblemes, k = cle)), IcoSvg(ico, trait, false), EmblemeSvg(cle, trait, accent));',
]


def formulas():
    en = miha.formulas_en()
    lines = en.split('\n')
    out = []
    for ln in lines:
        if ln.startswith('CoupeSvg('):
            continue
        if ln.startswith('SilhouetteSvg('):
            out.append(SIL)
            continue
        if ln.startswith('GardeImg = '):
            out.append('GardeImg = ' + fx_str(urlsvg(garde_svg())) + ';')
            continue
        out.append(ln)
    out.append('//=========== T12 : géométrie de la coupe, recherche, emblèmes ===========')
    out.append(GEO)
    out.append(COUPE)
    out += CIBLE
    return '\n'.join(out)


# ---------------------------------------------------------------- pièces communes
THEME_INIT = 'If(IsBlank(gPal.Fond), Set(gSombre, true); Set(gPal, PalSombre); If(IsBlank(gNav.Metier), Set(gNav, NavVide())));'


def ecran_vis(*parts):
    return '=' + THEME_INIT + ' ' + '; '.join(p for p in parts if p)


def aller(P, cible):
    """Navigation vers l'écran cible depuis l'écran P (même écran : relance de sa lecture)."""
    ecran = {'coupe': ('cou', 'Scr_Coupe'), 'etage': ('eta', 'Scr_Etage'), 'local': ('loc', 'Scr_Local')}[cible]
    if ecran[0] == P:
        return f'Select({P}_btnVoir)'
    return f'Navigate({ecran[1]}, ScreenTransition.None)'


def entete(P, fil):
    """En-tête : marque, emblème du métier, fil d'Ariane (largeurs mesurées), recherche avec indice, thème libellé.
    fil : liste de (texte_fx, onselect_fx ou None) ; le dernier est l'écran actuel."""
    ch = [{f'{P}_rectEntete': rect(0, 0, W, 56, '=gPal.Marque')},
          {f'{P}_btnMarque': bouton(8, 8, 118, 40, '=Navigate(Scr_Garde, ScreenTransition.Fade)', '=Appli.Nom & ", page de garde"',
                                    HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc')},
          {f'{P}_imgSigle': img('=SigleImg', 20, 16, 30, 24, DisplayMode='=DisplayMode.View')},
          {f'{P}_lblApp': lbl('=Appli.Nom', 58, 0, 66, 56, 15, '=gPal.Blanc', '=FontWeight.Semibold')},
          {f'{P}_rectMarqueSep': rect(132, 16, 1, 24, '=RGBA(255, 255, 255, 0.25)')},
          {f'{P}_imgMetier': img(f'=IcoMetier(gNav.Metier, {METIER}.Ico, "#FFFFFF", gPal.HxChaudSurMarque)', 146, 14, 28, 28,
                                 AccessibleLabel='=""', DisplayMode='=DisplayMode.View')}]
    for i, (txt, sel) in enumerate(fil):
        last = i == len(fil) - 1
        if i == 0:
            x = '184'
        else:
            prev = f'{P}_lblFil{i - 1}'
            ch.append({f'{P}_imgCote{i}': img('=CoteImg', f'{prev}.X + {prev}.Width + 2', 23, 22, 10, DisplayMode='=DisplayMode.View')})
            x = f'{P}_imgCote{i}.X + 30'
        # marge de 8 px : l'estimation LargeurTexte est approchée, et une étiquette trop juste se coupe en « … »
        wfx = f'Min(280, LargeurTexte({txt}, 11, {"true" if last else "false"}) + 8)'
        ch.append({f'{P}_lblFil{i}': lbl(f'={txt}', x, 0, wfx, 56, 11, '=gPal.Blanc' if last else '=gPal.SurMarque',
                                         '=FontWeight.Semibold' if last else None, Wrap='=false', PaddingRight='=0')})
        if not last:
            ch.append({f'{P}_btnFil{i}': bouton(f'{P}_lblFil{i}.X - 4', 10, f'{P}_lblFil{i}.Width + 8', 36, sel, f'="Revenir à : " & {txt}',
                                                HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc')})
    xs = 1230 - 12 - 300
    nav = ('If(IsBlank(c.Bloc) || gNav.Metier <> "locaux", ' + aller(P, 'coupe') + ', IsBlank(c.Local), ' + aller(P, 'etage') + ', ' + aller(P, 'local') + ')')
    idx = "'MIHA - Index de recherche'"
    texte = ('With({k: RechCle(Self.Text, gNav)}, If(Len(k.Q) < 2, Set(gMsg, c.Msg), '
             'If(!IsBlank(k.SiteR) && IsBlank(LookUp(colIdxLus, Value = k.SiteR)), '
             f'IfError(With({{ks: k.SiteR}}, Collect(colIdx, Filter({idx}, Site = ks && Lot = 1)); Collect(colIdx, Filter({idx}, Site = ks && Lot = 2))); Collect(colIdxLus, {{Value: k.SiteR}}); true, '
             'Set(gMsg, "L\'index de recherche n\'a pas pu être lu."))); '
             'If(IsBlank(k.SiteR) && IsBlank(LookUp(colIdxLus, Value = "*")), '
             f'IfError(ClearCollect(colIdxServ, Filter({idx}, Nature = "Service")); Collect(colIdxLus, {{Value: "*"}}); true, '
             'Set(gMsg, "L\'index de recherche n\'a pas pu être lu."))); '
             'Set(gRech, k); '
             'ClearCollect(colRech, FirstN(Sort(With({w: Filter(Split(k.Q, " "), !IsBlank(Value))}, '
             'Filter(If(IsBlank(k.SiteR), colIdxServ, Filter(colIdx, Site = k.SiteR)), CountRows(Filter(w, !(Value in SansAccent(Valeur)))) = 0)), '
             'If(Nature = "Service", 0, 1000000) - N), 40)); '
             'If(IsEmpty(colRech), Set(gMsg, "Rien trouvé pour « " & k.Q & " »" & If(IsBlank(k.SiteR), '
             '" dans les services. Pour chercher aussi dans les noms de locaux, commencez par le site : CHN chambre.", '
             '" à " & k.SiteR & ". Essayez un autre mot, ou A +1, CHJ/A/N00/013.")), Set(gMsg, ""))))')
    rch = (f'=If(IsBlank(Trim(Self.Text)), false, With({{c: Cible(Self.Text, gNav)}}, If(!c.Ok, ' + texte + ', '
           'Clear(colRech); Set(gNav, Patch(gNav, {Pole: c.Pole, Site: c.Site, SiteId: c.SiteId, Bloc: c.Bloc, Etage: c.Etage, Local: c.Local})); Set(gMsg, ""); '
           f'Reset({P}_txtAller); ' + nav + ')))')
    choisir = ('=With({r: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site && Statut.Value = "Actif")}, '
               'Set(gNav, Patch(gNav, {Metier: "locaux", Pole: sx.Pôle.Value, Site: r.Site, SiteId: sx.ID, Bloc: r.Bloc, Etage: r.Etage, Local: ""})); '
               'Set(gFiltre, {Nature: r.Nature, Valeur: r.Valeur}); Set(gMsg, ""); Clear(colRech); '
               f'Reset({P}_txtAller); ' + aller(P, 'etage') + ')')
    indice = (f'=With({{c: Cible({P}_txtAller.Text, gNav), k: RechCle({P}_txtAller.Text, gNav)}}, If(c.Ok, "Entrée : " & NomCourt(LookUp(colSites, ID = c.SiteId, \'nom complèt\')) & '
              'If(IsBlank(c.Bloc), ", coupe du site", " · Bloc " & c.Bloc & " · " & c.Etage & If(IsBlank(c.Local), "", " · local " & c.Local)), '
              'Len(k.Q) >= 2, "Entrée : chercher « " & k.Q & " » " & If(IsBlank(k.SiteR), "dans les services de tous les sites", "à " & k.SiteR & ", services et noms de locaux"), c.Msg))')
    ind_ok = f'Cible({P}_txtAller.Text, gNav).Ok || Len(RechCle({P}_txtAller.Text, gNav).Q) >= 2'
    ch += [
        {f'{P}_txtAller': C('Classic/TextInput@2.3.2', {
            'X': f'={xs}', 'Y': '=10', 'Width': '=300', 'Height': '=36', 'Default': '=""', 'HintText': '="Aller à : A +1, CHN reva, CHJ/A/N00/013"',
            'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Champ', 'BorderThickness': '=0',
            'FocusedBorderColor': '=gPal.Blanc', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=36',
            'AccessibleLabel': '="Aller à un site, un étage ou un local, ou chercher un service ou un nom de local. Exemples : A +1, A/01/12, CHN reva, CHJ/A/N00/013"', 'OnChange': rch})},
        {f'{P}_imgLoupe': img('=IcoSvg("recherche", gPal.HxDiscret, false)', xs + 10, 19, 18, 18)},
        {f'{P}_btnTheme': bouton(1230, 8, 128, 40, '=Set(gSombre, !gSombre); Set(gPal, If(gSombre, PalSombre, PalClair))',
                                 '=If(gSombre, "Thème vert sombre actif. Passer au thème clair", "Thème clair actif. Passer au thème vert sombre")',
                                 HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc',
                                 BorderColor='=RGBA(255, 255, 255, 0.35)', BorderThickness='=1')},
        {f'{P}_imgTheme': img('=IcoSvg(If(gSombre, "soleil", "theme"), "#FFFFFF", false)', 1242, 19, 18, 18, DisplayMode='=DisplayMode.View')},
        {f'{P}_lblTheme': lbl('=If(gSombre, "Thème clair", "Vert sombre")', 1268, 8, 86, 40, 11, '=gPal.Blanc')},
        # indice sous le champ : l'interprétation avant Entrée
        {f'{P}_rectIndice': rect(xs, 52, 300, 34, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                                 Visible=f'=!IsBlank(Trim({P}_txtAller.Text)) && IsEmpty(colRech)')},
        {f'{P}_lblIndice': lbl(indice, xs + 12, 52, 284, 34, 10, f'=If({ind_ok}, gPal.Encre, gPal.Chaud)',
                               Visible=f'=!IsBlank(Trim({P}_txtAller.Text)) && IsEmpty(colRech)', Live='=Live.Polite')},
    ] + resultats(P, choisir)
    return ch


def resultats(P, choisir):
    """Résultats de la recherche libre (index des services et noms de locaux), sous le champ « Aller à »."""
    x, w = 838, 520
    vis = '=!IsEmpty(colRech)'
    tpl = [
        {f'{P}_btnRes': bouton(0, 0, 'Parent.TemplateWidth', 46, choisir,
                               '=ThisItem.Valeur & ", " & If(ThisItem.Nature = "Service", "service", "nom de local") & ", " & ThisItem.Site & " bloc " & ThisItem.Bloc & " " & '
                               'EtageHumain(ThisItem.Etage) & ", " & ThisItem.N & If(ThisItem.N > 1, " locaux", " local") & ". Ouvrir l\'étage filtré"',
                               HoverFill='=gPal.Voile', PressedFill='=gPal.VoileAppui')},
        {f'{P}_rectResSep': rect(12, 0, 'Parent.TemplateWidth - 24', 1, '=gPal.Trait')},
        {f'{P}_lblResV': lbl('=ThisItem.Valeur', 16, 4, 'Parent.TemplateWidth - 140', 22, 12, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblResT': lbl('=If(ThisItem.Nature = "Service", "Service", "Nom de local")', 'Parent.TemplateWidth - 120', 4, 104, 22, 10,
                             '=If(ThisItem.Nature = "Service", gPal.AccentTexte, gPal.Encre2)', Align='=Align.Right')},
        {f'{P}_lblResL': lbl('=ThisItem.Site & " · Bloc " & ThisItem.Bloc & " · " & ThisItem.Etage & " (" & EtageHumain(ThisItem.Etage) & ") · " & ThisItem.N & '
                             'If(ThisItem.N > 1, " locaux", " local") & If(Coalesce(ThisItem.M2, 0) > 0, " · " & NbFr(Round(ThisItem.M2, 0)) & " m²", "")',
                             16, 24, 'Parent.TemplateWidth - 32', 20, 10, '=gPal.Encre2', Wrap='=false')},
    ]
    return [
        {f'{P}_rectRes': rect(x, 52, w, 'Min(8, CountRows(colRech)) * 46 + 44', '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=vis)},
        {f'{P}_lblResTitre': lbl('=CountRows(colRech) & If(CountRows(colRech) >= 40, " premiers", "") & If(CountRows(colRech) > 1, " résultats", " résultat") & " pour « " & gRech.Q & " »" & '
                                 'If(IsBlank(gRech.SiteR), " · services de tous les sites", " · " & gRech.SiteR)',
                                 x + 16, 52, w - 110, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible=vis, Wrap='=false', Live='=Live.Polite')},
        {f'{P}_lblResFermer': lbl('="Fermer"', x + w - 86, 52, 70, 40, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Right', Visible=vis,
                                  OnSelect='=Clear(colRech)', TabIndex='=0')},
        {f'{P}_galRes': C('Gallery@2.15.0', {'Items': '=colRech', 'X': f'={x}', 'Y': '=94', 'Width': f'={w}', 'Height': '=Min(8, CountRows(colRech)) * 46',
                                             'TemplateSize': '=46', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                             'BorderThickness': '=0', 'Visible': vis, 'AccessibleLabel': '="Résultats de la recherche"'}, tpl, 'Vertical')},
    ]


def choix_metier(dialogue):
    # T25 PA-6 : mode 'coupe' pour les sous-écrans d'un local (site choisi, pas de dialogue) : on va à la coupe du site
    fin = ('Set(gDlgMetier, ThisItem.Cle)' if dialogue is True else
           'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None)' if dialogue == 'coupe' else
           'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle}))')
    return ('=Set(gRail, false); If(ThisItem.Cle = "projets", Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None), ThisItem.Cle = gNav.Metier, false, '
            '!ThisItem.Site, Set(gMsg, ThisItem.Titre & " s\'ouvrira directement, sans choix de pôle ni de site. En préparation."), '
            'IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""), ' + fin + ')')


def rail(P, apres_choix='true', dialogue=False):
    """Menu en deux couches de largeur fixe : rail d'icônes (56 px) toujours visible, panneau ouvert (232 px) au premier plan."""
    items = '=Sort(MenuMetiers, Ordre)'
    ico = 'IcoMetier(ThisItem.Cle, ThisItem.Ico, If(ThisItem.Cle = gNav.Metier, gPal.HxAccentTexte, gPal.HxEncre2), gPal.HxChaud)'
    lab = '=ThisItem.Titre & If(ThisItem.Cle = gNav.Metier, ", métier actuel", If(ThisItem.Pret, "", ", en préparation"))'
    tpl1 = [
        {f'{P}_rectRailSepG': rect(12, 0, 32, 1, '=gPal.Trait', Visible='=ThisItem.Ordre = 7')},
        {f'{P}_btnRailM': bouton(0, 0, 56, 48, choix_metier(dialogue), lab, Fill='=If(ThisItem.Cle = gNav.Metier, gPal.Actif, gPal.Transparent)',
                                 Tooltip='=ThisItem.Titre')},
        {f'{P}_rectRailBarreM': rect(0, 0, 3, 48, '=If(ThisItem.Cle = gNav.Metier, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_imgRailM': img('=' + ico, 17, 13, 22, 22)},
    ]
    tpl2 = [
        {f'{P}_rectRailSepO': rect(14, 0, 204, 1, '=gPal.Trait', Visible='=ThisItem.Ordre = 7')},
        {f'{P}_btnRailO': bouton(0, 0, 232, 48, choix_metier(dialogue), lab, Fill='=If(ThisItem.Cle = gNav.Metier, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectRailBarreO': rect(0, 0, 3, 48, '=If(ThisItem.Cle = gNav.Metier, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_imgRailO': img('=' + ico, 17, 13, 22, 22)},
        {f'{P}_lblRailO': lbl('=ThisItem.Titre', 53, 0, 150, 48, 11, '=If(ThisItem.Cle = gNav.Metier, gPal.Encre, gPal.Encre)',
                              '=If(ThisItem.Cle = gNav.Metier, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
        {f'{P}_rectRailPrep': rect(208, 21, 6, 6, '=gPal.Chaud', Visible='=!ThisItem.Pret')},
    ]
    gal = lambda nom, wv, tpl, extra: {nom: C('Gallery@2.15.0', {
        'Items': items, 'X': '=0', 'Y': '=120', 'Width': f'={wv}', 'Height': '=384', 'TemplateSize': '=48', 'TemplatePadding': '=0',
        'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'AccessibleLabel': '="Menu des métiers"', **extra}, tpl, 'Vertical')}
    return [
        {f'{P}_rectRailFond': rect(0, 56, 56, H - 56, '=gPal.Surface')},
        {f'{P}_rectRailBord': rect(55, 56, 1, H - 56, '=gPal.Trait')},
        {f'{P}_btnRail': bouton(0, 64, 56, 48, '=Set(gRail, true)', '="Ouvrir le menu"', Tooltip='="Ouvrir le menu"')},
        {f'{P}_imgRail': img('=IcoSvg("menu", gPal.HxEncre2, false)', 17, 77, 22, 22)},
        {f'{P}_rectRailSep1': rect(14, 116, 28, 1, '=gPal.Trait')},
        gal(f'{P}_galRail', 56, tpl1, {}),
        # couche ouverte, au premier plan
        {f'{P}_rectRailVoile': rect(232, 56, W - 232, H - 56, '=gPal.Scrim', Visible='=gRail', OnSelect='=Set(gRail, false)', TabIndex='=-1',
                                    AccessibleLabel='="Fermer le menu"')},
        {f'{P}_rectRailPanneau': rect(0, 56, 232, H - 56, '=gPal.Surface', Visible='=gRail')},
        {f'{P}_rectRailPanneauBord': rect(231, 56, 1, H - 56, '=gPal.TraitFort', Visible='=gRail')},
        {f'{P}_btnRailFermer': bouton(0, 64, 232, 48, '=Set(gRail, false)', '="Réduire le menu"', Visible='=gRail')},
        {f'{P}_imgRailFermer': img('=IcoSvg("reduire", gPal.HxEncre2, false)', 17, 77, 22, 22, Visible='=gRail')},
        {f'{P}_lblRailFermer': lbl('="Réduire le menu"', 53, 64, 170, 48, 11, '=gPal.Encre2', Visible='=gRail')},
        {f'{P}_rectRailSep2': rect(14, 116, 204, 1, '=gPal.Trait', Visible='=gRail')},
        gal(f'{P}_galRailOuvert', 232, tpl2, {'Visible': '=gRail'}),
    ]


def dialogue(P, rester):
    """Changer de métier alors qu'un site est choisi : rester sur la BU ou choisir un autre site."""
    v = '=!IsBlank(gDlgMetier)'
    lieu = 'gNav.Site & If(IsBlank(gNav.Bloc), "", "/" & gNav.Bloc & "/" & gNav.Etage)'
    vise = 'LookUp(MenuMetiers, Cle = gDlgMetier)'
    return [
        {f'{P}_dlgVoile': rect(0, 0, W, H, '=gPal.Scrim', Visible=v, OnSelect='=Set(gDlgMetier, Blank())', TabIndex='=-1', AccessibleLabel='="Annuler"')},
        {f'{P}_dlgPanneau': rect(383, 236, 600, 228, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=v)},
        {f'{P}_dlgImg': img(f'=IcoMetier(gDlgMetier, {vise}.Ico, gPal.HxEncre, gPal.HxChaud)', 407, 262, 32, 32, Visible=v)},
        {f'{P}_dlgTitre': lbl(f'="Passer à : " & {vise}.Titre', 451, 258, 500, 40, 15, '=gPal.Encre', '=FontWeight.Semibold', Visible=v,
                              Role='=TextRole.Heading2')},
        {f'{P}_dlgTexte': lbl(f'="Vous êtes sur " & {SITE_NOM} & If(IsBlank(gNav.Bloc), "", ", bloc " & gNav.Bloc & ", " & Lower(EtageHumain(gNav.Etage))) & '
                              f'" (" & {lieu} & "). Restez sur cette BU pour voir le nouveau métier au même endroit, ou revenez au choix du site."',
                              407, 306, 552, 66, 11, '=gPal.Encre', Visible=v, VerticalAlign='=VerticalAlign.Top', Live='=Live.Assertive')},
        {f'{P}_dlgRester': bouton(407, 392, 232, 48, '=Set(gNav, Patch(gNav, {Metier: gDlgMetier})); Set(gDlgMetier, Blank()); ' + rester,
                                  f'="Rester sur " & {lieu}', Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', Visible=v, FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)')},
        {f'{P}_dlgResterT': lbl(f'="Rester sur " & {lieu}', 407, 392, 232, 48, 11, '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center', Visible=v)},
        {f'{P}_dlgSite': bouton(651, 392, 196, 48, '=Set(gNav, Patch(gNav, {Metier: gDlgMetier, Site: "", SiteId: 0, Bloc: "", Etage: "", Local: ""})); '
                                'Set(gDlgMetier, Blank()); Navigate(Scr_Site, ScreenTransition.None)', '="Choisir un autre site"',
                                BorderColor='=gPal.Bouton', BorderThickness='=1', Visible=v)},
        {f'{P}_dlgSiteT': lbl('="Choisir un autre site"', 651, 392, 196, 48, 11, '=gPal.Encre', Align='=Align.Center', Visible=v)},
        {f'{P}_dlgAnnuler': bouton(859, 392, 100, 48, '=Set(gDlgMetier, Blank())', '="Annuler"', BorderColor='=gPal.Bouton', BorderThickness='=1', Visible=v)},
        {f'{P}_dlgAnnulerT': lbl('="Annuler"', 859, 392, 100, 48, 11, '=gPal.Encre', Align='=Align.Center', Visible=v)},
    ]


# les écrans de miha.py (pôle) utilisent ces pièces
miha.ICONES += ['valider', 'modifier', 'enregistrer', 'annuler']
miha.entete = entete
miha.rail = lambda P, apres='true': rail(P, apres, False)


# ---------------------------------------------------------------- Scr_Garde
def scr_garde():
    P = 'gar'
    charge = (
        '=Set(gT0, Now()); Set(gC1, false); Set(gC2, false); Set(gC3, false); Set(gE1, false); Set(gE2, false); Set(gE3, false);\n'
        'Concurrent(\n'
        "    IfError(ClearCollect(colPoles, 'Liste des pôles'); Set(gC1, true), Set(gE1, true)),\n"
        "    IfError(ClearCollect(colSites, 'Liste des sites'); Set(gC2, true), Set(gE2, true)),\n"
        "    IfError(ClearCollect(colBU, 'Helora - Business Units'); Set(gC3, true), Set(gE3, true))\n"
        ');\n'
        'Set(gMsCharge, DateDiff(gT0, Now(), TimeUnit.Milliseconds)); Trace("MIHA mesure : chargement de la garde", TraceSeverity.Information, {ms: gMsCharge})')
    # Navigate est interdit dans OnVisible : la minuterie prend le relais (elle se répète tant que rien n'est prêt)
    charge_nav = charge + ';\nIf(gC1 && gC2 && gC3 && gGardeMin && !gGardeAuto, Set(gGardeAuto, true); If(gGardeProjets, Navigate(Scr_Projets, ScreenTransition.Fade), Navigate(Scr_Pole, ScreenTransition.Fade)))'
    n = 'If(gC1, 1, 0) + If(gC2, 1, 0) + If(gC3, 1, 0)'
    err = 'gE1 || gE2 || gE3'
    ch = [
        {f'{P}_imgGarde': img('=GardeImg', 0, 0, W, H, AccessibleLabel='=""', DisplayMode='=DisplayMode.View')},
        {f'{P}_lblTitre': lbl('="HELORA " & Appli.Nom & " : " & Appli.Developpe & ". " & Appli.Signature', 139, 200, 520, 30, 11, '=gPal.Transparent',
                              Role='=TextRole.Heading1')},
        {f'{P}_rectBarreFond': rect(139, 596, 342, 3, '=ColorValue("#26393C")')},
        {f'{P}_rectBarre': rect(139, 596, f'342 * ({n}) / 3', 3, '=ColorValue("#5FD0CA")')},
        {f'{P}_lblEtat': lbl(f'=If({err}, "CHARGEMENT INTERROMPU", ({n}) = 3 && gGardeAuto, "PRÊT · CHOISISSEZ UN MÉTIER", ({n}) = 3, "PRÊT", "CHARGEMENT")', 139, 612, 342, 24, 10, '=ColorValue("#A3B8BA")',
                             Live='=Live.Polite')},
        {f'{P}_lblErreur': lbl('="Chargement impossible : " & Concat(Filter(Table({l: "Liste des pôles", e: gE1}, {l: "Liste des sites", e: gE2}, '
                               '{l: "Business Units", e: gE3}), e), l, ", ") & "."', 139, 640, 520, 24, 11, '=ColorValue("#F2867D")', Visible=f'={err}')},
        {f'{P}_lblReessayer': lbl('="Réessayer"', 139, 666, 100, 30, 11, '=ColorValue("#5FD0CA")', Underline='=true', Visible=f'={err}',
                                  OnSelect=charge_nav, TabIndex='=0', FocusedBorderColor='=ColorValue("#5FD0CA")')},
        {f'{P}_lblSignature': lbl('="Anand Reckem - BIM Support"', 139, 706, 400, 24, 11, '=ColorValue("#A3B8BA")')},
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=charge_nav)},
        {f'{P}_tmrMin': C('Timer@2.1.0', {'Duration': '=If(gGardeMin, 400, 2600)', 'Start': '=gGardeTop', 'AutoStart': '=false', 'Repeat': f'=({n}) < 3 && !({err})',
                                          'Visible': '=false',
                                          # avance seule au premier lancement ; au retour par la marque, la garde reste et sert de choix du métier
                                          'OnTimerEnd': f'=Set(gGardeMin, true); If(({n}) = 3 && !gGardeAuto, Set(gGardeAuto, true); If(gGardeProjets, Navigate(Scr_Projets, ScreenTransition.Fade), Navigate(Scr_Pole, ScreenTransition.Fade)))'})},
    ]
    # plaques des métiers : cliquables, elles choisissent le métier
    for k, t, nx, ny in noeuds_garde():
        sel = (f'=Set(gGardeProjets, true); If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Projets, ScreenTransition.Fade))'
               if k == 'projets' else
               f'=Set(gGardeProjets, false); Set(gNav, Patch(gNav, {{Metier: "{k}"}})); If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))')
        ch.append({f'{P}_btnM_{k}': bouton(nx - 44, ny - 40, 88, 112, sel,
                                           f'="{t} : ouvrir le module"' if k == 'projets' else f'="{t} : ouvrir MIHA sur ce métier"', Fill='=gPal.Transparent', HoverFill='=RGBA(95, 208, 202, 0.10)',
                                           PressedFill='=RGBA(95, 208, 202, 0.18)', FocusedBorderColor='=ColorValue("#5FD0CA")', Tooltip=f'="{t}"')})
    vis = ('=If(!gInit, Set(gSombre, true); Set(gPal, PalSombre); Set(gRail, false); Set(gNav, NavVide()); Set(gInit, true));\n'
           'Set(gMsg, ""); Set(gDlgMetier, Blank()); Set(gGardeMin, false); Reset(gar_tmrMin); Set(gGardeTop, true);\n'
           'If(CountRows(colSites) = 0 || CountRows(colBU) = 0 || CountRows(colPoles) = 0 || !(gC1 && gC2 && gC3), ' + charge[1:] + ')')
    return emit_screen('Scr_Garde', {'Properties': {'Fill': '=ColorValue("#0E1B1D")', 'OnVisible': vis, 'OnHidden': '=Set(gGardeTop, false)'}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Site : sites avec blocs en tuiles, sans bloc en colonne
def scr_site():
    P = 'sit'
    nom = "NomCourt(ThisItem.'nom complèt')"
    partage = 'CountIf(locSites, Nom = ThisItem.Nom) > 1'
    tpl = [
        {f'{P}_btnTuile': bouton(0, 0, 'Parent.TemplateWidth - 16', 256,
                                 '=Set(gNav, Patch(gNav, {Site: ThisItem.Nom, SiteId: ThisItem.ID, Bloc: "", Etage: "", Local: ""})); Set(gMsg, ""); '
                                 'Navigate(Scr_Coupe, ScreenTransition.None)',
                                 f'={nom} & If(IsBlank(Trim(ThisItem.ville)), "", ", " & Trim(ThisItem.ville)) & ", " & EtenduTexte(ThisItem.Blocs) & ". Ouvrir la coupe"',
                                 BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_imgSil': img('=SilhouetteSvg(ThisItem.Blocs, gSombre)', 16, 16, 'Parent.TemplateWidth - 48', 120)},
        {f'{P}_lblNom': lbl(f'={nom}', 16, 148, 'Parent.TemplateWidth - 48', 26, 15, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblL1': lbl('=If(IsBlank(Trim(ThisItem.ville)), ThisItem.Nom, Trim(ThisItem.ville) & " · " & ThisItem.Nom)', 16, 176, 'Parent.TemplateWidth - 48', 20, 11, '=gPal.Encre2')},
        {f'{P}_lblL2': lbl('=EtenduTexte(ThisItem.Blocs)', 16, 196, 'Parent.TemplateWidth - 48', 20, 11, '=gPal.Encre2')},
        {f'{P}_lblBas': lbl(f'=If({partage}, "Code " & ThisItem.Nom & " commun à " & CountIf(locSites, Nom = ThisItem.Nom) & " sites", "Ouvrir la coupe")', 16, 222,
                            'Parent.TemplateWidth - 48', 22, 11, f'=If({partage}, gPal.Alerte, gPal.AccentTexte)', Wrap='=false')},
    ]
    tpl_sans = [
        {f'{P}_rectSansSep': rect(0, 0, 'Parent.TemplateWidth - 12', 1, '=gPal.Ligne')},
        {f'{P}_btnSans': bouton(0, 1, 'Parent.TemplateWidth - 12', 47,
                                '=Set(gNav, Patch(gNav, {Site: ThisItem.Nom, SiteId: ThisItem.ID, Bloc: "", Etage: "", Local: ""})); Set(gMsg, ""); '
                                'Navigate(Scr_Coupe, ScreenTransition.None)',
                                f'={nom} & If(IsBlank(Trim(ThisItem.ville)), "", ", " & Trim(ThisItem.ville)) & ", aucun bloc encodé. Ouvrir sa carte d\'identité"')},
        {f'{P}_lblSansNom': lbl(f'={nom}', 12, 4, 'Parent.TemplateWidth - 36', 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblSansL': lbl('=If(IsBlank(Trim(ThisItem.ville)), ThisItem.Nom, Trim(ThisItem.ville) & " · " & ThisItem.Nom)', 12, 24, 'Parent.TemplateWidth - 36', 20, 10, '=gPal.Encre2', Wrap='=false')},
    ]
    avec = 'Filter(locSites, CountRows(Blocs) > 0)'
    sans = 'Filter(locSites, CountRows(Blocs) = 0)'
    ch = [
        {f'{P}_lblTitre': lbl(f'={POLE_NOM}', 88, 76, 900, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl('=If(locNAvec = 0, "Aucun site de ce pôle n\'a de bloc dans les Business Units : pas de coupe. Un site ouvre sa carte d\'identité.", '
                             '"Choisissez un site : sa coupe s\'ouvre avec les informations du métier.")', 88, 114, 940, 22, 11, '=gPal.Encre2')},
        {f'{P}_galSites': C('Gallery@2.15.0', {'Items': '=' + avec, 'X': '=88', 'Y': '=160', 'Width': '=If(locNSans = 0, 1262, 946)', 'Height': f'={H - 160 - 8}',
                                               'TemplateSize': '=272', 'TemplatePadding': '=0', 'WrapCount': '=If(locNSans = 0, 4, 3)', 'ShowScrollbar': '=true',
                                               'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': '=locNAvec > 0',
                                               'AccessibleLabel': f'="Sites avec coupe du " & Lower({POLE_NOM})'}, tpl, 'Vertical')},
        {f'{P}_lblSansT': lbl('=If(locNAvec = 0, CountRows(locSites) & If(CountRows(locSites) > 1, " sites", " site"), "Sans bloc encodé · " & locNSans & " site" & If(locNSans > 1, "s", ""))',
                              'If(locNAvec = 0, 88, 1050)', 152, 300, 26, 13, '=gPal.Encre', '=FontWeight.Semibold', Visible='=locNSans > 0',
                              Role='=TextRole.Heading2')},
        {f'{P}_galSans': C('Gallery@2.15.0', {'Items': '=Sort(' + sans + ', Nom)', 'X': '=If(locNAvec = 0, 88, 1050)', 'Y': '=184',
                                              'Width': '=If(locNAvec = 0, 1262, 304)', 'Height': f'={H - 184 - 8}', 'TemplateSize': '=48', 'TemplatePadding': '=0',
                                              'WrapCount': '=If(locNAvec = 0, 3, 1)', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                              'Visible': '=locNSans > 0', 'AccessibleLabel': '="Sites sans bloc encodé"'}, tpl_sans, 'Vertical')},
        {f'{P}_lblVide': lbl('="Aucun site actif dans ce pôle."', 88, 160, 900, 24, 11, '=gPal.Encre2', Visible='=IsEmpty(locSites)')},
    ] + statut(P) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'), (POLE_NOM, None)]) + rail(P, 'true', False)
    vis = ecran_vis('Set(gRail, false)',
                    'UpdateContext({locSites: AddColumns(Filter(colSites, Pôle.Value = gNav.Pole && Statut.Value = "Actif"), Blocs, BlocsDe(gNav.Pole, Nom))})',
                    'UpdateContext({locNAvec: CountRows(' + avec + '), locNSans: CountRows(' + sans + ')})')
    return emit_screen('Scr_Site', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Coupe : une seule géométrie (GeoCoupe) pour le dessin et les zones cliquables
def scr_coupe():
    P = 'cou'
    G = 'locGeo'
    choisir = lambda bloc, etage: ('Set(gNav, Patch(gNav, {Bloc: ' + bloc + ', Etage: ' + etage + ', Local: ""})); Set(gMsg, "")')
    tours_items = ('=ForAll(Sequence(CountRows(gBlocs)), With({r: Index(gBlocs, Value)}, '
                   f'{{Bloc: r.Bloc, a: r.RangMin, z: r.RangMax, yT: {G}.T0 + ({G}.H0 - r.RangMax) * {G}.R, yB: {G}.T0 + ({G}.H0 - r.RangMin + 1) * {G}.R, '
                   f'iL: If(r.RangMin <= 0 && r.RangMax >= 0, {G}.H0, {G}.H0 - r.RangMax), iT: {G}.H0 - r.RangMax}}))')
    premier = 'If(ThisItem.a <= 0 && ThisItem.z >= 0, "N00", CodeEtage(ThisItem.z))'
    tour_tpl = [
        {f'{P}_btnTour': C('Rectangle@2.3.0', {
            'X': '=0', 'Y': '=ThisItem.yT', 'Width': f'={G}.P', 'Height': '=ThisItem.yB - ThisItem.yT', 'Fill': '=gPal.Transparent',
            'HoverFill': '=gPal.Voile', 'PressedFill': '=gPal.VoileAppui', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2',
            'BorderThickness': '=0',
            'OnSelect': '=' + choisir('ThisItem.Bloc', f'If(gNav.Bloc = ThisItem.Bloc && !IsBlank(gNav.Etage), gNav.Etage, {premier})'),
            'AccessibleLabel': '="Bloc " & ThisItem.Bloc & ", " & (ThisItem.z - ThisItem.a + 1) & " niveaux, de " & CodeEtage(ThisItem.a) & " à " & CodeEtage(ThisItem.z) & If(gNav.Bloc = ThisItem.Bloc, ", choisi", "")',
            'Tooltip': '="Bloc " & ThisItem.Bloc', 'TabIndex': '=0'})},
        {f'{P}_lblTour': lbl('=ThisItem.Bloc', 0, f'Max(0, ThisItem.yT + (ThisItem.iL - ThisItem.iT) * {G}.R + RoundDown(({G}.R - 18) / 2, 0))', f'{G}.P', 18,
                             f'If({G}.P < 44, 9, 10)', '=If(gNav.Bloc = ThisItem.Bloc, gPal.SurAccent, gPal.Encre)', '=FontWeight.Semibold',
                             Align='=Align.Center', Wrap='=false')},
    ]
    et_items = ('=With({r: LookUp(gBlocs, Bloc = gNav.Bloc)}, If(IsBlank(r), Blank(), '
                'ForAll(Sequence(r.RangMax - r.RangMin + 1), {Rang: r.RangMax - Value + 1, Code: CodeEtage(r.RangMax - Value + 1)})))')
    cle = 'gNav.Site & "/" & gNav.Bloc & "/" & ThisItem.Code & "/"'
    et_tpl = [
        {f'{P}_btnEtage': bouton(0, 0, 323, f'{G}.R', '=' + choisir('gNav.Bloc', 'ThisItem.Code'),
                                 '="Étage " & ThisItem.Code & ", " & Lower(EtageHumain(ThisItem.Code)) & If(gNav.Etage = ThisItem.Code, ", choisi", "")',
                                 Fill='=If(gNav.Etage = ThisItem.Code, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectEtageBarre': rect(0, 0, 3, f'{G}.R', '=If(gNav.Etage = ThisItem.Code, gPal.Chaud, gPal.Transparent)')},
        {f'{P}_lblEtageCode': lbl('=ThisItem.Code', 20, 0, 60, f'{G}.R', 11, '=If(gNav.Etage = ThisItem.Code, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold')},
        {f'{P}_lblEtageH': lbl('=EtageHumain(ThisItem.Code)', 80, 0, 120, f'{G}.R', 10, '=gPal.Encre2', Visible=f'={G}.R >= 30')},
        {f'{P}_lblEtageN': lbl(f'=With({{e: LookUp(colEtagesLus, Cle = {cle})}}, If(IsBlank(e), "", e.N & If(e.N > 1, " locaux", " local")))', 200, 0, 103, f'{G}.R', 10, '=gPal.Encre2',
                               Align='=Align.Right')},
    ]
    # deux tuiles : Locaux et Services pour le métier Locaux ; le métier choisi puis Locaux pour les autres
    loc_t = ('{k: "locaux", t: "Locaux", sub: With({e: LookUp(colEtagesLus, Cle = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/")}, '
             'If(IsBlank(e), "liste de l\'étage", e.N & If(e.N > 1, " locaux", " local"))), pret: true}')
    acces_items = ('=If(gNav.Metier = "locaux", Table(' + loc_t + ', {k: "services", t: "Services", sub: "m² et locaux", pret: true}), '
                   f'Table({{k: "metier", t: If(gNav.Metier = "incendie", "Incendie", {METIER}.Titre), sub: "en préparation", pret: false}}, ' + loc_t + '))')
    acces_tpl = [
        {f'{P}_btnAcces': bouton(0, 0, 'Parent.TemplateWidth - 6', 52,
                                 '=If(ThisItem.pret, Navigate(Scr_Etage, ScreenTransition.None), Set(gMsg, ThisItem.t & " à l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc & " : en préparation."))',
                                 '=ThisItem.t & " de l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc & ", " & ThisItem.sub',
                                 BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_lblAccesT': lbl('=ThisItem.t', 10, 7, 'Parent.TemplateWidth - 34', 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblAccesS': lbl('=ThisItem.sub', 10, 28, 'Parent.TemplateWidth - 34', 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_imgAcces': img('=IcoSvg("suivant", If(ThisItem.pret, gPal.HxAccentTexte, gPal.HxDiscret), false)', 'Parent.TemplateWidth - 26', 18, 16, 16)},
    ]
    carte_rows = (
        '=With({s: gCarte}, Filter(Table('
        '{l: "Code site", v: s.\'Code Site\' & If(IsBlank(s.\'Numero Site\'), "", " · n° " & s.\'Numero Site\'), sep: true}, '
        '{l: "Catégorie", v: s.Catégorie.Value, sep: false}, '
        f'{{l: "Pôle", v: {POLE_NOM}, sep: false}}, '
        '{l: "Statut", v: s.Statut.Value, sep: false}, '
        '{l: "Lieu-dit", v: s.Lieu_dit, sep: false}, '
        '{l: "Site parent", v: s.\'Site Parent\'.Value, sep: false}, '
        '{l: "Adresse", v: s.rue, sep: true}, '
        '{l: "Localité", v: Trim(s.CP & " " & s.ville) & If(IsBlank(s.pays), "", ", " & s.pays), sep: false}, '
        '{l: "Responsable de site", v: Concat(s.\'Responsable de Site\', DisplayName, ", "), sep: true}, '
        '{l: "Prévention", v: s.\'Responsable Prévention\'.DisplayName, sep: false}, '
        '{l: "Maintenance", v: s.\'Responsable Maintenance\'.DisplayName, sep: false}, '
        '{l: "Sécurité", v: s.\'Responsable Sécurité\'.DisplayName, sep: false}, '
        '{l: "Signalisation", v: s.\'Référent Signalisation\'.DisplayName, sep: false}, '
        '{l: "BIM", v: Concat(s.\'Responsable BIM\', DisplayName, ", "), sep: false}, '
        '{l: "Pharmacie", v: s.Pharmacie, sep: true}, '
        '{l: "Dispatching maintenance", v: s.\'Dispatching Maintenance\'.Value, sep: false}, '
        '{l: "Évacuation", v: If(IsBlank(s.\'Statut Evac\'.Value), "", s.\'Statut Evac\'.Value & If(IsBlank(s.\'Date statut Evac\'), "", ", depuis le " & Text(s.\'Date statut Evac\', "d mmmm yyyy"))), sep: true}'
        '), !(l = "Site parent" && IsBlank(v))))')
    carte_tpl = [
        {f'{P}_rectCarteSep': rect(0, 0, 480, 1, '=gPal.Trait', Visible='=ThisItem.sep')},
        {f'{P}_lblCarteL': lbl('=ThisItem.l', 0, 4, 172, 22, 10, '=gPal.Encre2')},
        {f'{P}_lblCarteV': lbl('=Coalesce(ThisItem.v, "Non renseigné")', 178, 4, 302, 22, 11, '=If(IsBlank(ThisItem.v), gPal.Encre2, gPal.Encre)', Wrap='=false')},
    ]
    lire_carte = "Set(gT2, Now()); Set(gCarte, LookUp('Liste des sites', ID = gNav.SiteId)); Set(gMsCarte, DateDiff(gT2, Now(), TimeUnit.Milliseconds)); Trace(\"MIHA mesure : carte du site\", TraceSeverity.Information, {ms: gMsCarte})"
    ouvrir_carte = f'=If(locCarte, UpdateContext({{locCarte: false}}), {lire_carte}; UpdateContext({{locCarte: true}}))'
    sans = 'CountRows(gBlocs) = 0'
    voir_coupe = (f'=Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); UpdateContext({{{G}: GeoCoupe(gBlocs), locCarte: false}}); '
                  f'If({sans}, {lire_carte}; UpdateContext({{locCarte: true}}))')
    ch = [
        {f'{P}_lblTitre': lbl(f'={SITE_NOM}', 88, 76, 700, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl('=LookUp(colSites, ID = gNav.SiteId, ville) & " · " & gNav.Site & " · " & EtenduTexte(gBlocs)', 88, 114, 740, 22, 11, '=gPal.Encre2')},
        {f'{P}_lblAucun': lbl(f'=If({sans}, "Aucun bloc encodé pour ce site dans les Business Units : pas de coupe. Sa carte d\'identité est ouverte.", '
                              '"Choisissez un bloc : ses étages s\'ouvrent à droite.")', 88, 148, 760, 24, 11, '=gPal.Encre',
                              Visible=f'=IsBlank(gNav.Bloc) || {sans}')},
        {f'{P}_imgCoupe': img(f'=CoupeSvg(gBlocs, {G}, gNav.Bloc, gNav.Etage, gSombre)', 56, 178, 986, 460, ImagePosition='=ImagePosition.Fill',
                              AccessibleLabel='="Coupe schématique de " & ' + SITE_NOM, DisplayMode='=DisplayMode.View')},
        {f'{P}_galTours': C('Gallery@2.15.0', {'Items': tours_items, 'X': f'=56 + {G}.X0', 'Y': '=178', 'Width': f'=Max(1, CountRows(gBlocs)) * {G}.P',
                                               'Height': '=460', 'TemplateSize': f'={G}.P', 'TemplatePadding': '=0',
                                               'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': f'=!({sans})',
                                               'AccessibleLabel': '="Blocs de " & ' + SITE_NOM + ' & ", par ordre alphabétique"'}, tour_tpl, 'Horizontal')},
        {f'{P}_lblN00': lbl('="N00"', f'56 + {G}.X0 - 52', f'178 + {G}.T0 + ({G}.H0 + 1) * {G}.R - RoundDown(({G}.R + 16) / 2, 0)', 40, 16, 10, '=gPal.Encre2',
                            '=FontWeight.Semibold', Visible=f'=!({sans})')},
        {f'{P}_lblLegende': lbl(f'="Coupe sans échelle, blocs par ordre alphabétique" & If(CountRows(gBlocs) > 12, " · survolez une tour pour son nom", "")',
                                88, 656, 700, 20, 10, '=gPal.Encre2', Visible=f'=!({sans})')},
        # Carte d'identité
        {f'{P}_btnCarte': bouton(840, 78, 170, 40, ouvrir_carte, '=If(locCarte, "Fermer la carte d\'identité", "Carte d\'identité du site")',
                                 BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgCarte': img('=IcoSvg("carte", gPal.HxEncre, false)', 854, 88, 20, 20)},
        {f'{P}_lblCarte': lbl('="Carte d\'identité"', 882, 78, 124, 40, 11, '=gPal.Encre')},
        # Panneau de droite
        {f'{P}_rectAside': rect(1042, 56, 324, H - 56, '=gPal.Surface')},
        {f'{P}_rectAsideBord': rect(1042, 56, 1, H - 56, '=gPal.Trait')},
        {f'{P}_lblRienT': lbl(f'={METIER}.Titre', 1062, 78, 284, 26, 15, '=gPal.Encre', '=FontWeight.Semibold', Visible='=IsBlank(gNav.Bloc)', Role='=TextRole.Heading2')},
        {f'{P}_lblRien1': lbl(f'={METIER}.Desc', 1062, 112, 284, 66, 11, '=gPal.Encre', Visible='=IsBlank(gNav.Bloc)', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblRien2': lbl(f'=If({METIER}.Pret, "Choisissez un bloc sur la coupe, puis un étage : ses locaux et ses services s\'ouvrent en une seule lecture.", '
                              '"Le calque de ce métier sur la coupe est en préparation. Les locaux de chaque étage restent accessibles.")',
                              1062, 184, 284, 60, 10, '=gPal.Encre2', Visible='=IsBlank(gNav.Bloc)', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblBlocT': lbl('="Bloc " & gNav.Bloc & " · " & gNav.Etage', 1062, 70, 220, 26, 15, '=gPal.Encre', '=FontWeight.Semibold',
                              Visible='=!IsBlank(gNav.Bloc)', Role='=TextRole.Heading2')},
        {f'{P}_lblFermer': lbl('="Fermer"', 1290, 70, 56, 26, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Right', Visible='=!IsBlank(gNav.Bloc)',
                               OnSelect='=Set(gNav, Patch(gNav, {Bloc: "", Etage: "", Local: ""}))', TabIndex='=0')},
        {f'{P}_lblHumain': lbl('=EtageHumain(gNav.Etage)', 1062, 96, 284, 22, 11, '=gPal.Encre2', Visible='=!IsBlank(gNav.Bloc)')},
        {f'{P}_galAcces': C('Gallery@2.15.0', {'Items': acces_items, 'X': '=1062', 'Y': '=122', 'Width': '=294', 'Height': '=52', 'TemplateSize': '=52',
                                               'TemplatePadding': '=0', 'WrapCount': '=2', 'ShowScrollbar': '=false',
                                               'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': '=!IsBlank(gNav.Bloc)',
                                               'AccessibleLabel': '="Accès à l\'étage"'}, acces_tpl, 'Vertical')},
        {f'{P}_rectBande': rect(1043, f'179 + {G}.T0 + ({G}.H0 + 1) * {G}.R', 323, f'-{G}.L0 * {G}.R + 9',
                                '=If(gSombre, ColorValue("#0A1517"), ColorValue("#E3EAEB"))', Visible=f'=!IsBlank(gNav.Bloc) && {G}.L0 < 0')},
        {f'{P}_galEtages': C('Gallery@2.15.0', {'Items': et_items, 'X': '=1043',
                                                'Y': f'=178 + {G}.T0 + ({G}.H0 - LookUp(gBlocs, Bloc = gNav.Bloc, RangMax)) * {G}.R',
                                                'Width': '=323', 'Height': f'=CountRows(Self.AllItems) * {G}.R', 'TemplateSize': f'={G}.R', 'TemplatePadding': '=0',
                                                'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': '=!IsBlank(gNav.Bloc)',
                                                'AccessibleLabel': '="Étages du bloc " & gNav.Bloc & ", du plus haut au plus bas"'}, et_tpl, 'Vertical')},
        {f'{P}_rectSol': rect(1043, f'177 + {G}.T0 + ({G}.H0 + 1) * {G}.R', 323, 2, '=gPal.Encre2', Visible='=!IsBlank(gNav.Bloc)')},
        # Carte d'identité (au-dessus de la coupe)
        {f'{P}_rectCarteFond': rect(498, 128, 520, 'Min(620, 92 + cou_galCarte.AllItemsCount * 28)', '=gPal.Surface', BorderColor='=gPal.TraitFort',
                                    BorderThickness='=1', Visible='=locCarte')},
        {f'{P}_lblCarteOv': lbl('="Carte d\'identité · Liste des sites"', 518, 144, 430, 18, 10, '=gPal.Encre2', '=FontWeight.Semibold', Visible='=locCarte')},
        {f'{P}_lblCarteNom': lbl("=Coalesce(gCarte.'nom complèt', " + SITE_NOM + ')', 518, 164, 440, 44, 13, '=gPal.Encre', '=FontWeight.Semibold',
                                 Visible='=locCarte', Role='=TextRole.Heading2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_imgCarteFermer': img('=IcoSvg("fermer", gPal.HxEncre, false)', 968, 140, 36, 36, Visible='=locCarte', PaddingTop='=9', PaddingBottom='=9',
                                    PaddingLeft='=9', PaddingRight='=9', HoverFill='=gPal.Survol', OnSelect='=UpdateContext({locCarte: false})',
                                    AccessibleLabel='="Fermer la carte d\'identité"', TabIndex='=0')},
        {f'{P}_galCarte': C('Gallery@2.15.0', {'Items': carte_rows, 'X': '=518', 'Y': '=212', 'Width': '=480', 'Height': '=Min(520, CountRows(Self.AllItems) * 28)',
                                               'TemplateSize': '=28', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': '=locCarte', 'AccessibleLabel': '="Carte d\'identité du site"'}, carte_tpl, 'Vertical')},
        # relecture du site (ouverture, ou recherche vers un autre site depuis cet écran)
        {f'{P}_btnVoir': lbl('=""', 1, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=voir_coupe)},
    ] + statut(P, 32, 128) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                        (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'), (SITE_NOM, None)]) \
        + rail(P, 'true', True) + dialogue(P, 'false')
    vis = ecran_vis('Set(gRail, false); Set(gDlgMetier, Blank())', voir_coupe[1:])
    return emit_screen('Scr_Coupe', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- lecture d'un étage (partagée par Scr_Etage et Scr_Local)
CLE_ETAGE = 'gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"'


def charge_etage():
    return ('=With({k: ' + CLE_ETAGE + '}, Set(gT1, Now()); Set(gChargeEtage, true); '
            'If(CountRows(colLocaux) > 3000, Clear(colLocaux); Clear(colEtagesLus)); '
            'Set(gCleEtage, k); '
            "IfError(ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, gCleEtage))); RemoveIf(colLocaux, StartsWith(Title, k)); Collect(colLocaux, colTmp); "
            'RemoveIf(colEtagesLus, Cle = k); Collect(colEtagesLus, {Cle: k, Quand: Now(), N: CountRows(colTmp), Ms: DateDiff(gT1, Now(), TimeUnit.Milliseconds)}); Clear(colTmp), '
            'Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser.")); '
            'Set(gMsEtage, DateDiff(gT1, Now(), TimeUnit.Milliseconds)); Trace("MIHA mesure : lecture d un étage", TraceSeverity.Information, {ms: gMsEtage}); Set(gChargeEtage, false); Set(gEtageVu, k))')


PRISME_LIRE = ("If(!gPrismeLu, IfError(ClearCollect(colPrisme, Filter(PRISME, 'Est le dernier'.Value = \"Oui\")); Set(gPrismeLu, true), "
               'Set(gPrismeLu, true); Set(gMsg, "PRISME n\'a pas pu être lu : pas de plan d\'étage.")))')
PLAN = ('Set(gPlan, With({x: Filter(colPrisme, BU.Value = gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage)}, '
        "With({a: First(Sort(Filter(x, Disc_Type.Value = \"ARC-PAR\"), 'Date de l''indice', SortOrder.Descending))}, "
        "If(IsBlank(a), First(Sort(Filter(x, Disc_Type.Value = \"ARC-SER\"), 'Date de l''indice', SortOrder.Descending)), a))))")


def voir_etage(P):
    """Relit l'étage s'il n'est pas frais (10 min), recalcule les blocs du site et le plan PRISME."""
    return (f'=Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); {PRISME_LIRE}; {PLAN}; '
            f'If(IsBlank(LookUp(colEtagesLus, Cle = {CLE_ETAGE} && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), '
            + charge_etage()[1:] + f', Set(gEtageVu, {CLE_ETAGE}))')


def carte_plan(P, x, y, w, h_img):
    """Plan d'architecture du dernier indice (PRISME) de l'étage : vignette, indice, ouverture."""
    return [
        {f'{P}_lblPlanT': lbl('="Plan d\'architecture"', x, y, w, 22, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_lblPlanS': lbl('=If(IsBlank(gPlan), "", "Indice " & gPlan.Indice & " · " & Text(gPlan.\'Date de l\'\'indice\', "dd/mm/yyyy") & " · " & gPlan.Disc_Type.Value)',
                              x, y + 22, w, 20, 10, '=gPal.Encre2', Visible='=!IsBlank(gPlan)')},
        {f'{P}_imgPlan': img('=gPlan.Miniature.Large', x, y + 46, w, h_img, Fill='=gPal.Fond', BorderColor='=gPal.Trait', BorderThickness='=1',
                             ImagePosition='=ImagePosition.Fit', Visible='=!IsBlank(gPlan)', OnSelect="=Launch(gPlan.'Lien vers l’élément')", TabIndex='=0',
                             AccessibleLabel='="Plan d\'architecture de l\'étage " & gNav.Etage & ", indice " & gPlan.Indice & ". Ouvrir le PDF"',
                             Tooltip='="Ouvrir le plan (PDF)"')},
        {f'{P}_lblPlanOuvrir': lbl('="Ouvrir le plan (PDF)"', x, y + 50 + h_img, 160, 24, 11, '=gPal.AccentTexte', Underline='=true',
                                   Visible='=!IsBlank(gPlan)', OnSelect="=Launch(gPlan.'Lien vers l’élément')", TabIndex='=0')},
        {f'{P}_lblPlanVide': lbl('=If(!gPrismeLu, "Lecture de PRISME…", "Pas de plan d\'architecture « dernier indice » dans PRISME pour cet étage.")',
                                 x, y + 26, w, 44, 11, '=gPal.Encre2', Visible='=IsBlank(gPlan)', VerticalAlign='=VerticalAlign.Top')},
    ]


# filtre posé par un résultat de recherche (service ou nom de local) à l'ouverture de l'étage
FILTRE_RECH = ('If(!IsBlank(gFiltre.Valeur), If(gFiltre.Nature = "Service", UpdateContext({locService: gFiltre.Valeur, locNom: ""}), '
               'UpdateContext({locService: Blank(), locNom: gFiltre.Valeur})); Reset(eta_txtFiltre); Set(gFiltre, Blank()))')

# ---------------------------------------------------------------- Scr_Etage : liste des locaux, plan, services
def scr_etage():
    P = 'eta'
    lus = f'LookUp(colEtagesLus, Cle = {CLE_ETAGE})'
    serv = 'Coalesce(Service, "(sans service)")'
    base = f'Filter(colLocaux, StartsWith(Title, {CLE_ETAGE}))'
    filt = (f'Filter(colLocaux, StartsWith(Title, {CLE_ETAGE}) && (IsBlank(locService) || {serv} = locService) && '
            f"(IsBlank({P}_txtFiltre.Text) || {P}_txtFiltre.Text in Title || {P}_txtFiltre.Text in 'Nom local' || {P}_txtFiltre.Text in Service))")
    num = 'Last(Split(ThisItem.Title, "/")).Value'
    coche = 'ThisItem.ID in colSel.ID'
    row_tpl = [
        {f'{P}_btnLigne': bouton(0, 0, 'Parent.TemplateWidth', 36,
                                 f'=If(locSel, If({coche}, RemoveIf(colSel, ID = ThisItem.ID), Collect(colSel, {{ID: ThisItem.ID}})), '
                                 f'Set(gNav, Patch(gNav, {{Local: {num}}})); Navigate(Scr_Local, ScreenTransition.None))',
                                 f'=If(locSel, If({coche}, "Désélectionner", "Sélectionner") & " le local ", "Ouvrir la fiche du local ") & {num} & ", " & '
                                 f'Coalesce(ThisItem.\'Nom local\', "sans nom") & ", " & Coalesce(ThisItem.Service, "sans service")',
                                 Fill=f'=If(locSel && {coche}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectLigneSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_rectCoche': rect(6, 10, 16, 16, f'=If({coche}, gPal.AccentTexte, gPal.Transparent)', BorderColor='=gPal.Encre2', BorderThickness='=1',
                                Visible='=locSel')},
        {f'{P}_imgCoche': img('=IcoSvg("valider", gPal.HxSurAccent, false)', 7, 11, 14, 14, Visible=f'=locSel && {coche}')},
        {f'{P}_lblNum': lbl(f'={num}', 28, 0, 52, 36, 11, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblNomL': lbl("=ThisItem.'Nom local'", 84, 0, 210, 36, 11, "=If(ThisItem.'Existe?' = \"Non\", gPal.Encre2, gPal.Encre)", Wrap='=false')},
        {f'{P}_lblServ': lbl('=ThisItem.Service', 306, 0, 210, 36, 11, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblM2': lbl('=NbFr(ThisItem.Surface)', 520, 0, 60, 36, 11, '=gPal.Encre', Align='=Align.Right')},
    ]
    serv_items = (f'=With({{f: {base}}}, With({{tot: Sum(f, Surface)}}, SortByColumns(ForAll(Distinct(f, {serv}) As s, '
                  f'With({{m: Filter(f, {serv} = s.Value)}}, {{Service: s.Value, N: CountRows(m), M2: Coalesce(Sum(m, Surface), 0), SansM2: CountIf(m, IsBlank(Surface)), '
                  'Part: Coalesce(Sum(m, Surface), 0) / Max(Coalesce(tot, 0), 1)})), "M2", SortOrder.Descending, "N", SortOrder.Descending)))')
    serv_tpl = [
        {f'{P}_btnServ': bouton(0, 0, 'Parent.TemplateWidth', 46, '=UpdateContext({locService: If(locService = ThisItem.Service, Blank(), ThisItem.Service)})',
                                '=ThisItem.Service & ", " & ThisItem.N & " locaux, " & Text(ThisItem.M2, "# ##0") & " mètres carrés, " & '
                                'Text(ThisItem.Part * 100, "0") & " pour cent de l\'étage" & If(locService = ThisItem.Service, ", filtre actif", "")',
                                Fill='=If(locService = ThisItem.Service, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectServSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblServNom': lbl('=ThisItem.Service', 16, 4, 220, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblServChiffres': lbl('=ThisItem.N & If(ThisItem.N > 1, " locaux", " local") & " · " & Text(ThisItem.M2, "# ##0") & " m²" & '
                                     'If(ThisItem.SansM2 > 0, " · " & ThisItem.SansM2 & " sans surface", "")', 16, 24, 230, 20, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_rectServFond': rect(250, 20, 72, 6, '=gPal.Ligne')},
        {f'{P}_rectServBarre': rect(250, 20, 'Max(1, 72 * ThisItem.Part)', 6, '=gPal.Barre')},
        {f'{P}_lblServPart': lbl('=Text(ThisItem.Part * 100, "0") & " %"', 250, 26, 72, 18, 10, '=gPal.Encre2', Align='=Align.Right')},
    ]
    niv_items = ('=With({r: LookUp(gBlocs, Bloc = gNav.Bloc)}, If(IsBlank(r), Blank(), '
                 'ForAll(Sequence(r.RangMax - r.RangMin + 1), {Code: CodeEtage(r.RangMax - Value + 1)})))')
    niv_cle = 'gNav.Site & "/" & gNav.Bloc & "/" & ThisItem.Code & "/"'
    niv_tpl = [
        {f'{P}_btnNiv': bouton(0, 0, 270, 36, '=Set(gNav, Patch(gNav, {Etage: ThisItem.Code, Local: ""})); UpdateContext({locService: Blank()}); Clear(colSel); '
                               f'Reset({P}_txtFiltre); Select({P}_btnVoir)',
                               '="Étage " & ThisItem.Code & ", " & Lower(EtageHumain(ThisItem.Code)) & If(gNav.Etage = ThisItem.Code, ", ouvert", "")',
                               Fill='=If(gNav.Etage = ThisItem.Code, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectNivBarre': rect(0, 0, 3, 36, '=If(gNav.Etage = ThisItem.Code, gPal.Chaud, gPal.Transparent)')},
        {f'{P}_lblNivCode': lbl('=ThisItem.Code', 16, 0, 60, 36, 11, '=If(gNav.Etage = ThisItem.Code, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold')},
        {f'{P}_lblNivH': lbl('=EtageHumain(ThisItem.Code)', 76, 0, 120, 36, 10, '=gPal.Encre2')},
        {f'{P}_lblNivN': lbl(f'=With({{e: LookUp(colEtagesLus, Cle = {niv_cle})}}, If(IsBlank(e), "", e.N & ""))', 196, 0, 60, 36, 10, '=gPal.Encre2',
                             Align='=Align.Right')},
    ]
    pn = lambda nom, x, w: {f'{P}_rect{nom}': rect(x, 144, w, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')}
    sel_util = ('=Set(gUtil, ForAll(Filter(colLocaux, ID in colSel.ID), {ID: ID, Code: Title, NomAvant: Coalesce(\'Nom local\', ""), '
                'ServAvant: Coalesce(Service, "")})); Navigate(Scr_Utilisation, ScreenTransition.None)')
    ch = [
        {f'{P}_btnSite': bouton(72, 72, f'LargeurTexte({SITE_NOM}, 11, false) + 54', 40, '=Navigate(Scr_Coupe, ScreenTransition.None)', '="Revenir à la coupe de " & ' + SITE_NOM,
                                BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgSite': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblSite': lbl(f'={SITE_NOM}', 106, 72, f'LargeurTexte({SITE_NOM}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblLieu': lbl('="Bloc " & gNav.Bloc & " · " & gNav.Etage', f'{P}_btnSite.X + {P}_btnSite.Width + 20', 64, 400, 34, 21, '=gPal.Encre',
                             '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblLieuH': lbl('=EtageHumain(gNav.Etage)', f'{P}_btnSite.X + {P}_btnSite.Width + 20', 98, 400, 20, 10, '=gPal.Encre2')},
        {f'{P}_lblLu': lbl(f'=If(gChargeEtage, "Lecture en cours…", With({{e: {lus}}}, If(IsBlank(e), "", e.N & " locaux · lus à " & Text(e.Quand, "hh:mm"))))',
                           880, 72, 320, 40, 10, '=gPal.Encre2', Align='=Align.Right', Live='=Live.Polite')},
        {f'{P}_lblActualiser': lbl('="Actualiser"', 1216, 72, 90, 40, 11, '=gPal.AccentTexte', Underline='=true', OnSelect=f'=Select({P}_btnCharger)',
                                   TabIndex='=0', DisplayMode='=If(gChargeEtage, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # Étages
        pn('Nav', 72, 272),
        {f'{P}_lblBloc': lbl('="Bloc"', 88, 160, 60, 36, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_ddBloc': C('Classic/DropDown@2.3.1', {
            'Items': '=gBlocs', 'Default': '=gNav.Bloc', 'X': '=150', 'Y': '=160', 'Width': '=178', 'Height': '=36',
            'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'ChevronBackground': '=gPal.Fond', 'ChevronFill': '=gPal.Encre2', 'HoverFill': '=gPal.Survol', 'SelectionFill': '=gPal.Actif',
            'PressedFill': '=gPal.Actif', 'AccessibleLabel': '="Bloc"',
            'OnChange': '=Set(gNav, Patch(gNav, {Bloc: Self.Selected.Bloc, Etage: If(Self.Selected.RangMin <= 0 && Self.Selected.RangMax >= 0, "N00", '
                        'CodeEtage(Self.Selected.RangMax)), Local: ""})); UpdateContext({locService: Blank()}); Clear(colSel); Select(' + P + '_btnVoir)'})},
        {f'{P}_galNiv': C('Gallery@2.15.0', {'Items': niv_items, 'X': '=73', 'Y': '=210', 'Width': '=270', 'Height': '=536', 'TemplateSize': '=36',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'AccessibleLabel': '="Étages du bloc " & gNav.Bloc & ", du plus haut au plus bas"'}, niv_tpl, 'Vertical')},
        # Locaux
        pn('Liste', 360, 614),
        {f'{P}_lblListeT': lbl(f'=With({{e: {lus}}}, If(IsBlank(e), "Locaux de l\'étage", e.N & If(e.N > 1, " locaux", " local")))', 384, 162, 200, 26, 15, '=gPal.Encre', '=FontWeight.Semibold',
                               Role='=TextRole.Heading2')},
        {f'{P}_lblListeD': lbl(f'=If({lus}.N >= 2000, "Liste incomplète : plus de 2 000 locaux.", locSel, CountRows(colSel) & If(CountRows(colSel) > 1, " sélectionnés", " sélectionné") & " : cochez les locaux", '
                               f'!IsBlank(locService), "Service : " & locService & " (" & CountRows({filt}) & ")", '
                               f'IsBlank({P}_txtFiltre.Text), "Un clic ouvre la fiche du local", CountRows({filt}) & " correspondent au filtre")',
                               384, 188, 330, 20, 10, f'=If({lus}.N >= 2000, gPal.Danger, gPal.Encre2)', Wrap='=false')},
        {f'{P}_btnSel': bouton(592, 164, 112, 36, '=UpdateContext({locSel: !locSel}); Clear(colSel)',
                               '=If(locSel, "Quitter la sélection", "Sélectionner des locaux pour changer leur utilisation")',
                               BorderColor='=If(locSel, gPal.AccentTexte, gPal.Bouton)', BorderThickness='=1')},
        {f'{P}_lblSel': lbl('=If(locSel, "Terminer", "Sélectionner")', 592, 164, 112, 36, 11, '=gPal.Encre', Align='=Align.Center')},
        {f'{P}_txtFiltre': C('Classic/TextInput@2.3.2', {
            'X': '=714', 'Y': '=164', 'Width': '=236', 'Height': '=36', 'Default': '=Coalesce(locNom, "")', 'HintText': '="Filtrer : numéro, nom, service"', 'Font': FONT, 'Size': '=11',
            'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=12', 'DelayOutput': '=true',
            'AccessibleLabel': '="Filtrer les locaux de l\'étage"'})},
        {f'{P}_lblHNum': lbl('="N°"', 388, 220, 48, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblHNom': lbl('="Nom"', 444, 220, 210, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblHServ': lbl('="Service"', 666, 220, 210, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblHM2': lbl('="m²"', 880, 220, 60, 34, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right')},
        {f'{P}_galLocaux': C('Gallery@2.15.0', {'Items': f'=SortByColumns({filt}, "Title")', 'X': '=361', 'Y': '=254', 'Width': '=612', 'Height': '=454',
                                                'TemplateSize': '=36', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                                'BorderThickness': '=0', 'AccessibleLabel': '="Locaux de l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc'},
                             row_tpl, 'Vertical')},
        {f'{P}_lblVide': lbl(f'=If(gChargeEtage, "Lecture des locaux de l\'étage…", "Aucun local encodé à cet étage dans HEL-ISE.")', 384, 270, 560, 24, 11,
                             '=gPal.Encre2', Visible=f'=IsEmpty({P}_galLocaux.AllItems) && IsBlank({P}_txtFiltre.Text) && IsBlank(locService)')},
        {f'{P}_lblPied': lbl(f'="Surface : " & Text(Coalesce(Sum({filt}, Surface), 0), "# ##0") & " m²" & If(IsBlank(locService) && IsBlank({P}_txtFiltre.Text), " pour l\'étage", " pour la sélection")'
                             f' & With({{e: {lus}}}, If(IsBlank(e.Ms), "", " · lecture en " & e.Ms & " ms"))', 384, 716, 360, 24, 10,
                             '=gPal.Encre2', Visible='=!locSel')},
        {f'{P}_btnUtil': bouton(752, 712, 206, 34, sel_util, '="Changer l\'utilisation des " & CountRows(colSel) & " locaux sélectionnés"',
                                Fill='=gPal.AccentTexte', Visible='=locSel', DisplayMode='=If(IsEmpty(colSel), DisplayMode.Disabled, DisplayMode.Edit)', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)')},
        {f'{P}_lblUtil': lbl('="Changer l\'utilisation (" & CountRows(colSel) & ")"', 752, 712, 206, 34, 11, '=gPal.SurAccent', '=FontWeight.Semibold',
                             Align='=Align.Center', Visible='=locSel')},
        # Plan et services
        pn('Droite', 990, 360),
    ] + carte_plan(P, 1010, 160, 320, 128) + [
        {f'{P}_rectServSepH': rect(1006, 372, 328, 1, '=gPal.Trait')},
        {f'{P}_lblServT': lbl('="Services de l\'étage"', 1010, 384, 220, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_lblServEff': lbl('="Tout afficher"', 1240, 384, 90, 24, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Right',
                                Visible='=!IsBlank(locService)', OnSelect='=UpdateContext({locService: Blank()})', TabIndex='=0')},
        {f'{P}_lblServS': lbl(f'=With({{n: {P}_galServices.AllItemsCount}}, n & If(n > 1, " services", " service")) & " · " & Text(Coalesce(Sum({base}, Surface), 0), "# ##0") & " m² renseignés · un clic filtre la liste"',
                              1010, 408, 320, 20, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_galServices': C('Gallery@2.15.0', {'Items': serv_items, 'X': '=1000', 'Y': '=434', 'Width': '=340', 'Height': '=310', 'TemplateSize': '=46',
                                                  'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                                  'AccessibleLabel': '="Services de l\'étage, par surface décroissante"'}, serv_tpl, 'Vertical')},
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=charge_etage())},
        {f'{P}_btnVoir': lbl('=""', 1, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=voir_etage(P) + '; ' + FILTRE_RECH)},
    ] + statut(P, 32, 76) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                       (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
                                       (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
                                       ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', None)]) \
        + rail(P, 'true', True) + dialogue(P, 'If(gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None))')
    vis = ecran_vis('Set(gRail, false); Set(gDlgMetier, Blank()); UpdateContext({locService: Blank(), locSel: false, locNom: ""}); Clear(colSel)', voir_etage(P)[1:], FILTRE_RECH)
    return emit_screen('Scr_Etage', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis, 'OnHidden': f'=Reset({P}_txtFiltre)'}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Local : toutes les informations, influences, plan, journal, édition
# (k, libellé, type, modifiable, colonne HEL-ISE ou formule de lecture)
#   types : titre, texte, nombre, choix (colonne Choix), ouinon (Choix Oui/Non), bool (Oui/Non booléen), txtouinon (texte « Oui »/« Non »)
SECU = ['feu', 'elec', 'amiante', 'dang', 'rx', 'ctrl', 'surv']
COLS = [
    [('', 'Identité', 'titre', False, None),
     ('nom', 'Nom du local', 'texte', False, "'Nom local'"),
     ('service', 'Service', 'texte', False, 'Service'),
     ('dep', 'Département', 'texte', True, "'Nom du Département'"),
     ('existe', 'Existe', 'txtouinon', True, "'Existe?'"),
     ('code', 'Code', 'texte', False, 'Code'),
     ('bu', 'BU', 'texte', False, 'BU'),
     ('itemid', 'Item_ID', 'lecture', False, 'If(IsBlank(l.Item_ID), "", Text(l.Item_ID))'),
     ('hap', 'Titre HAP', 'texte', True, 'Titre_HAP'),
     ('', 'Usage', 'titre', False, None),
     ('type', 'Type de local', 'choix', True, "'Type de local'"),
     ('sol', 'Type de sol', 'choix', True, "'Type de Sol'")],
    [('', 'Dimensions', 'titre', False, None),
     ('surface', 'Surface (m²)', 'nombre', True, 'Surface'),
     ('perim', 'Périmètre (m)', 'nombre', True, 'Périmètre'),
     ('hsp', 'Hauteur sous plafond (m)', 'nombre', True, "'Hauteur Sous plafond'"),
     ('nbpers', 'Personnes', 'nombre', True, "'Nombre de personnes?'"),
     ('nblit', 'Lits', 'nombre', True, 'NbLit'),
     ('nbfaut', 'Fauteuils', 'nombre', True, 'NbFaut'),
     ('', 'Technique', 'titre', False, None),
     ('clim', 'Climatisé', 'ouinon', True, "'Climatisé?'"),
     ('extr', 'Extraction', 'bool', True, 'Extraction'),
     ('ge', "Groupe d'extraction", 'texte', True, 'Nom_GE'),
     ('puls', 'Pulsion', 'bool', True, 'Pulsion'),
     ('gp', 'Groupe de pulsion', 'texte', True, 'Nom_GP')],
    [('', 'Sécurité', 'titre', False, None),
     ('feu', 'Protection incendie', 'choix', True, "'Degré de protection incendie'"),
     ('elec', 'Protection électrique', 'choix', True, "'Degré de protection électrique'"),
     ('amiante', 'Amiante', 'ouinon', True, 'Amiante'),
     ('dang', 'Produits dangereux', 'ouinon', True, "'Produit Dangereux?'"),
     ('rx', 'RX', 'ouinon', True, "'RX?'"),
     ('ctrl', 'Contrôlé', 'ouinon', True, "'Contrôlé?'"),
     ('surv', 'Surveillé', 'ouinon', True, "'Surveillé?'"),
     ('', 'Projet', 'titre', False, None),
     ('pid', 'Projet', 'lecture', False, 'l.Project_Info.Value'),
     ('numfm', 'N° FM', 'lecture', False, 'pr.NumFM'),
     ('pdesc', 'Description', 'lecture', False, 'pr.Description')],
]
NLIG = max(len(c) for c in COLS)


def _lire(typ, col):
    if typ == 'nombre':
        return f'NbFr(l.{col})'
    if typ in ('choix', 'ouinon'):
        return f'l.{col}.Value'
    if typ == 'bool':
        return f'If(IsBlank(l.{col}), "", If(l.{col}, "Oui", "Non"))'
    if typ == 'lecture':
        return col
    return f'l.{col}'


def _opts(typ, col):
    if typ == 'choix':
        return f'";" & Concat(Choices([@\'HEL-ISE\'].{col}), Value, ";")'
    if typ in ('ouinon', 'bool', 'txtouinon'):
        return '";Oui;Non"'
    return '""'


def fiche_fx():
    cas = []
    for c, champs in enumerate(COLS, 1):
        for r, (k, lib, typ, edit, col) in enumerate(champs, 1):
            v = '""' if typ == 'titre' else _lire(typ, col)
            t = 'texte' if typ == 'txtouinon' else typ
            t = 'ouinon' if typ in ('bool', 'txtouinon') else t
            if typ == 'lecture':
                t = 'texte'
            cas.append(f'{c * 100 + r}, {{k: {fx_str(k)}, lib: {fx_str(lib)}, typ: {fx_str(t if typ != "titre" else "titre")}, '
                       f'edit: {"true" if edit else "false"}, v: {v}, opts: {_opts(typ, col) if edit else chr(34) * 2}}}')
    vide = '{k: "", lib: "", typ: "vide", edit: false, v: "", opts: ""}'
    return ('ClearCollect(colFiche, With({l: LookUp(colLocaux, Title = gCleLocal), pr: gProjet}, ForAll(Sequence(' + str(NLIG * 3) + '), '
            'With({c: Mod(Value - 1, 3) + 1, r: RoundUp(Value / 3, 0)}, Switch(c * 100 + r, ' + ', '.join(cas) + ', ' + vide + ')))))')


def patch_fx():
    """Enregistrement de Patch : chaque champ modifiable reprend la valeur fraîche, sauf s'il figure dans colDiff."""
    parts = []
    for champs in COLS:
        for k, lib, typ, edit, col in champs:
            if not edit:
                continue
            d = f'With({{d: LookUp(colDiff, k = "{k}")}}, '
            if typ == 'nombre':
                val = 'If(IsBlank(d.Apres), Blank(), Value(Substitute(d.Apres, ",", "."), "en-US"))'
            elif typ in ('choix', 'ouinon'):
                val = 'If(IsBlank(d.Apres), Blank(), {Value: d.Apres})'
            elif typ == 'bool':
                val = 'd.Apres = "Oui"'
            else:
                val = 'd.Apres'
            parts.append(f'{col}: {d}If(IsBlank(d), frais.{col}, {val}))')
    return '{' + ', '.join(parts) + '}'


def scr_local():
    P = 'loc'
    LOCAL = 'LookUp(colLocaux, Title = gCleLocal)'
    num = 'Last(Split(ThisItem.Title, "/")).Value'
    infl = ('ClearCollect(colInflAff, ForAll(Sort(Distinct(colRefInfl, CodeFamille), Value) As f, With({i: LookUp(colInfl, CodeInfluence = f.Value && Local.Value = gCleLocal), '
            "fam: LookUp(colRefInfl, CodeFamille = f.Value)}, With({r: If(IsBlank(i), Blank(), LookUp(colRefInfl, ID = i.InfluenceSelectionnee.Id))}, "
            "{Fam: f.Value, Lib: fam.'LibelléFamille', Code: If(IsBlank(r), f.Value, r.CodeComplet), Val: If(IsBlank(r), \"non renseigné\", r.'LibelléCourt'), "
            'Normal: IsBlank(r) || r.EstValeurNormale.Value = "Oui", Saisi: !IsBlank(r)}))))')
    hist = ("ClearCollect(colHist, ForAll(colJournal, {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy hh:mm\"), Qui: 'Créé par'.DisplayName, "
            'Quoi: Champ & " : " & Coalesce(Avant, "vide") & " → " & Coalesce(Apres, "vide"), '
            'Pourquoi: Origine & If(IsBlank(Motif), "", " · " & Motif) & If(IsBlank(Demande), "", " · demande " & Demande)})); '
            "Collect(colHist, ForAll(Filter(colHelDet, !StartsWith(ID_Request, \"M\")), {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy\"), Qui: 'Créé par'.DisplayName, "
            "Quoi: \"Nom : \" & Room_Name & \" → \" & Room_Projete & \" · Service : \" & Service_Name & \" → \" & 'Service_Projeté', "
            'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))')
    extra = ('=Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLocalID, LookUp(colLocaux, Title = gCleLocal, ID)); '
             "Set(gProjetID, LookUp(colLocaux, Title = gCleLocal).Project_Info.Id); "
             "Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ID = gProjetID))); "
             'Concurrent('
             "If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))), "
             "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))), Clear(colInfl)), "
             "IfError(ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)), Clear(colJournal)), "
             "IfError(ClearCollect(colHelDet, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)), Clear(colHelDet))); "
             f'{fiche_fx()}; {infl}; {hist}')
    voir = (f'=Set(gCleLocal, CleLocal(gNav)); Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); {PRISME_LIRE}; {PLAN}; '
            f'If(IsBlank(LookUp(colEtagesLus, Cle = {CLE_ETAGE} && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), ' + charge_etage()[1:] + '); ' + extra[1:])
    relire = ('=Set(gMsg, ""); Clear(colDiff); ForAll(loc_galFiche.AllItems, If(edit && typ in ["texte", "nombre", "choix", "ouinon"], '
              'With({ap: If(typ in ["choix", "ouinon"], loc_ddVal.Selected.Value, Trim(loc_txtVal.Text))}, '
              'With({apn: If(typ = "nombre" && !IsBlank(ap), IfError(NbFr(Value(Substitute(ap, ",", "."), "en-US")), "#"), ap)}, '
              'If(Coalesce(apn, "") <> Coalesce(v, ""), Collect(colDiff, {k: k, lib: lib, typ: typ, Avant: v, Apres: apn})))))); '
              'If(IsEmpty(colDiff), Set(gMsg, "Aucun changement à écrire."), '
              'CountIf(colDiff, Apres = "#") > 0, Set(gMsg, "Nombre non compris : " & Concat(Filter(colDiff, Apres = "#"), lib, ", ") & ". Exemple : 41,2"), '
              'Reset(loc_ddMotif); Reset(loc_txtPrecision); UpdateContext({locRelire: true}))')
    motif = 'loc_ddMotif.Selected.Value & If(IsBlank(Trim(loc_txtPrecision.Text)), "", " : " & Trim(loc_txtPrecision.Text))'
    ecrire = ('=UpdateContext({locEcrit: true}); Set(gErr, ""); '
              "With({frais: LookUp('HEL-ISE', ID = gLocalID), lot: Text(Now(), \"yyyymmdd-hhmmss\") & \"-\" & gLocalID}, "
              f"If(frais.'Modifié' <> {LOCAL}.'Modifié', "
              "Set(gMsg, \"Ce local a été modifié par \" & frais.'Modifié par'.DisplayName & \" à \" & Text(frais.'Modifié', \"hh:mm\") & \" pendant votre saisie. Rien n'a été écrit : rechargez la fiche (Actualiser), puis recommencez.\"), "
              f"With({{r: IfError(Patch('HEL-ISE', frais, {patch_fx()}), Set(gErr, FirstError.Message); Blank())}}, "
              'If(IsBlank(r), Set(gMsg, "HEL-ISE n\'a pas été modifié : " & gErr), '
              'RemoveIf(colLocaux, ID = r.ID); Collect(colLocaux, r); '
              "IfError(Collect('MIHA - Journal des locaux', ForAll(colDiff, {Title: gCleLocal, LocalID: r.ID, Site: gNav.Site, Champ: lib, Avant: Avant, Apres: Apres, "
              f'Motif: {motif}, Origine: "Modification", Lot: lot, Demande: ""}})); Clear(colJournalAttente); '
              'Set(gMsg, CountRows(colDiff) & " changement" & If(CountRows(colDiff) > 1, "s", "") & If(CountRows(colDiff) > 1, " écrits", " écrit") & " dans HEL-ISE et au journal."), '
              f'ClearCollect(colJournalAttente, ForAll(colDiff, {{Title: gCleLocal, LocalID: r.ID, Site: gNav.Site, Champ: lib, Avant: Avant, Apres: Apres, Motif: {motif}, Origine: "Modification", Lot: lot, Demande: ""}})); '
              'Set(gMsg, "Local modifié dans HEL-ISE, mais le journal n\'a pas pu être écrit : utilisez « Réécrire le journal ».")); '
              'UpdateContext({locEdit: false, locRelire: false}); Select(loc_btnExtra))))); UpdateContext({locEcrit: false})')
    rejouer = ("=IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); Set(gMsg, \"Journal écrit.\"); Select(loc_btnExtra), "
               'Set(gMsg, "Journal toujours non écrit : " & FirstError.Message))')
    liste_tpl = [
        {f'{P}_btnL': bouton(0, 0, 'Parent.TemplateWidth', 32, f'=Set(gNav, Patch(gNav, {{Local: {num}}})); UpdateContext({{locEdit: false, locRelire: false}}); Select({P}_btnExtra)',
                             f'="Local " & {num} & ", " & Coalesce(ThisItem.\'Nom local\', "sans nom") & If(ThisItem.Title = gCleLocal, ", ouvert", "")',
                             Fill='=If(ThisItem.Title = gCleLocal, gPal.Actif, gPal.Transparent)', DisplayMode='=If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_rectLBarre': rect(0, 0, 3, 32, '=If(ThisItem.Title = gCleLocal, gPal.Chaud, gPal.Transparent)')},
        {f'{P}_lblLNum': lbl(f'={num}', 14, 0, 50, 32, 11, '=If(ThisItem.Title = gCleLocal, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold')},
        {f'{P}_lblLNom': lbl("=ThisItem.'Nom local'", 66, 0, 'Parent.TemplateWidth - 74', 32, 10, '=gPal.Encre2', Wrap='=false')},
    ]
    fiche_tpl = [
        {f'{P}_lblSec': lbl('=ThisItem.lib', 0, 12, 'Parent.TemplateWidth - 16', 22, 11, '=gPal.AccentTexte', '=FontWeight.Semibold',
                            Visible='=ThisItem.typ = "titre"', Role='=TextRole.Heading3')},
        {f'{P}_rectSec': rect(0, 36, 'Parent.TemplateWidth - 16', 1, '=gPal.Trait', Visible='=ThisItem.typ = "titre"')},
        {f'{P}_lblLib': lbl('=ThisItem.lib', 0, 0, 'Parent.TemplateWidth - 16', 16, 10, '=gPal.Encre2', Visible='=ThisItem.typ <> "titre" && ThisItem.typ <> "vide"', Wrap='=false',
                            PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblVal': lbl('=Coalesce(ThisItem.v, "à compléter")', 0, 17, 'Parent.TemplateWidth - 16', 22, 11,
                            '=If(IsBlank(ThisItem.v) || (locEdit && !ThisItem.edit), gPal.Encre2, gPal.Encre)',
                            Italic='=IsBlank(ThisItem.v)', Wrap='=false', Tooltip='=ThisItem.v',
                            Visible='=ThisItem.typ <> "titre" && ThisItem.typ <> "vide" && !(locEdit && ThisItem.edit)')},
        {f'{P}_txtVal': C('Classic/TextInput@2.3.2', {
            'X': '=0', 'Y': '=17', 'Width': '=Parent.TemplateWidth - 24', 'Height': '=23', 'Default': '=ThisItem.v', 'Font': FONT, 'Size': '=10',
            'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'FocusedBorderColor': '=gPal.Focus',
            'FocusedBorderThickness': '=2', 'PaddingLeft': '=6', 'PaddingTop': '=0', 'PaddingBottom': '=0',
            'Visible': '=locEdit && ThisItem.edit && ThisItem.typ in ["texte", "nombre"]', 'AccessibleLabel': '=ThisItem.lib'})},
        {f'{P}_ddVal': C('Classic/DropDown@2.3.1', {
            'Items': '=Split(ThisItem.opts, ";")', 'Default': '=ThisItem.v', 'X': '=0', 'Y': '=17', 'Width': '=Parent.TemplateWidth - 24', 'Height': '=23',
            'Font': FONT, 'Size': '=10', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'ChevronBackground': '=gPal.Champ', 'ChevronFill': '=gPal.ChampTexte', 'PaddingLeft': '=6', 'PaddingTop': '=0', 'PaddingBottom': '=0',
            'Visible': '=locEdit && ThisItem.edit && ThisItem.typ in ["choix", "ouinon"]', 'AccessibleLabel': '=ThisItem.lib'})},
    ]
    diff_tpl = [
        {f'{P}_rectDiffSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblDiffLib': lbl('=ThisItem.lib', 12, 0, 200, 34, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblDiffAv': lbl('=Coalesce(ThisItem.Avant, "vide")', 220, 0, 180, 34, 11, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblDiffFl': lbl('="→"', 400, 0, 24, 34, 11, '=gPal.Chaud', Align='=Align.Center')},
        {f'{P}_lblDiffAp': lbl('=Coalesce(ThisItem.Apres, "vide")', 428, 0, 190, 34, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
    ]
    hist_tpl = [
        {f'{P}_rectHSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblHQuand': lbl('=ThisItem.Quand & " · " & ThisItem.Qui', 12, 4, 'Parent.TemplateWidth - 24', 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblHQuoi': lbl('=ThisItem.Quoi', 12, 22, 'Parent.TemplateWidth - 24', 20, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblHPourquoi': lbl('=ThisItem.Pourquoi', 12, 42, 'Parent.TemplateWidth - 24', 18, 10, '=gPal.Encre2', Wrap='=false')},
    ]
    infl_tpl = [
        {f'{P}_rectInflBarre': rect(0, 4, 3, 30, '=If(ThisItem.Saisi && !ThisItem.Normal, gPal.Chaud, gPal.Trait)')},
        {f'{P}_lblInflCode': lbl('=ThisItem.Code & " · " & ThisItem.Val', 10, 2, 'Parent.TemplateWidth - 16', 18, 10,
                                 '=If(!ThisItem.Saisi, gPal.Encre2, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false',
                                 Tooltip='=ThisItem.Lib & " : " & ThisItem.Val')},
        {f'{P}_lblInflFam': lbl('=ThisItem.Lib', 10, 20, 'Parent.TemplateWidth - 16', 16, 9, '=gPal.Encre2', Wrap='=false')},
    ]
    pn = lambda nom, x, w: {f'{P}_rect{nom}': rect(x, 144, w, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')}
    secu_chg = 'CountIf(colDiff, k in ' + '[' + ', '.join(f'"{k}"' for k in SECU) + ']) > 0'
    ecrire_ok = f'!locEcrit && !(({secu_chg} || loc_ddMotif.Selected.Value = "Autre") && IsBlank(Trim(loc_txtPrecision.Text)))'
    nb_vus = 'CountIf(colFiche, typ <> "titre" && typ <> "vide")'
    nb_remplis = 'CountIf(colFiche, typ <> "titre" && typ <> "vide" && !IsBlank(v))'
    rv = '=locRelire'
    ch = [
        # Lieu et titre
        {f'{P}_btnEtage': bouton(72, 72, 'LargeurTexte("Bloc " & gNav.Bloc & " · " & gNav.Etage, 11, false) + 54', 40, '=Navigate(Scr_Etage, ScreenTransition.None)',
                                 '="Revenir à l\'étage " & gNav.Etage & " du bloc " & gNav.Bloc', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                 DisplayMode='=If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_imgEtage': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblEtage': lbl('="Bloc " & gNav.Bloc & " · " & gNav.Etage', 106, 72, 'LargeurTexte("Bloc " & gNav.Bloc & " · " & gNav.Etage, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTitre': lbl(f'=gNav.Local & " · " & Coalesce({LOCAL}.\'Nom local\', "sans nom")', f'{P}_btnEtage.X + {P}_btnEtage.Width + 20', 62, 520, 36, 21,
                              '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSousT': lbl(f'=gCleLocal & " · " & Coalesce({LOCAL}.Service, "sans service") & With({{s: {LOCAL}.Surface}}, If(IsBlank(s), "", " · " & NbFr(s) & " m²")) & '
                              f'If({LOCAL}.\'Existe?\' = "Non", " · marqué « n\'existe pas »", "")', f'{P}_btnEtage.X + {P}_btnEtage.Width + 20', 98, 560, 22, 11,
                              '=gPal.Encre2', Wrap='=false')},
        # Boutons : Modifier / Changer l'utilisation ; en édition : Annuler / Relire
        {f'{P}_btnModifier': bouton(996, 76, 132, 40, '=If(locEdit, UpdateContext({locEdit: false}); Select(loc_btnExtra), UpdateContext({locEdit: true}))',
                                    '=If(locEdit, "Annuler la modification", "Modifier les informations du local")', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                    DisplayMode="=If(IsBlank(gLocalID) || !DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission), DisplayMode.Disabled, DisplayMode.Edit)",
                                    Tooltip="=If(DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission), \"\", \"Droit de modification sur HEL-ISE requis\")")},
        {f'{P}_imgModifier': img('=IcoSvg(If(locEdit, "annuler", "modifier"), gPal.HxEncre, false)', 1010, 87, 18, 18)},
        {f'{P}_lblModifier': lbl('=If(locEdit, "Annuler", "Modifier")', 1034, 76, 90, 40, 11, '=gPal.Encre')},
        {f'{P}_btnUsage': bouton(1140, 76, 210, 40,
                                 f"=If(locEdit, Select({P}_btnRelire), Set(gUtil, Table(With({{l: {LOCAL}}}, {{ID: l.ID, Code: l.Title, NomAvant: Coalesce(l.'Nom local', \"\"), "
                                 "ServAvant: Coalesce(l.Service, \"\")}))); Navigate(Scr_Utilisation, ScreenTransition.None))",
                                 '=If(locEdit, "Relire les changements avant de les écrire", "Changer l\'utilisation : nom et service du local")',
                                 Fill='=gPal.AccentTexte', DisplayMode='=If(IsBlank(gLocalID), DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_lblUsage': lbl('=If(locEdit, "Relire et enregistrer", "Changer l\'utilisation")', 1140, 76, 210, 40, 11, '=gPal.SurAccent', '=FontWeight.Semibold',
                              Align='=Align.Center')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # Locaux de l'étage
        pn('Liste', 72, 232),
        {f'{P}_lblListeT': lbl(f'=CountRows(Filter(colLocaux, StartsWith(Title, {CLE_ETAGE}))) & " locaux à l\'étage"', 88, 152, 200, 24, 11, '=gPal.Encre2',
                               '=FontWeight.Semibold')},
        {f'{P}_galListe': C('Gallery@2.15.0', {'Items': f'=SortByColumns(Filter(colLocaux, StartsWith(Title, {CLE_ETAGE})), "Title")', 'X': '=73', 'Y': '=180',
                                               'Width': '=230', 'Height': '=568', 'TemplateSize': '=32', 'TemplatePadding': '=0', 'ShowScrollbar': '=true',
                                               'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'AccessibleLabel': '="Locaux de l\'étage"'}, liste_tpl, 'Vertical')},
        # Fiche
        pn('Fiche', 316, 680),
        {f'{P}_btnVueFiche': bouton(332, 152, 220, 36, '=UpdateContext({locVue: "fiche"})', '="Fiche du local"',
                                    Fill='=If(locVue <> "journal", gPal.Actif, gPal.Transparent)')},
        {f'{P}_lblVueFiche': lbl(f'="Fiche · " & {nb_remplis} & " sur " & {nb_vus} & " renseignés"', 344, 152, 204, 36, 11, '=gPal.Encre',
                                 '=If(locVue <> "journal", FontWeight.Semibold, FontWeight.Normal)')},
        {f'{P}_btnVueJournal': bouton(560, 152, 150, 36, '=UpdateContext({locVue: "journal"})', '="Journal des modifications"',
                                      Fill='=If(locVue = "journal", gPal.Actif, gPal.Transparent)', DisplayMode='=If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_lblVueJournal': lbl('="Journal · " & CountRows(colHist)', 572, 152, 134, 36, 11, '=gPal.Encre',
                                   '=If(locVue = "journal", FontWeight.Semibold, FontWeight.Normal)')},
        {f'{P}_lblEditInfo': lbl('="Modification en cours : nom et service se changent par « Changer l\'utilisation »."', 720, 152, 270, 36, 10, '=gPal.Chaud',
                                 Visible='=locEdit')},
        {f'{P}_lblRejouer': lbl('="Réécrire le journal (" & CountRows(colJournalAttente) & ")"', 760, 152, 220, 36, 11, '=gPal.Chaud', Underline='=true',
                                Visible='=!IsEmpty(colJournalAttente) && !locEdit', OnSelect=rejouer, TabIndex='=0', Align='=Align.Right')},
        {f'{P}_rectVueSep': rect(317, 190, 678, 1, '=gPal.Trait')},
        {f'{P}_galFiche': C('Gallery@2.15.0', {'Items': '=colFiche', 'X': '=332', 'Y': '=196', 'Width': '=660', 'Height': f'={NLIG * 42}', 'TemplateSize': '=42',
                                               'TemplatePadding': '=0', 'WrapCount': '=3', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'Visible': '=locVue <> "journal"', 'AccessibleLabel': '="Informations du local, en trois colonnes"'}, fiche_tpl, 'Vertical')},
        {f'{P}_lblQR': lbl('="« à compléter » : champ vide dans HEL-ISE"', 720, 152, 270, 36, 10, '=gPal.Encre2', Align='=Align.Right',
                           Visible='=locVue <> "journal" && !locEdit && CountRows(colJournalAttente) = 0')},
        {f'{P}_galHist': C('Gallery@2.15.0', {'Items': '=Sort(colHist, Tri, SortOrder.Descending)', 'X': '=317', 'Y': '=196', 'Width': '=678', 'Height': '=550',
                                              'TemplateSize': '=62', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                              'Visible': '=locVue = "journal"', 'AccessibleLabel': '="Journal des modifications du local, du plus récent au plus ancien"'},
                            hist_tpl, 'Vertical')},
        {f'{P}_lblHistVide': lbl('="Aucune modification enregistrée pour ce local, ni dans le journal MIHA ni dans les demandes Heloise de V2."', 332, 204, 640, 44, 11,
                                 '=gPal.Encre2', Visible='=locVue = "journal" && IsEmpty(colHist)')},
        # Plan et influences externes
        pn('Droite', 1008, 342),
    ] + carte_plan(P, 1024, 156, 310, 96) + [
        {f'{P}_rectInflSep': rect(1024, 350, 310, 1, '=gPal.Trait')},
        {f'{P}_lblInflT': lbl('="Influences externes (RGIE)"', 1024, 360, 310, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_lblInflS': lbl('=If(CountIf(colInflAff, Saisi) = 0, "Aucune influence encodée pour ce local.", CountIf(colInflAff, Saisi && !Normal) & '
                              '" hors valeur normale · " & CountIf(colInflAff, Saisi) & " familles sur 17 encodées")', 1024, 384, 310, 20, 10,
                              '=If(CountIf(colInflAff, Saisi && !Normal) > 0, gPal.Chaud, gPal.Encre2)')},
        {f'{P}_galInfl': C('Gallery@2.15.0', {'Items': '=colInflAff', 'X': '=1018', 'Y': '=410', 'Width': '=326', 'Height': '=338', 'TemplateSize': '=37',
                                              'TemplatePadding': '=0', 'WrapCount': '=2', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                              'AccessibleLabel': '="Influences externes du local, une par famille RGIE"'}, infl_tpl, 'Vertical')},
        # Relecture avant écriture (« écrire, c'est relire »)
        {f'{P}_rlVoile': rect(0, 56, W, H - 56, '=gPal.Scrim', Visible=rv, TabIndex='=-1')},
        {f'{P}_rlPanneau': rect(333, 120, 700, 560, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=rv)},
        {f'{P}_rlTitre': lbl('="Relire avant d\'écrire dans HEL-ISE"', 357, 136, 640, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Visible=rv, Role='=TextRole.Heading2')},
        {f'{P}_rlSous': lbl('="Local " & gCleLocal & " · " & CountRows(colDiff) & " changement" & If(CountRows(colDiff) > 1, "s", "") & ". Seuls ces champs seront écrits."', 357, 166, 640, 22, 11, '=gPal.Encre2',
                            Visible=rv)},
        {f'{P}_rlGal': C('Gallery@2.15.0', {'Items': '=colDiff', 'X': '=357', 'Y': '=196', 'Width': '=650', 'Height': '=272', 'TemplateSize': '=34', 'TemplatePadding': '=0',
                                            'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': rv,
                                            'AccessibleLabel': '="Changements : avant, après"'}, diff_tpl, 'Vertical')},
        {f'{P}_rlMotifL': lbl('="Motif"', 357, 478, 120, 22, 11, '=gPal.Encre2', Visible=rv)},
        {f'{P}_ddMotif': C('Classic/DropDown@2.3.1', {
            'Items': '=["Correction d\'une erreur", "Relevé sur place", "Mise à jour d\'après plan", "Fin de travaux", "Autre"]', 'X': '=357', 'Y': '=500', 'Width': '=300',
            'Height': '=36', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'ChevronBackground': '=gPal.Champ', 'ChevronFill': '=gPal.ChampTexte', 'Visible': rv, 'AccessibleLabel': '="Motif de la modification"'})},
        {f'{P}_txtPrecision': C('Classic/TextInput@2.3.2', {
            'X': '=669', 'Y': '=500', 'Width': '=340', 'Height': '=36', 'Default': '=""', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte',
            'HintText': f'=If({secu_chg} || loc_ddMotif.Selected.Value = "Autre", "Précision obligatoire (sécurité ou « Autre »)", "Précision (facultative)")',
            'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'Visible': rv,
            'AccessibleLabel': '="Précision du motif"'})},
        {f'{P}_rlNote': lbl('="L\'écriture s\'arrête si quelqu\'un a modifié ce local depuis son ouverture. Chaque champ écrit laisse une ligne au journal (qui, quand, avant, après, motif)."',
                            357, 544, 650, 40, 10, '=gPal.Encre2', Visible=rv, VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_btnEcrire': bouton(357, 610, 300, 48, ecrire, '="Écrire " & CountRows(colDiff) & " changement" & If(CountRows(colDiff) > 1, "s", "") & " dans HEL-ISE"', Fill='=gPal.AccentTexte',
                                  Visible=rv, DisplayMode=f'=If({ecrire_ok}, DisplayMode.Edit, DisplayMode.Disabled)')},
        {f'{P}_lblEcrire': lbl('=If(locEcrit, "Écriture…", "Écrire " & CountRows(colDiff) & " changement" & If(CountRows(colDiff) > 1, "s", "") & " dans HEL-ISE")', 357, 610, 300, 48, 11, '=gPal.SurAccent',
                               '=FontWeight.Semibold', Align='=Align.Center', Visible=rv)},
        {f'{P}_btnRevenir': bouton(669, 610, 200, 48, '=UpdateContext({locRelire: false})', '="Revenir à la saisie"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                   Visible=rv)},
        {f'{P}_lblRevenir': lbl('="Revenir à la saisie"', 669, 610, 200, 48, 11, '=gPal.Encre', Align='=Align.Center', Visible=rv)},
        # boutons cachés
        {f'{P}_btnRelire': lbl('=""', 2, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=relire)},
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=charge_etage())},
        {f'{P}_btnExtra': lbl('=""', 3, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=extra)},
        {f'{P}_btnVoir': lbl('=""', 1, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=voir)},
    ] + statut(P, 32, 128) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                        (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
                                        (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
                                        ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
                                        ('"Local " & gNav.Local', None)]) \
        + rail(P, 'true', True) + dialogue(P, 'If(gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None))')
    vis = ecran_vis('Set(gRail, false); Set(gDlgMetier, Blank()); UpdateContext({locEdit: false, locRelire: false, locEcrit: false, locVue: "fiche"})',
                    voir[1:])
    return emit_screen('Scr_Local', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


IDX = "'MIHA - Index de recherche'"
# T25 SP-2 : seules les lignes non écrites restent dans colJournalAttente.
# T26 (11/12, « répare les erreurs de performances ») : plus d'écriture dans un ForAll. Les lignes déjà présentes au journal (même lot,
# même local, même champ : écrites par un essai précédent dont le retour s'est perdu) sont d'abord relues et écartées, les autres sont
# écrites d'un seul Patch groupé, puis les lots sont relus : seules les lignes retrouvées sortent de colJournalAttente (le retour d'un
# Patch groupé est une erreur globale dès qu'une ligne est refusée, même quand les autres sont écrites : essai Studio du 10/12).
# Lecture impossible : rien n'est écrit, colJournalAttente reste telle quelle.
LJL = "'MIHA - Journal des locaux'"
_J_REC = ('{Title: j.Title, LocalID: j.LocalID, Site: j.Site, Champ: j.Champ, Avant: j.Avant, Apres: j.Apres, Motif: j.Motif, Origine: j.Origine, '
          'Lot: j.Lot, Demande: j.Demande, Projet: j.Projet}')
_J_LUS = f'Ungroup(Filter(ForAll(Distinct(att, Lot) As l, {{T: Filter({LJL}, Lot = l.Value)}}), !IsEmpty(T)), T)'
_J_CLE = 'e.Lot = j.Lot && e.Title = j.Title && e.Champ = j.Champ && e.LocalID = j.LocalID'
JOURNAL_ECRIRE = (f'With({{att: colJournalAttente}}, If(!IsEmpty(att), IfError(With({{deja: {_J_LUS}}}, '
                  f'With({{neuves: Filter(att As j, IsBlank(LookUp(deja As e, {_J_CLE})))}}, '
                  f'If(!IsEmpty(neuves), IfError(Patch({LJL}, ForAll(neuves As j, Defaults({LJL})), ForAll(neuves As j, {_J_REC})); true, false)); '
                  f'With({{lus: {_J_LUS}}}, ClearCollect(colJournalAttente, Filter(att As j, IsBlank(LookUp(lus As e, {_J_CLE}))))); true)), false)))')


def idx_maj(code, av_nom, ap_nom, av_serv, ap_serv, surf, surf_av=None, lire=True):
    """Tient à jour l'index de recherche pour un local dont le nom, le service ou la surface change (T25 : SP-4, PA-1 à PA-3 ;
    consigne du 10/12 11 h 16 « pour la délégation utiliser startwith »). UNE lecture délégable des lignes de l'étage :
    Filter(index, StartsWith(Title, gIdxCle)) avec une variable GLOBALE (forme de Filter('HEL-ISE', StartsWith(Title, gCleEtage)),
    sans avertissement), dans la collection colIdxEt ; recherche locale sans casse (comme SharePoint) ; chaque écriture est
    répétée dans colIdxEt (plusieurs locaux du même étage dans un ForAll). Retrait avec la surface d'avant (surf_av), ajout avec
    celle d'après (surf) ; surface seule changée : l'écart est reporté. lire=False : l'appelant a fait la lecture hors du ForAll
    (Set(gIdxCle, …) ; Set(gIdxLu, IfError(ClearCollect(colIdxEt, …); true, …))). Rend true si tout s'est écrit, false sinon."""
    sav = surf_av or surf

    def un(nature, av, ap):
        def cherche(v):
            return f'LookUp(colIdxEt, Title = f && Nature = "{nature}" && Lower(Valeur) = Lower(Trim({v})))'

        def ecrit(chg):
            return f'Patch({IDX}, x, {chg}); Patch(colIdxEt, x, {chg})'
        seule = '' if surf_av is None else (
            f', Coalesce({surf}, 0) <> Coalesce({sav}, 0) && !IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", '
            f'With({{x: {cherche(ap)}}}, If(!IsBlank(x), ' + ecrit(f'{{M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0) - Coalesce({sav}, 0)}}') + '))')
        return (f'If(Lower(Trim({av})) <> Lower(Trim({ap})), '
                f'If(!IsBlank(Trim({av})) && Upper(Trim({av})) <> "NA", With({{x: {cherche(av)}}}, If(!IsBlank(x), If(x.N <= 1, Remove({IDX}, x); Remove(colIdxEt, x), '
                + ecrit(f'{{N: x.N - 1, M2: Coalesce(x.M2, 0) - Coalesce({sav}, 0)}}') + ')))); '
                f'If(!IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", With({{x: {cherche(ap)}}}, If(IsBlank(x), '
                f'Collect(colIdxEt, Patch({IDX}, Defaults({IDX}), {{Title: f, Site: Index(p, 1).Value, Bloc: Index(p, 2).Value, Etage: Index(p, 3).Value, '
                f'Nature: "{nature}", Valeur: Trim({ap}), N: 1, M2: Coalesce({surf}, 0), Lot: lot}})), '
                + ecrit(f'{{N: x.N + 1, M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0)}}') + f'))){seule})')
    cle = f'Left({code}, Len({code}) - Len(Last(Split({code}, "/")).Value) - 1)'
    lecture = (f'Set(gIdxCle, {cle}); Set(gIdxLu, IfError(ClearCollect(colIdxEt, Filter({IDX}, StartsWith(Title, gIdxCle))); true, '
               'Clear(colIdxEt); false)); ') if lire else ''
    return (lecture + f'If(!gIdxLu || {cle} <> gIdxCle, false, IfError(With({{f: gIdxCle}}, '
            f'With({{p: Split(f, "/"), lot: Coalesce(First(Filter(colIdxEt, Title = f)).Lot, 1)}}, '
            + un('Service', av_serv, ap_serv) + '; ' + un('Nom', av_nom, ap_nom) + ')); '
            f'RemoveIf(colIdx, Site = First(Split({code}, "/")).Value); RemoveIf(colIdxLus, Value = First(Split({code}, "/")).Value || Value = "*"); true, false))')


# T26 (11/12, « répare les erreurs de performances ») : changement d'utilisation sans écriture dans un ForAll. Ordre inchangé :
# HEL-ISE, colLocaux, index de recherche, détails Heloise, journal, compte rendu par local (colRes).
#  1. état de chaque local (relu et inchangé depuis l'ouverture ?), comme avant ;
#  2. un Patch groupé sur HEL-ISE pour les locaux prêts, puis relecture de l'étage : un local est écrit si sa ligne relue porte le nom
#     et le service demandés et un « Modifié » nouveau (le retour d'un Patch groupé ne dit pas quelles lignes sont passées) ; relecture
#     impossible : on s'en tient au retour du Patch, et un local non retenu est dit « non vérifié » ;
#  3. index : les mouvements (retrait de l'ancienne valeur, ajout de la nouvelle) sont additionnés par valeur, puis appliqués en trois
#     écritures groupées (lignes à retirer, à mettre à jour, à créer) ; une valeur absente de l'index part de zéro (seuls les ajouts
#     comptent), une ligne qui tombe à zéro est retirée ; mêmes règles qu'avant (NA et vide ignorés, nom ou service inchangé ignoré) ;
#  4. détails Heloise : un Collect groupé ; en cas d'erreur, relecture des détails de la demande pour savoir lesquels sont passés ;
#  5. journal : lignes construites pour les locaux écrits, écrites par JOURNAL_ECRIRE (groupé, relu).
UTI_ETATS = ("With({ets: ForAll(colUtilApres As u, With({fr: LookUp(gIseUti, ID = u.ID)}, {ID: u.ID, Code: u.Code, NomAvant: u.NomAvant, "
             "ServAvant: u.ServAvant, NomApres: u.NomApres, ServApres: u.ServApres, Lu: !IsBlank(fr), Mod: fr.'Modifié', "
             "Pret: !IsBlank(fr) && fr.'Modifié' = LookUp(colLocaux, ID = u.ID).'Modifié'}))}, With({prets: Filter(ets, Pret)}, ")
UTI_ISE = ("With({iseOk: If(IsEmpty(prets), true, IfError(Patch('HEL-ISE', ForAll(prets As u, LookUp(gIseUti, ID = u.ID)), "
           "ForAll(prets As u, {'Nom local': u.NomApres, Service: u.ServApres})); true, false))}, "
           "With({relOk: IfError(Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu))); true, false)}, "
           "With({ecrits: Filter(ForAll(prets As u, With({n: LookUp(gIseUti, ID = u.ID)}, {ID: u.ID, Code: u.Code, NomAvant: u.NomAvant, "
           "ServAvant: u.ServAvant, NomApres: u.NomApres, ServApres: u.ServApres, "
           "R: If(relOk, n, Patch(LookUp(colLocaux, ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres})), "
           "Ok: If(relOk, !IsBlank(n) && n.'Modifié' <> u.Mod && Coalesce(n.'Nom local', \"\") = Coalesce(u.NomApres, \"\") && "
           "Coalesce(n.Service, \"\") = Coalesce(u.ServApres, \"\"), iseOk)})), Ok)}, "
           "RemoveIf(colLocaux, ID in ecrits.ID); Collect(colLocaux, ForAll(ecrits As e, e.R)); ")


def _uti_mouvements():
    def deux(nature, av, ap):
        diff = f'Lower(Trim(e.{av})) <> Lower(Trim(e.{ap}))'
        ok = lambda v: f'!IsBlank(Trim(e.{v})) && Upper(Trim(e.{v})) <> "NA"'  # noqa: E731
        return (f'{{Nature: "{nature}", V: Trim(e.{av}), dN: -1, dM: -Coalesce(e.R.Surface, 0), Ok: {diff} && {ok(av)}}}, '
                f'{{Nature: "{nature}", V: Trim(e.{ap}), dN: 1, dM: Coalesce(e.R.Surface, 0), Ok: {diff} && {ok(ap)}}}')
    return ('Ungroup(Filter(ForAll(ixe As e, {L: Filter(Table(' + deux('Service', 'ServAvant', 'ServApres') + ', '
            + deux('Nom', 'NomAvant', 'NomApres') + '), Ok)}), !IsEmpty(L)), L)')


UTI_INDEX = (
    'With({ixe: Filter(ecrits As e, gIdxLu && Left(e.Code, Len(e.Code) - Len(Last(Split(e.Code, "/")).Value) - 1) = gIdxCle)}, '
    'With({ixOk: If(IsEmpty(ixe), true, With({f: gIdxCle, p: Split(gIdxCle, "/"), lotI: Coalesce(First(Filter(colIdxEt, Title = gIdxCle)).Lot, 1)}, '
    'With({mv: ' + _uti_mouvements() + '}, '
    'With({cles: ForAll(Distinct(mv, Nature & "|" & Lower(V)) As k, With({g: Filter(mv, Nature & "|" & Lower(V) = k.Value)}, '
    'With({x: LookUp(colIdxEt, Title = f && Nature = First(g).Nature && Lower(Valeur) = Lower(First(g).V))}, '
    '{X: x, Nature: First(g).Nature, V: Coalesce(First(Filter(g, dN > 0)).V, First(g).V), '
    'N2: If(IsBlank(x), Sum(Filter(g, dN > 0), dN), x.N + Sum(g, dN)), '
    'M2: If(IsBlank(x), Sum(Filter(g, dN > 0), dM), Coalesce(x.M2, 0) + Sum(g, dM))})))}, '
    'With({ret: Filter(cles, !IsBlank(X) && N2 <= 0), maj: Filter(cles, !IsBlank(X) && N2 > 0), neu: Filter(cles, IsBlank(X) && N2 > 0)}, '
    f'IfError(If(!IsEmpty(ret), Remove({IDX}, ForAll(ret As a, a.X))); '
    f'If(!IsEmpty(maj), Patch({IDX}, ForAll(maj As a, a.X), ForAll(maj As a, {{N: a.N2, M2: a.M2}}))); '
    f'If(!IsEmpty(neu), Patch({IDX}, ForAll(neu As a, Defaults({IDX})), ForAll(neu As a, {{Title: f, Site: Index(p, 1).Value, Bloc: Index(p, 2).Value, '
    'Etage: Index(p, 3).Value, Nature: a.Nature, Valeur: a.V, N: a.N2, M2: a.M2, Lot: lotI}))); '
    'RemoveIf(colIdx, Site = First(p).Value); RemoveIf(colIdxLus, Value = First(p).Value || Value = "*"); true, false))))))}, ')
UTI_DETAILS = (
    "With({okD: IsEmpty(ecrits) || IfError(Collect('Heloise - Room Change Request Details', ForAll(ecrits As u, {Id: num & \"-\" & u.Code, ID_Request: num, "
    "Room_Number: u.Code, Room_Name: u.NomAvant, Service_Name: u.ServAvant, Room_Projete: u.NomApres, 'Service_Projeté': u.ServApres, Site: gNav.Site})); "
    "true, false)}, With({dl: If(okD, Blank(), IfError(Filter('Heloise - Room Change Request Details', ID_Request = num), Blank()))}, ")
UTI_JOURNAL = (
    "Collect(colJournalAttente, Filter(Ungroup(Filter(ForAll(ecrits As u, With({r: u.R}, {L: Table("
    '{Title: u.Code, LocalID: u.ID, Site: gNav.Site, Champ: "Nom du local", Avant: u.NomAvant, Apres: u.NomApres, Motif: Trim(uti_txtRaison.Text), Origine: "Changement d\'utilisation", Lot: lot, Demande: num}, '
    '{Title: u.Code, LocalID: u.ID, Site: gNav.Site, Champ: "Service", Avant: u.ServAvant, Apres: u.ServApres, Motif: Trim(uti_txtRaison.Text), Origine: "Changement d\'utilisation", Lot: lot, Demande: num})})), '
    '!IsEmpty(L)), L), Avant <> Apres)); ')
UTI_RES = (
    'Collect(colRes, ForAll(ets As u, If(!u.Pret, {Code: u.Code, Ok: false, Note: If(!u.Lu, "non relu : non écrit", "modifié entre-temps : non écrit")}, '
    'With({e: LookUp(ecrits, ID = u.ID)}, If(IsBlank(e), {Code: u.Code, Ok: false, Note: If(relOk, "non modifié", "non vérifié : relecture impossible")}, '
    '{Code: u.Code, Ok: true, Note: If(!(okD || IfError(!IsBlank(LookUp(dl, Room_Number = u.Code)), false)), "écrit, demande Heloise incomplète", '
    '!(ixOk && !IsBlank(LookUp(ixe, ID = u.ID))), "écrit, index non mis à jour", "écrit")})))))))))))))); ')
UTI_ECRITURES = UTI_ETATS + UTI_ISE + UTI_INDEX + UTI_DETAILS + UTI_JOURNAL + UTI_RES


# ---------------------------------------------------------------- Scr_Utilisation : nom et service, circuit Heloise (format V2) + journal
def scr_utilisation():
    P = 'uti'
    serv_site = 'Sort(Filter(Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & "/")), Service), !IsBlank(Value) && Value <> "NA"), Value)'
    tpl = [
        {f'{P}_rectSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblCode': lbl('=ThisItem.Code', 12, 0, 150, 52, 11, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblNomAv': lbl('=Coalesce(ThisItem.NomAvant, "sans nom")', 170, 0, 190, 52, 11, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_txtNom': C('Classic/TextInput@2.3.2', {
            'X': '=366', 'Y': '=9', 'Width': '=250', 'Height': '=34', 'Default': '=ThisItem.NomAvant', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ',
            'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2',
            'PaddingLeft': '=8', 'AccessibleLabel': '="Nouveau nom du local " & ThisItem.Code', 'DisplayMode': '=If(locFait, DisplayMode.View, DisplayMode.Edit)'})},
        {f'{P}_lblServAv': lbl('=Coalesce(ThisItem.ServAvant, "sans service")', 634, 0, 190, 52, 11, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_txtServ': C('Classic/TextInput@2.3.2', {
            'X': '=830', 'Y': '=9', 'Width': '=250', 'Height': '=34', 'Default': '=If(IsBlank(locServTous), ThisItem.ServAvant, locServTous)', 'Font': FONT, 'Size': '=11',
            'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'FocusedBorderColor': '=gPal.Focus',
            'FocusedBorderThickness': '=2', 'PaddingLeft': '=8', 'AccessibleLabel': '="Nouveau service du local " & ThisItem.Code',
            'DisplayMode': '=If(locFait, DisplayMode.View, DisplayMode.Edit)'})},
        {f'{P}_lblRes': lbl('=With({r: LookUp(colRes, Code = ThisItem.Code)}, If(IsBlank(r), If(Trim(uti_txtNom.Text) = ThisItem.NomAvant && Trim(uti_txtServ.Text) = ThisItem.ServAvant, '
                            '"inchangé", "à écrire"), r.Note))', 1096, 0, 150, 52, 11,
                            '=With({r: LookUp(colRes, Code = ThisItem.Code)}, If(IsBlank(r), gPal.Encre2, r.Ok, gPal.Succes, gPal.Danger))', Align='=Align.Right')},
    ]
    ecrire = (
        '=UpdateContext({locEcrit: true}); Clear(colRes); '
        'ClearCollect(colUtilApres, ForAll(uti_galUtil.AllItems, {ID: ID, Code: Code, NomAvant: NomAvant, ServAvant: ServAvant, NomApres: Trim(uti_txtNom.Text), '
        'ServApres: Trim(uti_txtServ.Text)})); RemoveIf(colUtilApres, NomApres = NomAvant && ServApres = ServAvant); '
        'If(IsEmpty(colUtilApres), Set(gMsg, "Aucun changement de nom ni de service : rien à écrire."), '
        "With({dem: IfError(Patch('Heloise - Room Change Request', Defaults('Heloise - Room Change Request'), {Item_ID: \"MIHA\", Date: Text(Today(), \"dd/mm/yyyy\"), "
        "Emetteur: User().Email, Raison: Trim(uti_txtRaison.Text), 'Numéro de raison': If(IsBlank(uti_ddDossier.Selected.Value), \"\", First(Split(uti_ddDossier.Selected.Value, \" · \")).Value), "
        'Site: gNav.Site}), Blank())}, '
        'If(IsBlank(dem), Set(gMsg, "La demande Heloise n\'a pas pu être créée : aucun local modifié."), '
        'With({num: "M" & Text(dem.ID, "0000"), lot: Text(Now(), "yyyymmdd-hhmmss")}, '
        "UpdateContext({locRenOk: IfError(Patch('Heloise - Room Change Request', dem, {Item_ID: num}); true, false)}); "
        "Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu))); Set(gIdxCle, Left(gEtageVu, Len(gEtageVu) - 1)); Set(gIdxLu, IfError(ClearCollect(colIdxEt, Filter('MIHA - Index de recherche', StartsWith(Title, gIdxCle))); true, Clear(colIdxEt); false)); "
        + UTI_ECRITURES
        + JOURNAL_ECRIRE + '; UpdateContext({locFait: true, locNum: num}); '
        'Set(gMsg, "Demande " & num & " : " & CountIf(colRes, Ok) & If(CountIf(colRes, Ok) > 1, " locaux modifiés", " local modifié") & " sur " & CountRows(colRes) & "." '
        '& If(IsEmpty(colJournalAttente), "", " Journal incomplet : « Réécrire le journal » sur la fiche du local.") & If(locRenOk, "", " Demande Heloise restée « MIHA » : à renommer " & num & ".")))))); '
        'UpdateContext({locEcrit: false, locConfirm: false})')
    pret = '!IsBlank(Trim(uti_txtRaison.Text)) && !locEcrit && !locFait'
    ch = [
        {f'{P}_btnRetour': bouton(72, 72, 120, 40, '=Back()', '="Revenir sans écrire"', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgRetour': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblRetour': lbl('="Revenir"', 106, 72, 80, 40, 11, '=gPal.Encre')},
        {f'{P}_lblTitre': lbl('="Changer l\'utilisation · " & CountRows(gUtil) & " local" & If(CountRows(gUtil) > 1, "aux", "")', 212, 62, 700, 36, 21, '=gPal.Encre',
                              '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl('="Nom et service, comme le circuit Heloise de V2 : la demande, ses détails et le journal MIHA sont écrits avec les locaux."',
                             212, 98, 900, 22, 11, '=gPal.Encre2')},
        {f'{P}_rectBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # service pour tous
        {f'{P}_lblTous': lbl('="Même service pour tous"', 72, 140, 200, 36, 11, '=gPal.Encre2')},
        {f'{P}_ddTous': C('Classic/DropDown@2.3.1', {
            'Items': '=' + serv_site, 'X': '=240', 'Y': '=140', 'Width': '=300', 'Height': '=36', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ',
            'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'ChevronBackground': '=gPal.Champ', 'ChevronFill': '=gPal.ChampTexte',
            'AccessibleLabel': '="Service existant sur le site"'})},
        {f'{P}_btnTous': bouton(552, 140, 160, 36, '=UpdateContext({locServTous: uti_ddTous.Selected.Value})', '="Appliquer à tous : ce service sur tous les locaux"',
                                BorderColor='=gPal.Bouton', BorderThickness='=1', DisplayMode='=If(locFait, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_lblBtnTous': lbl('="Appliquer à tous"', 552, 140, 160, 36, 11, '=gPal.Encre', Align='=Align.Center')},
        {f'{P}_lblTousNote': lbl('="Services relevés dans les étages déjà lus de ce site. Un nouveau service se tape dans sa ligne."', 724, 140, 600, 36, 10, '=gPal.Encre2')},
        # en-têtes et lignes
        {f'{P}_rectListe': rect(72, 188, 1262, 386, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblH1': lbl('="Local"', 84, 194, 150, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH2': lbl('="Nom actuel"', 242, 194, 190, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH3': lbl('="Nouveau nom"', 438, 194, 250, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH4': lbl('="Service actuel"', 706, 194, 190, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH5': lbl('="Nouveau service"', 902, 194, 250, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_galUtil': C('Gallery@2.15.0', {'Items': '=gUtil', 'X': '=72', 'Y': '=224', 'Width': '=1262', 'Height': '=346', 'TemplateSize': '=52', 'TemplatePadding': '=0',
                                              'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                              'AccessibleLabel': '="Locaux à changer : nom et service, actuel et nouveau"'}, tpl, 'Vertical')},
        # raison, dossier, écriture
        {f'{P}_lblRaison': lbl('="Raison (obligatoire)"', 72, 590, 300, 22, 11, '=gPal.Encre2')},
        {f'{P}_txtRaison': C('Classic/TextInput@2.3.2', {
            'X': '=72', 'Y': '=614', 'Width': '=520', 'Height': '=40', 'Default': '=""', 'HintText': '="Ex. : réaffectation au service social"', 'Font': FONT, 'Size': '=11',
            'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'FocusedBorderColor': '=gPal.Focus',
            'FocusedBorderThickness': '=2', 'PaddingLeft': '=10', 'AccessibleLabel': '="Raison du changement d\'utilisation"',
            'DisplayMode': '=If(locFait, DisplayMode.View, DisplayMode.Edit)'})},
        {f'{P}_lblDossier': lbl('="Dossier (Liste des projets, facultatif)"', 612, 590, 360, 22, 11, '=gPal.Encre2')},
        {f'{P}_ddDossier': C('Classic/DropDown@2.3.1', {
            'Items': "=ForAll(Sort(Filter('Liste des projets', 'Nature de ligne'.Value = \"Projet\"), Title, SortOrder.Descending), {Value: Title & \" · \" & Description})", 'AllowEmptySelection': '=true',
            'Default': '=""', 'X': '=612', 'Y': '=614', 'Width': '=420', 'Height': '=40', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte',
            'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'ChevronBackground': '=gPal.Champ', 'ChevronFill': '=gPal.ChampTexte',
            'AccessibleLabel': '="Dossier du changement"', 'DisplayMode': '=If(locFait, DisplayMode.View, DisplayMode.Edit)'})},
        {f'{P}_btnEcrire': bouton(1052, 606, 282, 52, f'=If(locConfirm, Select({P}_btnGo), UpdateContext({{locConfirm: true}}))',
                                  '=If(locConfirm, "Confirmer : écrire dans HEL-ISE, Heloise et le journal", "Relire et écrire")', Fill='=gPal.AccentTexte', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',
                                  DisplayMode=f'=If({pret}, DisplayMode.Edit, DisplayMode.Disabled)')},
        {f'{P}_lblEcrire': lbl('=If(locEcrit, "Écriture…", locFait, "Écrit : demande " & locNum, locConfirm, "Confirmer l\'écriture", "Relire et écrire")', 1052, 606, 282, 52, 11,
                               '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center')},
        {f'{P}_lblConfirm': lbl('=With({n: CountRows(Filter(uti_galUtil.AllItems, Trim(uti_txtNom.Text) <> NomAvant || Trim(uti_txtServ.Text) <> ServAvant))}, '
                                'If(n = 0, "Aucun nom ni service changé.", n & If(n > 1, " locaux changeront", " local changera") & " de nom ou de service. Vérifiez les lignes, puis confirmez."))',
                                612, 666, 722, 24, 11, '=gPal.Chaud', Visible='=locConfirm', Live='=Live.Polite')},
        {f'{P}_lblFait': lbl('="Terminé : retournez à l\'étage pour voir les locaux à jour."', 612, 666, 722, 24, 11, '=gPal.Succes', Visible='=locFait')},
        {f'{P}_btnGo': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=ecrire)},
    ] + statut(P, 32, 128) + entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                        (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
                                        ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
                                        ('"Changer l\'utilisation"', None)]) + rail(P, 'true', 'coupe')
    vis = ecran_vis('Set(gRail, false); Set(gMsg, ""); Clear(colRes); UpdateContext({locServTous: Blank(), locConfirm: false, locFait: false, locEcrit: false, locNum: ""})',
                    f'Reset({P}_txtRaison)')
    return emit_screen('Scr_Utilisation', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- écriture des fichiers
def scr_pole():
    y = miha.scr_pole()
    return y.replace('OnVisible: =Set(gRail, false)', 'OnVisible: ' + ecran_vis('Set(gRail, false)')[0:].replace('\n', ' '), 1)


if __name__ == '__main__':
    en = formulas()
    open(f'{OUT}/App.Formulas.en.pfx', 'w').write(en)
    open(f'{OUT}/App.Formulas.fr.pfx', 'w').write(to_fr(en))
    ecrans = [('Scr_Garde', scr_garde), ('Scr_Pole', scr_pole), ('Scr_Site', scr_site), ('Scr_Coupe', scr_coupe), ('Scr_Etage', scr_etage),
              ('Scr_Local', scr_local), ('Scr_Utilisation', scr_utilisation)]
    for nom, f in ecrans:
        open(f'{OUT}/screens/{nom}.yaml', 'w').write(f())
    print({n: os.path.getsize(f'{OUT}/screens/{n}.yaml') for n, _ in ecrans}, os.path.getsize(f'{OUT}/App.Formulas.fr.pfx'))
