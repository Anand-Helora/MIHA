"""MIHA, module Environnement, page 6 : propositions du terrain (Scr_EnvProps, préfixe evr_).
Lecture seule sur Melina-Propositions (29 lignes de test : 12 en attente, 8 acceptées, 6 refusées, 3 annulées).
Colonnes montrées : CapturedOn, BUCode (BUID pour la fiche), PropKind, WasteCode, OldLocalCode → LocalCode, Reason, RefusalReason,
SuggestedLocalCode, PropStatus. Jamais montrées : DecidedByName, DecidedByEmail (nom de personne), PropComment (texte libre),
ClientKey. Les décisions se prennent dans Melina ; MIHA ne propose ni n'accepte rien.
Entrée : gEnvPropFiltre (« En attente », « Acceptée », « Refusée », « Annulée », « tout ») ; vide = « En attente ».
Usage : importé par rounds/T25/CODE/t25_assemble.py."""
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import env_fiches as F  # noqa: E402
from env_tdb import B23, lbl, rect, bouton, txt, PRET, MELINA, LIRE, TEST  # noqa: E402

P = 'evr'
STATUTS = [('En attente', 'En attente'), ('Acceptée', 'Acceptées'), ('Refusée', 'Refusées'), ('Annulée', 'Annulées'), ('tout', 'Toutes')]
NATURES = ['Point de dépôt', 'Déplacement', 'Non concerné', 'Anomalie local/QR', 'Anomalie BU']
FILTRE = 'If(gEnvPropFiltre = "tout", colEnvProp, Filter(colEnvProp, PropStatus.Value = gEnvPropFiltre))'
LISTE = f'SortByColumns({FILTRE}, "CapturedOn", If(gEnvPropFiltre = "En attente", SortOrder.Ascending, SortOrder.Descending))'
PREP = f'If(gEnvEtat <> "pret", {LIRE}); If(IsBlank(gEnvPropFiltre), Set(gEnvPropFiltre, "En attente"))'


