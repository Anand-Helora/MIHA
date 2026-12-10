"""T25, rôle CODE, tour 2 : correctifs de la liste A appliqués aux GÉNÉRATEURS d'une copie du dépôt (jamais au dépôt réel,
jamais au YAML produit). Chargé par t25_assemble.py --correctifs ; chaque remplacement est exact et compté (assert).

Chaque entrée : (code, fichier relatif, texte avant, texte après, nombre d'occurrences attendu).
Les textes « avant » sont relevés dans le dépôt du 10/12 ~11 h (même contenu que la chaîne qui reproduit rounds/T25/app/).
"""
from __future__ import annotations

from pathlib import Path

REMPLACEMENTS = [
    # CODE-A1 : prédicat littéral (Studio : « Ce prédicat est une valeur littérale… », App.Formulas, 1 avertissement)
    ('A1', 'rounds/T21/F/t21_a.py', 'Filter(colProj, false)', 'FirstN(colProj, 0)', 1),
    # CODE-A2 : AllItemsCount (Studio performances : 16)
    ('A2', 'tools/miha_t12.py', 'CountRows(cou_galCarte.AllItems)', 'cou_galCarte.AllItemsCount', 1),
    ('A2', 'tools/miha_t12.py', 'CountRows({P}_galServices.AllItems)', '{P}_galServices.AllItemsCount', 1),
    ('A2', 'rounds/T23/B/t23_b.py', 'CountRows({P}_galSites.AllItems)', '{P}_galSites.AllItemsCount', 1),
    ('A2', 'rounds/T23/B/t23_b.py', 'CountRows({P}_galCor.AllItems)', '{P}_galCor.AllItemsCount', 1),
    ('A2', 'rounds/T23/B/t23_b.py', 'CountRows({P}_galRE.AllItems)', '{P}_galRE.AllItemsCount', 1),
    ('A2', 'rounds/T21/F/t21_b.py', "'CountRows(' + f'{P}_galPerim.AllItems) * 30 + 8'", "f'{P}_galPerim.AllItemsCount * 30 + 8'", 1),
    ('A2', 'rounds/T21/F/t21_b.py', 'CountRows({P}_galProjets.AllItems)', '{P}_galProjets.AllItemsCount', 1),
    # CODE-A3 (= PA-20) : leçon 6, variables de contexte de Scr_ProjMaj posées sur l'écran
    ('A3', 'rounds/T21/F/t21_a.py',
     "f'locMajMsg: \"\", locMajErr: false, locMajFichier: \"\", locMajDateF: \"\", locMajEtape: \"\", locMajLe: {QJ}.Le}})',",
     "f'locMajMsg: \"\", locMajErr: false, locMajFichier: \"\", locMajDateF: \"\", locMajEtape: \"\", locMajLe: {QJ}.Le, '\n"
     "                      f'locMajMode: Coalesce(locMajMode, \"maj\"), locMajProjet: Coalesce(locMajProjet, \"\"), "
     "locMajRetour: Coalesce(locMajRetour, \"\")}})',", 1),
    # CODE-A5 : variables posées jamais lues, sans rôle (Studio « Variable non utilisée ») ; gMs* et gEtageOk gardés
    ('A5', 'tools/miha_t12.py', 'Set(gPal, PalSombre); Set(gAnim, true); If(IsBlank(gNav.Metier)', 'Set(gPal, PalSombre); If(IsBlank(gNav.Metier)', 1),
    ('A5', 'tools/miha_t12.py', 'Set(gPal, PalSombre); Set(gAnim, true); Set(gRail, false); Set(gNav, NavVide())',
     'Set(gPal, PalSombre); Set(gRail, false); Set(gNav, NavVide())', 1),
    ('A5', 'rounds/T21/F/t21_a.py', "Set(gProjExportErreur, FirstError.Message); false); '\n    'Set(gProjExportLu, Now())};')",
     "Set(gProjExportErreur, FirstError.Message); false)};')", 1),
    ('A5', 'rounds/T21/F/t21_a.py', "'gProjExportErreur', 'gProjExportLu', 'gProjJournalLibre')", "'gProjExportErreur', 'gProjJournalLibre')", 1),
    # SP-1 : « vide » sur Extraction ou Pulsion (Oui/Non) n'écrit plus « Non »
    ('SP-1', 'rounds/T13/A/a_t13.py', "'bool': 'd.Apres = \"Oui\"'}", "'bool': 'If(IsBlank(d.Apres), Blank(), d.Apres = \"Oui\")'}", 1),
    # SP-6 = PA-13 : liste « Dossier » limitée aux projets
    ('SP-6', 'tools/miha_t12.py', "\"=ForAll(Sort('Liste des projets', Title, SortOrder.Descending), ",
     "\"=ForAll(Sort(Filter('Liste des projets', 'Nature de ligne'.Value = \\\"Projet\\\"), Title, SortOrder.Descending), ", 1),
    # PA-7 : la garde reste au retour par la marque
    ('PA-7', 'tools/miha_t12.py', 'If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))\')',
     'If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))\')', 1),
    # PA-8 : leçon 12 (lignes vides de l'Ungroup)
    ('PA-8', 'rounds/T13/B/t13b.py', "        'Ungroup(Table('\n", "        'Ungroup(Filter(Table('\n", 1),
    ('PA-8', 'rounds/T13/B/t13b.py', "        '), r))))')\n", "        '), !IsEmpty(r)), r))))')\n", 1),
    ('PA-8', 'rounds/T16/F/t16.py', "an_items = ('=Ungroup(Table({r: Table({k: \"\", L: \"Toutes\"})}, '",
     "an_items = ('=Ungroup(Filter(Table({r: Table({k: \"\", L: \"Toutes\"})}, '", 1),
    ('PA-8', 'rounds/T16/F/t16.py', "SortOrder.Descending) As a, {k: a.Value, L: a.Value & \" · \" & CountIf(colHist, An = a.Value)})}), r)')",
     "SortOrder.Descending) As a, {k: a.Value, L: a.Value & \" · \" & CountIf(colHist, An = a.Value)})}), !IsEmpty(r)), r)')", 1),
]

