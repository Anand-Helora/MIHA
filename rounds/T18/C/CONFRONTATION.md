# T18, équipe C, tour 2 : confrontation avec A et B, et classeur v2

Lu : `A/PROPOSITION.md` et `A/CONFRONTATION.md` (A1 à A5 et les v2), `B/PROPOSITION.md` (`planning_*.png`, `diagnostic_T17_annote.png`) et `B/CONFRONTATION.md` §2 (contenu exact de la feuille « Échéances »), et les décisions d'Anand de 20 h 03, 20 h 08, 20 h 09 et 20 h 16. Ont aussi compté les arbitrages du coordinateur (lien justificatif ↔ journal, droits de dépôt, lien par n° de projet).

Livré dans `rounds/T18/C/` :
- ce document ;
- `SCHEMA_SHAREPOINT.md` : le schéma consolidé avec A, prêt à créer ;
- le classeur v2 rempli (`Projets_HELORA_modele.xlsx` et `.pdf`, 16 pages, images dans `pages/`) ;
- le modèle vide v2 (`MIHA_Projets_Modele_v2.xlsx` et `.pdf`, 11 pages, images dans `pages/modele_vide/`) ;
- le générateur `gen_classeur.py`.

La v1 est conservée dans `/tmp/t18c/v1/`, hors livrable.

`PROPOSITION.md` reste celle du tour 1. Ce document la **remplace** sur les sauts du registre, le flux, l'Office Script, la bibliothèque et les listes. Le détail des listes est dans `SCHEMA_SHAREPOINT.md`.

---

## 1. Accords

| Avec | Point | Commun aux équipes |
|---|---|---|
| A, B | Un seul export, sans choix de portée | Le bouton « Exporter le classeur » de A ouvre les états de C : en cours, prêt, à vérifier, erreur. Le planning de B n'a plus de bouton « Synthèse A4 ». |
| A, B | Phase ordinale, rampe d'une seule teinte, position = phase | A : jauge de 4 cases allumées jusqu'à la phase. B : 4 crans et le mot. C v2 : **la même jauge**, dans le registre, les échéances, les en-têtes de la page Phases et les tuiles de L'essentiel. |
| A | Un compte par règle, sans total mélangé | A retire son « 13 à surveiller ». Les règles A à D et leurs lettres sont les mêmes à l'écran et sur papier : A 3, B 10, C 2, D 13. |
| A | Vide ≠ 0 €, n/N, seuils lus dans les paramètres | La page Méthode imprime les valeurs de « MIHA - Paramètres » en vigueur à l'export. |
| A | Le lien du classeur ouvre la vue projet par le **n° de projet** (Title) | Colonne « Ouvrir dans MIHA » du registre : `HYPERLINK(pAdresse & "?projet=" & [@N°])`. MIHA lit `Param("projet")` (A, §4.2). |
| B | Dates réelles seulement ; « fin dépassée » est un fait, jamais un « retard » ; aucun montant, **aucune barre** | La feuille « Échéances des projets datés » est construite d'après le texte exact de B (`B/CONFRONTATION.md` §2). |
| A, B | Nature (6 valeurs), « Mise à jour » au lieu de « Lot » à l'écran | Le Journal du classeur a les colonnes Nature et « Mise à jour ». Le mot « Lot » n'y apparaît pas. |

## 2. Désaccords, et comment ils ont été tranchés

