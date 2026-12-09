"""MIHA, T21, table A : essai du lot 2 du module Projets (couche de données et de calcul, Scr_Projets, Scr_ProjMaj, retouches de Scr_ProjParam).

0. La régénération en mémoire avec tools/miha_t20.py (ecrans(), formules()) redonne exactement v9/ (écrans, App.Formulas en et fr).
1. Le module s'applique : formules(en) après T20, ecran(nom, yaml) sur chaque écran (retouches exactes), nouveaux() (Scr_Projets
   remplacé, Scr_ProjMaj ajouté), puis bloc |- ; YAML valide.
2. fxcheck sur toutes les formules nouvelles ou modifiées et sur App.Formulas ; to_fr sur elles ; formules en bloc |-.
3. Noms de contrôles uniques dans toute l'appli ; préfixes prj et pmj seulement ; contrat commun (noms réservés à A définis, aucun nom
   Pla, Atl, Fil ; colProj, gProj, gProjEtat de la forme convenue) ; fonctions appelées connues ; icônes présentes.
4. IfError : les deux branches rendent le même type (formules nouvelles ou modifiées, fonctions de comportement d'App.Formulas).
5. Navigation : aucune vers un écran inexistant (les trois écrans de la table B sont ceux du contrat).
6. Écritures : Patch sur une source seulement dans Scr_ProjMaj, sur « Liste des projets » et « Journal des modifications des projets »
   (Scr_ProjParam garde son Patch de T20) ; aucune autre écriture (Collect, Remove…) sur une source.
7. Aucun montant ni compte en dur : les nombres des totaux de référence (rounds/T17/CONSIGNE.md, rounds/T21/CONSIGNE.md) ne figurent
   ni dans t21_a.py, ni dans les formules produites.
8. Accessibilité : AccessibleLabel sur ce qui se clique et sur chaque champ ; un titre de niveau 1 par écran ; focus visible.
9. Simulation : les formules générées sont exécutées par l'interprète de la table B du T20 (rounds/T20/B/pfx.py, importé tel quel et
   complété ici, en mémoire) sur les données réelles de rounds/T17/data/ : totaux de référence retrouvés (somme, n/N, écart, taux,
   points A à D), Jolimont groupé par phase, vue 000021, journal fictif masqué, états lecture, erreur, lecture seule, export (aucune
   ligne : flux absent ; cinq états lus), mise à jour (refus, succès, conflit, échec d'écriture, journal incomplet puis complété) ;
   textes qui tiennent dans leur cadre.
Usage : python3 -B rounds/T21/A/essai_a.py               (doit finir par « Résultat : OK »)
        python3 -B rounds/T21/A/essai_a.py --maquettes  (en plus : maquettes PNG rendues depuis le YAML, écrites dans rounds/T21/A/)
Rien n'est écrit ailleurs que dans rounds/T21/A/ (et seulement avec --maquettes)."""
import contextlib
import copy
import importlib.util
import io
import json
import math
import os
import re
import sys
from datetime import datetime, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
NORAH = '/home/claude/norah'
V9 = f'{NORAH}/v9'
DATA = f'{NORAH}/rounds/T17/data'
sys.path.insert(0, f'{NORAH}/tools')
sys.path.insert(0, ICI)


def _charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


ERR = []


def doit(c, m):
    if not c:
        ERR.append(m)
        print('  ÉCHEC :', m)


# ====================================================================== 0-1. génération
def genere():
    with contextlib.redirect_stdout(io.StringIO()):
        import miha_t20 as M20
        ecr9 = M20.ecrans()
        en9 = M20.formules()
    import miha_t12 as T
    lit = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
    v9 = sorted(f[:-5] for f in os.listdir(f'{V9}/screens'))
    doit(sorted(n for n, _ in ecr9) == v9, 'v9 : liste des écrans')
    for nom, y in ecr9:
        doit(y == lit(f'{V9}/screens/{nom}.yaml'), f'v9 : {nom} régénéré différent')
    doit(en9 == lit(f'{V9}/App.Formulas.en.pfx'), 'v9 : App.Formulas.en différent')
    doit(T.to_fr(en9) == lit(f'{V9}/App.Formulas.fr.pfx'), 'v9 : App.Formulas.fr différent')
    print(f'0. v9 régénéré en mémoire : {len(ecr9)} écrans et App.Formulas (en, fr) identiques' if not ERR else '0. v9 : écarts')
    import t21_a as A
    en = A.formules(en9)
    ecr = {}
    for nom, y in ecr9:
        ecr[nom] = A.ecran(nom, y)
    nouv = A.nouveaux()
    for nom, y in nouv:
        ecr[nom] = M20.bloc(y)
    return dict(M20=M20, T=T, A=A, en9=en9, ecr9=dict(ecr9), en=en, ecr=ecr, nouv=dict(nouv))


# ====================================================================== outils de lecture des formules
def formules_yaml(y):
    """{(contrôle, propriété): formule sans « = »} d'un écran, et liste (nom, type, galerie parente)."""
    import yaml
    d = yaml.safe_load(y)['Screens']
    (nom_e, e), = d.items()
    props, ctls = {}, []
    for k, v in (e.get('Properties') or {}).items():
        if isinstance(v, str) and v.startswith('='):
            props[(nom_e, k)] = v[1:]

    def parc(enfants, gal):
        for it in enfants or []:
            for n, c in it.items():
                ctls.append((n, c.get('Control', ''), gal))
                for k, v in (c.get('Properties') or {}).items():
                    if isinstance(v, str) and v.startswith('='):
                        props[(n, k)] = v[1:]
                parc(c.get('Children'), n if c.get('Control', '').startswith('Gallery') else gal)
    parc(e.get('Children'), None)
    return props, ctls


def blocs_app(en):
    out = {}
    for b in re.split(r'\n(?=[A-Za-z][A-Za-z0-9_]*\s*(?:\(|=|:=))', en):
        b = b.strip()
        if not b or b.startswith('//'):
            continue
        b = b.split('\n//')[0].strip()
        m = re.match(r'([A-Za-z]\w*)', b)
        out[m.group(1)] = b
    return out


def args_haut(src, debut):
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


def type_fin(branche):
    s = chaine(branche)[-1]
    if re.match(r'^(Set|Navigate|Select|Reset|UpdateContext|Launch|true|false|ProjetsCharger|ProjOuvrir|ProjExportLire|DataSourceInfo)\b', s):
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
    if re.match(r'^(Blank\(\)|Value\(|ParamNombre\(|IfError\(Value)', s):
        return 'valeur'
    return 'autre:' + s[:30]


FONCTIONS_FX = set('''If Switch With IfError IsError IsBlank IsEmpty Coalesce CountRows CountIf Sum Min Max Round RoundDown RoundUp Mod Abs
Value Text Len Left Right Mid Find Substitute Trim Upper Lower StartsWith EndsWith Split Concat Concatenate Char EncodeUrl Table ForAll
Filter LookUp Sort SortByColumns Distinct First Last FirstN LastN Index Sequence AddColumns IsMatch Match RGBA ColorValue Now Today
DateDiff User DataSourceInfo Launch Navigate Set UpdateContext Select Reset ClearCollect Collect Clear UpdateIf RemoveIf Patch Back
Notify Blank Not And Or Int Ungroup Date Year Month Day Defaults Average'''.split())


# ====================================================================== 1-8. contrôles statiques
REF_NOMBRES = None


def references():
    """Totaux de référence lus dans les consignes (jamais écrits dans ce script) : {nom: valeur}."""
    t17 = re.sub(r'\s+', ' ', open(f'{NORAH}/rounds/T17/CONSIGNE.md', encoding='utf-8').read())
    t21 = re.sub(r'\s+', ' ', open(f'{NORAH}/rounds/T21/CONSIGNE.md', encoding='utf-8').read())
    nb = r'(\d[\d \u00a0\u202f]*\d|\d)'
    n = lambda x: float(re.sub(r'[^\d,]', '', x).replace(',', '.'))  # noqa: E731
    ref = {}
    m = re.search(rf'Budget TVAC (\d+) / {nb} € ; Estimation revue (\d+) / {nb} € ; Engagé (\d+) / {nb} € ; Facturé (\d+) / {nb} €', t17)
    g = m.groups()
    for i, k in enumerate(('Budget', 'Estim', 'Engage', 'Facture')):
        ref[f'n{k}'], ref[f's{k}'] = n(g[2 * i]), n(g[2 * i + 1])
    ref['N'] = n(re.search(r'Projets en cours\*\* \([^)]*\) : \*\*(\d+)\*\*', t17).group(1))
    m = re.search(rf'écart \+{nb} € sur (\d+), engagement ([\d,]+) % sur (\d+), facturation ([\d,]+) % sur (\d+) ; A (\d+), B (\d+), C (\d+), D (\d+)', t21)
    g = m.groups()
    ref.update(ecart=n(g[0]), nEcart=n(g[1]), tEng=n(g[2]), nEng=n(g[3]), tFact=n(g[4]), nFact=n(g[5]), A=n(g[6]), B=n(g[7]), C=n(g[8]), D=n(g[9]))
    return ref


