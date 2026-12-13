"""Essais de la table B (lot INC-1) : contrôles de Studio, contrôleur complet sur une copie de l'appli augmentée, chiffres recalculés.

1. tools/verif_studio.py sur rounds/INC/CODE/B/sortie/*.yaml.
2. Copie de rounds/T25/app_genere dans /tmp/inc_b/app ; les 3 écrans de B y sont ajoutés après la passe finale de l'assemblage
   (t25_assemble.passe_ecran), avec un BOUCHON du contrat de la table A (App.Formulas : TInc, IncCharger, IncSym, IncPicto,
   colIncExt ; écran Scr_IncCoupe minimal) pour que les noms du contrat existent. Le contrôleur complet tourne sur l'appli d'origine
   et sur la copie augmentée ; on rapporte les constats nouveaux, hors bouchon.
3. Relecture des textes des écrans : mots interdits (SPEC §5), écritures, tailles de texte, tailles d'icônes.
4. Chiffres que les écrans afficheront sur les données réelles, recalculés depuis rounds/INC/maquette/*.json et DONNEES*.md,
   avec le même algorithme que les formules (tri, résumés, pagination de la feuille).
Usage : python3 -B rounds/INC/CODE/B/essai_b.py     (écrit seulement sous /tmp/inc_b)"""
import collections
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

sys.dont_write_bytecode = True
REEL = Path('/home/claude/miha')
ICI = Path(__file__).resolve().parent
SORTIE = ICI / 'sortie'
TMP = Path('/tmp/inc_b')
APP0 = REEL / 'rounds/T25/app_genere'
CTRL = REEL / 'rounds/T25/CODE/controle_complet.py'
SOURCES = REEL / 'rounds/T25/data/colonnes_sources.txt'
ok_global = True


