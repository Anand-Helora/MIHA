"""MIHA, T21, table A : module Projets, lot 2 « Pilotage, vue projet, mise à jour, export ».

Appliqué après rounds/T20/F/t20.py (chaîne de tools/miha_t20.py), avant le module de la table B. Expose :
  formules(en) -> en          couche de données et de calcul du module (contrat commun de rounds/T21/CONSIGNE.md) : types TProj et
                              TProjs, tables fixes (hôpitaux, phases, statuts, natures, points d'attention), fonctions de calcul (R1 à R6,
                              points d'attention A à D, couverture n/N, vide différent de 0 €), lectures (ProjetsCharger, ProjOuvrir,
                              ProjExportLire) ; icônes ajoutées à IcoTab. Rien de financier n'est écrit en dur : tout se calcule sur les listes.
  ecran(nom, yaml) -> yaml    Scr_ProjParam : textes « Utilisé par » et bouton retour (le pilotage lit maintenant les réglages) ;
                              les autres écrans sont rendus inchangés.
  nouveaux() -> [(nom, yaml)] Scr_Projets (remplace l'accueil du lot 1) : Pilotage par hôpital, liste des projets d'une portée,
                              vue projet (Journal, Justificatifs, Dates et suivi), mise à jour (encodeur), dépôt de justificatif et
                              export (honnêtes : aucun flux n'existe), états lecture, erreur, lecture seule.
  barre_vues(P, active)       barre « Pilotage · Atlas · Planning · File de travail » dessinée à l'identique sur chaque écran du module
                              (fonction partagée avec la table B).
Écritures (seulement ici, seulement dans Scr_Projets) : Patch de « Liste des projets » (champs mis à jour) et une ligne de
« Journal des modifications des projets » par champ changé, même « Mise à jour » aaaammjj-hhmmss-nnn, après relecture de
« Modifié » (conflit), sous IfError, si DataSourceInfo donne le droit de modifier la liste et de créer dans le journal.
Syntaxe en-US (T.to_fr convertit)."""
import importlib.util
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, fx_str  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T20 = _charge('t20_lu_par_t21a', '/home/claude/norah/rounds/T20/F/t20.py')
NB = ' '

# ====================================================================== noms SharePoint (un seul endroit ; noms affichés, comme Power Apps)
# Relevé de l'arbitre (rounds/T21/CONSIGNE.md, 9/12 23 h 20). « Date de l’événement » : apostrophe typographique relevée ; si Studio
# souligne le nom, remplacer SP['j_dateevt'] par "'Date de l''événement'" (apostrophe droite doublée) et régénérer.
SP = {
    'LP': "'Liste des projets'", 'LJ': "'Journal des modifications des projets'", 'BX': "'Exports MIHA'", 'LE': "'Journal des exports'",
    'p_fm': 'NumFM', 'p_int': 'Description', 'p_statut': 'Statut', 'p_site': 'Site', 'p_debut': "'Début'", 'p_fin': 'Fin',
    'p_budget': "'Budget TVAC'", 'p_estim': "'Estimation revue TVAC'", 'p_engage': "'Engagé réel TVAC'", 'p_facture': "'Facturé TVAC'",
    'p_suivi': "'Suivi budgétaire au'", 'p_source': "'Source du suivi'", 'p_nature': "'Nature de ligne'", 'p_modif': "'Modifié'",
    'p_modifpar': "'Modifié par'",
    'j_datefichier': "'Date du fichier de contrôle budgétaire'", 'j_dateevt': "'Date de l’événement'", 'j_champ': "'Champ modifié'",
    'j_avant': "'Ancienne valeur'", 'j_apres': "'Nouvelle valeur'", 'j_fichier': "'Fichier de contrôle budgétaire'",
    'j_fictif': "'Donnée fictive'", 'j_maj': "'Mise à jour'", 'cree': "'Créé'", 'creepar': "'Créé par'",
    'x_nom': "'{FilenameWithExtension}'", 'x_lien': "'{Link}'", 'x_dossier': "'{IsFolder}'", 'x_type': "'Type de fichier'",
    'x_maj': "'Mise à jour'", 'x_date': "'Date du document'",
    'e_etape': "'Étape'", 'e_controle': "'Contrôle'", 'e_par': "'Lancé par'", 'e_email': "'Adresse du lanceur'", 'e_nb': "'Projets exportés'",
    'e_suivi': "'Suivi budgétaire au'",
}


def R(modele, **kw):
    """Remplace les jetons ‹nom› par les noms SharePoint (SP) ou par kw."""
    d = dict(SP, **kw)
    out = re.sub(r'‹([a-zA-Z_0-9]+)›', lambda m: d[m.group(1)], modele)
    assert '‹' not in out, out[:120]
    return out


# ====================================================================== tables fixes (référentiel, aucune donnée financière)
# Hôpitaux : noms de rounds/T18/C/gen_classeur.py (SITES), villes de rounds/T17/data/projets_actifs.json, bassins de rounds/T21/CONSIGNE.md.
SITES = [('CHJ', 'Jolimont', 'La Louvière', 'Est'), ('CHL', 'Lobbes', 'Lobbes', 'Est'), ('CHN', 'Nivelles', 'Nivelles', 'Est'),
         ('CHT', 'Tubize', 'Tubize', 'Est'), ('KEN', 'Kennedy', 'Mons', 'Ouest'), ('CON', 'Constantinople', 'Mons', 'Ouest'),
         ('CHW', 'Warquignies', 'Boussu', 'Ouest'), ('LNI', 'Labo de Nimy', 'Nimy', 'Ouest'), ('HEL', 'Groupe HELORA', '', '')]
PHASES = ['Faisabilité', 'Programmation', 'Projet', 'Exécution']          # ordre du cycle = crans 1 à 4 ; Clôturé = 5 (crans pleins)
STATUTS = ['Idée', 'Faisabilité', 'Programmation', 'Projet', 'Exécution', 'Clôturé', 'Annulé', 'Suspendu']   # relevé T17 (colonne Statut)
NATURES = [  # rounds/T18/A/PROPOSITION.md §7, rounds/T18/C/SCHEMA_SHAREPOINT.md §4 (6 valeurs, ordre de la colonne Choix)
    ('Contrôle budgétaire', "report d'un fichier de contrôle, sans décision nouvelle"),
    ('Révision de montant', 'le montant change vraiment : nouvelle estimation, budget revu'),
    ("Correction d'encodage", 'faute de frappe ou mauvaise ligne : jamais comptée comme une évolution'),
    ('Changement de phase', "passage d'une phase à l'autre"),
    ('Dates du projet', 'Début ou Fin saisis ou modifiés'),
    ('Autre', 'à préciser dans le motif'),
]
REGLES = [('A', 'Engagé supérieur au budget'), ('B', 'Estimation revue au-delà du budget'), ('C', 'Donnée à vérifier'),
          ('D', 'En exécution sans aucun montant')]
MONTANTS = [('Budget', 'Budget TVAC', 'p_budget'), ('Estim', 'Estimation revue TVAC', 'p_estim'), ('Engage', 'Engagé réel TVAC', 'p_engage'),
            ('Facture', 'Facturé TVAC', 'p_facture')]
COURT = {'Budget': 'Budget TVAC', 'Estim': 'Estimation revue', 'Engage': 'Engagé', 'Facture': 'Facturé'}
ICONES = [  # ajoutées à IcoTab (un seul tracé, trait 1,5) ; exporter : tools/design.py
    ('exporter', 'M12 15V4M8 8l4-4 4 4M5 14v6h14v-6'),
    ('trombone', 'M8.5 12.5l6-6a2.8 2.8 0 0 1 4 4L10 19a4.6 4.6 0 0 1-6.5-6.5L11 5'),
    ('journal', 'M6 3h12v18H6zM9 8h6M9 12h6M9 16h4'),
    ('calendrier', 'M4 6h16v14H4zM4 10h16M8 4v4M16 4v4'),
    ('lien', 'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6'),
    ('fichier', 'M6 3h8l4 4v14H6zM14 3v4h4'),
]


def _tables():
    return [
        'ProjSites = Table(\n  ' + ',\n  '.join('{Ordre: %d, Code: %s, Nom: %s, Ville: %s, Bassin: %s}' % (i + 1, fx_str(c), fx_str(n), fx_str(v), fx_str(b))
                                                for i, (c, n, v, b) in enumerate(SITES)) + '\n);',
        'ProjPhases = Table(\n  ' + ',\n  '.join('{Rang: %d, Nom: %s}' % (i + 1, fx_str(p)) for i, p in enumerate(PHASES + ['Clôturé'])) + '\n);',
        'ProjStatuts = Table(\n  ' + ',\n  '.join('{Ordre: %d, Value: %s}' % (i + 1, fx_str(s)) for i, s in enumerate(STATUTS)) + '\n);',
        'ProjNatures = Table(\n  ' + ',\n  '.join('{Ordre: %d, Nom: %s, Aide: %s}' % (i + 1, fx_str(n), fx_str(a)) for i, (n, a) in enumerate(NATURES)) + '\n);',
        'ProjRegles = Table(\n  ' + ',\n  '.join('{Lettre: %s, Titre: %s}' % (fx_str(l), fx_str(t)) for l, t in REGLES) + '\n);',
        # lignes du tableau des hôpitaux (ordre fixe de T17 : une ligne ne saute jamais sous le doigt)
        'ProjTableau = Table(\n  ' + ',\n  '.join(
            '{Type: %s, Code: %s, Nom: %s}' % (fx_str(t), fx_str(c), fx_str(n)) for t, c, n in
            [('bassin', 'Est', 'Bassin Est')] + [('site', c, n) for c, n, v, b in SITES if b == 'Est'] + [('bassin', 'Ouest', 'Bassin Ouest')]
            + [('site', c, n) for c, n, v, b in SITES if b == 'Ouest'] + [('site', 'HEL', 'Groupe HELORA'), ('total', '', 'Total HELORA')]) + '\n);',
    ]


# ====================================================================== App.Formulas : fonctions
VAL = 'Switch(champ, "Budget", Budget, "Estim", Estim, "Engage", Engage, "Facture", Facture)'
UDF = [
    # --- types : une ligne de colProj (contrat commun) ; passer un enregistrement de colProj tel quel (sans AddColumns)
    'TProj := Type({ID: Number, Num: Text, FM: Text, Intitule: Text, Phase: Text, Site: Text, Bassin: Text, Budget: Number, Estim: Number, '
    'Engage: Number, Facture: Number, Debut: Date, Fin: Date, SuiviAu: Date, Source: Text, Le: DateTime});',
    'TProjs := Type([TProj]);',
    'ProjLimiteLignes = 500;',
    # --- phases, sites
    'ProjPhaseRang(phase: Text): Number = Coalesce(LookUp(ProjPhases, Nom = phase, Rang), 0);',
    'ProjCrans(phase: Text): Number = Min(4, ProjPhaseRang(phase));',
    'ProjEnCours(phase: Text): Boolean = ProjPhaseRang(phase) >= 1 && ProjPhaseRang(phase) <= 4;',
    'ProjCransTexte(phase: Text): Text = If(ProjCrans(phase) = 0, "Statut " & Coalesce(phase, "vide"), "Phase " & phase & ", " & ProjCrans(phase) & " sur 4");',
    'ProjCransSvg(phase: Text, allume: Text, eteint: Text): Text = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' '
    'width=\'37\' height=\'8\' viewBox=\'0 0 37 8\'>" & Concat(Sequence(4), "<rect x=\'" & (Value - 1) * 10 & "\' y=\'0\' width=\'7\' height=\'8\' fill=\'" & '
    'If(Value <= ProjCrans(phase), allume, eteint) & "\'/>") & "</svg>");',
    'ProjBassin(site: Text): Text = Coalesce(LookUp(ProjSites, Code = site, Bassin), "");',
    'ProjSiteNom(site: Text): Text = Coalesce(LookUp(ProjSites, Code = site, Nom), site);',
    'ProjSiteSous(site: Text): Text = With({s: LookUp(ProjSites, Code = site)}, If(IsBlank(s), site, s.Code & " · " & If(IsBlank(s.Ville), "hors bassin", s.Ville)));',
    'ProjJourDe(d: DateTime): Date = If(IsBlank(d), Blank(), Date(Year(d), Month(d), Day(d)));',
    # --- affichage : vide = « non renseigné », jamais 0 € ; montants entiers en €, espaces insécables
    'ProjEur(v: Number): Text = If(v < 0, "−", "") & Substitute(Text(Round(Abs(v), 0), "#,##0", "en-US"), ",", Char(160)) & Char(160) & "€";',
    'ProjMontant(v: Number): Text = If(IsBlank(v), "non renseigné", ProjEur(v));',
    'ProjCourt(v: Number): Text = If(IsBlank(v), "non renseigné", With({a: Abs(v)}, If(v < 0, "−", "") & If(a >= 1000000, '
    'Substitute(Text(Round(a / 1000000, 2), "0.00", "en-US"), ".", ",") & Char(160) & "M€", a >= 1000, '
    'Substitute(Text(Round(a / 1000, 0), "#,##0", "en-US"), ",", Char(160)) & Char(160) & "k€", Text(Round(a, 0), "0", "en-US") & Char(160) & "€")));',
    'ProjSigne(v: Number): Text = If(IsBlank(v), "non calculable", If(v > 0, "+", "") & ProjCourt(v));',
    'ProjPct(x: Number): Text = If(IsBlank(x), "non calculable", Substitute(Text(Round(x * 100, 1), "0.0", "en-US"), ".", ",") & Char(160) & "%");',
    'ProjPctSeuil(x: Number): Text = If(IsBlank(x), "illisible", NbFr(Round(x * 100, 1)) & Char(160) & "%");',
    'ProjCouv(n: Number, total: Number): Text = n & "/" & total & If(n > 1, " renseignés", " renseigné");',
    'ProjDate(d: Date): Text = If(IsBlank(d), "non renseignée", Text(d, "dd/mm/yyyy"));',
    # --- R1 à R3 (T17 ARBITRAGE §4) : somme des seuls renseignés avec n ; écart et taux sur les projets comparables (deux montants, budget > 0)
    f'ProjNb(t: TProjs, champ: Text): Number = CountIf(t, !IsBlank({VAL}));',
    f'ProjSomme(t: TProjs, champ: Text): Number = With({{r: Filter(t, !IsBlank({VAL}))}}, If(IsEmpty(r), Blank(), Sum(r, {VAL})));',
    f'ProjComp(t: TProjs, champ: Text): TProjs = Filter(t, !IsBlank(Budget) && Budget > 0 && !IsBlank({VAL}));',
    'ProjNbComp(t: TProjs, champ: Text): Number = CountRows(ProjComp(t, champ));',
    f'ProjTaux(t: TProjs, champ: Text): Number = With({{c: ProjComp(t, champ)}}, If(IsEmpty(c), Blank(), Sum(c, {VAL}) / Sum(c, Budget)));',
    'ProjEcart(t: TProjs): Number = With({c: ProjComp(t, "Estim")}, If(IsEmpty(c), Blank(), Sum(c, Estim - Budget)));',
    # --- seuils (« MIHA - Paramètres », colParam) : lus comme Scr_ProjParam les affiche (Value en-US, point décimal) et recoupés par
    #     ParamNombre ; illisible, ambigu (« 10 % » : 0,1 ou 10 ?) ou hors limites = vide : règle « non calculée », jamais une valeur supposée
    'ProjSeuil(cle: Text): Number = With({r: LookUp(colParam, Cle = cle)}, With({v: Trim(r.Valeur)}, With({n: IfError(Value(v, "en-US"), Blank())}, '
    'If(IsBlank(r) || IsBlank(v) || !IsBlank(Find(",", v)) || IsBlank(n) || n < 0 || (r.Typ = "Pourcentage" && n > 1) || ParamNombre(v) <> n, Blank(), n))));',
    'ProjOui(cle: Text): Boolean = LookUp(colParam, Cle = cle, Valeur) = "Oui";',
    'ProjRegleOk(lettre: Text): Boolean = Switch(lettre, "A", !IsBlank(ProjSeuil("Projets.SeuilEngage")), "B", !IsBlank(ProjSeuil("Projets.SeuilEstimation")), '
    '"C", LookUp(colParam, Cle = "Projets.FactureSupEngage", Valeur) in ["Oui", "Non"], "D", true, false);',
    # --- points d'attention A à D (rounds/T18/C/gen_classeur.py, regles) ; Budget à 0 € avec estimation : règle fixe (Anand)
    'ProjRegle(lettre: Text, p: TProj): Boolean = Switch(lettre, '
    '"A", With({s: ProjSeuil("Projets.SeuilEngage")}, !IsBlank(s) && !IsBlank(p.Budget) && !IsBlank(p.Engage) && p.Budget > 0 && p.Engage > p.Budget * (1 + s)), '
    '"B", With({s: ProjSeuil("Projets.SeuilEstimation")}, !IsBlank(s) && !IsBlank(p.Budget) && !IsBlank(p.Estim) && p.Budget > 0 && p.Estim > p.Budget * (1 + s)), '
    '"C", (!IsBlank(p.Budget) && p.Budget = 0 && !IsBlank(p.Estim)) || (ProjOui("Projets.FactureSupEngage") && !IsBlank(p.Engage) && !IsBlank(p.Facture) && p.Facture > p.Engage), '
    '"D", p.Phase = "Exécution" && IsBlank(p.Budget) && IsBlank(p.Estim) && IsBlank(p.Engage) && IsBlank(p.Facture), false);',
    'ProjSignaux(p: TProj): Text = Concat(Filter(ProjRegles, ProjRegle(Lettre, p)), Lettre, " ");',
    'ProjRegleTitre(lettre: Text): Text = Coalesce(LookUp(ProjRegles, Lettre = lettre, Titre), lettre);',
    'ProjRegleTexte(lettre: Text): Text = Switch(lettre, '
    '"A", "engagé > budget + " & ProjPctSeuil(ProjSeuil("Projets.SeuilEngage")) & ", seuil réglable", '
    '"B", "estimation revue > budget + " & ProjPctSeuil(ProjSeuil("Projets.SeuilEstimation")) & ", seuil réglable", '
    '"C", "budget à 0 € avec une estimation" & If(ProjOui("Projets.FactureSupEngage"), ", ou facturé > engagé", ""), '
    '"D", "aucun des quatre montants renseigné", "");',
    'ProjFinDepassee(p: TProj): Boolean = !IsBlank(p.Fin) && p.Fin < Today() && ProjEnCours(p.Phase);',
    'ProjFmProvisoire(fm: Text): Boolean = IsBlank(fm) || StartsWith(fm, "XX");',
    # --- ordre de lecture d'une liste : phase du cycle, budget décroissant, puis budgets vides par n° (une clé numérique, tri déterministe)
    'ProjOrdre(t: TProjs): TProjs = Sort(t, ProjPhaseRang(Phase) * 1000000000000 + If(IsBlank(Budget), 500000000000, 100000000000 - Budget) '
    '+ IfError(Value(Num), 0) / 1000000);',
    'ProjRangDans(t: TProjs, num: Text): Number = LookUp(ForAll(Sequence(CountRows(t)), {i: Value, n: Index(t, Value).Num}), n = num, i);',
    # --- portée, libellés
    'ProjPorteeNom(site: Text, bassin: Text, regle: Text): Text = If(!IsBlank(site), ProjSiteNom(site), !IsBlank(bassin), "Bassin " & bassin, '
    '!IsBlank(regle), regle & " · " & ProjRegleTitre(regle), "Groupe HELORA");',
    # --- saisie de la mise à jour : montant « 1 167 650 » ou « 1167650,50 » ; date jj/mm/aaaa ; « vide » efface ; illisible = vide + erreur
    'ProjLitMontant(s: Text): Number = With({t: Substitute(Substitute(Substitute(Substitute(Trim(s), " ", ""), Char(160), ""), Char(8239), ""), "€", "")}, '
    'If(IsMatch(t, "\\d+([.,]\\d{1,2})?"), Value(Substitute(t, ",", "."), "en-US"), Blank()));',
    'ProjLitDate(s: Text): Date = With({t: Trim(s)}, If(IsMatch(t, "\\d{1,2}/\\d{1,2}/\\d{4}"), With({p: Split(t, "/")}, '
    'With({d: IfError(Date(Value(Index(p, 3).Value), Value(Index(p, 2).Value), Value(Index(p, 1).Value)), Blank())}, '
    'If(!IsBlank(d) && Day(d) = Value(Index(p, 1).Value) && Month(d) = Value(Index(p, 2).Value), d, Blank()))), Blank()));',
    'ProjEtatSaisie(s: Text, typ: Text): Text = With({t: Trim(s)}, If(IsBlank(t), "inchange", Lower(t) = "vide", "vide", '
    'If(typ = "date", !IsBlank(ProjLitDate(t)), !IsBlank(ProjLitMontant(t))), "ok", "illisible"));',
    'ProjBrut(v: Number): Text = If(IsBlank(v), "", Nb(v));',
    'ProjBrutDate(d: Date): Text = If(IsBlank(d), "", Text(d, "yyyy-mm-dd"));',
    'ProjBrutSaisie(s: Text, typ: Text): Text = With({t: Trim(s)}, If(IsBlank(t) || Lower(t) = "vide", "", typ = "date", ProjBrutDate(ProjLitDate(t)), '
    'ProjBrut(ProjLitMontant(t))));',
    # --- valeur du journal (texte brut : « 1167650 », « 2026-12-08 ») -> affichage ; ce qui n'est pas brut s'affiche tel quel
    'ProjValJournal(champ: Text, v: Text): Text = If(IsBlank(v), "vide", champ in ["Budget TVAC", "Estimation revue TVAC", "Engagé réel TVAC", "Facturé TVAC"] '
    '&& IsMatch(v, "-?\\d+(\\.\\d+)?"), ProjEur(Value(v, "en-US")), IsMatch(v, "\\d{4}-\\d{2}-\\d{2}"), Mid(v, 9, 2) & "/" & Mid(v, 6, 2) & "/" & Left(v, 4), v);',
]

