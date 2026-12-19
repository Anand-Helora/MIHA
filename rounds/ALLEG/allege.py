#!/usr/bin/env python3
"""ALLEG — allègement des écrans signalés « Trop de contrôles sur un écran » (19/12/2026).

Passe déterministe sur la sortie de la chaîne (rounds/T25/app_genere/screens) -> rounds/ALLEG/P1/screens.
Étape 1 : un seul rail. Les deux galeries du menu (fermé 56 px, ouvert 232 px) deviennent une seule galerie
dont la largeur suit gRail. Rendu identique : fermé = icônes, ouvert = icônes + titres + pastille « en préparation ».
La galerie unique prend la place de la galerie ouverte (au-dessus du panneau), le bouton reste le dernier enfant.

Usage : python3 rounds/ALLEG/allege.py [Scr_A Scr_B ...]   (sans argument : les 10 écrans signalés)
"""
import copy
import re
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parents[2]
SRC = RACINE / 'rounds/T25/app_genere/screens'
DST = Path(__file__).resolve().parent / 'P1/screens'
ETAPE2 = True
ETAPE3 = True
ENTETE_ECRANS = ['Scr_Coupe', 'Scr_ProjParam', 'Scr_ProjPlanning', 'Scr_LocauxTB', 'Scr_Projets']
GALERIES = {   # étape 4 : galeries mises en composant, par écran
    'Scr_Coupe': ['galAcces', 'galCarte'],
    'Scr_ProjParam': ['galGroupes'],
    'Scr_ProjPlanning': ['galTuiles', 'galSans', 'galPerim'],
    'Scr_LocauxTB': ['galSites', 'galKpi', 'galOng', 'galLieux', 'galRisq', 'galCorCh', 'galCor', 'galServ', 'galChg',
                     'galVer', 'galRE'],
    'Scr_Projets': ['galTab', 'galRegles', 'galMontants', 'galPhases', 'galListe', 'galVuMont', 'galJournal',
                    'galJustif', 'galDates'],
}
ECRANS = ['Scr_Etage', 'Scr_Coupe', 'Scr_Projets', 'Scr_Historique', 'Scr_ProjParam', 'Scr_ProjFile',
          'Scr_ProjAtlas', 'Scr_ProjPlanning', 'Scr_LocauxTB', 'Scr_EnvCoupe']


class Bloc(str):
    pass


def _rep(d, data):
    if '\n' in data or len(data) > 200:
        return d.represent_scalar('tag:yaml.org,2002:str', data, style='|')
    return d.represent_scalar('tag:yaml.org,2002:str', data)


yaml.add_representer(str, _rep)


def nom(it):
    return next(iter(it))


