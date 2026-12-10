"""MIHA, T23, table A, version 3 (tour 3) : couche de calcul du tableau de bord « Locaux ».

Source unique : les 402 lignes de « Helora - Business Units » (une par étage), dont le flux de nuit « MIHA - Recalcul des
totaux BU » écrit les sommes (docs/FLUX_RECALCUL_BU.md). Aucune lecture de HEL-ISE.

Expose (sur le modèle de rounds/T21/A/t21_a.py, assemblé par un générateur comme tools/miha_t21.py) :
  formules(en) -> en   ajoute à la fin d'App.Formulas (syntaxe en-US ; T.to_fr convertit) la section « T23 A » :
                       types TLoc, TLocs, TLocNav, TLocRisque(s), TLocChamp(s), TLocDefaut(s) ; formules nommées (règle du flux,
                       pseudo-blocs, mise en garde, méthode) ; fonctions Loc* (portées groupe / pôle / site / bloc / étage, listes,
                       textes, risques Oui / Non / non renseigné avec couverture, protection incendie à part, fraîcheur, défauts
                       de données) ; fonction de comportement LocCharger() (une seule lecture, ShowColumns, calcul unique de
                       colLocBU, colLocBloc, colLocSite, colLocPole, gLocGroupe, colLocDefauts).
  ecran(nom, yaml) -> yaml   aucun écran touché par A (rendu inchangé).
  nouveaux() -> []           aucun écran créé par A (l'écran est celui de la table B).
Contrat pour B et C : rounds/T23/A/CONTRAT.md. Aucun chiffre de données en dur : seules constantes, la règle du flux
(19 champs fixes), les libellés des pseudo-blocs, les seuils d'affichage de la règle v2 (« < 0,1 % », « 99,9 % ») et les dates
des constats datés (relevés cités)."""
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools',):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha_t12 as T  # noqa: E402
from miha import fx_str  # noqa: E402

# ====================================================================== noms SharePoint (noms d'affichage, comme Power Apps ; un seul endroit)
# rounds/T23/CONSIGNE.md : nom interne | titre. Les colonnes MIHA_* ont été créées le 9/12 après la connexion de la source :
# dans Studio, actualiser « Helora - Business Units » avant de coller (sinon les noms sont soulignés).
SOURCE = "'Helora - Business Units'"
COLONNES = [  # (champ de TLoc, nom d'affichage, nom interne)
    ('Cle', 'Title', 'Title'), ('Pole', 'Pôle', 'field_1'), ('Site', 'Site', 'field_2'), ('Bloc', 'Bloc', 'field_3'),
    ('Etage', 'Etage', 'field_4'),
    ('N', "'Locaux existants'", 'MIHA_NbLocaux'), ('M2', "'Surface renseignée (m²)'", 'MIHA_M2'),
    ('NSurf', "'Locaux avec surface'", 'MIHA_NbSurface'), ('CR', "'Champs renseignés'", 'MIHA_ChampsRenseignes'),
    ('CA', "'Champs applicables'", 'MIHA_ChampsApplicables'), ('AmO', "'Amiante Oui'", 'MIHA_AmianteOui'),
    ('AmR', "'Amiante renseigné'", 'MIHA_AmianteRenseigne'), ('PdO', "'Produits dangereux Oui'", 'MIHA_DangereuxOui'),
    ('PdR', "'Produits dangereux renseigné'", 'MIHA_DangereuxRenseigne'), ('RxO', "'RX Oui'", 'MIHA_RXOui'),
    ('RxR', "'RX renseigné'", 'MIHA_RXRenseigne'), ('RF', "'Locaux RF'", 'MIHA_RF'), ('CalcLe', "'Totaux calculés le'", 'MIHA_CalculeLe'),
]
COL = {k: d for k, d, _ in COLONNES}
NUM = ['N', 'M2', 'NSurf', 'CR', 'CA', 'AmO', 'AmR', 'PdO', 'PdR', 'RxO', 'RxR', 'RF']

# libellés exacts de la fiche (tools/miha_t12.py, COLS) : ce que le journal « MIHA - Journal des locaux » écrit dans Champ
_LIB = {k: lib for col in T.COLS for k, lib, *_ in col if k}
CHAMPS_SECURITE = [_LIB[k] for k in ('amiante', 'dang', 'rx', 'feu', 'ctrl', 'surv', 'existe')]
assert CHAMPS_SECURITE == ['Amiante', 'Produits dangereux', 'RX', 'Protection incendie', 'Contrôlé', 'Surveillé', 'Existe'], CHAMPS_SECURITE

# ====================================================================== types
TLOC_CHAMPS = [('Niveau', 'Text'), ('Cle', 'Text'), ('Nom', 'Text'), ('Pole', 'Text'), ('Site', 'Text'), ('Bloc', 'Text'),
               ('Etage', 'Text'), ('SiteId', 'Number'), ('Rang', 'Number'), ('Pseudo', 'Boolean'), ('NbEtages', 'Number'),
               ('NbBlocs', 'Number'), ('NbBlocsAvec', 'Number'), ('NbSites', 'Number'), ('NbSitesAvec', 'Number')] + \
              [(k, 'Number') for k in NUM] + [('Unif', 'Number'), ('NonCalc', 'Number'), ('Ancien', 'Number'),
                                              ('CalcMin', 'DateTime'), ('CalcMax', 'DateTime')]
TYPES = [
    'TLoc := Type({' + ', '.join(f'{k}: {t}' for k, t in TLOC_CHAMPS) + '});',
    'TLocs := Type([TLoc]);',
    'TLocNav := Type({Site: Text, Bloc: Text, Vue: Text});',
    'TLocRisque := Type({Cle: Text, Titre: Text, Oui: Number, Non: Number, NonRens: Number, Rep: Number, N: Number, AConf: Number, '
    'Etat: Text, Cellule: Text, Detail: Text, Couv: Text, Annonce: Text});',
    'TLocRisques := Type([TLocRisque]);',
    'TLocChamp := Type({Ordre: Number, Champ: Text, Unite: Text, Ren: Number, App: Number, Pct: Text, Annonce: Text});',
    'TLocChamps := Type([TLocChamp]);',
    'TLocDefaut := Type({Ordre: Number, Code: Text, Famille: Text, Portee: Text, Site: Text, Bloc: Text, Nb: Number, Texte: Text, '
    'Affiche: Text, Le: DateTime});',
    'TLocDefauts := Type([TLocDefaut]);',
]

# ====================================================================== formules nommées (règle, libellés : aucune donnée)
NB = 'Char(160)'
AVERT = ('Ce tableau compte les réponses encodées dans HEL-ISE. Il ne remplace ni l\'inventaire amiante, ni les documents de '
         'radioprotection, ni le dossier de prévention incendie du site. Un « Non » vaut ce que vaut sa source.')
