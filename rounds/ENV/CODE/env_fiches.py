"""MIHA, module Environnement, page 3 : fiche de la BU (Scr_EnvFicheBU, préfixe evb_) et fiche du flux (Scr_EnvFicheFlux, préfixe evf_).
Lecture seule sur Melina. Maquette : artboards « FicheBU » et « FicheFlux » ; décisions : rounds/ENV/TRAME_DECISION.md (3, 6, 7, 10).
Entrées :
  - fiche BU : gEnvSel (ID de la BU dans « Helora - Business Units »), posé par la coupe (bouton « Fiche de la BU ») ou par la fiche flux ;
  - fiche flux : gEnvType (ID de Melina-Type), posé par un clic sur une affectation de la fiche BU.
Rien d'inventé : pas de date d'effet (relevée sur 2 lignes seulement, non affichée) ni d'usage de BU (colonne absente) ; les obligations B2 ne s'affichent que pour un type que la
colonne « Classe réglementaire » range en B2, comme résumé à relire, jamais comme « conforme ».
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_tdb as E  # noqa: E402
import env_coupe as EC  # noqa: E402
from env_tdb import miha, T, B23, lbl, img, rect, bouton, statut, txt, svg, ico, HX, PRET, MELINA, LIRE  # noqa: E402

MIX = ('ClearCollect(colEnvPtsMix, Filter(Distinct(Filter(colEnvFlux, Classe = "B2"), PointId) As p, '
       '!IsEmpty(Filter(colEnvFlux As f, f.PointId = p.Value && f.Classe <> "B2"))))')
PREP = f'If(gEnvEtat <> "pret", {LIRE}); {MIX}'
BU = 'LookUp(colEnvBU, Id = gEnvSel)'
FXB = 'Filter(colEnvFlux, BuId = gEnvSel)'
TY = 'LookUp(colEnvType, ID = gEnvType)'
FXT = 'Filter(colEnvFlux, TypeId = gEnvType)'
AUTRE = 'ThisItem.Autre'
# écran des circuits (Scr_EnvCircuits) : accès depuis une ligne de galerie sur colEnvFlux (fiche du flux, points) : révision exacte de l'affectation
ALLER = ('If(!IsBlank(ThisItem.CircuitCode), Set(gEnvCirc, ThisItem.CircId); Set(gEnvCircFiltre, Blank()); '
         'Navigate(Scr_EnvCircuits, ScreenTransition.None))')



def section(P, nom, x, y, w, h, titre, vis):
    return [{f'{P}_rect{nom}': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=vis)},
            {f'{P}_lbl{nom}': txt(titre, x + 16, y + 10, w - 32, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2', Visible=vis)}]


def lien(P, nom, x, y, w, texte, action, etiquette, vis, icone=False):
    ch = []
    if icone:
        ch.append({f'{P}_img{nom}': img(ico('lien', f'{HX}AccentTexte', 16), x + 6, y + 6, 16, 16, Visible=vis)})
    ch += [{f'{P}_lbl{nom}': txt(texte, x + (28 if icone else 6), y, w - 30, 28, 11, '=gPal.AccentTexte', Underline='=true', Visible=vis)},
           {f'{P}_btn{nom}': bouton(x, y, w, 28, action, etiquette, Visible=vis)}]
    return ch


def puce_classe(nom, x, y, vis='=true'):
    return {nom: lbl('=If(ThisItem.Classe = "Hors AGW 1994", "hors", Coalesce(ThisItem.Classe, "n.c."))', x, y, 46, 18, 8, '=If(ThisItem.Classe = "B2", RGBA(26, 18, 6, 1), gPal.Encre2)',
                     '=FontWeight.Semibold', Align='=Align.Center', Fill='=If(ThisItem.Classe = "B2", gPal.Chaud, gPal.Transparent)',
                     BorderColor='=gPal.TraitFort', BorderThickness='=If(ThisItem.Classe = "B2", 0, 1)', Visible=vis,
                     DisplayMode='=DisplayMode.Disabled', DisabledColor='=Self.Color', DisabledFill='=Self.Fill',
                     DisabledBorderColor='=Self.BorderColor')}


def entete(P, fil, coupe=None, etage=None):
    ch = T.entete(P, fil)
    for nom, c in B23.T20._tous(ch):
        if nom == f'{P}_imgMetier':
            c['Properties']['Image'] = '=IcoMetier("environnement", "environnement", "#FFFFFF", gPal.HxChaudSurMarque)'
    return E.aller_env(ch, P, coupe, etage)


def etats(P, ouvrir, calc=None):
    """calc = (variable, texte) : l'écran prépare ses données après la lecture (Qualité) ; pendant ce calcul, le message remplace
    le contenu au lieu d'anciens chiffres (tests du 12/12, R13 ; ENV01)."""
    out = []
    for d in E.etats():
        (nom, c), = d.items()
        if nom == 'env_lblEtat' and calc:
            c['Properties']['Visible'] = f'=!({PRET}) || {calc[0]}'
            c['Properties']['Text'] = f'=If(gEnvEtat = "erreur", gEnvErreur, {PRET}, "{calc[1]}", "Lecture des listes Melina…")'
        if nom == 'env_btnReessayer':
            c['Properties']['OnSelect'] = f'=Set(gCharge, "Lecture des listes Melina…"); {LIRE}; {ouvrir}; Set(gCharge, "")'
        out.append({nom.replace('env_', f'{P}_', 1): c})
    return out


