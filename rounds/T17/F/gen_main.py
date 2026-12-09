"""Génère project/Main.dc.html : atlas interactif (carte, filtres, chiffres) au format Design Component."""
import json, os

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
OUT = os.path.join(ICI, 'canvas', 'project')
os.makedirs(OUT, exist_ok=True)
FOND = '/_blob/cb06ae999bfb865a36522efec4337bc7'

P = json.load(open(os.path.join(DATA, 'projets_actifs.json'), encoding='utf-8'))
PH = ['Faisabilité', 'Programmation', 'Projet', 'Exécution']
rows = [[p['id'], p['site'], PH.index(p['phase']), p['budget'], p['revised'], p['engaged'], p['invoiced'],
         p['title'][:46]] for p in P]
data = json.dumps(rows, ensure_ascii=False, separators=(',', ':'))

EMB = {
    'locaux': ('M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4', 'M4 4.5h16M4 3v3M20 3v3'),
    'incendie': ('M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14', 'M9 15h6'),
    'entretien': ('M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11', 'M5 3v4M3 5h4'),
    'maintenance': ('M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z',
                    'M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'),
    'environnement': ('M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),
    'projets': ('M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z'),
    'bim': ('M4,21h16M6,21V4h12v17M6,9h12M6,14h12M10,21v-3h4v3', ''),
    'elements': ('M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5', ''),
}
NOMS = {'locaux': 'Locaux', 'incendie': 'Sécurité incendie', 'entretien': 'Entretien', 'maintenance': 'Maintenance',
        'environnement': 'Environnement', 'projets': 'Projets', 'bim': 'Bâtiments', 'elements': 'Éléments'}


def ico(k, trait='#A3B8BA', chaud='#E39A4B', sz=22):
    t, c = EMB[k]
    return (f'<svg aria-hidden="true" width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{t}" stroke="{trait}"></path>'
            + (f'<path d="{c}" stroke="{chaud}"></path>' if c else '') + '</svg>')


rail = []
for i, k in enumerate(['locaux', 'incendie', 'entretien', 'maintenance', 'environnement', 'projets', 'bim', 'elements']):
    if k == 'bim':
        rail.append('<div style="width: 28px; height: 1px; background: #26393C; margin: 4px 14px"></div>')
    on = k == 'projets'
    rail.append(f'<a href="{"Main.dc.html" if on else "Garde.dc.html"}" aria-label="{NOMS[k]}" title="{NOMS[k]}" '
                f'style="position: relative; width: 56px; height: 48px; display: flex; align-items: center; justify-content: center; '
                f'background: {"#12393B" if on else "transparent"}">'
                + ('<span style="position: absolute; left: 0; top: 0; width: 3px; height: 48px; background: #5FD0CA"></span>' if on else '')
                + ico(k, '#5FD0CA' if on else '#A3B8BA') + '</a>')
rail = '\n'.join(rail)

COTE = ('<svg aria-hidden="true" width="26" height="10" viewBox="0 0 26 10" fill="none" stroke="#E39A4B" stroke-width="1.5" '
        'stroke-linecap="round"><path d="M2 5h22M2 1v8M24 1v8"></path></svg>')

btn = ('display: inline-flex; align-items: center; gap: 8px; height: 40px; padding: 0 16px; border: 1px solid #35504F; '
       'color: #E4EEEE; text-decoration: none; font-size: 13px; box-sizing: border-box')

html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Atlas des projets, interactif</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
a{{color:#5FD0CA}}a:hover{{color:#E4EEEE}}
.mi button{{font-family:inherit;cursor:pointer}}
.mi button:focus-visible,.mi a:focus-visible{{outline:2px solid #5FD0CA;outline-offset:1px}}
</style>
</helmet>
<div class="mi" style="width: 1366px; height: 768px; position: relative; overflow: hidden; background: #0E1B1D; color: #E4EEEE; font-family: 'Segoe UI', system-ui, sans-serif; font-size: 13px; font-variant-numeric: tabular-nums">

<header style="position: absolute; left: 0; top: 0; width: 1366px; height: 56px; background: #073A43; display: flex; align-items: center; box-sizing: border-box; padding: 0 10px 0 20px; gap: 16px">
 <a href="Garde.dc.html" aria-label="MIHA, page de garde" style="display: flex; align-items: center; gap: 10px; color: #FFFFFF; text-decoration: none; font-size: 19px; font-weight: 600">
  <svg aria-hidden="true" width="26" height="24" viewBox="0 0 26 24" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h13M8.5 5.5v13M21 3v18"></path></svg>MIHA</a>
 <div style="width: 1px; height: 28px; background: #2E5A60"></div>
 <nav aria-label="Fil d'Ariane" style="display: flex; align-items: center; gap: 10px; font-size: 15px; color: #B9CCCD">
  {ico('projets', '#B9CCCD', '#E39A4B', 22)}<span>Projets</span>{COTE}<span style="color: #FFFFFF; font-weight: 600">Atlas</span>
  <sc-if value="{{{{ siteNom }}}}" hint-placeholder-val="{{{{ false }}}}">{COTE}<span style="color: #FFFFFF; font-weight: 600">{{{{ siteNom }}}}</span></sc-if>
 </nav>
 <div style="flex: 1"></div>
 <label style="display: flex; align-items: center; gap: 10px; width: 300px; height: 36px; background: #DCE6E7; color: #4A6166; padding: 0 12px; box-sizing: border-box; font-size: 14px">
  <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#4A6166" stroke-width="1.8" stroke-linecap="round"><path d="M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5"></path></svg>
  <input aria-label="Aller à" placeholder="Aller à : n° projet, N° FM, intitulé, site" style="border: 0; background: transparent; outline: none; font: inherit; color: #0F2A2F; width: 240px">
 </label>
 <a href="AtlasClair.dc.html" style="{btn}; border-color: #2E5A60; color: #FFFFFF">
  <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round"><path d="M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"></path></svg>Thème clair</a>
</header>

<nav aria-label="Menu des métiers" style="position: absolute; left: 0; top: 56px; width: 56px; height: 712px; background: #15272A; border-right: 1px solid #26393C; box-sizing: border-box; display: flex; flex-direction: column; padding-top: 8px">
 <div style="width: 56px; height: 48px; display: flex; align-items: center; justify-content: center">
  <svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#A3B8BA" stroke-width="1.5" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></div>
 <div style="width: 28px; height: 1px; background: #26393C; margin: 4px 14px"></div>
{rail}
</nav>

<div style="position: absolute; left: 72px; top: 62px; width: 1278px; display: flex; align-items: flex-start; gap: 12px">
 <div style="flex: 1; min-width: 0">
  <h1 style="margin: 0; font-size: 24px; font-weight: 600; line-height: 32px">Atlas des projets</h1>
  <div style="color: #A3B8BA; font-size: 13px; line-height: 18px">119 projets en cours · suivi budgétaire au 08/12/2026 · montants TVAC</div>
 </div>
 <a href="ExportPret.dc.html" style="{btn}">Exporter vers Excel</a>
 <a href="Planning.dc.html" style="{btn}">Planning</a>
 <a href="FileTravail.dc.html" style="{btn}">Suivi budgétaire</a>
 <a href="Pilotage.dc.html" style="{btn}">Pilotage</a>
 <a href="SyntheseA4.dc.html" style="{btn}; background: #2BB5AF; border-color: #2BB5AF; color: #0E1B1D; font-weight: 600">Synthèse A4</a>
</div>

<div role="toolbar" aria-label="Filtres" style="position: absolute; left: 72px; top: 114px; display: flex; align-items: center; gap: 2px; font-size: 13px">
 <span style="color: #A3B8BA; margin-right: 8px">Bassin</span>
 <sc-for list="{{{{ bassins }}}}" as="b" hint-placeholder-count="3">
  <button type="button" onClick="{{{{ b.pick }}}}" aria-pressed="{{{{ b.on }}}}" style="{{{{ b.style }}}}">{{{{ b.lib }}}}</button>
 </sc-for>
 <span style="color: #A3B8BA; margin: 0 8px 0 18px">Phase</span>
 <sc-for list="{{{{ phases }}}}" as="f" hint-placeholder-count="5">
  <button type="button" onClick="{{{{ f.pick }}}}" aria-pressed="{{{{ f.on }}}}" style="{{{{ f.style }}}}">{{{{ f.lib }}}} <b style="font-weight: 600; color: #E4EEEE">{{{{ f.n }}}}</b></button>
 </sc-for>
</div>

<div style="position: absolute; left: 72px; top: 150px; width: 1278px; height: 72px; background: #15272A; border: 1px solid #26393C; box-sizing: border-box; display: grid; grid-template-columns: repeat(8, minmax(0, 1fr))">
 <sc-for list="{{{{ kpis }}}}" as="k" hint-placeholder-count="8">
  <div style="padding: 8px 12px; border-right: 1px solid #26393C; min-width: 0">
   <div style="color: #A3B8BA; font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{{{ k.l }}}}</div>
   <div style="font-size: 19px; font-weight: 600; line-height: 26px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; color: {{{{ k.c }}}}">{{{{ k.v }}}}</div>
   <div style="color: #A3B8BA; font-size: 11.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{{{ k.s }}}}</div>
  </div>
 </sc-for>
</div>

<section aria-label="Carte" style="position: absolute; left: 72px; top: 232px; width: 742px; height: 522px; background: #15272A; border: 1px solid #26393C; box-sizing: border-box">
 <div style="height: 40px; display: flex; align-items: center; gap: 2px; padding: 0 10px; border-bottom: 1px solid #26393C">
  <h2 style="margin: 0 12px 0 4px; font-size: 15px; font-weight: 600">Carte</h2>
  <span style="color: #A3B8BA; font-size: 12px; margin-right: 6px">Taille des bulles</span>
  <sc-for list="{{{{ metrics }}}}" as="m" hint-placeholder-count="5">
   <button type="button" onClick="{{{{ m.pick }}}}" aria-pressed="{{{{ m.on }}}}" style="{{{{ m.style }}}}">{{{{ m.lib }}}}</button>
  </sc-for>
 </div>
 <div style="position: absolute; left: 10px; top: 46px; width: 720px; height: 430px; overflow: hidden">
  <img src="{FOND}" alt="Carte du Hainaut et du Brabant wallon, communes des hôpitaux teintées par bassin" style="position: absolute; left: 0; top: 0; width: 720px; height: 430px">
  <sc-for list="{{{{ bulles }}}}" as="u" hint-placeholder-count="8">
   <button type="button" onClick="{{{{ u.pick }}}}" aria-pressed="{{{{ u.on }}}}" aria-label="{{{{ u.aria }}}}" title="{{{{ u.aria }}}}" style="{{{{ u.style }}}}">{{{{ u.txt }}}}</button>
   <div aria-hidden="true" style="{{{{ u.lstyle }}}}"><b style="font-weight: 600; color: #E4EEEE">{{{{ u.nom }}}}</b><br>{{{{ u.ville }}}}</div>
  </sc-for>
 </div>
 <div style="position: absolute; left: 12px; right: 12px; bottom: 8px; display: flex; align-items: center; gap: 14px; font-size: 12px; color: #A3B8BA">
  <span><span style="display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: #26A59F; margin-right: 6px"></span>Bassin Est</span>
  <span><span style="display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: #8E80DE; margin-right: 6px"></span>Bassin Ouest</span>
  <span>Clic sur une bulle : filtre · second clic : retire</span>
  <span style="flex: 1"></span>
  <button type="button" onClick="{{{{ pickHel }}}}" aria-pressed="{{{{ helOn }}}}" style="{{{{ helStyle }}}}">Hors carte · HELORA · 1</button>
 </div>
</section>

<section aria-label="Par hôpital" style="position: absolute; left: 828px; top: 232px; width: 522px; height: 314px; background: #15272A; border: 1px solid #26393C; box-sizing: border-box">
 <div style="height: 40px; display: flex; align-items: center; padding: 0 14px; border-bottom: 1px solid #26393C; gap: 10px">
  <h2 style="margin: 0; font-size: 15px; font-weight: 600">Par hôpital</h2><span style="color: #A3B8BA; font-size: 12px">bassin et phase choisis · clic = filtre</span>
 </div>
 <div style="display: grid; grid-template-columns: 150px 40px 110px 1fr 56px; gap: 8px; padding: 6px 14px 4px; color: #A3B8BA; font-size: 11.5px">
  <span>Hôpital · ville</span><span style="text-align: right">Projets</span><span>Phases</span><span style="text-align: right">Budget TVAC</span><span style="text-align: right">Rens.</span>
 </div>
 <sc-for list="{{{{ hops }}}}" as="h" hint-placeholder-count="9">
  <button type="button" onClick="{{{{ h.pick }}}}" aria-pressed="{{{{ h.on }}}}" style="{{{{ h.style }}}}">
   <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis"><span style="display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 6px; background: {{{{ h.col }}}}"></span>{{{{ h.nom }}}} <span style="color: #A3B8BA; font-size: 11.5px">{{{{ h.ville }}}}</span></span>
   <span style="text-align: right; font-weight: 600">{{{{ h.n }}}}</span>
   <span style="display: flex; height: 8px; align-self: center; background: #1B2E31">
    <span style="{{{{ h.b0 }}}}"></span><span style="{{{{ h.b1 }}}}"></span><span style="{{{{ h.b2 }}}}"></span><span style="{{{{ h.b3 }}}}"></span>
   </span>
   <span style="text-align: right">{{{{ h.bud }}}}</span>
   <span style="text-align: right; color: #A3B8BA">{{{{ h.cov }}}}</span>
  </button>
 </sc-for>
 <div style="position: absolute; left: 14px; bottom: 6px; display: flex; gap: 12px; font-size: 11px; color: #A3B8BA">
  <span><span style="display: inline-block; width: 10px; height: 8px; background: #2C4A4D; margin-right: 4px"></span>Faisabilité</span>
  <span><span style="display: inline-block; width: 10px; height: 8px; background: #2E6E6C; margin-right: 4px"></span>Programmation</span>
  <span><span style="display: inline-block; width: 10px; height: 8px; background: #3A9692; margin-right: 4px"></span>Projet</span>
  <span><span style="display: inline-block; width: 10px; height: 8px; background: #6FD3CD; margin-right: 4px"></span>Exécution</span>
 </div>
</section>

<section aria-label="À surveiller" style="position: absolute; left: 828px; top: 556px; width: 522px; height: 198px; background: #15272A; border: 1px solid #26393C; box-sizing: border-box">
 <div style="height: 36px; display: flex; align-items: center; gap: 10px; padding: 0 14px; border-bottom: 1px solid #26393C">
  <h2 style="margin: 0; font-size: 15px; font-weight: 600; white-space: nowrap">À surveiller</h2><span style="color: #A3B8BA; font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{{{ survTitre }}}}</span>
 </div>
 <sc-for list="{{{{ surv }}}}" as="r" hint-placeholder-count="5">
  <a href="FicheEncodage.dc.html" style="display: grid; grid-template-columns: 64px 40px 1fr 110px; gap: 8px; align-items: center; height: 30px; padding: 0 14px; border-bottom: 1px solid #1F3336; color: #E4EEEE; text-decoration: none; font-size: 12.5px">
   <b style="font-weight: 600">{{{{ r.id }}}}</b><span style="color: #A3B8BA">{{{{ r.site }}}}</span>
   <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{{{ r.t }}}}</span>
   <span style="text-align: right; color: {{{{ r.c }}}}">{{{{ r.v }}}}</span>
  </a>
 </sc-for>
 <sc-if value="{{{{ survVide }}}}" hint-placeholder-val="{{{{ false }}}}">
  <div style="padding: 14px; color: #A3B8BA">Aucun projet à surveiller dans la sélection (seuls les projets qui ont les deux montants sont testés).</div>
 </sc-if>
</section>

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1366,"height":768}}}}'>
const D={data};
const PH=['Faisabilité','Programmation','Projet','Exécution'];
const SITES={{CHJ:['Jolimont','La Louvière','Est',405.4,292.3],CHL:['Lobbes','Lobbes','Est',458.4,401.5],CHN:['Nivelles','Nivelles','Est',502.8,163.5],CHT:['Tubize','Tubize','Est',414.6,53.4],KEN:['Kennedy','Mons','Ouest',232.4,275.6,'l'],CON:['Constantinople','Mons','Ouest',281.4,330.6],CHW:['Warquignies','Boussu','Ouest',135.5,339.3],LNI:['Labo de Nimy','Nimy','Ouest',275.4,248.5],HEL:['Groupe HELORA','hors carte','Non ventilé',0,0]}};
const ORD=['CHJ','CHL','CHN','CHT','KEN','CON','CHW','LNI','HEL'];
const COL={{Est:'#26A59F',Ouest:'#8E80DE','Non ventilé':'#8C9DA6'}};
const PCOL=['#2C4A4D','#2E6E6C','#3A9692','#6FD3CD'];
const MET=[['n','Projets'],[3,'Budget'],[4,'Estimation'],[5,'Engagé'],[6,'Facturé']];
const tab=on=>'background: '+(on?'#12393B':'transparent')+'; color: '+(on?'#5FD0CA':'#A3B8BA')+'; border: 0; border-bottom: 2px solid '+(on?'#5FD0CA':'transparent')+'; padding: 5px 9px 6px; font-size: 13px; font-weight: '+(on?'600':'400');
const nf=new Intl.NumberFormat('fr-BE',{{maximumFractionDigits:0}});
const n0=v=>nf.format(v).replace(/\\s/g,'\\u202f');
const meur=v=>v==null?'non renseigné':(Math.abs(v)>=1e6?(v/1e6).toLocaleString('fr-BE',{{minimumFractionDigits:2,maximumFractionDigits:2}})+' M€':n0(Math.round(v/1e3))+' k€');
const sg=v=>(v>0?'+':v<0?'−':'')+meur(Math.abs(v));
const pc=v=>v.toLocaleString('fr-BE',{{minimumFractionDigits:1,maximumFractionDigits:1}})+' %';
function agg(L,i){{let s=0,n=0;for(const p of L)if(p[i]!=null){{s+=p[i];n++}}return{{s:n?s:null,n}}}}
class Component extends DCLogic {{
 constructor(p){{super(p);this.state={{bassin:'',phase:-1,site:'',met:'n'}}}}
 renderVals(){{
  const S=this.state,set=o=>this.setState(o);
  const base=D.filter(p=>(S.phase<0||p[2]===S.phase)&&(!S.bassin||SITES[p[1]][2]===S.bassin));
  const sel=base.filter(p=>!S.site||p[1]===S.site);
  const N=sel.length;
  const b=agg(sel,3),r=agg(sel,4),e=agg(sel,5),f=agg(sel,6);
  const ec=sel.filter(p=>p[3]>0&&p[4]!=null),ecS=ec.reduce((a,p)=>a+p[4]-p[3],0);
  const eg=sel.filter(p=>p[3]>0&&p[5]!=null),egB=eg.reduce((a,p)=>a+p[3],0),egS=eg.reduce((a,p)=>a+p[5],0);
  const fa=sel.filter(p=>p[3]>0&&p[6]!=null),faB=fa.reduce((a,p)=>a+p[3],0),faS=fa.reduce((a,p)=>a+p[6],0);
  const r1=sel.filter(p=>p[3]>0&&p[5]!=null&&p[5]>p[3]);
  const r2=sel.filter(p=>p[3]>0&&p[4]!=null&&p[4]>p[3]*1.1&&!r1.includes(p));
  const nSites=new Set(sel.map(p=>p[1])).size;
  const kpis=[
   {{l:'Projets en cours',v:String(N),s:nSites+(nSites>1?' sites':' site'),c:'#E4EEEE'}},
   {{l:'Budget TVAC',v:meur(b.s),s:b.n+'/'+N+' renseignés',c:'#E4EEEE'}},
   {{l:'Estimation revue',v:meur(r.s),s:r.n+'/'+N+' renseignés',c:'#E4EEEE'}},
   {{l:'Écart estimation',v:ec.length?sg(ecS):'—',s:'sur '+ec.length+' projets',c:ecS>0?'#E39A4B':'#E4EEEE'}},
   {{l:'Engagé',v:meur(e.s),s:e.n+'/'+N+(egB?' · '+pc(100*egS/egB)+' sur '+eg.length:''),c:'#E4EEEE'}},
   {{l:'Facturé',v:meur(f.s),s:f.n+'/'+N+(faB?' · '+pc(100*faS/faB)+' sur '+fa.length:''),c:'#E4EEEE'}},
   {{l:'À risque',v:(r1.length+r2.length)+' projets',s:r1.length+' dépassés · '+r2.length+' estim.',c:(r1.length+r2.length)?'#E39A4B':'#E4EEEE'}},
   {{l:'Journal projets',v:'0 réelle',s:'2 fictives exclues',c:'#E4EEEE'}}];
  const bassins=[['','Tous'],['Est','Est'],['Ouest','Ouest']].map(([k,l])=>({{lib:l,on:S.bassin===k,style:tab(S.bassin===k),pick:()=>set({{bassin:k,site:''}})}}));
  const pb=D.filter(p=>!S.bassin||SITES[p[1]][2]===S.bassin);
  const phases=[{{lib:'Toutes',n:pb.length,on:S.phase<0,style:tab(S.phase<0),pick:()=>set({{phase:-1}})}}].concat(PH.map((l,i)=>({{lib:l,n:pb.filter(p=>p[2]===i).length,on:S.phase===i,style:tab(S.phase===i),pick:()=>set({{phase:i}})}})));
  const metrics=MET.map(([k,l])=>({{lib:l,on:S.met===k,style:tab(S.met===k),pick:()=>set({{met:k}})}}));
  const val=(L)=>S.met==='n'?L.length:agg(L,S.met).s;
  const vals=ORD.filter(s=>s!=='HEL').map(s=>val(base.filter(p=>p[1]===s))||0);
  const mx=Math.max(1,...vals);
  const bulles=ORD.filter(s=>s!=='HEL'&&base.some(p=>p[1]===s)).map(s=>{{
   const L=base.filter(p=>p[1]===s),v=val(L),[nom,ville,bas,x,y]=SITES[s],on=S.site===s,dim=S.site&&!on;
   const rr=v==null||v===0?11:Math.round(12+20*Math.sqrt(v/mx)),cl=COL[bas];
   const txt=S.met==='n'?String(L.length):(v==null?'—':meur(v).replace(' M€','').replace(' k€','k'));
   const cov=S.met==='n'?'':' · '+agg(L,S.met).n+'/'+L.length+' renseignés';
   return {{nom,ville,txt,on,pick:()=>set({{site:on?'':s}}),aria:nom+' ('+ville+') : '+L.length+' projets'+(S.met==='n'?'':', '+MET.find(m=>m[0]===S.met)[1]+' '+meur(v)+cov)+(on?', filtre actif':''),
    style:'position: absolute; left: '+(x-rr)+'px; top: '+(y-rr)+'px; width: '+(2*rr)+'px; height: '+(2*rr)+'px; border-radius: 50%; padding: 0; font-size: '+(rr>16?13:11)+'px; font-weight: 600; color: #0E1B1D; background: '+(v==null?'#15272A':cl)+'; border: '+(v==null?'1.5px dashed '+cl:on?'3px solid #E39A4B':'2px solid #0E1B1D')+'; opacity: '+(dim?0.45:1)+(v==null?'; color: '+cl:''),
    lstyle:'position: absolute; '+(SITES[s][5]==='l'?'right: '+(720-x+rr+6)+'px; text-align: right':'left: '+(x+rr+6)+'px')+'; top: '+(y-15)+'px; font-size: 11.5px; line-height: 14px; color: #A3B8BA; white-space: nowrap; pointer-events: none; opacity: '+(dim?0.5:1)}}}});
  const hops=ORD.map(s=>{{
   const L=base.filter(p=>p[1]===s),n=L.length,[nom,ville,bas]=SITES[s],on=S.site===s,a=agg(L,3);
   const w=i=>n?Math.round(100*L.filter(p=>p[2]===i).length/n):0;
   const seg=i=>'display: block; width: '+w(i)+'%; background: '+PCOL[i];
   return {{nom,ville,n,on,col:COL[bas],bud:n?meur(a.s):'—',cov:a.n+'/'+n,b0:seg(0),b1:seg(1),b2:seg(2),b3:seg(3),pick:()=>set({{site:on?'':s}}),
    style:'display: grid; grid-template-columns: 150px 40px 110px 1fr 56px; gap: 8px; align-items: center; width: 100%; height: 25px; padding: 0 14px; border: 0; border-top: 1px solid #1F3336; text-align: left; font-size: 12.5px; color: '+(n?'#E4EEEE':'#5E7477')+'; background: '+(on?'#12393B':'transparent')+'; box-shadow: '+(on?'inset 3px 0 0 #E39A4B':'none')}}}});
  const surv=r1.map(p=>({{id:p[0],site:p[1],t:p[7],v:'engagé '+sg(p[5]-p[3]),c:'#F2867D'}})).concat(r2.sort((a,b)=>(b[4]-b[3])-(a[4]-a[3])).map(p=>({{id:p[0],site:p[1],t:p[7],v:'estim. '+sg(p[4]-p[3]),c:'#E39A4B'}}))).slice(0,5);
  const helOn=S.site==='HEL';
  return {{kpis,bassins,phases,metrics,bulles,hops,surv,survVide:!surv.length,
survTitre:(r1.length+r2.length)+' projets · engagé > budget, estimation > budget + 10 %',
   siteNom:S.site?SITES[S.site][0]:'',helOn,pickHel:()=>set({{site:helOn?'':'HEL'}}),
   helStyle:'border: 1px dashed '+(helOn?'#E39A4B':'#4A6166')+'; background: '+(helOn?'#12393B':'transparent')+'; color: #E4EEEE; padding: 4px 10px; font-size: 12px'}};
 }}
}}
</script>
</body>
</html>
'''
open(os.path.join(OUT, 'Main.dc.html'), 'w', encoding='utf-8').write(html)
print(len(html))
