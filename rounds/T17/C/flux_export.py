"""T17 table C, tour 2 : schéma du flux Power Automate « MIHA_Projets_ExportExcel » (SVG puis PNG par Playwright).
Écrit rounds/T17/C/flux_export_excel.svg. Aucune donnée chiffrée inventée : les durées affichées sont marquées « estimation »."""
import os
ICI = os.path.dirname(os.path.abspath(__file__))
P = dict(Fond='#0E1B1D', Surface='#15272A', Trait='#26393C', TraitFort='#3A5457', Encre='#E4EEEE', Encre2='#A3B8BA',
         Accent='#2BB5AF', AccentTexte='#5FD0CA', Chaud='#E39A4B', Danger='#F2867D', Marque='#073A43', Succes='#5CC98D')
F = "font-family='Segoe UI, Inter, sans-serif'"
o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768' {F}>",
     "<defs><marker id='f' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
     f"<path d='M0 0L10 5L0 10z' fill='{P['Encre2']}'/></marker>"
     "<marker id='fc' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
     f"<path d='M0 0L10 5L0 10z' fill='{P['Chaud']}'/></marker></defs>",
     f"<rect width='1366' height='768' fill='{P['Fond']}'/>",
     f"<rect width='1366' height='56' fill='{P['Marque']}'/>",
     f"<text x='24' y='35' font-size='18' font-weight='600' fill='#fff'>Flux Power Automate « MIHA_Projets_ExportExcel » : export Excel orienté direction</text>",
     f"<text x='1342' y='35' font-size='12' text-anchor='end' fill='{P['Encre2']}'>table C · T17 · schéma de principe, connecteurs standard</text>"]


def t(x, y, s, taille=12, c=None, g=False, a='start'):
    s = s.replace('<', '&lt;').replace('>', '&gt;')
    o.append(f"<text x='{x}' y='{y}' font-size='{taille}' fill='{c or P['Encre']}'{' font-weight=\"600\"' if g else ''} text-anchor='{a}'>{s}</text>")


def boite(x, y, w, h, titre, sous='', bord=None, num=None, fond=None):
    o.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{fond or P['Surface']}' stroke='{bord or P['TraitFort']}' stroke-width='1'/>")
    dx = 10
    if num is not None:
        o.append(f"<circle cx='{x + 16}' cy='{y + h / 2}' r='10' fill='none' stroke='{P['AccentTexte']}' stroke-width='1.5'/>")
        t(x + 16, y + h / 2 + 4, num, 11, P['AccentTexte'], True, 'middle')
        dx = 34
    if sous:
        t(x + dx, y + h / 2 - 3, titre, 12.5, None, True)
        t(x + dx, y + h / 2 + 13, sous, 11, P['Encre2'])
    else:
        t(x + dx, y + h / 2 + 4, titre, 12.5, None, True)


def fleche(x1, y1, x2, y2, chaud=False, tiret=False):
    c = P['Chaud'] if chaud else P['Encre2']
    o.append(f"<path d='M{x1} {y1}L{x2} {y2}' stroke='{c}' stroke-width='1.3' fill='none'{' stroke-dasharray=\"4 4\"' if tiret else ''} "
             f"marker-end='url(#{'fc' if chaud else 'f'})'/>")


# ---------------- colonnes
t(40, 88, 'MIHA (Power Apps)', 13, P['AccentTexte'], True)
t(372, 88, 'Flux (Power Automate, déclencheur Power Apps V2)', 13, P['AccentTexte'], True)
t(1010, 88, 'SharePoint · Excel · Outlook', 13, P['AccentTexte'], True)
for x in (340, 985):
    o.append(f"<path d='M{x} 72V752' stroke='{P['Trait']}'/>")

# ---------------- Power Apps
boite(40, 104, 280, 52, 'Panneau « Exporter vers Excel »', 'portée, feuilles, mail : choix')
boite(40, 172, 280, 72, 'MIHA_Projets_ExportExcel.Run(…)', 'portée, libellé, filtres, projets (JSON),')
t(50, 235, 'synthèse (JSON), ids, date du suivi, mail', 11, P['Encre2'])
fleche(180, 156, 180, 172)
boite(40, 262, 280, 52, 'Set(gExport; résultat) : id de l\'export', 'réponse en quelques secondes')
boite(40, 334, 280, 66, 'Minuterie 3 s (tant que « En cours »)', "LookUp('Journal des exports'; ID = id)")
fleche(180, 314, 180, 334)
# états
for i, (titre, sous, c) in enumerate([('En cours', 'étape n / 5 · durée mm:ss', P['AccentTexte']),
                                       ('Prêt', 'Ouvrir dans Excel · Copier le lien', P['Succes']),
                                       ('Erreur', 'message du flux · Réessayer', P['Danger'])]):
    y = 424 + i * 62
    boite(40, y, 280, 48, titre, sous, bord=c)
    fleche(180, 400 if i == 0 else y - 14, 180, y) if i == 0 else None
o.append(f"<path d='M28 448V598' stroke='{P['TraitFort']}' stroke-dasharray='3 3'/>")
boite(40, 618, 280, 52, 'Historique des exports', '10 derniers, Filter(auteur = moi)')
t(40, 700, 'Les filtres affichés partent avec l\'export :', 11, P['Encre2'])
t(40, 714, 'ce que l\'on voit est ce que l\'on exporte.', 11, P['Encre2'])

