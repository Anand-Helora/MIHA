"""MIHA, T23, table A, version 4 (tour 4, confrontation) : couche de calcul du tableau de bord « Locaux ».

Source principale : les 402 lignes de « Helora - Business Units » (une par étage), dont le flux de nuit « MIHA - Recalcul des
totaux BU » écrit les sommes (docs/FLUX_RECALCUL_BU.md). Aucune lecture de HEL-ISE.

Expose (sur le modèle de rounds/T21/A/t21_a.py, assemblé par un générateur comme tools/miha_t21.py) :
  formules(en) -> en   ajoute à la fin d'App.Formulas (syntaxe en-US ; T.to_fr convertit) la section « T23 A » : types, formules
                       nommées (règle du flux, marge du flux PROVISOIRE, pseudo-blocs, mise en garde, méthode), fonctions Loc*
                       (portées groupe / pôle / site / bloc / étage, listes, textes, risques, fraîcheur, défauts, services,
                       changements) et cinq fonctions de comportement : LocCharger (une lecture des BU, calcul unique),
                       LocOuvrir (relit si besoin), LocRelire, LocServicesCharger, LocJournalCharger.
  ecran(nom, yaml) -> yaml   aucun écran touché par A (rendu inchangé).
  nouveaux() -> []           aucun écran créé par A (l'écran est celui de la table B).
  ESSAI                      comment l'essai de C appelle la couche (demande D-A5 de C).
Version 4 (rounds/T23/A/CONFRONTATION.md) : marge du flux et fraîcheur jugée sur une durée (D-A1, M1-R2, M2-P3) ; « non calculé »
avant « aucun local » partout (D-A2, M1-R4, M1-R5, M2-P1) ; état « relire » (M1-R3) et LocOuvrir (D-A3) ; mesure gLocMs + Trace
(D-A4) ; chiffres gardés si la relecture échoue (D-A7) ; ville (D6) ; étages hors pseudo-blocs et étages habités (D7, M2-P8) ;
réponses « à confirmer » séparées (M1-R7) et constat daté durable (M1-R8) ; constat sansbu rattaché à CHJ (M1-R9) ; journal lu en
entier à l'ouverture, changements de sécurité annoncés dans Risques (M1-R10, M2-P9) ; défauts sécurité d'abord (M1-R12) ; tuile
honnête (M1-R13, M2-P10) ; chantier par ligne (M2-P4) ; remplissage « dont n réponses à confirmer » (M2-P5) ; doublon de la Liste
des sites (M2-P10) ; constats « non recalculés » (M2-P11).
Contrat pour B et C : rounds/T23/A/CONTRAT.md. Aucun chiffre de données en dur : seules constantes, la règle du flux (19 champs
fixes, 2 champs du motif uniforme comptés au remplissage), la période du flux (24 h), sa marge (30 min, provisoire), la relecture
(10 min, règle T14), les seuils d'affichage de la règle v2 et les dates des constats datés."""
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
# dans Studio, actualiser « Helora - Business Units » avant de coller (sinon les noms sont soulignés). Les six noms de risque
# (« Amiante Oui »…) ne sont relevés dans aucun fichier du dépôt (D-A6 de C) : à relever dans Studio ; seul COLONNES change.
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

# libellés exacts de la fiche EN SERVICE (rounds/T13/A/a_t13.py, RUBRIQUES ; T25 SP-3) : ce que le journal écrit dans Champ
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
import a_t13 as A13  # noqa: E402
_LIB = {k: lib for _c, _rk, _rt, champs in A13.RUBRIQUES for k, lib, *_ in champs if k}
CHAMPS_SECURITE = [_LIB[k] for k in ('amiante', 'dang', 'rx', 'feu', 'ctrl', 'surv', 'existe')]
assert CHAMPS_SECURITE == ['Amiante', 'Produits dangereux', 'RX', 'Protection incendie', "Contrôle d'accès", 'Intrusion', 'Existe'], CHAMPS_SECURITE

# ====================================================================== types
TLOC_CHAMPS = [('Niveau', 'Text'), ('Cle', 'Text'), ('Nom', 'Text'), ('Pole', 'Text'), ('Site', 'Text'), ('Bloc', 'Text'),
               ('Etage', 'Text'), ('SiteId', 'Number'), ('Ville', 'Text'), ('Rang', 'Number'), ('Pseudo', 'Boolean'),
               ('NbEtages', 'Number'), ('NbEtagesAvec', 'Number'), ('NbBlocs', 'Number'), ('NbBlocsAvec', 'Number'),
               ('NbSites', 'Number'), ('NbSitesAvec', 'Number')] + \
              [(k, 'Number') for k in NUM] + [('Unif', 'Number'), ('NonCalc', 'Number'), ('Ancien', 'Number'),
                                              ('CalcMin', 'DateTime'), ('CalcMax', 'DateTime')]
TYPES = [
    'TLoc := Type({' + ', '.join(f'{k}: {t}' for k, t in TLOC_CHAMPS) + '});',
    'TLocs := Type([TLoc]);',
    'TLocNav := Type({Site: Text, Bloc: Text, Vue: Text});',
    'TLocRisque := Type({Cle: Text, Titre: Text, Oui: Number, Non: Number, NonRens: Number, Rep: Number, RepNet: Number, N: Number, '
    'AConf: Number, Etat: Text, Cellule: Text, Detail: Text, Couv: Text, Annonce: Text});',
    'TLocRisques := Type([TLocRisque]);',
    'TLocChamp := Type({Ordre: Number, Champ: Text, Unite: Text, Ren: Number, App: Number, Pct: Text, Annonce: Text});',
    'TLocChamps := Type([TLocChamp]);',
    'TLocDefaut := Type({Ordre: Number, Code: Text, Famille: Text, Portee: Text, Site: Text, Bloc: Text, Nb: Number, Texte: Text, '
    'Affiche: Text, Le: DateTime});',
    'TLocServ := Type({Site: Text, Service: Text, M2: Number, NbEtages: Number});',
    'TLocServs := Type([TLocServ]);',
    'TLocRappro := Type({Site: Text, M2Index: Number, M2BU: Number, Ecart: Number, EtagesIndex: Number, EtagesSansIndex: Number, HorsBU: Number, '
    'Etat: Text, Texte: Text});',
    'TLocJournal := Type({Local: Text, Site: Text, Bloc: Text, Etage: Text, Champ: Text, Avant: Text, Apres: Text, Motif: Text, Origine: Text, '
    'Par: Text, Le: DateTime, Depuis: Boolean, Securite: Boolean});',
    'TLocJournaux := Type([TLocJournal]);',
]

# ====================================================================== formules nommées (règle, libellés : aucune donnée)
NB = 'Char(160)'
D = lambda d: f'Text({d}, "dd/mm/yyyy") & " à " & Text({d}, "hh:mm")'  # noqa: E731   date et heure locales
AVERT = ('Ce tableau compte les réponses encodées dans HEL-ISE. Il ne remplace ni l\'inventaire amiante, ni les documents de '
         'radioprotection, ni le dossier de prévention incendie du site. Un « Non » vaut ce que vaut sa source.')
