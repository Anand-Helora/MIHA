"""MIHA, T15, table A : essai de t15_a.py (historique de l'étage).

Régénère en mémoire (miha_t13 -> optim.py T14 -> t15_a -> correction IfError de miha_t14 -> bloc |-), puis vérifie :
  1. YAML valide (yaml.safe_load) sur tous les écrans ; aucune formule sur une ligne simple avec « : » ou « # » ;
  2. fxcheck « ok » sur toutes les formules, conversion française sans erreur pour les formules changées ;
  3. IfError : chaque branche d'erreur rend le même type que la branche normale (booléen / table / enregistrement) ;
  4. Concurrent : pas d'UpdateContext, aucune variable ou collection affectée dans deux branches ;
  5. points propres à T15 : trois lectures parallèles sur Scr_Etage, mode par défaut Locaux, services inchangés en mode
     Services, invalidations, aucune LookUp / Filter dans les lignes de la frise, historique fictif cohérent.
Écrit les écrans changés dans rounds/T15/A/yaml/ (pour relecture). Usage : python3 rounds/T15/A/essai_a.py
"""
import io, os, re, sys, json, contextlib
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/norah/tools')
sys.path.insert(0, '/home/claude/norah/rounds/T14/F')
sys.path.insert(0, ICI)
import yaml
with contextlib.redirect_stdout(io.StringIO()):
    import miha_t13 as M
import optim as O
import essai as E14            # outils de l'essai T14 (controles, args_haut, verifie_concurrent)
import a_t13 as A
from fxcheck import check
from fx_fr import to_fr
import t15_a as T

SECU = {'Protection incendie', 'Protection électrique', 'Amiante', 'Produits dangereux', 'RX', "Contrôle d'accès", 'Intrusion'}
ERR = {'colInfl': 'gInflCle', 'colElem': 'gElemCle', 'colJournal': 'gJourCle', 'colHelDet': 'gHelCle'}


def types_iferror(y):          # copie de miha_t14 (fonction interne à son __main__)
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


# ---------------------------------------------------------------- type rendu par une expression (dernier maillon d'une chaîne « ; »)
def maillons(src):
    """Découpe au « ; » de premier niveau (hors chaînes, identifiants entre apostrophes)."""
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
        if c in '([{':
            prof += 1
        elif c in ')]}':
            prof -= 1
        elif c == ';' and prof == 0:
            out.append(''.join(cur).strip()); cur = []; i += 1; continue
        cur.append(c); i += 1
    out.append(''.join(cur).strip())
    return out


BOOL = ('Set(', 'UpdateContext(', 'Navigate(', 'Select(', 'Notify(', 'Launch(', 'Back(', 'Reset(', 'Refresh(')
TABLE = ('Clear(', 'ClearCollect(', 'Collect(', 'RemoveIf(', 'UpdateIf(', 'Remove(')


def genre(expr):
    e = maillons(expr)[-1].strip()
    if e in ('true', 'false') or e.startswith(BOOL):
        return 'booléen'
    if e.startswith(TABLE):
        return 'table'
    if e.startswith('Blank()') or e == '':
        return 'vide'
    if e.startswith('Patch('):
        return 'enregistrement'
    return None


def verifie_iferror(fx):
    pb = []
    for m in re.finditer(r'\bIfError\(', fx):
        a = E14.args_haut(fx, m.end() - 1)
        g = [genre(x) for x in a]
        ref = g[0]
        for k in range(1, len(a), 2):
            if ref and g[k] and 'vide' not in (ref, g[k]) and g[k] != ref:
                pb.append(f'IfError : branche normale {ref}, branche d\'erreur {g[k]} : {a[k][:70]}')
    return pb


def lignes_simples(y):
    pb = []
    for l in y.split('\n'):
        m = re.match(r'^\s+[A-Za-z]+: (=.*)$', l)
        if m and (': ' in m.group(1) or ' #' in m.group(1)):
            pb.append(l.strip()[:80])
    return pb


