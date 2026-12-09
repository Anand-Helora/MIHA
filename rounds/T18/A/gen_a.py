"""T18, équipe A « Pilotage et projet » : maquette interactive du module Projets (MIHA).
Un seul fichier HTML autonome 1366 x 768 ; tous les chiffres sont calculés dans la page à partir des vraies données
(rounds/T17/data : projets_actifs.json, suivi_au.json, dates_projets.json). Aucun montant saisi à la main.
États par paramètres d'URL : ?clair  &site=CHJ  &bassin=Est  &regle=dep|est|verif  &projet=000021  &maj=1  &fictif=1
&ecran=parametres&groupe=signaux|suivi|journal|calculs  &phase=Exécution  &mesure=engaged|invoiced|revised  &onglet=justif
Version 2 (tour 2) : crans de phase de l'équipe B, points d'attention A à D de l'équipe C, export unique avec ses états,
vue projet ouverte par le planning (?projet=000210&depuis=planning), justificatifs déposables par tous.
États ajoutés : &export=cours|pret|verifier|erreur, &depot, &depuis=planning, &onglet=dates, &regle=A|B|C|D, &role=admin|direction.
Usage : python3 rounds/T18/A/gen_a.py   (écrit maquette_A.html à côté)"""
import json, os

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(ICI, '..', '..', 'T17', 'data'))


def lire(n):
    return json.load(open(os.path.join(DATA, n), encoding='utf-8'))


PROJ = lire('projets_actifs.json')
SUIVI = lire('suivi_au.json')
DATES = lire('dates_projets.json')
assert len(PROJ) == 119

# Journal des modifications des projets : 2 lignes réelles dans la liste, toutes deux « Donnée fictive = oui ».
# Seule la ligne de 000021 est connue en détail (T17/CONSIGNE.md) ; elle n'entre dans aucun calcul.
JOURNAL = [{
    'projet': '000021', 'titre': "FICTIF – CHJ – Révision de l'estimation des urgences", 'champ': 'Estimation revue TVAC',
    'avant': 120000, 'apres': 135000, 'motif': 'Simulation de révision après adaptation du phasage des travaux',
    'fichier': 'DEMO_CHJ_Controle_budgetaire_2026-12-03.xlsx', 'date_fichier': '2026-12-03', 'par': 'Anand Reckem',
    'fictif': True, 'nature': None, 'justificatif': None, 'mise_a_jour': None, 'cree': None, 'heure': None}]

