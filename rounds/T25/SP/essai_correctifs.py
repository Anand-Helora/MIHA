# -*- coding: utf-8 -*-
"""Essai des correctifs SP sur une COPIE de rounds/T25/app (écrite dans rounds/T25/SP/essai_app/), sans toucher aux générateurs.
But : vérifier que le texte des formules proposées est bien formé (parenthèses, YAML) et que controle_sp.py passe à OK.
Le correctif réel se fait dans les générateurs indiqués dans CONSTATS.md ; ce script n'en est qu'une simulation sur le YAML produit.

Usage : python3 rounds/T25/SP/essai_correctifs.py"""
import os
import re
import shutil
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import fx

SRC = fx.APP
DST = os.path.join(ICI, 'essai_app')
IDX = "'MIHA - Index de recherche'"


# ---------------------------------------------------------------- idx_maj : copie conforme de tools/miha_t12.py l. 1182-1195
def idx_maj_orig(code, av_nom, ap_nom, av_serv, ap_serv, surf):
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


# ---------------------------------------------------------------- idx_maj proposé (SP-4) : surface d'avant pour le retrait, surface seule reportée
def idx_maj_new(code, av_nom, ap_nom, av_serv, ap_serv, surf, surf_av=None):
    """surf : surface après écriture ; surf_av : surface avant (None si elle ne peut pas changer, ex. Utilisation)."""
    s_av = surf_av or surf

    def un(nature, av, ap):
        cle = f'{IDX}, Title = f && Nature = "{nature}" && Valeur = '
        seule = '' if surf_av is None else (
            f', Coalesce({surf}, 0) <> Coalesce({s_av}, 0) && !IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", '
            f'With({{x: LookUp({cle}Trim({ap}))}}, If(!IsBlank(x), Patch({IDX}, x, {{M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0) - Coalesce({s_av}, 0)}})))')
        return (f'If(Lower(Trim({av})) <> Lower(Trim({ap})), '
                f'If(!IsBlank(Trim({av})) && Upper(Trim({av})) <> "NA", With({{x: LookUp({cle}Trim({av}))}}, If(!IsBlank(x), If(x.N <= 1, Remove({IDX}, x), '
                f'Patch({IDX}, x, {{N: x.N - 1, M2: Coalesce(x.M2, 0) - Coalesce({s_av}, 0)}}))))); '
                f'If(!IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", With({{x: LookUp({cle}Trim({ap}))}}, If(IsBlank(x), '
                f'Patch({IDX}, Defaults({IDX}), {{Title: f, Site: Index(p, 1).Value, Bloc: Index(p, 2).Value, Etage: Index(p, 3).Value, Nature: "{nature}", '
                f'Valeur: Trim({ap}), N: 1, M2: Coalesce({surf}, 0), Lot: lot}}), Patch({IDX}, x, {{N: x.N + 1, M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0)}})))){seule})')
    return (f'IfError(With({{f: Left({code}, Len({code}) - Len(Last(Split({code}, "/")).Value) - 1)}}, With({{p: Split(f, "/"), lot: Coalesce(LookUp({IDX}, Title = f).Lot, 1)}}, '
            + un('Service', av_serv, ap_serv) + '; ' + un('Nom', av_nom, ap_nom) + ')); '
            f'RemoveIf(colIdx, Site = First(Split({code}, "/")).Value); RemoveIf(colIdxLus, Value = First(Split({code}, "/")).Value || Value = "*"); true, false)')


REL_ARGS = ('gCleLocal', "If(IsBlank(dn), r.'Nom local', dn.Avant)", "r.'Nom local'", 'If(IsBlank(ds), r.Service, ds.Avant)', 'r.Service', 'r.Surface')
UTI_ARGS = ('u.Code', 'u.NomAvant', 'u.NomApres', 'u.ServAvant', 'u.ServApres', 'r.Surface')

