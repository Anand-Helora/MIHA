"""MIHA, T15, essai de la fusion F (t15.py : base B, frise A).

Régénère en mémoire (miha_t13 -> optim.py T14 -> types IfError de miha_t14 -> t15 -> bloc |- de miha_t14), puis vérifie :
  1. YAML valide (yaml.safe_load) sur chaque écran ;
  2. fxcheck « ok » et conversion française (to_fr) sur toutes les formules nouvelles ou modifiées ;
  3. aucune formule nouvelle ou modifiée sur une seule ligne YAML ne contient « : » (avant le passage en bloc de miha_t14) ;
  4. tous les IfError des formules modifiées ou nouvelles (lecture d'étage comprise) : la branche d'erreur rend le même type que la branche normale (dernière instruction de chaque branche) ;
  5. Concurrent : ni UpdateContext, ni variable / collection affectée dans deux branches ;
  6. mêmes contrôles hors zone (noms, ordre, types, propriétés) ; propriétés changées limitées à une liste fermée ;
     nouveaux contrôles dans la zone x 1000-1340, y 372-744 ; écrans non visés identiques ;
  7. galerie d'historique sans calcul par ligne ; mode Services : formules d'origine ; invalidations présentes ;
  8. t15 est indépendant de l'ordre avec la correction IfError de miha_t14 ;
  9. rien de la table C : eta_galNiv, eta_ddBloc, grille de Scr_Coupe et appels BlocsDe inchangés ;
 10. historique_001.json (table A) : les 14 lignes de CHJ/A/N00/001 passent les filtres et se préparent sans champ vide.
Usage : python3 rounds/T15/B/essai_b.py
"""
import contextlib, io, os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
import optim as O  # noqa: E402
import importlib.util as _iu  # noqa: E402
_sp = _iu.spec_from_file_location('essai_t14', '/home/claude/norah/rounds/T14/F/essai.py')
E14 = _iu.module_from_spec(_sp); _sp.loader.exec_module(E14)  # controles, args_haut, verifie_concurrent de T14
from fxcheck import check  # noqa: E402
from fx_fr import to_fr  # noqa: E402
import t15 as T  # noqa: E402

ERR = {'colInfl': 'gInflCle', 'colElem': 'gElemCle', 'colJournal': 'gJourCle', 'colHelDet': 'gHelCle'}


def types_iferror(nom, y):          # copie exacte de tools/miha_t14.py
    for col, cle in ERR.items():
        a, b = f', Clear({col}))', f', Clear({col}); Set({cle}, ""))'
        n = y.count(a)
        assert nom != 'Scr_Local' or n == 3, (nom, col, n)
        y = y.replace(a, b)
    return y


def bloc(y):                        # copie exacte de tools/miha_t14.py
    out = []
    for l in y.split('\n'):
        m = re.match(r'^(\s+)([A-Za-z]+): (=.*)$', l)
        if m and (': ' in m.group(3) or ' #' in m.group(3)):
            out += [f'{m.group(1)}{m.group(2)}: |-', f'{m.group(1)}  {m.group(3)}']
        else:
            out.append(l)
    return '\n'.join(out)


MODIFIABLES = {('Scr_Etage', 'Scr_Etage', 'OnVisible'), ('Scr_Etage', 'eta_btnVoir', 'OnSelect'), ('Scr_Etage', 'eta_btnCharger', 'OnSelect'),
               ('Scr_Etage', 'eta_galServices', 'Items'), ('Scr_Coupe', 'cou_btnAcces', 'OnSelect'),
               ('Scr_Relire', 'Scr_Relire', 'OnVisible'), ('Scr_Utilisation', 'Scr_Utilisation', 'OnVisible'),
               ('Scr_Influences', 'inf_lblRejouer', 'OnSelect'), ('Scr_Local', 'loc_lblRejouer', 'OnSelect'),
               ('Scr_Etage', 'eta_lblServEff', 'Text'), ('Scr_Etage', 'eta_lblServEff', 'X'), ('Scr_Etage', 'eta_lblServEff', 'Width')}
