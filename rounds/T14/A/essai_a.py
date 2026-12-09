"""MIHA, T14, table A : essai du post-traitement optim_a.

Régénère en mémoire (miha_t13.formulas() et ecrans()), applique optim_a, puis vérifie :
  1. mêmes contrôles (noms, ordre) et mêmes propriétés visuelles (X, Y, Width, Height, Fill, Color, Text des libellés),
     sauf les Text explicitement réécrits (même rendu, autre calcul) ;
  2. fxcheck « ok » sur toutes les formules des écrans et d'App.Formulas ;
  3. Concurrent : pas deux branches qui affectent la même variable ou collection, pas d'UpdateContext dedans ;
  4. fraîcheur après écriture : invalidations présentes là où il faut ;
et imprime, écran par écran, LookUp( / Filter( / CountRows( / ForAll( avant / après et la taille des OnVisible,
puis une estimation (non mesurée) du nombre d'opérations des formules suspectes.
Usage : python3 rounds/T14/A/essai_a.py"""
import sys, re
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T13/A')
sys.path.insert(0, '/home/claude/norah/rounds/T14/A')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
import a_t13 as A
import optim_a as O
from fxcheck import check

VISU = ('X', 'Y', 'Width', 'Height', 'Fill', 'Color', 'Text')
# Text réécrits : même valeur affichée, calcul sur gLoc / colLocEtage au lieu de LookUp/Filter sur colLocaux
TEXT_REECRITS = {('Scr_Local', 'loc_lblTitre'), ('Scr_Local', 'loc_lblSousT'), ('Scr_Local', 'loc_lblListeT')}


def controles(y):
    """[(chemin, {prop: valeur})] dans l'ordre du YAML (valeurs |- sur une ligne, comme le générateur les écrit)."""
    lignes = y.split('\n'); out = []; pile = []
    for i, l in enumerate(lignes):
        m = re.match(r'^(\s+)- (\w+):\s*$', l)
        if m:
            ind = len(m.group(1))
            while pile and pile[-1][0] >= ind:
                pile.pop()
            pile.append((ind, m.group(2)))
            out.append((m.group(2), {}))
            continue
        m = re.match(r'^\s+(\w+):\s*(.*)$', l)
        if m and out:
            v = m.group(2)
            if v in ('|-', '|'):
                v = lignes[i + 1].strip()
            out[-1][1].setdefault(m.group(1), v)
    return out


def onvisible(y):
    l = y.split('\n')
    for i, x in enumerate(l):
        if x.strip().startswith('OnVisible:'):
            v = x.split(':', 1)[1].strip()
            return l[i + 1].strip() if v in ('|-', '|') else v
    return ''


def compte(y):
    return {k: y.count(k + '(') for k in ('LookUp', 'Filter', 'CountRows', 'ForAll')}


def args_haut(src, debut):
    """Arguments de premier niveau de l'appel dont la parenthèse ouvrante est à src[debut]."""
    prof, i, cur, out, n = 0, debut, [], [], len(src)
    while i < n:
        c = src[i]
        if c == '"':
            j = i + 1
            while j < n and not (src[j] == '"' and (j + 1 >= n or src[j + 1] != '"')):
                j += 2 if src[j] == '"' else 1
            cur.append(src[i:j + 1]); i = j + 1; continue
        if c == "'":
            j = src.find("'", i + 1)
            cur.append(src[i:j + 1]); i = j + 1; continue
        if c in '([{':
            prof += 1
            if prof == 1:
                i += 1; continue
        elif c in ')]}':
            prof -= 1
            if prof == 0:
                out.append(''.join(cur)); return out
        elif c == ',' and prof == 1:
            out.append(''.join(cur)); cur = []; i += 1; continue
        cur.append(c); i += 1
    return out


def verifie_concurrent(fx):
    pb = []
    for m in re.finditer(r'\bConcurrent\(', fx):
        branches = args_haut(fx, m.end() - 1)
        vus = {}
        for b in branches:
            if 'UpdateContext(' in b:
                pb.append('UpdateContext dans Concurrent')
            cibles = set(re.findall(r'\b(?:Set|ClearCollect|Collect|Clear|RemoveIf|UpdateIf|Patch)\((\w+)', b))
            for c in cibles:
                if c in vus:
                    pb.append(f'{c} affecté dans deux branches')
                vus[c] = 1
    return pb


