"""Rend les états de maquette_A.html en PNG 1366 x 768 (Playwright, Chromium) et relève les erreurs de console.
Usage : python3 rounds/T18/A/rendu_a.py [filtre]"""
import os, sys
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = 'file://' + os.path.join(ICI, 'maquette_A.html')
ETATS = [  # version 2 (tour 2) ; les PNG A1 à A9 sans préfixe sont ceux de la version 1
    ('v2_A1_pilotage_sombre.png', ''),
    ('v2_A2_pilotage_jolimont_sombre.png', '?site=CHJ'),
    ('v2_A2b_pilotage_jolimont_clair.png', '?site=CHJ&clair'),
    ('v2_A2c_points_attention_D.png', '?regle=D'),
    ('v2_A3_vue_projet_000021_sombre.png', '?site=CHJ&projet=000021'),
    ('v2_A3b_vue_projet_000021_fictif.png', '?site=CHJ&projet=000021&fictif'),
    ('v2_A3c_depuis_planning_000210_dates.png', '?projet=000210&depuis=planning'),
    ('v2_A3d_depuis_planning_000074_dates_clair.png', '?projet=000074&depuis=planning&clair'),
    ('v2_A3f_depuis_planning_kennedy_projet_filtre.png', '?projet=000210&depuis=planning&pl=site:KEN;phase:Projet'),
    ('v2_A3e_justificatifs_000033_clair.png', '?site=CHJ&projet=000033&onglet=justif&clair'),
    ('v2_A4_mise_a_jour_000021.png', '?site=CHJ&projet=000021&maj'),
    ('v2_A4b_depot_justificatif_direction.png', '?site=KEN&projet=000208&role=direction&depot'),
    ('v2_A5_parametres_points_attention_admin.png', '?ecran=parametres&role=admin'),
    ('v2_A5b_parametres_journal_admin_clair.png', '?ecran=parametres&groupe=journal&role=admin&clair'),
    ('v2_A5c_parametres_suivi_planning_lecture_seule.png', '?ecran=parametres&groupe=suivi&role=direction'),
    ('v2_A6_export_ouvert.png', '?export'),
    ('v2_A6b_export_en_cours.png', '?export=cours'),
    ('v2_A6c_export_pret.png', '?export=pret'),
    ('v2_A6d_export_a_verifier.png', '?export=verifier'),
    ('v2_A6e_export_erreur_clair.png', '?export=erreur&clair'),
    ('v2_A7_etat_chargement.png', '?etat=chargement'),
    ('v2_A7b_etat_erreur_justificatifs.png', '?site=CHJ&projet=000021&onglet=justif&etat=erreur'),
    ('v2_A8_direction_lecture_seule_000208.png', '?site=KEN&projet=000208&role=direction'),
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
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(ICI, nom))
            print(nom, errs or 'ok')
            pg.close()
        # contrôle d'interaction : clic sur Jolimont puis sur 000021, depuis l'état sans sélection
        pg = b.new_page(viewport={'width': 1366, 'height': 768})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(PAGE)
        pg.click('.hr[data-s="CHJ"]')
        n = pg.locator('#lst .pr').count()
        pg.click('#lst .pr[data-id="000021"]')
        t = pg.locator('.idt h2').inner_text()
        pg.keyboard.press('Escape')
        n2 = pg.locator('#lst .pr').count()
        print('interaction : clic CHJ ->', n, 'projets ; clic 000021 ->', t, '; Échap ->', n2, 'projets', errs or 'ok')
        # retour au planning : exactement l'état d'arrivée (correctif demandé par B)
        for q in ['?projet=000210&depuis=planning', '?projet=000210&depuis=planning&pl=site:KEN;phase:Projet', '?projet=000074&depuis=planning&clair&role=direction']:
            pg.goto(PAGE + q)
            marque = pg.evaluate("[...document.querySelectorAll('.hr.mq')].map(e=>e.dataset.s).join(',')")
            sel = pg.evaluate("[...document.querySelectorAll('.hr.on')].map(e=>e.dataset.s||e.dataset.b||'total').join(',')")
            pg.click('#bret'); pg.wait_for_timeout(300)
            print('retour', q, '->', pg.url.split('/T18/')[1], '| marqué :', marque, '| sélection :', sel or 'aucune')
        # aller-retour réel depuis le planning de B non filtré
        pg.goto('file://' + os.path.join(ICI, '..', 'B', 'planning.html'))
        avant = pg.evaluate("document.body.innerText.match(/(\\d+) projets datés sur/)?.[1]")
        pg.get_by_text('000210', exact=True).first.click(); pg.wait_for_timeout(300)
        url_a = pg.url.split('/T18/')[1]
        pg.click('#bret'); pg.wait_for_timeout(300)
        apres = pg.evaluate("document.body.innerText.match(/(\\d+) projets datés sur/)?.[1]")
        print('aller-retour B -> A -> B :', url_a, '->', pg.url.split('/T18/')[1], '|', avant, 'projets datés avant,', apres, 'après')
        # contrôle clavier : Tab jusqu'à la ligne Kennedy, Entrée, le focus reste sur la ligne
        pg.goto(PAGE)
        pas = 0
        while pas < 60:
            pg.keyboard.press('Tab'); pas += 1
            if pg.evaluate("document.activeElement && document.activeElement.dataset && document.activeElement.dataset.s") == 'KEN':
                break
        pg.keyboard.press('Enter')
        n3 = pg.locator('#lst .pr').count()
        foc = pg.evaluate("document.activeElement.dataset.s")
        pg.screenshot(path=os.path.join(ICI, 'v2_A9_clavier_kennedy_focus.png'))
        print('clavier :', pas, 'tabulations jusqu\'à Kennedy ; Entrée ->', n3, 'projets ; focus sur', foc)
        b.close()


if __name__ == '__main__':
    main()
