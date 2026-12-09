"""T19, équipe A, tour 2 : règle unique v2 du remplissage, comparée à A tour 1 et à B provisoire, sur le relevé du 09/12/2026.
Usage : python3 rounds/T19/A/calcul_v2.py  (écrit calcul_v2.json à côté)."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ICI, '..', 'data', 'locaux_agregats.json'), encoding='utf-8'))
R = D['remplissage_locaux_existants_par_site']
SITES = ['CHJ', 'CHN', 'CHM', 'CHL', 'KEN', 'CHW', 'CHT']
INFL = {'CHJ': 2}   # 2 locaux, 17 familles sur 17 (T12/SHAREPOINT.md) : identique pour « au moins une » et « 17 sur 17 »
RUB_V2 = [('Identité', ['Nom local', 'Service', 'Nom du Département']),
          ('Usage', ['Type de local', 'Type de sol']),
          ('Dimensions', ['Surface', 'Périmètre', 'Hauteur sous plafond', 'Nombre de personnes', 'NbLit', 'NbFaut']),
          ('Technique', ['Climatisé?']),
          ('Sécurité', ['Degré de protection électrique', 'Amiante', 'Produit dangereux?', 'RX?', 'Contrôlé?', 'Surveillé?']),
          ('Influences externes', [])]
V2 = [c for _, cs in RUB_V2 for c in cs]; assert len(V2) == 18          # + influences = 19 champs fixes
V1 = [c for c in V2 if c not in ('NbLit', 'NbFaut')]; assert len(V1) == 16
B20 = V2 + ['Degré de protection incendie']; assert len(B20) == 19      # + influences = 20 (B)
c = lambda s, f: R[s]['champs_renseignes'][f] if s else sum(R[x]['champs_renseignes'][f] for x in SITES)
N = lambda s: R[s]['locaux_existants'] if s else sum(R[x]['locaux_existants'] for x in SITES)
infl = lambda s: INFL.get(s, 0) if s else sum(INFL.values())
def cond(s, haut):
    """groupes renseignés sur les locaux cochés : borne basse sûre ou borne haute (le relevé ne croise pas)"""
    if not s:
        return sum(cond(x, haut) for x in SITES)
    ext, pul, ge, gp = c(s, 'Extraction (oui)'), c(s, 'Pulsion (oui)'), c(s, 'Nom_GE'), c(s, 'Nom_GP')
    if haut:
        return min(ge, ext) + min(gp, pul)
    return max(0, ge - (N(s) - ext)) + max(0, gp - (N(s) - pul))
def regle(s, champs, conditionnels, haut=False):
    app = N(s) * (len(champs) + 1) + (c(s, 'Extraction (oui)') + c(s, 'Pulsion (oui)') if conditionnels else 0)
    ren = sum(c(s, f) for f in champs) + infl(s) + (cond(s, haut) if conditionnels else 0)
    return ren, app
pc = lambda r, a: ('0 %' if r == 0 else f'{r / a * 100:.1f} %'.replace('.', ','))
out = {}
print(f"{'':6}{'v2 retenue':>26}{'A tour 1':>12}{'B provisoire':>14}")
for s in [''] + SITES:
    v2b, v2a = regle(s, V2, True), regle(s, V2, True, True)
    a1, b = regle(s, V1, True), regle(s, B20, False)
    out[s or 'groupe'] = {'v2': {'ren': v2b[0], 'ren_haut': v2a[0], 'app': v2b[1]}, 'a_tour1': {'ren': a1[0], 'app': a1[1]}, 'b_provisoire': {'ren': b[0], 'app': b[1]}}
    print(f"{s or 'groupe':6}{v2b[0]:>7}/{v2b[1]:<7}{pc(*v2b):>7}{('-' + pc(v2a[0], v2a[1])) if pc(*v2b) != pc(*v2a) else '':>6}{pc(*a1):>12}{pc(*b):>14}")
rub = {}
for nom, cs in RUB_V2:
    if nom == 'Technique':
        r, a, rh = c('', 'Climatisé?') + cond('', False), N('') + c('', 'Extraction (oui)') + c('', 'Pulsion (oui)'), c('', 'Climatisé?') + cond('', True)
    elif nom == 'Influences externes':
        r, a, rh = infl(''), N(''), infl('')
    else:
        r = rh = sum(c('', f) for f in cs); a = N('') * len(cs)
    rub[nom] = {'ren': r, 'ren_haut': rh, 'app': a}
    print('rubrique', nom, r, a, pc(r, a), '(haut', pc(rh, a) + ')')
out['rubriques_groupe'] = rub
json.dump(out, open(os.path.join(ICI, 'calcul_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
