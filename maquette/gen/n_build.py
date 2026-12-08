import sys
sys.path.insert(0, '/home/claude/norah/maquette/gen')
from n_commun import ENTETE, RAIL, STATUT, page

P = '/home/claude/norah/maquette/project/'
FONT = "font-family: 'Segoe UI', system-ui, sans-serif"

def ecrit(nom, txt):
    assert '%%' not in txt
    open(P + nom, 'w').write(txt)
    print(nom, len(txt.encode()))

# ---------------------------------------------------------------- Choix du pôle
POLE_CORPS = f'''<div style="min-height: 768px; display: flex; flex-direction: column; {FONT}; background: #0E1B1D; color: #E4EEEE">
  {ENTETE}
  <div style="position: relative; height: 712px; flex-shrink: 0">
    {RAIL}
    <main aria-labelledby="titre" style="position: absolute; left: 56px; top: 0; width: 986px; height: 712px; overflow: hidden">
      <h1 id="titre" style="position: absolute; left: 32px; top: 20px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">Choisissez un pôle</h1>
      <p style="position: absolute; left: 32px; top: 58px; margin: 0; font-size: 15px; color: #A3B8BA">Le site se choisit à l'écran suivant ; il reste choisi quand vous changez de métier.</p>
      {STATUT('right: 32px; top: 20px')}
      <div role="list" aria-label="Pôles" style="position: absolute; left: 32px; top: 104px; width: 922px; border-bottom: 1px solid #1E3134">
        <sc-for list="{{{{poles}}}}" as="p" hint-placeholder-count="8">
          <div role="listitem">
            <sc-if value="{{{{p.lien}}}}" hint-placeholder-val="{{{{ true }}}}"><a class="pr" href="N_Site.dc.html" onClick="{{{{p.go}}}}" aria-label="{{{{p.aria}}}}" style="{{{{p.st}}}}">%%LIGNE%%</a></sc-if>
            <sc-if value="{{{{p.bouton}}}}" hint-placeholder-val="{{{{ false }}}}"><button class="pr" onClick="{{{{p.go}}}}" aria-label="{{{{p.aria}}}}" style="{{{{p.st}}}}">%%LIGNE%%</button></sc-if>
          </div>
        </sc-for>
      </div>
    </main>
    <aside aria-label="{{{{metierNom}}}}" style="position: absolute; left: 1042px; top: 0; width: 324px; height: 712px; box-sizing: border-box; background: #15272A; border-left: 1px solid #26393C; padding: 22px 20px">
      <h2 style="margin: 0; font-size: 20px; line-height: 26px; font-weight: 600">{{{{metierNom}}}}</h2>
      <p style="margin: 8px 0 0; font-size: 15px; line-height: 22px; color: #A3B8BA">{{{{metierDesc}}}}</p>
      <sc-if value="{{{{inc}}}}" hint-placeholder-val="{{{{ true }}}}">
        <p class="ov" style="margin-top: 24px">Extincteurs encodés</p>
        <div style="margin-top: 10px; display: flex; flex-direction: column; gap: 10px; font-size: 15px">
          <span><b style="font-weight: 600">296</b>, tous à Jolimont</span>
          <span><b style="font-weight: 600; color: #F2867D">172</b> en défaut</span>
          <span><b style="font-weight: 600">121</b> marqués expirés</span>
          <span><b style="font-weight: 600">295</b> sur 296 sans date de péremption</span>
        </div>
      </sc-if>
      <div style="position: absolute; left: 20px; right: 20px; bottom: 24px; border-top: 1px solid #26393C; padding-top: 16px">
        <button disabled aria-describedby="tdb" style="width: 100%; height: 64px; box-sizing: border-box; padding: 0 14px; border: 1px dashed #3A5457; border-radius: 4px; background: transparent; color: #A3B8BA; display: flex; align-items: center; gap: 12px; text-align: left; cursor: not-allowed">
          <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" style="flex-shrink: 0"><path d="M4 20h16M7 16v-5M12 16V8M17 16V6" stroke="#A3B8BA" stroke-width="1.5" fill="none" stroke-linecap="round"/></svg>
          <span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; color: #E4EEEE">Tableau de bord</span><span id="tdb" style="font-size: 13px; display: flex; align-items: center; gap: 6px"><svg width="8" height="8" viewBox="0 0 8 8" aria-hidden="true"><rect width="8" height="8" fill="#E39A4B"/></svg>En préparation</span></span>
        </button>
      </div>
    </aside>
  </div>
</div>'''

LIGNE = '''<img src="{{p.ico}}" alt="" width="48" height="48" style="flex-shrink: 0; display: block"><span style="width: 320px; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 20px; line-height: 26px; font-weight: 600">{{p.nom}}</span><span class="m">{{p.num}}</span></span><span style="width: 236px; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px">{{p.l1}}</span><span class="m">{{p.l2}}</span></span><span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><sc-if value="{{p.ext}}" hint-placeholder-val="{{ false }}"><span style="font-size: 15px"><b style="font-weight: 600; color: #F2867D; font-variant-numeric: tabular-nums">172</b> en défaut</span><span class="m">sur 296, tous à Jolimont</span></sc-if><sc-if value="{{p.vide}}" hint-placeholder-val="{{ false }}"><span class="m">Aucun extincteur encodé</span></sc-if></span><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" style="flex-shrink: 0"><path d="M6 3l5 5-5 5" stroke="{{p.cv}}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

POLE_JS = '''
 constructor(props) { super(props); this.state = { ouvert: false, msg: '' }; }
