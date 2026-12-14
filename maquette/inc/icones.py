# Jeu d'icônes « MIHA · Sécurité incendie » (12/12/2026), au format des icônes bicolores de l'appli (Icones2C, Emblemes) :
# grille 24, trait 1,5 arrondi, deux tracés seulement : d (trait, couleur d'encre) et a (accent, orange chaud de l'appli).
# L'accent marque le point d'attention : la bande de l'extincteur, le chemin d'évacuation, les sorties de l'hydrant,
# les voyants de la centrale, la flamme du degré RF, l'étage choisi dans la coupe.
# Tout est en traits (pas de remplissage), comme IcoSvg et Ico2C : un cercle s'écrit en deux arcs.
# Les icônes déjà présentes dans l'appli (v10) sont reprises telles quelles, avec leur nom d'origine.
import math, os

def C(cx, cy, r):
    return f'M{cx - r:g} {cy:g}a{r:g} {r:g} 0 1 0 {2 * r:g} 0a{r:g} {r:g} 0 1 0 {-2 * r:g} 0'

def cercle_tirets(cx, cy, r, n=8, plein=.58):
    p = ''
    for i in range(n):
        a1 = 2 * math.pi * i / n - math.pi / 2; a2 = a1 + 2 * math.pi / n * plein
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1); x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        p += f'M{x1:.2f} {y1:.2f}A{r:g} {r:g} 0 0 1 {x2:.2f} {y2:.2f}'
    return p

def carre_tirets(x, y, c, n=4, plein=.55):
    p = ''; pas = c / n
    for i in range(n):
        a, b = i * pas, i * pas + pas * plein
        p += f'M{x + a:g} {y:g}h{b - a:g}M{x + c:g} {y + a:g}v{b - a:g}M{x + c - a:g} {y + c:g}h{a - b:g}M{x:g} {y + c - a:g}v{a - b:g}'
    return p

def trefle():
    p = ''
    for a in (90, 210, 330):
        a1, a2 = math.radians(a - 30), math.radians(a + 30)
        def pt(r, t): return f'{12 + r * math.cos(t):.2f} {12 + r * math.sin(t):.2f}'
        p += f'M{pt(3.6, a1)}L{pt(9.2, a1)}A9.2 9.2 0 0 1 {pt(9.2, a2)}L{pt(3.6, a2)}A3.6 3.6 0 0 0 {pt(3.6, a1)}z'
    return p

Q = 'M9.6 9.4a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2-2.4 3.6M12 16.9v.1'
CAL = 'M4 6h16v14H4zM4 10h16M8 4v4M16 4v4'

