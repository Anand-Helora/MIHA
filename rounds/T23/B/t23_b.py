"""MIHA, T23, équipe B, tour 4 : écran « Tableau de bord des locaux » (Scr_LocauxTB, préfixe ltb_), base v10.

Contrat : B lit SEULEMENT les noms publiés par A dans rounds/T23/A/CONTRAT.md (v3, 10/12/2026, tour 4) :
  LocOuvrir (OnVisible), LocRelire (Relire, Réessayer), gLocEtat, gLocErreur, gLocLu, gLocGarde, gLocNav {Site, Bloc, Vue}, colLocDefauts,
  LocGroupe, LocSite, LocPortee, LocSitesAvec, LocSitesSans, LocBlocs, LocBlocsSans, LocEtages, LocACorriger, LocBlocsACorriger,
  LocChantier, LocEtagesAvec, LocNb, LocM2, LocPct, LocFraction, LocPluriel, LocSurface, LocSurfaceCouv, LocRemplissage, LocRemplCouv,
  LocChamps, LocLibelle, LocRisque, LocRF, LocRisquesDef, LocCalcEtat, LocCalcTexte, LocCalcAlerte, LocCalcPortee, LocRisquesPhrase,
  LocPerimetre, LocStatut, LocAvertRisques, LocMethode, LocPseudos ; champs de TLoc (Niveau, Cle, Nom, Pole, Site, Bloc, Etage, SiteId,
  Ville, Rang, NbEtages, NbEtagesAvec, NbBlocs, NbBlocsAvec, NbSitesAvec, N, M2, NSurf, CR, CA, AmR, AmO, PdO, RxO, RF, Unif, CalcMax),
  de TLocRisque (Cle, Titre, Oui, Rep, RepNet, N, AConf, Etat, Cellule, Detail, Couv, Annonce), de TLocChamps (Ordre, Champ, Unite, Ren,
  App, Pct, Annonce), de TLocDefaut (Ordre, Code, Famille, Site, Bloc, Nb, Texte, Affiche, Le).
  Services et journal : LocServicesCharger, LocServices, LocServicesRappro, LocServicesSource, gLocIdxEtat ; LocJournalCharger,
  LocChangements (Local, Champ, Avant, Apres, Motif, Par, Le, Depuis, Securite), LocChangementsTexte, LocSecuDepuis, gLocJourLieux,
  gLocJourEtat ; LocTuile (tuile de Scr_Pole).
Existant de MIHA employé : gNav, gMsg, gRail, gPal, gSombre, gCharge, BlocsDe, CodeEtage, EtageHumain, NomPole, IcoSvg, IcoMetier,
  MenuMetiers, LargeurTexte (en-tête), Scr_Pole, Scr_Coupe, Scr_Etage. (colSites n'est plus lu : la ville vient de TLoc.Ville, D6.)
Ajouts de B : écran Scr_LocauxTB (ltb_) ; App.Formulas : LtbOnglets, LtbNiveau, LtbVueDe, LtbSiteVide ; icône « bouclier » ; une ligne
  « tdblocaux » dans MenuMetiers (le rail est piloté par cette table) ; variables de contexte locLtbSans, locLtbPanneau, locLtbRisque
  (posées dans OnVisible). Valeurs de gLocNav.Vue (appartiennent à B) : "lieux" (défaut), "risques", "corriger", "services",
  "changements". Dans ce fichier, la variable s'écrit « gLoc » et _nav() la renomme en NAV (gLocNav) dans tout ce que B produit.
Retouches d'écrans existants (ecran) : le rail de chaque écran qui en a un (hauteur des deux galeries 384 -> 432, une branche
  « tdblocaux » en tête du choix), et la tuile « Tableau de bord » de Scr_Pole (active pour le métier Locaux ; inchangée sinon).
Expose : formules(en) -> en ; ecran(nom, yaml) -> yaml ; nouveaux() -> [(nom, yaml)]. Syntaxe en-US (T.to_fr convertit).
Règles de Studio (CONSIGNE T23) : « = » partout ; rectangle cliquable dernier enfant de chaque galerie ; Char seulement 1 à 255 ;
  aucun SetFocus ; variables de contexte posées sur l'écran ; aucune ForAll(Sequence(CountRows(…))) ; calcul par ligne léger
  (champs de TLoc, fonctions de A sur l'enregistrement de la ligne, AddColumns évalué une fois par Items, jamais sur colLocBU entier).
Intégration (C) : formules après celles de A ; ecran() sur TOUS les écrans (les 16 écrans à rail changent : à coller ensemble avec
  App.Formulas, sinon la ligne « tdblocaux » de MenuMetiers masquerait la 9e entrée des rails non recollés) ; nouveaux() ; bloc |-.
Usage : python3 -B rounds/T23/B/t23_b.py  -> écrit rounds/T23/B/sortie/ (YAML de l'écran, Scr_Pole retouché) et contrôle.
Contrôle complet : python3 -B rounds/T23/B/controle_t23b.py ; maquettes : python3 -B rounds/T23/B/rendu_t23b.py."""
import importlib.util
import os
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import miha  # noqa: E402
import miha_t12 as T  # noqa: E402
from build import emit_ctrl, emit_val  # noqa: E402
from miha import C, lbl, img, rect, bouton, statut, W, H  # noqa: E402


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T20 = _charge('t20_lu_par_t23b', '/home/claude/norah/rounds/T20/F/t20.py')

# ====================================================================== noms
ECRAN = 'Scr_LocauxTB'
P = 'ltb'
CLE_RAIL = 'tdblocaux'
VARS = ('locLtbSans', 'locLtbPanneau', 'locLtbRisque')
FX = ('LtbOnglets', 'LtbNiveau', 'LtbVueDe', 'LtbSiteVide')
CONTRAT_A = ('LocOuvrir', 'LocRelire', 'LocNonCalc', 'LocGroupe', 'LocSite', 'LocPortee', 'LocSitesAvec', 'LocSitesSans', 'LocBlocs', 'LocBlocsSans',
             'LocEtages', 'LocACorriger', 'LocBlocsACorriger', 'LocChantier', 'LocEtagesAvec', 'LocNb', 'LocM2', 'LocPct', 'LocFraction',
             'LocPluriel', 'LocSurface', 'LocSurfaceCouv', 'LocRemplissage', 'LocRemplCouv', 'LocChamps', 'LocLibelle', 'LocRisque', 'LocRF',
             'LocCalcEtat', 'LocCalcTexte', 'LocCalcAlerte', 'LocCalcPortee', 'LocRisquesPhrase', 'LocPerimetre', 'LocStatut', 'LocPseudos',
             'LocServicesCharger', 'LocServices', 'LocServicesRappro', 'LocServicesSource', 'LocJournalCharger', 'LocChangements',
             'LocChangementsTexte', 'LocSecuDepuis', 'LocTuile')
CONTRAT_A_NOMMEES = ('LocAvertRisques', 'LocMethode', 'LocRisquesDef')
CONTRAT_A_VAR = ('gLocEtat', 'gLocErreur', 'gLocLu', 'gLocGarde', 'gLocNav', 'colLocDefauts', 'gLocJourLieux', 'gLocIdxEtat', 'gLocJourEtat')
NB = '\u00a0'
# variable de navigation du tableau publiée par A : gLocNav (contrat v2 ; v1 : gLoc, qui existe déjà dans v10, Scr_Local : demande D0).
# Le code de B écrit « gLoc » ; _nav() le remplace par NAV dans ce que B produit, et seulement là.
NAV = 'gLocNav'


def _nav(t):
    return re.sub(r'\bgLoc\b', NAV, t)


# géométrie : même grille que le pilotage par hôpital (rounds/T21/F/t21_a.py : tableau à gauche, détail à droite)
TX, TY, TW, TH = 72, 132, 472, 620          # tableau des sites
PX, PY, PW, PH = 560, 132, 790, 620         # panneau de droite
RH = 48                                     # ligne de site
KH = 74                                     # bande des chiffres (le détail tient sur deux lignes : M2-P5)
VY = PY + 108 + KH                          # haut des vues du panneau (sous les onglets)
LH = 40                                     # ligne d'une vue (sites, blocs, étages)
# colonnes des vues « lieux » (relatives à la galerie, x = PX + 1, largeur PW - 2)
COL = {'lieu': (16, 90), 'n': (108, 44), 'm2': (156, 130), 'pct': (288, 74), 'am': (366, 88), 'pd': (458, 88), 'rx': (550, 86),
       'rf': (640, 80), 'fin': (726, 46)}

PRET = 'gLocEtat = "pret"'
# relecture en échec avec des chiffres gardés (contrat v3 : gLocGarde) : on les montre, avec l'alerte de A (LocStatut)
GARDE = '(gLocEtat = "erreur" && gLocGarde)'
LU = f'({PRET} || {GARDE})'
# des chiffres à montrer : liste lue (ou gardée) ET au moins une date de calcul (jamais calculé : aucun total, pas même 0)
CHIF = f'{LU} && LocCalcEtat() <> "jamais"'
NIV = 'LtbNiveau()'
LIBRE = 'locLtbPanneau = ""'
VUES_OK = f'{CHIF} && {LIBRE} && !LtbSiteVide()'
SUR_PLEIN = 'If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)'
BORD = 'If(gPal.Sombre, gPal.Bouton, gPal.Encre2)'          # bord d'un bouton à cadre : 3:1 au moins dans les deux thèmes


def vue(cle):
    return f'{VUES_OK} && gLtbVue = "{cle}"'


def aller_site(site_fx):
    return f'Set(gLoc, Patch(gLoc, {{Site: {site_fx}, Bloc: ""}})); Set(gLtbVue, LtbVueDe("site", gLtbVue)); UpdateContext({{locLtbPanneau: ""}})'


ALLER_GROUPE = 'Set(gLoc, Patch(gLoc, {Site: "", Bloc: ""})); Set(gLtbVue, LtbVueDe("groupe", gLtbVue)); UpdateContext({locLtbPanneau: ""})'
# index des services : lu au premier affichage de sa vue ; le journal est lu à l'ouverture par LocOuvrir (contrat v3, §1)
LIRE_VUE = ('If(gLtbVue = "services" && gLocIdxEtat <> "pret", Set(gCharge, "Lecture de l\'index des services…"); LocServicesCharger(); '
            'Set(gCharge, ""))')
RELIRE = 'Set(gCharge, "Lecture des totaux de la nuit…"); LocRelire(); Set(gCharge, "")'
# constats datés du site affiché (contrat v3, §5 ; M1-R9) : en pied des blocs et des risques du site
CONSTATS = 'Filter(colLocDefauts, Site = gLoc.Site && !IsBlank(Le))'
# « Données à vérifier » (T24, R18, D9) : au groupe, tous les points ; sur un site ou un bloc, ceux du site et ceux de tout le groupe
VERIF = 'Filter(colLocDefauts, IsBlank(gLoc.Site) || IsBlank(Site) || Site = gLoc.Site)'
ALLER_BLOC = 'Set(gLoc, Patch(gLoc, {{Site: {s}, Bloc: {b}}})); Set(gLtbVue, LtbVueDe("bloc", gLtbVue)); UpdateContext({{locLtbPanneau: ""}})'


def vers_coupe(r='ThisItem', bloc=True):
    """Clic sur un bloc : la coupe existante (Scr_Coupe), bloc choisi, premier étage comme la coupe le choisit elle-même
    (N00 si le bloc le traverse, sinon le plus haut). Même gNav que Scr_Site (tools/miha.py, sit_btnTuile)."""
    if not bloc:
        return (f'Set(gNav, Patch(gNav, {{Metier: "locaux", Pole: {r}.Pole, Site: {r}.Site, SiteId: {r}.SiteId, Bloc: "", Etage: "", '
                'Local: ""})); Set(gMsg, ""); Set(gLtbDepuisTB, true); Navigate(Scr_Coupe, ScreenTransition.None)')
    return (f'With({{b: LookUp(BlocsDe({r}.Pole, {r}.Site), Bloc = {r}.Bloc)}}, Set(gNav, Patch(gNav, {{Metier: "locaux", Pole: {r}.Pole, '
            f'Site: {r}.Site, SiteId: {r}.SiteId, Bloc: {r}.Bloc, Etage: If(IsBlank(b), "", b.RangMin <= 0 && b.RangMax >= 0, "N00", '
            'CodeEtage(b.RangMax)), Local: ""})); Set(gMsg, ""); Set(gLtbDepuisTB, true); Navigate(Scr_Coupe, ScreenTransition.None))')


def vers_etage(r='ThisItem'):
    """Clic sur un étage : l'écran Étage existant (Scr_Etage), qui lit les locaux de l'étage."""
    return (f'Set(gNav, Patch(gNav, {{Metier: "locaux", Pole: {r}.Pole, Site: {r}.Site, SiteId: LocSite({r}.Site).SiteId, Bloc: {r}.Bloc, '
            f'Etage: {r}.Etage, Local: ""}})); Set(gMsg, ""); Navigate(Scr_Etage, ScreenTransition.None)')


CLIC_LIEU = (f'=Switch(ThisItem.Niveau, "site", {aller_site("ThisItem.Site")}, "bloc", {ALLER_BLOC.format(s="ThisItem.Site", b="ThisItem.Bloc")}, "etage", {vers_etage()})')