HTML = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>MIHA · Projets · Pilotage par hôpital</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--Marque:#073A43;--Accent:#2BB5AF;--AT:#5FD0CA;--Chaud:#E39A4B;--Encre:#E4EEEE;--Encre2:#A3B8BA;--Vide:#8FA4A7;
--Fond:#0E1B1D;--Surface:#15272A;--Couche:#182D31;--Trait:#26393C;--TraitFort:#35504F;--Sel:#12393B;--Alerte:#E0A84A;--Danger:#F2867D;
--Inactif:#1B2E31;--Champ:#DCE6E7;--ChampT:#0F2A2F;--Voile:rgba(255,255,255,.05);--Focus:#5FD0CA;--SurAccent:#0E1B1D;
--ph1:#3E7A76;--ph2:#4EA49E;--ph3:#82CFC8;--ph4:#CDF3EF;--phT1:#E4EEEE;--phT2:#0E1B1D;--Ombre:rgba(0,0,0,.45)}
body.clair{--Marque:#044550;--Accent:#009E99;--AT:#007A75;--Chaud:#B8610F;--Encre:#0F2A2F;--Encre2:#4A6166;--Vide:#56696D;
--Fond:#F3F6F6;--Surface:#FFFFFF;--Couche:#FFFFFF;--Trait:#D6E0E1;--TraitFort:#B7C7C9;--Sel:#E6F4F3;--Alerte:#9A5B00;--Danger:#B3261E;
--Inactif:#EEF2F2;--Champ:#FFFFFF;--ChampT:#0F2A2F;--Voile:rgba(4,69,80,.05);--Focus:#044550;--SurAccent:#FFFFFF;
--ph1:#5AA6A0;--ph2:#2B7C77;--ph3:#135753;--ph4:#062F2C;--phT1:#FFFFFF;--phT2:#FFFFFF;--Ombre:rgba(4,69,80,.14)}
html,body{width:1366px;height:768px;overflow:hidden}
body{font-family:"Segoe UI","Segoe UI Variable",system-ui,sans-serif;background:var(--Fond);color:var(--Encre);font-size:13px;position:relative;line-height:1.35}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer;text-align:left}
:focus-visible{outline:2px solid var(--Focus);outline-offset:-2px}
svg{display:block;flex-shrink:0}
.num{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.mut{color:var(--Encre2)}
.vide{color:var(--Vide);font-style:italic;font-weight:400}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
/* en-tête et rail */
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
.btn.prim{background:var(--Accent);border-color:var(--Accent);color:var(--SurAccent);font-weight:600}
body.clair .btn.prim{background:var(--Marque);border-color:var(--Marque)}
.btn.off{opacity:.45;cursor:default}
.seg{position:absolute;display:flex;height:36px;border:1px solid var(--TraitFort);background:var(--Surface)}
.seg button{padding:0 13px;font-size:13.5px;color:var(--Encre2);display:flex;align-items:center;border-left:1px solid var(--Trait)}
.seg button:first-child{border-left:0}
.seg button.on{background:var(--Sel);color:var(--Encre);font-weight:600;box-shadow:inset 0 -2px var(--AT)}
.ong{position:absolute;display:flex;align-items:stretch;height:32px}
.ong .lb{font-size:12.5px;color:var(--Encre2);padding-right:10px;display:flex;align-items:center}
.ong button{padding:0 12px;font-size:13.5px;color:var(--Encre2);border-bottom:2px solid transparent;display:flex;align-items:center;gap:7px}
.ong button:hover{color:var(--Encre)}
.ong button.on{color:var(--Encre);border-bottom-color:var(--AT);font-weight:600;background:var(--Sel)}
.ong button i{font-style:normal;font-size:12px;color:var(--Encre2);font-weight:400}
.pan{position:absolute;background:var(--Surface);border:1px solid var(--Trait)}
/* tableau des hôpitaux */
#hop{left:16px;top:100px;width:472px;height:596px}
.g{display:grid;grid-template-columns:176px 56px 116px 124px;align-items:center}
.g>div{padding:0 8px;min-width:0}
.th{height:40px;border-bottom:1px solid var(--Trait);font-size:12px;color:var(--Encre2);line-height:14px}
.th>div:first-child{padding-left:14px}
.th .num{text-align:right}
.hr{height:44px;border-bottom:1px solid var(--Trait);width:100%;position:relative}
.hr:hover{background:var(--Voile)}
.hr.on{background:var(--Sel);box-shadow:inset 3px 0 var(--AT)}
.hr.mq{box-shadow:inset 3px 0 var(--AT)}
.hr.mq>div:first-child .l1::after{content:" · projet ouvert";font-weight:400;font-size:11.5px;color:var(--Encre2)}
.hr>div:first-child{padding-left:28px}
.hr.bs{background:var(--Inactif)}
.hr.bs.on{background:var(--Sel)}
.hr.bs>div:first-child,.hr.tt>div:first-child{padding-left:14px}
.hr.tt{height:48px;border-top:1px solid var(--TraitFort);border-bottom:0}
.hr.zero{color:var(--Encre2)}
.l1{font-size:13.5px;line-height:18px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.l2{font-size:11.5px;line-height:15px;color:var(--Encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bs .l1,.tt .l1{font-weight:600}
.nb{font-size:15px;font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.hdrsel{display:flex;align-items:center;justify-content:flex-end;gap:4px;width:100%;text-align:right;color:var(--Encre2);font-size:12px;line-height:14px;white-space:nowrap}
.hdrsel:hover{color:var(--Encre)}
.meter{display:inline-block;width:36px;height:4px;background:var(--Trait);position:relative;vertical-align:middle;margin-right:6px}
.meter i{position:absolute;left:0;top:0;height:4px;background:var(--Encre2)}
.meter i.trop{background:var(--Danger)}
.phb{display:flex;gap:2px;height:8px;width:84px}
.phb i{display:block;height:8px}
.p1{background:var(--ph1)}.p2{background:var(--ph2)}.p3{background:var(--ph3)}.p4{background:var(--ph4)}
.legph{position:absolute;left:14px;right:14px;bottom:10px;font-size:11.5px;line-height:15px;color:var(--Encre2)}
.legph span{display:inline-flex;align-items:center;gap:5px}
.legph i{display:inline-block;width:10px;height:10px}
/* panneau de droite */
#droite{left:504px;top:100px;width:790px;height:596px;overflow:hidden}
.dh{position:absolute;left:0;top:0;right:0;height:62px;padding:12px 16px 0 18px}
.dh .meta{font-size:12.5px;color:var(--Encre2);margin-top:1px}
.xbtn{position:absolute;right:10px;top:10px;width:36px;height:36px;display:flex;align-items:center;justify-content:center;border:1px solid transparent}
.xbtn:hover{border-color:var(--TraitFort)}
.zone{position:absolute;left:18px;right:18px}
.zt{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
.zt span{font-size:12.5px;color:var(--Encre2)}
.tall{display:flex;gap:2px;height:22px}
.tall button{height:22px}
.tall button.dim{opacity:.28}
.tall-l{display:flex;gap:2px;margin-top:7px}
.tall-l span{font-size:12px;line-height:15px;color:var(--Encre2);white-space:nowrap;overflow:hidden}
.mt{display:grid;grid-template-columns:124px 92px 142px 1fr;align-items:center;column-gap:12px}
.mt.h{font-size:11.5px;color:var(--Encre2);height:22px;border-bottom:1px solid var(--Trait)}
.mt.r{height:34px;border-bottom:1px solid var(--Trait);font-size:13px}
.mt.r:last-child{border-bottom:0}
.mt .s{font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.cov{display:flex;align-items:center;gap:8px;font-variant-numeric:tabular-nums}
.cov .bar{width:84px;height:6px;background:var(--Trait);position:relative}
.cov .bar i{position:absolute;left:0;top:0;height:6px;background:var(--AT)}
.rg{display:grid;grid-template-columns:30px 1fr 64px 20px;align-items:center;height:40px;width:100%;border-bottom:1px solid var(--Trait)}
.rg:hover{background:var(--Voile)}
.rg .t{font-size:13.5px}
.rg .d{font-size:12px;color:var(--Encre2)}
.rg .c{font-size:18px;font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.note{font-size:12px;color:var(--Encre2);line-height:17px}
.sum4{position:absolute;left:0;right:0;top:62px;height:58px;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--Trait);border-bottom:1px solid var(--Trait)}
.sum4>div{padding:7px 0 0 18px;border-left:1px solid var(--Trait)}
.sum4>div:first-child{border-left:0}
.sum4 .k{font-size:12px;color:var(--Encre2)}
.sum4 .v{font-size:16px;font-weight:600;line-height:22px;white-space:nowrap}
.sum4 .v small{font-size:12px;font-weight:400;color:var(--Encre2);margin-left:6px}
.lh{position:absolute;left:0;right:0;top:120px;height:30px;font-size:12px;color:var(--Encre2);border-bottom:1px solid var(--Trait)}
.lst{position:absolute;left:0;right:0;top:150px;bottom:0;overflow-y:auto}
.lst::-webkit-scrollbar{width:8px}.lst::-webkit-scrollbar-thumb{background:var(--TraitFort)}
.pg{display:grid;align-items:center;column-gap:10px;padding:0 10px 0 16px}
.pr{height:31px;width:100%;border-bottom:1px solid var(--Trait);font-size:13px}
.pr:hover{background:var(--Voile)}
.pr .ti{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pr .id{color:var(--Encre2);font-variant-numeric:tabular-nums}
.grp{height:34px;display:flex;align-items:center;gap:10px;padding:0 16px;background:var(--Inactif);border-bottom:1px solid var(--Trait);position:sticky;top:0;z-index:2}
.grp b{font-size:13.5px}
.grp span{font-size:12px;color:var(--Encre2)}
.vid{padding:28px 18px;font-size:13px;color:var(--Encre2)}
/* vue projet */
.vp{position:absolute;inset:0;background:var(--Couche)}
.vbar{position:absolute;left:0;right:0;top:0;height:44px;border-bottom:1px solid var(--Trait);display:flex;align-items:center;padding:0 8px 0 10px;gap:6px}
.lien{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 8px;font-size:13px;color:var(--Encre)}
.lien:hover{background:var(--Voile)}
.pn{margin-left:auto;display:flex;align-items:center;gap:4px;font-size:12.5px;color:var(--Encre2)}
.pn button{width:32px;height:32px;display:flex;align-items:center;justify-content:center;border:1px solid var(--Trait)}
.idt{position:absolute;left:18px;right:18px;top:54px}
.idt .no{font-size:12.5px;color:var(--Encre2);font-variant-numeric:tabular-nums}
.idt h2{font-size:20px;line-height:26px;margin-top:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chips{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:8px;font-size:12.5px;color:var(--Encre2);align-items:center}
.chips b{color:var(--Encre);font-weight:600}
.chips span{display:inline-flex;align-items:center;gap:7px}
.m4{position:absolute;left:18px;right:18px;top:148px;display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--Trait)}
.m4>div{padding:9px 12px 9px;border-left:1px solid var(--Trait);min-height:76px}
.m4>div:first-child{border-left:0}
.m4 .k{font-size:12px;color:var(--Encre2)}
.m4 .v{font-size:17px;font-weight:600;line-height:24px;white-space:nowrap;font-variant-numeric:tabular-nums}
.m4 .v.vide{font-size:15px}
.m4 .e{font-size:11.5px;color:var(--Encre2);display:flex;align-items:center;gap:5px}
.etat{display:inline-block;width:8px;height:8px;border-radius:50%}
.etat.ok{background:var(--AT)}.etat.non{border:1.5px solid var(--Vide)}
.rap{position:absolute;left:18px;right:18px;top:236px;font-size:12.5px;color:var(--Encre2);display:flex;gap:22px}
.rap b{color:var(--Encre);font-weight:600;font-variant-numeric:tabular-nums}
.tabs2{position:absolute;left:18px;right:18px;top:270px;height:34px;display:flex;border-bottom:1px solid var(--Trait)}
.tabs2 button{padding:0 12px;font-size:13.5px;color:var(--Encre2);border-bottom:2px solid transparent;display:flex;align-items:center;gap:7px}
.tabs2 button.on{color:var(--Encre);font-weight:600;border-bottom-color:var(--AT)}
.tabs2 button i{font-style:normal;font-size:12px;font-weight:400;color:var(--Encre2)}
.tabs2 .dr{margin-left:auto;display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--Encre2)}
.sw{width:30px;height:16px;border-radius:8px;border:1.5px solid var(--TraitFort);position:relative;display:inline-block}
.sw:after{content:"";position:absolute;left:2px;top:2px;width:9px;height:9px;border-radius:50%;background:var(--Encre2)}
.sw.on{background:var(--Accent);border-color:var(--Accent)}.sw.on:after{left:15px;background:var(--SurAccent)}
.jz{position:absolute;left:18px;right:18px;top:312px;bottom:60px;overflow:hidden}
.jh{display:grid;grid-template-columns:96px 112px 1fr 104px;column-gap:12px;font-size:11.5px;color:var(--Encre2);height:22px;align-items:center;border-bottom:1px solid var(--Trait)}
.jl{display:grid;grid-template-columns:96px 112px 1fr 104px;column-gap:12px;padding:9px 0;border-bottom:1px solid var(--Trait);font-size:12.5px;line-height:17px}
.jl .ch{font-weight:600}
.jl s{color:var(--Encre2)}
.bdg{display:inline-block;font-size:10.5px;padding:0 5px;line-height:16px;border:1px solid var(--Chaud);color:var(--Chaud);font-style:normal;font-weight:600}
.bdg.n{border-color:var(--TraitFort);color:var(--Encre2);font-weight:400}
.vfoot{position:absolute;left:0;right:0;bottom:0;height:60px;border-top:1px solid var(--Trait);display:flex;align-items:center;gap:10px;padding:0 18px}
.vfoot .btn{position:static}
.vfoot .r{margin-left:auto;font-size:12px;color:var(--Encre2);text-align:right;line-height:16px}
.empty{display:flex;gap:12px;align-items:flex-start;padding:16px 4px;font-size:13px;line-height:19px}
/* mise à jour */
.mj{position:absolute;left:18px;right:18px;top:56px;bottom:60px;display:grid;grid-template-columns:380px 1fr;column-gap:24px;align-content:start}
.fl{font-size:12px;color:var(--Encre2);margin:0 0 4px}
.fl em{font-style:normal;color:var(--Danger)}
.inp{height:34px;background:var(--Champ);color:var(--ChampT);display:flex;align-items:center;padding:0 10px;font-size:13px;border:1px solid var(--TraitFort);position:relative;white-space:nowrap;overflow:hidden}
.inp .ph{color:#5E7276;font-style:italic}
.inp.req{box-shadow:inset 0 0 0 1px var(--Danger);border-color:var(--Danger)}
.blk{margin-bottom:12px}
.rad{display:flex;flex-wrap:wrap;gap:6px}
.rad button{height:30px;padding:0 10px;border:1px solid var(--TraitFort);font-size:12.5px;display:flex;align-items:center;gap:6px}
.rad button.on{border-color:var(--AT);background:var(--Sel);font-weight:600}
.rad button .o{width:12px;height:12px;border-radius:50%;border:1.5px solid var(--Encre2)}
.rad button.on .o{border:4px solid var(--AT)}
.vt{display:grid;grid-template-columns:120px 110px 1fr;column-gap:10px;align-items:center;height:38px;border-bottom:1px solid var(--Trait)}
.vt .inp{height:30px}
.vt.h{height:22px;font-size:11.5px;color:var(--Encre2)}
.vt .a{text-align:right;font-variant-numeric:tabular-nums;font-size:13px}
.drop{border:1.5px dashed var(--TraitFort);height:70px;display:flex;align-items:center;gap:12px;padding:0 12px;font-size:12.5px;line-height:17px}
/* paramètres */
#param{position:absolute;left:0;top:0;width:1310px;height:712px;display:none}
.pnav{position:absolute;left:16px;top:78px;width:236px}
.pnav button{display:flex;justify-content:space-between;align-items:center;width:100%;height:44px;padding:0 12px;font-size:13.5px;color:var(--Encre2);border-left:3px solid transparent}
.pnav button.on{background:var(--Sel);color:var(--Encre);font-weight:600;border-left-color:var(--AT)}
.pnav button i{font-style:normal;font-size:12px;color:var(--Encre2);font-weight:400}
.pc{left:268px;top:78px;width:660px;height:618px}
.pi{position:absolute;left:0;right:0;top:0;bottom:60px;overflow:hidden;padding:4px 22px 0}
.pa{padding:16px 0 16px;border-bottom:1px solid var(--Trait);display:grid;grid-template-columns:1fr 168px;column-gap:24px}
.pa:last-child{border-bottom:0}
.pa h3{margin-bottom:3px}
.pa .ex{font-size:12.5px;color:var(--Encre2);line-height:18px}
.pa .ef{margin-top:8px;font-size:12.5px}
.pa .ef svg{display:inline-block;vertical-align:-3px;margin-right:7px}
.pa .ef b{font-variant-numeric:tabular-nums}
.pa .ctl{display:flex;flex-direction:column;align-items:flex-end;gap:6px;padding-top:2px}
.pa .dft{font-size:11.5px;color:var(--Encre2);text-align:right}
.unit{display:flex;align-items:center;gap:6px}
.unit .inp{width:76px;justify-content:flex-end;font-variant-numeric:tabular-nums;font-size:14px}
.unit .inp.dis{opacity:.5}
.verrou{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--Encre2)}
.nat{display:grid;grid-template-columns:170px 1fr;column-gap:14px;row-gap:6px;margin-top:10px;font-size:12.5px;line-height:17px}
.nat b{font-weight:600}
.nat span{color:var(--Encre2)}
.ro{display:flex;flex-direction:column;gap:8px;margin-top:10px}
.ro label{display:flex;gap:10px;align-items:flex-start;font-size:12.5px;line-height:17px}
.ro .o{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--Encre2);flex-shrink:0;margin-top:1px}
.ro .o.on{border:4.5px solid var(--AT)}
.pfoot{position:absolute;left:0;right:0;bottom:0;height:60px;border-top:1px solid var(--Trait);display:flex;align-items:center;gap:10px;padding:0 22px}
.pfoot .btn{position:static}
.pg2{left:944px;top:78px;width:350px;height:618px;padding:16px 18px}
.pg2 h3{margin-bottom:12px}
.gv{padding:10px 0;border-top:1px solid var(--Trait);font-size:12.5px;line-height:18px}
.gv .k{font-size:12px;color:var(--Encre2);margin-bottom:2px}
.tag{display:inline-block;font-size:10.5px;padding:0 5px;line-height:16px;border:1px solid var(--Chaud);color:var(--Chaud);margin-left:6px;vertical-align:1px}
.ph4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.ph4 button{height:52px;border:1px solid var(--Trait);padding:9px 12px;display:flex;flex-direction:column;gap:7px;justify-content:center}
.ph4 button:hover{background:var(--Voile)}.ph4 button.on{background:var(--Sel);border-color:var(--AT)}.ph4 button.dim{opacity:.45}
.ph4 span{font-size:12.5px;color:var(--Encre2)}.ph4 b{font-size:17px;color:var(--Encre);margin-right:7px;font-variant-numeric:tabular-nums}
.lt{display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border:1px solid var(--TraitFort);font-size:11.5px;font-weight:600;color:var(--Encre2);margin-right:8px;vertical-align:1px}
#pexp{position:absolute;left:878px;top:54px;width:416px;z-index:20;display:none;box-shadow:0 10px 28px var(--Ombre);background:var(--Couche)}
.pxh{height:46px;display:flex;align-items:center;padding:0 16px;border-bottom:1px solid var(--Trait)}
.pxb{padding:12px 16px 16px;font-size:13px;line-height:19px}
.pxb p{margin-bottom:8px}.pxb p.ic{display:flex;gap:8px;align-items:flex-start}.pxb p svg{margin-top:1px}
.pxa{display:flex;gap:10px;margin-top:12px}.pxa .btn{position:static}
.barx{height:4px;background:var(--Trait);position:relative;margin:4px 0 12px}.barx i{position:absolute;left:0;top:0;height:4px;background:var(--AT)}
.chk{display:flex;align-items:center;gap:10px;font-size:13px;margin-top:6px}.cb{width:16px;height:16px;border:1.5px solid var(--Encre2)}
.fic{display:flex;align-items:center;gap:10px;padding:9px 10px;border:1px solid var(--Trait);margin-bottom:8px;color:var(--Encre);text-decoration:none;font-size:12.5px;line-height:17px}
.fic>span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.fic:hover{background:var(--Voile)}
.mh{display:flex;justify-content:space-between;gap:14px;padding:9px 10px;background:var(--Inactif);border-top:1px solid var(--Trait);font-size:12.5px;line-height:18px;margin-top:6px}
.mh .ju{display:flex;align-items:center;gap:6px;white-space:nowrap}
.ml{padding:8px 10px;border-bottom:1px solid var(--Trait);font-size:12.5px;line-height:18px}.ml .ch{font-weight:600}.ml s{color:var(--Encre2)}
.dl{display:grid;grid-template-columns:170px 1fr;row-gap:12px;padding-top:12px;font-size:13px;align-items:center}.dl .k{color:var(--Encre2);font-size:12.5px}
.dep{position:absolute;left:18px;right:18px;top:60px;bottom:60px;max-width:560px}
#toast{position:absolute;left:520px;bottom:18px;background:var(--Encre);color:var(--Fond);padding:8px 14px;font-size:13px;display:none;z-index:40}
</style></head>
<body>
<header id="hd"></header><aside id="rail" aria-label="Modules"></aside>
<main id="ct">
 <div id="pil">
  <div class="z" style="left:16px;top:6px"><h1 id="titre">Pilotage par hôpital</h1><p class="sous" id="sous"></p></div>
  <nav class="seg" id="vues" style="left:676px;top:12px" aria-label="Vues du module Projets"></nav>
  <button class="btn" id="bexp" style="left:1076px;top:12px;width:174px" title="Un seul export : le classeur imprimable A4 de l'équipe C"></button>
  <button class="btn" id="bpar" style="left:1258px;top:12px;width:36px;padding:0" aria-label="Paramètres du module" title="Paramètres du module"></button>
  <div class="ong" id="fph" style="left:16px;top:60px" role="tablist" aria-label="Phase"></div>
  <section class="pan" id="hop" aria-label="Pilotage par hôpital"></section>
  <section class="pan" id="droite" aria-live="polite"></section>
  <div class="pan" id="pexp" role="dialog" aria-label="Export du classeur"></div>
 </div>
 <div id="param"></div>
</main>
<div id="toast" role="status"></div>
<script>
'use strict';
const P=__DATA__;
const SUIVI=__SUIVI__;
const DATES=__DATES__;
const JOURNAL=__JOURNAL__;
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sp=t=>t.replace(/[\u00a0\u202f]/g,'\u202f');
const n0=v=>sp(new Intl.NumberFormat('fr-BE',{maximumFractionDigits:0}).format(v));
const n1=v=>sp(v.toLocaleString('fr-BE',{minimumFractionDigits:1,maximumFractionDigits:1}));
const eur=v=>n0(v)+'\u00a0€';
const M=v=>{const a=Math.abs(v);if(a>=1e6)return sp((v/1e6).toLocaleString('fr-BE',{minimumFractionDigits:2,maximumFractionDigits:2}))+'\u00a0M€';if(a>=1e3)return n0(Math.round(v/1e3))+'\u00a0k€';return n0(v)+'\u00a0€';};
const sg=v=>(v>0?'+':v<0?'−':'')+M(Math.abs(v));
const pc=t=>n1(t*100)+'\u00a0%';
const VIDE='<span class="vide">vide</span>';
const SITES={CHJ:'Jolimont',KEN:'Kennedy',CON:'Constantinople',CHW:'Warquignies',CHL:'Lobbes',CHN:'Nivelles',CHT:'Tubize',LNI:'Labo de Nimy',HEL:'Groupe HELORA'};
const ORDRE={Est:['CHJ','CHL','CHN','CHT'],Ouest:['KEN','CON','CHW','LNI'],'Non ventilé':['HEL']};
const PHASES=['Faisabilité','Programmation','Projet','Exécution'];
const MT={budget:'Budget TVAC',revised:'Estimation revue TVAC',engaged:'Engagé TVAC',invoiced:'Facturé TVAC'};
const MESURES={engaged:['Engagé / budget','Engagé'],invoiced:['Facturé / budget','Facturé'],revised:['Écart estimation','Estimation revue']};
const SUIVI_FICHIER='CB_P1 7 sites_TR 2026 3.xlsx';
/* Paramètres du module : valeurs par défaut (formule nommée ParamProjetsDefaut) ; en production, lues dans la liste « MIHA - Paramètres ». */
const PARAM={seuilEst:10,seuilEng:0,factEng:true,suiviAncien:false,horizon:'donnees'};
const AUJ='2026-12-09';
const has=(p,k)=>p[k]!=null;
/* R1 : somme des seuls montants renseignés, avec n */
function agg(r,k){let s=0,n=0;for(const p of r)if(has(p,k)){s+=p[k];n++;}return{s:n?s:null,n};}
/* R2 : écart sur les projets qui ont les deux montants et un budget > 0 */
function ecart(r){const c=r.filter(p=>p.budget>0&&has(p,'revised'));let b=0,e=0;for(const p of c){b+=p.budget;e+=p.revised;}return{n:c.length,d:e-b};}
/* R3 : taux = somme montant / somme budget, mêmes conditions */
function taux(r,k){const c=r.filter(p=>p.budget>0&&has(p,k));let b=0,v=0;for(const p of c){b+=p.budget;v+=p[k];}return{n:c.length,t:b?v/b:null};}
/* Points d'attention A à D : mêmes lettres, mêmes règles que le classeur de l'équipe C ; seuils lus dans PARAM */
const rA=p=>p.budget>0&&has(p,'engaged')&&p.engaged>p.budget*(1+PARAM.seuilEng/100);
const rB=p=>p.budget>0&&has(p,'revised')&&p.revised>p.budget*(1+PARAM.seuilEst/100);
const rC=p=>(p.budget===0&&has(p,'revised'))||(PARAM.factEng&&has(p,'invoiced')&&has(p,'engaged')&&p.invoiced>p.engaged);
const rD=p=>p.phase==='Exécution'&&!['budget','revised','engaged','invoiced'].some(k=>has(p,k));
const REGLES={A:['Engagé supérieur au budget',()=>'engagé > budget'+(PARAM.seuilEng?' + '+PARAM.seuilEng+' %':'')+', seuil réglable',rA,'alerte'],
 B:['Estimation revue au-delà du budget',()=>'estimation revue > budget + '+PARAM.seuilEst+' %, seuil réglable',rB,'alerte'],
 C:['Donnée à vérifier',()=>'budget à 0 € avec une estimation, ou facturé > engagé',rC,'verif'],
 D:['En exécution sans aucun montant',()=>'aucun des quatre montants renseigné',rD,'info']};
const phI=p=>PHASES.indexOf(p.phase)+1;
/* échéance : même clé calendaire que le planning de l'équipe B (rien d'estimé) */
const qOf=d=>Math.floor((+d.slice(5,7)-1)/3)+1;
const qFinTxt=d=>{const y=+d.slice(0,4),q=qOf(d),m=q*3,j=new Date(Date.UTC(y,m,0)).getUTCDate();return String(j).padStart(2,'0')+'/'+String(m).padStart(2,'0')+'/'+y;};
function echeance(p){const t=DATES[p.id];if(!t)return 'Sans dates';if(!t.fin)return 'Fin non renseignée';if(t.fin<AUJ)return 'Fin dépassée';
 if(t.fin.slice(0,4)===AUJ.slice(0,4)&&qOf(t.fin)===qOf(AUJ))return 'Fin d\'ici au '+qFinTxt(AUJ);return 'Fin en T'+qOf(t.fin)+' '+t.fin.slice(0,4);}
/* icônes : grille 24, trait 1,5 */
const ICO={recherche:'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5',soleil:'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
 theme:'M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z',menu:'M4 7h16M4 12h16M4 17h16',fermer:'M6 6l12 12M18 6 6 18',retour:'M19 12H5M11 6l-6 6 6 6',
 exporter:'M12 15V4M8 8l4-4 4 4M5 14v6h14v-6',alerte:'M12 4 3 20h18zM12 10v4M12 17v.5',verif:'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM9.6 9.4a2.5 2.5 0 1 1 3.4 2.4c-.6.3-1 .8-1 1.4v.6M12 17v.5',
 reglages:'M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1M15 4v4M9 10v4M17 16v4',suiv:'M9 6l6 6-6 6',prec:'M15 6l-6 6 6 6',bas:'M6 9l6 6 6-6',
 modifier:'M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4',trombone:'M19.5 11.5l-7.3 7.3a4.6 4.6 0 0 1-6.5-6.5l7.6-7.6a3 3 0 0 1 4.3 4.3l-7.4 7.4a1.5 1.5 0 0 1-2.1-2.1l6.8-6.8',
 fichier:'M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6',verrou:'M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3',info:'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8v.5',
 journal:'M6 3h12v18H6zM9 8h6M9 12h6M9 16h3',actualiser:'M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5',calendrier:'M4 6h16v14H4zM4 10h16M8 3v5M16 3v5',
 valider:'M5 12.5l4.5 4.5L19 7',pdf:'M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6',attente:'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2',lien:'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6',copier:'M8 8h12v12H8zM4 16V4h12'};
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
/* crans de phase : même dessin que le planning de l'équipe B (4 × 7 × 8 px, pas de 10, AccentTexte allumé, TraitFort éteint) */
function jauge(i){let h='<svg width="37" height="8" viewBox="0 0 37 8" role="img" aria-label="Phase '+PHASES[i-1]+', '+i+' sur 4">';
 for(let k=0;k<4;k++)h+='<rect x="'+(k*10)+'" y="0" width="7" height="8" fill="var('+(k<i?'--AT':'--TraitFort')+')"/>';return h+'</svg>';}
/* --------------------------------------------------------------------------- état */
const Q=new URLSearchParams(location.search);
const S={depot:Q.has('depot'),phase:Q.get('phase')||'',site:Q.get('site')||'',bassin:Q.get('bassin')||'',regle:Q.get('regle')||'',projet:Q.get('projet')||'',maj:Q.has('maj'),
 fictif:Q.has('fictif'),role:Q.get('role')||'encodeur',etat:Q.get('etat')||'',mesure:Q.get('mesure')||'engaged',ecran:Q.get('ecran')||'',
 groupe:Q.get('groupe')||'signaux',onglet:Q.get('onglet')||(Q.get('depuis')==='planning'?'dates':'journal'),depuis:Q.get('depuis')||'',
 exp:Q.get('export')||'',expOuvert:Q.has('export')};
if(Q.has('clair'))document.body.classList.add('clair');
/* filtres du planning à l'arrivée, rendus tels quels au retour (B : &pl=site:KEN;phase:Projet) ; jamais déduits du projet */
S.pl=Q.get('pl')||'';
/* locSiteMarque : l'hôpital du projet ouvert hors d'une portée choisie ; il se marque à gauche, sans filtrer (gProj intact) */
const siteMarque=()=>{if(!S.projet||S.site||S.bassin||S.regle)return '';const p=P.find(x=>x.id===S.projet);return p?p.site:'';};
const base=()=>P.filter(p=>!S.phase||p.phase===S.phase);
function portee(){const B=base();
 if(S.site)return{t:SITES[S.site],m:S.site+(S.site==='HEL'?' · hors bassin':' · '+(P.find(p=>p.site===S.site).city))+' · Bassin '+(P.find(p=>p.site===S.site).basin),r:B.filter(p=>p.site===S.site),multi:false,dos:SITES[S.site]};
 if(S.bassin)return{t:'Bassin '+S.bassin,m:ORDRE[S.bassin].length+' hôpitaux',r:B.filter(p=>p.basin===S.bassin),multi:true,dos:'Bassin '+S.bassin};
 if(S.regle){const R=REGLES[S.regle];return{t:S.regle+' · '+R[0],m:R[1](),r:B.filter(R[2]),multi:true,dos:'Points d\'attention'};}
 return null;}
function fil(){const f=['Projets'];
 if(S.ecran==='parametres')f.push('Paramètres du module');
 else if(S.projet&&S.depuis==='planning'){f.push('Planning');f.push(S.projet);}
 else{const po=portee();if(!po)f.push('Pilotage par hôpital');else{f.push('Pilotage');f.push(po.dos);}if(S.projet)f.push(S.projet);}
 return f;}
function chrome(){const clair=document.body.classList.contains('clair');
 const f=fil();
 $('hd').innerHTML='<div class="marque"><svg width="30" height="24" viewBox="0 0 34 28" aria-hidden="true"><path d="M2 14h22M13 3v22M30 3v22" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/></svg>MIHA</div><div class="msep"></div>'+
  '<div class="metier">'+emb(EMB[5],'#FFFFFF','#E39A4B',28)+'</div><nav id="fil" aria-label="Fil d\'Ariane">'+f.map((t,i)=>(i?COTE:'')+(i===f.length-1?'<b>'+esc(t)+'</b>':'<span>'+esc(t)+'</span>')).join('')+'</nav>'+
  '<div id="aller" role="search">'+ic('recherche','#4A6166')+'Aller à : n° projet, N° FM, intitulé, site</div>'+
  '<button id="theme">'+ic(clair?'theme':'soleil','#FFFFFF')+(clair?'Thème sombre':'Thème clair')+'</button>';
 $('theme').onclick=()=>{document.body.classList.toggle('clair');tout();};
 const tr=css('--Encre2'),ch=css('--Chaud'),on=css('--AT');
 let h='<button class="it" style="top:8px" aria-label="Ouvrir le menu">'+ic('menu',tr,22)+'</button><div class="rs" style="top:60px"></div>';
 EMB.forEach((e,i)=>{h+='<button class="it'+(e[0]==='projets'?' on':'')+'" style="top:'+(64+i*48)+'px" aria-label="'+e[1]+'"'+(e[0]==='projets'?' aria-current="page"':'')+'>'+emb(e,e[0]==='projets'?on:tr,ch,22)+'</button>';});
 h+='<div class="rs" style="top:'+(64+6*48+2)+'px"></div>';
 BAS.forEach((e,i)=>{h+='<button class="it" style="top:'+(64+6*48+4+i*48)+'px" aria-label="'+e[1]+'">'+emb([0,0,e[2]],tr,ch,22)+'</button>';});
 $('rail').innerHTML=h;}
function toast(t){const e=$('toast');e.textContent=t;e.style.display='block';clearTimeout(toast.h);toast.h=setTimeout(()=>e.style.display='none',2600);}
function nav(o){
 /* le focus clavier reste sur l'élément activé après le nouveau rendu (WCAG 2.4.3) ; ouvrir un projet place le focus sur le retour */
 const ae=document.activeElement,k=ae&&ae.closest?ae.closest('[data-s],[data-b],[data-t],[data-p],[data-r],[data-g],[data-o]'):null;
 const sel=k?['s','b','t','p','r','g','o'].map(x=>k.dataset[x]!=null?'[data-'+x+'="'+k.dataset[x]+'"]':'').join(''):'';
 Object.assign(S,o);tout();
 const cible=(o.projet||'maj' in o||'depot' in o)&&$('bret')?$('bret'):sel?document.querySelector(sel):null;if(cible)cible.focus();}
/* le planning de l'équipe B reçoit la même portée (gProj partagé) */
/* retour depuis une vue projet ouverte par le planning : exactement les filtres d'arrivée */
function retourPlanning(){const q=[];
 for(const kv of S.pl.split(';').filter(x=>x)){const i=kv.indexOf(':');q.push(i<0?kv:kv.slice(0,i)+'='+encodeURIComponent(kv.slice(i+1)));}
 if(document.body.classList.contains('clair')&&!q.includes('clair'))q.push('clair');if(S.role==='direction'&&!q.some(x=>x.startsWith('role=')))q.push('role=direction');
 location.href='../B/planning.html'+(q.length?'?'+q.join('&'):'');}
/* onglet Planning de la barre de vues : même portée que le pilotage (gProj partagé, choisi par l'utilisateur) */
function versPlanning(){const q=[];if(S.site)q.push('site='+S.site);if(S.bassin)q.push('bassin='+S.bassin);if(S.phase)q.push('phase='+encodeURIComponent(S.phase));if(document.body.classList.contains('clair'))q.push('clair');
 location.href='../B/planning.html'+(q.length?'?'+q.join('&'):'');}
/* --------------------------------------------------------------------------- en-tête du module et export unique */
const EXP={'':['exporter','Exporter le classeur','--Encre'],cours:['attente','Export en cours · 3/6','--Encre'],pret:['valider','Classeur prêt','--AT'],verifier:['alerte','Classeur à vérifier','--Alerte'],erreur:['alerte','Export en erreur','--Danger']};
function tete(){
 const B=base();
 $('sous').textContent=S.etat==='chargement'?'lecture de la Liste des projets…':(S.phase?B.length+' projets en '+S.phase:'119 projets en cours')+' · suivi budgétaire au 08/12/2026 · montants TVAC';
 const V=[['Pilotage',1],['Atlas'],['Planning'],...(S.role==='encodeur'?[['File de travail']]:[])];
 $('vues').innerHTML=V.map(([t,o])=>'<button class="'+(o?'on':'')+'"'+(o?' aria-current="page"':'')+' data-v="'+t+'">'+t+'</button>').join('');
 $('vues').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;if(b.dataset.v==='Planning')versPlanning();else if(b.dataset.v!=='Pilotage')toast('Ouvre la vue '+b.dataset.v+' du module, même portée');};
 const x=EXP[S.exp];
 $('bexp').innerHTML=ic(x[0],css(x[2]))+x[1];$('bexp').setAttribute('aria-expanded',S.expOuvert);
 $('bexp').onclick=()=>nav({expOuvert:!S.expOuvert});
 $('bpar').innerHTML=ic('reglages',css('--Encre'),20);
 $('bpar').onclick=()=>nav({ecran:'parametres',expOuvert:false});
 $('fph').innerHTML='<span class="lb">Phase</span>'+[['','Toutes',P.length],...PHASES.map(x=>[x,x,P.filter(p=>p.phase===x).length])].map(([v,t,n])=>
  '<button role="tab" aria-selected="'+(S.phase===v)+'" class="'+(S.phase===v?'on':'')+'" data-p="'+v+'">'+t+(S.etat==='chargement'?'':' <i>'+n+'</i>')+'</button>').join('');
 $('fph').onclick=e=>{const b=e.target.closest('button');if(b)nav({phase:b.dataset.p});};
 exporter();
}
function exporter(){
 const e=$('pexp');if(!S.expOuvert){e.style.display='none';return;}
 e.style.display='block';
 const pied='<div class="note" style="margin-top:12px">Un seul classeur : tout le groupe, A4 imprimable, page de garde, mise en page Helora. Les données se corrigent dans MIHA, pas dans le classeur.</div>';
 let h='<div class="pxh"><h3>'+(S.exp?EXP[S.exp][1]:'Exporter le classeur')+'</h3><button class="xbtn" id="bxe" style="top:6px;right:6px" aria-label="Fermer">'+ic('fermer',css('--Encre2'),16)+'</button></div><div class="pxb">';
 if(!S.exp)h+='<p>Projets en cours, '+P.length+' projets, suivi budgétaire au 08/12/2026. Un classeur Excel et son PDF, à votre nom.</p><label class="chk"><span class="cb"></span>M\'envoyer le lien par mail</label><div class="pxa"><button class="btn prim" id="blance">'+ic('exporter',css('--SurAccent'))+'Lancer l\'export</button></div>'+pied;
 if(S.exp==='cours')h+='<div class="barx"><i style="width:50%"></i></div><p><b>Étape 3/6</b> · remplissage du classeur · lancé par Anand Reckem</p><p class="mut">Vous pouvez continuer à travailler : le lien s\'affichera ici et dans le Journal des exports.</p>';
 if(S.exp==='pret')h+='<p class="ic">'+ic('valider',css('--AT'),16)+'Contrôle réussi : les 23 indicateurs sont identiques.</p>'+
  '<a class="fic" href="#">'+ic('fichier',css('--AT'),18)+'<span><b>Classeur Excel</b><br><span class="mut">Projets_HELORA_2026-12-09_1942_e12.xlsx</span></span>'+ic('lien',css('--Encre2'),16)+'</a>'+
  '<a class="fic" href="#">'+ic('pdf',css('--AT'),18)+'<span><b>PDF du même classeur</b><br><span class="mut">Projets_HELORA_2026-12-09_1942_e12.pdf</span></span>'+ic('lien',css('--Encre2'),16)+'</a>'+
  '<p class="mut">Lancé par Anand Reckem, dont le nom figure sur la page de garde. Rangés dans Exports MIHA › Exports › 2026.</p><div class="pxa"><button class="btn">'+ic('copier',css('--Encre'))+'Copier les liens</button></div>';
 if(S.exp==='verifier')h+='<p>Le classeur est produit, mais son contrôle trouve un écart avec MIHA sur au moins un des 23 indicateurs.</p><p class="mut">Ni le classeur ni le PDF ne sont envoyés par mail. La page Méthode du classeur marque l\'indicateur concerné « ÉCART ».</p><div class="pxa"><button class="btn prim">'+ic('lien',css('--SurAccent'))+'Ouvrir la page Méthode</button><button class="btn">'+ic('actualiser',css('--Encre'))+'Relancer l\'export</button></div>';
 if(S.exp==='erreur')h+='<p>L\'export n\'a pas abouti : le flux n\'a pas pu démarrer.</p><p class="mut">Rien n\'a été diffusé et aucun fichier partiel n\'est gardé. Le message complet est dans le Journal des exports.</p><div class="pxa"><button class="btn prim">'+ic('actualiser',css('--SurAccent'))+'Réessayer</button></div>';
 e.innerHTML=h+'</div>';
 $('bxe').onclick=()=>nav({expOuvert:false});
 const bl=$('blance');if(bl)bl.onclick=()=>nav({exp:'cours'});
}
/* --------------------------------------------------------------------------- tableau des hôpitaux (4 colonnes) */
function cellRatio(r){
 const nc='<div class="l1 num vide" style="font-size:12.5px">non calculable</div><div class="l2 num">0 comparable</div>';
 if(S.mesure==='revised'){const e=ecart(r);if(!e.n)return nc;return '<div class="l1 num">'+sg(e.d)+'</div><div class="l2 num">sur '+e.n+'</div>';}
 const t=taux(r,S.mesure);if(!t.n)return nc;
 return '<div class="l1 num"><span class="meter"><i class="'+(t.t>1?'trop':'')+'" style="width:'+(Math.min(t.t,1)*36).toFixed(1)+'px"></i></span>'+pc(t.t)+'</div><div class="l2 num">sur '+t.n+'</div>';}
function ligneHop(nom,sous,r,cls,attr,sel,mq){
 if(S.etat==='chargement')return '<div class="hr g '+cls+'" '+attr+' aria-busy="true"><div><div class="l1">'+nom+'</div><div class="l2">'+sous+'</div></div><div class="nb mut" style="font-weight:400">…</div><div class="l1 num mut">…</div><div class="l1 num mut">…</div></div>';
 const N=r.length,b=agg(r,'budget');
 return '<button class="hr g '+cls+(sel?' on':'')+(mq?' mq':'')+(N?'':' zero')+'" '+attr+' aria-pressed="'+(!!sel)+'"'+(mq?' aria-current="location"':'')+' aria-label="'+esc(nom)+', '+N+' projets'+(mq?', hôpital du projet ouvert':'')+'">'+
  '<div><div class="l1">'+nom+'</div><div class="l2">'+sous+'</div></div><div class="nb">'+N+'</div>'+
  '<div>'+(b.n?'<div class="l1 num">'+M(b.s)+'</div>':'<div class="l1 num vide" style="font-size:12.5px">non renseigné</div>')+'<div class="l2 num">'+b.n+'/'+N+'</div></div>'+
  '<div>'+cellRatio(r)+'</div></button>';}
function hop(){
 const B=base();
 let h='<div class="g th" role="row"><div>Hôpital</div><div class="num">Projets</div><div class="num">Budget TVAC<br>renseignés n/N</div>'+
  '<div><button class="hdrsel" id="bmes" aria-label="Changer la colonne comparée au budget">'+MESURES[S.mesure][0]+ic('bas',css('--Encre2'),14)+'</button><div class="num" style="font-size:12px">sur n comparables</div></div></div>';
 for(const bs of ['Est','Ouest']){const rb=B.filter(p=>p.basin===bs);
  h+=ligneHop('Bassin '+bs,ORDRE[bs].length+' hôpitaux',rb,'bs','data-b="'+bs+'"',S.bassin===bs);
  for(const s of ORDRE[bs]){const r=rb.filter(p=>p.site===s);h+=ligneHop(SITES[s],s+' · '+P.find(p=>p.site===s).city,r,'','data-s="'+s+'"',S.site===s,siteMarque()===s);}}
 h+=ligneHop(SITES.HEL,'HEL · hors bassin',B.filter(p=>p.site==='HEL'),'','data-s="HEL" style="height:40px"',S.site==='HEL',siteMarque()==='HEL');
 h+=ligneHop('Total HELORA','9 hôpitaux',B,'tt','data-t="1"',!S.site&&!S.bassin&&!S.regle&&!siteMarque());
 $('hop').innerHTML=h;
 $('hop').onclick=e=>{if(e.target.closest('#bmes')){const o=['engaged','invoiced','revised'];nav({mesure:o[(o.indexOf(S.mesure)+1)%3]});return;}
  const t=e.target.closest('.hr');if(!t||S.etat)return;
  if(t.dataset.s)nav({site:S.site===t.dataset.s?'':t.dataset.s,bassin:'',regle:'',projet:'',maj:false,depuis:''});
  else if(t.dataset.b)nav({bassin:S.bassin===t.dataset.b?'':t.dataset.b,site:'',regle:'',projet:'',maj:false,depuis:''});
  else nav({site:'',bassin:'',regle:'',projet:'',maj:false,depuis:''});};
}
/* --------------------------------------------------------------------------- panneau de droite : groupe */
function groupe(){
 if(S.etat==='chargement'){$('droite').innerHTML='<div class="dh"><h2>Groupe HELORA</h2><div class="meta">lecture de la Liste des projets</div></div><div class="zone" style="top:84px"><div style="height:3px;background:var(--Trait);position:relative;overflow:hidden"><i style="position:absolute;left:0;top:0;height:3px;width:38%;background:var(--AT)"></i></div><p class="note" style="margin-top:12px">Les chiffres s\'affichent quand toutes les lignes « Projet » sont lues (un seul chargement à l\'entrée du module). Aucun total partiel n\'est montré pendant la lecture.</p></div>';return;}
 const B=base(),N=B.length;
 let h='<div class="dh"><h2>Groupe HELORA</h2><div class="meta">'+N+' projets'+(S.phase?' en '+S.phase:' en cours')+' · 9 hôpitaux · cliquez sur un hôpital ou un bassin pour voir ses projets</div></div>';
 h+='<div class="zone" style="top:78px"><div class="zt"><h3>Où en sont les projets</h3><span>phase actuelle · cliquez pour filtrer</span></div><div class="ph4">'+
  PHASES.map((ph,i)=>{const n=P.filter(p=>p.phase===ph).length;return '<button data-p="'+ph+'" class="'+(S.phase===ph?'on':'')+(S.phase&&S.phase!==ph?' dim':'')+'" aria-label="'+ph+' : '+n+' projets">'+jauge(i+1)+'<span><b>'+n+'</b>'+ph+'</span></button>';}).join('')+'</div></div>';
 const rows=[['budget','Budget TVAC'],['revised','Estimation revue'],['engaged','Engagé'],['invoiced','Facturé']];
 h+='<div class="zone" style="top:178px"><div class="zt"><h3>Montants TVAC</h3><span>somme des seuls montants renseignés</span></div>'+
  '<div class="mt h"><div>Montant</div><div style="text-align:right">Somme</div><div>Renseignés</div><div>Rapport au budget, si les deux existent</div></div>';
 for(const [k,t] of rows){const a=agg(B,k);let rap='<span class="mut">montant de référence</span>';
  if(k==='revised'){const e=ecart(B);rap=e.n?'écart <b>'+sg(e.d)+'</b> <span class="mut">sur '+e.n+' projets</span>':'<span class="vide">non calculable</span>';}
  if(k==='engaged'||k==='invoiced'){const t2=taux(B,k);rap=t2.n?'<b>'+pc(t2.t)+'</b> <span class="mut">du budget, sur '+t2.n+' projets</span>':'<span class="vide">non calculable</span>';}
  h+='<div class="mt r"><div>'+t+'</div><div class="s">'+(a.n?M(a.s):'<span class="vide">non renseigné</span>')+'</div><div class="cov"><span class="bar"><i style="width:'+(N?a.n/N*84:0).toFixed(1)+'px"></i></span>'+a.n+'/'+N+'</div><div>'+rap+'</div></div>';}
 h+='</div>';
 h+='<div class="zone" style="top:380px"><div class="zt"><h3>Points d\'attention</h3><span>règles A à D, comme dans le classeur ; un projet peut relever de plusieurs règles</span></div>'+
  Object.entries(REGLES).map(([k,R],i)=>'<button class="rg" data-r="'+k+'"'+(i===3?' style="border-bottom:0"':'')+'><span class="lt">'+k+'</span><div><div class="t">'+R[0]+'</div><div class="d">'+R[1]()+'</div></div><div class="c">'+B.filter(R[2]).length+'</div>'+ic('suiv',css('--Encre2'),16)+'</button>').join('')+'</div>';
 h+='<div class="zone note" style="top:572px">Journal des modifications : 0 ligne réelle, 2 lignes fictives exclues des calculs.</div>';
 $('droite').innerHTML=h;
 $('droite').onclick=e=>{const b=e.target.closest('[data-p]');if(b){nav({phase:S.phase===b.dataset.p?'':b.dataset.p});return;}
  const r=e.target.closest('[data-r]');if(r)nav({regle:r.dataset.r,site:'',bassin:''});};
}
/* --------------------------------------------------------------------------- panneau de droite : projets d'une portée */
function trier(r){const o=[];for(const ph of PHASES){const g=r.filter(p=>p.phase===ph).sort((a,b)=>(b.budget??-1)-(a.budget??-1)||a.id.localeCompare(b.id));if(g.length)o.push([ph,g]);}return o;}
function cols(multi){return multi?'grid-template-columns:37px 52px 40px 1fr 96px 96px 22px':'grid-template-columns:37px 52px 1fr 104px 104px 22px';}
function signal(p){const l=Object.entries(REGLES).filter(([k,R])=>k!=='D'&&R[2](p)).map(([k])=>k);if(!l.length)return ['',''];
 const t=l.map(k=>k+' · '+REGLES[k][0]).join(' ; ');return [l.includes('A')||l.includes('B')?ic('alerte',css('--Alerte'),16):ic('verif',css('--Encre2'),16),t];}
function liste(){
 const po=portee(),r=po.r,N=r.length,m=S.mesure;
 const a=k=>{const x=agg(r,k);return x.n?M(x.s)+'<small>'+x.n+'/'+N+'</small>':'<span class="vide" style="font-size:14px">non renseigné</span><small>0/'+N+'</small>';};
 let h='<div class="dh"><h2>'+esc(po.t)+'</h2><div class="meta">'+esc(po.m)+' · '+N+' projet'+(N>1?'s':'')+(S.phase?' en '+S.phase:'')+'</div>'+
  '<button class="xbtn" id="bx" aria-label="Fermer et revenir au groupe" title="Revenir au groupe">'+ic('fermer',css('--Encre2'),18)+'</button></div>';
 h+='<div class="sum4">'+[['budget','Budget TVAC'],['revised','Estimation revue'],['engaged','Engagé'],['invoiced','Facturé']].map(([k,t])=>'<div><div class="k">'+t+'</div><div class="v">'+a(k)+'</div></div>').join('')+'</div>';
 h+='<div class="lh pg" style="'+cols(po.multi)+'"><div>Phase</div><div>N°</div>'+(po.multi?'<div>Site</div>':'')+'<div>Intitulé · groupés par phase, budget décroissant</div><div class="num">Budget TVAC</div><div class="num">'+MESURES[m][1]+'</div><div></div></div>';
 h+='<div class="lst" id="lst" role="list">';
 if(!N)h+='<div class="vid">Aucun projet'+(S.phase?' en '+S.phase:'')+' pour cette portée.</div>';
 for(const [ph,g] of trier(r)){const i=PHASES.indexOf(ph)+1;
  h+='<div class="grp" role="presentation">'+jauge(i)+'<b>'+ph+'</b><span>'+g.length+' projet'+(g.length>1?'s':'')+'</span></div>';
  for(const p of g){const [sig,sigt]=signal(p);
   h+='<button class="pr pg" role="listitem" style="'+cols(po.multi)+'" data-id="'+p.id+'" aria-label="'+p.id+' '+esc(p.title)+', '+ph+'" title="'+esc(p.title)+'">'+jauge(i)+'<div class="id">'+p.id+'</div>'+(po.multi?'<div class="id">'+p.site+'</div>':'')+
    '<div class="ti">'+esc(p.title)+'</div><div class="num">'+(has(p,'budget')?M(p.budget):VIDE)+'</div><div class="num">'+(has(p,m)?M(p[m]):VIDE)+'</div><div title="'+sigt+'">'+sig+'</div></button>';}}
 h+='</div>';
 $('droite').innerHTML=h;
 $('bx').onclick=()=>nav({site:'',bassin:'',regle:''});
 $('lst').onclick=e=>{const b=e.target.closest('[data-id]');if(b)nav({projet:b.dataset.id,maj:false});};
}
/* --------------------------------------------------------------------------- vue projet */
const dfr=d=>d?d.slice(8,10)+'/'+d.slice(5,7)+'/'+d.slice(0,4):null;
/* une mise à jour = les changements enregistrés en un clic ; en SharePoint, un même numéro relie ses lignes de journal et son justificatif */
function misesAJour(J){const G=[];for(const j of J){const k=j.fictif?'fictif-'+j.date_fichier:j.mise_a_jour;let g=G.find(x=>x.k===k);if(!g){g={k,fictif:j.fictif,lignes:[],j};G.push(g);}g.lignes.push(j);}return G;}
function vueProjet(){
 const p=P.find(x=>x.id===S.projet),po=portee(),dePl=S.depuis==='planning';
 const L=po&&!dePl?trier(po.r).flatMap(x=>x[1]):[p],ix=L.findIndex(x=>x.id===p.id);
 const i=phI(p),dt=DATES[p.id]||{},su=SUIVI[p.id];
 const J=JOURNAL.filter(j=>j.projet===p.id),Jr=J.filter(j=>!j.fictif),Jf=J.filter(j=>j.fictif);
 const sigs=Object.entries(REGLES).filter(([k,R])=>R[2](p)).map(([k,R])=>k+' · '+R[0]);
 let h='<div class="vp" role="region" aria-label="Projet '+p.id+'"><div class="vbar"><button class="lien" id="bret">'+ic('prec',css('--Encre'),16)+(dePl?'Planning':po?esc(po.dos)+' · '+po.r.length+' projets':'Retour')+'</button>'+
  (po&&!dePl?'<div class="pn">'+(ix+1)+' / '+L.length+'<button id="bprec" aria-label="Projet précédent">'+ic('prec',css('--Encre'),16)+'</button><button id="bsuiv" aria-label="Projet suivant">'+ic('suiv',css('--Encre'),16)+'</button></div>':'')+'</div>';
 h+='<div class="idt"><div class="no">Projet '+p.id+'</div><h2 title="'+esc(p.title)+'">'+esc(p.title)+'</h2><div class="chips">'+
  '<span>'+jauge(i)+'<b>'+p.phase+'</b></span><span>N° FM <b>'+esc(p.fm||'vide')+'</b>'+(!p.fm||/X/.test(p.fm)?' <span class="bdg n">provisoire</span>':'')+'</span>'+
  '<span>'+SITES[p.site]+' · '+(p.city||'hors carte')+' · Bassin '+p.basin+'</span></div></div>';
 h+='<div class="m4">'+['budget','revised','engaged','invoiced'].map(k=>'<div><div class="k">'+MT[k]+'</div>'+(has(p,k)?'<div class="v">'+eur(p[k])+'</div><div class="e"><i class="etat ok"></i>renseigné</div>':'<div class="v vide">vide</div><div class="e"><i class="etat non"></i>non renseigné</div>')+'</div>').join('')+'</div>';
 const nc='<span class="vide">non calculable</span>';
 h+='<div class="rap"><span>Engagé / budget '+(p.budget>0&&has(p,'engaged')?'<b>'+pc(p.engaged/p.budget)+'</b>':nc)+'</span><span>Facturé / budget '+(p.budget>0&&has(p,'invoiced')?'<b>'+pc(p.invoiced/p.budget)+'</b>':nc)+'</span><span>Écart estimation − budget '+(p.budget>0&&has(p,'revised')?'<b>'+sg(p.revised-p.budget)+'</b>':nc)+'</span></div>';
 h+='<div class="tabs2" role="tablist"><button role="tab" class="'+(S.onglet==='journal'?'on':'')+'" data-o="journal">'+ic('journal',css('--Encre2'),16)+'Journal <i>'+Jr.length+'</i></button>'+
  '<button role="tab" class="'+(S.onglet==='justif'?'on':'')+'" data-o="justif">'+ic('trombone',css('--Encre2'),16)+'Justificatifs <i>0</i></button>'+
  '<button role="tab" class="'+(S.onglet==='dates'?'on':'')+'" data-o="dates">'+ic('calendrier',css('--Encre2'),16)+'Dates et suivi</button>'+
  (S.onglet==='journal'&&Jf.length?'<div class="dr"><span id="bfic" role="switch" aria-checked="'+S.fictif+'" style="display:flex;align-items:center;gap:8px;cursor:pointer">Lignes fictives ('+Jf.length+')<span class="sw'+(S.fictif?' on':'')+'"></span></span></div>':'')+'</div>';
 h+='<div class="jz">';
 if(S.onglet==='justif'&&S.etat==='erreur'){
  h+='<div class="empty" role="alert">'+ic('alerte',css('--Danger'),22)+'<div><b>La bibliothèque Exports MIHA ne répond pas.</b><br><span class="mut">Les justificatifs de '+p.id+' ne peuvent pas être listés pour l\'instant. Le journal et les montants ci-dessus restent à jour.</span><br><button class="btn" style="position:static;margin-top:10px;height:32px" onclick="nav({etat:\'\'})">'+ic('actualiser',css('--Encre'),16)+'Réessayer</button></div></div>';
 }else if(S.onglet==='justif'){
  h+='<div class="empty">'+ic('trombone',css('--Encre2'),22)+'<div><b>Aucun justificatif pour ce projet.</b><br><span class="mut">Tout le monde peut en déposer un, depuis ce projet ou avec une mise à jour (demandé quand un montant monte ou baisse, jamais exigé). Il apparaîtra ici sous la mise à jour qu\'il justifie, sous la forme « Mise à jour du jj/mm/aaaa à hh:mm · n changements », avec un lien vers le fichier rangé dans Exports MIHA › Justificatifs.</span></div></div>';
 }else if(S.onglet==='dates'){
  const ech=echeance(p),dep=ech==='Fin dépassée';
  h+='<div class="dl"><div class="k">Début</div><div>'+(dt.debut?'<b>'+dfr(dt.debut)+'</b>':VIDE)+'</div>'+
   '<div class="k">Fin</div><div>'+(dt.fin?'<b'+(dep?' style="color:var(--Danger)"':'')+'>'+dfr(dt.fin)+'</b>':VIDE)+'</div>'+
   '<div class="k">Échéance (planning)</div><div style="display:flex;align-items:center;gap:8px">'+(dep?ic('alerte',css('--Danger'),16)+'<b style="color:var(--Danger)">Fin dépassée</b><span class="mut">projet toujours en cours : date à vérifier, ce n\'est pas forcément un retard</span>':'<b>'+ech+'</b>')+'</div>'+
   '<div class="k">Suivi budgétaire au</div><div>'+(su?'<b>'+dfr(su)+'</b>':'<span class="vide">jamais suivi</span>')+'</div></div>'+
   '<div class="note" style="margin-top:14px">La phase affichée est celle d\'aujourd\'hui : la liste ne contient aucune date de phase. Début et Fin se changent par « Mettre à jour » (nature « Dates du projet ») ; chaque changement est inscrit au journal.</div>';
 }else{
  const rows=S.fictif?J:Jr;
  if(!rows.length)h+='<div class="empty">'+ic('journal',css('--Encre2'),22)+'<div><b>Aucune modification réelle enregistrée pour ce projet.</b><br><span class="mut">Chaque mise à jour s\'inscrira ici, en un bloc « Mise à jour du jj/mm/aaaa à hh:mm · n changements » : sa nature, son motif, ses changements et son justificatif.'+(Jf.length?' La liste contient '+Jf.length+' ligne fictive pour ce projet : masquée, exclue des calculs.':'')+'</span></div></div>';
  for(const g of misesAJour(rows)){const j=g.j,n=g.lignes.length;
   h+='<div class="mh"><div><b>'+(g.fictif?'Ligne fictive · fichier du '+dfr(j.date_fichier):'Mise à jour du '+dfr(j.cree)+' à '+j.heure)+' · '+n+' changement'+(n>1?'s':'')+'</b>'+(g.fictif?' <span class="bdg">FICTIF</span>':'')+
    '<div class="mut">'+(j.nature?esc(j.nature):'Nature : <span class="vide">vide</span> (colonne à créer)')+' · '+esc(j.par)+'</div></div><div class="ju">'+(j.justificatif?ic('trombone',css('--AT'),16)+'<a>'+esc(j.justificatif)+'</a>':ic('trombone',css('--Encre2'),16)+'<span class="vide">sans justificatif</span>')+'</div></div>';
   for(const l of g.lignes)h+='<div class="ml"><span class="ch">'+esc(l.champ)+'</span> : <s>'+eur(l.avant)+'</s> → <b>'+eur(l.apres)+'</b><br><i class="mut">'+esc(l.motif)+'</i> <span class="mut" style="font-size:11.5px">· '+esc(l.fichier)+'</span></div>';
   if(g.fictif)h+='<div class="note" style="padding:8px 0">Exclue de tout calcul. Son « avant » ('+eur(j.avant)+') ne correspond pas à la liste, où l\'estimation revue de '+p.id+' est '+(has(p,'revised')?eur(p.revised):'vide')+'.</div>';}
 }
 h+='</div>';
 const bdep='<button class="btn" id="bdep">'+ic('trombone',css('--Encre'))+'Déposer un justificatif</button>';
 if(S.role!=='encodeur')h+='<div class="vfoot">'+bdep+'<span class="verrou" style="font-size:12px;max-width:250px;line-height:16px">'+ic('verrou',css('--Encre2'),16)+'Les montants se mettent à jour par les encodeurs du suivi budgétaire.</span><div class="r">Suivi budgétaire au <b style="color:var(--Encre)">'+(su?dfr(su):'jamais suivi')+'</b></div></div></div>';
 else h+='<div class="vfoot"><button class="btn prim" id="bmaj">'+ic('modifier',css('--SurAccent'))+'Mettre à jour</button>'+bdep+
  '<div class="r">Suivi budgétaire au <b style="color:var(--Encre)">'+(su?dfr(su):'jamais suivi')+'</b>'+(sigs.length?'<br><span style="color:var(--Alerte)">'+sigs.join(' ; ')+'</span>':'')+'</div></div></div>';
 $('droite').innerHTML=h;
 $('bret').onclick=()=>{if(dePl){retourPlanning();return;}nav({projet:'',maj:false});};
 if(po&&!dePl){$('bprec').onclick=()=>nav({projet:L[(ix-1+L.length)%L.length].id});$('bsuiv').onclick=()=>nav({projet:L[(ix+1)%L.length].id});}
 if($('bmaj'))$('bmaj').onclick=()=>nav({maj:true});
 $('bdep').onclick=()=>nav({depot:true});
 document.querySelectorAll('.tabs2 [data-o]').forEach(b=>b.onclick=()=>nav({onglet:b.dataset.o}));
 const bf=$('bfic');if(bf)bf.onclick=()=>nav({fictif:!S.fictif});
}
/* --------------------------------------------------------------------------- mise à jour (encodeur) */
function maj(){
 const p=P.find(x=>x.id===S.projet),dt=DATES[p.id]||{};
 const NAT=['Contrôle budgétaire','Révision de montant','Correction d\'encodage','Changement de phase','Dates du projet','Autre'];
 const nat=Q.get('nature')||'Contrôle budgétaire';
 let h='<div class="vp" role="form" aria-label="Mettre à jour le projet '+p.id+'"><div class="vbar"><button class="lien" id="bret">'+ic('prec',css('--Encre'),16)+'Projet '+p.id+'</button><b style="font-size:14px;margin-left:6px">Mettre à jour</b><span class="mut" style="margin-left:8px;font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:420px">'+esc(p.title)+'</span></div>';
 h+='<div class="mj">'+
  '<div style="grid-column:1/3;display:grid;grid-template-columns:300px 150px 1fr;column-gap:14px;margin-bottom:12px">'+
  '<div><div class="fl">Fichier de contrôle budgétaire</div><div class="inp">'+SUIVI_FICHIER+'<span style="margin-left:auto">'+ic('bas','#0F2A2F',14)+'</span></div></div>'+
  '<div><div class="fl">Date du fichier</div><div class="inp">08/12/2026</div></div><div><div class="fl">Date de l\'événement <em>requise</em></div><div class="inp req" style="width:170px"><span class="ph">jj/mm/aaaa</span></div></div></div>'+
  '<div style="grid-column:1/3;margin-bottom:14px"><div class="fl">Nature du changement <em>requise</em> · une seule pour toute la mise à jour</div><div class="rad" role="radiogroup" style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px">'+NAT.map(n=>'<button role="radio" aria-checked="'+(n===nat)+'" class="'+(n===nat?'on':'')+'"><span class="o"></span>'+n+'</button>').join('')+'</div></div>'+
  '<div><div class="vt h"><div>Champ</div><div style="text-align:right">Valeur actuelle</div><div>Nouvelle valeur</div></div>'+
  [['budget','Budget TVAC'],['revised','Estimation revue'],['engaged','Engagé TVAC'],['invoiced','Facturé TVAC']].map(([k,t])=>'<div class="vt"><div>'+t+'</div><div class="a">'+(has(p,k)?eur(p[k]):VIDE)+'</div><div class="inp" style="justify-content:flex-end"><span class="ph">inchangé</span></div></div>').join('')+
  '<div class="vt"><div>Phase</div><div class="a">'+p.phase+'</div><div class="inp"><span class="ph">inchangée</span><span style="margin-left:auto">'+ic('bas','#0F2A2F',14)+'</span></div></div>'+
  '<div class="vt"><div>Début</div><div class="a">'+(dt.debut?dfr(dt.debut):VIDE)+'</div><div class="inp"><span class="ph">jj/mm/aaaa</span></div></div>'+
  '<div class="vt" style="border-bottom:0"><div>Fin</div><div class="a">'+(dt.fin?dfr(dt.fin):VIDE)+'</div><div class="inp"><span class="ph">jj/mm/aaaa</span></div></div>'+
  '</div><div>'+
  '<div class="blk"><div class="fl">Motif <em>requis</em></div><div class="inp req" style="height:62px;align-items:flex-start;padding-top:7px"><span class="ph">Pourquoi ce changement ?</span></div></div>'+
  '<div class="blk"><div class="fl">Justificatif · demandé si un montant monte ou baisse, jamais exigé</div><div class="drop">'+ic('trombone',css('--Encre2'),20)+'<div>Déposer un fichier ou <u>parcourir</u><br><span class="mut">Il sera rattaché à cette mise à jour, donc à tous ses changements.</span></div></div></div>'+
  '<div class="note">L\'« avant » est relu dans la liste au moment d\'enregistrer. Un vide reste vide : il n\'est jamais écrit 0 €.</div>'+
  '</div></div>';
 h+='<div class="vfoot"><div style="font-size:12.5px;line-height:17px"><b>0 changement</b><br><span style="color:var(--Danger)">Manque : date de l\'événement, motif, une nouvelle valeur</span></div>'+
  '<div style="margin-left:auto;display:flex;gap:10px"><button class="btn" id="bann" style="position:static">Annuler</button><button class="btn prim off" style="position:static" aria-disabled="true">Enregistrer</button></div></div></div>';
 $('droite').innerHTML=h;
 $('bret').onclick=()=>nav({maj:false});$('bann').onclick=()=>nav({maj:false});
}
/* --------------------------------------------------------------------------- dépôt d'un justificatif (tout le monde) */
function depot(){
 const p=P.find(x=>x.id===S.projet);
 const MJ=misesAJour(JOURNAL.filter(j=>j.projet===p.id&&!j.fictif));
 let h='<div class="vp" role="form" aria-label="Déposer un justificatif pour le projet '+p.id+'"><div class="vbar"><button class="lien" id="bret">'+ic('prec',css('--Encre'),16)+'Projet '+p.id+'</button><b style="font-size:14px;margin-left:6px">Déposer un justificatif</b><span class="mut" style="margin-left:8px;font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:400px">'+esc(p.title)+'</span></div>';
 h+='<div class="dep"><div class="drop" style="height:96px">'+ic('trombone',css('--Encre2'),22)+'<div>Déposer un fichier ou <u>parcourir</u><br><span class="mut">devis, avenant, facture, courrier : tout document qui explique un montant</span></div></div>'+
  '<div class="blk" style="margin-top:16px"><div class="fl">Rattacher à</div><div class="ro" style="margin-top:4px">'+
  '<label><span class="o on"></span><span><b>Ce projet</b>, sans mise à jour précise</span></label>'+
  (MJ.length?MJ.map(g=>'<label><span class="o"></span><span>Mise à jour du '+dfr(g.j.cree)+' à '+g.j.heure+' · '+g.lignes.length+' changements</span></label>').join(''):'<label style="color:var(--Encre2)"><span class="o" style="opacity:.4"></span><span>Une mise à jour du projet : aucune enregistrée pour l\'instant</span></label>')+'</div></div>'+
  '<div class="blk"><div class="fl">Description (facultative)</div><div class="inp" style="height:50px;align-items:flex-start;padding-top:7px"><span class="ph">Ce que montre ce document</span></div></div>'+
  '<div class="note">Déposer un justificatif ne change aucun montant et n\'écrit rien au journal. Le fichier est rangé dans Exports MIHA › Justificatifs, avec le n° du projet et votre nom.</div></div>';
 h+='<div class="vfoot"><span class="mut" style="font-size:12.5px">Aucun fichier choisi</span><div style="margin-left:auto;display:flex;gap:10px"><button class="btn" id="bann" style="position:static">Annuler</button><button class="btn prim off" style="position:static" aria-disabled="true">Déposer</button></div></div></div>';
 $('droite').innerHTML=h;
 $('bret').onclick=()=>nav({depot:false});$('bann').onclick=()=>nav({depot:false});
}
/* --------------------------------------------------------------------------- paramètres du module */
function parametres(){
 const comp=P.filter(p=>p.budget>0&&has(p,'revised')),compE=P.filter(p=>p.budget>0&&has(p,'engaged'));
 const nFE=P.filter(p=>has(p,'invoiced')&&has(p,'engaged')&&p.invoiced>p.engaged),nB0=P.filter(p=>p.budget===0&&has(p,'revised'));
 const nSans=P.filter(p=>!SUIVI[p.id]).length;
 const dts=Object.values(DATES),d0=dts.map(d=>d.debut).sort()[0],d1=[...dts.map(d=>d.fin).filter(x=>x),AUJ].sort().slice(-1)[0];
 const qDeb=d=>'01/'+String(qOf(d)*3-2).padStart(2,'0')+'/'+d.slice(0,4);
 const adm=S.role==='admin';
 const G=[['signaux','Points d\'attention',4],['suivi','Suivi et planning',2],['journal','Journal et justificatifs',4],['calculs','Périmètre et calculs',3]];
 const dft=t=>'<div class="dft">'+t+'</div>';
 const champ=(v,u,dis)=>'<div class="unit"><div class="inp'+(dis||!adm?' dis':'')+'">'+v+'</div><span>'+u+'</span></div>';
 const lock='<span class="verrou">'+ic('verrou',css('--Encre2'),16)+'règle fixe</span>';
 const L=k=>'<span class="lt">'+k+'</span>';
 let c='';
 if(S.groupe==='signaux'){
  c+='<div class="pa"><div><h3>'+L('A')+'Engagé supérieur au budget</h3><div class="ex">Signalé quand engagé > budget × (1 + seuil). Avec 0 %, tout dépassement est signalé.</div>'+
   '<div class="ef">'+ic('alerte',css('--Alerte'),16)+'Avec '+PARAM.seuilEng+' % aujourd\'hui : <b>'+P.filter(rA).length+' projets</b> sur '+compE.length+' comparables</div></div><div class="ctl">'+champ(PARAM.seuilEng,'%')+dft('par défaut : 0 %')+'</div></div>';
  c+='<div class="pa"><div><h3>'+L('B')+'Estimation revue au-delà du budget</h3><div class="ex">Signalé quand estimation revue > budget × (1 + seuil), si les deux montants existent et que le budget dépasse 0 €.</div>'+
   '<div class="ef">'+ic('alerte',css('--Alerte'),16)+'Avec '+PARAM.seuilEst+' % aujourd\'hui : <b>'+P.filter(rB).length+' projets</b> sur '+comp.length+' comparables</div></div><div class="ctl">'+champ(PARAM.seuilEst,'%')+dft('par défaut : 10 %')+'</div></div>';
  c+='<div class="pa"><div><h3>'+L('C')+'Donnée à vérifier</h3><div class="ex">Budget à 0 € avec une estimation : toujours, sans interprétation (règle fixe). Facturé supérieur à l\'engagé : réglable.</div>'+
   '<div class="ef">'+ic('verif',css('--Encre2'),16)+'Aujourd\'hui : <b>'+nB0.length+'</b> budget à 0 € ('+nB0.map(p=>p.id).join(', ')+') et <b>'+nFE.length+'</b> facturé > engagé ('+nFE.map(p=>p.id).join(', ')+')</div></div><div class="ctl"><span style="display:flex;align-items:center;gap:8px;font-size:12.5px">Facturé > engagé <span class="sw on"></span></span>'+dft('par défaut : activé')+'</div></div>';
  c+='<div class="pa"><div><h3>'+L('D')+'En exécution sans aucun montant</h3><div class="ex">Projet en Exécution dont aucun des quatre montants n\'est renseigné : un manque de données, pas un jugement.</div>'+
   '<div class="ef">'+ic('info',css('--Encre2'),16)+'Aujourd\'hui : <b>'+P.filter(rD).length+' projets</b></div></div><div class="ctl">'+lock+'</div></div>';
 }else if(S.groupe==='suivi'){
  c+='<div class="pa"><div><h3>Suivi ancien</h3><div class="ex">Signaler un projet dont le dernier suivi budgétaire date de plus de N jours. Désactivé : la périodicité du fichier de contrôle n\'est pas encore connue.</div>'+
   '<div class="ef">'+ic('info',css('--Encre2'),16)+'Fait relevé, sans délai : <b>'+nSans+' projets</b> n\'ont aucune date de suivi</div></div><div class="ctl"><span style="display:flex;align-items:center;gap:8px;font-size:12.5px">Désactivé <span class="sw"></span></span>'+champ('—','jours',true)+dft('par défaut : désactivé')+'</div></div>';
  c+='<div class="pa"><div><h3>Horizon du planning</h3><div class="ro">'+
   '<label><span class="o on"></span><span><b>Calé sur les dates</b> du périmètre affiché (premier Début, dernière Fin ou aujourd\'hui)</span></label>'+
   '<label><span class="o"></span><span><b>Les N derniers mois</b> ; une barre coupée garde son Début dans la vue projet</span></label></div>'+
   '<div class="ef">'+ic('calendrier',css('--Encre2'),16)+'Tout le groupe aujourd\'hui : <b>'+qDeb(d0)+' → '+qFinTxt(d1)+'</b></div></div><div class="ctl">'+dft('par défaut : calé sur les dates')+'<span class="tag">proposé par l\'équipe B</span></div></div>';
 }else if(S.groupe==='journal'){
  c+='<div class="pa" style="grid-template-columns:1fr"><div><h3>Natures du changement</h3><div class="ex">Valeurs de la colonne « Nature » du journal (choix SharePoint), une seule par mise à jour, obligatoire.</div><div class="nat">'+
   [['Contrôle budgétaire','report d\'un fichier de contrôle, sans décision nouvelle'],['Révision de montant','le montant change vraiment : nouvelle estimation, budget revu'],['Correction d\'encodage','faute de frappe ou mauvaise ligne : exclue des évolutions'],['Changement de phase','passage d\'une phase à l\'autre'],['Dates du projet','Début ou Fin saisis ou modifiés'],['Autre','à préciser dans le motif']].map(([a,b])=>'<b>'+a+'</b><span>'+b+'</span>').join('')+'</div></div></div>';
  c+='<div class="pa"><div><h3>Justificatif</h3><div class="ex">Demandé quand un montant monte ou baisse ; l\'enregistrement n\'est jamais bloqué. Tout le monde peut en déposer un, même en lecture seule. Décisions d\'Anand du 09/12/2026.</div></div><div class="ctl">'+lock+'</div></div>';
  c+='<div class="pa"><div><h3>Mise à jour</h3><div class="ex">Les changements enregistrés en un clic forment une mise à jour, affichée « Mise à jour du jj/mm/aaaa à hh:mm · n changements » avec son justificatif. Un même numéro, invisible, relie ses lignes de journal et son fichier.</div></div><div class="ctl">'+lock+'</div></div>';
  c+='<div class="pa"><div><h3>Lignes fictives du journal</h3><div class="ex">Exclues de tous les calculs et du classeur. Masquées dans la vue projet, affichables à la demande.</div></div><div class="ctl">'+lock+'</div></div>';
 }else{
  c+='<div class="pa"><div><h3>Projets « en cours »</h3><div class="ex">Phases Faisabilité, Programmation, Projet et Exécution, nature de ligne Projet : '+P.length+' projets. Les lignes « Sous-total site » et « Total bassin » ne sont jamais additionnées.</div></div><div class="ctl">'+lock+'</div></div>';
  c+='<div class="pa"><div><h3>Montant vide</h3><div class="ex">Un vide n\'est jamais compté 0 €. Chaque somme s\'affiche avec sa couverture n/N.</div></div><div class="ctl">'+lock+'</div></div>';
  c+='<div class="pa"><div><h3>Écart et taux</h3><div class="ex">Calculés seulement sur les projets qui ont les deux montants et un budget supérieur à 0 € ; le nombre de ces projets est toujours affiché.</div></div><div class="ctl">'+lock+'</div></div>';
 }
 const h='<div class="z" style="left:16px;top:6px"><h1>Paramètres du module Projets</h1><p class="sous">Règles appliquées au pilotage, au planning, à la vue projet et au classeur exporté · valeurs par défaut, jamais modifiées</p></div>'+
  '<button class="btn" id="bpret" style="left:1110px;top:12px;width:184px">'+ic('retour',css('--Encre'))+'Retour au pilotage</button>'+
  '<nav class="pnav" aria-label="Groupes de paramètres">'+G.map(([k,t,n])=>'<button class="'+(S.groupe===k?'on':'')+'" data-g="'+k+'"'+(S.groupe===k?' aria-current="true"':'')+'>'+t+'<i>'+n+'</i></button>').join('')+'</nav>'+
  '<section class="pan pc z" aria-label="'+G.find(g=>g[0]===S.groupe)[1]+'"><div class="pi">'+c+'</div><div class="pfoot">'+(adm?'<span class="mut" style="font-size:12.5px">Aucune modification</span><div style="margin-left:auto;display:flex;gap:10px"><button class="btn" style="position:static">Rétablir les valeurs par défaut</button><button class="btn prim off" style="position:static" aria-disabled="true">Enregistrer</button></div>':'<span class="verrou" style="font-size:12.5px">'+ic('verrou',css('--Encre2'),16)+'Lecture seule : seuls les administrateurs du module peuvent modifier ces réglages.</span>')+'</div></section>'+
  '<aside class="pan pg2 z"><h3>Qui, où, quand</h3>'+
  '<div class="gv"><div class="k">Administrateurs du module</div>La Top direction, le directeur financier, le chef du bureau d\'études et Anand Reckem (BIM Support). Ils forment le groupe SharePoint « MIHA Projets - Administrateurs », seul autorisé à modifier les réglages.</div>'+
  '<div class="gv"><div class="k">Les autres utilisateurs</div>Voient cet écran en lecture seule, sans bouton Enregistrer.</div>'+
  '<div class="gv"><div class="k">Stockage</div>Liste SharePoint « MIHA - Paramètres » (site masterplan, accord d\'Anand du 09/12/2026) : une ligne par réglage.</div>'+
  '<div class="gv"><div class="k">Historique</div>Versions de la liste : qui, quand, ancienne valeur. Aujourd\'hui : aucune modification.</div>'+
  '<div class="gv"><div class="k">Utilisé par</div>Pilotage, planning, vue projet, et la page Méthode du classeur exporté, qui imprime les valeurs en vigueur.</div></aside>';
 $('param').innerHTML=h;
 $('bpret').onclick=()=>nav({ecran:''});
 document.querySelectorAll('.pnav [data-g]').forEach(b=>b.onclick=()=>nav({groupe:b.dataset.g}));
}
/* --------------------------------------------------------------------------- */
function tout(){
 chrome();
 const par=S.ecran==='parametres';
 $('pil').style.display=par?'none':'block';$('param').style.display=par?'block':'none';
 if(par){parametres();return;}
 tete();hop();
 if(S.projet&&S.maj)maj();else if(S.projet&&S.depot)depot();else if(S.projet)vueProjet();else if(portee())liste();else groupe();
 document.title='MIHA · Projets · '+fil().slice(1).join(' · ');
}
document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(S.expOuvert)nav({expOuvert:false});else if(S.maj)nav({maj:false});else if(S.depot)nav({depot:false});else if(S.projet&&S.depuis==='planning'&&!S.maj&&!S.depot)retourPlanning();else if(S.projet)nav({projet:''});else if(S.ecran)nav({ecran:''});else nav({site:'',bassin:'',regle:''});}});
tout();
</script></body></html>'''


def main():
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    h = (HTML.replace('__DATA__', js(PROJ)).replace('__SUIVI__', js(SUIVI)).replace('__DATES__', js(DATES))
         .replace('__JOURNAL__', js(JOURNAL)))
    out = os.path.join(ICI, 'maquette_A.html')
    open(out, 'w', encoding='utf-8').write(h)
    print(out, len(h))


if __name__ == '__main__':
    main()
