"""INC-1, table A : les trois changements hors de rounds/INC/CODE/A/ décrits dans PATCH.md, appliqués à une COPIE du dépôt.

Signature de rounds/T25/CODE/t25_assemble.py --correctifs : applique(racine) -> liste de lignes de compte rendu.
Chaque remplacement est exact (le texte « avant » doit figurer une fois) ; refus sur le dépôt réel."""
from pathlib import Path

REEL = Path('/home/claude') / 'miha'   # écrit ainsi pour échapper à la réécriture des chemins de copie_depot

# 1. rounds/T25/CODE/t25_assemble.py, fin de assemble() : module Sécurité incendie (table A) après l'Environnement
ASSEMBLE_AV = """        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    return app
"""
ASSEMBLE_AP = """        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    # Sécurité incendie, lot INC-1, table A (rounds/INC/CODE/A/inc_a.py) : App.Formulas (MenuMetiers, emblème et icône flamme, bloc INC),
    # Scr_Pole et Scr_Site en métier « incendie », écran Scr_IncCoupe ; avant la passe finale, comme l'Environnement
    s = importlib.util.spec_from_file_location('inc_a', racine / 'rounds/INC/CODE/A/inc_a.py')
    mi = importlib.util.module_from_spec(s)
    s.loader.exec_module(mi)
    (app / 'screens' / f'{mi.ECRAN}.yaml').write_text(mi.scr(), encoding='utf-8')
    for nom, fn in (('Scr_Pole', mi.pole), ('Scr_Site', mi.site)):
        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    en = (app / 'App.Formulas.en.pfx').read_text(encoding='utf-8')
    assert mi.to_fr(en) == (app / 'App.Formulas.fr.pfx').read_text(encoding='utf-8'), 'App.Formulas.fr.pfx ne suit plus .en.pfx'
    en = mi.formules(en)
    (app / 'App.Formulas.en.pfx').write_text(en, encoding='utf-8')
    (app / 'App.Formulas.fr.pfx').write_text(mi.to_fr(en), encoding='utf-8')
    return app
"""

# 2. rounds/T25/data/colonnes_sources.txt : la liste lue par le module (relevé de rounds/INC/CODE/COLONNES_EXTINCTEURS.md), à la fin
SOURCES_AJOUT = """# Liste lue par le module Sécurité incendie (REST, lecture seule, 12/12/2026 23 h 40 ; rounds/INC/CODE/COLONNES_EXTINCTEURS.md ; aucune colonne indexée)
## Helora - Extincteurs|296|vtrue
Title|Titre|Text||
BU|BU|Lookup||
Local|Local|Number||
Typedextincteur|Type d'extincteur|Choice||Inconnu~À vérifier~Mousse~CO2~Poudre
Statut|Statut|Choice||Ok~Nok~Disparu
Dateinstallation|Date installation|Text||
Datedep_x00e9_remption|Date de péremption|Text||
Datederniercontr_x00f4_le|Date dernier contrôle|Text||
EtatPhysique|Etat Physique|Choice||Valide~Coup~Percuté
Benor|Benor|Choice||Lisible~Illisible~Inconnu
Cartouche|Cartouche|Choice||Lisible~Illisible~Inconnu
Souscat_x00e9_gorie|Sous catégorie|Choice||Standard~50 Kg~Anti-Magnétique~Fury
Expir_x00e9__x003f_|Expiré?|Choice||Non~Oui
Picture|Picture|Thumbnail||
Photo_Benor|Photo_Benor|Thumbnail||
Commentaire|Commentaire|Note||
_x00c9_quipement_x0020_patrimoni|Équipement patrimonial|Lookup||
ID|ID|Counter|L|
Modified|Modifié|DateTime|L|
Created|Créé|DateTime|L|
"""

# 3. rounds/T25/CODE/controle_complet.py : la liste n'est plus « inutilisée » (elle est ajoutée comme source dans Studio, SPEC §2)
CTRL_AV = "'Helora - Document Management System', 'Helora - Documents Indice Management', 'Helora - Extincteurs',"
CTRL_AP = "'Helora - Document Management System', 'Helora - Documents Indice Management',"


def _remplace(p: Path, av: str, ap: str) -> str:
    t = p.read_text(encoding='utf-8')
    assert t.count(av) == 1, f'{p} : texte « avant » trouvé {t.count(av)} fois'
    p.write_text(t.replace(av, ap), encoding='utf-8')
    return f'{p.name} : remplacé'


def applique(racine) -> list[str]:
    racine = Path(racine).resolve()
    if racine == REEL.resolve():
        raise SystemExit('refus : correctifs à appliquer sur une copie (le coordinateur applique PATCH.md à la main)')
    out = [_remplace(racine / 'rounds/T25/CODE/t25_assemble.py', ASSEMBLE_AV, ASSEMBLE_AP)]
    src = racine / 'rounds/T25/data/colonnes_sources.txt'
    t = src.read_text(encoding='utf-8')
    assert '## Helora - Extincteurs|' not in t
    src.write_text(t.rstrip('\n') + '\n' + SOURCES_AJOUT, encoding='utf-8')
    out.append('colonnes_sources.txt : liste « Helora - Extincteurs » ajoutée')
    out.append(_remplace(racine / 'rounds/T25/CODE/controle_complet.py', CTRL_AV, CTRL_AP))
    return out
