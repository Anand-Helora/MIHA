# -*- coding: utf-8 -*-
"""T25, rôle SP : passe finale (assemblage) pour les 24 « Les lignes récupérées… » : chaque lecture de liste entière
ClearCollect(col, 'Liste') d'un ÉCRAN devient ClearCollect(col, Filter('Liste', <prédicat toujours vrai, délégable>)).
Le prédicat retenu par liste dépend du test de comptage E-SP4 (lecture seule, Studio) ; par défaut, ci-dessous :
StartsWith(Title, "") seulement pour « Liste des sites » (Title obligatoire), 'Créé' >= Date(2000, 1, 1) pour les autres.
Usage : python3 -B passe_finale_sp.py <dossier appli assemblée>   (modifie screens/*.yaml de CE dossier ; jamais rounds/T25/app)"""
import os
import sys

TITRE = 'StartsWith(Title, "")'
CREE = "'Créé' >= Date(2000, 1, 1)"
LECTURES = {  # (collection, liste) : prédicat ; nombre attendu d'occurrences dans les écrans
    ('colPoles', 'Liste des pôles'): (CREE, 3), ('colSites', 'Liste des sites'): (TITRE, 3),
    ('colBU', 'Helora - Business Units'): (CREE, 3), ('colGar', 'BIM-Garanties'): (CREE, 2), ('colEnt', 'BIM-Entretien'): (CREE, 2),
    ('colElSheet', 'BIM-DataSheet'): (CREE, 2), ('colElTypes', 'HEL-Element-Type'): (CREE, 2),
    ('colElFich', 'HEL-ELEMENT-FILES'): (CREE, 2), ('colRefInfl', 'REF_Influences_Externes_RGIE_COMPLETE'): (CREE, 5),
}


def main(app):
    if os.path.realpath(app) == os.path.realpath('/home/claude/miha/rounds/T25/app'):
        sys.exit('refus : passe à appliquer sur une copie assemblée')
    sc = os.path.join(app, 'screens')
    textes = {n: open(os.path.join(sc, n), encoding='utf-8').read() for n in sorted(os.listdir(sc)) if n.endswith('.yaml')}
    for (col, liste), (pred, n) in LECTURES.items():
        avant = f"ClearCollect({col}, '{liste}')"
        apres = f"ClearCollect({col}, Filter('{liste}', {pred}))"
        c = sum(t.count(avant) for t in textes.values())
        assert c == n, f'{avant} : {c} au lieu de {n}'
        for k in textes:
            textes[k] = textes[k].replace(avant, apres)
        print(f'{avant} -> Filter(…, {pred}) : {n}')
    for k, t in textes.items():
        open(os.path.join(sc, k), 'w', encoding='utf-8').write(t)


if __name__ == '__main__':
    main(sys.argv[1])
