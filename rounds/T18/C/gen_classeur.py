"""T18, équipe C : générateur du classeur imprimable « Projets en cours » (HELORA · MIHA).

Usage :
    python3 gen_classeur.py            -> Projets_HELORA_modele.xlsx (rempli avec les données réelles de rounds/T17/data)
    python3 gen_classeur.py --vide     -> MIHA_Projets_Modele_v2.xlsx (le modèle que le flux copie : une ligne vide par tableau)

Principe : le flux n'écrit que des DONNÉES (tProjets, tSurveiller, tJournal, et la colonne « Valeur » de tParametres
et « Valeur MIHA » de tControle). Toutes les pages de lecture sont des FORMULES sur ces tableaux : rien n'est saisi à la
main, et le classeur se contrôle lui-même (page Méthode, tableau tControle : MIHA contre classeur).
Règles de calcul : celles de T17 (ARBITRAGE §4, R1 à R6). Un vide n'est jamais un 0 ; toute somme porte sa couverture.
"""
import json, datetime, os, sys, zipfile, re, shutil
from copy import copy as _copie
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.worksheet.table import Table, TableColumn, TableFormula
from openpyxl.worksheet.filters import AutoFilter
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles.differential import DifferentialStyle
from openpyxl.drawing.image import Image as XLImage
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.text import RichText
from openpyxl.drawing.text import Paragraph, ParagraphProperties, CharacterProperties, Font as DFont
from openpyxl.drawing.line import LineProperties
from openpyxl.worksheet.pagebreak import Break
from openpyxl.worksheet.page import PageMargins
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.hyperlink import Hyperlink
from openpyxl.utils import get_column_letter as L
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont
from PIL import ImageFont

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
DATA = os.path.join(RACINE, 'rounds', 'T17', 'data')
VIDE = '--vide' in sys.argv
SORTIE = os.path.join(ICI, 'MIHA_Projets_Modele_v2.xlsx' if VIDE else 'Projets_HELORA_modele.xlsx')

# ---------------------------------------------------------------- jetons Helora (tools/design.py, PAL clair)
MARQUE, ACCENT, ACC_TXT, CHAUD = '044550', '009E99', '007A75', 'B8610F'
ENCRE, ENCRE2, TRAIT, FOND, SELECTION = '0F2A2F', '4A6166', 'D6E0E1', 'F3F6F6', 'E6F4F3'
DANGER, ALERTE, BLANC = 'B3261E', '9A5B00', 'FFFFFF'
# rampe ordinale des phases (une teinte, du clair au foncé ; clair >= 2:1 sur blanc, pas >= 12 en OKLab x100)
PHASES = ['Faisabilité', 'Programmation', 'Projet', 'Exécution']
RAMPE = ['5AA6A0', '2B7C77', '135753', '062F2C']      # rampe de phase de l'équipe A (thème clair), même signe partout
TRAITFORT = 'B7C7C9'                                 # case vide de la jauge (A : --TraitFort clair)
DANGER_CLAIR = 'F2C9C5'
BARRE = 'C3D0D1'
SUR_RAMPE = [ENCRE, ENCRE, BLANC, BLANC]
POLICE = 'Calibri'   # disponible dans Excel ; Carlito (métriques identiques) pour le rendu LibreOffice

# ---------------------------------------------------------------- formats (stockés neutres : Excel affiche les séparateurs du poste)
EUR = '#,##0 "€"'
EUR_S = '+#,##0 "€";"−"#,##0 "€";0 "€"'
PCT = '0.0\\ %'
PCT0 = '0\\ %'
DATE = 'dd/mm/yyyy'
DATE_L = '[$-80C]d mmmm yyyy'
DATEH = 'dd/mm/yyyy hh:mm'
CACHE = ';;;'

# ---------------------------------------------------------------- référentiel des hôpitaux (Liste des sites)
SITES = [('Est', 'CHJ', 'Jolimont'), ('Est', 'CHL', 'Lobbes'), ('Est', 'CHN', 'Nivelles'), ('Est', 'CHT', 'Tubize'),
         ('Ouest', 'KEN', 'Kennedy'), ('Ouest', 'CON', 'Constantinople'), ('Ouest', 'CHW', 'Warquignies'),
         ('Ouest', 'LNI', 'Labo de Nimy'), ('Non ventilé', 'HEL', 'Groupe HELORA')]
NOM = {c: n for _, c, n in SITES}
ORDRE_SITE = {c: i for i, (_, c, _) in enumerate(SITES)}
# lignes des tableaux « par hôpital » : (type, code, libellé)
LIGNES_HOP = ([('bassin', 'Est', 'Bassin Est')] + [('site', c, n) for b, c, n in SITES if b == 'Est'] +
              [('bassin', 'Ouest', 'Bassin Ouest')] + [('site', c, n) for b, c, n in SITES if b == 'Ouest'] +
              [('site', 'HEL', 'Groupe HELORA (hors bassin)'), ('total', '', 'Total HELORA')])

# ---------------------------------------------------------------- mesure du texte (Carlito = Calibri)
_FONTS = {}


def largeur(txt, pt, gras=False):
    k = (pt, gras)
    if k not in _FONTS:
        _FONTS[k] = ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-%s.ttf' % ('Bold' if gras else 'Regular'), int(pt * 20))
    return _FONTS[k].getlength(str(txt)) / 20.0          # en points


def lignes(txt, pt, px, gras=False):
    """nombre de lignes d'un texte renvoyé à la ligne dans une colonne de px pixels (marge intérieure 7 px)"""
    utile = px * 0.75 - 3
    mots, n, cur = str(txt).split(' '), 1, ''
    for m in mots:
        essai = (cur + ' ' + m).strip()
        if largeur(essai, pt, gras) <= utile:
            cur = essai
        else:
            n, cur = (n + 1, m) if cur else (n, m)
    return n


def jauge_riche(rang, libelle, pt=9, gras=True, coul=ENCRE2, sep=' '):
    """« ■■■□ Projet » : cases allumées dans la teinte de leur rang, vides en gris (jauge de l'équipe A)"""
    blocs = [TextBlock(InlineFont(rFont=POLICE, sz=pt, color=(RAMPE[k] if k < rang else TRAITFORT)), '■' if k < rang else '□') for k in range(4)]
    return CellRichText(*blocs, TextBlock(InlineFont(rFont=POLICE, sz=pt, b=gras, color=coul), sep + libelle))


def w_px(px):
    return round((px - 5) / 7.0, 2)

# ---------------------------------------------------------------- données réelles
P = json.load(open(os.path.join(DATA, 'projets_actifs.json'), encoding='utf-8'))
SUIVI = json.load(open(os.path.join(DATA, 'suivi_au.json'), encoding='utf-8'))
DATES = json.load(open(os.path.join(DATA, 'dates_projets.json'), encoding='utf-8'))
assert len(P) == 119
d = lambda s: datetime.date.fromisoformat(s) if s else None
for p in P:
    p['debut'] = d(DATES.get(p['id'], {}).get('debut'))
    p['fin'] = d(DATES.get(p['id'], {}).get('fin'))
    p['suivi'] = d(SUIVI.get(p['id']))
P.sort(key=lambda p: (ORDRE_SITE[p['site']], PHASES.index(p['phase']), 0 if p['budget'] is not None else 1,
                      -(p['budget'] or 0), p['id']))
num = lambda x: x is not None


def regles(p, seuil, seuil_eng=0.0, fact_eng=True):
    """R4 de T17, paramétrée comme dans les Paramètres du module (équipe A) : ce que l'appli envoie au flux (tSurveiller)."""
    b, r, e, f = p['budget'], p['revised'], p['engaged'], p['invoiced']
    out = []
    if num(b) and num(e) and b > 0 and e > b * (1 + seuil_eng): out.append('A')
    if num(b) and num(r) and b > 0 and r > b * (1 + seuil): out.append('B')
    if (num(b) and b == 0 and num(r)) or (fact_eng and num(e) and num(f) and f > e): out.append('C')
    if p['phase'] == 'Exécution' and not any(num(x) for x in (b, r, e, f)): out.append('D')
    return out


SEUIL = 0.10            # Projets.SeuilEstimation (MIHA - Paramètres)
SEUIL_ENG = 0.0         # Projets.SeuilEngage
FACT_ENG = 'activé'     # Projets.FactureSupEngage
SURV = []
for regle in 'ABCD':
    lot = [p for p in P if regle in regles(p, SEUIL, SEUIL_ENG, FACT_ENG == 'activé')]
    if regle == 'B':
        lot.sort(key=lambda p: -(p['revised'] - p['budget']))
    SURV += [(regle, p) for p in lot]

SUIVI_AU = max(d(v) for v in SUIVI.values())
EXPORT_LE = datetime.datetime.now().replace(second=0, microsecond=0)
AUJ = EXPORT_LE.date()
# Échéances (équipe B, PL6) : projets datés, Fin croissante (vides en dernier), puis Début, puis n°
ECH = sorted([p for p in P if p['debut']], key=lambda p: (p['fin'] is None, p['fin'] or datetime.date.max, p['debut'], p['id']))

# valeurs « MIHA » (calculées ici comme l'appli les calcule, R1 à R6) pour le contrôle
def miha():
    s = lambda k: [p[k] for p in P if num(p[k])]
    comp = [p for p in P if num(p['budget']) and num(p['revised']) and p['budget'] > 0]
    ce = [p for p in P if num(p['budget']) and num(p['engaged']) and p['budget'] > 0]
    cf = [p for p in P if num(p['budget']) and num(p['invoiced']) and p['budget'] > 0]
    c = lambda r: sum(1 for x, _ in SURV if x == r)
    return {
        'Projets en cours': len(P),
        'Budget TVAC : somme': sum(s('budget')), 'Budget TVAC : renseignés': len(s('budget')),
        'Estimation revue TVAC : somme': sum(s('revised')), 'Estimation revue TVAC : renseignés': len(s('revised')),
        'Engagé TVAC : somme': sum(s('engaged')), 'Engagé TVAC : renseignés': len(s('engaged')),
        'Facturé TVAC : somme': sum(s('invoiced')), 'Facturé TVAC : renseignés': len(s('invoiced')),
        'Écart estimation − budget': sum(p['revised'] - p['budget'] for p in comp), 'Écart : projets comparables': len(comp),
        "Taux d'engagement": sum(p['engaged'] for p in ce) / sum(p['budget'] for p in ce), "Taux d'engagement : projets": len(ce),
        'Taux de facturation': sum(p['invoiced'] for p in cf) / sum(p['budget'] for p in cf), 'Taux de facturation : projets': len(cf),
        'Règle A : engagé > budget': c('A'), 'Règle B : estimation > budget + seuil': c('B'),
        'Règle C : données à vérifier': c('C'), 'Règle D : exécution sans montant': c('D'),
        'Projets datés': sum(1 for p in P if p['debut']), 'Projets avec une Fin': sum(1 for p in P if p['fin']),
        'Fins dépassées': sum(1 for p in P if p['fin'] and p['fin'] < AUJ), 'Lignes du tableau des échéances': len(ECH),
    }


MIHA = miha()

# ---------------------------------------------------------------- styles
fin = lambda c=TRAIT: Side(style='thin', color=c)
moy = lambda c=MARQUE: Side(style='medium', color=c)
epais = lambda c: Side(style='thick', color=c)
RIEN = Side(style=None)


def S(c, v=None, *, pt=10, b=False, i=False, col=ENCRE, h='left', va='center', wrap=False, fmt=None, fill=None,
      bord=None, indent=0):
    if v is not None:
        c.value = v
    c.font = Font(name=POLICE, size=pt, bold=b, italic=i, color=col)
    c.alignment = Alignment(horizontal=h, vertical=va, wrap_text=wrap, indent=indent)
    if fmt: c.number_format = fmt
    if fill: c.fill = PatternFill('solid', start_color=fill, end_color=fill)
    if bord: c.border = _copie(bord)
    return c


def largeurs(ws, pxs):
    for i, px in enumerate(pxs, 1):
        ws.column_dimensions[L(i)].width = w_px(px)


def hauteur(ws, r, pt):
    ws.row_dimensions[r].height = pt


