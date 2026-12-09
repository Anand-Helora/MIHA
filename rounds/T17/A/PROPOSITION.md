# T17, table A : module Projets, angle « le suivi budgétaire qui encode »

Maquette seulement (aucune modification de Power Apps, de SharePoint ni de `tools/`). Données : `rounds/T17/data/projets_actifs.json`
(119 projets en cours), carte `carte_gpt.svg` + `positions.json`. Tous les chiffres des maquettes sont calculés depuis ce JSON par
`a_t17.py` ; la seule valeur saisie (135 000 €) est celle de la ligne fictive du journal et elle est marquée « exemple ».

Livrables de ce dossier :
| Fichier | Écran | Thème |
|---|---|---|
| `maquette_1_file_de_travail_sombre.html` / `.png` | E1 File de travail du suivi budgétaire (carte qui filtre) | sombre |
| `maquette_1b_carte_filtre_KEN.png` | E1 après clic sur la bulle KEN (preuve que la carte filtre la file **et** le bandeau) | sombre |
| `maquette_2_fiche_encodage_sombre.html` / `.png` | E2 Fiche projet 000021 + journal + panneau « Mettre à jour » ouvert | sombre |
| `maquette_3_saisie_serie_clair.html` / `.png` | E3 Saisie en série par fichier (onglet Bassin Est) | clair |
| `a_t17.py` | générateur (lit le JSON, écrit les HTML, rend les PNG avec Playwright) | |

Dans le HTML de E1, la carte est cliquable : bulle = filtre par hôpital, commune colorée = filtre par ville, second clic ou « × » = retour à tous ; les onglets de la file sont cliquables ; `?site=CHW&f=ecart` ouvre un état précis.

---

## Constats sur les données qui pèsent sur l'encodage

1. **Couverture faible** : Budget TVAC 57/119, Estimation revue 24/119, Engagé 41/119, Facturé 45/119 ; **51 projets n'ont aucun des 4 montants**. Par hôpital (Budget renseigné / en cours) : KEN 19/25, CHJ 13/25, CHN 7/13, CON 6/14, CHW 6/20, CHL 3/13, CHT 2/7, LNI 1/1, HEL 0/1. La carte affiche cette part en anneau chaud autour de chaque bulle : l'encodeur voit d'un coup où sont les trous (CHW, CHL).
2. **Budget à 0** : 000209 (KEN, Révisions barrières et parkings Kennedy) a Budget TVAC = 0 et Estimation revue = 550 000 €. Il compte comme « renseigné » dans 57/119 ; l'écart se calcule (+550 000 €) mais aucun taux (division par 0). La maquette l'écrit dans l'aide de l'onglet Écarts.
3. **Facturé = 0** sur 13 projets (ex. 000194, 000120) : 0 est une valeur, pas un vide. Affichage « 0 € », jamais « vide ».
4. **Dépassements** (4) : Engagé > Budget pour 000068 (108 140 / 80 000 €), 000199 (2 382 169 / 2 291 667 €), 000234 (2 410 812 / 2 400 000 €) ; Facturé > Engagé pour 000249 (75 208 / 68 456 €).
5. **N° FM provisoire** : 45 « XX/XXXXXXX » + 1 vide (000136) = 46. Plusieurs projets partagent un N° FM (000021 et 000139 : 24/3001202). Le rapprochement avec le fichier de contrôle doit se faire **par n° de projet** (Title), le N° FM n'est pas une clé.
6. **La ligne fictive du journal contredit la liste** : elle écrit Estimation revue 120 000 € → 135 000 € pour 000021, alors que la liste n'a pas d'estimation revue pour 000021. Règle [P1-c] ci-dessous : l'« avant » est toujours relu dans la liste au moment d'écrire, jamais tapé.
7. **Date de suivi** : `SuiviBudgetAu` et `SourceSuivi` ne sont pas dans l'extrait JSON. L'onglet « Suivi ancien » affiche donc « n.c. » dans la maquette ; dans l'appli, compte = projets en cours dont `SuiviBudgetAu` est vide ou antérieur de plus de 30 jours à la date du dernier fichier (08/12/2026). Le relevé SharePoint dit « 100 lignes sans suivi » sur les 276 ; je ne connais pas la part sur les 119.

