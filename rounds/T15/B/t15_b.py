"""MIHA, T15, table B : historique de l'étage dans la zone « Services de l'étage » de Scr_Etage.

Post-traitement exact (assert) appliqué après rounds/T14/F/optim.py : ecran(nom, yaml) -> yaml.
- Scr_Coupe : la tuile Locaux / Services de cou_galAcces pose gEtageMode (« locaux » ou « services ») avant Navigate.
- Scr_Etage : historique lu dans les 3 chemins de lecture (OnVisible, eta_btnVoir, eta_btnCharger), en parallèle
  avec la lecture d'étage quand elle a lieu ; cache gHistCle + gHistQuand (10 min) ; colHistEtage préparée une fois ;
  galerie eta_galHist (x 1000-1340, y 434-744) sans calcul par ligne ; services inchangés en mode « services ».
- Scr_Relire, Scr_Utilisation (entrée) et Scr_Influences (« Réécrire le journal ») : Set(gHistCle, "").
Syntaxe en-US. Toute formule nouvelle ou modifiée est écrite en bloc |- (aucune ligne simple avec « : »).
"""
import re
import sys

sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
import optim as O  # noqa: E402  (rep, rep_prop, _spans, K)

rep, rep_prop, _spans, K = O.rep, O.rep_prop, O._spans, O.K
TTL = O.TTL
LOCAUX = 'gEtageMode <> "services"'          # défaut (gEtageMode vide) : Locaux
SERVICES = 'gEtageMode = "services"'

# ---------------------------------------------------------------- lecture (délégable) et préparation
JOURNAL = 'MIHA - Journal des locaux'
HELDET = 'Heloise - Room Change Request Details'


def lire_j(k):
    return (f"IfError(ClearCollect(colHistJ, Filter('{JOURNAL}', StartsWith(Title, {k}))); Set(gHistE1, false), "
            f'Clear(colHistJ); Set(gHistE1, true))')


def lire_d(k):
    return (f"IfError(ClearCollect(colHistD, Filter('{HELDET}', StartsWith(Room_Number, {k}))); Set(gHistE2, false), "
            f'Clear(colHistD); Set(gHistE2, true))')


def nom_loc(code):
    return f'Last(Split({code}, "/")).Value & If(IsBlank(l.\'Nom local\'), "", " · " & l.\'Nom local\')'


# même format que colHist de la fiche (T13 a_t13.py) + Code, Num, Local, ID pour la ligne et le clic
PREPARE = (
    'With({f: Filter(colLocaux, StartsWith(Title, k))}, '
    'ClearCollect(colHistTmp, ForAll(colHistJ As j, With({l: LookUp(f, Title = j.Title)}, '
    "{Tri: j.'Créé', Quand: Text(j.'Créé', \"dd/mm/yyyy hh:mm\"), Qui: j.'Créé par'.DisplayName, "
    f'Code: j.Title, Num: Last(Split(j.Title, "/")).Value, Local: {nom_loc("j.Title")}, ID: l.ID, '
    'Quoi: j.Champ & " : " & Coalesce(j.Avant, "vide") & " → " & Coalesce(j.Apres, "vide"), '
    'Pourquoi: j.Origine & If(IsBlank(j.Motif), "", " · " & j.Motif) & If(IsBlank(j.Demande), "", " · demande " & j.Demande)}))); '
    'Collect(colHistTmp, ForAll(Filter(colHistD, !StartsWith(ID_Request, "M")) As h, With({l: LookUp(f, Title = h.Room_Number)}, '
    "{Tri: h.'Créé', Quand: Text(h.'Créé', \"dd/mm/yyyy\"), Qui: h.'Créé par'.DisplayName, "
    f'Code: h.Room_Number, Num: Last(Split(h.Room_Number, "/")).Value, Local: {nom_loc("h.Room_Number")}, ID: l.ID, '
    'Quoi: "Nom : " & h.Room_Name & " → " & h.Room_Projete & " · Service : " & h.Service_Name & " → " & h.\'Service_Projeté\', '
    'Pourquoi: "Demande Heloise " & h.ID_Request & " (V2)"})))); '
    'ClearCollect(colHistEtage, SortByColumns(colHistTmp, "Tri", SortOrder.Descending)); Clear(colHistTmp)')

