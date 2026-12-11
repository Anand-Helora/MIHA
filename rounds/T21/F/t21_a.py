"""MIHA, T21, table A, version 3 (tour 3, finale) : module Projets, lot 2 « Pilotage, vue projet, mise à jour, export ».

Version 2 : arbitrage rounds/T21/X/ARBITRAGE_1.md appliqué (barre de vues et ProjSites uniques pour A et B, « non renseigné »
partout, HEL · hors bassin, aucun seuil en dur, panneau Groupe dans l'ordre points d'attention / montants / phases, point ouvert
avec le montant de sa règle, bases des taux, écart net décomposé, fraîcheur du suivi partagée, export honnête, vue projet qui dit
son origine, date du fichier requise, ProjLimiteLignes = 2000) ; remarques des experts (F*, D*) et de la revue de B (R*) traitées
comme le dit PROPOSITION.md.
Version 3 : arbitrage rounds/T21/X/ARBITRAGE_2.md (essai réel dans Studio : « Description du justificatif » ; une écriture par montant
et ProjEcartTexte partagé avec B ; marqueur « A 1 » au lieu de l'orange ; allègement ; fraîcheur par portée ; rapprochement nuancé par la
date du suivi ; colonne du tableau qui suit le point ouvert ; intitulés lisibles).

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
                              (fonction partagée avec la table B, arbitrage 2) ; lue_relire(P) : « Liste lue le … · Relire » au même
                              endroit sur les quatre écrans (D10).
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


def bouton(*a, **kw):
    """10/12 (Anand) : surface de clic posée au-dessus du texte : survol et appui en voile semi-transparent (miha.SURVOL / miha.APPUI),
    jamais le fond opaque gPal.Survol qui cachait la ligne (points d'attention, onglets de phase, natures, etc.)."""
    kw.setdefault('HoverFill', miha.SURVOL)
    kw.setdefault('PressedFill', miha.APPUI)
    return miha.bouton(*a, **kw)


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
    # « Exports MIHA » a deux colonnes affichées « Description » (native et DescriptionDoc) : l'arbitre a renommé la seconde (Studio, 10/12)
    'x_desc': "'Description du justificatif'",
    'e_etape': "'Étape'", 'e_controle': "'Contrôle'", 'e_par': "'Lancé par'", 'e_email': "'Adresse du lanceur'", 'e_nb': "'Projets exportés'",
    'e_suivi': "'Suivi budgétaire au'", 'e_lues': "'Données lues le'",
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
         ('CHW', 'Warquignies', 'Boussu', 'Ouest'), ('LNI', 'Labo de Nimy', 'Nimy', 'Ouest'), ('HEL', 'HEL · hors bassin', '', '')]
# HEL : libellé de l'arbitrage 5 (« Groupe HELORA » n'est jamais le nom de l'entité ; le total s'appelle « Total HELORA »).
PHASES = ['Faisabilité', 'Programmation', 'Projet', 'Exécution']          # ordre du cycle = crans 1 à 4 ; Clôturé = 5 (crans pleins)
STATUTS = ['Idée', 'Faisabilité', 'Programmation', 'Projet', 'Exécution', 'Clôturé', 'Annulé', 'Suspendu']   # relevé T17 (colonne Statut)
NATURES = [  # rounds/T18/A/PROPOSITION.md §7, rounds/T18/C/SCHEMA_SHAREPOINT.md §4 (6 valeurs, ordre de la colonne Choix)
    ('Contrôle budgétaire', "report d'un fichier de contrôle, sans décision nouvelle"),
    ('Révision de montant', 'le montant change vraiment : nouvelle estimation, budget revu'),
    ("Correction d'encodage", 'faute de frappe ou mauvaise ligne : jamais comptée comme une évolution'),
    ('Changement de phase', "passage d'une phase à l'autre, avec ses dates de Début et de Fin s'il y a lieu"),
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
        # lignes du tableau des hôpitaux (ordre fixe de T17 : une ligne ne saute jamais sous le doigt) ; Retrait : hôpital d'un bassin
        # (liste des hôpitaux du planning et de la file : même ordre, même retrait, D16 / F15)
        'ProjTableau = Table(\n  ' + ',\n  '.join(
            '{Type: %s, Code: %s, Nom: %s, Retrait: %s}' % (fx_str(t), fx_str(c), fx_str(n), 'true' if r else 'false') for t, c, n, r in
            [('bassin', 'Est', 'Bassin Est', False)] + [('site', c, n, True) for c, n, v, b in SITES if b == 'Est'] + [('bassin', 'Ouest', 'Bassin Ouest', False)]
            + [('site', c, n, True) for c, n, v, b in SITES if b == 'Ouest'] + [('site', c, n, False) for c, n, v, b in SITES if not b]
            + [('total', '', 'Total HELORA', False)]) + '\n);',
    ]


# ====================================================================== App.Formulas : fonctions
VAL = 'Switch(champ, "Budget", Budget, "Estim", Estim, "Engage", Engage, "Facture", Facture)'
UDF = [
    # --- types : une ligne de colProj (contrat commun) ; passer un enregistrement de colProj tel quel (sans AddColumns)
    'TProj := Type({ID: Number, Num: Text, FM: Text, Intitule: Text, Phase: Text, Site: Text, Bassin: Text, Budget: Number, Estim: Number, '
    'Engage: Number, Facture: Number, Debut: Date, Fin: Date, SuiviAu: Date, Source: Text, Le: DateTime});',
    'TProjs := Type([TProj]);',
    'ProjLimiteLignes = 2000;',                 # limite de lignes de données de l'appli relevée dans Studio (CONSIGNE, 10/12 00 h 20)
    # --- phases, sites
    'ProjPhaseRang(phase: Text): Number = Coalesce(LookUp(ProjPhases, Nom = phase, Rang), 0);',
    'ProjCrans(phase: Text): Number = Min(4, ProjPhaseRang(phase));',
    'ProjEnCours(phase: Text): Boolean = ProjPhaseRang(phase) >= 1 && ProjPhaseRang(phase) <= 4;',
    'ProjCransTexte(phase: Text): Text = If(ProjCrans(phase) = 0, "Statut " & Coalesce(phase, "non renseigné"), "Phase " & phase & ", " & ProjCrans(phase) & " sur 4");',
    'ProjCransSvg(phase: Text, allume: Text, eteint: Text): Text = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' '
    'width=\'37\' height=\'8\' viewBox=\'0 0 37 8\'>" & Concat(Sequence(4), "<rect x=\'" & (Value - 1) * 10 & "\' y=\'0\' width=\'7\' height=\'8\' fill=\'" & '
    'If(Value <= ProjCrans(phase), allume, eteint) & "\'/>") & "</svg>");',
    'ProjBassin(site: Text): Text = Coalesce(LookUp(ProjSites, Code = site, Bassin), "");',
    'ProjSiteNom(site: Text): Text = Coalesce(LookUp(ProjSites, Code = site, Nom), site);',
    'ProjSiteSous(site: Text): Text = With({s: LookUp(ProjSites, Code = site)}, If(IsBlank(s), site, IsBlank(s.Ville), "entité du groupe", s.Code & " · " & s.Ville));',
    'ProjJourDe(d: DateTime): Date = If(IsBlank(d), Blank(), Date(Year(d), Month(d), Day(d)));',
    # --- affichage : vide = « non renseigné », jamais 0 € ; montants entiers en €, espaces insécables
    'ProjEur(v: Number): Text = If(v < 0, "−", "") & Substitute(Text(Round(Abs(v), 0), "#,##0", "en-US"), ",", Char(160)) & Char(160) & "€";',
    'ProjMontant(v: Number): Text = If(IsBlank(v), "non renseigné", ProjEur(v));',
    'ProjCourt(v: Number): Text = If(IsBlank(v), "non renseigné", With({a: Abs(v)}, If(v < 0, "−", "") & If(a >= 1000000, '
    'Substitute(Text(Round(a / 1000000, 2), "0.00", "en-US"), ".", ",") & Char(160) & "M€", a >= 1000, '
    'Substitute(Text(Round(a / 1000, 0), "#,##0", "en-US"), ",", Char(160)) & Char(160) & "k€", Text(Round(a, 0), "0", "en-US") & Char(160) & "€")));',
    'ProjSigne(v: Number): Text = If(IsBlank(v), "non calculable", If(v > 0, "+", "") & ProjCourt(v));',
    'ProjEurSigne(v: Number): Text = If(IsBlank(v), "non calculable", If(v > 0, "+", "") & ProjEur(v));',
    # pourcentage : une décimale, séparateur de milliers insécable, vrai signe moins (F13) : « 12,3 % », « +12 345,6 % », « −12,3 % »
    'ProjPct(x: Number): Text = If(IsBlank(x), "non calculable", If(x < 0, "−", "") & Substitute(Substitute(Text(Round(Abs(x) * 100, 1), "#,##0.0", "en-US"), '
    '",", Char(160)), ".", ",") & Char(160) & "%");',
    'ProjPctSigne(x: Number): Text = If(IsBlank(x), "non calculable", If(x > 0, "+", "") & ProjPct(x));',
    # écart d'un montant de projet à son budget, en euros et en % du budget (arbitrage 2, décision 1 ; D25, F24) : seule écriture d'un écart
    # de projet, pour A (listes, vue projet) et B (atlas, file) ; « non calculable » sans les deux montants ou sans budget > 0
    'ProjEcartTexte(v: Number, budget: Number): Text = If(IsBlank(v) || IsBlank(budget) || budget <= 0, "non calculable", '
    'If(v - budget > 0, "+", "") & ProjEurExact(v - budget) & " · " & ProjPctSigne((v - budget) / budget));',
    'ProjPctSeuil(x: Number): Text = If(IsBlank(x), "illisible", NbFr(Round(x * 100, 1)) & Char(160) & "%");',
    'ProjCouv(n: Number, total: Number): Text = If(total = 0, "aucun projet", n & "/" & total & If(n > 1, " renseignés", " renseigné"));',
    'ProjDate(d: Date): Text = If(IsBlank(d), "non renseignée", Text(d, "dd/mm/yyyy"));',
    # --- R1 à R3 (T17 ARBITRAGE §4) : somme des seuls renseignés avec n ; écart et taux sur les projets comparables (deux montants, budget > 0)
    f'ProjNb(t: TProjs, champ: Text): Number = CountIf(t, !IsBlank({VAL}));',
    f'ProjSomme(t: TProjs, champ: Text): Number = With({{r: Filter(t, !IsBlank({VAL}))}}, If(IsEmpty(r), Blank(), Sum(r, {VAL})));',
    f'ProjComp(t: TProjs, champ: Text): TProjs = Filter(t, !IsBlank(Budget) && Budget > 0 && !IsBlank({VAL}));',
    'ProjNbComp(t: TProjs, champ: Text): Number = CountRows(ProjComp(t, champ));',
    f'ProjTaux(t: TProjs, champ: Text): Number = With({{c: ProjComp(t, champ)}}, If(IsEmpty(c), Blank(), Sum(c, {VAL}) / Sum(c, Budget)));',
    'ProjEcart(t: TProjs): Number = With({c: ProjComp(t, "Estim")}, If(IsEmpty(c), Blank(), Sum(c, Estim - Budget)));',
    # --- bases des taux (F2) et écart net décomposé (F3) : mêmes projets comparables que ProjTaux et ProjEcart
    'ProjBase(t: TProjs, champ: Text): Number = With({c: ProjComp(t, champ)}, If(IsEmpty(c), Blank(), Sum(c, Budget)));',
    f'ProjSommeComp(t: TProjs, champ: Text): Number = With({{c: ProjComp(t, champ)}}, If(IsEmpty(c), Blank(), Sum(c, {VAL})));',
    'ProjBaseTexte(t: TProjs, champ: Text): Text = With({n: ProjNbComp(t, champ)}, If(n = 0, "aucun projet n\'a ce montant et un budget", '
    'ProjCourt(ProjSommeComp(t, champ)) & Switch(champ, "Engage", " engagés", "Facture", " facturés", " estimés") & " sur " & ProjCourt(ProjBase(t, champ)) & '
    '" de budget, " & n & If(n > 1, " projets qui ont les deux", " projet qui a les deux")));',
    'ProjNbHausse(t: TProjs): Number = CountIf(ProjComp(t, "Estim"), Estim > Budget);',
    'ProjHausse(t: TProjs): Number = With({c: ProjComp(t, "Estim")}, If(IsEmpty(c), Blank(), With({h: Filter(c, Estim > Budget)}, If(IsEmpty(h), 0, Sum(h, Estim - Budget)))));',
    'ProjNbBaisse(t: TProjs): Number = CountIf(ProjComp(t, "Estim"), Estim < Budget);',
    'ProjBaisse(t: TProjs): Number = With({c: ProjComp(t, "Estim")}, If(IsEmpty(c), Blank(), With({h: Filter(c, Estim < Budget)}, If(IsEmpty(h), 0, Sum(h, Estim - Budget)))));',
    # estimations sans budget comparable (budget vide ou à 0 €) : comparées à rien, donc hors de l'écart (F3)
    'ProjEstimHors(t: TProjs): TProjs = Filter(t, !IsBlank(Estim) && (IsBlank(Budget) || Budget = 0));',
    # --- seuils (« MIHA - Paramètres », colParam) : lus comme Scr_ProjParam les affiche (Value en-US, point décimal) et recoupés par
    #     ParamNombre ; illisible, ambigu (« 10 % » : 0,1 ou 10 ?) ou hors limites = vide : règle « non calculée », jamais une valeur supposée
    'ProjSeuil(cle: Text): Number = With({r: LookUp(colParam, Cle = cle)}, With({v: Trim(r.Valeur)}, With({n: IfError(Value(v, "en-US"), Blank())}, '
    'If(IsBlank(r) || IsBlank(v) || !IsBlank(Find(",", v)) || IsBlank(n) || n < 0 || (r.Typ = "Pourcentage" && n > 1) || ParamNombre(v) <> n, Blank(), n))));',
    'ProjOui(cle: Text): Boolean = LookUp(colParam, Cle = cle, Valeur) = "Oui";',
    'ProjRegleOk(lettre: Text): Boolean = Switch(lettre, "A", !IsBlank(ProjSeuil("Projets.SeuilEngage")), "B", !IsBlank(ProjSeuil("Projets.SeuilEstimation")), '
    '"C", LookUp(colParam, Cle = "Projets.FactureSupEngage", Valeur) in ["Oui", "Non"], "D", true, false);',
    # --- points d'attention A à D (rounds/T18/C/gen_classeur.py, regles) ; Budget à 0 € avec estimation : règle fixe (Anand)
    # T22 (remarque commune 1) : dates incohérentes = Fin avant le Début ; règle fixe, comptée au point C ; B la montre au planning et dans la file
    'ProjDatesKo(p: TProj): Boolean = !IsBlank(p.Debut) && !IsBlank(p.Fin) && p.Fin < p.Debut;',
    'ProjDatesTexte(p: TProj): Text = If(ProjDatesKo(p), "fin " & Text(p.Fin, "dd/mm/yyyy") & " avant le début " & Text(p.Debut, "dd/mm/yyyy"), "");',
    'ProjRegle(lettre: Text, p: TProj): Boolean = Switch(lettre, '
    '"A", With({s: ProjSeuil("Projets.SeuilEngage")}, !IsBlank(s) && !IsBlank(p.Budget) && !IsBlank(p.Engage) && p.Budget > 0 && p.Engage > p.Budget * (1 + s)), '
    '"B", With({s: ProjSeuil("Projets.SeuilEstimation")}, !IsBlank(s) && !IsBlank(p.Budget) && !IsBlank(p.Estim) && p.Budget > 0 && p.Estim > p.Budget * (1 + s)), '
    '"C", (!IsBlank(p.Budget) && p.Budget = 0 && !IsBlank(p.Estim)) || (ProjOui("Projets.FactureSupEngage") && !IsBlank(p.Engage) && !IsBlank(p.Facture) && p.Facture > p.Engage) || '
    'ProjDatesKo(p), '
    '"D", p.Phase = "Exécution" && IsBlank(p.Budget) && IsBlank(p.Estim) && IsBlank(p.Engage) && IsBlank(p.Facture), false);',
    'ProjSignaux(p: TProj): Text = Concat(Filter(ProjRegles, ProjRegle(Lettre, p)), Lettre, " ");',
    'ProjRegleTitre(lettre: Text): Text = Coalesce(LookUp(ProjRegles, Lettre = lettre, Titre), lettre);',
    'ProjSeuilTexte(cle: Text): Text = With({r: LookUp(colParam, Cle = cle)}, If(IsBlank(r) || IsBlank(ProjSeuil(cle)), "seuil réglable", '
    'Trim(r.Valeur) = Trim(r.Defaut), "seuil par défaut", "seuil modifié le " & Text(r.Le, "dd/mm/yyyy") & If(IsBlank(r.Par), "", " par " & r.Par) & '
    '", défaut " & ProjPctSeuil(IfError(Value(r.Defaut, "en-US"), Blank()))));',
    'ProjRegleTexte(lettre: Text): Text = Switch(lettre, '
    '"A", "engagé > budget + " & ProjPctSeuil(ProjSeuil("Projets.SeuilEngage")) & ", " & ProjSeuilTexte("Projets.SeuilEngage"), '
    '"B", "estimation revue > budget + " & ProjPctSeuil(ProjSeuil("Projets.SeuilEstimation")) & ", " & ProjSeuilTexte("Projets.SeuilEstimation"), '
    '"C", "budget à 0 € avec une estimation" & If(ProjOui("Projets.FactureSupEngage"), ", ou facturé > engagé", "") & ", ou fin avant le début", '
    '"D", "aucun des quatre montants renseigné", "");',
    # lettres des points d'attention non calculables (réglage illisible) : à dire partout où les lettres s'affichent (R2 de B)
    'ProjRegleNc(): Text = Concat(Filter(ProjRegles, !ProjRegleOk(Lettre)), Lettre, " ");',
    # --- ampleur et motif d'un projet pour un point d'attention (F4, D4) : même source pour la liste du pilotage et la file de B
    'ProjAmpleur(lettre: Text, p: TProj): Number = Switch(lettre, "A", p.Engage - p.Budget, "B", p.Estim - p.Budget, '
    '"C", Max(If(!IsBlank(p.Budget) && p.Budget = 0 && !IsBlank(p.Estim), p.Estim, 0), '
    'If(!IsBlank(p.Engage) && !IsBlank(p.Facture) && p.Facture > p.Engage, p.Facture - p.Engage, 0)), Blank());',
    'ProjRegleMotif(lettre: Text, p: TProj): Text = If(!ProjRegle(lettre, p), "", Switch(lettre, '
    '"A", "engagé " & ProjEurExact(p.Engage) & " pour " & ProjEurExact(p.Budget) & " de budget", '
    '"B", "estimation " & ProjEurExact(p.Estim) & " pour " & ProjEurExact(p.Budget) & " de budget", '
    '"C", Concat(Filter(Table({t: "budget à 0 € avec une estimation de " & ProjEurExact(p.Estim), k: !IsBlank(p.Budget) && p.Budget = 0 && !IsBlank(p.Estim)}, '
    '{t: "facturé " & ProjEurExact(p.Facture) & " > engagé " & ProjEurExact(p.Engage), k: ProjOui("Projets.FactureSupEngage") && !IsBlank(p.Engage) && '
    '!IsBlank(p.Facture) && p.Facture > p.Engage}, {t: ProjDatesTexte(p), k: ProjDatesKo(p)}), k), t, " ; "), '
    '"D", If(IsBlank(p.SuiviAu), "aucun suivi budgétaire", "suivi budgétaire au " & Text(p.SuiviAu, "dd/mm/yyyy")), ""));',
    'ProjFinDepassee(p: TProj): Boolean = !IsBlank(p.Fin) && p.Fin < Today() && ProjEnCours(p.Phase);',
    'ProjFmProvisoire(fm: Text): Boolean = IsBlank(fm) || StartsWith(fm, "XX");',
    # T22 (remarque commune 2) : « Aller à » des écrans Projets cherche d'abord les projets : n° avec ou sans zéros (« 151 », « TEST »), N° FM complet
    # ou partiel sans « / », « - » ni espace (4 caractères au moins), mots de l'intitulé (sans accents ni majuscules) ; projets en cours d'abord
    'ProjCherche(q: Text): TProjs = With({c: Lower(Trim(q))}, With({n: If(IsMatch(c, "\\d{1,6}"), Right("000000" & c, 6), c), '
    'f: Substitute(Substitute(Substitute(c, "/", ""), "-", ""), " ", ""), w: Filter(ForAll(Split(SansAccent(c), " "), {m: Trim(Value)}), Len(m) >= 2)}, '
    'If(Len(c) < 2 && !IsMatch(c, "\\d"), FirstN(colProj, 0), Sort(Filter(colProj, Lower(Num) = n || '
    '(Len(f) >= 4 && IsMatch(f, "[0-9a-z]+") && !IsBlank(FM) && f in Lower(Substitute(Substitute(Substitute(FM, "/", ""), "-", ""), " ", ""))) || '
    '(!IsEmpty(w) && CountRows(Filter(w, !(m in SansAccent(Intitule)))) = 0)), If(Lower(Num) = n, 0, ProjEnCours(Phase), 1, 2)))));',
    # --- ordre de lecture d'une liste : phase du cycle (arbitrage 4), budget décroissant, budgets vides, puis n° ; clé texte exacte
    #     (une clé numérique perdait le n° au-delà de 15 chiffres significatifs : R3 de B)
    'ProjOrdre(t: TProjs): TProjs = Sort(t, Text(ProjPhaseRang(Phase), "0") & If(IsBlank(Budget), "1000000000000", '
    '"0" & Text(100000000000 - Budget, "000000000000")) & Num);',
    # --- ordre d'un point d'attention : ampleur décroissante, puis n° (D : aucun montant, par n°)
    'ProjOrdreRegle(t: TProjs, lettre: Text): TProjs = Sort(t, If(IsBlank(ProjAmpleur(lettre, ThisRecord)), "9999999999999", '
    'Text(1000000000000 - Round(ProjAmpleur(lettre, ThisRecord), 0), "0000000000000")) & Num);',
    'ProjRangDans(t: TProjs, num: Text): Number = LookUp(ForAll(Sequence(CountRows(t)), {i: Value, n: Index(t, Value).Num}), n = num, i);',
    # --- portée, libellés (« Groupe HELORA » n'est plus employé : « Total HELORA », arbitrage 5)
    'ProjPorteeNom(site: Text, bassin: Text, regle: Text): Text = If(!IsBlank(regle) && IsBlank(site) && IsBlank(bassin), "Point d\'attention " & regle & '
    '" · " & ProjRegleTitre(regle), If(!IsBlank(site), ProjSiteNom(site), !IsBlank(bassin), "Bassin " & bassin, "Total HELORA") & '
    'If(IsBlank(regle), "", " · point d\'attention " & regle));',
    # --- fraîcheur (arbitrage 10 et 14, D11, F5) : même phrase sur les quatre écrans ; la date vient de la colonne « Suivi budgétaire au »,
    #     la dernière mise à jour faite dans MIHA vient du journal (lignes réelles)
    'ProjSuiviTexte(t: TProjs): Text = With({s: Filter(t, !IsBlank(SuiviAu))}, If(IsEmpty(s), "aucun suivi budgétaire daté", '
    'With({m: Max(s, SuiviAu)}, With({a: CountIf(s, SuiviAu = m)}, "suivi budgétaire au " & Text(m, "dd/mm/yyyy") & " pour " & a & '
    'If(a > 1, " projets", " projet") & If(CountRows(s) > a, ", plus ancien pour " & (CountRows(s) - a), "") & '
    'If(CountRows(t) > CountRows(s), ", aucun pour " & (CountRows(t) - CountRows(s)), "")))));',
    'ProjMajTexte(t: TProjs): Text = If(!IsBlank(gProjJournalErreur), "journal des modifications illisible", '
    'With({r: Filter(colProjJournal, !Fictif && ProjetId in t.ID)}, If(IsEmpty(r), "aucune mise à jour dans MIHA", '
    '"dernière mise à jour dans MIHA le " & Text(Max(r, Le), "dd/mm/yyyy"))));',
    # sous-titre court, le même sur les quatre écrans : date du suivi et couverture ; la mise à jour MIHA seulement si elle existe
    'ProjFraicheur(t: TProjs): Text = With({s: Filter(t, !IsBlank(SuiviAu)), r: Filter(colProjJournal, !Fictif && ProjetId in t.ID)}, '
    'If(IsEmpty(s), "aucun suivi budgétaire daté", "suivi budgétaire " & If(Min(s, SuiviAu) = Max(s, SuiviAu), "au ", "du " & '
    'Text(Min(s, SuiviAu), "dd/mm/yyyy") & " au ") & Text(Max(s, SuiviAu), "dd/mm/yyyy") & " pour " & CountRows(s) & "/" & '
    'CountRows(t) & " projets") & If(!IsBlank(gProjJournalErreur), " · journal illisible", IsEmpty(r), "", " · mise à jour dans MIHA le " & '
    'Text(Max(r, Le), "dd/mm/yyyy")));',
    # le détail (au survol et dans le nom accessible)
    'ProjFraicheurDetail(t: TProjs): Text = ProjSuiviTexte(t) & " · " & ProjMajTexte(t);',
    'ProjFraicheurAide(): Text = "Dates lues dans la colonne « Suivi budgétaire au » de la Liste des projets ; dernière mise à jour faite dans MIHA lue '
    'dans le Journal des modifications des projets (lignes réelles)." & If(gProjJournalPartiel, " Journal lu en partie (" & ProjLimiteLignes & '
    '" dernières lignes).", "") & If(gProjJustifPartiel, " Justificatifs lus en partie (" & ProjLimiteLignes & " premiers).", "");',
    # --- rapprochement liste / journal (F7) : champs dont la valeur de la liste diffère du dernier changement journalisé (lignes réelles)
    'ProjHorsJournal(p: TProj): Text = With({j: Filter(colProjJournal, ProjetId = p.ID && !Fictif)}, If(IsEmpty(j), "", Concat(Filter(ForAll(Table('
    '{c: "Budget TVAC", v: ProjBrut(p.Budget)}, {c: "Estimation revue TVAC", v: ProjBrut(p.Estim)}, {c: "Engagé réel TVAC", v: ProjBrut(p.Engage)}, '
    '{c: "Facturé TVAC", v: ProjBrut(p.Facture)}, {c: "Début", v: ProjBrutDate(p.Debut)}, {c: "Fin", v: ProjBrutDate(p.Fin)}, {c: "Statut", v: p.Phase}) As x, '
    '{c: x.c, v: x.v, d: First(Sort(Filter(j, Champ = x.c), ID, SortOrder.Descending))}), !IsBlank(d) && d.Apres <> v), c, ", ")));',
    # jour du dernier changement inscrit au journal pour un projet (lignes réelles)
    'ProjJourJournal(p: TProj): Date = With({r: Filter(colProjJournal, ProjetId = p.ID && !Fictif)}, If(IsEmpty(r), Blank(), ProjJourDe(Max(r, Le))));',
    # différence probablement due à une reprise du fichier de contrôle hors MIHA : suivi daté APRÈS le dernier changement journalisé (F17)
    'ProjHorsRepris(p: TProj): Boolean = !IsBlank(ProjHorsJournal(p)) && !IsBlank(p.SuiviAu) && p.SuiviAu > ProjJourJournal(p);',
    'ProjNbHorsJournal(): Number = CountIf(ForAll(Distinct(Filter(colProjJournal, !Fictif), ProjetId) As i, '
    'With({p: LookUp(colProj, ID = i.Value)}, !IsBlank(p) && !IsBlank(ProjHorsJournal(p)) && !ProjHorsRepris(p))), Value);',
    'ProjNbHorsRepris(): Number = CountIf(ForAll(Distinct(Filter(colProjJournal, !Fictif), ProjetId) As i, '
    'With({p: LookUp(colProj, ID = i.Value)}, !IsBlank(p) && ProjHorsRepris(p))), Value);',
    # marqueurs d'un hôpital (arbitrage 2, décision 2) : lettre et nombre des points calculables, « A 1 · B 5 » ; "" si aucun
    'ProjMarques(t: TProjs): Text = Concat(Filter(ForAll(ProjRegles As r, {L: r.Lettre, N: If(ProjRegleOk(r.Lettre), '
    'CountIf(t, ProjRegle(r.Lettre, ThisRecord)), 0)}), N > 0), L & Char(160) & N, " · ");',
    # --- saisie de la mise à jour : montant « 1 167 650 » ou « 1167650,50 » ; date jj/mm/aaaa ; « vide » efface ; illisible = vide + erreur
    'ProjLitMontant(s: Text): Number = With({t: Substitute(Substitute(Substitute(Substitute(Trim(s), " ", ""), Char(160), ""), UniChar(8239), ""), "€", "")}, '
    'If(IsMatch(t, "\\d+([.,]\\d{1,2})?"), Value(Substitute(t, ",", "."), "en-US"), Blank()));',
    'ProjLitDate(s: Text): Date = With({t: Trim(s)}, If(IsMatch(t, "\\d{1,2}/\\d{1,2}/\\d{4}"), With({p: Split(t, "/")}, '
    'With({d: IfError(Date(Value(Index(p, 3).Value), Value(Index(p, 2).Value), Value(Index(p, 1).Value)), Blank())}, '
    'If(!IsBlank(d) && Day(d) = Value(Index(p, 1).Value) && Month(d) = Value(Index(p, 2).Value), d, Blank()))), Blank()));',
    'ProjEtatSaisie(s: Text, typ: Text): Text = With({t: Trim(s)}, If(IsBlank(t), "inchange", Lower(t) = "vide", "vide", '
    'If(typ = "date", !IsBlank(ProjLitDate(t)), !IsBlank(ProjLitMontant(t))), "ok", "illisible"));',
    'ProjBrut(v: Number): Text = If(IsBlank(v), "", Nb(v));',
    'ProjEurExact(v: Number): Text = If(IsBlank(v), "non renseigné", Round(v, 0) = Round(v, 2), ProjEur(v), If(v < 0, "−", "") & '
    'Substitute(Substitute(Substitute(Text(Round(Abs(v), 2), "#,##0.00", "en-US"), ",", "_"), ".", ","), "_", Char(160)) & Char(160) & "€");',
    # T22 (remarque commune 3) : ce qui est faux dans une case, dit en clair (jamais « illisible » seul) ; "" si la case est vide, « vide » ou juste
    'ProjErreurSaisie(s: Text, typ: Text): Text = With({t: Trim(s)}, If(IsBlank(t) || Lower(t) = "vide", "", typ = "date", '
    'If(!IsBlank(ProjLitDate(t)), "", IsMatch(t, "\\d{1,2}/\\d{1,2}/\\d{4}"), "le " & t & " n\'existe pas", "date attendue jj/mm/aaaa"), '
    '!IsBlank(ProjLitMontant(t)), "", StartsWith(t, "-") || StartsWith(t, "−"), "montant négatif refusé : saisissez le nouveau cumul", '
    '"montant attendu en euros, par exemple 1 167 650 ou 1167650,50"));',
    'ProjBrutDate(d: Date): Text = If(IsBlank(d), "", Text(d, "yyyy-mm-dd"));',
    'ProjBrutSaisie(s: Text, typ: Text): Text = With({t: Trim(s)}, If(IsBlank(t) || Lower(t) = "vide", "", typ = "date", ProjBrutDate(ProjLitDate(t)), '
    'ProjBrut(ProjLitMontant(t))));',
    # --- valeur du journal (texte brut : « 1167650 », « 2026-12-08 ») -> affichage ; ce qui n'est pas brut s'affiche tel quel
    'ProjValJournal(champ: Text, v: Text): Text = If(IsBlank(v), "non renseigné", champ in ["Budget TVAC", "Estimation revue TVAC", "Engagé réel TVAC", "Facturé TVAC"] '
    '&& IsMatch(v, "-?\\d+(\\.\\d+)?"), ProjEurExact(Value(v, "en-US")), IsMatch(v, "\\d{4}-\\d{2}-\\d{2}"), Mid(v, 9, 2) & "/" & Mid(v, 6, 2) & "/" & Left(v, 4), v);',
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
         'MiseAJour: Coalesce(x.‹x_maj›, ""), Nature: Coalesce(x.Nature.Value, ""), DateDoc: ProjJourDe(x.‹x_date›), Desc: Coalesce(x.‹x_desc›, ""), '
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
    # journal non protégé (F1) : ce compte peut modifier ou supprimer des lignes du journal (MIHA ne fait que créer)
    'Set(gProjJournalLibre, IfError(DataSourceInfo(‹LJ›, DataSourceInfo.EditPermission), false) || IfError(DataSourceInfo(‹LJ›, DataSourceInfo.DeletePermission), false)); '
    'If(IsBlank(gProjErreur), Set(gProjLu, Now())); Set(gProjEtat, If(IsBlank(gProjErreur), "pret", "erreur")); Set(gCharge, ""))};',
    g0=GPROJ0, limite=LIMITE, prec=PREC, jrec=JREC, xrec=XREC, param=PARAM_LIRE)