METHODE = [  # (titre, texte Power Fx) : la règle du flux, mot pour mot (docs/FLUX_RECALCUL_BU.md) ; LocChampsFixes y est lu
    ('Source', '"Totaux par étage écrits dans « Helora - Business Units » par le flux « MIHA - Recalcul des totaux BU », chaque nuit, '
               'sur tous les locaux de HEL-ISE dont « Existe? » vaut exactement « Oui ». Une fiche modifiée après le calcul n\'est '
               'comptée qu\'au calcul suivant. Site, pôle et groupe sont des sommes d\'étages."'),
    ('Remplissage', '"Champs renseignés ÷ champs applicables, sommés sur les locaux de la portée, jamais une moyenne de pourcentages. '
                    '" & LocChampsFixes & " champs par local, plus le groupe d\'extraction si Extraction est cochée et le groupe de pulsion '
                    'si Pulsion est cochée. « 100 % » seulement si rien ne manque, « 0 % » seulement si rien n\'est rempli."'),
    ('Renseigné', '"Texte (nom, service, département, groupes) : non vide et différent de « NA », « 0 », « - ». Choix : une valeur, « Non » '
                  'compris. Nombres (surface, périmètre, hauteur, personnes, lits, fauteuils) : supérieur à 0 ; un local sans lit ni '
                  'fauteuil ne peut donc pas atteindre 100 % (la règle v2 de T19 compte 0 comme une réponse : question à Anand). '
                  'Influences externes : toutes les familles du référentiel encodées."'),
    ('Hors score', '"Extraction, Pulsion, protection incendie, Titre HAP, Projet, Code, BU, Item_ID, Existe."'),
    ('Risques', '"Amiante, produits dangereux, RX : « Oui » compté à part ; renseigné = une valeur, « Non » compris ; « vide » = personne '
                'n\'a répondu, ce qui ne veut pas dire « sans risque ». « Contrôlé » et « Surveillé » ne sont pas comptés dans les '
                'risques : leur sens (zones de radioprotection ?) est à confirmer."'),
    ('Protection incendie', '"Locaux avec un degré de protection incendie, quel qu\'il soit. La liste n\'a pas de valeur « sans » : un vide '
                            'veut dire « pas de degré » ou « pas encodé ». C\'est une protection, pas un danger : elle est montrée à part."'),
    ('À confirmer', '"Sur un étage, produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun « Oui » '
                    'ni aucune réponse amiante : motif uniforme, possible valeur posée en masse. Ces réponses sont montrées « à confirmer » '
                    'tant que leur origine n\'est pas connue ; le tableau ne retire rien de lui-même."'),
    ('Surfaces', '"Somme des surfaces supérieures à 0. « m² connus » quand une partie des locaux n\'a pas de surface, avec le nombre '
                 'de locaux mesurés. Les totaux sont additionnés bruts et arrondis à l\'affichage : la somme des lignes arrondies peut '
                 'différer du total d\'un m²."'),
    ('Périmètre', '"Sites, blocs et étages des Business Units. Les blocs « NA » et « TOUS » sont hors des comptes de blocs. Un local '
                  'existant sans ligne BU n\'est compté nulle part."'),
    ('Mise en garde', 'LocAvertRisques'),
]
NOMMEES = [
    # règle du flux (docs/FLUX_RECALCUL_BU.md, « Règle de calcul ») : 19 champs fixes par local, + Extraction cochée, + Pulsion cochée
    'LocChampsFixes = 19;',
    # pseudo-blocs des Business Units (aucun local aujourd'hui) : hors des listes et des comptes de blocs
    'LocPseudoBlocs = ["NA", "TOUS"];',
    'LocAvertRisques = ' + fx_str(AVERT) + ';',
    'LocRisquesDef = Table({Ordre: 1, Cle: "amiante", Titre: "Amiante"}, {Ordre: 2, Cle: "dangereux", Titre: "Produits dangereux"}, '
    '{Ordre: 3, Cle: "rx", Titre: "RX"}, {Ordre: 4, Cle: "rf", Titre: "Protection incendie"});',
    # libellés du champ « Champ » du journal des locaux (fiche, tools/miha_t12.py) qui touchent la sécurité ou l'existence (M1-14)
    'LocChampsSecurite = [' + ', '.join(fx_str(c) for c in CHAMPS_SECURITE) + '];',
    'LocMethode = Table(\n  ' + ',\n  '.join('{Ordre: %d, Titre: %s, Texte: %s}' % (i + 1, fx_str(t), x) for i, (t, x) in enumerate(METHODE)) + '\n);',
]