def image(ws, nom, ancre, w, h, alt):
    im = XLImage(os.path.join(ICI, 'img', nom))
    im.width, im.height = w, h
    ws.add_image(im, ancre)
    ALT.setdefault(ws.title, []).append(alt)


ALT = {}          # textes de remplacement par feuille, dans l'ordre d'insertion (posés dans le XML à la fin)
ALT_CHART = {}


def entete(ws, section):
    """en-tête et pied de page : marque, titre, date du suivi, section, page n / N (le flux réécrit les dates)"""
    hf = '&"Calibri,Regular"&8&K' + ENCRE2
    ws.oddHeader.left.text = '&"Calibri,Bold"&9&K' + MARQUE + 'HELORA' + hf + '   Projets en cours'
    ws.oddHeader.right.text = hf + 'Suivi budgétaire au ' + ('[date]' if VIDE else SUIVI_AU.strftime('%d/%m/%Y'))
    ws.oddFooter.left.text = hf + 'MIHA · export du ' + ('[date]' if VIDE else EXPORT_LE.strftime('%d/%m/%Y à %H:%M'))
    ws.oddFooter.center.text = hf + section
    ws.oddFooter.right.text = hf + 'page &P / &N'


def mise_en_page(ws, orient, section=None, *, une_page=False, echelle=None, marges=(0.5, 0.5, 0.75, 0.7), vue='pageLayout'):
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = orient
    l, r, t, b = marges
    ws.page_margins = PageMargins(left=l, right=r, top=t, bottom=b, header=0.3, footer=0.3)
    ws.print_options.horizontalCentered = True
    if une_page:
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 1
    elif echelle:
        ws.page_setup.scale = echelle
    ws.sheet_view.showGridLines = False
    ws.sheet_view.view = vue
    ws.sheet_view.zoomScale = 100
    if section:
        entete(ws, section)


def titre(ws, ligne, txt, chapo, dernier_col, chapo_h=30):
    """bloc de titre de page : cote chaude, titre, chapeau (une idée)"""
    hauteur(ws, ligne, 14)
    image(ws, 'cote_chaude.png', 'A%d' % ligne, 44, 10, 'Repère graphique de titre (cote orange MIHA)')
    hauteur(ws, ligne + 1, 32)
    S(ws.cell(ligne + 1, 1), txt, pt=20, b=True, col=MARQUE, va='bottom')
    hauteur(ws, ligne + 2, chapo_h)
    ws.merge_cells(start_row=ligne + 2, start_column=1, end_row=ligne + 2, end_column=dernier_col)
    S(ws.cell(ligne + 2, 1), chapo, pt=10, col=ENCRE2, wrap=True, va='top')
    return ligne + 3


def etiquette(ws, r, c, txt, c2=None):
    """libellé de section : petites capitales simulées, turquoise texte, filet dessous"""
    S(ws.cell(r, c), txt.upper(), pt=8.5, b=True, col=ACC_TXT, va='bottom')
    for k in range(c, (c2 or c) + 1):
        ws.cell(r, k).border = Border(bottom=fin(TRAIT))


def dxf(font=None, fill=None, border=None):
    return DifferentialStyle(font=font, fill=PatternFill(bgColor=fill, fill_type='solid') if fill else None, border=border)


def table(ws, nom, ref, colonnes, calc=None, filtre=True):
    """tableau nommé (sans style de tableau : la mise en forme est celle des cellules) ; calc = {colonne: formule calculée}"""
    t = Table(displayName=nom, ref=ref)
    t.tableColumns = []
    for i, c in enumerate(colonnes, 1):
        tc = TableColumn(id=i, name=c)
        if calc and c in calc:
            tc.calculatedColumnFormula = TableFormula(attr_text=calc[c])
        t.tableColumns.append(tc)
    t.tableStyleInfo = None
    t.autoFilter = AutoFilter(ref=ref) if filtre else None
    ws.add_table(t)
    return t


def lien_interne(cell, feuille):
    cell.hyperlink = Hyperlink(ref=cell.coordinate, location="'%s'!A1" % feuille, display=str(cell.value))


wb = Workbook()
wb.remove(wb.active)
FEUILLES = [('Garde', 'portrait'), ('Essentiel', 'portrait'), ('Phases', 'portrait'), ('Montants', 'landscape'),
            ('Écarts', 'landscape'), ('Attention', 'landscape'), ('Échéances', 'landscape'), ('Registre', 'landscape'),
            ('Journal', 'landscape'),
            ('Méthode', 'portrait')]
W = {n: wb.create_sheet(n) for n, _ in FEUILLES}
for n, ws in W.items():
    ws.sheet_properties.tabColor = MARQUE if n not in ('Échéances', 'Registre', 'Journal', 'Méthode') else ACCENT

# ================================================================ Méthode (d'abord : paramètres et contrôles, référencés partout)
M = W['Méthode']
M_COLS = [206, 100, 110, 90, 92, 82]          # 680 px (portrait, marges 0,5 in : 698 px)
largeurs(M, M_COLS)
r = titre(M, 1, 'Méthode, couverture et contrôles',
          "Annexe pour vérifier le document : ce qui est renseigné, les règles de calcul, le contrôle MIHA contre classeur, "
          "et les paramètres de l'export.", 6)
# --- paramètres de l'export (tParametres : clés fixes, le flux écrit la colonne Valeur)
PARAMS = [
    ('Export le', None if VIDE else EXPORT_LE, DATEH),
    ("Auteur de l'export", None if VIDE else 'le générateur T18 (aperçu hors flux)', None),
    ('Suivi budgétaire au', None if VIDE else SUIVI_AU, DATE),
    ('Fichier de contrôle du dernier suivi', None if VIDE else 'CB_P1 7 sites_TR 2026 3.xlsx', None),
    ('Données lues dans MIHA le', None if VIDE else '09/12/2026 (relevé T17 de « Liste des projets »)', None),
    ('Périmètre', 'Faisabilité, Programmation, Projet, Exécution (nature « Projet »)', None),
    ('Seuil estimation > budget', None if VIDE else SEUIL, PCT0),
    ('Seuil engagé > budget', None if VIDE else SEUIL_ENG, PCT0),
    ('Facturé > engagé : à vérifier', None if VIDE else FACT_ENG, None),
    ('Budget 0 € avec estimation : à vérifier', 'règle fixe', None),
    ('Justificatif', None if VIDE else 'demandé, jamais obligatoire', None),
    ('Suivi ancien', None if VIDE else 'désactivé (périodicité inconnue)', None),
    ('Lignes fictives exclues du journal', None if VIDE else 2, '0'),
    ('Adresse de MIHA (vue projet)', None, None),
    ('Version du modèle', 'MIHA_Projets_Modele_v2', None),
    ('Méthode de remplissage', 'Office Script RemplirClasseurProjets (v2)', None),
    ("Identifiant de l'export", None if VIDE else 'aperçu', None),
]
r += 1
etiquette(M, r, 1, "Paramètres de l'export et du module (en vigueur à l'export)", 6); hauteur(M, r, 22); r += 1
p0 = r
S(M.cell(r, 1), 'Clé', pt=9, b=True, col=ENCRE2, bord=Border(bottom=moy()))
S(M.cell(r, 2), 'Valeur', pt=9, b=True, col=ENCRE2, bord=Border(bottom=moy()))
for k in range(3, 7): M.cell(r, k).border = Border(bottom=moy())
hauteur(M, r, 18)
PREF = {}
for cle, val, fmt in PARAMS:
    r += 1
    S(M.cell(r, 1), cle, pt=9.5, col=ENCRE2, bord=Border(bottom=fin()))
    # pas de fusion dans un tableau nommé : la valeur déborde sur les cellules vides de droite
    S(M.cell(r, 2), val, pt=9.5, fmt=fmt, h='left', bord=Border(bottom=fin()))
    for k in range(3, 7): M.cell(r, k).border = Border(bottom=fin())
    hauteur(M, r, 16)
    PREF[cle] = "'Méthode'!$B$%d" % r
table(M, 'tParametres', 'A%d:B%d' % (p0, r), ['Clé', 'Valeur'], filtre=False)
# noms définis : les pages de lecture citent les paramètres par leur nom
NOMS = {'pExportLe': 'Export le', 'pAuteur': "Auteur de l'export", 'pSuiviAu': 'Suivi budgétaire au',
        'pFichierSuivi': 'Fichier de contrôle du dernier suivi', 'pSeuil': 'Seuil estimation > budget',
        'pFictives': 'Lignes fictives exclues du journal', 'pVersion': 'Version du modèle', 'pLuesLe': 'Données lues dans MIHA le',
        'pSeuilEngage': 'Seuil engagé > budget', 'pFactureEngage': 'Facturé > engagé : à vérifier', 'pAdresse': 'Adresse de MIHA (vue projet)'}
for n, cle in NOMS.items():
    wb.defined_names[n] = DefinedName(n, attr_text=PREF[cle])
wb.defined_names['pAujourdhui'] = DefinedName('pAujourdhui', attr_text='INT(%s)' % PREF['Export le'])   # « aujourd'hui » = jour de l'export

# --- couverture des données (formules sur tProjets)
r += 2
etiquette(M, r, 1, 'Couverture des données', 6); hauteur(M, r, 22); r += 1
for k, t_ in enumerate(['Donnée', 'Renseignés', 'Sur', 'Part']):
    S(M.cell(r, k + 1), t_, pt=9, b=True, col=ENCRE2, h='left' if k == 0 else 'right', bord=Border(bottom=moy()))
hauteur(M, r, 18)
NBP = 'SUMPRODUCT(--(tProjets[N°]<>""))'
COUV = [('Budget TVAC', 'COUNT(tProjets[Budget TVAC])'), ('Estimation revue TVAC', 'COUNT(tProjets[Estimation revue TVAC])'),
        ('Engagé TVAC', 'COUNT(tProjets[Engagé TVAC])'), ('Facturé TVAC', 'COUNT(tProjets[Facturé TVAC])'),
        ('Au moins un des quatre montants', 'SUMPRODUCT(SIGN(ISNUMBER(tProjets[Budget TVAC])+ISNUMBER(tProjets[Estimation revue TVAC])+ISNUMBER(tProjets[Engagé TVAC])+ISNUMBER(tProjets[Facturé TVAC])))'),
        ('Date de début', 'COUNT(tProjets[Début])'), ('Date de fin', 'COUNT(tProjets[Fin])'),
        ('N° FM définitif (hors « XX/… »)', 'SUMPRODUCT((tProjets[N° FM]<>"")*(LEFT(tProjets[N° FM],2)<>"XX"))'),
        ('Suivi budgétaire daté', 'COUNT(tProjets[Suivi au])')]
for lib, f in COUV:
    r += 1
    S(M.cell(r, 1), lib, pt=9.5, bord=Border(bottom=fin()))
    S(M.cell(r, 2), '=' + f, pt=9.5, h='right', fmt='0', bord=Border(bottom=fin()))
    S(M.cell(r, 3), '=' + NBP, pt=9.5, h='right', fmt='0', col=ENCRE2, bord=Border(bottom=fin()))
    S(M.cell(r, 4), '=IF(C{0}=0,"–",B{0}/C{0})'.format(r), pt=9.5, h='right', fmt=PCT0, bord=Border(bottom=fin()))
    hauteur(M, r, 16)
r += 1
M.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
S(M.cell(r, 1), "Un montant est « renseigné » s'il n'est pas vide ; 0 € compte comme renseigné. Les dates de début et de fin "
  "viennent de « Liste des projets » ; aucune date n'est déduite.", pt=8.5, i=True, col=ENCRE2, wrap=True, va='top')
hauteur(M, r, 26)

