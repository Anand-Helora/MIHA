"""T23, équipe C : BOUCHON de l'écran de B (Scr_LocauxTB, préfixe ltb_), pour éprouver la chaîne d'intégration tant que
rounds/T23/B/t23_b.py n'est pas livré. Ce n'est PAS l'écran de B : quelques contrôles seulement (titre, état de la
lecture et fraîcheur, totaux du groupe, sites, blocs d'un site vers la coupe, Relire, voile de chargement), sur les noms
du contrat de A (rounds/T23/A/CONTRAT.md v1) et du bouchon A (gLocNav au lieu de gLoc). Point d'entrée : la case
« Tableau de bord » de Scr_Pole devient cliquable. Pas d'entrée dans le rail (laissée à B).

Expose comme l'écran de B : nouveaux() -> [(nom, yaml)] ; ecran(nom, yaml) -> yaml ; AU_PREMIER_PLAN."""
import re
import sys

sys.dont_write_bytecode = True
for _p in ('/home/claude/norah/tools', '/home/claude/norah/rounds/T13/C'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import contextlib  # noqa: E402
import io  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    import miha  # noqa: E402
from miha import C, lbl, img, rect, bouton  # noqa: E402
from build import emit_ctrl  # noqa: E402
import chargement as CH  # noqa: E402

P = 'ltb'
AU_PREMIER_PLAN = {}
ETAT_OK = 'gLocEtat = "pret" && LocCalcEtat() <> "jamais"'


def _voile(nom, ecran):
    """Voile de chargement de T13 C avec le préfixe de l'écran, comme T20._voile : une fois la chaîne v10 chargée,
    miha.emit_screen ajoute sinon un voile nommé d'après nom[4:7] (« loc_imgCharge », déjà pris par Scr_Local)."""
    CH.SANS.add(nom)
    CH._parcours(ecran['Children'], 'Chargement', [0])
    ecran['Children'] += CH.voile(P)
    return ecran


def _galerie(nom, items, x, y, w, h, enfants, label):
    return {f'{P}_{nom}': C('Gallery@2.15.0', {'Items': items, 'X': f'={x}', 'Y': f'={y}', 'Width': f'={w}', 'Height': f'={h}',
                                               'TemplateSize': '=44', 'TemplatePadding': '=0', 'ShowScrollbar': '=true',
                                               'Fill': '=gPal.Transparent', 'BorderThickness': '=0', 'AccessibleLabel': label},
                                    enfants, 'Vertical')}


def scr_locaux_tb():
    sites = _galerie('galSites', f'=With({{ok: {ETAT_OK}}}, Sort(Filter(colLocSite, ok && N > 0), N, SortOrder.Descending))',
                     88, 220, 420, 440, [
                         {f'{P}_lblSite': lbl('=ThisItem.Site', 12, 0, 200, 44, 12)},
                         {f'{P}_lblSiteN': lbl('=LocNb(ThisItem.N) & " locaux"', 220, 0, 188, 44, 11, '=gPal.Encre2', Align='=Align.Right')},
                         {f'{P}_btnSite': bouton(0, 0, 'Parent.TemplateWidth', 44,
                                                 '=UpdateContext({locSite: ThisItem.Site, locPole: ThisItem.Pole})',
                                                 '=ThisItem.Site & ", " & LocNb(ThisItem.N) & " locaux existants, voir ses blocs"')}],
                     '="Sites, du plus grand au plus petit"')
    blocs = _galerie('galBlocs', '=Sort(Filter(colLocBloc, Pole = locPole && Site = locSite && N > 0), Bloc)', 560, 220, 420, 440, [
        {f'{P}_lblBloc': lbl('="Bloc " & ThisItem.Bloc', 12, 0, 200, 44, 12)},
        {f'{P}_lblBlocN': lbl('=LocNb(ThisItem.N) & " locaux"', 220, 0, 188, 44, 11, '=gPal.Encre2', Align='=Align.Right')},
        {f'{P}_btnBloc': bouton(0, 0, 'Parent.TemplateWidth', 44,
                                '=Set(gNav, Patch(gNav, {Metier: "locaux", Pole: ThisItem.Pole, Site: ThisItem.Site, SiteId: ThisItem.SiteId, '
                                'Bloc: ThisItem.Bloc, Etage: "", Local: ""})); Navigate(Scr_Coupe, ScreenTransition.None)',
                                '="Bloc " & ThisItem.Bloc & ", ouvrir la coupe"')}], '="Blocs du site choisi"')
    ch = [
        {f'{P}_lblTitre': lbl('="Tableau de bord des locaux"', 88, 68, 700, 36, 20, weight='=FontWeight.Semibold', Role='=TextRole.Heading1')},
        {f'{P}_lblStatut': lbl('=LocStatut()', 88, 108, 1000, 44, 11,
                               f'=If(gLocEtat = "erreur" || (gLocEtat = "pret" && LocCalcEtat() <> "ok"), gPal.Alerte, gPal.Encre2)',
                               Live='=Live.Polite', Wrap='=true', VerticalAlign='=VerticalAlign.Top')},
        {f'{P}_lblTotal': lbl(f'=If({ETAT_OK}, LocNb(gLocGroupe.N) & " locaux existants · " & LocNb(gLocGroupe.NSurf) & " / " & '
                              'LocNb(gLocGroupe.N) & " avec surface · " & LocNb(gLocGroupe.RF) & " avec un degré RF", '
                              'gLocEtat = "lecture", "…", "non calculé")', 88, 160, 1000, 36, 14,
                              '=If(gLocEtat = "lecture", gPal.Encre2, gPal.Encre)')},
        sites, blocs,
        {f'{P}_lblRelire': lbl('="Relire"', 1110, 68, 120, 40, 11, '=gPal.AccentTexte', Align='=Align.Center')},
        {f'{P}_btnRelire': bouton(1110, 68, 120, 40, '=LocCharger()', '="Relire les totaux des Business Units"',
                                  DisplayMode='=If(gLocEtat = "lecture", DisplayMode.Disabled, DisplayMode.Edit)')},
        {f'{P}_lblRetour': lbl('="Choix du pôle"', 1240, 68, 110, 40, 11, '=gPal.AccentTexte', Align='=Align.Center')},
        {f'{P}_btnRetour': bouton(1240, 68, 110, 40, '=Navigate(Scr_Pole, ScreenTransition.None)', '="Revenir au choix du pôle"')},
    ]
    vis = ('=If(IsBlank(gPal.Fond), Set(gSombre, true); Set(gPal, PalSombre); Set(gAnim, true); If(IsBlank(gNav.Metier), '
           'Set(gNav, NavVide()))); Set(gRail, false); UpdateContext({locSite: "", locPole: ""}); '
           # relecture si la dernière a plus de 10 min (règle T14) : 10 en attendant un nom publié par A (DEMANDES.md D-A4)
           'If(gLocEtat <> "pret" || DateDiff(gLocLu, Now(), TimeUnit.Minutes) >= 10, LocCharger())')
    return miha.emit_screen('Scr_LocauxTB', _voile('Scr_LocauxTB', {'Properties': {'Fill': '=gPal.Fond', 'OnVisible': vis}, 'Children': ch}))


def nouveaux():
    return [('Scr_LocauxTB', scr_locaux_tb())]


def _apres(y, nom, lignes):
    L = y.split('\n')
    i = next(k for k, l in enumerate(L) if l.strip() == f'- {nom}:')
    ind = len(L[i]) - len(L[i].lstrip())
    j = next((k for k in range(i + 1, len(L)) if L[k].strip() and len(L[k]) - len(L[k].lstrip()) <= ind), len(L))
    return '\n'.join(L[:j] + lignes + L[j:])


def ecran(nom, y):
    assert f'- {P}_' not in y, f'{nom} : préfixe {P}_ déjà utilisé'
    if nom != 'Scr_Pole':
        return y
    a, b = '="En préparation"', '="Locaux · tout le groupe"'
    assert y.count(a) == 1, 'Scr_Pole : « En préparation » introuvable'
    y = y.replace(a, b)
    a2 = '="Tableau de bord, en préparation"'
    assert y.count(a2) == 1
    y = y.replace(a2, '="Tableau de bord des locaux"')
    spec = bouton(1062, 680, 284, 64, '=Navigate(Scr_LocauxTB, ScreenTransition.None)', '="Ouvrir le tableau de bord des locaux, tout le groupe"')
    assert not re.search(r'\bpol_btnTdb\b', y)
    return _apres(y, 'pol_lblTdbPrep', emit_ctrl('pol_btnTdb', spec, 6))