# avant la lecture d'étage : faut-il lire l'historique ? (mode Locaux et cache absent ou de plus de 10 min)
PRE = (f'Set(gHistLire, {LOCAUX} && !(gHistCle = {K} && DateDiff(gHistQuand, Now(), TimeUnit.Minutes) < {TTL})); '
       'Set(gHistLuCle, ""); ')
# après : lecture si elle n'a pas eu lieu en parallèle (étage en cache), puis préparation une seule fois
POST = ('If(gHistLire, With({k: gEtageVu}, If(gHistLuCle <> k, Concurrent(' + lire_j('k') + ', ' + lire_d('k') + ')); '
        + PREPARE + '; Set(gHistQuand, Now()); Set(gHistCle, If(gHistE1 || gHistE2, "", k)); Set(gHistLire, false))); ')

ETAGE_LIT = ("IfError(ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, gCleEtage))); RemoveIf(colLocaux, StartsWith(Title, k)); "
             'Collect(colLocaux, colTmp); RemoveIf(colEtagesLus, Cle = k); Collect(colEtagesLus, {Cle: k, Quand: Now(), N: CountRows(colTmp), '
             'Ms: DateDiff(gT1, Now(), TimeUnit.Milliseconds)}); Clear(colTmp), Set(gMsg, "Lecture impossible des locaux de " & k & '
             '". Réessayez avec Actualiser."))')
# lecture d'étage + journal + Heloise en parallèle (aucune variable partagée entre branches, pas de UpdateContext)
ETAGE_LIT_N = (f'Concurrent({ETAGE_LIT}, If(gHistLire, {lire_j("k")}), If(gHistLire, {lire_d("k")})); '
               'If(gHistLire, Set(gHistLuCle, k))')
TEST_ETAGE = 'If(IsBlank(LookUp(colEtagesLus, Cle = ' + K + ' && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), With({k: '
FIN = 'Set(gCharge, "")'


# ---------------------------------------------------------------- outils YAML
def _ligne_prop(ind, k, v):
    """Propriété : ligne simple si sans « : », « # » ni guillemet (comme le générateur), sinon bloc |-."""
    if any(c in v for c in ':#"\''):
        return [f'{" " * ind}{k}: |-', f'{" " * (ind + 2)}={v}']
    return [f'{" " * ind}{k}: ={v}']


def remplace_prop(y, ctl, prop, fx):
    """Réécrit ctl.prop (toujours en bloc |-)."""
    sp = _spans(y)
    assert (ctl, prop) in sp, (ctl, prop)
    a, b = sp[(ctl, prop)]
    ind = len(y[a:b]) - len(y[a:b].lstrip())
    return y[:a] + f'{" " * ind}{prop}: |-\n{" " * (ind + 2)}={fx}' + y[b:]


def valeur(y, ctl, prop):
    a, b = _spans(y)[(ctl, prop)]
    t = y[a:b].split(':', 1)[1].strip()
    if t.startswith('|'):
        t = ' '.join(l.strip() for l in t.split('\n')[1:])
    assert t.startswith('='), (ctl, prop)
    return t[1:]


def ajoute_prop(y, ctl, prop, fx):
    assert (ctl, prop) not in _spans(y), (ctl, prop)
    m = re.search(rf'\n(\s+)- {ctl}:\n\s+Control: [^\n]+\n(?:\s+Variant: [^\n]+\n)?(\s+)Properties:\n', y)
    assert m, ctl
    ind = len(m.group(2)) + 2
    return y[:m.end()] + '\n'.join(_ligne_prop(ind, prop, fx)) + '\n' + y[m.end():]


