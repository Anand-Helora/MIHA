# T22 — Scénarios du persona TOP (Haute direction)

10 décembre 2026, nuit. Étape 1 de `PERSONAS.md` : ce que je veux faire dans le module Projets de MIHA, dans quel ordre, ce que
je m'attends à voir, et ce qui me ferait dire « ça me dérange ». Lu comme un utilisateur : `T21/A/PROPOSITION.md`,
`T21/B/PROPOSITION.md`, les maquettes `T21/A/v2_*.png` et `T21/B/v2_*.png` (pas de `v3_*` à cette heure). Les chiffres cités
comme « attendus » sont ceux des maquettes v2 (données réelles de `T17/data/`) : l'arbitre compare avec ce que l'appli affiche.

## Qui je suis, comment je m'en sers

- Membre de la Haute direction d'Helora. J'ouvre MIHA entre deux réunions, sur un portable (1366 × 768), parfois relié au
  projecteur de la salle du comité. Je n'encode rien.
- Ce que je veux savoir en 10 secondes : combien de projets en cours, combien demandent une décision et chez qui, combien d'argent
  en jeu, et de quand datent les chiffres. Ensuite, une fois sur deux, je dois emporter quelque chose en réunion (export, chiffre
  exact, capture).
- Je pense en hôpitaux et en bassins, je reconnais un projet par son nom (« les salles CORO de Nivelles »), pas par son numéro.
- Mes droits : en principe lecture seule. Si le compte de l'arbitre a les droits d'écriture, il me le dit, et je juge ce que
  verrait un directeur en lecture seule (un bouton d'écriture visible pour moi est déjà une remarque).

## Règles pour l'arbitre (rien ne s'écrit à cause de moi)

- Je ne clique jamais « Enregistrer ». Le seul projet sur lequel j'ouvre un formulaire est le projet de test (n° TEST,
  « TEST MIHA – essai de nuit, à supprimer »), et je le quitte sans enregistrer.
- Dans « Paramètres », je regarde et je sors sans rien changer ni enregistrer.
- Si Échap fait sortir de l'aperçu de Studio, l'arbitre le note sans le compter contre l'appli, et reprend où il en était.
- Captures : `TOP_<n>_<étape>.png` ; je propose un nom d'étape pour chaque capture (entre crochets).

---

## Scénario 1 — Les 10 secondes à froid

**But** : savoir, sans rien toucher, ce qui demande une décision dans le groupe et si je peux me fier aux chiffres.

**Étapes**
1. Depuis l'accueil de MIHA, cliquer l'icône Projets du rail de gauche (la grue). L'arbitre note le temps entre le clic et
   l'affichage des chiffres. [`TOP_1_chargement`] pendant la lecture, si on la voit ; [`TOP_1_arrivee`] une fois chargé.
2. Ne rien toucher pendant 10 secondes. L'arbitre me montre la capture `TOP_1_arrivee` ; j'écrirai ce que j'en retiens.
3. Regarder les lignes en orange du tableau (sur la maquette : Tubize 135,2 %, Kennedy 68,8 %, Constantinople 92,1 %). Survoler
   le taux de Tubize. [`TOP_1_survol_tubize`]
4. Si le projet TEST existe déjà au moment de l'essai : regarder si « Total HELORA » a changé (119 projets en cours sur la
   maquette). [`TOP_1_test_dans_total`]

**Ce que je m'attends à voir**
- Arrivée sur « Total HELORA », phase « Toutes », sans filtre, sans défiler.
- En haut du panneau, les quatre points d'attention avec leur nombre (maquette : A 3, B 10, C 2, D 13), puis le budget total
  avec sa couverture (38,48 M€, 57/119) et l'écart net (+5,74 M€).
- La date des chiffres lisible d'un coup d'œil (« suivi budgétaire au 08/12/2026 »).
- Rien en couleur tant que les chiffres ne sont pas lus.
- Le projet TEST n'apparaît pas dans mes totaux de groupe (ou, s'il y est, il est signalé comme essai).

**Ça me dérange si**
- je dois lire plus de trois lignes pour savoir combien de projets demandent une décision ;
- la date des chiffres est noyée dans une phrase de 150 caractères (« … pour 69 projets, plus ancien pour 1, aucun pour 49 · aucune
  mise à jour dans MIHA ») ;
- l'orange est sur un taux d'hôpital : je lis « Kennedy 68,8 % en alerte », alors que Nivelles 64,1 % est neutre et que Jolimont,
  qui a 5 projets au point B, est neutre aussi ;
