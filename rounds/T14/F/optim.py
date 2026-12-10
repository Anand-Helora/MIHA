"""MIHA, T14, fusion F (base optim_a de la table A, greffes de la table B) : voir ARBITRAGE.md et NOTES.md.

Post-traitement du YAML produit par tools/miha_t13.py. Autonome : n'importe que a_t13 (générateur T13, déjà dans
le chemin de miha_t13). Chaque remplacement est exact et compté (assert) : si le générateur change, ça casse net.

  ecran(nom, yaml_txt) -> yaml_txt
  formules(en_txt)     -> en_txt   (vérifie seulement que les noms ajoutés sont libres)

Repères (ARBITRAGE.md) : A1 cache de fiche 10 min ; A3 colFiche mise à jour en place + colRub ; A5 lectures parallèles ;
A6 pas de relecture (10 min) ; B1 clé d'étage gEtageVu (y compris la liste de gauche, NumLoc) ; B2 = gLoc ;
B3 gBlocs / gPlan gardés ; B4 colFamRef + Prem ; B5 gOpts ; B7 With.
Corrections des revues (RELECTURE_F, REVUE_ECC) : C1 + gFicheMod, I1 + Select(loc_btnExtra), M1 gProjCle, M2, D1, D2.

Variables et collections introduites (toutes globales) :
  gFicheCle / gFicheQuand, gInflCle / gInflQuand, gElemCle / gElemQuand, gJourCle, gHelCle   (A1, A6)
  gLoc (B2) ; gBlocsCle, gPlanCle (B3) ; colFamRef, gFamRefN (B4) ; gOpts (B5) ; colRub (A3) ; gElE1…gElE5 (A5)
Invalidation : entrée de Scr_Relire et de Scr_Utilisation, relecture d'un étage (3 copies sur Scr_Local, 3 sur Scr_Etage),
« Réécrire le journal » ; chemin rapide refusé si le 'Modifié' du local dans colLocaux a bougé (gFicheMod).
"""
import re
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
import a_t13 as A

TTL = 10  # minutes, comme le cache d'étage existant
K = 'gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"'
NCEL = A.NLIG * A.NCOL


# ================================================================== outils
def rep(txt, ancien, nouveau, n=1):
    c = txt.count(ancien)
    assert c == n, f'{c} occurrence(s) au lieu de {n} : {ancien[:90]!r}'
    return txt.replace(ancien, nouveau)


def _spans(y):
    """{(contrôle, propriété): (début, fin)} du texte de chaque propriété (ligne simple ou bloc |-)."""
    out, ctl, pos, offs = {}, None, 0, []
    lignes = y.split('\n')
    for ln in lignes:
        offs.append(pos); pos += len(ln) + 1
    i = 0
    while i < len(lignes):
        ln = lignes[i]
        m = re.match(r'^\s+- ([A-Za-z0-9_]+):\s*$', ln) or re.match(r'^  ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            ctl = m.group(1); i += 1; continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*=', ln)
        if m:
            out[(ctl, m.group(2))] = (offs[i], offs[i] + len(ln)); i += 1; continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*\|-?$', ln)
        if m:
            ind = len(m.group(1)); j = i + 1
            while j < len(lignes) and lignes[j].strip() and len(lignes[j]) - len(lignes[j].lstrip()) > ind:
                j += 1
            out[(ctl, m.group(2))] = (offs[i], offs[j - 1] + len(lignes[j - 1])); i = j; continue
        i += 1
    return out


def rep_prop(y, ctl, prop, ancien, nouveau, n=1):
    """Remplace dans la seule propriété ctl.prop (n occurrences exactes)."""
    sp = _spans(y)
    assert (ctl, prop) in sp, f'propriété absente : {ctl}.{prop}'
    a, b = sp[(ctl, prop)]
    return y[:a] + rep(y[a:b], ancien, nouveau, n) + y[b:]


