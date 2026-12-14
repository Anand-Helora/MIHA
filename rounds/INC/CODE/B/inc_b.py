"""MIHA, Sécurité incendie, lot INC-1, table B : Scr_IncAccueil (ina_), Scr_IncEtage (ine_), Scr_IncTournee (int_).

Lecture seule (DECISIONS M.1) : aucun Patch vers une source, aucun Remove, aucun SubmitForm. Les seules lectures sont celles de
HEL-ISE (locaux d'un étage ou des étages d'une tournée, même requête que Scr_Etage : Title commence par SITE/BLOC/ETAGE/) ;
les extincteurs viennent de colIncExt, remplie par IncOuvrir() (table A, contrat SPEC_INC1 §3).
Cible : maquette/inc/project/P5_Accueil, P5_AccueilNonLu, P5_Etage, P5_EtageFiche, P5_Tournee (captures rounds/INC/TR4/captures_P5).
Syntaxe des formules : en-US (séparateur « , »), comme les écrans YAML de l'appli. Tailles : N.3 (13 px -> 10, 15 -> 11, 18 -> 13,
24 -> 18, 11 -> 9). Icônes 16, 20, 32, 48 (128 pour les illustrations des tuiles).
Usage : python3 -B rounds/INC/CODE/B/inc_b.py  -> rounds/INC/CODE/B/sortie/*.yaml, nombre de contrôles et points par écran.
Importé par rounds/T25/CODE/t25_assemble.py (voir PATCH.md) : ECRANS = {nom: fonction}, chaque fonction rend le YAML de l'écran."""
import json
import re
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..', '..'))
_ENV = os.path.join(RACINE, 'rounds', 'ENV', 'CODE')
if _ENV not in sys.path:
    sys.path.insert(0, _ENV)
import env_tdb as E  # noqa: E402
from env_tdb import miha, T, B23, lbl, img, rect, bouton, statut, txt  # noqa: E402

SV, AP = miha.SURVOL, miha.APPUI
W, H = 1366, 768
CLE = 'gNav.Site & "/" & gInc.Bloc & "/" & gInc.Etage'          # titre de la BU de l'étage choisi (colIncExt.Bu)
CLEB = 'gNav.Site & "/" & gInc.Bloc & "/"'                       # début des titres des BU du bloc
LU = 'gInc.Etat = "lu"'
ERR = 'gInc.Etat = "erreur"'

# ---------------------------------------------------------------- icônes (tracés de maquette/inc/icones/*.svg, grille 24 : trait, accent)
ICO = {
    'local': ('M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
    'rf': ('M12 3.5l7.5 2.75v5.5c0 4.6-3.2 7.6-7.5 8.75-4.3-1.15-7.5-4.15-7.5-8.75v-5.5z',
           'M12 16.4c-1.7 0-2.8-1.1-2.8-2.5 0-1.6 1.2-2.4 1.6-4 .9.8 1.3 1.6 1.3 2.5.6-.4.9-1 1-1.8 1.1.9 1.9 2.1 1.9 3.3 0 1.4-1.2 2.5-3 2.5z'),
    'produits': ('M12 2.6l9.4 9.4-9.4 9.4L2.6 12z', 'M10.6 8h2.8M11.1 8v3.1L8.9 15.4h6.2L12.9 11.1V8'),
    'rx': ('M13.80 15.12L16.60 19.97A9.2 9.2 0 0 1 7.40 19.97L10.20 15.12A3.6 3.6 0 0 0 13.80 15.12zM8.40 12.00L2.80 12.00A9.2 9.2 0 0 1 '
           '7.40 4.03L10.20 8.88A3.6 3.6 0 0 0 8.40 12.00zM13.80 8.88L16.60 4.03A9.2 9.2 0 0 1 21.20 12.00L15.60 12.00A3.6 3.6 0 0 0 13.80 8.88z',
           'M10.6 12a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0 -2.8 0'),
    'filtre': ('M3.5 5h17l-6.5 8v6l-4 2v-8z', ''),
    'etage': ('M12 3.5l8.5 4.2L12 12 3.5 7.7zM3.5 16.3L12 20.5l8.5-4.2', 'M3.5 12L12 16.3l8.5-4.3'),
    'tournee': ('M6.5 4.5h11A1.5 1.5 0 0 1 19 6v14a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 5 20V6a1.5 1.5 0 0 1 1.5-1.5zM9 4.5V3h6v1.5M13.4 10.5h3M13.4 15.9h3',
                'M8 10.2l1.3 1.3 2.4-2.6M8 15.6l1.3 1.3 2.4-2.6'),
    'extincteur': ('M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'),
    'benor': ('M6.4 9.4a5.6 5.6 0 1 0 11.2 0a5.6 5.6 0 1 0 -11.2 0M9.2 14.4L7.8 21l4.2-2.4 4.2 2.4-1.4-6.6', 'M9.7 9.5l1.6 1.6 3-3.1'),
    'cartouche': ('M9.2 21V10.4a2.8 2.8 0 0 1 5.6 0V21zM10.6 7.6V4h2.8v3.6M9.6 3h4.8', 'M9.2 14h5.6'),
    'date': ('M4 6h16v14H4zM4 10h16M8 4v4M16 4v4', 'M14.5 14.5h2v2h-2z'),
    'photo': ('M4.6 6.5h14.8a1.6 1.6 0 0 1 1.6 1.6v10.3a1.6 1.6 0 0 1-1.6 1.6H4.6A1.6 1.6 0 0 1 3 18.4V8.1a1.6 1.6 0 0 1 1.6-1.6zM8.4 6.5l1.5-2.6h4.2l1.5 2.6',
              'M8.6 13a3.4 3.4 0 1 0 6.8 0a3.4 3.4 0 1 0 -6.8 0'),
    'lien': ('M14 4h6v6M20 4l-9 9M18 14v6H4V6h6', ''),
    'info': ('M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8v.5', ''),
    'alerte': ('M12 4 3 20h18zM12 10v4M12 17v.5', ''),
    'cadenas': ('M7.5 11V8.5a4.5 4.5 0 0 1 9 0V11M5.5 11h13v9.5h-13z', 'M12 14.5V17'),
    'mousse': ('M4 14.4a4.6 4.6 0 1 0 9.2 0a4.6 4.6 0 1 0 -9.2 0M12.4 9a3.4 3.4 0 1 0 6.8 0a3.4 3.4 0 1 0 -6.8 0M14.4 17.4a2.4 2.4 0 1 0 4.8 0'
               'a2.4 2.4 0 1 0 -4.8 0M6.4 5.8a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0 -3.2 0', ''),
    'co2': ('M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9M9.6 4.6L12 6.6l2.4-2M9.6 19.4l2.4-2 2.4 2', ''),
    'poudre': (''.join(f'M{x - .8:g} {y}a0.8 0.8 0 1 0 1.6 0a0.8 0.8 0 1 0 -1.6 0' for x, y in
                       ((7, 7.5), (12, 5.5), (17, 7.5), (9.5, 11.5), (14.5, 11.5), (7, 15.5), (12, 17.5), (17, 15.5), (12, 11.5))), ''),
    'inconnu': ('M7 4h10a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3zM9.6 9.4a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2-2.4 3.6M12 16.9v.1', ''),
    'expire': ('M7 3h10M7 21h10M8.2 3v2.6c0 2.2 3.8 4.3 3.8 6.4s-3.8 4.2-3.8 6.4V21M15.8 3v2.6c0 2.2-3.8 4.3-3.8 6.4s3.8 4.2 3.8 6.4V21M10 18.6h4', ''),
    'sources': ('M4 19.5V4.5A1.5 1.5 0 0 1 5.5 3H19v15H5.5A1.5 1.5 0 0 0 4 19.5zM4 19.5A1.5 1.5 0 0 0 5.5 21H19v-3', 'M8 7.5h7M8 11h5'),
    'liste': ('M8.5 6h11.5M8.5 12h11.5M8.5 18h11.5', 'M3.8 6a0.7 0.7 0 1 0 1.4 0a0.7 0.7 0 1 0 -1.4 0M3.8 12a0.7 0.7 0 1 0 1.4 0a0.7 0.7 0 1 0 -1.4 0'
              'M3.8 18a0.7 0.7 0 1 0 1.4 0a0.7 0.7 0 1 0 -1.4 0'),
    'imprimer': ('M7 9V3.75h10V9M7 17H4.5V9h15v8H17M7 13.5h10v6.75H7z', 'M9.5 16.75h5'),
    'suivant': ('M9 6l6 6-6 6', ''),
}
# symboles ?, X, V (maquette/inc/gen_inc4.py SYM ; trait 2,4 sur 24, contrat §3) pour les dessins composés ; seuls, IncSym (table A)
SYM = {'V': 'M5.5 12.6l4.2 4.2L18.5 7.5', 'X': 'M7 7l10 10M17 7L7 17', '?': 'M8.8 8.4a3.3 3.3 0 0 1 6.4 1.1c0 2.3-3.2 2.6-3.2 4.9M12 18.4v.2'}
SYMA = "fill='none' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'"


def fx(s):
    """Chaîne Power Fx."""
    return '"' + s.replace('"', '""') + '"'


def ico(nom, trait='gPal.HxEncre2', accent=None):
    """Data URI d'une icône bicolore (expression Power Fx, couleurs lues à l'exécution)."""
    d, a = ICO[nom]
    acc = accent or trait
    corps = (f"<path d='{d}' stroke='\" & {trait} & \"'/>" + (f"<path d='{a}' stroke='\" & {acc} & \"'/>" if a else ''))
    return ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' '
            f'stroke-width=\'1.5\' stroke-linecap=\'round\' stroke-linejoin=\'round\'>{corps}</svg>")')


def pl(n, un, plusieurs=None):
    return f'{n} & If({n} > 1, " {plusieurs or un + "s"}", " {un}")'


def lien(nom, texte, x, y, w, action, etiquette, vis='=true', h=36, prim=False, actif='true'):
    """Bouton à bord (étiquette cliquable, comme les filtres de l'Environnement) : un seul contrôle, survol translucide."""
    return {nom: lbl(texte, x, y, w, h, 10, f'=If({actif}, {"gPal.SurAccent" if prim else "gPal.Encre"}, gPal.Encre2)', '=FontWeight.Semibold' if prim else None,
                     Align='=Align.Center', PaddingRight='=0', Fill=f'=If({actif}, {"gPal.AccentTexte" if prim else "gPal.Transparent"}, gPal.Inactif)',
                     BorderColor=f'=If({actif}, {"gPal.AccentTexte" if prim else "gPal.Bouton"}, gPal.Inactif)', BorderThickness='=1',
                     HoverFill=SV, PressedFill=AP, TabIndex='=0', OnSelect=action, Tooltip=etiquette, Visible=vis,
                     DisplayMode=f'=If({actif}, DisplayMode.Edit, DisplayMode.Disabled)', DisabledColor='=gPal.Encre2', DisabledFill='=gPal.Inactif',
                     Wrap='=false')}


