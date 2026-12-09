"""Images de marque du classeur (PNG, dessinées en géométrie pure, échelle x4 pour l'impression).
- sigle_helora.png : le sigle (cercle turquoise, le + et la barre qui forment un H), d'après rounds/T17/ref/garde_actuelle.svg
- marque_helora.png : sigle + mot-symbole HELORA (Inter Bold, interlettrage large), vert foncé #044550
- cote_chaude.png : la cote orange de MIHA (|—|), repère de titre
Aucune police n'est nécessaire dans Excel : les images portent un texte de remplacement (descr) posé par gen_classeur.py."""
from PIL import Image, ImageDraw, ImageFont
import os
ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, 'img')
MARQUE, ACCENT, CHAUD = (4, 69, 80), (0, 158, 153), (184, 97, 15)
K = 4  # suréchantillonnage


def trait(d, pts, w, c):
    d.line(pts, fill=c, width=w)
    r = w / 2
    for (x, y) in (pts[0], pts[-1]):
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def sigle(diam):
    """Cercle de diamètre diam (px à 1x). Géométrie de garde_actuelle.svg : r=62, traits 9, + de -39 à +17, barres x=-11 et x=+29, y de -29 à +29."""
    s = diam * K / 124.0
    im = Image.new('RGBA', (diam * K, diam * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = diam * K / 2
    d.ellipse((0, 0, diam * K - 1, diam * K - 1), fill=ACCENT + (255,))
    w = max(2, round(9 * s))
    blanc = (255, 255, 255, 255)
    trait(d, [(c - 39 * s, c), (c + 17 * s, c)], w, blanc)
    trait(d, [(c - 11 * s, c - 29 * s), (c - 11 * s, c + 29 * s)], w, blanc)
    trait(d, [(c + 29 * s, c - 29 * s), (c + 29 * s, c + 29 * s)], w, blanc)
    return im


def marque(h=56):
    sg = sigle(h)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', int(h * 0.62 * K))
    track = int(h * 0.62 * K * 0.16)
    lettres = 'HELORA'
    larg = sum(f.getlength(ch) for ch in lettres) + track * (len(lettres) - 1)
    gap = int(h * 0.36 * K)
    W = sg.width + gap + int(larg) + 8
    im = Image.new('RGBA', (W, h * K), (255, 255, 255, 0))
    im.paste(sg, (0, 0), sg)
    d = ImageDraw.Draw(im)
    x = sg.width + gap
    asc, desc = f.getmetrics()
    bbox = f.getbbox('H')
    cap = bbox[3] - bbox[1]
    y = (h * K - cap) / 2 - bbox[1]
    for ch in lettres:
        d.text((x, y), ch, font=f, fill=MARQUE + (255,))
        x += f.getlength(ch) + track
    return im


def cote(w=44, h=10):
    im = Image.new('RGBA', (w * K, h * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lw = 2 * K
    y = h * K / 2
    trait(d, [(lw, y), (w * K - lw, y)], lw, CHAUD + (255,))
    trait(d, [(lw, lw), (lw, h * K - lw)], lw, CHAUD + (255,))
    trait(d, [(w * K - lw, lw), (w * K - lw, h * K - lw)], lw, CHAUD + (255,))
    return im


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    sigle(56).save(os.path.join(OUT, 'sigle_helora.png'))
    m = marque(56); m.save(os.path.join(OUT, 'marque_helora.png'))
    cote().save(os.path.join(OUT, 'cote_chaude.png'))
    print('marque', m.size, 'affichage', (m.size[0] // K, m.size[1] // K))
