"""MIHA, T21, table B : module Projets, lot 2 — Planning, Atlas, File de travail (Scr_ProjPlanning, Scr_ProjAtlas, Scr_ProjFile).

Contrat (rounds/T21/CONSIGNE.md) : B CONSOMME la couche de A sans la redéfinir.
  Lus : colProj {ID, Num, FM, Intitule, Phase, Site, Bassin, Budget, Estim, Engage, Facture, Debut, Fin, SuiviAu, Source, Le},
        gProj {Site, Bassin, Phase, Regle, Vue}, gProjLu, gProjEtat, colParam {Cle, Valeur} (lot 1) ;
        ProjetsCharger(relire), ProjPhaseRang, ProjCrans, ProjEnCours, ProjRegle, ProjMontant, ProjCouv.
  Écrits : seulement les champs Site, Bassin et Phase de gProj (filtres partagés, Patch d'enregistrement, aucune source de données),
           et gProj entier s'il est encore vide (même forme que le contrat). Aucune écriture SharePoint, aucune collection.
  Ajoutés : noms préfixés Pla, Atl, Fil (App.Formulas) ; contrôles pla_, atl_, fil_ ; variables de contexte locPla*, locAtl*, locFil*.
Expose (comme T20) :
  formules(en) -> en          section « T21 B » d'App.Formulas (appliquée après T20, puis A) ;
  ecran(nom, yaml) -> yaml    aucun écran existant n'est retouché : contrôle que les noms de B y sont libres, rend le texte inchangé ;
  nouveaux() -> [(nom, yaml)] les trois écrans.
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
CARTE = json.load(open('/home/claude/norah/rounds/T17/C/carte_simplifiee.json', encoding='utf-8'))

# ====================================================================== noms
ECRANS = ('Scr_ProjPlanning', 'Scr_ProjAtlas', 'Scr_ProjFile')
PREFIXES = ('pla', 'atl', 'fil')
VARS = ('locPlaEch', 'locPlaVue', 'locPlaGrp', 'locPlaPerim', 'locFilOnglet', 'locFilPerim')
FX = ('PlaN', 'PlaPluriel', 'PlaTrimDebut', 'PlaTrimFin', 'PlaTrimIdx', 'PlaEchCle', 'PlaEchLib', 'PlaEchCourt', 'PlaD0', 'PlaD1',
      'PlaParamMois', 'PlaSvgLigne', 'PlaSvgAxe', 'PlaSvgGrille', 'PlaSvgMarque', 'AtlSites', 'AtlCommunes', 'AtlFondD', 'AtlFondSombre',
      'AtlFondClair', 'AtlTCarte', 'AtlRayon', 'AtlCoul', 'AtlPastille', 'AtlCarteSvg', 'FilOnglets')
CONTRAT_FX = ('ProjetsCharger', 'ProjPhaseRang', 'ProjCrans', 'ProjEnCours', 'ProjRegle', 'ProjMontant', 'ProjCouv')
CONTRAT_VAR = ('colProj', 'gProj', 'gProjLu', 'gProjEtat', 'colParam')
CHAMPS_PROJ = ('ID', 'Num', 'FM', 'Intitule', 'Phase', 'Site', 'Bassin', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin', 'SuiviAu',
               'Source', 'Le')
CHAMPS_GPROJ = ('Site', 'Bassin', 'Phase', 'Regle', 'Vue')
PHASES = ('Faisabilité', 'Programmation', 'Projet', 'Exécution')
CLOTURE = 'Clôturé'
NB = ' '

# hôpitaux : libellés et place sur la carte (positions schématiques de T17 C, carte_simplifiee.json) ; pas une donnée financière.
NOMS = {'CHJ': 'Jolimont', 'CHL': 'Lobbes', 'CHN': 'Nivelles', 'CHT': 'Tubize', 'KEN': 'Kennedy', 'CON': 'Constantinople',
        'CHW': 'Warquignies', 'LNI': 'Labo de Nimy', 'HEL': 'Groupe HELORA'}
ORDRE = ['CHJ', 'CHL', 'CHN', 'CHT', 'KEN', 'CON', 'CHW', 'LNI', 'HEL']       # bassin Est, bassin Ouest, groupe (comme le pilotage T18 A)


def _sites():
    pos = {s['Site']: s for s in CARTE['sites']}
    out = []
    for i, k in enumerate(ORDRE, 1):
        s = pos.get(k)
        out.append((k, NOMS[k], s['Ville'] if s else '', s['Bassin'] if s else '', s['x'] if s else 0, s['y'] if s else 0,
                    bool(s and s['cote'] == 'g'), i, s is not None))
    return out


SITES = _sites()

# ====================================================================== morceaux de formules
PRET = 'gProjEtat = "pret"'
F_SITE = '(IsBlank(gProj.Site) || Site = gProj.Site)'
F_BASSIN = '(IsBlank(gProj.Bassin) || Bassin = gProj.Bassin)'
F_PHASE = '(IsBlank(gProj.Phase) || Phase = gProj.Phase)'
F_REGLE = '(IsBlank(gProj.Regle) || ProjRegle(gProj.Regle, ThisRecord))'
MC = 'PlaParamMois("Projets.ClotureRecenteMois")'
MH = 'Coalesce(PlaParamMois("Projets.PlanningHorizonMois"), 0)'
SANS_FILTRE_CLO = 'IsBlank(gProj.Phase) && IsBlank(gProj.Regle)'      # les clôturés ne se montrent que sans filtre de phase ni de règle
DROIT_LISTE = "IfError(DataSourceInfo('Liste des projets', DataSourceInfo.EditPermission), false)"
INIT_GPROJ = 'If(IsBlank(gProj), Set(gProj, {{Site: "", Bassin: "", Phase: "", Regle: "", Vue: "{vue}"}})); Set(gProj, Patch(gProj, {{Vue: "{vue}"}}))'
LIRE = 'Set(gCharge, "Lecture de la liste des projets…"); ProjetsCharger(true); Set(gCharge, "")'
LIRE_SI = 'If(gProjEtat <> "pret", Set(gCharge, "Lecture de la liste des projets…"); ProjetsCharger(false); Set(gCharge, ""))'
NAV_PILOTAGE = '=Set(gMsg, ""); Navigate(Scr_Projets, ScreenTransition.None, {locProjet: "", locOnglet: "", locRetour: ""})'
PERIM_LIB = ('If(!IsBlank(gProj.Site), Coalesce(LookUp(AtlSites, Site = gProj.Site, Nom), gProj.Site), !IsBlank(gProj.Bassin), '
             '"Bassin " & gProj.Bassin, "Tous les hôpitaux")')
NOM_SITE = 'Coalesce(LookUp(AtlSites, Site = ThisItem.Site, Nom), ThisItem.Site, "hôpital non renseigné")'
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


def crans(P, nom, x, y, phase='ThisItem.Phase', clo='false', h=8, **vis):
    """Phase lisible par la position : 4 crans d'une seule teinte (T18 A/B), toujours suivis du mot ; gris pour un projet clôturé."""
    return [{f'{P}_rect{nom}{i}': rect(x + 10 * (i - 1), y, 7, h, f'=If(ProjCrans({phase}) >= {i}, If({clo}, gPal.Encre2, gPal.AccentTexte), '
                                                                   'gPal.TraitFort)', **vis)} for i in range(1, 5)]


# ====================================================================== pièces communes aux trois écrans
VUES = [('pilotage', 'Pilotage', 78, None), ('atlas', 'Atlas', 58, 'Scr_ProjAtlas'), ('planning', 'Planning', 82, 'Scr_ProjPlanning'),
        ('file', 'File de travail', 112, 'Scr_ProjFile')]   # même place que T18 A et Scr_Projets du lot 1 : (732, 68), 330 px