# --- règles de calcul
r += 2
M.row_breaks.append(Break(id=r - 1))          # les règles et le contrôle commencent la page 2
etiquette(M, r, 1, 'Règles de calcul (T17, arbitrage §4)', 6); hauteur(M, r, 22)
REGLES = [
    ('R1', '="Renseigné : un montant vide n\'est jamais compté comme 0 € ; toute somme est donnée avec sa couverture n / N (n projets renseignés sur N)."'),
    ('R2', '="Écart = estimation revue − budget, seulement sur les projets qui ont les deux montants et un budget supérieur à 0 €."'),
    ('R3', '="Taux d\'engagement = Σ engagé / Σ budget ; taux de facturation = Σ facturé / Σ budget ; mêmes conditions que R2, nombre de projets affiché."'),
    ('R4', '="Règles de repérage (seuils lus dans « MIHA - Paramètres ») : A engagé > budget + "&FIXED(pSeuilEngage*100,0)&" % ; B estimation revue > budget + "&FIXED(pSeuil*100,0)&" % ; C budget 0 € avec une estimation"&IF(pFactureEngage="activé",", ou facturé > engagé","")&" ; D en exécution sans aucun montant."'),
    ('R5', '="Journal : les lignes « Donnée fictive = oui » sont exclues ; aucune tendance n\'est calculée sans historique réel."'),
    ('R6', '="Projets en cours : phases Faisabilité, Programmation, Projet, Exécution, nature de ligne « Projet » ; les sous-totaux de la liste ne sont jamais additionnés."'),
]
for code, f in REGLES:
    r += 1
    M.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    f2 = f.replace('="', '="%s · ' % code, 1)
    S(M.cell(r, 1), f2, pt=9.5, wrap=True, va='top')
    texte = re.sub(r'"&.*?&"', '10', f2[2:])
    hauteur(M, r, 4 + 13 * lignes(texte, 9.5, 680))
REG_FIN = r

# --- contrôles (tControle : lignes fixes ; le flux écrit « Valeur MIHA »)
r += 2

etiquette(M, r, 1, 'Contrôle : MIHA contre classeur', 6); hauteur(M, r, 22); r += 1
M.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
S(M.cell(r, 1), "« Valeur MIHA » est envoyée par l'appli ; « Valeur du classeur » est recalculée ici à partir du registre. "
  "Les deux doivent être identiques : sinon, le document ne doit pas être diffusé.", pt=9, col=ENCRE2, wrap=True, va='top')
hauteur(M, r, 28); r += 1
c0 = r
for k, t_ in enumerate(['Indicateur', 'Valeur MIHA', 'Valeur du classeur', 'Écart', 'Résultat']):
    S(M.cell(r, k + 1), t_, pt=9, b=True, col=ENCRE2, h='left' if k in (0, 4) else 'right', wrap=True, va='bottom', bord=Border(bottom=moy()),
      indent=1 if k == 4 else 0)
M.cell(r, 6).border = Border(bottom=moy())
hauteur(M, r, 28)
REG = lambda f: 'tProjets[%s]' % f
BUD, REV, ENG, FAC = REG('Budget TVAC'), REG('Estimation revue TVAC'), REG('Engagé TVAC'), REG('Facturé TVAC')
COMP = 'ISNUMBER(%s)*(%s>0)' % (REV, BUD)
CE, CF_ = 'ISNUMBER(%s)*(%s>0)' % (ENG, BUD), 'ISNUMBER(%s)*(%s>0)' % (FAC, BUD)
CTRL = [
    ('Projets en cours', NBP, '0'),
    ('Budget TVAC : somme', 'SUM(%s)' % BUD, EUR), ('Budget TVAC : renseignés', 'COUNT(%s)' % BUD, '0'),
    ('Estimation revue TVAC : somme', 'SUM(%s)' % REV, EUR), ('Estimation revue TVAC : renseignés', 'COUNT(%s)' % REV, '0'),
    ('Engagé TVAC : somme', 'SUM(%s)' % ENG, EUR), ('Engagé TVAC : renseignés', 'COUNT(%s)' % ENG, '0'),
    ('Facturé TVAC : somme', 'SUM(%s)' % FAC, EUR), ('Facturé TVAC : renseignés', 'COUNT(%s)' % FAC, '0'),
    ('Écart estimation − budget', 'SUMPRODUCT(%s,%s-%s)' % (COMP, REV, BUD), EUR_S), ('Écart : projets comparables', 'SUMPRODUCT(%s)' % COMP, '0'),
    ("Taux d'engagement", 'IFERROR(SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s),"–")' % (CE, ENG, CE, BUD), PCT), ("Taux d'engagement : projets", 'SUMPRODUCT(%s)' % CE, '0'),
    ('Taux de facturation', 'IFERROR(SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s),"–")' % (CF_, FAC, CF_, BUD), PCT), ('Taux de facturation : projets', 'SUMPRODUCT(%s)' % CF_, '0'),
    ('Règle A : engagé > budget', 'SUMPRODUCT(%s*(%s>%s*(1+pSeuilEngage)))' % (CE, ENG, BUD), '0'),
    ('Règle B : estimation > budget + seuil', 'SUMPRODUCT(%s*(%s>%s*(1+pSeuil)))' % (COMP, REV, BUD), '0'),
    ('Règle C : données à vérifier', 'SUMPRODUCT(SIGN(ISNUMBER(%s)*ISNUMBER(%s)*(%s=0)+(pFactureEngage="activé")*ISNUMBER(%s)*ISNUMBER(%s)*(%s>%s)))' % (REV, BUD, BUD, FAC, ENG, FAC, ENG), '0'),
    ('Règle D : exécution sans montant', 'SUMPRODUCT((tProjets[Phase]="Exécution")*(ISNUMBER(%s)+ISNUMBER(%s)+ISNUMBER(%s)+ISNUMBER(%s)=0))' % (BUD, REV, ENG, FAC), '0'),
    ('Projets datés', 'COUNT(tProjets[Début])', '0'),
    ('Projets avec une Fin', 'COUNT(tProjets[Fin])', '0'),
    ('Fins dépassées', 'SUMPRODUCT(ISNUMBER(tProjets[Fin])*(tProjets[Fin]<pAujourdhui))', '0'),
    ('Lignes du tableau des échéances', 'SUMPRODUCT(--(tEcheances[N°]<>""))', '0'),
]
for lib, f, fmt in CTRL:
    r += 1
    v = None if VIDE else MIHA[lib]
    S(M.cell(r, 1), lib, pt=9.5, bord=Border(bottom=fin()))
    S(M.cell(r, 2), v, pt=9.5, h='right', fmt=fmt, col=ENCRE2, bord=Border(bottom=fin()))
    S(M.cell(r, 3), '=' + f, pt=9.5, h='right', fmt=fmt, bord=Border(bottom=fin()))
    S(M.cell(r, 4), '=IF(AND(ISNUMBER(B{0}),ISNUMBER(C{0})),B{0}-C{0},"")'.format(r), pt=9, h='right', col=ENCRE2,
      fmt='0.0000;-0.0000;0' if fmt == PCT else '0' if fmt == '0' else EUR_S, bord=Border(bottom=fin()))
    S(M.cell(r, 5), '=IF(B{0}="","en attente",IF(AND(ISNUMBER(B{0}),ISNUMBER(C{0})),IF(ROUND(B{0}-C{0},4)=0,"identique","ÉCART"),IF(B{0}&""=C{0}&"","identique","ÉCART")))'.format(r),
      pt=9.5, b=True, col=ACC_TXT, bord=Border(bottom=fin()), indent=1)
    M.cell(r, 6).border = Border(bottom=fin())
    hauteur(M, r, 14.5)
c1 = r
table(M, 'tControle', 'A%d:E%d' % (c0, c1), ['Indicateur', 'Valeur MIHA', 'Valeur du classeur', 'Écart', 'Résultat'], filtre=False)
M.conditional_formatting.add('E%d:E%d' % (c0 + 1, c1), FormulaRule(formula=['$E%d="ÉCART"' % (c0 + 1)], stopIfTrue=True,
                             font=Font(color=DANGER, bold=True)))
r += 1
M.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
S(M.cell(r, 1), '=IF(COUNTIF(tControle[Résultat],"identique")=ROWS(tControle[Résultat]),"Contrôle réussi : les "&ROWS(tControle[Résultat])&" indicateurs sont identiques.",'
  '"Contrôle : "&COUNTIF(tControle[Résultat],"ÉCART")&" écart(s), "&COUNTIF(tControle[Résultat],"en attente")&" en attente.")',
  pt=10, b=True, col=MARQUE)
hauteur(M, r, 22)
CTRL_OK = "'Méthode'!$A$%d" % r
wb.defined_names['pControle'] = DefinedName('pControle', attr_text=CTRL_OK)
# --- sources
r += 2
etiquette(M, r, 1, 'Sources', 6); hauteur(M, r, 22)
for txt in ['SharePoint masterplan, liste « Liste des projets » : projets en cours, phases, N° FM, montants TVAC, dates, suivi budgétaire.',
            'SharePoint masterplan, liste « Journal des modifications des projets » : lignes réelles seulement.',
            'Règles de calcul : App.Formulas de MIHA (R1 à R6), les mêmes qu\'à l\'écran ; ce classeur les recalcule pour contrôle.']:
    r += 1
    M.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    S(M.cell(r, 1), txt, pt=9, col=ENCRE2, wrap=True, va='top')
    hauteur(M, r, 14)
M.print_area = 'A1:F%d' % r
mise_en_page(M, 'portrait', 'Méthode, couverture et contrôles')

# ================================================================ Registre (tProjets : le flux écrit les lignes)
R = W['Registre']
REG_COLS = [('Hôpital', 86), ('N°', 48), ('Intitulé', 286), ('F', 18), ('Pg', 18), ('Pj', 18), ('E', 18), ('Phase', 84),
            ('N° FM', 86), ('Début', 64), ('Fin', 64), ('Budget TVAC', 74), ('Estimation revue TVAC', 74), ('Engagé TVAC', 74),
            ('Facturé TVAC', 74),
            # hors zone d'impression : données pour les formules, le filtrage et le lien vers la vue projet de A
            ('Bassin', 70), ('Site', 44), ('Ville', 80), ('Pôle', 110), ('Suivi au', 70), ('Écart si comparable', 96)]
NOMS_REG = [c for c, _ in REG_COLS]
LAD = ['F', 'Pg', 'Pj', 'E']
largeurs(R, [px for _, px in REG_COLS])
r = titre(R, 1, 'Registre des projets en cours',
          "Liste continue, par hôpital puis par phase (budget décroissant, puis budgets vides par n°) ; l'hôpital est rappelé sur chaque ligne. "
          "Montant vide : non renseigné, jamais 0 €. Jauge de phase comme dans MIHA : cases allumées jusqu'à la phase actuelle "
          "(F Faisabilité · Pg Programmation · Pj Projet · E Exécution).", 15, 28)
HDR = r  # ligne d'en-tête du tableau
TR = 'tProjets[[#This Row],[%s]]'
def jauge_f(ph, k):
    """case k (1 à 4) de la jauge de A : 1 si la phase est au rang k ou au-delà, 0 sinon, vide sans phase"""
    rang = '(({p}="Faisabilité")+2*({p}="Programmation")+3*({p}="Projet")+4*({p}="Exécution"))'.format(p=ph)
    return 'IF({p}="","",IF({r}>={k},1,0))'.format(p=ph, r=rang, k=k)


JAUGE_FMT = '"■";;"□";'
CALC_REG = {'F': jauge_f(TR % 'Phase', 1), 'Pg': jauge_f(TR % 'Phase', 2), 'Pj': jauge_f(TR % 'Phase', 3), 'E': jauge_f(TR % 'Phase', 4),
            'Écart si comparable': 'IF(AND(ISNUMBER({r}),ISNUMBER({b})),IF({b}>0,{r}-{b},""),"")'.format(r=TR % 'Estimation revue TVAC', b=TR % 'Budget TVAC')}
MONT = ('Budget TVAC', 'Estimation revue TVAC', 'Engagé TVAC', 'Facturé TVAC', 'Écart si comparable')
for k, (c, px) in enumerate(REG_COLS, 1):
    lad = c in LAD
    S(R.cell(HDR, k), c, pt=7.5 if lad else 8.5, b=True, col=ENCRE2, h='right' if c in MONT else ('center' if lad else 'left'), va='bottom', wrap=not lad,
      bord=Border(bottom=moy(), top=epais(RAMPE[LAD.index(c)]) if lad else RIEN), indent=1 if c in ('N° FM',) + MONT else 0)
