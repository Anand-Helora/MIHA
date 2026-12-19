#!/usr/bin/env python3
"""ALLEG — allègement des écrans signalés « Trop de contrôles sur un écran » (19/12/2026).

Passe déterministe sur la sortie de la chaîne (rounds/T25/app_genere/screens) -> rounds/ALLEG/P1/screens.
Étape 1 : un seul rail. Les deux galeries du menu (fermé 56 px, ouvert 232 px) deviennent une seule galerie
dont la largeur suit gRail. Rendu identique : fermé = icônes, ouvert = icônes + titres + pastille « en préparation ».
La galerie unique prend la place de la galerie ouverte (au-dessus du panneau), le bouton reste le dernier enfant.

Usage : python3 rounds/ALLEG/allege.py [Scr_A Scr_B ...]   (sans argument : les 10 écrans signalés)
"""
import copy
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parents[2]
SRC = RACINE / 'rounds/T25/app_genere/screens'
DST = Path(__file__).resolve().parent / 'P1/screens'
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
    ordre = 'LookUp(MenuMetiers, Cle = gNav.Metier, Ordre)'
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


def compte(enfants):
    return sum(1 + compte(it[nom(it)].get('Children') or []) for it in enfants)


def main(ecrans):
    DST.mkdir(parents=True, exist_ok=True)
    for s in ecrans:
        doc = yaml.safe_load((SRC / f'{s}.yaml').read_text(encoding='utf-8'))
        enf = doc['Screens'][s]['Children']
        avant = compte(enf)
        ok = un_rail(enf)
        (DST / f'{s}.yaml').write_text(yaml.dump(doc, allow_unicode=True, sort_keys=False, width=100000), encoding='utf-8')
        print(f'{s}: rail unique {"oui" if ok else "NON"}, contrôles {avant} -> {compte(enf)}')


if __name__ == '__main__':
    main(sys.argv[1:] or ECRANS)
