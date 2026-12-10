"""MIHA, T23, équipe B : contrôle de l'écran Scr_LocauxTB et des retouches de B, sur v10 + couche A (t23_a.py) + t23_b.py.

1. Assemblage en mémoire : App.Formulas (v10 -> A.formules -> B.formules), écrans de v10 (A.ecran puis B.ecran), écran nouveau de B ;
   bloc |- comme tools/miha_t15.bloc. Écrit dans rounds/T23/B/sortie/ (App.Formulas.en.pfx, screens/*.yaml) pour verif_studio.
2. tools/verif_studio.py sur l'écran de B et Scr_Pole retouché (doit dire OK), puis sur toute l'appli (écarts hérités de v10 dits).
3. Règles de B : « = » partout et jamais « == » ; toutes les formules de B se lisent (analyseur pfx de T20 B) ; noms de contrôles uniques
   dans l'appli ; préfixe ltb_ seulement dans Scr_LocauxTB ; contrôles ajoutés à Scr_Pole en pol_ ; variables de contexte lues sur
   l'écran posées dans OnVisible (règle 6) ; aucun ForAll(Sequence(CountRows(…))) (règle 7) ; aucune source SharePoint lue par B ;
   aucun SetFocus ; Char seulement 1..255.
4. Contrat : chaque nom Loc*, colLoc*, gLoc* employé par B est publié par A (t23_a.CONTRAT_B, GLOBAUX, COLLECTIONS) ; les noms de B
   (Ltb*, locLtb*, tdblocaux) sont libres dans v10.
5. Aucun total de la consigne écrit en dur dans les formules de B.
6. Simulation (runtime de rendu_t23b.py, vraies sommes par bloc) : bloc -> Scr_Coupe (gNav : site, bloc, premier étage) ; étage ->
   Scr_Etage ; tuile de Scr_Pole -> Scr_LocauxTB (groupe) ; rail « Tableau de bord » -> Scr_LocauxTB depuis Scr_Pole ; risques de
   CON « à confirmer » ; Kennedy : 8 blocs sans local cités.
Usage : python3 -B rounds/T23/B/controle_t23b.py   (doit finir par « Résultat : OK »)."""
import contextlib
import importlib.util
import io
import os
import re
import subprocess
import sys

import yaml

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
NORAH = '/home/claude/norah'
OUT = os.path.join(ICI, 'sortie')
ERR = []


def doit(c, m):
    if not c:
        ERR.append(m)
        print('  ÉCHEC :', m)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()):
        s.loader.exec_module(m)
    return m


def bloc(t):
    out = []
    for ligne in t.split('\n'):
        m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', ligne)
        if m and (': ' in m.group(3) or ' #' in m.group(3)):
            out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
        else:
            out.append(ligne)
    return '\n'.join(out)


def props(enfants, chemin=()):
    for c in enfants or []:
        for n, v in c.items():
            yield n, v
            yield from props(v.get('Children'), chemin + (n,))


