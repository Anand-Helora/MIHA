# Proposition 6 de la maquette Sécurité incendie : extincteurs modifiables et ajoutables par les personnes désignées.
# Arbitrage : rounds/INC/TR5/DECISIONS_TR5.md (tables A, B, C du 13/12/2026) ; demande d'Anand du 13/12/2026 à 19 h 29, réponses à 19 h 55.
# Reprend gen_inc5 (mêmes jetons, icônes, tailles) ; données réelles de l'étage CHJ/A/N08 (chj_blocA_extincteurs.json) et noms de locaux
# tels que l'appli les affiche (HEL-ISE, vus dans Studio le 13/12). Les saisies montrées sont des exemples, nommés comme tels sur le canevas.
import json, os
import gen_inc5 as m5
from base import P, ecrire

h, g = m5.h, m5.g
S, C = g.S, g.C
sym = m5.sym
def K(): return g.K
def ico(*a, **k): return g.ico(*a, **k)
def gris(t): return g.gris(t)

N08 = {r['code']: r for r in g.BLA if r['etage'] == 'N08'}
assert sorted(N08) == ['EXTIN01', 'EXTIN02', 'EXTIN03'] and all(r['local'] == 9 for r in N08.values())
E2 = N08['EXTIN02']
assert (E2['statut'], E2['expire'], E2['type'], E2['souscat']) == ('Nok', 'Oui', 'CO2', 'Standard')
# locaux 001 à 012 de A/N08 tels que l'étage les affiche (les deux noms coupés le sont aussi dans l'appli)
LOCAUX = [('001', 'plateforme techni…'), ('002', 'sas'), ('003', 'local HVAC'), ('004', 'machinerie ascens…'), ('005', 'sas escalier'), ('006', 'NA'),
          ('007', 'gainte technique'), ('008', 'hvac'), ('009', 'couloir'), ('010', 'Local ascenseur'), ('011', 'couloir vestiaire'), ('012', 'local parents')]
LU = '12/12/2026 à 13 h 10'               # lecture de chj_blocA_extincteurs.json, comme P5
DESIGNE = 'Compte désigné : modification et ajout'
RESERVE = 'Lecture seule : modification réservée'
EXT = h.EXT

# ------------------------------------------------------------------ socle
def bande6(fait, tech, droite, ic_droite, icone='liste', alerte=False):
    k = K()
    return (f'<div role="{"alert" if alerte else "note"}" style="position: absolute; left: 56px; top: 56px; width: 1310px; height: 30px; box-sizing: border-box; padding: 0 16px; '
            f'display: flex; align-items: center; gap: 8px; background: {k["Surface"]}; border-bottom: 1px solid {k["Trait"]}; color: {k["Encre2"]}; font-size: 11px; white-space: nowrap; overflow: hidden">'
            + ico(icone, k['Encre2'], 16) +
            f'<span style="flex: 1; overflow: hidden; text-overflow: ellipsis"><b style="color: {k["Encre"]}; font-weight: 600">{fait}</b> · {tech}</span>'
            f'<a href="#" style="display: inline-flex; align-items: center; gap: 5px; color: {k["Encre2"]}; text-decoration: underline">{ico("sources", k["Encre2"], 16)}Sources et définitions</a>'
            f'<span style="display: inline-flex; align-items: center; gap: 5px; color: {k["Encre"]}; margin-left: 10px">{ico(ic_droite, k["Encre"], 16)}{droite}</span></div>')

def message(txt, x=828, y=98, w=420):
    k = K()
    return (f'<div role="status" aria-live="polite" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; min-height: 36px; box-sizing: border-box; padding: 7px 10px; '
            f'display: flex; align-items: flex-start; gap: 8px; background: {k["Selection"]}; border-left: 3px solid {k["AccentTexte"]}; font-size: 13px; line-height: 18px">'
            f'{sym("V", k["Encre"], 16)}<span>{txt}</span></div>')

def fil_etage(*fin):
    return g.fil(g.FIL_PO1, g.FIL_CHJ, ('A/N08', 'P6_EtageFiche.dc.html' if fin else None), *fin)

def lien_retour(txt, href='#'):
    k = K()
    return (f'<a href="{href}" style="display: inline-flex; align-items: center; gap: 6px; font-size: 13px; text-decoration: none; color: {k["AccentTexte"]}">'
            f'<span style="display: inline-block; transform: scaleX(-1)">{ico("suivant", k["AccentTexte"], 16)}</span>{txt}</a>')

# ------------------------------------------------------------------ étage A/N08 (Scr_IncEtage) : liste à gauche, volet à droite
def fiches_local(apres=False):
    rs = [dict(r) for r in N08.values()]
    if apres:
        for r in rs:
            if r['code'] == 'EXTIN02': r.update(statut='Ok', expire='Non')
    return rs

NOUVELLE = dict(E2, local=2, code='EXTIN04', type='Poudre', souscat='Standard', statut='Ok', expire='Non', nom_local='sas', modifie='13/12/2026', titre='CHJ/A/08/02/EXTIN04')

def liste_locaux(mode, sel, apres=False, ajoute=False):
    rs = fiches_local(apres)
    if mode == 'ext':
        rows = g.rangee_local('009', 'couloir', m5.resume_html(rs), gris('non renseigné'), gris('non renseigné'), gris('non renseigné'), True)
        n, haut = 1, 36
    else:
        rows = ''.join(g.rangee_local(num, nom, m5.resume_html(rs) if num == '009' else m5.resume_html([NOUVELLE]) if (ajoute and num == '002') else gris('—'), gris('non renseigné'), gris('non renseigné'), gris('non renseigné'), num == sel)
                       for num, nom in LOCAUX)
        n, haut = len(LOCAUX), 434
    k = K()
    chips = (f'<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 140px; display: flex; gap: 6px; align-items: center">'
             + ico('filtre', k['Encre2'], 16, k['Encre2']) + g.chip(f'Avec un extincteur · {2 if ajoute else 1}', mode == 'ext', 'extincteur', k['AccentTexte'] if mode == 'ext' else k['Encre2'])
             + g.chip('Tous les locaux · 86', mode == 'tous') + g.chip('Avec un disparu · 1', icone='disparu', coul=k['Chaud']) + g.chip('Avec un degré RF : aucun', inactif=True) + '</div>')
    liste = (f'<div role="list" aria-label="Locaux de l\'étage" style="position: absolute; left: 72px; top: 206px; width: 820px; height: {haut}px; overflow: hidden; border-bottom: 1px solid {k["Trait"]}">{rows}'
             + (f'<span style="position: absolute; right: 2px; top: 4px; width: 4px; height: 52px; background: {k["Bouton"]}"></span>' if mode == 'tous' else '') + '</div>')
    note = ('Les 3 fiches de l\'étage sont rattachées à un local existant. Degré RF, produits dangereux, RX : aucun des 86 locaux de l\'étage n\'est renseigné.' if mode == 'ext'
            else 'Les locaux viennent de la liste des locaux (HEL-ISE) ; un local sans fiche se choisit ici pour y ajouter un extincteur.')
    top = 206 + haut + 12
    return chips + g.entete_cols() + liste + f'<p style="position: absolute; left: 84px; top: {top}px; width: 800px; margin: 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">{note}</p>'