| # | Point | Ma position au tour 1 | Décision | Ce que fait la v2 |
|---|---|---|---|---|
| 1 | Échelle de phase sur papier | Un point dans la colonne de la phase | Coordinateur : même signe que A si Excel le permet. A acceptait le point. | Jauge de A : `■■■□`. Chaque case allumée prend la teinte de son rang (rampe claire de A : `#5AA6A0`, `#2B7C77`, `#135753`, `#062F2C`) ; les cases vides sont grises `#B7C7C9`. C'est un format de nombre `"■";;"□";` et une seule règle de mise en forme conditionnelle, donc le même rendu dans Excel et LibreOffice. |
| 2 | Tri dans un hôpital | Phase, puis n° | A : on peut garder les deux. Coordinateur : même ordre que A. | Phase, puis **budget décroissant, puis budgets vides par n°**, comme l'écran de A. C'est écrit dans le chapeau du registre. |
| 3 | Registre : un hôpital par bloc (6 pages) | Je le défendais | **Anand, 20 h 09 : continu.** | 4 pages sans saut manuel. La ligne de titre est répétée et l'hôpital est rappelé sur chaque ligne. Le début de chaque hôpital reste marqué par un filet et le nom en gras. |
| 4 | Lien justificatif ↔ journal | Recherche multiple `LigneJournal` | A, puis le coordinateur : colonne texte `MiseAJour`. La recherche multiple n'est pas délégable. | Adopté dans `SCHEMA_SHAREPOINT.md`. La recherche simple vers le projet est gardée. `ChampConcerne` et `Sens` sont retirés, car redondants avec les lignes de la même mise à jour. |
| 5 | Qui dépose un justificatif | Le suivi budgétaire | **Anand, 20 h 09 : tout le monde.** | Droit « Ajouter » pour tous les utilisateurs du module sur le dossier Justificatifs. Lecture seule sur les exports, qui sont écrits par la connexion de service du flux. |
| 6 | Purge des exports après 12 mois | Je la proposais | **Anand : on garde tout.** | La colonne Conservation est retirée. Aucune purge. Les versions SharePoint sont activées. |
| 7 | PDF | Option P2 | **Anand, 20 h 16 : oui, même bouton.** | Étape incluse dans le flux (section 4). Le classeur est déjà réglé pour donner 16 pages A4. |
| 8 | Nom du lanceur | Dans le bloc « Export » en bas de la garde | **Anand : sur la garde.** | Bloc « EXPORTÉ PAR … LE 9 décembre 2026 à hh:mm », à la même taille que la date du suivi. |
| 9 | Échéances : frise mensuelle ou tableau seul | J'avais d'abord dessiné une frise neutre, un mois par case | **B : aucune barre**, puisqu'un Gantt imprimé referait les défauts du diagnostic. Le coordinateur demande de construire d'après le texte de B. | Frise retirée. La feuille suit B : titre, chapeau, 8 tuiles, `tEcheances` à 12 colonnes, lignes de pied, 4 contrôles de plus. Mes trois écarts de mise en page sont listés au §3. |

## 3. Ce que je reprends, et la v2 page par page

**De A** :
- la jauge et sa rampe claire ;
- l'ordre de tri ;
- les **paramètres du module**, désormais imprimés dans `tParametres` et lus par les formules :
  - `pSeuil` : seuil d'estimation, 10 % ;
  - `pSeuilEngage` : seuil d'engagement, 0 % ;
  - `pFactureEngage` : « facturé > engagé → à vérifier », activé ;
  - « budget 0 € » : règle fixe ;
  - justificatif « demandé, jamais obligatoire » ;
  - suivi ancien désactivé ;
- les 6 natures ;
- le libellé « Mise à jour » ;
- le lien `?projet=<n°>`.

Les règles A et C du contrôle se recalculent avec ces paramètres ; le contrôle reste identique sur les 19 indicateurs du tour 1, et sur les 4 ajoutés pour B.

**De B** : la feuille **« Échéances des projets datés »**, construite d'après `B/CONFRONTATION.md` §2 :
- après Points d'attention, avant Registre ; A4 paysage, échelle 100 %, marges 0,45 po ;
- chapeau calculé : « 37 projets en cours ont un Début sur 119 ; 32 ont aussi une Fin. Classés par échéance au 09/12/2026, les fins dépassées en tête… » ;
- **8 tuiles**. Une tuile dont le groupe est vide n'est pas remplie : nombre absent, libellé grisé ;
- **`tEcheances`, 12 colonnes, aucun montant**. Échéance et N° sont écrits par le flux à partir de `ProjEcheances(t)` de B (paramètre JSON `Echeances`). Intitulé, Hôpital, Phase, Début et Fin sont relus dans `tProjets`. Une Fin vide s'affiche « non renseignée » en italique gris ; une fin dépassée est en rouge **et** gras. La colonne « État de la fin » écrit le mot (« dépassée », « à venir », « non renseignée ») : l'état ne dépend pas de la couleur ;
- un groupe n'est jamais coupé ;
- **4 contrôles de plus** dans `tControle` : projets datés 37, projets avec une Fin 32, fins dépassées 3, lignes de `tEcheances` 37. Le contrôle passe à **23 indicateurs**, tous identiques.