def controle(nom, typ, props, ind, enfants=(), variant=None):
    out = [f'{" " * ind}- {nom}:', f'{" " * (ind + 4)}Control: {typ}']
    if variant:
        out.append(f'{" " * (ind + 4)}Variant: {variant}')
    out.append(f'{" " * (ind + 4)}Properties:')
    for k, v in props:
        out += _ligne_prop(ind + 6, k, v)
    if enfants:
        out.append(f'{" " * (ind + 4)}Children:')
        for e in enfants:
            out += e
    return out


FONT = ('Font', "Font.'Segoe UI'")


def label(nom, texte, x, y, w, h, size, color, ind, *extra):
    return controle(nom, 'Label@2.5.1', [('Text', texte), ('X', str(x)), ('Y', str(y)), ('Width', str(w)), ('Height', str(h)), FONT,
                                         ('Size', str(size)), ('Color', color), ('PaddingLeft', '0'), *extra], ind)


# ---------------------------------------------------------------- zone historique (sobre ; le design vient de la table A)
VIS = ('Visible', LOCAUX)
OUVRIR = ('If(locSel, If(ThisItem.ID in colSel.ID, RemoveIf(colSel, ID = ThisItem.ID), Collect(colSel, {ID: ThisItem.ID})), '
          'Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, ScreenTransition.None))')


def zone_hist():
    i = 12  # enfants de galerie
    ligne = [
        controle('eta_rectHistSep', 'Rectangle@2.3.0', [('X', '0'), ('Y', '0'), ('Width', 'Parent.TemplateWidth'), ('Height', '1'),
                                                        ('Fill', 'gPal.Trait')], i),
        label('eta_lblHistLoc', 'ThisItem.Local', 16, 4, 200, 20, 11, 'gPal.Encre', i, ('FontWeight', 'FontWeight.Semibold'), ('Wrap', 'false')),
        label('eta_lblHistQuand', 'ThisItem.Quand', 216, 4, 108, 20, 10, 'gPal.Encre2', i, ('Align', 'Align.Right'), ('Wrap', 'false')),
        label('eta_lblHistQuoi', 'ThisItem.Quoi', 16, 24, 308, 18, 10, 'gPal.Encre', i, ('Wrap', 'false')),
        label('eta_lblHistPq', 'ThisItem.Pourquoi & " · " & ThisItem.Qui', 16, 42, 308, 16, 9, 'gPal.Encre2', i, ('Wrap', 'false')),
        controle('eta_btnHist', 'Rectangle@2.3.0', [
            ('X', '0'), ('Y', '0'), ('Width', 'Parent.TemplateWidth'), ('Height', '62'), ('Fill', 'gPal.Transparent'),
            ('HoverFill', 'If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))'),
            ('PressedFill', 'If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))'),
            ('FocusedBorderColor', 'gPal.Focus'), ('FocusedBorderThickness', '2'), ('OnSelect', OUVRIR),
            ('AccessibleLabel', '"Ouvrir la fiche du local " & ThisItem.Local & ", " & ThisItem.Quand & ", " & ThisItem.Quoi'),
            ('Tooltip', 'ThisItem.Quoi & Char(10) & ThisItem.Pourquoi & " · " & ThisItem.Qui'),
            ('TabIndex', '0'), ('BorderThickness', '0'),
            ('DisplayMode', 'If(IsBlank(ThisItem.ID), DisplayMode.Disabled, DisplayMode.Edit)')], i),
    ]
    out = []
    out += label('eta_lblHistT', '"Historique de l\'étage"', 1010, 384, 220, 24, 13, 'gPal.Encre', 6,
                 ('FontWeight', 'FontWeight.Semibold'), ('Role', 'TextRole.Heading2'), VIS)
    out += label('eta_lblHistS', 'If(IsEmpty(colHistEtage), "", CountRows(colHistEtage) & If(CountRows(colHistEtage) > 1, " changements", '
                 '" changement") & " · plus récents d\'abord · un clic ouvre la fiche")', 1010, 408, 320, 20, 10, 'gPal.Encre2', 6,
                 ('Wrap', 'false'), VIS)
    out += controle('eta_galHist', 'Gallery@2.15.0', [
        ('Items', 'colHistEtage'), ('X', '1000'), ('Y', '434'), ('Width', '340'), ('Height', '310'), ('TemplateSize', '62'),
        ('TemplatePadding', '0'), ('ShowScrollbar', 'true'), ('Fill', 'gPal.Transparent'), ('BorderThickness', '0'),
        ('AccessibleLabel', '"Historique des locaux de l\'étage " & gNav.Etage & ", plus récents d\'abord"'), VIS], 6, ligne, 'Vertical')
    out += label('eta_lblHistVide', 'If(gHistE1 || gHistE2, "Historique non lu. Réessayez avec Actualiser.", '
                 '"Aucun changement enregistré pour cet étage")', 1010, 440, 320, 40, 11, 'gPal.Encre2', 6,
                 ('Visible', f'{LOCAUX} && IsEmpty(colHistEtage) && !gChargeEtage'))
    return '\n'.join(out)