def page_etage(titre, pan, pan_label, mode='ext', sel='009', droite=DESIGNE, ic_droite='extincteur', msg=None, apres=False, ajoute=False):
    k = K()
    a_verif = 1 if apres else 2
    corps = (g.chrome(fil_etage()) + '\n'
             + bande6(f'Étage : extincteurs lus le {LU}, locaux lus à l\'ouverture de l\'étage', 'fiches créées le 10/06/2026', droite, ic_droite)
             + g.h1('Étage CHJ/A/N08', (f'8e étage · 86 locaux existants · 4 fiches dans 2 locaux, dont {a_verif} à vérifier' if ajoute else f'8e étage · 86 locaux existants · 3 fiches dans 1 local, dont {a_verif} à vérifier'), 'etage')
             + (message(msg) if msg else '')
             + liste_locaux(mode, sel, apres, ajoute) + g.panneau(904, 140, 446, 578, pan, pan_label))
    return g.page(titre, corps)

def cles_fiche(r):
    dates = (g.cle('Installation, péremption', gris('non renseignées'), 'date') + g.cle('Dernier contrôle', r['controle'], 'date')) if r.get('controle') \
        else g.cle('Installation, péremption, dernier contrôle', gris('non renseignés'), 'date')
    return ('<div style="margin-top: 12px">'
            + g.cle('Type', f'{r["type"]} · {r["souscat"]}', g.AGENT[r['type']]) + g.cle('Statut encodé', r['statut'], {'Ok': 'ok', 'Nok': 'nok', 'Disparu': 'disparu'}[r['statut']])
            + g.cle('Expiré', r['expire'], 'expire') + g.cle('État physique', r['etat'], None) + g.cle('Benor', r['benor'], 'benor') + g.cle('Cartouche', r['cartouche'], 'cartouche')
            + dates + g.cle('Commentaire', gris('non renseigné'), 'sources') + '</div>')