- quelque chose est orange pendant le chargement ;
- un projet d'essai gonfle mes chiffres de groupe.

---

## Scénario 2 — « Qui a un problème, et pourquoi ? » (point B, un projet, retour)

**But** : du nombre « B 10 » au projet en cause, puis revenir exactement où j'étais, sans filtre caché.

**Étapes**
1. Sur Total HELORA, cliquer la ligne « B · Estimation revue au-delà du budget » (le nombre ou le chevron). [`TOP_2_point_B`]
2. Lire la première ligne de la liste (maquette : 000180, Salles CORO, Nivelles, 15 000 € → 2 940 300 €, +2 925 300 €).
3. Dans le tableau de gauche, cliquer « Jolimont » (5 projets au point B sur la maquette). [`TOP_2_B_jolimont`]
4. Cliquer la ligne 000033 « Installation lave-endoscopes ». [`TOP_2_vue_000033`]
5. Revenir par la flèche « ‹ » du panneau. [`TOP_2_retour_fleche`]
6. Rouvrir 000033, puis revenir cette fois par « Pilotage » dans le fil d'Ariane en haut. [`TOP_2_retour_fil`]
7. Fermer le point par la croix. [`TOP_2_ferme`]

**Ce que je m'attends à voir**
- Une liste triée du plus gros écart au plus petit, avec l'intitulé lisible, l'hôpital et l'écart en euros.
- Le tableau de gauche compte les projets du point B par hôpital (Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2).
- Dans la vue du projet, la raison en une ligne (« estimation 850 000 € pour 168 922 € de budget »).
- La flèche me ramène à la liste du point B, même position ; le fil d'Ariane fait de même ou me dit où il m'emmène.
- Après la croix : Total HELORA, 119 projets, aucun reste du point B ni de Jolimont.

**Ça me dérange si**
- l'intitulé est coupé au point de ne plus reconnaître le projet (« Salles CORO : étude de … », « Extension urgences - E… ») ;
- la colonne de droite du tableau reste « Engagé / budget », qui ne dit rien du point B ;
- cliquer Jolimont en mode point B fait autre chose que ce que je crois (ferme le point, ou ouvre Jolimont sans le point) sans le
  dire ;
- la flèche et le fil d'Ariane me ramènent à deux endroits différents ;
- après la croix, un filtre reste posé sans que je le voie.

---

## Scénario 3 — Passer en revue les 10 projets du point B en comité (suivant, bornes, double clic)

**But** : faire défiler les projets un par un devant le comité, sans me perdre.

**Étapes**
1. Ouvrir le point B, cliquer la première ligne (000180). [`TOP_3_1_sur_10`]
2. Cliquer « suivant » (›) neuf fois, à un rythme normal. [`TOP_3_10_sur_10`]
3. À « 10 / 10 », cliquer encore une fois « suivant ». [`TOP_3_apres_10`]
4. Double-cliquer « précédent » (‹). [`TOP_3_double_clic_precedent`]
5. Revenir à la liste par la flèche « ‹ Point d'attention B ». [`TOP_3_retour_liste`]

**Ce que je m'attends à voir**
- Le compteur « n / 10 » juste à chaque pas ; la ligne d'hôpital marquée dans le tableau suit le projet affiché.
- À 10 / 10, « suivant » grisé (ou retour à 1 / 10, mais dit) ; un clic de plus ne fait rien de surprenant.
- Le double clic recule de deux projets (8 / 10) ou d'un seul, mais toujours de la même façon, sans clignotement.
- Retour à la liste du point B, sur le dernier projet vu.

**Ça me dérange si**
- le compteur saute, ou « suivant » me fait sortir du point B vers d'autres projets ;
- la ligne marquée à gauche reste sur l'hôpital précédent ;
- le double clic ouvre puis referme quelque chose ;
- le retour me remet en haut de la liste ou sur Total HELORA.

---

## Scénario 4 — Le filtre oublié (phase Exécution)

**But** : vérifier que je ne peux pas citer un chiffre filtré en croyant citer le groupe.

**Étapes**
1. Sur Total HELORA, cliquer l'onglet de phase « Exécution » (49 sur la maquette). [`TOP_4_execution`]
2. Cliquer la ligne « Bassin Ouest ». [`TOP_4_bassin_ouest`]
3. Cliquer la ligne « Total HELORA » en bas du tableau, et lire le budget comme je le dirais en réunion. [`TOP_4_total_filtre`]
4. Cliquer « Atlas » dans la barre des vues. [`TOP_4_atlas`]
5. Cliquer « Planning ». [`TOP_4_planning`]
6. Revenir à « Pilotage ». [`TOP_4_retour_pilotage`]
7. Remettre « Toutes ». [`TOP_4_toutes`]

