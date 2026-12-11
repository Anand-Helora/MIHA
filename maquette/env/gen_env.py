# Maquette du module Environnement de MIHA (TRAME ENV-M1, 11/12/2026).
# Données : rounds/ENV/DONNEES.md (relevé du 11/12). Décisions : rounds/ENV/TRAME_DECISION.md.
import json, os, re, datetime

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, 'project')
REF = open(os.path.join(D, 'projets_main_ref.html'), encoding='utf-8').read().split('\n')

FOND, PAN, BORD, TXT, SEC, GRIS, ACC, ORA, ENTETE = '#0E1B1D', '#15272A', '#26393C', '#E4EEEE', '#A3B8BA', '#8FA3A5', '#5FD0CA', '#E39A4B', '#073A43'
HACH = 'repeating-linear-gradient(135deg, #15272A 0 6px, #1E3235 6px 12px)'

# --- en-tête et rail repris de la maquette Projets (lignes 20 à 50), adaptés
entete = '\n'.join(REF[19:36])
entete = entete.replace('Garde.dc.html', 'Main.dc.html').replace('AtlasClair.dc.html', 'Main.dc.html')
entete = entete.replace('n° projet, N° FM, intitulé, site', 'site, BU, local')
rail = '\n'.join(REF[36:50]).replace('Garde.dc.html', 'Main.dc.html')
# Projets inactif, Environnement actif
rail = rail.replace('background: #12393B"><span style="position: absolute; left: 0; top: 0; width: 3px; height: 48px; background: #5FD0CA"></span>', 'background: transparent">', 1)
rail = rail.replace('stroke="#5FD0CA"></path><path d="M15 11.5h4V15h-4z"', 'stroke="#A3B8BA"></path><path d="M15 11.5h4V15h-4z"')
rail = rail.replace('aria-label="Environnement" title="Environnement" style="position: relative; width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; background: transparent">',
                    'aria-label="Environnement" title="Environnement" aria-current="page" style="position: relative; width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; background: #12393B"><span style="position: absolute; left: 0; top: 0; width: 3px; height: 48px; background: #5FD0CA"></span>')
rail = rail.replace('<path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14z" stroke="#A3B8BA">', '<path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14z" stroke="#5FD0CA">')

ICO_ENV = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14z" stroke="#B9CCCD"></path><path d="M5 19l9-9" stroke="#E39A4B"></path></svg>'
SEP = '<svg aria-hidden="true" width="26" height="10" viewBox="0 0 26 10" fill="none" stroke="#E39A4B" stroke-width="1.5" stroke-linecap="round"><path d="M2 5h22M2 1v8M24 1v8"></path></svg>'

def fil(*parts):
    h = ICO_ENV + '<span>Environnement</span>'
    for i, (txt, href) in enumerate(parts):
        last = i == len(parts) - 1
        st = 'color: #FFFFFF; font-weight: 600' if last else 'color: #B9CCCD; text-decoration: none'
        h += SEP + (f'<span style="{st}">{txt}</span>' if last or not href else f'<a href="{href}" style="{st}">{txt}</a>')
    return h

