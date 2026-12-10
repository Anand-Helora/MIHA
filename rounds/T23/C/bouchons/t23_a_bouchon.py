"""T23, équipe C : BOUCHON de la couche A (calcul « Locaux »), pour éprouver la chaîne d'intégration tant que
rounds/T23/A/t23_a.py n'est pas livré. Ce n'est PAS la couche de A : il ne reprend du contrat de A
(rounds/T23/A/CONTRAT.md, version 1) que ce dont le bouchon d'écran de B a besoin, avec les mêmes noms. Il ne pose
pas de variable de navigation : celle du contrat, « gLoc », existe déjà dans v10 (Scr_Local la pose 4 fois sur
l'enregistrement HEL-ISE du local ouvert, Scr_Relire lit gLoc.Project_Info) : même nom, autre type, refus de Studio ;
C demande gLocNav (DEMANDES.md).

Expose comme la couche de A :
  formules(en) -> en   ajoute la section « T23 bouchon A » à App.Formulas (syntaxe en-US) ;
  CONTRAT              noms publiés (dict nom -> champs) ;
  ESSAI                comment l'essai de C appelle la couche et lit ses résultats (voir rounds/T23/C/DEMANDES.md).
Rien n'est écrit en dur : aucun total, aucune date ; tout vient de la lecture de « Helora - Business Units »."""
import re

# Noms affichés des colonnes lues (Power Apps lit les colonnes SharePoint par leur nom affiché).
# Les 5 premiers MIHA_* et « Locaux RF » viennent de rounds/T23/CONSIGNE.md ; « Totaux calculés le » de
# docs/T12_journal_sharepoint.md ; les 6 colonnes de risque reprennent les noms annoncés par A (CONTRAT.md §1), qui ne
# figurent dans aucun relevé du dépôt : à relever dans Studio après actualisation de la source (PROPOSITION_v3.md §4).
COLONNES = {
    'Title': 'Title', 'field_1': 'Pôle', 'field_2': 'Site', 'field_3': 'Bloc', 'field_4': 'Etage',
    'MIHA_NbLocaux': "'Locaux existants'", 'MIHA_M2': "'Surface renseignée (m²)'", 'MIHA_NbSurface': "'Locaux avec surface'",
    'MIHA_ChampsRenseignes': "'Champs renseignés'", 'MIHA_ChampsApplicables': "'Champs applicables'",
    'MIHA_AmianteOui': "'Amiante Oui'", 'MIHA_AmianteRenseigne': "'Amiante renseigné'",
    'MIHA_DangereuxOui': "'Produits dangereux Oui'", 'MIHA_DangereuxRenseigne': "'Produits dangereux renseigné'",
    'MIHA_RXOui': "'RX Oui'", 'MIHA_RXRenseigne': "'RX renseigné'", 'MIHA_RF': "'Locaux RF'", 'MIHA_CalculeLe': "'Totaux calculés le'",
}
SOURCE = "'Helora - Business Units'"
# champ de l'enregistrement en mémoire <- colonne interne
CHAMPS = [('N', 'MIHA_NbLocaux'), ('M2', 'MIHA_M2'), ('NSurf', 'MIHA_NbSurface'), ('CR', 'MIHA_ChampsRenseignes'),
          ('CA', 'MIHA_ChampsApplicables'), ('AmO', 'MIHA_AmianteOui'), ('AmR', 'MIHA_AmianteRenseigne'),
          ('PdO', 'MIHA_DangereuxOui'), ('PdR', 'MIHA_DangereuxRenseigne'), ('RxO', 'MIHA_RXOui'), ('RxR', 'MIHA_RXRenseigne'),
          ('RF', 'MIHA_RF')]

CONTRAT = {
    'LocCharger': [], 'LocNb': [], 'LocCalcEtat': [], 'LocCalcTexte': [], 'LocCalcAlerte': [], 'LocStatut': [],
    'gLocEtat': [], 'gLocErreur': [], 'gLocLu': [],
    'gLocGroupe': ['N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF', 'NonCalc', 'CalcMin', 'CalcMax',
                   'NbSitesAvec', 'NbEtages', 'MsLecture', 'MsCalcul'],
    'colLocSite': ['Pole', 'Site', 'SiteId', 'NbEtages', 'N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF', 'NbBlocsAvec'],
    'colLocBloc': ['Pole', 'Site', 'SiteId', 'Bloc', 'N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF', 'NbEtages'],
    'colLocBU': [],
}