def statiques(G):
    from fxcheck import check
    import yaml
    A, T, en, ecr, en9, ecr9 = G['A'], G['T'], G['en'], G['ecr'], G['en9'], G['ecr9']
    # 1. YAML
    for nom, y in ecr.items():
        try:
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            doit(False, f'{nom} : YAML invalide {e}')
    print(f'1. module appliqué : {len(ecr)} écrans ({", ".join(sorted(G["nouv"]))} nouveaux ou remplacés), YAML valides')
    # 2. fxcheck, to_fr, bloc
    nouv_mod = {}
    for nom, y in ecr.items():
        p, _ = formules_yaml(y)
        p9 = formules_yaml(ecr9[nom])[0] if nom in ecr9 else {}
        for k, f in p.items():
            if p9.get(k) != f or nom in G['nouv']:
                nouv_mod[(nom,) + k] = f
    for k, f in nouv_mod.items():
        doit(check(f) == 'ok', f'{k} : fxcheck {check(f)}')
        try:
            T.to_fr(f)
        except Exception as e:  # noqa: BLE001
            doit(False, f'{k} : to_fr {e}')
    ajout = en[en.index('//=========== T21 A'):]
    blocs = blocs_app(en)
    for nom, b in blocs.items():
        doit(check(b.rstrip(';')) == 'ok', f'App.Formulas {nom} : fxcheck')
    fr = T.to_fr(en)
    doit(len(fr) >= len(en) and fr.count(';;') >= len(blocs) - 1, 'to_fr App.Formulas')
    for nom in G['nouv']:
        for l in ecr[nom].split('\n'):
            m = re.match(r'^\s+[A-Za-z]+: (=.*)$', l)
            doit(not (m and (': ' in m.group(1) or ' #' in m.group(1))), f'{nom} : formule hors bloc |- : {l[:80]}')
    print(f'2. fxcheck et to_fr : {len(nouv_mod)} formules nouvelles ou modifiées, {len(blocs)} blocs d\'App.Formulas ; bloc |- respecté')
    # 3. noms
    tous = []
    par_ecran = {}
    for nom, y in ecr.items():
        _, ctls = formules_yaml(y)
        par_ecran[nom] = ctls
        tous += [c[0] for c in ctls]
    doubles = sorted({n for n in tous if tous.count(n) > 1})
    doit(not doubles, f'noms de contrôles en double : {doubles[:5]}')
    for nom in G['nouv']:
        pref = {'Scr_Projets': 'prj_', 'Scr_ProjMaj': 'pmj_'}[nom]
        mauvais = [c[0] for c in par_ecran[nom] if not c[0].startswith(pref)]
        doit(not mauvais, f'{nom} : préfixe {pref} : {mauvais[:4]}')
    for nom, y in ecr.items():
        doit(not re.search(r'\b(pla|atl|fil)_[A-Za-z]', y) and not re.search(r'\b(Pla|Atl|Fil)[A-Z][a-zA-Z]*\(', y), f'{nom} : nom réservé à la table B')
    doit(not re.search(r'\n(Pla|Atl|Fil)[A-Z]\w*\s*[(=]', en), 'App.Formulas : nom réservé à la table B')
    for n in A.CONTRAT:
        doit(re.search(rf'\b{n}\b', ajout) is not None, f'contrat : {n} absent de la couche A')
    for n in ('ProjetsCharger(relire: Boolean): Void', 'ProjPhaseRang(phase: Text): Number', 'ProjCrans(phase: Text): Number',
              'ProjEnCours(phase: Text): Boolean', 'ProjRegle(lettre: Text, p: TProj): Boolean', 'ProjBassin(site: Text): Text',
              'ProjMontant(v: Number): Text', 'ProjCouv(n: Number, total: Number): Text'):
        doit(n in en, f'contrat : signature {n}')
    rec = re.search(r'ClearCollect\(colProj, ForAll\(colProjSrc As s, \{(.*?)\}\)\)', en).group(1)
    champs = re.findall(r'(\w+): ', rec)
    doit(champs == ['ID', 'Num', 'FM', 'Intitule', 'Phase', 'Site', 'Bassin', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin', 'SuiviAu', 'Source', 'Le'],
         f'contrat : champs de colProj {champs}')
    doit('Set(gProj, {Site: "", Bassin: "", Phase: "", Regle: "", Vue: "pilotage"})' in en, 'contrat : forme de gProj')
    doit('Set(gProjEtat, "lecture")' in en and 'Set(gProjEtat, If(IsBlank(gProjErreur), "pret", "erreur"))' in en and
         set(re.findall(r'gProjEtat (?:=|<>) "(\w*)"', ajout + ''.join(ecr[n] for n in G['nouv']))) <= {'', 'lecture', 'pret', 'erreur'}, 'contrat : états de gProjEtat')
    ajouts = set(re.findall(r'^([A-Za-z]\w*)\s*(?:\(|=|:=)', ajout, re.M))
    hors = sorted(n for n in ajouts if not (n.startswith('Proj') or n in ('TProj', 'TProjs')))
    doit(not hors, f'noms ajoutés hors préfixe Proj : {hors}')
    pose = lambda y: set(re.findall(r'\b(?:Set|ClearCollect|Collect|Clear)\((\w+)', y))  # noqa: E731
    avant = pose(en9).union(*[pose(y) for y in ecr9.values()])
    glob = pose(ajout).union(*[pose(ecr[n]) for n in G['nouv']])
    hors = sorted(n for n in glob - avant if not (n.startswith('gProj') or n.startswith('colProj')))
    doit(not hors, f'variables globales ou collections hors préfixe : {hors}')
    appelees = set()
    for f in list(nouv_mod.values()) + list(blocs.values()):
        appelees |= set(re.findall(r'(?<![\w.\'])([A-Z][A-Za-z0-9]*)\(', re.sub(r'"(?:[^"]|"")*"', '""', f)))
    connues = FONCTIONS_FX | set(blocs) | {'Type', 'Scr'}
    inconnues = sorted(appelees - connues)
    doit(not inconnues, f'fonctions inconnues : {inconnues}')
    ico_tab = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'IcoTab = Table\((.*?)\n\);', en, re.S).group(1))
    ico_2c = re.findall(r'\{k: "([a-z_0-9]+)"', re.search(r'Icones2C = Table\((.*?)\n\);', en, re.S).group(1))
    for nom in G['nouv']:
        for k in re.findall(r'IcoSvg\("([a-z_0-9]+)"', ecr[nom]):
            doit(k in ico_tab, f'{nom} : IcoSvg("{k}") absente')
        for k in re.findall(r'Ico2C\("([a-z_0-9]+)"', ecr[nom]):
            doit(k in ico_2c, f'{nom} : Ico2C("{k}") absente')
    print(f'3. {len(tous)} noms de contrôles uniques ; préfixes prj et pmj ; contrat commun respecté ({len(A.CONTRAT)} noms réservés, champs de colProj, gProj, '
          f'gProjEtat) ; fonctions et icônes connues')
    # 4. IfError
    n_if = 0
    sources = list(nouv_mod.items()) + [(('App.Formulas', n), b) for n, b in blocs.items() if re.match(r'\w+\([^)]*\)\s*:\s*Void', b)]
    comport = re.compile(r'\b(Set|UpdateContext|Collect|ClearCollect|Clear|Patch|Navigate|RemoveIf|UpdateIf|Launch|Reset|Select)\(')
    for k, f in sources:
        for m in re.finditer(r'\bIfError\(', f):
            a = args_haut(f[m.start():], len('IfError'))
            if not any(comport.search(x) for x in a[:2]):
                continue                                         # IfError de valeur (calcul pur) : hors de ce contrôle
            ty = [type_fin(x) for x in a[:2]]
            n_if += 1
            ok = len(ty) == 2 and ty[0] == ty[1] and not ty[0].startswith(('autre', 'mélangé'))
            ok = ok or (ty[1] == 'valeur' and len(a) == 2 and 'Blank()' in a[1])
            doit(ok, f'{k} : IfError {ty} : {f[m.start():m.start() + 90]}')
    print(f'4. IfError : {n_if} paires de même type')
    # 5. navigation
    ecrans_b = {'Scr_ProjPlanning', 'Scr_ProjAtlas', 'Scr_ProjFile'}
    for nom in G['nouv']:
        for cible in re.findall(r'Navigate\((\w+)', ecr[nom]):
            doit(cible in ecr or cible in ecrans_b, f'{nom} : Navigate vers {cible} inexistant')
    vers_b = sorted({c for n in G['nouv'] for c in re.findall(r'Navigate\((\w+)', ecr[n]) if c in ecrans_b})
    print(f'5. navigation : cibles existantes ; écrans de la table B (contrat) : {", ".join(vers_b)}')
    # 6. écritures
    sources_sp = {"'Liste des projets'", "'Journal des modifications des projets'", "'Exports MIHA'", "'Journal des exports'", "'MIHA - Paramètres'"}
    for nom, y in ecr.items():
        p, _ = formules_yaml(y)
        p9 = formules_yaml(ecr9[nom])[0] if nom in ecr9 and nom not in G['nouv'] else {}
        for k, f in p.items():
            if p9.get(k) == f:
                continue                                         # formule existante, inchangée : pas une écriture de ce lot
            for m in re.finditer(r'\b(Patch|Collect|ClearCollect|Remove|RemoveIf|UpdateIf|SubmitForm)\(', f):
                cible = args_haut(f[m.start():], len(m.group(1)))[0].strip()
                if cible in sources_sp or cible.startswith("'"):
                    permis = (nom == 'Scr_ProjMaj' and m.group(1) == 'Patch' and cible in ("'Liste des projets'", "'Journal des modifications des projets'")) or \
                             (nom == 'Scr_ProjParam' and m.group(1) == 'Patch' and cible == "'MIHA - Paramètres'")
                    doit(permis, f'{nom}.{k} : écriture {m.group(1)}({cible})')
    for b in blocs.values():
        for m in re.finditer(r'\b(Patch|Collect|ClearCollect|Remove|RemoveIf|UpdateIf)\(', b):
            cible = args_haut(b[m.start():], len(m.group(1)))[0].strip()
            doit(not cible.startswith("'") or m.group(1) in ('Patch',) and False or not cible.startswith("'"), f'App.Formulas : écriture {m.group(1)}({cible})')
    nb_patch = sum(len(re.findall(r"Patch\('(Liste des projets|Journal des modifications des projets)'", ecr[n])) for n in G['nouv'])
    print(f'6. écritures : {nb_patch} Patch, tous dans Scr_ProjMaj, sur « Liste des projets » et le journal ; aucune autre écriture sur une source')
    # 7. aucun nombre des totaux de référence
    ref = references()
    motifs = set()
    for k in ('sBudget', 'sEstim', 'sEngage', 'sFacture', 'ecart'):
        v = int(ref[k])
        motifs |= {str(v), f'{v:,}'.replace(',', ' '), f'{v:,}'.replace(',', ' '), f'{v / 1e6:.2f}', f'{v / 1e6:.2f}'.replace('.', ',')}
    for k in ('tEng', 'tFact'):
        motifs |= {f'{ref[k]:.1f}', f'{ref[k]:.1f}'.replace('.', ','), f'{ref[k] / 100:.3f}'}
    motifs.add(str(int(ref['N'])))
    textes = {'t21_a.py': open(os.path.join(ICI, 't21_a.py'), encoding='utf-8').read(), 'App.Formulas (ajout)': en[len(en9):]}
    textes.update({n: ecr[n] for n in G['nouv']})
    for qui, t in textes.items():
        for m in sorted(motifs):
            doit(not re.search(rf'(?<![\d.,]){re.escape(m)}(?![\d])', t), f'{qui} : nombre de référence écrit en dur : {m}')
    print(f'7. aucun des {len(motifs)} nombres de référence (sommes, écart, taux, nombre de projets) dans t21_a.py ni dans les formules produites')
    # 8. accessibilité
    for nom in G['nouv']:
        p, ctls = formules_yaml(ecr[nom])
        h1 = [c for (c, k), f in p.items() if k == 'Role' and 'Heading1' in f]
        doit(len(h1) == 1, f'{nom} : {len(h1)} titres de niveau 1')
        for c, typ, gal in ctls:
            if (c, 'OnSelect') in p and not typ.startswith('Label') and c not in (f'{nom[:0]}',):
                doit((c, 'AccessibleLabel') in p, f'{nom}.{c} : cliquable sans AccessibleLabel')
                if typ.startswith('Rectangle'):
                    doit((c, 'FocusedBorderThickness') in p or (c, 'TabIndex') in p and p[(c, 'TabIndex')] == '-1', f'{nom}.{c} : focus non visible')
            if typ.startswith(('Classic/TextInput', 'Classic/DropDown', 'Gallery')):
                doit((c, 'AccessibleLabel') in p, f'{nom}.{c} : {typ} sans AccessibleLabel')
    print('8. accessibilité : un titre de niveau 1 par écran ; AccessibleLabel sur tout ce qui se clique, chaque champ et chaque galerie ; focus visible')
    G['nouv_mod'] = nouv_mod
    G['ref'] = ref


