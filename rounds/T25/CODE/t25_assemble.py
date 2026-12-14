#!/usr/bin/env python3
"""T25, rôle CODE : produit et contrôle l'appli à coller, d'une seule commande.

Étapes (dans une COPIE du dépôt par défaut ; le dépôt réel n'est touché qu'avec --depot) :
  1. copie du dépôt (sans images) dans --copie, chemins absolus des générateurs réécrits vers la copie ;
  2. correctifs facultatifs : --correctifs fichier.py (fonction applique(racine) -> liste de lignes de compte rendu),
     appliqués aux GÉNÉRATEURS de la copie (jamais au YAML produit) ;
  3. régénération de la chaîne : tools/miha_t20.py (v9, base des essais T21), tools/miha_t21.py (v10),
     rounds/T23/C/t23_c.py (T23/C/sortie), tools/t23_phase1.py (T23/F1) ;
  4. assemblage de l'appli : v10/screens (20 écrans) puis T23/F1/screens par-dessus (Scr_Pole, Scr_Coupe, Scr_LocauxTB),
     App.Formulas de F1, puis le module Environnement (rounds/ENV/CODE/env_tdb.py : Scr_EnvTdb, tuile de Scr_Pole)
     -> <racine>/rounds/T25/app_genere/ (22 écrans + 2 App.Formulas) ;
  5. comparaison octet par octet avec --reference (par défaut l'appli collée rounds/T25/app/ du dépôt réel) : elle porte
     sur la sortie de la CHAÎNE, avant la passe finale (sans correctif, elle doit dire « identique ») ;
  5b. passe finale (sauf --sans-passe-finale) : recette d'accessibilité T25 sur tous les écrans de app_genere
     (voir le bloc « passe finale » ci-dessous) ; compte rendu par famille et liste des changements notables ;
  6. barrière : rounds/T25/CODE/controle_complet.py --app app_genere (sortie 0 exigée : aucune règle bloquante) ;
  6b. tools/verif_studio.py sur les 21 écrans et App.Formulas de app_genere (sortie 0 exigée) ;
  7. les 6 essais existants (CONSIGNE T25) et l'essai T26 des écritures groupées, lancés dans la racine, chacun doit finir sans erreur.
Code de sortie : 0 si la chaîne tourne, la barrière passe et les 6 essais passent ; 1 sinon ; 2 si refus.

Usage :
  python3 -B rounds/T25/CODE/t25_assemble.py                                # copie /tmp/t25_assemble, sans correctif
  python3 -B rounds/T25/CODE/t25_assemble.py --correctifs rounds/T25/CODE/correctifs_A.py --copie /tmp/t25_corr
  python3 -B rounds/T25/CODE/t25_assemble.py --depot    # coordinateur seulement : régénère DANS le dépôt réel
"""
from __future__ import annotations

import argparse
import collections
import contextlib
import filecmp
import functools
import importlib.util
import io
import re
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

import yaml

sys.dont_write_bytecode = True
REEL = Path('/home/claude/miha')
LIEN = '/home/claude/norah'
ICI = Path(__file__).resolve().parent
CONTROLEUR = ICI / 'controle_complet.py'
SOURCES = REEL / 'rounds/T25/data/colonnes_sources.txt'
CHAINE = ['tools/miha_t20.py', 'tools/miha_t21.py', 'rounds/T23/C/t23_c.py', 'tools/t23_phase1.py']
ESSAIS = [['tools/verif_studio.py', 'v10'],
          ['rounds/T21/A/essai_a.py'],
          ['rounds/T21/B/essai_b.py', '--avec-a'],
          ['rounds/T23/A/essai_t23a.py'],
          ['rounds/T23/B/controle_t23b.py'],
          ['rounds/T23/C/essai_t23.py', '--autotest'],
          ['rounds/T26/essai_t26.py']]   # T26 : écritures groupées (plus de ForAll qui écrit)
EXCLUS = ('.png', '.jpg', '.gif', '.pdf')