# ---------------------------------------------------------------------- lectures (fonctions de comportement)
PREC = R('{ID: s.ID, Num: s.Title, FM: Coalesce(s.‹p_fm›, ""), Intitule: Coalesce(s.‹p_int›, ""), Phase: Coalesce(s.‹p_statut›.Value, ""), '
         'Site: Coalesce(s.‹p_site›.Value, ""), Bassin: ProjBassin(s.‹p_site›.Value), Budget: s.‹p_budget›, Estim: s.‹p_estim›, Engage: s.‹p_engage›, '
         'Facture: s.‹p_facture›, Debut: ProjJourDe(s.‹p_debut›), Fin: ProjJourDe(s.‹p_fin›), SuiviAu: ProjJourDe(s.‹p_suivi›), '
         'Source: Coalesce(s.‹p_source›, ""), Le: s.‹p_modif›}')
JREC = R('{ID: j.ID, ProjetId: j.Projet.Id, Titre: Coalesce(j.Title, ""), Champ: Coalesce(j.‹j_champ›, ""), Avant: Coalesce(j.‹j_avant›, ""), '
         'Apres: Coalesce(j.‹j_apres›, ""), Motif: Coalesce(j.Motif, ""), Nature: Coalesce(j.Nature.Value, ""), MiseAJour: Coalesce(j.‹j_maj›, ""), '
         'Fictif: Coalesce(j.‹j_fictif›, false), DateFichier: ProjJourDe(j.‹j_datefichier›), DateEvt: ProjJourDe(j.‹j_dateevt›), '
         'Fichier: Coalesce(j.‹j_fichier›, ""), Site: Coalesce(j.Site, ""), Le: j.‹cree›, Par: Coalesce(j.‹creepar›.DisplayName, "")}')
XREC = R('{ID: x.ID, ProjetId: x.Projet.Id, Nom: Coalesce(x.‹x_nom›, ""), Titre: Coalesce(x.Title, ""), Lien: Coalesce(x.‹x_lien›, ""), '
         'MiseAJour: Coalesce(x.‹x_maj›, ""), Nature: Coalesce(x.Nature.Value, ""), DateDoc: ProjJourDe(x.‹x_date›), Desc: Coalesce(x.Description, ""), '
         'Le: x.‹cree›, Par: Coalesce(x.‹creepar›.DisplayName, "")}')
_i = T20.CHARGE.index('ClearCollect(colParamSrc')
_j = T20.CHARGE.index('Clear(colParamSrc); ', _i) + len('Clear(colParamSrc)')
PARAM_LIRE = T20.CHARGE[_i:_j]           # même lecture que Scr_ProjParam (même forme de colParam : une seule définition de la collection)
assert PARAM_LIRE.count('ClearCollect(colParam, ForAll(colParamSrc As s') == 1 and 'UpdateContext' not in PARAM_LIRE
GPROJ0 = '{Site: "", Bassin: "", Phase: "", Regle: "", Vue: "pilotage"}'
LIMITE = ('"La « Liste des projets » a renvoyé " & CountRows(colProjSrc) & " lignes, la limite de lecture de l\'appli : la lecture est peut-être '
          'incomplète. Aucun total n\'est affiché. Relevez la limite de lignes de l\'appli, puis Relire."')
CHARGER = R(
    'ProjetsCharger(relire: Boolean): Void = {If(IsBlank(gProj.Vue), Set(gProj, ‹g0›)); '
    'If(relire || gProjEtat <> "pret", Set(gProjEtat, "lecture"); Set(gProjErreur, ""); Set(gCharge, "Lecture des projets…"); '
    'IfError(ClearCollect(colProjSrc, Filter(‹LP›, ‹p_nature›.Value = "Projet")); '
    'If(CountRows(colProjSrc) >= ProjLimiteLignes, Set(gProjErreur, ‹limite›)); '
    'ClearCollect(colProj, ForAll(colProjSrc As s, ‹prec›)); Clear(colProjSrc); true, '
    'Clear(colProjSrc); Set(gProjErreur, "La « Liste des projets » n\'a pas pu être lue. Détail : " & FirstError.Message); false); '
    'IfError(ClearCollect(colProjJSrc, Sort(‹LJ›, ID, SortOrder.Descending)); Set(gProjJournalPartiel, CountRows(colProjJSrc) >= ProjLimiteLignes); '
    'ClearCollect(colProjJournal, ForAll(colProjJSrc As j, ‹jrec›)); Clear(colProjJSrc); Set(gProjJournalErreur, ""); true, '
    'Clear(colProjJSrc); Set(gProjJournalErreur, FirstError.Message); false); '
    'IfError(ClearCollect(colProjXSrc, Filter(‹BX›, ‹x_type›.Value = "Justificatif")); Set(gProjJustifPartiel, CountRows(colProjXSrc) >= ProjLimiteLignes); '
    'ClearCollect(colProjJustif, ForAll(Filter(colProjXSrc, !‹x_dossier›) As x, ‹xrec›)); Clear(colProjXSrc); Set(gProjJustifErreur, ""); true, '
    'Clear(colProjXSrc); Set(gProjJustifErreur, FirstError.Message); false); '
    'IfError(‹param›; Set(gProjParamErreur, ""); true, Clear(colParamSrc); Clear(colParam); Set(gProjParamErreur, FirstError.Message); false); '
    'Set(gProjDroit, IfError(DataSourceInfo(‹LP›, DataSourceInfo.EditPermission), false) && IfError(DataSourceInfo(‹LJ›, DataSourceInfo.CreatePermission), false)); '
    'Set(gProjLu, Now()); Set(gProjEtat, If(IsBlank(gProjErreur), "pret", "erreur")); Set(gCharge, ""))};',
    g0=GPROJ0, limite=LIMITE, prec=PREC, jrec=JREC, xrec=XREC, param=PARAM_LIRE)
# vue d'un projet : son journal et ses justificatifs relus en entier (filtres délégables sur la recherche Projet), quoi qu'ait lu le chargement
OUVRIR = R(
    'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, ""); '
    'IfError(ClearCollect(colProjJSrc, Filter(‹LJ›, Projet.Id = idSp)); RemoveIf(colProjJournal, ProjetId = idSp); '
    'Collect(colProjJournal, ForAll(colProjJSrc As j, ‹jrec›)); Clear(colProjJSrc); true, '
    'Clear(colProjJSrc); Set(gProjVueErreur, "Journal de ce projet non relu (" & FirstError.Message & ") : affichage de la lecture de " & Text(gProjLu, "hh:mm") & "."); false); '
    'IfError(ClearCollect(colProjXSrc, Filter(‹BX›, Projet.Id = idSp)); RemoveIf(colProjJustif, ProjetId = idSp); '
    'Collect(colProjJustif, ForAll(Filter(colProjXSrc, !‹x_dossier› && ‹x_type›.Value = "Justificatif") As x, ‹xrec›)); Clear(colProjXSrc); true, '
    'Clear(colProjXSrc); Set(gProjVueErreur, gProjVueErreur & " Justificatifs non relus (" & FirstError.Message & ")."); false)};',
    jrec=JREC, xrec=XREC)
# dernier export lancé par l'utilisateur (« Journal des exports », colonne indexée « Adresse du lanceur ») ; aucun flux n'est appelé
EXPORT_LIRE = R(
    'ProjExportLire(): Void = {IfError(Set(gProjExport, With({e: First(Sort(Filter(‹LE›, ‹e_email› = User().Email), ID, SortOrder.Descending))}, '
    'If(IsBlank(e), Blank(), {ID: e.ID, Statut: Coalesce(e.Statut.Value, ""), Etape: Coalesce(e.‹e_etape›, ""), Classeur: Coalesce(e.Classeur, ""), '
    'PDF: Coalesce(e.PDF, ""), Controle: Coalesce(e.‹e_controle›, ""), Message: Coalesce(e.Message, ""), Par: Coalesce(e.‹e_par›, ""), Le: e.‹cree›, '
    'Nb: e.‹e_nb›, SuiviAu: ProjJourDe(e.‹e_suivi›)}))); Set(gProjExportErreur, ""); true, Set(gProjExportErreur, FirstError.Message); false); '
    'Set(gProjExportLu, Now())};')

FX_NOMS = ('TProj', 'TProjs', 'ProjLimiteLignes', 'ProjSites', 'ProjPhases', 'ProjStatuts', 'ProjNatures', 'ProjRegles', 'ProjTableau',
           'ProjetsCharger', 'ProjOuvrir', 'ProjExportLire') + tuple(re.match(r'(\w+)\(', u).group(1) for u in UDF if re.match(r'\w+\(', u))
CONTRAT = ('colProj', 'colProjJournal', 'colProjJustif', 'gProj', 'gProjLu', 'gProjEtat', 'ProjetsCharger', 'ProjPhaseRang', 'ProjCrans',
           'ProjEnCours', 'ProjRegle', 'ProjBassin', 'ProjMontant', 'ProjCouv')
GLOBAUX = ('gProj', 'gProjLu', 'gProjEtat', 'gProjErreur', 'gProjDroit', 'gProjJournalErreur', 'gProjJournalPartiel', 'gProjJustifErreur',
           'gProjJustifPartiel', 'gProjParamErreur', 'gProjVueErreur', 'gProjExport', 'gProjExportErreur', 'gProjExportLu')
COLLECTIONS = ('colProj', 'colProjSrc', 'colProjJournal', 'colProjJSrc', 'colProjJustif', 'colProjXSrc', 'colProjAttente')


def formules(en):
    for n in FX_NOMS + GLOBAUX + COLLECTIONS:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    icotab = re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1)
    for k, d in ICONES:
        assert f'{{k: "{k}",' not in icotab, f'icône déjà dans IcoTab : {k}'
    m = re.compile(r'(  \{k: "reglages", d: "[^"]*"\})\n\);')
    assert len(m.findall(en)) == 1, 'IcoTab : ligne « reglages » (T20) introuvable'
    en = m.sub(lambda x: x.group(1) + ''.join(f',\n  {{k: {fx_str(k)}, d: {fx_str(d)}}}' for k, d in ICONES) + '\n);', en)
    return (en + '\n//=========== T21 A : module Projets, lot 2 (données et calculs du module : projets, journal, justificatifs, '
            'points d\'attention, couverture ; lectures) ===========\n' + '\n'.join(_tables() + UDF + [CHARGER, OUVRIR, EXPORT_LIRE]) + '\n')


# ====================================================================== écrans existants : Scr_ProjParam (textes devenus faux)
RETOUCHES = {
    'Scr_ProjParam': [
        ('"Aucun écran ne lit encore ces valeurs : le pilotage, le planning, la vue projet et le classeur exporté arrivent au lot 2."',
         '"Lus par le pilotage et la vue projet (points d\'attention A à C) et par le planning (horizon, clôturés depuis peu). Le classeur '
         'exporté les imprimera quand son flux sera installé."'),
        ('"Revenir à l\'accueil du module Projets"', '"Revenir au pilotage du module Projets"'),
    ],
}


def ecran(nom, yaml_txt):
    for p in ('prj_', 'pla_', 'atl_', 'fil_'):
        assert nom == 'Scr_Projets' or f'- {p}' not in yaml_txt, f'{nom} : préfixe {p} déjà utilisé'
    for a, b in RETOUCHES.get(nom, []):
        assert yaml_txt.count(a) == 1, (nom, a[:60], yaml_txt.count(a))
        yaml_txt = yaml_txt.replace(a, b)
    return yaml_txt


# ====================================================================== pièces communes
def _tous(items):
    for it in items:
        for nom, c in it.items():
            yield nom, c
            yield from _tous(c.get('Children') or [])


VUES = [('pilotage', 'Pilotage', 'Scr_Projets', 78), ('atlas', 'Atlas', 'Scr_ProjAtlas', 58), ('planning', 'Planning', 'Scr_ProjPlanning', 82),
        ('file', 'File de travail', 'Scr_ProjFile', 112)]


