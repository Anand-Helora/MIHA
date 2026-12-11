#!/usr/bin/env python3
"""T26 (11/12/2026, « répare les erreurs de performances ») : essai des écritures groupées qui remplacent les ForAll + Patch.

Les formules sont lues dans l'appli assemblée (par défaut rounds/T25/app_genere) et exécutées par l'interprète de T20 B complété par
l'essai A de T21 (rounds/T21/A/essai_a.py : interprete(), dont le Patch groupé) ; les listes SharePoint sont simulées en mémoire
(rien n'est écrit nulle part). Le Patch groupé simulé suit le comportement relevé dans Studio le 10/12 : chaque ligne est écrite ou
refusée pour elle-même ; si une ligne est refusée, l'appel entier rend une erreur.

  J. journal des locaux (inf_lblRejouer : même formule que loc_lblRejouer, rel_btnEcrire et uti_btnGo) :
     J1 toutes les lignes écrites ; J2 une ligne refusée : elle seule reste en attente ; J3 « Réessayer » : elle seule est écrite
     (pas de doublon) ; J4 lecture impossible : rien d'écrit, attente inchangée ; J5 lignes déjà au journal : rien en double.
  U. changement d'utilisation (uti_btnGo) : U1 trois locaux (nom changé, service changé vers une valeur absente de l'index, local modifié
     entre-temps) : HEL-ISE, colLocaux, index (retrait, mise à jour, création), détails Heloise, journal, compte rendu ; U2 un local
     refusé par HEL-ISE ; U3 index en panne ; U4 relecture de l'étage impossible.
  R. influences externes (rel_btnEcrire, gRelire = "infl") : R1 une influence nouvelle et une qui change ; R2 la nouvelle refusée.
  P. contrôle : plus aucun ForAll qui écrit dans ces six formules (même règle que controle_complet P07, en plus simple).

Usage : python3 -B rounds/T26/essai_t26.py [dossier de l'appli]   (doit finir par « Résultat : OK »)"""
import copy
import importlib.util
import os
import re
import sys
from datetime import datetime

import yaml

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..'))
APP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, 'rounds/T25/app_genere')
ERR = []


def doit(c, m):
    if not c:
        ERR.append(m)
        print('  ÉCHEC :', m)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


EA = _charge('essai_a_t21_pour_t26', os.path.join(RACINE, 'rounds/T21/A/essai_a.py'))
pfx, ListeA, RTA = EA.interprete()
AVANT = datetime(2026, 12, 11, 9, 0)
MAINTENANT = datetime(2026, 12, 11, 11, 30)


class Liste(ListeA):
    """Liste simulée : création (Defaults), modification, suppression, refus ciblés (par ID ou par n-ième création)."""

    def __init__(s, nom, lignes):
        super().__init__(nom, lignes)
        s.refus_id = set()          # ID refusés en modification
        s.refus_creation = set()    # rangs (1, 2, …) des créations refusées
        s.n_creation = 0
        s.panne_suppression = None

    def patch(s, base, chg, quand):
        if base.get('__defauts__'):
            s.n_creation += 1
            if s.n_creation in s.refus_creation:
                raise pfx.Err('Le serveur a refusé la création de l\'élément.')
            chg = dict(chg)
            chg.setdefault('Modifié', quand)
            return super().patch(base, chg, quand)
        if base.get('ID') in s.refus_id:
            raise pfx.Err('Accès refusé pour cet élément.')
        for k in chg:                       # les colonnes absentes d'une ligne simulée sont ajoutées (listes réduites à l'essai)
            for l in s.lignes:
                if l['ID'] == base['ID']:
                    l.setdefault(k, None)
        return super().patch(base, chg, quand)

    def retire(s, recs):
        if s.panne_suppression:
            raise pfx.Err(s.panne_suppression)
        ids = {r['ID'] for r in recs}
        s.lignes[:] = [l for l in s.lignes if l['ID'] not in ids]
        s.ecritures.extend(('suppression', i) for i in ids)


