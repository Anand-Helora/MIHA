"""MIHA, lot INC-1 (Sécurité incendie, couche Extincteurs), table A : App.Formulas, retouches de Scr_Pole et Scr_Site, écran Scr_IncCoupe.

Cahier : rounds/INC/CODE/SPEC_INC1.md (§3 contrat avec la table B, §4 partage, §5 règles). Cible : maquette/inc/project/P5_Coupe, P5_Pole,
P5_PoleNonLu, P5_Site, P5_SiteNonLu (captures rounds/INC/TR4/captures_P5/). Décisions : rounds/INC/TR4/DECISIONS_TR4.md (1 à 14),
rounds/DECISIONS.md M (lecture seule) et N (N.3 tailles, N.4 animation une fois).
Lecture seule : aucune écriture SharePoint (ni Patch d'une source, ni Remove, ni SubmitForm). Patch n'est employé que sur des
enregistrements en mémoire (gInc, gNav), comme dans le reste de l'appli.

Ce que le module expose (appelé par rounds/T25/CODE/t25_assemble.py, voir PATCH.md) :
  formules(en) -> en       App.Formulas en-US : MenuMetiers « incendie » prêt (icône flamme, Desc), emblème flamme, icône « flamme »
                           dans IcoTab, puis le bloc INC (TInc, IncCharger, IncSym, IncPicto, résumés…) ajouté à la fin ;
  pole(y) -> y             Scr_Pole : métier « incendie » (bande, fil, ligne d'état de chaque pôle, « 1 site sur 103 », non lus) ;
  site(y) -> y             Scr_Site : métier « incendie » (bande, fil, ligne d'état de chaque site, locaux, non lus, site -> Scr_IncCoupe) ;
  scr() -> yaml            écran Scr_IncCoupe (préfixe icp_) ;
  points(yaml) -> int      budget de l'écran par la règle mesurée dans Studio (1 par contrôle, 6 par galerie, x5 dans une galerie, x25 imbriquée).
Syntaxe en-US (tools/fx_fr.to_fr convertit App.Formulas pour Studio ; les écrans YAML restent en « , »).
Usage : python3 -B rounds/INC/CODE/A/inc_a.py  -> écrit rounds/INC/CODE/A/sortie/ et affiche les comptes."""
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]                       # .../miha (ou la copie /tmp/... quand t25_assemble travaille sur une copie)
_LIEN = Path('/home/claude') / 'norah'         # écrit ainsi pour échapper à la réécriture des chemins de copie_depot
if not _LIEN.exists() and not str(RACINE).startswith('/tmp/'):
    raise SystemExit("inc_a.py : /home/claude/norah absent ; les outils du dépôt l'emploient (tools/miha.py y crée v4/ à l'import). "
                     "Lancer dans une copie : python3 -B rounds/INC/CODE/A/essai_inc_a.py")
for _p in (RACINE / 'tools', RACINE / 'rounds/T13/C', RACINE / 'rounds/T23/B', RACINE / 'rounds/ENV/CODE'):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from miha import C, lbl, img, rect, statut  # noqa: E402
from fx_fr import to_fr  # noqa: E402
import t23_b as B23  # noqa: E402   (_prop, _insere_apres, gal, T20._tous, T20._voile, T20.insecables)
import env_tdb as E  # noqa: E402    (bloc : formules en |-)


def bouton(x, y, w, h, onselect, label, **kw):
    """Zone cliquable posée après son texte : survol et appui translucides (miha.SURVOL, miha.APPUI), comme l'Environnement."""
    kw.setdefault('HoverFill', miha.SURVOL)
    kw.setdefault('PressedFill', miha.APPUI)
    return miha.bouton(x, y, w, h, onselect, label, **kw)


def txt(fx, x, y, w, h, size=10, color='=gPal.Encre', weight=None, **kw):
    """Texte statique (non tabulable)."""
    return lbl(fx, x, y, w, h, size, color, weight, TabIndex='=-1', **kw)


ECRAN, P = 'Scr_IncCoupe', 'icp'
INC = 'gNav.Metier = "incendie"'
LU = 'gInc.Etat = "lu"'
NB = ' '

# ====================================================================== données de la maquette reprises telles quelles
# Glyphes ?, X, V (maquette/inc/gen_inc4.py l.47, trait 2,4 sur une grille 24 : gen_inc5.py ico())
SYM = {'V': 'M5.5 12.6l4.2 4.2L18.5 7.5', 'X': 'M7 7l10 10M17 7L7 17', '?': 'M8.8 8.4a3.3 3.3 0 0 1 6.4 1.1c0 2.3-3.2 2.6-3.2 4.9M12 18.4v.2'}
# Flamme de l'emblème du menu (maquette/inc/icones.py l.41, IconesInc « i_flamme ») : contour et flamme intérieure (accent)
FLAMME_D = ('M12 21.5c-3.9 0-6.8-2.7-6.8-6.4 0-2.6 1.3-4.4 2.7-6.1.3 1.5 1 2.6 2.1 3.2-.2-3.7 1.4-6.9 4.2-9.2.3 2.6 1.6 4.3 3 6 '
            '1.4 1.7 2.6 3.5 2.6 6.1 0 3.7-3 6.4-7.8 6.4z')
FLAMME_A = 'M12 21.5c-1.9 0-3.2-1.3-3.2-3 0-1.9 1.5-3 2.2-4.8 1 .8 1.6 1.6 1.8 2.6.5-.6.8-1.3.9-2.1 1.2 1 2.2 2.3 2.2 4.2 0 1.8-1.5 3.1-3.9 3.1z'
PICTOS = RACINE / 'maquette/inc/icones/PictosInc.fr.pfx'   # 4 icônes animées, une fois (anime.TOURS = 1, N.4)
# Fiche dans SharePoint (arbitrage 1 : adresse relevée par l'API REST, liste « Helora  Extincteurs » avec deux espaces ; aucune colonne
# « Lien vers l'élément » sur cette liste)
LIEN_FICHE = 'https://helorabe.sharepoint.com/sites/masterplan/Lists/Helora%20%20Extincteurs/DispForm.aspx?ID='

# ====================================================================== App.Formulas : lignes remplacées
MENU_AV = ('{Cle: "incendie", Titre: "Sécurité incendie", Ico: "extincteur", Desc: "Extincteurs ; plans d\'évacuation, hydrants et centraux '
           'à venir. En préparation.", Site: true, Pret: false, Groupe: 1, Ordre: 2}')
MENU_AP = ('{Cle: "incendie", Titre: "Sécurité incendie", Ico: "flamme", Desc: "Extincteurs, modification réservée. Plans d\'évacuation, '
           'hydrants et détection : lot suivant.", Site: true, Pret: true, Groupe: 1, Ordre: 2}')
EMB_AV = '{k: "incendie", d: "M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14", a: "M9 15h6"}'
EMB_AP = '{k: "incendie", d: "' + FLAMME_D + '", a: "' + FLAMME_A + '"}'
ICO_AV = '  {k: "extincteur", d: "M9 9a3 3 0 0 1 6 0v12H9zM12 6V4h4l2 3M10 4h2M9 13h6"},\n'
ICO_AP = ICO_AV + '  {k: "flamme", d: "' + FLAMME_D + '"},\n'


def pictos_en():
    """PictosInc (fichier .fr.pfx de la maquette) en en-US : les data URI sont des chaînes, seuls les séparateurs changent."""
    t = PICTOS.read_text(encoding='utf-8')
    rows = re.findall(r'\{c: "(\w+)"; Sombre: "([^"]*)"; Clair: "([^"]*)"\}', t)
    assert [r[0] for r in rows] == ['extincteur', 'plan', 'hydrant', 'detecteur'], [r[0] for r in rows]
    for _, s, c in rows:
        assert 'infinite' not in s and 'infinite' not in c
    return 'PictosInc = Table(\n  ' + ',\n  '.join(f'{{c: "{k}", Sombre: "{s}", Clair: "{c}"}}' for k, s, c in rows) + '\n);'


SYMD = 'Switch(k, ' + ', '.join(f'"{k}", "{d}"' for k, d in SYM.items()) + ', "")'
CAL = 'M4 6h16v14H4zM4 10h16M8 4v4M16 4v4'    # « calendrier » d'IcoTab (filtre des fiches modifiées)

# colonnes de « Helora - Extincteurs » par leur nom affiché (rounds/INC/CODE/COLONNES_EXTINCTEURS.md)
EXT = ('ForAll(colIncSrc As s, With({bu: LookUp(colIncBU, Id = s.BU.Id), p: Split(Coalesce(s.BU.Value, ""), "/"), st: Trim(s.Statut.Value), '
       "xp: Trim(s.'Expiré?'.Value), et: Trim(s.'Etat Physique'.Value), be: Trim(s.Benor.Value), ca: Trim(s.Cartouche.Value), cd: Trim(s.Title)}, "
       '{Id: s.ID, Code: cd, BuId: s.BU.Id, Bu: Coalesce(bu.Title, s.BU.Value), '
       'Site: Coalesce(bu.Site, First(p).Value), Bloc: Coalesce(bu.Bloc, If(CountRows(p) >= 3, Index(p, 2).Value, "")), '
       'Etage: Coalesce(bu.Etage, If(CountRows(p) >= 3, Index(p, 3).Value, "")), Local: s.Local, '
       "Type: s.'Type d''extincteur'.Value, Souscat: s.'Sous catégorie'.Value, Statut: st, Expire: xp, Etat: et, Benor: be, Cartouche: ca, Borne: \"\", "
       "Commentaire: s.Commentaire, Cree: s.'Créé', Modifie: s.'Modifié', Nature: IncNature(st), Motif: IncMotif(st, xp, et, be, ca), "
       'MotifEncode: Switch(st, "Disparu", "Disparu", "Ok", "Ok", "Nok", "Nok · " & IncMotif(st, xp, et, be, ca), "statut non renseigné"), '
       "Essai: cd in IncFichesEssai, Installation: s.'Date installation', Peremption: s.'Date de péremption', "
       "Controle: s.'Date dernier contrôle', Modif: ProjJourDe(s.'Modifié') > ProjJourDe(s.'Créé'), "
       f'Lien: "{LIEN_FICHE}" & s.ID}}))')
CPT = ('Tot: CountRows(g.L), Dis: CountIf(g.L, Nature = "?"), Expi: CountIf(g.L, Nature = "X" && Expire = "Oui"), '
       'Aut: CountIf(g.L, Nature = "X" && Expire <> "Oui"), Ok: CountIf(g.L, Nature = "V"), Sans: CountIf(g.L, Nature = ""), '
       'Modif: CountIf(g.L, Modif), Ess: CountIf(g.L, Essai), EssDis: CountIf(g.L, Essai && Nature = "?")')
ETAGES = f'ForAll(GroupBy(colIncExt, Site, Bloc, Etage, L) As g, {{Site: g.Site, Bloc: g.Bloc, Etage: g.Etage, {CPT}, Locaux: CountRows(Distinct(g.L, Local))}})'
SITES = (f'ForAll(GroupBy(colIncExt, Site, L) As g, {{Site: g.Site, {CPT}, EssExpi: CountIf(g.L, Essai && Nature = "X" && Expire = "Oui"), '
         'EssAut: CountIf(g.L, Essai && Nature = "X" && Expire <> "Oui"), EssOk: CountIf(g.L, Essai && Nature = "V"), EssModif: CountIf(g.L, Essai && Modif), '
         'Cree0: Min(g.L, Cree), Cree1: Max(g.L, Cree), Ctrl: CountIf(g.L, !Essai && !IsBlank(Trim(Controle)))})')
