# Socle commun de la maquette Sécurité incendie de MIHA (12/12/2026).
# En-tête et rail repris de la maquette Projets (comme la maquette Environnement), entrée « Sécurité incendie » active.
import os, re, json

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, 'project')
REF = open(os.path.join(D, 'projets_main_ref.html'), encoding='utf-8').read().split('\n')
DATA = json.load(open(os.path.join(D, '..', '..', 'rounds', 'INC', 'maquette', 'chj_etages.json'), encoding='utf-8'))

FOND, PAN, BORD, TXT, SEC, GRIS, ACC, ORA, ENTETE = '#0E1B1D', '#15272A', '#26393C', '#E4EEEE', '#A3B8BA', '#8FA3A5', '#5FD0CA', '#E39A4B', '#073A43'
HACH = 'repeating-linear-gradient(135deg, #15272A 0 6px, #1E3235 6px 12px)'

entete = '\n'.join(REF[19:36])
entete = entete.replace('Garde.dc.html', 'Main.dc.html').replace('AtlasClair.dc.html', 'Main.dc.html')
entete = entete.replace('n° projet, N° FM, intitulé, site', 'site, étage, local, extincteur')
rail = '\n'.join(REF[36:50]).replace('Garde.dc.html', 'Main.dc.html').replace('Main.dc.html', 'Main.dc.html')
# Projets inactif, Sécurité incendie actif
rail = rail.replace('background: #12393B"><span style="position: absolute; left: 0; top: 0; width: 3px; height: 48px; background: #5FD0CA"></span>', 'background: transparent">', 1)
rail = rail.replace('stroke="#5FD0CA"></path><path d="M15 11.5h4V15h-4z"', 'stroke="#A3B8BA"></path><path d="M15 11.5h4V15h-4z"')
rail = rail.replace('aria-label="Sécurité incendie" title="Sécurité incendie" style="position: relative; width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; background: transparent">',
                    'aria-label="Sécurité incendie" title="Sécurité incendie" aria-current="page" style="position: relative; width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; background: #12393B"><span style="position: absolute; left: 0; top: 0; width: 3px; height: 48px; background: #5FD0CA"></span>')
rail = rail.replace('<path d="M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14" stroke="#A3B8BA">',
                    '<path d="M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14" stroke="#5FD0CA">')
assert 'aria-current="page"' in rail

ICO_INC = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14" stroke="#B9CCCD"></path><path d="M9 15h6" stroke="#E39A4B"></path></svg>'
SEP = '<svg aria-hidden="true" width="26" height="10" viewBox="0 0 26 10" fill="none" stroke="#E39A4B" stroke-width="1.5" stroke-linecap="round"><path d="M2 5h22M2 1v8M24 1v8"></path></svg>'


def fil(*parts):
    h = ICO_INC + '<span>Sécurité incendie</span>'
    for i, (txt, href) in enumerate(parts):
        last = i == len(parts) - 1
        st = 'color: #FFFFFF; font-weight: 600' if last else 'color: #B9CCCD; text-decoration: none'
        h += SEP + (f'<span style="{st}">{txt}</span>' if last or not href else f'<a href="{href}" style="{st}">{txt}</a>')
    return h


def chrome(fil_html):
    e = re.sub(r'(<nav aria-label="Fil d\'Ariane"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + '\n  ' + fil_html + '\n ' + m.group(3), entete, flags=re.S)
    return e + '\n\n' + rail


def page(titre, corps, logique='class Component extends DCLogic {\nrenderVals() { return {}; }\n}'):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
a{{color:#5FD0CA}}a:hover{{color:#E4EEEE}}
.mi button{{font-family:inherit;cursor:pointer}}
.mi button:focus-visible,.mi a:focus-visible{{outline:2px solid #5FD0CA;outline-offset:1px}}
</style>
</helmet>
<div class="mi" style="width: 1366px; height: 768px; position: relative; overflow: hidden; background: {FOND}; color: {TXT}; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px; font-variant-numeric: tabular-nums">
{corps}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":768}}}}'>
{logique}
</script>
</body>
</html>
'''


def btn(txt, href, primaire=False):
    if primaire:
        st = f'background: {ACC}; color: #06292D; border: 1px solid {ACC}; font-weight: 600'
    else:
        st = f'background: transparent; color: {TXT}; border: 1px solid #35504F'
    return f'<a href="{href}" style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; box-sizing: border-box; text-decoration: none; font-size: 13px; white-space: nowrap; flex-shrink: 0; {st}">{txt}</a>'


def section(x, y, w, h, titre, corps, label=None):
    return (f'<section aria-label="{label or titre}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 14px 16px; overflow: hidden">'
            f'<h2 style="margin: 0 0 10px; font-size: 15px; line-height: 20px; font-weight: 600">{titre}</h2>{corps}</section>')


def ecrire(nom, html):
    open(os.path.join(P, nom), 'w', encoding='utf-8').write(html)
