"""MIHA, T15, fusion F (base table B, frise de la table A) : historique de l'étage sur Scr_Etage.

Post-traitement exact (assert), appliqué après rounds/T14/F/optim.py : ecran(nom, yaml) -> yaml.
- Scr_Coupe : la tuile Locaux / Services de cou_galAcces pose gEtageMode (« locaux » ou « services ») avant Navigate.
  (Seul cou_btnAcces.OnSelect change : ni BlocsDe, ni grille de la coupe.)
- Scr_Etage :
  * les 3 lectures d'étage (OnVisible, eta_btnVoir, eta_btnCharger) lisent aussi journal + Heloise en parallèle
    (Concurrent), en mode Locaux seulement, cache gHistCle + gHistQuand (10 min) ; IfError de la lecture d'étage
    corrigé (les deux branches finissent par Set(gEtageOk, booléen)) ;
  * colHistEtage préparée une fois (Tri, Quand, Jour, Qui, Code, Num, Local, ID, Champ, Avant, AvantW, Apres, Quoi, Pourquoi) ;
  * zone x 1000-1340, y 372-744 : titre, sous-titre (nombre, date du dernier), frise de A sans calcul de collection par ligne ;
    clic = mécanique de eta_galLocaux (locSel), désactivé si le local n'existe plus ;
  * mode Services : formules d'origine (Items sous If, Visible) ; « Tout afficher » devient « Retirer le filtre » en Locaux.
  (Ni eta_galNiv, ni eta_ddBloc, ni BlocsDe ne sont touchés.)
- Invalidation Set(gHistCle, "") : entrée de Scr_Relire et Scr_Utilisation, « Réécrire le journal » (Scr_Local et
  Scr_Influences), Actualiser de l'étage.
Syntaxe en-US. Toute formule nouvelle ou modifiée contenant « : », « # » ou un guillemet est écrite en bloc |-.
"""
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
import optim as O  # noqa: E402  (rep, rep_prop, _spans, K, TTL, INVALIDE)

rep, rep_prop, _spans, K, TTL = O.rep, O.rep_prop, O._spans, O.K, O.TTL
LOCAUX = 'gEtageMode <> "services"'          # défaut (gEtageMode vide) : Locaux
SERVICES = 'gEtageMode = "services"'
JOURNAL = 'MIHA - Journal des locaux'
HELDET = 'Heloise - Room Change Request Details'
NOUVEAUX = ('gEtageMode', 'gEtageOk', 'gHistCle', 'gHistQuand', 'gHistLire', 'gHistLuCle', 'gHistE1', 'gHistE2',
            'colHistJ', 'colHistD', 'colHistTmp', 'colHistEtage')


# ---------------------------------------------------------------- lecture (délégable)
def lire_j(k):
    return (f"IfError(ClearCollect(colHistJ, Sort(Filter('{JOURNAL}', StartsWith(Title, {k})), ID, SortOrder.Descending)); Set(gHistE1, false), "
            'Clear(colHistJ); Set(gHistE1, true))')


def lire_d(k):
    return (f"IfError(ClearCollect(colHistD, Sort(Filter('{HELDET}', StartsWith(Room_Number, {k})), ID, SortOrder.Descending)); Set(gHistE2, false), "
            'Clear(colHistD); Set(gHistE2, true))')


# ---------------------------------------------------------------- préparation, une fois (rien n'est calculé par ligne de galerie)
def _num(c):
    return f'Last(Split({c}, "/")).Value'


def _local(c):
    return f'{_num(c)} & If(IsBlank(l.\'Nom local\'), "", " · " & l.\'Nom local\')'


