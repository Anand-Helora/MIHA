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


PANNEAUX = {   # composant : (contrôles du bloc, rectangle de référence, variable de la ligne cliquée)
    'Cmp_Res': (['rectRes', 'lblResTitre', 'lblResFermer', 'galRes'], 'rectRes', 'gResItem'),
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
    x0, y0 = int(r['X'].lstrip('=')), int(r['Y'].lstrip('='))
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
            v = c['Properties'][k].lstrip('=')
            c['Properties'][k] = f'={int(v) - d}'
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
    props = {'X': f'={x0}', 'Y': f'={y0}', 'Width': r['Width'], 'Height': r['Height'], 'Visible': r['Visible']}
    if texte:
        props['Texte'] = f'={P}_txtAller.Text'
    props.update({e: '=' + code for e, code in evts.items()})
    enfants[idx[0]:idx[-1] + 1] = [{f'{P}_{cmp[4:].lower()}': {'Control': 'CanvasComponent', 'ComponentName': cmp,
                                                              'Properties': props}}]
    return definition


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
                d = panneau_composant(enf, cmp)
                if d:
                    (DST.parent / f'{cmp}.yaml').write_text(yaml.dump(d, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        if ETAPE2:
            d, _ = rail_composant(enf)
            if d:
                (DST.parent / 'Cmp_Rail.yaml').write_text(yaml.dump(d, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        (DST / f'{s}.yaml').write_text(yaml.dump(doc, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        print(f'{s}: rail unique {"oui" if ok else "NON"}, contrôles {avant} -> {compte(enf)}')


if __name__ == '__main__':
    main(sys.argv[1:] or ECRANS)
