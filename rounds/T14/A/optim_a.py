"""MIHA, T14, table A (performance-optimizer) : chargements, appels réseau, caches, parallélisme.

Post-traitement du YAML produit par tools/miha_t13.py. Chaque remplacement est exact et compté (assert),
pour casser net si le générateur change. Rien de visible ne change : mêmes contrôles, mêmes propriétés visuelles.

  ecran(nom, yaml_txt) -> yaml_txt
  formules(en_txt) -> en_txt      (inchangé : rien à ajouter dans App.Formulas)

Variables de cache introduites (toutes globales) :
  gFicheCle / gFicheQuand   local dont la fiche (colFiche, colInfl, colElem, colJournal, colHelDet, colHist) est en mémoire
  gInflCle / gInflQuand     local dont colInfl a été lu (par Scr_Local ou Scr_Influences)
  gElemCle / gElemQuand     local dont colElem a été lu
  gJourCle, gHelCle         lecture du journal / de Heloise réussie pour ce local
  gLocEtageSig              signature (étage + heure de lecture) de colLocEtage, liste triée des locaux de l'étage
  gLoc                      enregistrement colLocaux du local ouvert
  gElE1 … gElE5             message d'erreur de chaque lecture de référentiel des éléments (lectures parallèles)
Invalidation (fraîcheur après écriture) : Scr_Relire.OnVisible et Scr_Utilisation.OnVisible vident gFicheCle, gInflCle,
gLocEtageSig ; le rechargement d'un étage vide gFicheCle ; « Réécrire le journal » (influences) vide gFicheCle.
"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
import a_t13 as A

TTL = 10  # minutes, comme le cache d'étage existant
CLE = 'gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"'


def rep(txt, ancien, nouveau, n=1):
    c = txt.count(ancien)
    assert c == n, f'{c} occurrence(s) au lieu de {n} : {ancien[:90]!r}'
    return txt.replace(ancien, nouveau)


# ------------------------------------------------------------------ influences : familles précalculées une fois par session
FAM_PREP = ("If(gInflLu && IsEmpty(colRefFam), ClearCollect(colRefFam, ForAll(Distinct(colRefInfl, CodeFamille) As f, "
            "With({fam: Filter(colRefInfl, CodeFamille = f.Value)}, With({p: First(fam)}, "
            "{Fam: f.Value, Lib: p.'LibelléFamille', Dom: p.Domaine, ODom: Min(Filter(colRefInfl, Domaine = p.Domaine), Value(OrdreAffichage)), "
            "OFam: Min(fam, Value(OrdreAffichage)), NbVal: CountRows(fam)})))))")
INFL_AFF2 = ("ClearCollect(colInflAff, ForAll(colRefFam As p, "
             "With({i: LookUp(colInfl, CodeInfluence = p.Fam && Local.Value = gCleLocal)}, "
             "With({r: If(IsBlank(i), Blank(), LookUp(colRefInfl, ID = i.InfluenceSelectionnee.Id))}, "
             "{Fam: p.Fam, Lib: p.Lib, Dom: p.Dom, ODom: p.ODom, OFam: p.OFam, NbVal: p.NbVal, "
             "LigneID: Coalesce(i.ID, 0), RefID: Coalesce(r.ID, 0), "
             "Code: r.CodeComplet, Val: r.'LibelléCourt', Normal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\", Saisi: !IsBlank(r), "
             "eRef: Coalesce(r.ID, 0), eCode: r.CodeComplet, eVal: r.'LibelléCourt', eNormal: IsBlank(r) || r.EstValeurNormale.Value = \"Oui\"}))))")
INFL_AFF_NEW = f'{FAM_PREP}; {INFL_AFF2}'
REMISE = 'UpdateIf(colInflAff, true, {eRef: RefID, eCode: Code, eVal: Val, eNormal: Normal})'


# ------------------------------------------------------------------ fiche : mise à jour en place des 39 cellules
def fiche_maj():
    """Si colFiche a déjà ses 39 cellules (structure fixe), on ne remplace que v et e : pas de reconstruction de la galerie,
    pas de Choices(). Sinon, construction d'origine (première visite)."""
    cas = []
    for c, rk, rt, champs in A.RUBRIQUES:
        for k, lib, typ, src, edit, col, u in champs:
            cas.append(f'"{k}", {A._lire(src, col)}')
    upd = ('With({l: gLoc, pr: gProjet}, UpdateIf(colFiche, typ <> "titre" && typ <> "vide", {v: Switch(k, ' + ', '.join(cas) + ')})); '
           'UpdateIf(colFiche, true, {e: v})')
    return f'If(CountRows(colFiche) = {A.NLIG * A.NCOL}, {upd}, {A.fiche_fx()})'


LOC_ETAGE = (f'With({{s: {CLE} & "|" & Text(LookUp(colEtagesLus, Cle = {CLE}).Quand, "yyyymmddhhmmss")}}, '
             f'If(gLocEtageSig <> s, ClearCollect(colLocEtage, SortByColumns(Filter(colLocaux, StartsWith(Title, {CLE})), "Title")); '
             'Set(gLocEtageSig, s)))')