LOCX = 'ForAll(GroupBy(colIncBU, Site, L) As g, {Site: g.Site, N: Sum(g.L, N), K: CountIf(g.L, !IsBlank(N)), Calc: Max(g.L, Calc)})'
POLES = ('ForAll(Distinct(Filter(colSites, Statut.Value = "Actif"), Pôle.Value) As p, '
         'With({noms: Distinct(Filter(colSites, Statut.Value = "Actif" && Pôle.Value = p.Value), Nom)}, '
         'With({f: Filter(colIncSites, Site in noms.Value)}, {Pole: p.Value, NbSites: CountRows(noms), Avec: CountRows(Filter(f, Tot > 0)), '
         'Tot: Sum(f, Tot), Ess: Sum(f, Ess), EssDis: Sum(f, EssDis), Noms: Concat(Filter(f, Tot > 0), Site, ", ")})))')
# case de la coupe : une par bloc et par niveau entier ; le niveau intermédiaire « b » du même rang est compté dans la même case
CASE = ('With({c: v.Code, cb: v.Code & "b", nv: "|" & k.Niveaux & "|"}, '
        'With({e: LookUp(colIncEtages, Site = site && Bloc = k.Bloc && Etage = c), f: LookUp(colIncEtages, Site = site && Bloc = k.Bloc && Etage = cb), '
        'u: LookUp(colIncBU, Site = site && Bloc = k.Bloc && Etage = c), ub: LookUp(colIncBU, Site = site && Bloc = k.Bloc && Etage = cb), '
        'd: ("|" & c & "|") in nv, mi: ("|" & cb & "|") in nv}, '
        'With({nt: Coalesce(e.Tot, 0) + Coalesce(f.Tot, 0), nd: Coalesce(e.Dis, 0) + Coalesce(f.Dis, 0), nx: Coalesce(e.Expi, 0) + Coalesce(f.Expi, 0), '
        'na: Coalesce(e.Aut, 0) + Coalesce(f.Aut, 0), nk: Coalesce(e.Ok, 0) + Coalesce(f.Ok, 0), ns: Coalesce(e.Sans, 0) + Coalesce(f.Sans, 0), '
        'nm: Coalesce(e.Modif, 0) + Coalesce(f.Modif, 0), ne: Coalesce(e.Ess, 0) + Coalesce(f.Ess, 0), ned: Coalesce(e.EssDis, 0) + Coalesce(f.EssDis, 0), '
        'nl: Coalesce(e.Locaux, 0) + Coalesce(f.Locaux, 0), nn: If(IsBlank(u.N) && IsBlank(ub.N), Blank(), Coalesce(u.N, 0) + Coalesce(ub.N, 0)), '
        'lieu: site & "/" & k.Bloc & "/" & If(d, c, cb) & If(d && mi, " et " & cb, "")}, '
        '{Bloc: k.Bloc, Code: c, Etage: If(d, c, cb), Dans: d || mi, Tot: nt, Dis: nd, Expi: nx, Aut: na, Ok: nk, Sans: ns, Modif: nm, Ess: ne, '
        'Verif: nd + nx + na + ns, Locaux: nl, N: nn, Nat: If(nd > 0, "?", nx + na > 0, "X", ns > 0, "S", nk > 0, "V", ""), Lieu: lieu, '
        'Bulle: lieu & " (" & Lower(EtageHumain(If(d, c, cb))) & ") : " & If(nt = 0, "état inconnu, aucune fiche d\'extincteur · " & '
        'If(IsBlank(nn), "locaux non comptés", nn = 0, "aucun local existant compté", LocPluriel(nn, "local existant", "locaux existants")), '
        'LocPluriel(nt, "fiche", "fiches") & ", " & If(nd + nx + na + ns = 0, If(nt = 1, "Ok", "toutes Ok"), (nd + nx + na + ns) & " à vérifier : " & '
        'Concat(Filter(Table({t: If(nd > 0, LocPluriel(nd, "disparu", "disparus"), "")}, '
        '{t: If(nx + na > 0, (nx + na) & " en défaut" & If(nx > 0, ", dont " & LocPluriel(nx, "expiré", "expirés"), ""), "")}, '
        '{t: If(nk > 0, nk & " Ok", "")}, {t: If(ns > 0, LocPluriel(ns, "fiche sans statut", "fiches sans statut"), "")}), !IsBlank(t)), t, " · ")) & '
        'If(ne > 0, " · dont " & If(ned = ne, LocPluriel(ne, "disparu", "disparus"), LocPluriel(ne, "fiche", "fiches")) & " aux valeurs d\'essai", ""))})))')
SITE_REC = ('With({s: LookUp(colIncSites, Site = site), l: LookUp(colIncSiteLoc, Site = site), t: Sum(gIncCases, Tot)}, '
            '{Tot: Coalesce(s.Tot, 0), Dis: Coalesce(s.Dis, 0), Expi: Coalesce(s.Expi, 0), Aut: Coalesce(s.Aut, 0), Ok: Coalesce(s.Ok, 0), '
            'Sans: Coalesce(s.Sans, 0), Modif: Coalesce(s.Modif, 0), Ess: Coalesce(s.Ess, 0), EssDis: Coalesce(s.EssDis, 0), EssExpi: Coalesce(s.EssExpi, 0), '
            'EssAut: Coalesce(s.EssAut, 0), EssOk: Coalesce(s.EssOk, 0), EssModif: Coalesce(s.EssModif, 0), Cree0: s.Cree0, Cree1: s.Cree1, '
            'Ctrl: Coalesce(s.Ctrl, 0), Hors: Coalesce(s.Tot, 0) - t, Blocs: CountRows(gIncBlocs), BlocsAvec: CountRows(Filter(gIncBlocsT, Tot > 0)), '
            'EtDis: CountRows(Filter(gIncCases, Dis > 0)), Calc: l.Calc, N: l.N, K: Coalesce(l.K, 0), '
            'Essais: Concat(Filter(colIncExt, Site = site && Essai), "* " & Bloc & "/" & Etage & " : " & '
            'Switch(Nature, "?", "le disparu", "X", "la fiche en défaut", "V", "la fiche Ok", "la fiche") & " est la fiche aux valeurs d\'essai " & Code & ", comptée. ")})')