def un_rail(enfants):
    i_m = next((i for i, it in enumerate(enfants) if nom(it).endswith('_galRail')), None)
    i_o = next((i for i, it in enumerate(enfants) if nom(it).endswith('_galRailOuvert')), None)
    if i_m is None or i_o is None:
        return False
    gm = enfants[i_m][nom(enfants[i_m])]
    go = enfants[i_o][nom(enfants[i_o])]
    P = nom(enfants[i_m])[:-len('_galRail')]
    tm = {nom(x): x[nom(x)] for x in gm['Children']}
    to = {nom(x): x[nom(x)] for x in go['Children']}
    sep = copy.deepcopy(tm[f'{P}_rectRailSepG'])
    sep['Properties'].update(X='=If(gRail, 14, 12)', Width='=If(gRail, 204, 32)')
    fond = copy.deepcopy(tm[f'{P}_fondRailM'])
    fond['Properties']['Width'] = '=If(gRail, 232, 56)'
    barre = copy.deepcopy(tm[f'{P}_rectRailBarreM'])
    image = copy.deepcopy(tm[f'{P}_imgRailM'])
    lbl = copy.deepcopy(to[f'{P}_lblRailO'])
    lbl['Properties']['Visible'] = '=gRail'
    prep = copy.deepcopy(to[f'{P}_rectRailPrep'])
    prep['Properties']['Visible'] = '=gRail && !ThisItem.Pret'
    btn = copy.deepcopy(tm[f'{P}_btnRailM'])
    assert btn['Properties']['OnSelect'] == to[f'{P}_btnRailO']['Properties']['OnSelect'], P
    btn['Properties'].update(Width='=If(gRail, 232, 56)', Tooltip='=If(gRail, "", ThisItem.Titre)')
    g = copy.deepcopy(go)
    g['Properties'].pop('Visible', None)
    g['Properties']['Width'] = '=If(gRail, 232, 56)'
    g['Children'] = [{f'{P}_imgRailM': image}, {f'{P}_lblRailO': lbl}, {f'{P}_rectRailPrep': prep},
                     {f'{P}_btnRailM': btn}]
    # Étape 1b : le fond et la barre du métier actuel, et le séparateur avant le 7e métier, sortent du modèle :
    # un seul exemplaire à l'écran, à la hauteur de la ligne (même rendu, moins de contrôles répétés).
    y0 = g['Properties']['Y'].lstrip('=')
    actif = re.search(r'ThisItem\.Cle = ("[^"]+"|gNav\.Metier)', fond['Properties']['Fill']).group(1)
    ordre = f'LookUp(MenuMetiers, Cle = {actif}, Ordre)'
    y_actif = f'={y0} + 48 * ({ordre} - 1)'
    vis_actif = f'=!IsBlank({ordre})'
    for c in (fond, barre):
        c['Properties'].update(Y=y_actif, Visible=vis_actif)
    fond['Properties']['Fill'] = '=gPal.Actif'
    barre['Properties']['Fill'] = '=gPal.AccentTexte'
    sep['Properties'].update(Y=f'={y0} + 48 * 6')   # MenuMetiers : Ordre 1 à 8, contigus
    sep['Properties'].pop('Visible', None)
    enfants[i_o:i_o + 1] = [{f'{P}_fondRailM': fond}, {f'{P}_rectRailBarreM': barre}, {f'{P}_rectRailSepG': sep},
                            {f'{P}_galRail': g}]
    del enfants[i_m]
    return True


RAIL = ['rectRailFond', 'rectRailBord', 'imgRail', 'rectRailSep1', 'btnRail', 'fondRailVoile', 'rectRailPanneau',
        'rectRailPanneauBord', 'rectRailVoile', 'imgRailFermer', 'lblRailFermer', 'rectRailSep2', 'btnRailFermer',
        'fondRailM', 'rectRailBarreM', 'rectRailSepG', 'galRail']
Y0 = 56   # le composant commence sous l'en-tête


def _renomme(ctl, P):
    """Copie profonde d'un contrôle, préfixe d'écran P_ remplacé par rl_ (noms et références internes)."""
    t = yaml.dump(ctl, allow_unicode=True, sort_keys=False, width=100000).replace(f'{P}_', 'rl_')
    return yaml.safe_load(t)


