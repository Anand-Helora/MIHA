"""MIHA, Sécurité incendie, lot INC-2 : modifier et ajouter un extincteur (Scr_IncFiche, préfixe inf_).

Demande d'Anand du 13/12/2026 (19 h 29, réponses 19 h 55, 20 h 46, 20 h 48, 21 h 32) ; arbitrage rounds/INC/TR5/DECISIONS_TR5.md ;
maquette maquette/inc/gen_inc6.py (planches P6_*). Accès : liste « Helora - Accès applis » (ex Melina-Roles), une ligne par adresse :
Application contient « MIHA », Droit « Écriture », Module contient « Extincteurs », Active.
Écriture dans « Helora - Extincteurs » seulement, en deux temps (Relire puis Écrire ou Ajouter) ; juste avant d'écrire, la fiche est
relue : si « Modifié » a changé, rien n'est écrit (modification) ; si le code est pris, rien n'est écrit (ajout).
Écart à la décision 9, noté : Power Fx ne sait pas composer un Patch aux seules colonnes changées ; toutes les colonnes de la saisie
sont écrites, avec les valeurs relues juste avant pour celles qui n'ont pas changé (même résultat dans la liste). Photos et équipement
patrimonial ne sont jamais dans l'enregistrement écrit.
Limite de ce lot : l'étage de la fiche ne se change pas dans MIHA (local dans le même étage seulement).
Syntaxe des formules : en-US, comme inc_b."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'B'))
import inc_b as B  # noqa: E402
from inc_b import lbl, img, rect, txt, bouton, ico, lien, fx, E  # noqa: E402

P = 'ifi'
SRC = "'Helora - Extincteurs'"
ACCES = "'Helora - Accès applis'"
X1, X2, CW = 72, 480, 392
Y0, RH = 140, 72
AJOUT = '(gIncF.Mode = "ajout")'
SAISIE = '(gIncF.Etape = "saisie")'
DM = f'=If({SAISIE}, DisplayMode.Edit, DisplayMode.Disabled)'

# droit d'écrire : calculé une fois par session (Scr_IncEtage, à l'ouverture), faux si la liste ne répond pas
DROIT = (f'If(IsBlank(gIncEcrit), Set(gIncEcrit, IfError(With({{a: LookUp({ACCES}, Title = Lower(User().Email))}}, '
         '!IsBlank(a.ID) && a.Active && "MIHA" in a.Application.Value && a.Droit.Value = "Écriture" && "extincteurs" in Lower(Coalesce(a.Module, ""))), false)))')

# champs de la saisie : clé, libellé, facultatif (« non renseigné » possible), choix
CHOIX = [
    ('Type', 'Type', False, ['Inconnu', 'À vérifier', 'Mousse', 'CO2', 'Poudre']),
    ('Souscat', 'Sous-catégorie', True, ['Standard', '50 Kg', 'Anti-Magnétique', 'Fury']),
    ('Statut', 'Statut encodé', False, ['Ok', 'Nok', 'Disparu']),
    ('Expire', 'Expiré', True, ['Non', 'Oui']),
    ('Etat', 'État physique', True, ['Valide', 'Coup', 'Percuté']),
    ('Benor', 'Benor', True, ['Lisible', 'Illisible', 'Inconnu']),
    ('Cartouche', 'Cartouche', True, ['Lisible', 'Illisible', 'Inconnu']),
]
TEXTES = [('Controle', 'Date du dernier contrôle · jj/mm/aaaa'), ('Installation', 'Date d\'installation · jj/mm/aaaa'),
          ('Peremption', 'Date de péremption · jj/mm/aaaa')]
LIB = {'Code': 'Code', 'Local': 'Local', 'Type': 'Type', 'Souscat': 'Sous-catégorie', 'Statut': 'Statut encodé', 'Expire': 'Expiré',
       'Etat': 'État physique', 'Benor': 'Benor', 'Cartouche': 'Cartouche', 'Controle': 'Dernier contrôle', 'Installation': 'Installation',
       'Peremption': 'Péremption', 'Commentaire': 'Commentaire'}
ORDRE = ['Code', 'Local', 'Type', 'Souscat', 'Statut', 'Expire', 'Etat', 'Benor', 'Cartouche', 'Controle', 'Installation', 'Peremption', 'Commentaire']


def nomloc(n):
    return f'If(Coalesce({n}, 0) = 0, "", Text({n}, "000") & With({{l: LookUp(colIncLoc, N = {n})}}, If(IsBlank(l.Nom), "", " · " & l.Nom)))'


def val(rec, k):
    return nomloc(f'{rec}.Local') if k == 'Local' else f'{rec}.{k}'


CHG = 'Filter(Table(' + ', '.join(f'{{K: "{LIB[k]}", A: {val("gIncS0", k)}, B: {val("gIncS", k)}}}' for k in ORDRE) + '), A & "" <> B & "")'
ECRIT = 'Filter(Table(' + ', '.join(f'{{K: "{LIB[k]}", A: "", B: {val("gIncS", k)}}}' for k in ORDRE) + '), !IsBlank(B))'
VIDES = 'Concat(Filter(Table(' + ', '.join(f'{{K: "{LIB[k]}", B: {val("gIncS", k)}}}' for k in ORDRE) + '), IsBlank(B)), K, ", ")'
LIGNES = f'If({AJOUT}, {ECRIT}, {CHG})'
NCHG = f'CountRows({CHG})'
SEG = lambda i: f'IfError(Index(Split(gIncS.Code, "/"), {i}).Value, "")'

ERREURS = ('Filter(Table('
           '{T: "Code : forme attendue SITE/BLOC/ÉTAGE/LOCAL/EXTINnn", C: !IncCodeOk(gIncS.Code)}, '
           '{T: "Code déjà pris par la fiche " & LookUp(colIncExt, Code = gIncS.Code && Id <> gIncF.Id).Code & " (" & '
           'LookUp(colIncExt, Code = gIncS.Code && Id <> gIncF.Id).Type & ", " & LookUp(colIncExt, Code = gIncS.Code && Id <> gIncF.Id).Motif & ")", '
           'C: !IsBlank(LookUp(colIncExt, Code = gIncS.Code && Id <> gIncF.Id).Id)}, '
           '{T: "Local à choisir", C: Coalesce(gIncS.Local, 0) = 0}, '
           '{T: "Type à choisir", C: IsBlank(gIncS.Type)}, '
           '{T: "Statut encodé à choisir", C: IsBlank(gIncS.Statut)}, '
           # une date déjà en place dans la liste (ex. « 123 », « 2028 ») ne bloque pas : seule une date saisie ou changée est contrôlée
           + ', '.join(f'{{T: "{LIB[k]} : jj/mm/aaaa, date réelle", C: gIncS.{k} & "" <> gIncS0.{k} & "" && !IncDateOk(gIncS.{k})}}' for k, _ in TEXTES)
           + '), C)')
NERR = f'CountRows({ERREURS})'
AVERT = ('Filter(Table('
         '{T: "Ok avec " & Concat(Filter(Table({t: "expiré", c: gIncS.Expire = "Oui"}, {t: "coup", c: gIncS.Etat = "Coup"}, {t: "percuté", c: gIncS.Etat = "Percuté"}, '
         '{t: "Benor illisible", c: gIncS.Benor = "Illisible"}, {t: "cartouche illisible", c: gIncS.Cartouche = "Illisible"}), c), t, ", ") & '
         '" : statut et défaut se contredisent ; MIHA ne corrige rien.", '
         'C: gIncS.Statut = "Ok" && (gIncS.Expire = "Oui" || gIncS.Etat in ["Coup", "Percuté"] || gIncS.Benor = "Illisible" || gIncS.Cartouche = "Illisible")}, '
         f'{{T: "Le code porte « " & {SEG(4)} & " », le local choisi est " & Text(Coalesce(gIncS.Local, 0), "000") & ". MIHA ne réécrit pas le code : '
         'gardez-le s\'il est écrit sur l\'appareil, ou reprenez le code proposé.", '
         f'C: Coalesce(gIncS.Local, 0) > 0 && IncCodeOk(gIncS.Code) && IfError(Value({SEG(4)}, "en-US"), -1) <> gIncS.Local}}'
         '), C)')
PROPOSE = 'IncCodePropose(gNav.Site, gInc.Bloc, gInc.Etage, gIncS.Local)'

# enregistrement écrit (noms affichés de la liste, rounds/INC/CODE/COLONNES_EXTINCTEURS.md)
CH = lambda k: f'If(IsBlank(gIncS.{k}), Blank(), {{Value: gIncS.{k}}})'
REC = ('{Title: gIncS.Code, Local: gIncS.Local, ' + f"'Type d''extincteur': {CH('Type')}, 'Sous catégorie': {CH('Souscat')}, Statut: {CH('Statut')}, "
       f"'Expiré?': {CH('Expire')}, 'Etat Physique': {CH('Etat')}, Benor: {CH('Benor')}, Cartouche: {CH('Cartouche')}, "
       "'Date installation': gIncS.Installation, 'Date de péremption': gIncS.Peremption, 'Date dernier contrôle': gIncS.Controle, "
       'Commentaire: gIncS.Commentaire}')
# relu dans la liste (conflit) : devient l'« Avant »
RELU = ("{Code: Trim(src.Title), Local: src.Local, Type: Coalesce(src.'Type d''extincteur'.Value, \"\"), Souscat: Coalesce(src.'Sous catégorie'.Value, \"\"), "
        "Statut: Coalesce(src.Statut.Value, \"\"), Expire: Coalesce(src.'Expiré?'.Value, \"\"), Etat: Coalesce(src.'Etat Physique'.Value, \"\"), "
        "Benor: Coalesce(src.Benor.Value, \"\"), Cartouche: Coalesce(src.Cartouche.Value, \"\"), Installation: Coalesce(src.'Date installation', \"\"), "
        "Peremption: Coalesce(src.'Date de péremption', \"\"), Controle: Coalesce(src.'Date dernier contrôle', \"\"), Commentaire: Coalesce(src.Commentaire, \"\")}")
REFUS = ('Set(gIncF, Patch(gIncF, {Etape: "saisie", Err: "Rien n\'a été écrit : SharePoint a refusé l\'écriture (" & FirstError.Message & '
         '"). Vos saisies sont gardées. Un compte désigné dans MIHA doit aussi avoir le droit de modifier la liste Helora - Extincteurs."}))')
RETOUR = ('IncCharger(); Set(gInc, Patch(gInc, {Fiche: gIncF.Id, Local: gIncS.Local})); Set(gIncRetour, true); '
          'Navigate(Scr_IncEtage, ScreenTransition.None)')
ECRIRE = ('=Set(gIncF, Patch(gIncF, {Etape: "ecriture", Err: ""})); '
          f'IfError(With({{src: LookUp({SRC}, ID = gIncF.Id)}}, '
          'If(IsBlank(src.ID), Set(gIncF, Patch(gIncF, {Etape: "saisie", Err: "Rien n\'a été écrit : la fiche n\'existe plus dans la liste."})), '
          'src.\'Modifié\' <> gIncF.Lu, '
          'Set(gIncF, Patch(gIncF, {Etape: "saisie", Lu: src.\'Modifié\', Err: "Rien n\'a été écrit : la fiche a été modifiée dans la liste pendant votre saisie, le " & '
          'IncHeure(src.\'Modifié\') & " par " & src.\'Modifié par\'.DisplayName & ". La colonne Avant montre la fiche relue ; vos saisies sont gardées."})); '
          f'Set(gIncS0, {RELU}), '
          f'With({{n: {NCHG}}}, Patch({SRC}, src, {REC}); '
          'Set(gMsg, gIncS.Code & " modifiée dans MIHA : " & n & If(n > 1, " changements", " changement") & ", le " & IncHeure(Now()) & '
          '". Chiffres de l\'étage, de la coupe, du pôle et de l\'accueil recalculés."); ' + RETOUR + '))), ' + REFUS + ')')
AJOUTER = ('=Set(gIncF, Patch(gIncF, {Etape: "ecriture", Err: ""})); '
           f'IfError(If(!IsBlank(LookUp({SRC}, Title = gIncS.Code).ID), '
           'Set(gIncF, Patch(gIncF, {Etape: "saisie", Err: "Rien n\'a été écrit : le code " & gIncS.Code & " vient d\'être pris dans la liste. Vos saisies sont gardées."})), '
           f'With({{r: Patch({SRC}, Defaults({SRC}), {REC}, {{BU: {{Id: gIncF.Bu, Value: gIncF.BuT}}}})}}, Set(gIncF, Patch(gIncF, {{Id: r.ID}})); '
           'Set(gMsg, gIncS.Code & " ajoutée dans MIHA le " & IncHeure(Now()) & ". Chiffres de l\'étage, de la coupe, du pôle et de l\'accueil recalculés."); '
           + RETOUR + ')), ' + REFUS + ')')
TXTS = ['Code', 'Controle', 'Installation', 'Peremption', 'Commentaire']
RELIRE = ('=Set(gIncS, Patch(gIncS, {' + ', '.join(f'{k}: Trim({P}_txt{k}.Text)' for k in TXTS) + '})); '
          'Set(gIncF, Patch(gIncF, {Etape: "relire", Err: ""}))')

# ouverture de l'écran, depuis Scr_IncEtage (f : fiche de colIncExt)
OUVRIR_MODIF = ('Set(gMsg, ""); Set(gIncF, {Mode: "modif", Etape: "saisie", Id: f.Id, Lu: f.Modifie, Err: "", Bu: f.BuId, BuT: f.Bu}); '
                'Set(gIncS0, {Code: f.Code, Local: f.Local, Type: Coalesce(f.Type, ""), Souscat: Coalesce(f.Souscat, ""), Statut: Coalesce(f.Statut, ""), '
                'Expire: Coalesce(f.Expire, ""), Etat: Coalesce(f.Etat, ""), Benor: Coalesce(f.Benor, ""), Cartouche: Coalesce(f.Cartouche, ""), '
                'Installation: Coalesce(f.Installation, ""), Peremption: Coalesce(f.Peremption, ""), Controle: Coalesce(f.Controle, ""), '
                'Commentaire: Coalesce(f.Commentaire, "")}); Set(gIncS, gIncS0); Navigate(Scr_IncFiche, ScreenTransition.None)')
OUVRIR_AJOUT = (f'Set(gMsg, ""); With({{b: LookUp(colIncBU, Title = {B.CLE})}}, Set(gIncF, {{Mode: "ajout", Etape: "saisie", Id: 0, Lu: Now(), Err: "", Bu: b.Id, BuT: b.Title}})); '
                'Set(gIncS0, {Code: "", Local: 0, Type: "", Souscat: "", Statut: "", Expire: "", Etat: "", Benor: "", Cartouche: "", Installation: "", '
                'Peremption: "", Controle: "", Commentaire: ""}); '
                'Set(gIncS, Patch(gIncS0, {Local: gInc.Local, Code: IncCodePropose(gNav.Site, gInc.Bloc, gInc.Etage, gInc.Local)})); '
                'Navigate(Scr_IncFiche, ScreenTransition.None)')

FORMULES = [
    '// ======== Sécurité incendie, lot INC-2 : modifier et ajouter un extincteur (rounds/INC/CODE/C/inc_fiche.py)',
    '// Code proposé : SITE/BLOC/ÉTAGE/LOCAL/EXTINnn ; bloc et étage écrits comme les codes déjà présents (sinon la BU, N0x -> 0x, S-x -> -x),',
    '// local au nombre de chiffres des codes de l\'étage (sinon 2), numéro suivant du local (réponse d\'Anand du 13/12/2026, 20 h 46).',
    'IncCodePropose(site: Text, bloc: Text, etage: Text, n: Number): Text = IfError(With({e: Filter(colIncExt, Site = site && Bloc = bloc && Etage = etage), '
    'b: Filter(colIncExt, Site = site && Bloc = bloc)}, With({s2: If(IsEmpty(b), bloc, Index(Split(First(b).Code, "/"), 2).Value), '
    's3: If(IsEmpty(e), If(StartsWith(etage, "N") || StartsWith(etage, "S"), Mid(etage, 2), etage), Index(Split(First(e).Code, "/"), 3).Value), '
    'nd: If(IsEmpty(e), 2, Len(Index(Split(First(e).Code, "/"), 4).Value))}, With({p: site & "/" & s2 & "/" & s3 & "/" & Text(n, Left("0000", nd)) & "/"}, '
    'p & "EXTIN" & Text(1 + Coalesce(Max(Filter(colIncExt, StartsWith(Code, p)), IfError(Value(Mid(Last(Split(Code, "/")).Value, 6), "en-US"), 0)), 0), "00")))), "");',
    'IncCodeOk(t: Text): Boolean = IsMatch(t, "[A-Z]+/[A-Za-z.]+/-?[0-9]+[a-z]?/[0-9]+/EXTIN[0-9]{2,}");',
    '// Date au jour près (réponse d\'Anand, 20 h 46) : vide permis ; 31/02 refusé (la date relue doit s\'écrire pareil)',
    'IncDateOk(t: Text): Boolean = IsBlank(t) || (IsMatch(t, "[0-9]{2}/[0-9]{2}/[0-9]{4}") && IfError(Text(Date(Value(Right(t, 4), "en-US"), '
    'Value(Mid(t, 4, 2), "en-US"), Value(Left(t, 2), "en-US")), "dd/mm/yyyy") = t, false));',
]


def formules(en):
    assert 'IncCodePropose(' not in en
    return en.rstrip('\n') + '\n\n' + '\n'.join(FORMULES) + '\n'


# ---------------------------------------------------------------- formulaire
def etiq(k, texte, x, y, w, req=False, fac=False):
    """Libellé d'un champ : nom, « obligatoire », marque « modifié » (modification) ; à droite, « non renseigné » pour un choix vide."""
    mod = f'If(!{AJOUT} && {val("gIncS0", k)} & "" <> {val("gIncS", k)} & "", "   ■ modifié", "")' if k in LIB else '""'
    vd = f' & If(IsBlank(gIncS.{k}), " · non renseigné", "")' if fac else ''
    return [{f'{P}_lblE{k}': lbl(f'="{texte}" & {"\" · obligatoire\"" if req else "\"\""}{vd} & {mod}', x, y, w, 20, 10, '=gPal.Encre', Wrap='=false', PaddingLeft='=0')}]


