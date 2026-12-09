# T17, table B : module Projets vu par la direction de Département et la Haute direction

Maquette seulement. Angle de la table : **consultation** (lecture en 10 secondes, chiffres consolidés honnêtes, atlas avec carte interactive, synthèse A4). L'encodage du suivi budgétaire est décrit en [P9] pour que le module reste cohérent, mais il n'est pas maquetté ici.

## Fichiers livrés (`rounds/T17/B/`)
| Fichier | Contenu |
|---|---|
| `atlas.html` | Écran 1 « Atlas des projets ». Carte cliquable, survol, filtres, répartition, à surveiller, liste de la sélection. Bouton de thème actif. Paramètres de démonstration : `?clair`, `?metric=budget`, `?site=KEN` |
| `direction.html` | Écran 2 « Pilotage par hôpital » : tableau bassin/hôpital, écarts par projet, couverture des données |
| `synthese.html` | Écran 3 « Synthèse A4 » : aperçu et options ; `?feuille` affiche la feuille seule (794 × 1123 px = A4 à 96 ppp). `window.print()` imprime la feuille seule (`@page A4`) |
| `gantt.html` | Écran 4 « Planning des projets » (Gantt) avec les **vraies dates** de `data/dates_projets.json` et `data/suivi_au.json`. Paramètres : `?clair`, `?mois`, `?site=KEN` |
| `export.html` | Écran 5 « Exporter vers Excel » : panneau d'export (portée, feuilles, livraison, états) avec un aperçu de la feuille Synthèse. `?feuille` montre la feuille Synthèse seule, en imitation Excel ; `?etat=cours`, `?etat=erreur`, `?portee=Est` |
| `atlas_sombre.png`, `atlas_clair_budget.png` (thème clair, bulles = budget, info-bulle Kennedy), `atlas_sombre_filtre_kennedy.png`, `direction_sombre.png`, `synthese_ecran_sombre.png`, `synthese_feuille_A4.png`, `gantt_sombre.png`, `gantt_clair_mois.png`, `export_panneau_pret.png`, `export_panneau_en_cours_bassin_est.png`, `export_panneau_erreur.png`, `export_excel_synthese.png` | Rendus Playwright (chromium), regardés avant livraison |

Les cinq pages lisent `projets_actifs.json` (119 projets), `positions.json` et les contours de `carte_gpt.svg`, intégrés tels quels ; le Gantt lit en plus `dates_projets.json` (37 projets datés) et `suivi_au.json` (70 dates de suivi). Aucun montant n'est saisi à la main : chaque chiffre affiché est calculé dans la page. Ce qui ne vient pas du JSON vient de la CONSIGNE : la date du suivi (08/12/2026), le nom du fichier de contrôle et le journal (2 lignes fictives).

## Chiffres de référence (calculés sur les 119 projets, à retrouver dans les PNG)
| Indicateur | Valeur | Base |
|---|---|---|
| Budget TVAC | 38 483 768 € (38,48 M€) | 57/119 renseignés |
| Estimation revue | 19 558 928 € | 24/119 |
| Engagé | 18 159 750 € | 41/119 |
| Facturé | 5 123 562 € | 45/119 |
| Écart estimation revue − budget | **+5 744 718 €** (9 235 510 → 14 980 228 €) | 12 projets avec les deux montants et un budget > 0 |
| Taux d'engagement | 57,5 % (18 159 750 / 31 580 111) | 41 projets |
| Taux de facturation | 15,5 % (5 123 562 / 33 113 111) | 45 projets |
| À risque | 13 projets (3 engagé > budget : 000068, 000199, 000234 ; 10 estimation > budget + 10 %) | |
| En exécution sans aucun montant | 13 | sur 49 en exécution |
| Incohérences | 2 : 000209 (budget 0 € et estimation 550 000 €), 000249 (facturé 75 208 € > engagé 68 456 €) | |
| Aucun montant du tout | 51 projets | |
| N° FM provisoire « XX/… » | 45 (73 définitifs, 1 vide) | |

Piège évité : si l'on additionnait naïvement « estimation revue − budget » sur les 24 estimations, on soustrairait des budgets absents. Si l'on gardait 000209 (budget 0 €), on ajouterait 550 000 € d'« écart ». La maquette montre +5,74 M€ sur 12 projets et signale 000209 à part.