def pan_fiche(designe=True, apres=False, msg=None):
    k = K()
    r = dict(E2)
    if apres: r.update(statut='Ok', expire='Non', controle='12/12/2026')
    kk, lab = m5.motif(r)
    modif = '13/12/2026 par ‹ votre compte ›' if apres else f'{r["modifie"]} par ‹ Modifié par ›'
    actions = ((g.btn('Modifier la fiche', 'P6_FicheSaisie.dc.html', True, None, w=150) + '<span style="width: 8px; display: inline-block"></span>'
                + g.btn('Consulter dans SharePoint (hors MIHA)', '#', False, 'lien', w=256)) if designe
               else g.btn('Consulter dans SharePoint (hors MIHA)', '#', False, 'lien'))
    ok = (f'<div role="status" aria-live="polite" style="margin-bottom: 12px; padding: 7px 10px; display: flex; align-items: flex-start; gap: 8px; '
          f'background: {k["Selection"]}; border-left: 3px solid {k["AccentTexte"]}; font-size: 13px; line-height: 18px">{sym("V", k["Encre"], 16)}<span>{msg}</span></div>') if msg else ''
    return (ok + lien_retour('009 · couloir · 3 extincteurs')
            + f'<div style="margin-top: 12px; display: flex; align-items: center; gap: 12px">{g.pastille("extincteur", 40)}<div style="min-width: 0">'
            f'<div style="display: flex; align-items: center; gap: 10px"><h2 style="margin: 0; font-size: 18px; font-weight: 600">EXTIN02</h2>{m5.badge(kk, lab)}</div>'
            f'<p style="margin: 3px 0 0; font-size: 13px; color: {k["Encre2"]}">CHJ/A/08/09/EXTIN02 · créée le 10/06/2026, modifiée le {modif}</p></div></div>'
            + cles_fiche(r)
            + f'<div style="margin-top: 10px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {k["Encre2"]}">{ico("photo", k["Encre2"], 16, k["Encre2"])}Photos : présence non relevée ; {"à changer dans SharePoint" if designe else "lues à l\'ouverture"}</div>'
            + f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; align-items: center">{actions}</div>')

def pan_local(num, nom, n_fiches, designe=True, msg=None, fiches=None):
    k = K()
    ok = (f'<div role="status" aria-live="polite" style="margin-bottom: 12px; padding: 7px 10px; display: flex; align-items: flex-start; gap: 8px; '
          f'background: {k["Selection"]}; border-left: 3px solid {k["AccentTexte"]}; font-size: 13px; line-height: 18px">{sym("V", k["Encre"], 16)}<span>{msg}</span></div>') if msg else ''
    titre_ext = (f'Extincteurs du local · {n_fiches} fiche' + ('s' if n_fiches > 1 else '')) if n_fiches else 'Extincteurs du local : aucune fiche'
    bouton = g.btn('Ajouter un extincteur', 'P6_FicheAjout.dc.html', False, None, w=170) if designe else ''
    corps_ext = (''.join(g.fiche_ext_ligne(r) for r in (fiches or fiches_local())) if n_fiches else
                 f'<p style="margin: 4px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Aucune fiche d\'extincteur n\'est rattachée à ce local. '
                 'Un appareil trouvé sur place et absent de la liste (feuille de tournée, lignes « +1 », « +2 ») s\'ajoute ici.</p>')
    return (ok + f'<div style="display: flex; align-items: center; gap: 12px">{g.pastille("local", 40)}<div><h2 style="margin: 0; font-size: 18px; font-weight: 600">{num} · {nom}</h2>'
            f'<p style="margin: 2px 0 0; font-size: 13px; color: {k["Encre2"]}">CHJ/A/N08/{num} · local existant</p></div></div>'
            '<div style="margin-top: 12px">' + g.cle('Degré RF', gris('non renseigné'), 'rf') + g.cle('Produits dangereux', gris('non renseigné'), 'produits') + g.cle('RX', gris('non renseigné'), 'rx') + '</div>'
            + f'<div style="margin: 14px 0 6px; display: flex; align-items: center; gap: 8px"><h3 style="margin: 0; display: flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; flex: 1">'
            f'{ico("extincteur", k["Encre"], 20)}{titre_ext}</h3>{bouton}</div>'
            + corps_ext
            + f'<div style="position: absolute; left: 16px; right: 16px; bottom: 16px"><div style="display: flex; align-items: center; gap: 6px; font-size: 13px; color: {k["Encre2"]}">{ico("tournee", k["Encre2"], 16, k["Encre2"])}Tournée à imprimer · fiches à vérifier</div>'
              f'<div style="margin-top: 4px; display: flex; gap: 6px">{g.btn("cet étage · 2", "P5_Tournee.dc.html", w=132)}{g.btn("bloc A · 35", "P5_Tournee.dc.html", w=132)}{g.btn("bloc A, toutes · 68", "P5_Tournee.dc.html", w=140)}</div></div>')

# ------------------------------------------------------------------ formulaire (Scr_IncFiche, écran à part, décisions 1 et 3)
X1, X2, CW = 72, 480, 392           # deux colonnes de 392 px, de 72 à 872
Y0, RH = 140, 72                    # rangées de 72 px : étiquette 22, champ 40, écart 10

def bord(etat):
    k = K()
    bc = k['Encre2'] if not k['sombre'] else k['Bouton']        # Encre2 en clair : 3:1 au moins (C)
    if etat == 'erreur': return f'border: 2px solid {k["Encre"]}'
    if etat == 'fige': return f'border: 1px solid {k["Trait"]}; background: {k["Inactif"]}'
    return f'border: 1px solid {bc}'

def etiquette(txt, x, y, w, req=False, change=False, effacer=False, erreur=None, vide=False):
    k = K()
    suf = f' <span style="color: {k["Encre2"]}">· obligatoire</span>' if req else ''
    marque = (f'<span style="display: inline-flex; align-items: center; gap: 4px; margin-left: 8px; font-size: 11px; color: {k["AccentTexte"]}; font-weight: 600">'
              f'<span style="width: 6px; height: 6px; background: {k["AccentTexte"]}; display: inline-block"></span>modifié</span>') if change else ''
    ef = f'<a href="#" style="margin-left: auto; font-size: 11px; color: {k["AccentTexte"]}">Effacer</a>' if effacer and not erreur else ''
    er = (f'<span role="alert" style="margin-left: auto; display: inline-flex; align-items: center; gap: 6px; font-size: 11px; font-weight: 600; white-space: nowrap; color: {k["Encre"]}">'
          f'{ico("alerte", k["Encre"], 16)}{erreur}</span>') if erreur else ''
    vd = f'<span style="margin-left: auto; font-size: 11px; color: {k["Encre2"]}">non renseigné</span>' if vide and not erreur and not effacer else ''
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: 20px; display: flex; align-items: center; font-size: 13px; color: {k["Encre"]}">'
            f'<span style="white-space: nowrap">{txt}{suf}</span>{marque}{ef}{er}{vd}</div>')

def champ(val, x, y, w, etat='', ph='', h=40, chevron=False):
    k = K()
    fond = '' if etat == 'fige' else f'background: {k["Fond"] if k["sombre"] else "#FFFFFF"};'
    txt = val if val else f'<span style="color: {k["Encre2"]}">{ph}</span>'
    chev = (f'<span style="margin-left: auto; display: inline-block; transform: rotate(90deg)">{ico("suivant", k["Encre2"], 16)}</span>') if chevron else ''
    return (f'<div style="position: absolute; left: {x}px; top: {y + 22}px; width: {w}px; height: {h}px; box-sizing: border-box; padding: 0 10px; display: flex; align-items: center; gap: 8px; '
            f'font-size: 15px; {fond} {bord(etat)}; color: {k["Encre"]}; white-space: nowrap; overflow: hidden">{txt}{chev}</div>')

def boutons(opts, sel, x, y, w, etat='', syms=None):
    k = K()
    n = len(opts); bw = (w - (n - 1) * 4) // n
    out = ''
    for i, o in enumerate(opts):
        actif = o == sel
        st = (f'background: {k["Actif"]}; border: 2px solid {k["AccentTexte"]}; font-weight: 600' if actif else
              f'background: transparent; {bord("fige" if etat == "fige" else "erreur" if etat == "erreur" else "")}')
        s = ''
        if syms and o in syms:
            n_, coul = syms[o]
            s = sym(n_, coul, 16)
        out += (f'<span role="radio" aria-checked="{"true" if actif else "false"}" style="position: absolute; left: {x + i * (bw + 4)}px; top: {y + 22}px; width: {bw}px; height: 40px; box-sizing: border-box; '
                f'display: inline-flex; align-items: center; justify-content: center; gap: 6px; font-size: 13px; color: {k["Encre"]}; {st}">{s}{o}</span>')
    return out

def SYMS():
    k = K()
    return {'Ok': ('V', k['Encre2']), 'Nok': ('X', k['Encre']), 'Disparu': ('?', k['Chaud'])}

