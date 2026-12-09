"""MIHA, T21, table B : BOUCHON de la couche de données et de calcul de la table A (essai de B seulement, jamais livré à l'arbitre).

Il écrit, d'après le contrat commun de rounds/T21/CONSIGNE.md, les noms réservés à A dont B a besoin pour s'essayer :
  colProj (chargée par ProjetsCharger), gProj, gProjLu, gProjEtat, ProjetsCharger(relire), ProjPhaseRang, ProjCrans, ProjEnCours,
  ProjRegle (A à D, seuils lus dans colParam), ProjBassin, ProjMontant, ProjCouv.
Ce n'est PAS la proposition de A : seulement une version plausible, assez fidèle au contrat pour que les écrans de B s'exécutent.
Au tour 2, B s'essaie avec le vrai rounds/T21/A/t21_a.py (essai_b.py --avec-a).

Données de simulation (lecture seule) :
  - rounds/T17/data/projets_actifs.json (119 projets en cours : n°, site, intitulé, phase, N° FM, 4 montants) ;
  - rounds/T17/data/dates_projets.json (Début et Fin des 37 projets datés), suivi_au.json (« Suivi budgétaire au » des 70 suivis) ;
  - rounds/T18/CONSIGNE.md (relevé de 20 h 55) : 53 projets Clôturé, dont un seul daté (000011, CHJ, du 31/12/2024 au 01/03/2025).
    Les 52 autres clôturés ne sont connus que par leur nombre : ils entrent ici SANS site, sans intitulé et sans date (n° « CLO-k »),
    pour que les comptes « sur 53 » soient justes ; avec un filtre d'hôpital, leur répartition n'est pas connue (dit dans PROPOSITION.md).
  - « MIHA - Paramètres » : rounds/T20/B/donnees_b.py (10 lignes décrites).
Les projets Idée, Annulé, Suspendu et sans statut (104 lignes) ne sont pas dans les fichiers : aucun écran de B ne les montre."""
import importlib.util
import json
import os
from datetime import datetime

DATA = '/home/claude/norah/rounds/T17/data'
NOMS = ('colProj', 'gProj', 'gProjLu', 'gProjEtat', 'ProjetsCharger', 'ProjPhaseRang', 'ProjCrans', 'ProjEnCours', 'ProjRegle',
        'ProjBassin', 'ProjMontant', 'ProjCouv', 'colProjJournal', 'colProjJustif')

FORMULES = r'''
//=========== BOUCHON de la couche A (essai de la table B, jamais livré) ===========
TProj := Type({ID: Number, Num: Text, FM: Text, Intitule: Text, Phase: Text, Site: Text, Bassin: Text, Budget: Number, Estim: Number, Engage: Number, Facture: Number, Debut: Date, Fin: Date, SuiviAu: Date, Source: Text, Le: DateTime});
ProjPhases = Table({Phase: "Faisabilité", Rang: 1}, {Phase: "Programmation", Rang: 2}, {Phase: "Projet", Rang: 3}, {Phase: "Exécution", Rang: 4}, {Phase: "Clôturé", Rang: 5});
ProjPhaseRang(phase: Text): Number = Coalesce(LookUp(ProjPhases, Phase = phase, Rang), 0);
ProjCrans(phase: Text): Number = If(ProjPhaseRang(phase) > 4, 4, ProjPhaseRang(phase));
ProjEnCours(phase: Text): Boolean = phase = "Faisabilité" || phase = "Programmation" || phase = "Projet" || phase = "Exécution";
ProjBassin(site: Text): Text = Switch(site, "CHJ", "Est", "CHL", "Est", "CHN", "Est", "CHT", "Est", "KEN", "Ouest", "CON", "Ouest", "CHW", "Ouest", "LNI", "Ouest", "");
ProjMontant(v: Number): Text = If(IsBlank(v), "non renseigné", Substitute(Text(v, "#,##0", "en-US"), ",", " ") & " €");
ProjCouv(n: Number, N: Number): Text = n & "/" & N & " renseignés";
ProjSeuil(cle: Text): Number = ParamNombre(LookUp(colParam, Cle = cle, Valeur));
ProjRegle(lettre: Text, p: TProj): Boolean = Switch(lettre,
  "A", !IsBlank(p.Engage) && !IsBlank(p.Budget) && p.Budget > 0 && !IsBlank(ProjSeuil("Projets.SeuilEngage")) && p.Engage > p.Budget * (1 + ProjSeuil("Projets.SeuilEngage")),
  "B", !IsBlank(p.Estim) && !IsBlank(p.Budget) && p.Budget > 0 && !IsBlank(ProjSeuil("Projets.SeuilEstimation")) && p.Estim > p.Budget * (1 + ProjSeuil("Projets.SeuilEstimation")),
  "C", (!IsBlank(p.Budget) && p.Budget = 0 && !IsBlank(p.Estim)) || (!IsBlank(p.Facture) && !IsBlank(p.Engage) && p.Facture > p.Engage),
  "D", p.Phase = "Exécution" && IsBlank(p.Budget) && IsBlank(p.Estim) && IsBlank(p.Engage) && IsBlank(p.Facture),
  false);
ProjetsCharger(relire: Boolean): Void = {
  If(relire || gProjEtat <> "pret",
    Set(gProjEtat, "lecture");
    If(IsBlank(gProj), Set(gProj, {Site: "", Bassin: "", Phase: "", Regle: "", Vue: ""}));
    IfError(
      ClearCollect(colProj, ForAll(Filter('Liste des projets', 'Nature de ligne'.Value = "Projet") As s,
        {ID: s.ID, Num: s.Title, FM: s.NumFM, Intitule: s.Description, Phase: s.Statut.Value, Site: s.Site.Value, Bassin: ProjBassin(s.Site.Value),
         Budget: s.'Budget TVAC', Estim: s.'Estimation revue TVAC', Engage: s.'Engagé réel TVAC', Facture: s.'Facturé TVAC',
         Debut: s.'Début', Fin: s.Fin, SuiviAu: s.'Suivi budgétaire au', Source: s.'Source du suivi', Le: s.'Modifié'}));
      ClearCollect(colParam, ForAll(Filter('MIHA - Paramètres', Module.Value = "Projets") As s, {Cle: s.Title, Valeur: s.Valeur}));
      Set(gProjLu, Now()); Set(gProjEtat, "pret"),
      Clear(colProj); Set(gProjEtat, "erreur")))
};
'''


