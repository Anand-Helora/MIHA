"""MIHA, T13, table C : animation de chargement commune à tous les écrans qui lisent ou écrivent dans SharePoint.
gCharge (texte) : message affiché ; vide = rien. Chaque formule qui lit ou écrit est encadrée par Set(gCharge, "…") … Set(gCharge, "").
L'animation n'apparaît qu'après 0,25 s : une action rapide ne fait rien clignoter. Un minuteur la retire au bout de 60 s par sécurité."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
import miha
from miha import C, img, W, H

FORMULES = [
    '//=========== T13 C : animation de chargement ===========',
    'ChargeSvg(msg: Text, fond: Text, surface: Text, trait: Text, acc: Text, chaud: Text, encre: Text, encre2: Text): Text = '
    '"data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 1366 768\'>" & '
    '"<g opacity=\'0\'><animate attributeName=\'opacity\' from=\'0\' to=\'1\' begin=\'0.25s\' dur=\'0.25s\' fill=\'freeze\'/>" & '
    '"<rect width=\'1366\' height=\'768\' fill=\'" & fond & "\' fill-opacity=\'0.55\'/>" & '
    '"<g transform=\'translate(523 300)\'>" & '
    '"<rect x=\'0.5\' y=\'0.5\' width=\'319\' height=\'167\' rx=\'10\' fill=\'" & surface & "\' stroke=\'" & trait & "\'/>" & '
    '"<circle cx=\'160\' cy=\'56\' r=\'24\' fill=\'none\' stroke=\'" & trait & "\' stroke-width=\'4\'/>" & '
    '"<circle cx=\'160\' cy=\'56\' r=\'24\' fill=\'none\' stroke=\'" & acc & "\' stroke-width=\'4\' stroke-linecap=\'round\' stroke-dasharray=\'42 109\'>" & '
    '"<animateTransform attributeName=\'transform\' type=\'rotate\' from=\'0 160 56\' to=\'360 160 56\' dur=\'0.9s\' repeatCount=\'indefinite\'/></circle>" & '
    '"<path d=\'M160 47v18M151 56h18\' stroke=\'" & chaud & "\' stroke-width=\'2.6\' stroke-linecap=\'round\'>" & '
    '"<animate attributeName=\'opacity\' values=\'1;0.35;1\' dur=\'1.4s\' repeatCount=\'indefinite\'/></path>" & '
    '"<text x=\'160\' y=\'112\' text-anchor=\'middle\' font-family=\'Segoe UI, Arial, sans-serif\' font-size=\'15\' font-weight=\'600\' fill=\'" & encre & "\'>" & '
    'Substitute(Substitute(msg, "&", "&amp;"), "<", "&lt;") & "</text>" & '
    '"<text x=\'160\' y=\'134\' text-anchor=\'middle\' font-family=\'Segoe UI, Arial, sans-serif\' font-size=\'12\' fill=\'" & encre2 & "\'>Merci de patienter</text>" & '
    '"<rect x=\'40\' y=\'150\' width=\'240\' height=\'3\' rx=\'1.5\' fill=\'" & trait & "\'/>" & '
    '"<rect x=\'40\' y=\'150\' width=\'64\' height=\'3\' rx=\'1.5\' fill=\'" & acc & "\'>" & '
    '"<animate attributeName=\'x\' values=\'40;216;40\' dur=\'1.6s\' repeatCount=\'indefinite\'/></rect>" & '
    '"</g></g></svg>");',
]

MSG_ECRAN = {
    'Scr_Pole': 'Préparation des pôles', 'Scr_Site': 'Lecture des sites', 'Scr_Coupe': 'Lecture de la coupe du site',
    'Scr_Etage': "Lecture des locaux de l'étage", 'Scr_Local': 'Lecture de la fiche du local',
    'Scr_Influences': 'Lecture des influences externes', 'Scr_Relire': 'Préparation de la relecture',
    'Scr_Elements': 'Lecture des éléments du local', 'Scr_Utilisation': 'Préparation du changement',
}
MSG_CTRL = [  # (fin du nom, propriété, message ; None = message de l'écran)
    ('_txtAller', 'OnChange', "Recherche dans l'index"), ('_btnVoir', 'OnSelect', None), ('_btnCharger', 'OnSelect', None),
    ('_btnExtra', 'OnSelect', None), ('_btnCarte', 'OnSelect', 'Lecture de la coupe du site'),
    ('_lblVoisin', 'OnSelect', 'Lecture des éléments du local'), ('_btnEcrire', 'OnSelect', 'Écriture dans SharePoint'),
    ('_btnGo', 'OnSelect', 'Écriture des changements'), ('_lblRejouer', 'OnSelect', 'Écriture du journal'),
]
SANS = {'Scr_Garde', 'Scr_Bordereau', 'Scr_FicheInfl'}
LIT = ("ClearCollect(", "Collect(", "Patch(", "Select(", "Filter('", "LookUp('", "Remove(")


def _fx(s):
    return '"' + s.replace('"', '""') + '"'


def _encadre(f, msg):
    if not f or not f.startswith('=') or not any(k in f for k in LIT) or 'Set(gCharge, ' in f:
        return f
    return f'=Set(gCharge, {_fx(msg + "…")}); ' + f[1:] + '; Set(gCharge, "")'


def _parcours(enfants, msg_ecran, n):
    for it in enfants or []:
        for nom, c in it.items():
            p = c.get('Properties') or {}
            for fin, prop, msg in MSG_CTRL:
                if nom.endswith(fin) and prop in p:
                    nv = _encadre(p[prop], msg or msg_ecran)
                    if nv != p[prop]:
                        p[prop] = nv
                        n[0] += 1
            _parcours(c.get('Children'), msg_ecran, n)


def voile(P):
    return [
        {f'{P}_imgCharge': img('=ChargeSvg(gCharge, gPal.HxFond, gPal.HxSurface, gPal.HxLigne, gPal.HxAccentTexte, gPal.HxChaud, gPal.HxEncre, gPal.HxEncre2)',
                               0, 0, W, H, Visible='=!IsBlank(gCharge)', OnSelect='=false', ImagePosition='=ImagePosition.Fill',
                               AccessibleLabel='=gCharge & ", merci de patienter"', Live='=Live.Polite')},
        {f'{P}_tmrCharge': C('Timer@2.1.0', {'Duration': '=60000', 'Start': '=!IsBlank(gCharge)', 'AutoStart': '=false', 'Repeat': '=false',
                                             'OnTimerEnd': '=Set(gCharge, "")', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]


COMPTE = {}


def installe():
    """Intercepte l'émission des écrans (miha._emit_screen) pour encadrer les lectures et ajouter le voile."""
    orig = miha._emit_screen

    def emet(nom, ecran):
        if nom not in SANS:
            msg = MSG_ECRAN.get(nom, 'Chargement')
            n = [0]
            pr = ecran.setdefault('Properties', {})
            if 'OnVisible' in pr:
                nv = _encadre(pr['OnVisible'], msg)
                n[0] += nv != pr['OnVisible']
                pr['OnVisible'] = nv
            _parcours(ecran.get('Children'), msg, n)
            P = nom[4:7].lower()
            ecran['Children'] = (ecran.get('Children') or []) + voile(P)
            COMPTE[nom] = n[0]
        return orig(nom, ecran)
    miha._emit_screen = emet