def copie_depot(source: Path, cible: Path) -> int:
    """Copie le dépôt sans images ni tmp/ ; réécrit les chemins absolus des .py et .sh. Rend le nombre de fichiers réécrits."""
    if cible.exists():
        shutil.rmtree(cible)
    cible.mkdir(parents=True)
    tmp = cible.parent / (cible.name + '.tar')

    def filtre(ti: tarfile.TarInfo) -> tarfile.TarInfo | None:
        nom = '/' + ti.name.lstrip('./') + '/'
        if ti.name.endswith(EXCLUS) or nom.startswith(('/tmp/', '/.git/')) or '/__pycache__/' in nom:
            return None
        return ti
    with tarfile.open(tmp, 'w') as t:
        t.add(str(source), arcname='.', filter=filtre)
    with tarfile.open(tmp) as t:
        t.extractall(cible, filter='data')
    tmp.unlink()
    n = 0
    for p in list(cible.rglob('*.py')) + list(cible.rglob('*.sh')):
        texte = p.read_text(encoding='utf-8', errors='surrogateescape')
        if LIEN in texte or str(REEL) in texte:
            p.write_text(texte.replace(LIEN, str(cible)).replace(str(REEL), str(cible)), encoding='utf-8', errors='surrogateescape')
            n += 1
    return n


def lance(cmd: list[str], racine: Path, journal: Path, delai: int = 900) -> tuple[int, str]:
    t0 = time.time()
    r = subprocess.run([sys.executable, '-B', *cmd], cwd=racine, capture_output=True, text=True, timeout=delai)
    journal.write_text(r.stdout + '\n--- stderr ---\n' + r.stderr, encoding='utf-8')
    fin = [x for x in (r.stdout + r.stderr).strip().splitlines() if x.strip()][-1:] or ['']
    return r.returncode, f'{time.time() - t0:5.1f} s  {fin[0][:150]}'