# ====================================================================== fonctions pures
SOMMES = ', '.join(f'{k}: Sum(t, {k})' for k in NUM)
UDF = [
    'LocNav0(): TLocNav = {Site: "", Bloc: "", Vue: ""};',
    # --- nombres et pourcentages (règle d'affichage v2 de T19 A) : espace insécable, jamais « 0,0 % »
    f'LocNb(x: Number): Text = If(IsBlank(x), "", Substitute(Text(Round(x, 0), "#,##0", "en-US"), ",", {NB}));',
    f'LocM2(x: Number): Text = LocNb(x) & {NB} & "m²";',
    f'LocPluriel(n: Number, un: Text, plusieurs: Text): Text = LocNb(n) & " " & If(n > 1, plusieurs, un);',
    f'LocPct(r: Number, a: Number): Text = If(IsBlank(a) || a <= 0, "sans objet", r <= 0, "0" & {NB} & "%", r >= a, "100" & {NB} & "%", '
    f'With({{p: Round(r / a * 100, 1)}}, If(p < 0.1, "<" & {NB} & "0,1" & {NB} & "%", p >= 100, "99,9" & {NB} & "%", '
    f'Substitute(Text(p, "0.0", "en-US"), ".", ",") & {NB} & "%")));',
    'LocFraction(r: Number, a: Number): Text = LocNb(r) & " / " & LocNb(a);',
    # --- somme d'étages (une seule définition pour bloc, site, pôle, groupe) : t = lignes de colLocBU
    'LocSomme(t: TLocs, niveau: Text, cle: Text, nom: Text, pole: Text, site: Text, bloc: Text, siteId: Number): TLoc = '
    'With({c: Filter(t, NonCalc = 0)}, With({mx: If(IsEmpty(c), Blank(), Max(c, CalcMax))}, '
    '{Niveau: niveau, Cle: cle, Nom: nom, Pole: pole, Site: site, Bloc: bloc, Etage: "", SiteId: siteId, Rang: Blank(), '
    'Pseudo: !IsBlank(bloc) && bloc in LocPseudoBlocs, NbEtages: CountRows(t), '
    'NbBlocs: CountRows(Distinct(Filter(t, !Pseudo), Site & "/" & Bloc)), NbBlocsAvec: CountRows(Distinct(Filter(t, !Pseudo && N > 0), Site & "/" & Bloc)), '
    'NbSites: CountRows(Distinct(t, Site)), NbSitesAvec: CountRows(Distinct(Filter(t, N > 0), Site)), '
    f'{SOMMES}, Unif: Sum(t, Unif), NonCalc: Sum(t, NonCalc), Ancien: CountIf(c, CalcMax < mx), '
    'CalcMin: If(IsEmpty(c), Blank(), Min(c, CalcMin)), CalcMax: mx}));',
    # --- portées (lecture des petites collections calculées une fois)
    'LocGroupe(): TLoc = gLocGroupe;',
    'LocPole(pole: Text): TLoc = LookUp(colLocPole, Pole = pole);',
    'LocSite(site: Text): TLoc = LookUp(colLocSite, Site = site);',
    'LocBloc(site: Text, bloc: Text): TLoc = LookUp(colLocBloc, Site = site && Bloc = bloc);',
    'LocEtage(cle: Text): TLoc = LookUp(colLocBU, Cle = cle);',
    'LocPortee(): TLoc = If(!IsBlank(gLocNav.Bloc), LocBloc(gLocNav.Site, gLocNav.Bloc), !IsBlank(gLocNav.Site), LocSite(gLocNav.Site), gLocGroupe);',
    # --- listes
    'LocPoles(): TLocs = Sort(colLocPole, Pole);',
    'LocSitesAvec(pole: Text): TLocs = Sort(Filter(colLocSite, N > 0 && (IsBlank(pole) || Pole = pole)), N, SortOrder.Descending);',
    'LocSitesSans(pole: Text): TLocs = Sort(Filter(colLocSite, N = 0 && (IsBlank(pole) || Pole = pole)), Pole & "/" & Site);',
    'LocBlocs(site: Text): TLocs = Sort(Filter(colLocBloc, Site = site && !Pseudo && N > 0), Bloc);',
    'LocBlocsSans(site: Text): TLocs = Sort(Filter(colLocBloc, Site = site && !Pseudo && N = 0), Bloc);',
    'LocPseudos(site: Text): TLocs = Sort(Filter(colLocBloc, Site = site && Pseudo), Bloc);',
    # étages : du plus haut au plus bas (comme la coupe), les codes illisibles (NA, TOUS…) à la fin
    'LocEtages(site: Text, bloc: Text): TLocs = With({e: Filter(colLocBU, Site = site && Bloc = bloc)}, '
    'Ungroup(Table({L: Sort(Filter(e, !IsBlank(Rang)), Rang, SortOrder.Descending)}, {L: Sort(Filter(e, IsBlank(Rang)), Etage)}), L));',
    # à corriger (M2-3) : groupe -> sites, site -> blocs, bloc -> étages ; triés par locaux sans surface
    'LocACorriger(site: Text, bloc: Text): TLocs = If(IsBlank(site), Sort(Filter(colLocSite, N > 0), N - NSurf, SortOrder.Descending), '
    'IsBlank(bloc), Sort(Filter(colLocBloc, Site = site && N > 0), N - NSurf, SortOrder.Descending), '
    'Sort(Filter(colLocBU, Site = site && Bloc = bloc && N > 0), N - NSurf, SortOrder.Descending));',
    'LocBlocsACorriger(): TLocs = Sort(Filter(colLocBloc, N > NSurf), N - NSurf, SortOrder.Descending);',
    # étages dont la ligne BU a au moins un Oui (oui = true) ou une réponse (oui = false) : seuls étages à relire pour la liste des locaux (M1-9)
    'LocEtagesAvec(r: Text, oui: Boolean): TLocs = Filter(colLocBU, Switch(r, "amiante", If(oui, AmO, AmR), "dangereux", If(oui, PdO, PdR), '
    '"rx", If(oui, RxO, RxR), "rf", RF, 0) > 0);',
    # --- table de vérité (M2-1) : surface, remplissage
    'LocSurface(a: TLoc): Text = If(a.N = 0, "aucun local existant", a.NSurf = 0, "surface non renseignée", a.NSurf < a.N, LocM2(a.M2) & " connus", LocM2(a.M2));',
    'LocSurfaceCouv(a: TLoc): Text = If(a.N = 0, "", LocFraction(a.NSurf, a.N) & If(a.N > 1, " locaux mesurés", " local mesuré"));',
    'LocRemplissage(a: TLoc): Text = If(a.N = 0, "sans objet", LocPct(a.CR, a.CA));',
    'LocRemplCouv(a: TLoc): Text = If(a.N = 0, "", a.CR = 0, "aucun des " & LocChampsFixes & " champs renseigné", LocFraction(a.CR, a.CA) & " champs");',
    # cases conditionnelles cochées (Extraction, Pulsion) = champs applicables au-delà des champs fixes
    'LocCases(a: TLoc): Number = a.CA - LocChampsFixes * a.N;',
    # --- risques : Oui / Non / non renseigné, couverture, « vide », « à confirmer » ; protection incendie à part (deux états)
    'LocRisque(a: TLoc, r: Text): TLocRisque = With({o: Switch(r, "amiante", a.AmO, "dangereux", a.PdO, "rx", a.RxO, "rf", a.RF, 0), '
    'rep: Switch(r, "amiante", a.AmR, "dangereux", a.PdR, "rx", a.RxR, "rf", a.RF, 0), u: If(r in ["dangereux", "rx", "rf"], a.Unif, 0), '
    'ti: Coalesce(LookUp(LocRisquesDef, Cle = r, Titre), r)}, If(r = "rf", '
    '{Cle: r, Titre: ti, Oui: o, Non: Blank(), NonRens: a.N - o, Rep: o, N: a.N, AConf: u, Etat: If(a.N = 0, "sansobjet", o = 0, "aucun", "degre"), '
    'Cellule: If(a.N = 0, "—", o = 0, "aucun degré", LocNb(o) & If(u > 0, " · à confirmer", "")), '
    'Detail: If(a.N = 0, "aucun local existant", o = 0, "aucun degré encodé · " & LocNb(a.N) & " sans valeur", '
    'LocNb(o) & " avec un degré · " & LocNb(a.N - o) & " sans valeur" & If(u > 0, " · dont " & LocNb(u) & " à confirmer", "")), '
    'Couv: If(a.N = 0, "", LocFraction(o, a.N) & " avec un degré"), '
    'Annonce: ti & " : " & If(a.N = 0, "sans objet, aucun local existant", o = 0, "aucun degré encodé sur " & LocPluriel(a.N, "local", "locaux"), '
    'LocPluriel(o, "local avec un degré", "locaux avec un degré") & ", " & LocNb(a.N - o) & " sans valeur" & '
    'If(u > 0, ", dont " & LocNb(u) & " à confirmer", ""))}, '
    '{Cle: r, Titre: ti, Oui: o, Non: rep - o, NonRens: a.N - rep, Rep: rep, N: a.N, AConf: u, '
    'Etat: If(a.N = 0, "sansobjet", rep = 0, "vide", o = 0, "non", "oui"), '
    'Cellule: If(a.N = 0, "—", rep = 0, "vide", LocNb(o) & " sur " & LocNb(rep) & If(u > 0, " · à confirmer", "")), '
    'Detail: If(a.N = 0, "aucun local existant", rep = 0, "vide : aucune réponse sur " & LocPluriel(a.N, "local", "locaux"), '
    'LocNb(o) & " Oui · " & LocNb(rep - o) & " Non · " & LocNb(a.N - rep) & " non renseigné" & If(u > 0, " · " & LocPluriel(u, "réponse", "réponses") & " à confirmer", "")), '
    'Couv: If(a.N = 0, "", LocFraction(rep, a.N) & " renseignés"), '
    'Annonce: ti & " : " & If(a.N = 0, "sans objet, aucun local existant", rep = 0, "aucune réponse sur " & LocPluriel(a.N, "local", "locaux"), '
    'LocNb(o) & " Oui sur " & LocPluriel(rep, "réponse", "réponses") & ", " & LocPluriel(a.N - rep, "local non renseigné", "locaux non renseignés") & '
    'If(u > 0, " ; " & LocPluriel(u, "réponse", "réponses") & " à confirmer (motif uniforme)", ""))}));',
    'LocRisques(a: TLoc): TLocRisques = Table(LocRisque(a, "amiante"), LocRisque(a, "dangereux"), LocRisque(a, "rx"));',
    'LocRF(a: TLoc): TLocRisque = LocRisque(a, "rf");',
    # --- champs connus un par un (M2-10) : 4 lignes exactes + « autres champs comptés » (différence)
    'LocChamps(a: TLoc): TLocChamps = With({k: Table({Ordre: 1, Champ: "Surface", Unite: "locaux", Ren: a.NSurf, App: a.N}, '
    '{Ordre: 2, Champ: "Amiante", Unite: "locaux", Ren: a.AmR, App: a.N}, {Ordre: 3, Champ: "Produits dangereux", Unite: "locaux", Ren: a.PdR, App: a.N}, '
    '{Ordre: 4, Champ: "RX", Unite: "locaux", Ren: a.RxR, App: a.N})}, ForAll(Ungroup(Table({L: k}, {L: Table({Ordre: CountRows(k) + 1, '
    'Champ: "Autres champs comptés", Unite: "champs", Ren: a.CR - Sum(k, Ren), App: a.CA - Sum(k, App)})}), L) As c, '
    '{Ordre: c.Ordre, Champ: c.Champ, Unite: c.Unite, Ren: c.Ren, App: c.App, Pct: LocPct(c.Ren, c.App), '
    'Annonce: c.Champ & " : " & LocPct(c.Ren, c.App) & ", " & LocFraction(c.Ren, c.App) & " " & c.Unite}));',
    # --- nom accessible d'une ligne (tout en mots, jamais la couleur seule)
    'LocLibelle(a: TLoc): Text = a.Nom & If(a.Niveau = "site" && a.Nom <> a.Site, " (" & a.Site & ")", "") & ", " & If(a.N = 0, '
    '"aucun local existant", LocPluriel(a.N, "local existant", "locaux existants") & ", surface " & LocSurface(a) & ", " & LocSurfaceCouv(a) & '
    '", remplissage " & LocRemplissage(a) & " (" & LocRemplCouv(a) & "), " & Concat(LocRisques(a), Annonce, ", ") & ", " & LocRF(a).Annonce);',
    # --- fraîcheur (MIHA_CalculeLe ; Power Apps l'affiche en heure locale) : calcul manquant, dates différentes, jamais calculé
    'LocCalcEtat(): Text = If(IsBlank(gLocGroupe.CalcMax), "jamais", '
    'Date(Year(gLocGroupe.CalcMax), Month(gLocGroupe.CalcMax), Day(gLocGroupe.CalcMax)) < Today(), "manque", '
    'gLocGroupe.Ancien + gLocGroupe.NonCalc > 0, "ecart", "ok");',
    'LocCalcTexte(): Text = If(IsBlank(gLocGroupe.CalcMax), "Totaux jamais calculés", "Totaux calculés le " & '
    'Text(gLocGroupe.CalcMax, "dd/mm/yyyy") & " à " & Text(gLocGroupe.CalcMax, "hh:mm"));',
    'LocCalcAlerte(): Text = With({g: gLocGroupe, e: LocCalcEtat()}, If(e = "jamais", "Aucun total n\'a encore été calculé : '
    'le flux de nuit n\'a écrit aucune date dans les Business Units.", e = "ok", "", '
    'If(e = "manque", "Le calcul de cette nuit manque : chiffres du " & Text(g.CalcMax, "dd/mm/yyyy") & " à " & Text(g.CalcMax, "hh:mm") & '
    '". Les fiches modifiées depuis n\'y sont pas.", "") & If(g.Ancien > 0, If(e = "manque", " ", "") & '
    'LocPluriel(g.Ancien, "étage calculé", "étages calculés") & " plus tôt (le plus ancien le " & Text(g.CalcMin, "dd/mm/yyyy") & " à " & '
    'Text(g.CalcMin, "hh:mm") & ").", "") & If(g.NonCalc > 0, If(e = "manque" || g.Ancien > 0, " ", "") & '
    'LocPluriel(g.NonCalc, "étage jamais calculé", "étages jamais calculés") & If(g.NonCalc > 1, " : leurs locaux", " : ses locaux") & " ne sont pas comptés.", "")));',
    'LocCalcPortee(a: TLoc): Text = If(IsBlank(a.Niveau) || IsBlank(gLocGroupe.CalcMax), "", a.NonCalc > 0, '
    'LocPluriel(a.NonCalc, "étage jamais calculé", "étages jamais calculés"), !IsBlank(a.CalcMin) && a.CalcMin < gLocGroupe.CalcMax, '
    '"calcul plus ancien que le reste : " & Text(a.CalcMin, "dd/mm/yyyy") & " à " & Text(a.CalcMin, "hh:mm"), "");',
    # --- phrases calculées (jamais écrites en dur : M1-4, M2-2)
    'LocRisquesPhrase(): Text = With({avec: Sort(Filter(colLocSite, AmR + PdR + RxR + RF > 0), Site), '
    'sans: Sort(Filter(colLocSite, N > 0 && AmR + PdR + RxR + RF = 0), Site), vides: CountIf(colLocSite, N = 0)}, If(IsEmpty(colLocSite), "", '
    '"Amiante, produits dangereux, RX ou protection incendie renseignés dans " & LocPluriel(CountRows(avec), "site", "sites") & " sur " & '
    'CountRows(colLocSite) & If(IsEmpty(avec), "", " : " & Concat(avec, Site, ", ")) & "." & If(IsEmpty(sans), "", " Aucune réponse dans " & '
    'LocPluriel(CountRows(sans), "site qui a des locaux", "sites qui ont des locaux") & " (" & LocPluriel(Sum(sans, N), "local", "locaux") & ") : " & '
    'Concat(sans, Site, ", ") & ".") & If(vides = 0, "", " " & If(vides > 1, "Les " & vides & " sites sans local n\'ont", "Le site sans local n\'a") & '
    '" aucune donnée.")));',
    'LocPerimetre(): Text = If(IsBlank(gLocGroupe.Niveau), "", LocPluriel(gLocGroupe.NbSites, "site structuré", "sites structurés") & '
    '" dans les Business Units, dont " & gLocGroupe.NbSitesAvec & " avec des locaux existants ; " & LocPluriel(gLocGroupe.NbBlocs, "bloc", "blocs") & '
    '", dont " & gLocGroupe.NbBlocsAvec & " avec des locaux" & If(IsEmpty(colSites), "", " ; Liste des sites : " & '
    'LocPluriel(CountIf(colSites, Statut.Value = "Actif"), "site actif", "sites actifs")) & ".");',
    'LocStatut(): Text = Switch(gLocEtat, "lecture", "Lecture des totaux des Business Units…", "erreur", gLocErreur, "pret", '
    '"Totaux lus : " & LocPluriel(CountRows(colLocBU), "étage", "étages") & ", " & LocPluriel(gLocGroupe.N, "local existant", "locaux existants") & '
    '". " & LocCalcTexte() & ".", "");',
    # --- un défaut de données (forme unique de colLocDefauts)
    'LocDefaut(ordre: Number, code: Text, famille: Text, portee: Text, site: Text, bloc: Text, nb: Number, texte: Text, affiche: Text, '
    'le: DateTime): TLocDefaut = {Ordre: ordre, Code: code, Famille: famille, Portee: portee, Site: site, Bloc: bloc, Nb: nb, Texte: texte, '
    'Affiche: affiche, Le: le};',
]