# vue d'un projet : son journal et ses justificatifs relus avec les mêmes lectures que le chargement (sans avertissement de délégation :
# Studio signale Projet.Id), puis triés par projet en local ; au-delà de ProjLimiteLignes, la lecture est signalée partielle
OUVRIR = R(
    'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, ""); Set(gProjOuvreId, idSp); '
    # construit d'abord, remplace ensuite (R4 de B) : une ligne illisible ne vide jamais le journal affiché
    'IfError(ClearCollect(colProjJSrc, Sort(‹LJ›, ID, SortOrder.Descending)); Set(gProjJournalPartiel, CountRows(colProjJSrc) >= ProjLimiteLignes); '
    'With({n: ForAll(Filter(colProjJSrc, Projet.Id = gProjOuvreId) As j, ‹jrec›)}, RemoveIf(colProjJournal, ProjetId = idSp); '
    'Collect(colProjJournal, n)); Clear(colProjJSrc); true, '
    'Clear(colProjJSrc); Set(gProjVueErreur, "Journal de ce projet non relu (" & FirstError.Message & ") : affichage de la lecture de " & Text(gProjLu, "hh:mm") & "."); false); '
    'IfError(ClearCollect(colProjXSrc, Filter(‹BX›, ‹x_type›.Value = "Justificatif")); Set(gProjJustifPartiel, CountRows(colProjXSrc) >= ProjLimiteLignes); '
    'With({n: ForAll(Filter(colProjXSrc, !‹x_dossier› && Projet.Id = gProjOuvreId) As x, ‹xrec›)}, '
    'RemoveIf(colProjJustif, ProjetId = idSp); Collect(colProjJustif, n)); Clear(colProjXSrc); true, '
    'Clear(colProjXSrc); Set(gProjVueErreur, gProjVueErreur & " Justificatifs non relus (" & FirstError.Message & ")."); false)};',
    jrec=JREC, xrec=XREC)
# dernier export lancé par l'utilisateur (« Journal des exports », colonne indexée « Adresse du lanceur ») ; aucun flux n'est appelé
EXPORT_LIRE = R(
    'ProjExportLire(): Void = {IfError(Set(gProjExport, With({e: First(Sort(Filter(‹LE›, ‹e_email› = User().Email), ID, SortOrder.Descending))}, '
    'If(IsBlank(e), Blank(), {ID: e.ID, Statut: Coalesce(e.Statut.Value, ""), Etape: Coalesce(e.‹e_etape›, ""), Classeur: Coalesce(e.Classeur, ""), '
    'PDF: Coalesce(e.PDF, ""), Controle: Coalesce(e.‹e_controle›, ""), Message: Coalesce(e.Message, ""), Par: Coalesce(e.‹e_par›, ""), Le: e.‹cree›, '
    'Nb: e.‹e_nb›, SuiviAu: ProjJourDe(e.‹e_suivi›), Lues: e.‹e_lues›}))); Set(gProjExportErreur, ""); true, Set(gProjExportErreur, FirstError.Message); false)};')

FX_NOMS = ('TProj', 'TProjs', 'ProjLimiteLignes', 'ProjSites', 'ProjPhases', 'ProjStatuts', 'ProjNatures', 'ProjRegles', 'ProjTableau',
           'ProjetsCharger', 'ProjOuvrir', 'ProjExportLire') + tuple(re.match(r'(\w+)\(', u).group(1) for u in UDF if re.match(r'\w+\(', u))
CONTRAT = ('colProj', 'colProjJournal', 'colProjJustif', 'gProj', 'gProjLu', 'gProjEtat', 'ProjetsCharger', 'ProjPhaseRang', 'ProjCrans',
           'ProjEnCours', 'ProjRegle', 'ProjBassin', 'ProjMontant', 'ProjCouv')
# contrat du tour 2 (arbitrage 2) : tout ce que B doit employer au lieu de recalculer ; signatures exactes dans PROPOSITION.md, « Contrat pour B »
CONTRAT_B = ('ProjSites', 'ProjTableau', 'ProjRegles', 'gProjDroit', 'gProjParamErreur', 'ProjSiteNom', 'ProjSiteSous', 'ProjFinDepassee',
             'ProjFmProvisoire', 'ProjRegleOk', 'ProjRegleNc', 'ProjRegleTitre', 'ProjRegleTexte', 'ProjRegleMotif', 'ProjAmpleur', 'ProjOrdre',
             'ProjOrdreRegle', 'ProjMontant', 'ProjEur', 'ProjEurSigne', 'ProjCourt', 'ProjPct', 'ProjPctSigne', 'ProjDate', 'ProjCransSvg',
             'ProjCransTexte', 'ProjFraicheur', 'ProjFraicheurAide', 'ProjFraicheurDetail', 'ProjMajTexte', 'ProjEstimHors', 'ProjNbHausse',
             'ProjNbBaisse', 'ProjEcartTexte', 'ProjMarques', 'ProjPorteeNom',
             'ProjDatesKo', 'ProjDatesTexte', 'ProjCherche', 'ProjEurExact')   # T22
GLOBAUX = ('gProj', 'gProjLu', 'gProjEtat', 'gProjErreur', 'gProjDroit', 'gProjJournalErreur', 'gProjJournalPartiel', 'gProjJustifErreur',
           'gProjJustifPartiel', 'gProjParamErreur', 'gProjVueErreur', 'gProjExport', 'gProjExportErreur', 'gProjJournalLibre', 'gProjOuvreId')
COLLECTIONS = ('colProj', 'colProjSrc', 'colProjJournal', 'colProjJSrc', 'colProjJustif', 'colProjXSrc', 'colProjAttente', 'colProjRech')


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
         '"Lus par le pilotage, la vue projet, la file (points A à C) et le planning (horizon, clôturés) ; le classeur exporté les imprimera."'),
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


