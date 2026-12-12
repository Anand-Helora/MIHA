"""MIHA, module Environnement, page 9 : circuits logistiques (Scr_EnvCircuits, préfixe evl_).
Lecture seule sur Melina-Routing (une ligne = une révision d'un circuit) et Melina-Routing-Step (étapes du trajet), croisées avec
les affectations actives de Melina-Flow. Spécification : rounds/ENV/TR4/SYNTHESE.md (table ronde TR4, tour 2).
L'état du contrôle du trajet est celui de Melina, écrit en toutes lettres ; les écarts sont des constats de MIHA, à vérifier dans Melina.
Jamais lues ni affichées : InterSiteApprovedBy, Team, Constraints, OpsNotes, Frequency, CollectionDays, Schedule, ContainerType.
Aucun nom de personne n'est affiché. Rien n'est écrit.
Sortie : lien « Historique Melina de ce circuit » (Scr_EnvHisto, gEnvHistCode).
Entrées : gEnvCircFiltre (actifs, ecart, brouillon, archive, tous ; vide = défaut) ; gEnvCirc (ID de la ligne Melina-Routing choisie).
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE  # noqa: E402

P = 'evl'
DMY = '"dd/mm/yyyy"'

# étapes du trajet (une ligne de Melina-Routing-Step, jointe au circuit par l'ID de la ligne Melina-Routing)
ET = ('ClearCollect(colEnvEt, ForAll(colEnvEtape As e, With({lieu: Coalesce(e.\'Local intermédiaire\'.Value, e.\'Code du local intermédiaire (historique)\')}, '
      '{Id: e.ID, CircId: e.\'Circuit logistique\'.Id, Ordre: e.\'Ordre de passage\', Nom: e.Title, TypeEt: e.\'Type d\'\'étape\', '
      'LieuId: e.\'Local intermédiaire\'.Id, Lieu: lieu, Site: First(Split(lieu, "/")).Value, Desc: Trim(PlainText(Coalesce(e.Description, "")))})))')
# affectations actives de Melina-Flow, avec l'ID de la révision du circuit (FLUX ne garde que le code)
AFF = ('ClearCollect(colEnvCircAff, ForAll(Filter(colEnvFluxSrc, Actif) As f, With({x: LookUp(colEnvRout As z, z.ID = f.\'Circuit logistique\'.Id), '
       'bu: LookUp(colEnvBU As b, b.Id = f.\'BU d\'\'origine\'.Id), ty: LookUp(colEnvType As t, t.ID = f.\'Type de déchet\'.Id)}, '
       'With({autre: !IsBlank(x.\'Type de déchet\'.Id) && f.\'Type de déchet\'.Id <> x.\'Type de déchet\'.Id, cl: ty.\'Classe réglementaire\'.Value}, '
       '{CircId: f.\'Circuit logistique\'.Id, CircOk: !IsBlank(x.ID), BuId: f.\'BU d\'\'origine\'.Id, BU: Coalesce(bu.Title, f.\'BU d\'\'origine\'.Value), '
       'Site: Coalesce(bu.Site, First(Split(f.\'BU d\'\'origine\'.Value, "/")).Value), TypeId: f.\'Type de déchet\'.Id, '
       'TypeNom: Coalesce(ty.Title, f.\'Type de déchet\'.Value), Classe: cl, PointId: f.\'Point de dépôt\'.Id, Point: f.\'Point de dépôt\'.Value, '
       'Autre: autre, Rang: If(autre && cl = "B2", 0, autre, 1, 2)}))))')
# une ligne par révision, avec les 8 règles d'écart (SYNTHESE § 3 et § 5)
CIRC = ('ClearCollect(colEnvCirc, ForAll(colEnvRout As r, With({e: Filter(colEnvEt, CircId = r.ID), a: Filter(colEnvCircAff, CircId = r.ID), '
        'act: Coalesce(r.Actif, false), dep: Coalesce(r.\'Point de départ du circuit\'.Value, r.\'Code du point de départ (historique)\'), '
        'enl: Coalesce(r.\'Zone d\'\'enlèvement\'.Value, r.\'Code du local d\'\'enlèvement (historique)\'), st: r.\'Statut du circuit\'.Value, '
        'ct: r.\'État de conformité\'.Value, it: Coalesce(r.\'Transfert intersites\', false), ito: Coalesce(r.\'Transfert intersites approuvé\', false), '
        'pa: CountRows(Filter(colEnvRout As z, z.\'Code du circuit\' = r.\'Code du circuit\' && z.\'Statut du circuit\'.Value = "Publié" && z.Actif))}, '
        'With({s0: First(Split(dep, "/")).Value, s1: First(Split(enl, "/")).Value}, '
        'With({e1: !IsEmpty(Filter(a, Autre)), e2: ct = "Non conforme" || (act && st = "Publié" && (IsBlank(ct) || ct = "Non vérifié")), '
        'e3: (act && !IsBlank(r.\'Date de fin de validité\') && r.\'Date de fin de validité\' < Today()) || '
        '(!IsEmpty(a) && !IsBlank(r.\'Date de début de validité\') && r.\'Date de début de validité\' > Today()), '
        'e4: !IsEmpty(a) && (!act || st <> "Publié"), e5: pa > 1, e7: CountRows(Distinct(e, Ordre)) < CountRows(e), '
        'e6: IsBlank(r.\'Point de départ du circuit\'.Id) || IsBlank(r.\'Zone d\'\'enlèvement\'.Id) || !IsEmpty(Filter(e, IsBlank(LieuId))), '
        # e9 : lieu du trajet dont l'étage manque dans Helora - Business Units (tests du 12/12, R86 ; ENV08)
        'l9: Concat(Distinct(Filter(ForAll(Sequence(CountRows(e) + 2) As q, {L: Switch(q.Value, 1, dep, 2, enl, Index(e, q.Value - 2).Lieu)}) As z, '
        '!IsBlank(z.L) && CountRows(Split(z.L, "/")) >= 3 && !(Concat(FirstN(Split(z.L, "/"), 3), Value, "/") in colEnvBU.Title)), L), Value, ", "), '
        'e8: (it && !ito) || (!it && !IsBlank(s0) && ((!IsBlank(s1) && s1 <> s0) || !IsEmpty(Filter(e, !IsBlank(Site) && Site <> s0)) || '
        '!IsEmpty(Filter(a, !IsBlank(Site) && Site <> s0))))}, '
        '{Id: r.ID, Code: Coalesce(r.\'Code du circuit\', "sans code"), Nom: r.Title, Rev: r.\'Numéro de révision\', Statut: Coalesce(st, "statut non renseigné"), '
        'Actif: act, TypeId: r.\'Type de déchet\'.Id, TypeNom: r.\'Type de déchet\'.Value, Debut: r.\'Date de début de validité\', '
        'Fin: r.\'Date de fin de validité\', DepId: r.\'Point de départ du circuit\'.Id, Dep: dep, EnlId: r.\'Zone d\'\'enlèvement\'.Id, Enl: enl, Site: s0, '
        'Desc: Trim(PlainText(Coalesce(r.Description, ""))), Ctrl: ct, CtrlLe: r.\'Date du contrôle de conformité\', '
        'CtrlDet: Trim(PlainText(Coalesce(r.\'Détails du contrôle de conformité\', ""))), Inter: it, InterOk: ito, NbPubAct: pa, NbEt: CountRows(e), '
        'NbRev: CountRows(Filter(colEnvRout As z, z.\'Code du circuit\' = r.\'Code du circuit\')), NbAff: CountRows(a), '
        'NbAutre: CountRows(Filter(a, Autre)), NbAutreB2: CountRows(Filter(a, Rang = 0)), NbBu: CountRows(Distinct(a, BuId)), '
        'NbPts: CountRows(Distinct(Filter(a, !IsBlank(PointId)), PointId)), E1: e1, E2: e2, E3: e3, E4: e4, E5: e5, E6: e6, E7: e7, E8: e8, E9: !IsBlank(l9), L9: l9, '
        'NbEc: If(e1, 1, 0) + If(e2, 1, 0) + If(e3, 1, 0) + If(e4, 1, 0) + If(e5, 1, 0) + If(e6, 1, 0) + If(e7, 1, 0) + If(e8, 1, 0) + If(!IsBlank(l9), 1, 0)})))))')
FILTRE = ('Switch(gEnvCircFiltre, "ecart", Filter(colEnvCirc, NbEc > 0), "brouillon", Filter(colEnvCirc, Statut = "Brouillon"), '
          '"archive", Filter(colEnvCirc, Statut = "Archivé"), "tous", colEnvCirc, Filter(colEnvCirc, Actif))')
LISTE = f'SortByColumns({FILTRE}, "Site", SortOrder.Ascending, "Code", SortOrder.Ascending, "Rev", SortOrder.Descending)'
CHOIX = (f'If(IsBlank(gEnvCircFiltre), Set(gEnvCircFiltre, If(IsEmpty(Filter(colEnvCirc, Actif)), "tous", "actifs"))); '
         f'If(!IsBlank(gEnvCirc) && gEnvCirc in colEnvCirc.Id && !(gEnvCirc in {FILTRE}.Id), Set(gEnvCircFiltre, "tous")); '
         f'If(IsBlank(gEnvCirc) || !(gEnvCirc in {FILTRE}.Id), Set(gEnvCirc, First({LISTE}).Id))')
PREP = f'If(gEnvEtat <> "pret", {LIRE}); {ET}; {AFF}; {CIRC}; {CHOIX}'
CI = 'LookUp(colEnvCirc, Id = gEnvCirc)'

ECARTS = ('With({c: ' + CI + '}, "Écarts relevés par MIHA (constats sur les colonnes lues, à vérifier dans Melina) :" & Char(10) & '
          'If(c.NbEc = 0, "aucun écart sur cette révision.", Concat(Filter(Table('
          '{k: c.E1, t: c.NbAutre & If(c.NbAutre > 1, " affectations", " affectation") & " sur " & c.NbAff & " d\'un autre type que " & '
          'Coalesce(c.TypeNom, "celui du circuit") & If(c.NbAutreB2 > 0, " (dont " & c.NbAutreB2 & " de classe B2)", "") & '
          '" : le contrôle du trajet ne vaut que pour " & Coalesce(c.TypeNom, "le type du circuit") & "."}, '
          '{k: c.E2, t: If(c.Ctrl = "Non conforme", "Contrôle du trajet enregistré « Non conforme » dans Melina.", '
          '"Circuit publié et actif, trajet non vérifié dans Melina.")}, '
          '{k: c.E3, t: If(c.Actif && !IsBlank(c.Fin) && c.Fin < Today(), "Validité terminée le " & Text(c.Fin, ' + DMY + ') & ", circuit encore actif.", '
          '"Validité à partir du " & Text(c.Debut, ' + DMY + ') & ", affectations déjà rattachées.")}, '
          '{k: c.E4, t: c.NbAff & If(c.NbAff > 1, " affectations actives", " affectation active") & " sur une révision " & '
          'If(!c.Actif, "inactive", Switch(c.Statut, "Brouillon", "brouillon", "Archivé", "archivée", Lower(c.Statut))) & "."}, '
          '{k: c.E5, t: c.NbPubAct & " révisions publiées et actives pour le code " & c.Code & "."}, '
          '{k: c.E6, t: "Lieu du trajet sans lien HEL-ISE : code historique ou nom de l\'étape affiché."}, '
          '{k: c.E7, t: "Plusieurs étapes au même ordre de passage."}, '
          '{k: c.E8, t: If(c.Inter && !c.InterOk, "Transfert intersites déclaré, non approuvé dans Melina.", '
          '"Trajet ou BU sur plusieurs sites, transfert intersites non déclaré.")}, '
          '{k: c.E9, t: "Lieu du trajet dont l\'étage manque dans Helora - Business Units : " & c.L9 & "."}), k), "• " & t, Char(10))))')

TRAJET = ('With({c: ' + CI + ', e: SortByColumns(Filter(colEnvEt, CircId = gEnvCirc), "Ordre", SortOrder.Ascending, "Id", SortOrder.Ascending)}, '
          'With({n: CountRows(e) + 2}, ForAll(Sequence(n) As k, With({s: If(k.Value > 1 && k.Value < n, Index(e, k.Value - 1))}, '
          'With({lieu: Switch(k.Value, 1, c.Dep, n, c.Enl, s.Lieu), lien: Switch(k.Value, 1, !IsBlank(c.DepId), n, !IsBlank(c.EnlId), !IsBlank(s.LieuId))}, '
          'With({cle: Concat(FirstN(Split(lieu, "/"), 3), Value, "/")}, '
          '{N: k.Value, Dernier: k.Value = n, Lien: lien, Lieu: Coalesce(lieu, s.Nom, "lieu"), '
          'Note: If(lien, "", IsBlank(lieu), " (non renseigné)", " (code historique)"), '
          'Role: Switch(k.Value, 1, "Départ · point de départ du circuit", n, "Enlèvement · zone d\'enlèvement", '
          '"Étape · ordre " & s.Ordre & " · " & Coalesce(s.TypeEt, "type non renseigné")), '
          'Info: If(k.Value > 1 && k.Value < n, s.Nom & If(IsBlank(s.Desc), "", " · " & s.Desc), ""), Cle: cle, '
          'BuId: LookUp(colEnvBU, Title = cle).Id, LocId: Switch(k.Value, 1, c.DepId, n, c.EnlId, s.LieuId)}))))))')


def puce(cle, i, titre, V, liste):
    on = f'gEnvCircFiltre = "{cle}"'
    return {f'{P}_lblF{cle}': lbl(f'={titre}', 72 + i * 150, 148, 142, 26, 10, f'=If({on}, gPal.Encre, gPal.Encre2)',
                                  f'=If({on}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', PaddingRight='=0',
                                  Fill=f'=If({on}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({on}, gPal.AccentTexte, gPal.Trait)',
                                  BorderThickness='=1', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0',
                                  OnSelect=f'=Set(gEnvCircFiltre, "{cle}"); Set(gEnvCirc, First({liste}).Id)', Visible=V)}


def circuits():
    V = f'={PRET}'
    W = f'={PRET} && !IsBlank({CI}.Id)'
    tete = [
        {f'{P}_lblTitre': lbl('="Environnement · circuits logistiques"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Lecture seule de Melina-Routing (une ligne = une révision) et Melina-Routing-Step. Les points de dépôt des BU ne sont pas '
                             'des étapes du trajet. Affectations actives sans circuit : " & CountRows(Filter(colEnvCircAff, !CircOk)) & "." & '
                             'If(Max(CountRows(colEnvRout), CountRows(colEnvEtape)) >= ProjLimiteLignes, " Attention : limite de lecture atteinte, '
                             'liste peut-être incomplète.", "")', 72, 124, 1278, 20, 10, '=gPal.Encre2')},
    ]
    filt = [puce(cle, i, t, V, LISTE) for i, (cle, t) in enumerate([
        ('actifs', '"Actifs (" & CountRows(Filter(colEnvCirc, Actif)) & ")"'),
        ('ecart', '"Avec écart (" & CountRows(Filter(colEnvCirc, NbEc > 0)) & ")"'),
        ('brouillon', '"Brouillons (" & CountRows(Filter(colEnvCirc, Statut = "Brouillon")) & ")"'),
        ('archive', '"Archivés (" & CountRows(Filter(colEnvCirc, Statut = "Archivé")) & ")"'),
        ('tous', '"Tous (" & CountRows(colEnvCirc) & ")"')])]

    # A · liste des révisions
    x, y, w, h = 72, 184, 352, 494
    sel = 'ThisItem.Id = gEnvCirc'
    tpl = [
        {f'{P}_rectCircSel': rect(0, 0, 320, 62, f'=If({sel}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({sel}, gPal.AccentTexte, gPal.Trait)',
                                  BorderThickness=f'=If({sel}, 2, 0)')},
        {f'{P}_lblCircCode': lbl('=ThisItem.Code & " · rév. " & ThisItem.Rev', 12, 4, 196, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblCircEc': lbl('=If(ThisItem.NbEc = 0, "aucun écart", ThisItem.NbEc & If(ThisItem.NbEc > 1, " écarts", " écart"))', 212, 6, 96, 20, 9,
                               '=If(ThisItem.NbEc > 0, gPal.Encre, gPal.Encre2)', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0',
                               Fill='=gPal.Transparent', BorderColor='=If(ThisItem.NbEc > 0, gPal.Chaud, gPal.TraitFort)', BorderThickness='=1')},
        {f'{P}_lblCircDet': lbl('=Coalesce(ThisItem.TypeNom, "type non renseigné") & " · " & ThisItem.Statut & If(ThisItem.Actif, " · actif", " · inactif") & '
                                '" · " & ThisItem.NbEt & If(ThisItem.NbEt > 1, " étapes", " étape") & " · " & ThisItem.NbAff & '
                                'If(ThisItem.NbAff > 1, " affectations", " affectation")', 12, 27, 296, 18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblCircCtrl': lbl('="Contrôle du trajet : " & Coalesce(ThisItem.Ctrl, "Non renseigné") & If(IsBlank(ThisItem.CtrlLe), "", " le " & '
                                 f'Text(ThisItem.CtrlLe, {DMY})) & If(ThisItem.NbRev > 1, " · " & ThisItem.NbRev & " révisions", "")',
                                 12, 44, 296, 18, 9, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_btnCirc': bouton(0, 0, 320, 62, '=Set(gEnvCirc, ThisItem.Id)',
                                '="Circuit " & ThisItem.Code & ", révision " & ThisItem.Rev & ", " & ThisItem.Statut & ", contrôle du trajet " & '
                                'Coalesce(ThisItem.Ctrl, "non renseigné") & ", " & If(ThisItem.NbEc = 0, "aucun écart", ThisItem.NbEc & If(ThisItem.NbEc > 1, " écarts", " écart"))',
                                BorderThickness='=0')},
    ]
    liste = F.section(P, 'Liste', x, y, w, h, f'="Circuits · " & CountRows({FILTRE}) & " sur " & CountRows(colEnvCirc)', V) + [
        B23.gal(f'{P}_galCirc', f'={LISTE}', x + 16, y + 42, w - 32, h - 54, 66, tpl, AccessibleLabel='="Circuits logistiques"', Visible=V),
        {f'{P}_lblCircVide': txt('=If(IsEmpty(colEnvCirc), "Aucune ligne dans Melina-Routing.", "Aucun circuit pour ce filtre.")', x + 16, y + 46, w - 32, 40, 10,
                                 '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'={PRET} && IsEmpty({FILTRE})')},
    ]

    # B · circuit choisi et trajet
    x, y, w, h = 436, 184, 400, 494
    info = (f'With({{c: {CI}}}, c.Statut & If(c.Actif, " · actif", " · inactif") & " · " & If(IsBlank(c.Debut), "début de validité non renseigné", '
            f'IsBlank(c.Fin), "valide depuis le " & Text(c.Debut, {DMY}), "valide du " & Text(c.Debut, {DMY}) & " au " & Text(c.Fin, {DMY})) & Char(10) & '
            'If(!c.Inter, "Pas de transfert intersites", c.InterOk, "Transfert intersites approuvé dans Melina", '
            '"Transfert intersites déclaré, non approuvé dans Melina") & If(c.NbRev > 1, " · " & c.NbRev & " révisions de ce code (filtre Tous)", ""))')
    ttpl = [
        {f'{P}_lblTrN': lbl('=Text(ThisItem.N)', 0, 6, 28, 28, 10, '=gPal.Encre', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0',
                            Fill='=If(ThisItem.N = 1 || ThisItem.Dernier, gPal.Selection, gPal.Transparent)', BorderColor='=gPal.TraitFort',
                            BorderThickness='=1')},
        {f'{P}_rectTrFil': rect(13, 34, 2, 6, '=gPal.TraitFort', Visible='=!ThisItem.Dernier')},
        {f'{P}_lblTrLieu': lbl('=ThisItem.Lieu & ThisItem.Note', 40, 0, 328, 22, 10,
                               '=If(!ThisItem.Lien, gPal.Chaud, IsBlank(ThisItem.BuId), gPal.Encre, gPal.AccentTexte)', '=FontWeight.Semibold',
                               Wrap='=false', Underline='=!IsBlank(ThisItem.BuId)', TabIndex='=If(IsBlank(ThisItem.BuId), -1, 0)',
                               OnSelect='=If(!IsBlank(ThisItem.BuId), Set(gEnvSel, ThisItem.BuId); Set(gEnvLocVoulu, ThisItem.LocId); Navigate(Scr_EnvEtage, ScreenTransition.None))',
                               HoverFill='=If(IsBlank(ThisItem.BuId), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                               Tooltip='=If(IsBlank(ThisItem.BuId), "Étage " & ThisItem.Cle & " absent de la liste des BU", "Ouvrir l\'étage " & ThisItem.Cle)')},
        {f'{P}_lblTrRole': lbl('=ThisItem.Role', 40, 21, 328, 18, 9, '=gPal.Encre2', Wrap='=false', Tooltip='=ThisItem.Info')},
    ]
    circ = F.section(P, 'Circ', x, y, w, h, f'=If(IsBlank({CI}.Id), "Aucun circuit à afficher", "Circuit " & {CI}.Code & " · révision " & {CI}.Rev)', V) + [
        {f'{P}_lblNom': txt(f'={CI}.Nom', x + 16, y + 34, w - 32, 22, 10, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false', Tooltip=f'={CI}.Nom',
                            Visible=W)},
        {f'{P}_lblInfo': txt(f'={info}', x + 16, y + 58, w - 32, 34, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=W)},
        {f'{P}_lblType': lbl(f'="Type de déchet du circuit : " & Coalesce({CI}.TypeNom, "non renseigné") & If(IsBlank({CI}.TypeId), "", " · fiche du flux")',
                             x + 16, y + 94, w - 32, 22, 10, f'=If(IsBlank({CI}.TypeId), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                             Underline=f'=!IsBlank({CI}.TypeId)', TabIndex=f'=If(IsBlank({CI}.TypeId), -1, 0)',
                             OnSelect=f'=If(!IsBlank({CI}.TypeId), Set(gEnvType, {CI}.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None))',
                             HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Visible=W)},
        {f'{P}_lblDesc': txt(f'=If(IsBlank({CI}.Desc), "Description : non renseignée dans Melina.", "Description (Melina) : " & {CI}.Desc)',
                             x + 16, y + 118, w - 32, 36, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Tooltip=f'={CI}.Desc', Visible=W)},
        {f'{P}_lblTrajT': txt(f'="Trajet dans l\'ordre de passage · " & If({CI}.NbEt = 0, "trajet direct, aucune étape", {CI}.NbEt & '
                              f'If({CI}.NbEt > 1, " étapes", " étape"))', x + 16, y + 160, w - 32, 20, 10, '=gPal.Encre', '=FontWeight.Semibold',
                              Wrap='=false', Visible=W)},
        B23.gal(f'{P}_galTrajet', f'={TRAJET}', x + 16, y + 184, w - 32, 222, 40, ttpl, AccessibleLabel=f'="Trajet du circuit " & {CI}.Code', Visible=W),
    ]
    circ += F.lien(P, 'Hist', x + 10, y + 412, w - 20, '="Historique Melina de ce circuit  ›"',
                   f'=Set(gEnvHistCode, {CI}.Code); Set(gEnvHistCat, "tous"); Set(gEnvHist, Blank()); Navigate(Scr_EnvHisto, ScreenTransition.None)',
                   f'="Historique Melina du circuit " & {CI}.Code', W)
    circ += F.lien(P, 'Melina', x + 10, y + h - 46, 160, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                   '="Ouvrir l\'accueil de Melina dans un nouvel onglet"', V)
    circ += F.lien(P, 'Retour', x + 180, y + h - 46, 210, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                   '="Retour à l\'écran d\'où les circuits ont été ouverts"', V)

    # C1 · contrôle du trajet (Melina) et écarts (MIHA)
    x, y, w, h = 848, 184, 502, 240
    nc = f'{CI}.Ctrl = "Non conforme"'
    ctrl = F.section(P, 'Ctrl', x, y, w, h, '="Contrôle du trajet (Melina)"', W) + [
        {f'{P}_lblCtrlEtat': lbl(f'=Coalesce({CI}.Ctrl, "Non renseigné")', x + 16, y + 38, 150, 26, 10,
                                 f'=If({nc}, RGBA(26, 18, 6, 1), {CI}.Ctrl = "Conforme", gPal.Encre, gPal.Encre2)', '=FontWeight.Semibold',
                                 Align='=Align.Center', PaddingRight='=0', Fill=f'=If({nc}, gPal.Chaud, gPal.Transparent)', BorderColor='=gPal.TraitFort',
                                 BorderThickness=f'=If({nc}, 0, 1)',
                                 BorderStyle=f'=If({CI}.Ctrl = "Conforme" || {nc}, BorderStyle.Solid, BorderStyle.Dashed)', Visible=W)},
        {f'{P}_lblCtrlLe': txt(f'=If(IsBlank({CI}.CtrlLe), "aucune date de contrôle dans Melina", "enregistré le " & Text({CI}.CtrlLe, {DMY})) & '
                               f'If(IsBlank({CI}.TypeNom), "", " · vaut pour le type " & {CI}.TypeNom)', x + 176, y + 40, w - 192, 22, 9, '=gPal.Encre',
                               Wrap='=false', Visible=W)},
        {f'{P}_lblCtrlDet': txt(f'=If(IsBlank({CI}.CtrlDet), "Détails du contrôle : non renseignés dans Melina.", "Détails (Melina) : " & {CI}.CtrlDet)',
                                x + 16, y + 70, w - 32, 62, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Overflow='=Overflow.Scroll', Tooltip=f'={CI}.CtrlDet', Visible=W)},
        {f'{P}_lblEcarts': txt(f'={ECARTS}', x + 16, y + 136, w - 32, 70, 9, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', PaddingLeft='=8',
                               PaddingTop='=4', Overflow='=Overflow.Scroll', BorderColor=f'=If({CI}.NbEc > 0, gPal.Chaud, gPal.Trait)',
                               BorderThickness='=1', Visible=W)},
        {f'{P}_lblQual': lbl('="Affectations d\'un autre type que leur circuit : qualité des données  ›"', x + 16, y + 210, w - 32, 22, 10,
                             '=gPal.AccentTexte', Wrap='=false', Underline='=true', TabIndex='=0',
                             OnSelect='=Set(gEnvQual, "autre"); Set(gEnvQualCalc, true); Navigate(Scr_EnvQualite, ScreenTransition.None)',
                             HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Visible=f'{W} && {CI}.E1')},
    ]

    # C2 · BU desservies (Melina-Flow)
    x, y, w, h = 848, 436, 502, 242
    va = f'{W} && {CI}.NbAff > 0'
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + 16 + xx, y + 36, ww, 18, 9, '=gPal.Encre2', Wrap='=false', Visible=va)}
          for i, (t, xx, ww) in enumerate([('BU (fiche)', 0, 80), ('Type de déchet (≠ : autre type que le circuit)', 86, 282), ('Point de dépôt', 374, 96)])]
    atpl = [
        {f'{P}_lblAffBu': lbl('=ThisItem.BU', 0, 0, 80, 34, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false', Underline='=true', TabIndex='=0',
                              OnSelect='=Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvFicheBU, ScreenTransition.None)',
                              HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Tooltip='="Fiche de la BU " & ThisItem.BU')},
        {f'{P}_lblAffType': lbl('=If(ThisItem.Autre, "≠ ", "") & ThisItem.TypeNom', 86, 0, 230, 34, 9,
                                '=If(ThisItem.Autre, gPal.Chaud, gPal.AccentTexte)', Underline='=true', TabIndex='=0',
                                OnSelect='=Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)',
                                HoverFill='=gPal.Survol', PressedFill='=gPal.Actif',
                                Tooltip='=If(ThisItem.Autre, "Type différent de celui du circuit : à vérifier dans Melina", "Fiche du flux " & ThisItem.TypeNom)')},
        F.puce_classe(f'{P}_lblAffClasse', 322, 8),
        {f'{P}_lblAffPt': lbl('=Coalesce(ThisItem.Point, "—")', 374, 0, 96, 34, 9, '=If(IsBlank(ThisItem.PointId), gPal.Encre2, gPal.AccentTexte)',
                              Wrap='=false', Underline='=!IsBlank(ThisItem.PointId)', TabIndex='=If(IsBlank(ThisItem.PointId), -1, 0)',
                              OnSelect='=If(!IsBlank(ThisItem.PointId), Set(gEnvPtFiltre, "tout"); Set(gEnvPoint, ThisItem.PointId); '
                                       'Navigate(Scr_EnvPoints, ScreenTransition.None))',
                              HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Tooltip='="Point de dépôt " & ThisItem.Point')},
    ]
    aff = F.section(P, 'Aff', x, y, w, h, f'=With({{c: {CI}}}, If(c.NbAff = 0, "Desservi (Melina-Flow) · aucune affectation active sur cette révision", '
                    '"Desservi (Melina-Flow) · " & c.NbAff & If(c.NbAff > 1, " affectations", " affectation") & " · " & c.NbBu & " BU · " & '
                    'c.NbPts & If(c.NbPts > 1, " points de dépôt", " point de dépôt")))', W) + hd + [
        B23.gal(f'{P}_galAff', '=SortByColumns(Filter(colEnvCircAff, CircId = gEnvCirc), "Rang", SortOrder.Ascending, "BU", SortOrder.Ascending, '
                '"TypeNom", SortOrder.Ascending)', x + 16, y + 56, w - 32, 178, 34, atpl,
                AccessibleLabel=f'="Affectations du circuit " & {CI}.Code', Visible=va),
    ]
    pied = [{f'{P}_lblPied': txt('="Sources : Melina-Routing, Melina-Routing-Step, Melina-Flow, Melina-Type (classe), Helora - Business Units. MIHA n\'écrit rien '
                                 'dans Melina ; l\'état du contrôle est celui de Melina. Aucun nom de personne n\'est affiché."', 72, 690, 1278, 20, 9,
                                 '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [('"Circuits logistiques"', None)]
    return F.ecran('Scr_EnvCircuits', P, tete + filt + liste + circ + ctrl + aff + pied, fil, PREP)


ECRANS = {'Scr_EnvCircuits': circuits}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
