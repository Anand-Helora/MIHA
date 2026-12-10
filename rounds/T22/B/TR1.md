# T22, table ronde 1 — équipe B (Planning, Atlas, File de travail)

Le 10/12/2026, vers 04 h 10.

**Lu** : `CONSIGNE_DEV.md`, `JOURNAL.md`, les six `R_*.md`, les captures C01 à C16 (surtout C11, C12, C13, C15, C16), les noms publiés
par A (relais de l'arbitre) et `t21_a.py` de 03 h 54.

**Code** : `rounds/T21/B/t21_b.py` et `rounds/T21/B/essai_b.py`. Les corrections de l'arbitre sont gardées : `Ungroup(…, T)`,
`SetFocus` retiré des lignes de la liste « Hôpital », test B3 adapté.

**Contrôles** :
- `python3 -B rounds/T21/B/essai_b.py --avec-a` donne **Résultat : OK**, avec 150 vérifications de simulation, dont 33 nouvelles pour
  la T22 ; couche A : `t21_a.py` de 03 h 54 ;
- `tools/verif_studio.py` donne **OK** sur mes trois écrans et App.Formulas, régénérés dans `rounds/T22/B/gen/` (pas dans v10).

## 1. Les sept remarques communes : ce que j'ai fait

### (1) « File de travail » actif vide dans la barre (C13)
**Cause.** Les quatre surfaces de clic de la barre sont dessinées par `barre_vues` de A avec un survol opaque (`gPal.Survol`) et un
appui opaque (`gPal.Actif`). À l'émission, `miha._premier_plan` rend ce survol translucide pour une surface suivie de son libellé.
Les trois premières le sont, parce que le libellé de l'onglet suivant vient après elles. La quatrième n'a rien après elle : elle garde
son survol opaque. Dans C13, la souris est restée sur l'onglet après le clic : le survol a couvert le libellé et le trait.

**Correction.** `barre_vues` de B pose `HoverFill` = `miha.SURVOL` et `PressedFill` = `miha.APPUI` sur `{P}_btnVue0..3`.
- Dans le YAML, cela ne change que `pla_btnVue3`, `atl_btnVue3` et `fil_btnVue3`.
- **À A** : le même défaut existe au pilotage (`prj_btnVue3`). Le corriger dans `barre_vues`, pour les quatre écrans.
- **Test** : les huit propriétés de survol et d'appui de chaque écran de B sont translucides.

### (2) Planning : groupe « Fin en T2 2024 · 1 projet » sans ligne, et bandeau qui cache ses cases à 0 (C12)
**Cause du groupe fantôme.** Le libellé « Fin en T2 2024 » correspond à une clé d'échéance vide : `PlaEchLib` rend le trimestre
d'aujourd'hui moins 11. La table du planning réunit, par `Ungroup`, les projets datés et les clôturés récents. Pour Jolimont, il n'y a
aucun clôturé récent. Studio rend alors une ligne vide pour la table vide. Cette ligne a fait un en-tête (N = 1, clé vide, rangé en
dernier) et une « ligne » invisible (E vide).

**Correction.**
- `Filter(Ungroup(…), !IsBlank(K))` sur la base du planning, sur la table finale (`pla_galLignes`) et sur le bandeau (`pla_galTuiles`).
- Le même garde-fou (`!IsBlank(Num)`) est mis sur les listes réécrites (point 6).
- L'essai émule maintenant ce comportement de Studio : `Ungroup` d'une table vide rend une ligne vide. Un test montre que la formule
  sans filtre reproduit le fantôme, et que tous les groupes de Jolimont montrent leurs lignes.

**Bandeau.** Les mêmes cases pour tous les hôpitaux, 0 compris :
- Fin dépassée · à vérifier ;
- Fin d'ici au … ;
- T+1 ;
- T+2 ;
- Fin après le … ;
- Fin non renseignée ;
- Sans dates ;
- Clôturés depuis peu (sans filtre de phase ni de point).

Le test recalcule les cases en Python, Jolimont compris (« Fin dépassée 0 »).

### (3) Dates incohérentes (fin avant le début)
- **Nom convenu avec A** : `ProjDatesKo(p)` et `ProjDatesTexte(p)`. A porte aussi la règle au point C.
- **Planning** : la ligne est marquée comme une fin dépassée : icône, date de fin en Danger, butée Danger. L'info-bulle de la date et
  le nom accessible disent « dates à vérifier : fin 31/12/2026 avant le début 01/01/2027 ».
- **File** : l'onglet C la montre sans changement de ma part, avec le motif de A.
- **Tests** : sur un projet TEST (C11) ajouté aux données, à Jolimont. Les autres projets ne sont pas marqués. L'onglet C contient
  exactement les projets de `ProjRegle("C")`.

### (4) « Écarts 6 » dans la File contre « B 5 » au pilotage
L'onglet « Écarts » devient le point B. L'onglet D est ajouté. Onglets de la File :
- Budget à encoder ;
- Aucun suivi ;
- **A · Engagé** ;
- **B · Estimation** ;
- **C · À vérifier** ;
- **D · Sans montant** ;
- Sans dates ;
- FM provisoire ;
- Tous.

Les comptes sont ceux de `ProjRegle` : A 3, B 10, C 2, D 13 sur le total, les nombres du pilotage. Sur Jolimont, B donne 5, comme
le marqueur.

**Libellés.**
- Les libellés sont courts pour tenir dans 1 278 px. Le titre complet de A (`ProjRegleTitre`) est dans l'info-bulle et dans le nom
  accessible.
- La définition commence par « Point d'attention B · Estimation revue au-delà du budget : … · 10 des 12 écarts calculables ». Le
  nombre d'écarts reste donc dit.
- La clé `"ecart"` est gardée pour B (liens existants).

**Tri.** A, B et C par ampleur décroissante, puis n°, comme `ProjOrdreRegle` (test : même ordre que la fonction de A) ; D par n°.

**Notes.**
- B : écart de `ProjEcartTexte` ;
- A : « engagé − budget : » de `ProjEcartTexte` ;
- C et D : motif de `ProjRegleMotif`.

### (5) « Aller à » trouve les projets (C15, C16)
- **Un seul comportement** : `aller_projets(P, ch, retour=<vue>)` et `ProjCherche` de A, appelés par `ecran_b` sur mes trois écrans.
- **Ce qui est cherché** : n° avec ou sans zéros, N° FM, mots de l'intitulé.
- **Résultats** : un seul projet s'ouvre (`locRetour` = la vue de B) ; plusieurs donnent une liste ; aucun renvoie à la recherche de
  Locaux.
- **Tests** sur les trois écrans : « 151 » ouvre 000151 ; « 24/3001202 » liste 000021 et 000139.
- **Ajustements de l'essai pour les contrôles de A** :
  - `colProjRech` est admise ;
  - `lblProjResFermer` est une étiquette cliquable comme `lblResFermer` ;
  - la navigation de recherche est acceptée : `{locProjet: p.Num, locRetour: <vue>, locOnglet: "journal", …}`.

### (6) Lenteur : la File analysée en 9 min
La galerie de la File ne calcule plus rien par ligne. `FilCharger()` (App.Formulas, fonction `Void`) remplit `colFil` une fois :
- à l'ouverture de l'écran, après `ProjetsCharger(false)` ;
- après « Relire » et « Réessayer ».

**Contenu de `colFil`.**
- Elle est remplie dans l'ordre de A (`ProjOrdre`).
- Elle porte les règles A à D, les ampleurs, les textes d'écart, les motifs C et D, les clés de tri et « quatre montants vides ».

**Ce qui ne fait plus que filtrer et trier `colFil`.**
- la galerie (`fil_galLignes`) ;
- les comptes des onglets ;
- la définition de l'onglet.

**Mêmes réécritures** pour l'atlas (`atl_galProjets`) et la vue « Sans dates » du planning (`pla_galSans`). Il n'y a plus de
`ForAll(Sequence(…), Index(…))` : ce sont les lignes de `colProj` telles quelles, groupées par hôpital par un `Ungroup` sur
`ProjSites`, et l'ordre de A est gardé par `Filter`.

**Tests.**
- Les galeries ne contiennent ni `Sequence` ni `Index`, et celle de la File ni `ForAll` ni `ProjRegle`.
- `colFil` compte 119 lignes et est recalculée aux trois endroits.
- Les ordres sont identiques à ceux de A.

À mesurer dans Studio par l'arbitre : le temps d'analyse au collage de la File.

### (7) Clôturés comptés au planning mais introuvables (BIM 8, C12)
La case « Clôturés depuis peu » ouvre maintenant la **liste de tous les clôturés du périmètre**. Cette vue « Sans dates » réutilise la
même galerie, avec un drapeau `locPlaClo`.
- Colonnes : Fin du projet, au lieu du suivi ;
- Tri : fin la plus récente d'abord ;
- Titre : « 53 projets clôturés, dont 1 avec une Fin du projet. » ;
- « Lecture seule » ;
- Un clic ouvre la vue projet.

Un second clic sur la case revient au planning. Les clôturés récents restent dessinés dans le planning, comme avant. Un site vide
s'écrit « non renseigné » dans la colonne Hôpital.

### En plus, peu coûteux : la portée dans le titre (TOP R6, filtre oublié)
« Planning des projets · Kennedy », « File de travail · Jolimont », « Atlas des projets · Bassin Est ». C'est le seul `lblTitre` de
chaque écran ; rien n'est ajouté sans filtre. **À A** : à décider pour le pilotage, s'il veut le même geste.

## 2. Classement de toutes les remarques des six personas

**Légende.**
- **N** : fait cette nuit (B) ;
- **N-A** : cette nuit, par A ;
- **P** : plus tard ;
- **R** : refusée ;
- **Anand** : décision ou réglage SharePoint d'Anand.

Quand une remarque touche A et B, je donne la part de B.

### ASM (assistant manager)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | « Aller à » ne trouve pas les projets | N (B) + N-A | Point (5), sur les 4 écrans |
| R2 | Classeur absent, rien à imprimer | P / A | Export (arbitrage 11) ; impression de la vue : lot suivant |
| R3 | Projet d'essai compté | Anand / A | Valeur « Essai » de « Nature de ligne » à créer (liste SharePoint) |
| R4 | Fin avant le début acceptée, puis dessinée sans alerte | N-A (saisie) + N (B) | Point (3) |
| R5 | Groupe annoncé sans ligne | N | Point (2) |
| R6 | Même sujet, nombres différents (Écarts 6 / B 5 ; deux « 12 » ; pas de D) | N (B) + A (« 12 ») | Point (4) ; les deux « 12 » du panneau sont à A |
| R7 | Quelle date mettre en bas de la note | A | `ProjFraicheur` (A) ; B affiche la phrase de A |
| R8 | Onglet actif « File de travail » vide | N | Point (1) |
| R9 | « Déposer un justificatif » actif | A | Vue projet |
| R10 | Droits trop larges | Anand | SharePoint |
| R11 | Attentes longues | N (File, Atlas, Sans dates) + P (mesure) | Point (6) ; à mesurer dans l'appli publiée |
| R12 | Centimes arrondis | A | Mise à jour et journal |
| R13 | Repères « B 5 · D 4 » absents quand un projet est ouvert | A | Pilotage |
| R14 | « N° FM non renseigné » suivi de « provisoire » | A | `ProjFmProvisoire` (A) ; la File de B écrit déjà « FM non renseigné » sans « provisoire » |

### BEA (bureau d'études)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | Fin avant le début | N-A + N (B) | Point (3) |
| R2 | Phase et date dans une même mise à jour | A | Formulaire |
| R3 | Recherche d'un n° | N | Point (5) |
| R4 | « Mes projets » | P / Anand | Il faut une colonne « Gestionnaire de projet » dans la liste (Anand), puis un filtre sur les 4 vues |
| R5 | Groupe « Fin en T2 2024 » sans ligne | N | Point (2) |
| R6 | Planning presque vide ; « Poser les dates » depuis Sans dates | P | La ligne ouvre déjà la vue projet sur « Dates et suivi ». Ouvrir le formulaire avec la nature « Dates du projet » déjà choisie demande un contexte nouveau chez A (à convenir au tour 2). Jalons : plus tard. |
| R7 | Messages de saisie | A | |
| R8 | Date de l'événement sans calendrier | A | |
| R9 | Tab depuis Motif | A | |
| R10 | Centimes | A | |
| R11 | Avenant et sa pièce | P / A | |
| R12 | Onglet actif vide | N | Point (1) |
| R13 | Projet d'essai compté | Anand / A | Comme ASM R3 |
| R14 | Lenteur | N (part B) + P (mesure) | Point (6) |

### BIM (BIM manager)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| 1 | La vue projet ne dit pas « où » | P / A | Onglet Locaux : lot suivant |
| 2 | Rattacher un projet à des locaux | P | Données HEL-ISE à relier ; hors du lot |
| 3 | Bloc seulement dans l'intitulé | P | Même raison |
| 4 | « Aller à » | N | Point (5) |
| 5 | Compteurs de phase différents selon la vue | A | Les vues de B comptent déjà la portée choisie ; le pilotage est à A |
| 6 | Projet d'essai | Anand / A | |
| 7 | Fin avant le début | N-A + N | Point (3) |
| 8 | Clôturés comptés mais introuvables | N | Point (7) |
| 9 | Paramètres : point D, effet par réglage | A | |
| 10 | Labo compté comme hôpital ; table des sites à part de Locaux | P / Anand | `ProjSites` (A) : référentiel commun avec Locaux à décider |
| 11 | Onglet actif vide | N | Point (1) |
| 12 | Doublons et N° FM partagés | P / A | F24 : dans la vue projet (A). La recherche liste déjà les deux projets d'un FM partagé. |
| 13 | N° FM vide « non renseigné » et « provisoire » | A | |
| 14 | Marqueurs disparaissent quand un projet est ouvert | A | |

### EXP (expert du suivi budgétaire)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| 1 | Recherche | N | Point (5) |
| 2 | Centimes, journal | A | |
| 3 | Estimation à −99 % sans avertissement | A | |
| 4 | Fin avant le début | N-A + N | Point (3) |
| 5 | Messages d'erreur | A | |
| 6 | N° FM non corrigeable, « non renseigné (provisoire) » | A | |
| 7 | Dates absentes du journal | A | |
| 8 | Phase et dates en deux mises à jour | A | |
| 9 | Tab | A | |
| 10 | Reprise de 70 projets trop longue | P | Saisie en série : lot suivant |
| 11 | TEST « aucun suivi » après une mise à jour qui cite un fichier | A / Anand | Question F5 |
| 12 | Journal non protégé, réglages modifiables | Anand | |

### MAN (manager)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | Marqueurs sur bassin et total | A | |
| R2 | Sous-titre du pilotage | A | |
| R3 | Exécution en tête des listes | R (pour cette nuit) / Anand | Arbitrage 4 : ordre du cycle partout ; question ouverte pour Anand (D6) |
| R4 | Recherche | N | Point (5) |
| R5 | « Ce qui a bougé » | P / A | |
| R6 | Projet d'essai | Anand / A | |
| R7 | Baisse de 99 % | A | |
| R8 | Fin avant le début dans le planning | N-A + N | Point (3) |
| R9 | Bandeau sans cases vides ; groupe vide | N | Point (2) |
| R10 | Barre du taux limitée à 100 % | A | |
| R11 | File : onglet vide ; B et D ; quel chiffre citer | N | Points (1) et (4) |
| R12 | Personne n'est nommé | P / Anand | Colonne de gestionnaire à créer |
| R13 | Rien à emporter | P / A | Export |
| R14 | Journal et seuils modifiables par tous | Anand | |
| R15 | Lenteurs | N (part B) + P (mesure) | Point (6) |

### TOP (haute direction)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | Projet d'essai dans les chiffres | Anand / A | |
| R2 | Seuils et journal modifiables | Anand | |
| R3 | Saisie fausse non signalée | N-A + N (dates au planning et au point C) | Point (3) ; −99 % : A |
| R4 | Recherche | N | Point (5) |
| R5 | Total qui ne couvre pas la moitié des projets | A | |
| R6 | Filtre non nommé en haut de l'écran | N | Portée dans le titre des trois vues de B |
| R7 | Onglet actif vide | N | Point (1) |
| R8 | Planning : groupe 2024 sans ligne, bandeau variable | N | Point (2) |
| R9 | Temps d'attente | N (part B) + P (mesure) | Point (6) |
| R10 | Rien à emporter en comité | P / A | |
| R11 | Changements depuis le dernier comité | P / A | |
| R12 | Bouton vert « Mettre à jour » | A | |
| R13 | Bouton de thème qui change de nom | R (pour B) | En-tête commun de l'appli (T12), hors du module ; à l'arbitre si besoin |

## 3. Formules et contrôles changés depuis v10 (pour le collage)

**Méthode.** J'ai comparé propriété par propriété `v10/screens/*.yaml` et la sortie de mon essai (`rounds/T22/B/gen/`, liste complète
dans `gen/diff_v10.json`). Aucun contrôle n'est retiré.