# ================================================================== B4 : familles RGIE (colFamRef + Prem), une seule source de texte
FAM_PREP = (
    "If(CountRows(colFamRef) = 0 || gFamRefN <> CountRows(colRefInfl), "
    "ClearCollect(colFamRef, With({t: ForAll(Distinct(colRefInfl, CodeFamille) As f, With({fam: Filter(colRefInfl, CodeFamille = f.Value)}, "
    "With({p: First(fam)}, {Fam: f.Value, Lib: p.'LibelléFamille', Dom: p.Domaine, "
    "ODom: Min(Filter(colRefInfl, Domaine = p.Domaine), Value(OrdreAffichage)), OFam: Min(fam, Value(OrdreAffichage)), NbVal: CountRows(fam)})))}, "
    "ForAll(t As x, Patch(x, {Prem: x.OFam = Min(Filter(t, Dom = x.Dom), OFam)})))); "
    "Set(gFamRefN, CountRows(colRefInfl)))")
INFL_AFF2 = (
    "ClearCollect(colInflAff, ForAll(colFamRef As f, With({i: LookUp(colInfl, CodeInfluence = f.Fam && Local.Value = gCleLocal)}, "
    "With({r: If(IsBlank(i), Blank(), LookUp(colRefInfl, ID = i.InfluenceSelectionnee.Id))}, "
    "{Fam: f.Fam, Lib: f.Lib, Dom: f.Dom, ODom: f.ODom, OFam: f.OFam, NbVal: f.NbVal, Prem: f.Prem, "
    "LigneID: Coalesce(i.ID, 0), RefID: Coalesce(r.ID, 0), Code: r.CodeComplet, Val: r.'LibelléCourt', "
    "Normal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\", Saisi: !IsBlank(r), eRef: Coalesce(r.ID, 0), eCode: r.CodeComplet, "
    "eVal: r.'LibelléCourt', eNormal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\"}))))")
INFL_AFF_NEW = f'{FAM_PREP}; {INFL_AFF2}'
REMISE = 'UpdateIf(colInflAff, true, {eRef: RefID, eCode: Code, eVal: Val, eNormal: Normal})'
PREM = 'ThisItem.OFam = Min(Filter(colInflAff, Dom = ThisItem.Dom), OFam)'


# ================================================================== B5 + B2 : première construction de colFiche
CHOIX = [("typ", "Type de local"), ("sol", "Type de Sol"), ("feu", "Degré de protection incendie"), ("elec", "Degré de protection électrique")]
OPTS = 'If(IsBlank(gOpts.typ), Set(gOpts, {' + ', '.join(
    f"{k}: \";\" & Concat(Choices([@'HEL-ISE'].'{c}'), Value, \";\")" for k, c in CHOIX) + '}))'


def fiche_construction():
    f = rep(A.fiche_fx(), 'ClearCollect(colFiche, With({l: LookUp(colLocaux, Title = gCleLocal), pr: gProjet}',
            'ClearCollect(colFiche, With({l: gLoc, pr: gProjet}')
    for k, c in CHOIX:
        f = rep(f, f"\";\" & Concat(Choices([@'HEL-ISE'].'{c}'), Value, \";\")", f'gOpts.{k}')
    return f'{OPTS}; {f}'


# ================================================================== A3 : mise à jour en place + colRub
def fiche_maj():
    """colFiche a déjà ses 39 cellules (structure fixe) : on ne remplace que v puis e (pas de reconstruction de la galerie,
    pas de Choices). Sinon, première construction."""
    cas = []
    for c, rk, rt, champs in A.RUBRIQUES:
        for k, lib, typ, src, edit, col, u in champs:
            cas.append(f'"{k}", {A._lire(src, col)}')
    upd = ('With({l: gLoc, pr: gProjet}, UpdateIf(colFiche, typ <> "titre" && typ <> "vide", {v: Switch(k, ' + ', '.join(cas) + ')})); '
           'UpdateIf(colFiche, true, {e: v})')
    return f'If(CountRows(colFiche) = {NCEL}, {upd}, {fiche_construction()})'