**Ce que je m'attends à voir**
- Partout où un total s'affiche, le mot « Exécution » est à côté du chiffre (titre du panneau, fil, ligne du total) : par exemple
  « Total HELORA · 49 projets en Exécution », et non « 9 hôpitaux et entités » seul.
- Le filtre de phase est gardé d'une vue à l'autre et bien visible, ou retiré partout et dit ; jamais gardé sur une vue et perdu
  sur une autre en silence.
- Avec « Toutes », je retrouve exactement les chiffres du scénario 1.

**Ça me dérange si**
- la ligne « Total HELORA » montre 30,46 M€ avec « 9 hôpitaux et entités » sans dire « Exécution » : je citerais ce chiffre comme
  le budget du groupe ;
- l'atlas ou le planning gardent « Exécution » alors que je ne m'en souviens plus, sans le rappeler en haut ;
- le seul signe du filtre est un soulignement fin sous l'onglet.

---

## Scénario 5 — Exporter pour la réunion de 14 h

**But** : sortir quelque chose de présentable pour le comité, maintenant.

**Étapes**
1. Sur Total HELORA, cliquer « Exporter le classeur · bientôt ». [`TOP_5_export_panneau`]
2. Cliquer « Actualiser » dans le panneau. [`TOP_5_actualiser`]
3. Cliquer à côté du panneau, sur la ligne Kennedy du tableau. [`TOP_5_clic_dehors`]
4. Rouvrir l'export, le fermer par la croix. [`TOP_5_croix`]
5. Double-cliquer le bouton d'export. [`TOP_5_double_clic`]
6. Aller dans « Planning » : y a-t-il un bouton d'export ? [`TOP_5_planning_sans_export`]
7. Dans le planning, ouvrir 000210 (fin dépassée) : le bouton d'export réapparaît-il dans la vue du projet ? [`TOP_5_vue_000210`]

**Ce que je m'attends à voir**
- Un message clair : l'export n'est pas encore disponible ; ce que je peux faire à la place aujourd'hui (à qui le demander, ou
  quel écran capturer).
- Aucun faux fichier, aucun lien qui ne mène nulle part.
- Le clic à côté ferme le panneau sans ouvrir Kennedy en même temps (ou ouvre Kennedy et ferme le panneau, mais pas un mélange).
- Le double clic laisse le panneau ouvert (ou fermé), pas un clignotement.
- Même logique partout : si l'export n'est qu'au pilotage, il n'apparaît pas sous un titre « Planning · projet 000210 ».

**Ça me dérange si**
- je repars en réunion les mains vides, sans même savoir quoi faire à la place ;
- « bientôt » n'a ni date ni interlocuteur ;
- le bouton a l'air actif (même forme que les autres) alors qu'il ne fait rien ;
- le bouton d'export est visible sous le titre « Planning » d'un projet ouvert depuis le planning.

---

## Scénario 6 — Le chiffre que je vais citer : montant exact et même chiffre partout

**But** : pouvoir dire un montant exact en réunion, et retrouver le même montant d'un projet sur tous les écrans.

**Étapes**
1. Sur Total HELORA, survoler 38,48 M€ dans la ligne « Total HELORA » du tableau. [`TOP_6_survol_total`]
2. Survoler « écart net +5,74 M€ » dans le panneau. [`TOP_6_survol_ecart`]
3. Ouvrir le point B, lire la ligne 000180. [`TOP_6_000180_pilotage`]
4. Aller dans « Atlas », cliquer la bulle de Nivelles (CHN), retrouver 000180 dans la liste. [`TOP_6_000180_atlas`]
5. Aller dans « File de travail », onglet « Écarts », retrouver 000180. [`TOP_6_000180_file`]
6. Faire de même pour 000138 (« Phase suppl : agrandissement urgences Pédia », Jolimont) au pilotage (Jolimont) et à l'atlas.
   [`TOP_6_000138_pilotage`], [`TOP_6_000138_atlas`]

**Ce que je m'attends à voir**
- Au survol, le montant exact en euros.
- Un montant de projet écrit de la même façon partout (15 000 €, 2 940 300 €, 398 000 €), et l'écart de 000180 écrit de la même
  façon partout (avec ou sans pourcentage, mais la même chose).

