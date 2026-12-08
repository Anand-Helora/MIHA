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

LIGNE = '''<span style="width: 330px; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 20px; line-height: 26px; font-weight: 600">{{p.nom}}</span><span class="m">{{p.num}}</span></span><span style="width: 250px; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px">{{p.l1}}</span><span class="m">{{p.l2}}</span></span><span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><sc-if value="{{p.ext}}" hint-placeholder-val="{{ false }}"><span style="font-size: 15px"><b style="font-weight: 600; color: #F2867D; font-variant-numeric: tabular-nums">172</b> en défaut</span><span class="m">sur 296 extincteurs, tous à Jolimont</span></sc-if><sc-if value="{{p.vide}}" hint-placeholder-val="{{ false }}"><span class="m">Aucun extincteur encodé</span></sc-if></span><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" style="flex-shrink: 0"><path d="M6 3l5 5-5 5" stroke="{{p.cv}}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

POLE_JS = '''
 constructor(props) { super(props); this.state = { ouvert: false, msg: '' }; }
/*COMMUN*/
 renderVals() {
  const m = this.metier(), inc = m.k === 'incendie';
  const poles = this.poles().map(p => {
   const dess = p.c === 'PO1';
   return { nom: p.nom, num: p.num, l1: p.sites + ' site' + (p.sites > 1 ? 's' : ''),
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