---

## Propositions

| Id | Priorité | Proposition | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [P1] | P1 | Bouton « Projets » : 6e nœud de la garde, entrée du rail et du panneau ouvert, mot-clé « Aller à » | Garde : 6 nœuds sur l'orbite de −75° à +75° par pas de 30°, aucun libellé coupé à 1366 × 768 ; rail : icône sous Environnement, barre active quand `gNav.Metier = "projets"` ; « Aller à » accepte `000021` et `24/3001202` | S | Moyen : l'orbite passe de 5 à 6 nœuds, positions à recalculer dans `noeuds_garde` |
| [P2] | P1 | E1 File de travail : bandeau 5 chiffres + carte qui filtre + 7 onglets de file | Clic sur la bulle KEN : la file, les compteurs des onglets **et** le bandeau passent à 25 projets (Budget 16,92 M€, 19/25) ; second clic : retour à 119 | M | Faible |
| [P3] | P1 | E2 Panneau « Mettre à jour » : plusieurs champs d'un coup, avant → après, une ligne de journal par champ changé | Changer Estimation revue et Engagé avec un motif : 2 lignes dans le journal, même motif, même fichier, « avant » égal à la valeur de la liste ; bouton Enregistrer inactif tant que motif ou date de l'événement manque | M | Moyen : écriture en deux listes, voir [P1-c] |
| [P4] | P1 | E2 Fiche projet : montants, barre de consommation, phases, frise du journal (modèle Scr_Historique) | Pour 000021 : 51,0 % engagé, 30,9 % facturé, 60,7 % du facturé sur l'engagé ; « écart non calculable » car estimation vide ; la ligne fictive porte le badge FICTIF | M | Faible |
| [P5] | P2 | E3 Saisie en série par fichier : un onglet du fichier (bassin) à la fois, colonnes actuel / nouveau, collage depuis Excel, motif commun | Coller 3 lignes tabulées (n° projet, budget, estimation, engagé, facturé) : seules les cellules différentes sont marquées, le pied annonce « n changements → n lignes de journal » | L | Moyen : analyse du collage (Split sur Char(9)/Char(10)), formats « 1 167 650,00 » |
| [P6] | P2 | Carte : une bulle par hôpital (KEN et CON séparés à Mons, LNI à Nimy) + anneau de couverture | 8 bulles pour 9 sites (HEL hors carte, signalé sous la carte) ; anneau = Budget renseigné / en cours | S | Faible |
| [P7] | P2 | Contrôles avant enregistrement (« Vérifier ») | Engagé > Budget, Facturé > Engagé, saut de phase en arrière, montant négatif : avertissement nommé, enregistrement possible seulement si le motif le mentionne (case « je confirme ») | S | Faible |
| [P8] | P3 | Tendance depuis le journal pour la direction (courbe Engagé / Facturé par date de fichier) | Visible seulement quand le journal a au moins 2 dates de fichier réelles (`Donnée fictive = Non`) ; sinon texte « pas encore d'historique » | M | Faible |

