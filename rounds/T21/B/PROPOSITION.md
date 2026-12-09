# T21, table B, tour 1 — Planning, Atlas, File de travail (construction dans MIHA)

10 décembre 2026, nuit. Livré dans `rounds/T21/B/` : `t21_b.py` (module), `essai_b.py` (essai, finit par « Résultat : OK »),
ce document, 16 maquettes PNG `t21b_*.png` rendues depuis le YAML généré, toutes regardées. `bouchon_a.py` sert seulement à l'essai
(jamais livré à l'arbitre). Rien n'est collé dans Studio, rien n'est écrit dans SharePoint, rien n'est publié.

- `python3 -B rounds/T21/B/essai_b.py` : régénère v9 en mémoire (identique, 16 écrans, App.Formulas en et fr), applique la couche A
  (bouchon) puis B, contrôle, simule ; **Résultat : OK** (75 vérifications de simulation).
- `--avec-a` : même essai avec le vrai `rounds/T21/A/t21_a.py` (versions de 23 h 49 et de 00 h 02) : **Résultat : OK**, les 75 vérifications passent.
- `--rendu` : redessine les 16 PNG (0 texte qui déborde, estimation `LargeurTexte`).

## 1. Profils appliqués

| Profil | Ce qu'il a changé, concrètement |
|---|---|
| Agent `code-reviewer` | Relecture de mon propre code avec la grille et la règle « seulement ce dont je suis sûr à plus de 80 % » ; constats au §9 (aucun CRITICAL ni HIGH, 4 MEDIUM, 2 LOW). L'essai contrôle ce qui se vérifie : noms uniques (2 060 contrôles), préfixes, fonctions connues, branches `IfError` de même type, formules en bloc `|-`, navigation, aucune écriture. |
| Agent `silent-failure-hunter` | Aucun repli muet : lecture impossible, liste jamais lue, périmètre vide, case du bandeau devenue vide après un changement de filtre, réglage illisible, hôpital inconnu, filtre « point d'attention » venu du pilotage : chaque cas a son texte à l'écran (§5). Aucun nombre n'est affiché quand la liste n'est pas lue (vérifié : aucun « n projets » à l'écran en erreur). Un réglage illisible n'est jamais remplacé par une valeur supposée sans le dire. |
| Skill `production-scheduling` | Ce qui est échu passe en premier (groupe « Fin du projet dépassée » en tête, tri EDD : Fin, puis Début, puis n°). Un planning qui s'écarte du réel cesse d'être lu : une fin dépassée est un fait à vérifier, pas un retard. Aucune donnée de capacité dans la liste : pas de charge par trimestre. Horizon roulant (réglage « les N derniers mois »). |
| Dataviz `choosing-a-form.md` | Lecture en 10 secondes par une rangée de cases (stat tiles) ; le « quand » par des barres d'intervalle ; la phase, ordinale, par 4 crans d'une teinte suivis du mot ; la couverture de l'atlas en « meter list » (une jauge par montant, chacune sur son total) ; la carte : surface = nombre, nombre écrit dans la bulle. |
| Dataviz `anti-patterns.md` | Une série, une couleur (barres `Barre`, bulles `Accent`) ; le statut (Danger) seulement pour la fin dépassée, toujours avec icône et mot ; quadrillage en traits pleins d'un ton ; aucune info-bulle seule porteuse d'une valeur (la liste de droite est la table de la carte, la colonne Fin écrit la date) ; une seule rangée de filtres au-dessus de tout ce qu'elle filtre ; pointillé réservé à un sens (« aucun montant renseigné »), avec la pâleur en second codage. |
| Dataviz `color-formula.md` | Validateur passé sur la paire Est / Ouest de la carte de T17 C : **échec** du plancher en vision normale (écart 11,8 en sombre, 10,5 en clair, plancher 15) et du plancher de chroma. Décision : une seule teinte de bulle, les bassins **écrits** sur la carte et filtrables (§6.2). Contrastes des marques (WCAG, surface du panneau) : barre 3,75:1 / 3,31:1 ; butée de fin 13,1:1 / 15,1:1 ; Danger 6,26:1 / 6,54:1 ; aujourd'hui (Chaud) 6,63:1 / 4,42:1 ; cran allumé 8,38:1 / 5,20:1 ; cran éteint 1,91:1 / 1,98:1 (voulu bas : le mot porte la phase) ; bulle 6,15:1 / 5,20:1. |
| Expert gestion financière | Vide ≠ 0 € (`ProjMontant` : « non renseigné » en italique, jamais 0 €) ; couverture n/N à côté de tout ce qui résume (jauges de l'atlas, pied de la file) ; **aucune somme** dans les écrans de B, donc aucun total mélangé (les sommes sont au pilotage, un lien y mène) ; **aucun montant dans le planning** (vérifié : ni champ de montant, ni `ProjMontant`, ni « € » dans l'écran) ; « Écarts » = population de R2 (deux montants, budget > 0), distincte du point d'attention B ; « Dépassements » = règle A de A, seuil lu et rappelé ; « À vérifier » = règle C, motif écrit sur la ligne. |
| Expert top management | Lecture en 10 secondes : le bandeau du planning (« Fin dépassée 3 » en tête, en Danger avec icône), les bulles chiffrées, les comptes des onglets de la file. Mots sans jargon : « Fin dépassée · date à vérifier, ce n'est pas forcément un retard », « Sans dates », « Clôturés depuis peu » ; le mot « Lot » n'apparaît nulle part (vérifié). Confiance : « Lue le 09/12/2026 à 23:30 » et « Relire » en haut à droite de chaque vue, couverture n/N, sans dates comptés jamais dessinés. Parcours : groupe → hôpital (bulle ou liste) → projet (ligne) → retour (A, `locRetour`) sans perdre les filtres (`gProj`). |

## 2. Contrat avec A (tour 1 : écrit contre le contrat, essayé avec le bouchon puis avec le vrai A)

- **Lus** : `colProj` (13 champs : Num, FM, Intitule, Phase, Site, Bassin, Budget, Estim, Engage, Facture, Debut, Fin, SuiviAu),
  `gProj.Site/Bassin/Phase/Regle`, `gProjLu`, `gProjEtat`, `colParam` (Cle, Valeur ; forme du lot 1) ; fonctions `ProjetsCharger(relire)`,
  `ProjPhaseRang`, `ProjCrans`, `ProjEnCours`, `ProjRegle`, `ProjMontant`, `ProjCouv`. Vérifié par l'essai (§5 de l'essai).
- **Écrits** : seulement `gProj` (filtres Site, Bassin, Phase, Regle retirée ; `Vue` posée à l'ouverture de chaque vue, comme A le fait)
  par `Set(gProj, Patch(gProj, {…}))`, et `gProj` entier s'il est encore vide (même forme que A : `{Site, Bassin, Phase, Regle, Vue}`).
  **Aucune écriture SharePoint, aucune collection** (l'essai refuse tout Patch / Collect / Remove sur une source dans les écrans de B).
- **Ajoutés** : 26 noms préfixés Pla, Atl, Fil dans App.Formulas ; contrôles `pla_`, `atl_`, `fil_` ; variables de contexte `locPlaEch`,
  `locPlaVue`, `locPlaGrp`, `locPlaPerim`, `locFilOnglet`, `locFilPerim`. Aucun écran existant retouché.
- **Ouvrir un projet** : `Navigate(Scr_Projets, ScreenTransition.None, {locProjet: ThisItem.Num, locOnglet: …, locRetour: "planning"|"atlas"|"file"})`.
  Onglet : `"dates"` depuis le planning et depuis la file « Sans dates » ; `"journal"` depuis l'atlas et les autres files.
- **Pilotage** (barre des vues, fil d'Ariane, rail) : `Navigate(Scr_Projets, …, {locProjet: "", locOnglet: "", locRetour: ""})` : le
  pilotage, jamais un projet resté ouvert (A vide aussi `locProjet` en quittant Scr_Projets : les deux se complètent).

**Écarts relevés avec le vrai A (23 h 49 et 00 h 02), à unifier au tour 2** — aucun ne casse l'essai :
1. A a sa propre `barre_vues(P, active)` (pose `gProj.Vue`, 4 vues toujours visibles, libellés en Encre). La mienne : même géométrie,
   « File de travail » seulement pour qui peut écrire (décision T18), pilotage ouvert sans projet. Proposé : garder la fonction de A,
   avec ces deux points ; B l'importe au tour 2.
2. A a `ProjSites` (Code, Nom, Ville, Bassin) ; j'ai `AtlSites` (mêmes libellés + positions de la carte). Proposé : `AtlSites` ne garde
   que Site, x, y, g, Carte ; les noms viennent de `ProjSiteNom`.
3. A a `ProjFinDepassee(p)`, `ProjFmProvisoire(fm)`, `ProjDate(d)`, `ProjSeuil(cle)`, `gProjDroit` : hors contrat au tour 1, donc non
   utilisés ; B peut les reprendre au tour 2 (une seule définition de chaque règle).
4. `ProjCouv` de A accorde « renseigné / renseignés » : l'atlas l'affiche tel quel.
5. `ProjetsCharger` de A pose déjà `gCharge` : mon encadrement `Set(gCharge, …)` est redondant, sans effet visible.

## 3. Choix

1. **Trois écrans séparés** (`Scr_ProjPlanning`, `Scr_ProjAtlas`, `Scr_ProjFile`), même haut d'écran que le pilotage de A : titre, barre
   des vues (732, 68), « Lue le … · Relire », Paramètres (1314, 68), onglets de phase (y 118), filtre d'hôpital, puce de règle.
2. **Planning v3 de T18 B**, en galerie : une ligne par projet daté avec un petit SVG (barre neutre, butée, fin dépassée, début sans fin,
   bande du trimestre), en-têtes de groupe dans la même galerie (table aplatie par `Ungroup`), axe et quadrillage dessinés une fois,
   trait « aujourd'hui » continu (un rectangle au-dessus de la galerie). Regroupement Échéance (défaut) ou Hôpital, jamais par phase.
3. **Atlas de T17 C** : fond constant (formule nommée, 26 Ko encodés une fois par thème) + couche vivante `AtlCarteSvg` (7,3 Ko) +
   une surface de clic par bulle (carré du cercle + 3 px). Clic = `gProj.Site`, second clic = retrait. Liste des projets filtrés et
   couverture n/N à droite. Aucune somme : lien « Montants consolidés : Pilotage ».
4. **File de travail de T17 (ARBITRAGE §6)** : 8 onglets aux comptes calculés, liste à 4 montants (`ProjMontant`), note par ligne
   (écart, dépassement, motif de vérification), pied de couverture de la file.

## 4. Géométrie (1366 × 768) et textes exacts

### Commun aux trois écrans
| Zone | x, y, w, h | Contenu |
|---|---|---|
| En-tête, rail | 0,0,1366,56 ; 0,56,56,712 | `T20.entete_module` (fil « Projets ⊢⊣ Planning / Atlas / File de travail ») ; `T20.rail_module` (Projets actif). « Projets » du fil et du rail : pilotage sans projet ouvert. |
| Titre, sous-titre | 72,62,640,36 ; 72,98,650,20 | 21 pt semi-gras (titre de niveau 1) ; 10 pt Encre2 |
| Barre des vues | 732,68,330,36 (218 sans droit) | « Pilotage » 78 · « Atlas » 58 · « Planning » 82 · « File de travail » 112 ; vue active : fond Actif, trait AccentTexte 2 px, semi-gras |
| Lecture | 1064,68,178,36 ; 1246,68,64,36 | « Lue le 09/12/2026 à 23:30 » (ou « Lecture impossible », « Lecture en cours… », « Liste non lue ») ; lien « Relire » |
| Paramètres | 1314,68,36,36 | icône réglages, « Paramètres du module Projets » |
| Onglets de phase | 72..784, 118, h 30 | « Phase » puis Toutes 119 · Faisabilité 26 · Programmation 18 · Projet 26 · Exécution 49 (largeur ajustée au libellé ; nombres sur le périmètre choisi) |
| Hôpital (planning, file) | 788 (trait) ; 798,118,58,30 ; 858,118,236,30 | « Hôpital » ; bouton « Tous les hôpitaux › » ; liste dessinée 858,150,262,12 × 30 : Tous les hôpitaux, Bassin Est, Bassin Ouest, puis les 9 hôpitaux en retrait, chacun avec son nombre ; voile de fermeture (étiquette, pas un rectangle) |
| Puce de règle | 1106,120,230,26 (atlas 1130, 220) | « Point d'attention A (filtre du pilotage) » et une croix qui retire le filtre (si `gProj.Regle` est posé) |
| Message | statut(P, 32, 128) | `gMsg` comme ailleurs |

### Scr_ProjPlanning
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Sous-titre | 72,98 | « 37 projets datés sur 119 en cours, dont 32 avec une Fin du projet ; 82 sans dates. » ; filtré : « Kennedy : 17 projets datés sur 25 en cours, dont 15 avec une Fin du projet ; 8 sans dates. » ; « Tubize : aucun projet daté sur 7 en cours. » |
| Bandeau | 72,156,1278,56 | une case par groupe non vide, largeur min(210, 1276/n) : « Fin dépassée » (icône, Danger) 3 · « Fin d'ici au 31/12 » 7 · « Fin en T1 2027 » 12 · T2 8 · T3 1 · T4 1 · « Fin non renseignée » 5 · « Sans dates » 82 « sans barre » · « Clôturés depuis peu » 0 « sur 53 » (absent avec un filtre de phase ou de règle ; « réglage illisible » / « n.c. » si le réglage l'est). Clic = filtre, second clic = retrait ; « Sans dates » ouvre la vue dédiée |
| Panneau | 72,222,1278,534 | Surface, bord Trait |
| Outils | 88,228 ; 186,230,88,24 ; 278,230,76,24 ; 368,228,372,28 | « Regrouper par » Échéance / Hôpital ; « Horizon : calé sur les dates affichées » / « Horizon : les 18 derniers mois (Paramètres) » / « Horizon : réglage illisible dans les Paramètres, calé sur les dates » |
| Colonnes | y 258 | « N° » 88 · « Intitulé » 143 · « Hôpital » 391 (masquée si un hôpital est choisi ou en regroupement par hôpital) · « Phase actuelle » 499 · « Fin du projet » 650 |
| Axe | 751,226,574,56 | bande « Aujourd'hui 09/12/2026 » (0-20), années (22-38), trimestres T1…T4 (40-56, si 18 px par trimestre au moins) |
| Lignes | 72,284,1278,400 ; ligne 36 | en-tête de groupe : « Fin du projet dépassée, projet toujours en cours » (Danger, icône) + « 3 projets · date à vérifier, ce n'est pas forcément un retard » ; « Fin d'ici au 31/12/2026 » ; « Fin en T1 2027 » ; « Début du projet renseigné, fin non renseignée » ; « Clôturés depuis peu » + « Fin du projet dans les 12 derniers mois (réglage des Paramètres) » ; par hôpital : « Kennedy » + « 17 projets datés ». Ligne : n° (16, 55), intitulé sur 2 lignes (71, 238 ou 338), hôpital (319, 104), 4 crans 7 × 8 au pas de 10 (427), phase (468, 104), alerte et date de fin en Danger si dépassée (578/596, 96), SVG (679, 574 × 36). Clic ou Entrée : vue projet, onglet « Dates et suivi » |
| Aujourd'hui | x calculé, 245 → 684, 2 px | Chaud, continu à travers les en-têtes de groupe |
| Pied | 88,686,1090,34 ; 1186,688,148,28 | « Sans dates : 82 projets sans Début du projet, comptés, jamais dessinés · Jolimont 21, Lobbes 11, Nivelles 10, Tubize 7, Kennedy 8, Constantinople 9, Warquignies 14, Labo de Nimy 1, Groupe HELORA 1 » (+ « hôpital non renseigné ou inconnu n » si besoin) ; « Afficher la liste » |
| Légende | y 724 | « Début → Fin du projet » · « Fin dépassée : trait jusqu'à aujourd'hui » · « Début sans fin du projet » · « Aujourd'hui » ; à droite « Phase : celle d'aujourd'hui, la liste n'a aucune date de phase. » |
| Vue « Sans dates » | 88,228 ; 88,252 ; 1180,228,154,28 ; colonnes y 276 ; 72,302,1278,448 | « 82 projets en cours sans Début du projet : aucune barre n'est possible. » ; « 33 avec un suivi budgétaire, 49 sans aucun suivi. Tri : hôpital, puis phase la plus avancée, puis n°. » ; « Revenir au planning » ; N°, Intitulé, Hôpital, Phase actuelle, Suivi budgétaire (« au 08/12/2026 » / « aucun suivi »), N° FM (« … · provisoire ») |

### Scr_ProjAtlas
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Sous-titre | 72,98 | « 119 projets en cours dans 9 hôpitaux · une bulle par hôpital : cliquez-la pour voir ses projets » |
| Bassin | 788 ; 798,118 ; 848… | « Bassin » Tous 119 · Est 58 · Ouest 60 (choisir un bassin retire l'hôpital) |
| Carte | 72,160,720,430 | fond + couche vivante ; bulle = nombre de projets en cours (phase, bassin, règle), nombre écrit dedans, code à côté ; sélection : contour Chaud 3 px, autres à 50 % ; pointillé et pâle si aucun des 4 montants n'est renseigné ; « BASSIN OUEST » (168, 400) et « BASSIN EST » (586, 262) écrits sur la carte, pâlis hors du bassin choisi |
| Légende | y 596 | pastille « surface de la bulle = nombre de projets en cours » (72) ; pastille pointillée « pointillé : aucun montant renseigné » (470) |
| Aide | 98,628,440,44 ; 548,628,244,28 ; 98,676,160,28 | « Cliquez une bulle : les projets de l'hôpital s'affichent à droite. Un second clic retire le filtre. » / « Sélection : Kennedy · 25 projets en cours. Cliquez la bulle de nouveau pour retirer le filtre. » ; « Groupe HELORA, hors carte : 1 » (filtre HEL) ; « Retirer le filtre » |
| Panneau droit | 808,156,542,596 | « Tous les hôpitaux » / « Kennedy · KEN » ; « Mons · bassin Ouest · 25 projets en cours » ; « Ce que la liste renseigne sur ces 25 projets » + lien « Montants consolidés : Pilotage » ; 6 jauges (2 colonnes à 824 et 1086, y 250/280/310, 248 × 3 px) : Budget TVAC, Estimation revue, Engagé, Facturé, Début du projet, Suivi budgétaire, texte `ProjCouv(n, N)` ; « Projets » + « tri : hôpital, puis phase la plus avancée, puis n° » ; galerie 808,382,542,336, ligne 42 : n° et code, intitulé, crans et phase, Budget TVAC (`ProjMontant`) ; pied « 25 projets · clic sur une ligne : vue du projet, onglet Journal » |

### Scr_ProjFile
| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| Sous-titre | 72,98 | « Ce qui manque ou demande une vérification, projet par projet · 119 projets en cours » |
| Onglets | 72,156,1278,40 | Budget à encoder 62 · Jamais suivi 49 · Écarts 12 · Dépassements 3 · À vérifier 2 · Sans dates 82 · FM provisoire 46 · Tous 119 (largeur ajustée) |
| Définition | 88,198,1262,24 | texte de l'onglet (table `FilOnglets`), par ex. « Point d'attention A : engagé supérieur au budget, au-delà du seuil des Paramètres. Tri : plus grand dépassement d'abord. Seuil actuel : 0 %. » |
| Liste | 72,226,1278,494 ; colonnes y 230 ; galerie 72,256,1278,460, ligne 46 | N° et N° FM (« FM provisoire », « FM vide ») ; Intitulé (2 lignes) ; Hôpital, crans et phase ; Budget TVAC, Estimation revue, Engagé, Facturé (`ProjMontant`, « non renseigné » en italique) ; Suivi budgétaire (« au 08/12/2026 » / « aucun suivi ») ; note en ligne 2 : « écart +2 925 300 € (+19502 % du budget) », « engagé − budget : +90 502 € (+3,9 %) », « budget à 0 € avec une estimation », « facturé supérieur à l'engagé » |
| Pied | 88,724,900,26 ; 990,724,344,26 | « 62 projets dans la file · renseignés : Budget TVAC 0/62 · Estimation revue 11/62 · Engagé 0/62 · Facturé 0/62 » ; « Clic sur une ligne : vue du projet » (+ « , onglet Dates et suivi » pour Sans dates) |

## 5. États

| État | Planning | Atlas | File |
|---|---|---|---|
| Lecture en cours (`gProjEtat = "lecture"`) | voile de T13 C ; panneau « Lecture de la liste des projets… » ; aucun nombre | idem, sur la carte | idem |
| Erreur de lecture (`"erreur"`) | « Lecture impossible » (Danger) ; « La Liste des projets n'a pas pu être lue (réseau, droits ou liste indisponible). Aucun projet n'est affiché et aucun nombre n'est supposé à leur place. » ; « Réessayer » (`ProjetsCharger(true)`) ; onglets, bandeau, liste masqués (`t21b_8`) | idem | idem |
| Jamais lue (`""`) | « Liste des projets non lue » ; « Lire la liste » | idem | idem |
| Vide | « Aucun projet daté pour Tubize » + « Les 7 projets en cours de ce périmètre n'ont pas de Début du projet… » + « Afficher les 7 projets sans dates » (`t21b_7`) ; case qui ne correspond plus à rien : « Aucun projet dans cette case » + « Retirer le filtre de la case » ; clôturés : explication chiffrée (`t21b_6`) | « Aucun projet en cours dans ce filtre. » | « Aucun projet dans la file « Dépassements » pour Labo de Nimy. » |
| Réglage illisible | clôturés : « n.c. · réglage illisible », non listés, texte qui dit quoi corriger ; horizon : calé sur les dates, et dit | — | seuil affiché tel que lu (« vide », « illisible : … ») |
| Lecture seule | « File de travail » absente de la barre (pas grisée) pour qui ne peut pas écrire dans « Liste des projets » (`t21b_16`) ; les trois écrans n'écrivent rien | idem | idem (l'écran n'écrit rien) |
| Erreur d'écriture, conflit | sans objet : B n'écrit rien (les écritures sont à A, dans Scr_Projets) | | |

## 6. Calculs (formule, résultat sur `rounds/T17/data/`, vérifiés par l'essai)

### 6.1 Totaux de référence retrouvés
Sur `colProj` chargée par la couche A : écart Σ(estimation − budget) sur les projets à deux montants et budget > 0 = **+5 744 718 € sur 12** ;
engagement 57,5 % sur 41 ; facturation 15,5 % sur 45 ; points d'attention A 3, B 10, C 2, D 13 (essai, avec le bouchon et avec le vrai A).
Aucun de ces nombres n'est écrit dans `t21_b.py` ni dans les formules générées (l'essai les cherche) : ils n'existent que dans l'essai.

### 6.2 Planning (aucun montant)
- Échéance : `PlaEchCle(debut, fin, auj)` = 999999 sans Début ; 99998 sans Fin ; 1 si Fin < aujourd'hui (projet en cours) ;
  sinon 10 + trimestre de Fin − trimestre d'aujourd'hui. Clôturés récents : 99999. Libellés `PlaEchLib`, `PlaEchCourt`.
  Résultat : 3 / 7 / 12 / 8 / 1 / 1 / 5, 82 sans dates, 37 datés dont 32 avec Fin. Fins dépassées : 000210 (30/10/2026), 000231 et
  000103 (01/11/2026). Début sans fin : 000198, 000204, 000235, 000096, 000234.
- Tri EDD : groupe, Fin, Début, n°. Regroupement Hôpital : ordre fixe Est puis Ouest puis groupe (Jolimont… Groupe HELORA).
- Horizon : `PlaD0` = trimestre du premier Début (ou d'aujourd'hui s'il est plus tôt) ; avec N > 0, le trimestre d'il y a N mois s'il est
  plus tard ; `PlaD1` = fin du trimestre de max(dernière Fin, dernier Début, aujourd'hui). Tout : 01/07/2024 → 31/12/2027 ; Kennedy :
  01/10/2024 → 30/09/2027 ; 18 mois : 01/04/2025, 3 barres coupées avec chevron (000074, 000103, 000231) ; case T1 2027 : axe recalé.
- Clôturés depuis peu : Phase « Clôturé », Fin ≥ aujourd'hui − N mois (`Projets.ClotureRecenteMois`, 12) : 0 sur 53 ; 24 mois : 000011.
  Montrés seulement sans filtre de phase ni de règle (une phase « Exécution » choisie ne montre pas de clôturés).
- Sans dates : 33 avec un suivi, 49 sans ; par hôpital 21, 11, 10, 7, 8, 9, 14, 1, 1.

### 6.3 Atlas
- Bulle : `CountRows(Filter(colProj, en cours, phase, bassin, règle, Site = c))` : CHJ 25, CHL 13, CHN 13, CHT 7, KEN 25, CON 14,
  CHW 20, LNI 1 ; HEL 1 hors carte. Rayon `AtlRayon(n) = Round(9 + 2,2 × √n)` (T17 C). Pointillé : aucun projet avec au moins un montant.
- Couverture (tous) : Budget 57/119, Estimation 24/119, Engagé 41/119, Facturé 45/119, Début 37/119, Suivi 70/119 ; Kennedy 19/25,
  5/25, 15/25, 16/25, 17/25, 20/25 ; CHJ en exécution : 11 projets ; Faisabilité : CHN, CHJ, CHL en pointillé.

### 6.4 File de travail (comptes calculés, conditions dans `FIL` de `t21_b.py`)
| Onglet | Condition | Résultat |
|---|---|---|
| Budget à encoder | Budget vide (0 € n'est pas vide) | 62 |
| Jamais suivi | « Suivi budgétaire au » vide | 49 |
| Écarts | Estimation et Budget renseignés, Budget > 0 (R2) ; tri : écart décroissant | 12 (000180 d'abord, +2 925 300 €) |
| Dépassements | `ProjRegle("A", p)` (seuil `Projets.SeuilEngage` lu par A) ; tri : engagé − budget décroissant | 3 : 000199, 000068, 000234 |
| À vérifier | `ProjRegle("C", p)` | 2 : 000209 (budget à 0 € avec une estimation), 000249 (facturé > engagé) |
| Sans dates | Début vide | 82 |
| FM provisoire | N° FM vide ou commençant par « XX » | 46 |
| Tous | en cours du périmètre | 119 |

## 7. Décisions prises sans Anand (option la plus prudente, à confirmer)
1. **Barre des vues** dessinée par B à l'identique de A (même place, même dessin) ; à fusionner au tour 2 sur la fonction de A.
2. **« File de travail » visible seulement** pour qui peut écrire dans « Liste des projets » (T18 : absente pour la direction, pas
   grisée). Si `DataSourceInfo` échoue, elle est masquée (dans le doute, lecture seule) ; l'écran lui-même n'écrit rien.
3. **Pas de bouton d'export sur les écrans de B** : le contrat ne prévoit pas d'ouvrir le panneau d'export de A depuis une autre vue, et le
   flux n'existe pas. Proposé au tour 2 : `Navigate(Scr_Projets, …, {locExport: true})`.
4. **Bassins écrits, pas colorés** sur la carte (la paire de couleurs de T17 échoue au validateur) ; une seule teinte de bulle.
5. **Bulle = nombre de projets**, jamais un montant (une somme partielle en surface tromperait : la couverture change d'un hôpital à l'autre).
6. **Clic sur une commune retiré** : `gProj` n'a pas de champ Ville dans le contrat ; Mons se lit par ses deux bulles.
7. **Clôturés depuis peu** : Fin dans les N derniers mois, seulement sans filtre de phase ni de règle ; réglage illisible = aucun listé, dit.
8. **Horizon illisible** : planning calé sur les dates (le repli montre plus, jamais moins) et la ligne « Horizon : réglage illisible… » le dit.
9. **Filtre « point d'attention » du pilotage** (`gProj.Regle`) respecté dans les trois vues, affiché en puce et retirable.
10. **Libellés d'hôpitaux** : table fixe `AtlSites` (noms du pilotage T18 A, positions T17 C) en attendant `ProjSites` de A.
11. **`gProj` initialisé par B** s'il est vide (même forme), `gProj.Vue` posé à l'ouverture de chaque vue (comme A).
12. **Atlas sans somme** ; une seule colonne de montant par ligne (Budget TVAC), les montants consolidés restent au pilotage.
13. **« Écarts » = écart calculable** (12), distinct du point d'attention B (10, au pilotage) : la définition est écrite sous l'onglet.
14. **Projets dont l'hôpital est inconnu** : comptés partout, signalés dans le pied du planning (« hôpital non renseigné ou inconnu n »).

## 8. Risques
- **Fonctions à effets** : `ProjetsCharger(relire): Void = {…}` (A) exige les fonctions définies par l'utilisateur avec comportement dans
  Studio. B l'appelle à 2 endroits par écran (ouverture si la liste n'est pas prête, « Relire »).
- **Syntaxe ancienne des colonnes** : `Ungroup(…, "T")`, `SortByColumns(…, "G", …)`, `Distinct(…).Value` : même style que T20 (accepté
  par Studio le 9/12) ; si Studio l'exige, passer aux identifiants (`Ungroup(…, T)`). `Patch(r, {D0, D1, Auj})` ajoute des champs à un
  enregistrement (fusion d'enregistrements) ; repli possible : `AddColumns`.
- **Délégation** : aucune ; tout se calcule sur `colProj` en mémoire (267 lignes « Projet », sous la limite de 500 ; A signale la limite).
- **Performance** : galerie du planning ≤ 45 lignes ; SVG d'une ligne 505 à 659 caractères encodés ; axe 4,4 Ko ; quadrillage 1,7 Ko ;
  carte vivante 7,3 Ko ; fond 26 Ko (une fois par thème). Atlas : chaque surface de bulle recompte ses projets dans 7 propriétés
  (8 bulles × 7 filtres de 267 lignes à chaque changement de filtre) ; acceptable, à réduire au tour 2 (surfaces fixes de 48 px comme T17 C).
- **Taille du YAML** : planning 123 Ko (208 contrôles), atlas 128 Ko (194), file 109 Ko (187) ; comparable à Scr_Local (126 Ko).
- **Données d'essai** : les 52 clôturés sans date ne sont connus que par leur nombre (relevé du 9/12) ; le bouchon les met sans hôpital.
  Avec un filtre d'hôpital, la case « Clôturés depuis peu » des maquettes affiche « aucun clôturé » : MIHA comptera les vrais.
- **Polices** : les maquettes sont rendues en Inter (Segoe UI absente ici, un peu plus étroite) ; les textes du SVG demandent Segoe UI.
- **Fin avant Début** (aucun cas aujourd'hui) : barre d'1 px, date écrite ; marquage « à vérifier » proposé au tour 2.
- **Surfaces de clic** : le trait « aujourd'hui » prend 2 px de clic sur la galerie ; KEN et CON se recouvrent d'1 px (LNI et CON au-dessus).

## 9. Relecture de mon code (code-reviewer, silent-failure-hunter)
| Gravité | Constat | Suite |
|---|---|---|
| MEDIUM | `t21_b.py` `_bulles` : le compte d'une bulle est recalculé dans X, Y, W, H, AccessibleLabel, Tooltip et Visible | tour 2 : surfaces fixes ou un compte unique |
| MEDIUM | Barre des vues en double avec A | tour 2 : fonction unique |
| MEDIUM | `AtlSites` duplique les noms de `ProjSites` (A) | tour 2 : noms par `ProjSiteNom` |
| MEDIUM | Syntaxe de colonnes en texte (`Ungroup`, `SortByColumns`) dépendante des réglages de Studio | vérifier au collage |
| LOW | Libellé de la puce « Point d'attention A » sans le titre de la règle (hors contrat au tour 1) | `ProjRegleTitre` de A au tour 2 |
| LOW | `LargeurTexte × 1,1` dans les onglets : marge de police réelle, un peu d'air en Segoe UI | accepté |
Aucun CRITICAL, aucun HIGH : verdict APPROVE avec réserves. Défaillances silencieuses cherchées : lecture (3 états), périmètre vide,
case vide après changement de filtre, réglages illisibles, hôpital inconnu, `DataSourceInfo` en erreur (lecture seule), clôturés sans date,
règle filtrée ailleurs : chacune est visible à l'écran.

## 10. Ce que l'arbitre doit faire dans Studio
1. Sources : rien de nouveau pour B (« Liste des projets » et « MIHA - Paramètres » sont déjà dans l'appli ; les listes de A sont à ajouter
   pour A). Activer les fonctions définies par l'utilisateur avec comportement si ce n'est pas fait (pour `ProjetsCharger` de A).
2. App.Formulas : coller le texte FR complet (T20, puis section A, puis section « T21 B »), une seule fois.
3. Écrans : coller `Scr_ProjPlanning`, `Scr_ProjAtlas`, `Scr_ProjFile` (nouveaux) **avant** le `Scr_Projets` de A, qui navigue vers eux.
4. Contrôler : aucune erreur de formule sur `pla_galLignes.Items` (Ungroup), `pla_imgLigne.Image`, `atl_imgCarte.Image` ; un clic sur une
   ligne ouvre la vue projet sur le bon onglet, « ‹ Planning » ramène au planning avec les mêmes filtres ; Ctrl+S, pas de publication.

## 11. Maquettes (rendues depuis le YAML, données de `rounds/T17/data/`, regardées)
| Fichier | État |
|---|---|
| `t21b_1_planning_sombre.png` / `t21b_2_planning_clair.png` | vue par défaut, regroupée par échéance |
| `t21b_3_planning_kennedy_par_hopital_sombre.png` | Kennedy choisi, regroupement par hôpital, axe recalé |
| `t21b_4_planning_sans_dates_sombre.png` | case « Sans dates » : les 82 projets, suivi et N° FM |
| `t21b_5_planning_clotures_24mois_horizon18_clair.png` | réglages 24 mois et 18 mois, bas de liste : 000011 dans « Clôturés depuis peu », début sans fin |
| `t21b_6_planning_clotures_aucun_sombre.png` | case « Clôturés depuis peu » à 0 : explication chiffrée |
| `t21b_7_planning_tubize_vide_clair.png` | état vide (Tubize) |
| `t21b_8_planning_erreur_lecture_sombre.png` | lecture impossible : aucun nombre |
| `t21b_9_planning_liste_hopitaux_sombre.png` | liste des hôpitaux ouverte |
| `t21b_16_planning_lecture_seule_sombre.png` | sans droit d'écriture (pas de « File de travail »), case T1 2027 choisie |
| `t21b_10_atlas_sombre.png`, `t21b_11_atlas_kennedy_clair.png`, `t21b_12_atlas_faisabilite_sombre.png` | atlas : tout le groupe ; Kennedy sélectionné ; Faisabilité (bulles en pointillé) |
| `t21b_13_file_budget_sombre.png`, `t21b_14_file_ecarts_clair.png`, `t21b_15_file_a_verifier_sombre.png` | file : Budget à encoder, Écarts, À vérifier |

## Résumé (10 lignes)
1. Livré : `t21_b.py` (Scr_ProjPlanning, Scr_ProjAtlas, Scr_ProjFile ; 26 noms Pla/Atl/Fil), `essai_b.py`, 16 PNG regardés, ce document.
2. Essai : Résultat OK avec le bouchon et avec le vrai `t21_a.py` (23 h 49, puis 00 h 02) ; v9 régénéré identique ; 75 vérifications simulées.
3. Totaux de référence retrouvés par le calcul (écart +5 744 718 € sur 12, 57,5 % sur 41, 15,5 % sur 45, A 3, B 10, C 2, D 13) ; rien en dur.
4. Planning v3 : échéances 3/7/12/8/1/1/5, 82 sans dates, fin dépassée signalée sans « retard », aucun montant, horizon et clôturés réglés.
5. Atlas : une bulle par hôpital (nombre), clic = `gProj.Site`, couverture n/N en jauges, aucune somme ; bassins écrits, pas colorés.
6. File : 62 · 49 · 12 · 3 · 2 · 82 · 46 · 119 calculés, 4 montants « non renseigné » si vides, note par ligne, couverture au pied.
7. B n'écrit rien (ni SharePoint ni collection) ; il lit le contrat seulement ; ouverture d'un projet par le `Navigate` du contrat.
8. Décisions sans Anand : File réservée aux encodeurs, pas d'export hors pilotage, commune non cliquable, réglage illisible dit et prudent.
9. À unifier au tour 2 : barre des vues et noms d'hôpitaux avec A (`barre_vues`, `ProjSites`), règles reprises de A (`ProjFinDepassee`…).
10. Risques : fonctions à effets et syntaxe des colonnes au collage, recomptes des bulles, données d'essai des 52 clôturés sans hôpital.
