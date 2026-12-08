ENTETE = '''<header style="height: 56px; flex-shrink: 0; background: {marque}; display: flex; align-items: center; gap: 16px; padding: 0 16px 0 20px; color: #FFFFFF">
    <svg width="34" height="28" viewBox="0 0 34 28" aria-hidden="true"><path d="M2 14h22M13 3v22M30 3v22" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round"/></svg>
    <span style="font-size: 18px; font-weight: 600; width: 72px">NoraH</span>
    <div style="position: relative; width: 380px">
      <label for="repere" style="position: absolute; left: -9999px">Repère : code d'un local, d'un étage, d'un extincteur ou d'un document</label>
      <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" style="position: absolute; left: 10px; top: 9px"><path d="M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5" stroke="#4A6166" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>
      <input id="repere" value="{repere}" placeholder="Code : local, étage, extincteur, document" style="width: 100%; box-sizing: border-box; height: 36px; border: 0; border-radius: 4px; padding: 0 12px 0 36px; font: 13px 'Segoe UI', system-ui, sans-serif; color: #0F2A2F; background: {champ}">
    </div>
    <div style="flex: 1"></div>
    <button class="ic" aria-label="Animations activées" style="width: 40px; height: 40px; border: 0; border-radius: 4px; background: transparent; display: flex; align-items: center; justify-content: center"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M15,12a3,3,0,1,0,6,0a3,3,0,1,0-6,0M3,9h9M6,12h6M3,15h9" stroke="#FFFFFF" stroke-width="1.5" fill="none" stroke-linecap="round"/></svg></button>
    <a class="ic" href="{theme_href}" aria-label="{theme_label}" style="width: 40px; height: 40px; border-radius: 4px; display: flex; align-items: center; justify-content: center"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="{theme_path}" stroke="#FFFFFF" stroke-width="1.5" fill="none" stroke-linejoin="round"/></svg></a>
    <a class="ic" href="R_Accueil.dc.html" aria-label="Accueil, à traiter" style="width: 40px; height: 40px; border-radius: 4px; display: flex; align-items: center; justify-content: center"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 11 12 4l8 7M6 9.5V20h12V9.5M10 20v-6h4v6" stroke="#FFFFFF" stroke-width="1.5" fill="none" stroke-linejoin="round"/></svg></a>
  </header>'''
LUNE='M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z'
SOLEIL='M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4'
def entete(repere='', sombre=False, retour='R_InventaireSombre.dc.html'):
    return ENTETE.format(marque='#073A43' if sombre else '#044550', champ='#DCE6E7' if sombre else '#FFFFFF', repere=repere,
        theme_href=retour, theme_label='Thème clair' if sombre else 'Thème sombre', theme_path=SOLEIL if sombre else LUNE)
def cartouche(lieu, sous, fil, actions='', sombre=False):
    c = dict(s='#15272A', t='#26393C', e='#E4EEEE', e2='#A3B8BA', ch='#E39A4B') if sombre else dict(s='#FFFFFF', t='#D6E0E1', e='#0F2A2F', e2='#4A6166', ch='#B8610F')
    segs = []
    for i,(txt,href) in enumerate(fil):
        segs.append(f'<a href="{href}" style="color: {c["e2"]}; font-size: 12px; text-decoration: none">{txt}</a>')
        if i < len(fil)-1:
            segs.append(f'<svg width="22" height="10" viewBox="0 0 22 10" aria-hidden="true"><path d="M1 5h20M1 1v8M21 1v8" stroke="{c["ch"]}" stroke-width="1.2"/></svg>')
    return f'''<section aria-label="Cartouche" style="height: 64px; box-sizing: border-box; flex-shrink: 0; background: {c["s"]}; border-bottom: 1px solid {c["t"]}; padding: 0 24px; display: flex; align-items: center; gap: 24px">
    <div style="display: flex; flex-direction: column; gap: 2px; min-width: 0">
      <nav aria-label="Fil d'Ariane" style="display: flex; align-items: center; gap: 6px">{''.join(segs)}</nav>
      <h1 style="margin: 0; font-size: 22px; font-weight: 600; color: {c["e"]}; white-space: nowrap">{lieu}</h1>
    </div>
    <span style="font-size: 11px; color: {c["e2"]}; align-self: flex-end; padding-bottom: 12px">{sous}</span>
    <div style="flex: 1"></div>
    {actions}
  </section>'''
