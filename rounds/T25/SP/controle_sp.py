# -*- coding: utf-8 -*-
"""Contrôle SP (T25) : critères d'acceptation vérifiables des constats [SP-n] sur un dossier d'appli
(App.Formulas.en.pfx + screens/*.yaml). Lecture seule.

Usage : python3 rounds/T25/SP/controle_sp.py [dossier_appli]     (défaut : rounds/T25/app)
Sortie : une ligne par critère, OK / KO / INFO, avec la preuve (fichier:ligne). Code de sortie 0 même si KO (relevé)."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx

LIMITE = 2000          # limite de lignes de données de l'appli (rounds/T21/CONSIGNE.md l. 142)
SEUIL = 5000           # seuil d'affichage de liste SharePoint
OPS_DELEGABLES = {'=', '<>', '<', '>', '<=', '>=', '&&', '||', '!', '.', ',', '(', ')', '&', '-', '+'}
FONCTIONS_OK = {'StartsWith', 'Trim', 'Lower', 'Upper', 'Text', 'Value', 'If', 'IsBlank', 'Coalesce', 'Left', 'Len', 'Last',
                'Split', 'First', 'Index', 'User', 'Now', 'Today', 'Blank', 'LookUp', 'Mid'}


def prop(fs, ou):
    return [f for f in fs if f.ou == ou]


def txt(f):
    return fx.texte(f.tk, 10 ** 9)


def main():
    app = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else fx.APP
    fs = fx.charger(app=app)
    cols = fx.colonnes()
    res = []

    def note(code, etat, msg):
        res.append(f'{etat:4} {code} : {msg}')

    # ---------------------------------------------------------------- SP-1 : Oui/Non booléen vidé -> false écrit
    ko = []
    for f in fs:
        s = txt(f)
        for col, k in (('Extraction', 'extr'), ('Pulsion', 'puls')):
            m = re.search(col + r':\s*With\(\{d:\s*LookUp\(colDiff, k = "' + k + r'"\)\}, (.*?)\)\s*,\s*(Nom_GE|Nom_GP)', s)
            if m and 'IsBlank(d.Apres)' not in m.group(1):
                ko.append(f'{f.fichier}:{f.l0} {f.ou} ({col})')
    note('SP-1', 'KO' if ko else 'OK', 'Extraction/Pulsion vidés écrits « Non » : ' + ('; '.join(ko) if ko else 'Blank() écrit quand la saisie est vide'))

    # ---------------------------------------------------------------- SP-2 : lignes de journal en attente écrasées / écrites en bloc
    ko = []
    for f in prop(fs, 'rel_btnEcrire.OnSelect'):
        s = txt(f)
        if 'ClearCollect(colJournalAttente, ForAll(colDiff' in s:
            ko.append(f'{f.fichier}:{f.l0} ClearCollect(colJournalAttente, ForAll(colDiff…)) efface les lignes en attente')
        if re.search(r'Clear\(colJournalAttente\);\s*ForAll\(colDiff', s):
            ko.append(f'{f.fichier}:{f.l0} Clear(colJournalAttente) avant écriture des influences')
    for f in fs:
        if "Collect('MIHA - Journal des locaux', Filter(Table(" in txt(f):
            ko.append(f'{f.fichier}:{f.l0} {f.ou} : lignes de journal écrites en bloc, perdues en cas d\'échec (non gardées dans colJournalAttente)')
        if "Collect('MIHA - Journal des locaux', colJournalAttente)" in txt(f):
            ko.append(f'{f.fichier}:{f.l0} {f.ou} : écriture en bloc de colJournalAttente')
    note('SP-2', 'KO' if ko else 'OK', 'journal des locaux en attente : ' + ('; '.join(ko) if ko else 'aucune ligne en attente effacée ni réécrite en double'))

    # ---------------------------------------------------------------- SP-3 : LocChampsSecurite = libellés réels de la fiche
    secu, libs = None, set()
    for f in fs:
        s = txt(f)
        if f.ou == 'App.Formulas:LocChampsSecurite':
            secu = re.findall(r'"([^"]+)"', s)
        if f.ou == 'Scr_Local.OnVisible':
            libs |= set(re.findall(r'lib:\s*"([^"]+)"', s))
    manq = [c for c in (secu or []) if c not in libs]
    note('SP-3', 'KO' if manq else 'OK', f'LocChampsSecurite {secu} ; absents des libellés de la fiche (colonne Champ du journal) : {manq or "aucun"}')

    # ---------------------------------------------------------------- SP-4 : index de recherche, m² par service
    for f in prop(fs, 'rel_btnEcrire.OnSelect'):
        s = txt(f)
        dec_neuf = len(re.findall(r'M2:\s*Coalesce\(x\.M2, 0\) - Coalesce\(r\.Surface, 0\)', s))
        surf_seule = 'IsBlank(LookUp(colDiff, k = "surface"))' in s and 'Coalesce(frais.Surface, 0)' in s
        etat = 'KO' if dec_neuf or not surf_seule else 'OK'
        note('SP-4', etat, f'{f.fichier}:{f.l0} retrait de l\'ancien service/nom avec la NOUVELLE surface : {dec_neuf} fois ; '
                           f'mise à jour de l\'index quand seule la surface change : {"oui" if surf_seule else "non"}')

    # ---------------------------------------------------------------- SP-5 : Utilisation sans contrôle de conflit
    for f in prop(fs, 'uti_btnGo.OnSelect'):
        s = txt(f)
        ok = "'Modifié'" in s
        garde = 'colJournalAttente' in s
        ok = ok and garde
        note('SP-5', 'OK' if ok else 'KO', f'{f.fichier}:{f.l0} uti_btnGo : contrôle « Modifié » avant Patch HEL-ISE : {"oui" if ok else "non"} ; '
                                            f'journal non écrit gardé pour « Réécrire » : {"oui" if "colJournalAttente" in s else "non"}')

    # ---------------------------------------------------------------- SP-6 : liste des dossiers (Utilisation)
    for f in prop(fs, 'uti_ddDossier.Items'):
        s = txt(f)
        ok = "'Nature de ligne'.Value = \"Projet\"" in s
        note('SP-6', 'OK' if ok else 'KO', f'{f.fichier}:{f.l0} uti_ddDossier.Items filtre « Nature de ligne = Projet » : {"oui" if ok else "non"} ({s[:110]})')

    # ---------------------------------------------------------------- SP-7 : recherche par site, lots de l'index
    n_ok, n_tot, ex = 0, 0, ''
    for f in fs:
        if f.ou.endswith('_txtAller.OnChange'):
            s = txt(f)
            if 'Lot = 1' in s:
                n_tot += 1
                lots = sorted(set(re.findall(r'Lot = (\d+)', s)))
                alerte = 'ProjLimiteLignes' in s or str(LIMITE) in s
                if alerte and ('3' in lots or 'Sequence' in s):
                    n_ok += 1
                ex = ex or f'{f.fichier}:{f.l0} lots lus {lots}, alerte de troncature : {"oui" if alerte else "non"}'
    note('SP-7', 'OK' if n_tot and n_ok == n_tot else 'KO', f'{n_ok}/{n_tot} recherches lisent tous les lots et signalent une lecture tronquée ; ex. {ex}')

    # ---------------------------------------------------------------- SP-8 : erreur de mise à jour de l'index rendue visible
    for ou in ('rel_btnEcrire.OnSelect', 'uti_btnGo.OnSelect'):
        for f in prop(fs, ou):
            s = txt(f)
            n = len(re.findall(r"RemoveIf\(colIdxLus,[^;]*\);\s*true,\s*false\)", s))
            vu = 'index de recherche non mis à jour' in s.lower() or 'index non mis à jour' in s.lower()
            note('SP-4b', 'OK' if vu else 'KO', f'{f.fichier}:{f.l0} {ou} : échec de mise à jour de l\'index signalé à l\'utilisateur : {"oui" if vu else "non"} '
                                               f'({n} IfError(…; true, false) dont le résultat est ignoré)')

    # ---------------------------------------------------------------- SP-8 : influences rapprochées par le texte affiché de la recherche Local
    occ = [f'{f.ou} ({f.fichier}:{f.l0})' for f in fs if 'Local.Value = gCleLocal' in txt(f)]
    note('SP-13b', 'INFO', f'{len(occ)} propriétés rapprochent les influences par Local.Value = gCleLocal (au lieu de Local.Id = gLocalID) : {occ}')

    # ---------------------------------------------------------------- SP-10 : écritures dans HEL-ISE
    ecr = []
    for f in fs:
        for a in fx.appels(f.tk):
            if a.f in ('Patch', 'Collect', 'Remove', 'RemoveIf', 'UpdateIf', 'SubmitForm') and a.args and len(a.args[0]) == 1 \
                    and a.args[0][0].v == 'HEL-ISE':
                ecr.append(f'{f.ou} ({f.fichier}:{a.l})')
    auto = [e for e in ecr if not e.split(' ')[0].endswith('.OnSelect')]
    note('SP-9', 'KO' if auto else 'INFO', f'{len(ecr)} écriture(s) dans HEL-ISE, toutes sur action (OnSelect) : {"; ".join(ecr)}'
         + (f' ; HORS OnSelect : {auto}' if auto else ''))

    # ---------------------------------------------------------------- SP-10 : délégation et seuils des requêtes SharePoint
    indexees = {l: {c['affiche'] for c in d['cols'] if c['I']} | {c['interne'] for c in d['cols'] if c['I']} | {'ID'} for l, d in cols.items()}
    non_deleg, seuil, total = [], [], 0
    for f in fs:
        for a in fx.appels(f.tk):
            if a.f == 'ForAll' and a.args:
                s0 = [t.v for t in a.args[0] if t.t in ('id', 'qid') and t.v in cols]
                if s0 and not any(t.v in ('Filter',) for t in a.args[0]):
                    non_deleg.append(f'ForAll({fx.texte(a.args[0], 60)}) {f.ou} ({f.fichier}:{a.l}, {cols[s0[0]]["n"]} éléments)')
            if not a.args or len(a.args[0]) != 1 or a.args[0][0].v not in cols:
                continue
            src = a.args[0][0].v
            if a.f == 'ForAll' and False:
                non_deleg.append(f'ForAll({src}) {f.ou} ({f.fichier}:{a.l}, {cols[src]["n"]} éléments)')
            if a.f not in ('Filter', 'LookUp'):
                continue
            total += 1
            pred = a.args[1:2] if a.f == 'LookUp' else a.args[1:]
            for p in pred:
                for t in p:
                    if t.t == 'id' and t.v in ('in', 'exactin', 'Search', 'Len', 'IsBlank', 'CountRows', 'CountIf', 'Sum', 'Distinct'):
                        non_deleg.append(f'{a.f}({src}, … {t.v} …) {f.ou} ({f.fichier}:{a.l})')
            if cols[src]['n'] > SEUIL:
                prem = [t.v for p in pred for t in p if t.t in ('id', 'qid')]
                if not any(c in indexees[src] for c in prem):
                    seuil.append(f'{a.f}({src}) sans colonne indexée {f.ou} ({f.fichier}:{a.l})')
    note('SP-10', 'INFO', f'{total} Filter/LookUp sur une liste SharePoint ; non délégables : {len(set(non_deleg))} '
                          f'({"; ".join(sorted(set(non_deleg)))}) ; sans colonne indexée sur liste > {SEUIL} : {len(seuil)} {seuil}')

    # ---------------------------------------------------------------- SP-11 : lectures de listes entières (24 avertissements « Les lignes récupérées… »)
    lect = []
    for f in fs:
        if f.ou.startswith('App.Formulas'):
            continue
        for a in fx.appels(f.tk):
            if a.f == 'ClearCollect' and len(a.args) == 2 and len(a.args[1]) == 1 and a.args[1][0].v in cols:
                lect.append((a.args[1][0].v, f.ou))
    tailles = sorted({(s, cols[s]['n']) for s, _ in lect}, key=lambda x: -x[1])
    note('SP-11', 'INFO', f'{len(lect)} ClearCollect(collection, liste entière) dans les écrans ; tailles : {tailles} ; '
                          f'plus grande / limite {LIMITE} : {tailles[0][1] if tailles else 0}')

    # ---------------------------------------------------------------- SP-12 : sources et flux signalés inutilisés par Studio
    import inventaire as I
    noms = I.STUDIO_INUTILISEES + I.FLUX_INUTILISES
    vus = []
    for f in fs:
        for t in f.tk:
            if t.t in ('id', 'qid') and t.v in noms:
                vus.append(f'{t.v} ({f.fichier}:{t.l})')
    note('SP-12', 'KO' if vus else 'OK', f'{len(noms)} sources/flux signalés inutilisés ; références dans le code : {vus or "aucune"}')

    # ---------------------------------------------------------------- SP-13 : colonne « Nom » de colSites (relevé : Title affiché « Title »)
    n = 0
    for f in fs:
        for a in fx.appels(f.tk):
            if a.f in ('LookUp', 'Filter', 'CountIf') and a.args and len(a.args[0]) == 1 and a.args[0][0].v in ('colSites', 'locSites'):
                n += sum(1 for p in a.args[1:] for i, t in enumerate(p) if t.t == 'id' and t.v == 'Nom' and (i == 0 or p[i - 1].v != '.'))
    note('SP-13', 'INFO', f'{n} lectures de « Nom » dans colSites (relevé « Liste des sites » : Title|Title, aucune colonne « Nom ») ; '
                          f'Studio : 0 erreur de formule (STUDIO_VERIFICATEUR.md)')

    print('\n'.join(res))


if __name__ == '__main__':
    main()
