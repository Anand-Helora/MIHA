# -*- coding: utf-8 -*-
"""T25, rôle PA, tour 2 : correctifs de la LISTE A du rôle PA, en remplacements de texte EXACTS dans les générateurs.
Ils s'appliquent APRÈS ceux de SP (rounds/T25/SP/correctifs_source.py : SP-1 à SP-6, dont le correctif fusionné
SP-4/SP-5 = PA-1/PA-2/PA-3 de l'index) ; deux d'entre eux (PA-1u, PA-14) amendent le texte produit par SP-5.

Usage : python3 -B rounds/T25/PA/pa_correctifs.py <racine_d_une_COPIE_du_depot> [--sans-sp]
N'applique RIEN au dépôt réel (refuse /home/claude/miha et /home/claude/norah).
Chaque texte « avant » doit avoir exactement le nombre d'occurrences attendu, sinon arrêt."""
import importlib.util
import os
import sys

A13 = 'rounds/T13/A/a_t13.py'
B13 = 'rounds/T13/B/t13b.py'
T12 = 'tools/miha_t12.py'
T15 = 'rounds/T15/F/t15.py'
E15 = 'rounds/T15/F/essai.py'
O14 = 'rounds/T14/F/optim.py'
E14 = 'rounds/T14/F/essai.py'
T16 = 'rounds/T16/F/t16.py'
T21 = 'rounds/T21/F/t21_a.py'

