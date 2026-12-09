"""MIHA, T16, table A : palette « Historique du local » sur Scr_Local, page Scr_Historique, fiche A4 Scr_HistA4.

Appliqué après rounds/T15/F/t15.py (ordre de tools/miha_t15.py : miha_t13 -> optim T14 -> types IfError -> t15_c -> t15 -> T16 -> bloc |-).
Expose :
  ecran(nom, yaml) -> yaml   post-traitement exact de Scr_Local (assert sur chaque remplacement) ; autres écrans inchangés ;
  formules(en) -> en         deux icônes dans Icones2C (x_historique, x_heloise) et la table HistRubriques ;
  nouveaux() -> [(nom, yaml)] Scr_Historique et Scr_HistA4, construits avec les aides du générateur.
Aucune lecture SharePoint nouvelle : tout part de colHist, préparée une fois dans les trois copies de la lecture de la fiche.
Syntaxe en-US.
"""
import importlib.util
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T14/F', '/home/claude/norah/rounds/T13/A',
           '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
import optim as O  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, H, METIER, POLE_NOM, SITE_NOM, fx_str  # noqa: E402
import fiche_infl as FI  # noqa: E402
from bordereau import BLANC, ENCRE, ENCRE2, ACCENT, TRAIT, cv  # noqa: E402

_s = importlib.util.spec_from_file_location('t15_aides_t16a', '/home/claude/norah/rounds/T15/F/t15.py')
F15 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F15)
rep, rep_prop, _spans = O.rep, O.rep_prop, O._spans
remplace_prop, valeur, ajoute_prop = F15.remplace_prop, F15.valeur, F15.ajoute_prop


# ================================================================== App.Formulas
# Même charte que rounds/T13/A/icones.md : grille 24, trait 1,5, un seul détail chaud.
ICONES = [
    # horloge dont l'aiguille est le détail chaud ; flèche de retour dans le temps sur le cadran
    ('x_historique', 'M3.75 12a8.25 8.25 0 1 0 2.4-5.85L3.75 8.5M3.75 4.25V8.5H8', 'M12 7.75V12l2.75 1.75'),
    # échange (icône « demande » du rail) : l'aller dans le trait, le retour en accent
    ('x_heloise', 'M4 8h16l-3.5-3.5', 'M20 16H4l3.5 3.5'),
    # imprimante (dessin de la table B, T16) : IcoSvg("rapports") et IcoSvg("pdf") n'existent pas dans IcoTab et s'affichent vides
    ('x_imprimer', 'M7 9V3.75h10V9M7 17H4.5V9h15v8H17M7 13.5h10v6.75H7z', 'M9.5 16.75h5'),
]
RUBRIQUES = [  # (valeur de la colonne Rubrique, libellé de la liste, icône Ico2C) ; "" = toutes
    ('', 'Toutes les rubriques', 'x_historique'), ('Identité', 'Identité', 'r_identite'), ('Dimensions', 'Dimensions', 'r_dimensions'),
    ('Usage', 'Usage', 'r_usage'), ('Technique', 'Technique', 'r_technique'), ('Sécurité', 'Sécurité', 'r_securite'),
    ('Projet', 'Projet', 'r_projet'), ('Influences externes', 'Influences externes', 'influences'),
    ('Nom et service Heloise', 'Nom, service Heloise', 'x_heloise'), ('Autre', 'Autre', 'x_historique')]
CADENAS = re.compile(r'(  \{k: "cadenas", d: "[^"]*", a: "[^"]*"\})\n\);')


def formules(en):
    for n in ('colHistBrut', 'colHistVue', 'gHistRub', 'gHistSrc', 'gHistAn', 'HistRubriques', 'x_historique', 'x_heloise', 'x_imprimer'):
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    assert len(CADENAS.findall(en)) == 1, 'Icones2C : ligne cadenas introuvable'
    lignes = ''.join(f',\n  {{k: {fx_str(k)}, d: {fx_str(d)}, a: {fx_str(a)}}}' for k, d, a in ICONES)
    en = CADENAS.sub(lambda m: m.group(1) + lignes + '\n);', en)
    table = ('HistRubriques = Table(\n  ' + ',\n  '.join(f'{{k: {fx_str(k)}, t: {fx_str(t)}, ico: {fx_str(i)}}}' for k, t, i in RUBRIQUES) + '\n);')
    return en + '\n//=========== T16 A : historique du local (palette, page, fiche A4) ===========\n' + table + '\n'


# ================================================================== colHist : préparée une fois (3 copies dans Scr_Local)
HIST_ANCIEN = (
    "ClearCollect(colHist, ForAll(colJournal, {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy hh:mm\"), Qui: 'Créé par'.DisplayName, "
    'Quoi: Champ & " : " & Coalesce(Avant, "vide") & " → " & Coalesce(Apres, "vide"), '
    'Pourquoi: Origine & If(IsBlank(Motif), "", " · " & Motif) & If(IsBlank(Demande), "", " · demande " & Demande)})); '
    "Collect(colHist, ForAll(Filter(colHelDet, !StartsWith(ID_Request, \"M\")), {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy\"), Qui: 'Créé par'.DisplayName, "
    "Quoi: \"Nom : \" & Room_Name & \" → \" & Room_Projete & \" · Service : \" & Service_Name & \" → \" & 'Service_Projeté', "
    'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))')

# règles de T15 (rounds/T15/F/t15.py) : origine écrite seulement pour « Changement d'utilisation » ; Heloise : ce qui change
J_POURQUOI = ('If(j.Origine = "Changement d\'utilisation", "Changement d\'utilisation · ", "") & Coalesce(j.Motif, j.Origine) & '
              'If(IsBlank(j.Demande), "", " · demande " & j.Demande)')