# compteurs de rubrique, recalculés après chaque construction ou mise à jour de colFiche (v ne change qu'à ces moments)
RUB = ('ClearCollect(colRub, ForAll(Filter(colFiche, typ = "titre") As r, {rub: r.rub, nt: CountIf(colFiche, rub = r.rub && typ <> "titre"), '
       'nv: CountIf(colFiche, rub = r.rub && typ <> "titre" && !IsBlank(v))}))')


# ================================================================== chaîne de lecture de la fiche (3 copies dans Scr_Local)
def extra_ancien():
    """Texte exact de la lecture « fiche » de T13 (sans l'encadrement gCharge) ; suivi de colHist, inchangé."""
    return ("Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLocalID, LookUp(colLocaux, Title = gCleLocal, ID)); "
            "Set(gProjetID, LookUp(colLocaux, Title = gCleLocal).Project_Info.Id); "
            "Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ID = gProjetID))); "
            "Concurrent(If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))), "
            "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))), Clear(colInfl)), "
            "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)), Clear(colElem)), "
            "IfError(ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)), Clear(colJournal)), "
            "IfError(ClearCollect(colHelDet, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)), Clear(colHelDet))); "
            f'{A.fiche_fx()}; {A.INFL_AFF}; ')


DEBUT = 'Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLoc, LookUp(colLocaux, Title = gCleLocal)); '


def extra_nouveau():
    """A5 : projet en parallèle ; A1/A6 : clés posées seulement si la lecture a réussi ; A3 + colRub ; B4."""
    return (DEBUT + 'Set(gLocalID, gLoc.ID); Set(gProjetID, gLoc.Project_Info.Id); '
            'Set(gFicheCle, ""); Set(gInflCle, ""); Set(gElemCle, ""); Set(gJourCle, ""); Set(gHelCle, ""); Set(gProjCle, ""); '
            "Concurrent(If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))), "
            "IfError(Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ID = gProjetID))); Set(gProjCle, gCleLocal), Set(gProjet, Blank()); Set(gProjCle, \"\")), "
            "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))); Set(gInflCle, gCleLocal); Set(gInflQuand, Now()), Clear(colInfl)), "
            "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); Set(gElemCle, gCleLocal); Set(gElemQuand, Now()), Clear(colElem)), "
            "IfError(ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)); Set(gJourCle, gCleLocal), Clear(colJournal)), "
            "IfError(ClearCollect(colHelDet, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)); Set(gHelCle, gCleLocal), Clear(colHelDet))); "
            f'{fiche_maj()}; {RUB}; {INFL_AFF_NEW}; ')


FIN_HIST = 'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))'
CLE_OK = ('; Set(gFicheQuand, Now()); Set(gFicheMod, gLoc.\'Modifié\'); '
          'Set(gFicheCle, If(gInflCle = gCleLocal && gElemCle = gCleLocal && gJourCle = gCleLocal && '
          'gHelCle = gCleLocal && gProjCle = gCleLocal && gInflLu, gCleLocal, ""))')

# ================================================================== B3 : gBlocs et gPlan seulement si la clé change
BLOCS = 'Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site));'
KB = 'gNav.Pole & "/" & gNav.Site & "/" & CountRows(colBU)'
BLOCS_N = f'If(gBlocsCle <> {KB}, Set(gBlocs, BlocsDe(gNav.Pole, gNav.Site)); Set(gBlocsCle, {KB}));'
PLAN = ("Set(gPlan, With({x: Filter(colPrisme, BU.Value = gNav.Site & \"/\" & gNav.Bloc & \"/\" & gNav.Etage)}, "
        "With({a: First(Sort(Filter(x, Disc_Type.Value = \"ARC-PAR\"), 'Date de l''indice', SortOrder.Descending))}, "
        "If(IsBlank(a), First(Sort(Filter(x, Disc_Type.Value = \"ARC-SER\"), 'Date de l''indice', SortOrder.Descending)), a))));")
