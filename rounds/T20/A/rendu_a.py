"""MIHA, T20, table A : simulation et maquettes des écrans générés, à partir du YAML et d'App.Formulas (interprète fxmini).

Chaque maquette est dessinée en lisant le YAML produit par le générateur (positions, couleurs, textes, visibilités évaluées par
les formules elles-mêmes, UDF comprises), dans un état simulé (droits, saisies, échec d'écriture…), puis rendue en PNG par
Chrome (police Inter, largeurs ramenées à l'estimation Segoe UI de LargeurTexte). Données : les 10 lignes de « MIHA - Paramètres »
décrites dans docs/T12_journal_sharepoint.md et rounds/T18/C/SCHEMA_SHAREPOINT.md §3 ; les descriptions et l'auteur « Modifié
par » sont des textes de maquette (la liste réelle n'a pas été lue : pas d'accès SharePoint pendant la table ronde).

Usage : python3 -B rounds/T20/A/rendu_a.py      (écrit les SVG et PNG dans rounds/T20/A/, rien d'autre)
"""
import base64
import copy
import html
import json
import math
import os
import re
import sys
from datetime import datetime

import yaml

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import fxmini as FX  # noqa: E402

W, H = 1366, 768
FAM = "'Segoe UI', Inter, sans-serif"


# ====================================================================== données de la liste (état du 9/12/2026)
def _ligne(i, cle, val, defaut, typ, unite, groupe, modif, desc, quand):
    return {'ID': float(i), 'Title': cle, 'Valeur': val, 'Valeur par défaut': defaut, 'Type': {'Value': typ}, 'Unité': unite,
            'Module': {'Value': 'Projets'}, 'Groupe': {'Value': groupe}, 'Modifiable': modif, 'Description': desc,
            'Modifié': quand, 'Modifié par': {'DisplayName': 'Anand Reckem'}}


T0, T10 = datetime(2026, 12, 9, 20, 25), datetime(2026, 12, 9, 20, 58)
PA, SP, JO, EX = "Points d'attention", 'Suivi et planning', 'Journal', 'Export'
LIGNES = [
    (1, 'Projets.SeuilEstimation', '0.10', '0.10', 'Pourcentage', '%', PA, True,
     'Signalé quand l\'estimation revue dépasse le budget × (1 + seuil), si les deux montants existent et que le budget dépasse 0 €.'),
    (2, 'Projets.SeuilEngage', '0', '0', 'Pourcentage', '%', PA, True,
     'Signalé quand l\'engagé dépasse le budget × (1 + seuil). Avec 0 %, tout dépassement est signalé.'),
    (3, 'Projets.FactureSupEngage', 'Oui', 'Oui', 'Oui/Non', '–', PA, True,
     'Un projet dont le facturé dépasse l\'engagé passe « À vérifier ».'),
    (4, 'Projets.Budget0AVerifier', 'Oui', 'Oui', 'Oui/Non', '–', PA, False,
     'Budget à 0 € avec une estimation : toujours « À vérifier », sans interprétation.'),
    (5, 'Projets.SuiviAncienJours', '', '', 'Nombre', 'jours', SP, True,
     'Signaler un projet dont le dernier suivi date de plus de N jours. Vide : désactivé, la périodicité du fichier de contrôle '
     'n\'est pas connue.'),
    (6, 'Projets.PlanningHorizonMois', '0', '0', 'Nombre', 'mois', SP, True,
     '0 : planning calé sur les dates du périmètre affiché ; N : les N derniers mois.'),
    (7, 'Projets.Justificatif', 'Demandé', 'Demandé', 'Choix', '–', JO, False,
     'Demandé quand un montant monte ou baisse ; l\'enregistrement n\'est jamais bloqué.'),
    (8, 'Projets.LignesFictives', 'Exclues', 'Exclues', 'Texte', '–', JO, False,
     'Lignes « Donnée fictive » du journal : exclues de tous les calculs et du classeur.'),
    (9, 'Projets.AdresseMIHA', '', '', 'Texte', '–', EX, False,
     'Adresse de MIHA, renseignée par l\'arbitre : le classeur pose sur chaque n° de projet un lien vers sa vue projet.'),
    (10, 'Projets.ClotureRecenteMois', '12', '12', 'Nombre', 'mois', SP, True,
     'Projets clôturés montrés dans le planning pendant N mois après leur Fin.'),
]