**App.Formulas, section B.**
- Ajout : `FilCharger(): Void` ;
- Modification : `FilOnglets` (9 onglets : A, B, C, D).

**Scr_ProjPlanning**
- `OnVisible` de l'écran : `locPlaClo` initialisé.
- Contrôles ajoutés par `aller_projets` de A : `pla_rectProjRes`, `pla_lblProjResT`, `pla_lblProjResFermer`, `pla_galProjRes` et ses
  enfants `pla_rectProjResSep`, `pla_lblProjResV`, `pla_lblProjResL`, `pla_btnProjRes`.
- Propriétés modifiées :

| Contrôle | Propriétés |
|---|---|
| `pla_galLignes` | Items |
| `pla_galTuiles` | Items |
| `pla_galSans` | Items, AccessibleLabel |
| `pla_btnTuile` | OnSelect, AccessibleLabel |
| `pla_fondTuile` | Fill |
| `pla_rectTuileSel` | Visible |
| `pla_btnVoirSans`, `pla_btnVideAction` | OnSelect |
| `pla_btnLigne` | AccessibleLabel, Tooltip |
| `pla_imgFin` | Visible |
| `pla_lblFin` | X, Color, FontWeight, Tooltip |
| `pla_imgLigne` | Image |
| `pla_btnSans` | AccessibleLabel |
| `pla_imgCranSans` | Image |
| `pla_lblSansT`, `pla_lblSansS`, `pla_lblSansCol4` | Text |
| `pla_lblSansSuivi` | Text, Color, Italic |
| `pla_lblSansHopital` | Text, Italic |
| `pla_lblTitre` | Text |
| `pla_btnVue3` | HoverFill, PressedFill |
| `pla_txtAller` | OnChange, HintText, AccessibleLabel (A) |
| `pla_lblIndice` | Text, Color, Height, Visible (A) |
| `pla_rectIndice` | Height, Visible (A) |

