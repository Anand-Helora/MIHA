# Proposition 7 de la maquette Sécurité incendie : hydrants (dévidoirs muraux et hydrants extérieurs), consultation et modification.
# Demande d'Anand du 14/12/2026 à 10 h 04 (« on fait les hydrants ») ; réponses du 14/12/2026 : refaire la liste, dévidoirs muraux et hydrants
# extérieurs, droits comme les extincteurs, maquette d'abord.
# Données réelles : rounds/HYD/DONNEES_RELEVE.md (HEL-Hydrants, 2 fiches d'essai ; locaux de CHJ/D/N01 lus dans HEL-ISE le 14/12/2026).
# Reprend gen_inc6 (mêmes jetons, icônes, tailles, formulaire). Les saisies montrées sont des exemples, nommés comme tels.
import json, os
import gen_inc6 as m6
from base import P, D, ecrire

m5, h, g = m6.m5, m6.h, m6.g
S, C = g.S, g.C
sym, ico, gris, K = m6.sym, m6.ico, m6.gris, m6.K
bande6, message, lien_retour, h3, bas, colonne = m6.bande6, m6.message, m6.lien_retour, m6.h3, m6.bas, m6.colonne
etiquette, champ, boutons, ligne_chg, a_relire, ligne_val, tableau_avant_apres = (m6.etiquette, m6.champ, m6.boutons, m6.ligne_chg, m6.a_relire,
                                                                                  m6.ligne_val, m6.tableau_avant_apres)
X1, X2, CW, Y0, RH = m6.X1, m6.X2, m6.CW, m6.Y0, m6.RH
DESIGNE = m6.DESIGNE

LU = '14/12/2026 à 12 h 35'                     # relevé REST de HEL-Hydrants et de CHJ/D/N01
R = os.path.join(D, '..', '..', 'rounds', 'HYD')
LOC = json.load(open(os.path.join(R, 'chj_D_N01_locaux.json'), encoding='utf-8'))
assert len(LOC) == 41 and dict(LOC)['003'] == 'couloir' and dict(LOC)['014'] == 'Couloir Maintenance'
NOMS = dict(LOC)

# les deux fiches de HEL-Hydrants, telles que relevées, puis telles que la reprise les écrirait (statut hors liste : vide, gardé au commentaire)
HYD = {
    'HYD01': dict(titre='CHJ/D/01/03/HYD01', local='003', statut_brut='HSH', statut=None, test='Nok', controle='04/11/2026', controle_brut='04-11-26',
                  test_date=None, test_date_brut=None, commentaire='T’es Juan', cree='04/11/2026', modifie='09/12/2026'),
    'HYD02': dict(titre='CHJ/D/01/14/HYD02', local='014', statut_brut='OK', statut='Ok', test='Ok', controle='04/11/2026', controle_brut='04-11-26',
                  test_date=None, test_date_brut='04-11-20', commentaire=None, cree='04/11/2026', modifie='04/11/2026'),
}
COUCHE = ('Hydrants', 'P7_Coupe.dc.html')
BANDE_HYD = f'Hydrants : 2 fiches lues le {LU}'

def nature(r):
    """Règle proposée : X si le statut ou le test HP est Nok ; ? si disparu ; V si statut Ok et test HP non Nok ; sinon « à reprendre »."""
    if r['statut'] == 'Disparu': return '?'
    if r['statut'] == 'Nok' or r['test'] == 'Nok': return 'X'
    if r['statut'] == 'Ok': return 'V'
    return None
assert nature(HYD['HYD01']) == 'X' and nature(HYD['HYD02']) == 'V'

def badge_hyd(r):
    n = nature(r)
    if n == 'X':
        motifs = [m for m, c in [('statut Nok', r['statut'] == 'Nok'), ('test HP Nok', r['test'] == 'Nok')] if c]
        return m5.badge('nok', ', '.join(motifs))
    if n == 'V': return m5.badge('ok', 'Ok')
    if n == '?': return m5.badge('dis', 'disparu')
    return gris('à reprendre')

def resume_local(r):
    n = nature(r)
    t = {'X': '1 en défaut', 'V': '1', '?': '1'}[n]
    return f'<span style="display: inline-flex; align-items: center; gap: 5px">{m5.mini(n)}{t}</span>'

# ------------------------------------------------------------------ 1. accueil : tuile Hydrants ouverte
def p_accueil():
    out = m5.p_accueil()
    g.K = S
    ancienne = g.tuile_couche(2, 'hydrant', ['HEL-Hydrants : 2 fiches d\'essai', 'Dévidoirs et lances : emplacement et type à ajouter à HEL-Hydrants (proposé)'],
                              'Rien à consulter pour l\'instant', None, 'aucune donnée réelle')
    m = lambda n, v, t: f'<span style="display: inline-flex; align-items: center; gap: 5px; white-space: nowrap">{m5.mini(n)}{v} {t}</span>'
    lsym = f'<span style="display: flex; flex-wrap: wrap; gap: 6px 12px">{m("X", 1, "en défaut")}{m("V", 1, "Ok")}<span>toutes deux d&#39;essai</span></span>'
    nouvelle = g.tuile_couche(2, 'hydrant', ['2 fiches, à CHJ/D/N01 seulement ; ailleurs, état inconnu', lsym,
                                             'Dévidoirs par étage ; hydrants extérieurs aux abords du site'], 'Choisir un pôle', 'P7_Coupe.dc.html')
    assert out.count(ancienne) == 1, 'tuile hydrants introuvable'
    out = out.replace(ancienne, nouvelle)
    a = 'Sécurité incendie : en lecture seule'
    assert out.count(a) == 1
    out = out.replace(a, 'Sécurité incendie : extincteurs et hydrants modifiables par ce compte')
    out = out.replace('Lecture seule : MIHA consulte, n\'écrit rien', 'Compte désigné : modification et ajout')
    out = out.replace(f'extincteurs {g.LU_COUPE}', f'extincteurs {g.LU_COUPE} · hydrants lus le {LU}')
    return out.replace('<title>Sécurité incendie, accueil</title>', '<title>Sécurité incendie, accueil avec les hydrants</title>')

