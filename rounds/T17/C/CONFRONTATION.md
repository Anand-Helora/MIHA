# T17, table C, tour 2 : confrontation avec les tables A et B

Lu : `A/PROPOSITION.md` et ses 4 PNG (file de travail, filtre KEN, fiche + panneau, saisie en série), `B/PROPOSITION.md` et ses PNG (atlas, pilotage, synthèse, `gantt_sombre.png`, `gantt_clair_mois.png`, les 4 états d'export, `export_excel_synthese.png`), la fin de `CONSIGNE.md` (Gantt, export Excel orienté direction), `data/suivi_au.json` et `data/dates_projets.json`.

Fichiers ajoutés ou régénérés dans `rounds/T17/C/` au tour 2 :

| Fichier | Contenu |
|---|---|
| `CONFRONTATION.md` | ce document |
| `flux_export_excel.svg` / `.png` | schéma du flux Power Automate (section 3), généré par `flux_export.py` |
| `comparaison_icones.svg` / `.png` | grue A, grue C, plan plié B et Locaux, à 22 et 48 px, sombre et clair (`confrontation_rendus.py`) |
| `garde_6_noeuds_pas30.svg` / `.png` | garde des tables A et B (−75° à +75°, pas de 30°) avec la grue A, sans coche : la version que je recommande |
| `maquette_atlas*.png`, `maquette_atlas.html` | régénérés : écart sur budget > 0 (+5 744 718 € sur 12), séparateur du rail après Projets, grue A |

---

## 1. Accords (les trois tables disent la même chose)

1. **Entrées du module** : 6e nœud de la garde, entrée du rail à `Ordre = 6`, emblème du module dans l'en-tête ; « Aller à » accepte un n° de projet et un N° FM.
2. **Périmètre « en cours »** = Faisabilité, Programmation, Projet, Exécution, nature de ligne « Projet » : 119. Les lignes « Sous-total site » et « Total bassin » ne sont jamais additionnées.
3. **Une somme porte toujours sa couverture** (« 38,48 M€ · 57 / 119 renseignés ») ; un vide n'est jamais un 0 ; 0 € est une valeur (13 facturés à 0 €) ; une somme sans aucune donnée s'affiche « non renseigné ».
4. **Taux d'engagement** = Σ engagé / Σ budget sur les projets qui ont les deux montants et un budget > 0 : **57,5 % sur 41** (A, B et C trouvent le même nombre).
5. **Carte** : fond fixe et couche dynamique générée par une fonction Power Fx (comme `CoupeSvg`) ; **une bulle par hôpital** (KEN et CON séparés à Mons, LNI à Nimy) ; HEL hors carte, signalé ; boutons transparents posés sur les bulles ; un second clic retire le filtre.
6. **Chargement unique** de « Liste des projets » (276 lignes, sous 500), puis tous les calculs en local.
7. **Journal** : une ligne par champ modifié, motif obligatoire, fichier de contrôle et date de l'événement ; `SuiviBudgetAu` et `SourceSuivi` sont mis à jour dans le même `Patch` ; les lignes « Donnée fictive = oui » sont exclues de tout calcul.
8. **Droits** : l'encodage n'est montré qu'à ceux qui peuvent modifier la liste ; les directions consultent.
9. **Gantt** (B, et la consigne) : seules les dates réelles, les projets sans dates sont comptés, jamais dessinés.

## 2. Désaccords à trancher, avec ma recommandation

### 2.1 Icône Projets : grue (A, C) ou plan plié à fanion (B)
Les tracés sont dans `comparaison_icones.png`.
- **Grue A** : `M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5` + charge `M15 11.5h4V15h-4z`. **Grue C** : même dessin, avec une charge plus petite (3 × 3 contre 4 × 3,5).
- **Plan plié B** : à 22 px, le fanion se lit mal dans le pli central. Surtout, la silhouette (un rectangle à cloisons verticales) est proche de l'emblème **Locaux** (un plan avec sa cote), qui se trouve juste au-dessus dans le rail. Deux plans l'un sous l'autre, c'est une confusion probable.

**Recommandation : la grue, avec le tracé de la table A.** Sa charge plus grande reste lisible à 22 px. Aucun autre emblème de MIHA ne lui ressemble, et elle se distingue de Locaux au premier coup d'œil. J'abandonne mon tracé, qui ne s'en distingue que par la taille de la charge.

### 2.2 Orbite de la garde : −75°/+75° par pas de 30° (A, B) ou −60°/+60° par pas de 24° (C)
J'ai rendu les deux versions (`garde_6_noeuds.png`, tour 1 ; `garde_6_noeuds_pas30.png`, tour 2).
- **Pas de 24°** : on garde l'enveloppe actuelle, mais les nœuds se serrent. Corde de 118 px au lieu de 148 ; 12 px seulement entre le libellé « Sécurité incendie » et le cercle d'Entretien ; boutons de 88 × 112 qui se recouvrent de 3 px, d'où ma réduction à 104.
- **Pas de 30°** : on garde le rythme de T16. Il suffit d'ajouter un angle, sans retoucher ni les délais d'animation ni la taille des boutons. Le nœud le plus haut est à y = 108 (cercle à partir de 74), le libellé « Projets » à y = 716 (< 730). La barre de chargement et la signature sont à gauche (x < 660) : aucun chevauchement à l'écran.

**Recommandation : le pas de 30° de A et B.** C'est plus aéré, et la modification de `garde_svg()` se réduit à `A0 = −75`. J'abandonne aussi ma coche orange : elle n'avait de sens que si Projets était séparé des métiers, ce que je retire au point 2.5.

### 2.3 Écart estimation revue − budget : +6 294 718 € sur 13 (C au tour 1, A) ou +5 744 718 € sur 12 (B)
Les deux calculs sont justes. Toute la différence vient de 000209 (KEN, Révisions barrières et parkings) : budget de 0 €, estimation revue de 550 000 €.
- Avec 000209 : « les deux montants existent », mais l'écart est fait à 100 % d'un budget qui est très probablement un oubli d'encodage (550 000 € d'écart sur 0 €).
- Sans 000209 : **l'écart et le taux reposent sur la même base** (budget > 0). Un lecteur de la direction peut comparer les deux chiffres sans connaître l'exception.