**Ça me dérange si**
- 000138 vaut « 398 000 € » au pilotage et « 398 k€ » à l'atlas ;
- l'écart de 000180 s'écrit « +2 925 300 € · +19 502,0 % » d'un côté, « +2,93 M€ » de l'autre, « écart +2 925 300 € » ailleurs :
  en réunion, trois écritures font croire à trois chiffres ;
- le montant exact n'existe qu'au survol (rien sur un écran tactile ni au clavier) ;
- un pourcentage comme « +19 502,0 % » est affiché sans que rien ne signale qu'il vient d'un budget de 15 000 € (je le lirais
  comme une catastrophe).

---

## Scénario 7 — Thème clair pour le projecteur

**But** : projeter l'écran dans une salle éclairée sans perdre l'information.

**Étapes**
1. Sur Total HELORA (thème sombre), cliquer « Thème clair » en haut à droite. [`TOP_7_clair_total`]
2. Ouvrir le point A. [`TOP_7_clair_point_A`]
3. Aller dans « Planning » (fin dépassée en rouge). [`TOP_7_clair_planning`]
4. Aller dans « Atlas ». [`TOP_7_clair_atlas`]
5. Cliquer « Relire ». [`TOP_7_clair_apres_relire`]
6. Revenir au thème sombre (« Vert sombre »). [`TOP_7_retour_sombre`]

**Ce que je m'attends à voir**
- Exactement la même information dans les deux thèmes ; lettres A à D lisibles ; orange et rouge distincts sur fond clair.
- Le thème choisi reste sur les quatre vues et après « Relire ».
- Le bouton dit clairement ce qu'il fera (aller vers le clair, ou vers le sombre).

**Ça me dérange si**
- l'orange pâle ou le gris italique de « non renseigné » disparaissent sur fond blanc au projecteur ;
- le thème revient en sombre en changeant de vue ;
- je ne sais pas si « Thème clair » décrit le thème actuel ou celui qu'on va obtenir ;
- la carte de l'atlas devient illisible (bulles claires sur fond clair).

---

## Scénario 8 — Clavier seul (portable relié au projecteur, pas de souris)

**But** : naviguer et ouvrir un point d'attention sans souris.

**Étapes**
1. Sur Total HELORA, appuyer sur Tab dix fois en notant l'ordre du focus. [`TOP_8_tab_1`] … [`TOP_8_tab_10`] (une capture toutes
   les 2 ou 3 touches suffit)
2. Arriver sur une ligne d'hôpital (Kennedy), appuyer sur Entrée. [`TOP_8_entree_kennedy`]
3. Atteindre la croix du panneau Kennedy par Tab, Entrée. [`TOP_8_ferme_kennedy`]
4. Atteindre la ligne du point B par Tab, Entrée. [`TOP_8_entree_point_B`]
5. Atteindre la première ligne de la liste, Entrée ; puis Maj+Tab jusqu'à la flèche de retour, Entrée. [`TOP_8_retour_clavier`]
6. Appuyer sur Échap une fois dans la vue d'un projet. [`TOP_8_echap`] (voir les règles en tête si Studio sort de l'aperçu)

**Ce que je m'attends à voir**
- Un focus bien visible (comme le cadre de Kennedy sur la maquette `v2_a7`).
- Un ordre logique : barre des vues, phases, tableau, panneau ; pas de détour par le rail ni par la recherche à chaque fois.
- Entrée ouvre, la croix et la flèche sont atteignables.
- Moins de 15 Tab pour atteindre un point d'attention.

**Ça me dérange si**
- le focus est invisible en thème sombre ;
- il faut 30 Tab pour arriver au point B ;
- je ne peux pas fermer un panneau sans souris ;
- le focus se perd (retour en haut de l'écran) après l'ouverture ou la fermeture d'un panneau.

---

## Scénario 9 — Les mauvais clics d'un directeur pressé (sur le projet TEST seulement)

**But** : vérifier qu'un clic de travers ne peut rien changer et ne me laisse pas dans un état bizarre.

**Étapes**
1. Retrouver le projet TEST (« TEST MIHA – essai de nuit, à supprimer ») par le chemin le plus court que l'appli m'offre (File de
   travail, onglet « Tous », ou son hôpital). Noter le nombre de clics. [`TOP_9_trouve_test`]
2. Ouvrir sa vue. Cliquer « Mettre à jour » par erreur (si le bouton est visible). [`TOP_9_maj_par_erreur`]
3. Taper n'importe quoi dans le premier champ visible, puis quitter par « Pilotage » dans la barre des vues, **sans enregistrer**.
   [`TOP_9_quitte_sans_enregistrer`]
4. Rouvrir le projet TEST : onglet « Journal ». [`TOP_9_journal_test`]
5. Cliquer « Déposer un justificatif ». [`TOP_9_deposer`]
6. Cliquer l'icône « Paramètres » (en haut à droite, à côté de l'export), regarder, puis revenir sans rien changer.
   [`TOP_9_parametres`], [`TOP_9_retour_parametres`]