# ---------------------------------------------------------------- pièces communes
def bande(P, fait, tech, alerte='false'):
    """Bande d'état sous l'en-tête (maquette : bande) : fait en gras, détail, « Lecture seule : MIHA consulte, n'écrit rien »."""
    return [
        {f'{P}_rectBande': rect(56, 56, 1310, 30, '=gPal.Surface', BorderColor=f'=If({alerte}, gPal.Bouton, gPal.Trait)', BorderThickness='=1')},
        {f'{P}_imgBande': img(f'=If({alerte}, {ico("alerte", "gPal.HxEncre")}, {ico("liste", "gPal.HxEncre2")})', 72, 63, 16, 16)},
        {f'{P}_lblBandeF': txt(fait, 96, 56, 'Min(700, LargeurTexte(Self.Text, 9, true) + 8)', 30, 9, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                              PaddingRight='=0')},
        {f'{P}_lblBandeT': txt(tech, f'{P}_lblBandeF.X + {P}_lblBandeF.Width', 56, f'1078 - {P}_lblBandeF.X - {P}_lblBandeF.Width', 30, 9, '=gPal.Encre2', Wrap='=false',
                              PaddingRight='=0')},
        # audit INC-1 (13/12) : comme la bande de la table A (inc_a.bande) ; l'image SVG de 230 px coupait « n'écrit rien »
        {f'{P}_imgLecture': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', 1086, 63, 16, 16)},
        {f'{P}_lblLecture': txt('="" & If(gIncEcrit, "Compte désigné : modification et ajout", "Lecture seule : modification réservée")', 1106, 56, 244, 30, 9, '=gPal.Encre', Wrap='=false',
                                Align='=Align.Right', PaddingRight='=0')},
    ]


def titre(P, texte, sous, icone_fx, droite=None):
    """h1 de la maquette : pastille 32 (icône 20), titre (24 px -> Size 18), sous-titre (13 px -> Size 10)."""
    ch = [
        {f'{P}_imgPastille': img(icone_fx, 72, 94, 32, 32, Fill='=gPal.Selection', PaddingTop='=6', PaddingBottom='=6', PaddingLeft='=6', PaddingRight='=6')},
        {f'{P}_lblTitre': lbl(texte, 116, 92, 'LargeurTexte(Self.Text, 18, true) + 8', 36, 18, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1',
                              Wrap='=false', TabIndex='=-1')},
        {f'{P}_lblSous': txt(sous, f'{P}_lblTitre.X + {P}_lblTitre.Width + 6', 98, f'{1350 if droite is None else 1180} - {P}_lblTitre.X - {P}_lblTitre.Width', 28, 10,
                             '=gPal.Encre2', Wrap='=false')},
    ]
    if droite:
        ch.append({f'{P}_lblDroite': txt(droite, 1190, 98, 160, 28, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false')})
    return ch


ALLER_INC = ('If(gNav.Metier = "incendie" && IsBlank(c.Bloc), Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0})); Set(gMsg, ""); '
             'Navigate(Scr_IncCoupe, ScreenTransition.None), gNav.Metier = "incendie", '
             'Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: c.Bloc, Etage: c.Etage, Local: If(IsBlank(c.Local), 0, IfError(Value(c.Local, "en-US"), 0)), Fiche: 0})); '
             '{ICI}, ' + E.ALLER_FIN[3:])


def entete(P, fil, ici='Navigate(Scr_IncEtage, ScreenTransition.None)'):
    """En-tête commun (miha_t12.entete) : emblème du métier incendie ; la recherche « Aller à » reste dans la Sécurité incendie
    (code de site -> coupe incendie, code d'étage ou de local -> étage incendie), comme l'Environnement le fait (env_tdb.aller_env)."""
    ch = T.entete(P, fil)
    n = 0
    for nom, c in B23.T20._tous(ch):
        pr = c['Properties']
        if nom == f'{P}_imgMetier':
            pr['Image'] = '=IcoMetier("incendie", "extincteur", "#FFFFFF", gPal.HxChaudSurMarque)'
            n += 1
        elif nom == f'{P}_txtAller':
            pr['DelayOutput'] = '=true'      # contrôleur complet P06 ; comme miha.entete
            v = pr['OnChange']
            assert v.count(E.ALLER_FIN) == 1, nom
            pr['OnChange'] = v.replace(E.ALLER_FIN, ALLER_INC.replace('{ICI}', ici))
            n += 1
        elif nom == f'{P}_btnRes':
            v = pr['OnSelect']
            assert v.startswith('=With({r: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site'), nom
            inc = ('With({rr: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site && Statut.Value = "Actif")}, Set(gMsg, ""); Clear(colRech); '
                   f'Reset({P}_txtAller); Set(gNav, Patch(gNav, {{Pole: sx.Pôle.Value, Site: rr.Site, SiteId: sx.ID, Bloc: rr.Bloc, Etage: rr.Etage, Local: ""}})); '
                   'If(IsBlank(rr.Bloc), Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0})); Navigate(Scr_IncCoupe, ScreenTransition.None), '
                   f'Set(gInc, Patch(gInc, {{Bloc: rr.Bloc, Etage: rr.Etage, Local: 0, Fiche: 0}})); {ici}))')
            pr['OnSelect'] = f'=If(gNav.Metier = "incendie", {inc}, {v[1:]})'
            n += 1
    assert n == 3, (P, n)
    return ch


def rail(P, ici_accueil=False):
    """Rail commun en mode « coupe » (miha_t12, comme Scr_IncCoupe de A, arbitrage 7) : un autre métier ouvre la coupe du même site,
    ou le choix du pôle quand aucun site n'est choisi (accueil ouvert depuis le rail) ; « Sécurité incendie », métier actuel, ramène
    à l'accueil du module (sur l'accueil : rien)."""
    r = T.rail(P, 'true', 'coupe')
    rem = [('IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""), ',
            'IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None), ')]
    if not ici_accueil:
        rem.append(('ThisItem.Cle = gNav.Metier, false, ', 'ThisItem.Cle = gNav.Metier, Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None), '))
    for a, b in rem:
        n = 0
        for nom, c in B23.T20._tous(r):
            v = c['Properties'].get('OnSelect', '')
            if a in v:
                c['Properties']['OnSelect'] = v.replace(a, b)
                n += 1
        assert n == 2, (a, n)
    return r


ACCES = "'Helora - Accès applis'"
# droit d'écrire (lot INC-2) : une fois par session ; liste « Helora - Accès applis », Application MIHA, Droit Écriture, Module Extincteurs
DROIT = (f'If(IsBlank(gIncEcrit) || Coalesce(gIncEcritC, "") <> Coalesce(gIncCouche, "ext"), Set(gIncEcritC, Coalesce(gIncCouche, "ext")); '
         f'Set(gIncEcrit, IfError(With({{a: LookUp({ACCES}, Title = Lower(User().Email))}}, '
         '!IsBlank(a.ID) && a.Active && "MIHA" in a.Application.Value && a.Droit.Value = "Écriture" && '
         'If(gIncCouche = "hyd", "hydrants", "extincteurs") in Lower(Coalesce(a.Module, ""))), false)))')


def ecran(nom, P, corps, fil, prep, ici=None):
    prep = DROIT + '; ' + prep
    ch = B23.T20.insecables(corps)
    ch += statut(P, 32, 92) + entete(P, fil, ici or 'Navigate(Scr_IncEtage, ScreenTransition.None)') + rail(P, nom == 'Scr_IncAccueil')
    vis = T.ecran_vis('Set(gRail, false)', 'Set(gNav, Patch(gNav, {Metier: "incendie"}))', prep)
    e = B23.T20._voile(nom, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return miha.emit_screen(nom, e)


FIL_INC = ('"Sécurité incendie"', '=Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None)')
FIL_EXT = ('"Extincteurs"', '=Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)')
FIL_POLE = (miha.POLE_NOM, '=Set(gMsg, ""); Navigate(Scr_Site, ScreenTransition.None)')
FIL_SITE = ('gNav.Site', '=Set(gMsg, ""); Navigate(Scr_IncCoupe, ScreenTransition.None)')
CHARGER = 'IncOuvrir()'      # arbitrage 8 : lecture de A, relue après LocRelireMinutes

# ================================================================ Scr_IncAccueil
LECT = 'IncHeure(gInc.Lu)'      # arbitrage 3 : « 12/12/2026 à 13 h 10 » par IncHeure de A, jamais Text(x, "mm") seul
SITES_EXT = 'Distinct(colIncExt, First(Split(Bu, "/")).Value)'


def tuile(P, i, cle, titre_txt, etat=None):
    x = 72 + i * 322
    ch = [
        {f'{P}_rectT{i}': rect(x, 140, 310, 404, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        # illustration animée une seule fois (IncPicto, table A ; icônes 128 px, hors échelle 16-48 : CONTROLE_P5, « illustrations »)
        {f'{P}_imgT{i}': img(f'=IncPicto("{cle}", gSombre)', x + 1, 141, 308, 183, Fill='=gPal.Fond', PaddingTop='=28', PaddingBottom='=27',
                             PaddingLeft='=90', PaddingRight='=90')},
        {f'{P}_lblT{i}': txt('=' + fx(titre_txt), x + 18, 340, 274, 26, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false')},
    ]
    if etat:
        texte, vis = etat
        ch += [{f'{P}_lblEtat{i}': txt(texte, x + 18, 372, f'LargeurTexte(Self.Text, 10, false) + 40', 24, 10, '=gPal.Encre2', PaddingLeft='=30',
                                       BorderColor='=gPal.Bouton', BorderThickness='=1', Visible=vis, Wrap='=false')},
               {f'{P}_imgEtat{i}': img('=' + ico('info'), x + 26, 376, 16, 16, Visible=vis)}]
    return ch


def accueil():
    P = 'ina'
    x0 = 72
    nd = 'CountRows(Filter(colIncExt, Nature = "?"))'
    ne = 'CountRows(Filter(colIncExt, Nature = "?" && Essai))'
    nx = 'CountRows(Filter(colIncExt, Nature = "X"))'
    nv = 'CountRows(Filter(colIncExt, Nature = "V"))'
    sites = f'With({{s: {SITES_EXT}}}, If(CountRows(s) = 1, "à " & First(s).Value & " seulement", "dans " & CountRows(s) & " sites"))'
    l1 = (f'=If({LU}, If(IsEmpty(colIncExt), "Aucune fiche dans la liste lue", {pl("CountRows(colIncExt)", "fiche")} & ", " & {sites}) & " ; ailleurs, état inconnu", '
          f'{ERR}, "La liste des extincteurs n\'a pas pu être lue.", "Lecture de la liste des extincteurs…")')
    vis_lu = f'={LU} && !IsEmpty(colIncExt)'
    ldis = (f'=With({{d: {nd}, e: {ne}}}, If(d = 0, "aucun disparu", {pl("d", "disparu")} & If(e > 0, ", dont " & e & " d\'essai", "")))')
    lx = f'=With({{n: {nx}}}, If(n = 0, "aucun en défaut", n & " en défaut"))'
    lv = f'=With({{n: {nv}}}, If(n = 0, "aucune fiche Ok", n & " Ok"))'
    # relecture INC-1, constat 10 : fond et bord sur un rectangle posé avant l'image ; l'image n'a plus de bordure (pas de DisabledBorderColor
    # ajouté par la passe finale, propriété jamais employée sur une Image dans l'appli)
    case = lambda nom, k, coul_fond, coul_trait, coul_sym, x, y, vis: [
        {nom.replace('_img', '_rect'): rect(x, y, 22, 20, coul_fond, BorderColor=coul_trait, BorderThickness='=1', Visible=vis)},
        {nom: img(f'=IncSym("{k}", {coul_sym}, 16)', x, y, 22, 20, PaddingTop='=2', PaddingBottom='=2', PaddingLeft='=3', PaddingRight='=3', Visible=vis)}]
    aller = ('=If(' + ERR + ', IncOuvrir(), '
             'Set(gIncCouche, "ext"); Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None))')
    t0 = tuile(P, 0, 'extincteur', 'Extincteurs', (f'=If({ERR}, "non lus", "lecture en cours")', f'=!({LU})')) + [
        {f'{P}_lblE1': txt(l1, x0 + 18, f'If({LU}, 372, 404)', 274, f'If({LU}, 40, 22)', 10, f'=If({LU}, gPal.Encre, gPal.Encre2)', VerticalAlign='=VerticalAlign.Top')},
        *case(f'{P}_imgED', '?', f'=If({nd} > 0, gPal.ChaudTexte, gPal.Transparent)', '=gPal.Fond', 'gPal.HxSurAccent', x0 + 18, 418, f'={LU} && {nd} > 0'),
        {f'{P}_lblED': txt(ldis, x0 + 45, 418, 245, 20, 10, '=gPal.Encre', Visible=vis_lu, Wrap='=false')},
        *case(f'{P}_imgEX', 'X', '=gPal.Selection', '=gPal.Focus', 'gPal.HxEncre', x0 + 18, 444, f'={LU} && {nx} > 0'),
        {f'{P}_lblEX': txt(lx, x0 + 45, 444, f'LargeurTexte(Self.Text, 10, false) + 10', 20, 10, '=gPal.Encre', Visible=vis_lu, Wrap='=false',
                           PaddingRight='=0')},
        *case(f'{P}_imgEV', 'V', '=gPal.Selection', '=gPal.Focus', 'gPal.HxEncre2', f'{P}_lblEX.X + {P}_lblEX.Width + 12', 444, f'={LU} && {nv} > 0'),
        {f'{P}_lblEV': txt(lv, f'{P}_imgEV.X + 27', 444, 120, 20, 10, '=gPal.Encre2', Visible=vis_lu, Wrap='=false')},
        {f'{P}_lblE3': txt(f'=If({LU}, "Par pôle, puis par site", {ERR}, "Un chiffre absent n\'est pas « aucune fiche ».", "")', x0 + 18, f'If({LU}, 472, 430)', 274, 40, 10,
                           '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblCta0': txt(f'=If({ERR}, "Réessayer", "Choisir un pôle")', x0 + 18, 506, 'LargeurTexte(Self.Text, 10, true) + 8', 26, 10, '=gPal.AccentTexte',
                             '=FontWeight.Semibold', Visible=f'={LU} || {ERR}', Wrap='=false', PaddingRight='=0')},
        {f'{P}_imgCta0': img('=' + ico('suivant', 'gPal.HxAccentTexte'), f'{P}_lblCta0.X + {P}_lblCta0.Width + 2', 511, 16, 16, Visible=f'={LU} || {ERR}')},
        # 13/12 (Anand) : toute la vignette est cliquable, pas seulement « Choisir un pôle » ; posée en dernier, au premier plan, survol translucide
        {f'{P}_btnCta0': bouton(x0, 140, 310, 404, aller,
                                f'=If({ERR}, "Extincteurs non lus : la lecture de la liste a échoué. Réessayer la lecture", "Extincteurs, " & {l1[1:]} & ". '
                                'Choisir un pôle, puis un site")', Visible=f'={LU} || {ERR}')},
    ]
    # tuiles sans lien (lot suivant, aucune donnée réelle, section à venir) : une galerie horizontale de 3 modèles identiques,
    # pour rester sous le seuil de contrôles de premier niveau de Studio (contrôleur complet, P03 : 84)
    statiques = ('=Table({Cle: "plan", Titre: "Plans d\'évacuation", Etat: "lot suivant", Texte: "Dossiers Évacuation constatés le 12/12/2026, hors MIHA : '
                 'CHN, CHW, Pôle 5 (Péronnes, Régie) ; CHJ : dossier sans plan. MIHA les listera au lot suivant.", Bas: "Pas encore dans MIHA"}, '
                 '{Cle: "", Titre: "", Etat: "", Texte: "", Bas: ""}, '   # place de la tuile Hydrants (lot HYD-1), dessinée à part
                 '{Cle: "detecteur", Titre: "Détection incendie", Etat: "section à venir", Texte: "Détecteurs de fumée et centrales incendie : un chantier à part, '
                 'pas encore ouvert.", Bas: "Pas encore créée"})')
    tpl = [
        {f'{P}_rectS': rect(0, 0, 310, 404, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible='=!IsBlank(ThisItem.Cle)')},
        {f'{P}_imgS': img('=IncPicto(ThisItem.Cle, gSombre)', 1, 1, 308, 183, Fill='=gPal.Fond', PaddingTop='=28', PaddingBottom='=27', PaddingLeft='=90',
                          PaddingRight='=90', Visible='=!IsBlank(ThisItem.Cle)')},
        {f'{P}_lblS': lbl('=ThisItem.Titre', 18, 200, 274, 26, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', TabIndex='=-1')},
        {f'{P}_lblSEtat': lbl('=ThisItem.Etat', 18, 232, 'LargeurTexte(ThisItem.Etat, 10, false) + 40', 24, 10, '=gPal.Encre2', PaddingLeft='=30',
                              BorderColor='=gPal.Bouton', BorderThickness='=1', Wrap='=false', TabIndex='=-1', Visible='=!IsBlank(ThisItem.Cle)')},
        {f'{P}_imgSEtat': img('=' + ico('info'), 26, 236, 16, 16, Visible='=!IsBlank(ThisItem.Cle)')},
        {f'{P}_lblSTx': lbl('=ThisItem.Texte', 18, 264, 274, 92, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', TabIndex='=-1')},
        {f'{P}_lblSBas': lbl('=ThisItem.Bas', 18, 366, 274, 26, 10, '=gPal.Encre2', TabIndex='=-1')},
    ]
    t1 = [B23.gal(f'{P}_galTuiles', statiques, 394, 140, 966, 404, 322, tpl, horiz=True,
                  AccessibleLabel='="Plans d\'évacuation, détection incendie : pas encore consultables dans MIHA"')]
    # tuile Hydrants (lot HYD-1) : résumé court (HydResume) ; un clic ouvre la couche hydrants (gIncCouche = "hyd")
    x2 = 72 + 2 * 322
    hl = 'gHydSyn.Etat = "lu"'
    he = 'gHydSyn.Etat = "erreur"'
    hsit = 'If(gHydSyn.NbSites = 1, "à " & gHydSyn.Sites & " seulement", "dans " & gHydSyn.NbSites & " sites")'
    h1 = (f'=If({hl}, If(gHydSyn.Tot = 0, "Aucune fiche dans la liste lue", {pl("gHydSyn.Tot", "fiche")} & ", " & {hsit}) & " ; ailleurs, état inconnu", '
          f'{he}, "La liste des hydrants n\'a pas pu être lue.", "Lecture de la liste des hydrants…")')
    hvis = f'={hl} && gHydSyn.Tot > 0'
    hold = ('=If(' + he + ', HydResume(), Set(gIncCouche, "hyd"); Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); '
            'Navigate(Scr_Pole, ScreenTransition.None))')
    t2 = tuile(P, 2, 'hydrant', 'Hydrants', (f'=If({he}, "non lus", "lecture en cours")', f'=!({hl})')) + [
        {f'{P}_lblH1': txt(h1, x2 + 18, f'If({hl}, 372, 404)', 274, f'If({hl}, 40, 22)', 10, f'=If({hl}, gPal.Encre, gPal.Encre2)', VerticalAlign='=VerticalAlign.Top')},
        *case(f'{P}_imgHD', '?', '=If(gHydSyn.Dis > 0, gPal.ChaudTexte, gPal.Transparent)', '=gPal.Fond', 'gPal.HxSurAccent', x2 + 18, 418, f'={hl} && gHydSyn.Dis > 0'),
        {f'{P}_lblHX': txt('=If(gHydSyn.Dis > 0, ' + pl('gHydSyn.Dis', 'disparu') + ' & " · ", "") & If(gHydSyn.Def = 0, "aucun en défaut", gHydSyn.Def & " en défaut") & '
                           '" · " & If(gHydSyn.Ok = 0, "aucun Ok", gHydSyn.Ok & " Ok")', f'If(gHydSyn.Dis > 0, {x2 + 45}, {x2 + 18})', 418, 270, 20, 10, '=gPal.Encre',
                           Visible=hvis, Wrap='=false')},
        {f'{P}_lblH2': txt('=If(gHydSyn.Ess > 0, If(gHydSyn.Ess = gHydSyn.Tot, If(gHydSyn.Tot = 1, "fiche d\'essai", "toutes d\'essai"), "dont " & gHydSyn.Ess & " d\'essai") & " · ", "") & '
                           'If(gHydSyn.Ext = 0, "aucun hydrant extérieur", ' + pl('gHydSyn.Ext', 'hydrant extérieur', 'hydrants extérieurs') + ')', x2 + 18, 444, 274, 20, 10,
                           '=gPal.Encre2', Visible=hvis, Wrap='=false')},
        {f'{P}_lblH3': txt(f'=If({hl}, "Dévidoirs par étage ; hydrants extérieurs aux abords du site", {he}, "Un chiffre absent n\'est pas « aucune fiche ».", "")',
                           x2 + 18, f'If({hl}, 472, 430)', 274, 40, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblCta2': txt(f'=If({he}, "Réessayer", "Choisir un pôle")', x2 + 18, 506, 'LargeurTexte(Self.Text, 10, true) + 8', 26, 10, '=gPal.AccentTexte',
                             '=FontWeight.Semibold', Visible=f'={hl} || {he}', Wrap='=false', PaddingRight='=0')},
        {f'{P}_imgCta2': img('=' + ico('suivant', 'gPal.HxAccentTexte'), f'{P}_lblCta2.X + {P}_lblCta2.Width + 2', 511, 16, 16, Visible=f'={hl} || {he}')},
        {f'{P}_btnCta2': bouton(x2, 140, 310, 404, hold,
                                f'=If({he}, "Hydrants non lus : la lecture de la liste a échoué. Réessayer la lecture", "Hydrants, " & {h1[1:]} & ". '
                                'Choisir un pôle, puis un site")', Visible=f'={hl} || {he}')},
    ]
    t3 = []
    # bande Locaux : totaux de la nuit lus par IncCharger de A (colIncBU, gIncBuEtat ; arbitrage 2, jamais colBU) ; constat daté des fiches de test
    rf = ('With({rf: Filter(colIncBU, Coalesce(RF, 0) > 0), le: Max(colIncBU, Calc), '
          'pd: Sum(colIncBU, Coalesce(PdO, 0)), pdr: Sum(colIncBU, Coalesce(PdR, 0)), rx: Sum(colIncBU, Coalesce(RxO, 0)), rxr: Sum(colIncBU, Coalesce(RxR, 0))}, '
          '"Toujours consultables, étage par étage, depuis la coupe d\'un site. " & '
          'If(gIncBuEtat = "lecture", "Lecture des totaux de la nuit…", gIncBuEtat = "partiel", "Totaux de la nuit lus en partie : non montrés.", '
          'gIncBuEtat <> "lu" || IsEmpty(colIncBU) || IsBlank(le) || Year(le) < 2000, "Totaux de la nuit non lus.", '
          '"Totaux de la nuit, calculés le " & IncHeure(le) & " : " & If(IsEmpty(rf), "aucun local RF encodé", '
          'Concat(ForAll(Distinct(rf, Site) As s, {t: s.Value & " : " & Sum(Filter(rf, Site = s.Value), RF) & " locaux RF sur " & '
          + pl('CountRows(Filter(rf, Site = s.Value))', 'étage') + '}), t, " ; ")) & '
          '" ; produits dangereux : " & If(pd = 0, "aucun « Oui »", pd & " « Oui »") & If(pdr = 0, ", aucun renseigné", " sur " & ' + pl('pdr', 'renseigné') + ') & '
          '" ; RX : " & If(rx = 0, "aucun « Oui »", rx & " « Oui »") & If(rxr = 0, ", aucun renseigné", " sur " & ' + pl('rxr', 'renseigné') + ') & ". " & '
          '"Constat du 12/12/2026, non recalculé : les « Oui » produits dangereux et RX, et 2 locaux RF, sont des fiches de test (CHJ/A/N00/001 et 002)."))')
    pastilles = ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'136\' height=\'40\' viewBox=\'0 0 136 40\' fill=\'none\' '
                 'stroke-width=\'1.5\' stroke-linecap=\'round\' stroke-linejoin=\'round\'>" & '
                 + ' & '.join(f'"<rect x=\'{48 * k}\' width=\'40\' height=\'40\' fill=\'" & gPal.HxSelection & "\'/><g transform=\'translate({48 * k + 4} 4) scale(1.3333)\'>'
                              f'<path d=\'{ICO[n][0]}\' stroke=\'" & gPal.HxEncre & "\'/><path d=\'{ICO[n][1]}\' stroke=\'" & gPal.HxChaud & "\'/></g>"'
                              for k, n in enumerate(('rf', 'produits', 'rx'))) + ' & "</svg>")')
    loc = [
        {f'{P}_rectLoc': rect(72, 556, 1276, 92, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_imgLoc': img('=' + pastilles, 92, 582, 136, 40)},
        {f'{P}_lblLocT': txt('="Locaux : degré RF, produits dangereux, RX"', 247, 566, 800, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_lblLocTx': txt('=' + rf, 247, 588, 920, 58, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_imgLocL': img('=' + ico('etage', 'gPal.HxAccentTexte'), 1196, 594, 16, 16)},
        {f'{P}_lblLocL': txt('="Choisir un pôle"', 1218, 588, 120, 28, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_btnLocL': bouton(1188, 586, 152, 32, '=Set(gIncCouche, "ext"); Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)',
                                '="Locaux : degré RF, produits dangereux, RX. Choisir un pôle, puis un site, puis un étage"')},
    ]
    note = [{f'{P}_lblNote': txt('="Les icônes se dessinent à l\'ouverture, font un seul tour de leur mouvement, puis restent sur le dessin complet ; '
                                 '« réduire les animations » du poste les fige d\'emblée."', 72, 662, 1276, 22, 10, '=gPal.Encre2')}]
    fait = f'=If({LU}, If(gIncEcrit, "Sécurité incendie : extincteurs modifiables par ce compte", "Sécurité incendie : en consultation"), {ERR}, "Extincteurs non lus", "Lecture de la liste des extincteurs…")'
    tech = (f'=If({LU}, " · extincteurs lus le " & {LECT}, {ERR}, " · la lecture de la liste a échoué", "") & " · plans constatés le 12/12/2026, hors MIHA"')
    corps = (bande(P, fait, tech, ERR) + titre(P, '="Sécurité incendie"', '="choisissez ce que vous voulez consulter ; le pôle et le site se choisissent ensuite"',
                                                 '=IcoMetier("incendie", "extincteur", gPal.HxEncre, gPal.HxChaud)')
             + t0 + t1 + t2 + t3 + loc + note)
    prep = 'Set(gIncCouche, "ext"); IncOuvrir(); HydResume()'   # HYD-1 : l'accueil lit les extincteurs (couche ext) et le résumé des hydrants ; 13/12 (Anand, lenteur) : pas de voile plein écran, l'accueil et ses icônes restent visibles pendant la lecture
    return ecran('Scr_IncAccueil', P, corps, [('"Sécurité incendie"', None)], prep, 'Navigate(Scr_IncEtage, ScreenTransition.None)')


# ================================================================ lecture des locaux (HEL-ISE)
# Même lecture que Scr_Etage : ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, clé))) avec une clé en variable globale,
# calcul une fois (leçon 7), puis Clear(colTmp). Aucune collection de travail de plus (contrôleur complet, R13b) ; colLocaux de
# Scr_Etage n'est pas touchée. Lecture refaite à chaque ouverture de l'étage (une requête, index Title).
LIRE_ETAGE = f'Set(gIncCle, {CLE} & "/"); ClearCollect(colTmp, Filter(\'HEL-ISE\', StartsWith(Title, gIncCle)))'
# tournée : seulement les locaux qui portent une fiche, une requête par local, par égalité sur Title (indexé).
# StartsWith(Title, <valeur de ForAll>) n'est pas délégable (vérificateur, 14/12/2026) et le bloc A compte 2 401 locaux, au-delà
# de la limite de lignes : une seule lecture par préfixe de bloc serait tronquée. Relevé du 14/12 : 228 des 233 locaux portant
# une fiche ont un Title « BU/nnn » ; les 5 autres n'existent pas dans HEL-ISE (déjà « local absent de HEL-ISE »).
LIRE_BLOC = (f'Set(gIncCleB, {CLEB}); ClearCollect(colTmp, Ungroup(Filter(ForAll(Distinct(Filter(colIncExt, StartsWith(Bu, gIncCleB)), '
             'Bu & "/" & Text(Local, "000")) As k, {T: Filter(\'HEL-ISE\', Title = k.Value)}), !IsEmpty(T)), T))')


# ================================================================ Scr_IncEtage
def resume_svg(p):
    """Résumé des extincteurs d'un local (cases ?, X, V et nombres, maquette resume_html), calculé une fois au chargement.
    p : palette (PalSombre ou PalClair) ; variables du With englobant : d, ne, na, ok, nf, vide."""
    case = lambda x, k, fond, trait, sym: (f'"<rect x=\'" & Nb({x} + 0.5) & "\' y=\'8.5\' width=\'21\' height=\'19\' fill=\'" & {p}.{fond} & "\' stroke=\'" & {p}.{trait} & "\'/>'
                                           f'<path transform=\'translate(" & Nb({x} + 3) & " 10) scale(.6667)\' d=\'{SYM[k]}\' {SYMA} stroke=\'" & {p}.{sym} & "\'/>"')
    texte = lambda x, t, coul, gras=False: (f'"<text x=\'" & Nb({x} + 27) & "\' y=\'22.5\' fill=\'" & {p}.{coul} & "\'{" font-weight=\'600\'" if gras else ""}>" & {t} & "</text>"')
    return ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'210\' height=\'36\' viewBox=\'0 0 210 36\' '
            'font-family=\'Segoe UI, sans-serif\' font-size=\'13.3\'>" & '
            f'If(nf = 0, If(vide, "", "<text x=\'0\' y=\'22.5\' fill=\'" & {p}.HxEncre2 & "\'>—</text>"), "") & '
            f'If(d > 0, {case("0", "?", "HxChaudTexte", "HxFond", "HxSurAccent")} & {texte("0", "d", "HxEncre", True)}, "") & '
            f'If(nx > 0, {case("wd", "X", "HxSelection", "HxFocus", "HxEncre")} & {texte("wd", "tx", "HxEncre")}, "") & '
            f'If(ok > 0, {case("wd + wx", "V", "HxSelection", "HxFocus", "HxEncre2")} & {texte("wd + wx", "ok", "HxEncre2")}, "") & '
            f'If(nf - d - nx - ok > 0, "<text x=\'" & Nb(wd + wx + wv) & "\' y=\'22.5\' fill=\'" & {p}.HxEncre2 & "\'>" & (nf - d - nx - ok) & " sans statut</text>", "") & "</svg>")')


def rec_local(l, num, n, hors):
    """Ligne de colIncLoc pour le local l (enregistrement HEL-ISE, peut être vide si hors) et ses fiches e (variable du With)."""
    nom = (f'If(IsBlank({l}.Title), "absent de HEL-ISE", Coalesce({l}.\'Nom local\', "") & " (local « Existe = " & Coalesce({l}.\'Existe?\', "vide") & " »)")'
           if hors else f'Coalesce({l}.\'Nom local\', "")')
    return ('With({d: CountRows(Filter(e, Nature = "?")), ne: CountRows(Filter(e, Nature = "X" && Expire = "Oui")), '
            'na: CountRows(Filter(e, Nature = "X" && Expire <> "Oui")), ok: CountRows(Filter(e, Nature = "V")), nf: CountRows(e)}, '
            'With({nx: ne + na}, With({tx: If(nx = 0, "", ne = nx, ' + pl('nx', 'expiré') + ', ne > 0, nx & ", dont " & ' + pl('ne', 'expiré') + ', nx & " en défaut")}, '
            'With({wd: If(d > 0, 39 + LargeurTexte(Text(d), 10, true), 0), wx: If(nx > 0, 39 + LargeurTexte(tx, 10, false), 0), '
            'wv: If(ok > 0, 39 + LargeurTexte(Text(ok), 10, false), 0)}, '
            f'{{Num: {num}, N: {n}, Nom: {nom}, Code: Coalesce({l}.Title, k & "/" & {num}), RF: {l}.\'Degré de protection incendie\'.Value, '
            f'PD: {l}.\'Produit Dangereux?\'.Value, RX: {l}.\'RX?\'.Value, '
            f'Test: {"false" if hors else "Lower(Trim(Coalesce(" + l + ".\'Nom local\', \"\"))) = \"test\""}, SansBu: {"false" if hors else "IsBlank(" + l + ".BU)"}, '
            f'Hors: {"true" if hors else "false"}, D: d, NE: ne, NA: na, OK: ok, NF: nf, '
            f'Resume: tx, SvgS: {resume_svg("PalSombre")}, SvgC: {resume_svg("PalClair")}}}))))')


CALC_LOC = ('With({k: ' + CLE + ', f: Filter(colIncExt, Bu = ' + CLE + ')}, With({vide: IsEmpty(f), '
            'ls: ForAll(colTmp As l, {L: l, Num: Last(Split(l.Title, "/")).Value})}, '
            'With({ex: ForAll(Filter(ls, L.\'Existe?\' = "Oui") As x, With({n: IfError(Value(x.Num, "en-US"), -1)}, With({e: Filter(f, Local = n)}, '
            + rec_local('x.L', 'x.Num', 'n', False) + ')))}, '
            'ClearCollect(colIncLoc, ex); '
            'Collect(colIncLoc, ForAll(Filter(Distinct(f, Local) As dd, !(dd.Value in ex.N)) As h, '
            'With({x: LookUp(ls, IfError(Value(Num, "en-US"), -1) = h.Value), e: Filter(f, Local = h.Value)}, '
            + rec_local('x.L', 'Coalesce(x.Num, Text(h.Value, "000"))', 'h.Value', True) + '))))))')


def lignes(filtre):
    """Locaux montrés par la galerie pour un filtre ; les fiches de test sont nommées sous la liste, sauf si elles ont un extincteur."""
    t = (f'Switch({filtre}, "ext", Filter(colIncLoc, NF > 0), "dis", Filter(colIncLoc, D > 0), "rf", Filter(colIncLoc, !Hors && !IsBlank(RF) && (!Test || NF > 0)), '
         'Filter(colIncLoc, !Hors && (!Test || NF > 0)))')
    return (f'If({filtre} in ["ext", "dis"], SortByColumns({t}, "D", SortOrder.Descending, "NE", SortOrder.Descending, "N", SortOrder.Ascending), '
            f'SortByColumns({t}, "N", SortOrder.Ascending))')


LISTE = lignes('locFiltre')
LOC = 'LookUp(colIncLoc, N = gInc.Local)'
FICHES = f'Filter(colIncExt, Bu = {CLE} && Local = gInc.Local)'
FICHE = 'LookUp(colIncExt, Id = gInc.Fiche)'
MODEF = f'(gInc.Fiche > 0 && !IsBlank({FICHE}.Id))'
OK_E = '(gInc.Etat = "lu" && IsBlank(locErrLoc) && !IsBlank(gInc.Etage))'
CHOIX = (f'With({{liste: {LISTE}}}, If(Coalesce(gInc.Local, 0) = 0 || !(gInc.Local in liste.N), Set(gInc, Patch(gInc, {{Local: Coalesce(First(liste).N, 0), Fiche: 0}})))); '
         f'If(gInc.Fiche > 0 && IsBlank(LookUp({FICHES}, Id = gInc.Fiche).Id), Set(gInc, Patch(gInc, {{Fiche: 0}})))')
# local choisi : gInc.Local posé par l'appelant (contrat ; 0 = aucun, première ligne choisie) : arbitrage 5
PREP_E = (f'{CHARGER}; UpdateContext({{locErrLoc: ""}}); '
          'If(!IsBlank(gInc.Etage), Set(gNav, Patch(gNav, {Bloc: gInc.Bloc, Etage: gInc.Etage, Local: ""})); '
          f'If(gIncRetour && !IsEmpty(colTmp), Set(gIncRetour, false); {CALC_LOC}, '
          f'Set(gIncRetour, false); IfError({LIRE_ETAGE}; {CALC_LOC}; UpdateContext({{locLuLoc: Now()}}), Clear(colTmp); Clear(colIncLoc); '
          'UpdateContext({locErrLoc: "Les locaux de l\'étage n\'ont pas pu être lus dans HEL-ISE. Détail : " & FirstError.Message})))); '
          'UpdateContext({locFiltre: If(gInc.Filtre = "dis" && !IsEmpty(Filter(colIncLoc, D > 0)), "dis", IsEmpty(Filter(colIncLoc, NF > 0)), "tous", "ext")}); '
          + CHOIX)


def badge(k, t):
    """Pastille d'un extincteur (maquette badge) : ? disparu (fond orange), X en défaut, V Ok ; k, t : expressions."""
    return (f'With({{w: 37 + LargeurTexte({t}, 10, {k} = "?")}}, "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & w & '
            '"\' height=\'22\' viewBox=\'0 0 " & w & " 22\' font-family=\'Segoe UI, sans-serif\' font-size=\'13.3\'>" & '
            f'If({k} = "?", "<rect width=\'" & w & "\' height=\'22\' fill=\'" & gPal.HxChaudTexte & "\'/>", '
            '"<rect x=\'0.5\' y=\'0.5\' width=\'" & (w - 1) & "\' height=\'21\' fill=\'none\' stroke=\'" & gPal.HxBouton & "\'/>") & '
            f'"<path transform=\'translate(5 3) scale(.6667)\' d=\'" & Switch({k}, "?", "{SYM["?"]}", "X", "{SYM["X"]}", "V", "{SYM["V"]}", "") & "\' {SYMA} stroke=\'" & '
            f'If({k} = "?", gPal.HxSurAccent, {k} = "X", gPal.HxEncre, gPal.HxEncre2) & "\'/>" & '
            f'"<text x=\'26\' y=\'15.5\' fill=\'" & If({k} = "?", gPal.HxSurAccent, gPal.HxEncre) & "\'" & If({k} = "?", " font-weight=\'600\'", "") & ">" & {t} & "</text></svg>"))')


def chip(P, nom, i, texte, cle, actif, icone=None):
    """Filtre de l'étage (maquette chip) : étiquette cliquable ; inactif (« : aucun ») quand le nombre est nul."""
    prec = f'{P}_lblF{i - 1}' if i else None
    x = f'{prec}.X + {prec}.Width + 6' if prec else '72'
    on = f'locFiltre = "{cle}"'
    fond = f'=If(!({actif}), gPal.Inactif, {on}, gPal.Actif, gPal.Transparent)'
    ch = []
    if icone:
        # arbitrage 11 (leçon 3) : l'image, posée avant l'étiquette, porte le fond du filtre et le signe (marges) ; l'étiquette est transparente
        ch.append({f'{P}_imgF{i}': img(icone if icone.startswith('=') else '=' + icone, f'{P}_lblF{i}.X', 140, f'{P}_lblF{i}.Width', 28, Fill=fond,
                                       PaddingLeft='=12', PaddingTop='=6', PaddingBottom='=6', PaddingRight='=Max(Self.Width - 28, 0)', Visible=f'={OK_E}')})
    ch.append({f'{P}_lblF{i}': lbl(texte, x, 140, f'LargeurTexte(Self.Text, 10, false) + {48 if icone else 26}', 28, 10, f'=If({actif}, gPal.Encre, gPal.Encre2)',
                                   PaddingLeft=f'={34 if icone else 12}', PaddingRight='=0', Fill='=gPal.Transparent' if icone else fond,
                                   BorderColor=f'=If(!({actif}), gPal.Inactif, {on}, gPal.AccentTexte, gPal.Bouton)', BorderThickness='=1', HoverFill=SV, PressedFill=AP,
                                   TabIndex='=0', Wrap='=false', OnSelect=f'=UpdateContext({{locFiltre: "{cle}"}}); With({{liste: {lignes(fx(cle))}}}, '
                                   'If(!(gInc.Local in liste.N), Set(gInc, Patch(gInc, {Local: Coalesce(First(liste).N, 0), Fiche: 0}))))',
                                   DisplayMode=f'=If({actif}, DisplayMode.Edit, DisplayMode.Disabled)', DisabledColor='=gPal.Encre2',
                                   DisabledFill='=gPal.Transparent' if icone else '=gPal.Inactif',
                                   Visible=f'={OK_E}', Tooltip=f'=If({on}, "Filtre actif", "Filtrer la liste")')})
    return ch


def entete_cols():
    """En-têtes des colonnes de la liste (maquette entete_cols), dessinés d'un seul tenant : icônes et mots, couleur Encre2 du thème."""
    cols = [(12, 'local', 'Local'), (76, None, 'Nom, tel qu\'encodé'), (212, 'extincteur', 'Extincteurs'), (420, 'rf', 'Degré RF'),
            (532, 'produits', 'Produits dangereux'), (696, 'rx', 'RX')]
    parts = []
    for x, i, t in cols:
        if i:
            d, a = ICO[i]
            parts.append(f'"<g transform=\'translate({x} 3) scale(.6667)\' fill=\'none\' stroke=\'" & gPal.HxEncre2 & "\' stroke-width=\'2.2\' stroke-linecap=\'round\' '
                         f'stroke-linejoin=\'round\'><path d=\'{d}{a}\'/></g>"')
        parts.append(f'"<text x=\'{x + (22 if i else 0)}\' y=\'15.5\' fill=\'" & gPal.HxEncre2 & "\'>{t}</text>"')
    return ('="data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'820\' height=\'22\' viewBox=\'0 0 820 22\' '
            'font-family=\'Segoe UI, sans-serif\' font-size=\'13.3\'>" & ' + ' & '.join(parts) + ' & "</svg>")')


def _hyd():
    import importlib
    import sys as _s
    _s.path.insert(0, os.path.join(RACINE, 'rounds', 'HYD', 'CODE'))
    return importlib.import_module('hyd_fiche')


class _FicheC:
    @property
    def OUVRIR_MODIF(self):
        import inc_fiche
        return inc_fiche.OUVRIR_MODIF

    @property
    def OUVRIR_AJOUT(self):
        import inc_fiche
        return inc_fiche.OUVRIR_AJOUT


FICHE_C = _FicheC()


def etage():
    P = 'ine'
    V = f'={OK_E}'
    nl = 'CountRows(Filter(colIncLoc, !Hors))'
    nt = 'CountRows(Filter(colIncLoc, Test))'
    fe = f'Filter(colIncExt, Bu = {CLE})'
    nav = f'CountRows(Filter({fe}, Nature <> "V"))'
    # relecture INC-1, constat 1 : une panne n'est jamais lue comme un fait (fiches si gInc.Etat = "lu", locaux si HEL-ISE a répondu)
    sous = (f'=If(IsBlank(gInc.Etage), "", Lower(EtageHumain(gInc.Etage)) & " · " & If(!IsBlank(locErrLoc), "locaux non lus", {nl} = 0, "aucun local existant lu", '
            f'{pl(nl, "local existant", "locaux existants")} & '
            f'If({nt} > 0, ", dont " & {pl(nt, "fiche de test", "fiches de test")} & With({{s: CountRows(Filter(colIncLoc, Test && SansBu))}}, If(s > 0, " (" & s & " sans ligne d\'étage)", "")), "")) & '
            f'If({LU}, " · " & With({{f: {fe}}}, If(IsEmpty(f), "aucune fiche d\'extincteur : état inconnu", {pl("CountRows(f)", "fiche")} & '
            f'If(IsBlank(locErrLoc), " dans " & {pl("CountRows(Filter(colIncLoc, NF > 0))", "local", "locaux")}, "") & With({{a: CountRows(Filter(f, Nature <> "V"))}}, '
            'If(a = 0, ", toutes Ok", a = CountRows(f), ", toutes à vérifier", ", dont " & a & " à vérifier")))), ""))')
    fait = (f'=If({LU}, "Étage : extincteurs lus le " & {LECT} & If(!IsBlank(locErrLoc), ", locaux non lus", IsBlank(locLuLoc), "", '
            f'", locaux lus dans HEL-ISE le " & IncHeure(locLuLoc)), {ERR}, "Étage : extincteurs non lus", "Étage : lecture…")')
    tech = (f'=With({{f: {fe}}}, If(IsEmpty(f), "", With({{a: Min(f, Cree), b: Max(f, Cree)}}, " · fiches créées " & If(Text(a, "dd/mm/yyyy") = Text(b, "dd/mm/yyyy"), '
            '"le " & Text(a, "dd/mm/yyyy"), "du " & Text(a, "dd/mm/yyyy") & " au " & Text(b, "dd/mm/yyyy"))))) & " · degrés RF tels que saisis, sens à confirmer"')
    tete = (bande(P, fait, tech, f'{ERR} || !IsBlank(locErrLoc)') +
            titre(P, f'="Étage " & {CLE}', sous, '=' + ico('etage', 'gPal.HxEncre', 'gPal.HxChaud')))
    actif = lambda c: f'!IsEmpty(Filter(colIncLoc, {c}))'
    filt = (chip(P, 'ext', 0, '=With({n: CountRows(Filter(colIncLoc, NF > 0))}, If(n = 0, "Avec un extincteur : aucun", "Avec un extincteur · " & n))', 'ext',
                 actif('NF > 0'))
            + chip(P, 'tous', 1, f'=With({{n: {nl}}}, If(n = 0, "Tous les locaux : aucun lu", "Tous les locaux · " & n))', 'tous', actif('!Hors'))
            + chip(P, 'dis', 2, '=With({n: CountRows(Filter(colIncLoc, D > 0))}, If(n = 0, "Avec un disparu : aucun", "Avec un disparu · " & n))', 'dis', actif('D > 0'),
                   '=IncSym("?", gPal.HxChaudTexte, 16)')
            + chip(P, 'rf', 3, '=With({n: CountRows(Filter(colIncLoc, !Hors && !IsBlank(RF)))}, If(n = 0, "Avec un degré RF : aucun", "Avec un degré RF · " & n))', 'rf',
                   actif('!Hors && !IsBlank(RF)')))
    # liste des locaux : une ligne = un local, résumé des extincteurs dessiné une fois (SvgS, SvgC), RF, produits dangereux, RX
    sel = 'ThisItem.N = gInc.Local'
    gris = lambda v: f'=If(IsBlank({v}), gPal.Encre2, gPal.Encre)'
    tpl = [
        {f'{P}_rectBarre': rect(0, 0, 3, 36, f'=If({sel}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_rectLigne': rect(0, 0, 820, 1, '=gPal.Trait')},
        {f'{P}_lblNum': lbl('=ThisItem.Num', 12, 0, 52, 36, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblNom': lbl('=ThisItem.Nom', 76, 0, 124, 36, 10, '=If(ThisItem.Hors, gPal.ChaudTexte, gPal.Encre)', Wrap='=false')},
        {f'{P}_imgExt': img('=If(gSombre, ThisItem.SvgS, ThisItem.SvgC)', 212, 0, 210, 36, ImagePosition='=ImagePosition.Fit')},
        {f'{P}_lblRF': lbl('=If(IsBlank(ThisItem.RF), "non renseigné", "RF " & ThisItem.RF)', 420, 0, 110, 36, 10, gris('ThisItem.RF'), Wrap='=false')},
        {f'{P}_lblPD': lbl('=Coalesce(ThisItem.PD, "non renseigné")', 532, 0, 152, 36, 10, gris('ThisItem.PD'), Wrap='=false')},
        {f'{P}_lblRX': lbl('=Coalesce(ThisItem.RX, "non renseigné")', 696, 0, 112, 36, 10, gris('ThisItem.RX'), Wrap='=false')},
        {f'{P}_btnLoc': bouton(0, 0, 820, 36, '=Set(gInc, Patch(gInc, {Local: ThisItem.N, Fiche: 0}))',
                               '="Local " & ThisItem.Num & " " & ThisItem.Nom & ", " & If(ThisItem.NF = 0, "aucun extincteur", '
                               + pl('ThisItem.NF', 'extincteur') + ' & If(ThisItem.D > 0, ", " & ' + pl('ThisItem.D', 'disparu') + ', "") & '
                               'If(ThisItem.NE + ThisItem.NA > 0, ", " & ThisItem.Resume, "") & If(ThisItem.OK > 0, ", " & ThisItem.OK & " Ok", "")) & '
                               '", degré RF " & Coalesce(ThisItem.RF, "non renseigné") & ", produits dangereux " & Coalesce(ThisItem.PD, "non renseigné") & '
                               '", RX " & Coalesce(ThisItem.RX, "non renseigné") & If(' + sel + ', ", local affiché", "")', BorderThickness='=0')},
    ]
    nf = f'CountRows({fe})'
    hors = 'Filter(colIncLoc, Hors)'
    tests = 'SortByColumns(Filter(colIncLoc, Test), "Num")'
    note = (f'=If(IsEmpty({LISTE}), "Aucun local ne correspond à ce filtre. ", "") & '
            f'If({nt} > 0, "Fiches de test · " & {nt} & " : " & gInc.Bloc & "/" & gInc.Etage & "/" & With({{t: {tests}}}, If(CountRows(t) = 1, First(t).Num, '
            f'Concat(FirstN(t, CountRows(t) - 1), Num, ", ") & " et " & Last(t).Num)) & " (incluses dans les " & {nl} & " lues, valeurs non montrées). ", "") & '
            f'If({nf} = 0, "Aucune fiche d\'extincteur à cet étage : état inconnu. ", IsEmpty({hors}), If({nf} = 1, "La fiche de l\'étage est rattachée", '
            f'"Les " & {nf} & " fiches de l\'étage sont rattachées") & " à un local existant. ", Sum({hors}, NF) & If(Sum({hors}, NF) > 1, " fiches sont", " fiche est") & '
            f'" dans un local hors des locaux existants (" & Concat({hors}, Num, ", ") & "), montré dans la liste. ") & '
            'With({r: Filter(colIncLoc, !Hors && !Test)}, If(IsEmpty(Filter(r, !IsBlank(RF) || !IsBlank(PD) || !IsBlank(RX))), "Degré RF, produits dangereux, RX : aucun des " & '
            + pl('CountRows(r)', 'local de l\'étage n\'est renseigné', 'locaux de l\'étage n\'est renseigné') + ' & ".", '
            'With({p: CountRows(Filter(r, PD = "Oui")), x: CountRows(Filter(r, RX = "Oui"))}, "Produits dangereux : " & If(p = 0, "aucun « Oui »", p & " « Oui »") & '
            f'" ; RX : " & If(x = 0, "aucun « Oui »", x & " « Oui »") & If({nt} > 0, " hors fiches de test", "") & ".")))')
    gal_h = f'Min(434, CountRows({LISTE}) * 36)'
    liste = [
        {f'{P}_imgCols': img(entete_cols(), 72, 182, 820, 22, Visible=V, AccessibleLabel='="Colonnes : local, nom tel qu\'encodé, extincteurs, degré RF, produits dangereux, RX"')},
        # ligne choisie : fond du modèle (TemplateFill), sans rectangle de plus (budget)
        B23.gal(f'{P}_galLoc', f'={LISTE}', 72, 206, 820, gal_h, 36, tpl, AccessibleLabel='="Locaux de l\'étage et leurs extincteurs"', Visible=V,
                ShowScrollbar='=true', TemplateFill=f'=If({sel}, gPal.Actif, gPal.Transparent)'),
        {f'{P}_lblNoteL': txt(note, 84, f'{P}_galLoc.Y + {P}_galLoc.Height + 10', 800, 60, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=V)},
    ]
    # panneau : le local et ses extincteurs, ou la fiche d'un extincteur
    px, py, pw = 904, 140, 446
    vl = f'={OK_E} && !IsBlank({LOC}.Num)'
    vloc = f'={OK_E} && !IsBlank({LOC}.Num) && !{MODEF}'
    vfic = f'={OK_E} && {MODEF}'
    vtour = vloc + ' && gIncCouche <> "hyd"'   # feuille des dévidoirs : à part, lot suivant (réponse 8 du 14/12/2026)
    n_l = f'CountRows({FICHES})'
    agent = ('Switch(f.Type, "Poudre", {p}, "CO2", {c}, "Mousse", {m}, "Mousse / CO2", {m}, {i})'
             .format(p=ico('poudre'), c=ico('co2'), m=ico('mousse'), i=ico('inconnu')))
    kv_fiche = ('With({f: ' + FICHE + '}, Table('
                '{Img: ' + agent + ', K: "Type", V: f.Type & If(IsBlank(f.Souscat), "", " · " & f.Souscat), Gris: false}, '
                '{Img: If(f.Nature = "V", IncSym("V", gPal.HxEncre2, 16), f.Nature = "X", IncSym("X", gPal.HxEncre2, 16), IncSym("?", gPal.HxEncre2, 16)), '
                'K: "Statut encodé", V: Coalesce(f.Statut, "non renseigné"), Gris: IsBlank(f.Statut)}, '
                '{Img: ' + ico('expire') + ', K: "Expiré", V: Coalesce(f.Expire, "non renseigné"), Gris: IsBlank(f.Expire)}, '
                '{Img: "", K: "État physique", V: Coalesce(f.Etat, "non renseigné") & If(f.Nature = "?" && !IsBlank(f.Etat), " · valeur par défaut d\'un disparu", ""), Gris: IsBlank(f.Etat)}, '
                '{Img: ' + ico('benor') + ', K: "Benor", V: Coalesce(f.Benor, "non renseigné"), Gris: IsBlank(f.Benor)}, '
                '{Img: ' + ico('cartouche') + ', K: "Cartouche", V: Coalesce(f.Cartouche, "non renseigné"), Gris: IsBlank(f.Cartouche)}, '
                '{Img: ' + ico('date') + ', K: "Dates", V: If(IsBlank(f.Installation) && IsBlank(f.Peremption) && IsBlank(f.Controle), '
                '"installation, péremption, dernier contrôle : non renseignées", "installation " & Coalesce(f.Installation, "non renseignée") & " · péremption " & '
                'Coalesce(f.Peremption, "non renseignée") & " · dernier contrôle " & Coalesce(f.Controle, "non renseigné")), '
                'Gris: IsBlank(f.Installation) && IsBlank(f.Peremption) && IsBlank(f.Controle)}, '
                '{Img: ' + ico('sources') + ', K: "Commentaire", V: Coalesce(f.Commentaire, "non renseigné"), Gris: IsBlank(f.Commentaire)}, '
                '{Img: ' + ico('photo') + ', K: "Photos", V: "photo et photo Benor non lues par MIHA ; à voir dans SharePoint", Gris: true}))')
    # couche hyd (lot HYD-1) : champs de colIncExt lus comme les hydrants (rounds/HYD/CODE/hyd.py, correspondance)
    kv_hyd = ('With({f: ' + FICHE + '}, Table('
              '{Img: IcoSvg("hydrant", gPal.HxEncre2, false), K: "Famille", V: f.Type & If(IsBlank(f.Souscat), "", " · " & f.Souscat), Gris: false}, '
              '{Img: If(f.Nature = "V", IncSym("V", gPal.HxEncre2, 16), f.Nature = "X", IncSym("X", gPal.HxEncre2, 16), f.Nature = "?", IncSym("?", gPal.HxEncre2, 16), ""), '
              'K: "Statut encodé", V: Coalesce(f.Statut, "non renseigné"), Gris: IsBlank(f.Statut)}, '
              '{Img: "", K: "Test HP", V: Coalesce(f.Etat, "non renseigné"), Gris: IsBlank(f.Etat)}, '
              '{Img: "", K: "Accès", V: Coalesce(f.Cartouche, "non renseigné"), Gris: IsBlank(f.Cartouche)}, '
              '{Img: "", K: "Signalisation", V: Coalesce(f.Benor, "non renseignée"), Gris: IsBlank(f.Benor)}, '
              '{Img: ' + ico('date') + ', K: "Dates", V: "dernier contrôle " & Coalesce(f.Controle, "non renseigné") & " · dernier test HP " & '
              'Coalesce(f.Peremption, "non renseigné"), Gris: IsBlank(f.Controle) && IsBlank(f.Peremption)}, '
              '{Img: ' + ico('sources') + ', K: "Commentaire", V: Coalesce(f.Commentaire, "non renseigné"), Gris: IsBlank(f.Commentaire)}, '
              '{Img: ' + ico('photo') + ', K: "Photo", V: "non lue par MIHA ; à voir dans SharePoint", Gris: true}))')
    kv_local = ('With({l: ' + LOC + '}, Table('
                '{Img: ' + ico('rf') + ', K: "Degré RF", V: If(IsBlank(l.RF), "non renseigné", "RF " & l.RF), Gris: IsBlank(l.RF)}, '
                '{Img: ' + ico('produits') + ', K: "Produits dangereux", V: Coalesce(l.PD, "non renseigné"), Gris: IsBlank(l.PD)}, '
                '{Img: ' + ico('rx') + ', K: "RX", V: Coalesce(l.RX, "non renseigné"), Gris: IsBlank(l.RX)}))')
    kv_tpl = [
        {f'{P}_rectKv': rect(0, 0, 414, 1, '=gPal.Trait')},
        {f'{P}_imgKv': img('=ThisItem.Img', 0, 8, 16, 16, Visible='=!IsBlank(ThisItem.Img)')},
        {f'{P}_lblKvK': lbl('=ThisItem.K', 24, 0, 128, 34, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblKvV': lbl('=ThisItem.V', 156, 0, 256, 34, 10, '=If(ThisItem.Gris, gPal.Encre2, gPal.Encre)', VerticalAlign='=VerticalAlign.Middle')},
    ]
    ext_tpl = [
        {f'{P}_rectExt': rect(0, 0, 414, 1, '=gPal.Trait')},
        {f'{P}_lblExtCode': lbl('=Last(Split(ThisItem.Code, "/")).Value & If(ThisItem.Essai, " *", "")', 12, 0, 80, 38, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_imgExtB': img('=' + badge('ThisItem.Nature', 'ThisItem.Motif'), 92, 8, '37 + LargeurTexte(ThisItem.Motif, 10, ThisItem.Nature = "?")', 22,
                             ImagePosition='=ImagePosition.Fit')},
        {f'{P}_lblExtType': lbl('=ThisItem.Type & If(IsBlank(ThisItem.Souscat) || ThisItem.Souscat = "Standard", "", " · " & ThisItem.Souscat)', 268, 0, 140, 38, 10,
                                '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnExt': bouton(0, 0, 414, 38, '=Set(gInc, Patch(gInc, {Fiche: ThisItem.Id}))',
                               '=ThisItem.Code & ", " & ThisItem.Motif & If(ThisItem.Essai, ", valeurs d\'essai", "") & ", " & ThisItem.Type & ". Ouvrir la fiche"',
                               BorderThickness='=0')},
    ]
    tri = 'Sort(' + FICHES + ', Switch(Nature, "?", 0, "X", 1000, 2000) + IfError(Value(Mid(Last(Split(Code, "/")).Value, 6), "en-US"), 0))'
    bloc_n = f'CountRows(Filter(colIncExt, StartsWith(Bu, {CLEB}) && Nature <> "V"))'
    bloc_t = f'CountRows(Filter(colIncExt, StartsWith(Bu, {CLEB})))'
    tour = lambda portee: f'=Set(gInc, Patch(gInc, {{Portee: "{portee}", Page: 1}})); Navigate(Scr_IncTournee, ScreenTransition.None)'
    pan = [
        {f'{P}_rectPan': rect(px, py, pw, 578, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=V)},
        {f'{P}_lblRetLoc': lbl(f'="‹  " & {LOC}.Num & " · " & {LOC}.Nom & " · " & ' + pl(n_l, 'extincteur'), px + 16, py + 12, 414, 24, 10, '=gPal.AccentTexte',
                               Wrap='=false', OnSelect='=Set(gInc, Patch(gInc, {Fiche: 0}))', TabIndex='=0', HoverFill=SV, PressedFill=AP,
                               Visible=vfic, Tooltip='="Revenir au local et à ses extincteurs"')},
        {f'{P}_imgPan': img(f'=If({MODEF}, IcoSvg("extincteur", gPal.HxEncre, false), {ico("local", "gPal.HxEncre", "gPal.HxChaud")})', px + 16,
                            f'If({MODEF}, {py + 44}, {py + 16})', 40, 40, Fill='=gPal.Selection', PaddingTop='=4', PaddingBottom='=4', PaddingLeft='=4',
                            PaddingRight='=4', Visible=vl)},
        {f'{P}_lblPanT': lbl(f'=If({MODEF}, Last(Split({FICHE}.Code, "/")).Value, {LOC}.Num & " · " & Coalesce({LOC}.Nom, "nom non renseigné"))', px + 68,
                             f'If({MODEF}, {py + 40}, {py + 14})', f'If({MODEF}, LargeurTexte(Last(Split({FICHE}.Code, "/")).Value, 13, true) + 8, 360)', 26, 13, '=gPal.Encre',
                             '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', TabIndex='=-1', Visible=vl, PaddingRight='=0')},
        {f'{P}_imgPanB': img('=' + badge(f'{FICHE}.Nature', f'{FICHE}.Motif'),
                             f'{px + 68 + 16} + LargeurTexte(Last(Split({FICHE}.Code, "/")).Value, 13, true)', py + 42,
                             f'37 + LargeurTexte({FICHE}.Motif, 10, {FICHE}.Nature = "?")', 22, ImagePosition='=ImagePosition.Fit', Visible=vfic)},
        {f'{P}_lblPanS': txt(f'=If({MODEF}, With({{f: {FICHE}}}, f.Code & " · créée le " & Text(f.Cree, "dd/mm/yyyy") & If(Text(f.Modifie, "dd/mm/yyyy") <> Text(f.Cree, "dd/mm/yyyy"), '
                             '", modifiée le " & Text(f.Modifie, "dd/mm/yyyy"), "") & If(f.Essai, " · valeurs d\'essai", "")), '
                             f'{LOC}.Code & If({LOC}.Hors, " · hors des locaux existants", " · local existant"))', px + 68, f'If({MODEF}, {py + 66}, {py + 40})', 362,
                             f'If({MODEF}, 36, 20)', 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=vl)},
        B23.gal(f'{P}_galKv', f'=If({MODEF}, If(gIncCouche = "hyd", {kv_hyd}, {kv_fiche}), {kv_local})', px + 16, f'If({MODEF}, {py + 108}, {py + 70})', 414, f'If({MODEF}, 306, 102)', 34, kv_tpl,
                AccessibleLabel=f'=If({MODEF}, "Fiche de l\'extincteur", "Degré RF, produits dangereux et RX du local")', Visible=vl, ShowScrollbar='=false'),
        {f'{P}_lblExtT': txt(f'=If(IsEmpty({fe}), "Extincteurs : état inconnu, aucune fiche lue à cet étage", {n_l} = 0, "Extincteurs du local : aucune fiche", '
                             f'"Extincteurs du local · " & {pl(n_l, "fiche")})', px + 16, py + 182, 'If(gIncEcrit, 240, 414)', 28, 11, '=gPal.Encre', '=FontWeight.Semibold',
                             Role='=TextRole.Heading3', Wrap='=false', Visible=vloc)},
        B23.gal(f'{P}_galExt', '=' + tri, px + 16, py + 214, 414, f'Min(266, {n_l} * 38)', 38, ext_tpl, AccessibleLabel='="Extincteurs du local"', Visible=vloc,
                ShowScrollbar='=true'),
        {f'{P}_lblTour': txt('="Tournée à imprimer · fiches à vérifier"', px + 16, py + 492, 414, 22, 10, '=gPal.Encre2', Visible=vtour)},
        lien(f'{P}_lblTourE', f'=With({{n: {nav}}}, If(IsEmpty({fe}), "cet étage : aucune fiche lue", n = 0, "cet étage : toutes Ok", "cet étage · " & n))',
             px + 16, py + 518, 132, f'{tour("etage")}', '="Feuille de tournée de cet étage, fiches à vérifier"', vtour, actif=f'{nav} > 0'),
        lien(f'{P}_lblTourB', f'=With({{n: {bloc_n}, t: {bloc_t}}}, If(t = 0, "bloc " & gInc.Bloc & " : aucune fiche", n = 0, "bloc " & gInc.Bloc & " : toutes Ok", "bloc " & gInc.Bloc & " · " & n))', px + 152, py + 518, 128,
             f'{tour("bloc")}', '="Feuille de tournée du bloc, fiches à vérifier"', vtour, actif=f'{bloc_n} > 0'),
        lien(f'{P}_lblTourT', f'="bloc " & gInc.Bloc & With({{n: {bloc_t}}}, If(n = 0, " : aucune fiche", ", toutes · " & n))', px + 284, py + 518, 146, f'{tour("toutes")}',
             '="Feuille de tournée du bloc, toutes les fiches, Ok comprises"', vtour, actif=f'{bloc_t} > 0'),
        lien(f'{P}_lblModif', '="Modifier la fiche"', px + 16, py + 518, 150, f'=With({{f: {FICHE}}}, If(gIncCouche = "hyd", ' + _hyd().OUVRIR_MODIF + ', ' + FICHE_C.OUVRIR_MODIF + '))',
             '="Modifier la fiche de cet extincteur (écran à part, relire avant d\'écrire)"', f'{vfic} && gIncEcrit', prim=True),
        lien(f'{P}_lblSP', f'=If(IsBlank({FICHE}.Lien), "Lien SharePoint non lu", "Consulter dans SharePoint (hors MIHA)")', f'If(gIncEcrit, {px + 174}, {px + 16})', py + 518, 256,
             f'=Launch({FICHE}.Lien)', '="Ouvrir la fiche dans SharePoint, dans un nouvel onglet"', vfic,
             actif=f'!IsBlank({FICHE}.Lien)'),
        lien(f'{P}_lblAjout', '="Ajouter un extincteur"', px + 262, py + 178, 168, '=If(gIncCouche = "hyd", ' + _hyd().OUVRIR_AJOUT + ', ' + FICHE_C.OUVRIR_AJOUT + ')',
             '="Ajouter un extincteur dans ce local (code proposé, rien d\'autre n\'est choisi à votre place)"', f'{vloc} && gIncEcrit && !{LOC}.Hors && !IsBlank(LookUp(colIncBU, Title = {CLE}).Id)'),
    ]
    # état : lecture, panne de la liste ou de HEL-ISE ; l'étiquette relance la lecture (un contrôle, budget de premier niveau)
    panne = f'(!IsBlank(gInc.Etage) && ({ERR} || !IsBlank(locErrLoc)))'
    etat = [
        {f'{P}_lblEtat': lbl(f'=If(IsBlank(gInc.Etage), "Aucun étage choisi : ouvrez un étage depuis la coupe du site.", {ERR}, '
                             '"Extincteurs non lus : la lecture de la liste a échoué. Un chiffre absent n\'est pas « aucune fiche ».", '
                             '!IsBlank(locErrLoc), locErrLoc, "Lecture de l\'étage…") & If(' + panne + ', "  ·  Réessayer ›", "")', 72, 150, 1000, 40, 11,
                             '=gPal.Encre', Visible=f'=!({OK_E})', Live='=Live.Polite', TabIndex='=0', HoverFill=SV, PressedFill=AP,
                             OnSelect=f'=If({panne}, Set(gCharge, "Lecture de l\'étage…"); {PREP_E}; Set(gCharge, ""))')},
    ]
    corps = tete + filt + liste + pan + etat
    fil = [FIL_INC, FIL_EXT, FIL_POLE, FIL_SITE, ('gInc.Bloc & "/" & gInc.Etage', None)]
    ici = f'Set(gCharge, "Lecture de l\'étage…"); {PREP_E}; Set(gCharge, "")'
    return ecran('Scr_IncEtage', P, corps, fil, f'Set(gCharge, "Lecture de l\'étage…"); {PREP_E}; Set(gCharge, "")', ici)


# ================================================================ Scr_IncTournee : feuille à imprimer (gabarit Scr_HistA4)
NOIR, GR2, LIGNE = '#14272A', '#4F6266', '#C9D3D4'       # couleurs d'impression de Scr_HistA4
CV = lambda h: f'=ColorValue("{h}")'
COLS = [30, 196, 168, 90, 170, 56, 56, 72, 46, 50, 46, 56, 64]   # maquette gen_inc5 COLS (somme 1100 ; remarque : le reste, 186)
XC = [40]
for _w in COLS:
    XC.append(XC[-1] + _w)
S_PAGE = 11            # lignes de 34 px par page : 11 x 34 = 374 <= 392 (hauteur utile de la maquette, gen_inc5 HMAX)
KMAX = 12              # pages calculées (bloc A, toutes : 8)
DEF = ['Expiré', 'Percuté', 'Coup', 'Benor illisible', 'Cartouche illisible']

def _t(x, y, s, px=13, gras=False, coul=NOIR, ancre=None):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    return (f"<text x='{x:g}' y='{y:g}' font-size='{px}' fill='{coul}'" + (" font-weight='600'" if gras else '') +
            (f" text-anchor='{ancre}'" if ancre else '') + f">{s}</text>")


def _sym(k, x, y, t=16, coul=NOIR):
    return f"<path transform='translate({x:g} {y:g}) scale({t / 24:.4g})' d='{SYM[k]}' fill='none' stroke='{coul}' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/>"


def _case(x, y, t=22):
    return f"<rect x='{x + 1:g}' y='{y + 1:g}' width='{t - 2}' height='{t - 2}' fill='none' stroke='{NOIR}' stroke-width='2'/>"


def _uri(svg):
    return 'data:image/svg+xml;utf8,' + __import__('urllib.parse').parse.quote(svg, safe="/:=;,' ")


def fond_svg():
    """Fond fixe de la feuille (1366 x 768) : repères de coin, cadres, consignes et en-têtes de colonnes, pied. Aucun mot variable."""
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='1366' height='768' viewBox='0 0 1366 768' font-family='Segoe UI, sans-serif'>"]
    for x, y, dx, dy in ((14, 14, 1, 1), (1352, 14, -1, 1), (14, 754, 1, -1), (1352, 754, -1, -1)):
        s.append(f"<path d='M{x} {y + 20 * dy}V{y}H{x + 20 * dx}' fill='none' stroke='{NOIR}' stroke-width='4'/>")
    s.append(_t(40, 38, 'MIHA · Sécurité incendie · Extincteurs', 12, coul=GR2))
    d, a = ICO['tournee']
    s.append(f"<g transform='translate(40 44) scale(1.3333)' fill='none' stroke='{NOIR}' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'>"
             f"<path d='{d}'/><path d='{a}'/></g>")
    s.append(_t(40, 126, 'Erreur : noircir la case entièrement, puis cocher la bonne. Statuts encodés, pas des verdicts.', 13, coul=GR2))
    s.append(f"<rect x='897' y='27' width='428' height='104' fill='none' stroke='{NOIR}' stroke-width='2'/>")
    s.append(_t(909, 46, 'Feuille', 12, coul=GR2))
    s.append(_t(909, 99, 'Faite le ____ / ____ / ________ · Visa ____________', 13))
    s.append(_t(909, 121, 'Par (majuscules) ______________________________', 13))
    # consigne, avec les trois signes
    s.append(f"<rect x='40.5' y='138.5' width='1285' height='31' fill='none' stroke='{NOIR}'/>")
    # une seule ligne de texte (tspan) : aucune largeur estimée ; signes en caractères gras (coche, croix, point d'interrogation)
    s.append(f"<text x='52' y='159' font-size='13' fill='{NOIR}'><tspan font-weight='600'>Par ligne, une marque dans une seule case :</tspan> "
             "<tspan font-weight='700'>\u2713</tspan> présent, sans défaut · <tspan font-weight='700'>\u2715</tspan> présent, avec un défaut : cocher aussi le défaut "
             "constaté · <tspan font-weight='700'>?</tspan> introuvable.</text>")
    # en-têtes de colonnes (deux rangées), traits épais du groupe « une seule case »
    y0, y1 = 176, 236
    s.append(f"<rect x='{XC[5] + 1}' y='{y0 + 1}' width='{XC[8] - XC[5] - 2}' height='{y1 - y0 - 1}' fill='none' stroke='{NOIR}' stroke-width='2'/>")
    s.append(_t((XC[5] + XC[8]) / 2, y0 + 14, 'Une seule case', 12, True, ancre='middle'))
    s.append(_t((XC[8] + XC[13]) / 2, y0 + 14, 'Si X : défaut constaté', 12, True, ancre='middle'))
    for t, i in (('N°', 0), ('Extincteur', 1), ('Local', 2), ('Type', 3), ('Statut encodé', 4)):
        s.append(_t(XC[i] + 6, y1 - 8, t, 13, True))
    s.append(_t(XC[13] + 6, y1 - 8, 'Remarque (majuscules)', 13, True))
    for i, (k, mot) in enumerate((('V', 'présent'), ('X', 'défaut'), ('?', 'introuvable'))):
        cx = (XC[5 + i] + XC[6 + i]) / 2
        s.append(_sym(k, cx - 10, y1 - 38, 20))
        s.append(_t(cx, y1 - 6, mot, 12, True, ancre='middle'))
    for i, mot in enumerate(DEF):
        cx = (XC[8 + i] + XC[9 + i]) / 2
        ls = mot.split(' ')
        if len(ls) == 1:
            s.append(_t(cx, y1 - 6, mot, 12, True, ancre='middle'))
        else:
            s.append(_t(cx, y1 - 19, ls[0], 12, True, ancre='middle'))
            s.append(_t(cx, y1 - 6, ls[1], 12, True, ancre='middle'))
    s.append(f"<path d='M40 {y1 - 1}H1326' stroke='{NOIR}' stroke-width='2'/>")
    # pied
    s.append(f"<path d='M40 726.5H1326' stroke='{LIGNE}'/>")
    s.append(_t(40, 744, 'Ordre : étage, du haut vers le bas, puis local.', 12, coul=GR2))
    s.append(_t(310, 744, 'Scan à remettre à : ______________________________', 12, coul=GR2))
    s.append('</svg>')
    return ''.join(s)


def cases_svg(trouve=False):
    """Cases d'une ligne (colonnes 6 à 14 de la maquette) : V, X, ? (? absent pour un appareil trouvé sur place), cinq défauts, remarque."""
    w = 1326 - XC[5]
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='34' viewBox='0 0 {w} 34'>"]
    s.append(f"<path d='M1 0V34M{XC[8] - XC[5] - 1} 0V34' stroke='{NOIR}' stroke-width='2'/>")
    for i in range(5, 13):
        if trouve and i == 7:
            continue
        cx = (XC[i] + XC[i + 1]) / 2 - XC[5]
        s.append(_case(cx - 11, 6))
    s.append(f"<rect x='{XC[13] - XC[5] + 6.5}' y='3.5' width='{1326 - XC[13] - 7}' height='27' fill='none' stroke='{GR2}'/>")
    s.append('</svg>')
    return ''.join(s)


def trouve_svg():
    """Bloc « Trouvé sur place, absent de la liste » (deux lignes par page), dessiné d'un tenant ; il suit la dernière ligne de la page."""
    w = 1286
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='94' viewBox='0 0 {w} 94' font-family='Segoe UI, sans-serif'>"]
    s.append(f"<text x='6' y='19' font-size='13' fill='{NOIR}'><tspan font-weight='600'>Trouvé sur place, absent de la liste</tspan> "
             "· écrire le code lu sur l'appareil, le local et le type</text>")
    s.append(f"<path d='M0 25H{w}' stroke='{NOIR}' stroke-width='2'/>")
    for j, y in enumerate((26, 60)):
        s.append(_t(6, y + 22, f'+{j + 1}', 13, True))
        for i, larg in ((1, 184), (2, 156), (3, 78)):
            s.append(f"<rect x='{XC[i] - 40 + 6.5}' y='{y + 4.5}' width='{larg}' height='25' fill='none' stroke='{GR2}'/>")
        s.append(_t(XC[4] - 40 + 6, y + 22, 'non listé', 13, coul=GR2))
        s.append(f"<path d='M{XC[5] - 40 + 1} {y}V{y + 34}M{XC[8] - 40 - 1} {y}V{y + 34}' stroke='{NOIR}' stroke-width='2'/>")
        for i in range(5, 13):
            if i == 7:
                continue
            cx = (XC[i] + XC[i + 1]) / 2 - 40
            s.append(_case(cx - 11, y + 6))
        s.append(f"<rect x='{XC[13] - 40 + 6.5}' y='{y + 3.5}' width='{1326 - XC[13] - 7}' height='27' fill='none' stroke='{GR2}'/>")
        s.append(f"<path d='M0 {y + 33.5}H{w}' stroke='{LIGNE}'/>")
    s.append('</svg>')
    return ''.join(s)


def _nx(s):
    """Début de la page suivante quand une page commence à l'élément s (cases uniformes de 34 px, S_PAGE par page) :
    une page qui commence par une ligne d'extincteur reprend le titre de son étage (« suite »), et un titre d'étage ne finit
    jamais une page sans sa première ligne (règles de gen_inc5.pages_tournee)."""
    return (f'If({s} > M, {s}, With({{j: Min(M, {s} + {S_PAGE - 1} - If(LookUp(it, I = {s}).Kind = "r", 1, 0))}}, '
            'With({h: LookUp(it, I = j)}, If(j < M && h.Kind = "h" && h.HasRows, j, j + 1))))')


def feuille(por):
    """Lignes de la feuille pour une portée (expression texte por : "bloc", "toutes", "etage") : titres d'étage, lignes d'extincteur,
    numéro de page, titres « suite ». Variables du contexte : num (locaux lus : Cle, N, Nom, Existe). Rend une table."""
    vis_r = f'({por} = "toutes" || Nature <> "V")'
    src = f'Filter(colIncExt, StartsWith(Bu, gIncCleB) && ({por} <> "etage" || Bu = gIncCleB & gInc.Etage))'
    head = ('{G: (100 - e.R) * 1000000, Kind: "h", Etage: e.Etage, HasRows: e.NP > 0, Head: e.Etage & " · " & EtageHumain(e.Etage), '
            f'HeadT: If({por} = "toutes", ' + pl('e.NT', 'fiche') + ' & If(e.NA > 0, " : " & e.NA & " à vérifier", "") & If(e.NT - e.NA > 0, If(e.NA > 0, ", ", " : ") & '
            '(e.NT - e.NA) & " Ok à l\'encodage", ""), e.NA = 0, If(e.NT > 1, e.NT & " fiches, toutes Ok à l\'encodage, non imprimées (portée : à vérifier)", '
            '"1 fiche, Ok à l\'encodage, non imprimée (portée : à vérifier)"), ' + pl('e.NT', 'fiche') + ' & " : " & e.NA & " à vérifier" & '
            'If(e.NT - e.NA > 0, " ; " & (e.NT - e.NA) & " Ok à l\'encodage, non imprimée" & If(e.NT - e.NA > 1, "s", ""), "")), '
            'Code: "", LocalT: "", TypeT: "", Statut: ""}')
    row = ('With({e: LookUp(ets, Etage = r.Etage), x1: LookUp(num, Cle = r.Bu & "/" && N = r.Local && Existe = "Oui")}, '
           'With({x: If(IsBlank(x1.Cle), LookUp(num, Cle = r.Bu & "/" && N = r.Local), x1)}, '
           '{G: (100 - e.R) * 1000000 + 1 + Coalesce(r.Local, 0) * 100 + IfError(Value(Mid(Last(Split(r.Code, "/")).Value, 6), "en-US"), 0) + r.Id / 100000, '
           'Kind: "r", Etage: r.Etage, HasRows: true, Head: "", HeadT: "", Code: r.Code, '
           'LocalT: Text(r.Local, "000") & If(IsBlank(x.Nom), "", " " & x.Nom) & If(IsBlank(x.Cle), " (local absent de HEL-ISE)", x.Existe <> "Oui", '
           '" (local « Existe = " & Coalesce(x.Existe, "vide") & " »)", ""), '
           'TypeT: r.Type & If(IsBlank(r.Souscat) || r.Souscat = "Standard", "", " · " & r.Souscat), '
           'Statut: r.MotifEncode & If(r.Essai, " · valeurs d\'essai", "")}))')
    ps = ', '.join(f'With({{p{k}: {_nx(f"p{k - 1}")}}}' for k in range(2, KMAX + 2))
    page = 'If(a.I >= p' + str(KMAX + 1) + ' && p' + str(KMAX + 1) + ' <= M, 99, ' + ', '.join(f'a.I >= p{k}, {k}' for k in range(KMAX, 1, -1)) + ', 1)'
    starts = ', '.join(f'{{P: {k}, S: p{k}}}' for k in range(2, KMAX + 1))
    return (
        f'With({{src: {src}}}, '
        'With({ets: ForAll(Distinct(src, Etage) As d, With({f: Filter(src, Etage = d.Value)}, {Etage: d.Value, R: Coalesce(RangEtage(d.Value), -99), NT: CountRows(f), '
        'NA: CountRows(Filter(f, Nature <> "V")), NP: CountRows(Filter(f, ' + vis_r + '))}))}, '
        'With({it0: Ungroup(Filter(Table({X: ForAll(ets As e, ' + head + ')}, {X: ForAll(Filter(src, ' + vis_r + ') As r, ' + row + ')}), !IsEmpty(X)), X)}, '
        'With({it: ForAll(it0 As a, Patch(a, {I: CountRows(Filter(it0, G < a.G)) + 1}))}, With({M: CountRows(it)}, With({p1: 1}, ' + ps + ', '
        'Ungroup(Filter(Table({X: ForAll(it As a, Patch(a, {Por: ' + por + ', Page: ' + page + ', Num: If(a.Kind = "r", CountRows(Filter(it, Kind = "r" && G <= a.G)), 0), '
        'Suite: false}))}, {X: ForAll(Filter(Table(' + starts + ') As q, q.S <= M && LookUp(it, I = q.S).Kind = "r") As st, With({r1: LookUp(it, I = st.S)}, '
        'Patch(LookUp(it, Kind = "h" && Etage = r1.Etage), {G: r1.G - 0.5, Por: ' + por + ', Page: st.P, Num: 0, Suite: true})))}), !IsEmpty(X)), X)'
        + ')' * (KMAX + 6))


# les trois portées sont calculées une fois à l'ouverture (changer de portée ne relit rien)
CALC_TOUR = ('With({num: ForAll(colTmp As l, {Cle: Left(l.Title, Len(l.Title) - Len(Last(Split(l.Title, "/")).Value)), '
             'N: IfError(Value(Last(Split(l.Title, "/")).Value, "en-US"), -1), Nom: Coalesce(l.\'Nom local\', ""), Existe: Coalesce(l.\'Existe?\', "")})}, '
             'ClearCollect(colIncTour, Ungroup(Filter(ForAll(Filter(Table({Por: "bloc"}, {Por: "toutes"}, {Por: "etage"}), Por <> "etage" || !IsBlank(gInc.Etage)) As po, '
             '{L: ' + feuille('po.Por') + '}), !IsEmpty(L)), L)))')
PORTEE = 'Coalesce(gInc.Portee, "bloc")'
NPAGES = f'Max(1, Max(Filter(colIncTour, Por = {PORTEE} && Page < 99), Page))'


def tournee():
    P = 'int'
    pret = f'({LU} && !IsBlank(gInc.Bloc) && IsBlank(locErrNoms))'
    page_n = f'"page " & gInc.Page & " sur " & {NPAGES}'
    ident = (f'"TOUR-" & gNav.Site & "-" & gInc.Bloc & "-" & Switch({PORTEE}, "etage", gInc.Etage & "-VERIF", "toutes", "TOUTES", "VERIF") & "-" & '
             'Text(gInc.Lu, "yyyymmdd-hhmm")')
    src = f'Filter(colIncExt, StartsWith(Bu, {CLEB}) && ({PORTEE} <> "etage" || Bu = {CLE}))'
    n_all, n_v = f'CountRows({src})', f'CountRows(Filter({src}, Nature = "V"))'
    portee = (f'="Portée : " & With({{n: {n_all}, v: {n_v}}}, If({PORTEE} = "toutes", "toutes les fiches du bloc, " & n & ", Ok compris", '
              f'If({PORTEE} = "etage", "étage " & gInc.Etage & ", ", "") & If(n - v = 0, "à vérifier · " & If(n = 1, "la fiche est Ok", "les " & n & " fiches sont Ok") & '
              '" à l\'encodage : aucune ligne imprimée", "à vérifier, " & (n - v) & If(n - v > 1, " fiches", " fiche") & " sur " & n & '
              '" ; les Ok à l\'encodage ne sont pas imprimés"))) & " · fiches lues le " & ' + LECT + ' & "."')
    encode = (f'="Encodé : " & With({{f: {src}}}, With({{d: CountRows(Filter(f, Nature = "?")), de: CountRows(Filter(f, Nature = "?" && Essai)), '
              'x: CountRows(Filter(f, Nature = "X")), v: CountRows(Filter(f, Nature = "V"))}, '
              'With({t: Filter(Table({x: If(d = 0, "", ' + pl('d', 'disparu') + ' & If(de > 0, ", dont " & de & " aux valeurs d\'essai", ""))}, '
              f'{{x: If(x = 0, "", x & " en défaut")}}, {{x: If({PORTEE} <> "toutes" || v = 0, "", v & " Ok")}}), !IsBlank(x))}}, '
              'If(IsEmpty(t), "aucune fiche dans la portée", If(CountRows(t) = 1, First(t).x, Concat(FirstN(t, CountRows(t) - 1), x, ", ") & " et " & Last(t).x)))) & '
              'With({a: Min(f, Cree), b: Max(f, Cree)}, If(IsBlank(a), "", " ; fiches créées " & If(Text(a, "dd/mm/yyyy") = Text(b, "dd/mm/yyyy"), "le " & '
              'Text(a, "dd/mm/yyyy"), "du " & Text(a, "dd/mm/yyyy") & " au " & Text(b, "dd/mm/yyyy")))) & With({c: CountRows(Filter(f, !Essai && !IsBlank(Trim(Controle))))}, If(c = 0, ", date de la visite non encodée.", '
              '", date de contrôle encodée sur " & ' + pl('c', 'fiche') + ' & ".")))')
    vis = f'={pret}'
    items = f'=SortByColumns(Filter(colIncTour, Por = {PORTEE} && Page = gInc.Page), "G")'
    head = 'ThisItem.Kind = "h"'
    tpl = [
        {f'{P}_rectSep': rect(0, f'If({head}, 32, 33)', 1286, f'If({head}, 2, 1)', f'=If({head}, ColorValue("{NOIR}"), ColorValue("{LIGNE}"))')},
        {f'{P}_lblHeadB': lbl('=ThisItem.Head & If(ThisItem.Suite, " (suite)", "")', 6, 8, 'LargeurTexte(Self.Text, 10, true) + 8', 24, 10, CV(NOIR), '=FontWeight.Semibold',
                              Wrap='=false', Visible=f'={head}')},
        {f'{P}_lblHeadT': lbl('="· " & ThisItem.HeadT', f'{P}_lblHeadB.X + {P}_lblHeadB.Width + 4', 8, 1100, 24, 10, CV(NOIR), Wrap='=false', Visible=f'={head}')},
        {f'{P}_lblN': lbl('=Text(ThisItem.Num, "00")', 6, 0, 24, 34, 10, CV(NOIR), '=FontWeight.Semibold', Wrap='=false', Visible=f'=!({head})')},
        {f'{P}_lblCode': lbl('=ThisItem.Code', XC[1] - 40 + 6, 0, COLS[1] - 8, 34, 11, CV(NOIR), '=FontWeight.Semibold', Wrap='=false', Visible=f'=!({head})')},
        {f'{P}_lblLocal': lbl('=ThisItem.LocalT', XC[2] - 40 + 6, 0, COLS[2] - 10, 34, 10, CV(NOIR), VerticalAlign='=VerticalAlign.Middle', Visible=f'=!({head})')},
        {f'{P}_lblType': lbl('=ThisItem.TypeT', XC[3] - 40 + 6, 0, COLS[3] - 10, 34, 10, CV(NOIR), Visible=f'=!({head})')},
        {f'{P}_lblStatut': lbl('=ThisItem.Statut', XC[4] - 40 + 6, 0, COLS[4] - 10, 34, 10, CV(GR2), Visible=f'=!({head})')},
        {f'{P}_imgCases': img('=' + fx(_uri(cases_svg())), XC[5] - 40, 0, 1326 - XC[5], 34, Visible=f'=!({head})', ImagePosition='=ImagePosition.Fit')},
    ]
    nb_page = f'CountRows(Filter(colIncTour, Por = {PORTEE} && Page = gInc.Page))'
    sheet = [
        {f'{P}_imgFond': img('=' + fx(_uri(fond_svg())), 0, 0, 1366, 768, ImagePosition='=ImagePosition.Fit',
                             AccessibleLabel='="Feuille de tournée : une marque par ligne dans une seule case (présent, défaut, introuvable) ; si défaut, cocher Expiré, Percuté, '
                                             'Coup, Benor illisible ou Cartouche illisible ; remarque en majuscules"')},
        {f'{P}_lblTitre': lbl(f'="Tournée extincteurs · " & gNav.Site & ", bloc " & gInc.Bloc & If({PORTEE} = "etage", ", étage " & gInc.Etage, "")', 84, 42, 800, 34, 18,
                              CV(NOIR), '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false', TabIndex='=-1')},
        {f'{P}_lblPortee': lbl(portee, 40, 75, 840, 18, 10, CV(NOIR), Wrap='=false', TabIndex='=-1', Visible=vis)},
        {f'{P}_lblEncode': lbl(encode, 40, 93, 840, 18, 10, CV(GR2), Wrap='=false', TabIndex='=-1', Visible=vis)},
        {f'{P}_lblPage': lbl(f'={page_n}', 1110, 30, 204, 24, 11, CV(NOIR), '=FontWeight.Bold', Align='=Align.Right', TabIndex='=-1', Visible=vis)},
        {f'{P}_lblIdent': lbl(f'={ident}', 909, 50, 410, 28, 13, CV(NOIR), '=FontWeight.Bold', Wrap='=false', TabIndex='=-1', Visible=vis)},
        B23.gal(f'{P}_galLignes', items, 40, 236, 1286, S_PAGE * 34, 34, tpl, AccessibleLabel='="Lignes de la feuille de tournée, page " & gInc.Page',
                Visible=vis, ShowScrollbar='=false', Fill=CV('#FFFFFF')),
        {f'{P}_imgTrouve': img('=' + fx(_uri(trouve_svg())), 40, f'236 + {nb_page} * 34', 1286, 94, ImagePosition='=ImagePosition.Fit', Visible=vis,
                               AccessibleLabel='="Trouvé sur place, absent de la liste : deux lignes à remplir (code lu sur l\'appareil, local, type, cases, remarque)"')},
        {f'{P}_lblPied': lbl(f'={ident} & " · " & {page_n}', 900, 732, 426, 20, 9, CV(NOIR), '=FontWeight.Bold', Align='=Align.Right', Wrap='=false', TabIndex='=-1',
                             Visible=vis)},
        {f'{P}_lblEtat': lbl(f'=If(IsBlank(gInc.Bloc), "Aucun bloc choisi : ouvrez la feuille depuis la coupe ou un étage.", {ERR}, '
                             '"Extincteurs non lus : la lecture de la liste a échoué ; aucune feuille n\'est préparée.", !IsBlank(locErrNoms), locErrNoms, '
                             '"Préparation de la feuille…")', 40, 250, 900, 40, 11, CV(NOIR), Visible=f'=!({pret})', Live='=Live.Polite', TabIndex='=-1')},
        {f'{P}_lblTrop': lbl(f'="Feuille plus longue que {KMAX} pages : les lignes suivantes ne sont pas imprimées ; choisir une portée plus étroite."', 40, 712, 860, 14, 9,
                             CV(NOIR), '=FontWeight.Semibold', Visible=f'={pret} && !IsEmpty(Filter(colIncTour, Por = {PORTEE} && Page = 99))', TabIndex='=-1')},
    ]
    # outils (masqués à l'impression, comme Scr_HistA4) : retour, portées, pages, imprimer
    bt = lambda nom, texte, x, w, action, etiquette, vis_o='=!locImpr', sel='false': {nom: lbl(
        texte, x, 0, w, 26, 10, f'=If({sel}, gPal.Marque, gPal.Blanc)', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0', Fill=f'=If({sel}, gPal.Blanc, gPal.Transparent)',
        HoverFill=SV, PressedFill=AP, TabIndex='=0', OnSelect=action, Tooltip=etiquette, Visible=vis_o, Wrap='=false', FocusedBorderColor='=gPal.Chaud')}
    choix = lambda p: f'=Set(gInc, Patch(gInc, {{Portee: "{p}", Page: 1}}))'
    n_et = f'CountRows(Filter(colIncExt, Bu = {CLE} && Nature <> "V"))'
    n_bv = f'CountRows(Filter(colIncExt, StartsWith(Bu, {CLEB}) && Nature <> "V"))'
    n_bt = f'CountRows(Filter(colIncExt, StartsWith(Bu, {CLEB})))'
    n_et_t = f'CountRows(Filter(colIncExt, Bu = {CLE}))'
    outils = [
        {f'{P}_rectOutils': rect(0, 0, 1366, 26, '=gPal.Marque', Visible='=!locImpr')},
        bt(f'{P}_lblRetour', '="‹  Retour"', 8, 84, '=Back(ScreenTransition.None)', '="Revenir à l\'écran précédent"'),
        {f'{P}_lblConseil': lbl('="A4 paysage, « Ajuster à la page », marges minimales · une page par impression"', 100, 0, 470, 26, 9, '=gPal.Blanc', Wrap='=false',
                                Visible='=!locImpr', TabIndex='=-1')},
        bt(f'{P}_lblPorE', f'="étage " & gInc.Etage & With({{n: {n_et}, t: {n_et_t}}}, If(t = 0, " : aucune fiche", n = 0, " : toutes Ok", " · " & n))', 576, 154, choix('etage'), '="Portée : cet étage, fiches à vérifier"',
           f'=!locImpr && {LU} && !IsBlank(gInc.Etage)', f'{PORTEE} = "etage"'),
        bt(f'{P}_lblPorB', f'="bloc " & gInc.Bloc & With({{n: {n_bv}, t: {n_bt}}}, If(t = 0, " : aucune fiche", n = 0, " : toutes Ok", " à vérifier · " & n))', 734, 170, choix('bloc'), '="Portée : bloc, fiches à vérifier"', f'=!locImpr && {LU}', f'{PORTEE} = "bloc"'),
        bt(f'{P}_lblPorT', f'="bloc " & gInc.Bloc & With({{n: {n_bt}}}, If(n = 0, " : aucune fiche", ", toutes · " & n))', 908, 150, choix('toutes'), '="Portée : bloc, toutes les fiches"', f'=!locImpr && {LU}', f'{PORTEE} = "toutes"'),
        bt(f'{P}_lblPrec', '="‹"', 1062, 30, '=Set(gInc, Patch(gInc, {Page: Max(1, gInc.Page - 1)}))', '="Page précédente"', '=!locImpr && gInc.Page > 1'),
        {f'{P}_lblPages': lbl(f'="page " & gInc.Page & " / " & {NPAGES}', 1092, 0, 80, 26, 10, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr', TabIndex='=-1')},
        bt(f'{P}_lblSuiv', '="›"', 1172, 30, f'=Set(gInc, Patch(gInc, {{Page: Min({NPAGES}, gInc.Page + 1)}}))', '="Page suivante"', f'=!locImpr && gInc.Page < {NPAGES}'),
        # arbitrage 11 (leçon 3) : l'image, posée avant l'étiquette, porte le fond blanc et le signe (marges) ; l'étiquette cliquable est transparente
        {f'{P}_imgImprimer': img('=Ico2C("x_imprimer", gPal.HxMarque, gPal.HxChaud)', 1220, 0, 140, 26, Fill='=gPal.Blanc', PaddingLeft='=12', PaddingTop='=5',
                                 PaddingBottom='=5', PaddingRight='=112', Visible=f'=!locImpr && {pret}')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', 1220, 0, 140, 26, 10, '=gPal.Marque', '=FontWeight.Semibold', PaddingLeft='=30', Fill='=gPal.Transparent', HoverFill=SV,
                                 PressedFill=AP, TabIndex='=0', OnSelect='=UpdateContext({locImpr: true}); Print()', Tooltip='="Imprimer cette page de la feuille"',
                                 Visible=f'=!locImpr && {pret}', FocusedBorderColor='=gPal.Chaud', Wrap='=false')},
        {f'{P}_tmrImpr': miha.C('Timer@2.1.0', {'Duration': '=4000', 'Start': '=locImpr', 'AutoStart': '=false', 'Repeat': '=false',
                                                 'OnTimerEnd': '=UpdateContext({locImpr: false})', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]
    prep = (f'=If(IsBlank(gPal.Fond), Set(gSombre, true); Set(gPal, PalSombre); If(IsBlank(gNav.Metier), Set(gNav, NavVide()))); Set(gRail, false); '
            f'UpdateContext({{locImpr: false, locErrNoms: ""}}); {CHARGER}; '
            'If(!IsBlank(gInc.Bloc), If(IsBlank(gInc.Portee) || (gInc.Portee = "etage" && IsBlank(gInc.Etage)), Set(gInc, Patch(gInc, {Portee: "bloc"}))); '
            f'Set(gInc, Patch(gInc, {{Page: 1}})); IfError({LIRE_BLOC}; {CALC_TOUR}; Clear(colTmp); UpdateContext({{locErrNoms: ""}}), Clear(colTmp); Clear(colIncTour); '
            'UpdateContext({locErrNoms: "Les noms des locaux n\'ont pas pu être lus dans HEL-ISE. Détail : " & FirstError.Message})))')
    e = {'Properties': {'Fill': CV('#FFFFFF'), 'OnVisible': prep}, 'Children': B23.T20.insecables(sheet + outils)}
    return miha.emit_screen('Scr_IncTournee', e)


ECRANS = {'Scr_IncAccueil': accueil, 'Scr_IncEtage': etage, 'Scr_IncTournee': tournee}
# lot INC-2 : écran de la fiche (rounds/INC/CODE/C/inc_fiche.py), importé ici pour que l'assemblage le reprenne avec les autres
sys.path.insert(0, os.path.join(ICI, '..', 'C'))
ECRANS['Scr_IncFiche'] = lambda: __import__('inc_fiche').fiche()


# ================================================================ entrée du module depuis le rail des autres écrans (PATCH.md §2)
BRANCHE_INC = ('ThisItem.Cle = "incendie" && ThisItem.Pret, Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); '
               'Navigate(Scr_IncAccueil, ScreenTransition.None), ')
RAIL_AVANT = ', !ThisItem.Site, Set(gMsg, ThisItem.Titre & '
RAIL_APRES = ', ' + BRANCHE_INC + RAIL_AVANT[2:]
# Scr_Pole et Scr_Site (relecture INC-1, constat 6) : seuls écrans partagés où gNav.Metier vaut « incendie » ; la branche passe AVANT
# « ThisItem.Cle = gNav.Metier, false », sinon « Sécurité incendie » n'y ferait rien. Ces deux écrans sont collés en entier.
METIER_AVANT = ', ThisItem.Cle = gNav.Metier, false' + RAIL_AVANT
METIER_APRES = ', ' + BRANCHE_INC + METIER_AVANT[2:]
ECRANS_METIER = ('Scr_Pole', 'Scr_Site')


def rail_vers_accueil(y, nom=None):
    """YAML d'un écran de l'appli assemblée : dans le rail (choix_metier de tools/miha_t12.py, choix_module de rounds/T20/F/t20.py),
    « Sécurité incendie », quand elle est prête (MenuMetiers.Pret), ouvre Scr_IncAccueil, seulement sur les lignes qui ne mènent pas
    déjà à Scr_IncAccueil. Sur Scr_Pole et Scr_Site, la branche est posée avant « ThisItem.Cle = gNav.Metier, false » (METIER_AVANT) ;
    ailleurs, juste avant « !ThisItem.Site » (RAIL_AVANT, après « ThisItem.Cle = gNav.Metier, false » ou la branche « projets »),
    inchangé. L'écran est lu dans la 2e ligne du YAML (« Screens: » puis «   Scr_xxx: ») si nom n'est pas donné. Appliqué au YAML
    assemblé (comme env_tdb.site) et non au générateur : les essais des chaînes v9/v10 (T21 B, T23 C) refusent un Navigate vers un
    écran qu'elles n'ont pas. Rend (yaml, nombre de formules modifiées)."""
    if nom is None:
        m = re.search(r'^  (Scr_\w+):', y, re.M)
        nom = m.group(1) if m else ''
    n, out = 0, []
    for ligne in y.split('\n'):
        if RAIL_AVANT in ligne and 'Scr_IncAccueil' not in ligne:
            if nom in ECRANS_METIER and METIER_AVANT in ligne:
                n += ligne.count(METIER_AVANT)
                ligne = ligne.replace(METIER_AVANT, METIER_APRES)
            else:
                n += ligne.count(RAIL_AVANT)
                ligne = ligne.replace(RAIL_AVANT, RAIL_APRES)
        out.append(ligne)
    return '\n'.join(out), n


def points(y):
    """Règle de complexité mesurée dans Studio (rounds/ENV/CODE/REVUE_P2.md §2) : 1 par contrôle, 6 par galerie, x5 dans une galerie."""
    import yaml
    d = yaml.safe_load(y)

    def pts(enf, prof=0):
        t = n = 0
        for c in enf or []:
            for _, v in c.items():
                g = v.get('Control', '').startswith('Gallery')
                t += (6 if g else 1) * 5 ** prof
                n += 1
                a, b = pts(v.get('Children'), prof + (1 if g else 0))
                t += a
                n += b
        return t, n
    (e,) = d['Screens'].values()
    return pts(e.get('Children'))


if __name__ == '__main__':
    import yaml
    OUT = os.path.join(ICI, 'sortie')
    os.makedirs(OUT, exist_ok=True)
    for nom, f in ECRANS.items():
        y = E.bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w', encoding='utf-8').write(y)
        t, n = points(y)
        print(f'{nom:16} {n:4} contrôles {t:4} points  {len(y):7} caractères')