**Recommandation : la règle R2 de B** (deux montants présents **et** budget > 0), soit **+5 744 718 € sur 12 projets**, 11 au-dessus du budget. 000209 est listé à part : « budget 0 € avec estimation 550 000 € : à vérifier ». La question reste posée à Anand : vrai 0 ou vide encodé à 0 ? Ma maquette atlas est régénérée avec cette règle. Contrôle : filtre Kennedy → +819 750 € sur 3, comme le critère [P4] de B.

### 2.4 Encodage : panneau sur la fiche (A, C) ou écran
A et C proposent un panneau de 480 px à droite de la fiche. B ne tranche pas (« voir [P9] »). Les nouvelles données changent la donne : **69 des 70 dates de suivi sont au 08/12/2026** (`suivi_au.json`), et la 70e (000110) est au 07/12. Le suivi budgétaire ne travaille donc pas projet par projet : il reporte **un fichier de contrôle entier** d'un coup.

**Recommandation : les deux, dans cet ordre.**
- **Lot 1 : le panneau de la fiche** (A, maquette 2, et ma [P11]), pour la correction ponctuelle et pour poser la règle d'écriture (relire l'« avant » au moment d'écrire, avec arrêt si quelqu'un d'autre a modifié entre-temps : [P1-c] de A, que j'adopte).
- **Lot 2 : la saisie en série par fichier** (A, E3), qui sera en pratique l'écran principal du suivi budgétaire. Je la remonte de P2 en **P1** : sans elle, reporter 69 projets veut dire ouvrir 69 panneaux.
- Pas d'écran séparé pour une mise à jour unitaire : il ferait perdre de vue la fiche et le journal pendant la saisie.

### 2.5 Autres points à arbitrer