def choix(k, texte, x, y, fac, opts):
    n = len(opts)
    bw = (CW - (n - 1) * 4) // n
    items = '=Table(' + ', '.join(f'{{V: {fx(o)}}}' for o in opts) + ')'
    sel = f'gIncS.{k} = ThisItem.V'
    clic = (f'=Set(gIncS, Patch(gIncS, {{{k}: If({sel} && {"true" if fac else "false"}, "", ThisItem.V)}}))')
    tpl = [{f'{P}_lblC{k}': lbl('=ThisItem.V', 0, 0, bw, 40, 10, '=gPal.Encre', f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center',
                                Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Bouton)',
                                BorderThickness=f'=If({sel}, 2, 1)', OnSelect=clic, TabIndex='=0', HoverFill=B.SV, PressedFill=B.AP, DisplayMode=DM,
                                DisabledColor='=gPal.Encre', DisabledFill=f'=If({sel}, gPal.Actif, gPal.Inactif)', DisabledBorderColor='=gPal.Trait',
                                Wrap='=true', PaddingLeft='=2', PaddingRight='=2',
                                Tooltip=f'="{texte} : " & ThisItem.V & If({sel}, If({"true" if fac else "false"}, " (choisi ; cliquer de nouveau pour effacer)", " (choisi)"), "")')}]
    return etiq(k, texte, x, y, CW, not fac, fac) + [
        B.B23.gal(f'{P}_gal{k}', items, x, y + 22, CW, 40, bw + 4, tpl, horiz=True, AccessibleLabel=f'="{texte}"', ShowScrollbar='=false')]


