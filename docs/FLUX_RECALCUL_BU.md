# Flux « MIHA - Recalcul des totaux BU » : spécification (9 décembre 2026)

Demande d'Anand (21 h 08) : « créer un flux Power Automate qui toutes les nuits à minuit recalcule les informations pour
les BU. » Site : SharePoint **masterplan** (`https://helorabe.sharepoint.com/sites/masterplan`). Tenant Helora,
Office Scripts autorisés, connecteurs standard seulement.

## Ce que le flux fait
Chaque nuit à 00:00 (fuseau Europe/Brussels) : lire tous les locaux de **HEL-ISE**, garder ceux dont `Existe?` vaut
exactement « Oui », calculer les totaux par BU, écrire les 13 colonnes `MIHA_*` des 402 lignes de
**« Helora - Business Units »**, avec la même date `MIHA_CalculeLe` sur toutes les lignes.

## Données (relevé du 9/12/2026)
- HEL-ISE : ~57 400 lignes, ~10 200 « Oui ». **Ne pas filtrer `field_7` côté serveur** : refusé (seuil de 5 000,
  colonne non indexée). Lire tout par pages de 5 000 et filtrer dans le flux.
- Noms internes HEL-ISE utilisés : `Id`, `field_2` (Site), `field_7` (Existe?), `field_8` (Nom local), `field_9`
  (Service), `field_10` (Nom du Département), `field_11` (BU, clé = Title de la BU, ex. `CHJ/A/N00`), `field_12`
  (Surface), `field_13` (Périmètre), `Typedelocal`, `TypedeSol`, `HauteurSousplafond`, `Nombredepersonnes_x003f_`,
  `NbLit`, `NbFaut`, `Climatis_x00e9__x003f_`, `Extraction` (oui/non), `Nom_GE`, `Pulsion` (oui/non), `Nom_GP`,
  `Degr_x00e9_deprotectionincendie`, `Degr_x00e9_deprotection_x00e9_le`, `Amiante`, `ProduitDangereux_x003f_`,
  `RX_x003f_`, `Contr_x00f4_l_x00e9__x003f_`, `Surveill_x00e9__x003f_`.
- Influences : liste `HEL-ISE_Influences_Externes` (`LocalId`, `CodeInfluence` dont les 2 premières lettres = famille) ;
  17 familles dans `REF_Influences_Externes_RGIE_COMPLETE` (`field_1` = CodeFamille).
- Clé : `field_11` nettoyé (espaces) ; un préfixe `CHM/` se lit `CON/` (CHM = Constantinople, Anand 21 h 06).
- Colonnes à écrire dans la BU (noms internes) : `MIHA_NbLocaux`, `MIHA_M2` (somme des surfaces > 0, 1 décimale),
  `MIHA_NbSurface`, `MIHA_ChampsRenseignes`, `MIHA_ChampsApplicables`, `MIHA_AmianteOui`, `MIHA_AmianteRenseigne`,
  `MIHA_DangereuxOui`, `MIHA_DangereuxRenseigne`, `MIHA_RXOui`, `MIHA_RXRenseigne`, `MIHA_RF`, `MIHA_CalculeLe`.
  Une BU sans local « Oui » reçoit des 0 (pas des vides).

## Règle de calcul (référence exacte : le calcul fait le 9/12 à 21 h 08, voir ci-dessous)
Par local « Oui » : 19 champs applicables, + 1 si `Extraction` = oui (alors `Nom_GE` compte), + 1 si `Pulsion` = oui
(alors `Nom_GP` compte). Renseigné si :
- texte (nom, service, département, Nom_GE, Nom_GP) : non vide et différent de « NA », « 0 », « - » ;
- choix (type de local, type de sol, climatisé, protection électrique, amiante, produits dangereux, RX, contrôlé,
  surveillé) : non vide (« Non » compte) ;
- nombres (surface, périmètre, hauteur, personnes, lits, fauteuils) : > 0 ;
- influences externes : les 17 familles encodées pour ce local.
Hors score : Extraction, Pulsion, protection incendie, Titre HAP, Projet, Code, BU, Item_ID, Existe.
Risques : `AmianteOui` = « Oui » ; `AmianteRenseigne` = non vide ; idem produits dangereux et RX ; `RF` = protection
incendie non vide (quelle que soit la valeur).

