"""T25, tour 3 (intégration, rôle CODE) : UNE chaîne de correctifs, appliquée aux GÉNÉRATEURS d'une copie du dépôt par
t25_assemble.py --correctifs rounds/T25/CODE/correctifs_T25.py --copie /tmp/t25_final.

Ordre arrêté par le coordinateur (10/12, tour 3) :
  1. SP (rounds/T25/SP/correctifs_source.py) puis PA (rounds/T25/PA/pa_correctifs.py), par pa_correctifs.appliquer(racine, True),
     tel quel : SP-1 à SP-6 (dont idx_maj réécrit, A6b), puis PA (PA-1e/u/i, PA-4 à PA-8, PA-14, PA-17, PA-20, PA-D1 à D6, CODE-8,
     COORD-1 version PA) ;
  2. CODE (correctifs_A.py) SANS ce que SP/PA font déjà : on garde A2, A4 (rail 384), A5, A7, A8, A9, A10 ; on retire A1 (= PA-D6),
     A3 (= PA-20), A6a (= SP-4/PA-1i), A6b (= SP), A6c (= SP-5a), A6d (= PA-D1), A6e (= PA-D2), A6f (= PA-1e), A6g (= PA-D3 à D5),
     SP-1 (= SP-1c), SP-6, PA-7, PA-8 ;
  3. AP (rounds/T25/AP/CONFRONTATION.md §3) : A-1 (focus des 6 boutons), A-2 (focus des étiquettes et images cliquables),
     A-6 (gLocIdxMs, publiée dans GLOBAUX de A), A-7 (variable nommée gLtbVue, avec mise à jour de rounds/T23/B/controle_t23b.py) ; A-3 = CODE A8, A-4 = passe finale,
     A-5 = CODE A2 (pas de double application) ; A-8 non appliqué (COORD-1 : version PA) ;
  4. formules nommées mortes : EtageNorme (tools/miha.py) et le type TLocDefauts (rounds/T23/A/t23_a.py) ;
  5. chemins absolus insérés par les correctifs (SP-3 : /home/claude/norah/rounds/T13/A) ramenés à la copie.
La passe finale (lectures entières de SP, puis recette d'accessibilité) est faite par t25_assemble.py sur l'appli assemblée.
Chaque remplacement est exact et compté (arrêt sinon) ; application séquentielle fichier par fichier."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
T25 = ICI.parent
REELS = ('/home/claude/norah', '/home/claude/miha')

GARDES_CODE = ('A2', 'A5', 'A7', 'A8', 'A9', 'A10')   # + A4 (RAIL_384, ajout en fin de tools/t23_phase1.py)

T12, A13, MIHA, T23A, T23B = 'tools/miha_t12.py', 'rounds/T13/A/a_t13.py', 'tools/miha.py', 'rounds/T23/A/t23_a.py', 'rounds/T23/B/t23_b.py'
CT23B = 'rounds/T23/B/controle_t23b.py'
FOCUS_ACCENT = "FocusedBorderColor='=If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)'"
BLOC_FOCUS = ("    if 'OnSelect' in p and p.get('TabIndex', '=-1') != '=-1':\n"
              "        p.setdefault('FocusedBorderThickness', '=2')\n"
              "        p.setdefault('FocusedBorderColor', '=gPal.Focus')\n")

AP = [
    # A-1 : cadre de focus visible sur les 6 boutons d'écriture et de dialogue (AP-1)
    ('AP-A1a', T12, """f'="Rester sur " & {lieu}', Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', Visible=v)},""",
     """f'="Rester sur " & {lieu}', Fill='=gPal.AccentTexte', HoverFill='=gPal.Accent', PressedFill='=gPal.Accent', Visible=v, """
     + FOCUS_ACCENT + ")},", 1),
    ('AP-A1b', T12, """Fill='=gPal.AccentTexte', Visible='=locSel', DisplayMode='=If(IsEmpty(colSel), DisplayMode.Disabled, DisplayMode.Edit)')},""",
     """Fill='=gPal.AccentTexte', Visible='=locSel', DisplayMode='=If(IsEmpty(colSel), DisplayMode.Disabled, DisplayMode.Edit)', """
     + FOCUS_ACCENT + ")},", 1),
    ('AP-A1c', T12, """'=If(locConfirm, "Confirmer : écrire dans HEL-ISE, Heloise et le journal", "Relire et écrire")', Fill='=gPal.AccentTexte',""",
     """'=If(locConfirm, "Confirmer : écrire dans HEL-ISE, Heloise et le journal", "Relire et écrire")', Fill='=gPal.AccentTexte', """
     + FOCUS_ACCENT + ",", 1),
    ('AP-A1d', A13, """f'="Écrire " & {pl} & If(gRelire = "fiche", " dans HEL-ISE", " dans les influences externes")', Fill='=gPal.AccentTexte',""",
     """f'="Écrire " & {pl} & If(gRelire = "fiche", " dans HEL-ISE", " dans les influences externes")', Fill='=gPal.AccentTexte', """
     + FOCUS_ACCENT + ",", 1),
    # A-2 : cadre de focus sur les étiquettes et images cliquables qui sont des arrêts de tabulation (AP-3 = CODE-2)
    ('AP-A2a', MIHA, "    return C('Label@2.5.1', p)", BLOC_FOCUS + "    return C('Label@2.5.1', p)", 1),
    ('AP-A2b', MIHA, "    return C('Image@2.2.3', p)", BLOC_FOCUS + "    return C('Image@2.2.3', p)", 1),
    ('AP-A2c', T12, "OnSelect=charge_nav, TabIndex='=0')},", """OnSelect=charge_nav, TabIndex='=0', FocusedBorderColor='=ColorValue("#5FD0CA")')},""", 1),
    # A-6 : mesure de la lecture de l'index des services (lue par Trace : pas de « variable non utilisée »)
    ('AP-A6a', T23A, """'LocServicesCharger(): Void = {Set(gLocIdxEtat, "lecture"); Set(gLocIdxErreur, ""); '""",
     """'LocServicesCharger(): Void = {Set(gLocIdxEtat, "lecture"); Set(gLocIdxErreur, ""); Set(gLocIdxMs, {Lecture: 0, Calcul: 0, Lignes: 0, Le: Now()}); '""", 1),
    ('AP-A6b', T23A, """'If(IsBlank(gLocIdxErreur) && CountRows(colLocIdxSrc) >= ProjLimiteLignes, """,
     """'Set(gLocIdxMs, Patch(gLocIdxMs, {Lecture: DateDiff(gLocIdxMs.Le, Now(), TimeUnit.Milliseconds), Lignes: CountRows(colLocIdxSrc)})); """
     """If(IsBlank(gLocIdxErreur) && CountRows(colLocIdxSrc) >= ProjLimiteLignes, """, 1),
    ('AP-A6c', T23A, """'Clear(colLocIdxSrc); Set(gLocIdxEtat, If(IsBlank(gLocIdxErreur), "pret", "erreur"))};')""",
     """'Clear(colLocIdxSrc); Set(gLocIdxEtat, If(IsBlank(gLocIdxErreur), "pret", "erreur")); """
     """Set(gLocIdxMs, Patch(gLocIdxMs, {Calcul: DateDiff(gLocIdxMs.Le, Now(), TimeUnit.Milliseconds) - gLocIdxMs.Lecture})); """
     """Trace("MIHA Locaux : lecture de l\\'index des services", TraceSeverity.Information, """
     """{etat: gLocIdxEtat, lignes: gLocIdxMs.Lignes, msLecture: gLocIdxMs.Lecture, msCalcul: gLocIdxMs.Calcul})};')""", 1),
    # A-7 : onglet du tableau de bord dans sa propre variable gLtbVue (gLocNav garde son champ Vue, toujours "")
    ('AP-A7a', T23B, """return f'{VUES_OK} && gLoc.Vue = "{cle}"'""", """return f'{VUES_OK} && gLtbVue = "{cle}"'""", 1),
    ('AP-A7b', T23B, """Bloc: "", Vue: LtbVueDe("site", gLoc.Vue)}}));""", """Bloc: ""}})); Set(gLtbVue, LtbVueDe("site", gLtbVue));""", 1),
    ('AP-A7c', T23B, """Set(gLoc, Patch(gLoc, {Site: "", Bloc: "", Vue: LtbVueDe("groupe", gLoc.Vue)}));""",
     """Set(gLoc, Patch(gLoc, {Site: "", Bloc: ""})); Set(gLtbVue, LtbVueDe("groupe", gLtbVue));""", 1),
    ('AP-A7d', T23B, """If(gLoc.Vue = "services" && gLocIdxEtat""", """If(gLtbVue = "services" && gLocIdxEtat""", 1),
    ('AP-A7e', T23B, """Bloc: {b}, Vue: LtbVueDe("bloc", gLoc.Vue)}}));""", """Bloc: {b}}})); Set(gLtbVue, LtbVueDe("bloc", gLtbVue));""", 1),
    ('AP-A7f', T23B, """sel = 'gLoc.Vue = ThisItem.Cle'""", """sel = 'gLtbVue = ThisItem.Cle'""", 1),
    ('AP-A7g', T23B, """'=Set(gLoc, Patch(gLoc, {Vue: ThisItem.Cle})); """, """'=Set(gLtbVue, ThisItem.Cle); """, 1),
    ('AP-A7h', T23B, """Set(gLoc, Patch(gLoc, {{Bloc: "", Vue: LtbVueDe("site", gLoc.Vue)}}))""",
     """Set(gLoc, Patch(gLoc, {{Bloc: ""}})); Set(gLtbVue, LtbVueDe("site", gLtbVue))""", 1),
    ('AP-A7i', T23B, """'=Set(gLoc, Patch(gLoc, {Vue: "changements"})); """, """'=Set(gLtbVue, "changements"); """, 1),
    ('AP-A7j', T23B, """Bloc: Coalesce(ThisItem.Bloc, ""), '""", """Bloc: Coalesce(ThisItem.Bloc, "")}})); '""", 1),
    ('AP-A7k', T23B, """f'Vue: If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")}})); '""",
     """f'Set(gLtbVue, If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")); '""", 1),
    ('AP-A7l', T23B, """Vue: LtbVueDe(LtbNiveau(), Coalesce(gLoc.Vue, ""))})'""",
     """Vue: ""}); Set(gLtbVue, LtbVueDe(LtbNiveau(), Coalesce(gLtbVue, "")))'""", 1),
    # A-7, essai mis à jour (l'onglet n'est plus dans gLocNav.Vue mais dans gLtbVue)
    ('AP-A7m', CT23B, """E.rt.glob['gLocNav']['Vue'] == 'lieux'""", """E.rt.glob['gLtbVue'] == 'lieux'""", 1),
    ('AP-A7n', CT23B, """P.rt.glob['gLocNav'] = {'Site': 'CHJ', 'Bloc': 'A', 'Vue': 'risques'}""",
     """P.rt.glob['gLocNav'] = {'Site': 'CHJ', 'Bloc': 'A', 'Vue': ''}; P.rt.glob['gLtbVue'] = 'risques'""", 1),
    ('AP-A7o', CT23B, """P.rt.glob['gLocNav'] == {'Site': 'CHJ', 'Bloc': 'A', 'Vue': 'risques'},""",
     """P.rt.glob['gLocNav'] == {'Site': 'CHJ', 'Bloc': 'A', 'Vue': ''} and P.rt.glob['gLtbVue'] == 'risques',""", 1),
    ('AP-A7p', CT23B, """S.rt.glob['gLocNav']['Vue'] == 'changements'""", """S.rt.glob['gLtbVue'] == 'changements'""", 1),
]