def formulaire(v, mode='modif', changes=(), erreurs=None, fige=False, req=()):
    """v : valeurs affichées ; changes : champs marqués « modifié » ; erreurs : {champ: texte} ; fige : saisie figée (relecture)."""
    erreurs = erreurs or {}
    E = lambda c: 'fige' if fige else 'erreur' if c in erreurs else ''
    req = set(req) | {'type', 'statut'}
    L = lambda txt, c, x, y, w, eff=False: etiquette(txt, x, y, w, c in req, c in changes, eff and bool(v.get(c)) and not fige, erreurs.get(c),
                                                     eff and mode == 'ajout' and v.get(c) is None)
    y = [Y0 + i * RH for i in range(8)]
    out = ''
    out += L('Étage', 'etage', X1, y[0], CW) + champ(v['etage'], X1, y[0], CW, E('etage'), chevron=not fige)
    out += L('Local', 'local', X2, y[0], CW) + champ(v['local'], X2, y[0], CW, E('local'), chevron=not fige)
    out += L('Code', 'code', X1, y[1], CW) + champ(v['code'], X1, y[1], CW, E('code'))
    out += (f'<div style="position: absolute; left: {X2}px; top: {y[1] + 22}px; width: {CW}px; height: 40px; display: flex; align-items: center; font-size: 13px; line-height: 17px; color: {K()["Encre2"]}">'
            f'{v.get("code_note", "")}</div>')
    out += L('Type', 'type', X1, y[2], CW) + boutons(['Inconnu', 'À vérifier', 'Mousse', 'CO2', 'Poudre'], v.get('type'), X1, y[2], CW, E('type'))
    out += L('Sous-catégorie', 'souscat', X2, y[2], CW, True) + boutons(['Standard', '50 Kg', 'Anti-Magnétique', 'Fury'], v.get('souscat'), X2, y[2], CW, E('souscat'))
    out += L('Statut encodé', 'statut', X1, y[3], CW) + boutons(['Ok', 'Nok', 'Disparu'], v.get('statut'), X1, y[3], CW, E('statut'), SYMS())
    out += L('Expiré', 'expire', X2, y[3], CW, True) + boutons(['Non', 'Oui'], v.get('expire'), X2, y[3], CW, E('expire'))
    out += L('État physique', 'etat', X1, y[4], CW, True) + boutons(['Valide', 'Coup', 'Percuté'], v.get('etat'), X1, y[4], CW, E('etat'))
    out += L('Benor', 'benor', X2, y[4], CW, True) + boutons(['Lisible', 'Illisible', 'Inconnu'], v.get('benor'), X2, y[4], CW, E('benor'))
    out += L('Cartouche', 'cartouche', X1, y[5], CW, True) + boutons(['Lisible', 'Illisible', 'Inconnu'], v.get('cartouche'), X1, y[5], CW, E('cartouche'))
    out += L('Date du dernier contrôle · jj/mm/aaaa', 'controle', X2, y[5], CW) + champ(v.get('controle'), X2, y[5], CW, E('controle'), 'non renseignée')
    out += L('Date d\'installation · jj/mm/aaaa', 'installation', X1, y[6], CW) + champ(v.get('installation'), X1, y[6], CW, E('installation'), 'non renseignée')
    out += L('Date de péremption · jj/mm/aaaa', 'peremption', X2, y[6], CW) + champ(v.get('peremption'), X2, y[6], CW, E('peremption'), 'non renseignée')
    out += L('Commentaire', 'commentaire', X1, y[7], 800) + champ(v.get('commentaire'), X1, y[7], 800, E('commentaire'), 'non renseigné')
    return out

def colonne(corps, label):
    return g.panneau(904, 140, 446, 578, corps, label)

def ligne_chg(champ_, avant, apres, wa=120):
    k = K()
    return (f'<div style="display: flex; align-items: baseline; gap: 8px; padding: 6px 0; border-top: 1px solid {k["Trait"]}; font-size: 13px; line-height: 18px">'
            f'<span style="width: 132px; flex-shrink: 0; color: {k["Encre2"]}">{champ_}</span><span style="width: {wa}px; flex-shrink: 0">{avant}</span>'
            f'<span style="flex-shrink: 0; color: {k["Encre2"]}">→</span><b style="min-width: 0; overflow-wrap: anywhere; font-weight: 600">{apres}</b></div>')

def a_relire(items):
    k = K()
    if not items:
        return f'<p style="margin: 4px 0 0; font-size: 13px; color: {k["Encre2"]}">Aucun point à relire.</p>'
    return ''.join(f'<div style="display: flex; align-items: flex-start; gap: 8px; padding: 6px 0; border-top: 1px solid {k["Trait"]}; font-size: 13px; line-height: 18px">'
                   f'{ico("info", k["Encre"], 16)}<span>{t}</span></div>' for t in items)

def h3(txt, icone=None):
    k = K()
    return (f'<h3 style="margin: 14px 0 6px; display: flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600">'
            + (ico(icone, k['Encre'], 20) if icone else '') + f'{txt}</h3>')

def bas(*btns):
    return '<div style="position: absolute; left: 16px; right: 16px; bottom: 16px; display: flex; gap: 8px">' + ''.join(btns) + '</div>'

def page_fiche(titre, h1_txt, h1_sous, corps_form, col, col_label, fin_fil, fait, tech, alerte=False):
    k = K()
    corps = (g.chrome(fil_etage((fin_fil, None))) + '\n'
             + bande6(fait, tech, DESIGNE, 'extincteur', 'extincteur', alerte)
             + g.h1(h1_txt, h1_sous, 'extincteur')
             + corps_form + colonne(col, col_label))
    return g.page(titre, corps)

V_E2 = {'etage': 'A/N08 · 8e étage', 'local': '009 · couloir', 'code': 'CHJ/A/08/09/EXTIN02', 'type': 'CO2', 'souscat': 'Standard', 'statut': 'Nok', 'expire': 'Oui',
        'etat': 'Valide', 'benor': 'Lisible', 'cartouche': 'Lisible', 'controle': '', 'installation': '', 'peremption': '', 'commentaire': '',
        'code_note': 'Code de la fiche ; il ne change que si vous le changez.'}
SAISIE = dict(V_E2, statut='Ok', expire='Non', controle='12/12/2026')       # exemple de saisie : appareil remplacé ou rechargé, contrôlé le 12/12
CHG = [('Statut encodé', 'Nok', 'Ok'), ('Expiré', 'Oui', 'Non'), ('Date du dernier contrôle', gris('non renseignée'), '12/12/2026')]
FAIT_E2 = f'Fiche CHJ/A/08/09/EXTIN02 lue le {LU}'
TECH_E2 = 'MIHA la relit juste avant d\'écrire · photos à changer dans SharePoint'

