# -*- coding: utf-8 -*-
"""T25, rôle SP, tour 2 : correctifs de la LISTE A, écrits comme remplacements de texte EXACTS dans les générateurs.
Chaque remplacement : (identifiant, fichier relatif à la racine du dépôt, texte avant, texte après, nombre d'occurrences attendu).

Usage : python3 -B rounds/T25/SP/correctifs_source.py <racine_d_une_COPIE_du_depot>
N'applique RIEN au dépôt réel : refuse la racine /home/claude/miha et /home/claude/norah (le coordinateur applique).
Le script lève une erreur si un texte « avant » n'a pas exactement le nombre d'occurrences attendu."""
import os
import sys

A13 = 'rounds/T13/A/a_t13.py'
T12 = 'tools/miha_t12.py'
T23A = 'rounds/T23/A/t23_a.py'

CHAMPS_J = ['Title', 'LocalID', 'Site', 'Champ', 'Avant', 'Apres', 'Motif', 'Origine', 'Lot', 'Demande', 'Projet']
_J = ', '.join(f'{c}: j.{c}' for c in CHAMPS_J)
# écriture du journal des locaux ligne par ligne (même schéma que pmj_btnRejouer, Scr_ProjMaj) : texte Power Fx en-US, écrit en
# ligne dans les écrans (une UDF d'App.Formulas qui écrit dans une liste serait refusée par rounds/T21/A/essai_a.py, contrôle 6)
JOURNAL_ECRIRE = ('With({att: colJournalAttente}, With({res: ForAll(att As j, {' + _J + ', '
                  "Ok: IfError(Patch('MIHA - Journal des locaux', Defaults('MIHA - Journal des locaux'), {" + _J + '}); true, false)})}, '
                  'ClearCollect(colJournalAttente, ForAll(Filter(res, !Ok) As j, {' + _J + '}))))')

IDX_MAJ_AVANT = '''def idx_maj(code, av_nom, ap_nom, av_serv, ap_serv, surf):
    """Tient à jour l'index de recherche pour un local dont le nom ou le service change (retire l'ancienne valeur, ajoute la nouvelle)."""
    def un(nature, av, ap):
        cle = f'{IDX}, Title = f && Nature = "{nature}" && Valeur = '
        return (f'If(Lower(Trim({av})) <> Lower(Trim({ap})), '
                f'If(!IsBlank(Trim({av})) && Upper(Trim({av})) <> "NA", With({{x: LookUp({cle}Trim({av}))}}, If(!IsBlank(x), If(x.N <= 1, Remove({IDX}, x), '
                f'Patch({IDX}, x, {{N: x.N - 1, M2: Coalesce(x.M2, 0) - Coalesce({surf}, 0)}}))))); '
                f'If(!IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", With({{x: LookUp({cle}Trim({ap}))}}, If(IsBlank(x), '
                f'Patch({IDX}, Defaults({IDX}), {{Title: f, Site: Index(p, 1).Value, Bloc: Index(p, 2).Value, Etage: Index(p, 3).Value, Nature: "{nature}", '
                f'Valeur: Trim({ap}), N: 1, M2: Coalesce({surf}, 0), Lot: lot}}), Patch({IDX}, x, {{N: x.N + 1, M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0)}})))))')
    return (f'IfError(With({{f: Left({code}, Len({code}) - Len(Last(Split({code}, "/")).Value) - 1)}}, With({{p: Split(f, "/"), lot: Coalesce(LookUp({IDX}, Title = f).Lot, 1)}}, '
            + un('Service', av_serv, ap_serv) + '; ' + un('Nom', av_nom, ap_nom) + ')); '
            f'RemoveIf(colIdx, Site = First(Split({code}, "/")).Value); RemoveIf(colIdxLus, Value = First(Split({code}, "/")).Value || Value = "*"); true, false)')
'''

