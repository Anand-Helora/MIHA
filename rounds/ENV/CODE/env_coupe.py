"""MIHA, module Environnement, page 2 : coupe d'un site, vue environnement (Scr_EnvCoupe, préfixe evc_), lecture seule sur Melina.

Maquette : artboard « Coupe » de l'artefact « MIHA · Module Environnement · maquette » ; décisions : rounds/ENV/TRAME_DECISION.md.
La coupe montre TOUS les blocs et étages du site tels que les donne « Helora - Business Units » (une BU = un étage) :
  - BU avec un flux B2 (colonne « Classe réglementaire » de Melina-Type) : barre orange à gauche ;
  - BU avec au moins un flux : fond de sélection, bord accent ;
  - BU sans flux : bord pointillé (même signe que « non déployé » en page 1) ;
  - filtre : les BU hors filtre restent dessinées, en retrait (la forme du site ne change pas).
BU dont l'étage n'est pas un code d'étage (ex. NA, TOUS) : hors coupe, comptées en légende.
Lecture : les collections de la page 1 (LIRE de env_tdb) ; relancée ici si la page 1 n'a pas été ouverte.
Aucune écriture : ni Patch, ni Collect vers une source, ni SubmitForm.
Usage : importé par rounds/T25/CODE/t25_assemble.py ; python3 -B env_coupe.py écrit sortie/Scr_EnvCoupe.yaml."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_tdb as E  # noqa: E402
from env_tdb import miha, T, B23, lbl, img, rect, bouton, statut, txt, svg, ico, HX, PRET, MELINA, LIRE, NIV, site_long  # noqa: E402

ECRAN, P = 'Scr_EnvCoupe', 'evc'
# préparation de la coupe du site gEnvSite (OnVisible, choix d'un site)
COUPE = ('ClearCollect(colEnvCoupe, ForAll(Filter(colEnvBU, Site = gEnvSite && IsMatch(Etage, "' + NIV + '", MatchOptions.Complete)) As b, '
         'With({f: Filter(colEnvFlux, BuId = b.Id)}, {Id: b.Id, Title: b.Title, Bloc: b.Bloc, Etage: b.Etage, Nb: CountRows(f), '
         'B2: !IsEmpty(Filter(f, Classe = "B2"))}))); '
         'Set(gEnvBlocs, With({lignes: Filter(colEnvBU, Site = gEnvSite && !IsBlank(RangEtage(Etage)))}, Sort(ForAll(Distinct(lignes, Bloc) As d, '
         'With({m: Filter(lignes, Bloc = d.Value)}, {Bloc: d.Value, RangMin: Min(m, RoundDown(RangEtage(Etage), 0)), RangMax: Max(m, RoundDown(RangEtage(Etage), 0)), '
         'Niveaux: Concat(Sort(Distinct(m, Etage), RangEtage(Value), SortOrder.Descending), Value, "|")})), Bloc))); '
         'Set(gEnvGeo, GeoCoupe(gEnvBlocs)); '
         'ClearCollect(colEnvPtsMix, Filter(Distinct(Filter(colEnvFlux, Classe = "B2"), PointId) As p, '
         '!IsEmpty(Filter(colEnvFlux As f, f.PointId = p.Value && f.Classe <> "B2")))); '
         'Set(gEnvC, {Tot: CountRows(colEnvCoupe), B2: CountRows(Filter(colEnvCoupe, B2)), SansB2: CountRows(Filter(colEnvCoupe, Nb > 0 && !B2)), '
         'Sans: CountRows(Filter(colEnvCoupe, Nb = 0)), Hors: CountRows(Filter(colEnvBU, Site = gEnvSite)) - CountRows(colEnvCoupe), '
         'HorsNoms: Concat(Distinct(Filter(colEnvBU, Site = gEnvSite && !IsMatch(Etage, "' + NIV + '", MatchOptions.Complete)), Etage), Value, ", ")}); '
         'Set(gEnvBu, LookUp(colEnvCoupe, Id = gEnvSel)); If(IsBlank(gEnvBu.Id), Set(gEnvSel, 0)); '
         # le site de la coupe devient le site choisi (décision H.2 : le site reste choisi d'un métier à l'autre ; relecture n° 3)
         'With({sx: LookUp(colSites, Nom = gEnvSite && Statut.Value = "Actif")}, If(!IsBlank(sx.ID) && sx.Nom <> gNav.Site, '
         'Set(gNav, Patch(gNav, {Pole: sx.Pôle.Value, Site: sx.Nom, SiteId: sx.ID, Bloc: "", Etage: "", Local: ""}))))')
SITE_DEF = 'First(SortByColumns(colEnvSites, "Avec", SortOrder.Descending, "N", SortOrder.Descending)).Site'
OUVRIR = f'If(IsBlank(gEnvSite), Set(gEnvSite, {SITE_DEF})); {COUPE}'
# la case répond-elle au filtre ?
DANS = 'Switch(gEnvFiltre, "b2", ThisItem.B2, "sansb2", ThisItem.Nb > 0 && !ThisItem.B2, "sans", ThisItem.Nb = 0, true)'
SEL = 'ThisItem.Id = gEnvSel'
FX = 'Filter(colEnvFlux, BuId = gEnvSel)'
VU = f'{PRET} && gEnvSel > 0'


def tete():
    return [
        {f'{P}_lblTitre': lbl('="Coupe de " & ' + site_long('gEnvSite') + ' & " · vue environnement"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Coupe sans échelle, blocs par ordre alphabétique (une BU = un étage). Cliquez une case : ses flux s\'ouvrent à droite."',
                             72, 124, 900, 20, 10, '=gPal.Encre2')},
        {f'{P}_lblMelina': lbl('="Ouvrir Melina"', 1214, 96, 136, 28, 11, '=gPal.AccentTexte', Underline='=true', Visible=f'={PRET}',
                               OnSelect=f'=Launch("{MELINA}", {{}}, LaunchTarget.New)', TabIndex='=0', Tooltip='="Ouvrir l\'accueil de Melina dans un nouvel onglet"')},
    ]


def sites():
    """Choix du site : une liste déroulante (déployés d'abord), comme le choix du bloc dans le module Locaux."""
    items = ('=ForAll(SortByColumns(colEnvSites, "Avec", SortOrder.Descending, "N", SortOrder.Descending) As s, '
             '{Value: s.Site & " · " & s.Avec & " BU avec flux sur " & s.N, Site: s.Site})')
    dd = miha.C('Classic/DropDown@2.3.1', {
        'Items': items, 'Default': '=LookUp(colEnvSites, Site = gEnvSite).Site & " · " & LookUp(colEnvSites, Site = gEnvSite).Avec & " BU avec flux sur " & LookUp(colEnvSites, Site = gEnvSite).N',
        'X': '=812', 'Y': '=148', 'Width': '=250', 'Height': '=32', 'Font': miha.FONT, 'Size': '=10', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre',
        'BorderColor': '=If(gPal.Sombre, gPal.Bouton, gPal.Encre2)', 'BorderThickness': '=1', 'ChevronBackground': '=gPal.Fond', 'ChevronFill': '=gPal.Encre',
        'HoverFill': '=gPal.Survol', 'SelectionFill': '=gPal.Actif', 'PressedFill': '=gPal.Actif', 'AccessibleLabel': '="Site"',
        'OnChange': f'=Set(gEnvSite, Self.Selected.Site); {COUPE}', 'Visible': f'={PRET}'})
    return [{f'{P}_lblSite': txt('="Site"', 772, 148, 36, 32, 10, '=gPal.Encre2', Visible=f'={PRET}')}, {f'{P}_ddSite': dd}]


def filtres():
    F = [('tout', '"Toutes les BU (" & gEnvC.Tot & ")"', 150), ('b2', '"Avec B2 (" & gEnvC.B2 & ")"', 116),
         ('sansb2', '"Avec flux, aucun B2 (" & gEnvC.SansB2 & ")"', 180), ('sans', '"Sans flux (" & gEnvC.Sans & ")"', 130)]
    ch, x = [], 72
    for cle, t, w in F:
        on = f'gEnvFiltre = "{cle}"' if cle != 'tout' else '(IsBlank(gEnvFiltre) || gEnvFiltre = "tout")'
        ch += [{f'{P}_lblF_{cle}': lbl(f'={t}', x, 148, w, 32, 10, '=gPal.Encre', f'=If({on}, FontWeight.Semibold, FontWeight.Normal)',
                                        Align='=Align.Center', Wrap='=false', Fill=f'=If({on}, gPal.Selection, gPal.Transparent)',
                                        BorderColor=f'=If({on}, gPal.AccentTexte, gPal.TraitFort)', BorderThickness='=1', Visible=f'={PRET}',
                                        HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', OnSelect=f'=Set(gEnvFiltre, "{cle}")', TabIndex='=0',
                                        FocusedBorderColor='=gPal.Focus', FocusedBorderThickness='=2',
                                        Tooltip=f'="Filtre : " & {t} & If({on}, ", actif", "")')}]
        x += w + 4
    return ch


def coupe():
    """Coupe dessinée comme celle du module Locaux : même fonction CoupeSvg (blocs, sol, sous-sols), même géométrie GeoCoupe, et par-dessus
    une galerie des blocs avec, dans chaque bloc, la galerie de ses niveaux (imbriquée, comme cou_galTours / cou_galNiv). Chaque niveau
    porte une étiquette cliquable par BU (niveau entier, et demi-case haute pour un niveau intermédiaire « b ») : orange si un flux B2,
    couleur de sélection si au moins un flux, rien si aucun flux (le dessin reste visible) ; la case porte son code d'étage,
    ses affectations sont au survol et dans le volet (TR6-A, A2)."""
    X, Y = 72, 186
    vis = dict(Visible=f'={PRET} && CountRows(gEnvBlocs) > 0')
    G = 'gEnvGeo'

    def case(suf, idf, nbf, b2f, titref, y, h):
        sel = f'ThisItem.{idf} = gEnvSel'
        dans = f'Switch(gEnvFiltre, "b2", ThisItem.{b2f}, "sansb2", ThisItem.{nbf} > 0 && !ThisItem.{b2f}, "sans", ThisItem.{nbf} = 0, true)'
        code = 'ThisItem.Code & "b"' if suf == 'B' else 'ThisItem.Code'
        bulle = (f'=ThisItem.{titref} & " · " & If(ThisItem.{nbf} = 0, "aucune affectation", ThisItem.{nbf} & If(ThisItem.{nbf} > 1, " affectations", " affectation")) & '
                 f'If(ThisItem.{b2f}, ", dont B2", "")')
        return ({f'{P}_lblCase{suf}': lbl(f'={code}', 3, y, f'{G}.P - 6', h,
                                        7 if suf == 'B' else 9,
                                        f'=If(!({dans}) || ThisItem.{nbf} = 0, gPal.Encre2, ThisItem.{b2f}, RGBA(26, 18, 6, 1), gPal.Encre)',
                                        f'=If(ThisItem.{nbf} > 0, FontWeight.Semibold, FontWeight.Normal)',
                                        Align='=Align.Center', Wrap='=false', Visible=f'=ThisItem.{idf} > 0',
                                        PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0',
                                        Fill=f'=If(!({dans}), If(gSombre, RGBA(10, 21, 23, 0.72), RGBA(240, 244, 244, 0.72)), ThisItem.{b2f}, gPal.Chaud, '
                                             f'ThisItem.{nbf} > 0, gPal.Selection, gPal.Transparent)',
                                        BorderColor=f'=If({sel}, gPal.Chaud, ({dans}) && (ThisItem.{nbf} > 0 || gEnvFiltre = "sans"), gPal.AccentTexte, gPal.Transparent)',
                                        BorderThickness=f'=If({sel}, 2, 1)',
                                        TabIndex='=-1')},
                {f'{P}_btnCase{suf}': bouton(3, y, f'{G}.P - 6', h, f'=Set(gEnvSel, ThisItem.{idf}); Set(gEnvBu, LookUp(colEnvCoupe, Id = ThisItem.{idf}))',
                                            f'=ThisItem.{titref} & ", " & If(ThisItem.{nbf} = 0, "aucune affectation", ThisItem.{nbf} & If(ThisItem.{nbf} > 1, " affectations", " affectation")) & '
                                            f'If(ThisItem.{b2f}, ", dont B2", "") & If({sel}, ", choisie", "")',
                                            Tooltip=bulle, Visible=f'=ThisItem.{idf} > 0')})

    demi = f'RoundDown({G}.R / 2, 0)'
    cases = [*case('B', 'IdB', 'NbB', 'B2B', 'TitreB', 1, f'{demi} - 2'),
             *case('', 'Id', 'Nb', 'B2', 'Titre', f'If(ThisItem.IdB > 0, {demi}, 0) + 1', f'If(ThisItem.IdB > 0, {G}.R - {demi}, {G}.R) - 2')]
    niv = (f'=With({{t: ThisItem}}, ForAll(Sequence({G}.H0 - {G}.L0 + 1), With({{c: CodeEtage({G}.H0 - Value + 1)}}, '
           'With({m: LookUp(colEnvCoupe, Bloc = t.Bloc && Etage = c), b: LookUp(colEnvCoupe, Bloc = t.Bloc && Etage = c & "b")}, '
           '{Code: c, Id: Coalesce(m.Id, 0), Titre: m.Title, Nb: Coalesce(m.Nb, 0), B2: Coalesce(m.B2, false), '
           'IdB: Coalesce(b.Id, 0), TitreB: b.Title, NbB: Coalesce(b.Nb, 0), B2B: Coalesce(b.B2, false)}))))')
    bloc = [
        {f'{P}_lblBloc': lbl('=ThisItem.Bloc', 0, f'{G}.YN', f'{G}.P', 20, 9, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', Wrap='=false')},
        B23.gal(f'{P}_galNiv', niv, 0, f'{G}.T0', f'{G}.P', f'({G}.H0 - {G}.L0 + 1) * {G}.R', f'{G}.R', cases, ShowScrollbar='=false',
                AccessibleLabel='="Bloc " & ThisItem.Bloc & ", niveaux du plus haut au plus bas"'),
    ]
    noms = (f'Concat(Sequence({G}.H0 - {G}.L0 + 1), "<text x=\'38\' text-anchor=\'end\' font-size=\'10\' fill=\'" & {HX}Encre2 & "\' y=\'" & '
            f'((Value - 1) * {G}.R + {G}.R / 2 + 4) & "\'>" & CodeEtage({G}.H0 - Value + 1) & "</text>")')
    leg = (f'"<rect x=\'0.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Chaud & "\'/>" & '
           f'"<text x=\'24\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>flux B2 (AGW 30/06/1994, art. 1, 6°)</text>" & '
           f'"<rect x=\'230.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Selection & "\' stroke=\'" & {HX}AccentTexte & "\'/>" & '
           f'"<text x=\'254\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>au moins un flux</text>" & '
           f'"<text x=\'370\' y=\'14\' font-size=\'10\' fill=\'" & {HX}Encre2 & "\'>sans couleur : aucun flux · affectations : dans le volet</text>"')
    return [
        {f'{P}_imgCoupe': img(f'=CoupeSvg(gEnvBlocs, {G}, "", "", gSombre)', X, Y, 986, 460, ImagePosition='=ImagePosition.Fill', DisabledFill='=Self.Fill',
                              AccessibleLabel='="Coupe schématique de " & gEnvSite', DisplayMode='=DisplayMode.Disabled', **vis)},
        B23.gal(f'{P}_galBlocs', '=gEnvBlocs', f'{X} + {G}.X0', Y, f'Max(1, CountRows(gEnvBlocs)) * {G}.P', f'{G}.YN + 22', f'{G}.P', bloc, horiz=True,
                ShowScrollbar='=false', AccessibleLabel='="Coupe de " & gEnvSite & " : blocs par ordre alphabétique"', **vis),
        {f'{P}_imgLegende': img(svg(700, 20, leg), X + 16, 652, 700, 20,
                                AccessibleLabel='="Légende : orange, flux B2 ; couleur de sélection, au moins un flux ; sans couleur, aucun flux ; chaque case porte son code d\'étage, ses affectations sont dans le volet"',
                                Visible=f'={PRET}')},
        {f'{P}_lblHors': txt('=If(gEnvC.Hors > 0, gEnvC.Hors & " BU hors coupe (étage " & gEnvC.HorsNoms & ")", "")', X + 730, 650, 260, 24, 9,
                             '=gPal.Encre2', Align='=Align.Right', Visible=f'={PRET}')},
        {f'{P}_lblVide': txt('="Aucune BU avec un code d\'étage pour ce site : pas de coupe."', X + 16, Y + 40, 600, 24, 11, '=gPal.Encre2',
                             Visible=f'={PRET} && CountRows(gEnvBlocs) = 0')},
    ]


def volet():
    x, y, w, h = 1074, 152, 276, 524
    vis = dict(Visible=f'={VU}')
    nbatt = 'CountRows(Filter(colEnvProp, BUID = gEnvSel && PropStatus.Value = "En attente"))'
    tpl = [
        {f'{P}_lblFxType': lbl('=ThisItem.TypeNom', 0, 2, 190, 18, 10, '=gPal.AccentTexte', Wrap='=false', Underline='=true', TabIndex='=0',
                               OnSelect='=Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)',
                               HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Tooltip='="Fiche du flux " & ThisItem.TypeNom')},
        {f'{P}_lblFxClasse': lbl('=Coalesce(ThisItem.Classe, "n.c.")', 196, 3, 46, 16, 8,
                                 '=If(ThisItem.Classe = "B2", gPal.SurAccent, gPal.Encre2)', '=FontWeight.Semibold', Align='=Align.Center',
                                 Fill='=If(ThisItem.Classe = "B2", gPal.Chaud, gPal.Transparent)', BorderColor='=gPal.TraitFort',
                                 BorderThickness='=If(ThisItem.Classe = "B2", 0, 1)',
                                 Tooltip='=If(ThisItem.Classe = "B2", "Classe B2 (AGW 30/06/1994, art. 1, 6°)", IsBlank(ThisItem.Classe), "Non classé dans Melina-Type", ThisItem.Classe = "Hors AGW 1994", "Hors AGW 1994 (autre régime, à vérifier)", "Classe " & ThisItem.Classe)')},
        {f'{P}_lblFxPoint': lbl('="point " & ThisItem.Point & If(ThisItem.Autre, '
                                '" · à vérifier : circuit " & ThisItem.CircuitType, "")', 0, 20, 244, 16, 8, '=gPal.Encre2', Wrap='=false')},
    ]
    return [
        {f'{P}_rectVolet': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=f'={PRET}')},
        {f'{P}_lblChoisir': txt('="Choisissez une BU sur la coupe pour voir ses flux, ses points de dépôt et ses propositions en attente."',
                                x + 16, y + 16, w - 32, 60, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                                Visible=f'={PRET} && gEnvSel = 0')},
        {f'{P}_lblBu': lbl('=gEnvBu.Title', x + 16, y + 12, w - 32, 26, 13, '=gPal.Encre', '=FontWeight.Semibold',
                           Role='=TextRole.Heading2', Wrap='=false', **vis)},
        {f'{P}_lblBuRes': txt(f'=gEnvBu.Nb & If(gEnvBu.Nb > 1, " affectations", " affectation") & " · " & '
                              f'If(gEnvBu.Nb = 0, "aucun point de dépôt", Concat(Distinct({FX}, Point), Value, ", ")) & " · " & '
                              f'{nbatt} & If({nbatt} > 1, " propositions en attente", " proposition en attente")', x + 16, y + 40, w - 32, 34, 9, '=gPal.Encre2',
                              VerticalAlign='=VerticalAlign.Top', **vis)},
        B23.gal(f'{P}_galFlux', f'=SortByColumns({FX}, "TypeNom")', x + 16, y + 82, w - 32, 230, 42, tpl,
                AccessibleLabel='="Flux de la BU " & gEnvBu.Title', **vis),
        {f'{P}_lblStMix': txt('="Information · un point de dépôt de cette BU reçoit du B2 et d\'autres flux : contenants séparés à vérifier sur place (AGW art. 3 et 4)."',
                              x + 16, y + 316, w - 32, 60, 9, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top',
                              Visible=f'={VU} && !IsEmpty(Filter({FX}, PointId in colEnvPtsMix.Value))')},
        {f'{P}_lblStCirc': txt(f'="À vérifier dans Melina par son propriétaire · " & With({{n: CountRows(Filter({FX}, Autre))}}, n & If(n > 1, " affectations", " affectation")) & '
                               f'" sur un circuit d\'un autre type"', x + 16, y + 382, w - 32, 52, 9, '=gPal.Encre',
                               VerticalAlign='=VerticalAlign.Top',
                               Visible=f'={VU} && !IsEmpty(Filter({FX}, Autre))')},
        {f'{P}_lblStSans': txt('="Aucun flux renseigné dans Melina pour cette BU."', x + 16, y + 82, w - 32, 24, 10, '=gPal.Encre2',
                               Visible=f'={VU} && gEnvBu.Nb = 0')},
        {f'{P}_lblFicheBu': lbl('="Fiche de la BU"', x + 16, y + h - 82, 110, 28, 11, '=gPal.AccentTexte', '=FontWeight.Semibold', Underline='=true',
                                OnSelect='=Navigate(Scr_EnvFicheBU, ScreenTransition.None)', TabIndex='=0', Tooltip='="Fiche de la BU " & gEnvBu.Title', **vis)},
        {f'{P}_lblEtageBu': lbl('="Locaux de l\'étage"', x + 134, y + h - 82, 130, 28, 11, '=gPal.AccentTexte', '=FontWeight.Semibold', Underline='=true',
                                OnSelect='=Navigate(Scr_EnvEtage, ScreenTransition.None)', TabIndex='=0', Tooltip='="Locaux de l\'étage " & gEnvBu.Title', **vis)},
        {f'{P}_lblMelinaBu': lbl('="Ouvrir Melina"', x + 16, y + h - 46, 200, 28, 11, '=gPal.AccentTexte', Underline='=true',
                                 OnSelect=f'=Launch("{MELINA}", {{}}, LaunchTarget.New)', TabIndex='=0',
                                 Tooltip='="Ouvrir l\'accueil de Melina dans un nouvel onglet"', **vis)},
    ]


def pied():
    return [{f'{P}_lblPied': txt('="Sources : Helora - Business Units (blocs et étages), Melina-Flow, Melina-Type (classe ; « n.c. » = non classé), Melina-Routing, '
                                 'Melina-Propositions. MIHA n\'écrit rien dans Melina."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=f'={PRET}')}]


def entete():
    fil = [('"Environnement"', '=Set(gNav, Patch(gNav, {Metier: "environnement"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           ('"Tableau de bord"', '=Set(gMsg, ""); Navigate(Scr_EnvTdb, ScreenTransition.None)'),
           ('"Coupe · " & gEnvSite', None)]
    ch = T.entete(P, fil)
    for nom, c in B23.T20._tous(ch):
        if nom == f'{P}_imgMetier':
            c['Properties']['Image'] = '=IcoMetier("environnement", "environnement", "#FFFFFF", gPal.HxChaudSurMarque)'
    return E.aller_env(ch, P, coupe=COUPE)


def etats():
    ch = E.etats()
    out = []
    for d in ch:
        (nom, c), = d.items()
        if nom == 'env_btnReessayer':
            c['Properties']['OnSelect'] = f'=Set(gCharge, "Lecture des listes Melina…"); {LIRE}; {OUVRIR}; Set(gCharge, "")'
        out.append({nom.replace('env_', f'{P}_', 1): c})
    return out


def rail():
    ch = E.rail()
    return [{k.replace('env_', f'{P}_', 1): v} for d in ch for k, v in d.items()]


def renomme(items):
    """Contrôles repris de env_tdb (bandeau, rail) : préfixe env_ -> evc_ dans les noms ET les formules (références internes)."""
    import json
    return json.loads(json.dumps(items).replace('env_', f'{P}_'))


def scr():
    ch = E.bandeau(P, f'Set(gCharge, "Lecture des listes Melina…"); {LIRE}; {OUVRIR}; Set(gCharge, "")') + tete() + filtres() + sites() + coupe() + volet() + pied() + etats()
    ch = B23.T20.insecables(ch)
    ch += statut(P, 32, 92) + entete() + renomme(rail())
    vis = T.ecran_vis('Set(gRail, false)', 'Set(gNav, Patch(gNav, {Metier: "environnement"}))',
                      f'Set(gCharge, "Lecture des listes Melina…"); If(gEnvEtat <> "pret", {LIRE}); {OUVRIR}; Set(gCharge, "")')
    e = B23.T20._voile(ECRAN, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return miha.emit_screen(ECRAN, e)


if __name__ == '__main__':
    import yaml
    OUT = os.path.join(ICI, 'sortie')
    os.makedirs(OUT, exist_ok=True)
    y = E.bloc(scr())
    yaml.safe_load(y)
    open(os.path.join(OUT, f'{ECRAN}.yaml'), 'w').write(y)
    print(ECRAN, y.count('Control:'), 'contrôles', len(y), 'caractères')