Algorithme de référence (JavaScript, celui qui a rempli la liste le 9/12) :
```js
const txt=v=>v!=null&&String(v).trim()!==""&&!["NA","0","-"].includes(String(v).trim());
const pos=v=>typeof v==="number"&&v>0; const ch=v=>v!=null&&v!=="";
for (const x of locauxOui) { let k=(x.field_11||"").trim(); if(k.startsWith("CHM/")) k="CON/"+k.slice(4);
  const f=[txt(x.field_8),txt(x.field_9),txt(x.field_10),ch(x.Typedelocal),ch(x.TypedeSol),pos(x.field_12),pos(x.field_13),
    pos(x.HauteurSousplafond),pos(x.Nombredepersonnes_x003f_),pos(x.NbLit),pos(x.NbFaut),ch(x.Climatis_x00e9__x003f_),
    ch(x.Degr_x00e9_deprotection_x00e9_le),ch(x.Amiante),ch(x.ProduitDangereux_x003f_),ch(x.RX_x003f_),
    ch(x.Contr_x00f4_l_x00e9__x003f_),ch(x.Surveill_x00e9__x003f_),(familles.get(x.Id)||new Set()).size>=17];
  let a=19, r=f.filter(Boolean).length;
  if(x.Extraction===true){a++; if(txt(x.Nom_GE)) r++} if(x.Pulsion===true){a++; if(txt(x.Nom_GP)) r++}
  /* ajouter à la BU k : n+1, m2 += surface>0, ns, cr+=r, ca+=a, amiante/dangereux/RX Oui et renseigné, RF */ }
```
Contrôle du 9/12 21 h 08 : 10 212 locaux répartis (2 sans ligne BU : Id 59004 « TEST » BU « 29 », Id 59006
« Compacteur 1 » BU « CHJ/PKG/S-2 »), 112 539 m², remplissage 15,5 % (30 261 / 195 153), RF 244, amiante 3 / 35.

## Construction proposée (connecteurs standard)
1. **Déclencheur** : Récurrence, 1 jour, à 00:00, fuseau « (UTC+01:00) Brussels ».
2. **Lecture HEL-ISE** : boucle « Jusqu'à » sur « Envoyer une requête HTTP à SharePoint » (GET
   `_api/web/lists/getbytitle('HEL-ISE')/items?$top=5000&$select=…`, en-tête `Accept: application/json;odata=nometadata`),
   en suivant `odata.nextLink` (~12 appels). « Filtrer le tableau » : `field_7` = « Oui ». « Sélectionner » les colonnes.
3. **Influences** : un GET de la liste des influences (petite) → JSON.
4. **Calcul** : action Excel Online « Exécuter un script » (Office Script `MIHA_TotauxBU`, dans un classeur technique
   de la bibliothèque « Modèles MIHA » ou d'un dossier du compte de service) : reçoit les locaux « Oui » et les
   influences en JSON, renvoie un tableau de 402 lignes `{bu, NbLocaux, M2, …}` (le script ne touche pas au classeur).
   Raison : agréger 10 000 lignes en actions natives (Appliquer à chacun) serait très long ; le script le fait en une fois.
5. **Écriture** : GET des 402 BU (Id, Title) ; « Appliquer à chacun » (parallélisme 10) : « Envoyer une requête HTTP à
   SharePoint » MERGE sur `items(Id)` avec les 13 colonnes (0 si la BU n'a pas de local « Oui »), même `MIHA_CalculeLe`.
6. **Contrôle et trace** : somme des `NbLocaux` + locaux sans BU = nombre de « Oui » ; sinon e-mail d'alerte à Anand.
   Étendue « Essayer » / « Intercepter » : en cas d'échec, e-mail à Anand avec l'action fautive ; rien n'est écrit si le
   calcul échoue (étape 5 seulement après un calcul complet).
7. **Connexion** : compte de service quand il existera (à demander à l'administrateur du tenant) ; en attendant,
   connexion d'Anand. Durée estimée (à mesurer) : lecture ~15 à 60 s, calcul < 10 s, écriture 402 lignes ~1 à 3 min.

## Lien avec MIHA
- MIHA lit ces colonnes dans `colBU` (déjà chargée à la garde) ; site et groupe = sommes.
- Écran : « Totaux calculés le … » (`MIHA_CalculeLe`) ; bouton « Recalculer » (administrateurs) = lancer ce flux
  à la demande (déclencheur manuel en plus de la récurrence, ou flux enfant).
- Mise à jour immédiate optionnelle : quand MIHA enregistre un local, corriger la ligne BU (avant/après connus).

## À la mise en service
Un premier passage manuel, comparer avec le contrôle du 9/12 ci-dessus (les chiffres auront bougé si HEL-ISE a changé),
puis activer la récurrence. Journaliser dans `docs/T12_journal_sharepoint.md`.