# CODE-A4 : rail des 3 écrans de F1 ramené à 8 entrées x 48 = 384 (ajouté à la fin de tools/t23_phase1.py)
RAIL_384 = '''
# T25 (CODE-A4) : MenuMetiers n'a plus « tdblocaux » (8 entrées) : rail de 8 x 48 = 384 sur les écrans pris dans T23/C/sortie,
# où rounds/T23/B/t23_b.py l'avait porté à 432 pour 9 entrées. Seule la hauteur propre des deux galeries change.
def rail_384(nom, pre):
    p = f'{D}/screens/{nom}.yaml'
    t = open(p, encoding='utf-8').read()
    for g in (f'{pre}_galRail', f'{pre}_galRailOuvert'):
        i = t.index(f'      - {g}:\\n')
        k = t.index('Children:', i)
        assert t.count('Height: =432', i, k) == 1, (nom, g)
        t = t[:i] + t[i:k].replace('Height: =432', 'Height: =384') + t[k:]
    open(p, 'w', encoding='utf-8').write(t)
for nom, pre in (('Scr_Pole', 'pol'), ('Scr_Coupe', 'cou'), ('Scr_LocauxTB', 'ltb')):
    rail_384(nom, pre)
print('rail ramené à 384 sur Scr_Pole, Scr_Coupe, Scr_LocauxTB')
'''


def applique(racine: Path) -> list[str]:
    compte = []
    for code, rel, avant, apres, n in REMPLACEMENTS:
        p = racine / rel
        t = p.read_text(encoding='utf-8')
        c = t.count(avant)
        assert c == n, f'{code} {rel} : {c} occurrence(s) au lieu de {n} : {avant[:80]!r}'
        p.write_text(t.replace(avant, apres), encoding='utf-8')
        compte.append(f'{code:5} {rel} : 1 remplacement' + ('' if n == 1 else f' x{n}'))
    p = racine / 'tools/t23_phase1.py'
    t = p.read_text(encoding='utf-8')
    assert 'rail_384' not in t
    p.write_text(t + RAIL_384, encoding='utf-8')
    compte.append('A4    tools/t23_phase1.py : rail_384() ajouté en fin de script')
    return compte
