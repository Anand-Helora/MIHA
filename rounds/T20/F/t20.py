"""MIHA, T20, table B : module Projets, lot 1 « Garde, menus et Paramètres ».

Suppose patch_tools.py appliqué (garde à 6 nœuds, MenuMetiers à 8 entrées, rail, choix Projets) : la chaîne de tools/miha_t16.py
(miha_t13 -> optim T14 -> types IfError -> t15_c -> t15 -> t16 -> resume_unique) puis ce module, puis bloc |-.
Expose :
  formules(en) -> en          icônes « projets » et « reglages » dans IcoTab ; tables ParamTextes et ParamGroupes ; fonctions
                              ParamNombre, ParamAffiche, ParamSaisie, ParamErreur, ParamEcrit, ParamIdem, ParamPret (noms vérifiés libres) ;
                              vérifie que les données de la garde et du menu viennent bien des outils modifiés.
  ecran(nom, yaml) -> yaml    les écrans existants ne sont pas retouchés ici (tout vient des outils modifiés) : contrôle seulement que
                              le rail, le choix Projets et la garde y sont, et rend le texte inchangé.
  nouveaux() -> [(nom, yaml)] Scr_Projets (accueil minimal du module) et Scr_ProjParam (paramètres du module).
Choix structurant : entrer dans Projets ne touche pas gNav (ni le métier, ni le site) ; les écrans du module affichent eux-mêmes
l'emblème Projets et marquent Projets dans le rail. Aucune lecture de « Liste des projets ». Seule écriture : Patch de la colonne
Valeur de « MIHA - Paramètres », depuis Scr_ProjParam. Syntaxe en-US (T.to_fr convertit)."""
import re
import sys
import urllib.parse

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, METIER, fx_str  # noqa: E402

# ====================================================================== noms introduits (vérifiés libres)
ECRANS = ('Scr_Projets', 'Scr_ProjParam')
PREFIXES = ('prj', 'prm')
VARS = ('gGardeProjets', 'colParam', 'colParamSrc', 'locPrmEtat', 'locPrmErreur', 'locPrmQuand', 'locPrmDroit', 'locPrmGroupe',
        'locPrmEdit', 'locPrmSaisie', 'locPrmMsg', 'locPrmMsgErr')
FX = ('ParamTextes', 'ParamGroupes', 'ParamVersions', 'ParamNombre', 'ParamAffiche', 'ParamSaisie', 'ParamErreur', 'ParamEcrit', 'ParamIdem', 'ParamPret')
LISTE = "'MIHA - Paramètres'"

# Colonnes de « MIHA - Paramètres » dont le nom affiché diffère du nom interne (rounds/T18/C/SCHEMA_SHAREPOINT.md §3), à un seul endroit.
# Title renommée « Clé » : Power Apps accepte le nom interne Title (l'appli l'emploie déjà pour des listes dont le titre s'affiche
# « Titre »). Si Studio souligne un nom, prendre COL_VARIANTE (ou une partie) : seule la lecture (lecture()) cite ces colonnes.
# Valeur, Module, Groupe, Modifiable, Description : même nom affiché et interne ; 'Modifié', 'Modifié par' : comme 'Créé', 'Créé par'.
COL = {'cle': 'Title', 'def': "'Valeur par défaut'", 'typ': "'Type'", 'unite': "'Unité'"}
COL_VARIANTE = {'cle': "'Clé'", 'def': 'ValeurParDefaut', 'typ': 'TypeValeur', 'unite': 'Unite'}
NB = '\u00a0'                                 # espace insécable dans « … » (repris de A) : jamais de guillemet seul en début de ligne
LST = f'«{NB}MIHA{NB}-{NB}Paramètres{NB}»'