IDX_MAJ_APRES = '''def idx_maj(code, av_nom, ap_nom, av_serv, ap_serv, surf, surf_av=None):
    """Tient à jour l'index de recherche pour un local dont le nom, le service ou la surface change (T25 : SP-4, PA-1 à PA-3).
    Les lignes de l'étage sont lues une fois (Filter sur Title, colonne indexée, même prédicat que l'ancienne lecture du lot) et
    cherchées en local (comparaison sans casse, comme SharePoint). Retrait avec la surface d'avant (surf_av), ajout avec celle
    d'après (surf) ; surface seule changée (surf_av donné) : l'écart est reporté sur le service et le nom. Rend true si tout
    s'est écrit, false sinon (l'appelant le dit à l'utilisateur)."""
    sav = surf_av or surf

    def un(nature, av, ap):
        def cherche(v):
            return f'LookUp(idxEt, Nature = "{nature}" && Lower(Valeur) = Lower(Trim({v})))'
        seule = '' if surf_av is None else (
            f', Coalesce({surf}, 0) <> Coalesce({sav}, 0) && !IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", '
            f'With({{x: {cherche(ap)}}}, If(!IsBlank(x), Patch({IDX}, x, {{M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0) - Coalesce({sav}, 0)}})))')
        return (f'If(Lower(Trim({av})) <> Lower(Trim({ap})), '
                f'If(!IsBlank(Trim({av})) && Upper(Trim({av})) <> "NA", With({{x: {cherche(av)}}}, If(!IsBlank(x), If(x.N <= 1, Remove({IDX}, x), '
                f'Patch({IDX}, x, {{N: x.N - 1, M2: Coalesce(x.M2, 0) - Coalesce({sav}, 0)}}))))); '
                f'If(!IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", With({{x: {cherche(ap)}}}, If(IsBlank(x), '
                f'Patch({IDX}, Defaults({IDX}), {{Title: f, Site: Index(p, 1).Value, Bloc: Index(p, 2).Value, Etage: Index(p, 3).Value, Nature: "{nature}", '
                f'Valeur: Trim({ap}), N: 1, M2: Coalesce({surf}, 0), Lot: lot}}), Patch({IDX}, x, {{N: x.N + 1, M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0)}})))){seule})')
    return (f'IfError(With({{f: Left({code}, Len({code}) - Len(Last(Split({code}, "/")).Value) - 1)}}, With({{idxEt: Filter({IDX}, Title = f)}}, '
            f'With({{p: Split(f, "/"), lot: Coalesce(First(idxEt).Lot, 1)}}, '
            + un('Service', av_serv, ap_serv) + '; ' + un('Nom', av_nom, ap_nom) + '))); '
            f'RemoveIf(colIdx, Site = First(Split({code}, "/")).Value); RemoveIf(colIdxLus, Value = First(Split({code}, "/")).Value || Value = "*"); true, false)')
'''

MSG_IDX = ' Index de recherche non mis à jour : la recherche et les m² par service de cet étage peuvent être faux.'