METHODE = [  # (titre, texte Power Fx) : la règle du flux, mot pour mot (docs/FLUX_RECALCUL_BU.md)
    ('En bref', '"Les chiffres viennent des totaux par étage recalculés chaque nuit à partir de l\'inventaire des locaux (HEL-ISE), pour les '
                'seuls locaux existants : une fiche corrigée aujourd\'hui sera comptée au calcul de la nuit suivante. « vide » : personne n\'a '
                'répondu, ce qui ne veut pas dire « sans risque ». « à confirmer » : réponses identiques à vérifier avant de s\'y fier. '
                '« non calculé » : étage sans total. Les surfaces par service et les changements viennent d\'autres listes, datées sur '
                'leur onglet."'),
    ('Source', '"Totaux par étage écrits chaque nuit dans « Helora - Business Units » (la liste des étages du groupe) par un traitement '
               'automatique, le flux « MIHA - Recalcul des totaux BU », '
               'sur tous les locaux de HEL-ISE dont « Existe? » vaut exactement « Oui ». Une fiche modifiée après le calcul n\'est '
               'comptée qu\'au calcul suivant. Site, pôle et groupe sont des sommes d\'étages."'),
    ('Fraîcheur', '"Le calcul est attendu toutes les " & LocFluxPeriodeHeures & " h. Le tableau dit qu\'il manque " & LocFluxPeriodeHeures & '
                  '" h et " & LocFluxMargeMinutes & " min après le dernier calcul : cette marge laisse au flux le temps de tourner. '
                  'Elle est provisoire (durée du flux non mesurée) et sera fixée par le BIM support. Si la lecture de l\'appli est plus '
                  'ancienne que le calcul attendu, le tableau propose de relire au lieu d\'accuser le flux. Il relit de lui-même à '
                  'l\'ouverture si sa lecture a plus de " & LocRelireMinutes & " min."'),
    ('Remplissage', '"Champs renseignés ÷ champs applicables, sommés sur les locaux de la portée, jamais une moyenne de pourcentages. '
                    '" & LocChampsFixes & " champs par local, plus le groupe d\'extraction si Extraction est cochée et le groupe de pulsion '
                    'si Pulsion est cochée. « 100 % » seulement si rien ne manque, « 0 % » seulement si rien n\'est rempli. Les réponses '
                    '« à confirmer » (produits dangereux et RX identiques sur tout un étage) y sont comptées et dites à côté."'),
    ('Renseigné', '"Texte (nom, service, département, groupes) : non vide et différent de « NA », « 0 », « - ». Choix : une valeur, « Non » '
                  'compris. Nombres (surface, périmètre, hauteur, personnes, lits, fauteuils) : supérieur à 0 ; un local sans lit ni '
                  'fauteuil ne peut donc pas atteindre 100 % (une autre règle, qui compterait 0 comme une réponse, est à l\'étude). '
                  'Influences externes : toutes les familles du référentiel encodées."'),
    ('Non comptés dans le remplissage', '"Extraction, Pulsion, protection incendie, Titre HAP, Projet, Code, BU, Item_ID, Existe."'),
    ('Risques', '"Amiante, produits dangereux, RX : « Oui » compté à part ; renseigné = une valeur, « Non » compris ; « vide » = personne '
                'n\'a répondu, ce qui ne veut pas dire « sans risque ». « Contrôlé » et « Surveillé » ne sont pas comptés dans les '
                'risques : leur sens (zones de radioprotection ?) est à confirmer."'),
    ('Protection incendie', '"Locaux avec un degré de protection incendie, quel qu\'il soit. La liste n\'a pas de valeur « sans » : un vide '
                            'veut dire « pas de degré » ou « pas encodé ». C\'est une protection, pas un danger : elle est montrée à part."'),
    ('À confirmer', '"Sur un étage, produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun « Oui » '
                    'ni aucune réponse amiante : réponses identiques, peut-être posées d\'office. Elles sont comptées à part '
                    '(« + n à confirmer »). Ce marquage est recalculé chaque nuit et disparaît dès qu\'une réponse de l\'étage change ; '
                    'un constat daté, dans « Données à vérifier », garde la trace de ce qui a été relevé et fait. Le tableau ne '
                    'retire rien de lui-même."'),
    ('Non calculé', '"Un étage sans date de calcul ne compte aucun local : ses cases disent « non calculé », jamais « aucun local », '
                    '« vide » ni « 0 ». Un site ou un bloc qui en contient le dit, et ses sommes sont celles des étages calculés."'),
    ('Surfaces', '"Somme des surfaces supérieures à 0. « m² connus » quand une partie des locaux n\'a pas de surface, avec le nombre '
                 'de locaux mesurés. Les totaux sont additionnés bruts et arrondis à l\'affichage : la somme des lignes arrondies peut '
                 'différer du total d\'un m²."'),
    ('Périmètre', '"Sites, blocs et étages des Business Units. Les blocs « NA » et « TOUS » sont hors des comptes de blocs et d\'étages. '
                  'Un local existant sans ligne BU n\'est compté nulle part."'),
    ('Mise en garde', 'LocAvertRisques'),
]
NOMMEES = [
    # règle du flux (docs/FLUX_RECALCUL_BU.md, « Règle de calcul ») : 19 champs fixes par local, + Extraction cochée, + Pulsion cochée
    '// Règle du flux (docs/FLUX_RECALCUL_BU.md) : 19 champs fixes par local ; produits dangereux et RX comptés au remplissage',
    'LocChampsFixes = 19;',
    # motif uniforme : produits dangereux et RX sont deux des champs comptés au remplissage (la protection incendie est hors score)
    'LocUnifChamps = 2;',
    # période du flux de nuit (docs/FLUX_RECALCUL_BU.md : « Chaque nuit à 00:00 »)
    '// Flux de nuit : un calcul par jour. Marge PROVISOIRE, à confirmer par Anand après la mesure du flux (durée non mesurée)',
    'LocFluxPeriodeHeures = 24;',
    # PROVISOIRE, à confirmer par Anand après la mesure du flux (M5 de C ; spécification : lecture 15 à 60 s, écriture 1 à 3 min, non
    # mesurées) : temps laissé au flux après l'heure attendue avant de dire « le calcul de cette nuit manque »
    'LocFluxMargeMinutes = 30;',
    # règle T14 : relecture à l'ouverture si la dernière lecture a plus de 10 minutes (D-A3 de C)
    '// Règle T14 : relecture à l\'ouverture si la dernière lecture a plus de 10 minutes',
    'LocRelireMinutes = 10;',
    # pseudo-blocs des Business Units (aucun local aujourd'hui) : hors des listes et des comptes de blocs et d'étages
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
    'LocSigneM2(x: Number): Text = If(x < 0, "−", x > 0, "+", "") & LocM2(Abs(x));',
    'LocPluriel(n: Number, un: Text, plusieurs: Text): Text = LocNb(n) & " " & If(n > 1, plusieurs, un);',
    f'LocPct(r: Number, a: Number): Text = If(IsBlank(a) || a <= 0, "sans objet", r <= 0, "0" & {NB} & "%", r >= a, "100" & {NB} & "%", '
    f'With({{p: Round(r / a * 100, 1)}}, If(p < 0.1, "<" & {NB} & "0,1" & {NB} & "%", p >= 100, "99,9" & {NB} & "%", '
    f'Substitute(Text(p, "0.0", "en-US"), ".", ",") & {NB} & "%")));',
    'LocFraction(r: Number, a: Number): Text = LocNb(r) & " / " & LocNb(a);',
    # --- somme d'étages (une seule définition pour bloc, site, pôle, groupe) : t = lignes de colLocBU
    #     NbEtages : étages des blocs réels (pour un pseudo-bloc : ses lignes) ; NbEtagesAvec : étages des blocs réels qui ont des locaux
    'LocSomme(t: TLocs, niveau: Text, cle: Text, nom: Text, pole: Text, site: Text, bloc: Text, siteId: Number, ville: Text): TLoc = '
    'With({c: Filter(t, NonCalc = 0), ps: !IsBlank(bloc) && bloc in LocPseudoBlocs, hab: Distinct(Filter(t, !Pseudo && N > 0), Site & "/" & Bloc)}, '
    'With({mx: If(IsEmpty(c), Blank(), Max(c, CalcMax))}, '
    '{Niveau: niveau, Cle: cle, Nom: nom, Pole: pole, Site: site, Bloc: bloc, Etage: "", SiteId: siteId, Ville: ville, Rang: Blank(), '
    'Pseudo: ps, NbEtages: If(ps, CountRows(t), CountIf(t, !Pseudo)), '
    'NbEtagesAvec: If(ps, 0, CountIf(t, !Pseudo && (Site & "/" & Bloc) in hab.Value)), '
    'NbBlocs: CountRows(Distinct(Filter(t, !Pseudo), Site & "/" & Bloc)), NbBlocsAvec: CountRows(hab), '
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
    # --- non calculé (M1-R5, M2-P1) : une portée qui contient un étage sans date n'affirme jamais une absence
    'LocNonCalc(a: TLoc): Boolean = a.NonCalc > 0;',
    # --- listes : « avec » = des locaux comptés OU des étages non calculés (ils peuvent en avoir) ; « sans » = calculé et vide
    'LocPoles(): TLocs = Sort(colLocPole, Pole);',
    'LocSitesAvec(pole: Text): TLocs = Sort(Filter(colLocSite, (N > 0 || NonCalc > 0) && (IsBlank(pole) || Pole = pole)), N, SortOrder.Descending);',
    'LocSitesSans(pole: Text): TLocs = Sort(Filter(colLocSite, N = 0 && NonCalc = 0 && (IsBlank(pole) || Pole = pole)), Pole & "/" & Site);',
    'LocBlocs(site: Text): TLocs = Sort(Filter(colLocBloc, Site = site && !Pseudo && (N > 0 || NonCalc > 0)), Bloc);',
    'LocBlocsSans(site: Text): TLocs = Sort(Filter(colLocBloc, Site = site && !Pseudo && N = 0 && NonCalc = 0), Bloc);',
    'LocPseudos(site: Text): TLocs = Sort(Filter(colLocBloc, Site = site && Pseudo), Bloc);',
    # étages : du plus haut au plus bas (comme la coupe), les codes illisibles (NA, TOUS…) à la fin. Studio 10/12 : Ungroup d'une
    # table dont un L est vide y ajoute une ligne vide (changements : « vide → vide » sur un journal vide) : on filtre les L vides.
    'LocEtages(site: Text, bloc: Text): TLocs = With({e: Filter(colLocBU, Site = site && Bloc = bloc)}, '
    'Ungroup(Filter(Table({L: Sort(Filter(e, !IsBlank(Rang)), Rang, SortOrder.Descending)}, {L: Sort(Filter(e, IsBlank(Rang)), Etage)}), !IsEmpty(L)), L));',
    # à corriger (M2-3) : groupe -> sites, site -> blocs, bloc -> étages ; triés par locaux sans surface ; LocChantier dit lequel (M2-P4)
    'LocACorriger(site: Text, bloc: Text): TLocs = If(IsBlank(site), Sort(Filter(colLocSite, N > 0), N - NSurf, SortOrder.Descending), '
    'IsBlank(bloc), Sort(Filter(colLocBloc, Site = site && N > 0), N - NSurf, SortOrder.Descending), '
    'Sort(Filter(colLocBU, Site = site && Bloc = bloc && N > 0), N - NSurf, SortOrder.Descending));',
    'LocBlocsACorriger(): TLocs = Sort(Filter(colLocBloc, N > NSurf), N - NSurf, SortOrder.Descending);',
    'LocChantier(a: TLoc): Text = If(a.N = 0, "", a.CR = 0, "fiches entières à remplir", a.NSurf < a.N && a.Unif > 0, '
    '"à mesurer, réponses à confirmer", a.NSurf < a.N, "surfaces à mesurer", a.Unif > 0, "réponses à confirmer", a.CR < a.CA, "champs à compléter", "");',
    # étages dont la ligne BU a au moins un Oui (oui = true) ou une réponse (oui = false) : seuls étages à relire pour la liste des locaux (M1-9, M1-R6)
    'LocEtagesAvec(r: Text, oui: Boolean): TLocs = Filter(colLocBU, Switch(r, "amiante", If(oui, AmO, AmR), "dangereux", If(oui, PdO, PdR), '
    '"rx", If(oui, RxO, RxR), "rf", RF, 0) > 0);',
    # --- table de vérité (M2-1) : non calculé, aucun local, surface, remplissage
    'LocSurface(a: TLoc): Text = If(LocNonCalc(a) && (a.N = 0 || a.NSurf = 0), "non calculé", a.N = 0, "aucun local existant", '
    'a.NSurf = 0, "surface non renseignée", a.NSurf < a.N || LocNonCalc(a), LocM2(a.M2) & " connus", LocM2(a.M2));',
    'LocSurfaceCouv(a: TLoc): Text = If(a.N = 0, "", LocFraction(a.NSurf, a.N) & If(a.N > 1, " locaux mesurés", " local mesuré") & '
    'If(LocNonCalc(a), " (étages calculés)", ""));',
    'LocRemplissage(a: TLoc): Text = If(LocNonCalc(a) && (a.N = 0 || a.CR = 0), "non calculé", a.N = 0, "sans objet", LocPct(a.CR, a.CA));',
    # remplissage : la part des réponses « à confirmer » est dite (M2-P5), rien n'est retiré
    'LocRemplCouv(a: TLoc): Text = If(a.N = 0, "", a.CR = 0, If(LocNonCalc(a), "", "aucun des " & LocChampsFixes & " champs renseigné"), '
    'LocFraction(a.CR, a.CA) & " champs" & If(a.Unif > 0, " · dont " & LocNb(LocUnifChamps * a.Unif) & " réponses à confirmer", ""));',
    # cases conditionnelles cochées (Extraction, Pulsion) = champs applicables au-delà des champs fixes
    'LocCases(a: TLoc): Number = a.CA - LocChampsFixes * a.N;',
    # --- risques : Oui / Non / non renseigné, couverture, « vide », réponses « à confirmer » comptées à part (M1-R7) ;
    #     protection incendie à part (deux états) ; « non calculé » avant toute absence
    'LocRisque(a: TLoc, r: Text): TLocRisque = With({o: Switch(r, "amiante", a.AmO, "dangereux", a.PdO, "rx", a.RxO, "rf", a.RF, 0), '
    'rep: Switch(r, "amiante", a.AmR, "dangereux", a.PdR, "rx", a.RxR, "rf", a.RF, 0), u: If(r in ["dangereux", "rx", "rf"], a.Unif, 0), '
    'ti: Coalesce(LookUp(LocRisquesDef, Cle = r, Titre), r), nc: LocNonCalc(a), '
    'nce: LocPluriel(a.NonCalc, "étage sans date de calcul", "étages sans date de calcul")}, If(r = "rf", '
    '{Cle: r, Titre: ti, Oui: o, Non: Blank(), NonRens: a.N - o, Rep: o, RepNet: o - u, N: a.N, AConf: u, '
    'Etat: If(nc && o = 0, "noncalc", a.N = 0, "sansobjet", o = 0, "aucun", "degre"), '
    'Cellule: If(nc && o = 0, "non calculé", a.N = 0, "—", o = 0, "non encodé", o - u = 0, LocPluriel(u, "local", "locaux") & " à confirmer", '
    'LocNb(o - u) & If(u > 0, " · + " & LocNb(u) & " à confirmer", "")), '
    'Detail: If(nc && o = 0, "non calculé : " & nce, a.N = 0, "aucun local existant", o = 0, "aucun degré encodé · " & LocNb(a.N) & " sans valeur", '
    'LocNb(o - u) & " avec un degré" & If(u > 0, " · + " & LocNb(u) & " à confirmer", "") & " · " & LocNb(a.N - o) & " sans valeur"), '
    'Couv: If(a.N = 0, "", LocFraction(o - u, a.N) & " avec un degré" & If(u > 0, " · + " & LocNb(u) & " à confirmer", "")), '
    'Annonce: ti & " : " & If(nc && o = 0, "non calculé, " & nce, a.N = 0, "sans objet, aucun local existant", o = 0, '
    '"aucun degré encodé sur " & LocPluriel(a.N, "local", "locaux"), LocPluriel(o, "local avec un degré", "locaux avec un degré") & '
    'If(u > 0, ", dont " & LocNb(u) & " à confirmer (réponses identiques par étage)", "") & ", " & LocNb(a.N - o) & " sans valeur") & '
    'If(nc && o > 0, " ; " & nce, "")}, '
    '{Cle: r, Titre: ti, Oui: o, Non: rep - o, NonRens: a.N - rep, Rep: rep, RepNet: rep - u, N: a.N, AConf: u, '
    'Etat: If(nc && rep = 0, "noncalc", a.N = 0, "sansobjet", rep = 0, "vide", o = 0, "non", "oui"), '
    'Cellule: If(nc && rep = 0, "non calculé", a.N = 0, "—", rep = 0, "vide", rep - u = 0, LocPluriel(u, "local", "locaux") & " à confirmer", '
    'LocNb(o) & " sur " & LocNb(rep - u) & If(u > 0, " · + " & LocNb(u) & " à confirmer", "")), '
    'Detail: If(nc && rep = 0, "non calculé : " & nce, a.N = 0, "aucun local existant", rep = 0, "aucune réponse sur " & '
    'LocPluriel(a.N, "local", "locaux"), LocNb(o) & " Oui · " & LocNb(rep - o) & " Non" & If(u > 0, ", dont " & LocNb(u) & " à confirmer", "") & '
    '" · " & LocNb(a.N - rep) & " sans réponse"), '
    'Couv: If(a.N = 0, "", LocFraction(rep - u, a.N) & " renseignés" & If(u > 0, " · + " & LocNb(u) & " à confirmer", "")), '
    'Annonce: ti & " : " & If(nc && rep = 0, "non calculé, " & nce, a.N = 0, "sans objet, aucun local existant", rep = 0, '
    '"aucune réponse sur " & LocPluriel(a.N, "local", "locaux"), LocNb(o) & " Oui sur " & LocPluriel(rep, "réponse", "réponses") & '
    'If(u > 0, ", dont " & LocNb(u) & " à confirmer (réponses identiques par étage)", "") & ", " & '
    'LocPluriel(a.N - rep, "local sans réponse", "locaux sans réponse")) & If(nc && rep > 0, " ; " & nce, "")}));',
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
    'LocLibelle(a: TLoc): Text = a.Nom & If(a.Niveau = "site" && a.Nom <> a.Site, " (" & a.Site & ")", "") & ", " & If(LocNonCalc(a) && a.N = 0, '
    '"non calculé (" & LocPluriel(a.NonCalc, "étage sans date de calcul", "étages sans date de calcul") & ")", a.N = 0, '
    '"aucun local existant", LocPluriel(a.N, "local existant", "locaux existants") & ", surface " & LocSurface(a) & ", " & LocSurfaceCouv(a) & '
    '", remplissage " & LocRemplissage(a) & " (" & LocRemplCouv(a) & "), " & Concat(LocRisques(a), Annonce, ", ") & ", " & LocRF(a).Annonce & '
    'If(LocNonCalc(a), ", " & LocPluriel(a.NonCalc, "étage non calculé", "étages non calculés"), ""));',
    # --- fraîcheur : jugée sur une durée depuis le dernier calcul (M2-P3), avec la marge du flux (D-A1) ; « relire » si la lecture
    #     de l'appli est plus ancienne que le calcul attendu (M1-R3) ; Power Apps lit MIHA_CalculeLe en heure locale (à vérifier : C)
    'LocCalcAttendu(d: DateTime): DateTime = DateAdd(DateAdd(d, LocFluxPeriodeHeures, TimeUnit.Hours), LocFluxMargeMinutes, TimeUnit.Minutes);',
    'LocCalcEtat(): Text = If(IsBlank(gLocGroupe.CalcMax), "jamais", LocCalcAttendu(gLocGroupe.CalcMax) < Now(), '
    'If(!IsBlank(gLocLu) && gLocLu < LocCalcAttendu(gLocGroupe.CalcMax), "relire", "manque"), '
    'gLocGroupe.Ancien + gLocGroupe.NonCalc > 0, "ecart", "ok");',
    'LocCalcTexte(): Text = If(IsBlank(gLocGroupe.CalcMax), "Totaux jamais calculés", "Totaux calculés le " & ' + D('gLocGroupe.CalcMax') + ');',
    'LocCalcAlerte(): Text = With({g: gLocGroupe, e: LocCalcEtat()}, If(e = "jamais", "Aucun total n\'a encore été calculé : '
    'le flux de nuit n\'a écrit aucune date dans les Business Units.", e = "ok", "", Concat(Filter(Table('
    '{t: If(e = "relire", "Chiffres lus le " & ' + D('gLocLu') + ' & " : le calcul de la nuit a pu avoir lieu depuis. Relire pour l\'avoir.", '
    'e = "manque", "Le calcul de cette nuit manque : chiffres du " & ' + D('g.CalcMax') + ' & ". Les fiches modifiées depuis n\'y sont pas.", "")}, '
    '{t: If(g.Ancien > 0, LocPluriel(g.Ancien, "étage calculé", "étages calculés") & " plus tôt (le plus ancien le " & ' + D('g.CalcMin') +
    ' & ").", "")}, '
    '{t: If(g.NonCalc > 0, LocPluriel(g.NonCalc, "étage jamais calculé", "étages jamais calculés") & If(g.NonCalc > 1, " : leurs locaux", '
    '" : ses locaux") & " ne sont pas comptés.", "")}), !IsBlank(t)), t, " ")));',
    'LocCalcPortee(a: TLoc): Text = If(IsBlank(a.Niveau) || IsBlank(gLocGroupe.CalcMax), "", a.NonCalc > 0, '
    'LocPluriel(a.NonCalc, "étage jamais calculé", "étages jamais calculés"), !IsBlank(a.CalcMin) && a.CalcMin < gLocGroupe.CalcMax, '
    '"calcul plus ancien que le reste : " & ' + D('a.CalcMin') + ', "");',
    # --- phrases calculées (jamais écrites en dur : M1-4, M2-2) ; un site non calculé n'est ni « avec » ni « sans » réponse
    'LocRisquesPhrase(): Text = With({avec: Sort(Filter(colLocSite, AmR + PdR + RxR + RF > 0), Site), '
    'sans: Sort(Filter(colLocSite, N > 0 && NonCalc = 0 && AmR + PdR + RxR + RF = 0), Site), vides: CountIf(colLocSite, N = 0 && NonCalc = 0), '
    'nc: Sort(Filter(colLocSite, NonCalc > 0), Site)}, If(IsEmpty(colLocSite), "", '
    '"Amiante, produits dangereux, RX ou protection incendie renseignés dans " & LocPluriel(CountRows(avec), "site", "sites") & " sur " & '
    'CountRows(colLocSite) & If(IsEmpty(avec), "", " : " & Concat(avec, Site, ", ")) & "." & If(IsEmpty(sans), "", " Aucune réponse dans " & '
    'LocPluriel(CountRows(sans), "site qui a des locaux", "sites qui ont des locaux") & " (" & LocPluriel(Sum(sans, N), "local", "locaux") & ") : " & '
    'Concat(sans, Site, ", ") & ".") & If(vides = 0, "", " " & If(vides > 1, "Les " & vides & " sites sans local n\'ont", "Le site sans local n\'a") & '
    '" aucune donnée.") & If(IsEmpty(nc), "", " Étages non calculés dans : " & Concat(nc, Site, ", ") & ".")));',
    'LocPerimetre(): Text = If(IsBlank(gLocGroupe.Niveau), "", LocPluriel(gLocGroupe.NbSites, "site", "sites") & '
    '" dans les Business Units (référentiel des étages), dont " & gLocGroupe.NbSitesAvec & " avec des locaux ; " & LocPluriel(gLocGroupe.NbBlocs, "bloc", "blocs") & '
    '", dont " & gLocGroupe.NbBlocsAvec & " avec des locaux" & If(IsEmpty(colSites), "", " ; Liste des sites : " & '
    'LocPluriel(CountIf(colSites, Statut.Value = "Actif"), "site actif", "sites actifs")) & ".");',
    # statut (région Live.Polite) : aucun nombre de locaux quand rien n'est calculé (D-A2) ; « au moins » si des étages ne le sont pas
    'LocStatut(): Text = Switch(gLocEtat, "lecture", "Lecture des totaux des Business Units…", "erreur", If(gLocGarde, '
    '"Relecture impossible. " & gLocErreur & " Chiffres lus le " & ' + D('gLocLu') + ' & ", gardés.", gLocErreur), "pret", '
    'If(LocCalcEtat() = "jamais", "Business Units lues (" & LocPluriel(CountRows(colLocBU), "étage", "étages") & ") : aucun total calculé.", '
    '"Totaux lus : " & LocPluriel(CountRows(colLocBU), "étage", "étages") & ", " & If(gLocGroupe.NonCalc > 0, If(gLocGroupe.N = 0, '
    '"aucun local compté", "au moins " & LocPluriel(gLocGroupe.N, "local existant", "locaux existants")) & " (" & '
    'LocPluriel(gLocGroupe.NonCalc, "étage non calculé", "étages non calculés") & ")", LocPluriel(gLocGroupe.N, "local existant", '
    '"locaux existants")) & ". " & LocCalcTexte() & "."), "");',
    # --- un défaut de données (forme unique de colLocDefauts)
    'LocDefaut(ordre: Number, code: Text, famille: Text, portee: Text, site: Text, bloc: Text, nb: Number, texte: Text, affiche: Text, '
    'le: DateTime): TLocDefaut = {Ordre: ordre, Code: code, Famille: famille, Portee: portee, Site: site, Bloc: bloc, Nb: nb, Texte: texte, '
    'Affiche: affiche, Le: le};',
]