ESSAI = {
    'source': SOURCE,
    'charger': 'LocCharger()',
    'etat': 'gLocEtat', 'etat_lecture': 'lecture', 'etat_pret': 'pret', 'etat_erreur': 'erreur',
    'erreur': 'gLocErreur',
    'groupe': 'gLocGroupe', 'sites': 'colLocSite', 'blocs': 'colLocBloc',
    'cle_pole': 'Pole', 'cle_site': 'Site', 'cle_bloc': 'Bloc',
    'champs': {k: k for k, _ in CHAMPS},
    'non_calc': 'NonCalc',
    'calc_etat': 'LocCalcEtat()', 'calc_ok': 'ok', 'calc_jamais': 'jamais', 'calc_manque': 'manque', 'calc_ecart': 'ecart',
    'calc_texte': 'LocCalcTexte()', 'calc_alerte': 'LocCalcAlerte()', 'statut': 'LocStatut()',
    'limite': 'ProjLimiteLignes',
}


def _lecture():
    cols = ', '.join(COLONNES.values())
    rec = ', '.join(f'{k}: b.{COLONNES[c]}' for k, c in CHAMPS)
    return (f"ClearCollect(colLocSrc, ShowColumns({SOURCE}, {cols}))",
            f"ClearCollect(colLocBU, ForAll(colLocSrc As b, {{Cle: b.Title, Pole: b.Pôle, Site: b.Site, Bloc: b.Bloc, Etage: b.Etage, "
            f"Le: b.{COLONNES['MIHA_CalculeLe']}, {rec}}}))")


def _sommes(g):
    return ', '.join(f'{k}: Sum({g}, {k})' for k, _ in CHAMPS)


