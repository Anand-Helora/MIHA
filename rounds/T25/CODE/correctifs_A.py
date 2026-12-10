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
    # (liste GLOBAUX : A5 retire gProjExportLu, A6g ajoute gProjOuvreId ; un seul remplacement pour rester exact sur le dépôt)
    ('A5', 'rounds/T21/F/t21_a.py', "'gProjExportErreur', 'gProjExportLu', 'gProjJournalLibre')",
     "'gProjExportErreur', 'gProjJournalLibre', 'gProjOuvreId')", 1),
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

REMPLACEMENTS += [
    # CODE-A6 : délégation (Studio « Formules » 65 -> 0 d'après la règle calée P09). Principe : aucune LookUp sur une liste
    # écrite dans un With ou un ForAll ; à la place, un Filter simple (StartsWith sur Title indexé, ou ID =) rangé dans une
    # variable, puis LookUp dans la variable ; aucun nom local (With, As, paramètre d'UDF) dans un Sort(Filter(liste, …)).
    # (a) index de recherche (rel_btnEcrire, uti_btnGo) : lignes de l'étage lues une fois par StartsWith(Title, f)
    ('A6a', 'tools/miha_t12.py', """cle = f'{IDX}, Title = f && Nature = "{nature}" && Valeur = '""",
     """cle = f'gIdxLignes, Title = f && Nature = "{nature}" && Lower(Valeur) = '""", 1),
    ('A6a', 'tools/miha_t12.py', 'LookUp({cle}Trim({av}))', 'LookUp({cle}Lower(Trim({av})))', 1),
    ('A6a', 'tools/miha_t12.py', 'LookUp({cle}Trim({ap}))', 'LookUp({cle}Lower(Trim({ap})))', 1),
    ('A6a', 'tools/miha_t12.py',
     """- 1)}}, With({{p: Split(f, "/"), lot: Coalesce(LookUp({IDX}, Title = f).Lot, 1)}}, '""",
     """- 1)}}, Set(gIdxLignes, Filter({IDX}, StartsWith(Title, f))); With({{p: Split(f, "/"), lot: Coalesce(LookUp(gIdxLignes, Title = f).Lot, 1)}}, '""",
     1),
    # (a) fiche relue avant écriture (rel_btnEcrire) : LookUp hors du With
    ('A6b', 'rounds/T13/A/a_t13.py',
     "\"With({frais: LookUp('HEL-ISE', ID = gLocalID), lot: ",
     "\"Set(gIseFrais, LookUp('HEL-ISE', ID = gLocalID)); With({frais: gIseFrais, lot: ", 1),
    # (a) changement d'utilisation (uti_btnGo) : locaux de l'étage relus une fois (StartsWith), plus de LookUp dans le ForAll
    ('A6c', 'tools/miha_t12.py',
     "\"ForAll(colUtilApres As u, With({r: IfError(Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), "
     "{'Nom local': u.NomApres, Service: u.ServApres}), Blank())}, \"",
     "\"Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, Coalesce(gEtageVu, \\\"?\\\")))); ForAll(colUtilApres As u, With({r: If(IsBlank(LookUp(gIseUti, ID = u.ID)), "
     "Blank(), IfError(Patch('HEL-ISE', LookUp(gIseUti, ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres}), Blank()))}, \"", 1),
    # (a) réglage relu avant écriture (prm_btnEnregistrer) ; projet relu avant écriture (pmj_btnEnregistrer)
    ('A6d', 'rounds/T20/F/t20.py', "f'IfError(With({{f: LookUp({LISTE}, ID = r.Id)}}, '",
     "f'IfError(Set(gPrmFrais, Filter({LISTE}, ID = r.Id)); With({{f: First(gPrmFrais)}}, '", 1),
    ('A6e', 'rounds/T21/F/t21_a.py', "'IfError(With({f: LookUp(‹LP›, ID = b.ID)}, If(IsBlank(f), ",
     "'IfError(Set(gPmjFrais, Filter(‹LP›, ID = b.ID)); With({f: First(gPmjFrais)}, If(IsBlank(f), ", 1),
    # (b) historique de l'étage : StartsWith sur une variable globale, plus sur le nom local k
    ('A6f', 'rounds/T15/F/t15.py', "Concurrent(' + lire_j('k') + ', ' + lire_d('k') + ')",
     "Concurrent(' + lire_j('gEtageVu') + ', ' + lire_d('gEtageVu') + ')", 1),
    ('A6f', 'rounds/T15/F/t15.py', 'If(gHistLire, {lire_j("k")}), If(gHistLire, {lire_d("k")})',
     'If(gHistLire, {lire_j("gCleEtage")}), If(gHistLire, {lire_d("gCleEtage")})', 1),
    # (c)(d) ProjOuvrir : le paramètre passe par une globale avant les deux Filter
    ('A6g', 'rounds/T21/F/t21_a.py', "'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, \"\"); '",
     "'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, \"\"); Set(gProjOuvreId, idSp); '", 1),
    ('A6g', 'rounds/T21/F/t21_a.py', 'Filter(‹LJ›, Projet.Id = idSp)', 'Filter(‹LJ›, Projet.Id = gProjOuvreId)', 1),
    ('A6g', 'rounds/T21/F/t21_a.py', 'Filter(‹BX›, Projet.Id = idSp)', 'Filter(‹BX›, Projet.Id = gProjOuvreId)', 1),
    # CODE-A7 : entrées de texte inefficaces (6 montants et dates de Scr_ProjMaj) : DelayOutput vrai
    ('A7', 'rounds/T21/F/t21_a.py',
     "PaddingRight='=10', BorderColor=f'=If(ProjEtatSaisie(Self.Text, \"{typ}\") = \"illisible\", gPal.Danger, {BORD_CHAMP})'))",
     "PaddingRight='=10', DelayOutput='=true', BorderColor=f'=If(ProjEtatSaisie(Self.Text, \"{typ}\") = \"illisible\", gPal.Danger, {BORD_CHAMP})'))",
     1),
    # CODE-A8 (= AP-6) : plus de TabIndex > 0 (Studio, conseil « ordre des éléments » : 16)
    ('A8', 'rounds/T21/F/t21_a.py',
     "    for nom, c in _tous(ch):\n        if nom[len(Q) + 1:] in ORDRE_TAB:\n"
     "            c['Properties']['TabIndex'] = f'={ORDRE_TAB.index(nom[len(Q) + 1:]) + 1}'\n",
     "    # T25 : plus de TabIndex > 0 (Studio, « Vérifier l'ordre des éléments ») : l'ordre suit la position à l'écran\n", 1),
    # CODE-A9 : variables posées jamais lues : mesures lues par Trace (moniteur), gEtageOk remplacé par le booléen qu'il portait,
    # gProjJustifPartiel affiché comme gProjJournalPartiel
    ('A9', 'tools/miha_t12.py', "'Set(gMsCharge, DateDiff(gT0, Now(), TimeUnit.Milliseconds))')",
     "'Set(gMsCharge, DateDiff(gT0, Now(), TimeUnit.Milliseconds)); "
     "Trace(\"MIHA mesure : chargement de la garde\", TraceSeverity.Information, {ms: gMsCharge})')", 1),
    ('A9', 'tools/miha_t12.py', 'Set(gMsCarte, DateDiff(gT2, Now(), TimeUnit.Milliseconds))"',
     'Set(gMsCarte, DateDiff(gT2, Now(), TimeUnit.Milliseconds)); '
     'Trace(\\"MIHA mesure : carte du site\\", TraceSeverity.Information, {ms: gMsCarte})"', 1),
    ('A9', 'tools/miha_t12.py', "'Set(gMsEtage, DateDiff(gT1, Now(), TimeUnit.Milliseconds)); Set(gChargeEtage, false)",
     "'Set(gMsEtage, DateDiff(gT1, Now(), TimeUnit.Milliseconds)); "
     "Trace(\"MIHA mesure : lecture d un étage\", TraceSeverity.Information, {ms: gMsEtage}); Set(gChargeEtage, false)", 1),
    ('A9', 'rounds/T13/B/t13b.py', "'Set(gElLecture, false); Set(gMsEl, DateDiff(gT3, Now(), TimeUnit.Milliseconds))')",
     "'Set(gElLecture, false); Set(gMsEl, DateDiff(gT3, Now(), TimeUnit.Milliseconds)); "
     "Trace(\"MIHA mesure : éléments du local\", TraceSeverity.Information, {ms: gMsEl})')", 1),
    ('A9', 'rounds/T15/F/t15.py', "'Clear(colTmp); Set(gEtageOk, true), Set(gMsg,')", "'Clear(colTmp); true, Set(gMsg,')", 1),
    ('A9', 'rounds/T15/F/t15.py', "'Réessayez avec Actualiser.\"); Set(gEtageOk, false))'))",
     "'Réessayez avec Actualiser.\"); false)'))", 1),
    ('A9', 'rounds/T15/F/t15.py', "assert ETAGE_LIT_OK.count('gEtageOk') == 2",
     "assert ETAGE_LIT_OK.count('; true, Set(gMsg,') == 1 and ETAGE_LIT_OK.count('Actualiser.\"); false)') == 1", 1),
    ('A9', 'rounds/T21/F/t21_a.py', "'\" dernières lignes).\", \"\");',",
     "'\" dernières lignes).\", \"\") & If(gProjJustifPartiel, \" Justificatifs lus en partie (\" & ProjLimiteLignes & "
     "\" premiers).\", \"\");',", 1),
    # CODE-A10 (= AP-16) : colServSite, lue seulement dans la formule qui la remplit -> With
    ('A10', 'rounds/T13/A/a_t13.py',
     "'Set(gMsg, \"\"); ClearCollect(colServSite, Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & \"/\")), Service)); '",
     "'Set(gMsg, \"\"); With({servSite: Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & \"/\")), Service)}, '", 1),
    ('A10', 'rounds/T13/A/a_t13.py', '!(ap exactin colServSite.Value)', '!(ap exactin servSite.Value)', 1),
    ('A10', 'rounds/T13/A/a_t13.py', "'IsBlank(ap), \"le champ sera vidé\", \"\")}))); '",
     "'IsBlank(ap), \"le champ sera vidé\", \"\")})))); '", 1),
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
