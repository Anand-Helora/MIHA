#!/usr/bin/env python3
"""Contrôleur statique complet de l'appli MIHA (T25, rôle CODE, 10/12/2026).

Lit `rounds/T25/app/` (App.Formulas.en.pfx et .fr.pfx, screens/*.yaml) en LECTURE SEULE et rejoue, au plus près,
le vérificateur d'application de Studio et les leçons de Studio 1 à 14 (rounds/T23/CONSIGNE.md).

Usage :
    python3 -B rounds/T25/CODE/controle_complet.py                 # rapport dans rounds/T25/CODE/rapport_controle.txt
    python3 -B rounds/T25/CODE/controle_complet.py --app DOSSIER --sources FICHIER --sortie FICHIER
    python3 -B rounds/T25/CODE/controle_complet.py --autotest      # essais du contrôleur lui-même (cas construits)

Code de sortie : 0 si aucune règle « bloquante » n'a de constat, 1 sinon, 2 si l'appli ne se lit pas.

Les règles marquées « Studio » imitent un compteur de Studio ; leur définition exacte n'est pas publiée : elle est
DÉDUITE ici en calant les comptes sur le relevé du 10/12 (rounds/T25/data/STUDIO_VERIFICATEUR.md). Le rapport donne
pour chacune le chiffre de Studio et l'écart.
"""
from __future__ import annotations

import argparse
import collections
import dataclasses
import re
import sys
from pathlib import Path
from typing import Iterator

import yaml

sys.dont_write_bytecode = True   # lecture seule : aucun __pycache__ dans tools/ quand fx_fr est importé
RACINE = Path(__file__).resolve().parents[3]          # /home/claude/miha
APP_DEFAUT = RACINE / 'rounds/T25/app'
SOURCES_DEFAUT = RACINE / 'rounds/T25/data/colonnes_sources.txt'
SORTIE_DEFAUT = Path(__file__).resolve().parent / 'rapport_controle.txt'

# ---------------------------------------------------------------------------------------------- Power Fx : vocabulaire
FONCTIONS = set('''
Abs Acceleration Acos Acot AddColumns And App Asin Assert AsType Atan Atan2 Average Back Blank Boolean Calendar Char
Choices Clear ClearCollect ClearData Defaults Clock Coalesce Collect Color ColorFade ColorValue Column ColumnNames Concat
Concatenate Concurrent Connection Copy Cos Cot Count CountA CountIf CountRows DataSourceInfo Date DateAdd DateDiff
DateTime DateTimeValue DateValue Day Dec2Hex Decimal Degrees Disable Distinct Download DropColumns EDate EOMonth Enable
EncodeHTML EncodeUrl EndsWith Error Errors Exit Exp Filter Find First FirstN Float ForAll GroupBy GUID HashTags
Hex2Dec Hour If IfError Index Int IsBlank IsBlankOrError IsEmpty IsError IsMatch IsNumeric ISOWeekNum IsToday IsType
IsUTCToday JSON Language Last LastN Launch Left Len Ln LoadData Location Log LookUp Lower Match MatchAll Max Mid Min
Minute Mod Month Navigate Not Notify Now Or Param ParseJSON Patch PDF Pi PlainText Power Print Proper Radians Rand
RandBetween ReadNFC RecordInfo RecordOf Refresh Relate Remove RemoveIf RenameColumns Replace RequestHide Reset ResetForm
Revert RGBA Right Round RoundDown RoundUp SaveData Search Second Select Sequence Set SetFocus SetProperty ShowColumns
Shuffle Sin Sort SortByColumns Split Sqrt StartsWith StdevP Substitute SubmitForm Sum Summarize Switch Table Tan Text
Time TimeValue TimeZoneOffset Today Trace Trim TrimEnds Trunc Type UniChar Ungroup Unrelate Update UpdateContext UpdateIf
Upper User UTCNow UTCToday Validate Value VarP ViewForm Weekday WeekNum With Year
'''.split())
ENUMS = set('''
Color DisplayMode ScreenTransition Font FontWeight Align VerticalAlign ImagePosition TimeUnit SortOrder TextRole Live
DateTimeFormat ErrorKind NotificationType TextFormat TextMode Overflow LayoutDirection BorderStyle DataSourceInfo
MatchOptions Match StartOfWeek Transition Icon PenMode Direction Zoom LayoutMode LayoutAlignItems LayoutJustifyContent
LayoutOverflow GridStyle JSONFormat DragHandle SelectionTracking TeamsTheme ScreenSize TextPosition AlignInContainer
LabelPosition Layout FeedbackStyle PDFPasswordState Host
'''.split())
MOTS_CLES = set('true false And Or Not in exactin As Self Parent ThisItem ThisRecord App Host Blank FirstError '
                'AllErrors TraceSeverity'.split())
# Champs système et champs des personnes SharePoint (lus comme colonnes, pas dans colonnes_sources.txt)
CHAMPS_SYSTEME = set('Value Result Name Count DisplayName Email Claims Department JobTitle Picture Id '
                     '{FilenameWithExtension} {Link} {IsFolder} {Name} {Path} {Thumbnail} {Identifier} '
                     '{FullPath} {ContentType} {VersionNumber} {ModerationStatus}'.split())
TYPES_BASE = set('Text Number Boolean Date DateTime Time Void Color GUID Hyperlink Image Decimal Float Dynamic '
                 'UntypedObject Record Table'.split())
PROPS_COMPORTEMENT = {'OnSelect', 'OnVisible', 'OnHidden', 'OnChange', 'OnTimerEnd', 'OnTimerStart', 'OnStart',
                      'OnError', 'OnCheck', 'OnUncheck', 'OnSuccess', 'OnFailure', 'OnReset', 'OnScan', 'OnStream'}
FONCTIONS_COMPORTEMENT = {'Set', 'UpdateContext', 'Navigate', 'Back', 'Collect', 'ClearCollect', 'Clear', 'Patch',
                          'Remove', 'RemoveIf', 'UpdateIf', 'Update', 'SetFocus', 'Select', 'Reset', 'Notify',
                          'Launch', 'Refresh', 'SubmitForm', 'ResetForm', 'Concurrent', 'Exit', 'Download',
                          'SaveData', 'LoadData', 'ClearData', 'Print'}
NON_FOCALISABLES = ('Rectangle@', 'Label@', 'Image@', 'Gallery@', 'Group', 'Timer@')
# Délégation SharePoint (approximation) : fonctions jamais déléguées à SharePoint et fonctions/opérateurs non délégables
# dans un prédicat Filter/LookUp sur une liste SharePoint.
NON_DELEGABLES_SP = {'CountIf', 'CountRows', 'Sum', 'Average', 'Min', 'Max', 'Search', 'Distinct', 'GroupBy',
                     'AddColumns', 'DropColumns', 'RenameColumns', 'ForAll', 'Last', 'LastN', 'Concat', 'Ungroup'}
PREDICAT_NON_DELEGABLE = {'in', 'Len', 'Left', 'Mid', 'Right', 'Lower', 'Upper', 'Trim', 'Text', 'Value', 'Year',
                          'Month', 'Day', 'DateDiff', 'DateAdd', 'IsMatch', 'Find', 'EndsWith', 'Coalesce', 'Switch',
                          'If', 'Substitute', 'Concatenate', 'IsEmpty', 'CountRows', 'With', 'exactin'}
OPS_COLLECTION_ECRITURE = {'ClearCollect', 'Collect', 'Clear', 'Patch', 'Remove', 'RemoveIf', 'UpdateIf', 'Update'}
# Sources et flux que Studio déclare inutilisés (rounds/T25/data/STUDIO_VERIFICATEUR.md, relevé du 10/12) : on vérifie
# qu'aucune formule ne les nomme, donc que les retirer de l'appli ne casse rien.
INUTILISES_STUDIO = ["Utilisateursd'Office365", 'Office365Users', 'Office365Outlook', 'GroupesOffice365', 'Office365Groups',
                     'Interne', 'Helora_BU', 'T_Import_PwApps', 'Remarques Entretien', 'HEL-BioTech', 'HEL-ISE3', 'TETRIS',
                     'Helora - Disciplines et Techniques', 'Helora - Phases', 'Helora - Types de documents',
                     'Helora - Document Management System', 'Helora - Documents Indice Management', 'Helora - Extincteurs',
                     'ATLAS', 'BIM-Entretien_1', 'Send2sharepoint', 'testNorah', 'essai', 'arez', 'EssaieFME',
                     'Récupérationpdf', 'HeloraDownloadFile']
SEUIL_P02 = 20     # citations de .Text : les 6 entrées signalées par Studio en ont 25 à 27, la suivante 10 (déduit)
SEUIL_P03 = 84     # contrôles de 1er niveau par écran (hors modèles de galerie) : Studio en signale 9 au 10/12 ;
                   # seul ce compte les sépare (9e : Scr_Coupe 90, 10e : 83) -> seuil entre 84 et 90, 84 retenu (prudent)


# ---------------------------------------------------------------------------------------------- lexique
@dataclasses.dataclass(frozen=True)
class Jeton:
    """Un jeton Power Fx : genre ('id', 'qid' identifiant entre apostrophes, 'str', 'num', 'op'), texte, position."""
    genre: str
    texte: str
    pos: int


_NUM = re.compile(r'\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?')
_ID = re.compile(r'[^\W\d]\w*')
_OPS2 = ('<>', '<=', '>=', '&&', '||', ':=')


def _fin_cite(src: str, i: int, q: str) -> int:
    """Indice du guillemet fermant (doublé = échappé) à partir de l'ouvrant en i ; len(src) si non fermé."""
    j = i + 1
    while j < len(src):
        if src[j] == q:
            if j + 1 < len(src) and src[j + 1] == q:
                j += 2
                continue
            return j
        j += 1
    return len(src)


def lexe(src: str) -> list[Jeton]:
    """Découpe une formule en-US en jetons (chaînes, identifiants, nombres, opérateurs), sans les commentaires."""
    jetons: list[Jeton] = []
    i, n = 0, len(src)
    while i < n:
        c = src[i]
        if c.isspace():
            i += 1
        elif src.startswith('//', i):
            j = src.find('\n', i)
            i = n if j < 0 else j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2)
            i = n if j < 0 else j + 2
        elif c in '"\'':
            j = _fin_cite(src, i, c)
            jetons.append(Jeton('str' if c == '"' else 'qid', src[i + 1:j].replace(c + c, c), i))
            i = j + 1
        elif c.isdigit() or (c == '.' and i + 1 < n and src[i + 1].isdigit()):
            m = _NUM.match(src, i)
            jetons.append(Jeton('num', m.group(), i))
            i = m.end()
        elif _ID.match(src, i):
            m = _ID.match(src, i)
            jetons.append(Jeton('id', m.group(), i))
            i = m.end()
        else:
            op = next((o for o in _OPS2 if src.startswith(o, i)), c)
            jetons.append(Jeton('op', op, i))
            i += len(op)
    return jetons


