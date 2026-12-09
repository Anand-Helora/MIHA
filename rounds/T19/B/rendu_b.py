"""Rend les états de maquette_B.html en PNG 1366 x 768 (Playwright, Chromium), relève les erreurs de console,
puis rejoue les interactions à la souris et au clavier. Usage : python3 rounds/T19/B/rendu_b.py [filtre]"""
import os, sys
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = 'file://' + os.path.join(ICI, 'maquette_B.html')
ETATS = [  # version 2 (tour 2) ; les PNG B1 à B11 sans préfixe sont ceux de la version 1
    ('v2_B1_groupe_sombre.png', ''),
    ('v2_B1b_groupe_clair.png', '?clair'),
    ('v2_B2_jolimont_blocs_sombre.png', '?site=CHJ'),
    ('v2_B2b_jolimont_blocs_clair.png', '?site=CHJ&clair'),
    ('v2_B2c_jolimont_bloc_A_etages_sombre.png', '?site=CHJ&bloc=A'),
    ('v2_B2d_jolimont_bloc_PKG_hors_BU_sombre.png', '?site=CHJ&bloc=PKG'),
    ('v2_B3_site_vide_buissonnets_sombre.png', '?site=BUI'),
    ('v2_B3b_site_vide_hotel_du_nord_sombre.png', '?site=HDN'),
    ('v2_B4_jolimont_services_sombre.png', '?site=CHJ&onglet=services'),
    ('v2_B5_jolimont_remplissage_sombre.png', '?site=CHJ&onglet=remplissage'),
    ('v2_B5b_kennedy_remplissage_sombre.png', '?site=KEN&onglet=remplissage'),
    ('v2_B6_jolimont_changements_sombre.png', '?site=CHJ&onglet=changements'),
    ('v2_B7_risque_amiante_sombre.png', '?site=CHJ&risque=amiante'),
    ('v2_B8_methode_sombre.png', '?methode'),
    ('v2_B8b_donnees_a_verifier_sombre.png', '?verifier'),
    ('v2_B9_recalcul_lecture_admin_sombre.png', '?role=admin&etat=recalcul&lues=14'),
    ('v2_B9b_recalcul_ecriture_admin_sombre.png', '?role=admin&etat=ecriture&ecrits=120'),
    ('v2_B9c_recalcul_flux_admin_sombre.png', '?role=admin&etat=flux'),
    ('v2_B9d_jamais_calcule_admin_sombre.png', '?role=admin&etat=jamais'),
    ('v2_B9e_jamais_calcule_lecteur_clair.png', '?etat=jamais&clair'),
    ('v2_B9f_heloise_non_lu_sombre.png', '?erreur=heloise'),
    ('v2_B10_point_entree_choix_du_pole.png', '?ecran=pole'),
    ('v2_B12_constantinople_blocs_sombre.png', '?site=CHM'),
    ('v2_B12b_constantinople_bloc_T_etages_clair.png', '?site=CHM&bloc=T&clair'),
    ('v2_B12c_avant_reponse_chm_hors_liste_sombre.png', '?site=CHM&chm=hors'),
]