class RT(RTA):
    """Complète le runtime : ForAll sur galerie.AllItems (contrôles du modèle par ligne), Collect et Remove sur une liste."""

    def _cle(s, ctl, item):
        if isinstance(item, dict) and 'ID' in item:
            return (ctl.nom, item['ID'])
        return super()._cle(ctl, item)

    def appel(s, f, args, cx):
        if f == 'ForAll' and args and args[0][0] == 'dot' and args[0][2] == 'AllItems' and args[0][1][0] == 'id':
            gal = s.ctls[args[0][1][1]]
            out = []
            for r in s.items(gal):
                c2 = pfx.Ctx(s, r, cx.ctl, cx.portees + [s._rec_portee(r)], cx.comport)
                v = s.eval(args[1], c2)
                out.append(v if isinstance(v, dict) else {'Value': v})
            return out
        if f in ('Collect', 'Remove') and args and args[0][0] == 'id' and isinstance(s.listes.get(args[0][1]), Liste):
            if not cx.comport:
                raise pfx.Err(f'{f} hors comportement')
            liste = s.listes[args[0][1]]
            v = s.eval(args[1], cx)
            recs = v if isinstance(v, list) else [v]
            if f == 'Remove':
                liste.retire(recs)
                return True
            rendu, err = [], None
            for r in recs:
                try:
                    rendu.append(liste.patch({'__defauts__': True}, r, s.maintenant))
                except pfx.Err as e:
                    err = err or e
            if err:
                raise err
            return rendu
        return super().appel(f, args, cx)


def lire_app():
    en = open(os.path.join(APP, 'App.Formulas.en.pfx'), encoding='utf-8').read()
    ecr = {}
    for n in ('Scr_Utilisation', 'Scr_Relire', 'Scr_Local', 'Scr_Influences', 'Scr_ProjMaj'):
        ecr[n] = open(os.path.join(APP, 'screens', f'{n}.yaml'), encoding='utf-8').read()
    return en, ecr


EN, ECR = lire_app()


def prop(ecran, ctl, p='OnSelect'):
    d = yaml.safe_load(ECR[ecran])

    def cherche(lst):
        for it in lst or []:
            for n, c in it.items():
                if n == ctl:
                    return c['Properties'][p]
                r = cherche(c.get('Children'))
                if r:
                    return r
    return cherche(d['Screens'][ecran]['Children'])


def monde(listes, ecrans=('Scr_Utilisation',)):
    rt = RT(EN, [ECR[e] for e in ecrans], listes, maintenant=MAINTENANT)
    rt.courant = ecrans[0]
    return rt


def clic(rt, ctl):
    return rt.execute(rt.ctls[ctl], 'OnSelect')


def jligne(i, lot, titre, champ, avant, apres, local_id=1.0):
    return {'Title': titre, 'LocalID': local_id, 'Site': 'CHJ', 'Champ': champ, 'Avant': avant, 'Apres': apres, 'Motif': 'essai',
            'Origine': 'Modification', 'Lot': lot, 'Demande': '', 'Projet': None}


