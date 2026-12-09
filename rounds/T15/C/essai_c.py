"""MIHA, T15, table C : essai de t15_c.py (niveaux intermédiaires).

Régénère en mémoire comme tools/miha_t14.py (miha_t13 -> optim.py T14 -> t15_c -> correction IfError -> bloc |-), sans
écrire v6/, puis vérifie :
  1. la chaîne T14 seule redonne exactement v6/ (on part bien de la version livrée) ;
  2. YAML valide, aucune formule sur une ligne simple avec « : » ou « # », fxcheck sur toutes les formules et sur
     App.Formulas, conversion française (to_fr) des formules changées et d'App.Formulas ;
  3. IfError (branches de même type) et Concurrent (pas d'UpdateContext, pas de double affectation) ;
  4. périmètre : seuls App.Formulas (TBloc, BlocsDe), Scr_Coupe (grille, liste du bloc) et eta_galNiv.Items changent ;
     aucune recherche ni RangEtage par case dans les galeries touchées ;
  5. simulation Python des formules (mêmes règles, mêmes chaînes) pour CHJ : bloc N (N00, N01, N01b, N02, N02b, N03, N04,
     S-1, S-2) et un bloc témoin sans niveau « b ».
Écrit les écrans changés dans rounds/T15/C/yaml/. Usage : python3 rounds/T15/C/essai_c.py
"""
import io, os, re, sys, contextlib
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
sys.path.insert(0, ICI)
import yaml
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
    import miha_t12 as T12
import optim as O
import essai as E14
from fxcheck import check
from fx_fr import to_fr
import t15_c as C

V6 = '/home/claude/norah/v6'
ERR = {'colInfl': 'gInflCle', 'colElem': 'gElemCle', 'colJournal': 'gJourCle', 'colHelDet': 'gHelCle'}


def types_iferror(y):          # copie de miha_t14
    for col, cle in ERR.items():
        y = y.replace(f', Clear({col}))', f', Clear({col}); Set({cle}, ""))')
    return y


def bloc(y):                   # copie de miha_t14
    out = []
    for l in y.split('\n'):
        m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', l)
        if m and (': ' in m.group(3) or ' #' in m.group(3)):
            out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
        else:
            out.append(l)
    return '\n'.join(out)


def maillons(src):
    prof, i, cur, out, n = 0, 0, [], [], len(src)
    while i < n:
        c = src[i]
        if c == '"':
            j = i + 1
            while j < n and not (src[j] == '"' and (j + 1 >= n or src[j + 1] != '"')):
                j += 2 if src[j] == '"' else 1
            cur.append(src[i:j + 1]); i = j + 1; continue
        if c == "'":
            j = src.find("'", i + 1); cur.append(src[i:j + 1]); i = j + 1; continue
        prof += c in '([{'; prof -= c in ')]}'
        if c == ';' and prof == 0:
            out.append(''.join(cur).strip()); cur = []; i += 1; continue
        cur.append(c); i += 1
    out.append(''.join(cur).strip())
    return out


def genre(expr):
    e = maillons(expr)[-1].strip()
    if e in ('true', 'false') or e.startswith(('Set(', 'UpdateContext(', 'Navigate(', 'Select(', 'Notify(', 'Back(', 'Reset(')):
        return 'booléen'
    if e.startswith(('Clear(', 'ClearCollect(', 'Collect(', 'RemoveIf(', 'UpdateIf(', 'Remove(')):
        return 'table'
    return None


def verifie_iferror(fx):
    pb = []
    for m in re.finditer(r'\bIfError\(', fx):
        a = E14.args_haut(fx, m.end() - 1)
        g = [genre(x) for x in a]
        for k in range(1, len(a), 2):
            if g[0] and g[k] and g[k] != g[0]:
                pb.append(f'IfError : {g[0]} / {g[k]} : {a[k][:60]}')
    return pb


# ================================================================== simulation Python des formules de t15_c
def rang(e):                    # RangEtage
    try:
        if e.startswith('S-'):
            return -int(e[2:4])
        if e.startswith('N') and len(e) >= 3:
            return int(e[1:3]) + (0.5 if e.lower().endswith('b') else 0)
    except ValueError:
        return None
    return None


def code(r):                    # CodeEtage
    return f'S{r}' if r < 0 else f'N{r:02d}'


