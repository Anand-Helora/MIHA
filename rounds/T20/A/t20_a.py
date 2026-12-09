"""MIHA, T20, table A : module Projets, lot 1 (page de garde à 6 nœuds, menus avec Projets, Scr_Projets, Scr_ProjParam).

S'applique après T16 dans l'ordre de tools/miha_t16.py :
  miha_t13 -> optim T14 -> types IfError -> t15_c -> t15 -> t16 -> resume_unique -> T20 (ce module) -> bloc |-
avec les générateurs patchés par patch_tools.py (METIERS, EMBLEMES, garde, rail, choix_metier : une seule vérité, à la source).

Expose :
  formules(en) -> en          vérifie MenuMetiers (8 entrées, Projets à l'ordre 6), Emblemes (grue), GardeImg (6 nœuds) produits
                              par les outils patchés ; ajoute l'icône x_reglages à Icones2C et le bloc T20 (tables ParamLibelles,
                              ParamGroupes, ParamListe ; UDF ParamNum, ParamErreur, ParamSto, ParamAff, ParamTexte, ParamEgal,
                              ParamModifie), noms vérifiés libres ;
  ecran(nom, yaml) -> yaml    aucun remplacement : vérifie (assert) que les écrans existants portent le patch des outils (rail à
                              8 entrées, séparateur avant l'ordre 7, garde à 6 boutons) et qu'aucun nom nouveau n'y est déjà pris ;
  nouveaux() -> [(nom, yaml)] Scr_Projets (accueil minimal) et Scr_ProjParam (paramètres), émis par le générateur (voile de T13 C).
Syntaxe en-US. Aucune lecture de « Liste des projets ». Seule écriture : Patch sur « MIHA - Paramètres » (colonne Valeur), dans
Scr_ProjParam, bouton Enregistrer d'une ligne.
"""
import math
import re
import sys
import urllib.parse

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, H, fx_str, FONT  # noqa: E402

# ====================================================================== noms introduits (vérifiés libres)
NOUVEAUX_ECRANS = ('Scr_Projets', 'Scr_ProjParam')
NOUVEAUX_FX = ('ParamLibelles', 'ParamGroupes', 'ParamListe', 'ParamNum', 'ParamErreur', 'ParamSto', 'ParamAff', 'ParamTexte',
               'ParamEgal', 'ParamModifie', 'x_reglages')
NOUVEAUX_VARS = ('colPrm', 'colPrmGr', 'gPrmEtat', 'gPrmErr', 'gPrmQuand', 'gPrmEdit', 'locPrmGroupe')
PREFIXES = ('prj_', 'prm_')
LISTE = "'MIHA - Paramètres'"
NB = '\u00a0'                                   # espace insécable (guillemets français, unités) : jamais de « seul en fin de ligne
LST = f'«{NB}MIHA{NB}-{NB}Paramètres{NB}»'

# ====================================================================== colonnes de « MIHA - Paramètres » (un seul endroit)
# Noms affichés (ceux que Power Apps montre pour une liste SharePoint en français, comme 'Créé par' pour le journal des locaux).
# Si Studio souligne un nom, changer ici seulement : Title -> 'Clé' ; 'Valeur par défaut' -> ValeurParDefaut ; Type -> TypeValeur ;
# 'Unité' -> Unite (noms internes, rounds/T18/C/SCHEMA_SHAREPOINT.md §3). Aucune autre formule ne cite une colonne de la liste,
# sauf l'écriture (Valeur, même nom affiché et interne) et ID.
COL = {'cle': 'Title', 'val': 'Valeur', 'def': "'Valeur par défaut'", 'typ': 'Type', 'unite': "'Unité'", 'module': 'Module',
       'groupe': 'Groupe', 'modif': 'Modifiable', 'desc': 'Description', 'quand': "'Modifié'", 'par': "'Modifié par'"}
COL_VARIANTE = dict(COL, cle="'Clé'", **{'def': 'ValeurParDefaut', 'typ': 'TypeValeur', 'unite': 'Unite'})


# ====================================================================== mesure (copie exacte de LargeurTexte, App.Formulas)
def largeur(t, taille, gras=False):
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


def lignes(texte, w, taille, gras=False):
    """Nombre de lignes d'une étiquette à retour à la ligne (coupure aux espaces), estimation + 10 % de marge."""
    n = 0
    for par in texte.split('\n'):
        cur, n = '', n + 1
        for mot in par.split(' '):
            e = (cur + ' ' + mot).strip()
            if cur and largeur(e, taille, gras) * 1.1 > w - 5:
                n, cur = n + 1, mot
            else:
                cur = e
    return n


def h_texte(n, taille):
    return math.ceil(5 + n * taille * 4 / 3 * 1.3)


# ====================================================================== App.Formulas
# Charte des icônes (rounds/T13/A/icones.md) : grille 24, trait 1,5, un seul détail chaud. Réglages : trois curseurs, le bouton du milieu chaud.
ICONE = ('x_reglages', 'M4 6.5h8M16 6.5h4M4 12h2M10 12h10M4 17.5h10M18 17.5h2M12 6.5a2 2 0 1 0 4 0a2 2 0 1 0-4 0'
         'M14 17.5a2 2 0 1 0 4 0a2 2 0 1 0-4 0', 'M6 12a2 2 0 1 0 4 0a2 2 0 1 0-4 0')
