# Pièces communes des planches « N » (proposition 5 : pôle, site, coupe).
# En-tête avec fil d'Ariane, menu de gauche réduit à ses icônes, données réelles des pôles et des sites.

CSS = '''body{margin:0;background:#0E1B1D}
a{color:#5FD0CA}a:hover{color:#9FE3DF}
input::placeholder{color:#4A6166}
button,input{font-family:inherit;font-size:15px}
:focus-visible{outline:2px solid #E4EEEE;outline-offset:2px}
.m{font-size:13px;color:#A3B8BA}
.ov{margin:0;font-size:13px;font-weight:600;color:#A3B8BA}
.hd{height:40px;border:0;border-radius:4px;background:transparent;color:#E4EEEE;cursor:pointer;font-size:15px;display:flex;align-items:center;gap:8px;padding:0 12px;text-decoration:none}
.hd:hover{background:#0C4C57;color:#FFFFFF}
.fa{color:#DCE6E7;font-size:15px;text-decoration:none;padding:4px 2px;border-radius:2px}
.fa:hover{color:#FFFFFF;text-decoration:underline;text-underline-offset:3px}
.ri{border:0;cursor:pointer;color:#E4EEEE;font-size:15px;text-align:left;white-space:nowrap}
.ri:hover{background:#1B2F32}
.lk{border:0;background:transparent;padding:4px 0;color:#5FD0CA;font-size:15px;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
.lk:hover{color:#9FE3DF}
.pr{border:0;border-top:1px solid #1E3134;background:transparent;color:#E4EEEE;cursor:pointer;text-decoration:none;text-align:left}
.pr:hover{background:#1B2F32;color:#E4EEEE}
.tile{border:1px solid #26393C;border-radius:4px;background:transparent;color:#E4EEEE;cursor:pointer;text-decoration:none;text-align:left}
.tile:hover{background:#1B2F32;border-color:#A3B8BA;color:#E4EEEE}
.b2{height:40px;padding:0 14px;border:1px solid #5E7C7F;border-radius:4px;background:transparent;color:#E4EEEE;font-size:15px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;text-decoration:none;box-sizing:border-box}
.b2:hover{background:#1B2F32;border-color:#A3B8BA;color:#E4EEEE}
.niv,.rk{background:transparent}.rk:hover{background:#1B2F32}
.niv:hover{outline:1px solid #A3B8BA;outline-offset:-1px}.niv:focus-visible{outline:2px solid #E4EEEE;outline-offset:-2px}
.tour{background:transparent}.tour:hover{outline:2px solid #0E1B1D;outline-offset:-2px}
.nav{position:relative;height:52px;box-sizing:border-box;padding:7px 34px 0 12px;border:1px solid #5E7C7F;border-radius:4px;display:flex;flex-direction:column;gap:1px;color:#E4EEEE;text-decoration:none;white-space:nowrap;background:transparent;cursor:pointer;text-align:left}
.nav:hover{background:#1B2F32;border-color:#A3B8BA;color:#E4EEEE}'''

