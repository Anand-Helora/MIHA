"""MIHA, T13, table A : fiche du local en formulaire (Scr_Local), écran Influences externes (Scr_Influences),
écran de relecture partagé (Scr_Relire).

Extension de tools/miha_t12.py, importé en lecture seule. N'écrit que dans rounds/T13/A/yaml/.
Les fonctions scr_local(), scr_influences(), scr_relire() et les chaînes FORMULES_T13 se collent telles quelles
dans le générateur. Usage : python3 rounds/T13/A/a_t13.py  (YAML, comptes de contrôles, équilibre des formules)."""
import os, sys, re
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/tools')
import miha_t12 as T
from miha_t12 import (C, fx_str, lbl, img, rect, bouton, emit_screen, statut, W, H, FONT, METIER, POLE_NOM, SITE_NOM,
                      entete, rail, dialogue, ecran_vis, carte_plan, charge_etage, CLE_ETAGE, PRISME_LIRE, PLAN, SECU)
from fxcheck import check

# ---------------------------------------------------------------- icônes deux couleurs (trait + un détail chaud), grille 24
# Table à part d'Emblemes : Emblemes nourrit aussi les nœuds de la garde (une ligne de plus y ajouterait un nœud).
ICONES2C = [
    ('r_identite', 'Identité',
     'M3.5 6.5h17v11h-17zM8.5 12a1.75 1.75 0 1 0 0-3.5 1.75 1.75 0 0 0 0 3.5zM5.75 15.5c.45-1.4 1.5-2.2 2.75-2.2s2.3.8 2.75 2.2M13.5 13.5h3.5',
     'M13.5 10.5h4.5'),
    ('r_dimensions', 'Dimensions', 'M4 9h11v11H4z', 'M4 5h11M4 3.5v3M15 3.5v3M19 9v11M17.5 9h3M17.5 20h3'),
    ('r_usage', 'Usage', 'M3 6.5V19M3 15.5h18V19M10.5 15.5V11H18a3 3 0 0 1 3 3v1.5',
     'M6.75 13a1.75 1.75 0 1 0 0-3.5 1.75 1.75 0 0 0 0 3.5z'),
    ('r_technique', 'Technique', 'M3 8.5h10a2.5 2.5 0 1 0-2.5-2.5M3 12.5h15a2.5 2.5 0 1 1-2.5 2.5', 'M3 16.5h5.5a2 2 0 1 1-2 2'),
    ('r_securite', 'Sécurité', 'M12 3.5l7.5 2.75v5.5c0 4.6-3.2 7.6-7.5 8.75-4.3-1.15-7.5-4.15-7.5-8.75v-5.5z', 'M12 8.5V13M12 16v.5'),
    ('r_projet', 'Projet', 'M4 4.5h16v15H4zM4 8.5h16M7 12h6', 'M10 15.5h7'),
    ('influences', 'Influences externes',
     'M10 10h10v10H10zM6 3.5c1.4 1.8 2.25 3 2.25 4a2.25 2.25 0 0 1-4.5 0c0-1 .85-2.2 2.25-4z', 'M3.5 15H8M6 12.5 8.5 15 6 17.5'),
    ('x_elements', 'Éléments', 'M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5', 'M14.5 15.75l3.5-2'),
    ('cadenas', 'Figé', 'M7.5 11V8.5a4.5 4.5 0 0 1 9 0V11M5.5 11h13v9.5h-13z', 'M12 14.5V17'),
]

FORMULES_T13 = [
    'Icones2C = Table(\n  ' + ',\n  '.join('{k: %s, d: %s, a: %s}' % (fx_str(k), fx_str(d), fx_str(a)) for k, t, d, a in ICONES2C) + '\n);',
    'Ico2C(cle: Text, trait: Text, accent: Text): Text = With({e: LookUp(Icones2C, k = cle)}, "data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke-width=\'1.5\' stroke-linecap=\'round\' stroke-linejoin=\'round\'>" & '
    '"<path d=\'" & e.d & "\' stroke=\'" & trait & "\'/><path d=\'" & e.a & "\' stroke=\'" & accent & "\'/></svg>"));',
    # bascule Oui / Non / vide (36 x 20) : plein = Oui, contour + pastille à gauche = Non, pointillé sans pastille = à compléter
    'BasculeSvg(etat: Text, plein: Text, rond: Text, bord: Text, pastille: Text): Text = "data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 36 20\'>" & Switch(etat, '
    '"Oui", "<rect x=\'1\' y=\'1\' width=\'34\' height=\'18\' rx=\'9\' fill=\'" & plein & "\'/><circle cx=\'26\' cy=\'10\' r=\'6\' fill=\'" & rond & "\'/>", '
    '"Non", "<rect x=\'1.75\' y=\'1.75\' width=\'32.5\' height=\'16.5\' rx=\'8.25\' fill=\'none\' stroke=\'" & bord & "\' stroke-width=\'1.5\'/><circle cx=\'10\' cy=\'10\' r=\'5\' fill=\'" & pastille & "\'/>", '
    '"<rect x=\'1.75\' y=\'1.75\' width=\'32.5\' height=\'16.5\' rx=\'8.25\' fill=\'none\' stroke=\'" & bord & "\' stroke-width=\'1.5\' stroke-dasharray=\'3 3\'/>") & "</svg>");',
    'RadioSvg(on: Boolean, plein: Text, bord: Text): Text = "data:image/svg+xml;utf8," & EncodeUrl('
    '"<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 20 20\' fill=\'none\'><circle cx=\'10\' cy=\'10\' r=\'7.25\' stroke=\'" & If(on, plein, bord) & "\' stroke-width=\'1.5\'/>" & '
    'If(on, "<circle cx=\'10\' cy=\'10\' r=\'3.5\' fill=\'" & plein & "\'/>", "") & "</svg>");',
]

# ---------------------------------------------------------------- fiche : rubriques et champs
# champ : (k, libellé, saisie, stockage, modifiable, colonne HEL-ISE ou formule de lecture, unité)
#   saisie : texte, nombre, choix, ouinon (bascule), fige (cadenas), lecture
#   stockage : texte, nombre, choix (colonne Choix), ouinon (Choix Oui/Non), bool (Oui/Non booléen), txtouinon (texte « Oui »/« Non »), lecture
RUBRIQUES = [
    (1, 'r_identite', 'Identité', [
        ('nom', 'Nom du local', 'texte', 'texte', True, "'Nom local'", ''),
        ('service', 'Service', 'texte', 'texte', True, 'Service', ''),
        ('dep', 'Département', 'texte', 'texte', True, "'Nom du Département'", ''),
        ('existe', 'Existe', 'ouinon', 'txtouinon', True, "'Existe?'", ''),
        ('hap', 'Titre HAP', 'texte', 'texte', True, 'Titre_HAP', ''),
        ('code', 'Code', 'fige', 'lecture', False, 'l.Code', ''),
        ('bu', 'BU · Item_ID', 'fige', 'lecture', False, 'l.BU & If(IsBlank(l.Item_ID), "", " · " & Text(l.Item_ID))', '')]),
    (1, 'r_dimensions', 'Dimensions', [
        ('surface', 'Surface', 'nombre', 'nombre', True, 'Surface', 'm²'),
        ('perim', 'Périmètre', 'nombre', 'nombre', True, 'Périmètre', 'm'),
        ('hsp', 'Hauteur sous plafond', 'nombre', 'nombre', True, "'Hauteur Sous plafond'", 'm')]),
    (2, 'r_usage', 'Usage', [
        ('type', 'Type de local', 'choix', 'choix', True, "'Type de local'", ''),
        ('sol', 'Type de sol', 'choix', 'choix', True, "'Type de Sol'", ''),
        ('nbpers', 'Personnes', 'nombre', 'nombre', True, "'Nombre de personnes?'", ''),
        ('nblit', 'Lits', 'nombre', 'nombre', True, 'NbLit', ''),
        ('nbfaut', 'Fauteuils', 'nombre', 'nombre', True, 'NbFaut', '')]),
    (2, 'r_technique', 'Technique', [
        ('clim', 'Climatisé', 'ouinon', 'ouinon', True, "'Climatisé?'", ''),
        ('extr', 'Extraction', 'ouinon', 'bool', True, 'Extraction', ''),
        ('ge', "Groupe d'extraction", 'texte', 'texte', True, 'Nom_GE', ''),
        ('puls', 'Pulsion', 'ouinon', 'bool', True, 'Pulsion', ''),
        ('gp', 'Groupe de pulsion', 'texte', 'texte', True, 'Nom_GP', '')]),
    (3, 'r_securite', 'Sécurité', [
        ('feu', 'Protection incendie', 'choix', 'choix', True, "'Degré de protection incendie'", 'min'),
        ('elec', 'Protection électrique', 'choix', 'choix', True, "'Degré de protection électrique'", ''),
        ('amiante', 'Amiante', 'ouinon', 'ouinon', True, 'Amiante', ''),
        ('dang', 'Produits dangereux', 'ouinon', 'ouinon', True, "'Produit Dangereux?'", ''),
        ('rx', 'RX', 'ouinon', 'ouinon', True, "'RX?'", ''),
        ('ctrl', "Contrôle d'accès", 'ouinon', 'ouinon', True, "'Contrôlé?'", ''),
        ('surv', 'Intrusion', 'ouinon', 'ouinon', True, "'Surveillé?'", '')]),
    (3, 'r_projet', 'Projet', [
        ('pid', 'Projet · N° FM', 'lecture', 'lecture', False, 'l.Project_Info.Value & If(IsBlank(pr.NumFM), "", " · " & pr.NumFM)', ''),
        ('pstat', 'Statut', 'lecture', 'lecture', False, 'pr.Statut.Value', ''),
        ('pdesc', 'Description', 'lecture', 'lecture', False, 'pr.Description', '')]),
]
NCOL = 3