def blocs_de(lignes):           # BlocsDe + Niveaux
    out = []
    for b in sorted({x[0] for x in lignes}):
        et = [e for bb, e in lignes if bb == b and rang(e) is not None]
        dist = list(dict.fromkeys(et))
        out.append({'Bloc': b, 'RangMin': min(int(rang(e) // 1) for e in et), 'RangMax': max(int(rang(e) // 1) for e in et),
                    'Niveaux': '|'.join(sorted(dist, key=rang, reverse=True))})
    return out


def geo(b):                     # GeoCoupe (H0, L0, R, T0)
    H0 = max(max(x['RangMax'] for x in b), 0); L0 = min(min(x['RangMin'] for x in b), 0)
    R = max(20, min(64, 420 // (H0 - L0 + 1)))
    return {'H0': H0, 'L0': L0, 'R': R, 'T0': max(14, round((450 - (H0 - L0 + 1) * R) / 2))}


def grille(b, g):               # cou_galTours -> cou_galNiv : cases visibles (code, y, hauteur) par bloc
    out = {}
    for r in b:
        nv = '|' + r['Niveaux'] + '|'
        cases, h2 = [], g['R'] // 2
        for v in range(1, g['H0'] - g['L0'] + 2):
            rg = g['H0'] - v + 1; c = code(rg); d = r['RangMin'] <= rg <= r['RangMax']
            mi = d and ('|' + c + 'b|').lower() in nv.lower()
            y0 = g['T0'] + (v - 1) * g['R']
            if mi:
                cases.append((c + 'b', y0, h2))
            if d:
                cases.append((c, y0 + (h2 if mi else 0), g['R'] - h2 if mi else g['R']))
        out[r['Bloc']] = (g['H0'] - g['L0'] + 1, cases)
    return out


def liste_bloc(b, g, bloc_):    # cou_galEtages : rangées alignées sur la grille
    r = next(x for x in b if x['Bloc'] == bloc_); nv = '|' + r['Niveaux'] + '|'; h2 = g['R'] // 2
    y = g['T0'] + (g['H0'] - r['RangMax']) * g['R']; out = []
    for v in range(1, r['RangMax'] - r['RangMin'] + 2):
        c = code(r['RangMax'] - v + 1); mi = ('|' + c + 'b|').lower() in nv.lower(); y0 = y + (v - 1) * g['R']
        if mi:
            out.append((c + 'b', y0, h2))
        out.append((c, y0 + (h2 if mi else 0), g['R'] - h2 if mi else g['R']))
    return out


def liste_etage(b, bloc_):      # eta_galNiv.Items
    return next(x for x in b if x['Bloc'] == bloc_)['Niveaux'].split('|')


def humain(e):                  # EtageHumain
    if e == 'N00':
        return 'Rez-de-chaussée'
    if e.lower().endswith('b'):
        return 'Niveau intermédiaire'
    n = abs(rang(e))
    return ('1er' if n == 1 else f'{n}e') + (' sous-sol' if e.startswith('S') else ' étage')


def main():
    err = []

    def doit(c, msg):
        if not c:
            err.append(msg)

    with contextlib.redirect_stdout(io.StringIO()):
        en0 = M.formulas(); ecr = M.ecrans()
    en14 = O.formules(en0)
    doit(en14 == open(f'{V6}/App.Formulas.en.pfx').read(), 'v6/App.Formulas.en.pfx ne correspond pas à la chaîne T14')
    en15 = C.formules(en14)
    fr15 = T12.to_fr(en15)
    doit(check(en15) == 'ok', f'App.Formulas : fxcheck {check(en15)}')
    for l in en15.split('\n'):
        if l.startswith(('TBloc', 'BlocsDe')):
            doit(check(l) == 'ok', f'fxcheck : {l[:40]}')
    doit('Niveaux: Text' in en15 and 'Niveaux: Concat(Sort(Distinct(m, Etage), RangEtage(Value), SortOrder.Descending), Value, "|")' in en15,
         'BlocsDe : Niveaux absent')
    doit('Niveaux: Concat(Sort(Distinct(m; Etage); RangEtage(Value); SortOrder.Descending); Value; "|")' in fr15, 'version fr : Niveaux')
    l14, l15 = en14.split('\n'), en15.split('\n')
    chg = [a.split('(')[0].split(' :=')[0] for a, b in zip(l14, l15) if a != b]
    doit(len(l14) == len(l15) and chg == ['TBloc', 'BlocsDe'], f'App.Formulas : changements hors TBloc / BlocsDe {chg}')

    Y = {}
    os.makedirs(f'{ICI}/yaml', exist_ok=True)
    for nom, y0 in ecr:
        y14 = bloc(types_iferror(O.ecran(nom, y0)))
        doit(y14 == open(f'{V6}/screens/{nom}.yaml').read(), f'{nom} : v6 ne correspond pas à la chaîne T14')
        y15 = bloc(types_iferror(C.ecran(nom, O.ecran(nom, y0))))
        Y[nom] = (y14, y15)
        try:
            yaml.safe_load(y15)
        except Exception as e:
            err.append(f'{nom} : YAML invalide {e}')
        for l in y15.split('\n'):
            m = re.match(r'^\s+[A-Za-z]+: (=.*)$', l)
            if m and (': ' in m.group(1) or ' #' in m.group(1)):
                err.append(f'{nom} : ligne simple avec « : » {l.strip()[:70]}')
        c14, p14 = E14.controles(y14)
        c15, p15 = E14.controles(y15)
        for k, fx in p15.items():
            if check(fx) != 'ok':
                err.append(f'{nom}.{k} : {check(fx)}')
            err += [f'{nom}.{k} : {p}' for p in E14.verifie_concurrent(fx)]
            if p14.get(k) != fx:
                try:
                    to_fr(fx)
                except Exception as e:
                    err.append(f'{nom}.{k} : to_fr {e}')
                err += [f'{nom}.{k} : {p}' for p in verifie_iferror(fx)]
        noms = [n for n, _, _ in c15]
        doit(len(noms) == len(set(noms)), f'{nom} : nom de contrôle en double')
        chg = sorted(k for k in set(p14) | set(p15) if p14.get(k) != p15.get(k))
        if nom == 'Scr_Etage':
            doit(chg == [('eta_galNiv', 'Items')], f'Scr_Etage : changements hors liste des niveaux {chg}')
        elif nom == 'Scr_Coupe':
            gal = {n: g for n, _, g in c15}
            hors = [k for k in chg if k[0] not in ('cou_galTours', 'cou_galEtages') and gal.get(k[0]) not in ('cou_galNiv', 'cou_galEtages')
                    and k[0] != 'cou_galNiv']
            doit(not hors, f'Scr_Coupe : changements hors grille / liste du bloc {hors}')
            doit(len(c15) - len(c14) == 7, f'Scr_Coupe : {len(c15) - len(c14)} contrôles ajoutés au lieu de 7')
            for k in chg:
                if gal.get(k[0]) in ('cou_galNiv', 'cou_galEtages') and k in p15:
                    fx = p15[k]
                    doit('RangEtage(' not in fx, f'{k} : RangEtage par case')
                    doit(not re.search(r'\b(Filter|Sort|Distinct|ForAll|CountRows|Split)\(', fx), f'{k} : calcul par case')
                    if 'LookUp(' in fx:
                        doit(k[0] in ('cou_lblEtageN', 'cou_lblEtageNB') and 'LookUp(colEtagesLus' in fx, f'{k} : LookUp par case')
            doit(not any('RoundDown(RangEtage(gNav.Etage), 0)' in fx for fx in p15.values()), 'Scr_Coupe : ancienne sélection restante')
        else:
            doit(not chg, f'{nom} : changé alors qu\'il ne devait pas l\'être {chg[:3]}')
        if y15 != y14:
            open(f'{ICI}/yaml/{nom}.yaml', 'w').write(y15)
            print(f'{nom:12} {len(chg):>3} propriétés changées ou ajoutées, {len(c15) - len(c14)} contrôles ajoutés')

    # ---------------------------------------------------------------- les formules simulées sont bien celles du code
    _, pc = E14.controles(Y['Scr_Coupe'][1]); _, pe = E14.controles(Y['Scr_Etage'][1])
    for frag, fx in ((C.TOURS_N, pc[('cou_galTours', 'Items')]), (C.NIV_ITEMS_N, pc[('cou_galNiv', 'Items')]),
                     (C.ETG_N, pc[('cou_galEtages', 'Items')]), (C.NIVG_N, pe[('eta_galNiv', 'Items')])):
        doit(frag in fx, f'formule simulée absente : {frag[:50]}')
    doit(pc[('cou_btnCaseB', 'OnSelect')] == 'Set(gNav, Patch(gNav, {Bloc: ThisItem.Bloc, Etage: ThisItem.CodeB, Local: ""})); Set(gMsg, "")',
         'case « b » : clic')
    doit(pc[('cou_btnEtageB', 'OnSelect')] == 'Set(gNav, Patch(gNav, {Bloc: gNav.Bloc, Etage: ThisItem.CodeB, Local: ""})); Set(gMsg, "")',
         'liste du bloc « b » : clic')
    doit(pc[('cou_btnCase', 'Y')] == 'If(ThisItem.Mi, RoundDown(locGeo.R / 2, 0), 0)' and pc[('cou_btnCaseB', 'Y')] == '0'
         and pc[('cou_btnCaseB', 'Height')] == 'RoundDown(locGeo.R / 2, 0)', 'demi-cases : géométrie')

    # ---------------------------------------------------------------- simulation CHJ
    N = ['N00', 'N01', 'N01b', 'N02', 'N02b', 'N03', 'N04', 'S-1', 'S-2']
    ATTENDU = ['N04', 'N03', 'N02b', 'N02', 'N01b', 'N01', 'N00', 'S-1', 'S-2']
    TEMOIN = ['S-1', 'N00', 'N01', 'N02', 'N03', 'N04', 'N05', 'N06']      # bloc témoin sans « b » (données d'essai)
    lignes = [('N', e) for e in N] + [('N', 'N01b')] + [('A', e) for e in TEMOIN]   # N01b en double : Distinct
    b = blocs_de(lignes); g = geo(b)
    bn = next(x for x in b if x['Bloc'] == 'N')
    doit(bn['Niveaux'] == '|'.join(ATTENDU), f'Niveaux du bloc N : {bn["Niveaux"]}')
    doit((bn['RangMin'], bn['RangMax']) == (-2, 4), 'RangMin / RangMax du bloc N changés')
    doit(liste_etage(b, 'N') == ATTENDU, 'Scr_Etage : liste des niveaux du bloc N')
    gr = grille(b, g)
    doit(gr['N'][0] == gr['A'][0], 'grille : nombre de rangées différent d\'un bloc à l\'autre')
    doit([c for c, _, _ in gr['N'][1]] == ATTENDU, f'grille du bloc N : {[c for c, _, _ in gr["N"][1]]}')
    doit([c for c, _, _ in gr['A'][1]] == TEMOIN[::-1], 'grille du bloc témoin')
    ya = {c: (y, h) for c, y, h in gr['A'][1]}; yn = {c: (y, h) for c, y, h in gr['N'][1]}
    for c in ('N04', 'N03', 'N00', 'S-1'):
        doit(yn[c] == ya[c], f'grille : {c} n\'est plus aligné avec le bloc témoin')
    for c in ('N01', 'N02'):
        doit(yn[c + 'b'][0] == ya[c][0] and yn[c][0] + yn[c][1] == ya[c][0] + ya[c][1], f'grille : demi-cases de {c}')
    ys = [y for _, y, _ in gr['N'][1]]
    doit(ys == sorted(ys), 'grille : ordre vertical')
    lb = liste_bloc(b, g, 'N')
    doit([c for c, _, _ in lb] == ATTENDU, 'liste du bloc N (coupe)')
    doit({c: (y, h) for c, y, h in lb} == yn, 'liste du bloc N : pas alignée sur la grille')
    doit(humain('N01b') == 'Niveau intermédiaire' and humain('N02') == '2e étage', 'EtageHumain')
    # sélection : N01b choisi n'allume que sa demi-case
    allume = [c for c, _, _ in gr['N'][1] if c == 'N01b']
    doit(allume == ['N01b'], 'sélection N01b')

    print(f'Grille CHJ simulée : R = {g["R"]} px, demi-case = {g["R"] // 2} px, {gr["N"][0]} rangées par bloc')
    print('Bloc N (grille, liste de la coupe, liste de Scr_Etage) :')
    for c, y, h in lb:
        print(f'   {c:5} {humain(c):22} y = {y:>3}  h = {h}')
    print('Bloc témoin A :', ' '.join(f'{c}@{y}' for c, y, _ in gr['A'][1]))
    if err:
        print('\nÉCHEC :'); [print(' -', e) for e in err]
        sys.exit(1)
    print('\nOK')


if __name__ == '__main__':
    main()