# ====================================================================== J. journal des locaux
def essai_journal():
    def un(lignes_journal, attente, prepare=None):
        lj = Liste('MIHA - Journal des locaux', lignes_journal)
        if prepare:
            prepare(lj)
        rt = monde([lj], ('Scr_Influences',))
        rt.cols['colJournalAttente'] = copy.deepcopy(attente)
        clic(rt, 'inf_lblRejouer')
        return rt, lj
    att = [jligne(1, '20261211-100000-1', 'CHJ/J/02/001', 'Nom du local', 'A', 'B'),
           jligne(2, '20261211-100000-1', 'CHJ/J/02/001', 'Service', 'X', 'Y'),
           jligne(3, '20261211-101500-2', 'CHJ/J/02/002', 'Nom du local', 'C', 'D', 2.0)]
    rt, lj = un([], att)
    doit(len(lj.lignes) == 3 and not rt.cols['colJournalAttente'] and rt.glob.get('gMsg') == 'Journal écrit.', f'J1 : {len(lj.lignes)} lignes, {rt.glob.get("gMsg")}')
    doit({(l['Lot'], l['Champ']) for l in lj.lignes} == {(a['Lot'], a['Champ']) for a in att}, 'J1 : lots et champs écrits')
    rt, lj = un([], att, lambda l: l.refus_creation.add(2))
    reste = rt.cols['colJournalAttente']
    doit(len(lj.lignes) == 2 and len(reste) == 1 and reste[0]['Champ'] == 'Service' and 'toujours non écrit : 1' in rt.glob.get('gMsg', ''),
         f'J2 : {len(lj.lignes)} écrites, attente {[r["Champ"] for r in reste]}, {rt.glob.get("gMsg")}')
    lj2 = Liste('MIHA - Journal des locaux', copy.deepcopy(lj.lignes))
    rt2 = monde([lj2], ('Scr_Influences',))
    rt2.cols['colJournalAttente'] = copy.deepcopy(att)          # l'attente garde tout (retour perdu) : les deux écrites ne sont pas doublées
    clic(rt2, 'inf_lblRejouer')
    doit(len(lj2.lignes) == 3 and not rt2.cols['colJournalAttente'] and len([e for e in lj2.ecritures if e[0] == 'création']) == 1,
         f'J3/J5 : {len(lj2.lignes)} lignes, {len(lj2.ecritures)} écriture(s)')
    rt, lj = un([], att, lambda l: setattr(l, 'panne_lecture', 'La liste est introuvable.'))
    doit(not lj.lignes and len(rt.cols['colJournalAttente']) == 3, f'J4 : lecture impossible, {len(lj.lignes)} écrites')
    print('J. journal des locaux : toutes écrites ; une refusée reste seule en attente ; « Réessayer » sans doublon ; lecture impossible : rien d\'écrit')


# ====================================================================== U. changement d'utilisation
def local(i, code, nom, serv, surf, mod=AVANT, projet=None):
    return {'ID': float(i), 'Title': code, 'Nom local': nom, 'Service': serv, 'Surface': float(surf), 'Modifié': mod,
            'Modifié par': {'DisplayName': 'essai', 'Email': ''}, 'Project_Info': projet}


def index_ligne(i, nature, valeur, n, m2):
    return {'ID': float(i), 'Title': 'CHJ/J/02', 'Site': 'CHJ', 'Bloc': 'J', 'Etage': '02', 'Nature': nature, 'Valeur': valeur, 'N': float(n),
            'M2': float(m2), 'Lot': 1.0, 'Modifié': AVANT}