def extra_ancien():
    """Texte exact de la lecture « fiche » de T13 (loc_btnExtra sans l'encadrement gCharge)."""
    t = ("Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLocalID, LookUp(colLocaux, Title = gCleLocal, ID)); "
         "Set(gProjetID, LookUp(colLocaux, Title = gCleLocal).Project_Info.Id); "
         "Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ID = gProjetID))); "
         "Concurrent(If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))), "
         "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))), Clear(colInfl)), "
         "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)), Clear(colElem)), "
         "IfError(ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)), Clear(colJournal)), "
         "IfError(ClearCollect(colHelDet, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)), Clear(colHelDet))); "
         f'{A.fiche_fx()}; {A.INFL_AFF}; ')
    return t  # suivi de hist (ClearCollect(colHist, …)), inchangé


def extra_nouveau():
    """Même lecture, plus rapide : projet lu en parallèle avec le reste, clés de cache posées seulement si la lecture a réussi,
    fiche mise à jour en place, familles RGIE précalculées, liste de l'étage triée une fois par étage."""
    return ('Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLoc, LookUp(colLocaux, Title = gCleLocal)); '
            'Set(gLocalID, gLoc.ID); Set(gProjetID, gLoc.Project_Info.Id); '
            'Set(gFicheCle, ""); Set(gInflCle, ""); Set(gElemCle, ""); Set(gJourCle, ""); Set(gHelCle, ""); '
            "Concurrent(If(!gInflLu, IfError(ClearCollect(colRefInfl, 'REF_Influences_Externes_RGIE_COMPLETE'); Set(gInflLu, true), Set(gMsg, \"Référentiel RGIE non lu.\"))), "
            "Set(gProjet, If(IsBlank(gProjetID), Blank(), LookUp('Liste des projets', ID = gProjetID))), "
            "IfError(ClearCollect(colInfl, Filter('HEL-ISE_Influences_Externes', StartsWith(Title, gCleInfl))); Set(gInflCle, gCleLocal); Set(gInflQuand, Now()), Clear(colInfl)), "
            "IfError(ClearCollect(colElem, Filter('HEL-Element', 'Numéro du local GMAO' = gCleLocal)); Set(gElemCle, gCleLocal); Set(gElemQuand, Now()), Clear(colElem)), "
            "IfError(ClearCollect(colJournal, Filter('MIHA - Journal des locaux', Title = gCleLocal)); Set(gJourCle, gCleLocal), Clear(colJournal)), "
            "IfError(ClearCollect(colHelDet, Filter('Heloise - Room Change Request Details', Room_Number = gCleLocal)); Set(gHelCle, gCleLocal), Clear(colHelDet)), "
            f'{LOC_ETAGE}); '
            f'{fiche_maj()}; {INFL_AFF_NEW}; ')


FIN_HIST = 'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))'
CLE_OK = ('; Set(gFicheQuand, Now()); Set(gFicheCle, If(gInflCle = gCleLocal && gElemCle = gCleLocal && gJourCle = gCleLocal && '
          'gHelCle = gCleLocal && gInflLu, gCleLocal, ""))')


def _local(y):
    ancien, nouveau = extra_ancien(), extra_nouveau()
    # 3 copies : OnVisible, loc_btnExtra (clic dans la liste, Annuler), loc_btnVoir
    y = rep(y, ancien, nouveau, 3)
    y = rep(y, FIN_HIST + '; Set(gCharge, "")', FIN_HIST + CLE_OK + '; Set(gCharge, "")', 2)    # btnExtra, btnVoir
    # OnVisible : cache par local. Si la fiche de ce local a été lue il y a moins de 10 min sans écriture depuis,
    # on ne relit rien (retour d'Influences ou d'Éléments) ; on remet seulement la saisie à zéro, comme avant.
    debut = 'Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLoc, LookUp(colLocaux, Title = gCleLocal)); '
    vis_old = debut + nouveau[len(debut):]
    lignes = y.split('\n')
    i = next(k for k, l in enumerate(lignes) if l.strip() == 'OnVisible: |-')
    ov = lignes[i + 1]
    assert ov.count(vis_old) == 1 and ov.count(FIN_HIST + '); Set(gCharge, "")') == 1
    cond = (f'If(gFicheCle = CleLocal(gNav) && DateDiff(gFicheQuand, Now(), TimeUnit.Minutes) < {TTL} && CountRows(colFiche) = {A.NLIG * A.NCOL}, '
            'Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLoc, LookUp(colLocaux, Title = gCleLocal)); '
            f'UpdateIf(colFiche, true, {{e: v}}); {REMISE}, ')
    ov = ov.replace(vis_old, cond + vis_old)
    ov = ov.replace(FIN_HIST + '); Set(gCharge, "")', FIN_HIST + CLE_OK + ')); Set(gCharge, "")')
    lignes[i + 1] = ov
    y = '\n'.join(lignes)
    # un étage relu (cache de 10 min expiré, ou Actualiser) invalide la fiche en mémoire
    y = rep(y, 'Set(gChargeEtage, false); Set(gEtageVu, k)', 'Set(gChargeEtage, false); Set(gEtageVu, k); Set(gFicheCle, "")', 3)
    # contrôles : plus de LookUp/Filter sur colLocaux (jusqu'à 3 000 lignes) à chaque changement de gNav
    y = rep(y, "=gNav.Local & \" · \" & Coalesce(LookUp(colLocaux, Title = gCleLocal).'Nom local', \"sans nom\")",
            "=gNav.Local & \" · \" & Coalesce(gLoc.'Nom local', \"sans nom\")")
    lt = [l for l in y.split('\n') if l.strip().startswith('=gCleLocal & " · " & Coalesce(LookUp(colLocaux, Title = gCleLocal).Service')]
    assert len(lt) == 1 and lt[0].count('LookUp(colLocaux, Title = gCleLocal)') == 3
    y = y.replace(lt[0], lt[0].replace('LookUp(colLocaux, Title = gCleLocal)', 'gLoc'))
    y = rep(y, f'=CountRows(Filter(colLocaux, StartsWith(Title, {CLE}))) & " locaux à l\'étage"', '=CountRows(colLocEtage) & " locaux à l\'étage"')
    y = rep(y, f'=SortByColumns(Filter(colLocaux, StartsWith(Title, {CLE})), "Title")', '=colLocEtage')
    return y