def formules(en):
    noms = ['LocRelireMinutes', 'LocFraicheurHeures', 'LocEcartMinutes', 'LocNb', 'LocCalcEtat', 'LocCalcTexte', 'LocCalcAlerte',
            'LocStatut', 'LocCharger', 'colLocSrc', 'colLocBU', 'colLocBloc', 'colLocSite', 'gLocGroupe', 'gLocEtat', 'gLocErreur',
            'gLocLu', 'gLocNav', 'gLocT0', 'gLocT1']
    for n in noms:
        assert not re.search(rf'\b{n}\b', en), f'bouchon A : nom déjà pris dans App.Formulas : {n}'
    lire, bu = _lecture()
    date = lambda d: f'Text({d}, "dd/mm/yyyy") & " à " & Text({d}, "hh:mm")'  # noqa: E731
    L = [
        '//=========== T23 BOUCHON A (équipe C, rounds/T23/C/bouchons/t23_a_bouchon.py) : à remplacer par rounds/T23/A/t23_a.py ===========',
        '// Relecture à l\'ouverture si la dernière lecture a plus de LocRelireMinutes (règle T14) ; fraîcheur : écart toléré après minuit.',
        'LocRelireMinutes = 10;',
        'LocFraicheurHeures = 26;',
        'LocEcartMinutes = 60;',
        'LocNb(x: Number): Text = If(IsBlank(x), "non calculé", Text(x, "#,##0"));',
        'LocCalcEtat(): Text = If(gLocEtat <> "pret", "", gLocGroupe.NbEtages = gLocGroupe.NonCalc, "jamais", '
        'DateDiff(gLocGroupe.CalcMax, Now(), TimeUnit.Minutes) > LocFraicheurHeures * 60, "manque", '
        'DateDiff(gLocGroupe.CalcMin, gLocGroupe.CalcMax, TimeUnit.Minutes) > LocEcartMinutes, "ecart", "ok");',
        f'LocCalcTexte(): Text = If(IsBlank(gLocGroupe.CalcMax), "Totaux jamais calculés", "Totaux calculés le " & {date("gLocGroupe.CalcMax")});',
        'LocCalcAlerte(): Text = Switch(LocCalcEtat(), '
        '"jamais", "Aucune ligne des Business Units ne porte de date de calcul : le flux de nuit n\'a encore rien écrit. Aucun total affiché.", '
        f'"manque", "Le calcul de la nuit n\'a pas eu lieu : chiffres du " & {date("gLocGroupe.CalcMax")} & ".", '
        f'"ecart", "Étages calculés à des dates différentes : du " & {date("gLocGroupe.CalcMin")} & " au " & {date("gLocGroupe.CalcMax")} & ".", '
        '"") & If(gLocEtat = "pret" && gLocGroupe.NonCalc > 0 && gLocGroupe.NonCalc < gLocGroupe.NbEtages, " " & gLocGroupe.NonCalc & " étage" & '
        'If(gLocGroupe.NonCalc > 1, "s", "") & " sans date de calcul.", "");',
        'LocStatut(): Text = Switch(gLocEtat, "lecture", "Lecture des totaux des Business Units…", '
        '"erreur", "Les Business Units n\'ont pas pu être lues : " & gLocErreur & " Aucun total affiché.", '
        '"pret", LocCalcTexte() & If(IsBlank(LocCalcAlerte()), "", " · " & Trim(LocCalcAlerte())), "");',
        'LocCharger(): Void = {Set(gLocEtat, "lecture"); Set(gLocErreur, ""); Set(gCharge, "Lecture des totaux des Business Units…"); '
        'Set(gLocT0, Now()); '
        f'IfError({lire}; true, Clear(colLocSrc); Set(gLocErreur, FirstError.Message); false); '
        'If(IsBlank(gLocErreur) && CountRows(colLocSrc) >= ProjLimiteLignes, Set(gLocErreur, "les Business Units ont renvoyé " & '
        'CountRows(colLocSrc) & " lignes, la limite de lecture de l\'appli : lecture peut-être incomplète.")); '
        'If(IsBlank(gLocErreur), Set(gLocT1, Now()); '
        f'{bu}; '
        'ClearCollect(colLocSite, ForAll(GroupBy(colLocBU, Pole, Site, E) As g, {Pole: g.Pole, Site: g.Site, '
        'SiteId: Coalesce(LookUp(colSites, Pôle.Value = g.Pole && Nom = g.Site && Statut.Value = "Actif", ID), 0), '
        'NbBlocsAvec: 0, NbEtages: CountRows(g.E), ' + _sommes('g.E') + '})); '
        'ClearCollect(colLocBloc, ForAll(GroupBy(colLocBU, Pole, Site, Bloc, E) As g, {Pole: g.Pole, Site: g.Site, Bloc: g.Bloc, '
        'SiteId: LookUp(colLocSite As s, s.Pole = g.Pole && s.Site = g.Site, s.SiteId), NbEtages: CountRows(g.E), ' + _sommes('g.E') + '})); '
        'UpdateIf(colLocSite, true, {NbBlocsAvec: CountIf(colLocBloc As b, b.Pole = Pole && b.Site = Site && b.N > 0)}); '
        'Set(gLocGroupe, {' + _sommes('colLocSite') + ', NbSitesAvec: CountIf(colLocSite, N > 0), NbEtages: CountRows(colLocBU), '
        'NonCalc: CountIf(colLocBU, IsBlank(Le)), CalcMin: Min(colLocBU, Le), CalcMax: Max(colLocBU, Le), '
        'MsLecture: DateDiff(gLocT0, gLocT1, TimeUnit.Milliseconds), MsCalcul: DateDiff(gLocT1, Now(), TimeUnit.Milliseconds)}); '
        'Set(gLocLu, Now()); Set(gLocEtat, "pret"); '
        'Trace("MIHA Locaux : lecture des Business Units", TraceSeverity.Information, {lignes: gLocGroupe.NbEtages, '
        'msLecture: gLocGroupe.MsLecture, msCalcul: gLocGroupe.MsCalcul, calcule: LocCalcEtat()}), '
        'Clear(colLocBU); Clear(colLocBloc); Clear(colLocSite); Set(gLocGroupe, Blank()); Set(gLocEtat, "erreur")); '
        'Clear(colLocSrc); Set(gCharge, "")};',
    ]
    return en + '\n' + '\n'.join(L) + '\n'