# ====================================================================== LocCharger (fonction de comportement) : une lecture, un calcul
LIMITE = ('"La liste « Helora - Business Units » a renvoyé " & CountRows(colLocSrc) & " lignes, la limite de lecture de l\'appli : '
          'la lecture est peut-être incomplète. Aucun total n\'est calculé. Relevez la limite de lignes de l\'appli, puis Relire."')
# Studio (10/12, collage T23) : dans une fonction, les lignes d'un ShowColumns perdent les noms d'affichage (s.Bloc refusé, s.Title accepté) ;
# la liste entière garde les noms d'affichage, comme le journal (colLocJourSrc) et colBU (Scr_Garde).
LIRE = ('ClearCollect(colLocSrc, ' + SOURCE + ')')
_n = {k: f'Coalesce(s.{COL[k]}, 0)' for k in NUM}
LIGNE = (  # une ligne de colLocBU (TLoc, niveau étage) ; les 0 écrits par le flux restent des 0, un vide (jamais calculé) devient 0 + NonCalc
    'With({cle: Trim(s.Title), bl: Trim(s.Bloc), et: Trim(s.Etage), c: s.' + COL['CalcLe'] + ', n: ' + _n['N'] + ', amr: ' + _n['AmR'] +
    ', pdo: ' + _n['PdO'] + ', pdr: ' + _n['PdR'] + ', rxo: ' + _n['RxO'] + ', rxr: ' + _n['RxR'] + ', rf: ' + _n['RF'] + '}, '
    'With({ps: bl in LocPseudoBlocs}, '
    '{Niveau: "etage", Cle: cle, Nom: et, Pole: Trim(s.Pôle), Site: Trim(s.Site), Bloc: bl, Etage: et, SiteId: 0, Ville: "", '
    'Rang: RangEtage(et), Pseudo: ps, NbEtages: 1, NbEtagesAvec: If(!ps && n > 0, 1, 0), NbBlocs: If(ps, 0, 1), '
    'NbBlocsAvec: If(!ps && n > 0, 1, 0), NbSites: 1, NbSitesAvec: If(n > 0, 1, 0), N: n, M2: ' + _n['M2'] + ', NSurf: ' + _n['NSurf'] +
    ', CR: ' + _n['CR'] + ', CA: ' + _n['CA'] + ', AmO: ' + _n['AmO'] + ', AmR: amr, PdO: pdo, PdR: pdr, RxO: rxo, RxR: rxr, RF: rf, '
    # motif uniforme (M1-5, M2-11) : produits dangereux, RX et RF renseignés autant de fois, aucun Oui, aucune réponse amiante
    'Unif: If(pdr > 0 && pdr = rxr && rxr = rf && pdo + rxo = 0 && amr = 0, pdr, 0), '
    'NonCalc: If(IsBlank(c), 1, 0), Ancien: 0, CalcMin: c, CalcMax: c}))')