# contexte du dernier changement, pour la palette : demande Heloise, sinon motif (sa catégorie), sinon origine ; 36 caractères au plus
J_CONTEXTE = ('With({c: If(!IsBlank(j.Demande), "Demande Heloise " & j.Demande, IsBlank(j.Motif), j.Origine, '
              'm = "Autre", Coalesce(Trim(Mid(j.Motif, Len(m) + 4)), "Autre"), m)}, If(Len(c) > 36, Left(c, 35) & "…", c))')
H_CHAMP = 'If(dn && ds, "Nom et service", ds, "Service", "Nom du local")'
H_AVANT = 'If(dn && ds, h.Room_Name & " · " & h.Service_Name, ds, h.Service_Name, h.Room_Name)'
H_APRES = "If(dn && ds, h.Room_Projete & \" · \" & h.'Service_Projeté', ds, h.'Service_Projeté', h.Room_Projete)"
COLONNES = ['Id', 'Tri', 'Jour', 'Heure', 'An', 'Quand', 'Qui', 'Source', 'Sous', 'Champ', 'Rubrique', 'Avant', 'Apres', 'Origine', 'Motif',
            'Demande', 'Lot', 'Ref', 'Pourquoi', 'Contexte', 'Quoi', 'Fin']


def _rec(vals):
    assert list(vals) == COLONNES, list(vals)
    return '{' + ', '.join(f'{k}: {v}' for k, v in vals.items()) + '}'


J_REC = _rec({
    'Id': '"J" & j.ID', 'Tri': "j.'Créé'", 'Jour': "Text(j.'Créé', \"dd/mm/yyyy\")", 'Heure': "Text(j.'Créé', \"hh:mm\")",
    'An': "Text(j.'Créé', \"yyyy\")", 'Quand': "Text(j.'Créé', \"dd/mm/yyyy hh:mm\")", 'Qui': "j.'Créé par'.DisplayName",
    'Source': '"MIHA"', 'Sous': "Text(j.'Créé', \"hh:mm\") & \" · MIHA\"", 'Champ': 'j.Champ',
    'Rubrique': 'If(StartsWith(j.Champ, "Influence"), "Influences externes", IsBlank(f), "Autre", LookUp(colFiche, k = f.rub, lib))',
    'Avant': 'a', 'Apres': 'b', 'Origine': 'j.Origine', 'Motif': 'j.Motif', 'Demande': 'j.Demande', 'Lot': 'j.Lot',
    'Ref': 'If(!IsBlank(j.Demande), "demande " & j.Demande, IsBlank(j.Lot), "", "lot " & j.Lot)',
    'Pourquoi': J_POURQUOI, 'Contexte': J_CONTEXTE, 'Quoi': 'j.Champ & " : " & a & " → " & b', 'Fin': 'false'})
H_REC = _rec({
    'Id': '"H" & h.ID', 'Tri': "h.'Créé'", 'Jour': "Text(h.'Créé', \"dd/mm/yyyy\")", 'Heure': '""', 'An': "Text(h.'Créé', \"yyyy\")",
    'Quand': "Text(h.'Créé', \"dd/mm/yyyy\")", 'Qui': "h.'Créé par'.DisplayName", 'Source': '"Heloise V2"', 'Sous': '"Heloise V2"',
    'Champ': 'c', 'Rubrique': '"Nom et service Heloise"', 'Avant': 'a', 'Apres': 'b', 'Origine': '""', 'Motif': '""',
    'Demande': 'h.ID_Request', 'Lot': '""', 'Ref': '"demande " & h.ID_Request', 'Pourquoi': '"Demande Heloise " & h.ID_Request & " (V2)"',
    'Contexte': '"Demande Heloise " & h.ID_Request', 'Quoi': 'c & " : " & a & " → " & b', 'Fin': 'false'})
HIST_NOUVEAU = (
    'ClearCollect(colHistBrut, ForAll(colJournal As j, With({f: LookUp(colFiche, lib = j.Champ && typ <> "titre"), '
    'a: Coalesce(j.Avant, "vide"), b: Coalesce(j.Apres, "vide"), m: First(Split(j.Motif, " : ")).Value}, ' + J_REC + '))); '
    'Collect(colHistBrut, ForAll(Filter(colHelDet, !StartsWith(ID_Request, "M")) As h, '
    "With({dn: h.Room_Name <> h.Room_Projete, ds: h.Service_Name <> h.'Service_Projeté'}, "
    f'With({{a: Coalesce({H_AVANT}, "vide"), b: Coalesce({H_APRES}, "vide"), c: {H_CHAMP}}}, ' + H_REC + ')))); '
    'ClearCollect(colHist, SortByColumns(colHistBrut, "Tri", SortOrder.Descending)); Clear(colHistBrut)')

# ================================================================== palette « Historique du local » : résumé
RESUME = (
    'With({jl: gJourCle = gCleLocal, hl: gHelCle = gCleLocal, n: CountRows(colHist), d: First(colHist)}, '
    'If(!jl && !hl, If(IsBlank(gCharge), "Historique non lu : rouvrez la fiche du local pour réessayer", "Lecture de l\'historique…"), '
    'With({x: If(!jl, "incomplet : journal MIHA non lu", !hl, "incomplet : Heloise V2 non lu", "")}, '
    'If(n = 0, "Aucun changement enregistré" & Char(10) & Coalesce(x, "journal MIHA et Heloise V2"), '
    'n & If(n > 1, " changements, dernier le", " changement, le") & Char(10) & d.Jour & " par " & d.Qui & Char(10) & '
    'Coalesce(x, d.Contexte)))))')
ETAGE_ERR = 'Clear(colTmp), Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser."))'
ETAGE_OK = 'Clear(colTmp); true, Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser."))'
RESUME_CHAUD = '(gJourCle <> gCleLocal || gHelCle <> gCleLocal) && IsBlank(gCharge)'
RAZ_FILTRES = 'Set(gHistRub, ""); Set(gHistSrc, ""); Set(gHistAn, ""); '