# ====================================================================== 9. simulation (interprète pfx de T20 B, complété en mémoire)
def interprete():
    pfx = _charge('pfx_t20b', f'{NORAH}/rounds/T20/B/pfx.py')
    fmt_n0, fmt_d0 = pfx.fmt_nombre, pfx.fmt_date

    def fmt_nombre(x, f):
        if f.startswith('#,##0'):
            s = fmt_n0(x, f.replace('#,##0', '0'))
            ent, _, dec = s.lstrip('-').partition('.')
            ent = f'{int(ent):,}'
            return ('-' if s.startswith('-') else '') + ent + ('.' + dec if dec else '')
        return fmt_n0(x, f)

    def fmt_date(d, f):
        if 'fff' in f:
            a, b = f.split('fff', 1)
            return fmt_d0(d, a) + f'{d.microsecond // 1000:03d}' + fmt_d0(d, b)
        return fmt_d0(d, f)
    pfx.fmt_nombre, pfx.fmt_date = fmt_nombre, fmt_date

    class Liste(pfx.Liste):
        """Liste SharePoint simulée : création par Patch(source, Defaults(source), …), droits de modification et de création."""

        def __init__(s, nom, lignes, qui='Anand Reckem', modifier=True, creer=True):
            super().__init__(nom, lignes, qui)
            s.modifier, s.creer = modifier, creer
            s.pannes_creation = 0

        def patch(s, base, chg, quand):
            if base.get('__defauts__'):
                if s.panne_ecriture or s.pannes_creation:
                    s.pannes_creation = max(0, s.pannes_creation - 1)
                    raise pfx.Err(s.panne_ecriture or 'Le serveur a refusé la création de l\'élément.')
                ligne = dict(chg)
                ligne['ID'] = float(max([l['ID'] for l in s.lignes] + [0]) + 1)
                ligne['Créé'] = quand
                ligne['Créé par'] = {'DisplayName': s.qui, 'Email': ''}
                s.lignes.append(ligne)
                s.ecritures.append(('création', dict(chg)))
                return copy.deepcopy(ligne)
            return super().patch(base, chg, quand)

    class RT(pfx.Runtime):
        """Runtime complété : fonctions de comportement (Void), dates, Ungroup, Defaults, Max/Min sur une table, contexte par écran,
        Navigate avec contexte, liste déroulante classique."""

        def __init__(s, *a, **k):
            s.locs, s.courant = {}, None
            super().__init__(*a, **k)
            s.void = set(re.findall(r'^(\w+)\([^)]*\)\s*:\s*Void\s*=', a[0], re.M))
            s.navs = []

        @property
        def loc(s):
            return s.locs.setdefault(s.courant, {})

        @loc.setter
        def loc(s, v):
            pass

        def prop(s, ctl, prop, item=None):
            if prop == 'Selected' and ctl.type.startswith('Classic/DropDown'):
                cle = s._cle(ctl, item)
                return {'Value': s.saisies[cle] if cle in s.saisies else pfx.texte(s.prop(ctl, 'Default', item))}
            return super().prop(ctl, prop, item)

        def appel(s, f, args, cx):
            E = lambda a, c=cx: s.eval(a, c)  # noqa: E731
            if f in s.void:
                params, corps = s.udf[f]
                vals = [E(a) for a in args]
                corps = corps.strip()
                assert corps.startswith('{') and corps.endswith('}'), f
                return s.eval(pfx.analyse(corps[1:-1]), pfx.Ctx(s, None, None, [dict(zip(params, vals))], True)) or True
            if f == 'Ungroup':
                t = pfx.table_de(E(args[0]))
                col = E(args[1]) if args[1][0] == 'str' else args[1][1]
                return [dict(r) for g in t for r in pfx.table_de(g[col])]
            if f in ('Max', 'Min') and len(args) == 2 and (args[0][0] == 'as' or isinstance(E(args[0]), (list, pfx.Liste))):
                src, nom = s._src_as(args[0], cx)
                if isinstance(src, list) and (not src or isinstance(src[0], dict)):
                    vals = [s.eval(args[1], c2) for r, c2 in s._par_ligne(src, nom, cx)]
                    vals = [v for v in vals if v is not None and v != '']
                    if not vals:
                        return None
                    return (max if f == 'Max' else min)(vals)
            if f == 'Defaults':
                return {'__defauts__': True}
            if f == 'Navigate':
                if not cx.comport:
                    raise pfx.Err('Navigate hors comportement')
                cible = E(args[0])
                ctx = E(args[2]) if len(args) > 2 else {}
                s.navs.append((str(cible), ctx))
                s.nav.append(str(cible))
                return True
            return super().appel(f, args, cx)

        def fn_simple(s, f, v):
            if f == 'Today':
                m = s.maintenant
                return datetime(m.year, m.month, m.day)
            if f == 'Date':
                y, mo, d = (int(pfx.nombre(x)) for x in v)
                y += (mo - 1) // 12
                mo = (mo - 1) % 12 + 1
                return datetime(y, mo, 1) + timedelta(days=d - 1)
            if f in ('Year', 'Month', 'Day'):
                if v[0] is None:
                    return None
                return float(getattr(v[0], {'Year': 'year', 'Month': 'month', 'Day': 'day'}[f]))
            if f == 'DataSourceInfo':
                quoi = str(v[1])
                if quoi == 'DataSourceInfo.EditPermission':
                    return getattr(v[0], 'modifier', s.droit)
                if quoi == 'DataSourceInfo.CreatePermission':
                    return getattr(v[0], 'creer', s.droit)
            return super().fn_simple(f, v)

        # écrans : OnHidden de l'écran quitté, contexte du Navigate, OnVisible de l'écran ouvert
        def ouvre(s, ecran, ctx=None):
            if s.courant and 'OnHidden' in s.ecrans[s.courant].props:
                s.eval(pfx.analyse(s.ecrans[s.courant].props['OnHidden'][1:]), pfx.Ctx(s, comport=True))
            s.courant = ecran
            s.loc.update(ctx or {})
            s.eval(pfx.analyse(s.ecrans[ecran].props['OnVisible'][1:]), pfx.Ctx(s, comport=True))

        def suit(s):
            """Suit le dernier Navigate (s'il y en a un)."""
            if s.navs:
                cible, ctx = s.navs.pop()
                s.navs.clear()
                if cible in s.ecrans:
                    s.ouvre(cible, ctx)
                return cible
            return None

    return pfx, Liste, RT