MORTES = [
    # formule nommée EtageNorme : définie, jamais appelée dans l'appli produite (la recherche txtAller de tools/miha.py qui
    # l'employait est remplacée en aval) ; type TLocDefauts : jamais employé (TLocDefaut, au singulier, reste).
    ('MORT-1', MIHA, """    L.append('EtageNorme(e: Text): Text = With({t: Upper(Trim(e))}, If(IsMatch(t, "^[0-9]{2}B?$"), "N" & t, t));')\n""", '', 1),
    ('MORT-2', T23A, """    'TLocDefauts := Type([TLocDefaut]);',\n""", '', 1),
    # AP A-6 : gLocIdxMs est une globale de A : publiée dans GLOBAUX (rounds/T23/A/essai_t23a.py compare la liste)
    ('AP-A6d', T23A, """'gLocJourEtat', 'gLocJourErreur', 'gLocJourPartiel')""",
     """'gLocJourEtat', 'gLocJourErreur', 'gLocJourPartiel', 'gLocIdxMs')""", 1),
    # ... et dans le contrat (essai_t23a.py : tout nom de A figure dans CONTRAT.md)
    ('AP-A6e', 'rounds/T23/A/CONTRAT.md', '`gLocMs`, `gLocJourPartiel`,',
     "`gLocMs`, `gLocIdxMs` (T25 : durées et lignes de la lecture de l'index des services, lue par Trace), `gLocJourPartiel`,", 1),
]


