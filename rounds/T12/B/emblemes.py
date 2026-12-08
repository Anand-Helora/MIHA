"""Table B, T12 : cinq emblèmes de métier (grille 24, trait 1,5) et page de garde proposée.
Écrit uniquement dans rounds/T12/B/. Usage : python3 -I rounds/T12/B/emblemes.py"""
import math, os

ICI = os.path.dirname(os.path.abspath(__file__))

# k, titre, trait (d), accent chaud (a)
EMBLEMES = [
    ('locaux', 'Locaux',
     'M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4',
     'M4 4.5h16M4 3v3M20 3v3'),
    ('incendie', 'Sécurité incendie',
     'M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14',
     'M9 15h6'),
    ('entretien', 'Entretien',
     'M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11',
     'M5 3v4M3 5h4'),
    ('maintenance', 'Maintenance',
     'M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z',
     'M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'),
    ('environnement', 'Environnement',
     'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z',
     'M5 19l9-9'),
]

SOMBRE = {'fond': '#0E1B1D', 'surface': '#15272A', 'trait': '#E4EEEE', 'accent': '#E39A4B', 'entete': '#073A43'}
CLAIR = {'fond': '#F3F6F6', 'surface': '#FFFFFF', 'trait': '#044550', 'accent': '#B8610F', 'entete': '#044550'}


def embleme(d, a, trait, accent, taille=24):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{taille}' height='{taille}' viewBox='0 0 24 24' fill='none' "
            f"stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
            f"<path d='{d}' stroke='{trait}'/><path d='{a}' stroke='{accent}'/></svg>")


def planche():
    """Planche de contrôle : chaque emblème à 24, 48 et 96 px, en sombre et en clair, et sur l'en-tête."""
    w, h = 900, 420
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' font-family='Segoe UI, sans-serif'>"]
    for j, (P, y0) in enumerate([(SOMBRE, 0), (CLAIR, 210)]):
        s.append(f"<rect y='{y0}' width='{w}' height='210' fill='{P['fond']}'/>")
        s.append(f"<rect y='{y0}' width='{w}' height='44' fill='{P['entete']}'/>")
        for i, (k, t, d, a) in enumerate(EMBLEMES):
            x = 20 + i * 176
            # sur l'en-tête : trait blanc, accent chaud sombre
            s.append(f"<g transform='translate({x} {y0 + 8}) scale(1.1667)' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
                     f"<path d='{d}' stroke='#FFFFFF'/><path d='{a}' stroke='#E39A4B'/></g>")
            s.append(f"<text x='{x + 36}' y='{y0 + 27}' font-size='14' fill='#FFFFFF'>{t}</text>")
            for sc, dx, dy in [(1, 0, 70), (2, 34, 62), (4, 86, 56)]:
                s.append(f"<g transform='translate({x + dx} {y0 + dy}) scale({sc})' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
                         f"<path d='{d}' stroke='{P['trait']}'/><path d='{a}' stroke='{P['accent']}'/></g>")
    s.append('</svg>')
    return ''.join(s)


