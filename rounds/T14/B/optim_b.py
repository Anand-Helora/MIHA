"""T14, table B (code-simplifier + database-reviewer) : moins de calcul dans les contrôles et au chargement.

Post-traitement du YAML produit par tools/miha_t13.py. Chaque remplacement est exact et compté :
si le générateur change, un assert casse net.

  ecran(nom, yaml_txt) -> yaml_txt
  formules(en_txt)     -> en_txt   (rien à changer dans App.Formulas pour cette table)

Optimisations (détail et risques dans PROPOSITION.md) :
  B1 clé d'étage gEtageVu au lieu de gNav dans les listes (Scr_Local, Scr_Etage, Scr_Elements, Scr_Utilisation)
  B2 gLoc : une seule lecture de colLocaux par local (Scr_Local)
  B3 gBlocs et gPlan recalculés seulement si le site ou l'étage change
  B4 colFamRef : partie fixe des familles RGIE calculée une fois ; colonne Prem précalculée
  B5 options de choix (Choices) une fois par session (gOpts)
  B6 colElem relu par Scr_Elements seulement si le local a changé (gElemCle)
  B7 formules simplifiées par With ; numéro de local précalculé (NumLoc) ; colonnes nt / nv dans colFiche
"""
import re

K = 'gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"'


# ---------------------------------------------------------------- outils
def rep(txt, old, new, n):
    """Remplace exactement n occurrences de old."""
    c = txt.count(old)
    assert c == n, f'attendu {n} fois, trouvé {c} : {old[:90]!r}'
    return txt.replace(old, new)


def _spans(y):
    """{(contrôle, propriété): (début, fin)} du texte de formule de chaque propriété (ligne simple ou bloc |-)."""
    out, ctl, pos = {}, None, 0
    lines = y.split('\n')
    offs = []
    for ln in lines:
        offs.append(pos)
        pos += len(ln) + 1
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r'^\s+- ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            ctl = m.group(1); i += 1; continue
        m = re.match(r'^  ([A-Za-z0-9_]+):\s*$', ln)          # écran
        if m:
            ctl = m.group(1); i += 1; continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*=', ln)
        if m:
            out[(ctl, m.group(2))] = (offs[i], offs[i] + len(ln)); i += 1; continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*\|-?$', ln)
        if m:
            ind = len(m.group(1)); j = i + 1
            while j < len(lines) and lines[j].strip() and len(lines[j]) - len(lines[j].lstrip()) > ind:
                j += 1
            out[(ctl, m.group(2))] = (offs[i], offs[j - 1] + len(lines[j - 1])); i = j; continue
        i += 1
    return out


def rep_prop(y, ctl, prop, old, new, n=1):
    """Remplace dans la seule propriété ctl.prop (n occurrences exactes)."""
    sp = _spans(y)
    assert (ctl, prop) in sp, f'propriété absente : {ctl}.{prop}'
    a, b = sp[(ctl, prop)]
    return y[:a] + rep(y[a:b], old, new, n) + y[b:]


def _bloc(txt, debut):
    """Texte complet de l'appel qui commence à `debut` (parenthèses équilibrées, hors chaînes)."""
    i = txt.index(debut); j = i + len(debut) - 1; prof = 0; ch = False
    while True:
        c = txt[j]
        if c == '"':
            ch = not ch
        elif not ch:
            if c == '(':
                prof += 1
            elif c == ')':
                prof -= 1
                if prof == 0:
                    return txt[i:j + 1]
        j += 1


# ---------------------------------------------------------------- B3 : gBlocs, gPlan seulement si le site / l'étage change
BLOCS = 'Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site));'
KB = 'gNav.Pole & "/" & gNav.Site & "/" & CountRows(colBU)'
BLOCS_N = f'If(gBlocsCle <> {KB}, Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); Set(gBlocsCle, {KB}));'

