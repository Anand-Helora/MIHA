"""MIHA, T20, table B : essai du lot 1 du module Projets (garde, menus, Scr_Projets, Scr_ProjParam).

0. Sans T20, la régénération en mémoire (chaîne de tools/miha_t16.py) redonne exactement v8/ (14 écrans, App.Formulas en et fr) :
   contrôlé dans un processus à part (les outils non modifiés), avant d'appliquer patch_tools.py.
1. patch_tools.py s'applique (chaque remplacement compté) ; la garde régénérée est identique octet pour octet au rendu de référence
   rounds/T17/C/garde_6_noeuds_pas30.svg ; 6 nœuds de -75° à +75° par pas de 30°, Projets en (943, 658).
2. YAML valide ; fxcheck sur toutes les formules ; to_fr sur les formules nouvelles ou modifiées et sur App.Formulas ; bloc |- partout.
3. Noms de contrôles uniques dans l'appli ; noms nouveaux libres ; fonctions appelées connues (Power Fx ou App.Formulas) ;
   variables lues posées quelque part ; icônes demandées présentes.
4. IfError : les deux branches rendent le même type ; Concurrent : ni UpdateContext ni double affectation.
5. Écrans existants : seuls changent le rail (hauteur 384, séparateur à l'ordre 7, choix Projets) et la garde (6 nœuds, départ
   vers le dernier nœud choisi) ; App.Formulas : seuls GardeImg, MenuMetiers, Emblemes, IcoTab et la section T20 changent.
6. Menus : 8 entrées, Projets à l'ordre 6 (groupe 1, Site false, Pret true), séparateur avant l'ordre 7, galeries de 384.
7. Navigation : aucune vers un écran inexistant ; Projets ne touche pas gNav (formules et simulation) ; aucune écriture hors de
   Scr_ProjParam ; Patch seulement sur « MIHA - Paramètres » (colonne Valeur) ; aucune lecture de « Liste des projets ».
8. Accessibilité : AccessibleLabel et TabIndex sur tout ce qui se clique, focus visible, un titre de niveau 1 par écran.
9. Simulation (pfx.py exécute les formules générées sur la liste décrite dans donnees_b.py) : lecture, affichages, groupes, droits,
   saisie de chaque type, refus, enregistrement, conflit, échec d'écriture (valeur précédente rétablie), échec de lecture, liste
   vide, lignes inconnues, rail du module, rail des écrans existants, nœud Projets de la garde ; textes qui tiennent dans leur cadre.
Usage : python3 -B rounds/T20/B/essai_b.py     (doit finir par « Résultat : OK »)
        python3 -B rounds/T20/B/essai_b.py --ecrire   (écrit rounds/T20/B/sortie/ : App.Formulas et écrans nouveaux ou changés)"""
import contextlib
import importlib.util
import io
import json
import math
import os
import re
import subprocess
import sys
import urllib.parse

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/home/claude/norah/tools'
V8 = '/home/claude/norah/v8'
REF_GARDE = '/home/claude/norah/rounds/T17/C/garde_6_noeuds_pas30.svg'
sys.path.insert(0, ICI)
sys.path.insert(1, TOOLS)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


# ====================================================================== 0. base (processus à part, outils non modifiés)
def base():
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t16 as M16
        M, O, C, F, T = M16.M, M16.O, M16.C, M16.F, M16.T
        en = M16.T16.formules(F.formules(C.formules(O.formules(M.formulas()))))
        ecr = M.ecrans()
        out = [(nom, M16.bloc(M16.resume_unique(nom, M16.T16.ecran(nom, F.ecran(nom, C.ecran(nom, M16.types_iferror(nom, O.ecran(nom, y))))))))
               for nom, y in ecr] + [(nom, M16.bloc(y)) for nom, y in M16.T16.nouveaux()]
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
    res = {'en': en == lit(f'{V8}/App.Formulas.en.pfx'), 'fr': T.to_fr(en) == lit(f'{V8}/App.Formulas.fr.pfx'),
           'ecrans': {nom: y == lit(f'{V8}/screens/{nom}.yaml') for nom, y in out},
           'v8': sorted(f[:-5] for f in os.listdir(f'{V8}/screens'))}
    print(json.dumps(res))


# ====================================================================== génération T20 (outils modifiés en mémoire)
_GEN = {}


def genere():
    if _GEN:
        return _GEN['en'], _GEN['ecr'], _GEN['M16'], _GEN['B']
    import patch_tools as PT
    PT.installe()
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t16 as M16
        import t20_b as B
        M, O, C, F = M16.M, M16.O, M16.C, M16.F
        en = B.formules(M16.T16.formules(F.formules(C.formules(O.formules(M.formulas())))))
        ecr = {}
        for nom, y in M.ecrans():
            ecr[nom] = M16.bloc(B.ecran(nom, M16.resume_unique(nom, M16.T16.ecran(nom, F.ecran(nom, C.ecran(nom, M16.types_iferror(nom, O.ecran(nom, y))))))))
        for nom, y in M16.T16.nouveaux() + B.nouveaux():
            ecr[nom] = M16.bloc(y)
    _GEN.update(en=en, ecr=ecr, M16=M16, B=B)
    return en, ecr, M16, B


# ====================================================================== outils de lecture
def args_haut(src, debut):
    """Arguments de premier niveau de l'appel dont la parenthèse ouvrante est à src[debut]."""
    prof, i, cur, out, n = 0, debut, [], [], len(src)
    while i < n:
        c = src[i]
        if c == '"':
            j = i + 1
            while j < n and not (src[j] == '"' and (j + 1 >= n or src[j + 1] != '"')):
                j += 2 if src[j] == '"' else 1
            cur.append(src[i:j + 1])
            i = j + 1
            continue
        if c == "'":
            j = src.find("'", i + 1)
            cur.append(src[i:j + 1])
            i = j + 1
            continue
        if c in '([{':
            prof += 1
            if prof == 1:
                i += 1
                continue
        elif c in ')]}':
            prof -= 1
            if prof == 0:
                out.append(''.join(cur))
                return out
        elif c == ',' and prof == 1:
            out.append(''.join(cur))
            cur = []
            i += 1
            continue
        cur.append(c)
        i += 1
    return out


def chaine(branche):
    """Morceaux d'une chaîne a; b; c au premier niveau."""
    parts, prof, cur, q = [], 0, '', None
    for c in branche:
        if q:
            cur += c
            q = None if c == q else q
            continue
        if c in '"\'':
            q = c
        elif c in '([{':
            prof += 1
        elif c in ')]}':
            prof -= 1
        elif c == ';' and prof == 0:
            parts.append(cur)
            cur = ''
            continue
        cur += c
    return [p.strip() for p in parts + [cur] if p.strip()]


def sp(s):
    """Texte affiché, espaces insécables (guillemets) ramenés à des espaces."""
    return (s or '').replace('\u00a0', ' ')


def type_fin(branche):
    s = chaine(branche)[-1]
    if re.match(r"^DataSourceInfo\('[^']+', DataSourceInfo\.EditPermission\)$", s):
        return 'booléen'
    if re.match(r'^(Set|Navigate|Select|Reset|UpdateContext|Launch|true|false)\b', s):
        return 'booléen'
    if re.match(r'^(Clear|ClearCollect|Collect|RemoveIf|UpdateIf|Patch)\(', s):
        return 'table'
    if re.match(r'^(With|If)\(', s):
        nom = s[:s.index('(')]
        a = args_haut(s, len(nom))
        if nom == 'With':
            return type_fin(a[1])
        ty = {type_fin(x) for i, x in enumerate(a) if (i % 2 == 1 or i == len(a) - 1) and x.strip()}
        return ty.pop() if len(ty) == 1 else 'mélangé:' + ','.join(sorted(ty))
    if re.match(r'^IfError\(', s):
        a = args_haut(s, len('IfError'))
        ty = {type_fin(x) for x in a[:2]}
        return ty.pop() if len(ty) == 1 else 'mélangé'
    return 'autre:' + s[:30]


