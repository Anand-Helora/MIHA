"""MIHA, T16, fusion F : palette « Historique du local » sur Scr_Local, page Scr_Historique, fiche A4 Scr_HistA4.

Fusion des tables A et B selon rounds/T16/ARBITRAGE.md. Appliqué après rounds/T15/F/t15.py, dans l'ordre de tools/miha_t15.py :
miha_t13 -> optim T14 -> types IfError -> t15_c -> t15 -> T16 (ce module) -> bloc |-.
Expose :
  ecran(nom, yaml) -> yaml     post-traitement exact (assert sur chaque remplacement) de Scr_Local, Scr_Etage, Scr_Elements, Scr_Bordereau ;
  formules(en) -> en           icônes x_historique, x_heloise, x_imprimer dans Icones2C ; table HistRubriques ; UDF CoupeTexte ;
  nouveaux() -> [(nom, yaml)]  Scr_Historique et Scr_HistA4, émis par le générateur (voile de chargement de T13 C pour la page).
Aucune lecture SharePoint nouvelle : la palette, la page et la fiche A4 lisent colHist (préparée une fois, dans les trois copies de
la lecture de la fiche) et colHistVue (vue filtrée préparée par la page). Syntaxe en-US.
"""
import importlib.util
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T14/F', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
import optim as O  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, METIER, POLE_NOM, SITE_NOM, fx_str  # noqa: E402
import fiche_infl as FI  # noqa: E402

rep, _spans = O.rep, O._spans

# ====================================================================== noms introduits (vérifiés libres)
NOUVEAUX_ECRANS = ('Scr_Historique', 'Scr_HistA4')
NOUVEAUX_LOCAL = ('loc_fondTHist', 'loc_imgTHist', 'loc_lblTHist', 'loc_lblNHist', 'loc_imgCHist', 'loc_btnTHist')
NOUVEAUX_VARS = ('gHistF', 'colHistBrut', 'colHistVue')
NOUVEAUX_FX = ('HistRubriques', 'CoupeTexte', 'x_historique', 'x_heloise', 'x_imprimer')
# décision 1 : liste de A (les 6 contrôles et les 4 enfants de loc_galHist)
SUPPRIMES = ('loc_btnVueFiche', 'loc_lblVueJournal', 'loc_rectOnglet', 'loc_btnVueJournal', 'loc_galHist', 'loc_lblHistVide')
ENFANTS_SUPPRIMES = ('loc_rectHSep', 'loc_lblHQuand', 'loc_lblHQuoi', 'loc_lblHPourquoi')


# ====================================================================== outils YAML (exacts, assert) : ceux de la table B
def _ligne_prop(ind, k, v):
    if any(c in v for c in ':#"\''):
        return [f'{" " * ind}{k}: |-', f'{" " * (ind + 2)}={v}']
    return [f'{" " * ind}{k}: ={v}']


def valeur(y, ctl, prop):
    a, b = _spans(y)[(ctl, prop)]
    t = y[a:b].split(':', 1)[1].strip()
    if t.startswith('|'):
        t = ' '.join(l.strip() for l in t.split('\n')[1:])
    assert t.startswith('='), (ctl, prop)
    return t[1:]


def remplace_prop(y, ctl, prop, fx, avant=None):
    sp = _spans(y)
    assert (ctl, prop) in sp, (ctl, prop)
    if avant is not None:
        assert valeur(y, ctl, prop) == avant, (ctl, prop, valeur(y, ctl, prop))
    a, b = sp[(ctl, prop)]
    ind = len(y[a:b]) - len(y[a:b].lstrip())
    return y[:a] + '\n'.join(_ligne_prop(ind, prop, fx)) + y[b:]


def retire_prop(y, ctl, prop, avant):
    assert valeur(y, ctl, prop) == avant, (ctl, prop)
    a, b = _spans(y)[(ctl, prop)]
    assert y[b] == '\n'
    return y[:a] + y[b + 1:]


def ajoute_prop(y, ctl, prop, fx):
    assert (ctl, prop) not in _spans(y), (ctl, prop)
    m = re.search(rf'\n(\s+)- {ctl}:\n\s+Control: [^\n]+\n(?:\s+Variant: [^\n]+\n)?(\s+)Properties:\n', y)
    assert m, ctl
    return y[:m.end()] + '\n'.join(_ligne_prop(len(m.group(2)) + 2, prop, fx)) + '\n' + y[m.end():]


def supprime(y, ctl):
    """Retire le bloc d'un contrôle (enfants compris)."""
    m = list(re.finditer(rf'^(\s+)- {ctl}:\n', y, re.M))
    assert len(m) == 1, ctl
    ind, debut, fin = len(m[0].group(1)), m[0].start(), m[0].end()
    for ln in y[m[0].end():].split('\n'):
        if ln.strip() and len(ln) - len(ln.lstrip()) <= ind:
            break
        fin += len(ln) + 1
    return y[:debut] + y[fin:]


# ====================================================================== App.Formulas
# Même charte que rounds/T13/A/icones.md : grille 24, trait 1,5, un seul détail chaud.
ICONES = [
    ('x_historique', 'M3.75 12a8.25 8.25 0 1 0 2.4-5.85L3.75 8.5M3.75 4.25V8.5H8', 'M12 7.75V12l2.75 1.75'),   # horloge (A)
    ('x_heloise', 'M4 8h16l-3.5-3.5', 'M20 16H4l3.5 3.5'),                                               # échange (A), rubrique Heloise
    ('x_imprimer', 'M7 9V3.75h10V9M7 17H4.5V9h15v8H17M7 13.5h10v6.75H7z', 'M9.5 16.75h5'),               # imprimante (B)
]
# (valeur de la colonne Rubrique, libellé de la liste, icône Ico2C) ; "" = toutes
RUBRIQUES = [('', 'Toutes les rubriques', 'x_historique'), ('Identité', 'Identité', 'r_identite'), ('Dimensions', 'Dimensions', 'r_dimensions'),
             ('Usage', 'Usage', 'r_usage'), ('Technique', 'Technique', 'r_technique'), ('Sécurité', 'Sécurité', 'r_securite'),
             ('Projet', 'Projet', 'r_projet'), ('Influences externes', 'Influences externes', 'influences'),
             ('Nom et service Heloise', 'Nom, service Heloise', 'x_heloise'), ('Autre', 'Autre', 'x_historique')]
COUPE_TEXTE = ('CoupeTexte(t: Text, taille: Number, w: Number): Text = With({l: LargeurTexte(t, taille, false)}, '
               'If(l <= w, t, Left(t, Max(1, RoundDown(Len(t) * (w - 8) / l, 0))) & "…"));')
CADENAS = re.compile(r'(  \{k: "cadenas", d: "[^"]*", a: "[^"]*"\})\n\);')


def formules(en):
    for n in NOUVEAUX_FX + NOUVEAUX_VARS + NOUVEAUX_ECRANS:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    assert len(CADENAS.findall(en)) == 1, 'Icones2C : ligne cadenas introuvable'
    lignes = ''.join(f',\n  {{k: {fx_str(k)}, d: {fx_str(d)}, a: {fx_str(a)}}}' for k, d, a in ICONES)
    en = CADENAS.sub(lambda m: m.group(1) + lignes + '\n);', en)
    table = 'HistRubriques = Table(\n  ' + ',\n  '.join(f'{{k: {fx_str(k)}, t: {fx_str(t)}, ico: {fx_str(i)}}}' for k, t, i in RUBRIQUES) + '\n);'
    return (en + '\n//=========== T16 : historique du local (palette, page Scr_Historique, fiche A4 Scr_HistA4) ===========\n'
            + table + '\n' + COUPE_TEXTE + '\n')