def p_fiche_saisie():
    k = K()
    col = (g.titre(f'Ce qui changera · {len(CHG)}', 'liste') + ''.join(ligne_chg(*c) for c in CHG)
           + h3('À relire') + a_relire([])
           + f'<p style="margin: 14px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Rien n\'est encore écrit. « Relire » montre chaque champ avant et après ; '
             'l\'écriture vient ensuite, et MIHA vérifie d\'abord que personne n\'a modifié la fiche entre-temps. « Annuler » abandonne la saisie.</p>'
           + bas(g.btn(f'Relire · {len(CHG)} changements', 'P6_FicheRelire.dc.html', True, None, w=230), g.btn('Annuler', 'P6_EtageFiche.dc.html', w=110)))
    return page_fiche('Modifier une fiche d\'extincteur', 'Modifier CHJ/A/08/09/EXTIN02', 'CO2 · Standard · local 009 couloir · étage A/N08',
                      formulaire(SAISIE, changes={'statut', 'expire', 'controle'}), col, 'Changements de la fiche', 'EXTIN02', FAIT_E2, TECH_E2)

def tableau_avant_apres(lignes, titre_avant='Avant', titre_apres='Après'):
    k = K()
    tete = (f'<div style="display: flex; gap: 8px; padding: 4px 0; font-size: 11px; color: {k["Encre2"]}"><span style="width: 132px">Champ</span>'
            f'<span style="width: 120px">{titre_avant}</span><span>{titre_apres}</span></div>')
    corps = ''.join(f'<div style="display: flex; gap: 8px; padding: 6px 0; border-top: 1px solid {k["Trait"]}; font-size: 13px; line-height: 18px">'
                    f'<span style="width: 132px; flex-shrink: 0; color: {k["Encre2"]}">{c}</span><span style="width: 120px; flex-shrink: 0">{a}</span><b style="font-weight: 600">{b}</b></div>'
                    for c, a, b in lignes)
    return tete + corps

def p_fiche_relire():
    k = K()
    col = (g.titre('Relire avant d\'écrire', 'liste', 'Fiche lue le ' + LU + ' ; la saisie est figée.')
           + tableau_avant_apres(CHG)
           + f'<p style="margin: 14px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">« Écrire » relit d\'abord la fiche dans Helora - Extincteurs. Si elle a été modifiée '
             'depuis la lecture, rien n\'est écrit et votre saisie est gardée. Seuls ces 3 champs sont écrits ; les photos et le lien vers l\'équipement ne sont pas touchés.</p>'
           + bas(g.btn('Écrire 3 changements', 'P6_EtageSucces.dc.html', True, None, w=200), g.btn('Revenir à la saisie', 'P6_FicheSaisie.dc.html', w=180)))
    return page_fiche('Relire avant d\'écrire', 'Modifier CHJ/A/08/09/EXTIN02', 'relecture : rien n\'est encore écrit',
                      formulaire(SAISIE, changes={'statut', 'expire', 'controle'}, fige=True), col, 'Relecture des changements', 'EXTIN02', FAIT_E2, TECH_E2)

def p_fiche_conflit():
    k = K()
    alerte = (f'<div role="alert" style="padding: 10px 12px; border: 2px solid {k["Encre"]}; font-size: 13px; line-height: 18px">'
              f'<div style="display: flex; align-items: center; gap: 8px; font-weight: 600">{ico("alerte", k["Encre"], 16)}Rien n\'a été écrit</div>'
              '<p style="margin: 4px 0 0">Cette fiche a été modifiée dans la liste pendant votre saisie, le ‹ date relue › par ‹ personne relue ›. '
              'La colonne Avant montre la fiche relue le ‹ date, heure › ; vos saisies sont gardées.</p></div>')
    refus = (f'<div style="margin-top: 14px; padding: 10px 12px; border: 1px dashed {k["Bouton"]}; font-size: 13px; line-height: 18px">'
             f'<div style="font-size: 11px; color: {k["Encre2"]}; margin-bottom: 4px">Autre cas, même place : écriture refusée</div>'
             f'<div style="display: flex; align-items: center; gap: 8px; font-weight: 600">{ico("alerte", k["Encre"], 16)}Rien n\'a été écrit</div>'
             '<p style="margin: 4px 0 0">SharePoint a refusé l\'écriture : ‹ message de SharePoint ›. Vos saisies sont gardées. Un compte désigné dans MIHA doit aussi avoir '
             'le droit de modifier la liste Helora - Extincteurs.</p>'
             f'<div style="margin-top: 8px; display: flex; gap: 8px">{g.btn("Écrire de nouveau", "#", w=150)}</div></div>')
    col = (alerte + h3('Relu le ‹ date, heure › · ce qui changera') + tableau_avant_apres([('Statut encodé', '‹ valeur relue ›', 'Ok'), ('Expiré', '‹ valeur relue ›', 'Non'), ('Date du dernier contrôle', '‹ valeur relue ›', '12/12/2026')],
                                                                                    'Avant (relu)', 'Votre saisie')
           + refus + bas(g.btn(f'Relire · {len(CHG)} changements', 'P6_FicheRelire.dc.html', True, None, w=230), g.btn('Annuler', 'P6_EtageFiche.dc.html', w=100)))
    return page_fiche('Conflit : fiche modifiée pendant la saisie', 'Modifier CHJ/A/08/09/EXTIN02', 'rien n\'a été écrit · vos saisies sont gardées',
                      formulaire(SAISIE, changes={'statut', 'expire', 'controle'}), col, 'Écriture non faite', 'EXTIN02',
                      'Rien n\'a été écrit : la fiche a changé pendant la saisie', 'fiche relue · vos saisies sont gardées', True)

V_AJ = {'etage': 'A/N08 · 8e étage', 'local': '002 · sas', 'code': 'CHJ/A/08/02/EXTIN04', 'type': None, 'souscat': None, 'statut': None, 'expire': None, 'etat': None,
        'benor': None, 'cartouche': None, 'controle': '', 'installation': '', 'peremption': '', 'commentaire': '',
        'code_note': 'Proposé : numéro suivant de l\'étage A/N08 (pris : EXTIN01, 02, 03, local 009). Vous pouvez le changer.'}