def chrome(fil_html):
    e = re.sub(r'(<nav aria-label="Fil d\'Ariane"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + '\n  ' + fil_html + '\n ' + m.group(3), entete, flags=re.S)
    return e + '\n\n' + rail

BANDEAU = (f'<div role="note" style="position: absolute; left: 56px; top: 56px; width: 1310px; height: 30px; box-sizing: border-box; padding: 0 24px; '
           f'display: flex; align-items: center; gap: 10px; background: #2A2216; border-bottom: 1px solid {ORA}; color: #F1D3B0; font-size: 13px">'
           f'<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{ORA}" stroke-width="2" stroke-linecap="round"><path d="M12 3 2 20h20zM12 10v4M12 17v.5"></path></svg>'
           '<b style="font-weight: 600; color: #FFFFFF">Données Melina d\'exemple ou à confirmer</b>'
           '<span>saisies du 3 au 5/12/2026 sur un seul site (CHJ). Lecture seule, lu le 11/12/2026.</span></div>')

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
    return f'<a href="{href}" style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; box-sizing: border-box; text-decoration: none; font-size: 13px; {st}">{txt}</a>'

MELINA_ICO = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"></path></svg>'

def section(x, y, w, h, titre, corps, label=None):
    return (f'<section aria-label="{label or titre}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 14px 16px; overflow: hidden">'
            f'<h2 style="margin: 0 0 10px; font-size: 15px; line-height: 20px; font-weight: 600">{titre}</h2>{corps}</section>')

def statut(txt, kind):
    # 4 signes : b2 (orange plein), verif (contour orange), gris (non renseigné / non calculable), ok (accent)
    if kind == 'b2':
        return f'<span style="display: inline-block; padding: 1px 6px; background: {ORA}; color: #1A1206; font-weight: 600; font-size: 12px">{txt}</span>'
    if kind == 'verif':
        return f'<span style="display: inline-block; padding: 0 6px; border: 1px solid {ORA}; color: #F1D3B0; font-size: 12px">{txt}</span>'
    if kind == 'gris':
        return f'<span style="display: inline-block; padding: 0 6px; border: 1px dashed #4A6366; color: {GRIS}; font-size: 12px">{txt}</span>'
    return f'<span style="display: inline-block; padding: 0 6px; border: 1px solid #4A6366; color: {TXT}; font-size: 12px">{txt}</span>'

# ------------------------------------------------------------------ données (DONNEES.md)
POLES = [('PO1', [('CHJ', 119), ('KEN', 60), ('CHN', 47), ('CHL', 36), ('CHW', 22), ('CON', 20), ('CHT', 9), ('HDN', 4)]),
         ('PO2', [('CHA', 15), ('BUI', 12), ('VIS', 6), ('ECA', 4), ('NDF', 4), ('RAM', 4)]),
         ('PO3', [('CAN', 4), ('MAU', 4), ('MDJ', 3), ('ENF', 2), ('MAL', 2), ('NIV', 2)]),
         ('PO4', [('ESP', 10), ('PIT', 5)]),
         ('PO5', [('REG', 6), ('PER', 2)])]
assert sum(n for _, s in POLES for _, n in s) == 402 and sum(len(s) for _, s in POLES) == 24

TYPES = {'PMC': 'PMC', 'VER': 'Verre', 'PAP': 'Papier et carton', 'CON': 'Papiers confidentiels', 'PIL': 'Piles et petites batteries',
         'B2': "Déchets d'activités de soins à risque infectieux (DASRI)", 'CYT': 'Déchets cytotoxiques et cytostatiques',
         'MED': 'Médicaments périmés ou non utilisés', 'DEEE': 'Équipements électriques et électroniques',
         'RES': 'Déchets résiduels assimilés ménagers', 'CHI': 'Produits chimiques de laboratoire', 'ORG': 'Déchets organiques de cuisine'}
B2 = {'B2', 'CYT'}   # AGW 30/06/1994, art. 1, 6° : seule classe certaine par le texte
ETAGES = [  # bloc, étage, [(code type, point de dépôt)]
    ('A', 'N06', [('CON', 'CHJ/A/N06/027')]),
    ('A', 'N05', [('B2', 'CHJ/A/N05/025'), ('ORG', 'CHJ/A/N05/025')]),
    ('A', 'N04', [('PAP', 'CHJ/A/N04/057'), ('DEEE', 'CHJ/A/N04/057')]),
    ('A', 'N03', [('PMC', 'CHJ/A/N03/063'), ('RES', 'CHJ/A/N03/063'), ('CYT', 'CHJ/A/N03/063'), ('MED', 'CHJ/A/N03/063')]),
    ('A', 'N02', [('PMC', 'CHJ/A/N02/070')]),
    ('A', 'N01', [('VER', 'CHJ/A/N01/072'), ('PIL', 'CHJ/A/N01/063')]),
    ('A', 'N00', [('PMC', 'CHJ/A/N00/029'), ('PAP', 'CHJ/A/N00/029'), ('B2', 'CHJ/A/N00/029')]),
    ('B', 'N02', [('PMC', 'CHJ/B/N02/015')]),
]
AFF = [a for _, _, l in ETAGES for a in l]
NB_AFF = len(AFF); assert NB_AFF == 16
NB_ET = len(ETAGES); assert NB_ET == 8
POINTS = sorted({p for _, p in AFF}); assert len(POINTS) == 9
ET_B2 = [e for e in ETAGES if any(t in B2 for t, _ in e[2])]; assert len(ET_B2) == 3
AFF_B2 = [a for a in AFF if a[0] in B2]; assert len(AFF_B2) == 3
NON_PMC = [a for a in AFF if a[0] != 'PMC']; assert len(NON_PMC) == 12
PT_PARTAGES = sorted({p for t, p in AFF if t in B2 and any(p2 == p and t2 not in B2 for t2, p2 in AFF)})
assert PT_PARTAGES == ['CHJ/A/N00/029', 'CHJ/A/N03/063', 'CHJ/A/N05/025']
TYPES_UTIL = {t for t, _ in AFF}; assert len(TYPES_UTIL) == 11 and 'CHI' not in TYPES_UTIL
SANS = 119 - NB_ET  # 111

# ------------------------------------------------------------------ 1. tableau de bord groupe
ICO = {
 'site': '<path d="M12 21s-7-6.5-7-11a7 7 0 0 1 14 0c0 4.5-7 11-7 11z"></path><circle cx="12" cy="10" r="2.5"></circle>',
 'etages': '<path d="M4 21h16M6 21V4h12v17M9 8h2M13 8h2M9 12h2M13 12h2M9 16h2M13 16h2"></path>',
 'flux': '<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3M18 3v4h-4M6 21v-4h4"></path>',
 'prop': '<path d="M4 13l3-8h10l3 8v6H4zM4 13h5l1 2h4l1-2h5"></path>',
 'b2': '<path d="M18 2l4 4M17 7l3-3M14 4l6 6M15 9l-8 8-4 1 1-4 8-8M10 12l2 2"></path>',
 'point': '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11v5M14 11v5"></path>',
 'qualite': '<path d="M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3M20 6v5M15 18l2 2 4-4"></path>',
 'balance': '<path d="M12 4v16M8 20h8M5 8h14M5 8l-3 6h6zM19 8l-3 6h6z"></path>',
 'circuit': '<path d="M6 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM18 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM6 15V9a3 3 0 0 1 3-3h7M18 9v6a3 3 0 0 1-3 3H8"></path>',
}
def ico(nom, coul=ACC, t=20):
    return f'<svg aria-hidden="true" width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="{coul}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICO[nom]}</svg>'
def pastille(nom, coul=ACC, fond='#12393B'):
    return f'<span style="width: 40px; height: 40px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: {fond}">{ico(nom, coul, 22)}</span>'

def jauge(v, n, t=44):
    # demi-cercle : arc de fond et arc de valeur (v sur n), sans pourcentage écrit
    r = 18; L = 3.14159 * r; f = L * v / n
    return (f'<svg role="img" aria-label="{v} sur {n}" width="{t}" height="{t * 0.62:.0f}" viewBox="0 0 44 27" fill="none" stroke-width="5" style="flex-shrink: 0; margin-top: 4px">'
            f'<path d="M4 24a18 18 0 0 1 36 0" stroke="#26393C"></path>'
            f'<path d="M4 24a18 18 0 0 1 36 0" stroke="{ACC}" stroke-dasharray="{f:.1f} 200"></path></svg>')

def tuile(x, y, w, nom, gros, titre, detail, aria, j=None):
    return (f'<div role="group" aria-label="{aria}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: 104px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 12px 14px; display: flex; gap: 12px">'
            f'{jauge(*j) if j else pastille(nom)}<div style="min-width: 0">'
            f'<div style="font-size: 26px; line-height: 30px; font-weight: 600">{gros}</div>'
            f'<div style="font-size: 13px; line-height: 18px; margin-top: 2px">{titre}</div>'
            f'<div style="font-size: 12px; line-height: 16px; color: {SEC}; margin-top: 2px">{detail}</div></div></div>')

tw, tx0, ty = 310, 72, 152
tuiles = ''.join([
    tuile(tx0, ty, tw, 'site', '1 <span style="font-size: 15px; font-weight: 400">site sur 24</span>', 'renseigné dans Melina', 'CHJ ; les 23 autres : non déployés', 'Sites renseignés', (1, 24)),
    tuile(tx0 + (tw + 12), ty, tw, 'etages', f'{NB_ET} <span style="font-size: 15px; font-weight: 400">BU sur 119</span>', 'avec au moins un flux au CHJ', f'{SANS} BU du CHJ sans flux', 'BU avec un flux', (NB_ET, 119)),
    tuile(tx0 + 2 * (tw + 12), ty, tw, 'flux', f'{NB_AFF} <span style="font-size: 15px; font-weight: 400">affectations</span>', f'{len(TYPES_UTIL)} types sur 12, {len(POINTS)} points de dépôt', 'absent : chimiques de labo', 'Affectations'),
    tuile(tx0 + 3 * (tw + 12), ty, tw, 'prop', '12 <span style="font-size: 15px; font-weight: 400">en attente</span>', 'propositions du terrain, sur 29', 'saisies du 3 au 5/12 (6 à 8 jours)', 'Propositions'),
])

def carte_site(code, n):
    if code == 'CHJ':
        pct = round(100 * NB_ET / n, 1)
        return (f'<a href="Coupe.dc.html" title="CHJ : {NB_ET} BU sur {n} avec un flux. Ouvrir la coupe" style="width: 56px; height: 36px; box-sizing: border-box; padding: 3px 5px 0; border: 1px solid {ACC}; background: #12393B; color: {TXT}; text-decoration: none; display: flex; flex-direction: column; position: relative">'
                f'<b style="font-size: 12px; line-height: 14px; font-weight: 600">CHJ</b><span style="font-size: 11px; line-height: 13px">{NB_ET}/{n}</span>'
                f'<span style="position: absolute; left: 0; right: 0; bottom: 0; height: 4px; background: #26393C"><span style="display: block; width: {pct}%; height: 4px; background: {ACC}"></span></span></a>')
    return (f'<span title="{code} : {n} BU, non déployé dans Melina" style="width: 56px; height: 36px; box-sizing: border-box; padding: 3px 5px 0; border: 1px dashed #3E5659; background: {HACH}; color: {GRIS}; display: flex; flex-direction: column">'
            f'<span style="font-size: 12px; line-height: 14px; font-weight: 600">{code}</span><span style="font-size: 11px; line-height: 13px">{n} BU</span></span>')

def bu_flux(pole):
    return NB_ET if pole == 'PO1' else 0

def ligne_pole(pole, sites, y):
    tot = sum(n for _, n in sites)
    dep_ = sum(1 for c, _ in sites if c == 'CHJ')
    return (f'<div style="position: absolute; left: 16px; top: {y}px; width: 620px; display: flex; align-items: center; gap: 10px">'
            f'<div style="width: 112px; flex-shrink: 0; display: flex; flex-direction: column">'
            f'<b style="font-size: 13px; font-weight: 600">{pole}</b>'
            f'<span style="font-size: 11px; color: {SEC}">{len(sites)} sites · {tot} BU</span>'
            f'<span style="display: flex; align-items: center; gap: 6px; font-size: 11px; line-height: 14px; color: {ACC if dep_ else GRIS}">'
            f'<span style="display: block; width: 44px; height: 4px; background: #26393C"><span style="display: block; width: {100 * bu_flux(pole) / tot:.1f}%; min-width: {2 if bu_flux(pole) else 0}px; height: 4px; background: {ACC}"></span></span>{bu_flux(pole)} avec flux</span></div>'
            f'<div style="display: flex; flex-wrap: wrap; gap: 6px">{"".join(carte_site(c, n) for c, n in sites)}</div></div>')

dep = ''.join(ligne_pole(p, s, 42 + i * 46) for i, (p, s) in enumerate(POLES))
dep += (f'<div style="position: absolute; left: 16px; bottom: 10px; display: flex; align-items: center; gap: 16px; font-size: 12px; color: {SEC}">'
        f'<span style="display: flex; align-items: center; gap: 6px"><span style="width: 18px; height: 12px; border: 1px solid {ACC}; background: #12393B"></span>déployé (barre : BU avec un flux)</span>'
        f'<span style="display: flex; align-items: center; gap: 6px"><span style="width: 18px; height: 12px; border: 1px dashed #3E5659; background: {HACH}"></span>non déployé</span>'
        f'<span>nombre = BU du site ; aucun pourcentage de groupe</span></div>')
sec_dep = section(72, 268, 652, 314, 'Déploiement par pôle et par site', dep)

def item(sig, nom, coul, txt, det):
    return (f'<li style="display: flex; gap: 10px; padding: 8px 0; border-top: 1px solid {BORD}">'
            f'<span style="width: 28px; flex-shrink: 0; padding-top: 1px">{ico(nom, coul, 22)}</span>'
            f'<div style="display: flex; flex-direction: column; gap: 3px">'
            f'<div style="display: flex; align-items: center; gap: 8px">{sig}<span style="font-size: 13px">{txt}</span></div>'
            f'<span style="font-size: 12px; line-height: 16px; color: {SEC}">{det}</span></div></li>')

surv = '<ul style="list-style: none; margin: 0; padding: 0">' + ''.join([
    item(statut(f'{len(ET_B2)} BU', 'b2'), 'b2', ORA, 'avec un flux B2 (infectieux, cytotoxiques)', 'A/N00, A/N03, A/N05 · classe B2 : AGW 30/06/1994, art. 1, 6°'),
    item(statut(f'{len(AFF_B2)} affectations', 'verif'), 'circuit', ORA, 'B2 rattachées au circuit PMC', 'À vérifier dans Melina · le contrôle du 04/12 ne vaut que pour le PMC'),
    item(statut(f'{len(PT_PARTAGES)} points', 'verif'), 'point', ORA, 'reçoivent du B2 et d\'autres flux', 'À examiner · AGW art. 3 et 4, interprétation à valider'),
    item(statut('12 sur 16', 'verif'), 'qualite', ORA, 'affectations sur un circuit d\'un autre type', 'Qualité des données · circuit de type PMC (lu le 11/12)'),
    item(statut('non calculable', 'gris'), 'balance', GRIS, 'couverture attendue, poids, coûts, permis', 'Pas de type de BU ni de données d\'enlèvement'),
]) + '</ul>'
sec_surv = section(736, 268, 614, 400, 'À surveiller', surv)

circ = (f'<div style="display: flex; align-items: center; gap: 12px; font-size: 13px">{ico("circuit")}<b style="font-weight: 600">1 circuit publié</b><span>CIR-CHJ-PMC-001, révision 1</span>'
        f'{statut("contrôlé conforme le 04/12/2026", "ok")}</div>'
        f'<div style="margin-top: 4px; font-size: 12px; color: {SEC}">valide depuis le 03/12/2026 · départ CHJ/A/N02/004 · enlèvement CHJ/PKG/S-2/011 · 1 étape</div>')
sec_circ = section(72, 594, 652, 86, 'Circuits', circ)

actions = (f'<div style="position: absolute; left: 72px; top: 690px; display: flex; gap: 10px">'
           f'{btn("Ouvrir la coupe du CHJ", "Coupe.dc.html", True)}{btn("Fiche du flux DASRI", "FicheFlux.dc.html")}'
           f'{btn(MELINA_ICO + "Ouvrir dans Melina", "#")}</div>'
           f'<p style="position: absolute; left: 640px; top: 690px; width: 700px; margin: 0; font-size: 12px; line-height: 17px; color: {SEC}">'
           f'Sources : Melina-Flow, Melina-Type, Melina-Routing, Melina-Propositions, Helora - Business Units. MIHA n\'écrit rien dans Melina. '
           f'Aucun nom de personne n\'est affiché.</p>')

tete = (f'<h1 style="position: absolute; left: 72px; top: 98px; margin: 0; font-size: 24px; line-height: 30px; font-weight: 600">Environnement · tableau de bord du groupe</h1>'
        f'<p style="position: absolute; left: 72px; top: 128px; margin: 0; font-size: 13px; color: {SEC}">Regard en lecture seule sur les circuits de déchets de Melina.</p>')

main = page('Environnement, tableau de bord du groupe', chrome(fil(('Groupe', None))) + '\n' + BANDEAU + tete + tuiles + sec_dep + sec_surv + sec_circ + actions)

# ------------------------------------------------------------------ 2. coupe du site (CHJ)
def puce(t):
    lib = 'DASRI' if t == 'B2' else t
    if t in B2:
        return f'<span title="{TYPES[t]} : classe B2" style="display: inline-block; padding: 1px 6px; background: {ORA}; color: #1A1206; font-weight: 600; font-size: 12px">{lib}</span>'
    return f'<span title="{TYPES[t]}" style="display: inline-block; padding: 0 6px; border: 1px solid #4A6366; color: {TXT}; font-size: 12px">{lib}</span>'

def barre(bloc, et, aff, sel=False):
    pts = sorted({p for _, p in aff})
    b2 = any(t in B2 for t, _ in aff)
    fond = '#12393B' if sel else PAN
    bord = ACC if sel else BORD
    marque = (f'<span style="width: 6px; align-self: stretch; background: {ORA}" title="BU avec un flux B2"></span>' if b2
              else f'<span style="width: 6px; align-self: stretch; background: transparent"></span>')
    return (f'<a href="FicheBU.dc.html" aria-label="BU CHJ/{bloc}/{et}, {len(aff)} flux{", dont B2" if b2 else ""}" style="display: flex; align-items: center; gap: 10px; height: 44px; box-sizing: border-box; padding-right: 10px; background: {fond}; border: 1px solid {bord}; color: {TXT}; text-decoration: none">'
            f'{marque}<b style="width: 40px; font-weight: 600">{et}</b>'
            f'<span style="display: flex; gap: 4px; flex-wrap: wrap; width: 210px">{"".join(puce(t) for t, _ in aff)}</span>'
            f'<span style="font-size: 12px; color: {SEC}">{" · ".join(p.split("/", 1)[1] for p in pts)}</span></a>')

blocA = ''.join(barre(b, e, a, sel=(e == 'N03' and b == 'A')) for b, e, a in ETAGES if b == 'A')
blocB = ''.join(barre(b, e, a) for b, e, a in ETAGES if b == 'B')
coupe_corps = (
    f'<div style="position: absolute; left: 16px; top: 46px; width: 470px">'
    f'<div style="font-size: 12px; color: {SEC}; margin-bottom: 6px">Bloc A · BU avec un flux</div>'
    f'<div style="display: flex; flex-direction: column; gap: 6px">{blocA}</div></div>'
    f'<div style="position: absolute; left: 504px; top: 46px; width: 470px">'
    f'<div style="font-size: 12px; color: {SEC}; margin-bottom: 6px">Bloc B · BU avec un flux</div>'
    f'<div style="display: flex; flex-direction: column; gap: 6px">{blocB}</div>'
    f'<div style="margin-top: 18px; height: 124px; box-sizing: border-box; padding: 12px 14px; background: {HACH}; border: 1px dashed #3E5659; color: {GRIS}">'
    f'<div style="font-size: 20px; font-weight: 600">{SANS} BU</div>'
    f'<div style="font-size: 13px; margin-top: 4px">du CHJ sans flux renseigné dans Melina, tous blocs confondus</div>'
    f'<div style="font-size: 12px; margin-top: 6px">Dans MIHA, ils restent visibles sur la coupe, hachurés.</div></div>'
    f'<div style="margin-top: 18px; font-size: 12px; line-height: 18px; color: {SEC}">'
    f'<div style="display: flex; align-items: center; gap: 8px"><span style="width: 6px; height: 14px; background: {ORA}"></span>BU avec un flux B2 (texte : AGW 30/06/1994, art. 1, 6°)</div>'
    f'<div style="display: flex; align-items: center; gap: 8px"><span style="width: 22px; height: 12px; background: {HACH}; border: 1px dashed #3E5659"></span>Aucun flux renseigné</div>'
    f'<div>Codes : types de déchets de Melina (DASRI = code Melina « B2 ») ; fond orange = classe B2.</div></div></div>')
sec_coupe = section(72, 150, 990, 528, 'Coupe du CHJ · vue environnement', coupe_corps)

filtres = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 108px; display: flex; gap: 2px; font-size: 13px">'
           + ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" style="height: 32px; padding: 0 14px; border: 1px solid {ACC if i == 0 else "#35504F"}; background: {"#12393B" if i == 0 else "transparent"}; color: {TXT}">{t}</button>'
                     for i, t in enumerate([f'Toutes les BU', f'Avec B2 ({len(ET_B2)})', f'Renseignés sans B2 ({NB_ET - len(ET_B2)})', f'Sans flux ({SANS})']))
           + '</div>')