def _ligne(src, code, quand_fmt, champ, avant, apres, pourquoi):
    """Enregistrement de colHistEtage ; a = Avant, b = Apres (déjà résolus dans un With)."""
    return (f"With({{l: LookUp(f, Title = {code}), a: {avant}, b: {apres}, c: {champ}}}, "
            f"{{Tri: {src}.'Créé', Quand: Text({src}.'Créé', \"{quand_fmt}\"), Jour: Text({src}.'Créé', \"dd/mm/yyyy\"), "
            f"Qui: {src}.'Créé par'.DisplayName, Code: {code}, Num: {_num(code)}, Local: {_local(code)}, ID: l.ID, "
            'Champ: c, Avant: a, AvantW: Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true))), Apres: b, Fin: false, '
            'Quoi: c & " : " & a & " → " & b, '
            f'Pourquoi: {pourquoi}}})')


J_POURQUOI = ('If(j.Origine = "Changement d\'utilisation", "Changement d\'utilisation · ", "") & Coalesce(j.Motif, j.Origine) & '
              'If(IsBlank(j.Demande), "", " · demande " & j.Demande)')
H_CHAMP = 'If(dn && ds, "Nom et service", ds, "Service", "Nom du local")'
H_AVANT = 'If(dn && ds, h.Room_Name & " · " & h.Service_Name, ds, h.Service_Name, h.Room_Name)'
H_APRES = "If(dn && ds, h.Room_Projete & \" · \" & h.'Service_Projeté', ds, h.'Service_Projeté', h.Room_Projete)"

PREPARE = (
    'With({f: Filter(colLocaux, StartsWith(Title, k))}, '
    'ClearCollect(colHistTmp, ForAll(colHistJ As j, '
    + _ligne('j', 'j.Title', 'dd/mm/yyyy hh:mm', 'j.Champ', 'Coalesce(j.Avant, "vide")', 'Coalesce(j.Apres, "vide")', J_POURQUOI) + ')); '
    # demandes « M… » : déjà dans le journal (comme colHist de la fiche) ; V2 depuis Heloise seulement
    'Collect(colHistTmp, ForAll(Filter(colHistD, !StartsWith(ID_Request, "M")) As h, '
    "With({dn: h.Room_Name <> h.Room_Projete, ds: h.Service_Name <> h.'Service_Projeté'}, "
    + _ligne('h', 'h.Room_Number', 'dd/mm/yyyy', H_CHAMP, f'Coalesce({H_AVANT}, "vide")', f'Coalesce({H_APRES}, "vide")', '"Demande Heloise " & h.ID_Request & " (V2)"') + ')))); '
    'ClearCollect(colHistEtage, SortByColumns(colHistTmp, "Tri", SortOrder.Descending)); Clear(colHistTmp); '
    # D4 : le fil s'arrête au point de la plus ancienne ligne (colonne Fin préparée, rien par ligne)
    'If(!IsEmpty(colHistEtage), Patch(colHistEtage, Last(colHistEtage), {Fin: true}))')

PRE = (f'Set(gHistLire, {LOCAUX} && !(gHistCle = {K} && DateDiff(gHistQuand, Now(), TimeUnit.Minutes) < {TTL})); '
       'Set(gHistLuCle, ""); ')
POST = ('If(gHistLire, With({k: gEtageVu}, If(gHistLuCle <> k, Concurrent(' + lire_j('gEtageVu') + ', ' + lire_d('gEtageVu') + ')); '
        + PREPARE + '; Set(gHistQuand, Now()); Set(gHistCle, If(gHistE1 || gHistE2, "", k)); Set(gHistLire, false))); ')

ETAGE_LIT = ("IfError(ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, gCleEtage))); RemoveIf(colLocaux, StartsWith(Title, k)); "
             'Collect(colLocaux, colTmp); RemoveIf(colEtagesLus, Cle = k); Collect(colEtagesLus, {Cle: k, Quand: Now(), N: CountRows(colTmp), '
             'Ms: DateDiff(gT1, Now(), TimeUnit.Milliseconds)}); Clear(colTmp), Set(gMsg, "Lecture impossible des locaux de " & k & '
             '". Réessayez avec Actualiser."))')