ENTETE = '''<header style="height: 56px; flex-shrink: 0; background: #073A43; display: flex; align-items: center; gap: 8px; padding: 0 12px 0 8px; position: relative; z-index: 5">
    <a class="hd" href="N_Garde.dc.html" aria-label="NoraH, page de garde"><svg width="30" height="24" viewBox="0 0 34 28" aria-hidden="true"><path d="M2 14h22M13 3v22M30 3v22" stroke="#E4EEEE" stroke-width="3" fill="none" stroke-linecap="round"/></svg><span style="font-size: 20px; font-weight: 600">NoraH</span></a>
    <nav aria-label="Fil d'Ariane" style="display: flex; align-items: center; gap: 10px; margin-left: 12px; white-space: nowrap">
      <sc-for list="{{fil}}" as="f" hint-placeholder-count="2">
        <sc-if value="{{f.sep}}" hint-placeholder-val="{{ false }}"><svg width="22" height="10" viewBox="0 0 22 10" aria-hidden="true"><path d="M1 5h20M1 1v8M21 1v8" stroke="#E39A4B" stroke-width="1.2"/></svg></sc-if>
        <sc-if value="{{f.lien}}" hint-placeholder-val="{{ true }}"><a class="fa" href="{{f.href}}">{{f.t}}</a></sc-if>
        <sc-if value="{{f.ici}}" hint-placeholder-val="{{ false }}"><span aria-current="page" style="font-size: 15px; font-weight: 600; color: #FFFFFF">{{f.t}}</span></sc-if>
      </sc-for>
    </nav>
    <div style="flex: 1"></div>
    <div style="position: relative; width: 300px">
      <label for="repere" style="position: absolute; left: -9999px">Aller à un local, un étage ou un extincteur</label>
      <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" style="position: absolute; left: 10px; top: 9px"><path d="M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5" stroke="#4A6166" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>
      <input id="repere" autocomplete="off" placeholder="Aller à : CHJ/A/N00/013" style="width: 100%; box-sizing: border-box; height: 36px; border: 0; border-radius: 4px; padding: 0 12px 0 36px; font-size: 15px; color: #0F2A2F; background: #DCE6E7">
    </div>
    <button class="hd" aria-label="Thème clair" title="Thème clair" onClick="{{clairMsg}}" style="width: 40px; padding: 0; justify-content: center"><svg width="20" height="20" viewBox="0 0 18 18" aria-hidden="true" stroke="#E4EEEE" stroke-width="1.5" fill="none" stroke-linecap="round"><circle cx="9" cy="9" r="3.5"/><path d="M9 1.5v2M9 14.5v2M1.5 9h2M14.5 9h2M3.7 3.7l1.4 1.4M12.9 12.9l1.4 1.4M3.7 14.3l1.4-1.4M12.9 5.1l1.4-1.4"/></svg></button>
  </header>'''

RAIL = '''<nav aria-label="Menu principal" style="{{railSt}}">
      <button class="ri" aria-expanded="{{railO}}" aria-label="{{railL}}" title="{{railL}}" onClick="{{basculeRail}}" style="{{railBtn}}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" style="flex-shrink: 0"><path d="{{railIco}}" stroke="#A3B8BA" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><sc-if value="{{railOuvert}}" hint-placeholder-val="{{ false }}"><span style="font-size: 15px; color: #A3B8BA">Réduire le menu</span></sc-if></button>
      <div aria-hidden="true" style="height: 1px; margin: 4px 14px 8px; background: #26393C"></div>
      <sc-for list="{{rail}}" as="r" hint-placeholder-count="8">
        <sc-if value="{{r.sep}}" hint-placeholder-val="{{ false }}"><div aria-hidden="true" style="height: 1px; margin: 8px 14px; background: #26393C"></div></sc-if>
        <sc-if value="{{r.item}}" hint-placeholder-val="{{ true }}">
          <button class="ri" title="{{r.t}}" aria-label="{{r.aria}}" aria-current="{{r.cur}}" onClick="{{r.pick}}" style="{{r.st}}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" style="flex-shrink: 0"><path d="{{r.d}}" stroke="{{r.c}}" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><sc-if value="{{r.ouvert}}" hint-placeholder-val="{{ false }}"><span style="{{r.lab}}">{{r.t}}</span></sc-if></button>
        </sc-if>
      </sc-for>
    </nav>'''

def STATUT(pos):
    return '''<sc-if value="{{aMsg}}" hint-placeholder-val="{{ false }}"><p role="status" style="position: absolute; ''' + pos + '''; z-index: 3; margin: 0; max-width: 520px; padding: 10px 14px; background: #15272A; border: 1px solid #3A5457; border-radius: 4px; font-size: 13px; line-height: 19px; color: #E4EEEE">{{msg}} <button class="lk" onClick="{{fermerMsg}}" style="font-size: 13px; margin-left: 8px">Fermer</button></p></sc-if>'''

