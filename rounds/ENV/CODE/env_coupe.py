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
from env_tdb import miha, T, B23, lbl, img, rect, bouton, statut, txt, svg, ico, HX, PRET, MELINA, LIRE  # noqa: E402

ECRAN, P = 'Scr_EnvCoupe', 'evc'
NIV = 'S-\\d+|N\\d\\db?'
# préparation de la coupe du site gEnvSite (OnVisible, choix d'un site)
COUPE = ('ClearCollect(colEnvCoupe, ForAll(Filter(colEnvBU, Site = gEnvSite && IsMatch(Etage, "' + NIV + '", MatchOptions.Complete)) As b, '
         'With({f: Filter(colEnvFlux, BuId = b.Id)}, {Id: b.Id, Title: b.Title, Bloc: b.Bloc, Etage: b.Etage, Nb: CountRows(f), '
         'B2: !IsEmpty(Filter(f, Classe = "B2"))}))); '
         'ClearCollect(colEnvBlocs, SortByColumns(Distinct(colEnvCoupe, Bloc), "Value")); '
         'ClearCollect(colEnvNiv, SortByColumns(ForAll(Distinct(colEnvCoupe, Etage) As e, {Code: e.Value, '
         'Rang: If(StartsWith(e.Value, "S"), -Value(Mid(e.Value, 3, 2)), Value(Mid(e.Value, 2, 2)) + If(EndsWith(e.Value, "b"), 0.5, 0))}), '
         '"Rang", SortOrder.Descending)); '
         'ClearCollect(colEnvPtsMix, Filter(Distinct(Filter(colEnvFlux, Classe = "B2"), PointId) As p, '
         '!IsEmpty(Filter(colEnvFlux As f, f.PointId = p.Value && f.Classe <> "B2")))); '
         'Set(gEnvC, {Tot: CountRows(colEnvCoupe), B2: CountRows(Filter(colEnvCoupe, B2)), SansB2: CountRows(Filter(colEnvCoupe, Nb > 0 && !B2)), '
         'Sans: CountRows(Filter(colEnvCoupe, Nb = 0)), Hors: CountRows(Filter(colEnvBU, Site = gEnvSite)) - CountRows(colEnvCoupe), '
         'HorsNoms: Concat(Distinct(Filter(colEnvBU, Site = gEnvSite && !IsMatch(Etage, "' + NIV + '", MatchOptions.Complete)), Etage), Value, ", "), '
         'R: Min(32, RoundDown(372 / Max(1, CountRows(colEnvNiv)), 0)), P: Min(64, RoundDown(912 / Max(1, CountRows(colEnvBlocs)), 0))}); '
         'Set(gEnvSel, 0); Set(gEnvBu, Blank())')
SITE_DEF = 'First(SortByColumns(colEnvSites, "Avec", SortOrder.Descending, "N", SortOrder.Descending)).Site'
OUVRIR = f'If(IsBlank(gEnvSite), Set(gEnvSite, {SITE_DEF})); {COUPE}'
# la case répond-elle au filtre ?
DANS = 'Switch(gEnvFiltre, "b2", ThisItem.B2, "sansb2", ThisItem.Nb > 0 && !ThisItem.B2, "sans", ThisItem.Nb = 0, true)'
SEL = 'ThisItem.Id = gEnvSel'
FX = 'Filter(colEnvFlux, BuId = gEnvSel)'
VU = f'{PRET} && gEnvSel > 0'


def tete():
    return [
        {f'{P}_lblTitre': lbl('="Coupe de " & gEnvSite & " · vue environnement"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Tous les blocs et étages du site (une BU = un étage). Un clic sur une BU montre ses flux."', 72, 124, 760, 20, 10, '=gPal.Encre2')},
        {f'{P}_imgMelina': img(ico('lien', f'{HX}AccentTexte', 16), 1192, 102, 16, 16, Visible=f'={PRET}')},
        {f'{P}_lblMelina': txt('="Ouvrir Melina"', 1214, 96, 150, 28, 11, '=gPal.AccentTexte', Underline='=true', Visible=f'={PRET}')},
        {f'{P}_btnMelina': bouton(1186, 96, 180, 28, f'=Launch("{MELINA}", {{}}, LaunchTarget.New)', '="Ouvrir l\'application Melina dans un nouvel onglet"',
                                  Visible=f'={PRET}')},
    ]


