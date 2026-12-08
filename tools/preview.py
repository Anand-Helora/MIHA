import sys, urllib.parse, html
sys.path.insert(0,'.')
from design import PAL, PAL_SOMBRE, ICO, tuile_svg, rail_svg, ico_svg
from build import SECTIONS, MENU
def uri(s): return "data:image/svg+xml;utf8,"+urllib.parse.quote(s)
def page(sec='locaux', clic=None, anim=True, sombre=False):
    P=PAL_SOMBRE if sombre else PAL
    tiles=[m for m in MENU if m[1]==sec]
    prep=[]
    st=dict(SECTIONS=[s for s in SECTIONS])
    stitle=[s for s in SECTIONS if s[0]==sec][0]
    rail=''.join(f"""<div class=ri style="background:{P['Selection'] if s[0]==sec else 'transparent'}"><img src="{uri(rail_svg(s[2], s[0]==sec, anim, P))}"><span style="color:{P['AccentTexte'] if s[0]==sec else P['Encre']};font-weight:{600 if s[0]==sec else 400}">{html.escape(s[1])}</span></div>""" for s in SECTIONS)
    tl=''.join(f"""<div class=t><span class=tt style="color:{P['Encre'] if m[8] else P['Encre2']}">{html.escape(m[3])}</span><span class=td>{html.escape(m[4] if m[8] else 'Module en préparation')}</span>{'' if m[8] else '<span class=et>En préparation</span>'}<img src="{uri(tuile_svg(m[5], m[2], clic==m[0], anim, m[8], P, 340))}"></div>""" for m in tiles)
    hb=lambda n: f'<img class=hb src="{uri(ico_svg(n,"#FFFFFF",anim))}">'
    return f"""<!doctype html><html><head><meta charset=utf-8><style>
body{{margin:0;width:1366px;height:768px;background:{P['Fond']};font-family:'Segoe UI',system-ui,sans-serif;position:relative;overflow:hidden}}
.h{{height:56px;background:{P['Marque']};display:flex;align-items:center;gap:8px;padding:0 12px 0 16px;color:#fff}}
.sig{{width:28px;height:28px;border:2px solid #fff;border-radius:4px;font:700 14px sans-serif;display:grid;place-items:center}}
.app{{font-weight:600;font-size:20px;width:74px;padding-left:8px}}.fil{{flex:1;color:{P['SurMarque']};font-size:14px}}
.s{{width:300px;height:32px;border-radius:6px;background:#fff;color:#7a8b8e;font-size:14px;display:flex;align-items:center;padding-left:10px;box-sizing:border-box}}
.hb{{width:22px;height:22px;padding:9px}}
.rail{{position:absolute;left:0;top:56px;width:232px;bottom:0;background:{P['Surface']};border-right:1px solid {P['Trait']};padding-top:12px}}
.ri{{height:44px;position:relative;display:flex;align-items:center}}.ri img{{position:absolute;inset:0}}.ri span{{margin-left:56px;font-size:14.5px}}
.ver{{position:absolute;bottom:14px;left:20px;font-size:12px;color:{P['Encre2']}}}
.ti{{position:absolute;left:264px;top:80px;font-size:24px;font-weight:600;color:{P['Encre']}}}
.de{{position:absolute;left:264px;top:120px;font-size:14.5px;color:{P['Encre2']}}}
.g{{position:absolute;left:264px;top:160px;width:1086px;display:grid;grid-template-columns:repeat(3,340px);gap:16px}}
.t{{width:340px;height:144px;background:{P['Surface']};border:1px solid {P['Trait']};border-radius:8px;position:relative;box-sizing:border-box}}
.t img{{position:absolute;inset:-1px}}.tt{{position:absolute;left:24px;top:70px;font-size:17px;font-weight:600;color:{P['Encre']}}}
.td{{position:absolute;left:24px;top:98px;font-size:13px;color:{P['Encre2']};width:272px}}
.et{{position:absolute;right:36px;top:30px;font-size:12px;font-weight:600;color:{P['Encre2']}}}.prep{{position:absolute;left:264px;bottom:28px;font-size:13px;color:{P['Encre2']}}}
</style></head><body>
<div class=h><div class=sig>H</div><div class=app>NoraH</div><div class=fil>Accueil</div><div class=s style="background:{P['Champ']}">Code d'un local, ex. CHJ/A/N00/001</div>{hb('animation')}{hb('soleil' if sombre else 'theme')}</div>
<div class=rail>{rail}<div class=ver>NoraH V3 · Helora BIM Support</div></div>
<div class=ti>{html.escape(stitle[1])}</div><div class=de>{html.escape(stitle[3])}</div>
<div class=g>{tl}</div><div class=prep>{('En préparation : '+', '.join(prep)) if prep else ''}</div></body></html>"""
def icons():
    cells=''.join(f'<div style="display:inline-block;width:110px;text-align:center;margin:10px;font:12px Segoe UI,sans-serif;color:#4A6166"><img style="width:40px;height:40px" src="{uri(ico_svg(k,PAL["Marque"],False))}"><br>{k}</div>' for k in ICO)
    return f'<!doctype html><html><body style="margin:20px;width:1326px;background:#fff">{cells}</body></html>'
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    out='/home/claude/norah/rounds/T3/rendus/'
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1366,'height':768})
        for sec in ['locaux','incendie','entretien']:
            pg.set_content(page(sec)); pg.wait_for_timeout(1500); pg.screenshot(path=out+f'menu_{sec}.png')
        pg.set_content(page('incendie',sombre=True)); pg.wait_for_timeout(1500); pg.screenshot(path=out+'menu_incendie_sombre.png')
        pg.set_content(page('locaux')); pg.wait_for_timeout(220); pg.screenshot(path=out+'menu_entree_220ms.png')
        pg.set_content(page('locaux',clic='ise')); pg.wait_for_timeout(600); pg.screenshot(path=out+'menu_clic_inventaire.png')
        pg.set_content(page('documents',anim=False)); pg.wait_for_timeout(300); pg.screenshot(path=out+'menu_documents_sans_anim.png')
        pg2=b.new_page(viewport={'width':1366,'height':900}); pg2.set_content(icons()); pg2.wait_for_timeout(300); pg2.screenshot(path=out+'icones.png',full_page=True)
        b.close()
    print('ok')