def charge(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    sys.modules[nom] = m
    s.loader.exec_module(m)
    return m


# ------------------------------------------------------------------------------------------------ 1. verif_studio
def etape1():
    r = subprocess.run([sys.executable, '-B', 'tools/verif_studio.py', *map(str, sorted(SORTIE.glob('*.yaml')))], cwd=REEL, capture_output=True, text=True)
    print('1. verif_studio sur la sortie B :', r.stdout.strip().splitlines()[-1])
    if r.returncode:
        print(r.stdout)
    return r.returncode == 0


# ------------------------------------------------------------------------------------------------ 2. contrôleur complet
BOUCHON_EN = '''//=========== BOUCHON DE LA TABLE B, ESSAI SEULEMENT, À NE PAS COLLER : contrat SPEC_INC1 §3 (table A) ===========
TInc := Type({Etat: Text, Lu: DateTime, Filtre: Text, Bloc: Text, Etage: Text, Local: Number, Fiche: Number, Portee: Text, Page: Number});
IncVide(): TInc = {Etat: "", Lu: Blank(), Filtre: "tout", Bloc: "", Etage: "", Local: 0, Fiche: 0, Portee: "etage", Page: 1};
IncSym(k: Text, coul: Text, t: Number): Text = "data:image/svg+xml;utf8," & EncodeUrl("<svg xmlns='http://www.w3.org/2000/svg' width='" & t & "' height='" & t & "' viewBox='0 0 24 24' fill='none' stroke='" & coul & "' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'><path d='" & Switch(k, "?", "M8.8 8.4a3.3 3.3 0 0 1 6.4 1.1c0 2.3-3.2 2.6-3.2 4.9M12 18.4v.2", "X", "M7 7l10 10M17 7L7 17", "M5.5 12.6l4.2 4.2L18.5 7.5") & "'/></svg>");
IncPicto(cle: Text, sombre: Boolean): Text = IcoSvg("extincteur", If(sombre, "#A3B8BA", "#4A6166"), false);
IncHeure(d: DateTime): Text = Text(d, "dd/mm/yyyy") & " à " & Substitute(Text(d, "hh:mm"), ":", " h ");
IncCharger(): Void = {If(IsBlank(gInc.Filtre), Set(gInc, IncVide())); Set(gInc, Patch(gInc, {Etat: "lecture"})); Set(gIncBuEtat, "lecture"); ClearCollect(colIncBU, Table({Id: 1, Title: "", Pole: "", Site: "", Bloc: "", Etage: "", N: 1, Calc: Now(), RF: 1, PdO: 1, PdR: 1, RxO: 1, RxR: 1})); Set(gIncBuEtat, "lu"); ClearCollect(colIncExt, Table({Id: 1, Code: "", BuId: 1, Bu: "", Site: "", Bloc: "", Etage: "", Local: 1, Type: "", Souscat: "", Statut: "", Expire: "", Etat: "", Benor: "", Cartouche: "", Commentaire: "", Cree: Now(), Modifie: Now(), Nature: "", Motif: "", MotifEncode: "", Essai: false, Installation: "", Peremption: "", Controle: "", Modif: false, Lien: ""})); Set(gInc, Patch(gInc, {Etat: "lu", Lu: Now()}))};
IncOuvrir(): Void = {If(gInc.Etat <> "lu" || IsBlank(gInc.Lu) || DateDiff(gInc.Lu, Now(), TimeUnit.Minutes) >= 10, IncCharger())};'''
BOUCHON_COUPE = '''Screens:
  Scr_IncCoupe:
    Properties:
      Fill: =gPal.Fond
    Children:
      - icb_lblBouchon:
          Control: Label@2.5.1
          Properties:
            Text: |-
              ="Bouchon de la table B : coupe codée par la table A"
            X: =72
            Y: =92
            Width: =600
            Height: =40
            TabIndex: =0
            DisplayMode: =DisplayMode.Disabled
            FocusedBorderThickness: =2
            Visible: =gInc.Etat = "lu"
'''


def constats(rapport: Path):
    """Constats du rapport, par règle, sans les numéros de ligne (le décalage des lignes ne compte pas comme nouveau)."""
    out, regle = collections.Counter(), None
    for l in rapport.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^\[(\w+)\]', l)
        if m:
            regle = m.group(1)
        elif l.startswith('  - ') and regle:
            t = re.sub(r':\d+ ', ' ', l[4:])
            if regle == 'R13b':      # même collection, liste « remplie dans … » allongée par les nouveaux écrans : pas un constat neuf
                m2 = re.search(r' : (col\w+) remplie', t)
                t = m2.group(1) if m2 else t
            out[(regle, t)] += 1
    return out


def etape2():
    TMP.mkdir(exist_ok=True)
    app = TMP / 'app'
    if app.exists():
        shutil.rmtree(app)
    shutil.copytree(APP0, app)
    A = charge('t25_assemble', REEL / 'rounds/T25/CODE/t25_assemble.py')
    tout = '\n'.join(p.read_text(encoding='utf-8') for p in sorted(app.rglob('*')) if p.suffix in ('.yaml', '.pfx'))
    selects = set(re.findall(r'\bSelect\(\s*(\w+)\s*\)', tout))
    journal, detail = collections.Counter(), []
    for f in sorted(SORTIE.glob('*.yaml')):
        neuf = A.passe_ecran(f.read_text(encoding='utf-8'), selects, journal, detail, f.name)
        yaml.safe_load(neuf)
        (app / 'screens' / f.name).write_text(neuf, encoding='utf-8')
    # depuis l'intégration (13/12, 01 h 02), app_genere porte déjà le contrat réel de A (App.Formulas, Scr_IncCoupe) : pas de bouchon,
    # l'essai mesure alors l'écart entre les écrans de B déjà assemblés et ceux de sortie/
    integre = 'IncOuvrir(): Void' in (app / 'App.Formulas.en.pfx').read_text(encoding='utf-8')
    if not integre:
        (app / 'screens' / 'Scr_IncCoupe.yaml').write_text(BOUCHON_COUPE, encoding='utf-8')
        sys.path.insert(0, str(REEL / 'tools'))
        from fx_fr import to_fr
        for nom, b in (('App.Formulas.en.pfx', BOUCHON_EN), ('App.Formulas.fr.pfx', to_fr(BOUCHON_EN))):
            p = app / nom
            p.write_text(p.read_text(encoding='utf-8').rstrip('\n') + '\n' + b + '\n', encoding='utf-8')
    print('   base : ' + ('appli intégrée (contrat réel de A, sans bouchon)' if integre else 'appli sans A, bouchon du contrat A'))
    print(f'2. copie augmentée : {app} (passe finale sur les 3 écrans B : {sum(journal.values())} actions)')
    rap0, rap1 = TMP / 'rapport_origine.txt', TMP / 'rapport_augmente.txt'
    codes = []
    for a, r in ((APP0, rap0), (app, rap1)):
        p = subprocess.run([sys.executable, '-B', str(CTRL), '--app', str(a), '--sources', str(SOURCES), '--sortie', str(r)], capture_output=True, text=True)
        codes.append(p.returncode)
        print(f'   controle_complet --app {a} : code {p.returncode} ; {p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr[-300:]}')
    c0, c1 = constats(rap0), constats(rap1)
    neufs = c1 - c0
    bouchon = {k: v for k, v in neufs.items() if 'Scr_IncCoupe' in k[1] or 'icb_' in k[1] or 'BOUCHON' in k[1] or 'IncVide' in k[1]}
    vrais = {k: v for k, v in neufs.items() if k not in bouchon}
    par = collections.Counter(k[0] for k in vrais.elements()) if hasattr(vrais, 'elements') else collections.Counter()
    par = collections.Counter()
    for (rg, _), v in vrais.items():
        par[rg] += v
    print(f'   constats nouveaux (hors bouchon) : {sum(vrais.values())} ; par règle : {dict(sorted(par.items()))} ; dus au bouchon : {sum(bouchon.values())}')
    for (rg, t), v in sorted(vrais.items()):
        print(f'     [{rg}] x{v} {t[:230]}')
    disparus = c0 - c1
    if disparus:
        print(f'   constats disparus : {sum(disparus.values())}')
    # requêtes classées « au moins une colonne indexée » (info) : la recherche de l'en-tête commun et la lecture de HEL-ISE par Title
    attendus = {k: v for k, v in vrais.items() if k[0] == 'P05b' and 'au moins une colonne indexée' in k[1]}
    autres = {k: v for k, v in vrais.items() if k not in attendus}
    print(f'   bilan : {sum(autres.values())} constat nouveau hors P05b « colonne indexée » ; {sum(attendus.values())} P05b info (requêtes sur colonne indexée)')
    r = subprocess.run([sys.executable, '-B', 'tools/verif_studio.py', *map(str, sorted((app / 'screens').glob('*.yaml'))), str(app / 'App.Formulas.en.pfx')],
                       cwd=REEL, capture_output=True, text=True)
    print('   verif_studio sur la copie augmentée (écrans + App.Formulas.en) :', r.stdout.strip().splitlines()[-1])
    return codes[1] == 0 and r.returncode == 0, autres


# ------------------------------------------------------------------------------------------------ 3. relecture des textes
INTERDITS = ['conforme', 'à jour', 'état actuel', 'à traiter', 'rien à vérifier', 'aucune à vérifier']


def etape3():
    ok = True
    print('3. relecture des écrans B')
    for f in sorted(SORTIE.glob('*.yaml')):
        t = f.read_text(encoding='utf-8')
        d = yaml.safe_load(t)
        pb = []
        for m in INTERDITS:
            if m in t:
                pb.append(f'mot interdit « {m} »')
        if re.search(r'[\U0001F000-\U0001FFFF☀-➿]', t):
            pb.append('emoji')
        for m in re.finditer(r'\b(Patch|Remove|RemoveIf|Collect|ClearCollect|SubmitForm|Update|UpdateIf)\(\s*(\'[^\']+\'|[A-Za-z][\w ]*)', t):
            cible = m.group(2).strip("'")
            if m.group(1) == 'SubmitForm' or (not cible.startswith(('col', 'gInc')) and m.group(1) != 'Patch') or (m.group(1) == 'Patch' and cible not in ('gInc', 'gNav', 'a', 'LookUp')):
                pb.append(f'écriture suspecte : {m.group(0)[:60]}')
        tailles, icones = collections.Counter(), collections.Counter()

        def tous(enf):
            for c in enf or []:
                for n, v in c.items():
                    yield n, v
                    yield from tous(v.get('Children'))
        (e,) = d['Screens'].values()
        for n, v in tous(e.get('Children')):
            p = v.get('Properties', {})
            s = str(p.get('Size', ''))
            for x in re.findall(r'\b(\d+)\b', s):
                tailles[int(x)] += 1
                if int(x) < 9:
                    pb.append(f'{n} : Size {x} sous 9')
            if v['Control'].startswith('Image') and re.fullmatch(r'=\d+', str(p.get('Width', ''))) and re.fullmatch(r'=\d+', str(p.get('Height', ''))):
                w, h = int(p['Width'][1:]), int(p['Height'][1:])
                icones[(w, h)] += 1
        print(f'   {f.name} : {"OK" if not pb else "; ".join(sorted(set(pb)))} · tailles de texte {dict(sorted(tailles.items()))} · images (l x h) {dict(sorted(icones.items()))}')
        ok &= not pb
    return ok


# ------------------------------------------------------------------------------------------------ 4. chiffres recalculés
DATA = REEL / 'rounds/INC/maquette'
ETAGES = json.load(open(DATA / 'chj_etages.json', encoding='utf-8'))['etages']
BLA = json.load(open(DATA / 'chj_blocA_extincteurs.json', encoding='utf-8'))['extincteurs']
ESSAI = 'CHJ/A/08/09/EXTIN03'
S_PAGE = 11


def rang(e):
    return -int(e[2:]) if e.startswith('S-') else int(e[1:3]) + (0.5 if e.endswith('b') else 0)


def humain(e):
    if e == 'N00':
        return 'Rez-de-chaussée'
    n = abs(int(rang(e)))
    return ('1er' if n == 1 else f'{n}e') + (' sous-sol' if e.startswith('S') else ' étage')


def nature(r):
    return '?' if r['statut'] == 'Disparu' else 'V' if r['statut'] == 'Ok' else 'X'


def motif_encode(r):   # gen_inc3.motif : libellé encodé complet (contrat : MotifEncode, calculé par la table A)
    if r['statut'] == 'Disparu':
        return 'Disparu'
    if r['statut'] == 'Ok':
        return 'Ok'
    if r['expire'] == 'Oui':
        ex = [x for x, c in [('percuté', r['etat'] == 'Percuté'), ('coup', r['etat'] == 'Coup')] if c]
        return 'Nok · expiré' + (', ' + ', '.join(ex) if ex else '')
    inc = r['benor'] == 'Inconnu' and r['cartouche'] == 'Inconnu'
    m = [x for x, c in [('Benor et cartouche inconnus', inc), ('Benor illisible', r['benor'] == 'Illisible'), ('Benor inconnu', r['benor'] == 'Inconnu' and not inc),
                         ('cartouche illisible', r['cartouche'] == 'Illisible'), ('cartouche inconnue', r['cartouche'] == 'Inconnu' and not inc),
                         ('percuté', r['etat'] == 'Percuté'), ('coup', r['etat'] == 'Coup')] if c]
    return 'Nok · ' + (', '.join(m) if m else 'aucun motif visible')


def resume(fs):
    """Résumé d'une ligne de l'étage, mêmes règles que rec_local (inc_b.py)."""
    d = sum(nature(r) == '?' for r in fs)
    ne = sum(nature(r) == 'X' and r['expire'] == 'Oui' for r in fs)
    na = sum(nature(r) == 'X' and r['expire'] != 'Oui' for r in fs)
    ok = sum(nature(r) == 'V' for r in fs)
    nx = ne + na
    pl = lambda n, u: f'{n} {u}{"s" if n > 1 else ""}'
    tx = '' if nx == 0 else pl(nx, 'expiré') if ne == nx else f'{nx}, dont {pl(ne, "expiré")}' if ne else f'{nx} en défaut'
    parts = ([f'? {d}'] if d else []) + ([f'X {tx}'] if nx else []) + ([f'V {ok}'] if ok else [])
    return (d, ne, na, ok), ' · '.join(parts) or '—'


def items(etages, toutes):
    """Éléments de la feuille dans l'ordre de G (étage du haut vers le bas, titre puis lignes par local et numéro de code)."""
    it = []
    for e in sorted({r['etage'] for r in BLA if r['etage'] in etages}, key=rang, reverse=True):
        tous = [r for r in BLA if r['etage'] == e]
        at = sorted([r for r in tous if toutes or nature(r) != 'V'], key=lambda r: (r['local'], int(r['code'][5:])))
        na = sum(nature(r) != 'V' for r in tous)
        nt = len(tous)
        if toutes:
            ht = f'{nt} fiche{"s" if nt > 1 else ""}' + (f' : {na} à vérifier' if na else '') + ((', ' if na else ' : ') + f'{nt - na} Ok à l\'encodage' if nt - na else '')
        elif na == 0:
            ht = f'{nt} fiches, toutes Ok à l\'encodage, non imprimées (portée : à vérifier)' if nt > 1 else '1 fiche, Ok à l\'encodage, non imprimée (portée : à vérifier)'
        else:
            ht = f'{nt} fiche{"s" if nt > 1 else ""} : {na} à vérifier' + (f' ; {nt - na} Ok à l\'encodage, non imprimée{"s" if nt - na > 1 else ""}' if nt - na else '')
        it.append(('h', e, bool(at), f'{e} · {humain(e)} · {ht}'))
        it += [('r', e, True, r) for r in at]
    return it


def pages(it):
    """Même règle que _nx (inc_b.py) : S_PAGE cases ; page qui commence par une ligne : titre « suite » ; titre jamais seul en bas."""
    M, s, starts = len(it), 1, []
    while s <= M:
        starts.append(s)
        j = min(M, s + S_PAGE - 1 - (1 if it[s - 1][0] == 'r' else 0))
        s = j if (j < M and it[j - 1][0] == 'h' and it[j - 1][2]) else j + 1
    return [sum(1 for x in it[a - 1:(starts[k + 1] - 1 if k + 1 < len(starts) else M)] if x[0] == 'r') for k, a in enumerate(starts)]


def etape4():
    print('4. chiffres recalculés (données réelles des JSON ; P5 entre crochets)')
    ex = [r for r in ETAGES if r['extincteurs']]
    s = lambda k: sum(r['extincteurs'][k] for r in ex)
    tot, dis, ne, na, ok = s('total'), s('disparu'), s('nok_expire'), s('nok_autre'), s('ok')
    essai = [r for r in BLA if r['titre'] == ESSAI]
    print(f'   Accueil · {tot} fiches, à CHJ seulement [296] ; ? {dis} disparus, dont {sum(nature(r) == "?" for r in essai)} d\'essai [22, 1] ; '
          f'X {ne + na} en défaut [150] ; V {ok} Ok [124] ; somme {dis + ne + na + ok}')
    rf = [r for r in ETAGES if r['rf']]
    print(f'   Accueil, bande Locaux · ' + ' ; '.join(f'{site} : {sum(r["rf"] for r in rf)} locaux RF sur {len(rf)} étages' for site in ['CHJ']) +
          f' [67 sur 2] ; produits dangereux {sum(r["pd_oui"] for r in ETAGES)} « Oui », RX {sum(r["rx_oui"] for r in ETAGES)} « Oui » (CHJ seul a des valeurs, DONNEES_MAQUETTE l.6-9)')
    for e, attendu in (('S-3', (33, 7, 19, 15)), ('N00', (68, 3, 4, 4))):
        b = next(r for r in ETAGES if r['bloc'] == 'A' and r['etage'] == e)
        fs = [r for r in BLA if r['etage'] == e]
        locs = collections.defaultdict(list)
        for r in fs:
            locs[r['local']].append(r)
        n_loc = b['locaux'] + (1 if e == 'N00' else 0)     # N00 : + 001.1 « TEST », fiche HEL-ISE sans BU (DONNEES_MAQUETTE l.40-46)
        a_ver = sum(nature(r) != 'V' for r in fs)
        hors = [r for r in fs if r['local_existe'] != 'Oui']
        print(f'   Étage A/{e} · {n_loc} locaux existants · {len(fs)} fiches dans {len(locs)} locaux, dont {a_ver} à vérifier · hors locaux existants : {len(hors)} '
              f'[{attendu[0]} ; {attendu[2]} dans {attendu[1] if e == "S-3" else 3} ; {attendu[3]}]')
        tri = sorted(locs, key=lambda k: (-resume(locs[k])[0][0], -resume(locs[k])[0][1], k))
        print('     lignes « Avec un extincteur » : ' + ' | '.join(f'{k:03d} {locs[k][0]["nom_local"]} : {resume(locs[k])[1]}' for k in tri))
        print(f'     filtres : avec un extincteur · {len(locs)} ; tous les locaux · {n_loc} ; avec un disparu : {sum(1 for k in locs if resume(locs[k])[0][0]) or "aucun"}'
              + (' ; avec un degré RF · 37 (DONNEES_MAQUETTE l.40 : 37 fiches « Oui », dont 3 de test)' if e == 'N00' else ' ; avec un degré RF : aucun (rf 0)'))
        k0 = tri[0]
        print(f'     panneau, local {k0:03d} : ' + ' | '.join(f'{r["code"]} {nature(r)} {motif_encode(r).replace("Nok · ", "")} {r["type"]}' + (f' · {r["souscat"]}' if r['souscat'] != 'Standard' else '')
                                                         for r in sorted(locs[k0], key=lambda r: ({'?': 0, 'X': 1, 'V': 2}[nature(r)], int(r['code'][5:])))))
    n_et = sum(nature(r) != 'V' for r in BLA if r['etage'] == 'S-3')
    n_bv = sum(nature(r) != 'V' for r in BLA)
    print(f'   Boutons de tournée (étage S-3) · cet étage · {n_et} [15] ; bloc A · {n_bv} [35] ; bloc A, toutes · {len(BLA)} [68]')
    f1 = next(r for r in BLA if r['titre'] == 'CHJ/A/00/004/EXTIN01')
    print(f'   Fiche CHJ/A/00/004/EXTIN01 · {f1["type"]} · {f1["souscat"]} ; statut {f1["statut"]} ; expiré {f1["expire"]} ; {f1["etat"]} ; Benor {f1["benor"]} ; '
          f'cartouche {f1["cartouche"]} ; pastille « {motif_encode(f1).replace("Nok · ", "")} » ; modifiée le {f1["modifie"]}')
    ordre = sorted({r['etage'] for r in BLA}, key=rang, reverse=True)
    for nom, et, toutes, att, ident in (('bloc A, à vérifier', ordre, False, (35, 5), 'TOUR-CHJ-A-VERIF-20261212-1310'),
                                        ('étage S-3, à vérifier', ['S-3'], False, (15, 2), 'TOUR-CHJ-A-S-3-VERIF-20261212-1310'),
                                        ('bloc A, toutes', ordre, True, (68, 8), 'TOUR-CHJ-A-TOUTES-20261212-1310')):
        it = items(et, toutes)
        ps = pages(it)
        nl = sum(x[0] == 'r' for x in it)
        print(f'   Feuille {nom} · {nl} lignes, {len(ps)} pages [{att[0]}, {att[1]}] ; lignes par page {ps} ; {ident} (lecture du 12/12/2026 à 13 h 10)')
    it = items(ordre, False)
    p1 = it[:11]
    print('     page 1 : ' + ' | '.join(x[3] if x[0] == 'h' else f'{x[3]["titre"]} {x[3]["local"]:03d} {x[3]["nom_local"]} {x[3]["type"]} « {motif_encode(x[3])}' +
                                       (" · valeurs d'essai" if x[3]['titre'] == ESSAI else '') + ' »' for x in p1))
    d4 = sum(nature(r) == '?' for r in BLA)
    print(f'     encodé : {d4} disparus, dont {sum(nature(r) == "?" and r["titre"] == ESSAI for r in BLA)} aux valeurs d\'essai et '
          f'{sum(nature(r) == "X" for r in BLA)} en défaut [4, 1, 31] ; créées le 10/06/2026 (DONNEES_MAQUETTE l.70)')
    return True


# ------------------------------------------------------------------------------------------------ 5. essai croisé avec la sortie de la table A
def etape5():
    """Si rounds/INC/CODE/A/sortie existe : appli d'origine + App.Formulas, Scr_IncCoupe, Scr_Pole, Scr_Site de A + écrans de B (passe
    finale) + rail vers l'accueil (PATCH §3) ; contrôleur complet et verif_studio, constats nouveaux par rapport à l'appli d'origine."""
    a_sortie = REEL / 'rounds/INC/CODE/A/sortie'
    if not (a_sortie / 'App.Formulas.en.pfx').exists():
        print('5. essai croisé avec A : sortie de A absente, non fait')
        return True
    app = TMP / 'app_ab'
    if app.exists():
        shutil.rmtree(app)
    shutil.copytree(APP0, app)
    A = charge('t25_assemble', REEL / 'rounds/T25/CODE/t25_assemble.py')
    for nom in ('App.Formulas.en.pfx', 'App.Formulas.fr.pfx'):
        shutil.copy2(a_sortie / nom, app / nom)
    tout = '\n'.join(p.read_text(encoding='utf-8') for p in sorted(app.rglob('*')) if p.suffix in ('.yaml', '.pfx'))
    selects = set(re.findall(r'\bSelect\(\s*(\w+)\s*\)', tout))
    for f in sorted(a_sortie.glob('*.yaml')):      # écrans de A, passe finale comme à l'assemblage
        (app / 'screens' / f.name).write_text(A.passe_ecran(f.read_text(encoding='utf-8'), selects, collections.Counter(), [], f.name), encoding='utf-8')
    for f in sorted(SORTIE.glob('*.yaml')):
        (app / 'screens' / f.name).write_text(A.passe_ecran(f.read_text(encoding='utf-8'), selects, collections.Counter(), [], f.name), encoding='utf-8')
    avant, apres = RAIL
    m_avant, m_apres = RAIL_METIER
    n = 0
    for p in sorted((app / 'screens').glob('*.yaml')):
        if p.stem in ('Scr_IncAccueil', 'Scr_IncEtage', 'Scr_IncTournee'):
            continue
        lignes = p.read_text(encoding='utf-8').split('\n')
        for i, l in enumerate(lignes):
            if avant in l and 'Scr_IncAccueil' not in l:
                if p.stem in ('Scr_Pole', 'Scr_Site') and m_avant in l:
                    n += l.count(m_avant)
                    lignes[i] = l.replace(m_avant, m_apres)
                else:
                    n += l.count(avant)
                    lignes[i] = l.replace(avant, apres)
        p.write_text('\n'.join(lignes), encoding='utf-8')
    rap = TMP / 'rapport_ab.txt'
    r = subprocess.run([sys.executable, '-B', str(CTRL), '--app', str(app), '--sources', str(SOURCES), '--sortie', str(rap)], capture_output=True, text=True)
    c0, c1 = constats(TMP / 'rapport_origine.txt'), constats(rap)
    neufs = c1 - c0
    par = collections.Counter()
    for (rg, _), v in neufs.items():
        par[rg] += v
    nb = {k: v for k, v in neufs.items() if any(e in k[1] for e in ('Scr_IncAccueil', 'Scr_IncEtage', 'Scr_IncTournee', 'ina_', 'ine_', 'int_'))}
    parb = collections.Counter()
    for (rg, _), v in nb.items():
        parb[rg] += v
    print(f'5. essai croisé avec la sortie de A ({a_sortie}) : rail {n} formules ; controle_complet code {r.returncode} ; constats nouveaux {sum(neufs.values())} '
          f'(toute l\'appli) par règle {dict(sorted(par.items()))} ; sur les écrans de B : {dict(sorted(parb.items()))}')
    for (rg, t), v in sorted(nb.items()):
        if rg != 'P05b':
            print(f'     [{rg}] x{v} {t[:200]}')
    for (rg, t), v in sorted(neufs.items()):
        if rg in ('R01', 'R02', 'R03', 'R05', 'R07', 'R08', 'R12', 'R16', 'R17', 'R18', 'R19', 'R20', 'R25', 'D01', 'D04') and (rg, t) not in nb:
            print(f'     (hors B) [{rg}] x{v} {t[:200]}')
    v = subprocess.run([sys.executable, '-B', 'tools/verif_studio.py', *map(str, sorted((app / 'screens').glob('*.yaml'))), str(app / 'App.Formulas.en.pfx')],
                       cwd=REEL, capture_output=True, text=True)
    print('   verif_studio (écrans de A et B, App.Formulas de A) :', v.stdout.strip().splitlines()[-1])
    autres = sum(v2 for (rg, _), v2 in nb.items() if rg != 'P05b')
    print(f'   bilan croisé : {autres} constat nouveau sur les écrans de B hors P05b ; constats bloquants restants : ceux de A listés « hors B »')
    return autres == 0 and v.returncode == 0


# même motif que inc_b.RAIL_AVANT / RAIL_APRES (PATCH §2), recopié pour ne pas importer le générateur hors de sa copie
RAIL = (', !ThisItem.Site, Set(gMsg, ThisItem.Titre & ',
        ', ThisItem.Cle = "incendie" && ThisItem.Pret, Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); '
        'Navigate(Scr_IncAccueil, ScreenTransition.None), !ThisItem.Site, Set(gMsg, ThisItem.Titre & ')
# Scr_Pole et Scr_Site (relecture INC-1, constat 6) : branche AVANT « ThisItem.Cle = gNav.Metier, false » (inc_b.METIER_AVANT / METIER_APRES)
RAIL_METIER = (', ThisItem.Cle = gNav.Metier, false' + RAIL[0],
               ', ThisItem.Cle = "incendie" && ThisItem.Pret, Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); '
               'Navigate(Scr_IncAccueil, ScreenTransition.None), ThisItem.Cle = gNav.Metier, false' + RAIL[0])


if __name__ == '__main__':
    ok1 = etape1()
    ok2, vrais = etape2()
    ok3 = etape3()
    etape4()
    ok5 = etape5()
    print('Résultat :', 'OK' if ok1 and ok2 and ok3 and ok5 and not vrais else 'à revoir (voir ci-dessus)')