### [P1-c] Règle d'écriture (le cœur de l'angle « encodage »)
1. À l'ouverture du panneau, MIHA lit le projet (`LookUp('Liste des projets', ID = x)`) et garde ces valeurs comme « actuelles ».
2. À l'enregistrement, MIHA **relit** le projet. Si une valeur actuelle a changé entre-temps : arrêt, message « Le projet a été modifié par <Editor> à <Modified>. Rouvrez la mise à jour. » Pas d'écrasement silencieux.
3. Un champ est « changé » si nouvelle ≠ actuelle (vide ≠ 0). Pour chaque champ changé, une ligne du journal : Title = `<site> – <n° projet> – <champ>`, Projet (lookup), Site (texte), Champ modifié, Ancienne valeur (texte, vide écrit « vide »), Nouvelle valeur, Motif, Fichier de contrôle budgétaire, Date du fichier de contrôle budgétaire, Date de l'événement, Donnée fictive = Non.
4. Puis un seul `Patch` du projet avec tous les champs changés + `SuiviBudgetAu` = date du fichier + `SourceSuivi` = « <fichier> · <onglet> · ligne <n> » (même format que l'existant).
5. Ordre et erreurs : `IfError(Patch(projet) ; ForAll(changements ; Patch(journal ; Defaults(journal) ; …)) ; Notify("Échec : rien n'est écrit si le projet a échoué ; journal incomplet signalé"))`. Si le projet est écrit et une ligne de journal échoue, bandeau rouge persistant avec le bouton « Réécrire le journal » (les lignes en attente restent dans une collection `colJournalAttente`).
6. `SuiviBudgetAu` change à chaque enregistrement mais **n'écrit pas** de ligne de journal (c'est une conséquence, pas une décision) ; la phase, elle, en écrit une.

### Règles de calcul (affichées dans les écrans)
- **Écart** = Estimation revue TVAC − Budget TVAC, seulement si les deux existent (13 projets sur 119 ; 000209 a un budget à 0). Texte quand ce n'est pas le cas : « écart non calculable ».
- **Taux d'engagement** = Engagé / Budget, si les deux existent et Budget > 0 (41 projets ; 000209, budget à 0, n'a pas d'engagé et n'entre donc pas dans le compte).
- **Taux de facturation** = Facturé / Budget (même condition, 45 projets) ; **Facturé sur engagé** = Facturé / Engagé si Engagé > 0.
- **Couverture** = n renseignés / n projets du périmètre ; elle accompagne **toujours** une somme (« 38,48 M€ · 57 / 119 renseignés ») : une somme sans couverture ment par omission.
- Montants : séparateur de milliers espace fine, « € » ; en bandeau, M€ à 2 décimales avec la valeur exacte en info-bulle.

---

## Écrans (1366 × 768) : zones et textes exacts