# ====================================================================== LocCharger (fonction de comportement) : une lecture, un calcul
LIMITE = ('"La liste « Helora - Business Units » a renvoyé " & CountRows(colLocSrc) & " lignes, la limite de lecture de l\'appli : '
          'la lecture est peut-être incomplète. Aucun total n\'est affiché. Relevez la limite de lignes de l\'appli, puis Relire."')
LIRE = ('ClearCollect(colLocSrc, ShowColumns(' + SOURCE + ', ' + ', '.join(d for _, d, _ in COLONNES) + '))')
_n = {k: f'Coalesce(s.{COL[k]}, 0)' for k in NUM}
LIGNE = (  # une ligne de colLocBU (TLoc, niveau étage) ; les 0 écrits par le flux restent des 0, un vide (jamais calculé) devient 0 + NonCalc
    'With({cle: Trim(s.Title), bl: Trim(s.Bloc), et: Trim(s.Etage), c: s.' + COL['CalcLe'] + ', n: ' + _n['N'] + ', amr: ' + _n['AmR'] +
    ', pdo: ' + _n['PdO'] + ', pdr: ' + _n['PdR'] + ', rxo: ' + _n['RxO'] + ', rxr: ' + _n['RxR'] + ', rf: ' + _n['RF'] + '}, '
    '{Niveau: "etage", Cle: cle, Nom: et, Pole: Trim(s.Pôle), Site: Trim(s.Site), Bloc: bl, Etage: et, SiteId: 0, Rang: RangEtage(et), '
    'Pseudo: bl in LocPseudoBlocs, NbEtages: 1, NbBlocs: If(bl in LocPseudoBlocs, 0, 1), NbBlocsAvec: If(!(bl in LocPseudoBlocs) && n > 0, 1, 0), '
    'NbSites: 1, NbSitesAvec: If(n > 0, 1, 0), N: n, M2: ' + _n['M2'] + ', NSurf: ' + _n['NSurf'] + ', CR: ' + _n['CR'] + ', CA: ' + _n['CA'] +
    ', AmO: ' + _n['AmO'] + ', AmR: amr, PdO: pdo, PdR: pdr, RxO: rxo, RxR: rxr, RF: rf, '
    # motif uniforme (M1-5, M2-11) : produits dangereux, RX et RF renseignés autant de fois, aucun Oui, aucune réponse amiante
    'Unif: If(pdr > 0 && pdr = rxr && rxr = rf && pdo + rxo = 0 && amr = 0, pdr, 0), '
    'NonCalc: If(IsBlank(c), 1, 0), Ancien: 0, CalcMin: c, CalcMax: c})')
