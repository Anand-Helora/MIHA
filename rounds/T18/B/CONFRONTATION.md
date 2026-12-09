# T18, équipe B « Planning », tour 2 : confrontation avec A et C, et version 2

Lu :
- `A/PROPOSITION.md`, `A/CONFRONTATION.md` (tour 2), les PNG A1, A2, A3, A5 et les nouveaux `v2_A3c` / `v2_A3d` (vue projet ouverte depuis le planning), ainsi que le code de `maquette_A.html` (crans, barre des vues, retour au planning) ;
- `C/PROPOSITION.md`, `C/pages/planche_16_pages.png` et la page 8 (Registre) ;
- la fin de `CONSIGNE.md` (réponses d'Anand de 20 h 03) et la précision de A transmise par le coordinateur : la vue projet s'ouvre avec le **n° de projet** (Title).

## 0. Ce qui est livré au tour 2 (`rounds/T18/B/`)
| Fichier | Contenu |
|---|---|
| `planning.html` | **Version 2**, interactive, sans aucun champ financier. Paramètres : `?clair`, `?grp=hop`, `?site=KEN`, `?bassin=Est`, `?phase=Projet`, `?ech=SANS`, `?role=direction` (par défaut : encodeur, comme A), `?horizon=18`, `?survol=…`. Un clic (ou Entrée) sur une ligne ouvre `../A/maquette_A.html?projet=<n°>&depuis=planning`. |
| `planning_v1.html` | La version 1, gardée pour les PNG du tour 1 |
| `planning_v2_sombre.png`, `planning_v2_clair.png` | Vue par défaut, regroupée par échéance |
| `planning_v2_clic_000210_vue_A_sombre.png` | Résultat réel du clic sur 000210 : vue projet de A, onglet « Dates et suivi », retour « Planning » |
| `planning_v2_clavier_kennedy_vue_A_clair.png` | Planning filtré sur Kennedy, rôle direction, Entrée au clavier sur la 1re ligne : vue de A en lecture seule |
| `planning_v2_hopital_survol_clair.png` | Regroupement par hôpital, survol de 000074 |
| `planning_v2_horizon18_sombre.png` | Réglage « les 18 derniers mois » : 3 barres coupées, marquées d'un chevron |
| `planning_v2_sans_dates_sombre.png`, `planning_v2_vide_tubize_clair.png` | Les 82 projets sans dates (avec en-têtes de colonnes) ; état vide |

Tous les PNG ont été regardés. Mesures sur 10 états (`/tmp/t18b/check3.py`) :
- **0 intitulé coupé** : passage à la ligne, au plus 2 lignes (7 sur 37 en vue par défaut) ;
- 0 recouvrement de l'étiquette « Aujourd'hui » ;
- le sous-titre ne passe jamais sous la barre des vues ;
- la légende n'est jamais coupée ;
- **0 « € » sur l'écran**.

Parcours testé (`/tmp/t18b/flux.py`) :
- clic sur 000210 : `A/maquette_A.html?projet=000210&depuis=planning`, fil « Projets ⊢⊣ Planning ⊢⊣ 000210 », onglet « Dates et suivi » ;
- au clavier : 31 tabulations, puis Entrée, même résultat ; en rôle direction, pas de « Mettre à jour » ;
- « ‹ Planning » ramène au planning, sans erreur de page.

`check-evidence.js` (frontend-design-direction) répond « Evidence record complete ».

---

## 1. Avec l'équipe A (Pilotage et projet)

### Accords, et ce que je reprends
| Élément de A | Dans le planning v2 |
|---|---|
| **Barre des vues** « Pilotage · Atlas · Planning · File de travail » (732, 68), « Exporter le classeur » (1132, 68), icône Paramètres (1314, 68) | Mêmes positions, même style. Planning actif. « File de travail » absente pour la direction. Le bouton « Atlas » de la v1 disparaît. |
| **Crans de phase** : A v2 a repris ceux de ma v1 (37 × 8, cases de 7 × 8, `AccentTexte` jusqu'à la phase, `TraitFort` ensuite) et retiré sa rampe de 4 tons | Les deux équipes avaient chacune adopté le dessin de l'autre. La v2 revient donc au dessin commun, celui de A v2, au pixel près. Les onglets de phase sont sans crans, comme chez A (« Exécution 49 »). |
| **Ouverture de la vue projet par le n°** (Title), onglet « Dates et suivi », retour « Planning » | Appliqué. La maquette navigue vers `../A/maquette_A.html?projet=<n°>&depuis=planning` (avec `&clair` et `&role=direction` si besoin). En Power Apps, sur le bouton de ligne : `Navigate(Scr_Projets; ScreenTransition.None; {locProjet: ThisItem.Title; locOnglet: "dates"; locRetour: "planning"})`. J'avais écrit `ThisItem.ID` au tour 1 : A a raison, une seule clé, celle du classeur. |
| Onglet « Dates et suivi » de A (Début, Fin, « Échéance (planning) » avec la clé calendaire de B, suivi budgétaire, note sur la phase) | Je le prends tel quel. Il reprend mot pour mot ma règle « fin dépassée, ce n'est pas forcément un retard ». |
| **Horizon du planning** dans les Paramètres, groupe « Suivi et planning » : « Calé sur les dates » (défaut) ou « Les N derniers mois » | Le planning lit ce réglage (`?horizon=18` dans la maquette). Avec 18 mois, l'axe part du 01/04/2025 au lieu du 01/07/2024, et 3 barres sont coupées à gauche (000231, 000074, 000103), avec un chevron ; leur Début reste dans la vue projet. Clé proposée : `Projets.PlanningHorizonMois`, 0 pour « calé sur les dates ». Qui peut le changer : les administrateurs du module nommés par Anand. |
| Palette (`Vide`, `TraitFort #35504F`), formats de date | Repris. |
| « Un bouton sans droit est absent, pas grisé » | Appliqué (file « Sans dates », File de travail). |

### Un défaut trouvé en testant le retour (à corriger par A)
Depuis le planning **non filtré**, clic sur 000210 (Kennedy), puis « ‹ Planning » : on revient sur `planning.html?site=KEN`. Le retour applique donc l'hôpital du projet, un filtre que l'utilisateur n'a jamais posé : il ne retrouve plus ses 37 lignes, mais seulement 17.

La cause est dans `versPlanning()` : ce sont les variables du pilotage (`S.site`), et non les filtres d'origine du planning, qui construisent l'adresse de retour. Or le « marquage » de l'hôpital du projet, à gauche, alimente `S.site`.

**Correction proposée** :
- en Power Apps, marquer l'hôpital du projet par une variable locale (`locSiteMarque`), jamais par `gProj` ; au retour, `Navigate(Scr_Planning)` sans toucher à `gProj` ;
- dans la maquette, le planning transmettra ses filtres (`&pl=site:…;phase:…`), que `versPlanning()` rendra tels quels.

Avec le planning filtré sur Kennedy, le retour est juste (`?site=KEN&clair`). Le rôle n'est pas retransmis, ce qui ne compte qu'en maquette.

### Ce que je propose encore à A (P3, facultatif)
Dans « Dates et suivi », un **mini-axe** de 632 × 64 px sous les dates, avec la même grammaire que le planning :
- barre neutre et butée de fin ;
- trait « aujourd'hui » chaud ;
- segment Danger de la fin à aujourd'hui pour une fin dépassée ;
- butée seule pour un début sans fin.

En Power Apps, c'est la même UDF `PlanningLigneSvg(...)` avec l'horizon du projet. Ce n'est pas indispensable : l'onglet de A dit déjà tout en texte.

### Désaccords avec A
1. **« Le planning peut reprendre l'ordre de groupement Faisabilité → Exécution »** (A, tour 1, §11) : non pour les lignes du planning. Regrouper par phase sur un axe du temps referait l'erreur n° 1 du diagnostic, qui faisait lire la phase comme une période. La phase se lit sur chaque ligne grâce aux crans, et les onglets de phase filtrent. Le regroupement reste Échéance (par défaut) ou Hôpital. A ne l'a pas maintenu au tour 2 : je le note seulement.
2. Aucun autre désaccord. Mon idée d'un Planning en conteneur de `Scr_Projets` (première version de ce document) est **abandonnée** au profit du `Navigate` de A : écran `Scr_Planning` séparé, `gProj` global, et retour par `locRetour`.

---

## 2. Avec l'équipe C (classeur Excel)

### Accords
Un seul export, sans portée ; aucun montant inventé ; contrôle croisé MIHA / classeur ; échelle de phase F · Pg · Pj · E au Registre, déjà là ; Début et Fin dans `tProjets` ; lien du n° vers la vue projet ([P8] de C), **par le n°** comme le demande A.

### Désaccord léger
Depuis la feuille « Échéances », le lien doit ouvrir l'onglet **« Dates et suivi »**. Il faut donc ajouter `locOnglet: "dates"` côté appli (`&onglet=dates` dans l'adresse). Le `OnVisible` de A force aujourd'hui « journal » pour un lien venu du classeur : il faut qu'il lise `Param("onglet")`.

### Ma proposition : la feuille « Échéances » (A4 paysage), contenu exact
Elle répond au [P9] de C (« page des dates d'après le planning retenu avec B »). **Aucun montant, aucune barre** : sur papier, le tableau porte les dates, et un Gantt imprimé referait les défauts du diagnostic.

**Place et impression**
- Après « Attention », avant « Registre ».
- Paysage, A4, échelle 100 %, marges des pages paysage de C (0,45 po).
- Zone d'impression : A1:L(dernière). Ligne d'en-tête de tableau répétée.
- Saut de page jamais au milieu d'un groupe s'il tient sur une page (`paginer()` de C). Avec les données du 9/12/2026, cela donne 2 pages, avec un saut avant « Fin en T2 2027 » ; le classeur passe de 16 à 18 pages.
- En-tête et pied : le gabarit de C (« HELORA Projets en cours », « Suivi budgétaire au … », pied « Échéances des projets datés », « page n / N »).
- Une ligne de plus au sommaire de la garde.

**Haut de page**
- Titre : « Échéances des projets datés » (20 pt, vert Helora, cote orange).
- Chapeau calculé (avec `FIXED`, comme C) : « 37 projets en cours ont un Début sur 119 ; 32 ont aussi une Fin. Classés par échéance au 09/12/2026, les fins dépassées en tête. Aucune date n'est déduite ; la phase est celle du jour de l'export. »
  - Formules : `COUNT(tProjets[Début])`, `ROWS(tProjets)`, `COUNT(tProjets[Fin])`, `pExportLe`.
- **8 tuiles** : Fin dépassée **3** · Fin d'ici au 31/12/2026 **7** · Fin en T1 2027 **12** · Fin en T2 2027 **8** · Fin en T3 2027 **1** · Fin en T4 2027 **1** · Fin non renseignée **5** · Sans dates **82**.
  - Formules : `COUNTIF(tEcheances[Échéance]; libellé)`, et pour « Sans dates », `ROWS(tProjets) − COUNT(tProjets[Début])`.
  - Seules les tuiles des groupes non vides sont remplies.

**Tableau nommé `tEcheances`** (largeurs en px pour 1 036 px utiles)
| Col. | En-tête | Largeur | Contenu | Écrit par |
|---|---|---|---|---|
| A | Échéance | 150 | « Fin dépassée », « Fin d'ici au 31/12/2026 », « Fin en T1 2027 »… « Fin non renseignée ». En gras sur la 1re ligne du groupe, gris ensuite (comme « Hôpital » au Registre). | le flux |
| B | N° | 52 | texte « 000074 » ; lien vers la vue projet, onglet « Dates et suivi » | le flux |
| C | Intitulé | 330 | `INDEX/MATCH` sur `tProjets`, retour à la ligne, hauteur automatique | modèle |
| D | Hôpital | 100 | `INDEX/MATCH` | modèle |
| E | Phase | 92 | `INDEX/MATCH`, en toutes lettres | modèle |
| F–I | F · Pg · Pj · E | 4 × 18 | point de la phase actuelle, même rampe que le Registre | modèle |
| J | Début | 72 | `INDEX/MATCH`, `jj/mm/aaaa` | modèle |
| K | Fin | 82 | `INDEX/MATCH`, `jj/mm/aaaa` ; vide → « non renseignée » en italique gris ; fin dépassée en rouge **et** gras | modèle |
| L | État de la fin | 86 | `=IF([@Fin]="";"non renseignée";IF([@Fin]<INT(pExportLe);"dépassée";"à venir"))` : l'état s'écrit en toutes lettres, il ne dépend pas de la couleur (WCAG 1.4.1) | modèle |

**Tri** (fait par MIHA, comme `tSurveiller`) :
- les groupes dans l'ordre : Fin dépassée, puis la fin du trimestre en cours, puis les trimestres croissants, puis Fin non renseignée ;
- dans un groupe : Fin croissante, puis Début, puis N°.

Le flux reçoit un paramètre de plus, **`Echeances`**, au format JSON `[{"echeance":"Fin dépassée","no":"000210"},…]`. Il est produit par `ProjEcheances(t)`, la fonction même qui ordonne la galerie du planning. Le script écrit ces 2 colonnes, et le modèle relit le reste.

**Pied du tableau**
- « Sans dates : 82 projets en cours n'ont pas de Début. Par hôpital : Jolimont 21, Lobbes 11, Nivelles 10, Tubize 7, Kennedy 8, Constantinople 9, Warquignies 14, Labo de Nimy 1, Groupe HELORA 1. Ils figurent au Registre. »
  - Formules : `COUNTIFS(tProjets[Site];code;tProjets[Début];"")` sur les 9 codes fixes.
- Trois règles en 8,5 pt :
  1. « Fin dépassée : Fin antérieure à la date de l'export, projet toujours en cours. Ce n'est pas un jugement de retard : la liste ne dit pas si la date est à mettre à jour. »
  2. « La phase est celle du jour de l'export ; la Liste des projets ne contient aucune date de phase. »
  3. « Aucune date n'est déduite : un Début sans Fin reste « non renseignée », un projet sans Début n'est pas dans ce tableau. »

**Contrôle** : 4 lignes de plus dans `tControle` :
- Projets datés 37 ;
- Projets avec une Fin 32 ;
- Fins dépassées 3 ;
- Lignes de `tEcheances` = Projets datés.

Un écart fait passer le classeur à « À vérifier », comme pour les 19 autres indicateurs.

---

## 3. Note gan-evaluator, v2
Mode atteint : **screenshot** (captures et mesures DOM avec Playwright en Python, pas de Playwright MCP). C'est une auto-évaluation, donc à lire avec la prudence que le profil demande. Seuil : 7,0.

| Critère (poids) | T17 | B v1 | **B v2** | Ce qui a changé, et ce qui reste |
|---|---|---|---|---|
| Qualité visuelle (0,3) | 5 | 7 | **8** | Même cadre que le Pilotage de A (titre, barre des vues, onglets de phase, crans communs) : le module se lit comme un seul outil, et la vue projet est réellement celle de A. Sous-titre raccourci, plus de chevauchement. Reste : la gauche de l'axe est peu remplie par défaut (le réglage existe sans être imposé), et les lignes de deux hauteurs rompent un peu le rythme. |
| Originalité (0,2) | 5 | 6 | **6** | Rien de neuf sur le fond : planning par échéance, bande de trimestre, bandeau qui sert de filtre. |
| Finition (0,3) | 4 | 7 | **8** | 0 intitulé coupé (au lieu de 9 sur 37), 0 débordement et 0 « € » dans 10 états mesurés, filtre d'hôpital à position fixe, aucune erreur de page sur le parcours aller-retour. Reste : 31 à 33 tabulations avant la 1re ligne, et l'infobulle riche n'existe pas en Power Apps (`Tooltip` texte). |
| Fonctionnement (0,2) | 4 | 7 | **8** | Le clic et Entrée ouvrent la vraie vue projet de A, par le n°, sur « Dates et suivi », avec le retour au planning. Les droits se suivent d'un écran à l'autre, et le réglage d'horizon fonctionne. Reste : rien n'est testé dans Power Apps, et le retour impose l'hôpital du projet (défaut de A, correction proposée ci-dessus). |
| **Pondéré** | **4,5** | **6,8** | **7,6 : réussi** | 0,3 × 8 + 0,2 × 6 + 0,3 × 8 + 0,2 × 8 |

## 4. Résumé (8 lignes)
1. La v2 prend le cadre de A : barre des vues (Pilotage, Atlas, Planning, File de travail), export unique, Paramètres, onglets de phase.
2. Les crans de phase sont redevenus communs : A avait repris les miens, j'avais pris les siens ; on garde le dessin de A v2.
3. Clic ou Entrée sur une ligne : vue projet de A par le n° (`locProjet: ThisItem.Title`), onglet « Dates et suivi », retour Planning ; testé.
4. Défaut trouvé : le retour impose l'hôpital du projet (37 lignes deviennent 17) ; correction proposée à A (`locSiteMarque`, `gProj` intact).
5. Plus aucun intitulé coupé (au plus 2 lignes), 0 débordement et 0 « € » mesurés sur 10 états.
6. L'horizon « les N derniers mois » de A est branché (18 mois : 3 barres coupées) ; mini-axe de « Dates et suivi » proposé en P3.
7. À C : feuille « Échéances » A4 paysage, `tEcheances` (12 colonnes, aucun montant), 8 tuiles, tri par MIHA, 4 contrôles de plus.
8. Note gan-evaluator : 4,5 (T17), 6,8 (v1), 7,6 (v2), au-dessus du seuil de 7.

---

## 5. Version 3 : réponses d'Anand (20 h 49)
`planning.html` est la v3 ; la v2 est gardée dans `planning_v2.html`. PNG regardés :
- `planning_v3_sombre.png` et `planning_v3_clair.png` : vue par défaut ;
- `planning_v3_fin_de_liste_clotures_sombre.png` : bas de liste, avec la section des clôturés ;
- `planning_v3_clotures_12mois_sombre.png` : case « Clôturés depuis peu », réglage par défaut ;
- `planning_v3_clotures_24mois_clair.png` : même case, réglage passé à 24 mois.

Mesures sur 12 états : 0 intitulé ou case du bandeau coupé, 0 recouvrement, **0 « € »**, et le mot « retard » n'apparaît nulle part.

| Réponse d'Anand | Ce qui change |
|---|---|
| 1. Début et Fin couvrent **tout le projet** | Les libellés deviennent « Début du projet » et « Fin du projet » : colonne, sous-titre, en-têtes de groupe, légende, infobulle, vue « Sans dates », état vide. |
| 2. Fin dépassée : **la signaler**, sans plus | Groupe « Fin du projet dépassée, projet toujours en cours » ; icône et date en Danger. Aucun « retard », aucune correction imposée. Pour C : la règle 1 de la feuille « Échéances » devient « Fin du projet antérieure à la date de l'export, projet toujours en cours : signalée, sans autre appréciation ». |
| 3. Clôturés depuis peu : **oui** | Une 9e case au bandeau : « Clôturés depuis peu », **0 sur 53**. Une section en fin de liste, dans les deux regroupements. Une vue dédiée au clic sur la case. Détail ci-dessous. |
| 4. Dates de phase : **non** | Rien ne change : la phase reste celle d'aujourd'hui, en colonne, et la légende le dit. |

**Règle « clôturés depuis peu », honnête avec les données d'aujourd'hui**
- Un projet clôturé est récent s'il a une **Fin du projet dans les N derniers mois**. N est le paramètre `Projets.ClotureRecenteMois`, 12 par défaut ; je propose à A de l'ajouter aux Paramètres, groupe « Suivi et planning ».
- Avec 12 mois (depuis le 09/12/2025) : **aucun**. Le seul clôturé daté, 000011 « A +3 : HDJ MED/CHIRURGICAL » (Jolimont, du 31/12/2024 au 01/03/2025), est plus ancien. L'écran l'écrit : « Sur 53 projets clôturés, 1 a une Fin du projet (000011, 01/03/2025, plus ancienne) ; 52 n'ont aucune date : ils sont comptés, jamais listés comme récents. « Modifié » (décembre 2026 pour tous) ne date pas une clôture. »
- Avec 24 mois : 000011 apparaît, avec sa barre, des crans gris pleins et la phase « Clôturé ». Sa fin n'est jamais marquée « dépassée ».
- Plus tard, la date de clôture viendra du **journal** : date de l'événement de la ligne de nature « Changement de phase » dont la nouvelle valeur est Clôturé. La règle deviendra « date de clôture dans les N derniers mois », sans changer d'écran.
- Avec un filtre d'hôpital, la maquette ne connaît pas le nombre de clôturés par hôpital (le relevé ne donne que le total). Elle le dit au lieu de l'inventer ; MIHA le comptera dans la liste.
- Power Apps : `colClotures` est chargée avec les lignes « Projet » de statut Clôturé, puis filtrée sur `Fin >= DateAdd(Today(); -gParamProjets.ClotureRecenteMois; TimeUnit.Months)`. Le compte des clôturés sans date est `CountRows(Filter(colClotures; IsBlank(Fin)))`.

**Pour C** : la feuille « Échéances » peut finir par une section « Clôturés depuis peu » qui reprend la même règle, avec le même paramètre envoyé par le flux (`ClotureRecenteMois`) et la même phrase de comptage, sans liste quand il n'y en a aucun. Ses colonnes J et K s'intitulent « Début du projet » et « Fin du projet ».

**En 5 lignes, ce qui a changé en v3**
1. « Début du projet » et « Fin du projet » partout ; aucun montant, aucun « retard ».
2. La fin dépassée est seulement signalée (icône, date en Danger, groupe en tête), sans correction proposée.
3. Nouvelle case « Clôturés depuis peu » (0 sur 53) et section en fin de liste : Fin du projet dans les 12 derniers mois, réglable (`Projets.ClotureRecenteMois`).
4. Les 52 clôturés sans date sont comptés, jamais listés ; 000011 n'apparaît qu'avec un réglage de 24 mois ; plus tard, la date viendra du journal (« Changement de phase » vers Clôturé).
5. Pas de dates de phase : la phase reste celle d'aujourd'hui, en colonne.