def garde():
    """Page de garde MIHA proposée (aperçu statique, sans animation) : sigle au centre, cinq nœuds sur l'orbite."""
    cx, cy, R = 869, 383, 285
    F = "font-family='Segoe UI, sans-serif'"
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768'>",
         f"<defs><radialGradient id='f' cx='{cx}' cy='{cy}' r='820' gradientUnits='userSpaceOnUse'>"
         "<stop offset='0' stop-color='#0D4A52'/><stop offset='.45' stop-color='#0A2F36'/><stop offset='1' stop-color='#0E1B1D'/></radialGradient></defs>",
         "<rect width='1366' height='768' fill='url(#f)'/>"]
    for r, o in [(190, .22), (R, .30), (400, .14), (520, .09)]:
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#5FD0CA' stroke-opacity='{o}'/>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='100' fill='none' stroke='#5FD0CA' stroke-opacity='.6' stroke-width='1.5' stroke-dasharray='1 7' stroke-linecap='round'/>")
    for i, (k, t, d, a) in enumerate(EMBLEMES):
        th = math.radians(-60 + i * 30)
        c, si = math.cos(th), math.sin(th)
        nx, ny = cx + R * c, cy + R * si
        x1, y1, x2, y2 = cx + 104 * c, cy + 104 * si, cx + (R - 38) * c, cy + (R - 38) * si
        s.append(f"<path d='M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}' stroke='#3B6E74' stroke-width='1.5' stroke-dasharray='3 6'/>")
        pd = [.58, .38, .30, .46, .62][i]
        s.append(f"<circle cx='{x1 + (x2 - x1) * pd:.1f}' cy='{y1 + (y2 - y1) * pd:.1f}' r='4' fill='#E39A4B'/>")
        s.append(f"<circle cx='{nx:.1f}' cy='{ny:.1f}' r='34' fill='#0B2C33' stroke='#5FD0CA' stroke-width='1.5'/>")
        s.append(f"<g transform='translate({nx - 22.8:.1f} {ny - 22.8:.1f}) scale(1.9)' fill='none' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'>"
                 f"<path d='{d}' stroke='#E4EEEE'/><path d='{a}' stroke='#E39A4B'/></g>")
        s.append(f"<text x='{nx:.1f}' y='{ny + 58:.1f}' text-anchor='middle' {F} font-size='15' font-weight='600' fill='#FFFFFF'>{t}</text>")
    x0 = cx - 34
    s.append(f"<circle cx='{cx}' cy='{cy}' r='72' fill='none' stroke='#5FD0CA' stroke-width='1.5'/><circle cx='{cx}' cy='{cy}' r='62' fill='#009E99'/>"
             f"<path d='M{x0} {cy}h56M{x0 + 28} {cy - 29}v58M{x0 + 68} {cy - 29}v58' stroke='#FFFFFF' stroke-width='9' fill='none' stroke-linecap='round'/>"
             f"<circle cx='{cx + 82}' cy='{cy}' r='3' fill='#E39A4B'/>")
    s.append("<path d='M139 177h46M139 172v10M185 172v10' stroke='#E39A4B' stroke-width='2' stroke-linecap='round'/>")
    s.append(f"<text x='136' y='277' {F} font-size='76' font-weight='700' letter-spacing='11' fill='#FFFFFF'>HELORA</text>")
    s.append(f"<text x='133' y='372' {F} font-size='100' font-weight='300' letter-spacing='8' fill='#5FD0CA'>MIHA</text>")
    ini = lambda l, r: f"<tspan fill='#5FD0CA' font-weight='600'>{l}</tspan>{r}"
    s.append(f"<text x='139' y='426' {F} font-size='23' fill='#FFFFFF'>" + ini('M', 'anagement de l’') + ini('I', 'nformation ') + ini('H', 'élora ') + ini('A', 'ugmenté') + "</text>")
    s.append("<path d='M139 452.5H655' stroke='#26393C'/>")
    s.append(f"<text x='139' y='494' {F} font-size='18' fill='#A3B8BA'>BIM, numérique et intelligence artificielle</text>")
    s.append(f"<text x='139' y='522' {F} font-size='18' fill='#A3B8BA'>au service du patrimoine.</text>")
    s.append("<rect x='139' y='596' width='342' height='3' fill='#26393C'/><rect x='139' y='596' width='228' height='3' fill='#5FD0CA'/>")
    s.append(f"<text x='139' y='626' {F} font-size='13' letter-spacing='3' fill='#A3B8BA'>CHARGEMENT</text>")
    s.append(f"<text x='139' y='722' {F} font-size='13' fill='#A3B8BA'>Anand Reckem - BIM Support</text>")
    s.append('</svg>')
    return ''.join(s)


if __name__ == '__main__':
    for nom, svg in [('emblemes_planche', planche()), ('garde_proposee', garde())]:
        open(os.path.join(ICI, nom + '.svg'), 'w', encoding='utf-8').write(svg)
    for k, t, d, a in EMBLEMES:
        print(k, len(embleme(d, a, '#E4EEEE', '#E39A4B').encode()), 'octets')