def assemble(racine: Path) -> Path:
    app = racine / 'rounds/T25/app_genere'
    if app.exists():
        shutil.rmtree(app)
    (app / 'screens').mkdir(parents=True)
    for f in sorted((racine / 'v10/screens').glob('*.yaml')):
        shutil.copy2(f, app / 'screens' / f.name)
    f1 = racine / 'rounds/T23/F1'
    for f in sorted((f1 / 'screens').glob('*.yaml')):
        shutil.copy2(f, app / 'screens' / f.name)
    for nom in ('App.Formulas.en.pfx', 'App.Formulas.fr.pfx'):
        shutil.copy2(f1 / nom, app / nom)
    # module Environnement (rounds/ENV/CODE/env_tdb.py) : écran Scr_EnvTdb et tuile de Scr_Pole, avant la passe finale
    s = importlib.util.spec_from_file_location('env_tdb', racine / 'rounds/ENV/CODE/env_tdb.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    (app / 'screens' / f'{m.ECRAN}.yaml').write_text(m.bloc(m.scr()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_coupe', racine / 'rounds/ENV/CODE/env_coupe.py')
    mc = importlib.util.module_from_spec(s)
    s.loader.exec_module(mc)
    (app / 'screens' / f'{mc.ECRAN}.yaml').write_text(mc.E.bloc(mc.scr()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_fiches', racine / 'rounds/ENV/CODE/env_fiches.py')
    mf = importlib.util.module_from_spec(s)
    s.loader.exec_module(mf)
    for nom, f in mf.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_props', racine / 'rounds/ENV/CODE/env_props.py')
    mr = importlib.util.module_from_spec(s)
    s.loader.exec_module(mr)
    for nom, f in mr.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_points', racine / 'rounds/ENV/CODE/env_points.py')
    mp = importlib.util.module_from_spec(s)
    s.loader.exec_module(mp)
    for nom, f in mp.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_etage', racine / 'rounds/ENV/CODE/env_etage.py')
    me = importlib.util.module_from_spec(s)
    s.loader.exec_module(me)
    for nom, f in me.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_types', racine / 'rounds/ENV/CODE/env_types.py')
    mt = importlib.util.module_from_spec(s)
    s.loader.exec_module(mt)
    for nom, f in mt.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_circuits', racine / 'rounds/ENV/CODE/env_circuits.py')
    mc = importlib.util.module_from_spec(s)
    s.loader.exec_module(mc)
    for nom, f in mc.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_histo', racine / 'rounds/ENV/CODE/env_histo.py')
    mh = importlib.util.module_from_spec(s)
    s.loader.exec_module(mh)
    for nom, f in mh.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    s = importlib.util.spec_from_file_location('env_qualite', racine / 'rounds/ENV/CODE/env_qualite.py')
    mq = importlib.util.module_from_spec(s)
    s.loader.exec_module(mq)
    for nom, f in mq.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    # Sécurité incendie, lot INC-1, table B : Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee (avant la passe finale)
    s = importlib.util.spec_from_file_location('inc_b', racine / 'rounds/INC/CODE/B/inc_b.py')
    mb = importlib.util.module_from_spec(s)
    s.loader.exec_module(mb)
    for nom, f in mb.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mb.E.bloc(f()), encoding='utf-8')
    pole = app / 'screens' / 'Scr_Pole.yaml'
    pole.write_text(m.pole(pole.read_text(encoding='utf-8'))[0], encoding='utf-8')
    # lot 1 navigation (tests du 12/12/2026, S01) : choix du site et coupe des Locaux mènent à l'Environnement en métier Environnement
    for nom, fn in (('Scr_Site', m.site), ('Scr_Coupe', m.coupe_locaux), ('Scr_Pole', lambda y: m.aller_texte(y, 'pol'))):
        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    # Sécurité incendie, lot INC-1, table A (rounds/INC/CODE/A/inc_a.py) : App.Formulas (MenuMetiers, emblème et icône flamme, bloc INC),
    # Scr_Pole et Scr_Site en métier « incendie », écran Scr_IncCoupe ; avant la passe finale, comme l'Environnement
    s = importlib.util.spec_from_file_location('inc_a', racine / 'rounds/INC/CODE/A/inc_a.py')
    mi = importlib.util.module_from_spec(s)
    s.loader.exec_module(mi)
    (app / 'screens' / f'{mi.ECRAN}.yaml').write_text(mi.scr(), encoding='utf-8')
    for nom, fn in (('Scr_Pole', mi.pole), ('Scr_Site', mi.site), ('Scr_Garde', mi.garde)):
        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    en = (app / 'App.Formulas.en.pfx').read_text(encoding='utf-8')
    assert mi.to_fr(en) == (app / 'App.Formulas.fr.pfx').read_text(encoding='utf-8'), 'App.Formulas.fr.pfx ne suit plus .en.pfx'
    en = mi.formules(en)
    # Sécurité incendie, lot INC-2 (rounds/INC/CODE/C/inc_fiche.py) : code proposé, contrôle du code et des dates
    s = importlib.util.spec_from_file_location('inc_fiche', racine / 'rounds/INC/CODE/C/inc_fiche.py')
    mfi = importlib.util.module_from_spec(s)
    s.loader.exec_module(mfi)
    en = mfi.formules(en)
    # Sécurité incendie, lot HYD-1 (rounds/HYD/CODE/hyd.py) : couche Hydrants (formules, écrans Scr_HydAbords et Scr_HydFiche,
    # textes des écrans communs en couche hyd)
    sys.path.insert(0, str(racine / 'rounds/INC/CODE/A'))
    sys.modules.setdefault('inc_a', mi)
    s = importlib.util.spec_from_file_location('hyd', racine / 'rounds/HYD/CODE/hyd.py')
    mh = importlib.util.module_from_spec(s)
    s.loader.exec_module(mh)
    en = mh.formules(en)
    for nom, f in mh.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mh.E.bloc(f()), encoding='utf-8')
    print('HYD-1 : littéraux passés en couche hyd :', mh.ecrans_communs(str(app)))
    (app / 'App.Formulas.en.pfx').write_text(en, encoding='utf-8')
    (app / 'App.Formulas.fr.pfx').write_text(mi.to_fr(en), encoding='utf-8')
    # Sécurité incendie, table B (rounds/INC/CODE/B/PATCH.md §2, arbitrage 7) : « Sécurité incendie » du rail ouvre Scr_IncAccueil
    for p in sorted((app / 'screens').glob('*.yaml')):
        if p.stem not in mb.ECRANS and p.stem not in mh.ECRANS:
            p.write_text(mb.rail_vers_accueil(p.read_text(encoding='utf-8'))[0], encoding='utf-8')
    return app