def liste_parametres():
    return [_ligne(i, k, v, d, t, u, g, m, ds, T10 if i == 10 else T0) for i, k, v, d, t, u, g, m, ds in LIGNES]


# ====================================================================== mesure (LargeurTexte, App.Formulas)
def largeur(t, taille, gras=False):
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return taille * 1.3333 * (1.06 if gras else 1) * s


# ====================================================================== arbre des contrôles
class Noeud:
    def __init__(self, nom, spec, galerie):
        self.nom, self.typ = nom, spec.get('Control', '')
        self.props = {k: (v[1:] if isinstance(v, str) and v.startswith('=') else v) for k, v in (spec.get('Properties') or {}).items()}
        self.variant = spec.get('Variant')
        self.galerie = galerie
        self.enfants = []


class Proxy:
    def __init__(self, ecran, noeud, item):
        self.ecran, self.noeud, self.item = ecran, noeud, item
        self.nom = noeud.nom

    def prop(self, p):
        return self.ecran.valeur(self.noeud, p, self.item)

    def reset(self):
        self.ecran.saisies.pop((self.nom, cle(self.item)), None)

    def selectionne(self):
        self.ecran.agit(self.nom, 'OnSelect', self.item)


def cle(item):
    return item.get('ID') if isinstance(item, dict) else None


DEFAUTS = {'Visible': True, 'X': 0.0, 'Y': 0.0, 'Width': 0.0, 'Height': 0.0, 'BorderThickness': 0.0, 'PaddingLeft': 5.0, 'PaddingRight': 5.0,
           'PaddingTop': 5.0, 'PaddingBottom': 5.0, 'Size': 13.0, 'Wrap': True, 'VerticalAlign': 'Middle', 'Align': 'Left', 'Italic': False,
           'Underline': False, 'Strikethrough': False, 'FontWeight': 'Normal', 'Text': '', 'DisplayMode': 'Edit', 'ImagePosition': 'Fit'}