# ====================================================================== colHist : préparée une fois (3 copies identiques sur Scr_Local)
HIST_ANCIEN = (
    "ClearCollect(colHist, ForAll(colJournal, {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy hh:mm\"), Qui: 'Créé par'.DisplayName, "
    'Quoi: Champ & " : " & Coalesce(Avant, "vide") & " → " & Coalesce(Apres, "vide"), '
    'Pourquoi: Origine & If(IsBlank(Motif), "", " · " & Motif) & If(IsBlank(Demande), "", " · demande " & Demande)})); '
    "Collect(colHist, ForAll(Filter(colHelDet, !StartsWith(ID_Request, \"M\")), {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy\"), Qui: 'Créé par'.DisplayName, "
    "Quoi: \"Nom : \" & Room_Name & \" → \" & Room_Projete & \" · Service : \" & Service_Name & \" → \" & 'Service_Projeté', "
    'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))')

# décision 4 : colonnes de B (18) plus Id et An de A, plus Projet (ajout d'Anand, 16 h 45 : colonne de recherche du journal ; vide pour Heloise) ; même ordre pour les deux sources (l'essai le vérifie dans les 3 copies)
COLONNES = ('Id', 'Tri', 'Quand', 'Jour', 'Heure', 'An', 'Qui', 'Champ', 'Avant', 'Apres', 'Rubrique', 'Source', 'Origine', 'Motif',
            'Demande', 'Lot', 'Ref', 'Contexte', 'Quoi', 'Pourquoi', 'Projet')
CU = "Changement d'utilisation"
# Rubrique : influences (libellé « Influence … » ou origine) ; sinon libellé du journal -> rub (colFiche) -> libellé du titre ; sinon « Autre ».
# Les changements d'utilisation faits dans MIHA (« Nom du local », « Service ») restent donc en Identité (décision 4).
J_RUB = ('If(StartsWith(j.Champ, "Influence") || j.Origine = "Influences externes", "Influences externes", '
         'With({r: LookUp(colFiche, lib = j.Champ && typ <> "titre", rub)}, Coalesce(LookUp(colFiche, k = r && typ = "titre", lib), "Autre")))')
# Motif ou origine (règle T15 : l'origine n'est écrite que pour « Changement d'utilisation ») ; la demande va dans Ref, pas répétée ici
J_POURQUOI = f'If(j.Origine = "{CU}", "{CU}" & If(IsBlank(j.Motif), "", " · " & j.Motif), Coalesce(j.Motif, j.Origine))'
J_REF = 'If(!IsBlank(j.Demande), "demande " & j.Demande, IsBlank(j.Lot), "", "lot " & j.Lot)'
# Contexte du dernier changement (palette, ligne 3) : demande Heloise, sinon catégorie du motif ; « Autre » : la précision saisie ; sinon origine
J_CONTEXTE = ('With({m: First(Split(j.Motif, " : ")).Value}, If(!IsBlank(j.Demande), "Demande Heloise " & j.Demande, '
              'IsBlank(j.Motif), Coalesce(j.Origine, ""), m = "Autre", Coalesce(Trim(Mid(j.Motif, Len(m) + 4)), "Autre"), m))')


def _rec(**kv):
    assert tuple(kv) == COLONNES, tuple(kv)
    return '{' + ', '.join(f'{k}: {v}' for k, v in kv.items()) + '}'


J_REC = _rec(Id='"J" & j.ID', Tri="j.'Créé'", Quand="Text(j.'Créé', \"dd/mm/yyyy hh:mm\")", Jour="Text(j.'Créé', \"dd/mm/yyyy\")",
             Heure="Text(j.'Créé', \"hh:mm\")", An="Text(j.'Créé', \"yyyy\")", Qui="j.'Créé par'.DisplayName", Champ='j.Champ',
             Avant='a', Apres='b', Rubrique=J_RUB, Source='"MIHA"', Origine='j.Origine', Motif='j.Motif', Demande='j.Demande', Lot='j.Lot',
             Ref=J_REF, Contexte=J_CONTEXTE, Quoi='j.Champ & " : " & a & " → " & b', Pourquoi=J_POURQUOI, Projet='j.Projet.Value')
# Heloise V2 : seulement ce qui change (nom, service ; les deux si les deux ou aucun ne changent), « vide » morceau par morceau
H_CHAMP = 'If(dn = ds, "Nom et service", ds, "Service", "Nom du local")'
H_AV = 'If(dn = ds, rn & " · " & sn, ds, sn, rn)'
H_AP = 'If(dn = ds, rp & " · " & sp, ds, sp, rp)'
H_REC = _rec(Id='"H" & h.ID', Tri="h.'Créé'", Quand="Text(h.'Créé', \"dd/mm/yyyy\")", Jour="Text(h.'Créé', \"dd/mm/yyyy\")", Heure='""',
             An="Text(h.'Créé', \"yyyy\")", Qui="h.'Créé par'.DisplayName", Champ=H_CHAMP, Avant=H_AV, Apres=H_AP,
             Rubrique='"Nom et service Heloise"', Source='"Heloise V2"', Origine='"Demande Heloise"', Motif='""', Demande='h.ID_Request',
             Lot='""', Ref='"demande " & h.ID_Request', Contexte='"Demande Heloise " & h.ID_Request',
             Quoi=f'{H_CHAMP} & " : " & {H_AV} & " → " & {H_AP}', Pourquoi='"Demande Heloise (V2)"', Projet='""')
HIST_NOUVEAU = (
    'ClearCollect(colHistBrut, ForAll(colJournal As j, With({a: Coalesce(j.Avant, "vide"), b: Coalesce(j.Apres, "vide")}, ' + J_REC + '))); '
    # ECC D4 : une demande Heloise où ni le nom ni le service ne changent n'est ni affichée ni comptée
    'Collect(colHistBrut, ForAll(Filter(colHelDet, !StartsWith(ID_Request, "M") && (Coalesce(Room_Name, "") <> Coalesce(Room_Projete, "") || '
    "Coalesce(Service_Name, \"\") <> Coalesce('Service_Projeté', \"\"))) As h, "
    "With({rn: Coalesce(h.Room_Name, \"vide\"), sn: Coalesce(h.Service_Name, \"vide\"), rp: Coalesce(h.Room_Projete, \"vide\"), "
    "sp: Coalesce(h.'Service_Projeté', \"vide\")}, With({dn: rn <> rp, ds: sn <> sp}, " + H_REC + ')))); '
    'ClearCollect(colHist, SortByColumns(colHistBrut, "Tri", SortOrder.Descending)); Clear(colHistBrut)')

# décision 9 : IfError de la lecture d'étage (3 copies) : les deux branches finissent par un booléen
ETAGE_KO = 'Clear(colTmp), Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser."))'
ETAGE_OK = 'Clear(colTmp); true, Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser."); false)'

