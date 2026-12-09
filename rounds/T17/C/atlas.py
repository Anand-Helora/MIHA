"""T17, table C : maquette HTML autonome de l'écran Scr_Projets (atlas), 1366 x 768, thèmes sombre et clair.
Lit rounds/T17/data/projets_actifs.json et rounds/T17/C/carte_simplifiee.json (produit par carte.py).
Écrit rounds/T17/C/maquette_atlas.html. Aucun chiffre n'est écrit à la main : tout est calculé dans la page à partir du JSON.
Usage : python3 rounds/T17/C/carte.py && python3 rounds/T17/C/atlas.py"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from garde6 import EMBLEMES

PROJ = json.load(open(os.path.join(ICI, '..', 'data', 'projets_actifs.json'), encoding='utf-8'))
CARTE = json.load(open(os.path.join(ICI, 'carte_simplifiee.json'), encoding='utf-8'))

# zones cliquables des communes (rectangles englobants, comme les boutons transparents Power Apps)
def bbox(d):
    x = y = 0; xs, ys = [], []
    for seg in re.findall(r'[Ml][^Mlz]*', d):
        nums = [int(n) for n in re.findall(r'-?\d+', seg[1:])]
        if seg[0] == 'M':
            x, y = nums[0], nums[1]; xs.append(x); ys.append(y)
        else:
            for i in range(0, len(nums), 2):
                x += nums[i]; y += nums[i + 1]; xs.append(x); ys.append(y)
    return [max(0, min(xs)), max(0, min(ys)), min(720, max(xs)), min(430, max(ys))]

for v, c in CARTE['communes'].items():
    c['bbox'] = bbox(c['d'])

ICO_RAIL = {  # rail : emblèmes (trait + détail chaud) ; documents et éléments : ICO de tools/design.py
    **{k: (d, a) for k, t, d, a in EMBLEMES},
    'projets': ('M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z'),  # tour 2 : tracé de la table A
    'documents': ('M4,21h16M6,21V4h12v17M6,9h12M6,14h12M10,21v-3h4v3', ''),
    'elements': ('M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5', ''),
}
RAIL = [('locaux', 'Locaux'), ('incendie', 'Sécurité incendie'), ('entretien', 'Entretien'), ('maintenance', 'Maintenance'),
        ('environnement', 'Environnement'), ('projets', 'Projets'), ('documents', 'Documents et BIM'), ('elements', 'Éléments')]
NOMS = {'CHJ': 'Jolimont', 'KEN': 'Kennedy', 'CHW': 'Warquignies', 'CON': 'Constantinople', 'CHL': 'Lobbes', 'CHN': 'Nivelles',
        'CHT': 'Tubize', 'LNI': 'Laboratoire de Nimy', 'HEL': 'HELORA, transversal'}

HTML = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>MIHA · Projets · Atlas (maquette T17 table C)</title>
<style>
:root{--Marque:#073A43;--MarqueSurvol:#0A4650;--Fond:#0E1B1D;--Surface:#15272A;--Trait:#26393C;--TraitFort:#3A5457;--Encre:#E4EEEE;--Encre2:#A3B8BA;
--Accent:#2BB5AF;--AccentTexte:#5FD0CA;--Chaud:#E39A4B;--Actif:#173A3C;--Danger:#F2867D;--Alerte:#E0A84A;--Discret:#4A6166;--Champ:#DCE6E7;--ChampTexte:#0F2A2F;
--SurMarque:#B9CCCD;--Voile:rgba(255,255,255,.06);--Ouest:#8FB3E0;--Ph1:#2D5759;--Ph2:#3C7F7D;--Ph3:#4FAAA6;--Ph4:#8BD9D4;--SurAccent:#0E1B1D}
body.clair{--Marque:#044550;--MarqueSurvol:#06363F;--Fond:#F3F6F6;--Surface:#FFFFFF;--Trait:#D6E0E1;--TraitFort:#A9BCBE;--Encre:#0F2A2F;--Encre2:#4A6166;
--Accent:#009E99;--AccentTexte:#007A75;--Chaud:#B8610F;--Actif:#E0F1EF;--Danger:#B3261E;--Alerte:#9A5B00;--Discret:#8DA3A6;--Champ:#FFFFFF;
--SurMarque:#D6E0E1;--Voile:rgba(4,69,80,.06);--Ouest:#3F6FA8;--Ph1:#B9DEDB;--Ph2:#7CC3BF;--Ph3:#2E9C97;--Ph4:#0B5F5B;--SurAccent:#FFFFFF}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1366px;height:768px;overflow:hidden;background:var(--Fond);color:var(--Encre);font-family:"Segoe UI",Inter,"Open Sans",sans-serif;font-size:13px;position:relative}
.abs{position:absolute}
button{font:inherit;color:inherit;background:transparent;border:0;cursor:pointer}
#entete{left:0;top:0;width:1366px;height:56px;background:var(--Marque);color:#fff;display:flex;align-items:center}
#marque{position:absolute;left:8px;top:8px;width:118px;height:40px;display:flex;align-items:center;gap:8px;padding-left:12px;font-size:20px;font-weight:600}
#sepm{position:absolute;left:132px;top:16px;width:1px;height:24px;background:rgba(255,255,255,.25)}
#fil{position:absolute;left:146px;top:0;height:56px;display:flex;align-items:center;gap:0;font-size:14.6px;color:var(--SurMarque)}
#fil .it{padding:6px 4px;border-radius:2px;white-space:nowrap}#fil .it.lien:hover{background:var(--MarqueSurvol)}
#fil .der{color:#fff;font-weight:600}#fil svg.cote{margin:0 6px}
#aller{position:absolute;left:918px;top:10px;width:300px;height:36px;background:var(--Champ);color:#667;display:flex;align-items:center;padding-left:36px;font-size:14.6px;color:#5d7275}
#aller svg{position:absolute;left:10px;top:9px}
#theme{position:absolute;left:1230px;top:8px;width:128px;height:40px;border:1px solid rgba(255,255,255,.35);color:#fff;display:flex;align-items:center;gap:8px;padding-left:12px;font-size:14.6px}
#rail{left:0;top:56px;width:56px;height:712px;background:var(--Surface);border-right:1px solid var(--Trait)}
.ri{position:absolute;left:0;width:56px;height:48px;display:flex;align-items:center;justify-content:center}
.ri.actif{background:var(--Actif)}.ri.actif::before{content:"";position:absolute;left:0;top:0;width:3px;height:48px;background:var(--AccentTexte)}
.rsep{position:absolute;left:12px;width:32px;height:1px;background:var(--Trait)}
.ri .bulle{display:none;position:absolute;left:60px;top:10px;background:var(--Surface);border:1px solid var(--TraitFort);padding:5px 8px;white-space:nowrap;z-index:9;font-size:12px}
.ri:hover .bulle{display:block}
h1{font-size:26px;font-weight:600;letter-spacing:-.2px}
.sous{color:var(--Encre2);font-size:13px}
.btn{height:40px;padding:0 16px;white-space:nowrap;border:1px solid var(--TraitFort);display:flex;align-items:center;gap:8px;font-size:14px;color:var(--Encre)}
.btn:hover{background:var(--Voile)}
.btn.plein{background:var(--AccentTexte);border-color:var(--AccentTexte);color:var(--SurAccent);font-weight:600}
#bandeau{left:72px;top:124px;width:1278px;height:62px;background:var(--Surface);border:1px solid var(--Trait);display:flex}
.cel{flex:1;padding:8px 14px 0;border-left:1px solid var(--Trait);position:relative}.cel:first-child{border-left:0;flex:.75}
.cel .l{font-size:12.5px;color:var(--Encre2)}.cel .v{font-size:19px;font-weight:600;margin-top:1px;font-variant-numeric:tabular-nums}
.cel .v small{font-size:12px;font-weight:400;color:var(--Encre2);margin-left:6px}
.cel .cv{position:absolute;left:14px;right:14px;bottom:7px;height:3px;background:var(--Trait)}.cel .cv i{display:block;height:3px;background:var(--Chaud)}
#onglets{left:72px;top:196px;height:36px;display:flex;align-items:stretch;font-size:13.5px}
.og{padding:0 12px;display:flex;align-items:center;color:var(--Encre);position:relative;white-space:nowrap}
.og b{font-weight:400;color:var(--Encre2);margin-left:6px}
.og.on{background:var(--Actif);color:var(--AccentTexte);font-weight:600}.og.on b{color:var(--AccentTexte)}
.og.on::after{content:"";position:absolute;left:8px;right:8px;bottom:0;height:2px;background:var(--Chaud)}
.og:hover{background:var(--Voile)}
.ogl{display:flex;align-items:center;color:var(--Encre2);padding:0 10px 0 0;font-size:13px}.ogl.p2{padding-left:22px}
#carteBox{left:72px;top:240px;width:720px;height:430px;border:1px solid var(--Trait);overflow:hidden}
#carteBox img,#carteBox svg.dyn{position:absolute;left:0;top:0;width:720px;height:430px}
.zone{position:absolute;background:transparent}
.zone.c:hover{outline:1px dashed var(--Chaud);outline-offset:-1px}
.zone.b{border-radius:24px}.zone.b:hover{background:rgba(227,154,75,.16)}
#legende{left:72px;top:676px;width:720px;height:22px;display:flex;align-items:center;gap:16px;font-size:12px;color:var(--Encre2);white-space:nowrap}
.pt{display:inline-block;width:10px;height:10px;border-radius:5px;margin-right:6px;vertical-align:-1px}
#aide{left:72px;top:704px;width:720px;height:52px;border-top:1px solid var(--Trait);display:flex;align-items:center;gap:10px;font-size:13px;color:var(--Encre2)}
#aide .sel{color:var(--Encre);font-weight:600}
#aide .eff{color:var(--AccentTexte);text-decoration:underline;margin-left:auto}
#droite{left:808px;top:240px;width:542px;height:520px}
.tt{font-size:14px;font-weight:600;display:flex;align-items:baseline;gap:8px}.tt span{font-weight:400;font-size:12px;color:var(--Encre2)}
table{border-collapse:collapse;width:100%;font-size:12.5px;font-variant-numeric:tabular-nums}
th{font-weight:400;color:var(--Encre2);text-align:left;font-size:11.5px;height:20px;border-bottom:1px solid var(--Trait)}
td{height:26px;border-bottom:1px solid var(--Trait);white-space:nowrap}
tr.l{cursor:pointer}tr.l:hover td{background:var(--Voile)}tr.on td{background:var(--Actif)}tr.on td:first-child{box-shadow:inset 3px 0 var(--Chaud)}
tr.off td{color:var(--Discret)}
.r{text-align:right}.cd{font-weight:600;padding-left:8px;width:50px}
.barre{display:flex;height:8px;width:120px;background:var(--Trait)}.barre i{display:block;height:8px}
.vide{color:var(--Encre2);font-style:italic}
.bloc{border-top:1px solid var(--TraitFort);padding-top:8px}
.lg{display:flex;justify-content:space-between;align-items:baseline;font-size:12.5px;height:22px}
.lg .n{font-weight:600;font-variant-numeric:tabular-nums}
.pos{color:var(--Danger)}.neg{color:var(--AccentTexte)}
.cov{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:6px}
.cov div{font-size:12px;color:var(--Encre2)}.cov b{display:block;font-size:15px;color:var(--Encre);font-weight:600}
.cov i{display:block;height:3px;background:var(--Trait);margin-top:4px}.cov i u{display:block;height:3px;background:var(--Chaud)}
#info{position:absolute;display:none;background:var(--Surface);border:1px solid var(--TraitFort);padding:6px 10px;font-size:12px;z-index:20;pointer-events:none;white-space:nowrap}
</style></head>
<body>
<div id="entete" class="abs">
  <button id="marque" title="Page de garde"><svg width="30" height="24" viewBox="0 0 34 28"><path d="M2 14h22M13 3v22M30 3v22" stroke="#E4EEEE" stroke-width="3" fill="none" stroke-linecap="round"/></svg>MIHA</button>
  <div id="sepm"></div>
  <div id="fil"></div>
  <div id="aller"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#4A6166" stroke-width="1.5" stroke-linecap="round"><path d="M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5"/></svg>Aller à : 000021, 23/3001715, CHJ</div>
  <button id="theme" onclick="basculer()"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path id="icoTheme" d=""/></svg><span id="lblTheme"></span></button>
</div>
<div id="rail" class="abs"></div>

<div class="abs" style="left:72px;top:64px;width:900px">
  <h1>Atlas des projets</h1>
  <div class="sous" id="sousTitre"></div>
</div>
<div class="abs" style="right:16px;top:70px;display:flex;gap:8px">
  <button class="btn" title="Scr_ProjRegistre"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 6h10M10 12h10M10 18h10M4 6h2M4 12h2M4 18h2"/></svg><span id="btnReg"></span></button>
  <button class="btn" title="Scr_ProjSynthese"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M7 9V3h10v6M7 17H4v-8h16v8h-3M7 14h10v7H7z"/></svg>Synthèse A4</button>
  <button class="btn plein" title="Réservé à qui peut modifier la Liste des projets"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h9l4 4v4M5 3v18h6M8 9h6M8 13h3M14 20v-2l5-5 2 2-5 5z"/></svg>Mettre à jour</button>
</div>

<div id="bandeau" class="abs"></div>
<div id="onglets" class="abs"></div>
<div id="carteBox" class="abs"></div>
<div id="legende" class="abs"></div>
<div id="aide" class="abs"></div>
<div id="droite" class="abs"></div>
<div id="info"></div>

<script>
const P = __PROJ__;
const CARTE = __CARTE__;
const ICO = __ICO__;
const RAIL = __RAIL__;
const NOMS = __NOMS__;
const PHASES = ['Faisabilité','Programmation','Projet','Exécution'];
const SUIVI = '08/12/2026';
let S = {site:'', ville:'', phase:'', bassin:''};

const nf = new Intl.NumberFormat('fr-BE',{maximumFractionDigits:0});
const eur = v => nf.format(v).replace(/ | /g,' ') + ' €';
const meur = v => (v/1e6).toLocaleString('fr-BE',{minimumFractionDigits:2,maximumFractionDigits:2}) + ' M€';
const css = k => getComputedStyle(document.body).getPropertyValue('--'+k).trim();
const sombre = () => !document.body.classList.contains('clair');
const villeDe = p => p.city || '';

function filtre(sansSite){
  return P.filter(p => (!S.phase || p.phase===S.phase) && (!S.bassin || p.basin===S.bassin)
    && (sansSite || ((!S.site || p.site===S.site) && (!S.ville || villeDe(p)===S.ville))));
}
const somme = (t,f) => t.reduce((a,p)=>a+(p[f]??0),0);
const nb = (t,f) => t.filter(p=>p[f]!==null && p[f]!==undefined).length;

function libSel(){
  const l=[];
  if(S.bassin) l.push('Bassin '+S.bassin);
  if(S.ville) l.push(S.ville);
  if(S.site) l.push(S.site+' '+NOMS[S.site]);
  if(S.phase) l.push(S.phase);
  return l.join(' · ');
}

function entete(){
  const cote = '<svg class="cote" width="22" height="10" viewBox="0 0 22 10"><path d="M1 5h20M1 1v8M21 1v8" stroke="#E39A4B" stroke-width="1.2"/></svg>';
  const e = ICO.projets;
  const emb = `<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right:8px"><path d="${e[0]}" stroke="#fff"/><path d="${e[1]}" stroke="#E39A4B"/></svg>`;
  const s = libSel();
  let h = emb + `<span class="it lien">Projets</span>` + cote + `<span class="it ${s?'lien':'der'}">Atlas</span>`;
  if(s) h += cote + `<span class="it der">${s}</span>`;
  document.getElementById('fil').innerHTML = h;
  document.getElementById('icoTheme').setAttribute('d', sombre() ? 'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4' : 'M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z');
  document.getElementById('lblTheme').textContent = sombre() ? 'Thème clair' : 'Vert sombre';
}

function rail(){
  let h = `<div class="ri" style="top:8px"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="${css('Encre2')}" stroke-width="1.5" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span class="bulle">Ouvrir le menu</span></div>`;
  h += '<div class="rsep" style="top:60px;left:14px;width:28px"></div>';
  RAIL.forEach(([k,t],i)=>{
    const y = 64 + i*48, on = k==='projets';
    if(i===6) h += `<div class="rsep" style="top:${y}px"></div>`;  // tour 2 : séparateur après Projets (Ordre = 7)
    const [d,a] = ICO[k];
    const c = on ? css('AccentTexte') : css('Encre2');
    h += `<div class="ri${on?' actif':''}" style="top:${y}px"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="${d}" stroke="${c}"/>${a?`<path d="${a}" stroke="${css('Chaud')}"/>`:''}</svg><span class="bulle">${t}${on?', module actuel':''}</span></div>`;
  });
  document.getElementById('rail').innerHTML = h;
}

function bandeau(){
  const t = filtre(false), n = t.length;
  const sites = new Set(t.map(p=>p.site)).size;
  document.getElementById('sousTitre').textContent =
    `${P.length} projets en cours (faisabilité, programmation, projet, exécution) · suivi budgétaire au ${SUIVI} · montants TVAC`;
  document.getElementById('btnReg').textContent = `Registre · ${n}`;
  const cell = (l,f) => { const k=nb(t,f); const v = k ? meur(somme(t,f)) : 'non renseigné';
    return `<div class="cel" title="${k?eur(somme(t,f)):''}"><div class="l">${l}</div><div class="v"${k?'':' style="font-size:15px;color:var(--Encre2);font-weight:400;padding-top:4px"'}>${v}<small>${k} / ${n} renseignés</small></div><div class="cv"><i style="width:${n?100*k/n:0}%"></i></div></div>`; };
  document.getElementById('bandeau').innerHTML =
    `<div class="cel"><div class="l">Projets ${S.site||S.ville||S.phase||S.bassin?'sélectionnés':'en cours'}</div><div class="v">${n}<small>${sites} site${sites>1?'s':''}</small></div></div>`
    + cell('Budget TVAC','budget') + cell('Estimation revue TVAC','revised') + cell('Engagé TVAC','engaged') + cell('Facturé TVAC','invoiced');
}

function onglets(){
  const base = P.filter(p=>(!S.site||p.site===S.site)&&(!S.ville||villeDe(p)===S.ville));
  const bp = base.filter(p=>!S.bassin||p.basin===S.bassin);
  const bb = base.filter(p=>!S.phase||p.phase===S.phase);
  let h = '<div class="ogl">Phase</div>';
  h += `<button class="og${!S.phase?' on':''}" onclick="S.phase='';maj()">Toutes<b>${bp.length}</b></button>`;
  PHASES.forEach(ph=>{ h += `<button class="og${S.phase===ph?' on':''}" onclick="S.phase=S.phase==='${ph}'?'':'${ph}';maj()">${ph}<b>${bp.filter(p=>p.phase===ph).length}</b></button>`; });
  h += '<div class="ogl p2">Bassin</div>';
  h += `<button class="og${!S.bassin?' on':''}" onclick="S.bassin='';maj()">Tous<b>${bb.length}</b></button>`;
  ['Est','Ouest'].forEach(b=>{ h += `<button class="og${S.bassin===b?' on':''}" onclick="S.bassin=S.bassin==='${b}'?'':'${b}';S.site='';S.ville='';maj()">${b}<b>${bb.filter(p=>p.basin===b).length}</b></button>`; });
  document.getElementById('onglets').innerHTML = h;
}

// --- même logique que CarteProjetsSvg (Power Fx) : fond constant + couche dynamique
function fondSvg(){
  const s = sombre();
  return `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 720 430'><rect width='720' height='430' fill='${s?'#122326':'#EEF3F3'}'/><path d='${CARTE.fond}' fill='${s?'#1A3034':'#DDE6E7'}' stroke='${s?'#2C4448':'#FFFFFF'}' stroke-width='.8' stroke-linejoin='round'/></svg>`;
}
function dynSvg(counts){
  const s = sombre();
  const bo=s?'#2C4448':'#FFFFFF', ce=s?'#1F5A57':'#BFE3E0', co=s?'#2E4A66':'#C9D8EC', be=s?'#2BB5AF':'#007A75', bw=s?'#8FB3E0':'#3F6FA8',
        tx=s?'#E4EEEE':'#0F2A2F', ch=s?'#E39A4B':'#B8610F', su=s?'#0E1B1D':'#FFFFFF';
  let o = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 720 430' font-family='Segoe UI' font-size='12' stroke-linejoin='round'>";
  for(const [v,c] of Object.entries(CARTE.communes)){
    const sel = v===S.ville;
    o += `<path d='${c.d}' fill='${c.Bassin==='Est'?ce:co}' fill-opacity='${!S.ville||sel?1:.45}' stroke='${sel?ch:bo}' stroke-width='${sel?2:.8}'/>`;
  }
  for(const c of CARTE.sites){
    const n = counts[c.Site]||0; if(!n) continue;
    const sel = c.Site===S.site, r = Math.round(9+2.2*Math.sqrt(n)), g = c.cote==='g';
    const dim = (S.site && !sel) || (S.ville && c.Ville!==S.ville);
    o += `<circle cx='${c.x}' cy='${c.y}' r='${r}' fill='${c.Bassin==='Est'?be:bw}' fill-opacity='${dim?.5:1}' stroke='${sel?ch:su}' stroke-width='${sel?3:1.5}'/>`
       + `<text x='${c.x}' y='${c.y+4}' text-anchor='middle' font-weight='700' fill='${su}'>${n}</text>`
       + `<text x='${g?c.x-r-5:c.x+r+5}' y='${c.y+4}' text-anchor='${g?'end':'start'}' font-weight='600' fill='${tx}'>${c.Site}</text>`;
  }
  return o + '</svg>';
}
let mesure = {};
function carte(){
  const t = filtre(true), counts = {};
  t.forEach(p=>counts[p.site]=(counts[p.site]||0)+1);
  const f = fondSvg(), d = dynSvg(counts);
  mesure = {fond: f.length, dyn: d.length, dynUrl: encodeURIComponent(d).length, fondUrl: encodeURIComponent(f).length};
  let h = `<img alt="" src="data:image/svg+xml;utf8,${encodeURIComponent(f)}"><img alt="" src="data:image/svg+xml;utf8,${encodeURIComponent(d)}">`;
  // boutons transparents : communes d'abord (dessous), bulles ensuite (dessus), comme l'ordre Z des contrôles Power Apps
  for(const [v,c] of Object.entries(CARTE.communes)){
    const [x0,y0,x1,y1] = c.bbox;
    const n = t.filter(p=>p.city===v).length;
    h += `<button class="zone c" style="left:${x0}px;top:${y0}px;width:${x1-x0}px;height:${y1-y0}px" data-i="${v} · ${n} projet${n>1?'s':''}${v==='Mons'?' (KEN, CON ; Nimy a sa bulle)':''}" onclick="S.ville=S.ville==='${v}'?'':'${v}';S.site='';maj()"></button>`;
  }
  for(const c of CARTE.sites){
    const n = counts[c.Site]||0; if(!n) continue;
    h += `<button class="zone b" style="left:${c.x-24}px;top:${c.y-24}px;width:48px;height:48px" data-i="${c.Site} ${NOMS[c.Site]} · ${c.Ville} · ${n} projet${n>1?'s':''}" onclick="S.site=S.site==='${c.Site}'?'':'${c.Site}';S.ville='';maj()"></button>`;
  }
  h += `<div style="position:absolute;left:16px;top:12px;font-size:11px;letter-spacing:2px;color:var(--Encre2)">HAINAUT · BRABANT WALLON</div>`;
  h += `<svg style="position:absolute;left:16px;top:396px" width="120" height="24"><path d="M1 14v6h97v-6" stroke="${css('Encre2')}" fill="none"/><text x="50" y="12" text-anchor="middle" font-size="11" fill="${css('Encre2')}">10 km</text></svg>`;
  h += `<svg style="position:absolute;left:690px;top:12px" width="18" height="30" viewBox="0 0 18 30"><path d="M9 2 4 16l5-3 5 3z" fill="${css('Encre2')}"/><text x="9" y="28" text-anchor="middle" font-size="11" fill="${css('Encre2')}">N</text></svg>`;
  const box = document.getElementById('carteBox'); box.innerHTML = h;
  box.querySelectorAll('.zone').forEach(z=>{
    z.onmousemove = e=>{const i=document.getElementById('info'); i.style.display='block'; i.textContent=z.dataset.i; i.style.left=(e.clientX+14)+'px'; i.style.top=(e.clientY+14)+'px';};
    z.onmouseleave = ()=>document.getElementById('info').style.display='none';
  });
  const sansLieu = t.filter(p=>!p.city).length;
  document.getElementById('legende').innerHTML =
    `<span><i class="pt" style="background:${sombre()?'#2BB5AF':'#007A75'}"></i>Bassin Est</span><span><i class="pt" style="background:${sombre()?'#8FB3E0':'#3F6FA8'}"></i>Bassin Ouest</span>`
    + `<span>une bulle par hôpital, surface = nombre de projets</span><span style="margin-left:auto">${sansLieu} sans lieu (HEL), compté</span>`;
  const s = libSel();
  document.getElementById('aide').innerHTML = s
    ? `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="${css('Chaud')}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16l-6 7v6l-4 2v-8z"/></svg>Sélection : <span class="sel">${s}</span> · ${filtre(false).length} projets<button class="eff" onclick="S={site:'',ville:'',phase:'',bassin:''};maj()">Effacer la sélection</button>`
    : `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="${css('Encre2')}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-6-6-6-11a6 6 0 0 1 12 0c0 5-6 11-6 11zM12 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"/></svg>Cliquez une bulle pour un hôpital, une commune pour tous ses hôpitaux. Un second clic retire le filtre.`;
}

function droite(){
  const t = filtre(false);
  const tous = filtre(true);
  const sites = [...new Set(P.map(p=>p.site))].sort((a,b)=>P.filter(p=>p.site===b).length-P.filter(p=>p.site===a).length);
  let h = `<div class="tt">Par hôpital <span>projets de la phase et du bassin choisis · clic = filtre</span></div><table style="margin-top:4px"><tr><th style="padding-left:8px">Site</th><th></th><th class="r">Projets</th><th style="padding-left:14px">Phases</th><th class="r">Budget TVAC</th><th class="r" style="padding-right:8px">Renseignés</th></tr>`;
  for(const s of sites){
    const r = tous.filter(p=>p.site===s), n = r.length, k = nb(r,'budget');
    const on = S.site===s || (S.ville && r.length && r[0].city===S.ville), off = (S.site && S.site!==s) || (S.ville && !on) || !n;
    const bar = PHASES.map((ph,i)=>{const m=r.filter(p=>p.phase===ph).length; return m?`<i style="width:${100*m/Math.max(n,1)}%;background:var(--Ph${i+1})" title="${ph} ${m}"></i>`:'';}).join('');
    h += `<tr class="l${on?' on':''}${off?' off':''}" onclick="S.site=S.site==='${s}'?'':'${s}';S.ville='';maj()"><td class="cd">${s}</td><td>${NOMS[s]}</td><td class="r">${n}</td><td style="padding-left:14px"><div class="barre">${bar}</div></td>`
      + `<td class="r">${k?eur(somme(r,'budget')):'<span class="vide">non renseigné</span>'}</td><td class="r" style="padding-right:8px">${k} / ${n}</td></tr>`;
  }
  h += '</table>';
  h += `<div style="display:flex;gap:12px;font-size:11px;color:var(--Encre2);margin:5px 0 0 8px">${PHASES.map((ph,i)=>`<span><i class="pt" style="background:var(--Ph${i+1});border-radius:0;width:8px;height:8px"></i>${ph}</span>`).join('')}</div>`;
  // écart et engagement : seulement là où les deux montants existent
  const e = t.filter(p=>p.budget!==null && p.budget>0 && p.revised!==null);  // T17 tour 2 : règle R2 de la table B (budget > 0)
  const ec = e.reduce((a,p)=>a+p.revised-p.budget,0);
  const g = t.filter(p=>p.budget!==null && p.budget>0 && p.engaged!==null);
  const tx = g.length ? 100*somme(g,'engaged')/somme(g,'budget') : null;
  const dep = e.filter(p=>p.revised>p.budget).sort((a,b)=>(b.revised-b.budget)-(a.revised-a.budget));
  const sur = g.filter(p=>p.engaged>p.budget);
  h += `<div class="bloc" style="margin-top:10px"><div class="tt">À surveiller <span>calculé seulement où les deux montants existent</span></div>`
    + `<div class="lg"><span>Écart estimation revue − budget, sur ${e.length} projet${e.length>1?'s':''} (budget &gt; 0)</span><span class="n ${ec>0?'pos':'neg'}">${e.length?(ec>0?'+':'')+eur(ec):'aucun projet comparable'}</span></div>`
    + `<div class="lg"><span>Taux d’engagement (engagé / budget), sur ${g.length} projet${g.length>1?'s':''}</span><span class="n">${tx===null?'non calculable':tx.toLocaleString('fr-BE',{maximumFractionDigits:1})+' %'}</span></div>`
    + `<div class="lg"><span>Estimation au-dessus du budget · engagé au-dessus du budget</span><span class="n ${dep.length?'pos':''}">${dep.length} · ${sur.length}</span></div>`;
  dep.slice(0,2).forEach(p=>{ h += `<div class="lg" style="color:var(--Encre2)"><span>${p.id} ${p.site} · ${p.title.length>44?p.title.slice(0,43)+'…':p.title}</span><span class="pos">+${eur(p.revised-p.budget)}</span></div>`; });
  h += '</div>';
  const n = t.length;
  h += `<div class="bloc" style="margin-top:8px"><div class="tt">À compléter <span>montants non renseignés sur ${n} projets · ouvre le registre filtré</span></div><div class="cov">`
    + [['Budget','budget'],['Estimation revue','revised'],['Engagé','engaged'],['Facturé','invoiced']].map(([l,f])=>{const k=nb(t,f); return `<div>${l}<b>${n-k} manquants</b><i><u style="width:${n?100*k/n:0}%"></u></i></div>`;}).join('')
    + '</div></div>';
  document.getElementById('droite').innerHTML = h;
}

function maj(){ entete(); rail(); bandeau(); onglets(); carte(); droite(); }
function basculer(){ document.body.classList.toggle('clair'); maj(); }
if(location.hash.includes('clair')) document.body.classList.add('clair');
const m = location.hash.match(/site=([A-Z]{3})/); if(m) S.site = m[1];
const v = location.hash.match(/ville=([^&]+)/); if(v) S.ville = decodeURIComponent(v[1]);
const ph = location.hash.match(/phase=([^&]+)/); if(ph) S.phase = decodeURIComponent(ph[1]);
maj();
</script></body></html>'''

html = (HTML.replace('__PROJ__', json.dumps(PROJ, ensure_ascii=False))
        .replace('__CARTE__', json.dumps(CARTE, ensure_ascii=False))
        .replace('__ICO__', json.dumps(ICO_RAIL, ensure_ascii=False))
        .replace('__RAIL__', json.dumps(RAIL, ensure_ascii=False))
        .replace('__NOMS__', json.dumps(NOMS, ensure_ascii=False)))
open(os.path.join(ICI, 'maquette_atlas.html'), 'w', encoding='utf-8').write(html)
print('maquette_atlas.html', len(html.encode()), 'octets')
