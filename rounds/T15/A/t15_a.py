"""MIHA, T15, table A : historique de l'étage sur Scr_Etage (mode Locaux) et bascule Locaux / Services depuis la coupe.

Post-traitement exact (chaque remplacement compté, assert), appliqué APRÈS rounds/T14/F/optim.py :
    y = t15_a.ecran(nom, optim.ecran(nom, y))

Ce qui change
- Scr_Coupe : les tuiles « Locaux » / « Services » posent gEtageVue avant d'ouvrir Scr_Etage.
- Scr_Etage, zone de droite sous le plan (x 1000-1340, y 372-744) :
    gEtageVue = "services"  -> services de l'étage, comme aujourd'hui (aucun changement visible) ;
    sinon (défaut, Locaux)  -> « Historique de l'étage » : frise des changements, du plus récent au plus ancien.
  Le titre et le sous-titre existants sont réutilisés (texte selon le mode) ; la galerie des services est masquée en mode
  Locaux ; « Tout afficher » (filtre de service actif) reste visible dans les deux modes.
- Lecture : journal MIHA et détails Heloise de l'étage (StartsWith délégable), en PARALLÈLE de la lecture d'étage
  (même Concurrent), seulement en mode Locaux, cache par étage 10 min (gHistCle / gHistQuand), colHistEtage préparée une fois.
- Invalidation (gHistCle = "") : entrée de Scr_Relire et de Scr_Utilisation, « Réécrire le journal » (fiche, influences),
  Actualiser de l'étage.

Noms introduits : gEtageVue, gHistLire, gHistCle, gHistQuand, gHistJ, gHistH, colJourEt, colHelEt, colTmpH, colHistEtage.
"""
import re
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
import optim as O
from build import C, emit_ctrl

K = O.K                      # gNav.Site & "/" & gNav.Bloc & "/" & gNav.Etage & "/"
TTL = O.TTL                  # 10 min
FONT = "=Font.'Segoe UI'"
SURVOL = '=If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))'
APPUI = '=If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))'
LOCAUX = 'gEtageVue <> "services"'
SERVICES = 'gEtageVue = "services"'
NOUVEAUX = ('gEtageVue', 'gHistLire', 'gHistCle', 'gHistQuand', 'gHistJ', 'gHistH', 'colJourEt', 'colHelEt', 'colTmpH', 'colHistEtage')
rep, rep_prop = O.rep, O.rep_prop

# ================================================================== lecture (deux branches du Concurrent) et préparation
LIRE_SI = f'Set(gHistLire, {LOCAUX} && (gHistCle <> {K} || DateDiff(gHistQuand, Now(), TimeUnit.Minutes) >= {TTL}))'
BR_J = (f"If(gHistLire, IfError(ClearCollect(colJourEt, Filter('MIHA - Journal des locaux', StartsWith(Title, {K}))); Set(gHistJ, true), "
        'Clear(colJourEt); Set(gHistJ, false)))')
BR_H = (f"If(gHistLire, IfError(ClearCollect(colHelEt, Filter('Heloise - Room Change Request Details', StartsWith(Room_Number, {K}))); Set(gHistH, true), "
        'Clear(colHelEt); Set(gHistH, false)))')