def ctl_props(y):
    """[(nom, type, galerie parente)] et {(contrôle, prop): formule sans « = »} (format Studio, bloc |- compris)."""
    out, props, pile, cur = [], {}, [], None
    lignes = y.split('\n')
    i = 0
    while i < len(lignes):
        ln = lignes[i]
        ind = len(ln) - len(ln.lstrip())
        m = re.match(r'^(\s+)- ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            while pile and pile[-1][0] >= ind:
                pile.pop()
            cur = m.group(2)
            typ = lignes[i + 1].strip().split(':', 1)[1].strip() if 'Control:' in lignes[i + 1] else ''
            gal = next((n for _, n, t in reversed(pile) if t.startswith('Gallery')), None)
            out.append((cur, typ, gal))
            pile.append((ind, cur, typ))
            i += 1
            continue
        m = re.match(r'^  ([A-Za-z0-9_]+):\s*$', ln)
        if m:
            cur = m.group(1)
            i += 1
            continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*=(.*)$', ln)
        if m:
            props[(cur, m.group(2))] = m.group(3)
            i += 1
            continue
        m = re.match(r'^(\s*)([A-Za-z]+):\s*\|-?$', ln)
        if m:
            j, buf = i + 1, []
            while j < len(lignes) and lignes[j].strip() and len(lignes[j]) - len(lignes[j].lstrip()) > ind:
                buf.append(lignes[j].strip())
                j += 1
            props[(cur, m.group(2))] = ' '.join(buf)[1:]
            i = j
            continue
        i += 1
    return out, props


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


def largeur(t, taille, gras=False):
    """Copie exacte de LargeurTexte (App.Formulas)."""
    s = 0
    for c in t:
        s += (0.27 if c == ' ' else 0.25 if c in "iljI'.,·:;|!" else 0.36 if c in 'frt()-/' else 0.84 if c in 'mwMW' else
              0.55 if c in '0123456789' else 0.63 if (c.upper() == c and c.lower() != c) else 0.53)
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)


def nb_lignes(texte, w, taille, gras=False):
    n = 0
    for par in texte.split('\n'):
        cur, n = '', n + 1
        for mot in par.split(' '):
            e = (cur + ' ' + mot).strip()
            if cur and largeur(e, taille, gras) * 1.1 > w:
                n, cur = n + 1, mot
            else:
                cur = e
    return n


FONCTIONS_FX = set('''If Switch With IfError IsError IsBlank IsEmpty Coalesce CountRows CountIf Sum Min Max Round RoundDown RoundUp Mod Abs
Value Text Len Left Right Mid Find Substitute Trim Upper Lower StartsWith EndsWith Split Concat Concatenate Char EncodeUrl Table ForAll
Filter LookUp Sort SortByColumns Distinct First Last FirstN LastN Index Sequence AddColumns IsMatch Match RGBA ColorValue Now Today
DateDiff User DataSourceInfo Launch Navigate Set UpdateContext Select Reset ClearCollect Collect Clear UpdateIf RemoveIf Patch Back
Print Notify Blank Not And Or Concurrent Int Ungroup ShowColumns DropColumns RenameColumns Remove SubmitForm Param Timer
Weekday Year Month Day Hour Minute Date DateValue DateAdd TimeValue IsToday GUID Refresh Exit Download Errors Trace Boolean
Average Sqrt Power Exp Ln Log Self Parent'''.split())