def colonnes():
    """Cellules par colonne : titre de rubrique, champs, ligne vide entre deux rubriques."""
    cols = {c: [] for c in range(1, NCOL + 1)}
    for c, rk, rt, champs in RUBRIQUES:
        if cols[c]:
            cols[c].append(None)
        cols[c].append(('titre', rk, rt))
        cols[c] += [('champ', rk, ch) for ch in champs]
    return cols


COLS = colonnes()
NLIG = max(len(v) for v in COLS.values())


def _lire(src, col):
    return {'nombre': f'NbFr(l.{col})', 'choix': f'l.{col}.Value', 'ouinon': f'l.{col}.Value',
            'bool': f'If(IsBlank(l.{col}), "", If(l.{col}, "Oui", "Non"))', 'lecture': col}.get(src, f'l.{col}')


def _opts(src, col):
    if src == 'choix':
        return f'";" & Concat(Choices([@\'HEL-ISE\'].{col}), Value, ";")'
    return '""'


def fiche_fx():
    """colFiche : 3 colonnes de NLIG cellules, rangées ligne par ligne (WrapCount 3) ; e = copie de saisie de v."""
    cas = []
    for c, cell in COLS.items():
        for r, x in enumerate(cell, 1):
            if x is None:
                continue
            if x[0] == 'titre':
                rec = f'{{k: {fx_str(x[1])}, lib: {fx_str(x[2])}, rub: {fx_str(x[1])}, typ: "titre", edit: false, v: "", e: "", opts: "", u: ""}}'
            else:
                k, lib, typ, src, edit, col, u = x[2]
                rec = (f'With({{v0: {_lire(src, col)}}}, {{k: {fx_str(k)}, lib: {fx_str(lib)}, rub: {fx_str(x[1])}, typ: {fx_str(typ)}, '
                       f'edit: {"true" if edit else "false"}, v: v0, e: v0, opts: {_opts(src, col)}, u: {fx_str(u)}}})')
            cas.append(f'{c * 100 + r}, {rec}')
    vide = '{k: "", lib: "", rub: "", typ: "vide", edit: false, v: "", e: "", opts: "", u: ""}'
    return ('ClearCollect(colFiche, With({l: LookUp(colLocaux, Title = gCleLocal), pr: gProjet}, ForAll(Sequence(' + str(NLIG * NCOL) + '), '
            f'With({{c: Mod(Value - 1, {NCOL}) + 1, r: RoundUp(Value / {NCOL}, 0)}}, Switch(c * 100 + r, ' + ', '.join(cas) + ', ' + vide + ')))))')


def patch_fx():
    """Champs modifiables : valeur de colDiff si le champ a changé, sinon valeur fraîche (rien ne bouge)."""
    parts = []
    for c, rk, rt, champs in RUBRIQUES:
        for k, lib, typ, src, edit, col, u in champs:
            if not edit:
                continue
            val = {'nombre': 'If(IsBlank(d.Apres), Blank(), Value(Substitute(d.Apres, ",", "."), "en-US"))',
                   'choix': 'If(IsBlank(d.Apres), Blank(), {Value: d.Apres})', 'ouinon': 'If(IsBlank(d.Apres), Blank(), {Value: d.Apres})',
                   'bool': f'If(IsBlank(d.Apres), frais.{col}, d.Apres = "Oui")'}.get(src, 'd.Apres')
            parts.append(f'{col}: With({{d: LookUp(colDiff, k = "{k}")}}, If(IsBlank(d), frais.{col}, {val}))')
    return '{' + ', '.join(parts) + '}'


# ---------------------------------------------------------------- influences : lecture et vue par famille (partagée)
INFL_LIRE = ("If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))); "
             "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))), Clear(colInfl); "
             'Set(gMsg, "Influences externes non lues : réessayez."))')
INFL_AFF = ("ClearCollect(colInflAff, ForAll(Distinct(colRefInfl, CodeFamille) As f, "
            "With({fam: Filter(colRefInfl, CodeFamille = f.Value), i: LookUp(colInfl, CodeInfluence = f.Value && Local.Value = gCleLocal)}, "
            "With({p: First(fam), r: If(IsBlank(i), Blank(), LookUp(colRefInfl, ID = i.InfluenceSelectionnee.Id))}, "
            "{Fam: f.Value, Lib: p.'LibelléFamille', Dom: p.Domaine, ODom: Min(Filter(colRefInfl, Domaine = p.Domaine), Value(OrdreAffichage)), "
            "OFam: Min(fam, Value(OrdreAffichage)), NbVal: CountRows(fam), LigneID: Coalesce(i.ID, 0), RefID: Coalesce(r.ID, 0), "
            "Code: r.CodeComplet, Val: r.'LibelléCourt', Normal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\", Saisi: !IsBlank(r), "
            "eRef: Coalesce(r.ID, 0), eCode: r.CodeComplet, eVal: r.'LibelléCourt', eNormal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\"}))))")
INFL_RESUME = ('With({n: CountIf(colInflAff, Saisi), h: CountIf(colInflAff, Saisi && !Normal), t: CountRows(colInflAff)}, '
               'If(n = 0, t & " familles RGIE, aucune encodée", n & If(n > 1, " familles encodées", " famille encodée") & " sur " & t & '
               'If(h = 0, ", toutes à la valeur normale", ", dont " & h & " hors valeur normale")))')