def main():
    erreurs = []
    en0 = M.formulas(); en1 = O.formules(en0)
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en1) if b.strip() and not b.startswith('//')]
    ko = [b[:60] for b in blocs if check(b.rstrip().rstrip(';')) != 'ok']
    print('App.Formulas :', len(blocs), 'blocs, déséquilibrés :', ko or 'aucun', '| inchangé' if en0 == en1 else '| modifié')
    erreurs += ko
    print(f"\n{'écran':16} {'LookUp':>11} {'Filter':>11} {'CountRows':>11} {'ForAll':>11} {'OnVisible (car.)':>18}  fx")
    for nom, y0 in M.ecrans():
        y1 = O.ecran(nom, y0)
        c0, c1 = controles(y0), controles(y1)
        if [n for n, _ in c0] != [n for n, _ in c1]:
            erreurs.append(f'{nom} : liste des contrôles changée')
        for (n, p0), (_, p1) in zip(c0, c1):
            for k in VISU:
                if p0.get(k) != p1.get(k) and not (k == 'Text' and (nom, n) in TEXT_REECRITS):
                    erreurs.append(f'{nom}.{n}.{k} changé')
        fx = A._formules(y1)
        mauvais = [x[:80] for x in fx if check(x) != 'ok']
        erreurs += [f'{nom} : {m}' for m in mauvais]
        for x in fx:
            erreurs += [f'{nom} : {p}' for p in verifie_concurrent(x)]
        a, b = compte(y0), compte(y1)
        cell = lambda k: f'{a[k]:>4} → {b[k]:<4}'
        print(f"{nom:16} {cell('LookUp')} {cell('Filter')} {cell('CountRows')} {cell('ForAll')} "
              f"{len(onvisible(y0)):>7} → {len(onvisible(y1)):<7}  {'ok' if not mauvais else 'KO'}")
        if nom == 'Scr_Local':
            # appel réseau par visite : plus aucune lecture SharePoint dans la branche « déjà en mémoire »
            ov = onvisible(y1)
            assert 'If(gFicheCle = CleLocal(gNav) && DateDiff(gFicheQuand' in ov
            leger = ov.split('If(gFicheCle = CleLocal(gNav)', 1)[1].split(', Set(gCleLocal, CleLocal(gNav)); Set(gCleInfl, CleInfl(gCleLocal)); Set(gLoc, LookUp(colLocaux, Title = gCleLocal)); Set(gLocalID', 1)[0]
            assert "'" not in leger.replace("'Nom local'", ''), 'lecture SharePoint dans la branche légère'
            assert y1.count('Set(gEtageVu, k); Set(gFicheCle, "")') == 3
            for t in ('=colLocEtage', '=CountRows(colLocEtage)', "gLoc.'Nom local'"):
                assert t in y1, t
        if nom in ('Scr_Relire', 'Scr_Utilisation'):
            assert onvisible(y1).count('Set(gFicheCle, ""); Set(gInflCle, ""); Set(gLocEtageSig, "")') == 1, f'{nom} : invalidation absente'
        if nom == 'Scr_Relire':
            # Relire écrit puis revient avec gGarderSaisie à false : l'écran d'arrivée relit (clés vidées à l'entrée de Relire)
            assert y1.count('Set(gGarderSaisie, false); If(gRelire = "fiche", Navigate(Scr_Local') == 2
        if nom == 'Scr_Influences':
            assert 'If(gInflCle = gCleLocal && gInflLu && DateDiff(gInflQuand' in onvisible(y1)
            assert 'Set(gFicheCle, ""); Set(gMsg, "Journal écrit.")' in y1
            assert 'UpdateContext({locFam: ""})' in y1 and y1.count('locEdit: false') == y0.count('locEdit: false'), 'panneau : comportement changé'
        if nom == 'Scr_Elements':
            ov = onvisible(y1)
            assert 'If(gElemCle = gCleLocal && DateDiff(gElemQuand' in ov and 'Concurrent(' in ov
            assert y1.count('Set(gElemCle, ""); Set(gCleLocal, CleLocal(gNav));') == 1

    print('\nEstimation (non mesurée) des opérations élémentaires par formule suspecte.')
    print('Notations : L = lignes de colLocaux (≤ 3 000, plusieurs étages), E = locaux de l\'étage (201 à CHJ/A/N00),')
    print('R = lignes de colRefInfl (non mesuré), F = familles RGIE (17), C = cellules de la fiche (39), N = lignes de colElem.')
    est = [
        ('loc_galListe.Items (clic liste : gNav change)', 'L + E·log E, puis rendu de E lignes', 'aucune (colLocEtage inchangé sur le même étage)'),
        ('loc_lblListeT.Text', 'L', '1 (CountRows d\'une collection)'),
        ('loc_lblTitre + loc_lblSousT', '4 × L', '0 (gLoc)'),
        ('colInflAff (ForAll familles)', 'F × (5R + 2) ≈ 85R', 'F × (|colInfl| + R) ; 4R + 3R une fois par session (colRefFam)'),
        ('colFiche (clic liste)', 'ClearCollect de C lignes + 4 Choices() : galerie reconstruite (C × 12 contrôles)', 'UpdateIf en place de C lignes, 0 Choices()'),
        ('lectures réseau, clic liste', '1 LookUp projet séquentiel + Concurrent(5)', 'Concurrent(7) (projet en parallèle)'),
        ('lectures réseau, Influences → Local (même local, < 10 min)', 'PRISME(0) + Concurrent(5) + projet', '0'),
        ('lectures réseau, Local → Influences', '1 (colInfl) + F × (5R + 2)', '0 lecture, F remises à zéro (UpdateIf)'),
        ('lectures réseau, Local → Éléments (1re fois)', '1 + 5 séquentielles + HEL-Element entier', 'Concurrent(6) ; colElem déjà en mémoire'),
        ('lectures réseau, Local → Éléments (ensuite)', '1 (colElem)', '0'),
    ]
    for f, avant, apres in est:
        print(f'  - {f} : avant {avant} ; après {apres}')

    print('\nRésultat :', 'OK' if not erreurs else f'{len(erreurs)} problème(s)')
    for e in erreurs[:20]:
        print('  ', e)
    return 0 if not erreurs else 1


if __name__ == '__main__':
    sys.exit(main())
