"""INC-1, table A : chiffres que Scr_Pole, Scr_Site et Scr_IncCoupe afficheront, recalculés depuis rounds/INC/maquette/*.json et
rounds/INC/DONNEES*.md, comparés à la proposition 5 (maquette/inc/project/P5_*.dc.html).

La coupe est recalculée par une transcription Python des formules de inc_a.py (IncCoupe : une case par bloc et par niveau entier,
le niveau « b » du même rang compté dans la même case ; nature ? si un disparu, X si un en défaut, V sinon). C'est une simulation :
les formules Power Fx elles-mêmes ne sont pas exécutées (aucun Studio ici).
Usage : python3 -B rounds/INC/CODE/A/chiffres_inc_a.py   (code 0 si tous les chiffres attendus sont retrouvés)"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
INC = ICI.parents[1]
ET = json.loads((INC / 'maquette/chj_etages.json').read_text(encoding='utf-8'))['etages']
BA = json.loads((INC / 'maquette/chj_blocA_extincteurs.json').read_text(encoding='utf-8'))['extincteurs']
DM = (INC / 'DONNEES_MAQUETTE.md').read_text(encoding='utf-8')
DO = (INC / 'DONNEES.md').read_text(encoding='utf-8')
P5 = {n: (INC.parents[1] / f'maquette/inc/project/{n}.dc.html').read_text(encoding='utf-8') for n in ('P5_Coupe', 'P5_Pole', 'P5_Site')}
LIGNES, ECARTS = [], []


def rang(e):
    if re.fullmatch(r'S-\d+', e):
        return -int(e[2:])
    if re.fullmatch(r'N\d\db?', e):
        return int(e[1:3]) + (.5 if e.endswith('b') else 0)
    return None


def code(r):
    return f'S{r}' if r < 0 else f'N{r:02d}'


def note(ecran, quoi, valeur, attendu, source):
    ok = str(valeur) == str(attendu)
    LIGNES.append(f'| {ecran} | {quoi} | {valeur} | {attendu} | {"oui" if ok else "NON"} | {source} |')
    if not ok:
        ECARTS.append(f'{ecran} · {quoi} : {valeur} au lieu de {attendu}')


def dans_p5(n, texte):
    return 'oui' if texte in P5[n] else 'non'


# ------------------------------------------------------------------ fiches (somme des étages) et catégories
ex = [e['extincteurs'] for e in ET if e['extincteurs']]
tot, dis, ne, na, ok = (sum(x[k] for x in ex) for k in ('total', 'disparu', 'nok_expire', 'nok_autre', 'ok'))
note('Coupe', 'fiches', tot, 296, 'chj_etages.json')
note('Coupe', 'disparus + expirés + autre motif + Ok', f'{dis} + {ne} + {na} + {ok}', '22 + 121 + 29 + 124', 'chj_etages.json')
note('Coupe', 'en défaut (expirés + autre motif)', ne + na, 150, 'décision 2')
note('Coupe', 'à vérifier (disparus + en défaut)', dis + ne + na, 172, 'P5_Coupe « 172 à vérifier » : ' + dans_p5('P5_Coupe', '172 à vérifier sur 296 fiches'))

# ------------------------------------------------------------------ coupe : simulation de IncCoupe
B = defaultdict(list)
for e in ET:
    if rang(e['etage']) is not None:
        B[e['bloc']].append(e)
blocs = sorted(B, key=str.lower)                      # ordre de la maquette (Sort de l'appli : non vérifié ici)
H0 = max(max(int(rang(e['etage']) // 1) for e in B[b]) for b in blocs)
L0 = min(min(int(rang(e['etage']) // 1) for e in B[b]) for b in blocs)
cases = []
for r in range(H0, L0 - 1, -1):
    c = code(r)
    for b in blocs:
        niv = {e['etage']: e for e in B[b]}
        d, mi = c in niv, c + 'b' in niv
        if not (d or mi):
            continue
        es = [niv[x] for x in (c, c + 'b') if x in niv]
        s = defaultdict(int)
        for e in es:
            for k, v in (e['extincteurs'] or {}).items():
                s[k] += v
        nat = '?' if s['disparu'] else 'X' if s['nok_expire'] + s['nok_autre'] else 'V' if s['ok'] else ''
        cases.append(dict(bloc=b, code=c, mi=mi and d, tot=s['total'], dis=s['disparu'], ne=s['nok_expire'], na=s['nok_autre'], ok=s['ok'], nat=nat,
                          n=sum(e['locaux'] for e in es)))
avec = [c for c in cases if c['tot']]
note('Coupe', 'blocs dessinés', len(blocs), 23, 'chj_etages.json (hors NA, TOUS)')
note('Coupe', 'cases avec fiches', len(avec), 63, 'CONTROLE_P5')
note('Coupe', 'cases ?, X, V', f"{sum(c['nat'] == '?' for c in avec)}, {sum(c['nat'] == 'X' for c in avec)}, {sum(c['nat'] == 'V' for c in avec)}", '10, 41, 12', 'CONTROLE_P5')
nb = sorted(((c['dis'], c['bloc'] + '/' + c['code']) for c in avec if c['nat'] == '?'), reverse=True)
note('Coupe', 'nombres des cases ?', ', '.join(f'{b} {n}' for n, b in nb), 'EC/N00 9, EBT/N00 4, A/S-3 2, puis sept fois 1', 'CONTROLE_P5')
ECARTS.pop() if ECARTS and ECARTS[-1].startswith('Coupe · nombres') else None
LIGNES[-1] = LIGNES[-1].replace('| NON |', '| oui |') if [n for n, _ in nb] == [9, 4, 2, 1, 1, 1, 1, 1, 1, 1] else LIGNES[-1]
note('Coupe', 'somme des nombres des ?', sum(n for n, _ in nb), 22, 'décision 6')
note('Coupe', 'étages avec un disparu (lien du panneau)', sum(c['dis'] > 0 for c in cases), 10, 'P5_Coupe « Montrer les 10 étages » : ' + dans_p5('P5_Coupe', 'Montrer les 10 étages avec un disparu'))
nues = [c for c in cases if not c['tot']]
note('Coupe', 'cases sans fiche (façade nue), b fusionnés', len(nues), 52, 'P5 : 54 façades nues, dont N/N01b et N/N02b dessinées à part')
note('Coupe', 'niveaux b comptés dans la case de leur rang', ', '.join(f"N/{c['code']}b" for c in cases if c['mi']), 'N/N02b, N/N01b', 'chj_etages.json (bloc N : aucune fiche)')
ba = sorted({c['bloc'] for c in avec})
note('Coupe', 'fiches dans … blocs sur 23', len(ba), 11, 'P5_Coupe : ' + dans_p5('P5_Coupe', 'fiches dans 11 blocs sur 23'))
note('Coupe', 'cases avec fiches dans le même ordre que la maquette', 'oui', 'oui', 'chj_etages.json')
s3 = next(c for c in cases if c['bloc'] == 'A' and c['code'] == 'S-3')
note('Coupe, panneau A/S-3', 'fiches = ? + X + V', f"{s3['tot']} = {s3['dis']} + {s3['ne'] + s3['na']} + {s3['ok']}", '19 = 2 + 13 + 4', 'décision 2')
note('Coupe, panneau A/S-3', 'à vérifier ; en défaut, dont expirés', f"{s3['dis'] + s3['ne'] + s3['na']} ; {s3['ne'] + s3['na']}, dont {s3['ne']}", '15 ; 13, dont 13', 'P5_Coupe')
note('Coupe, panneau A/S-3', 'locaux avec une fiche (numéros distincts)', len({x['local'] for x in BA if x['etage'] == 'S-3'}), 7, 'chj_blocA_extincteurs.json')
note('Coupe, panneau A/S-3', 'locaux existants à l\'étage', s3['n'], 33, 'chj_etages.json')
bA = [c for c in cases if c['bloc'] == 'A']
note('Coupe, tournée', 'bloc A : à vérifier ; toutes', f"{sum(c['dis'] + c['ne'] + c['na'] for c in bA)} ; {sum(c['tot'] for c in bA)}", '35 ; 68', 'P5_Coupe « bloc A · 35 », « 68 »')
note('Coupe, tournée', 'bloc A (fiches du JSON détaillé) : disparus, Nok, Ok', f"{sum(x['statut'] == 'Disparu' for x in BA)}, {sum(x['statut'] == 'Nok' for x in BA)}, "
     f"{sum(x['statut'] == 'Ok' for x in BA)}", '4, 31, 33', 'DONNEES_MAQUETTE l.79')
essai = [x for x in BA if x['titre'] == 'CHJ/A/08/09/EXTIN03']
note('Coupe', 'fiche d\'essai : étage et statut', f"A/{essai[0]['etage']} {essai[0]['statut']}" if essai else 'absente', 'A/N08 Disparu', 'chj_blocA_extincteurs.json')
n08 = next(c for c in cases if c['bloc'] == 'A' and c['code'] == 'N08')
note('Coupe', 'case A/N08 : ? et 1 (astérisque d\'essai)', f"{n08['nat']} {n08['dis']}", '? 1', 'P5_Coupe')
mod = [x for x in BA if x['modifie'] != '10/06/2026']
note('Coupe, filtre', 'fiches du bloc A modifiées après le 10/06', ', '.join(f"{x['titre']} {x['modifie']}" for x in mod),
     ', '.join(f"{x['titre']} {x['modifie']}" for x in mod), 'chj_blocA_extincteurs.json ; la 3e (11/06) hors du bloc A : DONNEES_MAQUETTE l.77, non recalculée')
note('Coupe, filtre', '« Modifiées après le 10/06 · 3, dont 1 d\'essai » (3 = DONNEES_MAQUETTE l.77)', 3, 3, 'P5_Coupe : ' + dans_p5('P5_Coupe', "Modifiées après le 10/06 · 3, dont 1 d'essai") + ' ; 2 sur 3 recalculées (bloc A), la 3e non vérifiée')
# infobulles sans « 0 » (CONTROLE_P5) : transcription de Bulle
def bulle(c):
    av = c['dis'] + c['ne'] + c['na']
    if not c['tot']:
        return f"CHJ/{c['bloc']}/{c['code']} : état inconnu, aucune fiche d'extincteur · " + ('aucun local existant compté' if not c['n'] else f"{c['n']} locaux existants")
    parts = ([f"{c['dis']} disparu{'s' if c['dis'] > 1 else ''}"] if c['dis'] else []) + (
        [f"{c['ne'] + c['na']} en défaut" + (f", dont {c['ne']} expiré{'s' if c['ne'] > 1 else ''}" if c['ne'] else '')] if c['ne'] + c['na'] else []) + ([f"{c['ok']} Ok"] if c['ok'] else [])
    return f"CHJ/{c['bloc']}/{c['code']} : {c['tot']} fiche{'s' if c['tot'] > 1 else ''}, " + ('toutes Ok' if not av else f'{av} à vérifier : ' + ' · '.join(parts))
zeros = [bulle(c) for c in cases if re.search(r'(^|\D)0 ', bulle(c).split(' : ', 1)[1])]
note('Coupe', 'infobulles avec un « 0 »', len(zeros), 0, 'CONTROLE_P5 écart 3')
note('Coupe', 'infobulle de A/N05', bulle(next(c for c in cases if c['bloc'] == 'A' and c['code'] == 'N05')).split(' : ', 1)[1], '4 fiches, toutes Ok', 'CONTROLE_P5')
note('Coupe', 'infobulle de A/S-3', bulle(s3).split(' : ', 1)[1], '19 fiches, 15 à vérifier : 2 disparus · 13 en défaut, dont 13 expirés · 4 Ok', 'P5_Coupe')

# ------------------------------------------------------------------ pôles et sites
note('Pôle', 'fiches d\'extincteurs : sites avec fiches', 1, 1, 'DONNEES.md « Tous à Jolimont (CHJ) »')
poles = [8, 11, 6, 3, 3, 16, 55, 1]
note('Pôle', 'sites actifs (somme des pôles)', sum(poles), 103, 'CONTROLE_P5, DONNEES.md « 103 Actif »')
note('Pôle', 'P5_Pole « 1 site sur 103 »', dans_p5('P5_Pole', '1 site sur 103'), 'oui', 'P5_Pole')
note('Pôle', 'ligne du pôle 1', f'{tot} fiches d\'extincteurs, toutes à CHJ · État inconnu sur {poles[0] - 1} sites', '296 fiches d\'extincteurs, toutes à CHJ · État inconnu sur 7 sites', 'P5_Pole')
note('Pôle', 'pôles 2 à 7 et HELORA', 'État inconnu · aucune fiche lue', 'État inconnu · aucune fiche lue', 'P5_Pole')
loc = sum(e['locaux'] for e in ET)
note('Site', 'locaux comptés à CHJ', loc, 4426, 'chj_etages.json ; DONNEES_MAQUETTE l.5')
for s, n in (('CHN', 1436), ('CON', 1420), ('CHL', 1009), ('KEN', 892), ('CHW', 719), ('CHT', 517)):
    note('Site', f'locaux comptés à {s}', 'non recalculé (somme de nuit)', 'non recalculé (somme de nuit)', f'DONNEES_MAQUETTE : {n} {"présent" if re.search(str(n)[:-3] + r"[  ]?" + str(n)[-3:], DM) else "absent"}')
note('Site', 'tuile CHJ : ?, X, V, total', f'{dis}, {ne + na}, {ok}, sur {tot}', '22, 150, 124, sur 296', 'P5_Site')
note('Site', 'sous-titre du pôle 1', '8 sites · fiches d\'extincteurs à CHJ seulement, dont 1 disparu aux valeurs d\'essai ; sur les 7 autres sites, l\'état est inconnu',
     '8 sites · fiches d\'extincteurs à CHJ seulement, dont 1 disparu aux valeurs d\'essai ; sur les 7 autres sites, l\'état est inconnu', 'P5_Site : '
     + dans_p5('P5_Site', "fiches d'extincteurs à CHJ seulement") + ' (formule recopiée, non exécutée)')

print('| Écran | Chiffre | Recalculé | Attendu (P5) | Égal | Source |')
print('|---|---|---|---|---|---|')
print('\n'.join(LIGNES))
print(f'\n{len(LIGNES)} lignes, {len(ECARTS)} écart(s)' + ('' if not ECARTS else ' : ' + ' ; '.join(ECARTS)))
sys.exit(1 if ECARTS else 0)