PLAN = ("Set(gPlan, With({x: Filter(colPrisme, BU.Value = gNav.Site & \"/\" & gNav.Bloc & \"/\" & gNav.Etage)}, "
        "With({a: First(Sort(Filter(x, Disc_Type.Value = \"ARC-PAR\"), 'Date de l''indice', SortOrder.Descending))}, "
        "If(IsBlank(a), First(Sort(Filter(x, Disc_Type.Value = \"ARC-SER\"), 'Date de l''indice', SortOrder.Descending)), a))));")
KP = f'{K} & CountRows(colPrisme)'
PLAN_N = f'If(gPlanCle <> {KP}, {PLAN} Set(gPlanCle, {KP}));'

# ---------------------------------------------------------------- B1 : clé d'étage
ETVU = 'Set(gEtageVu, k)))'                       # fin du bloc « étage » (Set, With, If)
ETVU_N = f'Set(gEtageVu, k)), If(gEtageVu <> {K}, Set(gEtageVu, {K})))'

# ---------------------------------------------------------------- B6 : colElem par local
ELEM_LOC = "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)), Clear(colElem))"
ELEM_LOC_N = ("IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); Set(gElemCle, gCleLocal), "
              "Clear(colElem); Set(gElemCle, \"\"))")
ELEM_EL = ("IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); true, Clear(colElem); "
           "Set(gMsg, \"HEL-Element n'a pas pu être lu : \" & FirstError.Message));")
ELEM_EL_N = ("If(gElemCle <> gCleLocal, IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); "
             "Set(gElemCle, gCleLocal); true, Clear(colElem); Set(gElemCle, \"\"); "
             "Set(gMsg, \"HEL-Element n'a pas pu être lu : \" & FirstError.Message)));")

# ---------------------------------------------------------------- B4 : familles RGIE
INFL_DEBUT = 'ClearCollect(colInflAff, ForAll(Distinct(colRefInfl, CodeFamille) As f,'
INFL_N = (
    "If(CountRows(colFamRef) = 0 || gFamRefN <> CountRows(colRefInfl), "
    "ClearCollect(colFamRef, With({t: ForAll(Distinct(colRefInfl, CodeFamille) As f, With({fam: Filter(colRefInfl, CodeFamille = f.Value)}, "
    "With({p: First(fam)}, {Fam: f.Value, Lib: p.'LibelléFamille', Dom: p.Domaine, "
    "ODom: Min(Filter(colRefInfl, Domaine = p.Domaine), Value(OrdreAffichage)), OFam: Min(fam, Value(OrdreAffichage)), NbVal: CountRows(fam)})))}, "
    "ForAll(t As x, Patch(x, {Prem: x.OFam = Min(Filter(t, Dom = x.Dom), OFam)})))); "
    "Set(gFamRefN, CountRows(colRefInfl))); "
    "ClearCollect(colInflAff, ForAll(colFamRef As f, With({i: LookUp(colInfl, CodeInfluence = f.Fam && Local.Value = gCleLocal)}, "
    "With({r: If(IsBlank(i), Blank(), LookUp(colRefInfl, ID = i.InfluenceSelectionnee.Id))}, "
    "{Fam: f.Fam, Lib: f.Lib, Dom: f.Dom, ODom: f.ODom, OFam: f.OFam, NbVal: f.NbVal, Prem: f.Prem, "
    "LigneID: Coalesce(i.ID, 0), RefID: Coalesce(r.ID, 0), Code: r.CodeComplet, Val: r.'LibelléCourt', "
    "Normal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\", Saisi: !IsBlank(r), eRef: Coalesce(r.ID, 0), eCode: r.CodeComplet, "
    "eVal: r.'LibelléCourt', eNormal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\"}))))")
PREM = 'ThisItem.OFam = Min(Filter(colInflAff, Dom = ThisItem.Dom), OFam)'