# ---------------- Flux
X, W = 372, 586
boite(X, 104, W, 40, 'Déclencheur Power Apps (V2) · auteur lu dans l\'en-tête x-ms-user-email', num='1')
boite(X, 152, W, 40, 'Initialiser : début, nom du fichier, dossier Exports MIHA/aaaa', num='2')
boite(X, 200, W, 40, 'Créer l\'élément « Journal des exports » : statut En cours, étape 1/5', num='3')
boite(X, 248, W, 40, 'Répondre à une application ou un flux PowerApp : idexport', num='4', bord=P['Chaud'])
fleche(X, 268, 324, 288, chaud=True)
fleche(320, 200, X, 124)
# Scope Essayer
o.append(f"<rect x='{X - 8}' y='302' width='{W + 16}' height='338' fill='none' stroke='{P['AccentTexte']}' stroke-dasharray='5 4'/>")
t(X, 320, 'Étendue « Essayer »', 12, P['AccentTexte'], True)
etapes = [('Obtenir le contenu du fichier : modèle v1 (.xlsx)', '5'),
          ('Créer le fichier : Projets_<portée>_<aaaa-mm-jj_hhmm>.xlsx', '6'),
          ('Obtenir les éléments du journal des modifications → Filtrer → Sélectionner', '7'),
          ('Exécuter un script (bibliothèque SharePoint) : 1 appel remplit 9 tableaux', '8'),
          ('Obtenir les propriétés du fichier : lien vers l\'élément', '9'),
          ('Mettre à jour le journal des exports : Prêt, lien, durée, lignes', '10'),
          ('Condition « mail » : Envoyer un e-mail (V2) avec le lien', '11')]
for i, (s, n) in enumerate(etapes):
    boite(X, 330 + i * 43, W, 36, s, num=n, bord=P['Chaud'] if n == '8' else None)
# Scope Intercepter
o.append(f"<rect x='{X - 8}' y='652' width='{W + 16}' height='96' fill='none' stroke='{P['Danger']}' stroke-dasharray='5 4'/>")
t(X, 670, 'Étendue « Intercepter » · exécuter après : Essayer a échoué ou a expiré', 12, P['Danger'], True)
boite(X, 680, W, 30, 'Journal des exports : Erreur + message de la première action en échec', num='12')
boite(X, 714, W, 30, 'Supprimer le fichier à moitié rempli · Terminer (Échec)', num='13')

# ---------------- Stockages
SX, SW = 1010, 330
o.append(f"<rect x='{SX}' y='104' width='{SW}' height='70' fill='{P['Surface']}' stroke='{P['TraitFort']}'/>")
t(SX + 10, 126, 'Bibliothèque « Modèles MIHA »', 12.5, None, True)
t(SX + 10, 146, 'MIHA_Projets_Modele_v1.xlsx', 11, P['Encre2'])
t(SX + 10, 162, 'RemplirExportProjets.osts (Office Script)', 11, P['Encre2'])
boite(SX, 186, SW, 52, 'Liste « Journal des exports »', 'à créer · accord d\'Anand')
o.append(f"<rect x='{SX}' y='300' width='{SW}' height='96' fill='{P['Surface']}' stroke='{P['TraitFort']}'/>")
t(SX + 10, 322, 'Bibliothèque « Exports MIHA/2026 »', 12.5, None, True)
t(SX + 10, 342, 'classeur : Synthèse · Projets · Journal ·', 11, P['Encre2'])
t(SX + 10, 356, 'Couverture · Paramètres', 11, P['Encre2'])
t(SX + 10, 374, 'graphiques natifs liés à tSyntheseSites', 11, P['Encre2'])
t(SX + 10, 388, 'et tSynthesePhases', 11, P['Encre2'])
boite(SX, 412, SW, 52, '« Journal des modifications des projets »', 'lecture · Donnée fictive = non')
boite(SX, 556, SW, 44, 'Outlook : mail à l\'auteur (option)', '')
fleche(X + W, 351, SX, 140)
fleche(X + W, 220, SX, 212)
fleche(X + W, 394, SX, 340)
fleche(X + W, 437, SX, 438)
fleche(X + W, 480, SX, 372, chaud=True)
fleche(X + W, 566, SX, 230)
fleche(X + W, 609, SX, 578)

# ---------------- durées (estimations)
o.append(f"<rect x='{SX}' y='620' width='{SW}' height='128' fill='{P['Surface']}' stroke='{P['TraitFort']}'/>")
t(SX + 12, 640, 'Durée du flux : estimations, à mesurer', 12, P['Chaud'], True)
for i, s in enumerate(['Script (étape 8) : 119 lignes ≈ 30 à 60 s au total ;',
                       '276 lignes ≈ 40 à 75 s (1 appel de script).',
                       '« Ajouter une ligne » : 1 appel par ligne, plafond',
                       '100 appels / 60 s : 119 lignes ≈ 2 à 4 min ;',
                       '276 lignes ≈ 4 à 7 min, au-delà des 120 s',
                       'd\'une réponse synchrone : d\'où l\'étape 4.']):
    t(SX + 12, 660 + i * 15, s, 11, P['Encre2'])
o.append('</svg>')
open(os.path.join(ICI, 'flux_export_excel.svg'), 'w', encoding='utf-8').write(''.join(o))
print('ok')