def barre_vues(P, active, x0=732, y0=68):
    """Barre des vues du module (330 x 36), identique sur les 4 écrans. P : préfixe de l'écran ; active : pilotage, atlas, planning, file.
    Clic : gProj.Vue posé, puis Navigate vers l'écran de la vue (filtres gProj gardés)."""
    assert active in [v[0] for v in VUES]
    ch = [{f'{P}_rectVues': rect(x0, y0, 330, 36, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1')}]
    x = x0
    for i, (cle, texte, ecr, w) in enumerate(VUES):
        act = cle == active
        if i:
            ch.append({f'{P}_rectVueSep{i}': rect(x, y0, 1, 36, '=gPal.TraitFort')})
        if act:
            ch.append({f'{P}_rectVueActive': rect(x + 1, y0 + 1, w - 1, 34, '=gPal.Actif')})
            ch.append({f'{P}_rectVueBarre': rect(x + 1, y0 + 33, w - 1, 2, '=gPal.AccentTexte')})
        ch.append({f'{P}_lblVue{i}': lbl(f'="{texte}"', x, y0, w, 36, 11, '=gPal.Encre', '=FontWeight.Semibold' if act else None,
                                         Align='=Align.Center', Wrap='=false', PaddingRight='=0')})
        sel = 'false' if act else f'Set(gProj, Patch(gProj, {{Vue: "{cle}"}})); Navigate({ecr}, ScreenTransition.None)'
        ch.append({f'{P}_btnVue{i}': bouton(x, y0, w, 36, '=' + sel, f'="{texte}' + (', vue actuelle"' if act else '"'),
                                            Tooltip=f'="{texte}"')})
        x += w
    assert x == x0 + 330
    return ch


def insecables(items):
    for nom, c in _tous(items):
        for k, v in c['Properties'].items():
            if isinstance(v, str) and '«' in v:
                c['Properties'][k] = v.replace('« ', '«' + NB).replace(' »', NB + '»')
    return items


# ====================================================================== Scr_Projets
P = 'prj'
TX, TY, TW, TH = 72, 160, 472, 592          # tableau des hôpitaux
PX, PY, PW, PH = 560, 160, 790, 592         # panneau de droite
RANG_H = 44                                 # ligne du tableau
PRET = 'gProjEtat = "pret"'
SANS_PORTEE = 'IsBlank(gProj.Site) && IsBlank(gProj.Bassin) && IsBlank(gProj.Regle)'
M_GROUPE = f'{PRET} && IsBlank(locProjet) && {SANS_PORTEE}'
M_LISTE = f'{PRET} && IsBlank(locProjet) && !({SANS_PORTEE})'
PJ = 'LookUp(colProj, Num = locProjet)'
M_PROJET = f'{PRET} && !IsBlank(locProjet) && !IsBlank({PJ}.Num)'
EN_COURS = 'Filter(colProj, ProjEnCours(Phase) && (IsBlank(gProj.Phase) || Phase = gProj.Phase))'
PORTEE = ('Filter(colProj, ProjEnCours(Phase) && (IsBlank(gProj.Phase) || Phase = gProj.Phase) && (IsBlank(gProj.Site) || Site = gProj.Site) && '
          '(IsBlank(gProj.Bassin) || Bassin = gProj.Bassin) && (IsBlank(gProj.Regle) || ProjRegle(gProj.Regle, ThisRecord)))')
MESURE = 'Switch(locMesure, "facture", "Facture", "ecart", "Estim", "Engage")'
MES_TITRE = 'Switch(locMesure, "facture", "Facturé / budget", "ecart", "Écart estimation", "Engagé / budget")'
VIDE_COUL = 'gPal.Encre2'
BORD_CHAMP = 'If(gPal.Sombre, gPal.Bouton, gPal.Encre2)'
SUR_PLEIN = 'If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)'


def lien(nom, x, y, w, h, texte, onselect, label, taille=10, align='Align.Left', pre=None, **vis):
    P = pre or globals()['P']
    return [{f'{P}_lbl{nom}': lbl(texte, x, y, w, h, taille, '=gPal.AccentTexte', Underline='=true', Align=f'={align}', Wrap='=false',
                                  PaddingRight='=0', **vis)},
            {f'{P}_btn{nom}': bouton(x, y, w, h, onselect, label, HoverFill=miha.SURVOL, PressedFill=miha.APPUI, **vis)}]


def _plus(x, d):
    return x + d if isinstance(x, (int, float)) else f'{x} + {d}'


def btn_cadre(nom, x, y, w, h, texte, onselect, label, ico=None, plein=False, actif='true', pre=None, **vis):
    """Bouton à cadre (ou plein) : surface, icône facultative, libellé centré. x peut être une formule. pre : préfixe de l'écran."""
    P = pre or globals()['P']
    out = []
    fill = f'=If({actif}, gPal.AccentTexte, gPal.Trait)' if plein else '=gPal.Transparent'
    kw = dict(BorderColor='=gPal.Bouton', BorderThickness='=1') if not plein else dict(
        HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', FocusedBorderColor='=' + SUR_PLEIN, FocusedBorderThickness='=3',
        DisplayMode=f'=If({actif} && IsBlank(gCharge), DisplayMode.Edit, DisplayMode.Disabled)')
    out.append({f'{P}_btn{nom}': bouton(x, y, w, h, onselect, label, Fill=fill, **kw, **vis)})
    tx, tw = x, w
    if ico:
        coul = f'If({actif}, If(gPal.Sombre, gPal.HxSurAccent, gPal.HxBlanc), gPal.HxEncre2)' if plein else 'gPal.HxAccentTexte'
        out.append({f'{P}_img{nom}': img(f'=IcoSvg("{ico}", {coul}, false)', _plus(x, 12), y + (h - 16) // 2, 16, 16, **vis)})
        tx, tw = _plus(x, 32), w - 40
    out.append({f'{P}_lbl{nom}': lbl(texte, tx, y, tw, h, 11, f'=If({actif}, {SUR_PLEIN}, gPal.Encre2)' if plein else '=gPal.Encre',
                                     '=FontWeight.Semibold' if plein else None, Align='=Align.Center', Wrap='=false', PaddingRight='=0', **vis)})
    return out


# ---------------------------------------------------------------------- en-tête de l'écran : titre, vues, export, paramètres, phases
def _haut():
    ch = [
        {f'{P}_lblTitre': lbl('="Pilotage par hôpital"', 72, 62, 600, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1',
                              Wrap='=false')},
        {f'{P}_lblSous': lbl(
            f'=If({PRET}, With({{t: Filter(colProj, ProjEnCours(Phase))}}, CountRows(t) & " projets en cours · montants TVAC · " & '
            'If(CountIf(t, !IsBlank(SuiviAu)) = 0, "aucun suivi budgétaire daté", "dernier suivi le " & Text(Max(t, SuiviAu), "dd/mm/yyyy") & '
            '" (" & CountIf(t, !IsBlank(SuiviAu)) & "/" & CountRows(t) & " suivis)")), gProjEtat = "erreur", "lecture impossible", '
            '"lecture de la « Liste des projets »…")', 72, 98, 650, 22, 11, '=gPal.Encre2', Wrap='=false', Live='=Live.Polite')},
    ] + barre_vues(P, 'pilotage')
    # export : libellé selon le dernier export de l'utilisateur, s'il date d'aujourd'hui (sinon : « Exporter le classeur »)
    etat = ('If(IsBlank(gProjExport) || ProjJourDe(gProjExport.Le) <> Today(), "", gProjExport.Statut)')
    ch += [
        {f'{P}_btnExport': bouton(1092, 68, 214, 36, '=UpdateContext({locExport: !locExport}); If(!locExport, false, ProjExportLire())',
                                  f'=If(locExport, "Fermer le panneau d\'export", "Export du classeur : " & {fx_lab_export(etat)})',
                                  BorderColor='=gPal.Bouton', BorderThickness='=1', Fill='=If(locExport, gPal.Actif, gPal.Transparent)')},
        {f'{P}_imgExport': img(f'=With({{s: {etat}}}, IcoSvg(Switch(s, "Prêt", "valider", "À vérifier", "alerte", "Erreur", "alerte", "En cours", '
                               '"actualiser", "exporter"), Switch(s, "À vérifier", gPal.HxAlerte, "Erreur", gPal.HxDanger, gPal.HxAccentTexte), false))',
                               1104, 78, 16, 16)},
        {f'{P}_lblExport': lbl(f'=With({{s: {etat}}}, Switch(s, "Prêt", "Classeur prêt", "À vérifier", "Classeur à vérifier", "Erreur", '
                               '"Export en erreur", "En cours", "Export en cours", "Exporter le classeur"))', 1126, 68, 176, 36, 11, '=gPal.Encre',
                               Wrap='=false', PaddingRight='=0')},
        {f'{P}_btnParam': bouton(1314, 68, 36, 36, '=Navigate(Scr_ProjParam, ScreenTransition.None)', '="Paramètres du module Projets"',
                                 BorderColor='=gPal.Bouton', BorderThickness='=1', Tooltip='="Paramètres du module"')},
        {f'{P}_imgParam': img('=IcoSvg("reglages", gPal.HxEncre, false)', 1323, 77, 18, 18)},
        {f'{P}_lblPhase': lbl('="Phase"', 72, 122, 48, 30, 10, '=gPal.Encre2', Wrap='=false')},
    ]
    x = 120
    for i, (ph, w) in enumerate([('', 92), ('Faisabilité', 124), ('Programmation', 150), ('Projet', 92), ('Exécution', 118)]):
        sel = f'gProj.Phase = "{ph}"'
        n = 'CountIf(colProj, ProjEnCours(Phase))' if not ph else f'CountIf(colProj, Phase = "{ph}")'
        nom = ph or 'Toutes'
        ch += [
            {f'{P}_lblOnglet{i}': lbl(f'="{nom}" & If({PRET}, "  " & {n}, "")', x, 122, w, 30, 11, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                                      f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false', PaddingRight='=0')},
            {f'{P}_rectOnglet{i}': rect(x + 6, 150, w - 12, 2, f'=If({sel}, gPal.AccentTexte, gPal.Transparent)')},
            {f'{P}_btnOnglet{i}': bouton(x, 122, w, 30, f'=Set(gProj, Patch(gProj, {{Phase: "{ph}"}}))',
                                         f'="Phase : {nom}" & If({PRET}, ", " & {n} & " projets", "") & If({sel}, ", affichée", "")')},
        ]
        x += w
    return ch


def fx_lab_export(etat):
    return (f'With({{s: {etat}}}, Switch(s, "Prêt", "classeur prêt", "À vérifier", "classeur à vérifier", "Erreur", "export en erreur", '
            '"En cours", "export en cours", "ouvrir le panneau"))')


# ---------------------------------------------------------------------- tableau des hôpitaux (4 colonnes)
TAB_ITEMS = (f'=With({{t: {EN_COURS}}}, ForAll(ProjTableau As l, With({{s: Filter(t, Switch(l.Type, "bassin", Bassin = l.Code, "site", Site = l.Code, true))}}, '
             '{Type: l.Type, Code: l.Code, Nom: l.Nom, '
             'Sous: Switch(l.Type, "bassin", CountRows(Filter(ProjSites, Bassin = l.Code)) & " hôpitaux", "total", CountRows(ProjSites) & " hôpitaux", ProjSiteSous(l.Code)), '
             'N: CountRows(s), Budget: ProjSomme(s, "Budget"), NBudget: ProjNb(s, "Budget"), '
             f'Mes: If(locMesure = "ecart", ProjEcart(s), ProjTaux(s, {MESURE})), NComp: ProjNbComp(s, {MESURE})}})))')


def _tableau():
    sel = ('(ThisItem.Type = "site" && ThisItem.Code = gProj.Site) || (ThisItem.Type = "bassin" && ThisItem.Code = gProj.Bassin) || '
           '(ThisItem.Type = "total" && IsBlank(gProj.Site) && IsBlank(gProj.Bassin))')
    marque = f'(!IsBlank(locProjet) && ThisItem.Type = "site" && ThisItem.Code = {PJ}.Site)'
    clic = ('=If(ThisItem.Type = "total", Set(gProj, Patch(gProj, {Site: "", Bassin: "", Regle: ""})), ThisItem.Type = "bassin", '
            'Set(gProj, Patch(gProj, {Site: "", Regle: "", Bassin: If(gProj.Bassin = ThisItem.Code && IsBlank(locProjet), "", ThisItem.Code)})), '
            'Set(gProj, Patch(gProj, {Bassin: "", Regle: "", Site: If(gProj.Site = ThisItem.Code && IsBlank(locProjet), "", ThisItem.Code)}))); '
            'UpdateContext({locProjet: "", locMsg: "", locRetour: ""})')
    gras = 'If(ThisItem.Type = "site", FontWeight.Normal, FontWeight.Semibold)'
    x_nom = 'If(ThisItem.Type = "site", 30, 16)'
    pct = 'locMesure <> "ecart"'
    tpl = [
        {f'{P}_rectTabFond': rect(0, 0, TW, RANG_H, '=If(ThisItem.Type = "site", gPal.Transparent, gPal.Inactif)')},
        {f'{P}_btnTab': bouton(0, 0, TW, RANG_H, clic,
                               '=ThisItem.Nom & ", " & ThisItem.N & If(ThisItem.N > 1, " projets", " projet") & If(' + sel + ', ", affiché à droite", "")',
                               Fill=f'=If({sel}, gPal.Selection, gPal.Transparent)', DisplayMode=f'=If({PRET}, DisplayMode.Edit, DisplayMode.Disabled)')},
        {f'{P}_rectTabBarre': rect(0, 0, 3, RANG_H, f'=If({sel} || {marque}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_rectTabLigne': rect(0, f'If(ThisItem.Type = "total", 0, {RANG_H - 1})', TW, 1, '=If(ThisItem.Type = "total", gPal.TraitFort, gPal.Ligne)')},
        {f'{P}_lblTabNom': lbl('=ThisItem.Nom & If(' + marque + ', " · projet ouvert", "")', x_nom, 3, 172, 22, 11,
                               '=If(ThisItem.N = 0 && ' + PRET + ', gPal.Encre2, gPal.Encre)', '=' + gras, Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabSous': lbl('=ThisItem.Sous', x_nom, 23, 150, 18, 9, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabN': lbl(f'=If({PRET}, Text(ThisItem.N), gProjEtat = "erreur", "—", "…")', 186, 0, 48, RANG_H, 13, '=If(ThisItem.N = 0, gPal.Encre2, gPal.Encre)',
                             '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabBudget': lbl(f'=If(gProjEtat = "erreur", "—", !({PRET}), "…", ProjCourt(ThisItem.Budget))', 236, 3, 110, 22, 11,
                                  f'=If(IsBlank(ThisItem.Budget), {VIDE_COUL}, gPal.Encre)', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                                  Italic='=IsBlank(ThisItem.Budget)')},
        {f'{P}_lblTabBudgetN': lbl(f'=If({PRET}, ThisItem.NBudget & "/" & ThisItem.N, "")', 236, 23, 110, 18, 9, '=gPal.Encre2', Align='=Align.Right',
                                   Wrap='=false', PaddingRight='=0')},
        {f'{P}_rectTabJauge': rect(356, 13, 36, 4, '=gPal.Trait', Visible=f'={PRET} && {pct} && !IsBlank(ThisItem.Mes)')},
        {f'{P}_rectTabJaugeV': rect(356, 13, 'Min(36, RoundDown(36 * Coalesce(ThisItem.Mes, 0), 0))', 4,
                                    '=If(ThisItem.Mes > 1, gPal.Danger, gPal.Encre2)', Visible=f'={PRET} && {pct} && !IsBlank(ThisItem.Mes)')},
        {f'{P}_lblTabMes': lbl(f'=If(gProjEtat = "erreur", "—", !({PRET}), "…", {pct}, ProjPct(ThisItem.Mes), ProjSigne(ThisItem.Mes))',
                               f'If({pct} && !IsBlank(ThisItem.Mes), 394, 350)', 3, f'If({pct} && !IsBlank(ThisItem.Mes), 72, 116)', 22, 11,
                               f'=If(IsBlank(ThisItem.Mes), {VIDE_COUL}, {pct} && ThisItem.Mes > 1, gPal.Danger, gPal.Encre)',
                               f'=If(IsBlank(ThisItem.Mes), FontWeight.Normal, FontWeight.Semibold)', Align='=Align.Right', Wrap='=false',
                               PaddingRight='=0', Italic='=IsBlank(ThisItem.Mes)')},
        {f'{P}_lblTabMesN': lbl(f'=If(!({PRET}), "", ThisItem.NComp = 0, "0 comparable", "sur " & ThisItem.NComp)', 350, 23, 116, 18, 9,
                                '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
    ]
    return [
        {f'{P}_rectTab': rect(TX, TY, TW, TH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblTabH1': lbl('="Hôpital"', TX + 16, TY, 160, 40, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblTabH2': lbl('="Projets"', TX + 186, TY, 48, 40, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabH3': lbl('="Budget TVAC" & Char(10) & "renseignés n/N"', TX + 236, TY + 2, 110, 36, 9, '=gPal.Encre2', Align='=Align.Right',
                              PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_lblTabH4': lbl(f'={MES_TITRE} & Char(10) & "n comparables"', TX + 350, TY + 2, 100, 36, 9, '=gPal.Encre2', Align='=Align.Right',
                              PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_imgTabH4': img('=IcoSvg("suivant", gPal.HxAccentTexte, false)', TX + 452, TY + 13, 12, 12)},
        {f'{P}_btnTabH4': bouton(TX + 350, TY + 2, 118, 36, '=UpdateContext({locMesure: Switch(locMesure, "facture", "ecart", "ecart", "engage", "facture")})',
                                 f'="Colonne comparée : " & {MES_TITRE} & ". Passer à : " & Switch(locMesure, "facture", "écart estimation", "ecart", '
                                 '"engagé / budget", "facturé / budget")', Tooltip='="Changer la colonne comparée"')},
        {f'{P}_rectTabSep': rect(TX, TY + 40, TW, 1, '=gPal.Trait')},
        {f'{P}_galTab': C('Gallery@2.15.0', {'Items': TAB_ITEMS, 'X': f'={TX}', 'Y': f'={TY + 41}', 'Width': f'={TW}', 'Height': f'={12 * RANG_H}',
                                             'TemplateSize': f'={RANG_H}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                             'BorderThickness': '=0', 'AccessibleLabel': '="Hôpitaux et bassins : nombre de projets, budget, colonne comparée"',
                                             'TabIndex': '=0'}, tpl, 'Vertical')},
    ]


# ---------------------------------------------------------------------- panneau : lecture, erreur
def _etats():
    v = f'!({PRET})'
    return [
        {f'{P}_lblEtatT': lbl('=If(gProjEtat = "erreur", "Lecture impossible", "Groupe HELORA")', PX + 18, PY + 12, 600, 30, 15,
                              '=If(gProjEtat = "erreur", gPal.Danger, gPal.Encre)', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false',
                              Live='=Live.Polite', Visible='=' + v)},
        {f'{P}_lblEtatSous': lbl('=If(gProjEtat = "erreur", "Liste des projets", "lecture de la « Liste des projets »…")', PX + 18, PY + 42, 600, 20, 10,
                                 '=gPal.Encre2', Wrap='=false', Visible='=' + v)},
        {f'{P}_rectEtatPiste': rect(PX + 18, PY + 82, PW - 36, 3, '=gPal.Trait', Visible=f'=gProjEtat <> "erreur" && {v}')},
        {f'{P}_rectEtatBarre': rect(PX + 18, PY + 82, 286, 3, '=gPal.AccentTexte', Visible=f'=gProjEtat <> "erreur" && {v}')},
        {f'{P}_lblEtatTexte': lbl('=If(gProjEtat = "erreur", gProjErreur & " Aucun montant ni aucun compte n\'est affiché : rien n\'est supposé à leur place.", '
                                  '"Les chiffres s\'affichent quand toutes les lignes « Projet » sont lues (un seul chargement à l\'entrée du module). '
                                  'Aucun total partiel n\'est montré pendant la lecture.")', PX + 18, PY + 96, PW - 36, 64, 10, '=gPal.Encre',
                                  VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible='=' + v)},
    ] + btn_cadre('Reessayer', PX + 18, PY + 168, 130, 36, '="Réessayer"', '=ProjetsCharger(true)', '="Réessayer la lecture de la Liste des projets"',
                  ico='actualiser', Visible='=gProjEtat = "erreur"')


# ---------------------------------------------------------------------- panneau : Groupe HELORA (sans portée)
def _groupe():
    v = '=' + M_GROUPE
    x0, y0 = PX + 18, PY
    phases = (f'=ForAll(Filter(ProjPhases, Rang <= 4) As ph, {{Nom: ph.Nom, N: CountIf(colProj, Phase = ph.Nom)}})')
    sel = 'gProj.Phase = ThisItem.Nom'
    tpl_ph = [
        {f'{P}_rectGrPh': rect(0, 0, 182, 52, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                               BorderThickness='=1')},
        {f'{P}_imgGrPh': img('=ProjCransSvg(ThisItem.Nom, gPal.HxAccentTexte, gPal.HxTraitFort)', 12, 10, 37, 8, AccessibleLabel='=ProjCransTexte(ThisItem.Nom)')},
        {f'{P}_lblGrPhN': lbl('=Text(ThisItem.N)', 12, 22, 44, 26, 15, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblGrPhL': lbl('=ThisItem.Nom', 56, 22, 120, 26, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnGrPh': bouton(0, 0, 182, 52, f'=Set(gProj, Patch(gProj, {{Phase: If({sel}, "", ThisItem.Nom)}}))',
                                f'=ThisItem.Nom & " : " & ThisItem.N & " projets. " & If({sel}, "Retirer le filtre de phase", "Filtrer sur cette phase")')},
    ]
    montants = (f'=With({{t: {EN_COURS}}}, ForAll(Table(' + ', '.join(f'{{k: "{k}", Lib: "{COURT[k]}"}}' for k, _n, _c in MONTANTS) + ') As m, '
                '{Lib: m.Lib, Somme: ProjSomme(t, m.k), N: ProjNb(t, m.k), Total: CountRows(t), Rapport: Switch(m.k, "Budget", "montant de référence", '
                '"Estim", "écart " & ProjSigne(ProjEcart(t)) & " sur " & ProjNbComp(t, "Estim") & If(ProjNbComp(t, "Estim") > 1, " projets", " projet"), '
                'ProjPct(ProjTaux(t, m.k)) & " du budget, sur " & ProjNbComp(t, m.k) & If(ProjNbComp(t, m.k) > 1, " projets", " projet"))}))')
    tpl_m = [
        {f'{P}_rectGrM': rect(0, 31, PW - 36, 1, '=gPal.Ligne')},
        {f'{P}_lblGrML': lbl('=ThisItem.Lib', 0, 0, 128, 31, 11, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblGrMV': lbl('=ProjCourt(ThisItem.Somme)', 130, 0, 110, 31, 11, f'=If(IsBlank(ThisItem.Somme), {VIDE_COUL}, gPal.Encre)', '=FontWeight.Semibold',
                             Align='=Align.Right', Wrap='=false', PaddingRight='=0', Italic='=IsBlank(ThisItem.Somme)')},
        {f'{P}_rectGrMP': rect(256, 14, 54, 4, '=gPal.Trait')},
        {f'{P}_rectGrMB': rect(256, 14, 'If(ThisItem.Total = 0, 0, RoundDown(54 * ThisItem.N / ThisItem.Total, 0))', 4, '=gPal.AccentTexte')},
        {f'{P}_lblGrMN': lbl('=ThisItem.N & "/" & ThisItem.Total', 316, 0, 76, 31, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblGrMR': lbl('=ThisItem.Rapport', 400, 0, 352, 31, 10, '=gPal.Encre', Wrap='=false')},
    ]
    regles = (f'=With({{t: {EN_COURS}}}, ForAll(ProjRegles As r, {{Lettre: r.Lettre, Titre: r.Titre, Ok: ProjRegleOk(r.Lettre), '
              'N: CountIf(t, ProjRegle(r.Lettre, ThisRecord)), Texte: ProjRegleTexte(r.Lettre)}))')
    tpl_r = [
        {f'{P}_rectGrA': rect(0, 39, PW - 36, 1, '=gPal.Ligne')},
        {f'{P}_rectGrAL': rect(0, 9, 22, 22, '=gPal.Transparent', BorderColor='=gPal.Encre2', BorderThickness='=1')},
        {f'{P}_lblGrAL': lbl('=ThisItem.Lettre', 0, 9, 22, 22, 9, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0',
                             PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblGrAN': lbl('=ThisItem.Titre', 34, 2, 600, 20, 11, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblGrAD': lbl('=If(ThisItem.Ok, ThisItem.Texte, "non calculé : réglage illisible ou absent dans « MIHA - Paramètres »")', 34, 21, 610, 18, 9,
                             '=If(ThisItem.Ok, gPal.Encre2, gPal.Danger)', Wrap='=false')},
        {f'{P}_lblGrAC': lbl('=If(ThisItem.Ok, Text(ThisItem.N), "—")', 650, 0, 82, 40, 15, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Right',
                             Wrap='=false', PaddingRight='=0')},
        {f'{P}_imgGrA': img('=IcoSvg("suivant", gPal.HxEncre2, false)', 738, 13, 14, 14)},
        {f'{P}_btnGrA': bouton(0, 0, PW - 36, 40, '=Set(gProj, Patch(gProj, {Regle: ThisItem.Lettre, Site: "", Bassin: ""}))',
                               '="Point d\'attention " & ThisItem.Lettre & ", " & ThisItem.Titre & " : " & If(ThisItem.Ok, ThisItem.N & " projets. Voir la liste", '
                               '"non calculé")', DisplayMode='=If(ThisItem.Ok, DisplayMode.Edit, DisplayMode.Disabled)')},
    ]
    gal = lambda nom, items, x, y, w, h, ts, tpl, var, lab: {f'{P}_gal{nom}': C('Gallery@2.15.0', {  # noqa: E731
        'Items': items, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'TemplateSize': f'={ts}', 'TemplatePadding': '=0',
        'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': v, 'TabIndex': '=0', 'AccessibleLabel': lab}, tpl, var)}
    ch = [
        {f'{P}_lblGrT': lbl('="Groupe HELORA"', x0, y0 + 12, 500, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false',
                            Live='=Live.Polite', Visible=v)},
        {f'{P}_lblGrSous': lbl(f'=CountRows({EN_COURS}) & " projets en cours" & If(IsBlank(gProj.Phase), "", " en " & gProj.Phase) & " · " & '
                               'CountRows(ProjSites) & " hôpitaux · cliquez sur un hôpital ou un bassin pour voir ses projets"', x0, y0 + 42, PW - 36, 20, 10,
                               '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblGrPhT': lbl('="Où en sont les projets"', x0, y0 + 72, 190, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{P}_lblGrPhS': lbl('="phase actuelle · cliquez pour filtrer"', x0 + 190, y0 + 72, 400, 24, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        gal('Phases', phases, x0, y0 + 100, 760, 52, 190, tpl_ph, 'Horizontal', '="Projets en cours par phase"'),
        {f'{P}_lblGrMT': lbl('="Montants TVAC"', x0, y0 + 166, 150, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{P}_lblGrMS': lbl('="somme des seuls montants renseignés ; un vide n\'est jamais compté 0 €"', x0 + 150, y0 + 166, 560, 24, 10, '=gPal.Encre2',
                             Wrap='=false', Visible=v)},
        {f'{P}_lblGrMH1': lbl('="Montant"', x0, y0 + 192, 120, 20, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblGrMH2': lbl('="Somme"', x0 + 130, y0 + 192, 110, 20, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
        {f'{P}_lblGrMH3': lbl('="Renseignés"', x0 + 256, y0 + 192, 130, 20, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblGrMH4': lbl('="Rapport au budget, si les deux existent et budget > 0 €"', x0 + 400, y0 + 192, 350, 20, 9, '=gPal.Encre2', Wrap='=false',
                              Visible=v)},
        gal('Montants', montants, x0, y0 + 214, PW - 36, 4 * 32, 32, tpl_m, 'Vertical', '="Montants TVAC : somme, couverture, rapport au budget"'),
        {f'{P}_lblGrAT': lbl('="Points d\'attention"', x0, y0 + 350, 160, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{P}_lblGrAS': lbl('="un compte par règle, jamais additionnés ; un projet peut relever de plusieurs règles"', x0 + 160, y0 + 350, 590, 24, 10,
                             '=gPal.Encre2', Wrap='=false', Visible=v)},
        gal('Regles', regles, x0, y0 + 378, PW - 36, 4 * 40, 40, tpl_r, 'Vertical', '="Points d\'attention A à D"'),
    ]
    pied = ('="Journal des modifications : " & With({r: CountIf(colProjJournal, !Fictif), f: CountIf(colProjJournal, Fictif)}, '
            'r & If(r > 1, " lignes réelles", " ligne réelle") & ", " & f & If(f > 1, " lignes fictives exclues des calculs", " ligne fictive exclue des calculs")) & '
            'If(gProjJournalPartiel, " (" & ProjLimiteLignes & " dernières lignes lues)", "") & If(IsBlank(gProjJournalErreur), ".", " · journal illisible : " & gProjJournalErreur)')
    ch += [
        {f'{P}_lblGrPied': lbl(pied, x0, y0 + 546, 560, 36, 9, '=If(IsBlank(gProjJournalErreur), gPal.Encre2, gPal.Danger)', Visible=v,
                               VerticalAlign='=VerticalAlign.Top', PaddingTop='=0')},
        {f'{P}_lblGrLu': lbl('="Lu le " & Text(gProjLu, "dd/mm/yyyy à hh:mm")', x0 + 530, y0 + 546, 160, 20, 9, '=gPal.Encre2', Align='=Align.Right',
                             Wrap='=false', PaddingRight='=0', PaddingTop='=0', Visible=v)},
    ] + lien('GrRelire', x0 + 696, y0 + 542, 56, 28, '="Relire"', '=ProjetsCharger(true); ProjExportLire()', '="Relire les listes du module Projets"',
             align='Align.Right', Visible=v)
    return ch


# ---------------------------------------------------------------------- panneau : liste des projets d'une portée, groupés par phase
LISTE_ITEMS = (f'=With({{t: ProjOrdre({PORTEE})}}, Ungroup(ForAll(Filter(ProjPhases, Rang <= 4 && CountIf(t, Phase = Nom) > 0) As ph, '
               '{G: Ungroup(Table({L: Table({Entete: true, Rang: ph.Rang, Phase: ph.Nom, N: CountIf(t, Phase = ph.Nom), ID: 0, Num: "", Intitule: "", '
               'Site: "", Budget: Blank(), Comp: Blank(), Sig: ""})}, '
               '{L: ForAll(Filter(t, Phase = ph.Nom) As p, {Entete: false, Rang: ph.Rang, Phase: p.Phase, N: 0, ID: p.ID, Num: p.Num, Intitule: p.Intitule, '
               f'Site: p.Site, Budget: p.Budget, Comp: Switch(locMesure, "facture", p.Facture, "ecart", p.Estim, p.Engage), '
               'Sig: ProjSignaux(p)})}), L)}), G))')
OUVRE_LIGNE = ('=UpdateContext({locProjet: ThisItem.Num, locOnglet: "journal", locRetour: "", locMsg: "", locFictif: false}); '
               'ProjOuvrir(ThisItem.ID)')


def _liste():
    v = '=' + M_LISTE
    x0, y0 = PX, PY
    multi = 'IsBlank(gProj.Site)'
    n = f'CountRows({PORTEE})'
    sous = (f'=If(!IsBlank(gProj.Site), ProjSiteSous(gProj.Site) & If(IsBlank(gProj.Bassin) && !IsBlank(ProjBassin(gProj.Site)), " · Bassin " & '
            f'ProjBassin(gProj.Site), ""), !IsBlank(gProj.Bassin), CountRows(Filter(ProjSites, Bassin = gProj.Bassin)) & " hôpitaux", '
            f'ProjRegleTexte(gProj.Regle)) & " · " & {n} & If({n} > 1, " projets", " projet") & If(IsBlank(gProj.Phase), "", " en " & gProj.Phase)')
    ch = [
        {f'{P}_lblLiT': lbl('=ProjPorteeNom(gProj.Site, gProj.Bassin, gProj.Regle)', x0 + 18, y0 + 12, 700, 30, 15, '=gPal.Encre', '=FontWeight.Semibold',
                            Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', Visible=v)},
        {f'{P}_lblLiSous': lbl(sous, x0 + 18, y0 + 42, 700, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_imgLiFermer': img('=IcoSvg("fermer", gPal.HxEncre2, false)', x0 + 752, y0 + 20, 16, 16, Visible=v)},
        {f'{P}_btnLiFermer': bouton(x0 + 744, y0 + 12, 32, 32, '=Set(gProj, Patch(gProj, {Site: "", Bassin: "", Regle: ""}))', '="Revenir au groupe HELORA"',
                                    Tooltip='="Revenir au groupe"', Visible=v)},
        {f'{P}_rectLiBande': rect(x0, y0 + 70, PW, 58, '=gPal.Transparent', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=v)},
    ]
    for i, (k, nom, _c) in enumerate(MONTANTS):
        x = x0 + i * (PW // 4)
        if i:
            ch.append({f'{P}_rectLiSep{i}': rect(x, y0 + 70, 1, 58, '=gPal.Trait', Visible=v)})
        ch += [
            {f'{P}_lblLiML{i}': lbl(f'="{COURT[k]}"', x + 18, y0 + 76, 170, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
            {f'{P}_lblLiMV{i}': lbl(f'=With({{t: {PORTEE}}}, ProjCourt(ProjSomme(t, "{k}")) & "  " & ProjNb(t, "{k}") & "/" & CountRows(t))', x + 18, y0 + 94,
                                    176, 28, 13, f'=If(IsBlank(ProjSomme({PORTEE}, "{k}")), {VIDE_COUL}, gPal.Encre)', '=FontWeight.Semibold', Wrap='=false',
                                    PaddingRight='=0', Visible=v)},
        ]
    ch += [
        {f'{P}_lblLiH1': lbl('="Phase"', x0 + 16, y0 + 132, 44, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblLiH2': lbl('="N°"', x0 + 64, y0 + 132, 50, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblLiH3': lbl(f'=If({multi}, "Site   ", "") & "Intitulé · groupés par phase, budget décroissant"', x0 + 118, y0 + 132, 400, 24, 9, '=gPal.Encre2',
                             Wrap='=false', Visible=v)},
        {f'{P}_lblLiH4': lbl('="Budget TVAC"', x0 + 524, y0 + 132, 96, 24, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
        {f'{P}_lblLiH5': lbl('=Switch(locMesure, "facture", "Facturé", "ecart", "Estimation", "Engagé")', x0 + 624, y0 + 132, 96, 24, 9, '=gPal.Encre2',
                             Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
        {f'{P}_lblLiH6': lbl('="Règles"', x0 + 734, y0 + 132, 50, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_rectLiSepH': rect(x0, y0 + 156, PW, 1, '=gPal.Trait', Visible=v)},
    ]
    ent = 'ThisItem.Entete'
    pr = '!ThisItem.Entete'
    xi = f'If({multi}, 160, 118)'
    tpl = [
        {f'{P}_rectLiEnt': rect(0, 0, PW, 31, '=gPal.Inactif', Visible='=' + ent)},
        {f'{P}_btnLiLigne': bouton(0, 0, PW, 31, OUVRE_LIGNE, '="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ThisItem.Phase & ". Ouvrir la vue projet"',
                                   Visible='=' + pr)},
        {f'{P}_rectLiLigne': rect(0, 30, PW, 1, '=gPal.Ligne')},
        {f'{P}_imgLiCrans': img('=ProjCransSvg(ThisItem.Phase, gPal.HxAccentTexte, gPal.HxTraitFort)', 16, 11, 37, 8, AccessibleLabel='=ProjCransTexte(ThisItem.Phase)')},
        {f'{P}_lblLiEnt': lbl('=ThisItem.Phase & "   " & ThisItem.N & If(ThisItem.N > 1, " projets", " projet")', 64, 0, 400, 31, 11, '=gPal.Encre',
                              '=FontWeight.Semibold', Wrap='=false', Visible='=' + ent)},
        {f'{P}_lblLiNum': lbl('=ThisItem.Num', 64, 0, 52, 31, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', Visible='=' + pr)},
        {f'{P}_lblLiSite': lbl('=ThisItem.Site', 118, 0, 40, 31, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', Visible=f'={pr} && {multi}')},
        {f'{P}_lblLiInt': lbl('=ThisItem.Intitule', xi, 0, f'524 - {xi}', 31, 11, '=gPal.Encre', Wrap='=false', Visible='=' + pr, Tooltip='=ThisItem.Intitule')},
        {f'{P}_lblLiBudget': lbl('=If(IsBlank(ThisItem.Budget), "vide", ProjCourt(ThisItem.Budget))', 524, 0, 96, 31, 10,
                                 f'=If(IsBlank(ThisItem.Budget), {VIDE_COUL}, gPal.Encre)', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                                 Italic='=IsBlank(ThisItem.Budget)', Visible='=' + pr)},
        {f'{P}_lblLiComp': lbl('=If(IsBlank(ThisItem.Comp), "vide", ProjCourt(ThisItem.Comp))', 624, 0, 96, 31, 10, f'=If(IsBlank(ThisItem.Comp), {VIDE_COUL}, gPal.Encre)',
                               Align='=Align.Right', Wrap='=false', PaddingRight='=0', Italic='=IsBlank(ThisItem.Comp)', Visible='=' + pr)},
        {f'{P}_lblLiSig': lbl('=ThisItem.Sig', 730, 0, 56, 31, 10, '=gPal.Alerte', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', Visible='=' + pr,
                              Tooltip='=Concat(Split(ThisItem.Sig, " "), If(IsBlank(Value), "", Value & " : " & ProjRegleTitre(Value)), " ; ")')},
    ]
    ch += [
        {f'{P}_galListe': C('Gallery@2.15.0', {'Items': LISTE_ITEMS, 'X': f'={x0}', 'Y': f'={y0 + 157}', 'Width': f'={PW}', 'Height': f'={PH - 157 - 2}',
                                               'TemplateSize': '=31', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': v, 'TabIndex': '=0',
                                               'AccessibleLabel': '="Projets de " & ProjPorteeNom(gProj.Site, gProj.Bassin, gProj.Regle) & ", groupés par phase"'},
                            tpl, 'Vertical')},
        {f'{P}_lblLiVide': lbl('="Aucun projet en cours pour cette portée" & If(IsBlank(gProj.Phase), ".", " en " & gProj.Phase & ".")', x0 + 18, y0 + 170, 700, 30, 11,
                               '=gPal.Encre2', Visible=f'={M_LISTE} && {n} = 0')},
    ]
    return ch


# ---------------------------------------------------------------------- panneau : vue projet
RETOUR_TXT = (f'Switch(locRetour, "planning", "Planning", "atlas", "Atlas", "file", "File de travail", '
              f'ProjPorteeNom(gProj.Site, gProj.Bassin, gProj.Regle) & " · " & CountRows({PORTEE}) & If(CountRows({PORTEE}) > 1, " projets", " projet"))')
RETOUR = ('=Switch(locRetour, "planning", Navigate(Scr_ProjPlanning, ScreenTransition.None), "atlas", Navigate(Scr_ProjAtlas, ScreenTransition.None), '
          '"file", Navigate(Scr_ProjFile, ScreenTransition.None), UpdateContext({locProjet: "", locMsg: ""}))')
RANG = f'ProjRangDans(ProjOrdre({PORTEE}), locProjet)'


def _vue():
    cv = M_PROJET
    v = '=' + cv
    x0, y0 = PX, PY
    ch = [
        # barre : retour, rang dans la liste, précédent, suivant
        {f'{P}_imgVuRetour': img('=IcoSvg("retour", gPal.HxAccentTexte, false)', x0 + 22, y0 + 14, 16, 16, Visible=v)},
        {f'{P}_lblVuRetour': lbl(f'={RETOUR_TXT}', x0 + 44, y0 + 6, 440, 32, 11, '=gPal.Encre', Wrap='=false', Visible=v)},
        {f'{P}_btnVuRetour': bouton(x0 + 12, y0 + 6, 'Min(472, LargeurTexte(' + RETOUR_TXT + ', 11, false) + 48)', 32, RETOUR,
                                    f'="Revenir à : " & {RETOUR_TXT}', Visible=v)},
        {f'{P}_lblVuRang': lbl(f'=With({{r: {RANG}}}, If(IsBlank(r), "", r & " / " & CountRows({PORTEE})))', x0 + 600, y0 + 6, 96, 32, 10, '=gPal.Encre2',
                               Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=f'{v} && IsBlank(locRetour)')},
    ]
    for nom, dx, ico, delta, lab in (('Prec', 704, 'reduire', -1, 'précédent'), ('Suiv', 740, 'suivant', 1, 'suivant')):
        cible = f'Index(ProjOrdre({PORTEE}), {RANG} + ({delta})).Num'
        ok = f'IsBlank(locRetour) && !IsBlank({RANG}) && {RANG} + ({delta}) >= 1 && {RANG} + ({delta}) <= CountRows({PORTEE})'
        ch += [
            {f'{P}_imgVu{nom}': img(f'=IcoSvg("{ico}", If({ok}, gPal.HxEncre, gPal.HxDiscret), false)', x0 + dx + 8, y0 + 12, 16, 16,
                                    Visible=f'{v} && IsBlank(locRetour)')},
            {f'{P}_btnVu{nom}': bouton(x0 + dx, y0 + 6, 32, 32, f'=With({{n: {cible}}}, UpdateContext({{locProjet: n, locMsg: ""}}); ProjOuvrir(LookUp(colProj, Num = n).ID))',
                                       f'="Projet {lab} de la liste"', BorderColor='=gPal.Trait', BorderThickness='=1',
                                       DisplayMode=f'=If({ok}, DisplayMode.Edit, DisplayMode.Disabled)', Visible=f'{v} && IsBlank(locRetour)')},
        ]
    ch += [
        {f'{P}_rectVuSep': rect(x0, y0 + 44, PW, 1, '=gPal.Trait', Visible=v)},
        # identité
        {f'{P}_lblVuNum': lbl(f'="Projet " & {PJ}.Num', x0 + 18, y0 + 50, 300, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblVuInt': lbl(f'={PJ}.Intitule', x0 + 18, y0 + 68, PW - 36, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                              Wrap='=false', Live='=Live.Polite', Tooltip=f'={PJ}.Intitule', Visible=v)},
        {f'{P}_imgVuCrans': img(f'=ProjCransSvg({PJ}.Phase, gPal.HxAccentTexte, gPal.HxTraitFort)', x0 + 18, y0 + 106, 37, 8,
                                AccessibleLabel=f'=ProjCransTexte({PJ}.Phase)', Visible=v)},
        {f'{P}_lblVuPhase': lbl(f'={PJ}.Phase', x0 + 60, y0 + 100, 120, 20, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{P}_lblVuFM': lbl(f'="N° FM " & Coalesce({PJ}.FM, "non renseigné")', x0 + 180, y0 + 100, 180, 20, 10, '=gPal.Encre', Wrap='=false', Visible=v)},
        {f'{P}_rectVuProv': rect(x0 + 362, y0 + 101, 74, 18, '=gPal.Transparent', BorderColor='=gPal.Encre2', BorderThickness='=1',
                                 Visible=f'{v} && ProjFmProvisoire({PJ}.FM)')},
        {f'{P}_lblVuProv': lbl('="provisoire"', x0 + 362, y0 + 101, 74, 18, 9, '=gPal.Encre2', Align='=Align.Center', PaddingTop='=0', PaddingBottom='=0',
                               PaddingRight='=0', Wrap='=false', Visible=f'{v} && ProjFmProvisoire({PJ}.FM)')},
        {f'{P}_lblVuLieu': lbl(f'=With({{p: {PJ}}}, ProjSiteNom(p.Site) & If(IsBlank(LookUp(ProjSites, Code = p.Site).Ville), "", " · " & '
                               'LookUp(ProjSites, Code = p.Site).Ville) & If(IsBlank(p.Bassin), " · hors bassin", " · Bassin " & p.Bassin))', x0 + 446, y0 + 100,
                               326, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_rectVuMont': rect(x0 + 18, y0 + 128, PW - 36, 62, '=gPal.Transparent', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=v)},
    ]
    larg = (PW - 36) // 4
    mont = f'=With({{p: {PJ}}}, Table(' + ', '.join(f'{{Lib: "{nom}", V: p.{k}}}' for k, nom, _c in MONTANTS) + '))'
    tpl_m = [
        {f'{P}_rectVuMS': rect(0, 0, 1, 62, '=gPal.Trait', Visible='=ThisItem.Lib <> "Budget TVAC"')},
        {f'{P}_lblVuML': lbl('=ThisItem.Lib', 12, 4, larg - 20, 18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblVuMV': lbl('=If(IsBlank(ThisItem.V), "vide", ProjEur(ThisItem.V))', 12, 20, larg - 20, 24, 14, f'=If(IsBlank(ThisItem.V), {VIDE_COUL}, gPal.Encre)',
                             '=If(IsBlank(ThisItem.V), FontWeight.Normal, FontWeight.Semibold)', Italic='=IsBlank(ThisItem.V)', Wrap='=false', PaddingRight='=0')},
        {f'{P}_rectVuMP': rect(13, 50, 7, 7, '=If(IsBlank(ThisItem.V), gPal.Transparent, gPal.AccentTexte)', BorderColor='=gPal.Encre2',
                               BorderThickness='=If(IsBlank(ThisItem.V), 1, 0)')},
        {f'{P}_lblVuMS': lbl('=If(IsBlank(ThisItem.V), "non renseigné", "renseigné")', 24, 44, larg - 32, 18, 9, '=gPal.Encre2', Wrap='=false',
                             PaddingTop='=0', PaddingBottom='=0')},
    ]
    ch.append({f'{P}_galVuMont': C('Gallery@2.15.0', {'Items': mont, 'X': f'={x0 + 18}', 'Y': f'={y0 + 128}', 'Width': f'={PW - 36}', 'Height': '=62',
                                                      'TemplateSize': f'={larg}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                                      'BorderThickness': '=0', 'Visible': v, 'AccessibleLabel': '="Montants TVAC du projet"'}, tpl_m, 'Horizontal')})
    rap = (f'=With({{p: Table({PJ})}}, "Engagé / budget " & ProjPct(ProjTaux(p, "Engage")) & "    Facturé / budget " & ProjPct(ProjTaux(p, "Facture")) & '
           '"    Écart estimation − budget " & ProjSigne(ProjEcart(p)))')
    sig = (f'=With({{p: {PJ}}}, Concat(Filter(ProjRegles, ProjRegle(Lettre, p)), Lettre & " · " & Titre & " (" & ProjRegleTexte(Lettre) & ")", "   "))')
    ch += [
        {f'{P}_lblVuRap': lbl(rap, x0 + 18, y0 + 192, PW - 36, 22, 10, '=gPal.Encre', Wrap='=false', Visible=v)},
        {f'{P}_lblVuSig': lbl(sig, x0 + 18, y0 + 212, PW - 36, 20, 10, '=gPal.Alerte', '=FontWeight.Semibold', Wrap='=false', Visible=v,
                              Tooltip=sig[1:])},
    ]
    # onglets
    nj = f'CountIf(colProjJournal, ProjetId = {PJ}.ID && !Fictif)'
    nf = f'CountIf(colProjJournal, ProjetId = {PJ}.ID && Fictif)'
    nx = f'CountIf(colProjJustif, ProjetId = {PJ}.ID)'
    x = x0 + 18
    for cle, texte, ico, n, w in (('journal', 'Journal', 'journal', nj, 128), ('justif', 'Justificatifs', 'trombone', nx, 156),
                                  ('dates', 'Dates et suivi', 'calendrier', None, 150)):
        sel = f'locOnglet = "{cle}"'
        etiquette = f'"{texte}"' + (f' & "  " & {n}' if n else '')
        ch += [
            {f'{P}_imgVuO{cle}': img(f'=IcoSvg("{ico}", If({sel}, gPal.HxAccentTexte, gPal.HxEncre2), false)', x + 8, y0 + 244, 16, 16, Visible=v)},
            {f'{P}_lblVuO{cle}': lbl('=' + etiquette, x + 28, y0 + 236, w - 32, 32, 11, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                                     f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0', Visible=v)},
            {f'{P}_rectVuO{cle}': rect(x, y0 + 268, w, 2, f'=If({sel}, gPal.AccentTexte, gPal.Transparent)', Visible=v)},
            {f'{P}_btnVuO{cle}': bouton(x, y0 + 236, w, 34, f'=UpdateContext({{locOnglet: "{cle}"}})', f'="Onglet {texte}" & If({sel}, ", affiché", "")', Visible=v)},
        ]
        x += w + 8
    ch += [
        {f'{P}_rectVuOSep': rect(x0 + 18, y0 + 270, PW - 36, 1, '=gPal.Trait', Visible=v)},
        {f'{P}_lblVuFic': lbl(f'="Lignes fictives (" & {nf} & ")"', x0 + 560, y0 + 236, 160, 32, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                              PaddingRight='=0', Visible=f'{v} && locOnglet = "journal" && {nf} > 0')},
        {f'{P}_imgVuFic': img('=BasculeSvg(If(locFictif, "Oui", "Non"), gPal.HxAccentTexte, gPal.HxFond, gPal.HxEncre2, gPal.HxEncre2)', x0 + 728, y0 + 242, 36, 20,
                              Visible=f'{v} && locOnglet = "journal" && {nf} > 0')},
        {f'{P}_btnVuFic': bouton(x0 + 560, y0 + 236, 210, 32, '=UpdateContext({locFictif: !locFictif})',
                                 f'="Lignes fictives du journal : " & If(locFictif, "affichées. Les masquer", "masquées. Les afficher") & ". Elles sont exclues de tout calcul."',
                                 Visible=f'{v} && locOnglet = "journal" && {nf} > 0')},
    ]
    ch += _journal(cv, nj, nf) + _justifs(cv) + _dates(cv)
    # message (après une mise à jour, une erreur de lecture de la vue)
    ch += [
        {f'{P}_lblVuMsg': lbl('=Coalesce(locMsg, gProjVueErreur)', x0 + 18, y0 + 506, PW - 36, 32, 10,
                              '=If(!IsBlank(locMsg) && !locMsgErr, gPal.Succes, gPal.Danger)', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Live='=Live.Polite',
                              Visible=f'{v} && !IsBlank(Coalesce(locMsg, gProjVueErreur))')},
        # pied : mettre à jour (encodeurs), déposer un justificatif (tout le monde), suivi
        {f'{P}_rectVuPied': rect(x0, y0 + 540, PW, 1, '=gPal.Trait', Visible=v)},
    ]
    vers = 'Navigate(Scr_ProjMaj, ScreenTransition.None, {{locMajProjet: locProjet, locMajMode: "{}", locMajRetour: locRetour}})'
    ch += btn_cadre('VuMaj', x0 + 18, y0 + 548, 150, 36, '="Mettre à jour"', '=' + vers.format('maj'), f'="Mettre à jour le projet " & {PJ}.Num',
                    ico='modifier', plein=True, Visible=f'{v} && gProjDroit')
    ch += btn_cadre('VuDepot', f'If(gProjDroit, {x0 + 178}, {x0 + 18})', y0 + 548, 210, 36, '="Déposer un justificatif"', '=' + vers.format('depot'),
                    f'="Déposer un justificatif pour le projet " & {PJ}.Num', ico='trombone', Visible=v)
    ch += [
        {f'{P}_imgVuCad': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', x0 + 240, y0 + 558, 16, 16, Visible=f'{v} && !gProjDroit')},
        {f'{P}_lblVuCad': lbl('="Lecture seule : mise à jour réservée à ceux qui peuvent modifier la liste et écrire au journal."',
                              x0 + 262, y0 + 546, 290, 40, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Middle', Visible=f'{v} && !gProjDroit')},
        {f'{P}_lblVuSuivi': lbl(f'=With({{p: {PJ}}}, If(IsBlank(p.SuiviAu), "Jamais suivi au budget", "Suivi budgétaire au " & Text(p.SuiviAu, "dd/mm/yyyy")))',
                                x0 + 560, y0 + 548, 212, 36, 10, '=gPal.Encre', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
    ]
    # projet introuvable (n° transmis par une autre vue)
    ch += [
        {f'{P}_lblIntrouvableT': lbl('="Projet " & locProjet & " introuvable dans la « Liste des projets » (lignes « Projet »). Rien n\'est affiché à sa place."',
                                    x0 + 18, y0 + 60, PW - 36, 40, 11, '=gPal.Danger', Visible=f'={PRET} && !IsBlank(locProjet) && IsBlank({PJ}.Num)')},
    ] + btn_cadre('Introuvable', x0 + 18, y0 + 110, 220, 36, '="Revenir au pilotage"', '=UpdateContext({locProjet: "", locRetour: ""})',
                  '="Revenir au pilotage"', ico='retour', Visible=f'={PRET} && !IsBlank(locProjet) && IsBlank({PJ}.Num)')
    return ch


def _journal(v, nj, nf):
    """Journal par blocs « Mise à jour du jj/mm/aaaa à hh:mm · n changements » ; ligne fictive marquée, masquée par défaut, exclue des calculs."""
    vis = f'{v} && locOnglet = "journal"'
    cle = 'If(IsBlank(MiseAJour), "ligne-" & ID, MiseAJour)'
    items = (f'=With({{j: Filter(colProjJournal, ProjetId = {PJ}.ID && (locFictif || !Fictif))}}, '
             f'With({{g: Sort(ForAll(Distinct(j, {cle}) As k, With({{m: Filter(j, {cle} = k.Value)}}, {{Cle: k.Value, Le: Max(m, Le), N: CountRows(m), '
             'Fictif: CountIf(m, Fictif) > 0, Nature: First(m).Nature, Par: First(m).Par, DateFichier: First(m).DateFichier, Fichier: First(m).Fichier, '
             'Motif: First(m).Motif, MiseAJour: First(m).MiseAJour})), Le, SortOrder.Descending)}, '
             'Ungroup(ForAll(g As b, {G: Ungroup(Table({L: Table({Entete: true, Cle: b.Cle, Le: b.Le, N: b.N, Fictif: b.Fictif, Nature: b.Nature, Par: b.Par, '
             'DateFichier: b.DateFichier, Fichier: b.Fichier, Motif: b.Motif, MiseAJour: b.MiseAJour, Champ: "", Avant: "", Apres: ""})}, '
             f'{{L: ForAll(Filter(j, {cle} = b.Cle) As x, {{Entete: false, Cle: b.Cle, Le: x.Le, N: 0, Fictif: x.Fictif, Nature: x.Nature, Par: x.Par, '
             'DateFichier: x.DateFichier, Fichier: x.Fichier, Motif: x.Motif, MiseAJour: x.MiseAJour, Champ: x.Champ, Avant: x.Avant, Apres: x.Apres})}), L)}), G)))')
    ent, lig = 'ThisItem.Entete', '!ThisItem.Entete'
    titre = ('=If(ThisItem.Fictif, "Ligne fictive · fichier du " & ProjDate(ThisItem.DateFichier), If(IsBlank(ThisItem.MiseAJour), "Modification du ", '
             '"Mise à jour du ") & Text(ThisItem.Le, "dd/mm/yyyy à hh:mm")) & " · " & ThisItem.N & If(ThisItem.N > 1, " changements", " changement")')
    justif = ('With({x: If(IsBlank(ThisItem.MiseAJour), Blank(), LookUp(colProjJustif, MiseAJour = ThisItem.MiseAJour))}, '
              'If(IsBlank(x), "sans justificatif", x.Nom))')
    tpl = [
        {f'{P}_rectJoEnt': rect(0, 0, PW - 36, 44, '=gPal.Inactif', Visible='=' + ent)},
        {f'{P}_lblJoEnt': lbl(titre, 10, 2, 470, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible='=' + ent)},
        {f'{P}_rectJoFic': rect('LargeurTexte(' + titre[1:] + ', 11, true) + 22', 5, 52, 16, '=gPal.Transparent', BorderColor='=gPal.Chaud',
                                BorderThickness='=1', Visible=f'={ent} && ThisItem.Fictif')},
        {f'{P}_lblJoFic': lbl('="FICTIF"', 'LargeurTexte(' + titre[1:] + ', 11, true) + 22', 5, 52, 16, 8, '=gPal.Chaud', '=FontWeight.Semibold',
                              Align='=Align.Center', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0', Visible=f'={ent} && ThisItem.Fictif')},
        {f'{P}_lblJoEnt2': lbl('="Nature : " & Coalesce(ThisItem.Nature, "vide") & " · " & Coalesce(ThisItem.Par, "auteur non relevé") & '
                               'If(IsBlank(ThisItem.Fichier), "", " · " & ThisItem.Fichier)', 10, 23, 560, 18, 9, '=gPal.Encre2', Wrap='=false', Visible='=' + ent)},
        {f'{P}_imgJoJus': img('=IcoSvg("trombone", gPal.HxEncre2, false)', 586, 14, 14, 14, Visible=f'={ent}')},
        {f'{P}_lblJoJus': lbl('=If(ThisItem.Fictif, "sans justificatif", ' + justif + ')', 604, 2, 146, 40, 9, '=gPal.Encre2', Italic='=true', Wrap='=false',
                              PaddingRight='=0', Visible=f'={ent}')},
        {f'{P}_lblJoChg': lbl('=Coalesce(ThisItem.Champ, "champ non relevé") & " : " & ProjValJournal(ThisItem.Champ, ThisItem.Avant) & " → " & '
                              'ProjValJournal(ThisItem.Champ, ThisItem.Apres)', 10, 2, 730, 22, 11, '=gPal.Encre', Wrap='=false', Visible='=' + lig)},
        {f'{P}_lblJoMotif': lbl('=Coalesce(ThisItem.Motif, "motif non relevé") & If(ThisItem.Fictif, " · exclue de tout calcul", "")', 10, 23, 730, 18, 9,
                                '=gPal.Encre2', Italic='=true', Wrap='=false', Visible='=' + lig, Tooltip='=ThisItem.Motif')},
        {f'{P}_rectJoSep': rect(0, 43, PW - 36, 1, '=gPal.Ligne')},
    ]
    vide = (f'=If(!IsBlank(gProjJournalErreur), "Journal illisible : " & gProjJournalErreur, "Aucune modification réelle enregistrée pour ce projet.")')
    vide2 = (f'="Chaque mise à jour s\'inscrira ici, en un bloc « Mise à jour du jj/mm/aaaa à hh:mm · n changements » : sa nature, son auteur, '
             f'son motif, ses changements (avant → après) et son justificatif." & If({nf} > 0, " La liste contient " & {nf} & If({nf} > 1, " lignes fictives '
             f'pour ce projet : masquées, exclues des calculs.", " ligne fictive pour ce projet : masquée, exclue des calculs."), "")')
    return [
        {f'{P}_galJournal': C('Gallery@2.15.0', {'Items': items, 'X': f'={PX + 18}', 'Y': f'={PY + 278}', 'Width': f'={PW - 36}', 'Height': '=224',
                                                 'TemplateSize': '=44', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                                 'BorderThickness': '=0', 'TabIndex': '=0', 'AccessibleLabel': '="Journal des modifications du projet"',
                                                 'Visible': f'={vis} && CountRows(Self.AllItems) > 0'}, tpl, 'Vertical')},
        {f'{P}_imgJoVide': img('=IcoSvg("journal", gPal.HxEncre2, false)', PX + 22, PY + 292, 18, 18, Visible=f'={vis} && ({nj} = 0 && !locFictif || {nj} + {nf} = 0)')},
        {f'{P}_lblJoVide': lbl(vide, PX + 48, PY + 286, PW - 66, 24, 11, '=If(IsBlank(gProjJournalErreur), gPal.Encre, gPal.Danger)', '=FontWeight.Semibold',
                               Wrap='=false', Visible=f'={vis} && ({nj} = 0 && !locFictif || {nj} + {nf} = 0)')},
        {f'{P}_lblJoVide2': lbl(vide2, PX + 48, PY + 310, PW - 66, 60, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                Visible=f'={vis} && ({nj} = 0 && !locFictif || {nj} + {nf} = 0)')},
    ]


def _justifs(v):
    vis = f'{v} && locOnglet = "justif"'
    nx = f'CountIf(colProjJustif, ProjetId = {PJ}.ID)'
    tpl = [
        {f'{P}_imgJuFic': img('=IcoSvg("fichier", gPal.HxAccentTexte, false)', 8, 12, 18, 18)},
        {f'{P}_lblJuNom': lbl('=Coalesce(ThisItem.Titre, ThisItem.Nom)', 34, 2, 520, 22, 11, '=gPal.AccentTexte', Underline='=true', Wrap='=false')},
        {f'{P}_lblJuMeta': lbl('=ThisItem.Nom & " · déposé le " & Text(ThisItem.Le, "dd/mm/yyyy") & If(IsBlank(ThisItem.MiseAJour), " · rattaché au projet", '
                               '" · rattaché à une mise à jour") & If(IsBlank(ThisItem.Desc), "", " · " & ThisItem.Desc)', 34, 23, 700, 18, 9, '=gPal.Encre2',
                               Wrap='=false', Tooltip='=ThisItem.Desc')},
        {f'{P}_btnJu': bouton(0, 0, PW - 36, 44, '=Launch(ThisItem.Lien)', '="Ouvrir le justificatif " & ThisItem.Nom', Visible='=!IsBlank(ThisItem.Lien)')},
        {f'{P}_rectJuSep': rect(0, 43, PW - 36, 1, '=gPal.Ligne')},
    ]
    vide = ('=If(!IsBlank(gProjJustifErreur), "Justificatifs illisibles : " & gProjJustifErreur, "Aucun justificatif pour ce projet.")')
    vide2 = ('="Tout le monde peut en déposer un (demandé quand un montant monte ou baisse, jamais exigé). Il apparaîtra ici, rangé dans Exports MIHA › '
             'Justificatifs, avec le n° du projet et, s\'il accompagne une mise à jour, sous le bloc de cette mise à jour."')
    return [
        {f'{P}_galJustif': C('Gallery@2.15.0', {'Items': f'=SortByColumns(Filter(colProjJustif, ProjetId = {PJ}.ID), "Le", SortOrder.Descending)',
                                                'X': f'={PX + 18}', 'Y': f'={PY + 278}', 'Width': f'={PW - 36}', 'Height': '=224', 'TemplateSize': '=44',
                                                'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                                'TabIndex': '=0', 'AccessibleLabel': '="Justificatifs du projet"', 'Visible': f'={vis} && {nx} > 0'},
                             tpl, 'Vertical')},
        {f'{P}_imgJuVide': img('=IcoSvg("trombone", gPal.HxEncre2, false)', PX + 22, PY + 292, 18, 18, Visible=f'={vis} && {nx} = 0')},
        {f'{P}_lblJuVide': lbl(vide, PX + 48, PY + 286, PW - 66, 24, 11, '=If(IsBlank(gProjJustifErreur), gPal.Encre, gPal.Danger)', '=FontWeight.Semibold',
                               Wrap='=false', Visible=f'={vis} && {nx} = 0')},
        {f'{P}_lblJuVide2': lbl(vide2, PX + 48, PY + 310, PW - 66, 60, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                Visible=f'={vis} && {nx} = 0')},
    ]


def _dates(v):
    vis = f'{v} && locOnglet = "dates"'
    x0, y0 = PX + 18, PY + 282
    items = (f'=With({{p: {PJ}}}, Table('
             '{Lib: "Début", Val: ProjDate(p.Debut), Alerte: false, Fort: true}, '
             '{Lib: "Fin", Val: ProjDate(p.Fin), Alerte: ProjFinDepassee(p), Fort: true}, '
             '{Lib: "Échéance", Val: If(ProjFinDepassee(p), "Fin dépassée : date à vérifier, ce n\'est pas forcément un retard", '
             'IsBlank(p.Debut) && IsBlank(p.Fin), "Sans dates : compté dans le planning, jamais dessiné", IsBlank(p.Fin), "Fin non renseignée", '
             '!ProjEnCours(p.Phase), "Projet " & Lower(p.Phase), "Fin à venir"), Alerte: ProjFinDepassee(p), Fort: false}, '
             '{Lib: "Suivi budgétaire au", Val: If(IsBlank(p.SuiviAu), "jamais suivi", Text(p.SuiviAu, "dd/mm/yyyy")), Alerte: false, Fort: false}, '
             '{Lib: "Source du suivi", Val: Coalesce(p.Source, "non renseignée"), Alerte: false, Fort: false}))')
    tpl = [
        {f'{P}_lblDaL': lbl('=ThisItem.Lib', 0, 0, 170, 28, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_imgDaAlerte': img('=IcoSvg("alerte", gPal.HxDanger, false)', 172, 6, 16, 16, Visible='=ThisItem.Alerte && !ThisItem.Fort')},
        {f'{P}_lblDaV': lbl('=ThisItem.Val', 'If(ThisItem.Alerte && !ThisItem.Fort, 194, 172)', 0, 'If(ThisItem.Alerte && !ThisItem.Fort, ' + str(PW - 36 - 194) + ', '
                            + str(PW - 36 - 172) + ')', 28, 11, '=If(ThisItem.Alerte, gPal.Danger, gPal.Encre)',
                            '=If(ThisItem.Fort, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', Tooltip='=ThisItem.Val')},
    ]
    return [
        {f'{P}_galDates': C('Gallery@2.15.0', {'Items': items, 'X': f'={x0}', 'Y': f'={y0}', 'Width': f'={PW - 36}', 'Height': '=150', 'TemplateSize': '=30',
                                               'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'Visible': '=' + vis, 'AccessibleLabel': '="Dates et suivi du projet"'}, tpl, 'Vertical')},
        {f'{P}_lblDaNote': lbl('="La phase affichée est celle d\'aujourd\'hui : la liste ne contient aucune date de phase. Début et Fin se changent par « Mettre à jour » '
                               '(nature « Dates du projet ») ; chaque changement est inscrit au journal."', x0, y0 + 156, PW - 36, 44, 9, '=gPal.Encre2',
                               VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible='=' + vis)},
    ]


# ---------------------------------------------------------------------- Scr_ProjMaj : mise à jour (encodeur) et dépôt de justificatif
# Écran à part (préfixe pmj, prévu par le contrat) : Scr_Projets garde le pilotage, la liste et la vue projet ; ici, le projet à gauche
# (valeurs actuelles relues) et le formulaire à droite. Ouvert par Navigate(Scr_ProjMaj, …, {locMajProjet, locMajMode, locMajRetour}).
Q = 'pmj'
QJ = 'LookUp(colProj, Num = locMajProjet)'
M_Q = '!IsBlank(locMajProjet) && !IsBlank(' + QJ + '.Num)'
M_FORM = f'gProjEtat = "pret" && {M_Q} && locMajMode = "maj" && gProjDroit'
M_DEP = f'gProjEtat = "pret" && {M_Q} && locMajMode = "depot"'
CHAMPS_MAJ = [  # (clé contrôle, champ du journal = nom affiché SharePoint, champ colProj, type, libellé, ordre)
    ('Budget', 'Budget TVAC', 'Budget', 'montant', 'Budget TVAC', 1), ('Estim', 'Estimation revue TVAC', 'Estim', 'montant', 'Estimation revue', 2),
    ('Engage', 'Engagé réel TVAC', 'Engage', 'montant', 'Engagé TVAC', 3), ('Facture', 'Facturé TVAC', 'Facture', 'montant', 'Facturé TVAC', 4),
    ('Debut', 'Début', 'Debut', 'date', 'Début', 6), ('Fin', 'Fin', 'Fin', 'date', 'Fin', 7),
]
NAT = 'locMajNature'
CB = f'{NAT} = "Contrôle budgétaire"'


def changements():
    """Table des changements de la saisie en cours (Power Fx) : {Ordre, Champ, Etat, Avant, Apres} ; Etat : inchange, vide, ok, illisible.
    Champ = nom affiché de la colonne SharePoint (écrit tel quel dans « Champ modifié ») ; Avant et Apres en texte brut (point décimal, date ISO).
    Ni « Suivi budgétaire au » ni « Source du suivi » ne sont changés ici (décision prudente : le fichier et sa date vont au journal)."""
    rows = []
    for k, champ, col, typ, _l, o in CHAMPS_MAJ:
        brut = f'ProjBrut(a.{col})' if typ == 'montant' else f'ProjBrutDate(a.{col})'
        rows.append(f'{{Ordre: {o}, Champ: "{champ}", Etat: ProjEtatSaisie({Q}_txt{k}.Text, "{typ}"), Avant: {brut}, '
                    f'Apres: ProjBrutSaisie({Q}_txt{k}.Text, "{typ}")}}')
    rows.insert(4, f'{{Ordre: 5, Champ: "Statut", Etat: If(IsBlank({Q}_ddPhase.Selected.Value) || {Q}_ddPhase.Selected.Value = "inchangée", "inchange", "ok"), '
                   f'Avant: a.Phase, Apres: Coalesce({Q}_ddPhase.Selected.Value, "")}}')
    return f'With({{a: {QJ}}}, Table(' + ', '.join(rows) + '))'


TOUS = changements()
CHG = f'Filter({TOUS}, (Etat = "ok" || Etat = "vide") && Apres <> Avant)'
MANQUE = (f'With({{c: {TOUS}}}, Concat(Filter(Ungroup(Table({{L: Table('
          f'{{t: "nature du changement", k: IsBlank({NAT})}}, '
          f'{{t: "date de l\'événement (jj/mm/aaaa)", k: IsBlank(ProjLitDate({Q}_txtEvt.Text))}}, '
          f'{{t: "motif", k: IsBlank(Trim({Q}_txtMotif.Text))}}, '
          f'{{t: "fichier de contrôle (nature « Contrôle budgétaire »)", k: {CB} && IsBlank(Trim({Q}_txtFichier.Text))}}, '
          f'{{t: "date du fichier illisible (jj/mm/aaaa)", k: !IsBlank(Trim({Q}_txtDateF.Text)) && IsBlank(ProjLitDate({Q}_txtDateF.Text))}}, '
          '{t: "au moins un changement", k: CountRows(Filter(c, (Etat = "ok" || Etat = "vide") && Apres <> Avant)) = 0})}, '
          '{L: ForAll(c As x, {t: x.Champ & " illisible", k: x.Etat = "illisible"})}), L), k), t, ", "))')
LOT = 'Text(Now(), "yyyymmdd-hhmmss-fff")'
# instantané d'une ligne de journal à écrire : tout ce qu'il faut pour l'écrire ou la réécrire (« Réessayer le journal »), sans relire le formulaire
INSTANT = (f'{{Champ: c.Champ, Avant: c.Avant, Apres: c.Apres, Lot: lot, ID: b.ID, Num: b.Num, Site: b.Site, Motif: Trim({Q}_txtMotif.Text), '
           f'Nature: {NAT}, Evt: ProjLitDate({Q}_txtEvt.Text), DateF: ProjLitDate({Q}_txtDateF.Text), Fichier: Trim({Q}_txtFichier.Text)}}')
CHAMPS_INSTANT = ('Champ', 'Avant', 'Apres', 'Lot', 'ID', 'Num', 'Site', 'Motif', 'Nature', 'Evt', 'DateF', 'Fichier')
LIGNE_J = R('{Title: c.Num & " · " & c.Champ, Projet: {Id: c.ID, Value: c.Num}, Site: c.Site, ‹j_champ›: c.Champ, ‹j_avant›: c.Avant, '
            '‹j_apres›: c.Apres, Motif: c.Motif, Nature: {Value: c.Nature}, ‹j_maj›: c.Lot, ‹j_dateevt›: c.Evt, ‹j_datefichier›: c.DateF, '
            '‹j_fichier›: c.Fichier, ‹j_fictif›: false}')


def _val_patch(k, typ, f_col, champ):
    lu = f'ProjLitMontant({Q}_txt{k}.Text)' if typ == 'montant' else f'ProjLitDate({Q}_txt{k}.Text)'
    return f'If(!IsBlank(LookUp(ch, Champ = "{champ}")), If(Lower(Trim({Q}_txt{k}.Text)) = "vide", Blank(), {lu}), f.{f_col})'


PATCH_PROJET = R(
    'Patch(‹LP›, f, {‹p_budget›: ‹vb›, ‹p_estim›: ‹ve›, ‹p_engage›: ‹vg›, ‹p_facture›: ‹vf›, '
    '‹p_statut›: {Value: If(!IsBlank(LookUp(ch, Champ = "Statut")), ‹q›_ddPhase.Selected.Value, f.‹p_statut›.Value)}, ‹p_debut›: ‹vd›, ‹p_fin›: ‹vn›})',
    q=Q, **{n: _val_patch(k, t, SP[c], ch) for n, k, t, c, ch in [
        ('vb', 'Budget', 'montant', 'p_budget', 'Budget TVAC'), ('ve', 'Estim', 'montant', 'p_estim', 'Estimation revue TVAC'),
        ('vg', 'Engage', 'montant', 'p_engage', 'Engagé réel TVAC'), ('vf', 'Facture', 'montant', 'p_facture', 'Facturé TVAC'),
        ('vd', 'Debut', 'date', 'p_debut', 'Début'), ('vn', 'Fin', 'date', 'p_fin', 'Fin')]})
RETOUR_Q = ('Navigate(Scr_Projets, ScreenTransition.None, {locProjet: locMajProjet, locOnglet: "journal", locRetour: locMajRetour, '
            'locMsg: ‹m›, locMsgErr: false})')
# Enregistrer : contrôles ; relecture de l'élément (conflit sur « Modifié ») ; Patch du projet ; une ligne de journal par champ changé, même
# « Mise à jour » ; les lignes refusées restent dans colProjAttente (instantané complet) ; colProj mis à jour depuis l'élément relu.
ENREGISTRER = R(
    '=If(!gProjDroit, UpdateContext({locMajMsg: "Lecture seule : rien n\'a été écrit.", locMajErr: true}), '
    '!IsEmpty(colProjAttente), UpdateContext({locMajMsg: "Des lignes de journal d\'une mise à jour précédente ne sont pas encore écrites : « Réessayer le journal » '
    'd\'abord, pour que le journal reste complet.", locMajErr: true}), '
    '!IsBlank(‹manque›), UpdateContext({locMajMsg: "À compléter : " & ‹manque›, locMajErr: true}), '
    'With({ch: ‹chg›, b: ‹qj›, lot: ‹lot›}, Set(gCharge, "Enregistrement de la mise à jour…"); '
    'IfError(With({f: LookUp(‹LP›, ID = b.ID)}, If(IsBlank(f), UpdateContext({locMajMsg: "Ce projet n\'existe plus dans la « Liste des projets » : rien n\'a été '
    'écrit.", locMajErr: true}); false, '
    'f.‹p_modif› <> locMajLe, UpdateIf(colProj, ID = b.ID, ‹ligne_f›); UpdateContext({locMajLe: f.‹p_modif›, locMajErr: true, '
    'locMajMsg: "Ce projet a été modifié par " & f.‹p_modifpar›.DisplayName & " le " & Text(f.‹p_modif›, "dd/mm/yyyy à hh:mm") & " pendant votre saisie : rien '
    'n\'a été écrit. La colonne « Valeur actuelle » montre maintenant la liste ; vérifiez vos saisies, puis enregistrez de nouveau."}); false, '
    'With({g: ‹patch›, lignes: ForAll(ch As c, ‹instant›)}, UpdateIf(colProj, ID = b.ID, ‹ligne_g›); '
    'ForAll(lignes As c, IfError(Patch(‹LJ›, Defaults(‹LJ›), ‹lj›); true, Collect(colProjAttente, c); false)); ProjOuvrir(b.ID); '
    'If(IsEmpty(colProjAttente), ‹retour›, UpdateContext({locMajErr: true, locMajMsg: "Montants enregistrés dans la liste, mais " & CountRows(colProjAttente) & '
    '" ligne(s) de journal sur " & CountRows(lignes) & " n\'ont pas pu être écrites : le journal est incomplet. « Réessayer le journal » les écrit de nouveau."})); '
    'true))), UpdateContext({locMajErr: true, locMajMsg: "Enregistrement impossible : rien n\'a été écrit dans la liste. Détail : " & FirstError.Message}); false); '
    'Set(gCharge, "")))',
    manque=MANQUE, chg=CHG, qj=QJ, lot=LOT, patch=PATCH_PROJET, instant=INSTANT, lj=LIGNE_J, ligne_f=PREC.replace('s.', 'f.'),
    ligne_g=PREC.replace('s.', 'g.'),
    retour=R(RETOUR_Q, m='"Mise à jour enregistrée : " & CountRows(ch) & If(CountRows(ch) > 1, " changements, inscrits au journal", " changement, inscrit au journal") '
                         '& " (Mise à jour du " & Text(Now(), "dd/mm/yyyy à hh:mm") & ")."'))
REJOUER = R(
    '=With({att: colProjAttente}, Set(gCharge, "Écriture du journal…"); '
    'With({res: ForAll(att As c, {‹champs›, Ok: IfError(Patch(‹LJ›, Defaults(‹LJ›), ‹lj›); true, false)})}, '
    'ClearCollect(colProjAttente, ForAll(Filter(res, !Ok) As c, {‹champs›}))); ForAll(Distinct(att, ID) As d, ProjOuvrir(d.Value)); '
    'UpdateContext({locMajErr: !IsEmpty(colProjAttente), locMajMsg: If(IsEmpty(colProjAttente), "Journal complété : toutes les lignes de la mise à jour sont écrites.", '
    'CountRows(colProjAttente) & " ligne(s) de journal toujours non écrites. Réessayez, ou signalez-le à l\'administrateur de MIHA.")}); Set(gCharge, ""))',
    champs=', '.join(f'{k}: c.{k}' for k in CHAMPS_INSTANT), lj=LIGNE_J)


def _carte_projet():
    """Colonne gauche : le projet tel qu'il est dans la liste (valeurs relues), rappel des règles d'écriture."""
    v = f'=gProjEtat = "pret" && {M_Q}'
    x0, y0, w = TX, TY, TW
    lignes = (f'=With({{p: {QJ}}}, Table('
              '{Lib: "Budget TVAC", Val: ProjMontant(p.Budget), Vide: IsBlank(p.Budget)}, '
              '{Lib: "Estimation revue TVAC", Val: ProjMontant(p.Estim), Vide: IsBlank(p.Estim)}, '
              '{Lib: "Engagé réel TVAC", Val: ProjMontant(p.Engage), Vide: IsBlank(p.Engage)}, '
              '{Lib: "Facturé TVAC", Val: ProjMontant(p.Facture), Vide: IsBlank(p.Facture)}, '
              '{Lib: "Début", Val: ProjDate(p.Debut), Vide: IsBlank(p.Debut)}, '
              '{Lib: "Fin", Val: ProjDate(p.Fin), Vide: IsBlank(p.Fin)}, '
              '{Lib: "Suivi budgétaire au", Val: If(IsBlank(p.SuiviAu), "jamais suivi", Text(p.SuiviAu, "dd/mm/yyyy")), Vide: IsBlank(p.SuiviAu)}))')
    tpl = [
        {f'{Q}_rectCaL': rect(0, 31, w - 36, 1, '=gPal.Ligne')},
        {f'{Q}_lblCaL': lbl('=ThisItem.Lib', 0, 0, 200, 31, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{Q}_lblCaV': lbl('=ThisItem.Val', 200, 0, w - 236, 31, 11, f'=If(ThisItem.Vide, {VIDE_COUL}, gPal.Encre)', Italic='=ThisItem.Vide',
                            Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
    ]
    return [
        {f'{Q}_rectCarte': rect(x0, y0, w, TH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{Q}_lblCaNum': lbl(f'="Projet " & {QJ}.Num', x0 + 18, y0 + 12, 300, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaInt': lbl(f'={QJ}.Intitule', x0 + 18, y0 + 32, w - 36, 52, 13, '=gPal.Encre', '=FontWeight.Semibold', VerticalAlign='=VerticalAlign.Top',
                              PaddingTop='=0', Visible=v, Tooltip=f'={QJ}.Intitule')},
        {f'{Q}_imgCaCrans': img(f'=ProjCransSvg({QJ}.Phase, gPal.HxAccentTexte, gPal.HxTraitFort)', x0 + 18, y0 + 96, 37, 8,
                                AccessibleLabel=f'=ProjCransTexte({QJ}.Phase)', Visible=v)},
        {f'{Q}_lblCaPhase': lbl(f'={QJ}.Phase & "   N° FM " & Coalesce({QJ}.FM, "non renseigné") & If(ProjFmProvisoire({QJ}.FM), " (provisoire)", "")',
                                x0 + 60, y0 + 90, w - 78, 20, 10, '=gPal.Encre', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaLieu': lbl(f'=ProjSiteNom({QJ}.Site) & " · " & ProjSiteSous({QJ}.Site) & If(IsBlank({QJ}.Bassin), "", " · Bassin " & {QJ}.Bassin)',
                               x0 + 18, y0 + 112, w - 36, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaT': lbl('="Valeurs actuelles dans la « Liste des projets »"', x0 + 18, y0 + 146, w - 36, 22, 11, '=gPal.Encre', '=FontWeight.Semibold',
                            Wrap='=false', Visible=v)},
        {f'{Q}_galCarte': C('Gallery@2.15.0', {'Items': lignes, 'X': f'={x0 + 18}', 'Y': f'={y0 + 170}', 'Width': f'={w - 36}', 'Height': f'={7 * 32}',
                                               'TemplateSize': '=32', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': v, 'AccessibleLabel': '="Valeurs actuelles du projet"'}, tpl, 'Vertical')},
        {f'{Q}_lblCaLu': lbl(f'="Relues le " & Text(gProjLu, "dd/mm/yyyy à hh:mm") & " ; la ligne est relue encore au moment d\'enregistrer : si quelqu\'un l\'a '
                             'changée entre-temps, rien n\'est écrit et vous le voyez."', x0 + 18, y0 + 404, w - 36, 48, 9, '=gPal.Encre2',
                             VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_lblCaQui': lbl('="Qui écrit : ceux qui peuvent modifier la « Liste des projets » et écrire au journal. Les seuils des points d\'attention se changent '
                              'ailleurs (Paramètres, administrateurs). Aujourd\'hui, les groupes SharePoint ne sont pas encore créés : ces droits sont ceux du '
                              'site masterplan."', x0 + 18, y0 + 460, w - 36, 72, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                              Visible=v)},
        {f'{Q}_lblCaIntrouvable': lbl('="Projet " & locMajProjet & " introuvable dans la « Liste des projets » : rien n\'est affiché, rien ne peut être écrit."',
                                      x0 + 18, y0 + 12, w - 36, 60, 11, '=gPal.Danger', VerticalAlign='=VerticalAlign.Top',
                                      Visible=f'=gProjEtat = "pret" && !({M_Q})')},
    ]


def _formulaire():
    v = '=' + M_FORM
    x0, y0 = PX, PY
    champ = lambda nom, x, y, w, h=30, **kw: {f'{Q}_txt{nom}': C('Classic/TextInput@2.3.2', {  # noqa: E731
        'Default': '=""', 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'Font': miha.FONT, 'Size': '=11', 'Fill': '=gPal.Fond',
        'Color': '=gPal.Encre', 'BorderColor': '=' + BORD_CHAMP, 'BorderThickness': '=1', 'HoverBorderColor': '=gPal.Encre2', 'FocusedBorderColor': '=gPal.Focus',
        'FocusedBorderThickness': '=2', 'DelayOutput': '=false', 'TabIndex': '=0', 'PaddingLeft': '=8', 'Visible': v, **kw})}
    date_ko = f'If(!IsBlank(Trim(Self.Text)) && IsBlank(ProjLitDate(Self.Text)), gPal.Danger, {BORD_CHAMP})'
    ch = [
        {f'{Q}_rectForm': rect(x0, y0, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{Q}_lblFT': lbl('="Mettre à jour"', x0 + 18, y0 + 8, 200, 30, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false',
                           Visible=v)},
        {f'{Q}_lblFSous': lbl('="Une seule mise à jour : même nature, même motif, même heure pour chaque champ changé."', x0 + 200, y0 + 8,
                              572, 30, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_rectFSep': rect(x0, y0 + 44, PW, 1, '=gPal.Trait', Visible=v)},
        {f'{Q}_lblFichierL': lbl('="Fichier de contrôle budgétaire" & If(' + CB + ', "  requis", "")', x0 + 18, y0 + 52, 300, 18, 9, '=gPal.Encre2',
                                 Wrap='=false', Visible=v)},
        champ('Fichier', x0 + 18, y0 + 70, 300, Default='=Coalesce(locMajFichier, "")', HintText='="nom du fichier de contrôle"', MaxLength='=255',
              AccessibleLabel='="Fichier de contrôle budgétaire, requis pour la nature Contrôle budgétaire"'),
        {f'{Q}_lblDateFL': lbl('="Date du fichier"', x0 + 330, y0 + 52, 130, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        champ('DateF', x0 + 330, y0 + 70, 130, HintText='="jj/mm/aaaa"', AccessibleLabel='="Date du fichier de contrôle, jj/mm/aaaa"', BorderColor='=' + date_ko),
        {f'{Q}_lblEvtL': lbl('="Date de l\'événement  requise"', x0 + 472, y0 + 52, 200, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        champ('Evt', x0 + 472, y0 + 70, 140, HintText='="jj/mm/aaaa"', AccessibleLabel='="Date de l\'événement, requise, jj/mm/aaaa"', BorderColor='=' + date_ko),
    ] + lien('Repris', x0 + 622, y0 + 70, 150, 30, '="Reprendre le fichier"',
             f'=UpdateContext({{locMajFichier: Trim(First(Split({QJ}.Source, " · ")).Value)}}); Reset({Q}_txtFichier)',
             f'="Reprendre le fichier du dernier suivi : " & {QJ}.Source', pre=Q, Visible=f'{v} && !IsBlank({QJ}.Source)')
    ch += [{f'{Q}_lblNatL': lbl('="Nature du changement  requise · une seule pour toute la mise à jour"', x0 + 18, y0 + 108, 600, 18, 9, '=gPal.Encre2',
                                Wrap='=false', Visible=v)}]
    sel = f'{NAT} = ThisItem.Nom'
    tpl_n = [
        {f'{Q}_rectNat': rect(0, 0, 244, 30, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                              BorderThickness=f'=If({sel}, 2, 1)')},
        {f'{Q}_imgNat': img(f'=RadioSvg({sel}, gPal.HxAccentTexte, gPal.HxEncre2)', 8, 7, 16, 16)},
        {f'{Q}_lblNat': lbl('=ThisItem.Nom', 30, 0, 210, 30, 10, '=gPal.Encre', f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false',
                            Tooltip='=ThisItem.Aide')},
        {f'{Q}_btnNat': bouton(0, 0, 244, 30, f'=UpdateContext({{{NAT}: ThisItem.Nom}})', f'="Nature : " & ThisItem.Nom & ", " & ThisItem.Aide & If({sel}, ", choisie", "")')},
    ]
    ch += [{f'{Q}_galNat': C('Gallery@2.15.0', {'Items': '=ProjNatures', 'X': f'={x0 + 18}', 'Y': f'={y0 + 128}', 'Width': f'={3 * 252}', 'Height': '=68',
                                                'TemplateSize': '=34', 'TemplatePadding': '=0', 'WrapCount': '=3', 'ShowScrollbar': '=false',
                                                'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': v, 'TabIndex': '=0',
                                                'AccessibleLabel': '="Nature du changement, requise"'}, tpl_n, 'Vertical')}]
    ch += [
        {f'{Q}_lblH1': lbl('="Champ"', x0 + 18, y0 + 200, 120, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_lblH2': lbl('="Valeur actuelle"', x0 + 150, y0 + 200, 120, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
        {f'{Q}_lblH3': lbl('="Nouvelle valeur"', x0 + 282, y0 + 200, 170, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
    ]
    rangs = [(k, l, col, typ) for k, _c, col, typ, l, _o in CHAMPS_MAJ]
    rangs.insert(4, ('Phase', 'Phase (statut)', 'Phase', 'phase'))
    for i, (k, nom, col, typ) in enumerate(rangs):
        y = y0 + 220 + i * 34
        actu = {'phase': f'{QJ}.Phase', 'date': f'ProjDate({QJ}.{col})', 'montant': f'If(IsBlank({QJ}.{col}), "vide", ProjEur({QJ}.{col}))'}[typ]
        vide_actu = 'false' if typ == 'phase' else f'IsBlank({QJ}.{col})'
        ch += [
            {f'{Q}_lblL{i}': lbl(f'="{nom}"', x0 + 18, y, 130, 32, 10, '=gPal.Encre', Wrap='=false', Visible=v)},
            {f'{Q}_lblA{i}': lbl('=' + actu, x0 + 150, y, 120, 32, 10, f'=If({vide_actu}, {VIDE_COUL}, gPal.Encre)', Italic=f'={vide_actu}', Align='=Align.Right',
                                 Wrap='=false', PaddingRight='=0', Visible=v)},
        ]
        if typ == 'phase':
            ch.append({f'{Q}_ddPhase': C('Classic/DropDown@2.3.1', {
                'Items': '=Ungroup(Table({L: Table({Value: "inchangée"})}, {L: ForAll(ProjStatuts As s, {Value: s.Value})}), L)', 'Default': '="inchangée"',
                'X': f'={x0 + 282}', 'Y': f'={y + 1}', 'Width': '=170', 'Height': '=30', 'Font': miha.FONT, 'Size': '=10', 'Fill': '=gPal.Fond',
                'Color': '=gPal.Encre', 'BorderColor': '=' + BORD_CHAMP, 'BorderThickness': '=1', 'ChevronBackground': '=gPal.Fond', 'ChevronFill': '=gPal.Encre',
                'AccessibleLabel': '="Nouvelle phase (statut) : inchangée par défaut"', 'TabIndex': '=0', 'Visible': v})})
        else:
            ch.append(champ(k, x0 + 282, y + 1, 170, HintText='="inchangée"' if typ == 'date' else '="inchangé"',
                            AccessibleLabel=f'="{nom}, nouvelle valeur, ' + ('jj/mm/aaaa' if typ == 'date' else 'en euros TVAC') +
                            '. Laissé vide : inchangé ; le mot vide efface la valeur."', Align='=Align.Right' if typ == 'montant' else '=Align.Left',
                            PaddingRight='=10', BorderColor=f'=If(ProjEtatSaisie(Self.Text, "{typ}") = "illisible", gPal.Danger, {BORD_CHAMP})'))
    ch += [
        {f'{Q}_lblMotifL': lbl('="Motif  requis"', x0 + 472, y0 + 200, 300, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        champ('Motif', x0 + 472, y0 + 220, 300, 72, Mode='=TextMode.MultiLine', HintText='="Pourquoi ce changement ?"', AccessibleLabel='="Motif, requis"',
              MaxLength='=2000'),
        {f'{Q}_lblJusL': lbl('="Justificatif · demandé si un montant monte ou baisse, jamais exigé"', x0 + 472, y0 + 294, 300, 34, 9, '=gPal.Encre2',
                             VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_rectJus': rect(x0 + 472, y0 + 328, 300, 70, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                              BorderStyle='=BorderStyle.Dashed', Visible=v)},
        {f'{Q}_imgJus': img('=IcoSvg("trombone", gPal.HxEncre2, false)', x0 + 484, y0 + 340, 16, 16, Visible=v)},
        {f'{Q}_lblJus': lbl('="Le dépôt depuis MIHA n\'est pas encore installé (flux absent) : aucun fichier n\'est joint. L\'enregistrement n\'en dépend pas."',
                            x0 + 506, y0 + 334, 260, 60, 9, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_lblRappel': lbl('="L\'« avant » est relu dans la liste au moment d\'enregistrer. Un vide reste vide : il n\'est jamais écrit 0 €. Chaque changement '
                               'est inscrit au journal à votre nom. Tapez « vide » pour effacer une valeur. Quitter cet écran abandonne la saisie."', x0 + 472, y0 + 402, 300, 82, 9, '=gPal.Encre2',
                               VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_rectPied': rect(x0, y0 + 486, PW, 1, '=gPal.Trait', Visible=v)},
        {f'{Q}_lblRes': lbl(f'=With({{n: CountRows({CHG})}}, If(n = 0, "Aucun changement", n & If(n > 1, " changements · " & n & " lignes de journal", '
                            '" changement · 1 ligne de journal")))', x0 + 18, y0 + 492, 520, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                            Visible=f'{v} && IsBlank(locMajMsg)')},
        {f'{Q}_lblManque': lbl(f'=With({{m: {MANQUE}}}, If(IsBlank(m), "Prêt à enregistrer.", "À compléter : " & m))', x0 + 18, y0 + 514, 540, 70, 9,
                               f'=If(IsBlank({MANQUE}), gPal.Succes, gPal.Danger)', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Live='=Live.Polite',
                               Visible=f'{v} && IsBlank(locMajMsg)')},
        {f'{Q}_lblCompteRendu': lbl('=locMajMsg', x0 + 18, y0 + 492, 540, 92, 10, '=If(locMajErr, gPal.Danger, gPal.Encre)', VerticalAlign='=VerticalAlign.Top',
                            PaddingTop='=0', Live='=Live.Assertive', Visible=f'{v} && !IsBlank(locMajMsg)')},
    ]
    ch += btn_cadre('Rejouer', x0 + 386, y0 + 548, 170, 36, '="Réessayer le journal"', REJOUER, '="Réessayer d\'écrire les lignes de journal manquantes"',
                    ico='actualiser', pre=Q, Visible=f'=gProjEtat = "pret" && !IsEmpty(colProjAttente)')
    ch += btn_cadre('Annuler', x0 + 566, y0 + 548, 92, 36, '="Annuler"', '=' + R(RETOUR_Q, m='""'), '="Annuler la mise à jour et revenir au projet"', pre=Q,
                    Visible=v)
    ch += btn_cadre('Enregistrer', x0 + 664, y0 + 548, 108, 36, '="Enregistrer"', ENREGISTRER, '="Enregistrer la mise à jour et l\'inscrire au journal"',
                    plein=True, actif=f'IsBlank({MANQUE}) && IsEmpty(colProjAttente)', pre=Q, Visible=v)
    # sans droit d'écriture : pas de formulaire, l'explication
    ch += [
        {f'{Q}_imgSansDroit': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', x0 + 18, y0 + 62, 18, 18,
                                  Visible=f'=gProjEtat = "pret" && {M_Q} && locMajMode = "maj" && !gProjDroit')},
        {f'{Q}_lblSansDroit': lbl('="Lecture seule : la mise à jour est réservée à ceux qui peuvent modifier la « Liste des projets » et écrire au journal. Rien ne '
                                  'peut être écrit depuis ce compte. Le dépôt d\'un justificatif, lui, est ouvert à tous."', x0 + 44, y0 + 56, PW - 62, 60, 11,
                                  '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                  Visible=f'=gProjEtat = "pret" && {M_Q} && locMajMode = "maj" && !gProjDroit')},
    ]
    return ch


def _depot():
    v = '=' + M_DEP
    x0, y0 = PX, PY
    return [
        {f'{Q}_lblDeT': lbl('="Déposer un justificatif"', x0 + 18, y0 + 8, 300, 30, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                            Wrap='=false', Visible=v)},
        {f'{Q}_rectDeSep': rect(x0, y0 + 44, PW, 1, '=gPal.Trait', Visible=v)},
        {f'{Q}_rectDeZone': rect(x0 + 18, y0 + 60, 560, 96, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                                 BorderStyle='=BorderStyle.Dashed', Visible=v)},
        {f'{Q}_imgDeZone': img('=IcoSvg("trombone", gPal.HxEncre2, false)', x0 + 36, y0 + 98, 20, 20, Visible=v)},
        {f'{Q}_lblDeZone': lbl('="Le flux de dépôt n\'est pas encore installé : MIHA ne peut pas encore recevoir de fichier. Rien n\'a été déposé."', x0 + 68, y0 + 72,
                               496, 72, 11, '=gPal.Encre', '=FontWeight.Semibold', Live='=Live.Polite', Visible=v)},
        {f'{Q}_lblDeQuand': lbl('="Quand il sera installé"', x0 + 18, y0 + 172, 560, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{Q}_lblDeTexte': lbl('="Tout le monde pourra déposer ici un devis, un avenant, une facture ou un courrier qui explique un montant. Le fichier sera rangé dans '
                                'Exports MIHA › Justificatifs › n° du projet, avec le n° du projet, la date du document et votre nom. Déposer un justificatif ne change '
                                'aucun montant et n\'écrit rien au journal. Il est demandé, jamais exigé."', x0 + 18, y0 + 196, 560, 92, 10, '=gPal.Encre2',
                                VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
    ] + btn_cadre('DeRetour', x0 + 18, y0 + 300, 170, 36, '="Revenir au projet"', '=' + R(RETOUR_Q, m='""'), '="Revenir au projet"', ico='retour', pre=Q,
                  Visible=v)


def scr_projmaj():
    titre = '=If(locMajMode = "depot", "Déposer un justificatif", "Mettre à jour") & " · projet " & locMajProjet'
    ch = [
        {f'{Q}_lblTitre': lbl(titre, 72, 62, 900, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{Q}_lblSous': lbl(f'=If(IsBlank({QJ}.Num), "", {QJ}.Intitule)', 72, 98, 900, 22, 11, '=gPal.Encre2', Wrap='=false')},
    ] + btn_cadre('Retour', 1132, 68, 218, 36, '="Revenir au projet"', '=' + R(RETOUR_Q, m='""'), '="Revenir au projet sans enregistrer"', ico='retour', pre=Q)
    ch += [{f'{Q}_rectEtat': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible='=gProjEtat <> "pret"')},
           {f'{Q}_lblEtat': lbl('=If(gProjEtat = "erreur", "Lecture impossible : " & gProjErreur & " Rien ne peut être écrit.", "Lecture de la « Liste des projets »…")',
                                PX + 18, PY + 18, PW - 36, 80, 11, '=If(gProjEtat = "erreur", gPal.Danger, gPal.Encre)', VerticalAlign='=VerticalAlign.Top',
                                Live='=Live.Polite', Visible='=gProjEtat <> "pret"')}]
    ch += _carte_projet() + _formulaire() + _depot()
    ch = insecables(ch)
    fil = [('"Projets"', '=' + R(RETOUR_Q, m='""')), ('locMajProjet', '=' + R(RETOUR_Q, m='""')),
           ('If(locMajMode = "depot", "Déposer un justificatif", "Mettre à jour")', None)]
    ch += statut(Q, 32, 128) + T20.entete_module(Q, fil) + T20.rail_module(Q, 'Scr_ProjMaj')
    resets = '; '.join(f'Reset({Q}_txt{k})' for k in ('Fichier', 'DateF', 'Evt', 'Motif', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin'))
    vis = T.ecran_vis('Set(gRail, false)', 'ProjetsCharger(false)',
                      f'UpdateContext({{locMajNature: "", locMajMsg: "", locMajErr: false, locMajFichier: "", locMajLe: {QJ}.Le}})',
                      resets, f'Reset({Q}_ddPhase)')
    ecran = T20._voile('Scr_ProjMaj', Q, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return miha.emit_screen('Scr_ProjMaj', ecran)


# ---------------------------------------------------------------------- export : panneau aux 5 états (lus dans « Journal des exports »)
def _export():
    v = '=locExport'
    x0, y0, w = 934, 110, 416
    e = 'gProjExport'
    st = f'If(IsBlank({e}), "", {e}.Statut)'
    titre = (f'=Switch({st}, "Prêt", "Classeur prêt", "À vérifier", "Classeur à vérifier", "Erreur", "Export en erreur", "En cours", "Export en cours", '
             '"Exporter le classeur")')
    texte = (f'=With({{t: {EN_COURS}}}, Switch({st}, '
             f'"En cours", "Étape " & Coalesce({e}.Etape, "non indiquée") & " · lancé par " & {e}.Par & " le " & Text({e}.Le, "dd/mm/yyyy à hh:mm") & ". Vous pouvez '
             'continuer à travailler : ce panneau se met à jour seul.", '
             f'"Prêt", Coalesce({e}.Controle, "Contrôle non renseigné par le flux.") & " Lancé par " & {e}.Par & " le " & Text({e}.Le, "dd/mm/yyyy à hh:mm") & ", '
             'dont le nom figure sur la page de garde.", '
             f'"À vérifier", "Le classeur est produit, mais son contrôle trouve un écart avec MIHA. " & Coalesce({e}.Controle, "Détail non renseigné.") & '
             '" Ni le classeur ni le PDF ne sont envoyés par mail.", '
             f'"Erreur", "Le flux n\'a pas abouti : rien n\'a été diffusé. " & Coalesce({e}.Message, ""), '
             '"Un seul classeur : tout le groupe, A4 imprimable, avec son PDF, à votre nom. " & CountRows(t) & " projets en cours, " & '
             'If(CountIf(t, !IsBlank(SuiviAu)) = 0, "aucun suivi daté.", "suivi le plus récent au " & Text(Max(t, SuiviAu), "dd/mm/yyyy") & ".")))')
    flux = ('="Lancer un export depuis MIHA n\'est pas encore possible : le flux d\'export n\'est pas installé. Ce panneau montre l\'état du dernier export '
            'lancé à votre nom (en cours, prêt, à vérifier, erreur), lu dans le « Journal des exports »."')
    ancien = (f'=If(IsBlank({e}), If(IsBlank(gProjExportErreur), "Aucun export lancé à votre nom.", "Journal des exports illisible : " & gProjExportErreur), '
              f'"Dernier export : " & Text({e}.Le, "dd/mm/yyyy à hh:mm") & " (" & Lower({e}.Statut) & ")")')
    ch = [
        {f'{P}_imgExVoile': img('=""', 56, 56, W - 56, 712, Visible=v, OnSelect='=UpdateContext({locExport: false})', TabIndex='=-1',
                                AccessibleLabel='="Fermer le panneau d\'export"')},
        {f'{P}_rectExFond': rect(x0, y0, w, 300, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=v)},
        {f'{P}_lblExT': lbl(titre, x0 + 18, y0 + 10, 320, 30, 13, f'=Switch({st}, "À vérifier", gPal.Alerte, "Erreur", gPal.Danger, gPal.Encre)', '=FontWeight.Semibold',
                            Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', Visible=v)},
        {f'{P}_imgExFermer': img('=IcoSvg("fermer", gPal.HxEncre2, false)', x0 + w - 34, y0 + 17, 16, 16, Visible=v)},
        {f'{P}_btnExFermer': bouton(x0 + w - 42, y0 + 8, 32, 32, '=UpdateContext({locExport: false})', '="Fermer le panneau d\'export"', Visible=v)},
        {f'{P}_rectExSep': rect(x0, y0 + 48, w, 1, '=gPal.Trait', Visible=v)},
        {f'{P}_lblExTexte': lbl(texte, x0 + 18, y0 + 58, w - 36, 74, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
    ]
    ch += lien('ExClasseur', x0 + 18, y0 + 136, 180, 30, '="Ouvrir le classeur Excel"', f'=Launch({e}.Classeur)', '="Ouvrir le classeur Excel"',
               Visible=f'{v} && {st} in ["Prêt", "À vérifier"] && !IsBlank({e}.Classeur)')
    ch += lien('ExPDF', x0 + 210, y0 + 136, 150, 30, '="Ouvrir le PDF"', f'=Launch({e}.PDF)', '="Ouvrir le PDF du même classeur"',
               Visible=f'{v} && {st} = "Prêt" && !IsBlank({e}.PDF)')
    ch += [
        {f'{P}_rectExFlux': rect(x0 + 18, y0 + 174, w - 36, 74, '=gPal.Transparent', BorderColor='=gPal.Chaud', BorderThickness='=1', Visible=v)},
        {f'{P}_rectExPoint': rect(x0 + 30, y0 + 186, 8, 8, '=gPal.Chaud', Visible=v)},
        {f'{P}_lblExFlux': lbl(flux, x0 + 46, y0 + 178, w - 72, 66, 9, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{P}_lblExAncien': lbl(ancien, x0 + 18, y0 + 256, w - 120, 32, 9, '=If(IsBlank(gProjExportErreur), gPal.Encre2, gPal.Danger)', Wrap='=false', Visible=v)},
    ] + lien('ExRelire', x0 + w - 98, y0 + 258, 80, 28, '="Actualiser"', '=ProjExportLire()', '="Relire l\'état du dernier export"', align='Align.Right',
             Visible=v)
    ch += [{f'{P}_tmrExport': C('Timer@2.1.0', {'Duration': '=5000', 'Start': f'=locExport && {st} = "En cours"', 'AutoStart': '=false', 'Repeat': '=true',
                                                'OnTimerEnd': '=ProjExportLire()', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})}]
    return ch


# ---------------------------------------------------------------------- assemblage
def scr_projets():
    ch = _haut() + _tableau() + [{f'{P}_rectPanneau': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')}]
    ch += _etats() + _groupe() + _liste() + _vue() + _export()
    ch = insecables(ch)
    court = 'If(!IsBlank(gProj.Regle) && IsBlank(gProj.Site) && IsBlank(gProj.Bassin), "Point " & gProj.Regle, ProjPorteeNom(gProj.Site, gProj.Bassin, gProj.Regle))'
    portee = (f'If(!IsBlank(locProjet), Switch(locRetour, "planning", "Planning", "atlas", "Atlas", "file", "File de travail", {court}) & " · " & locProjet, '
              f'{court})')
    fil = [('"Projets"', '=UpdateContext({locProjet: "", locRetour: ""}); Set(gProj, Patch(gProj, {Site: "", Bassin: "", Regle: ""}))'),
           ('"Pilotage"', '=UpdateContext({locProjet: "", locRetour: ""}); Set(gProj, Patch(gProj, {Site: "", Bassin: "", Regle: ""}))'),
           (portee, None)]
    ch += statut(P, 32, 128) + T20.entete_module(P, fil) + T20.rail_module(P, 'Scr_Projets')
    vis = T.ecran_vis('Set(gRail, false)',
                      'UpdateContext({locExport: false, locMesure: Coalesce(locMesure, "engage"), '
                      'locOnglet: Coalesce(locOnglet, "journal"), locFictif: false})',
                      'ProjetsCharger(false)', 'Set(gProj, Patch(gProj, {Vue: "pilotage"}))', 'ProjExportLire()',
                      f'If(!IsBlank(locProjet), With({{p: {PJ}}}, If(IsBlank(p), false, ProjOuvrir(p.ID))))')
    ecran = T20._voile('Scr_Projets', P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis,
                                                         'OnHidden': '=UpdateContext({locProjet: "", locRetour: "", locExport: false, locMsg: ""})'},
                                          'Children': ch})
    return miha.emit_screen('Scr_Projets', ecran)


def nouveaux():
    return [('Scr_Projets', scr_projets()), ('Scr_ProjMaj', scr_projmaj())]
