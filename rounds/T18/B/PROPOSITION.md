# T18, équipe B « Planning » : ce qui dérange dans le Gantt, et un planning qui ne dit que ce que la liste sait

> **Tour 2, puis v3** : `planning.html` est maintenant la version 3 (réponses d'Anand de 20 h 49 : « Début / Fin du projet », fin dépassée seulement signalée, « Clôturés depuis peu », pas de dates de phase ; voir `CONFRONTATION.md` §5). La v2 est dans `planning_v2.html`. Ci-dessous, la v2 telle que livrée au tour 2 :
> `planning.html` (v2) : Elle reprend la barre des vues de A ; un clic ouvre la vue projet de A par le n°, onglet « Dates et suivi » ; plus aucun intitulé n'est tronqué. La v1 décrite ci-dessous reste dans `planning_v1.html` (PNG `planning_*.png` sans « v2 »). Voir `CONFRONTATION.md`, qui donne aussi la feuille « Échéances » proposée à C et la note 7,6.

## Profils ECC appliqués (et ce que chacun a changé)
| Profil | Ce que j'en ai tiré, concrètement |
|---|---|
| Agent `gan-evaluator` | Grille notée sur 10 (qualité visuelle 0,3, originalité 0,2, finition 0,3, fonctionnement 0,2, seuil 7,0), appliquée sans indulgence au Gantt de T17 puis au mien (§4). Mode réellement atteint : **screenshot**. Pas de Playwright MCP ici : j'ai fait les captures et les mesures DOM avec Playwright en Python. |
| Skill `frontend-design-direction` | Direction écrite avant le code (§3.1) ; table des états de contenu (vide, partiel, droits ; chargement, erreur et succès motivés « sans objet ») ; enregistrement de preuves vérifié par `check-evidence.js` : « Evidence record complete » (le fichier est dans `/tmp/t18b/evidence/`). |
| Skill `production-scheduling` | Ce qui est échu passe en premier : groupe « Fin dépassée » en tête. Tri par échéance (EDD, *Earliest Due Date*) au lieu du tri par début. Un planning qui s'écarte du réel cesse d'être lu, donc une fin dépassée est signalée comme un fait à vérifier, jamais comme un « retard ». Pas de charge par trimestre : la liste n'a aucune donnée de capacité. |
| Dataviz `choosing-a-form.md` | La lecture en 10 secondes passe par une rangée de comptes (bandeau des échéances), pas par un graphique. Le « quand » passe par des barres d'intervalle. La phase est **ordinale**, d'où une jauge à 4 crans d'une seule teinte, et non une couleur posée sur la barre. |
| Dataviz `anti-patterns.md` | Une série, une couleur. Le statut (Danger) sert seulement au statut. Plus de pointillé (le « fin ? » de T17). Les marques sont fines : 6 px dans 28 px, contre 10 px dans 19 px. La rangée de filtres est au-dessus de tout ce qu'elle filtre. Une infobulle n'est jamais le seul accès à une valeur. |
| Dataviz `color-formula.md` | Validateur passé sur la rampe de phases de T17 : **échec** du contraste du bout clair, dans les deux thèmes. Couleurs du nouvel écran mesurées (§3.4). Chaque couleur a un seul rôle : Chaud = aujourd'hui (accent de marque MIHA), Danger = fin dépassée (statut, avec icône et libellé), AccentTexte = sélection et crans de phase. |

---

## 1. Le diagnostic en une phrase (pour Anand)
**Le Gantt de T17 raconte plus que ce que la liste sait.** Par sa forme, il affirme trois choses que les données ne contiennent pas :
1. chaque projet est dans sa phase depuis le début de sa barre ;
2. les projets s'enchaînent comme des tâches ;
3. ce qu'on voit, c'est le portefeuille.

Le texte de l'écran dit le contraire (« les projets sans dates sont comptés, jamais dessinés »). Mais l'œil lit la forme avant le texte. Le malaise vient de ce décalage. Il est difficile à nommer parce que chaque chiffre, pris seul, est exact.

## 2. Hypothèses classées, avec preuves
Image annotée : `diagnostic_T17_annote.png` (pastilles numérotées sur `ref/06_gantt.png`). Le classement va du plus fort au plus faible effet sur le malaise. J'ai mesuré sur la page de T17 rendue (`rounds/T17/B/gantt.html`, copiée dans `/tmp/t18b/t17/`) et sur `dates_projets.json`.

| # | Hypothèse | Ce que le lecteur croit voir | Ce qui est vrai (preuve) |
|---|---|---|---|
| 1 | **La couleur de la phase actuelle est peinte sur toute la durée** | « 000074 MATERNITE est en exécution depuis le 15/10/2024 » ; « 000154 Toiture du C2 sera en programmation en mai-juin 2027 » ; « 000210 était en phase Projet de juin à octobre 2026 » | La liste n'a **aucune date de phase**. La couleur, c'est l'état au 09/12/2026, une seule valeur, étalée sur 37 intervalles. 27 barres sur 37 sont « Exécution », dont 10 commencent avant le 01/01/2026 (la première le 15/07/2024). On ne sait même pas ce que couvrent Début et Fin : 000204 est en Faisabilité avec un Début au 01/03/2026, et 000205 « Fleur de Lys (étude ORES) » est en Projet. |
| 2 | **Sept projets sur dix n'ont pas de place** | Kennedy est l'hôpital le plus actif (17 lignes) ; Jolimont l'est peu (4 lignes) | Jolimont et Kennedy ont **25 projets chacun**. Le poids visuel suit l'encodage des dates, pas l'activité. Les 82 projets sans dates (69 %) n'apparaissent qu'en petit gris dans les en-têtes, et dans une ligne finale atteinte après défilement : 964 px de contenu pour 532 px visibles. |
| 3 | **Un « planning » sans avenir, dessiné en cascade** | Une programmation de travaux à venir ; à Kennedy, un enchaînement de 17 tâches (une sorte de chemin critique) | 33 barres sur 37 traversent la ligne d'aujourd'hui ; **une seule** commence plus tard (000154). Les données sont un relevé d'échéances. Le tri par Début, dans chaque hôpital, dessine l'escalier classique d'un Gantt de tâches dépendantes : ici, ce sont 17 projets indépendants. |
| 4 | **Un orange pour trois sens, un turquoise pour deux** | Les triangles « fin dépassée » sont la pointe du trait « aujourd'hui » ; les jauges de droite prolongent les barres | Aujourd'hui `#E39A4B`, fin dépassée et « Aucun suivi » `#E0A84A` : ΔE 3,5 (2,3 en deutéranopie ; le plancher est 6). Les triangles de 000231 et 000103 sont à 13 px du trait. Barres Exécution `#6FD3CB` contre jauges `#5FD0CA` : ΔE 1,6. |
| 5 | **« fin ? » dessine une fin** | Le projet se termine aujourd'hui, puis vers avril 2027 | Le mark (barre pleine) est le même que pour un intervalle connu, et il s'arrête pile à aujourd'hui. Le pointillé fait 60 px sur 646 px pour 42 mois : il suggère **3,9 mois** qui n'existent nulle part. Concerne 5 projets (000096, 000198, 000204, 000234, 000235). |
| 6 | **Des nuances de phase trop proches ou invisibles** | 000204 n'a presque pas de barre | Faisabilité `#2C4E51` sur `#15272A` : **1,71:1**. Programmation : 2,85:1. En clair : 1,34:1 et 1,88:1. Validateur dataviz `--ordinal` : échec « light-end contrast » dans les deux thèmes. Comme 27 barres sur 37 ont la même teinte, la rampe coûte une légende de 4 cases et n'apporte presque rien. |
| 7 | **« Aujourd'hui » posé sur l'axe, trait coupé** | Un repère flottant, un trait en pointillé | L'étiquette de 68 px couvre « T4 » 2026 (x 782) et « T1 » 2027 (x 828), mesuré. Le trait est tracé dans le SVG de chaque ligne : il s'interrompt aux 9 en-têtes de groupe et disparaît dans les lignes sans dates. On le lit comme un trait discontinu, c'est-à-dire une projection. |
| 8 | **Des traits de résumé de groupe qui flottent** | Un soulignement, un curseur, une barre sans nom | Trait de 2 px, gris du texte, au milieu de l'en-tête, sans butée. Pour Constantinople, il s'arrête à aujourd'hui parce que le code met aujourd'hui à la place des trois fins absentes (`fin\|\|AUJ`) : une valeur inventée. |
| 9 | **Une échelle qui commence sur du vide** | Un axe mal cadré | Pour les 9 premières lignes à l'écran (Jolimont, Lobbes, Nivelles), les 23 premiers mois de l'axe sont vides. Le trimestre T3 2024 n'a pas d'étiquette, à cause d'un bogue de fuseau : `new Date(2024,6,1)` en heure de Bruxelles tombe avant `T0` en UTC. Il reste aussi 3 mois vides à droite. Les initiales de mois (« J F M A M J J… ») sont ambiguës. |
| 10 | **Une colonne de droite qui fait concurrence** | Trois tableaux de bord à décoder en plus du Gantt | Une carte avec un codage à apprendre (« disque plein = projets datés / anneau = projets »), le violet du bassin Ouest (le seul violet de l'écran) et 11 jauges du même turquoise que les barres. Elle occupe 25 % de la largeur. |
| 11 | **Des libellés tronqués et des doublons apparents** | Des fautes de frappe, des lignes en double | « Exécu. », « Proje. », « Faisa. ». Deux « Remplacement ascenseurs - ... » (000198, 000207). 000195 et 000196 ont exactement les mêmes dates, et donc deux barres identiques l'une sous l'autre. |

Pourquoi c'est difficile à expliquer : les hypothèses 1 à 3 jouent sur la **grammaire** du Gantt, pas sur un défaut visible. Un Gantt promet « couleur = ce qui se passe pendant cette période », « escalier = enchaînement » et « lignes = tout le portefeuille ». Le cerveau reçoit ces promesses avant de lire le sous-titre qui les dément. Les hypothèses 4 à 11 ajoutent du bruit, mais ne créent pas le malaise à elles seules.

---

## 3. La proposition : un planning par échéance

### 3.1 Direction (frontend-design-direction)
- **Rôle de l'écran** : répondre à « qu'est-ce qui se termine, quand, et qu'est-ce qui a dépassé sa fin ? », et montrer clairement ce que la liste ne sait pas.
- **Publics** : la direction (lecture en 10 secondes : le bandeau), le suivi budgétaire (les dates à compléter : la vue « Sans dates »).
- **Ton** : outil calme, proche d'un tableau, une seule couleur chaude.
- **Détail mémorable** : chaque groupe « Fin en T1 2027 » éclaire son trimestre sur l'axe. Les butées de fin des barres tombent dans cette bande, ce qui rend la règle de regroupement visible sans légende.
- **Contraintes** : style MIHA (`tools/design.py`, en-tête, fil d'Ariane, rail, grue) ; PC 1366 × 768 ; galerie Power Apps et petit SVG par ligne ; aucun montant.

Jetons : `Surface #15272A / #FFFFFF`, `Encre #E4EEEE / #0F2A2F` (butée de fin), `Barre #7D9A9C / #6E8A8E` (nouvelle, neutre), `Chaud #E39A4B / #B8610F` (aujourd'hui seulement), `Danger #F2867D / #B3261E` (fin dépassée seulement), `AccentTexte #5FD0CA / #007A75` (sélection, crans de phase). Police : Segoe UI. Tailles 24, 13,5, 13, 12,5, 12 et 11,5 px.

```
+--------------------------------------------------------------------------------+
| Planning des projets                                                 [<- Atlas]|
| 37 projets datés sur 119 en cours, dont 32 avec une fin ; 82 sans dates. Source|
| Hôpital [Tous v] | Phase Toutes Faisab. Progr. Projet Exéc. | Regrouper Échéance Hôpital
+--------------------------------------------------------------------------------+
| !Fin dépassée | Fin d'ici 31/12 | T1 2027 | T2 2027 | T3 | T4 | Fin non r. || Sans dates |
|      3        |       7         |   12    |    8    | 1  | 1  |     5      ||  82        |
+--------------------------------------------------------------------------------+
| N°  Intitulé   Hôpital  Phase actuelle  Fin    |  Aujourd'hui 09/12/2026 v       |
|                                                | 2024 | 2025 | 2026 | 2027      |
| Fin dépassée, projet toujours en cours  3      |                |                |
| 000210 Complément..  Kennedy  ###. Projet  !30/10/2026 |    ===|-          |     |
| Fin d'ici au 31/12/2026  7                     |                |                |
| 000081 3ème SCANNER  Kennedy  #### Exéc.   20/12/2026 |   ======|         |     |
| Fin en T1 2027  12                             |                | [bande T1]     |
| ...                                            |                |                |
| Légende : Début -> Fin | fin dépassée | début sans fin | aujourd'hui | phase = aujourd'hui |
+--------------------------------------------------------------------------------+
```

### 3.2 Écrans livrés (vraies données, 1366 × 768)
| Fichier | État |
|---|---|
| `planning.html` | Maquette interactive, autonome : filtres, bandeau, regroupements, survol, clavier, thème. Paramètres d'URL : `?clair`, `?grp=hop`, `?site=KEN`, `?bassin=Est`, `?phase=Projet`, `?ech=SANS`, `?enc` (encodeur), `?survol=000074`, `?bas` |
| `planning_sombre.png` | Vue par défaut, regroupement Échéance, tout le groupe (direction) |
| `planning_clair.png` | La même vue en thème clair |
| `planning_hopital_survol_sombre.png` | Regroupement Hôpital, survol de 000074 (barre en accent, infobulle sans montant) |
| `planning_kennedy_clair.png` | Filtre Kennedy venu de l'atlas : axe recalé de T4 2024 à T3 2027, bandeau recompté (1, 3, 6, 4, 1, 2, 8) |
| `planning_sans_dates_encodeur_sombre.png` | Case « Sans dates » active, profil encodeur : 82 projets, suivi et N° FM, bouton vers la file de travail |
| `planning_vide_tubize_clair.png` | État vide : Tubize, aucun projet daté |
| `diagnostic_T17.html`, `diagnostic_T17_annote.png` | Le Gantt de T17 annoté (§2) |

Générateurs, hors livrable : `/tmp/t18b/gen.py` (injecte `projets_actifs.json` réduit à id, site, intitulé, phase, bassin et N° FM, **sans aucun champ financier**, plus `dates_projets.json` et `suivi_au.json`), `/tmp/t18b/shot.py`, `/tmp/t18b/check.py` (mesures), `/tmp/t18b/diag_gen.py`.

### 3.3 Zones (coordonnées absolues sur 1366 × 768)
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| En-tête, rail | 0,0,1366,56 ; 0,56,56,712 | Inchangés. Fil d'Ariane « Projets ⊢⊣ Planning », grue active, séparateur après l'ordre 6 |
| Titre | 72,64 | « Planning des projets ». Sous-titre : « **37** projets datés sur **119** en cours, dont 32 avec une fin ; 82 sans dates. Source : champs Début et Fin de la Liste des projets. » Avec un filtre : « Kennedy : 17 projets datés sur 25… ». Sans date : « Tubize : aucun projet daté sur 7 en cours. » |
| Bouton | 1230,68,120,36 | « Atlas ». Le bouton « Synthèse A4 » de T17 disparaît : un seul export, d'après Anand |
| Filtres | 72,118 | « Hôpital » : liste déroulante (Tous les hôpitaux, Bassin Est, Bassin Ouest, 9 hôpitaux), qui est **la variable `gProj` de l'atlas**. « Phase » : Toutes, Faisabilité, Programmation, Projet, Exécution. « Regrouper par » : Échéance (par défaut), Hôpital |
| Bandeau des échéances | 72,160,1278,60 | Une case par groupe non vide, max 210 px : « Fin dépassée » (icône et libellé Danger) 3 · « Fin d'ici au 31/12/2026 » 7 · « Fin en T1 2027 » 12 · « Fin en T2 2027 » 8 · « Fin en T3 2027 » 1 · « Fin en T4 2027 » 1 · « Fin non renseignée » 5 · « Sans dates » 82 « sans barre ». Clic = filtre, second clic = retrait |
| Panneau | 72,232,1278,520 | Axe de 58 px (bande « Aujourd'hui 09/12/2026 » de 0 à 20, années de 22 à 38, trimestres de 40 à 58). Lignes de 430 px qui défilent : en-tête de groupe 30, ligne 28. Légende de 30 px |
| Colonnes (Échéance) | N° 89 · Intitulé 143 (238) · Hôpital 391 (100) · Phase actuelle 499 (138) · Fin 645 (92) · axe 751 → 1325 (574 px) | En regroupement Hôpital ou avec un hôpital filtré, la colonne Hôpital disparaît : intitulé de 300 px, axe de 616 px |
| Légende | 72,720 | « Début → Fin » · « Fin dépassée : trait jusqu'à aujourd'hui » · « Début sans fin : aucun prolongement » · « Aujourd'hui » · à droite : « La phase est celle d'aujourd'hui : la liste ne contient aucune date de phase. » |
| Vue « Sans dates » | panneau | Bandeau : « **82 projets en cours sans Début** : aucune barre n'est possible. 33 ont un suivi budgétaire (SuiviBudgetAu), 49 n'en ont aucun. Tri : hôpital, puis phase la plus avancée. » Boutons : « Ouvrir la file « Sans dates » » (encodeurs seulement) et « Revenir au planning ». Colonnes : N°, Intitulé, Hôpital, Phase actuelle, Suivi budgétaire (« au 08/12/2026 » / « aucun suivi »), N° FM (« (provisoire) » si XX) |
| État vide | panneau | « Aucun projet daté pour Tubize » ; « Les 7 projets en cours de Tubize n'ont pas de Début dans la Liste des projets : rien à placer sur l'axe du temps. Les dates se complètent dans la vue projet, par les encodeurs. » ; « Afficher les 7 projets sans dates » (+ « Ouvrir la file « Sans dates » » pour les encodeurs) |

### 3.4 Règles du planning (PL1 à PL10)
- **PL1 Barre** = Début → Fin, tels qu'encodés. Une seule couleur neutre (`Barre`), 6 px. Butée de fin de 2,5 × 14 px en `Encre` : l'échéance est la marque la plus contrastée (13,1:1 en sombre, 15,1:1 en clair). Pas de remplissage « écoulé » avant aujourd'hui : dans un Gantt, on le lirait comme un pourcentage d'avancement, que la liste ne contient pas.
- **PL2 Phase** : uniquement dans la colonne « Phase actuelle » (4 crans d'une teinte et le mot), jamais sur l'axe du temps. Elle ne change jamais la couleur d'une barre.
- **PL3 Fin dépassée** = Fin < aujourd'hui et phase en cours. Butée Danger, trait Danger de 2 px de Fin à aujourd'hui, icône alerte et date en Danger dans la colonne Fin, groupe placé en tête. Libellé : « Fin dépassée », jamais « retard » (on ne sait pas si c'est un retard ou une date non mise à jour). 3 projets : 000210, 000231, 000103.
- **PL4 Début sans fin** : butée de début, 7 px de trait, puis « fin non renseignée » en italique. Aucun prolongement. 5 projets.
- **PL5 Sans Début** : jamais dessiné. Compté dans le bandeau et dans le sous-titre, résumé en fin de liste par hôpital (« Jolimont 21, Lobbes 11… »), listé dans la vue « Sans dates ».
- **PL6 Tri** : Fin croissante, puis Début, puis n° (EDD). Le tri par Début seul n'est plus proposé (il dessinait l'escalier). Vue « Sans dates » : hôpital, puis phase la plus avancée.
- **PL7 Horizon** : du premier jour du trimestre du premier Début du périmètre filtré au dernier jour du trimestre de max(Fin, aujourd'hui). Tout le groupe : 01/07/2024 → 31/12/2027 ; Kennedy : 01/10/2024 → 30/09/2027 ; Bassin Est : 01/04/2026 → 30/06/2027. Calcul en dates UTC, ce qui évite le bogue de fuseau de T17.
- **PL8 Aujourd'hui** : un seul trait continu (Chaud, 2 px), de la bande d'étiquette jusqu'au bas des lignes, à travers les en-têtes de groupe. L'étiquette a sa propre bande : 0 recouvrement mesuré avec les étiquettes de trimestre, dans 4 vues.
- **PL9 Aucun montant** sur l'écran, ni dans l'infobulle (T17 y montrait le budget). Les montants sont dans la vue projet de A. La recherche de « € » dans `planning.html` rendu donne 0.
- **PL10 Filtres** : `gProj` (hôpital ou bassin, phase) est partagé avec l'atlas et le pilotage. `gEch` (case du bandeau) et `gGrp` (regroupement) restent locaux à l'écran. Les couleurs ne dépendent jamais du filtre.

Contrastes mesurés (validateur dataviz) : barre 5,15:1 en sombre et 3,69:1 en clair ; Danger 6,26:1 et 6,54:1 ; Chaud 6,63:1 et 4,42:1 ; cran plein 8,38:1 et 5,20:1. Le cran vide (1,78:1) est voulu bas, car le mot porte la phase. Chaud et Danger : ΔE 9,0 en vision normale, mais 5,4 en deutéranopie dans le thème sombre. Ils restent distincts par la **forme** (trait vertical continu sur toute la hauteur contre segment horizontal court), l'icône et le libellé.

### 3.5 Faisabilité Power Apps (galerie et petit SVG par ligne, comme T17 C §4)
- **Données** : `colProjets` déjà chargée (avec `D_x00e9_but` et `Fin`). Aucune délégation en jeu (119 lignes). Colonnes ajoutées :
  `Ech = If(IsBlank(D_x00e9_but); "SANS"; IsBlank(Fin); "NR"; Fin < Today(); "DEP"; "Q" & Year(Fin) & "-" & RoundUp(Month(Fin)/3; 0))`,
  `EchOrdre`, `PhaseRang` (1 à 4).
  Collection aplatie `colPlanning` avec des lignes de groupe (`EstGroupe`), comme le propose C.
- **Bandeau** : galerie horizontale sur `GroupBy` de `Ech` avec `CountRows` (8 éléments au plus). `OnSelect = Set(gEch; If(gEch = ThisItem.Ech; Blank(); ThisItem.Ech))`.
- **Ligne** : galerie verticale, gabarit de 28 px (30 px partout si l'on garde une hauteur fixe, plutôt qu'une galerie à hauteur variable). Contenu : 5 étiquettes (n°, intitulé avec `Tooltip`, hôpital, phase, fin), 4 rectangles pour les crans (`Fill = If(ThisItem.PhaseRang >= n; AccentTexte; TraitFort)`), une image `PlanningLigneSvg(...)`, un bouton transparent.
- **UDF** : `PlanningLigneSvg(debut: Date; fin: Date; auj: Date; D0: Date; D1: Date; L: Number; b0: Number; b1: Number; sel: Boolean; sombre: Boolean): Text`. Barre, butée, trait Danger, bande de trimestre : moins de 450 octets. Plus de quadrillage par ligne : il est dessiné une fois, dans une image fixe derrière la galerie.
- **Axe** : `PlanningAxeSvg(D0; D1; L; auj; sombre)`, image fixe au-dessus de la galerie.
- **Aujourd'hui** : un `Rectangle` de 2 px posé par-dessus la galerie, `X = galPlanning.X + TX + L * DateDiff(D0; Today()) / DateDiff(D0; D1)`. Il est continu par construction, ce qui règle l'hypothèse 7.
- **Clic** : bouton de ligne, `Set(gProjetSel; ThisItem.ID)` puis ouverture de la **vue projet de l'équipe A** sur son onglet « Dates et suivi » (A le prévoit dans `A3_vue_projet_000021_sombre.png`). Entrée au clavier : même action. L'infobulle riche de la maquette devient le `Tooltip` texte du bouton : « 000074 MATERNITE… · Début 15/10/2024 · Fin 30/04/2027 · phase actuelle Exécution ».
- **Droits** : le bouton « Ouvrir la file « Sans dates » » n'est visible qu'aux encodeurs, avec la même règle que la file de travail de T17.

---

## 4. Notes gan-evaluator, avant et après
Mode atteint : **screenshot** (captures et mesures DOM avec Playwright en Python ; pas de Playwright MCP, donc pas de test en direct au sens du profil). Seuil : 7,0.

| Critère (poids) | T17 (avant) | T18 B (après) | Justification stricte |
|---|---|---|---|
| Qualité visuelle (0,3) | 5 | 7 | Avant : trois zones qui se font concurrence, des barres pleines (53 % d'encre par ligne), orange et turquoise à plusieurs sens. Après : une hiérarchie (titre, bandeau, liste), une seule couleur chaude, un statut réservé. Défauts restants : la gauche de l'axe (2024-2025) reste peu remplie, et la moitié gauche reste un tableau. |
| Originalité (0,2) | 5 | 6 | Avant : Gantt standard, plus une carte au codage astucieux mais coûteux à lire. Après : un planning par échéance avec bande de trimestre et bandeau qui sert aussi de filtre. Les crans de phase ne sont pas une originalité : A a eu la même idée. |
| Finition (0,3) | 4 | 7 | Avant : étiquette sur T4 et T1, trait coupé, T3 2024 absent (bogue de fuseau), Faisabilité à 1,71:1, abréviations, fin inventée dans le résumé. Après : 0 recouvrement, trait continu, phase et fin jamais tronquées, focus visible. Défauts restants : 9 intitulés sur 37 tronqués en mode Échéance ; 28 tabulations avant la première ligne. |
| Fonctionnement (0,2) | 4 | 7 | Avant : les filtres marchent et les comptes sont honnêtes, mais la lecture principale (phase dans le temps) est fausse, et les 82 sans dates ne sont accessibles qu'en fin de défilement. Après : échéances, fins dépassées, sans dates listés, états vide et droits. Le clic ne fait encore qu'un toast : la vue de A est à brancher au tour 2. Rien n'est testé dans Power Apps. |
| **Pondéré** | **4,5 : échec** | **6,8 : échec de peu** | |

À faire pour passer 7 (tour 2) :
1. Brancher la vue projet de A sur le clic (fonctionnement 8).
2. Intitulés sur deux lignes, ou colonne Hôpital en code dans le mode Échéance (finition 8).
3. Option d'horizon « depuis 18 mois » dans les Paramètres du module de A, si Anand trouve la gauche trop vide (qualité 7,5).

## 5. Propositions
| Id | Prio | Proposition | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [P1] | P1 | Retirer la couleur de phase des barres ; phase dans la colonne « Phase actuelle » (crans et mot) | Filtrer « Programmation » ne change la couleur d'aucune barre ; 000154 a une barre `Barre` et « Programmation » dans la colonne | S | Anand regrette la couleur : la phase reste lisible ligne à ligne |
| [P2] | P1 | Regroupement par défaut « Échéance », tri EDD | Groupes 3 / 7 / 12 / 8 / 1 / 1 / 5 ; première ligne 000210 ; aucun groupe trié par Début | S | Habitude du regroupement par hôpital : il reste un onglet |
| [P3] | P1 | Bandeau des échéances (comptes, clic = filtre) | Clic sur « Fin en T1 2027 » : 12 lignes, axe recalé ; second clic : 37 lignes | S | Aucun |
| [P4] | P1 | Fin dépassée (PL3) | 000210, 000231, 000103 en tête, trait Danger jusqu'à aujourd'hui, aucun triangle orange | S | Le mot « dépassée » peut être lu comme un reproche : le libellé reste factuel |
| [P5] | P1 | Début sans fin (PL4) | 5 lignes, aucune barre au-delà du Début, aucun pointillé | S | Aucun |
| [P6] | P1 | Sans dates : bandeau, résumé de fin de liste, vue dédiée, bouton encodeur | 82 lignes ; 33 « au 08/12/2026 » ou « au 07/12/2026 », 49 « aucun suivi » ; bouton absent pour la direction | M | Dépend des droits définis pour la file de travail |
| [P7] | P1 | Aujourd'hui en un seul trait, étiquette dans sa bande (PL8) | 0 recouvrement avec les étiquettes ; trait visible à travers chaque en-tête de groupe | S | Rectangle au-dessus de la galerie : 2 px de clic perdus |
| [P8] | P1 | Supprimer la colonne de droite ; filtre hôpital = `gProj` de l'atlas | Kennedy choisi sur l'atlas, puis Planning : 17 lignes, « Kennedy : 17 projets datés sur 25 » | S | La carte manque : elle reste sur l'atlas, à un clic |
| [P9] | P1 | Aucun montant sur l'écran (PL9) | 0 « € » dans l'écran et dans le `Tooltip` | S | Aucun |
| [P10] | P1 | Clic ou Entrée sur une ligne : vue projet de A, onglet « Dates et suivi » | Depuis 000074, la vue A s'ouvre sur 000074 ; au retour, les filtres sont conservés (le défilement ne l'est pas en Power Apps) | M | Dépend de la vue de A (tour 2) |
| [P11] | P2 | Horizon calé sur les données filtrées (PL7) | Tout : T3 2024 → T4 2027 ; Bassin Est : T2 2026 → T2 2027 ; Faisabilité : 2026 | S | L'échelle change avec le filtre : les années restent toujours étiquetées |
| [P12] | P2 | Bande de trimestre dans les groupes « Fin en Tn » | Les butées des 12 projets de T1 2027 tombent dans la bande | S | Aucun |
| [P13] | P3 | Paramètre « horizon du planning » dans les Paramètres du module (A) | Avec 18 mois, l'axe part du 01/07/2025 ; les barres coupées ont une butée gauche et leur Début dans le `Tooltip` | S | Une barre coupée cache son début : il est toujours dans la vue projet |
| [P14] | P2 | Le planning reste en lecture seule ; Début et Fin se modifient dans la vue A, chaque changement est journalisé (T17 §5, colonne Nature de A) | Modifier la Fin de 000210 crée une ligne de journal et fait sortir le projet du groupe « Fin dépassée » | S | Aucun |

## 6. Questions pour Anand
1. Que couvrent **Début et Fin** dans le fichier de contrôle : les travaux, ou tout le projet ? (000204 est en Faisabilité avec un Début au 01/03/2026 ; 000205 est une « étude ORES » en phase Projet.) La réponse décide du libellé des colonnes.
2. Une **fin dépassée** sur un projet encore en cours (000210, 000231, 000103) : retard réel ou date à mettre à jour ? Qui la corrige ?
3. Le planning doit-il montrer aussi les projets **clôturés** depuis peu (aujourd'hui exclus, périmètre « en cours ») ?
4. Si un jour la liste reçoit des **dates de phase** (ce qui changerait la liste SharePoint, donc avec votre accord), le planning pourra montrer les phases dans le temps. Est-ce souhaité ?

## 7. Pour le tour 2 (déjà repéré)
- **A** : mêmes crans de phase (à harmoniser au pixel près). Navigation du module « Pilotage · Atlas · Planning · File de travail » en haut à droite : elle remplacera mon bouton « Atlas ». La vue projet est un panneau à onglets, dont « Dates et suivi » : c'est la cible du clic.
- **C** : le classeur peut porter une feuille « Échéances » en A4 paysage (même regroupement, sans barres ou avec une barre de données Excel), au lieu d'un Gantt dessiné. À discuter.