def ecran(nom, P, ch, fil, ouvrir, calc=None):
    ch = E.bandeau(P, f'Set(gCharge, "Lecture des listes Melina…"); {LIRE}; {ouvrir}; Set(gCharge, "")') + ch + etats(P, ouvrir, calc)
    ch = [{k.replace('evc_', f'{P}_', 1): v} for d in ch for k, v in d.items()]
    ch = B23.T20.insecables(ch)
    rail = [{k.replace('env_', f'{P}_', 1): v} for d in E.rail() for k, v in d.items()]
    import json
    rail = json.loads(json.dumps(rail).replace('env_', f'{P}_'))
    ch += statut(P, 32, 92) + entete(P, fil, etage=ouvrir if nom == 'Scr_EnvEtage' else None) + rail
    vis = T.ecran_vis('Set(gRail, false)', 'Set(gNav, Patch(gNav, {Metier: "environnement"}))',
                      f'Set(gCharge, "Lecture des listes Melina…"); ' + (E.NOMS + '; ' if nom == 'Scr_EnvFicheBU' else '') + f'{ouvrir}; Set(gCharge, "")')
    props = {'Fill': '=gPal.Fond', 'OnVisible': vis}
    if nom == 'Scr_EnvEtage':
        # une demande d'étage ou de local non servie (lecture en échec, redirection) ne doit pas resservir plus tard (relecture bis, B1, B2)
        props['OnHidden'] = '=Set(gEnvBuVoulu, ""); Set(gEnvLocVouluCode, "")'
    e = B23.T20._voile(nom, P, {'Properties': props, 'Children': ch})
    return miha.emit_screen(nom, e)


FIL0 = [('"Environnement"', '=Set(gNav, Patch(gNav, {Metier: "environnement"})); Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)'),
        ('"Tableau de bord"', '=Set(gMsg, ""); Navigate(Scr_EnvTdb, ScreenTransition.None)')]