# Libellés lisibles des clés (la liste n'a pas de colonne libellé) ; o : ordre dans le groupe ; opts : choix d'un réglage « Choix ».
# Sources : rounds/T18/C/SCHEMA_SHAREPOINT.md §3 (colonne « Imprimé dans le classeur comme ») et maquettes T18 A (v2_A5).
LIBELLES = [
    ('Projets.SeuilEstimation', 'Estimation revue au-delà du budget : seuil', ''),
    ('Projets.SeuilEngage', 'Engagé supérieur au budget : seuil', ''),
    ('Projets.FactureSupEngage', "Facturé supérieur à l'engagé : à vérifier", ''),
    ('Projets.Budget0AVerifier', 'Budget à 0 € avec une estimation : à vérifier', ''),
    ('Projets.SuiviAncienJours', 'Suivi ancien : signaler après', ''),
    ('Projets.PlanningHorizonMois', 'Horizon du planning', ''),
    ('Projets.ClotureRecenteMois', 'Clôturés depuis peu : montrer pendant', ''),
    ('Projets.Justificatif', "Justificatif d'une mise à jour", 'Demandé;Désactivé'),
    ('Projets.LignesFictives', 'Lignes fictives du journal', ''),
    ('Projets.AdresseMIHA', 'Adresse de MIHA (liens du classeur)', ''),
]
GROUPES = ["Points d'attention", 'Suivi et planning', 'Journal', 'Calculs', 'Export']   # choix de la colonne Groupe, dans cet ordre
SITE = 'https://helorabe.sharepoint.com/sites/masterplan'
UDF = [
    # nombre saisi ou stocké, virgule ou point ; vide ou illisible -> vide
    'ParamNum(s: Text): Number = IfError(Value(Substitute(Trim(s), ",", "."), "en-US"), Blank());',
    # message d'erreur de saisie, "" si la saisie est acceptable ; vide permis seulement si la valeur par défaut est vide (= désactivé)
    'ParamErreur(typ: Text, s: Text, vide: Boolean): Text = With({t: Trim(s)}, If(IsBlank(t), If(vide, "", "Une valeur est attendue : ce réglage ne peut pas être vide."), '
    'typ = "Pourcentage", If(!IsMatch(t, "[0-9]{1,3}(?:[.,][0-9]{1,2})?"), "Pourcentage attendu : un nombre de 0 à 100, deux décimales au plus.", '
    'ParamNum(t) > 100, "Pourcentage attendu entre 0 et 100.", ""), '
    'typ = "Nombre", If(!IsMatch(t, "[0-9]{1,4}"), "Nombre entier attendu, 0 ou plus.", ""), '
    'Len(t) > 255, "255 caractères au plus.", ""));',
    # saisie -> texte stocké : pourcentage 10 -> "0.10" (point, lu par Value(x, "en-US")), nombre 12 -> "12", sinon le texte
    'ParamSto(typ: Text, s: Text): Text = With({t: Trim(s)}, If(IsBlank(t), "", typ = "Pourcentage", Text(ParamNum(t) / 100, "0.00##", "en-US"), '
    'typ = "Nombre", Text(ParamNum(t), "0", "en-US"), t));',
    # texte stocké -> saisie affichée : "0.10" -> "10", "0.125" -> "12,5" ; une valeur illisible reste telle quelle (signalée)
    'ParamAff(typ: Text, v: Text): Text = With({n: ParamNum(v)}, If(IsBlank(Trim(v)), "", (typ = "Pourcentage" || typ = "Nombre") && !IsBlank(n), '
    'NbFr(If(typ = "Pourcentage", n * 100, n)), Trim(v)));',
    # valeur lisible avec son unité : « 10 % », « 12 mois », « désactivé » (vide)
    'ParamTexte(typ: Text, v: Text, unite: Text): Text = If(IsBlank(Trim(v)), If(typ = "Texte", "non renseigné", "désactivé"), '
    'ParamAff(typ, v) & If(IsBlank(unite), "", Char(160) & unite));',
    # égalité de deux valeurs stockées : nombres comparés comme nombres ("0" = "0.00"), le reste comme texte
    'ParamEgal(typ: Text, a: Text, b: Text): Boolean = If(IsBlank(Trim(a)) || IsBlank(Trim(b)), IsBlank(Trim(a)) && IsBlank(Trim(b)), '
    '(typ = "Pourcentage" || typ = "Nombre") && !IsBlank(ParamNum(a)) && !IsBlank(ParamNum(b)), ParamNum(a) = ParamNum(b), Trim(a) = Trim(b));',
    # la saisie diffère-t-elle de la valeur stockée ? (une saisie invalide compte comme différente)
    'ParamModifie(typ: Text, s: Text, val: Text, vide: Boolean): Boolean = !IsBlank(ParamErreur(typ, s, vide)) || !ParamEgal(typ, ParamSto(typ, s), val);',
]
ICONES2C = re.compile(r'(\nIcones2C = Table\((?:\n  \{k: "[^\n]*\},?)+)\n\);')


def _bloc_t20():
    lib = 'ParamLibelles = Table(\n  ' + ',\n  '.join(
        f'{{k: {fx_str(k)}, t: {fx_str(t)}, o: {i + 1}, opts: {fx_str(o)}}}' for i, (k, t, o) in enumerate(LIBELLES)) + '\n);'
    gr = 'ParamGroupes = Table(' + ', '.join(f'{{k: {fx_str(g)}, o: {i + 1}}}' for i, g in enumerate(GROUPES)) + ');'
    # Id : identifiant (GUID) de la liste « MIHA - Paramètres », à relever par l'arbitre ; vide = lien Historique masqué
    liste = f'ParamListe = {{Site: {fx_str(SITE)}, Id: ""}};'
    return ('\n//=========== T20 : module Projets, lot 1 (paramètres du module, liste « MIHA - Paramètres ») ===========\n'
            + '\n'.join([lib, gr, liste] + UDF) + '\n')


def formules(en):
    # 1. état attendu des outils patchés (patch_tools.py) : sinon on s'arrête net
    mm = re.search(r'\nMenuMetiers = Table\(\n(.*?)\n\);', en, re.S)
    assert mm, 'MenuMetiers introuvable'
    rows = re.findall(r'\{Cle: "([a-z]+)", .*?Site: (true|false), Pret: (true|false), Groupe: (\d), Ordre: (\d+)\}', mm.group(1))
    assert [(k, int(o)) for k, s, p, g, o in rows] == [('locaux', 1), ('incendie', 2), ('entretien', 3), ('maintenance', 4),
                                                      ('environnement', 5), ('projets', 6), ('documents', 7), ('elements', 8)], \
        f'MenuMetiers : outils non patchés ? {rows}'
    assert ('projets', 'false', 'true', '1', '6') in rows, 'Projets : Site false, Pret true, groupe 1, ordre 6'
    em = re.search(r'\nEmblemes = Table\(\n(.*?)\n\);', en, re.S).group(1)
    assert '{k: "projets", d: "M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5", a: "M15 11.5h4V15h-4z"}' in em, 'Emblemes : grue absente'
    garde = urllib.parse.unquote(re.search(r'\nGardeImg = "([^"]*)";', en).group(1))
    assert garde.count("r='34'") == 6 and '>Projets<' in garde, 'GardeImg : 6 nœuds attendus'
    # 2. noms libres
    for n in NOUVEAUX_FX + NOUVEAUX_VARS + NOUVEAUX_ECRANS:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    # 3. icône réglages (dernière ligne d'Icones2C) et bloc T20
    m = ICONES2C.search(en)
    assert m and len(ICONES2C.findall(en)) == 1, 'Icones2C introuvable'
    k, d, a = ICONE
    en = en[:m.end(1)] + f',\n  {{k: {fx_str(k)}, d: {fx_str(d)}, a: {fx_str(a)}}}' + en[m.end(1):]
    return en + _bloc_t20()


