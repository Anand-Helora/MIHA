"""MIHA, Sécurité incendie, lot HYD-1 : couche Hydrants (dévidoirs muraux et hydrants extérieurs), consultation et modification.

Demande d'Anand du 14/12/2026 (10 h 04 « on fait les hydrants », réponses 12 h 43, « ok vas y » 15 h 14) ; maquette P7
(maquette/inc/gen_inc7.py) ; liste « Helora - Hydrants » refaite le 14/12/2026 (rounds/HYD/COLONNES_HYDRANTS.md, journal T12).

Principe : une « couche » (gIncCouche : "ext" extincteurs, "hyd" hydrants). En couche hyd, IncCharger lit « Helora - Hydrants » et remplit
colIncExt avec la même forme que les extincteurs ; Scr_Pole, Scr_Site, Scr_IncCoupe et Scr_IncEtage servent aux deux couches. Leurs textes
propres aux extincteurs deviennent, en couche hyd, des textes d'hydrants (hydify : chaque littéral concerné devient
If(gIncCouche = "hyd", "<hydrants>", "<extincteurs>")). Correspondance des champs (même forme que les extincteurs) :
  Type = Famille ; Souscat = Diamètre ; Statut = Statut ; Expire = « Oui » si Test HP Nok (compté « test HP Nok » à la place d'« expiré ») ;
  Etat = Test HP ; Benor = Signalisation ; Cartouche = Accès ; Borne = Type de borne ; Installation = Emplacement ;
  Peremption = Date dernier test HP ; Controle = Date dernier contrôle.
Hydrant extérieur : sans BU ni local (Bu, Bloc, Etage vides) ; hors coupe ; page Scr_HydAbords.
Nature (règle de la maquette P7, acceptée) : ? si Disparu ; X si statut ou test HP Nok ; V si statut Ok ; sinon sans statut.
Écrans nouveaux : Scr_HydAbords (abords du site), Scr_HydFiche (modifier et ajouter, hyd_fiche.py).
Limite de ce lot : la feuille de tournée des dévidoirs (à part, réponse 8) n'est pas encore faite ; ses liens sont cachés en couche hyd.
Syntaxe des formules : en-US."""
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
sys.path.insert(0, os.path.join(RACINE, 'rounds', 'INC', 'CODE', 'B'))
sys.path.insert(0, os.path.join(RACINE, 'rounds', 'INC', 'CODE', 'C'))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(RACINE, 'maquette', 'inc'))
import inc_b as B  # noqa: E402
from inc_b import lbl, img, rect, txt, bouton, ico, lien, fx, E  # noqa: E402

HYD = 'gIncCouche = "hyd"'
LIEN_HYD = 'https://helorabe.sharepoint.com/sites/masterplan/Lists/HELHydrants/DispForm.aspx?ID='

# ------------------------------------------------------------------ textes : extincteurs -> hydrants
REGLES = [
    (r'Helora - Extincteurs', 'Helora - Hydrants'),
    (r'\bExpirés\b', 'Test HP Nok'), (r'\bexpirés\b', 'test HP Nok'), (r'\bExpiré\b', 'Test HP Nok'), (r'\bexpiré\b', 'test HP Nok'),
    (r'\bExtincteurs\b', 'Hydrants'), (r'\bextincteurs\b', 'hydrants'), (r'\bExtincteur\b', 'Hydrant'), (r'\bextincteur\b', 'hydrant'),
    (r'EXTINnn', 'HYDnn'), (r'EXTIN', 'HYD'),
]
LIT = re.compile(r'"(?:[^"]|"")*"')


def hyd_texte(t):
    for a, b in REGLES:
        t = re.sub(a, b, t)
    return t


