"""MIHA, T14, essai de la fusion F (optim.py).

Régénère en mémoire (miha_t13.formulas() et ecrans()), applique optim.py, puis vérifie :
  1. mêmes contrôles (noms, ordre, type) et mêmes propriétés ;
  2. propriétés visuelles identiques, sauf une liste fermée de formules réécrites (même valeur affichée, autre calcul) ;
  3. fxcheck « ok » sur toutes les formules (écrans, App.Formulas) et conversion française sans erreur ;
  4. Concurrent : aucune variable ou collection affectée dans deux branches, aucun UpdateContext dedans ;
  5. caches et invalidations présents (fraîcheur après écriture), panneau d'Influences inchangé ;
puis imprime les compteurs par écran et une ESTIMATION (non mesurée) des opérations recalculées quand on clique
un autre local du même étage (lignes de galerie × taille de la collection parcourue, tailles supposées).
Usage : python3 rounds/T14/F/essai.py
"""
import io, os, re, sys, contextlib
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
from fxcheck import check
from fx_fr import to_fr
import optim as O

VISU = ('X', 'Y', 'Width', 'Height', 'Fill', 'Color', 'Text', 'Visible', 'Size', 'FontWeight', 'BorderColor', 'Image',
        'TemplateFill', 'Items', 'Italic', 'Align', 'Tooltip')
# formules visuelles réécrites : même valeur affichée, calcul plus léger (justification dans NOTES.md)
REECRITES = {
    ('Scr_Local', 'loc_lblTitre', 'Text'), ('Scr_Local', 'loc_lblSousT', 'Text'), ('Scr_Local', 'loc_lblListeT', 'Text'),
    ('Scr_Local', 'loc_galListe', 'Items'), ('Scr_Local', 'loc_lblLNum', 'Text'), ('Scr_Local', 'loc_lblVal', 'Text'),
    ('Scr_Local', 'loc_lblVal', 'Color'), ('Scr_Local', 'loc_rectRempli', 'Width'), ('Scr_Local', 'loc_rectRempli', 'Visible'),
    ('Scr_Local', 'loc_lblAction', 'Text'),
    ('Scr_Influences', 'inf_rectLSep', 'Fill'), ('Scr_Influences', 'inf_lblDom', 'Visible'), ('Scr_Influences', 'inf_lblFeuilleT', 'Text'),
    ('Scr_Influences', 'inf_lblFeuilleS', 'Text'), ('Scr_Influences', 'inf_imgRadio', 'Image'), ('Scr_Influences', 'inf_lblVTag', 'Text'),
    ('Scr_Influences', 'inf_lblAction', 'Text'),
    ('Scr_FicheInfl', 'fic_rectSep', 'Fill'), ('Scr_FicheInfl', 'fic_lblC0', 'Text'),
    ('Scr_Elements', 'ele_galVoisins', 'Items'), ('Scr_Utilisation', 'uti_ddTous', 'Items'),
    ('Scr_Etage', 'eta_galLocaux', 'Items'), ('Scr_Etage', 'eta_lblPied', 'Text'), ('Scr_Etage', 'eta_lblServS', 'Text'),
    ('Scr_Etage', 'eta_galServices', 'Items'), ('Scr_Etage', 'eta_lblLu', 'Text'), ('Scr_Etage', 'eta_lblListeT', 'Text'),
    ('Scr_Etage', 'eta_lblListeD', 'Text'), ('Scr_Etage', 'eta_lblListeD', 'Color'),
}

# ---------------------------------------------------------------- estimation (tailles supposées, non mesurées)
TAILLE = {'colLocaux': 3000, 'colFiche': 39, 'colRub': 6, 'colInflAff': 17, 'colFamRef': 17, 'colRefInfl': 120, 'colInfl': 17,
          'colElem': 30, 'colElAff': 30, 'colElCodes': 124, 'colEtagesLus': 10, 'colSites': 50, 'colPoles': 10, 'colBU': 402,
          'colPrisme': 500, 'colHist': 20, 'colJournal': 20, 'colHelDet': 5, 'colSel': 5, 'colRech': 0, 'MenuMetiers': 8,
          'gBlocs': 8, 'colGar': 100, 'colElFich': 130, 'colIdx': 0}