SITES = ('ClearCollect(colLocSite, ForAll(GroupBy(colLocBU, Pole, Site, G) As g, With({si: LookUp(colSites, Pôle.Value = g.Pole && '
         'Nom = g.Site && Statut.Value = "Actif")}, LocSomme(Filter(colLocBU, Pole = g.Pole && Site = g.Site), "site", g.Site, '
         'Coalesce(NomCourt(si.\'nom complèt\'), g.Site), g.Pole, g.Site, "", Coalesce(si.ID, 0)))))')
BLOCS = ('ClearCollect(colLocBloc, ForAll(GroupBy(colLocBU, Pole, Site, Bloc, G) As g, LocSomme(Filter(colLocBU, Pole = g.Pole && '
         'Site = g.Site && Bloc = g.Bloc), "bloc", g.Site & "/" & g.Bloc, g.Bloc, g.Pole, g.Site, g.Bloc, '
         'Coalesce(LookUp(colLocSite, Pole = g.Pole && Site = g.Site, SiteId), 0))))')
POLES = ('ClearCollect(colLocPole, ForAll(GroupBy(colLocBU, Pole, G) As g, LocSomme(Filter(colLocBU, Pole = g.Pole), "pole", g.Pole, '
         'NomPole(g.Pole), g.Pole, "", "", 0)))')