FORMULES = [
    '//=========== INC-1 A : Sécurité incendie, couche Extincteurs (lecture seule ; rounds/INC/CODE/SPEC_INC1.md, table A) ===========',
    '// gInc : état du module (contrat §3) ; colIncExt : une ligne par fiche de « Helora - Extincteurs », lue une fois par visite du module.',
    'TInc := Type({Etat: Text, Lu: DateTime, Filtre: Text, Bloc: Text, Etage: Text, Local: Number, Fiche: Number, Portee: Text, Page: Number});',
    'IncVide(): TInc = {Etat: "", Lu: Blank(), Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0, Portee: "etage", Page: 1};',
    '// Fiche aux valeurs d\'essai (« 123 », « 2028 », « 1950 », « test de commentaires » : rounds/INC/DONNEES.md l.27-28) : comptée, toujours nommée',
    'IncFichesEssai = ["CHJ/A/08/09/EXTIN03"];',
    'IncNature(statut: Text): Text = Switch(statut, "Disparu", "?", "Nok", "X", "Ok", "V", "");',
    '// Motif court (sans « Nok · ») : règle de la maquette (maquette/inc/gen_inc3.py motif, gen_inc5.py)',
    'IncMotif(statut: Text, expire: Text, etat: Text, benor: Text, cart: Text): Text = If(statut = "Disparu", "disparu", statut = "Ok", "Ok", '
    'statut <> "Nok", "statut non renseigné", expire = "Oui", "expiré" & If(etat = "Percuté", ", percuté", "") & If(etat = "Coup", ", coup", ""), '
    'With({inc: benor = "Inconnu" && cart = "Inconnu"}, With({m: Concat(Filter(Table({t: "Benor et cartouche inconnus", c: inc}, '
    '{t: "Benor illisible", c: benor = "Illisible"}, {t: "Benor inconnu", c: benor = "Inconnu" && !inc}, {t: "cartouche illisible", c: cart = "Illisible"}, '
    '{t: "cartouche inconnue", c: cart = "Inconnu" && !inc}, {t: "percuté", c: etat = "Percuté"}, {t: "coup", c: etat = "Coup"}), c), t, ", ")}, '
    'If(IsBlank(m), "aucun motif visible", m))));',
    f'IncSymD(k: Text): Text = {SYMD};',
    '// Glyphe ?, X, V seul (trait 2,4 sur 24), en data URI',
    'IncSym(k: Text, coul: Text, t: Number): Text = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & t & '
    '"\' height=\'" & t & "\' viewBox=\'0 0 24 24\' fill=\'none\' stroke=\'" & coul & "\' stroke-width=\'2.4\' stroke-linecap=\'round\' '
    'stroke-linejoin=\'round\'><path d=\'" & IncSymD(k) & "\'/></svg>");',
    '// Case w x h : fond, bord d\'épaisseur ep, glyphe de 16 px à gx du bord gauche, nombre n à sa droite si n > 0 (disparus),',
    '// astérisque d\'essai en haut à gauche',
    'IncBoite(k: Text, w: Number, h: Number, gx: Number, fond: Text, bord: Text, ep: Number, coul: Text, etoile: Boolean, n: Number): Text = '
    '"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & Nb(w) & "\' height=\'" & Nb(h) & '
    '"\' viewBox=\'0 0 " & Nb(w) & " " & Nb(h) & "\'><rect x=\'" & Nb(ep / 2) & "\' y=\'" & Nb(ep / 2) & "\' width=\'" & Nb(w - ep) & '
    '"\' height=\'" & Nb(h - ep) & "\' fill=\'" & fond & "\' stroke=\'" & bord & "\' stroke-width=\'" & Nb(ep) & "\'/>" & '
    'If(IsBlank(IncSymD(k)), "", "<g transform=\'translate(" & Nb(gx) & " " & Nb((h - 16) / 2) & ") scale(0.6667)\' fill=\'none\' stroke=\'" & coul & '
    '"\' stroke-width=\'2.4\' stroke-linecap=\'round\' stroke-linejoin=\'round\'><path d=\'" & IncSymD(k) & "\'/></g>") & '
    'If(n > 0, "<text x=\'" & Nb(gx + 17) & "\' y=\'" & Nb(h / 2 + 4.5) & "\' font-family=\'Segoe UI, sans-serif\' font-size=\'13\' font-weight=\'600\' '
    'fill=\'" & coul & "\'>" & n & "</text>", "") & '
    'If(etoile, "<path d=\'M5 2.5v4M3.2 3.5l3.6 2M6.8 3.5l-3.6 2\' stroke=\'" & coul & "\' stroke-width=\'1.2\' stroke-linecap=\'round\'/>", "") & "</svg>");',
    '// Fond d\'un filtre de la coupe (w x 30) : cadre, puis petite case ?, X, V (22 x 20) ou calendrier, à gauche',
    'IncPuce(k: Text, w: Number, fond: Text, bord: Text, cfond: Text, cbord: Text, coul: Text): Text = "data:image/svg+xml;utf8," & '
    'EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'" & Nb(w) & "\' height=\'30\' viewBox=\'0 0 " & Nb(w) & " 30\'><rect x=\'0.5\' '
    'y=\'0.5\' width=\'" & Nb(w - 1) & "\' height=\'29\' fill=\'" & fond & "\' stroke=\'" & bord & "\'/>" & If(k = "cal", '
    f'"<g transform=\'translate(8 7) scale(0.6667)\' fill=\'none\' stroke=\'" & coul & "\' stroke-width=\'1.8\' stroke-linecap=\'round\'><path d=\'{CAL}\'/></g>", '
    '"<rect x=\'8.5\' y=\'5.5\' width=\'21\' height=\'19\' fill=\'" & cfond & "\' stroke=\'" & cbord & "\'/><g transform=\'translate(11 7) scale(0.6667)\' '
    'fill=\'none\' stroke=\'" & coul & "\' stroke-width=\'2.4\' stroke-linecap=\'round\' stroke-linejoin=\'round\'><path d=\'" & IncSymD(k) & "\'/></g>") & "</svg>");',
    '// Quatre icônes animées de l\'accueil, tracées puis animées une seule fois (N.4) ; maquette/inc/icones/PictosInc.fr.pfx',
    pictos_en(),
    'IncPicto(cle: Text, sombre: Boolean): Text = With({p: LookUp(PictosInc, c = cle)}, If(sombre, p.Sombre, p.Clair));',
    'IncHeure(d: DateTime): Text = Text(d, "dd/mm/yyyy") & " à " & Substitute(Text(d, "hh:mm"), ":", " h ");',
    'IncLocauxTexte(site: Text): Text = If(gIncBuEtat <> "lu", "", With({l: LookUp(colIncSiteLoc, Site = site)}, If(Coalesce(l.K, 0) = 0, " · locaux non comptés", '
    'l.N = 0, " · aucun local", " · " & LocPluriel(l.N, "local", "locaux"))));',
    '// Lecture : « Helora - Extincteurs » seule (296 < 2 000 : liste entière) ; les Business Units (locaux comptés, totaux de la nuit) viennent de',
    '// colBU, lue à l\'ouverture de MIHA par la page de garde (même liste, même nuit) : relue ici seulement si colBU est vide (13/12, lenteur) ;',
    '// une panne n\'est jamais lue comme un fait (décision 4 de TR4) : Etat « erreur », collections vidées, aucun chiffre affiché.',
    '// colIncBU : une ligne par BU, locaux et totaux de la nuit (N, Calc = date des totaux, RF, PdO, PdR, RxO, RxR), état dans gIncBuEtat',
    '// (« lecture », « lu », « partiel », « erreur ») ; colIncSrc vidée à la fin (arbitrage 12) ; gIncMs : durées en ms (BU, Lecture, Calcul), trace « MIHA mesure ».',
    'IncCharger(): Void = {If(IsBlank(gInc.Filtre), Set(gInc, IncVide())); Set(gInc, Patch(gInc, {Etat: "lecture"})); Set(gIncErreur, ""); '
    'Set(gIncBuEtat, "lecture"); Set(gIncT0, Now()); '
    "IfError(If(IsEmpty(colBU), ClearCollect(colBU, Filter('Helora - Business Units', StartsWith(Title, \"\")))); "
    "ClearCollect(colIncBU, ForAll(colBU As b, {Id: b.ID, Title: Trim(b.Title), "
    "Pole: Trim(b.Pôle), Site: Trim(b.Site), Bloc: Trim(b.Bloc), Etage: Trim(b.Etage), N: b.'Locaux existants', Calc: b.'Totaux calculés le', "
    "RF: b.'Locaux RF', PdO: b.'Produits dangereux Oui', PdR: b.'Produits dangereux renseigné', RxO: b.'RX Oui', RxR: b.'RX renseigné'})); "
    'Set(gIncBuEtat, If(CountRows(colBU) >= ProjLimiteLignes, "partiel", "lu")), Clear(colIncBU); Set(gIncBuEtat, "erreur")); Set(gIncT1, Now()); '
    "IfError(ClearCollect(colIncSrc, 'Helora - Extincteurs'); If(CountRows(colIncSrc) >= ProjLimiteLignes, Set(gIncErreur, "
    '"La liste « Helora - Extincteurs » a renvoyé " & CountRows(colIncSrc) & " lignes, la limite de lecture de l\'appli : la lecture est peut-être '
    'incomplète, aucun chiffre n\'est montré.")), Clear(colIncSrc); Set(gIncErreur, "La liste « Helora - Extincteurs » n\'a pas pu être lue. Détail : " & '
    'FirstError.Message)); Set(gIncT2, Now()); '
    f'If(IsBlank(gIncErreur), IfError(ClearCollect(colIncExt, {EXT}); ClearCollect(colIncEtages, {ETAGES}); ClearCollect(colIncSites, {SITES}); '
    f'ClearCollect(colIncSiteLoc, {LOCX}); ClearCollect(colIncPoles, {POLES}); '
    'Set(gIncSyn, {SitesTot: Sum(colIncPoles, NbSites), SitesAvec: Sum(colIncPoles, Avec), Tot: CountRows(colIncExt), '
    'Hors: Max(0, CountRows(colIncExt) - Sum(colIncPoles, Tot)), Noms: Concat(Filter(colIncSites, Tot > 0), Site, ", ")}); '
    'Set(gInc, Patch(gInc, {Etat: "lu", Lu: Now()})), '
    'Set(gIncErreur, "Les fiches d\'extincteurs n\'ont pas pu être préparées. Détail : " & FirstError.Message))); '
    'If(!IsBlank(gIncErreur), Clear(colIncExt); Clear(colIncEtages); Clear(colIncSites); Clear(colIncSiteLoc); Clear(colIncPoles); '
    'Set(gInc, Patch(gInc, {Etat: "erreur"}))); '
    'Set(gIncMs, {BU: DateDiff(gIncT0, gIncT1, TimeUnit.Milliseconds), Lecture: DateDiff(gIncT1, gIncT2, TimeUnit.Milliseconds), '
    'Calcul: DateDiff(gIncT2, Now(), TimeUnit.Milliseconds), Lignes: CountRows(colIncSrc), Le: Now()}); '
    'Trace("MIHA mesure : lecture des extincteurs", TraceSeverity.Information, gIncMs); Clear(colIncSrc)};',
    '// Une lecture par visite du module : relue si elle n\'a pas réussi ou si elle a plus de LocRelireMinutes (règle T14 de l\'appli)',
    'IncOuvrir(): Void = {If(gInc.Etat <> "lu" || IsBlank(gInc.Lu) || DateDiff(gInc.Lu, Now(), TimeUnit.Minutes) >= LocRelireMinutes, IncCharger())};',
    '// Coupe d\'un site (écran Scr_IncCoupe) : blocs et étages de colBU (BlocsDe, GeoCoupe, comme les Locaux et l\'Environnement),',
    '// une case par bloc et par niveau entier, résumés lus dans colIncEtages ; calculée une fois par site, jamais par contrôle (leçon 7).',
    'IncCoupe(pole: Text, site: Text): Void = {Set(gIncBlocs, BlocsDe(pole, site)); Set(gIncGeo, GeoCoupe(gIncBlocs)); '
    'Set(gIncNiv, ForAll(Sequence(gIncGeo.H0 - gIncGeo.L0 + 1), {Code: CodeEtage(gIncGeo.H0 - Value + 1)})); '
    f'Set(gIncCases, Ungroup(Filter(ForAll(gIncNiv As v, {{L: ForAll(gIncBlocs As k, {CASE})}}), !IsEmpty(L)), L)); '
    'Set(gIncBlocsT, ForAll(gIncBlocs As k, With({m: Filter(gIncCases, Bloc = k.Bloc)}, {Bloc: k.Bloc, Tot: Sum(m, Tot), Verif: Sum(m, Verif)}))); '
    f'Set(gIncSite, {SITE_REC})}};',
]


def bloc_formules():
    return '\n'.join(FORMULES)


def formules(en):
    """App.Formulas en-US de l'appli -> avec MenuMetiers, emblème, icône et bloc INC. Les remplacements sont exacts (une occurrence)."""
    for av, ap in ((MENU_AV, MENU_AP), (EMB_AV, EMB_AP), (ICO_AV, ICO_AP)):
        assert en.count(av) == 1, (av[:60], en.count(av))
        en = en.replace(av, ap)
    assert 'TInc :=' not in en
    return en.rstrip('\n') + '\n\n' + bloc_formules() + '\n'


# ====================================================================== pièces communes : bande, couleurs des cases
CASE_COUL = {  # nature -> (fond, bord, glyphe) en jetons Hx de gPal (maquette : ChaudFond = ChaudTexte, SurChaud = SurAccent, Contour = Focus)
    '?': ('gPal.HxChaudTexte', 'gPal.HxFond', 'gPal.HxSurAccent'),
    'X': ('gPal.HxSelection', 'gPal.HxFocus', 'gPal.HxEncre'),
    'V': ('gPal.HxSelection', 'gPal.HxFocus', 'gPal.HxEncre2'),
    'S': ('gPal.HxSurface', 'gPal.HxTraitFort', 'gPal.HxEncre2'),
}


def coul(nat, i):
    return 'Switch(' + nat + ', ' + ', '.join(f'"{k}", {v[i]}' for k, v in CASE_COUL.items()) + ', gPal.HxTraitFort)'


def bande(p, a_lu, b_lu, b_err):
    """Bande sous l'en-tête (y 56 à 86, maquette P5) : état de la lecture des extincteurs, lecture seule. Texte gras + suite normale."""
    a = (f'If({LU}, {a_lu}, gInc.Etat = "erreur", "Extincteurs non lus", "Extincteurs : lecture en cours")')
    b = f'If({LU}, {b_lu}, gInc.Etat = "erreur", {b_err}, "")'
    return [
        {f'{p}_rectBande': rect(56, 56, 1310, 30, '=gPal.Surface')},
        {f'{p}_rectBandeBord': rect(56, 85, 1310, 1, '=gPal.Trait')},
        {f'{p}_imgBande': img(f'=IcoSvg(If(gInc.Etat = "erreur", "alerte", "journal"), gPal.HxEncre2, false)', 72, 63, 16, 16)},
        {f'{p}_lblBandeA': txt(f'={a}', 94, 56, f'Min(760, LargeurTexte({a}, 9, true) + 6)', 30, 9, '=gPal.Encre', '=FontWeight.Semibold',
                               Wrap='=false', PaddingRight='=0', Live='=Live.Polite')},
        {f'{p}_lblBandeB': txt(f'={b}', f'{p}_lblBandeA.X + {p}_lblBandeA.Width', 56, f'990 - {p}_lblBandeA.Width', 30, 9, '=gPal.Encre2',
                               Wrap='=false', PaddingRight='=0')},
        {f'{p}_imgLecture': img('=Ico2C("cadenas", gPal.HxEncre2, gPal.HxEncre2)', 1086, 63, 16, 16)},
        {f'{p}_lblLecture': txt('="" & If(gIncEcrit, "Compte désigné : modification et ajout", "Lecture seule : modification réservée")', 1106, 56, 244, 30, 9, '=gPal.Encre', Wrap='=false',
                                Align='=Align.Right', PaddingRight='=0')},
    ]


def emis(items, ind=6):
    """Contrôles -> lignes YAML (pour l'insertion dans un écran existant)."""
    out = []
    for c in items:
        (n, s), = c.items()
        out += B23.emit_ctrl(n, s, ind)
    return out


# ====================================================================== Scr_Pole
POLE_INC = 'LookUp(colIncPoles, Pole = ThisItem.Title)'
# ligne d'état d'un pôle, en UNE étiquette (collage du 13/12 : trois morceaux placés par LargeurTexte se décalaient et se chevauchaient) ;
# décision 3 : « État inconnu · aucune fiche lue » en Encre semi-gras, sans orange ni ? ; ligne d'un pôle avec fiches en poids normal
POLE_L = (f'With({{p: {POLE_INC}}}, If(gInc.Etat = "erreur", "extincteurs non lus", !({LU}), "lecture des extincteurs…", Coalesce(p.Tot, 0) = 0, '
          '"État inconnu · aucune fiche lue", LocPluriel(p.Tot, "fiche d\'extincteur", "fiches d\'extincteurs") & ", " & '
          'If(p.Avec = 1, If(p.Tot = 1, "à ", "toutes à "), "à ") & p.Noms & If(p.NbSites > p.Avec, " · État inconnu sur " & '
          'LocPluriel(p.NbSites - p.Avec, "site", "sites"), "")))')
POLE_GRAS = f'{LU} && Coalesce({POLE_INC}.Tot, 0) = 0' 