# défaut relevé par A : branche normale = table (Clear), branche d'erreur = booléen (Set) ; les deux finissent par un Set booléen
ETAGE_LIT_OK = (ETAGE_LIT.replace('Clear(colTmp), Set(gMsg,', 'Clear(colTmp); true, Set(gMsg,')
                .replace('Réessayez avec Actualiser."))', 'Réessayez avec Actualiser."); false)'))
assert ETAGE_LIT_OK.count('; true, Set(gMsg,') == 1 and ETAGE_LIT_OK.count('Actualiser."); false)') == 1
ETAGE_LIT_N = (f'Concurrent({ETAGE_LIT_OK}, If(gHistLire, {lire_j("gCleEtage")}), If(gHistLire, {lire_d("gCleEtage")})); '
               'If(gHistLire, Set(gHistLuCle, k))')
TEST_ETAGE = 'If(IsBlank(LookUp(colEtagesLus, Cle = ' + K + ' && DateDiff(Quand, Now(), TimeUnit.Minutes) < 10)), With({k: '
FIN = 'Set(gCharge, "")'


# ---------------------------------------------------------------- outils YAML
def _ligne_prop(ind, k, v):
    if any(c in v for c in ':#"\''):
        return [f'{" " * ind}{k}: |-', f'{" " * (ind + 2)}={v}']
    return [f'{" " * ind}{k}: ={v}']


def remplace_prop(y, ctl, prop, fx):
    sp = _spans(y)
    assert (ctl, prop) in sp, (ctl, prop)
    a, b = sp[(ctl, prop)]
    ind = len(y[a:b]) - len(y[a:b].lstrip())
    return y[:a] + '\n'.join(_ligne_prop(ind, prop, fx)) + y[b:]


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
    return y[:m.end()] + '\n'.join(_ligne_prop(len(m.group(2)) + 2, prop, fx)) + '\n' + y[m.end():]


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


# ---------------------------------------------------------------- zone historique : frise de A
VIS = ('Visible', LOCAUX)
SURVOL = 'If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))'
APPUI = 'If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))'
OUVRIR = ('If(locSel, If(ThisItem.ID in colSel.ID, RemoveIf(colSel, ID = ThisItem.ID), Collect(colSel, {ID: ThisItem.ID})), '
          'Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, ScreenTransition.None))')
POINT = ('"data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'12\'>'
         '<circle cx=\'6\' cy=\'6\' r=\'4\' fill=\'" & gPal.HxFond & "\' stroke=\'" & gPal.HxAccentTexte & "\' stroke-width=\'2\'/></svg>")')
H_LIGNE = 78     # D1 : motif sur 2 lignes, 4 lignes visibles
GX = 74          # colonne du contenu (le n° du local fait gouttière)
GW = 322 - GX    # largeur utile (barre de défilement comprise)
SOUS_TITRE = ('If(gHistE1 && gHistE2, "Historique non lu · Actualiser pour réessayer", IsEmpty(colHistEtage), "Journal MIHA et demandes Heloise", '
              'With({n: CountRows(colHistEtage)}, n & If(n > 1, " changements", " changement") & " · dernier le " & '
              'First(colHistEtage).Jour & If(gHistE1 || gHistE2, " · lecture incomplète", " · un clic ouvre la fiche")))')