# ------------------------------------------------------------------------------------------------ passe finale (recette T25)
# Recette d'accessibilité retenue par le coordinateur (rounds/T25/COORD/ESSAIS_STUDIO.md, essais Studio de gar_lblTitre,
# gar_imgGarde et pol_galPoles), appliquée au YAML assemblé : on insère ou remplace des LIGNES de propriétés, sans
# reformater le reste (le YAML produit reste comparable ligne à ligne avec celui de la chaîne).
#   - contrôle Visible = false en dur, hors galerie : rien, sauf Label : TabIndex 0 et cadre de focus 2 (Studio le compte) ;
#   - déclencheur caché (Label 1 x 1, Text vide, OnSelect) : retiré s'il n'est jamais appelé par Select(), sinon Visible = false,
#     TabIndex 0 et cadre de focus 2 (DisplayMode inchangé : Select() doit rester possible) ;
#   - TabIndex > 0 : 0 (conseil « ordre ») ;
#   - galerie : TabIndex 0 si absent ou négatif ;
#   - Label, Rectangle, Image interactifs (OnSelect non trivial) : TabIndex 0 si absent ou négatif,
#     FocusedBorderThickness 2 si absent ou 0 (+ FocusedBorderColor gPal.Focus, celle des boutons, si absente) ;
#   - Label statique avec Tooltip : TabIndex 0, FocusedBorderThickness 2 (+ FocusedBorderColor), reste actif ;
#   - Label, Rectangle, Image statiques : TabIndex 0, DisplayMode Disabled, couleurs désactivées = couleurs normales
#     (DisabledColor pour Label, DisabledFill ; DisabledBorderColor seulement si bordure et hors Rectangle),
#     FocusedBorderThickness 2 si absent ou 0, étiquette " " pour Rectangle et Image sans étiquette ;
#   - étiquette « ThisItem.x » (vide dans le modèle) : Coalesce(ThisItem.x, " ").
TRIVIAUX = ('', '=false', '=', '=""')
FOCUS = '=gPal.Focus'


def _nb(v: str | None) -> float | None:
    try:
        return float(str(v).strip().lstrip('='))
    except (TypeError, ValueError):
        return None


def _absent_ou_negatif(v: str | None) -> bool:
    return v is None or (_nb(v) is not None and _nb(v) < 0)


@functools.lru_cache(maxsize=1)
def _controleur():
    """Le contrôleur du dossier (même règle « étiquette peut être vide » que la barrière)."""
    s = importlib.util.spec_from_file_location('controle_complet', CONTROLEUR)
    m = importlib.util.module_from_spec(s)
    sys.modules['controle_complet'] = m
    s.loader.exec_module(m)
    return m


def _al_corrige(al: str | None) -> str | None:
    """Étiquette accessible corrigée si elle est (ou peut être) vide au sens de Studio (règle S01 du contrôleur :
    absente, "", ThisItem.x, If de tête avec un résultat "") ; None si elle convient. On ne réécrit pas la formule :
    on l'enveloppe dans Coalesce(..., " ") (Coalesce traite "" comme vide)."""
    if al is None or al.strip() in ('=""', '='):
        return '=" "'
    if not _controleur().Controleur._peut_etre_vide(al.strip()):
        return None
    return f'=Coalesce({al.strip()[1:].strip()}, " ")'


def _lignes_prop(ind: str, prop: str, val: str) -> list[str]:
    if ': ' in val or ' #' in val or val.rstrip().endswith(':') or '"' in val[:1]:
        return [f'{ind}{prop}: |-', f'{ind}  {val}']
    return [f'{ind}{prop}: {val}']


def _fin_bloc(lignes: list[str], debut: int, col: int) -> int:
    """Première ligne après debut dont l'indentation est <= col (lignes vides ignorées)."""
    i = debut + 1
    while i < len(lignes) and not (lignes[i].strip() and len(lignes[i]) - len(lignes[i].lstrip(' ')) <= col):
        i += 1
    return i