def essai_utilisation():
    def un(prepare=None):
        ise = Liste('HEL-ISE', [local(1, 'CHJ/J/02/001', 'Bureau', 'Cardio', 20, projet={'Id': 7.0, 'Value': 'P-7'}),
                                local(2, 'CHJ/J/02/002', 'Salle', 'Cardio', 20),
                                local(3, 'CHJ/J/02/003', 'Local', 'Cardio', 10)])
        idx = Liste('MIHA - Index de recherche', [index_ligne(1, 'Service', 'Cardio', 3, 50), index_ligne(2, 'Nom', 'Bureau', 1, 20),
                                                  index_ligne(3, 'Nom', 'Salle', 1, 20), index_ligne(4, 'Nom', 'Local', 1, 10)])
        dem = Liste('Heloise - Room Change Request', [])
        det = Liste('Heloise - Room Change Request Details', [])
        lj = Liste('MIHA - Journal des locaux', [])
        L = {l.nom: l for l in (ise, idx, dem, det, lj)}
        if prepare:
            prepare(L)
        rt = monde(list(L.values()))
        rt.cols['colLocaux'] = copy.deepcopy(ise.lignes)
        ise.lignes[2]['Modifié'] = datetime(2026, 12, 11, 10, 0)        # local 3 modifié par quelqu'un d'autre depuis l'ouverture
        rt.glob['gUtil'] = [{'ID': l['ID'], 'Code': l['Title'], 'NomAvant': l['Nom local'], 'ServAvant': l['Service']} for l in rt.cols['colLocaux']]
        rt.glob['gEtageVu'] = 'CHJ/J/02/'
        rt.glob['gNav'] = {'Site': 'CHJ'}
        rt.cols['colIdx'] = [{'Site': 'CHJ'}, {'Site': 'KEN'}]
        rt.cols['colIdxLus'] = [{'Value': 'CHJ'}, {'Value': 'KEN'}]
        g = rt.ctls
        rt.saisies[('uti_txtNom', 1.0)] = 'Bureau infirmier'
        rt.saisies[('uti_txtServ', 2.0)] = 'Pneumo'
        rt.saisies[('uti_txtNom', 3.0)] = 'Local 2'
        rt.saisies[(g['uti_txtRaison'].nom, None)] = 'Réorganisation (essai)'
        clic(rt, 'uti_btnGo')
        return rt, L

    def res(rt):
        return {r['Code']: (r['Ok'], r['Note']) for r in rt.cols.get('colRes', [])}

    def idxv(L):
        return sorted((l['Nature'], l['Valeur'], l['N'], l['M2']) for l in L['MIHA - Index de recherche'].lignes)

    rt, L = un()
    ise = {l['ID']: l for l in L['HEL-ISE'].lignes}
    doit(ise[1.0]['Nom local'] == 'Bureau infirmier' and ise[1.0]['Service'] == 'Cardio' and ise[2.0]['Service'] == 'Pneumo' and
         ise[3.0]['Nom local'] == 'Local', f'U1 HEL-ISE : {[(l["Nom local"], l["Service"]) for l in ise.values()]}')
    doit(res(rt) == {'CHJ/J/02/001': (True, 'écrit'), 'CHJ/J/02/002': (True, 'écrit'), 'CHJ/J/02/003': (False, 'modifié entre-temps : non écrit')},
         f'U1 compte rendu : {res(rt)}')
    doit(idxv(L) == sorted([('Service', 'Cardio', 2.0, 30.0), ('Service', 'Pneumo', 1.0, 20.0), ('Nom', 'Bureau infirmier', 1.0, 20.0),
                            ('Nom', 'Salle', 1.0, 20.0), ('Nom', 'Local', 1.0, 10.0)]), f'U1 index : {idxv(L)}')
    loc = {l['ID']: l for l in rt.cols['colLocaux']}
    doit(loc[1.0]['Nom local'] == 'Bureau infirmier' and loc[2.0]['Service'] == 'Pneumo' and loc[1.0]['Modifié'] == MAINTENANT, 'U1 colLocaux relus')
    det = L['Heloise - Room Change Request Details'].lignes
    doit(sorted(d['Room_Number'] for d in det) == ['CHJ/J/02/001', 'CHJ/J/02/002'] and all(d['ID_Request'] == 'M0001' for d in det), f'U1 détails : {det}')
    j = L['MIHA - Journal des locaux'].lignes
    doit(sorted((l['Title'], l['Champ'], l['Avant'], l['Apres']) for l in j) ==
         [('CHJ/J/02/001', 'Nom du local', 'Bureau', 'Bureau infirmier'), ('CHJ/J/02/002', 'Service', 'Cardio', 'Pneumo')] and
         all(l['Demande'] == 'M0001' for l in j) and next(l for l in j if l['Title'] == 'CHJ/J/02/001')['Projet'] == {'Id': 7.0, 'Value': 'P-7'},
         f'U1 journal : {[(l["Title"], l["Champ"], l.get("Projet")) for l in j]}')
    doit(not rt.cols['colJournalAttente'] and rt.glob.get('gMsg') == 'Demande M0001 : 2 locaux modifiés sur 3.', f'U1 message : {rt.glob.get("gMsg")}')
    doit(rt.cols['colIdx'] == [{'Site': 'KEN'}] and rt.cols['colIdxLus'] == [{'Value': 'KEN'}], 'U1 cache de recherche du site vidé')
    doit(len([e for e in L['HEL-ISE'].ecritures]) == 2, f'U1 : {len(L["HEL-ISE"].ecritures)} modification(s) HEL-ISE')

    rt, L = un(lambda L: L['HEL-ISE'].refus_id.add(2.0))
    doit(res(rt)['CHJ/J/02/002'] == (False, 'non modifié') and res(rt)['CHJ/J/02/001'] == (True, 'écrit'), f'U2 compte rendu : {res(rt)}')
    doit(idxv(L) == sorted([('Service', 'Cardio', 3.0, 50.0), ('Nom', 'Bureau infirmier', 1.0, 20.0), ('Nom', 'Salle', 1.0, 20.0),
                            ('Nom', 'Local', 1.0, 10.0)]), f'U2 index : {idxv(L)}')
    doit(len(L['MIHA - Journal des locaux'].lignes) == 1 and len(L['Heloise - Room Change Request Details'].lignes) == 1 and
         rt.glob.get('gMsg') == 'Demande M0001 : 1 local modifié sur 3.', f'U2 : {rt.glob.get("gMsg")}')

    rt, L = un(lambda L: setattr(L['MIHA - Index de recherche'], 'panne_suppression', 'Suppression refusée.'))
    doit(res(rt)['CHJ/J/02/001'] == (True, 'écrit, index non mis à jour') and res(rt)['CHJ/J/02/002'] == (True, 'écrit, index non mis à jour') and
         len(L['MIHA - Journal des locaux'].lignes) == 2, f'U3 compte rendu : {res(rt)}')

    def relecture_en_panne(L):
        ise = L['HEL-ISE']
        lire = ise.lire
        n = {'k': 0}

        def lire2():
            n['k'] += 1
            if n['k'] >= 2:
                raise pfx.Err('Relecture impossible.')
            return lire()
        ise.lire = lire2
    rt, L = un(relecture_en_panne)
    doit(res(rt)['CHJ/J/02/001'] == (True, 'écrit') and res(rt)['CHJ/J/02/002'] == (True, 'écrit') and
         len(L['MIHA - Journal des locaux'].lignes) == 2, f'U4 relecture impossible, Patch sans erreur : {res(rt)}')
    print('U. changement d\'utilisation : HEL-ISE, colLocaux, index (retrait, mise à jour, création), détails, journal et compte rendu ; '
          'un local refusé ; index en panne ; relecture impossible')