# ====================================================================== essai
def main():
    err = []
    doit = lambda c, m: c or err.append(m)  # noqa: E731
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731

    # 0. base
    r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--base'], capture_output=True, text=True)
    doit(r.returncode == 0, f'base : {r.stderr[-400:]}')
    b0 = json.loads(r.stdout.strip().split('\n')[-1]) if r.returncode == 0 else {'en': False, 'fr': False, 'ecrans': {}, 'v8': []}
    doit(b0['en'] and b0['fr'], 'base : App.Formulas régénérées différentes de v8')
    doit(len(b0['ecrans']) == 14 and all(b0['ecrans'].values()) and sorted(b0['ecrans']) == b0['v8'], f'base : écrans différents de v8 {b0["ecrans"]}')
    print('0. sans T20 : régénération identique à v8 :', sum(b0['ecrans'].values()), '/ 14 écrans, App.Formulas en', b0['en'], 'fr', b0['fr'])

    # 1. patch et génération
    import patch_tools as PT
    for nom in PT.FICHIERS:
        PT.applique(nom)
    en, ecr, M16, B = genere()
    T = M16.T
    import miha
    from fxcheck import check
    from fx_fr import to_fr
    import pfx
    import donnees_b as D
    doit(T.garde_svg() == lit(REF_GARDE), 'garde : différente du rendu de référence pas de 30°')
    attendus = [(k, round(869 + 285 * math.cos(math.radians(a))), round(383 + 285 * math.sin(math.radians(a))))
                for k, a in zip(['locaux', 'incendie', 'entretien', 'maintenance', 'environnement', 'projets'], range(-75, 76, 30))]
    doit([(k, x, y) for k, t, x, y in T.noeuds_garde()] == attendus and attendus[-1] == ('projets', 943, 658), f'nœuds : {T.noeuds_garde()}')
    print('1. patch_tools : remplacements comptés, garde identique au rendu de référence ; nœuds', [a[1:] for a in attendus])

    avant = {n: lit(f'{V8}/screens/{n}.yaml') for n in b0['v8']}
    en0 = lit(f'{V8}/App.Formulas.en.pfx')
    doit(sorted(ecr) == sorted(list(avant) + list(B.ECRANS)), f'écrans : {sorted(ecr)}')

    # 2. YAML, fxcheck, to_fr, bloc
    cp = {}
    for nom, y in ecr.items():
        try:
            import yaml
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            err.append(f'{nom} : YAML invalide {e}')
        for ln in y.split('\n'):
            m = re.match(r'^\s+([A-Za-z]+): (=.*)$', ln)
            if m and (': ' in m.group(2) or ' #' in m.group(2)):
                err.append(f'{nom} : formule sur une ligne avec « : » {ln.strip()[:60]}')
        cp[nom] = ctl_props(y)
    nouv_ou_modif = {}
    for nom, (c1, p1) in cp.items():
        p0 = ctl_props(avant[nom])[1] if nom in avant else {}
        for k, fx in p1.items():
            if check(fx) != 'ok':
                err.append(f'{nom}.{k} : fxcheck {check(fx)}')
            if p0.get(k) != fx:
                nouv_ou_modif[(nom,) + k] = fx
                try:
                    to_fr(fx)
                except Exception as e:  # noqa: BLE001
                    err.append(f'{nom}.{k} : to_fr {e}')
    blocs = [b for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en) if b.strip() and not b.startswith('//')]
    mauvais = [b[:50] for b in blocs if check(b.split('\n//')[0].rstrip().rstrip(';')) != 'ok']
    doit(not mauvais, f'App.Formulas déséquilibré : {mauvais[:3]}')
    fr = to_fr(en)
    doit('ParamPret(typ: Text; s: Text; defaut: Text; valeur: Text): Boolean' in fr and 'Text(Round(n; 0) / 100; "0.00"; "en-US")' in fr,
         'App.Formulas fr : conversion des ajouts')
    print('2. YAML, fxcheck, to_fr, bloc |- :', len(ecr), 'écrans,', len(nouv_ou_modif), 'formules nouvelles ou modifiées')

    # 3. noms, fonctions, variables, icônes
    tous = []
    for nom, (c1, p1) in cp.items():
        tous += [nom] + [n for n, _, _ in c1]
    doubles = sorted({n for n in tous if tous.count(n) > 1})
    doit(not doubles, f'noms en double : {doubles[:6]}')
    for p in B.PREFIXES:
        doit(all(not n.startswith(p + '_') for nom in avant for n, _, _ in cp[nom][0]), f'préfixe {p}_ déjà pris')
    for n in B.FX:
        doit(len(re.findall(rf'^{n}\b', en, re.M)) == 1, f'{n} défini {len(re.findall(rf"^{n}\b", en, re.M))} fois')
    doit(all(not re.search(rf'\b{n}\b', en0 + ''.join(avant.values())) for n in B.FX + B.VARS + B.ECRANS), 'nom nouveau déjà pris dans v8')
    udf = set(re.findall(r'^([A-Za-z]\w*)\(', en, re.M))
    for (nom, c, p), fx in nouv_ou_modif.items():
        try:
            fs = pfx.fonctions_appelees(fx)
        except SyntaxError as e:
            err.append(f'{nom}.{c}.{p} : lecture impossible {e}')
            continue
        inconnues = fs - FONCTIONS_FX - udf
        doit(not inconnues, f'{nom}.{c}.{p} : fonctions inconnues {inconnues}')
    for b in B.UDF + B._tables():
        try:
            pfx.fonctions_appelees(b.split(' = ', 1)[1].rstrip(';'))
        except SyntaxError as e:
            err.append(f'App.Formulas : {b[:30]} illisible {e}')
    for nom in B.ECRANS:
        y = ecr[nom]
        poses = set(re.findall(r'\b(?:Set|ClearCollect|Collect)\((\w+)', y)) | set(re.findall(r'(\w+): ', ' '.join(re.findall(r'UpdateContext\(\{([^}]*)\}', y))))
        lus = set(re.findall(r'\b((?:loc|col)[A-Z]\w*)\b', y)) | set(re.findall(r'\b(g[A-Z]\w*)\b', y))
        globaux_app = set(re.findall(r'\b(?:Set)\((g[A-Z]\w*)', ''.join(ecr.values()))) | set(re.findall(r'\bClearCollect\((col\w+)', ''.join(ecr.values())))
        manquants = {v for v in lus if v not in poses and v not in globaux_app}
        doit(not manquants, f'{nom} : variables lues jamais posées {sorted(manquants)}')
    ico_tab = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1))
    ico_2c = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'Icones2C = Table\((.*?)\n\);', en, re.S).group(1))
    doit(ico_tab[-2:] == ['projets', 'reglages'] and len(ico_tab) == len(set(ico_tab)), f'IcoTab : {ico_tab[-4:]}')
    for nom, y in ecr.items():
        for k in re.findall(r'IcoSvg\("([a-z_0-9]+)"', y):
            doit(k in ico_tab, f'{nom} : IcoSvg("{k}") absente')
        for k in re.findall(r'Ico2C\("([a-z_0-9]+)"', y):
            doit(k in ico_2c, f'{nom} : Ico2C("{k}") absente')
    print('3. noms uniques (', len(tous), ') ; fonctions connues ; variables posées ; icônes présentes')

    # 4. IfError, Concurrent
    n_iferror = 0
    for (nom, c, p), fx in nouv_ou_modif.items():
        for m in re.finditer(r'\bIfError\(', fx):
            a = args_haut(fx[m.start():], len('IfError'))
            ty = [type_fin(x) for x in a[:2]]
            n_iferror += 1
            doit(len(ty) == 2 and ty[0] == ty[1] and not ty[0].startswith(('autre', 'mélangé')), f'{nom}.{c}.{p} : IfError {ty}')
        for pb in verifie_concurrent(fx):
            err.append(f'{nom}.{c}.{p} : {pb}')
    print('4. IfError des formules nouvelles ou modifiées :', n_iferror, 'paires de même type ; Concurrent ok')

    # 5. écrans existants et App.Formulas : seuls les changements attendus
    rail = {'galRail': 'Height', 'galRailOuvert': 'Height', 'rectRailSepG': 'Visible', 'rectRailSepO': 'Visible', 'btnRailM': 'OnSelect',
            'btnRailO': 'OnSelect'}
    for nom in avant:
        c0, p0 = ctl_props(avant[nom])
        c1, p1 = cp[nom]
        diff = {k for k in set(p0) | set(p1) if p0.get(k) != p1.get(k)}
        if nom in B.AVEC_RAIL:
            pref = re.match(r'([a-z0-9]+)_', c1[1][0]).group(1)
            attendu = {(f'{pref}_{k}', v) for k, v in rail.items()}
            doit(c0 == c1 and diff == attendu, f'{nom} : changements hors rail {sorted(diff - attendu)[:4]} / manquants {sorted(attendu - diff)[:4]}')
            for k in attendu:
                v0, v1 = p0[k], p1[k]
                if k[1] == 'Height':
                    doit((v0, v1) == ('336', '384'), f'{nom} {k} : {v0} -> {v1}')
                elif k[1] == 'Visible':
                    doit((v0, v1) == ('ThisItem.Ordre = 6', 'ThisItem.Ordre = 7'), f'{nom} {k}')
                else:
                    doit(v1 == v0.replace('If(ThisItem.Cle = gNav.Metier, false, ', B.CHOIX_PROJETS, 1) and v1 != v0, f'{nom} {k} : choix')
        elif nom == 'Scr_Garde':
            n0, n1 = [n for n, _, _ in c0], [n for n, _, _ in c1]
            doit([n for n in n1 if n not in n0] == ['gar_btnM_projets'] and all(n in n1 for n in n0), 'Scr_Garde : contrôles')
            permis = {('gar_lblReessayer', 'OnSelect'), ('gar_btnCharger', 'OnSelect'), ('gar_tmrMin', 'OnTimerEnd')}
            permis |= {(f'gar_btnM_{k}', q) for k in ('locaux', 'incendie', 'entretien', 'maintenance', 'environnement') for q in ('X', 'Y', 'OnSelect')}
            hors = {k for k in diff if k[0] != 'gar_btnM_projets' and k not in permis}
            doit(not hors, f'Scr_Garde : changements hors liste {sorted(hors)}')
            for k, x, y in attendus:
                doit((p1[(f'gar_btnM_{k}', 'X')], p1[(f'gar_btnM_{k}', 'Y')]) == (str(x - 44), str(y - 40)), f'nœud {k} mal placé')
                doit((p1[(f'gar_btnM_{k}', 'Width')], p1[(f'gar_btnM_{k}', 'Height')]) == ('88', '112'), f'nœud {k} : taille')
        else:
            doit(avant[nom] == ecr[nom], f'{nom} : écran non visé modifié')
    l0 = en0.split('\n')
    debut = en.index('\n//=========== T20 : module Projets')
    l1c = en[:debut].split('\n')
    ajout = [l for l in l1c if l not in l0]
    retires = [l for l in l0 if l not in l1c]
    # changées : GardeImg ; Documents et Éléments (ordre 7 et 8) ; dernière ligne d'Emblemes et d'IcoTab (virgule ajoutée)
    cle = lambda l: l.split(',')[0]  # noqa: E731
    changees = ['GardeImg = "data:image/svg+xml;utf8', '  {Cle: "documents"', '  {Cle: "elements"', '  {k: "environnement"', '  {k: "carte"']
    doit(sorted(map(cle, retires)) == sorted(changees), f'App.Formulas : lignes retirées {[l[:40] for l in retires]}')
    doit(all(a + ',' == b for a, b in zip(sorted(l for l in retires if l.startswith(('  {k: "environnement"', '  {k: "carte"'))),
                                          sorted(l for l in ajout if l.startswith(('  {k: "environnement"', '  {k: "carte"'))))), 'virgules')
    doit(sorted(map(cle, ajout)) == sorted(changees + ['  {Cle: "projets"', '  {k: "projets"', '  {k: "projets"', '  {k: "reglages"']),
         f'App.Formulas : lignes ajoutées {[l[:40] for l in ajout]}')
    doit(len(l1c) == len(l0) + 4 and en.startswith(en0.split('\nIcoTab = Table(')[0]), 'App.Formulas : structure')
    print('5. écrans existants : rail (10 écrans) et garde seulement ; App.Formulas : GardeImg, MenuMetiers, Emblemes, IcoTab, section T20')

    # 6. menus
    mm = [dict(re.findall(r'(\w+): ("[^"]*"|true|false|\d+)', l)) for l in re.search(r'MenuMetiers = Table\((.*?)\n\);', en, re.S).group(1).split('\n') if '{Cle' in l]
    doit([(m['Cle'], m['Ordre']) for m in mm] == [('"locaux"', '1'), ('"incendie"', '2'), ('"entretien"', '3'), ('"maintenance"', '4'),
                                                 ('"environnement"', '5'), ('"projets"', '6'), ('"documents"', '7'), ('"elements"', '8')], 'MenuMetiers : ordre')
    pj = mm[5]
    doit((pj['Titre'], pj['Site'], pj['Pret'], pj['Groupe'], pj['Ico']) == ('"Projets"', 'false', 'true', '1', '"projets"'), f'MenuMetiers Projets : {pj}')
    for nom in list(B.AVEC_RAIL) + list(B.ECRANS):
        y = ecr[nom]
        doit(y.count('Visible: =ThisItem.Ordre = 7') == 2 and y.count('Height: =384') >= 2, f'{nom} : séparateur ou hauteur du rail')
    print('6. menus : 8 entrées, Projets ordre 6, séparateur avant l\'ordre 7 sur', len(B.AVEC_RAIL) + 2, 'écrans, galeries de 384')

    # 7. navigation, gNav, écritures, lectures
    tout = '\n'.join(ecr.values()) + en
    cibles = set(re.findall(r'Navigate\((Scr_\w+)', tout)) | set(re.findall(r'\bSelect\(((?:Scr)_\w+)', tout))
    doit(cibles <= set(ecr), f'navigation vers un écran inexistant : {sorted(cibles - set(ecr))}')
    doit('Metier: "projets"' not in tout and 'Metier: "documents"' not in tout and 'Metier: "elements"' not in tout, 'gNav.Metier posé sur un module sans site')
    for (nom, c, p), fx in nouv_ou_modif.items():
        if 'ThisItem.Cle = "projets"' in fx and p == 'OnSelect':
            br = args_haut(fx[fx.index('If(ThisItem.Cle = "projets"'):], 2)[1]
            doit('gNav' not in br and 'Navigate(Scr_Projets' in br or br.strip() == 'false', f'{nom}.{c} : branche Projets {br[:60]}')
        if c == 'gar_btnM_projets' and p == 'OnSelect':
            doit('gNav' not in fx and 'Navigate(Scr_Projets, ScreenTransition.Fade)' in fx, 'garde : nœud Projets')
        for m in re.finditer(r'Set\(gNav, Patch\(gNav, \{([^}]*)\}', fx):
            # écrans du module : seul le retour vers un métier change gNav (le métier) ; la recherche « Aller à » de l'en-tête commun
            # garde son comportement (aller à un lieu tapé par l'utilisateur)
            doit(nom not in B.ECRANS or m.group(1) == 'Metier: ThisItem.Cle' or c.endswith(('_txtAller', '_btnRes')),
                 f'{nom}.{c}.{p} : gNav modifié ({m.group(1)[:40]})')
    ecrit = re.compile(r"\b(Patch|Collect|ClearCollect|Remove|RemoveIf|UpdateIf|SubmitForm)\('")
    for (nom, c, p), fx in nouv_ou_modif.items():
        for m in ecrit.finditer(fx):
            doit(nom == 'Scr_ProjParam' and m.group(1) == 'Patch', f'{nom}.{c}.{p} : écriture SharePoint {m.group(0)}')
    pp = ecr['Scr_ProjParam']
    patches = [p for p in re.findall(r'\bPatch\(([^,]+),', pp) if p != 'gNav']        # gNav : enregistrement en mémoire (rail, recherche)
    doit(patches == [B.LISTE], f'Scr_ProjParam : Patch {patches}')
    doit(len(re.findall(r"Patch\('MIHA - Paramètres', f, \{Valeur: Coalesce\(v, \"\"\)\}\)", pp)) == 1, 'Patch : colonne Valeur seulement')
    for nom in B.ECRANS:
        doit("'Liste des projets'" not in ecr[nom] and "'Journal des modifications des projets'" not in ecr[nom], f'{nom} : lecture des projets')
    lect = re.findall(r"(Filter|LookUp)\('MIHA - Paramètres'", pp)
    doit(sorted(lect) == ['Filter', 'LookUp'], f'Scr_ProjParam : lectures {lect}')
    print('7. navigation vers', len(cibles), 'écrans existants ; Projets ne touche pas gNav ; une seule écriture (Patch Valeur) ; aucune lecture des projets')

    # 8. accessibilité des deux écrans
    for nom in B.ECRANS:
        c1, p1 = cp[nom]
        types = {n: t for n, t, _ in c1}
        for n, t, g in c1:
            if (n, 'OnSelect') in p1 and p1[(n, 'OnSelect')] not in ('false',) and not n.endswith('_btnCharger'):
                if t.startswith(('Rectangle', 'Image')):
                    doit((n, 'AccessibleLabel') in p1, f'{nom}.{n} : AccessibleLabel')
                    doit(p1.get((n, 'FocusedBorderThickness')) in ('2', '3') or p1.get((n, 'TabIndex')) == '-1' or n.endswith('_imgCharge'), f'{nom}.{n} : focus visible')
                doit(p1.get((n, 'TabIndex')) == '0' or n.endswith(('_imgCharge', 'RailVoile')), f'{nom}.{n} : TabIndex')
            if t.startswith('Classic/TextInput'):
                doit((n, 'AccessibleLabel') in p1 and (n, 'FocusedBorderThickness') in p1, f'{nom}.{n} : champ accessible')
        doit(sum(1 for k, v in p1.items() if k[1] == 'Role' and v == 'TextRole.Heading1') == 1, f'{nom} : un titre de niveau 1')
        doit(not any(k[1] == 'DisplayMode' and 'Disabled' in v and k[0] != 'prm_btnEnregistrer' for k, v in p1.items() if k[0].startswith(('prj_', 'prm_'))),
             f'{nom} : bouton grisé hors Enregistrer')
    print('8. accessibilité : libellés, tabulation, focus visible, un titre de niveau 1 par écran')

    # 9. simulation
    nsim = simulation(en, ecr, B, pfx, D, doit)
    print('9. simulation :', nsim, 'vérifications sur les formules exécutées')

    # 10. variante des noms de colonnes (repris de A : tous les noms affichés qui diffèrent du nom interne, à un seul endroit)
    var = B.lecture(B.COL_VARIANTE)
    doit(check(var[1:]) == 'ok' and bool(to_fr(var)) and pfx.analyse(var[1:]) is not None, 'variante des colonnes : formule invalide')
    norm = var
    for k in B.COL:
        norm = norm.replace('s.' + B.COL_VARIANTE[k], 's.' + B.COL[k])
    doit(norm == B.CHARGE and var != B.CHARGE, 'variante : autre chose que les références de colonnes change')
    pp = ecr['Scr_ProjParam']
    for k, v in B.COL.items():
        doit(pp.count('s.' + v) == B.CHARGE.count('s.' + v) > 0 and pp.count('.' + v) == B.CHARGE.count('.' + v), f'colonne {v} citée hors de la lecture')
    print('10. noms de colonnes : un seul endroit (lecture) ; variante', ', '.join(B.COL_VARIANTE.values()), 'valide')

    # 11. contrastes (repris de A) : textes 4,5:1, bords de champ et focus 3:1, dans les deux thèmes
    def lum(c):
        c = str(c)
        if c.startswith('rgba'):
            r, g, b_, a_ = (float(x) for x in c[5:-1].split(','))
            return None if a_ < 1 else lum('#%02X%02X%02X' % (int(r), int(g), int(b_)))
        f = lambda x: x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4  # noqa: E731
        r, g, b_ = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b_)

    def ratio(a, b):
        la, lb = sorted([lum(a), lum(b)], reverse=True)
        return (la + 0.05) / (lb + 0.05)
    rt0 = pfx.Runtime(en, [], [])
    for theme in ('PalSombre', 'PalClair'):
        pal = rt0.nommee(theme)
        rt0.glob['gPal'] = pal
        bord, plein = rt0.formule(B.BORD), rt0.formule(B.SUR_PLEIN)
        paires = [('Encre/Surface', pal['Encre'], pal['Surface'], 4.5), ('Encre2/Surface', pal['Encre2'], pal['Surface'], 4.5),
                  ('Encre2/Fond', pal['Encre2'], pal['Fond'], 4.5), ('AccentTexte/Surface', pal['AccentTexte'], pal['Surface'], 4.5),
                  ('Danger/Surface', pal['Danger'], pal['Surface'], 4.5), ('Encre/Actif (choix)', pal['Encre'], pal['Actif'], 4.5),
                  ('Enregistrer', plein, pal['AccentTexte'], 4.5), ('Enregistrer inactif', pal['Encre2'], pal['Trait'], 4.5),
                  ('focus Enregistrer', plein, pal['AccentTexte'], 3), ('bord des champs/Fond', bord, pal['Fond'], 3),
                  ('bord des champs/Surface', bord, pal['Surface'], 3), ('point chaud/Surface', pal['Chaud'], pal['Surface'], 3), ('bord du choix/Actif', pal['AccentTexte'], pal['Actif'], 3)]
        for nom_p, a_, b_, mini in paires:
            doit(ratio(a_, b_) >= mini, f'{theme} {nom_p} : {ratio(a_, b_):.2f} < {mini}')
    print('11. contrastes : 13 paires dans les deux thèmes (texte 4,5:1, bords, focus et points 3:1)')

    # 12. mutations volontaires (repris de A) : chacune doit être détectée par l'essai
    def detecte(en_m, ecr_m):
        e2 = []
        try:
            simulation(en_m, ecr_m, B, pfx, D, lambda c, m: c or e2.append(m))
        except Exception as ex:  # noqa: BLE001
            e2.append(f'exception {ex}')
        cibles_m = set(re.findall(r'Navigate\((Scr_\w+)', '\n'.join(ecr_m.values()) + en_m))
        e2 += [f'navigation vers {c}' for c in cibles_m - set(ecr_m)]
        return e2

    def mute(nom, a_, b_):
        assert ecr[nom].count(a_) >= 1, (nom, a_[:50])
        return {**ecr, nom: ecr[nom].replace(a_, b_)}
    mutations = [
        ('contrôle de conflit retiré', en, mute('Scr_ProjParam', "f.'Modifié' <> r.Le", 'false')),
        ('seuil de saisie faussé', en.replace('n < 0 || n > 100, "Entre 0 et 100 %."', 'n < 0 || n > 1000, "Entre 0 et 100 %."'), ecr),
        ("Reset oublié à l'ouverture d'une saisie", en, mute('Scr_ProjParam', 'locPrmMsg: ""}); Reset(prm_txtValeur); Reset(prm_txtTexte)', 'locPrmMsg: ""})')),
        ('Projets pose gNav.Metier', en, mute('Scr_Etage', 'If(ThisItem.Cle = "projets", Set(gMsg, "");',
                                              'If(ThisItem.Cle = "projets", Set(gNav, Patch(gNav, {Metier: "projets"})); Set(gMsg, "");')),
        ('retour du module vers la coupe', en, mute('Scr_Projets', 'Set(gMsg, ""); Navigate(Scr_Pole, ScreenTransition.None)',
                                                    'Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None)')),
        ('navigation vers un écran absent', en, mute('Scr_Projets', 'Navigate(Scr_ProjParam,', 'Navigate(Scr_ProjParametres,')),
    ]
    for nom_m, en_m, ecr_m in mutations:
        doit(en_m != en or ecr_m != ecr, f'mutation sans effet : {nom_m}')
        trouves = detecte(en_m, ecr_m)
        doit(len(trouves) > 0, f'mutation non détectée : {nom_m}')
    print('12. mutations volontaires détectées :', len(mutations), '/', len(mutations))
    if err:
        print('\n'.join('ÉCHEC : ' + e for e in err[:40]))
        print(f'Résultat : {len(err)} échec(s)')
        sys.exit(1)
    print('Résultat : OK')