aside = (f'<aside aria-label="BU sélectionnée" style="position: absolute; left: 1074px; top: 108px; width: 276px; height: 570px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
         f'<h2 style="margin: 0; font-size: 17px; font-weight: 600">CHJ/A/N03</h2>'
         f'<p style="margin: 4px 0 12px; font-size: 12px; color: {SEC}">4 affectations · point de dépôt A/N03/063 · 1 proposition en attente</p>'
         + ''.join(f'<div style="display: flex; align-items: center; gap: 8px; padding: 6px 0; border-top: 1px solid {BORD}">{puce(t)}<span style="font-size: 12px">{TYPES[t]}</span></div>' for t, _ in ETAGES[3][2])
         + f'<div style="margin-top: 12px; display: flex; flex-direction: column; gap: 8px">'
         f'<div>{statut("à examiner", "verif")} <span style="font-size: 12px">point qui reçoit du B2 et 3 autres flux</span></div>'
         f'<div>{statut("à vérifier", "verif")} <span style="font-size: 12px">cytotoxiques sur le circuit PMC</span></div>'
         f'<div>{statut("non renseigné", "gris")} <span style="font-size: 12px">usage de la BU (colonne à créer)</span></div></div>'
         f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; flex-direction: column; gap: 8px">'
         f'{btn("Fiche de la BU", "FicheBU.dc.html", True)}{btn(MELINA_ICO + "Ouvrir dans Melina", "#")}</div></aside>')