def rail_composant(enfants):
    """Étape 2 : le bloc du menu (17 contrôles, dont la galerie) devient une instance du composant Cmp_Rail.
    Le choix d'un métier reste écrit dans l'écran (propriété d'événement OnChoix de l'instance) : le composant
    pose gRailItem (la ligne cliquée) puis déclenche OnChoix. Rendu identique (mêmes contrôles, même ordre)."""
    noms = [nom(x) for x in enfants]
    P = noms[0].split('_')[0]
    idx = [i for i, n in enumerate(noms) if n.split('_', 1)[1] in RAIL]
    if len(idx) != len(RAIL) or idx[-1] - idx[0] + 1 != len(RAIL):
        return None, None
    bloc = enfants[idx[0]:idx[-1] + 1]
    gal = bloc[-1][f'{P}_galRail']
    btn = next(x for x in gal['Children'] if nom(x) == f'{P}_btnRailM')[f'{P}_btnRailM']
    choix = btn['Properties']['OnSelect'].lstrip('=').replace('ThisItem.', 'gRailItem.')
    enf_cmp = []
    for x in bloc:
        c = _renomme(x[nom(x)], P)
        y = c['Properties']['Y'].lstrip('=')
        c['Properties']['Y'] = f'={int(y) - Y0}' if y.isdigit() else f'={y} - {Y0}'
        enf_cmp.append({nom(x).replace(f'{P}_', 'rl_'): c})
    # Variantes d'écran : métier « actuel » (gNav.Metier ou une clé fixe) et mot « métier » / « module »
    t = yaml.dump(enf_cmp, allow_unicode=True, sort_keys=False, width=100000)
    m = re.search(r'ThisItem\.Cle = ("[^"]+"|gNav\.Metier)', t)
    actif = m.group(1) if m else 'gNav.Metier'
    mot = re.search(r'", (\w+) actuel"', t).group(1)
    t = t.replace(f'ThisItem.Cle = {actif}', 'ThisItem.Cle = Cmp_Rail.Actif').replace(f'Cle = {actif}', 'Cle = Cmp_Rail.Actif')
    t = t.replace('", ' + mot + ' actuel"', '", " & Cmp_Rail.Mot & " actuel"')
    enf_cmp = yaml.safe_load(t)
    gc = enf_cmp[-1]['rl_galRail']
    b = next(x for x in gc['Children'] if nom(x) == 'rl_btnRailM')['rl_btnRailM']
    b['Properties']['OnSelect'] = '=Set(gRailItem, ThisItem); Cmp_Rail.OnChoix()'
    definition = {'ComponentDefinitions': {'Cmp_Rail': {
        'DefinitionType': 'CanvasComponent', 'AccessAppScope': True,
        'CustomProperties': {
            'Actif': {'PropertyKind': 'Input', 'DisplayName': 'Actif', 'Description': 'Cle du metier ou module actuel',
                      'DataType': 'Text', 'Default': '=gNav.Metier'},
            'Mot': {'PropertyKind': 'Input', 'DisplayName': 'Mot', 'Description': 'metier ou module',
                    'DataType': 'Text', 'Default': '="métier"'},
            'OnChoix': {'PropertyKind': 'Event', 'DisplayName': 'OnChoix',
                                         'Description': 'Choix d un metier dans le menu (gRailItem = ligne choisie)',
                                         'ReturnType': 'None', 'Default': '=false'}},
        'Properties': {'Width': '=1366', 'Height': f'={768 - Y0}', 'Fill': '=RGBA(0, 0, 0, 0)'},
        'Children': enf_cmp}}}
    inst = {f'{P}_cmpRail': {'Control': 'CanvasComponent', 'ComponentName': 'Cmp_Rail', 'Properties': {
        'X': '=0', 'Y': f'={Y0}', 'Width': '=If(gRail, 1366, 56)', 'Height': f'={768 - Y0}', 'Actif': '=' + actif, 'Mot': f'="{mot}"',
        'OnChoix': '=' + choix}}}
    enfants[idx[0]:idx[-1] + 1] = [inst]
    return definition, choix


def _num(v):
    """Valeur d'une position écrite en arithmétique simple (« =1366 - 32 - 520 »)."""
    t = str(v).lstrip('=').strip()
    if not re.fullmatch(r'[0-9 +\-*/().]+', t):
        raise ValueError(f'position non numérique : {v}')
    return int(round(eval(t)))


PANNEAUX = {   # composant : (contrôles du bloc, rectangle de référence, variable de la ligne cliquée)
    'Cmp_Res': (['rectRes', 'lblResTitre', 'lblResFermer', 'galRes'], 'rectRes', 'gResItem'),
    'Cmp_Dlg': (['dlgVoileFond', 'dlgPanneau', 'dlgImg', 'dlgTitre', 'dlgTexte', 'dlgVoile', 'dlgResterFond', 'dlgResterT',
                 'dlgRester', 'dlgSiteFond', 'dlgSiteT', 'dlgSite', 'dlgAnnulerFond', 'dlgAnnulerT', 'dlgAnnuler'],
                'dlgVoileFond', 'gDlgItem'),
    'Cmp_Marque': (['rectEntete', 'imgSigle', 'lblApp', 'rectMarqueSep'], 'rectEntete', 'gMarqueItem'),
    'Cmp_Theme': (['fondTheme', 'imgTheme', 'lblTheme', 'btnTheme'], 'fondTheme', 'gThemeItem'),
    'Cmp_Msg': (['rectMsg', 'lblMsg', 'lblMsgFermer'], 'rectMsg', 'gMsgItem'),
    'Cmp_ProjRes': (['rectProjRes', 'lblProjResT', 'lblProjResFermer', 'galProjRes'], 'rectProjRes', 'gProjResItem'),
}