AJOUTEES = {('Scr_Etage', 'eta_lblServT', 'Visible'), ('Scr_Etage', 'eta_lblServS', 'Visible'), ('Scr_Etage', 'eta_galServices', 'Visible')}
PAR_LIGNE = re.compile(r'\b(LookUp|Filter|CountIf|CountRows|Sum|Distinct|Sort|SortByColumns|ForAll|AddColumns|First|Last|Split|LargeurTexte|Text)\(')


def derniere(branche):
    """Type grossier de la dernière instruction d'une branche."""
    parts, prof, cur, q = [], 0, '', None
    for c in branche:
        if q:
            cur += c; q = None if c == q else q; continue
        if c in '"\'':
            q = c
        elif c in '([{':
            prof += 1
        elif c in ')]}':
            prof -= 1
        elif c == ';' and prof == 0:
            parts.append(cur); cur = ''; continue
        cur += c
    s = (cur if cur.strip() else parts[-1]).strip()
    if re.match(r'^(Set|Navigate|Select|Reset|true|false)\b', s):
        return 'booléen'
    if re.match(r'^(Clear|ClearCollect|Collect|RemoveIf|UpdateIf|Patch)\(', s):
        return 'table'
    if s.startswith('"'):
        return 'texte'
    return 'autre:' + s[:30]


def iferrors(fx):
    return [fx[m.start():] for m in re.finditer(r'\bIfError\(', fx)]


def historique_json():
    """Simule la préparation de colHistEtage sur les données de la table A (déjà écrites dans SharePoint)."""
    import json
    d = json.load(open('/home/claude/norah/rounds/T15/A/historique_001.json', encoding='utf-8'))
    k = 'CHJ/A/N00/'
    j = [r for r in d if r['liste'] == 'journal' and r['Title'].startswith(k)]
    h = [r for r in d if r['liste'] == 'heloise' and r['Room_Number'].startswith(k) and not r['ID_Request'].startswith('M')]
    lignes = []
    for r in j:
        lignes.append((r['cree'], r['Champ'], r['Avant'] or 'vide', r['Apres'] or 'vide', r['Motif'] or r['Origine']))
    for r in h:
        dn, ds = r['Room_Name'] != r['Room_Projete'], r['Service_Name'] != r['Service_Projeté']
        champ = 'Nom et service' if dn and ds else 'Service' if ds else 'Nom du local'
        av = f"{r['Room_Name']} · {r['Service_Name']}" if dn and ds else r['Service_Name'] if ds else r['Room_Name']
        ap = f"{r['Room_Projete']} · {r['Service_Projeté']}" if dn and ds else r['Service_Projeté'] if ds else r['Room_Projete']
        lignes.append((r['cree'], champ, av, ap, 'Demande Heloise ' + r['ID_Request'] + ' (V2)'))
    lignes.sort(reverse=True)
    out = []
    if (len(j), len(h), len(lignes)) != (12, 2, 14):
        out.append(f'historique fictif : {len(j)} journal + {len(h)} Heloise (12 + 2 attendus)')
    if any(not x for l in lignes for x in l):
        out.append('historique fictif : champ vide après préparation')
    print(f'historique_001.json : {len(lignes)} lignes préparées, la plus récente {lignes[0][0][:10]} ({lignes[0][1]} : {lignes[0][2]} → {lignes[0][3]})')
    return out


