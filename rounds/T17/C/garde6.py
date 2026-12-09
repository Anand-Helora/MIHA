"""T17, table C : page de garde à 6 nœuds (5 métiers + Projets), copie modifiée de garde_svg() de tools/miha_t12.py
(tools/ n'est pas touché). Écrit rounds/T17/C/garde_6_noeuds.svg et icone_projets.svg.
Changements par rapport à T16 :
  - pas angulaire 24 degrés au lieu de 30 (-60, -36, -12, +12, +36, +60) : même enveloppe, rien ne descend sous y = 664 ;
  - Projets en dernier (+60 degrés), comme dans le rail (Ordre 6, après les cinq métiers patrimoniaux) ;
  - une coche de séparation sur l'orbite intérieure r = 190 (à +48 degrés) entre Environnement et Projets : le même rôle que le séparateur du rail ;
  - points chauds des liens : 6 valeurs."""
import math, os

ICI = os.path.dirname(os.path.abspath(__file__))

EMBLEMES = [
    ('locaux', 'Locaux', 'M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
    ('incendie', 'Sécurité incendie', 'M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'),
    ('entretien', 'Entretien', 'M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11', 'M5 3v4M3 5h4'),
    ('maintenance', 'Maintenance', 'M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z',
     'M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'),
    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),
    # T17 table C : emblème Projets = grue à tour (mât, flèche, tirants, socle, câble) ; détail chaud = la charge suspendue
    ('projets', 'Projets', 'M7 20.5V3.5M3.5 6.5h17M7 3.5 3.5 6.5M7 3.5l9.5 3M4 20.5h6M17 6.5v4', 'M15.5 10.5h3v3h-3z'),
]
A0, PAS = -60, 24
PD = [.58, .38, .30, .30, .46, .62]
CX, CY, R = 869, 383, 285


def angles():
    return [A0 + i * PAS for i in range(len(EMBLEMES))]


def noeuds_garde():
    """(cle, titre, x, y) : centres des nœuds, pour poser les boutons transparents de 88 x 112 (nx - 44, ny - 40)."""
    return [(k, t, round(CX + R * math.cos(math.radians(a))), round(CY + R * math.sin(math.radians(a))))
            for (k, t, d, ac), a in zip(EMBLEMES, angles())]


def garde_svg():
    cx, cy = CX, CY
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
    # coche de séparation sur l'orbite intérieure (r = 190, hors des libellés), entre les métiers patrimoniaux et Projets (pendant du séparateur du rail)
    a = math.radians(A0 + 4.5 * PAS)
    c, si = math.cos(a), math.sin(a)
    s.append(f"<path d='M{cx + 181 * c:.1f} {cy + 181 * si:.1f}L{cx + 199 * c:.1f} {cy + 199 * si:.1f}' "
             "stroke='#E39A4B' stroke-width='1.5' stroke-linecap='round'/>")
    s.append('</g>')
    s.append(f"<circle class='d' cx='{cx}' cy='{cy}' r='100' fill='none' stroke='#5FD0CA' stroke-opacity='.6' stroke-width='1.5' "
             "stroke-dasharray='1 7' stroke-linecap='round'/>")
    for i, ((k, t, d, ac), ang) in enumerate(zip(EMBLEMES, angles())):
        th = math.radians(ang)
        c, si = math.cos(th), math.sin(th)
        nx, ny = cx + R * c, cy + R * si
        x1, y1, x2, y2 = cx + 104 * c, cy + 104 * si, cx + (R - 38) * c, cy + (R - 38) * si
        dl = f'{0.9 + i * 0.12:.2f}'
        s.append(f"<path class='l' style='animation-delay:{dl}s' d='M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}' stroke='#3B6E74' stroke-width='1.5' stroke-dasharray='3 6'/>")
        pd = PD[i]
        s.append(f"<circle class='l' style='animation-delay:{dl}s' cx='{x1 + (x2 - x1) * pd:.1f}' cy='{y1 + (y2 - y1) * pd:.1f}' r='4' fill='#E39A4B'/>")
        s.append(f"<g class='b' style='animation-delay:{1.0 + i * 0.12:.2f}s'><circle cx='{nx:.1f}' cy='{ny:.1f}' r='34' fill='#0B2C33' stroke='#5FD0CA' stroke-width='1.5'/>"
                 f"<g transform='translate({nx - 22.8:.1f} {ny - 22.8:.1f}) scale(1.9)' fill='none' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'>"
                 f"<path class='e' style='animation-delay:{1.2 + i * 0.12:.2f}s' pathLength='1' d='{d}' stroke='#E4EEEE'/>"
                 f"<path class='e' style='animation-delay:{1.6 + i * 0.12:.2f}s' pathLength='1' d='{ac}' stroke='#E39A4B'/></g>"
                 f"<text x='{nx:.1f}' y='{ny + 58:.1f}' text-anchor='middle' {F} font-size='15' font-weight='600' fill='#FFFFFF'>{t}</text></g>")
    x0 = cx - 39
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


def icone(trait='#E4EEEE', accent='#E39A4B'):
    k, t, d, a = EMBLEMES[-1]
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
            f"<path d='{d}' stroke='{trait}'/><path d='{a}' stroke='{accent}'/></svg>")


if __name__ == '__main__':
    svg = garde_svg()
    open(os.path.join(ICI, 'garde_6_noeuds.svg'), 'w', encoding='utf-8').write(svg)
    open(os.path.join(ICI, 'icone_projets.svg'), 'w', encoding='utf-8').write(icone())
    open(os.path.join(ICI, 'icone_projets_clair.svg'), 'w', encoding='utf-8').write(icone('#044550', '#B8610F'))
    for n in noeuds_garde():
        print(n)
    print('garde', len(svg.encode()), 'octets ; icône', len(icone().encode()), 'octets')