# exemple de saisie complète pour la relecture de l'ajout
V_AJ_OK = dict(V_AJ, type='Poudre', souscat='Standard', statut='Ok', expire='Non', controle='12/12/2026', code_note='Proposé : numéro suivant de l\'étage A/N08.')
FAIT_AJ = 'Nouvelle fiche dans Helora - Extincteurs'
TECH_AJ = f'étage A/N08 lu le {LU} · rien n\'est choisi à votre place'
REQ_AJ = {'etage', 'local', 'code', 'type', 'statut'}
LIB = {'etage': 'Étage', 'local': 'Local', 'code': 'Code', 'type': 'Type', 'souscat': 'Sous-catégorie', 'statut': 'Statut encodé', 'expire': 'Expiré', 'etat': 'État physique',
       'benor': 'Benor', 'cartouche': 'Cartouche', 'controle': 'Dernier contrôle', 'installation': 'Installation', 'peremption': 'Péremption', 'commentaire': 'Commentaire'}

def ligne_val(champ_, val, err=False):
    k = K()
    return (f'<div style="display: flex; align-items: baseline; gap: 8px; padding: 4px 0; border-top: 1px solid {k["Trait"]}; font-size: 13px; line-height: 18px">'
            f'<span style="width: 132px; flex-shrink: 0; color: {k["Encre2"]}">{champ_}</span><b style="min-width: 0; overflow-wrap: anywhere; font-weight: 600">{val}</b>'
            + (f'<span style="margin-left: auto; flex-shrink: 0">{ico("alerte", k["Encre"], 16)}</span>' if err else '') + '</div>')

def valeurs_ajout(v, erreurs=()):
    """« Ce qui sera écrit » d'un ajout : chaque champ renseigné, puis les autres, écrits vides (décisions 4 et 5)."""
    k = K()
    ecrit = [(c, {'etage': 'CHJ/A/N08', 'local': v['local']}.get(c, v.get(c))) for c in LIB if v.get(c)]
    vides = [LIB[c] for c in LIB if not v.get(c)]
    return (f'<div style="display: flex; gap: 8px; padding: 4px 0; font-size: 11px; color: {k["Encre2"]}"><span style="width: 132px">Champ</span><span>Valeur</span></div>'
            + ''.join(ligne_val(LIB[c], val, c in erreurs) for c, val in ecrit)
            + (f'<p style="margin: 6px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Écrits vides (non renseigné) : {", ".join(vides).lower().capitalize()}.</p>' if vides else ''))

def est_ce_un_deux():
    k = K()
    return (h3('Avant d\'ajouter, est-ce l\'un d\'eux ?')
            + f'<p style="margin: 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Fiches du local 002 : aucune. Disparu de l\'étage : CHJ/A/08/09/EXTIN03 (local 009, fiche d\'essai). '
              'Si c\'est l\'un d\'eux, sa fiche existe déjà : « Modifier la fiche ».</p>')

def p_fiche_ajout():
    k = K()
    col = (g.titre('Ce qui sera écrit', 'liste') + valeurs_ajout(V_AJ)
           + h3('À compléter') + a_relire(['Type et statut encodé : obligatoires, aucun n\'est choisi d\'office.'])
           + est_ce_un_deux()
           + bas(g.btn('Relire l\'ajout', '#', False, None, True, w=150), g.btn('Annuler', 'P6_EtageLocal.dc.html', w=100),
                 f'<span style="align-self: center; font-size: 13px; color: {k["Encre2"]}">type et statut à choisir</span>'))
    return page_fiche('Ajouter un extincteur', 'Ajouter un extincteur', 'CHJ · bloc A · étage A/N08 · local 002 sas',
                      formulaire(V_AJ, 'ajout', req=REQ_AJ), col, 'Ajout', 'Ajout', FAIT_AJ, TECH_AJ)

def p_fiche_ajout_erreur():
    k = K()
    v = dict(V_AJ, code='CHJ/A/08/09/EXTIN02', type='Poudre', souscat='Standard', statut='Ok', cartouche='Illisible', peremption='31/02/2027',
             code_note='Pris par la fiche CO2 du local 009 (Nok, expiré).')
    err = {'code': 'Code déjà pris', 'peremption': '31/02/2027 n\'existe pas'}
    col = (g.titre('Ce qui sera écrit', 'liste') + valeurs_ajout(v, err)
           + f'<p style="margin: 6px 0 0; display: flex; gap: 8px; font-size: 13px; line-height: 18px; font-weight: 600">{ico("alerte", k["Encre"], 16)}À corriger · 2 : code déjà pris, date impossible (format : question 3).</p>'
           + h3('À relire · 2') + a_relire(['Ok avec cartouche illisible : statut et défaut se contredisent ; MIHA ne corrige rien.',
                                             f'Le code porte « 09 », le local choisi est 002. <a href="#" style="color: {k["AccentTexte"]}">Reprendre le code proposé</a>'])
           + bas(g.btn('Relire l\'ajout', '#', False, None, True, w=150), g.btn('Annuler', 'P6_EtageLocal.dc.html', w=100),
                 f'<span style="align-self: center; font-size: 13px; color: {k["Encre2"]}">2 points à corriger</span>'))
    return page_fiche('Ajouter un extincteur : erreurs (exemple)', 'Ajouter un extincteur', 'CHJ · bloc A · étage A/N08 · local 002 sas',
                      formulaire(v, 'ajout', changes=set(), erreurs=err, req=REQ_AJ), col, 'Ajout', 'Ajout', FAIT_AJ, TECH_AJ)

def p_fiche_ajout_relire():
    k = K()
    col = (g.titre('Relire avant d\'ajouter', 'liste', 'Étage A/N08 lu le ' + LU + ' ; la saisie est figée.')
           + valeurs_ajout(V_AJ_OK)
           + f'<p style="margin: 12px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">« Ajouter » relit d\'abord les codes de l\'étage dans Helora - Extincteurs. '
             'Si ce code a été pris entre-temps, rien n\'est écrit et votre saisie est gardée. Pendant l\'écriture, le bouton devient « Écriture… » et ne se clique plus.</p>'
           + bas(g.btn('Ajouter CHJ/A/08/02/EXTIN04', 'P6_LocalAjoute.dc.html', True, None, w=230), g.btn('Revenir à la saisie', 'P6_FicheAjout.dc.html', w=170)))
    return page_fiche('Relire avant d\'ajouter (exemple)', 'Ajouter un extincteur', 'relecture : rien n\'est encore écrit',
                      formulaire(V_AJ_OK, 'ajout', fige=True, req=REQ_AJ), col, 'Relecture de l\'ajout', 'Ajout', FAIT_AJ, TECH_AJ)

