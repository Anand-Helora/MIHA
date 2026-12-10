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
7. Tour 4 (contrat v3 de A, avis M1 et M2 du tour 4, D-B2 de C) : LocOuvrir dans OnVisible, BU et journal lus une fois, pas de
   relecture à +2 min ; ville lue dans TLoc.Ville ; « 1 sur 1 » puis « + 382 à confirmer » ; clic sur Amiante -> étages -> Scr_Etage ;
   ligne sans Oui non cliquable ; CON : « non renseignée », « à confirmer » sous le remplissage, constat daté ; À corriger : 38 blocs,
   chantier ; Kennedy : 35 étages habités, 24 sans local ; relecture en échec : chiffres gardés ; jamais calculé : aucune ligne,
   Total « non calculé » ; bloc sans date : « non calculé » ; sécurité en tête des Risques ; « pas encore compté » ; aucun texte
   coupé dans les maquettes v4 (mesure de rendu_t23b.py, si preuves_rendu_v4.json existe).
Usage : python3 -B rounds/T23/B/controle_t23b.py   (doit finir par « Résultat : OK »)."""
import contextlib
import importlib.util
import io
import json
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
    doit(E.f('LtbNiveau()') == 'site' and E.rt.glob['gLtbVue'] == 'lieux', 'clic sur Jolimont : ses blocs')
    a = E.ligne('ltb_galLieux', Bloc='A')
    E.clic('ltb_btnLieuEt', a)
    nav = E.rt.glob['gNav']
    doit(E.rt.nav[-1:] == ['Scr_Coupe'] and nav['Site'] == 'CHJ' and nav['Bloc'] == 'A' and nav['Pole'] == 'PO1' and nav['Metier'] == 'locaux'
         and nav['Etage'] == 'N00' and E.rt.glob.get('gLtbDepuisTB') is True,
         f'lien « Coupe » du bloc A : coupe de Jolimont, bloc A, étage N00, retour permis (gNav {nav}, {E.rt.nav[-1:]})')
    n0 = len(E.rt.nav)
    E.clic('ltb_btnLieu', a)
    doit(E.f('LtbNiveau()') == 'bloc' and E.rt.glob['gLocNav']['Bloc'] == 'A' and len(E.rt.nav) == n0,
         'clic sur la ligne du bloc A : ses étages, sans quitter le tableau')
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
    P.rt.glob['gLocNav'] = {'Site': 'CHJ', 'Bloc': 'A', 'Vue': ''}; P.rt.glob['gLtbVue'] = 'risques'
    P.clic('pol_btnTdb')
    doit(P.rt.nav[-1] == 'Scr_LocauxTB' and P.rt.glob['gLocNav'] == {'Site': 'CHJ', 'Bloc': 'A', 'Vue': ''} and P.rt.glob['gLtbVue'] == 'risques',
         'tuile : Scr_LocauxTB, à la dernière place (gLocNav gardé)')
    P.rt.glob['gNav'] = P.f('Patch(NavVide(), {Metier: "incendie"})')
    P.rt.invalide()
    doit(P.rt.prop(P.rt.ctls['pol_btnTdb'], 'Visible') is False and pfx.texte(P.rt.prop(P.rt.ctls['pol_lblTdbPrep'], 'Text')) == 'En préparation',
         'tuile inchangée pour un autre métier')
    rail = [r for r in P.rt.items(P.rt.ctls['pol_galRail'])]
    doit([r['Cle'] for r in rail][:2] == ['locaux', 'tdblocaux'] and len(rail) == 9, 'rail : Tableau de bord sous Locaux (9 entrées)')
    P.clic('pol_btnRailM', P.ligne('pol_galRail', Cle='tdblocaux'))
    doit(P.rt.nav[-1] == 'Scr_LocauxTB', 'rail : Tableau de bord ouvre Scr_LocauxTB')
    print('6. simulation : bloc -> coupe, étage -> Étage, tuile et rail -> tableau, CON à confirmer, Kennedy blocs sans local')

    # 7. tour 4 (contrat v3 de A, avis M1 et M2 du tour 4, D-B2 de C)
    tx = lambda S, c, it=None: pfx.texte(S.rt.prop(S.rt.ctls[c], 'Text', it))  # noqa: E731
    vu = lambda S, c, it=None: S.rt.prop(S.rt.ctls[c], 'Visible', it) is True  # noqa: E731
    ov = d['Properties']['OnVisible']
    doit('LocOuvrir()' in ov and 'LocCharger' not in ov, 'OnVisible : LocOuvrir() (contrat v3), plus LocCharger directement')
    doit(not any('LookUp(colSites' in str(f) for ou, f in fx_b if ou.startswith(('ltb_lblSiteSous.', 'ltb_lblPanS.'))),
         'D-B2 : plus de LookUp(colSites…) par ligne (ville : TLoc.Ville)')
    E = R.Etat(en, ecrs).ouvre('Scr_LocauxTB')
    doit(E.rt.glob.get('gLocJourEtat') == 'pret' and E.bu.lectures == 1 and E.jour.lectures == 1, 'ouverture : BU et journal lus une fois')
    doit(tx(E, 'ltb_lblSiteSous', E.ligne('ltb_galSites', Site='CHJ')) == 'CHJ · La Louvière', 'ville du site lue dans TLoc.Ville')
    E.rt.maintenant = E.rt.maintenant + R.timedelta(minutes=2)
    E.ouvre('Scr_LocauxTB')
    doit(E.bu.lectures == 1, 'deuxième ouverture à +2 min : aucune relecture')
    # M1-R7 : réponses « à confirmer » séparées
    E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle='risques'))
    pd = E.ligne('ltb_galRisq', Cle='dangereux')
    doit((tx(E, 'ltb_lblRisqC', pd), tx(E, 'ltb_lblRisqAC', pd)) == ('1 Oui sur 1 réponse', '+ 382 à confirmer'),
         f'groupe, produits dangereux : « 1 sur 1 » puis « + 382 à confirmer » ({tx(E, "ltb_lblRisqC", pd)!r}, {tx(E, "ltb_lblRisqAC", pd)!r})')
    # M1-R6 : du compte au lieu
    E.clic('ltb_btnRisq', E.ligne('ltb_galRisq', Cle='amiante'))
    re_ = E.rt.items(E.rt.ctls['ltb_galRE'])
    doit(sorted(r['Cle'] for r in re_) == ['CHJ/A/N00', 'CHJ/D/N00'] and vu(E, 'ltb_galRE'),
         f'clic sur Amiante : étages avec un Oui (répartition simulée) {sorted(r["Cle"] for r in re_)}')
    E.clic('ltb_btnRE', E.ligne('ltb_galRE', Bloc='A'))
    doit(E.rt.nav[-1] == 'Scr_Etage' and E.rt.glob['gNav']['Etage'] == 'N00' and E.rt.glob['gNav']['Bloc'] == 'A', 'étage du risque : écran Étage')
    E.clic('ltb_btnOvFermer')
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site='CHW'))
    E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle='risques'))
    doit(E.rt.prop(E.rt.ctls['ltb_btnRisq'], 'DisplayMode', E.ligne('ltb_galRisq', Cle='amiante')) == 'DisplayMode.View', 'CHW : amiante vide, ligne non cliquable')
    # M2-P2, P5 : Constantinople
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site='CON'))
    E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle='lieux'))
    t_ = E.ligne('ltb_galLieux', Bloc='T')
    doit(tx(E, 'ltb_lblLieuM2', t_) == 'non renseignée' and vu(E, 'ltb_lblLieuPctC', t_) and tx(E, 'ltb_lblLieuPd', t_) == '82 locaux'
         and tx(E, 'ltb_lblLieuPdC', t_) == 'à confirmer', 'CON/T : « non renseignée », remplissage « à confirmer », « 82 » puis « à confirmer »')
    doit(vu(E, 'ltb_lblConst') and tx(E, 'ltb_lblConst').startswith('Constat du 10/12/2026'), 'CON : constat daté en pied des blocs (M1-R9)')
    # M2-P4 : chantier
    E.clic('ltb_btnTot')
    E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle='corriger'))
    ch_ = {(r['Site'], r['Bloc']): tx(E, 'ltb_lblCorChantier', r) for r in E.rt.items(E.rt.ctls['ltb_galCor'])}
    doit(len(ch_) == 38 and ch_[('CON', 'T')] == 'à mesurer, réponses à confirmer' and ch_[('CHW', 'C')] == 'fiches entières à remplir'
         and ch_[('CHJ', 'N')] == 'surfaces à mesurer', 'À corriger : 38 blocs, chantier sous le lieu')
    doit(tx(E, 'ltb_lblCorPied').startswith('38 blocs') and 'faire défiler' in tx(E, 'ltb_lblCorPied'), 'À corriger : « 38 blocs … faire défiler »')
    # M2-P8 : étages des blocs habités
    E.clic('ltb_btnSite', E.ligne('ltb_galSites', Site='KEN'))
    E.clic('ltb_btnOng', E.ligne('ltb_galOng', Cle='lieux'))
    kd = [r['D'] for r in E.rt.items(E.rt.ctls['ltb_galKpi'])][0]
    doit(kd == '5 blocs · 35 étages avec des locaux' and '(24 étages)' in tx(E, 'ltb_lblLieuxPied1'), f'Kennedy : 35 étages habités, 24 sans local ({kd})')
    # relecture en échec : chiffres gardés, alerte de A, pas de panneau d'erreur
    E.bu.panne_lecture = 'Délai dépassé (simulé)'
    E.clic('ltb_btnRelire')
    doit(E.rt.glob['gLocEtat'] == 'erreur' and E.rt.glob['gLocGarde'] is True and vu(E, 'ltb_galLieux') and not vu(E, 'ltb_btnReessayer')
         and tx(E, 'ltb_lblSous').startswith('Relecture impossible'), 'relecture en échec : chiffres gardés, « Relecture impossible… gardés »')
    # jamais calculé : aucun chiffre, Total « non calculé » (M1-R4)
    J = R.Etat(en, ecrs, jamais=True).ouvre('Scr_LocauxTB')
    doit(not vu(J, 'ltb_galSites') and tx(J, 'ltb_lblTotN') == 'non calculé', 'jamais calculé : aucune ligne de site, Total « non calculé »')
    # étage sans date : « non calculé », jamais 0 (M1-R5)
    N = R.Etat(en, ecrs, sans_date=('CHJ/A/N00',)).ouvre('Scr_LocauxTB')
    N.clic('ltb_btnSite', N.ligne('ltb_galSites', Site='CHJ'))
    na = N.ligne('ltb_galLieux', Bloc='A')
    doit(tx(N, 'ltb_lblLieuN', na) == 'non calculé' and tx(N, 'ltb_lblLieuAm', na) == 'non calculé', 'bloc sans date : « non calculé », pas 0')
    # changements de sécurité en tête des Risques (M1-R10), « pas encore compté » (M2-P9) : journal d'essai de A
    S = R.Etat(en, ecrs, journal=True, maintenant=R.datetime(2026, 12, 10, 9, 30)).ouvre('Scr_LocauxTB')
    S.clic('ltb_btnSite', S.ligne('ltb_galSites', Site='CHJ'))
    S.clic('ltb_btnOng', S.ligne('ltb_galOng', Cle='risques'))
    doit(vu(S, 'ltb_lblRisqSecu') and tx(S, 'ltb_lblRisqSecu').startswith('Au moins 1 changement'), 'Risques de CHJ : changement de sécurité en tête')
    S.clic('ltb_btnRisqSecu')
    dep = [vu(S, 'ltb_lblChgDep', r) for r in S.rt.items(S.rt.ctls['ltb_galChg'])]
    doit(S.rt.glob['gLtbVue'] == 'changements' and dep == [True, True, True, False], f'Changements : « pas encore compté » ({dep})')
    # M2-P2 : aucune troncature mesurée dans les maquettes (rendu_t23b.py, Chromium)
    pr = os.path.join(ICI, 'preuves_rendu_v4.json')
    if os.path.exists(pr):
        dd = json.load(open(pr, encoding='utf-8'))['debordements']
        coupes = {f: v['coupes'] for f, v in dd.items() if v['coupes']}
        doit(not coupes, f'texte coupé dans les maquettes v4 : {coupes}')
        print(f'   maquettes v4 : {len(dd)} rendues, texte coupé (mesuré) : {sum(len(v) for v in coupes.values())}')
    print('7. tour 4 : LocOuvrir, ville TLoc, « à confirmer » séparé, risque -> étages -> Étage, chantier, étages habités, chiffres gardés, '
          'non calculé, sécurité en tête, pas encore compté')
    n_ltb = ecr['Scr_LocauxTB'].count('Control:')
    print(f'   Scr_LocauxTB : {n_ltb} contrôles ; Scr_Pole : {ecr["Scr_Pole"].count("Control:")} (v10 : 78)')
    print('Résultat :', 'OK' if not ERR else f'{len(ERR)} échec(s)')
    return not ERR


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
