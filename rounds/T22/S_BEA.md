# T22 — Scénarios du persona BEA (chef du bureau d'études architecture, gestionnaire de projet)

Je suis le chef du bureau d'études architecture d'Helora. Je porte une dizaine de projets, surtout à Kennedy et à Jolimont
(par exemple 000208 « Extension urgences - EXECUTION (tetris) », 000202 « Extension urgences - ETUDES (tetris) », 000210
« Complément urgences (pour prise en charge travaux sous-sols) », 000021 « URGENCES Rénovation », 000155 « Zone guichets :
réorganisation complète », 000148 « Travaux pour service ANAPATH », et 000231 « Phase 2 : Démolition maison/escalier secours »
à Constantinople). Ce que j'attends du module : savoir en une minute où en sont mes projets (phase, dates, échéances, fins
dépassées), corriger moi-même une phase ou une date, et garder la trace de mes avenants avec leur pièce. Je ne suis pas
contrôleur de gestion : les montants, je les touche surtout quand un avenant les change.

Règles que je m'impose pour l'essai :
- Sur un vrai projet, je vais jusqu'au formulaire « Mettre à jour » pour voir ce qu'il propose, je ne tape rien et je termine
  par « Annuler ». Je n'appuie jamais sur « Enregistrer » ailleurs que sur le projet de test.
- Toutes mes écritures se font sur le projet n° TEST « TEST MIHA – essai de nuit, à supprimer ». Chaque motif se termine par
  « (essai BEA) » pour qu'on retrouve mes lignes dans le journal.
- Avant ma première saisie sur TEST, je capture ses valeurs du moment (phase, quatre montants, Début, Fin, journal) : d'autres
  personas (EXP) y écrivent aussi, je pars donc toujours de la « Valeur actuelle » affichée. Mes scénarios supposent que TEST
  est un projet en cours (phase Projet ou Programmation), avec un hôpital, un budget renseigné, et sans Début ni Fin. Si ce
  n'est pas le cas, l'arbitre adapte les valeurs, pas le geste.
- Captures : `BEA_<n>_<étape>.png` (n = numéro du scénario).

Ordre conseillé : S1, S2, S3 (lecture), puis S4 à S9 sur TEST, puis S10, S11 (lecture et clavier), S12 (contrôle final).

---

## S1 · Lundi 8 h : retrouver mes projets, vite

**But** : savoir combien de clics il faut pour arriver sur « mes » projets quand je n'ai que leur numéro ou un mot du titre.

**Étapes**
1. Rail de gauche : icône Projets. J'arrive sur « Pilotage par hôpital ».
2. Champ du haut « Aller à » : je tape « 000208 », Entrée. Puis j'efface et je tape « urgences », Entrée.
3. Tableau de gauche : clic sur « Kennedy ». Je cherche 000208, 000202 et 000210 dans la liste (défilement si besoin).
4. Clic sur 000208 : vue projet. Puis « › » (suivant) deux fois, puis « ‹ » (précédent) deux fois : je dois être revenu sur
   000208.
5. Maladresse : double-clic rapide sur la ligne « Jolimont » du tableau.
6. Clic sur « ‹ Kennedy · 25 projets » (retour) : je reviens à la liste de Kennedy.

**Je m'attends à voir**
- « Aller à » qui trouve un numéro de projet, ou qui dit clairement qu'il ne cherche que les locaux.
- La liste de Kennedy (25 projets), dans l'ordre du cycle, avec mes trois projets lisibles sans confondre ETUDES et EXECUTION.
- Le compteur « n / 25 » qui suit les clics, et le double-clic qui ne fait rien d'autre qu'un simple clic.