# ====================================================================== R. influences externes
def essai_influences():
    def un(prepare=None):
        infl = Liste('HEL-ISE_Influences_Externes', [{'ID': 5.0, 'Title': 'K1|AA', 'Local': {'Id': 1.0, 'Value': 'CHJ/J/02/001'}, 'CodeInfluence': 'AA',
                                                       'InfluenceSelectionnee': {'Id': 10.0, 'Value': 'AA1'}, 'Modifié': AVANT}])
        lj = Liste('MIHA - Journal des locaux', [])
        if prepare:
            prepare(infl)
        rt = monde([infl, lj], ('Scr_Relire',))
        rt.glob.update({'gRelire': 'infl', 'gCleLocal': 'CHJ/J/02/001', 'gLocalID': 1.0, 'gCleInfl': 'K1|', 'gNav': {'Site': 'CHJ'}, 'gProjetID': None,
                        'gLoc': {'Project_Info': None}})
        rt.cols['colRefInfl'] = [{'ID': 10.0, 'TexteAffiché': 'AA1'}, {'ID': 11.0, 'TexteAffiché': 'AA2'}, {'ID': 20.0, 'TexteAffiché': 'BB1'}]
        rt.cols['colInfl'] = copy.deepcopy(infl.lignes)
        rt.cols['colDiff'] = [{'k': 'AA', 'lib': 'AA', 'champ': 'Influence AA', 'Avant': 'AA · 1', 'Apres': 'AA · 2', 'secu': False, 'LigneID': 5.0, 'eRef': 11.0, 'note': ''},
                              {'k': 'BB', 'lib': 'BB', 'champ': 'Influence BB', 'Avant': '', 'Apres': 'BB · 1', 'secu': False, 'LigneID': 0.0, 'eRef': 20.0, 'note': ''}]
        rt.saisies[('rel_ddMotif', None)] = 'Relevé sur place'
        clic(rt, 'rel_btnEcrire')
        return rt, infl, lj
    rt, infl, lj = un()
    v = {l['CodeInfluence']: l['InfluenceSelectionnee']['Id'] for l in infl.lignes}
    doit(v == {'AA': 11.0, 'BB': 20.0} and [r['Ok'] for r in rt.cols['colResI']] == [True, True], f'R1 : {v}, {rt.cols["colResI"]}')
    doit(sorted(l['Champ'] for l in lj.lignes) == ['Influence AA', 'Influence BB'] and not rt.cols['colJournalAttente'] and
         rt.glob.get('gMsg') == '2 influences écrites sur 2 · journal écrit.', f'R1 journal : {rt.glob.get("gMsg")}')
    rt, infl, lj = un(lambda l: l.refus_creation.add(1))
    v = {l['CodeInfluence']: l['InfluenceSelectionnee']['Id'] for l in infl.lignes}
    doit(v == {'AA': 11.0} and {r['k']: r['Ok'] for r in rt.cols['colResI']} == {'AA': True, 'BB': False} and
         [l['Champ'] for l in lj.lignes] == ['Influence AA'] and rt.glob.get('gMsg') == '1 influence écrite sur 2 ; non écrites : BB · journal écrit.',
         f'R2 : {v}, {rt.glob.get("gMsg")}')
    print('R. influences externes : une nouvelle et une modifiée écrites, journal ; la nouvelle refusée : dite non écrite, hors journal')