**Ce que je m'attends à voir**
- En lecture seule, « Mettre à jour » n'est pas proposé, et une phrase dit pourquoi (comme `v2_a3d` : « Lecture seule : mise à jour
  réservée… »).
- Si l'arbitre a les droits : le formulaire ne garde pas ma saisie quand je reviens, et rien n'est écrit : le journal du projet
  TEST n'a aucune ligne de plus.
- « Déposer un justificatif » dit simplement que ce n'est pas encore disponible.
- « Paramètres » est en lecture pour moi, ou demande clairement une confirmation avant tout changement.

**Ça me dérange si**
- un directeur en lecture seule voit un bouton vert « Mettre à jour » aussi visible que pour l'encodeur ;
- ma saisie de travers est encore là quand je reviens, ou pire, une ligne apparaît au journal ;
- je peux changer un seuil (par exemple le 10 % du point B) d'un clic, ce qui change les alertes de tout le groupe ;
- le projet TEST est difficile à retrouver (alors comment retrouverai-je un vrai projet ?).

---

## Scénario 10 — Retrouver un projet cité en réunion

**But** : quelqu'un dit « et les salles CORO de Nivelles ? » ou « le 208 » : je veux l'ouvrir en quelques secondes.

**Étapes**
1. Dans la zone « Aller à : » de l'en-tête, taper `CORO`, puis Entrée. [`TOP_10_coro`]
2. Effacer, taper `000208`, Entrée. [`TOP_10_000208`]
3. Effacer, taper `208`, Entrée. [`TOP_10_208`]
4. Effacer, taper `Kenedy` (faute de frappe volontaire), Entrée. [`TOP_10_kenedy_faute`]
5. Effacer, taper `urgences`, Entrée. [`TOP_10_urgences`]
6. Si la recherche ne trouve pas les projets : retrouver 000180 par le pilotage (Nivelles), et compter les clics.
   [`TOP_10_par_pilotage`]

**Ce que je m'attends à voir**
- La zone « Aller à » trouve un projet par son nom ou son numéro, et l'ouvre sur sa vue (montants en haut).
- Pour « urgences », plusieurs résultats, avec hôpital et numéro (000021 Jolimont, 000202 et 000208 Kennedy, 000210 Kennedy…).
- Une faute de frappe donne « aucun résultat » avec une suggestion, pas un écran vide.
- Sans recherche : 3 clics au plus pour ouvrir un projet dont je connais l'hôpital.

**Ça me dérange si**
- la seule zone de recherche de l'écran ne cherche que des locaux (son exemple « A +1, CHN reva, CHJ/A/N00/… » le laisse penser)
  et ne trouve aucun projet, sans le dire ;
- il faut ouvrir un hôpital puis défiler une liste coupée pour trouver un projet par son nom ;
- je ne sais pas, à l'écran, ce que la zone « Aller à » sait chercher.

---

## Scénario 11 — Planning : « qu'est-ce qui finit avant l'été, et qu'est-ce qui est en retard ? »

**But** : répondre à la question du comité sur les échéances, sans confondre « fin dépassée » et « retard ».

**Étapes**
1. Cliquer « Planning » dans la barre des vues. [`TOP_11_planning`]
2. Lire le bandeau (maquette : Fin dépassée 3 à vérifier, Fin d'ici au 31/12 7, T1 2027 12, T2 2027 8, après le 30/06/27 2,
   non renseignée 5, Sans dates 82, Clôturés depuis peu 0).
3. Cliquer la case « Fin dépassée ». [`TOP_11_fin_depassee`]
4. Cliquer la case « Fin en T2 2027 ». [`TOP_11_T2_2027`]
5. Dans la liste « Hôpital », choisir « Kennedy ». [`TOP_11_kennedy`]
6. Sans retirer Kennedy, cliquer « Pilotage » dans la barre : Kennedy est-il encore filtré ? [`TOP_11_pilotage_apres_kennedy`]
7. Revenir au planning, ouvrir 000210, puis revenir par « ‹ Planning ». [`TOP_11_retour_planning`]