**Ça me dérange si**
- Il n'existe aucun moyen de filtrer « mes projets » (aucune colonne chef de projet, aucun favori) : je dois retenir mes numéros.
- « Aller à » ne connaît pas les projets, ou ne dit rien quand il ne trouve rien.
- Les titres coupés (« Extension urgences - EXECUTION (tetr… ») rendent 000202 et 000208 identiques à l'œil.
- Le double-clic ouvre puis ferme, ou ouvre deux fois.

---

## S2 · Mes échéances du trimestre (planning Kennedy, puis Jolimont)

**But** : voir ce qui se termine d'ici fin d'année et au premier trimestre, et préparer ma réunion de coordination.

**Étapes**
1. Barre des vues : « Planning ». Hôpital : « Kennedy ».
2. « Regrouper par » : « Échéance », puis « Hôpital », puis de nouveau « Échéance ».
3. Bandeau : clic sur la case « Fin d'ici au 31/12 » (3 projets attendus à Kennedy : 000081, 000205, 000206).
4. Survol de la barre de 000208, puis de celle de 000202 (même fin 31/03/2027).
5. Hôpital : « Jolimont ». Je lis le bandeau, puis « Afficher la liste » (projets sans dates).
6. Je cherche un moyen d'imprimer ou d'exporter ce planning pour la réunion.

**Je m'attends à voir**
- Une case du bandeau cliquable qui filtre la liste sur ses projets, et un second clic qui retire le filtre.
- Au survol : Début et Fin exacts du projet.
- Pour Jolimont : 4 projets dessinés (000140, 000144, 000148, 000154) et 21 sans dates, listés avec leur phase et leur suivi.

**Ça me dérange si**
- Le bandeau n'est qu'un affichage (clic sans effet).
- Il n'y a que Début et Fin : pas de jalons de phase (fin des études, dépôt du permis, adjudication, ordre de commencer,
  réception provisoire). Je ne peux pas dire si 31/03/2027 est la fin des études (000202) ou des travaux (000208).
- Mon hôpital principal est presque vide (21 sur 25 « non dessinés ») sans qu'un bouton me mène à « poser les dates ».
- Aucune impression ni aucun export du planning (l'export n'existe qu'au pilotage, et « bientôt »).

---

## S3 · Fin dépassée sur 000210 : du planning au formulaire, puis retour (sans rien écrire)

**But** : traiter une alerte « fin dépassée » comme je le ferais vraiment, et vérifier que je reviens là où j'étais.

**Étapes**
1. Planning, « Tous les hôpitaux », « Échéance ». Clic sur la case « Fin dépassée 3 à vérifier ».
2. Clic sur la ligne 000210.
3. Je lis l'onglet « Dates et suivi » (Fin 30/10/2026 en rouge, « Fin dépassée : date à vérifier, ce n'est pas forcément
   un retard »).
4. Clic sur « Mettre à jour ». Je regarde ce qui est déjà choisi (nature, champ Fin) **sans rien taper**.
5. « Annuler ».
6. Dans la vue projet : clic sur « ‹ Planning ». Puis je recommence 2 à 5 et je reviens cette fois par « Planning » de la
   barre des vues.

**Je m'attends à voir**
- Titre « Planning · projet 000210 », fil « Projets ⊢ Planning ⊢ 000210 », « Planning » actif.
- Dans le formulaire : la Fin actuelle 30/10/2026 à côté du champ ; idéalement la nature « Dates du projet » proposée puisque
  je viens d'une fin dépassée.
- Après « Annuler » : retour à la vue de 000210, rien d'écrit (journal 0).
- Après « ‹ Planning » : le même planning, même regroupement, la case « Fin dépassée » toujours active, même position.