# ====================================================================== App.Formulas
ICONES = [  # IcoTab (un seul tracé, IcoSvg) ; grue = emblème de A (T17), réglages = trois curseurs
    ('projets', 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5M15 11.5h4V15h-4z'),
    ('reglages', 'M4 6h9M17 6h3M15 4v4M4 12h3M11 12h9M9 10v4M4 18h7M15 18h5M13 16v4'),
]
CARTE = re.compile(r'(  \{k: "carte", d: "[^"]*"\})\n\);')
# (clé, libellé, ordre dans le groupe, texte si vide, texte si 0, options d'un Choix) ; libellés : T18 A §6 et rounds/T18/C/SCHEMA_SHAREPOINT.md §3
TEXTES = [
    ('Projets.SeuilEngage', 'Engagé supérieur au budget : seuil', 1, '', '', ''),
    ('Projets.SeuilEstimation', 'Estimation revue au-delà du budget : seuil', 2, '', '', ''),
    ('Projets.FactureSupEngage', "Facturé supérieur à l'engagé : à vérifier", 3, '', '', ''),
    ('Projets.Budget0AVerifier', 'Budget 0 € avec une estimation : à vérifier', 4, '', '', ''),
    ('Projets.SuiviAncienJours', 'Suivi ancien : signaler après', 1, 'désactivé', '', ''),
    ('Projets.PlanningHorizonMois', 'Horizon du planning', 2, '', 'calé sur les dates', ''),
    ('Projets.ClotureRecenteMois', 'Clôturés depuis peu : période', 3, '', '', ''),
    ('Projets.Justificatif', 'Justificatif à la mise à jour', 1, '', '', ''),      # règle fixe (Anand, 22 h 17) : demandé, jamais bloquant
    ('Projets.LignesFictives', 'Lignes fictives du journal', 2, '', '', ''),
    ('Projets.AdresseMIHA', 'Adresse de MIHA (liens de la vue projet)', 1, 'à renseigner', '', ''),
]
GROUPES = ["Points d'attention", 'Suivi et planning', 'Journal', 'Calculs', 'Export']   # choix de la colonne Groupe, dans l'ordre
# page des versions d'un élément de « MIHA - Paramètres » (GUID relevé par l'arbitre, rounds/T20/CONSIGNE.md, 21 h 35) ; + ID de la ligne
VERSIONS = ('https://helorabe.sharepoint.com/sites/masterplan/_layouts/15/Versions.aspx?list=%7Bdf75c11e-d590-465a-b2d6-6dd74c130ed9%7D'
            '&ID=')
TYPES = ('Pourcentage', 'Nombre', 'Oui/Non', 'Choix', 'Texte')
N_TXT = 'IfError(Value(Substitute(Substitute(Substitute(Trim(s), " ", ""), "%", ""), ",", "."), "en-US"), Blank())'
UDF = [
    # saisie lue en nombre : « 10 », « 12,5 », « 12.5 », « 10 % », « 1 000 » ; illisible = vide
    f'ParamNombre(s: Text): Number = {N_TXT};',
    # valeur stockée (texte, point décimal, pourcentages en fraction) -> affichage ; « illisible » ou « hors limites » plutôt qu'une
    # valeur supposée (une virgule, saisie à la main dans la liste, serait lue en séparateur de milliers : « 0,15 » -> 15)
    'ParamAffiche(typ: Text, v: Text, unite: Text, vide: Text, zero: Text): Text = If(IsBlank(v), Coalesce(vide, "vide"), '
    'typ = "Pourcentage", With({n: IfError(Value(v, "en-US"), Blank())}, If(IsBlank(n) || !IsBlank(Find(",", v)), "illisible : " & v, '
    'n < 0 || n > 1, "hors limites : " & v, NbFr(Round(n * 100, 1)) & " %")), '
    'typ = "Nombre", With({n: IfError(Value(v, "en-US"), Blank())}, If(IsBlank(n) || !IsBlank(Find(",", v)), "illisible : " & v, '
    'n < 0, "hors limites : " & v, n = 0 && !IsBlank(zero), zero, NbFr(n) & If(IsBlank(unite), "", " " & unite))), v);',
    # valeur stockée -> texte du champ de saisie (« 0.10 » -> « 10 ») ; valeur illisible ou hors limites : champ vide, à ressaisir
    'ParamSaisie(typ: Text, v: Text): Text = With({n: IfError(Value(v, "en-US"), Blank())}, If(IsBlank(v), "", '
    'typ = "Pourcentage", If(IsBlank(n) || !IsBlank(Find(",", v)) || n < 0 || n > 1, "", NbFr(Round(n * 100, 1))), '
    'typ = "Nombre", If(IsBlank(n) || !IsBlank(Find(",", v)) || n < 0, "", NbFr(n)), v));',
    # contrôle de la saisie : "" si elle peut être enregistrée, sinon la raison (affichée sous le champ)
    'ParamErreur(typ: Text, s: Text, videOk: Boolean): Text = With({n: ParamNombre(s)}, If(IsBlank(Trim(s)), '
    'If(videOk, "", "Une valeur est requise pour ce réglage."), '
    'typ = "Pourcentage", If(IsBlank(n), "Entrez un pourcentage, par exemple 10.", n < 0 || n > 100, "Entre 0 et 100 %.", '
    'Round(n, 1) <> n, "Une décimale au plus.", ""), '
    'typ = "Nombre", If(IsBlank(n), "Entrez un nombre entier.", n < 0, "Nombre positif ou nul.", RoundDown(n, 0) <> n, "Nombre entier attendu.", ""), '
    'typ = "Texte", If(Len(s) > 255, "255 caractères au plus.", ""), ""));',
    # saisie -> texte écrit dans la colonne Valeur (point décimal ; « 10 » % -> « 0.10 », « 12,5 » % -> « 0.125 »)
    'ParamEcrit(typ: Text, s: Text): Text = With({n: ParamNombre(s), t: Trim(s)}, If(IsBlank(t), "", '
    'IsBlank(n) || (typ <> "Pourcentage" && typ <> "Nombre"), t, '
    'typ = "Pourcentage", If(Mod(Round(n, 1), 1) = 0, Text(Round(n, 0) / 100, "0.00", "en-US"), Text(Round(n, 1) / 100, "0.000", "en-US")), '
    'Text(n, "0", "en-US")));',
    # même valeur ? les nombres se comparent en nombre (« 0 » = « 0.00 »)
    'ParamIdem(typ: Text, a: Text, b: Text): Boolean = If(IsBlank(a) || IsBlank(b), IsBlank(a) && IsBlank(b), '
    'typ = "Pourcentage" || typ = "Nombre", IfError(Value(a, "en-US") = Value(b, "en-US"), a = b), a = b);',
    # « Enregistrer » possible : saisie valide et différente de la valeur actuelle
    'ParamPret(typ: Text, s: Text, defaut: Text, valeur: Text): Boolean = IsBlank(ParamErreur(typ, s, IsBlank(defaut))) && '
    '!ParamIdem(typ, ParamEcrit(typ, s), valeur);',
]


def _tables():
    t = 'ParamTextes = Table(\n  ' + ',\n  '.join(
        '{Cle: %s, Lib: %s, Ordre: %d, Vide: %s, Zero: %s, Options: %s}' % (fx_str(k), fx_str(l), o, fx_str(v), fx_str(z), fx_str(op))
        for k, l, o, v, z, op in TEXTES) + '\n);'
    g = 'ParamGroupes = Table(\n  ' + ',\n  '.join('{Nom: %s, Ordre: %d}' % (fx_str(n), i + 1) for i, n in enumerate(GROUPES)) + '\n);'
    return [t, g, f'ParamVersions = {fx_str(VERSIONS)};']


def verifie_outils(en):
    """Les données de la garde et du menu doivent venir des outils modifiés (patch_tools.py)."""
    mm = re.search(r'MenuMetiers = Table\((.*?)\n\);', en, re.S).group(1)
    lignes = re.findall(r'\{Cle: "([a-z]+)".*?Site: (true|false), Pret: (true|false), Groupe: (\d), Ordre: (\d)\}', mm)
    assert [(c, int(o)) for c, s, p, g, o in lignes] == [('locaux', 1), ('incendie', 2), ('entretien', 3), ('maintenance', 4),
                                                        ('environnement', 5), ('projets', 6), ('documents', 7), ('elements', 8)], lignes
    assert ('projets', 'false', 'true', '1', '6') in lignes, 'MenuMetiers : Projets doit être Site false, Pret true, groupe 1, ordre 6'
    emb = re.search(r'Emblemes = Table\((.*?)\n\);', en, re.S).group(1)
    assert emb.count('{k: ') == 6 and '{k: "projets", d: "M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5", a: "M15 11.5h4V15h-4z"}' in emb, emb
    garde = urllib.parse.unquote(re.search(r'^GardeImg = "(.*)";$', en, re.M).group(1))
    assert garde.count("class='b'") == 6 and '>Projets<' in garde, 'GardeImg : 6 nœuds, Projets compris'


def formules(en):
    verifie_outils(en)
    for n in FX + VARS + ECRANS:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    icotab = re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1)
    for k, d in ICONES:
        assert f'{{k: "{k}",' not in icotab, f'icône déjà dans IcoTab : {k}'
    assert len(CARTE.findall(en)) == 1, 'IcoTab : ligne carte introuvable'
    lignes = ''.join(f',\n  {{k: {fx_str(k)}, d: {fx_str(d)}}}' for k, d in ICONES)
    en = CARTE.sub(lambda m: m.group(1) + lignes + '\n);', en)
    return (en + '\n//=========== T20 : module Projets, lot 1 (paramètres du module : libellés, groupes, lecture et saisie des valeurs) ===========\n'
            + '\n'.join(_tables() + UDF) + '\n')


# ====================================================================== écrans existants : rien à retoucher (outils modifiés)
AVEC_RAIL = ('Scr_Pole', 'Scr_Site', 'Scr_Coupe', 'Scr_Etage', 'Scr_Local', 'Scr_Influences', 'Scr_Relire', 'Scr_Elements',
             'Scr_Utilisation', 'Scr_Historique')