class Ecran:
    def __init__(self, nom, yaml_txt, env):
        self.nom, self.env = nom, env
        spec = yaml.safe_load(yaml_txt)['Screens'][nom]
        self.props = {k: v[1:] if isinstance(v, str) and v.startswith('=') else v for k, v in (spec.get('Properties') or {}).items()}
        self.index = {}
        self.racine = self._arbre(spec.get('Children') or [], None)
        self.saisies = {}
        self.focus = None
        self.courant = []                 # pile de (galerie, item) pendant l'évaluation
        self.erreurs = []
        self.marge = 1.0                  # l'essai dessine avec 1,1 : marge d'estimation de LargeurTexte (T16, ECC D3)
        self.depassements = []            # (contrôle, texte, motif) : texte coupé sans l'avoir prévu, ou trop de lignes

    def _arbre(self, enfants, galerie):
        out = []
        for it in enfants:
            (n, s), = it.items()
            nd = Noeud(n, s, galerie)
            assert n not in self.index, f'nom en double : {n}'
            self.index[n] = nd
            nd.enfants = self._arbre(s.get('Children') or [], nd if nd.typ.startswith('Gallery') else galerie)
            out.append(nd)
        return out

    # -------------------------------------------------------------- évaluation
    def resout(self, nom):
        nd = self.index.get(nom)
        if nd is None:
            return None
        item = None
        if nd.galerie is not None:
            for g, it in reversed(self.courant):
                if g is nd.galerie:
                    item = it
                    break
            else:
                raise FX.Inconnu(f'{nom} lu hors de sa galerie')
        return Proxy(self, nd, item)

    def valeur(self, nd, p, item=None):
        if nd.typ.startswith('Classic/TextInput') and p == 'Text':
            k = (nd.nom, cle(item))
            if k in self.saisies:
                return self.saisies[k]
            return FX.texte(self.valeur(nd, 'Default', item))
        if nd.typ.startswith('Classic/DropDown') and p == 'Selected':
            k = (nd.nom, cle(item))
            return {'Value': self.saisies.get(k, self.valeur(nd, 'Default', item))}
        if p == 'AllItems' and nd.typ.startswith('Gallery'):
            return self.items(nd)
        if p not in nd.props:
            return DEFAUTS.get(p)
        f = nd.props[p]
        if not isinstance(f, str):
            return f
        env = self.env
        sauve = (env.this_item, env.self_, env.parent, env.controles, list(env.portees))
        env.this_item = item if nd.galerie is not None else None
        env.self_ = Proxy(self, nd, item)
        env.parent = ({'TemplateWidth': self.valeur(nd.galerie, 'Width'), 'TemplateHeight': self.valeur(nd.galerie, 'TemplateSize')}
                      if nd.galerie is not None else {'Width': W, 'Height': H})
        env.controles = self.resout
        env.portees = []
        pousse = nd.galerie is not None
        if pousse:
            self.courant.append((nd.galerie, item))
        try:
            return env.eval(f)
        finally:
            if pousse:
                self.courant.pop()
            env.this_item, env.self_, env.parent, env.controles, env.portees = sauve

    def items(self, gal):
        v = self.valeur(gal, 'Items')
        return v if isinstance(v, list) else []

    def agit(self, nom, prop='OnSelect', item=None):
        """Exécute une formule de comportement (clic, changement) d'un contrôle, pour une ligne de galerie si besoin."""
        if nom == self.nom:
            env = self.env
            sauve = (env.controles, list(env.portees))
            env.controles, env.portees = self.resout, []
            try:
                return env.eval(self.props[prop])
            finally:
                env.controles, env.portees = sauve
        return self.valeur(self.index[nom], prop, item)

    def ligne(self, gal, **cond):
        for it in self.items(self.index[gal]):
            if all(FX.egal(it.get(k), v) for k, v in cond.items()):
                return it
        raise KeyError(cond)

    def tape(self, ctl, item, texte, quitter=True):
        """Saisie dans une zone de texte (ligne item), puis sortie du champ (OnChange) si quitter."""
        self.saisies[(ctl, cle(item))] = texte
        if quitter and 'OnChange' in self.index[ctl].props:
            self.valeur(self.index[ctl], 'OnChange', item)

    def visible(self, nom, item=None):
        return FX.vrai(self.valeur(self.index[nom], 'Visible', item))

    def texte(self, nom, item=None):
        return FX.texte(self.valeur(self.index[nom], 'Text', item))

    # -------------------------------------------------------------- dessin SVG
    def svg(self):
        out, defs = [], []
        fond = self.env.eval(self.props.get('Fill', 'gPal.Fond'))
        out.append(f"<rect width='{W}' height='{H}' fill='{fond}'/>")
        for nd in self.racine:
            self._dessine(nd, None, 0, 0, out, defs)
        return (f"<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='{W}' height='{H}' "
                f"viewBox='0 0 {W} {H}'><defs>{''.join(defs)}</defs>{''.join(out)}</svg>")

    def _v(self, nd, p, item, defaut=None):
        try:
            v = self.valeur(nd, p, item)
        except (FX.Inconnu, FX.FxErreur, SyntaxError, KeyError, TypeError, AttributeError) as e:
            self.erreurs.append(f'{nd.nom}.{p} : {e}')
            return defaut
        return defaut if v is None and defaut is not None else v

    def _dessine(self, nd, item, ox, oy, out, defs):
        if nd.typ.startswith('Timer') or not FX.vrai(self._v(nd, 'Visible', item, True)):
            return
        n = lambda p, d=0.0: FX.nombre(self._v(nd, p, item, d))  # noqa: E731
        x, y, w, h = ox + n('X'), oy + n('Y'), n('Width'), n('Height')
        t = nd.typ
        foc = self.focus == (nd.nom, cle(item))
        if t.startswith('Rectangle') or t.startswith('Circle'):
            fill = self._v(nd, 'Fill', item, 'none') or 'none'
            bt = n('BorderThickness')
            st = ''
            if bt:
                dash = " stroke-dasharray='5 4'" if self._v(nd, 'BorderStyle', item) == 'Dashed' else ''
                st = f" stroke='{self._v(nd, 'BorderColor', item, 'none')}' stroke-width='{bt}'{dash}"
            if t.startswith('Circle'):
                out.append(f"<ellipse cx='{x + w / 2}' cy='{y + h / 2}' rx='{w / 2}' ry='{h / 2}' fill='{fill}'{st}/>")
            else:
                o = bt / 2
                out.append(f"<rect x='{x + o}' y='{y + o}' width='{max(0, w - bt)}' height='{max(0, h - bt)}' fill='{fill}'{st}/>")
        elif t.startswith('Label'):
            self._texte(nd, item, x, y, w, h, out)
        elif t.startswith('Image'):
            fill = self._v(nd, 'Fill', item)
            if fill:
                out.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{fill}'/>")
            pl, pr, pt, pb = (n(k, 0.0) if k in nd.props else 0.0 for k in ('PaddingLeft', 'PaddingRight', 'PaddingTop', 'PaddingBottom'))
            s = FX.data_uri_svg(self._v(nd, 'Image', item))
            if s:
                pos = 'xMidYMid slice' if self._v(nd, 'ImagePosition', item) == 'Fill' else 'xMidYMid meet'
                b64 = base64.b64encode(s.encode('utf-8')).decode()
                out.append(f"<image x='{x + pl}' y='{y + pt}' width='{max(0, w - pl - pr)}' height='{max(0, h - pt - pb)}' "
                           f"preserveAspectRatio='{pos}' href='data:image/svg+xml;base64,{b64}'/>")
        elif t.startswith('Classic/TextInput') or t.startswith('Classic/DropDown'):
            fill = self._v(nd, 'Fill', item, 'none')
            bt = n('BorderThickness', 1.0)
            out.append(f"<rect x='{x + bt / 2}' y='{y + bt / 2}' width='{w - bt}' height='{h - bt}' fill='{fill}' "
                       f"stroke='{self._v(nd, 'BorderColor', item, 'none')}' stroke-width='{bt}'/>")
            size = n('Size', 11.0)
            if t.startswith('Classic/TextInput'):
                txt = FX.texte(self.valeur(nd, 'Text', item))
                coul = self._v(nd, 'Color', item)
                if not txt:
                    txt, coul = FX.texte(self._v(nd, 'HintText', item, '')), '#8DA3A6'
            else:
                txt, coul = FX.texte(self.valeur(nd, 'Selected', item).get('Value')), self._v(nd, 'Color', item)
                cx, cy = x + w - 18, y + h / 2
                out.append(f"<path d='M{cx - 5} {cy - 2.5}l5 5 5-5' fill='none' stroke='{self._v(nd, 'ChevronFill', item, coul)}' stroke-width='1.6'/>")
            px = size * 4 / 3
            cid = f'c{len(defs)}'
            defs.append(f"<clipPath id='{cid}'><rect x='{x + 2}' y='{y}' width='{max(0, w - (34 if t.startswith('Classic/DropDown') else 4))}' height='{h}'/></clipPath>")
            out.append(f"<g clip-path='url(#{cid})'>" + self._ligne_txt(x + n('PaddingLeft', 12.0), y + h / 2 + px * 0.36, txt, size, coul, 'Normal',
                                                                        'start', ajuste=False) + '</g>')
        elif t.startswith('Gallery'):
            items = self.items(nd)
            ts = n('TemplateSize', 40.0)
            gid = f'g{len(defs)}'
            defs.append(f"<clipPath id='{gid}'><rect x='{x}' y='{y}' width='{w}' height='{h}'/></clipPath>")
            fill = self._v(nd, 'Fill', item)
            if fill:
                out.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{fill}'/>")
            sous = []
            horiz = nd.variant == 'Horizontal'
            for i, it in enumerate(items):
                dx, dy = (i * ts, 0) if horiz else (0, i * ts)
                if dy > h or dx > w:
                    break
                for e in nd.enfants:
                    self._dessine(e, it, x + dx, y + dy, sous, defs)
            out.append(f"<g clip-path='url(#{gid})'>{''.join(sous)}</g>")
            return
        if foc:
            fc = self._v(nd, 'FocusedBorderColor', item) or self.env.eval('gPal.Focus')
            ft = FX.nombre(self._v(nd, 'FocusedBorderThickness', item, 2.0))
            out.append(f"<rect x='{x + ft / 2}' y='{y + ft / 2}' width='{w - ft}' height='{h - ft}' fill='none' stroke='{fc}' stroke-width='{ft}'/>")

    def _ligne_txt(self, x, ybase, s, size, coul, poids, ancre, italic=False, under=False, barre=False, ajuste=True):
        px = size * 4 / 3
        gras = poids in ('Semibold', 'Bold')
        lw = largeur(s, size, gras)
        deco = ' '.join(d for d, ok in (('underline', under), ('line-through', barre)) if ok)
        attrs = (f" font-style='italic'" if italic else '') + (f" text-decoration='{deco}'" if deco else '')
        tl = f" textLength='{lw:.1f}' lengthAdjust='spacingAndGlyphs'" if ajuste and s.strip() and len(s) > 2 else ''
        return (f"<text x='{x:.1f}' y='{ybase:.1f}' font-family=\"{FAM}\" font-size='{px:.2f}' font-weight='{600 if gras else 400}' "
                f"fill='{coul}' text-anchor='{ancre}'{attrs}{tl}>{html.escape(s, quote=False)}</text>")

    def _texte(self, nd, item, x, y, w, h, out):
        n = lambda p, d=0.0: FX.nombre(self._v(nd, p, item, d))  # noqa: E731
        fill = self._v(nd, 'Fill', item)
        if fill:
            out.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{fill}'/>")
        s = FX.texte(self._v(nd, 'Text', item, ''))
        if not s:
            return
        size = n('Size', 13.0)
        px = size * 4 / 3
        poids = self._v(nd, 'FontWeight', item, 'Normal')
        gras = poids in ('Semibold', 'Bold')
        pl, pr = n('PaddingLeft', 5.0), n('PaddingRight', 5.0)
        pt, pb = n('PaddingTop', 5.0), n('PaddingBottom', 5.0)
        dispo = w - pl - pr
        lignes = []
        mg = self.marge
        for par in s.split('\n'):
            if not FX.vrai(self._v(nd, 'Wrap', item, True)):
                if largeur(par, size, gras) * mg > dispo:
                    self.depassements.append((nd.nom, par, f'une ligne : {largeur(par, size, gras) * mg:.0f} > {dispo:.0f} px'))
                    while len(par) > 1 and largeur(par + '…', size, gras) > dispo:
                        par = par[:-1]
                    par = par.rstrip() + '…'
                lignes.append(par)
                continue
            cur = ''
            for mot in par.split(' '):
                e = (cur + ' ' + mot) if cur else mot
                if cur and largeur(e, size, gras) * mg > dispo:
                    lignes.append(cur)
                    cur = mot
                else:
                    cur = e
            lignes.append(cur)
        lh = px * 1.3
        tot = len(lignes) * lh
        if (len(lignes) > 1 and tot > h - pt - pb + 2) or px > h:
            self.depassements.append((nd.nom, s, f'{len(lignes)} lignes : {tot:.0f} > {h - pt - pb:.0f} px'))
        va = self._v(nd, 'VerticalAlign', item, 'Middle')
        if va == 'Top':
            y0 = y + pt
        elif va == 'Bottom':
            y0 = y + h - pb - tot
        else:
            y0 = y + pt + (h - pt - pb - tot) / 2
        al = self._v(nd, 'Align', item, 'Left')
        ax, an = ((x + pl, 'start') if al == 'Left' else (x + pl + dispo / 2, 'middle') if al == 'Center' else (x + w - pr, 'end'))
        coul = self._v(nd, 'Color', item, '#000')
        for i, l in enumerate(lignes):
            yb = y0 + i * lh + px * 0.95
            if yb > y + h + 2:
                break
            out.append(self._ligne_txt(ax, yb, l, size, coul, poids, an, FX.vrai(self._v(nd, 'Italic', item, False)),
                                       FX.vrai(self._v(nd, 'Underline', item, False)), FX.vrai(self._v(nd, 'Strikethrough', item, False))))


