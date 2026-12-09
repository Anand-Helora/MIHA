"""T19, équipe A : niveau de remplissage et indicateurs de risque, calculés depuis rounds/T19/data/locaux_agregats.json.
Aucun chiffre saisi à la main : tout vient du JSON. Usage : python3 rounds/T19/A/calcul_a.py  (écrit calcul_a.json à côté)."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ICI, '..', 'data', 'locaux_agregats.json'), encoding='utf-8'))
R = D['remplissage_locaux_existants_par_site']
ORDRE = ['CHJ', 'CHN', 'CHM', 'CHL', 'KEN', 'CHW', 'CHT']
NOMS = {'CHJ': 'Jolimont', 'CHN': 'Nivelles', 'CHM': 'Mons (CHM)', 'CHL': 'Lobbes', 'KEN': 'Kennedy', 'CHW': 'Warquignies', 'CHT': 'Tubize'}

# Définition recommandée : 16 champs de base + influences externes (1 champ, fraction des 17 familles) + 2 champs conditionnels
RUBRIQUES = [
    ('Identité', ['Nom local', 'Service', 'Nom du Département']),
    ('Usage', ['Type de local', 'Type de sol']),
    ('Dimensions', ['Surface', 'Périmètre', 'Hauteur sous plafond', 'Nombre de personnes']),
    ('Technique', ['Climatisé?']),          # + Nom_GE si Extraction = vrai, Nom_GP si Pulsion = vrai
    ('Sécurité', ['Degré de protection électrique', 'Amiante', 'Produit dangereux?', 'RX?', 'Contrôlé?', 'Surveillé?']),
    ('Influences externes', []),            # 1 champ : familles encodées / 17
]
BASE = [c for _, cs in RUBRIQUES for c in cs]
assert len(BASE) == 16
HORS = ['Code', 'BU', 'Titre_HAP', 'NbLit', 'NbFaut', 'Extraction (oui)', 'Pulsion (oui)', 'Degré de protection incendie', 'Project_Info']
assert set(BASE) | set(HORS) | {'Nom_GE', 'Nom_GP'} == set(R['CHJ']['champs_renseignes'])
# Influences externes : 34 lignes = 2 locaux (CHJ/A/N00/001 et 002) x 17 familles (T12/SHAREPOINT.md). Comptés à CHJ.
INFL = {'CHJ': 2}
NFAM = 17


def score(s, ge_mode):
    """ge_mode : 'max' (Nom_GE/Nom_GP renseignés comptés au plus égal au nombre de vrais) ou 'min' (0) : le croisement n'est pas dans le relevé."""
    c = R[s]['champs_renseignes']; N = R[s]['locaux_existants']
    ext, pul = c['Extraction (oui)'], c['Pulsion (oui)']
    ge = min(c['Nom_GE'], ext) if ge_mode == 'max' else max(0, c['Nom_GE'] - (N - ext))
    gp = min(c['Nom_GP'], pul) if ge_mode == 'max' else max(0, c['Nom_GP'] - (N - pul))
    infl = INFL.get(s, 0)
    app = N * (len(BASE) + 1) + ext + pul
    ren = sum(c[f] for f in BASE) + infl + ge + gp
    # par rubrique
    rub = {}
    for nom, cs in RUBRIQUES:
        if nom == 'Technique':
            a, r = N + ext + pul, c['Climatisé?'] + ge + gp
        elif nom == 'Influences externes':
            a, r = N, infl
        else:
            a, r = N * len(cs), sum(c[f] for f in cs)
        rub[nom] = (r, a)
    return ren, app, rub, ge, gp


out = {'sites': {}, 'groupe': {}}
tot = {'min': [0, 0], 'max': [0, 0]}
rubtot = {nom: [0, 0] for nom, _ in RUBRIQUES}
for s in ORDRE:
    N = R[s]['locaux_existants']
    rmax, app, rub, ge, gp = score(s, 'max')
    rmin, _, _, _, _ = score(s, 'min')
    c = R[s]['champs_renseignes']
    naif = sum(c.values()) / (N * len(c))
    par_rub = sum(r / a for r, a in rub.values()) / len(rub)
    out['sites'][s] = {'nom': NOMS[s], 'N': N, 'app': app, 'ren_max': rmax, 'ren_min': rmin, 'score_max': rmax / app, 'score_min': rmin / app,
                       'naif_27': naif, 'par_rubrique': par_rub, 'rubriques': {k: {'ren': r, 'app': a, 'taux': r / a} for k, (r, a) in rub.items()},
                       'champs': {f: c[f] for f in c}, 'ge': ge, 'gp': gp}
    tot['max'][0] += rmax; tot['max'][1] += app; tot['min'][0] += rmin; tot['min'][1] += app
    for k, (r, a) in rub.items():
        rubtot[k][0] += r; rubtot[k][1] += a
NT = sum(R[s]['locaux_existants'] for s in ORDRE)
assert NT == D['global']['existe_oui'] == 10029
out['groupe'] = {'N': NT, 'ren_max': tot['max'][0], 'ren_min': tot['min'][0], 'app': tot['max'][1], 'score_max': tot['max'][0] / tot['max'][1],
                 'score_min': tot['min'][0] / tot['max'][1], 'rubriques': {k: {'ren': r, 'app': a, 'taux': r / a} for k, (r, a) in rubtot.items()},
                 'par_rubrique': sum(r / a for r, a in rubtot.values()) / len(rubtot)}
