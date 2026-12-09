"""Rend les états de maquette_B.html en PNG 1366 x 768 (Playwright, Chromium), relève les erreurs de console,
puis rejoue les interactions à la souris et au clavier. Usage : python3 rounds/T19/B/rendu_b.py [filtre]"""
import os, sys
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = 'file://' + os.path.join(ICI, 'maquette_B.html')
ETATS = [
    ('B1_groupe_sombre.png', ''),
    ('B1b_groupe_clair.png', '?clair'),
    ('B2_jolimont_blocs_sombre.png', '?site=CHJ'),
    ('B2b_jolimont_blocs_clair.png', '?site=CHJ&clair'),
    ('B3_site_vide_buissonnets_sombre.png', '?site=BUI'),
    ('B4_jolimont_services_sombre.png', '?site=CHJ&onglet=services'),
    ('B4b_tubize_services_sombre.png', '?site=CHT&onglet=services'),
    ('B4c_warquignies_services_vide.png', '?site=CHW&onglet=services'),
    ('B5_kennedy_remplissage_sombre.png', '?site=KEN&onglet=remplissage'),
    ('B6_jolimont_changements_sombre.png', '?site=CHJ&onglet=changements'),
    ('B7_risque_amiante_sombre.png', '?site=CHJ&risque=amiante'),
    ('B7b_risque_rf_clair.png', '?site=CHJ&risque=rf&clair'),
    ('B8_methode_sombre.png', '?methode'),
    ('B9_chargement_sombre.png', '?etat=chargement'),
    ('B9b_heloise_non_lu_sombre.png', '?erreur=heloise'),
    ('B10_point_entree_choix_du_pole.png', '?ecran=pole'),
    ('B10b_nivelles_blocs_sombre.png', '?site=CHN'),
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
        # souris : groupe -> Jolimont -> bloc A -> Échap
        pg.click('.hr[data-s="CHJ"]')
        nb = pg.locator('#blst .br').count()
        pg.click('#blst .br[data-b="A"]')
        t = pg.locator('#toast').inner_text()
        pg.click('#blst .br[data-b="PKG"]')
        t2 = pg.locator('#toast').inner_text()
        pg.keyboard.press('Escape')
        g = pg.locator('#droite h2').inner_text()
        print('souris : Jolimont ->', nb, 'blocs ; bloc A ->', t, '; PKG ->', t2, '; Échap ->', g, errs or 'ok')
        # risque depuis le groupe : Amiante -> Jolimont filtré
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
        pg.screenshot(path=os.path.join(ICI, 'B11_clavier_kennedy_focus.png'))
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
        # tailles de cible (WCAG 2.5.8) : plus petite cible cliquable
        pg.goto(PAGE + '?site=CHJ')
        tailles = pg.evaluate("""[...document.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),e.textContent.trim().slice(0,20)||e.getAttribute('aria-label')]}).sort((a,b)=>Math.min(a[0],a[1])-Math.min(b[0],b[1])).slice(0,3)""")
        print('plus petites cibles :', tailles)
        b.close()


if __name__ == '__main__':
    main()