def appariements(j: list[Jeton]) -> dict[int, int]:
    """Indice de jeton ouvrant ( [ { -> indice du fermant correspondant (les déséquilibres sont ignorés ici)."""
    pile: list[int] = []
    res: dict[int, int] = {}
    paires = {')': '(', ']': '[', '}': '{'}
    for k, t in enumerate(j):
        if t.genre != 'op':
            continue
        if t.texte in '([{':
            pile.append(k)
        elif t.texte in paires and pile and j[pile[-1]].texte == paires[t.texte]:
            res[pile.pop()] = k
    return res


def equilibre(src: str) -> str:
    """'ok' ou description du premier déséquilibre de ( [ { hors chaînes et commentaires."""
    pile: list[Jeton] = []
    paires = {')': '(', ']': '[', '}': '{'}
    for t in lexe(src):
        if t.genre != 'op':
            continue
        if t.texte in '([{':
            pile.append(t)
        elif t.texte in paires:
            if not pile or pile[-1].texte != paires[t.texte]:
                return f'« {t.texte} » sans ouvrant à la position {t.pos}'
            pile.pop()
    return 'ok' if not pile else f'« {pile[-1].texte} » non fermé à la position {pile[-1].pos}'


# ---------------------------------------------------------------------------------------------- modèle de l'appli
@dataclasses.dataclass(frozen=True)
class Lieu:
    fichier: str
    ligne: int
    ecran: str          # « App » pour App.Formulas
    objet: str          # contrôle, écran ou définition
    propriete: str

    def __str__(self) -> str:
        return f'{self.fichier}:{self.ligne} {self.objet}.{self.propriete}' if self.propriete else \
            f'{self.fichier}:{self.ligne} {self.objet}'


@dataclasses.dataclass
class Formule:
    lieu: Lieu
    texte: str                      # sans le « = » de tête
    ligne0: int                     # ligne (1-based) du premier caractère de texte
    jetons: list[Jeton]
    paires: dict[int, int]
    parametres: frozenset[str] = frozenset()   # paramètres d'UDF visibles dans la formule

    def ligne_de(self, pos: int) -> int:
        return self.ligne0 + self.texte.count('\n', 0, pos)


@dataclasses.dataclass
class Controle:
    nom: str
    type: str
    ecran: str
    fichier: str
    ligne: int
    props: dict[str, tuple[str, int, int]]    # nom -> (valeur brute, ligne de la clé, ligne du 1er caractère)
    parent: str | None
    dans_galerie: bool
    enfants: list[str]

    def val(self, prop: str) -> str | None:
        v = self.props.get(prop)
        return None if v is None else v[0].strip()


@dataclasses.dataclass
class Definition:
    nom: str
    genre: str                       # 'formule', 'udf', 'udf_comportement', 'type'
    ligne: int
    parametres: list[tuple[str, str]]
    type_retour: str
    formule: Formule | None


@dataclasses.dataclass
class Appli:
    dossier: Path
    ecrans: dict[str, tuple[str, dict[str, tuple[str, int, int]], int]]   # nom -> (fichier, props, ligne)
    controles: dict[str, Controle]
    doublons: list[tuple[str, list[str]]]
    definitions: dict[str, Definition]
    formules: list[Formule]
    erreurs_lecture: list[str]
    texte_en: str
    texte_fr: str


def _scalaire(noeud: yaml.Node) -> tuple[str, int]:
    """(valeur, ligne 1-based du premier caractère du contenu) d'un nœud scalaire YAML."""
    ligne = noeud.start_mark.line + 1
    if getattr(noeud, 'style', None) in ('|', '>'):
        ligne += 1
    return str(noeud.value), ligne


def _mapping(noeud: yaml.Node) -> dict[str, tuple[yaml.Node, yaml.Node]]:
    if not isinstance(noeud, yaml.MappingNode):
        return {}
    return {k.value: (k, v) for k, v in noeud.value}


def lit_ecran(chemin: Path, rel: str, app: Appli) -> None:
    texte = chemin.read_text(encoding='utf-8')
    try:
        yaml.safe_load(texte)
        racine = yaml.compose(texte)
    except yaml.YAMLError as e:
        app.erreurs_lecture.append(f'{rel} : YAML invalide ({str(e).splitlines()[0]})')
        return
    for nom_e, (k_e, v_e) in _mapping(_mapping(racine).get('Screens', (None, None))[1]).items():
        m = _mapping(v_e)
        props = {}
        for nom_p, (kp, vp) in _mapping(m.get('Properties', (None, None))[1]).items():
            val, l0 = _scalaire(vp)
            props[nom_p] = (val, kp.start_mark.line + 1, l0)
        app.ecrans[nom_e] = (rel, props, k_e.start_mark.line + 1)

        def descend(seq: yaml.Node | None, parent: str | None, galerie: bool, nom_e: str = nom_e) -> list[str]:
            noms: list[str] = []
            if not isinstance(seq, yaml.SequenceNode):
                return noms
            for item in seq.value:
                for nom_c, (kc, vc) in _mapping(item).items():
                    mc = _mapping(vc)
                    typ = str(mc['Control'][1].value) if 'Control' in mc else ''
                    pc = {}
                    for nom_p, (kp, vp) in _mapping(mc.get('Properties', (None, None))[1]).items():
                        val, l0 = _scalaire(vp)
                        pc[nom_p] = (val, kp.start_mark.line + 1, l0)
                    c = Controle(nom_c, typ, nom_e, rel, kc.start_mark.line + 1, pc, parent, galerie, [])
                    if nom_c in app.controles:
                        app.doublons.append((nom_c, [f'{app.controles[nom_c].fichier}:{app.controles[nom_c].ligne}',
                                                     f'{rel}:{c.ligne}']))
                    else:
                        app.controles[nom_c] = c
                    noms.append(nom_c)
                    c.enfants = descend(mc.get('Children', (None, None))[1], nom_c,
                                        galerie or typ.startswith('Gallery'))
            return noms

        descend(m.get('Children', (None, None))[1], None, False)


def _decoupe_definitions(texte: str) -> Iterator[tuple[int, int]]:
    """(début, fin) en caractères de chaque définition de App.Formulas (séparateur « ; » de profondeur 0)."""
    j = lexe(texte)
    prof, debut = 0, None
    for t in j:
        if debut is None:
            debut = t.pos
        if t.genre == 'op' and t.texte in '([{':
            prof += 1
        elif t.genre == 'op' and t.texte in ')]}':
            prof -= 1
        elif t.genre == 'op' and t.texte == ';' and prof == 0:
            yield debut, t.pos
            debut = None
    if debut is not None:
        yield debut, len(texte)


def lit_formules_app(texte: str, rel: str, app: Appli) -> None:
    for d, f in _decoupe_definitions(texte):
        bloc = texte[d:f]
        j = lexe(bloc)
        if not j or j[0].genre != 'id':
            app.erreurs_lecture.append(f'{rel}:{texte.count(chr(10), 0, d) + 1} : définition illisible')
            continue
        nom, ligne = j[0].texte, texte.count('\n', 0, d) + 1
        params: list[tuple[str, str]] = []
        retour, genre = '', 'formule'
        if len(j) > 1 and j[1].texte == ':=':
            genre, corps_pos = 'type', j[2].pos if len(j) > 2 else len(bloc)
        elif len(j) > 1 and j[1].texte == '(':
            k = 2
            while k < len(j) and j[k].texte != ')':
                if j[k].genre == 'id' and k + 2 < len(j) and j[k + 1].texte == ':':
                    params.append((j[k].texte, j[k + 2].texte))
                    k += 3
                else:
                    k += 1
            # ) : Type =
            retour = j[k + 2].texte if k + 2 < len(j) else ''
            genre = 'udf_comportement' if retour == 'Void' else 'udf'
            corps_pos = j[k + 4].pos if k + 4 < len(j) else len(bloc)
        else:
            corps_pos = j[2].pos if len(j) > 2 else len(bloc)
        corps = bloc[corps_pos:]
        lieu = Lieu(rel, ligne, 'App', nom, '')
        fo = Formule(lieu, corps, ligne + bloc.count('\n', 0, corps_pos), lexe(corps), {},
                     frozenset(p for p, _ in params))
        fo.paires = appariements(fo.jetons)
        app.definitions[nom] = Definition(nom, genre, ligne, params, retour, fo)
        app.formules.append(fo)


def charge_appli(dossier: Path) -> Appli:
    app = Appli(dossier, {}, {}, [], {}, [], [], '', '')
    en, fr = dossier / 'App.Formulas.en.pfx', dossier / 'App.Formulas.fr.pfx'
    if en.exists():
        app.texte_en = en.read_text(encoding='utf-8')
        lit_formules_app(app.texte_en, 'App.Formulas.en.pfx', app)
    else:
        app.erreurs_lecture.append('App.Formulas.en.pfx absent')
    if fr.exists():
        app.texte_fr = fr.read_text(encoding='utf-8')
    for chemin in sorted((dossier / 'screens').glob('*.yaml')):
        lit_ecran(chemin, f'screens/{chemin.name}', app)
    # formules des écrans et des contrôles
    for nom_e, (rel, props, _ligne) in app.ecrans.items():
        for p, (v, lk, l0) in props.items():
            app.formules.append(_formule(Lieu(rel, lk, nom_e, nom_e, p), v, l0))
    for c in app.controles.values():
        for p, (v, lk, l0) in c.props.items():
            app.formules.append(_formule(Lieu(c.fichier, lk, c.ecran, c.nom, p), v, l0))
    return app


def _formule(lieu: Lieu, valeur: str, l0: int) -> Formule:
    texte = valeur[1:] if valeur.startswith('=') else valeur
    fo = Formule(lieu, texte, l0, lexe(texte), {})
    fo.paires = appariements(fo.jetons)
    return fo


# ---------------------------------------------------------------------------------------------- analyse des formules
@dataclasses.dataclass
class Appel:
    nom: str
    k: int                          # indice du jeton nom
    args: list[tuple[int, int]]     # intervalles [début, fin[ d'indices de jetons, par argument


def appels(fo: Formule) -> Iterator[Appel]:
    j = fo.jetons
    for k in range(len(j) - 1):
        if j[k].genre in ('id', 'qid') and j[k + 1].texte == '(' and (k == 0 or j[k - 1].texte != '.'):
            ouv = k + 1
            fer = fo.paires.get(ouv)
            if fer is None:
                continue
            args, prof, deb = [], 0, ouv + 1
            for m in range(ouv + 1, fer):
                t = j[m]
                if t.genre == 'op' and t.texte in '([{':
                    prof += 1
                elif t.genre == 'op' and t.texte in ')]}':
                    prof -= 1
                elif t.genre == 'op' and t.texte == ',' and prof == 0:
                    args.append((deb, m))
                    deb = m + 1
            if deb < fer or args:
                args.append((deb, fer))
            yield Appel(j[k].texte, k, args)