ZONE = {'eta_galHist', 'eta_lblHistT', 'eta_lblHistS', 'eta_lblHistVide'}


# ---------------------------------------------------------------- écrans
def _etage(y):
    # 1. les trois chemins de lecture d'étage lisent aussi l'historique (en parallèle) ; préparation une fois à la fin
    y = rep(y, ETAGE_LIT, ETAGE_LIT_N, 3)
    for ctl, prop in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect')):
        fx = valeur(y, ctl, prop)
        if ctl == 'eta_btnCharger':   # Actualiser : invalide le cache d'historique
            fx = rep(fx, 'With({k: ' + K + '}, Set(gT1', 'Set(gHistCle, ""); ' + PRE + 'With({k: ' + K + '}, Set(gT1')
        else:
            fx = rep(fx, TEST_ETAGE, PRE + TEST_ETAGE)
        assert fx.endswith(FIN), ctl
        fx = fx[:-len(FIN)] + POST + FIN
        y = remplace_prop(y, ctl, prop, fx)
    # 2. services : seulement en mode Services (formules inchangées en mode Services ; rien calculé en mode Locaux)
    y = ajoute_prop(y, 'eta_lblServT', 'Visible', SERVICES)
    y = ajoute_prop(y, 'eta_lblServS', 'Visible', SERVICES)
    y = ajoute_prop(y, 'eta_galServices', 'Visible', SERVICES)
    y = remplace_prop(y, 'eta_galServices', 'Items', f'If({SERVICES}, {valeur(y, "eta_galServices", "Items")})')
    # 3. zone historique insérée juste après la galerie des services (même rang dans l'ordre d'affichage)
    y = rep(y, '\n      - eta_btnCharger:\n', '\n' + zone_hist() + '\n      - eta_btnCharger:\n')
    return y


def _coupe(y):
    return rep_prop(y, 'cou_btnAcces', 'OnSelect', 'If(ThisItem.pret, Navigate(Scr_Etage',
                    'If(ThisItem.pret, Set(gEtageMode, ThisItem.k); Navigate(Scr_Etage')


def _relire(y):
    return rep(y, O.INVALIDE, O.INVALIDE + 'Set(gHistCle, ""); ')


def _influences(y):
    return rep(y, 'Set(gFicheCle, ""); Set(gMsg, "Journal écrit.")', 'Set(gFicheCle, ""); Set(gHistCle, ""); Set(gMsg, "Journal écrit.")')


TRAITE = {'Scr_Etage': _etage, 'Scr_Coupe': _coupe, 'Scr_Relire': _relire, 'Scr_Utilisation': _relire, 'Scr_Influences': _influences}

NOUVEAUX = ('gEtageMode', 'gHistCle', 'gHistQuand', 'gHistLire', 'gHistLuCle', 'gHistE1', 'gHistE2',
            'colHistJ', 'colHistD', 'colHistTmp', 'colHistEtage')


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    if not f:
        return yaml_txt
    for n in NOUVEAUX:
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom déjà pris {n}'
    return f(yaml_txt)