def panneau_composant(enfants, cmp):
    """Étape 3 : un panneau de résultats (rectangle, titre, Fermer, galerie) devient une instance de composant.
    L'instance a la taille et la visibilité du rectangle de fond ; chaque OnSelect reste écrit dans l'écran
    (événement de l'instance), la ligne cliquée passe par une variable globale."""
    cles, ref, var = PANNEAUX[cmp]
    noms = [nom(x) for x in enfants]
    P = noms[0].split('_')[0]
    idx = [i for i, n in enumerate(noms) if n.split('_', 1)[1] in cles]
    if len(idx) != len(cles) or idx[-1] - idx[0] + 1 != len(cles):
        return None
    bloc = enfants[idx[0]:idx[-1] + 1]
    r = bloc[cles.index(ref)][f'{P}_{ref}']['Properties']
    x0, y0 = _num(r['X']), _num(r['Y'])
    evts, enf_cmp = {}, []
    def evenements(liste, dans_gal):
        for it in liste:
            n = nom(it); c = it[n]; pr = c['Properties']
            if 'OnSelect' in pr:
                e = 'On' + n.split('_', 1)[1][0].upper() + n.split('_', 1)[1][1:]
                code = pr['OnSelect'].lstrip('=').replace(cmp[4:].lower() + '_', f'{P}_')   # code de l'écran
                if dans_gal:
                    code = code.replace('ThisItem', var)
                    pr['OnSelect'] = f'=Set({var}, ThisItem); {cmp}.{e}()'
                else:
                    pr['OnSelect'] = f'={cmp}.{e}()'
                evts[e] = code
            evenements(c.get('Children') or [], dans_gal or 'Gallery' in c.get('Control', ''))
    texte = False
    for x in bloc:
        t0 = yaml.dump(x[nom(x)], allow_unicode=True, sort_keys=False, width=100000)
        if f'{P}_txtAller.Text' in t0:
            texte = True
            x = {nom(x): yaml.safe_load(t0.replace(f'{P}_txtAller.Text', f'{cmp}.Texte'))}
        c = _renomme(x[nom(x)], P)
        for k, d in (('X', x0), ('Y', y0)):
            c['Properties'][k] = f'={_num(c["Properties"][k]) - d}'
        enf_cmp.append({nom(x).replace(f'{P}_', 'rl_').replace('rl_', cmp[4:].lower() + '_'): c})
    # préfixe propre au composant
    t = yaml.dump(enf_cmp, allow_unicode=True, sort_keys=False, width=100000).replace('rl_', cmp[4:].lower() + '_')
    enf_cmp = yaml.safe_load(t)
    evenements(enf_cmp, False)
    cp = {e: {'PropertyKind': 'Event', 'DisplayName': e, 'Description': e, 'ReturnType': 'None', 'Default': '=false'}
          for e in evts}
    if texte:
        cp['Texte'] = {'PropertyKind': 'Input', 'DisplayName': 'Texte', 'Description': 'Texte de la zone Aller',
                       'DataType': 'Text', 'Default': '=""'}
    definition = {'ComponentDefinitions': {cmp: {
        'DefinitionType': 'CanvasComponent', 'AccessAppScope': True, 'CustomProperties': cp,
        'Properties': {'Width': '=' + r['Width'].lstrip('='), 'Height': '=' + r['Height'].lstrip('='),
                       'Fill': '=RGBA(0, 0, 0, 0)'},
        'Children': enf_cmp}}}
    props = {'X': f'={x0}', 'Y': f'={y0}', 'Width': r['Width'], 'Height': r['Height']}
    if 'Visible' in r:
        props['Visible'] = r['Visible']
    if texte:
        props['Texte'] = f'={P}_txtAller.Text'
    props.update({e: '=' + code for e, code in evts.items()})
    enfants[idx[0]:idx[-1] + 1] = [{f'{P}_{cmp[4:].lower()}': {'Control': 'CanvasComponent', 'ComponentName': cmp,
                                                              'Properties': props}}]
    return definition


# --------------------------------------------------------------------------- étape 4 : galeries en composants
_TOUT = None


def _texte_appli():
    global _TOUT
    if _TOUT is None:
        import glob
        _TOUT = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(str(SRC / '*.yaml')))
    return _TOUT


TYPES_FORCES = {'locMesure': 'Text', 'locPrmGroupe': 'Text'}   # relevés à la main (affectations et colParam.Groupe)


