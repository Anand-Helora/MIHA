"""MIHA, T15, table C : niveaux intermédiaires (N01b, N02b...) dans la coupe et dans la liste des niveaux de Scr_Etage.

Constat (Anand, 9/12) : bloc N de CHJ = N00, N01, N01b, N02, N02b, N03, N04, S-1, S-2 dans HEL-ISE (colBU = liste
« Helora - Business Units », une ligne par Pôle / Site / Bloc / Etage). BlocsDe ne gardait que RangMin / RangMax arrondis
et toutes les listes refaisaient les niveaux par Sequence(RangMin..RangMax) + CodeEtage : les « b » disparaissaient.

Post-traitement exact (chaque remplacement compté, assert), appliqué APRÈS rounds/T14/F/optim.py :
    en = t15_c.formules(optim.formules(en))      y = t15_c.ecran(nom, optim.ecran(nom, y))

App.Formulas
- TBloc reçoit Niveaux (Text) : codes réels du bloc, du plus haut au plus bas, séparés par « | »
  (ex. « N04|N03|N02b|N02|N01b|N01|N00|S-1|S-2 »), calculé une fois dans BlocsDe (gBlocs, recalculé seulement si la
  clé change, T14 B3). RangMin / RangMax inchangés : la géométrie de la coupe (GeoCoupe, CoupeSvg, silhouette) ne bouge pas.
Scr_Coupe
- Grille (cou_galTours / cou_galNiv) : une rangée par niveau entier, comme avant (alignement des blocs intact). Quand le
  bloc a un niveau « b » au-dessus d'un niveau entier, la case est coupée en deux demi-cases : en haut N01b, en bas N01.
  Deux contrôles ajoutés dans le modèle (cou_btnCaseB, cou_lblCaseB), visibles seulement sur ces cases.
- Sélection : « gNav.Etage = ThisItem.Code » au lieu de « RoundDown(RangEtage(gNav.Etage), 0) = ThisItem.Rang »
  (N01b choisi n'allume plus N01 ; un appel de RangEtage en moins par case et par propriété).
- Liste des niveaux du bloc (cou_galEtages, alignée sur la grille) : même découpage en demi-rangées ; 5 contrôles « B ».
Scr_Etage
- Liste des niveaux à gauche (eta_galNiv) : Items = Split(Niveaux) ; N01b est une ligne comme les autres, entre N01 et N02.
  Rien d'autre sur Scr_Etage (OnVisible, lectures, colonne de droite : table F).
"""
import re
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
import optim as O

rep, rep_prop, _spans = O.rep, O.rep_prop, O._spans
H2 = 'RoundDown(locGeo.R / 2, 0)'          # hauteur de la demi-case du niveau intermédiaire (en haut)
NOUVEAUX = ('Niveaux', 'CodeB', 'cou_btnCaseB', 'cou_lblCaseB', 'cou_btnEtageB', 'cou_rectEtageBarreB',
            'cou_lblEtageCodeB', 'cou_lblEtageHB', 'cou_lblEtageNB')

# ================================================================== App.Formulas
TBLOC_A = 'TBloc := Type({Bloc: Text, RangMin: Number, RangMax: Number});'
TBLOC_N = 'TBloc := Type({Bloc: Text, RangMin: Number, RangMax: Number, Niveaux: Text});'
NIV_A = 'RangMax: Max(m, RoundDown(RangEtage(Etage), 0))})'
NIV_N = ('RangMax: Max(m, RoundDown(RangEtage(Etage), 0)), '
         'Niveaux: Concat(Sort(Distinct(m, Etage), RangEtage(Value), SortOrder.Descending), Value, "|")})')


def formules(en):
    for nom in NOUVEAUX:
        assert not re.search(rf'\b{nom}\b', en), f'nom déjà pris dans App.Formulas : {nom}'
    en = rep(en, TBLOC_A, TBLOC_N)
    assert en.count('BlocsDe(pole: Text, site: Text): TBlocs') == 1
    return rep(en, NIV_A, NIV_N)


# ================================================================== outils YAML
def _bloc_ctl(y, nom):
    """(début, fin) du texte d'un contrôle (ligne « - nom: » et tout ce qui est plus indenté)."""
    m = list(re.finditer(rf'^(\s+)- {nom}:\s*$', y, re.M))
    assert len(m) == 1, (nom, len(m))
    ind = len(m[0].group(1)); a = m[0].start()
    lignes = y[a:].split('\n'); n = len(lignes[0]) + 1
    for ln in lignes[1:]:
        if ln.strip() and len(ln) - len(ln.lstrip()) <= ind:
            break
        n += len(ln) + 1
    return a, a + n