KP = f'{K} & CountRows(colPrisme)'
PLAN_N = f'If(gPlanCle <> {KP}, {PLAN} Set(gPlanCle, {KP}));'


# ================================================================== écrans
def _local(y):
    # A1, A3, A5, B2, B4 : la chaîne de lecture (OnVisible, loc_btnExtra, loc_btnVoir)
    ancien, nouveau = extra_ancien(), extra_nouveau()
    y = rep(y, ancien, nouveau, 3)
    y = rep(y, FIN_HIST + '; Set(gCharge, "")', FIN_HIST + CLE_OK + '; Set(gCharge, "")', 2)    # btnExtra, btnVoir
    # A1 : OnVisible, rien à relire si la fiche de ce local est en mémoire depuis moins de 10 min
    sp = _spans(y)
    a, b = sp[('Scr_Local', 'OnVisible')]
    ov = y[a:b]
    assert ov.count(nouveau) == 1 and ov.count(FIN_HIST + '); Set(gCharge, "")') == 1
    cond = (f'If(gFicheCle = CleLocal(gNav) && gInflCle = CleLocal(gNav) && DateDiff(gFicheQuand, Now(), TimeUnit.Minutes) < {TTL} '
            f"&& CountRows(colFiche) = {NCEL} && LookUp(colLocaux, Title = CleLocal(gNav), 'Modifié') = gFicheMod, "
            + DEBUT + f'UpdateIf(colFiche, true, {{e: v}}); {REMISE}, ')
    ov = ov.replace(nouveau, cond + nouveau)
    ov = ov.replace(FIN_HIST + '); Set(gCharge, "")', FIN_HIST + CLE_OK + ')); Set(gCharge, "")')
    y = y[:a] + ov + y[b:]
    # A1 : un étage relu (cache expiré, Actualiser) invalide la fiche en mémoire ; B1 : gEtageVu posé aussi étage en cache
    y = rep(y, 'Set(gChargeEtage, false); Set(gEtageVu, k)', 'Set(gChargeEtage, false); Set(gEtageVu, k); Set(gFicheCle, "")', 3)
    y = rep(y, 'Set(gEtageVu, k); Set(gFicheCle, "")))', f'Set(gEtageVu, k); Set(gFicheCle, "")), If(gEtageVu <> {K}, Set(gEtageVu, {K})))', 2)
    # I1 : « Actualiser » (loc_btnCharger) remet gLoc à jour, puis reconstruit la fiche par le chemin lent (gFicheCle déjà vidé)
    y = rep_prop(y, 'loc_btnCharger', 'OnSelect', 'Set(gEtageVu, k); Set(gFicheCle, "")); Set(gCharge, "")',
                 'Set(gEtageVu, k); Set(gFicheCle, ""); Set(gLoc, LookUp(colLocaux, Title = gCleLocal))); Set(gCharge, ""); Select(loc_btnExtra)')
    # B3
    y = rep(y, BLOCS, BLOCS_N, 2)
    y = rep(y, PLAN, PLAN_N, 2)
    # B1 + NumLoc : la liste de gauche ne dépend plus de gNav
    y = rep_prop(y, 'loc_galListe', 'Items', f'SortByColumns(Filter(colLocaux, StartsWith(Title, {K})), "Title")',
                 'AddColumns(SortByColumns(Filter(colLocaux, StartsWith(Title, gEtageVu)), "Title"), NumLoc, Last(Split(Title, "/")).Value)')
    y = rep_prop(y, 'loc_lblListeT', 'Text', f'Filter(colLocaux, StartsWith(Title, {K}))', 'Filter(colLocaux, StartsWith(Title, gEtageVu))')
    num = 'Last(Split(ThisItem.Title, "/")).Value'
    for c, p in (('loc_lblLNum', 'Text'), ('loc_btnL', 'OnSelect'), ('loc_btnL', 'AccessibleLabel')):
        y = rep_prop(y, c, p, num, 'ThisItem.NumLoc')
    # B2 : libellés sur gLoc
    y = rep_prop(y, 'loc_lblTitre', 'Text', 'LookUp(colLocaux, Title = gCleLocal)', 'gLoc')
    y = rep_prop(y, 'loc_lblSousT', 'Text', 'LookUp(colLocaux, Title = gCleLocal)', 'gLoc', 3)
    # A3 + colRub : titres de rubrique
    rem = 'CountIf(colFiche, rub = ThisItem.rub && typ <> "titre" && !IsBlank(If(locEdit, e, v)))'
    tot = 'CountIf(colFiche, rub = ThisItem.rub && typ <> "titre")'
    q = 'LookUp(colRub, rub = ThisItem.rub)'
    rem_n = 'If(locEdit, CountIf(colFiche, rub = ThisItem.rub && typ <> "titre" && !IsBlank(e)), q.nv)'
    y = rep_prop(y, 'loc_lblVal', 'Text', f'If(ThisItem.typ = "titre", {rem} & " / " & {tot},',
                 f'If(ThisItem.typ = "titre", With({{q: {q}}}, {rem_n} & " / " & q.nt),')
    y = rep_prop(y, 'loc_lblVal', 'Color', f'If(ThisItem.typ = "titre", If({rem} = {tot}, gPal.AccentTexte, gPal.Encre2),',
                 f'If(ThisItem.typ = "titre", If(With({{q: {q}}}, {rem_n} = q.nt), gPal.AccentTexte, gPal.Encre2),')
    y = rep_prop(y, 'loc_rectRempli', 'Width', f'(Parent.TemplateWidth - 40) * {rem} / Max({tot}, 1)',
                 f'If(ThisItem.typ = "titre", With({{q: {q}}}, (Parent.TemplateWidth - 40) * {rem_n} / Max(q.nt, 1)), 0)')
    y = rep_prop(y, 'loc_rectRempli', 'Visible', f'ThisItem.typ = "titre" && {rem} > 0',
                 f'ThisItem.typ = "titre" && With({{q: {q}}}, {rem_n} > 0)')
    # B7
    n = 'CountIf(colFiche, edit && Coalesce(e, "") <> Coalesce(v, ""))'
    y = rep_prop(y, 'loc_lblAction', 'Text', f'If(locEdit, "Relire · " & {n} & If({n} > 1, " changements", " changement"), "Modifier")',
                 f'If(locEdit, With({{n: {n}}}, "Relire · " & n & If(n > 1, " changements", " changement")), "Modifier")')
    return y