# ====================================================================== écrans existants : vérification seulement
AVEC_RAIL = ('Scr_Pole', 'Scr_Site', 'Scr_Coupe', 'Scr_Etage', 'Scr_Local', 'Scr_Influences', 'Scr_Relire', 'Scr_Elements',
             'Scr_Utilisation', 'Scr_Historique')


def ecran(nom, yaml_txt):
    for n in NOUVEAUX_FX + NOUVEAUX_VARS + NOUVEAUX_ECRANS:
        assert not re.search(rf'\b{n}\b', yaml_txt.replace('Navigate(Scr_Projets,', '')), f'{nom} : nom déjà pris {n}'
    for p in PREFIXES:
        assert f'- {p}' not in yaml_txt, f'{nom} : préfixe {p} déjà pris'
    if nom in AVEC_RAIL:
        assert yaml_txt.count('ThisItem.Ordre = 7') == 2 and 'ThisItem.Ordre = 6' not in yaml_txt, f'{nom} : rail non patché (séparateur)'
        hauts = re.findall(r'- [a-z]{3}_galRail(?:Ouvert)?:\n(?:\s+[^\n]*\n)*?\s+Height: =(\d+)\n', yaml_txt)
        assert hauts == ['384', '384'], f'{nom} : galeries du rail {hauts}'
        assert yaml_txt.count('ThisItem.Cle = "projets"') == 2, f'{nom} : choix du métier sans Projets'
    if nom == 'Scr_Garde':
        assert yaml_txt.count('- gar_btnM_') == 6 and 'Navigate(Scr_Projets, ScreenTransition.Fade)' in yaml_txt, 'garde non patchée'
    return yaml_txt


# ====================================================================== pièces communes des deux écrans
# v2 (tour 2, position de la table B reprise) : entrer dans le module ne touche pas gNav, pas même Metier. Les écrans existants ne
# voient donc jamais « projets » dans gNav.Metier (coupe, pôle, recherche « Aller à », dialogue) ; les deux écrans du module posent
# eux-mêmes l'emblème Projets dans l'en-tête et marquent Projets dans leur rail.
EMBLEME_AV = '=IcoMetier(gNav.Metier, LookUp(MenuMetiers, Cle = gNav.Metier).Ico, "#FFFFFF", gPal.HxChaudSurMarque)'
EMBLEME_AP = '=IcoMetier("projets", "pilotage", "#FFFFFF", gPal.HxChaudSurMarque)'
ACTIF = 'ThisItem.Cle = gNav.Metier'
MSG_PREP = 'ThisItem.Titre & " s\'ouvrira directement, sans choix de pôle ni de site. En préparation."'
# un métier patrimonial depuis le module : seul Metier change ; coupe du site gardé, sinon choix du pôle
RETOUR_METIER = ('Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); '
                 'If(IsBlank(gNav.Site), Navigate(Scr_Pole, ScreenTransition.None), Navigate(Scr_Coupe, ScreenTransition.None))')


def choix_module(accueil):
    """Clic sur une entrée du rail depuis le module. Projets : rien sur l'accueil, retour à l'accueil depuis un autre écran du module."""
    projets = 'Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None)' if accueil else 'false'
    return f'=Set(gRail, false); If(ThisItem.Cle = "projets", {projets}, !ThisItem.Site, Set(gMsg, {MSG_PREP}), {RETOUR_METIER})'


def _trouve(enfants, nom):
    for it in enfants:
        for n, c in it.items():
            if n == nom:
                return c
            r = _trouve(c.get('Children') or [], nom)
            if r:
                return r
    return None


def _tous(enfants):
    for it in enfants:
        for n, c in it.items():
            yield n, c
            yield from _tous(c.get('Children') or [])


def entete_module(P, fil):
    """En-tête commun (T12) ; l'emblème est celui de Projets (gNav.Metier garde le métier patrimonial). « Aller à » est inchangé :
    c'est la recherche des locaux, qui garde le métier courant comme partout ailleurs."""
    ch = T.entete(P, fil)
    p = _trouve(ch, f'{P}_imgMetier')['Properties']
    assert p['Image'] == EMBLEME_AV, p['Image']
    p['Image'] = EMBLEME_AP
    return ch


def rail_module(P, accueil=False):
    """Rail commun (T12, patché) : l'entrée Projets est marquée active (fond, barre, icône, gras, libellé « module actuel ») ;
    un clic suit choix_module (accueil : Projets ramène à Scr_Projets)."""
    ch = T.rail(P, 'true', False)
    n = 0
    for nom, c in _tous(ch):
        p = c['Properties']
        for k, v in list(p.items()):
            if nom in (f'{P}_btnRailM', f'{P}_btnRailO') and k == 'OnSelect':
                assert v == T.choix_metier(False), (nom, v[:80])
                p[k] = choix_module(accueil)
            elif isinstance(v, str) and ACTIF in v:
                n += v.count(ACTIF)
                p[k] = v.replace(ACTIF, 'ThisItem.Cle = "projets"').replace('", métier actuel"', '", module actuel"')
    assert n == 10, f'rail : {n} marques de l\'entrée active'
    return ch