INFL_LIRE_CLE = rep(A.INFL_LIRE, "StartsWith(Title, gCleInfl))), Clear(colInfl); ",
                    "StartsWith(Title, gCleInfl))); Set(gInflCle, gCleLocal); Set(gInflQuand, Now()), Clear(colInfl); Set(gInflCle, \"\"); ")


def _influences(y):
    # familles précalculées (OnVisible et inf_btnVoir)
    y = rep(y, A.INFL_AFF, INFL_AFF_NEW, 2)
    # OnVisible : si Scr_Local vient de lire les influences de ce local, ne pas les relire ni recalculer colInflAff
    ancien = f'UpdateContext({{locEdit: false, locFam: "", locVal: 0}}); {A.INFL_LIRE}; {INFL_AFF_NEW})'
    nouveau = (f'UpdateContext({{locEdit: false, locFam: "", locVal: 0}}); '
               f'If(gInflCle = gCleLocal && gInflLu && DateDiff(gInflQuand, Now(), TimeUnit.Minutes) < {TTL} && !IsEmpty(colInflAff), {REMISE}, '
               f'Set(gCleInfl, CleInfl(gCleLocal)); {INFL_LIRE_CLE}; {INFL_AFF_NEW}))')
    y = rep(y, ancien, nouveau)
    # le journal réécrit ici doit apparaître dans l'historique de la fiche
    y = rep(y, 'Clear(colJournalAttente); Set(gMsg, "Journal écrit."), ', 'Clear(colJournalAttente); Set(gFicheCle, ""); Set(gMsg, "Journal écrit."), ')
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
    y = rep(y, EL_REF_OLD, EL_REF_NEW, 2)   # OnVisible et ele_lblVoisin (local voisin)
    # ele_lblVoisin relit colElem pour un autre local : la clé de cache n'est plus valable
    y = rep(y, 'Set(gNav, Patch(gNav, {Local: Last(Split(ThisItem.Code, "/")).Value})); Set(gCleLocal, CleLocal(gNav));',
            'Set(gNav, Patch(gNav, {Local: Last(Split(ThisItem.Code, "/")).Value})); Set(gElemCle, ""); Set(gCleLocal, CleLocal(gNav));')
    # colElem vient d'être lu par Scr_Local pour ce local : on ne le relit pas
    lignes = y.split('\n')
    i = next(k for k, l in enumerate(lignes) if l.strip() == 'OnVisible: |-')
    assert lignes[i + 1].count(EL_LIRE) == 1
    lignes[i + 1] = lignes[i + 1].replace(EL_LIRE, f'If(gElemCle = gCleLocal && DateDiff(gElemQuand, Now(), TimeUnit.Minutes) < {TTL}, true, '
                                                   f'{EL_LIRE_CLE})')
    return '\n'.join(lignes)


INVALIDE = 'Set(gFicheCle, ""); Set(gInflCle, ""); Set(gLocEtageSig, ""); '


def _relire(y):
    return rep(y, 'Set(gRail, false); Set(gMsg, ""); UpdateContext({locEcrit: false, locConflit: false, locLu: false})',
               'Set(gRail, false); Set(gMsg, ""); ' + INVALIDE + 'UpdateContext({locEcrit: false, locConflit: false, locLu: false})')


def _utilisation(y):
    return rep(y, 'Set(gRail, false); Set(gMsg, ""); Clear(colRes);', 'Set(gRail, false); Set(gMsg, ""); ' + INVALIDE + 'Clear(colRes);')


TRAITE = {'Scr_Local': _local, 'Scr_Influences': _influences, 'Scr_Elements': _elements, 'Scr_Relire': _relire,
          'Scr_Utilisation': _utilisation}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    return f(yaml_txt) if f else yaml_txt


def formules(en_txt):
    return en_txt