hauteur(R, HDR, 28)
lignes_reg = [None] if VIDE else P
for i, p in enumerate(lignes_reg):
    rr = HDR + 1 + i
    vals = ([None] * len(REG_COLS)) if p is None else [
        NOM[p['site']], p['id'], p['title'], None, None, None, None, p['phase'], p['fm'] or None, p['debut'], p['fin'],
        p['budget'], p['revised'], p['engaged'], p['invoiced'], p['basin'], p['site'], p['city'] or None, p['pole'], p['suivi'], None]
    for k, (c, px) in enumerate(REG_COLS, 1):
        v = '=' + CALC_REG[c] if c in CALC_REG else vals[k - 1]
        fmt = (EUR_S if c == 'Écart si comparable' else EUR if c in MONT else DATE if c in ('Début', 'Fin', 'Suivi au')
               else JAUGE_FMT if c in LAD else '@' if c in ('N°', 'N° FM') else None)
        S(R.cell(rr, k), v, pt=8.5 if c in LAD else 9, col=ENCRE2 if c == 'Hôpital' else RAMPE[LAD.index(c)] if c in LAD else ENCRE,
          h='right' if c in MONT else ('center' if c in LAD else 'left'), va='top', wrap=(c in ('Intitulé', 'N° FM')), fmt=fmt,
          bord=Border(bottom=fin()), indent=1 if c in ('N° FM',) + MONT else 0)
    n_l = 1 if p is None else max(lignes(p['title'], 9, 286), lignes(p['fm'] or '', 9, 86 - 9))
    hauteur(R, rr, 14.5 + 11 * (n_l - 1))
DER = HDR + len(lignes_reg)
table(R, 'tProjets', 'A%d:%s%d' % (HDR, L(len(REG_COLS)), DER), NOMS_REG, calc=CALC_REG)
# jauge de phase (équipe A) : ■ dans la teinte de son rang jusqu'à la phase actuelle, □ gris au-delà
ZONE = 400
col1, col4 = L(NOMS_REG.index('F') + 1), L(NOMS_REG.index('E') + 1)
R.conditional_formatting.add('%s%d:%s%d' % (col1, HDR + 1, col4, ZONE),
                             FormulaRule(formula=['%s%d=0' % (col1, HDR + 1)], font=Font(color=TRAITFORT)))
# début de groupe hôpital : nom en gras marque et filet marque au-dessus (une règle par plage, sans chevauchement)
DEB = 'AND($B%d<>"",$A%d<>$A%d)' % (HDR + 1, HDR + 1, HDR)
R.conditional_formatting.add('A%d:A%d' % (HDR + 1, ZONE), FormulaRule(formula=[DEB], font=Font(bold=True, color=MARQUE),
                             border=Border(top=Side(style='thin', color=MARQUE))))
R.conditional_formatting.add('B%d:O%d' % (HDR + 1, ZONE), FormulaRule(formula=[DEB], border=Border(top=Side(style='thin', color=MARQUE))))
R.print_title_rows = '%d:%d' % (HDR, HDR)
R.print_area = 'A1:O%d' % DER
R.freeze_panes = 'C%d' % (HDR + 1)


def paginer(ws, r_hdr, cles, marges_hb, echelle, orient='landscape', marge_secu=6, r_titres=None):
    """Sauts de page par groupe (hôpital, ou règle) : un groupe n'est jamais coupé s'il tient sur une page ;
    un groupe plus haut qu'une page est coupé à la page pleine. C'est l'algorithme de l'Office Script (Range.getHeight)."""
    haut_mm = 210 if orient == 'landscape' else 297
    page_h = (haut_mm - sum(marges_hb) * 25.4) / 25.4 * 72 / (echelle / 100.0) - marge_secu
    r_t = r_titres or r_hdr
    titre_h = sum((ws.row_dimensions[k].height or 15) for k in range(1, r_t))
    hdr_h = sum((ws.row_dimensions[k].height or 15) for k in range(r_t, r_hdr + 1))
    groupes = []
    for i, cle in enumerate(cles):
        rr = r_hdr + 1 + i
        if not groupes or groupes[-1][0] != cle:
            groupes.append([cle, []])
        groupes[-1][1].append((rr, ws.row_dimensions[rr].height))
    reste = page_h - titre_h - hdr_h
    plan, page = [], []
    for cle, rangs in groupes:
        h = sum(x for _, x in rangs)
        if h > reste and page:
            if h <= page_h - hdr_h:                      # tient sur une page neuve : on saute avant le groupe
                ws.row_breaks.append(Break(id=rangs[0][0] - 1))
                plan.append(page); page = []
                reste = page_h - hdr_h
        for rr, x in rangs:                             # groupe trop long : coupé à la page pleine
            if x > reste:
                ws.row_breaks.append(Break(id=rr - 1))
                plan.append(page); page = []
                reste = page_h - hdr_h
            reste -= x
            if not page or page[-1] != cle:
                page.append(cle)
    plan.append(page)
    return plan


REG_ECHELLE = 95
REG_MARGES = (0.35, 0.35, 0.75, 0.7)
PLAN_REG = 'continu (décision d\'Anand, 20 h 09) : aucun saut manuel'
mise_en_page(R, 'landscape', 'Registre des projets en cours', echelle=REG_ECHELLE, marges=REG_MARGES, vue='normal')

# ================================================================ Attention (tSurveiller : le flux écrit Règle et N°)
A = W['Attention']
AT_COLS = [('Règle', 40), ('N°', 48), ('Site', 40), ('Intitulé', 300), ('Phase', 86), ('Budget TVAC', 80),
           ('Estimation revue TVAC', 80), ('Écart', 80), ('Engagé TVAC', 80), ('Facturé TVAC', 80), ('Bassin', 70)]
largeurs(A, [px for _, px in AT_COLS])
r = titre(A, 1, "Points d'attention",
          "Projets repérés par une règle écrite, avec la valeur de son paramètre. Aucune autre appréciation n'est portée : "
          "la liste dit seulement quels projets répondent à quelle règle.", 10)
r += 1
etiquette(A, r, 1, 'Les règles', 10); hauteur(A, r, 20)
LEG = [('A', '="Engagé supérieur au budget"&IF(pSeuilEngage>0," de plus de "&FIXED(pSeuilEngage*100,0)&" %","")&" (budget renseigné et supérieur à 0 € ; seuil du module : "&FIXED(pSeuilEngage*100,0)&" %)"'),
       ('B', '="Estimation revue supérieure au budget de plus de "&FIXED(pSeuil*100,0)&" % (seuil réglable dans les Paramètres du module)"'),
       ('C', '="Donnée à vérifier : budget de 0 € avec une estimation"&IF(pFactureEngage="activé",", ou facturé supérieur à l\'engagé","")'),
       ('D', '="En exécution sans aucun des quatre montants renseigné"')]
for code, f in LEG:
    r += 1
    S(A.cell(r, 1), code, pt=10, b=True, col=MARQUE, h='center')
    A.merge_cells(start_row=r, start_column=2, end_row=r, end_column=8)
    S(A.cell(r, 2), f, pt=10)
    S(A.cell(r, 9), '=COUNTIF(tSurveiller[Règle],"%s")' % code, pt=10, b=True, h='right', fmt='0')
    S(A.cell(r, 10), 'projets', pt=9, col=ENCRE2)
    A.cell(r, 10).value = '=IF(I%d=1,"projet","projets")' % r
    hauteur(A, r, 17)
r += 2
AH = r
NUMA = ('Budget TVAC', 'Estimation revue TVAC', 'Écart', 'Engagé TVAC', 'Facturé TVAC')
for k, (c, px) in enumerate(AT_COLS, 1):
    S(A.cell(AH, k), c, pt=8.5, b=True, col=ENCRE2, h='right' if c in NUMA else ('center' if c == 'Règle' else 'left'),
      va='bottom', wrap=True, bord=Border(bottom=moy()))
hauteur(A, AH, 28)
TS = 'tSurveiller[[#This Row],[N°]]'
look = lambda col: 'IFERROR(IF(INDEX(tProjets[{c}],MATCH({n},tProjets[N°],0))="","",INDEX(tProjets[{c}],MATCH({n},tProjets[N°],0))),"")'.format(c=col, n=TS)
CALC_AT = {'Site': look('Site'), 'Intitulé': look('Intitulé'), 'Phase': look('Phase'), 'Budget TVAC': look('Budget TVAC'),
           'Estimation revue TVAC': look('Estimation revue TVAC'), 'Écart': look('Écart si comparable'),
           'Engagé TVAC': look('Engagé TVAC'), 'Facturé TVAC': look('Facturé TVAC'), 'Bassin': look('Bassin')}
lignes_at = [None] if VIDE else SURV
for i, item in enumerate(lignes_at):
    rr = AH + 1 + i
    for k, (c, px) in enumerate(AT_COLS, 1):
        if c == 'Règle':
            v = None if item is None else item[0]
        elif c == 'N°':
            v = None if item is None else item[1]['id']
        else:
            v = '=' + CALC_AT[c]
        fmt = EUR_S if c == 'Écart' else EUR if c in NUMA else ('@' if c == 'N°' else None)
        S(A.cell(rr, k), v, pt=9, b=(c == 'Règle'), col=MARQUE if c == 'Règle' else ENCRE,
          h='right' if c in NUMA else ('center' if c == 'Règle' else 'left'), va='top', wrap=(c == 'Intitulé'), fmt=fmt,
          bord=Border(bottom=fin()))
    n_l = 1 if item is None else lignes(item[1]['title'], 9, 300)
    hauteur(A, rr, 14.5 + 11 * (n_l - 1))
ADER = AH + len(lignes_at)
table(A, 'tSurveiller', 'A%d:%s%d' % (AH, L(len(AT_COLS)), ADER), [c for c, _ in AT_COLS], calc=CALC_AT)
A.conditional_formatting.add('A%d:J%d' % (AH + 1, 300), FormulaRule(formula=['AND($A%d<>"",$A%d<>$A%d)' % (AH + 1, AH + 1, AH)],
                             border=Border(top=Side(style='thin', color=MARQUE))))
A.print_title_rows = '%d:%d' % (AH, AH)
A.print_area = 'A1:J%d' % ADER
PLAN_AT = paginer(A, AH, [x[0] for x in lignes_at], (0.75, 0.7), 100) if not VIDE else None
mise_en_page(A, 'landscape', "Points d'attention", echelle=100, marges=(0.45, 0.45, 0.75, 0.7))

# ================================================================ Journal (tJournal : lignes réelles seulement)
J = W['Journal']
NATURES = ['Contrôle budgétaire', 'Révision de montant', "Correction d'encodage", 'Changement de phase', 'Dates du projet', 'Autre']
J_COLS = [("Date de l'événement", 70), ('N°', 46), ('Site', 38), ('Champ modifié', 96), ('Nature', 104), ('Ancienne valeur', 86),
          ('Nouvelle valeur', 86), ('Motif', 168), ('Mise à jour', 116), ('Fichier de contrôle', 118), ('Auteur', 88), ('Justificatif', 84)]
largeurs(J, [px for _, px in J_COLS])
NJ = len(J_COLS)
r = titre(J, 1, 'Journal des modifications',
          '="Lignes réelles du « Journal des modifications des projets » pour les projets en cours, de la plus récente à la plus ancienne. Lignes « Donnée fictive » exclues : "&pFictives&"."', NJ, 22)
r += 1
JH = r
for k, (c, px) in enumerate(J_COLS, 1):
    S(J.cell(JH, k), c, pt=8.5, b=True, col=ENCRE2, h='left', va='bottom', wrap=True, bord=Border(bottom=moy()))
hauteur(J, JH, 28)
# aucune ligne réelle à ce jour : une seule ligne, le message dans la première colonne (même convention que l'Office Script)
S(J.cell(JH + 1, 1), None if VIDE else 'Aucune modification réelle enregistrée à ce jour.', pt=9.5, i=True, col=ENCRE2, bord=Border(bottom=fin()))
for k in range(2, NJ + 1):
    S(J.cell(JH + 1, k), None, pt=9, bord=Border(bottom=fin()))