def lien(P, nom, x, y, w, h, texte, onselect, label, taille=10, align='Align.Left', **vis):
    """Lien texte avec une vraie surface de clic (rectangle, focus visible gPal.Focus 2 px, cible >= 24 px) : modèle bouton() de MIHA."""
    # le texte d'abord, la surface de clic au premier plan (dernier enfant) avec un survol translucide : le placement ne dépend pas
    # de _premier_plan (qui ne sait pas lire une ordonnée calculée)
    return [{f'{P}_lbl{nom}': lbl(texte, x, y, w, h, taille, '=gPal.AccentTexte', Underline='=true', Align=f'={align}', Wrap='=false',
                                  PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0', **vis)},
            {f'{P}_btn{nom}': bouton(x, y, w, h, onselect, label, HoverFill=miha.SURVOL, PressedFill=miha.APPUI, **vis)}]


# ====================================================================== Scr_Projets : accueil minimal et honnête
P1 = 'prj'
VUES = ['Pilotage', 'Atlas', 'Planning', 'File de travail']
VUE_W = [largeur(v, 11) + 28 for v in VUES]
BAR_X1 = 1298                                   # bord droit de la barre ; Paramètres à 1314 (comme T18 A, v2_A1)
BAR_X0 = BAR_X1 - sum(VUE_W)
PAL_X, PAL_Y, PAL_W, PAL_H = 72, 188, 460, 96   # palette « Paramètres du module » (dessin des palettes de Scr_Local)
PAL_TXT = "Points d'attention, suivi et planning, journal, export." + '\n' + f'Liste {LST}, lecture pour tous.'
LOT2_TXT = ('Pilotage par hôpital, Atlas, Planning et File de travail. Tant que ces vues ne sont pas construites et vérifiées, '
            'le module n\'affiche aucun montant.')


def scr_projets():
    P = P1
    ouvrir = '=Navigate(Scr_ProjParam, ScreenTransition.None)'
    ch = [
        {f'{P}_lblTitre': lbl('="Projets"', 72, 62, 600, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl('="Module en construction · lot 1 : accès au module, menus et paramètres"', 72, 98, 700, 22, 11, '=gPal.Encre2',
                             Wrap='=false')},
        # barre des vues, présente mais inactive (lot 2) : bordure en pointillé et pastille chaude, comme « Tableau de bord, en
        # préparation » (Scr_Pole). Rien n'y est cliquable ni focalisable.
        {f'{P}_rectLot': rect(BAR_X0 - 110, 82, 8, 8, '=gPal.Chaud')},
        {f'{P}_lblLot': lbl('="Vues au lot 2"', BAR_X0 - 96, 68, 90, 36, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_rectVues': rect(BAR_X0, 68, BAR_X1 - BAR_X0, 36, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                               BorderStyle='=BorderStyle.Dashed')},
    ]
    x = BAR_X0
    for i, (v, w) in enumerate(zip(VUES, VUE_W)):
        if i:
            ch.append({f'{P}_rectVueSep{i}': rect(x, 76, 1, 20, '=gPal.Trait')})
        ch.append({f'{P}_lblVue{i}': lbl(f'="{v}"', x, 68, w, 36, 11, '=gPal.Encre2', Align='=Align.Center', Wrap='=false', PaddingRight='=0')})
        x += w
    ch += [
        {f'{P}_btnParam': bouton(1314, 68, 36, 36, ouvrir, '="Paramètres du module Projets"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                 Tooltip='="Paramètres du module"')},
        {f'{P}_imgParam': img('=Ico2C("x_reglages", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)', 1322, 76, 20, 20)},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # corps : ce qui est prêt (une palette), ce qui vient (une phrase), aucun chiffre
        {f'{P}_lblPretT': lbl('="Disponible dans ce lot"', 72, 156, 400, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_fondTParam': rect(PAL_X, PAL_Y, PAL_W, PAL_H, '=gPal.Transparent', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        # surface de clic avant son contenu : _premier_plan (miha.emit_screen) la remonte au-dessus, survol translucide (modèle des palettes)
        {f'{P}_btnTParam': bouton(PAL_X, PAL_Y, PAL_W, PAL_H, ouvrir,
                                  '="Paramètres du module : ' + PAL_TXT.replace('\n', ' ') + ' Ouvrir"')},
        {f'{P}_imgTParam': img('=Ico2C("x_reglages", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)', PAL_X + 16, PAL_Y + 12, 28, 28)},
        {f'{P}_lblTParam': lbl('="Paramètres du module"', PAL_X + 58, PAL_Y + 8, PAL_W - 100, 26, 13, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblNParam': lbl('=' + fx_str(PAL_TXT).replace('\n', '" & Char(10) & "'), PAL_X + 58, PAL_Y + 30, PAL_W - 82, 64, 11, '=gPal.Encre2',
                               VerticalAlign='=VerticalAlign.Top', PaddingBottom='=0')},
        {f'{P}_imgCParam': img('=IcoSvg("suivant", gPal.HxEncre2, false)', PAL_X + PAL_W - 26, PAL_Y + 40, 16, 16)},
        {f'{P}_lblLot2T': lbl('="Au lot 2"', 72, 316, 400, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_lblLot2': lbl('=' + fx_str(LOT2_TXT), 72, 344, 640, 48, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingBottom='=0')},
    ] + statut(P, 32, 128) + entete_module(P, [('"Projets"', None)]) + rail_module(P)
    vis = T.ecran_vis('Set(gRail, false)')
    return miha.emit_screen('Scr_Projets', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ====================================================================== Scr_ProjParam
P2 = 'prm'


def charge_fx(c):
    return (
        'Set(gPrmEtat, ""); '
        f"Set(gPrmEdit, IfError(DataSourceInfo({LISTE}, DataSourceInfo.EditPermission), false)); "
        'IfError('
        f'ClearCollect(colPrm, Sort(ForAll(Filter({LISTE}, {c["module"]}.Value = "Projets") As r, '
        f'With({{lb: LookUp(ParamLibelles, k = r.{c["cle"]}), ty: Coalesce(r.{c["typ"]}.Value, "Texte"), '
        f'dv: Trim(Coalesce(r.{c["def"]}, "")), va: Trim(Coalesce(r.{c["val"]}, "")), u: Trim(Coalesce(r.{c["unite"]}, ""))}}, '
        f'{{ID: r.ID, Cle: r.{c["cle"]}, Lib: Coalesce(lb.t, Substitute(r.{c["cle"]}, "Projets.", "")), Ordre: Coalesce(lb.o, 100 + r.ID), Typ: ty, '
        'Ed: If(ty = "Oui/Non", "ouinon", ty = "Choix" && !IsBlank(lb.opts), "choix", "texte"), Opts: Coalesce(lb.opts, ""), '
        'Val: va, Def: dv, Vide: IsBlank(dv), Unite: If(u = "–" || u = "-", "", u), '
        f'Groupe: Coalesce(r.{c["groupe"]}.Value, "Autres"), Modif: Coalesce(r.{c["modif"]}, false), Desc: Coalesce(r.{c["desc"]}, ""), '
        f'Quand: r.{c["quand"]}, Par: r.{c["par"]}.DisplayName, Aff: ParamAff(ty, va), Saisie: ParamAff(ty, va), Msg: "", Err: false}})), Ordre)); '
        'ClearCollect(colPrmGr, Sort(ForAll(Distinct(colPrm, Groupe) As g, {Groupe: g.Value, N: CountIf(colPrm, Groupe = g.Value), '
        'Fixes: CountIf(colPrm, Groupe = g.Value && !Modif), O: Coalesce(LookUp(ParamGroupes, k = g.Value, o), 99)}), O)); '
        'UpdateContext({locPrmGroupe: If(IsBlank(LookUp(colPrmGr, Groupe = locPrmGroupe)), First(colPrmGr).Groupe, locPrmGroupe)}); '
        'Set(gPrmQuand, Now()); Set(gPrmEtat, "lu"), '
        'Clear(colPrm); Clear(colPrmGr); Set(gPrmErr, FirstError.Message); Set(gPrmEtat, "erreur"))')


OK = '(gPrmEtat = "lu" && !IsEmpty(colPrm))'
# ligne : E éditable par cet utilisateur, S saisie en cours, M modifiée, V valide (formules répétées : une galerie n'a pas de variable de ligne)
E = '(gPrmEdit && ThisItem.Modif)'
S = 'If(ThisItem.Ed = "texte", prm_txtValeur.Text, ThisItem.Saisie)'
M = f'ParamModifie(ThisItem.Typ, {S}, ThisItem.Val, ThisItem.Vide)'
ERR = f'ParamErreur(ThisItem.Typ, {S}, ThisItem.Vide)'
V = f'IsBlank({ERR})'
TXT = 'ParamTexte(ThisItem.Typ, {v}, ThisItem.Unite)'
BORD = 'If(gPal.Sombre, gPal.Bouton, gPal.Encre2)'   # bord des champs d'édition (WCAG 1.4.11)


def enregistrer_fx(c):
    return (
        f'With({{r: ThisItem, s: {S}}}, With({{v: ParamSto(r.Typ, s)}}, IfError('
        f'With({{p: Patch({LISTE}, LookUp({LISTE}, ID = r.ID), {{{c["val"]}: v}})}}, '
        f'UpdateIf(colPrm, ID = r.ID, {{Val: Trim(Coalesce(p.{c["val"]}, "")), Aff: ParamAff(r.Typ, p.{c["val"]}), Saisie: ParamAff(r.Typ, p.{c["val"]}), '
        f'Quand: p.{c["quand"]}, Par: p.{c["par"]}.DisplayName, '
        f'Msg: "Enregistré à " & Text(p.{c["quand"]}, "hh:mm") & " : " & ParamTexte(r.Typ, p.{c["val"]}, r.Unite) & ".", Err: false}})); '
        'Reset(prm_txtValeur); Set(gMsg, ""), '
        'UpdateIf(colPrm, ID = r.ID, {Saisie: r.Aff, Msg: "Échec de l\'enregistrement : valeur précédente rétablie (" & ParamTexte(r.Typ, r.Val, r.Unite) & '
        '"). Détail : " & FirstError.Message, Err: true}); Reset(prm_txtValeur); Reset(prm_ddChoix); '
        # message d'état commun (deux lignes de 420 px) : la cause donnée par SharePoint ; le détail entier reste dans l'info-bulle de la ligne
        'Set(gMsg, CoupeTexte(r.Lib & " : échec de l\'enregistrement. " & FirstError.Message, 10, 640)))))')


ANNULER = 'UpdateIf(colPrm, ID = ThisItem.ID, {Saisie: ThisItem.Aff, Msg: "", Err: false}); Reset(prm_txtValeur); Reset(prm_ddChoix)'
RETABLIR = ('UpdateIf(colPrm, ID = ThisItem.ID, {Saisie: ParamAff(ThisItem.Typ, ThisItem.Def), '
            'Msg: "Valeur par défaut remise dans le champ : Enregistrer pour l\'appliquer.", Err: false}); Reset(prm_txtValeur); Reset(prm_ddChoix)')
HIST = ('Launch(ParamListe.Site & "/_layouts/15/Versions.aspx?list=%7B" & ParamListe.Id & "%7D&ID=" & ThisItem.ID)')
# géométrie (écran 1 366 x 768)
NAV_X, NAV_W, NAV_H = 72, 236, 44
CX, CW = 324, 660                       # panneau central
GX, GY, GW, GH, TL = CX + 1, 204, CW - 2, 544, 128   # galerie des réglages, ligne de 128
RX, RW = 1000, 350                      # panneau « Qui, où, quand »
# colonne gauche d'une ligne : 20..440 ; colonne droite : 452..646 (12 px pour la barre de défilement)
L_X, L_W, R_X, R_W = 20, 420, 452, 194
DESC_W2 = int(2 * (L_W - 5) * 0.85 / 1.1)          # description : deux lignes de taille 10 au plus (sinon « … », texte entier en info-bulle)
DESC = f'CoupeTexte(ThisItem.Desc, 10, {DESC_W2})'
META = 'CoupeTexte("Modifié le " & Text(ThisItem.Quand, "dd/mm/yyyy à hh:mm") & If(IsBlank(ThisItem.Par), "", " par " & ThisItem.Par), 10, 300)'
SOUS = ('If(' + OK + ', With({n: CountRows(colPrm), d: CountIf(colPrm, !ParamEgal(Typ, Val, Def))}, n & If(n > 1, " réglages", " réglage") & " · " & '
        'If(d = 0, "tous à leur valeur par défaut", d = 1, "1 diffère de sa valeur par défaut", d & " diffèrent de leur valeur par défaut") & '
        'If(gPrmEdit, "", " · lecture seule")), "Liste ' + LST + ' du site masterplan")')
GR_SOUS = ('With({g: LookUp(colPrmGr, Groupe = locPrmGroupe)}, g.N & If(g.N > 1, " réglages", " réglage") & '
           'If(g.Fixes > 0, " · " & g.Fixes & If(g.Fixes > 1, " règles fixes", " règle fixe"), ""))')
EN_COURS = ('With({n: CountIf(colPrm, Modif && ParamModifie(Typ, Saisie, Val, Vide))}, If(n = 0 || !gPrmEdit, "", '
            'n & If(n > 1, " modifications non enregistrées", " modification non enregistrée")))')
ETAT_T = 'If(gPrmEtat = "", "Lecture des paramètres…", gPrmEtat = "erreur", "Lecture impossible", "Aucun réglage pour le module Projets")'
ETAT_X = ('If(gPrmEtat = "", "", gPrmEtat = "erreur", "La liste ' + LST + ' n\'a pas pu être lue. Vérifiez la connexion, puis '
          'réessayez. Détail : " & gPrmErr, '
          f'"La liste {LST} ne contient aucune ligne dont la colonne Module vaut «{NB}Projets{NB}».")')
# panneau de droite : (clé, légende, texte Power Fx, textes possibles pour la mesure, visible)
QUI = [
    ('Acces', 'Votre accès',
     'If(gPrmEdit, "Modification permise : vous avez le droit de modifier la liste ' + LST + '.", '
     '"Lecture seule : seuls les administrateurs du module peuvent modifier ces réglages.")',
     [f'Modification permise : vous avez le droit de modifier la liste {LST}.',
      'Lecture seule : seuls les administrateurs du module peuvent modifier ces réglages.'], None),
    ('Admin', 'Administrateurs prévus', '"La Top direction, le directeur financier, le chef du bureau d\'études et Anand Reckem."',
     ["La Top direction, le directeur financier, le chef du bureau d'études et Anand Reckem."], None),
    ('Auj', "Aujourd'hui", '"Les groupes SharePoint du module ne sont pas encore créés : toute personne qui peut modifier le site masterplan '
     'peut modifier ces réglages."',
     ['Les groupes SharePoint du module ne sont pas encore créés : toute personne qui peut modifier le site masterplan peut modifier '
      'ces réglages.'], 'gPrmEdit'),
    ('Ou', 'Stockage', '"Liste SharePoint ' + LST + ' du site masterplan, une ligne par réglage."',
     [f'Liste SharePoint {LST} du site masterplan, une ligne par réglage.'], None),
    ('Hist', 'Historique', 'If(IsBlank(ParamListe.Id), "SharePoint garde chaque version (qui, quand, valeur) : ouvrez la liste, puis '
     'l\'historique des versions de la ligne.", "SharePoint garde chaque version (qui, quand, valeur) : lien «' + NB + 'Historique' + NB + '» sous chaque réglage.")',
     ["SharePoint garde chaque version (qui, quand, valeur) : ouvrez la liste, puis l'historique des versions de la ligne.",
      f'SharePoint garde chaque version (qui, quand, valeur) : lien «{NB}Historique{NB}» sous chaque réglage.'], None),
    ('Effet', 'Effet aujourd\'hui', '"Aucun écran ne lit encore ces valeurs : pilotage, planning, vue projet et classeur exporté les liront '
     'au lot 2."',
     ['Aucun écran ne lit encore ces valeurs : pilotage, planning, vue projet et classeur exporté les liront au lot 2.'], None),
]
LU = ('If(gPrmEtat = "lu", "Lue le " & Text(gPrmQuand, "dd/mm/yyyy à hh:mm"), gPrmEtat = "erreur", "Dernière lecture impossible", '
      '"Lecture en cours…")')


def _qui():
    """Sections du panneau de droite, hauteurs mesurées (pire cas des textes) ; la section « Aujourd'hui » (administrateur
    seulement) décale les suivantes quand elle est masquée."""
    out, y, saut = [], 196, 0
    tx_w = RW - 40
    for k, leg, fx, textes, vis in QUI:
        n = max(lignes(t, tx_w, 10) for t in textes)
        h = h_texte(n, 10)
        yfx = f'{y} - If(gPrmEdit, 0, {saut})' if saut else str(y)
        kw = {'Visible': f'={vis}'} if vis else {}
        out += [{f'{P2}_lblQ{k}L': lbl(f'="{leg}"', RX + 20, yfx, tx_w, 18, 10, '=gPal.Encre2', '=FontWeight.Semibold', Wrap='=false',
                                       PaddingTop='=0', PaddingBottom='=0', **kw)},
                {f'{P2}_lblQ{k}': lbl('=' + fx, RX + 20, f'{yfx} + 18', tx_w, h, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top',
                                      PaddingTop='=2', PaddingBottom='=0', **kw)}]
        step = 18 + h + 10
        if vis:
            saut += step
        y += step
    yfx = f'{y} - If(gPrmEdit, 0, {saut})'
    out += [{f'{P2}_rectQSep': rect(RX + 20, yfx, tx_w, 1, '=gPal.Trait')},
            {f'{P2}_lblQLu': lbl('=' + LU, RX + 20, f'{yfx} + 8', 200, 26, 10, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite')}]
    out += lien(P2, 'Relire', RX + RW - 20 - 60, f'{yfx} + 8', 60, 26, '="Relire"', f'=Select({P2}_btnCharger)',
                '="Relire la liste « MIHA - Paramètres »"', align='Align.Right')
    assert y + 8 + 26 - 0 <= 144 + 608 - 8, f'panneau « Qui, où, quand » trop haut : {y}'
    return out, y


def scr_projparam(c=None):
    """c : noms de colonnes (COL par défaut, COL_VARIANTE pour l'essai de la variante 'Clé' / noms internes)."""
    P = P2
    c = c or COL
    charge, enregistrer = charge_fx(c), enregistrer_fx(c)
    lab = '"Projets"'
    xt = f'{P}_btnRetour.X + {P}_btnRetour.Width + 20'
    sel = 'ThisItem.Groupe = locPrmGroupe'
    gr_tpl = [
        {f'{P}_btnGr': bouton(0, 0, NAV_W, NAV_H, '=UpdateContext({locPrmGroupe: ThisItem.Groupe})',
                              f'=ThisItem.Groupe & ", " & ThisItem.N & If(ThisItem.N > 1, " réglages", " réglage") & If({sel}, ", affiché", "")',
                              Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectGrBarre': rect(0, 0, 3, NAV_H, f'=If({sel}, gPal.Chaud, gPal.Transparent)')},
        {f'{P}_lblGr': lbl('=ThisItem.Groupe', 16, 0, 176, NAV_H, 11, '=gPal.Encre', f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)',
                           Wrap='=false')},
        {f'{P}_lblGrN': lbl('=ThisItem.N', 196, 0, 28, NAV_H, 10, '=gPal.Encre2', Align='=Align.Right', PaddingRight='=0')},
    ]
    vis_t = f'={E} && ThisItem.Ed = "texte"'
    ligne = [
        {f'{P}_rectLigneSep': rect(L_X, TL - 1, GW - 40, 1, '=gPal.Trait')},
        # colonne gauche : libellé (titre de niveau 3), description, modifié le / par, message de la ligne
        {f'{P}_lblLib': lbl('=ThisItem.Lib', L_X, 12, L_W, 24, 12, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading3', Wrap='=false',
                            Tooltip='=ThisItem.Lib & " (" & ThisItem.Cle & ")"')},
        {f'{P}_lblDesc': lbl('=' + DESC, L_X, 38, L_W, 38, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=2', PaddingBottom='=0',
                             Tooltip='=ThisItem.Desc')},
        {f'{P}_lblMeta': lbl('=' + META, L_X, 78, 336, 22, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                             Tooltip='="Modifié le " & Text(ThisItem.Quand, "dd/mm/yyyy à hh:mm") & " par " & ThisItem.Par')},
    ] + lien(P, 'Hist', 360, 77, 76, 24, '="Historique"', '=' + HIST,
             '="Historique des modifications de " & ThisItem.Lib & ", page SharePoint"', Visible='=!IsBlank(ParamListe.Id)') + [
        {f'{P}_lblLigneMsg': lbl(f'=CoupeTexte(If({E} && {M} && !{V}, {ERR}, ThisItem.Msg), 10, 548)', L_X, 104, GW - 40, 20, 10,
                            f'=If(({E} && {M} && !{V}) || ThisItem.Err, gPal.Danger, gPal.Encre2)', Wrap='=false', PaddingTop='=0',
                            PaddingBottom='=0', Live='=Live.Polite', Tooltip=f'=If({E} && {M} && !{V}, {ERR}, ThisItem.Msg)')},
        # colonne droite : éditeur selon le type (absent en lecture seule et pour une règle fixe), défaut ou cadenas, actions
        {f'{P}_txtValeur': C('Classic/TextInput@2.3.2', {
            'X': f'={R_X}', 'Y': '=12', 'Width': f'=If(IsBlank(ThisItem.Unite), {R_W}, 110)', 'Height': '=36', 'Default': '=ThisItem.Saisie',
            'HintText': '=If(ThisItem.Vide, If(ThisItem.Typ = "Texte", "non renseigné", "désactivé"), "")', 'Font': FONT,
            'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte',
            # bord du champ : 3:1 au moins sur Surface dans les deux thèmes (Bouton fait 2,65:1 en clair, champ blanc sur blanc)
            'BorderColor': f'=If({M} && !{V}, gPal.Danger, {BORD})', 'BorderThickness': f'=If({M} && !{V}, 2, 1)',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=8',
            'OnChange': '=UpdateIf(colPrm, ID = ThisItem.ID, {Saisie: Self.Text, Msg: "", Err: false})', 'Visible': vis_t,
            'AccessibleLabel': f'=ThisItem.Lib & If(IsBlank(ThisItem.Unite), "", ", en " & ThisItem.Unite) & '
                               f'If(ThisItem.Vide, ", vide pour désactiver", "") & If({M} && !{V}, ". Erreur : " & {ERR}, "")'})},
        {f'{P}_lblUnite': lbl('=ThisItem.Unite', R_X + 118, 12, R_W - 118, 36, 11, '=gPal.Encre2', Wrap='=false',
                              Visible=f'{vis_t} && !IsBlank(ThisItem.Unite)')},
        {f'{P}_imgBascule': img('=BasculeSvg(ThisItem.Saisie, gPal.HxAccentTexte, gPal.HxSurAccent, gPal.HxBouton, gPal.HxEncre2)', R_X, 12, 52, 36,
                                PaddingTop='=8', PaddingBottom='=8', PaddingLeft='=8', PaddingRight='=8', HoverFill='=gPal.Survol',
                                FocusedBorderColor='=gPal.Focus', FocusedBorderThickness='=2', TabIndex='=0',
                                OnSelect='=UpdateIf(colPrm, ID = ThisItem.ID, {Saisie: If(ThisItem.Vide, Switch(ThisItem.Saisie, "Oui", "Non", "Non", "", "Oui"), '
                                         'If(ThisItem.Saisie = "Oui", "Non", "Oui")), Msg: "", Err: false})',
                                AccessibleLabel='=ThisItem.Lib & " : " & Coalesce(ThisItem.Saisie, "vide") & ". Changer"',
                                Tooltip='=If(ThisItem.Vide, "Oui, puis Non, puis vide", "Oui ou Non")',
                                Visible=f'={E} && ThisItem.Ed = "ouinon"')},
        {f'{P}_lblBascule': lbl('=Coalesce(ThisItem.Saisie, "vide")', R_X + 60, 12, R_W - 60, 36, 11, '=gPal.Encre', Wrap='=false',
                                Visible=f'={E} && ThisItem.Ed = "ouinon"')},
        {f'{P}_ddChoix': C('Classic/DropDown@2.3.1', {
            'Items': '=Split(ThisItem.Opts, ";")', 'Default': '=ThisItem.Saisie', 'AllowEmptySelection': '=ThisItem.Vide',
            'X': f'={R_X}', 'Y': '=12', 'Width': f'={R_W}', 'Height': '=36', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ',
            'Color': '=gPal.ChampTexte', 'BorderColor': f'={BORD}', 'BorderThickness': '=1', 'ChevronBackground': '=gPal.Champ',
            'ChevronFill': '=gPal.ChampTexte', 'HoverFill': '=gPal.Survol', 'SelectionFill': '=gPal.Actif', 'PressedFill': '=gPal.Actif',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2',
            'OnChange': '=UpdateIf(colPrm, ID = ThisItem.ID, {Saisie: Self.Selected.Value, Msg: "", Err: false})',
            'Visible': f'={E} && ThisItem.Ed = "choix"', 'AccessibleLabel': '=ThisItem.Lib'})},
        {f'{P}_lblValeur': lbl('=CoupeTexte(' + TXT.format(v='ThisItem.Val') + ', 13, 166)', R_X, 12, R_W, 36, 13, '=gPal.Encre',
                               '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', Visible=f'=!{E}', Tooltip='=' + TXT.format(v='ThisItem.Val'))},
        {f'{P}_lblDefaut': lbl('=CoupeTexte("par défaut : " & ' + TXT.format(v='ThisItem.Def') + ', 10, 171)', R_X, 52, R_W, 20, 10,
                               '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible='=ThisItem.Modif')},
        {f'{P}_imgCadenas': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', R_X, 55, 14, 14, Visible='=!ThisItem.Modif')},
        {f'{P}_lblFixe': lbl('="règle fixe"', R_X + 18, 52, R_W - 18, 20, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                             Visible='=!ThisItem.Modif')},
        # Enregistrer (modifiée et valide), Annuler (modifiée), Rétablir la valeur par défaut (non modifiée, différente du défaut)
        {f'{P}_btnEcrire': bouton(R_X, 76, 104, 26, '=' + enregistrer,
                                  '="Enregistrer " & ThisItem.Lib & " : " & ' + TXT.format(v=f'ParamSto(ThisItem.Typ, {S})'),
                                  Fill='=gPal.AccentTexte', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',
                                  FocusedBorderThickness='=3', Visible=f'={E} && {M} && {V}')},
        {f'{P}_lblEcrire': lbl('="Enregistrer"', R_X, 76, 104, 26, 10, '=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)', '=FontWeight.Semibold', Align='=Align.Center',
                               Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0', Visible=f'={E} && {M} && {V}')},
    ] + lien(P, 'Annuler', R_X + 112, 76, R_W - 112, 26, '="Annuler"', '=' + ANNULER,
             '="Annuler la saisie de " & ThisItem.Lib & " et revenir à " & ' + TXT.format(v='ThisItem.Val'), Visible=f'={E} && {M}') \
        + lien(P, 'Retablir', R_X, 76, R_W, 26, '="Rétablir la valeur par défaut"', '=' + RETABLIR,
               '="Rétablir la valeur par défaut de " & ThisItem.Lib & " : " & ' + TXT.format(v='ThisItem.Def'),
               Visible=f'={E} && !{M} && !ParamEgal(ThisItem.Typ, ThisItem.Val, ThisItem.Def)')
    qui, _ = _qui()
    ch = [
        # lieu et titre (gabarit de Scr_Historique : bouton de retour à gauche, titre à sa droite)
        {f'{P}_btnRetour': bouton(72, 72, f'LargeurTexte({lab}, 11, false) + 54', 40, '=Navigate(Scr_Projets, ScreenTransition.None)',
                                  '="Revenir à l\'accueil du module Projets"', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgRetour': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblRetour': lbl(f'={lab}', 106, 72, f'LargeurTexte({lab}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTitre': lbl('="Paramètres du module Projets"', xt, 62, 700, 36, 21, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl('=' + SOUS, xt, 98, 860, 22, 11, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # groupes (colonne de gauche)
        {f'{P}_galGr': C('Gallery@2.15.0', {'Items': '=colPrmGr', 'X': f'={NAV_X}', 'Y': '=144', 'Width': f'={NAV_W}',
                                            'Height': f'=Max(1, CountRows(colPrmGr)) * {NAV_H}', 'TemplateSize': f'={NAV_H}', 'TemplatePadding': '=0',
                                            'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': '=' + OK,
                                            'AccessibleLabel': '="Groupes de réglages"'}, gr_tpl, 'Vertical')},
        # réglages du groupe (panneau central)
        {f'{P}_rectCentre': rect(CX, 144, CW, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblGrT': lbl('=locPrmGroupe', CX + 20, 156, 420, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                            Wrap='=false', Visible='=' + OK)},
        {f'{P}_lblGrS': lbl('=' + GR_SOUS, CX + 20, 180, 400, 18, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                            Visible='=' + OK)},
        {f'{P}_rectEnCours': rect(CX + CW - 20 - 236, 164, 8, 8, '=gPal.Chaud', Visible=f'={OK} && !IsBlank({EN_COURS})')},
        {f'{P}_lblEnCours': lbl('=' + EN_COURS, CX + CW - 20 - 222, 156, 222, 24, 10, '=gPal.Encre', Wrap='=false',
                                PaddingRight='=0', Visible='=' + OK, Live='=Live.Polite')},
        {f'{P}_galReglages': C('Gallery@2.15.0', {'Items': '=Filter(colPrm, Groupe = locPrmGroupe)', 'X': f'={GX}', 'Y': f'={GY}',
                                                  'Width': f'={GW}', 'Height': f'={GH}', 'TemplateSize': f'={TL}', 'TemplatePadding': '=0',
                                                  'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                                  'Visible': '=' + OK,
                                                  'AccessibleLabel': '="Réglages du groupe " & locPrmGroupe'}, ligne, 'Vertical')},
        # états : lecture, erreur de lecture, liste vide
        {f'{P}_lblEtatT': lbl('=' + ETAT_T, CX + 20, 296, CW - 40, 36, 15, '=If(gPrmEtat = "erreur", gPal.Danger, gPal.Encre)', '=FontWeight.Semibold',
                              Align='=Align.Center', Visible='=!' + OK, Live='=Live.Polite')},
        {f'{P}_lblEtatX': lbl('=' + ETAT_X, CX + 40, 336, CW - 80, 66, 11, '=gPal.Encre2', Align='=Align.Center', VerticalAlign='=VerticalAlign.Top', PaddingBottom='=0',
                              Visible='=!' + OK)},
        {f'{P}_btnReessayer': bouton(CX + CW // 2 - 60, 410, 120, 36, f'=Select({P}_btnCharger)', '="Réessayer la lecture de « MIHA - Paramètres »"',
                                     BorderColor='=gPal.Bouton', BorderThickness='=1', Visible='=gPrmEtat = "erreur"')},
        {f'{P}_lblReessayer': lbl('="Réessayer"', CX + CW // 2 - 60, 410, 120, 36, 11, '=gPal.Encre', Align='=Align.Center', Wrap='=false',
                                  PaddingRight='=0', Visible='=gPrmEtat = "erreur"')},
        # qui, où, quand (panneau de droite)
        {f'{P}_rectQui': rect(RX, 144, RW, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblQuiT': lbl('="Qui, où, quand"', RX + 20, 156, RW - 40, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
    ] + qui + [
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect='=' + charge)},
    ] + statut(P, 32, 72) + entete_module(P, [('"Projets"', '=Navigate(Scr_Projets, ScreenTransition.None)'), ('"Paramètres du module"', None)]) \
        + rail_module(P, accueil=True)
    vis = T.ecran_vis('Set(gRail, false)', charge)
    return miha.emit_screen('Scr_ProjParam', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


def nouveaux():
    """Les deux écrans passent par l'émission du générateur, voile de chargement de T13 C compris (comme Scr_Historique en T16)."""
    import chargement as CH
    if getattr(miha._emit_screen, '__name__', '') != 'emet':
        CH.installe()
    CH.MSG_ECRAN.setdefault('Scr_Projets', 'Ouverture du module Projets')
    CH.MSG_ECRAN.setdefault('Scr_ProjParam', 'Lecture des paramètres')
    return [('Scr_Projets', renomme_voile(scr_projets(), P1)), ('Scr_ProjParam', renomme_voile(scr_projparam(), P2))]


def renomme_voile(y, P):
    """Le voile de T13 C se nomme d'après nom[4:7] : « pro » pour les deux écrans ; on lui rend le préfixe de l'écran (noms uniques)."""
    for ctl in ('imgCharge', 'tmrCharge'):
        assert y.count(f'- pro_{ctl}:') == 1 and y.count(f'pro_{ctl}') == 1, (P, ctl)
        y = y.replace(f'- pro_{ctl}:', f'- {P}_{ctl}:')
    return y