## Règles de calcul (identiques dans les 3 écrans, en pied de la synthèse A4)
- **R1 Renseigné** : un montant est renseigné s'il n'est pas vide. 0 € compte comme renseigné (13 facturés à 0 €). Toute somme s'affiche avec sa couverture `n/N`, où N est le nombre de projets du périmètre. **Un vide n'est jamais additionné comme 0 €** : la somme porte sur les n projets renseignés. Si n = 0, on affiche « non renseigné » et pas « 0 € ».
- **R2 Écart** = estimation revue − budget, seulement sur les projets où **les deux** existent et où le budget est > 0. Affichage : `+5,74 M€ · sur 12 projets comparables`.
- **R3 Taux d'engagement** = Σ engagé / Σ budget, et **taux de facturation** = Σ facturé / Σ budget, sur les projets qui ont les deux montants et un budget > 0. Le nombre de projets est toujours affiché à côté (« taux sur 41 »). Au-delà de 100 %, la barre passe en `Danger`.
- **R4 À risque** = engagé > budget **ou** estimation revue > budget × 1,10 (le seuil de 10 % est un paramètre à valider par Anand). Hors risque, mais listés dans « À surveiller » : en exécution sans aucun montant ; incohérences (budget 0 € avec estimation, facturé > engagé).
- **R5 Journal** : les lignes « Donnée fictive = oui » sont exclues de tout calcul. Aujourd'hui, cela donne « 0 modification réelle · 2 lignes fictives exclues », et aucune courbe de tendance n'est inventée.
- **R6 Périmètre « en cours »** = statut Faisabilité, Programmation, Projet ou Exécution, nature de ligne Projet (119). Les lignes Sous-total site et Total bassin ne sont jamais additionnées.

## Écrans (coordonnées absolues sur 1366 × 768)
Cadre commun MIHA : en-tête 0,0,1366,56 (marque « +| MIHA », fil d'Ariane avec l'icône Projets et des séparateurs cotes ⊢—⊣ orange, champ « Aller à : n° projet, N° FM, intitulé, site » 900,10,300,36, bouton thème 1212,10,144,36). Rail 0,56,56,712 avec Projets actif (barre 3 px `AccentTexte`).

### Écran 1 : Atlas des projets (`Scr_Projets_Atlas`), public direction et Haute direction
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Titre | 72, 64, 900, 46 | « Atlas des projets » ; sous-titre « 119 projets en cours · phases Faisabilité à Exécution · suivi budgétaire au 08/12/2026 · montants TVAC » (« 25 projets en cours sur 119 » quand un filtre est posé) |
| Boutons | 1066, 68, 138, 36 · 1204, 68, 146, 36 | « Registre » (même filtre) · « Synthèse A4 » (primaire) |
| Filtres | 72, 116, 900, 28 | onglets soulignés « Bassin : Tous · Est · Ouest », « Phase : Toutes · Faisabilité 26 · Programmation 18 · Projet 26 · Exécution 49 », puis les puces actives « Hôpital · Kennedy retirer » |
| Bandeau | 72, 152, 1278, 72 | 8 cases : Projets en cours (119, 9 sites, barre de phases) · Budget TVAC (38,48 M€, 57/119 renseignés, barre de couverture) · Estimation revue (19,56 M€, 24/119) · Écart estimation − budget (+5,74 M€, sur 12 projets comparables) · Engagé (18,16 M€, 57,5 %, 41/119 · taux sur 41) · Facturé (5,12 M€, 15,5 %, 45/119 · taux sur 45) · À risque (13 projets, 3 dépass. · 10 estim.) · Journal depuis le 03/12 (0 modification réelle, 2 lignes fictives exclues) |
| Carte | 72, 232, 744, 528 | en-tête 40 : « Carte », « Taille des bulles : Projets · Budget TVAC · Estimation revue · Engagé · Facturé » ; dessin 742 × 443 ; pied 43 : légende Bassin Est / Bassin Ouest, anneau = part renseignée, « Hors carte · HELORA · 1 » (bouton filtre) |
| Répartition | 828, 232, 522, 318 | onglets Hôpitaux · Bassins · Phases ; lignes de 24 px : pastille bassin, nom + ville, barre d'avancement par phase (4 teintes d'une même rampe), projets, valeur de l'indicateur + `n/N` ; ligne « Total affiché » ; légende des phases |
| Bas | 828, 558, 522, 202 | onglets « À surveiller · 13 à risque » et « Projets de la sélection · n » ; 4 lignes de risque (icône + libellé + n° de projet + nombre) ; la liste montre 5 projets triés par budget, puis « Ouvrir dans le registre » |