| Point | A | B | C (tour 1) | Recommandation |
|---|---|---|---|---|
| Séparateur du rail | après Projets (avant l'ordre 7) | après Projets (`Ordre = 7`) | avant Projets (`Ordre = 6`) | **A et B** : Projets est un métier, sur la même orbite que les autres ; les outils sans site (Documents et BIM, Éléments) viennent après le trait. J'abandonne ma position |
| Écran d'entrée | file de travail du suivi budgétaire | atlas | atlas | **selon le droit** : `gProjEdit` → file de travail (A, E1), sinon atlas (B ou C). Les deux écrans partagent la même carte (même UDF, mêmes boutons générés) et le même bandeau |
| Communes cliquables | non (« la bulle suffit ») | oui, 6 rectangles | oui, 6 rectangles | **seulement Mons** : partout ailleurs, la commune ne contient qu'un hôpital, et la cliquer donnerait le même filtre que la bulle. On garde 8 boutons de bulle plus 1 bouton de commune (Mons, 247, 484, 159, 147) |
| Mons = | n.c. | KEN + CON + Nimy = 40 | champ Ville : KEN + CON = 39 | **39** : le filtre porte sur le champ Ville des sites, et le relevé dit Mons 39, Nimy 1. Nimy garde sa bulle |
| Fond de carte | n.c. | **média SVG** statique, ~70 ko × 2 | **formule nommée** simplifiée, 17 190 octets de tracé | **C** : le média s'importe à la main dans Studio, hors du canal YAML + App.Formulas, et il pèse quatre fois plus. La simplification (Douglas-Peucker 1,1 px) est faite et mesurée |
| Taille des bulles | projets | au choix : projets, budget, estimation, engagé, facturé | projets | **projets par défaut** (lecture en 10 s), l'**indicateur au choix de B en P2**, l'**anneau de couverture** (A et B) en P1 : je l'adopte |
| « Sans suivi récent » | > 30 jours avant le dernier fichier | n.c. | > 45 jours avant aujourd'hui | **A** (seuil relatif à la date du dernier fichier, Max(SuiviBudgetAu)). Aujourd'hui, tout seuil entre 2 et 300 jours donne le même compte : **49 projets sans aucun suivi** |
| Synthèse A4 | n.c. | écran 794 × 1123 ou PDF par flux | `Print()` de l'écran | **B, en écran dédié**. Le PDF peut sortir du même flux que l'export Excel (P3, section 3.9) |

---

## 3. Flux Power Automate de l'export Excel

Le schéma est dans `flux_export_excel.png`. Le flux s'appelle **`MIHA_Projets_ExportExcel`**. Les connecteurs sont tous **standard**. La démarche est celle de B (écran, états, classeur orienté direction) ; cette section dit comment le construire.

### 3.1 Les choix qui commandent tout
1. **Ce qui est vu est ce qui part.** L'appli envoie au flux les lignes de la portée et la synthèse, déjà calculées avec les règles R1 à R6 d'App.Formulas. Les règles n'existent donc qu'à un seul endroit, et le classeur ne peut pas contredire l'écran. Le flux ne relit dans SharePoint que ce que l'appli ne garde pas : le journal des modifications.
2. **Réponse immédiate, travail ensuite.** Le flux crée une ligne dans « Journal des exports », répond tout de suite à l'appli (id de l'export), puis continue. Les actions placées après « Répondre à une application ou un flux PowerApp » s'exécutent bien. Microsoft fixe à **120 secondes** le délai de réponse d'un flux à l'appli qui l'appelle ([Asynchronous flow pattern](https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/asychronous-flow-pattern)). Ce découplage supprime le risque de dépassement, quelle que soit la méthode de remplissage.
3. **Un seul appel pour remplir le classeur**, par un Office Script (section 3.5), plutôt qu'un appel par ligne.

### 3.2 Déclencheur Power Apps (V2) et paramètres
| Paramètre (type V2) | Exemple | Rôle |
|---|---|---|
| `Portee` (texte) | `bassin-Est` ; `groupe` ; `site-KEN` ; `selection` ; `projet-000021` | nom du fichier, Paramètres |
| `PorteeLibelle` (texte) | « Direction de Département · bassin Est » | titre de la Synthèse |
| `Filtres` (texte, JSON) | `{"Site":"","Ville":"","Bassin":"Est","Phase":""}` (= `gProj`) | Paramètres |
| `Projets` (texte, JSON) | tableau des lignes de la portée, colonnes plates (section 3.4) | feuille Projets |
| `Synthese` (texte, JSON) | `{indic:[…], bassins:[…], sites:[…], phases:[…], surveiller:[…], couverture:[…]}` | feuille Synthèse et feuille Couverture |
| `Ids` (texte) | `;21;33;138;…;` (ID SharePoint, encadrés de `;`) | filtre du journal sans faux positif (`;2;` ne trouve pas `;21;`) |
| `SuiviAu` (date) | 2026-12-08 | titre, Paramètres |
| `DonneesLuesLe` (texte ISO) | `gProjLu` | Paramètres : « données lues dans MIHA le … » |
| `Mail` (oui/non) | `true` | étape 11 |

**L'auteur n'est pas un paramètre** : le flux le lit dans l'en-tête de l'appel, `triggerOutputs()?['headers']?['x-ms-user-email']` (et `x-ms-user-name`), qu'il est impossible de falsifier depuis l'appli.

Appel dans l'appli (syntaxe FR), sur le bouton « Exporter vers Excel » :
```
Set(gExportParams; {p: prj_radPortee.Selected.Cle; l: prj_radPortee.Selected.Libelle; t: Filter(colProj; EnCours && DansPortee(...))});;
Set(gExportDebut; Now());; Set(gExportEtat; "cours");; Set(gExportMsg; "");;
IfError(
  Set(gExport; MIHA_Projets_ExportExcel.Run(gExportParams.p; gExportParams.l; JSON(gProj; JSONFormat.Compact);
      JSON(ProjExportLignes(gExportParams.t); JSONFormat.Compact); JSON(ProjSynthese(gExportParams.t); JSONFormat.Compact);
      ";" & Concat(gExportParams.t; ID & ";"); gSuiviMax; Text(gProjLu; "yyyy-mm-ddThh:mm:ss"); prj_chkMail.Value));
  Set(gExportEtat; "erreur");; Set(gExportMsg; "Le flux n'a pas pu démarrer : " & FirstError.Message))
```
`ProjExportLignes` renvoie des colonnes plates (texte, nombre, date), car `JSON()` refuse les colonnes Personne, Choix et Recherche. Poids mesuré sur `projets_actifs.json` : 26 840 octets pour 119 projets. Avec les colonnes ajoutées (dates, suivi, source), j'estime entre 40 et 45 ko pour 119 projets et environ 100 ko pour 276, très loin des 5 Mo par requête du connecteur Excel.
Si l'on change les paramètres du déclencheur, il faut retirer le flux de l'appli puis l'y rajouter ; c'est la consigne de Microsoft ([Best practices when updating a flow](https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-apps/connections/best-practices-when-updating-a-flow)).