def barre_vues(P, active, x0=732, y0=68, actif_fx=None, clics=None):
    """Barre des vues du module (330 x 36), identique sur les 4 écrans, visible par tous (arbitrage 1 : la File se lit sans droit
    d'écriture). P : préfixe de l'écran ; active : pilotage, atlas, planning, file (vue de l'écran).
    Clic : gProj.Vue posé, puis Navigate vers l'écran de la vue (filtres gProj gardés).
    actif_fx (Scr_Projets seulement) : formule Text qui donne la vue affichée comme active (vue d'origine d'un projet ouvert depuis
    le planning, l'atlas ou la file, arbitrage 12) ; clics : {clé: OnSelect sans « = »} qui remplace le clic par défaut."""
    assert active in [v[0] for v in VUES]
    clics = clics or {}
    pos, x = {}, x0
    for cle, _t, _e, w in VUES:
        pos[cle] = (x, w)
        x += w
    assert x == x0 + 330
    if actif_fx is None:
        xa, wa = pos[active]
        ax, aw = xa + 1, wa - 1
    else:
        ax = 'Switch(' + actif_fx + ', ' + ', '.join(f'"{c}", {pos[c][0] + 1}' for c in pos) + f', {pos[active][0] + 1})'
        aw = 'Switch(' + actif_fx + ', ' + ', '.join(f'"{c}", {pos[c][1] - 1}' for c in pos) + f', {pos[active][1] - 1})'
    ch = [{f'{P}_rectVues': rect(x0, y0, 330, 36, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1')},
          {f'{P}_rectVueActive': rect(ax, y0 + 1, aw, 34, '=gPal.Actif')},
          {f'{P}_rectVueBarre': rect(ax, y0 + 33, aw, 2, '=gPal.AccentTexte')}]
    for i, (cle, texte, ecr, w) in enumerate(VUES):
        x, _w = pos[cle]
        if i:
            ch.append({f'{P}_rectVueSep{i}': rect(x, y0, 1, 36, '=gPal.TraitFort')})
        defaut = f'Set(gProj, Patch(gProj, {{Vue: "{cle}"}})); Navigate({ecr}, ScreenTransition.None)'
        if actif_fx is None:
            act = cle == active
            gras = '=FontWeight.Semibold' if act else None
            sel = clics.get(cle, 'false' if act else defaut)
            lab = f'="{texte}' + (', vue actuelle"' if act else '"')
        else:
            act_fx = f'{actif_fx} = "{cle}"'
            gras = f'=If({act_fx}, FontWeight.Semibold, FontWeight.Normal)'
            sel = clics.get(cle, f'If({act_fx}, false, {defaut})')
            lab = f'="{texte}" & If({act_fx}, ", vue actuelle", "")'
        ch.append({f'{P}_lblVue{i}': lbl(f'="{texte}"', x, y0, w, 36, 11, '=gPal.Encre', gras, Align='=Align.Center', Wrap='=false', PaddingRight='=0')})
        ch.append({f'{P}_btnVue{i}': bouton(x, y0, w, 36, '=' + sel, lab, Tooltip=f'="{texte}"', HoverFill=miha.SURVOL, PressedFill=miha.APPUI)})
    return ch


def lue_relire(P, x=1100, y=102, relire='ProjetsCharger(true)'):
    """« Liste lue le jj/mm/aaaa à hh:mm · Relire », au même endroit sur les quatre écrans du module (D10, D21) : au bout de la ligne
    du sous-titre, sous la barre de vues et le bouton de droite. gProjLu = heure de la dernière lecture réussie."""
    return [{f'{P}_lblLu': lbl('=If(gProjEtat = "lecture", "Lecture en cours…", gProjEtat = "erreur", "Lecture impossible", IsBlank(gProjLu), "Liste non lue", '
                               '"Liste lue le " & Text(gProjLu, "dd/mm/yyyy à hh:mm"))', x, y, 192, 20, 9, '=If(gProjEtat = "erreur", gPal.Danger, gPal.Encre2)',
                               Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0', Live='=Live.Polite')}] + \
        lien('Relire', x + 196, y, 54, 20, '="Relire"', '=' + relire, '="Relire les listes du module Projets dans SharePoint"', taille=9, align='Align.Right',
             pre=P, Visible='=gProjEtat <> "lecture"')


def aller_projets(P, ch, retour=None, onglet=None):
    """T22 (remarque commune 2) : la recherche « Aller à » de l'en-tête d'un écran Projets cherche d'abord les projets (ProjCherche), puis,
    s'il n'y en a aucun, fait la recherche de Locaux inchangée. Modifie sur place {P}_txtAller (OnChange, HintText, AccessibleLabel),
    {P}_rectIndice et {P}_lblIndice (texte, hauteur : l'aide couvre la barre des vues en entier au lieu de la chevaucher) ; ajoute après
    {P}_galRes : {P}_rectProjRes, {P}_lblProjResT, {P}_lblProjResFermer, {P}_galProjRes (collection colProjRech, 40 au plus).
    Un seul projet trouvé : il s'ouvre ; plusieurs : la liste (rien n'est ouvert en silence) ; aucun : services et locaux, comme ailleurs.
    retour : None = Scr_Projets (ouverture sur place) ; "" = un autre écran, retour au pilotage (Scr_ProjMaj) ;
    "planning", "atlas", "file" = écran de B (locRetour, comme son ouverture d'un projet ; gProj n'est pas touché).
    onglet : formule de l'onglet ouvert ; par défaut "dates" (« Dates et suivi », ARBITRE_2 décision 3), sur les écrans de A et de B.
    Un hôpital posé par la recherche est dit (D5 de la direction) : « Projet ouvert dans Jolimont … »."""
    if onglet is None:
        onglet = '"dates"'
    dit = ('If(gProj.Site = p.Site, "", "Projet ouvert dans " & ProjSiteNom(p.Site) & " : le tableau et les autres vues suivent cet hôpital ; '
           '« Total HELORA » pour revenir au groupe.")')
    c = {nom: ctl for nom, ctl in _tous(ch)}
    txt, rind, lind = c[f'{P}_txtAller'], c[f'{P}_rectIndice'], c[f'{P}_lblIndice']
    if retour is None:
        ouvrir = ('UpdateContext({locMsg: ' + dit + '}); '
                  'Set(gProj, Patch(gProj, {Site: p.Site, Bassin: "", Regle: "", Phase: If(gProj.Phase = p.Phase, gProj.Phase, "")})); '
                  'UpdateContext({locProjet: p.Num, locOnglet: ' + onglet + ', locRetour: "", locFictif: false, locExport: false}); ProjOuvrir(p.ID)')
    else:
        pose = ('With({m: ' + dit + '}, Set(gProj, Patch(gProj, {Site: p.Site, Bassin: "", Regle: "", Phase: If(gProj.Phase = p.Phase, gProj.Phase, ""), '
                'Vue: "pilotage"})); ' if retour == '' else '')
        ouvrir = (pose + 'Navigate(Scr_Projets, ScreenTransition.None, {locProjet: p.Num, locRetour: "' + retour + '", locOnglet: ' + onglet + ', '
                  'locMsg: ' + ('m' if retour == '' else '""') + ', locMsgErr: false})' + (')' if retour == '' else ''))
    p = txt['Properties']
    orig = p['OnChange']
    assert orig.startswith('=') and orig.count('"Rien trouvé pour « " & k.Q & " »"') == 1, orig[:80]
    orig = orig[1:].replace('"Rien trouvé pour « " & k.Q & " »"', '"Aucun projet ni résultat pour « " & k.Q & " »"')
    p['OnChange'] = ('=If(IsBlank(Trim(Self.Text)), Clear(colProjRech); false, With({r: ProjCherche(Self.Text)}, If(CountRows(r) = 1, With({p: First(r)}, '
                     f'Clear(colProjRech); Clear(colRech); Set(gMsg, ""); Reset({P}_txtAller); {ouvrir}), CountRows(r) > 1, '
                     'ClearCollect(colProjRech, FirstN(r, 40)); Clear(colRech); Set(gMsg, ""), Clear(colProjRech); ' + orig + ')))')
    p['HintText'] = '="Aller à : n° de projet, N° FM, intitulé, ou un local"'
    p['AccessibleLabel'] = ('="Aller à un projet par son n°, son N° FM ou un mot de son intitulé ; ou à un site, un étage, un local, un service. '
                            'Exemples : 151, 24/3001202, urgences, A +1, CHN reva"')
    q = f'ProjCherche({P}_txtAller.Text)'
    li = lind['Properties']
    assert li['Text'].startswith('=') and li['Color'].startswith('=If(')
    li['Text'] = (f'=With({{r: {q}}}, If(CountRows(r) = 1, "Entrée : ouvrir le projet " & First(r).Num & " · " & First(r).Intitule, CountRows(r) > 1, '
                  f'"Entrée : " & CountRows(r) & " projets pour « " & Trim({P}_txtAller.Text) & " »", "Aucun projet. " & ' + li['Text'][1:] + '))')
    li['Color'] = f'=If(!IsEmpty({q}) || ' + li['Color'][4:]
    for ctl in (rind, lind):
        ctl['Properties']['Height'] = '=52'
        ctl['Properties']['Visible'] = ctl['Properties']['Visible'] + ' && IsEmpty(colProjRech)'
    x, w, vis = 838, 520, '=!IsEmpty(colProjRech)'
    choisir = f'=With({{p: ThisItem}}, Clear(colProjRech); Reset({P}_txtAller); {ouvrir})'
    tpl = [
        {f'{P}_rectProjResSep': rect(12, 0, 'Parent.TemplateWidth - 24', 1, '=gPal.Trait')},
        {f'{P}_lblProjResV': lbl('=ThisItem.Num & " · " & ThisItem.Intitule', 16, 4, 'Parent.TemplateWidth - 32', 22, 12, '=gPal.Encre', '=FontWeight.Semibold',
                                 Wrap='=false')},
        {f'{P}_lblProjResL': lbl('=ProjSiteNom(ThisItem.Site) & " · " & ThisItem.Phase & If(ProjEnCours(ThisItem.Phase), "", " (hors projets en cours)") & '
                                 '" · N° FM " & Coalesce(ThisItem.FM, "non renseigné")', 16, 24, 'Parent.TemplateWidth - 32', 20, 10, '=gPal.Encre2', Wrap='=false')},
        # surface cliquable : dernier enfant (leçon 3 de Studio)
        {f'{P}_btnProjRes': bouton(0, 0, 'Parent.TemplateWidth', 46, choisir,
                                   '="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ProjSiteNom(ThisItem.Site) & ", " & ThisItem.Phase & ". Ouvrir la vue du projet"',
                                   HoverFill='=gPal.Voile', PressedFill='=gPal.VoileAppui')},
    ]
    pop = [
        {f'{P}_rectProjRes': rect(x, 52, w, 'Min(8, CountRows(colProjRech)) * 46 + 44', '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                                  Visible=vis)},
        {f'{P}_lblProjResT': lbl(f'=CountRows(colProjRech) & If(CountRows(colProjRech) >= 40, " premiers projets", " projets") & " pour « " & Trim({P}_txtAller.Text) & " »"',
                                 x + 16, 52, w - 110, 40, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible=vis, Wrap='=false', Live='=Live.Polite')},
        {f'{P}_lblProjResFermer': lbl('="Fermer"', x + w - 86, 52, 70, 40, 11, '=gPal.AccentTexte', Underline='=true', Align='=Align.Right', Visible=vis,
                                      OnSelect='=Clear(colProjRech)', TabIndex='=0')},
        {f'{P}_galProjRes': C('Gallery@2.15.0', {'Items': '=colProjRech', 'X': f'={x}', 'Y': '=94', 'Width': f'={w}', 'Height': '=Min(8, CountRows(colProjRech)) * 46',
                                                 'TemplateSize': '=46', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                                 'BorderThickness': '=0', 'Visible': vis, 'TabIndex': '=0', 'AccessibleLabel': '="Projets trouvés"'}, tpl, 'Vertical')},
    ]
    i = next(k for k, it in enumerate(ch) if f'{P}_galRes' in it)
    ch[i + 1:i + 1] = pop
    return ch


def poser_dates(num_fx, retour):
    """T22 (BEA R6) : ouvrir la mise à jour d'un projet avec la nature « Dates du projet » déjà choisie (formule de comportement, sans « = »).
    num_fx : formule du n° du projet (ThisItem.Num) ; retour : vue d'où l'on vient ("planning", "atlas", "file" ou "" pour le pilotage).
    À montrer seulement si gProjDroit (la mise à jour est réservée à ceux qui peuvent écrire)."""
    return (f'Navigate(Scr_ProjMaj, ScreenTransition.None, {{locMajProjet: {num_fx}, locMajMode: "maj", locMajRetour: "{retour}", '
            'locMajNatureInit: "Dates du projet"})')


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
RANG_H = 44                                 # ligne du tableau (12 lignes + légende)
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
    serre = dict(PaddingTop='=0', PaddingBottom='=0') if h < 24 else {}
    return [{f'{P}_lbl{nom}': lbl(texte, x, y, w, h, taille, '=gPal.AccentTexte', Underline='=true', Align=f'={align}', Wrap='=false',
                                  PaddingRight='=0', **serre, **vis)},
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
ORIGINE = 'If(IsBlank(locProjet) || IsBlank(locRetour), "pilotage", locRetour)'     # vue affichée comme active (arbitrage 12)
ORIGINE_NOM = 'Switch(locRetour, "planning", "Planning", "atlas", "Atlas", "file", "File de travail", "Pilotage")'
EXPORT_ETAT = 'If(IsBlank(gProjExport) || ProjJourDe(gProjExport.Le) <> Today(), "", gProjExport.Statut)'


def _haut():
    ch = [
        # titre : l'écran d'origine quand un projet est ouvert depuis le planning, l'atlas ou la file (arbitrage 12, D12)
        {f'{P}_lblTitre': lbl(f'=If(!IsBlank(locProjet) && !IsBlank(locRetour), {ORIGINE_NOM} & " · projet " & locProjet, "Pilotage par hôpital")',
                              72, 62, 640, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false', Live='=Live.Polite')},
        # sous-titre : la même phrase courte sur les quatre écrans (ProjFraicheur, arbitrage 2 décision 3) ; « TVAC » et le nombre de projets sont au panneau
        {f'{P}_lblSous': lbl(
            f'=If({PRET}, With({{t: {PORTEE}}}, ProjFraicheur(t)), '
            'gProjEtat = "erreur", "Liste des projets : lecture impossible", "Liste des projets : lecture en cours…")', 72, 102, 1020, 20, 10, '=gPal.Encre2',
            Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Live='=Live.Polite',
            Tooltip=f'=With({{t: {PORTEE}}}, ProjFraicheurDetail(t) & ". " & ProjFraicheurAide())')},
    ] + barre_vues(P, 'pilotage', actif_fx=ORIGINE,
                   clics={'pilotage': 'UpdateContext({locProjet: "", locRetour: "", locMsg: ""}); Set(gProj, Patch(gProj, {Vue: "pilotage"}))',
                          **{c: f'If(locRetour = "{c}" && !IsBlank(locProjet), {RETOUR[1:]}, Set(gProj, Patch(gProj, {{Vue: "{c}"}})); '
                                f'Navigate({e}, ScreenTransition.None))' for c, _t, e, _w in VUES[1:]}}) \
        + lue_relire(P, relire='ProjetsCharger(true); ProjExportLire()')
    # export (arbitrage 11, D13) : seulement ici ; libellé honnête tant que l'export n'est pas installé dans MIHA
    ch += [
        {f'{P}_btnExport': bouton(1072, 68, 234, 36, '=UpdateContext({locExport: !locExport}); If(!locExport, false, ProjExportLire())',
                                  f'=If(locExport, "Fermer le panneau d\'export", "Export du classeur : " & {fx_lab_export(EXPORT_ETAT)})',
                                  BorderColor='=gPal.Bouton', BorderThickness='=1', Fill='=If(locExport, gPal.Actif, gPal.Transparent)',
                                  Visible='=!(!IsBlank(locProjet) && !IsBlank(locRetour))')},
        {f'{P}_imgExport': img(f'=With({{s: {EXPORT_ETAT}}}, IcoSvg(Switch(s, "Prêt", "valider", "À vérifier", "alerte", "Erreur", "alerte", "En cours", '
                               '"actualiser", "exporter"), Switch(s, "À vérifier", gPal.HxAlerte, "Erreur", gPal.HxDanger, "", gPal.HxEncre2, gPal.HxAccentTexte), false))',
                               1084, 78, 16, 16, Visible='=!(!IsBlank(locProjet) && !IsBlank(locRetour))')},
        {f'{P}_lblExport': lbl(f'=With({{s: {EXPORT_ETAT}}}, Switch(s, "Prêt", "Classeur prêt", "À vérifier", "Classeur à vérifier", "Erreur", '
                               '"Export en erreur", "En cours", "Export en cours", "Exporter le classeur · bientôt"))', 1106, 68, 196, 36, 10,
                               f'=If(IsBlank({EXPORT_ETAT}), gPal.Encre2, gPal.Encre)', Wrap='=false', PaddingRight='=0', Visible='=!(!IsBlank(locProjet) && !IsBlank(locRetour))')},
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
            '"En cours", "export en cours", "pas encore disponible ; ouvrir le panneau"))')


# ---------------------------------------------------------------------- tableau des hôpitaux (4 colonnes)
# Population du tableau = celle qui est montrée : projets en cours, de la phase choisie et, si un point d'attention est ouvert, de ce
# point seulement (D4, arbitrage 8 : « chez qui »). Taux et jauge NEUTRES (arbitrage 2, décision 2 ; D23, F16) : le signal d'un hôpital
# est un marqueur à part, lettre et nombre des points d'attention calculables (« A 1 · D 3 », ProjMarques), sous le nom, seulement
# quand les données sont lues. Point ouvert (D27) : la colonne comparée suit le point (A : engagé / budget ; B : écart) ; C et D :
# seule la colonne du nombre reste.
LOCM = 'If(gProj.Regle = "A", "engage", gProj.Regle = "B", "ecart", locMesure)'
MESURE_T = f'Switch({LOCM}, "facture", "Facture", "ecart", "Estim", "Engage")'
MES_TITRE_T = f'Switch({LOCM}, "facture", "Facturé / budget", "ecart", "Écart estimation", "Engagé / budget")'
CD = 'gProj.Regle in ["C", "D"]'
EN_TAB = ('Filter(colProj, ProjEnCours(Phase) && (IsBlank(gProj.Phase) || Phase = gProj.Phase) && '
          '(IsBlank(gProj.Regle) || ProjRegle(gProj.Regle, ThisRecord)))')
TAB_ITEMS = (f'=With({{t: {EN_TAB}}}, ForAll(ProjTableau As l, With({{s: Filter(t, Switch(l.Type, "bassin", Bassin = l.Code, "site", Site = l.Code, true))}}, '
             '{Type: l.Type, Code: l.Code, Nom: l.Nom, Retrait: l.Retrait, '
             'Sous: Switch(l.Type, "bassin", CountRows(Filter(ProjSites, Bassin = l.Code)) & " hôpitaux", "total", CountRows(ProjSites) & " hôpitaux et entités", '
             'ProjSiteSous(l.Code)), N: CountRows(s), Budget: ProjSomme(s, "Budget"), NBudget: ProjNb(s, "Budget"), '
             f'Mes: If({LOCM} = "ecart", ProjEcart(s), ProjTaux(s, {MESURE_T})), NComp: ProjNbComp(s, {MESURE_T}), '
             'Marques: If(l.Type = "site" && IsBlank(gProj.Regle), ProjMarques(s), ""), '
             f'Base: If({LOCM} = "ecart", "écart net " & ProjEurSigne(ProjEcart(s)) & " sur " & ProjNbComp(s, "Estim") & " projets comparables, budget " & '
             f'ProjMontant(ProjBase(s, "Estim")), ProjPct(ProjTaux(s, {MESURE_T})) & " · " & ProjBaseTexte(s, {MESURE_T}))}})))')


def _tableau():
    sel = ('IsBlank(locProjet) && ((ThisItem.Type = "site" && ThisItem.Code = gProj.Site) || (ThisItem.Type = "bassin" && ThisItem.Code = gProj.Bassin) || '
           '(ThisItem.Type = "total" && IsBlank(gProj.Site) && IsBlank(gProj.Bassin)))')
    # projet ouvert : une seule ligne marquée, celle de l'hôpital du projet (arbitrage 12, D12)
    marque = f'(!IsBlank(locProjet) && ThisItem.Type = "site" && ThisItem.Code = {PJ}.Site)'
    clic = ('=If(ThisItem.Type = "total", Set(gProj, Patch(gProj, {Site: "", Bassin: ""})), ThisItem.Type = "bassin", '
            'Set(gProj, Patch(gProj, {Site: "", Bassin: If(gProj.Bassin = ThisItem.Code && IsBlank(locProjet), "", ThisItem.Code)})), '
            'Set(gProj, Patch(gProj, {Bassin: "", Site: If(gProj.Site = ThisItem.Code && IsBlank(locProjet), "", ThisItem.Code)}))); '
            'UpdateContext({locProjet: "", locMsg: "", locRetour: ""})')
    gras = 'If(ThisItem.Type = "site", FontWeight.Normal, FontWeight.Semibold)'
    x_nom = 'If(ThisItem.Retrait, 30, 16)'
    pct = f'{LOCM} <> "ecart"'
    vcol = f'!({CD})'
    aide = ('ThisItem.Nom & ", " & ThisItem.N & If(ThisItem.N > 1, " projets", " projet") & If(IsBlank(gProj.Regle), "", " au point " & gProj.Regle) & '
            '". Budget TVAC " & ProjMontant(ThisItem.Budget) & ", " & ProjCouv(ThisItem.NBudget, ThisItem.N) & ". " & ThisItem.Base & '
            'If(IsBlank(ThisItem.Marques), "", ". Points d\'attention : " & ThisItem.Marques)')
    x_marq = f'{x_nom} + RoundUp(LargeurTexte(ThisItem.Nom, 11, false) * 1.15, 0) + 10'      # après le nom ; marge : police réelle plus large
    tpl = [
        {f'{P}_rectTabFond': rect(0, 0, TW, RANG_H, '=If(ThisItem.Type = "site", gPal.Transparent, gPal.Inactif)')},
        {f'{P}_btnTab': bouton(0, 0, TW, RANG_H, clic, '=' + aide + f' & If({sel}, ". Affiché à droite", "")',
                               Fill=f'=If({sel}, gPal.Selection, gPal.Transparent)', DisplayMode=f'=If({PRET}, DisplayMode.Edit, DisplayMode.Disabled)',
                               Tooltip='=' + aide)},
        {f'{P}_rectTabBarre': rect(0, 0, 3, RANG_H, f'=If({sel} || {marque}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_rectTabLigne': rect(0, f'If(ThisItem.Type = "total", 0, {RANG_H - 1})', TW, 1, '=If(ThisItem.Type = "total", gPal.TraitFort, gPal.Ligne)')},
        {f'{P}_lblTabNom': lbl('=ThisItem.Nom', x_nom, 2, 172, 22, 11,
                               '=If(ThisItem.N = 0 && ' + PRET + ', gPal.Encre2, gPal.Encre)', '=' + gras, Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabSous': lbl('=If(' + marque + ', ThisItem.Code & " · projet ouvert", ThisItem.Sous)', x_nom, 22, 150, 18, 9,
                                '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        # marqueur des points d'attention de l'hôpital (« A 1 · D 3 ») : même couleur que les lettres du panneau ; rien avant la lecture
        {f'{P}_lblTabMarq': lbl('=ThisItem.Marques', x_marq, 2, f'Max(24, 206 - ({x_marq}))', 22, 9, '=gPal.Alerte', '=FontWeight.Semibold',
                                Wrap='=false', PaddingRight='=0', Visible=f'={PRET} && !IsBlank(ThisItem.Marques)')},
        {f'{P}_lblTabN': lbl(f'=If({PRET}, Text(ThisItem.N), gProjEtat = "erreur", "—", "…")', 186, 0, 48, RANG_H, 13, '=If(ThisItem.N = 0, gPal.Encre2, gPal.Encre)',
                             '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabBudget': lbl(f'=If(gProjEtat = "erreur", "—", !({PRET}), "…", ProjCourt(ThisItem.Budget))', 236, 2, 110, 22, 11,
                                  f'=If(IsBlank(ThisItem.Budget), {VIDE_COUL}, gPal.Encre)', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                                  Italic='=IsBlank(ThisItem.Budget)', Visible='=' + vcol)},
        {f'{P}_lblTabBudgetN': lbl(f'=If({PRET}, ThisItem.NBudget & "/" & ThisItem.N, "")', 236, 22, 110, 18, 9, '=gPal.Encre2', Align='=Align.Right',
                                   Wrap='=false', PaddingRight='=0', Visible='=' + vcol)},
        {f'{P}_rectTabJauge': rect(356, 13, 36, 4, '=gPal.Trait', Visible=f'={PRET} && {pct} && !IsBlank(ThisItem.Mes) && {vcol}')},
        {f'{P}_rectTabJaugeV': rect(356, 13, 'Min(36, RoundDown(36 * Coalesce(ThisItem.Mes, 0), 0))', 4, '=gPal.Encre2',
                                    Visible=f'={PRET} && {pct} && !IsBlank(ThisItem.Mes) && {vcol}')},
        {f'{P}_lblTabMes': lbl(f'=If(gProjEtat = "erreur", "—", !({PRET}), "…", {pct}, ProjPct(ThisItem.Mes), ProjSigne(ThisItem.Mes))',
                               f'If({pct} && !IsBlank(ThisItem.Mes), 394, 350)', 2, f'If({pct} && !IsBlank(ThisItem.Mes), 72, 116)', 22, 11,
                               f'=If(IsBlank(ThisItem.Mes), {VIDE_COUL}, gPal.Encre)',
                               f'=If(IsBlank(ThisItem.Mes), FontWeight.Normal, FontWeight.Semibold)', Align='=Align.Right', Wrap='=false',
                               PaddingRight='=0', Italic='=IsBlank(ThisItem.Mes)', Visible='=' + vcol)},
        {f'{P}_lblTabMesN': lbl(f'=If(!({PRET}), "", ThisItem.NComp = 0, "0 comparable", "sur " & ThisItem.NComp)', 350, 22, 116, 18, 9,
                                '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible='=' + vcol)},
    ]
    pied_y = TY + 41 + 12 * RANG_H + 2
    return [
        {f'{P}_rectTab': rect(TX, TY, TW, TH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblTabH1': lbl('="Hôpital"', TX + 16, TY, 160, 40, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblTabH2': lbl('=If(IsBlank(gProj.Regle), "Projets", "Point " & gProj.Regle)', TX + 176, TY, 58, 40, 10, '=gPal.Encre2', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblTabH3': lbl('="Budget TVAC" & Char(10) & "renseignés n/N"', TX + 236, TY + 2, 110, 36, 9, '=gPal.Encre2', Align='=Align.Right',
                              PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0', Visible=f'=!({CD})')},
        {f'{P}_lblTabH4': lbl(f'={MES_TITRE_T} & Char(10) & "n comparables"', TX + 350, TY + 2, f'If(IsBlank(gProj.Regle), 100, 116)', 36, 9, '=gPal.Encre2',
                              Align='=Align.Right', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0', Visible=f'=!({CD})')},
        {f'{P}_imgTabH4': img('=IcoSvg("suivant", gPal.HxAccentTexte, false)', TX + 452, TY + 13, 12, 12, Visible='=IsBlank(gProj.Regle)')},
        {f'{P}_btnTabH4': bouton(TX + 350, TY + 2, 118, 36, '=UpdateContext({locMesure: Switch(locMesure, "facture", "ecart", "ecart", "engage", "facture")})',
                                 f'="Colonne comparée : " & {MES_TITRE} & ". Passer à : " & Switch(locMesure, "facture", "écart estimation", "ecart", '
                                 '"engagé / budget", "facturé / budget")', Tooltip='="Changer la colonne comparée"', Visible='=IsBlank(gProj.Regle)')},
        {f'{P}_rectTabSep': rect(TX, TY + 40, TW, 1, '=gPal.Trait')},
        {f'{P}_galTab': C('Gallery@2.15.0', {'Items': TAB_ITEMS, 'X': f'={TX}', 'Y': f'={TY + 41}', 'Width': f'={TW}', 'Height': f'={12 * RANG_H}',
                                             'TemplateSize': f'={RANG_H}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                             'BorderThickness': '=0', 'AccessibleLabel': '="Hôpitaux et bassins : nombre de projets, budget, colonne comparée"',
                                             'TabIndex': '=0'}, tpl, 'Vertical')},
        # pied (arbitrage 3, F13) : le total n'est pas la somme des lignes arrondies ; la couleur d'alerte dit d'où elle vient
        {f'{P}_lblTabPied': lbl('=If(IsBlank(gProj.Regle), "A 1 : un projet de l\'hôpital au point A · ", "") & If(' + CD + ', "", "M€ TVAC arrondis, exact au survol")', TX + 16, pied_y, TW - 32, 20, 9,
                                '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', PaddingLeft='=0')},
    ]


# ---------------------------------------------------------------------- panneau : lecture, erreur
def _etats():
    v = f'!({PRET})'
    return [
        {f'{P}_lblEtatT': lbl('=If(gProjEtat = "erreur", "Lecture impossible", "Total HELORA")', PX + 18, PY + 12, 600, 30, 15,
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


# ---------------------------------------------------------------------- panneau : Total HELORA (sans portée)
# Ordre (arbitrage 7, D1) : points d'attention, puis montants, puis phases sur une ligne ; une seule ligne de méthode au pied (D2).
MONT_R = (  # deux lignes de la colonne « Rapport au budget » : le rapport, puis sa base (F2) ; l'écart décomposé (F3)
    'R1: Switch(m.k, "Budget", If(ProjNb(t, "Budget") = 0, "aucun projet n\'a de budget", ProjNb(t, "Budget") = CountRows(t), "sur les " & CountRows(t) & '
    '" projets", "sur " & ProjNb(t, "Budget") & " des " & CountRows(t) & " projets · " & (CountRows(t) - ProjNb(t, "Budget")) & " sans budget"), '
    '"Estim", If(ProjNbComp(t, "Estim") = 0, "écart non calculable", "écart net " & ProjSigne(ProjEcart(t)) & " · " & '
    'ProjPctSigne(ProjEcart(t) / ProjBase(t, "Estim")) & " de leur budget"), '
    'If(ProjNbComp(t, m.k) = 0, "non calculable", ProjPct(ProjTaux(t, m.k)) & " du budget")), '
    'R2: Switch(m.k, "Budget", "", '
    '"Estim", If(ProjNbComp(t, "Estim") = 0, "aucun projet n\'a une estimation et un budget > 0 €", ProjNbComp(t, "Estim") & " projets, budget " & '
    'ProjCourt(ProjBase(t, "Estim")) & " · " & ProjNbHausse(t) & If(ProjNbHausse(t) > 1, " hausses ", " hausse ") & ProjSigne(ProjHausse(t)) & " · " & '
    'ProjNbBaisse(t) & If(ProjNbBaisse(t) > 1, " baisses ", " baisse ") & ProjSigne(ProjBaisse(t))), ProjBaseTexte(t, m.k)), '
    # montants exacts au survol (F21 : les composantes arrondies ne refont pas le total affiché)
    'X: Switch(m.k, "Budget", ProjMontant(ProjSomme(t, "Budget")), "Estim", "écart net " & ProjEurSigne(ProjEcart(t)) & " ; hausses " & '
    'ProjEurSigne(ProjHausse(t)) & " ; baisses " & ProjEurSigne(ProjBaisse(t)) & " ; budget des comparables " & ProjMontant(ProjBase(t, "Estim")), '
    'ProjMontant(ProjSommeComp(t, m.k)) & " sur " & ProjMontant(ProjBase(t, m.k)) & " de budget")')
HORS = ('With({h: ProjEstimHors(' + EN_COURS + ')}, If(IsEmpty(h), "Estimations sans budget comparable : aucune.", '
        '"Estimations sans budget comparable : " & CountRows(h) & ", soit " & ProjCourt(Sum(h, Estim)) & '
        '" (" & CountIf(h, IsBlank(Budget)) & " sans budget" & With({z: CountIf(h, !IsBlank(Budget))}, If(z = 0, "", ", " & z & " à 0 € : point C")) & '
        '"), hors écart"))')
JOURNAL_PIED = (
    'With({r: Filter(colProjJournal, !Fictif && ProjetId in colProj.ID), f: CountIf(colProjJournal, Fictif)}, If(!IsBlank(gProjJournalErreur), '
    '"Journal des modifications illisible : " & gProjJournalErreur, IsEmpty(r), "Aucune modification enregistrée dans MIHA à ce jour" & '
    'If(f = 0, ".", " (" & f & If(f > 1, " lignes fictives d\'essai, exclues).", " ligne fictive d\'essai, exclue).")), '
    'With({m: CountRows(Distinct(r, If(IsBlank(MiseAJour), "ligne-" & ID, MiseAJour))), h: ProjNbHorsJournal(), '
    'lots: Distinct(Filter(r, Champ in ["Budget TVAC", "Estimation revue TVAC", "Engagé réel TVAC", "Facturé TVAC"] && !IsBlank(MiseAJour)), MiseAJour)}, '
    'm & If(m > 1, " mises à jour enregistrées", " mise à jour enregistrée") & " dans MIHA, la dernière le " & Text(Max(r, Le), "dd/mm/yyyy") & '
    'If(h > 0, " · " & h & If(h > 1, " projets dont la liste diffère du journal", " projet dont la liste diffère du journal") & " : à vérifier", "") & '
    'With({k: ProjNbHorsRepris()}, If(k = 0, "", " · " & k & If(k > 1, " projets probablement repris", " projet probablement repris") & '
    '" d\'un fichier de contrôle après MIHA")) & '
    'If(IsEmpty(lots), "", " · mises à jour de montants sans justificatif : " & CountIf(ForAll(lots As l, IsBlank(LookUp(colProjJustif, MiseAJour = l.Value).ID)), '
    'Value) & " sur " & CountRows(lots)) & If(gProjJournalPartiel, " (" & ProjLimiteLignes & " dernières lignes lues)", "") & ".")))')


def _groupe():
    v = '=' + M_GROUPE
    x0, y0 = PX + 18, PY
    L = PW - 36
    regles = (f'=With({{t: {EN_COURS}}}, ForAll(ProjRegles As r, {{Lettre: r.Lettre, Titre: r.Titre, Ok: ProjRegleOk(r.Lettre), '
              'N: CountIf(t, ProjRegle(r.Lettre, ThisRecord)), Texte: ProjRegleTexte(r.Lettre)}))')
    tpl_r = [
        {f'{P}_rectGrA': rect(0, 39, L, 1, '=gPal.Ligne')},
        {f'{P}_rectGrAL': rect(0, 9, 22, 22, '=gPal.Transparent', BorderColor='=If(ThisItem.Ok && ThisItem.N > 0, gPal.Alerte, gPal.Encre2)', BorderThickness='=1')},
        {f'{P}_lblGrAL': lbl('=ThisItem.Lettre', 0, 9, 22, 22, 9, '=If(ThisItem.Ok && ThisItem.N > 0, gPal.Alerte, gPal.Encre)', '=FontWeight.Semibold',
                             Align='=Align.Center', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblGrAN': lbl('=ThisItem.Titre', 34, 2, 560, 20, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblGrAD': lbl('=If(ThisItem.Ok, ThisItem.Texte, "non calculé : réglage illisible ou absent dans « MIHA - Paramètres »")', 34, 21, 580, 18, 9,
                             '=If(ThisItem.Ok, gPal.Encre2, gPal.Danger)', Wrap='=false')},
        {f'{P}_lblGrAC': lbl('=If(ThisItem.Ok, Text(ThisItem.N), "non calculé")', 600, 0, 132, 40, 'If(ThisItem.Ok, 15, 10)',
                             '=If(ThisItem.Ok, gPal.Encre, gPal.Danger)', '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_imgGrA': img('=IcoSvg("suivant", gPal.HxEncre2, false)', 738, 13, 14, 14, Visible='=ThisItem.Ok')},
        {f'{P}_btnGrA': bouton(0, 0, L, 40, '=Set(gProj, Patch(gProj, {Regle: ThisItem.Lettre, Site: "", Bassin: ""}))',
                               '="Point d\'attention " & ThisItem.Lettre & ", " & ThisItem.Titre & " : " & If(ThisItem.Ok, ThisItem.N & " projets. " & '
                               'ThisItem.Texte & ". Voir la liste et la répartition par hôpital", "non calculé, réglage illisible ou absent")',
                               DisplayMode='=If(ThisItem.Ok, DisplayMode.Edit, DisplayMode.Disabled)')},
    ]
    montants = (f'=With({{t: {EN_COURS}}}, ForAll(Table(' + ', '.join(f'{{k: "{k}", Lib: "{COURT[k]}"}}' for k, _n, _c in MONTANTS) + ') As m, '
                '{Lib: m.Lib, Somme: ProjSomme(t, m.k), N: ProjNb(t, m.k), Total: CountRows(t), ' + MONT_R + '}))')
    tpl_m = [
        {f'{P}_rectGrM': rect(0, 43, L, 1, '=gPal.Ligne')},
        {f'{P}_lblGrML': lbl('=ThisItem.Lib', 0, 0, 128, 44, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblGrMV': lbl('=ProjCourt(ThisItem.Somme)', 128, 0, 96, 44, 11, f'=If(IsBlank(ThisItem.Somme), {VIDE_COUL}, gPal.Encre)', '=FontWeight.Semibold',
                             Align='=Align.Right', Wrap='=false', PaddingRight='=0', Italic='=IsBlank(ThisItem.Somme)',
                             Tooltip='=ProjMontant(ThisItem.Somme)')},
        {f'{P}_rectGrMP': rect(236, 20, 36, 4, '=gPal.Trait')},
        {f'{P}_rectGrMB': rect(236, 20, 'RoundDown(36 * ThisItem.N / Max(ThisItem.Total, 1), 0)', 4, '=gPal.AccentTexte')},
        {f'{P}_lblGrMN': lbl('=ThisItem.N & "/" & ThisItem.Total', 278, 0, 54, 44, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblGrMR1': lbl('=ThisItem.R1', 336, 'If(IsBlank(ThisItem.R2), 11, 3)', L - 336, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                              PaddingRight='=0', Tooltip='=ThisItem.X')},
        {f'{P}_lblGrMR2': lbl('=ThisItem.R2', 336, 23, L - 336, 18, 9, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0',
                              Tooltip='=ThisItem.X', Visible='=!IsBlank(ThisItem.R2)')},
        # T22, tour 3 (F4) : « n hausses … · 1 baisse … » ouvre la liste des écarts calculables de la File (hausses et baisses ; entrée de B)
        {f'{P}_btnGrMEcarts': bouton(336, 23, L - 336, 18, '=Set(gProj, Patch(gProj, {Vue: "file"})); '
                                     'Navigate(Scr_ProjFile, ScreenTransition.None, {locFilOnglet: "ecart", locFilEcarts: true})',
                                     '="Voir dans la File les écarts calculables, hausses et baisses : " & ThisItem.R2',
                                     HoverFill=miha.SURVOL, PressedFill=miha.APPUI, Tooltip='="Voir les écarts calculables (hausses et baisses) dans la File"',
                                     Visible=f'={PRET} && ThisItem.Lib = "{COURT["Estim"]}" && !IsBlank(ThisItem.R2)')},
    ]
    phases = '=ForAll(Filter(ProjPhases, Rang <= 4) As ph, {Nom: ph.Nom, N: CountIf(colProj, Phase = ph.Nom)})'
    sel = 'gProj.Phase = ThisItem.Nom'
    lph = L // 4
    tpl_ph = [
        {f'{P}_rectGrPh': rect(0, 0, lph - 6, 30, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                               BorderThickness='=1')},
        {f'{P}_imgGrPh': img('=ProjCransSvg(ThisItem.Nom, gPal.HxAccentTexte, gPal.HxTraitFort)', 10, 11, 37, 8, AccessibleLabel='=ProjCransTexte(ThisItem.Nom)')},
        {f'{P}_lblGrPhN': lbl('=Text(ThisItem.N)', 50, 0, 24, 30, 12, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblGrPhL': lbl('=ThisItem.Nom', 80, 0, lph - 86, 30, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
        {f'{P}_btnGrPh': bouton(0, 0, lph - 6, 30, f'=Set(gProj, Patch(gProj, {{Phase: If({sel}, "", ThisItem.Nom)}}))',
                                f'=ThisItem.Nom & " : " & ThisItem.N & " projets. " & If({sel}, "Retirer le filtre de phase", "Filtrer sur cette phase")')},
    ]
    gal = lambda nom, items, x, y, w, h, ts, tpl, var, lab: {f'{P}_gal{nom}': C('Gallery@2.15.0', {  # noqa: E731
        'Items': items, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'TemplateSize': f'={ts}', 'TemplatePadding': '=0',
        'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': v, 'TabIndex': '=0', 'AccessibleLabel': lab}, tpl, var)}
    ch = [
        {f'{P}_lblGrT': lbl('="Total HELORA"', x0, y0 + 12, 500, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false',
                            Live='=Live.Polite', Visible=v)},
        {f'{P}_lblGrSous': lbl(f'=CountRows({EN_COURS}) & " projets en cours" & If(IsBlank(gProj.Phase), "", " en " & gProj.Phase) & " · " & '
                               'CountRows(ProjSites) & " hôpitaux et entités"', x0, y0 + 42, L, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        # 1. points d'attention
        {f'{P}_lblGrAT': lbl('="Points d\'attention"', x0, y0 + 68, 200, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        # seulement en cas d'erreur de lecture des réglages (R6) ; la méthode est au pied (D22)
        {f'{P}_lblGrAS': lbl('="« MIHA - Paramètres » illisible : " & gProjParamErreur', x0 + 200, y0 + 68, L - 200, 24, 10, '=gPal.Danger', Wrap='=false',
                             Visible=f'{v} && !IsBlank(gProjParamErreur)', Tooltip='=gProjParamErreur')},
        gal('Regles', regles, x0, y0 + 94, L, 4 * 40, 40, tpl_r, 'Vertical', '="Points d\'attention A à D"'),
        # 2. montants
        {f'{P}_lblGrMT': lbl('="Montants TVAC"', x0, y0 + 262, 150, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{P}_lblGrMH1': lbl('="Montant"', x0, y0 + 286, 110, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblGrMH2': lbl('="Somme"', x0 + 128, y0 + 286, 96, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
        {f'{P}_lblGrMH3': lbl('="Renseignés"', x0 + 236, y0 + 286, 96, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblGrMH4': lbl('="Rapport au budget, puis sa base"', x0 + 336, y0 + 286, L - 336, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        gal('Montants', montants, x0, y0 + 304, L, 4 * 44, 44, tpl_m, 'Vertical', '="Montants TVAC : somme, couverture, rapport au budget et sa base"'),
        {f'{P}_lblGrHorsT': lbl('=' + HORS, x0, y0 + 482, L - 80, 20, 10, '=gPal.Encre', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible=v,
                               Tooltip='="Estimations dont le projet n\'a pas de budget TVAC, ou un budget à 0 € : comparées à rien, elles ne sont pas dans l\'écart net."')},
    ] + lien('GrHors', x0 + L - 76, y0 + 482, 76, 20, '="Voir la file"',
             '=Set(gProj, Patch(gProj, {Vue: "file"})); Navigate(Scr_ProjFile, ScreenTransition.None, {locFilOnglet: "budget"})',
             '="Voir la file : File de travail, onglet Budget à encoder"', taille=9, align='Align.Right', Visible=v) + [
        # 3. phases, sur une ligne (les onglets de phase portent les mêmes nombres : D1)
        gal('Phases', phases, x0, y0 + 508, L, 30, lph, tpl_ph, 'Horizontal', '="Projets en cours par phase : cliquer pour filtrer"'),
        # pied : une ligne de méthode (D2) ; le journal, calculé (D2, F7, F11)
        {f'{P}_lblGrMethode': lbl('="Sommes des seuls montants renseignés (n/N), à ne pas soustraire · rapports si budget > 0 € · arrondis, exact au survol"',
                                  x0, y0 + 542, L, 18, 9, '=gPal.Encre2', Wrap='=false',
                                  PaddingTop='=0', PaddingBottom='=0', Visible=v)},
        {f'{P}_lblGrPied': lbl('=' + JOURNAL_PIED, x0, y0 + 560, L, 32, 9, f'=If(IsBlank(gProjJournalErreur) && ProjNbHorsJournal() = 0, gPal.Encre2, gPal.Alerte)',
                               Visible=v, VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingBottom='=0', Tooltip='=ProjFraicheurAide()')},
    ]
    return ch


# ---------------------------------------------------------------------- panneau : liste des projets d'une portée
# Sans point d'attention : groupés par phase (ordre du cycle, arbitrage 4), budget décroissant ; colonnes Budget TVAC, montant comparé,
# rapport du projet. Point d'attention ouvert (arbitrage 8, F4, D4) : une liste plate triée par ampleur (ProjOrdreRegle), et les
# colonnes de la règle : A budget, engagé, engagé − budget ; B budget, estimation, écart (% du budget) ; C budget et motif ; D N° FM et
# suivi. Montants d'un projet : ProjMontant, en euros (arbitrage 3, F13).
CMP = 'Switch(locMesure, "facture", p.Facture, "ecart", p.Estim, p.Engage)'
LIGNE_LI = ('{Entete: false, Rang: ProjPhaseRang(p.Phase), Phase: p.Phase, N: 0, ID: p.ID, Num: p.Num, Intitule: p.Intitule, Site: p.Site, '
            'C1: If(gProj.Regle = "D", Coalesce(p.FM, "non renseigné"), ProjMontant(p.Budget)), '
            'C1Vide: If(gProj.Regle = "D", IsBlank(p.FM), IsBlank(p.Budget)), '
            'C2: Switch(gProj.Regle, "A", ProjMontant(p.Engage), "B", ProjMontant(p.Estim), "C", ProjRegleMotif("C", p), "D", ProjRegleMotif("D", p), '
            f'ProjMontant({CMP})), '
            f'C2Vide: Switch(gProj.Regle, "A", IsBlank(p.Engage), "B", IsBlank(p.Estim), "C", false, "D", IsBlank(p.SuiviAu), IsBlank({CMP})), '
            # écart d'un projet : ProjEcartTexte, la même écriture que chez B (arbitrage 2, décision 1)
            'C3: Switch(gProj.Regle, "A", ProjEcartTexte(p.Engage, p.Budget), "B", ProjEcartTexte(p.Estim, p.Budget), ""), '
            # sans point : budget et montant comparé tous deux vides = une seule mention sur les deux colonnes (D26)
            f'Vide2: IsBlank(gProj.Regle) && IsBlank(p.Budget) && IsBlank({CMP}), '
            'Sig: ProjSignaux(p)}')
ENTETE_LI = ('{Entete: true, Rang: ph.Rang, Phase: ph.Nom, N: CountIf(t, Phase = ph.Nom), ID: 0, Num: "", Intitule: "", Site: "", C1: "", C1Vide: false, '
             'C2: "", C2Vide: false, C3: "", Vide2: false, Sig: ""}')
LISTE_ITEMS = (f'=With({{t: {PORTEE}}}, If(IsBlank(gProj.Regle), Ungroup(ForAll(Filter(ProjPhases, Rang <= 4 && CountIf(t, Phase = Nom) > 0) As ph, '
               f'{{G: Ungroup(Table({{L: Table({ENTETE_LI})}}, {{L: ForAll(Filter(ProjOrdre(t), Phase = ph.Nom) As p, {LIGNE_LI})}}), L)}}), G), '
               f'ForAll(ProjOrdreRegle(t, gProj.Regle) As p, {LIGNE_LI})))')
OUVRE_LIGNE = ('=UpdateContext({locProjet: ThisItem.Num, locOnglet: "dates", locRetour: "", locMsg: "", locFictif: false}); '
               'ProjOuvrir(ThisItem.ID)')
LARGE = 'gProj.Regle in ["C", "D"]'                  # C et D : la deuxième colonne (motif, suivi) prend aussi la place de la troisième
XC1, XC2, XC3, XPT = 344, 444, 544, 742       # point ouvert : colonnes de 96, 96 et 192 px ; « Points » à droite
NC1, NC2 = 540, 634                            # sans point (14 px avant « Points ») : budget (92) et montant comparé (94) ; l'intitulé prend le reste (D26)
NR = 'IsBlank(gProj.Regle)'
RH_LI = 36                                     # deux lignes d'intitulé si besoin (D26)


def _liste():
    v = '=' + M_LISTE
    x0, y0 = PX, PY
    multi = 'IsBlank(gProj.Site)'
    n = f'CountRows({PORTEE})'
    nc = '!IsBlank(gProj.Regle) && !ProjRegleOk(gProj.Regle)'
    sous = (f'=If(!IsBlank(gProj.Site), ProjSiteSous(gProj.Site) & If(IsBlank(gProj.Bassin) && !IsBlank(ProjBassin(gProj.Site)), " · Bassin " & '
            f'ProjBassin(gProj.Site), ""), !IsBlank(gProj.Bassin), CountRows(Filter(ProjSites, Bassin = gProj.Bassin)) & " hôpitaux", '
            f'ProjRegleTexte(gProj.Regle) & ", trié par ampleur") & " · " & {n} & If({n} > 1, " projets", " projet") & If(IsBlank(gProj.Phase), "", " en " & gProj.Phase) & '
            # D2 : les points d'attention de la portée, en texte (sans toucher au tableau)
            f'If(!IsBlank(gProj.Regle), "", With({{m: ProjMarques({PORTEE})}}, If(IsBlank(m), "", " · points " & m)))')
    ch = [
        {f'{P}_lblLiT': lbl('=ProjPorteeNom(gProj.Site, gProj.Bassin, gProj.Regle)', x0 + 18, y0 + 12, 720, 30, 15, '=gPal.Encre', '=FontWeight.Semibold',
                            Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', Visible=v)},
        {f'{P}_lblLiSous': lbl(sous, x0 + 18, y0 + 42, 720, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_imgLiFermer': img('=IcoSvg("fermer", gPal.HxEncre2, false)', x0 + 752, y0 + 20, 16, 16, Visible=v)},
        {f'{P}_btnLiFermer': bouton(x0 + 744, y0 + 12, 32, 32, '=Set(gProj, Patch(gProj, {Site: "", Bassin: "", Regle: ""}))', '="Revenir au total HELORA"',
                                    Tooltip='="Revenir au total HELORA"', Visible=v)},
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
                                    PaddingRight='=0', Visible=v, Tooltip=f'=ProjMontant(ProjSomme({PORTEE}, "{k}"))')},
        ]
    h1 = 'Switch(gProj.Regle, "D", "N° FM", "Budget TVAC")'
    h2 = ('Switch(gProj.Regle, "A", "Engagé", "B", "Estimation revue", "C", "Motif", "D", "Suivi budgétaire", '
          'Switch(locMesure, "facture", "Facturé", "ecart", "Estimation revue", "Engagé"))')
    h3 = 'Switch(gProj.Regle, "A", "Engagé − budget", "B", "Écart (% du budget)", "")'
    vide2 = 'Switch(locMesure, "facture", "budget et facturé non renseignés", "ecart", "budget et estimation non renseignés", "budget et engagé non renseignés")'
    x1, x2 = f'If({NR}, {NC1}, {XC1})', f'If({NR}, {NC2}, {XC2})'
    w2 = f'If({NR}, 94, {LARGE}, {XPT - XC2 - 6}, 96)'
    ch += [
        {f'{P}_lblLiH1': lbl('="Phase"', x0 + 16, y0 + 132, 44, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblLiH2': lbl('="N°"', x0 + 60, y0 + 132, 50, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblLiH3': lbl(f'=If({multi}, "Site   ", "") & Switch(gProj.Regle, "", "Intitulé · budget décroissant", "D", "Intitulé · par n°", "Intitulé · par ampleur")',
                             x0 + 114, y0 + 132, XC1 - 120, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblLiH4': lbl('=' + h1, f'{x0} + {x1}', y0 + 132, f'If({NR}, 92, 96)', 24, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                             PaddingRight='=0', Visible=v)},
        {f'{P}_lblLiH5': lbl('=' + h2, f'If({LARGE}, {x0 + XC2}, {x0} + {x2} - 6)', y0 + 132, f'If({LARGE}, {XPT - XC2 - 6}, {w2} + 6)', 24, 9,
                             '=gPal.Encre2', Align=f'=If({LARGE}, Align.Left, Align.Right)', Wrap='=false', PaddingRight='=0',
                             PaddingLeft=f'=If({LARGE}, 12, 0)', Visible=v)},
        {f'{P}_lblLiH6': lbl('=' + h3, x0 + XC3, y0 + 132, XPT - XC3 - 6, 24, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                             Visible=f'{v} && gProj.Regle in ["A", "B"]')},
        {f'{P}_lblLiH7': lbl('="Points"', x0 + XPT, y0 + 132, 46, 24, 9, '=gPal.Encre2', Wrap='=false', Visible=v,
                             Tooltip='="Points d\'attention du projet (A à D)"')},
        {f'{P}_rectLiSepH': rect(x0, y0 + 156, PW, 1, '=gPal.Trait', Visible=v)},
    ]
    ent = 'ThisItem.Entete'
    pr = '!ThisItem.Entete'
    xi = f'If({multi}, 156, 114)'
    vide = lambda k: dict(Color=f'=If(ThisItem.{k}Vide, {VIDE_COUL}, gPal.Encre)', Italic=f'=ThisItem.{k}Vide')  # noqa: E731
    R = RH_LI
    tpl = [
        {f'{P}_rectLiEnt': rect(0, 0, PW, R, '=gPal.Inactif', Visible='=' + ent)},
        {f'{P}_btnLiLigne': bouton(0, 0, PW, R, OUVRE_LIGNE, '="Projet " & ThisItem.Num & ", " & ThisItem.Intitule & ", " & ThisItem.Phase & ", " & '
                                   f'If(ThisItem.Vide2, {vide2}, {h1} & " " & ThisItem.C1 & ", " & {h2} & " " & ThisItem.C2) & '
                                   f'If(IsBlank(ThisItem.C3), "", ", " & {h3} & " " & ThisItem.C3) & '
                                   'If(IsBlank(ThisItem.Sig), "", ", points " & ThisItem.Sig) & ". Ouvrir la vue projet"', Visible='=' + pr)},
        {f'{P}_rectLiLigne': rect(0, R - 1, PW, 1, '=gPal.Ligne')},
        {f'{P}_imgLiCrans': img('=ProjCransSvg(ThisItem.Phase, gPal.HxAccentTexte, gPal.HxTraitFort)', 16, (R - 8) // 2, 37, 8,
                                AccessibleLabel='=ProjCransTexte(ThisItem.Phase)')},
        {f'{P}_lblLiEnt': lbl('=ThisItem.Phase & "   " & ThisItem.N & If(ThisItem.N > 1, " projets", " projet")', 60, 0, 400, R, 11, '=gPal.Encre',
                              '=FontWeight.Semibold', Wrap='=false', Visible='=' + ent)},
        {f'{P}_lblLiNum': lbl('=ThisItem.Num', 60, 0, 52, R, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', Visible='=' + pr)},
        {f'{P}_lblLiSite': lbl('=ThisItem.Site', 114, 0, 40, R, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', Visible=f'={pr} && {multi}')},
        # intitulé lisible : jusqu'à deux lignes (D26)
        # deux lignes au plus : CoupeTexte (T20) sur la largeur de deux lignes, perte au retour à la ligne comprise
        {f'{P}_lblLiInt': lbl(f'=CoupeTexte(ThisItem.Intitule, 10, RoundDown(2 * (If(ThisItem.Vide2, {NC1 - 34}, {x1} - 4) - {xi} - 5) * 0.8 / 1.15, 0))', xi, 0,
                              f'If(ThisItem.Vide2, {NC1 - 34}, {x1} - 4) - {xi}', R, 10, '=gPal.Encre', Visible='=' + pr, Tooltip='=ThisItem.Intitule',
                              PaddingTop='=0', PaddingBottom='=0', VerticalAlign='=VerticalAlign.Middle')},
        {f'{P}_lblLiC1': lbl('=ThisItem.C1', x1, 0, f'If({NR}, 92, 96)', R, 10, **vide('C1'), Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                             Visible=f'={pr} && !ThisItem.Vide2', Tooltip='=ThisItem.C1')},
        {f'{P}_lblLiC2': lbl('=ThisItem.C2', x2, 0, w2, R, f'If({LARGE}, 9, 10)', **vide('C2'),
                             Align=f'=If({LARGE}, Align.Left, Align.Right)', Wrap='=false', PaddingRight='=0', PaddingLeft=f'=If({LARGE}, 12, 0)',
                             Visible=f'={pr} && !ThisItem.Vide2', Tooltip='=ThisItem.C2')},
        {f'{P}_lblLiVide2': lbl('=' + vide2, NC1 - 30, 0, NC2 + 94 - NC1 + 30, R, 9, f'={VIDE_COUL}', Italic='=true', Align='=Align.Right', Wrap='=false',
                                PaddingRight='=0', Visible='=ThisItem.Vide2')},
        {f'{P}_lblLiC3': lbl('=ThisItem.C3', XC3, 0, XPT - XC3 - 6, R, 10, '=gPal.Encre', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                             Visible=f'={pr} && gProj.Regle in ["A", "B"]', Tooltip='=ThisItem.C3')},
        {f'{P}_lblLiSig': lbl('=ThisItem.Sig', XPT, 0, 46, R, 10, '=gPal.Alerte', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', Visible='=' + pr,
                              Tooltip='=Concat(Split(ThisItem.Sig, " "), If(IsBlank(Value), "", Value & " : " & ProjRegleTitre(Value)), " ; ")')},
    ]
    ch += [
        {f'{P}_galListe': C('Gallery@2.15.0', {'Items': LISTE_ITEMS, 'X': f'={x0}', 'Y': f'={y0 + 157}', 'Width': f'={PW}', 'Height': f'={PH - 157 - 2}',
                                               'TemplateSize': f'={RH_LI}', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                               'BorderThickness': '=0', 'Visible': v, 'TabIndex': '=0',
                                               'AccessibleLabel': '="Projets de " & ProjPorteeNom(gProj.Site, gProj.Bassin, gProj.Regle) & If(IsBlank(gProj.Regle), '
                                                                  '", groupés par phase", ", triés par ampleur")'},
                            tpl, 'Vertical')},
        # point d'attention non calculable : le dire, jamais « aucun projet » (arbitrage 6, R2 de B)
        {f'{P}_lblLiVide': lbl(f'=If({nc}, "Point d\'attention " & gProj.Regle & " non calculé : réglage illisible ou absent dans « MIHA - Paramètres ». Aucune liste '
                               'n\'est affichée à sa place.", "Aucun projet en cours pour cette portée" & If(IsBlank(gProj.Phase), ".", " en " & gProj.Phase & "."))',
                               x0 + 18, y0 + 170, 740, 44, 11, f'=If({nc}, gPal.Danger, gPal.Encre2)', VerticalAlign='=VerticalAlign.Top',
                               Visible=f'={M_LISTE} && {n} = 0')},
    ]
    return ch


# ---------------------------------------------------------------------- panneau : vue projet
PORTEE_COURT = ('If(!IsBlank(gProj.Regle) && IsBlank(gProj.Site) && IsBlank(gProj.Bassin), "Point d\'attention " & gProj.Regle, '
                'If(!IsBlank(gProj.Site), ProjSiteNom(gProj.Site), !IsBlank(gProj.Bassin), "Bassin " & gProj.Bassin, "Total HELORA") & '
                'If(IsBlank(gProj.Regle), "", " · point " & gProj.Regle))')
RETOUR_TXT = (f'Switch(locRetour, "planning", "Planning", "atlas", "Atlas", "file", "File de travail", '
              f'{PORTEE_COURT} & " · " & CountRows({PORTEE}) & If(CountRows({PORTEE}) > 1, " projets", " projet"))')
RETOUR = ('=Switch(locRetour, "planning", Navigate(Scr_ProjPlanning, ScreenTransition.None), "atlas", Navigate(Scr_ProjAtlas, ScreenTransition.None), '
          '"file", Navigate(Scr_ProjFile, ScreenTransition.None), UpdateContext({locProjet: "", locMsg: ""}))')
LISTE_ORD = f'If(IsBlank(gProj.Regle), ProjOrdre({PORTEE}), ProjOrdreRegle({PORTEE}, gProj.Regle))'   # même ordre que la liste affichée
RANG = f'ProjRangDans({LISTE_ORD}, locProjet)'
# rapprochement nuancé par la date du suivi (F17) : un suivi daté après le dernier changement journalisé = reprise probable du fichier de contrôle
HORS_VUE = (f'With({{p: {PJ}}}, With({{h: ProjHorsJournal(p), dj: ProjJourJournal(p)}}, If(IsBlank(h), "", '
            '!IsBlank(p.SuiviAu) && p.SuiviAu > dj, "À noter : " & h & " — valeur probablement reprise du fichier de contrôle du " & '
            'Text(p.SuiviAu, "dd/mm/yyyy") & " (hors MIHA), après le dernier changement inscrit au journal.", '
            '"À vérifier : " & h & " — la liste diffère du dernier changement inscrit au journal (modifié hors MIHA, ou ligne de journal manquante)" & '
            'If(!IsBlank(p.SuiviAu) && p.SuiviAu = dj, " ; suivi du même jour : cas ambigu", "") & ".")))')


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
        cible = f'Index({LISTE_ORD}, {RANG} + ({delta})).Num'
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
        {f'{P}_lblVuFM': lbl(f'=With({{p: {PJ}}}, "N° FM " & Coalesce(p.FM, "non renseigné") & If(ProjFmProvisoire(p.FM), "", With({{a: Filter(colProj, '
                             'FM = p.FM && Num <> p.Num)}, If(IsEmpty(a), "", " · aussi porté par " & Concat(a, Num, ", ")))))', x0 + 180, y0 + 100,
                             f'If(!IsBlank({PJ}.FM) && ProjFmProvisoire({PJ}.FM), 180, 300)', 20, 10, '=gPal.Encre', Wrap='=false', Visible=v, Tooltip='=Self.Text')},
        {f'{P}_rectVuProv': rect(x0 + 362, y0 + 101, 74, 18, '=gPal.Transparent', BorderColor='=gPal.Encre2', BorderThickness='=1',
                                 Visible=f'{v} && !IsBlank({PJ}.FM) && ProjFmProvisoire({PJ}.FM)')},
        {f'{P}_lblVuProv': lbl('="provisoire"', x0 + 362, y0 + 101, 74, 18, 9, '=gPal.Encre2', Align='=Align.Center', PaddingTop='=0', PaddingBottom='=0',
                               PaddingRight='=0', Wrap='=false', Visible=f'{v} && !IsBlank({PJ}.FM) && ProjFmProvisoire({PJ}.FM)')},
        {f'{P}_lblVuLieu': lbl(f'=With({{p: {PJ}}}, ProjSiteNom(p.Site) & If(IsBlank(LookUp(ProjSites, Code = p.Site).Ville), "", " · " & '
                               'LookUp(ProjSites, Code = p.Site).Ville) & If(IsBlank(p.Bassin), "", " · Bassin " & p.Bassin))', x0 + 446, y0 + 100,
                               326, 20, 10, '=gPal.Encre2', Wrap='=false', Align='=Align.Right', PaddingRight='=0', Visible=v)},
        {f'{P}_rectVuMont': rect(x0 + 18, y0 + 128, PW - 36, 62, '=gPal.Transparent', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=v)},
    ]
    larg = (PW - 36) // 4
    mont = f'=With({{p: {PJ}}}, Table(' + ', '.join(f'{{Lib: "{COURT[k]}", V: p.{k}}}' for k, nom, _c in MONTANTS) + '))'
    tpl_m = [
        {f'{P}_rectVuMS': rect(0, 0, 1, 62, '=gPal.Trait', Visible='=ThisItem.Lib <> "Budget TVAC"')},
        {f'{P}_lblVuML': lbl('=ThisItem.Lib', 12, 6, larg - 20, 18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblVuMV': lbl('=ProjEurExact(ThisItem.V)', 12, 26, larg - 20, 28, 14, f'=If(IsBlank(ThisItem.V), {VIDE_COUL}, gPal.Encre)',
                             '=If(IsBlank(ThisItem.V), FontWeight.Normal, FontWeight.Semibold)', Italic='=IsBlank(ThisItem.V)', Wrap='=false', PaddingRight='=0',
                             Tooltip='=ThisItem.Lib & " : " & ProjEurExact(ThisItem.V)')},
    ]
    ch.append({f'{P}_galVuMont': C('Gallery@2.15.0', {'Items': mont, 'X': f'={x0 + 18}', 'Y': f'={y0 + 128}', 'Width': f'={PW - 36}', 'Height': '=62',
                                                      'TemplateSize': f'={larg}', 'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent',
                                                      'BorderThickness': '=0', 'Visible': v, 'AccessibleLabel': '="Montants TVAC du projet"'}, tpl_m, 'Horizontal')})
    rap = (f'=With({{p: Table({PJ})}}, "Engagé / budget " & ProjPct(ProjTaux(p, "Engage")) & "    Facturé / budget " & ProjPct(ProjTaux(p, "Facture")) & '
           f'"    Écart estimation − budget " & ProjEcartTexte({PJ}.Estim, {PJ}.Budget))')
    # points d'attention du projet, avec leur motif chiffré ; une règle non calculable est dite (R2 de B)
    sig = (f'=With({{p: {PJ}}}, Concat(Filter(ProjRegles, ProjRegle(Lettre, p)), Lettre & " · " & Titre & " : " & ProjRegleMotif(Lettre, p), "   ") & '
           'If(IsBlank(ProjRegleNc()), "", "   " & ProjRegleNc() & " : non calculé (réglage illisible)"))')
    ch += [
        {f'{P}_lblVuRap': lbl(rap, x0 + 18, y0 + 192, PW - 36, 22, 10, '=gPal.Encre', Wrap='=false', Visible=v)},
        {f'{P}_lblVuSig': lbl(sig, x0 + 18, y0 + 212, PW - 36, 20, 10, '=gPal.Alerte', '=FontWeight.Semibold', Wrap='=false', Visible=v,
                              Tooltip=sig)},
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
        {f'{P}_lblVuFic': lbl(f'=If({nf} > 1, "Afficher les lignes fictives (essai)", "Afficher la ligne fictive (essai)")', x0 + 470, y0 + 236, 250, 32, 10,
                              '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=f'{v} && locOnglet = "journal" && {nf} > 0')},
        {f'{P}_imgVuFic': img('=BasculeSvg(If(locFictif, "Oui", "Non"), gPal.HxAccentTexte, gPal.HxFond, gPal.HxEncre2, gPal.HxEncre2)', x0 + 728, y0 + 242, 36, 20,
                              Visible=f'{v} && locOnglet = "journal" && {nf} > 0')},
        {f'{P}_btnVuFic': bouton(x0 + 470, y0 + 236, 300, 32, '=UpdateContext({locFictif: !locFictif})',
                                 f'="Lignes fictives du journal : " & If(locFictif, "affichées. Les masquer", "masquées. Les afficher") & ". Elles sont exclues de tout calcul."',
                                 Visible=f'{v} && locOnglet = "journal" && {nf} > 0')},
    ]
    ch += _journal(cv, nj, nf) + _justifs(cv) + _dates(cv)
    # message (après une mise à jour, une erreur de lecture de la vue)
    ch += [
        {f'{P}_lblVuMsg': lbl(f'=Coalesce(locMsg, gProjVueErreur, {HORS_VUE})', x0 + 18, y0 + 506, PW - 36, 32, 10,
                              '=If(!IsBlank(locMsg) && !locMsgErr, gPal.Succes, !IsBlank(Coalesce(locMsg, gProjVueErreur)), gPal.Danger, gPal.Alerte)',
                              VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Live='=Live.Polite',
                              Visible=f'{v} && !IsBlank(Coalesce(locMsg, gProjVueErreur, {HORS_VUE}))')},
        # pied : mettre à jour (encodeurs), déposer un justificatif (tout le monde), suivi
        {f'{P}_rectVuPied': rect(x0, y0 + 540, PW, 1, '=gPal.Trait', Visible=v)},
    ]
    vers = 'Navigate(Scr_ProjMaj, ScreenTransition.None, {{locMajProjet: locProjet, locMajMode: "{}", locMajRetour: locRetour, locMajOnglet: locOnglet}})'
    ch += btn_cadre('VuMaj', x0 + 18, y0 + 548, 150, 36, '="Mettre à jour"', '=' + vers.format('maj'), f'="Mettre à jour le projet " & {PJ}.Num',
                    ico='modifier', plein=True, Visible=f'{v} && gProjDroit')
    ch += btn_cadre('VuDepot', f'If(gProjDroit, {x0 + 178}, {x0 + 18})', y0 + 548, 210, 36, '="Justificatif · bientôt"', '=' + vers.format('depot'),
                    f'="Déposer un justificatif pour le projet " & {PJ}.Num & " : pas encore disponible dans MIHA"', ico='trombone', Visible=v)
    ch += [
        {f'{P}_imgVuCad': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', x0 + 240, y0 + 558, 16, 16, Visible=f'{v} && !gProjDroit')},
        {f'{P}_lblVuCad': lbl('="Lecture seule : mise à jour réservée à ceux qui peuvent modifier la liste et écrire au journal."',
                              x0 + 262, y0 + 546, 290, 40, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Middle', Visible=f'{v} && !gProjDroit')},
        {f'{P}_lblVuSuivi': lbl(f'=With({{p: {PJ}}}, If(IsBlank(p.SuiviAu), "Aucun suivi budgétaire", "Suivi budgétaire au " & Text(p.SuiviAu, "dd/mm/yyyy")))',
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
             'Fictif: CountIf(m, Fictif) > 0, Nature: First(m).Nature, Par: First(m).Par, DateFichier: First(m).DateFichier, DateEvt: First(m).DateEvt, Fichier: First(m).Fichier, '
             'Motif: First(m).Motif, MiseAJour: First(m).MiseAJour})), Le, SortOrder.Descending)}, '
             'Ungroup(ForAll(g As b, {G: Ungroup(Table({L: Table({Entete: true, Cle: b.Cle, Le: b.Le, N: b.N, Fictif: b.Fictif, Nature: b.Nature, Par: b.Par, '
             'DateFichier: b.DateFichier, DateEvt: b.DateEvt, Fichier: b.Fichier, Motif: b.Motif, MiseAJour: b.MiseAJour, Champ: "", Avant: "", Apres: ""})}, '
             f'{{L: ForAll(Filter(j, {cle} = b.Cle) As x, {{Entete: false, Cle: b.Cle, Le: x.Le, N: 0, Fictif: x.Fictif, Nature: x.Nature, Par: x.Par, '
             'DateFichier: x.DateFichier, DateEvt: x.DateEvt, Fichier: x.Fichier, Motif: x.Motif, MiseAJour: x.MiseAJour, Champ: x.Champ, Avant: x.Avant, Apres: x.Apres})}), L)}), G)))')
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
        {f'{P}_lblJoEnt2': lbl('="Nature : " & Coalesce(ThisItem.Nature, "non renseignée") & " · " & Coalesce(ThisItem.Par, "auteur non relevé") & '
                               'If(IsBlank(ThisItem.Fichier), "", " · " & ThisItem.Fichier) & If(IsBlank(ThisItem.DateFichier) || ThisItem.Fictif, "", " du " & '
                               'Text(ThisItem.DateFichier, "dd/mm/yyyy")) & If(IsBlank(ThisItem.DateEvt), "", " · événement du " & Text(ThisItem.DateEvt, "dd/mm/yyyy"))',
                               10, 23, 560, 18, 9, '=gPal.Encre2', Wrap='=false', Visible='=' + ent, Tooltip='=Self.Text')},
        {f'{P}_imgJoJus': img('=IcoSvg("trombone", gPal.HxEncre2, false)', 586, 14, 14, 14, Visible=f'={ent}')},
        {f'{P}_lblJoJus': lbl('=If(ThisItem.Fictif, "sans justificatif", ' + justif + ')', 604, 2, 146, 40, 9, '=gPal.Encre2', Italic='=true', Wrap='=false',
                              PaddingRight='=0', Visible=f'={ent}')},
        {f'{P}_lblJoChg': lbl('=Coalesce(ThisItem.Champ, "champ non relevé") & " : " & ProjValJournal(ThisItem.Champ, ThisItem.Avant) & " → " & '
                              'ProjValJournal(ThisItem.Champ, ThisItem.Apres)', 10, 2, 730, 22, 11, '=gPal.Encre', Wrap='=false', Visible='=' + lig)},
        {f'{P}_lblJoMotif': lbl('=Coalesce(ThisItem.Motif, "motif non relevé") & If(ThisItem.Fictif, " · exclue de tout calcul", "")', 10, 23, 730, 18, 9,
                                '=gPal.Encre2', Italic='=true', Wrap='=false', Visible='=' + lig, Tooltip='=ThisItem.Motif')},
        {f'{P}_rectJoSep': rect(0, 43, PW - 36, 1, '=gPal.Ligne')},
    ]
    vide = (f'=If(!IsBlank(gProjJournalErreur), "Journal illisible : " & gProjJournalErreur, "Aucune modification enregistrée dans MIHA pour ce projet.")')
    aide = ('="Chaque mise à jour s\'inscrira ici, en un bloc « Mise à jour du jj/mm/aaaa à hh:mm · n changements » : sa nature, son auteur, son motif, '
            'ses changements (avant → après) et son justificatif. Une ligne fictive est exclue de tout calcul."')
    return [
        {f'{P}_galJournal': C('Gallery@2.15.0', {'Items': items, 'X': f'={PX + 18}', 'Y': f'={PY + 278}', 'Width': f'={PW - 36}', 'Height': '=224',
                                                 'TemplateSize': '=44', 'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent',
                                                 'BorderThickness': '=0', 'TabIndex': '=0', 'AccessibleLabel': '="Journal des modifications du projet"',
                                                 'Visible': f'={vis} && CountRows(Self.AllItems) > 0'}, tpl, 'Vertical')},
        {f'{P}_imgJoVide': img('=IcoSvg("journal", gPal.HxEncre2, false)', PX + 22, PY + 292, 18, 18, Visible=f'={vis} && ({nj} = 0 && !locFictif || {nj} + {nf} = 0)')},
        {f'{P}_lblJoVide': lbl(vide, PX + 48, PY + 286, PW - 66, 24, 11, '=If(IsBlank(gProjJournalErreur), gPal.Encre, gPal.Danger)',
                               Wrap='=false', Visible=f'={vis} && ({nj} = 0 && !locFictif || {nj} + {nf} = 0)', Tooltip=aide)},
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
             '{Lib: "Fin", Val: ProjDate(p.Fin), Alerte: ProjFinDepassee(p) || ProjDatesKo(p), Fort: true}, '
             '{Lib: "Échéance", Val: If(ProjDatesKo(p), "Fin avant le début : dates à vérifier (point C)", ProjFinDepassee(p), '
             '"Fin dépassée : date à vérifier, ce n\'est pas forcément un retard", '
             'IsBlank(p.Debut) && IsBlank(p.Fin), "Sans dates : compté dans le planning, jamais dessiné", IsBlank(p.Fin), "Fin non renseignée", '
             '!ProjEnCours(p.Phase), "Projet " & Lower(p.Phase), "Fin à venir"), Alerte: ProjFinDepassee(p) || ProjDatesKo(p), Fort: false}, '
             '{Lib: "Suivi budgétaire au", Val: If(IsBlank(p.SuiviAu), "aucun suivi budgétaire", Text(p.SuiviAu, "dd/mm/yyyy")), Alerte: false, Fort: false}, '
             '{Lib: "Source du suivi", Val: Coalesce(p.Source, "non renseignée"), Alerte: false, Fort: false}, '
             # dernière mise à jour faite dans MIHA pour ce projet : datée par le journal (arbitrage 14, F5)
             '{Lib: "Mise à jour dans MIHA", Val: With({r: Filter(colProjJournal, ProjetId = p.ID && !Fictif)}, If(IsEmpty(r), "aucune", '
             '"dernière le " & Text(Max(r, Le), "dd/mm/yyyy à hh:mm"))), Alerte: false, Fort: false}))')
    tpl = [
        {f'{P}_lblDaL': lbl('=ThisItem.Lib', 0, 0, 170, 28, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_imgDaAlerte': img('=IcoSvg("alerte", gPal.HxDanger, false)', 172, 6, 16, 16, Visible='=ThisItem.Alerte && !ThisItem.Fort')},
        {f'{P}_lblDaV': lbl('=ThisItem.Val', 'If(ThisItem.Alerte && !ThisItem.Fort, 194, 172)', 0, 'If(ThisItem.Alerte && !ThisItem.Fort, ' + str(PW - 36 - 194) + ', '
                            + str(PW - 36 - 172) + ')', 28, 11, '=If(ThisItem.Alerte, gPal.Danger, gPal.Encre)',
                            '=If(ThisItem.Fort, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', Tooltip='=ThisItem.Val')},
    ]
    return [
        {f'{P}_galDates': C('Gallery@2.15.0', {'Items': items, 'X': f'={x0}', 'Y': f'={y0}', 'Width': f'={PW - 36}', 'Height': '=180', 'TemplateSize': '=30',
                                               'TemplatePadding': '=0', 'ShowScrollbar': '=false', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0',
                                               'Visible': '=' + vis, 'AccessibleLabel': '="Dates et suivi du projet"'}, tpl, 'Vertical')},
        {f'{P}_lblDaNote': lbl('="La phase affichée est celle d\'aujourd\'hui : la liste ne contient aucune date de phase. Début et Fin se changent par « Mettre à jour » '
                               '(nature « Dates du projet ») ; chaque changement est inscrit au journal."', x0, y0 + 184, PW - 36, 36, 9, '=gPal.Encre2',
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
    ('Engage', 'Engagé réel TVAC', 'Engage', 'montant', 'Engagé', 3), ('Facture', 'Facturé TVAC', 'Facture', 'montant', 'Facturé', 4),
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
        brut = f'ProjBrut(a.{col})' if typ == 'montant' else f'ProjBrutDate(a.{col})'  # noqa: F841
        rows.append(f'{{Ordre: {o}, Champ: "{champ}", Lib: "{_l}", Etat: ProjEtatSaisie({Q}_txt{k}.Text, "{typ}"), Avant: {brut}, '
                    f'Apres: ProjBrutSaisie({Q}_txt{k}.Text, "{typ}"), Err: ProjErreurSaisie({Q}_txt{k}.Text, "{typ}")}}')
    rows.insert(4, f'{{Ordre: 5, Champ: "Statut", Lib: "Phase", Etat: If(IsBlank({Q}_ddPhase.Selected.Value) || {Q}_ddPhase.Selected.Value = "inchangée", "inchange", "ok"), '
                   f'Avant: a.Phase, Apres: Coalesce({Q}_ddPhase.Selected.Value, ""), Err: ""}}')
    return f'With({{a: {QJ}}}, Table(' + ', '.join(rows) + '))'


TOUS = changements()
CHG = f'Filter({TOUS}, (Etat = "ok" || Etat = "vide") && Apres <> Avant)'
MONT_CH = '["Budget TVAC", "Estimation revue TVAC", "Engagé réel TVAC", "Facturé TVAC"]'
# manques (bloquants) : F5 (date du fichier requise pour un contrôle budgétaire), F9 (nature cohérente avec les champs changés,
# effacement d'un montant seulement par une correction ou une révision)
# T22 (remarque commune 3) : « À compléter » = ce qui manque ; « À corriger » = ce qui est faux, case par case, avec les libellés du formulaire.
# « au moins un changement » seulement si aucune case n'est remplie (et aucune n'est fausse).
MANQUE = (f'With({{c: {TOUS}}}, With({{g: Filter(c, (Etat = "ok" || Etat = "vide") && Apres <> Avant)}}, Concat(Filter(Table('
          f'{{t: "nature du changement", k: IsBlank({NAT})}}, '
          f'{{t: "date de l\'événement", k: IsBlank(Trim({Q}_txtEvt.Text))}}, '
          f'{{t: "motif", k: IsBlank(Trim({Q}_txtMotif.Text))}}, '
          f'{{t: "fichier de contrôle (nature « Contrôle budgétaire »)", k: {CB} && IsBlank(Trim({Q}_txtFichier.Text))}}, '
          f'{{t: "date du fichier de contrôle", k: {CB} && IsBlank(Trim({Q}_txtDateF.Text))}}, '
          '{t: If(CountIf(c, Etat <> "inchange") = 0, "au moins un changement", "au moins une valeur différente de la valeur actuelle"), '
          'k: CountRows(g) = 0 && CountIf(c, Etat = "illisible") = 0}), k), t, ", ")))')
# natures (T22, remarque commune 8) : « Changement de phase » couvre la phase, Début et Fin (un passage de phase fixe souvent ses dates) ;
# « Dates du projet » : Début et Fin ; une saisie hors de la nature est une contradiction à corriger, pas un manque.
# Fin avant le Début (T22, remarque commune 1) : refusée dès que Début ou Fin change, l'autre date prise dans la liste si elle ne change pas.
CORR_T = (f'With({{c: {TOUS}, a: {QJ}}}, With({{g: Filter(c, (Etat = "ok" || Etat = "vide") && Apres <> Avant), '
          'd: LookUp(c, Champ = "Début"), f: LookUp(c, Champ = "Fin")}, '
          f'With({{d2: If(d.Etat = "ok", ProjLitDate({Q}_txtDebut.Text), d.Etat = "vide", Blank(), a.Debut), '
          f'f2: If(f.Etat = "ok", ProjLitDate({Q}_txtFin.Text), f.Etat = "vide", Blank(), a.Fin), '
          f'hors: Filter(g, Switch({NAT}, "Changement de phase", !(Champ in ["Statut", "Début", "Fin"]), "Dates du projet", !(Champ in ["Début", "Fin"]), false))}}, '
          'Filter(Ungroup(Table({L: ForAll(Filter(c, !IsBlank(Err)) As x, {t: x.Lib & " : " & x.Err, k: true})}, {L: Table('
          f'{{t: "Date de l\'événement : " & ProjErreurSaisie({Q}_txtEvt.Text, "date"), k: !IsBlank(ProjErreurSaisie({Q}_txtEvt.Text, "date"))}}, '
          f'{{t: "Date du fichier : " & ProjErreurSaisie({Q}_txtDateF.Text, "date"), k: !IsBlank(ProjErreurSaisie({Q}_txtDateF.Text, "date"))}}, '
          '{t: "Fin (" & Text(f2, "dd/mm/yyyy") & ") avant le Début (" & Text(d2, "dd/mm/yyyy") & ")", '
          'k: (d.Etat in ["ok", "vide"] || f.Etat in ["ok", "vide"]) && !IsBlank(d2) && !IsBlank(f2) && f2 < d2}, '
          f'{{t: Concat(hors, Lib, ", ") & " : hors de la nature « " & {NAT} & " », qui ne couvre que " & '
          f'If({NAT} = "Changement de phase", "la phase, Début et Fin", "Début et Fin") & " (videz ces cases ou changez de nature)", k: !IsEmpty(hors)}}, '
          f'{{t: "la nature « Changement de phase » demande une nouvelle phase", k: {NAT} = "Changement de phase" && CountRows(g) > 0 && '
          'CountIf(g, Champ = "Statut") = 0}, '
          f'{{t: "la nature « " & {NAT} & " » demande au moins un montant", k: {NAT} in ["Contrôle budgétaire", "Révision de montant"] && CountRows(g) > 0 && '
          f'CountIf(g, Champ in {MONT_CH}) = 0}}, '
          f'{{t: "effacer un montant demande la nature « Correction d\'encodage » ou « Révision de montant »", k: CountIf(g, Etat = "vide" && Champ in {MONT_CH}) > 0 '
          f'&& !({NAT} in ["Correction d\'encodage", "Révision de montant"])}})}}), L), k))))')
CORRIGER = f'Concat({CORR_T}, t, " ; ")'
BLOQUE_LU = f'{Q}_lblCalcBloque.Text'      # BLOQUE, calculé une fois dans une étiquette cachée de Scr_ProjMaj
BLOQUE = (f'With({{e: {CORRIGER}, m: {MANQUE}}}, If(IsBlank(e), "", "À corriger : " & e & ".") & If(!IsBlank(e) && !IsBlank(m), " ", "") & '
          'If(IsBlank(m), "", "À compléter : " & m & "."))')
# à savoir avant d'enregistrer (non bloquant, F9) : effacement, budget de référence, sortie des projets en cours
def _champ_apres(k, col, typ):
    """Valeur d'un champ après enregistrement (saisie lue, « vide » = effacé, sinon la valeur de la liste a)."""
    lit = f'ProjLitMontant({Q}_txt{k}.Text)' if typ == 'montant' else f'ProjLitDate({Q}_txt{k}.Text)'
    return f'With({{e: ProjEtatSaisie({Q}_txt{k}.Text, "{typ}")}}, If(e = "ok", {lit}, e = "vide", Blank(), a.{col}))'


def _apres():
    m = [f'{col}: ' + _champ_apres(k, col, typ) for k, _c, col, typ, _l, _o in CHAMPS_MAJ]
    m.append(f'Phase: If(IsBlank({Q}_ddPhase.Selected.Value) || {Q}_ddPhase.Selected.Value = "inchangée", a.Phase, {Q}_ddPhase.Selected.Value)')
    return 'Patch(a, {' + ', '.join(m) + '})'


APRES = _apres()
# points d'attention après enregistrement (F5, D6) : calculés dans une étiquette cachée à part, pmj_lblCalcPoints (repli D12 : si Studio refuse
# le Patch d'une ligne de colProj passé à ProjRegle, remplacer seulement pmj_lblCalcPoints.Text par ="" ; le reste du formulaire ne change pas)
POINTS = (f'With({{g: {CHG}, a: {QJ}}}, If(IsEmpty(g), "", With({{p2: {APRES}}}, Concat(Filter(Ungroup(Table('
          '{L: ForAll(ProjRegles As r, {t: "après enregistrement : point " & r.Lettre & " (" & ProjRegleMotif(r.Lettre, p2) & ")", '
          'k: ProjRegle(r.Lettre, p2) && !ProjRegle(r.Lettre, a)})}, '
          '{L: ForAll(ProjRegles As r, {t: "après enregistrement : plus au point " & r.Lettre, k: !ProjRegle(r.Lettre, p2) && ProjRegle(r.Lettre, a)})}, '
          '{L: Table({t: "points " & ProjRegleNc() & " non calculés (réglage illisible)", k: !IsBlank(ProjRegleNc())})}), L), k), t, " · "))))')
POINTS_LU = f'{Q}_lblCalcPoints.Text'
_EST = _champ_apres('Estim', 'Estim', 'montant')
_BUD = _champ_apres('Budget', 'Budget', 'montant')
NOTES = (f'With({{g: {CHG}, a: {QJ}}}, With({{e2: {_EST}, b2: {_BUD}}}, Concat(Filter(Table('
         f'{{t: CountIf(g, Etat = "vide") & If(CountIf(g, Etat = "vide") > 1, " valeurs effacées (", " valeur effacée (") & Concat(Filter(g, Etat = "vide"), Lib, ", ") & '
         '") : non renseigné, jamais 0 €", k: CountIf(g, Etat = "vide") > 0}, '
         # constat chiffré dès que le budget ou l'estimation change (une estimation à 1 % du budget se voit avant d'enregistrer ; aucun seuil)
         '{t: "estimation " & ProjEurExact(e2) & " pour " & ProjEurExact(b2) & " de budget (écart " & ProjEcartTexte(e2, b2) & ")", '
         'k: CountIf(g, Champ in ["Budget TVAC", "Estimation revue TVAC"]) > 0 && !IsBlank(e2) && !IsBlank(b2) && b2 > 0}, '
         f'{{t: {POINTS_LU}, k: !IsBlank({POINTS_LU})}}, '
         '{t: "ce projet sortira des projets en cours : ses montants ne compteront plus au pilotage", k: CountIf(g, Champ = "Statut" && !ProjEnCours(Apres)) > 0}, '
         f'{{t: "pièce reprise du dernier suivi (fichier du " & locMajDateF & ") : à n\'employer que si les nouvelles valeurs viennent de ce fichier", '
         f'k: !IsBlank(locMajDateF) && Trim({Q}_txtDateF.Text) = locMajDateF && Trim({Q}_txtFichier.Text) = locMajFichier}}), k), '
         't, " · ")))')
LOT = 'Text(Now(), "yyyymmdd-hhmmss-fff")'
# instantané d'une ligne de journal à écrire : tout ce qu'il faut pour l'écrire ou la réécrire (« Réessayer le journal »), sans relire le formulaire ;
# « Ancienne valeur » prise dans l'élément relu f au moment d'enregistrer (F14), sous la même forme brute que la nouvelle
AVANT_F = ('Switch(c.Champ, ' + ', '.join(
    f'"{champ}", ' + (f'ProjBrut(f.{SP[{"Budget": "p_budget", "Estim": "p_estim", "Engage": "p_engage", "Facture": "p_facture"}[col]]})' if typ == 'montant' else
                      f'ProjBrutDate(ProjJourDe(f.{SP["p_debut" if col == "Debut" else "p_fin"]}))')
    for _k, champ, col, typ, _l, _o in CHAMPS_MAJ) + f', "Statut", f.{SP["p_statut"]}.Value, c.Avant)')
INSTANT = (f'{{Champ: c.Champ, Avant: {AVANT_F}, Apres: c.Apres, Lot: lot, ID: b.ID, Num: b.Num, Site: b.Site, Motif: Trim({Q}_txtMotif.Text), '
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
# T22, tour 3 : après Enregistrer, « Journal » (la ligne écrite) ; après Annuler ou « Revenir au projet », l'onglet d'où l'on venait
# (locMajOnglet, posé dans l'OnVisible ; « dates » après « Poser les dates » ou s'il n'est pas connu)
RETOUR_ONGLET = 'If(IsBlank(locMajOnglet), "dates", locMajOnglet)'
RETOUR_Q = ('Navigate(Scr_Projets, ScreenTransition.None, {locProjet: locMajProjet, locOnglet: ‹o›, locRetour: locMajRetour, '
            'locMsg: ‹m›, locMsgErr: false})')
# Enregistrer : contrôles ; relecture de l'élément (conflit sur « Modifié ») ; écriture « annoncée avant » (R1 de B) : les lignes du journal
# (avant relu dans f) sont posées dans colProjAttente AVANT le Patch du projet, puis retirées une à une quand elles sont écrites. Une
# erreur avant ou pendant le Patch retire les lignes annoncées et dit « rien n'a été écrit » ; une erreur après le Patch laisse les
# lignes en attente : visibles, bloquantes pour la mise à jour suivante, réparables par « Réessayer le journal ».
ENREGISTRER = R(
    '=If(!gProjDroit, UpdateContext({locMajMsg: "Lecture seule : rien n\'a été écrit.", locMajErr: true}), '
    '!IsEmpty(colProjAttente), UpdateContext({locMajMsg: "Des lignes de journal d\'une mise à jour précédente ne sont pas encore écrites : « Réessayer le journal » '
    'd\'abord, pour que le journal reste complet.", locMajErr: true}), '
    '!IsBlank(‹manque›), UpdateContext({locMajMsg: ‹manque›, locMajErr: true}), '
    'With({ch: ‹chg›, b: ‹qj›, lot: ‹lot›}, Set(gCharge, "Enregistrement de la mise à jour…"); UpdateContext({locMajEtape: "relecture"}); '
    'Set(gProjMajId, b.ID); IfError(With({f: First(Filter(‹LP›, ID = gProjMajId))}, If(IsBlank(f), UpdateContext({locMajMsg: "Ce projet n\'existe plus dans la « Liste des projets » : rien n\'a été '
    'écrit.", locMajErr: true}); false, '
    'f.‹p_modif› <> locMajLe, UpdateIf(colProj, ID = b.ID, ‹ligne_f›); UpdateContext({locMajLe: f.‹p_modif›, locMajErr: true, '
    'locMajMsg: "Ce projet a été modifié par " & f.‹p_modifpar›.DisplayName & " le " & Text(f.‹p_modif›, "dd/mm/yyyy à hh:mm") & " pendant votre saisie : rien '
    'n\'a été écrit. La colonne « Valeur actuelle » montre maintenant la liste ; vérifiez vos saisies, puis enregistrez de nouveau."}); false, '
    'With({lignes: ForAll(ch As c, ‹instant›)}, Collect(colProjAttente, lignes); UpdateContext({locMajEtape: "projet"}); '
    'With({g: ‹patch›}, UpdateContext({locMajEtape: "journal"}); IfError(UpdateIf(colProj, ID = b.ID, ‹ligne_g›); true, ProjetsCharger(true); false)); '
    # T26 (11/12, « répare les erreurs de performances ») : un seul Patch groupé pour les lignes du journal, puis relecture des lignes
    # de ce lot ; seules les lignes retrouvées sortent de colProjAttente (le retour d'un Patch groupé ne dit pas quelles lignes sont passées)
    'IfError(Patch(‹LJ›, ForAll(lignes As c, Defaults(‹LJ›)), ForAll(lignes As c, ‹lj›)); true, false); '
    'IfError(With({lus: Filter(‹LJ›, ‹j_maj› = lot)}, RemoveIf(colProjAttente, Lot = lot && !IsBlank(LookUp(lus As e, e.Projet.Id = ID && e.‹j_champ› = Champ))); true), false); '
    'IfError(ProjOuvrir(b.ID); true, false); '
    'If(IsEmpty(colProjAttente), ‹retour›, UpdateContext({locMajErr: true, locMajMsg: "Montants enregistrés dans la liste, mais " & CountRows(colProjAttente) & '
    '" ligne(s) de journal sur " & CountRows(lignes) & " n\'ont pas pu être écrites : le journal est incomplet. « Réessayer le journal » les écrit de nouveau."})); '
    'true))), '
    'If(locMajEtape = "journal", UpdateContext({locMajErr: true, locMajMsg: "Montants enregistrés dans la liste ; le journal est incomplet : " & '
    'CountRows(colProjAttente) & " ligne(s) en attente. « Réessayer le journal » les écrit. Détail : " & FirstError.Message}), '
    'RemoveIf(colProjAttente, Lot = lot); UpdateContext({locMajErr: true, locMajMsg: "Enregistrement impossible : rien n\'a été écrit dans la liste. Détail : " & '
    'FirstError.Message})); false); '
    'Set(gCharge, "")))',
    manque=BLOQUE_LU, chg=CHG, qj=QJ, lot=LOT, patch=PATCH_PROJET, instant=INSTANT, lj=LIGNE_J, ligne_f=PREC.replace('s.', 'f.'),
    ligne_g=PREC.replace('s.', 'g.'),
    retour=R(RETOUR_Q, o='"journal"', m='"Mise à jour enregistrée : " & CountRows(ch) & If(CountRows(ch) > 1, " changements, inscrits au journal", " changement, inscrit au journal") '
                         '& " (Mise à jour du " & Text(Now(), "dd/mm/yyyy à hh:mm") & ")."'))
REJOUER = R(
    '=With({att: colProjAttente}, Set(gCharge, "Écriture du journal…"); '
    'If(!IsEmpty(att), With({lotA: First(att).Lot}, IfError(With({deja: ‹lus›}, With({neuves: Filter(att As c, IsBlank(LookUp(deja As e, ‹cle›)))}, '
    'If(!IsEmpty(neuves), IfError(Patch(‹LJ›, ForAll(neuves As c, Defaults(‹LJ›)), ForAll(neuves As c, ‹lj›)); true, false)); '
    'With({lus: ‹lus›}, RemoveIf(colProjAttente, !IsBlank(LookUp(lus As e, e.‹j_maj› = Lot && e.Projet.Id = ID && e.‹j_champ› = Champ)))); true)), false))); '
    # colProjAttente ne tient que les lignes d'une seule mise à jour (Enregistrer est refusé tant qu'elle n'est pas vide) : un seul lot,
    # un seul projet. Lecture directe du lot (Filter sur la liste dans le With) : Studio refuse les noms affichés (« Mise à jour »,
    # « Champ modifié ») sur des lignes passées par Ungroup, et signale « First » dans le filtre : le lot est lu une fois (lotA).
    'If(!IsEmpty(att), ProjOuvrir(First(att).ID)); '
    'UpdateContext({locMajErr: !IsEmpty(colProjAttente), locMajMsg: If(IsEmpty(colProjAttente), "Journal complété : toutes les lignes de la mise à jour sont écrites.", '
    'CountRows(colProjAttente) & " ligne(s) de journal toujours non écrites. Réessayez, ou signalez-le à l\'administrateur de MIHA.")}); Set(gCharge, ""))',
    lj=LIGNE_J, lus=R('Filter(‹LJ›, ‹j_maj› = lotA)'),
    cle=R('e.‹j_maj› = c.Lot && e.Projet.Id = c.ID && e.‹j_champ› = c.Champ'))


def _carte_projet():
    """Colonne gauche (D15) : le projet (identité, lieu), d'où viennent les valeurs, qui écrit ; les valeurs actuelles ne sont écrites
    qu'une fois, dans la colonne « Valeur actuelle » du formulaire."""
    v = f'=gProjEtat = "pret" && {M_Q}'
    x0, y0, w = TX, TY, TW
    suivi = (f'=With({{p: {QJ}}}, If(IsBlank(p.SuiviAu), "Aucun suivi budgétaire", "Suivi budgétaire au " & Text(p.SuiviAu, "dd/mm/yyyy") & '
             'If(IsBlank(p.Source), "", " · " & p.Source)) & Char(10) & With({r: Filter(colProjJournal, ProjetId = p.ID && !Fictif)}, '
             'If(IsEmpty(r), "Aucune mise à jour dans MIHA", "Dernière mise à jour dans MIHA le " & Text(Max(r, Le), "dd/mm/yyyy à hh:mm"))))')
    return [
        {f'{Q}_rectCarte': rect(x0, y0, w, TH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{Q}_lblCaNum': lbl(f'="Projet " & {QJ}.Num', x0 + 18, y0 + 12, 300, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaInt': lbl(f'={QJ}.Intitule', x0 + 18, y0 + 32, w - 36, 52, 13, '=gPal.Encre', '=FontWeight.Semibold', VerticalAlign='=VerticalAlign.Top',
                              PaddingTop='=0', Visible=v, Tooltip=f'={QJ}.Intitule')},
        {f'{Q}_imgCaCrans': img(f'=ProjCransSvg({QJ}.Phase, gPal.HxAccentTexte, gPal.HxTraitFort)', x0 + 18, y0 + 96, 37, 8,
                                AccessibleLabel=f'=ProjCransTexte({QJ}.Phase)', Visible=v)},
        {f'{Q}_lblCaPhase': lbl(f'={QJ}.Phase & "   N° FM " & Coalesce({QJ}.FM, "non renseigné") & If(!IsBlank({QJ}.FM) && ProjFmProvisoire({QJ}.FM), " (provisoire)", "")',
                                x0 + 60, y0 + 90, w - 78, 20, 10, '=gPal.Encre', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaLieu': lbl(f'=ProjSiteNom({QJ}.Site) & If(IsBlank(LookUp(ProjSites, Code = {QJ}.Site).Ville), "", " · " & LookUp(ProjSites, Code = {QJ}.Site).Ville) & '
                               f'If(IsBlank({QJ}.Bassin), "", " · Bassin " & {QJ}.Bassin)', x0 + 18, y0 + 112, w - 36, 20, 10, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_rectCaSep': rect(x0 + 18, y0 + 146, w - 36, 1, '=gPal.Trait', Visible=v)},
        {f'{Q}_lblCaSuiviT': lbl('="Fraîcheur"', x0 + 18, y0 + 156, w - 36, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaSuivi': lbl(suivi, x0 + 18, y0 + 180, w - 36, 40, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_lblCaLu': lbl(f'="Valeurs relues le " & Text(gProjLu, "dd/mm/yyyy à hh:mm") & " ; la ligne est relue encore au moment d\'enregistrer : si quelqu\'un '
                             'l\'a changée entre-temps, rien n\'est écrit et vous le voyez."', x0 + 18, y0 + 228, w - 36, 48, 9, '=gPal.Encre2',
                             VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_rectCaSep2': rect(x0 + 18, y0 + 284, w - 36, 1, '=gPal.Trait', Visible=v)},
        {f'{Q}_lblCaQuiT': lbl('="Qui écrit"', x0 + 18, y0 + 294, w - 36, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{Q}_lblCaQui': lbl('="Ceux qui peuvent modifier la « Liste des projets » et écrire au journal. MIHA ne fait qu\'ajouter des lignes au journal : il '
                              'n\'en modifie ni n\'en supprime aucune. Les seuils des points d\'attention se changent dans les Paramètres (administrateurs). Les '
                              'groupes SharePoint ne sont pas encore créés : ces droits sont aujourd\'hui ceux du site masterplan."', x0 + 18, y0 + 318, w - 36, 84, 9,
                              '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        # journal non protégé (F1) : calculé sur les droits de ce compte ; à corriger dans SharePoint (tâche pour Anand)
        {f'{Q}_imgCaLibre': img('=IcoSvg("alerte", gPal.HxAlerte, false)', x0 + 18, y0 + 414, 16, 16, Visible=f'={v[1:]} && gProjJournalLibre')},
        {f'{Q}_lblCaLibre': lbl('="Journal non protégé : ce compte peut modifier ou supprimer des lignes du journal. Pour les encodeurs, le journal doit être en '
                                'ajout seul (droit « Ajouter et lire » dans SharePoint)."', x0 + 40, y0 + 410, w - 58, 48, 9, '=gPal.Alerte',
                                VerticalAlign='=VerticalAlign.Top', PaddingTop='=2', Visible=f'={v[1:]} && gProjJournalLibre')},
        {f'{Q}_lblCaIntrouvable': lbl('="Projet " & locMajProjet & " introuvable dans la « Liste des projets » : rien n\'est affiché, rien ne peut être écrit."',
                                      x0 + 18, y0 + 12, w - 36, 60, 11, '=gPal.Danger', VerticalAlign='=VerticalAlign.Top',
                                      Visible=f'=gProjEtat = "pret" && !({M_Q})')},
    ]


ORDRE_TAB = ['galNat', 'txtFichier', 'txtDateF', 'txtEvt', 'btnRepris', 'txtBudget', 'txtEstim', 'txtEngage', 'txtFacture', 'ddPhase', 'txtDebut',
             'txtFin', 'txtMotif', 'btnRejouer', 'btnAnnuler', 'btnEnregistrer']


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
        # 1. la nature d'abord : elle décide si le fichier de contrôle et sa date sont requis (D15)
        {f'{Q}_lblNatL': lbl('="Nature du changement  requise · une seule pour toute la mise à jour"', x0 + 18, y0 + 50, 600, 18, 9, '=gPal.Encre2',
                             Wrap='=false', Visible=v)},
    ]
    sel = f'{NAT} = ThisItem.Nom'
    tpl_n = [
        {f'{Q}_rectNat': rect(0, 0, 244, 30, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                              BorderThickness=f'=If({sel}, 2, 1)')},
        {f'{Q}_imgNat': img(f'=RadioSvg({sel}, gPal.HxAccentTexte, gPal.HxEncre2)', 8, 7, 16, 16)},
        {f'{Q}_lblNat': lbl('=ThisItem.Nom', 30, 0, 210, 30, 10, '=gPal.Encre', f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false',
                            Tooltip='=ThisItem.Aide')},
        {f'{Q}_btnNat': bouton(0, 0, 244, 30, f'=UpdateContext({{{NAT}: ThisItem.Nom}})', f'="Nature : " & ThisItem.Nom & ", " & ThisItem.Aide & If({sel}, ", choisie", "")')},
    ]
    ch += [{f'{Q}_galNat': C('Gallery@2.15.0', {'Items': '=ProjNatures', 'X': f'={x0 + 18}', 'Y': f'={y0 + 68}', 'Width': f'={3 * 252}', 'Height': '=68',
                                                'TemplateSize': '=34', 'TemplatePadding': '=0', 'WrapCount': '=3', 'ShowScrollbar': '=false',
                                                'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': v, 'TabIndex': '=0',
                                                'AccessibleLabel': '="Nature du changement, requise"'}, tpl_n, 'Vertical')}]
    # 2. la pièce : fichier de contrôle et sa date (requis pour « Contrôle budgétaire », F5), date de l'événement
    plus_ancien = f'{CB} && !IsBlank(ProjLitDate({Q}_txtDateF.Text)) && !IsBlank({QJ}.SuiviAu) && ProjLitDate({Q}_txtDateF.Text) < {QJ}.SuiviAu'
    ch += [
        {f'{Q}_lblFichierL': lbl(f'="Fichier de contrôle budgétaire" & If({CB}, "  requis", "")', x0 + 18, y0 + 142, 300, 18, 9, '=gPal.Encre2',
                                 Wrap='=false', Visible=v)},
        champ('Fichier', x0 + 18, y0 + 160, 300, Default='=Coalesce(locMajFichier, "")', HintText='="nom du fichier de contrôle"', MaxLength='=255',
              AccessibleLabel=f'="Fichier de contrôle budgétaire" & If({CB}, ", requis", "")'),
        {f'{Q}_lblDateFL': lbl(f'="Date du fichier" & If({CB}, "  requise", "")', x0 + 330, y0 + 142, 140, 18, 9, '=gPal.Encre2', Wrap='=false',
                               PaddingRight='=0', Visible=v)},
        champ('DateF', x0 + 330, y0 + 160, 130, Default='=Coalesce(locMajDateF, "")', HintText='="jj/mm/aaaa"', DelayOutput='=true',
              AccessibleLabel=f'="Date du fichier de contrôle, jj/mm/aaaa" & If({CB}, ", requise", "")', BorderColor='=' + date_ko),
        {f'{Q}_lblEvtL': lbl('="Date de l\'événement  requise"', x0 + 472, y0 + 142, 200, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        champ('Evt', x0 + 472, y0 + 160, 140, HintText='="jj/mm/aaaa"', AccessibleLabel='="Date de l\'événement, requise, jj/mm/aaaa"', BorderColor='=' + date_ko),
        {f'{Q}_lblDateFAlerte': lbl(f'="Fichier plus ancien que le dernier suivi du projet (" & Text({QJ}.SuiviAu, "dd/mm/yyyy") & ") : vérifiez la pièce."',
                                    x0 + 18, y0 + 190, 600, 18, 9, '=gPal.Alerte', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Live='=Live.Polite',
                                    Visible=f'{v} && {plus_ancien}')},
    ] + lien('Repris', x0 + 622, y0 + 160, 150, 30, '="Reprendre le suivi"',
             f'=UpdateContext({{locMajFichier: Trim(First(Split({QJ}.Source, " · ")).Value), locMajDateF: If(IsBlank({QJ}.SuiviAu), "", '
             f'Text({QJ}.SuiviAu, "dd/mm/yyyy"))}}); Reset({Q}_txtFichier); Reset({Q}_txtDateF)',
             f'="Reprendre le fichier et la date du dernier suivi : " & {QJ}.Source & If(IsBlank({QJ}.SuiviAu), "", ", " & Text({QJ}.SuiviAu, "dd/mm/yyyy"))',
             pre=Q, Visible=f'{v} && !IsBlank({QJ}.Source)')
    # 3. les champs
    ch += [
        {f'{Q}_lblH1': lbl('="Champ"', x0 + 18, y0 + 210, 120, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{Q}_lblH2': lbl('="Valeur actuelle"', x0 + 150, y0 + 210, 120, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=v)},
        {f'{Q}_lblH3': lbl('="Nouvelle valeur"', x0 + 282, y0 + 210, 170, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
    ]
    rangs = [(k, l, col, typ) for k, _c, col, typ, l, _o in CHAMPS_MAJ]
    rangs.insert(4, ('Phase', 'Phase (statut)', 'Phase', 'phase'))
    for i, (k, nom, col, typ) in enumerate(rangs):
        y = y0 + 228 + i * 34
        actu = {'phase': f'{QJ}.Phase', 'date': f'ProjDate({QJ}.{col})', 'montant': f'ProjEurExact({QJ}.{col})'}[typ]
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
                            PaddingRight='=10', DelayOutput='=true', BorderColor=f'=If(ProjEtatSaisie(Self.Text, "{typ}") = "illisible", gPal.Danger, {BORD_CHAMP})'))
    ch += [
        {f'{Q}_lblMotifL': lbl('="Motif  requis"', x0 + 472, y0 + 210, 300, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        champ('Motif', x0 + 472, y0 + 228, 300, 72, Mode='=TextMode.MultiLine', HintText='="Pourquoi ? Citez la pièce : n° d\'avenant, devis ou facture, et sa date"', AccessibleLabel='="Motif, requis"',
              MaxLength='=2000'),
        {f'{Q}_lblJusL': lbl('="Justificatif · demandé si un montant monte ou baisse, jamais exigé"', x0 + 472, y0 + 302, 300, 32, 9, '=gPal.Encre2',
                             VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_rectJus': rect(x0 + 472, y0 + 334, 300, 58, '=gPal.Transparent', BorderColor='=gPal.TraitFort', BorderThickness='=1',
                              BorderStyle='=BorderStyle.Dashed', Visible=v)},
        {f'{Q}_imgJus': img('=IcoSvg("trombone", gPal.HxEncre2, false)', x0 + 484, y0 + 344, 16, 16, Visible=v)},
        {f'{Q}_lblJus': lbl('="Le dépôt de fichiers depuis MIHA n\'est pas encore disponible : aucun fichier n\'est joint. L\'enregistrement n\'en dépend pas."',
                            x0 + 506, y0 + 340, 260, 50, 9, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_lblRappel': lbl('="• L\'avant est relu au moment d\'enregistrer." & Char(10) & "• Un montant non renseigné le reste, jamais 0 € ; « vide » efface." & Char(10) & '
                               '"• Chaque changement va au journal, à votre nom."', x0 + 472, y0 + 398, 300, 84, 9,
                               '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
        {f'{Q}_rectPied': rect(x0, y0 + 486, PW, 1, '=gPal.Trait', Visible=v)},
        # titre qui compte (T22, remarque commune 3) : les saisies à corriger d'abord, jamais « Aucun changement » quand des cases sont remplies
        {f'{Q}_lblRes': lbl(f'=With({{e: CountRows({CORR_T}), n: CountRows({CHG})}}, If(e > 0, e & If(e > 1, " saisies à corriger", " saisie à corriger") & '
                            'If(n = 0, "", " · " & n & If(n > 1, " changements valables", " changement valable")), n = 0, "Aucun changement", '
                            'n & If(n > 1, " changements · " & n & " lignes de journal", " changement · 1 ligne de journal")))', x0 + 18, y0 + 492, 520, 22, 11,
                            '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=f'{v} && IsBlank(locMajMsg)')},
        # calculés une fois (leçon 7 de Studio), lus ensuite par le message, « À savoir » et Enregistrer : étiquettes cachées
        {f'{Q}_lblCalcBloque': lbl('=' + BLOQUE, 0, 0, 1, 1, 9, '=gPal.Encre2', Visible='=false')},
        {f'{Q}_lblCalcPoints': lbl('=' + POINTS, 0, 0, 1, 1, 9, '=gPal.Encre2', Visible='=false')},
        {f'{Q}_lblCalcNotes': lbl('=' + NOTES, 0, 0, 1, 1, 9, '=gPal.Encre2', Visible='=false')},
        # « Prêt à enregistrer » toujours en vert, seul sur sa ligne ; « À savoir » à part, en couleur neutre (T22, remarque commune 3)
        {f'{Q}_lblManque': lbl(f'=If(IsBlank({BLOQUE_LU}), "Prêt à enregistrer.", {BLOQUE_LU})', x0 + 18, y0 + 514, 540, 70, 9,
                               f'=If(IsBlank({BLOQUE_LU}), gPal.Succes, gPal.Danger)', VerticalAlign='=VerticalAlign.Top',
                               PaddingTop='=0', Live='=Live.Polite', Visible=f'{v} && IsBlank(locMajMsg)')},
        # « À savoir, sans blocage » (D6) ; en couleur d'alerte quand le projet entre à un point d'attention (F5)
        {f'{Q}_lblSavoir': lbl(f'="À savoir, sans blocage : " & {Q}_lblCalcNotes.Text & "."', x0 + 18, y0 + 532, 'If(IsEmpty(colProjAttente), 540, 360)', 52, 9,
                               f'=If("enregistrement : point" in {POINTS_LU}, gPal.Alerte, gPal.Encre2)', VerticalAlign='=VerticalAlign.Top',
                               PaddingTop='=0', Live='=Live.Polite', Visible=f'{v} && IsBlank(locMajMsg) && IsBlank({BLOQUE_LU}) && !IsBlank({Q}_lblCalcNotes.Text)')},
        {f'{Q}_lblCompteRendu': lbl('=locMajMsg', x0 + 18, y0 + 492, 540, 92, 10, '=If(locMajErr, gPal.Danger, gPal.Encre)', VerticalAlign='=VerticalAlign.Top',
                            PaddingTop='=0', Live='=Live.Assertive', Visible=f'{v} && !IsBlank(locMajMsg)')},
    ]
    ch += btn_cadre('Rejouer', x0 + 386, y0 + 548, 170, 36, '="Réessayer le journal"', REJOUER, '="Réessayer le journal : écrire les lignes de journal manquantes"',
                    ico='actualiser', pre=Q, Visible=f'=gProjEtat = "pret" && !IsEmpty(colProjAttente)')
    ch += btn_cadre('Annuler', x0 + 566, y0 + 548, 92, 36, '="Annuler"', '=' + R(RETOUR_Q, o=RETOUR_ONGLET, m='""'), '="Annuler la mise à jour, abandonner la saisie et revenir au projet"',
                    pre=Q, Visible=v)
    ch += btn_cadre('Enregistrer', x0 + 664, y0 + 548, 108, 36, '="Enregistrer"', ENREGISTRER, '="Enregistrer la mise à jour et l\'inscrire au journal"',
                    plein=True, actif=f'IsBlank({BLOQUE_LU}) && IsEmpty(colProjAttente)', pre=Q, Visible=v)
    # ordre de tabulation (T22, remarque commune 3) : l'ordre de lecture du formulaire, le motif après les champs, puis Annuler et Enregistrer
    # T25 : plus de TabIndex > 0 (Studio, « Vérifier l'ordre des éléments ») : l'ordre suit la position à l'écran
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
        {f'{Q}_lblDeZone': lbl('="Le dépôt de fichiers depuis MIHA n\'est pas encore disponible. Rien n\'a été déposé."', x0 + 68, y0 + 72,
                               496, 72, 11, '=gPal.Encre', '=FontWeight.Semibold', Live='=Live.Polite', Visible=v)},
        {f'{Q}_lblDeQuand': lbl('="Quand il sera installé"', x0 + 18, y0 + 172, 560, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=v)},
        {f'{Q}_lblDeTexte': lbl('="Tout le monde pourra déposer ici un devis, un avenant, une facture ou un courrier qui explique un montant. Le fichier sera rangé dans '
                                'Exports MIHA › Justificatifs › n° du projet, avec le n° du projet, la date du document et votre nom. Déposer un justificatif ne change '
                                'aucun montant et n\'écrit rien au journal. Il est demandé, jamais exigé."', x0 + 18, y0 + 196, 560, 92, 10, '=gPal.Encre2',
                                VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
    ] + btn_cadre('DeRetour', x0 + 18, y0 + 300, 170, 36, '="Revenir au projet"', '=' + R(RETOUR_Q, o=RETOUR_ONGLET, m='""'), '="Revenir au projet"', ico='retour', pre=Q,
                  Visible=v)


def scr_projmaj():
    titre = '=If(locMajMode = "depot", "Déposer un justificatif", "Mettre à jour") & " · projet " & locMajProjet'
    ch = [
        {f'{Q}_lblTitre': lbl(titre, 72, 62, 900, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{Q}_lblSous': lbl(f'=If(IsBlank({QJ}.Num), "", {QJ}.Intitule)', 72, 98, 900, 22, 11, '=gPal.Encre2', Wrap='=false')},
    ] + btn_cadre('Retour', 1132, 68, 218, 36, '="Revenir au projet"', '=' + R(RETOUR_Q, o=RETOUR_ONGLET, m='""'), '="Revenir au projet sans enregistrer"', ico='retour', pre=Q)
    ch += [{f'{Q}_rectEtat': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible='=gProjEtat <> "pret"')},
           {f'{Q}_lblEtat': lbl('=If(gProjEtat = "erreur", "Lecture impossible : " & gProjErreur & " Rien ne peut être écrit.", "Lecture de la « Liste des projets »…")',
                                PX + 18, PY + 18, PW - 36, 80, 11, '=If(gProjEtat = "erreur", gPal.Danger, gPal.Encre)', VerticalAlign='=VerticalAlign.Top',
                                Live='=Live.Polite', Visible='=gProjEtat <> "pret"')}]
    ch += _carte_projet() + _formulaire() + _depot()
    ch = insecables(ch)
    fil = [('"Projets"', '=' + R(RETOUR_Q, o=RETOUR_ONGLET, m='""')), ('locMajProjet', '=' + R(RETOUR_Q, o=RETOUR_ONGLET, m='""')),
           ('If(locMajMode = "depot", "Déposer un justificatif", "Mettre à jour")', None)]
    ch += statut(Q, 32, 128) + T20.entete_module(Q, fil) + T20.rail_module(Q, 'Scr_ProjMaj')
    aller_projets(Q, ch, retour='')
    resets = '; '.join(f'Reset({Q}_txt{k})' for k in ('Fichier', 'DateF', 'Evt', 'Motif', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin'))
    vis = T.ecran_vis('Set(gRail, false)', 'ProjetsCharger(false)',
                      f'UpdateContext({{locMajNature: If(IsBlank(LookUp(ProjNatures, Nom = locMajNatureInit).Nom), "", locMajNatureInit), '
                      f'locMajNatureInit: "", locMajOnglet: If(!IsBlank(LookUp(ProjNatures, Nom = locMajNatureInit).Nom), "dates", Coalesce(locMajOnglet, "dates")), '
                      f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le, '
                      f'locMajMode: Coalesce(locMajMode, "maj"), locMajRetour: locMajRetour, locMajProjet: locMajProjet}})',
                      resets, f'Reset({Q}_ddPhase)')
    ecran = T20._voile('Scr_ProjMaj', Q, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis, 'OnHidden': '=Clear(colProjRech)'}, 'Children': ch})
    return miha.emit_screen('Scr_ProjMaj', ecran)


# ---------------------------------------------------------------------- export : panneau aux 5 états (lus dans « Journal des exports »)
# Arbitrage 11, D13 : tant que l'export n'est pas installé, le bouton et le panneau le disent en clair, sans mot d'informaticien.
# F8 : un classeur prêt dit de quand datent ses données et prévient si des montants ont changé depuis.
def _export():
    v = '=locExport'
    x0, y0, w = 934, 126, 416
    e = 'gProjExport'
    st = f'If(IsBlank({e}), "", {e}.Statut)'
    lues = f'Coalesce({e}.Lues, {e}.Le)'
    titre = (f'=Switch({st}, "Prêt", "Classeur prêt", "À vérifier", "Classeur à vérifier", "Erreur", "Export en erreur", "En cours", "Export en cours", '
             '"Export du classeur : bientôt")')
    depuis = (f'With({{n: CountIf(colProjJournal, !Fictif && Le > {lues})}}, If(n = 0, "", " Des montants ont changé depuis cet export (" & n & '
              'If(n > 1, " changements", " changement") & ") : relancez avant de diffuser."))')
    donnees = (f'"Données lues le " & Text({lues}, "dd/mm/yyyy à hh:mm") & If(IsBlank({e}.SuiviAu), "", " · suivi budgétaire au " & '
               f'Text({e}.SuiviAu, "dd/mm/yyyy")) & ". "')
    texte = (f'=Switch({st}, '
             f'"En cours", "Étape " & Coalesce({e}.Etape, "non indiquée") & " · lancé par " & {e}.Par & " le " & Text({e}.Le, "dd/mm/yyyy à hh:mm") & ". Vous pouvez '
             'continuer à travailler : ce panneau se met à jour seul.", '
             f'"Prêt", {donnees} & Coalesce({e}.Controle, "Contrôle non renseigné.") & " Lancé par " & {e}.Par & " le " & Text({e}.Le, "dd/mm/yyyy à hh:mm") & '
             f'"." & {depuis}, '
             f'"À vérifier", {donnees} & "Le contrôle du classeur trouve un écart avec MIHA : " & Coalesce({e}.Controle, "détail non renseigné.") & '
             f'" À ne pas diffuser avant vérification par un administrateur du module." & {depuis}, '
             f'"Erreur", "L\'export n\'a pas abouti : rien n\'a été diffusé. " & Coalesce({e}.Message, ""), '
             '"L\'export du classeur n\'est pas encore disponible dans MIHA. Quand il le sera, ce bouton produira en une fois le classeur A4 et son PDF, '
             'pour tout le groupe, à votre nom.")')
    apres = ('="Ce panneau montrera alors l\'état du dernier export lancé à votre nom : en cours, prêt, à vérifier ou en erreur, avec la date des '
             'données lues."')
    ancien = (f'=If(IsBlank({e}), If(IsBlank(gProjExportErreur), "Aucun export lancé à votre nom.", "État des exports illisible : " & gProjExportErreur), '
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
        {f'{P}_lblExTexte': lbl(texte, x0 + 18, y0 + 58, w - 36, 86, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
    ]
    ch += lien('ExClasseur', x0 + 18, y0 + 146, 180, 28, '="Ouvrir le classeur Excel"', f'=Launch({e}.Classeur)', '="Ouvrir le classeur Excel"',
               Visible=f'{v} && {st} in ["Prêt", "À vérifier"] && !IsBlank({e}.Classeur)')
    ch += lien('ExPDF', x0 + 210, y0 + 146, 150, 28, '="Ouvrir le PDF"', f'=Launch({e}.PDF)', '="Ouvrir le PDF du même classeur"',
               Visible=f'{v} && {st} = "Prêt" && !IsBlank({e}.PDF)')
    ch += [
        {f'{P}_rectExApres': rect(x0 + 18, y0 + 180, w - 36, 66, '=gPal.Transparent', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=f'{v} && IsBlank({st})')},
        {f'{P}_imgExApres': img('=IcoSvg("info", gPal.HxEncre2, false)', x0 + 28, y0 + 190, 16, 16, Visible=f'{v} && IsBlank({st})')},
        {f'{P}_lblExApres': lbl(apres, x0 + 50, y0 + 186, w - 80, 56, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                Visible=f'{v} && IsBlank({st})')},
        {f'{P}_lblExAncien': lbl(ancien, x0 + 18, y0 + 256, w - 120, 32, 9, '=If(IsBlank(gProjExportErreur), gPal.Encre2, gPal.Danger)', Wrap='=false', Visible=v)},
    ] + lien('ExRelire', x0 + w - 98, y0 + 258, 80, 28, '="Actualiser"', '=ProjExportLire()', '="Actualiser : relire l\'état du dernier export"', align='Align.Right',
             Visible=v)
    ch += [{f'{P}_tmrExport': C('Timer@2.1.0', {'Duration': '=5000', 'Start': f'=locExport && {st} = "En cours"', 'AutoStart': '=false', 'Repeat': '=true',
                                                'OnTimerEnd': '=ProjExportLire()', 'Visible': '=false', 'X': '=0', 'Y': '=0', 'Width': '=1', 'Height': '=1'})}]
    return ch


# ---------------------------------------------------------------------- assemblage
def scr_projets():
    ch = _haut() + _tableau() + [{f'{P}_rectPanneau': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')}]
    ch += _etats() + _groupe() + _liste() + _vue() + _export()
    ch = insecables(ch)
    # fil : « Projets ⊢ Pilotage ⊢ portée » ; projet ouvert depuis une autre vue : « Projets ⊢ Planning ⊢ 000210 » (arbitrage 12, D12, D21)
    court = PORTEE_COURT
    origine = '!IsBlank(locProjet) && !IsBlank(locRetour)'
    portee = f'If({origine}, locProjet, !IsBlank(locProjet), {court} & " · " & locProjet, {court})'
    tout = '=UpdateContext({locProjet: "", locRetour: ""}); Set(gProj, Patch(gProj, {Site: "", Bassin: "", Regle: "", Vue: "pilotage"}))'
    fil = [('"Projets"', tout), (f'If({origine}, {ORIGINE_NOM}, "Pilotage")', f'=If({origine}, {RETOUR[1:]}, {tout[1:]})'), (portee, None)]
    ch += statut(P, 32, 128) + T20.entete_module(P, fil) + T20.rail_module(P, 'Scr_Projets')
    aller_projets(P, ch)
    vis = T.ecran_vis('Set(gRail, false)',
                      'UpdateContext({locExport: false, locMesure: Coalesce(locMesure, "engage"), '
                      'locOnglet: Coalesce(locOnglet, "journal"), locFictif: false, locMsgErr: Coalesce(locMsgErr, false)})',
                      'ProjetsCharger(false)', 'Set(gProj, Patch(gProj, {Vue: "pilotage"}))', 'ProjExportLire()',
                      f'If(!IsBlank(locProjet), With({{p: {PJ}}}, If(IsBlank(p), false, ProjOuvrir(p.ID))))')
    ecran = T20._voile('Scr_Projets', P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis,
                                                         'OnHidden': '=UpdateContext({locProjet: "", locRetour: "", locExport: false, locMsg: ""}); Clear(colProjRech)'},
                                          'Children': ch})
    return miha.emit_screen('Scr_Projets', ecran)


def nouveaux():
    return [('Scr_Projets', scr_projets()), ('Scr_ProjMaj', scr_projmaj())]