GROUPE = 'Set(gLocGroupe, LocSomme(colLocBU, "groupe", "", "Total HELORA", "", "", "", 0))'
_SITE = 's.Nom & If(s.Nom <> s.Site, " (" & s.Site & ")", "")'
DEFAUTS = [  # calculés sur les totaux de la nuit (Le vide) ; aucun nombre écrit : tout vient des collections
    'ClearCollect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && NSurf = 0) As s, LocDefaut(1, "surface-site", "métré", "site", s.Site, "", s.N, '
    + _SITE + ' & " : surface non renseignée sur " & LocPluriel(s.N, "local existant", "locaux existants") & If(s.CR > 0, '
    '" (d\'autres champs sont remplis : métré à faire)", ""), "« surface non renseignée · " & LocSurfaceCouv(s) & " », jamais 0 m²", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocBloc, !Pseudo && N > 0 && NSurf = 0 && LocSite(Site).NSurf > 0) As b, LocDefaut(2, "surface-bloc", '
    '"métré", "bloc", b.Site, b.Bloc, b.N, b.Site & "/" & b.Bloc & " : surface non renseignée sur " & LocPluriel(b.N, "local existant", '
    '"locaux existants") & ", dans un site dont les autres blocs sont mesurés", "« surface non renseignée » sur la ligne du bloc ; « m² connus » '
    'pour le site", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && CR = 0) As s, LocDefaut(3, "champs0", "identification", "site", s.Site, "", s.N, '
    + _SITE + ' & " : aucun des " & LocChampsFixes & " champs renseigné sur " & LocPluriel(s.N, "local existant", "locaux existants") & '
    '" : inventaire entier à faire (identification, puis métré)", "« 0 % · aucun des " & LocChampsFixes & " champs renseigné »", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, Unif > 0) As s, LocDefaut(4, "unif", "sécurité", "site", s.Site, "", s.Unif, '
    + _SITE + ' & " : produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun Oui, sur " & '
    'LocPluriel(s.Unif, "local", "locaux") & " (" & Concat(Filter(colLocBloc, Site = s.Site && Unif > 0), Bloc & " " & LocNb(Unif), ", ") & '
    '") ; amiante : " & LocPluriel(s.AmR, "réponse", "réponses") & ", surface : " & LocPluriel(s.NSurf, "local mesuré", "locaux mesurés") & " : possible valeur posée en masse, origine à confirmer", '
    '"« 0 sur n · à confirmer » sur les cases produits dangereux et RX, « à confirmer » sur la protection incendie", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && CA - LocChampsFixes * N = N) As s, LocDefaut(5, "cases", "technique", "site", s.Site, "", '
    's.N, ' + _SITE + ' & " : autant de cases Extraction ou Pulsion cochées que de locaux (" & LocFraction(LocCases(s), s.N) & ") : à vérifier", '
    '"remplissage tel que calculé ; la case cochée ajoute un groupe à renseigner", Blank())))',
    'With({sans: Sort(Filter(colLocSite, N > 0 && AmR + PdR + RxR + RF = 0), Site)}, If(!IsEmpty(sans), Collect(colLocDefauts, LocDefaut(6, '
    '"risques-vide", "sécurité", "groupe", "", "", CountRows(sans), "Aucune réponse amiante, produits dangereux, RX ni protection incendie dans " & '
    'LocPluriel(CountRows(sans), "site qui a des locaux", "sites qui ont des locaux") & " (" & LocPluriel(Sum(sans, N), "local", "locaux") & ") : " & '
    'Concat(sans, Site, ", "), "« vide » dans chaque case de risque de ces sites, jamais 0 ni tiret", Blank()))))',
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && NbBlocs > NbBlocsAvec) As s, LocDefaut(7, "blocs-sans", "référentiel", "site", s.Site, '
    '"", s.NbBlocs - s.NbBlocsAvec, ' + _SITE + ' & " : " & LocPluriel(s.NbBlocs - s.NbBlocsAvec, "bloc", "blocs") & " des Business Units sans local '
    'encodé (" & Concat(LocBlocsSans(s.Site), Bloc, ", ") & " ; " & LocPluriel(Sum(LocBlocsSans(s.Site), NbEtages), "étage", "étages") & ") : à '
    'inventorier ou hors périmètre ?", "ligne repliée « blocs sans local encodé » sous la liste des blocs, sans zéro", Blank())))',
    'With({v: Sort(Filter(colLocSite, N = 0), Pole & "/" & Site)}, If(!IsEmpty(v), Collect(colLocDefauts, LocDefaut(8, "sites-sans", "référentiel", '
    '"groupe", "", "", CountRows(v), LocPluriel(CountRows(v), "site des Business Units", "sites des Business Units") & " sans aucun local existant : " & '
    'Concat(v, Site, ", "), "ligne repliée « sites sans local », « sans objet » et jamais 0 %", Blank()))))',
    'Collect(colLocDefauts, ForAll(Filter(colLocBloc, Pseudo && N > 0) As b, LocDefaut(9, "pseudo", "référentiel", "bloc", b.Site, b.Bloc, b.N, '
    'b.Site & "/" & b.Bloc & " : " & LocPluriel(b.N, "local rattaché", "locaux rattachés") & " à une BU « " & b.Bloc & " » : non localisés", '
    '"ligne « locaux non localisés » ; hors des comptes de blocs", Blank())))',
    'If(!IsEmpty(colSites), Collect(colLocDefauts, ForAll(Filter(colLocSite, SiteId = 0) As s, LocDefaut(10, "hors-liste", "référentiel", "site", s.Site, '
    '"", s.N, s.Site & " : site des Business Units absent de la Liste des sites (pôle " & s.Pole & ")", "le code du site, sans nom ni carte '
    'd\'identité", Blank()))))',
    'If(gLocGroupe.NonCalc > 0, Collect(colLocDefauts, LocDefaut(11, "jamais", "calcul", "groupe", "", "", gLocGroupe.NonCalc, '
    'LocPluriel(gLocGroupe.NonCalc, "étage des Business Units sans date de calcul", "étages des Business Units sans date de calcul") & " : " & '
    'Concat(Filter(colLocBU, NonCalc > 0), Cle, ", "), "« jamais calculé » ; ces étages ne comptent aucun local", Blank())))',
    'If(gLocGroupe.Ancien > 0, Collect(colLocDefauts, LocDefaut(12, "ancien", "calcul", "groupe", "", "", gLocGroupe.Ancien, '
    'LocPluriel(gLocGroupe.Ancien, "étage calculé", "étages calculés") & " avant le dernier calcul (" & Text(gLocGroupe.CalcMax, "dd/mm/yyyy") & '
    '" à " & Text(gLocGroupe.CalcMax, "hh:mm") & ")", "alerte de fraîcheur en tête de l\'écran", Blank())))',
]
# contraintes des totaux (database-reviewer : CHECK) ; une ligne qui les viole est signalée, jamais corrigée
INCOHERENT = ('NSurf > N || AmO > AmR || AmR > N || PdO > PdR || PdR > N || RxO > RxR || RxR > N || RF > N || CR > CA || '
              'CA < LocChampsFixes * N || (NSurf > 0) <> (M2 > 0)')
DEFAUTS.append(
    'With({x: Filter(colLocBU, ' + INCOHERENT + ')}, If(!IsEmpty(x), Collect(colLocDefauts, LocDefaut(17, "incoherent", "calcul", "groupe", "", "", '
    'CountRows(x), LocPluriel(CountRows(x), "étage aux totaux incohérents", "étages aux totaux incohérents") & " (par exemple plus de Oui que de '
    'réponses, ou plus de locaux mesurés que de locaux) : " & Concat(x, Cle, ", "), '
    '"chiffres affichés tels que lus ; à signaler au flux", Blank()))))')
CONSTATS = [  # constats datés (ne viennent pas des Business Units) : date du relevé, aucun nombre
    (13, 'dept', 'identification', 'DateTime(2026, 12, 9, 20, 40, 0)',
     'Nom du Département : vide dans toutes les fiches existantes au relevé HEL-ISE du 09/12/2026 à 20 h 40 (T19). Les totaux de la '
     'nuit ne le détaillent pas : il compte parmi les champs non renseignés.',
     'pas de surface par département ; « Par département : non calculable »'),
    (14, 'sansbu', 'référentiel', 'DateTime(2026, 12, 10, 0, 0, 0)',
     'Des locaux existants n\'ont pas de ligne BU et ne sont comptés nulle part : « TEST » (BU inexistante) et « Compacteur 1 » '
     '(BU « CHJ/PKG/S-2 », absente des Business Units) au contrôle du flux du 09/12/2026, même écart au relevé du 10/12/2026. '
     'Le flux ne publie pas encore ce compte.',
     '« locaux sans ligne BU : non suivis par le tableau »'),
    (15, 'regle', 'calcul', 'DateTime(2026, 12, 9, 21, 8, 0)',
     'Personnes, lits et fauteuils comptés seulement s\'ils sont supérieurs à 0 (règle du flux) ; la règle v2 de T19 compte 0 comme '
     'une réponse. Les locaux de Constantinople ajoutés le 09/12/2026 portent 0 par défaut d\'import (journal T12). Question à Anand.',
     'la règle du flux, dite dans « Méthode »'),
    (16, 'index', 'calcul', 'DateTime(2026, 12, 9, 7, 5, 0)',
     'Surfaces par service : « MIHA - Index de recherche » a été calculé le 09/12/2026 sur les lignes de HEL-ISE des Business Units, '
     '« Existe = Non » comprises, sans les locaux de Constantinople (alors codés CHM, hors des Business Units) ; il n\'est tenu à jour '
     'que par MIHA (T13, T19 C).',
     'm² par service avec leur source et leur date, rapprochés des m² des Business Units'),
]
DEFAUTS += ['Collect(colLocDefauts, ' + ', '.join(
    f'LocDefaut({o}, {fx_str(c)}, {fx_str(f)}, "groupe", "", "", Blank(), {fx_str(t)}, {fx_str(a)}, {d})' for o, c, f, d, t, a in CONSTATS) + ')']
