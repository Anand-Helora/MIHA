"""Essai de la table B : régénère en mémoire (miha_t13), applique optim_b, vérifie et compte.

Vérifie : mêmes contrôles (noms, ordre, type) ; mêmes propriétés visuelles hors formules modifiées ;
fxcheck « ok » sur toutes les formules (écrans et App.Formulas) ; formule française convertible.
Imprime : compteurs LookUp( / Filter( / CountRows( / ForAll( par écran avant / après, taille des OnVisible,
puis une ESTIMATION (non mesurée) du nombre d'opérations recalculées quand on clique un autre local
du même étage dans la liste de Scr_Local (lignes de galerie × taille de la collection parcourue).
Rien n'est écrit sur disque.
"""
import io, os, re, sys, contextlib
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
from fxcheck import check
from fx_fr import to_fr
import optim_b as B

VISUEL = ('X', 'Y', 'Width', 'Height', 'Fill', 'Color', 'Text', 'Visible', 'Size', 'FontWeight', 'BorderColor',
          'Image', 'TemplateFill', 'Items', 'DisplayMode', 'Italic', 'Align', 'Tooltip', 'AccessibleLabel')

# ---------------------------------------------------------------- hypothèses de taille (non mesurées, à remplacer par des relevés)
TAILLE = {'colLocaux': 3000, 'colFiche': 39, 'colInflAff': 17, 'colFamRef': 17, 'colRefInfl': 120, 'colInfl': 17,
          'colElem': 30, 'colElAff': 30, 'colElCodes': 124, 'colEtagesLus': 10, 'colSites': 50, 'colPoles': 10, 'colBU': 402,
          'colPrisme': 500, 'colHist': 20, 'colJournal': 20, 'colHelDet': 5, 'colSel': 5, 'colRech': 0, 'MenuMetiers': 8,
          'gBlocs': 8, 'colGar': 100, 'colElFich': 130, 'colIdx': 0}
LIGNES = {'loc_galListe': 201, 'eta_galLocaux': 201, 'loc_galFiche': 39, 'loc_galHist': 20, 'inf_galFam': 17, 'fic_galLignes': 17,
          'inf_galVal': 8, 'eta_galServices': 20, 'ele_galCartes': 30, 'ele_galVoisins': 10, 'ele_galDet': 20}
# variables et collections modifiées par un clic sur un autre local (loc_btnL -> loc_btnExtra)
CLIC = r'\b(gNav|gCleLocal|gCleInfl|gLocalID|gProjetID|gProjet|gLoc|colInfl|colElem|colJournal|colHelDet|colFiche|colInflAff|colHist|gElemCle)\b'
SCAN = re.compile(r'\b(Filter|LookUp|CountIf|CountRows|Sum|Min|Max|Distinct|SortByColumns|Sort|AddColumns|ForAll)\(\s*([A-Za-z_]+)')