def _ligne(ind, prop, fx):
    if ': ' in fx or ' #' in fx or len(fx) > 60:
        return f'{ind}{prop}: |-\n{ind}  ={fx}'
    return f'{ind}{prop}: ={fx}'


def _pose(y, ctl, prop, fx):
    """Remplace (ou ajoute) ctl.prop par « =fx », écrit en bloc |- (pas de « : » sur une ligne simple)."""
    sp = _spans(y)
    if (ctl, prop) in sp:
        a, b = sp[(ctl, prop)]
        ind = re.match(r'^(\s*)', y[a:b]).group(1)
        return y[:a] + _ligne(ind, prop, fx) + y[b:]
    a, b = _bloc_ctl(y, ctl)
    m = list(re.finditer(r'^(\s+)Properties:\s*$', y[a:b], re.M))
    assert m, (ctl, 'Properties')
    fin = a + m[0].end(); ind = m[0].group(1) + '  '
    return y[:fin] + '\n' + _ligne(ind, prop, fx) + y[fin:]


def _copie_b(y, nom, props):
    """Texte d'une copie « nomB » du contrôle nom : Code -> CodeB, puis propriétés imposées."""
    a, b = _bloc_ctl(y, nom)
    t = y[a:b]
    assert 'ThisItem.CodeB' not in t
    t = rep(t, f'- {nom}:', f'- {nom}B:')
    t = t.replace('ThisItem.Code', 'ThisItem.CodeB')
    for p, fx in props.items():
        t = _pose(t, nom + 'B', p, fx)
    return t


def _insere_avant(y, nom, texte):
    a, _ = _bloc_ctl(y, nom)
    return y[:a] + texte + y[a:]


def _demi(y, nom, y0, h0, props_b):
    """Le contrôle nom passe en demi-rangée basse quand ThisItem.Mi ; sa copie B occupe la demi-rangée haute."""
    sp = _spans(y)
    assert y[slice(*sp[(nom, 'Y')])].strip() == f'Y: ={y0}', (nom, 'Y')
    assert y[slice(*sp[(nom, 'Height')])].strip() == f'Height: ={h0}', (nom, 'Height')
    copie = _copie_b(y, nom, props_b)
    y = _pose(y, nom, 'Y', f'If(ThisItem.Mi, {H2} + {y0}, {y0})' if y0 != '0' else f'If(ThisItem.Mi, {H2}, 0)')
    y = _pose(y, nom, 'Height', f'If(ThisItem.Mi, {h0} - {H2}, {h0})')
    return y, copie


# ================================================================== Scr_Coupe
SEL_A = 'RoundDown(RangEtage(gNav.Etage), 0) = ThisItem.Rang'
SEL_N = 'gNav.Etage = ThisItem.Code'
TOURS_A = 'yT: locGeo.T0 + (locGeo.H0 - r.RangMax) * locGeo.R}'
TOURS_N = ('yT: locGeo.T0 + (locGeo.H0 - r.RangMax) * locGeo.R, nv: "|" & r.Niveaux & "|", '
           'mi: CountRows(Filter(Split(r.Niveaux, "|"), EndsWith(Value, "b")))}')
NIV_ITEMS_A = ('With({rg: locGeo.H0 - Value + 1}, {Bloc: t.Bloc, Rang: rg, Code: CodeEtage(rg), Dans: rg >= t.a && rg <= t.z})))')
NIV_ITEMS_N = ('With({rg: locGeo.H0 - Value + 1}, With({c: CodeEtage(rg), d: rg >= t.a && rg <= t.z}, '
               '{Bloc: t.Bloc, Rang: rg, Code: c, CodeB: c & "b", Dans: d, Mi: d && (("|" & c & "b|") in t.nv)}))))')
ETG_A = ('ForAll(Sequence(r.RangMax - r.RangMin + 1), {Rang: r.RangMax - Value + 1, Code: CodeEtage(r.RangMax - Value + 1)})))')
ETG_N = ('With({nv: "|" & r.Niveaux & "|"}, ForAll(Sequence(r.RangMax - r.RangMin + 1), With({rg: r.RangMax - Value + 1}, '
         'With({c: CodeEtage(rg)}, {Rang: rg, Code: c, CodeB: c & "b", Mi: ("|" & c & "b|") in nv}))))))')
