"""MIHA, T21, table A, tour 2 : essai du lot 2 du module Projets (couche de données et de calcul, Scr_Projets, Scr_ProjMaj, retouches de
Scr_ProjParam), puis du code de la table B appliqué après A.

0. La régénération en mémoire avec tools/miha_t20.py (ecrans(), formules()) redonne exactement v9/ (écrans, App.Formulas en et fr).
1. Le module s'applique : formules(en) après T20, ecran(nom, yaml) sur chaque écran (retouches exactes), nouveaux() (Scr_Projets
   remplacé, Scr_ProjMaj ajouté), puis bloc |- ; YAML valide.
2. fxcheck sur toutes les formules nouvelles ou modifiées et sur App.Formulas ; to_fr sur elles ; formules en bloc |-.
3. Noms de contrôles uniques dans toute l'appli ; préfixes prj et pmj seulement ; contrat commun (noms réservés à A définis, aucun nom
   Pla, Atl, Fil ; colProj, gProj, gProjEtat de la forme convenue) ; contrat pour B (CONTRAT_B) défini ; ProjLimiteLignes = 2000 ;
   « Groupe HELORA » absent ; fonctions appelées connues ; icônes présentes.
4. IfError : les deux branches rendent le même type (formules nouvelles ou modifiées, fonctions de comportement d'App.Formulas).
5. Navigation : aucune vers un écran inexistant (les trois écrans de la table B sont ceux du contrat).
6. Écritures : Patch sur une source seulement dans Scr_ProjMaj, sur « Liste des projets » et « Journal des modifications des projets »
   (Scr_ProjParam garde son Patch de T20) ; aucune autre écriture (Collect, Remove…) sur une source.
7. Aucun montant ni compte en dur : les nombres des totaux de référence (rounds/T17/CONSIGNE.md, rounds/T21/CONSIGNE.md) ne figurent
   ni dans t21_a.py, ni dans les formules produites.
8. Accessibilité : AccessibleLabel sur ce qui se clique et sur chaque champ ; un titre de niveau 1 par écran ; focus visible.
9. Simulation : les formules générées sont exécutées par l'interprète de la table B du T20 (rounds/T20/B/pfx.py, importé tel quel et
   complété ici, en mémoire) sur les données réelles de rounds/T17/data/ : totaux de référence, bases des taux, hausses et baisses,
   estimations sans budget comparable (recalculés en Python sans formule de MIHA), fraîcheur, couleur d'alerte qui suit le point A et
   son seuil, Jolimont, vue 000021, points A à D ouverts (colonnes, ampleur, répartition par hôpital), vue ouverte depuis le planning
   (titre, fil, barre, une ligne marquée), lecture, erreur, lecture seule, réglage illisible (« non calculé »), export (pas encore
   disponible ; quatre états lus), mise à jour (date du fichier requise, natures cohérentes, refus, succès, conflit, échec sans
   attente, journal incomplet puis complété), rapprochement liste / journal ; textes qui tiennent et mots interdits sur 21 états.
10. Intégration : le dernier rounds/T21/B/t21_b.py appliqué après A (formules, écrans existants, nouveaux écrans) : YAML, noms uniques,
   fxcheck, navigation, barre de vues et contrat employés ; simulation de A avec les formules de B ; puis l'essai de B
   (rounds/T21/B/essai_b.py --avec-a, qui n'écrit rien). Un échec dû à B est noté « À B » (REVUE_DE_B.md), pas compté dans le résultat.
11. T22 (table ronde 1, remarques des personas) : recherche « Aller à » des projets (ProjCherche, aller_projets), sous-titre par portée,
   marqueurs avec un projet ouvert, N° FM vide non provisoire, fin avant le début (point C, vue, saisie refusée), phase et dates dans
   « Changement de phase », messages « À corriger » / « À compléter », titre qui compte, constat et points après enregistrement,
   centimes au journal, ordre de tabulation, survol de la barre des vues. Tour 2 (AVIS_FIN_2, AVIS_DIR_2, ARBITRE_2) : cas réels à centimes
   (000121, 000249 ; point C de référence 3), motifs et écarts au centime, vue au centime, fraîcheur « du … au … pour n/N projets »,
   couverture du budget, seuil par défaut ou modifié, pied du journal limité aux projets lus, « Dates et suivi » depuis les listes et la
   recherche, hôpital posé dit, « À savoir, sans blocage » et points nommés avec leur motif, repli D12, « Poser les dates ».
Usage : python3 -B rounds/T21/A/essai_a.py               (doit finir par « Résultat : OK »)
        python3 -B rounds/T21/A/essai_a.py --maquettes  (en plus : maquettes PNG v3_*.png rendues depuis le YAML, dans rounds/T21/A/)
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
Value Text Len Left Right Mid Find Substitute Trim Upper Lower StartsWith EndsWith Split Concat Concatenate Char UniChar EncodeUrl Table ForAll
Filter LookUp Sort SortByColumns Distinct First Last FirstN LastN Index Sequence AddColumns IsMatch Match RGBA ColorValue Now Today
DateDiff User DataSourceInfo Launch Navigate Set UpdateContext Select Reset ClearCollect Collect Clear UpdateIf RemoveIf Patch Back
Notify Blank Not And Or Int Ungroup Date Year Month Day Defaults Average'''.split())


# ====================================================================== 1-8. contrôles statiques
REF_NOMBRES = None


ARBITRE_T22 = f'{NORAH}/rounds/T22/X/ARBITRE_2.md'


def cas_reels(P):
    """T22 (ARBITRE_2, décision 2) : montants à centimes relevés par l'arbitre dans la liste réelle (lecture REST du 10/12, 04 h 28) ;
    rounds/T17/data les a arrondis. Une valeur du json n'est remplacée que si elle est l'arrondi de la valeur relevée. Rien n'est écrit ici."""
    if not os.path.exists(ARBITRE_T22):
        return P
    t = open(ARBITRE_T22, encoding='utf-8').read()
    par = {p['id']: p for p in P}
    for m in re.finditer(r'^\| \d+ \| (\d{6}) \| [^|]+\| [^|]+\|([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\|', t, re.M):
        p = par.get(m.group(1))
        for c, v in zip(('budget', 'revised', 'engaged', 'invoiced'), m.groups()[1:]):
            v = v.strip()
            if p and re.fullmatch(r'\d+(\.\d+)?', v) and p[c] is not None and round(float(v)) == p[c]:
                p[c] = float(v)
    return P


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
    # T22 : décision de l'arbitre (point C de référence avec les centimes réels)
    if os.path.exists(ARBITRE_T22):
        m = re.search(r'point C de référence = (\d+)', open(ARBITRE_T22, encoding='utf-8').read())
        if m:
            ref['C'] = float(m.group(1))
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
    # contrat du tour 2 (arbitrage 2) : chaque nom promis à B est défini par la couche A
    definis = set(blocs) | set(re.findall(r'Set\((gProj\w*)', ajout))
    manquants = [n for n in A.CONTRAT_B if n not in definis]
    doit(not manquants, f'contrat pour B : non définis {manquants}')
    doit('ProjLimiteLignes = 2000;' in ajout, 'ProjLimiteLignes = 2000 (relevé de Studio)')
    doit('Groupe HELORA' not in ajout and not any('Groupe HELORA' in ecr[n] for n in G['nouv']), '« Groupe HELORA » encore employé (arbitrage 5)')
    print(f'3. {len(tous)} noms de contrôles uniques ; préfixes prj et pmj ; contrat commun respecté ({len(A.CONTRAT)} noms réservés, champs de colProj, gProj, '
          f'gProjEtat) ; contrat pour B : {len(A.CONTRAT_B)} noms définis ; ProjLimiteLignes = 2000 ; « Groupe HELORA » absent ; fonctions et icônes connues')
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

        def __init__(s, nom, lignes, qui='Anand Reckem', modifier=True, creer=True, supprimer=None):
            super().__init__(nom, lignes, qui)
            s.modifier, s.creer = modifier, creer
            s.supprimer = modifier if supprimer is None else supprimer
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
            if f == 'Patch' and len(args) == 3:
                # T26 : Patch groupé Patch(liste, table de bases, table de changements), comme SharePoint (essai Studio du 10/12) :
                # chaque ligne est écrite ou refusée pour elle-même ; si une ligne est refusée, l'appel entier rend une erreur
                cible = E(args[0])
                base = E(args[1])
                if isinstance(cible, pfx.Liste) and isinstance(base, list):
                    if not cx.comport:
                        raise pfx.Err('Patch hors comportement')
                    chg = pfx.table_de(E(args[2]))
                    assert len(base) == len(chg), 'Patch groupé : tables de tailles différentes'
                    rendu, erreur = [], None
                    for b, c in zip(base, chg):
                        try:
                            rendu.append(cible.patch(b, c, s.maintenant))
                        except pfx.Err as e:
                            erreur = erreur or e
                    if erreur:
                        raise erreur
                    return rendu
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
                if quoi == 'DataSourceInfo.DeletePermission':
                    return getattr(v[0], 'supprimer', s.droit)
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
    P = cas_reels(json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8')))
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
    textes = {'En cours': dict(Etape='3/6 Remplissage du classeur'), 'Prêt': dict(Controle='Contrôle réussi (texte simulé).'),
              'À vérifier': dict(Controle='écart sur un indicateur (texte simulé).'),
              'Erreur': dict(Message='Message d\'erreur (texte simulé).')}[statut]
    return {'ID': 1.0, 'Title': 'simulation', 'Statut': {'Value': statut}, 'Étape': textes.get('Etape'), 'Classeur': 'https://exemple.invalid/classeur' if statut in
            ('Prêt', 'À vérifier') else None, 'PDF': 'https://exemple.invalid/pdf' if statut == 'Prêt' else None, 'Contrôle': textes.get('Controle'),
            'Message': textes.get('Message'), 'Lancé par': 'Anand Reckem', 'Adresse du lanceur': 'anand.reckem@helora.be', 'Créé': datetime(2026, 12, 9, 21, 20),
            'Projets exportés': None, 'Suivi budgétaire au': datetime(2026, 12, 8), 'Données lues le': datetime(2026, 12, 9, 21, 15)}


class Monde:
    """Un état simulé de l'appli : listes, droits, thème ; écrans du module chargés dans un Runtime."""

    def __init__(s, G, I, sombre=True, droit=True, panne=None, exports=None, params=None, maintenant=None, journal_protege=False, ecrans=()):
        pfx, Liste, RT = I
        projets, journal, bib, prm = donnees()
        s.lp = Liste('Liste des projets', projets, modifier=droit)
        # aujourd'hui, droits du site : qui peut modifier la liste peut aussi modifier le journal (F1) ; journal_protege : « Ajouter et lire »
        s.lj = Liste('Journal des modifications des projets', journal, creer=droit, modifier=droit and not journal_protege)
        s.bx = Liste('Exports MIHA', bib)
        s.le = Liste('Journal des exports', exports or [])
        s.prm = Liste('MIHA - Paramètres', params if params is not None else prm)
        s.lp.panne_lecture = panne
        ecr = G['ecr']
        s.rt = RT(G['en'], [ecr[n] for n in ('Scr_Projets', 'Scr_ProjMaj', 'Scr_ProjParam') + tuple(ecrans)], [s.lp, s.lj, s.bx, s.le, s.prm],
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

    def p(s, nom, prop, item=None):
        return s.rt.prop(s.rt.ctls[nom], prop, item)

    def f(s, formule):
        return s.rt.formule(formule)


def _arr(x, n=0):
    """Arrondi « au plus loin de zéro », comme Round de Power Fx."""
    from decimal import Decimal, ROUND_HALF_UP
    return float(Decimal(repr(x)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def court(v):
    """ProjCourt, recalculé en Python (calcul indépendant des formules)."""
    a = abs(v)
    sg = '−' if v < 0 else ''
    if a >= 1e6:
        return sg + f'{_arr(a / 1e6, 2):.2f}'.replace('.', ',') + ' M€'
    if a >= 1000:
        return sg + f'{int(_arr(a / 1000)):,}'.replace(',', ' ') + ' k€'
    return sg + f'{int(_arr(a))} €'


def pct(x):
    return ('−' if x < 0 else '') + f'{_arr(abs(x) * 100, 1):,.1f}'.replace(',', ' ').replace('.', ',') + ' %'


def calcul_python():
    """R1 à R6, bases, décomposition de l'écart, points A à D, fraîcheur : en Python, sur rounds/T17/data, sans aucune formule de MIHA."""
    P = cas_reels(json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8')))
    S = json.load(open(f'{DATA}/suivi_au.json', encoding='utf-8'))
    num = lambda x: x is not None  # noqa: E731
    py = {'N': len(P)}
    for k, c in (('Budget', 'budget'), ('Estim', 'revised'), ('Engage', 'engaged'), ('Facture', 'invoiced')):
        py[f's{k}'], py[f'n{k}'] = sum(p[c] for p in P if num(p[c])), sum(1 for p in P if num(p[c]))
    comp = [p for p in P if num(p['budget']) and num(p['revised']) and p['budget'] > 0]
    ce = [p for p in P if num(p['budget']) and num(p['engaged']) and p['budget'] > 0]
    cf = [p for p in P if num(p['budget']) and num(p['invoiced']) and p['budget'] > 0]
    py.update(ecart=sum(p['revised'] - p['budget'] for p in comp), nEcart=len(comp), tEng=100 * sum(p['engaged'] for p in ce) / sum(p['budget'] for p in ce),
              nEng=len(ce), tFact=100 * sum(p['invoiced'] for p in cf) / sum(p['budget'] for p in cf), nFact=len(cf))
    regle = {
        'A': lambda p, s=0.0: num(p['budget']) and num(p['engaged']) and p['budget'] > 0 and p['engaged'] > p['budget'] * (1 + s),
        'B': lambda p, s=0.1: num(p['budget']) and num(p['revised']) and p['budget'] > 0 and p['revised'] > p['budget'] * (1 + s),
        'C': lambda p, s=None: (num(p['budget']) and p['budget'] == 0 and num(p['revised'])) or (num(p['engaged']) and num(p['invoiced']) and p['invoiced'] > p['engaged']),
        'D': lambda p, s=None: p['phase'] == 'Exécution' and not any(num(p[c]) for c in ('budget', 'revised', 'engaged', 'invoiced')),
    }
    for l, f in regle.items():
        py[l] = sum(1 for p in P if f(p))
    ex = {'regle': regle, 'P': P}
    ex['base_eng'] = sum(p['budget'] for p in ce)
    ex['som_eng'] = sum(p['engaged'] for p in ce)
    ex['base_est'] = sum(p['budget'] for p in comp)
    ex['hausses'] = [p['revised'] - p['budget'] for p in comp if p['revised'] > p['budget']]
    ex['baisses'] = [p['revised'] - p['budget'] for p in comp if p['revised'] < p['budget']]
    hors = [p for p in P if num(p['revised']) and (not num(p['budget']) or p['budget'] == 0)]
    ex['hors'] = (len(hors), sum(p['revised'] for p in hors), sum(1 for p in hors if not num(p['budget'])), sum(1 for p in hors if num(p['budget'])))
    dates = [S.get(p['id']) for p in P if S.get(p['id'])]
    m = max(dates)
    ex['suivi'] = (datetime.strptime(m, '%Y-%m-%d').strftime('%d/%m/%Y'), dates.count(m), len(dates) - dates.count(m), len(P) - len(dates))
    ex['par_site'] = {l: {} for l in regle}
    for l, f in regle.items():
        for p in P:
            if f(p):
                ex['par_site'][l][p['site']] = ex['par_site'][l].get(p['site'], 0) + 1
    return py, ex


def simulation(G, I):
    ref = G['ref']
    py, ex = calcul_python()
    for k, v in ref.items():
        ok = abs(py[k] - v) < (0.06 if k in ('tEng', 'tFact') else 0.5)
        doit(ok, f'calcul Python {k} = {py[k]} ≠ référence {v}')
    P = ex['P']

    M = Monde(G, I).ouvre('Scr_Projets')
    rt = M.rt
    doit(rt.glob.get('gProjEtat') == 'pret', f'chargement : gProjEtat = {rt.glob.get("gProjEtat")} ({rt.glob.get("gProjErreur")})')
    doit(len(rt.cols['colProj']) == len(P), f'colProj : {len(rt.cols["colProj"])} lignes (lignes « Sous-total » exclues)')
    doit(set(rt.cols['colProj'][0]) == {'ID', 'Num', 'FM', 'Intitule', 'Phase', 'Site', 'Bassin', 'Budget', 'Estim', 'Engage', 'Facture', 'Debut', 'Fin',
                                        'SuiviAu', 'Source', 'Le'}, 'forme de colProj')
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
    # bases (F2), écart décomposé (F3) : MIHA = Python
    doit(abs(M.f(f'ProjBase({EC}, "Engage")') - ex['base_eng']) < 0.5 and abs(M.f(f'ProjBase({EC}, "Estim")') - ex['base_est']) < 0.5, 'bases des taux')
    doit(M.f(f'ProjNbHausse({EC})') == len(ex['hausses']) and abs(M.f(f'ProjHausse({EC})') - sum(ex['hausses'])) < 0.5 and
         M.f(f'ProjNbBaisse({EC})') == len(ex['baisses']) and abs(M.f(f'ProjBaisse({EC})') - sum(ex['baisses'])) < 0.5, 'hausses et baisses')
    doit(abs(M.f(f'ProjHausse({EC}) + ProjBaisse({EC})') - py['ecart']) < 0.5, 'hausses + baisses = écart net')
    # en-tête : fraîcheur (arbitrage 10, 14)
    d, a, plus, aucun = ex['suivi']
    S_ = json.load(open(f'{DATA}/suivi_au.json', encoding='utf-8'))
    d_min = datetime.strptime(min(S_[p['id']] for p in ex['P'] if S_.get(p['id'])), '%Y-%m-%d').strftime('%d/%m/%Y')
    plage = f'au {d}' if d_min == d else f'du {d_min} au {d}'
    attendu = f'suivi budgétaire {plage} pour {a + plus}/{py["N"]} projets'          # le même que B (arbitrage 2, décision 3) ; T22 : F6, TOP R5
    doit(M.txt('prj_lblSous') == attendu, f'sous-titre : {M.txt("prj_lblSous")}')
    detail = f'suivi budgétaire au {d} pour {a} projets, plus ancien pour {plus}, aucun pour {aucun} · aucune mise à jour dans MIHA'
    doit(M.f(f'ProjFraicheurDetail({EC})') == detail, 'fraîcheur : détail au survol')
    doit(M.txt('prj_lblLu') == 'Liste lue le 09/12/2026 à 23:40', M.txt('prj_lblLu'))
    # panneau Total HELORA : ordre, points, montants et leurs bases
    doit(M.txt('prj_lblTabPied') == "A 1 : un projet de l'hôpital au point A · M€ TVAC arrondis, exact au survol", f'légende : {M.txt("prj_lblTabPied")}')
    doit(M.txt('prj_lblGrT') == 'Total HELORA' and M.rt.ctls['prj_galRegles'].props['Y'] < M.rt.ctls['prj_galMontants'].props['Y'] <
         M.rt.ctls['prj_galPhases'].props['Y'], 'panneau : points d\'attention, puis montants, puis phases')
    mts = {m['Lib']: m for m in M.items('prj_galMontants')}
    aff = {k: (M.txt('prj_lblGrMV', m), M.txt('prj_lblGrMN', m), M.txt('prj_lblGrMR1', m), M.txt('prj_lblGrMR2', m)) for k, m in mts.items()}
    doit(aff['Engagé'][2] == pct(py['tEng'] / 100) + ' du budget' and
         aff['Engagé'][3] == f'{court(ex["som_eng"])} engagés sur {court(ex["base_eng"])} de budget, {py["nEng"]} projets qui ont les deux', f'engagé {aff["Engagé"]}')
    nh, nb = len(ex['hausses']), len(ex['baisses'])
    doit(aff['Estimation revue'][2] == f'écart net +{court(py["ecart"])} · +{pct(py["ecart"] / ex["base_est"])} de leur budget' and
         aff['Estimation revue'][3] == f'{py["nEcart"]} projets, budget {court(ex["base_est"])} · {nh} hausse{"s" if nh > 1 else ""} +{court(sum(ex["hausses"]))} · '
         f'{nb} baisse{"s" if nb > 1 else ""} {court(sum(ex["baisses"]))}', f'estimation {aff["Estimation revue"]}')
    n_h, s_h, n_sb, n_z = ex['hors']
    doit(M.txt('prj_lblGrHorsT') == f'Estimations sans budget comparable : {n_h}, soit {court(s_h)} ({n_sb} sans budget, {n_z} à 0 € : point C), hors écart',
         M.txt('prj_lblGrHorsT'))
    regles = [(r['Lettre'], M.txt('prj_lblGrAC', r)) for r in M.items('prj_galRegles')]
    doit([int(float(n)) for _, n in regles] == [int(ref[l]) for l in 'ABCD'], f'points d\'attention affichés {regles}')
    doit(M.txt('prj_lblGrPied') == 'Aucune modification enregistrée dans MIHA à ce jour (2 lignes fictives d\'essai, exclues).', M.txt('prj_lblGrPied'))
    ph = [(r['Nom'], int(r['N'])) for r in M.items('prj_galPhases')]
    doit([n for _, n in ph] == [sum(1 for p in P if p['phase'] == x) for x, _ in ph], f'phases {ph}')
    print('9. simulation sur les données réelles (rounds/T17/data, 119 projets en cours) :')
    print('   référence (consignes) = calcul Python = MIHA :', ', '.join(f'{k} {val[k]:.6g}' for k in ref))
    print('   sous-titre :', M.txt('prj_lblSous'))
    print('   points d\'attention :', ', '.join(f'{l} {n}' for l, n in regles))
    for k, a_ in aff.items():
        print(f'   {k} : {a_[0]} {a_[1]} | {a_[2]} | {a_[3]}')
    print('  ', M.txt('prj_lblGrHorsT'), '|', M.txt('prj_lblGrPied'))
    tab = {r['Code'] or r['Type']: r for r in M.items('prj_galTab')}
    doit(tab['CHJ']['N'] == 25 and tab['total']['N'] == ref['N'] and tab['HEL']['Nom'] == 'HEL · hors bassin' and not tab['HEL']['Retrait'], 'tableau : Jolimont, HEL, total')
    print('   tableau :', ' | '.join(f'{r["Nom"]} {int(r["N"])} {M.txt("prj_lblTabBudget", r)} {M.txt("prj_lblTabBudgetN", r)} {M.txt("prj_lblTabMes", r)} '
                                   f'{M.txt("prj_lblTabMesN", r)}' for r in M.items('prj_galTab')[:2] + M.items('prj_galTab')[-2:]))
    # marqueur des points d'attention par hôpital (arbitrage 2, décision 2) : taux et jauge neutres, « A 1 · D 3 » calculé par la règle
    gpal = rt.glob['gPal']
    coul = lambda Mx, r: Mx.rt.prop(Mx.rt.ctls['prj_lblTabMes'], 'Color', r)  # noqa: E731
    doit(all(coul(M, r) in (gpal['Encre'], gpal['Encre2']) for r in M.items('prj_galTab')), 'tableau : taux neutres')
    doit(not re.search(r'Mes > 1\b', G['ecr']['Scr_Projets']) and 'Alerte > 0' not in G['ecr']['Scr_Projets'], 'tableau : aucun seuil ni couleur en dur')

    def marques_py(site, seuil_a=0.0):
        out = []
        for l in 'ABCD':
            n = sum(1 for p in P if p['site'] == site and (ex['regle'][l](p, seuil_a) if l == 'A' else ex['regle'][l](p)))
            if n:
                out.append(f'{l} {n}')
        return ' · '.join(out)
    marq = {r['Code']: M.txt('prj_lblTabMarq', r) for r in M.items('prj_galTab') if r['Type'] == 'site'}
    doit(all(marq[c] == marques_py(c) for c in marq), f'marqueurs : {marq}')
    doit(all(not r['Marques'] for r in M.items('prj_galTab') if r['Type'] != 'site'), 'marqueurs : seulement sur les hôpitaux')
    _, _, _, prm = donnees()
    for x in prm:
        if x['Title'] == 'Projets.SeuilEngage':
            x['Valeur'] = '0.5'
    M6 = Monde(G, I, params=prm).ouvre('Scr_Projets')
    n_a50 = sum(1 for p in P if ex['regle']['A'](p, 0.5))
    marq6 = {r['Code']: M6.txt('prj_lblTabMarq', r) for r in M6.items('prj_galTab') if r['Type'] == 'site'}
    doit(M6.f(f'CountIf({EC}, ProjRegle("A", ThisRecord))') == n_a50 and all(marq6[c] == marques_py(c, 0.5) for c in marq6),
         'seuil A à 50 % : marqueurs et compte suivent le paramètre')
    M7 = Monde(G, I).ouvre('Scr_Projets')
    M7.rt.glob['gProjEtat'] = 'lecture'
    doit(not any(M7.vis('prj_lblTabMarq', r) for r in M7.items('prj_galTab')), 'marqueurs : rien pendant la lecture')
    print(f'   marqueurs : {", ".join(f"{c} {m}" for c, m in marq.items() if m)} ; seuil A réglé à 50 % : {n_a50} projet(s) au point A, marqueurs suivis ; '
          f'rien pendant la lecture')
    # Jolimont : groupes de phase (ordre du cycle), budget décroissant
    M.clic('prj_btnTab', tab['CHJ'])
    li = M.items('prj_galListe')
    ent = [(r['Phase'], int(r['N'])) for r in li if r['Entete']]
    doit(sum(1 for r in li if not r['Entete']) == 25 and [e[0] for e in ent] == [x for x in ('Faisabilité', 'Programmation', 'Projet', 'Exécution')
                                                                               if x in {e[0] for e in ent}], 'Jolimont : 25 projets, ordre du cycle')
    print('   Jolimont, groupes de phase :', ent, '; titre :', M.txt('prj_lblLiT'), '·', M.txt('prj_lblLiSous'))
    bud = {p['id']: p['budget'] for p in P}
    budgets = [bud[r['Num']] for r in li if not r['Entete'] and r['Phase'] == 'Exécution']
    renseignes = [b for b in budgets if b is not None]
    doit(renseignes == sorted(renseignes, reverse=True) and budgets[:len(renseignes)] == renseignes, 'ordre : budget décroissant, puis vides')
    vides = [r['Num'] for r in li if not r['Entete'] and r['Phase'] == 'Exécution' and bud[r['Num']] is None]
    doit(vides == sorted(vides), 'ordre : budgets vides par n°')
    eng = {p['id']: p['engaged'] for p in P}
    doit(all((r['Vide2'] and M.txt('prj_lblLiVide2', r) == 'budget et engagé non renseignés') if eng[r['Num']] is None else M.txt('prj_lblLiC1', r) == 'non renseigné'
             for r in li if not r['Entete'] and bud[r['Num']] is None), 'liste : « non renseigné », une seule mention si budget et engagé vides')
    doit(not any(M.vis('prj_lblLiC3', r) for r in li if not r['Entete']), 'liste d\'un hôpital : pas de colonne de rapport par projet (D26)')
    # vue 000021
    r21 = next(r for r in li if r.get('Num') == '000021')
    M.clic('prj_btnLiLigne', r21)
    doit(M.rt.loc.get('locOnglet') == 'dates', 'T22 : liste → « Dates et suivi » (ARBITRE_2, décision 3)')
    M.rt.loc['locOnglet'] = 'journal'
    vue = [M.txt('prj_lblVuNum'), M.txt('prj_lblVuInt'), M.txt('prj_lblVuRap'), M.txt('prj_lblVuRang'), M.txt('prj_lblVuRetour')]
    doit('51,0 %' in vue[2] and '30,9 %' in vue[2] and 'non calculable' in vue[2], f'vue 000021 : {vue[2]}')
    doit(not M.vis('prj_galJournal') and M.vis('prj_lblJoVide') and M.txt('prj_lblJoVide') == 'Aucune modification enregistrée dans MIHA pour ce projet.',
         'vue 000021 : journal réel vide, ligne fictive masquée')
    marques = [r for r in M.items('prj_galTab') if M.rt.prop(M.rt.ctls['prj_rectTabBarre'], 'Fill', r) == gpal['AccentTexte']]
    doit([r['Code'] for r in marques] == ['CHJ'], f'projet ouvert : une seule ligne marquée {[r["Code"] for r in marques]}')
    doit(M.txt('prj_lblVuFic') == 'Afficher la ligne fictive (essai)', M.txt('prj_lblVuFic'))
    M.clic('prj_btnVuFic')
    jo = M.items('prj_galJournal')
    doit(len(jo) == 2 and jo[0]['Fictif'] and M.txt('prj_lblJoEnt', jo[0]).startswith('Ligne fictive · fichier du 03/12/2026 · 1 changement'), f'journal fictif {jo}')
    doit(M.txt('prj_lblJoChg', jo[1]) == 'Estimation revue TVAC : 120 000 € → 135 000 €', M.txt('prj_lblJoChg', jo[1]))
    print('   vue projet :', ' | '.join(vue), '| journal fictif :', M.txt('prj_lblJoEnt', jo[0]), '/', M.txt('prj_lblJoChg', jo[1]))
    M.clic('prj_btnVuOdates')
    dates = [(M.txt('prj_lblDaL', r), M.txt('prj_lblDaV', r)) for r in M.items('prj_galDates')]
    doit(dates[-1] == ('Mise à jour dans MIHA', 'aucune'), f'dates : {dates[-1]}')
    print('   dates et suivi :', dates)
    M.clic('prj_btnVuRetour')
    doit(not rt.loc.get('locProjet'), 'retour de la vue projet vers la liste')
    M.clic('prj_btnLiFermer')
    # points d'attention ouverts : colonnes de la règle, ampleur décroissante, répartition par hôpital (arbitrage 8, F4, D4)
    for l in 'ABCD':
        M.clic('prj_btnGrA', next(r for r in M.items('prj_galRegles') if r['Lettre'] == l))
        li = M.items('prj_galListe')
        doit(len(li) == ref[l] and not any(r['Entete'] for r in li), f'point {l} : liste plate de {len(li)}')
        tabl = {r['Code']: int(r['N']) for r in M.items('prj_galTab') if r['Type'] == 'site' and r['N']}
        doit(tabl == ex['par_site'][l], f'point {l} : répartition {tabl} ≠ {ex["par_site"][l]}')
        pp = {p['id']: p for p in P}
        if l in 'AB':
            c = 'engaged' if l == 'A' else 'revised'
            amp = [pp[r['Num']][c] - pp[r['Num']]['budget'] for r in li]
            doit(amp == sorted(amp, reverse=True), f'point {l} : ampleur décroissante')
            doit(all('%' in r['C3'] and r['C3'].startswith('+') for r in li), f'point {l} : écart et pourcentage')
            doit(all(r['C3'] == M.f(f'ProjEcartTexte({pp[r["Num"]][c]}, {pp[r["Num"]]["budget"]})') for r in li), f'point {l} : écriture de ProjEcartTexte')
            h4 = M.txt('prj_lblTabH4').split('\n')[0]
            doit(h4 == ('Engagé / budget' if l == 'A' else 'Écart estimation'), f'point {l} : la colonne du tableau suit le point (D27) : {h4}')
        if l == 'C':
            doit(any(r['C2'].startswith('budget à 0 € avec une estimation de ') for r in li) and any(r['C2'].startswith('facturé ') for r in li), 'point C : motifs')
        if l == 'D':
            doit(all(r['C2'] == 'aucun suivi budgétaire' or r['C2'].startswith('suivi budgétaire au ') for r in li), 'point D : suivi')
        if l in 'CD':
            doit(not any(M.vis('prj_lblTabBudget', r) or M.vis('prj_lblTabMes', r) for r in M.items('prj_galTab')) and not M.vis('prj_lblTabH4'),
                 f'point {l} : seule la colonne du nombre reste (D27)')
        doit(M.txt('prj_lblTabPied') == ('' if l in 'CD' else 'M€ TVAC arrondis, exact au survol'), f'point {l} : légende du tableau : {M.txt("prj_lblTabPied")}')
        print(f'   point {l} : {M.txt("prj_lblLiT")} · {M.txt("prj_lblLiH4")} | {M.txt("prj_lblLiH5")} | {M.txt("prj_lblLiH6") if M.vis("prj_lblLiH6") else "—"} ; '
              f'1re ligne {li[0]["Num"]} {li[0]["C1"]} | {li[0]["C2"]} | {li[0]["C3"]} ; par hôpital {tabl}')
        M.clic('prj_btnLiFermer')
    # ouverture depuis la table B (planning) : titre, fil, barre, une seule ligne marquée ; retour vers le planning
    M2 = Monde(G, I)
    M2.rt.courant = None
    M2.ouvre('Scr_Projets', locProjet='000210', locOnglet='dates', locRetour='planning')
    doit(M2.vis('prj_galDates') and M2.txt('prj_lblVuRetour') == 'Planning' and not M2.vis('prj_btnVuSuiv'), 'ouverture depuis le planning')
    doit(M2.txt('prj_lblTitre') == 'Planning · projet 000210' and M2.txt('prj_lblFil1') == 'Planning' and M2.txt('prj_lblFil2') == '000210', 'origine : titre et fil')
    doit(not M2.vis('prj_btnExport') and not M2.vis('prj_lblExport'), 'origine : pas de bouton d\'export (D30)')
    x_pla = 732 + 78 + 58 + 1
    doit(float(M2.rt.prop(M2.rt.ctls['prj_rectVueActive'], 'X')) == x_pla and 'Semibold' in str(M2.rt.prop(M2.rt.ctls['prj_lblVue2'], 'FontWeight')),
         'origine : « Planning » actif dans la barre')
    marques = [r for r in M2.items('prj_galTab') if M2.rt.prop(M2.rt.ctls['prj_rectTabBarre'], 'Fill', r) == gpal['AccentTexte']]
    doit([r['Code'] for r in marques] == ['KEN'], f'depuis le planning : une seule ligne marquée {[r["Code"] for r in marques]}')
    fin = [M2.txt('prj_lblDaV', r) for r in M2.items('prj_galDates')]
    doit(fin[2].startswith('Fin dépassée'), f'000210 : fin dépassée {fin}')
    M2.rt.execute(M2.rt.ctls['prj_btnVue2'], 'OnSelect')
    doit(M2.rt.navs and M2.rt.navs[-1][0] == 'Scr_ProjPlanning', 'barre : « Planning » ramène au planning')
    M2.rt.navs.clear()
    M2.rt.execute(M2.rt.ctls['prj_btnVuRetour'], 'OnSelect')
    doit(M2.rt.navs and M2.rt.navs[-1][0] == 'Scr_ProjPlanning', 'retour vers Scr_ProjPlanning')
    M2.rt.navs.clear()
    M2.clic('prj_btnVue0')
    doit(not M2.rt.loc.get('locProjet') and M2.txt('prj_lblTitre') == 'Pilotage par hôpital' and M2.vis('prj_galRegles'), 'barre : « Pilotage » ferme le projet')
    print('   depuis le planning (000210) :', M2.txt('prj_lblTitre') if False else 'titre « Planning · projet 000210 », fil « Projets ⊢ Planning ⊢ 000210 », '
          '« Planning » actif, une ligne marquée (Kennedy) ;', fin[:3], '→ retour Scr_ProjPlanning')
    # états : lecture, erreur, lecture seule
    M3 = Monde(G, I, panne='La liste « Liste des projets » est introuvable sur le site.').ouvre('Scr_Projets')
    doit(M3.rt.glob['gProjEtat'] == 'erreur' and M3.vis('prj_lblEtatTexte') and not M3.vis('prj_galRegles'), 'erreur de lecture')
    doit(all(M3.txt('prj_lblTabBudget', r) == '—' for r in M3.items('prj_galTab')), 'erreur : aucun montant au tableau')
    doit(M3.rt.glob.get('gProjLu') is None and M3.txt('prj_lblLu') == 'Lecture impossible', 'erreur : gProjLu non posé (heure de la dernière lecture réussie)')
    M4 = Monde(G, I, droit=False).ouvre('Scr_Projets', locProjet='000208')
    doit(not M4.vis('prj_btnVuMaj') and M4.vis('prj_btnVuDepot') and M4.vis('prj_lblVuCad'), 'lecture seule : Mettre à jour absent, dépôt présent')
    M4.rt.execute(M4.rt.ctls['prj_btnVuDepot'], 'OnSelect')
    M4.rt.suit()
    doit(M4.rt.courant == 'Scr_ProjMaj' and M4.vis('pmj_lblDeZone') and not M4.vis('pmj_txtBudget'), 'dépôt : honnête, pas encore disponible')
    # paramètres illisibles : règle B « non calculé », jamais 0 ni « aucun projet »
    _, _, _, prm = donnees()
    for x in prm:
        if x['Title'] == 'Projets.SeuilEstimation':
            x['Valeur'] = '10 %'
    M5 = Monde(G, I, params=prm).ouvre('Scr_Projets')
    rb = next(r for r in M5.items('prj_galRegles') if r['Lettre'] == 'B')
    doit(M5.txt('prj_lblGrAC', rb) == 'non calculé' and 'non calculé' in M5.txt('prj_lblGrAD', rb), 'seuil illisible : règle B non calculée')
    M5.rt.glob['gProj'] = dict(M5.rt.glob['gProj'], Regle='B')
    doit(M5.vis('prj_lblLiVide') and M5.txt('prj_lblLiVide').startswith('Point d\'attention B non calculé'), 'point B ouvert, non calculable : dit, jamais « aucun »')
    M5.rt.glob['gProj'] = dict(M5.rt.glob['gProj'], Regle='')
    M5.ouvre('Scr_Projets', locProjet='000033')
    doit('B : non calculé' in M5.txt('prj_lblVuSig'), M5.txt('prj_lblVuSig'))
    # export : pas encore disponible (sans le mot « flux »), puis les quatre états lus
    M.clic('prj_btnExport')
    doit(M.txt('prj_lblExT') == 'Export du classeur : bientôt' and M.txt('prj_lblExport') == 'Exporter le classeur · bientôt' and
         M.txt('prj_lblExTexte').startswith('L\'export du classeur n\'est pas encore disponible dans MIHA') and
         M.txt('prj_lblExAncien') == 'Aucun export lancé à votre nom.', 'export : pas encore disponible')
    for st, titre in (('En cours', 'Export en cours'), ('Prêt', 'Classeur prêt'), ('À vérifier', 'Classeur à vérifier'), ('Erreur', 'Export en erreur')):
        Mx = Monde(G, I, exports=[export_simule(st)]).ouvre('Scr_Projets')
        Mx.clic('prj_btnExport')
        doit(Mx.txt('prj_lblExT') == titre and Mx.txt('prj_lblExport') == titre, f'export {st} : {Mx.txt("prj_lblExT")}')
        if st in ('Prêt', 'À vérifier'):
            doit(Mx.txt('prj_lblExTexte').startswith('Données lues le 09/12/2026 à 21:15'), Mx.txt('prj_lblExTexte'))
    print('   états : lecture impossible (aucun montant, heure non posée), lecture seule (dépôt seul), seuil illisible (« non calculé » au panneau, '
          'à la liste, à la vue), export : pas encore disponible + 4 états lus (données lues le …)')
    G['py'] = py
    maj(G, I)


def maj(G, I):
    """Mise à jour : refus, contrôles (F5, F9), succès, conflit, échec d'écriture, journal incomplet puis complété ; rapprochement liste /
    journal (F7). Valeurs d'essai (jamais montrées en maquette)."""
    M = Monde(G, I).ouvre('Scr_Projets', locProjet='000021')
    M.clic('prj_btnVuMaj')
    rt = M.rt
    doit(rt.courant == 'Scr_ProjMaj' and M.vis('pmj_txtBudget'), 'ouverture du formulaire')
    doit(M.txt('pmj_lblRes') == 'Aucun changement' and 'nature du changement' in M.txt('pmj_lblManque'), 'formulaire vide : manques')
    doit(M.vis('pmj_lblCaLibre'), 'journal non protégé (droits du site) : signalé')
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and not M.lj.ecritures, 'rien n\'est écrit sans nature ni motif')
    # F5 : contrôle budgétaire sans date du fichier ; fichier plus ancien que le suivi
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Contrôle budgétaire'))
    M.tape('pmj_txtEvt', '08/12/2026')
    M.tape('pmj_txtMotif', 'essai')
    M.tape('pmj_txtFichier', 'essai.xlsx')
    M.tape('pmj_txtEngage', '600 000')                             # valeur d'essai
    doit('À compléter : date du fichier de contrôle.' in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    M.tape('pmj_txtDateF', '01/12/2026')
    doit(M.vis('pmj_lblDateFAlerte') and 'Fichier plus ancien que le dernier suivi du projet (08/12/2026)' in M.txt('pmj_lblDateFAlerte'), 'fichier plus ancien')
    M.tape('pmj_txtFacture', 'vide')
    doit('effacer un montant demande' in M.txt('pmj_lblManque'), 'effacement refusé pour un contrôle budgétaire')
    M.tape('pmj_txtFacture', '')
    M.tape('pmj_txtDateF', '')
    M.tape('pmj_txtFichier', '')
    # F9 : « Dates du projet » ne couvre pas un montant
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Dates du projet'))
    doit('À corriger : Engagé : hors de la nature « Dates du projet », qui ne couvre que Début et Fin' in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    M.tape('pmj_txtEngage', '')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Révision de montant'))
    M.tape('pmj_txtBudget', '1.167.650')                           # illisible (points de milliers) : refusé, jamais deviné
    doit('À corriger : Budget TVAC : montant attendu en euros, par exemple 1 167 650 ou 1167650,50.' in M.txt('pmj_lblManque') and
         M.txt('pmj_lblRes') == '1 saisie à corriger', M.txt('pmj_lblManque'))
    M.tape('pmj_txtBudget', '')
    M.tape('pmj_txtFin', '31/02/2027')                             # date impossible
    doit("Fin : le 31/02/2027 n'existe pas" in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    M.tape('pmj_txtFin', '')
    M.tape('pmj_txtEstim', 'vide')                                 # déjà vide : aucun changement
    doit('au moins une valeur différente de la valeur actuelle' in M.txt('pmj_lblManque'), 'vide sur un vide : pas de changement')
    M.tape('pmj_txtEngage', '600 000')                             # valeur d'essai
    M.tape('pmj_txtFacture', 'vide')                               # effacement explicite
    doit(M.txt('pmj_lblRes') == '2 changements · 2 lignes de journal' and M.txt('pmj_lblManque') == 'Prêt à enregistrer.' and
         M.txt('pmj_lblSavoir').startswith('À savoir, sans blocage : 1 valeur effacée (Facturé) : non renseigné, jamais 0 €'), M.txt('pmj_lblManque') + ' | ' + M.txt('pmj_lblSavoir'))
    # T22 : « Prêt à enregistrer » en vert, seul ; « À savoir » à part, neutre ; points d'attention après enregistrement dits (pas « seront recalculés »)
    pal = M.rt.glob['gPal']
    M.rt.loc['locMajMsg'] = ''                                    # le refus simulé plus haut (bouton grisé à l'écran) a laissé son compte rendu
    doit(M.p('pmj_lblManque', 'Color') == pal['Succes'] and M.p('pmj_lblSavoir', 'Color') == pal['Encre2'] and M.vis('pmj_lblSavoir'),
         'T22 : « Prêt à enregistrer » en vert, « À savoir » à part, neutre')
    doit('enregistrement : point' not in M.txt('pmj_lblSavoir') and 'seront recalculés' not in M.txt('pmj_lblSavoir'), M.txt('pmj_lblSavoir'))
    # F22 : pièce reprise du dernier suivi : dite avant d'enregistrer ; retirée dès que le fichier change
    M.clic('pmj_btnRepris')
    sj = M.f('Text(LookUp(colProj, Num = "000021").SuiviAu, "dd/mm/yyyy")')
    doit(f'pièce reprise du dernier suivi (fichier du {sj}) : à n\'employer que si les nouvelles valeurs viennent de ce fichier' in M.txt('pmj_lblSavoir'),
         f'F22 : {M.txt("pmj_lblSavoir")[-160:]}')
    M.tape('pmj_txtFichier', 'autre.xlsx')
    doit('pièce reprise' not in M.txt('pmj_lblSavoir'), 'F22 : note retirée quand le fichier change')
    M.tape('pmj_txtFichier', '')
    M.tape('pmj_txtDateF', '')
    # conflit : la ligne a changé dans SharePoint pendant la saisie
    l21 = next(l for l in M.lp.lignes if l['Title'] == '000021')
    av = dict(l21)
    l21['Modifié'] = datetime(2026, 12, 9, 23, 41)
    l21['Modifié par'] = {'DisplayName': 'autre encodeur (essai)', 'Email': ''}
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and 'pendant votre saisie' in M.txt('pmj_lblCompteRendu'), f'conflit : {M.txt("pmj_lblCompteRendu")[:80]}')
    # échec d'écriture sur la liste : rien n'est écrit, rien n'est laissé en attente (R1)
    M.lp.panne_ecriture = "Accès refusé : vous n'avez pas l'autorisation de modifier cet élément."
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and not M.lj.ecritures and M.txt('pmj_lblCompteRendu').startswith('Enregistrement impossible : rien') and
         not rt.cols['colProjAttente'], 'échec d\'écriture : rien d\'écrit, rien en attente')
    M.lp.panne_ecriture = None
    # journal incomplet : la 2e ligne est refusée, gardée en attente (annoncée avant le Patch) ; « Réessayer le journal » la réécrit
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
    print(f'   mise à jour 000021 (valeurs d\'essai) : refus sans nature/motif, date du fichier requise (contrôle budgétaire), fichier plus ancien signalé, '
          f'nature incohérente refusée (dates, effacement), montant illisible, date impossible, conflit, échec d\'écriture : rien écrit ni en attente ; '
          f'succès : 1 Patch, 2 lignes de journal même « Mise à jour » (une refusée, gardée en attente, puis réécrite)')
    # succès simple : retour à la vue projet avec le message, journal relu ; puis rapprochement liste / journal (F7)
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
    doit(M.f('ProjNbHorsJournal()') == 0 and 'dernière mise à jour dans MIHA le 09/12/2026' in M.f('ProjMajTexte(Filter(colProj, ProjEnCours(Phase)))'),
         'après MIHA : liste = journal')
    # fraîcheur par portée (F18) : la mise à jour de Jolimont n'apparaît pas sur Kennedy
    doit(M.f('ProjMajTexte(Filter(colProj, Site = "KEN"))') == 'aucune mise à jour dans MIHA' and
         'mise à jour dans MIHA le 09/12/2026' in M.f('ProjFraicheur(Filter(colProj, Site = "CHJ"))') and
         'MIHA' not in M.f('ProjFraicheur(Filter(colProj, Site = "KEN"))'), 'fraîcheur par portée')
    print('   succès : retour à la vue projet, « ' + M.txt('prj_lblVuMsg') + ' », bloc « ' + M.txt('prj_lblJoEnt', bl[0]) + ' »')
    l21 = next(l for l in M.lp.lignes if l['Title'] == '000021')
    l21['Début'] = datetime(2026, 7, 1)                            # changé directement dans SharePoint (essai)
    M.rt.eval(M.pfx.analyse('ProjetsCharger(true)'), M.pfx.Ctx(M.rt, comport=True))
    M.rt.loc['locMsg'] = ''
    msg = M.txt('prj_lblVuMsg')
    doit(M.f('ProjNbHorsJournal()') == 1 and msg.startswith('À vérifier : Début'), f'hors MIHA : {msg}')
    UC = '{locProjet: "", locRetour: ""}'
    M.rt.eval(M.pfx.analyse(f'UpdateContext({UC})'), M.pfx.Ctx(M.rt, comport=True))
    doit('1 projet dont la liste diffère du journal : à vérifier' in M.txt('prj_lblGrPied') and
         'mises à jour de montants sans justificatif' not in M.txt('prj_lblGrPied'), M.txt('prj_lblGrPied'))
    print('   rapprochement : Début changé hors MIHA (essai) → « ' + msg[:70] + '… » ; pied : « ' + M.txt('prj_lblGrPied') + ' »')
    # suivi daté après le dernier changement journalisé : reprise probable du fichier de contrôle (F17), « À noter », compté à part
    l21['Suivi budgétaire au'] = datetime(2026, 12, 10)            # date d'essai : une reprise du fichier après la mise à jour MIHA
    M.rt.eval(M.pfx.analyse('ProjetsCharger(true)'), M.pfx.Ctx(M.rt, comport=True))
    doit(M.f('ProjNbHorsJournal()') == 0 and M.f('ProjNbHorsRepris()') == 1 and
         '1 projet probablement repris d\'un fichier de contrôle après MIHA' in M.txt('prj_lblGrPied'), f'reprise probable : {M.txt("prj_lblGrPied")}')
    M.rt.loc['locProjet'] = '000021'
    msg2 = M.txt('prj_lblVuMsg')
    doit(msg2.startswith('À noter : Début — valeur probablement reprise du fichier de contrôle du 10/12/2026'), msg2)
    print('   reprise probable (suivi après MIHA) → « ' + msg2[:80] + '… »')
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


def textes_visibles(M, ecran):
    """Textes des étiquettes visibles d'un écran (galeries comprises) : pour les mots interdits."""
    pfx, rt = M.pfx, M.rt
    out = []
    for c in rt.ecrans[ecran].tous():
        if not c.type.startswith('Label@'):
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
                out.append((c.nom, pfx.texte(rt.prop(c, 'Text', itm)).replace('\u00a0', ' ')))
            except pfx.Err:
                continue
    return out


# mots interdits à l'écran (arbitrage 3, 5, 11 ; D13) : « vide » pour une valeur (seul le mot tapé « vide » est cité, entre guillemets),
# « Groupe HELORA », le mot « flux » et le nom de liste « Journal des exports »
INTERDITS = [(re.compile(r'(?<!« )\bvide\b(?! »)'), '« vide » pour une valeur'), (re.compile(r'Groupe HELORA'), '« Groupe HELORA »'),
             (re.compile(r'\bflux\b', re.I), '« flux »'), (re.compile(r'Journal des exports'), '« Journal des exports »')]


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
            E.append(('v3_' + nom, ecran, focus, kw, f))
            return f
        return deco

    @etat('a1_pilotage_total_sombre')
    def _a1(M):
        pass

    @etat('a1b_pilotage_total_clair', sombre=False)
    def _a1b(M):
        pass

    @etat('a2_hopital_jolimont_sombre')
    def _a2(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))

    @etat('a2b_point_attention_B_sombre')
    def _a2b(M):
        M.clic('prj_btnGrA', M.ligne('prj_galRegles', Lettre='B'))

    @etat('a2c_point_attention_C_clair', sombre=False)
    def _a2c(M):
        M.clic('prj_btnGrA', M.ligne('prj_galRegles', Lettre='C'))

    @etat('a2d_bassin_ouest_execution_facture_sombre')
    def _a2d(M):
        M.clic('prj_btnOnglet4')
        M.clic('prj_btnTabH4')
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='Ouest'))

    @etat('a3_vue_projet_000021_journal_fictif_sombre')
    def _a3(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))
        M.clic('prj_btnLiLigne', next(r for r in M.items('prj_galListe') if r.get('Num') == '000021'))
        M.clic('prj_btnVuFic')

    @etat('a3b_point_B_000033_justificatifs_lecture_seule_clair', sombre=False, droit=False)
    def _a3b(M):
        M.clic('prj_btnGrA', M.ligne('prj_galRegles', Lettre='B'))
        M.clic('prj_btnLiLigne', next(r for r in M.items('prj_galListe') if r.get('Num') == '000033'))
        M.clic('prj_btnVuOjustif')

    @etat('a3c_depuis_planning_000210_dates_sombre')
    def _a3c(M):
        M.rt.ouvre('Scr_Projets', {'locProjet': '000210', 'locOnglet': 'dates', 'locRetour': 'planning'})

    @etat('a3d_depuis_file_000021_dates_clair', sombre=False)
    def _a3d(M):
        M.rt.ouvre('Scr_Projets', {'locProjet': '000021', 'locOnglet': 'dates', 'locRetour': 'file'})

    @etat('a4_mise_a_jour_000021_controle_budgetaire_sombre', ecran='Scr_ProjMaj')
    def _a4(M):
        M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))
        M.clic('prj_btnLiLigne', next(r for r in M.items('prj_galListe') if r.get('Num') == '000021'))
        M.clic('prj_btnVuMaj')
        M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Contrôle budgétaire'))
        M.clic('pmj_btnRepris')

    @etat('a4b_depot_justificatif_000208_lecture_seule_sombre', ecran='Scr_ProjMaj', droit=False)
    def _a4b(M):
        M.rt.ouvre('Scr_Projets', {'locProjet': '000208'})
        M.clic('prj_btnVuDepot')

    @etat('a5_export_bientot_sombre')
    def _a5(M):
        M.clic('prj_btnExport')

    @etat('a5b_export_pret_SIMULE_clair', sombre=False, exports=[export_simule('Prêt')])
    def _a5b(M):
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
        if ecran == 'Scr_Projets' or nom.startswith('v3_a4'):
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
            pg.screenshot(path=os.path.join(ICI, nom + '.png'))         # nom : préfixe v3_ (tour 3)
            print('   maquette :', nom + '.png')
        nav.close()