hauteur(J, JH + 1, 18)
table(J, 'tJournal', 'A%d:%s%d' % (JH, L(NJ), JH + 1), [c for c, _ in J_COLS])
r = JH + 3
etiquette(J, r, 1, 'Comment lire les colonnes', NJ); hauteur(J, r, 20)
NOTES_J = [
    ('Nature', 'la sorte de changement, choisie à chaque mise à jour dans MIHA : ' + ' · '.join(NATURES) +
     ". Une correction d'encodage ne comptera jamais dans une évolution des montants."),
    ('Mise à jour', "date et heure de l'enregistrement dans MIHA, puis un rang (jj/mm/aaaa hh:mm · nnn). Toutes les lignes enregistrées "
     "ensemble (une ligne par champ modifié) portent la même valeur, et le justificatif déposé avec elles aussi."),
    ('Justificatif', "demandé quand un montant monte ou baisse, jamais obligatoire ; nom du fichier rangé dans la bibliothèque « Exports MIHA », "
     "dossier Justificatifs, sous le n° du projet."),
]
for lib, txt in NOTES_J:
    r += 1
    S(J.cell(r, 1), lib, pt=8.5, b=True, col=ENCRE2, va='top')
    J.merge_cells(start_row=r, start_column=2, end_row=r, end_column=NJ)
    S(J.cell(r, 2), txt, pt=8.5, col=ENCRE2, wrap=True, va='top')
    hauteur(J, r, 4 + 11 * lignes(txt, 8.5, sum(px for _, px in J_COLS[1:])))
J.print_title_rows = '%d:%d' % (JH, JH)
J.print_area = 'A1:%s%d' % (L(NJ), r)
mise_en_page(J, 'landscape', 'Journal des modifications', echelle=95, marges=(0.35, 0.35, 0.75, 0.7))

# ================================================================ Échéances (contenu exact de B/CONFRONTATION.md §2 : aucun montant, aucune barre)
EC2 = W['Échéances']
# largeurs réelles de B (1 036 px utiles, Intitulé ramené de 330 à 320) ; la jauge de phase est placée avant le mot, comme au Registre et chez A
ECH_COLS = [('Échéance', 150), ('N°', 52), ('Intitulé', 310), ('Hôpital', 100), ('F', 18), ('Pg', 18), ('Pj', 18), ('E', 18),
            ('Phase', 92), ('Début', 72), ('Fin', 82), ('État de la fin', 86)]
NE = len(ECH_COLS)
largeurs(EC2, [px for _, px in ECH_COLS])                # même convention que les autres feuilles (rendu LibreOffice ≈ Excel + 7 %)
NOMS_E = [c for c, _ in ECH_COLS]
CF = L(NOMS_E.index('Fin') + 1)
NB = 'SUMPRODUCT(--(tProjets[N°]<>""))'
DTXT = lambda x: 'RIGHT("0"&DAY({x}),2)&"/"&RIGHT("0"&MONTH({x}),2)&"/"&YEAR({x})'.format(x=x)
Q = 'DATE(YEAR(pAujourdhui),3*ROUNDUP(MONTH(pAujourdhui)/3,0)+1,0)'           # dernier jour du trimestre de l'export
r = titre(EC2, 1, 'Échéances des projets datés',
          '=COUNT(tProjets[Début])&" projets en cours ont un Début sur "&{nb}&" ; "&COUNT(tProjets[Fin])&" ont aussi une Fin. Classés par échéance au "&IF(pAujourdhui=0,"jour de l\'export",{d})&", les fins dépassées en tête. Aucune date n\'est déduite ; la phase est celle du jour de l\'export."'.format(nb=NB, d=DTXT('pAujourdhui')),
          NE, 30)
hauteur(EC2, r, 10)
r += 1
# 8 tuiles (2 rangées de 4, calées sur les groupes de colonnes du tableau) : libellé, nombre ; une tuile vide n'est pas remplie
TUILES = [('"Fin dépassée"', True), ('IF(pAujourdhui=0,"Fin d\'ici à la fin du trimestre","Fin d\'ici au "&' + DTXT(Q) + ')', False)]
for k in range(1, 5):
    x = 'EDATE(%s+1,%d)' % (Q, 3 * (k - 1))
    TUILES.append(('IF(pAujourdhui=0,"Trimestre suivant %d","Fin en T"&ROUNDUP(MONTH(%s)/3,0)&" "&YEAR(%s))' % (k, x, x), False))
TUILES += [('"Fin non renseignée"', False), ('"Sans dates"', False)]
SPANS = [(1, 2), (3, 3), (4, 8), (9, NE)]
for i, (lib, danger) in enumerate(TUILES):
    rl = r + (i // 4) * 3
    c1, c2 = SPANS[i % 4]
    if c2 > c1:
        EC2.merge_cells(start_row=rl, start_column=c1, end_row=rl, end_column=c2)
        EC2.merge_cells(start_row=rl + 1, start_column=c1, end_row=rl + 1, end_column=c2)
    cnt = '%s-COUNT(tProjets[Début])' % NB if i == 7 else 'COUNTIF(tEcheances[Échéance],%s%d)' % (L(c1), rl)
    S(EC2.cell(rl, c1), '=' + lib, pt=9, b=True, col=DANGER if danger else ENCRE2, va='bottom', indent=0,
      bord=Border(top=Side(style='thick', color=DANGER if danger else MARQUE)))
    S(EC2.cell(rl + 1, c1), '=IF({c}=0,"",{c})'.format(c=cnt), pt=18, b=True, col=DANGER if danger else MARQUE, fmt='0', va='center')
    for k in range(c1 + 1, c2 + 1):
        EC2.cell(rl, k).border = Border(top=Side(style='thick', color=DANGER if danger else MARQUE))
    EC2.conditional_formatting.add('%s%d' % (L(c1), rl), FormulaRule(formula=['%s%d=""' % (L(c1), rl + 1)], font=Font(color='8A9EA1', bold=False)))
for k, hh in enumerate([17, 26, 6, 17, 26, 8]):
    hauteur(EC2, r + k, hh)
# « Sans dates » et les 3 règles de lecture de B, placés sous les tuiles (et non sous le tableau) : le tableau tient en 2 pages
r += 6
parts = ''.join('&IF(SUMPRODUCT((tProjets[Site]="{c}")*NOT(ISNUMBER(tProjets[Début])))>0,", {n} "&SUMPRODUCT((tProjets[Site]="{c}")*NOT(ISNUMBER(tProjets[Début]))),"")'.format(c=c, n=n)
                for _, c, n in SITES)
EC2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=NE)
S(EC2.cell(r, 1), '="Sans dates : "&({nb}-COUNT(tProjets[Début]))&" projets en cours n\'ont pas de Début. Par hôpital : "&MID(""{p},3,999)&". Ils figurent au Registre."'.format(nb=NB, p=parts),
  pt=9, col=ENCRE2, wrap=True, va='top')
hauteur(EC2, r, 26)
for txt in ["Fin dépassée : Fin antérieure à la date de l'export, projet toujours en cours. Ce n'est pas un jugement de retard : la liste ne dit pas si la date est à mettre à jour.",
            "La phase est celle du jour de l'export ; la Liste des projets ne contient aucune date de phase.",
            "Aucune date n'est déduite : un Début sans Fin reste « non renseignée », un projet sans Début n'est pas dans ce tableau."]:
    r += 1
    EC2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=NE)
    S(EC2.cell(r, 1), txt, pt=8.5, i=True, col=ENCRE2, wrap=True, va='top')
    hauteur(EC2, r, 13.5)
r += 1
hauteur(EC2, r, 12)
EH2 = r + 1
for k, (c, px) in enumerate(ECH_COLS, 1):
    lad = c in LAD
    S(EC2.cell(EH2, k), c, pt=7.5 if lad else 8.5, b=True, col=ENCRE2, h='center' if lad else 'left', va='bottom', wrap=not lad,
      bord=Border(bottom=moy(), top=epais(RAMPE[LAD.index(c)]) if lad else RIEN))
hauteur(EC2, EH2, 28)
TE = 'tEcheances[[#This Row],[%s]]'
look_e = lambda col: 'IFERROR(IF(INDEX(tProjets[{c}],MATCH({n},tProjets[N°],0))="","",INDEX(tProjets[{c}],MATCH({n},tProjets[N°],0))),"")'.format(c=col, n=TE % 'N°')
CALC_E = {'Intitulé': look_e('Intitulé'), 'Hôpital': look_e('Hôpital'), 'Phase': look_e('Phase'), 'Début': look_e('Début'),
          'Fin': 'IF({n}="","",IF(ISNUMBER(INDEX(tProjets[Fin],MATCH({n},tProjets[N°],0))),INDEX(tProjets[Fin],MATCH({n},tProjets[N°],0)),"non renseignée"))'.format(n=TE % 'N°'),
          'État de la fin': 'IF({n}="","",IF(NOT(ISNUMBER({f})),"non renseignée",IF({f}<pAujourdhui,"dépassée","à venir")))'.format(n=TE % 'N°', f=TE % 'Fin'),
          'F': jauge_f(TE % 'Phase', 1), 'Pg': jauge_f(TE % 'Phase', 2), 'Pj': jauge_f(TE % 'Phase', 3), 'E': jauge_f(TE % 'Phase', 4)}


