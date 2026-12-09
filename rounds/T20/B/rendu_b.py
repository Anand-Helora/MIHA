"""MIHA, T20, table B : maquettes PNG rendues depuis le YAML généré (pas redessinées à la main).

Chaque écran est relu dans le YAML produit par essai_b.genere() ; ses formules sont exécutées par pfx.py (palettes, icônes, textes,
visibilités, galeries) avec un état donné (thème, droits, données de donnees_b.py), puis posé en HTML (positions, tailles, couleurs
du YAML) et photographié par Chromium (Playwright). Police : Inter à la place de Segoe UI (absente ici), un peu plus large :
un texte qui tient ici tient dans Studio. Usage : python3 -B rounds/T20/B/rendu_b.py  (écrit les PNG dans rounds/T20/B/)."""
import contextlib
import html
import io
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
with contextlib.redirect_stdout(io.StringIO()):
    import essai_b as E  # noqa: E402
import pfx  # noqa: E402
import donnees_b as D  # noqa: E402

W, H = 1366, 768
POIDS = {'FontWeight.Semibold': 600, 'FontWeight.Bold': 700, 'FontWeight.Normal': 400, 'FontWeight.Lighter': 300}


def css_col(v):
    if v is None:
        return 'transparent'
    return str(v)


class Rendu:
    def __init__(s, rt):
        s.rt = rt

    def p(s, c, prop, item, defaut=None):
        if prop not in c.props:
            return defaut
        return s.rt.prop(c, prop, item)

    def n(s, c, prop, item, defaut=0):
        v = s.p(c, prop, item, None)
        return defaut if v is None else float(v)

    def ctl(s, c, item, out):
        if c.type.startswith('Timer@'):
            return
        if 'Visible' in c.props and not pfx.vrai(s.p(c, 'Visible', item)):
            return
        x, y, w, h = (s.n(c, k, item) for k in ('X', 'Y', 'Width', 'Height'))
        base = f'position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{max(w, 0):.1f}px;height:{max(h, 0):.1f}px;box-sizing:border-box;'
        bt = s.n(c, 'BorderThickness', item, 0)
        bord = f'border:{bt}px {"dashed" if "Dashed" in str(s.p(c, "BorderStyle", item, "")) else "solid"} {css_col(s.p(c, "BorderColor", item))};' if bt else ''
        fond = f'background:{css_col(s.p(c, "Fill", item))};' if 'Fill' in c.props else ''
        t = c.type
        if t.startswith('Rectangle@') or t.startswith('Circle@'):
            rayon = 'border-radius:50%;' if t.startswith('Circle@') else ''
            out.append(f'<div style="{base}{fond}{bord}{rayon}"></div>')
        elif t.startswith('Label@'):
            out.append(s.label(c, item, base, fond, bord))
        elif t.startswith('Image@'):
            src = pfx.texte(s.p(c, 'Image', item, ''))
            pad = ''.join(f'padding-{k.lower()}:{s.n(c, "Padding" + k, item)}px;' for k in ('Top', 'Bottom', 'Left', 'Right'))
            fit = 'fill' if 'Fill' in str(s.p(c, 'ImagePosition', item, '')) and 'Fit' not in str(s.p(c, 'ImagePosition', item, '')) else 'contain'
            out.append(f'<div style="{base}{fond}{bord}{pad}"><img src="{html.escape(src, quote=True)}" '
                       f'style="width:100%;height:100%;object-fit:{fit};display:block"></div>')
        elif t.startswith('Classic/TextInput@'):
            txt = pfx.texte(s.rt.prop(c, 'Text', item))
            indice = not txt
            if indice:
                txt = pfx.texte(s.p(c, 'HintText', item, ''))
            col = css_col(s.p(c, 'Color', item))
            al = {'Align.Right': 'right', 'Align.Center': 'center'}.get(str(s.p(c, 'Align', item, '')), 'left')
            pl, pr = s.n(c, 'PaddingLeft', item, 5), s.n(c, 'PaddingRight', item, 5)
            taille = s.n(c, 'Size', item, 11) * 4 / 3
            out.append(f'<div style="{base}{fond}{bord}display:flex;align-items:center;padding:0 {pr}px 0 {pl}px;font-size:{taille:.2f}px;'
                       f'color:{col};{"opacity:.6;" if indice else ""}text-align:{al}"><span style="width:100%;white-space:nowrap;overflow:hidden">'
                       f'{html.escape(txt)}</span></div>')
        elif c.galerie:
            out.append(f'<div style="{base}{fond}{bord}overflow:hidden">')
            pas = s.n(c, 'TemplateSize', item, 40) + s.n(c, 'TemplatePadding', item, 0)
            horiz = c.variant == 'Horizontal'
            for i, it in enumerate(s.rt.items(c, item)):
                dx, dy = (i * pas, 0) if horiz else (0, i * pas)
                out.append(f'<div style="position:absolute;left:{dx}px;top:{dy}px;width:{pas if horiz else w}px;height:{h if horiz else pas}px">')
                for e in c.enfants:
                    s.ctl(e, it, out)
                out.append('</div>')
            out.append('</div>')
        else:
            raise ValueError(f'type non rendu : {t} ({c.nom})')

    def label(s, c, item, base, fond, bord):
        txt = pfx.texte(s.p(c, 'Text', item, ''))
        taille = s.n(c, 'Size', item, 13) * 4 / 3
        wrap = pfx.vrai(s.p(c, 'Wrap', item, True))
        pad = {k: s.n(c, 'Padding' + k, item, 5) for k in ('Top', 'Bottom', 'Left', 'Right')}
        va = {'VerticalAlign.Top': 'flex-start', 'VerticalAlign.Bottom': 'flex-end'}.get(str(s.p(c, 'VerticalAlign', item, '')), 'center')
        al = {'Align.Right': 'right', 'Align.Center': 'center', 'Align.Justify': 'justify'}.get(str(s.p(c, 'Align', item, '')), 'left')
        poids = POIDS.get(str(s.p(c, 'FontWeight', item, 'FontWeight.Normal')), 400)
        deco = []
        if pfx.vrai(s.p(c, 'Underline', item, False)):
            deco.append('underline')
        if pfx.vrai(s.p(c, 'Strikethrough', item, False)):
            deco.append('line-through')
        it = 'font-style:italic;' if pfx.vrai(s.p(c, 'Italic', item, False)) else ''
        blanc = 'pre-line' if wrap else 'pre'
        if not wrap:
            txt = txt.replace('\n', ' ')
        return (f'<div style="{base}{fond}{bord}display:flex;align-items:{va};padding:{pad["Top"]}px {pad["Right"]}px {pad["Bottom"]}px {pad["Left"]}px;'
                f'overflow:hidden;color:{css_col(s.p(c, "Color", item))};font-size:{taille:.2f}px;font-weight:{poids};{it}'
                f'text-decoration:{" ".join(deco) or "none"};line-height:1.25">'
                f'<span style="display:block;width:100%;text-align:{al};white-space:{blanc};overflow:hidden;text-overflow:ellipsis">'
                f'{html.escape(txt)}</span></div>')

    def page(s, ecran):
        e = s.rt.ecrans[ecran]
        out = []
        for c in e.enfants:
            s.ctl(c, None, out)
        fond = css_col(s.rt.prop(e, 'Fill')) if 'Fill' in e.props else '#000'
        return ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;width:1366px;height:768px;position:relative;'
                f'overflow:hidden;background:{fond};font-family:Inter,"Segoe UI",sans-serif}}</style></head><body>' + ''.join(out) + '</body></html>')


