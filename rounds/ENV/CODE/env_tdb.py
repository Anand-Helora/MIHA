"""MIHA, module Environnement, page 1 : tableau de bord du groupe (Scr_EnvTdb, préfixe env_), lecture seule sur Melina.

Décisions : rounds/ENV/TRAME_DECISION.md (+ notes d'Anand du 11/12 : « BU » et non « étages », jauges).
Maquette : artefact « MIHA · Module Environnement · maquette » (maquette/env/gen_env.py).
Sources (à ajouter dans Studio) : 'Melina-Flow', 'Melina-Type', 'Melina-Routing', 'Melina-Routing-Step', 'Melina-Propositions' ;
déjà dans l'appli : 'Helora - Business Units'. Toutes lues entières en collection (petites listes : aucune délégation).
Aucune écriture : ni Patch, ni Collect vers une source, ni SubmitForm.
Retouche d'un écran existant : la tuile « Tableau de bord » de Scr_Pole devient active pour le métier Environnement.
Syntaxe en-US (tools/fx_fr convertit pour Studio). Règles de Studio : rounds/T23/CONSIGNE.md (1 à 14).
Usage : python3 -B rounds/ENV/CODE/env_tdb.py  -> rounds/ENV/CODE/sortie/Scr_EnvTdb.yaml, Scr_Pole.yaml + comptes."""
import os
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C', '/home/claude/norah/rounds/T23/B'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from miha import C, lbl, img, rect, statut  # noqa: E402
from miha import bouton as _bouton_miha  # noqa: E402


def bouton(x, y, w, h, onselect, label, **kw):
    """Zone cliquable de l'Environnement. Elle est posée après son texte, donc au premier plan : un survol opaque
    (gPal.Survol) couvrait le texte (signalé par Anand le 12/12/2026 à 04 h 57, écran Qualité). Survol et appui
    translucides, comme dans les Locaux (miha.SURVOL, miha.APPUI)."""
    kw.setdefault('HoverFill', miha.SURVOL)
    kw.setdefault('PressedFill', miha.APPUI)
    return _bouton_miha(x, y, w, h, onselect, label, **kw)
import t23_b as B23  # noqa: E402   (helpers _prop, _insere_apres, gal, T20)

ECRAN, P = 'Scr_EnvTdb', 'env'
# classe B2 : colonne « Classe réglementaire » de Melina-Type (ajoutée le 11/12/2026 ; DASRI et cytotoxiques = B2, AGW 30/06/1994, art. 1, 6°)
MELINA = ('https://apps.powerapps.com/play/e/default-c05b1ea9-1362-43c8-b571-dd0326f7914a/a/074167e9-f619-486e-a9ff-d823e29c4aa4'
          '?tenantId=c05b1ea9-1362-43c8-b571-dd0326f7914a')
ENV = 'gNav.Metier = "environnement"'
PRET = 'gEnvEtat = "pret"'
# Données de test : un seul interrupteur, formule nommée EnvDonneesTest d'App.Formulas (tests du 12/12, R91 ; DIR11)
TEST = 'EnvDonneesTest'


def pl(n, un, plusieurs=None):
    """Accord d'un nombre (tests du 12/12, R90) : « 1 affectation », « 2 affectations »."""
    return f'{n} & If({n} > 1, " {plusieurs or un + "s"}", " {un}")'


def nom_site(code):
    """Nom court du site (Liste des sites, comme les Locaux), le code seul si le site y manque (tests du 12/12, R89 ; ENV11)."""
    return f"Coalesce(NomCourt(LookUp(colSites, Nom = {code} && Statut.Value = \"Actif\", 'nom complèt')), {code})"


def site_long(code):
    """« Jolimont (CHJ) », ou « MAU » seul quand le site manque à la Liste des sites."""
    return f'With({{nm: {nom_site(code)}}}, If(nm = {code}, nm, nm & " (" & {code} & ")"))'
HX = 'gPal.Hx'


def svg(w, h, corps):
    """Image SVG (data URI) ; corps = expression texte Power Fx."""
    return (f'="data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'{w}\' height=\'{h}\' '
            f'viewBox=\'0 0 {w} {h}\' font-family=\'Segoe UI, sans-serif\'>" & {corps} & "</svg>")')


ICO = {
    'lien': 'M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5',
    'site': 'M12 21s-7-6.5-7-11a7 7 0 0 1 14 0c0 4.5-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
    'bu': 'M4 21h16M6 21V4h12v17M9 8h2M13 8h2M9 12h2M13 12h2M9 16h2M13 16h2',
    'flux': 'M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3M18 3v4h-4M6 21v-4h4',
    'prop': 'M4 13l3-8h10l3 8v6H4zM4 13h5l1 2h4l1-2h5',
    'b2': 'M18 2l4 4M17 7l3-3M14 4l6 6M15 9l-8 8-4 1 1-4 8-8M10 12l2 2',
    'point': 'M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11v5M14 11v5',
    'qualite': 'M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3M20 6v5M15 18l2 2 4-4',
    'balance': 'M12 4v16M8 20h8M5 8h14M5 8l-3 6h6zM19 8l-3 6h6z',
    'circuit': 'M6 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM18 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM6 15V9a3 3 0 0 1 3-3h7M18 9v6a3 3 0 0 1-3 3H8',
    'alerte': 'M12 3 2 20h20zM12 10v4M12 17v.5',
}


def ico(nom, coul=f'{HX}AccentTexte', t=24):
    return (f'="data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' '
            f'stroke=\'" & {coul} & "\' stroke-width=\'1.6\' stroke-linecap=\'round\' stroke-linejoin=\'round\'><path d=\'{ICO[nom]}\'/></svg>")')


def jauge(v, n):
    """Demi-cercle 44 x 27 : fond et valeur (v sur n), sans pourcentage écrit."""
    corps = (f'"<path d=\'M4 24a18 18 0 0 1 36 0\' fill=\'none\' stroke-width=\'5\' stroke=\'" & {HX}Trait & "\'/>" & '
             f'"<path d=\'M4 24a18 18 0 0 1 36 0\' fill=\'none\' stroke-width=\'5\' stroke=\'" & {HX}AccentTexte & "\' stroke-dasharray=\'" & '
             f'Text(56.5 * ({v}) / Max({n}, 1), "0.0", "en-US") & " 200\'/>"')
    return svg(44, 27, corps)