# site : nom court et ID par pôle + code + Actif (le premier si doublon) ; ville relue par l'ID (clé unique de la Liste des sites)
SITES = ('ClearCollect(colLocSite, ForAll(GroupBy(colLocBU, Pole, Site, G) As g, With({si: LookUp(colSites, Pôle.Value = g.Pole && '
         'Nom = g.Site && Statut.Value = "Actif")}, With({sid: Coalesce(si.ID, 0)}, LocSomme(Filter(colLocBU, Pole = g.Pole && Site = g.Site), '
         '"site", g.Site, Coalesce(NomCourt(si.\'nom complèt\'), g.Site), g.Pole, g.Site, "", sid, Coalesce(LookUp(colSites, ID = sid, ville), ""))))))')
BLOCS = ('ClearCollect(colLocBloc, ForAll(GroupBy(colLocBU, Pole, Site, Bloc, G) As g, With({sx: LookUp(colLocSite, Pole = g.Pole && '
         'Site = g.Site)}, LocSomme(Filter(colLocBU, Pole = g.Pole && Site = g.Site && Bloc = g.Bloc), "bloc", g.Site & "/" & g.Bloc, g.Bloc, '
         'g.Pole, g.Site, g.Bloc, Coalesce(sx.SiteId, 0), Coalesce(sx.Ville, "")))))')