def _infl(y, n):
    """Remplace les n constructions identiques de colInflAff."""
    blocs = {_bloc(y[i:], INFL_DEBUT[:len('ClearCollect(')]) for i in [m.start() for m in re.finditer(re.escape(INFL_DEBUT), y)]}
    assert len(blocs) == 1, f'constructions de colInflAff différentes : {len(blocs)}'
    return rep(y, blocs.pop(), INFL_N, n)


# ---------------------------------------------------------------- B5 : options de choix
CHOIX = [("typ", "Type de local"), ("sol", "Type de Sol"), ("feu", "Degré de protection incendie"), ("elec", "Degré de protection électrique")]
OPTS = 'If(IsBlank(gOpts.typ), Set(gOpts, {' + ', '.join(
    f"{k}: \";\" & Concat(Choices([@'HEL-ISE'].'{c}'), Value, \";\")" for k, c in CHOIX) + '})); '


# ---------------------------------------------------------------- écrans
def _local(y):
    # B3
    y = rep(y, BLOCS, BLOCS_N, 2)
    y = rep(y, PLAN, PLAN_N, 2)
    # B1 : gEtageVu tenu à jour aussi quand l'étage est déjà en cache ; la liste ne dépend plus de gNav
    y = rep(y, ETVU, ETVU_N, 2)
    y = rep_prop(y, 'loc_galListe', 'Items', f'SortByColumns(Filter(colLocaux, StartsWith(Title, {K})), "Title")',
                 'AddColumns(SortByColumns(Filter(colLocaux, StartsWith(Title, gEtageVu)), "Title"), NumLoc, Last(Split(Title, "/")).Value)')
    y = rep_prop(y, 'loc_lblListeT', 'Text', f'Filter(colLocaux, StartsWith(Title, {K}))', 'Filter(colLocaux, StartsWith(Title, gEtageVu))')
    num = 'Last(Split(ThisItem.Title, "/")).Value'
    y = rep_prop(y, 'loc_lblLNum', 'Text', num, 'ThisItem.NumLoc')
    y = rep_prop(y, 'loc_btnL', 'OnSelect', num, 'ThisItem.NumLoc')
    y = rep_prop(y, 'loc_btnL', 'AccessibleLabel', num, 'ThisItem.NumLoc')
    # B2 : gLoc
    y = rep(y, 'Set(gCleInfl, CleInfl(gCleLocal));', 'Set(gCleInfl, CleInfl(gCleLocal)); Set(gLoc, LookUp(colLocaux, Title = gCleLocal));', 3)
    y = rep(y, 'Set(gLocalID, LookUp(colLocaux, Title = gCleLocal, ID)); Set(gProjetID, LookUp(colLocaux, Title = gCleLocal).Project_Info.Id);',
            'Set(gLocalID, gLoc.ID); Set(gProjetID, gLoc.Project_Info.Id);', 3)
    # B5 + B2 : colFiche
    y = rep(y, 'ClearCollect(colFiche, With({l: LookUp(colLocaux, Title = gCleLocal), pr: gProjet}',
            OPTS + 'ClearCollect(colFiche, With({l: gLoc, pr: gProjet}', 3)
    for k, c in CHOIX:
        y = rep(y, f"opts: \";\" & Concat(Choices([@'HEL-ISE'].'{c}'), Value, \";\")", f'opts: gOpts.{k}', 3)
    y = rep_prop(y, 'loc_lblTitre', 'Text', 'LookUp(colLocaux, Title = gCleLocal)', 'gLoc')
    y = rep_prop(y, 'loc_lblSousT', 'Text', 'LookUp(colLocaux, Title = gCleLocal)', 'gLoc', 3)
    # B6 : colElem lu par la fiche, marqué pour Scr_Elements
    y = rep(y, ELEM_LOC, ELEM_LOC_N, 3)
    # B4
    y = _infl(y, 3)
    # B7 : With au lieu de calculs répétés
    nchg = 'CountIf(colFiche, edit && Coalesce(e, "") <> Coalesce(v, ""))'
    y = rep_prop(y, 'loc_lblAction', 'Text',
                 f'If(locEdit, "Relire · " & {nchg} & If({nchg} > 1, " changements", " changement"), "Modifier")',
                 f'If(locEdit, With({{n: {nchg}}}, "Relire · " & n & If(n > 1, " changements", " changement")), "Modifier")')
    # B7 bis : colonnes nt (champs de la rubrique) et nv (champs renseignés à la lecture) précalculées dans colFiche ;
    # hors modification, les titres de rubrique ne parcourent plus colFiche à chaque ligne.
    fiches = {_bloc(y[m.start():], 'ClearCollect(') for m in re.finditer(re.escape('ClearCollect(colFiche, '), y)}
    assert len(fiches) == 1, 'constructions de colFiche différentes'
    f0 = fiches.pop(); arg = f0[len('ClearCollect(colFiche, '):-1]
    y = rep(y, f0, 'ClearCollect(colFiche, With({t: ' + arg + '}, ForAll(t As x, Patch(x, {nt: CountIf(t, rub = x.rub && typ <> "titre"), '
                   'nv: CountIf(t, rub = x.rub && typ <> "titre" && !IsBlank(v))}))))', 3)
    rem = 'CountIf(colFiche, rub = ThisItem.rub && typ <> "titre" && !IsBlank(If(locEdit, e, v)))'
    tot = 'CountIf(colFiche, rub = ThisItem.rub && typ <> "titre")'
    rem_n = 'If(locEdit, CountIf(colFiche, rub = ThisItem.rub && typ <> "titre" && !IsBlank(e)), ThisItem.nv)'
    y = rep_prop(y, 'loc_lblVal', 'Text', f'If(ThisItem.typ = "titre", {rem} & " / " & {tot},',
                 f'If(ThisItem.typ = "titre", {rem_n} & " / " & ThisItem.nt,')
    y = rep_prop(y, 'loc_lblVal', 'Color', f'If(ThisItem.typ = "titre", If({rem} = {tot}, gPal.AccentTexte, gPal.Encre2),',
                 f'If(ThisItem.typ = "titre", If({rem_n} = ThisItem.nt, gPal.AccentTexte, gPal.Encre2),')
    y = rep_prop(y, 'loc_rectRempli', 'Width', f'(Parent.TemplateWidth - 40) * {rem} / Max({tot}, 1)',
                 f'(Parent.TemplateWidth - 40) * {rem_n} / Max(ThisItem.nt, 1)')
    y = rep_prop(y, 'loc_rectRempli', 'Visible', f'ThisItem.typ = "titre" && {rem} > 0', f'ThisItem.typ = "titre" && {rem_n} > 0')
    return y