# ====================================================================== états
def runtime(en, ecr, sombre=True, droit=True, lignes=None, panne=None, **glob):
    liste = pfx.Liste('MIHA - Paramètres', D.lignes() if lignes is None else lignes)
    liste.panne_lecture = panne
    rt = pfx.Runtime(en, [ecr[n] for n in ('Scr_Projets', 'Scr_ProjParam', 'Scr_Garde')], [liste], droit=droit)
    rt.glob.update({'gSombre': sombre, 'gPal': rt.nommee('PalSombre' if sombre else 'PalClair'), 'gAnim': True, 'gRail': False, 'gMsg': '',
                    'gCharge': '', 'gNav': rt.formule('NavVide()'), 'gDlgMetier': None, 'gRech': None})
    rt.cols['colRech'] = []
    rt.glob.update(glob)
    return rt, liste


def ouvre(rt, ecran):
    e = rt.ecrans[ecran]
    rt.eval(pfx.analyse(e.props['OnVisible'][1:]), pfx.Ctx(rt, comport=True))


def ligne(rt, cle):
    g = rt.ctls['prm_galReglages']
    (it,) = [r for r in rt.items(g) if r['Cle'] == cle]
    return it


def clic(rt, nom, item=None):
    rt.execute(rt.ctls[nom], 'OnSelect', item)


ETATS = []


def etat(fichier, ecran, **kw):
    def deco(f):
        ETATS.append((fichier, ecran, kw, f))
        return f
    return deco


@etat('maquette_1_projets_accueil_sombre.png', 'Scr_Projets')
def _e1(rt, liste):
    ouvre(rt, 'Scr_Projets')


@etat('maquette_2_projets_accueil_clair_rail_ouvert.png', 'Scr_Projets', sombre=False)
def _e2(rt, liste):
    ouvre(rt, 'Scr_Projets')
    rt.glob['gRail'] = True