POLES = ('ClearCollect(colLocPole, ForAll(GroupBy(colLocBU, Pole, G) As g, LocSomme(Filter(colLocBU, Pole = g.Pole), "pole", g.Pole, '
         'NomPole(g.Pole), g.Pole, "", "", 0, "")))')
GROUPE = 'Set(gLocGroupe, LocSomme(colLocBU, "groupe", "", "Total HELORA", "", "", "", 0, ""))'
_SITE = 's.Nom & If(s.Nom <> s.Site, " (" & s.Site & ")", "")'


def _constat(ordre, code, famille, site, date_fx, date_txt, texte, affiche):
    """Constat daté : ne vient pas des Business Units ; « non recalculé » (M2-P11) ; aucun nombre."""
    return (f'Collect(colLocDefauts, LocDefaut({ordre}, {fx_str(code)}, {fx_str(famille)}, "groupe", {fx_str(site)}, "", Blank(), '
            f'{fx_str("Constat du " + date_txt + ", non recalculé : " + texte)}, {fx_str(affiche)}, {date_fx}))')


# contraintes des totaux (database-reviewer : CHECK) ; une ligne qui les viole est signalée, jamais corrigée
INCOHERENT = ('NSurf > N || AmO > AmR || AmR > N || PdO > PdR || PdR > N || RxO > RxR || RxR > N || RF > N || CR > CA || '
              'CA < LocChampsFixes * N || (NSurf > 0) <> (M2 > 0)')