VIDER = 'Clear(colLocBU); Clear(colLocBloc); Clear(colLocSite); Clear(colLocPole); Clear(colLocDefauts); Set(gLocGroupe, Blank())'
CHARGER = (
    'LocCharger(): Void = {If(IsBlank(gLocNav), Set(gLocNav, LocNav0())); Set(gLocEtat, "lecture"); Set(gLocErreur, ""); '
    'IfError(' + LIRE + '; true, Clear(colLocSrc); Set(gLocErreur, "La liste « Helora - Business Units » n\'a pas pu être lue. Détail : " & '
    'FirstError.Message); false); '
    'If(IsBlank(gLocErreur) && CountRows(colLocSrc) >= ProjLimiteLignes, Set(gLocErreur, ' + LIMITE + ')); '
    'If(IsBlank(gLocErreur) && IsEmpty(colLocSrc), Set(gLocErreur, "La liste « Helora - Business Units » n\'a renvoyé aucune ligne : aucun total '
    'n\'est affiché.")); '
    'If(IsBlank(gLocErreur), IfError(ClearCollect(colLocBU, ForAll(colLocSrc As s, ' + LIGNE + ')); ' + SITES + '; ' + BLOCS + '; ' + POLES +
    '; ' + GROUPE + '; ' + '; '.join(DEFAUTS) + '; true, ' + VIDER + '; Set(gLocErreur, "Les totaux lus n\'ont pas pu être calculés. Détail : " & '
    'FirstError.Message); false), ' + VIDER + '); '
    'Clear(colLocSrc); If(IsBlank(gLocErreur), Set(gLocLu, Now())); Set(gLocEtat, If(IsBlank(gLocErreur), "pret", "erreur"))};')

# ====================================================================== services et changements (demandes D1, D2 de B ; M1-6, M1-14, M2-12, M2-15)
# Deux lectures séparées, à la demande, APRÈS LocCharger (elles s'appuient sur colLocBU et sur la date du calcul) ; LocCharger reste une
# seule lecture. « MIHA - Index de recherche » : lignes Nature = "Service" (colonne indexée, filtre délégable ; 489 lignes au 9/12) ;
# « MIHA - Journal des locaux » : lignes créées après le calcul de la nuit (filtre délégable sur « Créé »).
TYPES += [
    'TLocServ := Type({Site: Text, Service: Text, M2: Number, NbEtages: Number});',
    'TLocServs := Type([TLocServ]);',
    'TLocRappro := Type({Site: Text, M2Index: Number, M2BU: Number, Ecart: Number, EtagesIndex: Number, EtagesSansIndex: Number, HorsBU: Number, '
    'Etat: Text, Texte: Text});',
    'TLocJournal := Type({Local: Text, Site: Text, Bloc: Text, Etage: Text, Champ: Text, Avant: Text, Apres: Text, Motif: Text, Origine: Text, '
    'Par: Text, Le: DateTime, Securite: Boolean});',
    'TLocJournaux := Type([TLocJournal]);',
]
IDX = "'MIHA - Index de recherche'"
JOUR = "'MIHA - Journal des locaux'"
_DATE = lambda d: f'Text({d}, "dd/mm/yyyy") & " à " & Text({d}, "hh:mm")'  # noqa: E731
UDF += [
    f'LocSigneM2(x: Number): Text = If(x < 0, "−", x > 0, "+", "") & LocM2(Abs(x));',
    # surface par service d'un site : libellés tels qu'encodés (aucune fusion), étages des Business Units seulement, m² décroissants
    'LocServices(site: Text): TLocServs = Sort(Filter(colLocServ, Site = site), M2, SortOrder.Descending);',
    # rapprochement par étage (M2-12 a) : m² de l'index (services) contre m² des Business Units ; le N de l'index n'est jamais montré
    'LocServicesRappro(site: Text): TLocRappro = With({e: Filter(colLocIdxEt, Site = site), b: Filter(colLocBU, Site = site && N > 0), '
    'm: LocSite(site).M2}, With({mi: Sum(Filter(e, DansBU), M2), sx: CountIf(b, !(Cle in e.Etage)), hx: CountIf(e, !DansBU)}, '
    '{Site: site, M2Index: mi, M2BU: m, Ecart: mi - m, EtagesIndex: CountRows(e), EtagesSansIndex: sx, HorsBU: hx, '
    'Etat: If(gLocIdxEtat = "erreur", "erreur", gLocIdxEtat <> "pret", "nonlu", IsEmpty(e), "absent", "ok"), '
    'Texte: If(gLocIdxEtat = "erreur", gLocIdxErreur, gLocIdxEtat <> "pret", "Index de recherche pas encore lu.", IsEmpty(e), '
    '"Aucun service de ce site dans l\'index de recherche.", "Services de l\'index : " & LocM2(mi) & " ; surfaces des Business Units : " & '
    'LocM2(m) & " ; écart " & LocSigneM2(mi - m) & If(sx > 0, " ; " & LocPluriel(sx, "étage avec des locaux absent", "étages avec des locaux '
    'absents") & " de l\'index", "") & If(hx > 0, " ; " & LocPluriel(hx, "étage de l\'index absent", "étages de l\'index absents") & '
    '" des Business Units", "") & ".")}));',
    'LocServicesSource(): Text = If(gLocIdxEtat <> "pret" || IsBlank(gLocIdxDates.Cree), "", "Index de recherche créé le " & '
    + _DATE('gLocIdxDates.Cree') + ' & ", modifié pour la dernière fois le " & ' + _DATE('gLocIdxDates.Modifie') + ' & ". Calculé sur les '
    'lignes de HEL-ISE des Business Units, « Existe = Non » comprises, et tenu à jour par MIHA seulement : ses m² ne sont pas ceux des '
    'Business Units.");',
    # changements depuis le calcul (journal MIHA) : sécurité et existence d'abord, puis du plus récent au plus ancien
    'LocChangements(site: Text, bloc: Text): TLocJournaux = With({j: Filter(colLocJournal, (IsBlank(site) || Site = site) && '
    '(IsBlank(bloc) || Bloc = bloc))}, Ungroup(Table({L: Sort(Filter(j, Securite), Le, SortOrder.Descending)}, '
    '{L: Sort(Filter(j, !Securite), Le, SortOrder.Descending)}), L));',
    'LocChangementsTexte(site: Text): Text = Switch(gLocJourEtat, "erreur", gLocJourErreur, "pret", With({j: Filter(colLocJournal, '
    'IsBlank(site) || Site = site)}, If(IsEmpty(j), "Aucun changement enregistré par MIHA depuis le calcul", "Au moins " & '
    'LocPluriel(CountRows(j), "changement de champ", "changements de champ") & " enregistrés par MIHA sur " & '
    'LocPluriel(CountRows(Distinct(j, Local)), "local", "locaux") & " depuis le calcul, dont " & CountIf(j, Securite) & " sur la sécurité ou '
    'l\'existence : ils seront comptés au prochain calcul") & ". NoraH V2 et la saisie directe dans SharePoint n\'écrivent pas dans ce '
    'journal."), "Journal des locaux pas encore lu.");',
    # tuile du choix du pôle (demande D3 de B) : colBU est lue entière à la garde, colonnes des totaux comprises ; aucune lecture
    "LocTuile(): Text = If(IsEmpty(colBU), \"\", With({d: Max(colBU, 'Totaux calculés le')}, If(IsBlank(d), \"totaux pas encore calculés\", "
    "LocPluriel(Sum(colBU, 'Locaux existants'), \"local existant\", \"locaux existants\") & \" · totaux du \" & " + _DATE('d') + ")));",
]
IDX_LIRE = ('ClearCollect(colLocIdxSrc, ShowColumns(Filter(' + IDX + ', Nature = "Service"), Title, Site, Valeur, M2, \'Créé\', \'Modifié\'))')
SERVICES = (
    'LocServicesCharger(): Void = {Set(gLocIdxEtat, "lecture"); Set(gLocIdxErreur, ""); '
    'IfError(' + IDX_LIRE + '; true, Clear(colLocIdxSrc); Set(gLocIdxErreur, "L\'index de recherche n\'a pas pu être lu. Détail : " & '
    'FirstError.Message); false); '
    'If(IsBlank(gLocIdxErreur) && CountRows(colLocIdxSrc) >= ProjLimiteLignes, Set(gLocIdxErreur, "L\'index de recherche a renvoyé " & '
    'CountRows(colLocIdxSrc) & " lignes de services, la limite de lecture de l\'appli : aucune surface par service n\'est affichée.")); '
    'If(IsBlank(gLocIdxErreur), ClearCollect(colLocServ, ForAll(GroupBy(ForAll(Filter(colLocIdxSrc, Title in colLocBU.Cle) As x, '
    '{Site: Trim(x.Site), Service: Trim(x.Valeur), Etage: x.Title, M2: Coalesce(x.M2, 0)}), Site, Service, G) As g, '
    '{Site: g.Site, Service: g.Service, M2: Sum(g.G, M2), NbEtages: CountRows(Distinct(g.G, Etage))})); '
    'ClearCollect(colLocIdxEt, ForAll(GroupBy(ForAll(colLocIdxSrc As x, {Site: Trim(x.Site), Etage: x.Title, M2: Coalesce(x.M2, 0)}), Site, '
    'Etage, G) As g, {Site: g.Site, Etage: g.Etage, M2: Sum(g.G, M2), DansBU: g.Etage in colLocBU.Cle})); '
    "Set(gLocIdxDates, {Cree: Min(colLocIdxSrc, 'Créé'), Modifie: Max(colLocIdxSrc, 'Modifié')}), "
    'Clear(colLocServ); Clear(colLocIdxEt); Set(gLocIdxDates, Blank())); '
    'Clear(colLocIdxSrc); Set(gLocIdxEtat, If(IsBlank(gLocIdxErreur), "pret", "erreur"))};')