INFL_LIRE_CLE = rep(A.INFL_LIRE, "StartsWith(Title, gCleInfl))), Clear(colInfl); ",
                    "StartsWith(Title, gCleInfl))); Set(gInflCle, gCleLocal); Set(gInflQuand, Now()), Clear(colInfl); Set(gInflCle, \"\"); ")


def _influences(y):
    y = rep(y, A.INFL_AFF, INFL_AFF_NEW, 2)                       # B4 (OnVisible, inf_btnVoir)
    ancien = f'UpdateContext({{locEdit: false, locFam: "", locVal: 0}}); {A.INFL_LIRE}; {INFL_AFF_NEW})'
    nouveau = (f'UpdateContext({{locEdit: false, locFam: "", locVal: 0}}); '
               f'If(gInflCle = gCleLocal && gInflLu && DateDiff(gInflQuand, Now(), TimeUnit.Minutes) < {TTL} && !IsEmpty(colInflAff), {REMISE}, '
               f'Set(gCleInfl, CleInfl(gCleLocal)); {INFL_LIRE_CLE}; {INFL_AFF_NEW}))')
    y = rep(y, ancien, nouveau)                                   # A6
    y = rep(y, 'Clear(colJournalAttente); Set(gMsg, "Journal écrit."), ', 'Clear(colJournalAttente); Set(gFicheCle, ""); Set(gMsg, "Journal écrit."), ')
    # B4 : Prem dans les lignes
    y = rep_prop(y, 'inf_rectLSep', 'Fill', PREM, 'ThisItem.Prem')
    y = rep_prop(y, 'inf_lblDom', 'Visible', PREM, 'ThisItem.Prem')
    # B7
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