tete2 = (f'<h1 style="position: absolute; left: 400px; top: 98px; margin: 0; font-size: 0; width: 1px; height: 1px; overflow: hidden">Coupe du CHJ, vue environnement</h1>'
         f'<p style="position: absolute; left: 72px; top: 690px; margin: 0; width: 990px; font-size: 12px; line-height: 17px; color: {SEC}">'
         f'Maquette : seules les BU qui ont un flux sont dessinées ; dans l\'appli, la coupe reprend celle du module Locaux (tous les blocs et étages du CHJ). '
         f'Un clic sur une BU ouvre sa fiche.</p>'
         f'<div style="position: absolute; left: 72px; top: 726px">{btn("Retour au tableau de bord", "Main.dc.html")}</div>')
coupe = page('Coupe du CHJ, vue environnement', chrome(fil(('Groupe', 'Main.dc.html'), ('Pôle PO1', None), ('CHJ', None))) + '\n' + BANDEAU + filtres + sec_coupe + aside + tete2)

# ------------------------------------------------------------------ 3. fiche de l'étage (BU)
CLASSE = {'B2': ('B2', 'b2', 'AGW 30/06/1994, art. 1, 6° (texte)'), 'CYT': ('B2', 'b2', 'AGW 30/06/1994, art. 1, 6° (texte)'),
          'MED': ('hors AGW 1994', 'gris', 'non visé par l\'arrêté de 1994'), 'PIL': ('hors AGW 1994', 'gris', ''), 'DEEE': ('hors AGW 1994', 'gris', '')}