# ====================================================================== palette « Historique du local » (décision 3)
JO, HO = 'gJourCle = gCleLocal', 'gHelCle = gCleLocal'
LARGE = 200   # largeur estimée d'une ligne du résumé : étiquette de 220 (marge droite 0) avec la marge d'estimation de 10 % (ECC D3)
# ECC D2 : tant que la fiche du local courant n'est pas prête (lecture en cours, gFicheCle pas encore reposée), ni l'historique du local
# précédent ni une alerte « incomplet » : « Lecture de l'historique… ». gFicheCle est vidée avant le Concurrent et reposée après colHist.
LIT = "!IsBlank(gCharge) && gFicheCle <> gCleLocal"
# ECC D3 : chaque ligne tient avec la marge d'estimation de 10 % (200 x 1,1 = 220) ; ligne 1 : repli « 14 changements · 000001 »
RESUME = (
    'If(' + LIT + ', "Lecture de l\'historique…", '
    'With({jl: ' + JO + ', hl: ' + HO + ', n: CountRows(colHist), d: First(colHist)}, With({p: Coalesce(d.Projet, gLoc.Project_Info.Value)}, '
    'If(!jl && !hl, If(IsBlank(gCharge), "Historique non lu" & Char(10) & "Rouvrez le local pour relire", "Lecture de l\'historique…"), '
    'With({x: If(!jl, "incomplet : journal non lu", !hl, "incomplet : Heloise V2 non lu", ""), '
    'pj: If(IsBlank(p), "sans projet", "projet " & p), c: n & If(n > 1, " changements", " changement")}, '
    'If(n = 0, "Aucun changement enregistré" & Char(10) & Coalesce(x, "journal MIHA et Heloise V2") & Char(10) & '
    f'CoupeTexte(pj, 11, {LARGE}), '
    f'With({{l1: c & " · " & pj}}, If(LargeurTexte(l1, 11, false) <= {LARGE}, l1, CoupeTexte(c & " · " & If(IsBlank(p), "sans projet", p), 11, {LARGE}))) '
    '& Char(10) & '
    f'CoupeTexte(d.Jour & " · " & d.Qui, 11, {LARGE}) & Char(10) & '
    f'CoupeTexte(Coalesce(x, d.Contexte), 11, {LARGE})))))))')
RESUME_CHAUD = f'If(({JO} && {HO}) || !IsBlank(gCharge), gPal.Encre2, gPal.Chaud)'
F_VIDE = '{Rub: "", Src: "", An: ""}'
OUVRIR = f'Set(gHistF, {F_VIDE}); Navigate(Scr_Historique, ScreenTransition.None)'

# ====================================================================== géométrie de la colonne de droite (décision 2)
PLAN_H, LIEN_Y, SEP_Y = 192, 398, 428
PAL_Y, PAL_H = {'Infl': 440, 'Elem': 544, 'Hist': 648}, 96
# décalages dans une palette : fond et bouton 0 ; icône +12 et titre +8 (centres à 5 px, comme v7) ; résumé +30, h 64 ; chevron +40
DEC = {'fondT': 0, 'imgT': 12, 'lblT': 8, 'lblN': 30, 'imgC': 40, 'btnT': 0}
DEC_V7 = {'fondT': 0, 'imgT': 18, 'lblT': 14, 'lblN': 42, 'imgC': 50, 'btnT': 0}
RES_H = 64


def _local(y):
    # 1. plus de vue « journal » (décision 1)
    y = rep(y, 'UpdateContext({locEdit: false, locVue: "fiche"})', 'UpdateContext({locEdit: false})')
    y = rep(y, 'UpdateContext({locEdit: true, locVue: "fiche"})', 'UpdateContext({locEdit: true})')
    for c in SUPPRIMES:
        y = supprime(y, c)
    y = remplace_prop(y, 'loc_lblVueFiche', 'Color', 'gPal.Encre', 'If(locVue <> "journal", gPal.Encre, gPal.Encre2)')
    y = remplace_prop(y, 'loc_lblVueFiche', 'FontWeight', 'FontWeight.Semibold', 'If(locVue <> "journal", FontWeight.Semibold, FontWeight.Normal)')
    y = remplace_prop(y, 'loc_lblVueFiche', 'Width', '340', '214')       # la place de l'onglet est libre (B) ; X, Y, Height, Text inchangés
    y = ajoute_prop(y, 'loc_lblVueFiche', 'Role', 'TextRole.Heading2')
    y = ajoute_prop(y, 'loc_lblVueFiche', 'Wrap', 'false')
    note = valeur(y, 'loc_lblNote', 'Text')
    y = remplace_prop(y, 'loc_lblNote', 'Text', rep(note, ', locVue = "journal", "Journal MIHA et demandes Heloise de V2"', ''))
    y = retire_prop(y, 'loc_galFiche', 'Visible', 'locVue <> "journal"')
    assert 'locVue' not in y
    # 2. colHist enrichie, 3 copies (OnVisible, loc_btnExtra, loc_btnVoir) ; 2 bis. IfError de la lecture d'étage, 3 copies
    y = rep(y, HIST_ANCIEN, HIST_NOUVEAU, 3)
    y = rep(y, ETAGE_KO, ETAGE_OK, 3)
    # 3. colonne de droite : plan 192, lien 398, séparateur 428, trois palettes de 96 à 440, 544, 648
    y = remplace_prop(y, 'loc_imgPlan', 'Height', str(PLAN_H), '232')
    y = remplace_prop(y, 'loc_lblPlanOuvrir', 'Y', str(LIEN_Y), '438')
    y = remplace_prop(y, 'loc_rectSepD', 'Y', str(SEP_Y), '484')
    debut, fin = '      - loc_fondTElem:\n', '      - loc_btnCharger:\n'
    assert y.count(debut) == 1 and y.count(fin) == 1
    a, b = y.index(debut), y.index(fin)
    bloc_hist = y[a:b].replace('TElem:', 'THist:').replace('NElem:', 'NHist:').replace('CElem:', 'CHist:')
    assert bloc_hist.count('Hist:') == 6 and 'THist' not in y
    y = y[:b] + bloc_hist + y[b:]                       # même dessin que Éléments, placé après lui (bouton au premier plan)
    for nom, y0 in PAL_Y.items():
        anc = {'Infl': 500, 'Elem': 628, 'Hist': 628}[nom]
        for k, d in DEC.items():
            y = remplace_prop(y, f'loc_{k}{nom}', 'Y', str(y0 + d), str(anc + DEC_V7[k]))
        for k in ('fondT', 'btnT'):
            y = remplace_prop(y, f'loc_{k}{nom}', 'Height', str(PAL_H), '116')
        y = remplace_prop(y, f'loc_lblN{nom}', 'Height', str(RES_H), '60')
    # 4. contenu de la palette Historique
    y = remplace_prop(y, 'loc_imgTHist', 'Image', 'Ico2C("x_historique", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)')
    y = remplace_prop(y, 'loc_lblTHist', 'Text', '"Historique du local"', '"Éléments"')
    y = remplace_prop(y, 'loc_lblNHist', 'Text', RESUME)
    y = remplace_prop(y, 'loc_lblNHist', 'Color', RESUME_CHAUD, 'gPal.Encre2')
    y = ajoute_prop(y, 'loc_lblNHist', 'PaddingRight', '0')
    y = remplace_prop(y, 'loc_btnTHist', 'OnSelect', OUVRIR, 'Navigate(Scr_Elements, ScreenTransition.None)')
    y = remplace_prop(y, 'loc_btnTHist', 'AccessibleLabel', f'"Historique du local : " & Substitute({RESUME}, Char(10), ", ") & ". Ouvrir l\'historique"')
    # l'historique d'un local sorti de HEL-ISE reste consultable : seule la saisie en cours bloque la palette
    y = remplace_prop(y, 'loc_btnTHist', 'DisplayMode', 'If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)',
                      'If(locEdit || IsBlank(gLocalID), DisplayMode.Disabled, DisplayMode.Edit)')
    return y