**Ça me dérange si**
- Le formulaire ne sait pas pourquoi je viens : je dois tout rechoisir (nature, date de l'événement, motif) pour corriger
  une seule date.
- Je ne peux pas dire « date vérifiée, je la garde » sans inventer un changement : l'alerte restera rouge tant que je ne
  modifie pas la Fin.
- Le rouge « Fin dépassée » s'applique pareil à une fin d'études (000210 est en phase Projet) et à une fin de chantier.
- Le retour perd mes filtres ou me renvoie au pilotage.

---

## S4 · TEST MIHA : poser Début et Fin (saisie normale)

**But** : vérifier le geste que je ferai le plus souvent, et voir où il se répercute.

**Étapes**
1. Je trouve TEST (pilotage, son hôpital, ou planning « Sans dates » puis « Afficher la liste »). Capture `BEA_4_0_avant`.
2. Vue projet, onglet « Dates et suivi » : Début et Fin « non renseignée ».
3. « Mettre à jour ». Nature : « Dates du projet ».
4. Début : « 04/01/2027 ». Fin : « 30/06/2028 ».
5. Date de l'événement : « 09/12/2026 ». Motif : « Planning validé en réunion de coordination du 09/12/2026 (essai BEA) ».
6. Je lis la ligne d'état du bas, puis un seul clic sur « Enregistrer ».
7. Vue projet, onglet « Journal », puis « Dates et suivi ».
8. Planning, sans cliquer sur « Relire », puis après « Relire ».

**Je m'attends à voir**
- En bas avant d'enregistrer : « Prêt à enregistrer » et rien en rouge.
- Journal : un seul bloc, deux lignes (Début non renseignée → 04/01/2027 ; Fin non renseignée → 30/06/2028), nature
  « Dates du projet », date de l'événement, motif, mon nom, l'heure.
- « Dates et suivi » : les deux dates, « Échéance : Fin à venir », « Mise à jour dans MIHA » datée d'aujourd'hui.
- Planning : TEST dessiné dans le groupe « Fin après le 30/06/2027 », « Sans dates » diminué de 1 ; sous-titre « dernière
  mise à jour dans MIHA le 10/12/2026 ».

**Ça me dérange si**
- Je dois taper la date de l'événement même quand c'est aujourd'hui (pas de valeur proposée, pas de calendrier).
- Le journal montre les dates au format « 2027-01-04 ».
- Le planning ne montre TEST qu'après « Relire », sans me le dire.
- Après « Enregistrer », je ne sais pas clairement que c'est écrit (pas de message, ou un message qui disparaît trop vite).

---

## S5 · TEST MIHA : erreurs de dates volontaires

**But** : voir si l'appli m'arrête quand je me trompe, et si elle me dit où.

**Préparation** : « Mettre à jour », nature « Dates du projet », date de l'événement « 10/12/2026 », motif « Essai d'erreurs de
dates (essai BEA) ». Je fais les essais un par un, je capture la ligne d'état après chacun, puis je remets le champ comme avant.

| Essai | Saisie exacte | Ce que j'attends |
|---|---|---|
| a | Fin « 31/06/2028 » (date qui n'existe pas) | « Fin illisible », champ bordé de rouge, « Enregistrer » grisé |
| b | Fin « 30-06-2028 », puis « 30/6/28 », puis « 30.06.2028 » | accepté, ou un message qui dit le format attendu (jj/mm/aaaa) près du champ |
| c | Fin « 30/06/2208 » (faute de frappe sur l'année) | un avertissement « date très éloignée » |
| d | Début « 01/09/2028 » avec la Fin « 30/06/2028 » | blocage « la Fin est avant le Début » |
| e | Fin « vide » | « À savoir : 1 valeur effacée (Fin) », non bloquant |
| f | Date de l'événement « 10/12/2027 » (dans un an) | un avertissement : événement dans le futur |
| g | Fin «   30/06/2028   » (espaces autour) | accepté comme 30/06/2028 |
| h | Fin identique à la valeur actuelle | « au moins un changement » : rien à enregistrer |
| i | Début et Fin corrects, mais nature « Contrôle budgétaire » | « À compléter » : fichier, date du fichier, et la nature demande un montant |

Pour finir : « Annuler », puis onglet « Journal » de TEST : rien de plus qu'après S4.

**Ça me dérange si**
- c ou d passent sans un mot : une fausse date s'affiche ensuite dans le planning de tout le monde.
- Les erreurs ne sont dites qu'en bas, dans une longue phrase rouge, et pas à côté du champ fautif.
- Le message ne dit pas le format attendu.
- « Annuler » écrit quelque chose, ou laisse une ligne en attente.

---

## S6 · TEST MIHA : passage de phase avec sa date (un seul événement réel)

**But** : à l'ordre de commencer, la phase change **et** le Début est fixé le même jour. Je veux le faire en une fois.

**Étapes**
1. « Mettre à jour ». Nature « Changement de phase ». Phase (statut) : de la phase actuelle à la suivante (par exemple
   Projet → Exécution). Début : « 15/01/2027 ». Date de l'événement « 15/01/2027 ». Motif « Ordre de commencer du 15/01/2027
   (essai BEA) ».
2. Je lis la ligne d'état. Si c'est refusé, je retire le Début, j'enregistre la phase seule, puis une deuxième mise à jour
   « Dates du projet » avec Début « 15/01/2027 ».
3. Vue projet : crans de phase, journal (un ou deux blocs), onglet « Dates et suivi ».
4. Retour en arrière : « Mettre à jour », Phase → la phase d'avant (Exécution → Projet), nature « Changement de phase ».
   Je lis, puis « Annuler ».
5. J'ouvre la liste « Phase (statut) » et je lis toutes les valeurs. Je choisis « Annulé » : je lis l'« À savoir », puis
   « Annuler » (je ne l'enregistre pas : TEST doit rester visible pour les autres).

**Je m'attends à voir**
- Soit le passage en une fois, soit un refus qui dit pourquoi et comment faire.
- Les crans à jour partout (pilotage, planning, vue projet) sans « Relire ».
- Pour un retour en arrière : un avertissement (« la phase recule dans le cycle »).
- Pour « Annulé » : « ce projet sortira des projets en cours : ses montants ne compteront plus au pilotage ».

**Ça me dérange si**
- Je dois faire deux enregistrements pour un seul événement (deux blocs, deux motifs).
- Le recul de phase passe sans un mot.
- La vue projet ne dit pas depuis quand le projet est dans sa phase (« la liste ne contient aucune date de phase ») alors que
  je viens de la donner comme date de l'événement.
- La liste mélange des phases et des états (Idée, Annulé, Suspendu) sans les séparer.

---

## S7 · TEST MIHA : un avenant (montants et pièce)

**But** : inscrire un avenant comme je le fais vraiment : le montant change, le motif cite l'avenant, la pièce est jointe.

**Étapes**
1. « Mettre à jour ». Nature « Révision de montant ».
2. Estimation revue : je tape d'abord « 285.000 » (habitude belge, point des milliers). Je lis. Puis « 285 000 ».
3. Engagé : « 37 500,50 ».
4. Date de l'événement « 08/12/2026 ». Motif « Avenant n°1 lot 1 gros œuvre : reprise en sous-œuvre, +35 000 € HTVA
   (essai BEA) ».
5. Zone « Justificatif » : j'essaie de joindre le PDF de l'avenant.
6. « Enregistrer ». Vue projet : « Journal », puis « Justificatifs ».
7. Bouton « Déposer un justificatif », puis « Revenir au projet ».
8. Pilotage, « Total HELORA » : je regarde le pied (« mises à jour de montants sans justificatif ») et les points
   d'attention (TEST passe-t-il au point B si l'estimation dépasse le budget de plus de 10 % ?).

**Je m'attends à voir**
- « 285.000 » refusé avec un message clair, **jamais** lu comme 285 €.
- Un bloc « Révision de montant » de deux lignes, montants en euros entiers (et 37 500,50 € gardé tel quel), mon motif.
- Le dépôt qui dit honnêtement « pas encore disponible » et la mise à jour enregistrée malgré tout.
- Le pied du pilotage qui compte cette mise à jour « sans justificatif ».

**Ça me dérange si**
- Rien ne distingue un avenant d'une autre révision (pas de nature « Avenant », pas de numéro, pas de total des avenants
  face au budget initial).
- Je dois convertir moi-même un avenant HTVA en TVAC (le formulaire ne parle que de TVAC).
- Je ne peux pas joindre la pièce : l'avenant reste « sans justificatif » sans moyen de le rattacher plus tard à ce bloc.
- Le projet de test fait bouger les compteurs du groupe (point B, Total HELORA) pendant l'essai sans être signalé comme essai.

---

## S8 · TEST MIHA : fichier de contrôle, oublis et double clic

**But** : faire un report du contrôle budgétaire en étant pressé et maladroit.

**Étapes**
1. « Mettre à jour ». Nature « Contrôle budgétaire ».
2. Fichier « CB_P1 7 sites_TR 2026 3.xlsx », date du fichier « 01/12/2026 ». Je lis l'alerte de date.
3. Clic sur « Reprendre le suivi » : je regarde ce qu'il remplit (TEST n'a peut-être aucun suivi).
4. Facturé : « 12345,678 » (trois décimales), puis « -1500 », puis « 0 », puis « 12 000 ».
5. Je laisse le motif vide et je clique « Enregistrer ».
6. Je change la nature en « Dates du projet » sans toucher au Facturé, je lis, puis je remets « Contrôle budgétaire » :
   mes saisies sont-elles toujours là ?
7. Motif « Report du contrôle budgétaire de décembre (essai BEA) ». **Double-clic rapide** sur « Enregistrer ».
8. Journal de TEST.

**Je m'attends à voir**
- Date du fichier plus ancienne que le dernier suivi : alerte non bloquante ; « Reprendre le suivi » qui remplit le fichier
  et sa date, ou qui dit qu'il n'y a rien à reprendre.
- « 12345,678 » et « -1500 » : « Facturé illisible » ; « 0 » : 0 € (pas « non renseigné ») ; « 12 000 » accepté.
- Motif vide : « À compléter : motif », rien d'écrit.
- Changement de nature : un message d'incohérence, mes saisies gardées.
- Après le double-clic : **un seul** bloc (une ligne Facturé), pas deux.

**Ça me dérange si**
- Le double-clic écrit deux fois.
- Changer de nature efface ce que j'avais tapé.
- « Reprendre le suivi » ne fait rien de visible.

---

## S9 · Quitter un formulaire en cours (retour arrière, mauvais clics)

**But** : voir ce que deviennent mes saisies quand je pars sans enregistrer, et ce que donnent mes clics de travers.

**Étapes**
1. TEST, « Mettre à jour », nature « Dates du projet », Fin « 31/12/2028 », motif « Abandon volontaire (essai BEA) ».
2. Sans enregistrer : clic sur « Projets » dans le fil d'Ariane.
3. Je reviens sur TEST et je rouvre « Mettre à jour » : les champs sont-ils vides ou encore remplis avec mon abandon ?
4. Même chose en partant par une icône du rail (Locaux), puis par « Revenir au projet » (en haut à droite).
5. Pilotage : clic par erreur sur « Exporter le classeur · bientôt », je lis, je ferme.
6. Clic par erreur sur l'icône Paramètres (en haut à droite) : je lis ce que je peux y faire, puis je reviens.

**Je m'attends à voir**
- Avant de quitter un formulaire rempli : une question « Abandonner les changements ? », ou au moins rien d'écrit.
- Au retour : un formulaire vide (jamais une vieille saisie prête à partir).
- « Revenir au projet » et « Annuler » : le même effet.
- Export : « pas encore disponible », sans rien lancer. Paramètres : lecture seule ou refus clair pour moi.

**Ça me dérange si**
- Je perds une saisie longue sans avertissement.
- Ou l'inverse : mes valeurs abandonnées réapparaissent et je risque de les enregistrer sans le voir.
- Je peux changer un seuil dans les Paramètres sans être administrateur.

---

## S10 · Filtre oublié

**But** : comprendre pourquoi « mon » projet n'apparaît pas, quand j'ai laissé un filtre.

**Étapes**
1. Pilotage : phase « Exécution 49 », puis clic sur « Jolimont ».
2. Barre des vues : « Planning ». Je cherche 000210 (phase Projet).
3. « Atlas », puis « File de travail » : je regarde quels filtres me suivent.
4. Je quitte le module (rail, Locaux) et je reviens dans Projets.
5. Je retire le filtre : combien de clics pour revenir à « Toutes » et « Tous les hôpitaux » ?

**Je m'attends à voir**
- Le filtre de phase et d'hôpital dit clairement sur chaque écran (onglet actif, puce, fil d'Ariane), avec une croix pour
  le retirer.
