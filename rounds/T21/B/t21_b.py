"""MIHA, T21, table B, version 3 finale (tour 3) : module Projets, lot 2 — Planning, Atlas, File de travail (Scr_ProjPlanning,
Scr_ProjAtlas, Scr_ProjFile).

Contrat (rounds/T21/A/PROPOSITION.md §4, arbitrages rounds/T21/X/ARBITRAGE_1.md et ARBITRAGE_2.md) : B CONSOMME la couche de A.
  Lus : colProj, gProj, gProjLu, gProjEtat, gProjDroit, gProjParamErreur, colParam (Cle, Valeur) ; tables ProjSites, ProjTableau
        (Retrait), ProjRegles ; fonctions de A (CONTRAT_FX, vérifiées à la génération) ; barre_vues, lue_relire et SITES du générateur
        de A, importé par chemin (A_CHEMIN).
  Écrits : seulement gProj.Site, Bassin, Phase, Regle (retirée) et Vue, par Set(gProj, Patch(gProj, {…})), après ProjetsCharger(false)
           qui crée gProj (A). Aucune écriture SharePoint, aucune collection.
  Ajoutés : noms préfixés Pla, Atl, Fil (App.Formulas) ; contrôles pla_, atl_, fil_ ; variables de contexte locPla*, locFil*.
Expose : formules(en) -> en ; ecran(nom, yaml) -> yaml (aucun écran existant retouché) ; nouveaux() -> [(nom, yaml)].
Syntaxe en-US (T.to_fr convertit). Réutilise rounds/T20/F/t20.py (en-tête, rail, voile, insécables) par import de chemin."""
import importlib.util
import json
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, H, fx_str  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T20 = _charge('t20_lu_par_t21b', '/home/claude/norah/rounds/T20/F/t20.py')
A_CHEMIN = '/home/claude/norah/rounds/T21/A/t21_a.py'
_A = []


def couche_a():
    """Générateur de la table A (barre de vues partagée) ; chargé une fois, à la demande."""
    if not _A:
        _A.append(_charge('t21_a_lu_par_t21b', A_CHEMIN))
    return _A[0]

CARTE = json.load(open('/home/claude/norah/rounds/T17/C/carte_simplifiee.json', encoding='utf-8'))

# ====================================================================== noms
ECRANS = ('Scr_ProjPlanning', 'Scr_ProjAtlas', 'Scr_ProjFile')
PREFIXES = ('pla', 'atl', 'fil')
VARS = ('locPlaEch', 'locPlaVue', 'locPlaGrp', 'locPlaPerim', 'locPlaClo', 'locFilOnglet', 'locFilPerim', 'locFilEcarts')
FX = ('PlaN', 'PlaPluriel', 'PlaSite', 'PlaTrimDebut', 'PlaTrimFin', 'PlaTrimIdx', 'PlaEchCle', 'PlaEchGroupe', 'PlaEchLib', 'PlaEchCourt', 'PlaD0', 'PlaD1',
      'PlaParamMois', 'PlaSvgLigne', 'PlaSvgAxe', 'PlaSvgGrille', 'PlaSvgMarque', 'AtlPositions', 'AtlCommunes', 'AtlFondD', 'AtlFondSombre',
      'AtlFondClair', 'AtlTCarte', 'AtlRayon', 'AtlCoul', 'AtlPastille', 'AtlCarteSvg', 'FilCharger', 'FilOnglets')
CONTRAT_FX = ('ProjetsCharger', 'ProjPhaseRang', 'ProjEnCours', 'ProjRegle', 'ProjRegleOk', 'ProjRegleTitre', 'ProjRegleTexte', 'ProjRegleMotif',
              'ProjAmpleur', 'ProjMontant', 'ProjEur', 'ProjEurSigne', 'ProjCourt', 'ProjCouv', 'ProjDate', 'ProjSiteNom', 'ProjSiteSous',
              'ProjBassin', 'ProjFinDepassee', 'ProjFmProvisoire', 'ProjOrdre', 'ProjOrdreRegle', 'ProjCransSvg', 'ProjCransTexte',
              'ProjFraicheur', 'ProjFraicheurAide', 'ProjFraicheurDetail', 'ProjPorteeNom', 'ProjEcartTexte',
              'ProjDatesKo', 'ProjDatesTexte', 'ProjCherche', 'ProjEurExact')
CONTRAT_TABLES = ('ProjSites', 'ProjTableau')
CONTRAT_VAR = ('colProj', 'gProj', 'gProjLu', 'gProjEtat', 'gProjDroit', 'gProjParamErreur', 'colParam')
CHAMPS_PROJ = ('ID', 'Num', 'FM', 'Intitule', 'Phase', 'Site', 'Bassin', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin', 'SuiviAu',
               'Source', 'Le')
CHAMPS_GPROJ = ('Site', 'Bassin', 'Phase', 'Regle', 'Vue')
PHASES = ('Faisabilité', 'Programmation', 'Projet', 'Exécution')
CLOTURE = 'Clôturé'
NB = ' '

# positions schématiques de la carte (T17 C, carte_simplifiee.json) ; noms, villes, bassins et ordre : ProjSites de A (arbitrage 2).
# CON décalé de (262, 320) à (268, 326) : les bulles KEN et CON ne se chevauchent plus (D20).
DECALAGE = {'CON': (268, 326)}
POSITIONS = [(c['Site'],) + DECALAGE.get(c['Site'], (c['x'], c['y'])) + (c['cote'] == 'g',) for c in CARTE['sites']]


# ====================================================================== morceaux de formules
YR = 122                          # ligne des filtres (phase, hôpital ou bassin, point d'attention), sous le sous-titre
PRET = 'gProjEtat = "pret"'
REGLE_NC = '(!IsBlank(gProj.Regle) && !ProjRegleOk(gProj.Regle))'     # point d'attention posé au pilotage, réglage illisible


def nc(n_fx):
    """Un compte filtré par le point d'attention posé : « n. c. » (case de moins de 60 px, info-bulle « non calculé ») s'il n'est pas
    calculable, jamais 0 (arbitrages 6 et 7)."""
    return f'If({REGLE_NC}, "n. c.", "" & {n_fx})'


F_SITE = '(IsBlank(gProj.Site) || Site = gProj.Site)'
F_BASSIN = '(IsBlank(gProj.Bassin) || Bassin = gProj.Bassin)'
F_PHASE = '(IsBlank(gProj.Phase) || Phase = gProj.Phase)'
F_REGLE = '(IsBlank(gProj.Regle) || ProjRegle(gProj.Regle, ThisRecord))'
MC = 'PlaParamMois("Projets.ClotureRecenteMois")'
MH = 'Coalesce(PlaParamMois("Projets.PlanningHorizonMois"), 0)'
SANS_FILTRE_CLO = 'IsBlank(gProj.Phase) && IsBlank(gProj.Regle)'      # les clôturés ne se montrent que sans filtre de phase ni de règle
# gProj : créé par ProjetsCharger de A (B2) ; B ne pose que la vue, après la lecture ; le voile gCharge est celui de A (B5)
VUE_GPROJ = 'Set(gProj, Patch(gProj, {{Vue: "{vue}"}}))'
LIRE = 'ProjetsCharger(true)'
LIRE_SI = 'ProjetsCharger(false)'
NAV_PILOTAGE = '=Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None, {locProjet: "", locOnglet: "", locRetour: ""})'
PERIM_LIB = 'ProjPorteeNom(gProj.Site, gProj.Bassin, "")'      # « Jolimont », « Bassin Est », « Total HELORA » (A ; arbitrage 8)
NOM_SITE = 'PlaSite(ThisItem.Site)'
ORDRE_SITE = 'Coalesce(LookUp(ProjSites, Code = {s}, Ordre), 99)'
# date du suivi : la phrase de A (ProjFraicheur : suivi budgétaire au …, dernière mise à jour dans MIHA), sur la portée affichée
SUIVI = 'ProjFraicheur({t})'
CLO_TOUS = f'Filter(colProj, Phase = "{CLOTURE}" && {F_SITE} && {F_BASSIN})'


def perim(site=True, bassin=True, phase=True, regle=True, extra=None):
    """Projets en cours de colProj filtrés par gProj (les filtres demandés) ; extra : condition de plus."""
    c = ['ProjEnCours(Phase)'] + [f for f, ok in ((F_SITE, site), (F_BASSIN, bassin), (F_PHASE, phase), (F_REGLE, regle)) if ok]
    if extra:
        c.append(extra)
    return f'Filter(colProj, {" && ".join(c)})'


def nav_projet(onglet_fx, retour):
    return (f'=Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None, {{locProjet: ThisItem.Num, locOnglet: {onglet_fx}, '
            f'locRetour: "{retour}"}})')


def l2(w, taille=10):
    """Largeur estimée permise pour deux lignes (LargeurTexte, perte au retour à la ligne 15 %, marge 10 %) : comme T20 (DESC3)."""
    return int(2 * (w - 5) * 0.8 / 1.1)


def gal(nom, items, x, y, w, h, ts, tpl, horiz=False, **kw):
    p = {'Items': items, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'TemplateSize': f'={ts}', 'TemplatePadding': '=0',
         'ShowScrollbar': '=false' if horiz else '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0'}
    p.update(kw)
    return {nom: C('Gallery@2.15.0', p, tpl, 'Horizontal' if horiz else 'Vertical')}


def lien(P, nom, x, y, w, h, texte, onselect, label, align='Align.Left', taille=10, **vis):
    """Lien texte (souligné) avec une vraie surface de clic : texte dessous, surface au-dessus (même dessin que T20)."""
    return [{f'{P}_lbl{nom}': lbl(texte, x, y, w, h, taille, '=gPal.AccentTexte', Underline='=true', Align=f'={align}', Wrap='=false',
                                  PaddingRight='=0', **vis)},
            {f'{P}_btn{nom}': bouton(x, y, w, h, onselect, label, HoverFill=miha.SURVOL, PressedFill=miha.APPUI, **vis)}]


def poser(P, nom, x, y, w, h, retour, taille, vis):
    """T22, tour 2 : lien « Poser les dates » d'une ligne (poser_dates de A : Scr_ProjMaj, nature « Dates du projet » déjà choisie).
    Placé après la surface de clic de la ligne : il reste au-dessus d'elle (miha._premier_plan s'arrête au premier contrôle cliquable)."""
    return lien(P, nom, x, y, w, h, '="Poser les dates"', '=Set(gMsg, ""); ' + couche_a().poser_dates('ThisItem.Num', retour),
                '="Poser les dates du projet " & ThisItem.Num & " : mise à jour, nature Dates du projet"', align='Align.Right',
                taille=taille, Visible='=' + vis)


def crans(P, nom, x, y, phase='ThisItem.Phase', clo='false', **vis):
    """Phase lisible par la position : 4 crans d'une seule teinte (ProjCransSvg de A), toujours suivis du mot ; gris pour un clôturé."""
    return [{f'{P}_img{nom}': img(f'=ProjCransSvg({phase}, If({clo}, gPal.HxEncre2, gPal.HxAccentTexte), gPal.HxTraitFort)', x, y, 37, 8,
                                  AccessibleLabel=f'=ProjCransTexte({phase})', **vis)}]