/*COMMUN*/
 // Un pictogramme par pôle, tracé une fois à l'arrivée sur l'écran (décalé d'une ligne à l'autre).
 picto(c, i, anim) {
  const P = {
   PO1: ['M8 42V14h20v28M28 22h12v20M4 42h40M13 20h4M13 27h4M13 34h4M20 20h3M20 27h3M32 28h4M32 35h4M18 42v-6h6v6', 'M34 6v10M29 11h10'],
   PO2: ['M5 24L17 13l12 11M8 21.5V40h18V21.5M14 40v-8h6v8M3 40h42M31 31h11M31 35h11M32 35v5M41 35v5', 'M38 12c-1.6-2.4-5-1.5-5 1.2 0 2.6 5 5.3 5 5.3s5-2.7 5-5.3c0-2.7-3.4-3.6-5-1.2z'],
   PO3: ['M5 28l10-8 10 8M7 26.5V40h16V26.5M12 40v-5a3 3 0 0 1 6 0v5M3 40h42', 'M36 6l5 6-5 6-5-6zM31 12h10M36 6v12M36 18c-2 3 2 5 0 8s2 5 0 8'],
   PO4: ['M4 31h7l7 4h8a2.5 2.5 0 0 1 0 5H17M4 42h21l15-8a2.5 2.5 0 0 0-2.5-4.3L27 35', 'M24 30V14M24 19c0-5 4-8 9-8 0 5-4 8-9 8zM24 23c0-4-3-7-8-7 0 4 3 7 8 7z'],
   PO5: ['M8 18h32M11 21v15M19 21v15M29 21v15M37 21v15M7 39h34M4 42h40', 'M6 18L24 8l18 10z'],
   PO6: ['M13 6h-2v10a9 9 0 0 0 18 0V6h-2M20 25v5a9 9 0 0 0 18 0v-3', 'M34 23a4 4 0 1 0 8 0a4 4 0 1 0-8 0'],
   PO7: ['M4 40h40M4 34h40M9 40v-6M39 40v-6M13 6v21a3.5 3.5 0 0 0 7 0V6M11 6h11M28 6v21a3.5 3.5 0 0 0 7 0V6M26 6h11', 'M13 18h7M28 14h7'],
   HEL: ['M24 24L11 12M24 24l13-12M24 24L9 32M24 24l15 8M24 24v14M8 12a3 3 0 1 0 6 0a3 3 0 1 0-6 0M34 12a3 3 0 1 0 6 0a3 3 0 1 0-6 0M6 32a3 3 0 1 0 6 0a3 3 0 1 0-6 0M36 32a3 3 0 1 0 6 0a3 3 0 1 0-6 0M21 41a3 3 0 1 0 6 0a3 3 0 1 0-6 0', 'M19 24a5 5 0 1 0 10 0a5 5 0 1 0-10 0'] }[c];
  const d0 = (0.15 + i * 0.08).toFixed(2), d1 = (0.6 + i * 0.08).toFixed(2);
  const css = anim ? '<style>path{stroke-dasharray:1;stroke-dashoffset:1;animation:t .7s cubic-bezier(.3,0,.2,1) ' + d0 + 's 1 forwards}.a{animation-duration:.45s;animation-delay:' + d1 + 's}@keyframes t{to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){path{animation:none;stroke-dashoffset:0}}</style>' : '';
  const s = '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">' + css +
   '<path pathLength="1" d="' + P[0] + '" stroke="#A3B8BA"/><path class="a" pathLength="1" d="' + P[1] + '" stroke="#5FD0CA"/></svg>';
  return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s);
 }
 renderVals() {
  const m = this.metier(), inc = m.k === 'incendie';
  const poles = this.poles().map((p, i) => {
   const dess = p.c === 'PO1';
   return { nom: p.nom, ico: this.picto(p.c, i, true), num: p.num, l1: p.sites + ' site' + (p.sites > 1 ? 's' : ''),
    l2: p.avec === p.sites ? 'tous avec blocs encodés' : p.avec ? p.avec + ' avec blocs encodés' : 'aucun bloc encodé : pas de coupe',
    ext: inc && dess, vide: inc && !dess, lien: dess, bouton: !dess, cv: dess ? '#5FD0CA' : '#4A6166',
    aria: p.nom + ', ' + p.num + ', ' + p.sites + ' sites' + (inc ? (dess ? ', 172 extincteurs en défaut sur 296' : ', aucun extincteur encodé') : ''),
    st: 'width: 100%; height: 72px; box-sizing: border-box; padding: 0 20px 0 16px; display: flex; align-items: center; gap: 16px;',
    go: () => { this.ecrire({ pole: p.c }); if (!dess) this.setState({ msg: 'Les sites du ' + p.nom.replace('Pôle ', 'pôle ') + ' ne sont pas dessinés dans cette maquette : seul le pôle hospitalier l\\u2019est.' }); } };
  });
  return Object.assign(this.entete([[m.t, '']]), this.railVals(() => this.forceUpdate()),
   { poles: poles, metierNom: m.t, metierDesc: m.desc, inc: inc });
 }
'''

# ---------------------------------------------------------------- Choix du site
SITE_CORPS = f'''<div style="min-height: 768px; display: flex; flex-direction: column; {FONT}; background: #0E1B1D; color: #E4EEEE">
  {ENTETE}
  <div style="position: relative; height: 712px; flex-shrink: 0">
    {RAIL}
    <main aria-labelledby="titre" style="position: absolute; left: 56px; top: 0; width: 1310px; height: 712px; overflow: hidden">
      <h1 id="titre" style="position: absolute; left: 32px; top: 20px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">Pôle hospitalier</h1>
      <p style="position: absolute; left: 32px; top: 58px; margin: 0; font-size: 15px; color: #A3B8BA">Choisissez un site : sa coupe s'ouvre avec les informations du métier.</p>
      {STATUT('right: 32px; top: 20px')}
      <div role="list" aria-label="Sites du pôle hospitalier" style="position: absolute; left: 32px; top: 104px; width: 1246px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px">
        <sc-for list="{{{{sites}}}}" as="s" hint-placeholder-count="8">
          <div role="listitem" style="display: flex">
            <a class="tile" href="N_Coupe.dc.html" onClick="{{{{s.go}}}}" aria-label="{{{{s.aria}}}}" style="flex: 1; height: 256px; box-sizing: border-box; padding: 16px; display: flex; flex-direction: column">
              <img src="{{{{s.svg}}}}" alt="" width="267" height="120" style="display: block; width: 100%; height: 120px; object-fit: contain; object-position: left bottom">
              <span style="margin-top: 12px; font-size: 20px; line-height: 26px; font-weight: 600">{{{{s.nom}}}}</span>
              <span class="m" style="margin-top: 2px">{{{{s.l1}}}}</span>
              <span class="m" style="margin-top: 2px">{{{{s.l2}}}}</span>
              <span style="margin-top: auto; font-size: 15px">
                <sc-if value="{{{{s.ext}}}}" hint-placeholder-val="{{{{ false }}}}"><b style="font-weight: 600; color: #F2867D; font-variant-numeric: tabular-nums">172</b> en défaut sur 296 extincteurs</sc-if>
                <sc-if value="{{{{s.vide}}}}" hint-placeholder-val="{{{{ false }}}}"><span class="m">Aucun extincteur encodé</span></sc-if>
                <sc-if value="{{{{s.autre}}}}" hint-placeholder-val="{{{{ false }}}}"><span class="m">Ouvrir la coupe</span></sc-if>
              </span>
            </a>
          </div>
        </sc-for>
      </div>
    </main>
  </div>
</div>'''

SITE_JS = '''
 constructor(props) { super(props); this.state = { ouvert: false, msg: '' }; }
