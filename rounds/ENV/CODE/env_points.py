"""MIHA, module Environnement, page 5 : points de dépôt (Scr_EnvPoints, préfixe evp_).
Lecture seule sur Melina. Un point de dépôt = la valeur « Point de dépôt » des affectations actives de Melina-Flow, recherche sur un local
HEL-ISE (pas de liste des points dans Melina : ni capacité, ni fréquence d'enlèvement) ; le local s'ouvre dans l'étage (gEnvLocVoulu).
Repère : décision ENV n° 7 (rounds/ENV/TRAME_DECISION.md) — un point qui reçoit du B2 et d'autres flux est « à examiner », avec le rappel
AGW 30/06/1994 art. 3 et 4 marqué « interprétation, à valider ». MIHA ne juge pas le point conforme ou non conforme.
Entrées : gEnvPtFiltre (tout, b2, mixte) ; gEnvPoint (ID du point choisi), vide = premier point de la liste filtrée.
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE  # noqa: E402

P = 'evp'
PTS = ('ClearCollect(colEnvPts, ForAll(GroupBy(Filter(colEnvFlux, !IsBlank(PointId)), PointId, Point, L) As g, '
       '{Id: g.PointId, Point: g.Point, Site: First(g.L).Site, N: CountRows(g.L), NbB2: CountRows(Filter(g.L, Classe = "B2")), '
       'NbBu: CountRows(Distinct(g.L, BuId)), NbT: CountRows(Distinct(g.L, TypeId)), Bus: Concat(Distinct(g.L, BU), Value, ", ")}))')
FILTRE = 'Switch(gEnvPtFiltre, "b2", Filter(colEnvPts, NbB2 > 0), "mixte", Filter(colEnvPts, NbB2 > 0 && N > NbB2), colEnvPts)'
LISTE = f'SortByColumns({FILTRE}, "Point")'
CHOIX = f'If(IsBlank(gEnvPtFiltre), Set(gEnvPtFiltre, "tout")); If(IsBlank(gEnvPoint) || !(gEnvPoint in {FILTRE}.Id), Set(gEnvPoint, First({LISTE}).Id))'
PREP = f'If(gEnvEtat <> "pret", {LIRE}); {PTS}; {CHOIX}'
PT = 'LookUp(colEnvPts, Id = gEnvPoint)'
FX = 'Filter(colEnvFlux, PointId = gEnvPoint)'
MIX = f'({PT}.NbB2 > 0 && {PT}.N > {PT}.NbB2)'
# étage (BU) du point : les trois premiers segments du code du local
ETG = f'LookUp(colEnvBU, Title = Concat(FirstN(Split({PT}.Point, "/"), 3), Value, "/"))'


def points():
    V = f'={PRET}'
    tete = [
        {f'{P}_lblTitre': lbl('="Environnement · points de dépôt"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Points de dépôt cités par les affectations de Melina-Flow, en lecture seule. Un point = un local HEL-ISE ; '
                             'capacité et enlèvements ne sont pas dans les listes."', 72, 124, 1000, 20, 10, '=gPal.Encre2')},
    ]
    # filtres (même dessin que ceux de la coupe)
    filt = []
    for i, (cle, titre) in enumerate([('tout', '"Tous (" & CountRows(colEnvPts) & ")"'),
                                      ('b2', '"Avec B2 (" & CountRows(Filter(colEnvPts, NbB2 > 0)) & ")"'),
                                      ('mixte', '"B2 et autres flux (" & CountRows(Filter(colEnvPts, NbB2 > 0 && N > NbB2)) & ")"')]):
        on = f'gEnvPtFiltre = "{cle}"'
        filt.append({f'{P}_lblF{cle}': lbl(f'={titre}', 72 + i * 170, 148, 162, 26, 10, f'=If({on}, gPal.Encre, gPal.Encre2)',
                                           f'=If({on}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', PaddingRight='=0',
                                           Fill=f'=If({on}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({on}, gPal.AccentTexte, gPal.Trait)',
                                           BorderThickness='=1', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0',
                                           OnSelect=f'=Set(gEnvPtFiltre, "{cle}"); Set(gEnvPoint, First({LISTE}).Id)', Visible=V)})
    # liste des points
    x, y, w, h = 72, 184, 440, 494
    sel = 'ThisItem.Id = gEnvPoint'
    mixi = 'ThisItem.NbB2 > 0 && ThisItem.N > ThisItem.NbB2'
    tpl = [
        {f'{P}_rectPtSel': rect(0, 0, 408, 58, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                                BorderThickness=f'=If({sel}, 2, 0)')},
        {f'{P}_lblPtCode': lbl('=ThisItem.Point', 12, 6, 200, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblPtEtat': lbl(f'=If({mixi}, "B2 et autres", ThisItem.NbB2 > 0, "B2 seul", "sans B2")', 296, 8, 100, 20, 9,
                               f'=If(ThisItem.NbB2 > 0, gPal.Encre, gPal.Encre2)', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0',
                               Fill='=gPal.Transparent', BorderColor=f'=If(ThisItem.NbB2 > 0, gPal.Chaud, gPal.TraitFort)',
                               BorderThickness='=1')},
        {f'{P}_lblPtDet': lbl('=ThisItem.NbT & " flux · " & ThisItem.NbBu & " BU · " & ThisItem.Bus',
                              12, 30, 384, 22, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnPt': bouton(0, 0, 408, 58, '=Set(gEnvPoint, ThisItem.Id)',
                              f'="Point " & ThisItem.Point & ", " & ThisItem.NbT & " flux" & If({mixi}, ", reçoit du B2 et d\'autres flux", "")',
                              BorderThickness='=0')},
    ]
    liste = F.section(P, 'Pts', x, y, w, h, f'="Points · " & CountRows({FILTRE}) & " sur " & CountRows(colEnvPts)', V) + [
        B23.gal(f'{P}_galPts', f'={LISTE}', x + 16, y + 42, w - 32, h - 54, 62, tpl, AccessibleLabel='="Points de dépôt"', Visible=V),
        {f'{P}_lblPtsVide': txt('="Aucun point pour ce filtre."', x + 16, y + 46, 400, 24, 10, '=gPal.Encre2', Visible=f'={PRET} && IsEmpty({FILTRE})')},
    ]
    # détail du point choisi
    x, y, w, h = 524, 184, 826, 494
    vis = f'={PRET} && !IsBlank({PT}.Id)'
    cols = [('Type de déchet (un clic ouvre la fiche du flux)', 0, 300), ('Classe', 308, 54), ('BU (fiche)', 370, 150), ('Circuit', 528, 266)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + 16 + xx, y + 62, ww, 18, 9, '=gPal.Encre2', Visible=vis)} for i, (t, xx, ww) in enumerate(cols)]
    autre = 'ThisItem.Autre'
    tpl = [
        {f'{P}_lblFType': lbl('=ThisItem.TypeNom', 0, 0, 300, 30, 9, '=gPal.Encre', Wrap='=false')},
        F.puce_classe(f'{P}_lblFClasse', 308, 6),
        {f'{P}_lblFBu': lbl('=ThisItem.BU', 370, 0, 150, 30, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false', Underline='=true',
                            OnSelect='=Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvFicheBU, ScreenTransition.None)', TabIndex='=0',
                            HoverFill='=gPal.Survol', PressedFill='=gPal.Actif')},
        {f'{P}_lblFCirc': lbl(f'=Coalesce(ThisItem.CircuitCode, "aucun circuit") & If({autre}, " · à vérifier : circuit " & ThisItem.CircuitType, "")', 528, 0, 266, 30, 9,
                              f'=If({autre}, gPal.Chaud, IsBlank(ThisItem.CircuitCode), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                              Underline='=!IsBlank(ThisItem.CircuitCode)', TabIndex='=If(IsBlank(ThisItem.CircuitCode), -1, 0)', OnSelect=f'={F.ALLER}',
                              HoverFill='=If(IsBlank(ThisItem.CircuitCode), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                              Tooltip='=If(IsBlank(ThisItem.CircuitCode), "Aucun circuit", "Circuit " & ThisItem.CircuitCode)')},
        {f'{P}_btnF': bouton(0, 0, 300, 30, '=Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)',
                             '="Fiche du flux " & ThisItem.TypeNom')},
    ]
    detail = F.section(P, 'Det', x, y, w, h, f'="Point " & {PT}.Point', vis) + [
        {f'{P}_lblDetSous': txt(f'="Site " & {PT}.Site & " · " & {PT}.N & If({PT}.N > 1, " affectations · ", " affectation · ") & {PT}.NbBu & " BU" & '
                                f'" · " & If({PT}.NbB2 = 0, "aucune affectation B2 dans Melina", {PT}.NbB2 & If({PT}.NbB2 > 1, " affectations B2", " affectation B2"))', x + 16, y + 36, w - 32, 22, 10, '=gPal.Encre2', Visible=vis)},
    ] + hd + [
        B23.gal(f'{P}_galF', f'=SortByColumns({FX}, "TypeNom")', x + 16, y + 82, w - 32, 240, 30, tpl,
                AccessibleLabel=f'="Flux du point " & {PT}.Point', Visible=vis),
        {f'{P}_lblMix': txt('="Information · ce point reçoit du B2 et d\'autres flux : contenants séparés à vérifier sur place."', x + 16, y + 332, w - 32, 22, 10, '=gPal.Encre',
                            '=FontWeight.Semibold', Visible=f'{vis} && {MIX}')},
        {f'{P}_lblAgw': txt('="AGW 30/06/1994 (résumé, à relire) : classes séparées à la collecte et au transport (art. 4), sauf mélange traité selon la classe la plus contraignante, B2 s\'il y en a (art. 3). Application au local de dépôt : à valider ; contenants séparés à vérifier sur place. MIHA ne juge pas le point."',
                            x + 16, y + 356, w - 32, 40, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'{vis} && {MIX}')},
        {f'{P}_lblLocal': lbl(f'=With({{e: {ETG}}}, If(IsBlank(e.Id), "Local HEL-ISE " & {PT}.Point & " : étage absent de la liste des BU.", '
                              '"Local HEL-ISE : nom, service et « Existe ? » sur l\'étage " & e.Title & "  ›"))', x + 16, y + 404, w - 32, 22, 9,
                              f'=If(IsBlank({ETG}.Id), gPal.Encre2, gPal.AccentTexte)', Wrap='=false', Underline=f'=!IsBlank({ETG}.Id)',
                              TabIndex=f'=If(IsBlank({ETG}.Id), -1, 0)', HoverFill=f'=If(IsBlank({ETG}.Id), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                              OnSelect=f'=With({{e: {ETG}}}, If(!IsBlank(e.Id), Set(gEnvSel, e.Id); Set(gEnvLocVoulu, gEnvPoint); '
                                       'Navigate(Scr_EnvEtage, ScreenTransition.None)))', Visible=vis)},
        {f'{P}_lblDetVide': txt('="Choisissez un point dans la liste."', x + 16, y + 16, 500, 24, 10, '=gPal.Encre2', Visible=f'={PRET} && IsBlank({PT}.Id)')},
    ]
    detail += F.lien(P, 'Melina', x + 10, y + h - 46, 260, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                     '="Ouvrir l\'accueil de Melina dans un nouvel onglet"', V)
    detail += F.lien(P, 'Tdb', x + w - 270, y + h - 46, 260, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                     '="Retour à l\'écran d\'où cet écran a été ouvert"', V)
    pied = [{f'{P}_lblPied': txt('="Sources : Melina-Flow (point de dépôt, BU, type), Melina-Type (classe ; « n.c. » = non classé), Melina-Routing (type du circuit). '
                                 'MIHA n\'écrit rien dans Melina. Aucun nom de personne n\'est affiché."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [('"Points de dépôt"', None)]
    return F.ecran('Scr_EnvPoints', P, tete + filt + liste + detail + pied, fil, PREP)


ECRANS = {'Scr_EnvPoints': points}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