# ====================================================================== App.Formulas (ajouts de B)
BOUCLIER = 'M12 3.5l7 2.6v5.1c0 4.4-2.9 8-7 9.3-4.1-1.3-7-4.9-7-9.3V6.1z'
ONGLETS = [('groupe', 'lieux', 'Sites'), ('groupe', 'risques', 'Risques'), ('groupe', 'corriger', 'À corriger'), ('groupe', 'changements', 'Changements'),
           ('site', 'lieux', 'Blocs'), ('site', 'risques', 'Risques'), ('site', 'corriger', 'À corriger'), ('site', 'services', 'Services'),
           ('site', 'changements', 'Changements'),
           ('bloc', 'lieux', 'Étages'), ('bloc', 'risques', 'Risques'), ('bloc', 'corriger', 'À corriger'), ('bloc', 'changements', 'Changements')]
UDF = [
    'LtbOnglets = Table(\n  ' + ',\n  '.join(f'{{Niv: "{n}", Cle: "{c}", Lib: "{l}", Ordre: {i + 1}}}' for i, (n, c, l) in enumerate(ONGLETS)) + '\n);',
    # niveau affiché : bloc, sinon site, sinon groupe (même règle que LocPortee de A)
    'LtbNiveau(): Text = If(!IsBlank(gLoc.Bloc), "bloc", !IsBlank(gLoc.Site), "site", "groupe");',
    # vue gardée quand on change de niveau si elle existe à ce niveau (comparer les risques de site en site), sinon « lieux »
    'LtbVueDe(n: Text, v: Text): Text = If(v in Filter(LtbOnglets, Niv = n).Cle, v, "lieux");',
    'LtbSiteVide(): Boolean = LtbNiveau() = "site" && Coalesce(LocSite(gLoc.Site).N, 0) = 0;',
]
LIGNE_RAIL = ('{Cle: "tdblocaux", Titre: "Tableau de bord", Ico: "pilotage", Desc: "Tableau de bord des locaux : surfaces, remplissage des '
              'fiches, risques et changements, du groupe au bloc. Totaux de la nuit.", Site: false, Pret: true, Groupe: 1, Ordre: 1.5}')


def formules(en):
    for n in FX + VARS + (ECRAN,):
        assert not re.search(rf'\b{n}\b', en), f'nom déjà pris dans App.Formulas : {n}'
    for n in CONTRAT_A:
        assert re.search(rf'^{n}\(', en, re.M), f'contrat A : {n} absent d\'App.Formulas (appliquer la couche A avant B)'
    for n in CONTRAT_A_NOMMEES:
        assert re.search(rf'^{n} = ', en, re.M), f'contrat A : formule nommée {n} absente'
    assert '"tdblocaux"' not in en and '{k: "bouclier"' not in en
    # rail : une ligne de plus dans MenuMetiers, juste sous Locaux (Ordre 1,5)
    m = re.search(r'\n  \{Cle: "locaux", [^\n]*Ordre: 1\},', en)
    assert m, 'MenuMetiers : ligne Locaux introuvable'
    en = en[:m.end()] + '\n  ' + LIGNE_RAIL + ',' + en[m.end():]
    # icône bouclier (protection incendie) à la fin d'IcoTab
    i = en.index('IcoTab = Table(')
    j = en.index('\n);', i)
    en = en[:j] + ',\n  {k: "bouclier", d: "' + BOUCLIER + '"}' + en[j:]
    return en + '\n//=========== T23 B : tableau de bord des locaux (écran Scr_LocauxTB) ===========\n' + _nav('\n'.join(UDF)) + '\n'


# ====================================================================== retouches des écrans existants (texte YAML, sans réémission)
def _bloc(L, nom):
    """(début, fin, retrait) du contrôle « - nom: » dans les lignes L."""
    d = next(i for i, l in enumerate(L) if l.strip() == f'- {nom}:')
    ind = len(L[d]) - len(L[d].lstrip())
    f = next((i for i in range(d + 1, len(L)) if L[i].strip() and len(L[i]) - len(L[i].lstrip()) <= ind), len(L))
    return d, f, ind


def _prop(y, nom, prop, val):
    """Pose (remplace ou ajoute) la propriété prop du contrôle nom, au même style que build.emit_ctrl."""
    L = y.split('\n')
    d, f, ind = _bloc(L, nom)
    k = ind + 6                                                     # retrait des clés de Properties
    pr = next(i for i in range(d, f) if L[i].strip() == 'Properties:')
    i = next((i for i in range(pr + 1, f) if len(L[i]) - len(L[i].lstrip()) == k and L[i].lstrip().startswith(prop + ':')), None)
    nouv = (' ' * k + prop + ':' + emit_val(val, k)).split('\n')
    if i is None:
        fin_p = next((i for i in range(pr + 1, f) if L[i].strip() and len(L[i]) - len(L[i].lstrip()) < k), f)
        L[fin_p:fin_p] = nouv
    else:
        fin_v = next((x for x in range(i + 1, f) if L[x].strip() and len(L[x]) - len(L[x].lstrip()) <= k), f)
        L[i:fin_v] = nouv
    return '\n'.join(L)


def _insere_apres(y, nom, ctrls, conv=lambda t: t):
    L = y.split('\n')
    d, f, ind = _bloc(L, nom)
    neuf = []
    for c in ctrls:
        (n, s), = c.items()
        neuf += [conv(x) for x in emit_ctrl(n, s, ind)]
    L[f:f] = neuf
    return '\n'.join(L)


CHOIX_RAIL = 'Set(gRail, false); If(ThisItem.Cle = "projets", '
CHOIX_RAIL_TB = ('Set(gRail, false); If(ThisItem.Cle = "tdblocaux", Set(gMsg, ""); Navigate(Scr_LocauxTB, ScreenTransition.None), '
                 'ThisItem.Cle = "projets", ')
LOC = 'gNav.Metier = "locaux"'
# sous-titre de la tuile : LocTuile() de A, chiffres de la dernière lecture du tableau ; vide avant la première ouverture (colBU de la
# garde n'a pas les colonnes des totaux : CONSIGNE_TR T24, 08 h 18)
TUILE_SOUS = 'If(IsBlank(LocTuile()), "Surfaces, remplissage, risques · tout le groupe", LocTuile())'
TUILE = [  # (contrôle, propriété, valeur) ; seule la tuile change, et seulement pour le métier Locaux
    ('pol_rectTdb', 'BorderColor', f'=If({LOC}, gPal.AccentTexte, gPal.TraitFort)'),
    ('pol_rectTdb', 'BorderStyle', f'=If({LOC}, BorderStyle.Solid, BorderStyle.Dashed)'),
    ('pol_rectTdb', 'AccessibleLabel', f'=If({LOC}, "", "Tableau de bord, en préparation")'),
    # trois lignes de sous-titre quand A ajoute « calcul de la nuit manquant » (M1-R13) : la tuile grandit de 12 px vers le bas
    ('pol_rectTdb', 'Height', f'=If({LOC}, 76, 64)'),
    ('pol_imgTdb', 'Y', f'=If({LOC}, 707, 701)'),
    ('pol_imgTdb', 'Image', f'=IcoSvg("pilotage", If({LOC}, gPal.HxAccentTexte, gPal.HxEncre2), false)'),
    ('pol_lblTdb', 'Text', f'=If({LOC}, "Tableau de bord des locaux", "Tableau de bord")'),
    ('pol_lblTdb', 'FontWeight', f'=If({LOC}, FontWeight.Semibold, FontWeight.Normal)'),
    ('pol_rectTdbPrep', 'Visible', f'=!({LOC})'),
    ('pol_lblTdbPrep', 'Text', f'=If({LOC}, {TUILE_SOUS}, "En préparation")'),
    ('pol_lblTdbPrep', 'X', f'=If({LOC}, 1110, 1124)'),
    ('pol_lblTdbPrep', 'Y', f'=If({LOC}, 709, 714)'),
    ('pol_lblTdbPrep', 'Width', f'=If({LOC}, 200, 200)'),
    ('pol_lblTdbPrep', 'Height', f'=If({LOC}, 46, 20)'),
    ('pol_lblTdbPrep', 'Size', f'=If({LOC}, 9, 10)'),
    ('pol_lblTdbPrep', 'VerticalAlign', f'=If({LOC}, VerticalAlign.Top, VerticalAlign.Middle)'),
    ('pol_lblTdbPrep', 'PaddingTop', f'=If({LOC}, 0, 5)'),
    ('pol_lblTdbPrep', 'PaddingBottom', f'=If({LOC}, 0, 5)'),
]


def ecran(nom, yaml_txt):
    """Retouches : le rail (piloté par MenuMetiers) de chaque écran qui en a un, et la tuile de Scr_Pole. Rien d'autre."""
    for n in (ECRAN,) + VARS + FX:
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom de B déjà pris ({n})'
    assert f'- {P}_' not in yaml_txt, f'{nom} : préfixe {P}_ déjà utilisé'
    y = yaml_txt
    rails = re.findall(r'^\s*- (\w+)_galRail:$', y, re.M)
    if rails:
        (pre,) = rails
        assert y.count(CHOIX_RAIL) == 2, f'{nom} : choix du rail ({y.count(CHOIX_RAIL)})'
        y = y.replace(CHOIX_RAIL, CHOIX_RAIL_TB)
        for g in (f'{pre}_galRail', f'{pre}_galRailOuvert'):
            L = y.split('\n')
            d, f, ind = _bloc(L, g)
            hs = [i for i in range(d, f) if L[i].strip() == 'Height: =384' and len(L[i]) - len(L[i].lstrip()) == ind + 6]
            assert len(hs) == 1, f'{nom} : hauteur de {g}'
            L[hs[0]] = L[hs[0]].replace('=384', '=432')              # 9 entrées de 48 px (Tableau de bord sous Locaux)
            y = '\n'.join(L)
    if nom == 'Scr_Pole':
        for c, k, v in TUILE:
            y = _prop(y, c, k, _nav(v))
        y = _insere_apres(y, 'pol_lblTdbPrep', [
            {'pol_imgTdbSuite': img('=IcoSvg("suivant", gPal.HxAccentTexte, false)', 1318, 710, 16, 16, Visible=f'={LOC}')},
            {'pol_btnTdb': bouton(1062, 680, 284, 76, '=Set(gMsg, ""); '
                                  'Navigate(Scr_LocauxTB, ScreenTransition.None)',
                                  '="Tableau de bord des locaux, " & If(IsBlank(gLoc.Site), "tout le groupe", "rouvert sur " & gLoc.Site & If(IsBlank(gLoc.Bloc), "", '
                                  '" bloc " & gLoc.Bloc)) & " : " & ' + TUILE_SOUS,
                                  HoverFill=miha.SURVOL, PressedFill=miha.APPUI, Visible=f'={LOC}')}], _nav)
    return y


# ====================================================================== pièces communes
def lien(nom, x, y, w, h, texte, onselect, label, taille=10, align='Align.Left', **vis):
    serre = dict(PaddingTop='=0', PaddingBottom='=0') if h < 24 else {}
    return [{f'{P}_lbl{nom}': lbl(texte, x, y, w, h, taille, '=gPal.AccentTexte', Underline='=true', Align=f'={align}', Wrap='=false',
                                  PaddingRight='=0', **serre, **vis)},
            {f'{P}_btn{nom}': bouton(x, y, w, h, onselect, label, HoverFill=miha.SURVOL, PressedFill=miha.APPUI, **vis)}]