def main():
    filtre = sys.argv[1] if len(sys.argv) > 1 else ''
    with sync_playwright() as p:
        b = p.chromium.launch()
        for nom, q in ETATS:
            if filtre and filtre not in nom:
                continue
            pg = b.new_page(viewport={'width': 1366, 'height': 768})
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.goto(PAGE + q)
            pg.wait_for_timeout(250)
            # débordements de texte : un élément dont le contenu dépasse sa boîte sans points de suspension
            over = pg.evaluate("""[...document.querySelectorAll('#ct *')].filter(e=>e.offsetParent&&e.children.length===0&&
              e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).textOverflow!=='ellipsis'&&getComputedStyle(e).overflow!=='visible').map(e=>e.textContent.slice(0,40))""")
            pg.screenshot(path=os.path.join(ICI, nom))
            print(nom, errs or 'ok', '| débordements :', over or 'aucun')
            pg.close()
        if filtre:
            b.close()
            return
        pg = b.new_page(viewport={'width': 1366, 'height': 768})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(PAGE)
        # souris : groupe -> Jolimont -> bloc A (étages) -> étage N00 -> coupe -> Échap -> Échap ; PKG
        pg.click('.hr[data-s="CHJ"]')
        nb = pg.locator('#blst .br').count()
        pg.click('#blst .br[data-b="A"]')
        ne = pg.locator('#elst .br').count()
        pg.click('#elst .br[data-e="N00"]')
        t = pg.locator('#toast').inner_text()
        pg.click('#bcoupe2')
        t2 = pg.locator('#toast').inner_text()
        pg.keyboard.press('Escape')
        nb2 = pg.locator('#blst .br').count()
        pg.click('#blst .br[data-b="PKG"]')
        pkg = pg.locator('#droite .empty b').first.inner_text()
        pg.keyboard.press('Escape'); pg.keyboard.press('Escape')
        g = pg.locator('#droite h2').inner_text()
        print('souris : Jolimont ->', nb, 'blocs ; bloc A ->', ne, 'étages ; N00 ->', t, '| coupe ->', t2, '| Échap ->', nb2, 'blocs ; PKG ->', pkg, '; Échap x2 ->', g, errs or 'ok')
        pg.goto(PAGE + '?site=CHM&bloc=A')
        pg.click('#elst .br[data-e="N00"]')
        print('Constantinople, bloc A, N00 ->', pg.locator('#toast').inner_text())
        # risque depuis le groupe : Amiante -> Jolimont filtré
        pg.goto(PAGE)
        pg.click('.rg[data-r="amiante"]')
        print('risque amiante ->', pg.locator('#droite h2').inner_text(), [x.inner_text().split('\n')[0] for x in pg.locator('#blst .br').all()])
        # site vide : déplier, clic sur Les Buissonnets
        pg.goto(PAGE)
        pg.click('#bautres')
        pg.click('.hr[data-s="BUI"]')
        print('site vide ->', pg.locator('#droite h3').first.inner_text())
        # clavier : Tab jusqu'à Kennedy, Entrée, onglets, Échap
        pg.goto(PAGE)
        pas = 0
        while pas < 60:
            pg.keyboard.press('Tab'); pas += 1
            if pg.evaluate("document.activeElement && document.activeElement.dataset && document.activeElement.dataset.s") == 'KEN':
                break
        pg.keyboard.press('Enter')
        foc = pg.evaluate("document.activeElement.dataset.s")
        titre = pg.locator('#droite h2').inner_text()
        pg.screenshot(path=os.path.join(ICI, 'v2_B11_clavier_kennedy_focus.png'))
        pg.keyboard.press('Escape')
        print('clavier :', pas, 'tabulations jusqu\'à Kennedy ; Entrée ->', titre, '; focus sur', foc, '; Échap ->', pg.locator('#droite h2').inner_text())
        # point d'entrée : tuile du choix du pôle -> tableau de bord
        pg.goto(PAGE + '?ecran=pole')
        pg.click('#btdb')
        print('point d\'entrée : tuile ->', pg.locator('#titre').inner_text(), '; fil :', pg.locator('#fil').inner_text().replace('\n', ' '))
        # rail : sous-entrée Tableau de bord depuis le choix du pôle
        pg.goto(PAGE + '?ecran=pole')
        pg.click('#rail [data-rail="tdb"]')
        print('rail : sous-entrée ->', pg.locator('#titre').inner_text())
        # remplissage : mêmes nombres que le calcul de l'équipe A (rounds/T19/A/calcul_a.json)
        import json
        A = json.load(open(os.path.join(ICI, '..', 'A', 'calcul_v2.json'), encoding='utf-8'))
        pg.goto(PAGE)
        B = pg.evaluate("Object.fromEntries([...EXIST.map(c=>[c,[SITE[c].rem.a,SITE[c].rem.amax,SITE[c].rem.D]]),['groupe',[GR.a,GR.amax,GR.D]]])")
        ecarts = [k for k in B if B[k] != [A[k]['v2']['ren'], A[k]['v2']['ren_haut'], A[k]['v2']['app']]]
        Rb = pg.evaluate("Object.fromEntries(GR.rub.map(r=>[r.t,[r.a,r.amax,r.N]]))")
        ecarts += ['rubrique ' + k for k, v in A['rubriques_groupe'].items() if Rb[k] != [v['ren'], v['ren_haut'], v['app']]]
        print('remplissage = calcul v2 de A (calcul_v2.json) :', 'identique pour les 7 sites, le groupe et les 6 rubriques' if not ecarts else 'ÉCARTS ' + str(ecarts), '| groupe', B['groupe'])
        # tailles de cible (WCAG 2.5.8) : plus petite cible cliquable
        pg.goto(PAGE + '?site=CHJ')
        tailles = pg.evaluate("""[...document.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),e.textContent.trim().slice(0,20)||e.getAttribute('aria-label')]}).sort((a,b)=>Math.min(a[0],a[1])-Math.min(b[0],b[1])).slice(0,3)""")
        print('plus petites cibles :', tailles)
        b.close()


if __name__ == '__main__':
    main()
