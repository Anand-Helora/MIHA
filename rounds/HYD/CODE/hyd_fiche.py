"""MIHA, lot HYD-1 : modifier et ajouter un hydrant (Scr_HydFiche, préfixe hfi_), dévidoir mural ou hydrant extérieur.

Même déroulé que Scr_IncFiche (rounds/INC/CODE/C/inc_fiche.py, lot INC-2) : saisir, relire, écrire ; juste avant d'écrire, la fiche est relue
dans « Helora - Hydrants » : si « Modifié » a changé, rien n'est écrit ; à l'ajout, si le code est pris, rien n'est écrit.
Variables à part (gHydF, gHydS0, gHydS) : la forme de gIncF et gIncS reste celle des extincteurs.
Dévidoir : étage fixe (celui de l'étage ouvert), local à choisir. Hydrant extérieur : ni étage ni local (BU et Local vides),
emplacement écrit et type de borne obligatoires ; code SITE/EXT/HYDnn (réponse d'Anand du 14/12/2026, 12 h 43).
Valeurs des choix (diamètres, types de borne) : celles de la liste, proposées dans la maquette P7, à confirmer par le SIPP.
Syntaxe des formules : en-US."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
sys.path.insert(0, os.path.join(RACINE, 'rounds', 'INC', 'CODE', 'B'))
import inc_b as B  # noqa: E402
from inc_b import lbl, img, rect, txt, bouton, ico, lien, fx, E  # noqa: E402

P = 'hfi'
SRC = "'Helora - Hydrants'"
X1, X2, CW = 72, 480, 392
Y0, RH = 140, 72
AJOUT = '(gHydF.Mode = "ajout")'
SAISIE = '(gHydF.Etape = "saisie")'
EXTF = '(gHydS.Type = "Hydrant extérieur")'
DM = f'=If({SAISIE}, DisplayMode.Edit, DisplayMode.Disabled)'

DN_DEV = ['DN 19', 'DN 25', 'DN 33', 'Inconnu']
DN_EXT = ['DN 80', 'DN 100', 'Inconnu']
CHOIX = [  # clé, libellé, facultatif, choix (ou (dévidoir, extérieur)), réservé à l'extérieur
    ('Souscat', 'Diamètre', True, (DN_DEV, DN_EXT), False),
    ('Etat', 'Test HP', True, ['Ok', 'Nok', 'Non fait'], False),
    ('Statut', 'Statut encodé', False, ['Ok', 'Nok', 'Disparu'], False),
    ('Borne', 'Type de borne', False, ['Aérienne', 'Enterrée', 'Inconnu'], True),
    ('Cartouche', 'Accès', True, ['Dégagé', 'Encombré', 'Inconnu'], False),
    ('Benor', 'Signalisation', True, ['Lisible', 'Illisible', 'Absente'], False),
]
TEXTES = [('Controle', 'Date du dernier contrôle · jj/mm/aaaa'), ('Peremption', 'Date du dernier test HP · jj/mm/aaaa')]
LIB = {'Code': 'Code', 'Local': 'Local', 'Installation': 'Emplacement', 'Borne': 'Type de borne', 'Souscat': 'Diamètre', 'Statut': 'Statut encodé',
       'Etat': 'Test HP', 'Cartouche': 'Accès', 'Benor': 'Signalisation', 'Controle': 'Dernier contrôle', 'Peremption': 'Dernier test HP',
       'Commentaire': 'Commentaire'}
ORDRE = ['Code', 'Local', 'Installation', 'Borne', 'Souscat', 'Statut', 'Etat', 'Cartouche', 'Benor', 'Controle', 'Peremption', 'Commentaire']
# pertinence de chaque champ : Local pour le dévidoir, Emplacement et Type de borne pour l'extérieur
PERT = {'Local': f'!{EXTF}', 'Installation': EXTF, 'Borne': EXTF}


def nomloc(n):
    return f'If(Coalesce({n}, 0) = 0, "", Text({n}, "000") & With({{l: LookUp(colIncLoc, N = {n})}}, If(IsBlank(l.Nom), "", " · " & l.Nom)))'


def val(rec, k):
    return nomloc(f'{rec}.Local') if k == 'Local' else f'{rec}.{k}'


def _ligne(k, a, b):
    return f'{{K: "{LIB[k]}", A: {a}, B: {b}, R: {PERT.get(k, "true")}}}'


CHG = 'Filter(Table(' + ', '.join(_ligne(k, val("gHydS0", k), val("gHydS", k)) for k in ORDRE) + '), R && A & "" <> B & "")'
ECRIT = 'Filter(Table(' + ', '.join(_ligne(k, '""', val("gHydS", k)) for k in ORDRE) + '), R && !IsBlank(B))'
VIDES = 'Concat(Filter(Table(' + ', '.join(_ligne(k, '""', val("gHydS", k)) for k in ORDRE) + '), R && IsBlank(B)), K, ", ")'
LIGNES = f'If({AJOUT}, {ECRIT}, {CHG})'
NCHG = f'CountRows({CHG})'
SEG = lambda i: f'IfError(Index(Split(gHydS.Code, "/"), {i}).Value, "")'

ERREURS = ('Filter(Table('
           '{T: "Code : forme attendue " & If(' + EXTF + ', "SITE/EXT/HYDnn", "SITE/BLOC/ÉTAGE/LOCAL/HYDnn"), C: !HydCodeOk(gHydS.Code, ' + EXTF + ')}, '
           '{T: "Code déjà pris par la fiche " & LookUp(colIncExt, Code = gHydS.Code && Id <> gHydF.Id).Code & " (" & '
           'LookUp(colIncExt, Code = gHydS.Code && Id <> gHydF.Id).Type & ", " & LookUp(colIncExt, Code = gHydS.Code && Id <> gHydF.Id).Motif & ")", '
           'C: !IsBlank(LookUp(colIncExt, Code = gHydS.Code && Id <> gHydF.Id).Id)}, '
           f'{{T: "Local à choisir", C: !{EXTF} && Coalesce(gHydS.Local, 0) = 0}}, '
           f'{{T: "Emplacement à écrire", C: {EXTF} && IsBlank(gHydS.Installation)}}, '
           f'{{T: "Type de borne à choisir", C: {EXTF} && IsBlank(gHydS.Borne)}}, '
           '{T: "Statut encodé à choisir", C: IsBlank(gHydS.Statut)}, '
           + ', '.join(f'{{T: "{LIB[k]} : jj/mm/aaaa, date réelle", C: gHydS.{k} & "" <> gHydS0.{k} & "" && !IncDateOk(gHydS.{k})}}' for k, _ in TEXTES)
           + '), C)')
NERR = f'CountRows({ERREURS})'
AVERT = ('Filter(Table('
         '{T: "Ok avec " & Concat(Filter(Table({t: "test HP Nok", c: gHydS.Etat = "Nok"}, {t: "accès encombré", c: gHydS.Cartouche = "Encombré"}, '
         '{t: "signalisation " & Lower(gHydS.Benor), c: gHydS.Benor in ["Illisible", "Absente"]}), c), t, ", ") & '
         '" : statut et défaut se contredisent ; MIHA ne corrige rien.", '
         'C: gHydS.Statut = "Ok" && (gHydS.Etat = "Nok" || gHydS.Cartouche = "Encombré" || gHydS.Benor in ["Illisible", "Absente"])}, '
         f'{{T: "Le code porte « " & {SEG(4)} & " », le local choisi est " & Text(Coalesce(gHydS.Local, 0), "000") & ". MIHA ne réécrit pas le code : '
         'gardez-le s\'il est écrit sur l\'appareil, ou reprenez le code proposé.", '
         f'C: !{EXTF} && Coalesce(gHydS.Local, 0) > 0 && HydCodeOk(gHydS.Code, false) && IfError(Value({SEG(4)}, "en-US"), -1) <> gHydS.Local}}'
         '), C)')
PROPOSE = f'If({EXTF}, HydCodeExt(gNav.Site), HydCodePropose(gNav.Site, gInc.Bloc, gInc.Etage, gHydS.Local))'

# enregistrement écrit (noms affichés de « Helora - Hydrants », rounds/HYD/COLONNES_HYDRANTS.md)
CH = lambda k: f'If(IsBlank(gHydS.{k}), Blank(), {{Value: gHydS.{k}}})'
REC = ('{Title: gHydS.Code, Famille: {Value: gHydS.Type}, Local: If(' + EXTF + ', Blank(), gHydS.Local), Emplacement: gHydS.Installation, '
       f"StatutH: {CH('Statut')}, 'Test HP': {CH('Etat')}, 'Diamètre': {CH('Souscat')}, 'Type de borne': {CH('Borne')}, 'Accès': {CH('Cartouche')}, "
       f"Signalisation: {CH('Benor')}, 'Date dernier contrôle': gHydS.Controle, 'Date dernier test HP': gHydS.Peremption, Commentaire: gHydS.Commentaire}}")
RELU = ("{Code: Trim(src.Title), Local: If(src.Famille.Value = \"Hydrant extérieur\", 0, Coalesce(src.Local, 0)), Type: Coalesce(src.Famille.Value, \"\"), "
        "Souscat: Coalesce(src.'Diamètre'.Value, \"\"), Statut: Coalesce(src.StatutH.Value, \"\"), Etat: Coalesce(src.'Test HP'.Value, \"\"), "
        "Cartouche: Coalesce(src.'Accès'.Value, \"\"), Benor: Coalesce(src.Signalisation.Value, \"\"), Borne: Coalesce(src.'Type de borne'.Value, \"\"), "
        "Installation: Coalesce(src.Emplacement, \"\"), Peremption: Coalesce(src.'Date dernier test HP', \"\"), Controle: Coalesce(src.'Date dernier contrôle', \"\"), "
        "Commentaire: Coalesce(src.Commentaire, \"\")}")
REFUS = ('Set(gHydF, Patch(gHydF, {Etape: "saisie", Err: "Rien n\'a été écrit : SharePoint a refusé l\'écriture (" & FirstError.Message & '
         '"). Vos saisies sont gardées. Un compte désigné dans MIHA doit aussi avoir le droit de modifier la liste Helora - Hydrants."}))')
# retour : l'étage (dévidoir, sans relire HEL-ISE) ou les abords (hydrant extérieur)
RETOUR = (f'IncCharger(); If({EXTF}, Set(gInc, Patch(gInc, {{Fiche: gHydF.Id}})); Navigate(Scr_HydAbords, ScreenTransition.None), '
          'Set(gInc, Patch(gInc, {Fiche: gHydF.Id, Local: gHydS.Local})); Set(gIncRetour, true); Navigate(Scr_IncEtage, ScreenTransition.None))')
QUITTER = (f'If({EXTF}, Navigate(Scr_HydAbords, ScreenTransition.None), Set(gIncRetour, true); Navigate(Scr_IncEtage, ScreenTransition.None))')
ECRIRE = ('=Set(gHydF, Patch(gHydF, {Etape: "ecriture", Err: ""})); '
          f'IfError(With({{src: LookUp({SRC}, ID = gHydF.Id)}}, '
          'If(IsBlank(src.ID), Set(gHydF, Patch(gHydF, {Etape: "saisie", Err: "Rien n\'a été écrit : la fiche n\'existe plus dans la liste."})), '
          'src.\'Modifié\' <> gHydF.Lu, '
          'Set(gHydF, Patch(gHydF, {Etape: "saisie", Lu: src.\'Modifié\', Err: "Rien n\'a été écrit : la fiche a été modifiée dans la liste pendant votre saisie, le " & '
          'IncHeure(src.\'Modifié\') & " par " & src.\'Modifié par\'.DisplayName & ". La colonne Avant montre la fiche relue ; vos saisies sont gardées."})); '
          f'Set(gHydS0, {RELU}), '
          f'With({{n: {NCHG}}}, Patch({SRC}, src, {REC}); '
          'Set(gMsg, gHydS.Code & " modifiée dans MIHA : " & n & If(n > 1, " changements", " changement") & ", le " & IncHeure(Now()) & '
          '". Chiffres de l\'étage, de la coupe, du pôle et de l\'accueil recalculés."); ' + RETOUR + '))), ' + REFUS + ')')
AJOUTER = ('=Set(gHydF, Patch(gHydF, {Etape: "ecriture", Err: ""})); '
           f'IfError(If(!IsBlank(LookUp({SRC}, Title = gHydS.Code).ID), '
           'Set(gHydF, Patch(gHydF, {Etape: "saisie", Err: "Rien n\'a été écrit : le code " & gHydS.Code & " vient d\'être pris dans la liste. Vos saisies sont gardées."})), '
           f'With({{r: If({EXTF}, Patch({SRC}, Defaults({SRC}), {REC}), Patch({SRC}, Defaults({SRC}), {REC}, {{BU: {{Id: gHydF.Bu, Value: gHydF.BuT}}}}))}}, '
           'Set(gHydF, Patch(gHydF, {Id: r.ID})); '
           'Set(gMsg, gHydS.Code & " ajoutée dans MIHA le " & IncHeure(Now()) & ". Chiffres de l\'étage, de la coupe, du pôle et de l\'accueil recalculés."); '
           + RETOUR + ')), ' + REFUS + ')')
TXTS = ['Code', 'Installation', 'Controle', 'Peremption', 'Commentaire']
RELIRE = ('=Set(gHydS, Patch(gHydS, {' + ', '.join(f'{k}: Trim({P}_txt{k}.Text)' for k in TXTS) + '})); '
          'Set(gHydF, Patch(gHydF, {Etape: "relire", Err: ""}))')

VIDE = ('{Code: "", Local: 0, Type: "", Souscat: "", Statut: "", Etat: "", Cartouche: "", Benor: "", Borne: "", Installation: "", Peremption: "", '
        'Controle: "", Commentaire: ""}')
# ouverture de l'écran (f : fiche de colIncExt, couche hyd), depuis Scr_IncEtage (dévidoir) ou Scr_HydAbords (hydrant extérieur)
OUVRIR_MODIF = ('Set(gMsg, ""); Set(gHydF, {Mode: "modif", Etape: "saisie", Id: f.Id, Lu: f.Modifie, Err: "", Bu: Coalesce(f.BuId, 0), BuT: f.Bu}); '
                'Set(gHydS0, {Code: f.Code, Local: Coalesce(f.Local, 0), Type: Coalesce(f.Type, ""), Souscat: Coalesce(f.Souscat, ""), Statut: Coalesce(f.Statut, ""), '
                'Etat: Coalesce(f.Etat, ""), Cartouche: Coalesce(f.Cartouche, ""), Benor: Coalesce(f.Benor, ""), Borne: Coalesce(f.Borne, ""), '
                'Installation: Coalesce(f.Installation, ""), Peremption: Coalesce(f.Peremption, ""), Controle: Coalesce(f.Controle, ""), '
                'Commentaire: Coalesce(f.Commentaire, "")}); Set(gHydS, gHydS0); Navigate(Scr_HydFiche, ScreenTransition.None)')
OUVRIR_AJOUT = (f'Set(gMsg, ""); With({{b: LookUp(colIncBU, Title = {B.CLE})}}, Set(gHydF, {{Mode: "ajout", Etape: "saisie", Id: 0, Lu: Now(), Err: "", Bu: b.Id, BuT: b.Title}})); '
                f'Set(gHydS0, {VIDE}); '
                'Set(gHydS, Patch(gHydS0, {Type: "Dévidoir mural", Local: gInc.Local, Code: HydCodePropose(gNav.Site, gInc.Bloc, gInc.Etage, gInc.Local)})); '
                'Navigate(Scr_HydFiche, ScreenTransition.None)')
OUVRIR_AJOUT_EXT = ('Set(gMsg, ""); Set(gHydF, {Mode: "ajout", Etape: "saisie", Id: 0, Lu: Now(), Err: "", Bu: 0, BuT: ""}); '
                    f'Set(gHydS0, {VIDE}); Set(gHydS, Patch(gHydS0, {{Type: "Hydrant extérieur", Code: HydCodeExt(gNav.Site)}})); '
                    'Navigate(Scr_HydFiche, ScreenTransition.None)')


# ---------------------------------------------------------------- formulaire
def etiq(k, texte, x, y, w, req=False, fac=False, vis=None):
    mod = f'If(!{AJOUT} && {val("gHydS0", k)} & "" <> {val("gHydS", k)} & "", "   ■ modifié", "")' if k in LIB else '""'
    vd = f' & If(IsBlank(gHydS.{k}), " · non renseigné", "")' if fac else ''
    kw = {'Visible': vis} if vis else {}
    return [{f'{P}_lblE{k}': lbl(f'="{texte}" & {"\" · obligatoire\"" if req else "\"\""}{vd} & {mod}', x, y, w, 20, 10, '=gPal.Encre', Wrap='=false',
                                 PaddingLeft='=0', **kw)}]


def choix(k, texte, x, y, fac, opts, vis=None):
    if isinstance(opts, tuple):
        dev, ext = opts
        n = max(len(dev), len(ext))
        tab = lambda l: 'Table(' + ', '.join(f'{{V: {fx(o)}}}' for o in l) + ')'
        items = f'=If({EXTF}, {tab(ext)}, {tab(dev)})'
    else:
        n = len(opts)
        items = '=Table(' + ', '.join(f'{{V: {fx(o)}}}' for o in opts) + ')'
    bw = (CW - (n - 1) * 4) // n
    sel = f'gHydS.{k} = ThisItem.V'
    clic = f'=Set(gHydS, Patch(gHydS, {{{k}: If({sel} && {"true" if fac else "false"}, "", ThisItem.V)}}))'
    tpl = [{f'{P}_lblC{k}': lbl('=ThisItem.V', 0, 0, bw, 40, 10, '=gPal.Encre', f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center',
                                Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Bouton)',
                                BorderThickness=f'=If({sel}, 2, 1)', OnSelect=clic, TabIndex='=0', HoverFill=B.SV, PressedFill=B.AP, DisplayMode=DM,
                                DisabledColor='=gPal.Encre', DisabledFill=f'=If({sel}, gPal.Actif, gPal.Inactif)', DisabledBorderColor='=gPal.Trait',
                                Wrap='=true', PaddingLeft='=2', PaddingRight='=2',
                                Tooltip=f'="{texte} : " & ThisItem.V & If({sel}, If({"true" if fac else "false"}, " (choisi ; cliquer de nouveau pour effacer)", " (choisi)"), "")')}]
    kw = {'Visible': vis} if vis else {}
    return etiq(k, texte, x, y, CW, not fac, fac, vis) + [
        B.B23.gal(f'{P}_gal{k}', items, x, y + 22, CW, 40, bw + 4, tpl, horiz=True, AccessibleLabel=f'="{texte}"', ShowScrollbar='=false', **kw)]


def saisie_txt(k, texte, x, y, w, h=40, multi=False, vis=None, req=False):
    C = B.E.miha.C
    props = {'X': f'={x}', 'Y': f'={y + 22}', 'Width': f'={w}', 'Height': f'={h}', 'Default': f'=gHydS0.{k}', 'HintText': '="non renseigné"',
             'Font': B.E.miha.FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
             'HoverBorderColor': '=gPal.Encre2', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=10',
             'DisplayMode': DM, 'DisabledFill': '=gPal.Inactif', 'DisabledColor': '=gPal.Encre', 'DisabledBorderColor': '=gPal.Trait',
             'OnChange': f'=Set(gHydS, Patch(gHydS, {{{k}: Trim(Self.Text)}}))', 'AccessibleLabel': f'="{texte}"'}
    if multi:
        props['Mode'] = '=TextMode.MultiLine'
    if vis:
        props['Visible'] = vis
    return etiq(k, texte, x, y, w, req, False, vis) + [{f'{P}_txt{k}': C('Classic/TextInput@2.3.2', props)}]


def formulaire():
    y = [Y0 + i * RH for i in range(8)]
    C = B.E.miha.C
    vdev, vext = f'=!{EXTF}', f'={EXTF}'
    loc_items = 'SortByColumns(ForAll(Filter(colIncLoc, !Hors) As l, {N: l.N, T: l.Num & " · " & Coalesce(l.Nom, "sans nom")}), "N", SortOrder.Ascending)'
    ch = []
    ch += [{f'{P}_lblEtage': lbl(f'=If({EXTF}, "Abords de " & gNav.Site & " · sans étage ni local", "Étage " & gHydF.BuT & " · ne se change pas dans MIHA")',
                                 X1, y[0] + 22, CW, 40, 11, '=gPal.Encre', Fill='=gPal.Inactif', BorderColor='=gPal.Trait', BorderThickness='=1',
                                 PaddingLeft='=10', Wrap='=false')},
           {f'{P}_lblFam': lbl(f'="Famille : " & gHydS.Type', X1, y[0], CW, 20, 10, '=gPal.Encre', Wrap='=false', PaddingLeft='=0')}]
    ch += etiq('Local', 'Local', X2, y[0], CW, True, vis=vdev)
    ch += [{f'{P}_ddLoc': C('Classic/DropDown@2.3.1', {
        'Items': '=' + loc_items, 'Value': '="T"', 'Default': f'=LookUp({loc_items}, N = gHydS.Local).T', 'X': f'={X2}', 'Y': f'={y[0] + 22}',
        'Width': f'={CW}', 'Height': '=40', 'Font': B.E.miha.FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton',
        'BorderThickness': '=1', 'ChevronBackground': '=gPal.Fond', 'ChevronFill': '=gPal.Encre2', 'SelectionFill': '=gPal.Actif', 'SelectionColor': '=gPal.Encre',
        'HoverFill': '=gPal.Survol', 'PressedFill': '=gPal.Actif', 'DisplayMode': DM, 'DisabledFill': '=gPal.Inactif', 'DisabledColor': '=gPal.Encre',
        'OnChange': f'=Set(gHydS, Patch(gHydS, {{Local: Self.Selected.N}}))', 'AccessibleLabel': '="Local"', 'Visible': vdev})}]
    ch += saisie_txt('Installation', 'Emplacement', X2, y[0], CW, vis=vext, req=True)
    ch += saisie_txt('Code', 'Code', X1, y[1], CW)
    ch[-2][f'{P}_lblECode']['Properties']['Text'] = f'="Code · obligatoire" & If(!{AJOUT} && gHydS0.Code & "" <> gHydS.Code & "", "   ■ modifié", "")'
    note = (f'=If({AJOUT}, "Proposé : " & {PROPOSE} & If({PROPOSE} = gHydS.Code, If({EXTF}, " (numéro suivant du site).", " (numéro suivant du local)."), "."), '
            f'gHydS.Code & "" = gHydS0.Code & "", "Code de la fiche ; il ne change que si vous le changez.", "Code changé (avant : " & gHydS0.Code & ").")')
    ch += [{f'{P}_lblNoteCode': txt(note, X2, y[1] + 22, CW - 150, 40, 10, '=gPal.Encre2')},
           B.lien(f'{P}_lblReprendre', '="Reprendre le code proposé"', X2 + CW - 146, y[1] + 24, 146,
                  f'=Set(gHydS, Patch(gHydS, {{Code: {PROPOSE}}})); Reset({P}_txtCode)', f'="Remplacer le code par " & {PROPOSE}',
                  f'={SAISIE} && {PROPOSE} <> gHydS.Code && !IsBlank({PROPOSE}) && ({AJOUT} || (!{EXTF} && (gHydS.Local <> gHydS0.Local || '
                  f'IfError(Value({SEG(4)}, "en-US"), -1) <> gHydS.Local)))')]
    pos = [(X1, y[2]), (X2, y[2]), (X1, y[3]), (X2, y[3]), (X1, y[4]), (X2, y[4])]
    for (k, t, fac, o, ext), (x, yy) in zip(CHOIX, pos):
        ch += choix(k, t, x, yy, fac, o, vext if ext else None)
    ch += saisie_txt('Controle', TEXTES[0][1], X1, y[5], CW)
    ch += saisie_txt('Peremption', TEXTES[1][1], X2, y[5], CW)
    ch += saisie_txt('Commentaire', 'Commentaire', X1, y[6], 800, 60, True)
    for c in ch:
        if f'{P}_txtCode' in c:
            c[f'{P}_txtCode']['Properties']['Default'] = '=gHydS.Code'
    return ch


def colonne():
    px, py, pw = 904, 140, 446
    titre = (f'=If(gHydF.Etape = "ecriture", "Écriture…", {AJOUT} && gHydF.Etape = "relire", "Relire avant d\'ajouter", {AJOUT}, "Ce qui sera écrit", '
             f'gHydF.Etape = "relire", "Relire avant d\'écrire", "Ce qui changera · " & {NCHG})')
    sous = (f'=If(gHydF.Etape = "saisie", If({AJOUT}, If({EXTF}, "Abords de " & gNav.Site, "Étage " & gHydF.BuT) & " · rien n\'est choisi à votre place.", '
            '"Rien n\'est encore écrit."), "La saisie est figée. " & If(' + AJOUT + ', "« Ajouter » relit d\'abord les codes dans la liste : si ce code a été pris, '
            'rien n\'est écrit.", "« Écrire » relit d\'abord la fiche : si elle a été modifiée, rien n\'est écrit et votre saisie est gardée."))')
    lig_tpl = [
        {f'{P}_lblLK': lbl('=ThisItem.K', 0, 0, 120, 30, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblLB': lbl(f'=If({AJOUT}, "", Coalesce(ThisItem.A, "non renseigné") & "  →  ") & Coalesce(ThisItem.B, "non renseigné")', 124, 0, 290, 30, 10,
                           '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
    ]
    pts = (f'Ungroup(Table({{L: ForAll({ERREURS} As e, {{T: "À corriger : " & e.T, G: true}})}}, {{L: ForAll({AVERT} As a, {{T: "À relire : " & a.T, G: false}})}}, '
           f'{{L: If({AJOUT} && !IsBlank({VIDES}), Table({{T: "Écrits vides (non renseigné) : " & Lower({VIDES}) & ".", G: false}}), {NCHG} = 0 && !{AJOUT}, '
           'Table({T: "Aucun changement : modifiez un champ à gauche.", G: false}), FirstN(Table({T: "", G: false}), 0))}), L)')
    pt_tpl = [{f'{P}_lblPt': lbl('=ThisItem.T', 0, 0, 414, 52, 10, '=gPal.Encre', '=If(ThisItem.G, FontWeight.Semibold, FontWeight.Normal)',
                                 VerticalAlign='=VerticalAlign.Top', PaddingTop='=4')}]
    n_l = f'CountRows({LIGNES})'
    yg = f'If(IsBlank(gHydF.Err), {py + 78}, {py + 150})'
    hg = f'Min(30 * {n_l}, 240)'
    prim_txt = (f'=If(gHydF.Etape = "ecriture", "Écriture…", gHydF.Etape = "relire", If({AJOUT}, "Ajouter " & gHydS.Code, "Écrire " & {NCHG} & '
                f'If({NCHG} > 1, " changements", " changement")), {NERR} > 0, {NERR} & If({NERR} > 1, " points à corriger", " point à corriger"), '
                f'{AJOUT}, "Relire l\'ajout", {NCHG} = 0, "Aucun changement", "Relire · " & {NCHG} & If({NCHG} > 1, " changements", " changement"))')
    prim_act = f'(gHydF.Etape = "relire" || ({SAISIE} && {NERR} = 0 && ({AJOUT} || {NCHG} > 0)))'
    prim_fx = f'=If(gHydF.Etape = "relire", Select({P}_btnEcrire), {RELIRE[1:]})'
    sec_txt = '=If(gHydF.Etape = "relire", "Revenir à la saisie", "Annuler")'
    sec_fx = (f'=If(gHydF.Etape = "relire", Set(gHydF, Patch(gHydF, {{Etape: "saisie"}})), Set(gHydF, Patch(gHydF, {{Etape: "saisie", Err: ""}})); {QUITTER})')
    return [
        {f'{P}_rectCol': rect(px, py, pw, 578, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblColT': lbl(titre, px + 16, py + 12, 414, 32, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite')},
        {f'{P}_lblColS': txt(sous, px + 16, py + 44, 414, 34, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblErr': lbl('=gHydF.Err', px + 16, py + 80, 414, 64, 10, '=gPal.Encre', '=FontWeight.Semibold', BorderColor='=gPal.Encre', BorderThickness='=2',
                            PaddingLeft='=10', PaddingRight='=10', VerticalAlign='=VerticalAlign.Middle', Visible='=!IsBlank(gHydF.Err)', Live='=Live.Assertive',
                            Role='=TextRole.Default')},
        B.B23.gal(f'{P}_galL', '=' + LIGNES, px + 16, yg, 414, hg, 30, lig_tpl, AccessibleLabel=f'=If({AJOUT}, "Ce qui sera écrit", "Ce qui changera")',
                  ShowScrollbar='=true'),
        B.B23.gal(f'{P}_galPt', '=' + pts, px + 16, f'{P}_galL.Y + {P}_galL.Height + 8', 414, f'Min(52 * CountRows({pts}), {py} + 516 - {P}_galL.Y - {P}_galL.Height)',
                  52, pt_tpl, AccessibleLabel='="À corriger et à relire"', ShowScrollbar='=true'),
        B.lien(f'{P}_lblPrim', prim_txt, px + 16, py + 526, 250, prim_fx, '=Self.Text', '=true', prim=True, actif=prim_act),
        B.lien(f'{P}_lblSec', sec_txt, px + 274, py + 526, 156, sec_fx, '=Self.Text', '=gHydF.Etape <> "ecriture"'),
        {f'{P}_btnEcrire': bouton(px, py, 1, 1, f'=If({AJOUT}, {AJOUTER[1:]}, {ECRIRE[1:]})', '="Écrire"', Visible='=false')},
    ]


def fiche():
    titre = B.titre(P, f'=If({AJOUT}, If({EXTF}, "Ajouter un hydrant extérieur", "Ajouter un dévidoir"), "Modifier " & gHydS0.Code)',
                    f'=If({EXTF}, gNav.Site & " · abords du site · sans étage ni local", Lower(gHydS.Type) & " · local " & Text(Coalesce(gHydS.Local, 0), "000") & '
                    '" · étage " & gHydF.BuT)',
                    f'=IcoSvg(If({EXTF}, "borne", "hydrant"), gPal.HxEncre, false)')
    fait = f'=If({AJOUT}, "Nouvelle fiche dans Helora - Hydrants", "Fiche " & gHydS0.Code & " · dernière modification le " & IncHeure(gHydF.Lu))'
    tech = f'=If({AJOUT}, "rien n\'est choisi à votre place", "MIHA la relit juste avant d\'écrire · photo à changer dans SharePoint")'
    bande = B.bande(P, fait, tech, '!IsBlank(gHydF.Err)')
    for c in bande:
        if f'{P}_lblLecture' in c:
            c[f'{P}_lblLecture']['Properties']['Text'] = '="Compte désigné : modification et ajout"'
        if f'{P}_imgLecture' in c:
            c[f'{P}_imgLecture']['Properties']['Image'] = '=IcoSvg("hydrant", gPal.HxEncre, false)'
    garde = [{f'{P}_lblGarde': lbl('="Ce compte n\'est pas désigné pour modifier les hydrants. Revenez à l\'étage ou aux abords."', 72, 150, 1000, 40, 11,
                                   '=gPal.Encre', Visible='=!gIncEcrit', OnSelect=f'={QUITTER}', TabIndex='=0')}]
    form = formulaire()
    for c in form:
        for nom, ctl in c.items():
            v = ctl['Properties'].get('Visible')
            ctl['Properties']['Visible'] = '=gIncEcrit' if not v else f'=gIncEcrit && ({v[1:]})'
    col = colonne()
    for c in col:
        for nom, ctl in c.items():
            if nom.startswith(f'{P}_btn'):
                continue
            v = ctl['Properties'].get('Visible')
            ctl['Properties']['Visible'] = '=gIncEcrit' if not v else f'=gIncEcrit && ({v[1:]})'
    corps = bande + titre + garde + form + col
    fil = [B.FIL_INC, ('"Hydrants"', '=Set(gIncCouche, "hyd"); Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           B.FIL_POLE, B.FIL_SITE,
           ('If(gHydS.Type = "Hydrant extérieur", "Abords", gInc.Bloc & "/" & gInc.Etage)',
            f'=Set(gHydF, Patch(gHydF, {{Etape: "saisie", Err: ""}})); {QUITTER}'),
           ('If(gHydF.Mode = "ajout", "Ajout", Last(Split(gHydS0.Code, "/")).Value)', None)]
    prep = (B.DROIT + '; ' + '; '.join(f'Reset({P}_txt{k})' for k in TXTS) + f'; Reset({P}_ddLoc)')
    return B.ecran('Scr_HydFiche', P, corps, fil, prep, 'true')