def type_loc(loc):
    """Type d'une variable de contexte d'après ses affectations ou ses comparaisons dans l'appli (None si inconnu)."""
    if loc in TYPES_FORCES:
        return TYPES_FORCES[loc]
    t = _texte_appli()
    for v in re.findall(loc + r'\s*:\s*([^,}\n]+)', t) + re.findall(loc + r'\s*(?:=|<>)\s*([^,)\n&|]+)', t):
        v = v.strip()
        if v.startswith('"'):
            return 'Text'
        if v in ('true', 'false'):
            return 'Boolean'
        if re.fullmatch(r'-?\d+(\.\d+)?', v):
            return 'Number'
    return None


DEFAUT = {'Text': '=""', 'Boolean': '=false', 'Number': '=0'}


COMPTE_DIRECT = {
    ('prm', 'galGroupes'): 'CountRows(Distinct(colParam, Groupe))',
    ('prj', 'galJournal'): 'CountRows(Filter(colProjJournal, ProjetId = LookUp(colProj, Num = locProjet).ID && (locFictif || !Fictif)))',
}


def galerie_composant(enfants, cle):
    """Une galerie (et son modèle) devient une instance de composant. Refus (None) si elle dépend d'un contrôle de
    l'écran, d'une variable de contexte de type inconnu, ou si un comportement utilise Self, Parent ou Select."""
    noms = [nom(x) for x in enfants]
    P = noms[0].split('_')[0]
    n = f'{P}_{cle}'
    if n not in noms:
        return None, 'absente'
    i = noms.index(n)
    g = enfants[i][n]
    t = yaml.dump(g, allow_unicode=True, sort_keys=False, width=100000)
    propres = set(re.findall(r'- (' + P + r'_\w+):', t)) | {n}
    ext = set(re.findall(P + r'_\w+', t)) - propres
    if ext:
        return None, f'dépend de {sorted(ext)}'
    reste = yaml.dump(enfants[:i] + enfants[i + 1:], allow_unicode=True, width=100000)
    nb = re.escape(n) + r'\.AllItemsCount\b'
    if any(re.search(re.escape(x) + r'\b', re.sub(nb, '', reste)) for x in propres):
        return None, 'référencée ailleurs dans l écran'
    compte_lignes = bool(re.search(nb, reste))
    cmp = 'Cmp_' + P.capitalize() + cle[0].upper() + cle[1:]
    pre = (P + cle).lower() + '_'
    var = 'g' + cmp[4:] + 'Item'
    evts = {}
    def comportements(c, dans_modele):
        for k, v in list((c.get('Properties') or {}).items()):
            if k.startswith('On') and not k == 'OnReset':
                code = str(v).lstrip('=')
                if re.search(r'\b(Self|Parent|Select)\b', code) or any(re.search(re.escape(x) + r'\b', code) for x in propres):
                    raise ValueError('comportement lié au modèle')
                e = 'On' + (c.get('_nom') or 'Galerie') + k[2:]
                if dans_modele and 'ThisItem' in code:
                    code = code.replace('ThisItem', var)
                    c['Properties'][k] = f'=Set({var}, ThisItem); {cmp}.{e}()'
                else:
                    c['Properties'][k] = f'={cmp}.{e}()'
                evts[e] = code
        for it in c.get('Children') or []:
            nn = nom(it)
            it[nn]['_nom'] = nn.split('_', 1)[1][0].upper() + nn.split('_', 1)[1][1:]
            comportements(it[nn], True)
            it[nn].pop('_nom')
    gc = yaml.safe_load(t)
    try:
        comportements(gc, False)
    except ValueError as e:
        return None, str(e)
    pr = gc['Properties']
    inst = {k: pr.pop(k) for k in ('X', 'Y', 'Width', 'Height', 'Visible') if k in pr}
    # Self.AllItems sur l'instance : sans sortie NbLignes ajoutée aux composants déjà collés, on recalcule
    # le nombre de lignes depuis les données (même résultat) ; sinon sortie NbLignes.
    if (P, cle) in COMPTE_DIRECT:
        inst = {k: (v.replace('CountRows(Self.AllItems)', COMPTE_DIRECT[(P, cle)]) if isinstance(v, str) else v)
                for k, v in inst.items()}
    compte_lignes = compte_lignes or any('Self.AllItems' in str(v) for v in inst.values())
    t2 = yaml.dump(gc, allow_unicode=True, sort_keys=False, width=100000)
    locs = sorted(set(re.findall(r'\bloc[A-Z]\w*', t2)))
    types = {l: type_loc(l) for l in locs}
    if any(v is None for v in types.values()):
        return None, f'type inconnu {[l for l, v in types.items() if v is None]}'
    for l in locs:
        t2 = re.sub(r'\b' + l + r'\b', f'{cmp}.{l[3:]}', t2)
    t2 = t2.replace(P + '_', pre)
    gc = yaml.safe_load(t2)
    gc['Properties'].update(X='=0', Y='=0', Width=f'={cmp}.Width', Height=f'={cmp}.Height')
    def _dim(v, d):
        try:
            return _num(v)
        except Exception:
            return d
    cp = {e: {'PropertyKind': 'Event', 'DisplayName': e, 'Description': e, 'ReturnType': 'None', 'Default': '=false'}
          for e in evts}
    if compte_lignes:
        cp['NbLignes'] = {'PropertyKind': 'Output', 'DisplayName': 'NbLignes', 'Description': 'Lignes de la galerie',
                          'DataType': 'Number'}
    for l, ty in types.items():
        cp[l[3:]] = {'PropertyKind': 'Input', 'DisplayName': l[3:], 'Description': l, 'DataType': ty, 'Default': DEFAUT[ty]}
    definition = {'ComponentDefinitions': {cmp: {
        'DefinitionType': 'CanvasComponent', 'AccessAppScope': True, 'CustomProperties': cp,
        'Properties': {'Width': f'={_dim(inst.get("Width"), 400)}', 'Height': f'={_dim(inst.get("Height"), 300)}',
                       'Fill': '=RGBA(0, 0, 0, 0)', **({'NbLignes': f'={pre}{cle}.AllItemsCount'} if compte_lignes else {})},
        'Children': [{pre + cle: gc}]}}}
    props = {k: (re.sub(r'CountRows\(Self\.AllItems\)', 'Self.NbLignes', v) if isinstance(v, str) else v)
             for k, v in inst.items()}
    props.update({l[3:]: '=' + l for l in locs})
    props.update({e: '=' + code for e, code in evts.items()})
    enfants[i] = {f'{P}_c{cle[3:]}': {'Control': 'CanvasComponent', 'ComponentName': cmp, 'Properties': props}}
    if compte_lignes:
        for j, it in enumerate(enfants):
            if j != i:
                tj = yaml.dump(it, allow_unicode=True, sort_keys=False, width=100000)
                if re.search(nb, tj):
                    enfants[j] = yaml.safe_load(re.sub(nb, f'{P}_c{cle[3:]}.NbLignes', tj))
    return definition, cmp