def _etage(y):
    y = rep(y, BLOCS, BLOCS_N, 2)
    y = rep(y, PLAN, PLAN_N, 2)
    # B1 : seules les formules des contrôles (pas les On…) passent sur gEtageVu
    for ctl, prop, n in [('eta_galLocaux', 'Items', 1), ('eta_lblPied', 'Text', 1), ('eta_lblServS', 'Text', 1), ('eta_galServices', 'Items', 1)]:
        y = rep_prop(y, ctl, prop, f'Filter(colLocaux, StartsWith(Title, {K})', 'Filter(colLocaux, StartsWith(Title, gEtageVu)', n)
    for ctl, prop in [('eta_lblLu', 'Text'), ('eta_lblListeT', 'Text'), ('eta_lblListeD', 'Text'), ('eta_lblListeD', 'Color'), ('eta_lblPied', 'Text')]:
        y = rep_prop(y, ctl, prop, f'LookUp(colEtagesLus, Cle = {K})', 'LookUp(colEtagesLus, Cle = gEtageVu)')
    return y


def _elements(y):
    y = rep(y, ELEM_EL, ELEM_EL_N, 2)
    y = rep_prop(y, 'ele_galVoisins', 'Items', f'StartsWith(Code, {K})', 'StartsWith(Code, gEtageVu)')
    return y