def props():
    V = f'={PRET}'
    tete = [
        {f'{P}_lblTitre': lbl('="Environnement · propositions du terrain"', 72, 92, 760, 34, 18, '=gPal.Encre', '=FontWeight.Semibold',
                              Role='=TextRole.Heading1', Wrap='=false')},
        {f'{P}_lblSous': txt('="Propositions saisies dans Melina par le terrain, en lecture seule. Les décisions se prennent dans Melina ; '
                             'aucun nom de personne n\'est affiché."', 72, 124, 1000, 20, 10, '=gPal.Encre2')},
    ]
    filt = []
    for i, (cle, titre) in enumerate(STATUTS):
        n = 'CountRows(colEnvProp)' if cle == 'tout' else f'CountRows(Filter(colEnvProp, PropStatus.Value = "{cle}"))'
        on = f'gEnvPropFiltre = "{cle}"'
        filt.append({f'{P}_lblF{i}': lbl(f'="{titre} (" & {n} & ")"', 72 + i * 150, 148, 142, 26, 10, f'=If({on}, gPal.Encre, gPal.Encre2)',
                                         f'=If({on}, FontWeight.Semibold, FontWeight.Normal)', Align='=Align.Center', PaddingRight='=0',
                                         Fill=f'=If({on}, gPal.Selection, gPal.Transparent)', BorderColor=f'=If({on}, gPal.AccentTexte, gPal.Trait)',
                                         BorderThickness='=1', HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', TabIndex='=0',
                                         OnSelect=f'=Set(gEnvPropFiltre, "{cle}")', Visible=V)})
    # tableau
    x, y, w, h = 72, 184, 900, 494
    cols = [('Saisie', 0, 54), ('BU (fiche)', 60, 104), ('Nature', 170, 118), ('Déchet', 294, 150), ('Local', 450, 118),
            ('Motif ou décision', 574, 204), ('Statut', 786, 66)]
    hd = [{f'{P}_lblH{i}': txt(f'="{t}"', x + 16 + xx, y + 42, ww, 18, 9, '=gPal.Encre2', Visible=V)} for i, (t, xx, ww) in enumerate(cols)]
    motif = ('Trim(If(ThisItem.PropStatus.Value <> "En attente" && !IsBlank(ThisItem.DecidedOn), "Décision du " & '
             'Text(ThisItem.DecidedOn, "dd/mm/yyyy") & If(IsBlank(ThisItem.Reason) && IsBlank(ThisItem.RefusalReason), "", " · "), "") & '
             'Coalesce(ThisItem.Reason, "") & If(IsBlank(ThisItem.RefusalReason), "", If(IsBlank(ThisItem.Reason), "", " · ") & "Refus : " & '
             'ThisItem.RefusalReason) & If(IsBlank(ThisItem.SuggestedLocalCode), "", " · local proposé : " & ThisItem.SuggestedLocalCode))')
    att = 'ThisItem.PropStatus.Value = "En attente"'
    tpl = [
        {f'{P}_lblLDate': lbl('=Text(ThisItem.CapturedOn, "dd/mm")', 0, 0, 54, 52, 10, '=gPal.Encre2', Wrap='=false')},
        {f'{P}_lblLBu': lbl('=ThisItem.BUCode', 60, 0, 104, 52, 10, '=gPal.AccentTexte', '=FontWeight.Semibold', Wrap='=false', Underline='=true',
                            OnSelect='=Set(gEnvSel, ThisItem.BUID); Navigate(Scr_EnvFicheBU, ScreenTransition.None)', TabIndex='=0',
                            HoverFill='=gPal.Survol', PressedFill='=gPal.Actif', Tooltip='="Fiche de la BU " & ThisItem.BUCode')},
        {f'{P}_lblLNat': lbl('=ThisItem.PropKind.Value', 170, 0, 118, 52, 9, '=gPal.Encre', Wrap='=true')},
        {f'{P}_lblLDec': lbl('=If(IsBlank(ThisItem.WasteCode), "—", Coalesce(LookUp(colEnvType, \'Code du déchet\' = ThisItem.WasteCode).Title, ThisItem.WasteCode))',
                             294, 0, 150, 52, 9, '=gPal.Encre', Wrap='=true',
                             Tooltip='=If(IsBlank(ThisItem.WasteCode), "Aucun code de déchet", "Code Melina « " & ThisItem.WasteCode & " »")')},
        {f'{P}_lblLLoc': lbl('=If(IsBlank(ThisItem.OldLocalCode), "", ThisItem.OldLocalCode & " → ") & Coalesce(ThisItem.LocalCode, "—")',
                             450, 0, 118, 52, 9, '=gPal.Encre', Wrap='=true')},
        {f'{P}_lblLMotif': lbl(f'=Coalesce({motif}, "—")', 574, 0, 204, 52, 8, '=gPal.Encre2', Wrap='=true', VerticalAlign='=VerticalAlign.Middle',
                               PaddingTop='=2', PaddingBottom='=2', Tooltip=f'={motif}')},
        {f'{P}_lblLStat': lbl('=If(' + att + ', "en attente", Lower(ThisItem.PropStatus.Value))', 786, 16, 66, 20, 8,
                              f'=If({att}, RGBA(26, 18, 6, 1), gPal.Encre2)', '=FontWeight.Semibold', Align='=Align.Center', PaddingRight='=0', PaddingLeft='=0',
                              Fill=f'=If({att}, gPal.Chaud, gPal.Transparent)', BorderColor='=gPal.TraitFort', BorderThickness=f'=If({att}, 0, 1)')},
    ]
    titre = 'If(gEnvPropFiltre = "tout", "Toutes les propositions", gEnvPropFiltre = "En attente", "Propositions en attente", "Propositions " & Lower(gEnvPropFiltre) & "s")'
    table = F.section(P, 'Tab', x, y, w, h, f'={titre} & " · " & CountRows({FILTRE}) & If(gEnvPropFiltre = "En attente", " · la plus ancienne en tête", " · la plus récente en tête")', V) + hd + [
        B23.gal(f'{P}_galProps', f'={LISTE}', x + 16, y + 62, w - 32, h - 74, 54, tpl, AccessibleLabel='="Propositions du terrain"', Visible=V),
        {f'{P}_lblVide': txt('="Aucune proposition pour ce filtre."', x + 16, y + 66, 400, 24, 10, '=gPal.Encre2', Visible=f'={PRET} && IsEmpty({FILTRE})')},
    ]
    # volet
    x, y, w, h = 984, 184, 366, 494
    natures = ('Concat(Filter(ForAll(Table(' + ', '.join('{K: "%s"}' % n for n in NATURES) + ') As k, {K: k.K, N: CountRows(Filter(colEnvProp As p, '
               'p.PropStatus.Value = "En attente" && p.PropKind.Value = k.K))}), N > 0), K & " : " & N, Char(10))')
    volet = F.section(P, 'Vol', x, y, w, h, '="En attente"', V) + [
        {f'{P}_lblVolN': txt('=gEnv.NbAtt & " sur " & gEnv.NbProp & If(gEnv.NbProp > 1, " propositions", " proposition")', x + 16, y + 40, w - 32, 26, 14, '=gPal.Encre', '=FontWeight.Semibold',
                             Visible=V)},
        {f'{P}_lblVolAge': txt('=If(gEnv.NbAtt = 0, "aucune en attente", If(Text(gEnv.AttMin, "dd/mm") = Text(gEnv.AttMax, "dd/mm"), "saisies le " & Text(gEnv.AttMin, "dd/mm"), '
                               '"saisies du " & Text(gEnv.AttMin, "dd/mm") & " au " & Text(gEnv.AttMax, "dd/mm")) & '
                               'With({j: DateDiff(gEnv.AttMin, Now(), TimeUnit.Days)}, If(j <= 0, " · la plus ancienne date d\'aujourd\'hui", j = 1, " · la plus ancienne attend depuis hier", '
                               '" · la plus ancienne attend depuis " & j & " jours")))', x + 16, y + 68, w - 32, 40, 9,
                               '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=V)},
        {f'{P}_lblVolNatT': txt('="Par nature"', x + 16, y + 114, w - 32, 20, 10, '=gPal.Encre', '=FontWeight.Semibold', Visible=V)},
        {f'{P}_lblVolNat': txt(f'={natures}', x + 16, y + 136, w - 32, 100, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', Visible=V)},
        {f'{P}_lblVolBuT': txt('="Par BU"', x + 16, y + 242, w - 32, 20, 10, '=gPal.Encre', '=FontWeight.Semibold', Visible=V)},
        {f'{P}_lblVolBu': txt('=Concat(Sort(Distinct(Filter(colEnvProp, PropStatus.Value = "En attente"), BUCode), Value) As b, b.Value & " : " & '
                              'CountRows(Filter(colEnvProp, PropStatus.Value = "En attente" && BUCode = b.Value)), Char(10))',
                              x + 16, y + 264, w - 32, 110, 10, '=gPal.Encre', VerticalAlign='=VerticalAlign.Top', Visible=V)},
        {f'{P}_lblVolNote': txt('="Les décisions (accepter, refuser) se prennent dans Melina, pas dans MIHA, qui n\'indique pas qui décide."',
                                x + 16, y + 380, w - 32, 36, 9, '=gPal.Encre2', VerticalAlign='=VerticalAlign.Top', Visible=V)},
    ]
    volet += F.lien(P, 'Melina', x + 10, y + h - 80, w - 20, '="Ouvrir Melina"', f'=Launch("{MELINA}", {{}}, LaunchTarget.New)',
                    '="Ouvrir l\'accueil de Melina dans un nouvel onglet"', V)
    volet += F.lien(P, 'Tdb', x + 10, y + h - 44, w - 20, '="Retour à l\'écran précédent"', '=Back(ScreenTransition.None)',
                    '="Retour à l\'écran d\'où cet écran a été ouvert"', V)
    pied = [{f'{P}_lblPied': txt(f'="Source : Melina-Propositions" & If({TEST}, " (données de test)", "") & ". Colonnes non affichées : nom et courriel du décideur, commentaire libre. '
                                 'MIHA n\'écrit rien dans Melina."', 72, 690, 1278, 20, 9, '=gPal.Encre2', Visible=V)}]
    fil = F.FIL0 + [('"Propositions du terrain"', None)]
    return F.ecran('Scr_EnvProps', P, tete + filt + table + volet + pied, fil, PREP)


ECRANS = {'Scr_EnvProps': props}

if __name__ == '__main__':
    import yaml
    from env_tdb import bloc
    OUT = os.path.join(ICI, 'sortie')
    for nom, f in ECRANS.items():
        y = bloc(f())
        yaml.safe_load(y)
        open(os.path.join(OUT, f'{nom}.yaml'), 'w').write(y)
        print(nom, y.count('Control:'), 'contrôles')