# géométrie de la colonne de droite (x 1016, y 144, w 334, h 608)
PLAN_H, PLAN_LIEN_Y, SEP_Y = 192, 398, 428
PALETTES = [('Infl', 440), ('Elem', 544), ('Hist', 648)]
PAL_H, PAL_RESUME_H = 96, 56
# décalages dans une palette : fond/bouton 0, icône 12, titre 8, résumé 34, chevron 40
DEC = {'fondT': 0, 'imgT': 12, 'lblT': 8, 'lblN': 34, 'imgC': 40, 'btnT': 0}

SUPPRIMES = ['loc_btnVueFiche', 'loc_lblVueJournal', 'loc_rectOnglet', 'loc_btnVueJournal', 'loc_galHist', 'loc_lblHistVide']


def supprime(y, nom):
    m = re.search(rf'^( +)- {nom}:\n', y, re.M)
    assert m, nom
    ind = len(m.group(1))
    lignes = y[m.end():].split('\n')
    n = 0
    for ln in lignes:
        if ln.strip() and len(ln) - len(ln.lstrip()) <= ind:
            break
        n += 1
    fin = m.end() + sum(len(ln) + 1 for ln in lignes[:n])
    return y[:m.start()] + y[fin:]


def retire_prop(y, ctl, prop):
    sp = _spans(y)
    assert (ctl, prop) in sp, (ctl, prop)
    a, b = sp[(ctl, prop)]
    return y[:a] + y[b + 1:]


def _local(y):
    # 1. colHist enrichie, une seule fois, à l'identique dans les trois copies (OnVisible, loc_btnExtra, loc_btnVoir)
    y = rep(y, HIST_ANCIEN, HIST_NOUVEAU, 3)
    # 1 bis. défaut relevé par l'essai (même défaut que T15 sur Scr_Etage) : IfError de la lecture d'étage, branche normale = table
    #        (Clear), branche d'erreur = booléen (Set) ; la branche normale finit maintenant par true (3 copies : OnVisible, loc_btnCharger, loc_btnVoir)
    y = rep(y, ETAGE_ERR, ETAGE_OK, 3)
    # 2. l'onglet Journal disparaît ; « Fiche · n sur m renseignés » devient un titre simple, même place
    for n in SUPPRIMES:
        y = supprime(y, n)
    y = remplace_prop(y, 'loc_lblVueFiche', 'Color', 'gPal.Encre')
    y = remplace_prop(y, 'loc_lblVueFiche', 'FontWeight', 'FontWeight.Semibold')
    y = ajoute_prop(y, 'loc_lblVueFiche', 'Role', 'TextRole.Heading2')
    y = rep_prop(y, 'loc_lblNote', 'Text', 'locVue = "journal", "Journal MIHA et demandes Heloise de V2", ', '')
    y = retire_prop(y, 'loc_galFiche', 'Visible')
    y = rep_prop(y, 'Scr_Local', 'OnVisible', 'UpdateContext({locEdit: false, locVue: "fiche"})', 'UpdateContext({locEdit: false})')
    y = rep_prop(y, 'loc_btnAction', 'OnSelect', 'UpdateContext({locEdit: true, locVue: "fiche"})', 'UpdateContext({locEdit: true})')
    assert 'locVue' not in y
    # 3. plan plus bas de 40 px, trois palettes de 96 px
    assert valeur(y, 'loc_imgPlan', 'Height') == '232' and valeur(y, 'loc_lblPlanOuvrir', 'Y') == '438' and valeur(y, 'loc_rectSepD', 'Y') == '484'
    y = remplace_prop(y, 'loc_imgPlan', 'Height', str(PLAN_H))
    y = remplace_prop(y, 'loc_lblPlanOuvrir', 'Y', str(PLAN_LIEN_Y))
    y = remplace_prop(y, 'loc_rectSepD', 'Y', str(SEP_Y))
    debut, fin = '      - loc_fondTElem:\n', '      - loc_btnCharger:\n'
    assert y.count(debut) == 1 and y.count(fin) == 1
    a, b = y.index(debut), y.index(fin)
    bloc_hist = y[a:b].replace('TElem:', 'THist:').replace('NElem:', 'NHist:').replace('CElem:', 'CHist:')
    assert bloc_hist.count('Hist:') == 6
    y = y[:b] + bloc_hist + y[b:]
    for nom, y0 in PALETTES:
        anc = {'Infl': 500, 'Elem': 628, 'Hist': 628}[nom]
        for k, d in DEC.items():
            ctl = f'loc_{k}{nom}'
            vieux = {'fondT': 0, 'imgT': 18, 'lblT': 14, 'lblN': 42, 'imgC': 50, 'btnT': 0}[k]
            assert valeur(y, ctl, 'Y') == str(anc + vieux), (ctl, valeur(y, ctl, 'Y'))
            y = remplace_prop(y, ctl, 'Y', str(y0 + d))
        for k in ('fondT', 'btnT'):
            assert valeur(y, f'loc_{k}{nom}', 'Height') == '116'
            y = remplace_prop(y, f'loc_{k}{nom}', 'Height', str(PAL_H))
        assert valeur(y, f'loc_lblN{nom}', 'Height') == '60'
        y = remplace_prop(y, f'loc_lblN{nom}', 'Height', str(PAL_RESUME_H))
    # 4. contenu de la palette Historique (même dessin que Éléments)
    y = remplace_prop(y, 'loc_imgTHist', 'Image', 'Ico2C("x_historique", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)')
    y = remplace_prop(y, 'loc_lblTHist', 'Text', '"Historique du local"')
    y = remplace_prop(y, 'loc_lblNHist', 'Text', RESUME)
    y = remplace_prop(y, 'loc_lblNHist', 'Color', f'If({RESUME_CHAUD}, gPal.Chaud, gPal.Encre2)')
    y = remplace_prop(y, 'loc_btnTHist', 'OnSelect', RAZ_FILTRES + 'Navigate(Scr_Historique, ScreenTransition.None)')
    y = remplace_prop(y, 'loc_btnTHist', 'AccessibleLabel', f'"Historique du local : " & {RESUME} & ". Ouvrir la frise"')
    # un local sorti de HEL-ISE garde son historique : seule la saisie en cours bloque la palette
    y = remplace_prop(y, 'loc_btnTHist', 'DisplayMode', 'If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)')
    return y