def main():
    A = _charge('t23_a_ctl', f'{NORAH}/rounds/T23/A/t23_a.py')
    B = _charge('t23_b_ctl', os.path.join(ICI, 't23_b.py'))
    R = _charge('rendu_ctl', os.path.join(ICI, 'rendu_t23b.py'))
    pfx = R.pfx
    v10 = f'{NORAH}/v10'
    en0 = open(f'{v10}/App.Formulas.en.pfx', encoding='utf-8').read()
    en = B.formules(A.formules(en0))
    ecr = {}
    for f in sorted(os.listdir(f'{v10}/screens')):
        nom = f[:-5]
        y = open(f'{v10}/screens/{f}', encoding='utf-8').read()
        ecr[nom] = bloc(B.ecran(nom, A.ecran(nom, y)))
    for nom, y in B.nouveaux():
        ecr[nom] = bloc(y)
    os.makedirs(f'{OUT}/screens', exist_ok=True)
    for f in os.listdir(f'{OUT}/screens'):
        os.remove(f'{OUT}/screens/{f}')
    open(f'{OUT}/App.Formulas.en.pfx', 'w', encoding='utf-8').write(en)
    for nom, y in ecr.items():
        yaml.safe_load(y)
        open(f'{OUT}/screens/{nom}.yaml', 'w', encoding='utf-8').write(y)
    for f in ('Scr_LocauxTB.yaml', 'Scr_Pole.yaml'):           # copies à la racine de sortie/ (lecture directe)
        open(f'{OUT}/{f}', 'w', encoding='utf-8').write(ecr[f[:-5]])
    print('1. assemblage : écrans', len(ecr), '; App.Formulas', len(en), 'caractères')

    # 2. verif_studio
    v = subprocess.run([sys.executable, f'{NORAH}/tools/verif_studio.py', f'{OUT}/screens/Scr_LocauxTB.yaml', f'{OUT}/screens/Scr_Pole.yaml',
                        f'{OUT}/App.Formulas.en.pfx'], capture_output=True, text=True)
    print('2. verif_studio (Scr_LocauxTB, Scr_Pole, App.Formulas) :', v.stdout.strip().split('\n')[-1])
    doit(v.stdout.strip().endswith('OK'), 'verif_studio sur les écrans de B')
    v2 = subprocess.run([sys.executable, f'{NORAH}/tools/verif_studio.py'] + [f'{OUT}/screens/{n}.yaml' for n in sorted(ecr)] +
                        [f'{OUT}/App.Formulas.en.pfx'], capture_output=True, text=True)
    lignes = [l for l in v2.stdout.rstrip().split('\n') if l.startswith(' - ')]
    herites = [l for l in lignes if l.startswith(' - cou_galEtages')]
    print('   verif_studio sur toute l\'appli :', v2.stdout.strip().split('\n')[-1], '; hérités de v10 (Scr_Coupe, cou_galEtages) :', len(herites))
    doit(len(lignes) == len(herites), f'verif_studio, écarts nouveaux : {[l for l in lignes if l not in herites]}')

    # 3. règles de B
    d = yaml.safe_load(ecr['Scr_LocauxTB'])['Screens']['Scr_LocauxTB']
    fx_b = [('Scr_LocauxTB.' + k, v) for k, v in d['Properties'].items()]
    noms_ltb = []
    for n, c in props(d['Children']):
        noms_ltb.append(n)
        for k, v in (c.get('Properties') or {}).items():
            fx_b.append((f'{n}.{k}', v))
    pole0 = yaml.safe_load(open(f'{v10}/screens/Scr_Pole.yaml', encoding='utf-8'))['Screens']['Scr_Pole']
    pole1 = yaml.safe_load(ecr['Scr_Pole'])['Screens']['Scr_Pole']
    av = {n: c.get('Properties') for n, c in props(pole0['Children'])}
    for n, c in props(pole1['Children']):
        for k, v in (c.get('Properties') or {}).items():
            if n not in av or av[n].get(k) != v:
                fx_b.append((f'{n}.{k}', v))
    nouveaux_pole = [n for n, c in props(pole1['Children']) if n not in av]
    doit(all(n.startswith('pol_') for n in nouveaux_pole), f'contrôles ajoutés à Scr_Pole hors préfixe : {nouveaux_pole}')
    retouches_pole = sorted({k.split('.')[0] for k, v in fx_b if k.startswith('pol_') and not k.startswith(('pol_galRail', 'pol_btnRail'))})
    print('3. Scr_Pole : contrôles retouchés', retouches_pole, '; ajoutés', nouveaux_pole)
    doit(set(retouches_pole) <= {'pol_rectTdb', 'pol_imgTdb', 'pol_lblTdb', 'pol_rectTdbPrep', 'pol_lblTdbPrep', 'pol_imgTdbSuite', 'pol_btnTdb'},
         'Scr_Pole : un contrôle hors de la tuile a changé')
    lus = 0
    for ou, f in fx_b:
        f = str(f)
        doit(f.startswith('=') and not f.startswith('=='), f'{ou} : « = » attendu (une seule fois)')
        try:
            pfx.analyse(f[1:])
            lus += 1
        except Exception as e:  # noqa: BLE001
            doit(False, f'{ou} : formule illisible ({e})')
        doit('ForAll(Sequence(CountRows' not in f.replace(' ', ''), f'{ou} : ForAll(Sequence(CountRows(…))) (règle 7)')
        doit('SetFocus(' not in f, f'{ou} : SetFocus')
        for m in re.finditer(r'\bChar\((\d+)\)', f):
            doit(1 <= int(m.group(1)) <= 255, f'{ou} : Char({m.group(1)})')
        if not ou.startswith(('ltb_txtAller.', 'ltb_btnRes.')):          # recherche « Aller à » de l'en-tête commun (miha_t12.entete)
            doit(not re.search(r"'(Helora - Business Units|HEL-ISE|MIHA - [^']+|Liste des sites)'", f), f'{ou} : source SharePoint lue par B')
    udf_b = en[en.index('T23 B : tableau de bord'):]
    for l in udf_b.split('\n')[1:]:
        if l.strip() and not l.startswith('//'):
            pass
    print('   formules de B lues par l\'analyseur :', lus, '/', len(fx_b))
    tous = []
    for nom, y in ecr.items():
        for n, c in props(yaml.safe_load(y)['Screens'][nom]['Children']):
            tous.append((n, nom))
    vus = {}
    for n, e in tous:
        vus.setdefault(n, []).append(e)
    doubles = {n: e for n, e in vus.items() if len(e) > 1}
    doit(not doubles, f'noms de contrôles en double : {list(doubles)[:5]}')
    doit(all(e == ['Scr_LocauxTB'] for n, e in vus.items() if n.startswith('ltb_')), 'préfixe ltb_ hors de Scr_LocauxTB')
    lus_ctx = set(re.findall(r'\b(loc[A-Z]\w*)\b', ' '.join(str(v) for _, v in fx_b if not _.startswith('pol_'))))
    poses = set(re.findall(r'(loc[A-Z]\w*)\s*:', d['Properties']['OnVisible']))
    doit(lus_ctx <= poses, f'variables de contexte lues mais pas posées dans OnVisible (règle 6) : {lus_ctx - poses}')
    print('   noms de contrôles :', len(tous), 'dans l\'appli, uniques ;', len(noms_ltb), 'dans Scr_LocauxTB ; variables de contexte posées :',
          sorted(poses))

    # accessibilité (statique) : tout ce qui se clique a un nom accessible, un TabIndex 0 et un focus visible ; titres de niveaux 1 et 2
    clic = [(n, c['Properties']) for n, c in props(d['Children']) if 'OnSelect' in (c.get('Properties') or {}) and
            str(c['Properties']['OnSelect']).strip() not in ('=false',)]
    communs = ('ltb_lblMsgFermer', 'ltb_lblResFermer', 'ltb_rectRailVoile')   # pièces communes des outils (statut, recherche, rail) : inchangées
    sans = [n for n, p in clic if n not in communs and (not p.get('AccessibleLabel') or p.get('TabIndex') != '=0'
                                                       or p.get('FocusedBorderThickness') != '=2')]
    doit(not sans, f'cliquables sans nom accessible, TabIndex 0 ou focus visible : {sans}')
    roles = [str(c['Properties'].get('Role')) for n, c in props(d['Children']) if 'Role' in (c.get('Properties') or {})]
    doit(roles.count('=TextRole.Heading1') == 1 and roles.count('=TextRole.Heading2') >= 2, f'titres : {roles}')
    print('   accessibilité :', len(clic) - len(communs), 'cliquables de B, tous avec nom accessible, TabIndex 0 et focus de 2 px (+ 3 pièces communes '
          'des outils) ; titres', sorted(set(roles)))

    # 4. contrat
    publies = set(A.CONTRAT_B) | set(A.GLOBAUX) | set(A.COLLECTIONS) | set(re.findall(r'^(\w+) :=', en, re.M))
    texte_b = ' '.join(str(v) for _, v in fx_b) + udf_b
    employes = set(re.findall(r'\b((?:Loc|colLoc|gLoc)[A-Z]\w*)\b', texte_b))
    hors = sorted(employes - publies)
    doit(not hors, f'noms de A employés par B mais absents du contrat : {hors}')
    contrat_md = open(f'{NORAH}/rounds/T23/A/CONTRAT.md', encoding='utf-8').read()
    hors_md = sorted(n for n in employes if n not in contrat_md)
    doit(not hors_md, f'noms employés par B absents de CONTRAT.md : {hors_md}')
    for n in B.FX + B.VARS + ('tdblocaux',):
        doit(not re.search(rf'\b{n}\b', en0) and not any(re.search(rf'\b{n}\b', open(f'{v10}/screens/{f}').read())
                                                          for f in os.listdir(f'{v10}/screens')), f'nom de B déjà pris dans v10 : {n}')
    print('4. contrat : noms de A employés par B :', len(employes), '; tous publiés (code de A et CONTRAT.md)' if not hors and not hors_md else '')

    # 5. totaux de la consigne en dur
    durs = ['10 419', '10419', '112 538', '112538', '7 248', '32 138', '199 254', '449', '4 426', '1 420']
    trouves = [x for x in durs if x in texte_b]
    doit(not trouves, f'totaux écrits en dur dans les formules de B : {trouves}')
    print('5. totaux en dur dans les formules de B :', trouves or 'aucun')

    # 6. simulation
    ecrs = {n: ecr[n] for n in ('Scr_Pole', 'Scr_LocauxTB')}
    E = R.Etat(en, ecrs).ouvre('Scr_LocauxTB')
    doit(E.rt.glob['gLocEtat'] == 'pret', 'lecture des totaux')
    g = E.f('LocGroupe()')
    doit(g['N'] == 10419 and round(g['M2'], 1) == 112538.6 and g['RF'] == 449, 'totaux du groupe (10 419 locaux, 112 538,6 m², 449 RF)')
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site='CHJ'))
    doit(E.f('LtbNiveau()') == 'site' and E.rt.glob['gLocNav']['Vue'] == 'lieux', 'clic sur Jolimont : ses blocs')
    a = E.ligne('ltb_galLieux', Bloc='A')
    E.clic('ltb_btnLieu', a)
    nav = E.rt.glob['gNav']
    doit(E.rt.nav[-1] == 'Scr_Coupe' and nav['Site'] == 'CHJ' and nav['Bloc'] == 'A' and nav['Pole'] == 'PO1' and nav['Metier'] == 'locaux'
         and nav['Etage'] == 'N00', f'clic sur le bloc A : coupe de Jolimont, bloc A, étage N00 (gNav {nav}, {E.rt.nav[-1:]})')
    E.clic('ltb_btnLieuEt', a)
    doit(E.f('LtbNiveau()') == 'bloc' and E.rt.glob['gLocNav']['Bloc'] == 'A', '« Étages » du bloc A : niveau bloc')
    et = E.rt.items(E.rt.ctls['ltb_galLieux'])
    doit(len(et) == 12 and all(r['Niveau'] == 'etage' for r in et), f'étages du bloc A : 12 lignes ({len(et)})')
    E.clic('ltb_btnLieu', et[0])
    doit(E.rt.nav[-1] == 'Scr_Etage' and E.rt.glob['gNav']['Etage'] == et[0]['Etage'], 'clic sur un étage : écran Étage')
    E.clic('ltb_btnFermer')
    doit(E.f('LtbNiveau()') == 'site', 'fermer le bloc : retour au site')
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site='CON'))
    con = E.ligne('ltb_galLieux', Bloc='T')
    doit(con['Pd']['AConf'] > 0 and E.rt.prop(E.rt.ctls['ltb_lblLieuPdC'], 'Visible', con) is True, 'CON bloc T : « à confirmer »')
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site='KEN'))
    pied = pfx.texte(E.rt.prop(E.rt.ctls['ltb_lblLieuxPied1'], 'Text'))
    doit('F, G, H, L, P, Q, R, U' in pied, f'Kennedy : blocs sans local cités ({pied[:80]})')
    E.clic('ltb_btnTot')
    doit(E.f('LtbNiveau()') == 'groupe', 'Total HELORA : retour au groupe')
    # entrée par Scr_Pole : tuile et rail
    P = R.Etat(en, ecrs)
    P.rt.glob['gNav'] = P.f('Patch(NavVide(), {Metier: "locaux"})')
    P.ouvre('Scr_Pole')
    doit(P.rt.prop(P.rt.ctls['pol_btnTdb'], 'Visible') is True, 'tuile active pour le métier Locaux')
    P.clic('pol_btnTdb')
    doit(P.rt.nav[-1] == 'Scr_LocauxTB' and P.rt.glob['gLocNav'] == {'Site': '', 'Bloc': '', 'Vue': ''}, 'tuile : Scr_LocauxTB, groupe')
    P.rt.glob['gNav'] = P.f('Patch(NavVide(), {Metier: "incendie"})')
    P.rt.invalide()
    doit(P.rt.prop(P.rt.ctls['pol_btnTdb'], 'Visible') is False and pfx.texte(P.rt.prop(P.rt.ctls['pol_lblTdbPrep'], 'Text')) == 'En préparation',
         'tuile inchangée pour un autre métier')
    rail = [r for r in P.rt.items(P.rt.ctls['pol_galRail'])]
    doit([r['Cle'] for r in rail][:2] == ['locaux', 'tdblocaux'] and len(rail) == 9, 'rail : Tableau de bord sous Locaux (9 entrées)')
    P.clic('pol_btnRailM', P.ligne('pol_galRail', Cle='tdblocaux'))
    doit(P.rt.nav[-1] == 'Scr_LocauxTB', 'rail : Tableau de bord ouvre Scr_LocauxTB')
    print('6. simulation : bloc -> coupe, étage -> Étage, tuile et rail -> tableau, CON à confirmer, Kennedy blocs sans local')
    n_ltb = ecr['Scr_LocauxTB'].count('Control:')
    print(f'   Scr_LocauxTB : {n_ltb} contrôles ; Scr_Pole : {ecr["Scr_Pole"].count("Control:")} (v10 : 78)')
    print('Résultat :', 'OK' if not ERR else f'{len(ERR)} échec(s)')
    return not ERR


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
