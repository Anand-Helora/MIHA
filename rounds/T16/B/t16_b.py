"""MIHA, T16, table B : palette « Historique du local » sur Scr_Local, page Scr_Historique, fiche A4 Scr_HistA4.

Appliqué après t15 (tools/miha_t15.py) :
  ecran(nom, yaml) -> yaml     post-traitement exact des écrans existants (chaque remplacement est compté, assert)
  formules(en) -> en           ajouts App.Formulas (icônes, tables des filtres, UDF CoupeTexte), noms vérifiés libres
  nouveaux() -> [(nom, yaml)]  Scr_Historique et Scr_HistA4

Scr_Local
  - l'onglet « Journal » disparaît (loc_btnVueFiche, loc_lblVueJournal, loc_rectOnglet, loc_btnVueJournal, loc_galHist,
    loc_lblHistVide) ; locVue n'existe plus ; « Fiche · 28 sur 30 renseignés » devient un titre simple, à la même place ;
  - colHist enrichie une seule fois, dans les 3 copies (OnVisible, loc_btnExtra, loc_btnVoir), triée du plus récent au plus
    ancien, colonnes identiques pour le journal MIHA et Heloise V2 ;
  - colonne de droite : plan 302 x 164, trois palettes de 100 px (Influences, Éléments, Historique).
Scr_Etage : défaut T15 corrigé (Avant « N… » pour « Non ») : une valeur courte n'est jamais coupée.
Aucune lecture SharePoint nouvelle : la page et la fiche A4 lisent colHist (préparée par la fiche) et colHistVue (filtrée).
Syntaxe en-US.
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
sys.path.insert(0, '/home/claude/norah/rounds/T13/C')
import optim as O                      # noqa: E402  rep, _spans
import miha                            # noqa: E402
import miha_t12 as T                   # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, METIER, POLE_NOM, SITE_NOM  # noqa: E402
from build import emit_ctrl, emit_screen as emit_brut  # noqa: E402

rep, _spans = O.rep, O._spans

# ====================================================================== noms introduits (vérifiés libres)
NOUVEAUX_ECRANS = ('Scr_Historique', 'Scr_HistA4')
NOUVEAUX_LOCAL = ('loc_fondTHist', 'loc_imgTHist', 'loc_lblTHist', 'loc_lblNHist', 'loc_imgCHist', 'loc_btnTHist',
                  'gHistF', 'colHistBrut', 'colHistVue', 'Scr_Historique')
NOUVEAUX_FX = ('RubHist', 'SrcHist', 'PerHist', 'CoupeTexte', 'x_historique', 'x_imprimer', 'gHistF', 'colHistBrut', 'colHistVue')
SUPPRIMES = ('loc_btnVueFiche', 'loc_lblVueJournal', 'loc_rectOnglet', 'loc_btnVueJournal', 'loc_galHist', 'loc_lblHistVide')

# ====================================================================== données : colHist (3 copies identiques sur Scr_Local)
ANCIEN_HIST = (
    "ClearCollect(colHist, ForAll(colJournal, {Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy hh:mm\"), Qui: 'Créé par'.DisplayName, "
    "Quoi: Champ & \" : \" & Coalesce(Avant, \"vide\") & \" → \" & Coalesce(Apres, \"vide\"), Pourquoi: Origine & If(IsBlank(Motif), \"\", \" · \" & Motif) "
    "& If(IsBlank(Demande), \"\", \" · demande \" & Demande)})); Collect(colHist, ForAll(Filter(colHelDet, !StartsWith(ID_Request, \"M\")), "
    "{Tri: 'Créé', Quand: Text('Créé', \"dd/mm/yyyy\"), Qui: 'Créé par'.DisplayName, Quoi: \"Nom : \" & Room_Name & \" → \" & Room_Projete & "
    "\" · Service : \" & Service_Name & \" → \" & 'Service_Projeté', Pourquoi: \"Demande Heloise \" & ID_Request & \" (V2)\"}))")

# Colonnes de colHist, dans cet ordre, pour les deux sources (l'essai le vérifie sur les 3 copies)
COLONNES = ('Tri', 'Quand', 'Jour', 'Heure', 'Qui', 'Champ', 'Avant', 'Apres', 'Rubrique', 'Source', 'Origine', 'Motif',
            'Demande', 'Lot', 'Ref', 'Contexte', 'Quoi', 'Pourquoi')

CU = "Changement d'utilisation"
# Rubrique : influences (libellé « Influence AH » ou origine), circuit Heloise (changement d'utilisation), sinon titre de la
# rubrique de colFiche dont le libellé est le Champ (lib -> rub -> lib du titre), sinon « Autre ».
J_RUB = ('If(StartsWith(j.Champ, "Influence") || j.Origine = "Influences externes", "Influences externes", '
         f'j.Origine = "{CU}", "Nom et service Heloise", '
         'With({r: LookUp(colFiche, lib = j.Champ && typ <> "titre", rub)}, Coalesce(LookUp(colFiche, k = r && typ = "titre", lib), "Autre")))')
J_POURQUOI = (f'If(j.Origine = "{CU}", "{CU}" & If(IsBlank(j.Motif), "", " · " & j.Motif), Coalesce(j.Motif, j.Origine))')
J_REF = 'If(!IsBlank(j.Demande), "demande " & j.Demande, IsBlank(j.Lot), "", "lot " & j.Lot)'
J_CONTEXTE = ('If(!IsBlank(j.Demande), "demande Heloise " & j.Demande, !IsBlank(j.Motif), First(Split(j.Motif, " : ")).Value, '
              'Coalesce(j.Origine, ""))')


def _rec(**kv):
    assert tuple(kv) == COLONNES, tuple(kv)
    return '{' + ', '.join(f'{k}: {v}' for k, v in kv.items()) + '}'


J_REC = _rec(Tri="j.'Créé'", Quand="Text(j.'Créé', \"dd/mm/yyyy hh:mm\")", Jour="Text(j.'Créé', \"dd/mm/yyyy\")",
             Heure="Text(j.'Créé', \"hh:mm\")", Qui="j.'Créé par'.DisplayName", Champ='j.Champ', Avant='a', Apres='b',
             Rubrique=J_RUB, Source='"MIHA"', Origine='j.Origine', Motif='j.Motif', Demande='j.Demande', Lot='j.Lot', Ref=J_REF,
             Contexte=J_CONTEXTE, Quoi='j.Champ & " : " & a & " → " & b', Pourquoi=J_POURQUOI)
# Heloise V2 : on n'affiche que ce qui change (nom, service, ou les deux ; les deux si rien ne change)
H_REC = _rec(Tri="h.'Créé'", Quand="Text(h.'Créé', \"dd/mm/yyyy\")", Jour="Text(h.'Créé', \"dd/mm/yyyy\")", Heure='""',
             Qui="h.'Créé par'.DisplayName", Champ='If(dn = ds, "Nom et service", ds, "Service", "Nom du local")',
             Avant='If(dn = ds, rn & " · " & sn, ds, sn, rn)', Apres='If(dn = ds, rp & " · " & sp, ds, sp, rp)',
             Rubrique='"Nom et service Heloise"', Source='"Heloise V2"', Origine='"Demande Heloise"', Motif='""',
             Demande='h.ID_Request', Lot='""', Ref='"demande " & h.ID_Request', Contexte='"demande Heloise " & h.ID_Request & " (V2)"',
             Quoi='If(dn = ds, "Nom et service", ds, "Service", "Nom du local") & " : " & If(dn = ds, rn & " · " & sn, ds, sn, rn) & " → " & '
                  'If(dn = ds, rp & " · " & sp, ds, sp, rp)',
             Pourquoi='"Demande Heloise (V2)"')

NOUVEAU_HIST = (
    'ClearCollect(colHistBrut, ForAll(colJournal As j, With({a: Coalesce(j.Avant, "vide"), b: Coalesce(j.Apres, "vide")}, ' + J_REC + '))); '
    'Collect(colHistBrut, ForAll(Filter(colHelDet, !StartsWith(ID_Request, "M")) As h, '
    "With({rn: Coalesce(h.Room_Name, \"vide\"), sn: Coalesce(h.Service_Name, \"vide\"), rp: Coalesce(h.Room_Projete, \"vide\"), "
    "sp: Coalesce(h.'Service_Projeté', \"vide\")}, With({dn: rn <> rp, ds: sn <> sp}, " + H_REC + ')))); '
    'ClearCollect(colHist, SortByColumns(colHistBrut, "Tri", SortOrder.Descending)); Clear(colHistBrut)')

ETAGE_KO = 'Clear(colTmp), Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser."))'
ETAGE_OK = 'Clear(colTmp); true, Set(gMsg, "Lecture impossible des locaux de " & k & ". Réessayez avec Actualiser."); false)'

# ====================================================================== filtres (page, fiche A4) : une seule condition
F_VIDE = '{Rub: "", Src: "", Per: 0}'
COND = ('(IsBlank(gHistF.Rub) || Rubrique = gHistF.Rub) && (IsBlank(gHistF.Src) || Source = gHistF.Src) && '
        '(Coalesce(gHistF.Per, 0) = 0 || Tri >= DateAdd(Now(), -gHistF.Per, TimeUnit.Months))')
# colHistVue : vue filtrée, numérotée (N), fin de frise (Fin), largeur de l'ancienne valeur (AvantW) : préparées une fois par vue.
# AvantW : une valeur courte n'est jamais coupée (largeur estimée + 10 %, + 6 px ; jusqu'à 152 px) ; une longue cède la place
# à la nouvelle valeur.
AV_COURT, ZONE = 152, 400
VUE = ('ClearCollect(colHistVue, With({v: Filter(colHist, ' + COND + ')}, ForAll(Sequence(CountRows(v)), '
       'With({r: Index(v, Value), i: Value}, With({la: RoundUp(LargeurTexte(r.Avant, 11, false) * 1.1, 0) + 6, '
       'lb: RoundUp(LargeurTexte(r.Apres, 11, true) * 1.1, 0) + 6}, '
       f'Patch(r, {{N: i, Fin: i = CountRows(v), AvantW: If(la <= {AV_COURT}, la, Min(la, Max({AV_COURT}, {ZONE - 20} - lb)))}}))))))')
FILTRE_TXT = ('With({p: Concatenate(If(IsBlank(gHistF.Rub), "", "rubrique " & LookUp(RubHist, k = gHistF.Rub, t) & " · "), '
              'If(IsBlank(gHistF.Src), "", "source " & gHistF.Src & " · "), '
              'If(Coalesce(gHistF.Per, 0) = 0, "", LookUp(PerHist, k = gHistF.Per, t) & " · "))}, '
              'If(IsBlank(p), "aucun, historique complet", Left(p, Len(p) - 3)))')
FILTRE_ACTIF = '(!IsBlank(gHistF.Rub) || !IsBlank(gHistF.Src) || Coalesce(gHistF.Per, 0) <> 0)'

# ====================================================================== palette « Historique du local » (résumé exact)
JO, HO = 'gJourCle = gCleLocal', 'gHelCle = gCleLocal'
LARGE = 195   # largeur sûre d'une ligne du résumé (étiquette de 220, marge droite 5, écart d'estimation 10 %)
RESUME = ('With({n: CountRows(colHist), jo: ' + JO + ', ho: ' + HO + ', d: First(colHist)}, '
          'If(!jo && !ho, "Historique non lu" & Char(10) & "Rouvrez le local pour relire", '
          'n = 0 && jo && ho, "Aucun changement" & Char(10) & "ni dans le journal MIHA" & Char(10) & "ni dans Heloise V2", '
          'n = 0, "Aucun changement lu" & Char(10) & If(jo, "Heloise V2 non lu", "Journal MIHA non lu"), '
          'n & If(n > 1, " changements", " changement") & ", dernier le" & Char(10) & '
          f'CoupeTexte(d.Jour & " · " & d.Qui, 11, {LARGE}) & Char(10) & '
          f'If(jo && ho, CoupeTexte(d.Contexte, 11, {LARGE}), If(jo, "Heloise V2 non lu", "Journal MIHA non lu"))))')
RESUME_COUL = f'If(!({JO}) || !({HO}), gPal.Chaud, gPal.Encre2)'

# ====================================================================== géométrie de la colonne de droite (x 1016, y 144, 334 x 608)
PLAN_H, LIEN_Y, SEP_Y = 164, 370, 406
PAL_Y, PAL_H = (420, 532, 644), 100        # trois palettes de 100 px, 12 px d'écart, la dernière finit à 744
# décalages internes (palette de 116 -> 100) : icône +18, titre +10, résumé +36 (h 64, 3 lignes), chevron +42
D_ICO, D_TIT, D_RES, H_RES, D_CHEV = 18, 10, 36, 64, 42
PALETTES = {'Infl': PAL_Y[0], 'Elem': PAL_Y[1]}


def geo_palette(y):
    return {'fond': (1032, y, 302, PAL_H), 'ico': (1048, y + D_ICO, 28, 28), 'titre': (1090, y + D_TIT, 200, 26),
            'resume': (1090, y + D_RES, 220, H_RES), 'chevron': (1308, y + D_CHEV, 16, 16), 'bouton': (1032, y, 302, PAL_H)}


# ====================================================================== outils YAML (exacts, assert)
def _ligne_prop(ind, k, v):
    if any(c in v for c in ':#"\''):
        return [f'{" " * ind}{k}: |-', f'{" " * (ind + 2)}={v}']
    return [f'{" " * ind}{k}: ={v}']


def remplace_prop(y, ctl, prop, fx, avant=None):
    sp = _spans(y)
    assert (ctl, prop) in sp, (ctl, prop)
    a, b = sp[(ctl, prop)]
    if avant is not None:
        assert valeur(y, ctl, prop) == avant, (ctl, prop, valeur(y, ctl, prop))
    ind = len(y[a:b]) - len(y[a:b].lstrip())
    return y[:a] + '\n'.join(_ligne_prop(ind, prop, fx)) + y[b:]


def valeur(y, ctl, prop):
    a, b = _spans(y)[(ctl, prop)]
    t = y[a:b].split(':', 1)[1].strip()
    if t.startswith('|'):
        t = ' '.join(l.strip() for l in t.split('\n')[1:])
    assert t.startswith('='), (ctl, prop)
    return t[1:]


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
    ind, debut = len(m[0].group(1)), m[0].start()
    fin = m[0].end()
    for ln in y[m[0].end():].split('\n'):
        if ln.strip() and len(ln) - len(ln.lstrip()) <= ind:
            break
        fin += len(ln) + 1
    return y[:debut] + y[fin:]


# ====================================================================== Scr_Local
SURVOL = 'If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))'
APPUI = 'If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))'
ICO_HIST = 'Ico2C("x_historique", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)'
OUVRIR = f'Set(gHistF, {F_VIDE}); Navigate(Scr_Historique, ScreenTransition.None)'


def palette_hist():
    g = geo_palette(PAL_Y[2])
    xywh = lambda k: dict(zip(('X', 'Y', 'Width', 'Height'), (f'={v}' for v in g[k])))  # noqa: E731
    ctl = [
        ('loc_fondTHist', C('Rectangle@2.3.0', {**xywh('fond'), 'Fill': '=gPal.Transparent', 'BorderColor': '=gPal.Bouton', 'BorderThickness': '=1'})),
        ('loc_imgTHist', C('Image@2.2.3', {'Image': '=' + ICO_HIST, **xywh('ico'), 'ImagePosition': '=ImagePosition.Fit'})),
        ('loc_lblTHist', C('Label@2.5.1', {'Text': '="Historique du local"', **xywh('titre'), 'Font': miha.FONT, 'Size': '=13',
                                           'Color': '=If(locEdit, gPal.Encre2, gPal.Encre)', 'PaddingLeft': '=0', 'FontWeight': '=FontWeight.Semibold'})),
        ('loc_lblNHist', C('Label@2.5.1', {'Text': '=' + RESUME, **xywh('resume'), 'Font': miha.FONT, 'Size': '=11', 'Color': '=' + RESUME_COUL,
                                           'PaddingLeft': '=0', 'VerticalAlign': '=VerticalAlign.Top'})),
        ('loc_imgCHist', C('Image@2.2.3', {'Image': '=IcoSvg("suivant", gPal.HxEncre2, false)', **xywh('chevron'), 'ImagePosition': '=ImagePosition.Fit'})),
        ('loc_btnTHist', C('Rectangle@2.3.0', {**xywh('bouton'), 'Fill': '=gPal.Transparent', 'HoverFill': '=' + SURVOL, 'PressedFill': '=' + APPUI,
                                               'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'OnSelect': '=' + OUVRIR,
                                               'AccessibleLabel': '="Historique du local : " & Substitute(' + RESUME + ', Char(10), ", ") & ". Ouvrir l\'historique"',
                                               'TabIndex': '=0', 'BorderThickness': '=0',
                                               'DisplayMode': '=If(locEdit, DisplayMode.Disabled, DisplayMode.Edit)'})),
    ]
    return '\n'.join(l for n, c in ctl for l in emit_ctrl(n, c, 6))


def _local(y):
    # 1. plus de vue « journal »
    y = rep(y, 'UpdateContext({locEdit: false, locVue: "fiche"})', 'UpdateContext({locEdit: false})')
    y = rep(y, 'UpdateContext({locEdit: true, locVue: "fiche"})', 'UpdateContext({locEdit: true})')
    for c in SUPPRIMES:
        y = supprime(y, c)
    y = remplace_prop(y, 'loc_lblVueFiche', 'Color', 'gPal.Encre', 'If(locVue <> "journal", gPal.Encre, gPal.Encre2)')
    y = remplace_prop(y, 'loc_lblVueFiche', 'FontWeight', 'FontWeight.Semibold', 'If(locVue <> "journal", FontWeight.Semibold, FontWeight.Normal)')
    y = remplace_prop(y, 'loc_lblVueFiche', 'Width', '340', '214')
    y = ajoute_prop(y, 'loc_lblVueFiche', 'Role', 'TextRole.Heading2')
    y = ajoute_prop(y, 'loc_lblVueFiche', 'Wrap', 'false')
    note = valeur(y, 'loc_lblNote', 'Text')
    y = remplace_prop(y, 'loc_lblNote', 'Text', rep(note, ', locVue = "journal", "Journal MIHA et demandes Heloise de V2"', ''))
    y = retire_prop(y, 'loc_galFiche', 'Visible', 'locVue <> "journal"')
    # 2. colHist enrichie, 3 copies (OnVisible, loc_btnExtra, loc_btnVoir)
    y = rep(y, ANCIEN_HIST, NOUVEAU_HIST, 3)
    # 2 bis. IfError de la lecture d'étage (OnVisible, loc_btnCharger, loc_btnVoir) : branche normale table, branche d'erreur
    # booléen (défaut corrigé sur Scr_Etage en T15, resté ici) ; les deux finissent maintenant par un booléen
    y = rep(y, ETAGE_KO, ETAGE_OK, 3)
    # 3. colonne de droite : plan plus bas, trois palettes de 100 px
    y = remplace_prop(y, 'loc_imgPlan', 'Height', str(PLAN_H), '232')
    y = remplace_prop(y, 'loc_lblPlanOuvrir', 'Y', str(LIEN_Y), '438')
    y = remplace_prop(y, 'loc_rectSepD', 'Y', str(SEP_Y), '484')
    for suf, (y0, y1) in (('Infl', (500, PAL_Y[0])), ('Elem', (628, PAL_Y[1]))):
        g = geo_palette(y1)
        for ctl, cle in ((f'loc_fondT{suf}', 'fond'), (f'loc_btnT{suf}', 'bouton'), (f'loc_imgT{suf}', 'ico'), (f'loc_lblT{suf}', 'titre'),
                         (f'loc_lblN{suf}', 'resume'), (f'loc_imgC{suf}', 'chevron')):
            ancien = {'fond': (y0, 116), 'bouton': (y0, 116), 'ico': (y0 + 18, 28), 'titre': (y0 + 14, 26), 'resume': (y0 + 42, 60),
                      'chevron': (y0 + 50, 16)}[cle]
            y = remplace_prop(y, ctl, 'Y', str(g[cle][1]), str(ancien[0]))
            if g[cle][3] != ancien[1]:
                y = remplace_prop(y, ctl, 'Height', str(g[cle][3]), str(ancien[1]))
    y = rep(y, '\n      - loc_btnCharger:\n', '\n' + palette_hist() + '\n      - loc_btnCharger:\n')
    return y


# ====================================================================== Scr_Etage : défaut T15 (Avant tronqué)
AV_T15 = 'AvantW: Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true)))'
# largeur estimée + 10 % + 6 px, marge droite mise à 0 : jusqu'à 92 px la valeur n'est jamais coupée
AV_T16 = ('AvantW: With({la: RoundUp(LargeurTexte(a, 10, false) * 1.1, 0) + 6}, If(la <= 92, la, Min(la, 120, Max(92, 224 - LargeurTexte(b, 10, true)))))')


def _etage(y):
    y = rep(y, AV_T15, AV_T16, 6)   # 3 lectures x (journal, Heloise)
    return ajoute_prop(y, 'eta_lblHistAvant', 'PaddingRight', '0')


TRAITE = {'Scr_Local': _local, 'Scr_Etage': _etage}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    if not f:
        return yaml_txt
    for n in NOUVEAUX_LOCAL + NOUVEAUX_ECRANS + ('colHistVue', 'gHistF'):
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom déjà pris {n}'
    return f(yaml_txt)


# ====================================================================== App.Formulas
ICONES = {  # grille 24, trait 1,5 ; trait = l'objet, accent chaud = un détail
    'x_historique': ('M3.75 12a8.25 8.25 0 1 0 2.42-5.83L3.75 8.5M3.75 4v4.5h4.5', 'M12 7.5V12l3 1.75'),
    'x_imprimer': ('M7 9V3.75h10V9M7 17H4.5V9h15v8H17M7 13.5h10v6.75H7z', 'M9.5 16.75h5'),
}
FIN_ICONES = '  {k: "cadenas", d: "M7.5 11V8.5a4.5 4.5 0 0 1 9 0V11M5.5 11h13v9.5h-13z", a: "M12 14.5V17"}\n);'
RUBRIQUES = ['Identité', 'Dimensions', 'Usage', 'Technique', 'Sécurité', 'Projet', 'Influences externes', 'Nom et service Heloise', 'Autre']
PERIODES = [(0, 'Toute la période'), (12, '12 derniers mois'), (36, '3 dernières années')]
FORMULES = [
    '//=========== T16 B : historique du local (filtres de Scr_Historique, coupe d\'une ligne de texte) ===========',
    'RubHist = Table(\n  {k: "", t: "Toutes", o: 0},\n  '
    + ',\n  '.join(f'{{k: "{r}", t: "{"Heloise (nom, service)" if r == "Nom et service Heloise" else r}", o: {i + 1}}}' for i, r in enumerate(RUBRIQUES)) + '\n);',
    'SrcHist = Table({k: "", t: "Toutes"}, {k: "MIHA", t: "MIHA"}, {k: "Heloise V2", t: "Heloise V2"});',
    'PerHist = Table(' + ', '.join(f'{{k: {k}, t: "{t}"}}' for k, t in PERIODES) + ');',
    'CoupeTexte(t: Text, taille: Number, w: Number): Text = With({l: LargeurTexte(t, taille, false)}, '
    'If(l <= w, t, Left(t, Max(1, RoundDown(Len(t) * (w - 8) / l, 0))) & "…"));',
]


def formules(en_txt):
    for n in NOUVEAUX_FX + NOUVEAUX_ECRANS:
        assert not re.search(rf'\b{n}\b', en_txt), f'nom déjà pris dans App.Formulas : {n}'
    lignes = ''.join(f',\n  {{k: "{k}", d: "{d}", a: "{a}"}}' for k, (d, a) in ICONES.items())
    en_txt = rep(en_txt, FIN_ICONES, FIN_ICONES[:-3] + lignes + '\n);')
    return en_txt + '\n' + '\n'.join(FORMULES)


# ====================================================================== Scr_Historique
P = 'his'
POINT = ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'12\'>'
         '<circle cx=\'6\' cy=\'6\' r=\'4\' fill=\'" & gPal.HxFond & "\' stroke=\'" & gPal.HxAccentTexte & "\' stroke-width=\'2\'/></svg>")')
HL = 60            # hauteur d'une ligne de la frise
GX, GY, GW, GH = 268, 280, 1082, 472   # liste : x 268-1350, y 280-752
# colonnes de la ligne (x relatif) : frise 0-30, date 32 (84), champ 122 (184), changement 312 (400), par 720 (130), réf. 856 (204)
CX = {'date': (32, 84), 'champ': (122, 184), 'chg': (312, ZONE), 'qui': (720, 130), 'ref': (856, 204)}
NON_LU = f'(!({JO}) && !({HO}))'
VIDE = f'({JO} && {HO} && IsEmpty(colHist))'
RESUME_PAGE = (
    'With({n: CountRows(colHist), nm: CountIf(colHist, Source = "MIHA"), jo: ' + JO + ', ho: ' + HO + ', d: First(colHist), '
    'p: Last(colHist), au: Distinct(colHist, Qui), pr: LookUp(colFiche, k = "pid", v), ps: LookUp(colFiche, k = "pstat", v)}, Table('
    '{o: 1, c: "Changements", v: If(!jo && !ho, "non lu", Text(n)), '
    's: If(!jo && !ho, "revenez à la fiche pour relire", !jo, "journal MIHA non lu", !ho, "Heloise V2 non lu", '
    'nm & " MIHA · " & (n - nm) & " Heloise V2"), al: !jo || !ho}, '
    '{o: 2, c: "Dernier changement", v: If(n = 0, "aucun", d.Jour), s: If(n = 0, "", d.Qui & " · " & d.Contexte), al: false}, '
    '{o: 3, c: "Premier changement", v: If(n = 0, "aucun", p.Jour), s: If(n = 0, "", p.Qui), al: false}, '
    '{o: 4, c: If(CountRows(au) > 1, "Auteurs", "Auteur"), v: Text(CountRows(au)), s: Concat(au, Value, ", "), al: false}, '
    '{o: 5, c: "Projet du local", v: Coalesce(pr, "aucun"), s: If(IsBlank(pr), "pas de projet lié dans HEL-ISE", Coalesce(ps, "")), al: false}))')
COMPTE = ('If(IsEmpty(colHistVue), "", With({n: CountRows(colHistVue), t: CountRows(colHist)}, If(n = t, t & If(t > 1, " changements", " changement"), '
          'n & " sur " & t & " changements") & ", du plus récent au plus ancien"))')


def _fil():
    return [(f'{METIER}.Titre', '=Navigate(Scr_Pole, ScreenTransition.None)'), (POLE_NOM, '=Navigate(Scr_Site, ScreenTransition.None)'),
            (SITE_NOM, '=Navigate(Scr_Coupe, ScreenTransition.None)'),
            ('"Bloc " & gNav.Bloc & " · " & gNav.Etage', '=Navigate(Scr_Etage, ScreenTransition.None)'),
            ('"Local " & gNav.Local', '=Navigate(Scr_Local, ScreenTransition.None)'), ('"Historique"', None)]


def _choix(nom, champ, sel, w, h, horiz):
    """Galerie de filtres (même dessin que les disciplines de Scr_Elements) : fond Actif + texte accent si choisi."""
    nouveau = {'Rub': f'{{Rub: ThisItem.k, Src: gHistF.Src, Per: Coalesce(gHistF.Per, 0)}}',
               'Src': f'{{Rub: gHistF.Rub, Src: ThisItem.k, Per: Coalesce(gHistF.Per, 0)}}',
               'Per': f'{{Rub: gHistF.Rub, Src: gHistF.Src, Per: ThisItem.k}}'}[champ]
    tpl = [
        {f'{P}_btn{nom}': bouton(0, 0, w - (4 if horiz else 0), h, f'=Set(gHistF, {nouveau}); {VUE}',
                                 f'=ThisItem.t & ", " & ThisItem.N & If(ThisItem.N > 1, " changements", " changement") & If({sel}, ", filtre actif", ", filtrer")',
                                 Fill=f'=If({sel}, gPal.Actif, gPal.Transparent)',
                                 **({'BorderColor': f'=If({sel}, gPal.AccentTexte, gPal.Trait)', 'BorderThickness': '=1'} if horiz else {}))},
        # libellé et nombre bord à bord, marges droites à 0 : « Heloise (nom, service) » et « 3 dernières années » tiennent
        {f'{P}_lbl{nom}': lbl('=ThisItem.t', 12, 0, w - (54 if horiz else 34), h, 10, f'=If({sel}, gPal.AccentTexte, gPal.Encre)',
                              f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lbl{nom}N': lbl('=ThisItem.N', w - (42 if horiz else 22), 0, 30 if horiz else 18, h, 10, '=gPal.Encre2', '=FontWeight.Semibold',
                               Align='=Align.Right', PaddingRight='=0')},
    ]
    return tpl


def _ligne_tpl():
    i = lambda k: CX[k][0]  # noqa: E731
    w = lambda k: CX[k][1]  # noqa: E731
    fin_chg = CX['chg'][0] + CX['chg'][1]
    return [
        {f'{P}_rectFil': rect(19, 0, 2, f'If(ThisItem.Fin, 13, {HL})', '=gPal.Trait')},
        {f'{P}_imgPoint': img('=' + POINT, 14, 7, 12, 12)},
        {f'{P}_lblJour': lbl('=ThisItem.Jour', i('date'), 2, w('date'), 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblHeure': lbl('=ThisItem.Heure', i('date'), 24, w('date'), 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblChamp': lbl('=ThisItem.Champ', i('champ'), 2, w('champ'), 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                              Tooltip='=ThisItem.Champ')},
        {f'{P}_lblRubrique': lbl('=ThisItem.Rubrique', i('champ'), 24, w('champ'), 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblAvant': lbl('=ThisItem.Avant', i('chg'), 2, 'ThisItem.AvantW', 22, 11, '=gPal.Encre2', Strikethrough='=ThisItem.Avant <> "vide"',
                              Wrap='=false', PaddingRight='=0', Tooltip='="Avant : " & ThisItem.Avant')},
        {f'{P}_lblFleche': lbl('="→"', f'{P}_lblAvant.X + {P}_lblAvant.Width + 2', 2, 18, 22, 11, '=gPal.Encre2', Align='=Align.Center')},
        {f'{P}_lblApres': lbl('=ThisItem.Apres', f'{P}_lblFleche.X + 20', 2, f'{fin_chg} - {P}_lblFleche.X - 20', 22, 11, '=gPal.Encre',
                              '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', Tooltip='="Après : " & ThisItem.Apres')},
        {f'{P}_lblMotif': lbl('=ThisItem.Pourquoi', i('chg'), 24, w('chg'), 34, 10, '=gPal.Encre2', Italic='=true', Wrap='=true',
                              VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Tooltip='=ThisItem.Pourquoi')},
        {f'{P}_lblQui': lbl('=ThisItem.Qui', i('qui'), 2, w('qui'), 22, 11, '=gPal.Encre', Wrap='=false', Tooltip='=ThisItem.Qui')},
        {f'{P}_lblSource': lbl('=ThisItem.Source', i('qui'), 24, w('qui'), 18, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblRef': lbl('=ThisItem.Ref', i('ref'), 2, w('ref'), 22, 10, '=gPal.Encre2', Wrap='=false', Tooltip='=ThisItem.Ref')},
        {f'{P}_rectSep': rect(32, HL - 1, 'Parent.TemplateWidth - 32', 1, '=gPal.Ligne')},
    ]


def scr_historique():
    lab_btn = '"Local " & gNav.Local'
    res_tpl = [
        {f'{P}_rectSynSep': rect(0, 12, 1, 40, '=gPal.Trait', Visible='=ThisItem.o > 1')},
        {f'{P}_lblSynC': lbl('=ThisItem.c', 14, 6, 230, 16, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblSynV': lbl('=ThisItem.v', 14, 22, 230, 22, 13, '=If(ThisItem.al, gPal.Chaud, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false',
                             PaddingTop='=0', PaddingBottom='=0', Tooltip='=ThisItem.v')},
        {f'{P}_lblSynS': lbl('=ThisItem.s', 14, 44, 230, 16, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                             Tooltip='=ThisItem.s')},
    ]
    rub_items = ('=Filter(ForAll(RubHist As r, {k: r.k, t: r.t, o: r.o, N: If(IsBlank(r.k), CountRows(colHist), CountIf(colHist, Rubrique = r.k))}), '
                 'IsBlank(k) || N > 0)')
    src_items = '=ForAll(SrcHist As r, {k: r.k, t: r.t, N: If(IsBlank(r.k), CountRows(colHist), CountIf(colHist, Source = r.k))})'
    per_items = ('=ForAll(PerHist As r, {k: r.k, t: r.t, N: If(r.k = 0, CountRows(colHist), '
                 'CountIf(colHist, Tri >= DateAdd(Now(), -r.k, TimeUnit.Months)))})')
    sel_rub, sel_src, sel_per = ('Coalesce(gHistF.Rub, "") = ThisItem.k', 'Coalesce(gHistF.Src, "") = ThisItem.k',
                                 'Coalesce(gHistF.Per, 0) = ThisItem.k')
    vide_t = (f'=If({NON_LU}, "Historique non lu", {VIDE}, "Aucun changement enregistré pour ce local", "Aucun changement ne correspond aux filtres")')
    vide_s = (f'=If({NON_LU}, "Le journal MIHA et les demandes Heloise n\'ont pas pu être lus. Revenez à la fiche du local : la lecture sera refaite.", '
              f'{VIDE}, "Ni le journal MIHA ni les demandes Heloise de V2 ne contiennent de changement pour " & gCleLocal & ".", '
              '"Choisissez « Toutes » ou effacez les filtres.")')
    attente = ('=CountRows(colJournalAttente) & If(CountRows(colJournalAttente) > 1, " changements écrits", " changement écrit") & '
               '" dans HEL-ISE attendent leur ligne de journal : utilisez « Réécrire le journal » sur la fiche."')
    incomplet = f'=If(!({JO}), "Journal MIHA non lu : seules les demandes Heloise V2 sont affichées.", "Heloise V2 non lue : seul le journal MIHA est affiché.")'
    ch = [
        # lieu et titre (gabarit de Scr_Elements)
        {f'{P}_btnLocal': bouton(72, 72, f'LargeurTexte({lab_btn}, 11, false) + 54', 40, '=Navigate(Scr_Local, ScreenTransition.None)',
                                 '="Revenir à la fiche du local " & gNav.Local', BorderColor='=gPal.Bouton', BorderThickness='=1')},
        {f'{P}_imgLocal': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', 82, 84, 16, 16)},
        {f'{P}_lblLocal': lbl(f'={lab_btn}', 106, 72, f'LargeurTexte({lab_btn}, 11, false) + 12', 40, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTitre': lbl('="Historique du local " & gNav.Local', f'{P}_btnLocal.X + {P}_btnLocal.Width + 20', 62, 640, 36, 21, '=gPal.Encre',
                              '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': lbl("=gCleLocal & With({n: LookUp(colFiche, k = \"nom\", v)}, If(IsBlank(n), \"\", \" · \" & n)) & "
                             "\" · journal MIHA et demandes Heloise de V2, lecture seule\"",
                             f'{P}_btnLocal.X + {P}_btnLocal.Width + 20', 98, 760, 22, 11, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnImprimer': bouton(1194, 74, 156, 40, '=Navigate(Scr_HistA4, ScreenTransition.None)',
                                    '="Imprimer : fiche A4 de l\'historique affiché, filtres compris"', BorderColor='=gPal.Bouton', BorderThickness='=1',
                                    Visible='=!IsEmpty(colHistVue)')},
        {f'{P}_imgImprimer': img('=Ico2C("x_imprimer", If(gPal.Sombre, gPal.HxEncre, gPal.HxMarque), gPal.HxChaud)', 1208, 84, 20, 20,
                                 Visible='=!IsEmpty(colHistVue)')},
        {f'{P}_lblImprimer': lbl('="Imprimer"', 1238, 74, 104, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible='=!IsEmpty(colHistVue)', Wrap='=false')},
        {f'{P}_rectLieuBord': rect(56, 128, W - 56, 1, '=gPal.Trait')},
        # résumé de l'historique complet (5 cases)
        {f'{P}_galSynthese': C('Gallery@2.15.0', {'Items': '=' + RESUME_PAGE, 'X': '=72', 'Y': '=140', 'Width': '=1278', 'Height': '=64',
                                                'TemplateSize': '=255', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Surface',
                                                'BorderColor': '=gPal.Trait', 'BorderThickness': '=1',
                                                'AccessibleLabel': '="Résumé de l\'historique du local"'}, res_tpl, 'Horizontal')},
        # filtres : rubrique (colonne de gauche), source et période (au-dessus de la liste)
        {f'{P}_lblRubT': lbl('="Rubrique"', 72, 216, 184, 24, 10, '=gPal.Encre2', '=FontWeight.Semibold', Role='=TextRole.Heading2')},
        {f'{P}_galRub': C('Gallery@2.15.0', {'Items': rub_items, 'X': '=72', 'Y': '=242', 'Width': '=184', 'Height': '=CountRows(Self.AllItems) * 30',
                                             'TemplateSize': '=30', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                             'BorderThickness': '=0', 'AccessibleLabel': '="Filtrer par rubrique"'},
                          _choix('Rub', 'Rub', sel_rub, 184, 30, False), 'Vertical')},
        {f'{P}_lblEffacer': lbl('="Effacer les filtres"', 72, f'{P}_galRub.Y + {P}_galRub.Height + 8', 184, 30, 10, '=gPal.AccentTexte',
                                Underline='=true', Visible='=' + FILTRE_ACTIF, OnSelect=f'=Set(gHistF, {F_VIDE}); {VUE}', TabIndex='=0',
                                HoverColor='=gPal.Encre')},
        {f'{P}_lblAttente': lbl(attente, 72, 600, 184, 140, 10, '=gPal.Chaud', VerticalAlign='=VerticalAlign.Bottom',
                                Visible='=!IsEmpty(colJournalAttente)', Live='=Live.Polite')},
        {f'{P}_lblSrcT': lbl('="Source"', GX, 212, 52, 32, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_galSrc': C('Gallery@2.15.0', {'Items': src_items, 'X': '=322', 'Y': '=212', 'Width': '=390', 'Height': '=32', 'TemplateSize': '=130',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'AccessibleLabel': '="Filtrer par source"'}, _choix('Src', 'Src', sel_src, 130, 32, True), 'Horizontal')},
        {f'{P}_lblPerT': lbl('="Période"', 726, 212, 58, 32, 10, '=gPal.Encre2', '=FontWeight.Semibold')},
        {f'{P}_galPer': C('Gallery@2.15.0', {'Items': per_items, 'X': '=784', 'Y': '=212', 'Width': '=552', 'Height': '=32', 'TemplateSize': '=184',
                                             'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                             'AccessibleLabel': '="Filtrer par période"'}, _choix('Per', 'Per', sel_per, 184, 32, True), 'Horizontal')},
        {f'{P}_lblCompte': lbl('=' + COMPTE, GX, 250, 400, 24, 10, '=gPal.Encre2', Live='=Live.Polite', Wrap='=false')},
        {f'{P}_lblIncomplet': lbl(incomplet, 680, 250, 670, 24, 10, '=gPal.Chaud', Wrap='=false', Align='=Align.Right',
                                  Visible=f'=({JO}) <> ({HO})')},
        # frise
        {f'{P}_galLignes': C('Gallery@2.15.0', {'Items': '=colHistVue', 'X': f'={GX}', 'Y': f'={GY}', 'Width': f'={GW}', 'Height': f'={GH}',
                                                'TemplateSize': f'={HL}', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                                'BorderThickness': '=0',
                                                'AccessibleLabel': '="Historique du local, du plus récent au plus ancien : date, champ, avant, après, motif, auteur, source"'},
                             _ligne_tpl(), 'Vertical')},
        {f'{P}_lblVideT': lbl(vide_t, GX, 330, GW, 32, 15, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center',
                              Visible='=IsEmpty(colHistVue)', Live='=Live.Polite')},
        {f'{P}_lblVideTexte': lbl(vide_s, GX + 200, 366, GW - 400, 60, 11, '=gPal.Encre2', Align='=Align.Center', VerticalAlign='=VerticalAlign.Top',
                                  Visible='=IsEmpty(colHistVue)')},
    ] + statut(P, 32, 128) + T.entete(P, _fil()) + T.rail(P, 'true', False)
    vis = T.ecran_vis('Set(gRail, false)', VUE)
    return {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch}


# ====================================================================== Scr_HistA4 (feuille blanche, couleurs fixes, A4 paysage)
Q = 'ha4'
BLANC, ENCRE, ENCRE2, ACCENT, TRAIT, CHAUD, BANDE = ('#FFFFFF', '#14272A', '#4F6266', '#0F6B6E', '#C9D3D4', '#A4520B', '#EEF3F3')  # = Scr_Bordereau
cv = lambda h: f'=ColorValue("{h}")'  # noqa: E731
R4, HL4, Y4 = 12, 36, 270          # 12 lignes de 36 px par page (deux lignes de taille 10 tiennent), première ligne à y 270 (fin 702)
LIGNES4 = f'LastN(FirstN(colHistVue, locPage * {R4}), Max(0, Min({R4}, CountRows(colHistVue) - (locPage - 1) * {R4})))'
# colonnes : (titre, x, largeur)
COLS4 = [('N°', 40, 34), ('Date', 74, 90), ('Champ · rubrique', 164, 174), ('Avant', 338, 190), ('Après', 528, 190), ('Par', 718, 120),
         ('Source · réf.', 838, 180), ('Motif · origine', 1018, 308)]
SITE = 'LookUp(colSites, ID = gNav.SiteId)'
FCH = lambda k: f'LookUp(colFiche, k = "{k}", v)'  # noqa: E731
IDENT4 = [
    ('Site', f"With({{s: {SITE}}}, s.'nom complèt' & If(IsBlank(s.'Code Site'), \"\", \" (\" & s.'Code Site' & \")\"))"),
    ('Adresse', f'With({{s: {SITE}}}, Trim(s.rue) & If(IsBlank(s.ville), "", ", " & Trim(s.CP & " " & s.ville)))'),
    ('Bloc · niveau', '"Bloc " & gNav.Bloc & " · " & gNav.Etage'),
    ('Local', f'gCleLocal & With({{n: {FCH("nom")}}}, If(IsBlank(n), "", " · " & n))'),
    ('Service', FCH('service')),
    ('Projet · N° FM', FCH('pid')),
    ('Changements imprimés', 'If(IsEmpty(colHistVue), "aucun", CountRows(colHistVue) & " sur " & CountRows(colHist) & " · " & Last(colHistVue).Jour & '
                             '" → " & First(colHistVue).Jour)'),
    ('Filtre', FILTRE_TXT),
]


def _ligne4():
    c = {t: (x - 40 + 6, w - 8) for t, x, w in COLS4}
    L = lambda t, texte, y, h, taille, coul, **kw: lbl(texte, c[t][0], y, c[t][1], h, taille, coul, PaddingTop='=0', PaddingBottom='=0', **kw)  # noqa
    return [
        {f'{Q}_rectSep': rect(0, HL4 - 1, 'Parent.TemplateWidth', 1, cv(TRAIT))},
        {f'{Q}_lblN': L('N°', '=ThisItem.N', 0, HL4, 10, cv(ENCRE2), VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblJour': L('Date', '=ThisItem.Jour', 3, 16, 10, cv(ENCRE), weight='=FontWeight.Semibold', Wrap='=false')},
        {f'{Q}_lblHeure': L('Date', '=ThisItem.Heure', 19, 14, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblChamp': L('Champ · rubrique', '=ThisItem.Champ', 3, 16, 10, cv(ENCRE), weight='=FontWeight.Semibold', Wrap='=false')},
        {f'{Q}_lblRub': L('Champ · rubrique', '=ThisItem.Rubrique', 19, 14, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblAvant': L('Avant', '=ThisItem.Avant', 0, HL4, 10, cv(ENCRE2), Strikethrough='=ThisItem.Avant <> "vide"', Wrap='=true',
                            VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblApres': L('Après', '=ThisItem.Apres', 0, HL4, 10, cv(ENCRE), weight='=FontWeight.Semibold', Wrap='=true',
                            VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblQui': L('Par', '=ThisItem.Qui', 0, HL4, 10, cv(ENCRE), Wrap='=true', VerticalAlign='=VerticalAlign.Middle')},
        {f'{Q}_lblSrc': L('Source · réf.', '=ThisItem.Source', 3, 16, 10, cv(ENCRE), Wrap='=false')},
        {f'{Q}_lblRef': L('Source · réf.', '=ThisItem.Ref', 19, 14, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblMotif': L('Motif · origine', '=ThisItem.Pourquoi', 0, HL4, 9, cv(ENCRE2), Italic='=true', Wrap='=true',
                            VerticalAlign='=VerticalAlign.Middle')},
    ]


def scr_hista4():
    outils = [  # barre d'outils, masquée à l'impression (modèle Scr_Bordereau)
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
        {f'{Q}_imgImprimer': img('=Ico2C("x_imprimer", gPal.HxMarque, gPal.HxChaud)', 1210, 12, 20, 20, Visible='=!locImpr')},
        {f'{Q}_lblImprimer': lbl('="Imprimer"', 1238, 4, 106, 36, 11, '=gPal.Marque', '=FontWeight.Semibold', Visible='=!locImpr')},
        {f'{Q}_tmrImpr': C('Timer@2.1.0', {'Duration': '=4000', 'Start': '=locImpr', 'AutoStart': '=false', 'Repeat': '=false',
                                            'OnTimerEnd': '=UpdateContext({locImpr: false})', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})},
    ]
    feuille = [
        {f'{Q}_lblMarque': lbl('="HELORA · MIHA · HISTORIQUE DU LOCAL"', 40, 54, 500, 20, 10, cv(ACCENT), '=FontWeight.Semibold', Wrap='=false')},
        {f'{Q}_lblTitre': lbl('="Historique du local " & gCleLocal', 40, 74, 900, 34, 18, cv(ENCRE), '=FontWeight.Semibold', Role='=TextRole.Heading1',
                              Wrap='=false')},
        {f'{Q}_lblSynth': lbl('=With({au: Distinct(colHistVue, Qui)}, CountRows(colHistVue) & If(CountRows(colHistVue) > 1, " changements", " changement") & '
                              '" · " & CountRows(au) & If(CountRows(au) > 1, " auteurs : ", " auteur : ") & Concat(au, Value, ", "))',
                              40, 106, 900, 20, 10, cv(ENCRE2), Wrap='=false')},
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
        {f'{Q}_lblLegende': lbl('="Avant barré : valeur remplacée. « vide » : champ non renseigné. Heure absente : demande Heloise de V2, '
                                'dont seuls le nom et le service qui changent sont indiqués."', 40, Y4 + R4 * HL4 + 2, 1286, 16, 9, cv(ENCRE2), Wrap='=false',
                                PaddingTop='=0', PaddingBottom='=0')},
        {f'{Q}_rectPied': rect(40, 730, 1286, 1, cv(TRAIT))},
        {f'{Q}_lblSource': lbl('="Sources : « MIHA - Journal des locaux » et « Heloise - Room Change Request Details », lues le " & '
                               'Text(gFicheQuand, "dd/mm/yyyy à hh:mm") & ". Généré par MIHA."',
                               40, 734, 900, 28, 9, cv(ENCRE2), Wrap='=false')},
        {f'{Q}_lblVisa': lbl('="Visa : ................................................"', 1000, 734, 326, 28, 10, cv(ENCRE2), Align='=Align.Right')},
    ]
    vis = T.ecran_vis('Set(gRail, false)', f'UpdateContext({{locPage: 1, locImpr: false, locPages: Max(1, RoundUp(CountRows(colHistVue) / {R4}, 0)), '
                                           'locEdite: Now()})')
    return {'Properties': {'Fill': cv(BLANC), 'OnVisible': vis}, 'Children': feuille + outils}


def _emet(nom, ecran, voile):
    """Émission indépendante de l'état de tools/ : nettoyage et premier plan de miha, puis (Scr_Historique) l'encadrement
    de la recherche et le voile de chargement de la table C, comme les autres écrans de travail."""
    miha._nettoie(ecran.get('Children'))
    miha._premier_plan(ecran.get('Children'), miha._tous_noms(ecran.get('Children'), set()))
    if voile:
        import chargement as CH
        CH._parcours(ecran.get('Children'), 'Chargement', [0])
        ecran['Children'] = ecran['Children'] + CH.voile(P)
    return emit_brut(nom, ecran)


def nouveaux():
    return [('Scr_Historique', _emet('Scr_Historique', scr_historique(), True)), ('Scr_HistA4', _emet('Scr_HistA4', scr_hista4(), False))]