# ====================================================================== P. plus de ForAll qui écrit
def corps_forall(f):
    out, i = [], 0
    while True:
        i = f.find('ForAll(', i)
        if i < 0:
            return out
        d, j = 0, i + 6
        while j < len(f):
            c = f[j]
            if c == '"':
                j = f.index('"', j + 1)
            elif c == "'":
                j = f.index("'", j + 1)
            elif c == '(':
                d += 1
            elif c == ')':
                d -= 1
                if d == 0:
                    break
            j += 1
        out.append(f[i:j + 1])
        i += 7


def essai_forall():
    lieux = [('Scr_Local', 'loc_lblRejouer'), ('Scr_Utilisation', 'uti_btnGo'), ('Scr_Influences', 'inf_lblRejouer'), ('Scr_Relire', 'rel_btnEcrire'),
             ('Scr_ProjMaj', 'pmj_btnRejouer'), ('Scr_ProjMaj', 'pmj_btnEnregistrer')]
    for e, c in lieux:
        f = prop(e, c)
        # écriture = fonction de comportement, ou Patch/Collect/Remove… dont la cible est une liste ('…') ou une collection (col…) ;
        # Patch(enregistrement, changements) ne fait que composer un enregistrement (ce que Studio ne signale pas)
        mauvais = [b[:80] for b in corps_forall(f) if re.search(r"\b(Patch|Collect|ClearCollect|Remove|RemoveIf|UpdateIf|Clear)\(\s*('|col)", b[7:])
                   or re.search(r'\b(Set|UpdateContext|Navigate|Select)\(', b[7:])]
        doit(not mauvais, f'P : {c} : ForAll qui écrit encore : {mauvais}')
    print(f'P. aucun ForAll ne contient d\'écriture dans les {len(lieux)} formules signalées par Studio')


def main():
    print(f'Appli : {APP}')
    essai_journal()
    essai_utilisation()
    essai_influences()
    essai_forall()
    print('Résultat :', 'OK' if not ERR else f'ÉCHEC ({len(ERR)})')
    return 0 if not ERR else 1


if __name__ == '__main__':
    sys.exit(main())