def sites():
    """Choix du site : une puce par site (déployés d'abord), pointillée si le site n'a aucun flux."""
    actif = 'ThisItem.Site = gEnvSite'
    tpl = [
        {f'{P}_lblSite': lbl('=ThisItem.Site & " " & ThisItem.Avec & "/" & ThisItem.N', 0, 0, 60, 30, 9,
                             f'=If({actif}, gPal.Encre, ThisItem.Avec > 0, gPal.AccentTexte, gPal.Encre2)',
                             f'=If({actif}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false',
                             Fill=f'=If({actif}, gPal.Selection, gPal.Transparent)',
                             BorderColor=f'=If({actif}, gPal.AccentTexte, ThisItem.Avec > 0, gPal.Trait, gPal.TraitFort)',
                             BorderStyle='=If(ThisItem.Avec > 0, BorderStyle.Solid, BorderStyle.Dashed)', BorderThickness='=1')},
        {f'{P}_btnSite': bouton(0, 0, 60, 30, f'=Set(gEnvSite, ThisItem.Site); {COUPE}',
                                '="Site " & ThisItem.Site & ", " & If(ThisItem.Avec > 0, ThisItem.Avec & " BU avec un flux sur " & ThisItem.N, '
                                'ThisItem.N & " BU, aucun flux") & If(ThisItem.Site = gEnvSite, ", choisi", "")')},
    ]
    return [B23.gal(f'{P}_galSites', '=SortByColumns(colEnvSites, "Avec", SortOrder.Descending, "N", SortOrder.Descending)',
                    72, 150, 990, 40, 64, tpl, horiz=True, ShowScrollbar='=true', Visible=f'={PRET}',
                    AccessibleLabel='="Sites, déployés d\'abord"')]


def filtres():
    F = [('tout', '"Toutes les BU (" & gEnvC.Tot & ")"', 150), ('b2', '"Avec B2 (" & gEnvC.B2 & ")"', 116),
         ('sansb2', '"Avec flux, sans B2 (" & gEnvC.SansB2 & ")"', 180), ('sans', '"Sans flux (" & gEnvC.Sans & ")"', 130)]
    ch, x = [], 72
    for cle, t, w in F:
        on = f'gEnvFiltre = "{cle}"' if cle != 'tout' else '(IsBlank(gEnvFiltre) || gEnvFiltre = "tout")'
        ch += [{f'{P}_lblF_{cle}': lbl(f'={t}', x, 196, w, 30, 10, '=gPal.Encre', f'=If({on}, FontWeight.Semibold, FontWeight.Normal)',
                                        Align='=Align.Center', Wrap='=false', Fill=f'=If({on}, gPal.Selection, gPal.Transparent)',
                                        BorderColor=f'=If({on}, gPal.AccentTexte, gPal.TraitFort)', BorderThickness='=1', Visible=f'={PRET}')},
               {f'{P}_btnF_{cle}': bouton(x, 196, w, 30, f'=Set(gEnvFiltre, "{cle}")', f'="Filtre : " & {t} & If({on}, ", actif", "")',
                                          Visible=f'={PRET}')}]
        x += w + 4
    return ch