NUM = 'Last(Split({c}, "/")).Value'
# même lecture que la fiche du local (colHist) : demandes « M » déjà dans le journal, V2 depuis Heloise seulement
PREPARE = (
    'If(gHistLire, '
    "ClearCollect(colTmpH, ForAll(colJourEt, {Tri: 'Créé', Code: Title, Num: " + NUM.format(c='Title') + ', Quoi: Champ, '
    'Avant: Coalesce(Avant, "vide"), Apres: Coalesce(Apres, "vide"), '
    'Pourquoi: If(Origine = "Changement d\'utilisation", "Changement d\'utilisation · ", "") & Coalesce(Motif, Origine) & '
    'If(IsBlank(Demande), "", " · demande " & Demande)})); '
    "Collect(colTmpH, ForAll(Filter(colHelEt, !StartsWith(ID_Request, \"M\")), With({dn: Room_Name <> Room_Projete, ds: Service_Name <> 'Service_Projeté'}, "
    "{Tri: 'Créé', Code: Room_Number, Num: " + NUM.format(c='Room_Number') + ', '
    'Quoi: If(dn && ds, "Nom et service", ds, "Service", "Nom du local"), '
    "Avant: If(dn && ds, Room_Name & \" · \" & Service_Name, ds, Service_Name, Room_Name), "
    "Apres: If(dn && ds, Room_Projete & \" · \" & 'Service_Projeté', ds, 'Service_Projeté', Room_Projete), "
    'Pourquoi: "Demande Heloise " & ID_Request & " (V2)"}))); '
    'ClearCollect(colHistEtage, SortByColumns(colTmpH, "Tri", SortOrder.Descending)); Clear(colTmpH); '
    f'Set(gHistCle, If(gHistJ && gHistH, {K}, "")); Set(gHistQuand, Now()))')


def avec_histoire(lecture_etage):
    """La lecture d'étage devient la première branche d'un Concurrent ; les deux lectures d'historique tournent à côté."""
    # IfError de la lecture d'étage : la branche normale finissait par Clear(colTmp) (table), la branche d'erreur par Set (booléen).
    # Dans un Concurrent on ne prend pas ce risque (erreur de type réelle en T14) : la branche normale rend true.
    lecture_etage = rep(lecture_etage, 'Clear(colTmp), Set(gMsg, "Lecture impossible', 'Clear(colTmp); true, Set(gMsg, "Lecture impossible')
    return f'{LIRE_SI}; Concurrent({lecture_etage}, {BR_J}, {BR_H}); {PREPARE}'


# lecture d'étage telle que l'écrit optim.py (OnVisible et eta_btnVoir : identique ; eta_btnCharger : sans le cache)
DEB_CACHE = f'If(IsBlank(LookUp(colEtagesLus, Cle = {K} && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), '
FIN_CACHE = f'Set(gEtageVu, {K}))'
DEB_FORCE = 'With({k: ' + K + '}, Set(gT1, Now());'
FIN_FORCE = 'Set(gEtageVu, k); Set(gFicheCle, ""))'


def _segment(txt, debut, fin):
    a = txt.index(debut)
    b = txt.index(fin, a) + len(fin)
    return txt[a:b]


# ================================================================== frise (galerie)
POINT = ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'12\'>'
         '<circle cx=\'6\' cy=\'6\' r=\'4\' fill=\'" & gPal.HxFond & "\' stroke=\'" & gPal.HxAccentTexte & "\' stroke-width=\'2\'/></svg>")')
H_LIGNE = 62
GX = 74          # colonne du contenu (le n° du local fait gouttière)
GW = 322 - GX    # largeur utile (barre de défilement comprise)


def lbl(text, x, y, w, h, size, color, weight=None, **kw):
    v = lambda z: str(z) if str(z).startswith('=') else f'={z}'
    p = {'Text': text, 'X': v(x), 'Y': v(y), 'Width': v(w), 'Height': v(h), 'Font': FONT, 'Size': v(size), 'Color': color,
         'PaddingLeft': '=0'}
    if weight:
        p['FontWeight'] = weight
    p.update(kw)
    return C('Label@2.5.1', p)


