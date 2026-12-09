"""Rend les états de maquette_A.html en PNG 1366 x 768 (Playwright, Chromium), relève les erreurs de console,
vérifie les débordements de texte et un parcours clavier. Usage : python3 rounds/T19/A/rendu_a.py [filtre]"""
import os, sys
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = 'file://' + os.path.join(ICI, 'maquette_A.html')
ETATS = [  # version 2 (tour 2) ; les PNG A1 à A9 sans préfixe sont ceux de la version 1 (maquette_A_v1.html)
    ('v2_A1_remplissage_groupe_sombre.png', ''),
    ('v2_A1c_remplissage_groupe_chm_egal_con.png', '?chm=con'),
    ('v2_A2_remplissage_jolimont_sombre.png', '?site=CHJ'),
    ('v2_A3_remplissage_kennedy_sombre.png', '?site=KEN'),
    ('v2_A4_remplissage_champs_x_sites.png', '?mode=matrice'),
    ('v2_A5_la_regle_v2.png', '?def'),
    ('v2_A6_donnees_a_verifier.png', '?defauts'),
    ('v2_A6c_donnees_a_verifier_chm_egal_con.png', '?defauts&chm=con'),
    ('v2_A7_risques_groupe_sombre.png', '?vue=risques'),
    ('v2_A8_risques_jolimont_pkg_hors_coupe.png', '?vue=risques&site=CHJ'),
    ('v2_A8c_risques_constantinople_chm_egal_con.png', '?vue=risques&site=CHM&chm=con'),
    ('v2_A9_risques_chm_hors_liste.png', '?vue=risques&site=CHM'),
    ('v2_A1b_remplissage_groupe_clair.png', '?clair'),
]
# éléments dont le texte ne doit être ni coupé ni débordant
DEBORD = """() => {const out=[];document.querySelectorAll('.l1,.l2,.fr>div,.mr>div,.dh .meta,.pied span,.df .x,.df .a,.doc p,.ind .d,.kp .s,.hero .f div,.nb,.btn,.ong button').forEach(e=>{
 if(e.offsetParent===null)return; if(e.scrollWidth>e.clientWidth+1)out.push((e.className||e.tagName)+' : '+e.textContent.slice(0,60));});
 const vp=document.querySelectorAll('#droite .doc');vp.forEach(d=>{if(d.scrollHeight>d.clientHeight+1)out.push('doc coupé en bas : '+(d.scrollHeight-d.clientHeight)+' px');});
 document.querySelectorAll('.pan').forEach(p=>{if(p.hidden)return;const r=p.getBoundingClientRect();p.querySelectorAll('*').forEach(c=>{const q=c.getBoundingClientRect();
  if(q.height&&q.bottom>r.bottom+1&&c.children.length===0&&c.textContent.trim())out.push('sort du panneau '+p.id+' : '+c.textContent.slice(0,40));});});
 return out;}"""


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
            deb = pg.evaluate(DEBORD)
            pg.screenshot(path=os.path.join(ICI, nom))
            print(nom, errs or 'ok', '| débordements :', deb or 'aucun')
            pg.close()
        # parcours : clic sur Jolimont, puis Échap ; clavier jusqu'à la ligne Lobbes et Entrée
        pg = b.new_page(viewport={'width': 1366, 'height': 768})
        pg.goto(PAGE)
        pg.click('#gauche .hr[data-s="CHJ"]')
        t = pg.locator('#droite h2').inner_text()
        pg.keyboard.press('Escape')
        t2 = pg.locator('#droite h2').inner_text()
        print('clic Jolimont ->', t, '; Échap ->', t2)
        pg.goto(PAGE)
        pas, nomf = 0, ''
        while pas < 40:
            pg.keyboard.press('Tab'); pas += 1
            nomf = pg.evaluate("document.activeElement.getAttribute('aria-label')||document.activeElement.textContent")
            if nomf and nomf.startswith('Lobbes'):
                break
        pg.keyboard.press('Enter')
        print('clavier :', pas, 'tabulations jusqu\'à', repr(nomf[:60]), '-> détail', pg.locator('#droite h2').inner_text(),
              '| focus garde :', pg.evaluate("document.activeElement.dataset.s"))
        b.close()


if __name__ == '__main__':
    main()