# ====================================================================== fiche de la BU
def fiche_bu():
    P, V = 'evb', f'={PRET}'
    vis = f'={PRET} && !IsBlank({BU}.Id)'
    tete = [
        {f'{P}_lblTitre': lbl(f'="BU " & {BU}.Title & " · environnement"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt(f'="Étage " & {BU}.Etage & " du bloc " & {BU}.Bloc & ", site " & {BU}.Site & " (une BU = un étage, liste Helora - Business Units). '
                             'Lecture seule. « n.c. » : classe pas encore saisie dans Melina-Type."',
                             72, 124, 1000, 20, 10, '=gPal.Encre2')},
    ]
    # affectations
    x, y, w, h = 72, 152, 1000, 262
    entetes = [('Type de déchet (un clic ouvre la fiche du flux)', 16, 330), ('Classe', 352, 80), ('Point de dépôt', 440, 170), ('Circuit', 620, 360)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + xx, y + 38, ww, 18, 9, '=gPal.Encre2', Visible=vis)} for i, (t, xx, ww) in enumerate(entetes)]
    tpl = [
        {f'{P}_lblAffType': lbl('=ThisItem.TypeNom', 0, 0, 330, 34, 9, '=gPal.Encre', Wrap='=true', VerticalAlign='=VerticalAlign.Middle')},
        puce_classe(f'{P}_lblAffClasse', 336, 8),
        {f'{P}_lblAffPoint': lbl('=ThisItem.Point', 424, 0, 170, 34, 10, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblAffCirc': lbl(f'=Coalesce(ThisItem.CircuitCode, "aucun circuit") & If({AUTRE}, " · à vérifier : circuit " & ThisItem.CircuitType, "")',
                                604, 0, 360, 34, 10, f'=If({AUTRE}, gPal.Chaud, IsBlank(ThisItem.CircuitCode), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                                Underline='=!IsBlank(ThisItem.CircuitCode)', TabIndex='=If(IsBlank(ThisItem.CircuitCode), -1, 0)', OnSelect=f'={ALLER}',
                                HoverFill='=If(IsBlank(ThisItem.CircuitCode), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                                Tooltip='=If(IsBlank(ThisItem.CircuitCode), "Aucun circuit", "Circuit " & ThisItem.CircuitCode)')},
        {f'{P}_btnAff': bouton(0, 0, 600, 34, '=Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)',
                               '="Fiche du flux " & ThisItem.TypeNom & ", classe " & Coalesce(ThisItem.Classe, "non classé")', BorderColor='=gPal.Trait', BorderThickness='=0')},
    ]
    aff = section(P, 'Aff', x, y, w, h, '="Affectations de l\'étage (déchet, point de dépôt, circuit) · " & CountRows(' + FXB + ')', vis) + hd + [
        B23.gal(f'{P}_galAff', f'=SortByColumns({FXB}, "TypeNom")', x + 16, y + 58, w - 32, h - 70, 34, tpl,
                AccessibleLabel=f'="Affectations de la BU " & {BU}.Title', Visible=vis),
        {f'{P}_lblAffVide': txt('="Aucun flux renseigné dans Melina pour cette BU."', x + 16, y + 60, 600, 24, 10, '=gPal.Encre2',
                                Visible=f'{vis} && IsEmpty({FXB})')},
    ]
    # point de dépôt
    x, y, w, h = 72, 426, 492, 252
    mix = f'!IsEmpty(Filter({FXB}, PointId in colEnvPtsMix.Value))'
    pt = section(P, 'Pt', x, y, w, h, '="Point de dépôt"', vis) + [
        {f'{P}_lblPtNoms': txt(f'=If(IsEmpty({FXB}), "Aucun point de dépôt (pas de flux).", Concat(Distinct({FXB}, Point), Value, ", "))',
                               x + 16, y + 40, w - 32, 44, 12, '=gPal.Encre', '=FontWeight.Semibold', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
        {f'{P}_lblPtMix': txt(f'="Information · un point de cette BU reçoit du B2 et d\'autres flux."', x + 16, y + 84, w - 32, 22, 10, '=gPal.Encre',
                              Visible=f'{vis} && {mix}')},
        {f'{P}_lblPtAgw': txt('="AGW 30/06/1994 (résumé, à relire) : classes séparées à la collecte et au transport (art. 4), sauf mélange traité selon la classe la plus contraignante, B2 s\'il y en a (art. 3). Application au local de dépôt : à valider ; contenants séparés à vérifier sur place."',
                              x + 16, y + 108, w - 32, 62, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=f'{vis} && {mix}')},
        {f'{P}_lblPtLocal': txt('="Adéquation du local au stockage : non renseignée (type de local à confirmer)."', x + 16, y + 174, w - 32, 22, 9,
                                '=gPal.Encre2', Visible=f'{vis} && !IsEmpty({FXB})')},
    ]
    # contrôles et propositions
    x, y, w, h = 576, 426, 496, 252
    b2 = f'Filter({FXB}, Classe = "B2")'
    att = 'CountRows(Filter(colEnvProp, BUID = gEnvSel && PropStatus.Value = "En attente"))'
    ctrl = section(P, 'Ctrl', x, y, w, h, '="Contrôles et propositions"', vis) + [
        {f'{P}_lblCtrlCirc': txt('=If(gEnv.NbCirc = 0, "Aucun circuit actif dans Melina.", "Contrôle du circuit " & gEnv.CircCode & " (type " & gEnv.CircType & ") : "'
                                 ' & Lower(Coalesce(gEnv.CircCtrlEtat, "non renseigné")) & If(IsBlank(gEnv.CircCtrlLe), "", " le " & Text(gEnv.CircCtrlLe, "dd/mm/yyyy")) & " (vaut pour les flux " & gEnv.CircType & ")")',
                                 x + 16, y + 40, w - 32, 40, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top',
                                 Visible=f'{vis} && (gEnv.NbCirc = 0 || !IsEmpty(Filter({FXB}, CircuitCode = gEnv.CircCode && !Autre && !IsBlank(CircuitType))))')},
        {f'{P}_lblCtrlNa': txt(f'="Contrôle non applicable aux flux rattachés à un circuit d\'un autre type : " & Concat(Distinct(Filter({FXB}, Autre), TypeNom), Value, ", ") & "."',
                               x + 16, y + 84, w - 32, 54, 10, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top',
                               Visible=f'{vis} && !IsEmpty(Filter({FXB}, Autre))')},
        {f'{P}_lblCtrlProp': txt(f'={att} & If({att} > 1, " propositions", " proposition") & " du terrain en attente pour cette BU (groupe : " & gEnv.NbAtt & " sur " & gEnv.NbProp & ")"',
                                 x + 16, y + 142, w - 32, 40, 10, f'=If({att} > 0, gPal.Chaud, gPal.Encre)', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
        {f'{P}_lblCtrlRgpd': txt('="« À vérifier » : saisie à vérifier dans Melina par son propriétaire (contact non indiqué dans les listes). Aucun nom de personne affiché."',
                                 x + 16, y + 184, w - 32, 34, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
    ]
    # volet
    x, y, w, h = 1084, 152, 266, 526
    dl = [('Site', E.site_long(f'{BU}.Site') + f' & " · " & Coalesce(LookUp(colEnvPoleNom, Title = {BU}.Pole).Description, "pôle " & {BU}.Pole)'), ('Bloc', f'{BU}.Bloc'), ('Étage', f'{BU}.Etage'),
          ('Flux', f'With({{n: CountRows(Distinct({FXB}, TypeId))}}, n & If(n > 1, " types", " type") & " (" & gEnv.NbTypesTot & " au catalogue)")'),
          ('Classe B2', f'If(IsEmpty({b2}), "non", "oui (" & Concat(Distinct({b2}, TypeNom), Value, ", ") & ")")')]
    volet = [{f'{P}_rectVolet': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=V)},
             {f'{P}_lblBu': lbl(f'="BU " & {BU}.Title', x + 16, y + 12, w - 32, 26, 13, '=gPal.Encre', '=FontWeight.Semibold',
                                Role='=TextRole.Heading2', Wrap='=false', Visible=vis)}]
    for i, (k, v) in enumerate(dl):
        volet += [{f'{P}_lblK{i}': txt(f'="{k}"', x + 16, y + 48 + i * 40, 80, 36, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
                  {f'{P}_lblV{i}': txt(f'={v}', x + 96, y + 48 + i * 40, w - 112, 76 if k == 'Classe B2' else 36, 10, '=gPal.Encre',
                                       VerticalAlign='=VerticalAlign.Top', Visible=vis)}]
    volet += [{f'{P}_lblUsageNote': txt('="Usage de l\'étage : pas encore dans les listes (liste Melina-UsageBU prévue). Aucun score, aucun classement de BU."',
                                        x + 16, y + 300, w - 32, 54, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
              {f'{P}_lblIntrouvable': txt('="BU introuvable : choisissez-la sur la coupe."', x + 16, y + 16, w - 32, 40, 10, '=gPal.Encre2',
                                          Visible=f'={PRET} && IsBlank({BU}.Id)')}]
    volet += lien(P, 'Etage', x + 10, y + h - 116, w - 20, '="Locaux de l\'étage"', '=Navigate(Scr_EnvEtage, ScreenTransition.None)',
                  f'="Locaux de l\'étage " & {BU}.Title & " et points de dépôt"', V)
    volet += lien(P, 'Melina', x + 10, y + h - 80, w - 20, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                  '="Ouvrir l\'accueil de Melina dans un nouvel onglet"', V)
    volet += lien(P, 'Coupe', x + 10, y + h - 44, w - 20, '="Retour à l\'écran précédent"',
                  '=Back(ScreenTransition.None)', '="Retour à l\'écran d\'où la fiche a été ouverte"', V)
    pied = [{f'{P}_lblPied': txt('="Sources : Helora - Business Units, Melina-Flow, Melina-Type (classe), Melina-Routing, Melina-Propositions. '
                                 'MIHA n\'écrit rien dans Melina."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = FIL0 + [('"Coupe · " & ' + BU + '.Site', f'=Set(gEnvSite, {BU}.Site); Set(gMsg, ""); Navigate(Scr_EnvCoupe, ScreenTransition.None)'),
                  (f'If(IsBlank({BU}.Id), "BU", "BU " & {BU}.Bloc & "/" & {BU}.Etage)', None)]
    return ecran('Scr_EnvFicheBU', P, tete + aff + pt + ctrl + volet + pied, fil, PREP)


# ====================================================================== fiche du flux
def fiche_flux():
    P, V = 'evf', f'={PRET}'
    vis = f'={PRET} && !IsBlank({TY}.ID)'
    b2 = f'{TY}.\'Classe réglementaire\'.Value = "B2"'
    tete = [
        {f'{P}_lblTitre': lbl(f'="Flux · " & {TY}.Title', 72, 92, 820, 34, 18, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt(f'="Code Melina « " & {TY}.\'Code du déchet\' & " » ; classe : " & Coalesce({TY}.\'Classe réglementaire\'.Value, "non classé") & '
                             f'If({b2}, " (AGW 30/06/1994, art. 1, 6°)", "") & ". Lecture seule."', 72, 124, 820, 20, 10, '=gPal.Encre2')},
    ]
    x, y, w, h = 72, 152, 820, 172
    entetes = [('BU (un clic ouvre la fiche)', 16, 170), ('Point de dépôt', 196, 180), ('Circuit', 386, 420)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + xx, y + 38, ww, 18, 9, '=gPal.Encre2', Visible=vis)} for i, (t, xx, ww) in enumerate(entetes)]
    tpl = [
        {f'{P}_lblBuNom': lbl('=ThisItem.BU', 0, 0, 170, 26, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false', Underline='=true')},
        {f'{P}_lblBuPoint': lbl('=ThisItem.Point', 180, 0, 180, 26, 10, '=gPal.Encre', Wrap='=false')},
        {f'{P}_lblBuCirc': lbl(f'=Coalesce(ThisItem.CircuitCode, "aucun circuit") & If({AUTRE}, " · à vérifier : circuit " & ThisItem.CircuitType, "")',
                               370, 0, 418, 26, 10, f'=If({AUTRE}, gPal.Chaud, IsBlank(ThisItem.CircuitCode), gPal.Encre, gPal.AccentTexte)', Wrap='=false',
                               Underline='=!IsBlank(ThisItem.CircuitCode)', TabIndex='=If(IsBlank(ThisItem.CircuitCode), -1, 0)', OnSelect=f'={ALLER}',
                               HoverFill='=If(IsBlank(ThisItem.CircuitCode), gPal.Transparent, gPal.Survol)', PressedFill='=gPal.Actif',
                               Tooltip='=If(IsBlank(ThisItem.CircuitCode), "Aucun circuit", "Circuit " & ThisItem.CircuitCode)')},
        {f'{P}_btnBu': bouton(0, 0, 176, 26, '=Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvFicheBU, ScreenTransition.None)',
                              '="Fiche de la BU " & ThisItem.BU')},
    ]
    bus = section(P, 'Bus', x, y, w, h, '="BU desservies · " & CountRows(' + FXT + ')', vis) + hd + [
        B23.gal(f'{P}_galBus', f'=SortByColumns({FXT}, "BU")', x + 16, y + 58, w - 32, h - 64, 26, tpl,
                AccessibleLabel=f'="BU desservies par le flux " & {TY}.Title', Visible=vis),
        {f'{P}_lblBusVide': txt('="Aucune BU n\'a ce flux dans Melina."', x + 16, y + 60, 600, 24, 10, '=gPal.Encre2', Visible=f'{vis} && IsEmpty({FXT})')},
    ]
    x, y, w, h = 72, 336, 820, 214
    obl = section(P, 'Obl', x, y, w, h, f'=If({b2}, "Obligations de la classe B2 (résumé de l\'AGW, à relire)", "Obligations de classe")', vis) + [
        {f'{P}_lblOblTxt': txt('="• Classe B2 : AGW du 30/06/1994, art. 1, 6°." & Char(10) & "• Classes séparées à la collecte et au transport (art. 4), sauf '
                            'mélange traité selon la classe la plus contraignante, B2 s\'il y en a (art. 3)." & Char(10) & "• Collecteur agréé B2 (art. 11)." & Char(10) & '
                            '"• Preuves d\'élimination gardées 5 ans (art. 14)."', x + 16, y + 40, w - 32, 100, 10, '=gPal.Encre',
                            VerticalAlign='=VerticalAlign.Top', Visible=f'{vis} && {b2}')},
        {f'{P}_lblObl24': txt('="Stockage 24 h au plus, local étanche à accès restreint (annexe, point 2) : vise les installations de regroupement ou de '
                              'traitement ; application à l\'hôpital à confirmer."', x + 16, y + 140, w - 32, 36, 9, '=gPal.Encre2',
                              VerticalAlign='=VerticalAlign.Top', Visible=f'{vis} && {b2}')},
        {f'{P}_lblOblNote': txt(f'=If({b2}, "Résumé, pas le texte officiel : à relire mot à mot avant toute citation. MIHA ne juge pas le respect de ces obligations.", '
                                f'If(IsBlank({TY}.\'Classe réglementaire\'.Value), "Type non classé dans Melina-Type : aucune obligation de classe affichée.", "Classe " & {TY}.\'Classe réglementaire\'.Value & " : pas de rappel d\'obligation affiché dans MIHA."))', x + 16, y + h - 36, w - 32, 24, 9,
                                '=gPal.Encre2', Visible=vis)},
    ]
    x, y, w, h = 72, 562, 820, 116
    tuiles = ('"<defs><pattern id=\'h\' width=\'6\' height=\'6\' patternUnits=\'userSpaceOnUse\' patternTransform=\'rotate(45)\'>'
              '<rect width=\'3\' height=\'6\' fill=\'" & gPal.HxLigne & "\'/></pattern></defs>" & '
              'Concat(ForAll(Sequence(4), {i: Value, t: Index(["Collecteur", "Agrément et échéance", "Poids enlevés", "Coûts"], Value).Value}), '
              '"<g transform=\'translate(" & ((i - 1) * 197) & " 0)\'><rect x=\'0.5\' y=\'0.5\' width=\'186\' height=\'59\' fill=\'url(#h)\' stroke=\'" & '
              'gPal.HxTraitFort & "\' stroke-dasharray=\'3 2\'/><text x=\'10\' y=\'22\' font-size=\'12\' fill=\'" & gPal.HxEncre2 & "\'>" & t & "</text>'
              '<text x=\'10\' y=\'44\' font-size=\'12\' fill=\'" & gPal.HxEncre2 & "\'>pas de colonne</text></g>")')
    absn = section(P, 'Abs', x, y, w, h, '="Pas encore dans les listes"', vis) + [
        {f'{P}_imgAbs': img(svg(788, 60, tuiles), x + 16, y + 42, 788, 60,
                            AccessibleLabel='="Pas encore dans les listes : collecteur, agrément et échéance, poids enlevés, coûts ; aucune colonne dans les listes lues"', Visible=vis)}]
    x, y, w, h = 904, 152, 446, 526
    autre = f'!IsEmpty(Filter({FXT}, Autre))'
    dl = [('Code Melina', f'"« " & {TY}.\'Code du déchet\' & " » (code de liste, distinct de la classe)"'),
          ('Catégorie', f'{TY}.\'Catégorie\'.Value'),
          ('Classe', f'Coalesce({TY}.\'Classe réglementaire\'.Value, "non classé") & If({b2}, " · AGW, art. 1, 6°", "")'),
          ('Affectations', f'CountRows({FXT}) & If(IsEmpty({FXT}), "", ", " & Concat(Distinct({FXT}, Site), Value, ", "))'),
          ('Circuit', f'If(IsEmpty({FXT}), "—", Concat(Distinct({FXT}, Coalesce(CircuitType, "aucun")), Value, ", ") & If({autre}, " (circuit d\'un autre type)", ""))'),
          ('Contrôle', f'If(!IsEmpty(Filter({FXT}, !Autre && !IsBlank(CircuitType) && CircuitCode = gEnv.CircCode)), Lower(Coalesce(gEnv.CircCtrlEtat, "non renseigné")) & If(IsBlank(gEnv.CircCtrlLe), "", " le " & Text(gEnv.CircCtrlLe, "dd/mm/yyyy")), "non applicable : aucun contrôle ne porte sur ce type")')]
    volet = [{f'{P}_rectVolet': rect(x, y, w, h, '=gPal.Surface', BorderColor='=gPal.Trait', BorderThickness='=1', Visible=V)},
             {f'{P}_lblType': lbl(f'={TY}.Title', x + 16, y + 10, w - 32, 40, 12, '=gPal.Encre', '=FontWeight.Semibold', Role='=TextRole.Heading2',
                                  Wrap='=true', VerticalAlign='=VerticalAlign.Top', Visible=vis)}]
    for i, (k, v) in enumerate(dl):
        volet += [{f'{P}_lblK{i}': txt(f'="{k}"', x + 16, y + 56 + i * 42, 110, 38, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=vis)},
                  {f'{P}_lblV{i}': txt(f'={v}', x + 130, y + 56 + i * 42, w - 146, 38, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', Visible=vis)}]
    volet += [{f'{P}_lblAlerte': txt('="À vérifier dans Melina par son propriétaire : des affectations de ce flux sont rattachées à un circuit d\'un autre type. " & If(' + E.TEST + ', "Données de test ou à corriger.", "Données à corriger.")',
                                     x + 16, y + 316, w - 32, 64, 10, '=gPal.Chaud', VerticalAlign='=VerticalAlign.Top',
                                     BorderColor='=gPal.Chaud', BorderThickness='=1', PaddingLeft='=10', PaddingTop='=6', Visible=f'{vis} && {autre}')},
              {f'{P}_lblIntrouvable': txt('="Type de déchet introuvable : ouvrez-le depuis une fiche de BU."', x + 16, y + 16, w - 32, 40, 10, '=gPal.Encre2',
                                          Visible=f'={PRET} && IsBlank({TY}.ID)')}]
    volet += lien(P, 'Types', x + 10, y + h - 116, w - 20, '="Catalogue des types de déchets"', '=Set(gEnvTypFiltre, "tous"); Navigate(Scr_EnvTypes, ScreenTransition.None)',
                  '="Catalogue des types de déchets de Melina, avec leur classe et leur usage"', V)
    volet += lien(P, 'Melina', x + 10, y + h - 80, w - 20, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                  '="Ouvrir l\'accueil de Melina dans un nouvel onglet"', V)
    volet += lien(P, 'Tdb', x + 10, y + h - 44, w - 20, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                  '="Retour à l\'écran d\'où la fiche a été ouverte"', V)
    pied = [{f'{P}_lblPied': txt('="Sources : Melina-Type (classe), Melina-Flow, Melina-Routing. AGW du 30/06/1994 : résumé de la version Wallex au 08/04/2020, non relu mot à mot. MIHA n\'écrit rien dans Melina."',
                                 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = FIL0 + [(f'"Flux · " & Coalesce({TY}.Title, "")', None)]
    return ecran('Scr_EnvFicheFlux', P, tete + bus + obl + absn + volet + pied, fil, PREP)


ECRANS = {'Scr_EnvFicheBU': fiche_bu, 'Scr_EnvFicheFlux': fiche_flux}

if __name__ == '__main__':
    import yaml
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = E.bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