def _charge(nom: str, chemin: Path):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _remplace(racine: Path, liste, compte: list[str], touches: set[Path]) -> None:
    textes: dict[Path, str] = {}
    for code, rel, avant, apres, n in liste:
        p = racine / rel
        t = textes.get(p) or p.read_text(encoding='utf-8')
        c = t.count(avant)
        assert c == n, f'{code} {rel} : {c} occurrence(s) au lieu de {n} : {avant[:90]!r}'
        textes[p] = t.replace(avant, apres)
        compte.append(f'{code:8} {rel} : {n} remplacement(s)')
    for p, t in textes.items():
        p.write_text(t, encoding='utf-8')
        touches.add(p)


def applique(racine: Path) -> list[str]:
    racine = Path(racine).resolve()
    if str(racine) in REELS or str(racine).startswith(REELS):
        raise SystemExit('refus : correctifs seulement sur une copie')
    compte: list[str] = []
    touches: set[Path] = set()
    avant_sp_pa = {p: p.read_text(encoding='utf-8') for p in racine.rglob('*.py')
                   if '/rounds/T25/' not in str(p) and '/v1' not in str(p)}
    # 1. SP puis PA (pa_correctifs applique SP d'abord)
    pa = _charge('pa_correctifs_t25', T25 / 'PA/pa_correctifs.py')
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        pa.appliquer(str(racine), True)
    compte += ['SP/PA    ' + x for x in sortie.getvalue().splitlines()]
    touches |= {p for p, t in avant_sp_pa.items() if p.read_text(encoding='utf-8') != t}
    # 2. CODE, sans doublons
    ca = _charge('correctifs_A_t25', ICI / 'correctifs_A.py')
    _remplace(racine, [r for r in ca.REMPLACEMENTS if r[0] in GARDES_CODE], compte, touches)
    p = racine / 'tools/t23_phase1.py'
    t = p.read_text(encoding='utf-8')
    assert 'rail_384' not in t
    p.write_text(t + ca.RAIL_384, encoding='utf-8')
    touches.add(p)
    compte.append('A4       tools/t23_phase1.py : rail_384() ajouté en fin de script')
    # 3. AP, puis 4. formules nommées mortes
    _remplace(racine, AP + MORTES, compte, touches)
    # 5. chemins absolus du dépôt réel insérés par un correctif -> la copie
    for p in sorted(touches):
        t = p.read_text(encoding='utf-8')
        n = sum(t.count(r) for r in REELS)
        if n:
            for r in REELS:
                t = t.replace(r, str(racine))
            p.write_text(t, encoding='utf-8')
            compte.append(f'chemins {p.relative_to(racine)} : {n} chemin(s) absolu(s) ramené(s) à la copie')
    compte.append(f'{len(touches)} fichiers modifiés')
    return compte


if __name__ == '__main__':
    for ligne in applique(Path(sys.argv[1])):
        print(ligne)