**Carte, ce qui change par rapport à GPT** (le système est gardé : communes, bulles, clic = filtre) :
1. **Une bulle par hôpital et non par ville.** Mons porte Kennedy (25) et Constantinople (14) en deux bulles écartées, reliées par un trait pointillé au vrai point de Mons. Le labo de Nimy (1) a sa bulle, reliée à Nimy. Décalages en unités de la carte : KEN (−13, −33), CON (+36, +22), LNI (+31, −36). Les autres bulles restent sur leur ville.
2. **La taille suit l'indicateur choisi** : r = 7 + 17 × √(valeur / max). Pour un montant, un **anneau de couverture** (n/N de l'hôpital) entoure la bulle. Un hôpital sans aucun montant pour l'indicateur garde un cercle vide en pointillé et l'étiquette « non renseigné ». Il ne disparaît pas comme s'il valait 0.
3. **La couleur dit le bassin** : Est `#26A59F` / clair `#009E99`, Ouest `#8E80DE` / clair `#6E5FC2`. Les paires passent le validateur de palette, daltonisme compris (ΔE 10,6 en sombre, 15,0 en clair). Le nom écrit à côté de chaque bulle évite que la couleur porte seule le sens.
4. **Clic** : un clic sur la bulle filtre l'hôpital, un clic sur la commune teintée filtre la ville (Mons = Kennedy + Constantinople + Nimy), un clic sur la puce « Hors carte » filtre HELORA. Un second clic retire le filtre. Les autres bulles passent à 25 % d'opacité, sans disparaître.
5. **Info-bulle** : nom, code, ville, bassin, barre de phases, puis projets, budget n/N, estimation n/N, écart (sur n), engagé et taux, facturé et taux, à risque.
6. **Lien carte ↔ répartition ↔ registre** : le survol d'une ligne de répartition met en évidence la bulle (et l'inverse) ; un clic sur une ligne pose le même filtre que la bulle ; le filtre bascule le panneau bas sur « Projets de la sélection », puis « Ouvrir dans le registre » transmet le filtre.

### Écran 2 : Pilotage par hôpital (`Scr_Projets_Pilotage`), public direction de Département
| Zone | x, y, w, h | Contenu |
|---|---|---|
| Titre + boutons | 72, 64 · 1066/1204, 68 | « Pilotage par hôpital » ; « Atlas » (retour), « Synthèse A4 » |
| Filtre | 72, 116 | Phase : Toutes · Faisabilité 26 · Programmation 18 · Projet 26 · Exécution 49 |
| Tableau | 72, 152, 1278, 356 | colonnes 216/44/96/118/118/116/118/128/118/128/76 : Bassin · hôpital, Projets, Avancement F·Pg·Pj·E, Budget n/N, Estimation n/N, Écart estim. − budget · n, Engagé n/N, Taux d'engagement (barre de 44 px + % + n), Facturé n/N, Taux de facturation, À risque. Ordre : sous-total Bassin Est, CHJ, CHL, CHN, CHT, sous-total Bassin Ouest, KEN, CON, CHW, LNI, puis HEL et Total HELORA. Une note de pied rappelle R1 à R3. Un clic sur un hôpital filtre les deux panneaux du bas |
| Écarts par projet | 72, 516, 760, 244 | barres divergentes autour de 0 € : n°, site, intitulé (24 caractères), barre, `+2,93 M€ (+19502 %)`. Couleur `Alerte` au-delà de +10 %, `AccentTexte` sous le budget, `Encre2` entre les deux. Ligne « à vérifier : 000209 budget 0 € et estimation 550 k€ » |
| Couverture des données | 844, 516, 506, 244 | Budget 57/119, Estimation 24/119, Engagé 41/119, Facturé 45/119, N° FM définitif 73/119, Au moins un montant 68/119 ; Journal : « 0 ligne réelle · 2 lignes fictives exclues des calculs » |

