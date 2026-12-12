"""MIHA, module Environnement, page 8 : catalogue des types de déchets (Scr_EnvTypes, préfixe evt_).
Lecture seule sur Melina-Type, croisée avec les affectations actives (Melina-Flow), les points de dépôt et les circuits (Melina-Routing).
Classe : colonne « Classe réglementaire » de Melina-Type, affichée telle quelle ; vide = « n.c. » (TR3, décision TR-B n° 1), jamais
une classe par défaut. Rien d'inventé : aucun code LER (colonne pas encore créée dans Melina), aucun texte réglementaire hors de la base citée.
Entrées : gEnvTypFiltre (tous, utilises, inutilises, nc) ; gEnvType (ID du type choisi, partagé avec la fiche du flux).
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE  # noqa: E402

P = 'evt'
TYPES = ('ClearCollect(colEnvTypL, ForAll(colEnvType As t, With({f: Filter(colEnvFlux, TypeId = t.ID)}, '
         '{Id: t.ID, Code: Coalesce(t.\'Code du déchet\', ""), Nom: t.Title, Cat: t.\'Catégorie\'.Value, Classe: t.\'Classe réglementaire\'.Value, '
         'Actif: t.Actif, Ordre: Coalesce(t.Ordre, 999), NbAff: CountRows(f), NbBu: CountRows(Distinct(f, BuId)), '
         'NbPts: CountRows(Distinct(Filter(f, !IsBlank(PointId)), PointId)), '
         'NbCirc: CountRows(Distinct(Filter(colEnvRout, \'Type de déchet\'.Id = t.ID), \'Code du circuit\')), '
         'Desc: Trim(PlainText(Coalesce(t.Description, ""))), Mots: Coalesce(t.MotsCles, "")})))')
FILTRE = ('Switch(gEnvTypFiltre, "utilises", Filter(colEnvTypL, NbAff > 0), "inutilises", Filter(colEnvTypL, NbAff = 0), '
          '"nc", Filter(colEnvTypL, IsBlank(Classe)), colEnvTypL)')
LISTE = f'SortByColumns({FILTRE}, "Ordre", SortOrder.Ascending, "Nom", SortOrder.Ascending)'
CHOIX = (f'If(IsBlank(gEnvTypFiltre), Set(gEnvTypFiltre, "tous")); '
         f'If(IsBlank(gEnvType) || !(gEnvType in {FILTRE}.Id), Set(gEnvType, First({LISTE}).Id))')
PREP = f'If(gEnvEtat <> "pret", {LIRE}); {TYPES}; {CHOIX}'
TY = 'LookUp(colEnvTypL, Id = gEnvType)'


def types():
    V = f'={PRET}'
    tete = [
        {f'{P}_lblTitre': lbl('="Environnement · types de déchets"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Catalogue Melina-Type, en lecture seule : classe réglementaire telle que saisie dans Melina, et usage dans les '
                             'affectations, les points de dépôt et les circuits."', 72, 124, 1000, 20, 10, '=gPal.Encre2')},
    ]
    filt = []
    for i, (cle, titre) in enumerate([('tous', '"Tous (" & CountRows(colEnvTypL) & ")"'),
                                      ('utilises', '"Utilisés (" & CountRows(Filter(colEnvTypL, NbAff > 0)) & ")"'),
                                      ('inutilises', '"Non utilisés (" & CountRows(Filter(colEnvTypL, NbAff = 0)) & ")"'),
                                      ('nc', '"Sans classe (" & CountRows(Filter(colEnvTypL, IsBlank(Classe))) & ")"')]):
        on = f'gEnvTypFiltre = "{cle}"'
        filt.append({f'{P}_lblF{cle}': lbl(f'={titre}', 72 + i * 170, 148, 162, 26, 10, f'=If({on}, gPal.Encre, gPal.Encre2)',
                                           f'=If({on}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', PaddingRight='=0',
                                           Fill=f'=If({on}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({on}, gPal.AccentTexte, gPal.Trait)',
                                           BorderThickness='=1', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0',
                                           OnSelect=f'=Set(gEnvTypFiltre, "{cle}"); Set(gEnvType, First({LISTE}).Id)', Visible=V)})
    # tableau des types
    x, y, w, h = 72, 184, 872, 494
    cols = [('Code', 0, 56), ('Nom du déchet', 62, 300), ('Catégorie', 368, 120), ('Classe', 494, 54), ('Affect.', 556, 56),
            ('BU', 618, 50), ('Points', 674, 56), ('Circuits du type', 736, 100)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + 16 + xx, y + 40, ww, 18, 9, '=gPal.Encre2', Visible=V)} for i, (t, xx, ww) in enumerate(cols)]
    sel = 'ThisItem.Id = gEnvType'
    num = dict(Align='=Align.Right', PaddingRight='=8')
    tpl = [
        {f'{P}_rectTySel': rect(0, 0, 840, 38, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                                BorderThickness=f'=If({sel}, 2, 0)')},
        {f'{P}_lblTyCode': lbl('=ThisItem.Code', 0, 4, 56, 30, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblTyNom': lbl('=ThisItem.Nom & If(ThisItem.Actif, "", " (désactivé)")', 62, 4, 300, 30, 10,
                              '=If(ThisItem.Actif, gPal.Encre, gPal.Encre2)', Wrap='=false')},
        {f'{P}_lblTyCat': lbl('=ThisItem.Cat', 368, 4, 120, 30, 9, '=gPal.Encre2', Wrap='=false')},
        F.puce_classe(f'{P}_lblTyClasse', 494, 10),
        {f'{P}_lblTyAff': lbl('=Text(ThisItem.NbAff)', 556, 4, 56, 30, 10, '=If(ThisItem.NbAff > 0, gPal.Encre, gPal.Encre2)', **num)},
        {f'{P}_lblTyBu': lbl('=Text(ThisItem.NbBu)', 618, 4, 50, 30, 10, '=If(ThisItem.NbBu > 0, gPal.Encre, gPal.Encre2)', **num)},
        {f'{P}_lblTyPts': lbl('=Text(ThisItem.NbPts)', 674, 4, 56, 30, 10, '=If(ThisItem.NbPts > 0, gPal.Encre, gPal.Encre2)', **num)},
        {f'{P}_lblTyCirc': lbl('=Text(ThisItem.NbCirc)', 736, 4, 64, 30, 10, '=If(ThisItem.NbCirc > 0, gPal.Encre, gPal.Encre2)', **num)},
        {f'{P}_btnTy': bouton(0, 0, 840, 38, '=Set(gEnvType, ThisItem.Id)',
                              '="Type " & ThisItem.Nom & ", classe " & Coalesce(ThisItem.Classe, "non renseignée") & ", " & ThisItem.NbAff & If(ThisItem.NbAff > 1, " affectations", " affectation")',
                              BorderThickness='=0')},
    ]
    liste = F.section(P, 'Ty', x, y, w, h, f'="Types · " & CountRows({FILTRE}) & " sur " & CountRows(colEnvTypL)', V) + hd + [
        B23.gal(f'{P}_galTy', f'={LISTE}', x + 16, y + 62, w - 32, h - 108, 40, tpl, AccessibleLabel='="Types de déchets de Melina"', Visible=V),
        {f'{P}_lblTyPied': txt('="Code : code de liste de Melina-Type, distinct de la classe. Classe « n.c. » : non renseignée dans Melina-Type ; « hors » : Hors AGW 1994. '
                               'Comptes sur les affectations actives ; « Circuits du type » : un circuit compte une fois par code."', x + 16, y + h - 42, w - 32, 34, 9, '=gPal.Encre2',
                               VerticalAlign='=VerticalAlign.Top', Visible=V)},
    ]
    # détail du type choisi
    x, y, w, h = 956, 184, 394, 494
    vis = f'={PRET} && !IsBlank({TY}.Id)'
    classe = (f'If(IsBlank({TY}.Classe), "Classe non renseignée dans Melina-Type : affichée « n.c. », sans classe par défaut.", '
              f'{TY}.Classe = "Hors AGW 1994", "Hors AGW 1994 : relève d\'un autre régime (à vérifier).", '
              f'"Classe " & {TY}.Classe & " selon Melina-Type." & If({TY}.Classe = "B2", " AGW du 30/06/1994, art. 1, 6°.", ""))')
    detail = F.section(P, 'Det', x, y, w, h, f'={TY}.Nom', vis) + [
        {f'{P}_lblDetCat': txt(f'="Code Melina « " & Coalesce({TY}.Code, "—") & " » · " & {TY}.Cat & If({TY}.Actif, " · actif", " · désactivé dans Melina-Type")', x + 16, y + 38, w - 32, 20, 10,
                               '=gPal.Encre', Visible=vis)},
        {f'{P}_lblDetClasse': txt(f'={classe}', x + 16, y + 62, w - 32, 40, 10, f'=If(IsBlank({TY}.Classe), gPal.Encre2, gPal.Encre)',
                                  VerticalAlign='=VerticalAlign.Top', Visible=vis)},
        {f'{P}_lblDetUsage': txt(f'=If({TY}.NbAff = 0, "Aucune affectation active dans Melina-Flow.", {TY}.NbAff & If({TY}.NbAff > 1, " affectations", " affectation") & '
                                 f'" · " & {TY}.NbBu & " BU · " & {TY}.NbPts & If({TY}.NbPts > 1, " points de dépôt", " point de dépôt") & " · " & '
                                 f'If({TY}.NbCirc = 0, "aucun circuit de ce type", {TY}.NbCirc & If({TY}.NbCirc > 1, " circuits", " circuit") & " de ce type")) & '
                                 'With({c: Filter(colEnvFlux, TypeId = gEnvType && Autre)}, If(IsEmpty(c), "", " ; " & If(CountRows(c) > 1, "rattachées", "rattachée") & " à " & '
                                 'Concat(Distinct(c, CircuitCode & " (type " & CircuitType & ")"), Value, ", ")))',
                                 x + 16, y + 108, w - 32, 40, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
        {f'{P}_lblDetBuT': txt('="BU qui ont ce flux"', x + 16, y + 154, w - 32, 18, 9, '=gPal.Encre2', Visible=f'{vis} && {TY}.NbAff > 0')},
        {f'{P}_lblDetBu': txt(f'=Concat(Sort(Distinct(Filter(colEnvFlux, TypeId = gEnvType), BU), Value), Value, ", ")', x + 16, y + 172, w - 32, 76, 10,
                              '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', Visible=f'{vis} && {TY}.NbAff > 0')},
        {f'{P}_lblDetDescT': txt('="Description dans Melina-Type"', x + 16, y + 256, w - 32, 18, 9, '=gPal.Encre2', Visible=vis)},
        {f'{P}_lblDetDesc': txt(f'=Coalesce({TY}.Desc, "—") & If(IsBlank({TY}.Mots), "", " · mots-clés : " & {TY}.Mots)', x + 16, y + 274, w - 32, 96, 10,
                                '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
        {f'{P}_lblDetLer': txt('="Code LER : pas encore de colonne dans Melina-Type (ajout retenu, à faire par le propriétaire de Melina)."',
                               x + 16, y + 376, w - 32, 34, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
    ]
    detail += F.lien(P, 'Fiche', x + 10, y + h - 82, w - 20, '="Fiche du flux"', '=Navigate(Scr_EnvFicheFlux, ScreenTransition.None)',
                     f'="Fiche du flux " & {TY}.Nom', f'{vis} && {TY}.NbAff > 0')
    detail += F.lien(P, 'Retour', x + 10, y + h - 46, w - 20, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                     '="Retour à l\'écran d\'où le catalogue a été ouvert"', V)
    pied = [{f'{P}_lblPied': txt('="Sources : Melina-Type (catalogue, classe), Melina-Flow (affectations actives), Melina-Routing (circuits). '
                                 'MIHA n\'écrit rien dans Melina. Aucun nom de personne n\'est affiché."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [('"Types de déchets"', None)]
    return F.ecran('Scr_EnvTypes', P, tete + filt + liste + detail + pied, fil, PREP)


ECRANS = {'Scr_EnvTypes': types}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