R = [
    # ------------------------------------------------------------------ SP-1 : Oui/Non booléens, plus d'état « vide » qui écrivait « Non »
    ('SP-1a', A13,
     """OnSelect='=Patch(colFiche, ThisItem, {e: Switch(ThisItem.e, "Oui", "Non", "Non", "", "Oui")})', TabIndex='=0',""",
     """OnSelect='=Patch(colFiche, ThisItem, {e: Switch(ThisItem.e, "Oui", "Non", "Non", If(ThisItem.k in ["extr", "puls"], "Oui", ""), "Oui")})', TabIndex='=0',""",
     1),
    ('SP-1b', A13,
     """Tooltip='="Oui, puis Non, puis à compléter"',""",
     """Tooltip='=If(ThisItem.k in ["extr", "puls"], "Oui, puis Non", "Oui, puis Non, puis à compléter")',""",
     1),
    ('SP-1c', A13,
     """'bool': 'd.Apres = "Oui"'}.get(src, 'd.Apres')""",
     """'bool': f'If(IsBlank(d.Apres), frais.{col}, d.Apres = "Oui")'}.get(src, 'd.Apres')""",
     1),
    # ------------------------------------------------------------------ SP-2 : journal des locaux ligne par ligne, rien d'effacé avant écriture
    ('SP-2a', T12,
     """IDX = "'MIHA - Index de recherche'"\n""",
     """IDX = "'MIHA - Index de recherche'"\n"""
     """# T25 SP-2 : journal des locaux écrit ligne par ligne ; seules les lignes non écrites restent dans colJournalAttente\n"""
     f"""JOURNAL_ECRIRE = {JOURNAL_ECRIRE!r}\n""",
     1),
    ('SP-2b', A13,
     """f'ClearCollect(colJournalAttente, ForAll(colDiff, {{Title: gCleLocal,""",
     """f'Collect(colJournalAttente, ForAll(colDiff, {{Title: gCleLocal,""",
     1),
    ('SP-2c', A13,
     """"IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); true, false); \"""",
     """+ T.JOURNAL_ECRIRE + "; " +""",
     2),
    ('SP-2d', A13,
     """'Clear(colResI); Clear(colJournalAttente); '""",
     """'Clear(colResI); '""",
     1),
    ('SP-2e', A13,
     """OnSelect="=IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); Set(gMsg, \\"Journal écrit.\\"); "\n"""
     """                                         f'Select({P}_btnExtra), Set(gMsg, "Journal toujours non écrit : " & FirstError.Message))')},""",
     """OnSelect="=" + T.JOURNAL_ECRIRE + "; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, \\"Journal écrit.\\"); "\n"""
     """                                         f'Select({P}_btnExtra), Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))')},""",
     1),
    ('SP-2f', A13,
     """OnSelect="=IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); Set(gMsg, \\"Journal écrit.\\"), "\n"""
     """                                         'Set(gMsg, "Journal toujours non écrit : " & FirstError.Message))')},""",
     """OnSelect="=" + T.JOURNAL_ECRIRE + "; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, \\"Journal écrit.\\"), "\n"""
     """                                         'Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))')},""",
     1),
    # ------------------------------------------------------------------ SP-3 : libellés « sécurité » = ceux de la fiche en service
    ('SP-3', T23A,
     """# libellés exacts de la fiche (tools/miha_t12.py, COLS) : ce que le journal « MIHA - Journal des locaux » écrit dans Champ\n"""
     """_LIB = {k: lib for col in T.COLS for k, lib, *_ in col if k}\n"""
     """CHAMPS_SECURITE = [_LIB[k] for k in ('amiante', 'dang', 'rx', 'feu', 'ctrl', 'surv', 'existe')]\n"""
     """assert CHAMPS_SECURITE == ['Amiante', 'Produits dangereux', 'RX', 'Protection incendie', 'Contrôlé', 'Surveillé', 'Existe'], CHAMPS_SECURITE""",
     """# libellés exacts de la fiche EN SERVICE (rounds/T13/A/a_t13.py, RUBRIQUES ; T25 SP-3) : ce que le journal écrit dans Champ\n"""
     """sys.path.insert(0, '/home/claude/norah/rounds/T13/A')\n"""
     """import a_t13 as A13  # noqa: E402\n"""
     """_LIB = {k: lib for _c, _rk, _rt, champs in A13.RUBRIQUES for k, lib, *_ in champs if k}\n"""
     """CHAMPS_SECURITE = [_LIB[k] for k in ('amiante', 'dang', 'rx', 'feu', 'ctrl', 'surv', 'existe')]\n"""
     """assert CHAMPS_SECURITE == ['Amiante', 'Produits dangereux', 'RX', 'Protection incendie', "Contrôle d'accès", 'Intrusion', 'Existe'], CHAMPS_SECURITE""",
     1),
    # ------------------------------------------------------------------ SP-4 + PA-1 + PA-2 + PA-3 : idx_maj réécrit, deux appels
    ('SP-4a', T12, IDX_MAJ_AVANT, IDX_MAJ_APRES, 1),
    ('SP-4b', A13,
     """        'With({dn: LookUp(colDiff, k = "nom"), ds: LookUp(colDiff, k = "service")}, If(!IsBlank(dn) || !IsBlank(ds), '\n"""
     """        + T.idx_maj('gCleLocal', "If(IsBlank(dn), r.'Nom local', dn.Avant)", "r.'Nom local'", 'If(IsBlank(ds), r.Service, ds.Avant)', 'r.Service', 'r.Surface')\n"""
     """        + ')); '""",
     """        'With({ixOk: With({dn: LookUp(colDiff, k = "nom"), ds: LookUp(colDiff, k = "service")}, '\n"""
     """        'If(!IsBlank(dn) || !IsBlank(ds) || !IsBlank(LookUp(colDiff, k = "surface")), '\n"""
     """        + T.idx_maj('gCleLocal', "If(IsBlank(dn), r.'Nom local', dn.Avant)", "r.'Nom local'", 'If(IsBlank(ds), r.Service, ds.Avant)', 'r.Service', 'r.Surface', 'frais.Surface')\n"""
     """        + ', true))}, UpdateContext({locIdxOk: ixOk})); '""",
     1),
    ('SP-4c', A13,
     """        '". Le journal n\\'a pas pu être écrit : « Réécrire le journal » sur la fiche.")); '""",
     f"""        '". Le journal n\\'a pas pu être écrit : « Réécrire le journal » sur la fiche.") & If(locIdxOk, "", "{MSG_IDX}")); '""",
     1),
    # ------------------------------------------------------------------ SP-4 / SP-5 / SP-2 dans Scr_Utilisation (tools/miha_t12.py, scr_utilisation)
    ('SP-5a', T12,
     """        "ForAll(colUtilApres As u, With({r: IfError(Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres}), Blank())}, "\n"""
     """        'If(IsBlank(r), Collect(colRes, {Code: u.Code, Ok: false, Note: "non modifié"}), '\n"""
     """        'RemoveIf(colLocaux, ID = r.ID); Collect(colLocaux, r); '\n"""
     """        + idx_maj('u.Code', 'u.NomAvant', 'u.NomApres', 'u.ServAvant', 'u.ServApres', 'r.Surface') + '; ' +\n"""
     """        "IfError(Collect('Heloise - Room Change Request Details', {Id: num & \\"-\\" & u.Code, ID_Request: num, Room_Number: u.Code, Room_Name: u.NomAvant, Service_Name: u.ServAvant, "\n"""
     """        "Room_Projete: u.NomApres, 'Service_Projeté': u.ServApres, Site: gNav.Site}); "\n"""
     """        "Collect('MIHA - Journal des locaux', Filter(Table(\"""",
     """        "Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu))); "\n"""
     """        "ForAll(colUtilApres As u, With({fr: LookUp(gIseUti, ID = u.ID)}, If(IsBlank(fr) || fr.'Modifié' <> LookUp(colLocaux, ID = u.ID).'Modifié', "\n"""
     """        'Collect(colRes, {Code: u.Code, Ok: false, Note: If(IsBlank(fr), "non relu : non écrit", "modifié entre-temps : non écrit")}), '\n"""
     """        "With({r: IfError(Patch('HEL-ISE', fr, {'Nom local': u.NomApres, Service: u.ServApres}), Blank())}, "\n"""
     """        'If(IsBlank(r), Collect(colRes, {Code: u.Code, Ok: false, Note: "non modifié"}), '\n"""
     """        'RemoveIf(colLocaux, ID = r.ID); Collect(colLocaux, r); '\n"""
     """        'With({ix: ' + idx_maj('u.Code', 'u.NomAvant', 'u.NomApres', 'u.ServAvant', 'u.ServApres', 'r.Surface') + ', ' +\n"""
     """        "okD: IfError(Collect('Heloise - Room Change Request Details', {Id: num & \\"-\\" & u.Code, ID_Request: num, Room_Number: u.Code, Room_Name: u.NomAvant, Service_Name: u.ServAvant, "\n"""
     """        "Room_Projete: u.NomApres, 'Service_Projeté': u.ServApres, Site: gNav.Site}); true, false)}, "\n"""
     """        "Collect(colJournalAttente, Filter(Table(\"""",
     1),
    ('SP-5b', T12,
     """        'Avant <> Apres)); Collect(colRes, {Code: u.Code, Ok: true, Note: "écrit"}), '\n"""
     """        'Collect(colRes, {Code: u.Code, Ok: true, Note: "écrit, trace incomplète"}))))); '\n"""
     """        'UpdateContext({locFait: true, locNum: num}); '\n"""
     """        'Set(gMsg, "Demande " & num & " : " & CountIf(colRes, Ok) & If(CountIf(colRes, Ok) > 1, " locaux modifiés", " local modifié") & " sur " & CountRows(colRes) & "."))))); '""",
     """        'Avant <> Apres)); '\n"""
     """        'Collect(colRes, {Code: u.Code, Ok: true, Note: If(!okD, "écrit, demande Heloise incomplète", !ix, "écrit, index non mis à jour", "écrit")}))))))); '\n"""
     """        + JOURNAL_ECRIRE + '; UpdateContext({locFait: true, locNum: num}); '\n"""
     """        'Set(gMsg, "Demande " & num & " : " & CountIf(colRes, Ok) & If(CountIf(colRes, Ok) > 1, " locaux modifiés", " local modifié") & " sur " & CountRows(colRes) & "." '\n"""
     """        '& If(IsEmpty(colJournalAttente), "", " Journal incomplet : « Réécrire le journal » sur la fiche du local.")))))); '""",
     1),
    # ------------------------------------------------------------------ = CODE-A6b (un seul des deux à appliquer) : fiche relue hors du With
    ('A6b', A13,
     '''"With({frais: LookUp('HEL-ISE', ID = gLocalID), lot: ''',
     '''"Set(gIseFrais, LookUp('HEL-ISE', ID = gLocalID)); With({frais: gIseFrais, lot: ''',
     1),
    # ------------------------------------------------------------------ SP-6 : liste des dossiers = projets seulement
    ('SP-6', T12,
     """'Items': "=ForAll(Sort('Liste des projets', Title, SortOrder.Descending), {Value: Title & \\" · \\" & Description})",""",
     """'Items': "=ForAll(Sort(Filter('Liste des projets', 'Nature de ligne'.Value = \\"Projet\\"), Title, SortOrder.Descending), {Value: Title & \\" · \\" & Description})",""",
     1),
]


def appliquer(racine):
    reel = os.path.realpath(racine)
    if reel in (os.path.realpath('/home/claude/miha'), os.path.realpath('/home/claude/norah')):
        sys.exit('refus : ce script ne modifie qu\'une COPIE du dépôt')
    par_fichier = {}
    for ident, rel, avant, apres, n in R:
        p = os.path.join(racine, rel)
        t = par_fichier.get(p) or open(p, encoding='utf-8').read()
        c = t.count(avant)
        assert c == n, f'{ident} : {c} occurrence(s) au lieu de {n} dans {rel}'
        par_fichier[p] = t.replace(avant, apres)
        print(f'{ident:6} {rel} : {n} remplacement(s)')
    for p, t in par_fichier.items():
        open(p, 'w', encoding='utf-8').write(t)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    appliquer(sys.argv[1])