def libelle_ech(p):
    """ce que calcule ProjEcheances(t) dans MIHA (B) : le libellé de groupe écrit par le flux"""
    f = p['fin']
    if f is None:
        return 'Fin non renseignée'
    if f < AUJ:
        return 'Fin dépassée'
    qm = 3 * ((AUJ.month - 1) // 3 + 1)
    qfin = (datetime.date(AUJ.year + (qm == 12), qm % 12 + 1, 1) - datetime.timedelta(days=1))
    if f <= qfin:
        return "Fin d'ici au " + qfin.strftime('%d/%m/%Y')
    return 'Fin en T%d %d' % ((f.month - 1) // 3 + 1, f.year)


lignes_e = [None] if VIDE else ECH
for i, p in enumerate(lignes_e):
    rr = EH2 + 1 + i
    for k, (c, px) in enumerate(ECH_COLS, 1):
        if c == 'Échéance':
            v = None if p is None else libelle_ech(p)
        elif c == 'N°':
            v = None if p is None else p['id']
        else:
            v = '=' + CALC_E[c]
        fmt = DATE if c in ('Début', 'Fin') else JAUGE_FMT if c in LAD else '@' if c == 'N°' else None
        S(EC2.cell(rr, k), v, pt=8.5 if c in LAD else 9, col=ENCRE2 if c in ('Échéance', 'Hôpital') else RAMPE[LAD.index(c)] if c in LAD else ENCRE,
          h='center' if c in LAD else 'left', va='top', wrap=(c == 'Intitulé'), fmt=fmt, bord=Border(bottom=fin()))
    hauteur(EC2, rr, 14.5 + 11 * ((1 if p is None else lignes(p['title'], 9, 310)) - 1))
EDER = EH2 + len(lignes_e)
table(EC2, 'tEcheances', 'A%d:%s%d' % (EH2, L(NE), EDER), NOMS_E, calc=CALC_E)
ZE = EH2 + 300
EC2.conditional_formatting.add('%s%d:%s%d' % (L(5), EH2 + 1, L(8), ZE), FormulaRule(formula=['%s%d=0' % (L(5), EH2 + 1)], font=Font(color=TRAITFORT)))
DEB_E = 'AND($B{r}<>"",$A{r}<>$A{p})'.format(r=EH2 + 1, p=EH2)
# Échéance : gras sur la 1re ligne du groupe, gris ensuite (comme « Hôpital » au Registre) ; « Fin dépassée » en Danger
EC2.conditional_formatting.add('A%d:A%d' % (EH2 + 1, ZE), FormulaRule(formula=['AND(%s,$A%d="Fin dépassée")' % (DEB_E, EH2 + 1)], stopIfTrue=True,
                               font=Font(bold=True, color=DANGER), border=Border(top=Side(style='thin', color=MARQUE))))
EC2.conditional_formatting.add('A%d:A%d' % (EH2 + 1, ZE), FormulaRule(formula=[DEB_E], stopIfTrue=True, font=Font(bold=True, color=MARQUE),
                               border=Border(top=Side(style='thin', color=MARQUE))))
EC2.conditional_formatting.add('B%d:%s%d' % (EH2 + 1, L(NOMS_E.index('Début') + 1), ZE), FormulaRule(formula=[DEB_E], border=Border(top=Side(style='thin', color=MARQUE))))
# Fin : dépassée en rouge ET gras ; « non renseignée » en italique gris ; État de la fin : le mot, sans dépendre de la couleur
for col in (CF, L(NE)):
    EC2.conditional_formatting.add('%s%d:%s%d' % (col, EH2 + 1, col, ZE), FormulaRule(
        formula=['AND(%s,ISNUMBER($%s%d),$%s%d<pAujourdhui)' % (DEB_E, CF, EH2 + 1, CF, EH2 + 1)], stopIfTrue=True,
        font=Font(bold=True, color=DANGER), border=Border(top=Side(style='thin', color=MARQUE))))
    EC2.conditional_formatting.add('%s%d:%s%d' % (col, EH2 + 1, col, ZE), FormulaRule(
        formula=['AND(%s,NOT(ISNUMBER($%s%d)))' % (DEB_E, CF, EH2 + 1)], stopIfTrue=True,
        font=Font(italic=True, color=ENCRE2), border=Border(top=Side(style='thin', color=MARQUE))))
    EC2.conditional_formatting.add('%s%d:%s%d' % (col, EH2 + 1, col, ZE), FormulaRule(formula=[DEB_E], stopIfTrue=True,
                                   border=Border(top=Side(style='thin', color=MARQUE))))
    EC2.conditional_formatting.add('%s%d:%s%d' % (col, EH2 + 1, col, ZE), FormulaRule(
        formula=['AND(ISNUMBER($%s%d),$%s%d<pAujourdhui)' % (CF, EH2 + 1, CF, EH2 + 1)], stopIfTrue=True, font=Font(bold=True, color=DANGER)))
    EC2.conditional_formatting.add('%s%d:%s%d' % (col, EH2 + 1, col, ZE), FormulaRule(
        formula=['AND($B%d<>"",NOT(ISNUMBER($%s%d)))' % (EH2 + 1, CF, EH2 + 1)], font=Font(italic=True, color=ENCRE2)))
r = EDER
EC2.print_title_rows = '%d:%d' % (EH2, EH2)
EC2.print_area = 'A1:%s%d' % (L(NE), r)
PLAN_ECH = paginer(EC2, EH2, [libelle_ech(p) for p in lignes_e], (0.75, 0.7), 100) if not VIDE else None
mise_en_page(EC2, 'landscape', 'Échéances des projets datés', echelle=100, marges=(0.45, 0.45, 0.75, 0.7))

# ================================================================ tableaux « par hôpital » (Phases, Montants, Écarts)


def masque(t, code_ref):
    return {'site': '(tProjets[Site]=%s)' % code_ref, 'bassin': '(tProjets[Bassin]=%s)' % code_ref,
            'total': '(tProjets[N°]<>"")'}[t]


def style_ligne(ws, rr, ncol, t, h=17):
    gras = t != 'site'
    for k in range(1, ncol + 1):
        c = ws.cell(rr, k)
        c.font = Font(name=POLICE, size=10, bold=gras, color=MARQUE if t == 'total' else ENCRE)
        if t == 'bassin':
            c.fill = PatternFill('solid', start_color=FOND, end_color=FOND)
            c.border = Border(bottom=fin())
        elif t == 'total':
            c.border = Border(top=moy(), bottom=moy())
        else:
            c.border = Border(bottom=fin())
    hauteur(ws, rr, h)


def colonne_hop(ws, r0, ncol):
    """colonnes 1 et 2 : libellé et code ; renvoie {ligne: (type, ref du code)}"""
    out = {}
    for i, (t, code, lib) in enumerate(LIGNES_HOP):
        rr = r0 + i
        style_ligne(ws, rr, ncol, t)
        S(ws.cell(rr, 1), lib, pt=10, b=(t != 'site'), col=MARQUE if t == 'total' else ENCRE, indent=1 if t == 'site' else 0,
          fill=FOND if t == 'bassin' else None, bord=ws.cell(rr, 1).border)
        S(ws.cell(rr, 2), code, pt=9, col=ENCRE2, fill=FOND if t == 'bassin' else None, bord=ws.cell(rr, 2).border)
        out[rr] = (t, '$B$%d' % rr)
    return out


def regle_texte(ws, plage, premiere):
    """« non renseigné » et « – » : italique Encre2 (vide n'est pas 0)"""
    ws.conditional_formatting.add(plage, FormulaRule(formula=['ISTEXT(%s)' % premiere], font=Font(italic=True, color=ENCRE2, bold=False)))


# ---------------------------------------------------------------- Phases (portrait)
F_ = W['Phases']
largeurs(F_, [176, 42, 104, 104, 104, 104, 56])       # 690 px
r = titre(F_, 1, 'Où en sont les projets',
          "Nombre de projets en cours par phase, hôpital par hôpital. Le registre donne la phase de chaque projet ; il est trié par phase.", 7)
r += 1
FH = r
for k, t_ in enumerate(['Bassin · hôpital', 'Code'] + PHASES + ['Total']):
    lad = 2 <= k <= 5
    S(F_.cell(FH, k + 1), jauge_riche(k - 1, t_, pt=8.5, sep='\n') if lad else t_, pt=9, b=True, col=ENCRE2, h='left' if k < 2 else 'right', va='bottom',
      bord=Border(bottom=moy()), wrap=lad)
hauteur(F_, FH, 30)
LH = colonne_hop(F_, FH + 1, 7)
for rr, (t, ref) in LH.items():
    m = masque(t, ref)
    for j, ph in enumerate(PHASES):
        S(F_.cell(rr, 3 + j), '=SUMPRODUCT(%s*(tProjets[Phase]="%s"))' % (m, ph), h='right', fmt='0', bord=F_.cell(rr, 3 + j).border,
          b=(t != 'site'), col=MARQUE if t == 'total' else ENCRE, fill=FOND if t == 'bassin' else None)
    S(F_.cell(rr, 7), '=SUM(C{0}:F{0})'.format(rr), h='right', fmt='0', b=True, col=MARQUE if t == 'total' else ENCRE,
      bord=F_.cell(rr, 7).border, fill=FOND if t == 'bassin' else None)
F_TOT = max(LH)
r = F_TOT + 1
F_.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
S(F_.cell(r, 1), '="Contrôle : "&G%d&" projets au total ; "&(G%d-SUMPRODUCT(--(tProjets[N°]<>"")))&" projet hors des hôpitaux listés."' % (F_TOT, F_TOT),
  pt=8.5, i=True, col=ENCRE2)
F_.cell(r, 1).value = '=IF(G{0}=SUMPRODUCT(--(tProjets[N°]<>"")),"Tous les projets du registre sont rattachés à un hôpital de la liste.",' \
                      '"Attention : "&(SUMPRODUCT(--(tProjets[N°]<>""))-G{0})&" projet(s) du registre hors des hôpitaux listés.")'.format(F_TOT)
hauteur(F_, r, 18)
r += 2
etiquette(F_, r, 1, 'Projets par phase et par hôpital', 7); hauteur(F_, r, 22)
CH_ROW = r + 1
# données du graphique : les 9 lignes « site » (référence à des cellules non contiguës -> zone dédiée, cachée à l'impression)
# on place la série du graphique dans des colonnes à droite de la zone d'impression (I:M), liées par formules
lignes_site = [rr for rr, (t, _) in LH.items() if t == 'site']
S(F_.cell(FH, 9), 'Hôpital', pt=8, col=ENCRE2)
for j, ph in enumerate(PHASES):
    S(F_.cell(FH, 10 + j), ph, pt=8, col=ENCRE2)
for i, rr in enumerate(lignes_site):
    S(F_.cell(FH + 1 + i, 9), '=A%d' % rr, pt=8, col=ENCRE2)
    for j in range(4):
        S(F_.cell(FH + 1 + i, 10 + j), '=%s%d' % (L(3 + j), rr), pt=8, col=ENCRE2, fmt='0')
for k in range(9, 14):
    F_.column_dimensions[L(k)].width = 12
    F_.column_dimensions[L(k)].hidden = True      # données du graphique (liées au tableau) : masquées, le graphique les lit quand même
F_.column_dimensions['H'].width = 2
ch = BarChart()
ch.type = 'bar'
ch.grouping = 'stacked'
ch.overlap = 100
ch.gapWidth = 60
ch.roundedCorners = False
ch.visible_cells_only = False
for j in range(4):
    ref = Reference(F_, min_col=10 + j, min_row=FH, max_row=FH + len(lignes_site))
    ch.add_data(ref, titles_from_data=True)
ch.set_categories(Reference(F_, min_col=9, min_row=FH + 1, max_row=FH + len(lignes_site)))
for j, s in enumerate(ch.series):
    s.graphicalProperties = GraphicalProperties(solidFill=RAMPE[j])
    s.graphicalProperties.line = LineProperties(solidFill=BLANC, w=19050)   # 1,5 pt : l'écart de surface entre segments
ch.y_axis.scaling.orientation = 'minMax'
ch.x_axis.scaling.orientation = 'maxMin'          # même ordre que le tableau, de haut en bas
ch.x_axis.delete = False
ch.y_axis.delete = False
ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=TRAIT, w=6350))
ch.y_axis.number_format = '0'
ch.y_axis.majorUnit = 5
ch.y_axis.crosses = 'max'
for ax in (ch.x_axis, ch.y_axis):
    ax.graphicalProperties = GraphicalProperties(ln=LineProperties(solidFill=TRAIT, w=6350))
    ax.txPr = RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=CharacterProperties(sz=900, solidFill=ENCRE2, latin=DFont(typeface=POLICE))), endParaRPr=CharacterProperties())])
ch.x_axis.majorTickMark = 'none'
ch.y_axis.majorTickMark = 'none'
ch.legend.position = 'b'
ch.legend.overlay = False
ch.legend.txPr = RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=CharacterProperties(sz=900, solidFill=ENCRE, latin=DFont(typeface=POLICE))), endParaRPr=CharacterProperties())])
ch.title = None
ch.graphical_properties = GraphicalProperties(ln=LineProperties(noFill=True))
ch.width = 17.6
ch.height = 9.2
F_.add_chart(ch, 'A%d' % CH_ROW)
ALT_CHART.setdefault('Phases', []).append("Graphique en barres empilées : nombre de projets en cours par phase (Faisabilité, Programmation, Projet, Exécution) "
                 "pour chacun des 9 hôpitaux et entités ; les valeurs sont celles du tableau au-dessus.")
for k in range(CH_ROW, CH_ROW + 18):
    hauteur(F_, k, 15)
r = CH_ROW + 18
F_.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
S(F_.cell(r, 1), "Une teinte par phase, du clair (Faisabilité) au foncé (Exécution) : l'ordre des phases se lit dans l'ordre des teintes. "
  "Les valeurs exactes sont dans le tableau.", pt=8.5, i=True, col=ENCRE2, wrap=True, va='top')
hauteur(F_, r, 26)
F_.print_area = 'A1:G%d' % r
mise_en_page(F_, 'portrait', 'Où en sont les projets', une_page=True)

# ---------------------------------------------------------------- Montants (paysage)
MT = W['Montants']
largeurs(MT, [196, 46, 66, 116, 84, 116, 84, 116, 84, 116, 84])    # 1108 ? -> ajusté plus bas
largeurs(MT, [180, 44, 62, 108, 78, 108, 78, 108, 78, 108, 78])     # 1030 px
r = titre(MT, 1, 'Ce qui est renseigné',
          "Sommes des montants TVAC, hôpital par hôpital. Chaque somme ne porte que sur les projets où le montant est renseigné "
          "(n / N) ; un montant vide n'est jamais compté comme 0 €.", 11, 22)
r += 1
MH = r
CHAMPS = [('Budget TVAC', BUD), ('Estimation revue TVAC', REV), ('Engagé TVAC', ENG), ('Facturé TVAC', FAC)]
hd = ['Bassin · hôpital', 'Code', 'Projets']
for c, _ in CHAMPS:
    hd += [c, 'renseignés']
for k, t_ in enumerate(hd):
    S(MT.cell(MH, k + 1), t_, pt=9, b=True, col=ENCRE2, h='left' if k < 2 else 'right', va='bottom', wrap=True, bord=Border(bottom=moy()))