def hydify_ligne(ligne):
    """Chaque littéral Power Fx de la ligne qui change en couche hyd devient If(gIncCouche = "hyd", "<hyd>", "<ext>")."""
    if ligne.count('"') % 2:
        return ligne, 0
    n = [0]

    def f(m):
        lit = m.group(0)
        h = hyd_texte(lit)
        if h == lit:
            return lit
        n[0] += 1
        return f'If({HYD}, {h}, {lit})'
    out, pos = [], 0
    # ne pas toucher les littéraux déjà emballés (idempotence) : on saute If(gIncCouche = "hyd", ...
    for m in LIT.finditer(ligne):
        out.append(ligne[pos:m.start()])
        avant = ligne[max(0, m.start() - 16):m.start()]
        out.append(m.group(0) if avant.endswith('gIncCouche = ') else f(m))
        pos = m.end()
    out.append(ligne[pos:])
    return ''.join(out), n[0]


def hydify(texte):
    lignes, total = [], 0
    for l in texte.split('\n'):
        l2, n = hydify_ligne(l)
        lignes.append(l2)
        total += n
    return '\n'.join(lignes), total


# ------------------------------------------------------------------ données
HYDX = ('ForAll(colHydSrc As s, With({bu: LookUp(colIncBU, Id = s.BU.Id), cd: Trim(s.Title), st: Trim(s.StatutH.Value), tp: Trim(s.\'Test HP\'.Value), '
        'ex: s.Famille.Value = "Hydrant extérieur"}, With({p: Split(cd, "/")}, '
        '{Id: s.ID, Code: cd, BuId: If(ex, Blank(), s.BU.Id), Bu: If(ex, "", Coalesce(bu.Title, s.BU.Value)), '
        'Site: Coalesce(bu.Site, First(p).Value), Bloc: If(ex, "", Coalesce(bu.Bloc, If(CountRows(p) >= 3, Index(p, 2).Value, ""))), '
        'Etage: If(ex, "", Coalesce(bu.Etage, If(CountRows(p) >= 3, Index(p, 3).Value, ""))), Local: If(ex, Blank(), s.Local), '
        "Type: s.Famille.Value, Souscat: s.'Diamètre'.Value, Statut: st, Expire: If(tp = \"Nok\", \"Oui\", IsBlank(tp), \"\", \"Non\"), Etat: tp, "
        "Benor: Trim(s.Signalisation.Value), Cartouche: Trim(s.'Accès'.Value), Borne: Trim(s.'Type de borne'.Value), "
        "Commentaire: s.Commentaire, Cree: s.'Créé', Modifie: s.'Modifié', Nature: HydNature(st, tp), Motif: HydMotif(st, tp), "
        'MotifEncode: Switch(st, "Disparu", "Disparu", "Ok", If(tp = "Nok", "Ok · test HP Nok", "Ok"), "Nok", "Nok · " & HydMotif(st, tp), '
        '"statut non renseigné" & If(tp = "Nok", " · test HP Nok", "")), '
        "Essai: cd in HydFichesEssai, Installation: s.Emplacement, Peremption: s.'Date dernier test HP', Controle: s.'Date dernier contrôle', "
        f'Modif: ProjJourDe(s.\'Modifié\') > ProjJourDe(s.\'Créé\'), Lien: "{LIEN_HYD}" & s.ID}})))')


def _icones():
    import icones as I
    return {k: I.ICONES[k][2] + I.ICONES[k][3] for k in ('hydrant', 'borne')}