LIGNES = {'loc_galListe': 201, 'eta_galLocaux': 201, 'loc_galFiche': 39, 'loc_galHist': 20, 'inf_galFam': 17, 'fic_galLignes': 17,
          'inf_galVal': 8, 'eta_galServices': 20, 'ele_galCartes': 30, 'ele_galVoisins': 10, 'ele_galDet': 20}
CLIC = r'\b(gNav|gCleLocal|gCleInfl|gLocalID|gProjetID|gProjet|gLoc|colInfl|colElem|colJournal|colHelDet|colFiche|colRub|colInflAff|colHist|gElemCle)\b'
SCAN = re.compile(r'\b(Filter|LookUp|CountIf|CountRows|Sum|Min|Max|Distinct|SortByColumns|Sort|AddColumns|ForAll)\(\s*([A-Za-z_]+)')


def controles(y):
    """[(nom, type, galerie parente)] dans l'ordre, et {(contrôle, prop): formule}."""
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


def args_haut(src, debut):
    """Arguments de premier niveau de l'appel dont la parenthèse ouvrante est à src[debut] (repris d'essai_a)."""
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
        vus = set()
        for b in args_haut(fx, m.end() - 1):
            if 'UpdateContext(' in b:
                pb.append('UpdateContext dans Concurrent')
            for c in set(re.findall(r'\b(?:Set|ClearCollect|Collect|Clear|RemoveIf|UpdateIf|Patch)\((\w+)', b)):
                if c in vus:
                    pb.append(f'{c} affecté dans deux branches')
                vus.add(c)
    return pb


def cout(fx):
    return sum(TAILLE.get(c, 0) for _, c in SCAN.findall(fx))


def cout_clic(y):
    ctl, props = controles(y)
    gal = {n: g for n, _, g in ctl}
    total, detail = 0, []
    for (c, p), fx in props.items():
        if p.startswith('On') or not re.search(CLIC, fx):
            continue
        if p == 'Items':
            n = cout(fx) + LIGNES.get(c, 1)
        else:
            lig = LIGNES.get(gal.get(c), 1)
            n = (cout(fx) + 1) * lig
        total += n
        if n >= 1000:
            detail.append((n, f'{c}.{p}'))
    return total, sorted(detail, reverse=True)


def compte(y):
    return {k: y.count(k + '(') for k in ('LookUp', 'Filter', 'CountRows', 'ForAll')}