def _influences(y):
    y = _infl(y, 2)
    y = rep_prop(y, 'inf_rectLSep', 'Fill', PREM, 'ThisItem.Prem')
    y = rep_prop(y, 'inf_lblDom', 'Visible', PREM, 'ThisItem.Prem')
    fam = 'LookUp(colInflAff, Fam = locFam)'
    y = rep_prop(y, 'inf_lblFeuilleT', 'Text', f'{fam}.Fam & " · " & {fam}.Lib', f'With({{a: {fam}}}, a.Fam & " · " & a.Lib)')
    y = rep_prop(y, 'inf_lblFeuilleS', 'Text',
                 f'{fam}.Dom & " · " & {fam}.NbVal & " valeurs · encodée : " & If({fam}.Saisi, {fam}.Code & " · " & {fam}.Val, "aucune")',
                 f'With({{a: {fam}}}, a.Dom & " · " & a.NbVal & " valeurs · encodée : " & If(a.Saisi, a.Code & " · " & a.Val, "aucune"))')
    y = rep_prop(y, 'inf_imgRadio', 'Image', f'ThisItem.ID = If(locEdit, {fam}.eRef, {fam}.RefID)',
                 f'ThisItem.ID = With({{a: {fam}}}, If(locEdit, a.eRef, a.RefID))')
    y = rep_prop(y, 'inf_lblVTag', 'Text',
                 f'Trim(If(ThisItem.ID = {fam}.RefID, "actuelle", "") & If(ThisItem.EstValeurNormale.Value = "Oui", If(ThisItem.ID = {fam}.RefID, " · ", "") & "normale", ""))',
                 f'With({{c: ThisItem.ID = {fam}.RefID}}, Trim(If(c, "actuelle", "") & If(ThisItem.EstValeurNormale.Value = "Oui", If(c, " · ", "") & "normale", "")))')
    n = 'CountIf(colInflAff, eRef <> RefID)'
    y = rep_prop(y, 'inf_lblAction', 'Text', f'If(locEdit, "Relire · " & {n} & If({n} > 1, " changements", " changement"), "Modifier")',
                 f'If(locEdit, With({{n: {n}}}, "Relire · " & n & If(n > 1, " changements", " changement")), "Modifier")')
    return y


def _fiche_infl(y):
    y = rep_prop(y, 'fic_rectSep', 'Fill', PREM, 'ThisItem.Prem')
    y = rep_prop(y, 'fic_lblC0', 'Text', PREM, 'ThisItem.Prem')
    return y


def _coupe(y):
    return rep(y, BLOCS, BLOCS_N, 2)


def _utilisation(y):
    return rep_prop(y, 'uti_ddTous', 'Items', 'StartsWith(Title, gNav.Site & "/")', 'StartsWith(Title, Left(gEtageVu, Find("/", gEtageVu)))')


ECRANS = {'Scr_Local': _local, 'Scr_Etage': _etage, 'Scr_Elements': _elements, 'Scr_Influences': _influences,
          'Scr_FicheInfl': _fiche_infl, 'Scr_Coupe': _coupe, 'Scr_Utilisation': _utilisation}


def ecran(nom, yaml_txt):
    f = ECRANS.get(nom)
    return f(yaml_txt) if f else yaml_txt


def formules(en_txt):
    """Rien à ajouter : les caches de B sont des variables et collections posées par les écrans
    (une formule nommée ne peut pas les écrire). Vérifie seulement que les noms ajoutés sont libres."""
    for nom in ('gLoc', 'gOpts', 'nt', 'nv', 'gElemCle', 'gBlocsCle', 'gPlanCle', 'colFamRef', 'gFamRefN', 'NumLoc', 'Prem'):
        assert not re.search(rf'\b{nom}\b', en_txt), f'nom déjà pris dans App.Formulas : {nom}'
    return en_txt