FORMULES = [
    '// ======== Sécurité incendie, lot HYD-1 : couche Hydrants (rounds/HYD/CODE/hyd.py) ; gIncCouche : "ext" (défaut) ou "hyd"',
    '// Fiches d\'essai de HEL-Hydrants, reprises le 14/12/2026 (réponse d\'Anand, 12 h 43) : comptées, toujours nommées',
    'HydFichesEssai = ["CHJ/D/01/03/HYD01", "CHJ/D/01/14/HYD02"];',
    '// Règle de la maquette P7 : ? disparu ; X statut ou test HP Nok ; V statut Ok ; sinon sans statut',
    'HydNature(statut: Text, test: Text): Text = If(statut = "Disparu", "?", statut = "Nok" || test = "Nok", "X", statut = "Ok", "V", "");',
    'HydMotif(statut: Text, test: Text): Text = If(statut = "Disparu", "disparu", With({m: Concat(Filter(Table({t: "statut Nok", c: statut = "Nok"}, '
    '{t: "test HP Nok", c: test = "Nok"}), c), t, ", ")}, If(!IsBlank(m), m, statut = "Ok", "Ok", "statut non renseigné")));',
    '// Code proposé d\'un dévidoir : comme IncCodePropose, suffixe HYDnn (numéro suivant du local) ; hydrant extérieur : SITE/EXT/HYDnn (réponse 2)',
    'HydCodePropose(site: Text, bloc: Text, etage: Text, n: Number): Text = IfError(With({e: Filter(colIncExt, Site = site && Bloc = bloc && Etage = etage), '
    'b: Filter(colIncExt, Site = site && Bloc = bloc)}, With({s2: If(IsEmpty(b), bloc, Index(Split(First(b).Code, "/"), 2).Value), '
    's3: If(IsEmpty(e), If(StartsWith(etage, "N") || StartsWith(etage, "S"), Mid(etage, 2), etage), Index(Split(First(e).Code, "/"), 3).Value), '
    'nd: If(IsEmpty(e), 2, Len(Index(Split(First(e).Code, "/"), 4).Value))}, With({p: site & "/" & s2 & "/" & s3 & "/" & Text(n, Left("0000", nd)) & "/"}, '
    'p & "HYD" & Text(1 + Coalesce(Max(Filter(colIncExt, StartsWith(Code, p)), IfError(Value(Mid(Last(Split(Code, "/")).Value, 4), "en-US"), 0)), 0), "00")))), "");',
    'HydCodeExt(site: Text): Text = With({p: site & "/EXT/HYD"}, p & Text(1 + Coalesce(Max(Filter(colIncExt, StartsWith(Code, p)), '
    'IfError(Value(Mid(Code, Len(p) + 1), "en-US"), 0)), 0), "00"));',
    'HydCodeOk(t: Text, ext: Boolean): Boolean = If(ext, IsMatch(t, "[A-Z]+/EXT/HYD[0-9]{2,}"), IsMatch(t, "[A-Z]+/[A-Za-z.]+/-?[0-9]+[a-z]?/[0-9]+/HYD[0-9]{2,}"));',
    '// Résumé de la tuile Hydrants de l\'accueil (lecture courte, relue après LocRelireMinutes) ; une panne n\'est jamais lue comme un fait',
    'HydResume(): Void = {If(gHydSyn.Etat <> "lu" || IsBlank(gHydSyn.Lu) || DateDiff(gHydSyn.Lu, Now(), TimeUnit.Minutes) >= LocRelireMinutes, '
    'Set(gHydSyn, {Etat: "lecture", Lu: Now(), Tot: 0, Dis: 0, Def: 0, Ok: 0, Ess: 0, Ext: 0, Sites: "", NbSites: 0}); '
    "IfError(ClearCollect(colHydSrc, 'Helora - Hydrants'); "
    "With({t: ForAll(colHydSrc As s, {N: HydNature(Trim(s.StatutH.Value), Trim(s.'Test HP'.Value)), E: Trim(s.Title) in HydFichesEssai, "
    'X: s.Famille.Value = "Hydrant extérieur", S: First(Split(Trim(s.Title), "/")).Value})}, '
    'Set(gHydSyn, {Etat: "lu", Lu: Now(), Tot: CountRows(t), Dis: CountIf(t, N = "?"), Def: CountIf(t, N = "X"), Ok: CountIf(t, N = "V"), '
    'Ess: CountIf(t, E), Ext: CountIf(t, X), Sites: Concat(Distinct(t, S), Value, ", "), NbSites: CountRows(Distinct(t, S))})), '
    'Set(gHydSyn, Patch(gHydSyn, {Etat: "erreur"}))); Clear(colHydSrc))};',
]