JOURNAL = (
    'LocJournalCharger(): Void = {Set(gLocJourEtat, "lecture"); Set(gLocJourErreur, ""); '
    'If(IsBlank(gLocGroupe.CalcMax), Clear(colLocJournal); Set(gLocJourErreur, "Aucune date de calcul : les changements depuis le calcul '
    'ne peuvent pas être lus."), '
    'IfError(ClearCollect(colLocJourSrc, Filter(' + JOUR + ", 'Créé' > gLocGroupe.CalcMax)); true, Clear(colLocJourSrc); "
    'Set(gLocJourErreur, "Le journal des locaux n\'a pas pu être lu. Détail : " & FirstError.Message); false); '
    'If(IsBlank(gLocJourErreur) && CountRows(colLocJourSrc) >= ProjLimiteLignes, Set(gLocJourErreur, "Le journal des locaux a renvoyé " & '
    'CountRows(colLocJourSrc) & " lignes depuis le calcul, la limite de lecture de l\'appli : la liste est peut-être incomplète.")); '
    'ClearCollect(colLocJournal, ForAll(colLocJourSrc As j, With({m: Match(Coalesce(j.Title, ""), "^(?<s>[^/]+)/(?<b>[^/]+)/(?<e>[^/]+)/")}, '
    "{Local: Coalesce(j.Title, \"\"), Site: Coalesce(m.s, j.Site, \"\"), Bloc: Coalesce(m.b, \"\"), Etage: Coalesce(m.e, \"\"), "
    "Champ: Coalesce(j.Champ, \"\"), Avant: Coalesce(j.Avant, \"\"), Apres: Coalesce(j.Apres, \"\"), Motif: Coalesce(j.Motif, \"\"), "
    "Origine: Coalesce(j.Origine, \"\"), Par: Coalesce(j.'Créé par'.DisplayName, \"\"), Le: j.'Créé', "
    "Securite: Coalesce(j.Champ, \"\") in LocChampsSecurite}))); Clear(colLocJourSrc)); "
    'Set(gLocJourEtat, If(IsBlank(gLocJourErreur), "pret", "erreur"))};')


# ====================================================================== contrat (vérifié par l'essai, lu par B et C)
FX_NOMS = tuple(re.match(r'(\w+)\s*:=', t).group(1) for t in TYPES) + \
    tuple(re.match(r'(\w+)\s*=', n).group(1) for n in NOMMEES) + \
    tuple(re.match(r'(\w+)\(', u).group(1) for u in UDF) + ('LocCharger', 'LocServicesCharger', 'LocJournalCharger')
COLLECTIONS = ('colLocSrc', 'colLocBU', 'colLocBloc', 'colLocSite', 'colLocPole', 'colLocDefauts', 'colLocIdxSrc', 'colLocServ', 'colLocIdxEt',
               'colLocJourSrc', 'colLocJournal')
GLOBAUX = ('gLocNav', 'gLocEtat', 'gLocErreur', 'gLocLu', 'gLocGroupe', 'gLocIdxEtat', 'gLocIdxErreur', 'gLocIdxDates', 'gLocJourEtat',
           'gLocJourErreur')
CONTRAT_B = ('LocCharger', 'LocGroupe', 'LocPole', 'LocSite', 'LocBloc', 'LocEtage', 'LocPortee', 'LocPoles', 'LocSitesAvec', 'LocSitesSans',
             'LocBlocs', 'LocBlocsSans', 'LocPseudos', 'LocEtages', 'LocACorriger', 'LocBlocsACorriger', 'LocEtagesAvec', 'LocNb', 'LocM2',
             'LocPct', 'LocFraction', 'LocPluriel', 'LocSurface', 'LocSurfaceCouv', 'LocRemplissage', 'LocRemplCouv', 'LocCases', 'LocRisque',
             'LocRisques', 'LocRF', 'LocChamps', 'LocLibelle', 'LocCalcEtat', 'LocCalcTexte', 'LocCalcAlerte', 'LocCalcPortee',
             'LocRisquesPhrase', 'LocPerimetre', 'LocStatut', 'LocChampsFixes', 'LocPseudoBlocs', 'LocAvertRisques', 'LocMethode',
             'LocRisquesDef', 'LocChampsSecurite', 'LocNav0', 'LocServicesCharger', 'LocServices', 'LocServicesRappro', 'LocServicesSource',
             'LocJournalCharger', 'LocChangements', 'LocChangementsTexte', 'LocTuile', 'LocSigneM2')


def section():
    return ('\n//=========== T23 A : tableau de bord Locaux, couche de calcul (totaux par étage des Business Units : portées, '
            'remplissage, risques, fraîcheur, défauts ; lecture LocCharger) ===========\n'
            + '\n'.join(TYPES + NOMMEES + UDF + [CHARGER, SERVICES, JOURNAL]) + '\n')


def formules(en):
    for n in FX_NOMS + COLLECTIONS + GLOBAUX:
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    for n in ('RangEtage', 'NomCourt', 'NomPole', 'ProjLimiteLignes'):
        assert re.search(rf'^{n}\b', en, re.M), f'App.Formulas : {n} attendu (v10)'
    return en + section()


def ecran(nom, yaml_txt):
    return yaml_txt


def nouveaux():
    return []