def zone_hist():
    i = 12  # enfants de galerie
    ligne = [
        controle('eta_rectHistFil', 'Rectangle@2.3.0', [('X', '19'), ('Y', '0'), ('Width', '2'), ('Height', f'If(ThisItem.Fin, 13, {H_LIGNE})'),
                                                     ('Fill', 'gPal.Trait')], i),
        controle('eta_imgHistPoint', 'Image@2.2.3', [('Image', POINT), ('X', '14'), ('Y', '7'), ('Width', '12'), ('Height', '12'),
                                                    ('ImagePosition', 'ImagePosition.Fit')], i),
        label('eta_lblHistNum', 'ThisItem.Num', 32, 2, GX - 34, 22, 11, 'gPal.AccentTexte', i, ('FontWeight', 'FontWeight.Semibold'), ('Wrap', 'false')),
        label('eta_lblHistChamp', 'ThisItem.Champ', GX, 2, GW - 80, 22, 11, 'gPal.Encre', i, ('FontWeight', 'FontWeight.Semibold'),
              ('Wrap', 'false'), ('Tooltip', 'ThisItem.Local')),
        label('eta_lblHistDate', 'ThisItem.Jour', GX + GW - 78, 2, 78, 22, 10, 'gPal.Encre2', i, ('Align', 'Align.Right'), ('Wrap', 'false'),
              ('Tooltip', 'ThisItem.Quand & " · " & ThisItem.Qui')),
        label('eta_lblHistAvant', 'ThisItem.Avant', GX, 22, 'ThisItem.AvantW', 20, 10, 'gPal.Encre2', i,
              ('Strikethrough', 'ThisItem.Avant <> "vide"'), ('Wrap', 'false'), ('Tooltip', '"Avant : " & ThisItem.Avant')),
        label('eta_lblHistFleche', '"→"', 'eta_lblHistAvant.X + eta_lblHistAvant.Width + 2', 22, 16, 20, 10, 'gPal.Encre2', i,
              ('Align', 'Align.Center')),
        label('eta_lblHistApres', 'ThisItem.Apres', 'eta_lblHistFleche.X + 18', 22, f'{GX + GW} - eta_lblHistFleche.X - 18', 20, 10, 'gPal.Encre', i,
              ('FontWeight', 'FontWeight.Semibold'), ('Wrap', 'false'), ('Tooltip', '"Après : " & ThisItem.Apres')),
        label('eta_lblHistMotif', 'ThisItem.Pourquoi', 32, 41, 290, 34, 10, 'gPal.Encre2', i, ('Italic', 'true'), ('Wrap', 'true'),
              ('VerticalAlign', 'VerticalAlign.Top'), ('Tooltip', 'ThisItem.Pourquoi')),
        controle('eta_btnHist', 'Rectangle@2.3.0', [
            ('X', '0'), ('Y', '0'), ('Width', 'Parent.TemplateWidth'), ('Height', str(H_LIGNE)), ('Fill', 'gPal.Transparent'),
            ('HoverFill', SURVOL), ('PressedFill', APPUI), ('FocusedBorderColor', 'gPal.Focus'), ('FocusedBorderThickness', '2'),
            ('OnSelect', OUVRIR),
            ('AccessibleLabel', '"Local " & ThisItem.Local & ", " & ThisItem.Jour & ", " & ThisItem.Champ & " : " & ThisItem.Avant & " devient " & '
                                'ThisItem.Apres & ". " & ThisItem.Pourquoi & If(IsBlank(ThisItem.ID), ". Local absent de HEL-ISE", ". Ouvrir la fiche")'),
            ('TabIndex', '0'), ('BorderThickness', '0'),
            ('DisplayMode', 'If(IsBlank(ThisItem.ID), DisplayMode.Disabled, DisplayMode.Edit)')], i),
    ]
    out = []
    out += label('eta_lblHistT', '"Historique de l\'étage"', 1010, 384, 220, 24, 13, 'gPal.Encre', 6,
                 ('FontWeight', 'FontWeight.Semibold'), ('Role', 'TextRole.Heading2'), VIS)
    out += label('eta_lblHistS', SOUS_TITRE, 1010, 408, 320, 20, 10, 'gPal.Encre2', 6, ('Wrap', 'false'), VIS)
    out += controle('eta_galHist', 'Gallery@2.15.0', [
        ('Items', 'colHistEtage'), ('X', '1000'), ('Y', '434'), ('Width', '340'), ('Height', '310'), ('TemplateSize', str(H_LIGNE)),
        ('TemplatePadding', '0'), ('ShowScrollbar', 'true'), ('Fill', 'gPal.Transparent'), ('BorderThickness', '0'),
        ('AccessibleLabel', '"Historique des locaux de l\'étage, du plus récent au plus ancien. Un clic ouvre la fiche du local"'), VIS],
        6, ligne, 'Vertical')
    out += label('eta_lblHistVide', 'If(gHistE1 && gHistE2, "Historique non lu. Réessayez avec Actualiser.", '
                 '"Aucun changement enregistré pour cet étage.")', 1010, 440, 320, 40, 11, 'gPal.Encre2', 6,
                 ('Visible', f'{LOCAUX} && IsEmpty(colHistEtage) && !gChargeEtage'))
    return '\n'.join(out)