def champs_definis(fo: Formule) -> set[int]:
    """Indices des jetons qui définissent un champ d'enregistrement : « { a: » ou « , a: » dans des accolades."""
    j = fo.jetons
    res: set[int] = set()
    pile: list[str] = []
    for k, t in enumerate(j):
        if t.genre == 'op' and t.texte in '([{':
            pile.append(t.texte)
        elif t.genre == 'op' and t.texte in ')]}':
            if pile:
                pile.pop()
        elif t.genre in ('id', 'qid') and pile and pile[-1] == '{' and k + 1 < len(j) and j[k + 1].texte == ':' \
                and k > 0 and j[k - 1].texte in ('{', ','):
            res.add(k)
    return res


def refs_nues(fo: Formule) -> Iterator[tuple[int, Jeton]]:
    """Identifiants « nus » : ni membre (après « . »), ni nom de fonction appelée, ni définition de champ, ni alias."""
    j = fo.jetons
    defs = champs_definis(fo)
    for k, t in enumerate(j):
        if t.genre not in ('id', 'qid'):
            continue
        if k in defs or (k > 0 and j[k - 1].texte == '.'):
            continue
        if k + 1 < len(j) and j[k + 1].texte == '(' and t.genre == 'id':
            continue
        if k > 0 and j[k - 1].genre == 'id' and j[k - 1].texte == 'As':
            continue
        if t.genre == 'id' and t.texte == 'As':
            continue
        yield k, t


def premier_id(fo: Formule, intervalle: tuple[int, int]) -> str | None:
    """Nom de l'argument s'il est réduit à un seul identifiant."""
    a, b = intervalle
    if b - a == 1 and fo.jetons[a].genre in ('id', 'qid'):
        return fo.jetons[a].texte
    return None


def champs_du_record(fo: Formule, intervalle: tuple[int, int]) -> list[tuple[str, int]]:
    """Champs (nom, indice) d'un argument qui est un enregistrement littéral { a: …, b: … }."""
    a, b = intervalle
    j = fo.jetons
    if a >= b or j[a].texte != '{' or fo.paires.get(a) != b - 1:
        return []
    res, prof = [], 0
    for k in range(a, b):
        t = j[k]
        if t.genre == 'op' and t.texte in '([{':
            prof += 1
        elif t.genre == 'op' and t.texte in ')]}':
            prof -= 1
        elif prof == 1 and t.genre in ('id', 'qid') and k + 1 < b and j[k + 1].texte == ':' and j[k - 1].texte in '{,':
            res.append((t.texte, k))
    return res


# ---------------------------------------------------------------------------------------------- sources de données
def lit_sources(chemin: Path) -> tuple[dict[str, int], dict[str, set[str]], dict[str, set[str]]]:
    """Listes réelles (nom -> nombre d'éléments) et, par liste, noms de colonnes (internes et affichés) et noms des
    colonnes indexées (drapeau I), lus dans colonnes_sources.txt."""
    listes: dict[str, int] = {}
    colonnes: dict[str, set[str]] = collections.defaultdict(set)
    indexees: dict[str, set[str]] = collections.defaultdict(set)
    if not chemin.exists():
        return listes, colonnes, indexees
    courante = ''
    for ligne in chemin.read_text(encoding='utf-8').splitlines():
        if ligne.startswith('## '):
            courante, nb = ligne[3:].split('|')[:2]
            listes[courante] = int(nb)
        elif ligne and not ligne.startswith('#') and '|' in ligne and courante:
            champs = ligne.split('|')
            colonnes[courante].update(champs[:2])
            if len(champs) > 3 and 'I' in champs[3]:
                indexees[courante].update(champs[:2])
    return listes, colonnes, indexees


# ---------------------------------------------------------------------------------------------- constats
@dataclasses.dataclass
class Regle:
    code: str
    titre: str
    gravite: str            # bloquant, majeur, mineur, info
    studio: str             # chiffre de Studio ('' si pas d'équivalent)
    note: str = ''


@dataclasses.dataclass
class Constat:
    regle: str
    ecran: str
    lieu: str
    texte: str


REGLES = [
    Regle('R01', 'YAML lisible (safe_load) et définitions App.Formulas lisibles', 'bloquant', ''),
    Regle('R02', 'Propriété sans « = » en tête (leçon 1, PA1001)', 'bloquant', ''),
    Regle('R03', 'Nom de contrôle en double dans l\'appli (leçon 8) ou égal à un écran/une formule', 'bloquant', ''),
    Regle('R03b', 'Même nom pour deux espaces (variable, collection, contexte, contrôle, formule, écran)', 'majeur', ''),
    Regle('R04', 'Préfixe de contrôle non unique par écran (leçon 8)', 'mineur', ''),
    Regle('R05', 'Parenthèses, crochets, accolades déséquilibrés', 'bloquant', ''),
    Regle('R06', 'Identifiant inconnu (ni fonction, contrôle, écran, formule, UDF, variable, collection, source, '
                 'champ connu)', 'majeur', '0 err.'),
    Regle('R07', 'Fonction inconnue (ni Power Fx connue, ni UDF)', 'bloquant', '0 err.'),
    Regle('R08', 'Variable globale lue mais jamais posée (Set)', 'bloquant', ''),
    Regle('R09', 'Variable globale posée mais jamais lue (Studio : « Variable non utilisée » sur App)', 'mineur', '8'),
    Regle('R10', 'Variable de contexte lue sur un écran où elle n\'est jamais posée par UpdateContext (leçon 6)',
          'majeur', ''),
    Regle('R11', 'Variable de contexte posée mais jamais lue', 'mineur', ''),
    Regle('R12', 'Collection lue mais jamais remplie', 'bloquant', ''),
    Regle('R13', 'Collection remplie mais jamais lue nulle part (Studio : « initialisée mais jamais utilisée »)',
          'mineur', '7'),
    Regle('R13b', 'Collection de travail : lue seulement dans des formules de comportement (info)', 'info', ''),
    Regle('R14', 'Formule nommée, UDF ou type jamais utilisés', 'mineur', ''),
    Regle('R15', 'Référence à un contrôle d\'un autre écran (ou depuis App.Formulas)', 'majeur', ''),
    Regle('R16', 'Navigate vers un nom qui n\'est pas un écran ; Select/Reset/SetFocus hors de l\'écran', 'bloquant',
          ''),
    Regle('R17', 'Char(n) hors 1..255 (leçon 4)', 'bloquant', ''),
    Regle('R18', 'SetFocus sur un contrôle non focalisable (leçon 5)', 'bloquant', ''),
    Regle('R19', 'Ungroup avec une chaîne au lieu d\'un identificateur (leçon 2)', 'bloquant', ''),
    Regle('R20', 'Fonction de comportement dans une propriété de données', 'bloquant', ''),
    Regle('R21', 'Galerie : rectangle cliquable de ligne recouvert par un décor posé après lui (leçon 3)', 'majeur',
          ''),
    Regle('R22', 'ForAll(Sequence(CountRows(t)), … Index(t, …)) (leçon 7, lenteur)', 'mineur', ''),
    Regle('R23', 'Ungroup sans filtre !IsEmpty préalable (leçon 12, ligne vide possible)', 'mineur', ''),
    Regle('R24', 'Galerie : division par une colonne de ThisItem sans Max(…, 1) (leçon 13)', 'majeur', ''),
    Regle('R25', 'Galerie aux lignes AddColumns : ThisItem passé à un paramètre de type enregistrement (leçon 11)',
          'bloquant', ''),
    Regle('R26', 'ShowColumns dans une UDF (leçon 9 : noms d\'affichage perdus)', 'mineur', ''),
    Regle('R27', 'Déclencheur caché (étiquette 1 x 1 sans texte) avec OnSelect jamais appelé par Select() : code mort',
          'mineur', ''),
    Regle('R28', 'Déclencheur caché appelé par Select() : remplaçable par une UDF de comportement', 'info', ''),
    Regle('R29', 'Galerie sur une table fixe d\'App.Formulas : hauteur écrite différente de lignes x TemplateSize',
          'mineur', ''),
    Regle('A01', 'Interactif (OnSelect non trivial) sans TabIndex >= 0', 'majeur', ''),
    Regle('A02', 'Interactif sans étiquette accessible (hors Label, qui lit son texte)', 'majeur', ''),
    Regle('A03', 'Étiquette cliquable et tabulable sans focus visible (FocusedBorderThickness absent ou 0)', 'majeur', ''),
    Regle('S01', 'Studio « Étiquette accessible manquante » (règle déduite)', 'info', '1037'),
    Regle('S02', 'Studio « Taquet de tabulation manquant » (règle déduite)', 'info', '2340'),
    Regle('S03', 'Studio « Le focus n\'est pas visible » (règle déduite)', 'info', '1204'),
    Regle('S04', 'Studio conseil « Vérifier l\'ordre des éléments » : TabIndex > 0', 'info', '16'),
    Regle('P01', 'CountRows(galerie.AllItems) : utiliser AllItemsCount (par propriété)', 'mineur', '16'),
    Regle('P02', 'Entrée de texte inefficace : DelayOutput faux et .Text cité >= 20 fois (seuil déduit)', 'mineur',
          '6'),
    Regle('P03', 'Trop de contrôles sur un écran (contrôles de 1er niveau >= 84, seuil déduit)', 'info', '9'),
    Regle('P04', 'Liste entière copiée dans une collection depuis un écran (Studio : « Les lignes récupérées… »)',
          'info', '24'),
    Regle('P04a', 'Liste entière copiée dans une collection depuis une UDF de App.Formulas (hors compte Studio)',
          'info', ''),
    Regle('P05', 'Délégation SharePoint : appel probablement non délégable sur une liste (approximation)', 'info',
          '65'),
    Regle('P09', 'Studio « délégation » (règle déduite, calée sur les 65 et l\'historique T20-T23)', 'info', '65'),
    Regle('P05b', 'Requête Filter/LookUp sur une liste de plus de 2 000 éléments : colonnes du filtre et index',
          'info', ''),
    Regle('P06', 'Entrée de texte avec OnChange sans DelayOutput', 'info', ''),
    Regle('P07', 'ForAll qui écrit dans une collection ou une source (Studio : groupe de 6 au titre non relu)', 'info',
          '6'),
    Regle('P08', 'CountRows(Self.AllItems) (non compté par Studio)', 'info', ''),
    Regle('D01', 'Source de données référencée absente des 22 listes relevées', 'bloquant', ''),
    Regle('D02', 'Liste relevée jamais référencée dans le code', 'info', ''),
    Regle('D03', 'Média référencé par nom (Image = identifiant)', 'info', '22 méd.'),
    Regle('D04', 'Source ou flux déclaré inutilisé par Studio mais nommé dans une formule', 'bloquant', '0'),
    Regle('F01', 'App.Formulas.fr.pfx différent de la conversion de .en.pfx', 'majeur', ''),
]
REGLES_PAR_CODE = {r.code: r for r in REGLES}