hauteur(MT, MH, 28)
LH_M = colonne_hop(MT, MH + 1, 11)
for rr, (t, ref) in LH_M.items():
    m = masque(t, ref)
    gras = t != 'site'
    colr = MARQUE if t == 'total' else ENCRE
    fl = FOND if t == 'bassin' else None
    S(MT.cell(rr, 3), '=SUMPRODUCT(--%s)' % m, h='right', fmt='0', b=gras, col=colr, fill=fl, bord=MT.cell(rr, 3).border)
    for j, (c, f) in enumerate(CHAMPS):
        cs, cn = 4 + 2 * j, 5 + 2 * j
        n_f = 'SUMPRODUCT(%s*ISNUMBER(%s))' % (m, f)
        S(MT.cell(rr, cs), '=IF(%s=0,"non renseigné",SUMPRODUCT(%s*ISNUMBER(%s),%s))' % (n_f, m, f, f), h='right', fmt=EUR, b=gras,
          col=colr, fill=fl, bord=MT.cell(rr, cs).border)
        S(MT.cell(rr, cn), '=%s&" / "&C%d' % (n_f, rr), h='right', pt=9, col=ENCRE2, fill=fl, bord=MT.cell(rr, cn).border)
for j in range(4):
    cs_ = L(4 + 2 * j)
    regle_texte(MT, '%s%d:%s%d' % (cs_, MH + 1, cs_, max(LH_M)), '%s%d' % (cs_, MH + 1))
for j in range(4):
    cn = L(5 + 2 * j)
    for rr in LH_M:
        MT['%s%d' % (cn, rr)].font = Font(name=POLICE, size=9, color=ENCRE2, italic=False)
M_TOT = max(LH_M)
r = M_TOT + 2
MT.merge_cells(start_row=r, start_column=1, end_row=r, end_column=11)
S(MT.cell(r, 1), "Lecture : « 13 / 25 » = 13 projets renseignés sur 25 projets en cours de l'hôpital. « non renseigné » : aucun projet de la ligne "
  "n'a ce montant ; la somme n'est pas 0 €.", pt=8.5, i=True, col=ENCRE2, wrap=True, va='top')
MT.cell(r, 1).value = ('="Lecture : « "&E{j}&" » = projets renseignés sur projets en cours de la ligne. « non renseigné » : aucun projet de la ligne '
                       'n\'a ce montant ; ce n\'est pas 0 €."').format(j=MH + 2)
hauteur(MT, r, 18)
MT.print_area = 'A1:K%d' % r
mise_en_page(MT, 'landscape', 'Ce qui est renseigné', une_page=True, marges=(0.45, 0.45, 0.75, 0.7))

# ---------------------------------------------------------------- Écarts (paysage)
EC = W['Écarts']
largeurs(EC, [180, 44, 120, 56, 100, 56, 100, 56, 96, 112, 96])      # 1016 px
r = titre(EC, 1, "Ce que l'on peut comparer",
          "Écart et taux calculés seulement sur les projets qui ont les deux montants et un budget supérieur à 0 € ; « sur » = nombre de ces "
          "projets. Les trois dernières colonnes comptent les projets repérés par les règles A, B et C (page Points d'attention).", 11, 30)
r += 1
EH = r
hd = ['Bassin · hôpital', 'Code', 'Écart estimation − budget', 'sur', "Taux d'engagement", 'sur', 'Taux de facturation', 'sur',
      'A · engagé > budget', '="B · estimation > budget + "&FIXED(pSeuil*100,0)&" %"', 'C · à vérifier']
for k, t_ in enumerate(hd):
    S(EC.cell(EH, k + 1), t_, pt=9, b=True, col=ENCRE2, h='left' if k < 2 else ('center' if t_ == 'sur' else 'right'), va='bottom', wrap=True,
      bord=Border(bottom=moy()))
hauteur(EC, EH, 30)
LH_E = colonne_hop(EC, EH + 1, 11)
ECA = 'tProjets[Écart si comparable]'
for rr, (t, ref) in LH_E.items():
    m = masque(t, ref)
    gras = t != 'site'
    colr = MARQUE if t == 'total' else ENCRE
    fl = FOND if t == 'bassin' else None
    nc = 'SUMPRODUCT(%s*ISNUMBER(%s))' % (m, ECA)
    S(EC.cell(rr, 3), '=IF(%s=0,"–",SUMPRODUCT(%s*ISNUMBER(%s),%s))' % (nc, m, ECA, ECA), h='right', fmt=EUR_S, b=gras, col=colr, fill=fl, bord=EC.cell(rr, 3).border)
    S(EC.cell(rr, 4), '=%s' % nc, h='center', fmt='0', pt=9, col=ENCRE2, fill=fl, bord=EC.cell(rr, 4).border)
    for j, (num_, ok) in enumerate([(ENG, CE), (FAC, CF_)]):
        c_t, c_n = 5 + 2 * j, 6 + 2 * j
        S(EC.cell(rr, c_t), '=IF(SUMPRODUCT({m}*{ok})=0,"–",SUMPRODUCT({m}*{ok},{n})/SUMPRODUCT({m}*{ok},{b}))'.format(m=m, ok=ok, n=num_, b=BUD),
          h='right', fmt=PCT, b=gras, col=colr, fill=fl, bord=EC.cell(rr, c_t).border)
        S(EC.cell(rr, c_n), '=SUMPRODUCT(%s*%s)' % (m, ok), h='center', fmt='0', pt=9, col=ENCRE2, fill=fl, bord=EC.cell(rr, c_n).border)
    for j, code in enumerate('ABC'):
        crit = {'site': ',tSurveiller[Site],%s' % ref, 'bassin': ',tSurveiller[Bassin],%s' % ref, 'total': ''}[t]
        S(EC.cell(rr, 9 + j), '=COUNTIFS(tSurveiller[Règle],"%s"%s)' % (code, crit), h='right', fmt='0', b=gras, col=colr, fill=fl,
          bord=EC.cell(rr, 9 + j).border)
E_TOT = max(LH_E)
regle_texte(EC, 'C%d:C%d' % (EH + 1, E_TOT), 'C%d' % (EH + 1))
regle_texte(EC, 'E%d:E%d' % (EH + 1, E_TOT), 'E%d' % (EH + 1))
regle_texte(EC, 'G%d:G%d' % (EH + 1, E_TOT), 'G%d' % (EH + 1))
for col in ('E', 'G'):
    EC.conditional_formatting.add('%s%d:%s%d' % (col, EH + 1, col, E_TOT),
                                  FormulaRule(formula=['AND(ISNUMBER(%s%d),%s%d>1)' % (col, EH + 1, col, EH + 1)], font=Font(color=DANGER, bold=True)))
EC.conditional_formatting.add('I%d:K%d' % (EH + 1, E_TOT), FormulaRule(formula=['I%d=0' % (EH + 1)], font=Font(color='8A9EA1')))
r = E_TOT + 2
for txt in ["Un taux supérieur à 100 % est en rouge et en gras : sur ces projets, l'engagé (ou le facturé) dépasse le budget.",
            '="Projet exclu des comparaisons et signalé à part : budget de 0 € avec une estimation (règle C). Aujourd\'hui : "&COUNTIFS(tSurveiller[Règle],"C")&" donnée(s) à vérifier au total."']:
    EC.merge_cells(start_row=r, start_column=1, end_row=r, end_column=11)
    S(EC.cell(r, 1), txt, pt=8.5, i=True, col=ENCRE2)
    hauteur(EC, r, 16)
    r += 1
EC.print_area = 'A1:K%d' % (r - 1)
mise_en_page(EC, 'landscape', "Ce que l'on peut comparer", une_page=True, marges=(0.45, 0.45, 0.75, 0.7))

# ================================================================ Essentiel (portrait)
E = W['Essentiel']
largeurs(E, [158, 14, 158, 14, 158, 14, 158])        # 674 px
r = titre(E, 1, "L'essentiel",
          '="Projets en cours au "&DAY(pSuiviAu)&" "&CHOOSE(MONTH(pSuiviAu),"janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre")&" "&YEAR(pSuiviAu)&", date du suivi budgétaire. Montants TVAC en euros, tous calculés sur le registre."',
          7, 20)
if VIDE:
    E.cell(3, 1).value = '="Projets en cours. Montants TVAC, en euros. Tout chiffre de cette page est calculé sur le registre."'
MTOT = "'Montants'!"
ETOT = "'Écarts'!"
r += 1
etiquette(E, r, 1, 'Ce que disent les données', 7); hauteur(E, r, 22)
NPROJ = "'Phases'!$G$%d" % F_TOT
NEXE = "'Phases'!$F$%d" % F_TOT
nb_hop = '+'.join("('Phases'!$G$%d>0)" % rr for rr in lignes_site)
b_s, b_n = MTOT + '$D$%d' % M_TOT, 'COUNT(%s)' % BUD
PHR = [
    '=%s&" projets en cours, répartis sur "&(%s)&" hôpitaux et entités ; "&%s&" sont en exécution."' % (NPROJ, nb_hop, NEXE),
    '=IF({n}=0,"Aucun budget n\'est renseigné.","Budget renseigné pour "&{n}&" projets sur "&{N}&" : "&FIXED({s},0)&" € au total.")'.format(n=b_n, N=NPROJ, s=b_s),
    '=IF({N}=0,"Le registre est vide.",IF({N}-{n}=0,"Tous les projets ont un budget.","Les "&({N}-{n})&" autres n\'ont pas de budget encodé : ils ne sont pas comptés comme 0 €."))'.format(n=b_n, N=NPROJ),
    '=IF({nc}=0,"Aucun projet n\'a à la fois un budget et une estimation revue.","Sur les "&{nc}&" projets qui ont un budget et une estimation revue, l\'estimation "&IF({e}>=0,"dépasse le budget de ","est inférieure au budget de ")&FIXED(ABS({e}),0)&" €.")'.format(nc=ETOT + '$D$%d' % E_TOT, e=ETOT + '$C$%d' % E_TOT),
    '=IF({ne}=0,"Engagé : aucun projet comparable.","Engagé : "&FIXED({te}*100,1)&" % du budget, sur "&{ne}&" projets.")&"  "&IF({nf}=0,"Facturé : aucun projet comparable.","Facturé : "&FIXED({tf}*100,1)&" % du budget, sur "&{nf}&" projets.")'.format(
        ne=ETOT + '$F$%d' % E_TOT, te=ETOT + '$E$%d' % E_TOT, nf=ETOT + '$H$%d' % E_TOT, tf=ETOT + '$G$%d' % E_TOT),
    '="Journal des modifications : "&COUNT(tJournal[Date de l\'événement])&IF(COUNT(tJournal[Date de l\'événement])>1," lignes réelles, "," ligne réelle, ")&pFictives&IF(pFictives>1," lignes fictives exclues"," ligne fictive exclue")&" ; aucune tendance n\'est calculée."',
]
for k, f in enumerate(PHR, 1):
    r += 1
    E.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
    S(E.cell(r, 1), f, pt=10.5, va='center', bord=Border(left=Side(style='medium', color=ACCENT)), indent=1)
    hauteur(E, r, 19)
r += 1
hauteur(E, r, 12)


def tuiles(ws, r, items, label):
    """ligne de tuiles : libellé (filet marque au-dessus), valeur, base"""
    etiquette(ws, r, 1, label, 7); hauteur(ws, r, 22)
    r += 1
    hauteur(ws, r, 8)
    r += 1
    for j, (lib, f, fmt, base, couleur) in enumerate(items):
        c = 1 + 2 * j
        S(ws.cell(r, c), lib, pt=9, b=True, col=ENCRE2, bord=Border(top=Side(style='thick', color=MARQUE)), va='bottom')
        if couleur:
            ws.cell(r, c).value = jauge_riche(couleur, lib, pt=9)
        S(ws.cell(r + 1, c), f, pt=18, b=True, col=MARQUE, fmt=fmt, va='center')
        S(ws.cell(r + 2, c), base, pt=9, col=ENCRE2, va='top', wrap=True)
    hauteur(ws, r, 20); hauteur(ws, r + 1, 28); hauteur(ws, r + 2, 26)
    regle_texte(ws, 'A%d:G%d' % (r + 1, r + 1), 'A%d' % (r + 1))
    return r + 3