# Méthodes communes, injectées dans chaque classe Component.
JS = r'''
 lire() { try { return JSON.parse(sessionStorage.getItem('norahN') || 'null') || {}; } catch (e) { return {}; } }
 ecrire(v) { try { sessionStorage.setItem('norahN', JSON.stringify(Object.assign(this.lire(), v))); } catch (e) {} }
 metiers() {
  return [
   { k: 'locaux', t: 'Locaux', d: 'M4 4h16v16H4zM12 4v7M12 15v5M12 11a4 4 0 0 1 4 4M12 15h4', desc: 'Inventaire des locaux, recherche et demandes de modification.', site: true },
   { k: 'incendie', t: 'Sécurité incendie', d: 'M9 9a3 3 0 0 1 6 0v12H9zM12 6V4h4l2 3M10 4h2M9 13h6', desc: "Extincteurs ; plans d'évacuation, hydrants et centraux à venir.", site: true },
   { k: 'entretien', t: 'Entretien', d: 'M5,11h11l-1.5,9h-8zM4.5,11h12M14,15l6-11', desc: "Constats, encodage des locaux et des sols, fiches d'entretien.", site: true },
   { k: 'maintenance', t: 'Maintenance', d: 'M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z', desc: 'GMAO, documentation et gestion. En préparation.', site: true },
   { k: 'environnement', t: 'Environnement', d: 'M12 3c3 4 6 7 6 11a6 6 0 0 1-12 0c0-4 3-7 6-11zM9 15a3 3 0 0 0 3 3', desc: 'Consommations et relevés de compteurs. En préparation.', site: true },
   { sep: true },
   { k: 'documents', t: 'Documents et BIM', d: 'M4,21h16M6,21V4h12v17M6,9h12M6,14h12M10,21v-3h4v3', site: false },
   { k: 'elements', t: 'Éléments', d: 'M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5', site: false }];
 }
 metier() { const k = this.lire().metier || 'incendie'; return this.metiers().find(m => m.k === k) || this.metiers()[1]; }
 // Pôles : Liste des pôles et Liste des sites (sites actifs), Business Units (sites avec blocs).
 poles() {
  return [
   { c: 'PO1', nom: 'Pôle hospitalier', num: 'Pôle 1', sites: 8, avec: 8 },
   { c: 'PO2', nom: 'Pôle Seniors', num: 'Pôle 2', sites: 11, avec: 6 },
   { c: 'PO3', nom: 'Pôle Enfance', num: 'Pôle 3', sites: 6, avec: 5 },
   { c: 'PO4', nom: 'Pôle Assuétudes', num: 'Pôle 4', sites: 3, avec: 2 },
   { c: 'PO5', nom: 'Pôle Intendance', num: 'Pôle 5', sites: 3, avec: 2 },
   { c: 'PO6', nom: 'Pôle Dispensaire', num: 'Pôle 6', sites: 16, avec: 0 },
   { c: 'PO7', nom: 'Pôle Prélèvements - Laboratoire', num: 'Pôle 7', sites: 55, avec: 0 },
   { c: 'HEL', nom: 'Réseau hospitalier', num: 'HELORA', sites: 1, avec: 0 }];
 }
 // Pôle hospitalier : blocs dessinables de chaque site (Business Units, rang : S-2 = -2, N00 = 0), par ordre alphabétique.
 sites() {
  return [
   { c: 'CHJ', nom: 'Jolimont', ville: 'La Louvière', bl: { A: [-3, 8], Add: [-2, 1], AdG: [-2, 2], B: [-3, 8], C: [-1, 3], CH: [-1, 3], CR: [-1, 2], CU: [-2, 1], D: [-2, 4], E: [-1, 4], EBT: [-3, 1], EC: [-2, 1], EG: [-1, 0], F: [-3, 0], G: [-3, 6], H: [-3, 3], M: [-3, -3], N: [-2, 4], P: [-1, -1], S: [0, 0], T: [-3, 1], V: [-1, 1], ZL: [-2, -2] } },
   { c: 'CHN', nom: 'Nivelles', ville: 'Nivelles', bl: { A: [-1, 5], B: [-1, 5], C: [-1, 2], CEP: [0, 0], D: [-1, 2], E: [0, 1], F: [-2, 4], PKG: [-1, -1], S: [-1, 2] } },
   { c: 'CHT', nom: 'Tubize', ville: 'Tubize', bl: { E: [0, 0], T: [-1, 5] } },
   { c: 'CHL', nom: 'Lobbes', ville: 'Lobbes', bl: { A: [0, 5], ADL: [-1, 0], B: [0, 3], C: [0, 3], D: [0, 5], E: [0, 0], SU: [0, 0], T: [0, 1] } },
   { c: 'CHW', nom: 'Warquignies', ville: 'Boussu', bl: { A: [-2, 2], B: [-1, 4], C: [-2, 3], D: [-1, 2] } },
   { c: 'CON', nom: 'Constantinople', ville: 'Mons', bl: { A: [0, 3], P: [-1, 3], T: [-1, 8] } },
   { c: 'KEN', nom: 'Kennedy', ville: 'Mons', bl: { A: [-1, 6], AB: [0, 0], B: [-1, 7], C: [-1, 6], D: [-2, 7], F: [-2, 3], G: [-1, 3], H: [-1, 4], L: [-1, 0], P: [-1, -1], Q: [-1, -1], R: [-1, -1], U: [-1, 0] } },
   { c: 'HDN', nom: 'Hôtel du Nord', ville: 'Lobbes', bl: { A: [-2, 1] } }];
 }
 site() { const c = this.lire().site || 'CHJ'; return this.sites().find(s => s.c === c) || this.sites()[0]; }
 code(r) { return r < 0 ? 'S' + r : 'N' + String(r).padStart(2, '0'); }
 etendue(s) { let lo = 0, hi = 0; for (const b in s.bl) { lo = Math.min(lo, s.bl[b][0]); hi = Math.max(hi, s.bl[b][1]); } return [lo, hi]; }
 entete(fil) {
  return { fil: fil.map((f, i) => ({ t: f[0], href: f[1] || '', lien: !!f[1], ici: !f[1], sep: i > 0 })),
   clairMsg: () => this.setState({ msg: "Le thème clair reprend ces écrans avec les couleurs claires d'Helora. Il n'est pas dessiné dans cette maquette." }) };
 }
 railVals(onSite) {
  const o = !!this.state.ouvert, mk = this.metier().k, W = o ? 232 : 56;
  const rail = this.metiers().map(m => {
   if (m.sep) return { sep: true, item: false };
   const act = m.k === mk;
   return { sep: false, item: true, t: m.t, d: m.d, ouvert: o, cur: act ? 'page' : 'false', aria: m.t + (act ? ', écran actuel' : ''), c: act ? '#5FD0CA' : '#A3B8BA',
    st: 'width: 100%; height: 48px; flex-shrink: 0; display: flex; align-items: center; gap: 14px; padding: 0 0 0 14px; border-left: 3px solid ' + (act ? '#5FD0CA' : 'transparent') + '; background: ' + (act ? '#173A3C' : 'transparent') + ';',
    lab: 'font-size: 15px; color: ' + (act ? '#FFFFFF' : '#E4EEEE') + (act ? '; font-weight: 600' : ''),
    pick: () => {
     if (!m.site) { this.setState({ ouvert: false, msg: m.t + " s'ouvre directement, sans choix de pôle ni de site. Cette page n'est pas dessinée dans cette maquette." }); return; }
     this.ecrire({ metier: m.k }); this.setState({ ouvert: false, msg: '' }); if (onSite) onSite(m);
    } };
  });
  return { rail: rail, railO: o ? 'true' : 'false', railOuvert: o, railL: o ? 'Réduire le menu' : 'Ouvrir le menu',
   railIco: o ? 'M15 6l-6 6 6 6' : 'M4 7h16M4 12h16M4 17h16',
   railSt: 'position: absolute; left: 0; top: 0; z-index: 4; width: ' + W + 'px; height: 712px; box-sizing: border-box; padding-top: 8px; display: flex; flex-direction: column; background: #15272A; border-right: 1px solid ' + (o ? '#3A5457' : '#26393C') + ';',
   railBtn: 'width: 100%; height: 48px; flex-shrink: 0; display: flex; align-items: center; gap: 14px; padding: 0 0 0 17px; background: transparent;',
   basculeRail: () => this.setState({ ouvert: !this.state.ouvert }),
   msg: this.state.msg || '', aMsg: !!this.state.msg, fermerMsg: () => this.setState({ msg: '' }) };
 }
'''

def page(titre, corps, classe, larg=1366, haut=768):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
{CSS}
</style>
</helmet>
{corps}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{larg},"height":{haut}}}}}'>
class Component extends DCLogic {{
{classe.replace('/*COMMUN*/', JS)}
}}
</script>
</body>
</html>
'''