class Controleur:
    """Rejoue les règles sur une Appli chargée et accumule les constats."""

    def __init__(self, app: Appli, listes: dict[str, int], colonnes_par_liste: dict[str, set[str]],
                 indexees: dict[str, set[str]] | None = None):
        self.app = app
        self.listes = listes
        self.colonnes_par_liste = colonnes_par_liste
        self.indexees = indexees or {}
        self.colonnes = set().union(*colonnes_par_liste.values()) if colonnes_par_liste else set()
        self.constats: list[Constat] = []
        self.infos: dict[str, object] = {}
        self._index()

    # ------------------------------------------------------------------ index des noms
    def _index(self) -> None:
        app = self.app
        self.ecrans = set(app.ecrans)
        self.ctl = app.controles
        self.defs = app.definitions
        self.udfs = {n for n, d in self.defs.items() if d.genre.startswith('udf')}
        self.types = {n for n, d in self.defs.items() if d.genre == 'type'}
        self.globales: dict[str, list[Lieu]] = collections.defaultdict(list)
        self.ctx_pose: dict[str, dict[str, list[Lieu]]] = collections.defaultdict(lambda: collections.defaultdict(list))
        self.ctx_nav: dict[str, dict[str, list[Lieu]]] = collections.defaultdict(lambda: collections.defaultdict(list))
        self.coll_rempli: dict[str, list[Lieu]] = collections.defaultdict(list)
        self.champs: set[str] = set(self.colonnes) | CHAMPS_SYSTEME
        self.alias: set[str] = set()
        self.positions_ecriture: set[tuple[int, int]] = set()   # (id formule, indice de jeton) des cibles d'écriture
        for fo in app.formules:
            for k in champs_definis(fo):
                self.champs.add(fo.jetons[k].texte)
            for k, t in enumerate(fo.jetons):
                if t.texte == 'As' and k + 1 < len(fo.jetons):
                    self.alias.add(fo.jetons[k + 1].texte)
            for ap in appels(fo):
                lieu = self._lieu(fo, fo.jetons[ap.k].pos)
                if ap.nom == 'Set' and ap.args:
                    n = premier_id(fo, ap.args[0])
                    if n:
                        self.globales[n].append(lieu)
                        self.positions_ecriture.add((id(fo), ap.args[0][0]))
                elif ap.nom == 'UpdateContext' and ap.args:
                    for nom, _ in champs_du_record(fo, ap.args[0]):
                        self.ctx_pose[fo.lieu.ecran][nom].append(lieu)
                elif ap.nom == 'Navigate' and len(ap.args) >= 3:
                    cible = premier_id(fo, ap.args[0])
                    for nom, _ in champs_du_record(fo, ap.args[2]):
                        self.ctx_nav[cible or '?'][nom].append(lieu)
                elif ap.nom in ('ClearCollect', 'Collect') and ap.args:
                    n = premier_id(fo, ap.args[0])
                    if n and n not in self.listes:      # Collect('Liste', …) écrit dans SharePoint
                        self.coll_rempli[n].append(lieu)
                if ap.nom in OPS_COLLECTION_ECRITURE and ap.args:
                    self.positions_ecriture.add((id(fo), ap.args[0][0]))
                elif ap.nom in ('AddColumns', 'RenameColumns', 'GroupBy', 'Summarize') and len(ap.args) >= 2:
                    for a, b in ap.args[1:]:
                        if b - a == 1 and fo.jetons[a].genre in ('id', 'qid', 'str'):
                            self.champs.add(fo.jetons[a].texte)
        self.ctx_tous = set()
        for d in (self.ctx_pose, self.ctx_nav):
            for e in d.values():
                self.ctx_tous.update(e)

    def _lieu(self, fo: Formule, pos: int) -> Lieu:
        li = fo.lieu
        return Lieu(li.fichier, fo.ligne_de(pos), li.ecran, li.objet, li.propriete)

    def ajoute(self, regle: str, ecran: str, lieu: Lieu | str, texte: str) -> None:
        self.constats.append(Constat(regle, ecran, str(lieu), texte))

    # ------------------------------------------------------------------ règles
    def lance(self) -> None:
        for e in self.app.erreurs_lecture:
            self.ajoute('R01', '-', e.split(' : ')[0], e)
        self.r_egal_et_equilibre()
        self.r_noms()
        self.r_identifiants()
        self.r_appels()
        self.r_galeries()
        self.r_hauteurs_tables()
        self.r_accessibilite()
        self.r_studio_a11y()
        self.r_performances()
        self.r_delegation_studio()
        self.r_sources()
        self.r_fr()

    def r_egal_et_equilibre(self) -> None:
        for nom_e, (rel, props, _) in self.app.ecrans.items():
            for p, (v, lk, _) in props.items():
                if not v.startswith('='):
                    self.ajoute('R02', nom_e, Lieu(rel, lk, nom_e, nom_e, p), f'valeur « {v[:40]} »')
        for c in self.ctl.values():
            for p, (v, lk, _) in c.props.items():
                if not v.startswith('='):
                    self.ajoute('R02', c.ecran, Lieu(c.fichier, lk, c.ecran, c.nom, p), f'valeur « {v[:40]} »')
        for fo in self.app.formules:
            e = equilibre(fo.texte)
            if e != 'ok':
                self.ajoute('R05', fo.lieu.ecran, fo.lieu, e)

    def r_noms(self) -> None:
        for nom, lieux in self.app.doublons:
            self.ajoute('R03', '-', lieux[1], f'{nom} déjà défini en {lieux[0]}')
        for nom, c in self.ctl.items():
            if nom in self.ecrans or nom in self.defs:
                self.ajoute('R03', c.ecran, f'{c.fichier}:{c.ligne} {nom}', 'nom égal à un écran ou une formule nommée')
        espaces = {'variable globale': set(self.globales), 'collection': set(self.coll_rempli),
                   'variable de contexte': self.ctx_tous, 'contrôle': set(self.ctl), 'formule ou UDF': set(self.defs),
                   'écran': set(self.ecrans)}
        noms_e = sorted(espaces)
        for i, a in enumerate(noms_e):
            for b in noms_e[i + 1:]:
                for n in sorted(espaces[a] & espaces[b]):
                    self.ajoute('R03b', '-', n, f'{n} est à la fois {a} et {b}')
        prefixes: dict[str, set[str]] = collections.defaultdict(set)
        for c in self.ctl.values():
            prefixes[c.ecran].add(c.nom.split('_')[0])
        proprietaire: dict[str, str] = {}
        for e, ps in sorted(prefixes.items()):
            if len(ps) > 1:
                self.ajoute('R04', e, e, f'plusieurs préfixes : {", ".join(sorted(ps))}')
            for p in ps:
                if p in proprietaire:
                    self.ajoute('R04', e, e, f'préfixe « {p} » déjà pris par {proprietaire[p]}')
                proprietaire[p] = e

    def _classe(self, nom: str, fo: Formule) -> str:
        if nom in fo.parametres:
            return 'parametre'
        if nom in self.ctl:
            return 'controle'
        if nom in self.ecrans:
            return 'ecran'
        if nom in self.defs:
            return self.defs[nom].genre
        if nom in self.globales:
            return 'globale'
        if nom in self.coll_rempli:
            return 'collection'
        if nom in self.ctx_tous:
            return 'contexte'
        if nom in self.listes:
            return 'source'
        if nom in MOTS_CLES or nom in ENUMS or nom in TYPES_BASE:
            return 'mot_cle'
        if nom in self.alias:
            return 'alias'
        if nom in self.champs:
            return 'champ'
        if nom.startswith('col'):
            return 'collection_inconnue'
        if nom.startswith('loc'):
            return 'contexte_inconnu'
        if nom.startswith('g') and len(nom) > 1 and nom[1].isupper():
            return 'globale_inconnue'
        return 'inconnu'

    def r_identifiants(self) -> None:
        lect_glob: dict[str, list[Lieu]] = collections.defaultdict(list)
        lect_ctx: dict[str, dict[str, list[Lieu]]] = collections.defaultdict(lambda: collections.defaultdict(list))
        lect_coll: dict[str, list[Lieu]] = collections.defaultdict(list)
        usages: collections.Counter[str] = collections.Counter()
        croisees: dict[tuple[str, str, str], list[Lieu]] = collections.defaultdict(list)
        for fo in self.app.formules:
            for k, t in refs_nues(fo):
                n = t.texte
                cl = self._classe(n, fo)
                lieu = self._lieu(fo, t.pos)
                ecriture = (id(fo), k) in self.positions_ecriture
                if cl in ('formule', 'udf', 'udf_comportement', 'type') and n != fo.lieu.objet:
                    usages[n] += 1
                elif cl == 'globale' and not ecriture:
                    lect_glob[n].append(lieu)
                elif cl == 'contexte':
                    lect_ctx[fo.lieu.ecran][n].append(lieu)
                elif cl == 'collection' and not ecriture:
                    lect_coll[n].append(lieu)
                elif cl == 'controle':
                    c = self.ctl[n]
                    if c.ecran != fo.lieu.ecran:
                        croisees[(fo.lieu.ecran, n, c.ecran)].append(lieu)
                elif cl in ('globale_inconnue', 'collection_inconnue', 'contexte_inconnu', 'inconnu'):
                    regle = {'globale_inconnue': 'R08', 'collection_inconnue': 'R12', 'contexte_inconnu': 'R10'}.get(cl, 'R06')
                    txt = {'R08': 'variable globale jamais posée', 'R12': 'collection jamais remplie',
                           'R10': 'variable de contexte jamais posée nulle part', 'R06': 'identifiant inconnu'}[regle]
                    self.ajoute(regle, fo.lieu.ecran, lieu, f'{n} : {txt}')
            # les noms de fonctions appelées comptent comme usages d'UDF ; les inconnues sont signalées
            for ap in appels(fo):
                if ap.nom in self.udfs:
                    if ap.nom != fo.lieu.objet:
                        usages[ap.nom] += 1
                elif ap.nom not in FONCTIONS and fo.jetons[ap.k].genre == 'id':
                    self.ajoute('R07', fo.lieu.ecran, self._lieu(fo, fo.jetons[ap.k].pos), f'{ap.nom}( inconnue')
        # types utilisés dans les signatures
        for d in self.defs.values():
            for _, ty in d.parametres:
                if ty in self.types:
                    usages[ty] += 1
            if d.type_retour in self.types:
                usages[d.type_retour] += 1
        self.infos['usages'] = usages
        # R09 globales jamais lues
        for n, lieux in sorted(self.globales.items()):
            if not lect_glob.get(n):
                e = lieux[0].ecran
                self.ajoute('R09', e, lieux[0], f'{n} posée {len(lieux)} fois, jamais lue')
        # R10 / R11 contexte
        for e, d in sorted(lect_ctx.items()):
            for n, lieux in sorted(d.items()):
                if n not in self.ctx_pose.get(e, {}):
                    par_nav = n in self.ctx_nav.get(e, {})
                    self.ajoute('R10', e, lieux[0], f'{n} lue {len(lieux)} fois ; ' +
                                ('posée seulement par un Navigate venant d\'ailleurs' if par_nav else
                                 'jamais posée pour cet écran'))
        for e, d in sorted(self.ctx_pose.items()):
            for n, lieux in sorted(d.items()):
                if not lect_ctx.get(e, {}).get(n):
                    self.ajoute('R11', e, lieux[0], f'{n} posée {len(lieux)} fois, jamais lue sur {e}')
        # R13 collections jamais lues ; R13b lues seulement par des formules de comportement
        for n, lieux in sorted(self.coll_rempli.items()):
            lect = lect_coll.get(n, [])
            if not lect:
                self.ajoute('R13', lieux[0].ecran, lieux[0], f'{n} remplie {len(lieux)} fois, jamais lue')
            elif all(self._comportement(x) for x in lect):
                ou = sorted({x.objet for x in lieux})
                self.ajoute('R13b', lieux[0].ecran, lieux[0],
                            f'{n} remplie dans {", ".join(ou[:4])}{"…" if len(ou) > 4 else ""} ; lue {len(lect)} fois, '
                            'seulement dans des formules de comportement')
        # R14 définitions jamais utilisées
        for n, d in sorted(self.defs.items()):
            if usages[n] == 0:
                self.ajoute('R14', 'App', f'App.Formulas.en.pfx:{d.ligne} {n}', f'{d.genre} jamais utilisée')
        # R15 références croisées
        for (e, n, e2), lieux in sorted(croisees.items()):
            self.ajoute('R15', e, lieux[0], f'{n} est sur {e2} ({len(lieux)} référence(s))')
        self.infos['lect_glob'] = lect_glob
        self.infos['lect_coll'] = lect_coll

    def _comportement(self, lieu: Lieu) -> bool:
        if lieu.ecran == 'App':
            d = self.defs.get(lieu.objet)
            return d is not None and d.genre == 'udf_comportement'
        return lieu.propriete in PROPS_COMPORTEMENT

    def r_appels(self) -> None:
        for fo in self.app.formules:
            comportement = fo.lieu.propriete in PROPS_COMPORTEMENT or \
                (fo.lieu.ecran == 'App' and self.defs.get(fo.lieu.objet, None) is not None and
                 self.defs[fo.lieu.objet].genre == 'udf_comportement')
            for ap in appels(fo):
                lieu = self._lieu(fo, fo.jetons[ap.k].pos)
                a0 = premier_id(fo, ap.args[0]) if ap.args else None
                patch_record = ap.nom == 'Patch' and a0 not in self.coll_rempli and a0 not in self.listes
                if ap.nom in FONCTIONS_COMPORTEMENT and not comportement and not patch_record:
                    self.ajoute('R20', fo.lieu.ecran, lieu, f'{ap.nom}( dans {fo.lieu.propriete or "formule nommée"}')
                if ap.nom in self.udfs and self.defs[ap.nom].genre == 'udf_comportement' and not comportement:
                    self.ajoute('R20', fo.lieu.ecran, lieu, f'UDF de comportement {ap.nom}( dans une propriété de données')
                if ap.nom == 'Navigate' and a0 and a0 not in self.ecrans:
                    self.ajoute('R16', fo.lieu.ecran, lieu, f'Navigate({a0}) : pas un écran')
                if ap.nom in ('Select', 'Reset', 'SetFocus') and a0 and a0 in self.ctl and \
                        fo.lieu.ecran not in ('App',) and self.ctl[a0].ecran != fo.lieu.ecran:
                    self.ajoute('R16', fo.lieu.ecran, lieu, f'{ap.nom}({a0}) : contrôle de {self.ctl[a0].ecran}')
                if ap.nom == 'SetFocus' and a0 and a0 in self.ctl and self.ctl[a0].type.startswith(NON_FOCALISABLES):
                    self.ajoute('R18', fo.lieu.ecran, lieu, f'SetFocus({a0}) : {self.ctl[a0].type}')
                if ap.nom == 'Char' and len(ap.args) == 1:
                    a, b = ap.args[0]
                    if b - a == 1 and fo.jetons[a].genre == 'num':
                        v = float(fo.jetons[a].texte)
                        if not 1 <= v <= 255:
                            self.ajoute('R17', fo.lieu.ecran, lieu, f'Char({fo.jetons[a].texte}) : utiliser UniChar')
                if ap.nom == 'Ungroup' and len(ap.args) >= 2:
                    a, b = ap.args[1]
                    if b - a == 1 and fo.jetons[a].genre == 'str':
                        self.ajoute('R19', fo.lieu.ecran, lieu, f'Ungroup(…, "{fo.jetons[a].texte}")')
                    a0d, a0f = ap.args[0]
                    arg0 = [t.texte for t in fo.jetons[a0d:a0f]]
                    pre = arg0 and arg0[0] == 'Filter' and 'IsEmpty' in arg0
                    post = self._filtre_englobant(fo, ap.k)
                    if not pre and not post:
                        self.ajoute('R23', fo.lieu.ecran, lieu, 'Ungroup sans Filter(…, !IsEmpty(…)) avant ni filtre '
                                    'des lignes vides après')
                if ap.nom == 'ForAll' and ap.args:
                    a, b = ap.args[0]
                    t0 = [t.texte for t in fo.jetons[a:min(b, a + 4)]]
                    if t0[:4] == ['Sequence', '(', 'CountRows', '(']:
                        corps = [t.texte for t in fo.jetons[ap.args[-1][0]:ap.args[-1][1]]]
                        if 'Index' in corps:
                            self.ajoute('R22', fo.lieu.ecran, lieu, 'ForAll(Sequence(CountRows(t)), … Index(t, …))')
                if ap.nom == 'ShowColumns' and fo.lieu.ecran == 'App' and fo.lieu.objet in self.udfs:
                    self.ajoute('R26', 'App', lieu, f'ShowColumns dans l\'UDF {fo.lieu.objet}')

    @staticmethod
    def _filtre_englobant(fo: Formule, k: int) -> bool:
        """Vrai si l'appel au jeton k est le premier argument d'un Filter dont le prédicat teste IsBlank ou IsEmpty."""
        for ap in appels(fo):
            if ap.nom == 'Filter' and ap.args and ap.args[0][0] == k and len(ap.args) >= 2:
                return any(fo.jetons[m].texte in ('IsBlank', 'IsEmpty') for a, b in ap.args[1:] for m in range(a, b))
        return False

    def r_galeries(self) -> None:
        # R21 : rectangle cliquable de ligne sous un décor (même logique que tools/verif_studio.py)
        for g in self.ctl.values():
            if not g.type.startswith('Gallery'):
                continue
            enfants = [self.ctl[n] for n in g.enfants if n in self.ctl]
            for i, c in enumerate(enfants):
                os_ = c.val('OnSelect')
                if not c.type.startswith('Rectangle') or os_ is None or os_ == '=false':
                    continue
                w = c.val('Width') or ''
                pleine = 'TemplateWidth' in w or (re.fullmatch(r'=\d+', w) is not None and int(w[1:]) >= 300)
                b0 = _boite(c)
                apres = [d.nom for d in enfants[i + 1:] if d.val('OnSelect') is None and _recouvre(b0, _boite(d))]
                if pleine and apres:
                    self.ajoute('R21', g.ecran, f'{c.fichier}:{c.ligne} {c.nom}',
                                f'dans {g.nom}, sous {len(apres)} décor(s) : {", ".join(apres[:3])}')
            # R24 / R25 dans les modèles de galerie
            items = g.val('Items') or ''
            lignes_addcolumns = 'AddColumns(' in items
            for n in self._descendants(g.nom):
                c = self.ctl[n]
                for p in c.props:
                    fo = self._formule_de(c, p)
                    if fo is None:
                        continue
                    j = fo.jetons
                    for k in range(len(j) - 3):
                        if j[k].texte == '/' and j[k + 1].texte == 'ThisItem' and j[k + 2].texte == '.':
                            champ = j[k + 3].texte
                            garde = re.search(rf'If\(\s*ThisItem\.{re.escape(champ)}\s*=\s*0\s*,', fo.texte)
                            self.ajoute('R24', c.ecran, self._lieu(fo, j[k].pos), f'division par ThisItem.{champ}' +
                                        (f' ; garde If(ThisItem.{champ} = 0, …) présente : effet sur une ligne vide (Blank) '
                                         'non vérifié ; la leçon 13 demande Max(…, 1)' if garde else ''))
                    if lignes_addcolumns:
                        for ap in appels(fo):
                            d = self.defs.get(ap.nom)
                            if d is None or not d.genre.startswith('udf'):
                                continue
                            for (pn, pt), arg in zip(d.parametres, ap.args, strict=False):
                                if pt in self.types and premier_id(fo, arg) == 'ThisItem':
                                    self.ajoute('R25', c.ecran, self._lieu(fo, j[ap.k].pos),
                                                f'{ap.nom}(ThisItem) : paramètre {pn}: {pt}, lignes AddColumns de {g.nom}')

    def r_hauteurs_tables(self) -> None:
        """R29 : galerie dont Items est une table littérale d'App.Formulas (ou son tri) et dont la hauteur est écrite en dur."""
        lignes: dict[str, int] = {}
        for n, d in self.defs.items():
            if d.genre == 'formule' and d.formule and d.formule.texte.lstrip().startswith('Table('):
                j = d.formule.jetons
                fin = d.formule.paires.get(1)
                if fin is not None and j[0].texte == 'Table':
                    lignes[n] = sum(1 for k in range(2, fin) if j[k].texte == '{' and j[k - 1].texte in ('(', ','))
        for g in self.ctl.values():
            if not g.type.startswith('Gallery'):
                continue
            m = re.fullmatch(r'=(?:Sort\()?(\w+)(?:, \w+\))?', g.val('Items') or '')
            h, ts = _nb(g.val('Height')), _nb(g.val('TemplateSize'))
            if m and m.group(1) in lignes and h is not None and ts:
                par_rang = int(_nb(g.val('WrapCount')) or 1)
                attendu = -(-lignes[m.group(1)] // par_rang) * ts
                if h != attendu:
                    self.ajoute('R29', g.ecran, f'{g.fichier}:{g.ligne} {g.nom}',
                                f'Height {h:g} ; {m.group(1)} a {lignes[m.group(1)]} lignes x {ts:g} = {attendu:g}')

    def _descendants(self, nom: str) -> Iterator[str]:
        for e in self.ctl[nom].enfants:
            if e in self.ctl:
                yield e
                yield from self._descendants(e)

    def _formule_de(self, c: Controle, p: str) -> Formule | None:
        if not hasattr(self, '_fo_index'):
            self._fo_index = {(f.lieu.objet, f.lieu.propriete): f for f in self.app.formules if f.lieu.ecran != 'App'}
        return self._fo_index.get((c.nom, p))

    # ------------------------------------------------------------------ accessibilité
    @staticmethod
    def _interactif(c: Controle) -> bool:
        v = c.val('OnSelect')
        return v is not None and v not in ('=false', '=', '=""')

    @staticmethod
    def _declencheur_cache(c: Controle) -> bool:
        return c.type.startswith('Label') and c.val('Text') in ('=""', None) and \
            (_nb(c.val('Width')) or 99) <= 1 and (_nb(c.val('Height')) or 99) <= 1

    def r_accessibilite(self) -> None:
        selects: collections.Counter[str] = collections.Counter()
        for fo in self.app.formules:
            for ap in appels(fo):
                if ap.nom == 'Select' and ap.args:
                    selects[premier_id(fo, ap.args[0]) or ''] += 1
        for c in self.ctl.values():
            if not self._interactif(c) or c.type.startswith('Gallery'):
                continue
            ti = c.val('TabIndex')
            ou = f'{c.fichier}:{c.ligne} {c.nom}'
            cache = self._declencheur_cache(c)
            if cache:
                regle = 'R28' if selects[c.nom] else 'R27'
                self.ajoute(regle, c.ecran, ou, f'appelé {selects[c.nom]} fois par Select() ; '
                            f'OnSelect de {len(c.val("OnSelect") or "")} caractères')
            if self._cache_ecran(c):
                continue    # Visible = false en dur : ni focus ni tabulation possibles (Studio ne le compte pas)
            if ti is None or re.fullmatch(r'=-\d+', ti):
                nature = ' (déclencheur caché 1 x 1 : -1 voulu)' if cache else \
                    (' (voile de fermeture : -1 voulu, fermeture au clavier ailleurs)' if 'Voile' in c.nom else '')
                self.ajoute('A01', c.ecran, ou, f'{c.type.split("@")[0]}, TabIndex {ti or "absent (-1)"}{nature}')
            if not c.type.startswith('Label'):
                al = c.val('AccessibleLabel')
                if al is None or al in ('=""', '='):
                    self.ajoute('A02', c.ecran, ou, f'{c.type.split("@")[0]}, AccessibleLabel {al or "absent"}')
            fbt = c.val('FocusedBorderThickness')
            # Image et Rectangle ont une épaisseur de focus non nulle par défaut (Studio ne les signale pas : S03) ;
            # Label : 0 par défaut.
            if c.type.startswith('Label') and (fbt is None or fbt == '=0') and not (ti and re.fullmatch(r'=-\d+', ti)) \
                    and not cache:
                self.ajoute('A03', c.ecran, ou, f'{c.type.split("@")[0]}, FocusedBorderThickness {fbt or "absent"}')

    @staticmethod
    def _cache_ecran(c: Controle) -> bool:
        return c.val('Visible') == '=false' and not c.dans_galerie

    @staticmethod
    def _peut_etre_vide(al: str | None) -> bool:
        """Étiquette absente, vide, simple champ de ThisItem (vide dans le modèle de galerie), ou If de tête dont
        un résultat est la chaîne vide."""
        if al is None or al in ('=""', '='):
            return True
        corps = al[1:].strip()
        if re.fullmatch(r'ThisItem\.\w+', corps):
            return True
        fo = Formule(Lieu('', 0, '', '', ''), corps, 0, lexe(corps), {})
        fo.paires = appariements(fo.jetons)
        tete = next(appels(fo), None)
        if tete is None or tete.k != 0 or tete.nom != 'If' or fo.paires.get(1) != len(fo.jetons) - 1:
            return False
        resultats = tete.args[1::2] + ([tete.args[-1]] if len(tete.args) % 2 == 1 else [])
        return any(b - a == 1 and fo.jetons[a].genre == 'str' and fo.jetons[a].texte == '' for a, b in resultats)

    def r_studio_a11y(self) -> None:
        for c in self.ctl.values():
            fam = c.type.split('@')[0]
            if self._cache_ecran(c):
                continue
            ou = f'{c.fichier}:{c.ligne} {c.nom}' + (' [interactif]' if self._interactif(c) or
                                                     fam.startswith('Classic/') else '')
            if fam in ('Rectangle', 'Image', 'Gallery', 'Classic/TextInput', 'Classic/DropDown') \
                    and self._peut_etre_vide(c.val('AccessibleLabel')):
                self.ajoute('S01', c.ecran, ou, f'{fam}, AccessibleLabel {(c.val("AccessibleLabel") or "absent")[:50]}')
            ti = c.val('TabIndex')
            if fam in ('Label', 'Rectangle', 'Image', 'Gallery') and (ti is None or re.fullmatch(r'=-\d+', ti)):
                self.ajoute('S02', c.ecran, ou, f'{fam}, TabIndex {ti or "absent"}')
            if ti and re.fullmatch(r'=-\d+', ti) and fam not in ('Label', 'Rectangle', 'Image', 'Gallery'):
                self.ajoute('S02', c.ecran, ou, f'{fam}, TabIndex {ti}')
            if fam == 'Label' and (c.val('FocusedBorderThickness') in (None, '=0')):
                self.ajoute('S03', c.ecran, ou, 'Label, FocusedBorderThickness absent')
            if ti and re.fullmatch(r'=\d+', ti) and int(ti[1:]) > 0:
                self.ajoute('S04', c.ecran, ou, f'{fam}, TabIndex {ti}')

    # ------------------------------------------------------------------ performances
    def r_performances(self) -> None:
        # P01 : CountRows(x.AllItems), une fois par propriété
        for fo in self.app.formules:
            for m in re.finditer(r'CountRows\(\s*(\w+)\.AllItems\s*\)', fo.texte):
                if m.group(1) != 'Self':
                    self.ajoute('P01', fo.lieu.ecran, self._lieu(fo, m.start()),
                                f'CountRows({m.group(1)}.AllItems) -> {m.group(1)}.AllItemsCount')
                else:
                    self.ajoute('P08', fo.lieu.ecran, self._lieu(fo, m.start()), 'CountRows(Self.AllItems)')
        # P02 : entrée de texte lue par beaucoup de propriétés sans DelayOutput
        lecteurs: collections.Counter[str] = collections.Counter()
        for fo in self.app.formules:
            for nom in re.findall(r'\b(\w+)\.Text\b', fo.texte):
                lecteurs[nom] += 1
        for c in self.ctl.values():
            if 'TextInput' not in c.type:
                continue
            do = c.val('DelayOutput')
            if do != '=true' and lecteurs[c.nom] >= SEUIL_P02:
                self.ajoute('P02', c.ecran, f'{c.fichier}:{c.ligne} {c.nom}',
                            f'DelayOutput {do or "absent (faux)"}, .Text cité {lecteurs[c.nom]} fois')
            if 'OnChange' in c.props and do != '=true':
                self.ajoute('P06', c.ecran, f'{c.fichier}:{c.ligne} {c.nom}', f'OnChange avec DelayOutput {do or "absent"}')
        # P03 : nombre de contrôles par écran
        par_ecran = collections.Counter(c.ecran for c in self.ctl.values() if not c.dans_galerie)
        self.infos['controles_par_ecran'] = par_ecran
        for e, n in par_ecran.most_common():
            if n >= SEUIL_P03:
                rel = self.app.ecrans[e][0]
                self.ajoute('P03', e, rel, f'{n} contrôles de 1er niveau (Studio : seuil entre 84 et 90)')
        # P04 : une liste entière copiée dans une collection ; P05 : délégation ; P07 : écriture dans ForAll
        for fo in self.app.formules:
            vu_p07 = False
            for ap in appels(fo):
                lieu = self._lieu(fo, fo.jetons[ap.k].pos)
                if ap.nom in ('ClearCollect', 'Collect') and len(ap.args) >= 2:
                    s1 = self._source_directe(fo, ap.args[1])
                    if s1:
                        regle = 'P04' if fo.lieu.ecran != 'App' else 'P04a'
                        self.ajoute(regle, fo.lieu.ecran, lieu,
                                    f'{ap.nom}({premier_id(fo, ap.args[0])}, \'{s1}\') : liste entière ({self.listes[s1]} éléments)')
                if ap.nom == 'ForAll' and len(ap.args) >= 2 and not vu_p07:
                    ecrit = self._ecritures(fo, ap.args[-1])
                    if ecrit:
                        self.ajoute('P07', fo.lieu.ecran, lieu, 'ForAll qui écrit : ' + ', '.join(sorted(ecrit)))
                        vu_p07 = True
                if not ap.args:
                    continue
                s0 = self._source_directe(fo, ap.args[0])
                if not s0:
                    continue
                taille = self.listes[s0]
                gr = 'RISQUE (> 2 000 éléments)' if taille > 2000 else f'{taille} éléments, sous la limite de 2 000'
                cols = self.colonnes_par_liste.get(s0, set())
                if ap.nom in NON_DELEGABLES_SP:
                    self.ajoute('P05', fo.lieu.ecran, lieu, f'{ap.nom}(\'{s0}\', …) jamais délégué à SharePoint ; {gr}')
                if ap.nom in ('Filter', 'LookUp') and len(ap.args) >= 2 and taille > 2000:
                    utilisees = sorted({fo.jetons[m].texte for a, b in ap.args[1:] for m in range(a, b)
                                        if fo.jetons[m].genre in ('id', 'qid') and fo.jetons[m].texte in cols
                                        and fo.jetons[m - 1].texte != '.'})
                    idx = [c for c in utilisees if c in self.indexees.get(s0, set()) | {'ID'}]   # ID : clé de l'élément
                    etat = 'au moins une colonne indexée' if idx else 'AUCUNE colonne indexée (seuil de 5 000)'
                    self.ajoute('P05b', fo.lieu.ecran, lieu, f'{ap.nom}(\'{s0}\' {taille} éléments) sur '
                                f'{", ".join(utilisees) or "aucune colonne reconnue"} : {etat}')
                if ap.nom in NON_DELEGABLES_SP:
                    pass
                elif ap.nom in ('Filter', 'LookUp', 'Search') and len(ap.args) >= 2:
                    mauvais = self._predicat_non_delegable(fo, ap.args[1:], cols)
                    if mauvais:
                        self.ajoute('P05', fo.lieu.ecran, lieu,
                                    f'{ap.nom}(\'{s0}\', …) : {", ".join(mauvais)} sur une colonne ; {gr}')
                elif ap.nom in ('Sort', 'SortByColumns') and len(ap.args) >= 2:
                    a, b = ap.args[1]
                    if b - a > 1:
                        self.ajoute('P05', fo.lieu.ecran, lieu, f'{ap.nom}(\'{s0}\', formule) : tri calculé ; {gr}')

    def r_delegation_studio(self) -> None:
        """P09 : reproduit les 65 avertissements « Formules » de Studio (relevé du 10/12, répartition par écran). Règles
        déduites, non publiées par Microsoft : (a) LookUp sur une liste écrit à l'intérieur d'un With ou d'un ForAll : 2 ;
        (b) Sort/SortByColumns d'un Filter sur une liste dont le prédicat cite un nom posé par With, ForAll As ou un
        paramètre : 2 (« ne peut pas être évaluée à distance » + délégation) ; (c) dans une UDF, Filter/LookUp sur une liste
        dont le prédicat cite un paramètre : 2 ; (d) appel d'une telle UDF : 1 par appel ; (e) Filter/LookUp à prédicat
        littéral (true, false) : 1 (« Ce prédicat est une valeur littérale »)."""
        udf_param: set[str] = set()
        for d in self.defs.values():
            if d.genre.startswith('udf') and d.formule and d.parametres:
                params = {p for p, _ in d.parametres}
                for ap in appels(d.formule):
                    if ap.nom in ('Filter', 'LookUp') and len(ap.args) >= 2 and self._source_directe(d.formule, ap.args[0]):
                        if self._cite(d.formule, ap.args[1:], params):
                            udf_param.add(d.nom)
                            self.ajoute('P09', 'App', self._lieu(d.formule, d.formule.jetons[ap.k].pos),
                                        f'(c) x2 {ap.nom}(\'{d.formule.jetons[ap.args[0][0]].texte}\', …) cite le paramètre')
                            self.ajoute('P09', 'App', self._lieu(d.formule, d.formule.jetons[ap.k].pos), '(c) second avertissement')
        for fo in self.app.formules:
            j = fo.jetons
            liste = list(appels(fo))
            portees = [(ap, self._noms_portee(fo, ap)) for ap in liste if ap.nom in ('With', 'ForAll')]
            for ap in liste:
                lieu = self._lieu(fo, j[ap.k].pos)
                fin = fo.paires.get(ap.k + 1, ap.k)
                englobants = [(w, noms) for w, noms in portees if w.k < ap.k and fo.paires.get(w.k + 1, w.k) > fin]
                if ap.nom in self.udfs and ap.nom in udf_param:
                    self.ajoute('P09', fo.lieu.ecran, lieu, f'(d) x1 appel de {ap.nom}')
                if not ap.args:
                    continue
                s0 = self._source_directe(fo, ap.args[0])
                if ap.nom == 'LookUp' and s0 and englobants:
                    for _ in range(2):
                        self.ajoute('P09', fo.lieu.ecran, lieu, f'(a) x2 LookUp(\'{s0}\', …) dans {englobants[-1][0].nom}')
                if ap.nom in ('Sort', 'SortByColumns') and ap.args[0][1] - ap.args[0][0] > 3:
                    a0 = ap.args[0][0]
                    if j[a0].texte == 'Filter' and j[a0 + 1].texte == '(':
                        interne = next((x for x in liste if x.k == a0), None)
                        if interne and len(interne.args) >= 2 and self._source_directe(fo, interne.args[0]):
                            noms = set().union(*(n for _, n in englobants)) | set(fo.parametres)
                            if self._cite(fo, interne.args[1:], noms):
                                for _ in range(2):
                                    self.ajoute('P09', fo.lieu.ecran, lieu, f'(b) x2 Sort(Filter(\'{j[interne.args[0][0]].texte}\', …nom local…))')
                if ap.nom in ('Filter', 'LookUp') and len(ap.args) >= 2:
                    a, b = ap.args[1]
                    if b - a == 1 and j[a].texte in ('true', 'false'):
                        self.ajoute('P09', fo.lieu.ecran, lieu, f'(e) x1 prédicat littéral {ap.nom}(…, {j[a].texte})')

    @staticmethod
    def _noms_portee(fo: Formule, ap: Appel) -> set[str]:
        """Noms posés par un With (champs de son premier argument) ou un ForAll (alias « As x »)."""
        if ap.nom == 'With' and ap.args:
            return {n for n, _ in champs_du_record(fo, ap.args[0])}
        if ap.nom == 'ForAll' and ap.args:
            a, b = ap.args[0]
            j = fo.jetons
            return {j[k + 1].texte for k in range(a, b - 1) if j[k].texte == 'As'}
        return set()

    @staticmethod
    def _cite(fo: Formule, args: list[tuple[int, int]], noms: set[str]) -> bool:
        j = fo.jetons
        return any(j[m].genre in ('id', 'qid') and j[m].texte in noms and (m == 0 or j[m - 1].texte != '.')
                   for a, b in args for m in range(a, b))

    def _ecritures(self, fo: Formule, arg: tuple[int, int]) -> set[str]:
        """Écritures (Patch, Collect…) sur une collection ou une source dans l'intervalle de jetons donné."""
        a, b = arg
        res = set()
        for k in range(a, b - 2):
            t = fo.jetons[k]
            if t.texte in OPS_COLLECTION_ECRITURE and fo.jetons[k + 1].texte == '(':
                cible = fo.jetons[k + 2].texte
                if cible in self.coll_rempli or cible in self.listes:
                    res.add(f'{t.texte}({cible})')
        return res

    @staticmethod
    def _predicat_non_delegable(fo: Formule, args: list[tuple[int, int]], cols: set[str]) -> list[str]:
        """Fonctions ou opérateurs non délégables appliqués à une colonne nue de la liste (approximation)."""
        j = fo.jetons
        res = set()
        for a, b in args:
            for k in range(a, b):
                t = j[k]
                if t.genre == 'id' and t.texte in PREDICAT_NON_DELEGABLE and k + 1 < b and j[k + 1].texte == '(':
                    fin = fo.paires.get(k + 1, b)
                    if any(j[m].genre in ('id', 'qid') and j[m].texte in cols and j[m - 1].texte != '.'
                           for m in range(k + 2, fin)):
                        res.add(t.texte)
                elif t.texte in ('in', 'exactin'):
                    voisins = [j[k - 1]] if k - 1 >= a else []
                    voisins += [j[k + 1]] if k + 1 < b else []
                    if any(v.genre in ('id', 'qid') and v.texte in cols for v in voisins):
                        res.add(t.texte)
        return sorted(res)

    def _source_directe(self, fo: Formule, arg: tuple[int, int]) -> str | None:
        a, b = arg
        if b - a == 1 and fo.jetons[a].texte in self.listes:
            return fo.jetons[a].texte
        return None

    # ------------------------------------------------------------------ sources, médias, FR
    def r_sources(self) -> None:
        vues: collections.Counter[str] = collections.Counter()
        for fo in self.app.formules:
            for _k, t in refs_nues(fo):
                if t.texte in self.listes:
                    vues[t.texte] += 1
        self.infos['sources_vues'] = vues
        for nom in sorted(self.listes):
            if not vues[nom]:
                self.ajoute('D02', '-', 'colonnes_sources.txt', f'« {nom} » ({self.listes[nom]} éléments) jamais référencée')
        for c in self.ctl.values():
            im = c.val('Image')
            if im and re.fullmatch(r"=('[^']+'|[^\W\d]\w*)", im):
                nom = im[1:].strip("'")
                if nom not in self.defs:
                    self.ajoute('D03', c.ecran, f'{c.fichier}:{c.ligne} {c.nom}', f'média « {nom} »')
        for fo in self.app.formules:
            for t in fo.jetons:
                if t.genre in ('id', 'qid') and t.texte in INUTILISES_STUDIO:
                    self.ajoute('D04', fo.lieu.ecran, self._lieu(fo, t.pos), f'« {t.texte} » nommé')
        # D01 : référence à une source qui ressemble à une liste mais absente des 22 (identifiant entre apostrophes
        # inconnu et premier argument d'une fonction de table)
        for fo in self.app.formules:
            for ap in appels(fo):
                if ap.nom in ('Filter', 'LookUp', 'ClearCollect', 'Collect', 'Patch', 'Remove', 'RemoveIf', 'CountRows',
                              'First', 'Sort', 'SortByColumns', 'ShowColumns', 'DataSourceInfo', 'Search') and ap.args:
                    i0 = 1 if ap.nom in ('ClearCollect', 'Collect') else 0
                    if len(ap.args) <= i0:
                        continue
                    n = premier_id(fo, ap.args[i0])
                    if n and fo.jetons[ap.args[i0][0]].genre == 'qid' and n not in self.listes:
                        self.ajoute('D01', fo.lieu.ecran, self._lieu(fo, fo.jetons[ap.k].pos), f'{ap.nom}(\'{n}\', …)')

    def r_fr(self) -> None:
        if not self.app.texte_fr:
            return
        sys.path.insert(0, str(RACINE / 'tools'))
        try:
            from fx_fr import to_fr   # lecture seule : fonction pure de tools/fx_fr.py
        except ImportError:
            self.ajoute('F01', 'App', 'tools/fx_fr.py', 'module fx_fr introuvable : comparaison FR non faite')
            return
        finally:
            sys.path.pop(0)
        if to_fr(self.app.texte_en) != self.app.texte_fr:
            self.ajoute('F01', 'App', 'App.Formulas.fr.pfx', 'différent de to_fr(App.Formulas.en.pfx)')


def _nb(v: str | None) -> float | None:
    try:
        return float(str(v).lstrip('='))
    except (TypeError, ValueError):
        return None


def _boite(c: Controle) -> tuple[float, float, float, float] | None:
    x, y, w, h = (_nb(c.val(k)) for k in ('X', 'Y', 'Width', 'Height'))
    if None in (x, y, w, h):
        return None
    return x, y, x + w, y + h


def _recouvre(b0: tuple | None, b: tuple | None) -> bool:
    if b0 is None or b is None:
        return True
    return not (b[0] >= b0[2] or b[2] <= b0[0] or b[1] >= b0[3] or b[3] <= b0[1])


# ---------------------------------------------------------------------------------------------- rapport
def rapport(ctrl: Controleur, tout: bool = False) -> str:
    app = ctrl.app
    par_regle = collections.defaultdict(list)
    for c in ctrl.constats:
        par_regle[c.regle].append(c)
    ecrans = sorted(app.ecrans)
    out = ['Contrôle statique complet de MIHA (rounds/T25/CODE/controle_complet.py)',
           f'Appli lue : {app.dossier} ; {len(ecrans)} écrans, {len(app.controles)} contrôles, '
           f'{len(app.definitions)} définitions dans App.Formulas, {len(app.formules)} propriétés et définitions analysées.',
           f'Sources réelles : {len(ctrl.listes)} listes (colonnes_sources.txt).',
           'Règles « S » et « P » : définitions DÉDUITES du relevé de Studio (voir CONSTATS.md) ; colonne Studio : son chiffre.',
           'Studio « 0 err. » : 0 erreur de formule au relevé ; « méd. » : médias inutilisés (non visibles dans le YAML).',
           '', '1. Tableau par règle', '-' * 118,
           f'{"Règle":5} {"Gravité":9} {"Nombre":>7} {"Studio":>8}  Libellé', '-' * 118]
    for r in REGLES:
        n = len(par_regle[r.code])
        out.append(f'{r.code:5} {r.gravite:9} {n:>7} {r.studio:>8}  {r.titre}')
    out += ['', '2. Tableau par écran (constats par règle ; « . » = 0)', '-' * 118]
    codes = [r.code for r in REGLES if par_regle[r.code]]
    entete = f'{"Écran":17}' + ''.join(f'{c:>5}' for c in codes)
    out.append(entete)
    for e in ['App', '-'] + ecrans:
        ligne = f'{e:17}'
        tot = 0
        for c in codes:
            n = sum(1 for x in par_regle[c] if x.ecran == e)
            tot += n
            ligne += f'{n if n else ".":>5}'
        if tot:
            out.append(ligne)
    par_ecran = ctrl.infos.get('controles_par_ecran', {})
    out += ['', 'Contrôles de 1er niveau par écran (hors modèles de galerie) : ' + ', '.join(f'{e} {n}' for e, n in sorted(par_ecran.items(),
                                                                                 key=lambda x: -x[1]))]
    out += ['', '3. Détail par règle', '-' * 118]
    for r in REGLES:
        lst = par_regle[r.code]
        if not lst:
            continue
        out.append(f'[{r.code}] {r.titre} — {len(lst)} constat(s) ; gravité {r.gravite}' +
                   (f' ; Studio : {r.studio}' if r.studio else ''))
        limite = 10 ** 6 if tout else (60 if r.code in ('S01', 'S02', 'S03') else 400)
        if r.code in ('S01', 'S02', 'S03'):
            fam = collections.Counter(x.texte.split(',')[0] + (' interactif' if '[interactif]' in x.lieu else '')
                                      for x in lst)
            out.append('    répartition : ' + ', '.join(f'{k} {v}' for k, v in fam.most_common()))
        for x in lst[:limite]:
            out.append(f'  - {x.lieu} : {x.texte}')
        if len(lst) > limite:
            out.append(f'  … {len(lst) - limite} autres (liste complète : --tout)')
        out.append('')
    vues = ctrl.infos.get('sources_vues', {})
    out.append('Sources référencées (nombre de références) : ' +
               ', '.join(f'{k} {v}' for k, v in sorted(vues.items(), key=lambda x: -x[1])))
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------------------------------------- essais du contrôleur
def autotest() -> int:
    """Cas construits : chaque règle importante doit lever (ou non) un constat. Retourne le nombre d'échecs."""
    import tempfile
    echecs = 0

    def verifie(nom: str, cond: bool) -> None:
        nonlocal echecs
        print(('ok    ' if cond else 'ÉCHEC ') + nom)
        echecs += 0 if cond else 1

    # lexique
    j = lexe('If(a = "x""y", \'Nom local\', 1.5) // fin')
    verifie('lexe : chaîne avec "" échappé', [t.texte for t in j if t.genre == 'str'] == ['x"y'])
    verifie('lexe : identifiant entre apostrophes', [t.texte for t in j if t.genre == 'qid'] == ['Nom local'])
    verifie('lexe : commentaire ignoré', j[-1].texte == ')')
    verifie('equilibre : ok', equilibre('f(a, [b], {c: 1})') == 'ok')
    verifie('equilibre : déséquilibre détecté', equilibre('f(a, (b)') != 'ok')
    verifie('equilibre : parenthèse dans une chaîne ignorée', equilibre('f(")")') == 'ok')

    formules = '''Appli = {Nom: "MIHA"};
TPt := Type({a: Number});
Inutile(x: Number): Number = x + 1;
Lit(p: TPt): Number = p.a;
Charge(): Void = {ClearCollect(colJamaisLue, 'Liste des sites'); Set(gJamaisLue, 1)};
Menu = Table({k: 1}, {k: 2});
'''
    ecran_a = '''Screens:
  Scr_A:
    Properties:
      OnVisible: |-
        =Charge(); UpdateContext({locA: 1}); Set(gLue, 2); ClearCollect(colLue, Table({a: 1}))
    Children:
      - a_lbl:
          Control: Label@2.5.1
          Properties:
            Text: =Appli.Nom & gLue & locA & locPasPosee & b_lbl.Text & gJamaisPosee & Char(300)
            OnSelect: =SetFocus(a_rect); Navigate(Scr_Inconnu, ScreenTransition.None)
      - a_rect:
          Control: Rectangle@2.3.0
          Properties:
            X: 0
            OnSelect: =Set(gX, 1)
            TabIndex: =3
      - a_gal:
          Control: Gallery@2.15.0
          Properties:
            Items: =AddColumns(colLue, b, 2)
            AccessibleLabel: ="Liste"
          Children:
            - a_galMenu:
                Control: Gallery@2.15.0
                Properties:
                  Items: =Menu
                  Height: =30
                  TemplateSize: =10
                  AccessibleLabel: ="Menu"
            - a_lblDiv:
                Control: Label@2.5.1
                Properties:
                  Text: =Text(1 / ThisItem.a) & Lit(ThisItem) & CountRows(colLue) & Ungroup(colLue, "a")
'''
    ecran_b = '''Screens:
  Scr_B:
    Children:
      - b_lbl:
          Control: Label@2.5.1
          Properties:
            Text: ="b" & Set(gY, 1)
            Visible: =CountRows(a_gal.AllItems) > 0 && colLue.a
'''
    with tempfile.TemporaryDirectory() as d:
        dd = Path(d)
        (dd / 'screens').mkdir()
        (dd / 'App.Formulas.en.pfx').write_text(formules, encoding='utf-8')
        (dd / 'screens/Scr_A.yaml').write_text(ecran_a, encoding='utf-8')
        (dd / 'screens/Scr_B.yaml').write_text(ecran_b, encoding='utf-8')
        src = dd / 'src.txt'
        src.write_text('## Liste des sites|108|vtrue\nTitle|Title|Text|R\n', encoding='utf-8')
        app = charge_appli(dd)
        ctrl = Controleur(app, *lit_sources(src))
        ctrl.lance()
        par = collections.defaultdict(list)
        for c in ctrl.constats:
            par[c.regle].append(c.texte)
        verifie('R01 : aucun échec de lecture', not par['R01'])
        verifie('R02 : X sans « = »', any('valeur « 0 »' in t for t in par['R02']))
        verifie('R08 : gJamaisPosee lue jamais posée', any(t.startswith('gJamaisPosee') for t in par['R08']))
        verifie('R09 : gJamaisLue posée jamais lue', any(t.startswith('gJamaisLue') for t in par['R09']))
        verifie('R09 : gLue non signalée', not any(t.startswith('gLue') for t in par['R09']))
        verifie('R10 : locPasPosee', any(t.startswith('locPasPosee') for t in par['R10']))
        verifie('R13 : colJamaisLue', any(t.startswith('colJamaisLue') for t in par['R13']))
        verifie('R13 : colLue non signalée', not any(t.startswith('colLue') for t in par['R13']))
        verifie('R14 : Inutile jamais utilisée', any('Inutile' in c.lieu for c in ctrl.constats if c.regle == 'R14'))
        verifie('R14 : Lit utilisée', not any(c.lieu.endswith(' Lit') for c in ctrl.constats if c.regle == 'R14'))
        verifie('R15 : b_lbl depuis Scr_A', any(t.startswith('b_lbl') for t in par['R15']))
        verifie('R15 : a_gal depuis Scr_B', any(t.startswith('a_gal') for t in par['R15']))
        verifie('R16 : Navigate vers un non-écran', any('Scr_Inconnu' in t for t in par['R16']))
        verifie('R17 : Char(300)', any('Char(300)' in t for t in par['R17']))
        verifie('R18 : SetFocus sur un rectangle', any('a_rect' in t for t in par['R18']))
        verifie('R19 : Ungroup avec une chaîne', bool(par['R19']))
        verifie('R20 : Set dans Text', any('Set(' in t for t in par['R20']))
        verifie('R24 : division par ThisItem', bool(par['R24']))
        verifie('R25 : Lit(ThisItem) sur lignes AddColumns', any('Lit(ThisItem)' in t for t in par['R25']))
        verifie('A01 : rectangle interactif sans TabIndex ? (TabIndex 3 : pas de constat)', not any('a_rect' in c.lieu for c in ctrl.constats if c.regle == 'A01'))
        verifie('A02 : rectangle interactif sans étiquette', any('a_rect' in c.lieu for c in ctrl.constats if c.regle == 'A02'))
        verifie('A01 : label interactif sans TabIndex', any('a_lbl' in c.lieu for c in ctrl.constats if c.regle == 'A01'))
        verifie('S04 : TabIndex 3', any('a_rect' in c.lieu for c in ctrl.constats if c.regle == 'S04'))
        verifie('P01 : CountRows(AllItems)', bool(par['P01']))
        verifie('R29 : hauteur 30 pour 2 lignes de 10', any('a_galMenu' in c.lieu for c in ctrl.constats if c.regle == 'R29'))
        verifie('P04a : ClearCollect d\'une liste entière dans une UDF', bool(par['P04a']))
        (dd / 'screens/Scr_C.yaml').write_text('Screens:\n  Scr_C:\n    Properties:\n      Fill: =a: b\n', encoding='utf-8')
        app2 = charge_appli(dd)
        verifie('R01 : YAML invalide signalé', any('Scr_C' in e for e in app2.erreurs_lecture))
    print('autotest :', 'OK' if not echecs else f'{echecs} échec(s)')
    return echecs


# ---------------------------------------------------------------------------------------------- entrée
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--app', type=Path, default=APP_DEFAUT)
    ap.add_argument('--sources', type=Path, default=SOURCES_DEFAUT)
    ap.add_argument('--sortie', type=Path, default=SORTIE_DEFAUT)
    ap.add_argument('--tout', action='store_true', help='détail complet des règles S01 à S03')
    ap.add_argument('--autotest', action='store_true')
    a = ap.parse_args(argv)
    if a.autotest:
        return 1 if autotest() else 0
    app = charge_appli(a.app)
    if not app.ecrans:
        print('aucun écran lu dans', a.app, file=sys.stderr)
        return 2
    ctrl = Controleur(app, *lit_sources(a.sources))
    ctrl.lance()
    texte = rapport(ctrl, a.tout)
    a.sortie.write_text(texte, encoding='utf-8')
    compte = collections.Counter(c.regle for c in ctrl.constats)
    bloquants = sum(n for r, n in compte.items() if REGLES_PAR_CODE[r].gravite == 'bloquant')
    print(f'{len(ctrl.constats)} constats, dont {bloquants} sur des règles bloquantes ; rapport : {a.sortie}')
    for r in REGLES:
        if compte[r.code]:
            print(f'  {r.code} {compte[r.code]:>5}  {r.titre[:90]}')
    return 1 if bloquants else 0


if __name__ == '__main__':
    sys.exit(main())
