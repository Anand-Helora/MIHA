import re
# Emblème « flamme » du menu et quatre icônes animées de l'accueil Sécurité incendie (12/12/2026).
# Format des pictogrammes animés de l'appli (Pictos PO1 à PO7, App.Formulas l.203-210) : viewBox 48, trait 1,5 arrondi,
# deux couleurs (trait, accent), tracé qui se dessine (pathLength = 1), accent dessiné 0,45 s après, et respect de
# prefers-reduced-motion. En plus : une boucle discrète, après le dessin, qui montre ce que fait l'objet.
import urllib.parse

# ---------------------------------------------------------------- emblème du menu (format Emblemes : d + a, grille 24)
FLAMME_D = ('M12 21.5c-3.9 0-6.8-2.7-6.8-6.4 0-2.6 1.3-4.4 2.7-6.1.3 1.5 1 2.6 2.1 3.2-.2-3.7 1.4-6.9 4.2-9.2'
            '.3 2.6 1.6 4.3 3 6 1.4 1.7 2.6 3.5 2.6 6.1 0 3.7-3 6.4-7.8 6.4z')
FLAMME_A = 'M12 21.5c-1.9 0-3.2-1.3-3.2-3 0-1.9 1.5-3 2.2-4.8 1 .8 1.6 1.6 1.8 2.6.5-.6.8-1.3.9-2.1 1.2 1 2.2 2.3 2.2 4.2 0 1.8-1.5 3.1-3.9 3.1z'
EXT_D, EXT_A = 'M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'   # Emblemes « incendie » actuel

def C(cx, cy, r):
    return f'M{cx - r:g} {cy:g}a{r:g} {r:g} 0 1 0 {2 * r:g} 0a{r:g} {r:g} 0 1 0 {-2 * r:g} 0'

# ---------------------------------------------------------------- quatre icônes (grille 48)
# t : tracé (couleur trait) ; a : accent dessiné ; b : éléments en boucle, (classe, tracé, couleur 't' ou 'a')
ICONES = {
    'extincteur': dict(
        titre='Extincteurs',
        t='M18 43V23a6 6 0 0 1 12 0v20zM24 17v-4M20.5 13h7M21 9.5l12.5-3.2M27.5 15.5h5.5M20.5 11c-6 0-9.5 3.6-9.5 9.5V31M8.5 31h5',
        a='M18 31h12' + C(30.5, 11, 2.2),
        b=[('s1', 'M11 34.5v3.2', 'a'), ('s2', 'M8.6 34l-1.8 2.8', 'a'), ('s3', 'M13.4 34l1.8 2.8', 'a'), ('g', 'M30.5 11l1.3-1.2', 'a')],
        boucle='projette (jet sous la lance) ; l\'aiguille du manomètre oscille'),
    'hydrant': dict(
        titre='Hydrants',
        t='M4 4v24M4 16h3' + C(18, 16, 10.5) + C(18, 16, 2.2) + 'M18 26.5v3.5c0 3.6 2.6 6.5 6.2 6.5h.8M25 32.5h5v8h-5zM30 33.5l6 1.3v3.4l-6 1.3M27.5 32.5V29h5.5',
        a='M36 34.8v3.4',
        b=[('k', C(18, 16, 6.6), 't'), ('j1', 'M38.5 36.5h8', 'a'), ('j2', 'M38.5 35l7.2-3.6', 'a'), ('j3', 'M38.5 38l7.2 3.6', 'a')],
        boucle='le tambour tourne, l\'eau sort de la lance en éventail'),
    'plan': dict(
        titre='Plans d\'évacuation',
        t='M42 17V9H6v30h36V23M6 22h12V9M30 39V28h12M22 31v8' + C(12, 32, 2),
        a='M39 17l3 3-3 3',
        b=[('r', 'M14 32h8v-8h8v-4h11', 'a'), ('p', C(12, 32, 4.2), 'a')],
        boucle='le chemin d\'évacuation file vers la sortie ; « vous êtes ici » pulse'),
    'detecteur': dict(
        titre='Détection incendie',
        t='M4 7h40M12 7v3h24V7M14 10c0 4.2 4.5 6.5 10 6.5S34 14.2 34 10M20 12.8h8',
        a=C(30.5, 12.6, .8),
        b=[('f1', 'M19 43c-2.5-2.5 2.5-4.5 0-7s2.5-4.5 0-7', 't'), ('f2', 'M29 44c-2.5-2.5 2.5-4.5 0-7s2.5-4.5 0-7', 't'),
           ('o1', 'M18 21.5a9 4.5 0 0 0 12 0', 'a'), ('o2', 'M14.5 24.5a13 6.5 0 0 0 19 0', 'a'), ('l', C(30.5, 12.6, .8), 'a')],
        boucle='la fumée monte ; le détecteur émet et son voyant clignote'),
}
ORDRE = ['extincteur', 'plan', 'hydrant', 'detecteur']