- Un compte qui dit « 0 projet daté pour ce filtre » plutôt qu'un écran simplement vide.

**Ça me dérange si**
- Le filtre me suit d'un écran à l'autre sans que je le voie, et 000210 « disparaît » sans explication.
- Le retour dans le module garde un filtre de la veille sans le dire.

---

## S11 · Clavier seul, puis thème clair

**But** : travailler sans souris (je suis souvent en réunion, sur un portable), puis vérifier la lisibilité en thème clair.

**Étapes**
1. Planning, « Tous les hôpitaux ». Tab depuis le haut de l'écran : je compte les Tab jusqu'à la case « Fin dépassée »,
   puis jusqu'à la première ligne de projet.
2. Entrée sur la case « Fin dépassée », Tab jusqu'à 000210, Entrée : vue projet.
3. Tab jusqu'à « Mettre à jour »… puis Échap, et je recommence en ouvrant TEST.
4. Sur TEST, dans le formulaire : nature au clavier (flèches ou espace), Tab vers Fin, je tape « 31/12/2028 », Tab vers le
   motif, Tab vers « Annuler », Entrée.
5. Bouton « Thème clair » : je refais un passage sur le planning (fin dépassée, ligne « Aujourd'hui », barres), la vue de
   000210 et le formulaire de TEST avec une erreur (Fin « 31/06/2028 »).

**Je m'attends à voir**
- Un contour de focus visible à chaque étape, dans l'ordre de lecture (haut, filtres, bandeau, lignes, boutons).
- Entrée qui ouvre une ligne, Échap qui ferme ou annule sans rien écrire.
- En thème clair : le rouge de la fin dépassée, l'orange d'« Aujourd'hui » et le rouge d'un champ illisible bien lisibles ;
  « inchangé » en gris clairement différent d'une valeur.

**Ça me dérange si**
- Le focus disparaît ou saute (par exemple derrière la vue projet).
- Il faut traverser toutes les lignes pour atteindre un bouton.
- La nature ne se choisit pas au clavier.
- En thème clair, les textes gris (« non renseignée », « inchangé ») sont trop pâles.

---

## S12 · Contrôle final : le journal de TEST et ce que voient les autres

**But** : relire tout ce que j'ai fait, comme le ferait mon directeur en réunion.

**Étapes**
1. TEST, onglet « Journal » : je lis les blocs de S4, S6, S7, S8 (du plus récent au plus ancien ?).
2. Interrupteur « Afficher la ligne fictive (essai) » : marche, arrêt.
3. Onglet « Dates et suivi » : « Mise à jour dans MIHA ».
4. Pilotage : sous-titre (« dernière mise à jour dans MIHA le … »), puis « Relire » : rien ne doit bouger.
5. Si l'arbitre peut le faire : pendant que mon formulaire est ouvert sur TEST, une autre session modifie TEST ; j'enregistre
   ensuite.

**Je m'attends à voir**
- Un bloc par mise à jour : nature, date de l'événement, fichier s'il y en a un, motif, mon nom, l'heure ; anciennes et
  nouvelles valeurs en format belge (dates jj/mm/aaaa, euros).
- Au conflit : « modifié entre-temps, rien n'est écrit », avec les nouvelles valeurs affichées.

**Ça me dérange si**
- Je ne peux ni filtrer le journal (par nature, par auteur) ni l'exporter pour un compte rendu.
- Le journal ne dit pas quel bloc est l'avenant et quel bloc est un simple report.
- Le conflit écrase en silence la modification de l'autre.

---

## Résumé (5 lignes)
1. Douze scénarios : retrouver mes projets (S1), échéances et planning (S2), fin dépassée de 000210 sans écrire (S3).
2. Sur TEST seulement : dates normales (S4), neuf erreurs de dates volontaires (S5), phase et Début en un seul événement (S6).
3. Avenant avec montant et pièce (S7), contrôle budgétaire pressé avec motif oublié et double clic (S8), abandon et mauvais clics (S9).
4. Filtre oublié (S10), clavier seul et thème clair (S11), relecture du journal et conflit (S12).
5. Mes craintes : pas de « mes projets », pas de jalons de phase, Fin avant Début ou année fausse acceptées, pas de nature « Avenant » ni de pièce jointe.