def donnees():
    """Données réelles (rounds/T17/data) mises sous la forme des listes SharePoint (noms affichés) ; ce qui n'y est pas est dit."""
    P = json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8'))
    D = json.load(open(f'{DATA}/dates_projets.json', encoding='utf-8'))
    S = json.load(open(f'{DATA}/suivi_au.json', encoding='utf-8'))
    d = lambda x: datetime.strptime(x, '%Y-%m-%d') if x else None  # noqa: E731
    fichier = 'CB_P1 7 sites_TR 2026 3.xlsx'     # fichier du suivi du 8/12 (rounds/T17/CONSIGNE.md) ; la liste y ajoute bassin et ligne
    projets = []
    for i, p in enumerate(P, 1):
        dt = D.get(p['id'], {})
        projets.append({
            'ID': float(i), 'Title': p['id'], 'NumFM': p['fm'] or None, 'Description': p['title'], 'Statut': {'Value': p['phase']},
            'Site': {'Value': p['site']}, 'Budget TVAC': p['budget'], 'Estimation revue TVAC': p['revised'], 'Engagé réel TVAC': p['engaged'],
            'Facturé TVAC': p['invoiced'], 'Début': d(dt.get('debut')), 'Fin': d(dt.get('fin')), 'Suivi budgétaire au': d(S.get(p['id'])),
            'Source du suivi': fichier if S.get(p['id']) == '2026-12-08' else None, 'Nature de ligne': {'Value': 'Projet'},
            'Modifié': datetime(2026, 12, 8, 18, 0), 'Modifié par': {'DisplayName': 'compte non relevé', 'Email': ''}})
    # essai seulement : lignes « Sous-total site » et « Total bassin » (sommes de leurs projets) : elles ne doivent jamais entrer dans colProj
    n = len(projets)
    for k, site in enumerate(sorted({p['site'] for p in P if p['site'] != 'HEL'}), 1):
        ps = [p for p in P if p['site'] == site]
        somme = lambda c: sum(p[c] for p in ps if p[c] is not None) or None  # noqa: E731
        projets.append({'ID': float(n + k), 'Title': f'ST-{site}', 'NumFM': None, 'Description': f'Sous-total {site}', 'Statut': {'Value': None},
                        'Site': {'Value': site}, 'Budget TVAC': somme('budget'), 'Estimation revue TVAC': somme('revised'), 'Engagé réel TVAC': somme('engaged'),
                        'Facturé TVAC': somme('invoiced'), 'Début': None, 'Fin': None, 'Suivi budgétaire au': None, 'Source du suivi': None,
                        'Nature de ligne': {'Value': 'Sous-total site'}, 'Modifié': datetime(2026, 12, 8, 18, 0), 'Modifié par': {'DisplayName': '', 'Email': ''}})
    id21 = next(r['ID'] for r in projets if r['Title'] == '000021')
    journal = [  # rounds/T17/CONSIGNE.md : une ligne fictive décrite ; la seconde n'est connue que par son existence (contenu non relevé)
        {'ID': 1.0, 'Title': "FICTIF – CHJ – Révision de l'estimation des urgences", 'Projet': {'Id': id21, 'Value': '000021'},
         'Date du fichier de contrôle budgétaire': datetime(2026, 12, 3), 'Date de l’événement': None, 'Site': 'CHJ', 'Champ modifié': 'Estimation revue TVAC',
         'Ancienne valeur': '120000', 'Nouvelle valeur': '135000', 'Motif': 'Simulation de révision après adaptation du phasage des travaux',
         'Fichier de contrôle budgétaire': 'DEMO_CHJ_Controle_budgetaire_2026-12-03.xlsx', 'Donnée fictive': True, 'Nature': None, 'Mise à jour': None,
         'Créé': None, 'Créé par': {'DisplayName': 'Anand Reckem', 'Email': ''}},
        {'ID': 2.0, 'Title': None, 'Projet': None, 'Date du fichier de contrôle budgétaire': None, 'Date de l’événement': None, 'Site': None,
         'Champ modifié': None, 'Ancienne valeur': None, 'Nouvelle valeur': None, 'Motif': None, 'Fichier de contrôle budgétaire': None, 'Donnée fictive': True,
         'Nature': None, 'Mise à jour': None, 'Créé': None, 'Créé par': None},
    ]
    exports = [  # la bibliothèque : deux dossiers, aucun fichier
        {'ID': 1.0, '{FilenameWithExtension}': 'Exports', '{Link}': '', '{IsFolder}': True, 'Title': None, 'Type de fichier': None, 'Projet': None,
         'Mise à jour': None, 'Nature': None, 'Date du document': None, 'Description': None, 'Créé': datetime(2026, 12, 9, 20, 30), 'Créé par': None},
        {'ID': 2.0, '{FilenameWithExtension}': 'Justificatifs', '{Link}': '', '{IsFolder}': True, 'Title': None, 'Type de fichier': {'Value': 'Justificatif'},
         'Projet': None, 'Mise à jour': None, 'Nature': None, 'Date du document': None, 'Description': None, 'Créé': datetime(2026, 12, 9, 20, 30), 'Créé par': None},
    ]
    don_b = _charge('donnees_t20b', f'{NORAH}/rounds/T20/B/donnees_b.py')
    return projets, journal, exports, don_b.lignes()


def export_simule(statut):
    """Ligne SIMULÉE de « Journal des exports » (la liste réelle n'en a aucune) : seulement pour montrer les états du panneau."""
    textes = {'En cours': dict(Etape='3/6 Remplissage du classeur'), 'Prêt': dict(Controle='Contrôle réussi : texte renvoyé par le flux.'),
              'À vérifier': dict(Controle='Écart sur un indicateur : texte renvoyé par le flux.'),
              'Erreur': dict(Message='Message d\'erreur renvoyé par le flux.')}[statut]
    return {'ID': 1.0, 'Title': 'simulation', 'Statut': {'Value': statut}, 'Étape': textes.get('Etape'), 'Classeur': 'https://exemple.invalid/classeur' if statut in
            ('Prêt', 'À vérifier') else None, 'PDF': 'https://exemple.invalid/pdf' if statut == 'Prêt' else None, 'Contrôle': textes.get('Controle'),
            'Message': textes.get('Message'), 'Lancé par': 'Anand Reckem', 'Adresse du lanceur': 'anand.reckem@helora.be', 'Créé': datetime(2026, 12, 9, 21, 20),
            'Projets exportés': None, 'Suivi budgétaire au': None}


class Monde:
    """Un état simulé de l'appli : listes, droits, thème ; écrans du module chargés dans un Runtime."""

    def __init__(s, G, I, sombre=True, droit=True, panne=None, exports=None, params=None, maintenant=None):
        pfx, Liste, RT = I
        projets, journal, bib, prm = donnees()
        s.lp = Liste('Liste des projets', projets, modifier=droit)
        s.lj = Liste('Journal des modifications des projets', journal, creer=droit)
        s.bx = Liste('Exports MIHA', bib)
        s.le = Liste('Journal des exports', exports or [])
        s.prm = Liste('MIHA - Paramètres', params if params is not None else prm)
        s.lp.panne_lecture = panne
        ecr = G['ecr']
        s.rt = RT(G['en'], [ecr[n] for n in ('Scr_Projets', 'Scr_ProjMaj', 'Scr_ProjParam')], [s.lp, s.lj, s.bx, s.le, s.prm],
                  maintenant=maintenant or datetime(2026, 12, 9, 23, 40), droit=droit)
        rt = s.rt
        rt.glob.update({'gSombre': sombre, 'gPal': rt.nommee('PalSombre' if sombre else 'PalClair'), 'gAnim': True, 'gRail': False, 'gMsg': '',
                        'gCharge': '', 'gNav': rt.formule('NavVide()'), 'gDlgMetier': None, 'gRech': None})
        rt.cols['colRech'] = []
        s.pfx = pfx

    def ouvre(s, ecran, **ctx):
        s.rt.ouvre(ecran, ctx)
        return s

    def clic(s, nom, item=None):
        s.rt.execute(s.rt.ctls[nom], 'OnSelect', item)
        s.rt.suit()
        return s

    def items(s, gal):
        return s.rt.items(s.rt.ctls[gal])

    def ligne(s, gal, **cond):
        for it in s.items(gal):
            if all(it.get(k) == v for k, v in cond.items()):
                return it
        raise KeyError((gal, cond))

    def txt(s, nom, item=None):
        return s.pfx.texte(s.rt.prop(s.rt.ctls[nom], 'Text', item)).replace(' ', ' ')

    def vis(s, nom, item=None):
        c = s.rt.ctls[nom]
        return 'Visible' not in c.props or s.pfx.vrai(s.rt.prop(c, 'Visible', item))

    def tape(s, nom, texte):
        s.rt.saisies[(nom, None)] = texte

    def f(s, formule):
        return s.rt.formule(formule)