def cl(t):
    c = CLASSE.get(t, ('non classé', 'gris', 'classe proposée à valider par le conseiller'))
    return statut(c[0], c[1])

def tab(entetes, lignes, larg):
    th = ''.join(f'<th scope="col" style="text-align: left; font-weight: 600; color: {SEC}; padding: 6px 8px; border-bottom: 1px solid {BORD}; width: {w}px">{h}</th>' for h, w in zip(entetes, larg))
    tr = ''.join('<tr>' + ''.join(f'<td style="padding: 7px 8px; border-bottom: 1px solid {BORD}; vertical-align: middle">{c}</td>' for c in l) + '</tr>' for l in lignes)
    return f'<table style="width: 100%; border-collapse: collapse; font-size: 13px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

lig = []
for t, p in ETAGES[3][2]:
    circuit = 'CIR-CHJ-PMC-001' if t == 'PMC' else f'CIR-CHJ-PMC-001 {statut("à vérifier", "verif")}'
    lig.append([f'{puce(t)} {TYPES[t]}', cl(t), p, circuit, statut('non renseignée', 'gris')])
fbu_tab = tab(['Type de déchet', 'Classe', 'Point de dépôt', 'Circuit', 'Date d\'effet'], lig, [330, 130, 150, 230, 120])
sec_aff = section(72, 152, 1000, 262, 'Affectations de la BU (Melina-Flow)', fbu_tab)

