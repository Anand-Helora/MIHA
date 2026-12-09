# T21 — Avis de la Haute direction, tour 1 (`AVIS_DIRECTION_1.md`)

10 décembre 2026. Lecteur : membre de la Haute direction (directeur général ou directeur de Département) qui ouvre le module
Projets entre deux réunions, avec deux minutes devant lui. Je ne code pas : je relis et je propose.

Lu : `rounds/T21/X/EXPERTS.md`, `rounds/T21/CONSIGNE.md`, `rounds/T18/CONSIGNE.md` (retour d'Anand sur T17 et ses réponses),
`rounds/T17/ARBITRAGE.md`, `rounds/T21/A/PROPOSITION.md` et ses 17 PNG, `rounds/T21/B/PROPOSITION.md` et ses 16 PNG (tous regardés),
la page « L'essentiel » du classeur v2 (`rounds/T18/C/pages/Projets_HELORA_modele_p-02.png`, conservé tel quel par Anand), et, pour
vérifier un point précis, `A/t21_a.py`, `B/t21_b.py` et `rounds/T17/data/projets_actifs.json`.
Rien n'est inventé : chaque nombre cité est lu sur une maquette ou dans `rounds/T17/data/`. Ce que je propose est marqué « proposé ».

---

## 0. Profils appliqués

**Agent `chief-of-staff` (tri en quatre niveaux).** J'ai trié chaque zone d'écran comme un message entrant : « à ignorer » (pour ce
lecteur), « information », « à citer en réunion », « demande une décision ». Une zone « demande une décision » doit se lire en
premier ; une zone « à ignorer » ne doit pas occuper la place d'une autre. Tri du Pilotage (`a1`) :

| Zone de `a1` (position) | Niveau | Constat |
|---|---|---|
| Points d'attention A 3 · B 10 · C 2 · D 13 (578, 538) | demande une décision | **en bas du panneau**, dans le tiers inférieur de l'écran |
| Montants TVAC, couverture, écart, taux (578, 374) | à citer en réunion | bien construits (somme + n/N + rapport) |
| Sous-titre « dernier suivi le 08/12/2026 (70/119 suivis) » (72, 98) | à citer en réunion | à sa place |
| Tableau des hôpitaux (72, 160) | à citer, et décision par hôpital | apprécié d'Anand, à garder |
| Cases de phase 26 · 18 · 26 · 49 (578, 260) | information | **doublon** des onglets de phase (72, 122), qui montrent les mêmes quatre nombres 140 px plus haut |
| Cinq phrases de méthode en gris | à ignorer après la première lecture | elles font la densité dont Anand se plaignait |
| Pied « Journal des modifications : 0 ligne réelle, 2 lignes fictives exclues » | information technique | « fictives » inquiète un lecteur non averti |

**Skill `product-lens`.** Diagnostic : *pour qui* — un directeur qui doit savoir ce qui demande une décision ou une question au suivi
budgétaire ; *douleur* — aujourd'hui il ouvre un fichier de contrôle dense ; *anti-objectif* — encoder, régler des seuils, lire la
méthode ; *mesure* — en 10 secondes, il peut citer le nombre de projets, la date du suivi, un montant avec sa couverture, et ce qui
demande une décision. Parcours (mode 3) : clics comptés au §2. Priorisation (mode 4) : score ICE des cinq premières remarques au §5.
Mode 2 (« ce qu'on construit et qui ne compte pas ») : l'atlas (D20).

---

## 1. Test de lecture en 10 secondes, écran par écran

### Table A

| Maquette | Ce que je retiens en 10 s | Ce qui manque ou gêne |
|---|---|---|
| `a1` Pilotage, groupe | 119 projets en cours ; suivi du 08/12/2026 (70/119) ; budget 38,48 M€ sur 57/119 ; A 3, B 10, C 2, D 13 ; **Tubize 135,2 % en rouge** | Ce qui demande une décision est en bas. Le premier signal vu est le rouge de Tubize, qui repose sur **un seul** projet (D3). Les nombres de phase sont écrits deux fois. On ne voit pas quels hôpitaux portent les points d'attention (D4). |
| `a2`, `a2b` Jolimont | 25 projets, 7,79 M€ sur 13/25, groupes 2 / 6 / 6 / 11 | Les 11 projets en Exécution (où l'argent est engagé) sont **sous la ligne de flottaison** (D6). « vide » répété ; colonne « Règles » = une lettre seule (D21). |
| `a2c` Point B | 10 projets ; budget 3,37 M€ et estimation 9,39 M€, 10/10 | La liste montre **Engagé**, pas l'estimation ni l'écart : la raison du point n'est pas lisible par projet. Le tableau de gauche garde ses chiffres de groupe (Jolimont 25…) : il ne dit pas où sont ces 10 projets (D4). |
| `a2d` Bassin Ouest, Exécution, facturé | 25 projets, facturé 19,4 % sur 21 ; Labo de Nimy grisé à 0 | Tubize 101,1 % « sur 1 » en rouge, même projet que ci-dessus (D3). |
| `a3`, `a3b` Vue 000021 | Exécution ; budget 1 167 650 € ; engagé 51,0 % ; facturé 30,9 % ; estimation vide ; aucun journal | « renseigné » sous chaque montant rempli, paragraphe d'explication, interrupteur « Lignes fictives (1) » : du bruit (D14). |
| `a3c` Vue 000210 depuis le planning | Fin 30/10/2026 dépassée, « date à vérifier » ; budget vide, estimation 600 000 € | L'écran s'appelle « Pilotage par hôpital », le fil dit « Pilotage ⊢ Planning · 000210 », la barre de vues montre « Pilotage » actif, et **deux lignes** sont marquées à gauche (Kennedy et Total HELORA) : on ne sait plus où l'on est (D12). |
| `a3d` Vue 000033, point B, lecture seule | Estimation 850 000 € pour un budget de 168 922 €, écart +681 k€, ligne orange « B · … » qui dit pourquoi | Bonne vue. Deux lignes marquées à gauche (Jolimont et Total HELORA) (D12). |
| `a4` Mise à jour | Un formulaire, « Enregistrer » inactif, quatre manques en rouge | Écran d'encodeur. Valeurs actuelles écrites deux fois ; « Fichier … requis » avant la nature qui le rend requis (D15). |
| `a4b` Dépôt | Dépôt impossible aujourd'hui, rien n'a été déposé | « flux » : mot d'informaticien (D13). |
| `a5` Export | Export pas encore possible | Le bouton dit « Exporter le classeur » ; le panneau parle de « flux » et de « Journal des exports » (D13). |
| `a5b`, `a5c` Export simulé | Classeur prêt ; classeur à vérifier | « À vérifier » ne dit pas si je peux l'utiliser en réunion (D13). |
| `a6`, `a6b` Chargement, erreur | Lecture en cours ; lecture impossible, aucun chiffre | Bon : rien n'est supposé. |
| `a7` Kennedy, clavier | 000209 « 0 € » et C, visible et distinct de « vide » | Bon. Même remarque d'ordre des phases que Jolimont (D6). |

### Table B

| Maquette | Ce que je retiens en 10 s | Ce qui manque ou gêne |
|---|---|---|
| `t21b_1`, `t21b_2` Planning | 3 fins dépassées (000210 Kennedy, 000231 et 000103 Constantinople) ; 7 fins d'ici au 31/12 ; 82 projets sans dates ; 37 projets dessinés sur 119 | Bandeau de 9 cases de même poids (« Fin en T4 2027 1 » pèse autant que « Fin dépassée 3 ») ; « Clôturés depuis peu 0 sur 53 » se lit comme un taux (D17). Le haut d'écran n'a pas d'export (D10). Ce qui dérangeait dans le Gantt de T17 est traité : « Phase : celle d'aujourd'hui, la liste n'a aucune date de phase ». |
| `t21b_3` Kennedy par hôpital | 17 projets datés sur 25, 1 fin dépassée | Bon. Le fil d'Ariane ne dit pas « Kennedy » (D10). |
| `t21b_4` Sans dates | 82 projets sans Début ; 33 suivis, 49 sans aucun suivi | Bon. Tri « phase la plus avancée d'abord » : l'inverse du pilotage (D6). |
| `t21b_5` Réglages 24 / 18 mois | Horizon réglé, 000011 clôturé récent | Pour l'administrateur ; rien à redire pour la direction. |
| `t21b_6` Aucun clôturé récent | Aucun clôturé récent, et pourquoi | Juste, mais trois phrases pour dire « 0 » (D17). |
| `t21b_7` Tubize vide | Aucun projet de Tubize n'est daté | Bon. |
| `t21b_8` Erreur | Lecture impossible, aucun nombre | Bon. |
| `t21b_9` Liste des hôpitaux | Choix de l'hôpital | **Trompeur** : les 9 hôpitaux sont tous en retrait sous « Bassin Ouest » ; Jolimont, Lobbes, Nivelles et Tubize semblent appartenir à l'Ouest (D16). |
| `t21b_16` Lecture seule | « File de travail » absente | Contredit la table A, qui la montre à tous (D9). |
| `t21b_10` Atlas | 8 bulles chiffrées ; couverture : budget 57/119, suivi 70/119, début 37/119 | Les nombres par hôpital sont ceux du tableau du pilotage ; seule la couverture est nouvelle. Aucun élément de décision. Montants en euros complets (« 1 167 650 € ») quand les listes du pilotage écrivent en k€ et M€ (D7, D20). Pas de date du suivi (D11). |
| `t21b_11` Atlas Kennedy | Kennedy : 19/25 budgets, 20/25 suivis | Bulles KEN et CON qui se chevauchent (D20). 000074 : « 572 748 € » ici, « 573 k€ » au pilotage (D7). |
| `t21b_12` Atlas Faisabilité | 26 projets, bulles en pointillé à Nivelles, Jolimont, Lobbes | Bon (le pointillé dit « aucun montant »). |
| `t21b_13` File, Budget à encoder | 62 projets sans budget | **Mur de « non renseigné »** : 4 colonnes vides sur 10 lignes ; Engagé et Facturé sont à 0/62 dans cet onglet (D18). |
| `t21b_14` File, Écarts | 12 écarts, 000180 d'abord (+2 925 300 €) | L'écart est écrit sous Engagé et Facturé, pas sous Budget et Estimation ; « +19502 % » attire l'œil sans rien dire (D19). « Écarts 12 » ici, « B 10 » au pilotage (D8). |
| `t21b_15` File, À vérifier | 000249 (facturé > engagé), 000209 (budget 0 € avec estimation) | Bon. L'onglet s'appelle « À vérifier », le pilotage dit « C · Donnée à vérifier » (D8). |

---

## 2. Parcours (clics comptés sur les maquettes et le contrat de navigation)

| Parcours | Clics | Constat |
|---|---|---|
| Groupe → Jolimont → 000021 → liste → groupe | 1 + 1 + 1 + 1 | Fluide. Exécution sous la ligne de flottaison (D6). |
| Groupe → point B → 000033 → suivant | 1 + 1 + 1 | Fluide (« 9 / 10 », précédent, suivant). La raison du point manque dans la liste (D4). |
| « Où sont les points d'attention, hôpital par hôpital ? » | 4 clics (A à D) et lecture de la colonne Site | Aucune réponse en un écran (D4). |
| Planning → 000210 → retour | 1 + 1 (« ‹ Planning ») | Retour exact ; à l'arrivée, l'écran dit « Pilotage » (D12). |
| Atlas ou File → projet | 1 | Arrivée sur l'onglet Journal, vide pour tous les projets aujourd'hui (0 ligne réelle) (D14). |
| Pilotage → export pour une réunion | 1 → impossible ce lot | Honnête, mais c'est **le seul parcours de la direction qui échoue** ; le bouton promet (D13). |
| Planning, Atlas ou File → export | pas de bouton ; 1 (Pilotage) + 1 | Le haut d'écran diffère d'une vue à l'autre (D10). |

## 3. Ce qui est bon et ne doit pas être perdu au tour 2

Le tableau des hôpitaux (ce qu'Anand aime) ; la couverture n/N à côté de chaque somme ; « non renseigné » et « 0 € » distincts
(000209) ; les crans de phase suivis du mot, partout ; la vue projet dans le panneau, avec précédent / suivant et retour vers l'écran
d'origine ; la fin dépassée dite « date à vérifier, ce n'est pas forcément un retard » ; les 82 projets sans dates comptés, jamais
dessinés ; les états de chargement et d'erreur qui n'affichent aucun nombre ; « Mettre à jour » absent (pas grisé) sans droit ; aucun
« Lot », aucun code de règle (« R2 », « R3 ») vu sur les maquettes ; les comptes de la File cohérents avec le pilotage (Budget à
encoder 62 = 119 − 57 ; Jamais suivi 49 = 119 − 70).

---

## 4. Remarques

### D1 — Panneau Groupe : ce qui demande une décision doit venir en premier
- **Écran et zone** : `Scr_Projets`, panneau Groupe (560, 160, 790, 592) ; `a1`.
- **Ce qui gêne** : l'ordre est phases (y 260) → montants (y 374) → points d'attention (y 538 à 698). Les cases de phase répètent les
  nombres des onglets de phase (y 122).
- **Pourquoi** : le lecteur lit de haut en bas ; ce qui demande une décision arrive en dernier, après une information déjà donnée.
  Anand trouvait T17 « un peu dense » : un doublon est la densité la plus facile à retirer.
- **Proposition** (proposé) : titre (578, 172) ; **points d'attention** juste dessous (en-tête y 220, galerie 578, 244, 754, 160) ;
  montants ensuite (en-tête y 420, galerie 578, 456, 754, 128) ; phases en dernier, sur **une seule ligne** de 32 px (crans + mot +
  nombre, cliquables), à y 600 ; pied à y 706. La consigne demande les phases dans le panneau : elles restent, en ligne compacte. Si
  Anand l'accepte plus tard, la ligne peut disparaître (les onglets portent les mêmes nombres).
- **Priorité** : important. **Table** : A.

### D2 — Panneau Groupe et listes : cinq phrases de méthode et un pied technique
- **Écran et zone** : `a1` : « cliquez sur un hôpital ou un bassin pour voir ses projets », « phase actuelle · cliquez pour filtrer »,
  « somme des seuls montants renseignés ; un vide n'est jamais compté 0 € », « Rapport au budget, si les deux existent et budget >
  0 € », « un compte par règle, jamais additionnés ; un projet peut relever de plusieurs règles » ; pied « Journal des modifications :
  0 ligne réelle, 2 lignes fictives exclues des calculs ».
- **Ce qui gêne** : cinq phrases grises de méthode, chacune à côté d'un titre, plus un pied technique.
- **Pourquoi** : utiles une fois, elles sont lues à chaque ouverture ; elles font la densité. « 2 lignes fictives » fait douter d'un
  écran financier : un directeur peut croire que des données sont fausses.
- **Proposition** (proposé) : garder sous chaque point A à D sa règle et la valeur de son seuil (exigence d'Anand : règle affichée
  comme règle, avec son paramètre). Remplacer les cinq phrases par **une** ligne au pied : « Sommes des seuls montants renseignés
  (n/N) · rapports si budget > 0 € · un projet peut relever de plusieurs points ». Le reste va dans les `AccessibleLabel` et dans
  « Utilisé par » de `Scr_ProjParam`. Pied du journal, calculé : avec 0 ligne réelle, « Aucune modification enregistrée dans MIHA à ce
  jour (2 lignes fictives d'essai, exclues) » ; sinon « n mises à jour enregistrées dans MIHA, la dernière le jj/mm/aaaa ». Le mot
  « fictives » reste : c'est celui du classeur v2 (page 2) et de la colonne « Donnée fictive ».
- **Priorité** : important. **Table** : A.

### D3 — Tableau des hôpitaux : un rouge sur un seul projet, avec un seuil absent des Paramètres
- **Écran et zone** : `Scr_Projets`, colonne comparée du tableau (x 356 à 466) ; `a1` (Tubize 135,2 % « sur 1 ») et `a2d` (Tubize
  101,1 % « sur 1 »).
- **Ce qui gêne** : le rouge (`gPal.Danger`) s'allume dès que le rapport dépasse 100 % (`t21_a.py`, l. 476 et 479 :
  `ThisItem.Mes > 1`). Chez Tubize, il repose sur un seul projet comparable, 000068 (budget 80 000 €, engagé 108 140 €, facturé
  80 886 € ; `rounds/T17/data/projets_actifs.json`), déjà compté au point A.
- **Pourquoi** : c'est le premier signal que l'œil voit sur l'écran ; un directeur lira « Tubize dépasse son budget de 35 % » alors
  qu'il s'agit d'un projet de 80 000 €. De plus, le seuil de 100 % n'est ni lu dans « MIHA - Paramètres » ni rappelé à l'écran : si
  un administrateur règle le seuil A à 5 %, le tableau et le point A ne diront plus la même chose.
- **Proposition** : rapport et jauge en couleur neutre dans le tableau, comme les autres. Un signal par hôpital, s'il en faut un,
  ne vient que des points d'attention (voir D4), avec leur règle et leur seuil.
- **Priorité** : important. **Table** : A.

### D4 — Point d'attention ouvert : la raison n'est pas dans la liste, et le tableau ne dit pas où
- **Écran et zone** : `a2c` ; liste (560, 317, 790, 433), colonne comparée (624 à 720) ; tableau des hôpitaux (72, 160).
- **Ce qui gêne** : pour le point B (estimation au-delà du budget), la seconde colonne est « Engagé », parce qu'elle suit le choix du
  tableau ; ni l'estimation ni l'écart du projet ne sont visibles. Le tableau de gauche garde les chiffres de tout le groupe
  (Jolimont 25…) et marque « Total HELORA ».
- **Pourquoi** : quand un directeur clique sur ce qui demande une décision, il veut voir pourquoi, et chez qui. Sur `a2c`, en
  comptant la colonne Site : Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2. Il faut aujourd'hui lire dix lignes pour le savoir, et
  refaire l'exercice pour A, C et D.
- **Proposition** (proposé) :
  1. La seconde colonne suit le point ouvert : A → « Engagé » ; B → « Estimation revue » et, en dessous, l'écart en € (`ProjEcart`
     sur le projet) ; C → la phrase de la règle touchée (« budget à 0 € avec une estimation », « facturé supérieur à l'engagé »,
     comme dans la File) ; D → « Suivi budgétaire » (« aucun suivi » ou « au jj/mm/aaaa »), puisque les quatre montants sont vides par
     définition.
  2. Point ouvert : la colonne « Projets » du tableau compte seulement les projets du point (comme elle compte déjà seulement ceux de
     la phase choisie, `a2d`), les hôpitaux à 0 grisés comme Labo de Nimy dans `a2d`. La formule `PORTEE` accepte déjà Site et Règle
     ensemble.
- **Priorité** : important. **Table** : A.

### D5 — « Groupe HELORA » a deux sens sur le même écran
- **Écran et zone** : `a1` : titre du panneau « Groupe HELORA » (119 projets) et ligne du tableau « Groupe HELORA · HEL · hors bassin »
  (1 projet) ; fil d'Ariane « Pilotage ⊢ Groupe HELORA » ; `t21_a.py` l. 73 et l. 181 ; `t21_b.py` l. 57.
- **Ce qui gêne** : la même étiquette nomme tout le groupe et l'entité HEL. Un clic sur la ligne HEL ouvre un panneau intitulé
  « Groupe HELORA » avec 1 projet. La table B appelle « Tous les hôpitaux » ce que A appelle « Groupe HELORA ». « Total HELORA · 9
  hôpitaux » compte Labo de Nimy et HEL comme des hôpitaux.
- **Pourquoi** : en réunion, « Groupe HELORA, 1 projet » et « Groupe HELORA, 119 projets » se contredisent.
- **Proposition** (proposé) : sans sélection, le panneau et le fil disent « Tous les hôpitaux » (mot de B, déjà dans le planning,
  l'atlas et la file) ; la ligne de total garde « Total HELORA » ; « 9 hôpitaux » devient « 9 hôpitaux et entités » (mot du classeur
  v2, page 2). Le libellé de l'entité HEL reste celui du référentiel jusqu'à la réponse d'Anand (question 2, §6).
- **Priorité** : important. **Table** : A et B.

### D6 — Les deux tables trient les phases en sens inverse
- **Écran et zone** : listes du pilotage (`ProjOrdre`, `t21_a.py` l. 175 : « phase du cycle », Faisabilité d'abord) ; listes de
  l'atlas, de « Sans dates » et de la File (`t21_b.py` l. 392 à 405, 630, 857 : « phase la plus avancée d'abord »).
- **Ce qui gêne** : Kennedy commence par 000216 (Faisabilité) au pilotage (`a7`) et par 000074 (Exécution) dans l'atlas
  (`t21b_11`). À Jolimont (`a2`), les 11 projets en Exécution sont sous la ligne de flottaison.
- **Pourquoi** : un même hôpital, deux ordres : le lecteur perd ses repères. L'Exécution est la phase où l'argent est engagé, et le
  point D ne concerne qu'elle ; c'est elle que la direction regarde d'abord.
- **Proposition** (proposé) : un seul ordre dans **toutes les listes** : phase la plus avancée d'abord (Exécution, Projet,
  Programmation, Faisabilité), puis budget décroissant, puis n°. Une seule fonction (`ProjOrdre`, chez A) utilisée par B. Les onglets
  et la ligne de phases gardent l'ordre du cycle de gauche à droite (on lit un cycle, pas une liste). À confirmer par Anand (question 3,
  §6).
- **Priorité** : important. **Table** : A et B.

### D7 — Un même montant doit avoir le même mot et le même format partout
- **Écran et zone** : listes du pilotage, vue projet, mise à jour, atlas, File.
- **Ce qui gêne** :
  - Montant vide : « vide » (listes du pilotage, `a2`), « non renseigné » (tableau `a1`, atlas, File), les deux à la fois dans la vue
    projet (« vide » en grand, « non renseigné » dessous, `a3`), « non renseigné » à gauche et « vide » à droite sur le même écran de
    mise à jour (`a4`).
  - Format : 000074 vaut « 573 k€ » au pilotage (`a2d`) et « 572 748 € » dans l'atlas (`t21b_11`).
  - Libellé : « Engagé » (pilotage, File), « Engagé réel TVAC » (vue projet), « Engagé TVAC » (mise à jour, classeur v2).
- **Pourquoi** : la consigne des experts demande « mêmes nombres, mêmes mots ». Deux écritures d'un même montant font croire à deux
  montants ; deux mots pour « vide » font croire à deux états.
- **Proposition** (proposé) : « non renseigné » partout pour un montant vide (c'est `ProjMontant`, le contrat) ; « vide » reste
  seulement le mot que l'encodeur tape pour effacer. Format compact (`ProjCourt`) dans les listes de lecture (pilotage **et** atlas) ;
  euros complets dans la vue projet et la File (l'encodeur compare au fichier de contrôle). Libellés « Budget TVAC », « Estimation
  revue TVAC », « Engagé TVAC », « Facturé TVAC » comme le classeur ; sans « TVAC » dans les en-têtes de colonnes quand le sous-titre
  le dit.
- **Priorité** : important. **Table** : A et B.

### D8 — La File de travail ne nomme pas comme le pilotage et le classeur
- **Écran et zone** : `Scr_ProjFile`, onglets (72, 156, 1278, 40) ; panneau Groupe `a1`, ligne « écart +5,74 M€ sur 12 projets ».
- **Ce qui gêne** : « Dépassements 3 » = point A « Engagé supérieur au budget » ; « À vérifier 2 » = point C « Donnée à vérifier » ;
  « Écarts 12 » (tous les projets à écart calculable) côtoie « B 10 » au pilotage. La ligne d'écart du pilotage ne mène à aucune liste.
- **Pourquoi** : en réunion, « les 3 dépassements » et « le point A » doivent se reconnaître comme une seule chose ; « 12 » et « 10 »
  sans explication font douter des chiffres.
- **Proposition** (proposé) : onglets « A · Engagé > budget 3 » et « C · Donnée à vérifier 2 » (mêmes lettres et mêmes mots que le
  pilotage et le classeur) ; « Écarts estimation − budget 12 », avec dans la définition « dont n au-delà du seuil (point B) », n
  calculé par `ProjRegle("B", …)`. Au pilotage, « écart +5,74 M€ sur 12 projets › » ouvre la File sur cet onglet (A ajoute le lien,
  B accepte un onglet d'entrée, par exemple `locFilOnglet`).
- **Priorité** : important. **Table** : B (onglets), A (lien).

### D9 — Qui voit la File de travail : les deux tables ont décidé l'inverse
- **Écran et zone** : barre de vues (732, 68, 330, 36) ; A §12 décision 11 (visible par tous) ; B §7 décision 2 (encodeurs seulement,
  `t21b_16`).
- **Ce qui gêne** : la barre de vues doit devenir une seule fonction au tour 2 ; elle ne peut pas avoir deux comportements.
- **Pourquoi** : pour la direction, « 62 projets en cours sans budget » et « 49 jamais suivis » sont des questions de gouvernance à
  poser au suivi budgétaire. La Top direction est administratrice du module (T18, réponse d'Anand de 20 h 03). Lire la File n'écrit
  rien. Une barre identique pour tous permet de parler des mêmes listes en réunion.
- **Proposition** : File visible par tous (choix de A) ; seuls « Mettre à jour » et l'enregistrement dépendent du droit d'écriture.
  À confirmer par Anand (question 1, §6) ; jusque-là, les deux tables appliquent la même règle.
- **Priorité** : **bloquant** (pour la fusion). **Table** : A et B.

### D10 — Le haut d'écran change d'une vue à l'autre
- **Écran et zone** : bande y 62 à 120 des quatre écrans.
- **Ce qui gêne** : au pilotage, « Exporter le classeur » à (1092, 68) et « Lu le … · Relire » en bas du panneau Groupe seulement ;
  dans les vues de B, « Lue le … Relire » à (1064, 68) et aucun export. Le fil d'Ariane de B ne dit pas la portée (« Projets ⊢
  Planning » avec Kennedy choisi, `t21b_3`) ; celui de A la dit.
- **Pourquoi** : un directeur qui prépare une réunion depuis le planning ne trouve pas l'export à l'endroit où il l'a vu ; la même
  place montre deux choses différentes.
- **Proposition** (proposé) : un haut commun aux quatre écrans : vues (732, 68), export (1092, 68, 214, 36), Paramètres (1314, 68).
  L'export de B mène au panneau d'export du pilotage (`Navigate(Scr_Projets, …, {locExport: true})`, déjà proposé par B). « Liste lue
  le jj/mm/aaaa à hh:mm · Relire » au même endroit sur les quatre écrans (au bout de la ligne de sous-titre, y 98), même accord. Fil de
  B : « Projets ⊢ Planning ⊢ Kennedy ».
- **Priorité** : important. **Table** : A et B.

### D11 — L'atlas et la File affichent des montants sans la date du suivi
- **Écran et zone** : sous-titres de `Scr_ProjAtlas` et `Scr_ProjFile` (72, 98).
- **Ce qui gêne** : le pilotage écrit « montants TVAC · dernier suivi le 08/12/2026 (70/119 suivis) » ; l'atlas (Budget TVAC par
  projet) et la File (quatre montants par projet) ne le disent pas.
- **Pourquoi** : un montant sans sa date ne peut pas être cité en réunion.
- **Proposition** (proposé) : la même phrase, calculée de la même façon (une fonction de A, par exemple `ProjConfiance()`), dans le
  sous-titre de l'atlas et de la File. Le planning n'affiche aucun montant : son sous-titre reste tel quel.
- **Priorité** : important. **Table** : B (A fournit la fonction).

### D12 — Vue projet ouverte depuis le planning, l'atlas ou la File : on ne sait plus où l'on est
- **Écran et zone** : `a3c` (depuis le planning) et `a3d` (depuis le point B) ; fil d'Ariane, titre, barre de vues, tableau.
- **Ce qui gêne** : depuis le planning, le titre dit « Pilotage par hôpital », le fil « Projets ⊢ Pilotage ⊢ Planning · 000210 », la
  barre de vues « Pilotage » actif. À gauche, deux lignes portent la même barre d'accent : l'hôpital du projet (« Kennedy · projet
  ouvert ») et la portée (« Total HELORA »).
- **Pourquoi** : le directeur a cliqué dans le planning ; l'écran lui dit qu'il est ailleurs. Deux marques identiques ne disent pas
  laquelle est la sélection.
- **Proposition** (proposé) : si `locRetour` n'est pas vide, fil « Projets ⊢ Planning ⊢ 000210 » et vue d'origine active dans la barre
  (un clic sur « Pilotage » mène au pilotage). Projet ouvert : une seule marque dans le tableau, celle de l'hôpital du projet ; la
  portée n'est pas surlignée tant que la vue projet est ouverte.
- **Priorité** : important. **Table** : A.

### D13 — Export : le bouton promet, le panneau parle d'informatique
- **Écran et zone** : bouton (1092, 68, 214, 36) et panneau (934, 110, 416, 300) ; `a5`, `a5b`, `a5c` ; dépôt `a4b`.
- **Ce qui gêne** : le bouton dit « Exporter le classeur » alors que rien ne peut être exporté ce lot ; le panneau dit « flux », « Journal
  des exports ». L'état « À vérifier » ne dit pas si le classeur peut servir en réunion.
- **Pourquoi** : préparer une réunion est l'usage premier de la direction, et c'est le seul parcours qui échoue (§2). Découvrir l'échec
  après le clic, dans des mots d'informaticien, entame la confiance dans le reste du module.
- **Proposition** (proposé) : sans flux, libellé « Export · pas encore installé » (même icône, même place). Panneau : « L'export du
  classeur n'est pas encore disponible dans MIHA. Quand il le sera, ce bouton produira en une fois le classeur A4 et son PDF, pour
  tout le groupe, à votre nom. » ; « flux » et « Journal des exports » vont dans l'`AccessibleLabel` ou disparaissent. Dépôt : « Le
  dépôt de fichiers depuis MIHA n'est pas encore disponible. » État « À vérifier » : ajouter ce qu'il faut faire, à confirmer par Anand
  (question 4, §6), par exemple « À ne pas diffuser avant vérification par un administrateur du module. »
- **Priorité** : important. **Table** : A.

### D14 — Vue projet : du bruit autour des quatre montants
- **Écran et zone** : `a3`, `a3b` ; cases des montants (578, 288), onglet Journal (578, 438), interrupteur « Lignes fictives (1) ».
- **Ce qui gêne** : « renseigné » sous chaque montant rempli (3 fois sur 000021, 4 fois sur 000033) ; un paragraphe de trois lignes dans
  le journal vide ; un interrupteur technique. Depuis l'atlas et la File, la vue s'ouvre sur l'onglet Journal, vide pour tous les
  projets aujourd'hui.
- **Pourquoi** : Anand n'était « pas fan de la fiche projet » ; la vue doit rester plus légère qu'elle. Un nombre écrit dit déjà qu'il
  est renseigné.
- **Proposition** (proposé) : marquer seulement l'état vide (« non renseigné ») ; journal vide : une ligne « Aucune modification
  enregistrée dans MIHA pour ce projet. », le reste dans l'`AccessibleLabel` ; interrupteur libellé « Afficher la ligne fictive
  (essai) ». Ouverture depuis l'atlas et la File : onglet « Dates et suivi », comme depuis le planning (le contrat le permet).
- **Priorité** : confort. **Table** : A (vue), B (onglet d'arrivée).

### D15 — Mise à jour : valeurs en double, ordre des champs
- **Écran et zone** : `Scr_ProjMaj`, `a4` ; colonne de gauche (72, 160) et formulaire (560, 160).
- **Ce qui gêne** : les sept valeurs actuelles sont écrites à gauche et dans la colonne « Valeur actuelle » ; « Fichier de contrôle
  budgétaire requis » vient avant la nature, alors que la nature décide s'il est requis (A §12, décision 6) ; trois paragraphes de
  règles.
- **Pourquoi** : écran d'encodeur, mais un administrateur de la direction peut l'ouvrir ; la double écriture alourdit sans rien
  apprendre.
- **Proposition** (proposé) : à gauche, identité, « Relues le … » et « Qui écrit » seulement ; nature d'abord, puis fichier (« requis »
  seulement si la nature est « Contrôle budgétaire ») ; les règles en une liste de trois puces courtes.
- **Priorité** : confort. **Table** : A.

### D16 — Planning et File : la liste des hôpitaux range tout sous le Bassin Ouest
- **Écran et zone** : liste déroulante (858, 150, 262, 12 × 30) ; `t21b_9`.
- **Ce qui gêne** : ordre « Tous les hôpitaux, Bassin Est, Bassin Ouest », puis les 9 hôpitaux en retrait : Jolimont, Lobbes, Nivelles
  et Tubize apparaissent sous « Bassin Ouest ».
- **Pourquoi** : le retrait dit l'appartenance ; ici, il dit faux pour quatre hôpitaux.
- **Proposition** : l'ordre du tableau du pilotage (`ProjTableau` de A) : Tous les hôpitaux ; Bassin Est, puis Jolimont, Lobbes,
  Nivelles, Tubize en retrait ; Bassin Ouest, puis Kennedy, Constantinople, Warquignies, Labo de Nimy en retrait ; Groupe HELORA, sans
  retrait. Douze lignes : la hauteur ne change pas.
- **Priorité** : important. **Table** : B.

### D17 — Planning : bandeau de neuf cases de même poids
- **Écran et zone** : bandeau (72, 156, 1278, 56) ; `t21b_1`, `t21b_6`.
- **Ce qui gêne** : « Fin en T3 2027 1 » et « Fin en T4 2027 1 » pèsent autant que « Fin dépassée 3 » ; « Clôturés depuis peu 0 sur 53 »
  se lit comme un taux ; la case « Fin dépassée » est en rouge sans les mots « à vérifier », qui ne sont que dans l'en-tête de groupe.
- **Pourquoi** : en 10 secondes, le lecteur doit retenir la case rouge et « Sans dates 82 » ; les autres cases sont de l'information.
- **Proposition** (proposé) : case « Fin dépassée · à vérifier » ; « Clôturés depuis peu » avec, sous le 0, « 53 clôturés, 1 daté »
  (déjà calculé pour `t21b_6`) ; regrouper au-delà de T2 2027 dans une case « Fin plus tard » (compte calculé). Le rouge reste : le
  classeur v2, conservé tel quel, écrit la fin dépassée en rouge.
- **Priorité** : confort. **Table** : B.

### D18 — File, onglet « Budget à encoder » : un mur de « non renseigné »
- **Écran et zone** : `Scr_ProjFile`, liste (72, 256, 1278, 460) ; `t21b_13`.
- **Ce qui gêne** : 10 lignes × 4 colonnes de « non renseigné », plus « aucun suivi » ; le pied dit Engagé 0/62 et Facturé 0/62 : ces
  deux colonnes sont vides pour tout l'onglet.
- **Pourquoi** : 40 fois le même mot masquent les rares valeurs utiles (Estimation revue 11/62) ; c'est l'écran le plus dense du
  module.
- **Proposition** (proposé) : une ligne dont les quatre montants sont vides affiche une seule mention, « aucun des quatre montants
  renseigné », sur la largeur des quatre colonnes ; le pied garde les n/N.
- **Priorité** : important. **Table** : B.

### D19 — File, onglet « Écarts » : l'écart n'est pas sous les bons montants
- **Écran et zone** : `t21b_14`, note en deuxième ligne (x environ 940 à 1192).
- **Ce qui gêne** : « écart +2 925 300 € (+19502 % du budget) » s'écrit sous Engagé et Facturé, et non sous Budget et Estimation, dont
  il est la différence ; « +19502 % » sans séparateur est le texte le plus voyant de la ligne.
- **Pourquoi** : le lecteur associe l'écart aux mauvaises colonnes ; un pourcentage à cinq chiffres attire l'œil sans aider à décider
  (le tri est déjà fait sur l'écart en €).
- **Proposition** (proposé) : note sous Budget et Estimation (x environ 680 à 928) ; écart en € seulement dans la liste, pourcentage
  gardé pour la vue projet (format à arbitrer avec l'expert finance).
- **Priorité** : confort. **Table** : B.

### D20 — Atlas : peu de valeur pour une décision
- **Écran et zone** : `Scr_ProjAtlas` ; `t21b_10` à `t21b_12`.
- **Ce qui gêne** : les nombres par hôpital sont ceux du tableau du pilotage ; aucun point d'attention, aucune échéance ; bulles KEN et
  CON qui se chevauchent (`t21b_11`).
- **Pourquoi** : `product-lens` (mode 2) : c'est ce qu'on construit et qui compte le moins pour ce lecteur. Sa seule information propre
  est la couverture par champ (« Ce que la liste renseigne »), utile.
- **Proposition** : au tour 2, aucun ajout ; seulement la cohérence (D7, D10, D11) et le décalage KEN / CON. Garder les jauges de
  couverture. L'ordre des vues (« Pilotage · Atlas · Planning · File de travail ») peut rester ; s'il change, ce sera par Anand.
- **Priorité** : confort. **Table** : B.

### D21 — Mots résiduels peu clairs
- **Écran et zone** : en-tête « Règles » des listes du pilotage (`a2`, `a2c`) ; fil « Point B » (`a2c`) ; « sans barre » sous
  « Sans dates 82 » (`t21b_1`) ; « Lu le » (A) / « Lue le » (B).
- **Ce qui gêne** : l'écran parle de « points d'attention », la colonne de « Règles » ; « sans barre » est un mot de dessinateur.
- **Proposition** : « Points » en en-tête (la lettre garde son `AccessibleLabel` avec le titre de la règle) ; fil « Point d'attention
  B » ; « non dessinés » sous « Sans dates » ; « Liste lue le » partout (D10).
- **Priorité** : confort. **Table** : A et B.

---

## 5. Les 5 remarques à traiter en premier

Score ICE du skill `product-lens` (impact × confiance ÷ effort, de 1 à 5) : estimation de l'expert, pas une mesure.

| Ordre | Remarque | Table | I | C | E | ICE | Pourquoi en premier |
|---|---|---|---|---|---|---|---|
| 1 | **D9** Qui voit la File de travail | A et B | 4 | 5 | 1 | 20 | Bloquant : la barre de vues commune ne peut avoir qu'une règle à la fusion. |
| 2 | **D3** Rouge au-delà de 100 % dans le tableau | A | 4 | 5 | 1 | 20 | Le premier signal vu à l'écran conduit à une conclusion fausse (un projet de 80 000 €) et son seuil n'est pas dans les Paramètres. |
| 3 | **D1** Points d'attention en haut du panneau Groupe | A | 5 | 4 | 2 | 10 | Ce qui demande une décision est aujourd'hui en dernier ; répond aussi à « un peu dense ». |
| 4 | **D4** Point ouvert : la raison dans la liste, la répartition dans le tableau | A | 4 | 4 | 2 | 8 | C'est le geste de décision du directeur ; aujourd'hui il ne montre ni pourquoi ni chez qui. |
| 5 | **D7** Un montant, un mot, un format | A et B | 4 | 4 | 2 | 8 | « Mêmes nombres, mêmes mots » : 573 k€ / 572 748 €, « vide » / « non renseigné ». |

Ensuite, dans cet ordre : D12 (où suis-je), D10 et D11 (haut d'écran, date du suivi), D5 (« Groupe HELORA »), D6 (ordre des phases),
D16 (liste des hôpitaux), D13 (export), D8, D18, D2 ; les remarques « confort » en dernier.

## 6. Questions pour Anand (rien n'est bloqué cette nuit : les tables appliquent la proposition la plus prudente)

1. La File de travail : visible par tous (lecture), ou par les encodeurs seulement ? (D9 ; même question que A §13.4)
2. L'entité HEL (« Groupe HELORA », 1 projet) : quel libellé, pour la distinguer de tout le groupe ? (D5)
3. Dans les listes, phase la plus avancée d'abord (Exécution en tête) ? (D6)
4. Un classeur « à vérifier » peut-il servir en réunion ? Que doit faire celui qui l'a lancé ? (D13)