/*COMMUN*/
 // Silhouette d'un site, à la même échelle pour tous : une hauteur d'étage fixe, sol à la même place.
 sil(s) {
  const ids = Object.keys(s.bl), n = ids.length, f = 8, dx = 5, dy = 4, G = 84, W = 267;
  const w = Math.min(26, Math.floor((W - 20) / n)), X0 = Math.round((W - dx - n * w) / 2), x0 = X0 - 6, x1 = X0 + n * w + 6;
  let c = '', r = '', fa = '', d = '', j = '', sous = '', st = '', pv = null, lo = 0;
  ids.forEach((b, i) => {
   const [a, z] = s.bl[b], x = X0 + i * w, yT = G - (z + 1) * f, yB = G - a * f;
   lo = Math.min(lo, a);
   if (z >= 0) {
    c += 'M' + (x + w) + ' ' + G + 'V' + yT + 'l' + dx + ' -' + dy + 'V' + (G - dy) + 'Z';
    r += 'M' + x + ' ' + yT + 'l' + dx + ' -' + dy + 'h' + w + 'l-' + dx + ' ' + dy + 'Z';
    fa += 'M' + x + ' ' + yT + 'h' + w + 'V' + G + 'h-' + w + 'Z';
    for (let y = yT + f; y < G; y += f) d += 'M' + (x + 2) + ' ' + (y + .5) + 'h' + (w - 3);
   }
   if (a < 0) sous += 'M' + x + ' ' + Math.max(G, yT) + 'h' + w + 'V' + yB + 'h-' + w + 'Z';
   if (pv && z >= 0 && pv >= 0) j += 'M' + (x + .5) + ' ' + (G - (Math.min(z, pv) + 1) * f) + 'V' + G;
   pv = z;
  });
  for (let k = 1; k < -lo; k++) st += 'M' + x0 + ' ' + (G + k * f) + 'H' + x1;
  const p = (dd, col) => dd ? '<path d="' + dd + '" fill="' + col + '"/>' : '', q = (dd, col, sw) => dd ? '<path d="' + dd + '" stroke="' + col + '"' + (sw ? ' stroke-width="' + sw + '"' : '') + '/>' : '';
  const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="267" height="120" viewBox="0 0 267 120">' +
   p('M' + x0 + ' ' + G + 'H' + x1 + 'V' + (G + 3 * f + 6) + 'H' + x0 + 'Z', '#0A1517') + p(sous, '#3E5B5C') + q(st, '#0A1517', 1.5) +
   p(c, '#2A4446') + p(r, '#748F91') + p(fa, '#4D6C6E') + q(d, '#3E5B5C') + q(j, '#2A4446') +
   '<path d="M' + x0 + ' ' + (G + .75) + 'H' + x1 + '" stroke="#A3B8BA" stroke-width="1.5"/></svg>';
  return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
 }
 renderVals() {
  const m = this.metier(), inc = m.k === 'incendie';
  const sites = this.sites().map(s => {
   const n = Object.keys(s.bl).length, e = this.etendue(s), cj = s.c === 'CHJ';
   const l2 = n + ' bloc' + (n > 1 ? 's' : '') + ' · ' + (e[0] === e[1] ? this.code(e[0]) : 'de ' + this.code(e[0]) + ' à ' + this.code(e[1]));
   return { nom: s.nom, l1: s.ville + ' · ' + s.c, l2: l2, svg: this.sil(s), ext: inc && cj, vide: inc && !cj, autre: !inc,
    aria: s.nom + ', ' + s.ville + ', ' + l2 + (inc ? (cj ? ', 172 extincteurs en défaut sur 296' : ', aucun extincteur encodé') : '') + '. Ouvrir la coupe',
    go: () => this.ecrire({ pole: 'PO1', site: s.c }) };
  });
  return Object.assign(this.entete([[m.t, 'N_Pole.dc.html'], ['Pôle hospitalier', '']]), this.railVals(() => this.forceUpdate()), { sites: sites });
 }