def simulation(G, I):
    ref = G['ref']
    P = json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8'))
    # calcul indépendant en Python (R1 à R6, points A à D) sur les mêmes données
    num = lambda x: x is not None  # noqa: E731
    py = {'N': len(P)}
    for k, c in (('Budget', 'budget'), ('Estim', 'revised'), ('Engage', 'engaged'), ('Facture', 'invoiced')):
        py[f's{k}'], py[f'n{k}'] = sum(p[c] for p in P if num(p[c])), sum(1 for p in P if num(p[c]))
    comp = [p for p in P if num(p['budget']) and num(p['revised']) and p['budget'] > 0]
    ce = [p for p in P if num(p['budget']) and num(p['engaged']) and p['budget'] > 0]
    cf = [p for p in P if num(p['budget']) and num(p['invoiced']) and p['budget'] > 0]
    py.update(ecart=sum(p['revised'] - p['budget'] for p in comp), nEcart=len(comp), tEng=100 * sum(p['engaged'] for p in ce) / sum(p['budget'] for p in ce),
              nEng=len(ce), tFact=100 * sum(p['invoiced'] for p in cf) / sum(p['budget'] for p in cf), nFact=len(cf))
    py['A'] = sum(1 for p in P if num(p['budget']) and num(p['engaged']) and p['budget'] > 0 and p['engaged'] > p['budget'])
    py['B'] = sum(1 for p in P if num(p['budget']) and num(p['revised']) and p['budget'] > 0 and p['revised'] > p['budget'] * 1.1)
    py['C'] = sum(1 for p in P if (num(p['budget']) and p['budget'] == 0 and num(p['revised'])) or (num(p['engaged']) and num(p['invoiced']) and p['invoiced'] > p['engaged']))
    py['D'] = sum(1 for p in P if p['phase'] == 'Exécution' and not any(num(p[c]) for c in ('budget', 'revised', 'engaged', 'invoiced')))
    for k, v in ref.items():
        ok = abs(py[k] - v) < (0.06 if k in ('tEng', 'tFact') else 0.5)
        doit(ok, f'calcul Python {k} = {py[k]} ≠ référence {v}')

    M = Monde(G, I).ouvre('Scr_Projets')
    rt = M.rt
    doit(rt.glob.get('gProjEtat') == 'pret', f'chargement : gProjEtat = {rt.glob.get("gProjEtat")} ({rt.glob.get("gProjErreur")})')
    doit(len(rt.cols['colProj']) == len(P), f'colProj : {len(rt.cols["colProj"])} lignes (lignes « Sous-total » exclues)')
    doit(set(rt.cols['colProj'][0]) == set(G['A'].PREC[1:-1].split(', ') and ['ID', 'Num', 'FM', 'Intitule', 'Phase', 'Site', 'Bassin', 'Budget', 'Estim',
                                                                              'Engage', 'Facture', 'Debut', 'Fin', 'SuiviAu', 'Source', 'Le']), 'forme de colProj')
    EC = 'Filter(colProj, ProjEnCours(Phase))'
    val = {'N': M.f(f'CountRows({EC})')}
    for k in ('Budget', 'Estim', 'Engage', 'Facture'):
        val[f's{k}'], val[f'n{k}'] = M.f(f'ProjSomme({EC}, "{k}")'), M.f(f'ProjNb({EC}, "{k}")')
    val.update(ecart=M.f(f'ProjEcart({EC})'), nEcart=M.f(f'ProjNbComp({EC}, "Estim")'), tEng=100 * M.f(f'ProjTaux({EC}, "Engage")'),
               nEng=M.f(f'ProjNbComp({EC}, "Engage")'), tFact=100 * M.f(f'ProjTaux({EC}, "Facture")'), nFact=M.f(f'ProjNbComp({EC}, "Facture")'))
    for l in 'ABCD':
        val[l] = M.f(f'CountIf({EC}, ProjRegle("{l}", ThisRecord))')
    for k, v in ref.items():
        doit(abs(val[k] - v) < (0.06 if k in ('tEng', 'tFact') else 0.5), f'MIHA {k} = {val[k]} ≠ référence {v}')
    # ce qui s'affiche dans le panneau Groupe
    mts = M.items('prj_galMontants')
    aff = [(M.txt('prj_lblGrMV', m), M.txt('prj_lblGrMN', m), M.txt('prj_lblGrMR', m)) for m in mts]
    regles = [(r['Lettre'], M.txt('prj_lblGrAC', r)) for r in M.items('prj_galRegles')]
    doit([int(float(n)) for _, n in regles] == [int(ref[l]) for l in 'ABCD'], f'points d\'attention affichés {regles}')
    doit(M.txt('prj_lblGrPied').startswith('Journal des modifications : 0 ligne réelle, 2 lignes fictives exclues des calculs'), M.txt('prj_lblGrPied'))
    print('9. simulation sur les données réelles (rounds/T17/data, 119 projets en cours) :')
    print('   référence (consignes) = calcul Python = MIHA :', ', '.join(f'{k} {val[k]:.6g}' for k in ref))
    print('   panneau Groupe :', ' | '.join(' '.join(a) for a in aff))
    print('   points d\'attention :', ', '.join(f'{l} {n}' for l, n in regles))
    tab = {r['Code'] or r['Type']: r for r in M.items('prj_galTab')}
    doit(tab['CHJ']['N'] == 25 and tab['total']['N'] == ref['N'], 'tableau : Jolimont et total')
    print('   tableau :', ' | '.join(f'{r["Nom"]} {int(r["N"])} {M.txt("prj_lblTabBudget", r)} {M.txt("prj_lblTabBudgetN", r)} {M.txt("prj_lblTabMes", r)} '
                                   f'{M.txt("prj_lblTabMesN", r)}' for r in M.items('prj_galTab')[:2] + M.items('prj_galTab')[-1:]))
    # Jolimont : groupes de phase, ordre
    M.clic('prj_btnTab', tab['CHJ'])
    li = M.items('prj_galListe')
    ent = [(r['Phase'], int(r['N'])) for r in li if r['Entete']]
    doit(sum(1 for r in li if not r['Entete']) == 25, 'Jolimont : 25 projets')
    print('   Jolimont, groupes de phase :', ent, '; titre :', M.txt('prj_lblLiT'), '·', M.txt('prj_lblLiSous'))
    budgets = [r['Budget'] for r in li if not r['Entete'] and r['Phase'] == 'Exécution']
    renseignes = [b for b in budgets if b is not None]
    doit(renseignes == sorted(renseignes, reverse=True) and budgets[:len(renseignes)] == renseignes, 'ordre : budget décroissant, puis vides')
    # vue 000021
    r21 = next(r for r in li if r.get('Num') == '000021')
    M.clic('prj_btnLiLigne', r21)
    vue = [M.txt('prj_lblVuNum'), M.txt('prj_lblVuInt'), M.txt('prj_lblVuRap'), M.txt('prj_lblVuRang'), M.txt('prj_lblVuRetour')]
    doit('51,0 %' in vue[2] and '30,9 %' in vue[2] and 'non calculable' in vue[2], f'vue 000021 : {vue[2]}')
    doit(not M.vis('prj_galJournal') and M.vis('prj_lblJoVide'), 'vue 000021 : journal réel vide, ligne fictive masquée')
    M.clic('prj_btnVuFic')
    jo = M.items('prj_galJournal')
    doit(len(jo) == 2 and jo[0]['Fictif'] and M.txt('prj_lblJoEnt', jo[0]).startswith('Ligne fictive · fichier du 03/12/2026 · 1 changement'), f'journal fictif {jo}')
    doit(M.txt('prj_lblJoChg', jo[1]) == 'Estimation revue TVAC : 120 000 € → 135 000 €', M.txt('prj_lblJoChg', jo[1]))
    print('   vue projet :', ' | '.join(vue), '| journal fictif :', M.txt('prj_lblJoEnt', jo[0]), '/', M.txt('prj_lblJoChg', jo[1]))
    M.clic('prj_btnVuOdates')
    dates = [(M.txt('prj_lblDaL', r), M.txt('prj_lblDaV', r)) for r in M.items('prj_galDates')]
    print('   dates et suivi :', dates)
    # règle D (13 projets), retour au groupe
    M.clic('prj_btnVuRetour')
    doit(not rt.loc.get('locProjet'), 'retour de la vue projet vers la liste')
    M.clic('prj_btnLiFermer')
    M.clic('prj_btnGrA', next(r for r in M.items('prj_galRegles') if r['Lettre'] == 'D'))
    li = M.items('prj_galListe')
    doit(sum(1 for r in li if not r['Entete']) == ref['D'], 'règle D : liste')
    print('   point d\'attention D :', M.txt('prj_lblLiT'), '·', M.txt('prj_lblLiSous'))
    # ouverture depuis la table B (planning) : onglet Dates, retour vers le planning, gProj intact
    M2 = Monde(G, I)
    M2.rt.courant = None
    M2.ouvre('Scr_Projets', locProjet='000210', locOnglet='dates', locRetour='planning')
    doit(M2.vis('prj_galDates') and M2.txt('prj_lblVuRetour') == 'Planning' and not M2.vis('prj_btnVuSuiv'), 'ouverture depuis le planning')
    fin = [M2.txt('prj_lblDaV', r) for r in M2.items('prj_galDates')]
    doit(fin[2].startswith('Fin dépassée'), f'000210 : fin dépassée {fin}')
    M2.rt.execute(M2.rt.ctls['prj_btnVuRetour'], 'OnSelect')
    doit(M2.rt.navs and M2.rt.navs[-1][0] == 'Scr_ProjPlanning', 'retour vers Scr_ProjPlanning')
    print('   depuis le planning (000210) :', fin[:3], '→ retour', M2.rt.navs[-1][0])
    # états : lecture, erreur, lecture seule
    M3 = Monde(G, I, panne='La liste « Liste des projets » est introuvable sur le site.').ouvre('Scr_Projets')
    doit(M3.rt.glob['gProjEtat'] == 'erreur' and M3.vis('prj_lblEtatTexte') and not M3.vis('prj_galRegles'), 'erreur de lecture')
    doit(all(M3.txt('prj_lblTabBudget', r) == '—' for r in M3.items('prj_galTab')), 'erreur : aucun montant au tableau')
    M4 = Monde(G, I, droit=False).ouvre('Scr_Projets', locProjet='000208')
    doit(not M4.vis('prj_btnVuMaj') and M4.vis('prj_btnVuDepot') and M4.vis('prj_lblVuCad'), 'lecture seule : Mettre à jour absent, dépôt présent')
    M4.clic('prj_btnVuMaj') if False else None
    M4.rt.execute(M4.rt.ctls['prj_btnVuDepot'], 'OnSelect')
    M4.rt.suit()
    doit(M4.rt.courant == 'Scr_ProjMaj' and M4.vis('pmj_lblDeZone') and not M4.vis('pmj_txtBudget'), 'dépôt : honnête, flux absent')
    # paramètres illisibles : règle B non calculée, jamais une valeur supposée
    _, _, _, prm = donnees()
    for x in prm:
        if x['Title'] == 'Projets.SeuilEstimation':
            x['Valeur'] = '10 %'
    M5 = Monde(G, I, params=prm).ouvre('Scr_Projets')
    rb = next(r for r in M5.items('prj_galRegles') if r['Lettre'] == 'B')
    doit(M5.txt('prj_lblGrAC', rb) == '—' and 'non calculé' in M5.txt('prj_lblGrAD', rb), 'seuil illisible : règle B non calculée')
    # export : aucune ligne (flux absent), puis les cinq états lus
    M.clic('prj_btnExport')
    doit(M.txt('prj_lblExT') == 'Exporter le classeur' and "flux d'export n'est pas installé" in M.txt('prj_lblExFlux') and
         M.txt('prj_lblExAncien') == 'Aucun export lancé à votre nom.', 'export : aucune ligne')
    for st, titre in (('En cours', 'Export en cours'), ('Prêt', 'Classeur prêt'), ('À vérifier', 'Classeur à vérifier'), ('Erreur', 'Export en erreur')):
        Mx = Monde(G, I, exports=[export_simule(st)]).ouvre('Scr_Projets')
        Mx.clic('prj_btnExport')
        doit(Mx.txt('prj_lblExT') == titre and Mx.txt('prj_lblExport') == titre, f'export {st} : {Mx.txt("prj_lblExT")}')
    print('   états : lecture impossible (aucun montant), lecture seule (dépôt seul), seuil illisible (règle B « — »), export : aucun export + 4 états lus')
    G['py'] = py
    maj(G, I)


