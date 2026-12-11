"""MIHA, module Environnement, page 10 : historique des opérations Melina (Scr_EnvHisto, préfixe evh_).
Lecture seule de Melina-History : événements des circuits, des affectations et des références, regroupés par opération.
Colonnes lues (projection explicite, rien d'autre n'est gardé) : Title (libellé), Identifiant de l'opération, Date et heure de
l'événement, Date et heure d'effet, Code du circuit, Numéro de révision, Clé de l'affectation, Motif de modification, Type d'événement,
ID de l'élément source, ID. Jamais lues ni affichées : ActorIdentifier, ActorDisplayName, BeforeSnapshot, AfterSnapshot,
SourceListGuid. Aucun nom de personne n'est affiché. Rien n'est écrit.
Entrées : gEnvHistCat (tous, circuits, affectations, references, operations) ; gEnvHistCode (code de circuit, vide = tous) ;
gEnvHist (ID de l'événement choisi).
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE  # noqa: E402

P = 'evh'
DH = '"dd/mm/yyyy hh:mm"'
HIST = ('Set(gEnvHistErr, ""); IfError(ClearCollect(colEnvHist0, ForAll(Filter(\'Melina-History\', StartsWith(Title, "")) As h, '
        '{Id: h.ID, Lib: h.Title, Op: h.\'Identifiant de l\'\'opération\', Le: h.\'Date et heure de l\'\'événement\', '
        'Effet: h.\'Date et heure d\'\'effet\', Code: h.\'Code du circuit\', Rev: h.\'Numéro de révision\', Flow: h.\'Clé de l\'\'affectation\', '
        'Motif: Trim(PlainText(Coalesce(h.\'Motif de modification\', ""))), Type: h.\'Type d\'\'événement\'.Value, Src: h.\'ID de l\'\'élément source\'})); '
        'ClearCollect(colEnvHist, ForAll(colEnvHist0 As h, With({p: Split(Coalesce(h.Flow, ""), "|")}, '
        '{Id: h.Id, Lib: h.Lib, Op: h.Op, Le: h.Le, Effet: h.Effet, Code: h.Code, Rev: h.Rev, Flow: h.Flow, Motif: h.Motif, Type: h.Type, Src: h.Src, '
        'OpCode: Coalesce(h.Code, LookUp(colEnvHist0 As z, !IsBlank(h.Op) && z.Op = h.Op && !IsBlank(z.Code)).Code), '
        'Cat: If(StartsWith(h.Type, "Affectation"), "affectations", StartsWith(h.Type, "Référence"), "references", '
        'StartsWith(h.Type, "Opération"), "operations", "circuits"), Echec: h.Type = "Opération en échec", '
        'BuId: IfError(Value(Mid(LookUp(p, StartsWith(Value, "BU:")).Value, 4)), Blank()), '
        'TyId: IfError(Value(Mid(LookUp(p, StartsWith(Value, "TYPE:")).Value, 6)), Blank())}))), '
        'Clear(colEnvHist); Set(gEnvHistErr, "Melina-History n\'a pas pu être lue. Détail : " & FirstError.Message))')
CODE = '(IsBlank(gEnvHistCode) || OpCode = gEnvHistCode)'
FILTRE = f'Filter(colEnvHist, {CODE} && (gEnvHistCat = "tous" || Cat = gEnvHistCat))'
LISTE = f'SortByColumns({FILTRE}, "Le", SortOrder.Descending, "Id", SortOrder.Descending)'
CHOIX = (f'If(IsBlank(gEnvHistCat), Set(gEnvHistCat, "tous")); '
         f'If(IsBlank(gEnvHist) || !(gEnvHist in {FILTRE}.Id), Set(gEnvHist, First({LISTE}).Id))')
PREP = f'If(gEnvEtat <> "pret", {LIRE}); {HIST}; {CHOIX}'
EV = 'LookUp(colEnvHist, Id = gEnvHist)'
ROUT = 'LookUp(colEnvRout, \'Code du circuit\' = EV.Code && \'Numéro de révision\' = EV.Rev)'


def histo():
    V = f'={PRET}'
    W = f'={PRET} && !IsBlank({EV}.Id)'
    tete = [
        {f'{P}_lblTitre': lbl('="Environnement · historique Melina"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Journal Melina-History en lecture seule : événements des circuits, des affectations et des références, '
                             'regroupés par opération. Ni l\'auteur ni les états avant et après ne sont lus."', 72, 124, 1278, 20, 10, '=gPal.Encre2')},
    ]
    filt = []
    for i, (cle, nom) in enumerate([('tous', 'Tous'), ('circuits', 'Circuits'), ('affectations', 'Affectations'), ('references', 'Références'),
                                    ('operations', 'Opérations')]):
        on = f'gEnvHistCat = "{cle}"'
        n = f'CountRows(Filter(colEnvHist, {CODE}))' if cle == 'tous' else f'CountRows(Filter(colEnvHist, {CODE} && Cat = "{cle}"))'
        filt.append({f'{P}_lblF{cle}': lbl(f'="{nom} (" & {n} & ")"', 72 + i * 150, 148, 142, 26, 10, f'=If({on}, gPal.Encre, gPal.Encre2)',
                                           f'=If({on}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', PaddingRight='=0',
                                           Fill=f'=If({on}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({on}, gPal.AccentTexte, gPal.Trait)',
                                           BorderThickness='=1', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0',
                                           OnSelect=f'=Set(gEnvHistCat, "{cle}"); Set(gEnvHist, First({LISTE}).Id)', Visible=V)})
    filt.append({f'{P}_lblFCode': lbl('="Circuit " & gEnvHistCode & " · retirer ce filtre"', 822, 148, 300, 26, 10, '=gPal.AccentTexte',
                                      Underline='=true', TabIndex='=0', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif',
                                      OnSelect=f'=Set(gEnvHistCode, Blank()); Set(gEnvHist, First({LISTE}).Id)',
                                      Tooltip='="Afficher les événements de tous les circuits"', Visible=f'={PRET} && !IsBlank(gEnvHistCode)')})

    # A · liste des événements, du plus récent au plus ancien
    x, y, w, h = 72, 184, 600, 494
    sel = 'ThisItem.Id = gEnvHist'
    tpl = [
        {f'{P}_rectHSel': rect(0, 0, 568, 54, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                               BorderThickness=f'=If({sel}, 2, 0)')},
        {f'{P}_lblHDate': lbl(f'=Text(ThisItem.Le, {DH})', 12, 4, 140, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblHType': lbl('=ThisItem.Type', 158, 6, 184, 20, 9, '=If(ThisItem.Echec, RGBA(26, 18, 6, 1), gPal.Encre)', '=FontWeight.Semibold',
                              Align='=Align.Center', PaddingRight='=0', Fill='=If(ThisItem.Echec, gPal.Chaud, gPal.Transparent)',
                              BorderColor='=gPal.TraitFort', BorderThickness='=If(ThisItem.Echec, 0, 1)', Wrap='=false')},
        {f'{P}_lblHRef': lbl('=If(IsBlank(ThisItem.Code), "", ThisItem.Code & " · rév. " & ThisItem.Rev)', 350, 6, 206, 20, 9, '=gPal.Encre2',
                             Align='=Align.Right', Wrap='=false')},
        {f'{P}_lblHLib': lbl('=If(IsBlank(ThisItem.Motif), ThisItem.Lib, "Motif : " & ThisItem.Motif)', 12, 28, 544, 20, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnH': bouton(0, 0, 568, 54, '=Set(gEnvHist, ThisItem.Id)',
                             f'="Événement du " & Text(ThisItem.Le, {DH}) & ", " & ThisItem.Type & ", " & Coalesce(ThisItem.Motif, ThisItem.Lib)', BorderThickness='=0')},
    ]
    liste = F.section(P, 'Liste', x, y, w, h, f'="Événements · " & CountRows({FILTRE}) & " sur " & CountRows(colEnvHist)', V) + [
        B23.gal(f'{P}_galH', f'={LISTE}', x + 16, y + 42, w - 32, h - 54, 58, tpl, AccessibleLabel='="Événements de Melina-History"', Visible=V),
        {f'{P}_lblHVide': txt('=If(!IsBlank(gEnvHistErr), gEnvHistErr, IsEmpty(colEnvHist), "Aucun événement dans Melina-History.", '
                              '"Aucun événement pour ce filtre.")', x + 16, y + 46, w - 32, 60, 10, '=If(IsBlank(gEnvHistErr), gPal.Encre2, gPal.Chaud)',
                              VerticalAlign='=VerticalAlign.Top', Visible=f'={PRET} && IsEmpty({FILTRE})')},
    ]

    # B · événement choisi
    x, y, w, h = 684, 184, 666, 494
    ev = EV
    rout = ROUT.replace('EV.', f'{EV}.')
    quand = (f'With({{e: {ev}}}, "Le " & Text(e.Le, "dd/mm/yyyy") & " à " & Text(e.Le, "hh:mm") & '
             f'If(!IsBlank(e.Effet) && e.Effet <> e.Le, " · effet le " & Text(e.Effet, {DH}), ""))')
    aff = (f'With({{e: {ev}}}, With({{b: LookUp(colEnvBU, Id = e.BuId), t: LookUp(colEnvType, ID = e.TyId)}}, '
           'If(IsBlank(e.Flow), "Aucune affectation citée", "Affectation : " & Coalesce(b.Title, If(IsBlank(e.BuId), "BU non lue", "BU n° " & e.BuId)) & '
           '" + " & Coalesce(t.Title, If(IsBlank(e.TyId), "type non lu", "type n° " & e.TyId)) & " (clé Melina " & e.Flow & ")")))')
    otpl = [
        {f'{P}_rectOpSel': rect(0, 0, 634, 28, '=If(ThisItem.Id = gEnvHist, gPal.Selection, gPal.Transparent)')},
        {f'{P}_lblOpH': lbl('=Text(ThisItem.Le, "hh:mm:ss")', 8, 3, 70, 22, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblOpType': lbl('=ThisItem.Type', 82, 3, 170, 22, 9, '=If(ThisItem.Echec, gPal.Chaud, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblOpLib': lbl('=ThisItem.Lib', 258, 3, 368, 22, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnOp': bouton(0, 0, 634, 28, '=Set(gEnvHist, ThisItem.Id)', '="Événement " & ThisItem.Type & ", " & ThisItem.Lib', BorderThickness='=0')},
    ]
    nop = f'CountRows(Filter(colEnvHist, Op = {ev}.Op))'
    det = F.section(P, 'Det', x, y, w, h, f'=If(IsBlank({ev}.Id), "Aucun événement à afficher", {ev}.Type)', V) + [
        {f'{P}_lblLib': txt(f'={ev}.Lib', x + 16, y + 34, w - 32, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Tooltip=f'={ev}.Lib',
                            Visible=W)},
        {f'{P}_lblQuand': txt(f'={quand}', x + 16, y + 58, w - 32, 20, 10, '=gPal.Encre', Wrap='=false', Visible=W)},
        {f'{P}_lblCirc': lbl(f'=If(IsBlank({ev}.Code), "Aucun circuit cité", "Circuit " & {ev}.Code & " · révision " & {ev}.Rev & '
                             f'If(IsBlank({rout}.ID), " (révision absente de Melina-Routing)", " · ouvrir le circuit  ›"))',
                             x + 16, y + 82, w - 32, 22, 10, f'=If(IsBlank({rout}.ID), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                             Underline=f'=!IsBlank({rout}.ID)', TabIndex=f'=If(IsBlank({rout}.ID), -1, 0)',
                             OnSelect=f'=If(!IsBlank({rout}.ID), Set(gEnvCirc, {rout}.ID); Set(gEnvCircFiltre, Blank()); '
                                      'Navigate(Scr_EnvCircuits, ScreenTransition.None))',
                             HoverFill=f'=If(IsBlank({rout}.ID), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif', Visible=W)},
        {f'{P}_lblAff': lbl(f'={aff}', x + 16, y + 106, w - 32, 22, 10,
                            f'=If(IsBlank(LookUp(colEnvBU, Id = {ev}.BuId).Id), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                            Underline=f'=!IsBlank(LookUp(colEnvBU, Id = {ev}.BuId).Id)', TabIndex=f'=If(IsBlank(LookUp(colEnvBU, Id = {ev}.BuId).Id), -1, 0)',
                            OnSelect=f'=If(!IsBlank(LookUp(colEnvBU, Id = {ev}.BuId).Id), Set(gEnvSel, {ev}.BuId); '
                                     'Navigate(Scr_EnvFicheBU, ScreenTransition.None))',
                            HoverFill=f'=If(IsBlank(LookUp(colEnvBU, Id = {ev}.BuId).Id), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                            Tooltip=f'={aff}', Visible=W)},
        {f'{P}_lblOpRef': txt(f'="Opération " & Coalesce({ev}.Op, "non renseignée") & If(IsBlank({ev}.Src), "", " · élément source n° " & {ev}.Src)',
                              x + 16, y + 130, w - 32, 20, 9, '=gPal.Encre2', Wrap='=false', Visible=W)},
        {f'{P}_lblMotifT': txt('="Motif (Melina)"', x + 16, y + 158, w - 32, 18, 9, '=gPal.Encre2', Visible=W)},
        {f'{P}_lblMotif': txt(f'=If(IsBlank({ev}.Motif), "non renseigné", {ev}.Motif)', x + 16, y + 176, w - 32, 50, 10, '=gPal.Encre',
                              VerticalAlign='=VerticalAlign.Top', Tooltip=f'={ev}.Motif', Visible=W)},
        {f'{P}_lblOpT': txt(f'="Même opération · " & {nop} & If({nop} > 1, " événements", " événement") & " (dans l\'ordre)"', x + 16, y + 234, w - 32, 20,
                            10, '=gPal.Encre', '=FontWeight.Semibold', Visible=f'{W} && !IsBlank({ev}.Op)')},
        B23.gal(f'{P}_galOp', f'=SortByColumns(Filter(colEnvHist, Op = {ev}.Op), "Le", SortOrder.Ascending, "Id", SortOrder.Ascending)',
                x + 16, y + 256, w - 32, 140, 28, otpl, AccessibleLabel=f'="Événements de l\'opération " & {ev}.Op', Visible=f'{W} && !IsBlank({ev}.Op)'),
        {f'{P}_lblNote': txt('="Ni l\'auteur ni les états avant et après (JSON) ne sont lus par MIHA. Heures locales."', x + 16, y + h - 74, w - 32, 20, 9,
                             '=gPal.Encre2', Visible=V)},
    ]
    det += F.lien(P, 'Melina', x + 10, y + h - 46, 160, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                  '="Ouvrir l\'application Melina dans un nouvel onglet"', V)
    det += F.lien(P, 'Retour', x + w - 220, y + h - 46, 210, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                  '="Retour à l\'écran d\'où l\'historique a été ouvert"', V)
    pied = [{f'{P}_lblPied': txt('="Source : Melina-History (libellé, type, dates, circuit, affectation, motif, opération) ; Helora - Business Units et '
                                 'Melina-Type pour nommer l\'affectation. MIHA n\'écrit rien dans Melina. Aucun nom de personne n\'est affiché."',
                                 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [('"Circuits logistiques"', '=Navigate(Scr_EnvCircuits, ScreenTransition.None)'), ('"Historique Melina"', None)]
    return F.ecran('Scr_EnvHisto', P, tete + filt + liste + det + pied, fil, PREP)


ECRANS = {'Scr_EnvHisto': histo}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