DEFAUTS = [  # dans l'ordre d'affichage (M1-R12 : sécurité d'abord) ; calculés sur les totaux (Le vide) ou constats datés
    # 1. sécurité : motif uniforme (calculé)
    'ClearCollect(colLocDefauts, ForAll(Filter(colLocSite, Unif > 0) As s, LocDefaut(1, "unif", "sécurité", "site", s.Site, "", s.Unif, '
    + _SITE + ' & " : produits dangereux, RX et protection incendie renseignés le même nombre de fois, sans aucun Oui, sur " & '
    'LocPluriel(s.Unif, "local", "locaux") & " (" & Concat(Filter(colLocBloc, Site = s.Site && Unif > 0), Bloc & " " & LocNb(Unif), ", ") & '
    '") ; amiante : " & If(s.AmR = 0, "aucune réponse", LocPluriel(s.AmR, "réponse", "réponses")) & ", surface : " & If(s.NSurf = 0, '
    '"aucun local mesuré", LocPluriel(s.NSurf, "local mesuré", "locaux mesurés")) & " : réponses identiques, peut-être posées d\'office à la '
    'création des fiches ; à vérifier", "« + n à confirmer » à côté des réponses, jamais mêlé aux autres", Blank())))',
    # 2. sécurité : constat durable du motif (M1-R8)
    _constat(2, 'unif-constat', 'sécurité', 'CON', 'DateTime(2026, 12, 10, 8, 40, 0)', '10/12/2026',
             'à Constantinople, les locaux créés le 09/12/2026 (ID 59007 à 59388) avaient tous « Non » (produits dangereux, RX) et un même '
             'degré de protection incendie. Réponses vidées le 10/12/2026 à 08 h 40, à la demande du responsable ; les totaux en tiendront '
             'compte au prochain calcul.',
             '« à confirmer » jusqu\'au prochain calcul de la nuit, puis « vide »'),
    # 3. sécurité : sites calculés sans aucune réponse
    'With({sans: Sort(Filter(colLocSite, N > 0 && NonCalc = 0 && AmR + PdR + RxR + RF = 0), Site)}, If(!IsEmpty(sans), Collect(colLocDefauts, '
    'LocDefaut(3, "risques-vide", "sécurité", "groupe", "", "", CountRows(sans), "Aucune réponse amiante, produits dangereux, RX ni protection '
    'incendie dans " & LocPluriel(CountRows(sans), "site qui a des locaux", "sites qui ont des locaux") & " (" & LocPluriel(Sum(sans, N), "local", '
    '"locaux") & ") : " & Concat(sans, Site, ", "), "« vide » dans chaque case de risque de ces sites, jamais 0 ni tiret", Blank()))))',
    # 4. référentiel : locaux sans ligne BU (M1-R9 : rattaché à CHJ, où est le compacteur)
    _constat(4, 'sansbu', 'référentiel', 'CHJ', 'DateTime(2026, 12, 10, 0, 0, 0)', '10/12/2026',
             'des locaux existants, rattachés à aucun étage des Business Units, ne sont comptés nulle part : ID 59004 « TEST » (BU '
             'inexistante) et ID 59006 « Compacteur 1 » (BU « CHJ/PKG/S-2 », absente des Business Units). Le calcul de la nuit ne publie '
             'pas encore ce compte.', '« locaux sans ligne BU : non suivis par le tableau », en pied des blocs et des risques du site'),
    # 5-8. métré, identification, technique
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && NSurf = 0) As s, LocDefaut(5, "surface-site", "métré", "site", s.Site, "", s.N, '
    + _SITE + ' & " : surface non renseignée sur " & LocPluriel(s.N, "local existant", "locaux existants") & If(s.CR > 0, '
    '" (d\'autres champs sont remplis : surfaces à mesurer)", ""), "« surface non renseignée · " & LocSurfaceCouv(s) & " », jamais 0 m²", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocBloc, !Pseudo && N > 0 && NSurf = 0 && LocSite(Site).NSurf > 0) As b, LocDefaut(6, "surface-bloc", '
    '"métré", "bloc", b.Site, b.Bloc, b.N, b.Site & "/" & b.Bloc & " : surface non renseignée sur " & LocPluriel(b.N, "local existant", '
    '"locaux existants") & ", dans un site dont les autres blocs sont mesurés", "« surface non renseignée » sur la ligne du bloc ; « m² connus » '
    'pour le site", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && CR = 0) As s, LocDefaut(7, "champs0", "identification", "site", s.Site, "", s.N, '
    + _SITE + ' & " : aucun des " & LocChampsFixes & " champs renseigné sur " & LocPluriel(s.N, "local existant", "locaux existants") & '
    '" : fiches entières à remplir (identification, puis surfaces)", "« 0 % · aucun des " & LocChampsFixes & " champs renseigné »", Blank())))',
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && CA - LocChampsFixes * N = N) As s, LocDefaut(8, "cases", "technique", "site", s.Site, "", '
    's.N, ' + _SITE + ' & " : autant de cases Extraction ou Pulsion cochées que de locaux (" & LocFraction(LocCases(s), s.N) & ") : à vérifier", '
    '"remplissage tel que calculé ; la case cochée ajoute un groupe à renseigner", Blank())))',
    # 9-13. référentiel (un bloc ou un site non calculé n'est jamais « sans local » : M2-P1)
    'Collect(colLocDefauts, ForAll(Filter(colLocSite, N > 0 && CountRows(LocBlocsSans(Site)) > 0) As s, LocDefaut(9, "blocs-sans", "référentiel", '
    '"site", s.Site, "", CountRows(LocBlocsSans(s.Site)), ' + _SITE + ' & " : " & LocPluriel(CountRows(LocBlocsSans(s.Site)), "bloc", "blocs") & '
    '" des Business Units sans local encodé (" & Concat(LocBlocsSans(s.Site), Bloc, ", ") & " ; " & LocPluriel(Sum(LocBlocsSans(s.Site), NbEtages), '
    '"étage", "étages") & ") : à inventorier ou hors périmètre ?", "ligne repliée « blocs sans local encodé » sous la liste des blocs, sans zéro", '
    'Blank())))',
    'With({v: Sort(Filter(colLocSite, N = 0 && NonCalc = 0), Pole & "/" & Site)}, If(!IsEmpty(v), Collect(colLocDefauts, LocDefaut(10, "sites-sans", '
    '"référentiel", "groupe", "", "", CountRows(v), LocPluriel(CountRows(v), "site des Business Units", "sites des Business Units") & " sans aucun '
    'local existant : " & Concat(v, Site, ", "), "ligne repliée « sites sans local », « sans objet » et jamais 0 %", Blank()))))',
    'Collect(colLocDefauts, ForAll(Filter(colLocBloc, Pseudo && N > 0) As b, LocDefaut(11, "pseudo", "référentiel", "bloc", b.Site, b.Bloc, b.N, '
    'b.Site & "/" & b.Bloc & " : " & LocPluriel(b.N, "local rattaché", "locaux rattachés") & " à une BU « " & b.Bloc & " » : non localisés", '
    '"ligne « locaux non localisés » ; hors des comptes de blocs", Blank())))',
    'If(!IsEmpty(colSites), Collect(colLocDefauts, ForAll(Filter(colLocSite, SiteId = 0) As s, LocDefaut(12, "hors-liste", "référentiel", "site", '
    's.Site, "", s.N, s.Site & " : site des Business Units absent de la Liste des sites (pôle " & s.Pole & ")", "le code du site, sans nom ni carte '
    'd\'identité", Blank()))))',
    # doublon dans la Liste des sites (M2-P10) : même code, même pôle, actif -> nom, ville et SiteId ambigus (le premier est pris)
    'Collect(colLocDefauts, ForAll(Filter(ForAll(colLocSite As s, {Site: s.Site, Pole: s.Pole, Nb: CountIf(colSites, Pôle.Value = s.Pole && '
    'Nom = s.Site && Statut.Value = "Actif")}), Nb > 1) As d, LocDefaut(13, "doublon-liste", "référentiel", "site", d.Site, "", d.Nb, d.Site & '
    '" : " & d.Nb & " sites actifs de même code dans le pôle " & d.Pole & " de la Liste des sites", "nom, ville et carte d\'identité du premier ; '
    'à dédoublonner dans la Liste des sites", Blank())))',
    # 14-16. calcul
    'If(gLocGroupe.NonCalc > 0, Collect(colLocDefauts, LocDefaut(14, "jamais", "calcul", "groupe", "", "", gLocGroupe.NonCalc, '
    'If(gLocGroupe.NonCalc >= CountRows(colLocBU), "Aucun étage des Business Units n\'a de date de calcul : le flux n\'y a encore rien écrit", '
    'LocPluriel(gLocGroupe.NonCalc, "étage des Business Units sans date de calcul", "étages des Business Units sans date de calcul") & " : " & '
    'Concat(Filter(colLocBU, NonCalc > 0), Cle, ", ")), "« non calculé » ; ces étages ne comptent aucun local, ni « aucun local » ni « vide »", '
    'Blank())))',
    'If(gLocGroupe.Ancien > 0, Collect(colLocDefauts, LocDefaut(15, "ancien", "calcul", "groupe", "", "", gLocGroupe.Ancien, '
    'LocPluriel(gLocGroupe.Ancien, "étage calculé", "étages calculés") & " avant le dernier calcul (" & ' + D('gLocGroupe.CalcMax') + ' & ")", '
    '"alerte de fraîcheur en tête de l\'écran", Blank())))',
    'With({x: Filter(colLocBU, ' + INCOHERENT + ')}, If(!IsEmpty(x), Collect(colLocDefauts, LocDefaut(16, "incoherent", "calcul", "groupe", "", "", '
    'CountRows(x), LocPluriel(CountRows(x), "étage aux totaux incohérents", "étages aux totaux incohérents") & " (par exemple plus de Oui que de '
    'réponses, ou plus de locaux mesurés que de locaux) : " & Concat(x, Cle, ", "), "chiffres affichés tels que lus ; à signaler au flux", Blank()))))',
    # 17-19. constats datés (identification, calcul)
    _constat(17, 'dept', 'identification', '', 'DateTime(2026, 12, 9, 20, 40, 0)', '09/12/2026',
             'Nom du Département vide dans toutes les fiches existantes au relevé de l\'inventaire de 20 h 40. Les totaux de la nuit ne le '
             'détaillent pas : il compte parmi les champs non renseignés.', 'pas de surface par département ; « Par département : non calculable »'),
    _constat(18, 'regle', 'calcul', '', 'DateTime(2026, 12, 9, 21, 8, 0)', '09/12/2026',
             'personnes, lits et fauteuils ne comptent comme renseignés que s\'ils sont supérieurs à 0 ; une autre règle, qui compterait 0 '
             'comme une réponse, est à l\'étude. Les locaux de Constantinople créés ce jour-là portent 0 par défaut d\'import.',
             'la règle du flux, dite dans « Méthode »'),
    _constat(19, 'index', 'calcul', '', 'DateTime(2026, 12, 9, 7, 5, 0)', '09/12/2026',
             'surfaces par service : « MIHA - Index de recherche » a été calculé sur les lignes de HEL-ISE des Business Units, « Existe = Non » '
             'comprises, sans les locaux de Constantinople (alors codés CHM, hors des Business Units) ; il n\'est tenu à jour que par MIHA.', 'm² par service avec leur source et leur date, rapprochés des m² des Business Units'),
]
VIDER = 'Clear(colLocBU); Clear(colLocBloc); Clear(colLocSite); Clear(colLocPole); Clear(colLocDefauts); Set(gLocGroupe, Blank())'
_MS = 'DateDiff(gLocMs.Le, Now(), TimeUnit.Milliseconds)'
CHARGER = (
    'LocCharger(): Void = {If(IsBlank(gLocNav), Set(gLocNav, LocNav0())); Set(gLocEtat, "lecture"); Set(gLocErreur, ""); Set(gLocGarde, false); '
    'Set(gLocMs, {Lecture: 0, Calcul: 0, Lignes: 0, Le: Now()}); '
    'IfError(' + LIRE + '; true, Clear(colLocSrc); Set(gLocErreur, "La liste « Helora - Business Units » n\'a pas pu être lue. Détail : " & '
    'FirstError.Message); false); '
    'Set(gLocMs, Patch(gLocMs, {Lecture: ' + _MS + '})); '
    'If(IsBlank(gLocErreur) && CountRows(colLocSrc) >= ProjLimiteLignes, Set(gLocErreur, ' + LIMITE + ')); '
    'If(IsBlank(gLocErreur) && IsEmpty(colLocSrc), Set(gLocErreur, "La liste « Helora - Business Units » n\'a renvoyé aucune ligne : aucun total '
    'n\'est calculé.")); '
    # lecture en échec : les chiffres d'une lecture précédente sont gardés (D-A7 de C, M2-P12) et dits « gardés » ; sinon rien
    'If(IsBlank(gLocErreur), IfError(ClearCollect(colLocBU, ForAll(colLocSrc As s, ' + LIGNE + ')); ' + SITES + '; ' + BLOCS + '; ' + POLES +
    '; ' + GROUPE + '; ' + '; '.join(DEFAUTS) + '; true, ' + VIDER + '; Set(gLocErreur, "Les totaux lus n\'ont pas pu être calculés. Détail : " & '
    'FirstError.Message); false), If(IsEmpty(colLocBU), ' + VIDER + ', Set(gLocGarde, true))); '
    'Clear(colLocSrc); If(IsBlank(gLocErreur), Set(gLocLu, Now())); '
    'Set(gLocMs, Patch(gLocMs, {Calcul: ' + _MS + ' - gLocMs.Lecture, Lignes: CountRows(colLocBU)})); '
    'Set(gLocEtat, If(IsBlank(gLocErreur), "pret", "erreur")); '
    # mesure dans l'appli publiée (D-A4 de C) : Moniteur
    'Trace("MIHA Locaux : lecture des Business Units", TraceSeverity.Information, {etat: gLocEtat, lignes: gLocMs.Lignes, '
    'msLecture: gLocMs.Lecture, msCalcul: gLocMs.Calcul, garde: gLocGarde})};')