def main():
    err = []
    with contextlib.redirect_stdout(io.StringIO()):
        en0 = M.formulas(); ecr = M.ecrans()
    en1 = O.formules(en0)
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en1) if b.strip() and not b.startswith('//')]
    err += [f'App.Formulas : {b[:60]}' for b in blocs if check(b.rstrip().rstrip(';')) != 'ok']
    print(f'{"écran":16} {"LookUp":>9} {"Filter":>9} {"CountRows":>9} {"ForAll":>9} {"OnVisible":>13} {"clic local (est.)":>20}')
    t0 = t1 = 0; det = []; Y = {}
    for nom, y0 in ecr:
        y1 = O.ecran(nom, y0); Y[nom] = (y0, y1)
        c0, p0 = controles(y0); c1, p1 = controles(y1)
        if [(n, t) for n, t, _ in c0] != [(n, t) for n, t, _ in c1]:
            err.append(f'{nom} : contrôles changés')
        if set(p0) != set(p1):
            err.append(f'{nom} : propriétés ajoutées / retirées {sorted(set(p0) ^ set(p1))[:4]}')
        for k in p1:
            if p0.get(k) != p1[k]:
                if k[1] in VISU and (nom,) + k not in REECRITES:
                    err.append(f'{nom}.{k[0]}.{k[1]} : propriété visuelle changée hors liste')
                try:
                    to_fr(p1[k])
                except Exception as e:
                    err.append(f'{nom}.{k} : to_fr {e}')
            r = check(p1[k])
            if r != 'ok':
                err.append(f'{nom}.{k} : {r}')
            err += [f'{nom}.{k} : {p}' for p in verifie_concurrent(p1[k])]
        a, b = compte(y0), compte(y1)
        ov0 = next((v for (c, p), v in p0.items() if p == 'OnVisible'), ''); ov1 = next((v for (c, p), v in p1.items() if p == 'OnVisible'), '')
        k0, d0 = cout_clic(y0); k1, d1 = cout_clic(y1)
        t0 += k0; t1 += k1
        det += [(n, nom, f, 'avant') for n, f in d0[:3]] + [(n, nom, f, 'après') for n, f in d1[:3]]
        print(f'{nom:16} ' + ' '.join(f'{a[k]:>4}→{b[k]:<4}' for k in a) + f' {len(ov0):>6}→{len(ov1):<6} {k0:>9}→{k1:<9}')

    # ---- caches, invalidations, panneau
    def doit(cond, msg):
        if not cond:
            err.append(msg)
    l0, l1 = Y['Scr_Local']
    _, pl = controles(l1)
    ov = pl[('Scr_Local', 'OnVisible')]
    doit('If(gFicheCle = CleLocal(gNav) && gInflCle = CleLocal(gNav) && DateDiff(gFicheQuand' in ov, 'Local : cache de fiche absent (ou D1 absent)')
    leger = ov.split('If(gFicheCle = CleLocal(gNav)', 1)[1].split('Set(gLocalID', 1)[0]
    doit("'" not in leger.replace("'Nom local'", '').replace("'Modifié'", ''), 'Local : lecture SharePoint dans la branche légère')
    # C1 (garde-fou) : chemin rapide refusé si 'Modifié' a bougé dans colLocaux ; gFicheMod posé avec gFicheCle (×3)
    doit("LookUp(colLocaux, Title = CleLocal(gNav), 'Modifié') = gFicheMod" in leger, 'C1 : garde-fou gFicheMod absent de la condition')
    doit(l1.count("Set(gFicheMod, gLoc.'Modifié'); Set(gFicheCle, If(") == 3, 'C1 : gFicheMod non posé (×3)')
    # M1 : projet lu avec sa clé ; clé exigée pour poser gFicheCle
    doit(l1.count('Set(gProjCle, gCleLocal), Set(gProjet, Blank()); Set(gProjCle, ""))') == 3 and l1.count('Set(gHelCle, ""); Set(gProjCle, "")') == 3
         and l1.count('gProjCle = gCleLocal && gInflLu, gCleLocal') == 3, 'M1 : gProjCle incomplet')
    # I1 : Actualiser remet gLoc à jour et reconstruit la fiche par le chemin lent, voile refermé avant Select
    bc = pl[('loc_btnCharger', 'OnSelect')]
    doit('Set(gFicheCle, ""); Set(gLoc, LookUp(colLocaux, Title = gCleLocal))' in bc, 'I1 : gLoc non reposé par Actualiser')
    doit(bc.endswith('Set(gCharge, ""); Select(loc_btnExtra)') and bc.count('Set(gCharge, "")') == 1
         and bc.find('Set(gFicheCle, "")') < bc.find('Select(loc_btnExtra)'), 'I1 : Select(loc_btnExtra) ou voile mal placé')
    doit(l1.count('Set(gEtageVu, k); Set(gFicheCle, "")') == 3, 'Local : invalidation par relecture d\'étage (×3)')
    doit(l1.count('If(gEtageVu <> ') == 2, 'Local : gEtageVu non posé étage en cache')
    doit(l1.count('ClearCollect(colRub,') == 3, 'Local : colRub doit suivre les 3 chaînes de colFiche')
    for ch in ('UpdateIf(colFiche, typ <> "titre"', 'ClearCollect(colFiche,'):
        # chaque construction ou mise à jour de colFiche (v) est suivie de colRub dans la même chaîne
        for m in re.finditer(re.escape(ch), l1):
            suite = l1[m.start():]
            doit(suite.find('ClearCollect(colRub,') < suite.find('ClearCollect(colInflAff,'), f'Local : colRub absent après {ch}')
    doit('colLocEtage' not in l1 and 'gLocEtageSig' not in l1, 'Local : A2 (colLocEtage) doit être absent')
    doit('StartsWith(Title, gEtageVu)' in pl[('loc_galListe', 'Items')], 'Local : liste de gauche pas sur gEtageVu')
    doit(l1.count(O.OPTS) == 3 and l1.count('Concat(Choices(') == 12 and l1.count('opts: gOpts.typ') == 3,
         'Local : Choices doivent passer par gOpts (posé une fois par session)')
    for nom in ('Scr_Relire', 'Scr_Utilisation'):
        _, p = controles(Y[nom][1])
        doit(next(v for (c, q), v in p.items() if q == 'OnVisible').count(O.INVALIDE) == 1, f'{nom} : invalidation absente')
    doit(Y['Scr_Relire'][1].count('Set(gGarderSaisie, false); If(gRelire = "fiche", Navigate(Scr_Local') == 2, 'Relire : retour modifié')
    i0, i1 = Y['Scr_Influences']
    doit('If(gInflCle = gCleLocal && gInflLu && DateDiff(gInflQuand, Now(), TimeUnit.Minutes) < 10' in i1, 'Influences : A6 absent')
    doit('Set(gFicheCle, ""); Set(gMsg, "Journal écrit.")' in i1, 'Influences : invalidation du journal absente')
    doit('UpdateContext({locFam: ""})' in i1 and i1.count('locEdit: false') == i0.count('locEdit: false'), 'Influences : panneau changé')
    doit(i1.count(O.FAM_PREP) == 2 and l1.count(O.FAM_PREP) == 3, 'colFamRef : une seule source de texte')
    et1 = Y['Scr_Etage'][1]
    doit(et1.count('Set(gEtageVu, k); Set(gFicheCle, "")') == 3, 'C1 : relecture d\'étage sur Scr_Etage sans invalidation (×3)')
    doit(et1.count('Set(gCleEtage, k); Set(gEtageVu, k);') == 3, 'M2 : gEtageVu non posé au début de la lecture (×3)')
    e1 = Y['Scr_Elements'][1]
    _, pe = controles(e1)
    doit('Set(gElemCle, gCleLocal); Set(gElemQuand, Now())' in pe[('ele_lblVoisin', 'OnSelect')], 'D2 : le voisin ne pose pas sa clé')
    doit('If(gElemCle = gCleLocal && DateDiff(gElemQuand, Now(), TimeUnit.Minutes) < 10' in e1 and 'Concurrent(' in e1, 'Éléments : A5/A6 absents')
    for nom in ('Scr_Local', 'Scr_Etage', 'Scr_Coupe'):
        doit('Set(gBlocs, BlocsDe' in Y[nom][1] and Y[nom][1].count('If(gBlocsCle <>') == 2, f'{nom} : B3 absent')

    print(f'\nclic sur un autre local, tous écrans chargés (estimation, tailles supposées) : {t0} → {t1} opérations')
    for n, nom, f, q in sorted(det, reverse=True)[:12]:
        print(f'  {q:5} {n:>7}  {nom}.{f}')
    L, F, R, I = TAILLE['colLocaux'], TAILLE['colFamRef'], TAILLE['colRefInfl'], TAILLE['colInfl']
    print(f'chaîne du clic : LookUp(colLocaux) 9 × {L} → 1 × {L} ; colInflAff {F * (3 * R + I) + R} → {F * (I + R)} ; '
          'colFiche : ClearCollect de 39 cellules + 4 Choices → 2 UpdateIf en place + colRub (6 lignes)')
    print('\nRésultat :', 'OK' if not err else f'{len(err)} problème(s)')
    for e in err[:25]:
        print('  ', e)
    return 0 if not err else 1


if __name__ == '__main__':
    sys.exit(main())