def saisie_txt(k, texte, x, y, w, h=40, multi=False):
    C = B.E.miha.C
    props = {'X': f'={x}', 'Y': f'={y + 22}', 'Width': f'={w}', 'Height': f'={h}', 'Default': f'=gIncS0.{k}', 'HintText': '="non renseigné"',
             'Font': B.E.miha.FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
             'HoverBorderColor': '=gPal.Encre2', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=10',
             'DisplayMode': DM, 'DisabledFill': '=gPal.Inactif', 'DisabledColor': '=gPal.Encre', 'DisabledBorderColor': '=gPal.Trait',
             'OnChange': f'=Set(gIncS, Patch(gIncS, {{{k}: Trim(Self.Text)}}))', 'AccessibleLabel': f'="{texte}"'}
    if multi:
        props['Mode'] = '=TextMode.MultiLine'
    return etiq(k, texte, x, y, w) + [{f'{P}_txt{k}': C('Classic/TextInput@2.3.2', props)}]


def formulaire():
    y = [Y0 + i * RH for i in range(8)]
    C = B.E.miha.C
    loc_items = 'SortByColumns(ForAll(Filter(colIncLoc, !Hors) As l, {N: l.N, T: l.Num & " · " & Coalesce(l.Nom, "sans nom")}), "N", SortOrder.Ascending)'
    ch = []
    ch += [{f'{P}_lblEtage': lbl(f'="Étage " & gIncF.BuT & " · ne se change pas dans MIHA"', X1, y[0] + 22, CW, 40, 11, '=gPal.Encre', Fill='=gPal.Inactif',
                                 BorderColor='=gPal.Trait', BorderThickness='=1', PaddingLeft='=10', Wrap='=false')}]
    ch += etiq('Local', 'Local', X2, y[0], CW, True)
    ch += [{f'{P}_ddLoc': C('Classic/DropDown@2.3.1', {
        'Items': '=' + loc_items, 'Value': '="T"', 'Default': f'=LookUp({loc_items}, N = gIncS.Local).T', 'X': f'={X2}', 'Y': f'={y[0] + 22}',
        'Width': f'={CW}', 'Height': '=40', 'Font': B.E.miha.FONT, 'Size': '=11', 'Fill': '=gPal.Fond', 'Color': '=gPal.Encre', 'BorderColor': '=gPal.Bouton',
        'BorderThickness': '=1', 'ChevronBackground': '=gPal.Fond', 'ChevronFill': '=gPal.Encre2', 'SelectionFill': '=gPal.Actif', 'SelectionColor': '=gPal.Encre',
        'HoverFill': '=gPal.Survol', 'PressedFill': '=gPal.Actif', 'DisplayMode': DM, 'DisabledFill': '=gPal.Inactif', 'DisabledColor': '=gPal.Encre',
        'OnChange': f'=Set(gIncS, Patch(gIncS, {{Local: Self.Selected.N}}))', 'AccessibleLabel': '="Local"'})}]
    ch += saisie_txt('Code', 'Code', X1, y[1], CW)
    ch[-2][f'{P}_lblECode']['Properties']['Text'] = f'="Code · obligatoire" & If(!{AJOUT} && gIncS0.Code & "" <> gIncS.Code & "", "   ■ modifié", "")'
    note = (f'=If({AJOUT}, "Proposé : " & {PROPOSE} & If({PROPOSE} = gIncS.Code, " (numéro suivant du local).", "."), '
            f'gIncS.Code & "" = gIncS0.Code & "", "Code de la fiche ; il ne change que si vous le changez.", "Code changé (avant : " & gIncS0.Code & ").")')
    ch += [{f'{P}_lblNoteCode': txt(note, X2, y[1] + 22, CW - 150, 40, 10, '=gPal.Encre2')},
           B.lien(f'{P}_lblReprendre', '="Reprendre le code proposé"', X2 + CW - 146, y[1] + 24, 146,
                  f'=Set(gIncS, Patch(gIncS, {{Code: {PROPOSE}}})); Reset({P}_txtCode)', f'="Remplacer le code par " & {PROPOSE}',
                  f'={SAISIE} && {PROPOSE} <> gIncS.Code && !IsBlank({PROPOSE}) && ({AJOUT} || gIncS.Local <> gIncS0.Local || '
                  f'IfError(Value({SEG(4)}, "en-US"), -1) <> gIncS.Local)')]
    pos = [(X1, y[2]), (X2, y[2]), (X1, y[3]), (X2, y[3]), (X1, y[4]), (X2, y[4]), (X1, y[5])]
    for (k, t, fac, o), (x, yy) in zip(CHOIX, pos):
        ch += choix(k, t, x, yy, fac, o)
    ch += saisie_txt('Controle', TEXTES[0][1], X2, y[5], CW)
    ch += saisie_txt('Installation', TEXTES[1][1], X1, y[6], CW)
    ch += saisie_txt('Peremption', TEXTES[2][1], X2, y[6], CW)
    ch += saisie_txt('Commentaire', 'Commentaire', X1, y[7], 800, 60, True)
    # Default lié à gIncS (et non gIncS0) pour le code : « Reprendre le code proposé » le change
    for c in ch:
        if f'{P}_txtCode' in c:
            c[f'{P}_txtCode']['Properties']['Default'] = '=gIncS.Code'
    return ch