# ====================================================================== lecture (OnVisible et Réessayer)
BU0 = 'ForAll(colEnvBUSrc As b, {Id: b.ID, Title: Trim(b.Title), Pole: Trim(b.Pôle), Site: Trim(b.Site), Bloc: Trim(b.Bloc), Etage: Trim(b.Etage)})'
FLUX = ('ForAll(Filter(colEnvFluxSrc, Actif) As f, With({bu: LookUp(colEnvBU As b, b.Id = f.\'BU d\'\'origine\'.Id), '
        'ty: LookUp(colEnvType As t, t.ID = f.\'Type de déchet\'.Id), ci: LookUp(colEnvRout As r, r.ID = f.\'Circuit logistique\'.Id)}, {BuId: f.\'BU d\'\'origine\'.Id, BU: Coalesce(bu.Title, f.\'BU d\'\'origine\'.Value), '
        'Site: Coalesce(bu.Site, First(Split(f.\'BU d\'\'origine\'.Value, "/")).Value), TypeId: f.\'Type de déchet\'.Id, TypeNom: Coalesce(ty.Title, f.\'Type de déchet\'.Value), '
        'Code: ty.\'Code du déchet\', Classe: ty.\'Classe réglementaire\'.Value, PointId: f.\'Point de dépôt\'.Id, Point: f.\'Point de dépôt\'.Value, '
        'CircId: f.\'Circuit logistique\'.Id, CircuitType: ci.\'Type de déchet\'.Value, CircuitCode: ci.\'Code du circuit\', '
        'Autre: !IsBlank(ci.\'Type de déchet\'.Id) && ci.\'Type de déchet\'.Id <> f.\'Type de déchet\'.Id}))')
SITES0 = ('ForAll(GroupBy(colEnvBU, Pole, Site, Lignes) As g, {Pole: g.Pole, Site: g.Site, N: CountRows(g.Lignes), '
          'Avec: CountRows(Filter(g.Lignes As l, l.Id in colEnvFlux.BuId))})')
# rang d'un site dans son pôle (par nombre de BU décroissant, puis nom) ; Power Fx ne compare pas deux textes avec « < »
SITES = ('With({tri: SortByColumns(colEnvSites0, "Pole", SortOrder.Ascending, "N", SortOrder.Descending, "Site", SortOrder.Ascending)}, '
         'ForAll(Sequence(CountRows(tri)), With({r: Index(tri, Value)}, {Pole: r.Pole, Site: r.Site, N: r.N, Avec: r.Avec, '
         'Rang: CountRows(Filter(FirstN(tri, Value - 1), Pole = r.Pole))})))')
POLES = ('SortByColumns(ForAll(GroupBy(colEnvSites, Pole, S) As p, {Pole: p.Pole, NbSites: CountRows(p.S), NbBU: Sum(p.S, N), '
         'Avec: Sum(p.S, Avec), Dep: CountRows(Filter(p.S, Avec > 0))}), "Pole")')
NIV = 'S-\\d+|N\\d\\db?'   # code de niveau d'un étage (coupe) ; hors de ce motif : BU hors coupe
ATT = 'Filter(colEnvProp, PropStatus.Value = "En attente")'
CHIFFRES = ('Set(gEnv, With({att: ' + ATT + ', dep: Filter(colEnvSites, Avec > 0), b2: Filter(colEnvFlux, Classe = "B2"), '
            'rout: Filter(colEnvRout, Actif)}, '
            '{NbSites: CountRows(colEnvSites), SitesDep: CountRows(dep), SitesDepNoms: Concat(dep As d, ' + site_long('d.Site') + ', ", "), '
            'BuDep: Sum(dep, N), BuAvec: Sum(dep, Avec), NbAff: CountRows(colEnvFlux), '
            'HorsDep: CountRows(Filter(colEnvBU As b, b.Site in dep.Site && !IsMatch(b.Etage, "' + NIV + '", MatchOptions.Complete))), '
            'HorsSans: CountRows(Filter(colEnvBU As b, b.Site in dep.Site && !IsMatch(b.Etage, "' + NIV + '", MatchOptions.Complete) && !(b.Id in colEnvFlux.BuId))), '
            'NbTypes: CountRows(Distinct(colEnvFlux, TypeId)), NbTypesTot: CountRows(Filter(colEnvType, Actif)), '
            'TypesNC: CountRows(Distinct(Filter(colEnvFlux, IsBlank(Classe)), TypeId)), '
            'HorsNoms: Concat(Distinct(Filter(colEnvBU As b, b.Site in dep.Site && !IsMatch(b.Etage, "' + NIV + '", MatchOptions.Complete)), Etage), Value, ", "), '
            'TypesAbsents: Concat(Filter(colEnvType, Actif && !(ID in colEnvFlux.TypeId)), Title, ", "), '
            'NbPoints: CountRows(Distinct(colEnvFlux, PointId)), NbProp: CountRows(colEnvProp), NbAtt: CountRows(att), '
            'AttMin: First(SortByColumns(att, "CapturedOn", SortOrder.Ascending)).CapturedOn, '
            'AttMax: First(SortByColumns(att, "CapturedOn", SortOrder.Descending)).CapturedOn, '
            'BuB2: Concat(Distinct(b2, BU), Value, ", "), NbBuB2: CountRows(Distinct(b2, BU)), '
            'AffB2Autre: CountRows(Filter(b2, Autre)), '
            'PtsMixtes: CountRows(Filter(Distinct(b2, PointId) As p, !IsEmpty(Filter(colEnvFlux As f, f.PointId = p.Value && f.Classe <> "B2")))), '
            'AffAutreType: CountRows(Filter(colEnvFlux, Autre)), '
            'NbCirc: CountRows(rout), CircCode: First(rout).\'Code du circuit\', CircRev: First(rout).\'Numéro de révision\', '
            'CircStatut: First(rout).\'Statut du circuit\'.Value, CircType: First(rout).\'Type de déchet\'.Value, '
            'CircDebut: First(rout).\'Date de début de validité\', CircCtrlLe: First(rout).\'Date du contrôle de conformité\', '
            'CircCtrlEtat: First(rout).\'État de conformité\'.Value, '
            'CircDepart: Coalesce(First(rout).\'Point de départ du circuit\'.Value, First(rout).\'Code du point de départ (historique)\'), '
            'CircEnl: Coalesce(First(rout).\'Zone d\'\'enlèvement\'.Value, First(rout).\'Code du local d\'\'enlèvement (historique)\'), '
            'Etapes: CountRows(Filter(colEnvEtape, \'Circuit logistique\'.Id = First(rout).ID)), '
            'Tronque: Max(CountRows(colEnvBUSrc), CountRows(colEnvFluxSrc), CountRows(colEnvProp), CountRows(colEnvType), CountRows(colEnvRout), '
            'CountRows(colEnvEtape)) >= ProjLimiteLignes, Le: Now()}))')
NOMS = ('If(IsEmpty(colEnvPoleNom), IfError(ClearCollect(colEnvPoleNom, ShowColumns(Filter(\'Liste des pôles\', StartsWith(Title, "")), '
        'Title, Description)), Clear(colEnvPoleNom)))')