**Scr_ProjAtlas**
- Contrôles ajoutés par `aller_projets` de A : les mêmes 8, préfixe `atl_`.
- Propriétés modifiées :

| Contrôle | Propriétés |
|---|---|
| `atl_galProjets` | Items |
| `atl_btnLigne` | AccessibleLabel, Tooltip |
| `atl_lblBudget` | Text, Tooltip |
| `atl_lblBudget2` | Text |
| `atl_lblTitre` | Text |
| `atl_btnVue3` | HoverFill, PressedFill |
| `atl_txtAller` | OnChange, HintText, AccessibleLabel (A) |
| `atl_lblIndice`, `atl_rectIndice` | comme au planning (A) |

**Scr_ProjFile**
- `OnVisible` de l'écran : `FilCharger()` ajouté à la fin.
- Contrôles ajoutés :
  - onglet 9 : `fil_btnOnglet8`, `fil_lblOnglet8`, `fil_lblOngletN8`, `fil_rectOngletSel8` ;
  - par A : les 8 de `aller_projets`, préfixe `fil_`.
- Propriétés modifiées :

| Contrôle | Propriétés |
|---|---|
| `fil_galLignes` | Items, Visible |
| `fil_lblAide` | Text, Color |
| `fil_lblNote` | Text |
| `fil_btnLigne` | AccessibleLabel |
| `fil_btnOnglet0..7` | X, Width, AccessibleLabel, Tooltip ; OnSelect pour 2, 3, 5, 6, 7 |
| `fil_lblOnglet0..7` | X ; Text, Width, Color, FontWeight pour 2 à 7 |
| `fil_lblOngletN0..7` | Text, X, Width |
| `fil_rectOngletSel0..7` | X, Width ; Visible pour 2, 3, 5, 6, 7 |
| `fil_lblCol0..7`, `fil_rectColSep`, `fil_lblVide`, `fil_lblNcT`, `fil_lblNcTexte`, `fil_lblPied`, `fil_lblPiedClic` | Visible |
| `fil_btnRelire`, `fil_btnReessayer` | OnSelect (+ `FilCharger()`) |
| `fil_lblTitre` | Text |
| `fil_btnVue3` | HoverFill, PressedFill |
| `fil_txtAller`, `fil_lblIndice`, `fil_rectIndice` | comme au planning (A) |