items = []
for j, (c, f) in enumerate(CHAMPS):
    col_s, col_n = L(4 + 2 * j), L(5 + 2 * j)
    items.append((c, '=%s$%s$%d' % (MTOT, col_s, M_TOT), EUR, '=%s$%s$%d&" renseignés"' % (MTOT, col_n, M_TOT), None))
r = tuiles(E, r, items, 'Les quatre montants (somme · couverture)')
hauteur(E, r, 12); r += 1
items = [('Écart estimation − budget', '=%s$C$%d' % (ETOT, E_TOT), EUR_S, '="sur "&%s$D$%d&" projets comparables"' % (ETOT, E_TOT), None),
         ("Taux d'engagement", '=%s$E$%d' % (ETOT, E_TOT), PCT, '="engagé / budget, sur "&%s$F$%d&" projets"' % (ETOT, E_TOT), None),
         ('Taux de facturation', '=%s$G$%d' % (ETOT, E_TOT), PCT, '="facturé / budget, sur "&%s$H$%d&" projets"' % (ETOT, E_TOT), None)]
r = tuiles(E, r, items, 'Ce que l\'on peut comparer (budget > 0 et les deux montants)')
hauteur(E, r, 12); r += 1
items = [(ph, "='Phases'!$%s$%d" % (L(3 + j), F_TOT), '0',
          '=IF(%s=0,"",FIXED(\'Phases\'!$%s$%d/%s*100,0)&" %% des projets")' % (NPROJ, L(3 + j), F_TOT, NPROJ), j + 1) for j, ph in enumerate(PHASES)]
r = tuiles(E, r, items, 'Où en sont les projets (phase actuelle)')
hauteur(E, r, 12); r += 1
etiquette(E, r, 1, "Points d'attention (règles écrites ; liste : page Points d'attention)", 7); hauteur(E, r, 22)
LEG_COURT = [('A', '="A · Engagé supérieur au budget"&IF(pSeuilEngage>0," de plus de "&FIXED(pSeuilEngage*100,0)&" %","")'),
             ('B', '="B · Estimation revue supérieure au budget de plus de "&FIXED(pSeuil*100,0)&" % (seuil du module)"'),
             ('C', '="C · Donnée à vérifier (budget 0 € avec estimation"&IF(pFactureEngage="activé",", ou facturé > engagé","")&")"'),
             ('D', '="D · En exécution sans aucun montant renseigné"')]
for code, f in LEG_COURT:
    r += 1
    E.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    S(E.cell(r, 1), f, pt=10, bord=Border(bottom=fin()), indent=1)
    for k in range(2, 7): E.cell(r, k).border = Border(bottom=fin())
    S(E.cell(r, 7), '=COUNTIF(tSurveiller[Règle],"%s")' % code, pt=11, b=True, h='right', fmt='0', bord=Border(bottom=fin()))
    hauteur(E, r, 20)
r += 2
E.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
S(E.cell(r, 1), '=' + CTRL_OK, pt=8.5, i=True, col=ENCRE2)
hauteur(E, r, 16)
E.print_area = 'A1:G%d' % r
mise_en_page(E, 'portrait', "L'essentiel", une_page=True)

# ================================================================ Garde (portrait, sans en-tête)
G = W['Garde']
largeurs(G, [70, 206, 100, 100, 100, 96])          # 672 px
haut = {1: 30, 2: 46, 3: 120, 4: 14, 5: 50, 6: 24, 7: 30, 8: 16, 9: 30, 10: 14, 11: 16, 12: 24, 13: 44, 14: 22}
for k, h in haut.items():
    hauteur(G, k, h)
image(G, 'marque_helora.png', 'A2', 197, 45, 'HELORA (sigle et mot-symbole)')
image(G, 'cote_chaude.png', 'A4', 44, 10, 'Repère graphique (cote orange MIHA)')
S(G['A5'], 'Projets en cours', pt=36, b=True, col=MARQUE, va='bottom')
S(G['A6'], "Module Projets de MIHA · document de lecture et d'impression", pt=13, col=ACC_TXT, va='center')
S(G['A8'], 'SUIVI BUDGÉTAIRE AU', pt=8.5, b=True, col=ENCRE2, va='bottom')
G.merge_cells('A9:C9')
S(G['A9'], '=IF(pSuiviAu="","date à venir",pSuiviAu)', pt=20, b=True, col=ENCRE, fmt=DATE_L, va='center', h='left')
S(G['D8'], 'PÉRIMÈTRE', pt=8.5, b=True, col=ENCRE2, va='bottom')
S(G['D9'], '=%s&" projets en cours"' % NPROJ, pt=20, b=True, col=ENCRE, va='center')
# nom de la personne qui lance l'export (réponse d'Anand, 20 h 09)
S(G['A11'], 'EXPORTÉ PAR', pt=8.5, b=True, col=ENCRE2, va='bottom')
G.merge_cells('A12:C12')
S(G['A12'], '=IF(pAuteur="","(nom écrit par le flux)",pAuteur)', pt=14, b=True, col=ENCRE, va='center')
S(G['D11'], 'LE', pt=8.5, b=True, col=ENCRE2, va='bottom')
G.merge_cells('D12:F12')
S(G['D12'], '=IF(pExportLe="","(date écrite par le flux)",pExportLe)', pt=14, b=True, col=ENCRE, fmt='[$-80C]d mmmm yyyy "à" hh:mm', va='center', h='left')
r = 14
etiquette(G, r, 1, 'Contenu', 6)
SOMMAIRE = [('Essentiel', "L'essentiel", 'les chiffres consolidés et leur couverture', 'portrait'),
            ('Phases', 'Où en sont les projets', 'projets par phase et par hôpital', 'portrait'),
            ('Montants', 'Ce qui est renseigné', 'sommes par hôpital, avec n / N', 'paysage'),
            ('Écarts', "Ce que l'on peut comparer", 'écarts et taux des projets comparables', 'paysage'),
            ('Attention', "Points d'attention", 'projets repérés par une règle écrite', 'paysage'),
            ('Échéances', 'Échéances', 'dates réelles ; fins dépassées en tête', 'paysage'),
            ('Registre', 'Registre des projets', 'liste continue, par hôpital et phase', 'paysage'),
            ('Journal', 'Journal des modifications', 'lignes réelles, nature, mise à jour', 'paysage'),
            ('Méthode', 'Méthode et contrôles', 'couverture, règles, contrôle, paramètres', 'portrait')]
for i, (feuille, lib, desc, o) in enumerate(SOMMAIRE, 1):
    r += 1
    S(G.cell(r, 1), i, pt=11, b=True, col=ACC_TXT, h='right', indent=2, bord=Border(bottom=fin()))
    # lien interne par formule : la cellule garde la mise en forme Helora (pas le bleu souligné d'un lien de cellule)
    S(G.cell(r, 2), '=HYPERLINK("#\'%s\'!A1","%s")' % (feuille, lib.replace('"', '""')), pt=11, b=True, col=ENCRE, bord=Border(bottom=fin()))
    S(G.cell(r, 3), desc, pt=9.5, col=ENCRE2, bord=Border(bottom=fin()))
    S(G.cell(r, 6), o, pt=8.5, col=ENCRE2, h='right', bord=Border(bottom=fin()))
    for k in (4, 5):
        G.cell(r, k).border = Border(bottom=fin())
    hauteur(G, r, 22)
r += 1
hauteur(G, r, 64)
META = [('Périmètre', 'Phases Faisabilité, Programmation, Projet, Exécution de « Liste des projets » (nature de ligne « Projet »).'),
        ('Montants', "TVAC, en euros. Un montant vide reste vide : il n'est jamais compté comme 0 €."),
        ('Source', 'SharePoint masterplan : « Liste des projets » et « Journal des modifications des projets ».'),
        ('PDF', 'Une copie PDF de ce classeur (même contenu, figée) est déposée à côté de lui dans « Exports MIHA ».'),
        ('Contrôle', '=' + CTRL_OK),
        ('Modèle', '=pVersion')]
for lib, val in META:
    r += 1
    S(G.cell(r, 1), lib.upper(), pt=8, b=True, col=ENCRE2, va='top')
    if lib == 'Export':
        # la date est une cellule formatée, pas TEXT() : le code de format de TEXT dépend de la langue d'Excel
        S(G.cell(r, 2), '=IF(pExportLe="","(rempli par le flux)",pExportLe)', pt=9, col=ENCRE, fmt=DATEH, h='left', va='top')
        G.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
        S(G.cell(r, 3), '=IF(pAuteur="","","par "&pAuteur)', pt=9, col=ENCRE, va='top')
    else:
        G.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
        S(G.cell(r, 2), val, pt=9, col=ENCRE, va='top')
    hauteur(G, r, 16)
r += 2
hauteur(G, r, 34)
for k in range(1, 7):
    S(G.cell(r, k), None, fill=MARQUE)
S(G.cell(r, 1), 'MIHA', pt=11, b=True, col=BLANC, fill=MARQUE, indent=1)
S(G.cell(r, 2), "Management de l'Information Hélora Augmenté", pt=9, col='D6E0E1', fill=MARQUE)
S(G.cell(r, 6), 'Les données se corrigent dans MIHA, pas dans ce classeur.', pt=8.5, col='D6E0E1', fill=MARQUE, h='right', indent=1)
G.print_area = 'A1:F%d' % r
mise_en_page(G, 'portrait', None, une_page=True, marges=(0.5, 0.5, 0.5, 0.5))

# ================================================================ classeur
wb.properties.title = 'HELORA · Projets en cours · classeur de lecture'
wb.properties.creator = 'MIHA (modèle T18, équipe C)'
wb.properties.language = 'fr-BE'
wb.properties.subject = 'Module Projets : export unique, imprimable A4'
wb.calculation.fullCalcOnLoad = True
wb.active = 0
wb.save(SORTIE)

# ---------------------------------------------------------------- textes de remplacement (accessibilité) des images et du graphique
def poser_alt(chemin):
    """openpyxl écrit descr="Picture" : on y met le vrai texte, feuille par feuille (graphiques d'abord, puis images, comme openpyxl)"""
    import posixpath
    with zipfile.ZipFile(chemin) as zi:
        contenu = {n: zi.read(n) for n in zi.namelist()}
        infos = zi.infolist()
    wbx = contenu['xl/workbook.xml'].decode('utf-8')
    rels = contenu['xl/_rels/workbook.xml.rels'].decode('utf-8')
    cible = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"', rels)) or {}
    cible.update({a: b for b, a in re.findall(r'Target="([^"]+)"[^>]*Id="(rId\d+)"', rels)})
    for nom, rid in re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="(rId\d+)"', wbx):
        f = posixpath.normpath(posixpath.join('xl', cible[rid].lstrip('/').replace('xl/', '')))
        rel = posixpath.join(posixpath.dirname(f), '_rels', posixpath.basename(f) + '.rels')
        if rel not in contenu:
            continue
        m = re.search(r'Target="([^"]*drawing\d+\.xml)"', contenu[rel].decode('utf-8'))
        if not m:
            continue
        t_ = m.group(1)
        dr = t_.lstrip('/') if t_.startswith('/') else posixpath.normpath(posixpath.join(posixpath.dirname(f), t_))
        x = contenu[dr].decode('utf-8')
        nom = nom.replace('&amp;', '&')
        alts, charts = iter(ALT.get(nom, [])), iter(ALT_CHART.get(nom, []))
        x = re.sub(r'descr="Picture"', lambda _: 'descr="%s"' % next(alts, 'Image').replace('"', "'"), x)
        x = re.sub(r'(<(?:xdr:)?graphicFrame[^>]*>\s*<(?:xdr:)?nvGraphicFramePr>\s*<(?:xdr:)?cNvPr [^>]*?)(/?>)',
                   lambda g: g.group(1) + ' descr="%s"' % next(charts, 'Graphique').replace('"', "'") + g.group(2), x)
        contenu[dr] = x.encode('utf-8')
    tmp = chemin + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
        for it in infos:
            zo.writestr(it, contenu[it.filename])
    os.replace(tmp, chemin)


poser_alt(SORTIE)
print('écrit :', SORTIE)
if not VIDE:
    print('plan du registre :', PLAN_REG)
    print('plan des échéances :', PLAN_ECH)
    print('plan des points d\'attention :', PLAN_AT)