# ====================================================================== Scr_Etage : défaut T15 « N… » pour « Non » (décision 9, règle de B)
AV_T15 = 'AvantW: Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true)))'
AV_T16 = 'AvantW: With({la: RoundUp(LargeurTexte(a, 10, false) * 1.1, 0) + 6}, If(la <= 92, la, Min(la, 120, Max(92, 224 - LargeurTexte(b, 10, true)))))'


def _etage(y):
    y = rep(y, AV_T15, AV_T16, 6)        # 3 lectures x (journal, Heloise)
    return ajoute_prop(y, 'eta_lblHistAvant', 'PaddingRight', '0')


# ====================================================================== icônes vides existantes (décision 8)
def _elements(y):
    return remplace_prop(y, 'ele_imgListing', 'Image', 'Ico2C("x_imprimer", gPal.HxAccentTexte, gPal.HxChaud)',
                         'IcoSvg("rapports", gPal.HxAccentTexte, false)')


def _bordereau(y):
    return remplace_prop(y, 'bor_imgImprimer', 'Image', 'Ico2C("x_imprimer", gPal.HxMarque, gPal.HxChaud)', 'IcoSvg("pdf", gPal.HxMarque, false)')


# ====================================================================== ajout d'Anand (16 h 45) : colonne Projet du journal (recherche vers
# « Liste des projets », Title affiché). Toute ligne écrite porte le projet du local au moment du changement ; même schéma partout.
PROJET_FICHE = 'If(IsBlank(gProjetID), Blank(), {Id: gProjetID, Value: gLoc.Project_Info.Value})'
PROJET_UTIL = 'If(IsBlank(r.Project_Info.Id), Blank(), {Id: r.Project_Info.Id, Value: r.Project_Info.Value})'   # r : le local patché
J_FIN_RELIRE, J_FIN_UTIL = 'Lot: lot, Demande: ""}', 'Lot: lot, Demande: num}'


def _relire(y):
    # les deux constructions de colJournalAttente (changements de la fiche, influences) : Scr_Local et Scr_Influences réécrivent cette
    # collection telle quelle (« Réécrire le journal »), elles n'ont donc rien à changer
    return rep(y, J_FIN_RELIRE, J_FIN_RELIRE[:-1] + f', Projet: {PROJET_FICHE}}}', 2)


def _utilisation(y):
    # changement d'utilisation : deux lignes (nom, service) par local, chacune avec le projet de ce local (r, renvoyé par le Patch)
    return rep(y, J_FIN_UTIL, J_FIN_UTIL[:-1] + f', Projet: {PROJET_UTIL}}}', 2)


TRAITE = {'Scr_Local': _local, 'Scr_Etage': _etage, 'Scr_Elements': _elements, 'Scr_Bordereau': _bordereau, 'Scr_Relire': _relire,
          'Scr_Utilisation': _utilisation}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    if not f:
        return yaml_txt
    for n in NOUVEAUX_LOCAL + NOUVEAUX_VARS + NOUVEAUX_ECRANS:
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom déjà pris {n}'
    return f(yaml_txt)


# ====================================================================== vue filtrée (décisions 5 et 6) : une seule condition, une seule variable
COND = ('(IsBlank(gHistF.Rub) || Rubrique = gHistF.Rub) && (IsBlank(gHistF.Src) || Source = gHistF.Src) && '
        '(IsBlank(gHistF.An) || An = gHistF.An)')
# N (numéro, continu pour l'A4), Fin (fin de la frise), AvantW (largeur de l'ancienne valeur) : préparées une fois par vue (B).
# AvantW : largeur estimée + 10 % + 6 px ; une valeur qui tient dans 152 px n'est jamais coupée ; une longue cède la place à la nouvelle.
AV_COURT, ZONE, AVX, CHW = 152, 388, 384, 236
# ECC D8 : sur l'A4, les lignes passent à 48 px (3 lignes de taille 9) ; Avant, Après (gras) et Motif tiennent en 3 lignes ou finissent
# par « … ». Largeur estimée totale permise = 3 lignes x largeur utile x 0,75 (perte au retour à la ligne) / 1,1 (marge) ; gras : / 1,06
A4_LIGNES, A4_TAILLE = 3, 9


def _w3(w_col, gras=False):
    return int(A4_LIGNES * (w_col - 8 - 5) * 0.75 / 1.1 / (1.06 if gras else 1))


A4_AV, A4_AP, A4_MO = _w3(190), _w3(190, True), _w3(308)     # zone Avant -> Après : x 384 à 772 ; colonne champ · rubrique : x 140, 236 px
VUE = ('ClearCollect(colHistVue, With({v: Filter(colHist, ' + COND + ')}, ForAll(Sequence(CountRows(v)), '
       'With({r: Index(v, Value), i: Value}, With({la: RoundUp(LargeurTexte(r.Avant, 11, false) * 1.1, 0) + 6, '
       'lb: RoundUp(LargeurTexte(r.Apres, 11, true) * 1.1, 0) + 6}, '
       f'Patch(r, {{N: i, Fin: i = CountRows(v), AvantW: If(la <= {AV_COURT}, la, Min(la, Max({AV_COURT}, {ZONE - 20} - lb))), '
       f'Av4: CoupeTexte(r.Avant, 9, {A4_AV}), Ap4: CoupeTexte(r.Apres, 9, {A4_AP}), Mo4: CoupeTexte(r.Pourquoi, 9, {A4_MO})}}))))))')
FILTRE_ACTIF = '(!IsBlank(gHistF.Rub) || !IsBlank(gHistF.Src) || !IsBlank(gHistF.An))'
FILTRES_TXT = ('If(!' + FILTRE_ACTIF + ', "sans filtre", "filtres : " & '
               'Concat(Filter(Table({x: If(IsBlank(gHistF.Rub), "", "rubrique " & gHistF.Rub)}, {x: If(IsBlank(gHistF.Src), "", "source " & gHistF.Src)}, '
               '{x: If(IsBlank(gHistF.An), "", "année " & gHistF.An)}), !IsBlank(x)), x, ", "))')
NON_LU = f'(!({JO}) && !({HO}))'
PRET = '(IsBlank(gCharge) || gFicheCle = gCleLocal)'     # ECC D2 : fiche du local courant prête
POINT = ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'12\'>'
         '<circle cx=\'6\' cy=\'6\' r=\'4\' fill=\'" & gPal.HxFond & "\' stroke=\'" & gPal.HxAccentTexte & "\' stroke-width=\'2\'/></svg>")')

# ====================================================================== Scr_Historique (gabarit A, synthèse et états de B)
P = 'his'
LX, LW = 72, 196                    # liste des rubriques (A)
FX, FY, FW, FH, HL = 284, 302, 1066, 450, 64       # frise
Y_FILTRES, Y_ETAT, Y_COLS = 216, 256, 280
SYN_W, SYN_TXT = 255, 204           # case de synthèse ; largeur estimée d'un texte (230 - marge 5, écart d'estimation 10 %)
SYNTHESE = (
    'With({n: CountRows(colHist), nm: CountIf(colHist, Source = "MIHA"), jo: ' + JO + ', ho: ' + HO + ', d: First(colHist), '
    'p: Last(colHist), au: Distinct(colHist, Qui), pr: LookUp(colFiche, k = "pid", v), ps: LookUp(colFiche, k = "pstat", v)}, '
    'With({ql: Concat(au, Value, ", ")}, Table('
    '{o: 1, c: "Changements", v: If(!jo && !ho, "non lu", n = 0, "aucun", Text(n)), '
    's: If(!jo && !ho, "revenez à la fiche pour relire", !jo, "journal MIHA non lu", !ho, "Heloise V2 non lu", '
    'nm & " MIHA · " & (n - nm) & " Heloise V2"), ts: "", al: !jo || !ho}, '
    f'{{o: 2, c: "Dernier changement", v: If(n = 0, "aucun", d.Jour), s: If(n = 0, "", CoupeTexte(d.Qui, 10, {SYN_TXT})), ts: d.Qui, al: false}}, '
    f'{{o: 3, c: "Premier changement", v: If(n = 0, "aucun", p.Jour), s: If(n = 0, "", CoupeTexte(p.Qui, 10, {SYN_TXT})), ts: p.Qui, al: false}}, '
    f'{{o: 4, c: If(CountRows(au) > 1, "Auteurs", "Auteur"), v: Text(CountRows(au)), s: CoupeTexte(ql, 10, {SYN_TXT}), ts: ql, al: false}}, '
    f'{{o: 5, c: "Projet actuel du local · N° FM", v: CoupeTexte(Coalesce(pr, "aucun"), 13, {SYN_TXT - 12}), '
    's: If(IsBlank(pr), "pas de projet lié dans HEL-ISE", Coalesce(ps, "")), ts: pr, al: false})))')