def pole(y):
    """Scr_Pole (choix du pôle) pour le métier « incendie ». Rien ne change pour les autres métiers (chaque ajout est Visible en incendie
    seulement, chaque propriété modifiée garde sa valeur hors incendie)."""
    pr = B23._prop
    ancien_vis = '=If(IsBlank(gPal.Fond), Set(gSombre, true); Set(gPal, PalSombre); If(IsBlank(gNav.Metier), Set(gNav, NavVide()))); Set(gRail, false)'
    assert y.count('      OnVisible: ' + ancien_vis + '\n') == 1
    y = y.replace('      OnVisible: ' + ancien_vis + '\n', '      OnVisible: |-\n        ' + ancien_vis +
                  f'; If({INC}, Set(gCharge, "Lecture des extincteurs…"); IncOuvrir(); Set(gCharge, ""))\n')
    # titre et sous-titre descendent sous la bande (la liste reste à y 160)
    y = pr(y, 'pol_lblTitre', 'Y', f'=If({INC}, 90, 76)')
    y = pr(y, 'pol_lblSous', 'Y', f'=If({INC}, 128, 114)')
    # audit INC-1 (13/12) : le volet de droite aussi (titre du métier sous la bande en incendie, vu en aperçu)
    y = pr(y, 'pol_lblMetier', 'Y', f'=If({INC}, 100, 78)')
    y = pr(y, 'pol_lblMetierDesc', 'Y', f'=If({INC}, 132, 110)')
    # ligne 1 : « 8 sites · tous avec blocs encodés » sur une seule ligne ; ligne 2 : état des extincteurs
    sites = 'ThisItem.NbSites & " site" & If(ThisItem.NbSites > 1, "s", "")'
    avec = ('If(ThisItem.NbAvec = 0, "aucun bloc encodé : pas de coupe", ThisItem.NbAvec = ThisItem.NbSites, "tous avec blocs encodés", '
            'ThisItem.NbAvec & " avec blocs encodés")')
    assert y.count('=' + avec) == 1
    y = y.replace('=' + avec, f'=If({INC}, "· ", "") & ' + avec)
    y = pr(y, 'pol_lblAvec', 'X', f'=If({INC}, 416 + LargeurTexte({sites}, 11, false) + 6, 416)')
    y = pr(y, 'pol_lblAvec', 'Y', f'=If({INC}, 15, 38)')
    lignes = [
        {'pol_lblInc': txt(f'={POLE_L}', 416, 38, 460, 20, 10, f'=If({LU}, gPal.Encre, gPal.Encre2)',
                           f'=If({POLE_GRAS}, FontWeight.Semibold, FontWeight.Normal)', Wrap='=false', PaddingRight='=0', Visible=f'={INC}')},
    ]
    y = B23._insere_apres(y, 'pol_imgChevron', lignes)
    lab = ('=ThisItem.Description & ", " & NomPole(ThisItem.Title) & ", " & ThisItem.NbSites & " sites, " & ThisItem.NbAvec & " avec blocs encodés"')
    assert y.count(lab) == 1
    y = y.replace(lab, lab + f' & If({INC}, " : " & pol_lblInc.Text, "")')
    # fil d'Ariane : « Sécurité incendie » (lien vers l'accueil du module) ⟞ « Extincteurs » (écran actuel)
    y = pr(y, 'pol_lblFil0', 'Color', f'=If({INC}, gPal.SurMarque, gPal.Blanc)')
    y = pr(y, 'pol_lblFil0', 'FontWeight', f'=If({INC}, FontWeight.Normal, FontWeight.Semibold)')
    fil = [
        {'pol_btnFilInc': bouton('pol_lblFil0.X - 4', 10, 'pol_lblFil0.Width + 8', 36, '=Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None)',
                                 '="Revenir à : Sécurité incendie"', HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui',
                                 FocusedBorderColor='=gPal.Blanc', Visible=f'={INC}')},
        {'pol_imgCoteInc': img('=CoteImg', 'pol_lblFil0.X + pol_lblFil0.Width + 2', 23, 22, 10, Visible=f'={INC}')},
        {'pol_lblFilInc': txt('="Extincteurs"', 'pol_imgCoteInc.X + 30', 0, 'LargeurTexte("Extincteurs", 11, true) + 8', 56, 11, '=gPal.Blanc',
                              '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', Visible=f'={INC}')},
    ]
    y = B23._insere_apres(y, 'pol_lblFil0', fil)
    # bande, « 1 site sur 103 », non lus et Réessayer ; panneau de droite : couche Extincteurs, changer de couche
    a_lu = '"Extincteurs : lus le " & IncHeure(gInc.Lu)'
    corps = bande('pol', a_lu, '" · pôles et sites lus à l\'ouverture de MIHA"',
                  '" · la lecture de la liste a échoué · pôles et sites lus à l\'ouverture de MIHA"')
    haut = ('If(gInc.Etat = "erreur", "Un pôle sans chiffre n\'est pas un pôle sans fiche.", !(' + LU + '), "", '
            'gIncSyn.SitesAvec = 0, "Aucun site n\'a de fiche d\'extincteur", '
            '"Fiches d\'extincteurs : " & gIncSyn.SitesAvec & " site" & If(gIncSyn.SitesAvec > 1, "s", "") & " sur " & gIncSyn.SitesTot & '
            'If(gIncSyn.SitesAvec < gIncSyn.SitesTot, " ; ailleurs, l\'état est inconnu", "") & '
            'If(gIncSyn.Hors > 0, " · " & LocPluriel(gIncSyn.Hors, "fiche", "fiches") & " hors des sites actifs", ""))')
    reess = '=Set(gCharge, "Lecture des extincteurs…"); IncCharger(); Set(gCharge, "")'
    desc = ('If(gInc.Etat = "erreur", "Les fiches d\'extincteurs, par pôle puis par site, sur la coupe des bâtiments. La liste n\'est pas lue : MIHA ne '
            'montre aucun chiffre tant qu\'elle ne l\'est pas.", !(' + LU + '), "Les fiches d\'extincteurs, par pôle puis par site, sur la coupe des '
            'bâtiments.", "Les fiches d\'extincteurs, par pôle puis par site, sur la coupe des bâtiments. " & If(IsBlank(gIncSyn.Noms), '
            '"Aucun site n\'a de fiche : l\'état est inconnu partout.", If(gIncSyn.SitesAvec = 1, "Seul " & gIncSyn.Noms & " a des fiches", '
            '"Fiches à " & gIncSyn.Noms) & If(gIncSyn.SitesAvec < gIncSyn.SitesTot, " ; ailleurs, l\'état est inconnu : aucune fiche n\'est encodée.", ".")))')
    corps += [
        {'pol_imgIncHaut': img('=IcoSvg("extincteur", gPal.HxEncre2, false)', 604, 100, 16, 16, Visible=f'={INC} && {LU}')},
        {'pol_lblIncHaut': txt(f'={haut}', 624, 92, f'If(gInc.Etat = "erreur", 262, 386)', 32, 10, '=gPal.Encre', Align='=Align.Right',
                               Wrap='=false', PaddingRight='=0', Visible=f'={INC}')},
        {'pol_lblIncReessayer': lbl('="Réessayer"', 890, 92, 120, 34, 11, '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center',
                                    Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', OnSelect=reess, TabIndex='=0',
                                    FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',
                                    Visible=f'={INC} && gInc.Etat = "erreur"')},
        {'pol_imgIncCouche': img('=IncPicto("extincteur", gSombre)', 1062, 208, 48, 48, Visible=f'={INC}')},
        {'pol_lblIncCouche': txt('="Extincteurs"', 1122, 218, 220, 28, 11, '=gPal.Encre', '=FontWeight.Semibold', Visible=f'={INC}')},
        {'pol_lblIncCoucheDesc': txt(f'={desc}', 1062, 268, 284, 92, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'={INC}')},
        {'pol_lblIncLecture': txt('="" & If(gIncEcrit, "Compte désigné : modification et ajout", "Lecture seule : modification réservée")', 1062, 364, 284, 22, 10, '=gPal.Encre2', Visible=f'={INC}')},
        {'pol_lblIncCouches': lbl('="‹  Changer de couche"', 1062, 620, 200, 30, 11, '=gPal.AccentTexte', Underline='=false',
                                  OnSelect='=Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None)', TabIndex='=0',
                                  HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Visible=f'={INC}')},
    ]
    vis = '=' + INC
    for c in corps[:7]:
        (n, s), = c.items()
        s['Properties']['Visible'] = vis
    y = B23._insere_apres(y, 'pol_lblMetierDesc', corps)
    # « Aller à » et résultats de l'index : en métier incendie, cibles du module (arbitrage 6)
    y = aller_inc(y, 'pol')
    return y


# « Aller à » en métier incendie (arbitrage 6) : mêmes cibles que inc_b.ALLER_INC (site -> Scr_IncCoupe, étage ou local -> Scr_IncEtage avec
# gInc.Bloc, Etage, Local), et remise à zéro avant un autre site (Bloc "", Etage "", Local 0, Fiche 0). Rangé avant la branche des Locaux.
INC_ALLER = (f'{INC} && IsBlank(c.Bloc), Set(gInc, Patch(gInc, {{Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0}})); Set(gMsg, ""); '
             'Navigate(Scr_IncCoupe, ScreenTransition.None), '
             f'{INC}, Set(gInc, Patch(gInc, {{Filtre: "tout", Bloc: c.Bloc, Etage: c.Etage, Local: If(IsBlank(c.Local), 0, IfError(Value(c.Local, "en-US"), 0)), Fiche: 0}})); '
             'Set(gMsg, ""); Navigate(Scr_IncEtage, ScreenTransition.None), ')


def inc_res(p, rr='rr'):
    """Résultat de l'index (service ou nom de local) en métier incendie : l'étage incendie, ou la coupe si le résultat n'a pas de bloc."""
    return (f'With({{{rr}: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site && Statut.Value = "Actif")}}, Set(gMsg, ""); Clear(colRech); Reset({p}_txtAller); '
            f'Set(gNav, Patch(gNav, {{Pole: sx.Pôle.Value, Site: {rr}.Site, SiteId: sx.ID, Bloc: {rr}.Bloc, Etage: {rr}.Etage, Local: ""}})); '
            f'If(IsBlank({rr}.Bloc), Set(gInc, Patch(gInc, {{Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0}})); Navigate(Scr_IncCoupe, ScreenTransition.None), '
            f'Set(gInc, Patch(gInc, {{Bloc: {rr}.Bloc, Etage: {rr}.Etage, Local: 0, Fiche: 0}})); Navigate(Scr_IncEtage, ScreenTransition.None)))')


def aller_inc(y, p):
    """Scr_Pole, Scr_Site : la recherche de l'en-tête (champ « Aller à » et liste des résultats de l'index) reste dans le module en métier
    incendie. Les branches existantes (Environnement, Locaux) sont gardées telles quelles, après celle de l'incendie."""
    fin = ALLER_FIN[3:]
    assert y.count(fin) == 1, (p, y.count(fin))
    y = y.replace(fin, INC_ALLER + fin)
    L = y.split('\n')
    d, f, ind = B23._bloc(L, f'{p}_btnRes')
    k = [i for i in range(d, f) if L[i].strip() == 'OnSelect: |-']
    assert len(k) == 1, p
    v = L[k[0] + 1].strip()
    assert v.startswith('=If(gNav.Metier = "environnement", ') and 'Navigate(Scr_Etage' in v, (p, v[:80])
    L[k[0] + 1] = L[k[0] + 1].replace(v, f'=If({INC}, {inc_res(p)}, {v[1:]})')
    return '\n'.join(L)


# ====================================================================== Scr_Site
SITE_INC = 'LookUp(colIncSites, Site = ThisItem.Nom)'
PARTAGE = 'CountIf(locSites, Nom = ThisItem.Nom) > 1'
SITE_AVEC = f'({LU} && Coalesce({SITE_INC}.Tot, 0) > 0)'