En commun (repris des maquettes T12–T16) : en-tête 0,0,1366,56 (marque 8,8,118,40 ; séparateur 132,16 ; emblème du métier Projets 146,14,28,28 ; fil d'Ariane dès x 184 avec cotes ⊢—⊣ ; « Aller à » 918,10,300,36, indice « Aller à : 000021, 24/3001202, urgences » ; thème 1230,8,128,40). Rail 0,56,56,712 : menu 0,64 ; métiers dès y 120, pas 48 ; **Projets à l'ordre 6**, le séparateur passe **avant l'ordre 7** (BIM, Éléments).

### E1 `Scr_Projets` : File de travail (maquette 1)
| Zone | x, y, w, h | Contenu |
|---|---|---|
| Titre | 72, 64, 860, 62 | « Suivi budgétaire » ; « 119 projets en cours · dernier fichier de contrôle : CB_P1 7 sites_TR 2026 3.xlsx · suivi au 08/12/2026 » (fichier et date = Max(SuiviBudgetAu) et sa SourceSuivi) |
| Boutons | 946, 74, 238, 40 / 1196, 74, 154, 40 | « Saisie en série par fichier » → E3 ; « Synthèse A4 » → écran imprimable (autre table) |
| Bandeau | 72, 132, 1278, 68 | 5 cellules : Projets en cours 119 ; Budget TVAC 38,48 M€ · 57 / 119 renseignés ; Estimation revue TVAC 19,56 M€ · 24 / 119 ; Engagé TVAC 18,16 M€ · 41 / 119 ; Facturé TVAC 5,12 M€ · 45 / 119 ; barre de couverture 3 px sous chaque cellule. **Suit le filtre de la carte** |
| Carte | 72, 208, 500, 544 | « Carte des projets en cours » ; « Clic sur une bulle ou une commune : filtre la file de travail » ; SVG 498 × 387 (viewBox 70 14 540 420 de la carte GPT) ; légende Bassin Est · 58 / Bassin Ouest · 60 / anneau « part avec Budget TVAC » ; « Hors carte : HEL · transversal groupe, 1 projet (000000, non ventilé) » ; ligne « Filtre : » avec puce et « × » |
| File | 584, 208, 766, 544 | Onglets soulignés : Budget à encoder 62 · Aucun montant 51 · Écarts 13 · Dépassements 4 · FM provisoire 46 · Tous 119 · Suivi ancien (n.c. dans la maquette) ; ligne d'aide propre à l'onglet ; en-têtes Projet · intitulé / Site · phase / Budget / Estimation / Engagé / Facturé ; lignes de 46 px (n° gras + N° FM, intitulé tronqué, site + ville, phase, 4 montants, écart signé sous l'estimation, badge « engagé > budget » / « facturé > engagé ») ; pied « 62 projets dans la file · Budget TVAC renseigné : 0 / 62 » et « Clic sur une ligne : fiche du projet · Entrée : mettre à jour » |

Tri : phase (Exécution, Projet, Programmation, Faisabilité) puis n° ; onglet Écarts : écart absolu décroissant (000180 CHN +2 925 300 € en tête).
Cas vides : montant absent = « vide » en italique `Vide` ; file vide = « Rien à encoder ici pour ce filtre. » centré ; aucun projet sur un site filtré = bulle grisée non cliquable.
Power Apps : carte = `Image` avec `CarteSvg(colProjets; gFiltreSite)` (UDF, comme `CoupeSvg`) ; 8 boutons transparents ronds posés sur les bulles (positions fixes en table `SitesCarte {Code; X; Y; R}` calculées à l'échelle 498/540). Les communes, cliquables dans le HTML, ne le sont pas dans Power Apps (un polygone ne reçoit pas le clic) : la bulle suffit. Les 276 lignes tiennent sous 500 : `ClearCollect(colProjets; 'Liste des projets')` une fois au `OnVisible`, puis tout se filtre en local.

### E2 `Scr_Projet` : fiche + panneau « Mettre à jour » (maquette 2)
| Zone | x, y, w, h | Contenu |
|---|---|---|
| Retour, titre | 72,72,52,40 / 138,64,740 | « 000021 · URGENCES Rénovation » ; « N° FM 24/3001202 · CHJ La Louvière · Bassin Est · Pôle Hospitalier » |
| Montants | 72, 132, 800, 68 | Budget TVAC 1 167 650 € « référence des calculs » ; Estimation revue « non renseigné » « écart non calculable » ; Engagé 595 226 € « 51,0 % du budget » ; Facturé 361 199 € « 60,7 % de l'engagé » |
| Consommation | 72, 208, 800, 132 | barre budget = 100 % (cote chaude à droite), engagé (accent 35 %), facturé (accent plein) ; « taux = montant / Budget TVAC, si les deux existent » ; frise des phases Idée → Clôturé, phase actuelle en accent |
| Journal | 72, 348, 800, 404 | « Journal des modifications » « 1 ligne pour ce projet, fictive · du plus récent au plus ancien » ; colonnes Date · source / Champ · fichier / Avant → après · motif / Par · titre ; point de frise plein = enregistré, pointillé = aperçu de ce qui va s'écrire (badge « aperçu, non enregistré ») ; ligne fictive avec badge FICTIF |
| Panneau | 886, 64, 480, 704 | « Mettre à jour le projet 000021 » ; 1 · Source (fichier en liste déroulante des `SourceSuivi` connus + saisie libre, onglet, n° de ligne, date du fichier, date de l'événement) ; 2 · Valeurs (Budget, Estimation revue, Engagé, Facturé, Phase, Suivi budgétaire au = date du fichier, « auto ») avec valeur actuelle à gauche, flèche chaude, champ vide = « inchangé » ; 3 · Motif (obligatoire, 3 puces qui préremplissent : Contrôle budgétaire / Révision d'estimation / Correction d'encodage) ; pied « 1 champ changé → 1 ligne de journal » + manques en rouge ; Annuler / Enregistrer (inactif tant qu'il manque quelque chose) |

Cas vides : aucun journal = « Aucune modification enregistrée pour ce projet. La première mise à jour créera la première ligne. » ; budget vide = barre remplacée par « Pas de Budget TVAC : aucun taux calculable » ; budget à 0 = « Budget TVAC à 0 € : taux non calculables ».

### E3 `Scr_ProjetsSerie` : saisie en série (maquette 3, thème clair)
| Zone | x, y, w, h | Contenu |
|---|---|---|
| Titre, étapes | 72,64 / 1010,78 | « Saisie en série par fichier » ; « Reporter un onglet du fichier de contrôle budgétaire, projet par projet, avec un motif commun » ; étapes 1 Fichier · 2 Onglet · 3 Valeurs · 4 Motif |
| Source | 72, 132, 1278, 64 | Fichier, date du fichier, onglet (Bassin Est 58 / Bassin Ouest 60 / Non ventilé 1), « Coller les colonnes depuis Excel », « Colonnes : n° projet ou N° FM, Budget, Estimation, Engagé, Facturé » |
| Sites | 72, 206 | puces Tous · 58, CHJ · 25, CHL · 13, CHN · 13, CHT · 7 ; légende colonne grise / blanche |
| Grille | 72, 242, 1278, 450 | Projet · N° FM · intitulé (280) / Site · phase (86) / Ligne (52) / 4 × (actuel, nouveau) à 100 / État (60) ; cellule modifiée : filet chaud ; ligne modifiée : barre chaude à gauche |
| Pied | 72, 700, 1278, 56 | « 1 changement sur 1 projet → 1 ligne de journal » « 58 projets dans l'onglet · 57 inchangés » ; motif commun obligatoire ; date de l'événement ; Vérifier ; « Enregistrer 1 changement » |

Power Apps : galerie verticale (pas de table éditable) avec 4 `TextInput` par ligne liés à une collection `colSerie` ; le collage remplit `colSerie` par `ForAll(Split(txt; Char(10)); …)` et rapproche par n° de projet (puis N° FM seulement s'il est unique). L'enregistrement applique [P1-c] projet par projet dans un `ForAll` ; un compteur « 12 / 18 écrits » reste visible.

---

## Icône « Projets » (proposition)
Une **grue de chantier** : lisible à 22 px, aucune autre icône de MIHA ne l'emploie, elle dit « projet en cours de réalisation » sans chiffre. Détail chaud : la **charge levée** (le projet qu'on fait avancer).
Grille 24, trait 1,5, bouts et angles arrondis, sans remplissage, aucun `<text>` ; 3 px de marge en haut (y 4) et à gauche (x 4).

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5" stroke="#E4EEEE"/><path d="M15 11.5h4V15h-4z" stroke="#E39A4B"/></svg>
```
Thème clair : trait `#044550`, détail `#B8610F`. Pour `Emblemes` (même format que `tools/miha_t12.py`) :
`('projets', 'Projets', 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z')`.

Garde à 6 nœuds (cx 869, cy 383, R 285, angles −75°, −45°, −15°, 15°, 45°, 75°) : centres arrondis Locaux (943, 108), Sécurité incendie (1071, 181), Entretien (1144, 309), Maintenance (1144, 457), Environnement (1071, 585), **Projets (943, 658)** ; libellé de Projets à y 716 < 768. Les points chauds des rayons gardent la même suite, plus 0,50 pour le 6e.

## Hors de mon angle (à arbitrer avec les tables B et C)
Vue Direction de Département (périmètre bassin/site, projets à risque) et synthèse A4 de la Haute direction : E1 filtré par la carte en donne déjà la base (le bandeau suit le filtre). Je n'ai pas fait de maquette dédiée.