def controles(y):
    """[(nom, type, galerie_parente)] dans l'ordre, et {(nom, prop): formule}."""
    out, props, pile, cur = [], {}, [], None
    lignes = y.split('\n'); i = 0
    while i < len(lignes):
        ln = lignes[i]; ind = len(ln) - len(ln.lstrip())
        m = re.match(r'^(\s+)- ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            while pile and pile[-1][0] >= ind:
                pile.pop()
            cur = m.group(2)
            typ = lignes[i + 1].strip().split(':', 1)[1].strip() if i + 1 < len(lignes) and 'Control:' in lignes[i + 1] else ''
            gal = next((n for _, n, t in reversed(pile) if t.startswith('Gallery')), None)
            out.append((cur, typ, gal)); pile.append((ind, cur, typ)); i += 1; continue
        m = re.match(r'^  ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            cur = m.group(1); i += 1; continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*=(.*)$', ln)
        if m:
            props[(cur, m.group(2))] = m.group(3); i += 1; continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*\|-?$', ln)
        if m:
            j = i + 1; buf = []
            while j < len(lignes) and lignes[j].strip() and len(lignes[j]) - len(lignes[j].lstrip()) > ind:
                buf.append(lignes[j].strip()); j += 1
            props[(cur, m.group(2))] = ' '.join(buf)[1:]; i = j; continue
        i += 1
    return out, props


def cout(fx):
    """Opérations estimées pour une évaluation : somme des tailles des collections parcourues."""
    return sum(TAILLE.get(c, 0) for _, c in SCAN.findall(fx))


def cout_clic(y):
    """Formules réactives (hors On…) qui dépendent de ce que change un clic sur un local, × lignes de galerie."""
    ctl, props = controles(y)
    gal = {n: g for n, _, g in ctl}
    total, detail = 0, []
    for (c, p), fx in props.items():
        if p.startswith('On') or not re.search(CLIC, fx):
            continue
        if p == 'Items':                        # Items : un calcul, puis toutes les lignes sont redessinées
            n = cout(fx) + LIGNES.get(c, 1)
        else:                                   # propriété d'un modèle de galerie : un calcul par ligne
            lignes = LIGNES.get(gal.get(c), 1)
            n = (cout(fx) + 1) * lignes
        total += n
        if n >= 1000:
            detail.append((n, f'{c}.{p}'))
    return total, sorted(detail, reverse=True)


def compte(y):
    return {k: y.count(k + '(') for k in ('LookUp', 'Filter', 'CountRows', 'ForAll')}


def onvisible(y):
    _, props = controles(y)
    return next((len(v) for (c, p), v in props.items() if p == 'OnVisible'), 0)


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        en0 = M.formulas()
        ecr = M.ecrans()
    en1 = B.formules(en0)
    ok = True
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en1) if b.strip() and not b.startswith('//')]
    mauvais = [b[:60] for b in blocs if check(b.rstrip().rstrip(';')) != 'ok']
    if mauvais:
        ok = False; print('App.Formulas déséquilibrée :', mauvais[:3])
    print(f'{"écran":16} {"LookUp":>9} {"Filter":>9} {"CountRows":>9} {"ForAll":>9} {"OnVisible":>13} {"clic local (est.)":>22}')
    tot0 = tot1 = 0; details = []
    for nom, y0 in ecr:
        y1 = B.ecran(nom, y0)
        c0, p0 = controles(y0); c1, p1 = controles(y1)
        if c0 != c1:
            ok = False; print(nom, ': contrôles différents')
        if set(p0) != set(p1):
            ok = False; print(nom, ': propriétés différentes', set(p0) ^ set(p1))
        modif = {k for k in p0 if p0[k] != p1.get(k)}
        for k in p1:
            r = check(p1[k])
            if r != 'ok':
                ok = False; print(nom, k, r)
            if k in modif:
                try:
                    to_fr(p1[k])
                except Exception as e:  # pragma: no cover
                    ok = False; print(nom, k, 'to_fr :', e)
        # propriétés visuelles : constantes inchangées ; formules visuelles modifiées listées pour revue
        for k in modif:
            if k[1] in VISUEL and '=' not in p0[k][:1] and not re.search(r'[A-Za-z]\(|ThisItem|gNav|LookUp', p0[k]):
                ok = False; print(nom, k, 'propriété visuelle constante modifiée')
        n0, n1 = compte(y0), compte(y1)
        k0, d0 = cout_clic(y0); k1, d1 = cout_clic(y1)
        tot0 += k0; tot1 += k1
        details += [(n, nom, f, 'avant') for n, f in d0[:4]] + [(n, nom, f, 'après') for n, f in d1[:4]]
        print(f'{nom:16} ' + ' '.join(f'{n0[k]:>4}→{n1[k]:<4}' for k in n0) + f' {onvisible(y0):>6}→{onvisible(y1):<6} {k0:>10}→{k1:<10}'
              + (f'  ({len(modif)} formules)' if modif else ''))
    print(f'\nclic sur un autre local, tous écrans chargés (estimation, tailles supposées) : {tot0} → {tot1} opérations')
    print('formules les plus coûteuses (≥ 1 000 op. estimées) :')
    for n, nom, f, q in sorted(details, reverse=True)[:16]:
        print(f'  {q:5} {n:>8}  {nom}.{f.split(".")[0]}.{f.split(".")[1]}')
    # chaîne du clic (loc_btnExtra) : construction de colInflAff et lectures de colLocaux
    F, R, I = TAILLE['colFamRef'], TAILLE['colRefInfl'], TAILLE['colInfl']
    print(f'colInflAff par local : avant {F} × (Filter {R} + Min(Filter {R}) + LookUp {R} + LookUp {I}) + Distinct {R} = {F * (3 * R + I) + R} ; '
          f'après (colFamRef en cache) {F} × (LookUp {I} + LookUp {R}) = {F * (I + R)}')
    L = TAILLE['colLocaux']
    print(f'LookUp(colLocaux) par changement de local (fiche, titre, sous-titre, ID, projet) : avant 9 × {L} = {9 * L} ; après 1 × {L} = {L}')
    print('RÉSULTAT :', 'ok' if ok else 'ÉCHEC')
    return ok


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