'''

if __name__ == '__main__':
    ecrit('N_Pole.dc.html', page('NoraH · Choix du pôle', POLE_CORPS.replace('%%LIGNE%%', LIGNE), POLE_JS))
    ecrit('N_Site.dc.html', page('NoraH · Choix du site', SITE_CORPS, SITE_JS))

# ---------------------------------------------------------------- Coupe du site (commune aux métiers)
COUPE_CORPS = f'''<div style="min-height: 768px; display: flex; flex-direction: column; {FONT}; background: #0E1B1D; color: #E4EEEE">
  {ENTETE}
  <div style="position: relative; height: 712px; flex-shrink: 0">
    {RAIL}
    <main aria-label="{{{{mainL}}}}" style="position: absolute; left: 56px; top: 0; width: 986px; height: 712px; overflow: hidden">
      <h1 style="position: absolute; left: 32px; top: 20px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 600">{{{{nom}}}}</h1>
      <p style="position: absolute; left: 32px; top: 58px; margin: 0; font-size: 15px; color: #A3B8BA">{{{{sous}}}}</p>
      <button class="b2" aria-expanded="{{{{carteO}}}}" onClick="{{{{basculeCarte}}}}" style="position: absolute; right: 32px; top: 22px"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" stroke="#E4EEEE" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18v12H3zM6 10a2 2 0 1 0 4 0a2 2 0 1 0-4 0M5 15c.5-1.6 1.6-2.4 3-2.4s2.5.8 3 2.4M13 10h5M13 13h5"/></svg>Carte d'identité</button>
      <sc-if value="{{{{carte}}}}" hint-placeholder-val="{{{{ false }}}}">
        <section role="dialog" aria-label="{{{{carteL}}}}" style="position: absolute; right: 24px; top: 72px; z-index: 6; width: 470px; box-sizing: border-box; background: #15272A; border: 1px solid #3A5457; border-radius: 4px; padding: 16px 20px 14px">
          <div style="display: flex; align-items: flex-start; gap: 12px">
            <div style="flex: 1"><p class="ov">Carte d'identité · Liste des sites</p><h2 style="margin: 4px 0 0; font-size: 20px; line-height: 26px; font-weight: 600">{{{{id.nom}}}}</h2></div>
            <button class="hd" aria-label="Fermer la carte d'identité" onClick="{{{{basculeCarte}}}}" style="width: 36px; height: 36px; padding: 0; justify-content: center; flex-shrink: 0"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke="#E4EEEE" stroke-width="1.6" stroke-linecap="round"/></svg></button>
          </div>
          <dl style="margin: 10px 0 0">
            <sc-for list="{{{{id.lignes}}}}" as="r" hint-placeholder-count="16">
              <div style="{{{{r.st}}}}"><dt style="font-size: 13px; color: #A3B8BA">{{{{r.l}}}}</dt><dd style="margin: 0; font-size: 15px; color: {{{{r.c}}}}">{{{{r.v}}}}</dd></div>
            </sc-for>
          </dl>
        </section>
      </sc-if>
      {STATUT('right: 32px; top: 72px')}
      <sc-if value="{{{{aucun}}}}" hint-placeholder-val="{{{{ true }}}}"><p style="position: absolute; left: 32px; top: 92px; margin: 0; font-size: 15px">Choisissez un bloc : ses étages s'ouvrent à droite.</p></sc-if>
      <img src="{{{{coupe}}}}" alt="" width="986" height="460" style="position: absolute; left: 0; top: 122px; display: block; pointer-events: none">
      <div role="group" aria-label="{{{{blocsL}}}}" style="position: absolute; left: 0; top: 122px; width: 986px; height: 460px">
        <sc-for list="{{{{tours}}}}" as="t" hint-placeholder-count="23">
          <button class="tour" onClick="{{{{t.pick}}}}" aria-pressed="{{{{t.sel}}}}" aria-label="{{{{t.aria}}}}" style="{{{{t.btn}}}}"><span aria-hidden="true" style="{{{{t.lab}}}}">{{{{t.id}}}}</span></button>
        </sc-for>
      </div>
      <span aria-hidden="true" style="{{{{n00}}}}"><svg width="9" height="7" viewBox="0 0 9 7"><path d="M0 0h9L4.5 7z" fill="#A3B8BA"/></svg>N00</span>
      <p style="position: absolute; left: 32px; top: 600px; margin: 0; display: flex; align-items: center; gap: 10px; font-size: 13px; color: #A3B8BA; white-space: nowrap">
        <sc-if value="{{{{legRouge}}}}" hint-placeholder-val="{{{{ true }}}}"><svg width="23" height="7" viewBox="0 0 23 7" aria-hidden="true" style="flex-shrink: 0"><rect width="23" height="7" fill="#0E1B1D"/><rect x="1.5" y="1.5" width="20" height="4" fill="#F2867D"/></svg><span style="color: #E4EEEE">Étage parmi les six plus touchés</span>·</sc-if>
        <span>{{{{legende}}}}</span>
      </p>
    </main>
    <aside aria-label="{{{{panL}}}}" style="position: absolute; left: 1042px; top: 0; width: 324px; height: 712px; box-sizing: border-box; background: #15272A; border-left: 1px solid #26393C">
      <sc-if value="{{{{aTraiter}}}}" hint-placeholder-val="{{{{ true }}}}">
        <div style="padding: 22px 20px 8px">
          <h2 style="margin: 0; font-size: 20px; line-height: 26px; font-weight: 600">À traiter</h2>
          <p style="margin: 10px 0 0; display: flex; align-items: baseline; gap: 8px; font-size: 15px"><b style="font-size: 15px; font-weight: 600; color: #F2867D; font-variant-numeric: tabular-nums">172</b>extincteurs en défaut</p>
          <p class="ov" style="margin-top: 20px">Étages les plus touchés</p>
        </div>
        <sc-for list="{{{{classement}}}}" as="r" hint-placeholder-count="6">
          <button class="rk" onClick="{{{{r.pick}}}}" aria-label="{{{{r.aria}}}}" style="width: 100%; height: 46px; border: 0; border-top: 1px solid #1E3134; padding: 0 20px; display: flex; align-items: center; gap: 10px; text-align: left; cursor: pointer; color: #E4EEEE">
            <span style="flex: 1; font-size: 15px; font-weight: 600">{{{{r.lieu}}}}</span><span style="font-size: 13px; font-variant-numeric: tabular-nums; color: #A3B8BA"><b style="font-weight: 600; color: #E4EEEE">{{{{r.n}}}}</b>{{{{r.t}}}}</span>
          </button>
        </sc-for>
        <div style="border-top: 1px solid #1E3134; padding: 18px 20px 0; display: flex; flex-direction: column; gap: 12px; font-size: 15px">
          <span><b style="font-weight: 600">121</b> marqués expirés</span>
          <span><b style="font-weight: 600">295</b> sur 296 sans date de péremption</span>
        </div>
      </sc-if>
      <sc-if value="{{{{rien}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="padding: 22px 20px">
          <h2 style="margin: 0; font-size: 20px; line-height: 26px; font-weight: 600">{{{{rienT}}}}</h2>
          <p style="margin: 10px 0 0; font-size: 15px; line-height: 22px">{{{{rien1}}}}</p>
          <p style="margin: 8px 0 0; font-size: 13px; line-height: 19px; color: #A3B8BA">{{{{rien2}}}}</p>
        </div>
      </sc-if>
      <sc-if value="{{{{choisi}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="position: absolute; left: 20px; right: 20px; top: 20px; display: flex; align-items: baseline; gap: 12px">
          <h2 style="margin: 0; flex: 1; font-size: 20px; line-height: 26px; font-weight: 600; font-variant-numeric: tabular-nums">{{{{p.titre}}}}</h2>
          <button class="lk" onClick="{{{{retour}}}}">{{{{retourL}}}}</button>
        </div>
        <p style="position: absolute; left: 20px; top: 50px; margin: 0; font-size: 15px; color: #A3B8BA">{{{{p.humain}}}}</p>
        <div style="position: absolute; left: 20px; right: 20px; top: 74px; display: grid; grid-template-columns: 1fr 1fr; gap: 8px">
          <sc-for list="{{{{acces}}}}" as="a" hint-placeholder-count="2">
            <sc-if value="{{{{a.lien}}}}" hint-placeholder-val="{{{{ true }}}}"><a class="nav" href="{{{{a.href}}}}" onClick="{{{{a.go}}}}" aria-label="{{{{a.aria}}}}"><span style="font-size: 15px; font-weight: 600">{{{{a.t}}}}</span><span class="m">{{{{a.sub}}}}</span><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" style="position: absolute; right: 12px; top: 18px"><path d="M3 8h9.5M8.5 4l4 4-4 4" stroke="#5FD0CA" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></a></sc-if>
            <sc-if value="{{{{a.bouton}}}}" hint-placeholder-val="{{{{ false }}}}"><button class="nav" onClick="{{{{a.go}}}}" aria-label="{{{{a.aria}}}}"><span style="font-size: 15px; font-weight: 600">{{{{a.t}}}}</span><span class="m">{{{{a.sub}}}}</span><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" style="position: absolute; right: 12px; top: 18px"><path d="M3 8h9.5M8.5 4l4 4-4 4" stroke="#5FD0CA" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></button></sc-if>
          </sc-for>
        </div>
        <div aria-hidden="true" style="{{{{bande}}}}"></div>
        <div role="group" aria-label="{{{{ascL}}}}">
          <sc-for list="{{{{etages}}}}" as="r" hint-placeholder-count="12">
            <button class="niv" onClick="{{{{r.pick}}}}" aria-pressed="{{{{r.sel}}}}" aria-label="{{{{r.aria}}}}" style="{{{{r.style}}}}">
              <span style="min-width: 40px; font-weight: 600; font-variant-numeric: tabular-nums; color: {{{{r.c1}}}}">{{{{r.code}}}}</span>
              <sc-if value="{{{{r.rg}}}}" hint-placeholder-val="{{{{ false }}}}"><svg width="23" height="7" viewBox="0 0 23 7" aria-hidden="true" style="flex-shrink: 0"><rect width="23" height="7" fill="#0E1B1D"/><rect x="1.5" y="1.5" width="20" height="4" fill="#F2867D"/></svg></sc-if>
              <span style="flex: 1"></span>
              <span style="font-size: 13px; font-variant-numeric: tabular-nums; color: #A3B8BA"><b style="font-weight: 600; color: #E4EEEE">{{{{r.n}}}}</b>{{{{r.t}}}}</span>
            </button>
          </sc-for>
        </div>
        <div aria-hidden="true" style="{{{{sol}}}}"></div>
      </sc-if>
    </aside>
  </div>