def controles_histoire():
    P = 'eta'
    ouvrir = '=Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, ScreenTransition.None)'
    tpl = [
        {f'{P}_rectHistFil': C('Rectangle@2.3.0', {'X': '=19', 'Y': '=0', 'Width': '=2', 'Height': f'={H_LIGNE}', 'Fill': '=gPal.Trait'})},
        {f'{P}_imgHistPoint': C('Image@2.2.3', {'Image': '=' + POINT, 'X': '=14', 'Y': '=7', 'Width': '=12', 'Height': '=12',
                                                'ImagePosition': '=ImagePosition.Fit'})},
        {f'{P}_lblHistNum': lbl('=ThisItem.Num', 32, 2, GX - 34, 22, 11, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false')},
        {f'{P}_lblHistQuoi': lbl('=ThisItem.Quoi', GX, 2, GW - 80, 22, 11, '=gPal.Encre', '=FontWeight.Semibold', Wrap='=false',
                                 Tooltip='=ThisItem.Quoi')},
        {f'{P}_lblHistDate': lbl('=Text(ThisItem.Tri, "dd/mm/yyyy")', GX + GW - 78, 2, 78, 22, 10, '=gPal.Encre2', Align='=Align.Right', Wrap='=false',
                                 Tooltip='=Text(ThisItem.Tri, "dd/mm/yyyy hh:mm")')},
        {f'{P}_lblHistAvant': lbl('=ThisItem.Avant', GX, 22, '=Min(LargeurTexte(ThisItem.Avant, 10, false) + 4, 120)', 20, 10, '=gPal.Encre2',
                                  Strikethrough='=ThisItem.Avant <> "vide"', Wrap='=false', Tooltip='="Avant : " & ThisItem.Avant')},
        {f'{P}_lblHistFleche': lbl('="→"', f'=eta_lblHistAvant.X + eta_lblHistAvant.Width + 2', 22, 16, 20, 10, '=gPal.Encre2', Align='=Align.Center')},
        {f'{P}_lblHistApres': lbl('=ThisItem.Apres', '=eta_lblHistFleche.X + 18', 22, f'={GX + GW} - eta_lblHistFleche.X - 18', 20, 10, '=gPal.Encre',
                                  '=FontWeight.Semibold', Wrap='=false', Tooltip='="Après : " & ThisItem.Apres')},
        {f'{P}_lblHistMotif': lbl('=ThisItem.Pourquoi', GX, 40, GW, 18, 10, '=gPal.Encre2', Italic='=true', Wrap='=false', Tooltip='=ThisItem.Pourquoi')},
        {f'{P}_btnHist': C('Rectangle@2.3.0', {
            'X': '=0', 'Y': '=0', 'Width': '=Parent.TemplateWidth', 'Height': f'={H_LIGNE}', 'Fill': '=gPal.Transparent', 'HoverFill': SURVOL,
            'PressedFill': APPUI, 'FocusedBorderColor': '=gPal.Focus', 'FocusedBorderThickness': '=2', 'OnSelect': ouvrir,
            'AccessibleLabel': '="Local " & ThisItem.Num & ", " & Text(ThisItem.Tri, "dd/mm/yyyy") & ", " & ThisItem.Quoi & " : " & ThisItem.Avant & " devient " & '
                               'ThisItem.Apres & ". " & ThisItem.Pourquoi & ". Ouvrir la fiche"',
            'TabIndex': '=0', 'BorderThickness': '=0'})},
    ]
    gal = C('Gallery@2.15.0', {
        'Items': '=colHistEtage', 'X': '=1000', 'Y': '=434', 'Width': '=340', 'Height': '=310', 'TemplateSize': f'={H_LIGNE}',
        'TemplatePadding': '=0', 'ShowScrollbar': '=true', 'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'Visible': f'={LOCAUX}',
        'AccessibleLabel': '="Historique des locaux de l\'étage, du plus récent au plus ancien. Un clic ouvre la fiche du local"'},
        tpl, 'Vertical')
    vide = lbl('="Aucun changement enregistré pour cet étage."', 1010, 440, 320, 44, 11, '=gPal.Encre2',
               Visible=f'={LOCAUX} && IsEmpty(colHistEtage) && (gHistJ || gHistH)', VerticalAlign='=VerticalAlign.Top')
    out = []
    for n, s in ((f'{P}_galHist', gal), (f'{P}_lblHistVide', vide)):
        out += emit_ctrl(n, s, 6)
    return '\n'.join(out)


SOUS_TITRE = ('If(!gHistJ && !gHistH, "Historique non lu · Actualiser pour réessayer", IsEmpty(colHistEtage), "Journal MIHA et demandes Heloise", '
              'With({n: CountRows(colHistEtage)}, n & If(n > 1, " changements", " changement") & " · dernier le " & '
              'Text(First(colHistEtage).Tri, "dd/mm/yyyy") & If(gHistJ && gHistH, " · un clic ouvre la fiche", " · lecture incomplète")))')


# ================================================================== outils YAML
def _prop(y, ctl, prop):
    a, b = O._spans(y)[(ctl, prop)]
    bloc = y[a:b]
    ind = len(bloc) - len(bloc.lstrip())
    if re.match(r'^\s*[A-Za-z]+:\s*\|-?\s*$', bloc.split('\n')[0]):
        fx = ' '.join(l.strip() for l in bloc.split('\n')[1:])
    else:
        fx = bloc.split(':', 1)[1].strip()
    assert fx.startswith('='), (ctl, prop)
    return a, b, ind, fx[1:]


def set_prop(y, ctl, prop, f):
    """Réécrit ctl.prop avec f(ancienne formule) ; toujours en bloc |- (aucun « : » sur une ligne simple)."""
    a, b, ind, fx = _prop(y, ctl, prop)
    neuf = f(fx)
    assert neuf != fx
    return y[:a] + f'{" " * ind}{prop}: |-\n{" " * (ind + 2)}={neuf}' + y[b:]


def add_prop(y, ctl, apres, prop, fx):
    """Ajoute ctl.prop juste après la propriété « apres »."""
    sp = O._spans(y)
    assert (ctl, prop) not in sp, (ctl, prop)
    a, b, ind, _ = _prop(y, ctl, apres)
    return y[:b] + f'\n{" " * ind}{prop}: |-\n{" " * (ind + 2)}={fx}' + y[b:]


# ================================================================== écrans
def _etage(y):
    # 1) lecture parallèle : OnVisible et eta_btnVoir (même texte), eta_btnCharger (lecture forcée + historique forcé)
    seg = _segment(y, DEB_CACHE, FIN_CACHE)
    y = rep(y, seg, avec_histoire(seg), 2)
    a, b, _, fx = _prop(y, 'eta_btnCharger', 'OnSelect')
    seg2 = _segment(fx, DEB_FORCE, FIN_FORCE)
    y = set_prop(y, 'eta_btnCharger', 'OnSelect', lambda f: rep(f, seg2, 'Set(gHistCle, ""); ' + avec_histoire(seg2)))
    # 2) zone de droite : titre et sous-titre selon le mode, services masqués en mode Locaux
    y = set_prop(y, 'eta_lblServT', 'Text', lambda f: rep(f, '"Services de l\'étage"', f'If({SERVICES}, "Services de l\'étage", "Historique de l\'étage")'))
    y = set_prop(y, 'eta_lblServS', 'Text', lambda f: f'If({SERVICES}, {f}, {SOUS_TITRE})')
    y = add_prop(y, 'eta_galServices', 'BorderThickness', 'Visible', SERVICES)
    # 3) frise, insérée juste après la galerie des services (même rang de profondeur)
    y = rep(y, '\n      - eta_btnCharger:\n', '\n' + controles_histoire() + '\n      - eta_btnCharger:\n')
    return y


def _coupe(y):
    return rep_prop(y, 'cou_btnAcces', 'OnSelect', 'If(ThisItem.pret, Navigate(Scr_Etage, ScreenTransition.None)',
                    'If(ThisItem.pret, Set(gEtageVue, ThisItem.k); Navigate(Scr_Etage, ScreenTransition.None)')


def _invalide(y):
    return rep(y, O.INVALIDE, O.INVALIDE + 'Set(gHistCle, ""); ')


def _journal(y):
    return rep(y, 'Set(gMsg, "Journal écrit.")', 'Set(gHistCle, ""); Set(gMsg, "Journal écrit.")')


TRAITE = {'Scr_Etage': _etage, 'Scr_Coupe': _coupe, 'Scr_Relire': _invalide, 'Scr_Utilisation': _invalide,
          'Scr_Local': _journal, 'Scr_Influences': _journal}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    return f(yaml_txt) if f else yaml_txt


def formules(en_txt):
    for nom in NOUVEAUX:
        assert not re.search(rf'\b{nom}\b', en_txt), f'nom déjà pris dans App.Formulas : {nom}'
    return en_txt