def passe_ecran(texte: str, selects: set[str], journal: collections.Counter, detail: list[str], fichier: str,
                dm_strict: bool = False) -> str:
    lignes = texte.split('\n')
    edits: list[tuple[int, int, list[str]]] = []   # (début, fin exclue, nouvelles lignes), 0-based

    def mp(n) -> dict:
        return {k.value: (k, v) for k, v in n.value} if isinstance(n, yaml.MappingNode) else {}

    def controles(seq, dans_galerie: bool):
        if not isinstance(seq, yaml.SequenceNode):
            return
        for item in seq.value:
            for nom, (kn, vn) in mp(item).items():
                d = mp(vn)
                typ = str(d['Control'][1].value) if 'Control' in d else ''
                yield item, kn, nom, typ, d, dans_galerie
                yield from controles(d.get('Children', (None, None))[1], dans_galerie or typ.startswith('Gallery'))

    def poser(d: dict, kn, a: dict[str, str]) -> None:
        pk, pv = d.get('Properties', (None, None))
        if pk is None:
            raise ValueError(f'{fichier}:{kn.start_mark.line + 1} {kn.value} : contrôle sans Properties')
        props = mp(pv)
        ind = ' ' * (pk.start_mark.column + 2)
        ajouts: list[str] = []
        for prop, val in a.items():
            if prop in props:
                k = props[prop][0]
                edits.append((k.start_mark.line, _fin_bloc(lignes, k.start_mark.line, k.start_mark.column),
                              _lignes_prop(ind, prop, val)))
            else:
                ajouts += _lignes_prop(ind, prop, val)
        if ajouts:
            edits.append((pk.start_mark.line + 1, pk.start_mark.line + 1, ajouts))

    racine = yaml.compose(texte)
    for _, (_, ve) in mp(mp(racine)['Screens'][1]).items():
        for item, kn, nom, typ, d, gal in controles(mp(ve).get('Children', (None, None))[1], False):
            pv = d.get('Properties', (None, None))[1]
            props = {k: str(v.value).strip() for k, (_, v) in mp(pv).items()}
            fam = typ.split('@')[0]
            # AP-4 (accord d'Anand, 10/12 « corrige tout ») : texte orange des étiquettes en jeton ChaudTexte (contraste en clair) ;
            # traits, fonds et marqueurs gardent Chaud
            if fam == 'Label':
                ch = {k: re.sub(r'\bgPal\.Chaud\b', 'gPal.ChaudTexte', props[k]) for k in ('Color', 'HoverColor', 'PressedColor')
                      if k in props and re.search(r'\bgPal\.Chaud\b', props[k])}
                if ch:
                    poser(d, kn, ch)
                    journal['Label : texte orange en ChaudTexte (AP-4)'] += 1
            if props.get('Visible') == '=false' and not gal:
                # Label caché (déclencheur ou étiquette de calcul) : Studio le compte quand même (taquet manquant, focus non
                # visible ; vérificateur du 10/12, 9 contrôles) : TabIndex 0 et cadre 2, sans toucher DisplayMode (Select).
                if fam == 'Label':
                    a = {}
                    if _absent_ou_negatif(props.get('TabIndex')):
                        a['TabIndex'] = '=0'
                    if props.get('FocusedBorderThickness') is None or _nb(props.get('FocusedBorderThickness')) == 0:
                        a['FocusedBorderThickness'] = '=2'
                    if a:
                        poser(d, kn, a)
                        journal['Label caché : TabIndex 0, cadre de focus 2'] += 1
                        detail.append(f'{fichier} {nom} : Label caché, TabIndex 0 et cadre 2')
                        continue
                journal['rien : Visible = false en dur'] += 1
                continue
            dm = props.get('DisplayMode')
            # consigne du coordinateur (tour 3) : ne pas toucher un contrôle dont DisplayMode est déjà posé. Exception :
            # DisplayMode.View littéral sur un contrôle statique, cas essayé par le coordinateur (gar_imgGarde : View -> Disabled,
            # alertes disparues, rendu identique) ; --displaymode-strict ne fait pas d'exception.
            if dm is not None and (dm_strict or dm != '=DisplayMode.View' or props.get('OnSelect', '') not in TRIVIAUX):
                journal['rien : DisplayMode déjà posé'] += 1
                detail.append(f'{fichier} {nom} : non touché (DisplayMode {dm[:40]})')
                continue
            ti = props.get('TabIndex')
            fbt = props.get('FocusedBorderThickness')
            interactif = props.get('OnSelect', '') not in TRIVIAUX
            a: dict[str, str] = {}
            if fam == 'Label' and interactif and props.get('Text') in ('=""', None) and _nb(props.get('Width')) == 1 \
                    and _nb(props.get('Height')) == 1:
                if nom in selects:
                    a['Visible'] = '=false'
                    if _absent_ou_negatif(ti):
                        a['TabIndex'] = '=0'
                    if fbt is None or _nb(fbt) == 0:
                        a['FocusedBorderThickness'] = '=2'
                    journal['déclencheur caché appelé par Select : Visible = false'] += 1
                    detail.append(f'{fichier} {nom} : Visible = false')
                else:
                    dc = item.start_mark.column - 2
                    edits.append((item.start_mark.line, _fin_bloc(lignes, item.start_mark.line, dc), []))
                    journal['déclencheur caché jamais appelé : retiré'] += 1
                    detail.append(f'{fichier} {nom} : retiré (aucun Select)')
                    continue
            elif ti is not None and _nb(ti) is not None and _nb(ti) > 0:
                a['TabIndex'] = '=0'
                journal['TabIndex > 0 -> 0'] += 1
                detail.append(f'{fichier} {nom} : TabIndex {ti} -> 0')
            if fam == 'Gallery':
                if _absent_ou_negatif(ti):
                    a['TabIndex'] = '=0'
                    journal['galerie : TabIndex 0'] += 1
            elif fam in ('Classic/TextInput', 'Classic/DropDown'):
                if ti is not None and _nb(ti) is not None and _nb(ti) < 0:
                    a['TabIndex'] = '=0'
                al = _al_corrige(props.get('AccessibleLabel'))
                if al and 'AccessibleLabel' in props:
                    a['AccessibleLabel'] = al
                    journal['saisie : étiquette vide possible, corrigée'] += 1
                elif al:
                    journal['saisie sans étiquette (non corrigé, à écrire à la main)'] += 1
                    detail.append(f'{fichier} {nom} : saisie sans étiquette')
            elif fam in ('Label', 'Rectangle', 'Image') and 'Visible' not in a:
                if interactif or 'Tooltip' in props:
                    if _absent_ou_negatif(ti):
                        a['TabIndex'] = '=0'
                        journal[f'{fam} actif : TabIndex 0'] += 1
                        if ti is not None:
                            detail.append(f'{fichier} {nom} : TabIndex {ti} -> 0 (nouvel arrêt de tabulation)')
                    if fbt is None or _nb(fbt) == 0:
                        a['FocusedBorderThickness'] = '=2'
                        if 'FocusedBorderColor' not in props:
                            a['FocusedBorderColor'] = FOCUS
                        journal[f'{fam} actif : cadre de focus 2'] += 1
                    if not interactif:
                        journal[f'{fam} statique avec info-bulle : reste actif (arrêt de tabulation)'] += 1
                else:
                    if _absent_ou_negatif(ti):
                        a['TabIndex'] = '=0'
                    a['DisplayMode'] = '=DisplayMode.Disabled'
                    if fam == 'Label':
                        a['DisabledColor'] = '=Self.Color'
                    a['DisabledFill'] = '=Self.Fill'
                    # DisabledBorderColor : seulement s'il y a une bordure, et jamais sur Rectangle (les formes n'ont pas les
                    # couleurs de bordure par état : HoverBorderColor y est refusé au collage, PA2108, tools/miha.py:13) ;
                    # aucun Label ni Image statique n'a de bordure aujourd'hui : la propriété n'est donc pas émise.
                    if fam != 'Rectangle' and _nb(props.get('BorderThickness')) not in (None, 0):
                        a['DisabledBorderColor'] = '=Self.BorderColor'
                    if fbt is None or _nb(fbt) == 0:
                        a['FocusedBorderThickness'] = '=2'
                    journal[f'{fam} statique : désactivé, couleurs inchangées'] += 1
                if fam in ('Rectangle', 'Image'):
                    al = _al_corrige(props.get('AccessibleLabel'))
                    if al and 'Tooltip' in props and props.get('AccessibleLabel') is None:
                        a['AccessibleLabel'] = '=Self.Tooltip'
                    elif al and not interactif:
                        a['AccessibleLabel'] = al
                    elif al:
                        journal[f'{fam} actif sans étiquette (non corrigé, à écrire à la main)'] += 1
                        detail.append(f'{fichier} {nom} : {fam} actif sans étiquette utile')
            if a:
                poser(d, kn, a)
    for debut, fin, nouv in sorted(edits, key=lambda e: (e[0], e[1]), reverse=True):
        lignes[debut:fin] = nouv
    return '\n'.join(lignes)