</div>'''

COUPE_JS = r'''
 constructor(props) {
  super(props);
  const l = this.lire(), s = this.site();
  const ok = l.bloc && l.lieuSite === s.c && s.bl[l.bloc];
  this.state = { ouvert: false, msg: '', carte: false, bloc: ok ? l.bloc : null, etage: ok ? l.etage : null, prev: null, anim: true };
 }
/*COMMUN*/
 ecrireV2(v) { try { sessionStorage.setItem('norahV2.lieu', JSON.stringify(v)); } catch (e) {} }
 // Extincteurs de Jolimont (Helora - Extincteurs) : total, Nok, disparus, expirés.
 ext0() {
  if (this._x) return this._x;
  const X = {
   A: { N00: [4,4,0,2], N01: [6,3,0,2], N02: [4,1,0,1], N03: [7,1,1,0], N04: [3,2,0,0], N05: [4,0,0,0], N06: [3,0,0,0], N07: [5,2,0,1], N08: [3,1,1,1], 'S-1': [4,2,0,2], 'S-2': [6,2,0,1], 'S-3': [19,13,2,13] },
   B: { N00: [6,2,1,1], N01: [4,0,0,0], N02: [3,0,0,0], N03: [4,1,0,0], N04: [4,2,0,0], N05: [4,3,0,2], N06: [3,0,0,0], N07: [4,0,0,0], N08: [2,2,0,2], 'S-1': [12,6,0,2], 'S-2': [6,4,0,3] },
   C: { N00: [9,4,0,3], N01: [5,1,1,0], N02: [4,0,0,0], N03: [4,2,0,2], 'S-1': [15,12,0,11] },
   D: { N00: [2,1,0,0], N01: [4,3,0,3], N02: [3,3,0,3], N03: [3,2,1,2], 'S-1': [6,5,0,4], 'S-2': [3,3,0,3] },
   E: { N00: [6,1,0,1], N01: [3,0,0,0], N02: [3,0,0,0], N03: [6,5,0,4], 'S-1': [6,3,0,3] },
   EC: { N00: [11,1,9,1] } };
  const DF = { CH: { N00: 4, N01: 3, N02: 1, N03: 3 }, AdG: { N00: 2, N01: 2, 'S-1': 3, 'S-2': 2 }, CR: { N01: 2, N02: 2, 'S-1': 1 }, CU: { N00: 2, N01: 2, 'S-1': 6, 'S-2': 6 }, EBT: { N00: 5, N01: 1, 'S-1': 5, 'S-2': 5 }, EC: { 'S-1': 2 } };
  return (this._x = { X: X, DF: DF, SANS: ['F', 'G', 'H', 'M', 'N', 'P', 'S', 'T', 'V', 'ZL'] });
 }
 cj() { return this.site().c === 'CHJ'; }
 inc() { return this.metier().k === 'incendie'; }
 ET() { const e = this.etendue(this.site()), r = []; for (let k = e[1]; k >= e[0]; k--) r.push(this.code(k)); return r; }
 niveaux(b) { const r = this.site().bl[b], n = []; for (let k = r[1]; k >= r[0]; k--) n.push(this.code(k)); return n; }
 premier(b) { const n = this.niveaux(b); return n.indexOf('N00') >= 0 ? 'N00' : n[0]; }
 humain(e) {
  if (e === 'N00') return 'Rez-de-chaussée';
  if (/b$/.test(e)) return 'Niveau intermédiaire';
  const n = +e.charAt(e.length - 1), o = n === 1 ? '1er' : n + 'e';
  return e[0] === 'S' ? o + ' sous-sol' : o + ' étage';
 }
 ext(b, e) {
  if (!this.cj()) return null;
  const { X, DF } = this.ext0(), x = X[b] && X[b][e];
  if (x) return { d: x[1] + x[2], t: x[0] };
  if (DF[b] && DF[b][e]) return { d: DF[b][e], t: 0 };
  return null;
 }
 texteExt(b, e) { const v = this.ext(b, e); if (!v) return { n: '', t: '' }; if (v.d) return { n: String(v.d), t: ' en défaut' + (v.t ? ' sur ' + v.t : '') }; return { n: '', t: '0 en défaut sur ' + v.t }; }
 defBloc(b) { if (!this.cj()) return 0; const { X, DF } = this.ext0(); let s = 0; for (const k in (X[b] || {})) s += X[b][k][1] + X[b][k][2]; for (const k in (DF[b] || {})) s += DF[b][k]; return s; }
 sansTxt(b) { return !this.cj() ? 'aucun extincteur encodé' : (this.ext0().SANS.indexOf(b) >= 0 ? 'aucun extincteur enregistré' : 'aucun extincteur en défaut'); }
 top6() {
  if (!this.cj() || !this.inc()) return [];
  const ET = this.ET(), { X, DF } = this.ext0(), tous = [];
  for (const b in X) for (const e in X[b]) { const v = X[b][e]; if (v[1] + v[2]) tous.push([b, e, v[1] + v[2], v[0]]); }
  for (const b in DF) for (const e in DF[b]) tous.push([b, e, DF[b][e], 0]);
  tous.sort((p, q) => q[2] - p[2] || p[0].localeCompare(q[0]) || ET.indexOf(p[1]) - ET.indexOf(q[1]));
  return tous.slice(0, 6);
 }
 // Géométrie : le pas suit le nombre de blocs ; l'étage garde 36 px ; un petit site se centre.
 geo() { const n = Object.keys(this.site().bl).length, P = Math.max(36, Math.min(120, Math.floor(860 / n))); return { F: 36, T: 10, P: P, w: P, dx: 10, dy: 7, X0: Math.max(80, Math.round((986 - n * P) / 2)) }; }
 coupe(sel, et, prev, anim, rouges) {
  const ET = this.ET(), BL = this.site().bl, ids = Object.keys(BL), { F, T, X0, P, w, dx, dy } = this.geo(), g = ET.indexOf('N00') + 1, SOL = T + g * F, BAS = T + ET.length * F + 10;
  const x0 = X0 - 12, x1 = X0 + ids.length * P + 12, L = { c: '', r: '', f: '', d: '' }, S = { c: '', r: '', f: '', d: '' };
  let mk = '', ici = '', css = '', jt = '', u = '', pv = null;
  ids.forEach((b, i) => {
   const nv = this.niveaux(b), iT = ET.indexOf(nv[0]), iB = ET.indexOf(nv[nv.length - 1]), yT = T + iT * F, yB = T + (iB + 1) * F, x = X0 + i * P, o = b === sel ? S : L;
   if (yT < SOL) { const z = Math.min(yB, SOL); o.c += 'M' + (x + w) + ' ' + z + 'V' + yT + 'l' + dx + ' -' + dy + 'V' + (z - dy) + 'Z'; o.r += 'M' + x + ' ' + yT + 'l' + dx + ' -' + dy + 'h' + w + 'l-' + dx + ' ' + dy + 'Z'; }
   o.f += 'M' + x + ' ' + yT + 'h' + w + 'V' + yB + 'h-' + w + 'Z';
   for (let k = iT + 1; k <= iB; k++) if (k < g) o.d += 'M' + (x + 3) + ' ' + (T + k * F + .5) + 'h' + (w - 5); else if (k > g) u += 'M' + x + ' ' + (T + k * F) + 'h' + w;
   if (pv) { const a = Math.max(yT, pv[0]), z = Math.min(yB, pv[1]); if (z > a) jt += 'M' + (x + .5) + ' ' + a + 'V' + z; }
   pv = [yT, yB];
   (rouges[b] || []).forEach(v => { const y = T + ET.indexOf(v) * F + 6, c = x + w / 2 - 11.5; mk += '<rect x="' + c + '" y="' + y + '" width="23" height="7" fill="#0E1B1D"/><rect x="' + (c + 1.5) + '" y="' + (y + 1.5) + '" width="20" height="4" fill="#F2867D"/>'; });
   if (b === sel && et) {
    const k = ET.indexOf(et.replace(/b$/, '')), kp = prev ? ET.indexOf(prev.replace(/b$/, '')) : -1, d = kp >= 0 ? (kp - k) * F : 0;
    ici = '<rect class="ici" x="' + (x + 3) + '" y="' + (T + k * F + 3) + '" width="' + (w - 6) + '" height="' + (F - 6) + '" fill="#0E1B1D"/>';
    if (anim && (d || kp < 0)) css = '<style>.ici{animation:k .32s cubic-bezier(.2,.7,.3,1) 1 both}@keyframes k{from{' + (d ? 'transform:translateY(' + d + 'px)' : 'opacity:0') + '}}@media (prefers-reduced-motion:reduce){.ici{animation:none}}</style>';
   }
  });
  const p = (d, c) => d ? '<path d="' + d + '" fill="' + c + '"/>' : '', q = (d, c) => d ? '<path d="' + d + '" stroke="' + c + '"/>' : '';
  const s = '<svg xmlns="http://www.w3.org/2000/svg" width="986" height="460" viewBox="0 0 986 460">' + css +
   p('M' + x0 + ' ' + SOL + 'l' + dx + ' -' + dy + 'H' + (x1 + dx) + 'l-' + dx + ' ' + dy + 'Z', '#22373A') + p('M' + x1 + ' ' + SOL + 'l' + dx + ' -' + dy + 'V' + (BAS - dy) + 'l-' + dx + ' ' + dy + 'Z', '#15272A') + p('M' + x0 + ' ' + SOL + 'H' + x1 + 'V' + BAS + 'H' + x0 + 'Z', '#0A1517') +
   p(L.c, '#2A4446') + p(S.c, '#2C8A85') + p(L.r, '#748F91') + p(S.r, '#45B1AB') + p(L.f, '#4D6C6E') + p(S.f, '#5FD0CA') + q(L.d, '#3E5B5C') + q(S.d, '#3FA9A3') + q(jt, '#2A4446') + (u ? '<path d="' + u + '" stroke="#0A1517" stroke-width="2"/>' : '') +
   '<path d="M' + x0 + ' ' + (SOL + 1) + 'H' + x1 + '" stroke="#A3B8BA" stroke-width="2"/>' + ici + mk + '</svg>';
  return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s);
 }
 choisir(b, e) { const st = this.state; this.ecrire({ bloc: b, etage: e, lieuSite: this.site().c }); this.setState({ bloc: b, etage: e, prev: st.bloc === b ? st.etage : null, msg: '' }); }
 ident(s) {
  const I = {"CHJ": {"code": "CHU-7100-001_CHJ", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de La Louvière - Site Jolimont", "rue": "Rue Ferrer, 159", "cp": "7100", "ville": "La Louvière", "pays": "Belgique", "lieu": "Centre hospitalier Jolimont La Louvière", "num": "29", "ph": "064/23.40.70", "disp": "064/28.38.03", "parent": "", "st": "Actif", "evac": "", "devac": "", "rs": "Isabelle LINKENS, LACHAPELLE Vincent", "rp": "Nicolas BRAECKMAN", "rm": "Antonio MOSSA", "rsec": "Dylan LATRAGNA", "rsig": "Fabrice VILBAJO", "rbim": "RECKEM Anand"}, "CHN": {"code": "CHU-1400-001_CHN", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Nivelles - Site Nivelles", "rue": "Rue Samiette 1", "cp": "1400", "ville": "Nivelles", "pays": "Belgique", "lieu": "Centre hospitalier Jolimont Nivelles", "num": "28", "ph": "", "disp": "064/28.38.03", "parent": "", "st": "Actif", "evac": "Ok", "devac": "7 avril 2025", "rs": "Daisy GOSSART, Isabelle LINKENS", "rp": "DASSE Aurélie", "rm": "Toni BERTACCINI", "rsec": "Dylan LATRAGNA", "rsig": "Fabrice VILBAJO", "rbim": "RECKEM Anand"}, "CHT": {"code": "CHU-1480-001_CHT", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Tubize - Site Tubize", "rue": "Avenue de Scandiano 8", "cp": "1480", "ville": "Tubize", "pays": "Belgique", "lieu": "Centre hospitalier Jolimont Tubize", "num": "27", "ph": "", "disp": "064/28.38.03", "parent": "", "st": "Actif", "evac": "Ok", "devac": "7 avril 2025", "rs": "Daisy GOSSART, Isabelle LINKENS", "rp": "DASSE Aurélie", "rm": "Toni BERTACCINI", "rsec": "Dylan LATRAGNA", "rsig": "Fabrice VILBAJO", "rbim": "RECKEM Anand"}, "CHL": {"code": "CHU-6540-001_CHL", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Lobbes - Site Lobbes", "rue": "Rue de la Station, 25", "cp": "6540", "ville": "Lobbes", "pays": "Belgique", "lieu": "Centre hospitalier Jolimont Lobbes", "num": "26", "ph": "", "disp": "064/28.38.03", "parent": "", "st": "Actif", "evac": "", "devac": "", "rs": "Isabelle LINKENS, BOUCHEZ Alain", "rp": "Pauline WARGNIES", "rm": "Luc DELVAUX", "rsec": "Dylan LATRAGNA", "rsig": "Fabrice VILBAJO", "rbim": "RECKEM Anand"}, "CHW": {"code": "CHU-7300-001_CHW", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Boussu - Site Warquignies", "rue": "Rue des Chaufours, 27", "cp": "7300", "ville": "Boussu", "pays": "Belgique", "lieu": "CHR Mons-Hainaut Warquignies", "num": "25", "ph": "", "disp": "Disptaching Mons", "parent": "", "st": "Actif", "evac": "", "devac": "", "rs": "BRICHARD Sophie, Severine LAFAURIE", "rp": "SULMON Christian", "rm": "Benoit PETRONE", "rsec": "DELRUE Luc", "rsig": "COLINET Florence", "rbim": "RECKEM Anand"}, "CON": {"code": "CHU-7000-001_CON", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Mons - Site Constantinople", "rue": "Av. Baudouin de Constantinople 5", "cp": "7000", "ville": "Mons", "pays": "Belgique", "lieu": "CHR Mons-Hainaut Saint Joseph", "num": "24", "ph": "", "disp": "Disptaching Mons", "parent": "", "st": "Actif", "evac": "", "devac": "", "rs": "BRICHARD Sophie, Severine LAFAURIE", "rp": "SULMON Christian", "rm": "Benoit PETRONE", "rsec": "DELRUE Luc", "rsig": "COLINET Florence", "rbim": "RECKEM Anand"}, "KEN": {"code": "CHU-7000-002_HAP", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Mons - Site Kennedy", "rue": "Boulevard du Président Kennedy, 2", "cp": "7000", "ville": "Mons", "pays": "Belgique", "lieu": "Centre hospitalier Ambroise Paré", "num": "01", "ph": "", "disp": "065/41.40.00", "parent": "", "st": "Actif", "evac": "", "devac": "", "rs": "BRICHARD Sophie", "rp": "LORIMIER Xavier", "rm": "BOUTRIX Philippe", "rsec": "DELRUE Luc", "rsig": "COLINET Florence", "rbim": "RECKEM Anand"}, "HDN": {"code": "CHU-6540-002_CHL", "cat": "Centre Hospitalier Universitaire", "nom": "CHU HELORA - Hôpital de Lobbes - Site Hotel du Nord", "rue": "25, rue de la Station", "cp": "6540", "ville": "Lobbes", "pays": "Belgique", "lieu": "Hotel du Nord", "num": "59", "ph": "", "disp": "064/28.38.03", "parent": "Lobbes (CHL)", "st": "Actif", "evac": "Ok", "devac": "7 avril 2025", "rs": "Isabelle LINKENS, BOUCHEZ Alain", "rp": "Pauline WARGNIES", "rm": "Luc DELVAUX", "rsec": "Dylan LATRAGNA", "rsig": "Fabrice VILBAJO", "rbim": "RECKEM Anand"}}[s.c] || {};
  const L = [], add = (l, v, sep) => L.push({ l: l, v: v || 'Non renseigné', c: v ? '#E4EEEE' : '#A3B8BA', st: 'display: grid; grid-template-columns: 150px minmax(0, 1fr); gap: 12px; align-items: baseline; padding: ' + (sep ? '9px' : '3px') + ' 0 3px;' + (sep ? ' border-top: 1px solid #26393C; margin-top: 6px;' : '') });
  add('Code site', I.code + (I.num ? ' · n° ' + I.num : ''), true); add('Catégorie', I.cat); add('Pôle', 'Pôle hospitalier'); add('Statut', I.st); add('Lieu-dit', I.lieu);
  if (I.parent) add('Site parent', I.parent);
  add('Adresse', I.rue, true); add('Localité', I.cp + ' ' + I.ville + ', ' + I.pays);
  add('Responsable de site', I.rs, true); add('Prévention', I.rp); add('Maintenance', I.rm); add('Sécurité', I.rsec); add('Signalisation', I.rsig); add('BIM', I.rbim);
  add('Pharmacie', I.ph, true); add('Dispatching maintenance', I.disp);
  add('Évacuation', I.evac ? I.evac + (I.devac ? ', depuis le ' + I.devac : '') : '', true);
  return { nom: I.nom || s.nom, lignes: L };
 }
 nonDessine(t) { this.setState({ msg: t + " : écran non dessiné dans cette maquette." }); }
 renderVals() {
  const s = this.site(), m = this.metier(), inc = m.k === 'incendie', cj = s.c === 'CHJ', st = this.state, ET = this.ET(), { F, T, X0, P, w } = this.geo(), g = ET.indexOf('N00') + 1;
  const ids = Object.keys(s.bl), top6 = this.top6(), rouges = {}, e = this.etendue(s);
  top6.forEach(([b, x]) => { (rouges[b] = rouges[b] || []).push(x); });
  const tours = ids.map((b, i) => {
   const sel = st.bloc === b, d = this.defBloc(b), nv = this.niveaux(b), n = nv.length + (cj && b === 'N' ? 2 : 0), iT = ET.indexOf(nv[0]), yT = T + iT * F, yB = T + (ET.indexOf(nv[nv.length - 1]) + 1) * F;
   const iL = nv.indexOf('N00') >= 0 ? g - 1 : iT, rg = rouges[b] || [];
   return { id: b, sel: sel ? 'true' : 'false',
    btn: 'position: absolute; left: ' + (X0 + i * P) + 'px; top: ' + yT + 'px; width: ' + w + 'px; height: ' + (yB - yT) + 'px; border: 0; border-radius: 0; padding: 0; cursor: pointer',
    lab: 'position: absolute; left: 0; top: ' + ((iL - iT) * F + 18) + 'px; width: ' + w + 'px; text-align: center; font-size: 13px; font-weight: 600; line-height: 16px; color: ' + (sel ? (st.etage && ET.indexOf(st.etage.replace(/b$/, '')) === iL ? '#5FD0CA' : '#0E1B1D') : '#E4EEEE'),
    aria: 'Bloc ' + b + ', ' + n + (n > 1 ? ' niveaux, de ' + nv[nv.length - 1] + ' à ' + nv[0] : ' niveau, ' + nv[0]) + (inc ? ', ' + (d ? d + ' extincteurs en défaut' : this.sansTxt(b)) : '') + (rg.length ? ', parmi les étages les plus touchés : ' + rg.join(' et ') : '') + (sel ? ', choisi' : ''),
    pick: () => this.choisir(b, sel && st.etage ? st.etage : this.premier(b)) };
  });
  const classement = top6.map(([b, x, d, t]) => ({ lieu: 'Bloc ' + b + ' · ' + x, n: String(d), t: ' en défaut' + (t ? ' sur ' + t : ''),
   aria: 'Bloc ' + b + ', ' + x + ', ' + this.humain(x).toLowerCase() + ' : ' + d + ' extincteurs en défaut' + (t ? ' sur ' + t : '') + '. Ouvrir cet étage', pick: () => this.choisir(b, x) }));
  let etages = [], p = { titre: '', humain: '' }, acces = [];
  if (st.bloc && s.bl[st.bloc]) {
   const b = st.bloc, et = st.etage, rg = rouges[b] || [], Lst = [];
   this.niveaux(b).forEach(x => { Lst.push(x); if (cj && b === 'N' && (x === 'N01' || x === 'N02')) Lst.push(x + 'b'); });
   Lst.forEach(x => {
    const sel = x === et, mb = /b$/.test(x), mz = cj && b === 'N' && (x === 'N01' || x === 'N02'), i = ET.indexOf(x.replace(/b$/, '')), wt = inc ? this.texteExt(b, x) : { n: '', t: '' };
    etages.push({ code: x, c1: sel ? '#5FD0CA' : '#E4EEEE', n: wt.n, t: wt.t || (inc ? this.sansTxt(b) : ''), sel: sel ? 'true' : 'false', rg: rg.indexOf(x) >= 0,
     aria: 'Étage ' + x + ', ' + this.humain(x).toLowerCase() + (inc ? ', ' + (wt.n ? wt.n + ' extincteurs' + wt.t : (wt.t || this.sansTxt(b))) : '') + (rg.indexOf(x) >= 0 ? ', parmi les plus touchés' : '') + (sel ? ', choisi' : ''),
     style: 'position: absolute; left: ' + (mb ? 168 : 0) + 'px; top: ' + (123 + T + i * F) + 'px; width: ' + (mb ? 155 : mz ? 168 : 323) + 'px; height: 34px; border: 0; border-radius: 0; padding: 0 20px; display: flex; align-items: center; gap: 8px; text-align: left; cursor: pointer; white-space: nowrap; font-size: 15px; color: #E4EEEE;' + (sel ? ' background: #173A3C; border-left: 3px solid #5FD0CA; padding-left: 17px;' : ''),
     pick: () => this.choisir(b, x) });
   });
   p = { titre: 'Bloc ' + b + ' · ' + et, humain: this.humain(et) };
   const v = this.ext(b, et), demo = cj && b === 'A' && et === 'N00', lieu = { bloc: b, etage: et };
   acces.push(cj ? { t: 'Locaux', sub: demo ? '201 locaux' : "liste de l'étage", lien: true, bouton: false, href: 'V2_Local.dc.html', aria: "Locaux de l'étage " + et + ' du bloc ' + b, go: () => this.ecrireV2(lieu) }
    : { t: 'Locaux', sub: "liste de l'étage", lien: false, bouton: true, href: '', aria: "Locaux de l'étage " + et + ' du bloc ' + b, go: () => this.nonDessine("Locaux de l'étage " + et + ' du bloc ' + b + ', ' + s.nom) });
   if (inc) acces.push(cj ? { t: 'Extincteurs', sub: v ? (v.d ? v.d + ' en défaut' : 'aucun en défaut') : (this.ext0().SANS.indexOf(b) >= 0 ? 'aucun enregistré' : 'aucun en défaut'), lien: true, bouton: false, href: 'V2_Etage.dc.html', aria: "Extincteurs de l'étage " + et + ' du bloc ' + b, go: () => this.ecrireV2(lieu) }
    : { t: 'Extincteurs', sub: 'aucun encodé', lien: false, bouton: true, href: '', aria: "Extincteurs de l'étage " + et + ' du bloc ' + b + ', aucun encodé', go: () => this.nonDessine("Extincteurs de l'étage " + et + ' du bloc ' + b + ', ' + s.nom) });
   else acces.push({ t: m.t, sub: "à l'étage", lien: false, bouton: true, href: '', aria: m.t + " de l'étage " + et + ' du bloc ' + b, go: () => this.nonDessine(m.t + " de l'étage " + et + ' du bloc ' + b) });
  }
  const sousSol = ET.length > g, n = ids.length;
  const rienT = inc ? 'À traiter' : m.t;
  const rien1 = inc ? 'Aucun extincteur encodé à ' + s.nom + '.' : m.desc;
  const rien2 = inc ? 'Les 296 extincteurs encodés sont tous à Jolimont.' : "Sur la coupe, ce métier montrera ses propres informations par étage. Ce calque n'est pas dessiné dans cette maquette.";
  return Object.assign(this.entete([[m.t, 'N_Pole.dc.html'], ['Pôle hospitalier', 'N_Site.dc.html'], [s.nom, '']]), this.railVals(() => this.forceUpdate()), {
   nom: s.nom, mainL: 'Coupe schématique de ' + s.nom,
   sous: s.ville + ' · ' + s.c + ' · ' + n + ' bloc' + (n > 1 ? 's' : '') + ' · de ' + this.code(e[0]) + ' à ' + this.code(e[1]) + (inc && cj ? ' · 296 extincteurs' : ''),
   carte: !!st.carte, carteO: st.carte ? 'true' : 'false', carteL: "Carte d'identité de " + s.nom, id: this.ident(s),
   basculeCarte: () => this.setState({ carte: !this.state.carte, msg: '' }),
   tours: tours, classement: classement, etages: etages, p: p, acces: acces,
   aucun: !st.bloc, choisi: !!st.bloc, aTraiter: !st.bloc && inc && cj, rien: !st.bloc && !(inc && cj), rienT: rienT, rien1: rien1, rien2: rien2,
   coupe: this.coupe(st.bloc, st.etage, st.prev, st.anim, rouges),
   blocsL: 'Blocs de ' + s.nom + ', par ordre alphabétique',
   n00: 'position: absolute; left: ' + (X0 - 56) + 'px; top: ' + (122 + T + g * F - 19) + 'px; font-size: 13px; font-weight: 600; color: #A3B8BA; display: flex; align-items: center; gap: 5px',
   legRouge: inc && cj, legende: 'Coupe sans échelle, blocs par ordre alphabétique' + (cj ? ' · 2 blocs sans étage non dessinés' : ''),
   panL: st.bloc ? 'Bloc ' + st.bloc + ' : étages et accès' : rienT, ascL: st.bloc ? 'Étages du bloc ' + st.bloc + ', du plus haut au plus bas' : '',
   retourL: inc && cj ? 'À traiter' : 'Fermer',
   bande: sousSol ? 'position: absolute; left: 0; right: 0; top: ' + (123 + T + g * F) + 'px; height: ' + ((ET.length - g) * F + 9) + 'px; background: #0A1517' : 'display: none',
   sol: 'position: absolute; left: 0; right: 0; top: ' + (121 + T + g * F) + 'px; height: 2px; background: #A3B8BA; pointer-events: none',
   retour: () => { this.ecrire({ bloc: null, etage: null }); this.setState({ bloc: null, etage: null, prev: null }); } });
 }
'''

if __name__ == '__main__':
    ecrit('N_Coupe.dc.html', page('NoraH · Coupe du site', COUPE_CORPS, COUPE_JS))
