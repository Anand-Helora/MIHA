"""T17 table C, tour 2 : rendus de comparaison (icônes A/B/C, garde pas 30 sans coche). Écrit dans rounds/T17/C/."""
import os, sys, math
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import garde6

ICOS = [
    ('A · grue', 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z'),
    ('C · grue', 'M7 20.5V3.5M3.5 6.5h17M7 3.5 3.5 6.5M7 3.5l9.5 3M4 20.5h6M17 6.5v4', 'M15.5 10.5h3v3h-3z'),
    ('B · plan plié', 'M3.5 6.5 9 4.5l6 2 5.5-2v13l-5.5 2-6-2-5.5 2zM9 4.5v13M15 6.5v13', 'M15 9h3.5l-1 1.5 1 1.5H15'),
    ('Locaux (existant)', 'M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
]
def planche():
    W, H = 760, 300
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter, sans-serif'>"]
    for fond, tr, ac, y0 in [('#15272A', '#A3B8BA', '#E39A4B', 0), ('#FFFFFF', '#044550', '#B8610F', 150)]:
        s.append(f"<rect y='{y0}' width='{W}' height='150' fill='{fond}'/>")
        for i, (nom, d, a) in enumerate(ICOS):
            x = 20 + i * 185
            for sc, dx in [(22 / 24, 0), (48 / 24, 40)]:
                s.append(f"<g transform='translate({x + dx} {y0 + 30}) scale({sc})' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
                         f"<path d='{d}' stroke='{tr}'/><path d='{a}' stroke='{ac}'/></g>")
            s.append(f"<text x='{x}' y='{y0 + 120}' font-size='13' fill='{tr}'>{nom}</text>")
    s.append('</svg>')
    return ''.join(s)

if __name__ == '__main__':
    open(os.path.join(ICI, 'comparaison_icones.svg'), 'w').write(planche())
    # garde : orbite des tables A et B (-75 à +75, pas 30), sans coche
    garde6.A0, garde6.PAS = -75, 30
    garde6.EMBLEMES[-1] = ('projets', 'Projets', ICOS[0][1], ICOS[0][2])  # tracé de la table A
    garde6.PD = [.58, .38, .30, .30, .46, .50]
    svg = garde6.garde_svg()
    import re
    svg = re.sub(r"<path d='M[0-9.]+ [0-9.]+L[0-9.]+ [0-9.]+' stroke='#E39A4B' stroke-width='1.5' stroke-linecap='round'/>", '', svg)
    open(os.path.join(ICI, 'garde_6_noeuds_pas30.svg'), 'w').write(svg)
    print(garde6.noeuds_garde())