pt_corps = (f'<div style="display: flex; flex-direction: column; gap: 8px; font-size: 13px">'
            f'<div><b style="font-weight: 600">CHJ/A/N03/063</b> <span style="color: {SEC}">· appariement avec HEL-ISE vérifié au codage</span></div>'
            f'<div>{statut("à examiner", "verif")} reçoit du B2 (cytotoxiques) et 3 autres flux</div>'
            f'<div style="font-size: 12px; line-height: 17px; color: {SEC}">AGW 30/06/1994 : un mélange contenant du B2 suit les règles B2 (art. 3) ; classes séparées à la collecte et au transport (art. 4). '
            f'Application au point de dépôt : interprétation à valider par le conseiller.</div>'
            f'<div>{statut("non renseigné", "gris")} adéquation du local au stockage B2 (type de local à confirmer)</div></div>')
sec_pt = section(72, 426, 492, 252, 'Point de dépôt', pt_corps)

ctrl_corps = (f'<div style="display: flex; flex-direction: column; gap: 8px; font-size: 13px">'
              f'<div>{statut("conforme le 04/12/2026", "ok")} contrôle du circuit PMC (CIR-CHJ-PMC-001)</div>'
              f'<div>{statut("non applicable", "gris")} ce contrôle ne vaut pas pour les cytotoxiques (B2)</div>'
              f'<div>{statut("1 en attente", "verif")} proposition du terrain pour cette BU (groupe : 12 sur 29)</div>'
              f'<div style="margin-top: 6px; font-size: 12px; line-height: 17px; color: {SEC}">Aucun nom de personne affiché ; le détail s\'ouvre dans Melina.</div></div>')
