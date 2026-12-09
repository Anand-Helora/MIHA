"""T19, équipe B « Tableau de bord groupe » : maquette interactive du tableau de bord Locaux de MIHA (niveau groupe).
Un seul fichier HTML autonome 1366 x 768. Tous les chiffres sont calculés dans la page à partir du relevé réel
rounds/T19/data/locaux_agregats.json (HEL-ISE, 9/12/2026 20 h 40, lecture seule). Aucun chiffre saisi à la main, sauf les
faits cités du relevé T12 (influences externes : 2 locaux ; demandes Heloise : site CHJ ou vide, détails 0002 à 0005, 0011, 0020).
Structure reprise du pilotage par hôpital de T18 (rounds/T18/A/gen_a.py) : tableau à gauche, détail à droite, clic = filtre.
États par l'URL : ?clair  &site=CHJ  &onglet=blocs|services|remplissage|changements  &risque=amiante|pd|rx|rf  &autres
&methode  &etat=chargement  &erreur=heloise  &ecran=pole
Usage : python3 rounds/T19/B/gen_b.py   (écrit maquette_B.html à côté)"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
sys.dont_write_bytecode = True  # n'écrire que dans rounds/T19/B : pas de cache dans tools/__pycache__
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import miha  # noqa: E402  (pictogrammes des pôles de l'écran Scr_Pole)

D = json.load(open(os.path.join(ICI, '..', 'data', 'locaux_agregats.json'), encoding='utf-8'))
assert D['global']['existe_oui'] == 10029 and D['global']['lignes'] == 57244

# Services : le relevé les donne en texte (« zone technique 9387, gériatrie 3088, … ») ; on les découpe sans rien changer.
SERV = {}
for k, v in D['services_m2_top5_locaux_existants'].items():
    m = re.match(r'(\w+) \((\d+)', k)
    top = []
    for x in v.split(', '):
        nom, m2 = re.sub(r'\s+\d+$', '', x).strip(), int(x.split()[-1])
        top.append([nom.replace('«', '').replace('»', '').strip() if nom.startswith('«') else nom, m2, nom.startswith('«')])
    SERV[m.group(1)] = {'n': int(m.group(2)), 'top': top}
PICT = {k: list(v) for k, v in miha.PICTOS.items()}

HTML = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>MIHA · Locaux · Tableau de bord</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--Marque:#073A43;--Accent:#2BB5AF;--AT:#5FD0CA;--Chaud:#E39A4B;--Encre:#E4EEEE;--Encre2:#A3B8BA;--Vide:#8FA4A7;
--Fond:#0E1B1D;--Surface:#15272A;--Couche:#182D31;--Trait:#26393C;--TraitFort:#35504F;--Sel:#12393B;--Alerte:#E0A84A;--Danger:#F2867D;
--Inactif:#1B2E31;--Champ:#DCE6E7;--ChampT:#0F2A2F;--Voile:rgba(255,255,255,.05);--Focus:#5FD0CA;--SurAccent:#0E1B1D;--Piste:#22393C;--Ombre:rgba(0,0,0,.45)}
body.clair{--Marque:#044550;--Accent:#009E99;--AT:#007A75;--Chaud:#B8610F;--Encre:#0F2A2F;--Encre2:#4A6166;--Vide:#56696D;
--Fond:#F3F6F6;--Surface:#FFFFFF;--Couche:#FFFFFF;--Trait:#D6E0E1;--TraitFort:#B7C7C9;--Sel:#E6F4F3;--Alerte:#9A5B00;--Danger:#B3261E;
--Inactif:#EEF2F2;--Champ:#FFFFFF;--ChampT:#0F2A2F;--Voile:rgba(4,69,80,.05);--Focus:#044550;--SurAccent:#FFFFFF;--Piste:#E1EAEB;--Ombre:rgba(4,69,80,.14)}
html,body{width:1366px;height:768px;overflow:hidden}
body{font-family:"Segoe UI","Segoe UI Variable",system-ui,sans-serif;background:var(--Fond);color:var(--Encre);font-size:13px;position:relative;line-height:1.35}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer;text-align:left}
:focus-visible{outline:2px solid var(--Focus);outline-offset:-2px}
svg{display:block;flex-shrink:0}
.num{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.mut{color:var(--Encre2)}
.vide{color:var(--Vide);font-style:italic;font-weight:400}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
/* en-tête et rail (identiques à T18) */
#hd{position:absolute;left:0;top:0;width:1366px;height:56px;background:var(--Marque);color:#fff}
#hd .marque{position:absolute;left:20px;top:0;height:56px;display:flex;align-items:center;gap:8px;font-size:20px;font-weight:600;letter-spacing:.3px}
#hd .msep{position:absolute;left:132px;top:16px;width:1px;height:24px;background:rgba(255,255,255,.25)}
#hd .metier{position:absolute;left:146px;top:14px}
#fil{position:absolute;left:184px;top:0;height:56px;display:flex;align-items:center;gap:8px;font-size:15px;color:#C9D8D9}
#fil b{color:#fff;font-weight:600}
#aller{position:absolute;left:880px;top:10px;width:320px;height:36px;background:#DCE6E7;color:#4A6166;display:flex;align-items:center;gap:8px;padding-left:12px;font-size:14px}
body.clair #aller{background:#fff}
#theme{position:absolute;left:1212px;top:10px;width:142px;height:36px;border:1px solid rgba(255,255,255,.35);display:flex;align-items:center;gap:8px;padding-left:12px;font-size:14px;color:#fff}
#rail{position:absolute;left:0;top:56px;width:56px;height:712px;background:var(--Surface);border-right:1px solid var(--Trait)}
#rail .it{position:absolute;left:0;width:56px;height:48px;display:flex;align-items:center;justify-content:center}
#rail .it.on{background:var(--Sel);box-shadow:inset 3px 0 var(--AT)}
#rail .it.sub{height:40px}
#rail .it.sub.on{background:var(--Sel);box-shadow:inset 3px 0 var(--AT)}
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
.btn[aria-expanded="true"]{background:var(--Sel);border-color:var(--AT)}
.btn.prim{background:var(--Accent);border-color:var(--Accent);color:var(--SurAccent);font-weight:600}
body.clair .btn.prim{background:var(--Marque);border-color:var(--Marque)}
.pan{position:absolute;background:var(--Surface);border:1px solid var(--Trait)}
/* bandeau du groupe */
#band{left:16px;top:60px;width:1278px;height:60px;display:grid;grid-template-columns:repeat(6,1fr)}
#band>div{padding:8px 0 0 16px;border-left:1px solid var(--Trait);min-width:0}
#band>div:first-child{border-left:0}
#band .k{font-size:12px;color:var(--Encre2);white-space:nowrap}
#band .v{font-size:18px;font-weight:600;line-height:24px;white-space:nowrap}
#band .v small{font-size:12px;font-weight:400;color:var(--Encre2);margin-left:6px}
/* tableau des sites */
#sites{left:16px;top:132px;width:472px;height:564px}
.g{display:grid;grid-template-columns:158px 84px 112px 118px;align-items:center}
.g>div{padding:0 8px;min-width:0}
.th{height:40px;border-bottom:1px solid var(--Trait);font-size:12px;color:var(--Encre2);line-height:14px}
.th>div:first-child{padding-left:14px}
#sbody{position:absolute;left:0;right:0;top:40px;bottom:48px;overflow-y:auto}
#sbody::-webkit-scrollbar{width:8px}#sbody::-webkit-scrollbar-thumb{background:var(--TraitFort)}
.hr{height:44px;border-bottom:1px solid var(--Trait);width:100%;position:relative}
.hr:hover{background:var(--Voile)}
.hr.on{background:var(--Sel);box-shadow:inset 3px 0 var(--AT)}
.hr>div:first-child{padding-left:28px}
.hr.ev{height:36px}
.hr.ev>div:first-child{padding-left:28px}
.hr.ot{background:var(--Inactif)}
.hr.ot>div:first-child{padding-left:14px}
.hr.ot .chev{position:absolute;left:442px;top:14px;transition:transform .15s}
.hr.ot[aria-expanded="true"] .chev{transform:rotate(180deg)}
.hr.tt{position:absolute;left:0;right:0;bottom:0;height:48px;border-top:1px solid var(--TraitFort);border-bottom:0}
.hr.tt>div:first-child{padding-left:14px}
.gh{height:28px;display:flex;align-items:center;gap:8px;padding-left:14px;font-size:12px;color:var(--Encre2);background:var(--Inactif);border-bottom:1px solid var(--Trait)}
.gh b{color:var(--Encre);font-weight:600;font-size:12.5px}
.l1{font-size:13.5px;line-height:18px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.l2{font-size:11.5px;line-height:15px;color:var(--Encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tt .l1,.ot .l1{font-weight:600}
.nb{font-size:15px;font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.nb.z0{font-weight:400;color:var(--Encre2)}
.meter{display:inline-block;width:34px;height:4px;background:var(--Piste);position:relative;vertical-align:middle;margin-right:7px}
.meter i{position:absolute;left:0;top:0;height:4px;background:var(--AT)}
.snote{padding:10px 14px;font-size:12px;line-height:17px;color:var(--Encre2);display:flex;gap:8px;align-items:flex-start}
/* panneau de droite */
#droite{left:504px;top:132px;width:790px;height:564px;overflow:hidden}
.dh{position:absolute;left:0;top:0;right:0;height:62px;padding:11px 16px 0 18px}
.dh .meta{font-size:12.5px;color:var(--Encre2);margin-top:1px}
.xbtn{position:absolute;right:10px;top:10px;width:36px;height:36px;display:flex;align-items:center;justify-content:center;border:1px solid transparent}
.xbtn:hover{border-color:var(--TraitFort)}
.zone{position:absolute;left:18px;right:18px}
.zt{display:flex;align-items:baseline;gap:10px;margin-bottom:8px}
.zt span{font-size:12.5px;color:var(--Encre2)}
.tag{display:inline-block;font-size:10.5px;padding:0 5px;line-height:16px;border:1px solid var(--Chaud);color:var(--Chaud);font-weight:600;vertical-align:1px;white-space:nowrap}
.tag.n{border-color:var(--TraitFort);color:var(--Encre2);font-weight:400}
/* clair : Chaud sur blanc = 4,42:1, sous 4,5:1 pour du texte ; le texte de l'étiquette passe en Alerte (5,43:1), la bordure reste Chaud */
body.clair .tag:not(.n){color:var(--Alerte)}
/* remplissage : liste de jauges */
.rgrid{display:grid;grid-template-columns:1fr 1fr;column-gap:28px}
.ri{display:grid;grid-template-columns:132px 1fr 64px;align-items:center;height:30px;border-bottom:1px solid var(--Trait);column-gap:10px}
.ri .t{font-size:13px;white-space:nowrap}
.bar{height:6px;background:var(--Piste);position:relative}
.bar i{position:absolute;left:0;top:0;height:6px;background:var(--AT)}
.ri .p{font-size:13px;font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
/* lignes cliquables (risques, changements) */
.rg{display:grid;grid-template-columns:32px 1fr 92px 20px;align-items:center;height:40px;width:100%;border-bottom:1px solid var(--Trait)}
.rg:hover{background:var(--Voile)}
.rg.st{cursor:default}.rg.st:hover{background:none}
.rg .t{font-size:13.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rg .d{font-size:12px;color:var(--Encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rg .c{font-size:18px;font-weight:600;text-align:right}
.rg .c small{font-size:11.5px;font-weight:400;color:var(--Encre2);margin-left:4px}
.note{font-size:12px;color:var(--Encre2);line-height:17px}
/* détail d'un site */
.sum4{position:absolute;left:0;right:0;top:62px;height:58px;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--Trait);border-bottom:1px solid var(--Trait)}
.sum4>div{padding:7px 0 0 18px;border-left:1px solid var(--Trait);min-width:0}
.sum4>div:first-child{border-left:0}
.sum4 .k{font-size:12px;color:var(--Encre2)}
.sum4 .v{font-size:17px;font-weight:600;line-height:22px;white-space:nowrap}
.sum4 .v small{font-size:12px;font-weight:400;color:var(--Encre2);margin-left:6px}
.tabs2{position:absolute;left:18px;right:18px;top:126px;height:34px;display:flex;border-bottom:1px solid var(--Trait)}
.tabs2 button{padding:0 12px;font-size:13.5px;color:var(--Encre2);border-bottom:2px solid transparent;display:flex;align-items:center;gap:7px}
.tabs2 button:hover{color:var(--Encre)}
.tabs2 button.on{color:var(--Encre);font-weight:600;border-bottom-color:var(--AT)}
.tabs2 button i{font-style:normal;font-size:12px;font-weight:400;color:var(--Encre2)}
.cz{position:absolute;left:0;right:0;top:160px;bottom:0}
.bh,.br{display:grid;align-items:center;column-gap:10px;padding:0 10px 0 18px}
.bh{height:30px;font-size:11.5px;color:var(--Encre2);border-bottom:1px solid var(--Trait);line-height:13px}
.blst{position:absolute;left:0;right:0;top:30px;bottom:32px;overflow-y:auto}
.blst::-webkit-scrollbar{width:8px}.blst::-webkit-scrollbar-thumb{background:var(--TraitFort)}
.br{height:30px;width:100%;border-bottom:1px solid var(--Trait);font-size:13px}
.br:hover{background:var(--Voile)}
.br .bc{font-weight:600}
.br .z0{color:var(--Vide)}
.cote{display:flex;align-items:center;gap:8px;min-width:0}
.cote .s{font-variant-numeric:tabular-nums;white-space:nowrap;font-size:12.5px}
.bfoot{position:absolute;left:18px;right:18px;bottom:0;height:32px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:flex;align-items:center;font-size:12px;color:var(--Encre2);border-top:1px solid var(--Trait)}
.chip{position:absolute;left:18px;right:18px;top:6px;height:34px;display:flex;align-items:center;gap:10px;font-size:12.5px;padding:0 6px 0 10px;background:var(--Sel);border-left:3px solid var(--AT)}
.chip .lien{margin-left:auto}
.lien{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 8px;font-size:12.5px;color:var(--Encre);border:1px solid var(--TraitFort)}
.lien:hover{background:var(--Voile)}
.sv{display:grid;grid-template-columns:200px 1fr 92px;align-items:center;column-gap:12px;height:34px;border-bottom:1px solid var(--Trait)}
.sv .n{font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sv .m{text-align:right;font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}
.rb{display:grid;grid-template-columns:170px 1fr 70px;column-gap:14px;align-items:center;padding:7px 0;border-bottom:1px solid var(--Trait)}
.rb .t{font-size:13.5px;font-weight:600}
.rb .f{grid-column:1/4;font-size:11.5px;color:var(--Encre2);line-height:15px;margin-top:3px}
.rb .f b{color:var(--Encre);font-weight:600;font-variant-numeric:tabular-nums}
.rb .p{text-align:right;font-weight:600;font-variant-numeric:tabular-nums}
.dl{display:grid;grid-template-columns:172px 1fr;column-gap:14px;row-gap:7px;font-size:12.5px;line-height:17px}
.dl .k{color:var(--Encre2)}
.empty{display:flex;gap:14px;align-items:flex-start;font-size:13px;line-height:19px}
.empty .acts{display:flex;gap:10px;margin-top:14px}
.empty .acts .btn{position:static}
/* méthode */
#pmeth{position:absolute;left:640px;top:54px;width:654px;z-index:20;display:none;box-shadow:0 10px 28px var(--Ombre);background:var(--Couche)}
.pxh{height:46px;display:flex;align-items:center;padding:0 16px;border-bottom:1px solid var(--Trait)}
.pxb{padding:12px 16px 14px}
.pxb .dl{grid-template-columns:150px 1fr}
/* chargement */
.ld{height:3px;background:var(--Trait);position:relative;overflow:hidden}
.ld i{position:absolute;left:0;top:0;height:3px;width:38%;background:var(--AT)}
/* écran du choix du pôle (point d'entrée) */
.pl{display:grid;grid-template-columns:64px 1fr 200px 24px;align-items:center;height:64px;border-top:1px solid var(--Trait);width:922px}
.pl:last-child{border-bottom:1px solid var(--Trait)}
.pl:hover{background:var(--Voile)}
.pl .n{font-size:15px;font-weight:600}
.pl .c{font-size:12px;color:var(--Encre2)}
#aside{position:absolute;left:986px;top:0;width:324px;height:712px;background:var(--Surface);border-left:1px solid var(--Trait)}
.tdb{position:absolute;left:20px;top:592px;width:284px;height:92px;border:1px solid var(--AT);background:var(--Sel);display:grid;grid-template-columns:40px 1fr 20px;align-items:center;padding:0 12px 0 14px;column-gap:4px}
.tdb:hover{background:var(--Voile)}
.tdb b{font-size:14px;color:var(--Encre)}
.tdb span{font-size:12px;color:var(--Encre2);line-height:16px}
#toast{position:absolute;left:520px;bottom:18px;max-width:760px;background:var(--Encre);color:var(--Fond);padding:8px 14px;font-size:13px;display:none;z-index:40}
</style></head>
<body>
<header id="hd"></header><aside id="rail" aria-label="Modules"></aside>
<main id="ct">
 <div id="tdb">
  <div class="z" style="left:16px;top:6px"><h1 id="titre">Tableau de bord des locaux</h1><p class="sous" id="sous"></p></div>
  <button class="btn" id="bmeth" style="left:1008px;top:12px;width:132px" aria-haspopup="dialog"></button>
  <button class="btn" id="brec" style="left:1148px;top:12px;width:146px"></button>
  <section class="pan" id="band" aria-label="Le groupe en bref"></section>
  <section class="pan" id="sites" aria-label="Locaux par site"></section>
  <section class="pan" id="droite" aria-live="polite"></section>
  <div class="pan" id="pmeth" role="dialog" aria-label="Méthode de calcul"></div>
 </div>
 <div id="pole" style="display:none"></div>
</main>
<div id="toast" role="status"></div>
<script>
'use strict';
const D=__DATA__;
const SERV=__SERV__;
const PICT=__PICT__;
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sp=t=>t.replace(/[  ]/g,' ');
const n0=v=>sp(new Intl.NumberFormat('fr-BE',{maximumFractionDigits:0}).format(v));
const n1=v=>sp(v.toLocaleString('fr-BE',{minimumFractionDigits:1,maximumFractionDigits:1}));
const pc=(a,b)=>{if(!b)return '–';const t=a/b*100;return t>0&&t<0.05?'< 0,1 %':n1(t)+' %';};
const m2=v=>n0(v)+' m²';
const sum=(a,f)=>a.reduce((s,x)=>s+f(x),0);
const pl=(n,u,us)=>n>1?us:u;
/* « à Jolimont », « aux Buissonnets », « au … » */
const aNom=t=>t.startsWith('Les ')?'aux '+t.slice(4):t.startsWith('Le ')?'au '+t.slice(3):'à '+t;
const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
/* --------------------------------------------------------------------------- référentiels de la maquette (noms lus dans le dépôt, jamais devinés) */
const NOMS={CHJ:['Jolimont','La Louvière'],CHN:['Nivelles','Nivelles'],CHL:['Lobbes','Lobbes'],CHW:['Warquignies','Boussu'],KEN:['Kennedy','Mons'],
 CHT:['Tubize','Tubize'],CHM:['CHM','hors Liste des sites'],BUI:['Les Buissonnets',''],CAN:['Les Petites Canailles',''],REG:['Régie','Mons'],PER:['Péronnes','La Louvière']};
const POLES={PO1:'Pôle hospitalier',PO2:'Pôle Seniors',PO3:'Pôle Enfance',PO4:'Pôle Assuétudes',PO5:'Pôle Intendance',PO6:'Pôle Dispensaire',PO7:'Pôle Prélèvements - Laboratoire',HEL:'Réseau hospitalier (HELORA)'};
const SITES_ACTIFS={PO1:8,PO2:11,PO3:6,PO4:3,PO5:3,PO6:16,PO7:55,HEL:1};
const nom=c=>(NOMS[c]||[c])[0];
/* blocs absents de « Helora - Business Units » : pas de case dans la coupe */
const HORS_COUPE={CHJ:['PKG'],CHM:'*'};
const horsCoupe=(s,b)=>HORS_COUPE[s]==='*'||(HORS_COUPE[s]||[]).includes(b);
/* influences externes : 34 lignes, 2 locaux (CHJ/A/N00/001 et 002), relevé T12 */
const INFL={CHJ:2};
/* --------------------------------------------------------------------------- remplissage : définition provisoire de B (tour 1), à remplacer par celle de l'équipe A */
const RUB=[['Identité',[['Nom local','Nom du local'],['Service','Service'],['Nom du Département','Département']]],
 ['Usage',[['Type de local','Type de local'],['Type de sol','Type de sol']]],
 ['Dimensions',[['Surface','Surface'],['Périmètre','Périmètre'],['Hauteur sous plafond','Hauteur sous plafond'],['Nombre de personnes','Personnes'],['NbLit','Lits'],['NbFaut','Fauteuils']]],
 ['Technique',[['Climatisé?','Climatisé']]],
 ['Sécurité',[['Degré de protection incendie','Protection incendie'],['Degré de protection électrique','Protection électrique'],['Amiante','Amiante'],['Produit dangereux?','Produits dangereux'],['RX?','RX'],['Contrôlé?','Contrôlé'],['Surveillé?','Surveillé']]],
 ['Influences externes',[['__infl','Au moins une influence saisie']]]];
const NCHAMPS=sum(RUB,r=>r[1].length);
const R=D.remplissage_locaux_existants_par_site;
const val=(c,k)=>k==='__infl'?(INFL[c]||0):R[c].champs_renseignes[k];
function rempl(codes){const N=sum(codes,c=>R[c].locaux_existants);
 const rub=RUB.map(([t,f])=>{const ch=f.map(([k,l])=>[l,sum(codes,c=>val(c,k))]);return{t,ch,a:sum(ch,x=>x[1]),N:N*f.length};});
 return{N,rub,a:sum(rub,r=>r.a),D:N*NCHAMPS};}
/* --------------------------------------------------------------------------- agrégats par site, calculés depuis le relevé */
const SL=D.sites_toutes_lignes,BL=D.blocs_locaux_existants;
const SITE={};
for(const s of SL){const b=BL.filter(x=>x.site===s.site),r=R[s.site];
 SITE[s.site]={code:s.site,pole:s.pole,lignes:s.lignes,ex:s.existe_oui,blocs:b,m2:sum(b,x=>x.m2),surf:r?r.champs_renseignes.Surface:0,
  rf:sum(b,x=>x.avec_protection_incendie),am:r?r.amiante_oui:0,pd:r?r.produit_dangereux_oui:0,rx:r?r.rx_oui:0,rem:r?rempl([s.site]):null};}
const EXIST=SL.filter(s=>s.existe_oui>0).map(s=>s.site).sort((a,b)=>SITE[b].ex-SITE[a].ex);
const VIDES=SL.filter(s=>s.existe_oui===0).map(s=>s.site);
const GR=rempl(EXIST);
const G={ex:sum(EXIST,c=>SITE[c].ex),m2:sum(EXIST,c=>SITE[c].m2),surf:sum(EXIST,c=>SITE[c].surf),rf:sum(EXIST,c=>SITE[c].rf),
 am:sum(EXIST,c=>SITE[c].am),pd:sum(EXIST,c=>SITE[c].pd),rx:sum(EXIST,c=>SITE[c].rx),lignesVides:sum(VIDES,c=>SITE[c].lignes)};
const blocsDe=(s,f)=>BL.filter(x=>x.site===s&&x[f]>0).map(x=>x.bloc+' '+x[f]).join(', ');
/* changements : journal MIHA (0 ligne le 9/12) et circuit Heloise de V2 */
const CH=D.changements;
const nbOf=t=>+String(t).match(/\d+/)[0];
const HEL={dem:nbOf(CH['Heloise - Room Change Request']),det:nbOf(CH['Heloise - Room Change Request Details']),miha:nbOf(CH['MIHA - Journal des locaux'])};
/* icônes : grille 24, trait 1,5 (tools/design.py) */
const ICO={recherche:'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5',soleil:'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
 theme:'M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z',menu:'M4 7h16M4 12h16M4 17h16',fermer:'M6 6l12 12M18 6 6 18',suiv:'M9 6l6 6-6 6',bas:'M6 9l6 6 6-6',
 info:'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8v.5',actualiser:'M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5',alerte:'M12 4 3 20h18zM12 10v4M12 17v.5',
 incendie:'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z',journal:'M6 3h12v18H6zM9 8h6M9 12h6M9 16h3',demande:'M7 7h13l-3-3M17 17H4l3 3',
 pilotage:'M4 20h16M7 16v-5M12 16V8M17 16V6',coupe:'M3 20h18M5 20V9h6v11M13 20V4h6v16M5 13h6M5 16.5h6M13 8h6M13 12h6M13 16h6',locaux:'M4 4h16v16H4zM12 4v7M12 15v5M12 11a4 4 0 0 1 4 4M12 15h4'};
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
/* la cote de surface : la mesure est dessinée comme une cote de plan (deux attaches et un trait), longueur = m² */
function cote(v,max,w){if(!v)return '<span class="vide" style="font-size:12px">aucune surface</span>';
 const L=Math.max(3,Math.round(v/max*w));const c=css('--AT');
 return '<span class="cote"><svg width="'+(L+2)+'" height="12" viewBox="0 0 '+(L+2)+' 12" aria-hidden="true"><path d="M1 6H'+(L+1)+'" stroke="'+c+'" stroke-width="2"/><path d="M1 2v8M'+(L+1)+' 2v8" stroke="'+c+'" stroke-width="1.5"/></svg><span class="s">'+m2(v)+'</span></span>';}
/* --------------------------------------------------------------------------- état */
const Q=new URLSearchParams(location.search);
const S={site:Q.get('site')||'',onglet:Q.get('onglet')||'blocs',risque:Q.get('risque')||'',autres:Q.has('autres'),methode:Q.has('methode'),
 etat:Q.get('etat')||'',erreur:Q.get('erreur')||'',ecran:Q.get('ecran')||''};
if(S.site&&VIDES.includes(S.site))S.autres=true;
if(Q.has('clair'))document.body.classList.add('clair');
const RISQUES={amiante:['Amiante = Oui','am','alerte'],pd:['Produits dangereux = Oui','pd','alerte'],rx:['RX = Oui','rx','alerte'],rf:['Locaux RF, quel que soit le degré','rf','incendie']};
/* champ du relevé par bloc : seuls l'amiante et la protection incendie y sont ventilés */
const BF={amiante:'amiante_oui',rf:'avec_protection_incendie'};
function fil(){if(S.ecran==='pole')return ['Locaux'];const f=['Locaux','Tableau de bord'];if(S.site)f.push(nom(S.site));return f;}
function chrome(){const clair=document.body.classList.contains('clair'),f=fil();
 $('hd').innerHTML='<div class="marque"><svg width="30" height="24" viewBox="0 0 34 28" aria-hidden="true"><path d="M2 14h22M13 3v22M30 3v22" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/></svg>MIHA</div><div class="msep"></div>'+
  '<div class="metier">'+emb(EMB[0],'#FFFFFF','#E39A4B',28)+'</div><nav id="fil" aria-label="Fil d\'Ariane">'+f.map((t,i)=>(i?COTE:'')+(i===f.length-1?'<b aria-current="page">'+esc(t)+'</b>':'<span>'+esc(t)+'</span>')).join('')+'</nav>'+
  '<div id="aller" role="search">'+ic('recherche','#4A6166')+'Aller à : A +1, CHN reva, CHJ/A/N00/013</div>'+
  '<button id="theme">'+ic(clair?'theme':'soleil','#FFFFFF')+(clair?'Thème sombre':'Thème clair')+'</button>';
 $('theme').onclick=()=>{document.body.classList.toggle('clair');tout();};
 const tr=css('--Encre2'),ch=css('--Chaud'),on=css('--AT'),dash=S.ecran!=='pole';
 /* rail : Locaux est le métier actuel ; son tableau de bord est la sous-entrée juste dessous (40 px) */
 let h='<button class="it" style="top:8px" aria-label="Ouvrir le menu">'+ic('menu',tr,22)+'</button><div class="rs" style="top:60px"></div>';
 let y=64;
 EMB.forEach((e,i)=>{const act=e[0]==='locaux';h+='<button class="it'+(act&&!dash?' on':'')+'" style="top:'+y+'px" aria-label="'+e[1]+(act?', métier actuel':'')+'" title="'+e[1]+'" data-rail="'+e[0]+'">'+emb(e,act?on:tr,ch,22)+'</button>';y+=48;
  if(act){h+='<button class="it sub'+(dash?' on':'')+'" style="top:'+y+'px" aria-label="Tableau de bord des locaux"'+(dash?' aria-current="page"':'')+' title="Tableau de bord des locaux" data-rail="tdb">'+ic('pilotage',dash?on:tr,18)+'</button>';y+=40;}});
 h+='<div class="rs" style="top:'+(y+2)+'px"></div>';y+=4;
 BAS.forEach((e,i)=>{h+='<button class="it" style="top:'+(y+i*48)+'px" aria-label="'+e[1]+'" title="'+e[1]+'">'+emb([0,0,e[2]],tr,ch,22)+'</button>';});
 $('rail').innerHTML=h;
 $('rail').onclick=e=>{const b=e.target.closest('[data-rail]');if(!b)return;if(b.dataset.rail==='tdb')nav({ecran:'',site:'',risque:''});else if(b.dataset.rail==='locaux')nav({ecran:'pole'});else toast('Ouvre le métier « '+b.title+' »');};}
function toast(t){const e=$('toast');e.textContent=t;e.style.display='block';clearTimeout(toast.h);toast.h=setTimeout(()=>e.style.display='none',3200);}
function nav(o){const ae=document.activeElement,k=ae&&ae.closest?ae.closest('[data-s],[data-o],[data-r],[data-k]'):null;
 const sel=k?['s','o','r','k'].map(x=>k.dataset[x]!=null?'[data-'+x+'="'+k.dataset[x]+'"]':'').join(''):'';
 Object.assign(S,o);tout();const c=sel?document.querySelector(sel):null;if(c)c.focus();}
/* --------------------------------------------------------------------------- en-tête du module et bandeau */
const charge=()=>S.etat==='chargement';
function tete(){
 $('sous').textContent=charge()?'Lecture de HEL-ISE, du journal MIHA et des demandes Heloise…':'Tout le groupe · locaux existants de HEL-ISE · calculé au chargement le 09/12/2026 à 20:40';
 $('bmeth').innerHTML=ic('info',css('--Encre'))+'Méthode';$('bmeth').setAttribute('aria-expanded',S.methode);
 $('bmeth').onclick=()=>nav({methode:!S.methode});
 $('brec').innerHTML=ic('actualiser',css('--Encre'))+'Recalculer';
 $('brec').onclick=()=>{nav({etat:'chargement',methode:false});setTimeout(()=>nav({etat:''}),1600);};
 const c=(k,v,s,lab)=>'<div aria-label="'+esc(lab)+'"><div class="k">'+k+'</div><div class="v">'+(charge()?'<span class="mut" style="font-weight:400">…</span>':v+(s?'<small>'+s+'</small>':''))+'</div></div>';
 $('band').innerHTML=
  c('Locaux existants',n0(G.ex),'sur '+n0(D.global.lignes)+' lignes',G.ex+' locaux existants sur '+D.global.lignes+' lignes de HEL-ISE')+
  c('Surface renseignée',m2(G.m2),n0(G.surf)+'/'+n0(G.ex),'Surface renseignée : '+G.m2+' mètres carrés, sur '+G.surf+' locaux')+
  c('Remplissage des fiches',pc(GR.a,GR.D),'provisoire','Remplissage des fiches, définition provisoire : '+pc(GR.a,GR.D))+
  c('Réponses Oui à risque',n0(G.am+G.pd+G.rx),'amiante, produits, RX','Amiante, produits dangereux, RX : '+(G.am+G.pd+G.rx)+' réponses Oui')+
  c('Locaux RF',n0(G.rf),'tout degré','Locaux avec un degré de protection incendie : '+G.rf)+
  c('Changements',n0(HEL.miha)+'<small style="margin-left:4px">MIHA</small> · '+n0(HEL.dem),'Heloise V2','Changements : '+HEL.miha+' ligne au journal MIHA, '+HEL.dem+' demandes Heloise V2');
 methode();
}
function methode(){const e=$('pmeth');if(!S.methode){e.style.display='none';return;}e.style.display='block';
 const g=D.global;
 e.innerHTML='<div class="pxh"><h3>Méthode de calcul</h3><button class="xbtn" id="bxm" style="top:5px;right:6px" aria-label="Fermer la méthode">'+ic('fermer',css('--Encre2'),16)+'</button></div><div class="pxb"><div class="dl">'+
  '<div class="k">Périmètre</div><div>Locaux « Existe ? = Oui » de HEL-ISE : '+n0(g.existe_oui)+' sur '+n0(g.lignes)+' lignes ('+n0(g.existe_non)+' « Non », '+g.existe_vide+' vide). Les lignes « Non » sont des lignes préparées : jamais additionnées.</div>'+
  '<div class="k">Surface</div><div>Somme de « Surface » des locaux existants ; n/N = locaux qui ont une surface. Pas de surface par département : « Nom du Département » est vide partout.</div>'+
  '<div class="k">Remplissage <span class="tag">provisoire</span></div><div>'+NCHAMPS+' champs de la fiche comptés, à poids égal : '+RUB.map(r=>r[0]+' '+r[1].length).join(', ')+'. Non comptés : BU (toujours rempli), Code (vide partout), Titre HAP (propre à Kennedy), Projet (lien), Extraction et Pulsion (cases à cocher : « non » et « non renseigné » se confondent). Groupes d\'extraction et de pulsion : montrés à part, pour les seuls locaux où la case est cochée.</div>'+
  '<div class="k">Risques</div><div>Amiante, Produits dangereux, RX : réponse « Oui ». Locaux RF : tout degré de protection incendie renseigné (30, 60, 90 ou 120). Un local peut cumuler : les nombres ne s\'additionnent pas en locaux.</div>'+
  '<div class="k">Changements</div><div>Journal MIHA et demandes Heloise de V2, sans délai : tout ce qui est enregistré, recalculé à chaque chargement. Le n° du local (SITE/BLOC/ÉTAGE/N°) situe chaque ligne.</div>'+
  '</div></div>';
 $('bxm').onclick=()=>nav({methode:false});}
/* --------------------------------------------------------------------------- tableau des sites (4 colonnes, comme le pilotage par hôpital) */
function ligneSite(c){const s=SITE[c],n=NOMS[c]||[c,''],sel=S.site===c;
 const sous=n[0]===c?n[1]:c+(n[1]?' · '+n[1]:'');
 if(charge())return '<div class="hr g" aria-busy="true"><div><div class="l1">'+esc(n[0])+'</div><div class="l2">'+esc(sous)+'</div></div><div class="nb z0">…</div><div class="num mut">…</div><div class="num mut">…</div></div>';
 const r=s.rem,taux=r.a/r.D;
 return '<button class="hr g'+(sel?' on':'')+'" data-s="'+c+'" aria-pressed="'+sel+'" aria-label="'+esc(n[0])+', '+s.ex+' locaux existants, '+(s.m2?s.m2+' mètres carrés':'aucune surface')+', remplissage '+pc(r.a,r.D)+'">'+
  '<div><div class="l1">'+esc(n[0])+'</div><div class="l2">'+esc(sous)+'</div></div>'+
  '<div><div class="nb">'+n0(s.ex)+'</div><div class="l2 num">sur '+n0(s.lignes)+'</div></div>'+
  '<div>'+(s.m2?'<div class="l1 num">'+m2(s.m2)+'</div>':'<div class="l1 num vide" style="font-size:12.5px">aucune surface</div>')+'<div class="l2 num">'+n0(s.surf)+'/'+n0(s.ex)+'</div></div>'+
  '<div><div class="l1 num"><span class="meter"><i style="width:'+(taux*34).toFixed(1)+'px"></i></span>'+pc(r.a,r.D)+'</div></div></button>';}
function ligneVide(c){const s=SITE[c],n=NOMS[c],sel=S.site===c;
 return '<button class="hr ev g'+(sel?' on':'')+'" data-s="'+c+'" aria-pressed="'+sel+'" aria-label="'+esc(n?n[0]+' ('+c+')':c)+', aucun local existant, '+s.lignes+' lignes préparées">'+
  '<div><div class="l1" style="font-size:13px">'+esc(n?n[0]:c)+'</div>'+(n?'<div class="l2">'+c+'</div>':'')+'</div><div class="nb z0" style="font-size:13.5px">0</div><div class="l2 num" style="grid-column:3/5">'+n0(s.lignes)+' lignes « Non »</div></button>';}
function sites(){
 let h='<div class="g th" role="row"><div>Site</div><div class="num">Locaux<br>existants</div><div class="num">Surface<br>renseignée n/N</div><div class="num">Remplissage<br>des fiches</div></div><div id="sbody">';
 h+='<div class="gh" role="presentation"><b>'+POLES.PO1+'</b>PO1 · '+EXIST.length+' sites avec des locaux existants</div>';
 for(const c of EXIST)h+=ligneSite(c);
 const pv=[...new Set(VIDES.map(c=>SITE[c].pole))].sort();
 h+='<button class="hr ot g" id="bautres" data-k="autres" aria-expanded="'+S.autres+'" aria-controls="lvides"><div style="grid-column:1/4"><div class="l1">'+VIDES.length+' sites sans local existant</div><div class="l2">pôles 2 à 5 · '+n0(G.lignesVides)+' lignes « Existe ? = Non »</div></div><div></div>'+
  '<span class="chev">'+ic('bas',css('--Encre2'),16)+'</span></button><div id="lvides"'+(S.autres?'':' hidden')+'>';
 for(const p of pv){const l=VIDES.filter(c=>SITE[c].pole===p).sort((a,b)=>SITE[b].lignes-SITE[a].lignes);
  h+='<div class="gh" role="presentation"><b>'+POLES[p]+'</b>'+p+' · '+l.length+' sites</div>'+l.map(ligneVide).join('');}
 h+='</div>';
 if(!S.autres)h+='<div class="snote">'+ic('info',css('--Encre2'),16)+'<span>« Nom du Département » est vide sur les '+n0(G.ex)+' locaux existants : la surface se lit par site, par bloc et par service, pas encore par département.</span></div>';
 h+='</div>';
 const tot=!S.site;
 h+=charge()?'<div class="hr tt g"><div><div class="l1" style="font-weight:600">Total HELORA</div><div class="l2">'+SL.length+' sites dans HEL-ISE</div></div><div class="nb z0">…</div><div class="num mut">…</div><div class="num mut">…</div></div>':
  '<button class="hr tt g'+(tot?' on':'')+'" data-k="total" aria-pressed="'+tot+'" aria-label="Total HELORA, '+G.ex+' locaux existants, afficher tout le groupe">'+
  '<div><div class="l1">Total HELORA</div><div class="l2">'+SL.length+' sites dans HEL-ISE</div></div><div><div class="nb">'+n0(G.ex)+'</div><div class="l2 num">sur '+n0(D.global.lignes)+'</div></div>'+
  '<div><div class="l1 num" style="font-weight:600">'+m2(G.m2)+'</div><div class="l2 num">'+n0(G.surf)+'/'+n0(G.ex)+'</div></div>'+
  '<div><div class="l1 num" style="font-weight:600"><span class="meter"><i style="width:'+(GR.a/GR.D*34).toFixed(1)+'px"></i></span>'+pc(GR.a,GR.D)+'</div></div></button>';
 $('sites').innerHTML=h;
 const sb=$('sbody'),cur=sb.querySelector('.hr.on');if(cur&&S.autres)cur.scrollIntoView({block:'nearest'});
 $('sites').onclick=e=>{if(charge())return;const t=e.target.closest('.hr');if(!t)return;
  if(t.dataset.k==='autres'){nav({autres:!S.autres});return;}
  if(t.dataset.k==='total'){nav({site:'',risque:''});return;}
  if(t.dataset.s)nav({site:S.site===t.dataset.s?'':t.dataset.s,risque:'',onglet:S.site===t.dataset.s?S.onglet:'blocs'});};}
/* --------------------------------------------------------------------------- panneau de droite : groupe */
function groupe(){
 if(charge()){$('droite').innerHTML='<div class="dh"><h2>Groupe HELORA</h2><div class="meta">calcul au chargement</div></div><div class="zone" style="top:84px"><div class="ld"><i></i></div>'+
  '<p class="note" style="margin-top:12px">Les chiffres s\'affichent quand toutes les lignes de HEL-ISE sont lues. Aucun total partiel n\'est montré pendant la lecture.</p></div>';return;}
 const autres=SL.length-EXIST.length;
 let h='<div class="dh"><h2>Groupe HELORA</h2><div class="meta">'+n0(G.ex)+' locaux existants dans '+EXIST.length+' sites, tous du '+POLES.PO1+' · cliquez sur un site pour voir ses blocs</div></div>';
 h+='<div class="zone" style="top:70px"><div class="zt"><h3>Remplissage des fiches</h3><span>'+NCHAMPS+' champs à poids égal, locaux existants</span><span class="tag">définition provisoire</span></div><div class="rgrid">'+
  GR.rub.map(r=>'<div class="ri" title="'+esc(r.ch.map(x=>x[0]+' '+x[1]).join(' · '))+'"><span class="t">'+r.t+'</span><span class="bar"><i style="width:'+(r.a/r.N*100).toFixed(2)+'%"></i></span><span class="p">'+pc(r.a,r.N)+'</span></div>').join('')+'</div></div>';
 h+='<div class="zone" style="top:204px"><div class="zt"><h3>Locaux à risque</h3><span>réponses de la fiche ; un local peut cumuler</span></div>'+
  Object.entries(RISQUES).map(([k,[t,f,i]])=>{const n=G[f],bf=BF[k];
   const loc=EXIST.filter(c=>SITE[c][f]>0).map(c=>nom(c)+(bf?' : blocs '+blocsDe(c,bf):'')).join(' ; ');
   return '<button class="rg" data-r="'+k+'" aria-label="'+t+' : '+n+' locaux, '+esc(loc)+'"><span>'+ic(i,css(k==='rf'?'--AT':'--Alerte'),18)+'</span><div><div class="t">'+t+'</div><div class="d">'+esc(loc||'aucun')+(k==='rf'?' · degrés 30, 60, 90, 120':'')+'</div></div><div class="c">'+n0(n)+'<small>'+pl(n,'local','locaux')+'</small></div>'+ic('suiv',css('--Encre2'),16)+'</button>';}).join('')+
  '<p class="note" style="margin-top:6px">Ces quatre champs ne sont renseignés qu\'à Jolimont. Ailleurs, aucun « Oui » veut dire « non renseigné », pas « sans risque ».</p></div>';
 const hl=S.erreur==='heloise';
 h+='<div class="zone" style="top:428px"><div class="zt"><h3>Changements</h3><span>tout ce qui est enregistré, recalculé à chaque chargement, par site et bloc</span></div>'+
  '<div class="rg st"><span>'+ic('journal',css('--Encre2'),18)+'</span><div><div class="t">Journal MIHA</div><div class="d">modifications faites dans MIHA · aucune ligne pour l\'instant, dans aucun site</div></div><div class="c">'+HEL.miha+'<small>ligne</small></div><span></span></div>'+
  (hl?'<div class="rg st" role="alert"><span>'+ic('alerte',css('--Danger'),18)+'</span><div><div class="t">Demandes Heloise (V2) non lues</div><div class="d">la liste ne répond pas ; le reste du tableau est à jour</div></div><button class="lien" id="bretry" style="justify-self:end">'+ic('actualiser',css('--Encre'),14)+'Réessayer</button><span></span></div>':
  '<div class="rg st" style="border-bottom:0"><span>'+ic('demande',css('--Encre2'),18)+'</span><div><div class="t">Demandes Heloise (V2)</div><div class="d">avril 2024 à décembre 2026 · site CHJ ou vide · '+HEL.det+' locaux détaillés (demandes 0002 à 0005, 0011, 0020)</div></div><div class="c">'+HEL.dem+'<small>demandes</small></div><span></span></div>')+'</div>';
 $('droite').innerHTML=h;
 $('droite').onclick=e=>{const r=e.target.closest('[data-r]');if(r)nav({site:'CHJ',risque:r.dataset.r,onglet:'blocs'});if(e.target.closest('#bretry'))nav({erreur:''});};
}
/* --------------------------------------------------------------------------- panneau de droite : un site avec des locaux existants */
function detailSite(){
 const c=S.site,s=SITE[c],n=NOMS[c]||[c,''],r=s.rem,ch=R[c].champs_renseignes;
 const fill=k=>ch[k];
 let h='<div class="dh"><h2>'+esc(n[0])+'</h2><div class="meta">'+c+(n[1]?' · '+esc(n[1]):'')+' · '+POLES[s.pole]+' · '+s.blocs.length+' bloc'+(s.blocs.length>1?'s':'')+' avec des locaux existants</div>'+
  '<button class="xbtn" id="bx" aria-label="Fermer et revenir au groupe" title="Revenir au groupe">'+ic('fermer',css('--Encre2'),18)+'</button></div>';
 const risq=s.am+s.pd+s.rx;
 h+='<div class="sum4">'+
  '<div><div class="k">Locaux existants</div><div class="v">'+n0(s.ex)+'<small>sur '+n0(s.lignes)+' lignes</small></div></div>'+
  '<div><div class="k">Surface renseignée</div><div class="v">'+(s.m2?m2(s.m2):'<span class="vide" style="font-size:15px">aucune</span>')+'<small>'+n0(s.surf)+'/'+n0(s.ex)+'</small></div></div>'+
  '<div><div class="k">Remplissage <span class="tag" style="margin-left:4px">provisoire</span></div><div class="v">'+pc(r.a,r.D)+'<small>'+NCHAMPS+' champs</small></div></div>'+
  '<div><div class="k">À risque</div><div class="v">'+(risq||s.rf?n0(s.rf)+'<small>RF · '+risq+' Oui</small>':'<span class="vide" style="font-size:15px">non renseigné</span>')+'</div></div></div>';
 const sv=SERV[c];
 const T=[['blocs','Blocs',s.blocs.length],['services','Surface par service',sv?sv.n:0],['remplissage','Remplissage',null],['changements','Changements',HEL.miha]];
 h+='<div class="tabs2" role="tablist" aria-label="Détail de '+esc(n[0])+'">'+T.map(([k,t,nb])=>'<button role="tab" data-o="'+k+'" aria-selected="'+(S.onglet===k)+'" class="'+(S.onglet===k?'on':'')+'">'+t+(nb!=null?' <i>'+nb+'</i>':'')+'</button>').join('')+'</div>';
 h+='<div class="cz" role="tabpanel">';
 if(S.onglet==='services')h+=services(c,s,sv);
 else if(S.onglet==='remplissage')h+=remplissage(c,s,r,ch);
 else if(S.onglet==='changements')h+=changements(c,s);
 else h+=blocs(c,s,fill);
 h+='</div>';
 $('droite').innerHTML=h;
 $('bx').onclick=()=>nav({site:'',risque:''});
 document.querySelectorAll('.tabs2 [data-o]').forEach(b=>b.onclick=()=>nav({onglet:b.dataset.o}));
 const bl=$('blst');if(bl)bl.onclick=e=>{const b=e.target.closest('[data-b]');if(!b)return;const k=b.dataset.b;
  if(horsCoupe(c,k))toast(c==='CHM'?'CHM n\'est pas dans « Helora - Business Units » : pas de coupe à ouvrir.':'Le bloc '+k+' n\'est pas dans « Helora - Business Units » : la coupe de '+n[0]+' ne le montre pas.');
  else toast('Ouvre la coupe de '+n[0]+', bloc '+k+' choisi ; ses étages sont à droite (Scr_Coupe).');};
 const rr=$('brisk');if(rr)rr.onclick=()=>nav({risque:''});
}
function blocs(c,s,fill){
 const R2=RISQUES[S.risque];let L=[...s.blocs].sort((a,b)=>a.bloc.localeCompare(b.bloc,'fr'));
 let h='',top=0;
 if(R2){const f=S.risque==='amiante'?'amiante_oui':S.risque==='rf'?'avec_protection_incendie':null;
  const n=s[R2[1]];
  if(f)L=L.filter(b=>b[f]>0);
  h+='<div class="chip" role="status">'+ic(R2[2],css(S.risque==='rf'?'--AT':'--Alerte'),16)+'<span><b>'+R2[0]+'</b> · '+n+' '+pl(n,'local','locaux')+(f?' dans '+L.length+' bloc'+(L.length>1?'s':''):'')+'</span>'+
   '<button class="lien" id="brisk">'+ic('fermer',css('--Encre'),14)+'Retirer le filtre</button></div>';top=46;
  if(!f){return h+'<div class="zone empty" style="top:62px">'+ic('info',css('--Encre2'),22)+'<div><b>1 local '+esc(aNom(nom(c)))+', bloc non situé dans cette maquette.</b><br><span class="mut">Le relevé du 9/12 compte ce « Oui » par site, sans son n° de local. L\'écran réel liste le local (n°, nom, bloc, étage) et ouvre sa fiche.</span> <span class="tag n">maquette</span></div></div>';}}
 const mx=Math.max(...s.blocs.map(b=>b.m2),1);
 /* les colonnes de risque n'apparaissent que si le champ est renseigné sur au moins un local du site */
 const amR=fill('Amiante')>0,rfR=fill('Degré de protection incendie')>0,risk=amR||rfR;
 const cols='grid-template-columns:64px 96px 1fr'+(risk?' 84px 84px':'')+' 26px';
 const z='<span class="z0" aria-hidden="true">–</span>';
 h+='<div style="position:absolute;left:0;right:0;top:'+top+'px;bottom:0"><div class="bh" role="row" style="'+cols+'"><div>Bloc</div><div class="num">Locaux<br>existants</div><div>Surface renseignée · la cote mesure les m²</div>'+
  (risk?'<div class="num" title="Locaux avec un degré de protection incendie">Locaux RF</div><div class="num" title="Locaux avec Amiante = Oui">Amiante<br>Oui</div>':'')+'<div></div></div>';
 h+='<div class="blst" id="blst" role="list" aria-label="Blocs de '+esc(nom(c))+'">';
 for(const b of L){const hc=horsCoupe(c,b.bloc);
  h+='<button class="br" role="listitem" style="'+cols+'" data-b="'+b.bloc+'" aria-label="Bloc '+b.bloc+', '+b.locaux_existants+' locaux existants, '+(b.m2?b.m2+' mètres carrés':'aucune surface')+
   (risk?', '+b.avec_protection_incendie+' locaux RF, '+b.amiante_oui+' amiante oui':'')+(hc?', absent de la coupe':', ouvrir la coupe')+'">'+
   '<div class="bc">'+b.bloc+'</div><div class="num">'+n0(b.locaux_existants)+'</div><div style="display:flex;align-items:center;gap:10px">'+cote(b.m2,mx,250)+(hc?'<span class="tag n" title="Bloc absent de « Helora - Business Units »">hors coupe</span>':'')+'</div>'+
   (risk?'<div class="num">'+(b.avec_protection_incendie?n0(b.avec_protection_incendie):z)+'</div>'+
    '<div class="num" style="display:flex;justify-content:flex-end;align-items:center;gap:5px">'+(b.amiante_oui?ic('alerte',css('--Alerte'),14)+'<b>'+b.amiante_oui+'</b>':z)+'</div>':'')+
   '<div title="'+(hc?'Absent de la coupe':'Ouvrir la coupe')+'">'+(hc?'':ic('suiv',css('--Encre2'),16))+'</div></button>';}
 h+='</div><div class="bfoot">'+(risk?'Tiret : aucun « Oui » parmi les fiches renseignées (amiante : '+n0(fill('Amiante'))+', protection incendie : '+n0(fill('Degré de protection incendie'))+'). ':
  'Amiante et protection incendie : renseignés sur aucun local du site. ')+'Clic sur un bloc : la coupe s\'ouvre.</div></div>';
 return h;}
function services(c,s,sv){
 let h='<div class="zone" style="top:12px">';
 h+='<div class="empty" style="font-size:12.5px;line-height:17px;margin-bottom:12px">'+ic('info',css('--Encre2'),18)+'<span><b>Par département : non calculable.</b> <span class="mut">« Nom du Département » est vide sur les '+n0(s.ex)+' locaux existants du site (et partout dans le groupe).</span></span></div>';
 if(!sv){h+='<div class="empty">'+ic('locaux',css('--Encre2'),22)+'<div><b>Aucun service ni aucune surface renseignés '+esc(aNom(nom(c)))+'.</b><br><span class="mut">Sur les '+n0(s.ex)+' locaux existants, seul le champ BU est rempli. Le tableau se remplira quand les fiches seront complétées.</span></div></div></div>';return h;}
 const top=sv.top,mx=Math.max(...top.map(x=>x[1]),1),somme=sum(top,x=>x[1]),reste=s.m2-somme,nr=sv.n-top.length;
 h+='<div class="zt"><h3>Surface par service</h3><span>'+(top.length>1?'les '+top.length+' plus grands':'le plus grand')+' sur '+sv.n+', libellés tels quels dans HEL-ISE</span></div>';
 for(const [t,v,cite] of top)h+='<div class="sv"><span class="n" title="'+esc(t)+'">'+(cite?'« '+esc(t)+' »':esc(t))+'</span><span>'+cote(v,mx,300).replace(/<span class="s">.*?<\/span>/,'')+'</span><span class="m">'+m2(v)+'</span></div>';
 h+='<div class="sv" style="border-bottom:0"><span class="n mut">'+(nr>0?nr+' autre'+(nr>1?'s':'')+' service'+(nr>1?'s':''):'aucun autre service')+'</span><span class="mut" style="font-size:12.5px">'+(reste>0?pc(reste,s.m2)+' de la surface du site':nr>0?'sans surface':'')+'</span><span class="m" style="font-weight:400">'+(reste>0?m2(reste):'')+'</span></div>';
 h+='<p class="note" style="margin-top:10px">'+n0(s.ex-s.surf)+' locaux existants sans surface ne comptent dans aucune barre. '+
  (c==='CHT'?'Toute la surface de Tubize est sous un service nommé « 0 » : libellé à corriger dans HEL-ISE.':'Libellés hétérogènes : « circulation » ou « zone technique » y sont des services, la casse varie d\'un site à l\'autre.')+'</p></div>';
 return h;}
function remplissage(c,s,r,ch){
 let h='<div class="zone" style="top:8px">';
 h+=r.rub.map(x=>'<div class="rb"><span class="t">'+x.t+'</span><span class="bar"><i style="width:'+(x.a/x.N*100).toFixed(2)+'%"></i></span><span class="p">'+pc(x.a,x.N)+'</span>'+
  '<div class="f">'+x.ch.map(([l,v])=>esc(l)+' <b>'+n0(v)+'</b>').join(' · ')+'</div></div>').join('');
 const ex=ch['Extraction (oui)'],pu=ch['Pulsion (oui)'];
 h+='<div class="dl" style="margin-top:10px"><div class="k">Champs liés, montrés à part</div><div>Extraction cochée sur <b>'+n0(ex)+'</b> locaux, groupe d\'extraction renseigné sur <b>'+n0(ch.Nom_GE)+'</b> · Pulsion cochée sur <b>'+n0(pu)+'</b>, groupe de pulsion renseigné sur <b>'+n0(ch.Nom_GP)+'</b></div>'+
  '<div class="k">Non comptés</div><div class="mut">BU (rempli sur '+n0(ch.BU)+'), Code ('+n0(ch.Code)+'), Titre HAP ('+n0(ch.Titre_HAP)+'), Projet ('+n0(ch.Project_Info)+'), Extraction, Pulsion</div></div>';
 return h+'</div>';}
function changements(c,s){
 const n=nom(c);let h='<div class="zone" style="top:12px">';
 h+='<div class="rg st"><span>'+ic('journal',css('--Encre2'),18)+'</span><div><div class="t">Journal MIHA</div><div class="d">aucune modification enregistrée pour '+esc(n)+'</div></div><div class="c">0<small>ligne</small></div><span></span></div>';
 if(S.erreur==='heloise')h+='<div class="rg st" role="alert"><span>'+ic('alerte',css('--Danger'),18)+'</span><div><div class="t">Demandes Heloise (V2) non lues</div><div class="d">la liste ne répond pas ; le journal MIHA ci-dessus est à jour</div></div><span></span><span></span></div>';
 else if(c==='CHJ')h+='<div class="rg st"><span>'+ic('demande',css('--Encre2'),18)+'</span><div><div class="t">Demandes Heloise (V2)</div><div class="d">les '+HEL.dem+' demandes du groupe portent le site CHJ ou aucun site · ex. CHJ/B/N00/069</div></div><div class="c"><span class="vide" style="font-size:13px;font-weight:400">voir dessous</span></div><span></span></div>';
 else h+='<div class="rg st"><span>'+ic('demande',css('--Encre2'),18)+'</span><div><div class="t">Demandes Heloise (V2)</div><div class="d">aucune des '+HEL.dem+' demandes ne porte le site '+c+' (site CHJ ou vide)</div></div><div class="c">0<small>demande</small></div><span></span></div>';
 h+='<div class="zt" style="margin-top:18px"><h3>Par bloc, le plus récent d\'abord</h3><span>le n° du local situe chaque ligne : SITE/BLOC/ÉTAGE/N°</span></div>';
 if(c==='CHJ')h+='<div class="empty">'+ic('info',css('--Encre2'),22)+'<div><b>Répartition par bloc des demandes Heloise : non disponible dans cette maquette.</b><br><span class="mut">Le relevé du 9/12 donne '+HEL.det+' locaux détaillés (demandes 0002 à 0005, 0011, 0020), sans leurs n°. L\'écran réel les range sous leur bloc au chargement ; le journal MIHA n\'a encore aucune ligne.</span> <span class="tag n">maquette</span></div></div>';
 else h+='<div class="empty">'+ic('journal',css('--Encre2'),22)+'<div><b>Aucun changement enregistré pour '+esc(n)+'.</b><br><span class="mut">Chaque modification faite dans MIHA apparaîtra ici sous son bloc, avec sa date et son auteur.</span></div></div>';
 return h+'</div>';}
/* --------------------------------------------------------------------------- panneau de droite : site sans local existant (état vide) */
function siteVide(){const c=S.site,s=SITE[c],n=NOMS[c];
 let h='<div class="dh"><h2>'+esc(n?n[0]:c)+'</h2><div class="meta">'+c+' · '+POLES[s.pole]+' · '+n0(s.lignes)+' lignes dans HEL-ISE</div>'+
  '<button class="xbtn" id="bx" aria-label="Fermer et revenir au groupe" title="Revenir au groupe">'+ic('fermer',css('--Encre2'),18)+'</button></div>';
 h+='<div class="zone" style="top:96px;max-width:600px"><div class="empty">'+emb(EMB[0],css('--Encre2'),css('--Chaud'),40)+'<div>'+
  '<h3 style="font-size:16px;margin-bottom:6px">Aucun local existant '+esc(aNom(n?n[0]:c))+'</h3>'+
  '<span>Les '+n0(s.lignes)+' lignes de ce site sont toutes « Existe ? = Non » : ce sont des lignes préparées, pas des locaux.</span><br>'+
  '<span class="mut">Le tableau de bord n\'additionne que les locaux existants : ni surface, ni remplissage, ni risque, ni changement à montrer.</span>'+
  '<div class="acts"><button class="btn prim" id="bcoupe">'+ic('coupe',css('--SurAccent'))+'Ouvrir la coupe du site</button><button class="btn" id="bgr">Revenir au groupe</button></div>'+
  '<p class="note" style="margin-top:16px">Un local devient existant quand sa fiche passe à « Existe ? = Oui » : il compte alors ici au chargement suivant. '+VIDES.length+' sites du groupe sont dans ce cas ('+n0(G.lignesVides)+' lignes).</p></div></div></div>';
 $('droite').innerHTML=h;
 $('bx').onclick=$('bgr').onclick=()=>nav({site:''});
 $('bcoupe').onclick=()=>toast('Ouvre la coupe de '+(n?n[0]:c)+' (Scr_Coupe), choix du site conservé.');}
/* --------------------------------------------------------------------------- écran du choix du pôle : le point d'entrée */
function ecranPole(){
 const tr=css('--Encre2'),ac=css('--AT');
 const picto=(c)=>'<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+PICT[c][0]+'" stroke="'+tr+'"/><path d="'+PICT[c][1]+'" stroke="'+ac+'"/></svg>';
 let h='<div class="z" style="left:32px;top:20px"><h1>Choisissez un pôle</h1><p class="sous">Le site se choisit à l\'écran suivant ; il reste choisi quand vous changez de métier.</p></div>';
 h+='<div class="z" style="left:32px;top:100px" role="list" aria-label="Pôles">'+Object.keys(POLES).map(p=>'<button class="pl" role="listitem"><span style="padding-left:8px">'+picto(p)+'</span><span><div class="n">'+POLES[p]+'</div><div class="c">'+(p==='HEL'?'HELORA':'Pôle '+p.slice(2))+'</div></span><span class="c" style="font-size:13px;color:var(--Encre)">'+SITES_ACTIFS[p]+' site'+(SITES_ACTIFS[p]>1?'s':'')+'</span>'+ic('suiv',ac,16)+'</button>').join('')+'</div>';
 h+='<aside id="aside"><div style="padding:22px 20px"><h2>Locaux</h2><p class="sous" style="margin-top:6px;line-height:18px">Inventaire des locaux, recherche et demandes de modification.</p></div>'+
  '<div style="position:absolute;left:20px;right:20px;top:576px;height:1px;background:var(--Trait)"></div>'+
  '<button class="tdb" id="btdb" aria-label="Tableau de bord des locaux, tout le groupe : '+G.ex+' locaux existants dans '+EXIST.length+' sites">'+ic('pilotage',css('--Chaud'),26)+
  '<span><b>Tableau de bord</b><br><span>tout le groupe · '+n0(G.ex)+' locaux existants dans '+EXIST.length+' sites</span></span>'+ic('suiv',ac,16)+'</button></aside>';
 $('pole').innerHTML=h;
 $('btdb').onclick=()=>nav({ecran:''});
 $('pole').querySelectorAll('.pl').forEach(b=>b.onclick=()=>toast('Ouvre le choix du site de ce pôle (Scr_Site)'));}
/* --------------------------------------------------------------------------- */
function tout(){
 chrome();
 const po=S.ecran==='pole';$('tdb').style.display=po?'none':'block';$('pole').style.display=po?'block':'none';
 document.title='MIHA · '+fil().join(' · ');
 if(po){ecranPole();return;}
 tete();sites();
 if(charge()||!S.site)groupe();else if(VIDES.includes(S.site))siteVide();else detailSite();
}
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(S.methode)nav({methode:false});else if(S.risque)nav({risque:''});else if(S.site)nav({site:''});});
tout();
</script></body></html>'''


def main():
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    h = HTML.replace('__DATA__', js(D)).replace('__SERV__', js(SERV)).replace('__PICT__', js(PICT))
    out = os.path.join(ICI, 'maquette_B.html')
    open(out, 'w', encoding='utf-8').write(h)
    print(out, len(h))


if __name__ == '__main__':
    main()