# ====================================================================== mise en scène
def environnement(gen, sombre=True, droit=True):
    env = FX.Env(gen['en'], ecrans=gen['ecrans'].keys())
    env.sources["MIHA - Paramètres"] = liste_parametres()
    env.droit_edition = droit
    env.glob.update({'gSombre': sombre, 'gPal': env.eval('PalSombre' if sombre else 'PalClair'), 'gRail': False, 'gMsg': '', 'gCharge': '',
                     'gNav': {'Metier': 'locaux', 'Pole': 'PO1', 'Site': 'CHJ', 'SiteId': 3.0, 'Bloc': 'A', 'Etage': 'N00', 'Local': ''},
                     'colRech': [], 'gRech': {'SiteR': '', 'Q': ''}, 'gDlgMetier': None})
    return env


def ouvre(gen, nom, env):
    e = Ecran(nom, gen['ecrans'][nom], env)
    e.agit(nom, 'OnVisible')
    return e


def png(svgs, attente=None):
    """svgs : [(chemin sans extension, texte svg)] -> SVG et PNG (Chrome, 1 366 x 768)."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': W, 'height': H})
        for chemin, s in svgs:
            open(chemin + '.svg', 'w', encoding='utf-8').write(s)
            pg.set_content(f"<html><body style='margin:0;background:#000'>{s}</body></html>")
            pg.wait_for_timeout((attente or {}).get(chemin, 1200))
            pg.screenshot(path=chemin + '.png', clip={'x': 0, 'y': 0, 'width': W, 'height': H})
        b.close()


def scenarios(gen):
    """[(nom de fichier, svg, erreurs d'évaluation)] : les états montrés dans PROPOSITION.md."""
    res = []

    def garde(nom, e):
        res.append((nom, e.svg(), list(e.erreurs)))

    # 1. garde à 6 nœuds (focus clavier sur le bouton Projets)
    env = environnement(gen)
    env.glob.update({'gC1': True, 'gC2': True, 'gC3': True, 'gGardeAuto': True, 'gInit': True, 'gGardeTop': False})
    e = Ecran('Scr_Garde', gen['ecrans']['Scr_Garde'], env)
    e.focus = ('gar_btnM_projets', None)
    garde('m1_garde_6_noeuds', e)
    # 2. accueil du module, sombre, puis clair avec le menu ouvert
    env = environnement(gen)
    e = ouvre(gen, 'Scr_Projets', env)
    garde('m2_projets_accueil_sombre', e)
    env = environnement(gen, sombre=False)
    e = ouvre(gen, 'Scr_Projets', env)
    env.glob['gRail'] = True
    garde('m3_projets_menu_ouvert_clair', e)
    # 4. paramètres, administrateur : points d'attention, trois saisies (valide, invalide, bascule)
    env = environnement(gen)
    e = ouvre(gen, 'Scr_ProjParam', env)
    r1 = e.ligne('prm_galReglages', Cle='Projets.SeuilEstimation')
    e.tape('prm_txtValeur', r1, '15')
    r2 = e.ligne('prm_galReglages', Cle='Projets.SeuilEngage')
    e.tape('prm_txtValeur', r2, '120')
    r3 = e.ligne('prm_galReglages', Cle='Projets.FactureSupEngage')
    e.agit('prm_imgBascule', 'OnSelect', r3)
    e.focus = ('prm_btnEcrire', cle(r1))
    garde('m4_parametres_admin_saisies_sombre', e)
    # 5. administrateur, clair : suivi et planning, après un enregistrement réussi (6 mois), « Rétablir » proposé ; lien
    #    « Historique » vers Versions.aspx (GUID de la liste relevé par Anand)
    env = environnement(gen, sombre=False)
    e = ouvre(gen, 'Scr_ProjParam', env)
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe=SP))
    r = e.ligne('prm_galReglages', Cle='Projets.ClotureRecenteMois')
    e.tape('prm_txtValeur', r, '6')
    e.agit('prm_btnEcrire', 'OnSelect', e.ligne('prm_galReglages', Cle='Projets.ClotureRecenteMois'))
    garde('m5_parametres_admin_enregistre_clair', e)
    # 6. lecture seule (pas de droit de modification) : mêmes valeurs, aucun contrôle d'édition
    env = environnement(gen, droit=False)
    e = ouvre(gen, 'Scr_ProjParam', env)
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe=SP))
    garde('m6_parametres_lecture_seule', e)
    # 7. échec d'écriture : « facturé > engagé » passé à Non, SharePoint refuse
    env = environnement(gen)
    e = ouvre(gen, 'Scr_ProjParam', env)
    r = e.ligne('prm_galReglages', Cle='Projets.FactureSupEngage')
    e.agit('prm_imgBascule', 'OnSelect', r)
    env.echec_ecriture = "Accès refusé. Vous n'avez pas l'autorisation d'effectuer cette action."
    e.agit('prm_btnEcrire', 'OnSelect', e.ligne('prm_galReglages', Cle='Projets.FactureSupEngage'))
    garde('m7_parametres_echec_ecriture', e)
    # 8. lecture impossible (liste absente ou hors connexion)
    env = environnement(gen)
    env.sources.pop('MIHA - Paramètres')
    env.sources['MIHA - Paramètres'] = Panne()
    e = ouvre(gen, 'Scr_ProjParam', env)
    garde('m8_parametres_lecture_impossible', e)
    # 9. aucune ligne du module Projets ; pendant la lecture, le voile de T13 C
    env = environnement(gen, sombre=False)
    env.sources['MIHA - Paramètres'] = []
    e = ouvre(gen, 'Scr_ProjParam', env)
    garde('m9_parametres_liste_vide_clair', e)
    env = environnement(gen)
    e = ouvre(gen, 'Scr_ProjParam', env)
    env.glob.update({'gPrmEtat': '', 'gCharge': 'Lecture des paramètres…'})
    garde('m10_parametres_lecture_en_cours', e)
    # 11. conflit : un autre administrateur a écrit 30 jours pendant la saisie de 45 ; rien n'est écrit, la ligne montre 30
    env = environnement(gen)
    e = ouvre(gen, 'Scr_ProjParam', env)
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe=SP))
    r = e.ligne('prm_galReglages', Cle='Projets.SuiviAncienJours')
    e.tape('prm_txtValeur', r, '45')
    autre = next(x for x in env.sources['MIHA - Paramètres'] if x['Title'] == 'Projets.SuiviAncienJours')
    autre.update({'Valeur': '30', 'Modifié': datetime(2026, 12, 9, 21, 12), 'Modifié par': {'DisplayName': 'Claire Dubois'}})
    e.agit('prm_btnEcrire', 'OnSelect', e.ligne('prm_galReglages', Cle='Projets.SuiviAncienJours'))
    garde('m11_parametres_conflit', e)
    # 12. réponses d'Anand (22 h 17) : justificatif et adresse de MIHA en règles fixes ; une valeur stockée illisible
    env = environnement(gen, sombre=False)
    for x in env.sources['MIHA - Paramètres']:
        if x['Title'] == 'Projets.SeuilEstimation':
            x['Valeur'] = '10 %'
    e = ouvre(gen, 'Scr_ProjParam', env)
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe=JO))
    garde('m12_parametres_regles_fixes_clair', e)
    e.agit('prm_btnGr', 'OnSelect', e.ligne('prm_galGr', Groupe=PA))
    garde('m13_parametres_valeur_illisible_clair', e)
    return res


class Panne(list):
    """Source qui ne répond pas : toute lecture lève une erreur (rattrapée par IfError)."""
    def __iter__(self):
        raise FX.FxErreur("La source « MIHA - Paramètres » ne répond pas (réseau ou liste introuvable).")


if __name__ == '__main__':
    import generation_a as G
    gen = G.lance('t20')
    res = scenarios(gen)
    for nom, _, err in res:
        print(nom, 'erreurs d\'évaluation :', len(err), err[:3])
    png([(os.path.join(ICI, nom), s) for nom, s, _ in res], attente={os.path.join(ICI, 'm1_garde_6_noeuds'): 3500})
    print('PNG écrits :', len(res))
