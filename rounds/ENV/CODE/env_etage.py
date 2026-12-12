"""MIHA, module Environnement, page 6 : étage, vue environnement (Scr_EnvEtage, préfixe eve_).
Une BU = un étage (Helora - Business Units). L'écran lit les locaux de l'étage dans HEL-ISE (lecture seule, Title commence par
SITE/BLOC/ETAGE/, délégable) et les croise avec les points de dépôt de Melina-Flow (Point de dépôt = local HEL-ISE, par ID).
Rien n'est écrit, ni dans HEL-ISE ni dans Melina. Aucun nom de personne n'est affiché.
Entrées : gEnvSel (ID de la BU) ; gEnvLocFiltre (points, tous) ; gEnvLoc (ID HEL-ISE du local choisi) ;
gEnvLocVoulu (ID HEL-ISE du local à présélectionner à l'arrivée, vidé ensuite : trajet d'un circuit, points, qualité).
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE  # noqa: E402

P = 'eve'
BU = F.BU
FXB = F.FXB
CLE = f'{BU}.Title & "/"'
# locaux de l'étage (sans les fiches « Existe = Non »), croisés avec les affectations actives de Melina-Flow
LIRE_LOC = (f'Set(gEnvLocErr, ""); Set(gEnvLocCle, {CLE}); Set(gEnvLocFiltre, Blank()); Set(gEnvLoc, Blank()); '
            f'IfError(ClearCollect(colEnvLocSrc, Filter(\'HEL-ISE\', StartsWith(Title, gEnvLocCle))), Clear(colEnvLocSrc); '
            'Set(gEnvLocErr, "HEL-ISE n\'a pas pu être lu : " & FirstError.Message)); '
            'ClearCollect(colEnvLoc, ForAll(Filter(colEnvLocSrc, Coalesce(\'Existe?\', "") <> "Non" || ID in colEnvFlux.PointId) As l, With({f: Filter(colEnvFlux, PointId = l.ID)}, '
            '{Id: l.ID, Code: l.Title, Non: Coalesce(l.\'Existe?\', "") = "Non", Nom: Coalesce(l.\'Nom local\', ""), Service: Coalesce(l.Service, ""), Surface: l.Surface, '
            'NbF: CountRows(f), NbT: CountRows(Distinct(f, TypeId)), NbB2: CountRows(Filter(f, Classe = "B2")), NbBu: CountRows(Distinct(f, BuId))}))); '
            'Set(gEnvLocNon, CountRows(colEnvLocSrc) - CountRows(colEnvLoc)); Clear(colEnvLocSrc)')
NONPT = 'Filter(colEnvLoc, Non && NbF > 0)'
FILTRE = 'If(gEnvLocFiltre = "tous", colEnvLoc, Filter(colEnvLoc, NbF > 0))'
LISTE = f'SortByColumns({FILTRE}, "Code")'
CHOIX = (f'If(gEnvLocCle <> {CLE} || IsEmpty(colEnvLoc), {LIRE_LOC}); '
         'If(gEnvEtat = "pret" && !IsBlank(gEnvLocVouluCode), With({l: LookUp(colEnvLoc, Upper(Code) = Upper(gEnvLocVouluCode))}, If(IsBlank(l.Id), '
         'If(IsBlank(gEnvLocErr), Set(gMsg, "Le local " & gEnvLocVouluCode & " n\'est pas dans la liste de cet étage : fiche « Existe = Non » ou absente de HEL-ISE. '
         '« Ouvrir l\'étage dans Locaux » montre toutes les fiches.")), Set(gEnvLocVoulu, l.Id))); Set(gEnvLocVouluCode, "")); '
         'If(!IsBlank(gEnvLocVoulu) && gEnvLocVoulu in colEnvLoc.Id, Set(gEnvLocFiltre, If(LookUp(colEnvLoc, Id = gEnvLocVoulu).NbF > 0, "points", "tous")); '
         'Set(gEnvLoc, gEnvLocVoulu)); Set(gEnvLocVoulu, Blank()); '
         'If(IsBlank(gEnvLocFiltre) || (gEnvLocFiltre = "points" && IsEmpty(Filter(colEnvLoc, NbF > 0))), '
         'Set(gEnvLocFiltre, If(IsEmpty(Filter(colEnvLoc, NbF > 0)), "tous", "points"))); '
         f'If(IsBlank(gEnvLoc) || !(gEnvLoc in {FILTRE}.Id), Set(gEnvLoc, First({LISTE}).Id))')
# BU demandée par son code (Scr_Coupe des Locaux, recherche ; lot 1 du 12/12) : résolue après la lecture des listes
# (relecture du lot 1 : n° 4, demande gardée tant que la lecture n'a pas réussi ; n° 5, BU absente : coupe du site et message ;
#  n° 11, gEnvSel = 0 comme dans la coupe ; n° 3, l'étage affiché devient le lieu choisi, gNav, pour la recherche et les Locaux)
BUVOULU = ('If(gEnvEtat = "pret" && !IsBlank(gEnvBuVoulu), With({b: LookUp(colEnvBU, Upper(Title) = Upper(gEnvBuVoulu))}, If(IsBlank(b.Id), '
           'Set(gMsg, "L\'étage " & gEnvBuVoulu & " n\'est pas dans Helora - Business Units : pas de vue environnement pour cet étage. '
           'La coupe du site reste accessible par le fil d\'Ariane."); '
           'Set(gEnvSite, First(Split(gEnvBuVoulu, "/")).Value); Set(gEnvFiltre, "tout"); Set(gEnvSel, 0); '
           'Clear(colEnvLoc); Set(gEnvLocCle, ""); Set(gEnvLocNon, 0); Set(gEnvLoc, Blank()); Set(gEnvLocErr, ""); '
           'Set(gEnvBuVoulu, ""); Set(gEnvLocVouluCode, ""), Set(gEnvSel, b.Id); Set(gEnvBuVoulu, ""))))')
# Studio refuse Navigate dans OnVisible (« conduit systématiquement à quitter cet écran ») : la BU absente reste sur cet écran,
# vidé, avec le message ; la coupe du site s'ouvre par le fil d'Ariane (collage du 12/12).
GNAV = (f'With({{b: {BU}}}, With({{sx: LookUp(colSites, Nom = b.Site && Statut.Value = "Actif")}}, '
        'Set(gNav, Patch(gNav, {Pole: Coalesce(sx.Pôle.Value, b.Pole), Site: b.Site, SiteId: Coalesce(sx.ID, 0), Bloc: b.Bloc, Etage: b.Etage, Local: ""}))))')
PREP = f'If(gEnvEtat <> "pret", {LIRE}); {BUVOULU}; If(!IsBlank({BU}.Id), {CHOIX}; {GNAV})'
LOC = 'LookUp(colEnvLoc, Id = gEnvLoc)'
FXL = 'Filter(colEnvFlux, PointId = gEnvLoc)'
# points de dépôt des flux de la BU qui ne sont pas des locaux de l'étage
AILLEURS = f'Filter({FXB}, !IsBlank(PointId) && !(PointId in colEnvLoc.Id))'


def etage():
    V = f'={PRET}'
    vis_bu = f'={PRET} && !IsBlank({BU}.Id)'
    tete = [
        {f'{P}_lblTitre': lbl(f'=If(IsBlank({BU}.Id), "Étage · environnement", "Étage " & {BU}.Title & " · environnement")', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt(f'="Locaux de l\'étage lus dans HEL-ISE, points de dépôt lus dans Melina-Flow. Lecture seule · " & '
                             f'With({{n: CountRows(Filter(colEnvLoc, !Non))}}, n & If(n > 1, " locaux existants", " local existant")) & If(gEnvLocNon > 0, " (" & gEnvLocNon & " fiches « Existe = Non » écartées)", "") & ", " & '
                             f'With({{n: CountRows(Filter(colEnvLoc, NbF > 0)), k: CountRows({NONPT})}}, n & If(n > 1, " points de dépôt", " point de dépôt") & '
                             f'If(k > 0, ", dont " & k & " sur une fiche « Existe = Non »", "") & ".")',
                             72, 124, 1278, 20, 10, '=gPal.Encre2')},
    ]
    filt = []
    for i, (cle, titre) in enumerate([('points', '"Points de dépôt (" & CountRows(Filter(colEnvLoc, NbF > 0)) & ")"'),
                                      ('tous', '"Tous les locaux (" & CountRows(colEnvLoc) & ")"')]):
        on = f'gEnvLocFiltre = "{cle}"'
        filt.append({f'{P}_lblF{cle}': lbl(f'={titre}', 72 + i * 190, 148, 182, 26, 10, f'=If({on}, gPal.Encre, gPal.Encre2)',
                                           f'=If({on}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', PaddingRight='=0',
                                           Fill=f'=If({on}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({on}, gPal.AccentTexte, gPal.Trait)',
                                           BorderThickness='=1', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0',
                                           OnSelect=f'=Set(gEnvLocFiltre, "{cle}"); Set(gEnvLoc, First({LISTE}).Id)', Visible=V)})
    # liste des locaux
    x, y, w, h = 72, 184, 520, 494
    sel = 'ThisItem.Id = gEnvLoc'
    tpl = [
        {f'{P}_rectLocSel': rect(0, 0, 488, 50, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                                 BorderThickness=f'=If({sel}, 2, 0)')},
        {f'{P}_lblLocCode': lbl('=ThisItem.Code', 12, 4, 200, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblLocEtat': lbl('=If(ThisItem.NbF = 0, "", ThisItem.NbT & " flux" & If(ThisItem.NbB2 > 0, " · B2", ""))', 368, 6, 108, 20, 9,
                                '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0', Fill='=gPal.Transparent',
                                BorderColor='=If(ThisItem.NbB2 > 0, gPal.Chaud, gPal.AccentTexte)', BorderThickness='=If(ThisItem.NbF > 0, 1, 0)')},
        {f'{P}_lblLocNom': lbl('=Trim(ThisItem.Nom & If(IsBlank(ThisItem.Service), "", " · " & ThisItem.Service)) & If(ThisItem.Non, " · fiche « Existe = Non »", "")', 12, 25, 464, 20, 9,
                               '=If(ThisItem.Non, gPal.Chaud, gPal.Encre2)', Wrap='=false')},
        {f'{P}_btnLoc': bouton(0, 0, 488, 50, '=Set(gEnvLoc, ThisItem.Id)',
                               '="Local " & ThisItem.Code & If(ThisItem.NbF > 0, ", point de dépôt, " & ThisItem.NbT & " flux", "")',
                               BorderThickness='=0')},
    ]
    liste = F.section(P, 'Loc', x, y, w, h, f'="Locaux · " & CountRows({FILTRE}) & " sur " & CountRows(colEnvLoc)', V) + [
        B23.gal(f'{P}_galLoc', f'={LISTE}', x + 16, y + 42, w - 32, h - 54, 54, tpl, AccessibleLabel='="Locaux de l\'étage"', Visible=V),
        {f'{P}_lblLocVide': txt(f'=If(!IsBlank(gEnvLocErr), gEnvLocErr, IsBlank({BU}.Id), "Pas de vue environnement : cet étage n\'est pas dans Helora - Business Units.", "Aucun local encodé à cet étage dans HEL-ISE.")', x + 16, y + 46, w - 32, 40, 10,
                                '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'={PRET} && IsEmpty({FILTRE})')},
    ]
    # détail du local choisi
    x, y, w, h = 604, 184, 746, 494
    vis = f'={PRET} && !IsBlank({LOC}.Id)'
    pt = f'{LOC}.NbF > 0'
    cols = [('Type de déchet (fiche du flux)', 0, 270), ('Classe', 278, 54), ('BU (fiche)', 340, 130), ('Circuit', 478, 236)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + 16 + xx, y + 100, ww, 18, 9, '=gPal.Encre2', Visible=f'{vis} && {pt}')} for i, (t, xx, ww) in enumerate(cols)]
    tpl = [
        {f'{P}_lblFType': lbl('=ThisItem.TypeNom', 0, 0, 270, 30, 9, '=gPal.Encre', Wrap='=false')},
        F.puce_classe(f'{P}_lblFClasse', 278, 6),
        {f'{P}_lblFBu': lbl('=ThisItem.BU', 340, 0, 130, 30, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false', Underline='=true',
                            OnSelect='=Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvFicheBU, ScreenTransition.None)', TabIndex='=0',
                            HoverFill='=gPal.Survol', PressedFill='=gPal.Actif')},
        {f'{P}_lblFCirc': lbl(f'=Coalesce(ThisItem.CircuitCode, "aucun circuit") & If({F.AUTRE}, " · à vérifier : circuit " & ThisItem.CircuitType, "")',
                              478, 0, 236, 30, 9, f'=If({F.AUTRE}, gPal.Chaud, IsBlank(ThisItem.CircuitCode), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                              Underline='=!IsBlank(ThisItem.CircuitCode)', TabIndex='=If(IsBlank(ThisItem.CircuitCode), -1, 0)', OnSelect=f'={F.ALLER}',
                              HoverFill='=If(IsBlank(ThisItem.CircuitCode), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                              Tooltip='=If(IsBlank(ThisItem.CircuitCode), "Aucun circuit", "Circuit " & ThisItem.CircuitCode)')},
        {f'{P}_btnF': bouton(0, 0, 270, 30, '=Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)',
                             '="Fiche du flux " & ThisItem.TypeNom')},
    ]
    mix = f'({LOC}.NbB2 > 0 && {LOC}.NbF > {LOC}.NbB2)'
    detail = F.section(P, 'Det', x, y, w, h, f'="Local " & {LOC}.Code', vis) + [
        {f'{P}_lblDetNom': txt(f'=Coalesce({LOC}.Nom, "Nom non renseigné") & If(IsBlank({LOC}.Service), "", " · service " & {LOC}.Service) & '
                               f'If(IsBlank({LOC}.Surface), "", " · " & Text({LOC}.Surface, "# ##0") & " m²")', x + 16, y + 36, w - 32, 22, 10,
                               '=gPal.Encre', Visible=vis)},
        {f'{P}_lblDetPt': txt(f'=If({pt}, "Point de dépôt dans Melina · " & {LOC}.NbF & If({LOC}.NbF > 1, " affectations", " affectation") & '
                              f'" · " & {LOC}.NbBu & " BU · " & If({LOC}.NbB2 = 0, "aucune affectation B2 dans Melina", {LOC}.NbB2 & If({LOC}.NbB2 > 1, " affectations B2", " affectation B2")), '
                              f'"Ce local n\'est pas un point de dépôt dans Melina.") & If({LOC}.Non, " · HEL-ISE (liste des locaux) indique « Existe = Non » : si la pièce existe, '
                              f'sa fiche HEL-ISE est à corriger (contact non indiqué dans les listes).", "")', x + 16, y + 62, w - 32, 34, 9,
                              f'=If({LOC}.Non, gPal.Chaud, {pt}, gPal.AccentTexte, gPal.Encre2)', Visible=vis)},
    ] + hd + [
        B23.gal(f'{P}_galF', f'=SortByColumns({FXL}, "TypeNom")', x + 16, y + 120, w - 32, 202, 30, tpl,
                AccessibleLabel=f'="Flux déposés au local " & {LOC}.Code', Visible=f'{vis} && {pt}'),
        {f'{P}_lblMix': txt('="Information · ce point reçoit du B2 et d\'autres flux : contenants séparés à vérifier sur place (AGW art. 3 et 4)."',
                            x + 16, y + 330, w - 32, 22, 9, '=gPal.Encre', Visible=f'{vis} && {mix}')},
        {f'{P}_lblAilleurs': txt(f'=If(IsEmpty({AILLEURS}), "", "Flux de cette BU déposés hors de l\'étage : " & '
                                 f'Concat(Distinct({AILLEURS}, Point), Value, ", ") & ".")', x + 16, y + 358, w - 32, 40, 9, '=gPal.Encre2',
                                 VerticalAlign='=VerticalAlign.Top', Visible=vis_bu)},
        {f'{P}_lblDetVide': txt('="Choisissez un local dans la liste."', x + 16, y + 16, 500, 24, 10, '=gPal.Encre2', Visible=f'={PRET} && !IsBlank({BU}.Id) && IsBlank({LOC}.Id)')},
    ]
    detail += F.lien(P, 'Fiche', x + 10, y + h - 46, 220, '="Fiche de la BU"', '=Navigate(Scr_EnvFicheBU, ScreenTransition.None)',
                     f'="Fiche environnement de la BU " & {BU}.Title', vis_bu)
    detail += F.lien(P, 'Locaux', x + 240, y + h - 46, 250, '="Ouvrir l\'étage dans Locaux"',
                     f'=With({{b: {BU}}}, With({{sx: LookUp(colSites, Nom = b.Site && Statut.Value = "Actif")}}, Set(gNav, Patch(gNav, {{Metier: "locaux", '
                     'Pole: Coalesce(sx.Pôle.Value, b.Pole), Site: b.Site, SiteId: Coalesce(sx.ID, 0), Bloc: b.Bloc, Etage: b.Etage, Local: ""})))); '
                     'Navigate(Scr_Etage, ScreenTransition.None)', f'="Ouvrir l\'étage " & {BU}.Title & " dans le métier Locaux (plan, fiches)"', vis_bu)
    detail += F.lien(P, 'Retour', x + w - 250, y + h - 46, 240, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                     '="Retour à l\'écran d\'où l\'étage a été ouvert"', V)
    pied = [{f'{P}_lblPied': txt('="Sources : HEL-ISE (locaux de l\'étage, fiches « Existe = Non » écartées sauf points de dépôt), Melina-Flow (point de dépôt = local), '
                                 'Melina-Type (classe), Melina-Routing (circuit). MIHA n\'écrit rien. Aucun nom de personne n\'est affiché."',
                                 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [(f'"Coupe · " & Coalesce({BU}.Site, gEnvSite)', f'=Set(gEnvSite, Coalesce({BU}.Site, gEnvSite)); Set(gMsg, ""); Navigate(Scr_EnvCoupe, ScreenTransition.None)'),
                    (f'If(IsBlank({BU}.Id), "Étage", "Étage " & {BU}.Bloc & "/" & {BU}.Etage)', None)]
    return F.ecran('Scr_EnvEtage', P, tete + filt + liste + detail + pied, fil, PREP)


ECRANS = {'Scr_EnvEtage': etage}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