# ====================================================================== services, changements, ouverture
# Lectures séparées, APRÈS LocCharger (elles s'appuient sur colLocBU et sur la date du calcul) ; LocCharger reste une seule lecture des BU.
# « MIHA - Index de recherche » : lignes Nature = "Service" (colonne indexée, filtre délégable ; 489 lignes au 9/12), à la demande.
# « MIHA - Journal des locaux » : tout le journal (petite liste), les plus récentes d'abord, à l'ouverture (M1-R10, M2-P9).
IDX = "'MIHA - Index de recherche'"
JOUR = "'MIHA - Journal des locaux'"
UDF += [
    # surface par service d'un site : libellés tels qu'encodés (aucune fusion), étages des Business Units seulement, m² décroissants
    'LocServices(site: Text): TLocServs = Sort(Filter(colLocServ, Site = site), M2, SortOrder.Descending);',
    # rapprochement par étage (M2-12 a) : m² de l'index (services) contre m² des Business Units ; le N de l'index n'est jamais montré
    'LocServicesRappro(site: Text): TLocRappro = With({e: Filter(colLocIdxEt, Site = site), b: Filter(colLocBU, Site = site && N > 0), '
    'm: LocSite(site).M2}, With({mi: Sum(Filter(e, DansBU), M2), sx: CountIf(b, !(Cle in e.Etage)), hx: CountIf(e, !DansBU)}, '
    '{Site: site, M2Index: mi, M2BU: m, Ecart: mi - m, EtagesIndex: CountRows(e), EtagesSansIndex: sx, HorsBU: hx, '
    'Etat: If(gLocIdxEtat = "erreur", "erreur", gLocIdxEtat <> "pret", "nonlu", IsEmpty(e), "absent", "ok"), '
    'Texte: If(gLocIdxEtat = "erreur", gLocIdxErreur, gLocIdxEtat <> "pret", "Index de recherche pas encore lu.", IsEmpty(e), '
    '"Aucun service de ce site dans l\'index de recherche" & If(IsBlank(gLocIdxDates.Modifie), "", " (mis à jour pour la dernière fois '
    'le " & ' + D('gLocIdxDates.Modifie') + ' & ")") & " : un site ajouté ou recodé hors de MIHA n\'y figure pas tant que l\'index n\'est pas '
    'recalculé.", "Services de l\'index : " & LocM2(mi) & " ; surfaces des Business Units : " & '
    'LocM2(m) & " ; écart " & LocSigneM2(mi - m) & If(sx > 0, " ; " & LocPluriel(sx, "étage avec des locaux absent", "étages avec des locaux '
    'absents") & " de l\'index", "") & If(hx > 0, " ; " & LocPluriel(hx, "étage de l\'index absent", "étages de l\'index absents") & '
    '" des Business Units", "") & ".")}));',
    'LocServicesSource(): Text = If(gLocIdxEtat <> "pret" || IsBlank(gLocIdxDates.Cree), "", "Index de recherche créé le " & '
    + D('gLocIdxDates.Cree') + ' & ", modifié pour la dernière fois le " & ' + D('gLocIdxDates.Modifie') + ' & ". Calculé sur les '
    'lignes de HEL-ISE des Business Units, « Existe = Non » comprises, et tenu à jour par MIHA seulement : ses m² ne sont pas ceux des '
    'Business Units.");',
    # changements (journal MIHA) : sécurité et existence d'abord, puis du plus récent ; Depuis = après le calcul, pas encore compté
    'LocChangements(site: Text, bloc: Text): TLocJournaux = With({j: Filter(colLocJournal, (IsBlank(site) || Site = site) && '
    '(IsBlank(bloc) || Bloc = bloc))}, Ungroup(Filter(Table({L: Sort(Filter(j, Securite), Le, SortOrder.Descending)}, '
    '{L: Sort(Filter(j, !Securite), Le, SortOrder.Descending)}), !IsEmpty(L)), L));',
    'LocChangementsTexte(site: Text): Text = Switch(gLocJourEtat, "erreur", gLocJourErreur, "pret", With({j: Filter(colLocJournal, '
    'IsBlank(site) || Site = site)}, With({d: Filter(j, Depuis)}, If(IsEmpty(d), "Aucun changement enregistré par MIHA depuis le calcul", '
    '"Au moins " & LocPluriel(CountRows(d), "changement de champ", "changements de champ") & " enregistrés par MIHA sur " & '
    'LocPluriel(CountRows(Distinct(d, Local)), "local", "locaux") & " depuis le calcul, dont " & CountIf(d, Securite) & " sur la sécurité ou '
    'l\'existence : pas encore comptés") & ". " & If(IsEmpty(j), "Journal des locaux vide", LocPluriel(CountRows(j), "changement de champ", '
    '"changements de champ") & " au journal" & If(gLocJourPartiel, " (les " & ProjLimiteLignes & " plus récents seulement)", "")) & '
    '". Les modifications faites ailleurs que dans MIHA n\'apparaissent pas ici.")), "Journal des locaux pas encore lu.");',
    # en tête des Risques (M1-R10) : changements de sécurité depuis le calcul ; "" s'il n'y en a pas ou si le journal n'est pas lu
    'LocSecuDepuis(site: Text): Text = If(gLocJourEtat <> "pret", "", With({m: CountIf(colLocJournal, Depuis && Securite && (IsBlank(site) || '
    'Site = site))}, If(m = 0, "", "Au moins " & LocPluriel(m, "changement de sécurité ou d\'existence", "changements de sécurité ou '
    'd\'existence") & " depuis le calcul : chiffres à revoir (voir Changements).")));',
    # tuile du choix du pôle (demande D3 de B) : chiffres de la dernière lecture du tableau de bord, rien avant (M2-P10) ; calcul
    # manquant dit (M1-R13). Studio 10/12 : colBU de la garde ne porte pas les colonnes des totaux (l'appli ne demande à SharePoint
    # que les colonnes qu'elle voit utilisées ; une fonction sur colBU ne compte pas) : la tuile affichait « totaux du 01/01/1970 ».
    "LocTuile(): Text = With({d: gLocGroupe.CalcMax}, If(gLocEtat <> \"pret\" || IsBlank(d), \"\", "
    "LocPluriel(gLocGroupe.N, \"local existant\", \"locaux existants\") & \" · totaux du \" & " + D('d') +
    " & If(LocCalcAttendu(d) < Now(), \" · calcul de la nuit manquant\", \"\")));",
]
IDX_LIRE = ('ClearCollect(colLocIdxSrc, Filter(' + IDX + ', Nature = "Service"))')  # même raison que LIRE
SERVICES = (
    'LocServicesCharger(): Void = {Set(gLocIdxEtat, "lecture"); Set(gLocIdxErreur, ""); Set(gLocIdxMs, {Lecture: 0, Calcul: 0, Lignes: 0, Le: Now()}); '
    'IfError(' + IDX_LIRE + '; true, Clear(colLocIdxSrc); Set(gLocIdxErreur, "L\'index de recherche n\'a pas pu être lu. Détail : " & '
    'FirstError.Message); false); '
    'Set(gLocIdxMs, Patch(gLocIdxMs, {Lecture: DateDiff(gLocIdxMs.Le, Now(), TimeUnit.Milliseconds), Lignes: CountRows(colLocIdxSrc)})); If(IsBlank(gLocIdxErreur) && CountRows(colLocIdxSrc) >= ProjLimiteLignes, Set(gLocIdxErreur, "L\'index de recherche a renvoyé " & '
    'CountRows(colLocIdxSrc) & " lignes de services, la limite de lecture de l\'appli : aucune surface par service n\'est affichée.")); '
    'If(IsBlank(gLocIdxErreur), ClearCollect(colLocServ, ForAll(GroupBy(ForAll(Filter(colLocIdxSrc, Title in colLocBU.Cle) As x, '
    '{Site: Trim(x.Site), Service: Trim(x.Valeur), Etage: x.Title, M2: Coalesce(x.M2, 0)}), Site, Service, G) As g, '
    '{Site: g.Site, Service: g.Service, M2: Sum(g.G, M2), NbEtages: CountRows(Distinct(g.G, Etage))})); '
    'ClearCollect(colLocIdxEt, ForAll(GroupBy(ForAll(colLocIdxSrc As x, {Site: Trim(x.Site), Etage: x.Title, M2: Coalesce(x.M2, 0)}), Site, '
    'Etage, G) As g, {Site: g.Site, Etage: g.Etage, M2: Sum(g.G, M2), DansBU: g.Etage in colLocBU.Cle})); '
    "Set(gLocIdxDates, {Cree: Min(colLocIdxSrc, 'Créé'), Modifie: Max(colLocIdxSrc, 'Modifié')}), "
    'Clear(colLocServ); Clear(colLocIdxEt); Set(gLocIdxDates, Blank())); '
    'Clear(colLocIdxSrc); Set(gLocIdxEtat, If(IsBlank(gLocIdxErreur), "pret", "erreur")); Set(gLocIdxMs, Patch(gLocIdxMs, {Calcul: DateDiff(gLocIdxMs.Le, Now(), TimeUnit.Milliseconds) - gLocIdxMs.Lecture})); Trace("MIHA Locaux : lecture de l\'index des services", TraceSeverity.Information, {etat: gLocIdxEtat, lignes: gLocIdxMs.Lignes, msLecture: gLocIdxMs.Lecture, msCalcul: gLocIdxMs.Calcul})};')