CHOIX_PROJETS = 'If(ThisItem.Cle = "projets", Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None), ThisItem.Cle = gNav.Metier, false, '


def ecran(nom, yaml_txt):
    for n in ECRANS + VARS[1:] + FX:
        assert not re.search(rf'\b{n}\b', yaml_txt.replace('Navigate(Scr_Projets, ', '')), f'{nom} : nom déjà pris {n}'
    for p in PREFIXES:
        assert f'- {p}_' not in yaml_txt, f'{nom} : préfixe {p}_ déjà utilisé'
    if nom in AVEC_RAIL:
        assert yaml_txt.count('Visible: =ThisItem.Ordre = 7') == 2 and 'ThisItem.Ordre = 6' not in yaml_txt, f'{nom} : séparateur du rail'
        assert yaml_txt.count('Height: =384') >= 2 and yaml_txt.count(CHOIX_PROJETS) == 2, f'{nom} : rail non modifié (patch_tools)'
    if nom == 'Scr_Garde':
        assert yaml_txt.count('- gar_btnM_') == 6 and 'Navigate(Scr_Projets, ScreenTransition.Fade)' in yaml_txt, 'Scr_Garde : nœud Projets'
    return yaml_txt


# ====================================================================== pièces communes aux deux écrans du module
ACTIF = 'ThisItem.Cle = gNav.Metier'
MSG_PREP = '" s\'ouvrira directement, sans choix de pôle ni de site. En préparation."'
# rail des écrans du module : Projets est l'entrée active ; un métier patrimonial ramène au choix du pôle (réponse d'Anand,
# 22 h 17), gNav intact sauf le métier ; Documents et BIM, Éléments : message, comme ailleurs
RETOUR_METIER = 'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'


def choix_module(ici):
    vers = 'false' if ici == 'Scr_Projets' else 'Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None)'
    return (f'=Set(gRail, false); If(ThisItem.Cle = "projets", {vers}, !ThisItem.Site, Set(gMsg, ThisItem.Titre & {MSG_PREP}), '
            f'{RETOUR_METIER})')


def _tous(items):
    for it in items:
        for nom, c in it.items():
            yield nom, c
            yield from _tous(c.get('Children') or [])


def rail_module(P, ici):
    ch = T.rail(P, 'true', False)
    n = 0
    for nom, c in _tous(ch):
        p = c['Properties']
        for k, v in list(p.items()):
            if nom in (f'{P}_btnRailM', f'{P}_btnRailO') and k == 'OnSelect':
                assert v == T.choix_metier(False), (nom, v[:80])
                p[k] = choix_module(ici)
            elif isinstance(v, str) and ACTIF in v:
                n += v.count(ACTIF)
                p[k] = v.replace(ACTIF, 'ThisItem.Cle = "projets"').replace('", métier actuel"', '", module actuel"')
    assert n == 10, f'rail : {n} marques de l\'entrée active'
    return ch


def entete_module(P, fil):
    ch = T.entete(P, fil)
    (c,) = [c for nom, c in _tous(ch) if nom == f'{P}_imgMetier']
    assert c['Properties']['Image'] == f'=IcoMetier(gNav.Metier, {METIER}.Ico, "#FFFFFF", gPal.HxChaudSurMarque)'
    c['Properties']['Image'] = '=IcoMetier("projets", "projets", "#FFFFFF", gPal.HxChaudSurMarque)'
    return ch


def _voile(nom, P, ecran):
    """Voile de chargement de T13 C posé ici (préfixe propre : l'automatique prendrait « pro » pour les deux écrans) ;
    la recherche « Aller à » de l'en-tête est encadrée comme ailleurs."""
    import chargement as CH
    CH.SANS.add(nom)
    CH._parcours(ecran['Children'], 'Chargement', [0])
    ecran['Children'] += CH.voile(P)
    return ecran


# ====================================================================== Scr_Projets : accueil minimal et honnête
VUES = [('Pilotage', 78), ('Atlas', 58), ('Planning', 82), ('File de travail', 112)]   # 330 px, comme la maquette T18 A (732, 68)
ETAT = [  # (icône, couleur, titre, texte, y)
    ('reglages', 'gPal.HxAccentTexte', 'Prêt : les paramètres du module',
     "Seuils des points d'attention, suivi et planning, journal et export, lus dans la liste « MIHA - Paramètres ».", 212),
    ('pilotage', 'gPal.HxEncre2', 'Au lot 2 : les vues du module',
     'Pilotage par hôpital, Atlas, Planning et File de travail. Leur barre est en place, inactive.', 276),
    ('info', 'gPal.HxEncre2', 'Aucune donnée de projet lue',
     "La « Liste des projets » n'est pas lue dans ce lot : aucun montant ni aucun nombre de projets n'est affiché.", 340),
]