def formules(en):
    """App.Formulas en-US (après inc_a et inc_fiche) -> couche Hydrants."""
    assert 'HydNature(' not in en
    ic = _icones()
    a = '  {k: "flamme", d: "'
    assert en.count(a) == 1
    en = en.replace(a, ''.join(f'  {{k: "{k}", d: "{d}"}},\n' for k, d in ic.items()) + a)
    lignes = en.split('\n')
    i = [k for k, l in enumerate(lignes) if l.startswith('IncCharger(): Void = {')]
    assert len(i) == 1
    l = lignes[i[0]]
    # lecture : Helora - Hydrants en couche hyd
    d = l.index("IfError(ClearCollect(colIncSrc, 'Helora - Extincteurs')")
    f = l.index('Set(gIncT2, Now()); ', d)
    lit_ext = l[d:f].rstrip()
    assert lit_ext.endswith(';')
    lit_ext = lit_ext[:-1]
    lit_hyd = ("IfError(ClearCollect(colHydSrc, 'Helora - Hydrants'); If(CountRows(colHydSrc) >= ProjLimiteLignes, Set(gIncErreur, "
               '"La liste « Helora - Hydrants » a renvoyé " & CountRows(colHydSrc) & " lignes, la limite de lecture de l\'appli : la lecture est peut-être '
               'incomplète, aucun chiffre n\'est montré.")), Clear(colHydSrc); Set(gIncErreur, "La liste « Helora - Hydrants » n\'a pas pu être lue. Détail : " & '
               'FirstError.Message))')
    l = l[:d] + f'If({HYD}, {lit_hyd}, {lit_ext}); ' + l[f:]
    # préparation : colIncExt, même forme, depuis l'une ou l'autre liste
    import importlib
    ia = importlib.import_module('inc_a')
    a = f'ClearCollect(colIncExt, {ia.EXT}); '
    assert l.count(a) == 1
    l = l.replace(a, f'If({HYD}, ClearCollect(colIncExt, {HYDX}), ClearCollect(colIncExt, {ia.EXT})); ')
    # changement de couche : étage, local et fiche oubliés ; couche lue notée
    a = 'Set(gInc, Patch(gInc, {Etat: "lecture"})); '
    assert l.count(a) == 1
    l = l.replace(a, a + 'If(Coalesce(gIncCoucheLue, "ext") <> Coalesce(gIncCouche, "ext"), Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: "", Etage: "", '
                  'Local: 0, Fiche: 0}))); Set(gIncCoucheLue, Coalesce(gIncCouche, "ext")); ')
    for av, ap in (('Lignes: CountRows(colIncSrc)', 'Lignes: CountRows(colIncSrc) + CountRows(colHydSrc)'),
                   ('Trace("MIHA mesure : lecture des extincteurs", TraceSeverity.Information, gIncMs); Clear(colIncSrc)}',
                    'Trace("MIHA mesure : lecture des extincteurs", TraceSeverity.Information, gIncMs); Clear(colIncSrc); Clear(colHydSrc)}')):
        assert l.count(av) == 1, av
        l = l.replace(av, ap)
    lignes[i[0]] = hydify_ligne(l)[0]
    # une lecture par visite : relue aussi si la couche a changé
    j = [k for k, l in enumerate(lignes) if l.startswith('IncOuvrir(): Void = {')]
    assert len(j) == 1
    a = 'If(gInc.Etat <> "lu" || '
    assert lignes[j[0]].count(a) == 1
    lignes[j[0]] = lignes[j[0]].replace(a, 'If(gInc.Etat <> "lu" || Coalesce(gIncCoucheLue, "ext") <> Coalesce(gIncCouche, "ext") || ')
    # coupe : bulles et résumés du site
    k = [k for k, l in enumerate(lignes) if l.startswith('IncCoupe(pole: Text, site: Text): Void = {')]
    assert len(k) == 1
    lignes[k[0]], n = hydify_ligne(lignes[k[0]])
    assert n >= 3, n
    en = '\n'.join(lignes)
    return en.rstrip('\n') + '\n\n' + '\n'.join(FORMULES) + '\n'