# Durée des boucles, en secondes (décision 13 de TR4 : WCAG 2.2.2, C.5) ; None = boucle sans fin (proposition 3 et 4).
BOUCLE = 5.0
# Nombre de tours de chaque mouvement après le tracé (décision N.4 d'Anand, 12/12/2026 23 h 28 : « on fait 1 fois l'animation »).
TOURS = 1

def _finies(css_txt, p):
    """Chaque boucle tourne environ BOUCLE secondes, puis l'icône reste sur l'état de « réduire les animations »."""
    if BOUCLE is None:
        return css_txt
    def rep(m):
        # tout le mouvement compte (WCAG 2.2.2) : début de la boucle, décalage le plus long d'une variante (+0,5 s), durée la plus longue du groupe (jets : 0,7 s)
        dur = max(float(m.group(2)), .7 if m.group(1).endswith('J') else 0)
        n = TOURS if TOURS else max(1, int((BOUCLE - float(m.group(4)) - .5) // dur))
        return f'{m.group(1)} {m.group(2)}s {m.group(3)} {m.group(4)}s {n} backwards'
    css_txt = re.sub(r'(\w+) (\d*\.?\d+)s ((?:cubic-bezier\([^)]*\)|steps\([^)]*\)|[a-z-]+)) (\d*\.?\d+)s infinite both', rep, css_txt)
    assert 'infinite' not in css_txt
    return css_txt + f'.{p} .p,.{p} .o2,.{p} .f2,.{p} .d1{{opacity:0}}'

def css(p, delai=0.0):
    return _finies(_css(p, delai), p)

def _css(p, delai=0.0):
    """Feuille de style propre à une icône (préfixe p : plusieurs icônes cohabitent dans une page)."""
    d0, d1, B = delai, delai + .45, delai + 1.15
    return (f'.{p} .t{{stroke-dasharray:1;stroke-dashoffset:1;animation:{p}T .7s cubic-bezier(.3,0,.2,1) {d0:.2f}s 1 forwards}}'
            f'.{p} .a{{stroke-dasharray:1;stroke-dashoffset:1;animation:{p}T .45s cubic-bezier(.3,0,.2,1) {d1:.2f}s 1 forwards}}'
            f'@keyframes {p}T{{to{{stroke-dashoffset:0}}}}'
            f'.{p} .b{{transform-box:fill-box;transform-origin:center}}'
            # extincteur : trois jets en bouffées, aiguille du manomètre
            f'.{p} .s1,.{p} .s2,.{p} .s3{{animation:{p}S 1.6s ease-out {B:.2f}s infinite both}}.{p} .s2{{animation-delay:{B + .12:.2f}s}}.{p} .s3{{animation-delay:{B + .24:.2f}s}}'
            f'@keyframes {p}S{{0%{{opacity:0;transform:translateY(-2px)}}25%{{opacity:1}}70%{{opacity:0;transform:translateY(3px)}}100%{{opacity:0}}}}'
            f'@keyframes {p}V{{from{{opacity:0}}to{{opacity:1}}}}'
            f'.{p} .g{{transform-box:view-box;transform-origin:30.5px 11px;animation:{p}G 2.4s ease-in-out {B:.2f}s infinite both,{p}V .3s ease {B - .2:.2f}s 1 both}}'
            f'@keyframes {p}G{{0%,100%{{transform:rotate(-25deg)}}50%{{transform:rotate(35deg)}}}}'
            # hydrant : le tambour tourne (tuyau qui se déroule), jet qui coule, goutte au bout
            f'.{p} .k{{stroke-dasharray:3 2.4;transform-box:view-box;transform-origin:18px 16px;animation:{p}K 3.2s linear {B:.2f}s infinite both,{p}V .3s ease {B - .2:.2f}s 1 both}}'
            f'@keyframes {p}K{{to{{transform:rotate(-360deg)}}}}'
            # hydrant : jet qui coule, goutte qui tombe au bout
            f'.{p} .j1,.{p} .j2,.{p} .j3{{stroke-dasharray:2 2.6;animation:{p}J .6s linear {B:.2f}s infinite both,{p}V .3s ease {B:.2f}s 1 both}}.{p} .j2,.{p} .j3{{animation-duration:.7s}}'
            f'@keyframes {p}J{{from{{stroke-dashoffset:9.2}}to{{stroke-dashoffset:0}}}}'
            f'.{p} .d1{{animation:{p}D 1.1s cubic-bezier(.5,0,1,1) {B + .3:.2f}s infinite both}}'
            f'@keyframes {p}D{{0%{{opacity:0;transform:translateY(-3px)}}20%{{opacity:1}}100%{{opacity:0;transform:translateY(5px)}}}}'
            # plan : chemin qui file vers la sortie, point qui pulse
            f'.{p} .r{{stroke-dasharray:2.5 2.5;animation:{p}R .9s linear {B:.2f}s infinite both,{p}V .35s ease {B - .3:.2f}s 1 both}}'
            f'@keyframes {p}R{{from{{stroke-dashoffset:10}}to{{stroke-dashoffset:0}}}}'
            f'.{p} .p{{animation:{p}P 1.8s ease-out {B:.2f}s infinite both}}'
            f'@keyframes {p}P{{0%{{opacity:.9;transform:scale(.5)}}100%{{opacity:0;transform:scale(1.2)}}}}'
            # détecteur : fumée qui monte, ondes, voyant
            f'.{p} .f1,.{p} .f2{{animation:{p}F 2.8s ease-in {B:.2f}s infinite both}}.{p} .f2{{animation-delay:{B + .5:.2f}s}}'
            f'@keyframes {p}F{{0%{{opacity:0;transform:translateY(4px)}}25%{{opacity:.9}}70%{{opacity:.6}}100%{{opacity:0;transform:translateY(-14px)}}}}'
            f'.{p} .o1,.{p} .o2{{animation:{p}O 2.8s ease-out {B:.2f}s infinite both}}.{p} .o2{{animation-delay:{B + .25:.2f}s}}'
            f'@keyframes {p}O{{0%,55%{{opacity:0}}65%{{opacity:1}}100%{{opacity:0}}}}'
            f'.{p} .l{{animation:{p}L 1.3s steps(1) {B:.2f}s infinite both}}'
            f'@keyframes {p}L{{0%{{opacity:1}}50%{{opacity:.15}}}}'
            f'@media (prefers-reduced-motion:reduce){{.{p} .t,.{p} .a{{animation:none;stroke-dashoffset:0}}.{p} .b{{animation:none;opacity:1;transform:none;stroke-dasharray:none}}.{p} .r,.{p} .j1,.{p} .j2,.{p} .j3{{stroke-dasharray:2.5 2.5}}.{p} .k{{stroke-dasharray:3 2.4}}.{p} .p,.{p} .o2,.{p} .f2,.{p} .d1{{opacity:0}}}}')

def svg(nom, trait, accent, taille=96, delai=0.0, p=None, sw=1.5):
    """SVG en ligne, animé. p : préfixe unique dans la page."""
    i = ICONES[nom]; p = p or 'an' + nom[:3]
    boucles = ''.join(f'<path class="b {c}" d="{d}" stroke="{trait if k == "t" else accent}"/>' for c, d, k in i['b'])
    return (f'<svg aria-hidden="true" class="{p}" width="{taille}" height="{taille}" viewBox="0 0 48 48" fill="none" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round" style="display: block; overflow: visible"><style>{css(p, delai)}</style>'
            f'<path class="t" pathLength="1" d="{i["t"]}" stroke="{trait}"/><path class="a" pathLength="1" d="{i["a"]}" stroke="{accent}"/>{boucles}</svg>')

def data_uri(nom, trait, accent, delai=0.15):
    """Même icône pour une Image Power Apps (comme la table Pictos) : data URI encodée, styles dans le SVG."""
    s = svg(nom, trait, accent, 48, delai, 'x').replace(' aria-hidden="true"', '').replace(' style="display: block; overflow: visible"', '')
    s = s.replace('<svg ', "<svg xmlns='http://www.w3.org/2000/svg' ", 1).replace('"', "'")
    return 'data:image/svg+xml;utf8,' + urllib.parse.quote(s, safe=" :/=',;()-.")     # # -> %23, comme Pictos

def emblème(trait='#B9CCCD', accent='#E39A4B', t=22):
    return (f'<svg aria-hidden="true" width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{FLAMME_D}" stroke="{trait}"/><path d="{FLAMME_A}" stroke="{accent}"/></svg>')
