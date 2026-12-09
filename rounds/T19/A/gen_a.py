"""T19, équipe A « Remplissage et risques » : maquette des panneaux Remplissage et Risques du tableau de bord Locaux (groupe).
Un seul fichier HTML autonome 1366 x 768, style MIHA (palette de tools/design.py). Tous les chiffres sont calculés dans la page
à partir de rounds/T19/data/locaux_agregats.json (aucun chiffre saisi à la main).
États par paramètres d'URL : ?vue=remplissage|risques  &site=CHJ  &mode=matrice  &def  &defauts  &clair  &chm=con
Version 2 (tour 2) : règle unique v2 (19 champs + 2 conditionnels), PKG et CHM hors coupe, deux cas CHM = CON, lignes « Non » non lues.
Usage : python3 rounds/T19/A/gen_a.py   (écrit maquette_A.html à côté)"""
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(ICI, '..', '..', '..', 'tools')))
from design import PAL, PAL_SOMBRE  # noqa: E402

D = json.load(open(os.path.join(ICI, '..', 'data', 'locaux_agregats.json'), encoding='utf-8'))

HTML = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>MIHA · Locaux · Tableau de bord du groupe</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--Marque:__S_Marque__;--Accent:__S_Accent__;--AT:__S_AccentTexte__;--Chaud:__S_Chaud__;--Encre:__S_Encre__;--Encre2:__S_Encre2__;--Vide:#8FA4A7;
--Fond:__S_Fond__;--Surface:__S_Surface__;--Trait:__S_Trait__;--TraitFort:#35504F;--Sel:__S_Selection__;--Alerte:__S_Alerte__;--Danger:__S_Danger__;
--Inactif:__S_Inactif__;--Voile:rgba(255,255,255,.05);--Focus:__S_Focus__;--Piste:#26393C;--Barre:__S_Accent__}
body.clair{--Marque:__C_Marque__;--Accent:__C_Accent__;--AT:__C_AccentTexte__;--Chaud:__C_Chaud__;--Encre:__C_Encre__;--Encre2:__C_Encre2__;--Vide:#56696D;
--Fond:__C_Fond__;--Surface:__C_Surface__;--Trait:__C_Trait__;--TraitFort:#B7C7C9;--Sel:__C_Selection__;--Alerte:__C_Alerte__;--Danger:__C_Danger__;
--Inactif:__C_Inactif__;--Voile:rgba(4,69,80,.05);--Focus:__C_Focus__;--Piste:#D6E0E1;--Barre:__C_AccentTexte__}
html,body{width:1366px;height:768px;overflow:hidden}
body{font-family:"Segoe UI","Segoe UI Variable",system-ui,sans-serif;background:var(--Fond);color:var(--Encre);font-size:13px;position:relative;line-height:1.35}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer;text-align:left}
:focus-visible{outline:2px solid var(--Focus);outline-offset:-2px}
svg{display:block;flex-shrink:0}
.num{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.mut{color:var(--Encre2)}
.vide{color:var(--Vide);font-style:italic;font-weight:400}
/* en-tête et rail (repris de T18) */
#hd{position:absolute;left:0;top:0;width:1366px;height:56px;background:var(--Marque);color:#fff}
#hd .marque{position:absolute;left:20px;top:0;height:56px;display:flex;align-items:center;gap:8px;font-size:20px;font-weight:600;letter-spacing:.3px}
#hd .msep{position:absolute;left:132px;top:16px;width:1px;height:24px;background:rgba(255,255,255,.25)}
#hd .metier{position:absolute;left:146px;top:14px}
#fil{position:absolute;left:184px;top:0;height:56px;display:flex;align-items:center;gap:8px;font-size:15px;color:#C9D8D9}
#fil b{color:#fff;font-weight:600}
#aller{position:absolute;left:900px;top:10px;width:300px;height:36px;background:#DCE6E7;color:#4A6166;display:flex;align-items:center;gap:8px;padding-left:12px;font-size:14px}
body.clair #aller{background:#fff}
#theme{position:absolute;left:1212px;top:10px;width:142px;height:36px;border:1px solid rgba(255,255,255,.35);display:flex;align-items:center;gap:8px;padding-left:12px;font-size:14px;color:#fff}
#rail{position:absolute;left:0;top:56px;width:56px;height:712px;background:var(--Surface);border-right:1px solid var(--Trait)}
#rail .it{position:absolute;left:0;width:56px;height:48px;display:flex;align-items:center;justify-content:center}
#rail .it.on{background:var(--Sel);box-shadow:inset 3px 0 var(--AT)}
#rail .rs{position:absolute;left:14px;width:28px;height:1px;background:var(--Trait)}
/* contenu */
#ct{position:absolute;left:56px;top:56px;width:1310px;height:712px}
.z{position:absolute}
h1{font-size:24px;font-weight:600;line-height:30px}
h2{font-size:18px;font-weight:600;line-height:24px}
h3{font-size:14px;font-weight:600;line-height:20px}
.sous{font-size:13px;color:var(--Encre2)}
.btn{position:absolute;height:36px;border:1px solid var(--TraitFort);display:flex;align-items:center;justify-content:center;gap:8px;padding:0 14px;font-size:14px;background:var(--Surface);white-space:nowrap}
.btn:hover{background:var(--Voile)}
.btn.on{background:var(--Sel);box-shadow:inset 0 -2px var(--AT);font-weight:600}
.btn i{font-style:normal;font-size:12.5px;color:var(--Encre2);font-weight:400}
.seg{position:absolute;display:flex;height:36px;border:1px solid var(--TraitFort);background:var(--Surface)}
.seg button{padding:0 13px;font-size:13.5px;color:var(--Encre2);display:flex;align-items:center;border-left:1px solid var(--Trait)}
.seg button:first-child{border-left:0}
.seg button.on{background:var(--Sel);color:var(--Encre);font-weight:600;box-shadow:inset 0 -2px var(--AT)}
.ong{position:absolute;display:flex;align-items:stretch;height:32px}
.ong button{padding:0 12px;font-size:13.5px;color:var(--Encre2);border-bottom:2px solid transparent;display:flex;align-items:center;gap:7px}
.ong button:hover{color:var(--Encre)}
.ong button.on{color:var(--Encre);border-bottom-color:var(--AT);font-weight:600;background:var(--Sel)}
.ong button i{font-style:normal;font-size:12px;color:var(--Encre2);font-weight:400}
.pan{position:absolute;background:var(--Surface);border:1px solid var(--Trait)}
#gauche{left:16px;top:100px;width:500px;height:596px}
#droite{left:532px;top:100px;width:762px;height:596px;overflow:hidden}
#large{left:16px;top:100px;width:1278px;height:596px}
.ph{height:52px;padding:14px 16px 0 16px;display:flex;align-items:baseline;gap:10px;border-bottom:1px solid var(--Trait)}
.ph span{font-size:12.5px;color:var(--Encre2)}
/* lignes de sites */
.g{display:grid;align-items:center}
.g>div{padding:0 8px;min-width:0}
.th{height:34px;border-bottom:1px solid var(--Trait);font-size:12px;color:var(--Encre2);line-height:14px}
.th>div:first-child{padding-left:16px}
.hr{height:46px;border-bottom:1px solid var(--Trait);width:100%;position:relative}
.hr:hover{background:var(--Voile)}
.hr.on{background:var(--Sel);box-shadow:inset 3px 0 var(--AT)}
.hr>div:first-child{padding-left:16px}
.hr.tt{height:50px;border-bottom:1px solid var(--TraitFort)}
.hr.tt .l1{font-weight:600}
.l1{font-size:13.5px;line-height:18px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.l2{font-size:11.5px;line-height:15px;color:var(--Encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nb{font-size:15px;font-weight:600;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.bar{position:relative;height:8px;background:var(--Piste);border-radius:0 4px 4px 0}
.bar i{position:absolute;left:0;top:0;height:8px;background:var(--Barre);border-radius:0 4px 4px 0}
.bar.fin{height:6px}.bar.fin i{height:6px}
.pied{position:absolute;left:16px;right:16px;font-size:12px;line-height:16px;color:var(--Encre2);display:flex;gap:8px;align-items:flex-start}
/* panneau de droite */
.dh{position:absolute;left:0;top:0;right:0;height:64px;padding:12px 56px 0 18px;border-bottom:1px solid var(--Trait)}
.dh .meta{font-size:12.5px;color:var(--Encre2);margin-top:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.xbtn{position:absolute;right:12px;top:12px;width:36px;height:36px;display:flex;align-items:center;justify-content:center;border:1px solid transparent}
.xbtn:hover{border-color:var(--TraitFort)}
.hero{position:absolute;left:18px;right:18px;top:74px;height:70px;display:flex;align-items:center;gap:16px;border-bottom:1px solid var(--Trait)}
.hero .v{font-size:48px;font-weight:600;line-height:52px;letter-spacing:-.5px}
.hero .t{font-size:13px;line-height:18px}
.hero .t b{font-weight:600}
.hero .f{margin-left:auto;display:flex;gap:22px}
.hero .f div{font-size:12px;line-height:16px;color:var(--Encre2);max-width:190px}
.hero .f b{display:block;font-size:18px;line-height:22px;color:var(--Encre);font-weight:600}
.col{position:absolute;top:146px;width:350px}
.rub{display:flex;align-items:baseline;gap:8px;height:28px;padding-top:8px;border-bottom:1px solid var(--Trait);font-size:12.5px}
.rub b{font-weight:600}
.rub span{color:var(--Encre2)}
.rub em{margin-left:auto;font-style:normal;color:var(--Encre2);font-variant-numeric:tabular-nums}
.fr{display:grid;grid-template-columns:138px 48px 104px 60px;align-items:center;height:22px;font-size:12.5px}
.fr>div{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fr .fx{color:var(--Encre2);text-align:right;font-variant-numeric:tabular-nums;padding-right:6px}
.fr .pc{text-align:right;font-variant-numeric:tabular-nums;font-weight:600}
.fr.c2{height:32px}
.fr .s{display:block;font-size:11px;line-height:13px;color:var(--Encre2)}
.hs{margin-top:12px}
.hs .rub{border-bottom-color:var(--TraitFort)}
.hs p{font-size:12px;line-height:16px;color:var(--Encre2);padding:5px 0 0}
.hs p b{color:var(--Encre);font-weight:600}
/* matrice */
.mx{position:absolute;left:0;right:0;top:52px}
.mr{display:grid;grid-template-columns:100px 176px repeat(8,124px);align-items:center;height:20px;font-size:12.5px}
.mr>div{padding:0 8px;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mr.h{height:44px;border-bottom:1px solid var(--Trait);font-size:12px;color:var(--Encre2);line-height:15px}
.mr.h b{display:block;color:var(--Encre);font-weight:600;font-size:13px}
.mr.r0{border-top:1px solid var(--Trait)}
.mr.tot{height:32px;border-top:1px solid var(--TraitFort);font-weight:600}
.mr .rb{color:var(--Encre2);font-size:12px}
.cell{display:flex;align-items:center;gap:8px;justify-content:flex-end}
.cell .bar{width:44px;height:6px;flex-shrink:0}
.cell .bar i{height:6px}
.cell span{width:54px;text-align:right;font-variant-numeric:tabular-nums}
.mr .g1{background:var(--Voile)}
/* textes longs (définition, défauts) */
.doc{position:absolute;left:18px;right:18px;top:74px;bottom:12px;overflow:hidden;font-size:12.5px;line-height:17px}
.doc h3{font-size:13px;margin:8px 0 2px}
.doc p{color:var(--Encre2)}
.doc p b{color:var(--Encre);font-weight:600}
.dt{display:grid;grid-template-columns:150px 120px 120px 150px;font-size:12.5px;margin-top:6px}
.dt>div{height:22px;display:flex;align-items:center;border-bottom:1px solid var(--Trait);padding:0 6px}
.dt>div.n{justify-content:flex-end;font-variant-numeric:tabular-nums}
.dt>div.h{color:var(--Encre2);font-size:11.5px}
.df{display:grid;grid-template-columns:20px 1fr;column-gap:8px;padding:6px 0;border-bottom:1px solid var(--Trait)}
.df .t{font-weight:600;font-size:12.5px;line-height:17px}
.df .x{font-size:12px;line-height:16px;color:var(--Encre2)}
.df .a{font-size:12px;line-height:16px;color:var(--Encre)}
.df .a::before{content:"Le tableau affiche : ";color:var(--Encre2)}
/* risques */
.rg{grid-template-columns:138px 80px 98px 62px 98px}
.rg .c{text-align:right}
.rg .c .nb{font-size:14px}
.ind{position:absolute;left:18px;right:18px;height:112px;border-bottom:1px solid var(--Trait);display:grid;grid-template-columns:28px 1fr 120px;column-gap:10px;padding-top:12px}
.ind h3{font-size:14px}
.ind .d{font-size:12px;line-height:16px;color:var(--Encre2);margin-top:2px}
.ind .big{text-align:right;font-size:34px;font-weight:600;line-height:38px}
.ind .big span{display:block;font-size:12px;line-height:14px;color:var(--Encre2);font-weight:400}
.ind .cov{grid-column:2 / 4;margin-top:8px}
.ind .cov .lb{font-size:12px;color:var(--Encre2);margin-bottom:4px;display:flex;justify-content:space-between}
.ind .cov .lb b{color:var(--Encre);font-weight:600}
.msg{position:absolute;left:18px;right:18px;font-size:13px;line-height:18px;display:flex;gap:10px;align-items:flex-start}
.kp{position:absolute;left:18px;right:18px;top:74px;display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--Trait);padding-bottom:10px}
.kp>div{padding-right:12px}
.kp .k{font-size:12px;color:var(--Encre2);line-height:16px}
.kp .v{font-size:26px;font-weight:600;line-height:32px}
.kp .s{font-size:11.5px;color:var(--Encre2);line-height:15px;margin-bottom:5px}
.bg{grid-template-columns:110px 130px 130px 130px 1fr}
.bg .c{text-align:right}
.lien{color:var(--AT);text-decoration:underline;font-size:12.5px;display:inline-flex;align-items:center;gap:4px;height:24px}
#toast{position:absolute;left:520px;bottom:18px;background:var(--Encre);color:var(--Fond);padding:8px 14px;font-size:13px;display:none;z-index:40}
</style></head>
<body>
<header id="hd"></header><aside id="rail" aria-label="Modules"></aside>
<main id="ct">
 <div class="z" style="left:16px;top:6px"><h1 id="titre">Tableau de bord des locaux</h1><p class="sous" id="sous"></p></div>
 <div id="haut"></div>
 <nav class="ong" id="ong" style="left:16px;top:62px" aria-label="Panneaux du tableau de bord"></nav>
 <section class="pan" id="gauche" aria-labelledby="tg"></section>
 <section class="pan" id="droite" aria-live="polite"></section>
 <section class="pan" id="large" hidden></section>
</main>
<div id="toast" role="status"></div>
<script>
'use strict';
const DATA=__DATA__;
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sp=t=>t.replace(/[\u00a0\u202f]/g,'\u202f');
const n0=v=>sp(new Intl.NumberFormat('fr-BE',{maximumFractionDigits:0}).format(v));
const n1=v=>sp(v.toLocaleString('fr-BE',{minimumFractionDigits:1,maximumFractionDigits:1}));
/* Règle d'affichage : 0 exact = « 0 % » ; un seul renseigné ne s'affiche jamais « 0,0 % » ; un seul manquant ne s'affiche jamais « 100 % ». */
function pc(r,a){if(!a)return '–';if(r===0)return '0\u00a0%';if(r===a)return '100\u00a0%';const p=r/a*100;if(p<0.05)return '<\u00a00,1\u00a0%';
 if(r<a&&p>=99.95)return '99,9\u00a0%';return n1(p)+'\u00a0%';}
/* ------------------------------------------------------------------ données (relevé du 09/12/2026 20:40) */
const R=DATA.remplissage_locaux_existants_par_site;
const SITES=['CHJ','CHN','CHM','CHL','KEN','CHW','CHT'];
const CHMCON=new URLSearchParams(location.search).get('chm')==='con'; /* cas 1 : Anand confirme CHM = CON ; sinon cas 2 (réponse attendue) */
const NOM={CHJ:'Jolimont',CHN:'Nivelles',CHM:CHMCON?'Constantinople':'CHM',CHL:'Lobbes',KEN:'Kennedy',CHW:'Warquignies',CHT:'Tubize'};
const REF=s=>s==='CHM'&&CHMCON?'CON':s;               /* code du site dans la Liste des sites et les Business Units */
const CODE=s=>s==='CHM'?(CHMCON?'CON (CHM)':'CHM'):s;  /* code affiché */
/* Business Units, relevé du 08/12/2026 (DONNEES_REELLES.md) : 24 sites avec structure, blocs par site (hors NA, TOUS) */
const BU_PO1=['CHJ','KEN','CHN','CHL','CHW','CON','CHT','HDN'];
const BU_SITES=BU_PO1.concat(['BUI','CHA','VIS','ECA','NDF','RAM','CAN','MAU','MDJ','ENF','MAL','NIV','ESP','PIT','REG','PER']);
const BU_BLOCS={CHJ:'A B G H N D E C CH AdG CR Add CU EC EBT T V F EG S M P ZL',CHN:'A B C CEP D E F S PKG',KEN:'AB A B C D F G H L P Q R U',
 CHL:'A B C D E SU T ADL',CHW:'A B C D',CON:'A P T',CHT:'T E',HDN:'A'};
const horsCoupe=(s,b)=>{const l=BU_BLOCS[REF(s)];return !l||!l.split(' ').includes(b);};
const VILLE={CHJ:'La Louvière',CHN:'Nivelles',CHM:CHMCON?'Mons':'hors Liste des sites',CHL:'Lobbes',KEN:'Mons',CHW:'Boussu',CHT:'Tubize'};
const NFAM=17; /* familles RGIE du référentiel REF_Influences_Externes_RGIE_COMPLETE */
const INFL={CHJ:2}; /* HEL-ISE_Influences_Externes : 34 lignes = CHJ/A/N00/001 et 002, 17 familles chacun (complets) */
/* Règle v2 (tour 2) : un champ compte si « vide » ne peut vouloir dire que « pas encodé ». Rubriques de la fiche (tools/miha_t12.py COLS), champs comptés pour tout local existant */
const RUB=[['Identité',[['Nom local','Nom du local','texte'],['Service','Service','texte'],['Nom du Département','Département','texte']]],
 ['Usage',[['Type de local','Type de local','choix'],['Type de sol','Type de sol','choix']]],
 ['Dimensions',[['Surface','Surface','nombre'],['Périmètre','Périmètre','nombre'],['Hauteur sous plafond','Hauteur sous plafond','nombre'],['Nombre de personnes','Personnes','nombre'],['NbLit','Lits','nombre'],['NbFaut','Fauteuils','nombre']]],
 ['Technique',[['Climatisé?','Climatisé','Oui/Non']]],
 ['Sécurité',[['Degré de protection électrique','Protection électrique','choix'],['Amiante','Amiante','Oui/Non'],['Produit dangereux?','Produits dangereux','Oui/Non'],['RX?','RX','Oui/Non'],['Contrôlé?','Contrôlé','Oui/Non'],['Surveillé?','Surveillé','Oui/Non']]],
 ['Influences externes',[]]];
const BASE=RUB.flatMap(r=>r[1].map(c=>c[0]));
const N=s=>s?R[s].locaux_existants:SITES.reduce((t,x)=>t+R[x].locaux_existants,0);
const C=(s,f)=>s?R[s].champs_renseignes[f]:SITES.reduce((t,x)=>t+R[x].champs_renseignes[f],0);
const ext=s=>C(s,'Extraction (oui)'),pul=s=>C(s,'Pulsion (oui)');
/* groupes d'extraction et de pulsion renseignés parmi les locaux cochés : le relevé ne croise pas les deux colonnes -> borne haute */
const geMax=s=>s?Math.min(C(s,'Nom_GE'),ext(s)):SITES.reduce((t,x)=>t+geMax(x),0);
const gpMax=s=>s?Math.min(C(s,'Nom_GP'),pul(s)):SITES.reduce((t,x)=>t+gpMax(x),0);
const infl=s=>s?(INFL[s]||0):SITES.reduce((t,x)=>t+(INFL[x]||0),0);
function score(s,haut){const app=N(s)*(BASE.length+1)+ext(s)+pul(s);
 const ren=BASE.reduce((t,f)=>t+C(s,f),0)+infl(s)+(haut?geMax(s)+gpMax(s):0);return{ren,app};}
function rub(s,nom,champs){if(nom==='Technique')return{ren:C(s,'Climatisé?')+geMax(s)+gpMax(s),app:N(s)+ext(s)+pul(s),borne:geMax(s)+gpMax(s)>0};
 if(nom==='Influences externes')return{ren:infl(s),app:N(s)};
 return{ren:champs.reduce((t,c)=>t+C(s,c[0]),0),app:N(s)*champs.length};}
const vide0=s=>BASE.every(f=>C(s,f)===0)&&!infl(s);
const SANSREF=()=>BU_SITES.filter(x=>!SITES.map(REF).includes(x));   /* sites des Business Units sans local existant lu */
/* risques */
const RQ=[['amiante','Amiante = Oui','Amiante','amiante_oui'],['pd','Produits dangereux = Oui','Produit dangereux?','produit_dangereux_oui'],['rx','RX = Oui','RX?','rx_oui']];
const rOui=(s,k)=>s?R[s][k]:SITES.reduce((t,x)=>t+R[x][k],0);
const RF=s=>C(s,'Degré de protection incendie');
const G=DATA.global;
const horsAm=G.amiante_toutes_lignes.Oui-rOui('','amiante_oui');
const horsRF=(G.lignes-G.protection_incendie_toutes_lignes.vide)-RF('');
const BLOCS=s=>DATA.blocs_locaux_existants.filter(b=>b.site===s);
/* icônes : grille 24, trait 1,5 (tools/design.py) */
const ICO={recherche:'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5',soleil:'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
 theme:'M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z',menu:'M4 7h16M4 12h16M4 17h16',fermer:'M6 6l12 12M18 6 6 18',alerte:'M12 4 3 20h18zM12 10v4M12 17v.5',
 info:'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8v.5',incendie:'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM12 8v8M8 12h8',suiv:'M9 6l6 6-6 6',
 proprietes:'M10 6h10M10 12h10M10 18h10M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2',grille:'M4 4h16v16H4zM4 10h16M4 15h16M10 4v16',liste:'M9 6h11M9 12h11M9 18h11M4 6h.5M4 12h.5M4 18h.5',
 lien:'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6',actualiser:'M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5'};
const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
const ic=(k,c,s=18)=>'<svg width="'+s+'" height="'+s+'" viewBox="0 0 24 24" fill="none" stroke="'+c+'" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+ICO[k]+'"/></svg>';
const EMB=[['locaux','Locaux','M8 20H4V8h16v12h-8M12 20v-4a4 4 0 0 0-4 4','M4 4.5h16M4 3v3M20 3v3'],
 ['incendie','Sécurité incendie','M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14','M9 15h6'],
 ['entretien','Entretien','M5 12h11l-1.5 8h-8zM7.5 12a3 3 0 0 1 6 0M14 15l6-11','M5 3v4M3 5h4'],
 ['maintenance','Maintenance','M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z','M17 14h3l1.5 2.6-1.5 2.6h-3l-1.5-2.6z'],
 ['environnement','Environnement','M5 19C5 10 10 5 19 5c0 9-5 14-14 14z','M5 19l9-9'],
 ['projets','Projets','M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5','M15 11.5h4V15h-4z']];
const BAS=[['bim','Bâtiments','M4,21h16M6,21V4h12v17M6,9h12M6,14h12M10,21v-3h4v3'],['elements','Éléments','M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5']];
const emb=(e,t,c,s)=>'<svg width="'+s+'" height="'+s+'" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+e[2]+'" stroke="'+t+'"/>'+(e[3]?'<path d="'+e[3]+'" stroke="'+c+'"/>':'')+'</svg>';
const COTE='<svg width="22" height="10" viewBox="0 0 22 10" aria-hidden="true"><path d="M1 5h20M1 1v8M21 1v8" stroke="#E39A4B" stroke-width="1.3"/></svg>';
const bar=(r,a,w,cl)=>{const p=a?Math.max(0,Math.min(1,r/a)):0;const px=p>0?Math.max(2,Math.round(p*w)):0;
 return '<div class="bar'+(cl?' '+cl:'')+'" style="width:'+w+'px" aria-hidden="true">'+(px?'<i style="width:'+px+'px"></i>':'')+'</div>';};
/* ------------------------------------------------------------------ état */
const Q=new URLSearchParams(location.search);
const S={vue:Q.get('vue')||'remplissage',site:Q.get('site')||'',mode:Q.get('mode')||'',def:Q.has('def'),defauts:Q.has('defauts')};
if(Q.has('clair'))document.body.classList.add('clair');
function chrome(){const clair=document.body.classList.contains('clair');
 const f=['Locaux','Tableau de bord','Groupe HELORA'];if(S.site)f.push(NOM[S.site]);
 $('hd').innerHTML='<div class="marque"><svg width="30" height="24" viewBox="0 0 34 28" aria-hidden="true"><path d="M2 14h22M13 3v22M30 3v22" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/></svg>MIHA</div><div class="msep"></div>'+
  '<div class="metier">'+emb(EMB[0],'#FFFFFF','#E39A4B',28)+'</div><nav id="fil" aria-label="Fil d\'Ariane">'+f.map((t,i)=>(i?COTE:'')+(i===f.length-1?'<b aria-current="page">'+esc(t)+'</b>':'<span>'+esc(t)+'</span>')).join('')+'</nav>'+
  '<div id="aller" role="search">'+ic('recherche','#4A6166')+'Aller à : code du local, site, bloc</div>'+
  '<button id="theme">'+ic(clair?'theme':'soleil','#FFFFFF')+(clair?'Thème sombre':'Thème clair')+'</button>';
 $('theme').onclick=()=>{document.body.classList.toggle('clair');tout();};
 const tr=css('--Encre2'),ch=css('--Chaud'),on=css('--AT');
 let h='<button class="it" style="top:8px" aria-label="Ouvrir le menu">'+ic('menu',tr,22)+'</button><div class="rs" style="top:60px"></div>';
 EMB.forEach((e,i)=>{const a=e[0]==='locaux';h+='<button class="it'+(a?' on':'')+'" style="top:'+(64+i*48)+'px" aria-label="'+e[1]+'"'+(a?' aria-current="page"':'')+'>'+emb(e,a?on:tr,ch,22)+'</button>';});
 h+='<div class="rs" style="top:'+(64+6*48+2)+'px"></div>';
 BAS.forEach((e,i)=>{h+='<button class="it" style="top:'+(64+6*48+4+i*48)+'px" aria-label="'+e[1]+'">'+emb([0,0,e[2]],tr,ch,22)+'</button>';});
 $('rail').innerHTML=h;}
function nav(o,sel){Object.assign(S,o);const q=new URLSearchParams();if(S.vue!=='remplissage')q.set('vue',S.vue);if(S.site)q.set('site',S.site);
 if(S.mode)q.set('mode',S.mode);if(S.def)q.set('def','');if(S.defauts)q.set('defauts','');if(document.body.classList.contains('clair'))q.set('clair','');
 history.replaceState(null,'','?'+q.toString().replace(/=(&|$)/g,'$1'));tout();
 const f=sel&&document.querySelector(sel);if(f)f.focus();}
function haut(){const sg=score('',false);
 $('sous').textContent=n0(N(''))+' locaux existants sur '+SITES.length+' sites · calculé au chargement · relevé du 09/12/2026, 20:40';
 const O=[['surfaces','Surfaces',''],['remplissage','Remplissage',pc(sg.ren,sg.app)],['risques','Risques',''],['changements','Changements','']];
 $('ong').innerHTML=O.map(o=>'<button role="tab" aria-selected="'+(S.vue===o[0])+'" class="'+(S.vue===o[0]?'on':'')+'" data-v="'+o[0]+'">'+o[1]+(o[2]?' <i>'+o[2]+'</i>':'')+'</button>').join('');
 $('ong').querySelectorAll('button').forEach(b=>b.onclick=()=>{const v=b.dataset.v;if(v==='surfaces'||v==='changements'){toast('Panneau de l\'équipe B');return;}nav({vue:v,mode:'',def:false,defauts:false},'#ong button[data-v="'+v+'"]');});
 let h='';const tr=css('--Encre2'),al=css('--Alerte');
 if(S.vue==='remplissage'){
  h+='<nav class="seg" style="left:742px;top:12px" aria-label="Présentation"><button class="'+(S.mode?'':'on')+'" data-m="" aria-pressed="'+!S.mode+'">'+'Par site</button><button class="'+(S.mode?'on':'')+'" data-m="matrice" aria-pressed="'+!!S.mode+'">Champs × sites</button></nav>';
  h+='<button class="btn'+(S.def?' on':'')+'" id="bdef" style="left:978px;top:12px;width:120px" aria-pressed="'+S.def+'">'+ic('proprietes',tr)+'La règle</button>';
 }
 h+='<button class="btn'+(S.defauts?' on':'')+'" id="bdft" style="left:1106px;top:12px;width:188px" aria-pressed="'+S.defauts+'">'+ic('alerte',al)+'Données à vérifier <i>'+DEFAUTS().length+'</i></button>';
 $('haut').innerHTML=h;
 $('haut').querySelectorAll('.seg button').forEach(b=>b.onclick=()=>nav({mode:b.dataset.m,def:false,defauts:false},'.seg button[data-m="'+b.dataset.m+'"]'));
 if($('bdef'))$('bdef').onclick=()=>nav({def:!S.def,defauts:false,mode:''},S.def?'#bdef':'#droite h2');
 $('bdft').onclick=()=>nav({defauts:!S.defauts,def:false,mode:''},S.defauts?'#bdft':'#large h2');}
/* ------------------------------------------------------------------ panneau Remplissage */
function gaucheRemp(){const rows=SITES.map(s=>({s,...score(s,false)})).sort((a,b)=>b.ren/b.app-a.ren/a.app||N(b.s)-N(a.s));
 const sg=score('',false);
 let h='<div class="ph"><h2 id="tg">Par site</h2><span>part des champs applicables renseignés</span></div>';
 h+='<div class="g th" style="grid-template-columns:186px 170px 1fr"><div>Site</div><div>Remplissage</div><div class="num">%</div></div>';
 const ligne=(s,r,cl)=>{const lab=s?NOM[s]+', '+n0(N(s))+' locaux existants, '+pc(r.ren,r.app)+' des champs renseignés, '+n0(r.ren)+' sur '+n0(r.app)+(vide0(s)?', BU seul':''):'Groupe HELORA, '+n0(N(''))+' locaux existants, '+pc(r.ren,r.app);
  const sel=(S.site===s);const v0=s&&vide0(s);
  return '<button class="g hr '+cl+(sel?' on':'')+'" style="grid-template-columns:186px 170px 1fr" data-s="'+s+'" aria-pressed="'+sel+'" aria-label="'+esc(lab)+'">'+
   '<div><div class="l1">'+(s?NOM[s]:'Groupe HELORA')+'</div><div class="l2">'+(s?CODE(s)+' · '+n0(N(s))+' locaux':SITES.length+' sites · '+n0(N(''))+' locaux')+'</div></div>'+
   '<div>'+bar(r.ren,r.app,150)+'</div><div class="nb">'+(v0?'<span style="display:inline-flex;gap:6px;align-items:center" title="BU seul">'+ic('alerte',css('--Alerte'),16)+pc(r.ren,r.app)+'</span>':pc(r.ren,r.app))+'</div></button>';};
 h+=ligne('',sg,'tt');rows.forEach(r=>h+=ligne(r.s,r,''));
 const sr=SANSREF(),p1=sr.filter(x=>BU_PO1.includes(x));
 h+='<div class="pied" style="top:476px">'+ic('info',css('--Encre2'),16)+'<span>'+sr.length+' sites du référentiel sans local existant ('+p1.join(', ')+' et '+(sr.length-p1.length)+' sites des pôles 2 à 5) : hors calcul, jamais à 0 %. Seules les lignes « Oui » sont lues au chargement.</span></div>';
 h+='<div class="pied" style="top:548px">'+ic('alerte',css('--Alerte'),16)+'<span>BU seul : fiche sans aucun des 19 champs comptés.</span></div>';
 $('gauche').innerHTML=h;
 $('gauche').querySelectorAll('.hr').forEach(b=>b.onclick=()=>nav({site:b.dataset.s===S.site?'':b.dataset.s},'#gauche .hr[data-s="'+b.dataset.s+'"]'));}
function droiteRemp(){const s=S.site,r=score(s,false),rh=score(s,true);
 let h='<div class="dh"><h2>'+(s?NOM[s]:'Groupe HELORA')+'</h2><div class="meta">'+(s?CODE(s)+(VILLE[s]?' · '+VILLE[s]:'')+' · ':SITES.length+' sites · ')+n0(N(s))+' locaux existants · 19 champs comptés pour chaque local, 2 selon une condition</div>'+
  (s?'<button class="xbtn" id="bx" aria-label="Fermer le détail de '+NOM[s]+' et revenir au groupe">'+ic('fermer',css('--Encre2'),20)+'</button>':'')+'</div>';
 /* locaux sans aucun champ : exact si un champ est rempli partout (0) ou si tous sont vides (N) ; sinon borne N - max(champ) */
 const sb=x=>{if(vide0(x))return[N(x),N(x)];const m=Math.max(...BASE.map(f=>C(x,f)));return[0,N(x)-m];};
 const bb=s?sb(s):SITES.map(sb).reduce((t,v)=>[t[0]+v[0],t[1]+v[1]],[0,0]);
 const sansT=bb[0]===bb[1]?n0(bb[0]):bb[0]===0?'≤\u00a0'+n0(bb[1]):n0(bb[0])+' à '+n0(bb[1]);
 const bt=pc(rh.ren,rh.app)!==pc(r.ren,r.app);
 h+='<div class="hero"><div class="v">'+pc(r.ren,r.app)+'</div><div class="t">des champs applicables<br>sont renseignés : <b>'+n0(r.ren)+'</b> sur '+n0(r.app)+(bt?'<br><span class="mut">au plus '+pc(rh.ren,rh.app)+' (groupes à croiser)</span>':'')+'</div>'+
  '<div class="f"><div><b>'+sansT+'</b>locaux sans aucun champ compté'+(!s?' (tous ceux de '+SITES.filter(vide0).map(CODE).join(' et ')+')':'')+'</div><div><b>0</b>fiche complète : Département vide partout</div></div></div>';
 const ligne=(lib,typ,ren,app,cond,pre)=>'<div class="fr'+(cond?' c2':'')+'" role="row" aria-label="'+esc(lib+', '+(app?(pre||'')+n0(ren)+' sur '+n0(app)+', '+pc(ren,app):'sans objet'))+'"><div'+(cond?' style="grid-column:1/3"':'')+'>'+esc(lib)+(cond?'<span class="s">'+esc(cond)+'</span>':'')+'</div>'+(cond?'':'<div>'+bar(ren,app,44,'fin')+'</div>')+
  '<div class="fx">'+(app?(pre||'')+n0(ren)+' / '+n0(app):'<span class="vide">sans objet</span>')+'</div><div class="pc">'+(app?(pre||'')+pc(ren,app):'')+'</div></div>';
 /* champ conditionnel : le relevé ne croise pas la case et le groupe ; exact seulement si aucun groupe n'est encodé */
 const cond=(lib,cs,g,a)=>{const sub='si '+cs+' = oui ('+n0(a)+(a&&a===N(s)?' = tous':a>1?' locaux':' local')+')';if(!a)return ligne(lib,'',0,0,sub);
  if(!g)return ligne(lib,'',0,a,sub);
  return '<div class="fr c2" role="row" aria-label="'+esc(lib+', au plus '+n0(Math.min(g,a))+' sur '+n0(a)+', à croiser local par local')+'"><div style="grid-column:1/3">'+esc(lib)+'<span class="s">'+esc(sub)+'</span></div>'+
   '<div class="fx">≤\u00a0'+n0(Math.min(g,a))+' / '+n0(a)+'</div><div class="pc"><span class="vide" style="font-weight:400">à croiser</span></div></div>';};
 const bloc=(nom,champs)=>{const x=rub(s,nom,champs);let b='<div class="rub"><b>'+nom+'</b><span>'+(nom==='Technique'?'1 + 2 conditionnels':nom==='Influences externes'?'1 champ, oui/non':champs.length+' champs')+'</span><em>'+(x.borne?'≤\u00a0':'')+pc(x.ren,x.app)+'</em></div>';
  champs.forEach(c=>b+=ligne(c[1],c[2],C(s,c[0]),N(s)));
  if(nom==='Technique'){b+=cond('Groupe d\'extraction','Extraction',C(s,'Nom_GE'),ext(s));b+=cond('Groupe de pulsion','Pulsion',C(s,'Nom_GP'),pul(s));}
  if(nom==='Influences externes')b+=ligne('Influences externes','',infl(s),N(s),'17 familles encodées sur 17');
  return b;};
 h+='<div class="col" style="left:18px" role="table" aria-label="Taux de remplissage par champ, colonne 1">'+RUB.slice(0,4).map(x=>bloc(x[0],x[1])).join('')+'</div>';
 h+='<div class="col" style="left:394px" role="table" aria-label="Taux de remplissage par champ, colonne 2">'+RUB.slice(4).map(x=>bloc(x[0],x[1])).join('');
 h+='<div class="hs"><div class="rub"><b>Hors score</b><span>montrés à part</span></div>'+
  '<p><b>Extraction, Pulsion</b> : cases à cocher, « non » = non ou pas encodé ('+n0(ext(s))+' et '+n0(pul(s))+' cochées) ; elles ne servent que de condition.</p>'+
  '<p><b>Protection incendie</b> : aucune valeur « sans », donc vide ambigu. Voir Risques ('+(RF(s)?n0(RF(s))+' locaux RF':'aucun degré encodé')+').</p>'+
  '<p><b>Titre HAP</b> (Kennedy seul), <b>Projet</b> (lien facultatif), <b>Code, BU, Item_ID, Existe</b> (structure du code).</p></div></div>';
 $('droite').innerHTML=h;
 if($('bx'))$('bx').onclick=()=>nav({site:''},'#gauche .hr[data-s="'+s+'"]');}
function matrice(){const cols=['',...SITES.slice().sort((a,b)=>{const x=score(a,false),y=score(b,false);return y.ren/y.app-x.ren/x.app||N(b)-N(a);})];
 let h='<div class="ph"><h2 id="tl">Champs × sites</h2><span>part des locaux existants où le champ est renseigné · vue tableau, chaque valeur est lisible sans couleur</span></div><div class="mx" role="table" aria-labelledby="tl">';
 h+='<div class="mr h" role="row"><div role="columnheader">Rubrique</div><div role="columnheader">Champ</div>'+cols.map(s=>'<div role="columnheader" class="num'+(s?'':' g1')+'"><b>'+(s?NOM[s]:'Groupe')+'</b>'+n0(N(s))+' locaux</div>').join('')+'</div>';
 const cell=(ren,app)=>'<div role="cell" class="cell"><span'+(ren===0?' class="vide"':'')+'>'+pc(ren,app)+'</span>'+bar(ren,app,44)+'</div>';
 RUB.forEach((x,i)=>{const L=x[1].map(c=>[c[1],s=>[C(s,c[0]),N(s)]]);
  if(x[0]==='Technique'){L.push(['Groupe d\'extraction *',s=>[C(s,'Nom_GE'),ext(s),'x']]);L.push(['Groupe de pulsion *',s=>[C(s,'Nom_GP'),pul(s),'x']]);}
  if(x[0]==='Influences externes')L.push(['Influences externes',s=>[infl(s),N(s)]]);
  L.forEach((l,j)=>{h+='<div class="mr'+(j===0?' r0':'')+'" role="row"><div class="rb" role="rowheader">'+(j===0?x[0].replace(' externes',''):'')+'</div><div role="rowheader">'+esc(l[0])+'</div>'+
   cols.map(s=>{const v=l[1](s);if(!v[1])return '<div role="cell" class="num'+(s?'':' g1')+'"><span class="vide">sans objet</span></div>';
    if(v[2]==='x'&&v[0])return '<div role="cell" class="num'+(s?'':' g1')+'"><span class="vide">à croiser</span></div>';
    return cell(v[0],v[1]).replace('class="cell"','class="cell'+(s?'':' g1')+'"');}).join('')+'</div>';});});
 h+='<div class="mr tot" role="row"><div></div><div role="rowheader">Remplissage</div>'+cols.map(s=>{const r=score(s,false);return '<div role="cell" class="cell'+(s?'':' g1')+'"><span>'+pc(r.ren,r.app)+'</span>'+bar(r.ren,r.app,44)+'</div>';}).join('')+'</div></div>';
 h+='<div class="pied" style="top:556px">'+ic('info',css('--Encre2'),16)+'<span>* Seulement sur les locaux où la case Extraction ou Pulsion est cochée. « à croiser » : groupes encodés, mais le relevé ne dit pas s\'ils sont sur les locaux cochés (l\'appli le calcule local par local). « sans objet » : aucune case cochée. Ligne Remplissage : champs renseignés ÷ champs applicables, sommés sur les locaux.</span></div>';
 $('large').innerHTML=h;}
/* ------------------------------------------------------------------ définition */
/* score d'une définition quelconque : champs fixes (+ influences), conditionnels ou non ; sert à comparer v2, A tour 1, B provisoire */
function scoreDef(s,champs,cond){const app=N(s)*(champs.length+1)+(cond?ext(s)+pul(s):0);return{ren:champs.reduce((t,f)=>t+C(s,f),0)+infl(s),app};}
function definition(){
 const A1=BASE.filter(f=>f!=='NbLit'&&f!=='NbFaut'),B20=BASE.concat(['Degré de protection incendie']);
 let h='<div class="dh"><h2 tabindex="-1">La règle du remplissage</h2><div class="meta">Règle unique v2 (tour 2), à valider par Anand · codée par B, chargée par C</div><button class="xbtn" id="bx" aria-label="Fermer la règle">'+ic('fermer',css('--Encre2'),20)+'</button></div>';
 h+='<div class="doc" style="right:330px">';
 h+='<h3>Qui est compté</h3><p>Les locaux dont <b>Existe ? = « Oui »</b> : '+n0(N(''))+'. Les autres lignes ne sont pas lues.</p>';
 h+='<h3>La formule</h3><p><b>Champs renseignés ÷ champs applicables</b>, sommés sur les locaux du site, du bloc ou du groupe. Même poids pour chaque champ.</p>';
 h+='<h3>Le principe</h3><p>Un champ compte si « vide » ne peut vouloir dire que « pas encodé » : il offre une réponse pour chaque cas réel (« Non », G0, 0 lit).</p>';
 h+='<h3>Champs applicables</h3><p><b>19 par local</b> : Identité 3, Usage 2, Dimensions 6 (surface, périmètre, hauteur, personnes, lits, fauteuils), Climatisé, Sécurité 6 (protection électrique et 5 Oui/Non), influences externes (oui si 17 familles sur 17). <b>Plus 1</b> si Extraction est cochée (groupe d\'extraction), <b>plus 1</b> si Pulsion est cochée (groupe de pulsion).</p>';
 h+='<h3>Renseigné</h3><p>Texte : non vide sans les espaces, ni « NA », « 0 », « - ». Choix et Oui/Non : une valeur (« Non » compte). Surface, périmètre, hauteur : plus de 0. Personnes, lits, fauteuils : 0 compte.</p>';
 h+='<h3>Hors score</h3><p>Extraction, Pulsion (cases à cocher), protection incendie (pas de « sans »), Titre HAP, Projet, Code, BU, Item_ID, Existe.</p></div>';
 h+='<div class="doc" style="left:452px"><h3>Même relevé, trois règles</h3><div class="dt" style="grid-template-columns:96px 68px 64px 64px"><div class="h">Site</div><div class="h n">Retenue</div><div class="h n">A tour 1</div><div class="h n">B tour 1</div>';
 ['',...SITES].forEach(s=>{const r=score(s,false),a=scoreDef(s,A1,true),b=scoreDef(s,B20,false);
  h+='<div>'+(s?NOM[s]:'<b>Groupe</b>')+'</div><div class="n"><b>'+pc(r.ren,r.app)+'</b></div><div class="n">'+pc(a.ren,a.app)+'</div><div class="n">'+pc(b.ren,b.app)+'</div>';});
 h+='</div><p style="margin-top:8px"><b>A tour 1</b> (17 champs) laissait lits et fauteuils hors score, alors que 0 est une réponse comme pour les personnes. <b>B tour 1</b> (20 champs) comptait la protection incendie, dont le vide est ambigu comme celui des cases à cocher, et laissait les groupes hors du pourcentage, contre la règle d\'Anand (« seulement quand ils s\'appliquent »).</p></div>';
 $('droite').innerHTML=h;$('bx').onclick=()=>nav({def:false},'#bdef');}
/* ------------------------------------------------------------------ défauts de données */
function DEFAUTS(){const m2=SITES.reduce((t,s)=>t+BLOCS(s).reduce((u,b)=>u+b.m2,0),0);const avS=C('','Surface');
 const surfHors=G.surface_renseignee_toutes_lignes-avS;const blN=BLOCS('CHJ').find(b=>b.bloc==='N');
 const sv=DATA.services_m2_top5_locaux_existants;const m2CHT=Number((sv['CHT (2 services)'].match(/(\d+)\s*$/)||[])[1]);
 const m2s=s=>BLOCS(s).reduce((u,b)=>u+b.m2,0);
 return [
 ['Département vide partout','0 fiche sur '+n0(N(''))+' : la vue « m² par département » est impossible aujourd\'hui.','« Département : vide dans les '+n0(N(''))+' fiches. » Pas de graphique vide.'],
 ['Surfaces absentes',n0(N('')-avS)+' locaux existants sans surface, dont tout Warquignies ('+n0(N('CHW'))+') et tout '+NOM.CHM+' ('+n0(N('CHM'))+') ; bloc N de Jolimont : '+n0(blN.locaux_existants)+' locaux, 0 m².','« '+n0(m2)+' m² connus sur '+n0(avS)+' locaux existants (sur '+n0(N(''))+') ». Jamais « surface du groupe ».'],
 ['Fiches réduites au BU','Warquignies et '+NOM.CHM+' : ni nom, ni service, ni surface, ni aucun autre champ compté ('+n0(N('CHW')+N('CHM'))+' locaux).','« BU seul » à côté du site, et 0 % de remplissage.'],
 ['Services hétérogènes','Casse et variantes (Jolimont : 108 services) ; Tubize : service « 0 » = '+n0(m2CHT)+' m², '+(m2CHT===m2s('CHT')?'toute la surface de ses locaux existants':'')+' ; « circulation » et « zone technique » encodés comme services.','Services tels qu\'encodés, non fusionnés ; « 0 » et « NA » comptés comme vides.'],
 ['Cases Extraction et Pulsion','« Non » = non ou pas encodé. Jolimont : '+C('CHJ','Nom_GP')+' groupes de pulsion pour '+pul('CHJ')+' cases cochées. Kennedy : Extraction cochée sur '+n0(ext('KEN'))+' locaux sur '+n0(N('KEN'))+', aucun groupe.','Hors score ; groupe compté seulement si la case est cochée ; « à vérifier » pour Kennedy.'],
 ['Protection incendie sans valeur « sans »','Vide = pas de degré RF, ou pas encodé : indiscernable.','« '+n0(N('')-RF(''))+' sans valeur », jamais « non RF ».'],
 ['Données sur des lignes non existantes',n0(surfHors)+' lignes avec une surface ('+n0(G.m2_toutes_lignes-m2)+' m²), '+horsAm+' amiante = Oui, '+horsRF+' degrés RF ; '+G.existe_vide+' ligne sans valeur dans Existe ?.','Non lues au chargement (filtre Existe = « Oui ») : constat daté sous les risques, à refaire hors tableau (mesure M0 de C).'],
 ['Bouche-trous « NA » et « 0 »','Comptés comme remplis par le relevé du 09/12 ; l\'échantillon du 08/12 en voyait 394 « NA » sur 1 028 lignes.','Remplissage calculé sans eux dans l\'appli ; l\'écart n\'est pas mesuré ici.'],
 ['Influences externes','2 locaux encodés sur '+n0(N(''))+' ; le titre « CHJ/N00/001 - AA » n\'a pas le bloc.','Jointure par la colonne Local (identifiant), jamais par le titre.'],
 ['Code vide','Vide dans ce relevé ; l\'échantillon du 08/12 voyait « NA » et « CHJ/A/00/001/0 » en field_6.','Hors score (structure) ; la colonne lue est à vérifier.'],
 ['Code de site CHM','Absent de la Liste des sites et des Business Units (relevé du 08/12) ; ses blocs '+BLOCS('CHM').map(b=>b.bloc).join(', ')+' sont ceux de CON, Constantinople (Mons). Question posée à Anand.',
  CHMCON?'Cas confirmé : « Constantinople », code CON (CHM), coupe de CON ; correspondance tenue dans l\'appli, aucune liste modifiée.':'En attendant : « CHM, hors Liste des sites », blocs « hors coupe ». Si CHM = CON : « Constantinople » et la coupe de CON.'],
 ['Sites sans local existant','Seules les lignes « Oui » sont lues : un site du référentiel sans local ne dit pas s\'il a des lignes « Non » (16 sites, 16 200 lignes au 09/12) ou aucune ligne ('+SANSREF().filter(x=>BU_PO1.includes(x)).join(', ')+').','« Aucun local existant », sans nombre de lignes, et jamais 0 %.']];}
function defauts(){const L=DEFAUTS();const al=css('--Alerte');const m=Math.ceil(L.length/2);
 let h='<div class="ph"><h2 id="tl" tabindex="-1">Données à vérifier</h2><span>'+L.length+' défauts qui faussent le tableau s\'il ne les dit pas · relevé du 09/12/2026 · chaque point dit ce que l\'écran affiche</span>'+
  '<button class="xbtn" id="bx" style="top:8px" aria-label="Fermer les données à vérifier">'+ic('fermer',css('--Encre2'),20)+'</button></div>';
 const col=(a,left)=>'<div class="doc" style="top:60px;left:'+left+'px;width:606px;right:auto" role="list">'+a.map(d=>'<div class="df" role="listitem">'+ic('alerte',al,16)+'<div><div class="t">'+esc(d[0])+'</div><div class="x">'+esc(d[1])+'</div><div class="a">'+esc(d[2])+'</div></div></div>').join('')+'</div>';
 h+=col(L.slice(0,m),18)+col(L.slice(m),652);
 $('large').innerHTML=h;$('bx').onclick=()=>nav({defauts:false},'#bdft');}
/* ------------------------------------------------------------------ panneau Risques */
function cellR(s,k,f){const o=rOui(s,k),r=C(s,f);if(!r)return '<div class="c" title="Champ vide dans les '+n0(N(s))+' locaux"><span class="vide">vide</span></div>';
 return '<div class="c"><div class="nb">'+n0(o)+'</div><div class="l2">sur '+n0(r)+'</div></div>';}
function gaucheRisq(){let h='<div class="ph"><h2 id="tg">Par site</h2><span>locaux existants où le champ vaut Oui</span></div>';
 h+='<div class="g th rg"><div>Site</div><div class="num">Amiante</div><div class="num">Produits dangereux</div><div class="num">RX</div><div class="num">Locaux RF</div></div>';
 const ligne=(s,cl)=>{const sel=S.site===s;const lab=(s?NOM[s]:'Groupe HELORA')+', '+n0(N(s))+' locaux existants. '+RQ.map(q=>{const r=C(s,q[2]);return q[1]+' : '+(r?n0(rOui(s,q[3]))+' sur '+n0(r)+' renseignés':'champ vide partout');}).join('. ')+'. Locaux RF : '+(RF(s)?n0(RF(s)):'aucune valeur');
  return '<button class="g hr rg '+cl+(sel?' on':'')+'" data-s="'+s+'" aria-pressed="'+sel+'" aria-label="'+esc(lab)+'"><div><div class="l1">'+(s?NOM[s]:'Groupe HELORA')+'</div><div class="l2">'+(s?REF(s)+' · ':'')+n0(N(s))+' locaux</div></div>'+
   RQ.map(q=>cellR(s,q[3],q[2])).join('')+(RF(s)?'<div class="c"><div class="nb">'+n0(RF(s))+'</div><div class="l2">toute valeur</div></div>':'<div class="c"><span class="vide">vide</span></div>')+'</button>';};
 h+=ligne('','tt');SITES.slice().sort((a,b)=>RF(b)-RF(a)||N(b)-N(a)).forEach(s=>h+=ligne(s,''));
 h+='<div class="pied" style="top:476px">'+ic('info',css('--Encre2'),16)+'<span>« vide » : le champ n\'est renseigné dans aucun local du site. « sur n » : locaux où le champ est renseigné (Oui ou Non).</span></div>';
 h+='<div class="pied" style="top:524px">'+ic('alerte',css('--Alerte'),16)+'<span>Les lignes dont Existe ? n\'est pas « Oui » ne sont pas lues. Au relevé du 09/12 elles portaient '+horsAm+' amiante = Oui et '+horsRF+' degrés RF : contrôle hors tableau.</span></div>';
 $('gauche').innerHTML=h;
 $('gauche').querySelectorAll('.hr').forEach(b=>b.onclick=()=>nav({site:b.dataset.s===S.site?'':b.dataset.s},'#gauche .hr[data-s="'+b.dataset.s+'"]'));}
function indic(s,top,ico,col,titre,big,unite,desc,lbCov,ren){const n=N(s);
 return '<div class="ind" style="top:'+top+'px">'+ic(ico,col,24)+'<div><h3>'+titre+'</h3><div class="d">'+desc+'</div></div><div class="big">'+big+'<span>'+unite+'</span></div>'+
  '<div class="cov"><div class="lb"><span>'+lbCov+' : <b>'+n0(ren)+'</b> sur '+n0(n)+'</span><span>'+pc(ren,n)+'</span></div>'+bar(ren,n,686)+'</div></div>';}
function droiteRisq(){const s=S.site,dg=css('--Danger'),ch=css('--Chaud');
 let h='<div class="dh"><h2>'+(s?NOM[s]:'Groupe HELORA')+'</h2><div class="meta">'+(s?CODE(s)+' · ':SITES.length+' sites · ')+n0(N(s))+' locaux existants · un local compte si le champ vaut Oui ; RF : tout degré de protection incendie</div>'+
  (s?'<button class="xbtn" id="bx" aria-label="Fermer le détail de '+NOM[s]+' et revenir au groupe">'+ic('fermer',css('--Encre2'),20)+'</button>':'')+'</div>';
 if(!s){let top=66;
  RQ.forEach(q=>{const o=rOui(s,q[3]),r=C(s,q[2]);
   h+=indic(s,top,'alerte',css('--Alerte'),q[1],n0(o),o>1?'locaux':'local','Oui '+n0(o)+' · Non '+n0(r-o)+' · non renseigné '+n0(N(s)-r),'Renseigné',r);top+=112;});
  const v=Object.keys(G.protection_incendie_toutes_lignes).filter(k=>k!=='vide').map(Number).sort((a,b)=>a-b).join(', ');
  h+=indic(s,top,'incendie',ch,'Locaux RF, quel que soit le degré',n0(RF(s)),'locaux','Degrés encodés dans HEL-ISE : '+v+' · '+n0(N(s)-RF(s))+' sans valeur : non RF ou pas encodé, on ne peut pas les distinguer','Avec un degré',RF(s));
  h+='<div class="msg" style="top:528px">'+ic('info',css('--Encre2'),18)+'<span><b>Non renseigné ne veut pas dire sans risque.</b> <span class="mut">Les nombres comptent les « Oui » ; la barre montre sur combien de locaux la question a une réponse.</span></span></div>';
 }else{
  h+='<div class="kp" style="top:74px">'+RQ.map(q=>{const r=C(s,q[2]);return '<div><div class="k">'+q[1]+'</div><div class="v">'+(r?n0(rOui(s,q[3])):'<span class="vide" style="font-size:18px">vide</span>')+'</div><div class="s">'+(r?'renseigné sur '+n0(r)+' / '+n0(N(s)):'aucun local renseigné')+'</div>'+bar(r,N(s),150,'fin')+'</div>';}).join('')+
   '<div><div class="k">Locaux RF</div><div class="v">'+(RF(s)?n0(RF(s)):'<span class="vide" style="font-size:18px">vide</span>')+'</div><div class="s">avec un degré sur '+n0(N(s))+'</div>'+bar(RF(s),N(s),150,'fin')+'</div></div>';
  const rien=!RF(s)&&RQ.every(q=>!C(s,q[2]));
  if(rien){h+='<div class="msg" style="top:196px">'+ic('alerte',css('--Alerte'),18)+'<span><b>Aucune des quatre questions n\'a de réponse à '+NOM[s]+'.</b><br><span class="mut">Amiante, produits dangereux, RX et degré de protection incendie sont vides dans les '+n0(N(s))+' locaux existants : le tableau ne peut pas dire s\'il y a des locaux à risque. Ils se complètent dans la fiche du local, rubrique Sécurité.</span></span></div>';
   const bl=BLOCS(s).map(b=>b.bloc),hc=bl.filter(b=>horsCoupe(s,b));
   h+='<div class="msg" style="top:300px">'+ic('info',css('--Encre2'),18)+'<span class="mut">Blocs avec des locaux existants : '+bl.join(', ')+'. '+(hc.length===bl.length?'Tous hors coupe : '+CODE(s)+' n\'est pas dans les Business Units.':hc.length?'Hors coupe : '+hc.join(', ')+'.':'Un clic sur un bloc ouvre la coupe de '+REF(s)+'.')+'</span></div>';
   $('droite').innerHTML=h;$('bx').onclick=()=>nav({site:''},'#gauche .hr[data-s="'+s+'"]');return;}
  const B=BLOCS(s),Bk=B.filter(b=>b.avec_protection_incendie||b.amiante_oui).sort((a,b)=>b.avec_protection_incendie-a.avec_protection_incendie);
  h+='<div class="z" style="left:18px;right:18px;top:196px"><div class="zt" style="display:flex;gap:10px;align-items:baseline;margin-bottom:6px"><h3>Par bloc</h3><span class="mut" style="font-size:12.5px">'+B.length+' blocs avec des locaux existants · un clic ouvre la coupe ; « hors coupe » : bloc absent des Business Units</span></div>';
  h+='<div class="g th bg" style="height:30px"><div style="padding-left:0">Bloc</div><div class="num">Locaux existants</div><div class="num">Locaux RF</div><div class="num">Amiante = Oui</div><div></div></div>';
  Bk.forEach(b=>{const hc=horsCoupe(s,b.bloc);h+='<'+(hc?'div':'button')+' class="g hr bg" style="height:42px" '+(hc?'role="group" ':'')+'aria-label="Bloc '+b.bloc+', '+n0(b.locaux_existants)+' locaux existants, '+b.avec_protection_incendie+' locaux RF, '+b.amiante_oui+' amiante oui. '+(hc?'Hors coupe : bloc absent des Business Units':'Ouvrir la coupe du bloc')+'"><div style="padding-left:0"><div class="l1">Bloc '+b.bloc+'</div></div>'+
   '<div class="nb" style="font-weight:400">'+n0(b.locaux_existants)+'</div><div class="nb">'+n0(b.avec_protection_incendie)+'</div><div class="nb">'+(b.amiante_oui?n0(b.amiante_oui):'<span class="mut" style="font-weight:400">0</span>')+'</div><div style="text-align:right">'+(hc?'<span class="vide" style="font-size:12.5px">hors coupe</span>':'<span class="lien">Ouvrir la coupe'+ic('suiv',css('--AT'),14)+'</span>')+'</div></'+(hc?'div':'button')+'>';});
  const autres=B.length-Bk.length;
  if(RF(s)||rOui(s,'amiante_oui'))h+='<p class="mut" style="font-size:12.5px;margin-top:8px">'+autres+' autres blocs : aucun degré RF ni amiante = Oui encodé.</p>';
  else h+='<p class="mut" style="font-size:12.5px;margin-top:8px">Aucun bloc avec un degré RF ou un amiante = Oui encodé.</p>';
  const pd=rOui(s,'produit_dangereux_oui'),rx=rOui(s,'rx_oui');
  if(pd||rx)h+='<p style="font-size:12.5px;margin-top:6px">Produits dangereux = Oui : '+pd+' local · RX = Oui : '+rx+' local · <span class="vide">bloc absent du relevé du 09/12 (l\'appli l\'affiche depuis le local)</span></p>';
  h+='</div>';
  h+='<div class="msg" style="top:528px">'+ic('info',css('--Encre2'),18)+'<span><b>Non renseigné ne veut pas dire sans risque.</b> <span class="mut">Amiante renseigné sur '+n0(C(s,'Amiante'))+' locaux de '+NOM[s]+' sur '+n0(N(s))+'.</span></span></div>';}
 $('droite').innerHTML=h;
 if($('bx'))$('bx').onclick=()=>nav({site:''},'#gauche .hr[data-s="'+s+'"]');}
function toast(t){const e=$('toast');e.textContent=t;e.style.display='block';clearTimeout(toast.h);toast.h=setTimeout(()=>e.style.display='none',2600);}
function tout(){chrome();haut();
 const large=S.defauts||(S.vue==='remplissage'&&S.mode==='matrice');
 $('large').hidden=!large;$('gauche').hidden=large;$('droite').hidden=large;
 if(S.defauts){defauts();return;}
 if(large){matrice();return;}
 if(S.vue==='remplissage'){gaucheRemp();if(S.def)definition();else droiteRemp();}
 else{gaucheRisq();droiteRisq();}}
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(S.def)nav({def:false},'#bdef');else if(S.defauts)nav({defauts:false},'#bdft');
 else if(S.mode)nav({mode:''},'.seg button[data-m=""]');else if(S.site){const x=S.site;nav({site:''},'#gauche .hr[data-s="'+x+'"]');}});
tout();
</script></body></html>'''


def main():
    h = HTML
    for k, v in PAL_SOMBRE.items():
        h = h.replace(f'__S_{k}__', v)
    for k, v in PAL.items():
        h = h.replace(f'__C_{k}__', v)
    h = h.replace('__DATA__', json.dumps(D, ensure_ascii=False))
    assert '__S_' not in h and '__C_' not in h, 'jeton de palette non remplacé'
    open(os.path.join(ICI, 'maquette_A.html'), 'w', encoding='utf-8').write(h)
    print('maquette_A.html', len(h), 'octets')


if __name__ == '__main__':
    main()
