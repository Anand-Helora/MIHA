"""Assemble les pièces à coller dans Studio, dans l'ordre d'exécution, pour l'atelier."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from fx_fr import to_fr

V3 = '/home/claude/norah/v3'
ON_START_EN = ('Set(gAnim, true); Set(gSombre, false); Set(gPal, PalClair); Set(gMenu, "locaux"); Set(gInit, true);\n'
               "Concurrent(\n"
               "    ClearCollect(colPôles, 'Liste des pôles'),\n"
               "    ClearCollect(colSites, 'Liste des sites'),\n"
               "    ClearCollect(colBU, 'Helora - Business Units'),\n"
               "    ClearCollect(colPhase, 'Helora - Phases'),\n"
               "    ClearCollect(colTypeDocs, 'Helora - Types de documents'),\n"
               "    ClearCollect(colDiscAndTechniques, 'Helora - Disciplines et Techniques')\n"
               ")")
ORDRE = [  # (fichier, nom, description)
    ('Scr_Menu', 'Écran Scr_Menu (nouveau)', 'Accueil, rail de sections, tuiles SVG animées'),
    ('Scr_Recherche', 'Écran Scr_Recherche (nouveau)', 'Recherche par code'),
    ('Screen2', 'Écran Screen2', 'Documents et indices (essai)'),
    ('Scr_Constat', 'Écran Scr_Constat', 'Constats'),
    ('Scr_Prisme', 'Écran Scr_Prisme', 'PRISME, filtre PO1 retiré'),
    ('Scr_Entretien_Encodage', 'Écran Scr_Entretien_Encodage', 'Encodage (formulaire neutralisé)'),
    ('Scr_Entretien_constat', 'Écran Scr_Entretien_constat', "Fiche d'entretien"),
    ('Scr_SIPP_Extincteur', 'Écran Scr_SIPP_Extincteur', 'Extincteurs, retours d\'enregistrement'),
    ('Scr_ISE', 'Écran Scr_ISE', 'Inventaire, arrivée depuis la recherche'),
    ('Scr_Doc_Mngt', 'Écran Scr_Doc_Mngt', 'Documents, indice sûr'),
    ('Screen1', 'Écran Screen1', 'Fiche des sites'),
    ('Scr_Import', 'Écran Scr_Import', 'Import TETRIS exact'),
    ('Scr_Creation_Bulk', 'Écran Scr_Creation_Bulk', 'Création en masse, QR par ligne'),
    ('Scr_Home', 'Écran Scr_Home', 'Heloise, choix du site'),
    ('Scr_modification', 'Écran Scr_modification', 'Heloise, locaux à modifier'),
    ('Scr_Preview', 'Écran Scr_Preview', 'Heloise, récépissé et enregistrement'),
    ('Scr_Loading', 'Écran Scr_Loading', 'Heloise, étapes'),
    ('SCR_chargement_Data_Base', 'Écran SCR_chargement Data Base', 'Heloise, chargement'),
]


def main():
    items = [
        {'id': 'formulas', 'nom': 'App › Formulas (remplace tout)', 'desc': 'Socle : palettes claire et sombre, icônes, UDF, menu',
         'code': open(f'{V3}/App.Formulas.fr.pfx').read()},
        {'id': 'onstart', 'nom': 'App › OnStart (remplace tout)', 'desc': 'Initialisation du thème, des animations et des référentiels',
         'code': to_fr(ON_START_EN)},
    ]
    for f, nom, desc in ORDRE:
        items.append({'id': f, 'nom': nom, 'desc': desc, 'code': open(f'{V3}/screens/{f}.pa.yaml').read()})
    os.makedirs('/home/claude/norah/atelier', exist_ok=True)
    json.dump(items, open('/home/claude/norah/atelier/pieces.json', 'w'), ensure_ascii=False)
    print(len(items), 'pièces', sum(len(i['code']) for i in items), 'caractères')


if __name__ == '__main__':
    main()