JOURNAL = (
    'LocJournalCharger(): Void = {Set(gLocJourEtat, "lecture"); Set(gLocJourErreur, ""); Set(gLocJourPartiel, false); '
    'IfError(ClearCollect(colLocJourSrc, Sort(' + JOUR + ', ID, SortOrder.Descending)); true, Clear(colLocJourSrc); '
    'Set(gLocJourErreur, "Le journal des locaux n\'a pas pu être lu. Détail : " & FirstError.Message); false); '
    'Set(gLocJourPartiel, CountRows(colLocJourSrc) >= ProjLimiteLignes); '
    'ClearCollect(colLocJournal, ForAll(colLocJourSrc As j, With({m: Match(Coalesce(j.Title, ""), "^(?<s>[^/]+)/(?<b>[^/]+)/(?<e>[^/]+)/")}, '
    "{Local: Coalesce(j.Title, \"\"), Site: Coalesce(m.s, j.Site, \"\"), Bloc: Coalesce(m.b, \"\"), Etage: Coalesce(m.e, \"\"), "
    "Champ: Coalesce(j.Champ, \"\"), Avant: Coalesce(j.Avant, \"\"), Apres: Coalesce(j.Apres, \"\"), Motif: Coalesce(j.Motif, \"\"), "
    "Origine: Coalesce(j.Origine, \"\"), Par: Coalesce(j.'Créé par'.DisplayName, \"\"), Le: j.'Créé', "
    "Depuis: IsBlank(gLocGroupe.CalcMax) || j.'Créé' > gLocGroupe.CalcMax, Securite: Coalesce(j.Champ, \"\") in LocChampsSecurite}))); "
    # regroupement par site et bloc (M2-P9), calculé une fois
    'ClearCollect(colLocJourLieux, ForAll(GroupBy(colLocJournal, Site, Bloc, G) As g, {Site: g.Site, Bloc: g.Bloc, Nb: CountRows(g.G), '
    'NbDepuis: CountIf(g.G, Depuis), NbSecu: CountIf(g.G, Securite), Locaux: CountRows(Distinct(g.G, Local)), Dernier: Max(g.G, Le)})); '
    'Clear(colLocJourSrc); Set(gLocJourEtat, If(IsBlank(gLocJourErreur), "pret", "erreur"))};')
# ouverture de l'écran (D-A3 de C) : relit les BU et le journal si rien n'est prêt ou si la lecture a plus de LocRelireMinutes
OUVRIR = ('LocOuvrir(): Void = {If(gLocEtat <> "pret" || IsBlank(gLocLu) || DateDiff(gLocLu, Now(), TimeUnit.Minutes) >= LocRelireMinutes, '
          'LocCharger(); If(!IsEmpty(colLocBU), LocJournalCharger()))};')
RELIRE = 'LocRelire(): Void = {LocCharger(); If(!IsEmpty(colLocBU), LocJournalCharger())};'
COMPORTEMENT = [CHARGER, SERVICES, JOURNAL, OUVRIR, RELIRE]

# ====================================================================== contrat (vérifié par l'essai, lu par B et C)
FX_NOMS = tuple(re.match(r'(\w+)\s*:=', t).group(1) for t in TYPES) + \
    tuple(re.match(r'(\w+)\s*=', n).group(1) for n in NOMMEES if not n.startswith('//')) + \
    tuple(re.match(r'(\w+)\(', u).group(1) for u in UDF) + tuple(re.match(r'(\w+)\(', c).group(1) for c in COMPORTEMENT)
COLLECTIONS = ('colLocSrc', 'colLocBU', 'colLocBloc', 'colLocSite', 'colLocPole', 'colLocDefauts', 'colLocIdxSrc', 'colLocServ', 'colLocIdxEt',
               'colLocJourSrc', 'colLocJournal', 'colLocJourLieux')
GLOBAUX = ('gLocNav', 'gLocEtat', 'gLocErreur', 'gLocLu', 'gLocGroupe', 'gLocGarde', 'gLocMs', 'gLocIdxEtat', 'gLocIdxErreur', 'gLocIdxDates',
           'gLocJourEtat', 'gLocJourErreur', 'gLocJourPartiel', 'gLocIdxMs')
CONTRAT_B = ('LocCharger', 'LocOuvrir', 'LocRelire', 'LocGroupe', 'LocPole', 'LocSite', 'LocBloc', 'LocEtage', 'LocPortee', 'LocPoles',
             'LocSitesAvec', 'LocSitesSans', 'LocBlocs', 'LocBlocsSans', 'LocPseudos', 'LocEtages', 'LocACorriger', 'LocBlocsACorriger',
             'LocChantier', 'LocEtagesAvec', 'LocNonCalc', 'LocNb', 'LocM2', 'LocPct', 'LocFraction', 'LocPluriel', 'LocSurface', 'LocSurfaceCouv',
             'LocRemplissage', 'LocRemplCouv', 'LocCases', 'LocRisque', 'LocRisques', 'LocRF', 'LocChamps', 'LocLibelle', 'LocCalcEtat',
             'LocCalcTexte', 'LocCalcAlerte', 'LocCalcPortee', 'LocCalcAttendu', 'LocRisquesPhrase', 'LocPerimetre', 'LocStatut',
             'LocChampsFixes', 'LocUnifChamps', 'LocFluxPeriodeHeures', 'LocFluxMargeMinutes', 'LocRelireMinutes', 'LocPseudoBlocs',
             'LocAvertRisques', 'LocMethode', 'LocRisquesDef', 'LocChampsSecurite', 'LocNav0', 'LocServicesCharger', 'LocServices',
             'LocServicesRappro', 'LocServicesSource', 'LocJournalCharger', 'LocChangements', 'LocChangementsTexte', 'LocSecuDepuis',
             'LocTuile', 'LocSigneM2')

# demande D-A5 de C (forme de rounds/T23/C/bouchons/t23_a_bouchon.py) : comment l'essai de C appelle la couche et lit ses résultats
ESSAI = {
    'source': SOURCE,
    'charger': 'LocCharger()', 'ouvrir': 'LocOuvrir()', 'relire': 'LocRelire()',
    'etat': 'gLocEtat', 'etat_lecture': 'lecture', 'etat_pret': 'pret', 'etat_erreur': 'erreur',
    'erreur': 'gLocErreur', 'garde': 'gLocGarde', 'mesure': 'gLocMs', 'lu': 'gLocLu',
    'groupe': 'gLocGroupe', 'sites': 'colLocSite', 'blocs': 'colLocBloc', 'etages': 'colLocBU',
    'cle_pole': 'Pole', 'cle_site': 'Site', 'cle_bloc': 'Bloc',
    'champs': {k: k for k in NUM},
    'non_calc': 'NonCalc',
    'calc_etat': 'LocCalcEtat()', 'calc_ok': 'ok', 'calc_jamais': 'jamais', 'calc_manque': 'manque', 'calc_ecart': 'ecart',
    'calc_relire': 'relire',
    'calc_texte': 'LocCalcTexte()', 'calc_alerte': 'LocCalcAlerte()', 'statut': 'LocStatut()',
    'limite': 'ProjLimiteLignes',
}


def section():
    return ('\n//=========== T23 A : tableau de bord Locaux, couche de calcul (totaux par étage des Business Units : portées, '
            'remplissage, risques, fraîcheur, défauts, services, changements ; lectures LocCharger, LocOuvrir) ===========\n'
            + '\n'.join(TYPES + NOMMEES + UDF + COMPORTEMENT) + '\n')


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
