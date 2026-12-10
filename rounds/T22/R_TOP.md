# T22 — Remarques du persona TOP (Haute direction) après les essais

10 décembre 2026. Même lecteur que dans `S_TOP.md` : un membre de la Haute direction qui ouvre le module entre deux réunions et
doit parfois emporter des chiffres en comité. Lu : `JOURNAL.md`, les 16 captures `captures/C01` à `C16`, puis mon `S_TOP.md`.
Je ne compte pas les deux défauts déjà corrigés par l'arbitre (clic sur une ligne d'hôpital, erreur « Char » de C06). Chaque
remarque cite la capture où je la vois. Quand je ne peux pas juger, je le dis.

## 1. Mes scénarios : joués ou non

| # | Scénario | Joué ? | Captures | Ce que j'en retiens |
|---|---|---|---|---|
| 1 | Les 10 secondes à froid | en partie | C01 ; étape 4 : C04, C09 | Arrivée sur Total HELORA lisible (voir §2). Pas d'ouverture depuis le rail, pas de chrono, pas de capture du chargement, pas de survol de Tubize. Étape 4 jouée : le projet TEST entre dans mes totaux (R1). |
| 2 | Point B, un projet, retour | non | (C03, C04) | Aucun point d'attention n'a été ouvert. On voit seulement une vue projet ouverte depuis la liste de Jolimont, avec la flèche « ‹ Jolimont · 26 projets » ; le retour n'est pas capturé. |
| 3 | Revue des 10 projets du point B | non | (C04, C09) | Le compteur existe (« 3 / 26 », puis « 1 / 26 » après l'enregistrement). Suivant, bornes et double clic non essayés. |
| 4 | Filtre oublié | en partie | C03, C12, C13, C15 | Joué avec un filtre d'hôpital (Jolimont) au lieu de la phase Exécution : le filtre suit d'une vue à l'autre (R6). Phase Exécution non essayée. |
| 5 | Exporter pour la réunion | non | (C01, C12, C13) | Bouton « Exporter le classeur · bientôt » visible au pilotage, absent du planning et de la file. Panneau jamais ouvert : je ne peux pas juger son texte. |
| 6 | Montant exact et même chiffre partout | en partie | C02, C03, C15 | 000138 s'écrit « 398 000 € » au pilotage et à l'atlas : réglé pour ce projet. Survol et 000180 non essayés. |
| 7 | Thème clair pour le projecteur | en partie | C14, C15 | Paramètres et pilotage (Jolimont) en clair : lisibles à l'écran. Planning, atlas, point A en clair et maintien après « Relire » non essayés. |
| 8 | Clavier seul | non | — | Rien à juger pour mon parcours (le seul constat clavier du journal concerne le formulaire de l'encodeur). |
| 9 | Mauvais clics | en partie | C04, C05, C09, C14 | Compte de l'arbitre avec droits : « Mettre à jour » visible, formulaire vide qui refuse d'enregistrer, Paramètres avec des boutons « Modifier ». Sortie sans enregistrer, « Déposer », vue en lecture seule : non essayés. |
| 10 | Retrouver un projet cité | en partie | C15, C16 | « CHN reva » trouve un service de Locaux ; « 000151 » ne trouve rien. Cela suffit pour conclure (R4). CORO, 208, Kenedy, urgences : non essayés. |
| 11 | Planning : fin avant l'été, retards | en partie | C12 | Planning de Jolimont seulement. Clic sur les cases du bandeau, fin dépassée et retour par « ‹ Planning » non essayés (R8). |
| 12 | Fraîcheur, couverture, ce qui a changé | en partie | C01, C09 | Sous-titre court, couverture visible en petit, journal par projet. « Relire » en double clic non essayé ; le journal de l'arbitre parle de 20 à 60 s d'attente dans l'aperçu (R9). |

## 2. Ce qui ne me dérange plus (vu sur les captures)

- Test des 10 secondes sur C01 : je retiens 119 projets, A 3 · B 10 · C 3 · D 13, 38,48 M€ de budget, écart net +5,74 M€, chiffres
  au 08/12/2026. Le sous-titre est court (« suivi budgétaire au 08/12/2026 · 70/119 suivis »).
- Plus d'orange sur les taux : la lettre et le nombre sont à côté du nom de l'hôpital (« Jolimont B 5 · D 4 », « Tubize A 1 · D 3 »),
  et la légende tient en une ligne. C'était ma crainte principale.
- Liste d'un hôpital (C03) : les intitulés sont entiers (« Phase suppl : agrandissement urgences Pédia ») et le mur de « non
  renseigné » est remplacé par « budget et engagé non renseignés ».
- « Total HELORA » sur l'atlas aussi (C02) ; même écriture « 398 000 € » de 000138 au pilotage et à l'atlas ; pas de bouton d'export
  dans le planning ni dans la file (C12, C13).
- Un clic de travers sur « Mettre à jour » ne peut rien écrire : « Enregistrer » est grisé et le formulaire dit ce qui manque (C05).

## 3. Ce qui me dérange

### R1 — Le projet d'essai entre dans mes chiffres de groupe
- **Écran** : Pilotage (Total HELORA, bassin, hôpital), Planning, File.
- **Ce que je vois** :
  - Dès que TEST existe : « Toutes 120 », « Faisabilité 27 », Bassin Est 59, Jolimont 26, Total HELORA 120 (C04).
  - Après l'enregistrement : Total HELORA 38,63 M€ 58/120, au lieu de 38,48 M€ 57/119 (C09, contre C01).
  - Le sous-titre du groupe ajoute « mise à jour dans MIHA le 10/12/2026 » (C09), alors que la seule mise à jour est l'essai.
  - Au planning de Jolimont, la première ligne est « TEST MIHA – essai de nuit, à supprimer » (C12).
- **Pourquoi ça me gêne** : si j'ouvre MIHA avant un comité et que l'essai n'a pas été retiré, je cite des chiffres faux. Rien
  sur le total ne dit qu'un des projets est un essai. Le journal, lui, écarte déjà ses « 2 lignes fictives d'essai, exclues »
  (C01) ; les projets non.
- **Gravité** : bloquant tant qu'un projet d'essai existe dans la liste ; à régler avant la mise en service.
- **Proposition** :
  - Une colonne « Donnée fictive » sur les projets, comme au journal. Un projet fictif est exclu de tous les totaux, comptes,
    points, du planning et de la file. Le pied du panneau dit « 1 projet d'essai exclu ».
  - Ou bien faire les essais dans une liste de test, jamais dans « Liste des projets ».
  - Je ne peux pas vérifier depuis les captures que tout revient à 119 projets et 38,48 M€ une fois TEST supprimé : à contrôler.

### R2 — Les seuils de mes alertes et le journal sont modifiables aujourd'hui par tout contributeur du site
- **Écran** : Paramètres (C14), Mise à jour (C05).
- **Ce que je vois** :
  - C14 : « Aujourd'hui : ce groupe n'est pas encore créé : la liste hérite des droits du site masterplan. Toute personne qui peut
    modifier le site peut donc modifier ces réglages. » Il y a un bouton « Modifier » à côté de chaque seuil.
  - C05 : « Journal non protégé : ce compte peut modifier ou supprimer des lignes du journal ».
  - Au pilotage (C01), un point dit « seuil réglable » et la valeur, mais ni qui l'a changé ni quand. C14 dit « 1 diffère de sa
    valeur par défaut », et le pilotage n'en dit rien.
- **Pourquoi ça me gêne** :
  - Les seuils décident de ce qui me remonte en A et en B. Il suffit de passer le seuil B de 10 % à 50 % pour vider le point B, et
    je ne le saurais pas.
  - Le journal est la preuve de qui a changé quel montant. Aujourd'hui, il n'est pas protégé.
  - C14 me cite parmi les « administrateurs prévus » (« la Top direction ») : je ne veux pas non plus pouvoir changer un seuil par
    un clic de travers.
- **Gravité** : bloquant avant l'ouverture de l'appli aux encodeurs et aux lecteurs.
- **Proposition** :
  - Créer le groupe d'administrateurs et le droit « Ajouter et lire » sur le journal avant l'ouverture (tâche déjà prévue).
  - Au pilotage, à côté de chaque point : « seuil 10 % (par défaut) », ou « seuil 50 %, modifié le … », quand il diffère.
  - Pour « Modifier », une confirmation qui dit l'effet (« le point B passera de 10 à n projets »). Je ne peux pas juger si elle
    existe déjà : le bouton n'a pas été cliqué.

### R3 — Une saisie fausse arrive dans mes chiffres sans que rien ne me la signale
- **Écran** : Mise à jour, vue projet, Planning, File.
- **Ce que je vois** :
  - C08 → C09 : l'estimation « 1 234,56 » (des centimes, 1 % du budget de 150 000 €) est acceptée sans réserve. La vue du projet
    affiche « Écart estimation − budget −148 765 € · −99,2 % ».
  - C11 : la fin (31/12/2026) avant le début (01/01/2027) est acceptée (« Prêt à enregistrer »).
  - C12 : le planning dessine ce projet sans alerte.
  - C13 : « C · Donnée à vérifier 0 » à Jolimont. Le point C ne le relève pas.
- **Pourquoi ça me gêne** : l'écart net du groupe (« 11 hausses, 1 baisse ») et le planning sont construits sur ces saisies.
  Une faute de frappe devient une « baisse de 99 % » ou un projet qui finit avant de commencer, et rien ne me remonte comme « à
  vérifier ». Je ne peux pas voir sur les captures si cette baisse est entrée dans l'écart net du panneau : le panneau n'a pas été
  capturé après l'enregistrement.
- **Gravité** : gênant.
- **Proposition** :
  - Refuser une fin antérieure au début.
  - Avant « Enregistrer », un avertissement non bloquant pour une estimation inférieure à 10 % du budget (ou supérieure à 10 fois
    le budget), et pour un montant avec des centimes.
  - Ajouter « dates incohérentes (fin avant début) » au point C, pour que cela arrive dans mes points d'attention.

### R4 — La seule recherche de l'écran ne trouve pas les projets
- **Écran** : en-tête de toutes les vues Projets (zone « Aller à »).
- **Ce que je vois** :
  - C15 : « CHN reva » trouve « SP revalidation · Service », un service de Locaux.
  - C16 : « 000151 » donne « Rien trouvé pour « 000151 » dans les services. Pour chercher aussi dans les noms de locaux, commencez
    par le site ». En plus, l'aide « Entrée : chercher … dans les services de tous les sites » recouvre la barre Planning / File de
    travail.
- **Pourquoi ça me gêne** : en réunion, quelqu'un dit « le 151 ». Je le tape dans la seule zone de recherche, intitulée « Aller
  à », et l'appli me répond que rien n'existe. Sans recherche, il faut savoir que c'est Jolimont, ouvrir Jolimont et défiler
  parmi 26 projets (C15).
- **Gravité** : gênant (c'est le geste de tous les jours).
- **Proposition** :
  - Dans les écrans Projets, chercher d'abord les projets (n°, intitulé, N° FM) : « 000151 · Parking personnel : extension en
    hauteur · Jolimont ». Un clic ouvre la vue du projet.
  - À défaut, sur ces écrans, que le message dise « Cette recherche porte sur les services et les locaux, pas sur les projets ».
  - Corriger le chevauchement de l'aide.

### R5 — Le total que je vais citer ne couvre pas la moitié des projets, et les mots ne le disent pas
- **Écran** : Pilotage, panneau Total HELORA et sous-titre.
- **Ce que je vois** :
  - C01 : « Budget TVAC 38,48 M€ » avec « 57/119 » en petit gris. Dans la colonne des rapports, à droite : « montant de référence
    des rapports ».
  - Sous-titre : « 70/119 suivis ».
- **Pourquoi ça me gêne** :
  - En comité, je dirai « 38 millions de budget pour 119 projets ». C'est faux : 62 projets n'ont pas de budget.
  - « montant de référence des rapports » est un mot de méthode, pas une information pour moi.
  - « 70/119 suivis » se lit vite comme « 49 projets ne sont suivis par personne ».
- **Gravité** : gênant.
- **Proposition** :
  - À la place de « montant de référence des rapports », écrire « pour 57 projets sur 119 · 62 sans budget (voir la file) », au
    même poids que les autres rapports.
  - Dans le sous-titre : « 70 projets sur 119 avec un suivi budgétaire », ou « suivi budgétaire pour 70/119 ».

### R6 — Le filtre d'hôpital me suit d'une vue à l'autre, mais le haut de l'écran ne le nomme pas
- **Écran** : Planning, File (après un clic sur Jolimont au pilotage).
- **Ce que je vois** :
  - C12 et C13 sont filtrés sur Jolimont. Le fil (« Planning ⊢ Jolimont ») et la zone « Hôpital : Jolimont » le disent.
  - Le titre (« Planning des projets », « File de travail ») et le sous-titre (« … 18/26 suivis … ») ne nomment pas Jolimont.
  - La file affiche « Budget à encoder 12 · Aucun suivi 8 · Écarts 6 ».
- **Pourquoi ça me gêne** : c'est le filtre oublié. J'ai cliqué Jolimont au pilotage pour une autre raison, je passe à la file
  et je lis « Écarts 6 » comme un chiffre du groupe. Le fil est en haut à gauche, en petit, et je ne le lis pas.
- **Gravité** : gênant.
- **Proposition** : la portée dans le titre (« File de travail · Jolimont ») ou au début du sous-titre (« Jolimont : 18/26
  suivis »). Je n'ai pas pu juger le filtre de phase (Exécution), non essayé.

### R7 — Dans la barre des vues, l'onglet actif « File de travail » est vide
- **Écran** : File de travail (C13).
- **Ce que je vois** : « Pilotage · Atlas · Planning · [case vide] ». Le libellé de l'onglet actif n'apparaît pas (constat de
  l'arbitre, non corrigé dans le journal).
- **Pourquoi ça me gêne** : je ne sais pas d'un coup d'œil où je suis, et devant un comité, cela ressemble à une appli cassée.
- **Gravité** : gênant (correction simple).
- **Proposition** : rendre le libellé de l'onglet actif lisible, comme « Pilotage » en C01 et « Planning » en C12.

### R8 — Planning de Jolimont : un groupe « Fin en T2 2024 » sans ligne, après 2027, et un bandeau qui change selon l'hôpital
- **Écran** : Planning, Jolimont (C12).
- **Ce que je vois** :
  - Les groupes « Fin d'ici au 31/12/2026 · 1 projet », « Fin en T2 2027 · 4 projets », puis « Fin en T2 2024 · 1 projet », sans
    aucune ligne dessous.
  - Le bandeau n'a que 4 cases : Fin d'ici au 31/12 1, Fin en T2 2027 4, Sans dates 21, « Clôturés depuis peu 0 · 16 clôturés,
    1 daté ». La maquette du groupe en avait 8, et il n'y a pas de case « Fin dépassée ».
- **Pourquoi ça me gêne** :
  - Une fin en T2 2024 est passée. Si le projet est en cours, c'est une « fin dépassée », qui devrait être en tête et dans le
    bandeau. S'il est clôturé, il devrait être avec les clôturés. Ici, il n'est ni l'un ni l'autre, il est en bas et sans ligne :
    je ne peux pas répondre à « y a-t-il un retard à Jolimont ? ».
  - Je ne peux pas savoir, depuis la capture, de quel projet il s'agit.
  - Un bandeau qui perd des cases d'un hôpital à l'autre m'empêche de comparer les hôpitaux.
- **Gravité** : gênant.
- **Proposition** :
  - Des groupes dans l'ordre des dates, le passé d'abord, et chaque groupe qui montre ses lignes.
  - Une fin passée d'un projet en cours toujours rangée dans « Fin dépassée ».
  - Les mêmes cases du bandeau pour tous les hôpitaux, avec 0 quand il n'y a rien.

### R9 — Les temps d'attente : je ne peux pas juger, mais c'est mon premier critère
- **Écran** : tous (arrivée, « Relire », retour depuis Paramètres).
- **Ce que je vois** : rien sur les captures. Le journal de l'arbitre note que le navigateur reste occupé 20 à 60 s après
  « Enregistrer » et « Relire », et en arrivant sur Planning, File ou Pilotage depuis Paramètres. Il précise que c'est dans
  l'aperçu de Studio, et que c'est à mesurer dans l'appli publiée.
- **Pourquoi ça me gêne** : mon usage tient en 10 secondes. Si l'appli publiée met plus de 5 s à afficher Total HELORA, je ne
  l'ouvrirai plus entre deux réunions.
- **Gravité** : bloquant si c'est confirmé dans l'appli publiée ; à mesurer.
- **Proposition** :
  - Mesurer dans l'appli publiée : le temps entre le clic sur Projets dans le rail et les premiers chiffres, et la durée de
    « Relire ».
  - Pendant une relecture, garder les derniers chiffres affichés avec « Liste lue le … », plutôt qu'un écran d'attente.

### R10 — Toujours rien à emporter en comité
- **Écran** : Pilotage, bouton d'export (C01, C03, C04, C09).
- **Ce que je vois** : « Exporter le classeur · bientôt », un bouton qui a la même forme que les boutons actifs. Le panneau n'a
  pas été ouvert pendant l'essai : je ne peux pas juger son texte.
- **Pourquoi ça me gêne** : c'est la seconde moitié de mon usage. Le jour du comité, je repars les mains vides ou avec une capture
  d'écran.
- **Gravité** : gênant (le manque est connu et prévu).
- **Proposition** :
  - En attendant le classeur, que le panneau dise à qui le demander (l'administrateur du module) et sous quel délai.
  - Proposer une vue « à projeter ou imprimer » du panneau Total HELORA (thème clair, date des chiffres et couverture dans
    l'image).
  - Donner au bouton un aspect visiblement indisponible.

### R11 — « Qu'est-ce qui a changé depuis le dernier comité ? » ne se lit que projet par projet
- **Écran** : Pilotage (sous-titre, pied du panneau), vue projet (journal).
- **Ce que je vois** :
  - Dans la vue projet, un journal clair : « Mise à jour du 10/12/2026 à 03:30 · 2 changements », nature, fichier, « Budget TVAC :
    non renseigné → 150 000 € » (C09).
  - Au niveau du groupe, seulement « mise à jour dans MIHA le 10/12/2026 » (C09) et, au pied du panneau, « Aucune modification
    enregistrée dans MIHA à ce jour » (C01).
- **Pourquoi ça me gêne** : pour savoir ce qui a bougé, je devrais ouvrir chaque projet. C'est ma première question après
  « combien ».
- **Gravité** : gênant.
- **Proposition** : une liste « Derniers changements » dans le panneau Total HELORA, ou un onglet de la file « Changé depuis le … »
  avec une date à choisir : projet, champ, avant → après, date. La mention « mise à jour dans MIHA le … » du sous-titre ouvre
  cette liste.

### R12 — Le bouton vert « Mettre à jour » s'impose à quiconque a des droits
- **Écran** : vue projet (C04, C09).
- **Ce que je vois** : avec un compte qui peut écrire (c'est le cas de tout contributeur du site aujourd'hui, et ce sera le cas
  de la Haute direction, administratrice prévue en C14), le bouton le plus visible de la vue projet est « Mettre à jour », en
  vert plein.
- **Pourquoi ça me gêne** : je n'encode jamais, et c'est le bouton qui attire l'œil. Le formulaire protège bien contre une
  écriture par erreur (C05), mais il m'emmène sur un écran qui ne me concerne pas, avec un avertissement orange « Journal non
  protégé ».
- **Gravité** : confort.
- **Proposition** : « Mettre à jour » en bouton principal seulement pour le groupe des encodeurs (suivi budgétaire) ; pour les
  autres comptes qui ont le droit, un bouton secondaire.

### R13 — Le bouton de thème change de nom et de logique
- **Écran** : en-tête (C01 en sombre, C15 en clair).
- **Ce que je vois** : en sombre, le bouton dit « Thème clair » ; en clair, il dit « Vert sombre ». Il nomme le thème que l'on va
  obtenir, avec deux façons de dire différentes. En clair, à l'écran, le pilotage reste lisible et les lettres orange deviennent
  orange foncé (C15). Pour le projecteur, je ne peux pas juger.
- **Pourquoi ça me gêne** : avant de projeter, je ne sais pas si le bouton décrit l'écran actuel ou l'autre.
- **Gravité** : confort.
- **Proposition** : « Passer en clair » et « Passer en sombre ».

## 4. Ce que je ne peux pas juger depuis les captures

- L'export (panneau jamais ouvert), le point B ouvert, la revue suivant / précédent, le survol des montants exacts, le clavier,
  la vue en lecture seule (le compte de l'arbitre a tous les droits) et ce qui s'affiche pendant le chargement.
- La taille réelle des textes : dans l'aperçu de Studio, l'appli est réduite dans la fenêtre (captures 1536 × 777). Je ne sais pas
  si « 57/119 » ou les lignes de règle sous les points se lisent au projecteur.
- Les temps de réponse de l'appli publiée (R9).

## 5. Mes 3 priorités

1. **Des chiffres de groupe qui ne bougent pas pour de faux** (R1, R3) : aucun projet d'essai dans les totaux, et des saisies
   invraisemblables (fin avant début, estimation à 1 % du budget) signalées et remontées au point C.
2. **Verrouiller qui peut changer les seuils et le journal avant d'ouvrir l'appli** (R2), et afficher au pilotage quand un seuil
   n'est pas à sa valeur par défaut.
3. **Retrouver un projet par son numéro ou son nom depuis la zone « Aller à »** (R4) : c'est le geste quotidien en réunion, et
   aujourd'hui il répond « rien trouvé ».