NOMPOLE = 'Coalesce(LookUp(colEnvPoleNom, Title = ThisItem.Pole).Description, ThisItem.Pole)'
LIRE = ('Set(gEnvEtat, "lecture"); Set(gEnvErreur, ""); '
        'IfError(ClearCollect(colEnvType, Filter(\'Melina-Type\', StartsWith(Title, ""))); ClearCollect(colEnvRout, Filter(\'Melina-Routing\', StartsWith(Title, ""))); '
        'ClearCollect(colEnvEtape, Filter(\'Melina-Routing-Step\', StartsWith(Title, ""))); ClearCollect(colEnvProp, Filter(\'Melina-Propositions\', StartsWith(Title, ""))); '
        'ClearCollect(colEnvFluxSrc, Filter(\'Melina-Flow\', StartsWith(Title, ""))); ClearCollect(colEnvBUSrc, Filter(\'Helora - Business Units\', StartsWith(Title, ""))); '
        f'ClearCollect(colEnvBU, {BU0}); ClearCollect(colEnvFlux, {FLUX}); ClearCollect(colEnvSites0, {SITES0}); ClearCollect(colEnvSites, {SITES}); '
        f'ClearCollect(colEnvPoles, {POLES}); {CHIFFRES}; Set(gEnvLocCle, Blank()); Set(gEnvEtat, "pret"), '
        'Set(gEnvErreur, "Les listes Melina n\'ont pas pu être lues. Détail : " & FirstError.Message); Set(gEnvEtat, "erreur"))')


def txt(fx, x, y, w, h, size=11, color='=gPal.Encre', weight=None, **kw):
    return lbl(fx, x, y, w, h, size, color, weight, TabIndex='=-1', **kw)


def bandeau(p=P, relire=None):
    """Bandeau commun à tous les écrans Environnement (p = préfixe de l'écran). « relire » relance la lecture des listes, puis la
    préparation de l'écran (relire = formule de son bouton Réessayer ; par défaut, celle du tableau de bord). TR6-B, B2 : pas de
    Select() d'un bouton masqué, la formule est recopiée."""
    if relire is None:
        relire = f'Set(gCharge, "Lecture des listes Melina…"); {LIRE}; Set(gCharge, "")'
    v = dict(Visible=f'={PRET}')
    return [
        {f'{p}_rectBandeau': rect(56, 56, 1310, 30, '=If(gSombre, RGBA(42, 34, 22, 1), RGBA(253, 241, 226, 1))', BorderColor='=gPal.Chaud',
                                  BorderThickness='=1', **v)},
        {f'{p}_imgBandeau': img(ico('alerte', f'{HX}Chaud'), 72, 63, 16, 16, **v)},
        {f'{p}_lblBandeau': lbl(f'=If({TEST}, "Données Melina de test (fictives) · ", "Données Melina · ") & gEnv.SitesDep & If(gEnv.SitesDep > 1, " sites renseignés", " site renseigné") & '
                                '" sur " & gEnv.NbSites & " · lecture seule, lu le " & Text(gEnv.Le, "dd/mm/yyyy hh:mm") & " · relire  ›" & If(gEnv.Tronque, " · attention : une liste atteint la limite de lecture, chiffres peut-être incomplets", "")', 96, 56, 1240, 30, 10, '=gPal.Encre',
                                Wrap='=false', TabIndex='=0', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', OnSelect=f'={relire}',
                                Tooltip='="Relire maintenant les listes Melina et Helora - Business Units"', **v)},
    ]


def tete():
    return [
        {f'{P}_lblTitre': lbl('="Environnement · tableau de bord du groupe"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Regard en lecture seule sur les circuits de déchets de Melina."', 72, 124, 760, 20, 10, '=gPal.Encre2')},
        {f'{P}_lblMelina': lbl('="Ouvrir Melina"', 1214, 96, 136, 28, 11, '=gPal.AccentTexte', Underline='=true', TabIndex='=0',
                               OnSelect=f'=Launch("{MELINA}", {{}}, LaunchTarget.New)', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif',
                               Tooltip='="Ouvrir l\'accueil de Melina dans un nouvel onglet"', Visible=f'={PRET}')},
    ]