sec_ctrl = section(576, 426, 496, 252, 'Contrôles et propositions', ctrl_corps)

fbu_aside = (f'<aside aria-label="BU" style="position: absolute; left: 1084px; top: 152px; width: 266px; height: 526px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
             f'<h2 style="margin: 0; font-size: 15px; font-weight: 600">BU CHJ/A/N03</h2>'
             f'<dl style="margin: 12px 0 0; display: grid; grid-template-columns: 96px 1fr; row-gap: 8px; font-size: 13px">'
             f'<dt style="color: {SEC}">Site</dt><dd style="margin: 0">CHJ · pôle PO1</dd>'
             f'<dt style="color: {SEC}">Bloc</dt><dd style="margin: 0">A</dd>'
             f'<dt style="color: {SEC}">Étage</dt><dd style="margin: 0">N03</dd>'
             f'<dt style="color: {SEC}">Usage</dt><dd style="margin: 0">{statut("non renseigné", "gris")}</dd>'
             f'<dt style="color: {SEC}">Flux</dt><dd style="margin: 0">4 sur 12 types</dd>'
             f'<dt style="color: {SEC}">Classe B2</dt><dd style="margin: 0">oui (cytotoxiques)</dd></dl>'
             f'<p style="margin: 14px 0 0; font-size: 12px; line-height: 17px; color: {SEC}">« Usage » : colonne à ajouter à la liste des BU et à remplir par le conseiller ; '
             f'elle permettra plus tard de comparer aux flux attendus. Aucun score, aucun classement de BU.</p>'
             f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; flex-direction: column; gap: 8px">'
             f'{btn("Fiche du flux cytotoxiques", "FicheFlux.dc.html")}{btn(MELINA_ICO + "Ouvrir dans Melina", "#", True)}</div></aside>')

tete3 = (f'<h1 style="position: absolute; left: 72px; top: 98px; margin: 0; font-size: 24px; line-height: 30px; font-weight: 600">BU CHJ/A/N03 · environnement</h1>'
         f'<p style="position: absolute; left: 72px; top: 128px; margin: 0; font-size: 13px; color: {SEC}">BU de Melina (bloc A, étage N03 du CHJ). Lecture seule.</p>'
         f'<div style="position: absolute; left: 72px; top: 700px">{btn("Retour à la coupe", "Coupe.dc.html")}</div>')
fiche_bu = page('Fiche de la BU CHJ/A/N03', chrome(fil(('Groupe', 'Main.dc.html'), ('CHJ', 'Coupe.dc.html'), ('A/N03', None))) + '\n' + BANDEAU + tete3 + sec_aff + sec_pt + sec_ctrl + fbu_aside)

# ------------------------------------------------------------------ 4. fiche flux (DASRI)
et_dasri = [(f'CHJ/{b}/{e}', p) for b, e, a in ETAGES for t, p in a if t == 'B2']
assert len(et_dasri) == 2
ff_tab = tab(['BU', 'Point de dépôt', 'Circuit', 'Date d\'effet'],
             [[f'<a href="FicheBU.dc.html" style="color: {TXT}">{e}</a>', p, f'CIR-CHJ-PMC-001 {statut("à vérifier : circuit PMC", "verif")}', statut('non renseignée', 'gris')] for e, p in et_dasri],
             [160, 170, 330, 140])
sec_ff = section(72, 152, 820, 172, f'BU desservies ({len(et_dasri)})', ff_tab)

oblig = (f'<ul style="margin: 0; padding: 0 0 0 18px; font-size: 13px; line-height: 20px">'
         f'<li>Classe B2 : AGW du 30/06/1994, art. 1, 6°.</li>'
         f'<li>Mélange contenant du B2 : règles B2 (art. 3) ; classes séparées à la collecte et au transport (art. 4).</li>'
         f'<li>Collecteur ou transporteur agréé (art. 11).</li>'
         f'<li>Preuves d\'élimination gardées 5 ans (art. 14).</li>'
         f'<li style="color: {GRIS}">Stockage 24 h au plus, local étanche à accès restreint (annexe, point 2) : vise les installations de regroupement ou de traitement ; application à l\'hôpital à confirmer.</li></ul>'
         f'<p style="margin: 10px 0 0; font-size: 12px; color: {SEC}">Rappel du texte, à vérifier hors MIHA : MIHA ne dit jamais « conforme » pour ces obligations.</p>')
sec_obl = section(72, 336, 820, 214, 'Obligations de la classe B2 (rappel)', oblig)

abs_corps = (f'<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px">'
             + ''.join(f'<div style="padding: 10px; background: {HACH}; border: 1px dashed #3E5659"><div style="font-size: 12px; color: {GRIS}">{k}</div><div style="margin-top: 4px; color: {GRIS}">non renseigné</div></div>'
                       for k in ['Collecteur', 'Agrément et échéance', 'Poids enlevés', 'Coûts'])
             + '</div>')
sec_abs = section(72, 562, 820, 116, 'Pas encore dans les listes', abs_corps)