def p_fiche_deplacer():
    k = K()
    e1 = N08['EXTIN01']
    v = {'etage': 'A/N08 · 8e étage', 'local': '011 · couloir vestiaire', 'code': 'CHJ/A/08/09/EXTIN01', 'type': e1['type'], 'souscat': e1['souscat'], 'statut': e1['statut'],
         'expire': e1['expire'], 'etat': e1['etat'], 'benor': e1['benor'], 'cartouche': e1['cartouche'], 'controle': '', 'installation': '', 'peremption': '', 'commentaire': '',
         'code_note': f'Code actuel gardé. <a href="#" style="margin-left: 6px; color: {k["AccentTexte"]}">Reprendre le code proposé : CHJ/A/08/11/EXTIN01</a>'}
    col = (g.titre('Ce qui changera · 1', 'liste') + ligne_chg('Local', '009 · couloir', '011 · couloir vestiaire')
           + f'<p style="margin: 6px 0 0; font-size: 13px; line-height: 18px; color: {k["Encre2"]}">Même étage : la fiche reste rangée à A/N08. Un autre étage la rangerait au nouvel étage.</p>'
           + h3('À relire · 1') + a_relire(['Le code porte « 09 », le local choisi est 011. MIHA ne réécrit pas le code : gardez-le s\'il est écrit sur l\'appareil, '
                                            'ou reprenez le code proposé (même numéro, seul le local change ; question 13).'])
           + f'<div style="margin-top: 14px; padding: 10px 12px; border: 1px dashed {k["Bouton"]}; font-size: 13px; line-height: 18px">'
             f'<div style="font-size: 11px; color: {k["Encre2"]}; margin-bottom: 4px">Même avertissement à l\'ouverture d\'une fiche déjà en écart</div>'
             'CHJ/Ch/-1/08/EXTIN02 : le code dit l\'étage -1, la fiche est rangée à CHJ/CH/N03 ; MIHA la montre à N03 et ne corrige rien sans vous.</div>'
           + bas(g.btn('Relire · 1 changement', '#', True, None, w=200), g.btn('Annuler', '#', w=110)))
    return page_fiche('Changer le local d\'un extincteur (exemple)', 'Modifier CHJ/A/08/09/EXTIN01', 'CO2 · Standard · local 009 couloir · étage A/N08',
                      formulaire(v, changes={'local'}), col, 'Changement de local', 'EXTIN01', f'Fiche CHJ/A/08/09/EXTIN01 lue le {LU}', TECH_E2)

# ------------------------------------------------------------------ planches de l'étage
def p_etage_fiche():
    return page_etage('Étage CHJ/A/N08, fiche modifiable', pan_fiche(True), 'Fiche de l\'extincteur')

def p_etage_lecture():
    k = K()
    out = page_etage('Étage CHJ/A/N08, consultation', pan_fiche(False), 'Fiche de l\'extincteur', droite=RESERVE, ic_droite='cadenas')
    return out

def p_local_ajoute():
    return page_etage('Étage CHJ/A/N08, après l\'ajout (exemple)',
                      pan_local('002', 'sas', 1, msg='CHJ/A/08/02/EXTIN04 ajoutée dans MIHA le 13/12/2026 à 21 h 12 (exemple). Chiffres de l\'étage, de la coupe, du pôle et de l\'accueil refaits.',
                                fiches=[NOUVELLE]), 'Local 002', mode='tous', sel='002', ajoute=True)

def p_etage_local():
    return page_etage('Étage CHJ/A/N08, ajouter dans un local', pan_local('002', 'sas', 0), 'Local 002', mode='tous', sel='002')

def p_etage_succes():
    return page_etage('Étage CHJ/A/N08, après l\'écriture',
                      pan_fiche(True, apres=True, msg='CHJ/A/08/09/EXTIN02 modifiée dans MIHA : 3 changements, le 13/12/2026 à 21 h 05 (exemple). Étage, coupe, pôle, accueil recalculés.'),
                      'Fiche de l\'extincteur', apres=True)

def liens6(html):
    for a, b in (('P5_EtageFiche.dc.html', 'P6_EtageFiche.dc.html'), ('P3_', 'P5_'), ('P4_', 'P5_')):
        html = html.replace(a, b)
    return html

# ------------------------------------------------------------------ écriture et canevas (page « Proposition 6 »)
PLANCHES = [
    ('P6_EtageFiche', p_etage_fiche, S, 'Étage · fiche, « Modifier la fiche » (personne désignée)'),
    ('P6_EtageLecture', p_etage_lecture, S, 'Étage · même fiche, personne non désignée'),
    ('P6_EtageLocal', p_etage_local, S, 'Étage · local sans fiche, « Ajouter un extincteur »'),
    ('P6_FicheSaisie', p_fiche_saisie, S, 'Modifier · saisie, ce qui changera (exemple)'),
    ('P6_FicheRelire', p_fiche_relire, S, 'Modifier · relire avant d\'écrire'),
    ('P6_FicheConflit', p_fiche_conflit, S, 'Modifier · fiche changée pendant la saisie ; refus de SharePoint'),
    ('P6_FicheAjout', p_fiche_ajout, S, 'Ajouter · code proposé, rien choisi d\'office'),
    ('P6_FicheAjoutErreur', p_fiche_ajout_erreur, S, 'Ajouter · code déjà pris, date impossible (exemple)'),
    ('P6_FicheAjoutRelire', p_fiche_ajout_relire, S, 'Ajouter · relire avant d\'ajouter (exemple)'),
    ('P6_LocalAjoute', p_local_ajoute, S, 'Ajouter · retour au local après l\'ajout (exemple)'),
    ('P6_FicheDeplacer', p_fiche_deplacer, S, 'Modifier · changer de local, code gardé ou repris (exemple)'),
    ('P6_EtageSucces', p_etage_succes, C, 'Étage · après l\'écriture (exemple, thème clair)'),
]