def maj(G, I):
    """Mise à jour : refus, succès, conflit, échec d'écriture, journal incomplet puis complété. Valeurs d'essai (jamais montrées en maquette)."""
    M = Monde(G, I).ouvre('Scr_Projets', locProjet='000021')
    M.clic('prj_btnVuMaj')
    rt = M.rt
    doit(rt.courant == 'Scr_ProjMaj' and M.vis('pmj_txtBudget'), 'ouverture du formulaire')
    doit(M.txt('pmj_lblRes') == 'Aucun changement' and 'nature du changement' in M.txt('pmj_lblManque'), 'formulaire vide : manques')
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and not M.lj.ecritures, 'rien n\'est écrit sans nature ni motif')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Révision de montant'))
    M.tape('pmj_txtEvt', '08/12/2026')
    M.tape('pmj_txtMotif', 'essai')
    M.tape('pmj_txtBudget', '1.167.650')                           # illisible (points de milliers) : refusé, jamais deviné
    doit('Budget TVAC illisible' in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    M.tape('pmj_txtBudget', '')
    M.tape('pmj_txtFin', '31/02/2027')                             # date impossible
    doit('Fin illisible' in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    M.tape('pmj_txtFin', '')
    M.tape('pmj_txtEstim', 'vide')                                 # déjà vide : aucun changement
    doit('au moins un changement' in M.txt('pmj_lblManque'), 'vide sur un vide : pas de changement')
    M.tape('pmj_txtEngage', '600 000')                             # valeur d'essai
    M.tape('pmj_txtFacture', 'vide')                               # effacement explicite
    doit(M.txt('pmj_lblRes') == '2 changements · 2 lignes de journal' and M.txt('pmj_lblManque') == 'Prêt à enregistrer.', M.txt('pmj_lblRes'))
    # conflit : la ligne a changé dans SharePoint pendant la saisie
    l21 = next(l for l in M.lp.lignes if l['Title'] == '000021')
    av = dict(l21)
    l21['Modifié'] = datetime(2026, 12, 9, 23, 41)
    l21['Modifié par'] = {'DisplayName': 'autre encodeur (essai)', 'Email': ''}
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and 'pendant votre saisie' in M.txt('pmj_lblCompteRendu'), f'conflit : {M.txt("pmj_lblCompteRendu")[:80]}')
    # échec d'écriture sur la liste : rien n'est écrit
    M.lp.panne_ecriture = "Accès refusé : vous n'avez pas l'autorisation de modifier cet élément."
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and not M.lj.ecritures and M.txt('pmj_lblCompteRendu').startswith('Enregistrement impossible : rien'), 'échec d\'écriture')
    M.lp.panne_ecriture = None
    # journal incomplet : la 2e ligne est refusée, gardée ; « Réessayer le journal » la réécrit
    M.lj.pannes_creation = 0
    orig = M.lj.patch
    compte = {'n': 0}

    def patch_une_panne(base, chg, quand):
        compte['n'] += 1
        if compte['n'] == 2:
            raise I[0].Err('Le serveur a refusé la création de l\'élément.')
        return orig(base, chg, quand)
    M.lj.patch = patch_une_panne
    M.clic('pmj_btnEnregistrer')
    ecr_p = [e for e in M.lp.ecritures]
    lignes = [c for k, c in M.lj.ecritures if k == 'création']
    doit(len(ecr_p) == 1 and len(lignes) == 1 and len(rt.cols['colProjAttente']) == 1 and 'journal est incomplet' in M.txt('pmj_lblCompteRendu'), 'journal incomplet')
    doit(ecr_p[0][1]['Engagé réel TVAC'] == 600000 and ecr_p[0][1]['Facturé TVAC'] is None and ecr_p[0][1]['Budget TVAC'] == av['Budget TVAC'],
         f'Patch du projet {ecr_p[0][1]}')
    M.lj.patch = orig
    M.clic('pmj_btnRejouer')
    lignes = [c for k, c in M.lj.ecritures if k == 'création']
    doit(len(lignes) == 2 and not rt.cols['colProjAttente'] and 'Journal complété' in M.txt('pmj_lblCompteRendu'), 'journal complété')
    lots = {c['Mise à jour'] for c in lignes}
    doit(len(lots) == 1 and re.fullmatch(r'\d{8}-\d{6}-\d{3}', lots.pop()), 'même « Mise à jour » sur les lignes')
    doit({(c['Champ modifié'], c['Ancienne valeur'], c['Nouvelle valeur']) for c in lignes} ==
         {('Engagé réel TVAC', str(int(av['Engagé réel TVAC'])), '600000'), ('Facturé TVAC', str(int(av['Facturé TVAC'])), '')}, f'lignes {lignes}')
    doit(all(c['Nature'] == {'Value': 'Révision de montant'} and c['Donnée fictive'] is False and c['Projet']['Value'] == '000021' for c in lignes), 'champs du journal')
    print(f'   mise à jour 000021 (valeurs d\'essai) : refus sans nature/motif, montant illisible, date impossible, conflit, échec d\'écriture : rien écrit ; '
          f'succès : 1 Patch, 2 lignes de journal même « Mise à jour » (une refusée puis réécrite)')
    # succès simple : retour à la vue projet avec le message, journal relu
    M = Monde(G, I).ouvre('Scr_Projets', locProjet='000021')
    M.clic('prj_btnVuMaj')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Dates du projet'))
    M.tape('pmj_txtEvt', '08/12/2026')
    M.tape('pmj_txtMotif', 'essai')
    M.tape('pmj_txtDebut', '01/06/2026')                           # valeur d'essai
    M.clic('pmj_btnEnregistrer')
    doit(M.rt.courant == 'Scr_Projets' and M.txt('prj_lblVuMsg').startswith('Mise à jour enregistrée : 1 changement'), f'retour : {M.rt.courant}')
    bl = [r for r in M.items('prj_galJournal') if r['Entete']]
    doit(len(bl) == 1 and M.txt('prj_lblJoEnt', bl[0]).startswith('Mise à jour du 09/12/2026 à 23:40 · 1 changement'), 'bloc de journal')
    print('   succès : retour à la vue projet, « ' + M.txt('prj_lblVuMsg') + ' », bloc « ' + M.txt('prj_lblJoEnt', bl[0]) + ' »')
    # lecture seule : pas de formulaire
    M = Monde(G, I, droit=False).ouvre('Scr_ProjMaj', locMajProjet='000021', locMajMode='maj', locMajRetour='')
    doit(not M.vis('pmj_txtBudget') and M.vis('pmj_lblSansDroit'), 'formulaire : lecture seule')