@etat('maquette_3_parametres_points_attention_admin_sombre.png', 'Scr_ProjParam')
def _e3(rt, liste):
    ouvre(rt, 'Scr_ProjParam')


@etat('maquette_4_parametres_saisie_seuil_sombre.png', 'Scr_ProjParam')
def _e4(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    it = ligne(rt, 'Projets.SeuilEstimation')
    clic(rt, 'prm_btnModifier', it)
    rt.saisies[('prm_txtValeur', it['Id'])] = '15'


@etat('maquette_5_parametres_saisie_refusee_sombre.png', 'Scr_ProjParam')
def _e5(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    it = ligne(rt, 'Projets.SeuilEngage')
    clic(rt, 'prm_btnModifier', it)
    rt.saisies[('prm_txtValeur', it['Id'])] = '150'


@etat('maquette_6_parametres_enregistre_suivi_clair.png', 'Scr_ProjParam', sombre=False)
def _e6(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    clic(rt, 'prm_btnGroupe', {'Groupe': 'Suivi et planning'})
    it = ligne(rt, 'Projets.SuiviAncienJours')
    clic(rt, 'prm_btnModifier', it)
    rt.saisies[('prm_txtValeur', it['Id'])] = '45'
    clic(rt, 'prm_btnEnregistrer', ligne(rt, 'Projets.SuiviAncienJours'))


@etat('maquette_7_parametres_oui_non_sombre.png', 'Scr_ProjParam')
def _e7(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    it = ligne(rt, 'Projets.FactureSupEngage')
    clic(rt, 'prm_btnModifier', it)
    clic(rt, 'prm_btnChoix', {'Value': 'Non'})


@etat('maquette_8_parametres_lecture_seule_clair.png', 'Scr_ProjParam', sombre=False, droit=False)
def _e8(rt, liste):
    ouvre(rt, 'Scr_ProjParam')


@etat('maquette_9_parametres_erreur_lecture_sombre.png', 'Scr_ProjParam', panne='Liste introuvable : MIHA - Paramètres.')
def _e9(rt, liste):
    ouvre(rt, 'Scr_ProjParam')


@etat('maquette_10_parametres_echec_ecriture_sombre.png', 'Scr_ProjParam')
def _e10(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    clic(rt, 'prm_btnGroupe', {'Groupe': 'Suivi et planning'})
    it = ligne(rt, 'Projets.ClotureRecenteMois')
    clic(rt, 'prm_btnModifier', it)
    rt.saisies[('prm_txtValeur', it['Id'])] = '6'
    liste.panne_ecriture = "Accès refusé : vous n'avez pas l'autorisation de modifier cet élément."
    clic(rt, 'prm_btnEnregistrer', ligne(rt, 'Projets.ClotureRecenteMois'))


@etat('maquette_11_parametres_chargement_sombre.png', 'Scr_ProjParam')
def _e11(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    rt.loc.update({'locPrmEtat': 'lecture'})
    rt.glob['gCharge'] = 'Lecture des paramètres du module…'


@etat('maquette_13_parametres_liste_vide_clair.png', 'Scr_ProjParam', sombre=False, lignes=D.lignes(module='Autre'))
def _e13(rt, liste):
    ouvre(rt, 'Scr_ProjParam')


@etat('maquette_12_garde_6_noeuds.png', 'Scr_Garde', attente=4500)
def _e12(rt, liste):
    rt.glob.update({'gC1': True, 'gC2': True, 'gC3': True, 'gE1': False, 'gE2': False, 'gE3': False, 'gGardeAuto': True})


@etat('maquette_14_parametres_journal_regles_fixes_clair.png', 'Scr_ProjParam', sombre=False)
def _e14(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    clic(rt, 'prm_btnGroupe', {'Groupe': 'Journal'})


@etat('maquette_15_parametres_export_adresse_fixe_sombre.png', 'Scr_ProjParam')
def _e15(rt, liste):
    ouvre(rt, 'Scr_ProjParam')
    clic(rt, 'prm_btnGroupe', {'Groupe': 'Export'})


def main():
    from playwright.sync_api import sync_playwright
    with contextlib.redirect_stdout(io.StringIO()):
        en, ecr = E.genere()[:2]
    faits = []
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page(viewport={'width': W, 'height': H})
        for fichier, ecran, kw, f in ETATS:
            kw = dict(kw)
            attente = kw.pop('attente', 400)
            rt, liste = runtime(en, ecr, **kw)
            f(rt, liste)
            pg.set_content(Rendu(rt).page(ecran))
            pg.wait_for_timeout(attente)
            pg.screenshot(path=os.path.join(ICI, fichier))
            faits.append(fichier)
        nav.close()
    print('\n'.join(faits))


if __name__ == '__main__':
    main()