def formules(en):
    for n in NOMS:
        assert f'\n{n}' not in en and f'{n}(' not in en, f'bouchon : {n} déjà dans App.Formulas'
    return en + FORMULES


def ecran(nom, y):
    return y


def nouveaux():
    return []


# ====================================================================== listes simulées
def _d(s):
    return None if not s else datetime.strptime(s, '%Y-%m-%d')


def liste_projets(dates=None, suivi=None, projets=None):
    """Lignes de « Liste des projets » (noms affichés de Power Apps), nature Projet : 119 en cours + 53 clôturés (voir l'en-tête)."""
    projets = projets if projets is not None else json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8'))
    dates = dates if dates is not None else json.load(open(f'{DATA}/dates_projets.json', encoding='utf-8'))
    suivi = suivi if suivi is not None else json.load(open(f'{DATA}/suivi_au.json', encoding='utf-8'))
    out = []
    for i, p in enumerate(projets, 1):
        d = dates.get(p['id'], {})
        out.append({'ID': float(i), 'Title': p['id'], 'NumFM': p['fm'] or None, 'Description': p['title'], 'Statut': {'Value': p['phase']},
                    'Site': {'Value': p['site']}, 'Budget TVAC': p['budget'], 'Estimation revue TVAC': p['revised'],
                    'Engagé réel TVAC': p['engaged'], 'Facturé TVAC': p['invoiced'], 'Début': _d(d.get('debut')), 'Fin': _d(d.get('fin')),
                    'Suivi budgétaire au': _d(suivi.get(p['id'])), 'Source du suivi': None, 'Nature de ligne': {'Value': 'Projet'},
                    'Modifié': datetime(2026, 12, 8, 14, 0)})
    n = len(out)
    out.append({'ID': float(n + 1), 'Title': '000011', 'NumFM': None, 'Description': 'A +3 : HDJ MED/CHIRURGICAL', 'Statut': {'Value': 'Clôturé'},
                'Site': {'Value': 'CHJ'}, 'Budget TVAC': None, 'Estimation revue TVAC': None, 'Engagé réel TVAC': None, 'Facturé TVAC': None,
                'Début': datetime(2024, 12, 31), 'Fin': datetime(2025, 3, 1), 'Suivi budgétaire au': None, 'Source du suivi': None,
                'Nature de ligne': {'Value': 'Projet'}, 'Modifié': datetime(2026, 12, 8, 14, 0)})
    for k in range(1, 53):
        out.append({'ID': float(n + 1 + k), 'Title': f'CLO-{k:02d}', 'NumFM': None, 'Description': None, 'Statut': {'Value': 'Clôturé'},
                    'Site': {'Value': None}, 'Budget TVAC': None, 'Estimation revue TVAC': None, 'Engagé réel TVAC': None, 'Facturé TVAC': None,
                    'Début': None, 'Fin': None, 'Suivi budgétaire au': None, 'Source du suivi': None, 'Nature de ligne': {'Value': 'Projet'},
                    'Modifié': datetime(2026, 12, 8, 14, 0)})
    return out


def liste_parametres(**chg):
    """« MIHA - Paramètres » (rounds/T20/B/donnees_b.py) ; chg : {clé : nouvelle valeur} pour les états d'essai."""
    s = importlib.util.spec_from_file_location('donnees_t20b', '/home/claude/norah/rounds/T20/B/donnees_b.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    out = m.lignes()
    for r in out:
        if r['Title'] in chg:
            r['Valeur'] = chg[r['Title']]
    return out


if __name__ == '__main__':
    l = liste_projets()
    print(len(l), 'lignes ;', sum(1 for r in l if r['Statut']['Value'] == 'Clôturé'), 'clôturés ;', os.path.basename(__file__))
