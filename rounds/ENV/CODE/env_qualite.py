"""MIHA, module Environnement, page 4 : qualité des données (Scr_EnvQualite, préfixe evq_).
Décision ENV n° 9 (rounds/ENV/TRAME_DECISION.md) : le tableau de bord ne montre qu'une ligne qualité ; le détail est ici.
Lecture seule sur Melina. Chaque contrôle est un constat calculé sur les listes lues, jamais une correction : les corrections se font dans Melina.
Contrôles (rien d'inventé, tout vient des colonnes lues) :
  - autre    : affectation (Melina-Flow) rattachée à un circuit dont le type (Melina-Routing) diffère du type de déchet ;
  - sanscirc : affectation sans circuit logistique ;
  - sanspoint: affectation sans point de dépôt ;
  - bu       : affectation dont la BU d'origine n'est pas retrouvée dans « Helora - Business Units » ;
  - classe   : type actif de Melina-Type sans « Classe réglementaire » (non classé) ;
  - etage    : BU d'un site renseigné dont l'étage n'est pas un code de niveau (hors coupe) ;
  - existenon: affectation dont le point de dépôt est un local HEL-ISE marqué « Existe = Non » (lu par ID, 1 appel par point).
Entrée : gEnvQual (clé du contrôle affiché) ; vide = premier contrôle avec au moins un écart.
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_coupe import NIV  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE, TEST  # noqa: E402

P = 'evq'
AUTRE = 'Autre'
DEP = 'Filter(colEnvSites, Avec > 0).Site'


def ligne(regle, src, note):
    return (f'ForAll({src} As f, {{Regle: "{regle}", BuId: f.BuId, BU: f.BU, TypeId: f.TypeId, Type: f.TypeNom, Classe: f.Classe, '
            f'Point: Coalesce(f.Point, "—"), PointId: f.PointId, CircId: f.CircId, Rang: If(f.Classe = "B2", 0, 1), Note: {note}}})')


PTNON = ('IfError(ClearCollect(colEnvPtNon, Filter(ForAll(Distinct(Filter(colEnvFlux, !IsBlank(PointId)), PointId) As p, '
         '{Id: p.Value, Ex: LookUp(\'HEL-ISE\', ID = p.Value).\'Existe?\'}), Ex = "Non")); Set(gEnvPtNonOk, true), '
         'Clear(colEnvPtNon); Set(gEnvPtNonOk, false))')
LIGNES = ('ClearCollect(colEnvQualL, '
          + ligne('autre', f'Filter(colEnvFlux, {AUTRE})', 'f.CircuitCode & " (type " & f.CircuitType & ")"') + ', '
          + ligne('sanscirc', 'Filter(colEnvFlux, IsBlank(CircuitCode))', '"aucun circuit logistique"') + ', '
          + ligne('sanspoint', 'Filter(colEnvFlux, IsBlank(PointId))', '"aucun point de dépôt"') + ', '
          + ligne('bu', 'Filter(colEnvFlux, !(BuId in colEnvBU.Id))', '"BU absente de Helora - Business Units"') + ', '
          + ligne('existenon', 'Filter(colEnvFlux, PointId in colEnvPtNon.Id)', '"local « Existe = Non » dans HEL-ISE"') + ', '
          + ligne('inactif', 'Filter(colEnvFlux As x, !Coalesce(LookUp(colEnvType As t, t.ID = x.TypeId).Actif, true))', '"type désactivé dans Melina-Type"') + ', '
          'ForAll(Filter(colEnvType, Actif && IsBlank(\'Classe réglementaire\'.Value)) As t, {Regle: "classe", BuId: 0, BU: "—", TypeId: t.ID, Type: t.Title, '
          'Classe: "", Point: "—", PointId: 0, CircId: 0, Rang: 1, Note: "classe vide · " & CountRows(Filter(colEnvFlux, TypeId = t.ID)) & " affect."}), '
          f'ForAll(Filter(colEnvBU, Site in {DEP} && !IsMatch(Etage, "{NIV}", MatchOptions.Complete)) As b, '
          '{Regle: "etage", BuId: b.Id, BU: b.Title, TypeId: 0, Type: "—", Classe: "", Point: "—", PointId: 0, CircId: 0, Rang: 1, '
          'Note: "étage « " & Coalesce(b.Etage, "vide") & " » : hors coupe"}))')
REGLES = [   # clé, titre (avec l'unité comptée), détail, liste où corriger (TR6-B, B6 et B7)
    ('autre', 'Affectations sur un circuit d\'un autre type', 'Affectation rattachée à un circuit d\'un autre type (Melina-Routing) : le contrôle du circuit ne vaut pas pour elle.',
     'Melina-Flow (circuit de l\'affectation) ou Melina-Routing (type du circuit)'),
    ('sanscirc', 'Affectations sans circuit', 'Affectation active sans circuit logistique.', 'Melina-Flow (circuit de l\'affectation)'),
    ('sanspoint', 'Affectations sans point de dépôt', 'Affectation active sans point de dépôt.', 'Melina-Flow (point de dépôt de l\'affectation)'),
    ('bu', 'Affectations d\'une BU non retrouvée', 'Affectation dont la BU d\'origine n\'existe pas dans la liste « Helora - Business Units ».',
     'Melina-Flow (BU de l\'affectation) ou Helora - Business Units'),
    ('existenon', 'Affectations sur un local « Existe = Non »', 'Affectation dont le point de dépôt a une fiche HEL-ISE « Existe = Non ».',
     'HEL-ISE (« Existe ? » du local) ou Melina-Flow (point de dépôt de l\'affectation)'),
    ('classe', 'Types actifs non classés', 'Type actif sans « Classe réglementaire » : affiché « n.c. », sans classe par défaut.', 'Melina-Type (Classe réglementaire)'),
    ('inactif', 'Affectations sur un type désactivé', 'Affectation active sur un type de déchet désactivé.', 'Melina-Type (Actif) ou Melina-Flow (type de l\'affectation)'),
    ('etage', 'BU hors coupe', 'BU d\'un site renseigné dont l\'étage n\'est pas un code de niveau (S-1, N00, N01b…) : hors coupe.', 'Helora - Business Units (Etage)'),
]
REG = 'Table(' + ', '.join(
    '{Cle: "%s", Ordre: %d, Titre: "%s", Det: "%s", Ou: "%s"}' % (k, i, t.replace('"', '""'), d.replace('"', '""'), o.replace('"', '""'))
    for i, (k, t, d, o) in enumerate(REGLES)) + ')'
COMPTE = (f'ClearCollect(colEnvQualR, ForAll({REG} As r, {{Cle: r.Cle, Ordre: r.Ordre, Titre: r.Titre, Det: r.Det, Ou: r.Ou, '
          'N: If(r.Cle = "existenon" && !gEnvPtNonOk, Blank(), CountRows(Filter(colEnvQualL, Regle = r.Cle)))}))')
CHOIX = 'If(IsBlank(gEnvQual), Set(gEnvQual, Coalesce(First(SortByColumns(Filter(colEnvQualR, N > 0), "Ordre")).Cle, "autre")))'
PREP = f'Set(gEnvQualCalc, true); If(gEnvEtat <> "pret", {LIRE}); Set(gCharge, "Calcul des contrôles…"); {PTNON}; {LIGNES}; {COMPTE}; {CHOIX}; Set(gEnvQualCalc, false)'
CALC = ('gEnvQualCalc', 'Calcul des contrôles : « Existe ? » des points de dépôt lu dans HEL-ISE…')
R = 'LookUp(colEnvQualR, Cle = gEnvQual)'
L = 'SortByColumns(Filter(colEnvQualL, Regle = gEnvQual), "Rang", SortOrder.Ascending, "BU", SortOrder.Ascending, "Type", SortOrder.Ascending)'


def qualite():
    V = f'={PRET} && !gEnvQualCalc'
    tete = [
        {f'{P}_lblTitre': lbl('="Environnement · qualité des données"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Écarts relevés dans Melina, HEL-ISE et Helora - Business Units, en lecture seule. MIHA ne corrige rien : chaque écart se corrige dans sa liste source."',
                             72, 124, 1278, 20, 10, '=gPal.Encre2')},
    ]
    # contrôles
    x, y, w, h = 72, 152, 440, 526
    sel = 'ThisItem.Cle = gEnvQual'
    tpl = [
        {f'{P}_rectRegSel': rect(0, 0, 408, 56, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                                 BorderThickness=f'=If({sel}, 2, 0)')},
        {f'{P}_lblRegN': lbl('=If(ThisItem.Cle = "existenon" && !gEnvPtNonOk, "?", Text(ThisItem.N))', 10, 8, 50, 24, 11, '=If(ThisItem.N > 0, gPal.Encre, gPal.Encre2)', '=FontWeight.Semibold',
                             Align='=Align.Center', PaddingRight='=0', BorderColor='=If(ThisItem.N > 0, gPal.Chaud, gPal.TraitFort)', BorderThickness='=1',
                             DisplayMode='=DisplayMode.Disabled', DisabledColor='=Self.Color', DisabledBorderColor='=Self.BorderColor', DisabledFill='=gPal.Transparent')},
        {f'{P}_lblRegT': lbl('=ThisItem.Titre', 72, 2, 320, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblRegD': lbl('=ThisItem.Det', 72, 23, 330, 34, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0')},
        {f'{P}_btnReg': bouton(0, 0, 408, 56, '=Set(gEnvQual, ThisItem.Cle)',
                               '=ThisItem.Titre & " : " & Coalesce(Text(ThisItem.N), "non calculé")',
                               BorderThickness='=0')},
    ]
    regles = F.section(P, 'Reg', x, y, w, h, '="Contrôles · " & CountRows(Filter(colEnvQualR, N > 0)) & " sur " & CountRows(colEnvQualR) & " avec des écarts" & If(gEnvPtNonOk, "", " (1 non calculé)")', V) + [
        B23.gal(f'{P}_galReg', '=SortByColumns(colEnvQualR, "Ordre")', x + 16, y + 42, w - 32, 8 * 59, 59, tpl, ShowScrollbar='=false',
                AccessibleLabel='="Contrôles de qualité des données"', Visible=V),
    ]
    # écarts du contrôle choisi
    x, y, w, h = 524, 152, 826, 526
    cols = [('" & If(gEnvQual = "existenon", "BU (clic : étage)", "BU (un clic ouvre la fiche)") & "', 0, 150), ('Type de déchet', 158, 230), ('Classe', 396, 54), ('Point de dépôt', 458, 120), ('Écart', 586, 208)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + 16 + xx, y + 92, ww, 18, 9, '=gPal.Encre2', Visible=V)} for i, (t, xx, ww) in enumerate(cols)]
    # « Existe = Non » : la ligne ouvre l'étage du point, local présélectionné (TR6-B, B12) ; sinon la fiche de la BU, ou du flux
    ouvrir = ('=If(ThisItem.Regle = "existenon", Set(gEnvSel, Coalesce(LookUp(colEnvBU, Title = Concat(FirstN(Split(ThisItem.Point, "/"), 3), Value, "/")).Id, '
              'ThisItem.BuId)); Set(gEnvLocVoulu, ThisItem.PointId); Navigate(Scr_EnvEtage, ScreenTransition.None), '
              'ThisItem.BuId > 0, Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvFicheBU, ScreenTransition.None), '
              'Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None))')
    tpl = [
        {f'{P}_lblLBu': lbl('=ThisItem.BU', 0, 0, 150, 30, 10, '=If(ThisItem.BuId > 0, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false',
                            Underline='=ThisItem.BuId > 0')},
        {f'{P}_lblLType': lbl('=ThisItem.Type', 158, 0, 230, 30, 9, '=If(ThisItem.BuId = 0, gPal.AccentTexte, gPal.Encre)', Wrap='=false',
                              Underline='=ThisItem.BuId = 0')},
        F.puce_classe(f'{P}_lblLClasse', 396, 6, '=ThisItem.Regle <> "etage"'),
        {f'{P}_lblLPoint': lbl('=ThisItem.Point', 458, 0, 120, 30, 10, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblLNote': lbl('=ThisItem.Note', 586, 0, 208, 30, 9, '=gPal.Chaud', Wrap='=false', Underline='=ThisItem.Regle = "autre"',
                              TabIndex='=If(ThisItem.Regle = "autre", 0, -1)', Tooltip='=ThisItem.Note', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif',
                              OnSelect='=If(ThisItem.Regle = "autre" && !IsBlank(ThisItem.CircId), Set(gEnvCirc, ThisItem.CircId); Set(gEnvCircFiltre, Blank()); '
                                       'Navigate(Scr_EnvCircuits, ScreenTransition.None), ' + ouvrir[1:] + ')')},
        {f'{P}_btnL': bouton(0, 0, 578, 30, ouvrir,
                             '=If(ThisItem.Regle = "existenon", "Étage du point " & ThisItem.Point, ThisItem.BuId > 0, "Fiche de la BU " & ThisItem.BU, '
                             '"Fiche du flux " & ThisItem.Type) & " : " & ThisItem.Note', Tooltip='=ThisItem.BU & " · " & ThisItem.Type')},
    ]
    ecarts = F.section(P, 'Ec', x, y, w, h, f'={R}.Titre & " : " & Coalesce(Text({R}.N), "non calculé") & With({{p: CountRows(colEnvPtNon), b: CountRows(Filter(colEnvQualL, Regle = gEnvQual && Rang = 0))}}, '
                       'If(gEnvQual = "existenon" && p > 0, " sur " & p & If(p > 1, " points de dépôt", " point de dépôt"), "") & '
                       'If(b > 0, " (dont " & b & " de classe B2)", ""))', V) + [
        {f'{P}_lblEcDet': txt(f'={R}.Det & " À vérifier dans " & {R}.Ou & "."', x + 16, y + 38, w - 32, 44, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=V)},
    ] + hd + [
        B23.gal(f'{P}_galEc', f'={L}', x + 16, y + 112, w - 32, h - 200, 30, tpl,
                AccessibleLabel=f'="Écarts du contrôle " & {R}.Titre', Visible=V),
        {f'{P}_lblEcVide': txt('=If(gEnvQual = "existenon" && !gEnvPtNonOk, "HEL-ISE n\'a pas pu être lu : ce contrôle n\'est pas calculé. Relire (bandeau du haut).", '
                               '"Aucun écart pour ce contrôle dans les listes lues.")', x + 16, y + 116, 760, 24, 10, '=gPal.Encre2',
                               Visible=f'={PRET} && !gEnvQualCalc && Coalesce({R}.N, 0) = 0')},
        {f'{P}_lblEcNote': txt(f'=If({TEST}, "Données de test (fictives). ", "") & "Un écart corrigé dans sa liste source apparaît ici après « relire » (bandeau du haut)."',
                               x + 16, y + h - 80, w - 32, 22, 9, '=gPal.Encre2', Visible=V)},
    ]
    ecarts += F.lien(P, 'Melina', x + 10, y + h - 46, 260, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                     '="Ouvrir l\'accueil de Melina dans un nouvel onglet"', V)
    ecarts += F.lien(P, 'Tdb', x + w - 270, y + h - 46, 260, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                     '="Retour à l\'écran d\'où cet écran a été ouvert"', V)
    pied = [{f'{P}_lblPied': txt('="Sources : Melina-Flow, Melina-Type (classe), Melina-Routing (type du circuit), Helora - Business Units (étages), HEL-ISE (« Existe ? » des points). '
                                 'MIHA n\'écrit rien dans Melina. Aucun nom de personne n\'est affiché."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [('"Qualité des données"', None)]
    return F.ecran('Scr_EnvQualite', P, tete + regles + ecarts + pied, fil, PREP, CALC)


ECRANS = {'Scr_EnvQualite': qualite}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