# ====================================================================== 10. le dernier t21_b.py de la table B appliqué après A
ERR_B = []


def doit_b(c, m):
    """Échec dû au code de B : noté (écrit dans REVUE_DE_B.md), pas compté dans le résultat de A."""
    if not c:
        ERR_B.append(m)
        print('  À B :', m)


def integration_b(G, I):
    import subprocess
    import yaml
    from fxcheck import check
    chemin = f'{NORAH}/rounds/T21/B/t21_b.py'
    if not os.path.exists(chemin):
        print('10. intégration avec B : rounds/T21/B/t21_b.py absent')
        return
    A, M20, T = G['A'], G['M20'], G['T']
    date_b = datetime.fromtimestamp(os.path.getmtime(chemin)).strftime('%d/%m %H:%M')
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            B = _charge('t21_b_lu_par_essai_a', chemin)
            en = B.formules(G['en'])
            ecr = {n: B.ecran(n, A.ecran(n, y)) for n, y in G['ecr9'].items()}
            ecr.update(G['nouv'] and {n: M20.bloc(y) for n, y in A.nouveaux()})
            nouv_b = {n: M20.bloc(y) for n, y in B.nouveaux()}
            ecr.update(nouv_b)
    except Exception as e:  # noqa: BLE001
        doit_b(False, f't21_b.py ne s\'applique pas après A : {type(e).__name__} : {e}')
        return
    # YAML, noms uniques, fxcheck, to_fr, navigation
    for n, y in nouv_b.items():
        try:
            yaml.safe_load(y)
        except Exception as e:  # noqa: BLE001
            doit_b(False, f'{n} : YAML invalide {e}')
    tous = [c for y in ecr.values() for c, _t, _g in formules_yaml(y)[1]]
    doubles = sorted({c for c in tous if tous.count(c) > 1})
    doit_b(not doubles, f'noms de contrôles en double (A + B) : {doubles[:6]}')
    n_fx = 0
    for n, y in nouv_b.items():
        for k, f in formules_yaml(y)[0].items():
            n_fx += 1
            r = check(f)
            doit_b(r == 'ok', f'{n}.{k[0]}.{k[1]} : fxcheck {r}')
    ajout_b = en[len(G['en']):]
    for nom, b in blocs_app(ajout_b).items():
        doit_b(check(b.rstrip(';')) == 'ok', f'App.Formulas (B) {nom} : fxcheck')
    try:
        T.to_fr(en)
    except Exception as e:  # noqa: BLE001
        doit_b(False, f'to_fr App.Formulas A + B : {e}')
    for n, y in list(nouv_b.items()) + [(k, ecr[k]) for k in G['nouv']]:
        for cible in re.findall(r'Navigate\((\w+)', y):
            (doit if n in G['nouv'] else doit_b)(cible in ecr, f'{n} : Navigate vers {cible} inexistant (A + B)')
    # contrat (arbitrage 2) : la barre de vues de A, ProjSites, les fonctions de A au lieu de recalculs
    for n, y in nouv_b.items():
        P = re.search(r'- (\w+?)_rectVues:', y)
        doit_b(P is not None, f'{n} : barre de vues de A absente')
        if not P:
            continue
        P = P.group(1)
        active = {'Scr_ProjPlanning': 'planning', 'Scr_ProjAtlas': 'atlas', 'Scr_ProjFile': 'file'}[n]
        attendu = {nom: c for nom, c in A._tous(A.barre_vues(P, active))}
        props = formules_yaml(y)[0]
        # HoverFill et PressedFill : réécrits à l'émission (miha.emit_screen), pareils chez A et B
        ecarts = [f'{nom}.{k}' for nom, c in attendu.items() for k, v in c['Properties'].items() if v.startswith('=') and props.get((nom, k)) != v[1:]
                  and k not in ('HoverFill', 'PressedFill')]
        doit_b(not ecarts, f'{n} : barre de vues différente de celle de A ({ecarts[:3]})')
    texte_b = ajout_b + ''.join(nouv_b.values())
    doit_b('Groupe HELORA' not in texte_b, 'B emploie encore « Groupe HELORA » (arbitrage 5)')
    noms_sites = [nm for _c, nm, _v, b in A.SITES if b]
    # une table d'hôpitaux propre à B (code et nom) ; les communes de la carte (AtlCommunes, Ville) ne sont pas des hôpitaux
    doit_b(not re.search(r'Nom: "(' + '|'.join(map(re.escape, noms_sites)) + r')"', ajout_b), 'B redéfinit les noms des hôpitaux (arbitrage 2 : ProjSites)')
    for fx in ('ProjFinDepassee', 'ProjFmProvisoire', 'ProjRegleOk', 'ProjMontant', 'ProjOrdre', 'ProjFraicheur', 'ProjSiteNom'):
        doit_b(fx in texte_b, f'B n\'emploie pas {fx} (contrat pour B)')
    doit_b(not re.search(r'StartsWith\([^)]*"XX"', texte_b), 'B recalcule le N° FM provisoire au lieu de ProjFmProvisoire')
    # tour 3 (arbitrage 2) : B1 et décision 1 (euros entiers, une écriture de l'écart), B2 (gProj défini par A seul), décision 8 (Total HELORA)
    doit_b('ProjCourt(' not in ''.join(nouv_b.values()) and 'ProjEcartTexte(' in texte_b, 'B : montant de projet hors ProjMontant ou écart hors ProjEcartTexte (arbitrage 2.1)')
    doit_b(not re.search(r'Set\(\s*gProj\s*,\s*\{', texte_b), 'B redéfinit la forme de gProj (B2)')
    doit_b('Tous les hôpitaux' not in texte_b, 'B emploie encore « Tous les hôpitaux » (arbitrage 2.8)')
    # simulation : les formules de B ajoutées ne changent rien aux calculs de A ; la barre mène aux écrans de B
    try:
        pfx, Liste, RT = I
        Gb = dict(G, en=en, ecr=dict(G['ecr'], **{k: ecr[k] for k in G['nouv']}))
        M = Monde(Gb, I).ouvre('Scr_Projets')
        EC = 'Filter(colProj, ProjEnCours(Phase))'
        ok = all(abs(M.f(f'ProjSomme({EC}, "{k}")') - G['ref'][f's{k}']) < 0.5 for k in ('Budget', 'Estim', 'Engage', 'Facture'))
        doit(ok, 'A + B : totaux de A changés')
        for i_, cible in ((1, 'Scr_ProjAtlas'), (2, 'Scr_ProjPlanning'), (3, 'Scr_ProjFile')):
            M.rt.navs.clear()
            M.rt.execute(M.rt.ctls[f'prj_btnVue{i_}'], 'OnSelect')
            doit(M.rt.navs and M.rt.navs[-1][0] == cible and cible in ecr, f'A + B : barre vers {cible}')
        # arbitrage 2, décision 3 : le même sous-titre sur les quatre écrans (même portée : les projets en cours)
        eb = ('Scr_ProjPlanning', 'Scr_ProjAtlas', 'Scr_ProjFile')
        Gb2 = dict(Gb, ecr=dict(Gb['ecr'], **{n: ecr[n] for n in eb}))
        sa = Monde(Gb2, I, ecrans=eb).ouvre('Scr_Projets').txt('prj_lblSous')
        sb = {n: Monde(Gb2, I, ecrans=eb).ouvre(n).txt(f'{pre}_lblSous') for n, pre in zip(eb, ('pla', 'atl', 'fil')) if f'{pre}_lblSous' in ecr[n]}
        doit(sa.startswith('suivi budgétaire ') and sb and all(v == sa for v in sb.values()),
             f'A + B : sous-titre commun : A « {sa} » ; B {sb}')
        G['sous_commun'] = (sa, sorted(sb))
    except Exception as e:  # noqa: BLE001
        doit(False, f'A + B : simulation de A avec les formules de B : {type(e).__name__} : {e}')
    print(f'10. intégration : t21_b.py de B ({date_b}) appliqué après A : {len(nouv_b)} écrans de B, {len(ecr)} écrans en tout, {n_fx} formules de B '
          f'contrôlées, noms uniques, navigation, barre de vues et contrat ; A + B : totaux de A inchangés, barre vers les trois écrans de B'
          + (f' ; même sous-titre sur Scr_Projets et {len(G["sous_commun"][1])} écrans de B : « {G["sous_commun"][0]} »' if G.get('sous_commun') else '')
          + ('' if not ERR_B else f' ; {len(ERR_B)} constat(s) dus à B (REVUE_DE_B.md)'))
    # l'essai de B, avec la vraie couche A (B n'écrit rien sans --rendu)
    r = subprocess.run([sys.executable, '-B', f'{NORAH}/rounds/T21/B/essai_b.py', '--avec-a'], capture_output=True, text=True, timeout=900)
    fin = (r.stdout.strip().split('\n') or [''])[-1]
    doit_b(r.returncode == 0 and fin.startswith('Résultat : OK'), f'essai de B avec la couche A réelle : {fin or r.stderr[-300:]}')
    echecs = [l for l in r.stdout.split('\n') if 'ÉCHEC' in l or l.startswith('  - ')][:12]
    print(f'    essai de B (rounds/T21/B/essai_b.py --avec-a) : {fin}' + ''.join('\n      ' + l.strip() for l in echecs))