Lecture directe dans le PNG : Bassin Est +4,92 M€ d'écart sur 9 projets ; Constantinople 92,1 % engagé sur 5 projets ; Tubize 135,2 % (1 projet, 000068) en rouge.

### Écran 3 : Synthèse A4 (`Scr_Projets_Synthese`), public Haute direction
- Aperçu 72,120,850,640 (feuille à l'échelle 0,55). Options 934,120,416,640 : Périmètre (Tout HELORA · Bassin Est · Bassin Ouest) ; cases « Carte des projets », « Tableau par bassin et par hôpital », « À surveiller (listes nominatives) », « Méthode de calcul en pied de page » ; « Imprimer », « Exporter en PDF » ; nom proposé `Synthese_projets_2026-12-08.pdf` (date du suivi).
- Feuille A4 (une page) : titre et périmètre, puis **cinq messages clés rédigés par formule**, la lecture en 10 secondes : « 119 projets en cours, dont 49 en exécution, sur 9 sites. » / « Budget connu pour 57 projets sur 119 : 38,48 M€. Les 62 autres n'ont pas de budget encodé : ils ne sont pas comptés comme 0 €. » / « Sur les 12 projets qui ont un budget et une estimation revue, l'estimation dépasse le budget de +5,74 M€ (9,24 M€ → 14,98 M€). » / « Engagé : 57,5 % du budget (sur 41 projets) · facturé : 15,5 % du budget (sur 45 projets). » / « 13 projets à risque (…) · 13 projets en exécution sans aucun montant. » Suivent 5 chiffres avec couverture, la carte (bulles = nombre de projets), l'avancement par phase, le tableau par bassin et par hôpital, les listes nominatives « À surveiller » et le pied « Méthode » et « Source ».

### Écran 4 : Planning des projets, le Gantt (`Scr_Projets_Planning`)
Données réelles : début renseigné pour **37/119** projets en cours, fin pour **32/119** (5 projets ont un début sans fin : 000096, 000198, 000204, 000234, 000235). Les dates vont du 15/07/2024 au 01/10/2027. Répartition des projets datés : KEN 17, CHW 6, CON 5, CHJ 4, CHN 3, CHL 2 ; CHT, LNI et HEL n'en ont aucun. Par phase : Exécution 27/49, Projet 7/26, Programmation 2/18, Faisabilité 1/26. Aucune barre n'est inventée.

| Zone | x, y, w, h | Contenu |
|---|---|---|
| Titre | 72, 64 | « Planning des projets » ; « Début renseigné pour 37/119 projets en cours, fin pour 32/119 · les projets sans dates sont comptés, jamais dessinés · aujourd'hui 09/12/2026 » |
| Filtres | 72, 116 | « Regrouper par : Hôpital · Bassin · Phase » ; « Échelle : Trimestres · Mois » ; « Phase : Toutes … » ; puce de l'hôpital venu de la carte |
| Gantt | 72, 152, 940, 608 | en-tête 44 (années, puis T1…T4 ou initiales des mois ; étiquette chaude « 09/12/2026 ») ; colonne des intitulés 290 px (n°, phase abrégée, intitulé) ; axe 646 px du 01/07/2024 au 01/01/2028 ; lignes de 19 px ; une ligne de groupe de 26 px par hôpital (« Kennedy KEN 17 datés / 25 · 8 sans dates » et un trait d'étendue min début → max fin) ; légende de 30 px en pied |
| Carte miniature | 1024, 152, 326, 236 | une bulle par hôpital : l'anneau donne le nombre de projets, le disque plein les projets datés, avec l'étiquette « 17/25 ». Clic = filtre de l'hôpital, comme sur l'atlas |
| Couverture des dates | 1024, 396, 326, 364 | Début 37/119, Fin 32/119, Début sans fin 5/119, Fin dépassée mais projet en cours 3/119 (000103, 000210, 000231) ; projets datés par phase ; suivi budgétaire au 08/12/2026 69/119, au 07/12/2026 1/119, aucun suivi 49/119 |

Règles du Gantt :
- **G1** Barre = Début → Fin, couleur de la phase (même rampe que l'atlas). Clic = fiche projet. Info-bulle : dates, durée en mois, budget, date du suivi budgétaire.
- **G2** Début sans fin : barre pleine jusqu'à aujourd'hui, puis pointillé de 60 px et « fin ? ». On ne prolonge jamais jusqu'à une date supposée.
- **G3** Fin passée pour un projet encore en cours : triangle `Alerte` après la barre (« fin dépassée, toujours en cours »).
- **G4** Sans dates : rien n'est dessiné. Le compte figure dans l'en-tête de chaque groupe (« 21 sans dates »), dans une ligne finale « Dates non renseignées : 82 projets sur 119 n'ont pas de début » et dans le panneau Couverture. Un hôpital sans aucune date (Tubize) affiche « aucune date renseignée : rien à dessiner ».
- **G5** Le filtre de la carte (hôpital, bassin, phase) s'applique au Gantt et inversement : même variable `gProjFiltre`.
- **Power Apps** : une galerie verticale (template de 19 px) dont chaque ligne porte un `Image` SVG de 646 × 19 généré par l'UDF `BarreGanttSvg(debut, fin, phase, aujourdhui, sombre)` (< 600 octets), plus un SVG d'en-tête `AxeGanttSvg(echelle)`. Les groupes passent par une galerie imbriquée ou par une collection aplatie avec une colonne `EstGroupe`. 37 barres : aucun problème de délégation (calcul sur `colProjets`).

### Écran 5 : Exporter vers Excel (`Scr_Projets_Export`), orienté direction
Le classeur est **un document de lecture**, pas un vidage de liste. Le flux (Power Automate) est détaillé par la table C ; ici, seuls l'écran, les états et le contenu du classeur sont décrits.

| Zone | x, y, w, h | Contenu |
|---|---|---|
| Aperçu | 72, 120, 880, 640 | la feuille Synthèse telle qu'elle sortira (imitation Excel à l'échelle 0,64, vraies données de la portée choisie) |
| Portée | 964, 120, 386, ~180 | boutons radio : « Haute direction · tout le groupe » (119 projets · 9 sites) · « Direction de Département · bassin Est » (58 projets · Jolimont, Lobbes, Nivelles, Tubize) · « Direction de Département · bassin Ouest » (60 · Kennedy, Constantinople, Warquignies, Nimy) · « Sélection en cours (carte et filtres) ». Un hôpital seul = sélection en cours après un clic sur sa bulle |
| Feuilles | 964, 300 | cases : Synthèse (lecture, impression A4 paysage), Projets (N lignes, montants en nombres), Journal (lignes réelles seulement), Couverture des données, Paramètres (date, auteur, portée, filtres) |
| Livraison | 964, 450 | « Déposer dans la bibliothèque « Exports MIHA » », « M'envoyer le lien par mail » |
| Bouton | 964, 545, 356, 36 | « Exporter vers Excel » (primaire). Le même bouton figure en en-tête de l'atlas (812, 68, 188, 36) et du pilotage, avec la portée = filtre affiché |
| État | 964, 600, 386, 160 | **en cours** : « Export en cours · mm:ss », barre de progression, « Étape 3 sur 4 : remplissage du tableau Projets (58 lignes). Vous pouvez continuer à travailler ; le lien arrivera ici et par mail. » · **prêt** : « Classeur prêt », nom du fichier, « Ouvrir dans Excel », « Copier le lien » · **erreur** : « L'export a échoué », message du flux, « Réessayer », « Copier le message ». Pied : « Historique des exports : aucun export réel à ce jour. » La durée et l'étape montrées sont des exemples d'état (étiquette « maquette » visible à l'écran) |

**Contenu du classeur** (modèle `.xlsx` sur SharePoint, tableaux nommés, rempli par le flux) :
1. **Synthèse** (`export_excel_synthese.png`, vraies données) : A1 titre, A2 portée, date du suivi, date d'export et « montants TVAC en euros ». A4:I12, les indicateurs : montant, renseignés, sur N, couverture en barre de données, base du calcul en clair ; on y lit Budget 38 483 768 € · 57/119, Estimation 19 558 928 € · 24, Engagé 18 159 750 € · 41, Facturé 5 123 562 € · 45, Écart +5 744 718 € · 12, taux 57,5 % · 41 et 15,5 % · 45, à risque 13. A14:I26, le tableau par bassin et par hôpital (sous-totaux, total ; « non renseigné » en italique gris, jamais 0). A28, les projets à surveiller (motif). À droite, **deux graphiques Excel natifs** du modèle, liés aux tableaux `tSyntheseSites` et `tSynthesePhases` : « Avancement par phase » (barres empilées par hôpital) et « Budget et engagé TVAC par hôpital » (n/N sous l'axe). Formules du modèle : `=SOMME(Projets[Budget TVAC])` et `=NB(Projets[Budget TVAC])`. Une cellule vide reste vide, ce qui garde la couverture juste. Zone d'impression : A4 paysage, une page.
2. **Projets** : table `tProjets`, une ligne par projet de la portée (n°, N° FM, intitulé, site, bassin, phase, début, fin, 4 montants **en nombres**, format `# ##0 €`, vides laissés vides, suivi au, source du suivi).
3. **Journal** : lignes réelles du « Journal des modifications des projets » de la portée (« Donnée fictive = oui » exclues), avec date, champ, ancienne et nouvelle valeur, motif, fichier, auteur.
4. **Couverture** : par champ et par hôpital, renseignés / N, plus les incohérences (000209, 000249).
5. **Paramètres** : date et heure de l'export, auteur, portée, filtres, date du suivi budgétaire, version du modèle, règles R1 à R6 en texte.