# Scr_Etage (T15) : défaut « N… » pour « Non » corrigé là où il est né (6 occurrences : 3 lectures x journal, Heloise) ;
# même règle que la page : largeur estimée + 8 % + 12 px, une valeur qui tient dans 72 px n'est jamais coupée ; marge droite à 0
AV_T15 = 'AvantW: Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true)))'
AV_T16 = ('AvantW: With({la: RoundUp(LargeurTexte(a, 10, false) * 1.08, 0) + 12}, '
          'If(la <= 72, la, Min(la, 120, Max(72, 224 - LargeurTexte(b, 10, true)))))')


def _etage(y):
    y = rep(y, AV_T15, AV_T16, 6)
    return ajoute_prop(y, 'eta_lblHistAvant', 'PaddingRight', '0')


TRAITE = {'Scr_Local': _local, 'Scr_Etage': _etage}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    if not f:
        return yaml_txt
    for n in ('colHistBrut', 'colHistVue', 'gHistRub', 'gHistSrc', 'gHistAn', 'HistRubriques', 'loc_fondTHist', 'loc_btnTHist'):
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom déjà pris {n}'
    return f(yaml_txt)


# ================================================================== Scr_Historique
SEL_VUE = ('(IsBlank(gHistRub) || Rubrique = gHistRub) && (IsBlank(gHistSrc) || Source = gHistSrc) && (IsBlank(gHistAn) || An = gHistAn)')
# Avant : largeur estimée + 8 % + 12 px (l'estimation de LargeurTexte est approchée, et un Label garde une marge à droite) ;
# une valeur courte (≤ 72 px ainsi comptés) n'est jamais coupée ; sinon elle cède la place à Après, sans descendre sous 120 px
AVANT_W = ('With({wa: RoundUp(LargeurTexte(Avant, 11, false) * 1.08, 0) + 12, wb: LargeurTexte(Apres, 11, true) + 12}, '
           'If(wa <= 72, wa, Min(wa, Max(120, 382 - wb))))')
VUE = (f'ClearCollect(colHistVue, AddColumns(Filter(colHist, {SEL_VUE}), AvantW, {AVANT_W})); '
       'If(!IsEmpty(colHistVue), Patch(colHistVue, Last(colHistVue), {Fin: true}))')
LU_J, LU_H = 'gJourCle = gCleLocal', 'gHelCle = gCleLocal'
FILTRES_TXT = ('If(IsBlank(gHistRub) && IsBlank(gHistSrc) && IsBlank(gHistAn), "sans filtre", "filtres : " & '
               'Concat(Filter(Table({x: If(IsBlank(gHistRub), "", "rubrique " & gHistRub)}, {x: If(IsBlank(gHistSrc), "", "source " & gHistSrc)}, '
               '{x: If(IsBlank(gHistAn), "", "année " & gHistAn)}), !IsBlank(x)), x, ", "))')
POINT = ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'12\'>'
         '<circle cx=\'6\' cy=\'6\' r=\'4\' fill=\'" & gPal.HxFond & "\' stroke=\'" & gPal.HxAccentTexte & "\' stroke-width=\'2\'/></svg>")')
HL_PAGE = 64
FX, FY, FW, FH = 284, 282, 1066, 470          # frise
LX, LW = 72, 196                              # liste des rubriques