# clé : (libellé, usage, d, a, origine)   origine : nom dans l'appli (v10) ou « nouvelle »
ICONES = {
    # couches du module
    'flamme': ('Sécurité incendie', 'Emblème du module : menu et fil d\'Ariane', 'M12 21.5c-3.9 0-6.8-2.7-6.8-6.4 0-2.6 1.3-4.4 2.7-6.1.3 1.5 1 2.6 2.1 3.2-.2-3.7 1.4-6.9 4.2-9.2.3 2.6 1.6 4.3 3 6 1.4 1.7 2.6 3.5 2.6 6.1 0 3.7-3 6.4-7.8 6.4z', 'M12 21.5c-1.9 0-3.2-1.3-3.2-3 0-1.9 1.5-3 2.2-4.8 1 .8 1.6 1.6 1.8 2.6.5-.6.8-1.3.9-2.1 1.2 1 2.2 2.3 2.2 4.2 0 1.8-1.5 3.1-3.9 3.1z', 'nouvelle (remplace l\'emblème « incendie » de Emblemes)'),
    'extincteur': ('Extincteur', 'Couche extincteurs, fiche', 'M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6', 'Emblemes « incendie »'),
    'local': ('Local', 'Couche locaux, fiche du local', 'M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3', 'Emblemes « locaux »'),
    'plan': ('Plan d\'évacuation', 'Couche plans', 'M3 4h18v16H3zM3 10.5h6.5V4M14.5 20v-5.5H21' + C(6.4, 15.6, 1.4), 'M8.4 15.6h3.6V8.2h4.6M15 6.4l1.8 1.8-1.8 1.8', 'nouvelle'),
    'hydrant': ('Hydrant', 'Dévidoir mural et sa lance, sans donnée réelle', 'M2 2.5v12M2 8.5h1.2' + C(9, 8.5, 5.8) + C(9, 8.5, 1.6) + 'M9 14.3v1.4c0 1.9 1.4 3.3 3.3 3.3M12.3 16.6h2.7v4.4h-2.7zM15 17.2l3 .7v1.8l-3 .7M13.6 16.6v-1.8h2.8', 'M19.8 18.8h3M19.8 17.7l2.6-1.2M19.8 19.9l2.6 1.2', 'nouvelle'),
    'borne': ('Hydrant extérieur', 'Borne aux abords du site', 'M8.5 21V10h7v11M6.5 21h11M9.2 10V8a2.8 2.8 0 0 1 5.6 0v2M12 4.2v1M10.6 14.2h2.8', 'M8.5 12.6H5.6v3.2h2.9M15.5 12.6h2.9v3.2h-2.9', 'nouvelle'),
    'pression': ('Test HP', 'Essai de pression du dévidoir', 'M12 21a7.5 7.5 0 1 0 0-15 7.5 7.5 0 0 0 0 15zM12 6V3.5M10.2 3.5h3.6M6.9 9.6l1.2 1M17.1 9.6l-1.2 1', 'M12 13.5l3.2-3', 'nouvelle'),
    'acces': ('Accès', 'Dégagement devant l\'appareil', 'M4 20.5h16M6 20.5V6.5h12v14', 'M9.5 13.5h5M12.5 11l2 2.5-2 2.5', 'nouvelle'),
    'centrale': ('Centrale incendie', 'Couche centrales, aucune source', 'M5 3.5h14a1.5 1.5 0 0 1 1.5 1.5v14a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19V5A1.5 1.5 0 0 1 5 3.5zM6.5 6.5h11v4.6h-11zM14.4 14.6h3.1M14.4 17.4h3.1', C(8, 15.9, .9) + C(11.2, 15.9, .9), 'nouvelle'),
    'rf': ('Degré RF', 'Résistance au feu du local', 'M12 3.5l7.5 2.75v5.5c0 4.6-3.2 7.6-7.5 8.75-4.3-1.15-7.5-4.15-7.5-8.75v-5.5z', 'M12 16.4c-1.7 0-2.8-1.1-2.8-2.5 0-1.6 1.2-2.4 1.6-4 .9.8 1.3 1.6 1.3 2.5.6-.4.9-1 1-1.8 1.1.9 1.9 2.1 1.9 3.3 0 1.4-1.2 2.5-3 2.5z', 'nouvelle (bouclier de r_securite)'),
    'produits': ('Produits dangereux', 'Colonne et clé du local', 'M12 2.6l9.4 9.4-9.4 9.4L2.6 12z', 'M10.6 8h2.8M11.1 8v3.1L8.9 15.4h6.2L12.9 11.1V8', 'nouvelle'),
    'rx': ('RX', 'Rayonnements ionisants, colonne et clé du local', trefle(), C(12, 12, 1.4), 'nouvelle'),
    # lieux
    'site': ('Site', 'Tuile du site', 'M4 21V8.5h16V21M8 8.5V4.5h8v4M2.5 21h19M10.2 21v-3.8h3.6V21', 'M12 10.6v4.2M9.9 12.7h4.2', 'nouvelle'),
    'coupe': ('Coupe du site', 'Vue par bloc et par étage', 'M5.5 18.5V7.5l6.5-3.6 6.5 3.6v11M5.5 11h13M5.5 14.7h13M2.5 18.5h19M4 21.4l1.6-2.1M8.2 21.4l1.6-2.1M12.4 21.4l1.6-2.1M16.6 21.4l1.6-2.1', 'M8 11.9h8v1.9H8z', 'nouvelle'),
    'etage': ('Étage', 'Écran de l\'étage', 'M12 3.5l8.5 4.2L12 12 3.5 7.7zM3.5 16.3L12 20.5l8.5-4.2', 'M3.5 12L12 16.3l8.5-4.3', 'nouvelle'),
    'tournee': ('Tournée', 'Feuille A4 à imprimer', 'M6.5 4.5h11A1.5 1.5 0 0 1 19 6v14a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 5 20V6a1.5 1.5 0 0 1 1.5-1.5zM9 4.5V3h6v1.5M13.4 10.5h3M13.4 15.9h3', 'M8 10.2l1.3 1.3 2.4-2.6M8 15.6l1.3 1.3 2.4-2.6', 'nouvelle'),
    # statuts encodés (une couleur, celle du contexte)
    'disparu': ('Disparu', 'Statut encodé : appareil absent', cercle_tirets(12, 12, 8.4, n=4, plein=.6) + 'M8.6 15.4l6.8-6.8', '', 'nouvelle'),
    'expire': ('Nok expiré', 'Statut encodé, date dépassée', 'M7 3h10M7 21h10M8.2 3v2.6c0 2.2 3.8 4.3 3.8 6.4s-3.8 4.2-3.8 6.4V21M15.8 3v2.6c0 2.2-3.8 4.3-3.8 6.4s3.8 4.2 3.8 6.4V21M10 18.6h4', '', 'nouvelle'),
    'nok': ('Nok', 'Statut encodé, autre motif', 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM9 9l6 6M15 9l-6 6', '', 'IcoTab « annuler », recopiée pour l\'épaisseur'),
    'ok': ('Ok', 'Statut encodé', 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8.3 12.3l2.6 2.6 4.9-5.3', '', 'nouvelle (cercle de « annuler », coche de « valider »)'),
    'sans_fiche': ('Sans fiche', 'Étage ou surface sans donnée', carre_tirets(4, 4, 16), 'M7 13l6-6M7 19l12-12M13 19l6-6', 'nouvelle'),
    # agents
    'poudre': ('Poudre', 'Type d\'agent', ''.join(C(x, y, .8) for x, y in [(7, 7.5), (12, 5.5), (17, 7.5), (9.5, 11.5), (14.5, 11.5), (7, 15.5), (12, 17.5), (17, 15.5), (12, 11.5)]), '', 'nouvelle'),
    'co2': ('CO2', 'Type d\'agent', 'M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9M9.6 4.6L12 6.6l2.4-2M9.6 19.4l2.4-2 2.4 2', '', 'nouvelle'),
    'mousse': ('Mousse', 'Type d\'agent', C(8.6, 14.4, 4.6) + C(15.8, 9, 3.4) + C(16.8, 17.4, 2.4) + C(8, 5.8, 1.6), '', 'nouvelle'),
    'inconnu': ('À vérifier', 'Type d\'agent inconnu ou à vérifier', 'M7 4h10a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3z' + Q, '', 'nouvelle'),
    # clés de la fiche
    'date': ('Date', 'Création, péremption, contrôle', CAL, 'M14.5 14.5h2v2h-2z', 'IcoTab « calendrier » et un jour en accent'),
    'photo': ('Photo', 'Cadre photo de la fiche', 'M4.6 6.5h14.8a1.6 1.6 0 0 1 1.6 1.6v10.3a1.6 1.6 0 0 1-1.6 1.6H4.6A1.6 1.6 0 0 1 3 18.4V8.1a1.6 1.6 0 0 1 1.6-1.6zM8.4 6.5l1.5-2.6h4.2l1.5 2.6', C(12, 13, 3.4), 'nouvelle'),
    'benor': ('Benor', 'Label de l\'appareil', C(12, 9.4, 5.6) + 'M9.2 14.4L7.8 21l4.2-2.4 4.2 2.4-1.4-6.6', 'M9.7 9.5l1.6 1.6 3-3.1', 'nouvelle'),
    'cartouche': ('Cartouche', 'Cartouche de l\'appareil', 'M9.2 21V10.4a2.8 2.8 0 0 1 5.6 0V21zM10.6 7.6V4h2.8v3.6M9.6 3h4.8', 'M9.2 14h5.6', 'nouvelle'),
    'responsables': ('Responsables', 'Responsables du site', C(9, 8, 3.4) + 'M2.8 20c0-3.5 2.8-5.9 6.2-5.9s6.2 2.4 6.2 5.9', 'M15.4 4.9a3.4 3.4 0 0 1 0 6.3M17.6 14.5c2 .8 3.6 2.7 3.6 5.5', 'nouvelle'),
    'carte_site': ('Carte d\'identité du site', 'Fiche du site', 'M3.5 6.5h17v11h-17zM8.5 12a1.75 1.75 0 1 0 0-3.5 1.75 1.75 0 0 0 0 3.5zM5.75 15.5c.45-1.4 1.5-2.2 2.75-2.2s2.3.8 2.75 2.2M13.5 13.5h3.5', 'M13.5 10.5h4.5', 'Icones2C « r_identite »'),
    # sources et lecture
    'cadenas': ('Lecture seule', 'MIHA consulte, n\'écrit rien', 'M7.5 11V8.5a4.5 4.5 0 0 1 9 0V11M5.5 11h13v9.5h-13z', 'M12 14.5V17', 'Icones2C « cadenas »'),
    'liste': ('Liste lue', 'Source SharePoint lue', 'M8.5 6h11.5M8.5 12h11.5M8.5 18h11.5', C(4.5, 6, .7) + C(4.5, 12, .7) + C(4.5, 18, .7), 'nouvelle'),
    'liste_non_lue': ('Liste non lue', 'Source en échec', 'M8.5 6h11.5M8.5 12h6M8.5 18h3.5' + C(4.5, 6, .7) + C(4.5, 12, .7) + C(4.5, 18, .7), 'M16 15l5 5M21 15l-5 5', 'nouvelle'),
    'flux': ('Flux de nuit', 'Comptage nocturne (proposition P5)', 'M19.5 14.5A8.5 8.5 0 0 1 9.5 4.5a8.5 8.5 0 1 0 10 10z', 'M16.5 3.5v4M14.5 5.5h4', 'nouvelle'),
    'pdf_plan': ('PDF de plan', 'Fichier du dossier Évacuation', 'M6 3h8l4 4v14H6zM14 3v4h4', 'M9 11.5h6v6H9zM12 11.5v3h3', 'IcoTab « fichier » et un plan en accent'),
    'fichier': ('Fichier', 'Fichier constaté hors MIHA', 'M6 3h8l4 4v14H6zM14 3v4h4', '', 'IcoTab « fichier »'),
    'dossier': ('Dossier', 'Dossier SharePoint', 'M3 7a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v9.5a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z', '', 'nouvelle'),
    'dossier_vide': ('Dossier sans plan', 'Dossier connu, aucun plan', 'M3 7a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v9.5a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z', 'M9.5 12.2l5 4.6M14.5 12.2l-5 4.6', 'nouvelle'),
    'telecharger': ('Télécharger', 'Paquet de plans (zip fait par SharePoint)', 'M12 4v11M8 11l4 4 4-4M5 14v6h14v-6', '', 'nouvelle (« exporter » de l\'appli, flèche vers le bas)'),
    'lien': ('Ouvrir hors MIHA', 'Lien vers SharePoint', 'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6', '', 'IcoTab « lien »'),
    # actions et repères
    'imprimer': ('Imprimer', 'Print() de l\'écran A4', 'M7 9V3.75h10V9M7 17H4.5V9h15v8H17M7 13.5h10v6.75H7z', 'M9.5 16.75h5', 'Icones2C « x_imprimer »'),
    'tri': ('Trié', 'Listes triées', 'M7 4v16M3.5 16.5L7 20l3.5-3.5M13.5 11h5M13.5 16h3', 'M13.5 6h7', 'nouvelle'),
    'filtre': ('Filtrer', 'Filtres', 'M3.5 5h17l-6.5 8v6l-4 2v-8z', '', 'nouvelle'),
    'sources': ('Sources et définitions', 'Panneau d\'aide', 'M4 19.5V4.5A1.5 1.5 0 0 1 5.5 3H19v15H5.5A1.5 1.5 0 0 0 4 19.5zM4 19.5A1.5 1.5 0 0 0 5.5 21H19v-3', 'M8 7.5h7M8 11h5', 'nouvelle'),
    'info': ('Information', 'Note de couverture', 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8v.5', '', 'IcoTab « info »'),
    'alerte': ('Alerte', 'Source non lue', 'M12 4 3 20h18zM12 10v4M12 17v.5', '', 'IcoTab « alerte »'),
    'actualiser': ('Réessayer', 'Relire la source', 'M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5', '', 'IcoTab « actualiser »'),
    'recherche': ('Rechercher', 'Aller à', 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5', '', 'IcoTab « recherche »'),
    'suivant': ('Ouvrir', 'Ligne repliée, lien de liste', 'M9 6l6 6-6 6', '', 'IcoTab « suivant »'),
}
GROUPES = [('Couches du module', ['flamme', 'extincteur', 'local', 'plan', 'hydrant', 'borne', 'centrale', 'rf', 'produits', 'rx']),
           ('Lieux et vues', ['site', 'coupe', 'etage', 'tournee']),
           ('Statuts encodés', ['disparu', 'expire', 'nok', 'ok', 'sans_fiche']),
           ('Agents', ['poudre', 'co2', 'mousse', 'inconnu']),
           ('Clés de la fiche', ['date', 'photo', 'benor', 'cartouche', 'pression', 'acces', 'responsables', 'carte_site']),
           ('Sources', ['cadenas', 'liste', 'liste_non_lue', 'flux', 'pdf_plan', 'fichier', 'dossier', 'dossier_vide', 'telecharger', 'lien']),
           ('Actions et repères', ['imprimer', 'tri', 'filtre', 'sources', 'info', 'alerte', 'actualiser', 'recherche', 'suivant'])]
assert sorted(sum((g for _, g in GROUPES), [])) == sorted(ICONES)
ACCENT = '#E39A4B'

def svg(nom, trait, accent=None, t=16, sw=1.5):
    """Même rendu que Ico2C : deux tracés, trait 1,5. Pour un statut (sans accent), tout prend la couleur du trait."""
    _, _, d, a, _ = ICONES[nom]
    return (f'<svg aria-hidden="true" width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" '
            f'style="flex-shrink: 0; display: block"><path d="{d}" stroke="{trait}"></path>' + (f'<path d="{a}" stroke="{accent or ACCENT}"></path>' if a else '') + '</svg>')

def fichier_svg(nom, trait='#E4EEEE', accent=ACCENT):
    _, _, d, a, _ = ICONES[nom]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{d}" stroke="{trait}"/>' + (f'<path d="{a}" stroke="{accent}"/>' if a else '') + '</svg>\n')

def nouvelles():
    return [k for k, v in ICONES.items() if v[4].startswith('nouvelle') or ' accent' in v[4] or 'recopiée' in v[4]]

# nom dans la maquette : clé dans l'appli, pour les 13 icônes reprises sans changement
REPRISES = {'extincteur': 'incendie', 'local': 'locaux', 'carte_site': 'r_identite', 'cadenas': 'cadenas', 'fichier': 'fichier', 'lien': 'lien', 'imprimer': 'x_imprimer', 'info': 'info', 'alerte': 'alerte', 'actualiser': 'actualiser', 'recherche': 'recherche', 'suivant': 'suivant'}

def pfx():
    """Formules nommées à coller dans App.Formulas (locale FR), au format de Icones2C ; seulement les nouvelles ou complétées.
    IcoInc prend l'épaisseur du trait, omet un accent vide et se replie sur les icônes de l'appli (Ico2C, puis IcoMetier)."""
    lignes = [f'  {{k: "i_{k}"; d: "{ICONES[k][2]}"; a: "{ICONES[k][3]}"}}' for k in nouvelles()]
    return ('//=========== Sécurité incendie : icônes bicolores (même format que Icones2C), proposition du 12/12/2026, non collée ===========\n'
            '// Reprises sans changement, appelées par leur nom dans l\'appli : ' + ', '.join(f'{k} = « {v} »' for k, v in REPRISES.items()) + '\n'
            'IconesInc = Table(\n' + ';\n'.join(lignes) + '\n);;\n'
            'IcoInc(cle: Text; trait: Text; accent: Text; ep: Number): Text = With({e: LookUp(IconesInc; k = cle)}; If(IsBlank(e); '
            'If(IsBlank(LookUp(Icones2C; k = cle)); IcoMetier(cle; cle; trait; accent); Ico2C(cle; trait; accent)); '
            '"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke-width=\'" & Nb(ep) & "\' '
            'stroke-linecap=\'round\' stroke-linejoin=\'round\'>" & "<path d=\'" & e.d & "\' stroke=\'" & trait & "\'/>" & '
            'If(IsBlank(e.a); ""; "<path d=\'" & e.a & "\' stroke=\'" & accent & "\'/>") & "</svg>")));;\n')

if __name__ == '__main__':
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icones')
    os.makedirs(dest, exist_ok=True)
    for f in os.listdir(dest):
        if f.endswith('.svg') or f == 'IconesInc.fr.pfx':
            os.remove(os.path.join(dest, f))
    for n in ICONES:
        open(os.path.join(dest, n + '.svg'), 'w', encoding='utf-8').write(fichier_svg(n))
    open(os.path.join(dest, 'IconesInc.fr.pfx'), 'w', encoding='utf-8').write(pfx())
    print(len(ICONES), 'icônes,', len(nouvelles()), 'dans IconesInc, écrites dans', dest)