# ====================================================================== simulation
def simulation(en, ecr, B, pfx, D, doit):
    n = [0]

    def ok(c, m):
        n[0] += 1
        doit(c, 'simulation : ' + m)

    def rt_(lignes=None, droit=True, sombre=True, nav=None, panne=None):
        liste = pfx.Liste('MIHA - Paramètres', D.lignes() if lignes is None else lignes)
        liste.panne_lecture = panne
        rt = pfx.Runtime(en, list(ecr.values()), [liste], droit=droit)
        rt.glob.update({'gSombre': sombre, 'gPal': rt.nommee('PalSombre' if sombre else 'PalClair'), 'gAnim': True, 'gRail': False, 'gMsg': '',
                        'gCharge': '', 'gNav': nav or rt.formule('NavVide()'), 'gDlgMetier': None})
        rt.cols['colRech'] = []
        return rt, liste

    def ouvre(rt, ecran):
        e = rt.ecrans[ecran]
        rt.loc = {}
        rt.eval(pfx.analyse(e.props['OnVisible'][1:]), pfx.Ctx(rt, comport=True))

    def lig(rt, cle):
        r = [x for x in rt.items(rt.ctls['prm_galReglages']) if x['Cle'] == cle]
        return r[0] if r else None

    def vis(rt, nom, item=None):
        return pfx.vrai(rt.prop(rt.ctls[nom], 'Visible', item)) if 'Visible' in rt.ctls[nom].props else True

    def txt(rt, nom, item=None):
        return pfx.texte(rt.prop(rt.ctls[nom], 'Text', item)).replace('\u00a0', ' ')      # « … » insécables : comparés en espaces

    def clic(rt, nom, item=None):
        rt.execute(rt.ctls[nom], 'OnSelect', item)

    def saisit(rt, nom, item, v):
        rt.saisies[(nom, item['Id'])] = v

    def groupe(rt, g):
        clic(rt, 'prm_btnGroupe', {'Groupe': g})

    def pret(rt, it):
        return 'Edit' in str(rt.prop(rt.ctls['prm_btnEnregistrer'], 'DisplayMode', it))

    # --- lecture et affichage
    rt, liste = rt_()
    ouvre(rt, 'Scr_ProjParam')
    ok(rt.loc['locPrmEtat'] == 'lu' and liste.lectures == 1 and rt.glob['gCharge'] == '', 'lecture : une seule lecture, voile retiré')
    ok(len(rt.cols['colParam']) == 10 and rt.cols['colParamSrc'] == [], 'lecture : 10 réglages, collection brute vidée')
    grp = [(g['Lib'], int(g['N'])) for g in rt.items(rt.ctls['prm_galGroupes'])]
    ok(grp == [("Points d'attention", 4), ('Suivi et planning', 3), ('Journal', 2), ('Export', 1)], f'groupes {grp}')
    ok(rt.loc['locPrmGroupe'] == "Points d'attention", 'groupe affiché à l\'ouverture')
    rangs = [x['Cle'] for x in rt.items(rt.ctls['prm_galReglages'])]
    ok(rangs == ['Projets.SeuilEngage', 'Projets.SeuilEstimation', 'Projets.FactureSupEngage', 'Projets.Budget0AVerifier'], f'ordre {rangs}')
    aff = {x['Cle']: x['Aff'] for x in rt.cols['colParam']}
    ok(aff == {'Projets.SeuilEstimation': '10 %', 'Projets.SeuilEngage': '0 %', 'Projets.FactureSupEngage': 'Oui', 'Projets.Budget0AVerifier': 'Oui',
               'Projets.SuiviAncienJours': 'désactivé', 'Projets.PlanningHorizonMois': 'calé sur les dates', 'Projets.Justificatif': 'Demandé',
               'Projets.LignesFictives': 'Exclues', 'Projets.AdresseMIHA': 'à renseigner', 'Projets.ClotureRecenteMois': '12 mois'}, f'affichages {aff}')
    it = lig(rt, 'Projets.SeuilEstimation')
    ok(txt(rt, 'prm_lblLib', it) == 'Estimation revue au-delà du budget : seuil' and txt(rt, 'prm_lblDefaut', it) == 'valeur par défaut', 'libellé et défaut')
    ok(txt(rt, 'prm_lblMeta', it) == 'Modifié par Anand Reckem le 09/12/2026 à 20:30', 'modifié par … le …')
    ok(it['Histo'] == 'https://helorabe.sharepoint.com/sites/masterplan/_layouts/15/Versions.aspx?list=%7Bdf75c11e-d590-465a-b2d6-6dd74c130ed9%7D&ID=1',
       f'historique {it["Histo"]}')
    clic(rt, 'prm_btnHisto', it)
    ok(rt.lances[-1] == it['Histo'], 'lien Historique')
    b0 = lig(rt, 'Projets.Budget0AVerifier')
    ok(not vis(rt, 'prm_btnModifier', b0) and vis(rt, 'prm_lblVerrou', b0) and txt(rt, 'prm_lblVerrou', b0) == 'règle fixe', 'règle fixe verrouillée')
    ok(vis(rt, 'prm_btnModifier', it) and txt(rt, 'prm_lblPied').startswith('« Modifier » sur un réglage'), 'administrateur : Modifier')
    ok(txt(rt, 'prm_lblQuiTexte0').startswith('Vous pouvez modifier') and txt(rt, 'prm_lblQuiTexte2').startswith("Ce groupe n'est pas encore créé"), 'droits dits')
    ok(txt(rt, 'prm_lblSous') == 'Liste « MIHA - Paramètres » · 10 réglages du module Projets · tous à leur valeur par défaut', 'sous-titre')
    ok(txt(rt, 'prm_lblQuiLu') == 'Lue le 09/12/2026 à 21:30' and vis(rt, 'prm_btnRelire'), 'dernière lecture et Relire')
    ok('\u00a0»' in pfx.texte(rt.prop(rt.ctls['prm_lblQuiTexte0'], 'Text')), 'guillemets insécables')
    for cle, note in (('Projets.Justificatif', 'règle fixe'), ('Projets.LignesFictives', 'fixé dans la liste'), ('Projets.AdresseMIHA', 'fixé dans la liste')):
        x = [r for r in rt.cols['colParam'] if r['Cle'] == cle][0]
        ok(not x['Edit'] and x['Note'] == note, f'{cle} verrouillé (réponses d\'Anand, 22 h 17)')

    # --- pourcentage : ouvrir, refuser, enregistrer
    clic(rt, 'prm_btnModifier', it)
    ok(rt.loc['locPrmEdit'] == it['Id'] and txt(rt, 'prm_txtValeur', it) == '10' and vis(rt, 'prm_txtValeur', it) and not vis(rt, 'prm_lblValeur', it), 'édition ouverte')
    ok(not pret(rt, it) and txt(rt, 'prm_lblAide', it) == 'Valeur actuelle.', 'inchangé : Enregistrer inactif')
    rt.saisies[('prm_txtValeur', it['Id'])] = '15'
    rt.glob['gCharge'] = 'Enregistrement du réglage…'
    ok(not pret(rt, it), 'enregistrement en cours : Enregistrer inactif (pas de double clic)')
    rt.glob['gCharge'] = ''
    rt.saisies.pop(('prm_txtValeur', it['Id']))
    ok(not vis(rt, 'prm_btnModifier', lig(rt, 'Projets.SeuilEngage')), 'une seule ligne en édition')
    for saisie, attendu in (('150', 'Entre 0 et 100 %.'), ('-1', 'Entre 0 et 100 %.'), ('abc', 'Entrez un pourcentage, par exemple 10.'),
                            ('12,55', 'Une décimale au plus.'), ('', 'Une valeur est requise pour ce réglage.')):
        saisit(rt, 'prm_txtValeur', it, saisie)
        ok(txt(rt, 'prm_lblAide', it) == attendu and not pret(rt, it), f'refus de « {saisie} »')
    saisit(rt, 'prm_txtValeur', it, '15')
    ok(txt(rt, 'prm_lblAide', it) == 'Nouvelle valeur : 15 %' and pret(rt, it), 'saisie 15')
    ok(vis(rt, 'prm_btnDefautVal', it), 'Rétablir visible')
    clic(rt, 'prm_btnDefautVal', it)
    ok(txt(rt, 'prm_txtValeur', it) == '10' and not vis(rt, 'prm_btnDefautVal', it), 'Rétablir la valeur par défaut remet 10')
    saisit(rt, 'prm_txtValeur', it, '12,5')
    clic(rt, 'prm_btnEnregistrer', it)
    ok(liste.ecritures == [(1.0, {'Valeur': '0.125'})] and liste.lectures == 2, f'écriture {liste.ecritures}')
    it2 = lig(rt, 'Projets.SeuilEstimation')
    ok(it2['Valeur'] == '0.125' and it2['Aff'] == '12,5 %' and rt.loc['locPrmEdit'] == 0 and rt.glob['gCharge'] == '', 'ligne mise à jour')
    ok(sp(rt.loc['locPrmMsg']) == 'Enregistré : « Estimation revue au-delà du budget : seuil » = 12,5 % (avant : 10 %).' and not rt.loc['locPrmMsgErr'],
       f'message {rt.loc["locPrmMsg"]}')
    ok(txt(rt, 'prm_lblSous').endswith('· 1 diffère de sa valeur par défaut'), 'sous-titre : écarts au défaut')
    ok(txt(rt, 'prm_lblPied') == rt.loc['locPrmMsg'].replace('\u00a0', ' ') and rt.glob['gMsg'] == '', 'compte rendu au pied du panneau')
    ok(txt(rt, 'prm_lblDefaut', it2) == 'par défaut : 10 %' and txt(rt, 'prm_lblMeta', it2) == 'Modifié par Anand Reckem le 09/12/2026 à 21:30', 'défaut et date')
    # même valeur que la liste, écrite autrement : rien d'écrit
    clic(rt, 'prm_btnModifier', it2)
    saisit(rt, 'prm_txtValeur', it2, '12.5')
    ok(not pret(rt, it2), '12.5 = 12,5 : rien à écrire')
    clic(rt, 'prm_btnEnregistrer', it2)
    ok(len(liste.ecritures) == 1 and rt.loc['locPrmMsg'].endswith('valeur inchangée, rien n\'a été écrit.'), 'valeur inchangée non écrite')

    # --- conflit : la ligne a changé dans SharePoint depuis la lecture
    e0 = lig(rt, 'Projets.SeuilEngage')
    clic(rt, 'prm_btnModifier', e0)
    saisit(rt, 'prm_txtValeur', e0, '5')
    l2 = [l for l in liste.lignes if l['Title'] == 'Projets.SeuilEngage'][0]
    from datetime import datetime
    l2.update({'Valeur': '0.02', 'Modifié': datetime(2026, 12, 9, 21, 20), 'Modifié par': {'DisplayName': 'Directeur financier', 'Email': ''}})
    clic(rt, 'prm_btnEnregistrer', e0)
    e1 = lig(rt, 'Projets.SeuilEngage')
    ok(len(liste.ecritures) == 1 and e1['Aff'] == '2 %' and e1['Par'] == 'Directeur financier' and rt.loc['locPrmEdit'] == 0, 'conflit : rien écrit, valeur relue')
    ok(sp(rt.loc['locPrmMsg']) == '« Engagé supérieur au budget : seuil » a été modifié entre-temps par Directeur financier le 09/12/2026 à 21:20 : '
       'rien n\'a été écrit, la ligne affiche maintenant la valeur de la liste.' and rt.loc['locPrmMsgErr'], rt.loc['locPrmMsg'])

    # --- échec d'écriture : valeur précédente rétablie
    clic(rt, 'prm_btnModifier', e1)
    saisit(rt, 'prm_txtValeur', e1, '7')
    liste.panne_ecriture = 'Accès refusé.'
    clic(rt, 'prm_btnEnregistrer', e1)
    e2 = lig(rt, 'Projets.SeuilEngage')
    ok(e2['Valeur'] == '0.02' and e2['Aff'] == '2 %' and rt.loc['locPrmEdit'] == 0 and rt.glob['gCharge'] == '' and len(liste.ecritures) == 1, 'échec : rien changé')
    ok(sp(rt.loc['locPrmMsg']) == '« Engagé supérieur au budget : seuil » : enregistrement impossible, rien n\'a été écrit ; la ligne garde 2 %. '
       'Détail : Accès refusé.' and rt.loc['locPrmMsgErr'], rt.loc['locPrmMsg'])
    ok(rt.prop(rt.ctls['prm_lblPied'], 'Color') == rt.glob['gPal']['Danger'], 'échec : pied en couleur Danger')
    clic(rt, 'prm_btnModifier', e2)
    ok(txt(rt, 'prm_txtValeur', e2) == '2' and rt.loc['locPrmMsg'] == '', 'après échec, le champ repart de la valeur de la liste')
    liste.panne_ecriture = None
    clic(rt, 'prm_btnAnnuler', e2)
    ok(rt.loc['locPrmEdit'] == 0, 'Annuler')

    # --- Oui/Non et Choix
    f0 = lig(rt, 'Projets.FactureSupEngage')
    clic(rt, 'prm_btnModifier', f0)
    pas = [x['Value'] for x in rt.items(rt.ctls['prm_galChoix'], f0)]
    ok(pas == ['Oui', 'Non'] and vis(rt, 'prm_galChoix', f0) and not vis(rt, 'prm_txtValeur', f0), 'pastilles Oui / Non')
    clic(rt, 'prm_btnChoix', {'Value': 'Non'})
    ok(pret(rt, f0), 'Non choisi')
    clic(rt, 'prm_btnEnregistrer', f0)
    ok(liste.ecritures[-1] == (3.0, {'Valeur': 'Non'}) and lig(rt, 'Projets.FactureSupEngage')['Aff'] == 'Non', 'Oui/Non enregistré')
    groupe(rt, 'Journal')
    j0 = lig(rt, 'Projets.Justificatif')
    ok(not vis(rt, 'prm_btnModifier', j0) and txt(rt, 'prm_lblVerrou', j0) == 'règle fixe', 'Justificatif : règle fixe, verrouillé')
    ok(not vis(rt, 'prm_btnModifier', lig(rt, 'Projets.LignesFictives')), 'Lignes fictives : verrouillé')
    groupe(rt, 'Suivi et planning')
    ok(rt.loc['locPrmEdit'] == 0, 'changer de groupe ferme l\'édition')

    # --- nombres : vide permis seulement si le défaut est vide
    s0 = lig(rt, 'Projets.SuiviAncienJours')
    clic(rt, 'prm_btnModifier', s0)
    ok(txt(rt, 'prm_txtValeur', s0) == '' and txt(rt, 'prm_lblAide', s0) == 'Valeur actuelle.', 'vide = désactivé, permis')
    for saisie, attendu in (('2.5', 'Nombre entier attendu.'), ('-3', 'Nombre positif ou nul.'), ('trente', 'Entrez un nombre entier.')):
        saisit(rt, 'prm_txtValeur', s0, saisie)
        ok(txt(rt, 'prm_lblAide', s0) == attendu, f'refus « {saisie} »')
    saisit(rt, 'prm_txtValeur', s0, '45')
    clic(rt, 'prm_btnEnregistrer', s0)
    s1 = lig(rt, 'Projets.SuiviAncienJours')
    ok(liste.ecritures[-1] == (5.0, {'Valeur': '45'}) and s1['Aff'] == '45 jours', 'nombre enregistré')
    clic(rt, 'prm_btnModifier', s1)
    clic(rt, 'prm_btnDefautVal', s1)
    ok(txt(rt, 'prm_txtValeur', s1) == '' and pret(rt, s1), 'Rétablir : vide')
    clic(rt, 'prm_btnEnregistrer', s1)
    ok(liste.ecritures[-1] == (5.0, {'Valeur': None}) and lig(rt, 'Projets.SuiviAncienJours')['Aff'] == 'désactivé', 'retour à désactivé (vide écrit)')
    h0 = lig(rt, 'Projets.PlanningHorizonMois')
    clic(rt, 'prm_btnModifier', h0)
    saisit(rt, 'prm_txtValeur', h0, '')
    ok(txt(rt, 'prm_lblAide', h0) == 'Une valeur est requise pour ce réglage.' and not pret(rt, h0), 'horizon : vide refusé')
    clic(rt, 'prm_btnAnnuler', h0)

    # --- texte (l'adresse de MIHA est fixée dans la liste : ligne d'essai modifiable)
    groupe(rt, 'Export')
    ok(not vis(rt, 'prm_btnModifier', lig(rt, 'Projets.AdresseMIHA')) and txt(rt, 'prm_lblVerrou', lig(rt, 'Projets.AdresseMIHA')) == 'fixé dans la liste',
       'adresse de MIHA : non modifiable ici')
    rt, liste = rt_(lignes=D.lignes(test=True))
    ouvre(rt, 'Scr_ProjParam')
    groupe(rt, 'Export')
    a0 = lig(rt, 'Projets.TexteEssai')
    clic(rt, 'prm_btnModifier', a0)
    ok(not vis(rt, 'prm_btnRelire'), 'saisie ouverte : Relire caché (il l\'abandonnerait)')
    ok(vis(rt, 'prm_txtTexte', a0) and not vis(rt, 'prm_txtValeur', a0) and not vis(rt, 'prm_lblMeta', a0), 'champ texte')
    saisit(rt, 'prm_txtTexte', a0, 'x' * 256)
    ok(txt(rt, 'prm_lblAide', a0) == '255 caractères au plus.', 'texte trop long')
    saisit(rt, 'prm_txtTexte', a0, '  https://apps.powerapps.com/play/e/default/a/MIHA  ')
    clic(rt, 'prm_btnEnregistrer', a0)
    ok(liste.ecritures[-1] == (a0['Id'], {'Valeur': 'https://apps.powerapps.com/play/e/default/a/MIHA'}), 'texte enregistré sans espaces')
    n_lu = liste.lectures
    clic(rt, 'prm_btnRelire')
    ok(liste.lectures == n_lu + 1 and lig(rt, 'Projets.TexteEssai')['Valeur'] == 'https://apps.powerapps.com/play/e/default/a/MIHA', 'Relire relit la liste')

    # --- lecture seule
    rt, liste = rt_(droit=False)
    ouvre(rt, 'Scr_ProjParam')
    lignes_vues = rt.items(rt.ctls['prm_galReglages'])
    ok(not any(vis(rt, 'prm_btnModifier', x) for x in lignes_vues) and all(vis(rt, 'prm_lblValeur', x) for x in lignes_vues), 'lecture seule : valeurs, pas de Modifier')
    ok(txt(rt, 'prm_lblPied').startswith('Lecture seule') and vis(rt, 'prm_imgPied') and txt(rt, 'prm_lblQuiTexte0').startswith('Lecture seule : MIHA ne vous trouve'),
       'lecture seule dite')
    clic(rt, 'prm_btnEnregistrer', lignes_vues[0])
    ok(liste.ecritures == [] and 'pas modifiable' in rt.loc['locPrmMsg'], 'lecture seule : aucune écriture même si Enregistrer était appelé')

    # --- échec de lecture, puis Réessayer
    rt, liste = rt_(panne='Liste introuvable.')
    ouvre(rt, 'Scr_ProjParam')
    ok(rt.loc['locPrmEtat'] == 'erreur' and rt.cols['colParam'] == [] and rt.glob['gCharge'] == '', 'échec de lecture')
    ok(txt(rt, 'prm_lblEtatT') == 'Lecture impossible' and txt(rt, 'prm_lblEtatTexte').endswith('Détail : Liste introuvable.') and vis(rt, 'prm_btnReessayer'),
       'échec dit, Réessayer')
    ok(not vis(rt, 'prm_galReglages') and not vis(rt, 'prm_galGroupes') and not vis(rt, 'prm_lblPied'), 'aucun réglage supposé')
    ok(txt(rt, 'prm_lblQuiTexte0').startswith('Connus quand'), 'échec de lecture : aucun droit supposé (ni lecture seule, ni écriture)')
    liste.panne_lecture = None
    ok(txt(rt, 'prm_lblQuiLu') == 'Dernière lecture impossible' and not vis(rt, 'prm_btnRelire'), 'pied de colonne : lecture impossible')
    clic(rt, 'prm_btnReessayer')
    ok(rt.loc['locPrmEtat'] == 'lu' and len(rt.cols['colParam']) == 10, 'Réessayer relit')

    # --- liste vide (aucune ligne Projets) et lignes imprévues
    rt, liste = rt_(lignes=D.lignes(module='Autre'))
    ouvre(rt, 'Scr_ProjParam')
    ok(rt.loc['locPrmEtat'] == 'lu' and txt(rt, 'prm_lblEtatT') == 'Aucun réglage du module Projets' and not vis(rt, 'prm_galReglages'), 'liste vide')
    rt, liste = rt_(lignes=D.lignes(test=True))
    ouvre(rt, 'Scr_ProjParam')
    grp = [(g['Lib'], int(g['N'])) for g in rt.items(rt.ctls['prm_galGroupes'])]
    ok(('Sans groupe', 1) in grp and sum(n for _, n in grp) == 16, f'aucune ligne cachée {grp}')
    groupe(rt, 'Export')
    ok(lig(rt, 'Projets.SaisieVirgule')['Aff'] == 'illisible : 0,15' and lig(rt, 'Projets.SaisieEntiere')['Aff'] == 'hors limites : 10',
       'valeur mal saisie dans la liste : signalée, jamais convertie en silence')
    v0 = lig(rt, 'Projets.SaisieVirgule')
    clic(rt, 'prm_btnModifier', v0)
    ok(txt(rt, 'prm_txtValeur', v0) == '' and txt(rt, 'prm_lblAide', v0) == 'Une valeur est requise pour ce réglage.', 'valeur illisible : champ vide, à ressaisir')
    saisit(rt, 'prm_txtValeur', v0, '15')
    ok(pret(rt, v0) and txt(rt, 'prm_lblAide', v0) == 'Nouvelle valeur : 15 %', 'valeur illisible : corrigée par une saisie')
    clic(rt, 'prm_btnAnnuler', v0)
    groupe(rt, '')
    x0 = lig(rt, 'Projets.Nouveau')
    ok(x0['Lib'] == 'Nouveau' and x0['Desc'].startswith('Réglage sans libellé dans MIHA.') and x0['Aff'] == '3 jours', 'clé inconnue')
    groupe(rt, 'Export')
    x1 = lig(rt, 'Projets.Echeance')
    ok(not x1['Edit'] and x1['Note'] == 'type inconnu' and sp(x1['NoteAide']) == 'Type « Date » inconnu de MIHA : lecture seule.' and x1['Aff'] == '2027-01-01',
       'type inconnu en lecture seule')
    groupe(rt, 'Journal')
    x2 = lig(rt, 'Projets.AutreChoix')
    ok(not x2['Edit'] and x2['Note'] == 'choix sans options' and not vis(rt, 'prm_btnModifier', x2), 'Choix sans options')

    # --- rail du module et accueil
    nav = {'Metier': 'locaux', 'Pole': 'PO1', 'Site': 'CHJ', 'SiteId': 3.0, 'Bloc': 'A', 'Etage': 'N01', 'Local': '012'}
    menu = rt.nommee('MenuMetiers')
    for ecran, prefixe in (('Scr_Projets', 'prj'), ('Scr_ProjParam', 'prm')):
        for ligne_m in menu:
            rt, liste = rt_(nav=dict(nav))
            ouvre(rt, ecran)
            rt.nav.clear()
            rt.glob['gMsg'] = ''
            clic(rt, f'{prefixe}_btnRailM', ligne_m)
            k = ligne_m['Cle']
            if k == 'projets':
                ok(rt.nav == ([] if ecran == 'Scr_Projets' else ['Scr_Projets']) and rt.glob['gNav'] == nav, f'{ecran} : Projets')
            elif ligne_m['Site']:
                ok(rt.nav == ['Scr_Pole'] and rt.glob['gNav'] == dict(nav, Metier=k), f'{ecran} : {k} -> choix du pôle (Anand, 22 h 17), gNav gardé')
            else:
                ok(rt.nav == [] and 'En préparation' in rt.glob['gMsg'] and rt.glob['gNav'] == nav, f'{ecran} : {k} en préparation')
        ok(pfx.vrai(rt.prop(rt.ctls[f'{prefixe}_rectRailBarreM'], 'Fill', menu[5]) != rt.glob['gPal']['Transparent']), f'{ecran} : Projets marqué')
    rt, liste = rt_()
    ouvre(rt, 'Scr_Projets')
    clic(rt, 'prj_btnRailM', menu[0])
    ok(rt.nav == ['Scr_Pole'] and rt.glob['gNav']['Metier'] == 'locaux', 'sans site : choix du pôle')
    clic(rt, 'prj_btnParam')
    clic(rt, 'prj_btnOuvrir')
    ok(rt.nav[-2:] == ['Scr_ProjParam', 'Scr_ProjParam'], 'accueil : deux accès aux paramètres')
    img = pfx.texte(rt.prop(rt.ctls['prj_imgMetier'], 'Image'))
    ok("M8%2021V4M4%207h16" in img and 'M15%2011.5h4V15h-4z' in img, 'en-tête : emblème Projets (grue)')
    ok(txt(rt, 'prj_lblFil0') == 'Projets', 'fil « Projets »')
    vues = [txt(rt, f'prj_lblVue{i}') for i in range(4)]
    ok(vues == ['Pilotage', 'Atlas', 'Planning', 'File de travail'] and all('OnSelect' not in rt.ctls[f'prj_lblVue{i}'].props for i in range(4))
       and txt(rt, 'prj_lblLot2') == 'au lot 2', 'barre des vues inactive, au lot 2')

    # --- emblème du métier courant : la ligne Projets du rail montre la grue partout ; l'en-tête des écrans existants garde gNav.Metier
    for nom_img in ('eta_imgRailM', 'pol_imgRailO', 'cou_imgRailM', 'loc_imgRailO', 'his_imgRailM', 'prm_imgRailM'):
        rt, liste = rt_(nav=dict(nav))
        im = pfx.texte(rt.prop(rt.ctls[nom_img], 'Image', menu[5]))
        ok('M8%2021V4M4%207h16' in im and 'M15%2011.5h4V15h-4z' in im, f'{nom_img} : grue sur la ligne Projets')
    for nom_img in ('eta_imgMetier', 'cou_imgMetier', 'loc_imgMetier', 'pol_imgMetier'):
        rt, liste = rt_(nav=dict(nav))
        ok('M8%2020H4V8h16v12h-8' in pfx.texte(rt.prop(rt.ctls[nom_img], 'Image')), f'{nom_img} : emblème de gNav.Metier (Locaux), inchangé')
    ok('M8%2021V4' in pfx.texte(rt_()[0].formule('IcoSvg("projets", "#FFFFFF", false)')), 'IcoTab : grue en repli d\'IcoMetier')

    # --- rail des écrans existants (Scr_Etage : dialogue ; Scr_Pole : sans) et garde
    for ecran, pref in (('Scr_Etage', 'eta'), ('Scr_Pole', 'pol'), ('Scr_Historique', 'his')):
        rt, liste = rt_(nav=dict(nav))
        clic(rt, f'{pref}_btnRailM', menu[5])
        ok(rt.nav == ['Scr_Projets'] and rt.glob['gNav'] == nav and rt.glob['gDlgMetier'] is None, f'{ecran} : Projets direct, sans dialogue, gNav intact')
        clic(rt, f'{pref}_btnRailO', menu[1])
        ok(rt.glob['gDlgMetier'] == ('incendie' if ecran == 'Scr_Etage' else None), f'{ecran} : métier à site inchangé')
    for charge, attendu in ((3, ['Scr_Projets']), (2, [])):
        rt, liste = rt_()
        rt.glob.update({'gC1': True, 'gC2': True, 'gC3': charge == 3, 'gGardeAuto': False, 'gGardeMin': True, 'gE1': False, 'gE2': False, 'gE3': False})
        clic(rt, 'gar_btnM_projets')
        ok(rt.nav == attendu and rt.glob['gNav']['Metier'] == 'locaux', f'garde chargée {charge}/3 : {rt.nav}')
        if charge == 2:
            rt.glob['gC3'] = True
            rt.execute(rt.ctls['gar_tmrMin'], 'OnTimerEnd')
            ok(rt.nav == ['Scr_Projets'], 'garde : Projets cliqué pendant le chargement, ouvert à la fin')
            rt, liste = rt_()
            rt.glob.update({'gC1': True, 'gC2': True, 'gC3': False, 'gGardeAuto': False, 'gE1': False, 'gE2': False, 'gE3': False})
            clic(rt, 'gar_btnM_projets')
            clic(rt, 'gar_btnM_entretien')
            rt.glob['gC3'] = True
            rt.execute(rt.ctls['gar_tmrMin'], 'OnTimerEnd')
            ok(rt.nav == ['Scr_Pole'] and rt.glob['gNav']['Metier'] == 'entretien', 'garde : le dernier nœud cliqué gagne')

    # --- textes qui tiennent (états rendus des deux écrans)
    coupes = {'prm_lblMeta', 'prm_lblValeur'}                            # coupés exprès (« … ») avec info-bulle
    communs = re.compile(r'^(prj|prm)_(lblApp|lblTheme|lblIndice|lblRes\w*|lblMsg\w*|lblRail\w*)$')   # en-tête, rail, statut : pièces communes inchangées

    def tient(rt, ecran):
        for c in rt.ecrans[ecran].tous():
            if not c.type.startswith('Label@') or c.nom in coupes or communs.match(c.nom):
                continue
            gal = c.gal_parente()
            items = [None] if gal is None else (rt.items(gal) if gal.gal_parente() is None else [])
            for itm in items:
                try:
                    if 'Visible' in c.props and not pfx.vrai(rt.prop(c, 'Visible', itm)):
                        continue
                    t = pfx.texte(rt.prop(c, 'Text', itm))
                    w, h = float(rt.prop(c, 'Width', itm)), float(rt.prop(c, 'Height', itm))
                    taille = float(rt.prop(c, 'Size', itm))
                    gras = 'Semibold' in str(rt.prop(c, 'FontWeight', itm)) if 'FontWeight' in c.props else False
                except pfx.Err:
                    continue
                pl = float(rt.prop(c, 'PaddingLeft', itm)) if 'PaddingLeft' in c.props else 5
                pr = float(rt.prop(c, 'PaddingRight', itm)) if 'PaddingRight' in c.props else 5
                pt = float(rt.prop(c, 'PaddingTop', itm)) if 'PaddingTop' in c.props else 5
                if not t:
                    continue
                if 'Wrap' in c.props and not pfx.vrai(rt.prop(c, 'Wrap', itm)):
                    ok(largeur(t, taille, gras) * 1.1 <= w - pl - pr + 0.5, f'{ecran}.{c.nom} : « {t[:40]} » ne tient pas sur une ligne ({w})')
                else:
                    nl = nb_lignes(t, w - pl - pr, taille, gras)
                    ok(pt + nl * taille * 4 / 3 * 1.3 <= h + 1, f'{ecran}.{c.nom} : « {t[:40]} » {nl} lignes dans {h}')
    rt, liste = rt_()
    ouvre(rt, 'Scr_Projets')
    tient(rt, 'Scr_Projets')
    for droit in (True, False):
        rt, liste = rt_(droit=droit)
        ouvre(rt, 'Scr_ProjParam')
        for g in ("Points d'attention", 'Suivi et planning', 'Journal', 'Export'):
            groupe(rt, g)
            tient(rt, 'Scr_ProjParam')
            for x in rt.items(rt.ctls['prm_galReglages']):
                if droit and x['Edit']:
                    clic(rt, 'prm_btnModifier', x)
                    tient(rt, 'Scr_ProjParam')
    rt, liste = rt_(panne='La liste « MIHA - Paramètres » est introuvable sur le site.')
    ouvre(rt, 'Scr_ProjParam')
    tient(rt, 'Scr_ProjParam')
    rt, liste = rt_()                                                    # compte rendu d'échec très long : coupé sur 3 lignes au pied
    ouvre(rt, 'Scr_ProjParam')
    it = lig(rt, 'Projets.SeuilEstimation')
    clic(rt, 'prm_btnModifier', it)
    saisit(rt, 'prm_txtValeur', it, '15')
    liste.panne_ecriture = ' '.join(['Le serveur a renvoyé une erreur détaillée et longue.'] * 8)
    clic(rt, 'prm_btnEnregistrer', it)
    ok(txt(rt, 'prm_lblPied').endswith('…') and txt(rt, 'prm_lblPied').startswith('« Estimation revue au-delà du budget : seuil » : enregistrement impossible'),
       'compte rendu long : début gardé, fin coupée (info-bulle complète)')
    tient(rt, 'Scr_ProjParam')
    rt, liste = rt_(lignes=D.lignes(test=True))                          # description trop longue : coupée sur 3 lignes
    ouvre(rt, 'Scr_ProjParam')
    groupe(rt, '')
    ok(lig(rt, 'Projets.Nouveau') is not None and txt(rt, 'prm_lblDesc', lig(rt, 'Projets.Nouveau')).endswith('…'), 'description longue coupée')
    for g in ('', 'Export', 'Journal'):
        groupe(rt, g)
        tient(rt, 'Scr_ProjParam')
    return n[0]


def ecrire_sortie():
    """Écrit dans rounds/T20/B/sortie/ ce que l'arbitre collera : App.Formulas (en, fr) et les écrans nouveaux ou changés."""
    en, ecr, M16, B = genere()
    out = os.path.join(ICI, 'sortie')
    os.makedirs(os.path.join(out, 'screens'), exist_ok=True)
    open(os.path.join(out, 'App.Formulas.en.pfx'), 'w', encoding='utf-8').write(en)
    open(os.path.join(out, 'App.Formulas.fr.pfx'), 'w', encoding='utf-8').write(M16.T.to_fr(en))
    n = 0
    for nom, y in ecr.items():
        p = f'{V8}/screens/{nom}.yaml'
        if not os.path.exists(p) or open(p, encoding='utf-8').read() != y:
            open(os.path.join(out, 'screens', f'{nom}.yaml'), 'w', encoding='utf-8').write(y)
            n += 1
    print('sortie :', n, 'écrans nouveaux ou changés, App.Formulas en et fr')


if __name__ == '__main__':
    if '--base' in sys.argv:
        base()
    elif '--ecrire' in sys.argv:
        ecrire_sortie()
    else:
        main()