def coupe():
    """Coupe : galerie horizontale des blocs, et dans chaque bloc une galerie verticale de ses étages (imbriquée ; WrapCount de Power Apps
    plafonne à 10, une grille à renvoi ne tient pas 23 blocs). Pour rester sous le seuil de complexité (300), une case = UNE étiquette
    cliquable : fond orange si un flux B2, fond accent si au moins un flux, pointillé si aucun flux ; chiffre = nombre de flux.
    Les noms d'étages sont une seule image SVG."""
    x, y, w, h = 72, 236, 990, 440
    vis = dict(Visible=f'={PRET}')
    case = [
        {f'{P}_lblCase': lbl('=If(ThisItem.Nb > 0, Text(ThisItem.Nb), "")', 2, 1, 'gEnvC.P - 4', 'gEnvC.R - 2', 8,
                             f'=If(!({DANS}), gPal.Encre2, ThisItem.B2, RGBA(26, 18, 6, 1), gPal.Encre)', '=FontWeight.Semibold',
                             Align='=Align.Center', Wrap='=false', Visible='=ThisItem.Existe',
                             Fill=f'=If(!({DANS}), gPal.Fond, ThisItem.B2, gPal.Chaud, ThisItem.Nb > 0, gPal.Selection, gPal.Surface)',
                             BorderColor=f'=If({SEL}, gPal.Encre, !({DANS}), gPal.Trait, ThisItem.Nb > 0, gPal.AccentTexte, gPal.TraitFort)',
                             BorderStyle=f'=If(ThisItem.Nb > 0 || {SEL}, BorderStyle.Solid, BorderStyle.Dotted)',
                             BorderThickness=f'=If({SEL}, 2, 1)',
                             OnSelect='=Set(gEnvSel, ThisItem.Id); Set(gEnvBu, LookUp(colEnvCoupe, Id = ThisItem.Id))',
                             HoverFill='=gPal.CaseSurvol', PressedFill='=gPal.CaseAppui', TabIndex='=0',
                             FocusedBorderColor='=gPal.Focus', FocusedBorderThickness='=2',
                             Tooltip='=ThisItem.Titre & " · " & If(ThisItem.Nb = 0, "aucun flux", ThisItem.Nb & " flux") & If(ThisItem.B2, ", dont B2", "")')},
    ]
    niv = ('=With({t: ThisItem}, ForAll(colEnvNiv As n, With({b: LookUp(colEnvCoupe, Bloc = t.Value && Etage = n.Code)}, '
           '{Code: n.Code, Existe: !IsBlank(b.Id), Id: Coalesce(b.Id, 0), Titre: b.Title, Nb: Coalesce(b.Nb, 0), B2: Coalesce(b.B2, false)})))')
    bloc = [
        {f'{P}_lblBloc': lbl('=ThisItem.Value', 0, 0, 'gEnvC.P', 20, 9, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', Wrap='=false')},
        B23.gal(f'{P}_galNiv', niv, 0, 22, 'gEnvC.P', 'Max(1, CountRows(colEnvNiv)) * gEnvC.R', 'gEnvC.R', case, ShowScrollbar='=false',
                AccessibleLabel='="Bloc " & ThisItem.Value & ", étages du plus haut au plus bas"'),
    ]
    noms = (f'Concat(ForAll(Sequence(CountRows(colEnvNiv)), {{i: Value, c: Index(colEnvNiv, Value).Code}}), '
            f'"<text x=\'38\' text-anchor=\'end\' font-size=\'10\' fill=\'" & {HX}Encre2 & "\' y=\'" & ((i - 1) * gEnvC.R + gEnvC.R / 2 + 4) & "\'>" & c & "</text>")')
    leg = (f'"<rect x=\'0.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Chaud & "\'/>" & '
           f'"<text x=\'24\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>flux B2 (AGW 30/06/1994, art. 1, 6°)</text>" & '
           f'"<rect x=\'230.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Selection & "\' stroke=\'" & {HX}AccentTexte & "\'/>" & '
           f'"<text x=\'254\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>au moins un flux</text>" & '
           f'"<rect x=\'370.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Surface & "\' stroke=\'" & {HX}TraitFort & "\' stroke-dasharray=\'1 2\'/>" & '
           f'"<text x=\'394\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>aucun flux · chiffre = flux de la BU</text>"')
    return [
        {f'{P}_rectCoupe': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vis)},
        {f'{P}_imgNiv': img(f'="data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'40\' height=\'" & '
                            f'Max(1, CountRows(colEnvNiv) * gEnvC.R) & "\' font-family=\'Segoe UI, sans-serif\'>" & {noms} & "</svg>")',
                            x + 8, y + 32, 40, 'Max(1, CountRows(colEnvNiv) * gEnvC.R)', ImagePosition='=ImagePosition.Fit',
                            AccessibleLabel='="Étages du site, du plus haut au plus bas : " & Concat(colEnvNiv, Code, ", ")', **vis)},
        B23.gal(f'{P}_galBlocs', '=colEnvBlocs', x + 62, y + 10, 'Max(1, CountRows(colEnvBlocs)) * gEnvC.P', '22 + Max(1, CountRows(colEnvNiv)) * gEnvC.R',
                'gEnvC.P', bloc, horiz=True, ShowScrollbar='=false',
                AccessibleLabel='="Coupe de " & gEnvSite & " : blocs par ordre alphabétique"', **vis),
        {f'{P}_imgLegende': img(svg(700, 20, leg), x + 16, y + h - 28, 700, 20,
                                AccessibleLabel='="Légende : orange, flux B2 ; accent, au moins un flux ; pointillé, aucun flux ; le chiffre est le nombre de flux de la BU"', **vis)},
        {f'{P}_lblHors': txt('=If(gEnvC.Hors > 0, gEnvC.Hors & " BU hors coupe (étage " & gEnvC.HorsNoms & ")", "")', x + 730, y + h - 30, 250, 24, 9,
                             '=gPal.Encre2', Align='=Align.Right', **vis)},
        {f'{P}_lblVide': txt('="Aucune BU avec un code d\'étage pour ce site."', x + 16, y + 40, 600, 24, 11, '=gPal.Encre2',
                             Visible=f'={PRET} && gEnvC.Tot = 0')},
    ]


def volet():
    x, y, w, h = 1074, 152, 276, 524
    vis = dict(Visible=f'={VU}')
    nbatt = 'CountRows(Filter(colEnvProp, BUID = gEnvSel && PropStatus.Value = "En attente"))'
    tpl = [
        {f'{P}_lblFxType': lbl('=ThisItem.TypeNom', 0, 2, 190, 18, 10, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblFxClasse': lbl('=Coalesce(ThisItem.Classe, "n.c.")', 196, 3, 46, 16, 8,
                                 '=If(ThisItem.Classe = "B2", gPal.SurAccent, gPal.Encre2)', '=FontWeight.Semibold', Align='=Align.Center',
                                 Fill='=If(ThisItem.Classe = "B2", gPal.Chaud, gPal.Transparent)', BorderColor='=gPal.TraitFort',
                                 BorderThickness='=If(ThisItem.Classe = "B2", 0, 1)',
                                 Tooltip='=If(ThisItem.Classe = "B2", "Classe B2 (AGW 30/06/1994, art. 1, 6°)", IsBlank(ThisItem.Classe), "Non classé dans Melina-Type", "Classe " & ThisItem.Classe)')},
        {f'{P}_lblFxPoint': lbl('="point " & ThisItem.Point & If(!IsBlank(ThisItem.CircuitType) && ThisItem.CircuitType <> ThisItem.TypeNom, '
                                '" · circuit " & ThisItem.CircuitType, "")', 0, 20, 244, 16, 8, '=gPal.Encre2', Wrap='=false')},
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
                              f'{nbatt} & " proposition(s) en attente"', x + 16, y + 40, w - 32, 34, 9, '=gPal.Encre2',
                              VerticalAlign='=VerticalAlign.Top', **vis)},
        B23.gal(f'{P}_galFlux', f'=SortByColumns({FX}, "TypeNom")', x + 16, y + 82, w - 32, 250, 42, tpl,
                AccessibleLabel='="Flux de la BU " & gEnvBu.Title', **vis),
        {f'{P}_lblStMix': txt('="À examiner · un point de dépôt de cette BU reçoit du B2 et d\'autres flux (AGW art. 3 et 4, interprétation à valider)"',
                              x + 16, y + 340, w - 32, 46, 9, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top',
                              Visible=f'={VU} && !IsEmpty(Filter({FX}, PointId in colEnvPtsMix.Value))')},
        {f'{P}_lblStCirc': txt(f'="À vérifier dans Melina · " & CountRows(Filter({FX}, !IsBlank(CircuitType) && CircuitType <> TypeNom)) & '
                               f'" flux sur un circuit d\'un autre type"', x + 16, y + 390, w - 32, 34, 9, '=gPal.Encre',
                               VerticalAlign='=VerticalAlign.Top',
                               Visible=f'={VU} && !IsEmpty(Filter({FX}, !IsBlank(CircuitType) && CircuitType <> TypeNom))')},
        {f'{P}_lblStSans': txt('="Aucun flux renseigné dans Melina pour cette BU."', x + 16, y + 82, w - 32, 24, 10, '=gPal.Encre2',
                               Visible=f'={VU} && gEnvBu.Nb = 0')},
        {f'{P}_imgMelinaBu': img(ico('lien', f'{HX}AccentTexte', 16), x + 16, y + h - 40, 16, 16, **vis)},
        {f'{P}_lblMelinaBu': txt('="Ouvrir dans Melina"', x + 38, y + h - 46, 200, 28, 11, '=gPal.AccentTexte', Underline='=true', **vis)},
        {f'{P}_btnMelinaBu': bouton(x + 10, y + h - 46, w - 20, 28, f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                                    '="Ouvrir l\'application Melina dans un nouvel onglet (BU " & gEnvBu.Title & ")"', **vis)},
    ]


def pied():
    return [{f'{P}_lblPied': txt('="Sources : Helora - Business Units (blocs et étages), Melina-Flow, Melina-Type (classe), Melina-Routing, '
                                 'Melina-Propositions. MIHA n\'écrit rien dans Melina."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=f'={PRET}')}]


def entete():
    fil = [('"Environnement"', '=Set(gNav, Patch(gNav, {Metier: "environnement"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           ('"Tableau de bord"', '=Set(gMsg, ""); Navigate(Scr_EnvTdb, ScreenTransition.None)'),
           ('"Coupe · " & gEnvSite', None)]
    ch = T.entete(P, fil)
    for nom, c in B23.T20._tous(ch):
        if nom == f'{P}_imgMetier':
            c['Properties']['Image'] = '=IcoMetier("environnement", "environnement", "#FFFFFF", gPal.HxChaudSurMarque)'
    return ch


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
    ch = renomme(E.bandeau()) + tete() + sites() + filtres() + coupe() + volet() + pied() + etats()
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