Comptes relus dans la page, identiques à B : fin dépassée **3** (000210, 000231, 000103) · fin d'ici au 31/12/2026 **7** · T1 2027 **12** · T2 2027 **8** · T3 2027 **1** · T4 2027 **1** · fin non renseignée **5** · sans dates **82** (Jolimont 21, Lobbes 11, Nivelles 10, Tubize 7, Kennedy 8, Constantinople 9, Warquignies 14, Labo de Nimy 1, Groupe HELORA 1).

Mes **écarts de mise en page** par rapport au texte de B, tous pour la lisibilité imprimée et sans toucher au contenu :
1. Les 8 tuiles sont sur **2 rangées de 4**, calées sur les groupes de colonnes du tableau. Une rangée de 8 tuiles égales est impossible en cellules, car l'Intitulé est une seule colonne de 310 px.
2. La ligne « Sans dates… par hôpital » et les **3 règles de lecture** sont placées **sous les tuiles**, et non sous le tableau. Sinon, ces 4 lignes seules auraient fait une 3e page. Le tableau tient donc en 2 pages, avec le saut **avant « Fin en T1 2027 »** (B l'annonçait avant T2, avec des tuiles sur une seule rangée).
3. La jauge `■■■□` est **avant** le mot de la phase, comme au Registre et chez A (B la mettait après). L'Intitulé passe de 330 à 310 px pour que les 12 colonnes tiennent dans la largeur.

Le classeur garde donc **16 pages**, et non 18 comme B l'estimait : le registre continu tient en 4 pages au lieu de 6, et les échéances en 2.

Limite à suivre : les tuiles couvrent la fin du trimestre en cours et les 4 trimestres suivants. Une fin plus lointaine (aucune aujourd'hui) serait bien dans le tableau, mais dans aucune tuile. Le contrôle « Lignes de `tEcheances` » ne le verrait pas ; il faudrait alors une tuile « Plus tard ».

| Page | Feuille | Orientation | Changement v2 |
|---|---|---|---|
| 1 | Garde | portrait | Bloc « Exporté par / le » ; sommaire de 9 sections ; ligne « PDF » |
| 2 | Essentiel | portrait | Tuiles de phase avec la jauge de A ; règles A et C paramétrées |
| 3 | Phases | portrait | En-têtes « ■■□□ / Programmation » (jauge, puis le mot) ; graphique dans la rampe de A |
| 4–5 | Montants, Écarts | paysage | inchangées |
| 6–7 | Attention | paysage | Libellés A et C avec leurs paramètres |
| 8–9 | **Échéances des projets datés** (nouvelle, B) | paysage, 100 % | 8 tuiles, ligne « Sans dates », 3 règles, `tEcheances` (37 lignes, 12 colonnes, aucun montant) ; saut avant « Fin en T1 2027 » |
| 10–13 | Registre | paysage, 95 % | **Continu, 4 pages**, jauge de A, tri de A ; le n° reçoit un lien hypertexte posé par le script (section 4) |
| 14 | Journal | paysage, 95 % | 12 colonnes, dont **Nature** et **Mise à jour** ; bloc « Comment lire les colonnes » |
| 15–16 | Méthode | portrait | 17 paramètres d'export et de module ; règle R4 paramétrée ; **23 contrôles** ; le saut de page est passé avant les règles |

**Vérifié** :
- `recalc.py` en locale française : 1 729 formules et 0 erreur dans le classeur rempli ; 536 formules et 0 erreur dans le modèle vide ;
- page Méthode : « Contrôle réussi : les 23 indicateurs sont identiques » ;
- structure : 6 tableaux nommés (`tProjets`, `tSurveiller`, `tEcheances`, `tJournal`, `tParametres`, `tControle`), en-têtes conformes, aucune fusion dans un tableau, 13 noms définis (dont `pAujourdhui = INT(pExportLe)`) ;
- PDF en 16 pages, **chaque page regardée**.

Corrigé en route :
- les cases de la jauge rendues en « ### » : colonnes de 13 px réels, passées à 18 ;
- la feuille Échéances coupée en largeur (21 pages) : l'Intitulé est ramené à 310 px ;
- la ligne « Sans dates » coupée : passée sur 2 lignes ;
- les en-têtes de phase qui se chevauchaient : passés sur deux lignes ;
- la page Méthode passée à 3 pages : le saut de page a été déplacé et les lignes de contrôle resserrées.

Constat utile pour la suite : LibreOffice dessine les colonnes environ 7 % plus larges qu'Excel. Une feuille qui tient dans le PDF de vérification tiendra donc aussi dans Excel.

**Non vérifié** : le rendu dans Excel lui-même (hauteur automatique des lignes, mise en forme conditionnelle avec « interrompre si vrai », liens hypertextes posés par le script).

## 4. Flux et Office Script : ce qui change pour la v2

Tout ce qui n'est pas listé ici reste comme dans `PROPOSITION.md` §9 et §10.

**Flux `MIHA_Projets_ExportExcel`** :
1. Les paramètres du module sont lus dans « MIHA - Paramètres » par le flux, qui les envoie dans `Parametres` :
   - `Seuil estimation > budget` ;
   - `Seuil engagé > budget` ;
   - `Facturé > engagé : à vérifier` ;
   - `Justificatif` ;
   - `Suivi ancien` ;
   - `Adresse de MIHA (vue projet)`.

   Ce sont les mêmes valeurs que celles utilisées par MIHA pour calculer `Surveiller` et `Controle`.
2. **Connexions.** Les actions SharePoint, Excel et OneDrive utilisent la **connexion de service du module** (compte « MIHA », à désigner par l'administrateur), et non celle de l'utilisateur. Les utilisateurs n'ont donc que la lecture sur les exports, comme l'a arbitré le coordinateur. Le nom et l'adresse du lanceur viennent toujours de l'en-tête de l'appel (`x-ms-user-name`, `x-ms-user-email`) et vont sur la garde.
3. **PDF, étape incluse** (Anand, 20 h 16), à vérifier au premier essai :
   - après le script : SharePoint « Obtenir le contenu du fichier » ;
   - OneDrive Entreprise « Créer un fichier », dans un dossier temporaire du compte de service ;
   - « Convertir un fichier », type PDF ;
   - SharePoint « Créer un fichier » `Exports/<aaaa>/Projets_HELORA_<date>_e<ID>.pdf`, avec TypeFichier = PDF et ExportId ;
   - OneDrive « Supprimer le fichier » temporaire.

   La conversion imprime les zones d'impression réglées, soit 16 pages.
4. Statut :
   - **Prêt** si le contrôle commence par « Contrôle réussi » ;
   - sinon **À vérifier** : le classeur et le PDF sont gardés, aucun mail n'est envoyé ;
   - **Erreur** dans l'étendue Intercepter.

   « Journal des exports » reçoit LienClasseur et LienPDF.
5. Plus de purge.

**Office Script `RemplirClasseurProjets` v2** (changements par rapport à `PROPOSITION.md` §10) :
```ts
// 1. tri de A : hôpital, phase, budget décroissant, budgets vides par n°
P.sort((a, b) => rang(SITES, a.site) - rang(SITES, b.site) || rang(PHASES, a.phase) - rang(PHASES, b.phase)
  || (a.budget === null ? 1 : 0) - (b.budget === null ? 1 : 0) || (b.budget ?? 0) - (a.budget ?? 0) || a.no.localeCompare(b.no));
// 2. tProjets : 21 colonnes (jauge F, Pg, Pj, E avant Phase ; Écart calculé)
remplir(workbook, "tProjets", P.map(p => [p.hopital, p.no, p.titre, null, null, null, null, p.phase, p.fm ?? "", serie(p.debut),
  serie(p.fin), val(p.budget), val(p.revue), val(p.engage), val(p.facture), p.bassin, p.site, p.ville ?? "", p.pole ?? "",
  serie(p.suivi), null]));
// 3. tEcheances (B) : MIHA envoie les groupes déjà triés par ProjEcheances(t), paramètre JSON « Echeances » [{echeance, no}] ;
//    le script écrit ces 2 colonnes, le modèle relit le reste dans tProjets
const EC: { echeance: string; no: string }[] = JSON.parse(echeances);          // 6e paramètre de main()
remplir(workbook, "tEcheances", EC.map(e => [e.echeance, e.no, null, null, null, null, null, null, null, null, null, null]));
// 4. tJournal : 12 colonnes, de la plus récente à la plus ancienne ; « Mise à jour » lisible à partir du Lot aaaammjj-hhmmss-nnn
const maj = (l: string | null): string => l && l.length >= 19
  ? `${l.substring(6, 8)}/${l.substring(4, 6)}/${l.substring(0, 4)} ${l.substring(9, 11)}:${l.substring(11, 13)} · ${l.substring(16)}` : (l ?? "");
remplir(workbook, "tJournal", J.length
  ? J.map(j => [serie(j.evt), j.no, j.site, j.champ, j.nature ?? "", j.avant, j.apres, j.motif, maj(j.lot), j.fichier, j.auteur, j.justificatif ?? ""])
  : [["Aucune modification réelle enregistrée à ce jour.", "", "", "", "", "", "", "", "", "", "", ""]]);
// 5. pagination : registre continu (aucun saut), points d'attention par règle, échéances par groupe (3 lignes de titre répétées)
workbook.getWorksheet("Registre").removeAllHorizontalPageBreaks();
zone(workbook, "Registre", "tProjets", "O");
paginer(workbook, "Attention", "tSurveiller", "Règle", "J", 1, 1);
paginer(workbook, "Échéances", "tEcheances", "Échéance", "L", 1, 1);
// 6. lien du n° vers la vue projet de A, par le n° (Title) : Registre → onglet Journal, Échéances → onglet « Dates et suivi » (B)
const adr = String(K["Adresse de MIHA (vue projet)"] ?? "");
if (adr) { lier(workbook, "tProjets", adr, "journal"); lier(workbook, "tEcheances", adr, "dates"); }

function lier(workbook: ExcelScript.Workbook, nom: string, adr: string, onglet: string) {
  const c = workbook.getTable(nom).getColumnByName("N°").getRangeBetweenHeaderAndTotal();
  const v = c.getValues();
  for (let i = 0; i < v.length; i++) {
    const n = String(v[i][0]);
    if (n) c.getCell(i, 0).setHyperlink({ address: `${adr}?projet=${n}&onglet=${onglet}`, textToDisplay: n });
  }
}
```
`main()` reçoit un 6e paramètre, `echeances`. Le flux reçoit donc de l'appli un 10e paramètre, `Echeances`, produit par `ProjEcheances(t)`, la fonction même qui ordonne la galerie du planning (B). Côté appli (A), `Param("onglet")` doit être lu à l'ouverture d'un lien du classeur (B, désaccord léger, accepté). Les liens sont des écritures : Office Scripts les envoie par lots, sans aller-retour par ligne.
`paginer` reçoit un dernier argument : le nombre de lignes de titre répétées (1 partout). `zone()` fixe seulement la zone d'impression. Le registre n'a **aucun** saut manuel (Anand, 20 h 09).

## 5. Demandes aux autres équipes

- **A** :
  - l'adresse de l'appli MIHA (`pAdresse`) pour activer la colonne « Ouvrir dans MIHA » ;
  - la lecture de `Param("projet")` au démarrage (déjà écrite dans A §4.2) ;
  - les clés de « MIHA - Paramètres » telles que fixées dans `SCHEMA_SHAREPOINT.md` §3 (mêmes noms des deux côtés).
- **B** :
  - accepter les 3 écarts de mise en page du §3 : tuiles sur 2 rangées, règles sous les tuiles, jauge avant le mot ;
  - confirmer le format du JSON `Echeances` (`[{"echeance":"Fin dépassée","no":"000210"},…]`) ;
  - la clé de l'horizon du planning est `Projets.PlanningHorizonMois` (0 = calé sur les dates), comme B la nomme ; elle figure dans `SCHEMA_SHAREPOINT.md` §3.

## Résumé (8 lignes)
1. Le classeur v2 fait 16 pages A4 ; recalcul : 1 729 formules et 0 erreur ; contrôle MIHA contre classeur : 23 / 23 identiques.
2. Les phases se lisent comme dans A : jauge `■■■□` dans la rampe de A, même ordre de tri.
3. Nouvelle feuille « Échéances des projets datés », d'après le texte de B : 8 tuiles, 12 colonnes, aucun montant, aucune barre ; comptes 3 / 7 / 12 / 8 / 1 / 1 / 5 / 82.
4. Le registre est continu, sur 4 pages (Anand, 20 h 09), avec la ligne de titre répétée et l'hôpital sur chaque ligne.
5. Journal : colonnes Nature (6 valeurs de A) et « Mise à jour » ; le mot « Lot » n'apparaît pas.
6. La page de garde donne le nom du lanceur ; le PDF est produit par le même bouton (étape du flux).
7. Lien justificatif ↔ journal par la colonne texte `MiseAJour` ; tout le monde dépose ; on garde tout, sans purge.
8. Le schéma définitif est dans `SCHEMA_SHAREPOINT.md` ; le rendu dans Excel lui-même reste à essayer.