def tuiles():
    t = [('Sites', 'site', '1, 24', 'gEnv.SitesDep & " site" & If(gEnv.SitesDep > 1, "s", "") & " sur " & gEnv.NbSites',
          '"renseigné" & If(gEnv.SitesDep > 1, "s", "") & " dans Melina"',
          'gEnv.SitesDepNoms & " ; les " & (gEnv.NbSites - gEnv.SitesDep) & " autres : non déployés"', 'gEnv.SitesDep', 'gEnv.NbSites'),
         ('BU', 'bu', '', '(gEnv.BuAvec - gEnv.HorsDep + gEnv.HorsSans) & " BU sur " & (gEnv.BuDep - gEnv.HorsDep)',
          '"étages (BU) avec au moins un flux"',
          'If(gEnv.SitesDep = 1, gEnv.SitesDepNoms & " : ", "") & (gEnv.BuDep - gEnv.BuAvec - gEnv.HorsSans) & '
          'If(gEnv.BuDep - gEnv.BuAvec - gEnv.HorsSans > 1, " étages sans flux", " étage sans flux") & '
          'If(gEnv.HorsDep > 0, " ; " & gEnv.HorsDep & " BU hors coupe (" & gEnv.HorsNoms & If(gEnv.HorsDep > 1, ") non comptées", ") non comptée"), "")',
          '(gEnv.BuAvec - gEnv.HorsDep + gEnv.HorsSans)', '(gEnv.BuDep - gEnv.HorsDep)'),
         ('Aff', 'flux', '', pl('gEnv.NbAff', 'affectation'), 'gEnv.NbTypes & If(gEnv.NbTypes > 1, " types sur ", " type sur ") & gEnv.NbTypesTot & " · catalogue  ›"',
          pl('gEnv.NbPoints', 'point de dépôt', 'points de dépôt') + ' & " ; " & If(IsBlank(gEnv.TypesAbsents), "tous les types sont utilisés", "absent : " & gEnv.TypesAbsents)', None, None),
         ('Prop', 'prop', '', 'gEnv.NbAtt & " en attente"', '"propositions du terrain, sur " & gEnv.NbProp',
          'If(gEnv.NbAtt = 0, "aucune en attente", Text(gEnv.AttMin, "dd/mm") = Text(gEnv.AttMax, "dd/mm"), '
          '"saisies le " & Text(gEnv.AttMin, "dd/mm") & With({j: DateDiff(gEnv.AttMin, Now(), TimeUnit.Days)}, '
          'If(j <= 0, " (aujourd\'hui)", j = 1, " (hier)", " (il y a " & j & " jours)")), '
          '"saisies du " & Text(gEnv.AttMin, "dd/mm") & " au " & Text(gEnv.AttMax, "dd/mm") & '
          '" (" & DateDiff(gEnv.AttMax, Now(), TimeUnit.Days) & " à " & DateDiff(gEnv.AttMin, Now(), TimeUnit.Days) & " jours)")', None, None)]
    ch = []
    for i, (k, nom, _, gros, titre, det, v, n) in enumerate(t):
        x = 72 + i * 322
        vis = dict(Visible=f'={PRET}')
        ch += [{f'{P}_rectT{k}': rect(x, 152, 310, 104, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vis)},
               {f'{P}_imgT{k}': img(jauge(v, n) if v else ico(nom), x + 14, 166 if v else 164, 44 if v else 28, 27 if v else 28, **vis)},
               {f'{P}_lblT{k}G': txt(f'={gros}', x + 70, 160, 230, 32, 17, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', **vis)},
               {f'{P}_lblT{k}T': txt(f'={titre}', x + 70, 192, 230, 20, 10, '=gPal.Encre', Wrap='=false', **vis)},
               {f'{P}_lblT{k}D': txt(f'={det}', x + 70, 212, 230, 36, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', **vis)}]
        if k == 'Aff':    # la ligne des types ouvre le catalogue des types (aucun contrôle ajouté)
            ch[-2][f'{P}_lblTAffT'] = lbl(f'={titre}', x + 70, 192, 230, 20, 10, '=gPal.AccentTexte', Wrap='=false', Underline='=true',
                                          OnSelect='=Set(gEnvTypFiltre, "tous"); Navigate(Scr_EnvTypes, ScreenTransition.None)', TabIndex='=0',
                                          AccessibleLabel='="Catalogue des types de déchets : " & gEnv.NbTypes & " types utilisés sur " & gEnv.NbTypesTot',
                                          HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', **vis)
        if k == 'Prop':   # la tuile des propositions ouvre l'écran « Propositions du terrain » ; son titre a l'aspect d'un lien (TR6-A, A8)
            ch[-2][f'{P}_lblTPropT'] = txt(f'={titre} & "  ›"', x + 70, 192, 230, 20, 10, '=gPal.AccentTexte', Wrap='=false', Underline='=true', **vis)
            ch.append({f'{P}_btnTProp': bouton(x, 152, 310, 104, '=Set(gEnvPropFiltre, "En attente"); Navigate(Scr_EnvProps, ScreenTransition.None)',
                                               '="Propositions du terrain : " & gEnv.NbAtt & " en attente, ouvrir la liste"', **vis)})
    return ch


def puces_svg():
    """Cartes des sites d'un pôle (ThisItem de la galerie des pôles), rangées par nombre de BU."""
    dep = (f'"<rect x=\'0.5\' y=\'0.5\' width=\'55\' height=\'35\' fill=\'" & {HX}Selection & "\' stroke=\'" & {HX}AccentTexte & "\'/>" & '
           f'"<text x=\'6\' y=\'14\' font-size=\'12\' font-weight=\'600\' fill=\'" & {HX}Encre & "\'>" & s.Site & "</text>" & '
           f'"<text x=\'6\' y=\'27\' font-size=\'11\' fill=\'" & {HX}Encre & "\'>" & s.Avec & "/" & s.N & "</text>" & '
           f'"<rect x=\'0\' y=\'32\' width=\'56\' height=\'4\' fill=\'" & {HX}Trait & "\'/>" & '
           f'"<rect x=\'0\' y=\'32\' width=\'" & Max(2, Round(56 * s.Avec / Max(s.N, 1), 0)) & "\' height=\'4\' fill=\'" & {HX}AccentTexte & "\'/>"')
    non = (f'"<rect x=\'0.5\' y=\'0.5\' width=\'55\' height=\'35\' fill=\'url(#h)\' stroke=\'" & {HX}TraitFort & "\' stroke-dasharray=\'3 2\'/>" & '
           f'"<text x=\'6\' y=\'14\' font-size=\'12\' font-weight=\'600\' fill=\'" & {HX}Encre2 & "\'>" & s.Site & "</text>" & '
           f'"<text x=\'6\' y=\'27\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>" & s.N & " BU</text>"')
    corps = (f'"<defs><pattern id=\'h\' width=\'6\' height=\'6\' patternUnits=\'userSpaceOnUse\' patternTransform=\'rotate(45)\'>'
             f'<rect width=\'6\' height=\'6\' fill=\'" & {HX}Surface & "\'/><rect width=\'3\' height=\'6\' fill=\'" & {HX}Ligne & "\'/></pattern></defs>" & '
             f'Concat(SortByColumns(Filter(colEnvSites, Pole = ThisItem.Pole), "Rang") As s, "<g transform=\'translate(" & (s.Rang * 60) & " 2)\'>" & '
             f'If(s.Avec > 0, {dep}, {non}) & "</g>")')
    return svg(480, 40, corps)


def deploiement():
    x, y, w, h = 72, 268, 652, 314
    vis = dict(Visible=f'={PRET}')
    jg = (f'"<rect x=\'0\' y=\'4\' width=\'44\' height=\'4\' fill=\'" & {HX}Trait & "\'/>" & '
          f'If(ThisItem.Avec > 0, "<rect x=\'0\' y=\'4\' width=\'" & Max(2, Round(44 * ThisItem.Avec / Max(ThisItem.NbBU, 1), 0)) & "\' height=\'4\' fill=\'" & {HX}AccentTexte & "\'/>", "") & '
          f'"<text x=\'50\' y=\'10\' font-size=\'10\' fill=\'" & If(ThisItem.Avec > 0, {HX}AccentTexte, {HX}Encre2) & "\'>" & ThisItem.Avec & " avec flux</text>"')
    tpl = [
        {f'{P}_lblPole': txt(f'={NOMPOLE}', 0, 0, 124, 18, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Tooltip=f'=ThisItem.Pole & " · " & {NOMPOLE}')},
        {f'{P}_lblPoleTot': txt('=ThisItem.Pole & " · " & ' + pl('ThisItem.NbSites', 'site') + ' & " · " & ThisItem.NbBU & " BU"', 0, 17, 124, 15, 8, '=gPal.Encre2')},
        {f'{P}_imgPoleJauge': img(svg(120, 12, jg), 0, 32, 120, 12, AccessibleLabel='=ThisItem.Avec & " BU avec flux sur " & ThisItem.NbBU')},
        {f'{P}_imgPoleSites': img(puces_svg(), 128, 2, 480, 40,
                                  AccessibleLabel=f'="Sites du pôle " & {NOMPOLE} & " : " & Concat(SortByColumns(Filter(colEnvSites, Pole = ThisItem.Pole), "Rang"), '
                                                  'Site & " " & If(Avec > 0, Avec & " BU avec flux sur " & N, N & " BU, non déployé"), " ; ")')},
        # cases cliquables posées sur les cartes du dessin (même pas de 60 px, même rang) : un clic ouvre la coupe du site
        B23.gal(f'{P}_galPoleSites', '=SortByColumns(Filter(colEnvSites, Pole = ThisItem.Pole), "Rang")', 128, 4, 480, 36, 60,
                [{f'{P}_lblSiteClic': lbl('="Ouvrir la coupe de " & ThisItem.Site', 0, 0, 56, 36, 10, '=gPal.Transparent', Fill='=gPal.Transparent',
                                          HoverColor='=gPal.Transparent', PressedColor='=gPal.Transparent', HoverFill='=RGBA(255, 255, 255, 0.10)',
                                          PressedFill='=RGBA(255, 255, 255, 0.18)', BorderColor='=gPal.Transparent', HoverBorderColor='=gPal.AccentTexte',
                                          BorderThickness='=1', TabIndex='=0', FocusedBorderColor='=gPal.Focus', FocusedBorderThickness='=2',
                                          Tooltip='="Ouvrir la coupe de " & ThisItem.Site',
                                          AccessibleLabel='="Ouvrir la coupe de " & ThisItem.Site & If(ThisItem.Avec > 0, ", " & ThisItem.Avec & " BU avec flux sur " & ThisItem.N, ", non déployé")',
                                          OnSelect='=Set(gEnvSite, ThisItem.Site); Set(gEnvFiltre, "tout"); Navigate(Scr_EnvCoupe, ScreenTransition.None)')}],
                horiz=True, ShowScrollbar='=false', AccessibleLabel='="Sites du pôle " & ThisItem.Pole'),
    ]
    leg = (f'"<rect x=\'0.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Selection & "\' stroke=\'" & {HX}AccentTexte & "\'/>" & '
           f'"<text x=\'24\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>déployé (barre : BU avec un flux)</text>" & '
           f'"<rect x=\'230.5\' y=\'4.5\' width=\'17\' height=\'11\' fill=\'" & {HX}Ligne & "\' stroke=\'" & {HX}TraitFort & "\' stroke-dasharray=\'3 2\'/>" & '
           f'"<text x=\'254\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>non déployé</text>" & '
           f'"<text x=\'350\' y=\'14\' font-size=\'11\' fill=\'" & {HX}Encre2 & "\'>nombre = BU du site ; aucun pourcentage de groupe</text>"')
    return [
        {f'{P}_rectDep': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vis)},
        {f'{P}_lblDep': txt('="Déploiement par pôle et par site"', x + 16, y + 12, 400, 22, 11, '=gPal.Encre', '=FontWeight.Semibold',
                            Role='=TextRole.Heading2', **vis)},
        {f'{P}_lblCoupe': txt('="Ouvrir la coupe de " & First(SortByColumns(colEnvSites, "Avec", SortOrder.Descending, "N", SortOrder.Descending)).Site', x + w - 236, y + 10, 220, 26, 10,
                              '=gPal.AccentTexte', Underline='=true', Align='=Align.Right', Visible=f'={PRET} && gEnv.SitesDep > 0')},
        {f'{P}_btnCoupe': bouton(x + w - 240, y + 10, 228, 26, '=Set(gEnvSite, First(SortByColumns(colEnvSites, "Avec", SortOrder.Descending, "N", SortOrder.Descending)).Site); Set(gEnvFiltre, "tout"); '
                                 'Navigate(Scr_EnvCoupe, ScreenTransition.None)', '="Ouvrir la coupe du site le plus renseigné, vue environnement"',
                                 Visible=f'={PRET} && gEnv.SitesDep > 0')},
        B23.gal(f'{P}_galPoles', '=colEnvPoles', x + 16, y + 42, 620, 236, 47, tpl, ShowScrollbar='=false', AccessibleLabel='="Déploiement par pôle"', **vis),
        {f'{P}_imgLegende': img(svg(620, 20, leg), x + 16, y + h - 30, 620, 20, AccessibleLabel='="Légende : déployé, barre des BU avec un flux ; hachuré, non déployé"', **vis)},
    ]


def surveiller():
    x, y, w, h = 736, 268, 614, 400
    vis = dict(Visible=f'={PRET}')
    # (clé, icône, couleur de l'icône, puce : texte, style, ligne, détail)
    L = [('B2', 'b2', f'{HX}Chaud', 'gEnv.NbBuB2 & " BU"', 'b2', '"avec un flux de classe B2"',
          'If(gEnv.TypesNC > 0, gEnv.TypesNC & If(gEnv.TypesNC > 1, " types utilisés sans classe", " type utilisé sans classe") & " : compte peut-être incomplet · ", "") & '
          'If(IsBlank(gEnv.BuB2), "aucune", gEnv.BuB2) & " · classe B2 : AGW 30/06/1994, art. 1, 6°"'),
         ('Circ', 'circuit', f'{HX}Chaud', pl('gEnv.AffB2Autre', 'affectation'), 'verif', 'If(gEnv.AffB2Autre > 1, "B2 rattachées", "B2 rattachée") & " à un circuit d\'un autre type"',
          '"À vérifier dans Melina, puis sur place si réel · un contrôle ne vaut que pour son type"'),
         ('Pts', 'point', f'{HX}Encre2', pl('gEnv.PtsMixtes', 'point'), 'info', 'If(gEnv.PtsMixtes > 1, "reçoivent", "reçoit") & " du B2 et d\'autres flux"',
          '"Information · contenants séparés à vérifier sur place"'),
         ('Qual', 'qualite', f'{HX}Chaud', 'gEnv.AffAutreType & " sur " & gEnv.NbAff', 'verif', '"affectations sur un circuit d\'un autre type"',
          '"Qualité des données · type du circuit lu dans Melina-Routing"'),
         ('NC', 'balance', f'{HX}Encre2', '"non calculable"', 'gris', '"couverture attendue, poids, coûts, permis"',
          '"Pas de type de BU ni de données d\'enlèvement"')]
    ch = [{f'{P}_rectSurv': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vis)},
          {f'{P}_lblSurv': txt('="À surveiller"', x + 16, y + 12, 400, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', **vis)}]
    for i, (k, nom, coul, puce, st, ligne, det) in enumerate(L):
        yy = y + 46 + i * 66
        sty = {'b2': dict(Fill='=gPal.Chaud', Color='=gPal.SurAccent', BorderThickness='=0', FontWeight='=FontWeight.Semibold'),
               'verif': dict(Fill='=gPal.Transparent', Color='=gPal.Encre', BorderColor='=gPal.Chaud', BorderThickness='=1'),
               'info': dict(Fill='=gPal.Transparent', Color='=gPal.Encre', BorderColor='=gPal.TraitFort', BorderThickness='=1'),
               'gris': dict(Fill='=gPal.Transparent', Color='=gPal.Encre2', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                            BorderStyle='=BorderStyle.Dashed')}[st]
        ch += [{f'{P}_rectS{k}': rect(x + 16, yy - 6, w - 32, 1, '=gPal.Trait', **vis)},
               {f'{P}_imgS{k}': img(ico(nom, coul), x + 16, yy + 2, 22, 22, **vis)},
               {f'{P}_lblS{k}P': txt(f'={puce}', x + 50, yy + 3, 118, 20, 9, Align='=Align.Center', Wrap='=false', PaddingRight='=0', **sty, **vis)},
               ({f'{P}_lblS{k}L': txt(f'={ligne}', x + 178, yy + 2, w - 194, 22, 10, '=gPal.Encre', Wrap='=false', **vis)} if k == 'NC' else
                {f'{P}_lblS{k}L': lbl(f'={ligne} & "  ›"', x + 178, yy + 2, w - 194, 22, 10, '=gPal.AccentTexte', Wrap='=false', Underline='=true',
                                     HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0', **vis)}),
               {f'{P}_lblS{k}D': txt(f'={det}', x + 50, yy + 26, w - 66, 20, 9, '=gPal.Encre2', Wrap='=false', **vis)}]
        # lignes cliquables : chacune ouvre l'écran qui en donne le détail
        aller = {'B2': ('=Set(gEnvSite, First(Filter(colEnvFlux, Classe = "B2")).Site); Set(gEnvFiltre, "b2"); Navigate(Scr_EnvCoupe, ScreenTransition.None)',
                        '="BU avec un flux B2 : ouvrir la coupe filtrée sur le B2"'),
                 'Circ': ('=Set(gEnvCirc, First(Filter(colEnvFlux, Classe = "B2" && Autre)).CircId); Set(gEnvCircFiltre, "ecart"); '
                          'Navigate(Scr_EnvCircuits, ScreenTransition.None)',
                          '="Affectations B2 sur un circuit d\'un autre type : ouvrir le circuit logistique"'),
                 'Pts': ('=Set(gEnvPtFiltre, "mixte"); Set(gEnvPoint, Blank()); Navigate(Scr_EnvPoints, ScreenTransition.None)',
                         '="Points de dépôt recevant du B2 et d\'autres flux : ouvrir les points de dépôt"'),
                 'Qual': ('=Set(gEnvQual, Blank()); Set(gEnvQualCalc, true); Navigate(Scr_EnvQualite, ScreenTransition.None)',
                          '="Qualité des données : détail des écarts relevés dans Melina"')}
        if k in aller:   # la ligne elle-même est le lien (pas de contrôle en plus : limite « trop de contrôles »)
            ch[-2][f'{P}_lblS{k}L']['Properties'].update(OnSelect=aller[k][0], AccessibleLabel=aller[k][1])
    return ch


def circuits():
    x, y, w, h = 72, 594, 652, 86
    vis = dict(Visible=f'={PRET}')
    return [
        {f'{P}_rectCirc': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', **vis)},
        {f'{P}_lblCirc': txt('="Circuits"', x + 16, y + 8, 200, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', **vis)},
        {f'{P}_imgCirc': img(ico('circuit'), x + 16, y + 34, 20, 20, **vis)},
        {f'{P}_lblCircM': lbl('=If(gEnv.NbCirc = 0, "Aucun circuit actif", gEnv.NbCirc & If(gEnv.NbCirc > 1, " circuits actifs · premier : ", " circuit actif · ") & '
                              'gEnv.CircCode & ", révision " & gEnv.CircRev & " · " & Lower(gEnv.CircStatut))',
                              x + 44, y + 32, 380, 24, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false', Underline='=true', TabIndex='=0',
                              HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', AccessibleLabel='="Ouvrir l\'écran des circuits logistiques"',
                              OnSelect='=Set(gEnvCirc, First(Filter(colEnvRout, Actif)).ID); Set(gEnvCircFiltre, Blank()); '
                                       'Navigate(Scr_EnvCircuits, ScreenTransition.None)', **vis)},
        {f'{P}_lblCircC': txt('=If(IsBlank(gEnv.CircCtrlLe), "contrôle non renseigné", '
                              '"contrôle « " & Lower(gEnv.CircCtrlEtat) & " » le " & Text(gEnv.CircCtrlLe, "dd/mm/yyyy"))',
                              x + 432, y + 34, 204, 20, 9, '=gPal.Encre', Align='=Align.Center', Wrap='=false', BorderColor='=gPal.TraitFort',
                              BorderThickness='=1', Visible=f'={PRET} && gEnv.NbCirc > 0')},
        {f'{P}_lblCircD': txt('="type " & gEnv.CircType & " · valide depuis le " & Text(gEnv.CircDebut, "dd/mm/yyyy") & '
                              '" · départ " & gEnv.CircDepart & " · enlèvement " & gEnv.CircEnl & '
                              '" · " & gEnv.Etapes & If(gEnv.Etapes > 1, " étapes", " étape")', x + 44, y + 58, w - 60, 20, 9, '=gPal.Encre2', Wrap='=false',
                              Visible=f'={PRET} && gEnv.NbCirc > 0')},
    ]


def pied():
    return [{f'{P}_lblPied': txt('="Sources : Melina-Flow, Melina-Type, Melina-Routing, Melina-Propositions, Helora - Business Units. '
                                 'MIHA n\'écrit rien dans Melina. Aucun nom de personne n\'est affiché. Classe réglementaire lue dans Melina-Type ; '
                                 'B2 : AGW du 30/06/1994, art. 1, 6°. Un type sans classe est affiché « n.c. » (non classé). Une BU = un étage ; une affectation = une ligne de '
                                 'Melina-Flow (BU, type de déchet, point de dépôt, circuit)."', 72, 690, 1278, 36, 9, '=gPal.Encre2',
                                 VerticalAlign='=VerticalAlign.Top', Visible=f'={PRET}')}]


def etats():
    """Lecture en cours / erreur : un message à la place du contenu, et Réessayer."""
    return [
        {f'{P}_lblEtat': txt('=If(gEnvEtat = "erreur", gEnvErreur, "Lecture des listes Melina…")', 72, 160, 900, 60, 11, '=gPal.Encre',
                             Visible=f'=!({PRET})', Live='=Live.Polite')},
        {f'{P}_lblReessayer': txt('="Réessayer"', 72, 226, 140, 36, 11, '=gPal.AccentTexte', Underline='=true', Visible='=gEnvEtat = "erreur"')},
        {f'{P}_btnReessayer': bouton(72, 226, 140, 36, f'=Set(gCharge, "Lecture des listes Melina…"); {LIRE}; Set(gCharge, "")', '="Réessayer la lecture"',
                                     Visible='=gEnvEtat = "erreur"')},
    ]


# ====================================================================== lot 1 navigation (tests du 12/12/2026, S01 et S02)
# En métier Environnement : un site ouvre la coupe environnement, un étage ou un local ouvre l'étage environnement.
# L'étage environnement attend l'ID de sa BU (gEnvSel) ; venant des Locaux ou de la recherche, on ne connaît que son code :
# gEnvBuVoulu (SITE/BLOC/ETAGE) et gEnvLocVouluCode (code HEL-ISE du local) sont résolus par l'étage après la lecture des listes.
# Navigate vers l'écran affiché ne relance pas son OnVisible (relecture du lot 1, n° 1) : sur l'écran même, on rejoue sa préparation
# (ici = formule de préparation de l'écran courant, comme Select(<p>_btnVoir) dans les Locaux).
def vers_coupe(site, ici=None):
    return f'Set(gEnvSite, {site}); Set(gEnvFiltre, "tout"); ' + (ici or 'Navigate(Scr_EnvCoupe, ScreenTransition.None)')


def vers_etage(bu, loc='""', ici=None):
    return f'Set(gEnvBuVoulu, {bu}); Set(gEnvLocVouluCode, {loc}); ' + (ici or 'Navigate(Scr_EnvEtage, ScreenTransition.None)')


ALLER_FIN = ('If(IsBlank(c.Bloc) || gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None), IsBlank(c.Local), '
             'Navigate(Scr_Etage, ScreenTransition.None), Navigate(Scr_Local, ScreenTransition.None))')
ETG = 'c.Site & "/" & c.Bloc & "/" & c.Etage'


def aller_env(ch, p, coupe=None, etage=None):
    """En-tête d'un écran Env : la recherche reste dans l'Environnement (S02, décision H.6). Deux contrôles changent :
    {p}_txtAller (code tapé) et {p}_btnRes (résultat de l'index : service ou nom de local)."""
    n = 0
    for nom, c in B23.T20._tous(ch):
        pr = c['Properties']
        if nom == f'{p}_txtAller':
            v = pr['OnChange']
            assert v.count(ALLER_FIN) == 1, nom
            pr['OnChange'] = v.replace(ALLER_FIN, aller_neuf(coupe, etage))
            n += 1
        elif nom == f'{p}_btnRes':
            v = pr['OnSelect']
            assert v.startswith('=With({r: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site') and 'Navigate(Scr_Etage' in v, nom
            pr['OnSelect'] = '=' + res_neuf(p, v[1:], coupe, etage)
            n += 1
    assert n == 2, (p, n)
    return ch


def aller_neuf(coupe=None, etage=None):
    return ('If(gNav.Metier = "environnement" && IsBlank(c.Bloc), ' + vers_coupe('c.Site', coupe) + ', '
            'gNav.Metier = "environnement", ' + vers_etage(ETG, f'If(IsBlank(c.Local), "", {ETG} & "/" & c.Local)', etage) + ', ' + ALLER_FIN[3:])


def res_neuf(p, ancien, coupe=None, etage=None):
    """Résultat de l'index : r pris AVANT Clear(colRech) (relecture n° 2)."""
    # rr : LIRE, rejouée sur l'étage, emploie déjà le nom r (relecture bis, B6) ; voile pendant la reprise sur place (B5)
    voile = ('Set(gCharge, "Lecture de l\'étage…"); ', '; Set(gCharge, "")') if (coupe or etage) else ('', '')
    env = ('With({rr: ThisItem}, Set(gMsg, ""); Clear(colRech); Reset(' + p + '_txtAller); ' + voile[0] + 'If(IsBlank(rr.Bloc), ' + vers_coupe('rr.Site', coupe) + ', '
           + vers_etage('rr.Site & "/" & rr.Bloc & "/" & rr.Etage', '""', etage) + ')' + voile[1] + ')')
    return 'If(gNav.Metier = "environnement", ' + env + ', ' + ancien + ')'


def aller_texte(y, p):
    """Scr_Pole et Scr_Site, premiers écrans du chemin Environnement (H.2) : même recherche, sur le YAML (relecture n° 9)."""
    assert y.count(ALLER_FIN) == 1, (p, y.count(ALLER_FIN))
    y = y.replace(ALLER_FIN, aller_neuf())
    deb = '=With({r: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site && Statut.Value = "Actif")}, Set(gNav, Patch(gNav, {Metier: "locaux"'
    lignes = y.split('\n')
    k = [i for i, l in enumerate(lignes) if l.strip().startswith(deb)]
    assert len(k) == 1, (p, len(k))
    l = lignes[k[0]]
    ind = l[:len(l) - len(l.lstrip())]
    lignes[k[0]] = ind + '=' + res_neuf(p, l.strip()[1:])
    return '\n'.join(lignes)


SITE_AV = 'Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None)'
SITE_CLE = '{Site: ThisItem.Nom, SiteId: ThisItem.ID, Bloc: "", Etage: "", Local: ""})); '


def site(y):
    """Scr_Site (choix du site) : en métier Environnement, la carte d'un site ouvre la coupe environnement (S01, décision H.2)."""
    a = SITE_CLE + SITE_AV
    assert y.count(a) == 2, y.count(a)
    i = y.index(a)
    assert y.rfind('- sit_btnTuile:', 0, i) > y.rfind('- sit_btnSans:', 0, i), 'la 1re occurrence doit être sit_btnTuile'
    y = y[:i] + SITE_CLE + 'Set(gMsg, ""); If(gNav.Metier = "environnement", ' + vers_coupe('ThisItem.Nom') + ', Navigate(Scr_Coupe, ScreenTransition.None))' + y[i + len(a):]
    return aller_texte(y, 'sit')


def coupe_locaux(y):
    """Scr_Coupe (coupe des Locaux) : la carte « Environnement » du panneau d'étage n'est plus « en préparation » ; elle ouvre
    l'étage environnement de la BU (S01, S03 ; avant : texte en dur)."""
    rep = [('sub: "en préparation", pret: false}',
            'sub: If(gNav.Metier = "environnement", "points de dépôt", "en préparation"), pret: gNav.Metier = "environnement"}'),
           ('=If(ThisItem.pret, Set(gEtageMode, ThisItem.k); Navigate(Scr_Etage, ScreenTransition.None), ',
            '=If(ThisItem.k = "metier" && gNav.Metier = "environnement", Set(gMsg, ""); '
            + vers_etage('gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage')
            + ', ThisItem.pret, Set(gEtageMode, ThisItem.k); Navigate(Scr_Etage, ScreenTransition.None), ')]
    for a, b in rep:
        assert y.count(a) == 1, (a, y.count(a))
        y = y.replace(a, b)
    return y


def entete():
    fil = [('"Environnement"', '=Set(gNav, Patch(gNav, {Metier: "environnement"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           ('"Tableau de bord"', None)]
    ch = T.entete(P, fil)
    for nom, c in B23.T20._tous(ch):
        if nom == f'{P}_imgMetier':
            c['Properties']['Image'] = '=IcoMetier("environnement", "environnement", "#FFFFFF", gPal.HxChaudSurMarque)'
    return aller_env(ch, P)


def rail():
    """Rail commun ; choisir un autre métier ouvre le choix du pôle (on quitte le tableau de bord environnement)."""
    ch = T.rail(P, 'true', False)
    ancien = T.choix_metier(False)
    fin = 'IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})))'
    assert ancien.endswith(fin), ancien[-160:]
    neuf = ancien[:-len(fin)] + 'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None))'
    n = 0
    for nom, c in B23.T20._tous(ch):
        if c['Properties'].get('OnSelect') == ancien:
            c['Properties']['OnSelect'] = neuf
            n += 1
    assert n == 2, n
    return ch


def scr():
    ch = bandeau() + tete() + tuiles() + deploiement() + surveiller() + circuits() + pied() + etats()
    ch = B23.T20.insecables(ch)
    ch += statut(P, 32, 92) + entete() + rail()
    vis = T.ecran_vis('Set(gRail, false)', 'Set(gNav, Patch(gNav, {Metier: "environnement"}))',
                      f'Set(gCharge, "Lecture des listes Melina…"); {NOMS}; If(gEnvEtat <> "pret" || DateDiff(gEnv.Le, Now(), TimeUnit.Minutes) >= 15, {LIRE}); Set(gCharge, "")')
    e = B23.T20._voile(ECRAN, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return miha.emit_screen(ECRAN, e)


# ====================================================================== tuile de Scr_Pole
LOC = 'gNav.Metier = "locaux"'
ACT = f'({LOC} || {ENV})'


def pole(y):
    """La tuile « Tableau de bord » de Scr_Pole s'active aussi pour Environnement (rien d'autre ne change)."""
    E = B23
    rep = [
        ('pol_rectTdb', 'BorderColor', f'=If({ACT}, gPal.AccentTexte, gPal.TraitFort)'),
        ('pol_rectTdb', 'BorderStyle', f'=If({ACT}, BorderStyle.Solid, BorderStyle.Dashed)'),
        ('pol_rectTdb', 'AccessibleLabel', f'=If({ACT}, "", "Tableau de bord, en préparation")'),
        ('pol_rectTdb', 'Height', f'=If({ACT}, 76, 64)'),
        ('pol_imgTdb', 'Y', f'=If({ACT}, 707, 701)'),
        ('pol_lblMetierDesc', 'Text', '=LookUp(MenuMetiers, Cle = gNav.Metier).Desc'),   # texte de l'Environnement dans MenuMetiers (tests du 12/12, R84)
        ('pol_imgTdb', 'Image', f'=IcoSvg("pilotage", If({ACT}, gPal.HxAccentTexte, gPal.HxEncre2), false)'),
        ('pol_lblTdb', 'Text', f'=If({LOC}, "Tableau de bord des locaux", {ENV}, "Tableau de bord environnement", "Tableau de bord")'),
        ('pol_lblTdb', 'FontWeight', f'=If({ACT}, FontWeight.Semibold, FontWeight.Normal)'),
        ('pol_rectTdbPrep', 'Visible', f'=!({ACT})'),
        ('pol_lblTdbPrep', 'Text', f'=If({LOC}, {E.TUILE_SOUS}, {ENV}, "Circuits de déchets de Melina · lecture seule", "En préparation")'),
        ('pol_lblTdbPrep', 'X', f'=If({ACT}, 1110, 1124)'),
        ('pol_lblTdbPrep', 'Y', f'=If({ACT}, 709, 714)'),
        ('pol_lblTdbPrep', 'Height', f'=If({ACT}, 46, 20)'),
        ('pol_lblTdbPrep', 'Size', f'=If({ACT}, 9, 10)'),
        ('pol_lblTdbPrep', 'VerticalAlign', f'=If({ACT}, VerticalAlign.Top, VerticalAlign.Middle)'),
        ('pol_lblTdbPrep', 'PaddingTop', f'=If({ACT}, 0, 5)'),
        ('pol_lblTdbPrep', 'PaddingBottom', f'=If({ACT}, 0, 5)'),
        ('pol_imgTdbSuite', 'Visible', f'={ACT}'),
        ('pol_btnTdb', 'Visible', f'={ACT}'),
        ('pol_btnTdb', 'OnSelect', f'=Set(gMsg, ""); If({ENV}, Navigate(Scr_EnvTdb, ScreenTransition.None), Navigate(Scr_LocauxTB, ScreenTransition.None))'),
    ]
    for c, k, v in rep:
        y = E._prop(y, c, k, v)
    # sites « avec blocs encodés » : noms distincts (le code CHA figure deux fois dans la Liste des sites ; tests du 12/12, R14)
    for a, b in (('CountRows(Filter(colSites, Pôle.Value = c && Statut.Value = "Actif" && Nom in s))',
                  'CountRows(Distinct(Filter(colSites, Pôle.Value = c && Statut.Value = "Actif" && Nom in s), Nom))'),
                 ('CountIf(colSites, Pôle.Value = c && Statut.Value = "Actif")',
                  'CountRows(Distinct(Filter(colSites, Pôle.Value = c && Statut.Value = "Actif"), Nom))')):
        assert y.count(a) == 1, a
        y = y.replace(a, b, 1)
    ancien = '="Tableau de bord des locaux, " & '
    assert y.count(ancien) == 1
    y = y.replace(ancien, f'=If({ENV}, "Tableau de bord environnement, circuits de déchets de Melina, lecture seule", "Tableau de bord des locaux, " & ', 1)
    y = y.replace('LocTuile())\n            TabIndex: =0\n            Visible:', 'LocTuile()))\n            TabIndex: =0\n            Visible:', 1)
    return y, [c for c, _, _ in rep]


def bloc(t):
    """Formules contenant « : » ou « # » en bloc |- (copie de tools/miha_t15.bloc)."""
    out = []
    for ligne in t.split('\n'):
        m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', ligne)
        if m and (': ' in m.group(3) or ' #' in m.group(3)):
            out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
        else:
            out.append(ligne)
    return '\n'.join(out)


if __name__ == '__main__':
    import yaml
    ICI = os.path.dirname(os.path.abspath(__file__))
    OUT = os.path.join(ICI, 'sortie')
    os.makedirs(OUT, exist_ok=True)
    y = bloc(scr())
    yaml.safe_load(y)
    open(os.path.join(OUT, f'{ECRAN}.yaml'), 'w').write(y)
    src = open('/home/claude/miha/rounds/T23/F1/screens/Scr_Pole.yaml').read()
    py, chg = pole(src)
    yaml.safe_load(py)
    open(os.path.join(OUT, 'Scr_Pole.yaml'), 'w').write(py)
    print(ECRAN, y.count('Control:'), 'contrôles', len(y), 'caractères ; Scr_Pole : propriétés changées', len(chg))