# écriture du journal ligne par ligne (même schéma que pmj_btnRejouer, Scr_ProjMaj) : les lignes écrites quittent colJournalAttente
CHAMPS_J = ['Title', 'LocalID', 'Site', 'Champ', 'Avant', 'Apres', 'Motif', 'Origine', 'Lot', 'Demande', 'Projet']
UDF_J = ('JournalLocauxEcrire(): Void = {With({att: colJournalAttente}, With({res: ForAll(att As j, {' + ', '.join(f'{c}: j.{c}' for c in CHAMPS_J) + ', '
         "Ok: IfError(Patch('MIHA - Journal des locaux', Defaults('MIHA - Journal des locaux'), {" + ', '.join(f'{c}: j.{c}' for c in CHAMPS_J)
         + '}); true, false)})}, ClearCollect(colJournalAttente, ForAll(Filter(res, !Ok) As j, {' + ', '.join(f'{c}: j.{c}' for c in CHAMPS_J) + '}))))};')
JW = 'JournalLocauxEcrire()'
J_BLOC = "IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); true, false)"


def remplace(t, a, b, n, quoi):
    c = t.count(a)
    assert c == n, f'{quoi} : {c} occurrence(s) au lieu de {n}'
    return t.replace(a, b)


def main():
    if os.path.exists(DST):
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST)
    sc = os.path.join(DST, 'screens')
    lire = lambda n: open(os.path.join(sc, n), encoding='utf-8').read()
    ecrire = lambda n, t: open(os.path.join(sc, n), 'w', encoding='utf-8').write(t)

    # ---- Scr_Relire : SP-1, SP-2, SP-4, SP-4b
    t = lire('Scr_Relire.yaml')
    for col, k in (('Extraction', 'extr'), ('Pulsion', 'puls')):
        t = remplace(t, f'{col}: With({{d: LookUp(colDiff, k = "{k}")}}, If(IsBlank(d), frais.{col}, d.Apres = "Oui"))',
                     f'{col}: With({{d: LookUp(colDiff, k = "{k}")}}, If(IsBlank(d), frais.{col}, If(IsBlank(d.Apres), Blank(), d.Apres = "Oui")))', 1, 'SP-1 ' + col)
    t = remplace(t, 'ClearCollect(colJournalAttente, ForAll(colDiff, {', 'Collect(colJournalAttente, ForAll(colDiff, {', 1, 'SP-2 a')
    t = remplace(t, 'Clear(colResI); Clear(colJournalAttente); ', 'Clear(colResI); ', 1, 'SP-2 b')
    t = remplace(t, J_BLOC, JW, 2, 'SP-2 c')
    old = idx_maj_orig(*REL_ARGS)
    new = idx_maj_new(*REL_ARGS, surf_av='frais.Surface')
    t = remplace(t, 'With({dn: LookUp(colDiff, k = "nom"), ds: LookUp(colDiff, k = "service")}, If(!IsBlank(dn) || !IsBlank(ds), ' + old + ')); ',
                 'UpdateContext({locIdxOk: With({dn: LookUp(colDiff, k = "nom"), ds: LookUp(colDiff, k = "service")}, '
                 'If(!IsBlank(dn) || !IsBlank(ds) || !IsBlank(LookUp(colDiff, k = "surface")), ' + new + ', true))}); ', 1, 'SP-4 rel')
    t = remplace(t, '" dans HEL-ISE" & If(IsEmpty(colJournalAttente), " et au journal.",',
                 '" dans HEL-ISE" & If(locIdxOk, "", " (index de recherche non mis à jour)") & If(IsEmpty(colJournalAttente), " et au journal.",', 1, 'SP-4b rel')
    ecrire('Scr_Relire.yaml', t)

    # ---- Scr_Local, Scr_Influences : « Réécrire le journal » ligne par ligne (SP-2)
    t = lire('Scr_Local.yaml')
    t = remplace(t, "IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); Set(gHistCle, \"\"); Set(gMsg, \"Journal écrit.\"); Select(loc_btnExtra), "
                    'Set(gMsg, "Journal toujours non écrit : " & FirstError.Message))',
                 JW + '; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gHistCle, ""); Set(gMsg, "Journal écrit."); Select(loc_btnExtra), Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))',
                 1, 'SP-2 loc')
    ecrire('Scr_Local.yaml', t)
    t = lire('Scr_Influences.yaml')
    t = remplace(t, "IfError(Collect('MIHA - Journal des locaux', colJournalAttente); Clear(colJournalAttente); Set(gFicheCle, \"\"); Set(gHistCle, \"\"); Set(gMsg, \"Journal écrit.\"), "
                    'Set(gMsg, "Journal toujours non écrit : " & FirstError.Message))',
                 JW + '; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gFicheCle, ""); Set(gHistCle, ""); Set(gMsg, "Journal écrit."), Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))',
                 1, 'SP-2 inf')
    ecrire('Scr_Influences.yaml', t)

    # ---- Scr_Utilisation : SP-4 (même idx_maj), SP-4b, SP-5, SP-6
    t = lire('Scr_Utilisation.yaml')
    old = idx_maj_orig(*UTI_ARGS)
    t = remplace(t, old, 'ix', 1, 'SP-4 uti (repérage)')
    # SP-5 : relecture fraîche et contrôle « Modifié » avant le Patch ; l'index est évalué dans un With pour garder son résultat (SP-4b)
    t = remplace(t, "ForAll(colUtilApres As u, With({r: IfError(Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres}), Blank())}, "
                    'If(IsBlank(r), Collect(colRes, {Code: u.Code, Ok: false, Note: "non modifié"}), RemoveIf(colLocaux, ID = r.ID); Collect(colLocaux, r); ix; ',
                 "ForAll(colUtilApres As u, With({fr: LookUp('HEL-ISE', ID = u.ID)}, If(IsBlank(fr) || fr.'Modifié' <> LookUp(colLocaux, ID = u.ID).'Modifié', "
                 'Collect(colRes, {Code: u.Code, Ok: false, Note: "modifié entre-temps : non écrit"}), '
                 "With({r: IfError(Patch('HEL-ISE', fr, {'Nom local': u.NomApres, Service: u.ServApres}), Blank())}, "
                 'If(IsBlank(r), Collect(colRes, {Code: u.Code, Ok: false, Note: "non modifié"}), RemoveIf(colLocaux, ID = r.ID); Collect(colLocaux, r); '
                 'With({ix: ' + idx_maj_new(*UTI_ARGS) + '}, ', 1, 'SP-5 uti')
    # SP-5 / SP-2 : trace de l'utilisation ; la demande Heloise (détail) et chaque ligne de journal sont écrites séparément,
    # une ligne de journal non écrite rejoint colJournalAttente (« Réécrire le journal » sur la fiche)
    i = t.find("IfError(Collect('Heloise - Room Change Request Details', ")
    j = t.find('"écrit, trace incomplète"})', i) + len('"écrit, trace incomplète"})')
    bloc = t[i:j]
    det = re.search(r"Collect\('Heloise - Room Change Request Details', (\{.*?\})\); Collect\('MIHA - Journal des locaux', ", bloc).group(1)
    tab = bloc[bloc.find("Filter(Table("):bloc.find(", Avant <> Apres)") + len(", Avant <> Apres)")]
    neuf = ("With({okD: IfError(Collect('Heloise - Room Change Request Details', " + det + "); true, false)}, "
            "Collect(colJournalAttente, " + tab + "); "
            'Collect(colRes, {Code: u.Code, Ok: true, Note: If(!okD, "écrit, demande Heloise incomplète", !ix, "écrit, index non mis à jour", "écrit")}))')
    t = t[:i] + neuf + t[j:]
    t = remplace(t, neuf + ')))); UpdateContext({locFait: true, locNum: num}); Set(gMsg, "Demande " & num & " : " & CountIf(colRes, Ok) & If(CountIf(colRes, Ok) > 1, " locaux modifiés", " local modifié") & " sur " & CountRows(colRes) & ".")',
                 neuf + ')))))); JournalLocauxEcrire(); UpdateContext({locFait: true, locNum: num}); Set(gMsg, "Demande " & num & " : " & CountIf(colRes, Ok) & If(CountIf(colRes, Ok) > 1, " locaux modifiés", " local modifié") & " sur " & CountRows(colRes) & "." & If(IsEmpty(colJournalAttente), "", " Journal incomplet : « Réécrire le journal » sur la fiche du local."))',
                 1, 'SP-5 fermeture et écriture du journal')
    t = remplace(t, "=If(!IsBlank(Trim(uti_txtRaison.Text)) && !locEcrit && !locFait, DisplayMode.Edit, DisplayMode.Disabled)",
                 "=If(!IsBlank(Trim(uti_txtRaison.Text)) && !locEcrit && !locFait && DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission) && "
                 "DataSourceInfo('Heloise - Room Change Request', DataSourceInfo.CreatePermission) && DataSourceInfo('MIHA - Journal des locaux', DataSourceInfo.CreatePermission), "
                 "DisplayMode.Edit, DisplayMode.Disabled)", 1, 'SP-5 droits')
    t = remplace(t, "ForAll(Sort('Liste des projets', Title, SortOrder.Descending), {Value: Title & \" · \" & Description})",
                 "ForAll(Sort(Filter('Liste des projets', 'Nature de ligne'.Value = \"Projet\"), Title, SortOrder.Descending), {Value: Title & \" · \" & Description})", 1, 'SP-6')
    ecrire('Scr_Utilisation.yaml', t)

    # ---- recherche (17 écrans) : SP-7, lot 3 lu et lecture tronquée signalée
    TRONQ = ('If(!IsBlank(k.SiteR) && (CountIf(colIdx, Site = k.SiteR && Lot = 1) >= ProjLimiteLignes || CountIf(colIdx, Site = k.SiteR && Lot = 2) >= ProjLimiteLignes '
             '|| CountIf(colIdx, Site = k.SiteR && Lot = 3) >= ProjLimiteLignes), " Index de " & k.SiteR & " lu en partie (2 000 lignes par lot) : des noms de locaux peuvent manquer.", "")')
    n = 0
    for nom in sorted(os.listdir(sc)):
        t = lire(nom)
        if "Site = ks && Lot = 2)))" not in t:
            continue
        t = remplace(t, "Collect(colIdx, Filter('MIHA - Index de recherche', Site = ks && Lot = 2)))",
                     "Collect(colIdx, Filter('MIHA - Index de recherche', Site = ks && Lot = 2)); Collect(colIdx, Filter('MIHA - Index de recherche', Site = ks && Lot = 3)))", 1, 'SP-7 a ' + nom)
        t = remplace(t, 'Essayez un autre mot, ou A +1, CHJ/A/N00/013.")), Set(gMsg, ""))',
                     'Essayez un autre mot, ou A +1, CHJ/A/N00/013.") & ' + TRONQ + '), Set(gMsg, Trim(' + TRONQ + ')))', 1, 'SP-7 b ' + nom)
        ecrire(nom, t)
        n += 1
    print('SP-7 : recherche modifiée sur', n, 'écrans')

    pe = os.path.join(DST, 'App.Formulas.en.pfx')
    open(pe, 'a', encoding='utf-8').write('\n' + UDF_J + '\n')

    # ---- App.Formulas : SP-3 (libellés de la fiche)
    for nom, sep in (('App.Formulas.en.pfx', ', '), ('App.Formulas.fr.pfx', '; ')):
        p = os.path.join(DST, nom)
        a = open(p, encoding='utf-8').read()
        a = remplace(a, sep.join(['"Contrôlé"', '"Surveillé"']), sep.join(['"Contrôle d\'accès"', '"Intrusion"']), 1, 'SP-3 ' + nom)
        open(p, 'w', encoding='utf-8').write(a)

    # ---- contrôles : parenthèses équilibrées dans chaque formule modifiée, YAML lisible, controle_sp, verif_studio
    fs = fx.charger(app=DST)
    mauvais = []
    for f in fs:
        if True:  # toutes les formules de la copie
            pr = 0
            for tkn in f.tk:
                if tkn.t == 'op' and tkn.v in '([{':
                    pr += 1
                elif tkn.t == 'op' and tkn.v in ')]}':
                    pr -= 1
                    if pr < 0:
                        break
            if pr != 0:
                mauvais.append((f.ou, pr))
    print('parenthèses déséquilibrées :', mauvais or 'aucune')
    print(subprocess.run([sys.executable, os.path.join(ICI, 'controle_sp.py'), DST], capture_output=True, text=True).stdout)
    ecr = sorted(os.path.join(sc, n) for n in os.listdir(sc) if n.endswith('.yaml'))
    r = subprocess.run([sys.executable, '/home/claude/miha/tools/verif_studio.py'] + ecr + [os.path.join(DST, 'App.Formulas.en.pfx')],
                       capture_output=True, text=True)
    print('verif_studio (copie) : code', r.returncode, '\n', (r.stdout + r.stderr)[-1500:])


if __name__ == '__main__':
    main()