EL_REF_OLD = ("If(!gElRefLu, IfError(ClearCollect(colGar, 'BIM-Garanties'); ClearCollect(colEnt, 'BIM-Entretien'); ClearCollect(colElSheet, 'BIM-DataSheet'); "
              "ClearCollect(colElTypes, 'HEL-Element-Type'); ClearCollect(colElFich, 'HEL-ELEMENT-FILES'); Set(gElRefLu, true), "
              "Set(gMsg, \"Garanties, entretien, types ou fichiers des éléments non lus : \" & FirstError.Message))); "
              "If(!gElCodesLu, IfError(ClearCollect(colElCodes, ForAll('HEL-Element', {Code: 'Numéro du local GMAO'})); Set(gElCodesLu, true), Clear(colElCodes); false))")
EL_REF_NEW = ("If(!gElRefLu || !gElCodesLu, Set(gElE1, \"\"); Set(gElE2, \"\"); Set(gElE3, \"\"); Set(gElE4, \"\"); Set(gElE5, \"\"); "
              "Concurrent(If(!gElRefLu, IfError(ClearCollect(colGar, 'BIM-Garanties'); true, Set(gElE1, FirstError.Message))), "
              "If(!gElRefLu, IfError(ClearCollect(colEnt, 'BIM-Entretien'); true, Set(gElE2, FirstError.Message))), "
              "If(!gElRefLu, IfError(ClearCollect(colElSheet, 'BIM-DataSheet'); true, Set(gElE3, FirstError.Message))), "
              "If(!gElRefLu, IfError(ClearCollect(colElTypes, 'HEL-Element-Type'); true, Set(gElE4, FirstError.Message))), "
              "If(!gElRefLu, IfError(ClearCollect(colElFich, 'HEL-ELEMENT-FILES'); true, Set(gElE5, FirstError.Message))), "
              "If(!gElCodesLu, IfError(ClearCollect(colElCodes, ForAll('HEL-Element', {Code: 'Numéro du local GMAO'})); Set(gElCodesLu, true), Clear(colElCodes); false))); "
              "If(!gElRefLu, With({e: Coalesce(gElE1, gElE2, gElE3, gElE4, gElE5)}, If(IsBlank(e), Set(gElRefLu, true), "
              "Set(gMsg, \"Garanties, entretien, types ou fichiers des éléments non lus : \" & e)))))")
EL_LIRE = ("IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); true, Clear(colElem); "
           "Set(gMsg, \"HEL-Element n'a pas pu être lu : \" & FirstError.Message))")
EL_LIRE_CLE = rep(EL_LIRE, "'Numéro du local GMAO' = gCleLocal)); true, Clear(colElem); ",
                  "'Numéro du local GMAO' = gCleLocal)); Set(gElemCle, gCleLocal); Set(gElemQuand, Now()); true, Clear(colElem); Set(gElemCle, \"\"); ")


def _elements(y):
    y = rep(y, EL_REF_OLD, EL_REF_NEW, 2)                                     # A5 (OnVisible, ele_lblVoisin)
    y = rep_prop(y, 'ele_lblVoisin', 'OnSelect', EL_LIRE, EL_LIRE_CLE)          # D2 : le voisin lu pose sa clé
    sp = _spans(y)
    a, b = sp[('Scr_Elements', 'OnVisible')]
    ov = y[a:b]
    assert ov.count(EL_LIRE) == 1
    ov = ov.replace(EL_LIRE, f'If(gElemCle = gCleLocal && DateDiff(gElemQuand, Now(), TimeUnit.Minutes) < {TTL}, true, {EL_LIRE_CLE})')   # A6
    y = y[:a] + ov + y[b:]
    y = rep_prop(y, 'ele_galVoisins', 'Items', f'StartsWith(Code, {K})', 'StartsWith(Code, gEtageVu)')              # B1
    return y