def colonne():
    px, py, pw = 904, 140, 446
    titre = (f'=If(gIncF.Etape = "ecriture", "Écriture…", {AJOUT} && gIncF.Etape = "relire", "Relire avant d\'ajouter", {AJOUT}, "Ce qui sera écrit", '
             f'gIncF.Etape = "relire", "Relire avant d\'écrire", "Ce qui changera · " & {NCHG})')
    sous = (f'=If(gIncF.Etape = "saisie", If({AJOUT}, "Étage " & gIncF.BuT & " · rien n\'est choisi à votre place.", "Rien n\'est encore écrit."), '
            '"La saisie est figée. " & If(' + AJOUT + ', "« Ajouter » relit d\'abord les codes dans la liste : si ce code a été pris, rien n\'est écrit.", '
            '"« Écrire » relit d\'abord la fiche : si elle a été modifiée, rien n\'est écrit et votre saisie est gardée."))')
    lig_tpl = [
        {f'{P}_lblLK': lbl('=ThisItem.K', 0, 0, 120, 30, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblLB': lbl(f'=If({AJOUT}, "", Coalesce(ThisItem.A, "non renseigné") & "  →  ") & Coalesce(ThisItem.B, "non renseigné")', 124, 0, 290, 30, 10,
                           '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
    ]
    pts = (f'Ungroup(Table({{L: ForAll({ERREURS} As e, {{T: "À corriger : " & e.T, G: true}})}}, {{L: ForAll({AVERT} As a, {{T: "À relire : " & a.T, G: false}})}}, '
           f'{{L: If({AJOUT} && !IsBlank({VIDES}), Table({{T: "Écrits vides (non renseigné) : " & Lower({VIDES}) & ".", G: false}}), {NCHG} = 0 && !{AJOUT}, '
           'Table({T: "Aucun changement : modifiez un champ à gauche.", G: false}), FirstN(Table({T: "", G: false}), 0))}), L)')
    pt_tpl = [
        {f'{P}_lblPt': lbl('=ThisItem.T', 0, 0, 414, 52, 10, '=gPal.Encre', '=If(ThisItem.G, FontWeight.Semibold, FontWeight.Normal)', VerticalAlign='=VerticalAlign.Top',
                           PaddingTop='=4')},
    ]
    n_l = f'CountRows({LIGNES})'
    yg = f'If(IsBlank(gIncF.Err), {py + 78}, {py + 150})'
    hg = f'Min(30 * {n_l}, 240)'
    prim_txt = (f'=If(gIncF.Etape = "ecriture", "Écriture…", gIncF.Etape = "relire", If({AJOUT}, "Ajouter " & gIncS.Code, "Écrire " & {NCHG} & '
                f'If({NCHG} > 1, " changements", " changement")), {NERR} > 0, {NERR} & If({NERR} > 1, " points à corriger", " point à corriger"), '
                f'{AJOUT}, "Relire l\'ajout", {NCHG} = 0, "Aucun changement", "Relire · " & {NCHG} & If({NCHG} > 1, " changements", " changement"))')
    prim_act = f'(gIncF.Etape = "relire" || ({SAISIE} && {NERR} = 0 && ({AJOUT} || {NCHG} > 0)))'
    prim_fx = f'=If(gIncF.Etape = "relire", Select({P}_btnEcrire), {RELIRE[1:]})'
    sec_txt = '=If(gIncF.Etape = "relire", "Revenir à la saisie", "Annuler")'
    sec_fx = (f'=If(gIncF.Etape = "relire", Set(gIncF, Patch(gIncF, {{Etape: "saisie"}})), Set(gIncF, Patch(gIncF, {{Etape: "saisie", Err: ""}})); '
              'Set(gIncRetour, true); Navigate(Scr_IncEtage, ScreenTransition.None))')
    return [
        {f'{P}_rectCol': rect(px, py, pw, 578, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblColT': lbl(titre, px + 16, py + 12, 414, 32, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite')},
        {f'{P}_lblColS': txt(sous, px + 16, py + 44, 414, 34, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblErr': lbl('=gIncF.Err', px + 16, py + 80, 414, 64, 10, '=gPal.Encre', '=FontWeight.Semibold', BorderColor='=gPal.Encre', BorderThickness='=2',
                            PaddingLeft='=10', PaddingRight='=10', VerticalAlign='=VerticalAlign.Middle', Visible='=!IsBlank(gIncF.Err)', Live='=Live.Assertive',
                            Role='=TextRole.Default')},
        B.B23.gal(f'{P}_galL', '=' + LIGNES, px + 16, yg, 414, hg, 30, lig_tpl, AccessibleLabel=f'=If({AJOUT}, "Ce qui sera écrit", "Ce qui changera")',
                  ShowScrollbar='=true'),
        B.B23.gal(f'{P}_galPt', '=' + pts, px + 16, f'{P}_galL.Y + {P}_galL.Height + 8', 414, f'Min(52 * CountRows({pts}), {py} + 516 - {P}_galL.Y - {P}_galL.Height)',
                  52, pt_tpl, AccessibleLabel='="À corriger et à relire"', ShowScrollbar='=true'),
        B.lien(f'{P}_lblPrim', prim_txt, px + 16, py + 526, 250, prim_fx, '=Self.Text', '=true', prim=True, actif=prim_act),
        B.lien(f'{P}_lblSec', sec_txt, px + 274, py + 526, 156, sec_fx, '=Self.Text', f'=gIncF.Etape <> "ecriture"'),
        # déclencheurs (Select) : écrire une modification, ajouter une fiche
        {f'{P}_btnEcrire': bouton(px, py, 1, 1, f'=If({AJOUT}, {AJOUTER[1:]}, {ECRIRE[1:]})', '="Écrire"', Visible='=false')},
    ]


def fiche():
    titre = B.titre(P, f'=If({AJOUT}, "Ajouter un extincteur", "Modifier " & gIncS0.Code)',
                    f'=If({AJOUT}, gIncF.BuT & " · local " & Text(Coalesce(gIncS.Local, 0), "000"), gIncS0.Type & " · local " & Text(gIncS0.Local, "000") & " · étage " & gIncF.BuT)',
                    '=IcoSvg("extincteur", gPal.HxEncre, false)')
    fait = (f'=If({AJOUT}, "Nouvelle fiche dans Helora - Extincteurs", "Fiche " & gIncS0.Code & " · dernière modification le " & IncHeure(gIncF.Lu))')
    tech = f'=If({AJOUT}, "rien n\'est choisi à votre place", "MIHA la relit juste avant d\'écrire · photos à changer dans SharePoint")'
    bande = B.bande(P, fait, tech, '!IsBlank(gIncF.Err)')
    for c in bande:
        if f'{P}_lblLecture' in c:
            c[f'{P}_lblLecture']['Properties']['Text'] = '="Compte désigné : modification et ajout"'
        if f'{P}_imgLecture' in c:
            c[f'{P}_imgLecture']['Properties']['Image'] = '=' + ico('extincteur', 'gPal.HxEncre')
    garde = [{f'{P}_lblGarde': lbl('="Ce compte n\'est pas désigné pour modifier les extincteurs. Revenez à l\'étage."', 72, 150, 1000, 40, 11, '=gPal.Encre',
                                   Visible='=!gIncEcrit', OnSelect='=Set(gIncRetour, true); Navigate(Scr_IncEtage, ScreenTransition.None)', TabIndex='=0')}]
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
    fil = [B.FIL_INC, B.FIL_EXT, B.FIL_POLE, B.FIL_SITE,
           ('gInc.Bloc & "/" & gInc.Etage', '=Set(gIncF, Patch(gIncF, {Etape: "saisie", Err: ""})); Set(gIncRetour, true); Navigate(Scr_IncEtage, ScreenTransition.None)'),
           ('If(gIncF.Mode = "ajout", "Ajout", Last(Split(gIncS0.Code, "/")).Value)', None)]
    prep = (DROIT + '; ' + '; '.join(f'Reset({P}_txt{k})' for k in TXTS) + f'; Reset({P}_ddLoc)')
    return B.ecran('Scr_IncFiche', P, corps, fil, prep, 'true')


ECRANS = {'Scr_IncFiche': fiche}


if __name__ == '__main__':
    out = os.path.join(ICI, 'sortie')
    os.makedirs(out, exist_ok=True)
    for nom, f in ECRANS.items():
        y = E.bloc(f())
        open(os.path.join(out, nom + '.yaml'), 'w', encoding='utf-8').write(y)
        print(nom, y.count('Control:'), 'contrôles', len(y), 'caractères')