**Pour coller** : la File change beaucoup, parce que les onglets sont renumérotés pour l'ordre A, B, C, D. Je conseille de coller
l'écran entier plutôt que propriété par propriété (règle 8 de Studio).

## 4. Points pour le tour 2 (revue croisée avec A)
1. `barre_vues` : appliquer le survol et l'appui translucides dans la fonction de A (pilotage compris). Mon correctif deviendra alors
   sans effet, et je le retirerai.
2. `aller_projets` ouvre la vue projet sur l'onglet « journal ». Depuis mes listes, j'ouvre « dates » (D14). À aligner, si A le
   souhaite.
3. « Poser les dates » depuis « Sans dates » (BEA R6) : il faudrait un contexte d'entrée de `Scr_ProjMaj` (nature déjà choisie).
4. Portée dans le titre : faut-il la même chose au pilotage ?
5. L'émulation de l'`Ungroup` vide repose sur la capture C12. Si l'arbitre peut vérifier dans Studio que l'en-tête fantôme a disparu
   après collage, l'hypothèse sera confirmée.

## Résumé (10 lignes)
1. Les sept remarques communes sont traitées dans `t21_b.py`. L'essai `--avec-a` est OK (150 vérifications, dont 33 nouvelles) et `verif_studio` est OK.
2. Onglet « File de travail » vide : survol opaque du dernier onglet de la barre ; `{P}_btnVue3` rendus translucides (A : même correction au pilotage).
3. Groupe « Fin en T2 2024 » fantôme : ligne vide rendue par `Ungroup` sur une table vide ; `Filter(…, !IsBlank(K))` ajouté ; le bandeau garde ses 8 cases à 0.
4. Fin avant le début (`ProjDatesKo`, `ProjDatesTexte` de A) : marquée au planning comme une fin dépassée ; l'onglet C de la File la montre (règle de A).
5. File : onglets A · Engagé, B · Estimation, C · À vérifier, D · Sans montant, mêmes nombres qu'au pilotage (B 5 à Jolimont, 10 au total).
6. « Aller à » : `aller_projets` et `ProjCherche` de A sur les trois écrans de B (« 151 » ouvre 000151 ; un N° FM partagé liste ses projets).
7. Lenteur : `FilCharger()` remplit `colFil` une fois ; galeries de la File, de l'atlas et de « Sans dates » sans `ForAll(Sequence, Index)`.
8. Clôturés : la case ouvre la liste de tous les clôturés du périmètre (fin, n°, vue projet) ; portée dans le titre des trois vues.
9. Changé : `FilCharger`, `FilOnglets`, `pla_galLignes`/`galTuiles`/`galSans`, `pla_lblFin`/`imgFin`, `atl_galProjets`/`lblBudget`, `fil_galLignes`/`lblAide`/onglets 0 à 8, `{P}_lblTitre`, `{P}_btnVue3`.
10. Plus tard : « Mes projets » (colonne de gestionnaire), « Poser les dates », Locaux, impression ; refusé cette nuit : Exécution en tête (arbitrage 4).