def main():
    err = []

    def doit(c, msg):
        if not c:
            err.append(msg)

    with contextlib.redirect_stdout(io.StringIO()):
        en = M.formulas(); ecr = M.ecrans()
    T.formules(O.formules(en))
    Y = {}
    os.makedirs(f'{ICI}/yaml', exist_ok=True)
    for nom, y0 in ecr:
        y14 = bloc(types_iferror(O.ecran(nom, y0)))
        y15 = T.ecran(nom, O.ecran(nom, y0))
        y15 = bloc(types_iferror(y15))
        Y[nom] = (y14, y15)
        try:
            yaml.safe_load(y15)
        except Exception as e:
            err.append(f'{nom} : YAML invalide {e}')
        err += [f'{nom} : ligne simple avec « : » {l}' for l in lignes_simples(y15)]
        _, p14 = E14.controles(y14)
        c15, p15 = E14.controles(y15)
        for k, fx in p15.items():
            r = check(fx)
            if r != 'ok':
                err.append(f'{nom}.{k} : {r}')
            if p14.get(k) != fx:
                try:
                    to_fr(fx)
                except Exception as e:
                    err.append(f'{nom}.{k} : to_fr {e}')
                err += [f'{nom}.{k[0]}.{k[1]} : {p}' for p in verifie_iferror(fx)]
            err += [f'{nom}.{k[0]}.{k[1]} : {p}' for p in E14.verifie_concurrent(fx)]
        for x in A._formules(y15):
            if check(x) != 'ok':
                err.append(f'{nom} : fxcheck {x[:60]}')
        if y15 != y14:
            open(f'{ICI}/yaml/{nom}.yaml', 'w').write(y15)
            chg = sorted(k for k in set(p14) | set(p15) if p14.get(k) != p15.get(k))
            print(f'{nom:16} {len(chg):>3} propriétés changées ou ajoutées, {y15.count("Control:") - y14.count("Control:")} contrôles ajoutés')

    # ---------------------------------------------------------------- T15
    e14, e15 = Y['Scr_Etage']
    c, p = E14.controles(e15)
    noms = [n for n, _, _ in c]
    ov = p[('Scr_Etage', 'OnVisible')]
    for cle, fx in (('OnVisible', ov), ('eta_btnVoir', p[('eta_btnVoir', 'OnSelect')]), ('eta_btnCharger', p[('eta_btnCharger', 'OnSelect')])):
        doit(fx.count('Concurrent(') == 1 and fx.count("Filter('MIHA - Journal des locaux', StartsWith(Title, ") == 1
             and fx.count("Filter('Heloise - Room Change Request Details', StartsWith(Room_Number, ") == 1, f'{cle} : lecture parallèle absente')
        conc = fx[fx.index('Concurrent('):]
        br = E14.args_haut(conc, len('Concurrent'))
        doit(len(br) == 3 and "Filter('HEL-ISE'" in br[0], f'{cle} : la lecture d\'étage doit être la 1re branche du Concurrent')
        doit(fx.index('Set(gHistLire,') < fx.index('Concurrent(') < fx.index('ClearCollect(colHistEtage'), f'{cle} : ordre décision / lecture / préparation')
        doit('gEtageVue <> "services" && (gHistCle <> ' in fx, f'{cle} : historique lu hors mode Locaux ou sans cache')
    doit('Set(gHistCle, ""); Set(gHistLire,' in p[('eta_btnCharger', 'OnSelect')], 'Actualiser : historique non forcé')
    # services : en mode Services rien ne change (même formule dans la branche « services »)
    doit(p[('eta_galServices', 'Visible')] == '=gEtageVue = "services"'.lstrip('='), 'services : Visible absent')
    _, p14 = E14.controles(e14)
    doit(p[('eta_galServices', 'Items')] == p14[('eta_galServices', 'Items')], 'services : Items changé')
    doit(p[('eta_lblServS', 'Text')].startswith('If(gEtageVue = "services", ' + p14[('eta_lblServS', 'Text')] + ', '), 'services : sous-titre changé')
    doit(p[('eta_lblServEff', 'Visible')] == p14[('eta_lblServEff', 'Visible')], '« Tout afficher » changé')
    doit('If(gEtageVue = "services", "Services de l\'étage", "Historique de l\'étage")' == p[('eta_lblServT', 'Text')], 'titre de zone')
    # frise : contrôles présents, galerie sur colHistEtage, aucun parcours de collection par ligne
    for n in ('eta_galHist', 'eta_lblHistNum', 'eta_lblHistQuoi', 'eta_lblHistDate', 'eta_lblHistAvant', 'eta_lblHistApres', 'eta_lblHistMotif',
              'eta_btnHist', 'eta_lblHistVide'):
        doit(n in noms, f'{n} absent')
    doit(noms.index('eta_galHist') == noms.index('eta_btnServ') + 1, 'frise mal placée (après la galerie des services)')
    doit(p[('eta_galHist', 'Items')] == 'colHistEtage', 'frise : Items')
    gal = {n: g for n, _, g in c}
    for (ctl, prop), fx in p.items():
        if gal.get(ctl) == 'eta_galHist':
            doit(not re.search(r'\b(LookUp|Filter|CountIf|CountRows|Sum|Distinct|ForAll)\(', fx), f'{ctl}.{prop} : parcours par ligne')
    doit(p[('eta_btnHist', 'OnSelect')] == 'Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, ScreenTransition.None)',
         'clic : n\'ouvre pas la fiche comme la liste')
    doit('Aucun changement enregistré pour cet étage' in p[('eta_lblHistVide', 'Text')], 'message vide')
    doit(len(set(noms)) == len(noms), 'Scr_Etage : nom de contrôle en double')
    # reste de l'écran inchangé
    c14, _ = E14.controles(e14)
    autres = {k for k in set(p) | set(p14) if not k[0].startswith(('eta_galHist', 'eta_lblHist', 'eta_btnHist', 'eta_rectHist', 'eta_imgHist'))
              and gal.get(k[0]) != 'eta_galHist'}
    chg = sorted(k for k in autres if p.get(k) != p14.get(k))
    doit(chg == sorted([('Scr_Etage', 'OnVisible'), ('eta_btnVoir', 'OnSelect'), ('eta_btnCharger', 'OnSelect'), ('eta_lblServT', 'Text'),
                        ('eta_lblServS', 'Text'), ('eta_galServices', 'Visible')]), f'Scr_Etage : changements hors zone {chg}')
    # coupe, invalidations
    _, pc = E14.controles(Y['Scr_Coupe'][1])
    doit('If(ThisItem.pret, Set(gEtageVue, ThisItem.k); Navigate(Scr_Etage' in pc[('cou_btnAcces', 'OnSelect')], 'coupe : bascule absente')
    doit('k: "locaux"' in pc[('cou_galAcces', 'Items')] and 'k: "services"' in pc[('cou_galAcces', 'Items')], 'coupe : tuiles')
    for nom in ('Scr_Relire', 'Scr_Utilisation', 'Scr_Local', 'Scr_Influences'):
        doit(Y[nom][1].count('Set(gHistCle, "")') == 1, f'{nom} : invalidation de l\'historique absente')
    for nom in ('Scr_Garde', 'Scr_Pole', 'Scr_Site', 'Scr_Elements', 'Scr_Bordereau', 'Scr_FicheInfl'):
        doit(Y[nom][0] == Y[nom][1], f'{nom} : changé')

    # ---------------------------------------------------------------- historique fictif
    H = json.load(open(f'{ICI}/historique_001.json'))
    lig = [h for h in H if h['liste'] in ('journal', 'heloise')]
    doit(10 <= len(lig) <= 14, f'historique : {len(lig)} lignes')
    doit(all('2023-03-01' <= h['cree'] < '2026-12-01' for h in H), 'historique : hors période')
    doit([h['cree'] for h in H] == sorted(h['cree'] for h in H), 'historique : pas dans l\'ordre')
    motifs = ["Correction d'une erreur", "Relevé sur place", "Mise à jour d'après plan", "Fin de travaux", "Analyse des influences (RGIE)", "Autre"]
    libs = {lib for _, _, _, ch in A.RUBRIQUES for _, lib, *_ in ch}
    actuel = {'Nom du local': 'test', 'Service': 'test', 'Type de local': 'Couloir', 'Type de sol': 'Bois', 'Personnes': '3', 'Lits': '0',
              'Fauteuils': '0', 'Surface': '87,1', 'Périmètre': '37,6', 'Hauteur sous plafond': '2,7', 'Protection incendie': '30 min',
              'Protection électrique': 'G0', 'Amiante': 'Oui', 'Produits dangereux': 'Oui', 'RX': 'Oui', "Contrôle d'accès": 'Non',
              'Intrusion': 'Non', 'Climatisé': 'Non', 'Extraction': 'Oui', "Groupe d'extraction": '07.1', 'Pulsion': 'Oui', 'Groupe de pulsion': '07.3'}
    etat = {}
    for h in H:
        if h['liste'] == 'journal':
            doit(h['Title'] == 'CHJ/A/N00/001' and h['Site'] == 'CHJ', 'journal : local')
            doit(any(h['Motif'].startswith(m) for m in motifs), f'motif hors liste : {h["Motif"][:40]}')
            doit(' : ' in h['Motif'] or h['Champ'] not in SECU, f'{h["Champ"]} : précision obligatoire (sécurité)')
            if h['Origine'] == 'Influences externes':
                doit(re.fullmatch(r'Influence [A-C][A-N]', h['Champ']) and h['Lot'].endswith('-I171'), f'influence : {h["Champ"]}')
                doit(h['Apres'].split(' · ')[0][-1] == '1', f'{h["Champ"]} : ne finit pas à la valeur normale')
            else:
                doit(h['Champ'] in libs, f'Champ hors fiche : {h["Champ"]}')
                doit(re.fullmatch(r'\d{8}-\d{6}-171', h['Lot']) and h['Lot'][:8] == h['cree'][:10].replace('-', ''), f'Lot : {h["Lot"]}')
                doit(etat.get(h['Champ'], h['Avant']) == h['Avant'], f'{h["Champ"]} : chaîne rompue')
                etat[h['Champ']] = h['Apres']
        elif h['liste'] == 'heloise':
            doit(re.fullmatch(r'0\d{3}', h['ID_Request']) and not h['ID_Request'].startswith('M'), 'Heloise : numéro')
            doit(any(d['liste'] == 'heloise_demande' and d['Title'] == h['ID_Request'] for d in H), 'Heloise : demande absente')
            for ch, av, ap in (('Nom du local', 'Room_Name', 'Room_Projete'), ('Service', 'Service_Name', 'Service_Projeté')):
                doit(etat.get(ch, h[av]) == h[av], f'{ch} : chaîne rompue (Heloise)')
                etat[ch] = h[ap]
    for ch, v in etat.items():
        doit(actuel.get(ch) == v, f'{ch} : finit à {v!r} au lieu de {actuel.get(ch)!r}')
    print(f'historique fictif : {len(lig)} lignes, {len(etat)} champs suivis, {sum(1 for h in H if h["liste"] == "heloise_demande")} demandes Heloise')

    print('\nRésultat :', 'OK' if not err else f'{len(err)} problème(s)')
    for e in err[:30]:
        print('  ', e)
    return 0 if not err else 1


if __name__ == '__main__':
    sys.exit(main())