def garde(y):
    """Scr_Garde (audit INC-1, 13/12) : le métier « incendie » ouvre Scr_IncAccueil (demande d'Anand : un clic sur l'icône du menu montre
    les 4 icônes animées ; arbitrage 7), au clic comme à la fin du chargement. Rien ne change pour les autres métiers."""
    pole = 'Navigate(Scr_Pole, ScreenTransition.Fade)'
    inc = 'Navigate(Scr_IncAccueil, ScreenTransition.Fade)'
    av = f'If(gGardeProjets, Navigate(Scr_Projets, ScreenTransition.Fade), {pole})'
    ap = f'If(gGardeProjets, Navigate(Scr_Projets, ScreenTransition.Fade), gNav.Metier = "incendie", {inc}, {pole})'
    assert y.count(av) >= 2, y.count(av)   # OnVisible, « Réessayer », minuterie : toutes les fins de chargement
    y = y.replace(av, ap)
    bouton = 'Set(gNav, Patch(gNav, {Metier: "incendie"})); If((If(gC1, 1, 0) + If(gC2, 1, 0) + If(gC3, 1, 0)) = 3, Set(gGardeAuto, true); '
    assert y.count(bouton + pole + ')') == 1
    return y.replace(bouton + pole + ')', bouton + inc + ')')