# ---------------------------------------------------------------- écrans
def _etage(y):
    y = rep(y, ETAGE_LIT, ETAGE_LIT_N, 3)
    for ctl, prop in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect')):
        fx = valeur(y, ctl, prop)
        if ctl == 'eta_btnCharger':   # Actualiser : invalide le cache d'historique et relit
            fx = rep(fx, 'With({k: ' + K + '}, Set(gT1', 'Set(gHistCle, ""); ' + PRE + 'With({k: ' + K + '}, Set(gT1')
        else:
            fx = rep(fx, TEST_ETAGE, PRE + TEST_ETAGE)
        assert fx.endswith(FIN), ctl
        y = remplace_prop(y, ctl, prop, fx[:-len(FIN)] + POST + FIN)
    for ctl in ('eta_lblServT', 'eta_lblServS', 'eta_galServices'):
        y = ajoute_prop(y, ctl, 'Visible', SERVICES)
    y = remplace_prop(y, 'eta_galServices', 'Items', f'If({SERVICES}, {valeur(y, "eta_galServices", "Items")})')
    # D3 : « Tout afficher » reste visible (Visible d'origine) ; en mode Locaux il devient « Retirer le filtre »
    for prop, loc in (('Text', '"Retirer le filtre"'), ('X', '1210'), ('Width', '120')):
        y = remplace_prop(y, 'eta_lblServEff', prop, f'If({SERVICES}, {valeur(y, "eta_lblServEff", prop)}, {loc})')
    y = rep(y, '\n      - eta_btnCharger:\n', '\n' + zone_hist() + '\n      - eta_btnCharger:\n')
    return y


def _coupe(y):
    return rep_prop(y, 'cou_btnAcces', 'OnSelect', 'If(ThisItem.pret, Navigate(Scr_Etage',
                    'If(ThisItem.pret, Set(gEtageMode, ThisItem.k); Navigate(Scr_Etage')


def _invalide(y):
    return rep(y, O.INVALIDE, O.INVALIDE + 'Set(gHistCle, ""); ')


def _journal(y):     # « Réécrire le journal » : Scr_Local (loc_lblRejouer) et Scr_Influences (inf_lblRejouer)
    return rep(y, 'Set(gMsg, "Journal écrit.")', 'Set(gHistCle, ""); Set(gMsg, "Journal écrit.")')


TRAITE = {'Scr_Etage': _etage, 'Scr_Coupe': _coupe, 'Scr_Relire': _invalide, 'Scr_Utilisation': _invalide,
          'Scr_Local': _journal, 'Scr_Influences': _journal}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    if not f:
        return yaml_txt
    for n in NOUVEAUX:
        assert not re.search(rf'\b{n}\b', yaml_txt), f'{nom} : nom déjà pris {n}'
    return f(yaml_txt)


def formules(en_txt):
    for n in NOUVEAUX:
        assert not re.search(rf'\b{n}\b', en_txt), f'nom déjà pris dans App.Formulas : {n}'
    return en_txt