# ------------------------------------------------------------------ 2. coupe de CHJ, couche dévidoirs
SEL = ('D', 'N01')
def cases7():
    k_ = K(); G = g.G; P_, Rr, T, X0, H0 = G['P'], G['R'], G['T0'], G['X0'], G['H0']
    out = ''
    for i, b in enumerate(g.BLOCS):
        for e in b['Niveaux']:
            rg = g.rang(e); demi = rg != int(rg)
            x = g.CL + X0 + i * P_ + 3; y = g.CT + T + (H0 - int(rg // 1)) * Rr + 1
            w_, h_ = P_ - 6, (Rr // 2 - 2 if demi else Rr - 2)
            lab = f'CHJ/{b["Bloc"]}/{e}'
            if (b['Bloc'], e) != SEL:
                info = f'{lab} ({g.humain(e)}) : état inconnu, aucune fiche de dévidoir'
                out += f'<a href="#" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px"></a>'
                continue
            info = f'{lab} ({g.humain(e)}) : 2 fiches d\'essai, 1 à vérifier : 1 en défaut (test HP Nok) · 1 Ok. Étage choisi'
            st, coul = h.style_case('X')
            st = st.split('; border')[0] + f'; border: 2px solid {k_["Encre"]}'
            out += (f'<a href="P7_Etage.dc.html" aria-label="{info}" title="{info}" style="position: absolute; left: {x}px; top: {y}px; width: {w_}px; height: {h_}px; box-sizing: border-box; {st}; '
                    f'display: flex; align-items: center; justify-content: center; text-decoration: none">{sym("X", coul, 16)}'
                    f'<span style="position: absolute; left: 1px; top: -1px; font-size: 11px; font-weight: 600; line-height: 12px; color: {coul}">*</span></a>')
    return out

def legende7():
    k_ = K(); ech = m5.ech
    e = lambda s, t: f'<span style="display: inline-flex; align-items: center; gap: 7px">{s}{t}</span>'
    st, coul = h.style_case('X'); choisi = st.split('; border')[0] + f'; border: 2px solid {k_["Encre"]}'
    return (f'<div style="position: absolute; left: 72px; top: 672px; width: 990px; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: {k_["Encre2"]}">'
            + e(ech('?'), 'au moins un disparu') + e(ech('X'), 'en défaut : statut ou test HP Nok') + e(ech('V'), 'tout est Ok')
            + e(f'<span style="width: 28px; height: 24px; background: {"#4D6C6E" if k_["sombre"] else "#B7C7C9"}"></span>', 'façade nue : état inconnu, aucune fiche')
            + e(f'<span style="width: 28px; height: 24px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center; {choisi}">{sym("X", coul, 16)}</span>', 'étage choisi')
            + '<span style="width: 100%">* D/N01 : les 2 fiches sont des fiches d\'essai de HEL-Hydrants, comptées et nommées. Les hydrants extérieurs n\'ont pas d\'étage : '
              'ils sont aux abords du site, hors coupe. Coupe schématique, sans échelle.</span></div>')

def filtres7():
    k_ = K()
    return (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 4px; align-items: center">'
            + ico('filtre', k_['Encre2'], 16, k_['Encre2']) + h.chip_s(None, 'Tout', True) + h.chip_s('?', 'Disparus · 0')
            + h.chip_s('X', 'En défaut · 1, d\'essai') + h.chip_s('V', 'Ok · 1, d\'essai') + '</div>')

def pan_coupe7():
    k_ = K()
    def l(n, v, t):
        return (f'<div style="display: flex; align-items: center; gap: 12px; padding: 7px 0; border-top: 1px solid {k_["Trait"]}">{m5.ech(n)}'
                f'<b style="width: 26px; font-size: 18px; font-weight: 600; text-align: right">{v}</b><span style="font-size: 13px; color: {k_["Encre2"]}">{t}</span></div>')
    corps = (f'<div style="font-size: 13px; color: {k_["Encre2"]}">Étage choisi</div>'
             f'<div style="display: flex; align-items: baseline; gap: 8px; margin: 2px 0 10px"><b style="font-size: 24px; font-weight: 600">D/N01</b>'
             f'<span style="font-size: 13px; color: {k_["Encre2"]}">{g.humain("N01")} · 1 à vérifier</span></div>'
             + l('X', 1, 'en défaut : test HP Nok') + l('V', 1, 'Ok')
             + f'<p style="margin: 8px 0 10px; font-size: 13px; line-height: 18px; color: {k_["Encre2"]}">2 fiches d\'essai, dans 2 des 41 locaux de l\'étage.</p>'
             + g.btn('Ouvrir l\'étage', 'P7_Etage.dc.html', True, 'etage', w=242)
             + f'<div style="margin-top: 18px; padding-top: 12px; border-top: 1px solid {k_["Trait"]}; display: flex; align-items: center; gap: 10px">{g.pastille("borne", 32)}'
               f'<div><div style="font-size: 15px; font-weight: 600">Abords de CHJ</div><div style="font-size: 13px; color: {k_["Encre2"]}">hydrants extérieurs : aucune fiche</div></div></div>'
             + f'<div style="margin-top: 10px">{g.btn("Voir les abords", "P7_Abords.dc.html", False, "borne", w=242)}</div>')
    return g.panneau(1074, 140, 276, 578, corps, 'Étage choisi')

def p_coupe():
    g.K = S
    idx, sel, cs = g.IDX, g.SEL, m5.cases
    g.IDX = {k: dict(v, extincteurs=({'total': 2} if k == SEL else None)) for k, v in idx.items()}
    g.SEL, m5.cases = SEL, cases7
    try:
        corps = (g.chrome(g.fil(g.FIL_PO1, ('CHJ', None))) + '\n'
                 + bande6(BANDE_HYD, '2 fiches d\'essai à CHJ/D/N01, rien ailleurs · règle du X proposée : statut ou test HP Nok', DESIGNE, 'hydrant', 'liste')
                 + g.h1('Coupe de CHJ · dévidoirs', '1 à vérifier sur 2 fiches, toutes deux d\'essai · fiches dans 1 bloc sur 23', 'coupe',
                        g.lien('borne', 'Abords : hydrants extérieurs', 'P7_Abords.dc.html'))
                 + filtres7() + m5.coupe() + legende7() + pan_coupe7())
        return g.page('Coupe de CHJ, dévidoirs', corps)
    finally:
        g.IDX, g.SEL, m5.cases = idx, sel, cs

# ------------------------------------------------------------------ 3. étage CHJ/D/N01 et fiche HYD01
COLS7 = [(52, 'local', 'Local'), (260, None, 'Nom, tel qu\'encodé'), (300, 'hydrant', 'Dévidoirs')]
def liste_locaux7(sel='003'):
    k = K(); cols = g.COLS; g.COLS = COLS7
    try:
        rows = ''
        for code, r in HYD.items():
            rows += g.rangee_local(r['local'], NOMS[r['local']], resume_local(r), '', '', '', r['local'] == sel)
        tete = g.entete_cols()
    finally:
        g.COLS = cols
    chips = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center">'
             + ico('filtre', k['Encre2'], 16, k['Encre2']) + g.chip('Avec un dévidoir · 2', True, 'hydrant', k['AccentTexte']) + g.chip('Tous les locaux · 41')
             + g.chip('Avec un dévidoir en défaut · 1', icone='nok', coul=k['Encre']) + '</div>')
    liste = f'<div role="list" aria-label="Locaux de l\'étage avec un dévidoir" style="position: absolute; left: 72px; top: 206px; width: 820px; border-bottom: 1px solid {k["Trait"]}">{rows}</div>'
    note = (f'<p style="position: absolute; left: 84px; top: {206 + 2 * 36 + 12}px; width: 800px; margin: 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">'
            'Les 2 fiches de l\'étage sont des fiches d\'essai, rattachées à un local existant de HEL-ISE. « Tous les locaux » montre les 41 locaux, '
            'pour ajouter un dévidoir trouvé sur place. Degré RF, produits dangereux et RX : mêmes colonnes que l\'étage des extincteurs, non reprises ici.</p>')
    return chips + tete + liste + note

def cles_hyd(r):
    v = lambda x, t='non renseigné': x if x else gris(t)
    statut = (r['statut'] if r['statut'] else gris('non renseigné') + f' <span style="color: {K()["Encre2"]}">· ancien « {r["statut_brut"]} », hors liste</span>')
    return ('<div style="margin-top: 12px">'
            + g.cle('Famille', 'Dévidoir mural', 'hydrant') + g.cle('Statut encodé', statut, {'Ok': 'ok', 'Nok': 'nok'}.get(r['statut']))
            + g.cle('Test HP', r['test'], 'pression') + g.cle('Dernier contrôle', r['controle'] + f' <span style="color: {K()["Encre2"]}">· encodé « {r["controle_brut"]} »</span>', 'date')
            + g.cle('Dernier test HP', v(r['test_date'], 'non renseigné') + (f' <span style="color: {K()["Encre2"]}">· encodé « {r["test_date_brut"]} », à lire</span>' if r['test_date_brut'] else ''), 'date')
            + g.cle('Diamètre', gris('non renseigné'), None) + g.cle('Accès, signalisation', gris('non renseignés'), 'acces')
            + g.cle('Commentaire', f'« {r["commentaire"]} »' if r['commentaire'] else gris('non renseigné'), 'sources') + '</div>')

def pan_fiche_hyd(code='HYD01', msg=None):
    k = K(); r = HYD[code]
    ok = (f'<div role="status" aria-live="polite" style="margin-bottom: 12px; padding: 7px 10px; display: flex; align-items: flex-start; gap: 8px; '
          f'background: {k["Selection"]}; border-left: 3px solid {k["AccentTexte"]}; font-size: 13px; line-height: 18px">{sym("V", k["Encre"], 16)}<span>{msg}</span></div>') if msg else ''
    actions = (g.btn('Modifier la fiche', 'P7_FicheDevidoir.dc.html', True, None, w=150) + '<span style="width: 8px; display: inline-block"></span>'
               + g.btn('Consulter dans SharePoint (hors MIHA)', '#', False, 'lien', w=236))
    return (ok + lien_retour(f'{r["local"]} · {NOMS[r["local"]]} · 1 dévidoir')
            + f'<div style="margin-top: 12px; display: flex; align-items: center; gap: 12px">{g.pastille("hydrant", 40)}<div style="min-width: 0">'
            f'<div style="display: flex; align-items: center; gap: 10px"><h2 style="margin: 0; font-size: 18px; font-weight: 600">{code}</h2>{badge_hyd(r)}</div>'
            f'<p style="margin: 3px 0 0; font-size: 13px; color: {k["Encre2"]}">{r["titre"]} · créée le {r["cree"]}, modifiée le {r["modifie"]} · fiche d\'essai</p></div></div>'
            + cles_hyd(r)
            + f'<div style="margin-top: 10px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {k["Encre2"]}">{ico("photo", k["Encre2"], 16, k["Encre2"])}Photo : à mettre dans SharePoint</div>'
            + f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; align-items: center">{actions}</div>')

def p_etage():
    g.K = S; k = K()
    corps = (g.chrome(h.fil(g.FIL_PO1, g.FIL_CHJ, ('D/N01', None))) + '\n'
             + bande6(f'Étage : dévidoirs lus le {LU}, locaux lus à l\'ouverture de l\'étage', 'fiches créées le 04/11/2026, toutes deux d\'essai', DESIGNE, 'hydrant')
             + g.h1('Étage CHJ/D/N01', '1er étage · 41 locaux existants · 2 dévidoirs dans 2 locaux, dont 1 à vérifier', 'etage')
             + liste_locaux7() + g.panneau(904, 140, 446, 578, pan_fiche_hyd(), 'Fiche du dévidoir'))
    return h.liens(g.page('Étage CHJ/D/N01, dévidoirs', corps))

# ------------------------------------------------------------------ 4. abords du site : hydrants extérieurs
COLS_EXT = [(150, 'Code'), (300, 'Emplacement'), (120, 'Type de borne'), (90, 'Statut'), (130, 'Dernier contrôle')]
def p_abords():
    g.K = S; k = K()
    tete = (f'<div style="position: absolute; left: 72px; top: 182px; width: 820px; height: 22px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 12px; font-size: 13px; color: {k["Encre2"]}">'
            + ''.join(f'<span style="width: {w}px">{t}</span>' for w, t in COLS_EXT) + '</div>')
    vide = (f'<div style="position: absolute; left: 72px; top: 206px; width: 820px; height: 168px; box-sizing: border-box; padding: 20px 24px; border: 1px dashed {k["Bouton"]}; '
            f'display: flex; gap: 18px; align-items: flex-start">{g.pastille("borne", 40, vide=True)}<div style="font-size: 13px; line-height: 19px">'
            '<div style="font-size: 15px; font-weight: 600; margin-bottom: 4px">Aucun hydrant extérieur encodé pour CHJ</div>'
            f'<p style="margin: 0; color: {k["Encre2"]}">État inconnu : une liste vide ne veut pas dire qu\'il n\'y en a pas. Un hydrant extérieur n\'a ni étage ni local ; '
            'on le repère par un emplacement écrit, lisible sur place (par exemple « ‹ entrée, façade, parking › »).</p>'
            f'<p style="margin: 8px 0 0; color: {k["Encre2"]}">Plan des abords : aucun plan d\'implantation connu de MIHA.</p></div></div>')
    chips = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center">'
             + ico('filtre', k['Encre2'], 16, k['Encre2']) + g.chip('Tous · 0', True) + g.chip('En défaut : aucun', inactif=True) + '</div>')
    pan = (f'<div style="display: flex; align-items: center; gap: 12px">{g.pastille("site", 40)}<div><h2 style="margin: 0; font-size: 18px; font-weight: 600">CHJ · abords</h2>'
           f'<p style="margin: 2px 0 0; font-size: 13px; color: {k["Encre2"]}">La Louvière · hydrants extérieurs du site</p></div></div>'
           + h3('Ajouter un hydrant extérieur', 'borne')
           + f'<p style="margin: 0 0 10px; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Code proposé : CHJ/EXT/HYD01, numéro suivant du site (forme à valider). '
             'Emplacement, type de borne et statut sont obligatoires ; rien n\'est choisi à votre place.</p>'
           + g.btn('Ajouter un hydrant extérieur', 'P7_FicheBorne.dc.html', True, 'borne', w=260)
           + h3('Dévidoirs du site', 'hydrant')
           + f'<p style="margin: 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Ils sont à l\'intérieur, rangés par étage : 2 fiches d\'essai à D/N01.</p>'
           + f'<div style="margin-top: 8px">{g.lien("coupe", "Revenir à la coupe de CHJ", "P7_Coupe.dc.html")}</div>')
    corps = (g.chrome(h.fil(g.FIL_PO1, g.FIL_CHJ, ('Abords', None))) + '\n'
             + bande6(f'Hydrants extérieurs de CHJ : aucune fiche, lu le {LU}', 'famille « Hydrant extérieur » de la liste proposée', DESIGNE, 'borne', 'liste')
             + g.h1('Abords de CHJ · hydrants extérieurs', 'aucune fiche : état inconnu', 'borne')
             + chips + tete + vide + g.panneau(904, 140, 446, 578, pan, 'Abords du site'))
    return h.liens(g.page('Abords de CHJ, hydrants extérieurs', corps))

# ------------------------------------------------------------------ 5. formulaire (écran à part, comme Scr_IncFiche)
DN_DEV = ['DN 19', 'DN 25', 'DN 33', 'Inconnu']
DN_EXT = ['DN 80', 'DN 100', 'Inconnu']
def formulaire_hyd(v, famille='dev', mode='modif', changes=(), erreurs=None, fige=False, req=()):
    erreurs = erreurs or {}
    E = lambda c: 'fige' if fige else 'erreur' if c in erreurs else ''
    req = set(req) | {'statut'}
    L = lambda txt, c, x, y, w, eff=False: etiquette(txt, x, y, w, c in req, c in changes, eff and bool(v.get(c)) and not fige, erreurs.get(c),
                                                     eff and mode == 'ajout' and v.get(c) is None)
    y = [Y0 + i * RH for i in range(8)]
    out = ''
    if famille == 'dev':
        out += L('Étage', 'etage', X1, y[0], CW) + champ(v['etage'], X1, y[0], CW, E('etage'), chevron=not fige)
        out += L('Local', 'local', X2, y[0], CW) + champ(v['local'], X2, y[0], CW, E('local'), chevron=not fige)
    else:
        out += L('Site', 'site', X1, y[0], CW) + champ(v['site'], X1, y[0], CW, 'fige')
        out += L('Emplacement', 'emplacement', X2, y[0], CW) + champ(v.get('emplacement'), X2, y[0], CW, E('emplacement'), 'repère lisible sur place')
    out += L('Code', 'code', X1, y[1], CW) + champ(v['code'], X1, y[1], CW, E('code'))
    out += (f'<div style="position: absolute; left: {X2}px; top: {y[1] + 22}px; width: {CW}px; height: 40px; display: flex; align-items: center; font-size: 13px; line-height: 17px; color: {K()["Encre2"]}">'
            f'{v.get("code_note", "")}</div>')
    out += L('Famille', 'famille', X1, y[2], CW) + boutons(['Dévidoir mural', 'Hydrant extérieur'], v.get('famille'), X1, y[2], CW, E('famille'))
    if famille == 'dev':
        out += L('Diamètre', 'diametre', X2, y[2], CW, True) + boutons(DN_DEV, v.get('diametre'), X2, y[2], CW, E('diametre'))
    else:
        out += L('Type de borne', 'type', X2, y[2], CW, True) + boutons(['Aérienne', 'Enterrée', 'Inconnu'], v.get('type'), X2, y[2], CW, E('type'))
    out += L('Statut encodé', 'statut', X1, y[3], CW) + boutons(['Ok', 'Nok', 'Disparu'], v.get('statut'), X1, y[3], CW, E('statut'), m6.SYMS())
    if famille == 'dev':
        out += L('Test HP', 'test', X2, y[3], CW, True) + boutons(['Ok', 'Nok', 'Non fait'], v.get('test'), X2, y[3], CW, E('test'))
    else:
        out += L('Diamètre', 'diametre', X2, y[3], CW, True) + boutons(DN_EXT, v.get('diametre'), X2, y[3], CW, E('diametre'))
    out += L('Accès', 'acces', X1, y[4], CW, True) + boutons(['Dégagé', 'Encombré', 'Inconnu'], v.get('acces'), X1, y[4], CW, E('acces'))
    out += L('Signalisation', 'signal', X2, y[4], CW, True) + boutons(['Lisible', 'Illisible', 'Absente'], v.get('signal'), X2, y[4], CW, E('signal'))
    out += L('Date du dernier contrôle · jj/mm/aaaa', 'controle', X1, y[5], CW) + champ(v.get('controle'), X1, y[5], CW, E('controle'), 'non renseignée')
    if famille == 'dev':
        out += L('Date du dernier test HP · jj/mm/aaaa', 'test_date', X2, y[5], CW) + champ(v.get('test_date'), X2, y[5], CW, E('test_date'), 'non renseignée')
    else:
        out += L('Test HP', 'test', X2, y[5], CW, True) + boutons(['Ok', 'Nok', 'Non fait'], v.get('test'), X2, y[5], CW, E('test'))
    out += L('Commentaire', 'commentaire', X1, y[6], 800, True) + champ(v.get('commentaire'), X1, y[6], 800, E('commentaire'), 'non renseigné')
    return out

def page_fiche7(titre, h1_txt, h1_sous, corps_form, col, col_label, fil_fin, fait, tech, icone='hydrant'):
    g.K = S
    fil = (h.fil(g.FIL_PO1, g.FIL_CHJ, ('D/N01', 'P7_Etage.dc.html'), (fil_fin, None)) if icone == 'hydrant'
           else h.fil(g.FIL_PO1, g.FIL_CHJ, ('Abords', 'P7_Abords.dc.html'), (fil_fin, None)))
    corps = (g.chrome(fil) + '\n' + bande6(fait, tech, DESIGNE, icone, icone)
             + g.h1(h1_txt, h1_sous, icone) + corps_form + colonne(col, col_label))
    return h.liens(g.page(titre, corps))

H1 = HYD['HYD01']
V_H1 = {'etage': 'D/N01 · 1er étage', 'local': '003 · couloir', 'code': H1['titre'], 'famille': 'Dévidoir mural', 'diametre': None, 'statut': None, 'test': 'Nok',
        'acces': None, 'signal': None, 'controle': '04/11/2026', 'test_date': '', 'commentaire': H1['commentaire'],
        'code_note': 'Code de la fiche ; il ne change que si vous le changez.'}
SAISIE_H1 = dict(V_H1, statut='Nok', diametre='DN 25', commentaire='')
CHG_H1 = [('Statut encodé', gris('non renseigné'), 'Nok'), ('Diamètre', gris('non renseigné'), 'DN 25'), ('Commentaire', '« T’es Juan »', gris('effacé'))]

def p_fiche_devidoir():
    k = K()
    g.K = S
    col = (g.titre(f'Ce qui changera · {len(CHG_H1)}', 'liste', 'Exemple de saisie sur une fiche d\'essai.') + ''.join(ligne_chg(*c) for c in CHG_H1)
           + h3('À relire · 1') + a_relire(['Test HP Nok sans date de test : la date du dernier test HP reste vide ; MIHA ne la devine pas.'])
           + f'<p style="margin: 14px 0 0; font-size: 13px; line-height: 18px; color: {S["Encre2"]}">Même déroulé que les extincteurs : « Relire » montre chaque champ avant et après, '
             '« Écrire » relit d\'abord la fiche dans Helora - Hydrants ; si quelqu\'un l\'a changée, rien n\'est écrit et la saisie est gardée.</p>'
           + bas(g.btn(f'Relire · {len(CHG_H1)} changements', '#', True, None, w=230), g.btn('Annuler', 'P7_Etage.dc.html', w=110)))
    return page_fiche7('Modifier une fiche de dévidoir (exemple)', 'Modifier CHJ/D/01/03/HYD01', 'dévidoir mural · local 003 couloir · étage D/N01',
                       formulaire_hyd(SAISIE_H1, 'dev', changes={'statut', 'diametre', 'commentaire'}), col, 'Changements de la fiche', 'HYD01',
                       f'Fiche CHJ/D/01/03/HYD01 lue le {LU}', 'MIHA la relit juste avant d\'écrire · photo à changer dans SharePoint')

V_BORNE = {'site': 'CHJ · abords du site', 'emplacement': None, 'code': 'CHJ/EXT/HYD01', 'famille': 'Hydrant extérieur', 'type': None, 'diametre': None, 'statut': None,
           'test': None, 'acces': None, 'signal': None, 'controle': '', 'commentaire': '',
           'code_note': 'Proposé : premier numéro des abords de CHJ (aucune fiche). Forme à valider.'}
LIB_B = {'site': 'Site', 'emplacement': 'Emplacement', 'code': 'Code', 'famille': 'Famille', 'type': 'Type de borne', 'diametre': 'Diamètre', 'statut': 'Statut encodé',
         'test': 'Test HP', 'acces': 'Accès', 'signal': 'Signalisation', 'controle': 'Dernier contrôle', 'commentaire': 'Commentaire'}

def p_fiche_borne():
    g.K = S; k = S
    ecrit = [(LIB_B[c], {'site': 'CHJ (BU vide, local vide)'}.get(c, V_BORNE[c])) for c in LIB_B if V_BORNE.get(c)]
    vides = [LIB_B[c] for c in LIB_B if not V_BORNE.get(c)]
    col = (g.titre('Ce qui sera écrit', 'liste')
           + f'<div style="display: flex; gap: 8px; padding: 4px 0; font-size: 11px; color: {k["Encre2"]}"><span style="width: 132px">Champ</span><span>Valeur</span></div>'
           + ''.join(ligne_val(c, v) for c, v in ecrit)
           + f'<p style="margin: 6px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Écrits vides (non renseigné) : {", ".join(vides).lower().capitalize()}.</p>'
           + h3('À compléter') + a_relire(['Emplacement, type de borne et statut encodé : obligatoires, aucun n\'est choisi d\'office.'])
           + bas(g.btn('Relire l\'ajout', '#', False, None, True, w=150), g.btn('Annuler', 'P7_Abords.dc.html', w=100),
                 f'<span style="align-self: center; font-size: 13px; color: {k["Encre2"]}">3 champs à remplir</span>'))
    return page_fiche7('Ajouter un hydrant extérieur', 'Ajouter un hydrant extérieur', 'CHJ · abords du site · sans étage ni local',
                       formulaire_hyd(V_BORNE, 'ext', 'ajout', req={'emplacement', 'code', 'type'}), col, 'Ajout', 'Ajout',
                       'Nouvelle fiche dans Helora - Hydrants', f'abords de CHJ lus le {LU} · rien n\'est choisi à votre place', 'borne')

# ------------------------------------------------------------------ 6. liste proposée : Helora - Hydrants (ex-HEL-Hydrants)
LIGNES_LISTE = [
    ('Titre (code)', 'Texte', 'CHJ/D/01/03/HYD01 ; dehors : CHJ/EXT/HYD01 ?', 'Titre', 'gardé'),
    ('Famille', 'Choix, obligatoire', 'Dévidoir mural, Hydrant extérieur', '—', 'Dévidoir mural (code rattaché à un local)'),
    ('BU', 'Recherche : Business Units', 'étage du dévidoir ; vide à l\'extérieur', '—', 'CHJ/D/N01, lu dans le code'),
    ('Local', 'Nombre', 'numéro du local ; vide à l\'extérieur', '—', '3 et 14, lus dans le code'),
    ('Emplacement', 'Texte', 'repère écrit ; obligatoire à l\'extérieur', '—', 'vide'),
    ('Statut', 'Choix', 'Ok, Nok, Disparu', 'Statut', '« OK » → Ok ; « HSH » → vide (gardé au commentaire)'),
    ('Date dernier contrôle', 'Texte jj/mm/aaaa', 'comme les extincteurs', 'Date du contrôle', '« 04-11-26 » → 04/11/2026'),
    ('Test HP', 'Choix', 'Ok, Nok, Non fait', 'Test HP', '« OK » → Ok ; « Nok » → Nok'),
    ('Date dernier test HP', 'Texte jj/mm/aaaa', 'comme les extincteurs', 'Date du dernier Test HP', '« 04-11-20 » : lecture à confirmer, vide en attendant'),
    ('Diamètre', 'Choix', 'DN 19, 25, 33 ; DN 80, 100 ; Inconnu (à confirmer)', '—', 'vide'),
    ('Type de borne', 'Choix', 'Aérienne, Enterrée, Inconnu (extérieur)', '—', 'vide'),
    ('Accès', 'Choix', 'Dégagé, Encombré, Inconnu', '—', 'vide'),
    ('Signalisation', 'Choix', 'Lisible, Illisible, Absente', '—', 'vide'),
    ('Commentaire', 'Texte long', '', 'Commentaires (court)', 'repris'),
    ('Photo', 'Image', '', '— (pièces jointes)', 'vide'),
    ('Équipement patrimonial', 'Recherche : HEL-Element', '', 'gardée', 'gardée'),
]
def p_liste():
    g.K = S; k = S
    W = [176, 196, 330, 196, 356]
    tete = (f'<div style="position: absolute; left: 72px; top: 140px; width: 1278px; height: 26px; box-sizing: border-box; padding: 0 12px; display: flex; align-items: center; gap: 0; '
            f'font-size: 13px; color: {k["Encre2"]}; border-bottom: 1px solid {k["Trait"]}">'
            + ''.join(f'<span style="width: {w}px; flex-shrink: 0">{t}</span>' for w, t in zip(W, ['Colonne', 'Type', 'Valeurs', 'Aujourd\'hui (HEL-Hydrants)', 'Reprise des 2 fiches d\'essai'])) + '</div>')
    rows = ''.join(f'<div style="display: flex; align-items: center; height: 27px; padding: 0 12px; border-bottom: 1px solid {k["Trait"]}; font-size: 13px">'
                   + ''.join(f'<span style="width: {w}px; flex-shrink: 0; padding-right: 8px; box-sizing: border-box; white-space: nowrap; overflow: hidden; text-overflow: ellipsis'
                             + ('; font-weight: 600' if i == 0 else '; color: ' + k['Encre2'] if i == 3 and c in ('—', '— (pièces jointes)') else '') + f'">{c}</span>'
                             for i, (w, c) in enumerate(zip(W, l))) + '</div>' for l in LIGNES_LISTE)
    table = f'<div role="table" aria-label="Colonnes proposées" style="position: absolute; left: 72px; top: 166px; width: 1278px">{rows}</div>'
    y = 166 + 27 * len(LIGNES_LISTE) + 14
    etapes = [('1', 'Renommer HEL-Hydrants en « Helora - Hydrants » : l\'adresse /Lists/HELHydrants ne change pas, l\'historique des versions reste actif.'),
              ('2', 'Ajouter les colonnes nouvelles ; les 4 colonnes texte actuelles sont masquées, pas supprimées.'),
              ('3', 'Reprendre les 2 fiches d\'essai comme dans la dernière colonne ; tout est consigné dans le journal SharePoint.'),
              ('4', 'Droits : « Helora - Accès applis », module « Extincteurs, Hydrants » pour les comptes désignés.')]
    et = (f'<div style="position: absolute; left: 72px; top: {y}px; width: 1278px; display: grid; grid-template-columns: 1fr 1fr; gap: 6px 24px; font-size: 13px; line-height: 18px">'
          + ''.join(f'<div style="display: flex; gap: 10px"><b style="width: 18px; flex-shrink: 0; color: {k["AccentTexte"]}">{n}</b><span>{t}</span></div>' for n, t in etapes) + '</div>')
    corps = (g.chrome(h.fil()) + '\n'
             + bande6('Proposition : rien n\'est encore changé dans SharePoint', f'HEL-Hydrants relevée le {LU} : 2 fiches, 7 colonnes, toutes en texte', DESIGNE, 'liste', 'liste')
             + g.h1('Liste Helora - Hydrants', 'colonnes proposées, sur le modèle de Helora - Extincteurs ; colonnes actuelles toutes en texte', 'liste')
             + tete + table + et)
    return g.page('Liste Helora - Hydrants, proposition', corps)

# ------------------------------------------------------------------ écriture et canevas (page « Proposition 7 »)
PLANCHES = [
    ('P7_Accueil', p_accueil, 'Accueil · tuile Hydrants ouverte'),
    ('P7_Coupe', p_coupe, 'Coupe de CHJ · dévidoirs'),
    ('P7_Etage', p_etage, 'Étage D/N01 · fiche du dévidoir HYD01 (essai)'),
    ('P7_Abords', p_abords, 'Abords de CHJ · hydrants extérieurs'),
    ('P7_FicheDevidoir', p_fiche_devidoir, 'Modifier un dévidoir (exemple)'),
    ('P7_FicheBorne', p_fiche_borne, 'Ajouter un hydrant extérieur'),
    ('P7_Liste', p_liste, 'Liste Helora - Hydrants · colonnes proposées'),
]

def main():
    sortie = []
    for nom, f, _ in PLANCHES:
        g.K = S
        html = h.avec(COUCHE, f)
        for mot in ('à traiter', 'conforme', 'à jour', 'état actuel', 'rien à vérifier'):
            assert mot not in html, (nom, mot)
        ecrire(nom + '.dc.html', html); sortie.append(nom)
    g.K = S
    W, GA = 1366, 80
    pos = [['P7_Accueil', 'P7_Coupe', 'P7_Etage'], ['P7_Abords', 'P7_FicheDevidoir', 'P7_FicheBorne'], ['P7_Liste']]
    TIT = {n: t for n, _, t in PLANCHES}
    cpath = os.path.join(P, 'canvas.json')
    c = json.load(open(cpath, encoding='utf-8'))
    if not any(p['id'] == 'p7' for p in c['pages']):
        c['pages'].append({'id': 'p7', 'name': 'Proposition 7 · hydrants'})
    for k in list(c['boards']):
        if k.startswith('P7_'): del c['boards'][k]
    ordre = []
    for r, ligne in enumerate(pos):
        for j, nom in enumerate(ligne):
            k = nom + '.dc.html'; ordre.append(k)
            c['boards'][k] = {'x': j * (W + GA), 'y': r * 1008, 'w': W, 'h': 768, 'title': TIT[nom], 'is_interactive': True, 'page': 'p7'}
    c['order'] = [k for k in c['order'] if not k.startswith('P7_')] + ordre
    for k in list(c['notes']):
        if k.startswith('p7_'): del c['notes'][k]
    XN = 3 * (W + GA)
    c['notes'].update({
        'p7_titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · proposition 7 : hydrants (dévidoirs muraux et hydrants extérieurs), demande du 14/12/2026',
                     'kind': 'title1', 'maxW': 4258, 'page': 'p7'},
        'p7_spec0': {'x': XN, 'y': 0, 'w': 480, 'size': 's', 'fill': 'teal', 'page': 'p7', 'text':
            "Ce qui change pour la personne :\n- La tuile Hydrants s'ouvre comme celle des extincteurs : pôle, site, coupe, étage, fiche.\n"
            "- Les dévidoirs muraux sont dans le bâtiment : rangés par étage et par local, comme les extincteurs.\n"
            "- Les hydrants extérieurs n'ont ni étage ni local : une page « Abords » par site, repérés par un emplacement écrit.\n"
            "- Mêmes droits que les extincteurs : modifier et ajouter pour les comptes désignés, consultation pour les autres.\n"
            "- Données réelles : 2 fiches d'essai à CHJ/D/N01 (HEL-Hydrants), montrées comme telles. Ailleurs : état inconnu."},
        'p7_spec1': {'x': XN, 'y': 1008, 'w': 480, 'size': 's', 'fill': 'teal', 'page': 'p7', 'text':
            "Règle proposée pour la coupe : X (en défaut) si le statut ou le test HP est Nok ; ? si disparu ; V si statut Ok.\n"
            "Formulaire : même écran à part et même déroulé que les extincteurs (saisir, relire, écrire ; conflit détecté). "
            "Le code se propose au numéro suivant du local (HYD01, HYD02…) ; à l'extérieur, au numéro suivant du site.\n"
            "Valeurs de diamètre et de type de borne : proposées, à confirmer par le SIPP."},
        'p7_spec2': {'x': XN, 'y': 2016, 'w': 520, 'size': 's', 'fill': 'teal', 'page': 'p7', 'text':
            "Questions (B = bloque la modification de la liste) :\n"
            "1. B. Que veut dire le statut « HSH » ? Les 2 fiches d'essai : les reprendre ou les mettre à la corbeille ?\n"
            "2. B. Code d'un hydrant extérieur : CHJ/EXT/HYD01 convient-il ?\n"
            "3. B. Dates en texte jj/mm/aaaa comme les extincteurs, ou vraies colonnes date ?\n"
            "4. Le test HP s'applique-t-il aux hydrants extérieurs ?\n"
            "5. Diamètres (DN 19, 25, 33 ; DN 80, 100) et types de borne : bonnes valeurs ?\n"
            "6. Accès et signalisation : utiles, ou à retirer ?\n"
            "7. Un plan d'implantation des abords existe-t-il ?\n"
            "8. Les dévidoirs sur la feuille de tournée des extincteurs, ou une feuille à part ?"},
    })
    c['launch'] = {'view': 'canvas', 'page': 'p7'}
    json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('proposition 7 :', len(sortie), 'planches ; canevas :', len(c['boards']), 'planches,', [p['name'] for p in c['pages']])

if __name__ == '__main__':
    main()