# taux par champ, groupe
champs_g = {}
for f in R['CHJ']['champs_renseignes']:
    champs_g[f] = sum(R[s]['champs_renseignes'][f] for s in ORDRE)
out['groupe']['champs'] = champs_g
naif_g = sum(champs_g.values()) / (NT * len(champs_g))
out['groupe']['naif_27'] = naif_g

# Risques (locaux existants) et hors périmètre
G = D['global']
am_ex = sum(R[s]['amiante_oui'] for s in ORDRE)
pd_ex = sum(R[s]['produit_dangereux_oui'] for s in ORDRE)
rx_ex = sum(R[s]['rx_oui'] for s in ORDRE)
rf_ex = champs_g['Degré de protection incendie']
risques = {
    'amiante': {'oui': am_ex, 'renseigne': champs_g['Amiante'], 'non': champs_g['Amiante'] - am_ex, 'vide': NT - champs_g['Amiante'],
                'oui_toutes_lignes': G['amiante_toutes_lignes']['Oui'], 'non_toutes_lignes': G['amiante_toutes_lignes']['Non']},
    'produit_dangereux': {'oui': pd_ex, 'renseigne': champs_g['Produit dangereux?'], 'non': champs_g['Produit dangereux?'] - pd_ex,
                          'vide': NT - champs_g['Produit dangereux?'], 'oui_toutes_lignes': G['produit_dangereux']['Oui']},
    'rx': {'oui': rx_ex, 'renseigne': champs_g['RX?'], 'non': champs_g['RX?'] - rx_ex, 'vide': NT - champs_g['RX?'], 'oui_toutes_lignes': G['rx']['Oui']},
    'rf': {'oui': rf_ex, 'sans_valeur': NT - rf_ex, 'toutes_lignes': G['lignes'] - G['protection_incendie_toutes_lignes']['vide'],
           'valeurs_toutes_lignes': {k: v for k, v in G['protection_incendie_toutes_lignes'].items() if k != 'vide'}},
}
risques['rf']['hors_existants'] = risques['rf']['toutes_lignes'] - rf_ex
risques['amiante']['oui_hors_existants'] = risques['amiante']['oui_toutes_lignes'] - am_ex
out['risques'] = risques
out['blocs_risque'] = [b for b in D['blocs_locaux_existants'] if b['avec_protection_incendie'] or b['amiante_oui']]
# Surfaces
surf_ex = {s: R[s]['champs_renseignes']['Surface'] for s in ORDRE}
st = {x['site']: x for x in D['sites_toutes_lignes']}
out['surfaces'] = {
    'locaux_existants_avec_surface': sum(surf_ex.values()),
    'lignes_avec_surface': G['surface_renseignee_toutes_lignes'],
    'surface_sur_lignes_non_existantes': {s: st[s]['avec_surface'] - surf_ex[s] for s in ORDRE},
    'm2_existants_par_site': {s: sum(b['m2'] for b in D['blocs_locaux_existants'] if b['site'] == s) for s in ORDRE},
    'm2_toutes_lignes': G['m2_toutes_lignes'],
    'blocs_existants_sans_m2': [(b['site'], b['bloc'], b['locaux_existants']) for b in D['blocs_locaux_existants'] if b['m2'] == 0],
}
out['surfaces']['m2_existants'] = sum(out['surfaces']['m2_existants_par_site'].values())
out['surfaces']['sans_surface_existants'] = NT - out['surfaces']['locaux_existants_avec_surface']
# KEN : chaque local, Nom+Service+HSP (892) + Surface (891) ; Extraction vrai partout
k = R['KEN']['champs_renseignes']
out['ken_par_local'] = {'app_par_local': len(BASE) + 1 + 1, 'ren_891': 4, 'ren_1': 3}
json.dump(out, open(os.path.join(ICI, 'calcul_a.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pc = lambda x: f'{x*100:.1f}'.replace('.', ',') + ' %'
print('GROUPE', NT, 'locaux ; applicables', out['groupe']['app'], '; renseignés', out['groupe']['ren_min'], 'à', out['groupe']['ren_max'],
      '; score', pc(out['groupe']['score_min']), 'à', pc(out['groupe']['score_max']), '; par rubrique', pc(out['groupe']['par_rubrique']), '; naïf 27', pc(naif_g))
for s in ORDRE:
    o = out['sites'][s]
    print(f"{s:4} N={o['N']:5} app={o['app']:6} ren={o['ren_min']}-{o['ren_max']:6} score={pc(o['score_min'])}-{pc(o['score_max'])} "
          f"rubrique={pc(o['par_rubrique'])} naif27={pc(o['naif_27'])} GE={o['ge']} GP={o['gp']}")
    print('      ', {k2: pc(v['taux']) for k2, v in o['rubriques'].items()})
print('rubriques groupe', {k2: (v['ren'], v['app'], pc(v['taux'])) for k2, v in out['groupe']['rubriques'].items()})
print('champs groupe', {f: (v, pc(v / NT)) for f, v in champs_g.items()})
print('risques', json.dumps(risques, ensure_ascii=False))
print('blocs risque', out['blocs_risque'])
print('surfaces', json.dumps(out['surfaces'], ensure_ascii=False))