# ====================================================================== textes qui tiennent, rendu
def largeur(t, taille, gras=False):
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


COUPES = re.compile(r'^(prj|pmj)_(lblApp|lblTheme|lblIndice|lblRes\w*|lblMsg\w*|lblRail\w*|lblFil\d|lblLiInt|lblVuInt|lblJoChg|lblJoMotif|lblJoEnt2|'
                    r'lblJuMeta|lblMajInt|lblDeInt|lblJoJus|lblLiSig|lblVuSig|lblCaInt)$')


def tient(M, ecran):
    """Textes des étiquettes visibles : une ligne qui tient, ou assez de hauteur ; les coupes voulues (« … » + info-bulle) sont listées."""
    pfx, rt = M.pfx, M.rt
    pb = []
    for c in rt.ecrans[ecran].tous():
        if not c.type.startswith('Label@') or COUPES.match(c.nom):
            continue
        gal = c.gal_parente()
        if gal is None:
            items = [None]
        elif gal.gal_parente() is not None or ('Visible' in gal.props and not pfx.vrai(rt.prop(gal, 'Visible'))):
            items = []
        else:
            items = rt.items(gal)
        for itm in items:
            try:
                if 'Visible' in c.props and not pfx.vrai(rt.prop(c, 'Visible', itm)):
                    continue
                t = pfx.texte(rt.prop(c, 'Text', itm)).replace(' ', ' ')
                w, h = float(rt.prop(c, 'Width', itm)), float(rt.prop(c, 'Height', itm))
                taille = float(rt.prop(c, 'Size', itm))
                gras = 'FontWeight' in c.props and 'Semibold' in str(rt.prop(c, 'FontWeight', itm))
            except pfx.Err:
                continue
            gp = lambda k, d: float(rt.prop(c, k, itm)) if k in c.props else d  # noqa: E731
            pl, pr, pt = gp('PaddingLeft', 5), gp('PaddingRight', 5), gp('PaddingTop', 5)
            if not t:
                continue
            if 'Wrap' in c.props and not pfx.vrai(rt.prop(c, 'Wrap', itm)):
                if largeur(t, taille, gras) * 1.1 > w - pl - pr + 0.5:
                    pb.append(f'{ecran}.{c.nom} : « {t[:50]} » ne tient pas sur une ligne ({largeur(t, taille, gras) * 1.1:.0f} > {w - pl - pr:.0f})')
            else:
                nl = nb_lignes(t, w - pl - pr, taille, gras)
                if pt + nl * taille * 4 / 3 * 1.3 > h + 1:
                    pb.append(f'{ecran}.{c.nom} : « {t[:50]} » {nl} lignes dans {h:.0f} px')
    return pb


POIDS = {'FontWeight.Semibold': 600, 'FontWeight.Bold': 700, 'FontWeight.Normal': 400}