### 3.3 Le modèle `.xlsx` (bibliothèque « Modèles MIHA », version dans le nom)
`MIHA_Projets_Modele_v1.xlsx`, au format classeur Excel standard. Le format « ISO strict Open XML » est refusé par l'action « Exécuter un script » ([Platform limits](https://learn.microsoft.com/office/dev/scripts/testing/platform-limits)). Les feuilles et leurs tableaux nommés (chaque tableau du modèle a une ligne de données vide) :

| Feuille | Tableaux | Contenu |
|---|---|---|
| **Synthèse** (A4 paysage, 1 page, zone d'impression fixée, imprimable telle quelle) | `tSyntheseIndic` (Indicateur, Montant ou taux, Renseignés, Sur, Couverture %, Base du calcul) ; `tSyntheseBassins` ; `tSyntheseSites` (une ligne par hôpital de la portée : Projets, Budget TVAC, Budget renseignés « 25/58 », Écart, Taux d'engagement, Taux de facturation, À risque, Exécution) ; `tSynthesePhases` (Hôpital, Faisabilité, Programmation, Projet, Exécution) ; `tSurveiller` (n°, hôpital, phase, montant, motif) | Titre en A1 par formule sur Paramètres. **Graphiques natifs** : « Avancement par phase » (barres empilées, source `tSynthesePhases`) et « Budget et engagé TVAC par hôpital » (histogramme groupé, source `tSyntheseSites`). Les sous-totaux de bassin sont dans un tableau à part pour ne pas fausser les graphiques. Barres de données (mise en forme conditionnelle) sur la colonne Couverture |
| **Projets** | `tProjets` : N°, N° FM, Intitulé, Site, Hôpital, Ville, Bassin, Phase, Début, Fin, Budget TVAC, Estimation revue TVAC, Engagé TVAC, Facturé TVAC, Écart (si comparable), Suivi au, Source du suivi, Projet par | Montants en **nombres**, format `# ##0 €` ; dates en vraies dates `jj/mm/aaaa` ; **une cellule vide reste vide** ; volets figés, filtres |
| **Journal** | `tJournal` : Date de l'événement, Date du fichier, N°, Site, Champ, Ancienne valeur, Nouvelle valeur, Motif, Fichier, Auteur | Lignes réelles seulement. S'il n'y en a aucune, une seule ligne : « Aucune modification réelle sur la portée (lignes fictives exclues) » |
| **Couverture** | `tCouverture` : Champ × hôpital, n / N ; incohérences (000209, 000249) | **Ligne de contrôle** en formules : `=SOMME(tProjets[Budget TVAC])` et `=NB(tProjets[Budget TVAC])` comparées aux valeurs de la Synthèse ; `=SI(ABS(x-y)<0,5;"identique";"ÉCART")` |
| **Paramètres** | `tParametres` (Clé, Valeur) | Export le, Auteur, Portée, Filtres, Projets exportés, Données lues le, Suivi budgétaire au, Version du modèle, Méthode de remplissage, règles R1 à R6 en clair |

Je diffère ici de B sur un point : dans la Synthèse, les chiffres sont des **valeurs calculées par MIHA**, et pas des formules `SOMME` sur `tProjets`. L'écart (budget > 0), le taux et le risque demandent des règles que des formules Excel devraient réécrire, ce qui ferait deux implémentations susceptibles de diverger. Les formules de B ne disparaissent pas : elles deviennent le **contrôle** de la feuille Couverture, qui prouve au lecteur que la Synthèse retombe sur les données.

### 3.4 Copie du modèle
- Étape 5 : SharePoint, « Obtenir le contenu du fichier » (modèle v1).
- Étape 6 : SharePoint, « Créer un fichier » dans `Exports MIHA/<aaaa>/`, nommé `concat('Projets_', <Portee>, '_', convertFromUtc(utcNow(), 'Romance Standard Time', 'yyyy-MM-dd_HHmm'), '.xlsx')`, par exemple `Projets_bassin-Est_2026-12-09_1912.xlsx`.

On préfère ce couple à « Copier un fichier », qui garde le nom du modèle et oblige à renommer ensuite. Deux exports de la même portée lancés dans la même minute auraient le même nom (collision, à éviter quel que soit le comportement du connecteur sur un doublon) : le nom porte donc aussi l'id de l'export, `Projets_bassin-Est_2026-12-09_1912_e<ID>.xlsx`.

