"""T13, table B : icônes des disciplines d'éléments (grille 24, trait 1,5, un détail chaud), planche de contrôle.
Écrit uniquement dans rounds/T13/B/.  Usage : python3 -B rounds/T13/B/icones_t13b.py"""
import os, subprocess

ICI = os.path.dirname(os.path.abspath(__file__))

# k, titre, trait (d), accent chaud (a) ; k = clé rendue par DiscCle() ; "" = filtre « Toutes »
DISC = [
    ('', 'Toutes',
     'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4z',
     'M13 13h7v7h-7z'),
    ('mobile', 'Mobilier mobile',
     'M8.5 3.5h7a1 1 0 0 1 1 1v6h-9v-6a1 1 0 0 1 1-1zM5.5 10.5h13V13h-13zM12 13v4M6.5 17h11',
     'M5.25 19.5a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0M16.25 19.5a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0'),
    ('fixe', 'Mobilier fixe',
     'M8 3h11v18H8zM13.5 3v18M11.5 10.5v3M15.5 10.5v3',
     'M4.5 3v18M4.5 7H8M4.5 17H8'),
    ('elec', 'Électrique',
     'M6 3h12a3 3 0 0 1 3 3v12a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3zM7 12a5 5 0 1 0 10 0a5 5 0 1 0-10 0',
     'M9.75 11v2M14.25 11v2'),
    ('hydro', 'Hydraulique',
     'M3 7.5v6M3 9h9a6 6 0 0 1 6 6v1h-3.5v-1a2.5 2.5 0 0 0-2.5-2.5H3M8 9V5.5M5.5 5.5h5',
     'M16.25 17.6c-.9 1.1-1.4 1.8-1.4 2.4a1.4 1.4 0 0 0 2.8 0c0-.6-.5-1.3-1.4-2.4z'),
    ('menuis', 'Menuiserie',
     'M14 4.5h4V21M3 21h18M6 5.5l8-2V21l-8-1.5z',
     'M11.5 11.5v2'),
    ('signal', 'Signalisation',
     'M8 3v18M5.5 21h5M8 4.5h9.5L20 7l-2.5 2.5H8M8 12H5.5L3.5 14l2 2H8',
     'M10.5 7h5'),
    ('autre', 'Autre (défaut)',
     'M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5',
     'M12 12v9'),
]

SOMBRE = {'fond': '#0E1B1D', 'surface': '#15272A', 'trait': '#E4EEEE', 'discret': '#A3B8BA', 'accent': '#E39A4B', 'cadre': '#5E7C7F', 'encre': '#E4EEEE'}
CLAIR = {'fond': '#F3F6F6', 'surface': '#FFFFFF', 'trait': '#044550', 'discret': '#4A6166', 'accent': '#B8610F', 'cadre': '#8DA3A6', 'encre': '#0F2A2F'}
FONT = "font-family='Segoe UI, Open Sans, sans-serif'"


def svg24(d, a, trait, accent):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
            f"<path d='{d}' stroke='{trait}'/><path d='{a}' stroke='{accent}'/></svg>")


def g(d, a, x, y, s, trait, accent, sw=1.5):
    return (f"<g transform='translate({x} {y}) scale({s})' fill='none' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round'>"
            f"<path d='{d}' stroke='{trait}'/><path d='{a}' stroke='{accent}'/></g>")


def sans_photo(d, a, x, y, l, h, P):
    """Vignette « pas de photo » : cadre pointillé (grammaire « à compléter ») et icône de la discipline à 48 px."""
    return (f"<rect x='{x + .75}' y='{y + .75}' width='{l - 1.5}' height='{h - 1.5}' rx='2' fill='none' stroke='{P['cadre']}' stroke-width='1.5' stroke-dasharray='4 4'/>"
            + g(d, a, x + (l - 48) / 2, y + (h - 48) / 2, 2, P['discret'], P['accent'], 1.1))


def planche():
    w, h = 1180, 560
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' {FONT}>"]
    for (P, y0, nom) in [(SOMBRE, 0, 'Thème vert sombre'), (CLAIR, 280, 'Thème clair')]:
        s.append(f"<rect y='{y0}' width='{w}' height='280' fill='{P['fond']}'/>")
        s.append(f"<text x='20' y='{y0 + 26}' font-size='13' font-weight='600' fill='{P['encre']}'>{nom} · 16, 24 et 48 px · vignette sans photo (cadre pointillé)</text>")
        for i, (k, t, d, a) in enumerate(DISC):
            x = 20 + i * 145
            s.append(f"<text x='{x}' y='{y0 + 56}' font-size='12' fill='{P['discret']}'>{t}</text>")
            s.append(g(d, a, x, y0 + 74, 16 / 24, P['discret'], P['accent']))
            s.append(g(d, a, x + 26, y0 + 70, 1, P['trait'], P['accent']))
            s.append(g(d, a, x + 60, y0 + 64, 2, P['trait'], P['accent']))
            s.append(f"<rect x='{x}' y='{y0 + 130}' width='128' height='128' fill='{P['surface']}'/>")
            s.append(sans_photo(d, a, x, y0 + 130, 128, 128, P))
    s.append('</svg>')
    return ''.join(s)


def rendre(nom, svg, w=None):
    p = os.path.join(ICI, nom)
    open(p + '.svg', 'w', encoding='utf-8').write(svg)
    subprocess.run(['rsvg-convert', '-o', p + '.png', p + '.svg'], check=True)


if __name__ == '__main__':
    rendre('icones_planche', planche())
    for k, t, d, a in DISC:
        print(f'{k or "tous":7s} {len(svg24(d, a, "#E4EEEE", "#E39A4B").encode())} octets')
