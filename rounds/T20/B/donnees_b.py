"""MIHA, T20, table B : la liste « MIHA - Paramètres » telle qu'elle est décrite (essai et maquettes), sans SharePoint.

Valeurs, défauts, types, unités, groupes et « modifiable » : docs/T12_journal_sharepoint.md (création du 9/12, 20 h 25 - 20 h 30 ;
10e ligne à 20 h 58), rounds/T18/C/SCHEMA_SHAREPOINT.md §3 ; ID 1 à 10 dans cet ordre (relevé de l'arbitre, rounds/T20/CONSIGNE.md). Ce qui n'est écrit nulle part et que la maquette doit pourtant montrer :
  - les descriptions : reprises mot pour mot des maquettes T18 A (A5, A5b, A5c) ou de la colonne « Imprimé dans le classeur comme »
    du schéma ; la liste réelle a ses propres descriptions, que l'écran affiche telles quelles ;
  - l'heure exacte de chaque ligne : 20:30 (fin de la création), 20:58 pour ClotureRecenteMois ; l'auteur : Anand Reckem ;
Réponses d'Anand (22 h 17) : Justificatif et AdresseMIHA passent à Modifiable = Non (l'arbitre change la liste et renseigne l'adresse).
TEST ajoute six lignes qui n'existent pas, pour l'essai seulement : clé inconnue sans groupe, type inconnu, Choix sans options,
deux valeurs mal saisies, un texte modifiable."""
from datetime import datetime

DESC = {
    'Projets.SeuilEngage': 'Signalé quand engagé > budget × (1 + seuil). Avec 0 %, tout dépassement est signalé.',
    'Projets.SeuilEstimation': ('Signalé quand estimation revue > budget × (1 + seuil), si les deux montants existent et que le budget '
                                'dépasse 0 €.'),
    'Projets.FactureSupEngage': 'Facturé > engagé : à vérifier.',
    'Projets.Budget0AVerifier': 'Budget à 0 € avec une estimation : toujours, sans interprétation (règle fixe).',
    'Projets.SuiviAncienJours': ("Signaler un projet dont le dernier suivi budgétaire date de plus de N jours. Désactivé : la périodicité "
                                 "du fichier de contrôle n'est pas encore connue."),
    'Projets.PlanningHorizonMois': '0 = calé sur les dates, N = les N derniers mois.',
    'Projets.ClotureRecenteMois': 'Période des « clôturés depuis peu » du planning.',
    'Projets.Justificatif': "Demandé quand un montant monte ou baisse ; l'enregistrement n'est jamais bloqué.",
    'Projets.LignesFictives': 'Exclues de tous les calculs et du classeur. Masquées dans la vue projet, affichables à la demande.',
    'Projets.AdresseMIHA': 'Adresse de MIHA (vue projet) : le classeur pose sur chaque n° un lien vers la vue projet.',
    # essai seulement : description très longue, qui doit être coupée en « … » sur 3 lignes
    'Projets.Nouveau': ' '.join(['Description d\'essai beaucoup trop longue pour la ligne, répétée pour dépasser trois lignes.'] * 4),
}
# (clé, valeur, défaut, type, unité, groupe, modifiable, heure)
REGLAGES = [
    ('Projets.SeuilEstimation', '0.10', '0.10', 'Pourcentage', '%', "Points d'attention", True, (20, 30)),
    ('Projets.SeuilEngage', '0', '0', 'Pourcentage', '%', "Points d'attention", True, (20, 30)),
    ('Projets.FactureSupEngage', 'Oui', 'Oui', 'Oui/Non', None, "Points d'attention", True, (20, 30)),
    ('Projets.Budget0AVerifier', 'Oui', 'Oui', 'Oui/Non', None, "Points d'attention", False, (20, 30)),
    ('Projets.SuiviAncienJours', None, None, 'Nombre', 'jours', 'Suivi et planning', True, (20, 30)),
    ('Projets.PlanningHorizonMois', '0', '0', 'Nombre', 'mois', 'Suivi et planning', True, (20, 30)),
    ('Projets.Justificatif', 'Demandé', 'Demandé', 'Choix', None, 'Journal', False, (20, 30)),     # règle fixe (Anand, 22 h 17)
    ('Projets.LignesFictives', 'Exclues', 'Exclues', 'Texte', None, 'Journal', False, (20, 30)),
    ('Projets.AdresseMIHA', None, None, 'Texte', None, 'Export', False, (20, 30)),             # renseignée par l'arbitre (22 h 17)
    ('Projets.ClotureRecenteMois', '12', '12', 'Nombre', 'mois', 'Suivi et planning', True, (20, 58)),
]
TEST = [
    ('Projets.Nouveau', '3', '3', 'Nombre', 'jours', None, True, (21, 0)),
    ('Projets.Echeance', '2027-01-01', None, 'Date', None, 'Export', True, (21, 0)),
    ('Projets.AutreChoix', 'A', 'A', 'Choix', None, 'Journal', True, (21, 0)),
    ('Projets.SaisieVirgule', '0,15', '0.10', 'Pourcentage', '%', 'Export', True, (21, 0)),
    ('Projets.SaisieEntiere', '10', '0.10', 'Pourcentage', '%', 'Export', True, (21, 0)),
    ('Projets.TexteEssai', None, None, 'Texte', None, 'Export', True, (21, 0)),
]


def lignes(test=False, module='Projets'):
    out = []
    for i, (cle, val, defaut, typ, unite, groupe, modif, (h, mi)) in enumerate(REGLAGES + (TEST if test else []), 1):
        out.append({
            'ID': float(i), 'Title': cle, 'Valeur': val, 'Valeur par défaut': defaut, 'Type': {'Value': typ}, 'Unité': unite,
            'Module': {'Value': module}, 'Groupe': None if groupe is None else {'Value': groupe}, 'Modifiable': modif,
            'Description': DESC.get(cle, ''), 'Modifié': datetime(2026, 12, 9, h, mi), 'Modifié par': {'DisplayName': 'Anand Reckem', 'Email': ''},
        })
    return out