# ====================================================================== pièces communes aux trois écrans
def barre_vues(P, actif):
    """Haut commun aux quatre écrans (D10) : barre des vues de A (arbitrage 2 ; « File de travail » visible par tous, arbitrage 1),
    « Liste lue le … · Relire » de A au bout de la ligne du sous-titre (lue_relire), Paramètres à droite. Pas d'export : seulement au
    pilotage dans ce lot (arbitrage 11)."""
    A = couche_a()
    barre = A.barre_vues(P, actif)
    # T22 (C13) : survol et appui translucides des quatre surfaces de la barre ; fait par A dans barre_vues depuis son TR1 (mon correctif
    # du TR1, devenu sans effet, est retiré au tour 2 ; l'essai le vérifie toujours)
    ch = barre + A.lue_relire(P, relire=LIRE + (f'; {FIL_CHARGER}' if P == 'fil' else ''))
    ch += [{f'{P}_btnParam': bouton(1314, 68, 36, 36, '=Set(gMsg, ""); Navigate(Scr_ProjParam, ScreenTransition.None)',
                                    '="Paramètres du module Projets"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                    Tooltip='="Paramètres du module"')},
           {f'{P}_imgParam': img('=IcoSvg("reglages", gPal.HxEncre, false)', 1323, 77, 18, 18)}]
    return ch


def haut(P, titre, sous_fx):
    """Titre, puis sous-titre court (jusqu'à « Liste lue le » de A) : ProjFraicheur de A, même phrase sur les quatre écrans ;
    détail (ProjFraicheurDetail) et origine des dates (ProjFraicheurAide) au survol (arbitrage 2.3 et 2.4, D24, F18)."""
    # T22 (TOP R6, filtre oublié) : la portée choisie (hôpital ou bassin) est dans le titre, pas seulement dans le fil d'Ariane
    return [{f'{P}_lblTitre': lbl(f'="{titre}" & If(IsBlank(gProj.Site) && IsBlank(gProj.Bassin), "", " · " & {PERIM_LIB})', 72, 62, 640, 36, 21,
                                  '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
            {f'{P}_lblSous': lbl('=' + sous_fx, 72, 102, 1022, 20, 10, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite',
                                 Tooltip=f'=If({PRET}, ProjFraicheurDetail({perim()}) & ". " & ProjFraicheurAide(), "")')}]


def sous_commun():
    """Sous-titre court, le même sur les quatre écrans (arbitrage 2.3, D24) : la phrase de fraîcheur de A sur les projets affichés
    (portée, phase, point d'attention) ; le détail est dans l'info-bulle (ProjFraicheurAide). Point d'attention non calculable : dit."""
    return sous_etat(f'If({REGLE_NC}, "Point d\'attention " & gProj.Regle & " non calculé : réglage illisible", {SUIVI.format(t=perim())})')


def sous_etat(fx_pret):
    return f'If({PRET}, {fx_pret}, gProjEtat = "erreur", "Liste des projets : lecture impossible", "Liste des projets : lecture en cours…")'


def _lt(t, taille=11, gras=True):
    """LargeurTexte (App.Formulas) calculée à la génération, pour un libellé fixe ; + 10 % de marge (police réelle)."""
    s = sum(0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
            0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53 for c in t)
    return int(taille * 1.3333 * (1.06 if gras else 1) * s * 1.1) + 1


def onglets(P, nom, x0, y, defs, sel_fx, onsel_fx, label_fx, vis, h=30, gras_n=False, wn=40, titres=None):
    """Onglets soulignés de largeur ajustée au libellé (fixe) : (clé, libellé, compte) ; le compte est une formule. wn : largeur du compte ;
    titres : {clé : formule du nom complet} (info-bulle et nom accessible d'un onglet au libellé court)."""
    ch, x = [], x0
    titres = titres or {}
    for i, (cle, lib, n_fx) in enumerate(defs):
        w = _lt(lib) + 16 + wn
        sel = sel_fx.format(cle=cle)
        n_acc = f'Substitute({n_fx}, "n. c.", "non calculé")'
        t_fx = titres.get(cle, f'"{lib}"')
        ch += [{f'{P}_btn{nom}{i}': bouton(x, y, w, h, onsel_fx.format(cle=cle), label_fx.format(lib=lib, n=n_acc, sel=sel).replace(
                                           f'"File {lib} : "', f'"File " & {t_fx} & " : "'), Visible=vis,
                                           Tooltip=f'={t_fx} & If({n_fx} = "n. c.", " : non calculé", "")' if cle in titres else
                                           f'=If({n_fx} = "n. c.", "{lib} : non calculé", "")')},
               {f'{P}_lbl{nom}{i}': lbl(f'="{lib}"', x + 8, y, _lt(lib) + 4, h, 11, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                                        f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0', Visible=vis)},
               {f'{P}_lbl{nom}N{i}': lbl(f'={n_fx}', x + 12 + _lt(lib), y, wn, h, 11 if gras_n else 10, '=gPal.Encre' if gras_n else '=gPal.Encre2',
                                         '=FontWeight.Semibold' if gras_n else None, Wrap='=false', PaddingRight='=0', Visible=vis)},
               {f'{P}_rect{nom}Sel{i}': rect(x + 4, y + h - 3, w - 8, 3 if h > 30 else 2, '=gPal.AccentTexte', Visible=f'{vis} && {sel}')}]
        x += w
    return ch, x


def onglets_phase(P):
    """Onglets de phase (gProj.Phase, partagé avec le pilotage) ; nombres sur le périmètre choisi (hôpital ou bassin, règle)."""
    b = perim(phase=False)
    defs = [('', 'Toutes', nc(f'CountRows({b})'))] + [(ph, ph, nc(f'CountIf({b}, Phase = "{ph}")')) for ph in PHASES]
    ch, x = onglets(P, 'OngPhase', 118, YR, defs, 'Coalesce(gProj.Phase, "") = "{cle}"', '=Set(gProj, Patch(gProj, {{Phase: "{cle}"}}))',
                    '="Phase {lib}, " & {n} & " projets en cours" & If({sel}, ", filtre actif", "")', f'={PRET}')
    assert x <= 784, x
    return [{f'{P}_lblPhaseT': lbl('="Phase"', 72, YR, 46, 30, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={PRET}')}] + ch


def perimetre(P, var):
    """Choix de l'hôpital ou du bassin (gProj.Site, gProj.Bassin) : bouton et liste déroulante dessinée (12 lignes au plus)."""
    b = perim(site=False, bassin=False)
    # ordre et retraits du tableau du pilotage (ProjTableau de A) : Bassin Est puis ses hôpitaux, Bassin Ouest puis les siens, HEL sans retrait
    items = ('=With({b: ' + b + ', nc: ' + REGLE_NC + '}, Ungroup(Table({T: Table({Site: "", Bassin: "", Lib: LookUp(ProjTableau, Type = "total", Nom), '
             'N: If(nc, "n. c.", "" & CountRows(b)), Niv: 0})}, '
             '{T: ForAll(Filter(ProjTableau, Type <> "total") As l, {Site: If(l.Type = "site", l.Code, ""), Bassin: If(l.Type = "bassin", l.Code, ""), '
             'Lib: If(l.Type = "site", PlaSite(l.Code), l.Nom), N: If(nc, "n. c.", "" & If(l.Type = "site", CountIf(b, Site = l.Code), '
             'CountIf(b, Bassin = l.Code))), '
             'Niv: If(l.Retrait, 1, 0)})}), T))')
    sel = 'Coalesce(gProj.Site, "") = ThisItem.Site && Coalesce(gProj.Bassin, "") = ThisItem.Bassin'
    principal = [
        {f'{P}_rectPerimSep': rect(788, YR + 5, 1, 20, '=gPal.Trait', Visible=f'={PRET}')},
        {f'{P}_lblPerimT': lbl('="Hôpital"', 798, YR, 58, 30, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={PRET}')},
        {f'{P}_btnPerim': bouton(858, YR, 200, 30, f'=UpdateContext({{{var}: !{var}}})',
                                 f'="Hôpital ou bassin : " & {PERIM_LIB} & If({var}, ", liste ouverte : choisir une ligne, ou appuyer ici pour '
                                 'la fermer", ", liste fermée : appuyer pour l\'ouvrir")', BorderColor='=gPal.Bouton',
                                 BorderThickness='=1', Visible=f'={PRET}')},
        {f'{P}_lblPerim': lbl('=' + PERIM_LIB, 870, YR, 160, 30, 11, '=gPal.Encre', Wrap='=false', Visible=f'={PRET}')},
        {f'{P}_imgPerim': img('=IcoSvg("suivant", gPal.HxEncre2, false)', 1034, YR + 7, 16, 16, Visible=f'={PRET}')},
    ]
    tpl = [
        {f'{P}_btnPerimL': bouton(0, 0, 260, 30, f'=Set(gProj, Patch(gProj, {{Site: ThisItem.Site, Bassin: ThisItem.Bassin}})); '
                                                 f'UpdateContext({{{var}: false}})',
                                  f'=ThisItem.Lib & ", " & Substitute(ThisItem.N, "n. c.", "non calculé") & " projets en cours" & '
                                  f'If({sel}, ", choix actuel", "")')},
        {f'{P}_lblPerimL': lbl('=ThisItem.Lib', '12 + ThisItem.Niv * 14', 0, 180, 30, 11, '=gPal.Encre',
                               f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
        {f'{P}_lblPerimN': lbl('=ThisItem.N', 200, 0, 48, 30, 10, '=gPal.Encre2', Align='=Align.Right', PaddingRight='=0',
                               Tooltip='=If(ThisItem.N = "n. c.", "non calculé", "")')},
        {f'{P}_rectPerimBarre': rect(0, 0, 3, 30, '=gPal.AccentTexte', Visible=f'={sel}')},
    ]
    ouvert = f'={var} && {PRET}'
    liste = [
        # voile de fermeture : une étiquette (pas un rectangle cliquable, que l'outil remonterait au-dessus de la liste)
        {f'{P}_lblPerimVoile': lbl('=""', 0, 0, W, H, 10, '=gPal.Encre', OnSelect=f'=UpdateContext({{{var}: false}})', TabIndex='=-1',
                                   Visible=ouvert)},
        {f'{P}_rectPerimListe': rect(858, YR + 32, 262, 'CountRows(' + f'{P}_galPerim.AllItems) * 30 + 8', '=gPal.Surface',
                                     BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=ouvert)},
        gal(f'{P}_galPerim', items, 859, YR + 36, 260, 'CountRows(Self.AllItems) * 30', 30, tpl, ShowScrollbar='=false', Visible=ouvert,
            TabIndex='=0',
            AccessibleLabel='="Choisir un hôpital ou un bassin"'),
    ]
    return principal, liste


def puce_regle(P, x, w=230):
    """Filtre « point d'attention » posé au pilotage (gProj.Regle) : visible ici aussi, nommé, retirable ; « non calculé » si son réglage
    est illisible (jamais une liste vide présentée comme « aucun projet »)."""
    vis = f'={PRET} && !IsBlank(gProj.Regle)'
    return [{f'{P}_rectRegle': rect(x, YR + 2, w, 26, '=gPal.Actif', BorderColor='=gPal.AccentTexte', BorderThickness='=1', Visible=vis)},
            {f'{P}_lblRegle': lbl('=gProj.Regle & " · " & If(ProjRegleOk(gProj.Regle), ProjRegleTitre(gProj.Regle), "non calculé")',
                                  x + 8, YR + 2, w - 34, 26, 10, '=If(ProjRegleOk(gProj.Regle), gPal.Encre, gPal.Danger)', Wrap='=false',
                                  Tooltip='="Point d\'attention " & gProj.Regle & " · " & ProjRegleTitre(gProj.Regle) & ", filtre posé au pilotage : " & '
                                          'If(ProjRegleOk(gProj.Regle), ProjRegleTexte(gProj.Regle), "non calculé, réglage illisible")',
                                  Visible=vis)},
            {f'{P}_btnRegle': bouton(x + w - 26, YR + 2, 26, 26, '=Set(gProj, Patch(gProj, {Regle: ""}))',
                                     '="Retirer le filtre point d\'attention " & gProj.Regle', Visible=vis)},
            {f'{P}_imgRegle': img('=IcoSvg("fermer", gPal.HxEncre, false)', x + w - 21, YR + 7, 16, 16, Visible=vis)}]


REGLE_NC_TXT = ('"Point d\'attention " & gProj.Regle & " non calculé : son réglage est illisible ou absent dans « MIHA - Paramètres ». Aucun projet '
                'n\'est listé à sa place ; retirez le filtre, ou demandez à un administrateur de corriger le réglage."')


def etat_lecture(P, x, y, w):
    """Lecture en cours, impossible, ou jamais lancée : aucun nombre affiché à la place, et un moyen de relancer."""
    vis = f'=!({PRET})'
    return [
        {f'{P}_lblEtatT': lbl('=If(gProjEtat = "erreur", "Lecture impossible", gProjEtat = "lecture", "Lecture de la liste des projets…", '
                              '"Liste des projets non lue")', x, y, w, 30, 15, '=If(gProjEtat = "erreur", gPal.Danger, gPal.Encre)',
                              '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', Visible=vis)},
        {f'{P}_lblEtatTexte': lbl('=If(gProjEtat = "erreur", "La Liste des projets n\'a pas pu être lue (réseau, droits ou liste indisponible). '
                                  'Aucun projet n\'est affiché et aucun nombre n\'est supposé à leur place.", gProjEtat = "lecture", '
                                  '"Liste des projets, site masterplan.", "La lecture n\'a pas été lancée ou n\'a pas abouti : aucun nombre '
                                  'n\'est affiché.")', x, y + 34, w, 60, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                                  PaddingTop='=0', Visible=vis)},
    ] + lien(P, 'Reessayer', x, y + 100, 180, 32, '=If(gProjEtat = "erreur", "Réessayer", "Lire la liste")',
             '=' + LIRE + (f'; {FIL_CHARGER}' if P == 'fil' else ''),
             '="Lire la Liste des projets dans SharePoint"', taille=11, Visible='=gProjEtat <> "pret" && gProjEtat <> "lecture"')


def _rail_b(P, nom):
    """Rail du module (T20.rail_module) ; « Projets » y mène au pilotage SANS projet ouvert : sans ce contexte, une vue projet
    ouverte plus tôt dans Scr_Projets (locProjet) réapparaîtrait à la place du pilotage."""
    ch = T20.rail_module(P, nom)
    n = 0
    for _, c in T20._tous(ch):
        for k, v in list(c['Properties'].items()):
            if isinstance(v, str) and 'Navigate(Scr_Projets, ScreenTransition.None)' in v:
                n += v.count('Navigate(Scr_Projets, ScreenTransition.None)')
                c['Properties'][k] = v.replace('Navigate(Scr_Projets, ScreenTransition.None)', NAV_PILOTAGE[1:].split('; ', 1)[1])
    assert n == 2, f'rail : {n} retours vers Scr_Projets'
    return ch


def ecran_b(nom, P, ch, fil, vis_extra, vue):
    """Fil d'Ariane : Projets ⊢ <vue> ⊢ <portée> (D10) ; « <vue> » retire le filtre d'hôpital ou de bassin."""
    ch = T20.insecables(ch)
    crumbs = [('"Projets"', NAV_PILOTAGE), (f'"{fil}"', '=Set(gProj, Patch(gProj, {Site: "", Bassin: ""}))'), (PERIM_LIB, None)]
    ch += statut(P, 32, 128) + T20.entete_module(P, crumbs) + _rail_b(P, nom)
    # T22 (remarque commune 5) : « Aller à » cherche d'abord les projets (n° avec ou sans zéros, N° FM, mots de l'intitulé), même
    # comportement que le pilotage : aller_projets et ProjCherche de A ; un projet trouvé s'ouvre avec locRetour = cette vue
    # ARBITRE_2 décision 3 : un projet trouvé s'ouvre sur « Dates et suivi », comme depuis les listes de B
    couche_a().aller_projets(P, ch, retour=vue, onglet='"dates"')
    vis = T.ecran_vis('Set(gRail, false)', LIRE_SI, VUE_GPROJ.format(vue=vue), vis_extra)
    # T22 (contrat de A pour aller_projets) : la liste des projets trouvés est vidée en quittant l'écran
    ecran = T20._voile(nom, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis, 'OnHidden': '=Clear(colProjRech)'}, 'Children': ch})
    return miha.emit_screen(nom, ecran)


# ====================================================================== App.Formulas
UDF_PLA = [
    # nombre écrit dans un SVG : toujours avec un point (la locale française mettrait une virgule et casserait le dessin)
    'PlaN(x: Number): Text = Text(Round(x, 1), "0.0", "en-US");',
    'PlaPluriel(n: Number, sing: Text, plur: Text): Text = n & " " & If(n > 1, plur, sing);',
    # nom d'un hôpital : ProjSiteNom de A (HEL : « HEL · hors bassin », arbitrage 5) ; site vide : « hôpital non renseigné »
    'PlaSite(s: Text): Text = If(IsBlank(s), "hôpital non renseigné", ProjSiteNom(s));',
    'PlaTrimDebut(d: Date): Date = Date(Year(d), RoundUp(Month(d) / 3, 0) * 3 - 2, 1);',
    'PlaTrimFin(d: Date): Date = DateAdd(DateAdd(PlaTrimDebut(d), 3, TimeUnit.Months), -1, TimeUnit.Days);',
    'PlaTrimIdx(d: Date): Number = Year(d) * 4 + RoundUp(Month(d) / 3, 0);',
    # échéance (T18 B, PL3 à PL7) : 1 fin dépassée, 10 trimestre en cours, 11… trimestres suivants, 99998 début sans fin,
    # 99999 clôturés depuis peu (posé par l'écran), 999999 sans Début (jamais dessiné)
    'PlaEchCle(debut: Date, fin: Date, auj: Date): Number = If(IsBlank(debut), 999999, IsBlank(fin), 99998, fin < auj, 1, '
    '10 + PlaTrimIdx(fin) - PlaTrimIdx(auj));',
    # groupe d'échéance (D17) : au-delà des deux trimestres qui suivent le trimestre en cours, une seule case « Fin après le … »
    'PlaEchGroupe(k: Number): Number = If(k >= 13 && k < 99998, 13, k);',
    'PlaEchLib(k: Number, auj: Date): Text = If(k = 1, "Fin du projet dépassée, projet toujours en cours", k = 10, "Fin d\'ici au " & '
    'Text(PlaTrimFin(auj), "dd/mm/yyyy"), k = 13, "Fin après le " & Text(PlaTrimFin(DateAdd(auj, 6, TimeUnit.Months)), "dd/mm/yyyy"), '
    'k < 13, With({q: PlaTrimIdx(auj) + k - 11}, "Fin en T" & (Mod(q, 4) + 1) & " " & RoundDown(q / 4, 0)), '
    'k = 99998, "Début du projet renseigné, fin non renseignée", k = 99999, "Clôturés depuis peu", "Sans dates");',
    'PlaEchCourt(k: Number, auj: Date): Text = If(k = 1, "Fin dépassée", k = 10, "Fin d\'ici au " & Text(PlaTrimFin(auj), "dd/mm"), '
    'k = 13, "Fin après le " & Text(PlaTrimFin(DateAdd(auj, 6, TimeUnit.Months)), "dd/mm/yy"), k = 99998, "Fin non renseignée", PlaEchLib(k, auj));',
    # horizon (PL7) : du trimestre du premier Début (ou d'aujourd'hui) au trimestre de la dernière date (ou d'aujourd'hui) ;
    # réglage « les N derniers mois » (Projets.PlanningHorizonMois > 0) : départ au trimestre d'il y a N mois si c'est plus tard
    'PlaD0(dmin: Date, auj: Date, mois: Number): Date = With({a: PlaTrimDebut(If(IsBlank(dmin) || dmin > auj, auj, dmin)), '
    'b: PlaTrimDebut(DateAdd(auj, -mois, TimeUnit.Months))}, If(mois > 0 && b > a, b, a));',
    'PlaD1(dmax: Date, auj: Date): Date = PlaTrimFin(If(IsBlank(dmax) || auj > dmax, auj, dmax));',
    # réglage en mois lu dans colParam (Cle, Valeur) : entier >= 0 écrit avec un point ; sinon vide (l'écran le dit, sans valeur supposée)
    'PlaParamMois(cle: Text): Number = With({v: LookUp(colParam, Cle = cle, Valeur)}, With({n: IfError(Value(v, "en-US"), Blank())}, '
    'If(IsBlank(v) || IsBlank(n) || !IsBlank(Find(",", v)) || n < 0 || RoundDown(n, 0) <> n, Blank(), n)));',
    # une ligne du planning (L x 36) : barre neutre Début -> Fin, butée de fin la plus contrastée, fin dépassée en Danger jusqu'à
    # aujourd'hui, début sans fin (butée seule, aucun prolongement), bande du trimestre du groupe, chevron si le Début sort de l'horizon
    'PlaSvgLigne(debut: Date, fin: Date, D0: Date, D1: Date, L: Number, auj: Date, dep: Boolean, bande: Boolean, cBarre: Text, cFin: Text, '
    'cDanger: Text, cBande: Text): Text = With({j: Max(1, DateDiff(D0, D1, TimeUnit.Days))}, '
    'With({xd: If(IsBlank(debut), 0, Max(0, L * DateDiff(D0, debut, TimeUnit.Days) / j)), xf: If(IsBlank(fin), -1, L * DateDiff(D0, fin, '
    'TimeUnit.Days) / j), xa: L * DateDiff(D0, auj, TimeUnit.Days) / j, coupe: !IsBlank(debut) && debut < D0}, '
    '"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & L & "\' height=\'36\' viewBox=\'0 0 " & '
    'L & " 36\'>" & '
    'If(bande && xf >= 0, With({b0: Max(0, L * DateDiff(D0, PlaTrimDebut(fin), TimeUnit.Days) / j), b1: Min(L, L * (DateDiff(D0, '
    'PlaTrimFin(fin), TimeUnit.Days) + 1) / j)}, "<rect x=\'" & PlaN(b0) & "\' y=\'0\' width=\'" & PlaN(b1 - b0) & "\' height=\'36\' '
    'fill=\'" & cBande & "\'/>"), "") & '
    'If(IsBlank(debut) || xf < 0, "", "<rect x=\'" & PlaN(xd) & "\' y=\'15\' width=\'" & PlaN(Max(1, xf - xd)) & "\' height=\'6\' '
    'fill=\'" & cBarre & "\'/>") & '
    'If(dep && !IsBlank(fin), "<rect x=\'" & PlaN(Max(0, xf)) & "\' y=\'17\' width=\'" & PlaN(Max(0, xa - Max(0, xf))) & "\' height=\'2\' '
    'fill=\'" & cDanger & "\'/>", "") & '
    'If(xf >= 0, "<rect x=\'" & PlaN(xf - 1.25) & "\' y=\'11\' width=\'2.5\' height=\'14\' fill=\'" & If(dep, cDanger, cFin) & "\'/>", "") & '
    'If(!IsBlank(debut) && IsBlank(fin), "<rect x=\'" & PlaN(xd) & "\' y=\'12\' width=\'1.5\' height=\'12\' fill=\'" & cFin & "\'/>'
    '<rect x=\'" & PlaN(xd) & "\' y=\'17.25\' width=\'8\' height=\'1.5\' fill=\'" & cFin & "\'/><text x=\'" & PlaN(If(xd > L - 130, '
    'xd - 6, xd + 14)) & "\' y=\'22\' font-family=\'Segoe UI, sans-serif\' font-size=\'12\' font-style=\'italic\' text-anchor=\'" & '
    'If(xd > L - 130, "end", "start") & "\' fill=\'" & cFin & "\' fill-opacity=\'.7\'>fin non renseignée</text>", "") & '
    'If(coupe && xf >= 0, "<path d=\'M" & PlaN(xd + 7) & " 13l-4 5 4 5\' fill=\'none\' stroke=\'" & cFin & "\' stroke-width=\'1.5\'/>", "") & '
    '"</svg>")));',
    # axe (L x 56) : bande « Aujourd'hui » (0-20), années (22-38), trimestres (40-56) ; étiquettes de trimestre si 18 px au moins
    'PlaSvgAxe(D0: Date, D1: Date, L: Number, auj: Date, cTexte: Text, cTexte2: Text, cTrait: Text, cChaud: Text): Text = '
    'With({j: Max(1, DateDiff(D0, D1, TimeUnit.Days)), nq: PlaTrimIdx(D1) - PlaTrimIdx(D0) + 1}, '
    'With({pq: L / nq, xa: L * DateDiff(D0, auj, TimeUnit.Days) / j}, '
    '"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & L & "\' height=\'56\' viewBox=\'0 0 " & '
    'L & " 56\' font-family=\'Segoe UI, sans-serif\'>" & '
    'Concat(Sequence(nq, 0) As i, With({d: DateAdd(D0, 3 * i.Value, TimeUnit.Months)}, With({x: L * DateDiff(D0, d, TimeUnit.Days) / j, '
    'x2: L * DateDiff(D0, DateAdd(d, 3, TimeUnit.Months), TimeUnit.Days) / j, q: RoundUp(Month(d) / 3, 0)}, '
    '"<rect x=\'" & PlaN(x) & "\' y=\'" & If(q = 1, "22", "40") & "\' width=\'1\' height=\'" & If(q = 1, "34", "16") & "\' fill=\'" & '
    'cTrait & "\'/>" & If(q = 1 || (i.Value = 0 && (5 - q) * pq >= 40), "<text x=\'" & PlaN(x + 4) & "\' y=\'35\' font-size=\'12\' '
    'font-weight=\'600\' fill=\'" & cTexte & "\'>" & Year(d) & "</text>", "") & If(pq >= 18, "<text x=\'" & PlaN((x + x2) / 2) & "\' '
    'y=\'52\' font-size=\'11\' text-anchor=\'middle\' fill=\'" & cTexte2 & "\'>T" & q & "</text>", "")))) & '
    '"<path d=\'M" & PlaN(xa - 4) & " 14h8l-4 5z\' fill=\'" & cChaud & "\'/><text x=\'" & PlaN(If(xa > L - 80, L - 2, xa < 80, 2, xa)) & '
    '"\' y=\'11\' font-size=\'11\' font-weight=\'600\' text-anchor=\'" & If(xa > L - 80, "end", xa < 80, "start", "middle") & "\' '
    'fill=\'" & cChaud & "\'>Aujourd\'hui " & Text(auj, "dd/mm/yyyy") & "</text></svg>")));',
    # quadrillage, dessiné une fois derrière la galerie (traits fins, années un ton plus fort)
    'PlaSvgGrille(D0: Date, D1: Date, L: Number, H: Number, cTrait: Text, cFort: Text): Text = With({j: Max(1, DateDiff(D0, D1, '
    'TimeUnit.Days)), nq: PlaTrimIdx(D1) - PlaTrimIdx(D0) + 1}, "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' '
    'width=\'" & L & "\' height=\'" & H & "\' viewBox=\'0 0 " & L & " " & H & "\'>" & Concat(Sequence(nq, 0) As i, With({d: DateAdd(D0, '
    '3 * i.Value, TimeUnit.Months)}, "<rect x=\'" & PlaN(L * DateDiff(D0, d, TimeUnit.Days) / j) & "\' y=\'0\' width=\'1\' height=\'" & H & '
    '"\' fill=\'" & If(Month(d) = 1, cFort, cTrait) & "\'/>")) & "</svg>"));',
    # marques de la légende (32 x 16), même grammaire que les lignes
    'PlaSvgMarque(k: Text, cBarre: Text, cFin: Text, cDanger: Text, cChaud: Text): Text = "data:image/svg+xml;utf8," & '
    'EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'32\' height=\'16\' viewBox=\'0 0 32 16\'>" & Switch(k, '
    '"barre", "<rect x=\'2\' y=\'5\' width=\'26\' height=\'6\' fill=\'" & cBarre & "\'/><rect x=\'26.75\' y=\'1\' width=\'2.5\' height=\'14\' '
    'fill=\'" & cFin & "\'/>", '
    '"dep", "<rect x=\'2\' y=\'5\' width=\'12\' height=\'6\' fill=\'" & cBarre & "\'/><rect x=\'14\' y=\'7\' width=\'16\' height=\'2\' '
    'fill=\'" & cDanger & "\'/><rect x=\'12.75\' y=\'1\' width=\'2.5\' height=\'14\' fill=\'" & cDanger & "\'/>", '
    '"nr", "<rect x=\'4\' y=\'2\' width=\'1.5\' height=\'12\' fill=\'" & cFin & "\'/><rect x=\'4\' y=\'7.25\' width=\'8\' height=\'1.5\' '
    'fill=\'" & cFin & "\'/>", '
    '"auj", "<rect x=\'15\' y=\'0\' width=\'2\' height=\'16\' fill=\'" & cChaud & "\'/>", "") & "</svg>");',
]

# carte : une seule teinte de bulle (une série : le nombre de projets), communes à projets d'une teinte pâle (T17 C) ; les deux bassins ne
# sont plus deux couleurs : la paire Est / Ouest de T17 échoue au validateur dataviz (écart en vision normale 11,8 en sombre, 10,5 en clair,
# plancher 15) ; ils sont écrits sur la carte et se filtrent par les onglets « Bassin »
COUL_CARTE = {'com': ('#1F5A57', '#BFE3E0')}
ANNOT_BASSINS = [('BASSIN OUEST', 'Ouest', 168, 400), ('BASSIN EST', 'Est', 586, 262)]   # repères fixes (carte schématique 720 x 430)

FIL = [  # (clé, onglet, définition fixe ; « » = définition calculée dans l'écran, condition sur une ligne de colFil)
    ('budget', 'Budget à encoder', '', 'IsBlank(Budget)'),
    ('suivi', 'Aucun suivi', 'Aucune date « Suivi budgétaire au » : le projet n\'a encore été repris d\'aucun fichier de contrôle. '
     'Tri : phase du cycle, puis budget décroissant.', 'IsBlank(SuiviAu)'),
    # T22 (ASM R6, MAN R11) : les quatre points d'attention, mêmes lettres et mêmes nombres qu'au pilotage ; « Écarts » (tous les écarts
    # calculables) devient le point B ; la clé "ecart" est gardée pour B (liens existants)
    ('depasse', 'A · Engagé', '', 'RA'),
    ('ecart', 'B · Estimation', '', 'RB'),
    ('verifier', 'C · À vérifier', '', 'RC'),
    ('sansmontant', 'D · Sans montant', '', 'RD'),
    ('dates', 'Sans dates', 'Aucun Début du projet : le projet ne peut pas figurer au planning. Début et Fin se complètent dans la vue projet. '
     'Tri : phase du cycle, puis budget décroissant.', 'IsBlank(Debut)'),
    ('fm', 'FM provisoire', 'N° FM provisoire ou non renseigné : à attribuer. Le rapprochement avec le fichier de contrôle se fait par le n° de '
     'projet.', 'Fp'),
    ('tous', 'Tous', 'Tous les projets en cours du périmètre choisi. Tri : phase du cycle, puis budget décroissant.', 'true'),
]
REGLE_FIL = {'depasse': 'A', 'ecart': 'B', 'verifier': 'C', 'sansmontant': 'D'}
# T22 (lenteur, règle 7) : les lignes de la File sont calculées une fois (règles, ampleurs, motifs, écarts), à l'ouverture de l'écran et
# après « Relire », dans colFil, déjà dans l'ordre de A (ProjOrdre) ; la galerie et les onglets ne font plus que filtrer et trier
FIL_CHARGER = 'FilCharger()'
UDF_FIL = [
    'FilCharger(): Void = {ClearCollect(colFil, ForAll(ProjOrdre(Filter(colProj, ProjEnCours(Phase))) As p, {Num: p.Num, FM: p.FM, '
    'Intitule: p.Intitule, Site: p.Site, Bassin: p.Bassin, Phase: p.Phase, Budget: p.Budget, Estim: p.Estim, Engage: p.Engage, '
    'Facture: p.Facture, Debut: p.Debut, SuiviAu: p.SuiviAu, R: ProjPhaseRang(p.Phase), Fp: ProjFmProvisoire(p.FM), '
    'V: If(IsBlank(p.Estim), 1, 0), X: If(IsBlank(p.Estim), 0, -p.Estim), '
    'RA: ProjRegle("A", p), RB: ProjRegle("B", p), RC: ProjRegle("C", p), RD: ProjRegle("D", p), AmA: Round(ProjAmpleur("A", p), 0), '
    'AmB: Round(ProjAmpleur("B", p), 0), AmC: Round(ProjAmpleur("C", p), 0), EcartA: ProjEcartTexte(p.Engage, p.Budget), EcartB: ProjEcartTexte(p.Estim, p.Budget), '
    'MotifC: ProjRegleMotif("C", p), Ko: ProjDatesKo(p), '
    'Cmp: !IsBlank(p.Estim) && !IsBlank(p.Budget) && p.Budget > 0, Ec: If(!IsBlank(p.Estim) && !IsBlank(p.Budget) && p.Budget > 0, '
    'p.Estim - p.Budget, Blank()), Vide4: IsBlank(p.Budget) && IsBlank(p.Estim) && IsBlank(p.Engage) && '
    'IsBlank(p.Facture)}))};',
]


def _hex(en, pal, cle):
    m = re.search(rf'^{pal} = \{{(.*?)\n\}};', en, re.S | re.M)
    v = re.search(rf'\bHx{cle}: "(#[0-9A-Fa-f]{{6}})"', m.group(1))
    assert v, f'{pal}.Hx{cle} introuvable'
    return v.group(1)


def _atlas(en):
    fond = CARTE['fond']
    sites = 'AtlPositions = Table(\n  ' + ',\n  '.join('{Site: %s, x: %d, y: %d, g: %s}' % (fx_str(k), x, y, 'true' if g else 'false')
                                                     for k, x, y, g in POSITIONS) + '\n);'
    com = 'AtlCommunes = Table(\n  ' + ',\n  '.join('{Ville: %s, Bassin: %s, d: %s}' % (fx_str(v), fx_str(c['Bassin']), fx_str(c['d']))
                                                    for v, c in CARTE['communes'].items()) + '\n);'
    fonds = []
    for nom, pal in (('AtlFondSombre', 'PalSombre'), ('AtlFondClair', 'PalClair')):
        fonds.append(f'{nom} = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 720 430\'>'
                     f'<rect width=\'720\' height=\'430\' fill=\'{_hex(en, pal, "Surface")}\'/><path d=\'" & AtlFondD & "\' '
                     f'fill=\'{_hex(en, pal, "Ligne")}\' stroke=\'{_hex(en, pal, "TraitFort" if pal == "PalSombre" else "Blanc")}\' '
                     f'stroke-width=\'.8\' stroke-linejoin=\'round\'/></svg>");')
    coul = ('AtlCoul(sombre: Boolean, k: Text): Text = Switch(k, ' + ', '.join(
        f'"{k}", If(sombre, "{s}", "{c}")' for k, (s, c) in COUL_CARTE.items())
        + f', "bulle", If(sombre, "{_hex(en, "PalSombre", "Accent")}", "{_hex(en, "PalClair", "AccentTexte")}"), '
          f'"texte2", If(sombre, "{_hex(en, "PalSombre", "Encre2")}", "{_hex(en, "PalClair", "Encre2")}"), "texte", If(sombre, "{_hex(en, "PalSombre", "Encre")}", "{_hex(en, "PalClair", "Encre")}"), '
          f'"chaud", If(sombre, "{_hex(en, "PalSombre", "Chaud")}", "{_hex(en, "PalClair", "Chaud")}"), '
          f'"sur", If(sombre, "{_hex(en, "PalSombre", "Fond")}", "#FFFFFF"), '
          f'"bord", If(sombre, "{_hex(en, "PalSombre", "TraitFort")}", "#FFFFFF"), "");')
    udf = [
        'AtlTCarte := Type([{Site: Text, N: Number, M: Number}]);',
        'AtlRayon(n: Number): Number = Round(9 + 2.2 * Sqrt(n), 0);',
        coul,
        'AtlPastille(c: Text, bord: Text, pointille: Boolean): Text = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' '
        'width=\'16\' height=\'16\' viewBox=\'0 0 16 16\'><circle cx=\'8\' cy=\'8\' r=\'6\' fill=\'" & c & "\' fill-opacity=\'" & '
        'If(pointille, ".35", "1") & "\' stroke=\'" & bord & "\' stroke-width=\'1.2\'" & If(pointille, " stroke-dasharray=\'2.5 1.5\'", "") & '
        '"/></svg>");',
        # une bulle par hôpital (T17 C, CarteProjetsSvg) : surface = nombre de projets ; nombre écrit dedans, code à côté ; sélection =
        # contour chaud, les autres à 50 % ; pointillé et pâle si aucun des 4 montants n'est renseigné sur ses projets (T17 arbitrage §3)
        'AtlCarteSvg(t: AtlTCarte, sel: Text, selBassin: Text, sombre: Boolean): Text = '
        '"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 720 430\' font-family=\'Segoe UI, '
        'sans-serif\' font-size=\'12\' stroke-linejoin=\'round\'>" & '
        'Concat(AtlCommunes, "<path d=\'" & d & "\' fill=\'" & AtlCoul(sombre, "com") & '
        '"\' fill-opacity=\'" & If(IsBlank(selBassin) || Bassin = selBassin, "1", ".45") & "\' stroke=\'" & AtlCoul(sombre, "bord") & '
        '"\' stroke-width=\'.8\'/>") & '
        'Concat(AtlPositions As c, With({n: Coalesce(LookUp(t, Site = c.Site, N), 0), m: Coalesce(LookUp(t, Site = c.Site, M), 0), '
        's: c.Site = sel}, If(n = 0, "", With({r: AtlRayon(n)}, "<circle cx=\'" & c.x & "\' cy=\'" & c.y & "\' r=\'" & r & "\' fill=\'" & '
        'AtlCoul(sombre, "bulle") & "\' fill-opacity=\'" & If(m = 0, ".35", IsBlank(sel) || s, '
        '"1", ".5") & "\' stroke=\'" & If(s, AtlCoul(sombre, "chaud"), m = 0, AtlCoul(sombre, "texte"), AtlCoul(sombre, "sur")) & '
        '"\' stroke-width=\'" & If(s, "3", "1.5") & "\'" & If(m = 0 && !s, " stroke-dasharray=\'3 2\'", "") & "/><text x=\'" & c.x & '
        '"\' y=\'" & (c.y + 4) & "\' text-anchor=\'middle\' font-weight=\'700\' fill=\'" & If(m = 0, AtlCoul(sombre, "texte"), '
        'AtlCoul(sombre, "sur")) & "\'>" & n & "</text><text x=\'" & If(c.g, c.x - r - 5, c.x + r + 5) & "\' y=\'" & (c.y + 4) & '
        '"\' text-anchor=\'" & If(c.g, "end", "start") & "\' font-weight=\'600\' fill=\'" & AtlCoul(sombre, "texte") & "\'>" & c.Site & '
        '"</text>")))) & ' + ' & '.join(
            f'"<text x=\'{x}\' y=\'{y}\' text-anchor=\'middle\' font-size=\'11\' font-weight=\'600\' letter-spacing=\'1.5\' fill=\'" & '
            f'AtlCoul(sombre, "texte2") & "\' fill-opacity=\'" & If(IsBlank(selBassin) || selBassin = "{b}", "1", ".45") & "\'>{t}</text>"'
            for t, b, x, y in ANNOT_BASSINS) + ' & "</svg>");',
    ]
    return [sites, com, f'AtlFondD = {fx_str(fond)};'] + fonds + udf


def _file():
    return UDF_FIL + ['FilOnglets = Table(\n  ' + ',\n  '.join('{Cle: %s, Lib: %s, Aide: %s, Ordre: %d}' % (fx_str(k), fx_str(l), fx_str(a), i)
                                                      for i, (k, l, a, _) in enumerate(FIL, 1)) + '\n);']


def formules(en):
    for n in FX + VARS + ECRANS:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    for n in CONTRAT_FX:
        assert re.search(rf'^{n}\(', en, re.M), f'contrat : {n} absent d\'App.Formulas (appliquer la couche A avant B)'
    for n in CONTRAT_TABLES:
        assert re.search(rf'^{n} = Table\(', en, re.M), f'contrat : table {n} absente'
    codes = set(re.findall(r'\{Ordre: \d+, Code: "(\w+)"', en))
    assert {k for k, *_ in POSITIONS} <= codes and codes - {k for k, *_ in POSITIONS} == set(hors_carte()), f'ProjSites : codes {sorted(codes)}'
    return (en + '\n//=========== T21 B : planning, atlas, file de travail (module Projets, lot 2) ===========\n'
            + '\n'.join(UDF_PLA + _atlas(en) + _file()) + '\n')


def ecran(nom, yaml_txt):
    """B ne retouche aucun écran existant : il vérifie seulement que ses noms y sont libres."""
    for n in ECRANS + VARS + FX:
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom de B déjà pris ({n})'
    for p in PREFIXES:
        assert f'- {p}_' not in yaml_txt, f'{nom} : préfixe {p}_ déjà utilisé'
    return yaml_txt


# ====================================================================== Scr_ProjPlanning
L_AXE, X_AXE, Y_GAL, H_GAL, RH = 574, 751, 284, 400, 36
COLHOP = 'IsBlank(gProj.Site) && locPlaGrp <> "hop"'
V_MAIN = f'{PRET} && locPlaVue <> "sans"'
V_LIST = f'{V_MAIN} && !IsEmpty(pla_galLignes.AllItems)'
V_VIDE = f'{V_MAIN} && IsEmpty(pla_galLignes.AllItems)'
V_SANS = f'{PRET} && locPlaVue = "sans"'      # vue en liste : sans dates, ou clôturés si locPlaClo (T22)
DEP = 'ThisItem.Dep'                                       # ProjFinDepassee de A (arbitrage 2)
KO = 'ThisItem.Ko'                                         # ProjDatesKo de A : fin avant le début (T22)
ALERTE_FIN = f'({DEP} || {KO})'
FIN_TXT = 'ProjDate(ThisItem.Fin)'
R0 = 'First(pla_galLignes.AllItems)'


def _base_planning():
    """Lignes du planning : projets en cours datés du périmètre, puis clôturés récents (seulement sans filtre de phase ni de règle).
    K : échéance (PlaEchCle) ; H : case du bandeau (PlaEchGroupe) ; G : groupe affiché (H, ou ordre de l'hôpital) ; Dep : ProjFinDepassee."""
    datees = perim(extra='!IsBlank(Debut)')
    clo = (f'Filter(colProj, Phase = "{CLOTURE}" && {F_SITE} && {F_BASSIN} && {SANS_FILTRE_CLO} && !IsBlank(mc) && !IsBlank(Fin) && '
           'Fin >= DateAdd(auj, -mc, TimeUnit.Months))')
    k = 'PlaEchCle(p.Debut, p.Fin, auj)'
    rec = ('{Num: p.Num, Intitule: p.Intitule, Site: p.Site, Phase: p.Phase, Debut: p.Debut, Fin: p.Fin, K: %s, H: %s, G: %s, E: 1, N: 0, '
           'Clo: %s, Dep: %s, Ko: %s, Kt: %s}')
    g = f'If(locPlaGrp = "hop", {ORDRE_SITE.format(s="p.Site")}, PlaEchGroupe({k}))'
    # T22 (C12) : quand une des tables réunies est vide (aucun clôturé récent), Studio rend une ligne vide après Ungroup ; elle faisait un
    # groupe « Fin en T2 2024 · 1 projet » sans ligne (H vide), rangé en dernier. Toute ligne sans clé K est écartée.
    return (f'Filter(Ungroup(Table({{T: ForAll({datees} As p, {rec % (k, f"PlaEchGroupe({k})", g, "false", "ProjFinDepassee(p)", "ProjDatesKo(p)", "ProjDatesTexte(p)")})}}, '
            f'{{T: ForAll({clo} As p, {rec % ("99999", "99999", "99999", "true", "false", "false", chr(34) * 2)})}}), T), !IsBlank(K))')


ITEMS_PLA = (
    f'=With({{auj: Today(), mc: {MC}, mh: {MH}}}, With({{b: {_base_planning()}}}, '
    'With({v: If(IsBlank(locPlaEch), b, Filter(b, H = locPlaEch))}, '
    'With({d0: PlaD0(Min(v, Debut), auj, mh), d1: PlaD1(With({a: Max(v, Fin), c: Max(v, Debut)}, If(IsBlank(a), c, IsBlank(c) || a > c, '
    'a, c)), auj)}, '
    'ForAll(SortByColumns(Filter(Ungroup(Table({T: ForAll(Distinct(v, G) As g, Patch(First(Filter(v, G = g.Value)), {E: 0, '
    'N: CountRows(Filter(v, G = g.Value))}))}, {T: v}), T), !IsBlank(K)), "G", SortOrder.Ascending, "E", SortOrder.Ascending, "K", SortOrder.Ascending, '
    '"Fin", SortOrder.Ascending, "Debut", SortOrder.Ascending, "Num", SortOrder.Ascending) As r, Patch(r, {D0: d0, D1: d1, Auj: auj}))))))')

ITEMS_TUILES = (
    f'=With({{auj: Today(), mc: {MC}}}, With({{b: ForAll({perim(extra="!IsBlank(Debut)")} As p, {{K: PlaEchGroupe(PlaEchCle(p.Debut, p.Fin, auj))}})}}, '
    'SortByColumns(Filter(Ungroup(Table('
    '{T: ForAll(Table({K: 1}, {K: 10}, {K: 11}, {K: 12}, {K: 13}, {K: 99998}) As k, {K: k.K, O: k.K, N: CountRows(Filter(b, K = k.K)), '
    'S: 0, D: 0})}, '
    f'{{T: Table({{K: 999999, O: 99998.5, N: CountRows({perim(extra="IsBlank(Debut)")}), S: 0, D: 0}})}}, '
    f'{{T: Filter(Table({{K: 99999, O: 99999, N: If(IsBlank(mc), Blank(), CountRows(Filter({CLO_TOUS}, !IsBlank(Fin) && '
    f'Fin >= DateAdd(auj, -mc, TimeUnit.Months)))), S: CountRows({CLO_TOUS}), D: CountRows(Filter({CLO_TOUS}, !IsBlank(Fin)))}}), {SANS_FILTRE_CLO})}}'
    '), T), !IsBlank(K)), "O", SortOrder.Ascending)))')


def _tuiles(P):
    sel = ('If(ThisItem.K = 999999, locPlaVue = "sans" && !locPlaClo, ThisItem.K = 99999, locPlaVue = "sans" && locPlaClo, '
           'locPlaVue <> "sans" && locPlaEch = ThisItem.K)')
    ntxt = 'If(IsBlank(ThisItem.N), "n. c.", "" & ThisItem.N)'
    # D17 : « à vérifier » sous la fin dépassée ; « non dessinés » (D21) ; clôturés : « 53 clôturés, 1 daté » (plus jamais lu comme un taux)
    sous = ('Switch(ThisItem.K, 1, "à vérifier", 999999, "non dessinés", 99999, If(IsBlank(ThisItem.N) && !IsBlank(gProjParamErreur), "paramètres non lus", IsBlank(ThisItem.N), "réglage illisible", ThisItem.S = 0, '
            '"aucun clôturé", PlaPluriel(ThisItem.S, "clôturé", "clôturés") & ", " & PlaPluriel(ThisItem.D, "daté", "datés")), "")')
    # « Sans dates » et « Clôturés depuis peu » ouvrent la liste correspondante (clôturés : tous ceux du périmètre, T22 : BIM 8)
    onsel = ('=If(ThisItem.K = 999999, UpdateContext({locPlaVue: If(locPlaVue = "sans" && !locPlaClo, "", "sans"), locPlaClo: false, '
             'locPlaEch: Blank()}), ThisItem.K = 99999, UpdateContext({locPlaVue: If(locPlaVue = "sans" && locPlaClo, "", "sans"), '
             'locPlaClo: !(locPlaVue = "sans" && locPlaClo), locPlaEch: Blank()}), '
             'UpdateContext({locPlaVue: "", locPlaEch: If(locPlaEch = ThisItem.K, Blank(), ThisItem.K)}))')
    w = 'Parent.TemplateWidth'
    tpl = [
        {f'{P}_btnTuile': bouton(0, 0, f'{w} - 1', 56, onsel, f'=PlaEchCourt(ThisItem.K, Today()) & ", " & Substitute({ntxt}, "n. c.", '
                                 f'"non calculé") & " " & {sous} & If({sel}, '
                                 '", filtre actif : cliquer pour le retirer", ThisItem.K >= 99999, ", cliquer pour afficher la liste", '
                                 '", cliquer pour n\'afficher que cette case")',
                                 Tooltip='=If(IsBlank(ThisItem.N), PlaEchLib(ThisItem.K, Today()) & " : non calculé", "")',
                                 Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectTuileSep': rect(f'{w} - 1', 10, 1, 36, '=gPal.Trait')},
        {f'{P}_imgTuile': img('=IcoSvg("alerte", gPal.HxDanger, false)', 12, 9, 14, 14, Visible='=ThisItem.K = 1')},
        {f'{P}_lblTuile': lbl('=PlaEchCourt(ThisItem.K, Today())', 'If(ThisItem.K = 1, 30, 12)', 4, f'{w} - If(ThisItem.K = 1, 32, 14)', 22, 10,
                              '=If(ThisItem.K = 1, gPal.Danger, gPal.Encre2)', Wrap='=false', PaddingRight='=0',
                              Tooltip='=PlaEchLib(ThisItem.K, Today())')},
        {f'{P}_lblTuileN': lbl('=' + ntxt, 12, 24, f'LargeurTexte({ntxt}, 15, true) + 8', 30, 15, '=gPal.Encre', '=FontWeight.Semibold',
                               Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTuileS': lbl('=' + sous, f'18 + LargeurTexte({ntxt}, 15, true)', 28, f'{w} - 24 - LargeurTexte({ntxt}, 15, true)', 24, 9,
                               '=If(ThisItem.K = 1, gPal.Danger, gPal.Encre2)', Wrap='=false', PaddingRight='=0')},
        {f'{P}_rectTuileSel': rect(0, 54, f'{w} - 1', 2, '=gPal.AccentTexte', Visible=f'={sel}')},
    ]
    vis = f'={PRET} && !({REGLE_NC})'
    return [{f'{P}_rectTuiles': rect(72, 156, 1278, 56, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=vis)},
            gal(f'{P}_galTuiles', ITEMS_TUILES, 73, 156, 1276, 56, 'Min(210, RoundDown(1276 / Max(1, CountRows(Self.AllItems)), 0))', tpl,
                horiz=True, Visible=vis, AccessibleLabel='="Échéances : cliquer une case pour n\'afficher que ses projets"')]


def _lignes(P):
    lib = (f'If(ThisItem.Clo, "Clôturés depuis peu", locPlaGrp = "hop", {NOM_SITE}, PlaEchLib(ThisItem.H, ThisItem.Auj))')
    alerte = 'ThisItem.E = 0 && ThisItem.H = 1 && !ThisItem.Clo && locPlaGrp <> "hop"'
    compte = ('If(ThisItem.Clo, PlaPluriel(ThisItem.N, "projet", "projets") & " · Fin du projet dans les " & ' + MC
              + ' & " derniers mois (réglage des Paramètres)", PlaPluriel(ThisItem.N, "projet", "projets") & If(ThisItem.H = 1 && '
              'locPlaGrp <> "hop", " · date à vérifier, ce n\'est pas forcément un retard", locPlaGrp = "hop", " datés", ""))')
    x_lib = f'If({alerte}, 36, 16)'
    hop = {'Visible': f'=ThisItem.E = 1 && {COLHOP}'}
    ligne = '=ThisItem.E = 1'
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ' + NOM_SITE + ' & ", phase " & ThisItem.Phase & '
             '", fin du projet " & ' + FIN_TXT + ' & If(' + DEP + ', ", dépassée, date à vérifier", "") & If(' + KO + ', ", dates à vérifier : " & '
             'ThisItem.Kt, "") & ". Ouvrir la vue projet, onglet Dates et suivi"')
    tip = ('=ThisItem.Num & " " & ThisItem.Intitule & " · Début du projet " & ProjDate(ThisItem.Debut) & " · Fin du projet " & '
           + FIN_TXT + ' & " · phase actuelle " & ThisItem.Phase & If(' + KO + ', " · dates à vérifier : " & ThisItem.Kt, "")')
    return [
        {f'{P}_btnLigne': bouton(0, 0, 1262, RH, nav_projet('"dates"', 'planning'), label, Tooltip=tip, Visible=ligne)},
        {f'{P}_rectGroupeSep': rect(0, 0, 1262, 1, '=gPal.Trait', Visible='=ThisItem.E = 0')},
        {f'{P}_imgGroupe': img('=IcoSvg("alerte", gPal.HxDanger, false)', 16, 11, 14, 14, Visible='=' + alerte)},
        {f'{P}_lblGroupe': lbl('=' + lib, x_lib, 0, f'LargeurTexte({lib}, 11, true) * 1.1 + 8', RH, 11, f'=If({alerte}, gPal.Danger, gPal.Encre)',
                               '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', Visible='=ThisItem.E = 0')},
        {f'{P}_lblGroupeN': lbl('=' + compte, f'{x_lib} + LargeurTexte({lib}, 11, true) * 1.1 + 16', 0, 640, RH, 10, '=gPal.Encre2', Wrap='=false',
                                Visible='=ThisItem.E = 0')},
        {f'{P}_lblNum': lbl('=ThisItem.Num', 16, 0, 55, RH, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', Visible=ligne)},
        {f'{P}_lblIntitule': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, If({COLHOP}, {l2(238)}, {l2(338)}))', 71, 0, f'If({COLHOP}, 238, 338)',
                                 RH, 10, '=gPal.Encre', PaddingTop='=0', PaddingBottom='=0', Visible=ligne)},
        {f'{P}_lblHopital': lbl('=' + NOM_SITE, 319, 0, 104, RH, 10, '=gPal.Encre2', Wrap='=false', **hop)},
    ] + crans(P, 'Cran', 427, 14, clo='ThisItem.Clo', Visible=ligne) + [
        {f'{P}_lblPhase': lbl('=ThisItem.Phase', 468, 0, 104, RH, 10, '=gPal.Encre', Wrap='=false', Visible=ligne)},
        # T22 (D7 de la direction) : la fin avant le début est écrite (« 31/12/2026 avant le début », deux lignes), sans l'icône de la fin
        # dépassée ; l'icône reste réservée à la fin dépassée
        {f'{P}_imgFin': img('=IcoSvg("alerte", gPal.HxDanger, false)', 578, 11, 14, 14, Visible=f'=ThisItem.E = 1 && {DEP}')},
        {f'{P}_lblFin': lbl(f'={FIN_TXT} & If({KO}, " avant le début", "")', f'If({DEP}, 596, 578)', 0, 96, RH,
                            f'If(IsBlank(ThisItem.Fin) || {KO}, 9, 10)',
                            f'=If({ALERTE_FIN}, gPal.Danger, IsBlank(ThisItem.Fin), gPal.Encre2, gPal.Encre)',
                            f'=If({ALERTE_FIN}, FontWeight.Semibold, FontWeight.Normal)', Italic='=IsBlank(ThisItem.Fin)', Wrap=f'={KO}',
                            PaddingTop='=0', PaddingBottom='=0', Visible=ligne, Tooltip=f'=If({KO}, "Dates à vérifier : " & ThisItem.Kt, "")')},
        {f'{P}_imgLigne': img(f'=PlaSvgLigne(ThisItem.Debut, ThisItem.Fin, ThisItem.D0, ThisItem.D1, {L_AXE}, ThisItem.Auj, {ALERTE_FIN}, '
                              'ThisItem.K >= 10 && ThisItem.K < 99998 && locPlaGrp <> "hop", gPal.HxBarre, gPal.HxEncre, gPal.HxDanger, '
                              'gPal.HxSelection)', X_AXE - 72, 0, L_AXE, RH, Visible=ligne, ImagePosition='=ImagePosition.Fill')},
    ]


def _sans_dates(P):
    """Vue en liste du planning : « Sans dates » (projets en cours sans Début) ou « Clôturés » (tous les clôturés du périmètre, T22 :
    comptés au bandeau, ils étaient introuvables). Lignes de colProj telles quelles, sans ForAll/Sequence/Index (lenteur de Studio)."""
    b = perim(extra='IsBlank(Debut)')
    clo = 'locPlaClo'
    # sans dates : hôpital dans l'ordre de ProjSites, puis l'ordre de A (ProjOrdre) gardé par Filter ; hôpital inconnu à la fin
    sans = (f'With({{t: ProjOrdre({b})}}, Filter(Ungroup(Table({{T: Ungroup(ForAll(SortByColumns(ProjSites, "Ordre", SortOrder.Ascending) As h, '
            '{T: Filter(t, Site = h.Code)}), T)}, {T: Filter(t, !(Site in ProjSites.Code))}), T), !IsBlank(Num)))')
    # clôturés : Fin du projet la plus récente d'abord, puis sans Fin, par n°
    clos = (f'SortByColumns(Filter(colProj, Phase = "{CLOTURE}" && {F_SITE} && {F_BASSIN}), "Fin", SortOrder.Descending, "Num", '
            'SortOrder.Ascending)')
    items = f'=If({clo}, {clos}, {sans})'
    vis = {'Visible': '=' + V_SANS}
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & If(' + clo + ', ", clôturé, fin du projet " & ProjDate(ThisItem.Fin), '
             '", sans Début du projet") & ". Ouvrir la vue projet, onglet Dates et suivi"')
    tpl = [
        {f'{P}_btnSans': bouton(0, 0, 1262, RH, nav_projet('"dates"', 'planning'), label)},
        {f'{P}_lblSansNum': lbl('=ThisItem.Num', 16, 0, 55, RH, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblSansIntitule': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, {l2(238)})', 71, 0, 238, RH, 10, '=gPal.Encre', PaddingTop='=0',
                                     PaddingBottom='=0')},
        # colonne « Hôpital » de 104 px : site vide écrit « non renseigné » (T22 : clôturés sans hôpital)
        {f'{P}_lblSansHopital': lbl('=If(IsBlank(ThisItem.Site), "non renseigné", ' + NOM_SITE + ')', 319, 0, 104, RH, 10,
                                    '=gPal.Encre2', Italic='=IsBlank(ThisItem.Site)', Wrap='=false')},
    ] + crans(P, 'CranSans', 427, 14, clo=clo) + [
        {f'{P}_lblSansPhase': lbl('=ThisItem.Phase', 468, 0, 104, RH, 10, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblSansSuivi': lbl(f'=If({clo}, ProjDate(ThisItem.Fin), IsBlank(ThisItem.SuiviAu), "aucun suivi budgétaire", "au " & '
                                  'ProjDate(ThisItem.SuiviAu))', 578, 0, 150, RH, 10,
                                  f'=If(If({clo}, IsBlank(ThisItem.Fin), IsBlank(ThisItem.SuiviAu)), gPal.Encre2, gPal.Encre)',
                                  Italic=f'=If({clo}, IsBlank(ThisItem.Fin), IsBlank(ThisItem.SuiviAu))', Wrap='=false')},
        {f'{P}_lblSansFM': lbl('=If(IsBlank(ThisItem.FM), "non renseigné", ProjFmProvisoire(ThisItem.FM), ThisItem.FM & " · provisoire", ThisItem.FM)',
                               728, 0, 220, RH, 10, '=If(ProjFmProvisoire(ThisItem.FM), gPal.Encre2, gPal.Encre)',
                               Italic='=IsBlank(ThisItem.FM)', Wrap='=false')},
    ]
    # T22, tour 2 (BEA R6, relais de A) : « Poser les dates » ouvre la mise à jour de A avec la nature « Dates du projet » déjà choisie
    # (poser_dates de A) ; seulement pour qui peut écrire, pas dans la liste des clôturés (lecture seule)
    tpl += poser(P, 'PoserSans', 1112, 0, 140, RH, 'planning', 10, f'gProjDroit && !{clo}')
    entete = [('N°', 88, 50), ('Intitulé', 143, 238), ('Hôpital', 391, 100), ('Phase actuelle', 499, 140),
              (f'If({clo}, "Fin du projet", "Suivi budgétaire")', 650, 150), ('N° FM', 800, 200)]
    titre = (f'If({clo}, With({{c: {CLO_TOUS}}}, PlaPluriel(CountRows(c), "projet clôturé", "projets clôturés") & ", dont " & '
             'CountRows(Filter(c, !IsBlank(Fin))) & " avec une Fin du projet."), '
             f'With({{n: CountRows({b})}}, PlaPluriel(n, "projet en cours", "projets en cours") & " sans Début du projet : aucune barre '
             'n\'est possible."))')
    sous_t = (f'If({clo}, "Lecture seule. Un projet clôturé n\'est dessiné au planning que s\'il a fini depuis peu (réglage des Paramètres). '
              f'Tri : Fin du projet, la plus récente d\'abord.", With({{s: {b}}}, CountRows(Filter(s, !IsBlank(SuiviAu))) & " avec un suivi '
              'budgétaire, " & CountRows(Filter(s, IsBlank(SuiviAu))) & " sans aucun suivi budgétaire. Tri : hôpital, puis phase du cycle, '
              'puis budget décroissant."))')
    ch = [
        {f'{P}_lblSansT': lbl('=' + titre, 88, 228, 1060, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', **vis)},
        {f'{P}_lblSansS': lbl('=' + sous_t, 88, 252, 1060, 20, 10, '=gPal.Encre2', Wrap='=false', **vis)},
    ] + lien(P, 'RetourPlanning', 1180, 228, 154, 28, '="Revenir au planning"', '=UpdateContext({locPlaVue: ""})',
             '="Revenir au planning des projets datés"', align='Align.Right', **vis)
    ch += [{f'{P}_lblSansCol{i}': lbl(f'={t}' if t.startswith('If(') else f'="{t}"', x, 276, w, 24, 10, '=gPal.Encre2', Wrap='=false', **vis)}
           for i, (t, x, w) in enumerate(entete)]
    ch += [{f'{P}_rectSansSep': rect(72, 300, 1278, 1, '=gPal.Trait', **vis)},
           gal(f'{P}_galSans', items, 72, 302, 1278, 448, RH, tpl, AccessibleLabel=f'=If({clo}, "Projets clôturés", "Projets en cours sans Début du '
               'projet")', **vis)]
    return ch


def _vide(P):
    titre = ('If(' + REGLE_NC + ', "Point d\'attention " & gProj.Regle & " non calculé", locPlaEch = 99999, "Clôturés depuis peu : aucun", '
             '!IsBlank(locPlaEch), "Aucun projet dans cette case", "Aucun projet daté" & If(!IsBlank(gProj.Site) || !IsBlank(gProj.Bassin), '
             '" pour " & ' + PERIM_LIB + ', ""))')
    clo = (f'With({{mc: {MC}, c: {CLO_TOUS}}}, With({{nd: CountRows(Filter(c, !IsBlank(Fin)))}}, If(IsBlank(mc), "Le réglage « Clôturés '
           'depuis peu : période » est vide ou illisible dans « MIHA - Paramètres » : aucun projet clôturé n\'est listé. Un administrateur '
           'peut le corriger dans les Paramètres.", "Fin du projet dans les " & mc & " derniers mois (réglage des Paramètres). Sur " & '
           'PlaPluriel(CountRows(c), "projet clôturé", "projets clôturés") & ", " & If(nd = 0, "aucun n\'a de Fin du projet", nd = 1, '
           '"1 a une Fin du projet, plus ancienne", nd & " ont une Fin du projet, plus ancienne") & " ; les autres n\'ont aucune date : ils '
           'sont comptés, jamais listés comme récents. La date « Modifié » d\'une ligne ne date pas une clôture.")))')
    datees = (f'With({{n: CountRows({perim()})}}, If(n = 0, "Aucun projet en cours dans ce périmètre et ce filtre.", "Les " & '
              'PlaPluriel(n, "projet en cours", "projets en cours") & " de ce périmètre n\'ont pas de Début du projet dans la Liste des '
              'projets : rien à placer sur l\'axe du temps. Les dates se complètent dans la vue projet."))')
    texte = (f'If({REGLE_NC}, {REGLE_NC_TXT}, locPlaEch = 99999, {clo}, !IsBlank(locPlaEch), "Le filtre de la case ne correspond plus à aucun '
             f'projet du périmètre choisi. Retirez-le pour revoir tout le planning.", {datees})')
    nsans = f'CountRows({perim(extra="IsBlank(Debut)")})'
    vis = {'Visible': '=' + V_VIDE}
    return [
        {f'{P}_lblVideT': lbl('=' + titre, 88, 300, 1100, 30, 13, f'=If({REGLE_NC}, gPal.Danger, gPal.Encre)', '=FontWeight.Semibold',
                              Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', **vis)},
        {f'{P}_lblVideTexte': lbl('=' + texte, 88, 334, 1000, 70, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                  **vis)},
    ] + lien(P, 'VideAction', 88, 410, 320, 30, f'=If({REGLE_NC}, "Retirer le filtre du point d\'attention", !IsBlank(locPlaEch), '
             f'"Retirer le filtre de la case", "Afficher les " & {nsans} & " projets sans dates")',
             f'=If({REGLE_NC}, Set(gProj, Patch(gProj, {{Regle: ""}})), !IsBlank(locPlaEch), UpdateContext({{locPlaEch: Blank()}}), '
             'UpdateContext({locPlaVue: "sans", locPlaClo: false}))',
             '=If(!IsBlank(locPlaEch), "Retirer le filtre de la case", "Afficher les projets sans dates")', taille=11,
             Visible=f'={V_VIDE} && ({REGLE_NC} || !IsBlank(locPlaEch) || {nsans} > 0)')


def scr_planning():
    P = 'pla'
    sous = sous_commun()
    perim_ch, perim_liste = perimetre(P, 'locPlaPerim')
    horizon = ('If(!IsBlank(gProjParamErreur), "Paramètres non lus : horizon calé sur les dates", With({m: PlaParamMois("Projets.PlanningHorizonMois")}, '
               'If(IsBlank(m), "Horizon : réglage illisible dans les Paramètres, calé sur les dates", m = 0, "Horizon : calé sur les dates affichées", '
               '"Horizon : les " & m & " derniers mois (Paramètres)")))')
    grp = [('Ech', 'Échéance', '""', 'locPlaGrp <> "hop"', 186, 88), ('Hop', 'Hôpital', '"hop"', 'locPlaGrp = "hop"', 278, 76)]
    ch = haut(P, 'Planning des projets', sous) + barre_vues(P, 'planning') + onglets_phase(P) + perim_ch + puce_regle(P, 1068, 282) + _tuiles(P)
    ch += [{f'{P}_rectPanneau': rect(72, 222, 1278, 534, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')}]
    ch += etat_lecture(P, 96, 300, 900)
    vm = {'Visible': f'={V_MAIN} && !({REGLE_NC})'}
    ch += [{f'{P}_lblGrpT': lbl('="Regrouper par"', 88, 228, 96, 28, 10, '=gPal.Encre2', Wrap='=false', **vm)}]
    for k, t, val, sel, x, w in grp:
        ch += [{f'{P}_btnGrp{k}': bouton(x, 230, w, 24, f'=UpdateContext({{locPlaGrp: {val}}})', f'="Regrouper par {t.lower()}" & If({sel}, '
                                         '", choix actuel", "")', Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)', **vm)},
               {f'{P}_lblGrp{k}': lbl(f'="{t}"', x, 230, w, 24, 10, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                                      f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false',
                                      PaddingRight='=0', **vm)},
               {f'{P}_rectGrp{k}': rect(x, 252, w, 2, '=gPal.AccentTexte', Visible=f'={V_MAIN} && !({REGLE_NC}) && {sel}')}]
    ch += [{f'{P}_lblHorizon': lbl('=' + horizon, 368, 228, 372, 28, 10, '=gPal.Encre2', Wrap='=false', **vm)}]
    cols = [('N°', 88, 50, None), ('Intitulé', 143, 238, None), ('Hôpital', 391, 100, COLHOP), ('Phase actuelle', 499, 140, None),
            ('Fin du projet', 650, 100, None)]
    for i, (t, x, w, c) in enumerate(cols):
        ch.append({f'{P}_lblCol{i}': lbl(f'="{t}"', x, 258, w, 24, 10, '=gPal.Encre2', Wrap='=false',
                                         Visible=f'={V_LIST}' + (f' && {c}' if c else ''))})
    ch += [
        {f'{P}_rectColSep': rect(72, 283, 1278, 1, '=gPal.Trait', Visible='=' + V_LIST)},
        {f'{P}_imgAxe': img(f'=If(IsEmpty(pla_galLignes.AllItems), "", With({{r: {R0}}}, PlaSvgAxe(r.D0, r.D1, {L_AXE}, r.Auj, gPal.HxEncre, '
                            'gPal.HxEncre2, gPal.HxTraitFort, gPal.HxChaud)))', X_AXE, 226, L_AXE, 56, Visible='=' + V_LIST,
                            ImagePosition='=ImagePosition.Fill',
                            AccessibleLabel=f'=With({{r: {R0}}}, "Axe du temps du " & Text(r.D0, "dd/mm/yyyy") & " au " & '
                                            'Text(r.D1, "dd/mm/yyyy") & ", aujourd\'hui " & Text(r.Auj, "dd/mm/yyyy"))')},
        {f'{P}_imgGrille': img(f'=If(IsEmpty(pla_galLignes.AllItems), "", With({{r: {R0}}}, PlaSvgGrille(r.D0, r.D1, {L_AXE}, {H_GAL}, '
                               'gPal.HxLigne, gPal.HxTrait)))', X_AXE, Y_GAL, L_AXE, H_GAL, Visible='=' + V_LIST,
                               ImagePosition='=ImagePosition.Fill')},
        gal(f'{P}_galLignes', ITEMS_PLA, 72, Y_GAL, 1278, H_GAL, RH, _lignes(P), Visible='=' + V_MAIN,
            AccessibleLabel='="Projets datés, groupés par " & If(locPlaGrp = "hop", "hôpital", "échéance")'),
        {f'{P}_rectAujourdhui': rect(f'{X_AXE} + With({{r: {R0}}}, {L_AXE} * DateDiff(r.D0, r.Auj, TimeUnit.Days) / Max(1, DateDiff(r.D0, '
                                     'r.D1, TimeUnit.Days))) - 1', 245, 2, Y_GAL + H_GAL - 245, '=gPal.Chaud', Visible='=' + V_LIST)},
    ]
    ch += _vide(P) + _sans_dates(P)
    sans = perim(extra='IsBlank(Debut)')
    pied = (f'With({{s: {sans}}}, If(IsEmpty(s), "Tous les projets en cours de ce périmètre ont un Début du projet.", "Sans dates : " & '
            'PlaPluriel(CountRows(s), "projet", "projets") & " sans Début du projet, comptés, jamais dessinés · " & Concat(Filter(ForAll('
            'SortByColumns(ProjSites, "Ordre", SortOrder.Ascending) As h, {Nom: ProjSiteNom(h.Code), N: CountRows(Filter(s, Site = h.Code))}), '
            'N > 0), Nom & " " & N, ", ") & With({k: CountRows(Filter(s, !(Site in ProjSites.Code)))}, If(k > 0, ", hôpital non renseigné ou '
            'inconnu " & k, ""))))')
    ch += [{f'{P}_lblPied': lbl('=' + pied, 88, 686, 1090, 34, 10, '=gPal.Encre2', PaddingTop='=0', PaddingBottom='=0',
                                Visible='=' + V_LIST)}]
    ch += lien(P, 'VoirSans', 1186, 688, 148, 28, '="Afficher la liste"', '=UpdateContext({locPlaVue: "sans", locPlaClo: false, locPlaEch: Blank()})',
               '="Afficher les projets sans dates"', align='Align.Right', Visible=f'={V_LIST} && !IsEmpty({sans})')
    leg = [('barre', 'Début → Fin du projet', 88, 150), ('dep', "Fin dépassée : trait jusqu'à aujourd'hui", 278, 256),
           ('nr', 'Début sans fin du projet', 576, 166), ('auj', "Aujourd'hui", 782, 90)]
    for k, t, x, w in leg:
        ch += [{f'{P}_imgLeg_{k}': img(f'=PlaSvgMarque("{k}", gPal.HxBarre, gPal.HxEncre, gPal.HxDanger, gPal.HxChaud)', x, 730, 32, 16,
                                       Visible='=' + V_LIST)},
               {f'{P}_lblLeg_{k}': lbl(f'={fx_str(t)}', x + 36, 724, w, 28, 10, '=gPal.Encre2', Wrap='=false', Visible='=' + V_LIST)}]
    ch += [{f'{P}_lblLegPhase': lbl('="Phase : celle d\'aujourd\'hui, la liste n\'a aucune date de phase."', 900, 724, 434, 28, 10, '=gPal.Encre2',
                                    Align='=Align.Right', Wrap='=false', Visible='=' + V_LIST)}]
    ch += perim_liste
    return ecran_b('Scr_ProjPlanning', P, ch, 'Planning', 'UpdateContext({locPlaPerim: false, locPlaClo: locPlaClo = true})', 'planning')


# ====================================================================== Scr_ProjAtlas
MX, MY = 72, 160                 # carte 720 x 430 (T17 C)
PNS = perim(site=False)          # comptes des bulles : phase, bassin, règle (pas le site : les autres bulles restent visibles)
AVEC_MONTANT = '(!IsBlank(Budget) || !IsBlank(Estim) || !IsBlank(Engage) || !IsBlank(Facture))'
T_CARTE = (f'With({{b: {PNS}}}, ForAll(AtlPositions As c, {{Site: c.Site, N: CountRows(Filter(b, Site = c.Site)), '
           f'M: CountRows(Filter(b, Site = c.Site && {AVEC_MONTANT}))}}))')
COUV = [('Budget TVAC', '!IsBlank(Budget)'), ('Estimation revue', '!IsBlank(Estim)'), ('Engagé', '!IsBlank(Engage)'),
        ('Facturé', '!IsBlank(Facture)'), ('Début du projet', '!IsBlank(Debut)'), ('Suivi budgétaire', '!IsBlank(SuiviAu)')]
# montant d'un point d'attention (arbitrage 8) : A engagé − budget, B estimation − budget, C montant en cause ; D : aucun montant
C_BUDGET0 = '!IsBlank({p}.Budget) && {p}.Budget = 0 && !IsBlank({p}.Estim)'
R_MONTANT = 'ProjAmpleur({r}, {p})'                             # A : ampleur d'un projet pour un point d'attention
R_TRIE = '(gProj.Regle in ["A", "B", "C"] && ProjRegleOk(gProj.Regle))'
R_TITRE = ('Switch(gProj.Regle, "A", "Engagé − budget (% du budget)", "B", "Estimation − budget (% du budget)", "C", "Montant en cause", '
           '"D", "Montants", "Budget TVAC")')


def hors_carte():
    """Entités de ProjSites (A) sans position sur la carte : HEL."""
    pos = {k for k, *_ in POSITIONS}
    return [c for c, *_ in couche_a().SITES if c not in pos]


def _bulles(P):
    ch = []
    # ordre de ProjSites (A) : lecture, tabulation et dessin ; les petites bulles voisines de KEN (CON, LNI) viennent après lui, donc
    # au-dessus (B8)
    ordre = [c for c, *_ in couche_a().SITES if c in {k for k, *_ in POSITIONS}]
    pos = {k: (x, y) for k, x, y, g in POSITIONS}
    assert sorted(ordre) == sorted(pos), 'bulles : codes de la carte'
    for k in ordre:
        x, y = pos[k]
        n = f'CountRows(Filter({PNS}, Site = "{k}"))'
        r = f'AtlRayon({n})'
        sel = f'gProj.Site = "{k}"'
        ch.append({f'{P}_btnBulle{k}': bouton(f'{MX + x} - {r} - 3', f'{MY + y} - {r} - 3', f'2 * {r} + 6', f'2 * {r} + 6',
                                             f'=Set(gProj, Patch(gProj, {{Site: If({sel}, "", "{k}"), Bassin: ""}}))',
                                             f'="Bassin " & ProjBassin("{k}") & ", " & PlaSite("{k}") & ", " & PlaPluriel({n}, "projet en cours", '
                                             '"projets en cours") & If(' + sel + ', '
                                             '", filtre actif : cliquer pour le retirer", ", cliquer pour voir ses projets")',
                                             Tooltip=f'=PlaSite("{k}") & " · " & PlaPluriel({n}, "projet en cours", "projets en cours")',
                                             HoverFill=miha.SURVOL, Visible=f'={PRET} && {n} > 0')})
    return ch


def scr_atlas():
    P = 'atl'
    sous = sous_commun()
    ch = haut(P, 'Atlas des projets', sous) + barre_vues(P, 'atlas') + onglets_phase(P)
    # bassins (gProj.Bassin) : choisir un bassin retire l'hôpital
    bb = perim(site=False, bassin=False)
    # bassins : Est et Ouest en bascule (un second clic retire le filtre, comme les bulles) ; choisir un bassin retire l'hôpital
    defs = [('Est', 'Est', nc(f'CountIf({bb}, Bassin = "Est")')), ('Ouest', 'Ouest', nc(f'CountIf({bb}, Bassin = "Ouest")'))]
    ob, xb = onglets(P, 'Bassin', 848, YR, defs, 'gProj.Bassin = "{cle}"',
                     '=Set(gProj, Patch(gProj, {{Bassin: If(gProj.Bassin = "{cle}", "", "{cle}"), Site: ""}}))',
                     '="Bassin {lib}, " & {n} & " projets en cours" & If({sel}, ", filtre actif : cliquer pour le retirer", "")', f'={PRET}')
    assert xb <= 1050, xb
    ch += [{f'{P}_rectBassinSep': rect(788, YR + 5, 1, 20, '=gPal.Trait', Visible=f'={PRET}')},
           {f'{P}_lblBassinT': lbl('="Bassin"', 798, YR, 50, 30, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={PRET}')}] + ob
    ch += puce_regle(P, 1056, 294)
    # carte : fond constant + couche vivante (T17 C) + une surface de clic par bulle
    resume = (f'"Carte des hôpitaux, nombre de projets en cours : " & With({{t: {T_CARTE}}}, Concat(Filter(ForAll(AtlPositions As s, '
              '{Nom: PlaSite(s.Site), N: LookUp(t, Site = s.Site, N)}), N > 0), Nom & " " & N, ", "))')
    ch += [
        {f'{P}_imgFond': img('=If(gSombre, AtlFondSombre, AtlFondClair)', MX, MY, 720, 430, ImagePosition='=ImagePosition.Fill',
                             AccessibleLabel='=""')},
        {f'{P}_imgCarte': img(f'=If({PRET}, AtlCarteSvg({T_CARTE}, Coalesce(gProj.Site, ""), Coalesce(gProj.Bassin, ""), gSombre), "")', MX, MY,
                              720, 430, ImagePosition='=ImagePosition.Fill', AccessibleLabel='=' + resume)},
    ] + _bulles(P)
    ch += [{f'{P}_rectEtatFond': rect(MX + 16, MY + 120, 688, 170, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1',
                                      Visible=f'=!({PRET}) || ({REGLE_NC})')}] + etat_lecture(P, MX + 40, MY + 134, 640)
    vnc = {'Visible': f'={PRET} && {REGLE_NC}'}
    ch += [{f'{P}_lblNcT': lbl('="Point d\'attention " & gProj.Regle & " non calculé"', MX + 40, MY + 134, 640, 30, 15, '=gPal.Danger',
                               '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', **vnc)},
           {f'{P}_lblNcTexte': lbl('=' + REGLE_NC_TXT, MX + 40, MY + 168, 640, 70, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                                   PaddingTop='=0', **vnc)}]
    ch += lien(P, 'NcRetirer', MX + 40, MY + 240, 300, 30, '="Retirer le filtre du point d\'attention"', '=Set(gProj, Patch(gProj, {Regle: ""}))',
               '="Retirer le filtre du point d\'attention"', taille=11, **vnc)
    # légende et aide sous la carte
    bulle = 'AtlCoul(gSombre, "bulle")'
    leg = [('Bulle', f'AtlPastille({bulle}, AtlCoul(gSombre, "sur"), false)', '="surface de la bulle = nombre de projets en cours"', 72, 330),
           ('Vide', f'AtlPastille({bulle}, AtlCoul(gSombre, "texte"), true)', '="pointillé : aucun montant renseigné"', 470, 250)]
    for k, im, t, x, w in leg:
        ch += [{f'{P}_imgLeg{k}': img('=' + im, x, 602, 16, 16)},
               {f'{P}_lblLeg{k}': lbl(t, x + 20, 596, w, 28, 10, '=gPal.Encre2', Wrap='=false')}]
    hc = hors_carte()
    assert len(hc) == 1, hc
    h = hc[0]
    nhel = f'CountRows(Filter({PNS}, Site = "{h}"))'
    aide = ('If(IsBlank(gProj.Site), "Cliquez une bulle : les projets de l\'hôpital s\'affichent à droite. Un second clic retire le filtre.", '
            f'"Sélection : " & {PERIM_LIB} & " · " & PlaPluriel(CountRows({perim()}), "projet en cours", "projets en cours") & ". Cliquez la '
            'bulle de nouveau pour retirer le filtre.")')
    ch += [{f'{P}_imgAide': img('=IcoSvg("info", gPal.HxEncre2, false)', 72, 634, 18, 18)},
           {f'{P}_lblAide': lbl('=' + aide, 98, 628, 430, 44, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=4',
                                Visible=f'={PRET}')}]
    ch += lien(P, 'Hel', 532, 628, 260, 28, f'=PlaSite("{h}") & " : " & PlaPluriel({nhel}, "projet", "projets") & ", hors carte"',
               f'=Set(gProj, Patch(gProj, {{Site: If(gProj.Site = "{h}", "", "{h}"), Bassin: ""}}))',
               f'=PlaSite("{h}") & ", hors carte, " & PlaPluriel({nhel}, "projet en cours", "projets en cours") & If(gProj.Site = "{h}", '
               '", filtre actif", "")', align='Align.Right', Visible=f'={PRET} && {nhel} > 0')
    ch += lien(P, 'Retirer', 98, 676, 160, 28, '="Retirer le filtre"', '=Set(gProj, Patch(gProj, {Site: "", Bassin: ""}))',
               '="Retirer le filtre d\'hôpital ou de bassin"', Visible=f'={PRET} && (!IsBlank(gProj.Site) || !IsBlank(gProj.Bassin))')
    # panneau de droite : sélection, couverture n/N, liste des projets
    DX, DW = 808, 542
    vp = {'Visible': '=' + PRET}
    sous_d = (f'With({{t: {perim()}}}, If(!IsBlank(gProj.Site) && !IsBlank(ProjBassin(gProj.Site)), ProjSiteSous(gProj.Site) & " · Bassin " & '
              'ProjBassin(gProj.Site) & " · ", "") & PlaPluriel(CountRows(t), "projet en cours", "projets en cours") & If(!IsBlank(gProj.Phase), '
              '" · phase " & gProj.Phase, ""))')
    ch += [
        {f'{P}_rectDroite': rect(DX, 156, DW, 596, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblSelT': lbl('=' + PERIM_LIB, DX + 16, 164, DW - 32, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                             Wrap='=false', Live='=Live.Polite', **vp)},
        {f'{P}_lblSelS': lbl('=' + sous_d, DX + 16, 192, DW - 32, 20, 10, '=gPal.Encre2', Wrap='=false', **vp)},
        {f'{P}_lblCouvT': lbl(f'="Ce que la liste renseigne sur " & With({{n: CountRows({perim()})}}, If(n = 1, "ce projet", "ces " & n & '
                              '" projets"))', DX + 16, 222, 330, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', **vp)},
    ] + lien(P, 'Pilotage', DX + DW - 16 - 196, 222, 196, 22, '="Montants consolidés : Pilotage"', NAV_PILOTAGE,
             '="Ouvrir le pilotage par hôpital, avec les montants consolidés"', align='Align.Right', **vp)
    for i, (t, cond) in enumerate(COUV):
        x0, y0 = DX + 16 + (i % 2) * 262, 250 + (i // 2) * 30
        n = f'CountRows(Filter({perim()}, {cond}))'
        N = f'CountRows({perim()})'
        ch += [{f'{P}_lblCouv{i}': lbl(f'="{t}"', x0, y0, 120, 20, 10, '=gPal.Encre2', Wrap='=false', **vp)},
               {f'{P}_lblCouvN{i}': lbl(f'=ProjCouv({n}, {N})', x0 + 116, y0, 132, 20, 10, '=gPal.Encre', Align='=Align.Right', Wrap='=false',
                                        PaddingRight='=0', **vp)},
               {f'{P}_rectCouvFond{i}': rect(x0, y0 + 21, 248, 3, '=gPal.Trait', **vp)},
               {f'{P}_rectCouv{i}': rect(x0, y0 + 21, f'If({N} = 0, 0, 248 * {n} / {N})', 3, '=gPal.Barre', **vp)}]
    # liste : ordre de A (ProjOrdre : phase du cycle, budget décroissant), groupée par hôpital ; sous un point d'attention A, B ou C :
    # son montant, du plus fort au plus faible (arbitrage 8)
    # T22 (lenteur) : lignes de colProj telles quelles, sans ForAll/Sequence/Index ; hôpital dans l'ordre de ProjSites, puis l'ordre de A
    # gardé par Filter ; sous un point d'attention A, B, C : ProjOrdreRegle de A. Montant et motif de la règle : calculés à l'affichage
    items = (f'=If({R_TRIE}, ProjOrdreRegle({perim()}, gProj.Regle), With({{t: ProjOrdre({perim()})}}, Filter(Ungroup(Table({{T: Ungroup(ForAll('
             'SortByColumns(ProjSites, "Ordre", SortOrder.Ascending) As h, {T: Filter(t, Site = h.Code)}), T)}, {T: Filter(t, !(Site in '
             'ProjSites.Code))}), T), !IsBlank(Num))))')
    # montant d'un projet : une écriture, ProjEurExact de A (euros entiers, au centime s'il en a : T22, décision 1 de l'arbitre ; 000121 a un
    # écart facturé − engagé de 0,01 €, que ProjEurSigne écrivait « +0 € »)
    val = ('If(IsBlank(gProj.Regle) || !ProjRegleOk(gProj.Regle), ProjEurExact(ThisItem.Budget), gProj.Regle = "D", "aucun montant", '
           'gProj.Regle = "A", ProjEcartTexte(ThisItem.Engage, ThisItem.Budget), gProj.Regle = "B", ProjEcartTexte(ThisItem.Estim, '
           'ThisItem.Budget), ' + C_BUDGET0.format(p='ThisItem') + ', ProjEurExact(ThisItem.Estim), "+" & ProjEurExact(ProjAmpleur(gProj.Regle, '
           'ThisItem)))')
    large = f'({R_TRIE} && gProj.Regle in ["A", "B"])'       # écart en € et % : colonne de 214 px, intitulé plus court
    val2 = ('Switch(gProj.Regle, "A", "budget " & ProjEurExact(ThisItem.Budget), "B", "budget " & ProjEurExact(ThisItem.Budget), "C", '
            'If(' + C_BUDGET0.format(p='ThisItem') + ', "estimation, budget à 0 €", "facturé > engagé"), "")')
    exact = val
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ' + NOM_SITE + ' & ", phase " & ThisItem.Phase & ", " & '
             + R_TITRE + ' & " " & ' + exact + ' & ". Ouvrir la vue projet, onglet Dates et suivi"')
    tpl = [
        {f'{P}_btnLigne': bouton(0, 0, DW - 14, 42, nav_projet('"dates"', 'atlas'), label,
                                 Tooltip='=ThisItem.Num & " " & ThisItem.Intitule & With({m: If(IsBlank(gProj.Regle), "", ProjRegleMotif(gProj.Regle, ThisItem))}, If(IsBlank(m), "", " · " & m))')},
        {f'{P}_rectLigneSep': rect(16, 41, DW - 46, 1, '=gPal.Ligne')},
        {f'{P}_lblNum': lbl('=ThisItem.Num', 16, 4, 62, 18, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblIntitule': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, If({large}, 196, 280))', 80, 4, f'If({large}, 216, 308)', 18, 10,
                                 '=gPal.Encre', Wrap='=false')},
    ] + crans(P, 'Cran', 80, 27) + [
        {f'{P}_lblPhase': lbl('=ThisItem.Phase & " · " & ' + NOM_SITE, 122, 21, f'If({R_TRIE}, 214, 266)', 18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblBudget': lbl('=' + val, f'If({large}, 300, 390)', 4, f'If({large}, 214, 124)', 18, 10, '=If(IsBlank(gProj.Regle) && IsBlank(ThisItem.Budget), gPal.Encre2, gPal.Encre)',
                               '=If(' + R_TRIE + ', FontWeight.Semibold, FontWeight.Normal)', Italic='=IsBlank(gProj.Regle) && IsBlank(ThisItem.Budget)',
                               Align='=Align.Right', Wrap='=false', PaddingRight='=0', Tooltip='=If(IsBlank(gProj.Regle), "", ProjRegleMotif(gProj.Regle, ThisItem))')},
        {f'{P}_lblBudget2': lbl('=' + val2, 340, 21, 174, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                                Visible='=' + R_TRIE)},
    ]
    tri = (f'If({R_TRIE}, "tri : " & Lower({R_TITRE}) & ", du plus fort au plus faible", "tri : hôpital, puis phase du cycle, puis budget '
           'décroissant")')
    vl = {'Visible': f'={PRET} && !({REGLE_NC})'}
    ch += [
        {f'{P}_lblListeT': lbl('="Projets"', DX + 16, 340, 80, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading3',
                               Wrap='=false', **vp)},
        {f'{P}_lblListeTri': lbl('=' + tri, DX + 96, 340, 420, 22, 10, '=gPal.Encre2', Wrap='=false', **vl)},
        {f'{P}_lblListeCol0': lbl('="N°"', DX + 16, 362, 60, 18, 9, '=gPal.Encre2', Wrap='=false', **vl)},
        {f'{P}_lblListeCol1': lbl('="Intitulé · phase actuelle · hôpital"', DX + 80, 362, 260, 18, 9, '=gPal.Encre2', Wrap='=false', **vl)},
        {f'{P}_lblListeCol2': lbl('=' + R_TITRE, DX + 300, 362, 214, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                                  PaddingRight='=0', **vl)},
        {f'{P}_rectListeSep': rect(DX, 381, DW, 1, '=gPal.Trait', **vp)},
        gal(f'{P}_galProjets', items, DX, 382, DW, 336, 42, tpl, AccessibleLabel='="Projets de la sélection"', **vl),
        {f'{P}_lblListeVide': lbl(f'=If({REGLE_NC}, {REGLE_NC_TXT}, "Aucun projet en cours dans ce filtre.")', DX + 16, 400, DW - 32, 90, 11,
                                  f'=If({REGLE_NC}, gPal.Danger, gPal.Encre2)', VerticalAlign='=VerticalAlign.Top',
                                  Visible=f'={PRET} && ({REGLE_NC} || IsEmpty({P}_galProjets.AllItems))')},
        {f'{P}_lblPiedDroite': lbl(f'=PlaPluriel(CountRows({P}_galProjets.AllItems), "projet", "projets") & " · clic sur une ligne : vue du '
                                   'projet, onglet Dates et suivi"', DX + 16, 722, DW - 32, 26, 10, '=gPal.Encre2', Wrap='=false', **vl)},
    ]
    return ecran_b('Scr_ProjAtlas', P, ch, 'Atlas', '', 'atlas')


# ====================================================================== Scr_ProjFile
ONG = 'Coalesce(locFilOnglet, "budget")'
ECARTS = f'({ONG} = "ecart" && locFilEcarts)'     # T22 (F4) : onglet B, liste de tous les écarts calculables (hausses et baisses)
# onglet d'un point d'attention dont le réglage est illisible : « n. c. » (info-bulle « non calculé »), aucune liste (arbitrages 6, 7)
ONG_NC = ('(' + REGLE_NC + ' || Switch(' + ONG + ', ' + ', '.join(f'"{k}", !ProjRegleOk("{r}")' + (' && !locFilEcarts' if r == 'B' else '')
                                                               for k, r in REGLE_FIL.items()) + ', false))')


F_REGLE_FIL = '(IsBlank(gProj.Regle) || Switch(gProj.Regle, "A", RA, "B", RB, "C", RC, "D", RD, false))'
FB = f'Filter(colFil, {F_SITE} && {F_BASSIN} && {F_PHASE} && {F_REGLE_FIL})'      # lignes de la File du périmètre (colFil)
TRI_FIL = {'A': 'écart engagé − budget, du plus fort au plus faible', 'B': 'écart décroissant',
           'C': 'montant en cause, du plus fort au plus faible', 'D': 'n°'}


def _aide_file(b):
    """Définition de l'onglet, calculée (F3, F4, D8) : comptes sur colFil ; titres, règles et seuils des points d'attention de A."""
    # D30, F24 : l'estimation dont le budget est à 0 € (et non vide) n'est pas ici, mais au point C : dit, avec son n°
    budget = (f'With({{n: CountIf({b}, IsBlank(Budget)), e: CountIf({b}, IsBlank(Budget) && !IsBlank(Estim)), z: Filter({b}, !IsBlank(Budget) && '
              'Budget = 0 && !IsBlank(Estim))}, "Budget TVAC non renseigné : " & PlaPluriel(n, "projet", "projets") & " ; les " & e & " qui ont '
              'une estimation revue en tête, de la plus forte à la plus faible" & If(IsEmpty(z), ".", " · budget à 0 € avec une estimation : " & '
              'Concat(z, Num, ", ") & " (point C)."))')
    regle = {}
    for k, r in REGLE_FIL.items():
        regle[k] = (f'If(ProjRegleOk("{r}"), "Point d\'attention {r} · " & ProjRegleTitre("{r}") & " : " & ProjRegleTexte("{r}") & '
                    f'" · tri : {TRI_FIL[r]}.", "Point d\'attention {r} non calculé : son réglage est illisible ou absent dans « MIHA - '
                    'Paramètres ». Aucun projet n\'est listé à sa place.")')
    # F4 : liste des écarts calculables (le point B n'en retient que les hausses au-delà du seuil)
    regle['ecart'] = (f'If(locFilEcarts, "Écarts calculables (estimation revue et budget > 0 € renseignés) : " & CountIf({b}, Cmp) & ", hausses '
                      f'et baisses, de la plus forte hausse à la plus forte baisse" & If(ProjRegleOk("B"), " · dont " & CountIf({b}, RB) & '
                      '" au point B.", " · point B non calculé."), ' + regle['ecart'] + ')')
    return (f'If({REGLE_NC}, {REGLE_NC_TXT}, Switch({ONG}, "budget", {budget}, '
            + ', '.join(f'"{k}", {v}' for k, v in regle.items()) + f', LookUp(FilOnglets, Cle = {ONG}, Aide)))')


def scr_file():
    P = 'fil'
    b = FB
    sous = sous_commun()
    perim_ch, perim_liste = perimetre(P, 'locFilPerim')
    ch = haut(P, 'File de travail', sous) + barre_vues(P, 'file') + onglets_phase(P) + perim_ch + puce_regle(P, 1068, 282)

    def n_fx(k, c):
        n = f'CountIf({b}, {c})'
        if k in REGLE_FIL:
            n = f'If(ProjRegleOk("{REGLE_FIL[k]}"), "" & {n}, "n. c.")'
        return f'If({REGLE_NC}, "n. c.", "" & {n})'
    defs = [(k, l, n_fx(k, c)) for k, l, _, c in FIL]
    titres = {k: f'"{r} · " & ProjRegleTitre("{r}")' for k, r in REGLE_FIL.items()}
    oo, xo = onglets(P, 'Onglet', 72, 156, defs, f'{ONG} = "{{cle}}"', '=UpdateContext({{locFilOnglet: "{cle}", locFilEcarts: false}})',
                     '="File {lib} : " & {n} & If({sel}, ", affichée", "")', f'={PRET}', h=40, gras_n=True, wn=30, titres=titres)
    assert xo <= 1350, xo
    vp = {'Visible': '=' + PRET}
    ch += [
        {f'{P}_rectOnglets': rect(72, 156, 1278, 40, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vp)},
    ] + oo + [
        {f'{P}_lblAide': lbl('=' + _aide_file(b), 88, 198, f'If({ONG} = "ecart", 1004, 1262)', 26, 10, f'=If({ONG_NC}, gPal.Danger, gPal.Encre2)',
                             Wrap='=false', Live='=Live.Polite', **vp)},
    ] + lien(P, 'Ecarts', 1096, 198, 238, 26, f'=If(locFilEcarts, "Revenir au point B", "Voir les " & CountIf({b}, Cmp) & " écarts calculables")',
             '=UpdateContext({locFilEcarts: !locFilEcarts})',
             f'=If(locFilEcarts, "Revenir à la liste du point B", "Voir tous les écarts calculables, hausses et baisses : " & CountIf({b}, Cmp))',
             align='Align.Right', Visible=f'={PRET} && {ONG} = "ecart" && !({REGLE_NC})') + [
        {f'{P}_rectPanneau': rect(72, 226, 1278, 494, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
    ] + etat_lecture(P, 96, 290, 900)
    vl = {'Visible': f'={PRET} && !{ONG_NC}'}
    cols = [('N° · N° FM', 88, 100, 'Left'), ('Intitulé', 192, 292, 'Left'), ('Hôpital · phase actuelle', 492, 170, 'Left'),
            ('Budget TVAC', 668, 128, 'Right'), ('Estimation revue', 800, 128, 'Right'), ('Engagé', 932, 128, 'Right'),
            ('Facturé', 1064, 128, 'Right'), ('Suivi budgétaire', 1200, 134, 'Right')]
    for i, (t, x, w, al) in enumerate(cols):
        ch.append({f'{P}_lblCol{i}': lbl(f'="{t}"', x, 230, w, 24, 10, '=gPal.Encre2', Align=f'=Align.{al}', Wrap='=false', PaddingRight='=0',
                                         **vl)})
    ch.append({f'{P}_rectColSep': rect(72, 255, 1278, 1, '=gPal.Trait', **vl)})
    # T22 (lenteur) : filtre et tri sur colFil, rien n'est recalculé par ligne. Ordres : budget à encoder, estimations d'abord (V, X), puis
    # l'ordre de A (phase, n°) ; points A, B, C : ampleur décroissante puis n° (comme ProjOrdreRegle) ; D : n° ; les autres : l'ordre de A
    # (ProjOrdre), gardé par Filter
    cond = 'Switch(o, ' + ', '.join(f'"{k}", ' + ('If(locFilEcarts, Cmp, RB)' if k == 'ecart' else c) for k, _, _, c in FIL if k != 'tous') + ', true)'
    tri = ('Switch(o, "budget", SortByColumns(t, "V", SortOrder.Ascending, "X", SortOrder.Ascending, "R", SortOrder.Ascending, "Num", '
           'SortOrder.Ascending), ' + ', '.join(f'"{k}", ' + ('If(locFilEcarts, SortByColumns(t, "Ec", SortOrder.Descending, "Num", '
                                                 'SortOrder.Ascending), ' if r == 'B' else '') + f'SortByColumns(t, "Am{r}", SortOrder.Descending, '
                                                 '"Num", SortOrder.Ascending)' + (')' if r == 'B' else '') for k, r in REGLE_FIL.items() if r != 'D')
           + ', "sansmontant", SortByColumns(t, "Num", SortOrder.Ascending), t)')
    items = f'=With({{o: {ONG}}}, With({{t: Filter({b}, {cond})}}, {tri}))'
    # T22, tour 2 (décision 3 de l'arbitre, D5 de la direction) : toute liste et « Aller à » ouvrent la vue projet sur « Dates et suivi »
    ONGLET_VUE = '"dates"'
    # écart d'un projet : la seule écriture de A, en € et % du budget (arbitrage 2.1, D25) ; motif de C : ProjRegleMotif de A. Point D
    # (T22, tour 3) : pas de motif, il répétait la colonne « Suivi budgétaire » ; la note est celle des autres onglets
    note = ('Switch(' + ONG + ', "ecart", "écart " & ThisItem.EcartB, "depasse", "engagé − budget : " & ThisItem.EcartA, "verifier", '
            'ThisItem.MotifC, If(ThisItem.Vide4 && !IsBlank(ThisItem.SuiviAu), "suivi au " & '
            'ProjDate(ThisItem.SuiviAu) & " sans aucun montant repris", ""))')
    montants = [('Budget', 596), ('Estim', 728), ('Engage', 860), ('Facture', 992)]
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ' + NOM_SITE + ' & ", phase " & ThisItem.Phase & If(ThisItem.Vide4, '
             '", aucun des quatre montants renseigné", ", budget TVAC " & ProjEurExact(ThisItem.Budget)) & With({n: ' + note + '}, If(IsBlank(n), '
             '"", ", " & n)) & ". Ouvrir la vue projet, onglet Dates et suivi"')
    tpl = [
        {f'{P}_btnLigne': bouton(0, 0, 1262, 46, nav_projet(ONGLET_VUE, 'file'), label, Tooltip='=ThisItem.Num & " " & ThisItem.Intitule')},
        {f'{P}_rectLigneSep': rect(16, 45, 1246, 1, '=gPal.Ligne')},
        {f'{P}_lblNum': lbl('=ThisItem.Num', 16, 4, 100, 20, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblFM': lbl('=If(IsBlank(ThisItem.FM), "FM non renseigné", ProjFmProvisoire(ThisItem.FM), "FM provisoire", ThisItem.FM)',
                           16, 24, 104, 18, 9, '=If(ProjFmProvisoire(ThisItem.FM), gPal.Encre2, gPal.Encre)', Italic='=IsBlank(ThisItem.FM)',
                           Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblIntitule': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, {l2(292)})', 120, 0, 292, 46, 10, '=gPal.Encre', PaddingTop='=0',
                                 PaddingBottom='=0')},
        {f'{P}_lblHopital': lbl('=' + NOM_SITE, 420, 4, 170, 20, 10, '=gPal.Encre', Wrap='=false')},
    ] + crans(P, 'Cran', 420, 30) + [
        {f'{P}_lblPhase': lbl('=ThisItem.Phase', 462, 24, 130, 18, 9, '=gPal.Encre2', Wrap='=false')},
    ]
    for k, x in montants:
        # T22 (décision 1 de l'arbitre, F3, F8) : un montant à centimes s'écrit au centime (ProjEurExact de A), sinon en euros entiers
        tpl.append({f'{P}_lbl{k}': lbl(f'=ProjEurExact(ThisItem.{k})', x, 4, 128, 20, 10, f'=If(IsBlank(ThisItem.{k}), gPal.Encre2, gPal.Encre)',
                                       Italic=f'=IsBlank(ThisItem.{k})', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                                       Visible='=!ThisItem.Vide4')})
    tpl += [
        # D18 : une seule mention quand les quatre montants sont vides
        {f'{P}_lblVide4': lbl('="aucun des quatre montants renseigné"', 596, 4, 524, 20, 10, '=gPal.Encre2', Italic='=true', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0', Visible='=ThisItem.Vide4')},
        {f'{P}_lblSuivi': lbl('=If(IsBlank(ThisItem.SuiviAu), "aucun suivi budgétaire", "au " & ProjDate(ThisItem.SuiviAu))', 1124, 4, 138, 20,
                              'If(IsBlank(ThisItem.SuiviAu), 9, 10)',
                              '=If(IsBlank(ThisItem.SuiviAu), gPal.Encre2, gPal.Encre)', Italic='=IsBlank(ThisItem.SuiviAu)', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0')},
        # D19 : la note se place sous les colonnes qu'elle compare (écart : budget et estimation ; dépassement : jusqu'à l'engagé)
        {f'{P}_lblNote': lbl('=' + note, 596, 24, f'Switch({ONG}, "ecart", 260, "depasse", 392, 524)', 18, 9, '=gPal.Encre',
                             '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
    ]
    # T22, tour 2 (BEA R6, relais de A) : sous la date de suivi, « Poser les dates » pour un projet sans Début ou aux dates incohérentes
    tpl += poser(P, 'Poser', 1124, 24, 138, 20, 'file', 9, 'gProjDroit && (IsBlank(ThisItem.Debut) || ThisItem.Ko)')
    vide = (f'"Aucun projet dans la file « " & LookUp(FilOnglets, Cle = {ONG}, Lib) & " » pour " & {PERIM_LIB} & If(!IsBlank(gProj.Phase), '
            '" en phase " & gProj.Phase, "") & "."')
    pied = ('With({l: fil_galLignes.AllItems}, PlaPluriel(CountRows(l), "projet", "projets") & " · montants TVAC · renseignés : '
            'Budget TVAC " & CountRows(Filter(l, !IsBlank(Budget))) & "/" & CountRows(l) & " · Estimation revue " & CountRows(Filter(l, '
            '!IsBlank(Estim))) & "/" & CountRows(l) & " · Engagé " & CountRows(Filter(l, !IsBlank(Engage))) & "/" & CountRows(l) & " · Facturé " '
            '& CountRows(Filter(l, !IsBlank(Facture))) & "/" & CountRows(l))')
    ch += [
        gal(f'{P}_galLignes', items, 72, 256, 1278, 460, 46, tpl, AccessibleLabel=f'="File " & LookUp(FilOnglets, Cle = {ONG}, Lib)', **vl),
        {f'{P}_lblVide': lbl('=' + vide, 96, 290, 1100, 30, 13, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Live='=Live.Polite',
                             Visible=f'={PRET} && !{ONG_NC} && IsEmpty({P}_galLignes.AllItems)')},
        {f'{P}_lblNcT': lbl(f'="Non calculé : " & LookUp(FilOnglets, Cle = {ONG}, Lib)', 96, 290, 1100, 30, 13, '=gPal.Danger',
                            '=FontWeight.Semibold', Wrap='=false', Live='=Live.Polite', Visible=f'={PRET} && {ONG_NC}')},
        {f'{P}_lblNcTexte': lbl('="Le réglage de ce point d\'attention est illisible ou absent dans « MIHA - Paramètres » : MIHA ne suppose aucune '
                                'valeur et ne liste aucun projet à sa place. Un administrateur peut le corriger dans les Paramètres du module."',
                                96, 324, 1000, 50, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                Visible=f'={PRET} && {ONG_NC}')},
        {f'{P}_lblPied': lbl('=' + pied, 88, 724, 800, 26, 10, '=gPal.Encre2', Wrap='=false', **vl)},
        {f'{P}_lblPiedClic': lbl('="Clic : vue du projet, onglet Dates et suivi" & If(gProjDroit, "", " · lecture seule")', 892, 724,
                                 442, 26, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', **vl)},
    ]
    ch += perim_liste
    # entrée par Navigate(Scr_ProjFile, …, {locFilOnglet: "…"}) acceptée (D8) ; une clé inconnue revient à « Budget à encoder »
    return ecran_b('Scr_ProjFile', P, ch, 'File de travail', 'UpdateContext({locFilPerim: false}); '
                   'If(IsBlank(LookUp(FilOnglets, Cle = locFilOnglet)), UpdateContext({locFilOnglet: "budget"})); '
                   'UpdateContext({locFilEcarts: locFilEcarts = true}); ' + FIL_CHARGER, 'file')


def nouveaux():
    return [('Scr_ProjPlanning', scr_planning()), ('Scr_ProjAtlas', scr_atlas()), ('Scr_ProjFile', scr_file())]