TAILLE_CASE = 'If(locGeo.P >= 64 && locGeo.R >= 44, 13, locGeo.R >= 26, 10, 9)'


def _coupe(y):
    y = rep(y, SEL_A, SEL_N, 8)                                       # cou_btnCase (1) + cou_lblCase (7)
    y = rep_prop(y, 'cou_galTours', 'Items', TOURS_A, TOURS_N)
    y = rep_prop(y, 'cou_galNiv', 'Items', NIV_ITEMS_A, NIV_ITEMS_N)
    y = rep_prop(y, 'cou_galNiv', 'AccessibleLabel', '(ThisItem.z - ThisItem.a + 1)', '(ThisItem.z - ThisItem.a + 1 + ThisItem.mi)')
    # --- grille : case du niveau entier en bas, case « b » en haut
    y, b1 = _demi(y, 'cou_btnCase', '0', 'locGeo.R', {'Y': '0', 'Height': H2, 'Visible': 'ThisItem.Mi'})
    y = rep_prop(y, 'cou_lblCase', 'Size', TAILLE_CASE, TAILLE_CASE.replace('locGeo.R', f'If(ThisItem.Mi, {H2}, locGeo.R)'))
    y = rep_prop(y, 'cou_lblCase', 'Visible', 'locGeo.R >= 16', f'If(ThisItem.Mi, {H2} >= 14, locGeo.R >= 16)')
    sp = _spans(y)
    assert y[slice(*sp[('cou_lblCase', 'Y')])].strip() == 'Y: =2'
    assert y[slice(*sp[('cou_lblCase', 'Height')])].strip() == 'Height: =locGeo.R - 4'
    b2 = _copie_b(y, 'cou_lblCase', {'Y': '1', 'Height': f'{H2} - 2',
                                       'Size': TAILLE_CASE.replace('locGeo.R', H2),
                                       'Visible': f'ThisItem.Mi && locGeo.P >= 30 && {H2} >= 14'})
    y = _pose(y, 'cou_lblCase', 'Y', f'If(ThisItem.Mi, {H2} + 1, 2)')
    y = _pose(y, 'cou_lblCase', 'Height', f'If(ThisItem.Mi, locGeo.R - {H2} - 2, locGeo.R - 4)')
    y = _insere_avant(y, 'cou_btnCase', b1 + b2)                     # haut avant bas (ordre de tabulation)
    # --- liste des niveaux du bloc, à droite, alignée sur la grille
    y = rep_prop(y, 'cou_galEtages', 'Items', ETG_A, ETG_N)
    copies = ''
    for nom in ('cou_btnEtage', 'cou_rectEtageBarre', 'cou_lblEtageCode', 'cou_lblEtageH', 'cou_lblEtageN'):
        pb = {'Y': '0', 'Height': H2, 'Visible': 'ThisItem.Mi'}
        if nom == 'cou_lblEtageH':
            y = rep_prop(y, nom, 'Visible', 'locGeo.R >= 30', f'If(ThisItem.Mi, {H2} >= 18, locGeo.R >= 30)')
            pb['Visible'] = f'ThisItem.Mi && {H2} >= 18'
        if nom == 'cou_lblEtageCode':
            y = rep_prop(y, nom, 'Size', '11', f'If(ThisItem.Mi && {H2} < 16, 9, 11)')
            pb['Size'] = f'If({H2} < 16, 9, 11)'
        y, c = _demi(y, nom, '0', 'locGeo.R', pb)
        copies += c
    return _insere_avant(y, 'cou_btnEtage', copies)


# ================================================================== Scr_Etage (liste des niveaux à gauche, rien d'autre)
NIVG_A = 'ForAll(Sequence(r.RangMax - r.RangMin + 1), {Code: CodeEtage(r.RangMax - Value + 1)})))'
NIVG_N = 'ForAll(Split(r.Niveaux, "|"), {Code: Value})))'


def _etage(y):
    return rep_prop(y, 'eta_galNiv', 'Items', NIVG_A, NIVG_N)


TRAITE = {'Scr_Coupe': _coupe, 'Scr_Etage': _etage}


def ecran(nom, yaml_txt):
    f = TRAITE.get(nom)
    return f(yaml_txt) if f else yaml_txt