def _etage(y):
    # C1 : une relecture d'étage faite ici invalide aussi la fiche en mémoire (3 copies : OnVisible, eta_btnVoir, eta_btnCharger)
    y = rep(y, 'Set(gChargeEtage, false); Set(gEtageVu, k)', 'Set(gChargeEtage, false); Set(gEtageVu, k); Set(gFicheCle, "")', 3)
    # M2 : la liste suit le nouvel étage dès le début de sa lecture
    y = rep(y, 'Set(gCleEtage, k);', 'Set(gCleEtage, k); Set(gEtageVu, k);', 3)
    y = rep(y, BLOCS, BLOCS_N, 2)
    y = rep(y, PLAN, PLAN_N, 2)
    for ctl, prop in (('eta_galLocaux', 'Items'), ('eta_lblPied', 'Text'), ('eta_lblServS', 'Text'), ('eta_galServices', 'Items')):
        y = rep_prop(y, ctl, prop, f'Filter(colLocaux, StartsWith(Title, {K})', 'Filter(colLocaux, StartsWith(Title, gEtageVu)')
    for ctl, prop in (('eta_lblLu', 'Text'), ('eta_lblListeT', 'Text'), ('eta_lblListeD', 'Text'), ('eta_lblListeD', 'Color'), ('eta_lblPied', 'Text')):
        y = rep_prop(y, ctl, prop, f'LookUp(colEtagesLus, Cle = {K})', 'LookUp(colEtagesLus, Cle = gEtageVu)')
    return y


def _coupe(y):
    return rep(y, BLOCS, BLOCS_N, 2)


def _fiche_infl(y):
    y = rep_prop(y, 'fic_rectSep', 'Fill', PREM, 'ThisItem.Prem')
    return rep_prop(y, 'fic_lblC0', 'Text', PREM, 'ThisItem.Prem')


INVALIDE = 'Set(gFicheCle, ""); Set(gInflCle, ""); '


def _relire(y):
    return rep(y, 'Set(gRail, false); Set(gMsg, ""); UpdateContext({locEcrit: false, locConflit: false, locLu: false})',
               'Set(gRail, false); Set(gMsg, ""); ' + INVALIDE + 'UpdateContext({locEcrit: false, locConflit: false, locLu: false})')


def _utilisation(y):
    y = rep(y, 'Set(gRail, false); Set(gMsg, ""); Clear(colRes);', 'Set(gRail, false); Set(gMsg, ""); ' + INVALIDE + 'Clear(colRes);')
    return rep_prop(y, 'uti_ddTous', 'Items', 'StartsWith(Title, gNav.Site & "/")', 'StartsWith(Title, Left(gEtageVu, Find("/", gEtageVu)))')


TRAITE = {'Scr_Local': _local, 'Scr_Influences': _influences, 'Scr_Elements': _elements, 'Scr_Etage': _etage, 'Scr_Coupe': _coupe,
          'Scr_FicheInfl': _fiche_infl, 'Scr_Relire': _relire, 'Scr_Utilisation': _utilisation}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    return f(yaml_txt) if f else yaml_txt


NOUVEAUX = ('gFicheCle', 'gFicheQuand', 'gInflCle', 'gInflQuand', 'gElemCle', 'gElemQuand', 'gJourCle', 'gHelCle', 'gLoc',
            'gBlocsCle', 'gPlanCle', 'gFicheMod', 'gProjCle', 'colFamRef', 'gFamRefN', 'gOpts', 'colRub', 'NumLoc', 'Prem', 'gElE1')


def formules(en_txt):
    for nom in NOUVEAUX:
        assert not re.search(rf'\b{nom}\b', en_txt), f'nom déjà pris dans App.Formulas : {nom}'
    return en_txt