def compte(enfants):
    return sum(1 + compte(it[nom(it)].get('Children') or []) for it in enfants)


def main(ecrans):
    DST.mkdir(parents=True, exist_ok=True)
    for s in ecrans:
        doc = yaml.safe_load((SRC / f'{s}.yaml').read_text(encoding='utf-8'))
        enf = doc['Screens'][s]['Children']
        avant = compte(enf)
        ok = un_rail(enf)
        if ETAPE3:
            for cmp in PANNEAUX:
                if cmp in ('Cmp_Marque', 'Cmp_Theme', 'Cmp_Msg') and s not in ENTETE_ECRANS:
                    continue
                d = panneau_composant(enf, cmp)
                if d:
                    (DST.parent / f'{cmp}.yaml').write_text(yaml.dump(d, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        for cle in GALERIES.get(s, []):
            d, info = galerie_composant(enf, cle)
            print(f'  {s} {cle}: {info}')
            if d:
                (DST.parent / f'{info}.yaml').write_text(yaml.dump(d, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        if ETAPE2:
            d, _ = rail_composant(enf)
            if d:
                (DST.parent / 'Cmp_Rail.yaml').write_text(yaml.dump(d, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        (DST / f'{s}.yaml').write_text(yaml.dump(doc, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        print(f'{s}: rail unique {"oui" if ok else "NON"}, contrôles {avant} -> {compte(enf)}')


if __name__ == '__main__':
    main(sys.argv[1:] or ECRANS)