**Ce que je m'attends à voir**
- Les cases du bandeau sont cliquables et mènent à la liste correspondante en un clic.
- « Fin dépassée » est expliqué sur place (« date à vérifier, ce n'est pas forcément un retard ») sans ressembler à une alarme.
- Le filtre Kennedy est rappelé en haut de chaque vue où il s'applique ; le retour au planning garde Kennedy.
- Un sous-titre qui parle de dates, pas de suivi budgétaire, sur un écran sans montant.

**Ça me dérange si**
- le triangle rouge et le rouge des dates (30/10/2026, 01/11/2026) disent « retard » pendant que le texte dit « pas forcément un
  retard » : je ne sais plus quoi dire au comité ;
- « Clôturés depuis peu 0 · 53 clôturés, 1 daté » reste une énigme ;
- les cases du bandeau ne sont pas cliquables ;
- « 82 sans dates » sur 119 ne me dit pas si le planning est utilisable (il ne dessine qu'un tiers des projets).

---

## Scénario 12 — Les chiffres sont-ils présentables ? (fraîcheur, couverture, ce qui a changé)

**But** : avant de projeter, savoir si les chiffres sont à jour et complets, et ce qui a bougé depuis le dernier comité.

**Étapes**
1. Sur Total HELORA, lire « Liste lue le … » en haut à droite et la date du suivi dans le sous-titre. [`TOP_12_fraicheur`]
2. Survoler le sous-titre (info-bulle d'où viennent les dates). [`TOP_12_survol_sous_titre`]
3. Double-cliquer « Relire » (deux clics rapides). [`TOP_12_relire_double`] pendant la lecture, puis
   [`TOP_12_apres_relire`]
4. Chercher, sans aide, ce qui a changé depuis le 1er décembre 2026 (journal, « mises à jour dans MIHA », vue d'un projet).
   Noter où j'ai cherché. [`TOP_12_ce_qui_a_change`]
5. Lire la ligne D « En exécution sans aucun montant » (13 sur la maquette) et la couverture du budget (57/119) : est-ce que je
   comprends ce que valent mes 38,48 M€ ? [`TOP_12_couverture`]

**Ce que je m'attends à voir**
- Une date courte et sûre (« chiffres au 08/12/2026 »), le détail au survol.
- « Relire » : les chiffres disparaissent brièvement puis reviennent identiques, l'heure de « Liste lue le » change une fois, rien
  en double, rien en orange pendant la lecture.
- Une phrase simple qui dit que le total ne couvre que les projets renseignés (57 sur 119 ont un budget), visible sans chercher.
- Pour « ce qui a changé » : une réponse claire, même si c'est « aucune modification enregistrée dans MIHA depuis le … ».

**Ça me dérange si**
- je ne peux pas dire en une phrase « chiffres au 8 décembre, 57 projets sur 119 budgétés » ;
- le double clic sur « Relire » lance deux lectures, ou laisse l'écran en « Lecture en cours… » ;
- rien ne me dit ce qui a bougé depuis le dernier comité (pour un directeur, c'est la première question après « combien ») ;
- 62 projets sans budget et 49 jamais suivis ne sont visibles qu'en petit, alors qu'ils relativisent tout le reste.

---

## Résumé (5 lignes)

1. Persona TOP (Haute direction, lecture seule, 10 secondes entre deux réunions) : 12 scénarios, de l'ouverture à froid au comité.
2. Lecture et décision : les 10 secondes (1), point B jusqu'au projet et retour (2), revue en comité avec suivant et bornes (3), planning (11), fraîcheur et couverture (12).
3. Pièges d'utilisateur pressé : filtre de phase oublié (4), double clics (3, 5, 12), mauvais clics sur Mettre à jour, Paramètres et Déposer, sur le projet TEST seulement et sans enregistrer (9).
4. Réunion : export « bientôt » et ce que j'emporte à la place (5), montant exact et même chiffre sur tous les écrans (6), projecteur en thème clair (7), clavier seul (8), retrouver un projet par son nom (10).
5. Ce qui me dérangera le plus : un chiffre filtré que je prends pour le groupe, un orange qui accuse un taux, trois écritures d'un même montant, aucun export ni « ce qui a changé ».