R = [
    # ---------------------------------------------------------------- PA-1e : 24 avertissements de Scr_Etage (StartsWith avec la variable With k)
    ('PA-1e-a', T15,
     """Concurrent(' + lire_j('k') + ', ' + lire_d('k') + ')); '""",
     """Concurrent(' + lire_j('gEtageVu') + ', ' + lire_d('gEtageVu') + ')); '""", 1),
    ('PA-1e-b', T15,
     """If(gHistLire, {lire_j("k")}), If(gHistLire, {lire_d("k")})); '""",
     """If(gHistLire, {lire_j("gCleEtage")}), If(gHistLire, {lire_d("gCleEtage")})); '""", 1),
    ('PA-1e-c', E15,
     """fx.count("StartsWith(Title, k)), ID, SortOrder.Descending)); Set(gHistE1") == 2""",
     """fx.count("StartsWith(Title, gEtageVu)), ID, SortOrder.Descending)); Set(gHistE1") == 1 """
     """and fx.count("StartsWith(Title, gCleEtage)), ID, SortOrder.Descending)); Set(gHistE1") == 1""", 1),
    # ---------------------------------------------------------------- PA-1u : Utilisation, LookUp HEL-ISE par ID = champ de u (signalé) -> scalaire With
    ('PA-1u-a', T12,
     """"ForAll(colUtilApres As u, With({fr: LookUp('HEL-ISE', ID = u.ID)}, If(""",
     """"ForAll(colUtilApres As u, With({uid: u.ID}, With({fr: LookUp('HEL-ISE', ID = uid)}, If(""", 1),
    ('PA-1u-b', T12,
     """Note: If(!okD, "écrit, demande Heloise incomplète", !ix, "écrit, index non mis à jour", "écrit")})""",
     """Note: If(!okD, "écrit, demande Heloise incomplète", !ix, "écrit, index non mis à jour", "écrit")}))""", 1),
    # ---------------------------------------------------------------- PA-14 : renommage de la demande Heloise (M00xx) avalé
    ('PA-14a', T12,
     """"IfError(Patch('Heloise - Room Change Request', dem, {Item_ID: num}), false); \"""",
     """"UpdateContext({locRenOk: IfError(Patch('Heloise - Room Change Request', dem, {Item_ID: num}); true, false)}); \"""", 1),
    ('PA-14b', T12,
     """" Journal incomplet : « Réécrire le journal » sur la fiche du local.")""",
     """" Journal incomplet : « Réécrire le journal » sur la fiche du local.") """
     """& If(locRenOk, "", " Demande Heloise restée « MIHA » : à renommer " & num & ".")""", 1),
    # ---------------------------------------------------------------- PA-4 : lecture en échec affichée comme « aucun » ; projet du local précédent
    ('PA-4a', O14,
     """Set(gProjCle, gCleLocal), Set(gProjCle, \\"\\")), \"""",
     """Set(gProjCle, gCleLocal), Set(gProjet, Blank()); Set(gProjCle, \\"\\")), \"""", 1),
    ('PA-4b', E14,
     """l1.count('Set(gProjCle, gCleLocal), Set(gProjCle, ""))') == 3""",
     """l1.count('Set(gProjCle, gCleLocal), Set(gProjet, Blank()); Set(gProjCle, ""))') == 3""", 1),
    ('PA-4c', A13,
     """t_elem = ('If(IsEmpty(colElem), "Aucun élément dans HEL-Element", """,
     """t_elem = ('If(gElemCle <> gCleLocal && IsBlank(gCharge), "Éléments non lus : rouvrez le local", IsEmpty(colElem), "Aucun élément dans HEL-Element", """, 1),
    ('PA-4d', A13,
     """t_infl = f'If(!gInflLu, "Lecture du référentiel…", {INFL_RESUME})'""",
     """t_infl = f'If(!gInflLu, "Lecture du référentiel…", gInflCle <> gCleLocal && IsBlank(gCharge), "Influences non lues : rouvrez le local", {INFL_RESUME})'""", 1),
    # ---------------------------------------------------------------- PA-5 : local inexistant = fiche vide sans explication
    ('PA-5', A13,
     """lbl(f'=gNav.Local & " · " & Coalesce({LOCAL}.\\'Nom local\\', "sans nom")'""",
     """lbl(f'=gNav.Local & " · " & With({{l: {LOCAL}}}, If(IsBlank(l) && IsBlank(gCharge), "absent de HEL-ISE", Coalesce(l.\\'Nom local\\', "sans nom")))'""", 1),
    # ---------------------------------------------------------------- PA-6 : rail des 5 sous-écrans des Locaux : le métier choisi ne mène nulle part
    ('PA-6a', T12,
     """    fin = 'Set(gDlgMetier, ThisItem.Cle)' if dialogue else 'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle}))'""",
     """    # T25 PA-6 : mode 'coupe' pour les sous-écrans d'un local (site choisi, pas de dialogue) : on va à la coupe du site
    fin = ('Set(gDlgMetier, ThisItem.Cle)' if dialogue is True else
           'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None)' if dialogue == 'coupe' else
           'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle}))')""", 1),
    ('PA-6b', A13, """('"Influences externes"', None)]) + rail(P, 'true', False)""",
     """('"Influences externes"', None)]) + rail(P, 'true', 'coupe')""", 1),
    ('PA-6c', A13, """('"Relire"', None)]) + rail(P, 'true', False)""", """('"Relire"', None)]) + rail(P, 'true', 'coupe')""", 1),
    ('PA-6d', B13, """('"Éléments"', None)]) + T.rail(P, 'true', False)""", """('"Éléments"', None)]) + T.rail(P, 'true', 'coupe')""", 1),
    ('PA-6e', T16, """T.entete(P, _fil()) + T.rail(P, 'true', False)""", """T.entete(P, _fil()) + T.rail(P, 'true', 'coupe')""", 1),
    ('PA-6f', T12, """('"Changer l\\'utilisation"', None)]) + rail(P, 'true', False)""",
     """('"Changer l\\'utilisation"', None)]) + rail(P, 'true', 'coupe')""", 1),
    # ---------------------------------------------------------------- PA-7 : garde qui repart seule vers le choix du pôle
    ('PA-7', T12,
     """Set(gNav, Patch(gNav, {{Metier: "{k}"}})); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))')""",
     """Set(gNav, Patch(gNav, {{Metier: "{k}"}})); If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))')""", 1),
    # ---------------------------------------------------------------- PA-8 : leçon 12 (Ungroup d'un sous-tableau vide = ligne vide)
    ('PA-8a', B13, """        'Ungroup(Table('\n""", """        'Ungroup(Filter(Table('\n""", 1),
    ('PA-8b', B13, """        '), r))))')""", """        '), !IsEmpty(r)), r))))')""", 1),
    ('PA-8c', T16, """an_items = ('=Ungroup(Table({r: Table({k: "", L: "Toutes"})}, '""",
     """an_items = ('=Ungroup(Filter(Table({r: Table({k: "", L: "Toutes"})}, '""", 1),
    ('PA-8d', T16, """CountIf(colHist, An = a.Value)})}), r)')""", """CountIf(colHist, An = a.Value)})}), !IsEmpty(r)), r)')""", 1),
    # ---------------------------------------------------------------- PA-17 : « 0 locaux ont des éléments » quand la liste n'a pas été lue
    ('PA-17', B13,
     """f'CountRows(Distinct(colElCodes, Code)) & " locaux ont des éléments" & {sites_el} & "." & '""",
     """f'If(gElCodesLu, CountRows(Distinct(colElCodes, Code)) & " locaux ont des éléments" & {sites_el} & ".", '
                f'"Liste des locaux ayant des éléments non lue.") & '""", 1),
    # ---------------------------------------------------------------- PA-20 : variables de contexte de Scr_ProjMaj posées sur l'écran (leçon 6)
    ('PA-20', T21,
     """f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le}})',""",
     """f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le, '
                      f'locMajMode: Coalesce(locMajMode, "maj"), locMajRetour: locMajRetour, locMajProjet: locMajProjet}})',""", 1),
    # ---------------------------------------------------------------- CODE-8 (accord PA) : division par Total vide (galerie vide, leçon 13)
    ('CODE-8', T21,
     """'If(ThisItem.Total = 0, 0, RoundDown(36 * ThisItem.N / ThisItem.Total, 0))'""",
     """'RoundDown(36 * ThisItem.N / Max(ThisItem.Total, 1), 0)'""", 1),
    # ---------------------------------------------------------------- COORD-1 : panneau des influences coupé (titre et libellés longs)
    ('COORD-1a', A13,
     """VerticalAlign='=VerticalAlign.Top', Role='=TextRole.Heading2')},""",
     """VerticalAlign='=VerticalAlign.Top', Role='=TextRole.Heading2', AutoHeight='=true')},""", 1),
    ('COORD-1b', A13,
     """916, 202, 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},""",
     """916, f'Max(202, {P}_lblFeuilleT.Y + {P}_lblFeuilleT.Height + 2)', 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},""", 1),
    ('COORD-1c', A13,
     """'X': '=916', 'Y': '=228',""", """'X': '=916', 'Y': f'={P}_lblFeuilleS.Y + 26',""", 1),
    ('COORD-1d', A13,
     """'Width': '=418', 'Height': '=272', 'TemplateSize': '=34', 'TemplatePadding': '=0', 'ShowScrollbar': '=false',""",
     """'Width': '=418', 'Height': f'=500 - {P}_lblFeuilleS.Y - 26', 'TemplateSize': '=34', 'TemplatePadding': '=0', 'ShowScrollbar': '=true',""", 1),
    ('COORD-1e', A13, """}, val_tpl, 'Vertical')},""", """}, val_tpl, 'VariableHeight')},""", 1),
    ('COORD-1f', A13, """{f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', 34,""",
     """{f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', f'Max(34, {P}_lblVLib.Height)',""", 1),
    ('COORD-1g', A13, """gPal.HxAccentTexte, gPal.HxBouton)', 10, 7, 20, 20)},""",
     """gPal.HxAccentTexte, gPal.HxBouton)', 10, f'(Max(34, {P}_lblVLib.Height) - 20) / 2', 20, 20)},""", 1),
    ('COORD-1h', A13, """lbl('=ThisItem.CodeComplet', 38, 0, 46, 34, 11,""",
     """lbl('=ThisItem.CodeComplet', 38, 0, 46, f'Max(34, {P}_lblVLib.Height)', 11,""", 1),
    ('COORD-1i', A13,
     """lbl("=ThisItem.'LibelléCourt'", 86, 0, 216, 34, 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'")},""",
     """lbl("=ThisItem.'LibelléCourt'", 86, 'Max(0, (34 - Self.Height) / 2)', 216, 34, 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'", AutoHeight='=true')},""", 1),
    ('COORD-1j', A13, """, 304, 0, 112, 34, 10, '=gPal.Encre2', Align='=Align.Right')},""",
     """, 304, 0, 112, f'Max(34, {P}_lblVLib.Height)', 10, '=gPal.Encre2', Align='=Align.Right')},""", 1),
    # hauteur calculée : tools/miha.py _premier_plan ne remonte plus le bouton de ligne (ordonnées non numériques) ; on le met dernier
    # à la source, ce qui redonne l'ordre actuel de l'appli collée (inf_btnV dernier enfant de inf_galVal)
    ('COORD-1k', A13,
     """    ]\n    relire = ('Set(gMsg, ""); ClearCollect(colDiff""",
     """    ]\n    val_tpl = val_tpl[1:] + val_tpl[:1]  # T25 COORD-1 : bouton de ligne au premier plan (hauteur calculée)\n"""
     """    relire = ('Set(gMsg, ""); ClearCollect(colDiff""", 1),
]


def _sp():
    s = importlib.util.spec_from_file_location('sp_corr', '/home/claude/miha/rounds/T25/SP/correctifs_source.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.R


def appliquer(racine, avec_sp=True):
    reel = os.path.realpath(racine)
    if reel in (os.path.realpath('/home/claude/miha'), os.path.realpath('/home/claude/norah')):
        sys.exit("refus : ce script ne modifie qu'une COPIE du dépôt")
    liste = (_sp() if avec_sp else []) + R
    textes = {}
    for ident, rel, avant, apres, n in liste:
        p = os.path.join(racine, rel)
        t = textes.get(p) or open(p, encoding='utf-8').read()
        c = t.count(avant)
        assert c == n, f'{ident} : {c} occurrence(s) au lieu de {n} dans {rel}'
        textes[p] = t.replace(avant, apres)
        print(f'{ident:9} {rel} : {n} remplacement(s)')
    for p, t in textes.items():
        open(p, 'w', encoding='utf-8').write(t)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    appliquer(sys.argv[1], '--sans-sp' not in sys.argv)