def site(y):
    """Scr_Site (choix du site) pour le métier « incendie » ; inchangé pour les autres métiers."""
    pr = B23._prop
    ancien = 'UpdateContext({locNAvec: CountRows(Filter(locSites, CountRows(Blocs) > 0)), locNSans: CountRows(Filter(locSites, CountRows(Blocs) = 0))})'
    assert y.count(ancien) == 1
    y = y.replace(ancien, ancien + f'; If({INC}, Set(gCharge, "Lecture des extincteurs…"); IncOuvrir(); Set(gCharge, ""))')
    y = pr(y, 'sit_lblTitre', 'Y', f'=If({INC}, 90, 76)')
    y = pr(y, 'sit_lblSous', 'Y', f'=If({INC}, 128, 114)')
    sous0 = ('If(locNAvec = 0, "Aucun site de ce pôle n\'a de bloc dans les Business Units : pas de coupe. Un site ouvre sa carte d\'identité.", '
             '"Choisissez un site : sa coupe s\'ouvre avec les informations du métier.")')
    assert y.count('=' + sous0) == 1
    p = 'LookUp(colIncPoles, Pole = gNav.Pole)'
    sous = (f'If({INC}, With({{p: {p}, n: CountRows(locSites)}}, LocPluriel(n, "site", "sites") & " · " & If(gInc.Etat = "erreur", '
            '"extincteurs non lus : aucun chiffre d\'extincteur", !(' + LU + '), "lecture des extincteurs…", Coalesce(p.Tot, 0) = 0, '
            '"aucune fiche d\'extincteur lue : l\'état est inconnu sur " & If(n = 1, "ce site", "les " & n & " sites"), "fiches d\'extincteurs à " & p.Noms & '
            'If(p.Avec = 1, " seulement", "") & If(p.Ess > 0, ", dont " & If(p.EssDis = p.Ess, LocPluriel(p.Ess, "disparu", "disparus"), '
            'LocPluriel(p.Ess, "fiche", "fiches")) & " aux valeurs d\'essai", "") & If(n > p.Avec, If(n - p.Avec = 1, " ; sur l\'autre site, l\'état est inconnu", '
            '" ; sur les " & (n - p.Avec) & " autres sites, l\'état est inconnu"), ""))), ' + sous0 + ')')
    y = y.replace('=' + sous0, '=' + sous)
    # tuile : locaux comptés sur la ligne de l'étendue ; ligne d'état (?, X, V et nombres, ou « État inconnu · aucune fiche lue » en UNE
    # étiquette, comme la ligne des pôles : deux étiquettes placées par LargeurTexte se décalent, collage du 13/12)
    y = pr(y, 'sit_lblL2', 'Text', f'=If({INC}, CoupeTexte(EtenduTexte(ThisItem.Blocs) & IncLocauxTexte(ThisItem.Nom), 11, Parent.TemplateWidth - 48), '
                                    'EtenduTexte(ThisItem.Blocs))')
    bas0 = f'If({PARTAGE}, "Code " & ThisItem.Nom & " commun à " & CountIf(locSites, Nom = ThisItem.Nom) & " sites", "Ouvrir la coupe")'
    assert y.count('=' + bas0) == 1
    bas = (f'If({PARTAGE}, "Code " & ThisItem.Nom & " commun à " & CountIf(locSites, Nom = ThisItem.Nom) & " sites", !({INC}), "Ouvrir la coupe", '
           f'gInc.Etat = "erreur", "extincteurs non lus", !({LU}), "lecture des extincteurs…", {SITE_AVEC}, "", "État inconnu · aucune fiche lue")')
    y = y.replace('=' + bas0, '=' + bas)
    coul0 = f'=If({PARTAGE}, gPal.Alerte, gPal.AccentTexte)'
    y = pr(y, 'sit_lblBas', 'Color', f'=If({PARTAGE}, gPal.Alerte, !({INC}), gPal.AccentTexte, {LU}, gPal.Encre, gPal.Encre2)')
    y = pr(y, 'sit_lblBas', 'FontWeight', f'=If({INC} && {LU} && !({PARTAGE}), FontWeight.Semibold, FontWeight.Normal)')
    del coul0
    s = SITE_INC
    cases = ('IncBoite("?", 22, 20, 3, gPal.HxChaudTexte, gPal.HxFond, 1, gPal.HxSurAccent, false, 0)', 'IncBoite("X", 22, 20, 3, gPal.HxSelection, gPal.HxFocus, 1, gPal.HxEncre, false, 0)',
             'IncBoite("V", 22, 20, 3, gPal.HxSelection, gPal.HxFocus, 1, gPal.HxEncre2, false, 0)')
    vis = f'={INC} && {SITE_AVEC} && !({PARTAGE})'
    tuile = [
        {'sit_imgIncDis': img(f'={cases[0]}', 16, 223, 22, 20, Visible=f'{vis} && {s}.Dis > 0')},
        {'sit_lblIncDis': txt(f'={s}.Dis', 44, 222, 40, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Visible=f'{vis} && {s}.Dis > 0')},
        {'sit_imgIncNok': img(f'={cases[1]}', 88, 223, 22, 20, Visible=f'{vis} && {s}.Expi + {s}.Aut > 0')},
        {'sit_lblIncNok': txt(f'={s}.Expi + {s}.Aut', 116, 222, 40, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                              Visible=f'{vis} && {s}.Expi + {s}.Aut > 0')},
        {'sit_imgIncOk': img(f'={cases[2]}', 160, 223, 22, 20, Visible=f'{vis} && {s}.Ok > 0')},
        {'sit_lblIncOk': txt(f'=If({s}.Ok > 0, {s}.Ok & "   ", "") & "sur " & {s}.Tot', 188, 222, 110, 22, 10, '=gPal.Encre', Wrap='=false', Visible=f'{vis}')},
    ]
    y = B23._insere_apres(y, 'sit_lblBas', tuile)
    clic0 = ('Set(gMsg, ""); If(gNav.Metier = "environnement", Set(gEnvSite, ThisItem.Nom); Set(gEnvFiltre, "tout"); '
             'Navigate(Scr_EnvCoupe, ScreenTransition.None), Navigate(Scr_Coupe, ScreenTransition.None))')
    assert y.count(clic0) == 1, y.count(clic0)
    y = y.replace(clic0, 'Set(gMsg, ""); If(gNav.Metier = "environnement", Set(gEnvSite, ThisItem.Nom); Set(gEnvFiltre, "tout"); '
                  'Navigate(Scr_EnvCoupe, ScreenTransition.None), ' + INC + ', Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0})); '
                  'Navigate(Scr_IncCoupe, ScreenTransition.None), Navigate(Scr_Coupe, ScreenTransition.None))')
    lab0 = ('=NomCourt(ThisItem.\'nom complèt\') & If(IsBlank(Trim(ThisItem.ville)), "", ", " & Trim(ThisItem.ville)) & ", " & EtenduTexte(ThisItem.Blocs) & '
            '". Ouvrir la coupe"')
    assert y.count(lab0) == 1
    etat = (f'If({SITE_AVEC}, With({{s: {s}}}, LocPluriel(s.Tot, "fiche", "fiches") & " : " & Concat(Filter(Table({{t: If(s.Dis > 0, '
            'LocPluriel(s.Dis, "disparu", "disparus"), "")}, {t: If(s.Expi + s.Aut > 0, (s.Expi + s.Aut) & " en défaut", "")}, '
            '{t: If(s.Ok > 0, s.Ok & " Ok", "")}), !IsBlank(t)), t, ", ")), '
            f'gInc.Etat = "erreur", "extincteurs non lus", !({LU}), "lecture des extincteurs", "état inconnu, aucune fiche lue")')
    y = y.replace(lab0, lab0[:-len('". Ouvrir la coupe"')] + f'If({INC}, IncLocauxTexte(ThisItem.Nom) & " : " & {etat} & ". Ouvrir la coupe des extincteurs", '
                  '". Ouvrir la coupe")')
    # fil : « Sécurité incendie » ⟞ « Extincteurs » ⟞ pôle
    y = pr(y, 'sit_btnFil0', 'OnSelect', f'=If({INC}, Navigate(Scr_IncAccueil, ScreenTransition.None), Navigate(Scr_Pole, ScreenTransition.None))')
    y = pr(y, 'sit_imgCote1', 'X', f'=If({INC}, sit_lblFilInc.X + sit_lblFilInc.Width + 2, sit_lblFil0.X + sit_lblFil0.Width + 2)')
    fil = [
        {'sit_imgCoteInc': img('=CoteImg', 'sit_lblFil0.X + sit_lblFil0.Width + 2', 23, 22, 10, Visible=f'={INC}')},
        {'sit_lblFilInc': txt('="Extincteurs"', 'sit_imgCoteInc.X + 30', 0, 'LargeurTexte("Extincteurs", 11, false) + 8', 56, 11, '=gPal.SurMarque',
                              Wrap='=false', PaddingRight='=0', Visible=f'={INC}')},
        {'sit_btnFilInc': bouton('sit_lblFilInc.X - 4', 10, 'sit_lblFilInc.Width + 8', 36, '=Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)',
                                 '="Revenir à : Extincteurs"', HoverFill='=gPal.MarqueSurvol', PressedFill='=gPal.MarqueAppui',
                                 FocusedBorderColor='=gPal.Blanc', Visible=f'={INC}')},
    ]
    y = B23._insere_apres(y, 'sit_btnFil0', fil)
    a_lu = ('"Extincteurs : " & With({l: First(Sort(colIncSites, Cree0))}, If(IsBlank(l.Site), "aucune fiche", "fiches créées " & '
            'If(ProjJourDe(Min(colIncSites, Cree0)) = ProjJourDe(Max(colIncSites, Cree1)), "le " & Text(Min(colIncSites, Cree0), "dd/mm/yyyy"), '
            '"du " & Text(Min(colIncSites, Cree0), "dd/mm/yyyy") & " au " & Text(Max(colIncSites, Cree1), "dd/mm/yyyy")) & ", " & '
            'If(Sum(colIncSites, Ctrl) = 0, "date de la visite non encodée", "date de contrôle encodée sur " & LocPluriel(Sum(colIncSites, Ctrl), "fiche", "fiches"))))')
    b_lu = ('" · lus le " & IncHeure(gInc.Lu) & " · " & If(gIncBuEtat <> "lu", "locaux non lus", With({c: Max(Filter(colIncSiteLoc, Site in locSites.Nom), Calc)}, '
            'If(IsBlank(c), "locaux non comptés", "locaux comptés le " & IncHeure(c))))')
    corps = bande('sit', a_lu, b_lu, '" · la lecture de la liste a échoué · sites lus à l\'ouverture"')
    corps += [
        {'sit_lblIncHaut': txt('="Un site sans chiffre n\'est pas un site sans fiche."', 760, 92, 440, 34, 10, '=gPal.Encre', Align='=Align.Right',
                               Wrap='=false', Visible=f'={INC} && gInc.Etat = "erreur"')},
        {'sit_lblIncReessayer': lbl('="Réessayer"', 1210, 92, 120, 34, 11, '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center',
                                    Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent',
                                    OnSelect='=Set(gCharge, "Lecture des extincteurs…"); IncCharger(); Set(gCharge, "")', TabIndex='=0',
                                    FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)', Visible=f'={INC} && gInc.Etat = "erreur"')},
    ]
    for c in corps[:7]:
        (n, s2), = c.items()
        s2['Properties']['Visible'] = '=' + INC
    y = B23._insere_apres(y, 'sit_lblVide', corps)
    y = aller_inc(y, 'sit')
    return y


# ====================================================================== Scr_IncCoupe
CX, CY = 72, 180                 # coupe (image 986 x 460), maquette P5 : g.CL, g.CT
G = 'gIncGeo'
SEL = 'ThisItem.Bloc = gInc.Bloc && (ThisItem.Code = gInc.Etage || ThisItem.Code & "b" = gInc.Etage)'
DANS = ('Switch(gInc.Filtre, "dis", ThisItem.Dis > 0, "exp", ThisItem.Expi > 0, "autre", ThisItem.Aut > 0, "ok", ThisItem.Ok > 0, '
        '"modif", ThisItem.Modif > 0, true)')
CHOISI = '!IsBlank(gIncCase.Bloc)'
S = 'gIncSite'
PREPARE = ('IncCoupe(gNav.Pole, gNav.Site); Set(gIncCase, LookUp(gIncCases, Dans && Bloc = gInc.Bloc && (Etage = gInc.Etage || Code = gInc.Etage))); '
           'If(!IsBlank(gIncCase.Bloc), Set(gInc, Patch(gInc, {Bloc: gIncCase.Bloc, Etage: gIncCase.Etage})), '
           'Set(gIncCase, LookUp(gIncCases, Dans && Bloc = gNav.Bloc && (Etage = gNav.Etage || Code = gNav.Etage))); '
           'Set(gInc, Patch(gInc, {Bloc: Coalesce(gIncCase.Bloc, ""), Etage: Coalesce(gIncCase.Etage, "")})))')


def pl(n, un, plusieurs):
    return f'LocPluriel({n}, "{un}", "{plusieurs}")'


def tete():
    titre = '"Coupe de " & gNav.Site & " · extincteurs"'
    sous = (f'If(gInc.Etat = "erreur", "extincteurs non lus : aucun chiffre d\'extincteur", !({LU}), "lecture des extincteurs…", {S}.Tot = 0, '
            f'"aucune fiche d\'extincteur pour " & gNav.Site & " : état inconnu sur " & If({S}.Blocs = 1, "le seul bloc", "les " & {S}.Blocs & " blocs"), '
            f'If({S}.Dis + {S}.Expi + {S}.Aut + {S}.Sans = 0, {pl(S + ".Tot", "fiche", "fiches")} & ", toutes Ok", ({S}.Dis + {S}.Expi + {S}.Aut + {S}.Sans) & " à vérifier sur " & '
            f'{pl(S + ".Tot", "fiche", "fiches")}) & If({S}.Ess > 0, ", dont " & {S}.Ess & " aux valeurs d\'essai", "") & " · fiches dans " & '
            f'{S}.BlocsAvec & If({S}.BlocsAvec > 1, " blocs", " bloc") & " sur " & {S}.Blocs)')
    return [
        {f'{P}_imgIco': img('=IcoSvg("bim", gPal.HxPicto, false)', 72, 96, 32, 32, Fill='=gPal.Selection', PaddingTop='=6', PaddingBottom='=6',
                            PaddingLeft='=6', PaddingRight='=6')},
        {f'{P}_lblTitre': lbl(f'={titre}', 116, 94, f'LargeurTexte({titre}, 18, true) + 8', 36, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblSous': txt(f'={sous}', f'{P}_lblTitre.X + {P}_lblTitre.Width + 4', 100, f'1142 - {P}_lblTitre.X - {P}_lblTitre.Width - 4', 28, 10,
                             '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblPlans': txt('="Plans d\'évacuation · lot suivant"', 1150, 96, 200, 32, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                              PaddingRight='=0')},
    ]


def filtres():
    """Filtres de la coupe (décision 8 de TR4) : la case qui ne répond pas reste dessinée, en retrait."""
    vis = f'{LU} && {S}.Tot > 0'
    ess = lambda n: f'If({S}.{n} > 0, ", dont " & {S}.{n} & " d\'essai", "")'
    cre = (f'If(ProjJourDe({S}.Cree0) = ProjJourDe({S}.Cree1), "Modifiées après le " & Text({S}.Cree0, "dd/mm"), "Modifiées après leur création")')
    F = [('dis', '?', f'"Disparus · " & If({S}.Dis = 0, "aucun", {S}.Dis & {ess("EssDis")})'),
         ('exp', 'X', f'"Expirés · " & If({S}.Expi = 0, "aucun", {S}.Expi & {ess("EssExpi")})'),
         ('autre', 'X', f'"Autre motif · " & If({S}.Aut = 0, "aucun", {S}.Aut & {ess("EssAut")})'),
         ('ok', 'V', f'"Ok · " & If({S}.Ok = 0, "aucun", {S}.Ok & {ess("EssOk")})'),
         ('modif', 'cal', f'{cre} & " · " & If({S}.Modif = 0, "aucune", {S}.Modif & {ess("EssModif")})')]
    ch = [{f'{P}_imgFiltre': img('=IcoSvg("reglages", gPal.HxEncre2, false)', 72, 147, 16, 16, Visible=f'={vis}')},
          {f'{P}_lblF_tout': lbl('="Tout"', 94, 140, 50, 30, 10, '=gPal.Encre', Align='=Align.Center', Wrap='=false', PaddingRight='=0',
                                 Fill='=If(gInc.Filtre = "tout", gPal.Actif, gPal.Transparent)',
                                 BorderColor='=If(gInc.Filtre = "tout", gPal.AccentTexte, gPal.Bouton)', BorderThickness='=1',
                                 HoverFill=miha.SURVOL, PressedFill=miha.APPUI, OnSelect='=Set(gInc, Patch(gInc, {Filtre: "tout"}))', TabIndex='=0',
                                 Tooltip='="Filtre : toutes les cases" & If(gInc.Filtre = "tout", ", actif", "")', Visible=f'={vis}')}]
    prec = f'{P}_lblF_tout'
    for cle, k, t in F:
        on = f'gInc.Filtre = "{cle}"'
        w = f'LargeurTexte({t}, 10, false) + 48'
        x = f'{prec}.X + {prec}.Width + 4'
        cf, cb, cg = (CASE_COUL[k] if k != 'cal' else ('"none"', '"none"', 'gPal.HxEncre2'))
        ch += [{f'{P}_imgF_{cle}': img(f'=IncPuce("{k}", Self.Width, If({on}, gPal.HxActif, "none"), If({on}, gPal.HxAccentTexte, gPal.HxBouton), {cf}, {cb}, {cg})',
                                       x, 140, w, 30, ImagePosition='=ImagePosition.Fill', Visible=f'={vis}')},
               {f'{P}_lblF_{cle}': lbl(f'={t}', x, 140, w, 30, 10, '=gPal.Encre', Wrap='=false', PaddingLeft='=37', PaddingRight='=0',
                                       Fill='=gPal.Transparent', HoverFill=miha.SURVOL, PressedFill=miha.APPUI,
                                       OnSelect=f'=Set(gInc, Patch(gInc, {{Filtre: If({on}, "tout", "{cle}")}}))', TabIndex='=0',
                                       Tooltip=f'="Filtre : " & {t} & If({on}, ", actif ; un second clic montre toutes les cases", "")', Visible=f'={vis}')}]
        prec = f'{P}_lblF_{cle}'
    return ch


def coupe():
    vis = 'CountRows(gIncBlocs) > 0'
    nat = 'ThisItem.Nat'
    fond = f'If(!({DANS}), "none", {coul("ThisItem.Nat", 0)})'
    bord = f'If({SEL}, gPal.HxEncre, !({DANS}), gPal.HxTraitFort, {coul("ThisItem.Nat", 1)})'
    glyphe = f'If(!({DANS}), gPal.HxDiscret, {coul("ThisItem.Nat", 2)})'
    gx = f'If(ThisItem.Nat = "?", Max(1, RoundDown(({G}.P - 6 - 25) / 2, 0)), RoundDown(({G}.P - 6 - 16) / 2, 0))'
    clic = (f'=Set(gIncCase, ThisItem); Set(gInc, Patch(gInc, {{Bloc: ThisItem.Bloc, Etage: ThisItem.Etage, Local: 0, Fiche: 0}})); '
            f'Set(gNav, Patch(gNav, {{Bloc: ThisItem.Bloc, Etage: ThisItem.Etage, Local: ""}})); Set(gMsg, "")')
    bulle = f'If({LU}, ThisItem.Bulle, ThisItem.Lieu & " : extincteurs non lus") & If({SEL}, ". Étage choisi", "")'
    # Une case = UNE image cliquable (pas de chevauchement, leçon 3 sans objet ; comme les cases de l'Environnement, REVUE_P2 « Suite donnée ») :
    # case lue avec fiches : boîte ?, X, V (nombre de disparus dans l'image) ; sinon cadre seul si l'étage est choisi, rien d'autre (façade).
    boite = (f'If(ThisItem.Tot > 0 && {LU}, IncBoite({nat}, {G}.P - 6, {G}.R - 2, {gx}, {fond}, {bord}, If({SEL}, 2, 1), {glyphe}, ThisItem.Ess > 0, '
             f'If(ThisItem.Nat = "?", ThisItem.Dis, 0)), IncBoite("", {G}.P - 6, {G}.R - 2, 0, "none", If({SEL}, gPal.HxEncre, "none"), 2, "none", false, 0))')
    tpl = [
        {f'{P}_imgCase': img(f'={boite}', 3, 1, f'{G}.P - 6', f'{G}.R - 2', ImagePosition='=ImagePosition.Fill', Fill='=gPal.Transparent',
                             HoverFill=miha.SURVOL, PressedFill=miha.APPUI, OnSelect=clic, TabIndex='=0', AccessibleLabel=f'={bulle}',
                             Tooltip=f'={bulle}', Visible='=ThisItem.Dans')},
    ]
    niv = [{f'{P}_lblNiv': txt('=ThisItem.Code', 0, 0, 40, f'{G}.R', f'If({CHOISI} && (ThisItem.Code = gInc.Etage || ThisItem.Code & "b" = gInc.Etage), 10, 9)',
                               f'=If({CHOISI} && (ThisItem.Code = gInc.Etage || ThisItem.Code & "b" = gInc.Etage), gPal.Encre, gPal.Encre2)',
                               f'=If({CHOISI} && (ThisItem.Code = gInc.Etage || ThisItem.Code & "b" = gInc.Etage), FontWeight.Bold, FontWeight.Normal)',
                               Align='=Align.Right', Wrap='=false', PaddingRight='=0')}]
    blo = [{f'{P}_lblBloc': txt('=ThisItem.Bloc', 0, f'{G}.YN - 6', f'{G}.P', 20, f'If({CHOISI} && ThisItem.Bloc = gInc.Bloc, 10, 9)',
                                f'=If(ThisItem.Tot > 0 || !({LU}), gPal.Encre, gPal.Encre2)',
                                f'=If({CHOISI} && ThisItem.Bloc = gInc.Bloc, FontWeight.Bold, FontWeight.Semibold)', Align='=Align.Center',
                                Wrap='=false', PaddingRight='=0', Underline=f'={CHOISI} && ThisItem.Bloc = gInc.Bloc',
                                Tooltip=f'="Bloc " & ThisItem.Bloc & If({LU}, If(ThisItem.Tot = 0, " : état inconnu, aucune fiche", " : " & '
                                        f'{pl("ThisItem.Tot", "fiche", "fiches")} & ", " & ThisItem.Verif & " à vérifier"), "")')},
           B23.gal(f'{P}_galCases', '=Filter(gIncCases, Bloc = ThisItem.Bloc)', 0, f'{G}.T0', f'{G}.P', f'CountRows(gIncNiv) * {G}.R', f'{G}.R', tpl,
                   ShowScrollbar='=false', AccessibleLabel='="Bloc " & ThisItem.Bloc & ", niveaux du plus haut au plus bas"')]
    return [
        {f'{P}_imgCoupe': img(f'=CoupeSvg(gIncBlocs, {G}, "", "", gSombre)', CX, CY, 986, 460, ImagePosition='=ImagePosition.Fill',
                              AccessibleLabel='="Coupe schématique de " & gNav.Site & ", sans échelle"', Visible=f'={vis}')},
        B23.gal(f'{P}_galNiv', '=gIncNiv', f'{CX} + {G}.X0 - 50', f'{CY} + {G}.T0', 40, f'CountRows(gIncNiv) * {G}.R', f'{G}.R', niv,
                ShowScrollbar='=false', AccessibleLabel='="Niveaux, du plus haut au plus bas"', Visible=f'={vis}'),
        # blocs (galerie horizontale) et, dans chacun, la galerie de ses niveaux (imbriquée, comme cou_galTours / cou_galNiv des Locaux) :
        # pas de galerie à renvoi, WrapCount plafonne à 10 dans Studio (rounds/ENV/CODE/REVUE_P2.md, « Suite donnée » ; collage du 13/12)
        B23.gal(f'{P}_galBlocs', '=gIncBlocsT', f'{CX} + {G}.X0', CY, f'Max(1, CountRows(gIncBlocsT)) * {G}.P', f'{G}.YN + 14', f'{G}.P', blo,
                horiz=True, ShowScrollbar='=false', AccessibleLabel='="Coupe : blocs par ordre alphabétique, puis leurs niveaux"', Visible=f'={vis}'),
        {f'{P}_lblSol': txt('="sol"', f'{CX} + {G}.X0 + CountRows(gIncBlocs) * {G}.P + 26', f'{CY} + {G}.T0 + ({G}.H0 + 1) * {G}.R - 18', 40, 18, 9,
                            '=gPal.Encre2', Visible=f'={vis}')},
        {f'{P}_lblVide': txt('="Aucun bloc encodé pour ce site dans les Business Units : pas de coupe."', CX + 16, CY + 40, 700, 24, 11, '=gPal.Encre2',
                             Visible='=CountRows(gIncBlocs) = 0')},
        {f'{P}_lblHors': txt(f'=If({LU} && {S}.Hors > 0, {pl(S + ".Hors", "fiche", "fiches")} & " de ce site hors de la coupe (étage hors des codes de '
                             f'niveau ou sans BU)", "")', CX + 600, 646, 380, 20, 9, '=gPal.Encre2', Align='=Align.Right')},
    ]


def legende():
    vis = f'{LU} && CountRows(gIncBlocs) > 0'
    y0 = 672
    sym = (f'"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'900\' height=\'54\' viewBox=\'0 0 900 54\'>" & '
           f'"<rect x=\'0.5\' y=\'0.5\' width=\'27\' height=\'23\' fill=\'" & gPal.HxChaudTexte & "\' stroke=\'" & gPal.HxFond & "\'/>" & '
           f'"<g transform=\'translate(3 4) scale(0.6667)\' fill=\'none\' stroke=\'" & gPal.HxSurAccent & "\' stroke-width=\'2.4\' stroke-linecap=\'round\'><path d=\'{SYM["?"]}\'/></g>" & '
           f'"<rect x=\'252.5\' y=\'0.5\' width=\'27\' height=\'23\' fill=\'" & gPal.HxSelection & "\' stroke=\'" & gPal.HxFocus & "\'/>" & '
           f'"<g transform=\'translate(258 4) scale(0.6667)\' fill=\'none\' stroke=\'" & gPal.HxEncre & "\' stroke-width=\'2.4\' stroke-linecap=\'round\'><path d=\'{SYM["X"]}\'/></g>" & '
           f'"<rect x=\'500.5\' y=\'0.5\' width=\'27\' height=\'23\' fill=\'" & gPal.HxSelection & "\' stroke=\'" & gPal.HxFocus & "\'/>" & '
           f'"<g transform=\'translate(506 4) scale(0.6667)\' fill=\'none\' stroke=\'" & gPal.HxEncre2 & "\' stroke-width=\'2.4\' stroke-linecap=\'round\' stroke-linejoin=\'round\'><path d=\'{SYM["V"]}\'/></g>" & '
           f'"<rect x=\'620\' y=\'0\' width=\'28\' height=\'24\' fill=\'" & If(gSombre, "#4D6C6E", "#B7C7C9") & "\'/>" & '
           f'"<rect x=\'1\' y=\'31\' width=\'26\' height=\'22\' fill=\'" & gPal.HxSelection & "\' stroke=\'" & gPal.HxEncre & "\' stroke-width=\'2\'/>" & '
           f'"<g transform=\'translate(6 34) scale(0.6667)\' fill=\'none\' stroke=\'" & gPal.HxEncre & "\' stroke-width=\'2.4\' stroke-linecap=\'round\'><path d=\'{SYM["X"]}\'/></g>" & "</svg>")')
    L = [('LegDis', 'au moins un disparu, et combien', 35, 0, 210), ('LegNok', 'en défaut : expiré ou autre motif', 287, 0, 206),
         ('LegOk', 'tout est Ok', 535, 0, 80), ('LegNue', 'façade nue : état inconnu, aucune fiche', 655, 0, 260),
         ('LegSel', 'étage choisi, nommé en gras sur les axes', 35, 30, 300)]
    ch = [{f'{P}_imgLegende': img(f'={sym}', 72, y0, 900, 54, ImagePosition='=ImagePosition.Fill',
                                  AccessibleLabel='="Légende de la coupe : case orange avec un point d\'interrogation et un nombre, au moins un disparu et combien ; '
                                                  'case avec une croix, en défaut ; case avec une coche, tout est Ok ; façade nue, état inconnu, aucune fiche ; '
                                                  'cadre épais, étage choisi"', Visible=f'={vis}')},
          {f'{P}_lblLegN': txt('="2"', 72 + 18, y0, 10, 24, 10, '=gPal.SurAccent', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0',
                               Visible=f'={vis}')}]
    for nom, t, x, dy, w in L:
        ch.append({f'{P}_lbl{nom}': txt(f'="{t}"', 72 + x, y0 + dy, w, 24, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={vis}')})
    blocs = (f'If({S}.BlocsAvec = 0, "Aucune fiche d\'extincteur sur " & If({S}.Blocs = 1, "le seul bloc", "les " & {S}.Blocs & " blocs") & " : état inconnu", '
             f'"Fiches dans " & {S}.BlocsAvec & If({S}.BlocsAvec > 1, " blocs", " bloc") & " sur " & {S}.Blocs & If({S}.Blocs > {S}.BlocsAvec, " ; " & '
             f'If({S}.Blocs - {S}.BlocsAvec = 1, "l\'autre", "les " & ({S}.Blocs - {S}.BlocsAvec) & " autres") & " : état inconnu", ""))')
    note = f'={S}.Essais & {blocs} & ". Coupe schématique, sans échelle ; le détail d\'une case est dans son infobulle."'
    ch.append({f'{P}_lblNote': txt(note, 72, 730, 990, 36, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'={vis}')})
    return ch


def panneau():
    x, y, w, h = 1074, 140, 276, 578
    xi = x + 16
    c = 'gIncCase'
    vu = f'{LU} && {CHOISI} && {c}.Tot > 0'
    rows = [('Dis', '?', f'If({c}.Dis = 0, "aucun disparu", If({c}.Dis > 1, "disparus", "disparu"))', f'{c}.Dis'),
            ('Nok', 'X', f'If({c}.Expi + {c}.Aut = 0, "aucun en défaut", "en défaut" & If({c}.Expi > 0, ", dont " & {pl(c + ".Expi", "expiré", "expirés")}, ""))',
             f'{c}.Expi + {c}.Aut'),
            ('Ok', 'V', f'If({c}.Ok = 0, "aucun Ok", "Ok")', f'{c}.Ok')]
    ch = [
        {f'{P}_rectPan': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblPanVide': txt('="Choisissez un étage sur la coupe : son résumé s\'affiche ici, avec l\'accès à ses locaux et aux feuilles de tournée."',
                                xi, y + 16, w - 32, 80, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible='=IsBlank(gIncCase.Bloc)')},
        {f'{P}_lblPanT': txt('="Étage choisi"', xi, y + 14, w - 32, 20, 10, '=gPal.Encre2', Visible=f'={CHOISI}')},
        {f'{P}_lblPanE': lbl(f'={c}.Bloc & "/" & {c}.Etage', xi, y + 34, f'LargeurTexte({c}.Bloc & "/" & {c}.Etage, 18, true) + 8', 34, 18, '=gPal.Encre',
                             '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', PaddingRight='=0', Visible=f'={CHOISI}')},
        {f'{P}_lblPanH': txt(f'=EtageHumain({c}.Etage) & If({LU} && {c}.Verif > 0, " · " & {c}.Verif & " à vérifier", "")',
                             f'{P}_lblPanE.X + {P}_lblPanE.Width', y + 40, f'{w - 24} - {P}_lblPanE.Width', 26, 10, '=gPal.Encre2', Wrap='=false',
                             Visible=f'={CHOISI}')},
    ]
    for i, (k, n, t, v) in enumerate(rows):
        yy = y + 74 + i * 39
        ch += [{f'{P}_rectPan{k}': rect(xi, yy, w - 32, 1, '=gPal.Trait', Visible=f'={vu}')},
               {f'{P}_imgPan{k}': img(f'=IncBoite("{n}", 28, 24, 6, {CASE_COUL[n][0]}, {CASE_COUL[n][1]}, 1, {CASE_COUL[n][2]}, false, 0)', xi, yy + 8, 28, 24,
                                      Visible=f'={vu}')},
               {f'{P}_lblPan{k}N': txt(f'=If({v} = 0, "", {v})', xi + 36, yy + 4, 30, 32, 13, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Right',
                                       Wrap='=false', PaddingRight='=0', Visible=f'={vu}')},
               {f'{P}_lblPan{k}T': txt(f'={t}', xi + 74, yy + 4, w - 106, 32, 10, '=gPal.Encre2', Wrap='=false', Visible=f'={vu}')}]
    fiches = (f'=If(!({LU}), "Extincteurs non lus : aucun chiffre pour cet étage.", {c}.Tot = 0, "État inconnu : aucune fiche d\'extincteur pour cet étage.", '
              f'{pl(c + ".Tot", "fiche", "fiches")} & ", dans " & {pl(c + ".Locaux", "local", "locaux")} & If({c}.Sans > 0, ", dont " & '
              f'{pl(c + ".Sans", "fiche sans statut", "fiches sans statut")}, "") & ".") & " " & '
              f'If(gIncBuEtat <> "lu", "Locaux de l\'étage non lus.", IsBlank({c}.N), "Locaux de l\'étage non comptés.", {c}.N = 0, '
              f'"Aucun local existant compté à l\'étage.", "Locaux existants à l\'étage : " & LocNb({c}.N) & ".")')
    yb = y + 194
    blo = f'LookUp(gIncBlocsT, Bloc = {c}.Bloc)'
    tour = lambda portee: f'=Set(gInc, Patch(gInc, {{Portee: "{portee}", Page: 1}})); Set(gMsg, ""); Navigate(Scr_IncTournee, ScreenTransition.None)'
    cadre = dict(BorderColor='=If(gPal.Sombre, gPal.Bouton, gPal.Encre2)', BorderThickness='=1', Align='=Align.Center', Wrap='=false',
                 HoverFill=miha.SURVOL, PressedFill=miha.APPUI, TabIndex='=0')
    ch += [
        {f'{P}_lblPanFiches': txt(fiches, xi, yb, w - 32, 54, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'={CHOISI}')},
        {f'{P}_imgPanFiltre': img('=IcoSvg("reglages", gPal.HxAccentTexte, false)', xi, yb + 62, 16, 16,
                                  Visible=f'={LU} && {S}.EtDis > 0 && gInc.Filtre <> "dis"')},
        {f'{P}_lblPanFiltre': lbl(f'="Montrer les " & {pl(S + ".EtDis", "étage", "étages")} & " avec un disparu"', xi + 22, yb + 56, w - 40, 28, 10,
                                  '=gPal.AccentTexte', OnSelect='=Set(gInc, Patch(gInc, {Filtre: "dis"}))', TabIndex='=0', Wrap='=false',
                                  HoverFill=miha.SURVOL, PressedFill=miha.APPUI, Visible=f'={LU} && {S}.EtDis > 0 && gInc.Filtre <> "dis"')},
        {f'{P}_lblPanOuvrir': lbl('="Ouvrir l\'étage"', xi, yb + 96, w - 32, 36, 11, '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center',
                                  Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', TabIndex='=0',
                                  FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',
                                  OnSelect=f'=Set(gNav, Patch(gNav, {{Bloc: {c}.Bloc, Etage: {c}.Etage, Local: ""}})); Set(gInc, Patch(gInc, {{Local: 0, Fiche: 0}})); '
                                           'Set(gMsg, ""); Navigate(Scr_IncEtage, ScreenTransition.None)', Visible=f'={CHOISI}')},
        {f'{P}_lblPanTour': txt('="Tournée à imprimer · fiches à vérifier"', xi, yb + 146, w - 32, 22, 10, '=gPal.Encre2',
                                Visible=f'={LU} && {CHOISI} && {blo}.Tot > 0 && gIncCouche <> "hyd"')},
        {f'{P}_lblPanTEt': lbl(f'="cet étage · " & {c}.Verif', xi, yb + 170, 118, 36, 10, '=gPal.Encre', OnSelect=tour('etage'), **cadre,
                               Visible=f'={LU} && {CHOISI} && {c}.Verif > 0 && gIncCouche <> "hyd"')},
        {f'{P}_lblPanTBl': lbl(f'="bloc " & {c}.Bloc & " · " & {blo}.Verif', xi + 124, yb + 170, 118, 36, 10, '=gPal.Encre', OnSelect=tour('bloc'), **cadre,
                               Visible=f'={LU} && {CHOISI} && {blo}.Verif > 0 && gIncCouche <> "hyd"')},
        {f'{P}_lblPanTTo': lbl(f'="bloc " & {c}.Bloc & ", toutes les fiches · " & {blo}.Tot', xi, yb + 212, w - 32, 26, 10, '=gPal.AccentTexte',
                               OnSelect=tour('toutes'), TabIndex='=0', Wrap='=false', HoverFill=miha.SURVOL, PressedFill=miha.APPUI,
                               Visible=f'={LU} && {CHOISI} && {blo}.Tot > 0 && gIncCouche <> "hyd"')},
        # couche hyd (lot HYD-1) : hydrants extérieurs du site, hors coupe (page des abords)
        {f'{P}_lblPanAbords': lbl('="Abords : hydrants extérieurs · " & With({n: CountRows(Filter(colIncExt, Site = gNav.Site && Type = "Hydrant extérieur"))}, '
                                  'If(n = 0, "aucune fiche", n))', xi, y + h - 52, w - 32, 36, 10, '=gPal.Encre', OnSelect='=Set(gInc, Patch(gInc, {Fiche: 0})); '
                                  'Set(gMsg, ""); Navigate(Scr_HydAbords, ScreenTransition.None)', **cadre, Visible=f'={LU} && gIncCouche = "hyd"')},
    ]
    return ch


def etats():
    return [
        {f'{P}_lblEtat': txt('=If(gInc.Etat = "erreur", gIncErreur, "")', 72, 140, 880, 30, 10, '=gPal.Encre', Wrap='=false',
                             Visible='=gInc.Etat = "erreur"', Live='=Live.Polite')},
        {f'{P}_lblReessayer': lbl('="Réessayer"', 960, 138, 104, 34, 11, '=gPal.SurAccent', '=FontWeight.Semibold', Align='=Align.Center',
                                  Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', TabIndex='=0',
                                  FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)',
                                  OnSelect=f'=Set(gCharge, "Lecture des extincteurs…"); IncCharger(); {PREPARE}; Set(gCharge, "")',
                                  Visible='=gInc.Etat = "erreur"')},
    ]


ALLER_FIN = ('If(IsBlank(c.Bloc) || gNav.Metier <> "locaux", Navigate(Scr_Coupe, ScreenTransition.None), IsBlank(c.Local), '
             'Navigate(Scr_Etage, ScreenTransition.None), Navigate(Scr_Local, ScreenTransition.None))')


def entete():
    fil = [('"Sécurité incendie"', '=Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None)'),
           ('"Extincteurs"', '=Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           ('LookUp(colPoles, Title = gNav.Pole, Description)', '=Set(gMsg, ""); Navigate(Scr_Site, ScreenTransition.None)'),
           ('gNav.Site', None)]
    ch = T.entete(P, fil)
    n = 0
    for nom, c in B23.T20._tous(ch):
        pr = c['Properties']
        if nom == f'{P}_imgMetier':
            pr['Image'] = '=IcoMetier("incendie", "flamme", "#FFFFFF", gPal.HxChaudSurMarque)'
        elif nom == f'{P}_txtAller':
            # la recherche reste dans le module : un site rouvre sa coupe ici, un étage ou un local ouvre l'étage incendie
            assert pr['OnChange'].count(ALLER_FIN) == 1
            pr['DelayOutput'] = '=true'     # arbitrage 12 (contrôleur P06), comme miha.entete
            pr['OnChange'] = pr['OnChange'].replace(ALLER_FIN, 'If(IsBlank(c.Bloc), Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0})); ' + PREPARE + ', '
                                                    'Set(gInc, Patch(gInc, {Filtre: "tout", Bloc: c.Bloc, Etage: c.Etage, Local: If(IsBlank(c.Local), 0, IfError(Value(c.Local, "en-US"), 0)), '
                                                    'Fiche: 0})); Navigate(Scr_IncEtage, ScreenTransition.None))')
            n += 1
        elif nom == f'{P}_btnRes':
            v = pr['OnSelect']
            assert v.startswith('=With({r: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site') and 'Navigate(Scr_Etage' in v
            pr['OnSelect'] = ('=If(' + INC + ', With({rr: ThisItem, sx: LookUp(colSites, Nom = ThisItem.Site && Statut.Value = "Actif")}, '
                              'Set(gNav, Patch(gNav, {Pole: sx.Pôle.Value, Site: rr.Site, SiteId: sx.ID, Bloc: rr.Bloc, Etage: rr.Etage, Local: ""})); '
                              f'Set(gInc, Patch(gInc, {{Bloc: rr.Bloc, Etage: rr.Etage, Local: 0, Fiche: 0}})); Set(gMsg, ""); Clear(colRech); Reset({P}_txtAller); '
                              'Navigate(Scr_IncEtage, ScreenTransition.None)), ' + v[1:] + ')')
            n += 1
    assert n == 2
    return ch


def rail():
    """Rail commun en mode « coupe » (miha_t12 : un autre métier ouvre la coupe du même site, H.2) ; « Sécurité incendie », métier
    actuel, ramène à l'accueil du module (arbitrage 7, comme les écrans de la table B)."""
    ch = T.rail(P, 'true', 'coupe')
    rem = [('ThisItem.Cle = gNav.Metier, false, ', 'ThisItem.Cle = gNav.Metier, Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None), '),
           # sans site choisi : le choix du pôle du nouveau métier, comme Scr_IncEtage de la table B (relecture, constat 7)
           ('IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""), ',
            'IsBlank(gNav.Site), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None), ')]
    for a, b in rem:
        n = 0
        for nom, c in B23.T20._tous(ch):
            v = c['Properties'].get('OnSelect', '')
            if a in v:
                c['Properties']['OnSelect'] = v.replace(a, b)
                n += 1
        assert n == 2, (a, n)
    return ch


def scr():
    vis = T.ecran_vis('Set(gRail, false); Set(gDlgMetier, Blank())', 'Set(gNav, Patch(gNav, {Metier: "incendie"}))',
                      f'Set(gCharge, "Lecture des extincteurs…"); IncOuvrir(); {PREPARE}; Set(gCharge, "")')
    corps = (bande(P, '"Extincteurs : " & If(' + S + '.Tot = 0, "aucune fiche pour " & gNav.Site, "fiches créées " & If(ProjJourDe(' + S + '.Cree0) = '
                   'ProjJourDe(' + S + '.Cree1), "le " & Text(' + S + '.Cree0, "dd/mm/yyyy"), "du " & Text(' + S + '.Cree0, "dd/mm/yyyy") & " au " & '
                   'Text(' + S + '.Cree1, "dd/mm/yyyy")) & ", " & If(' + S + '.Ctrl = 0, "date de la visite non encodée", "date de contrôle encodée sur " & '
                   + pl(S + '.Ctrl', 'fiche', 'fiches') + '))',
                   '" · lus le " & IncHeure(gInc.Lu) & " · " & If(gIncBuEtat <> "lu", "locaux non lus", IsBlank(' + S + '.Calc), "locaux non comptés", '
                   '"locaux comptés le " & IncHeure(' + S + '.Calc))', '" · la lecture de la liste a échoué"')
             + tete() + filtres() + coupe() + legende() + panneau() + etats())
    corps = B23.T20.insecables(corps)
    ch = corps + statut(P, 32, 92) + entete() + rail()
    e = B23.T20._voile(ECRAN, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return E.bloc(miha.emit_screen(ECRAN, e))


# ====================================================================== budget (règle mesurée dans Studio, rounds/ENV/CODE/REVUE_P2.md §2)
def points(y):
    import yaml

    def pts(enfants, prof):
        t = 0
        for it in enfants or []:
            for _, c in it.items():
                poids = (1, 5, 25)[min(prof, 2)]
                if c.get('Control', '').startswith('Gallery'):
                    t += 6 * poids + pts(c.get('Children'), prof + 1)
                else:
                    t += poids + pts(c.get('Children'), prof)
        return t
    d = yaml.safe_load(y)
    (nom, e), = d['Screens'].items()
    return pts(e.get('Children'), 0), sum(1 for _ in e.get('Children') or [])


if __name__ == '__main__':
    import yaml
    OUT = ICI / 'sortie'
    OUT.mkdir(exist_ok=True)
    y = scr()
    yaml.safe_load(y)
    (OUT / f'{ECRAN}.yaml').write_text(y, encoding='utf-8')
    # base : l'appli d'avant la table A ; depuis l'intégration, app_genere contient déjà INC-1, d'où l'argument facultatif
    # (essai_inc_a.py passe l'état intermédiaire de la chaîne, capté dans sa copie /tmp juste avant l'étape de la table A)
    app = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / 'rounds/T25/app_genere'
    en = formules((app / 'App.Formulas.en.pfx').read_text(encoding='utf-8'))
    (OUT / 'App.Formulas.en.pfx').write_text(en, encoding='utf-8')
    (OUT / 'App.Formulas.fr.pfx').write_text(to_fr(en), encoding='utf-8')
    (OUT / 'App.Formulas.INC.fr.pfx').write_text(to_fr(bloc_formules()) + '\n', encoding='utf-8')
    for nom, f in (('Scr_Pole', pole), ('Scr_Site', site)):
        z = f((app / 'screens' / f'{nom}.yaml').read_text(encoding='utf-8'))
        yaml.safe_load(z)
        (OUT / f'{nom}.yaml').write_text(z, encoding='utf-8')
    for nom in (ECRAN, 'Scr_Pole', 'Scr_Site'):
        z = (OUT / f'{nom}.yaml').read_text(encoding='utf-8')
        p, n1 = points(z)
        print(f'{nom:14} {z.count("Control:"):4} contrôles, {n1:3} de 1er niveau, {p:4} points (seuil 300)')
    print('App.Formulas : bloc INC', len(bloc_formules()), 'caractères ;', len(FORMULES), 'lignes')