# ------------------------------------------------------------------ Scr_HydAbords : hydrants extérieurs d'un site
P = 'hab'
EXT = 'Filter(colIncExt, Site = gNav.Site && Type = "Hydrant extérieur")'
SELA = 'LookUp(colIncExt, Id = gInc.Fiche && Type = "Hydrant extérieur")'
VSEL = f'(gInc.Fiche > 0 && !IsBlank({SELA}.Id))'


def abords():
    import hyd_fiche as HF
    LU, ERR = B.LU, B.ERR
    n = f'CountRows({EXT})'
    fait = (f'=If({LU}, "Hydrants extérieurs de " & gNav.Site & " : " & If({n} = 0, "aucune fiche", {B.pl(n, "fiche")}) & ", lus le " & {B.LECT}, '
            f'{ERR}, "Hydrants non lus", "Lecture des hydrants…")')
    tech = '=" · sans étage ni local, repérés par un emplacement écrit · plan des abords : pas encore à disposition"'
    tete = (B.bande(P, fait, tech, ERR)
            + B.titre(P, '="Abords de " & gNav.Site & " · hydrants extérieurs"',
                      f'=If({LU}, If({n} = 0, "aucune fiche : état inconnu", {B.pl(n, "fiche")} & With({{a: CountRows(Filter({EXT}, Nature <> "V"))}}, '
                      'If(a = 0, ", toutes Ok", ", dont " & a & " à vérifier"))), "")', '=IcoSvg("borne", gPal.HxEncre, false)'))
    cols = [(150, 'Code'), (300, 'Emplacement'), (120, 'Type de borne'), (100, 'Statut'), (126, 'Dernier contrôle')]
    xs = [12]
    for w, _ in cols[:-1]:
        xs.append(xs[-1] + w + 2)
    entete = [{f'{P}_lblCol{i}': lbl('=' + fx(t), 72 + x, 182, w, 22, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={LU}')} for i, ((w, t), x) in enumerate(zip(cols, xs))]
    sel = 'ThisItem.Id = gInc.Fiche'
    tpl = [
        {f'{P}_rectL': rect(0, 0, 820, 1, '=gPal.Trait')},
        {f'{P}_lblLCode': lbl('=Last(Split(ThisItem.Code, "/")).Value & If(ThisItem.Essai, " *", "")', xs[0], 0, cols[0][0], 36, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblLEmp': lbl('=Coalesce(ThisItem.Installation, "non renseigné")', xs[1], 0, cols[1][0], 36, 10, '=If(IsBlank(ThisItem.Installation), gPal.Encre2, gPal.Encre)', Wrap='=false')},
        {f'{P}_lblLType': lbl('=Coalesce(ThisItem.Borne, "non renseigné")', xs[2], 0, cols[2][0], 36, 10, '=If(IsBlank(ThisItem.Borne), gPal.Encre2, gPal.Encre)', Wrap='=false')},
        {f'{P}_imgLB': img('=' + B.badge('ThisItem.Nature', 'ThisItem.Motif'), xs[3], 7, f'Min({cols[3][0] + 20}, 37 + LargeurTexte(ThisItem.Motif, 10, ThisItem.Nature = "?"))', 22,
                           ImagePosition='=ImagePosition.Fit')},
        {f'{P}_lblLCtl': lbl('=Coalesce(ThisItem.Controle, "non renseigné")', xs[4] + 20, 0, cols[4][0], 36, 10, '=If(IsBlank(ThisItem.Controle), gPal.Encre2, gPal.Encre)', Wrap='=false')},
        {f'{P}_btnL': bouton(0, 0, 820, 36, '=Set(gInc, Patch(gInc, {Fiche: ThisItem.Id}))',
                             '=ThisItem.Code & ", " & ThisItem.Motif & ", emplacement " & Coalesce(ThisItem.Installation, "non renseigné") & ". Ouvrir la fiche"',
                             BorderThickness='=0')},
    ]
    liste = [
        B.B23.gal(f'{P}_galExt', f'=SortByColumns({EXT}, "Code")', 72, 206, 820, f'Min(434, {n} * 36)', 36, tpl, AccessibleLabel='="Hydrants extérieurs du site"',
                  Visible=f'={LU} && {n} > 0', ShowScrollbar='=true', TemplateFill=f'=If({sel}, gPal.Actif, gPal.Transparent)'),
        {f'{P}_lblVide': txt(f'="Aucun hydrant extérieur encodé pour " & gNav.Site & ". État inconnu : une liste vide ne veut pas dire qu\'il n\'y en a pas. '
                             'Un hydrant extérieur n\'a ni étage ni local : on le repère par un emplacement écrit, lisible sur place. '
                             'Plan des abords : pas encore à disposition."', 96, 222, 772, 90, 11, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top',
                             BorderColor='=gPal.Bouton', BorderThickness='=1', PaddingLeft='=16', PaddingTop='=14', PaddingRight='=16', Visible=f'={LU} && {n} = 0')},
    ]
    px, py, pw = 904, 140, 446
    kv = ('With({f: ' + SELA + '}, Table('
          '{K: "Emplacement", V: Coalesce(f.Installation, "non renseigné"), Gris: IsBlank(f.Installation)}, '
          '{K: "Type de borne", V: Coalesce(f.Borne, "non renseigné"), Gris: IsBlank(f.Borne)}, '
          '{K: "Diamètre", V: Coalesce(f.Souscat, "non renseigné"), Gris: IsBlank(f.Souscat)}, '
          '{K: "Statut encodé", V: Coalesce(f.Statut, "non renseigné"), Gris: IsBlank(f.Statut)}, '
          '{K: "Test HP", V: Coalesce(f.Etat, "non renseigné"), Gris: IsBlank(f.Etat)}, '
          '{K: "Accès, signalisation", V: Coalesce(f.Cartouche, "accès non renseigné") & " · " & Coalesce(f.Benor, "signalisation non renseignée"), '
          'Gris: IsBlank(f.Cartouche) && IsBlank(f.Benor)}, '
          '{K: "Dates", V: "dernier contrôle " & Coalesce(f.Controle, "non renseigné") & " · dernier test HP " & Coalesce(f.Peremption, "non renseigné"), '
          'Gris: IsBlank(f.Controle) && IsBlank(f.Peremption)}, '
          '{K: "Commentaire", V: Coalesce(f.Commentaire, "non renseigné"), Gris: IsBlank(f.Commentaire)}))')
    kv_tpl = [
        {f'{P}_rectKv': rect(0, 0, 414, 1, '=gPal.Trait')},
        {f'{P}_lblKvK': lbl('=ThisItem.K', 0, 0, 140, 34, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblKvV': lbl('=ThisItem.V', 144, 0, 268, 34, 10, '=If(ThisItem.Gris, gPal.Encre2, gPal.Encre)', VerticalAlign='=VerticalAlign.Middle')},
    ]
    vu = f'={LU} && {VSEL}'
    vsite = f'={LU} && !{VSEL}'
    pan = [
        {f'{P}_rectPan': rect(px, py, pw, 578, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        # site (aucun hydrant choisi)
        {f'{P}_imgSite': img('=IcoSvg("borne", gPal.HxEncre, false)', px + 16, py + 16, 40, 40, Fill='=gPal.Selection', PaddingTop='=4', PaddingBottom='=4',
                             PaddingLeft='=4', PaddingRight='=4', Visible=vsite)},
        {f'{P}_lblSiteT': lbl('=gNav.Site & " · abords"', px + 68, py + 14, 360, 26, 13, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false',
                              Visible=vsite)},
        {f'{P}_lblSiteS': txt('="Hydrants extérieurs du site, hors coupe"', px + 68, py + 40, 360, 20, 10, '=gPal.Encre2', Visible=vsite)},
        {f'{P}_lblAjT': txt('="Ajouter un hydrant extérieur"', px + 16, py + 84, 414, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading3',
                            Visible=f'{vsite} && gIncEcrit')},
        {f'{P}_lblAjS': txt('="Code proposé : " & HydCodeExt(gNav.Site) & ", numéro suivant du site. Emplacement, type de borne et statut sont obligatoires ; '
                            'rien n\'est choisi à votre place."', px + 16, py + 110, 414, 56, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                            Visible=f'{vsite} && gIncEcrit')},
        lien(f'{P}_lblAjout', '="Ajouter un hydrant extérieur"', px + 16, py + 172, 260, '=' + HF.OUVRIR_AJOUT_EXT,
             '="Ajouter un hydrant extérieur aux abords du site (code proposé, rien d\'autre n\'est choisi à votre place)"', f'{vsite} && gIncEcrit', prim=True),
        {f'{P}_lblDevT': txt('="Dévidoirs du site"', px + 16, py + 230, 414, 24, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading3', Visible=vsite)},
        {f'{P}_lblDevS': txt('="Ils sont à l\'intérieur, rangés par étage : " & With({d: CountRows(Filter(colIncExt, Site = gNav.Site && Type = "Dévidoir mural"))}, '
                             'If(d = 0, "aucune fiche.", ' + B.pl('d', 'fiche') + ' & " sur la coupe."))', px + 16, py + 256, 414, 40, 10, '=gPal.Encre2',
                             VerticalAlign='=VerticalAlign.Top', Visible=vsite)},
        lien(f'{P}_lblCoupe', '="Revenir à la coupe de " & gNav.Site', px + 16, py + 300, 260, '=Set(gMsg, ""); Navigate(Scr_IncCoupe, ScreenTransition.None)',
             '="Revenir à la coupe du site"', vsite),
        # fiche choisie
        {f'{P}_lblRet': lbl('="‹  Abords de " & gNav.Site', px + 16, py + 12, 414, 24, 10, '=gPal.AccentTexte', Wrap='=false', OnSelect='=Set(gInc, Patch(gInc, {Fiche: 0}))',
                            TabIndex='=0', HoverFill=B.SV, PressedFill=B.AP, Visible=vu, Tooltip='="Revenir aux abords du site"')},
        {f'{P}_imgFic': img('=IcoSvg("borne", gPal.HxEncre, false)', px + 16, py + 44, 40, 40, Fill='=gPal.Selection', PaddingTop='=4', PaddingBottom='=4',
                            PaddingLeft='=4', PaddingRight='=4', Visible=vu)},
        {f'{P}_lblFicT': lbl(f'=Last(Split({SELA}.Code, "/")).Value', px + 68, py + 40, f'LargeurTexte(Last(Split({SELA}.Code, "/")).Value, 13, true) + 8', 26, 13,
                             '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', PaddingRight='=0', Visible=vu)},
        {f'{P}_imgFicB': img('=' + B.badge(f'{SELA}.Nature', f'{SELA}.Motif'), f'{px + 84} + LargeurTexte(Last(Split({SELA}.Code, "/")).Value, 13, true)', py + 42,
                             f'37 + LargeurTexte({SELA}.Motif, 10, {SELA}.Nature = "?")', 22, ImagePosition='=ImagePosition.Fit', Visible=vu)},
        {f'{P}_lblFicS': txt(f'=With({{f: {SELA}}}, f.Code & " · créée le " & Text(f.Cree, "dd/mm/yyyy") & If(Text(f.Modifie, "dd/mm/yyyy") <> Text(f.Cree, "dd/mm/yyyy"), '
                             '", modifiée le " & Text(f.Modifie, "dd/mm/yyyy"), "") & If(f.Essai, " · fiche d\'essai", ""))', px + 68, py + 66, 362, 36, 10, '=gPal.Encre2',
                             VerticalAlign='=VerticalAlign.Top', Visible=vu)},
        B.B23.gal(f'{P}_galKv', '=' + kv, px + 16, py + 108, 414, 272, 34, kv_tpl, AccessibleLabel='="Fiche de l\'hydrant extérieur"', Visible=vu, ShowScrollbar='=false'),
        lien(f'{P}_lblModif', '="Modifier la fiche"', px + 16, py + 518, 150, f'=With({{f: {SELA}}}, ' + HF.OUVRIR_MODIF + ')',
             '="Modifier la fiche de cet hydrant (écran à part, relire avant d\'écrire)"', f'{vu} && gIncEcrit', prim=True),
        lien(f'{P}_lblSP', f'="Consulter dans SharePoint (hors MIHA)"', f'If(gIncEcrit, {px + 174}, {px + 16})', py + 518, 256, f'=Launch({SELA}.Lien)',
             '="Ouvrir la fiche dans SharePoint, dans un nouvel onglet"', vu),
    ]
    etat = [{f'{P}_lblEtat': lbl(f'=If({ERR}, "Hydrants non lus : la lecture de la liste a échoué. Un chiffre absent n\'est pas « aucune fiche ».  ·  Réessayer ›", '
                                 '"Lecture des hydrants…")', 72, 150, 1000, 40, 11, '=gPal.Encre', Visible=f'=!({LU})', Live='=Live.Polite', TabIndex='=0',
                                 HoverFill=B.SV, PressedFill=B.AP, OnSelect=f'=If({ERR}, Set(gCharge, "Lecture des hydrants…"); IncCharger(); Set(gCharge, ""))')}]
    corps = tete + entete + liste + pan + etat
    fil = [B.FIL_INC, ('"Hydrants"', '=Set(gIncCouche, "hyd"); Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           B.FIL_POLE, B.FIL_SITE, ('"Abords"', None)]
    prep = (f'Set(gIncCouche, "hyd"); {B.CHARGER}; If(gInc.Fiche > 0 && IsBlank({SELA}.Id), Set(gInc, Patch(gInc, {{Fiche: 0}})))')
    return B.ecran('Scr_HydAbords', P, corps, fil, f'Set(gCharge, "Lecture des hydrants…"); {prep}; Set(gCharge, "")', 'true')


def _fiche():
    import hyd_fiche
    return hyd_fiche.fiche()


ECRANS = {'Scr_HydAbords': abords, 'Scr_HydFiche': _fiche}
# écrans communs dont les textes passent en couche hyd
COMMUNS = ['Scr_Pole', 'Scr_Site', 'Scr_IncCoupe', 'Scr_IncEtage']


def ecrans_communs(app):
    """Après inc_a et inc_b : hydify des écrans communs. Renvoie {écran: nombre de littéraux changés}."""
    out = {}
    for nom in COMMUNS:
        p = os.path.join(app, 'screens', nom + '.yaml')
        t = open(p, encoding='utf-8').read()
        t2, n = hydify(t)
        open(p, 'w', encoding='utf-8').write(t2)
        out[nom] = n
    return out


if __name__ == '__main__':
    out = os.path.join(ICI, 'sortie')
    os.makedirs(out, exist_ok=True)
    for nom, f in ECRANS.items():
        y = E.bloc(f())
        open(os.path.join(out, nom + '.yaml'), 'w', encoding='utf-8').write(y)
        print(nom, y.count('Control:'), 'contrôles', len(y), 'caractères')