def main():
    err = []
    with contextlib.redirect_stdout(io.StringIO()):
        ecr = M.ecrans()
    zone_vue = 0
    for nom, y_src in ecr:
        y0 = types_iferror(nom, O.ecran(nom, y_src))
        y1 = T.ecran(nom, y0)
        if types_iferror(nom, T.ecran(nom, O.ecran(nom, y_src))) != y1:
            err.append(f'{nom} : dépend de l\'ordre avec la correction IfError')
        if nom not in T.TRAITE:
            if y1 != y0:
                err.append(f'{nom} : écran non visé modifié')
            continue
        # 3. lignes simples avec « : » (sur la sortie de t15_b, avant bloc)
        for ln in y1.split('\n'):
            m = re.match(r'^\s+([A-Za-z]+): =(.*)$', ln)
            if m and ':' in m.group(2) and ln not in y0:
                err.append(f'{nom} : formule nouvelle sur une ligne avec « : » {ln.strip()[:60]}')
        y2 = bloc(y1)
        try:
            yaml.safe_load(y2)                                                      # 1
        except Exception as e:
            err.append(f'{nom} : YAML invalide {e}'); continue
        c0, p0 = E14.controles(y0); c1, p1 = E14.controles(y2)
        anciens = [(n, t) for n, t, _ in c0]
        nouveaux = [(n, t) for n, t, _ in c1 if (n, t) not in anciens]
        if [(n, t) for n, t, _ in c1 if (n, t) in anciens] != anciens:               # 6
            err.append(f'{nom} : contrôles existants changés ou déplacés')
        noms_nv = {n for n, _ in nouveaux}
        for k in set(p0) | set(p1):
            cle = (nom,) + k
            if k[0] in noms_nv:
                continue
            if k not in p1:
                err.append(f'{nom}.{k} : propriété retirée')
            elif k not in p0 and cle not in AJOUTEES:
                err.append(f'{nom}.{k} : propriété ajoutée hors liste')
            elif k in p0 and p0[k] != p1[k] and cle not in MODIFIABLES:
                err.append(f'{nom}.{k} : propriété changée hors liste')
        for k, fx in p1.items():
            if p0.get(k) == fx:
                continue
            if check(fx) != 'ok':                                                   # 2
                err.append(f'{nom}.{k} : fxcheck {check(fx)}')
            try:
                to_fr(fx)
            except Exception as e:
                err.append(f'{nom}.{k} : to_fr {e}')
            for s in iferrors(fx):                                                  # 4
                br = E14.args_haut(s, len('IfError'))
                ty = [derniere(b) for b in br[:2]]
                if len(br) < 2 or ty[0] != ty[1]:
                    err.append(f'{nom}.{k} : IfError de types différents {ty} {s[:70]}')
            err += [f'{nom}.{k} : {p}' for p in E14.verifie_concurrent(fx)]          # 5
        # 6. nouveaux contrôles de premier niveau dans la zone
        for n, t, gal in c1:
            if n in noms_nv and gal is None:
                zone_vue += 1
                x, yy, w, h = (int(p1[(n, q)]) for q in ('X', 'Y', 'Width', 'Height'))
                if not (1000 <= x and x + w <= 1340 and 372 <= yy and yy + h <= 744):
                    err.append(f'{nom}.{n} hors zone ({x}, {yy}, {w}, {h})')
            if n in noms_nv and gal is not None:                                    # 7. rien par ligne
                for (c, q), fx in p1.items():
                    if c == n and q != 'OnSelect' and PAR_LIGNE.search(fx):
                        err.append(f'{nom}.{n}.{q} : calcul par ligne')
        if nom == 'Scr_Etage':
            doit = lambda c, m: c or err.append(m)  # noqa: E731
            doit(p1[('eta_galServices', 'Items')] == f'If(gEtageMode = "services", {p0[("eta_galServices", "Items")]})', 'Services : Items changé')
            doit(p1[('eta_galHist', 'Items')] == 'colHistEtage', 'Historique : Items doit être la collection préparée')
            doit(p1[('eta_btnHist', 'OnSelect')].endswith('Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, ScreenTransition.None))'),
                 'clic : pas la mécanique de eta_galLocaux')
            for q in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect')):
                fx = p1[q]
                doit(fx.count('Concurrent(') == 2 and fx.count("StartsWith(Title, gEtageVu)), ID, SortOrder.Descending)); Set(gHistE1") == 1 and fx.count("StartsWith(Title, gCleEtage)), ID, SortOrder.Descending)); Set(gHistE1") == 1, f'{q} : lecture parallèle absente')
                doit(fx.count('ClearCollect(colHistEtage, SortByColumns(colHistTmp, "Tri", SortOrder.Descending))') == 1, f'{q} : préparation')
                doit('DateDiff(gHistQuand, Now(), TimeUnit.Minutes) < 10' in fx, f'{q} : cache 10 min absent')
            # D3 : lien de filtre visible dans les deux modes, valeurs d'origine en mode Services
            doit(p1[('eta_lblServEff', 'Visible')] == p0[('eta_lblServEff', 'Visible')], 'D3 : Visible de Tout afficher changé')
            for q, loc in (('Text', '"Retirer le filtre"'), ('X', '1210'), ('Width', '120')):
                doit(p1[('eta_lblServEff', q)] == f'If(gEtageMode = "services", {p0[("eta_lblServEff", q)]}, {loc})', f'D3 : eta_lblServEff.{q}')
            # D1 : motif sur 2 lignes, ligne de 78 px
            doit(p1[('eta_galHist', 'TemplateSize')] == '78' and p1[('eta_btnHist', 'Height')] == '78'
                 and (p1[('eta_lblHistMotif', 'Wrap')], p1[('eta_lblHistMotif', 'X')], p1[('eta_lblHistMotif', 'Width')], p1[('eta_lblHistMotif', 'Height')])
                 == ('true', '32', '290', '34'), 'D1 : motif sur une ligne')
            # D2 : Avant cède la place à Après
            doit('AvantW: Min(LargeurTexte(a, 10, false) + 4, 120, Max(60, 224 - LargeurTexte(b, 10, true)))' in p1[('Scr_Etage', 'OnVisible')], 'D2 : AvantW')
            # D4 : fil arrêté à la dernière ligne, colonne Fin préparée
            doit(p1[('eta_rectHistFil', 'Height')] == 'If(ThisItem.Fin, 13, 78)' and all(
                p1[q].count('Fin: false') == 2 and p1[q].count('Patch(colHistEtage, Last(colHistEtage), {Fin: true})') == 1
                for q in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect'))), 'D4 : Fin')
            doit(p1[('eta_btnHist', 'DisplayMode')] == 'If(IsBlank(ThisItem.ID), DisplayMode.Disabled, DisplayMode.Edit)', 'garde ID absente')
            for q in (('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect')):
                doit(p1[q].count('Set(gEtageOk, true), Set(gMsg') == 1 and p1[q].count('Set(gEtageOk, false))') == 1
                     and 'Clear(colTmp), Set(gMsg' not in p1[q], f'{q} : IfError de la lecture d\'étage non corrigé')
            doit(p1[('eta_btnCharger', 'OnSelect')].startswith('Set(gCharge, "Lecture des locaux de l\'étage…"); Set(gHistCle, "")'),
                 'Actualiser : invalidation absente')
    # invalidations
    Y = {nom: T.ecran(nom, types_iferror(nom, O.ecran(nom, y))) for nom, y in ecr if nom in T.TRAITE}
    for nom in ('Scr_Relire', 'Scr_Utilisation', 'Scr_Influences', 'Scr_Local'):
        if Y[nom].count('Set(gHistCle, "")') != 1:
            err.append(f'{nom} : invalidation de l\'historique absente')
    if 'Set(gEtageMode, ThisItem.k); Navigate(Scr_Etage' not in Y['Scr_Coupe']:
        err.append('Coupe : bascule absente')
    # 9. table C : BlocsDe, liste des étages, grille de la coupe
    for nom, y in ecr:
        a, b = types_iferror(nom, O.ecran(nom, y)), Y.get(nom)
        if b is None:
            continue
        if sorted(re.findall(r'BlocsDe\([^)]*\)', a)) != sorted(re.findall(r'BlocsDe\([^)]*\)', b)):
            err.append(f'{nom} : BlocsDe touché')
        _, pa = E14.controles(a); _, pb = E14.controles(bloc(b))
        for (c, q), v in pa.items():
            if (c.startswith('eta_galNiv') or c.startswith('eta_ddBloc') or c.startswith('eta_lblNiv') or c.startswith('eta_btnNiv')
                    or (nom == 'Scr_Coupe' and c != 'cou_btnAcces')) and pb.get((c, q)) != v:
                err.append(f'{nom}.{c}.{q} : zone de la table C touchée')
    err += historique_json()
    if zone_vue != 4:
        err.append(f'{zone_vue} contrôles de premier niveau ajoutés (4 attendus)')
    print('écrans traités :', ', '.join(T.TRAITE), f'· contrôles ajoutés dans la zone : {zone_vue} (+ 6 par ligne)')
    print('Résultat :', 'OK' if not err else f'{len(err)} problème(s)')
    for e in err[:30]:
        print('  ', e)
    return 0 if not err else 1


if __name__ == '__main__':
    sys.exit(main())