def barre_vues(P, actif):
    """Barre des vues, dessinée à l'identique sur chaque écran de B (décision du tour 1 ; à unifier avec A au tour 2).
    « File de travail » : seulement pour qui peut écrire dans « Liste des projets » (T18 : absente pour la direction, pas grisée)."""
    ch = [{f'{P}_rectVues': rect(732, 68, f'If({DROIT_LISTE}, 330, 218)', 36, '=gPal.Transparent', BorderColor='=gPal.TraitFort',
                                 BorderThickness='=1')}]
    x = 732
    for i, (cle, lib, w, ecr) in enumerate(VUES):
        vis = {'Visible': '=' + DROIT_LISTE} if cle == 'file' else {}
        if i:
            ch.append({f'{P}_rectVueSep{i}': rect(x, 68, 1, 36, '=gPal.TraitFort', **vis)})
        if cle == actif:
            ch += [{f'{P}_rectVueActif': rect(x + 1, 69, w - 1, 34, '=gPal.Actif', **vis)},
                   {f'{P}_rectVueBarre': rect(x + 1, 101, w - 1, 2, '=gPal.AccentTexte', **vis)},
                   {f'{P}_lblVue{i}': lbl(f'="{lib}"', x, 68, w, 36, 11, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center',
                                          Wrap='=false', PaddingRight='=0', **vis)}]
        else:
            onsel = NAV_PILOTAGE if cle == 'pilotage' else f'=Set(gMsg, ""); Navigate({ecr}, ScreenTransition.None)'
            titre = 'Pilotage par hôpital' if cle == 'pilotage' else lib
            ch += [{f'{P}_btnVue{i}': bouton(x, 68, w, 36, onsel, f'="Vue {titre} du module Projets"', Tooltip=f'="{titre}"', **vis)},
                   {f'{P}_lblVue{i}': lbl(f'="{lib}"', x, 68, w, 36, 11, '=gPal.Encre2', Align='=Align.Center', Wrap='=false', PaddingRight='=0',
                                          **vis)}]
        x += w
    assert x == 1062
    # confiance : quand la liste a été lue ; relire à la demande (ProjetsCharger de A) ; Paramètres comme le lot 1
    ch.append({f'{P}_lblLu': lbl(f'=If({PRET}, "Lue le " & Text(gProjLu, "dd/mm/yyyy à hh:mm"), gProjEtat = "erreur", "Lecture impossible", '
                                 'gProjEtat = "lecture", "Lecture en cours…", "Liste non lue")', 1064, 68, 178, 36, 10, '=gPal.Encre2',
                                 Align='=Align.Right', Wrap='=false', PaddingRight='=0', Live='=Live.Polite')})
    ch += lien(P, 'Relire', 1246, 68, 64, 36, '="Relire"', '=' + LIRE,
               '="Relire la Liste des projets dans SharePoint"', Visible='=gProjEtat <> "lecture"')
    ch += [{f'{P}_btnParam': bouton(1314, 68, 36, 36, '=Set(gMsg, ""); Navigate(Scr_ProjParam, ScreenTransition.None)',
                                    '="Paramètres du module Projets"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                    Tooltip='="Paramètres du module"')},
           {f'{P}_imgParam': img('=IcoSvg("reglages", gPal.HxEncre, false)', 1323, 77, 18, 18)}]
    return ch


def haut(P, titre, sous_fx):
    return [{f'{P}_lblTitre': lbl(f'="{titre}"', 72, 62, 640, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1',
                                  Wrap='=false')},
            {f'{P}_lblSous': lbl('=' + sous_fx, 72, 98, 650, 20, 10, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite')}]


def sous_etat(fx_pret):
    return f'If({PRET}, {fx_pret}, gProjEtat = "erreur", "Liste des projets : lecture impossible", "Liste des projets : lecture en cours…")'


def _lt(t, taille=11, gras=True):
    """LargeurTexte (App.Formulas) calculée à la génération, pour un libellé fixe ; + 10 % de marge (police réelle)."""
    s = sum(0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
            0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53 for c in t)
    return int(taille * 1.3333 * (1.06 if gras else 1) * s * 1.1) + 1


def onglets(P, nom, x0, y, defs, sel_fx, onsel_fx, label_fx, vis, h=30, gras_n=False):
    """Onglets soulignés de largeur ajustée au libellé (fixe) : (clé, libellé, compte) ; le compte est une formule."""
    ch, x = [], x0
    for i, (cle, lib, n_fx) in enumerate(defs):
        w = _lt(lib) + 16 + 40
        sel = sel_fx.format(cle=cle)
        ch += [{f'{P}_btn{nom}{i}': bouton(x, y, w, h, onsel_fx.format(cle=cle), label_fx.format(lib=lib, n=n_fx, sel=sel), Visible=vis)},
               {f'{P}_lbl{nom}{i}': lbl(f'="{lib}"', x + 8, y, _lt(lib) + 4, h, 11, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                                        f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0', Visible=vis)},
               {f'{P}_lbl{nom}N{i}': lbl(f'={n_fx}', x + 12 + _lt(lib), y, 40, h, 11 if gras_n else 10, '=gPal.Encre' if gras_n else '=gPal.Encre2',
                                         '=FontWeight.Semibold' if gras_n else None, Wrap='=false', PaddingRight='=0', Visible=vis)},
               {f'{P}_rect{nom}Sel{i}': rect(x + 4, y + h - 3, w - 8, 3 if h > 30 else 2, '=gPal.AccentTexte', Visible=f'{vis} && {sel}')}]
        x += w
    return ch, x


def onglets_phase(P):
    """Onglets de phase (gProj.Phase, partagé avec le pilotage) ; nombres sur le périmètre choisi (hôpital ou bassin, règle)."""
    b = perim(phase=False)
    defs = [('', 'Toutes', f'CountRows({b})')] + [(ph, ph, f'CountIf({b}, Phase = "{ph}")') for ph in PHASES]
    ch, x = onglets(P, 'OngPhase', 118, 118, defs, 'Coalesce(gProj.Phase, "") = "{cle}"', '=Set(gProj, Patch(gProj, {{Phase: "{cle}"}}))',
                    '="Phase {lib}, " & {n} & " projets en cours" & If({sel}, ", filtre actif", "")', f'={PRET}')
    assert x <= 784, x
    return [{f'{P}_lblPhaseT': lbl('="Phase"', 72, 118, 46, 30, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={PRET}')}] + ch


def perimetre(P, var):
    """Choix de l'hôpital ou du bassin (gProj.Site, gProj.Bassin) : bouton et liste déroulante dessinée (12 lignes au plus)."""
    b = perim(site=False, bassin=False)
    items = ('=With({b: ' + b + '}, Ungroup(Table({T: Table({Site: "", Bassin: "", Lib: "Tous les hôpitaux", N: CountRows(b), Niv: 0}, '
             '{Site: "", Bassin: "Est", Lib: "Bassin Est", N: CountIf(b, Bassin = "Est"), Niv: 0}, '
             '{Site: "", Bassin: "Ouest", Lib: "Bassin Ouest", N: CountIf(b, Bassin = "Ouest"), Niv: 0})}, '
             '{T: ForAll(SortByColumns(AtlSites, "Ordre", SortOrder.Ascending) As s, {Site: s.Site, Bassin: "", Lib: s.Nom, '
             'N: CountIf(b, Site = s.Site), Niv: 1})}), "T"))')
    sel = 'Coalesce(gProj.Site, "") = ThisItem.Site && Coalesce(gProj.Bassin, "") = ThisItem.Bassin'
    principal = [
        {f'{P}_rectPerimSep': rect(788, 123, 1, 20, '=gPal.Trait', Visible=f'={PRET}')},
        {f'{P}_lblPerimT': lbl('="Hôpital"', 798, 118, 58, 30, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={PRET}')},
        {f'{P}_btnPerim': bouton(858, 118, 236, 30, f'=UpdateContext({{{var}: !{var}}})',
                                 f'="Hôpital ou bassin : " & {PERIM_LIB} & ". Ouvrir la liste des choix"', BorderColor='=gPal.Bouton',
                                 BorderThickness='=1', Visible=f'={PRET}')},
        {f'{P}_lblPerim': lbl('=' + PERIM_LIB, 870, 118, 196, 30, 11, '=gPal.Encre', Wrap='=false', Visible=f'={PRET}')},
        {f'{P}_imgPerim': img('=IcoSvg("suivant", gPal.HxEncre2, false)', 1070, 125, 16, 16, Visible=f'={PRET}')},
    ]
    tpl = [
        {f'{P}_btnPerimL': bouton(0, 0, 260, 30, f'=Set(gProj, Patch(gProj, {{Site: ThisItem.Site, Bassin: ThisItem.Bassin}})); '
                                                 f'UpdateContext({{{var}: false}})',
                                  f'=ThisItem.Lib & ", " & ThisItem.N & " projets en cours" & If({sel}, ", choix actuel", "")')},
        {f'{P}_lblPerimL': lbl('=ThisItem.Lib', '12 + ThisItem.Niv * 14', 0, 180, 30, 11, '=gPal.Encre',
                               f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
        {f'{P}_lblPerimN': lbl('=ThisItem.N', 200, 0, 48, 30, 10, '=gPal.Encre2', Align='=Align.Right', PaddingRight='=0')},
        {f'{P}_rectPerimBarre': rect(0, 0, 3, 30, '=gPal.AccentTexte', Visible=f'={sel}')},
    ]
    ouvert = f'={var} && {PRET}'
    liste = [
        # voile de fermeture : une étiquette (pas un rectangle cliquable, que l'outil remonterait au-dessus de la liste)
        {f'{P}_lblPerimVoile': lbl('=""', 0, 0, W, H, 10, '=gPal.Encre', OnSelect=f'=UpdateContext({{{var}: false}})', TabIndex='=-1',
                                   Visible=ouvert)},
        {f'{P}_rectPerimListe': rect(858, 150, 262, 'CountRows(' + f'{P}_galPerim.AllItems) * 30 + 8', '=gPal.Surface',
                                     BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=ouvert)},
        gal(f'{P}_galPerim', items, 859, 154, 260, 'CountRows(Self.AllItems) * 30', 30, tpl, ShowScrollbar='=false', Visible=ouvert,
            AccessibleLabel='="Choisir un hôpital ou un bassin"'),
    ]
    return principal, liste


def puce_regle(P, x, w=230):
    """Filtre « point d'attention » posé au pilotage (gProj.Regle) : visible ici aussi, et retirable, pour ne jamais filtrer en silence."""
    vis = f'={PRET} && !IsBlank(gProj.Regle)'
    return [{f'{P}_rectRegle': rect(x, 120, w, 26, '=gPal.Actif', BorderColor='=gPal.AccentTexte', BorderThickness='=1', Visible=vis)},
            {f'{P}_lblRegle': lbl('="Point d\'attention " & gProj.Regle & " (filtre du pilotage)"', x + 8, 120, w - 34, 26, 10, '=gPal.Encre',
                                  Wrap='=false', Visible=vis)},
            {f'{P}_btnRegle': bouton(x + w - 26, 120, 26, 26, '=Set(gProj, Patch(gProj, {Regle: ""}))',
                                     '="Retirer le filtre point d\'attention " & gProj.Regle', Visible=vis)},
            {f'{P}_imgRegle': img('=IcoSvg("fermer", gPal.HxEncre, false)', x + w - 21, 125, 16, 16, Visible=vis)}]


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
    ] + lien(P, 'Reessayer', x, y + 100, 180, 32, '=If(gProjEtat = "erreur", "Réessayer", "Lire la liste")', '=' + LIRE,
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
    ch = T20.insecables(ch)
    ch += statut(P, 32, 128) + T20.entete_module(P, [('"Projets"', NAV_PILOTAGE), (f'"{fil}"', None)]) + _rail_b(P, nom)
    vis = T.ecran_vis('Set(gRail, false)', INIT_GPROJ.format(vue=vue), vis_extra, LIRE_SI)
    ecran = T20._voile(nom, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return miha.emit_screen(nom, ecran)


# ====================================================================== App.Formulas
UDF_PLA = [
    # nombre écrit dans un SVG : toujours avec un point (la locale française mettrait une virgule et casserait le dessin)
    'PlaN(x: Number): Text = Text(Round(x, 1), "0.0", "en-US");',
    'PlaPluriel(n: Number, sing: Text, plur: Text): Text = n & " " & If(n > 1, plur, sing);',
    'PlaTrimDebut(d: Date): Date = Date(Year(d), RoundUp(Month(d) / 3, 0) * 3 - 2, 1);',
    'PlaTrimFin(d: Date): Date = DateAdd(DateAdd(PlaTrimDebut(d), 3, TimeUnit.Months), -1, TimeUnit.Days);',
    'PlaTrimIdx(d: Date): Number = Year(d) * 4 + RoundUp(Month(d) / 3, 0);',
    # échéance (T18 B, PL3 à PL7) : 1 fin dépassée, 10 trimestre en cours, 11… trimestres suivants, 99998 début sans fin,
    # 99999 clôturés depuis peu (posé par l'écran), 999999 sans Début (jamais dessiné)
    'PlaEchCle(debut: Date, fin: Date, auj: Date): Number = If(IsBlank(debut), 999999, IsBlank(fin), 99998, fin < auj, 1, '
    '10 + PlaTrimIdx(fin) - PlaTrimIdx(auj));',
    'PlaEchLib(k: Number, auj: Date): Text = If(k = 1, "Fin du projet dépassée, projet toujours en cours", k = 10, "Fin d\'ici au " & '
    'Text(PlaTrimFin(auj), "dd/mm/yyyy"), k < 99998, With({q: PlaTrimIdx(auj) + k - 11}, "Fin en T" & (Mod(q, 4) + 1) & " " & '
    'RoundDown(q / 4, 0)), k = 99998, "Début du projet renseigné, fin non renseignée", k = 99999, "Clôturés depuis peu", "Sans dates");',
    'PlaEchCourt(k: Number, auj: Date): Text = If(k = 1, "Fin dépassée", k = 10, "Fin d\'ici au " & Text(PlaTrimFin(auj), "dd/mm"), '
    'k = 99998, "Fin non renseignée", PlaEchLib(k, auj));',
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

FIL = [  # (clé, onglet, définition affichée, condition sur un projet p)
    ('budget', 'Budget à encoder', 'Projets en cours sans Budget TVAC : à reprendre depuis le fichier de contrôle budgétaire. '
     'Tri : phase la plus avancée d\'abord.', 'IsBlank(p.Budget)'),
    ('suivi', 'Jamais suivi', 'Aucune date « Suivi budgétaire au » : le projet n\'a encore été repris d\'aucun fichier de contrôle. '
     'Tri : phase la plus avancée d\'abord.', 'IsBlank(p.SuiviAu)'),
    ('ecart', 'Écarts', 'Estimation revue et Budget TVAC renseignés, budget supérieur à 0 € : l\'écart (estimation revue − budget) est '
     'calculable. Tri : plus grand écart d\'abord.', '!IsBlank(p.Estim) && !IsBlank(p.Budget) && p.Budget > 0'),
    ('depasse', 'Dépassements', 'Point d\'attention A : engagé supérieur au budget, au-delà du seuil des Paramètres. Tri : plus grand '
     'dépassement d\'abord.', 'ProjRegle("A", p)'),
    ('verifier', 'À vérifier', 'Point d\'attention C : budget à 0 € avec une estimation, ou facturé supérieur à l\'engagé. À vérifier, '
     'sans interprétation.', 'ProjRegle("C", p)'),
    ('dates', 'Sans dates', 'Aucun Début du projet : le projet ne peut pas figurer au planning. Début et Fin se complètent dans la vue projet.',
     'IsBlank(p.Debut)'),
    ('fm', 'FM provisoire', 'N° FM provisoire (« XX/… ») ou vide : à attribuer. Le rapprochement avec le fichier de contrôle se fait par le '
     'n° de projet.', 'IsBlank(p.FM) || StartsWith(p.FM, "XX")'),
    ('tous', 'Tous', 'Tous les projets en cours du périmètre choisi. Tri : phase la plus avancée d\'abord.', 'true'),
]


def _hex(en, pal, cle):
    m = re.search(rf'^{pal} = \{{(.*?)\n\}};', en, re.S | re.M)
    v = re.search(rf'\bHx{cle}: "(#[0-9A-Fa-f]{{6}})"', m.group(1))
    assert v, f'{pal}.Hx{cle} introuvable'
    return v.group(1)


def _atlas(en):
    fond = CARTE['fond']
    sites = 'AtlSites = Table(\n  ' + ',\n  '.join(
        '{Site: %s, Nom: %s, Ville: %s, Bassin: %s, x: %d, y: %d, g: %s, Ordre: %d, Carte: %s}'
        % (fx_str(k), fx_str(n), fx_str(v), fx_str(b), x, y, 'true' if g else 'false', o, 'true' if c else 'false')
        for k, n, v, b, x, y, g, o, c in SITES) + '\n);'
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
        'Concat(Filter(AtlSites, Carte) As c, With({n: Coalesce(LookUp(t, Site = c.Site, N), 0), m: Coalesce(LookUp(t, Site = c.Site, M), 0), '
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
    return ['FilOnglets = Table(\n  ' + ',\n  '.join('{Cle: %s, Lib: %s, Aide: %s, Ordre: %d}' % (fx_str(k), fx_str(l), fx_str(a), i)
                                                      for i, (k, l, a, _) in enumerate(FIL, 1)) + '\n);']


def formules(en):
    for n in FX + VARS + ECRANS:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    for n in CONTRAT_FX:
        assert re.search(rf'^{n}\(', en, re.M), f'contrat : {n} absent d\'App.Formulas (appliquer la couche A avant B)'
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
V_SANS = f'{PRET} && locPlaVue = "sans"'
DEP = 'ThisItem.K = 1 && !ThisItem.Clo'
FIN_TXT = 'If(IsBlank(ThisItem.Fin), "non renseignée", Text(ThisItem.Fin, "dd/mm/yyyy"))'
R0 = 'First(pla_galLignes.AllItems)'


def _base_planning():
    """Lignes du planning : projets en cours datés du périmètre, puis clôturés récents (seulement sans filtre de phase ni de règle)."""
    datees = perim(extra='!IsBlank(Debut)')
    clo = (f'Filter(colProj, Phase = "{CLOTURE}" && {F_SITE} && {F_BASSIN} && {SANS_FILTRE_CLO} && !IsBlank(mc) && !IsBlank(Fin) && '
           'Fin >= DateAdd(auj, -mc, TimeUnit.Months))')
    k = 'PlaEchCle(p.Debut, p.Fin, auj)'
    rec = ('{Num: p.Num, Intitule: p.Intitule, Site: p.Site, Phase: p.Phase, Debut: p.Debut, Fin: p.Fin, K: %s, G: %s, E: 1, N: 0, '
           'Clo: %s}')
    g = f'If(locPlaGrp = "hop", Coalesce(LookUp(AtlSites, Site = p.Site, Ordre), 98), {k})'
    return (f'Ungroup(Table({{T: ForAll({datees} As p, {rec % (k, g, "false")})}}, '
            f'{{T: ForAll({clo} As p, {rec % ("99999", "99999", "true")})}}), "T")')


ITEMS_PLA = (
    f'=With({{auj: Today(), mc: {MC}, mh: {MH}}}, With({{b: {_base_planning()}}}, '
    'With({v: If(IsBlank(locPlaEch), b, Filter(b, K = locPlaEch))}, '
    'With({d0: PlaD0(Min(v, Debut), auj, mh), d1: PlaD1(With({a: Max(v, Fin), c: Max(v, Debut)}, If(IsBlank(a), c, IsBlank(c) || a > c, '
    'a, c)), auj)}, '
    'ForAll(SortByColumns(Ungroup(Table({T: ForAll(Distinct(v, G) As g, Patch(First(Filter(v, G = g.Value)), {E: 0, '
    'N: CountRows(Filter(v, G = g.Value))}))}, {T: v}), "T"), "G", SortOrder.Ascending, "E", SortOrder.Ascending, "K", SortOrder.Ascending, '
    '"Fin", SortOrder.Ascending, "Debut", SortOrder.Ascending, "Num", SortOrder.Ascending) As r, Patch(r, {D0: d0, D1: d1, Auj: auj}))))))')

ITEMS_TUILES = (
    f'=With({{auj: Today(), mc: {MC}}}, With({{b: ForAll({perim(extra="!IsBlank(Debut)")} As p, {{K: PlaEchCle(p.Debut, p.Fin, auj)}})}}, '
    'SortByColumns(Ungroup(Table('
    '{T: ForAll(Distinct(b, K) As k, {K: k.Value, O: k.Value, N: CountRows(Filter(b, K = k.Value)), S: 0})}, '
    f'{{T: Table({{K: 999999, O: 99998.5, N: CountRows({perim(extra="IsBlank(Debut)")}), S: 0}})}}, '
    f'{{T: Filter(Table({{K: 99999, O: 99999, N: If(IsBlank(mc), Blank(), CountRows(Filter({CLO_TOUS}, !IsBlank(Fin) && '
    f'Fin >= DateAdd(auj, -mc, TimeUnit.Months)))), S: CountRows({CLO_TOUS})}}), {SANS_FILTRE_CLO})}}'
    '), "T"), "O", SortOrder.Ascending)))')


def _tuiles(P):
    sel = 'If(ThisItem.K = 999999, locPlaVue = "sans", locPlaVue <> "sans" && locPlaEch = ThisItem.K)'
    ntxt = 'If(IsBlank(ThisItem.N), "n.c.", "" & ThisItem.N)'
    sous = ('Switch(ThisItem.K, 999999, "sans barre", 99999, If(IsBlank(ThisItem.N), "réglage illisible", ThisItem.S = 0, "aucun clôturé", '
            '"sur " & ThisItem.S), "")')
    onsel = ('=If(ThisItem.K = 999999, UpdateContext({locPlaVue: If(locPlaVue = "sans", "", "sans"), locPlaEch: Blank()}), '
             'UpdateContext({locPlaVue: "", locPlaEch: If(locPlaEch = ThisItem.K, Blank(), ThisItem.K)}))')
    w = 'Parent.TemplateWidth'
    tpl = [
        {f'{P}_btnTuile': bouton(0, 0, f'{w} - 1', 56, onsel, f'=PlaEchCourt(ThisItem.K, Today()) & ", " & {ntxt} & If({sel}, '
                                 '", filtre actif : cliquer pour le retirer", ", cliquer pour n\'afficher que cette case")',
                                 Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_rectTuileSep': rect(f'{w} - 1', 10, 1, 36, '=gPal.Trait')},
        {f'{P}_imgTuile': img('=IcoSvg("alerte", gPal.HxDanger, false)', 12, 9, 14, 14, Visible='=ThisItem.K = 1')},
        {f'{P}_lblTuile': lbl('=PlaEchCourt(ThisItem.K, Today())', 'If(ThisItem.K = 1, 30, 12)', 4, f'{w} - If(ThisItem.K = 1, 32, 14)', 22, 10,
                              '=If(ThisItem.K = 1, gPal.Danger, gPal.Encre2)', Wrap='=false', PaddingRight='=0',
                              Tooltip='=PlaEchLib(ThisItem.K, Today())')},
        {f'{P}_lblTuileN': lbl('=' + ntxt, 12, 24, f'LargeurTexte({ntxt}, 15, true) + 8', 30, 15, '=gPal.Encre', '=FontWeight.Semibold',
                               Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTuileS': lbl('=' + sous, f'22 + LargeurTexte({ntxt}, 15, true)', 28, f'{w} - 36 - LargeurTexte({ntxt}, 15, true)', 24, 10,
                               '=gPal.Encre2', Wrap='=false')},
        {f'{P}_rectTuileSel': rect(0, 54, f'{w} - 1', 2, '=gPal.AccentTexte', Visible=f'={sel}')},
    ]
    return [{f'{P}_rectTuiles': rect(72, 156, 1278, 56, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=f'={PRET}')},
            gal(f'{P}_galTuiles', ITEMS_TUILES, 73, 156, 1276, 56, 'Min(210, RoundDown(1276 / Max(1, CountRows(Self.AllItems)), 0))', tpl,
                horiz=True, Visible=f'={PRET}', AccessibleLabel='="Échéances : cliquer une case pour n\'afficher que ses projets"')]


def _lignes(P):
    lib = (f'If(ThisItem.Clo, "Clôturés depuis peu", locPlaGrp = "hop", {NOM_SITE}, PlaEchLib(ThisItem.K, ThisItem.Auj))')
    alerte = 'ThisItem.E = 0 && ThisItem.K = 1 && !ThisItem.Clo && locPlaGrp <> "hop"'
    compte = ('If(ThisItem.Clo, PlaPluriel(ThisItem.N, "projet", "projets") & " · Fin du projet dans les " & ' + MC
              + ' & " derniers mois (réglage des Paramètres)", PlaPluriel(ThisItem.N, "projet", "projets") & If(ThisItem.K = 1 && '
              'locPlaGrp <> "hop", " · date à vérifier, ce n\'est pas forcément un retard", locPlaGrp = "hop", " datés", ""))')
    x_lib = f'If({alerte}, 36, 16)'
    hop = {'Visible': f'=ThisItem.E = 1 && {COLHOP}'}
    ligne = '=ThisItem.E = 1'
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ' + NOM_SITE + ' & ", phase " & ThisItem.Phase & '
             '", fin du projet " & ' + FIN_TXT + ' & If(' + DEP + ', ", dépassée", "") & ". Ouvrir la vue projet, onglet Dates et suivi"')
    tip = ('=ThisItem.Num & " " & ThisItem.Intitule & " · Début du projet " & Text(ThisItem.Debut, "dd/mm/yyyy") & " · Fin du projet " & '
           + FIN_TXT + ' & " · phase actuelle " & ThisItem.Phase')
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
        {f'{P}_imgFin': img('=IcoSvg("alerte", gPal.HxDanger, false)', 578, 11, 14, 14, Visible=f'=ThisItem.E = 1 && {DEP}')},
        {f'{P}_lblFin': lbl('=' + FIN_TXT, f'If({DEP}, 596, 578)', 0, 96, RH, 10,
                            f'=If({DEP}, gPal.Danger, IsBlank(ThisItem.Fin), gPal.Encre2, gPal.Encre)',
                            f'=If({DEP}, FontWeight.Semibold, FontWeight.Normal)', Italic='=IsBlank(ThisItem.Fin)', Wrap='=false', Visible=ligne)},
        {f'{P}_imgLigne': img(f'=PlaSvgLigne(ThisItem.Debut, ThisItem.Fin, ThisItem.D0, ThisItem.D1, {L_AXE}, ThisItem.Auj, {DEP}, '
                              'ThisItem.K >= 10 && ThisItem.K < 99998 && locPlaGrp <> "hop", gPal.HxBarre, gPal.HxEncre, gPal.HxDanger, '
                              'gPal.HxSelection)', X_AXE - 72, 0, L_AXE, RH, Visible=ligne, ImagePosition='=ImagePosition.Fill')},
    ]


def _sans_dates(P):
    b = perim(extra='IsBlank(Debut)')
    items = (f'=SortByColumns(ForAll({b} As p, {{Num: p.Num, Intitule: p.Intitule, Site: p.Site, Phase: p.Phase, FM: p.FM, '
             'SuiviAu: p.SuiviAu, O: Coalesce(LookUp(AtlSites, Site = p.Site, Ordre), 99), R: ProjPhaseRang(p.Phase)}), "O", SortOrder.Ascending, '
             '"R", SortOrder.Descending, "Num", SortOrder.Ascending)')
    vis = {'Visible': '=' + V_SANS}
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", sans Début du projet. Ouvrir la vue projet, onglet Dates et suivi"')
    tpl = [
        {f'{P}_btnSans': bouton(0, 0, 1262, RH, nav_projet('"dates"', 'planning'), label)},
        {f'{P}_lblSansNum': lbl('=ThisItem.Num', 16, 0, 55, RH, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblSansIntitule': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, {l2(238)})', 71, 0, 238, RH, 10, '=gPal.Encre', PaddingTop='=0',
                                     PaddingBottom='=0')},
        {f'{P}_lblSansHopital': lbl('=' + NOM_SITE, 319, 0, 104, RH, 10, '=gPal.Encre2', Wrap='=false')},
    ] + crans(P, 'CranSans', 427, 14) + [
        {f'{P}_lblSansPhase': lbl('=ThisItem.Phase', 468, 0, 104, RH, 10, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblSansSuivi': lbl('=If(IsBlank(ThisItem.SuiviAu), "aucun suivi", "au " & Text(ThisItem.SuiviAu, "dd/mm/yyyy"))', 578, 0, 150,
                                  RH, 10, '=If(IsBlank(ThisItem.SuiviAu), gPal.Encre2, gPal.Encre)', Italic='=IsBlank(ThisItem.SuiviAu)',
                                  Wrap='=false')},
        {f'{P}_lblSansFM': lbl('=If(IsBlank(ThisItem.FM), "vide", StartsWith(ThisItem.FM, "XX"), ThisItem.FM & " · provisoire", ThisItem.FM)',
                               728, 0, 220, RH, 10, '=If(IsBlank(ThisItem.FM) || StartsWith(ThisItem.FM, "XX"), gPal.Encre2, gPal.Encre)',
                               Wrap='=false')},
    ]
    entete = [('N°', 88, 50), ('Intitulé', 143, 238), ('Hôpital', 391, 100), ('Phase actuelle', 499, 140), ('Suivi budgétaire', 650, 150),
              ('N° FM', 800, 200)]
    ch = [
        {f'{P}_lblSansT': lbl(f'=With({{n: CountRows({b})}}, PlaPluriel(n, "projet en cours", "projets en cours") & " sans Début du projet'
                              ' : aucune barre n\'est possible.")', 88, 228, 1060, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                              **vis)},
        {f'{P}_lblSansS': lbl(f'=With({{s: {b}}}, CountRows(Filter(s, !IsBlank(SuiviAu))) & " avec un suivi budgétaire, " & '
                              'CountRows(Filter(s, IsBlank(SuiviAu))) & " sans aucun suivi. Tri : hôpital, puis phase la plus avancée, puis n°.")',
                              88, 252, 1060, 20, 10, '=gPal.Encre2', Wrap='=false', **vis)},
    ] + lien(P, 'RetourPlanning', 1180, 228, 154, 28, '="Revenir au planning"', '=UpdateContext({locPlaVue: ""})',
             '="Revenir au planning des projets datés"', align='Align.Right', **vis)
    ch += [{f'{P}_lblSansCol{i}': lbl(f'="{t}"', x, 276, w, 24, 10, '=gPal.Encre2', Wrap='=false', **vis)} for i, (t, x, w) in enumerate(entete)]
    ch += [{f'{P}_rectSansSep': rect(72, 300, 1278, 1, '=gPal.Trait', **vis)},
           gal(f'{P}_galSans', items, 72, 302, 1278, 448, RH, tpl, AccessibleLabel='="Projets en cours sans Début du projet"', **vis)]
    return ch


def _vide(P):
    titre = ('If(locPlaEch = 99999, "Clôturés depuis peu : aucun", !IsBlank(locPlaEch), "Aucun projet dans cette case", "Aucun projet daté" '
             '& If(!IsBlank(gProj.Site) || !IsBlank(gProj.Bassin), " pour " & ' + PERIM_LIB + ', ""))')
    clo = (f'With({{mc: {MC}, c: {CLO_TOUS}}}, With({{nd: CountRows(Filter(c, !IsBlank(Fin)))}}, If(IsBlank(mc), "Le réglage « Clôturés '
           'depuis peu : période » est vide ou illisible dans « MIHA - Paramètres » : aucun projet clôturé n\'est listé. Un administrateur '
           'peut le corriger dans les Paramètres.", "Fin du projet dans les " & mc & " derniers mois (réglage des Paramètres). Sur " & '
           'PlaPluriel(CountRows(c), "projet clôturé", "projets clôturés") & ", " & If(nd = 0, "aucun n\'a de Fin du projet", nd = 1, '
           '"1 a une Fin du projet, plus ancienne", nd & " ont une Fin du projet, plus ancienne") & " ; les autres n\'ont aucune date : ils '
           'sont comptés, jamais listés comme récents. La date « Modifié » d\'une ligne ne date pas une clôture.")))')
    datees = (f'With({{n: CountRows({perim()})}}, If(n = 0, "Aucun projet en cours dans ce périmètre et ce filtre.", "Les " & '
              'PlaPluriel(n, "projet en cours", "projets en cours") & " de ce périmètre n\'ont pas de Début du projet dans la Liste des '
              'projets : rien à placer sur l\'axe du temps. Les dates se complètent dans la vue projet."))')
    texte = (f'If(locPlaEch = 99999, {clo}, !IsBlank(locPlaEch), "Le filtre de la case ne correspond plus à aucun projet du périmètre '
             f'choisi. Retirez-le pour revoir tout le planning.", {datees})')
    nsans = f'CountRows({perim(extra="IsBlank(Debut)")})'
    vis = {'Visible': '=' + V_VIDE}
    return [
        {f'{P}_lblVideT': lbl('=' + titre, 88, 300, 1100, 30, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                              Wrap='=false', Live='=Live.Polite', **vis)},
        {f'{P}_lblVideTexte': lbl('=' + texte, 88, 334, 1000, 70, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                  **vis)},
    ] + lien(P, 'VideAction', 88, 410, 320, 30, f'=If(!IsBlank(locPlaEch), "Retirer le filtre de la case", "Afficher les " & {nsans} & '
             '" projets sans dates")', '=If(!IsBlank(locPlaEch), UpdateContext({locPlaEch: Blank()}), UpdateContext({locPlaVue: "sans"}))',
             '=If(!IsBlank(locPlaEch), "Retirer le filtre de la case", "Afficher les projets sans dates")', taille=11,
             Visible=f'={V_VIDE} && (!IsBlank(locPlaEch) || {nsans} > 0)')


def scr_planning():
    P = 'pla'
    n_tot = f'CountRows({perim()})'
    sous = sous_etat(
        f'With({{t: {perim()}}}, With({{n: CountRows(Filter(t, !IsBlank(Debut))), N: CountRows(t), f: CountRows(Filter(t, !IsBlank(Debut) && '
        f'!IsBlank(Fin)))}}, If(!IsBlank(gProj.Site) || !IsBlank(gProj.Bassin), {PERIM_LIB} & " : ", "") & If(N = 0, "aucun projet en cours '
        'dans ce filtre.", n = 0, "aucun projet daté sur " & N & " en cours.", PlaPluriel(n, "projet daté", "projets datés") & " sur " & N & '
        '" en cours, dont " & f & " avec une Fin du projet ; " & (N - n) & " sans dates.")))')
    perim_ch, perim_liste = perimetre(P, 'locPlaPerim')
    horizon = ('With({m: PlaParamMois("Projets.PlanningHorizonMois")}, If(IsBlank(m), "Horizon : réglage illisible dans les Paramètres, '
               'calé sur les dates", m = 0, "Horizon : calé sur les dates affichées", "Horizon : les " & m & " derniers mois (Paramètres)"))')
    grp = [('Ech', 'Échéance', '""', 'locPlaGrp <> "hop"', 186, 88), ('Hop', 'Hôpital', '"hop"', 'locPlaGrp = "hop"', 278, 76)]
    ch = haut(P, 'Planning des projets', sous) + barre_vues(P, 'planning') + onglets_phase(P) + perim_ch + puce_regle(P, 1106) + _tuiles(P)
    ch += [{f'{P}_rectPanneau': rect(72, 222, 1278, 534, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')}]
    ch += etat_lecture(P, 96, 300, 900)
    # barre d'outils, en-têtes de colonnes, axe
    vm = {'Visible': '=' + V_MAIN}
    ch += [{f'{P}_lblGrpT': lbl('="Regrouper par"', 88, 228, 96, 28, 10, '=gPal.Encre2', Wrap='=false', **vm)}]
    for k, t, val, sel, x, w in grp:
        ch += [{f'{P}_btnGrp{k}': bouton(x, 230, w, 24, f'=UpdateContext({{locPlaGrp: {val}}})', f'="Regrouper par {t.lower()}" & If({sel}, '
                                         '", choix actuel", "")', Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)', **vm)},
               {f'{P}_lblGrp{k}': lbl(f'="{t}"', x, 230, w, 24, 10, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                                      f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false',
                                      PaddingRight='=0', **vm)},
               {f'{P}_rectGrp{k}': rect(x, 252, w, 2, '=gPal.AccentTexte', Visible=f'={V_MAIN} && {sel}')}]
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
        # aujourd'hui : un seul trait continu, de la bande de l'axe au bas des lignes (T18 B, PL8)
        {f'{P}_rectAujourdhui': rect(f'{X_AXE} + With({{r: {R0}}}, {L_AXE} * DateDiff(r.D0, r.Auj, TimeUnit.Days) / Max(1, DateDiff(r.D0, '
                                     'r.D1, TimeUnit.Days))) - 1', 245, 2, Y_GAL + H_GAL - 245, '=gPal.Chaud', Visible='=' + V_LIST)},
    ]
    ch += _vide(P) + _sans_dates(P)
    # pied : les sans dates, comptés par hôpital ; légende
    sans = perim(extra='IsBlank(Debut)')
    pied = (f'With({{s: {sans}}}, If(IsEmpty(s), "Tous les projets en cours de ce périmètre ont un Début du projet.", "Sans dates : " & '
            'PlaPluriel(CountRows(s), "projet", "projets") & " sans Début du projet, comptés, jamais dessinés · " & Concat(Filter(ForAll('
            'SortByColumns(AtlSites, "Ordre", SortOrder.Ascending) As h, {Nom: h.Nom, N: CountRows(Filter(s, Site = h.Site))}), N > 0), '
            'Nom & " " & N, ", ") & With({k: CountRows(Filter(s, !(Site in AtlSites.Site)))}, If(k > 0, ", hôpital non renseigné ou inconnu " & k, '
            '""))))')
    ch += [{f'{P}_lblPied': lbl('=' + pied, 88, 686, 1090, 34, 10, '=gPal.Encre2', PaddingTop='=0', PaddingBottom='=0',
                                Visible='=' + V_LIST)}]
    ch += lien(P, 'VoirSans', 1186, 688, 148, 28, '="Afficher la liste"', '=UpdateContext({locPlaVue: "sans", locPlaEch: Blank()})',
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
    assert n_tot
    return ecran_b('Scr_ProjPlanning', P, ch, 'Planning', 'UpdateContext({locPlaPerim: false})', 'planning')


# ====================================================================== Scr_ProjAtlas
MX, MY = 72, 160                 # carte 720 x 430 (T17 C)
PNS = perim(site=False)          # comptes des bulles : phase, bassin, règle (pas le site : les autres bulles restent visibles)
AVEC_MONTANT = '(!IsBlank(Budget) || !IsBlank(Estim) || !IsBlank(Engage) || !IsBlank(Facture))'
T_CARTE = (f'With({{b: {PNS}}}, ForAll(AtlSites As c, {{Site: c.Site, N: CountRows(Filter(b, Site = c.Site)), '
           f'M: CountRows(Filter(b, Site = c.Site && {AVEC_MONTANT}))}}))')
COUV = [('Budget TVAC', '!IsBlank(Budget)'), ('Estimation revue', '!IsBlank(Estim)'), ('Engagé', '!IsBlank(Engage)'),
        ('Facturé', '!IsBlank(Facture)'), ('Début du projet', '!IsBlank(Debut)'), ('Suivi budgétaire', '!IsBlank(SuiviAu)')]


def _bulles(P):
    ch = []
    ordre = ['CHW', 'KEN', 'CON', 'CHJ', 'CHL', 'CHN', 'CHT', 'LNI']   # les petites bulles voisines (LNI, CON) au-dessus de KEN
    pos = {k: (x, y, n) for k, n, v, b, x, y, g, o, c in SITES if c}
    for k in ordre:
        x, y, nom = pos[k]
        n = f'CountRows(Filter({PNS}, Site = "{k}"))'
        r = f'AtlRayon({n})'
        sel = f'gProj.Site = "{k}"'
        ch.append({f'{P}_btnBulle{k}': bouton(f'{MX + x} - {r} - 3', f'{MY + y} - {r} - 3', f'2 * {r} + 6', f'2 * {r} + 6',
                                             f'=Set(gProj, Patch(gProj, {{Site: If({sel}, "", "{k}"), Bassin: ""}}))',
                                             f'="{nom}, " & {n} & " projets en cours" & If({sel}, ", filtre actif : cliquer pour le retirer", '
                                             '", cliquer pour voir ses projets")', Tooltip=f'="{nom} · " & {n} & " projets en cours"',
                                             HoverFill='=RGBA(227, 154, 75, 0.16)', Visible=f'={PRET} && {n} > 0')})
    return ch


def scr_atlas():
    P = 'atl'
    sous = sous_etat(f'With({{t: {perim()}}}, PlaPluriel(CountRows(t), "projet en cours", "projets en cours") & " dans " & '
                     'PlaPluriel(CountRows(Distinct(t, Site)), "hôpital", "hôpitaux") & " · une bulle par hôpital : cliquez-la pour voir '
                     'ses projets")')
    ch = haut(P, 'Atlas des projets', sous) + barre_vues(P, 'atlas') + onglets_phase(P)
    # bassins (gProj.Bassin) : choisir un bassin retire l'hôpital
    bb = perim(site=False, bassin=False)
    defs = [('', 'Tous', f'CountRows({bb})'), ('Est', 'Est', f'CountIf({bb}, Bassin = "Est")'), ('Ouest', 'Ouest', f'CountIf({bb}, Bassin = "Ouest")')]
    ob, xb = onglets(P, 'Bassin', 848, 118, defs, 'Coalesce(gProj.Bassin, "") = "{cle}"', '=Set(gProj, Patch(gProj, {{Bassin: "{cle}", Site: ""}}))',
                     '="Bassin {lib}, " & {n} & " projets en cours" & If({sel}, ", filtre actif", "")', f'={PRET}')
    assert xb <= 1126, xb
    ch += [{f'{P}_rectBassinSep': rect(788, 123, 1, 20, '=gPal.Trait', Visible=f'={PRET}')},
           {f'{P}_lblBassinT': lbl('="Bassin"', 798, 118, 50, 30, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={PRET}')}] + ob
    ch += puce_regle(P, 1130, 220)
    # carte : fond constant + couche vivante (T17 C) + une surface de clic par bulle
    resume = (f'"Carte des hôpitaux, nombre de projets en cours : " & With({{t: {T_CARTE}}}, Concat(Filter(ForAll(Filter(AtlSites, Carte) As s, '
              '{Nom: s.Nom, N: LookUp(t, Site = s.Site, N)}), N > 0), Nom & " " & N, ", "))')
    ch += [
        {f'{P}_imgFond': img('=If(gSombre, AtlFondSombre, AtlFondClair)', MX, MY, 720, 430, ImagePosition='=ImagePosition.Fill',
                             AccessibleLabel='=""')},
        {f'{P}_imgCarte': img(f'=If({PRET}, AtlCarteSvg({T_CARTE}, Coalesce(gProj.Site, ""), Coalesce(gProj.Bassin, ""), gSombre), "")', MX, MY,
                              720, 430, ImagePosition='=ImagePosition.Fill', AccessibleLabel='=' + resume)},
    ] + _bulles(P)
    ch += [{f'{P}_rectEtatFond': rect(MX + 16, MY + 120, 688, 170, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1',
                                      Visible=f'=!({PRET})')}] + etat_lecture(P, MX + 40, MY + 134, 640)
    # légende et aide sous la carte
    bulle = 'AtlCoul(gSombre, "bulle")'
    leg = [('Bulle', f'AtlPastille({bulle}, AtlCoul(gSombre, "sur"), false)', '="surface de la bulle = nombre de projets en cours"', 72, 330),
           ('Vide', f'AtlPastille({bulle}, AtlCoul(gSombre, "texte"), true)', '="pointillé : aucun montant renseigné"', 470, 250)]
    for k, im, t, x, w in leg:
        ch += [{f'{P}_imgLeg{k}': img('=' + im, x, 602, 16, 16)},
               {f'{P}_lblLeg{k}': lbl(t, x + 20, 596, w, 28, 10, '=gPal.Encre2', Wrap='=false')}]
    nhel = f'CountRows(Filter({PNS}, Site = "HEL"))'
    aide = ('If(IsBlank(gProj.Site), "Cliquez une bulle : les projets de l\'hôpital s\'affichent à droite. Un second clic retire le filtre.", '
            f'"Sélection : " & {PERIM_LIB} & " · " & PlaPluriel(CountRows({perim()}), "projet en cours", "projets en cours") & ". Cliquez la '
            'bulle de nouveau pour retirer le filtre.")')
    ch += [{f'{P}_imgAide': img('=IcoSvg("info", gPal.HxEncre2, false)', 72, 634, 18, 18)},
           {f'{P}_lblAide': lbl('=' + aide, 98, 628, 440, 44, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=4',
                                Visible=f'={PRET}')}]
    ch += lien(P, 'Hel', 548, 628, 244, 28, f'="Groupe HELORA, hors carte : " & {nhel}',
               '=Set(gProj, Patch(gProj, {Site: If(gProj.Site = "HEL", "", "HEL"), Bassin: ""}))',
               f'="Groupe HELORA, hors carte, " & {nhel} & " projets en cours" & If(gProj.Site = "HEL", ", filtre actif", "")',
               align='Align.Right', Visible=f'={PRET} && {nhel} > 0')
    ch += lien(P, 'Retirer', 98, 676, 160, 28, '="Retirer le filtre"', '=Set(gProj, Patch(gProj, {Site: "", Bassin: ""}))',
               '="Retirer le filtre d\'hôpital ou de bassin"', Visible=f'={PRET} && (!IsBlank(gProj.Site) || !IsBlank(gProj.Bassin))')
    # panneau de droite : sélection, couverture n/N, liste des projets
    DX, DW = 808, 542
    vp = {'Visible': '=' + PRET}
    titre = ('If(!IsBlank(gProj.Site), ' + PERIM_LIB + ' & " · " & gProj.Site, !IsBlank(gProj.Bassin), "Bassin " & gProj.Bassin, '
             '"Tous les hôpitaux")')
    sous_d = (f'With({{t: {perim()}, s: LookUp(AtlSites, Site = gProj.Site)}}, If(!IsBlank(gProj.Site) && !IsBlank(s.Ville), s.Ville & " · '
              'bassin " & s.Bassin & " · ", "") & PlaPluriel(CountRows(t), "projet en cours", "projets en cours") & If(!IsBlank(gProj.Phase), '
              '" · phase " & gProj.Phase, ""))')
    ch += [
        {f'{P}_rectDroite': rect(DX, 156, DW, 596, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblSelT': lbl('=' + titre, DX + 16, 164, DW - 32, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                             Wrap='=false', Live='=Live.Polite', **vp)},
        {f'{P}_lblSelS': lbl('=' + sous_d, DX + 16, 192, DW - 32, 20, 10, '=gPal.Encre2', Wrap='=false', **vp)},
        {f'{P}_lblCouvT': lbl(f'="Ce que la liste renseigne sur ces " & CountRows({perim()}) & " projets"', DX + 16, 222, 330, 22, 10,
                              '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', **vp)},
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
    items = (f'=SortByColumns(ForAll({perim()} As p, {{Num: p.Num, Intitule: p.Intitule, Site: p.Site, Phase: p.Phase, Budget: p.Budget, '
             'O: Coalesce(LookUp(AtlSites, Site = p.Site, Ordre), 99), R: ProjPhaseRang(p.Phase)}), "O", SortOrder.Ascending, "R", '
             'SortOrder.Descending, "Num", SortOrder.Ascending)')
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ' + NOM_SITE + ' & ", phase " & ThisItem.Phase & ", budget '
             'TVAC " & ProjMontant(ThisItem.Budget) & ". Ouvrir la vue projet"')
    tpl = [
        {f'{P}_btnLigne': bouton(0, 0, DW - 14, 42, nav_projet('"journal"', 'atlas'), label, Tooltip='=ThisItem.Num & " " & ThisItem.Intitule')},
        {f'{P}_rectLigneSep': rect(16, 41, DW - 46, 1, '=gPal.Ligne')},
        {f'{P}_lblNum': lbl('=ThisItem.Num', 16, 4, 62, 18, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblSite': lbl('=ThisItem.Site', 16, 22, 56, 16, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblIntitule': lbl('=CoupeTexte(ThisItem.Intitule, 10, 280)', 80, 4, 308, 18, 10, '=gPal.Encre', Wrap='=false')},
    ] + crans(P, 'Cran', 80, 26) + [
        {f'{P}_lblPhase': lbl('=ThisItem.Phase', 122, 21, 200, 18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblBudget': lbl('=ProjMontant(ThisItem.Budget)', 390, 4, 124, 18, 10, '=If(IsBlank(ThisItem.Budget), gPal.Encre2, gPal.Encre)',
                               Italic='=IsBlank(ThisItem.Budget)', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
    ]
    ch += [
        {f'{P}_lblListeT': lbl('="Projets"', DX + 16, 340, 80, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading3',
                               Wrap='=false', **vp)},
        {f'{P}_lblListeTri': lbl('="tri : hôpital, puis phase la plus avancée, puis n°"', DX + 96, 340, 420, 22, 10, '=gPal.Encre2',
                                 Wrap='=false', **vp)},
        {f'{P}_lblListeCol0': lbl('="N°"', DX + 16, 362, 60, 18, 9, '=gPal.Encre2', Wrap='=false', **vp)},
        {f'{P}_lblListeCol1': lbl('="Intitulé · phase actuelle"', DX + 80, 362, 200, 18, 9, '=gPal.Encre2', Wrap='=false', **vp)},
        {f'{P}_lblListeCol2': lbl('="Budget TVAC"', DX + 390, 362, 124, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                                  PaddingRight='=0', **vp)},
        {f'{P}_rectListeSep': rect(DX, 381, DW, 1, '=gPal.Trait', **vp)},
        gal(f'{P}_galProjets', items, DX, 382, DW, 336, 42, tpl, AccessibleLabel='="Projets de la sélection"', **vp),
        {f'{P}_lblListeVide': lbl('="Aucun projet en cours dans ce filtre."', DX + 16, 400, DW - 32, 30, 11, '=gPal.Encre2',
                                  Visible=f'={PRET} && IsEmpty({P}_galProjets.AllItems)')},
        {f'{P}_lblPiedDroite': lbl(f'=PlaPluriel(CountRows({P}_galProjets.AllItems), "projet", "projets") & " · clic sur une ligne : vue du '
                                   'projet, onglet Journal"', DX + 16, 722, DW - 32, 26, 10, '=gPal.Encre2', Wrap='=false', **vp)},
    ]
    return ecran_b('Scr_ProjAtlas', P, ch, 'Atlas', '', 'atlas')


# ====================================================================== Scr_ProjFile
ONG = 'Coalesce(locFilOnglet, "budget")'


def scr_file():
    P = 'fil'
    b = perim()
    sous = sous_etat(f'"Ce qui manque ou demande une vérification, projet par projet · " & If(!IsBlank(gProj.Site) || '
                     f'!IsBlank(gProj.Bassin), {PERIM_LIB} & " · ", "") & PlaPluriel(CountRows({b}), "projet en cours", "projets en cours")')
    perim_ch, perim_liste = perimetre(P, 'locFilPerim')
    ch = haut(P, 'File de travail', sous) + barre_vues(P, 'file') + onglets_phase(P) + perim_ch + puce_regle(P, 1106)
    defs = [(k, l, f'CountIf({b} As p, {c})') for k, l, _, c in FIL]
    oo, xo = onglets(P, 'Onglet', 80, 156, defs, f'{ONG} = "{{cle}}"', '=UpdateContext({{locFilOnglet: "{cle}"}})',
                     '="File {lib}, " & {n} & " projets" & If({sel}, ", affichée", "")', f'={PRET}', h=40, gras_n=True)
    assert xo <= 1346, xo
    seuil = ('ParamAffiche("Pourcentage", LookUp(colParam, Cle = "Projets.SeuilEngage", Valeur), "%", "vide", "")')
    aide = f'LookUp(FilOnglets, Cle = {ONG}, Aide) & If({ONG} = "depasse", " Seuil actuel : " & {seuil} & ".", "")'
    vp = {'Visible': '=' + PRET}
    ch += [
        {f'{P}_rectOnglets': rect(72, 156, 1278, 40, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vp)},
    ] + oo + [
        {f'{P}_lblAide': lbl('=' + aide, 88, 198, 1262, 24, 10, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite', **vp)},
        {f'{P}_rectPanneau': rect(72, 226, 1278, 494, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
    ] + etat_lecture(P, 96, 290, 900)
    cols = [('N° · N° FM', 88, 96, 'Left'), ('Intitulé', 184, 300, 'Left'), ('Hôpital · phase actuelle', 492, 170, 'Left'),
            ('Budget TVAC', 668, 128, 'Right'), ('Estimation revue', 800, 128, 'Right'), ('Engagé', 932, 128, 'Right'),
            ('Facturé', 1064, 128, 'Right'), ('Suivi budgétaire', 1200, 134, 'Right')]
    for i, (t, x, w, al) in enumerate(cols):
        ch.append({f'{P}_lblCol{i}': lbl(f'="{t}"', x, 230, w, 24, 10, '=gPal.Encre2', Align=f'=Align.{al}', Wrap='=false', PaddingRight='=0',
                                         **vp)})
    ch.append({f'{P}_rectColSep': rect(72, 255, 1278, 1, '=gPal.Trait', **vp)})
    filtres = ', '.join(f'"{k}", Filter(b As p, {c})' for k, _, _, c in FIL if k != 'tous')
    note = ('Switch(o, "ecart", "écart " & If(p.Estim > p.Budget, "+", "") & ProjMontant(p.Estim - p.Budget) & " (" & If(p.Estim > p.Budget, '
            '"+", "") & NbFr(Round((p.Estim - p.Budget) / p.Budget * 100, 1)) & " % du budget)", "depasse", If(p.Budget > 0, "engagé − budget : +" '
            '& ProjMontant(p.Engage - p.Budget) & " (+" & NbFr(Round((p.Engage - p.Budget) / p.Budget * 100, 1)) & " %)", "engagé supérieur '
            'au budget"), "verifier", If(!IsBlank(p.Budget) && p.Budget = 0 && !IsBlank(p.Estim), "budget à 0 € avec une estimation", '
            '!IsBlank(p.Facture) && !IsBlank(p.Engage) && p.Facture > p.Engage, "facturé supérieur à l\'engagé", "à vérifier"), "")')
    items = (f'=With({{b: {b}, o: {ONG}}}, SortByColumns(ForAll(Switch(o, {filtres}, b) As p, {{Num: p.Num, FM: p.FM, Intitule: p.Intitule, '
             'Site: p.Site, Phase: p.Phase, Budget: p.Budget, Estim: p.Estim, Engage: p.Engage, Facture: p.Facture, SuiviAu: p.SuiviAu, '
             'R: ProjPhaseRang(p.Phase), O: Coalesce(LookUp(AtlSites, Site = p.Site, Ordre), 99), X: Switch(o, "ecart", p.Budget - p.Estim, '
             f'"depasse", p.Budget - p.Engage, 0), Note: {note}}}), "X", SortOrder.Ascending, "R", SortOrder.Descending, "O", SortOrder.Ascending, '
             '"Num", SortOrder.Ascending))')
    montants = [('Budget', 596), ('Estim', 728), ('Engage', 860), ('Facture', 992)]
    label = ('="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ' + NOM_SITE + ' & ", phase " & ThisItem.Phase & If(IsBlank('
             'ThisItem.Note), "", ", " & ThisItem.Note) & ". Ouvrir la vue projet"')
    tpl = [
        {f'{P}_btnLigne': bouton(0, 0, 1262, 46, nav_projet(f'If({ONG} = "dates", "dates", "journal")', 'file'), label,
                                 Tooltip='=ThisItem.Num & " " & ThisItem.Intitule')},
        {f'{P}_rectLigneSep': rect(16, 45, 1246, 1, '=gPal.Ligne')},
        {f'{P}_lblNum': lbl('=ThisItem.Num', 16, 4, 90, 20, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblFM': lbl('=If(IsBlank(ThisItem.FM), "FM vide", StartsWith(ThisItem.FM, "XX"), "FM provisoire", ThisItem.FM)', 16, 24, 96,
                           18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblIntitule': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, {l2(300)})', 112, 0, 300, 46, 10, '=gPal.Encre', PaddingTop='=0',
                                 PaddingBottom='=0')},
        {f'{P}_lblHopital': lbl('=' + NOM_SITE, 420, 4, 170, 20, 10, '=gPal.Encre', Wrap='=false')},
    ] + crans(P, 'Cran', 420, 30) + [
        {f'{P}_lblPhase': lbl('=ThisItem.Phase', 462, 24, 130, 18, 9, '=gPal.Encre2', Wrap='=false')},
    ]
    for k, x in montants:
        tpl.append({f'{P}_lbl{k}': lbl(f'=ProjMontant(ThisItem.{k})', x, 4, 128, 20, 10, f'=If(IsBlank(ThisItem.{k}), gPal.Encre2, gPal.Encre)',
                                       Italic=f'=IsBlank(ThisItem.{k})', Align='=Align.Right', Wrap='=false', PaddingRight='=0')})
    tpl += [
        {f'{P}_lblSuivi': lbl('=If(IsBlank(ThisItem.SuiviAu), "aucun suivi", "au " & Text(ThisItem.SuiviAu, "dd/mm/yyyy"))', 1128, 4, 134, 20, 10,
                              '=If(IsBlank(ThisItem.SuiviAu), gPal.Encre2, gPal.Encre)', Italic='=IsBlank(ThisItem.SuiviAu)', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblNote': lbl('=ThisItem.Note', 596, 24, 524, 18, 9, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false',
                             PaddingRight='=0')},
    ]
    vide = (f'"Aucun projet dans la file « " & LookUp(FilOnglets, Cle = {ONG}, Lib) & " » pour " & If(IsBlank(gProj.Site) && IsBlank(gProj.Bassin), "tous les hôpitaux", {PERIM_LIB}) & If(!IsBlank(gProj.Phase), '
            '" en phase " & gProj.Phase, "") & "."')
    pied = ('With({l: fil_galLignes.AllItems}, PlaPluriel(CountRows(l), "projet dans la file", "projets dans la file") & " · renseignés : '
            'Budget TVAC " & CountRows(Filter(l, !IsBlank(Budget))) & "/" & CountRows(l) & " · Estimation revue " & CountRows(Filter(l, '
            '!IsBlank(Estim))) & "/" & CountRows(l) & " · Engagé " & CountRows(Filter(l, !IsBlank(Engage))) & "/" & CountRows(l) & " · Facturé " '
            '& CountRows(Filter(l, !IsBlank(Facture))) & "/" & CountRows(l))')
    ch += [
        gal(f'{P}_galLignes', items, 72, 256, 1278, 460, 46, tpl, AccessibleLabel=f'="File " & LookUp(FilOnglets, Cle = {ONG}, Lib)', **vp),
        {f'{P}_lblVide': lbl('=' + vide, 96, 290, 1100, 30, 13, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Live='=Live.Polite',
                             Visible=f'={PRET} && IsEmpty({P}_galLignes.AllItems)')},
        {f'{P}_lblPied': lbl('=' + pied, 88, 724, 900, 26, 10, '=gPal.Encre2', Wrap='=false', **vp)},
        {f'{P}_lblPiedClic': lbl(f'="Clic sur une ligne : vue du projet" & If({ONG} = "dates", ", onglet Dates et suivi", "")', 990, 724, 344,
                                 26, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', **vp)},
    ]
    ch += perim_liste
    return ecran_b('Scr_ProjFile', P, ch, 'File de travail', 'UpdateContext({locFilPerim: false}); '
                   'If(IsBlank(locFilOnglet), UpdateContext({locFilOnglet: "budget"}))', 'file')


def nouveaux():
    return [('Scr_ProjPlanning', scr_planning()), ('Scr_ProjAtlas', scr_atlas()), ('Scr_ProjFile', scr_file())]