def _chip(P, nom, var, w):
    """Puce d'une galerie horizontale (Source, Année) : même dessin que les disciplines de Scr_Elements."""
    sel = f'{var} = ThisItem.k'
    return [
        {f'{P}_btn{nom}': bouton(0, 0, w - 8, 36, f'=Set({var}, ThisItem.k); {VUE}',
                                 f'=ThisItem.L & If({sel}, ", filtre actif", ", filtrer")', Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_lbl{nom}': lbl('=ThisItem.L', 0, 0, w - 8, 33, 10, f'=If({sel}, gPal.AccentTexte, gPal.Encre)',
                              f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false', PaddingRight='=0')},
        {f'{P}_rect{nom}': rect(8, 33, w - 24, 3, '=gPal.Chaud', Visible=f'={sel}')},
    ]


def scr_historique():
    P = 'his'
    lab_btn = '"Local " & gNav.Local'
    nom_local = "With({n: LookUp(colFiche, k = \"nom\").v}, If(IsBlank(n), \"\", \" · \" & n))"
    vide = 'IsEmpty(colHistVue)'
    non_lu = f'(!({LU_J}) && !({LU_H}))'
    sous = (f'=gCleLocal & {nom_local} & " · " & If({non_lu}, "historique non lu", !({LU_J}), "lecture incomplète : journal MIHA non lu", '
            f'!({LU_H}), "lecture incomplète : Heloise V2 non lu", "journal MIHA et demandes Heloise V2, lecture seule") & '
            'If(CountRows(colHistVue) < CountRows(colHist), " · " & CountRows(colHistVue) & " changements affichés sur " & CountRows(colHist), "")')
    synthese = (
        '=With({n: CountRows(colHist), nm: CountIf(colHist, Source = "MIHA"), au: Distinct(colHist, Qui), p: LookUp(colFiche, k = "pid").v}, Table('
        '{l: "Changements", v: If(n = 0, "aucun", n & " (" & nm & " MIHA, " & (n - nm) & " Heloise V2)"), sep: false}, '
        '{l: "Premier · dernier", v: If(n = 0, "aucun", Last(colHist).Jour & " · " & First(colHist).Jour), sep: true}, '
        '{l: If(CountRows(au) > 1, "Auteurs", "Auteur"), v: If(n = 0, "aucun", Concat(au, Value, ", ")), sep: true}, '
        '{l: "Projet du local · N° FM", v: Coalesce(p, "aucun projet lié"), sep: true}))')
    syn_tpl = [
        {f'{P}_rectSynSep': rect(0, 12, 1, 36, '=gPal.Trait', Visible='=ThisItem.sep')},
        {f'{P}_lblSynL': lbl('=ThisItem.l', 16, 8, 287, 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblSynV': lbl('=ThisItem.v', 16, 26, 287, 26, 13, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Tooltip='=ThisItem.v')},
    ]
    # rubriques : tout est calculé dans Items (comptes, part, image) ; rien par ligne
    rub_items = ('=With({tot: Max(CountRows(colHist), 1)}, Filter(ForAll(HistRubriques As r, With({n: If(IsBlank(r.k), CountRows(colHist), '
                 'CountIf(colHist, Rubrique = r.k))}, {k: r.k, t: r.t, N: n, Part: Round(158 * n / tot, 0), '
                 'Img: Ico2C(r.ico, If(gHistRub = r.k, gPal.HxAccentTexte, gPal.HxEncre2), gPal.HxChaud)})), N > 0 || IsBlank(k)))')
    sel_r = 'gHistRub = ThisItem.k'
    rub_tpl = [
        {f'{P}_btnRub': bouton(0, 0, LW, 40, f'=Set(gHistRub, ThisItem.k); {VUE}',
                               f'=ThisItem.t & ", " & ThisItem.N & If(ThisItem.N > 1, " changements", " changement") & If({sel_r}, ", filtre actif", ", filtrer")',
                               Fill=f'=If({sel_r}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_imgRub': img('=ThisItem.Img', 8, 7, 18, 18)},
        {f'{P}_lblRub': lbl('=ThisItem.t', 34, 2, 136, 26, 10, f'=If({sel_r}, gPal.AccentTexte, gPal.Encre)',
                            f'=If({sel_r}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblRubN': lbl('=ThisItem.N', 170, 2, 22, 26, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right', PaddingRight='=0')},
        {f'{P}_rectRubPart': rect(34, 30, 'ThisItem.Part', 3, f'=If({sel_r}, gPal.Chaud, gPal.Barre)')},
    ]
    src_items = ('=ForAll(Table({k: "", t: "Toutes"}, {k: "MIHA", t: "MIHA"}, {k: "Heloise V2", t: "Heloise V2"}) As s, '
                 '{k: s.k, L: s.t & " · " & If(IsBlank(s.k), CountRows(colHist), CountIf(colHist, Source = s.k))})')
    an_items = ('=Ungroup(Table({r: Table({k: "", L: "Tout · " & CountRows(colHist)})}, '
                '{r: ForAll(Sort(Distinct(colHist, An), Value, SortOrder.Descending) As a, {k: a.Value, L: a.Value & " · " & CountIf(colHist, An = a.Value)})}), r)')
    # frise : une ligne de 64 px ; colonnes date 36, champ 140, avant -> après et motif 372, auteur et référence 784 (aligné à droite)
    frise_tpl = [
        {f'{P}_rectFil': rect(19, 0, 2, f'If(ThisItem.Fin, 13, {HL_PAGE})', '=gPal.Trait')},
        {f'{P}_imgPoint': img('=' + POINT, 14, 7, 12, 12)},
        {f'{P}_lblJour': lbl('=ThisItem.Jour', 36, 4, 96, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblSousL': lbl('=ThisItem.Sous', 36, 26, 96, 18, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblChamp': lbl('=ThisItem.Champ', 140, 4, 220, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Tooltip='=ThisItem.Champ')},
        {f'{P}_lblRubL': lbl('=ThisItem.Rubrique', 140, 26, 220, 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblAvant': lbl('=ThisItem.Avant', 372, 4, 'ThisItem.AvantW', 22, 11, '=gPal.Encre2', Strikethrough='=ThisItem.Avant <> "vide"',
                              Italic='=ThisItem.Avant = "vide"', Wrap='=false', PaddingRight='=0', Tooltip='="Avant : " & ThisItem.Avant')},
        {f'{P}_lblFleche': lbl('="→"', f'{P}_lblAvant.X + {P}_lblAvant.Width + 2', 4, 16, 22, 11, '=gPal.Encre2', Align='=Align.Center')},
        {f'{P}_lblApres': lbl('=ThisItem.Apres', f'{P}_lblFleche.X + 18', 4, f'772 - {P}_lblFleche.X - 18', 22, 11, '=gPal.Encre', '=FontWeight.Semibold',
                              Italic='=ThisItem.Apres = "vide"', Wrap='=false', PaddingRight='=0', Tooltip='="Après : " & ThisItem.Apres')},
        {f'{P}_lblPourquoi': lbl('=ThisItem.Pourquoi', 372, 26, 400, 34, 10, '=gPal.Encre2', Italic='=true', Wrap='=true',
                                 VerticalAlign='=VerticalAlign.Top', Tooltip='=ThisItem.Pourquoi')},
        {f'{P}_lblQui': lbl('=ThisItem.Qui', 784, 4, 256, 22, 11, '=gPal.Encre', Align='=Align.Right', Wrap='=false')},
        {f'{P}_lblRef': lbl('=ThisItem.Ref', 784, 26, 256, 18, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', Tooltip='=ThisItem.Ref')},
    ]
    vide_t = (f'=If({non_lu}, "Historique non lu", IsEmpty(colHist), "Aucun changement enregistré pour ce local", '
              '"Aucun changement ne correspond aux filtres")')
    vide_txt = (f'=If({non_lu}, "Le journal MIHA et les demandes Heloise V2 n\'ont pas pu être lus. Revenez à la fiche du local : elle sera relue.", '
                'IsEmpty(colHist), "Ni le journal MIHA ni les demandes Heloise V2 ne citent le local " & gCleLocal & ".", '
                '"Les filtres choisis (" & ' + FILTRES_TXT + ' & ") ne retiennent aucune ligne.")')
    ch = [
        # Lieu et titre (gabarit de Scr_Elements)
        {f'{P}_btnLocal': bouton(72, 72, f'LargeurTexte({lab_btn}, 11, false) + 54', 40, '=Navigate(Scr_Local, ScreenTransition.None)',
                                 '="Revenir à la fiche du local " & gNav.Local', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgLocal': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblLocal': lbl(f'={lab_btn}', 106, 72, f'LargeurTexte({lab_btn}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTitre': lbl('="Historique du local " & gNav.Local', f'{P}_btnLocal.X + {P}_btnLocal.Width + 20', 62, 560, 36, 21, '=gPal.Encre',
                              '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl(sous, f'{P}_btnLocal.X + {P}_btnLocal.Width + 20', 98, 860, 22, 11,
                             f'=If(!({LU_J}) || !({LU_H}), gPal.Chaud, gPal.Encre2)', Wrap='=false')},
        # Imprimer (même place et même dessin que « Listing A4 » de Scr_Elements)
        {f'{P}_btnImprimer': bouton(W - 32 - 156, 74, 156, 40, '=Navigate(Scr_HistA4, ScreenTransition.None)',
                                    '="Imprimer : fiche A4 de l\'historique affiché, filtres compris"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                    Visible=f'=!{vide}')},
        {f'{P}_imgImprimer': img('=Ico2C("x_imprimer", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)', W - 32 - 156 + 12, 84, 20, 20, Visible=f'=!{vide}')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', W - 32 - 156 + 38, 74, 110, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible=f'=!{vide}', Wrap='=false')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # Résumé : changements, premier et dernier, auteurs, projet
        {f'{P}_galSyn': C('Gallery@2.15.0', {'Items': synthese, 'X': '=72', 'Y': '=140', 'Width': '=1278', 'Height': '=60', 'TemplateSize': '=319',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Surface', 'BorderColor': '=gPal.Trait',
                                             'BorderThickness': '=1', 'AccessibleLabel': '="Résumé de l\'historique du local"'}, syn_tpl, 'Horizontal')},
        # Rubriques (filtre, comptes et part)
        {f'{P}_galRub': C('Gallery@2.15.0', {'Items': rub_items, 'X': f'={LX}', 'Y': '=212', 'Width': f'={LW}', 'Height': '=CountRows(Self.AllItems) * 40',
                                             'TemplateSize': '=40', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                             'BorderThickness': '=0', 'AccessibleLabel': '="Rubriques : nombre de changements et filtre"'}, rub_tpl, 'Vertical')},
        # Source et année
        {f'{P}_lblSrcT': lbl('="Source"', FX, 212, 52, 36, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_galSrc': C('Gallery@2.15.0', {'Items': src_items, 'X': '=340', 'Y': '=212', 'Width': '=336', 'Height': '=36', 'TemplateSize': '=112',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'AccessibleLabel': '="Source : journal MIHA ou demandes Heloise V2"'}, _chip(P, 'Src', 'gHistSrc', 112), 'Horizontal')},
        {f'{P}_lblAnT': lbl('="Année"', 696, 212, 50, 36, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_galAn': C('Gallery@2.15.0', {'Items': an_items, 'X': '=748', 'Y': '=212', 'Width': '=602', 'Height': '=36', 'TemplateSize': '=80',
                                            'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                            'AccessibleLabel': '="Période : année du changement"'}, _chip(P, 'An', 'gHistAn', 80), 'Horizontal')},
        # En-têtes de colonnes de la frise
        {f'{P}_lblCol1': lbl('="Date"', FX + 36, 256, 96, 24, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblCol2': lbl('="Champ · rubrique"', FX + 140, 256, 220, 24, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblCol3': lbl('="Avant → après · motif ou origine"', FX + 372, 256, 400, 24, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblCol4': lbl('="Par · demande ou lot"', FX + 784, 256, 256, 24, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right')},
        {f'{P}_galFrise': C('Gallery@2.15.0', {'Items': '=colHistVue', 'X': f'={FX}', 'Y': f'={FY}', 'Width': f'={FW}', 'Height': f'={FH}',
                                               'TemplateSize': f'={HL_PAGE}', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': f'=!{vide}',
                                               'AccessibleLabel': '="Historique du local, du plus récent au plus ancien"'}, frise_tpl, 'Vertical')},
        # Vide : rien d'enregistré, rien de lu, ou filtres sans résultat
        {f'{P}_lblVideT': lbl(vide_t, FX, 330, FW, 32, 15, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', Visible=f'={vide}',
                              Live='=Live.Polite')},
        {f'{P}_lblVideTexte': lbl(vide_txt, FX + 133, 366, 800, 50, 11, '=gPal.Encre2', Align='=Align.Center', VerticalAlign='=VerticalAlign.Top',
                                  Visible=f'={vide}')},
        {f'{P}_lblEffacer': lbl('="Retirer les filtres"', FX + 433, 420, 200, 32, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Center',
                                TabIndex='=0', OnSelect='=' + RAZ_FILTRES + VUE, Visible=f'={vide} && !IsEmpty(colHist)')},
        # changements écrits dans HEL-ISE dont la ligne de journal attend (idée de la table B) : ils ne sont pas dans la frise
        {f'{P}_lblAttente': lbl('=CountRows(colJournalAttente) & If(CountRows(colJournalAttente) > 1, " changements écrits", " changement écrit") & '
                                '" dans HEL-ISE attendent leur ligne de journal : « Réécrire le journal » sur la fiche."', LX, 628, LW, 112, 10,
                                '=gPal.Chaud', VerticalAlign='=VerticalAlign.Bottom', Visible='=!IsEmpty(colJournalAttente)', Live='=Live.Polite')},
    ] + statut(P, 32, 128) + T.entete(P, [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'),
                                          (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
                                          (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
                                          ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
                                          ('"Local " & gNav.Local', '=Navigate(Scr_Local, ScreenTransition.None)'),
                                          ('"Historique"', None)]) + T.rail(P, 'true', False)
    vis = T.ecran_vis('Set(gRail, false)', VUE)
    return miha.emit_screen('Scr_Historique', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ================================================================== Scr_HistA4 (fiche A4, modèle Scr_FicheInfl + pagination de Scr_Bordereau)
R4, Y4, HL4 = 15, 278, 28           # lignes par page, première ligne, hauteur
LIGNES4 = f'LastN(FirstN(colHistVue, locPage * {R4}), Max(0, Min({R4}, CountRows(colHistVue) - (locPage - 1) * {R4})))'
# colonnes : (titre, x, largeur, texte, taille, style)
COLS4 = [('Date', 40, 112, 'ThisItem.Quand', 10, 'n'), ('Rubrique', 152, 100, 'ThisItem.Rubrique', 10, 'n'),
         ('Champ', 252, 140, 'ThisItem.Champ', 10, 'g'), ('Avant', 392, 200, 'ThisItem.Avant', 10, 'avant'),
         ('Après', 592, 200, 'ThisItem.Apres', 10, 'g'), ('Par', 792, 120, 'ThisItem.Qui', 10, 'n'),
         ('Motif · origine', 912, 284, 'ThisItem.Pourquoi', 9, 'n'), ('Demande · lot', 1196, 130, 'ThisItem.Ref', 9, 'n')]
IDENT4 = FI.IDENT[:5] + [('Type de local', FI.VAL('type')), ('Projet · N° FM', 'LookUp(colFiche, k = "pid").v'),
                         ('Auteurs', 'Concat(Distinct(colHistVue, Qui), Value, ", ")')]


def scr_hist_a4():
    P = 'hia'
    outils = [  # barre d'outils de Scr_Bordereau, masquée à l'impression
        {f'{P}_rectOutils': rect(0, 0, W, 44, '=gPal.Marque', Visible='=!locImpr')},
        {f'{P}_btnRetour': bouton(12, 4, 132, 36, '=Navigate(Scr_Historique, ScreenTransition.None)', '="Revenir à l\'historique du local"',
                                  HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr')},
        {f'{P}_imgRetour': img('=IcoSvg("retour", "#FFFFFF", false)', 22, 14, 16, 16, Visible='=!locImpr')},
        {f'{P}_lblRetour': lbl('="Historique"', 46, 4, 90, 36, 11, '=gPal.Blanc', Visible='=!locImpr')},
        {f'{P}_lblConseil': lbl('="Imprimer en A4 paysage, « Ajuster à la page », marges minimales. Une page d\'écran par impression."',
                                160, 4, 640, 36, 10, '=gPal.Blanc', Visible='=!locImpr', Wrap='=false')},
        {f'{P}_btnPrec': bouton(860, 4, 36, 36, '=UpdateContext({locPage: Max(1, locPage - 1)})', '="Page précédente"',
                                HoverFill='=gPal.MarqueSurvol', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr && locPages > 1 && locPage > 1')},
        {f'{P}_lblPrec': lbl('="‹"', 860, 4, 36, 36, 18, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr && locPages > 1 && locPage > 1')},
        {f'{P}_lblPages': lbl('="Page " & locPage & " / " & locPages', 900, 4, 120, 36, 11, '=gPal.Blanc', Align='=Align.Center',
                              Visible='=!locImpr && locPages > 1')},
        {f'{P}_btnSuiv': bouton(1024, 4, 36, 36, '=UpdateContext({locPage: Min(locPages, locPage + 1)})', '="Page suivante"',
                                HoverFill='=gPal.MarqueSurvol', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr && locPages > 1 && locPage < locPages')},
        {f'{P}_lblSuiv': lbl('="›"', 1024, 4, 36, 36, 18, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr && locPages > 1 && locPage < locPages')},
        {f'{P}_btnImprimer': bouton(1196, 4, 158, 36, '=UpdateContext({locImpr: true}); Print()', '="Imprimer cette page de l\'historique"',
                                    Fill='=gPal.Blanc', HoverFill='=gPal.Blanc', PressedFill='=gPal.Blanc', FocusedBorderColor='=gPal.Chaud',
                                    Visible='=!locImpr')},
        {f'{P}_imgImprimer': img('=Ico2C("x_imprimer", gPal.HxMarque, gPal.HxChaud)', 1208, 12, 20, 20, Visible='=!locImpr')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', 1234, 4, 110, 36, 11, '=gPal.Marque', '=FontWeight.Semibold', Visible='=!locImpr')},
        {f'{P}_tmrImpr': C('Timer@2.1.0', {'Duration': '=4000', 'Start': '=locImpr', 'AutoStart': '=false', 'Repeat': '=false',
                                            'OnTimerEnd': '=UpdateContext({locImpr: false})', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]
    resume = ('="Journal MIHA et demandes Heloise V2 · " & With({n: CountRows(colHistVue), t: CountRows(colHist)}, If(n = 0, "aucun changement", '
              'n & If(n > 1, " changements", " changement") & If(n < t, " sur " & t, "") & " du " & Last(colHistVue).Jour & " au " & First(colHistVue).Jour)) & '
              '" · " & ' + FILTRES_TXT)
    feuille = [
        {f'{P}_lblMarque': lbl('="HELORA · MIHA · HISTORIQUE DU LOCAL"', 40, 54, 500, 20, 10, cv(ACCENT), '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblTitre': lbl('="Historique du local " & gCleLocal', 40, 74, 900, 34, 18, cv(ENCRE), '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblRef': lbl(resume, 40, 106, 940, 20, 10, cv(ENCRE2), Wrap='=false')},
        {f'{P}_lblEdite': lbl('="Édité le " & Text(locEdite, "dd/mm/yyyy à hh:mm") & Char(10) & "par " & User().FullName & Char(10) & '
                              '"Page " & locPage & " / " & locPages', 1000, 56, 326, 72, 10, cv(ENCRE2), Align='=Align.Right',
                              VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_rectTitreBord': rect(40, 132, 1286, 2, cv(ACCENT))},
    ]
    for i, (lib, val) in enumerate(IDENT4):
        x, y = 40 + (i % 4) * 322, 142 + (i // 4) * 46
        feuille += [
            {f'{P}_lblIdL{i}': lbl(f'="{lib}"', x, y, 314, 16, 9, cv(ENCRE2), Wrap='=false')},
            {f'{P}_lblIdV{i}': lbl('=Coalesce(' + val + ', "non renseigné")', x, y + 16, 314, 22, 11, cv(ENCRE), '=FontWeight.Semibold', Wrap='=false',
                                   Tooltip='=' + val)},
        ]
    feuille += [
        {f'{P}_rectIdBord': rect(40, 236, 1286, 1, cv(TRAIT))},
        {f'{P}_rectEnTete': rect(40, 250, 1286, 28, cv(ENCRE))},
    ]
    for i, (titre, x, w, texte, taille, st) in enumerate(COLS4):
        feuille.append({f'{P}_lblT{i}': lbl(f'="{titre}"', x + 6, 250, w - 6, 28, 10, cv(BLANC), '=FontWeight.Semibold', Wrap='=false',
                                             VerticalAlign='=VerticalAlign.Middle')})
    tpl = [{f'{P}_rectSep': rect(0, HL4 - 1, 'Parent.TemplateWidth', 1, cv(TRAIT))}]
    for i, (titre, x, w, texte, taille, st) in enumerate(COLS4):
        kw = dict(Wrap='=true', VerticalAlign='=VerticalAlign.Middle', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=2')
        couleur, poids = cv(ENCRE), '=FontWeight.Normal'
        if st == 'g':
            poids = '=FontWeight.Semibold'
        if st == 'avant':
            couleur = cv(ENCRE2)
            kw.update(Strikethrough='=ThisItem.Avant <> "vide"', Italic='=ThisItem.Avant = "vide"')
        if titre == 'Après':
            kw.update(Italic='=ThisItem.Apres = "vide"')
        tpl.append({f'{P}_lblC{i}': lbl('=' + texte, x - 40 + 6, 0, w - 6, HL4, taille, couleur, poids, **kw)})
    feuille += [
        {f'{P}_galLignes': C('Gallery@2.15.0', {'Items': '=' + LIGNES4, 'X': '=40', 'Y': f'={Y4}', 'Width': '=1286', 'Height': f'={R4 * HL4}',
                                                'TemplateSize': f'={HL4}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': cv(BLANC),
                                                'BorderThickness': '=0', 'AccessibleLabel': '="Historique du local, du plus récent au plus ancien"'}, tpl, 'Vertical')},
        {f'{P}_lblVide': lbl('="Aucun changement à imprimer."', 40, Y4 + 10, 1286, 30, 12, cv(ENCRE2), Visible='=IsEmpty(colHistVue)')},
        {f'{P}_lblLegende': lbl('="Valeur barrée : valeur avant le changement ; en gras : valeur après. Heloise V2 : demande de changement de nom ou de service '
                                'faite dans l\'ancienne application (date sans heure)."', 40, Y4 + R4 * HL4 + 6, 1286, 20, 9, cv(ENCRE2), Wrap='=false')},
        {f'{P}_rectPied': rect(40, 730, 1286, 1, cv(TRAIT))},
        {f'{P}_lblSource': lbl('="Sources : listes SharePoint « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le " & '
                               'Text(gFicheQuand, "dd/mm/yyyy à hh:mm") & ". Document généré par MIHA, sans valeur contractuelle."', 40, 734, 900, 28, 9, cv(ENCRE2), Wrap='=false')},
        {f'{P}_lblVisa': lbl('="Visa : ................................................"', 1000, 734, 326, 28, 10, cv(ENCRE2), Align='=Align.Right')},
    ]
    vis = T.ecran_vis('Set(gRail, false)', f'UpdateContext({{locPage: 1, locImpr: false, locPages: Max(1, RoundUp(CountRows(colHistVue) / {R4}, 0)), locEdite: Now()}})')
    return miha.emit_screen('Scr_HistA4', {'Properties': {'Fill': cv(BLANC), 'OnVisible': vis}, 'Children': feuille + outils})


def nouveaux():
    """Les deux écrans passent par l'émission du générateur, voile de chargement de T13 C compris (installé par miha_t13.ecrans()) :
    Scr_Historique le reçoit comme Scr_Elements (la recherche « Aller à » de l'en-tête lit l'index) ; Scr_HistA4 en est exclu comme les
    deux autres fiches imprimables (ensemble SANS de chargement.py, complété en mémoire, sans toucher au fichier)."""
    import chargement as CH
    if getattr(miha._emit_screen, '__name__', '') != 'emet':
        CH.installe()
    CH.SANS.add('Scr_HistA4')
    CH.MSG_ECRAN.setdefault('Scr_Historique', "Préparation de l'historique")
    return [('Scr_Historique', scr_historique()), ('Scr_HistA4', scr_hist_a4())]