### Écrans à prévoir, non maquettés par la table B
- **Registre** : galerie paginée, mêmes filtres que l'atlas, colonnes n°, N° FM (« provisoire » si XX), intitulé, site, phase, 4 montants (« non renseigné » en italique `Encre2`), date du dernier suivi.
- **Fiche projet** : identité, équipes (4 personnes), les 4 montants avec date « Suivi au » et source, frise du journal (modèle de l'écran Historique du local, `maquette_3_historique.png`).
- **Mise à jour du suivi** : voir [P9].

## Bouton et icône « Projets »
Icône (grille 24, trait 1,5, bouts ronds, sans remplissage, aucun `<text>`). Le **plan plié** dit le patrimoine et l'atlas ; le **fanion** chaud dit le jalon du projet. Le pli de droite sert de hampe au fanion.
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 6.5 9 4.5l6 2 5.5-2v13l-5.5 2-6-2-5.5 2zM9 4.5v13M15 6.5v13" stroke="#E4EEEE"/><path d="M15 9h3.5l-1 1.5 1 1.5H15" stroke="#E39A4B"/></svg>
```
Thème clair : trait `#044550`, détail `#B8610F`. Ligne à ajouter à `EMBLEMES` (`tools/miha_t12.py`), au format des cinq autres :
`('projets', 'Projets', 'M3.5 6.5 9 4.5l6 2 5.5-2v13l-5.5 2-6-2-5.5 2zM9 4.5v13M15 6.5v13', 'M15 9h3.5l-1 1.5 1 1.5H15')`

## Propositions
| Id | Prio | Proposition | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [P1] | P1 | **6e nœud de la garde** : orbite de −75° à +75° par pas de 30° (au lieu de −60…+60), R = 285 inchangé. Centres : Locaux (943,108), Sécurité incendie (1071,181), Entretien (1144,309), Maintenance (1144,457), Environnement (1071,585), **Projets (943,658)** ; libellé à y + 58 = 716 | Les 6 nœuds sont visibles à 1366 × 768 sans chevauchement ; le libellé « Projets » se termine avant y = 730 ; `noeuds_garde()` renvoie 6 tuples | S | les pointillés et les points chauds (`pd`) demandent une 6e valeur |
| [P2] | P1 | **Rail** : Projets avec `Ordre = 6` dans `MenuMetiers` ; Bâtiments et Éléments passent à 7 et 8 ; le séparateur passe de `ThisItem.Ordre = 6` à `ThisItem.Ordre = 7` (dans les deux galeries de `rail()`) ; ajout dans « Aller à » des n° de projet, N° FM et intitulés | Le rail montre 6 métiers, un trait, puis 2 outils ; un clic sur Projets ouvre l'atlas, barre active `AccentTexte` | S | renuméroter `Ordre` dans une liste existante : à faire valider par Anand (CONTEXTE §8) |
| [P3] | P1 | **Règles R1 à R6** dans App.Formulas : `ProjSomme(t, champ)` renvoie `{s, n}`, `ProjEcart(t)`, `ProjTaux(t, champ)` filtrent sur `!IsBlank(...) && Budget > 0` | Sur les 119 projets : 38 483 768 € · 57 ; écart +5 744 718 € · 12 ; taux 57,5 % · 41 et 15,5 % · 45 ; aucun « 0 € » n'apparaît pour un total sans donnée | M | l'erreur classique `Sum()` qui ignore les vides sans le dire : toujours afficher `n` |
| [P4] | P1 | **Atlas** (écran 1) avec la carte de [P5] | Clic sur la bulle Kennedy : bandeau 25 projets, 16,92 M€ · 19/25, écart +820 k€ sur 3, 3 à risque (cf. `atlas_sombre_filtre_kennedy.png`) ; second clic : retour à 119 | L | densité : 8 cases dans le bandeau, à garder lisibles à 1366 px |
| [P5] | P1 | **Carte en Power Apps** : fond = contours des communes en **média SVG statique** (2 fichiers, sombre et clair, ~70 ko chacun, générés une fois depuis `carte_gpt.svg`) ; dessus, un `Image` de 742 × 443 dont le SVG est généré par l'UDF `CarteBullesSvg(sites, indicateur, sel, survol, sombre)` (bulles, anneaux, traits de rappel, étiquettes : < 4 ko) ; enfin une galerie de 8 boutons transparents posés sur les bulles (X = 72 + x × 742/720, Y = 272 + y × 443/430, d'après une table `SitesCarte {Code, X, Y, Dx, Dy, Cote}`) et 6 boutons transparents sur les communes teintées | Le clic sur chaque bulle filtre le bon site ; le SVG dynamique reste sous 8 ko encodé ; aucun contour de commune n'est réécrit à chaque filtre | M | Power Apps n'a pas d'événement de survol : l'info-bulle passe par la propriété `Tooltip` du bouton transparent (texte multiligne), et le survol de ligne ↔ bulle devient « sélection » |
| [P6] | P1 | **Synthèse A4** (écran 3) : messages clés par formule, couverture partout, méthode en pied | La feuille tient sur une page A4 ; chaque somme imprimée porte son `n/N` ; le pied cite la date du suivi et l'exclusion des lignes fictives | M | l'impression Power Apps (`Print()`) imprime l'écran : prévoir un écran 794 × 1123 dédié ou un flux PDF (à décider) |
| [P7] | P2 | **Pilotage par hôpital** (écran 2) : tableau bassin/hôpital, écarts par projet, couverture | Les sous-totaux de bassin égalent la somme de leurs hôpitaux (Est 58, Ouest 60, HEL 1) ; le total à risque est 13 = 9 + 4 | M | tableau large : 11 colonnes à 12,5 px, à ne pas étendre |
| [P8] | P2 | **« À surveiller »** : 4 catégories R4 cliquables, qui filtrent la liste de la sélection | Les 4 nombres affichés sont 3, 10, 13 et 2 ; un clic sur « Engagé supérieur au budget » ne liste que 000068, 000199 et 000234 | S | le seuil de +10 % : à faire valider |
| [P9] | P1 | **Encodage du suivi** (pour la table du suivi budgétaire) : chaque `Patch` d'un des champs Budget, Estimation revue, Engagé, Facturé, Statut écrit **une ligne de journal par champ changé** : ancienne et nouvelle valeur, motif obligatoire, fichier de contrôle, date de l'événement, Donnée fictive = non. La mise à jour de `SuiviBudgetAu` et `SourceSuivi` se fait dans le même `Patch` | Impossible d'enregistrer sans motif ; 2 champs changés = 2 lignes de journal ; le bandeau « Journal » de l'atlas passe de 0 à 2 | M | écriture dans une liste existante : accord d'Anand |
| [P10] | P2 | **Tendance depuis le journal** (case « Journal » du bandeau, puis fiche) : nombre de modifications réelles et Σ des variations d'estimation revue depuis le dernier fichier de contrôle. **Cachée tant que le journal n'a pas de ligne réelle** | Avec les 2 lignes fictives d'aujourd'hui, la case affiche « 0 modification réelle · 2 lignes fictives exclues » et aucun graphique | S | aucun |
| [P11] | P2 | **Chargement** : `ClearCollect(colProjets, Filter('Liste des projets', Naturedeligne.Value = "Projet"))` une fois à l'entrée du module (267 lignes, sous la limite de 500), puis tous les calculs sur la collection | Aucun avertissement de délégation dans l'écran ; les filtres répondent sans appel réseau | S | si la liste dépasse 500 lignes : passer la limite à 2000 ou filtrer par statut à la source |
| [P13] | P1 | **Gantt** (écran 4) avec les seules dates réelles, règles G1 à G5 | 37 barres, dont 5 avec « fin ? » et 3 triangles « fin dépassée » (000103, 000210, 000231) ; la ligne « Dates non renseignées » affiche 82 ; un clic sur la bulle Kennedy de la carte miniature ne laisse que 17 barres | M | si l'on encode davantage de dates, la hauteur grandit (défilement) : regroupement par bassin pour la Haute direction |
| [P14] | P1 | **Export Excel orienté direction** : panneau (portée groupe / bassin / sélection), classeur à 5 feuilles, feuille Synthèse avec couverture n/N et graphiques natifs | Pour la portée « groupe », la cellule C5 vaut 38 483 768 et D5 vaut 57 ; pour « bassin Est », 12 367 467 et 25 ; aucune cellule vide de la source ne devient 0 dans Projets | L (flux : table C) | durée du flux (Excel Online « Ajouter une ligne » ≈ 1 appel par ligne, 119 à 276 lignes) ; droits sur la bibliothèque |
| [P15] | P1 | **États de l'export** : en cours (durée, étape), prêt (Ouvrir dans Excel, Copier le lien), erreur (message, Réessayer), historique | Avec un flux qui échoue, l'écran montre le message et « Réessayer » sans bloquer l'appli ; l'export réussi apparaît dans l'historique | S | `Respond to a PowerApp` attend la fin du flux : au-delà de 2 minutes, il faut passer par le mail ou un rafraîchissement de l'historique |
| [P16] | P2 | Bouton « Exporter vers Excel » dans l'en-tête de l'atlas et du pilotage, portée = filtre affiché | Depuis l'atlas filtré sur Kennedy, le panneau s'ouvre sur « Sélection en cours », 25 projets | S | aucun |
| [P12] | P3 | Couleur des bulles au choix (bassin / taux d'engagement en rampe séquentielle) | Le passage en « taux » repeint les 8 bulles selon une seule rampe, avec légende | S | trop d'options pour la Haute direction : garder « bassin » par défaut |

## Cas vides (textes exacts)
- Montant absent : « non renseigné » (italique `Encre2`) avec `0/N` ; jamais « 0 € » ni « – € ».
- Écart ou taux impossible (aucun projet comparable) : « – », sans pourcentage.
- Hôpital sans montant pour l'indicateur choisi : cercle en pointillé, étiquette « non renseigné · 0/N ».
- Sélection vide après filtre : « Aucun projet en cours sur ce périmètre. » et bouton « Effacer les filtres ».
- Journal sans ligne réelle : « 0 modification réelle · 2 lignes fictives exclues ».
- Projet sans ville (000000, HELORA) : jamais posé sur la carte ; puce « Hors carte · HELORA · 1 », cliquable.
- Suivi absent (100 lignes sans `SuiviBudgetAu`, d'après la CONSIGNE) : dans la fiche et le registre, « Aucun suivi budgétaire ». Ce champ n'est pas dans `projets_actifs.json`, la maquette ne l'affiche donc pas par projet.

## Questions pour Anand
1. Le seuil « estimation revue > budget + 10 % » vous convient-il ?
2. Le budget à 0 € du projet 000209 est-il un vrai 0 ou un vide encodé à 0 ?
3. Peut-on renuméroter `Ordre` dans `MenuMetiers` ([P2]) ?
4. Synthèse A4 : impression de l'écran ou PDF généré par un flux ? (Le flux d'export Excel pourrait aussi produire ce PDF.)
5. Export Excel : faut-il créer une bibliothèque « Exports MIHA » et une liste « Journal des exports » ? (Ce sont des créations SharePoint, qui demandent votre accord.)
6. Gantt : faut-il rendre Début et Fin obligatoires à partir de la phase Projet ?