ff_aside = (f'<aside aria-label="Type de déchet" style="position: absolute; left: 904px; top: 152px; width: 446px; height: 526px; background: {PAN}; border: 1px solid {BORD}; box-sizing: border-box; padding: 16px">'
            f'<div style="display: flex; align-items: center; gap: 10px">{puce("B2")}<h2 style="margin: 0; font-size: 15px; font-weight: 600">{TYPES["B2"]}</h2></div>'
            f'<dl style="margin: 14px 0 0; display: grid; grid-template-columns: 130px 1fr; row-gap: 9px; font-size: 13px">'
            f'<dt style="color: {SEC}">Code Melina</dt><dd style="margin: 0">« B2 » <span style="font-size: 12px; color: {SEC}">(code de liste, distinct de la classe)</span></dd>'
            f'<dt style="color: {SEC}">Catégorie</dt><dd style="margin: 0">Flux spécifiques</dd>'
            f'<dt style="color: {SEC}">Classe</dt><dd style="margin: 0">{statut("B2", "b2")} <span style="font-size: 12px; color: {SEC}">texte de l\'AGW</span></dd>'
            f'<dt style="color: {SEC}">Affectations</dt><dd style="margin: 0">2, au CHJ</dd>'
            f'<dt style="color: {SEC}">Circuit</dt><dd style="margin: 0">aucun circuit B2 ; rattaché au circuit PMC</dd>'
            f'<dt style="color: {SEC}">Contrôle</dt><dd style="margin: 0">{statut("non applicable", "gris")} <span style="font-size: 12px; color: {SEC}">le seul contrôle porte sur le PMC</span></dd></dl>'
            f'<div style="margin-top: 16px; padding: 10px 12px; border: 1px solid {ORA}; color: #F1D3B0; font-size: 12px; line-height: 17px">'
            f'À vérifier dans Melina : ces affectations sont rattachées au circuit « PMC – CHJ regroupement A/N02/004 ». '
            f'Données d\'exemple ou à corriger.</div>'
            f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; flex-direction: column; gap: 8px">'
            f'{btn(MELINA_ICO + "Ouvrir le flux dans Melina", "#", True)}{btn("Retour au tableau de bord", "Main.dc.html")}</div></aside>')

tete4 = (f'<h1 style="position: absolute; left: 72px; top: 98px; margin: 0; font-size: 24px; line-height: 30px; font-weight: 600">Flux · déchets d\'activités de soins à risque infectieux</h1>'
         f'<p style="position: absolute; left: 72px; top: 128px; margin: 0; font-size: 13px; color: {SEC}">Libellé Melina « DASRI » ; correspondance retenue : classe B2 (AGW 30/06/1994, art. 1, 6°). Lecture seule.</p>')
fiche_flux = page('Fiche du flux DASRI', chrome(fil(('Groupe', 'Main.dc.html'), ('Flux DASRI', None))) + '\n' + BANDEAU + tete4 + sec_ff + sec_obl + sec_abs + ff_aside)

# ------------------------------------------------------------------ écriture
fichiers = {'Main.dc.html': main, 'Coupe.dc.html': coupe, 'FicheBU.dc.html': fiche_bu, 'FicheFlux.dc.html': fiche_flux}
titres = {'Main.dc.html': 'Tableau de bord du groupe', 'Coupe.dc.html': 'Coupe du CHJ, vue environnement',
          'FicheBU.dc.html': 'Fiche de la BU CHJ/A/N03', 'FicheFlux.dc.html': 'Fiche du flux DASRI (B2)'}
os.makedirs(P, exist_ok=True)
for n, t in fichiers.items():
    assert t.count('<sc-') == t.count('</sc-')
    open(os.path.join(P, n), 'w', encoding='utf-8').write(t)
    print(n, len(t))
boards, order = {}, []
for i, n in enumerate(fichiers):
    boards[n] = {'x': (i % 2) * 1446, 'y': (i // 2) * 1008, 'w': 1366, 'h': 768, 'title': titres[n], 'is_interactive': True}
    order.append(n)
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},
          'title': 'MIHA · Module Environnement · maquette', 'launch': {'view': 'canvas'}, 'pages': [],
          'boards': boards, 'order': order,
          'notes': {'titre': {'x': 0, 'y': -300, 'text': 'Environnement · regard sur Melina (table ronde TRAME du 11/12)', 'kind': 'title1', 'maxW': 2812},
                    'regles': {'x': 2892, 'y': 0, 'w': 420, 'size': 's', 'fill': 'teal',
                               'text': 'Décisions de la table ronde (rounds/ENV/TRAME_DECISION.md) :\n- lecture seule, rien n\'est écrit dans Melina ;\n- bandeau tant que les données ne sont pas confirmées réelles ;\n- aucun pourcentage de groupe, « 1 site sur 24 » ;\n- B2 seulement quand le texte le dit (DASRI, cytotoxiques) ; autres classes « non classé » ;\n- hachuré = aucun flux renseigné ; contour orange = à vérifier ou à examiner ;\n- aucun nom de personne, aucun score.'}},
          'designSystems': []}
open(os.path.join(P, 'canvas.json'), 'w', encoding='utf-8').write(json.dumps(canvas, ensure_ascii=False, indent=1))
print('canvas ok')