### 3.5 Remplissage : trois méthodes comparées (durées = **estimations**, à mesurer au premier essai)

| Méthode | Appels | Limites documentées | Durée estimée, 119 lignes | 276 lignes | Licence |
|---|---|---|---|---|---|
| **A. Excel Online (Business) « Ajouter une ligne dans un tableau »** dans un « Appliquer à chacun » | 1 par ligne, plus Synthèse, Journal et Paramètres : environ 160 (119) et 320 (276) | **100 appels / 60 s par connexion** ; écritures simultanées dans un même fichier déconseillées, donc concurrence à 1 ; modifications visibles avec un délai allant jusqu'à **30 s** ([connecteur Excel Online (Business)](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)) | 2 à 4 min (le plafond seul impose plus de 1 min 30) | 4 à 7 min (plafond : plus de 3 min) | standard |
| **B. « Exécuter un script à partir d'une bibliothèque SharePoint »** (Office Script `RemplirExportProjets`) | **1** pour les 9 tableaux | 120 s par appel synchrone ; **1 600 appels par utilisateur et par jour** ; paramètres jusqu'à 28,6 Mo ; requêtes de 5 Mo vers le classeur ; licence Microsoft 365 entreprise ([Platform limits](https://learn.microsoft.com/office/dev/scripts/testing/platform-limits)) | script : 5 à 20 s ; flux complet : 30 à 60 s | script : 10 à 30 s ; flux complet : 40 à 75 s | standard |
| **C. Microsoft Graph `…/workbook/tables/{t}/rows/add`** (toutes les lignes en un POST) | 1 par tableau | Le connecteur standard Office 365 Groups « Envoyer une requête HTTP V2 » n'accepte que le segment `/groups` et ses portées sont limitées (erreur `Authorization_RequestDenied` possible) ([Office 365 Groups](https://learn.microsoft.com/en-us/connectors/office365groups/)). Sinon, il faut « HTTP avec Microsoft Entra ID », qui est **premium** | comparable à B | comparable à B | premium, ou standard sans garantie |

**Recommandation : la méthode B**, avec la méthode A comme solution de secours, si l'administrateur du tenant refuse Office Scripts. Coût en requêtes Power Platform : une quinzaine d'actions par export avec B, contre plus de 160 à 320 avec A. Le plafond est de **6 000 requêtes par utilisateur et par 24 h** pour une licence Microsoft 365, et de 10 000 par flux pendant la période de transition ([Request limits](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations)).

Script (stocké dans « Modèles MIHA/Scripts », TypeScript Office Scripts, à relire avant usage) :
```ts
interface Projet { id: string; fm: string; titre: string; site: string; hopital: string; ville: string; bassin: string; phase: string;
  debut: string | null; fin: string | null; budget: number | null; revue: number | null; engage: number | null; facture: number | null;
  ecart: number | null; suivi: string | null; source: string | null; par: string | null }
interface Ligne { evt: string | null; fic: string | null; no: string; site: string; champ: string; avant: string; apres: string;
  motif: string; fichier: string; auteur: string }
type Cellule = string | number;
interface Synthese { indic: Cellule[][]; bassins: Cellule[][]; sites: Cellule[][]; phases: Cellule[][]; surveiller: Cellule[][]; couverture: Cellule[][] }

function main(workbook: ExcelScript.Workbook, projets: string, synthese: string, journal: string, parametres: string): number {
  const jour = (s: string | null): Cellule => s ? (Date.parse(s) - Date.UTC(1899, 11, 30)) / 86400000 : "";   // vraie date Excel
  const val = (x: number | null): Cellule => (x === null || x === undefined) ? "" : x;                       // vide reste vide
  const remplir = (nom: string, lignes: Cellule[][], vide: string) => {
    const t = workbook.getTable(nom);
    if (!t) throw new Error(`Tableau ${nom} absent du modèle`);                                              // -> étendue Intercepter
    const n = t.getColumns().length;
    const l: Cellule[][] = lignes.length ? lignes : [[vide, ...Array(n - 1).fill("") as Cellule[]]];
    t.getRangeBetweenHeaderAndTotal().getRow(0).setValues([l[0]]);                                           // la ligne vide du modèle
    if (l.length > 1) t.addRows(-1, l.slice(1));
  };
  const P: Projet[] = JSON.parse(projets);
  const S: Synthese = JSON.parse(synthese);
  const J: Ligne[] = JSON.parse(journal);
  const K: { [cle: string]: string } = JSON.parse(parametres);
  remplir("tProjets", P.map(p => [p.id, p.fm, p.titre, p.site, p.hopital, p.ville, p.bassin, p.phase, jour(p.debut), jour(p.fin),
    val(p.budget), val(p.revue), val(p.engage), val(p.facture), val(p.ecart), jour(p.suivi), p.source ?? "", p.par ?? ""]), "Aucun projet");
  remplir("tJournal", J.map(j => [jour(j.evt), jour(j.fic), j.no, j.site, j.champ, j.avant, j.apres, j.motif, j.fichier, j.auteur]),
    "Aucune modification réelle sur la portée (lignes fictives exclues)");
  remplir("tSyntheseIndic", S.indic, "non renseigné");
  remplir("tSyntheseBassins", S.bassins, "non renseigné");
  remplir("tSyntheseSites", S.sites, "non renseigné");
  remplir("tSynthesePhases", S.phases, "");
  remplir("tSurveiller", S.surveiller, "Aucun projet à surveiller sur la portée");
  remplir("tCouverture", S.couverture, "");
  remplir("tParametres", Object.keys(K).map(c => [c, K[c]]), "");
  const syn = workbook.getWorksheet("Synthèse");                                                            // graphiques recalés sur les tableaux
  syn.getChart("Phases").setData(workbook.getTable("tSynthesePhases").getRange());
  syn.getChart("BudgetEngage").setData(workbook.getTable("tSyntheseSites").getRange());   // séries exactes fixées dans le modèle
  return P.length;
}
```
Office Scripts refuse le type `any` : d'où les interfaces. Le script est à essayer sur le modèle réel ; les noms de graphiques « Phases » et « BudgetEngage » sont ceux à donner dans le modèle. Dans la Synthèse, les cellules sans donnée reçoivent le texte « non renseigné » : ce sont des tableaux de lecture, rien n'y est additionné. Dans `tProjets`, elles restent vides.

### 3.6 Dépôt, réponse, mail, journal des exports
- **Bibliothèque « Exports MIHA »**, un dossier par année. Droits : *collaboration* (ajout de fichiers) pour les trois publics du module, lecture pour les autres. Le classeur ne contient que ce que l'utilisateur voit déjà dans MIHA. Conservation : purge des fichiers de plus de 12 mois (P3, flux planifié ou règle de rétention, à décider par Anand).
- **Liste « Journal des exports »** (à créer, avec l'accord d'Anand) : Title (nom du fichier), Portee, PorteeLibelle, Filtres (multiligne), NbProjets, Statut (texte : En cours / Prêt / Erreur), Etape (« 3/5 Remplissage du classeur »), Lien, Message (multiligne), DureeS, AuteurEmail, VersionModele, Methode (script / lignes). `Créé par` est l'utilisateur lui-même, car le flux tourne avec ses connexions (voir 3.8).
- **Réponse à l'appli** (étape 4) : `idexport` (nombre), `statut` = « en cours ». Ensuite, l'appli lit la liste toutes les 3 s avec une minuterie, ce qui ne coûte aucune requête Power Automate :
  `With({r: LookUp('Journal des exports'; ID = gExport.idexport)}; Set(gExportJ; r);; If(r.Statut = "Prêt"; Set(gExportEtat; "pret"); r.Statut = "Erreur"; Set(gExportEtat; "erreur"); DateDiff(gExportDebut; Now(); TimeUnit.Minutes) >= 10; Set(gExportEtat; "attente")))`.
  Les états affichés sont ceux de B : **en cours** (`r.Etape`, durée `Now() − gExportDebut`), **prêt** (`Launch(gExportJ.Lien)` « Ouvrir dans Excel », « Copier le lien »), **erreur** (`gExportJ.Message`, « Réessayer » relance avec `gExportParams`). J'ajoute un 4e état, **attente** (au-delà de 10 min) : « L'export prend plus longtemps que prévu ; le lien arrivera par mail et dans l'historique. »
- **Lien** (étape 9) : SharePoint « Obtenir les propriétés du fichier », champ « Lien vers l'élément ». On ne crée **pas** de lien de partage : les droits de la bibliothèque suffisent, et un lien « toute l'organisation » sortirait du périmètre.
- **Mail facultatif** (étape 11) : Office 365 Outlook « Envoyer un e-mail (V2) » à `x-ms-user-email`. Objet « MIHA · Export Projets prêt : <nom> » ; corps : portée, nombre de projets, date du suivi, lien.
- **Historique** dans l'appli : `FirstN(Sort(Filter('Journal des exports'; AuteurEmail = User().Email); ID; SortOrder.Descending); 10)`. Le filtre texte et le tri par ID sont délégables.

### 3.7 Gestion d'erreur : étendues Essayer / Intercepter
- L'étendue « Intercepter » est réglée sur « exécuter après : Essayer **a échoué** ou **a expiré** ».
- Étape 12 : mettre à jour le journal des exports, Statut = Erreur, Message = `first(filter(result('Essayer'), equals(item()?['status'], 'Failed')))?['error']?['message']`, avec le nom de l'action en cause (`?['name']`).
- Étape 13 : « Supprimer le fichier » (le classeur à moitié rempli), réglée pour s'exécuter même si elle échoue. Microsoft documente qu'un fichier peut rester verrouillé **jusqu'à 6 minutes** après le dernier appel du connecteur Excel. Si la suppression échoue, le statut d'erreur reste quand même écrit. On termine par « Terminer (Échec) », pour que l'exécution apparaisse en rouge dans l'historique du flux.
- Si le flux échoue avant l'étape 4 (aucune ligne de journal), c'est l'`IfError` du `.Run()` dans l'appli qui affiche l'erreur.

### 3.8 Licences et droits
- **Connecteurs** : déclencheur Power Apps (V2), SharePoint, Excel Online (Business) et Office 365 Outlook sont **standard**. Ils sont couverts par les licences Microsoft 365 qui incluent Power Automate (à vérifier pour le contrat Helora). **Aucun connecteur premium**, sauf si l'on choisit la méthode C.
- **Office Scripts** : il faut une licence Microsoft 365 entreprise et que l'administrateur du tenant ait activé Office Scripts. C'est la seule dépendance hors de notre main : **question pour l'administrateur**, avant de construire.
- **DLP** : SharePoint, Excel Online (Business) et Office 365 Outlook doivent être dans le même groupe de données de la stratégie de l'environnement.
- **Connexions** : pour un flux appelé depuis Power Apps, ce sont celles de l'utilisateur qui le lance (il donne son consentement au premier appel). Le flux ne peut donc rien lire que l'utilisateur ne puisse déjà lire : « Liste des projets » et le journal en lecture, « Modèles MIHA » en lecture, « Exports MIHA » et « Journal des exports » en ajout. Rien de plus.

### 3.9 Propositions du tour 2 (export, Gantt)

| Id | Prio | Proposition | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [P17] | P1 | Flux `MIHA_Projets_ExportExcel`, méthode B (script), réponse immédiate et minuterie | Portée « groupe » : un fichier dans `Exports MIHA/2026`, 5 feuilles, `tProjets` = 119 lignes, Synthèse Budget 38 483 768 / 57 / 119, écart +5 744 718 / 12, contrôle Couverture « identique » ; journal des exports : Prêt, lien, DureeS ; l'appli passe à « prêt » sans rester bloquée | L | Office Scripts désactivé dans le tenant : repli sur la méthode A (plus lente, même interface) |
| [P18] | P1 | Modèle `.xlsx` v1 et ses 9 tableaux nommés, graphiques natifs liés | Supprimer `tJournal` dans une copie du modèle : l'export passe à « Erreur » avec « Tableau tJournal absent du modèle », sans fichier laissé | M | toute modification du modèle par un tiers : version dans le nom, bibliothèque en lecture seule |
| [P19] | P1 | Liste « Journal des exports » et historique dans l'appli | Après 2 exports, l'historique montre 2 lignes, la plus récente en tête, avec portée, durée et lien | S | création SharePoint : accord d'Anand |
| [P20] | P2 | Mesure réelle des durées : 3 exports « groupe » et 3 « bassin Est », DureeS relevée | Les 6 durées sont écrites dans la liste ; la médiane avec 119 lignes est sous 120 s (sinon on garde le mode asynchrone, déjà prévu) | S | aucun |
| [P21] | P3 | PDF de la Synthèse par le même flux (OneDrive « Convertir un fichier » au format PDF, sur une copie) | Le PDF tient sur une page A4 paysage | M | à tester : la conversion imprime toutes les feuilles qui ont une zone d'impression |
| [P22] | P1 | Gantt en galerie aplatie + SVG de ligne (section 4) | 37 barres, 5 « fin ? », 3 triangles « fin dépassée », ligne « 82 projets sans début » ; un clic sur la bulle KEN laisse 17 barres | M | hauteur : défilement dès plus de 25 lignes |

---

## 4. Faisabilité Power Apps du Gantt

Les faits (`dates_projets.json`) : 37 projets en cours ont un début, dont 32 ont aussi une fin. Les 5 qui n'ont qu'un début sont 000096, 000198, 000204, 000234 et 000235. Les dates vont du 15/07/2024 au 01/10/2027. Par hôpital : KEN 17, CHW 6, CON 5, CHJ 4, CHN 3, CHL 2 ; CHT, LNI et HEL n'ont aucune date. Par bassin : Ouest 28, Est 9. Trois projets ont une fin passée alors qu'ils sont encore en cours : 000103, 000210, 000231.

### Galerie ou SVG unique
- **Un seul SVG pour tout le Gantt** : il ne pèserait qu'environ 12 Ko, mais il pose deux problèmes. D'abord, un contrôle `Image` ne défile pas : 47 lignes de 22 px font 1 034 px de haut, pour environ 560 px disponibles. Ensuite, le clic sur une barre demanderait un bouton transparent par barre, à une position qui change avec chaque regroupement et chaque filtre ; il faudrait donc une galerie quand même, et elle ne défilerait pas avec l'image. **Rejeté.**
- **Une galerie verticale avec un petit SVG par ligne** (proposition de B), que je retiens, avec trois précisions :
  1. **Une collection aplatie**, pas de galerie imbriquée : `ClearCollect(colGantt; <lignes de groupe>);; Collect(colGantt; <lignes de projet>)`, puis tri sur `Ordre` (le groupe), `Rang` (0 pour le groupe, 1 pour les projets) et `Debut`. On la reconstruit au changement de regroupement (hôpital, bassin, phase) et de filtre `gProj` : la même variable que la carte, et non une deuxième (`gProjFiltre` chez B) ; il faut en choisir une seule.
  2. **Un gabarit de 22 px** (B en propose 19) : la ligne est la cible du clic, et 19 px est juste pour une souris. Contenu du gabarit : un rectangle de fond (si groupe), un label n° + phase abrégée, un label intitulé (texte natif, net et lisible par les lecteurs d'écran), une image `BarreGanttSvg(...)` et un bouton transparent `Navigate(Scr_ProjFiche)` (si projet). Cela fait 5 à 6 contrôles par ligne, et la galerie ne dessine que les lignes visibles.
  3. **L'axe est une image fixe au-dessus de la galerie** (`AxeGanttSvg(D0; D1; echelle; aujourdhui; sombre)`), qui ne défile pas. Le repère « aujourd'hui » est tracé à la même abscisse dans chaque ligne : il forme une ligne continue.
- Signature : `BarreGanttSvg(debut: Date; fin: Date; phase: Text; auj: Date; D0: Date; D1: Date; L: Number; groupe: Boolean; sombre: Boolean): Text`, avec `x(d) = L * DateDiff(D0; d) / DateDiff(D0; D1)`. D0 est le début du trimestre du premier début (01/07/2024) ; D1 est le début du trimestre qui suit Max(fin; aujourd'hui) (01/01/2028). Règles G2 (début sans fin : plein jusqu'à aujourd'hui, puis pointillé « fin ? ») et G3 (triangle `Alerte`) de B. Poids mesuré sur une ligne type (barre, quadrillage trimestriel, aujourd'hui, pointillé, triangle) : **375 octets, 595 après encodage**, soit environ 15 Ko pour 25 lignes visibles.
- Volume : regroupé par hôpital, 9 lignes de groupe + 37 barres + 1 ligne finale « Dates non renseignées : 82 projets sur 119 n'ont pas de début » = 47 lignes ; regroupé par bassin, 3 + 37 + 1 = 41. Pour la Haute direction, un bouton **« Replier »** ne garde que les 9 lignes de groupe (étendue min début → max fin, « 17 datés / 25 ») : tout tient sans défilement (P2).
- Données : ajouter `D_x00e9_but` et `Fin` au `ShowColumns` du chargement unique ([P9] du tour 1, où j'avais écrit `'Début'` : c'est le nom interne `D_x00e9_but` qui est le bon). Aucun appel réseau de plus, aucune délégation en jeu.
- Lien carte ↔ Gantt : même `gProj`. La carte miniature de B réutilise `CarteProjetsSvg` avec `t` = projets datés par site ; l'anneau des projets totaux est l'anneau de couverture adopté en 2.5.

---

## Résumé (8 lignes)
1. Accords : entrées du module, périmètre 119, couverture n/N partout, taux 57,5 % sur 41, une bulle par hôpital, chargement unique, une ligne de journal par champ, droits pris dans SharePoint.
2. Icône : la grue, avec le tracé de la table A (charge plus lisible) ; le plan plié de B se confond avec Locaux, juste au-dessus dans le rail.
3. Orbite : −75°/+75° par pas de 30° (A et B), plus aérée et plus simple ; j'abandonne mon pas de 24° et ma coche, et le séparateur du rail passe après Projets.
4. Écart : règle de B (budget > 0), +5 744 718 € sur 12 ; 000209 (budget 0 €) listé « à vérifier » ; ma maquette atlas est régénérée.
5. Encodage : le panneau de la fiche en lot 1, la saisie en série de A remontée en P1 (69 des 70 suivis sont datés du même jour, celui du fichier de contrôle).
6. Export : le flux `MIHA_Projets_ExportExcel` reçoit les lignes et la synthèse calculées par MIHA, répond tout de suite, puis remplit 9 tableaux nommés en un seul appel d'Office Script.
7. Durées estimées (à mesurer) : 30 à 75 s avec le script, 2 à 7 min avec « Ajouter une ligne » (plafond 100 appels/min) ; connecteurs standard ; Office Scripts doit être activé par l'administrateur.
8. Gantt : une galerie aplatie (gabarit 22 px) avec un SVG de 375 octets par ligne, l'axe en image fixe, des labels natifs et un bouton transparent par barre ; un SVG unique est rejeté (pas de défilement, pas de clic).