# 24 « Les lignes récupérées… » (rôle SP, rounds/T25/SP/passe_finale_sp.py) : ClearCollect(col, 'Liste') d'un écran devient
# ClearCollect(col, Filter('Liste', StartsWith(Title, ""))) ; essai E-SP4 du coordinateur : mêmes comptes sur les 9 listes
# (8, 108, 402, 2, 2, 2, 70, 130, 68) ; consigne d'Anand : StartsWith partout. Appliqué AVANT la recette (les comptes de SP
# incluent les déclencheurs morts que la recette retire).
SP_LECTURES = REEL / 'rounds/T25/SP/passe_finale_sp.py'


def lectures_sp(app: Path) -> list[str]:
    s = importlib.util.spec_from_file_location('passe_finale_sp', SP_LECTURES)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    m.LECTURES = {k: (m.TITRE, n) for k, (_, n) in m.LECTURES.items()}
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        m.main(str(app))
    return sortie.getvalue().splitlines()


def passe_finale(app: Path, dm_strict: bool = False) -> tuple[collections.Counter, list[str]]:
    journal: collections.Counter = collections.Counter()
    detail: list[str] = []
    tout = '\n'.join(p.read_text(encoding='utf-8') for p in sorted(app.rglob('*')) if p.suffix in ('.yaml', '.pfx'))
    selects = set(re.findall(r'\bSelect\(\s*(\w+)\s*\)', tout))
    for p in sorted((app / 'screens').glob('*.yaml')):
        avant = p.read_text(encoding='utf-8')
        neuf = passe_ecran(avant, selects, journal, detail, p.name, dm_strict)
        if yaml.safe_load(neuf) is None:
            raise ValueError(f'{p.name} : YAML vide après la passe finale')
        p.write_text(neuf, encoding='utf-8')
    return journal, detail