COMPTE = ('If(IsEmpty(colHistVue), "", With({n: CountRows(colHistVue), t: CountRows(colHist)}, If(n = t, t & If(t > 1, " changements", " changement"), '
          'n & " sur " & t & " changements") & ", du plus récent au plus ancien"))')
ATTENTE = ('CountRows(colJournalAttente) & If(CountRows(colJournalAttente) > 1, " changements écrits", " changement écrit") & '
           '" dans HEL-ISE attendent leur ligne de journal : « Réécrire le journal » sur la fiche."')
INCOMPLET = (f'If(!({JO}), "Journal MIHA non lu : seules les demandes Heloise V2 sont affichées.", '
             '"Heloise V2 non lue : seul le journal MIHA est affiché.")')


def _fil():
    return [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'), (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
            (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
            ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
            ('"Local " & gNav.Local', '=Navigate(Scr_Local, ScreenTransition.None)'), ('"Historique"', None)]


def _pose(champ):
    """gHistF toujours posé en entier : un seul Set par clic, le champ choisi prend ThisItem.k."""
    return '{' + ', '.join(f'{c}: ' + ('ThisItem.k' if c == champ else f'gHistF.{c}') for c in ('Rub', 'Src', 'An')) + '}'


def _sel(champ):
    return f'Coalesce(gHistF.{champ}, "") = ThisItem.k'


def _puce(nom, champ, w):
    """Puce d'une galerie horizontale (Source, Année) : même dessin que les disciplines de Scr_Elements (A)."""
    sel = _sel(champ)
    return [
        {f'{P}_btn{nom}': bouton(0, 0, w - 8, 36, f'=Set(gHistF, {_pose(champ)}); {VUE}',
                                 f'=ThisItem.L & If({sel}, ", filtre actif", ", filtrer")', Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_lbl{nom}': lbl('=ThisItem.L', 0, 0, w - 8, 33, 10, f'=If({sel}, gPal.AccentTexte, gPal.Encre)',
                              f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false', PaddingRight='=0')},
        {f'{P}_rect{nom}': rect(8, 33, w - 24, 3, '=gPal.Chaud', Visible=f'={sel}')},
    ]


def scr_historique():
    lab_btn = '"Local " & gNav.Local'
    vide = 'IsEmpty(colHistVue)'
    syn_tpl = [
        {f'{P}_rectSynSep': rect(0, 12, 1, 40, '=gPal.Trait', Visible='=ThisItem.o > 1')},
        {f'{P}_lblSynC': lbl('=ThisItem.c', 14, 6, 230, 16, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblSynV': lbl('=ThisItem.v', 14, 22, 230, 22, 13, '=If(ThisItem.al, gPal.Chaud, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false',
                             PaddingTop='=0', PaddingBottom='=0', Tooltip='=ThisItem.v')},
        {f'{P}_lblSynS': lbl('=ThisItem.s', 14, 44, 230, 16, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                             Tooltip='=Coalesce(ThisItem.ts, ThisItem.s)')},
    ]
    rub_items = ('=With({tot: Max(CountRows(colHist), 1)}, Filter(ForAll(HistRubriques As r, With({n: If(IsBlank(r.k), CountRows(colHist), '
                 'CountIf(colHist, Rubrique = r.k))}, {k: r.k, t: r.t, N: n, Part: Round(158 * n / tot, 0), '
                 'Img: Ico2C(r.ico, If(Coalesce(gHistF.Rub, "") = r.k, gPal.HxAccentTexte, gPal.HxEncre2), gPal.HxChaud)})), N > 0 || IsBlank(k)))')
    sel_r = _sel('Rub')
    rub_tpl = [
        {f'{P}_btnRub': bouton(0, 0, LW, 40, f'=Set(gHistF, {_pose("Rub")}); {VUE}',
                               f'=ThisItem.t & ", " & ThisItem.N & If(ThisItem.N > 1, " changements", " changement") & If({sel_r}, ", filtre actif", ", filtrer")',
                               Fill=f'=If({sel_r}, gPal.Actif, gPal.Transparent)')},
        {f'{P}_imgRub': img('=ThisItem.Img', 6, 7, 18, 18)},
        {f'{P}_lblRub': lbl('=ThisItem.t', 30, 2, 146, 26, 10, f'=If({sel_r}, gPal.AccentTexte, gPal.Encre)',
                            f'=If({sel_r}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblRubN': lbl('=ThisItem.N', 176, 2, 18, 26, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right', PaddingRight='=0')},
        {f'{P}_rectRubPart': rect(30, 30, 'ThisItem.Part', 3, f'=If({sel_r}, gPal.Chaud, gPal.Barre)')},
    ]
    src_items = ('=ForAll(Table({k: "", t: "Toutes"}, {k: "MIHA", t: "MIHA"}, {k: "Heloise V2", t: "Heloise V2"}) As s, '
                 '{k: s.k, L: s.t & " · " & If(IsBlank(s.k), CountRows(colHist), CountIf(colHist, Source = s.k))})')
    an_items = ('=Ungroup(Filter(Table({r: Table({k: "", L: "Toutes"})}, '
                '{r: ForAll(Sort(Distinct(colHist, An), Value, SortOrder.Descending) As a, {k: a.Value, L: a.Value & " · " & CountIf(colHist, An = a.Value)})}), !IsEmpty(r)), r)')
    frise_tpl = [
        {f'{P}_rectFil': rect(19, 0, 2, f'If(ThisItem.Fin, 13, {HL})', '=gPal.Trait')},
        {f'{P}_imgPoint': img('=' + POINT, 14, 7, 12, 12)},
        {f'{P}_lblJour': lbl('=ThisItem.Jour', 36, 4, 96, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblSousL': lbl('=If(IsBlank(ThisItem.Heure), ThisItem.Source, ThisItem.Heure & " · " & ThisItem.Source)', 36, 26, 96, 18, 10,
                              '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblChamp': lbl('=ThisItem.Champ', 140, 4, CHW, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Tooltip='=ThisItem.Champ')},
        {f'{P}_lblRubL': lbl('=ThisItem.Rubrique & If(IsBlank(ThisItem.Projet), "", " · projet " & ThisItem.Projet)', 140, 26, CHW, 18, 10, '=gPal.Encre2',
                             Wrap='=false', Tooltip='=ThisItem.Rubrique & If(IsBlank(ThisItem.Projet), "", " · projet " & ThisItem.Projet)')},
        {f'{P}_lblAvant': lbl('=ThisItem.Avant', AVX, 4, 'ThisItem.AvantW', 22, 11, '=gPal.Encre2', Strikethrough='=ThisItem.Avant <> "vide"',
                              Italic='=ThisItem.Avant = "vide"', Wrap='=false', PaddingRight='=0', Tooltip='="Avant : " & ThisItem.Avant')},
        {f'{P}_lblFleche': lbl('="→"', f'{P}_lblAvant.X + {P}_lblAvant.Width + 2', 4, 16, 22, 11, '=gPal.Encre2', Align='=Align.Center')},
        {f'{P}_lblApres': lbl('=ThisItem.Apres', f'{P}_lblFleche.X + 18', 4, f'{AVX + ZONE} - {P}_lblFleche.X - 18', 22, 11, '=gPal.Encre',
                              '=FontWeight.Semibold', Italic='=ThisItem.Apres = "vide"', Wrap='=false', PaddingRight='=0',
                              Tooltip='="Après : " & ThisItem.Apres')},
        {f'{P}_lblPourquoi': lbl('=ThisItem.Pourquoi', AVX, 26, ZONE, 34, 10, '=gPal.Encre2', Italic='=true', Wrap='=true',
                                 VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Tooltip='=ThisItem.Pourquoi')},
        {f'{P}_lblQui': lbl('=ThisItem.Qui', 784, 4, 256, 22, 11, '=gPal.Encre', Align='=Align.Right', Wrap='=false', Tooltip='=ThisItem.Qui')},
        {f'{P}_lblRef': lbl('=ThisItem.Ref', 784, 26, 256, 18, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', Tooltip='=ThisItem.Ref')},
    ]
    incompl = f'(!({JO} && {HO}) && IsEmpty(colHist))'
    vide_t = (f'=If(!{PRET}, "Lecture de l\'historique…", {NON_LU}, "Historique non lu", {incompl}, "Aucun changement trouvé, lecture incomplète", '
              'IsEmpty(colHist), "Aucun changement enregistré pour ce local", '
              '"Aucun changement ne correspond aux filtres")')
    vide_txt = (f'=If(!{PRET}, "", {NON_LU}, "Le journal MIHA et les demandes Heloise V2 n\'ont pas pu être lus. Revenez à la fiche du local : elle sera relue.", '
                f'{incompl}, "Une des deux sources n\'a pas pu être lue (voir ci-dessus). Revenez à la fiche du local : elle sera relue.", '
                'IsEmpty(colHist), "Ni le journal MIHA ni les demandes Heloise V2 ne citent le local " & gCleLocal & ".", '
                '"Les filtres choisis (" & ' + FILTRES_TXT + ' & ") ne retiennent aucune ligne.")')
    xt = f'{P}_btnLocal.X + {P}_btnLocal.Width + 20'
    ch = [
        # lieu et titre (gabarit de Scr_Elements)
        {f'{P}_btnLocal': bouton(72, 72, f'LargeurTexte({lab_btn}, 11, false) + 54', 40, '=Navigate(Scr_Local, ScreenTransition.None)',
                                 '="Revenir à la fiche du local " & gNav.Local', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgLocal': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblLocal': lbl(f'={lab_btn}', 106, 72, f'LargeurTexte({lab_btn}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTitre': lbl('="Historique du local " & gNav.Local', xt, 62, 560, 36, 21, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl("=gCleLocal & With({n: LookUp(colFiche, k = \"nom\", v)}, If(IsBlank(n), \"\", \" · \" & n)) & "
                             "\" · journal MIHA et demandes Heloise V2, lecture seule\"", xt, 98, 760, 22, 11, '=gPal.Encre2', Wrap='=false')},
        # Imprimer : même place et même dessin que « Listing A4 » de Scr_Elements (x 1178)
        {f'{P}_btnImprimer': bouton(W - 32 - 156, 74, 156, 40, '=Navigate(Scr_HistA4, ScreenTransition.None)',
                                    '="Imprimer : fiche A4 de l\'historique affiché, filtres compris"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                    Visible=f'=!{vide}')},
        # ECC D7 : même icône, taille, place et couleur que ele_imgListing (16 px, AccentTexte)
        {f'{P}_imgImprimer': img('=Ico2C("x_imprimer", gPal.HxAccentTexte, gPal.HxChaud)', W - 32 - 156 + 14, 86, 16, 16, Visible=f'=!{vide}')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', W - 32 - 156 + 38, 74, 110, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible=f'=!{vide}',
                                 Wrap='=false')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # synthèse de l'historique complet, 5 cases (B)
        {f'{P}_galSyn': C('Gallery@2.15.0', {'Items': '=' + SYNTHESE, 'X': '=72', 'Y': '=140', 'Width': '=1278', 'Height': '=64',
                                             'TemplateSize': f'={SYN_W}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Surface',
                                             'BorderColor': '=gPal.Trait', 'BorderThickness': '=1',
                                             'AccessibleLabel': '="Résumé de l\'historique du local"'}, syn_tpl, 'Horizontal')},
        # rubriques (A) : icône, libellé, compte, barre de part
        {f'{P}_galRub': C('Gallery@2.15.0', {'Items': rub_items, 'X': f'={LX}', 'Y': f'={Y_FILTRES}', 'Width': f'={LW}',
                                             'Height': '=CountRows(Self.AllItems) * 40', 'TemplateSize': '=40', 'TemplatePadding': '=0',
                                             'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'AccessibleLabel': '="Rubriques : nombre de changements et filtre"'}, rub_tpl, 'Vertical')},
        {f'{P}_lblEffacer': lbl('="Effacer les filtres"', LX + 6, f'{P}_galRub.Y + {P}_galRub.Height + 4', 150, 28, 10, '=gPal.AccentTexte',
                                Underline='=true', Visible='=' + FILTRE_ACTIF, OnSelect=f'=Set(gHistF, {F_VIDE}); {VUE}', TabIndex='=0',
                                HoverColor='=gPal.Encre')},
        {f'{P}_lblAttente': lbl('=' + ATTENTE, LX, 656, LW, 88, 10, '=gPal.Chaud', VerticalAlign='=VerticalAlign.Bottom',
                                Visible='=!IsEmpty(colJournalAttente)', Live='=Live.Polite')},
        # source et année (A) ; au-delà de 7 puces, flèches de défilement visibles
        {f'{P}_lblSrcT': lbl('="Source"', FX, Y_FILTRES, 52, 36, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_galSrc': C('Gallery@2.15.0', {'Items': src_items, 'X': '=340', 'Y': f'={Y_FILTRES}', 'Width': '=336', 'Height': '=36',
                                             'TemplateSize': '=112', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                             'BorderThickness': '=0', 'AccessibleLabel': '="Source : journal MIHA ou demandes Heloise V2"'},
                          _puce('Src', 'Src', 112), 'Horizontal')},
        {f'{P}_lblAnT': lbl('="Année"', 696, Y_FILTRES, 50, 36, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_galAn': C('Gallery@2.15.0', {'Items': an_items, 'X': '=748', 'Y': f'={Y_FILTRES}', 'Width': '=602', 'Height': '=36',
                                            'TemplateSize': '=80', 'TemplatePadding': '=0', 'ShowScrollbar': '=false',
                                            'ShowNavigation': '=CountRows(Self.AllItems) > 7', 'NavigationStep': '=1', 'Fill': '=gPal.Transparent',
                                            'BorderThickness': '=0', 'AccessibleLabel': '="Période : année du changement"'},
                         _puce('An', 'An', 80), 'Horizontal')},
        # compte et état de lecture (B)
        {f'{P}_lblCompte': lbl('=' + COMPTE, FX, Y_ETAT, 400, 22, 10, '=gPal.Encre2', Live='=Live.Polite', Wrap='=false')},
        {f'{P}_lblIncomplet': lbl('=' + INCOMPLET, 700, Y_ETAT, 650, 22, 10, '=gPal.Chaud', Wrap='=false', Align='=Align.Right',
                                  Visible=f'=({JO}) <> ({HO})')},
        # en-têtes de colonnes (A)
        {f'{P}_lblCol1': lbl('="Date"', FX + 36, Y_COLS, 96, 22, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblCol2': lbl('="Champ · rubrique · projet"', FX + 140, Y_COLS, CHW, 22, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblCol3': lbl('="Avant → après · motif ou origine"', FX + AVX, Y_COLS, ZONE, 22, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_lblCol4': lbl('="Par · demande ou lot"', FX + 784, Y_COLS, 256, 22, 10, '=gPal.Encre2', '=FontWeight.Semibold', Align='=Align.Right')},
        {f'{P}_galFrise': C('Gallery@2.15.0', {'Items': '=colHistVue', 'X': f'={FX}', 'Y': f'={FY}', 'Width': f'={FW}', 'Height': f'={FH}',
                                               'TemplateSize': f'={HL}', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': f'=!{vide} && {PRET}',
                                               'AccessibleLabel': '="Historique du local, du plus récent au plus ancien"'}, frise_tpl, 'Vertical')},
        # vide : rien d'enregistré, rien de lu, ou filtres sans résultat (A)
        {f'{P}_lblVideT': lbl(vide_t, FX, 350, FW, 32, 15, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', Visible=f'={vide} || !{PRET}',
                              Live='=Live.Polite')},
        {f'{P}_lblVideTexte': lbl(vide_txt, FX + 133, 386, 800, 50, 11, '=gPal.Encre2', Align='=Align.Center', VerticalAlign='=VerticalAlign.Top',
                                  Visible=f'={vide} || !{PRET}')},
        {f'{P}_lblRetirer': lbl('="Retirer les filtres"', FX + 433, 440, 200, 32, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Center',
                                TabIndex='=0', OnSelect=f'=Set(gHistF, {F_VIDE}); {VUE}', Visible=f'={vide} && !IsEmpty(colHist) && {PRET}')},
    ] + statut(P, 32, 128) + T.entete(P, _fil()) + T.rail(P, 'true', 'coupe')
    vis = T.ecran_vis('Set(gRail, false)', VUE)
    return miha.emit_screen('Scr_Historique', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})


# ====================================================================== Scr_HistA4 (en-tête de A, tableau et pied de B ; couleurs fixes)
Q = 'ha4'
BLANC, ENCRE, ENCRE2, ACCENT, TRAIT = '#FFFFFF', '#14272A', '#4F6266', '#0F6B6E', '#C9D3D4'      # = Scr_Bordereau
cv = lambda h: f'=ColorValue("{h}")'  # noqa: E731
R4, HL4, Y4 = 9, 48, 270           # ECC D8 : 9 lignes de 48 px par page (trois lignes de taille 9 tiennent), de y 270 à 702
LIGNES4 = f'LastN(FirstN(colHistVue, locPage * {R4}), Max(0, Min({R4}, CountRows(colHistVue) - (locPage - 1) * {R4})))'
COLS4 = [('N°', 40, 34), ('Date', 74, 90), ('Champ · rubrique', 164, 174), ('Avant', 338, 190), ('Après', 528, 190), ('Par', 718, 120),
         ('Source · projet · réf.', 838, 180), ('Motif · origine', 1018, 308)]
IDENT4 = FI.IDENT[:5] + [('Type de local', FI.VAL('type')), ('Projet actuel du local · N° FM', 'LookUp(colFiche, k = "pid", v)'),
                         ('Auteurs', 'Concat(Distinct(colHistVue, Qui), Value, ", ")')]
RESUME4 = ('With({n: CountRows(colHistVue), t: CountRows(colHist)}, If(n = 0, "aucun changement", n & If(n > 1, " changements", " changement") & '
           'If(n < t, " sur " & t, "") & " du " & Last(colHistVue).Jour & " au " & First(colHistVue).Jour)) & " · " & ' + FILTRES_TXT)
SOURCE4 = ('"Sources : « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le " & '
           'Text(gFicheQuand, "dd/mm/yyyy à hh:mm") & ". Généré par MIHA, sans valeur contractuelle."')
LEGENDE4 = ('"Avant barré : valeur remplacée. « vide » : champ non renseigné. Heure absente : demande Heloise de V2, '
            'dont seuls le nom et le service qui changent sont indiqués."')


def _ligne4():
    c = {t: (x - 40 + 6, w - 8) for t, x, w in COLS4}

    def L(t, texte, y, h, taille, coul, weight=None, **kw):
        return lbl(texte, c[t][0], y, c[t][1], h, taille, coul, weight, PaddingTop='=0', PaddingBottom='=0', **kw)
    return [
        {f'{Q}_rectSep': rect(0, HL4 - 1, 'Parent.TemplateWidth', 1, cv(TRAIT))},
        {f'{Q}_lblN': L('N°', '=ThisItem.N', 0, HL4, 10, cv(ENCRE2), VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblJour': L('Date', '=ThisItem.Jour', 9, 16, 10, cv(ENCRE), '=FontWeight.Semibold', Wrap='=false')},
        {f'{Q}_lblHeure': L('Date', '=ThisItem.Heure', 25, 14, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblChamp': L('Champ · rubrique', '=ThisItem.Champ', 9, 16, 10, cv(ENCRE), '=FontWeight.Semibold', Wrap='=false')},
        {f'{Q}_lblRub': L('Champ · rubrique', '=ThisItem.Rubrique', 25, 14, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblAvant': L('Avant', '=ThisItem.Av4', 0, HL4, 9, cv(ENCRE2), Strikethrough='=ThisItem.Avant <> "vide"',
                            Italic='=ThisItem.Avant = "vide"', Wrap='=true', VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblApres': L('Après', '=ThisItem.Ap4', 0, HL4, 9, cv(ENCRE), '=FontWeight.Semibold', Italic='=ThisItem.Apres = "vide"',
                            Wrap='=true', VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblQui': L('Par', '=ThisItem.Qui', 0, HL4, 10, cv(ENCRE), Wrap='=true', VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblSrc': L('Source · projet · réf.', '=ThisItem.Source & If(IsBlank(ThisItem.Projet), "", " · projet " & ThisItem.Projet)', 9, 16, 10, cv(ENCRE),
                          Wrap='=false')},
        {f'{Q}_lblRef': L('Source · projet · réf.', '=ThisItem.Ref', 25, 14, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblMotif': L('Motif · origine', '=ThisItem.Mo4', 0, HL4, 9, cv(ENCRE2), Italic='=true', Wrap='=true',
                            VerticalAlign='=VerticalAlign.Middle')},
    ]


def scr_hist_a4():
    outils = [  # barre d'outils de Scr_Bordereau, masquée à l'impression
        {f'{Q}_rectOutils': rect(0, 0, W, 44, '=gPal.Marque', Visible='=!locImpr')},
        {f'{Q}_btnRetour': bouton(12, 4, 140, 36, '=Navigate(Scr_Historique, ScreenTransition.None)', '="Revenir à l\'historique du local"',
                                  HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr')},
        {f'{Q}_imgRetour': img('=IcoSvg("retour", "#FFFFFF", false)', 22, 14, 16, 16, Visible='=!locImpr')},
        {f'{Q}_lblRetour': lbl('="Historique"', 46, 4, 100, 36, 11, '=gPal.Blanc', Visible='=!locImpr', Wrap='=false')},
        {f'{Q}_lblConseil': lbl('="Imprimer en A4 paysage, « Ajuster à la page », marges minimales. Une page d\'écran par impression."',
                                170, 4, 660, 36, 10, '=gPal.Blanc', Visible='=!locImpr', Wrap='=false')},
        {f'{Q}_btnPrec': bouton(860, 4, 36, 36, '=UpdateContext({locPage: Max(1, locPage - 1)})', '="Page précédente"',
                                HoverFill='=gPal.MarqueSurvol', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr && locPages > 1 && locPage > 1')},
        {f'{Q}_lblPrec': lbl('="‹"', 860, 4, 36, 36, 18, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr && locPages > 1 && locPage > 1')},
        {f'{Q}_lblPages': lbl('="Page " & locPage & " / " & locPages', 900, 4, 120, 36, 11, '=gPal.Blanc', Align='=Align.Center',
                              Visible='=!locImpr && locPages > 1')},
        {f'{Q}_btnSuiv': bouton(1024, 4, 36, 36, '=UpdateContext({locPage: Min(locPages, locPage + 1)})', '="Page suivante"',
                                HoverFill='=gPal.MarqueSurvol', FocusedBorderColor='=gPal.Blanc', Visible='=!locImpr && locPages > 1 && locPage < locPages')},
        {f'{Q}_lblSuiv': lbl('="›"', 1024, 4, 36, 36, 18, '=gPal.Blanc', Align='=Align.Center', Visible='=!locImpr && locPages > 1 && locPage < locPages')},
        {f'{Q}_btnImprimer': bouton(1196, 4, 158, 36, '=UpdateContext({locImpr: true}); Print()', '="Imprimer cette page de l\'historique"',
                                    Fill='=gPal.Blanc', HoverFill='=gPal.Blanc', PressedFill='=gPal.Blanc', FocusedBorderColor='=gPal.Chaud',
                                    Visible='=!locImpr')},
        {f'{Q}_imgImprimer': img('=Ico2C("x_imprimer", gPal.HxMarque, gPal.HxChaud)', 1210, 14, 16, 16, Visible='=!locImpr')},   # = bor_imgImprimer
        {f'{Q}_lblImprimer': lbl('="Imprimer"', 1234, 4, 110, 36, 11, '=gPal.Marque', '=FontWeight.Semibold', Visible='=!locImpr')},
        {f'{Q}_tmrImpr': C('Timer@2.1.0', {'Duration': '=4000', 'Start': '=locImpr', 'AutoStart': '=false', 'Repeat': '=false',
                                            'OnTimerEnd': '=UpdateContext({locImpr: false})', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]
    feuille = [
        {f'{Q}_lblMarque': lbl('="HELORA · MIHA · HISTORIQUE DU LOCAL"', 40, 54, 500, 20, 10, cv(ACCENT), '=FontWeight.Semibold', Wrap='=false')},
        {f'{Q}_lblTitre': lbl('="Historique du local " & gCleLocal', 40, 74, 900, 34, 18, cv(ENCRE), '=FontWeight.Semibold', Role='=TextRole.Heading1',
                              Wrap='=false')},
        {f'{Q}_lblResume': lbl('=' + RESUME4, 40, 106, 940, 20, 10, cv(ENCRE2), Wrap='=false', Tooltip='=' + RESUME4)},
        {f'{Q}_lblEdite': lbl('="Édité le " & Text(locEdite, "dd/mm/yyyy à hh:mm") & Char(10) & "par " & User().FullName & Char(10) & '
                              '"Page " & locPage & " / " & locPages', 1000, 56, 326, 66, 10, cv(ENCRE2), Align='=Align.Right',
                              VerticalAlign='=VerticalAlign.Top')},
        {f'{Q}_rectTitreBord': rect(40, 132, 1286, 2, cv(ACCENT))},
    ]
    for i, (lib, val) in enumerate(IDENT4):
        x, y = 40 + (i % 4) * 322, 142 + (i // 4) * 44
        feuille += [
            {f'{Q}_lblIdL{i}': lbl(f'="{lib}"', x, y, 314, 16, 9, cv(ENCRE2), Wrap='=false')},
            {f'{Q}_lblIdV{i}': lbl('=Coalesce(' + val + ', "non renseigné")', x, y + 16, 314, 22, 11, cv(ENCRE), '=FontWeight.Semibold',
                                   Wrap='=false', Tooltip='=' + val)},
        ]
    feuille += [
        {f'{Q}_rectIdBord': rect(40, 232, 1286, 1, cv(TRAIT))},
        {f'{Q}_rectEnTete': rect(40, 242, 1286, 28, cv(ENCRE))},
    ]
    for i, (titre, x, w) in enumerate(COLS4):
        feuille.append({f'{Q}_lblT{i}': lbl(f'="{titre}"', x + 6, 242, w - 8, 28, 10, cv(BLANC), '=FontWeight.Semibold', Wrap='=false',
                                             VerticalAlign='=VerticalAlign.Middle')})
    feuille += [
        {f'{Q}_galLignes': C('Gallery@2.15.0', {'Items': '=' + LIGNES4, 'X': '=40', 'Y': f'={Y4}', 'Width': '=1286', 'Height': f'={R4 * HL4}',
                                                'TemplateSize': f'={HL4}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': cv(BLANC),
                                                'BorderThickness': '=0', 'AccessibleLabel': '="Historique du local, du plus récent au plus ancien"'},
                             _ligne4(), 'Vertical')},
        {f'{Q}_lblVide': lbl('="Aucun changement à imprimer avec ces filtres."', 40, Y4 + 10, 1286, 30, 12, cv(ENCRE2), Visible='=IsEmpty(colHistVue)')},
        {f'{Q}_lblLegende': lbl('=' + LEGENDE4, 40, Y4 + R4 * HL4 + 2, 1286, 16, 9, cv(ENCRE2), Wrap='=false', PaddingTop='=0', PaddingBottom='=0')},
        {f'{Q}_rectPied': rect(40, 730, 1286, 1, cv(TRAIT))},
        {f'{Q}_lblSource': lbl('=' + SOURCE4, 40, 734, 950, 28, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblVisa': lbl('="Visa : ................................................"', 1000, 734, 326, 28, 10, cv(ENCRE2), Align='=Align.Right')},
    ]
    vis = T.ecran_vis('Set(gRail, false)', f'UpdateContext({{locPage: 1, locImpr: false, locPages: Max(1, RoundUp(CountRows(colHistVue) / {R4}, 0)), '
                                           'locEdite: Now()})')
    return miha.emit_screen('Scr_HistA4', {'Properties': {'Fill': cv(BLANC), 'OnVisible': vis}, 'Children': feuille + outils})


def nouveaux():
    """Les deux écrans passent par l'émission du générateur (A) : Scr_Historique reçoit le voile de chargement de T13 C comme
    Scr_Elements (la recherche « Aller à » de l'en-tête lit l'index) ; Scr_HistA4 en est exclue comme les deux autres fiches
    imprimables (ensemble SANS de chargement.py, complété en mémoire, sans toucher au fichier)."""
    import chargement as CH
    if getattr(miha._emit_screen, '__name__', '') != 'emet':
        CH.installe()
    CH.SANS.add('Scr_HistA4')
    CH.MSG_ECRAN.setdefault('Scr_Historique', "Préparation de l'historique")
    return [('Scr_Historique', scr_historique()), ('Scr_HistA4', scr_hist_a4())]