class Rendu:
    """HTML d'un écran rendu depuis son YAML : positions, couleurs, textes, visibilités évaluées par les formules elles-mêmes."""

    def __init__(s, M, focus=None):
        s.M, s.rt, s.pfx = M, M.rt, M.pfx
        s.focus = focus

    def p(s, c, prop, item, defaut=None):
        if prop not in c.props:
            return defaut
        try:
            return s.rt.prop(c, prop, item)
        except s.pfx.Err:
            return defaut

    def n(s, c, prop, item, defaut=0):
        v = s.p(c, prop, item, None)
        return defaut if v is None else float(v)

    def ctl(s, c, item, out):
        import html
        if c.type.startswith('Timer@'):
            return
        if 'Visible' in c.props and not s.pfx.vrai(s.p(c, 'Visible', item, False)):
            return
        x, y, w, h = (s.n(c, k, item) for k in ('X', 'Y', 'Width', 'Height'))
        base = f'position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{max(w, 0):.1f}px;height:{max(h, 0):.1f}px;box-sizing:border-box;'
        bt = s.n(c, 'BorderThickness', item, 0)
        bord = f'border:{bt}px {"dashed" if "Dashed" in str(s.p(c, "BorderStyle", item, "")) else "solid"} {s.p(c, "BorderColor", item) or "transparent"};' if bt else ''
        fond = f'background:{s.p(c, "Fill", item) or "transparent"};' if 'Fill' in c.props else ''
        foc = ''
        cle_item = (item.get('ID', item.get('Code')) if isinstance(item, dict) else None)
        if s.focus == (c.nom, cle_item):
            ft = s.n(c, 'FocusedBorderThickness', item, 2)
            foc = f'outline:{ft}px solid {s.p(c, "FocusedBorderColor", item) or s.rt.glob["gPal"]["Focus"]};outline-offset:-{ft}px;'
        t = c.type
        if t.startswith('Rectangle@'):
            if 'Disabled' in str(s.p(c, 'DisplayMode', item, '')):
                fond = fond if 'Fill' in c.props else ''
            out.append(f'<div style="{base}{fond}{bord}{foc}"></div>')
        elif t.startswith('Label@'):
            out.append(s.label(c, item, base, fond, bord))
        elif t.startswith('Image@'):
            src = s.pfx.texte(s.p(c, 'Image', item, '') or '')
            pad = ''.join(f'padding-{k.lower()}:{s.n(c, "Padding" + k, item)}px;' for k in ('Top', 'Bottom', 'Left', 'Right'))
            fit = 'fill' if 'Fill' in str(s.p(c, 'ImagePosition', item, '')) else 'contain'
            img = f'<img src="{html.escape(src, quote=True)}" style="width:100%;height:100%;object-fit:{fit};display:block">' if src else ''
            out.append(f'<div style="{base}{fond}{bord}{pad}{foc}">{img}</div>')
        elif t.startswith('Classic/TextInput@') or t.startswith('Classic/DropDown@'):
            if t.startswith('Classic/DropDown@'):
                txt, indice = s.pfx.texte(s.rt.prop(c, 'Selected', item)['Value']), False
            else:
                txt = s.pfx.texte(s.rt.prop(c, 'Text', item))
                indice = not txt
                if indice:
                    txt = s.pfx.texte(s.p(c, 'HintText', item, ''))
            col = s.p(c, 'Color', item)
            al = {'Align.Right': 'right', 'Align.Center': 'center'}.get(str(s.p(c, 'Align', item, '')), 'left')
            pl, pr = s.n(c, 'PaddingLeft', item, 5), s.n(c, 'PaddingRight', item, 5)
            if t.startswith('Classic/DropDown@'):
                pr = 34
            taille = s.n(c, 'Size', item, 11) * 4 / 3
            multi = 'MultiLine' in str(s.p(c, 'Mode', item, ''))
            ali = 'flex-start;padding-top:6px' if multi else 'center'
            chev = (f'<svg style="position:absolute;right:10px;top:{h / 2 - 4}px" width="12" height="8"><path d="M1 1l5 5 5-5" fill="none" '
                    f'stroke="{s.p(c, "ChevronFill", item)}" stroke-width="1.6"/></svg>') if t.startswith('Classic/DropDown@') else ''
            out.append(f'<div style="{base}{fond}{bord}{foc}display:flex;align-items:{ali};padding:0 {pr}px 0 {pl}px;font-size:{taille:.2f}px;'
                       f'color:{col};{"opacity:.62;font-style:italic;" if indice else ""}text-align:{al}"><span style="width:100%;white-space:'
                       f'{"normal" if multi else "nowrap"};overflow:hidden">{html.escape(txt)}</span>{chev}</div>')
        elif c.galerie:
            out.append(f'<div style="{base}{fond}{bord}overflow:hidden">')
            ts = s.n(c, 'TemplateSize', item, 40) + s.n(c, 'TemplatePadding', item, 0)
            horiz = c.variant == 'Horizontal'
            wrap = int(s.n(c, 'WrapCount', item, 1) or 1)
            for i, it in enumerate(s.rt.items(c, item)):
                if horiz:
                    dx, dy, tw, th = i * ts, 0, ts, h
                else:
                    dx, dy, tw, th = (i % wrap) * (w / wrap), (i // wrap) * ts, w / wrap, ts
                if dy > h or dx > w:
                    break
                out.append(f'<div style="position:absolute;left:{dx}px;top:{dy}px;width:{tw}px;height:{th}px">')
                for e in c.enfants:
                    s.ctl(e, it, out)
                out.append('</div>')
            if 'ShowScrollbar' in c.props and s.pfx.vrai(s.p(c, 'ShowScrollbar', item, False)) and len(s.rt.items(c, item)) * ts > h:
                out.append(f'<div style="position:absolute;right:2px;top:2px;width:4px;height:{h * h / (len(s.rt.items(c, item)) * ts) - 4:.0f}px;'
                           f'background:{s.rt.glob["gPal"]["TraitFort"]};border-radius:2px"></div>')
            out.append('</div>')
        else:
            raise ValueError(f'type non rendu : {t} ({c.nom})')

    def label(s, c, item, base, fond, bord):
        import html
        txt = s.pfx.texte(s.p(c, 'Text', item, ''))
        taille = s.n(c, 'Size', item, 13) * 4 / 3
        wrap = s.pfx.vrai(s.p(c, 'Wrap', item, True))
        pad = {k: s.n(c, 'Padding' + k, item, 5) for k in ('Top', 'Bottom', 'Left', 'Right')}
        va = {'VerticalAlign.Top': 'flex-start', 'VerticalAlign.Bottom': 'flex-end'}.get(str(s.p(c, 'VerticalAlign', item, '')), 'center')
        al = {'Align.Right': 'right', 'Align.Center': 'center'}.get(str(s.p(c, 'Align', item, '')), 'left')
        poids = POIDS.get(str(s.p(c, 'FontWeight', item, 'FontWeight.Normal')), 400)
        deco = ' '.join(d for d, k in (('underline', 'Underline'), ('line-through', 'Strikethrough')) if s.pfx.vrai(s.p(c, k, item, False))) or 'none'
        it = 'font-style:italic;' if s.pfx.vrai(s.p(c, 'Italic', item, False)) else ''
        if not wrap:
            txt = txt.replace('\n', ' ')
        return (f'<div style="{base}{fond}{bord}display:flex;align-items:{va};padding:{pad["Top"]}px {pad["Right"]}px {pad["Bottom"]}px {pad["Left"]}px;'
                f'overflow:hidden;color:{s.p(c, "Color", item)};font-size:{taille:.2f}px;font-weight:{poids};{it}text-decoration:{deco};line-height:1.25">'
                f'<span style="display:block;width:100%;text-align:{al};white-space:{"pre-line" if wrap else "pre"};overflow:hidden;text-overflow:ellipsis">'
                f'{html.escape(txt)}</span></div>')

    def page(s, ecran):
        e = s.rt.ecrans[ecran]
        out = []
        for c in e.enfants:
            s.ctl(c, None, out)
        fond = s.rt.prop(e, 'Fill') if 'Fill' in e.props else '#000'
        return ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;width:1366px;height:768px;position:relative;overflow:hidden;'
                f'background:{fond};font-family:Inter,"Segoe UI",sans-serif}}</style></head><body>' + ''.join(out) + '</body></html>')


def etats_maquettes(G, I):
    """[(fichier, Monde, écran, focus)] : états montrés dans PROPOSITION.md (données réelles ; export simulé : signalé dans le nom)."""
    E = []

    def etat(nom, ecran='Scr_Projets', focus=None, **kw):
        def deco(f):
            E.append((nom, ecran, focus, kw, f))
            return f
        return deco

    @etat('a1_pilotage_groupe_sombre')
    def _a1(M):
        pass

    @etat('a2_pilotage_jolimont_sombre')
    def _a2(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))

    @etat('a2b_pilotage_jolimont_clair', sombre=False)
    def _a2b(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))

    @etat('a2c_point_attention_B_sombre')
    def _a2c(M):
        M.clic('prj_btnGrA', M.ligne('prj_galRegles', Lettre='B'))

    @etat('a2d_bassin_ouest_execution_facture_sombre')
    def _a2d(M):
        M.clic('prj_btnOnglet4')
        M.clic('prj_btnTabH4')
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='Ouest'))

    @etat('a3_vue_projet_000021_sombre')
    def _a3(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))
        M.clic('prj_btnLiLigne', next(r for r in M.items('prj_galListe') if r.get('Num') == '000021'))

    @etat('a3b_vue_projet_000021_fictif_clair', sombre=False)
    def _a3b(M):
        _a3(M)
        M.clic('prj_btnVuFic')

    @etat('a3c_depuis_planning_000210_dates_sombre')
    def _a3c(M):
        M.rt.ouvre('Scr_Projets', {'locProjet': '000210', 'locOnglet': 'dates', 'locRetour': 'planning'})

    @etat('a3d_justificatifs_000033_lecture_seule_clair', sombre=False, droit=False)
    def _a3d(M):
        M.clic('prj_btnGrA', M.ligne('prj_galRegles', Lettre='B'))
        M.clic('prj_btnLiLigne', next(r for r in M.items('prj_galListe') if r.get('Num') == '000033'))
        M.clic('prj_btnVuOjustif')

    @etat('a4_mise_a_jour_000021_formulaire_sombre', ecran='Scr_ProjMaj')
    def _a4(M):
        _a3(M)
        M.clic('prj_btnVuMaj')
        M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Contrôle budgétaire'))

    @etat('a4b_depot_justificatif_000208_lecture_seule_sombre', ecran='Scr_ProjMaj', droit=False)
    def _a4b(M):
        M.rt.ouvre('Scr_Projets', {'locProjet': '000208'})
        M.clic('prj_btnVuDepot')

    @etat('a5_export_aucun_flux_sombre')
    def _a5(M):
        M.clic('prj_btnExport')

    @etat('a5b_export_pret_SIMULE_clair', sombre=False, exports=[export_simule('Prêt')])
    def _a5b(M):
        M.clic('prj_btnExport')

    @etat('a5c_export_a_verifier_SIMULE_sombre', exports=[export_simule('À vérifier')])
    def _a5c(M):
        M.clic('prj_btnExport')

    @etat('a6_etat_lecture_sombre')
    def _a6(M):
        M.rt.glob['gProjEtat'] = 'lecture'

    @etat('a6b_etat_erreur_lecture_clair', sombre=False, panne='La liste « Liste des projets » est introuvable sur le site masterplan.')
    def _a6b(M):
        pass

    @etat('a7_clavier_focus_kennedy_sombre', focus=('prj_btnTab', 'KEN'))
    def _a7(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='KEN'))
    out = []
    for nom, ecran, focus, kw, f in E:
        M = Monde(G, I, **kw)
        if ecran == 'Scr_Projets' or nom.startswith('a4'):
            M.ouvre('Scr_Projets')
        f(M)
        out.append((nom, M, ecran, focus))
    return out


def maquettes(G, I):
    from playwright.sync_api import sync_playwright
    etats = etats_maquettes(G, I)
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page(viewport={'width': 1366, 'height': 768})
        for nom, M, ecran, focus in etats:
            html_ = Rendu(M, focus).page(ecran)       # focus : contour FocusedBorderColor / FocusedBorderThickness du YAML
            pg.set_content(html_)
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(ICI, nom + '.png'))
            print('   maquette :', nom + '.png')
        nav.close()


def main():
    G = genere()
    statiques(G)
    I = interprete()
    simulation(G, I)
    # textes qui tiennent, sur les états des maquettes
    pbs = []
    for nom, M, ecran, focus in etats_maquettes(G, I):
        pbs += tient(M, ecran)
    for p in sorted(set(pbs)):
        doit(False, p)
    print(f'   textes : {len(etats_maquettes(G, I))} états contrôlés, aucun texte coupé hors coupes voulues' if not pbs else '   textes : dépassements')
    if '--maquettes' in sys.argv:
        maquettes(G, I)
    print('Résultat :', 'OK' if not ERR else f'ÉCHEC ({len(ERR)})')
    return 0 if not ERR else 1


if __name__ == '__main__':
    sys.exit(main())