def compare(app: Path, reference: Path) -> list[str]:
    ecarts = []
    for rel in sorted({p.relative_to(app).as_posix() for p in app.rglob('*') if p.is_file()} |
                      {p.relative_to(reference).as_posix() for p in reference.rglob('*') if p.is_file()}):
        a, b = app / rel, reference / rel
        if not a.exists() or not b.exists():
            ecarts.append(f'{rel} : présent d\'un seul côté')
        elif not filecmp.cmp(a, b, shallow=False):
            ecarts.append(f'{rel} : différent')
    return ecarts


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--copie', type=Path, default=Path('/tmp/t25_assemble'))
    ap.add_argument('--depuis', type=Path, default=REEL, help='dépôt à copier (par défaut le dépôt réel, en lecture)')
    ap.add_argument('--correctifs', type=Path, help='script Python : applique(racine) -> list[str]')
    ap.add_argument('--reference', type=Path, default=REEL / 'rounds/T25/app')
    ap.add_argument('--sans-essais', action='store_true')
    ap.add_argument('--sans-passe-finale', action='store_true', help='appli telle que la chaîne la produit')
    ap.add_argument('--sans-lectures-sp', action='store_true', help='passe finale sans les 24 lectures de SP')
    ap.add_argument('--displaymode-strict', action='store_true', help='ne toucher aucun contrôle dont DisplayMode est posé')
    ap.add_argument('--depot', action='store_true', help='travailler DANS le dépôt réel (coordinateur seulement)')
    a = ap.parse_args(argv)
    if a.depot:
        racine = REEL
        print('ATTENTION : régénération dans le dépôt réel', racine)
    else:
        if not str(a.copie.resolve()).startswith('/tmp/'):
            print('refus : la copie doit être sous /tmp', file=sys.stderr)
            return 2
        racine = a.copie.resolve()
        n = copie_depot(a.depuis.resolve(), racine)
        print(f'1. copie de {a.depuis} dans {racine} ; chemins réécrits dans {n} fichiers')
    journaux = racine / 'rounds/T25/journaux_assemble'
    journaux.mkdir(parents=True, exist_ok=True)
    if a.correctifs:
        if a.depot:
            print('refus : --correctifs seulement sur une copie (les correctifs retenus s\'appliquent à la main, revus)')
            return 2
        s = importlib.util.spec_from_file_location('correctifs', a.correctifs)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        print('2. correctifs :', a.correctifs)
        for ligne in m.applique(racine):
            print('   ', ligne)
    else:
        print('2. aucun correctif')
    ok = True
    print('3. régénération de la chaîne')
    for cmd in CHAINE:
        code, fin = lance([cmd], racine, journaux / (Path(cmd).stem + '.log'))
        print(f'   {"ok " if code == 0 else "KO "} {cmd:28} {fin}')
        if code != 0:
            print('   arrêt : la chaîne ne tourne pas (journal dans', journaux, ')')
            return 1
    app = assemble(racine)
    print(f'4. appli assemblée : {app} ({len(list((app / "screens").glob("*.yaml")))} écrans)')
    ecarts = compare(app, a.reference)
    print(f'5. comparaison à {a.reference} :', 'identique' if not ecarts else f'{len(ecarts)} fichier(s) différent(s)')
    for e in ecarts:
        print('   ', e)
    if not a.sans_passe_finale:
        if not a.sans_lectures_sp:
            lignes = lectures_sp(app)
            print(f'5a. lectures entières (SP) : {len(lignes)} formes remplacées')
            for x in lignes:
                print('    ', x)
        journal, detail = passe_finale(app, a.displaymode_strict)
        print(f'5b. passe finale (recette T25) : {sum(journal.values())} actions (un contrôle peut en compter deux)')
        for k, v in sorted(journal.items()):
            print(f'    {v:5}  {k}')
        (journaux / 'passe_finale.txt').write_text('\n'.join(detail) + '\n', encoding='utf-8')
        print(f'    détail ({len(detail)} lignes) : {journaux / "passe_finale.txt"}')
    else:
        print('5b. passe finale : non (--sans-passe-finale)')
    rapport = racine / 'rounds/T25/rapport_genere.txt'
    code, fin = lance([str(CONTROLEUR), '--app', str(app), '--sources', str(SOURCES), '--sortie', str(rapport)], racine,
                      journaux / 'controle_complet.log')
    print(f'6. barrière (controle_complet) : {"OK" if code == 0 else "KO"} ; rapport {rapport}')
    print('   ' + '\n   '.join((journaux / 'controle_complet.log').read_text(encoding='utf-8').split('--- stderr')[0].strip().splitlines()))
    ok &= code == 0
    fichiers = [str(f) for f in sorted((app / 'screens').glob('*.yaml'))] + [str(app / 'App.Formulas.en.pfx')]
    code, fin = lance(['tools/verif_studio.py', *fichiers], racine, journaux / 'verif_studio_app.log')
    print(f'6b. verif_studio sur l\'appli assemblée : {"OK" if code == 0 else "KO"}  {fin}')
    ok &= code == 0
    if not a.sans_essais:
        print('7. essais existants')
        for cmd in ESSAIS:
            code, fin = lance(cmd, racine, journaux / (Path(cmd[0]).stem + '.log'))
            print(f'   {"ok " if code == 0 else "KO "} {" ".join(cmd):40} {fin}')
            ok &= code == 0
    print('Résultat :', 'OK' if ok else 'KO')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