def main():
    sortie = []
    for nom, f, theme, _ in PLANCHES:
        g.K = theme
        html = liens6(h.avec(EXT, f))
        for mot in ('à traiter', 'conforme', 'à jour', 'état actuel', 'rien à vérifier', 'MIHA consulte, n\'écrit rien'):
            assert mot not in html, (nom, mot)
        ecrire(nom + '.dc.html', html); sortie.append(nom)
    g.K = S
    W, GA = 1366, 80
    pos = [['P6_EtageFiche', 'P6_EtageLecture', 'P6_EtageLocal'], ['P6_FicheSaisie', 'P6_FicheRelire', 'P6_FicheConflit'],
           ['P6_FicheAjout', 'P6_FicheAjoutErreur', 'P6_FicheAjoutRelire'], ['P6_LocalAjoute', 'P6_FicheDeplacer', 'P6_EtageSucces']]
    TIT = {n: t for n, _, _, t in PLANCHES}
    cpath = os.path.join(P, 'canvas.json')
    c = json.load(open(cpath, encoding='utf-8'))
    if not any(p['id'] == 'p6' for p in c['pages']):
        c['pages'].append({'id': 'p6', 'name': 'Proposition 6 · extincteurs modifiables'})
    for k in list(c['boards']):
        if k.startswith('P6_'): del c['boards'][k]
    ordre = []
    for r, ligne in enumerate(pos):
        for j, nom in enumerate(ligne):
            k = nom + '.dc.html'; ordre.append(k)
            c['boards'][k] = {'x': j * (W + GA), 'y': r * 1008, 'w': W, 'h': 768, 'title': TIT[nom], 'is_interactive': True, 'page': 'p6'}
    c['order'] = [k for k in c['order'] if not k.startswith('P6_')] + ordre
    for k in list(c['notes']):
        if k.startswith('p6_'): del c['notes'][k]
    XN = 3 * (W + GA)
    c['notes'].update({
        'p6_titre': {'x': 0, 'y': -300, 'text': 'Sécurité incendie · proposition 6 : modifier et ajouter un extincteur (tables rondes TR5, arbitrage du 13/12/2026)',
                     'kind': 'title1', 'maxW': 4258, 'page': 'p6'},
        'p6_spec0': {'x': XN, 'y': 0, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p6', 'text':
            "Qui et où :\n- Seules les personnes désignées voient « Modifier la fiche » et « Ajouter un extincteur » ; les autres voient l'étage comme aujourd'hui, bandeau « Lecture seule : modification réservée ».\n"
            "- La désignation ne remplace pas le droit SharePoint : un désigné sans droit d'écrire dans la liste est refusé à l'écriture, et rien n'est écrit.\n"
            "- Plans d'évacuation, hydrants et détection restent en consultation. Pas de suppression : un extincteur retiré passe à « Disparu » (question 5).\n"
            "- Accueil, coupe, pôle, site, menu et feuille de tournée : nouveaux bandeaux (décision 12), non redessinés en P6. Non montrés : volet d'un local vu par un non-désigné, local qui a déjà des fiches."},
        'p6_spec1': {'x': XN, 'y': 1008, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p6', 'text':
            "Saisir, relire, écrire :\n- Un écran à part (l'étage est déjà plein). Toute la fiche se modifie, sauf les photos (dans SharePoint).\n"
            "- « Relire » montre chaque champ avant et après ; « Écrire » relit d'abord la fiche : si quelqu'un l'a changée, rien n'est écrit et la saisie est gardée. Pendant l'écriture, le bouton devient « Écriture… ».\n"
            "- Retour à l'étage sans attendre une nouvelle lecture ; les chiffres de l'étage, de la coupe, du pôle et de l'accueil sont refaits. Saisies, heures et dates d'écriture montrées : des exemples."},
        'p6_spec2': {'x': XN, 'y': 2016, 'w': 460, 'size': 's', 'fill': 'teal', 'page': 'p6', 'text':
            "Ajouter :\n- Étage, local et code pré-remplis ; rien d'autre n'est choisi à la place de la personne ; un choix vide s'écrit « non renseigné ». Type et statut obligatoires (question 4).\n"
            "- Code proposé : numéro suivant de l'étage, pratique relevée sur 56 étages sur 64 (question 2).\n"
            "- Bloquant : code déjà pris, forme du code ; date impossible, selon le format retenu (question 3). À relire, sans blocage : statut et défauts qui se contredisent, code et local qui ne se correspondent plus.\n"
            "- « À vérifier » est aussi une valeur du type dans la liste ; elle est expliquée dans « Sources et définitions »."},
        'p6_spec3': {'x': XN, 'y': 3024, 'w': 520, 'size': 's', 'fill': 'teal', 'page': 'p6', 'text':
            "Questions pour Anand (B = bloque le code) :\n"
            "1. B. Qui sont les personnes désignées (noms, adresses) ? Liste dans l'appli ou dans une liste « MIHA - Paramètres » ? Faut-il aussi réserver à elles le droit d'écrire dans la liste SharePoint ?\n"
            "2. B. Vous avez répondu « numéro suivant du local » ; les fiches sont numérotées par étage (56 étages sur 64). Lequel retenir ?\n"
            "3. B. Format des dates (jj/mm/aaaa ?) ; la date « Faite le » de la tournée va-t-elle dans « Date dernier contrôle » ?\n"
            "4. Type et statut obligatoires à l'ajout ?\n"
            "5. Un appareil retiré : « Disparu », ou une autre valeur ? Un appareil remplacé : même fiche, ou nouvelle fiche ?\n"
            "6. Le code est-il écrit sur l'appareil ?\n"
            "7. Les 2 fiches Ch codées -1 : étage -1 ou N03 ?\n"
            "8. L'historique des versions est-il actif sur la liste ?\n"
            "9. Accord pour les essais sur une fiche d'essai que vous supprimez ensuite ; la fiche 560 est-elle un vrai appareil disparu ?\n"
            "10. Ajout à CHJ seulement pour commencer ?\n"
            "11. Pour reporter une tournée : un bouton « Écrire et passer à la fiche suivante » ?\n"
            "12. Code des étages N01b et N02b (bloc N) ?\n"
            "13. Changer de local dans le même étage : garder le numéro (CHJ/A/08/11/EXTIN01) ?"},
    })
    c['launch'] = {'view': 'canvas', 'page': 'p6'}
    json.dump(c, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('proposition 6 :', len(sortie), 'planches ; canevas :', len(c['boards']), 'planches,', [p['name'] for p in c['pages']])

if __name__ == '__main__':
    main()