def t22(G, I):
    """T22, table ronde 1 : remarques communes des six personas (rounds/T22/R_*.md) traitées par A. Valeurs d'essai, jamais en maquette."""
    nb = lambda x: x.replace('\xa0', ' ') if isinstance(x, str) else x  # noqa: E731
    P = cas_reels(json.load(open(f'{DATA}/projets_actifs.json', encoding='utf-8')))
    S = json.load(open(f'{DATA}/suivi_au.json', encoding='utf-8'))
    sans = lambda t: ''.join({'é': 'e', 'è': 'e', 'ê': 'e', 'ë': 'e', 'à': 'a', 'â': 'a', 'î': 'i', 'ï': 'i', 'ô': 'o', 'û': 'u', 'ù': 'u', 'ç': 'c'}.get(ch, ch)
                               for ch in t.lower())  # noqa: E731
    M = Monde(G, I).ouvre('Scr_Projets')
    # --- fonctions publiées (contrat B) : dates incohérentes, montant exact, erreurs de saisie, recherche
    doit(nb(M.f('ProjEurExact(1234.56)')) == '1 234,56 €' and nb(M.f('ProjEurExact(1167650)')) == '1 167 650 €' and
         nb(M.f('ProjValJournal("Estimation revue TVAC", "1234.56")')) == '1 234,56 €' and nb(M.f('ProjEurExact(Blank())')) == 'non renseigné',
         'T22 : montant exact (centimes gardés)')
    err = {('-5', 'montant'): 'montant négatif refusé : saisissez le nouveau cumul', ('abc', 'montant'): 'montant attendu en euros, par exemple 1 167 650 ou 1167650,50',
           ('1 234,56', 'montant'): '', ('vide', 'montant'): '', ('31/02/2026', 'date'): "le 31/02/2026 n'existe pas",
           ('2026-02-01', 'date'): 'date attendue jj/mm/aaaa', ('01/01/2027', 'date'): ''}
    for (t, typ), att in err.items():
        doit(nb(M.f(f'ProjErreurSaisie("{t}", "{typ}")')) == att, f'T22 : ProjErreurSaisie({t}) = {M.f(f"ProjErreurSaisie(\"{t}\", \"{typ}\")")}')
    ids = lambda q: M.f(f'Concat(ProjCherche("{q}"), Num, ",")').split(',') if M.f(f'Concat(ProjCherche("{q}"), Num, ",")') else []  # noqa: E731
    urg = sorted(p['id'] for p in P if 'urgences' in sans(p['title']))
    doit(ids('151') == ['000151'] and ids('000151') == ['000151'] and sorted(ids('24/3001202')) == ['000021', '000139'] and
         sorted(ids('3001202')) == ['000021', '000139'] and sorted(ids('urgences')) == urg and sorted(ids('URGENCES')) == urg and
         ids('renovation urgences') == ['000021'] and ids('a') == [] and ids('zzzz') == [], f'T22 : ProjCherche {ids("151")} {ids("3001202")} {len(urg)}')
    # --- « Aller à » sur le pilotage : un projet trouvé s'ouvre ; plusieurs : la liste ; aucun : la recherche de Locaux (indice)
    M.tape('prj_txtAller', '151')
    doit(M.txt('prj_lblIndice') == 'Entrée : ouvrir le projet 000151 · Parking personnel : extension en hauteur', M.txt('prj_lblIndice'))
    M.rt.execute(M.rt.ctls['prj_txtAller'], 'OnChange')
    doit(M.rt.loc.get('locProjet') == '000151' and M.rt.glob['gProj']['Site'] == 'CHJ' and M.vis('prj_lblVuInt') and
         M.txt('prj_lblVuInt') == 'Parking personnel : extension en hauteur' and not M.vis('prj_galProjRes'), 'T22 : « 151 » ouvre 000151')
    M.tape('prj_txtAller', 'urgences')
    doit(M.txt('prj_lblIndice') == f'Entrée : {len(urg)} projets pour « urgences »', M.txt('prj_lblIndice'))
    M.rt.execute(M.rt.ctls['prj_txtAller'], 'OnChange')
    doit(len(M.rt.cols['colProjRech']) == len(urg) and M.vis('prj_galProjRes') and M.vis('prj_rectProjRes') and not M.vis('prj_rectIndice') and
         M.txt('prj_lblProjResT') == f'{len(urg)} projets pour « urgences »' and M.rt.loc.get('locProjet') == '000151', 'T22 : plusieurs projets : la liste, rien ouvert')
    r139 = M.ligne('prj_galProjRes', Num='000139')
    doit(M.txt('prj_lblProjResV', r139) == '000139 · URGENCES ABORDS/PARKINGS' and M.txt('prj_lblProjResL', r139).startswith('Jolimont · '), M.txt('prj_lblProjResL', r139))
    M.clic('prj_btnProjRes', r139)
    doit(M.rt.loc.get('locProjet') == '000139' and not M.rt.cols['colProjRech'], 'T22 : clic sur un résultat : le projet s\'ouvre, la liste se ferme')
    M.tape('prj_txtAller', 'zzzz')
    doit(M.txt('prj_lblIndice').startswith('Aucun projet. ') and M.p('prj_rectIndice', 'Height') == 52, M.txt('prj_lblIndice'))
    doit('n° de projet' in str(M.p('prj_txtAller', 'HintText')), 'T22 : indice du champ')
    # depuis la mise à jour : la recherche ramène au pilotage, sur le projet trouvé
    M2 = Monde(G, I).ouvre('Scr_Projets', locProjet='000021')
    M2.clic('prj_btnVuMaj')
    M2.tape('pmj_txtAller', '210')
    M2.rt.execute(M2.rt.ctls['pmj_txtAller'], 'OnChange')
    doit(M2.rt.navs and M2.rt.navs[-1][0] == 'Scr_Projets' and M2.rt.navs[-1][1].get('locProjet') == '000210' and M2.rt.glob['gProj']['Site'] == 'KEN',
         f'T22 : « Aller à » depuis la mise à jour {M2.rt.navs[-1:]}')
    # --- sous-titre : la portée affichée (Jolimont : n/25, comme au planning et dans la file)
    M = Monde(G, I).ouvre('Scr_Projets')
    M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))
    chj = [p for p in P if p['site'] == 'CHJ']
    n_s = sum(1 for p in chj if S.get(p['id']))
    st = M.txt('prj_lblSous')
    doit(st == nb(M.f('ProjFraicheur(Filter(colProj, ProjEnCours(Phase) && Site = "CHJ"))')) and st.endswith(f' pour {n_s}/{len(chj)} projets'), f'T22 : sous-titre de Jolimont : {st}')
    # --- projet ouvert : les marqueurs de l'hôpital restent ; « projet ouvert » sur la ligne du dessous
    M = Monde(G, I).ouvre('Scr_Projets', locProjet='000021')
    r = M.ligne('prj_galTab', Code='CHJ')
    doit(M.txt('prj_lblTabNom', r) == 'Jolimont' and M.vis('prj_lblTabMarq', r) and M.txt('prj_lblTabMarq', r) == 'B 5 · D 4' and
         M.txt('prj_lblTabSous', r) == 'CHJ · projet ouvert', f'T22 : marqueurs avec un projet ouvert : {M.txt("prj_lblTabMarq", r)} / {M.txt("prj_lblTabSous", r)}')
    # --- N° FM vide : « non renseigné », sans « provisoire » ; « XX… » reste provisoire
    xx = next(p['id'] for p in P if (p['fm'] or '').startswith('XX'))
    vide = next(p['id'] for p in P if not p['fm'])
    M = Monde(G, I).ouvre('Scr_Projets', locProjet=vide)
    doit(M.txt('prj_lblVuFM') == 'N° FM non renseigné' and not M.vis('prj_lblVuProv'), f'T22 : FM vide {vide}')
    M = Monde(G, I).ouvre('Scr_Projets', locProjet=xx)
    doit(M.vis('prj_lblVuProv'), f'T22 : FM provisoire {xx}')
    # --- dates incohérentes (déjà dans la liste) : point C, motif, vue
    M = Monde(G, I).ouvre('Scr_Projets')
    l210 = next(l for l in M.lp.lignes if l['Title'] == '000210')
    l210['Fin'] = datetime(2026, 1, 1)                             # valeur d'essai : fin avant le début (01/06/2026)
    M.rt.eval(M.pfx.analyse('ProjetsCharger(true)'), M.pfx.Ctx(M.rt, comport=True))
    doit(M.f('CountIf(Filter(colProj, ProjEnCours(Phase)), ProjRegle("C", ThisRecord))') == references()['C'] + 1 and
         M.f('ProjDatesKo(LookUp(colProj, Num = "000210"))') is True and
         M.f('ProjRegleMotif("C", LookUp(colProj, Num = "000210"))') == 'fin 01/01/2026 avant le début 01/06/2026', 'T22 : fin avant le début : point C')
    M.rt.loc.update({'locProjet': '000210', 'locOnglet': 'dates'})
    ech = [M.txt('prj_lblDaV', r) for r in M.items('prj_galDates')]
    doit('Fin avant le début : dates à vérifier (point C)' in ech, f'T22 : vue, dates et suivi : {ech}')
    # --- mise à jour : fin avant le début refusée (les deux dates, ou une seule contre la valeur de la liste)
    def form(num):
        m = Monde(G, I).ouvre('Scr_Projets', locProjet=num)
        m.clic('prj_btnVuMaj')
        m.tape('pmj_txtEvt', '10/12/2026')
        m.tape('pmj_txtMotif', 'essai T22')
        return m
    M = form('000021')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Dates du projet'))
    M.tape('pmj_txtDebut', '01/01/2027')
    M.tape('pmj_txtFin', '31/12/2026')
    doit(M.txt('pmj_lblManque') == 'À corriger : Fin (31/12/2026) avant le Début (01/01/2027).' and
         M.txt('pmj_lblRes') == '1 saisie à corriger · 2 changements valables', f'T22 : fin avant début : {M.txt("pmj_lblRes")} | {M.txt("pmj_lblManque")}')
    M.clic('pmj_btnEnregistrer')
    doit(not M.lp.ecritures and not M.lj.ecritures, 'T22 : fin avant début : rien n\'est écrit')
    M = form('000210')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Dates du projet'))
    M.tape('pmj_txtFin', '01/05/2026')
    doit('Fin (01/05/2026) avant le Début (01/06/2026)' in M.txt('pmj_lblManque'), f'T22 : une seule date changée : {M.txt("pmj_lblManque")}')
    M.tape('pmj_txtFin', '01/07/2026')
    doit(M.txt('pmj_lblManque') == 'Prêt à enregistrer.', M.txt('pmj_lblManque'))
    # --- phase et dates dans la même mise à jour : « Changement de phase » les couvre ; un montant, non
    M = form('000021')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Changement de phase'))
    M.tape('pmj_txtDebut', '01/01/2026')
    doit('la nature « Changement de phase » demande une nouvelle phase' in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    M.rt.saisies[('pmj_ddPhase', None)] = 'Clôturé' if 'Clôturé' in M.f('Concat(ProjStatuts, Value, "|")').split('|') else 'Projet'
    M.tape('pmj_txtFin', '31/12/2026')
    doit(M.txt('pmj_lblManque') == 'Prêt à enregistrer.' and M.txt('pmj_lblRes') == '3 changements · 3 lignes de journal', f'T22 : phase et dates : {M.txt("pmj_lblManque")}')
    M.tape('pmj_txtBudget', '1 200 000')
    doit('Budget TVAC : hors de la nature « Changement de phase », qui ne couvre que la phase, Début et Fin' in M.txt('pmj_lblManque'), M.txt('pmj_lblManque'))
    # --- C07 : montant négatif, texte, date impossible : dits en clair ; le titre compte ; « au moins un changement » absent
    M = form('000021')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Révision de montant'))
    M.tape('pmj_txtMotif', '')
    M.tape('pmj_txtBudget', 'abc')
    M.tape('pmj_txtEstim', '-5')
    M.tape('pmj_txtEvt', '31/02/2026')
    t = M.txt('pmj_lblManque')
    doit(M.txt('pmj_lblRes') == '3 saisies à corriger' and t.startswith('À corriger : Budget TVAC : montant attendu en euros') and
         'Estimation revue : montant négatif refusé : saisissez le nouveau cumul' in t and "Date de l'événement : le 31/02/2026 n'existe pas" in t and
         t.endswith('À compléter : motif.') and 'au moins un changement' not in t and 'illisible' not in t, f'T22 : C07 : {M.txt("pmj_lblRes")} | {t}')
    # --- constat avant d'enregistrer : estimation à 0,1 % du budget, points d'attention après enregistrement (sans seuil ajouté)
    M = form('000021')
    M.clic('pmj_btnNat', M.ligne('pmj_galNat', Nom='Révision de montant'))
    M.tape('pmj_txtEstim', '1 234,56')
    sv = M.txt('pmj_lblSavoir')
    doit(sv == 'À savoir, sans blocage : estimation 1 234,56 € pour 1 167 650 € de budget (écart −1 166 415,44 € · −99,9 %).' and
         M.p('pmj_lblSavoir', 'Color') == M.rt.glob['gPal']['Encre2'], f'T22 : constat : {sv}')
    M.tape('pmj_txtEstim', '2 000 000')
    pbs = [x for x in tient(M, 'Scr_ProjMaj') if 'pmj_lblSavoir' in x]
    doit(not pbs, f'T22 : « À savoir » tient dans son cadre : {pbs}')
    doit(M.txt('pmj_lblSavoir').endswith('après enregistrement : point B (estimation 2 000 000 € pour 1 167 650 € de budget).') and
         M.p('pmj_lblSavoir', 'Color') == M.rt.glob['gPal']['Alerte'], f'T22 : point d\'attention nouveau, dit avec son motif, en alerte : {M.txt("pmj_lblSavoir")}')
    # repli D12 : sans l'étiquette des points (Text ="" si Studio refuse le Patch), le constat et Enregistrer restent
    M.rt.ctls['pmj_lblCalcPoints'].props['Text'] = '=""'
    doit(M.txt('pmj_lblSavoir').startswith('À savoir, sans blocage : estimation 2 000 000 €') and 'point B' not in M.txt('pmj_lblSavoir') and
         M.txt('pmj_lblManque') == 'Prêt à enregistrer.', 'T22 : repli D12')
    M.rt.ctls['pmj_lblCalcPoints'].props['Text'] = '=' + G['A'].POINTS
    # --- centimes : la valeur exacte au journal (format brut unique) et à l'écran du journal ; euros entiers dans la vue, exact au survol
    M.tape('pmj_txtEstim', '1 234,56')
    M.clic('pmj_btnEnregistrer')
    lj = [c for k, c in M.lj.ecritures if k == 'création']
    doit(len(lj) == 1 and lj[0]['Nouvelle valeur'] == '1234.56' and lj[0]['Ancienne valeur'] == '', f'T22 : journal brut exact {lj}')
    doit(M.rt.courant == 'Scr_Projets' and any('1 234,56 €' in M.txt('prj_lblJoChg', r) for r in M.items('prj_galJournal') if not r['Entete']),
         'T22 : journal affiché au centime')
    ent = [r for r in M.items('prj_galJournal') if r['Entete'] and not r['Fictif']]
    doit(ent and M.txt('prj_lblJoEnt2', ent[0]).endswith(' · événement du 10/12/2026'), f'T22 : date de l\'événement au journal : {M.txt("prj_lblJoEnt2", ent[0]) if ent else ent}')
    re_ = M.ligne('prj_galVuMont', Lib='Estimation revue')
    doit(M.txt('prj_lblVuMV', re_) == '1 234,56 €' and nb(M.p('prj_lblVuMV', 'Tooltip', re_)) == 'Estimation revue : 1 234,56 €', 'T22 : vue au centime (F8)')
    # --- ordre de tabulation : lecture du formulaire, le motif après les champs, puis Annuler et Enregistrer
    ti = {n: int(float(str(M.rt.ctls[f'pmj_{n}'].props['TabIndex']).lstrip('='))) for n in ('galNat', 'txtEvt', 'txtBudget', 'txtFin', 'txtMotif', 'btnAnnuler', 'btnEnregistrer')}
    doit(ti['galNat'] < ti['txtEvt'] < ti['txtBudget'] < ti['txtFin'] < ti['txtMotif'] < ti['btnAnnuler'] < ti['btnEnregistrer'] and ti['galNat'] >= 1,
         f'T22 : ordre de tabulation {ti}')
    # tour 2 : une seule règle pour l'onglet ouvert (ProjOnglet) ; « Poser les dates » (nature passée par Navigate, posée dans OnVisible)
    M = Monde(G, I).ouvre('Scr_Projets')
    M.clic('prj_btnGrA', M.ligne('prj_galRegles', Lettre='D'))
    M.clic('prj_btnLiLigne', next(r for r in M.items('prj_galListe') if not r['Entete']))
    o2 = M.rt.loc.get('locOnglet')
    M.tape('prj_txtAller', '151')
    M.rt.execute(M.rt.ctls['prj_txtAller'], 'OnChange')
    msg = M.txt('prj_lblVuMsg')
    doit((o2, M.rt.loc.get('locOnglet')) == ('dates', 'dates') and msg.startswith('Projet ouvert dans Jolimont : le tableau et les autres vues suivent cet hôpital'),
         f'T22 : onglet ouvert : point D {o2}, recherche {M.rt.loc.get("locOnglet")} ; message {msg[:60]}')
    M = Monde(G, I)
    M.rt.ouvre('Scr_ProjMaj', {'locMajProjet': '000021', 'locMajMode': 'maj', 'locMajRetour': 'planning', 'locMajNatureInit': 'Dates du projet'})
    ok1 = M.rt.loc.get('locMajNature') == 'Dates du projet' and M.rt.loc.get('locMajNatureInit') == ''
    M.rt.ouvre('Scr_Projets', {})
    M.rt.ouvre('Scr_ProjMaj', {'locMajProjet': '000021', 'locMajMode': 'maj', 'locMajRetour': ''})
    doit(ok1 and M.rt.loc.get('locMajNature') == '' and 'locMajNatureInit: "Dates du projet"' in G['A'].poser_dates('ThisItem.Num', 'planning'),
         'T22 : « Poser les dates » : nature passée par Navigate, oubliée ensuite')
    # --- tour 2 (avis F, D et ARBITRE_2)
    M = Monde(G, I).ouvre('Scr_Projets')
    doit(nb(M.f('ProjRegleMotif("C", LookUp(colProj, Num = "000121"))')) == 'facturé 6 740,31 € > engagé 6 740,30 €' and
         nb(M.f('ProjEcartTexte(2382169.45, 2291667)')) == '+90 502,45 € · +3,9 %' and nb(M.f('ProjEcartTexte(1167650, 1167650)')) == '0 € · 0,0 %',
         'T22 : motifs et écarts au centime (ARBITRE_2, décision 1 ; 000121 réel)')
    rb = next(r for r in M.items('prj_galMontants') if r['Lib'] == 'Budget TVAC')
    doit(M.txt('prj_lblGrMR1', rb) == f'sur {references()["nBudget"]:.0f} des {references()["N"]:.0f} projets · {references()["N"] - references()["nBudget"]:.0f} sans budget',
         f'T22 : couverture du budget en clair (F7, D1) : {M.txt("prj_lblGrMR1", rb)}')
    doit(nb(M.f('ProjRegleTexte("B")')) == 'estimation revue > budget + 10 %, seuil par défaut', 'T22 : seuil par défaut (F9, D4)')
    _, _, _, prm = donnees()
    for x in prm:
        if x['Title'] == 'Projets.SeuilEstimation':
            x['Valeur'], x['Modifié'], x['Modifié par'] = '0.5', datetime(2026, 12, 10, 4, 0), {'DisplayName': 'compte d\'essai', 'Email': ''}
    M5 = Monde(G, I, params=prm).ouvre('Scr_Projets')
    doit(nb(M5.f('ProjRegleTexte("B")')) == "estimation revue > budget + 50 %, seuil modifié le 10/12/2026 par compte d'essai, défaut 10 %",
         'T22 : seuil modifié, date et auteur (F9, D4)')
    # F1 : le pied du journal ne compte pas une ligne dont le projet n'est pas lu (projet « Essai » ou supprimé)
    j0 = dict(M.rt.cols['colProjJournal'][0], Fictif=False, ProjetId=-1.0, MiseAJour='essai-hors-liste')
    M.rt.cols['colProjJournal'].append(j0)
    doit(M.txt('prj_lblGrPied').startswith('Aucune modification enregistrée dans MIHA'), f'T22 : pied du journal (F1) : {M.txt("prj_lblGrPied")[:60]}')
    M.rt.cols['colProjJournal'].pop()
    # D2 : points de la portée dans le sous-titre de la liste ; D14 : dépôt « bientôt »
    M.clic('prj_btnTab', M.ligne('prj_galTab', Code='CHJ'))
    doit(M.txt('prj_lblLiSous').endswith(' · points B 5 · D 4') and M.txt('prj_lblTabMarq', M.ligne('prj_galTab', Code='CHJ')) == 'B 5 · D 4', M.txt('prj_lblLiSous'))
    M.ouvre('Scr_Projets', locProjet='000021')
    doit(M.txt('prj_lblVuDepot') == 'Justificatif · bientôt', 'T22 : dépôt « bientôt » (D14, F11)')
    # « Aller à » depuis la mise à jour : l'hôpital posé est dit (D5)
    doit('Projet ouvert dans Kennedy' in str(M2.rt.navs[-1][1].get('locMsg')) if M2.rt.navs else False, 'T22 : hôpital posé par la recherche, dit (D5)')
    # --- tour 3 : « 1 baisse » ouvre les écarts calculables de la File (entrée de B) ; Annuler revient sur l'onglet d'origine
    M = Monde(G, I).ouvre('Scr_Projets')
    re_ = M.ligne('prj_galMontants', Lib='Estimation revue')
    doit(M.vis('prj_btnGrMEcarts', re_) and not M.vis('prj_btnGrMEcarts', M.ligne('prj_galMontants', Lib='Engagé')), 'T22 : lien des écarts, ligne Estimation seule')
    M.rt.execute(M.rt.ctls['prj_btnGrMEcarts'], 'OnSelect', re_)
    doit(M.rt.navs and M.rt.navs[-1] == ('Scr_ProjFile', {'locFilOnglet': 'ecart', 'locFilEcarts': True}) and M.rt.glob['gProj']['Vue'] == 'file',
         f'T22 : « 1 baisse » vers la File {M.rt.navs[-1:]}')
    for depart, attendu in (('justif', 'justif'), ('dates', 'dates'), ('journal', 'journal')):
        M = Monde(G, I).ouvre('Scr_Projets', locProjet='000021', locOnglet=depart)
        M.clic('prj_btnVuMaj')
        M.clic('pmj_btnAnnuler')
        doit(M.rt.courant == 'Scr_Projets' and M.rt.loc.get('locOnglet') == attendu, f'T22 : Annuler revient sur « {depart} » : {M.rt.loc.get("locOnglet")}')
    M = Monde(G, I)
    M.rt.ouvre('Scr_ProjMaj', {'locMajProjet': '000210', 'locMajMode': 'maj', 'locMajRetour': 'planning', 'locMajNatureInit': 'Dates du projet'})
    M.clic('pmj_btnRetour')
    doit(M.rt.courant == 'Scr_Projets' and M.rt.loc.get('locOnglet') == 'dates' and M.rt.loc.get('locRetour') == 'planning',
         'T22 : « Revenir au projet » après « Poser les dates » : Dates et suivi')
    # barre des vues : survol et appui translucides sur les quatre surfaces (C13, constat de B : le survol opaque masquait l'onglet actif)
    M = Monde(G, I).ouvre('Scr_Projets')
    doit(all('RGBA(' in M.rt.ctls[f'prj_btnVue{i}'].props['HoverFill'] and 'RGBA(' in M.rt.ctls[f'prj_btnVue{i}'].props['PressedFill'] for i in range(4)),
         'T22 : barre des vues, survol translucide')
    print('   T22 : recherche des projets (n°, N° FM, intitulé ; un résultat s\'ouvre, plusieurs en liste), sous-titre par portée, marqueurs gardés '
          'avec un projet ouvert, FM vide non provisoire, fin avant le début (point C, vue, saisie refusée), phase et dates ensemble, messages en clair '
          '(À corriger / À compléter, titre qui compte), constat et points après enregistrement, centimes au journal, ordre de tabulation')


def main():
    G = genere()
    statiques(G)
    I = interprete()
    simulation(G, I)
    t22(G, I)
    # textes qui tiennent et mots interdits, sur les états des maquettes ; texte retouché de Scr_ProjParam
    pbs, mots = [], []
    etats = etats_maquettes(G, I)
    for nom, M, ecran, focus in etats:
        pbs += tient(M, ecran)
        for c, t in textes_visibles(M, ecran):
            for rx, quoi in INTERDITS:
                if rx.search(t):
                    mots.append(f'{nom} : {c} : {quoi} dans « {t[:60]} »')
    for p in sorted(set(pbs)) + sorted(set(mots)):
        doit(False, p)
    M = Monde(G, I).ouvre('Scr_ProjParam')
    (c,) = [c for c in M.rt.ecrans['Scr_ProjParam'].tous() if c.type.startswith('Label@') and 'Lus par le pilotage' in c.props.get('Text', '')]
    t = M.pfx.texte(M.rt.prop(c, 'Text'))
    w, h, taille = (float(M.rt.prop(c, k)) for k in ('Width', 'Height', 'Size'))
    doit(nb_lignes(t, w - 5, taille) * taille * 4 / 3 * 1.3 <= h + 1, f'Scr_ProjParam.{c.nom} : « {t[:40]} » ne tient pas dans {h:.0f} px')
    print(f'   textes : {len(etats)} états contrôlés, aucun texte coupé hors coupes voulues ; aucun mot interdit à l\'écran (« vide » pour une valeur, '
          f'« Groupe HELORA », « flux », « Journal des exports ») ; Scr_ProjParam : texte « Utilisé par » retouché tient' if not pbs and not mots else
          '   textes : dépassements ou mots interdits')
    integration_b(G, I)
    if '--maquettes' in sys.argv:
        maquettes(G, I)
    print('Résultat :', 'OK' if not ERR else f'ÉCHEC ({len(ERR)})')
    return 0 if not ERR else 1


if __name__ == '__main__':
    sys.exit(main())