def btn_cadre(nom, x, y, w, h, texte, onselect, label, ico, ico_coul='gPal.HxAccentTexte', **vis):
    return [{f'{P}_btn{nom}': bouton(x, y, w, h, onselect, label, BorderColor=f'={BORD}', BorderThickness='=1', **vis)},
            {f'{P}_img{nom}': img(f'=IcoSvg("{ico}", {ico_coul}, false)', x + 12, y + (h - 16) // 2, 16, 16, **vis)},
            {f'{P}_lbl{nom}': lbl(texte, x + 34, y, w - 42, h, 11, '=gPal.Encre', Wrap='=false', PaddingRight='=0', **vis)}]


def gal(nom, items, x, y, w, h, ts, tpl, horiz=False, **kw):
    p = {'Items': items, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}', 'TemplateSize': f'={ts}', 'TemplatePadding': '=0',
         'ShowScrollbar': '=false' if horiz else '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0'}
    p.update(kw)
    return {nom: C('Gallery@2.15.0', p, tpl, 'Horizontal' if horiz else 'Vertical')}


def entete():
    fil = [('"Locaux"', '=Set(gNav, Patch(gNav, {Metier: "locaux"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
           ('"Tableau de bord"', '=' + ALLER_GROUPE),
           (f'Switch({NIV}, "groupe", "Total HELORA", "site", LocSite(gLoc.Site).Nom, LocSite(gLoc.Site).Nom & " · bloc " & gLoc.Bloc)', None)]
    ch = T.entete(P, fil)
    (c,) = [c for nom, c in T20._tous(ch) if nom == f'{P}_imgMetier']
    c['Properties']['Image'] = '=IcoMetier("locaux", "locaux", "#FFFFFF", gPal.HxChaudSurMarque)'   # emblème Locaux, quel que soit gNav
    return ch


def rail():
    """Rail commun (miha_t12.rail) : l'entrée « Tableau de bord » est l'entrée active ; un métier ramène au choix du pôle (comme le
    rail du module Projets, rounds/T20/F/t20.py) ; Projets ouvre le pilotage ; Documents et Éléments : message « en préparation »."""
    ch = T.rail(P, 'true', False)
    actif = 'ThisItem.Cle = gNav.Metier'
    n = 0
    choix = ('=Set(gRail, false); If(ThisItem.Cle = "tdblocaux", false, ThisItem.Cle = "projets", Set(gMsg, ""); '
             'Navigate(Scr_Projets, ScreenTransition.None), !ThisItem.Site, Set(gMsg, ThisItem.Titre & " s\'ouvrira directement, sans '
             'choix de pôle ni de site. En préparation."), Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); '
             'Navigate(Scr_Pole, ScreenTransition.None))')
    for nom, c in T20._tous(ch):
        p = c['Properties']
        for k, v in list(p.items()):
            if nom in (f'{P}_btnRailM', f'{P}_btnRailO') and k == 'OnSelect':
                assert v == T.choix_metier(False), (nom, v[:80])
                p[k] = choix
            elif isinstance(v, str) and actif in v:
                n += v.count(actif)
                p[k] = v.replace(actif, 'ThisItem.Cle = "tdblocaux"').replace('", métier actuel"', '", écran actuel"')
        if nom in (f'{P}_galRail', f'{P}_galRailOuvert'):
            p['Height'] = '=432'
    assert n == 10, f'rail : {n} marques de l\'entrée active'
    return ch


# ====================================================================== haut de l'écran
def haut():
    alerte = f'({LU} && !IsBlank(LocCalcAlerte())) || {GARDE}'
    ch = [
        {f'{P}_lblTitre': lbl('="Tableau de bord des locaux"', TX, 62, 620, 36, 21, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1',
                              Wrap='=false')},
        # fraîcheur : la date du calcul de la nuit, ou l'alerte (relire, calcul manquant, dates mêlées, jamais calculé) à la même place ;
        # relecture en échec, chiffres gardés : la phrase de A (LocStatut, « Relecture impossible… gardés »), sur deux lignes au plus
        {f'{P}_imgAlerte': img('=IcoSvg("alerte", gPal.HxAlerte, false)', TX, 104, 14, 14, Visible='=' + alerte)},
        {f'{P}_lblSous': lbl(f'=If({GARDE}, LocStatut(), gLocEtat = "erreur", "Totaux de la nuit : lecture impossible", !({PRET}), '
                             '"Totaux de la nuit : lecture en cours…", !IsBlank(LocCalcAlerte()), LocCalcAlerte(), '
                             'LocCalcTexte() & " par le calcul automatique de la nuit · locaux existants de l\'inventaire (HEL-ISE)")',
                             f'If({alerte}, {TX + 20}, {TX})', 100, 960, f'If({GARDE}, 30, 22)', f'If({GARDE}, 9, 10)',
                             f'=If({alerte}, gPal.Alerte, gPal.Encre2)', Wrap=f'={GARDE}', VerticalAlign='=VerticalAlign.Top',
                             PaddingTop='=2', PaddingBottom='=0', Live='=Live.Polite')},
        # lecture de la liste (A : gLocLu) et Relire, au bout de la ligne, comme « Liste lue le … · Relire » des écrans Projets
        {f'{P}_lblLu': lbl(f'=If(gLocEtat = "lecture", "Lecture en cours…", {GARDE}, "Relecture impossible", gLocEtat = "erreur", "Lecture impossible", '
                           'IsBlank(gLocLu), "Liste non lue", "Liste lue à " & Text(gLocLu, "hh:mm"))', 1100, 102, 192, 20, 9,
                           '=If(gLocEtat = "erreur", gPal.Danger, gPal.Encre2)',
                           Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
    ] + lien('Relire', 1296, 102, 54, 20, '="Relire"', '=' + RELIRE,
             '="Relire la liste Helora - Business Units (totaux de la nuit) et le journal des locaux"', taille=9, align='Align.Right',
             Visible='=gLocEtat <> "lecture"')
    nv = f'CountRows({VERIF})'
    ch += btn_cadre('Verifier', 1000, 62, 214, 36, f'="Données à vérifier" & If({LU}, "  " & {nv}, "")',
                    '=UpdateContext({locLtbPanneau: If(locLtbPanneau = "verifier", "", "verifier")})',
                    f'="Données à vérifier" & If({LU}, ", " & {nv} & " points", "") & If(locLtbPanneau = "verifier", ", ouvertes", "")',
                    'alerte', ico_coul=f'If({LU} && {nv} > 0, gPal.HxAlerte, gPal.HxEncre2)',
                    Fill='=If(locLtbPanneau = "verifier", gPal.Actif, gPal.Transparent)')
    # Imprimer (Anand, 10/12 08 h 30) : l'écran tel qu'affiché, mise en garde comprise
    imp = btn_cadre('Imprimer', 870, 62, 122, 36, '="Imprimer"', '=Print()', '="Imprimer le tableau affiché"', 'x_imprimer')
    imp[1][f'{P}_imgImprimer']['Properties']['Image'] = '=Ico2C("x_imprimer", gPal.HxAccentTexte, gPal.HxChaud)'  # icône à deux tons des écrans d'impression
    ch += imp
    ch += btn_cadre('Methode', 1222, 62, 128, 36, '="Méthode"', '=UpdateContext({locLtbPanneau: If(locLtbPanneau = "methode", "", "methode")})',
                    '="Méthode : règles de calcul" & If(locLtbPanneau = "methode", ", ouverte", "")', 'info',
                    Fill='=If(locLtbPanneau = "methode", gPal.Actif, gPal.Transparent)')
    return ch


# ====================================================================== tableau des sites (gauche)
def tableau():
    """Tableau des sites, grille du pilotage par hôpital : nom (code · ville) | locaux (blocs) | surface connue (mesurés / locaux) |
    remplissage (jauge, %, champs r/a). Colonnes (relatives au tableau) : nom 16..150, locaux 150..214, surface 218..352,
    jauge 358..388, % 388..456, fraction du remplissage 356..456."""
    sel = 'gLoc.Site = ThisItem.Site'
    xn, wn = 146, 60
    xm, wm = 210, 142
    xj = 358
    xp, wp = 388, TW - 16 - 388
    xf, wf = 356, TW - 16 - 356

    def ligne(pre, a, y0, h, nom_fx, sous_fx, blocs_fx, vis=None):
        v = {} if vis is None else {'Visible': vis}
        vide = f'{a}.NSurf = 0'
        return [
            {f'{P}_lbl{pre}Nom': lbl(nom_fx, 16 + y0[0], y0[1] + 4, 130, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                                     PaddingRight='=0')},
            {f'{P}_lbl{pre}Sous': lbl(sous_fx, 16 + y0[0], y0[1] + 25, 130, 18, 9, '=gPal.Encre2', Wrap='=false', PaddingRight='=0')},
            # étages non calculés (A : LocNonCalc) : aucun 0 affirmé (M1-R4, R5) ; un compte partiel en couleur d'alerte, la portée en info-bulle
            {f'{P}_lbl{pre}N': lbl(f'=If(LocNonCalc({a}) && {a}.N = 0, "non calculé", LocNb({a}.N))', xn + y0[0] - 40, y0[1] + 2, wn + 40, 24,
                                   f'If(LocNonCalc({a}) && {a}.N = 0, 9, 13)', f'=If(LocNonCalc({a}), gPal.Alerte, gPal.Encre)', '=FontWeight.Semibold',
                                   Align='=Align.Right', Wrap='=false', PaddingRight='=0', Tooltip=f'=LocCalcPortee({a})', **v)},
            {f'{P}_lbl{pre}Blocs': lbl(blocs_fx, xn + y0[0], y0[1] + 25, wn, 18, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                                       PaddingRight='=0', **v)},
            {f'{P}_lbl{pre}M2': lbl(f'=LocSurface({a})', xm + y0[0], y0[1] + 4, wm, 22, f'If({vide}, 9, 11)', f'=If({vide}, gPal.Encre2, gPal.Encre)',
                                    Align='=Align.Right', Wrap='=false', PaddingRight='=0', Italic=f'={vide}', **v)},
            {f'{P}_lbl{pre}M2N': lbl(f'=LocFraction({a}.NSurf, {a}.N)', xm + y0[0], y0[1] + 25, wm, 18, 9, '=gPal.Encre2', Align='=Align.Right',
                                     Wrap='=false', PaddingRight='=0', **v)},
            {f'{P}_rect{pre}J': rect(xj + y0[0], y0[1] + 15, 30, 4, '=gPal.Trait', Visible=f'={a}.CA > 0' + ('' if vis is None else f' && {vis[1:]}'))},
            {f'{P}_rect{pre}JV': rect(xj + y0[0], y0[1] + 15, f'RoundDown(30 * {a}.CR / Max({a}.CA, 1), 0)', 4, '=gPal.AccentTexte',
                                      Visible=f'={a}.CA > 0' + ('' if vis is None else f' && {vis[1:]}'))},
            {f'{P}_lbl{pre}Pct': lbl(f'=LocRemplissage({a})', xp + y0[0], y0[1] + 4, wp, 22, f'If({a}.CA = 0 || LocNonCalc({a}) && {a}.CR = 0, 9, 11)',
                                     f'=If({a}.CA = 0 || LocNonCalc({a}) && {a}.CR = 0, gPal.Encre2, gPal.Encre)', '=FontWeight.Semibold',
                                     Align='=Align.Right', Wrap='=false', PaddingRight='=0', **v)},
            {f'{P}_lbl{pre}PctN': lbl(f'=LocFraction({a}.CR, {a}.CA)', xf + y0[0], y0[1] + 25, wf, 18, 9, '=gPal.Encre2', Align='=Align.Right',
                                      Wrap='=false', PaddingRight='=0', **v)},
        ]
    tpl = [
        {f'{P}_rectSiteFond': rect(0, 0, TW, RH, f'=If({sel}, gPal.Selection, gPal.Transparent)')},
        {f'{P}_rectSiteBarre': rect(0, 0, 3, RH, f'=If({sel}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_rectSiteLigne': rect(0, RH - 1, TW, 1, '=gPal.Ligne')},
    ] + ligne('Site', 'ThisItem', (0, 0), RH, '=ThisItem.Nom',
              # ville : champ TLoc.Ville de A (D6), calculé une fois dans LocCharger ; plus de LookUp par ligne (D-B2 de C)
              '=ThisItem.Site & If(ThisItem.SiteId = 0, " · hors Liste des sites", IsBlank(ThisItem.Ville), "", " · " & ThisItem.Ville)',
              '=ThisItem.NbBlocsAvec & If(ThisItem.NbBlocsAvec > 1, " blocs", " bloc")') + [
        {f'{P}_btnSite': bouton(0, 0, TW, RH, '=' + aller_site('ThisItem.Site'), f'=LocLibelle(ThisItem) & If({sel}, ", affiché à droite", "")',
                                HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]
    yf = f'{TY + 41} + {P}_galSites.AllItemsCount * {RH}'     # ligne repliée des sites sans local, sous les sites
    tpl_vide = [
        {f'{P}_rectVideFond': rect(0, 0, TW, 30, f'=If({sel}, gPal.Selection, gPal.Transparent)')},
        {f'{P}_lblVideNom': lbl('=ThisItem.Nom & If(ThisItem.Nom <> ThisItem.Site, " · " & ThisItem.Site, "")', 32, 0, 250, 30, 10, '=gPal.Encre',
                                Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblVideSous': lbl('=NomPole(ThisItem.Pole) & " · " & ThisItem.NbBlocs & If(ThisItem.NbBlocs > 1, " blocs", " bloc")',
                                 250, 0, TW - 266, 30, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_btnVide': bouton(0, 0, TW, 30, '=' + aller_site('ThisItem.Site'),
                                f'=ThisItem.Nom & ", " & NomPole(ThisItem.Pole) & ", aucun local existant" & If({sel}, ", affiché à droite", "")',
                                HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]
    gsel = 'IsBlank(gLoc.Site)'
    g = 'LocGroupe()'
    ty_tot = TY + TH - RH
    tot = ligne('Tot', g, (TX, ty_tot), RH, f'=Coalesce({g}.Nom, "Total HELORA")', f'=If({CHIF}, {g}.NbSitesAvec & " sites avec locaux", "")',
                f'={g}.NbBlocsAvec & " blocs"', vis=f'={CHIF}')
    for it in tot:                                   # avant la lecture : « … » ; sans calcul : « non calculé » (M1-R4 : « — » = aucun local)
        for n, c in it.items():
            if n == f'{P}_lblTotN':
                pr = c['Properties']
                pr.pop('Visible')
                pr['Text'] = f'=If({CHIF} && !(LocNonCalc({g}) && {g}.N = 0), LocNb({g}.N), gLocEtat = "lecture", "…", {LU}, "non calculé", "non lu")'
                pr['Size'] = f'=If({CHIF} && !(LocNonCalc({g}) && {g}.N = 0), 13, 9)'
                pr['Color'] = f'=If(!({CHIF}), gPal.Encre2, LocNonCalc({g}), gPal.Alerte, gPal.Encre)'
                pr['FontWeight'] = f'=If({CHIF}, FontWeight.Semibold, FontWeight.Normal)'
                pr['Italic'] = f'=!({CHIF})'
    return [
        {f'{P}_rectTab': rect(TX, TY, TW, TH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblTabH1': lbl('="Site"', TX + 16, TY, 130, 40, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblTabH2': lbl('="Locaux" & Char(10) & "existants"', TX + xn, TY + 2, wn, 36, 9, '=gPal.Encre2', Align='=Align.Right',
                              PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_lblTabH3': lbl('="Surface connue" & Char(10) & "mesurés / locaux"', TX + xm, TY + 2, wm, 36, 9, '=gPal.Encre2', Align='=Align.Right',
                              PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_lblTabH4': lbl('="Remplissage" & Char(10) & "remplis / total"', TX + xf, TY + 2, wf, 36, 9, '=gPal.Encre2',
                              Align='=Align.Right', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_rectTabSep': rect(TX, TY + 40, TW, 1, '=gPal.Trait')},
        gal(f'{P}_galSites', '=LocSitesAvec("")', TX, TY + 41, TW, f'Min(CountRows(Self.AllItems), 8) * {RH}', RH, tpl,
            ShowScrollbar='=false', Visible=f'={CHIF}', AccessibleLabel='="Sites avec des locaux existants, du plus grand au plus petit"'),
        # sites des Business Units sans aucun local « Oui » : une ligne repliée (M1-13, M2-7 : montrés, jamais cachés)
        {f'{P}_rectSansFond': rect(TX + 1, yf, TW - 2, 40, '=gPal.Inactif', Visible=f'={CHIF}')},
        {f'{P}_lblSans': lbl('=CountRows(LocSitesSans("")) & " sites sans local existant"', TX + 16, yf, 300, 22, 11, '=gPal.Encre',
                             '=FontWeight.Semibold', Wrap='=false', Visible=f'={CHIF}')},
        {f'{P}_lblSansSous': lbl('="aucun local existant dans l\'inventaire"', TX + 16, f'{yf} + 20', 340, 18, 9,
                                 '=gPal.Encre2', Wrap='=false', Visible=f'={CHIF}')},
        {f'{P}_lblSansVoir': lbl('=If(locLtbSans, "Masquer", "Afficher")', TX + TW - 96, yf, 80, 40, 10, '=gPal.AccentTexte', Underline='=true',
                                 Align='=Align.Right', Wrap='=false', PaddingRight='=0', Visible=f'={CHIF}')},
        {f'{P}_btnSans': bouton(TX + 1, yf, TW - 2, 40, '=UpdateContext({locLtbSans: !locLtbSans})',
                                '=CountRows(LocSitesSans("")) & " sites sans local existant, liste " & If(locLtbSans, "affichée. Masquer", "repliée. Afficher")',
                                HoverFill=miha.SURVOL, PressedFill=miha.APPUI, Visible=f'={CHIF}')},
        gal(f'{P}_galSans', '=LocSitesSans("")', TX + 1, f'{yf} + 40', TW - 2, f'Max(0, {ty_tot - 1} - ({yf} + 40))', 30, tpl_vide,
            Visible=f'={CHIF} && locLtbSans', AccessibleLabel='="Sites sans local existant"'),
        # replié : le périmètre, calculé par A (sites structurés dans les BU sur les sites actifs de la Liste des sites, M2-14)
        {f'{P}_lblPerim': lbl('=LocPerimetre()', TX + 16, f'{yf} + 48', TW - 32, 40, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                              PaddingTop='=0', Visible=f'={CHIF} && !locLtbSans')},
        # total du groupe, toujours visible en bas (comme Total HELORA du pilotage)
        {f'{P}_rectTotFond': rect(TX + 1, ty_tot, TW - 2, RH - 1, f'=If({gsel}, gPal.Selection, gPal.Transparent)')},
        {f'{P}_rectTotBarre': rect(TX + 1, ty_tot, 3, RH - 1, f'=If({gsel}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_rectTotSep': rect(TX, ty_tot, TW, 1, '=gPal.TraitFort')},
    ] + tot + [
        {f'{P}_btnTot': bouton(TX + 1, ty_tot, TW - 2, RH - 1, '=' + ALLER_GROUPE,
                               f'=If({CHIF}, LocLibelle({g}), "Total HELORA") & If({gsel}, ", affiché à droite", "")',
                               HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]


# ====================================================================== panneau de droite : en-tête, chiffres, onglets
def panneau_haut():
    a = 'LocPortee()'
    # D : deux lignes au plus ; Al : détail en couleur d'alerte ; Tip : info-bulle (détail par champ, M2-P6)
    kpi = (f'=With({{a: {a}, e: LocCalcEtat()}}, Table('
           '{L: "Locaux existants", V: LocNb(a.N), D: Switch(a.Niveau, "groupe", "dans " & a.NbSitesAvec & " sites · " & a.NbBlocsAvec & " blocs", '
           '"site", If(a.N = 0, LocPluriel(a.NbBlocs, "bloc", "blocs") & " · " & LocPluriel(a.NbEtages, "étage", "étages") & " sans local", '
           'LocPluriel(a.NbBlocsAvec, "bloc", "blocs") & " · " & LocPluriel(a.NbEtagesAvec, "étage", "étages") & " avec des locaux"), '
           'LocPluriel(a.NbEtages, "étage", "étages") & If(a.NbEtagesAvec < a.NbEtages, " · " & a.NbEtagesAvec & " avec des locaux", "")), '
           'Vide: a.N = 0, Al: false, Tip: ""}, '
           '{L: "Surface connue", V: If(a.NSurf = 0, LocSurface(a), LocM2(a.M2)), D: LocSurfaceCouv(a), Vide: a.NSurf = 0, Al: false, Tip: ""}, '
           '{L: "Remplissage des fiches", V: LocRemplissage(a), D: Substitute(Substitute(LocRemplCouv(a), " réponses à confirmer", " à confirmer"), '
           '" · ", Char(10)), Vide: a.CA = 0, Al: a.Unif > 0, '
           'Tip: Concat(LocChamps(a), Annonce, Char(10))}, '
           '{L: "Calcul des totaux", V: If(IsBlank(a.CalcMax), "jamais calculé", Text(a.CalcMax, "dd/mm/yyyy")), '
           f'D: If({GARDE}, "lus à " & Text(gLocLu, "hh:mm") & " · relecture impossible", '
           'If(IsBlank(a.CalcMax), "", "à " & Text(a.CalcMax, "hh:mm") & " · ") & If(!IsBlank(LocCalcPortee(a)), If(LocNonCalc(a), '
           'LocPluriel(a.NonCalc, "étage non calculé", "étages non calculés"), "calcul plus ancien ici"), '
           'Switch(e, "ok", "calcul de la nuit", "manque", "calcul manquant", "relire", "lecture à relire", "ecart", "dates mêlées", "aucune date"))), '
           f'Vide: IsBlank(a.CalcMax), Al: e <> "ok" || !IsBlank(LocCalcPortee(a)) || {GARDE}, Tip: ""}}))')
    tpl_kpi = [
        {f'{P}_rectKpiSep': rect(0, 10, 1, KH - 20, '=gPal.Trait')},
        {f'{P}_lblKpiL': lbl('=ThisItem.L', 16, 5, 176, 16, 9, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0')},
        # chiffres gardés après une relecture en échec : estompés (contrat v3, M2-P12)
        {f'{P}_lblKpiV': lbl('=ThisItem.V', 16, 20, 178, 24, 'If(ThisItem.Vide, 11, 15)', f'=If(ThisItem.Vide || {GARDE}, gPal.Encre2, gPal.Encre)',
                             '=FontWeight.Semibold', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Italic='=ThisItem.Vide',
                             Tooltip='=ThisItem.Tip')},
        {f'{P}_lblKpiD': lbl('=ThisItem.D', 16, 44, 178, 30, 9, '=If(ThisItem.Al, gPal.Alerte, gPal.Encre2)', VerticalAlign='=VerticalAlign.Top',
                             PaddingTop='=0', PaddingBottom='=0', Tooltip='=ThisItem.Tip')},
    ]
    sel = 'gLtbVue = ThisItem.Cle'
    tpl_ong = [
        {f'{P}_lblOng': lbl('=ThisItem.Lib', 0, 0, 120, 32, 11, f'=If({sel}, gPal.Encre, gPal.Encre2)',
                            f'=If({sel}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', Wrap='=false', PaddingRight='=0')},
        {f'{P}_rectOng': rect(10, 30, 100, 2, f'=If({sel}, gPal.AccentTexte, gPal.Transparent)')},
        {f'{P}_btnOng': bouton(0, 0, 120, 32, '=Set(gLtbVue, ThisItem.Cle); UpdateContext({locLtbPanneau: ""}); ' + LIRE_VUE,
                               f'="Onglet " & ThisItem.Lib & If({sel}, ", affiché", "")', HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]
    titre = f'Switch({NIV}, "groupe", Coalesce(LocGroupe().Nom, "Total HELORA"), "site", {a}.Nom, LocSite(gLoc.Site).Nom & " · bloc " & gLoc.Bloc)'
    sous = (f'With({{a: {a}}}, Switch(a.Niveau, "groupe", LocNb(a.N) & " locaux existants · " & a.NbSitesAvec & " sites et " & a.NbBlocsAvec & '
            '" blocs avec des locaux · clic sur un site : ses blocs", '
            '"site", a.Site & If(a.SiteId = 0, " · hors Liste des sites", IsBlank(a.Ville), "", " · " & a.Ville) & '
            '" · " & Coalesce(LookUp(colPoles, Title = a.Pole, Description), NomPole(a.Pole)) & '
            '" · " & LocNb(a.NbBlocsAvec) & " sur " & LocPluriel(a.NbBlocs, "bloc", "blocs") & If(a.NbBlocsAvec > 1, " ont", " a") & '
            '" des locaux", '
            '"Bloc " & a.Bloc & " · " & a.NbEtages & " étages · clic sur un étage : l\'étage s\'ouvre"))')
    haut_vis = f'{CHIF}'
    fermer = f'Switch({NIV}, "bloc", Set(gLoc, Patch(gLoc, {{Bloc: ""}})); Set(gLtbVue, LtbVueDe("site", gLtbVue)), {ALLER_GROUPE})'
    coupe = (f'If({NIV} = "bloc", {vers_coupe("LocPortee()")}, {vers_coupe("LocPortee()", bloc=False)})')
    return [
        {f'{P}_rectPan': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1')},
        {f'{P}_lblPanT': lbl('=' + titre, PX + 18, PY + 10, 520, 30, 15, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                             Wrap='=false', Live='=Live.Polite', Visible='=' + haut_vis)},
        {f'{P}_lblPanS': lbl('=' + sous, PX + 18, PY + 40, PW - 36, 20, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0',
                             Visible='=' + haut_vis)},
    ] + btn_cadre('Coupe', PX + PW - 64 - 170, PY + 10, 164, 32, '="Ouvrir la coupe"', '=' + coupe,
                  f'="Ouvrir la coupe de " & LocSite(gLoc.Site).Nom & If({NIV} = "bloc", ", bloc " & gLoc.Bloc & " choisi", "")', 'locaux',
                  Visible=f'={haut_vis} && {NIV} <> "groupe"') + [
        {f'{P}_imgFermer': img('=IcoSvg("fermer", gPal.HxEncre, false)', PX + PW - 52, PY + 10, 32, 32, PaddingTop='=8', PaddingBottom='=8',
                               PaddingLeft='=8', PaddingRight='=8', Visible=f'={haut_vis} && {NIV} <> "groupe"')},
        {f'{P}_btnFermer': bouton(PX + PW - 52, PY + 10, 32, 32, '=' + fermer,
                                  f'=If({NIV} = "bloc", "Revenir au site " & LocSite(gLoc.Site).Nom, "Revenir au groupe")',
                                  Tooltip=f'=If({NIV} = "bloc", "Revenir au site", "Revenir au groupe")', Visible=f'={haut_vis} && {NIV} <> "groupe"', HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
        {f'{P}_rectKpiH': rect(PX, PY + 68, PW, 1, '=gPal.Trait', Visible='=' + haut_vis)},
        gal(f'{P}_galKpi', kpi, PX + 1, PY + 69, PW - 2, KH, 197, tpl_kpi, horiz=True, Visible='=' + haut_vis,
            AccessibleLabel='="Chiffres de la portée affichée"'),
        {f'{P}_rectKpiB': rect(PX, PY + 69 + KH, PW, 1, '=gPal.Trait', Visible='=' + haut_vis)},
        gal(f'{P}_galOng', f'=Sort(Filter(LtbOnglets, Niv = {NIV}), Ordre)', PX + 10, PY + 75 + KH, 620, 32, 120, tpl_ong, horiz=True,
            Visible=f'={haut_vis} && !LtbSiteVide()', AccessibleLabel='="Onglets du panneau"'),
        {f'{P}_rectOngSep': rect(PX, PY + 107 + KH, PW, 1, '=gPal.Trait', Visible=f'={haut_vis} && !LtbSiteVide()')},
    ]


# ====================================================================== vue « lieux » : sites, blocs ou étages, avec leurs risques
def cellule(cle, x, w, champ, icone=True):
    """Case de risque (A : Cellule, Etat, RepNet, AConf, Detail) : l'icône d'alerte et le mot, jamais la couleur seule (M1-3) ; « vide »,
    « non calculé » et « — » en italique, discrets. Réponses « à confirmer » séparées (contrat v3, M1-R7) : la Cellule de A se lit
    sur deux lignes, « 1 sur 1 » puis « + 382 à confirmer », ou « 382 » puis « à confirmer » quand toutes les réponses sont à confirmer
    (CON) ; la 2e ligne en couleur d'alerte. Detail en info-bulle ; la phrase entière de A (Annonce) dans le nom accessible de la ligne."""
    out = []
    dx = 16 if icone else 0
    r = f'ThisItem.{champ}'
    if icone:
        out.append({f'{P}_img{cle}': img('=IcoSvg("alerte", gPal.HxAlerte, false)', x, 5, 13, 13, Visible=f'={r}.Etat = "oui"')})
    vide = f'{r}.Etat in ["vide", "sansobjet", "aucun", "noncalc"]'
    out.append({f'{P}_lbl{cle}': lbl(f'=First(Split(Substitute({r}.Cellule, " à confirmer", ""), " · ")).Value', x + dx, 2, w - dx, 20,
                                     f'If({r}.Etat = "noncalc", 9, 10)',
                                     f'=If({vide}, gPal.Encre2, gPal.Encre)', f'=If({r}.Etat = "oui", FontWeight.Semibold, FontWeight.Normal)',
                                     Italic=f'={vide}', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0',
                                     Tooltip=f'={r}.Detail')})
    out.append({f'{P}_lbl{cle}C': lbl(f'=If({r}.RepNet > 0, "+ " & LocNb({r}.AConf) & " ", "") & "à confirmer"', x + dx, 21, w - dx, 16, 9,
                                      '=gPal.Alerte', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0',
                                      Visible=f'={r}.AConf > 0', Tooltip=f'={r}.Detail')})
    return out


CONST_H = 46                                # constat daté du site : trois lignes de 9 pt
CONST_VIS = f'{NIV} = "site" && !IsEmpty({CONSTATS})'


def constats(y, v, nom='Const'):
    """Constats datés du site affiché (A, colLocDefauts, Le renseigné ; M1-R9) : le premier en entier (il commence par « Constat du
    jj/mm/aaaa, non recalculé : »), les suivants comptés et renvoyés à « Données à vérifier »."""
    vis = f'{v} && {CONST_VIS}'
    secu = f'First({CONSTATS}).Famille = "sécurité"'
    return [
        {f'{P}_img{nom}': img(f'=IcoSvg(If({secu}, "alerte", "info"), If({secu}, gPal.HxAlerte, gPal.HxEncre2), false)', PX + 18, f'{y} + 1', 14, 14,
                              Visible=vis)},
        {f'{P}_lbl{nom}': lbl(f'=First({CONSTATS}).Texte & With({{n: CountRows({CONSTATS})}}, If(n > 1, " (+ " & LocPluriel(n - 1, "autre constat", '
                              '"autres constats") & " : « Données à vérifier »)", ""))', PX + 40, y, PW - 58, CONST_H, 9, '=gPal.Encre',
                              VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0', Visible=vis)},
    ]


def vue_lieux():
    items = (f'=AddColumns(Switch({NIV}, "groupe", LocSitesAvec(""), "site", LocBlocs(gLoc.Site), LocEtages(gLoc.Site, gLoc.Bloc)), '
             'Am, LocRisque(ThisRecord, "amiante"), Pd, LocRisque(ThisRecord, "dangereux"), Rx, LocRisque(ThisRecord, "rx"), Rf, LocRF(ThisRecord))')
    c = COL
    vide_m2 = 'ThisItem.NSurf = 0'
    annonce = ('LocLibelle(ThisItem) & ". " & ThisItem.Am.Annonce & ". " & ThisItem.Pd.Annonce & ". " & ThisItem.Rx.Annonce & ". " & ThisItem.Rf.Annonce & ". " & '
               'Switch(ThisItem.Niveau, "site", "Voir ses blocs", "bloc", "Voir ses étages", "Ouvrir l\'étage")')
    tpl = [
        {f'{P}_rectLieuLigne': rect(0, LH - 1, PW - 2, 1, '=gPal.Ligne')},
        {f'{P}_lblLieu1': lbl('=If(ThisItem.Niveau = "site", ThisItem.Site, ThisItem.Nom)', c['lieu'][0], 2, c['lieu'][1], 20, 11, '=gPal.Encre',
                              '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblLieu2': lbl('=Switch(ThisItem.Niveau, "site", ThisItem.Nom, "bloc", ThisItem.NbEtages & If(ThisItem.NbEtages > 1, " étages", " étage"), '
                              'If(IsBlank(ThisItem.Rang), "niveau illisible", EtageHumain(ThisItem.Etage)))', c['lieu'][0], 21, c['lieu'][1], 16, 9,
                              '=gPal.Encre2', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblLieuN': lbl('=If(LocNonCalc(ThisItem) && ThisItem.N = 0, "non calculé", LocNb(ThisItem.N))', c['n'][0] - 30, 2, c['n'][1] + 30, 20,
                              'If(LocNonCalc(ThisItem) && ThisItem.N = 0, 9, 10)',
                              '=If(LocNonCalc(ThisItem), gPal.Alerte, ThisItem.N = 0, gPal.Encre2, gPal.Encre)', '=FontWeight.Semibold',
                              Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0',
                              Tooltip='=LocCalcPortee(ThisItem)')},
        # M2-P2 : « non renseignée » seul (l'en-tête de colonne dit « Surface connue ») ; la phrase entière de A reste dans le nom accessible
        {f'{P}_lblLieuM2': lbl('=Substitute(LocSurface(ThisItem), "surface non renseignée", "non renseignée")', c['m2'][0], 2, c['m2'][1], 20,
                               f'If({vide_m2}, 9, 10)', f'=If({vide_m2}, gPal.Encre2, gPal.Encre)',
                               Italic=f'={vide_m2}', Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblLieuM2N': lbl('=If(ThisItem.N = 0, "", LocFraction(ThisItem.NSurf, ThisItem.N))', c['m2'][0], 21, c['m2'][1], 16, 9, '=gPal.Encre2',
                                Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblLieuPct': lbl('=LocRemplissage(ThisItem)', c['pct'][0], 'If(ThisItem.Unif > 0, 2, 0)', c['pct'][1], 'If(ThisItem.Unif > 0, 20, ' + str(LH) + ')',
                                'If(ThisItem.CA = 0, 9, 10)', '=If(ThisItem.CA = 0 || ThisItem.CR = 0, gPal.Encre2, gPal.Encre)', Align='=Align.Right',
                                Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0', Tooltip='=LocRemplCouv(ThisItem)')},
        # M2-P5 : remplissage compté avec des réponses du motif uniforme : dit sous le pourcentage (le nombre : info-bulle, tuile)
        {f'{P}_lblLieuPctC': lbl('="à confirmer"', c['pct'][0], 21, c['pct'][1], 16, 9, '=gPal.Alerte', Align='=Align.Right', Wrap='=false',
                                 PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0', Visible='=ThisItem.Unif > 0', Tooltip='=LocRemplCouv(ThisItem)')},
    ] + cellule('LieuAm', *c['am'], 'Am') + cellule('LieuPd', *c['pd'], 'Pd') + cellule('LieuRx', *c['rx'], 'Rx') + cellule('LieuRf', *c['rf'], 'Rf', icone=False) + [
        {f'{P}_lblLieuEt': lbl('="Coupe"', c['fin'][0], 0, c['fin'][1], LH, 10, '=gPal.AccentTexte', Underline='=true', Align='=Align.Right',
                               Wrap='=false', PaddingRight='=0', Visible='=ThisItem.Niveau = "bloc"')},
        {f'{P}_imgLieuSuite': img('=IcoSvg("suivant", gPal.HxEncre2, false)', PW - 2 - 30, 13, 14, 14, Visible='=ThisItem.Niveau <> "bloc"')},
        # surface de clic de la ligne : site -> ses blocs ; bloc -> ses étages ici ; étage -> l'écran Étage (T24, R17). Le lien « Coupe »
        # d'un bloc (la coupe, bloc choisi) a sa propre surface, après celle de la ligne (au premier plan) et hors de sa largeur.
        {f'{P}_btnLieu': bouton(0, 0, f'If(ThisItem.Niveau = "bloc", {c["fin"][0] - 8}, {PW - 2})', LH, CLIC_LIEU, '=' + annonce,
                                HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
        {f'{P}_btnLieuEt': bouton(c['fin'][0] - 4, 4, c['fin'][1] + 8, LH - 8, '=' + vers_coupe(),
                                  '="Ouvrir la coupe du site, bloc " & ThisItem.Bloc & " choisi"',
                                  HoverFill=miha.SURVOL, PressedFill=miha.APPUI, Visible='=ThisItem.Niveau = "bloc"')},
    ]
    x0 = PX + 1
    en_tete = [('Lieu', f'=Switch({NIV}, "groupe", "Site", "site", "Bloc", "Étage")', 'lieu', 'Align.Left'),
               ('N', '="Locaux"', 'n', 'Align.Right'),
               ('M2', '="Surface connue" & Char(10) & "mesurés / locaux"', 'm2', 'Align.Right'),
               ('Pct', '="Remplissage"', 'pct', 'Align.Right'),
               ('Am', '="Amiante"', 'am', 'Align.Left'),
               ('Pd', '="Produits" & Char(10) & "dangereux"', 'pd', 'Align.Left'),
               ('Rx', '="RX"', 'rx', 'Align.Left'),
               ('Rf', '="Protection" & Char(10) & "incendie"', 'rf', 'Align.Left')]
    v = '=' + vue('lieux')
    ch = []
    for nom, t, k, al in en_tete:
        dx = 16 if k in ('am', 'pd', 'rx') else 0
        ch.append({f'{P}_lblLH{nom}': lbl(t, x0 + COL[k][0] + dx, VY + 2, COL[k][1] - dx, 32, 9, '=gPal.Encre2', Align=f'={al}', PaddingTop='=0',
                                          PaddingBottom='=0', PaddingRight='=0', Visible=v)})
    ch += [
        {f'{P}_rectLHSep': rect(PX, VY + 36, PW, 1, '=gPal.Ligne', Visible=v)},
        gal(f'{P}_galLieux', items, PX + 1, VY + 37, PW - 2, f'{PY + PH - 58 - (VY + 37)} - If({CONST_VIS}, {CONST_H + 6}, 0)', LH, tpl, Visible=v,
            AccessibleLabel=f'=Switch({NIV}, "groupe", "Sites", "site", "Blocs du site", "Étages du bloc") & " : locaux, surface, remplissage, risques"'),
    ] + constats(PY + PH - 58 - CONST_H, v) + [
        # sous la liste : blocs réels sans aucun local (trou d'inventaire, M1-13, M2-7), pseudo-blocs hors comptes, et le mode d'emploi
        {f'{P}_lblLieuxPied1': lbl(f'=If({NIV} = "site", With({{v: LocBlocsSans(gLoc.Site)}}, If(IsEmpty(v), "Tous les blocs réels des Business Units '
                                   f'ont des locaux.", LocPluriel(CountRows(v), "bloc", "blocs") & " des Business Units sans local encodé (" & '
                                   f'LocPluriel(Sum(v, NbEtages), "étage", "étages") & ") : " & '
                                   f'Concat(v, Bloc, ", ") & " (à inventorier ou hors périmètre).")) & If(IsEmpty(LocPseudos(gLoc.Site)), "", " Codes sans bloc réel (" & '
                                   f'Concat(LocPseudos(gLoc.Site), Bloc, ", ") & ") : " & With({{n: Sum(LocPseudos(gLoc.Site), N)}}, If(n = 0, '
                                   f'"aucun local rattaché.", LocPluriel(n, "local rattaché, compté", "locaux rattachés, comptés") & " dans le site, '
                                   f'pas dans les blocs."))), {NIV} = "groupe", LocRisquesPhrase(), '
                                   'With({e: LocEtages(gLoc.Site, gLoc.Bloc)}, With({z: CountIf(e, N = 0)}, If(z = 0, "Tous les étages du bloc ont des locaux (" & '
                                   'LocPluriel(CountRows(e), "étage", "étages") & ").", LocPluriel(z, "étage sans local", "étages sans local") & " sur " & '
                                   'CountRows(e) & ".") & " L\'écran de l\'étage liste toutes ses fiches, y compris celles marquées comme non existantes (nom en '
                                   'gris) : son nombre de locaux peut donc dépasser la colonne Locaux, qui ne compte que les locaux existants.")))',  # Studio 10/12 : « 0 étages sans local sur 13 » (jamais 0 ; 13 = ligne vide d'Ungroup)
                                   PX + 18, PY + PH - 56, PW - 36, 32, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                                   PaddingBottom='=0', Visible=v)},
        {f'{P}_lblLieuxPied2': lbl(f'=Switch({NIV}, "groupe", "Clic sur un site : ses blocs. ", "site", "Clic sur un bloc : ses étages ; '
                                   f'« Coupe » : la coupe du site, bloc choisi. ", "Clic sur un étage : l\'écran de l\'étage. « — » : aucun local. ") & '
                                   '"Risques : Oui sur réponses ; « vide » : aucune réponse."',
                                   PX + 18, PY + PH - 22, PW - 36, 18, 9, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible=v)},
    ]
    return ch


# ====================================================================== vue « risques » : trois états, couverture, protection à part
RRH = 62                                    # ligne d'une rubrique de risque
SECU = 'LocSecuDepuis(Coalesce(gLoc.Site, ""))'
SECU_VIS = f'!IsBlank({SECU})'


def vue_risques():
    """Une ligne par danger, puis la protection incendie (M1-1, M1-12). Grand chiffre = réponses hors « à confirmer » (RepNet, M1-R7),
    « + n à confirmer » dessous en couleur d'alerte ; barre en deux segments (réponses ; à confirmer) sur les locaux existants.
    Clic sur une ligne qui a des Oui (ou des degrés) : les étages concernés (A : LocEtagesAvec, M1-R6), puis l'écran de l'étage.
    En tête : changements de sécurité depuis le calcul (A : LocSecuDepuis, M1-R10) ; en pied : constats datés du site (M1-R9)."""
    v = '=' + vue('risques')
    items = '=With({a: LocPortee()}, Table(LocRisque(a, "amiante"), LocRisque(a, "dangereux"), LocRisque(a, "rx"), LocRF(a)))'
    rf = 'ThisItem.Cle = "rf"'
    L = PW - 2
    xr, wb = 470, 120                       # colonne des chiffres ; longueur de la barre
    xd = L - 40                             # bord droit des chiffres (le chevron après)
    vide = 'ThisItem.Etat in ["vide", "sansobjet", "aucun", "noncalc"]'
    tout_ac = 'ThisItem.RepNet = 0 && ThisItem.AConf > 0'
    seg1 = 'If(ThisItem.RepNet > 0, Max(2, RoundDown({w} * ThisItem.RepNet / Max(ThisItem.N, 1), 0)), 0)'.format(w=wb)  # Studio 10/12 : division par zéro
    clic = 'ThisItem.Oui > 0'
    tpl = [
        {f'{P}_rectRisqLigne': rect(16, RRH - 1, L - 32, 1, '=gPal.Ligne')},
        {f'{P}_imgRisq': img(f'=IcoSvg(If({rf}, "bouclier", "alerte"), If(ThisItem.Etat = "oui", gPal.HxAlerte, gPal.HxEncre2), false)', 16, 10, 18, 18)},
        {f'{P}_lblRisqT': lbl(f'=ThisItem.Titre & If({rf}, " · une protection, pas un danger", "")', 44, 4, 410, 22, 11, '=gPal.Encre',
                              '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblRisqD': lbl('=ThisItem.Detail', 44, 28, 420, 18, 10, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', PaddingTop='=0',
                              PaddingBottom='=0')},
        # grand chiffre : la Cellule de A avant « · » (« 1 sur 1 », « 67 », « 382 à confirmer » quand tout est à confirmer)
        {f'{P}_lblRisqC': lbl('=If(ThisItem.Etat = "vide", "aucune réponse", ThisItem.Cle <> "rf" && ThisItem.RepNet > 0, LocNb(ThisItem.Oui) & " Oui sur " & LocPluriel(ThisItem.RepNet, "réponse", "réponses"), First(Split(ThisItem.Cellule, " · ")).Value)', xr, 2, xd - xr, 28, 15,
                              f'=If({vide}, gPal.Encre2, {tout_ac}, gPal.Alerte, gPal.Encre)', '=FontWeight.Semibold', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0', Italic=f'={vide}')},
        # la suite de la Cellule : « + 382 à confirmer », en couleur d'alerte
        {f'{P}_lblRisqAC': lbl('=If(" · " in ThisItem.Cellule, Last(Split(ThisItem.Cellule, " · ")).Value, "")', xr, 29, xd - xr, 16, 10,
                               '=gPal.Alerte', '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0',
                               PaddingBottom='=0')},
        # couverture des dangers : réponses puis « à confirmer », sur les locaux existants (jamais pour la protection incendie : M1-12)
        {f'{P}_rectRisqP': rect(xr, 52, wb, 4, '=gPal.Trait', Visible=f'=!({rf}) && ThisItem.N > 0')},
        {f'{P}_rectRisqB': rect(xr, 52, seg1, 4, '=gPal.AccentTexte', Visible=f'=!({rf}) && ThisItem.RepNet > 0')},
        {f'{P}_rectRisqBC': rect(f'{xr} + If(ThisItem.RepNet > 0, {seg1} + 2, 0)', 52, f'Max(2, RoundDown({wb} * ThisItem.AConf / Max(ThisItem.N, 1), 0))', 4,
                                 '=gPal.Alerte', Visible=f'=!({rf}) && ThisItem.AConf > 0')},
        {f'{P}_lblRisqN': lbl('=If(ThisItem.RepNet = 0 && ThisItem.AConf > 0, LocFraction(ThisItem.AConf, ThisItem.N) & " à confirmer", First(Split(ThisItem.Couv, " · ")).Value)', f'If({rf}, {xr}, {xr + wb + 8})', 46, f'If({rf}, {xd - xr}, {xd - xr - wb - 8})',
                              16, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_imgRisqSuite': img('=IcoSvg("suivant", gPal.HxEncre2, false)', L - 30, 24, 14, 14, Visible='=' + clic)},
        {f'{P}_btnRisq': bouton(0, 0, L, RRH, '=UpdateContext({locLtbPanneau: "risque", locLtbRisque: ThisItem.Cle})',
                                f'=ThisItem.Annonce & If({clic}, ". Voir les étages concernés", "")', HoverFill=miha.SURVOL, PressedFill=miha.APPUI,
                                DisplayMode=f'=If({clic}, DisplayMode.Edit, DisplayMode.View)')},
    ]
    dy = f'If({SECU_VIS}, 24, 0)'
    y_g = f'{VY + 30} + {dy}'
    y_ph = f'{VY + 30 + 4 * RRH + 6} + {dy}'
    y_av = PY + PH - 40
    return [
        {f'{P}_lblRisqH': lbl('=LocCalcTexte() & " · réponses encodées dans l\'inventaire (HEL-ISE), locaux existants" & With({p: LocCalcPortee(LocPortee())}, '
                              'If(IsBlank(p), "", " · " & p))', PX + 18, VY + 6, PW - 36, 20, 10, '=If(IsBlank(LocCalcAlerte()), gPal.Encre2, gPal.Alerte)',
                              Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible=v)},
        # changements de sécurité ou d'existence depuis le calcul (A lit le journal à l'ouverture) : en tête, avec le lien vers Changements
        {f'{P}_imgRisqSecu': img('=IcoSvg("alerte", gPal.HxAlerte, false)', PX + 18, VY + 31, 14, 14, Visible=f'{v} && {SECU_VIS}')},
        {f'{P}_lblRisqSecu': lbl('=' + SECU, PX + 40, VY + 28, PW - 58, 20, 10, '=gPal.Alerte', '=FontWeight.Semibold', Wrap='=false',
                                 PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0', Live='=Live.Polite', Visible=f'{v} && {SECU_VIS}')},
        {f'{P}_btnRisqSecu': bouton(PX + 18, VY + 26, PW - 36, 24, '=Set(gLtbVue, "changements"); UpdateContext({locLtbPanneau: ""})',
                                    f'={SECU} & " Ouvrir l\'onglet Changements"', HoverFill=miha.SURVOL, PressedFill=miha.APPUI,
                                    Visible=f'{v} && {SECU_VIS}')},
        gal(f'{P}_galRisq', items, PX + 1, y_g, L, 4 * RRH, RRH, tpl, Visible=v, ShowScrollbar='=false',
            AccessibleLabel='="Risques : Oui, Non et non renseigné, puis protection incendie à part. Clic : les étages concernés"'),
        {f'{P}_lblRisqPhrase': lbl(f'=If({NIV} = "groupe", LocRisquesPhrase(), "Détail par " & If({NIV} = "site", "bloc", "étage") & '
                                   '" : onglet " & If(' + NIV + ' = "site", "Blocs", "Étages") & ".") & With({u: LocPortee()}, If(LocRisque(u, "dangereux").AConf + '
                                   'LocRisque(u, "rx").AConf + LocRF(u).AConf > 0, " « à confirmer » : réponses identiques sur tout un étage (même nombre pour produits '
                                   'dangereux, RX et protection incendie, aucun Oui), à vérifier avant de s\'y fier.", ""))',
                                   PX + 18, y_ph, PW - 36, f'If({NIV} = "groupe", 68, 36)', 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top',
                                   PaddingTop='=0', PaddingBottom='=0', Visible=v)},
    ] + constats(f'{y_ph} + 38', v, 'RisqConst') + [
        {f'{P}_imgRisqAvert': img('=IcoSvg("info", gPal.HxEncre2, false)', PX + 18, y_av + 1, 14, 14, Visible=v)},
        {f'{P}_lblRisqAvert': lbl('=LocAvertRisques', PX + 40, y_av, PW - 58, 36, 9, '=gPal.Encre2',
                                  VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingBottom='=0', Visible=v)},
    ]


# ====================================================================== vue « à corriger » : où compléter d'abord (M2-3), et quel chantier
CH_H = 44                                   # bande « détail par champ » (A : LocChamps, M2-P6)


def vue_corriger():
    """Lignes triées par locaux sans surface ; sous le lieu, le chantier (A : LocChantier, M2-P4) ; au-dessus, le remplissage champ par
    champ de la portée (A : LocChamps, M2-P6). La colonne « Amiante sans réponse » est retirée (M2-P4 : égale à « Locaux » sur 9 lignes
    sur 10) ; la couverture amiante reste dans l'onglet Risques."""
    v = '=' + vue('corriger')
    items = (f'=With({{t: If({NIV} = "groupe", LocBlocsACorriger(), LocACorriger(gLoc.Site, gLoc.Bloc))}}, '
             'With({m: Max(t, N - NSurf)}, AddColumns(t, Mx, Max(m, 1))))')
    L = PW - 2
    RC = 40
    lieu = ('Switch(ThisItem.Niveau, "bloc", If(' + NIV + ' = "groupe", LocSite(ThisItem.Site).Nom & " · bloc " & ThisItem.Bloc, "Bloc " & ThisItem.Bloc), '
            '"etage", ThisItem.Etage & If(IsBlank(ThisItem.Rang), "", " · " & EtageHumain(ThisItem.Etage)), ThisItem.Nom)')
    tpl = [
        {f'{P}_rectCorLigne': rect(16, RC - 1, L - 32, 1, '=gPal.Ligne')},
        {f'{P}_lblCorLieu': lbl('=' + lieu, 16, 2, 230, 20, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0',
                                PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblCorChantier': lbl('=LocChantier(ThisItem)', 16, 21, 230, 16, 9, '=If(ThisItem.Unif > 0, gPal.Alerte, gPal.Encre2)',
                                    Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblCorN': lbl('=LocNb(ThisItem.N)', 250, 0, 60, RC, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblCorSS': lbl('=LocNb(ThisItem.N - ThisItem.NSurf)', 314, 0, 70, RC, 11, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0')},
        {f'{P}_rectCorB': rect(394, RC // 2 - 2, 'RoundDown(160 * (ThisItem.N - ThisItem.NSurf) / Max(ThisItem.Mx, 1), 0)', 4, '=gPal.AccentTexte',
                               Visible='=ThisItem.N - ThisItem.NSurf > 0')},
        {f'{P}_lblCorCh': lbl('=LocNb(ThisItem.CA - ThisItem.CR)', 562, 0, 104, RC, 10, '=gPal.Encre', Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_imgCorSuite': img('=IcoSvg("suivant", gPal.HxEncre2, false)', L - 30, RC // 2 - 7, 14, 14)},
        {f'{P}_btnCor': bouton(0, 0, L, RC, f'=Switch(ThisItem.Niveau, "site", {aller_site("ThisItem.Site")}, "bloc", {ALLER_BLOC.format(s="ThisItem.Site", b="ThisItem.Bloc")}, {vers_etage()})',
                               '=' + lieu + ' & ", " & LocNb(ThisItem.N) & " locaux, " & LocNb(ThisItem.N - ThisItem.NSurf) & " sans surface, " & '
                               'LocNb(ThisItem.CA - ThisItem.CR) & " champs à renseigner" & If(IsBlank(LocChantier(ThisItem)), "", ", à faire : " & '
                               'LocChantier(ThisItem)) & ". " & Switch(ThisItem.Niveau, "site", "Voir le site", "bloc", "Voir ses étages à corriger", "Ouvrir l\'étage")',
                               HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]
    tpl_ch = [
        {f'{P}_rectCorChSep': rect(0, 6, 1, CH_H - 12, '=gPal.Trait')},
        {f'{P}_lblCorChL': lbl('=ThisItem.Champ', 10, 2, 140, 16, 9, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_lblCorChV': lbl('=ThisItem.Pct', 10, 18, 140, 24, 13, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingTop='=0',
                               PaddingBottom='=0', PaddingRight='=0', Tooltip='=ThisItem.Annonce')},
    ]
    x0 = PX + 1
    yh = VY + 32 + CH_H
    hd = [('Lieu', f'=Switch({NIV}, "groupe", "Site · bloc", "site", "Bloc", "Étage") & " · à faire"', 16, 230, 'Align.Left'),
          ('N', '="Locaux"', 250, 60, 'Align.Right'), ('SS', '="Sans" & Char(10) & "surface"', 314, 70, 'Align.Right'),
          ('Ch', '="Champs" & Char(10) & "à renseigner"', 562, 104, 'Align.Right')]
    a = 'LocPortee()'
    return [
        {f'{P}_lblCorH': lbl(f'=With({{a: {a}}}, LocNb(a.N - a.NSurf) & " locaux sans surface sur " & LocNb(a.N) & " · " & LocNb(a.CA - a.CR) & '
                             '" champs à renseigner · remplissage par champ :")',
                             PX + 18, VY + 6, PW - 36, 20, 10, '=gPal.Encre', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible=v)},
        gal(f'{P}_galCorCh', f'=Sort(LocChamps({a}), Ordre)', PX + 18, VY + 28, PW - 36, CH_H, 150, tpl_ch, horiz=True, Visible=v,
            AccessibleLabel='="Remplissage champ par champ"'),
    ] + [{f'{P}_lblCH{n}': lbl(t, x0 + x, yh, w, 30, 9, '=gPal.Encre2', Align=f'={al}', PaddingTop='=0', PaddingBottom='=0',
                                PaddingRight='=0', Visible=v)} for n, t, x, w, al in hd] + [
        {f'{P}_rectCHSep': rect(PX, yh + 32, PW, 1, '=gPal.Ligne', Visible=v)},
        gal(f'{P}_galCor', items, PX + 1, yh + 33, L, PY + PH - 26 - (yh + 33), RC, tpl, Visible=v,
            AccessibleLabel='="Où compléter d\'abord, triés par locaux sans surface, avec le chantier"'),
        {f'{P}_lblCorPied': lbl(f'=With({{n: {P}_galCor.AllItemsCount}}, Switch({NIV}, "groupe", LocPluriel(n, "bloc", "blocs") & " avec des locaux '
                                'sans surface, les plus nombreux d\'abord", "site", LocPluriel(n, "bloc", "blocs") & " avec des locaux, triés par locaux sans surface", '
                                'LocPluriel(n, "étage", "étages") & " avec des locaux, triés par locaux sans surface") & If(n * ' + str(RC) +
                                f' > {PY + PH - 26 - (yh + 33)}, " ; faire défiler", "") & ". Clic : " & If({NIV} = "bloc", "l\'écran de l\'étage.", '
                                '"ses étages à corriger."))', PX + 18, PY + PH - 22, PW - 36, 18, 9, '=gPal.Encre2', Wrap='=false',
                                PaddingTop='=0', PaddingBottom='=0', Visible=v)},
    ]


# ====================================================================== vue « services » (site) : m² de l'index, rapprochés des BU (A, D1)
def vue_services():
    v = '=' + vue('services')
    r = 'LocServicesRappro(gLoc.Site)'
    items = '=With({t: LocServices(gLoc.Site)}, With({m: Max(t, M2)}, AddColumns(t, Mx, Max(Coalesce(m, 0), 1))))'
    L = PW - 2
    x_c, w_c = 500, 250                              # la cote de surface : trait de 2 px et deux attaches (charte, DECISIONS C.1)
    lg = f'Max(3, RoundDown({w_c} * ThisItem.M2 / Max(ThisItem.Mx, 1), 0))'  # Studio 10/12 : modèle de galerie vide évalué avec Mx vide (division par zéro, colErreurs)
    tpl = [
        {f'{P}_rectServLigne': rect(16, 29, L - 32, 1, '=gPal.Ligne')},
        {f'{P}_lblServNom': lbl('=ThisItem.Service', 16, 0, 300, 30, 10, '=gPal.Encre', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblServEt': lbl('=LocPluriel(ThisItem.NbEtages, "étage", "étages")', 320, 0, 66, 30, 9, '=gPal.Encre2', Align='=Align.Right',
                               Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblServM2': lbl('=LocM2(ThisItem.M2)', 390, 0, 100, 30, 10, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Right', Wrap='=false',
                               PaddingRight='=0')},
        {f'{P}_rectServCote': rect(x_c, 14, lg, 2, '=gPal.AccentTexte')},
        {f'{P}_rectServA1': rect(x_c, 10, 1, 10, '=gPal.AccentTexte')},
        {f'{P}_rectServA2': rect(f'{x_c} + {lg} - 1', 10, 1, 10, '=gPal.AccentTexte')},
    ]
    nonlu = f'{r}.Etat in ["nonlu", "erreur"]'
    return [
        # M2-P7 : un écart non nul entre l'index et les Business Units se lit en couleur d'alerte, en tête
        {f'{P}_lblServH': lbl(f'={r}.Texte', PX + 18, VY + 4, PW - 36 - 120, 36, 10, f'=If({r}.Etat = "ok" && {r}.Ecart = 0, gPal.Encre, gPal.Alerte)',
                              VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Live='=Live.Polite', Visible=v)},
    ] + lien('ServLire', PX + PW - 18 - 110, VY + 4, 110, 22, f'=If({r}.Etat = "erreur", "Réessayer", "Lire l\'index")',
             '=Set(gCharge, "Lecture de l\'index des services…"); LocServicesCharger(); Set(gCharge, "")',
             '="Lire les surfaces par service dans l\'index de recherche"', align='Align.Right', Visible=f'={vue("services")} && {nonlu}') + [
        {f'{P}_lblSHNom': lbl('="Service, tel qu\'encodé"', PX + 1 + 16, VY + 44, 300, 20, 9, '=gPal.Encre2', Wrap='=false', Visible=v)},
        {f'{P}_lblSHEt': lbl('="Étages"', PX + 1 + 320, VY + 44, 66, 20, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false', PaddingRight='=0',
                             Visible=v)},
        {f'{P}_lblSHM2': lbl('="m² de l\'index"', PX + 1 + 390, VY + 44, 100, 20, 9, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                             PaddingRight='=0', Visible=v)},
        {f'{P}_rectSHSep': rect(PX, VY + 64, PW, 1, '=gPal.Ligne', Visible=v)},
        gal(f'{P}_galServ', items, PX + 1, VY + 65, L, PY + PH - 50 - (VY + 65), 30, tpl, Visible=f'={vue("services")} && !({nonlu})',
            AccessibleLabel='="Surfaces par service, libellés tels qu\'encodés, du plus grand au plus petit"'),
        {f'{P}_lblServPied': lbl('=LocServicesSource() & If(IsBlank(LookUp(colLocDefauts, Code = "dept").Code), "", " Par département : non calculable '
                                 '(voir « Données à vérifier »).")', PX + 18, PY + PH - 46, PW - 36, 40, 9, '=gPal.Encre2',
                                 VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible=v)},
    ]


# ====================================================================== vue « changements » : journal MIHA depuis le calcul (A, D2)
def vue_changements():
    v = '=' + vue('changements')
    L = PW - 2
    tpl = [
        {f'{P}_rectChgLigne': rect(16, 43, L - 32, 1, '=gPal.Ligne')},
        {f'{P}_imgChg': img('=IcoSvg("alerte", gPal.HxAlerte, false)', 16, 5, 14, 14, Visible='=ThisItem.Securite')},
        {f'{P}_lblChg1': lbl('=ThisItem.Local & " · " & ThisItem.Champ & If(ThisItem.Securite, " · sécurité ou existence", "")', 36, 2, 520, 20, 11,
                             '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblChgLe': lbl('=Text(ThisItem.Le, "dd/mm/yyyy hh:mm")', 560, 2, L - 16 - 30 - 560, 20, 9, '=gPal.Encre2', Align='=Align.Right',
                              Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblChg2': lbl('=Coalesce(ThisItem.Avant, "vide") & " → " & Coalesce(ThisItem.Apres, "vide") & If(IsBlank(ThisItem.Motif), "", " · " & '
                             'ThisItem.Motif) & If(IsBlank(ThisItem.Par), "", " · " & ThisItem.Par)', 36, 22, 520, 18, 9, '=gPal.Encre2',
                             Wrap='=false', PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        # M2-P9 : ce qui suit le calcul n'est pas encore dans les totaux (A : Depuis)
        {f'{P}_lblChgDep': lbl('="pas encore compté"', 560, 22, L - 16 - 30 - 560, 18, 9, '=gPal.Alerte', Align='=Align.Right', Wrap='=false',
                               PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0', Visible='=ThisItem.Depuis')},
        {f'{P}_imgChgSuite': img('=IcoSvg("suivant", gPal.HxEncre2, false)', L - 30, 15, 14, 14)},
        {f'{P}_btnChg': bouton(0, 0, L, 44, '=Set(gNav, Patch(gNav, {Metier: "locaux", Pole: LocSite(ThisItem.Site).Pole, Site: ThisItem.Site, '
                                            'SiteId: LocSite(ThisItem.Site).SiteId, Bloc: ThisItem.Bloc, Etage: ThisItem.Etage, Local: ""})); Set(gMsg, ""); '
                                            'Navigate(Scr_Etage, ScreenTransition.None)',
                               '=ThisItem.Local & ", " & ThisItem.Champ & " : " & Coalesce(ThisItem.Avant, "vide") & " devient " & Coalesce(ThisItem.Apres, '
                               '"vide") & ", le " & Text(ThisItem.Le, "dd/mm/yyyy") & If(IsBlank(ThisItem.Par), "", ", par " & ThisItem.Par) & '
                               'If(ThisItem.Depuis, ", pas encore compté dans les totaux", "") & ". Ouvrir l\'étage"',
                               HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]
    nonlu = 'gLocJourEtat <> "pret"'
    return [
        # au groupe : le compte par site et bloc (A : gLocJourLieux, calculé une fois ; M2-P9), les plus chargés d'abord
        {f'{P}_lblChgH': lbl('=LocChangementsTexte(Coalesce(gLoc.Site, "")) & If(IsBlank(gLoc.Site) && gLocJourEtat = "pret" && !IsEmpty(gLocJourLieux), '
                             'Char(10) & "Par site et bloc : " & Concat(FirstN(Sort(gLocJourLieux, Nb, SortOrder.Descending), 6), Site & If(IsBlank(Bloc), "", '
                             '"/" & Bloc) & " " & Nb, ", ") & If(CountRows(gLocJourLieux) > 6, " et " & (CountRows(gLocJourLieux) - 6) & " autres", ""), "")', PX + 18, VY + 4, PW - 36 - 120, 68, 10,
                             '=If(gLocJourEtat = "erreur", gPal.Alerte, gPal.Encre)', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                             Live='=Live.Polite', Visible=v)},
    ] + lien('ChgLire', PX + PW - 18 - 110, VY + 4, 110, 22, '=If(gLocJourEtat = "erreur", "Réessayer", "Lire le journal")',
             '=Set(gCharge, "Lecture du journal des locaux…"); LocJournalCharger(); Set(gCharge, "")',
             '="Lire le journal des locaux depuis le calcul de la nuit"', align='Align.Right', Visible=f'={vue("changements")} && {nonlu}') + [
        {f'{P}_rectChgSep': rect(PX, VY + 76, PW, 1, '=gPal.Ligne', Visible=v)},
        gal(f'{P}_galChg', '=LocChangements(Coalesce(gLoc.Site, ""), Coalesce(gLoc.Bloc, ""))', PX + 1, VY + 77, L, PY + PH - 30 - (VY + 77), 44, tpl,
            Visible=f'={vue("changements")} && !({nonlu})', AccessibleLabel='="Changements enregistrés par MIHA depuis le calcul, sécurité d\'abord"'),
        {f'{P}_lblChgPied': lbl('="Sécurité et existence d\'abord, puis du plus récent au plus ancien. Demandes de modification de local : pas encore dans le tableau."',
                                PX + 18, PY + PH - 26, PW - 36, 20, 9, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible=v)},
    ]


# ====================================================================== états : lecture, erreur, site sans local
def etats():
    pas_pret = f'!({CHIF})'
    vide = f'{CHIF} && {LIBRE} && LtbSiteVide()'
    s = 'LocSite(gLoc.Site)'
    return [
        {f'{P}_lblEtatT': lbl(f'=If(gLocEtat = "erreur", "Lecture impossible", {PRET}, "Totaux jamais calculés", "Lecture des totaux de la nuit…")',
                              PX + 18, PY + 12, 600, 30, 15,
                              '=If(gLocEtat = "erreur", gPal.Danger, gPal.Encre)', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false',
                              Live='=Live.Polite', Visible='=' + pas_pret)},
        {f'{P}_lblEtatTx': lbl('=If(gLocEtat = "erreur", gLocErreur & " Aucun total n\'est affiché : rien n\'est supposé à leur place.", '
                               f'{PRET}, LocCalcAlerte() & " Aucun chiffre n\'est affiché, pas même zéro : le tableau se remplira après le premier '
                               'passage du flux de nuit.", '
                               '"Liste « Helora - Business Units » : une ligne par étage, écrite chaque nuit par le flux de recalcul. Aucun total partiel '
                               'n\'est montré pendant la lecture.")', PX + 18, PY + 48, PW - 36, 60, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                               PaddingTop='=0', Visible='=' + pas_pret)},
    ] + btn_cadre('Reessayer', PX + 18, PY + 116, 140, 36, '="Réessayer"', '=' + RELIRE,
                  '="Réessayer la lecture des totaux de la nuit"', 'actualiser', Visible=f'=gLocEtat = "erreur" && {pas_pret}') + [
        {f'{P}_lblVideT': lbl(f'="Aucun local existant : " & {s}.Nom', PX + 18, VY - 24, PW - 36, 26, 13, '=gPal.Encre', '=FontWeight.Semibold',
                              Wrap='=false', Visible='=' + vide)},
        {f'{P}_lblVideTx': lbl(f'="Les Business Units décrivent " & {s}.NbBlocs & If({s}.NbBlocs > 1, " blocs", " bloc") & " et " & {s}.NbEtages & '
                               f'" étages pour ce site, mais aucun local n\'y est encodé comme existant dans l\'inventaire (HEL-ISE). Surfaces, remplissage et risques : '
                               f'sans objet, pas zéro. À inventorier, ou hors périmètre : à trancher par le BIM support. La coupe du site reste disponible."',
                               PX + 18, VY + 8, PW - 36, 80, 11, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', Visible='=' + vide)},
    ]


# ====================================================================== panneaux ouverts par l'en-tête : données à vérifier, méthode
def panneaux():
    ver, met = 'locLtbPanneau = "verifier"', 'locLtbPanneau = "methode"'
    L = PW - 2
    tpl = [
        {f'{P}_rectVerLigne': rect(16, 109, L - 32, 1, '=gPal.Ligne')},
        {f'{P}_lblVerFam': lbl('=ThisItem.Famille', 16, 4, 110, 20, 9, '=gPal.Encre2', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0')},
        {f'{P}_lblVerLe': lbl('=If(IsBlank(ThisItem.Le), "d\'après les totaux de la nuit", "constat du " & Text(ThisItem.Le, "dd/mm/yyyy"))', 16, 24, 110, 36, 9,
                              '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingRight='=0')},
        {f'{P}_lblVerTx': lbl('=ThisItem.Texte', 132, 4, 520, 66, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingRight='=0',
                              PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblVerAff': lbl('=If(IsBlank(ThisItem.Affiche), "", "L\'écran affiche : " & ThisItem.Affiche)', 132, 78, 600, 30, 9, '=gPal.Encre2', Visible='=false',
                               VerticalAlign='=VerticalAlign.Top', PaddingTop='=0', PaddingBottom='=0', PaddingRight='=0')},
        {f'{P}_lblVerNb': lbl('=If(IsBlank(ThisItem.Nb), "", LocNb(ThisItem.Nb))', 660, 2, 90, 26, 13, '=gPal.Encre', '=FontWeight.Semibold',
                              Align='=Align.Right', Wrap='=false', PaddingRight='=0')},
        {f'{P}_imgVerSuite': img('=IcoSvg("suivant", gPal.HxEncre2, false)', L - 30, 9, 14, 14, Visible='=!IsBlank(ThisItem.Site)')},
        {f'{P}_btnVer': bouton(0, 0, L, 110, f'=If(IsBlank(ThisItem.Site), false, Set(gLoc, Patch(gLoc, {{Site: ThisItem.Site, Bloc: Coalesce(ThisItem.Bloc, "")}})); '
                                            f'Set(gLtbVue, If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")); '
                                            f'UpdateContext({{locLtbPanneau: ""}}))',
                               '=ThisItem.Famille & " : " & ThisItem.Texte & If(IsBlank(ThisItem.Site), "", ". Ouvrir " & ThisItem.Site & '
                               'If(IsBlank(ThisItem.Bloc), "", " bloc " & ThisItem.Bloc) & ", onglet " & If(ThisItem.Famille = "sécurité", "Risques", '
                               '!IsBlank(ThisItem.Le), "Blocs", "À corriger"))', HoverFill=miha.SURVOL, PressedFill=miha.APPUI,
                               DisplayMode='=If(IsBlank(ThisItem.Site), DisplayMode.View, DisplayMode.Edit)')},
    ]
    methode = '=Concat(Sort(LocMethode, Ordre), Titre & Char(10) & Texte, Char(10) & Char(10))'  # « Mise en garde » : dernière rubrique (T24, R56)
    fermer = '=UpdateContext({locLtbPanneau: ""})'
    # du compte au lieu (M1-R6) : étages dont la ligne BU a au moins un Oui (un degré pour la protection incendie), dans la portée
    # affichée ; A : LocEtagesAvec (lignes de colLocBU, déjà en mémoire, aucune lecture) ; la case de risque de chaque étage, une fois
    rsq = 'locLtbPanneau = "risque"'
    ouvert = f'{ver} || {met} || {rsq}'
    cle_n = 'Switch(locLtbRisque, "amiante", AmO, "dangereux", PdO, "rx", RxO, RF)'
    items_re = ('=With({t: Filter(LocEtagesAvec(locLtbRisque, true), (IsBlank(gLoc.Site) || Site = gLoc.Site) && (IsBlank(gLoc.Bloc) || '
                f'Bloc = gLoc.Bloc))}}, AddColumns(Sort(t, {cle_n}, SortOrder.Descending), K, LocRisque(ThisRecord, locLtbRisque)))')
    portee = f'Switch({NIV}, "groupe", "tout le groupe", "site", LocSite(gLoc.Site).Nom, LocSite(gLoc.Site).Nom & " · bloc " & gLoc.Bloc)'
    titre_r = f'LookUp(LocRisquesDef, Cle = locLtbRisque, Titre) & " · " & {portee}'
    lieu_re = 'ThisItem.Site & " · bloc " & ThisItem.Bloc & " · " & ThisItem.Etage'
    tpl_re = [
        {f'{P}_rectRELigne': rect(16, LH - 1, L - 32, 1, '=gPal.Ligne')},
        {f'{P}_lblRELieu': lbl('=' + lieu_re, 16, 2, 300, 20, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', PaddingRight='=0',
                               PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblRELieu2': lbl('=If(IsBlank(ThisItem.Rang), "niveau illisible", EtageHumain(ThisItem.Etage)) & " · " & '
                                'LocPluriel(ThisItem.N, "local existant", "locaux existants")', 16, 21, 300, 16, 9, '=gPal.Encre2', Wrap='=false',
                                PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblREC': lbl('=ThisItem.K.Cellule', 330, 2, L - 40 - 330, 20, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                            PaddingRight='=0', PaddingTop='=0', PaddingBottom='=0')},
        {f'{P}_lblRED': lbl('=ThisItem.K.Detail', 330, 21, L - 40 - 330, 16, 9, '=gPal.Encre2', Wrap='=false', PaddingRight='=0', PaddingTop='=0',
                            PaddingBottom='=0')},
        {f'{P}_imgRESuite': img('=IcoSvg("suivant", gPal.HxEncre2, false)', L - 30, LH // 2 - 7, 14, 14)},
        {f'{P}_btnRE': bouton(0, 0, L, LH, '=' + vers_etage(), f'={lieu_re} & ", " & ThisItem.K.Annonce & ". Ouvrir l\'étage"',
                              HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
    ]
    n_re = f'{P}_galRE.AllItemsCount'
    return [
        {f'{P}_rectOv': rect(PX, PY, PW, PH, '=gPal.Surface', BorderColor='=gPal.TraitFort', BorderThickness='=1', Visible=f'={ouvert}')},
        {f'{P}_lblOvT': lbl(f'=If({ver}, "Données à vérifier · " & CountRows({VERIF}), {met}, "Méthode", {titre_r})', PX + 18, PY + 10, 640, 30, 15,
                            '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Wrap='=false', Live='=Live.Polite', Visible=f'={ouvert}')},
        {f'{P}_lblOvS': lbl(f'=If({ver}, If(IsBlank(gLoc.Site), "Tout le groupe", LocSite(gLoc.Site).Nom & " et points communs à tout le groupe") & ". Clic sur un point : le lieu concerné.", {met}, '
                            '"Comment les chiffres sont calculés. Services : index de recherche ; changements : journal des locaux.", "Étages où au moins un local " & '
                            'If(locLtbRisque = "rf", "a un degré de protection incendie", "est déclaré avec ce risque") & " (totaux de la nuit). '
                            'Clic : l\'écran de l\'étage.")',
                            PX + 18, PY + 40, PW - 80, 20, 10, '=gPal.Encre2', Wrap='=false', PaddingTop='=0', PaddingBottom='=0', Visible=f'={ouvert}')},
        {f'{P}_imgOvFermer': img('=IcoSvg("fermer", gPal.HxEncre, false)', PX + PW - 52, PY + 10, 32, 32, PaddingTop='=8', PaddingBottom='=8',
                                 PaddingLeft='=8', PaddingRight='=8', Visible=f'={ouvert}')},
        {f'{P}_btnOvFermer': bouton(PX + PW - 52, PY + 10, 32, 32, fermer, f'=If({ver}, "Fermer les données à vérifier", {met}, "Fermer la méthode", '
                                    '"Fermer la liste des étages, revenir aux risques")', Tooltip='="Fermer"', Visible=f'={ouvert}', HoverFill=miha.SURVOL, PressedFill=miha.APPUI)},
        {f'{P}_rectOvSep': rect(PX, PY + 68, PW, 1, '=gPal.Trait', Visible=f'={ouvert}')},
        gal(f'{P}_galVer', f'=Sort({VERIF}, Ordre)', PX + 1, PY + 69, L, PH - 70, 110, tpl, Visible=f'={ver} && {LU}',
            AccessibleLabel='="Données à vérifier"'),
        {f'{P}_lblMet': lbl(methode, PX + 18, PY + 80, PW - 36, PH - 92, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingTop='=0',
                            Overflow='=Overflow.Scroll', Visible=f'={met}')},
        gal(f'{P}_galRE', items_re, PX + 1, PY + 69, L, PH - 70 - 34, LH, tpl_re, Visible=f'={rsq} && {CHIF}',
            AccessibleLabel=f'={titre_r} & " : étages concernés"'),
        {f'{P}_lblREVide': lbl(f'="Aucun étage avec " & If(locLtbRisque = "rf", "un degré", "un Oui") & " ici."', PX + 18, PY + 80, PW - 36, 22, 11,
                               '=gPal.Encre2', Italic='=true', Wrap='=false', Visible=f'={rsq} && {CHIF} && {n_re} = 0')},
        {f'{P}_lblREPied': lbl(f'=LocPluriel({n_re}, "étage", "étages") & " · un total par étage ; les locaux eux-mêmes sont sur '
                               'l\'écran de chaque étage."', PX + 18, PY + PH - 26, PW - 36, 20, 9, '=gPal.Encre2', Wrap='=false', PaddingTop='=0',
                               PaddingBottom='=0', Visible=f'={rsq} && {CHIF}')},
    ]


# ====================================================================== l'écran
def scr_locauxtb():
    ch = haut() + tableau() + panneau_haut() + vue_lieux() + vue_risques() + vue_corriger() + vue_services() + vue_changements() + etats() + \
        panneaux()
    ch = T20.insecables(ch)
    ch += statut(P, 32, 128) + entete() + rail()
    # LocOuvrir (contrat v3) : lit les BU puis le journal si rien n'est prêt ou si la lecture a plus de LocRelireMinutes ; sinon rien
    vis = T.ecran_vis('Set(gRail, false)', 'UpdateContext({locLtbSans: false, locLtbPanneau: "", locLtbRisque: ""})',
                      'Set(gCharge, "Lecture des totaux de la nuit…"); LocOuvrir(); Set(gCharge, "")',
                      'Set(gLoc, {Site: Coalesce(gLoc.Site, ""), Bloc: Coalesce(gLoc.Bloc, ""), Vue: ""}); Set(gLtbVue, LtbVueDe(LtbNiveau(), Coalesce(gLtbVue, "")))',
                      f'If({CHIF}, {LIRE_VUE})')
    e = T20._voile(ECRAN, P, {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch})
    return _nav(miha.emit_screen(ECRAN, e))


def nouveaux():
    return [(ECRAN, scr_locauxtb())]


# ====================================================================== contrôle local (écrit seulement dans rounds/T23/B/sortie/)
if __name__ == '__main__':
    import subprocess
    import yaml
    ICI = os.path.dirname(os.path.abspath(__file__))
    OUT = os.path.join(ICI, 'sortie')
    os.makedirs(OUT, exist_ok=True)
    def bloc(t):                                        # copie de tools/miha_t15.bloc (formules à « : » en bloc |-)
        out = []
        for ligne in t.split('\n'):
            m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', ligne)
            if m and (': ' in m.group(3) or ' #' in m.group(3)):
                out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
            else:
                out.append(ligne)
        return '\n'.join(out)
    nom, y = nouveaux()[0]
    y = bloc(y)
    yaml.safe_load(y)
    open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
    pole = bloc(ecran('Scr_Pole', open('/home/claude/norah/v10/screens/Scr_Pole.yaml').read()))
    yaml.safe_load(pole)
    open(os.path.join(OUT, 'Scr_Pole.yaml'), 'w').write(pole)
    print(nom, y.count('Control:'), 'contrôles', len(y), 'caractères ; Scr_Pole', pole.count('Control:'), 'contrôles')
    # les autres écrans à rail : la retouche s'applique (contrôle seulement, rien n'est écrit)
    for f in sorted(os.listdir('/home/claude/norah/v10/screens')):
        n = f[:-5]
        y2 = ecran(n, open(f'/home/claude/norah/v10/screens/{f}').read())
        yaml.safe_load(y2)
    print('retouches du rail : appliquées à tous les écrans de v10 sans erreur')