def scr_projets():
    P = 'prj'
    ch = [
        {f'{P}_lblTitre': lbl('="Projets"', 72, 62, 600, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl('="Module en construction · lot 1 : les paramètres du module."', 72, 98, 640, 22, 11, '=gPal.Encre2', Wrap='=false')},
        # barre des vues : présente, inactive (ni clic, ni tabulation), marquée « au lot 2 » comme « En préparation » de Scr_Pole
        {f'{P}_rectVues': rect(732, 68, 330, 36, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                               BorderStyle='=BorderStyle.Dashed')},
    ]
    x = 732
    for i, (t, w) in enumerate(VUES):
        if i:
            ch.append({f'{P}_rectVueSep{i}': rect(x, 68, 1, 36, '=gPal.Trait')})
        ch.append({f'{P}_lblVue{i}': lbl(f'="{t}"', x, 68, w, 36, 11, '=gPal.Encre2', Align='=Align.Center', Wrap='=false', PaddingRight='=0')})
        x += w
    assert x == 1062
    ch += [
        {f'{P}_rectLot2': rect(1074, 82, 8, 8, '=gPal.Chaud')},
        {f'{P}_lblLot2': lbl('="au lot 2"', 1088, 68, 70, 36, 10, '=gPal.Encre2', Wrap='=false')},
        # Paramètres : icône réglages (maquette T18 A, 1314, 68, 36, 36)
        {f'{P}_btnParam': bouton(1314, 68, 36, 36, '=Navigate(Scr_ProjParam, ScreenTransition.None)', '="Paramètres du module Projets"',
                                 BorderColor='=gPal.Bouton', BorderThickness='=1', Tooltip='="Paramètres du module"')},
        {f'{P}_imgParam': img('=IcoSvg("reglages", gPal.HxEncre, false)', 1323, 77, 18, 18)},
        # ce qui est prêt, ce qui vient, ce qui n'est pas lu
        {f'{P}_rectEtat': rect(72, 156, 760, 252, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblEtatT': lbl('="Ce module se construit par lots"', 96, 172, 600, 26, 13, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading2', Wrap='=false')},
    ]
    for i, (ico, coul, titre, texte, y) in enumerate(ETAT):
        ch += [
            {f'{P}_imgEtat{i}': img(f'=IcoSvg("{ico}", {coul}, false)', 96, y + 4, 22, 22)},
            {f'{P}_lblEtatT{i}': lbl(f'="{titre}"', 132, y, 460, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
            {f'{P}_lblEtat{i}': lbl(f'={fx_str(texte)}', 132, y + 22, 460, 36, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                                    PaddingTop='=0')},
        ]
    ch += [
        {f'{P}_btnOuvrir': bouton(596, 216, 214, 40, '=Navigate(Scr_ProjParam, ScreenTransition.None)', '="Ouvrir les paramètres du module"',
                                  BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_lblOuvrir': lbl('="Ouvrir les paramètres"', 610, 216, 172, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_imgOuvrir': img('=IcoSvg("suivant", gPal.HxAccentTexte, false)', 786, 228, 16, 16)},
    ]
    ch = insecables(ch)
    ch += statut(P, 32, 128) + entete_module(P, [('"Projets"', None)]) + rail_module(P, 'Scr_Projets')
    ecran = _voile('Scr_Projets', P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': T.ecran_vis('Set(gRail, false)')}, 'Children': ch})
    return miha.emit_screen('Scr_Projets', ecran)


# ====================================================================== Scr_ProjParam : paramètres du module
Q = 'prm'
PX, PY, PW, PH = 324, 140, 660, 612          # panneau central
GX, GY, GW, GH, RH = 348, 148, 612, 536, 134  # galerie des réglages (4 lignes), hauteur d'une ligne
PIED_Y = PY + PH - 64                        # pied du panneau : 3 lignes de compte rendu
DX, DW = 1000, 350                           # colonne « Qui, où, quand »
NX, NW, NH = 72, 236, 44                     # groupes
ZD = 420                                     # largeur de la zone texte d'une ligne (libellé, description, méta)
# description : largeur estimée permise pour 3 lignes (2 pendant la saisie d'un texte) ; perte au retour à la ligne 15 %, marge 10 %
DESC3, DESC2 = (int(n * (ZD - 8 - 5) * 0.85 / 1.1) for n in (3, 2))
PIED3 = int(3 * (GW - 24 - 5) * 0.85 / 1.1)   # compte rendu au pied : 3 lignes

# lecture : la liste entière du module (10 lignes), puis une collection propre ; seule formule qui cite les colonnes SharePoint
CHAMPS = ("{Id: s.ID, Cle: s.%s, Lib: Coalesce(t.Lib, Substitute(s.%s, \"Projets.\", \"\")), "
          "Desc: If(IsBlank(t.Cle), \"Réglage sans libellé dans MIHA. \", \"\") & Coalesce(s.Description, \"\"), "
          "Valeur: s.Valeur, Defaut: s.‹def›, Typ: ty, Unite: s.‹unite›, Groupe: Coalesce(s.Groupe.Value, \"\"), "
          "Modif: Coalesce(s.Modifiable, false), Options: o, Vide: Coalesce(t.Vide, \"vide\"), Zero: Coalesce(t.Zero, \"\"), "
          "Ordre: Coalesce(t.Ordre, 99), "
          "Edit: Coalesce(s.Modifiable, false) && (ty = \"Pourcentage\" || ty = \"Nombre\" || ty = \"Texte\" || ((ty = \"Oui/Non\" || ty = \"Choix\") && !IsBlank(o))), "
          "Note: If(!Coalesce(s.Modifiable, false), If(ty = \"Texte\", \"fixé dans la liste\", \"règle fixe\"), !(ty = \"Pourcentage\" || ty = \"Nombre\" || ty = \"Texte\" || ty = \"Oui/Non\" || ty = \"Choix\"), "
          "\"type inconnu\", IsBlank(o) && ty = \"Choix\", \"choix sans options\", \"\"), "
          "NoteAide: If(!Coalesce(s.Modifiable, false), If(ty = \"Texte\", \"Renseigné dans la liste SharePoint par l'administrateur de MIHA : non modifiable ici.\", "
          "\"Non modifiable dans la liste : règle fixe.\"), "
          "!(ty = \"Pourcentage\" || ty = \"Nombre\" || ty = \"Texte\" || ty = \"Oui/Non\" || ty = \"Choix\"), \"Type « \" & ty & \" » inconnu de MIHA : lecture seule.\", "
          "IsBlank(o) && ty = \"Choix\", \"Options de ce choix non définies dans MIHA (ParamTextes) : lecture seule.\", \"\"), "
          "Aff: ParamAffiche(ty, s.Valeur, s.‹unite›, Coalesce(t.Vide, \"vide\"), Coalesce(t.Zero, \"\")), "
          "AffDef: ParamAffiche(ty, s.‹def›, s.‹unite›, Coalesce(t.Vide, \"vide\"), Coalesce(t.Zero, \"\")), "
          "Le: s.'Modifié', Par: s.'Modifié par'.DisplayName, Histo: ParamVersions & s.ID}"
          ).replace('%s', '‹cle›')
GROUPES_FX = ('SortByColumns(ForAll(Distinct(colParam, Groupe) As g, {Groupe: g.Value, Lib: If(IsBlank(g.Value), "Sans groupe", g.Value), '
              'N: CountIf(colParam, Groupe = g.Value), O: Coalesce(LookUp(ParamGroupes, Nom = g.Value, Ordre), 99)}), '
              '"O", SortOrder.Ascending, "Lib", SortOrder.Ascending)')
CHARGE_T = (
    '=Set(gCharge, "Lecture des paramètres du module…"); UpdateContext({locPrmEtat: "lecture", locPrmEdit: 0, locPrmMsg: ""}); '
    f'IfError(ClearCollect(colParamSrc, Filter({LISTE}, Module.Value = "Projets")); '
    'ClearCollect(colParam, ForAll(colParamSrc As s, With({t: LookUp(ParamTextes, Cle = s.‹cle›), ty: s.‹typ›.Value}, '
    'With({o: If(ty = "Oui/Non", "Oui;Non", Coalesce(t.Options, ""))}, ' + CHAMPS + ')))); Clear(colParamSrc); '
    # droit : un DataSourceInfo en erreur ne bloque pas la lecture ; dans le doute, lecture seule (repris de A)
    f'UpdateContext({{locPrmEtat: "lu", locPrmQuand: Now(), locPrmDroit: IfError(DataSourceInfo({LISTE}, DataSourceInfo.EditPermission), false), '
    f'locPrmGroupe: If(CountIf(colParam, Groupe = locPrmGroupe) > 0, locPrmGroupe, First({GROUPES_FX}).Groupe)}}); true, '
    'Clear(colParamSrc); Clear(colParam); UpdateContext({locPrmEtat: "erreur", locPrmErreur: FirstError.Message}); false); '
    'Set(gCharge, "")')


def lecture(c=None):
    """Formule de lecture avec les noms de colonnes c (COL par défaut) : seule formule qui cite ces colonnes."""
    c = c or COL
    out = CHARGE_T
    for k, v in c.items():
        out = out.replace(f'‹{k}›', v)
    assert '‹' not in out
    return out


CHARGE = lecture(COL)

# saisie de la ligne en cours (même ligne de galerie) ; Oui/Non et Choix : pastilles qui posent locPrmSaisie
SAISIE = (f'If(ThisItem.Typ = "Pourcentage" || ThisItem.Typ = "Nombre", {Q}_txtValeur.Text, ThisItem.Typ = "Texte", {Q}_txtTexte.Text, '
          'locPrmSaisie)')
ED = 'locPrmEdit = ThisItem.Id'
NUM = '(ThisItem.Typ = "Pourcentage" || ThisItem.Typ = "Nombre")'
CHX = '(ThisItem.Typ = "Oui/Non" || ThisItem.Typ = "Choix")'
PRET = f'ParamPret(ThisItem.Typ, {SAISIE}, ThisItem.Defaut, ThisItem.Valeur)'
OUVRIR = f'=UpdateContext({{locPrmEdit: ThisItem.Id, locPrmSaisie: ParamSaisie(ThisItem.Typ, ThisItem.Valeur), locPrmMsg: ""}}); Reset({Q}_txtValeur); Reset({Q}_txtTexte)'
DEFAUT = f'=UpdateContext({{locPrmSaisie: ParamSaisie(ThisItem.Typ, ThisItem.Defaut)}}); Reset({Q}_txtValeur); Reset({Q}_txtTexte)'
APRES = 'ParamAffiche(r.Typ, p.Valeur, r.Unite, r.Vide, r.Zero)'
# Enregistrer : contrôles, relecture de la ligne (conflit), Patch de la seule colonne Valeur, mise à jour locale ; jamais d'écriture
# supposée réussie : en cas d'échec ou de conflit, la ligne réaffiche la valeur de la liste et le message dit ce qui s'est passé.
def _msg(t, err):
    """Compte rendu d'une action de l'écran, affiché au pied du panneau (3 lignes, info-bulle complète) : pas dans gMsg, trop court."""
    return 'UpdateContext({locPrmMsg: ' + t + ', locPrmMsgErr: ' + ('true' if err else 'false') + '})'


NOM_R = '"« " & r.Lib & " »'
ENREGISTRER = (
    f'=With({{r: ThisItem, s: {SAISIE}}}, With({{v: ParamEcrit(r.Typ, s), e: ParamErreur(r.Typ, s, IsBlank(r.Defaut))}}, '
    'If(!locPrmDroit || !r.Edit, ' + _msg(NOM_R + ' n\'est pas modifiable ici."', True) + ', '
    '!IsBlank(e), ' + _msg(NOM_R + ' : " & e', True) + ', '
    'ParamIdem(r.Typ, v, r.Valeur), UpdateContext({locPrmEdit: 0}); ' + _msg(NOM_R + ' : valeur inchangée, rien n\'a été écrit."', False) + ', '
    'Set(gCharge, "Enregistrement du réglage…"); Set(gPrmId, r.Id); '
    f'IfError(With({{f: First(Filter({LISTE}, ID = gPrmId))}}, '
    'If(IsBlank(f), ' + _msg(NOM_R + ' n\'existe plus dans la liste « MIHA - Paramètres » : rien n\'a été écrit."', True) + '; false, '
    "f.'Modifié' <> r.Le, UpdateIf(colParam, Id = r.Id, {Valeur: f.Valeur, Aff: ParamAffiche(r.Typ, f.Valeur, r.Unite, r.Vide, r.Zero), "
    "Le: f.'Modifié', Par: f.'Modifié par'.DisplayName}); "
    + _msg(NOM_R + " a été modifié entre-temps par \" & f.'Modifié par'.DisplayName & \" le \" & Text(f.'Modifié', \"dd/mm/yyyy à hh:mm\") & "
           '" : rien n\'a été écrit, la ligne affiche maintenant la valeur de la liste."', True) + '; false, '
    f'With({{p: Patch({LISTE}, f, {{Valeur: Coalesce(v, "")}})}}, '
    f"UpdateIf(colParam, Id = r.Id, {{Valeur: p.Valeur, Aff: {APRES}, Le: p.'Modifié', Par: p.'Modifié par'.DisplayName}}); "
    + _msg('"Enregistré : « " & r.Lib & " » = " & ' + APRES + ' & " (avant : " & r.Aff & ")."', False) + '; true))), '
    + _msg(NOM_R + ' : enregistrement impossible, rien n\'a été écrit ; la ligne garde " & r.Aff & ". Détail : " & FirstError.Message', True)
    + '; false); UpdateContext({locPrmEdit: 0}); Set(gCharge, ""))))')
AIDE = (f'=With({{s: {SAISIE}}}, With({{e: ParamErreur(ThisItem.Typ, s, IsBlank(ThisItem.Defaut))}}, If(!IsBlank(e), e, '
        'ParamIdem(ThisItem.Typ, ParamEcrit(ThisItem.Typ, s), ThisItem.Valeur), "Valeur actuelle.", '
        '"Nouvelle valeur : " & ParamAffiche(ThisItem.Typ, ParamEcrit(ThisItem.Typ, s), ThisItem.Unite, ThisItem.Vide, ThisItem.Zero))))')
AIDE_ERR = f'!IsBlank(ParamErreur(ThisItem.Typ, {SAISIE}, IsBlank(ThisItem.Defaut)))'
BORD = 'If(gPal.Sombre, gPal.Bouton, gPal.Encre2)'        # bord des champs et pastilles : 3:1 au moins (Bouton : 2,44:1 sur Fond en clair)
SUR_PLEIN = 'If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)'  # texte et focus du bouton plein (SurAccent : 2,9:1 en clair ; Focus = AccentTexte en sombre)


def _ligne():
    """Gabarit d'une ligne de réglage (612 x 134) : texte à gauche (0-420), valeur et actions à droite (420-612)."""
    sel = 'locPrmSaisie = ThisItem.Value'
    pastille = [
        {f'{Q}_btnChoix': bouton(0, 0, 80, 36, '=UpdateContext({locPrmSaisie: ThisItem.Value})',
                                 f'=ThisItem.Value & If({sel}, ", choisi", ", choisir")', Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)',
                                 BorderColor=f'=If({sel}, gPal.AccentTexte, {BORD})', BorderThickness=f'=If({sel}, 2, 1)')},
        {f'{Q}_lblChoix': lbl('=ThisItem.Value', 0, 0, 80, 36, 11, '=gPal.Encre',
                              f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false', PaddingRight='=0')},
    ]
    n_opt = 'CountRows(Split(ThisItem.Options, ";"))'
    champ = lambda **kw: C('Classic/TextInput@2.3.2', {  # noqa: E731  (même dessin que eta_txtFiltre)
        'Default': '=locPrmSaisie', 'Font': miha.FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=' + BORD,
        'BorderThickness': '=1', 'HoverBorderColor': '=gPal.Encre2', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2',
        'DelayOutput': '=false', 'TabIndex': '=0', **kw})
    return [
        {f'{Q}_rectRegSep': rect(0, RH - 1, GW, 1, '=gPal.Trait')},
        {f'{Q}_lblLib': lbl('=ThisItem.Lib', 0, 10, ZD, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                            Tooltip='=ThisItem.Lib & " (clé " & ThisItem.Cle & ")"')},
        {f'{Q}_lblDesc': lbl(f'=CoupeTexte(ThisItem.Desc, 10, If({ED} && ThisItem.Typ = "Texte", {DESC2}, {DESC3}))', 0, 34, ZD,
                             f'If({ED} && ThisItem.Typ = "Texte", 36, 54)', 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                             PaddingTop='=0', Tooltip='=ThisItem.Desc')},
        {f'{Q}_lblMeta': lbl('=If(IsBlank(ThisItem.Le), "", "Modifié par " & ThisItem.Par & " le " & Text(ThisItem.Le, "dd/mm/yyyy à hh:mm"))',
                             0, 92, 330, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=f'=!({ED})',
                             Tooltip='="Modifié par " & ThisItem.Par & " le " & Text(ThisItem.Le, "dd/mm/yyyy à hh:mm")')},
        {f'{Q}_btnHisto': bouton(334, 90, 86, 24, '=Launch(ThisItem.Histo)',
                                 '="Historique des modifications de « " & ThisItem.Lib & " », page des versions dans SharePoint"',
                                 Visible=f'=!({ED}) && !IsBlank(ThisItem.Histo)')},
        {f'{Q}_lblHisto': lbl('="Historique"', 338, 90, 82, 24, 10, '=gPal.AccentTexte', Underline='=true', Wrap='=false', PaddingRight='=0',
                              Visible=f'=!({ED}) && !IsBlank(ThisItem.Histo)')},
        # valeur, défaut, verrou, Modifier (hors édition)
        {f'{Q}_lblValeur': lbl('=ThisItem.Aff', 436, 8, 176, 30, 15, '=If(IsBlank(ThisItem.Valeur), gPal.Encre2, gPal.Encre)', '=FontWeight.Semibold',
                               Align='=Align.Right', Wrap='=false', Visible=f'=!({ED})', Tooltip='=ThisItem.Aff')},
        {f'{Q}_lblDefaut': lbl('=If(ParamIdem(ThisItem.Typ, ThisItem.Valeur, ThisItem.Defaut), "valeur par défaut", "par défaut : " & ThisItem.AffDef)',
                               436, 38, 176, 20, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', Visible=f'=!({ED})')},
        {f'{Q}_imgVerrou': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', 'If(IsBlank(ThisItem.Note), 0, 612 - 8 - LargeurTexte(ThisItem.Note, 10, false) - 22)',
                               70, 16, 16, Visible='=!ThisItem.Edit')},
        {f'{Q}_lblVerrou': lbl('=ThisItem.Note', 420, 66, 192, 24, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', Visible='=!ThisItem.Edit',
                               Tooltip='=ThisItem.NoteAide')},
        {f'{Q}_btnModifier': bouton(516, 66, 96, 32, OUVRIR, '="Modifier « " & ThisItem.Lib & " », valeur actuelle " & ThisItem.Aff',
                                    BorderColor='=gPal.Bouton', BorderThickness='=1', Visible='=locPrmDroit && ThisItem.Edit && locPrmEdit = 0')},
        {f'{Q}_lblModifier': lbl('="Modifier"', 516, 66, 96, 32, 11, '=gPal.Encre', Align='=Align.Center', Wrap='=false', PaddingRight='=0',
                                 Visible='=locPrmDroit && ThisItem.Edit && locPrmEdit = 0')},
        # édition (une seule ligne à la fois)
        {f'{Q}_txtValeur': champ(X='=452', Y='=8', Width='=104', Height='=36', Align='=Align.Right', PaddingRight='=10', PaddingLeft='=8',
                                 HintText='=If(IsBlank(ThisItem.Defaut), "vide : " & ThisItem.Vide, "")',
                                 AccessibleLabel='=ThisItem.Lib & ", en " & If(ThisItem.Typ = "Pourcentage", "pour cent", Coalesce(ThisItem.Unite, "nombre"))',
                                 Visible=f'={ED} && {NUM}')},
        {f'{Q}_lblUnite': lbl('=If(ThisItem.Typ = "Pourcentage", "%", ThisItem.Unite)', 562, 8, 50, 36, 11, '=gPal.Encre2', Wrap='=false',
                              Visible=f'={ED} && {NUM}')},
        {f'{Q}_txtTexte': champ(X='=0', Y='=72', Width=f'={ZD}', Height='=28', MaxLength='=255', PaddingLeft='=8',
                                HintText='=If(IsBlank(ThisItem.Defaut), "vide : " & ThisItem.Vide, "")', AccessibleLabel='=ThisItem.Lib',
                                Visible=f'={ED} && ThisItem.Typ = "Texte"')},
        {f'{Q}_galChoix': C('Gallery@2.15.0', {'Items': '=Split(ThisItem.Options, ";")', 'X': f'={GW} - {n_opt} * 84', 'Y': '=8',
                                               'Width': f'={n_opt} * 84', 'Height': '=36', 'TemplateSize': '=84', 'TemplatePadding': '=0',
                                               'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'Visible': f'={ED} && {CHX}', 'AccessibleLabel': '=ThisItem.Lib & " : choix de la valeur"'},
                            pastille, 'Horizontal')},
        {f'{Q}_lblAide': lbl(AIDE, ZD, 48, GW - ZD, 44, 10, f'=If({AIDE_ERR}, gPal.Danger, gPal.Encre2)', Align='=Align.Right',
                             VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingRight='=0', Live='=Live.Polite', Visible=f'={ED}')},
        {f'{Q}_btnDefautVal': bouton(0, 106, 300, 22, DEFAUT, '="Remettre la valeur par défaut dans le champ : " & ThisItem.AffDef',
                                     Visible=f'={ED} && !ParamIdem(ThisItem.Typ, ParamEcrit(ThisItem.Typ, {SAISIE}), ThisItem.Defaut)')},
        {f'{Q}_lblDefautVal': lbl('="Rétablir la valeur par défaut : " & ThisItem.AffDef', 0, 106, 300, 22, 10, '=gPal.AccentTexte', Underline='=true',
                                  Wrap='=false', Visible=f'={ED} && !ParamIdem(ThisItem.Typ, ParamEcrit(ThisItem.Typ, {SAISIE}), ThisItem.Defaut)')},
        {f'{Q}_btnAnnuler': bouton(412, 96, 92, 32, f'=UpdateContext({{locPrmEdit: 0}}); Reset({Q}_txtValeur); Reset({Q}_txtTexte)',
                                   '="Annuler la modification de « " & ThisItem.Lib & " »"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                   Visible=f'={ED}')},
        {f'{Q}_lblAnnuler': lbl('="Annuler"', 412, 96, 92, 32, 11, '=gPal.Encre', Align='=Align.Center', Wrap='=false', PaddingRight='=0',
                                Visible=f'={ED}')},
        {f'{Q}_btnEnregistrer': bouton(512, 96, 100, 32, ENREGISTRER, '="Enregistrer « " & ThisItem.Lib & " »"',
                                       Fill=f'=If({PRET}, gPal.AccentTexte, gPal.Trait)', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent',
                                       FocusedBorderColor='=' + SUR_PLEIN, FocusedBorderThickness='=3',
                                       DisplayMode=f'=If({PRET} && IsBlank(gCharge), DisplayMode.Edit, DisplayMode.Disabled)', Visible=f'={ED}')},
        {f'{Q}_lblEnregistrer': lbl('="Enregistrer"', 512, 96, 100, 32, 11, f'=If({PRET}, {SUR_PLEIN}, gPal.Encre2)', '=FontWeight.Semibold',
                                    Align='=Align.Center', Wrap='=false', PaddingRight='=0', Visible=f'={ED}')},
    ]


LU = 'locPrmEtat = "lu"'
EN_COURS = '(locPrmEdit <> 0 && IsBlank(locPrmMsg))'      # une saisie est ouverte, sans compte rendu à montrer
DROITS = [  # (titre, texte, point chaud devant le titre, y, h) de la colonne « Qui, où, quand »
    ('Vos droits', 'If(locPrmEtat <> "lu", "Connus quand la liste « MIHA - Paramètres » aura été lue.", '
     'locPrmDroit, "Vous pouvez modifier ces réglages : vous avez le droit d\'écrire dans la liste « MIHA - Paramètres ».", '
     '"Lecture seule : MIHA ne vous trouve pas de droit d\'écriture sur la liste « MIHA - Paramètres ».")', False, 202, 56),
    ('Administrateurs prévus', '"La Top direction, le directeur financier, le chef du bureau d\'études et Anand Reckem, '
     'réunis dans le groupe SharePoint « MIHA Projets - Administrateurs »."', False, 284, 74),
    # texte en Encre (le Chaud fait 4,42:1 sur Surface en clair) ; l'alerte est portée par le point chaud, comme « En préparation »
    ("Aujourd'hui", '"Ce groupe n\'est pas encore créé : la liste hérite des droits du site masterplan. Toute personne qui peut '
     'modifier le site peut donc modifier ces réglages."', True, 384, 74),
    ('Historique', '"SharePoint garde chaque version d\'un réglage : qui, quand, ancienne valeur. Lien « Historique » sur chaque ligne."',
     False, 484, 56),
    ('Utilisé par', '"Aucun écran ne lit encore ces valeurs : le pilotage, le planning, la vue projet et le classeur exporté arrivent au lot 2."',
     False, 566, 56),
]
DIFF = 'CountIf(colParam, !ParamIdem(Typ, Valeur, Defaut))'


def lien(nom, x, y, w, h, texte, onselect, label, align='Align.Left', **vis):
    """Lien texte avec une vraie surface de clic (rectangle, focus visible, 24 px au moins) : texte dessous, surface au-dessus."""
    return [{f'{Q}_lbl{nom}': lbl(texte, x, y, w, h, 10 if h < 30 else 11, '=gPal.AccentTexte', Underline='=true', Align=f'={align}', Wrap='=false',
                                  PaddingRight='=0', **vis)},
            {f'{Q}_btn{nom}': bouton(x, y, w, h, onselect, label, HoverFill=miha.SURVOL, PressedFill=miha.APPUI, **vis)}]


def insecables(items):
    """« … » avec espaces insécables dans tous les textes de l'écran (repris de A) : jamais de guillemet seul en début de ligne."""
    for nom, c in _tous(items):
        for k, v in c['Properties'].items():
            if isinstance(v, str) and '«' in v:
                c['Properties'][k] = v.replace('« ', '«' + NB).replace(' »', NB + '»')
    return items


def scr_projparam():
    vide = f'{LU} && IsEmpty(colParam)'
    plein = f'{LU} && !IsEmpty(colParam)'
    sel = 'locPrmGroupe = ThisItem.Groupe'
    grp_tpl = [
        {f'{Q}_btnGroupe': bouton(0, 0, NW, NH, '=UpdateContext({locPrmGroupe: ThisItem.Groupe, locPrmEdit: 0, locPrmMsg: ""})',
                                  f'=ThisItem.Lib & ", " & ThisItem.N & If(ThisItem.N > 1, " réglages", " réglage") & If({sel}, ", affiché", "")',
                                  Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)')},
        {f'{Q}_rectGroupeBarre': rect(0, 0, 3, NH, f'=If({sel}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{Q}_lblGroupe': lbl('=ThisItem.Lib', 16, 0, 176, NH, 11, '=gPal.Encre', f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
        {f'{Q}_lblGroupeN': lbl('=ThisItem.N', 192, 0, 28, NH, 10, '=gPal.Encre2', Align='=Align.Right', PaddingRight='=0')},
    ]
    xt = f'{Q}_btnRetour.X + {Q}_btnRetour.Width + 20'
    ch = [
        # lieu et titre : bouton retour du gabarit de Scr_Historique, vers l'accueil du module
        {f'{Q}_btnRetour': bouton(72, 72, 'LargeurTexte("Projets", 11, false) + 54', 40, '=Navigate(Scr_Projets, ScreenTransition.None)',
                                  '="Revenir à l\'accueil du module Projets"', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{Q}_imgRetour': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{Q}_lblRetour': lbl('="Projets"', 106, 72, 'LargeurTexte("Projets", 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{Q}_lblTitre': lbl('="Paramètres du module Projets"', xt, 62, 700, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1',
                              Wrap='=false')},
        {f'{Q}_lblSous': lbl('=If(' + LU + ', "Liste « MIHA - Paramètres » · " & CountRows(colParam) & If(CountRows(colParam) > 1, " réglages", " réglage") & '
                             '" du module Projets · " & With({d: ' + DIFF + '}, If(d = 0, "tous à leur valeur par défaut", d = 1, '
                             '"1 diffère de sa valeur par défaut", d & " diffèrent de leur valeur par défaut")), locPrmEtat = "erreur", '
                             '"Liste « MIHA - Paramètres » · lecture impossible", "Liste « MIHA - Paramètres » · lecture en cours…")',
                             xt, 98, 900, 22, 11, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite')},
        {f'{Q}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # groupes (colonne Groupe de la liste, dans l'ordre de ParamGroupes ; « Sans groupe » si vide : aucune ligne n'est cachée)
        {f'{Q}_galGroupes': C('Gallery@2.15.0', {'Items': '=' + GROUPES_FX, 'X': f'={NX}', 'Y': f'={PY}', 'Width': f'={NW}',
                                                 'Height': f'=CountRows(Self.AllItems) * {NH}', 'TemplateSize': f'={NH}', 'TemplatePadding': '=0',
                                                 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': f'={plein}',
                                                 'AccessibleLabel': '="Groupes de réglages"'}, grp_tpl, 'Vertical')},
        # panneau central
        {f'{Q}_rectCentre': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{Q}_galReglages': C('Gallery@2.15.0', {'Items': '=SortByColumns(Filter(colParam, Groupe = locPrmGroupe), "Ordre", SortOrder.Ascending, "Cle", SortOrder.Ascending)',
                                                  'X': f'={GX}', 'Y': f'={GY}', 'Width': f'={GW}', 'Height': f'={GH}', 'TemplateSize': f'={RH}',
                                                  'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                                  'Visible': f'={plein}', 'AccessibleLabel': '="Réglages du groupe " & locPrmGroupe'}, _ligne(), 'Vertical')},
        # états : lecture, erreur de lecture, liste vide
        {f'{Q}_lblEtatT': lbl(f'=If(locPrmEtat = "lecture", "Lecture des réglages…", locPrmEtat = "erreur", "Lecture impossible", "Aucun réglage du module Projets")',
                              GX, 180, GW, 30, 15, '=If(locPrmEtat = "erreur", gPal.Danger, gPal.Encre)', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                              Wrap='=false', Live='=Live.Polite', Visible=f'=!({plein})')},
        {f'{Q}_lblEtatTexte': lbl('=If(locPrmEtat = "lecture", "Liste « MIHA - Paramètres », site masterplan.", locPrmEtat = "erreur", '
                                  '"La liste « MIHA - Paramètres » n\'a pas pu être lue. Aucun réglage n\'est affiché, et aucune valeur n\'est supposée '
                                  'à leur place. Détail : " & locPrmErreur, '
                                  '"La liste a été lue, mais aucune ligne n\'a « Projets » dans sa colonne Module. Vérifiez la liste dans SharePoint.")',
                                  GX, 214, 560, 90, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=f'=!({plein})')},
    ] + lien('Reessayer', GX, 310, 160, 32, '=If(locPrmEtat = "erreur", "Réessayer", "Relire la liste")', f'=Select({Q}_btnCharger)',
             '=If(locPrmEtat = "erreur", "Réessayer la lecture de la liste « MIHA - Paramètres »", "Relire la liste « MIHA - Paramètres »")',
             Visible=f'=locPrmEtat = "erreur" || ({vide})') + [
        # pied du panneau : état de l'édition
        {f'{Q}_rectPiedSep': rect(GX, PIED_Y, GW, 1, '=gPal.Trait', Visible=f'={plein}')},
        {f'{Q}_imgPied': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', GX, PIED_Y + 24, 16, 16, Visible=f'={plein} && !locPrmDroit')},
        {f'{Q}_rectPiedEdit': rect(GX + 4, PIED_Y + 28, 8, 8, '=gPal.Chaud', Visible=f'={plein} && locPrmDroit && {EN_COURS}')},
        {f'{Q}_lblPied': lbl(f'=If(!IsBlank(locPrmMsg), CoupeTexte(locPrmMsg, 10, {PIED3}), '
                             '!locPrmDroit, "Lecture seule : modification réservée aux personnes qui ont le droit d\'écrire dans la liste « MIHA - Paramètres ».", '
                             'locPrmEdit <> 0, "Modification en cours : rien n\'est écrit avant « Enregistrer » ; changer de groupe ou quitter l\'écran l\'abandonne.", '
                             '"« Modifier » sur un réglage : chaque réglage s\'enregistre seul, avec son historique dans SharePoint.")',
                             f'If(!locPrmDroit || {EN_COURS}, {GX + 24}, {GX})', PIED_Y + 4, f'If(!locPrmDroit || {EN_COURS}, {GW - 24}, {GW})', 56, 10,
                             '=If(!IsBlank(locPrmMsg), If(locPrmMsgErr, gPal.Danger, gPal.Encre), locPrmEdit <> 0, gPal.Encre, gPal.Encre2)',
                             Live='=Live.Polite', Tooltip='=locPrmMsg', Visible=f'={plein}')},
        # colonne « Qui, où, quand »
        {f'{Q}_rectDroite': rect(DX, PY, DW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{Q}_lblQuiT': lbl('="Qui, où, quand"', DX + 18, 154, DW - 36, 30, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
    ]
    for i, (titre, texte, point, y, h) in enumerate(DROITS):
        dx = 14 if point else 0
        ch += [{f'{Q}_rectQuiSep{i}': rect(DX + 18, y - 10, DW - 36, 1, '=gPal.Trait')}]
        ch += [{f'{Q}_rectQuiPoint{i}': rect(DX + 18, y + 5, 8, 8, '=gPal.Chaud')}] if point else []
        ch += [
            {f'{Q}_lblQui{i}': lbl(f'="{titre}"', DX + 18 + dx, y, DW - 36 - dx, 18, 10, '=gPal.Encre2', '=FontWeight.Semibold', PaddingTop='=0',
                                   PaddingBottom='=0')},
            {f'{Q}_lblQuiTexte{i}': lbl('=' + texte, DX + 18, y + 18, DW - 36, h, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0')},
        ]
    # dernière lecture et « Relire » (repris de A) : relire après une modification faite ailleurs ; caché pendant une saisie (qu'il abandonnerait)
    ch += [{f'{Q}_lblQuiLu': lbl('=If(' + LU + ', "Lue le " & Text(locPrmQuand, "dd/mm/yyyy à hh:mm"), locPrmEtat = "erreur", '
                                 '"Dernière lecture impossible", "Lecture en cours…")', DX + 18, PY + PH - 44, 220, 28, 10, '=gPal.Encre2', Wrap='=false',
                                 Live='=Live.Polite')}]
    ch += lien('Relire', DX + DW - 18 - 60, PY + PH - 44, 60, 28, '="Relire"', f'=Select({Q}_btnCharger)', '="Relire la liste « MIHA - Paramètres »"',
               align='Align.Right', Visible=f'={LU} && locPrmEdit = 0')
    ch += [
        # lecture (ouverture, « Réessayer »)
        {f'{Q}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=CHARGE)},
    ]
    ch = insecables(ch)                             # textes propres à l'écran (en-tête, rail et statut communs inchangés)
    ch += statut(Q, 32, 72) + entete_module(Q, [('"Projets"', '=Navigate(Scr_Projets, ScreenTransition.None)'), ('"Paramètres"', None)]) \
        + rail_module(Q, 'Scr_ProjParam')
    vis = T.ecran_vis('Set(gRail, false)', 'UpdateContext({locPrmEtat: "lecture", locPrmEdit: 0, locPrmSaisie: "", locPrmMsg: ""})',
                      f'Select({Q}_btnCharger)')
    ecran = _voile('Scr_ProjParam', Q, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return miha.emit_screen('Scr_ProjParam', ecran)


def nouveaux():
    return [('Scr_Projets', scr_projets()), ('Scr_ProjParam', scr_projparam())]