MOTIFS = '["Correction d\'une erreur", "Relevé sur place", "Mise à jour d\'après plan", "Fin de travaux", "Analyse des influences (RGIE)", "Autre"]'
FIL_LOCAL = [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
             (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
             (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
             ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)')]
FIL_SOUS = [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
            (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
            ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
            ('"Local " & gNav.Local', '=Navigate(Scr_Local, ScreenTransition.None)')]


def btn_retour(P, texte, onselect, disabled='false'):
    largeur = f'LargeurTexte({texte}, 11, false) + 54'
    return [
        {f'{P}_btnRetour': bouton(72, 72, largeur, 40, onselect, f'="Revenir à : " & {texte}', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                  DisplayMode=f'=If({disabled}, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_imgRetour': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblRetour': lbl(f'={texte}', 106, 72, f'LargeurTexte({texte}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')}]


def actions(P, n_chg, modifier, relire, annuler, droit):
    """Bouton principal à droite (Modifier, puis Relire · n changements) et Annuler à sa gauche, en modification."""
    wa = 'If(locEdit, 212, 124)'
    xa = f'1350 - {wa}'
    lab = f'If(locEdit, "Relire · " & {n_chg} & If({n_chg} > 1, " changements", " changement"), "Modifier")'
    return [
        {f'{P}_lblAnnuler': lbl('="Annuler"', 1030, 76, 96, 40, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Center', Visible='=locEdit',
                                OnSelect=annuler, TabIndex='=0', Tooltip='="Annuler la modification : rien n\'est écrit"')},
        {f'{P}_btnAction': bouton(xa, 76, wa, 40, f'=If(locEdit, {relire}, {modifier})',
                                  f'=If(locEdit, {lab} & " : relire avant d\'écrire", "Modifier")',
                                  Fill='=If(locEdit, gPal.AccentTexte, gPal.Transparent)', BorderColor='=If(locEdit, gPal.AccentTexte, gPal.Bouton)',
                                  BorderThickness='=1', DisplayMode=f'=If(If(locEdit, {n_chg} = 0, !({droit})), DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_imgAction': img('=IcoSvg(If(locEdit, "valider", "modifier"), If(locEdit, gPal.HxSurAccent, gPal.HxEncre), false)', f'{xa} + 14', 87, 18, 18)},
        {f'{P}_lblAction': lbl(f'={lab}', f'{xa} + 40', 76, f'{wa} - 48', 40, 11, '=If(locEdit, gPal.SurAccent, gPal.Encre)',
                               '=If(locEdit, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false')},
    ]


# ---------------------------------------------------------------- Scr_Local : formulaire par rubriques, plan, deux boutons
def scr_local():
    P = 'loc'
    LOCAL = 'LookUp(colLocaux, Title = gCleLocal)'
    num = 'Last(Split(ThisItem.Title, "/")).Value'
    hist = ("ClearCollect(colHist, ForAll(colJournal, {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy hh:mm\"), Qui: 'Créé par'.DisplayName, "
            'Quoi: Champ & " : " & Coalesce(Avant, "vide") & " → " & Coalesce(Apres, "vide"), '
            'Pourquoi: Origine & If(IsBlank(Motif), "", " · " & Motif) & If(IsBlank(Demande), "", " · demande " & Demande)})); '
            "Collect(colHist, ForAll(Filter(colHelDet, !StartsWith(ID_Request, \"M\")), {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy\"), Qui: 'Créé par'.DisplayName, "
            "Quoi: \"Nom : \" & Room_Name & \" → \" & Room_Projete & \" · Service : \" & Service_Name & \" → \" & 'Service_Projeté', "
            'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))')
    extra = ('=Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLocalID, LookUp(colLocaux, Title = gCleLocal, ID)); '
             "Set(gProjetID, LookUp(colLocaux, Title = gCleLocal).Project_Info.Id); "
             "Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ID = gProjetID))); "
             "Concurrent(If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))), "
             "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))), Clear(colInfl)), "
             "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)), Clear(colElem)), "
             "IfError(ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)), Clear(colJournal)), "
             "IfError(ClearCollect(colHelDet, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)), Clear(colHelDet))); "
             f'{fiche_fx()}; {INFL_AFF}; {hist}')
    voir = (f'=Set(gCleLocal, CleLocal(gNav)); Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); {PRISME_LIRE}; {PLAN}; '
            f'If(IsBlank(LookUp(colEtagesLus, Cle = {CLE_ETAGE} && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), ' + charge_etage()[1:] + '); ' + extra[1:])
    n_chg = 'CountIf(colFiche, edit && Coalesce(e, "") <> Coalesce(v, ""))'
    secu = '[' + ', '.join(f'"{k}"' for k in SECU) + ']'
    relire = ('Set(gMsg, ""); With({servSite: Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & "/")), Service)}, '
              'ClearCollect(colDiff, ForAll(Filter(colFiche, edit) As f, '
              'With({ap: If(f.typ = "nombre" && !IsBlank(Trim(f.e)), IfError(NbFr(Value(Substitute(Trim(f.e), ",", "."), "en-US")), "#"), Trim(f.e))}, '
              f'{{k: f.k, lib: f.lib, champ: f.lib, Avant: f.v, Apres: ap, secu: f.k in {secu}, LigneID: 0, eRef: 0, '
              f'note: If(f.k in {secu}, "sécurité : précision du motif obligatoire", '
              'f.k = "service" && !IsBlank(ap) && !(ap exactin servSite.Value), "service absent des étages lus de ce site : vérifier l\'écriture", '
              'IsBlank(ap), "le champ sera vidé", "")})))); '
              'RemoveIf(colDiff, Coalesce(Apres, "") = Coalesce(Avant, "")); '
              'If(IsEmpty(colDiff), Set(gMsg, "Aucun changement à écrire."), '
              'CountIf(colDiff, Apres = "#") > 0, Set(gMsg, "Nombre non compris : " & Concat(Filter(colDiff, Apres = "#"), lib, ", ") & ". Exemple : 41,2"), '
              'Set(gRelire, "fiche"); Navigate(Scr_Relire, ScreenTransition.None))')
    droit = "!IsBlank(gLocalID) && DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission)"
    # ----- cellule du formulaire (228 x 42)
    titre = 'ThisItem.typ = "titre"'
    saisie = 'locEdit && ThisItem.edit'
    nf = 'CountIf(colFiche, rub = ThisItem.rub && typ <> "titre")'
    nr = 'CountIf(colFiche, rub = ThisItem.rub && typ <> "titre" && !IsBlank(If(locEdit, e, v)))'
    montre = f'If({saisie} && ThisItem.typ = "ouinon", ThisItem.e, ThisItem.v)'
    fiche_tpl = [
        {f'{P}_rectCarte': rect(4, 0, 'Parent.TemplateWidth - 8', 42, '=gPal.Fond', Visible='=ThisItem.typ <> "vide"')},
        {f'{P}_rectChange': rect(4, 0, 3, 42, '=gPal.Chaud', Visible=f'={saisie} && Coalesce(ThisItem.e, "") <> Coalesce(ThisItem.v, "")')},
        {f'{P}_imgIco': img(f'=If({titre}, Ico2C(ThisItem.rub, If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud), Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2))',
                            f'If({titre}, 16, Parent.TemplateWidth - 28)', f'If({titre}, 9, 4)', f'If({titre}, 22, 12)', f'If({titre}, 22, 12)',
                            Visible=f'={titre} || ThisItem.typ = "fige"', Tooltip='=If(ThisItem.typ = "fige", "Figé : ne se modifie pas dans MIHA", "")')},
        {f'{P}_lblLib': lbl('=ThisItem.lib', f'If({titre}, 46, 16)', f'If({titre}, 0, 3)', f'If({titre}, Parent.TemplateWidth - 124, Parent.TemplateWidth - 44)',
                            f'If({titre}, 38, 16)', f'If({titre}, 11, 9)', f'=If({titre}, gPal.Encre, gPal.Encre2)', f'=If({titre}, FontWeight.Semibold, FontWeight.Normal)',
                            Visible='=ThisItem.typ <> "vide"', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                            Role=f'=If({titre}, TextRole.Heading3, TextRole.Default)')},
        {f'{P}_lblVal': lbl(f'=If({titre}, {nr} & " / " & {nf}, IsBlank({montre}), "à compléter", {montre} & If(IsBlank(ThisItem.u), "", " " & ThisItem.u))',
                            f'If({titre}, Parent.TemplateWidth - 78, {saisie} && ThisItem.typ = "ouinon", 60, 16)', f'If({titre}, 0, 18)',
                            f'If({titre}, 58, Parent.TemplateWidth - 44)', f'If({titre}, 38, 22)', f'If({titre}, 10, 11)',
                            f'=If({titre}, If({nr} = {nf}, gPal.AccentTexte, gPal.Encre2), IsBlank({montre}) || (locEdit && !ThisItem.edit), gPal.Encre2, gPal.Encre)',
                            Italic=f'=!({titre}) && IsBlank({montre})', Align=f'=If({titre}, Align.Right, Align.Left)', Wrap='=false', Tooltip=f'=If({titre}, "", {montre})',
                            Visible=f'=ThisItem.typ <> "vide" && !({saisie} && ThisItem.typ in ["texte", "nombre", "choix"])')},
        {f'{P}_rectPiste': rect(16, 38, 'Parent.TemplateWidth - 40', 2, '=gPal.Trait', Visible=f'={titre}')},
        {f'{P}_rectRempli': rect(16, 38, f'(Parent.TemplateWidth - 40) * {nr} / Max({nf}, 1)', 2, '=gPal.Barre', Visible=f'={titre} && {nr} > 0')},
        {f'{P}_txtVal': C('Classic/TextInput@2.3.2', {
            'X': '=14', 'Y': '=17', 'Width': '=Parent.TemplateWidth - If(ThisItem.typ = "nombre" && !IsBlank(ThisItem.u), 70, 36)', 'Height': '=24', 'Default': '=ThisItem.e',
            'HintText': '="à compléter"', 'Font': FONT, 'Size': '=10', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte',
            'BorderColor': '=If(ThisItem.typ = "nombre" && !IsBlank(Self.Text) && IsError(Value(Substitute(Self.Text, ",", "."), "en-US")), gPal.Danger, gPal.Bouton)',
            'BorderThickness': '=1', 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=6', 'PaddingTop': '=0', 'PaddingBottom': '=0',
            'OnChange': '=Patch(colFiche, ThisItem, {e: Self.Text})', 'Visible': f'={saisie} && ThisItem.typ in ["texte", "nombre"]',
            'AccessibleLabel': '=ThisItem.lib & If(IsBlank(ThisItem.u), "", " en " & ThisItem.u)'})},
        {f'{P}_lblUnite': lbl('=ThisItem.u', 'Parent.TemplateWidth - 52', 17, 32, 24, 10, '=gPal.Encre2', Visible=f'={saisie} && ThisItem.typ = "nombre"')},
        {f'{P}_ddVal': C('Classic/DropDown@2.3.1', {
            'Items': '=Split(ThisItem.opts, ";")', 'Default': '=ThisItem.e', 'X': '=14', 'Y': '=17', 'Width': '=Parent.TemplateWidth - 36', 'Height': '=24',
            'Font': FONT, 'Size': '=10', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'ChevronBackground': '=gPal.Champ', 'ChevronFill': '=gPal.ChampTexte', 'PaddingLeft': '=6', 'PaddingTop': '=0', 'PaddingBottom': '=0',
            'OnChange': '=Patch(colFiche, ThisItem, {e: Self.Selected.Value})', 'Visible': f'={saisie} && ThisItem.typ = "choix"', 'AccessibleLabel': '=ThisItem.lib'})},
        {f'{P}_imgBascule': img('=BasculeSvg(ThisItem.e, gPal.HxAccentTexte, gPal.HxSurAccent, gPal.HxBouton, gPal.HxEncre2)', 16, 19, 36, 20,
                                OnSelect='=Patch(colFiche, ThisItem, {e: Switch(ThisItem.e, "Oui", "Non", "Non", If(ThisItem.k in ["extr", "puls"], "Oui", ""), "Oui")})', TabIndex='=0',
                                AccessibleLabel='=ThisItem.lib & " : " & Coalesce(ThisItem.e, "à compléter") & ". Changer"',
                                Tooltip='=If(ThisItem.k in ["extr", "puls"], "Oui, puis Non", "Oui, puis Non, puis à compléter")', Visible=f'={saisie} && ThisItem.typ = "ouinon"')},
    ]
    liste_tpl = [
        {f'{P}_btnL': bouton(0, 0, 'Parent.TemplateWidth', 32, f'=Set(gNav, Patch(gNav, {{Local: {num}}})); Select({P}_btnExtra)',
                             f'="Local " & {num} & ", " & Coalesce(ThisItem.\'Nom local\', "sans nom") & If(ThisItem.Title = gCleLocal, ", ouvert", "")',
                             DisplayMode='=If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_rectLBarre': rect(0, 0, 3, 32, '=If(ThisItem.Title = gCleLocal, gPal.Chaud, gPal.Transparent)')},
        {f'{P}_lblLNum': lbl(f'={num}', 14, 0, 50, 32, 11, '=If(ThisItem.Title = gCleLocal, gPal.AccentTexte, gPal.Encre)', '=FontWeight.Semibold')},
        {f'{P}_lblLNom': lbl("=ThisItem.'Nom local'", 66, 0, 'Parent.TemplateWidth - 74', 32, 10, '=gPal.Encre2', Wrap='=false')},
    ]
    hist_tpl = [
        {f'{P}_rectHSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblHQuand': lbl('=ThisItem.Quand & " · " & ThisItem.Qui', 12, 4, 'Parent.TemplateWidth - 24', 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblHQuoi': lbl('=ThisItem.Quoi', 12, 22, 'Parent.TemplateWidth - 24', 20, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                              Tooltip='=ThisItem.Quoi')},
        {f'{P}_lblHPourquoi': lbl('=ThisItem.Pourquoi', 12, 42, 'Parent.TemplateWidth - 24', 18, 10, '=gPal.Encre2', Wrap='=false')},
    ]

    def tuile(nom, y, ico, titre_t, texte, couleur, onselect, label):
        return [
            {f'{P}_btnT{nom}': bouton(1032, y, 302, 116, onselect, label, BorderColor='=gPal.Bouton', BorderThickness='=1',
                                      DisplayMode='=If(locEdit || IsBlank(gLocalID), DisplayMode.Disabled, DisplayMode.Edit)')},
            {f'{P}_imgT{nom}': img(f'=Ico2C("{ico}", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)', 1048, y + 18, 28, 28)},
            {f'{P}_lblT{nom}': lbl(f'="{titre_t}"', 1090, y + 14, 200, 26, 13, '=If(locEdit, gPal.Encre2, gPal.Encre)', '=FontWeight.Semibold')},
            {f'{P}_lblN{nom}': lbl(f'={texte}', 1090, y + 42, 220, 60, 11, couleur, VerticalAlign='=VerticalAlign.Top')},
            {f'{P}_imgC{nom}': img('=IcoSvg("suivant", gPal.HxEncre2, false)', 1308, y + 50, 16, 16)},
        ]
    t_infl = f'If(!gInflLu, "Lecture du référentiel…", gInflCle <> gCleLocal && IsBlank(gCharge), "Influences non lues : rouvrez le local", {INFL_RESUME})'
    t_elem = ('If(gElemCle <> gCleLocal && IsBlank(gCharge), "Éléments non lus : rouvrez le local", IsEmpty(colElem), "Aucun élément dans HEL-Element", CountRows(colElem) & If(CountRows(colElem) > 1, " éléments", " élément") & '
              'Char(10) & With({d: CountRows(Distinct(colElem, Discipline))}, d & If(d > 1, " disciplines", " discipline") & " · photos et fiches"))')
    ch = [
        # Lieu et titre ; à droite : Modifier, puis Annuler + Relire
    ] + btn_retour(P, '"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)', 'locEdit') + [
        {f'{P}_lblTitre': lbl(f'=gNav.Local & " · " & With({{l: {LOCAL}}}, If(IsBlank(l) && IsBlank(gCharge), "absent de HEL-ISE", Coalesce(l.\'Nom local\', "sans nom")))', f'{P}_btnRetour.X + {P}_btnRetour.Width + 20', 62,
                              f'1000 - {P}_btnRetour.X - {P}_btnRetour.Width', 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSousT': lbl(f'=gCleLocal & " · " & Coalesce({LOCAL}.Service, "sans service") & With({{s: {LOCAL}.Surface}}, If(IsBlank(s), "", " · " & NbFr(s) & " m²")) & '
                              f'If({LOCAL}.\'Existe?\' = "Non", " · marqué « n\'existe pas »", "")', f'{P}_btnRetour.X + {P}_btnRetour.Width + 20', 98,
                              f'1000 - {P}_btnRetour.X - {P}_btnRetour.Width', 22, 11, '=gPal.Encre2', Wrap='=false')},
    ] + actions(P, n_chg, 'UpdateContext({locEdit: true, locVue: "fiche"}); UpdateIf(colFiche, true, {e: v})', relire,
                f'=UpdateContext({{locEdit: false}}); Select({P}_btnExtra)', droit) + [
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # Locaux de l'étage
        {f'{P}_rectListe': rect(72, 144, 220, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblListeT': lbl(f'=CountRows(Filter(colLocaux, StartsWith(Title, {CLE_ETAGE}))) & " locaux à l\'étage"', 88, 152, 196, 24, 11, '=gPal.Encre2',
                               '=FontWeight.Semibold')},
        {f'{P}_galListe': C('Gallery@2.15.0', {'Items': f'=SortByColumns(Filter(colLocaux, StartsWith(Title, {CLE_ETAGE})), "Title")', 'X': '=73', 'Y': '=180',
                                               'Width': '=218', 'Height': '=568', 'TemplateSize': '=32', 'TemplatePadding': '=0', 'ShowScrollbar': '=true',
                                               'TemplateFill': '=If(ThisItem.Title = gCleLocal, gPal.Actif, gPal.Transparent)',
                                               'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'AccessibleLabel': '="Locaux de l\'étage"'}, liste_tpl, 'Vertical')},
        # Fiche : onglets Fiche / Journal, formulaire par rubriques
        {f'{P}_rectFiche': rect(304, 144, 700, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_btnVueFiche': bouton(320, 150, 230, 38, '=UpdateContext({locVue: "fiche"})', '="Fiche du local"')},
        {f'{P}_lblVueFiche': lbl('="Fiche · " & CountIf(colFiche, typ <> "titre" && typ <> "vide" && !IsBlank(If(locEdit, e, v))) & " sur " & '
                                 'CountIf(colFiche, typ <> "titre" && typ <> "vide") & " renseignés"', 332, 150, 214, 38, 11,
                                 '=If(locVue <> "journal", gPal.Encre, gPal.Encre2)', '=If(locVue <> "journal", FontWeight.Semibold, FontWeight.Normal)')},
        {f'{P}_btnVueJournal': bouton(556, 150, 130, 38, '=UpdateContext({locVue: "journal"})', '="Journal des modifications, " & CountRows(colHist) & " lignes"',
                                      DisplayMode='=If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_lblVueJournal': lbl('="Journal · " & CountRows(colHist)', 568, 150, 114, 38, 11, '=If(locVue = "journal", gPal.Encre, gPal.Encre2)',
                                   '=If(locVue = "journal", FontWeight.Semibold, FontWeight.Normal)')},
        {f'{P}_rectOnglet': rect('If(locVue = "journal", 556, 320)', 186, 'If(locVue = "journal", 130, 230)', 2, '=gPal.AccentTexte')},
        {f'{P}_lblNote': lbl('=If(locEdit, "Bascule en pointillés : non renseigné. Clic : Oui, puis Non, puis vide. Cadenas : figé.", locVue = "journal", "Journal MIHA et demandes Heloise de V2", '
                             '"« à compléter » : vide dans HEL-ISE · cadenas : figé")', 694, 150, 296, 38, 10, '=If(locEdit, gPal.Chaud, gPal.Encre2)',
                             Align='=Align.Right', Visible='=IsEmpty(colJournalAttente) || locEdit')},
        {f'{P}_lblRejouer': lbl('="Réécrire le journal (" & CountRows(colJournalAttente) & ")"', 760, 150, 230, 38, 11, '=gPal.Chaud', Underline='=true',
                                Visible='=!IsEmpty(colJournalAttente) && !locEdit', TabIndex='=0', Align='=Align.Right',
                                OnSelect="=" + T.JOURNAL_ECRIRE + "; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, \"Journal écrit.\"); "
                                         f'Select({P}_btnExtra), Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))')},
        {f'{P}_rectVueSep': rect(305, 190, 698, 1, '=gPal.Trait')},
        {f'{P}_galFiche': C('Gallery@2.15.0', {'Items': '=colFiche', 'X': '=312', 'Y': '=198', 'Width': '=684', 'Height': f'={NLIG * 42}', 'TemplateSize': '=42',
                                               'TemplatePadding': '=0', 'WrapCount': f'={NCOL}', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': '=locVue <> "journal"',
                                               'AccessibleLabel': '="Fiche du local en six rubriques : identité, dimensions, usage, technique, sécurité, projet"'},
                             fiche_tpl, 'Vertical')},
        {f'{P}_galHist': C('Gallery@2.15.0', {'Items': '=Sort(colHist, Tri, SortOrder.Descending)', 'X': '=305', 'Y': '=196', 'Width': '=698', 'Height': '=550',
                                              'TemplateSize': '=62', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                              'Visible': '=locVue = "journal"', 'AccessibleLabel': '="Journal des modifications du local, du plus récent au plus ancien"'},
                            hist_tpl, 'Vertical')},
        {f'{P}_lblHistVide': lbl('="Aucune modification enregistrée pour ce local, ni dans le journal MIHA ni dans les demandes Heloise de V2."', 320, 204, 660, 44, 11,
                                 '=gPal.Encre2', Visible='=locVue = "journal" && IsEmpty(colHist)')},
        # Droite : plan d'architecture, puis Influences externes et Éléments
        {f'{P}_rectDroite': rect(1016, 144, 334, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
    ] + carte_plan(P, 1032, 156, 302, 232) + [
        {f'{P}_rectSepD': rect(1032, 484, 302, 1, '=gPal.Trait')},
    ] + tuile('Infl', 500, 'influences', 'Influences externes', t_infl,
              '=If(CountIf(colInflAff, Saisi && !Normal) > 0, gPal.Chaud, gPal.Encre2)', '=Navigate(Scr_Influences, ScreenTransition.None)',
              f'="Influences externes : " & {t_infl} & ". Ouvrir la liste"') \
      + tuile('Elem', 628, 'x_elements', 'Éléments', t_elem, '=gPal.Encre2', '=Navigate(Scr_Elements, ScreenTransition.None)',
              f'="Éléments : " & {t_elem} & ". Ouvrir la galerie"') + [
        {f'{P}_btnCharger': lbl('=""', 0, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=charge_etage())},
        {f'{P}_btnExtra': lbl('=""', 3, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=extra)},
        {f'{P}_btnVoir': lbl('=""', 1, 0, 1, 1, 8, '=gPal.Transparent', OnSelect=voir)},
    ] + statut(P, 32, 128) + entete(P, FIL_LOCAL + [('"Local " & gNav.Local', None)]) \
        + rail(P, 'true', True) + dialogue(P, 'If(gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None))')
    vis = ecran_vis('Set(gRail, false); Set(gDlgMetier, Blank())',
                    'If(gGarderSaisie, Set(gGarderSaisie, false), UpdateContext({locEdit: false, locVue: "fiche"}); ' + voir[1:] + ')')
    return emit_screen('Scr_Local', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Influences : 17 familles par domaine, fiche latérale des valeurs
def scr_influences():
    P = 'inf'
    fam = 'LookUp(colInflAff, Fam = locFam)'
    vue = 'LookUp(colRefInfl, ID = locVal)'
    n_chg = 'CountIf(colInflAff, eRef <> RefID)'
    hors = 'If(locEdit, ThisItem.eRef <> 0 && !ThisItem.eNormal, ThisItem.Saisi && !ThisItem.Normal)'
    modif = 'locEdit && ThisItem.eRef <> ThisItem.RefID'
    prem = 'ThisItem.OFam = Min(Filter(colInflAff, Dom = ThisItem.Dom), OFam)'
    valeur = 'If(locEdit, If(ThisItem.eRef = 0, "", ThisItem.eCode & " · " & ThisItem.eVal), If(ThisItem.Saisi, ThisItem.Code & " · " & ThisItem.Val, ""))'
    normale1 = 'First(Sort(Filter(colRefInfl, CodeFamille = ThisItem.Fam && EstValeurNormale.Value = "Oui"), Value(OrdreAffichage))).ID'
    ligne_tpl = [
        {f'{P}_btnLigne': bouton(0, 0, 'Parent.TemplateWidth', 32,
                                 f'=UpdateContext({{locFam: ThisItem.Fam, locVal: With({{x: If(locEdit, ThisItem.eRef, ThisItem.RefID)}}, If(x = 0, {normale1}, x))}})',
                                 f'=ThisItem.Fam & ", " & ThisItem.Lib & ", " & Coalesce({valeur}, "non encodée") & If({hors}, ", hors valeur normale", "") & '
                                 f'If({modif}, ", modifiée", "") & If(locEdit, ". Choisir sa valeur", ". Voir ses valeurs")')},
        {f'{P}_rectLSep': rect(0, 0, 'Parent.TemplateWidth', 1, f'=If({prem}, gPal.TraitFort, gPal.Ligne)')},
        {f'{P}_lblDom': lbl('=ThisItem.Dom', 15, 0, 150, 32, 10, '=gPal.Encre2', '=FontWeight.Semibold', Visible=f'={prem} && IsBlank(locFam)', Wrap='=false')},
        {f'{P}_rectHors': rect('If(IsBlank(locFam), 172, 4)', 6, 3, 20, '=gPal.Chaud', Visible=f'={hors} || {modif}')},
        {f'{P}_lblCode': lbl('=ThisItem.Fam', 'If(IsBlank(locFam), 184, 15)', 0, 40, 32, 11, '=gPal.AccentTexte', '=FontWeight.Semibold')},
        {f'{P}_lblFam': lbl('=ThisItem.Lib', 'If(IsBlank(locFam), 228, 60)', 0, 'If(IsBlank(locFam), 460, 392)', 32, 11, '=gPal.Encre', Tooltip='=ThisItem.Lib')},
        {f'{P}_lblValeur': lbl(f'=Coalesce({valeur}, "non encodée")', 'If(IsBlank(locFam), 696, 460)', 0, 'If(IsBlank(locFam), 400, 360)', 32, 11, f'=If(IsBlank({valeur}), gPal.Encre2, gPal.Encre)',
                               f'=If(IsBlank({valeur}), FontWeight.Normal, FontWeight.Semibold)', Italic=f'=IsBlank({valeur})', Tooltip=f'={valeur}', Wrap='=false')},
        {f'{P}_lblEtat': lbl(f'=If({modif}, "modifiée · était " & Coalesce(ThisItem.Code, "non encodée"), {hors}, "hors valeur normale", IsBlank({valeur}), "", "valeur normale")',
                             1104, 0, 158, 32, 10, f'=If({modif} || {hors}, gPal.Chaud, gPal.Encre2)', Align='=Align.Right', Wrap='=false', Visible='=IsBlank(locFam)')},
    ]
    val_tpl = [
        {f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', f'Max(34, {P}_lblVLib.Height)',
                             f'=UpdateContext({{locVal: ThisItem.ID}}); If(locEdit, Patch(colInflAff, {fam}, {{eRef: ThisItem.ID, eCode: ThisItem.CodeComplet, '
                             "eVal: ThisItem.'LibelléCourt', eNormal: ThisItem.EstValeurNormale.Value = \"Oui\"}))",
                             f"=ThisItem.CodeComplet & \", \" & ThisItem.'LibelléCourt' & If(ThisItem.EstValeurNormale.Value = \"Oui\", \", valeur normale\", \"\") & "
                             f'If(locEdit, ". Choisir cette valeur", ". Voir les conditions")')},
        {f'{P}_imgRadio': img(f'=RadioSvg(ThisItem.ID = If(locEdit, {fam}.eRef, {fam}.RefID), gPal.HxAccentTexte, gPal.HxBouton)', 10, f'(Max(34, {P}_lblVLib.Height) - 20) / 2', 20, 20)},
        {f'{P}_lblVCode': lbl('=ThisItem.CodeComplet', 38, 0, 46, f'Max(34, {P}_lblVLib.Height)', 11, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblVLib': lbl("=ThisItem.'LibelléCourt'", 86, 'Max(0, (34 - Self.Height) / 2)', 216, 34, 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'", AutoHeight='=true')},
        {f'{P}_lblVTag': lbl(f'=Trim(If(ThisItem.ID = {fam}.RefID, "actuelle", "") & If(ThisItem.EstValeurNormale.Value = "Oui", '
                             f'If(ThisItem.ID = {fam}.RefID, " · ", "") & "normale", ""))', 304, 0, 112, f'Max(34, {P}_lblVLib.Height)', 10, '=gPal.Encre2', Align='=Align.Right')},
    ]
    val_tpl = val_tpl[1:] + val_tpl[:1]  # T25 COORD-1 : bouton de ligne au premier plan (hauteur calculée)
    relire = ('Set(gMsg, ""); ClearCollect(colDiff, ForAll(Filter(colInflAff, eRef <> RefID) As a, {k: a.Fam, lib: a.Fam & " · " & a.Lib, champ: "Influence " & a.Fam, '
              'Avant: If(a.RefID = 0, "", a.Code & " · " & a.Val), Apres: a.eCode & " · " & a.eVal, secu: !a.eNormal, LigneID: a.LigneID, eRef: a.eRef, '
              'note: Trim(If(a.LigneID = 0, "première valeur pour cette famille", "") & If(a.eNormal, "", If(a.LigneID = 0, " · ", "") & "hors valeur normale"))})); '
              'If(IsEmpty(colDiff), Set(gMsg, "Aucun changement à écrire."), Set(gRelire, "infl"); Navigate(Scr_Relire, ScreenTransition.None))')
    # T25 (vérificateur : « ForAll qui écrit ») : un seul Patch de la collection, sur les familles sans valeur, ForAll ne fait que calculer
    normales = ('=With({fams: Filter(colInflAff, eRef = 0)}, '
                'Patch(colInflAff, fams, ForAll(fams As a, With({n: First(Sort(Filter(colRefInfl, CodeFamille = a.Fam && EstValeurNormale.Value = "Oui"), Value(OrdreAffichage)))}, '
                "{eRef: n.ID, eCode: n.CodeComplet, eVal: n.'LibelléCourt', eNormal: true}))); "
                'Set(gMsg, CountRows(fams) & " familles mises à leur valeur normale. À vérifier, car plusieurs valeurs sont normales pour : " & '
                'Concat(Filter(Distinct(colRefInfl, CodeFamille), CountIf(colRefInfl, CodeFamille = Value && EstValeurNormale.Value = "Oui") > 1), Value, ", ") & "."))')
    remise = 'UpdateIf(colInflAff, true, {eRef: RefID, eCode: Code, eVal: Val, eNormal: Normal})'
    droit = ("!IsBlank(gLocalID) && DataSourceInfo('HEL-ISE_Influences_Externes', DataSourceInfo.EditPermission) && "
             "DataSourceInfo('HEL-ISE_Influences_Externes', DataSourceInfo.CreatePermission)")
    charger = f'{INFL_LIRE}; {INFL_AFF}'
    fv = '=!IsBlank(locFam)'
    ch = btn_retour(P, '"Local " & gNav.Local', '=Navigate(Scr_Local, ScreenTransition.None)', 'locEdit') + [
        {f'{P}_lblTitre': lbl('="Influences externes"', f'{P}_btnRetour.X + {P}_btnRetour.Width + 20', 62, 520, 36, 21, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1')},
        {f'{P}_lblSousT': lbl(f'=gCleLocal & " · " & {INFL_RESUME}', f'{P}_btnRetour.X + {P}_btnRetour.Width + 20', 98, 720, 22, 11,
                              '=If(CountIf(colInflAff, Saisi && !Normal) > 0, gPal.Chaud, gPal.Encre2)', Wrap='=false')},
        {f'{P}_lblNormales': lbl('="Valeur normale pour les " & CountIf(colInflAff, eRef = 0) & " familles non encodées"', 690, 76, 330, 40, 11, '=gPal.AccentTexte',
                                 Underline='=true', Align='=Align.Right', OnSelect=normales, TabIndex='=0', Visible='=locEdit && CountIf(colInflAff, eRef = 0) > 0')},
        {f'{P}_lblRejouer': lbl('="Réécrire le journal (" & CountRows(colJournalAttente) & ")"', 762, 76, 244, 40, 11, '=gPal.Chaud', Underline='=true',
                                Align='=Align.Right', TabIndex='=0', Visible='=!IsEmpty(colJournalAttente) && !locEdit',
                                OnSelect="=" + T.JOURNAL_ECRIRE + "; If(IsEmpty(colJournalAttente), Clear(colJournalAttente); Set(gMsg, \"Journal écrit.\"), "
                                         'Set(gMsg, "Journal toujours non écrit : " & CountRows(colJournalAttente) & " ligne(s)."))')},
        {f'{P}_btnFiche': bouton(1078, 76, 136, 40, '=Navigate(Scr_FicheInfl, ScreenTransition.None)', '="Fiche A4 imprimable : local et influences externes"',
                                 BorderColor='=gPal.Bouton', BorderThickness='=1', Visible='=!locEdit && gInflLu')},
        {f'{P}_lblFiche': lbl('="Fiche A4"', 1078, 76, 136, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center',
                              Visible='=!locEdit && gInflLu', Wrap='=false')},
    ] + actions(P, n_chg, f'UpdateContext({{locEdit: true}}); {remise}', relire, f'=UpdateContext({{locEdit: false, locFam: ""}}); {remise}', droit) + [
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        {f'{P}_rectListe': rect(72, 144, 1278, 608, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblAide': lbl('=If(!gInflLu, "Lecture du référentiel RGIE…", locEdit, "Modification : choisissez la valeur dans la fiche de droite, ou cliquez une autre famille.", '
                             'CountIf(colInflAff, Saisi) = 0, "Aucune influence encodée : « Modifier », puis « Valeur normale pour les familles non encodées » ou famille par famille.", '
                             '"Cliquez une famille pour voir ses valeurs et leurs conditions, puis « Modifier » pour la changer.")', 88, 150, 1246, 32, 10,
                             '=If(locEdit, gPal.Chaud, gPal.Encre2)')},
        {f'{P}_galFam': C('Gallery@2.15.0', {'Items': '=SortByColumns(colInflAff, "ODom", SortOrder.Ascending, "OFam", SortOrder.Ascending)',
                                             'X': '=73', 'Y': '=184', 'Width': '=1276', 'Height': '=544', 'TemplateSize': '=32', 'TemplatePadding': '=0',
                                             'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'TemplateFill': '=If(ThisItem.Fam = locFam, gPal.Actif, gPal.Transparent)',
                                             'AccessibleLabel': '="Influences externes du local : 17 familles RGIE groupées par domaine"'}, ligne_tpl, 'Vertical')},
        # Fiche latérale : valeurs de la famille, conditions et exemples
        {f'{P}_rectFeuille': rect(900, 144, 450, 608, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=fv)},
        {f'{P}_lblFeuilleT': lbl(f'={fam}.Fam & " · " & {fam}.Lib', 916, 152, 380, 48, 15, '=gPal.Encre', '=FontWeight.Semibold', Visible=fv,
                                 VerticalAlign='=VerticalAlign.Top', Role='=TextRole.Heading2', AutoHeight='=true')},
        {f'{P}_btnFermer': bouton(1302, 150, 36, 36, '=UpdateContext({locFam: ""})', '="Fermer la fiche de la famille"', Visible=fv)},
        {f'{P}_imgFermer': img('=IcoSvg("fermer", gPal.HxEncre, false)', 1311, 159, 18, 18, Visible=fv)},
        {f'{P}_lblFeuilleS': lbl(f'={fam}.Dom & " · " & {fam}.NbVal & " valeurs · encodée : " & If({fam}.Saisi, {fam}.Code & " · " & {fam}.Val, "aucune")',
                                 916, f'Max(202, {P}_lblFeuilleT.Y + {P}_lblFeuilleT.Height + 2)', 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},
        {f'{P}_galVal': C('Gallery@2.15.0', {'Items': '=Sort(Filter(colRefInfl, CodeFamille = locFam), Value(OrdreAffichage))', 'X': '=916', 'Y': f'={P}_lblFeuilleS.Y + 26',
                                             'Width': '=418', 'Height': f'=500 - {P}_lblFeuilleS.Y - 26', 'TemplateSize': '=34', 'TemplatePadding': '=0', 'ShowScrollbar': '=true',
                                             'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': fv,
                                             'TemplateFill': '=If(ThisItem.ID = locVal, gPal.Actif, gPal.Transparent)',
                                             'AccessibleLabel': f'="Valeurs de la famille " & locFam'}, val_tpl, 'VariableHeight')},
        {f'{P}_rectFeuilleSep': rect(916, 508, 418, 1, '=gPal.Trait', Visible=fv)},
        {f'{P}_lblCondT': lbl(f'="Conditions · " & {vue}.CodeComplet & " · " & {vue}.\'LibelléCourt\'', 916, 516, 418, 22, 10, '=gPal.Encre2', '=FontWeight.Semibold',
                              Visible=fv, Wrap='=false')},
        {f'{P}_lblCond': lbl(f'=Coalesce({vue}.Conditions, "Pas de conditions dans le référentiel.")', 916, 538, 418, 92, 11, '=gPal.Encre', Visible=fv,
                             VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblExT': lbl('="Exemples"', 916, 632, 418, 22, 10, '=gPal.Encre2', '=FontWeight.Semibold', Visible=fv)},
        {f'{P}_lblEx': lbl(f'=Coalesce({vue}.Exemples, "Pas d\'exemple dans le référentiel.") & If(IsBlank({vue}.Ref_RGIE_Livre1), "", Char(10) & "RGIE : " & {vue}.Ref_RGIE_Livre1)',
                           916, 654, 418, 90, 11, '=gPal.Encre', Visible=fv, VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_btnVoir': lbl('=""', 1, 0, 1, 1, 8, '=gPal.Transparent', OnSelect='=' + charger)},
    ] + statut(P, 32, 128) + entete(P, FIL_SOUS + [('"Influences externes"', None)]) + rail(P, 'true', 'coupe')
    vis = ecran_vis('Set(gRail, false)', f'If(gGarderSaisie, Set(gGarderSaisie, false), UpdateContext({{locEdit: false, locFam: "", locVal: 0}}); {charger})')
    return emit_screen('Scr_Influences', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- Scr_Relire : Avant → Après, motif, écriture, journal (fiche et influences)
def scr_relire():
    P = 'rel'
    motif = 'rel_ddMotif.Selected.Value & If(IsBlank(Trim(rel_txtPrecision.Text)), "", " : " & Trim(rel_txtPrecision.Text))'
    n = 'CountRows(colDiff)'
    pl = f'{n} & If({n} > 1, " changements", " changement")'
    retour = 'If(gRelire = "fiche", Navigate(Scr_Local, ScreenTransition.None), Navigate(Scr_Influences, ScreenTransition.None))'
    ecrire_fiche = (
        "Set(gIseFrais, LookUp('HEL-ISE', ID = gLocalID)); With({frais: gIseFrais, lot: Text(Now(), \"yyyymmdd-hhmmss\") & \"-\" & gLocalID}, "
        "If(frais.'Modifié' <> LookUp(colLocaux, ID = gLocalID).'Modifié', "
        "UpdateContext({locConflit: true}); Set(gMsg, \"Ce local a été modifié par \" & frais.'Modifié par'.DisplayName & \" à \" & Text(frais.'Modifié', \"hh:mm\") & "
        "\" pendant votre saisie. Rien n'a été écrit : revenez à la fiche (elle sera relue), puis recommencez.\"), "
        f"With({{r: IfError(Patch('HEL-ISE', frais, {patch_fx()}), Set(gErr, FirstError.Message); Blank())}}, "
        'If(IsBlank(r), Set(gMsg, "HEL-ISE n\'a pas été modifié : " & gErr), '
        'RemoveIf(colLocaux, ID = r.ID); Collect(colLocaux, r); '
        'With({ixOk: With({dn: LookUp(colDiff, k = "nom"), ds: LookUp(colDiff, k = "service")}, '
        'If(!IsBlank(dn) || !IsBlank(ds) || !IsBlank(LookUp(colDiff, k = "surface")), '
        + T.idx_maj('gCleLocal', "If(IsBlank(dn), r.'Nom local', dn.Avant)", "r.'Nom local'", 'If(IsBlank(ds), r.Service, ds.Avant)', 'r.Service', 'r.Surface', 'frais.Surface')
        + ', true))}, UpdateContext({locIdxOk: ixOk})); '
        f'Collect(colJournalAttente, ForAll(colDiff, {{Title: gCleLocal, LocalID: r.ID, Site: gNav.Site, Champ: champ, Avant: Avant, Apres: Apres, Motif: {motif}, '
        'Origine: "Modification", Lot: lot, Demande: ""})); '
        + T.JOURNAL_ECRIRE + "; " +
        f'Set(gMsg, {pl} & " écrit" & If({n} > 1, "s", "") & " dans HEL-ISE" & If(IsEmpty(colJournalAttente), " et au journal.", '
        '". Le journal n\'a pas pu être écrit : « Réécrire le journal » sur la fiche.") & If(locIdxOk, "", " Index de recherche non mis à jour : la recherche et les m² par service de cet étage peuvent être faux.")); '
        f'Set(gGarderSaisie, false); {retour}))))')
    ecrire_infl = (
        'With({lot: Text(Now(), "yyyymmdd-hhmmss") & "-I" & gLocalID}, '
        "IfError(Set(gInflFrais, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))); UpdateContext({locLu: true}), UpdateContext({locLu: false})); "
        'If(!locLu, Set(gMsg, "Les influences n\'ont pas pu être relues : rien n\'a été écrit. Réessayez."), '
        '!IsEmpty(Filter(colDiff As d, With({f: LookUp(gInflFrais, CodeInfluence = d.k && Local.Value = gCleLocal)}, '
        "If(d.LigneID = 0, !IsBlank(f), IsBlank(f) || f.'Modifié' <> LookUp(colInfl, ID = d.LigneID).'Modifié')))), "
        'UpdateContext({locConflit: true}); Set(gMsg, "Les influences de ce local ont changé pendant votre saisie. Rien n\'a été écrit : revenez (l\'écran sera relu), puis recommencez."), '
        # T26 (11/12, « répare les erreurs de performances ») : plus d'écriture dans un ForAll. Un Patch groupé pour les influences
        # nouvelles, un pour celles qui changent, puis relecture des influences du local : une influence est écrite si sa ligne relue
        # porte la valeur choisie (le retour d'un Patch groupé ne dit pas quelles lignes sont passées) ; relecture impossible : on s'en
        # tient au retour de chaque Patch. Seules les influences écrites vont au journal. Compte rendu dans la variable de table gResI
        # (une collection jamais mise à jour après son ClearCollect est signalée par Studio).
        'With({nv: Filter(colDiff, LigneID = 0), md: Filter(colDiff, LigneID <> 0)}, '
        "With({okN: If(IsEmpty(nv), true, IfError(Patch('HEL-ISE_Influences_Externes', ForAll(nv As d, Defaults('HEL-ISE_Influences_Externes')), ForAll(nv As d, With({ref: LookUp(colRefInfl, ID = d.eRef)}, "
        "{Title: gCleInfl & d.k, Local: {Id: gLocalID, Value: gCleLocal}, CodeInfluence: d.k, InfluenceSelectionnee: {Id: ref.ID, Value: ref.'TexteAffiché'}}))); true, false))}, "
        "With({okM: If(IsEmpty(md), true, IfError(Patch('HEL-ISE_Influences_Externes', ForAll(md As d, LookUp(gInflFrais, ID = d.LigneID)), ForAll(md As d, With({ref: LookUp(colRefInfl, ID = d.eRef)}, "
        "{InfluenceSelectionnee: {Id: ref.ID, Value: ref.'TexteAffiché'}}))); true, false))}, "
        "With({relu: IfError(Set(gInflFrais, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))); true, false)}, "
        'Set(gResI, ForAll(colDiff As d, {k: d.k, Ok: If(relu, With({f: LookUp(gInflFrais, CodeInfluence = d.k && Local.Value = gCleLocal)}, '
        '!IsBlank(f) && f.InfluenceSelectionnee.Id = d.eRef), If(d.LigneID = 0, okN, okM))})); '
        f'Collect(colJournalAttente, ForAll(Filter(colDiff As d, LookUp(gResI, k = d.k).Ok) As d, {{Title: gCleLocal, LocalID: gLocalID, Site: gNav.Site, '
        f'Champ: d.champ, Avant: d.Avant, Apres: d.Apres, Motif: {motif}, '
        'Origine: "Influences externes", Lot: lot, Demande: ""})))))); '
        + T.JOURNAL_ECRIRE + "; " +
        'Set(gMsg, CountIf(gResI, Ok) & " influence" & If(CountIf(gResI, Ok) > 1, "s", "") & " écrite" & If(CountIf(gResI, Ok) > 1, "s", "") & " sur " & CountRows(gResI) & '
        'If(CountIf(gResI, !Ok) > 0, " ; non écrites : " & Concat(Filter(gResI, !Ok), k, ", "), "") & '
        'If(IsEmpty(colJournalAttente), " · journal écrit.", " · journal non écrit : « Réécrire le journal ».")); '
        f'Set(gGarderSaisie, false); {retour}))')
    besoin_prec = f'(CountIf(colDiff, secu) > 0 || {P}_ddMotif.Selected.Value = "Autre")'
    pret = f'!locEcrit && !locConflit && !({besoin_prec} && IsBlank(Trim({P}_txtPrecision.Text)))'
    diff_tpl = [
        {f'{P}_rectSep': rect(0, 0, 'Parent.TemplateWidth', 1, '=gPal.Trait')},
        {f'{P}_lblLib': lbl('=ThisItem.lib', 15, 0, 280, 44, 11, '=gPal.Encre', '=FontWeight.Semibold')},
        {f'{P}_lblAv': lbl('=Coalesce(ThisItem.Avant, "vide")', 307, 0, 360, 44, 11, '=gPal.Encre2', Italic='=IsBlank(ThisItem.Avant)')},
        {f'{P}_lblFl': lbl('="→"', 675, 0, 24, 44, 13, '=gPal.Chaud', Align='=Align.Center')},
        {f'{P}_lblAp': lbl('=Coalesce(ThisItem.Apres, "vide")', 707, 0, 380, 44, 11, '=gPal.Encre', '=FontWeight.Semibold', Italic='=IsBlank(ThisItem.Apres)')},
        {f'{P}_lblNoteL': lbl('=ThisItem.note', 1095, 0, 166, 44, 10, '=gPal.Chaud')},
    ]
    ch = [
        {f'{P}_lblTitre': lbl('="Relire avant d\'écrire"', 72, 62, 700, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblSous': lbl(f'=gCleLocal & " · " & If(gRelire = "fiche", "fiche du local", "influences externes") & " · " & {pl} & ". Seuls ces champs seront écrits."',
                             72, 98, 900, 22, 11, '=gPal.Encre2')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        {f'{P}_rectListe': rect(72, 144, 1278, 396, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblH1': lbl('="Champ"', 88, 150, 200, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH2': lbl('="Avant"', 380, 150, 200, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH3': lbl('="Après"', 780, 150, 200, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblH4': lbl('="À savoir"', 1168, 150, 160, 30, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_galDiff': C('Gallery@2.15.0', {'Items': '=colDiff', 'X': '=73', 'Y': '=182', 'Width': '=1276', 'Height': '=352', 'TemplateSize': '=44',
                                              'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                              'AccessibleLabel': '="Changements à écrire : champ, avant, après"'}, diff_tpl, 'Vertical')},
        {f'{P}_lblMotif': lbl('="Motif"', 72, 556, 320, 22, 11, '=gPal.Encre2')},
        {f'{P}_ddMotif': C('Classic/DropDown@2.3.1', {
            'Items': '=' + MOTIFS, 'X': '=72', 'Y': '=580', 'Width': '=320', 'Height': '=40', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ',
            'Color': '=gPal.ChampTexte', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1', 'ChevronBackground': '=gPal.Champ', 'ChevronFill': '=gPal.ChampTexte',
            'AccessibleLabel': '="Motif de la modification"'})},
        {f'{P}_lblPrec': lbl(f'=If({besoin_prec}, "Précision (obligatoire : sécurité, hors valeur normale ou « Autre »)", "Précision (facultative)")', 408, 556, 600, 22, 11,
                             f'=If({besoin_prec} && IsBlank(Trim({P}_txtPrecision.Text)), gPal.Chaud, gPal.Encre2)')},
        {f'{P}_txtPrecision': C('Classic/TextInput@2.3.2', {
            'X': '=408', 'Y': '=580', 'Width': '=600', 'Height': '=40', 'Default': '=""', 'Font': FONT, 'Size': '=11', 'Fill': '=gPal.Champ', 'Color': '=gPal.ChampTexte',
            'HintText': '="Ex. : relevé du 9 décembre avec le service technique"', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1',
            'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'PaddingLeft': '=10', 'AccessibleLabel': '="Précision du motif"'})},
        {f'{P}_lblNote': lbl('="L\'écriture s\'arrête si quelqu\'un a modifié ces données depuis leur ouverture. Chaque champ écrit laisse une ligne au journal MIHA '
                             '(qui, quand, avant, après, motif) ; aucune demande Heloise n\'est créée."', 72, 630, 940, 40, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_btnEcrire': bouton(72, 682, 360, 48, f'=UpdateContext({{locEcrit: true}}); Set(gErr, ""); If(gRelire = "fiche", {ecrire_fiche}, {ecrire_infl}); '
                                  'UpdateContext({locEcrit: false})',
                                  f'="Écrire " & {pl} & If(gRelire = "fiche", " dans HEL-ISE", " dans les influences externes")', Fill='=gPal.AccentTexte', FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',
                                  DisplayMode=f'=If({pret}, DisplayMode.Edit, DisplayMode.Disabled)')},
        {f'{P}_lblEcrire': lbl(f'=If(locEcrit, "Écriture…", "Écrire " & {pl})', 72, 682, 360, 48, 11, '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center')},
        {f'{P}_btnRevenir': bouton(444, 682, 260, 48, f'=Set(gGarderSaisie, !locConflit); {retour}',
                                   '=If(locConflit, "Revenir : les données seront relues", "Revenir à la saisie sans écrire")', BorderColor='=gPal.Bouton',
                                   BorderThickness='=1', DisplayMode='=If(locEcrit, DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_lblRevenir': lbl('=If(locConflit, "Revenir (données relues)", "Revenir à la saisie")', 444, 682, 260, 48, 11, '=gPal.Encre', Align='=Align.Center')},
    ] + statut(P, 32, 128) + entete(P, FIL_SOUS + [('"Relire"', None)]) + rail(P, 'true', 'coupe')
    vis = ecran_vis('Set(gRail, false); Set(gMsg, "")', f'UpdateContext({{locEcrit: false, locConflit: false, locLu: false}}); Reset({P}_ddMotif); Reset({P}_txtPrecision)')
    return emit_screen('Scr_Relire', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ---------------------------------------------------------------- contrôle : YAML, comptes, équilibre des formules
def _formules(yaml_txt):
    """Valeurs des propriétés (=...), y compris les blocs |- sur plusieurs lignes."""
    out, cur, ind = [], None, None
    for ln in yaml_txt.split('\n'):
        if cur is not None:
            if ln.strip() and (len(ln) - len(ln.lstrip())) > ind:
                cur.append(ln.strip())
                continue
            out.append(' '.join(cur)); cur = None
        m = re.match(r'^(\s*)[A-Za-z]+:\s*(=.*)$', ln)
        if m:
            out.append(m.group(2)[1:])
        elif re.match(r'^(\s*)[A-Za-z]+:\s*\|-?$', ln):
            cur, ind = [], len(ln) - len(ln.lstrip())
    if cur:
        out.append(' '.join(cur))
    return [f[1:] if f.startswith('=') else f for f in out]


if __name__ == '__main__':
    os.makedirs(os.path.join(ICI, 'yaml'), exist_ok=True)
    bilan = {}
    for nom, f in [('Scr_Local', scr_local), ('Scr_Influences', scr_influences), ('Scr_Relire', scr_relire)]:
        y = f()
        open(os.path.join(ICI, 'yaml', nom + '.yaml'), 'w', encoding='utf-8').write(y)
        noms = re.findall(r'^\s+- (\w+):\s*$', y, re.M)
        propres = [n for n in noms if not re.search(r'_(rectEntete|imgSigle|lblApp|rectMarqueSep|imgMetier|lblFil\d|btnMarque|imgCote\d|btnFil\d|txtAller|imgLoupe|'
                                                     r'fondTheme|imgTheme|lblTheme|btnTheme|rectIndice|lblIndice|rectRail\w*|fondRail\w*|imgRail\w*|btnRail\w*|galRail\w*|'
                                                     r'lblRail\w*|dlg\w*|rectMsg|lblMsg|lblMsgFermer|(?:rect|lbl|gal|btn)Res\w*)$', n)]
        fx = _formules(y)
        ko = [r for r in (check(x) for x in fx) if r != 'ok']
        bilan[nom] = (y.count('Control:'), len(propres), len(fx), ko[:3])
    fo = '\n'.join(FORMULES_T13)
    open(os.path.join(ICI, 'yaml', 'App.Formulas.T13.en.pfx'), 'w', encoding='utf-8').write(fo + '\n')
    for nom, (tot, pr, nfx, ko) in bilan.items():
        print(f'{nom}: {tot} contrôles ({pr} propres à l\'écran), {nfx} formules, déséquilibres : {ko or "aucun"}')
    print('App.Formulas T13 :', [check(x) for x in FORMULES_T13])
