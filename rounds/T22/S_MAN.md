# T22 — Scénarios du persona MAN (Manager, directeur de Département)

Étape 1 de `PERSONAS.md` : ce que je veux faire dans le module Projets de MIHA, dans quel ordre, ce que je m'attends à voir, et
ce qui me ferait dire « ça me dérange ». Lu comme un utilisateur : `T21/A/PROPOSITION.md`, `T21/B/PROPOSITION.md`, maquettes
`v2_*` des deux tables.

## Qui je suis, comment je travaille

- Je suis directeur de Département chez Helora et je suis le **bassin Est** (Jolimont, Lobbes, Nivelles, Tubize). Pendant les
  congés de mon collègue, je reprends aussi le **bassin Ouest** (Kennedy, Constantinople, Warquignies, Labo de Nimy).
- Je n'encode rien : je lis les écarts, les dépassements, les échéances et les projets qui bougent. Quand la Haute direction
  m'appelle (« pourquoi Nivelles a 2,9 M€ d'écart ? »), je dois répondre en une minute, avec un chiffre que je peux répéter.
- Je regarde le module le lundi matin avant la réunion de Département, ou entre deux réunions, sur un portable 1366 × 768.
  En réunion, l'écran passe parfois sur le projecteur (thème clair), et parfois je n'ai pas de souris : seulement le clavier,
  avec l'ordinateur posé sur la table.
- Ce que je sais de mon bassin, d'après le fichier de contrôle du 08/12/2026 :
  - 58 projets en cours ;
  - à Tubize, 000068 dépasse son budget ;
  - à Nivelles, 000180 « Salles CORO » est estimé à 2,94 M€ pour 15 000 € de budget ;
  - à Lobbes, 000165 « URGENCES B0 » est revu à la baisse ;
  - à Jolimont, 000149 (table Rx des Urgences) est engagé à 97 %.

## Mes règles pour l'arbitre

- **Je n'écris rien.** Si un scénario me fait entrer par erreur dans « Mettre à jour », on en sort **sans enregistrer**. Aucune
  écriture sur un vrai projet, et rien dans les Paramètres : on les lit seulement.
- Je regarde le projet « TEST MIHA – essai de nuit, à supprimer » sans le modifier (scénario 4), après le passage d'EXP ou de BEA.
- `[capture]` marque les moments que je veux revoir (nommage `MAN_<n>_<étape>.png`).
- Si l'écran réel ne propose pas ce que je cherche, il faut noter le chemin qu'on a pris à la place : c'est ce chemin-là que je
  veux commenter.

---

## MAN-01 · Lundi 8 h : mon bassin en 30 secondes

**But** : savoir sans rien chercher si mon bassin va bien. Je veux voir combien de projets il compte, combien demandent une
décision, combien d'argent est en jeu, et de quand datent les chiffres.

**Étapes**
1. Ouvrir MIHA et cliquer l'icône Projets du rail (la grue). Ne rien toucher pendant 10 secondes. `[capture]`
2. Dans le tableau de gauche, cliquer la ligne « Bassin Est ». `[capture]`
3. Lire le panneau de droite sans défiler, puis faire défiler la liste jusqu'en bas. `[capture du bas]`
4. Survoler le budget du bassin (« 12,37 M€ ») et le sous-titre.

**Ce que je m'attends à voir**
- À l'arrivée : « Pilotage par hôpital », Total HELORA. En tête, les points d'attention (A 3, B 10, C 2, D 13) et la date du
  suivi (08/12/2026).
- Sur Bassin Est :
  - le titre « Bassin Est » et « 4 hôpitaux · 58 projets en cours » ;
  - les quatre montants (Budget TVAC 12,37 M€ 25/58…) ;
  - **les points d'attention de mon bassin en tête, comme pour le total** : A 1 (Tubize), B 8 (Jolimont 5, Lobbes 1,
    Nivelles 2), C 0, D 9 ;
  - l'écart net du bassin : environ +4,92 M€ sur 9 projets, dont +2,93 M€ pour le seul 000180.
- Le sous-titre ou le panneau donne la date du suivi **pour mon bassin**, et non pour les 119 projets du groupe.
- La liste commence par ce qui demande une décision, ou au moins par l'Exécution. Les intitulés se lisent en entier, au moins
  au survol.

**Ça me dérange si**
- le panneau du bassin n'a pas les points A à D : il faudrait revenir au total, ouvrir chaque point et compter dans le tableau ;
- le sous-titre reste « 119 projets en cours … pour 69 projets » alors que je suis sur Bassin Est ;
- un pourcentage en couleur me fait croire qu'un hôpital entier dépasse (par exemple Kennedy 68,8 % en orange, à cause d'un
  seul projet), alors que Jolimont, avec 5 projets au point B, n'est pas signalé ;
- la liste commence par « Faisabilité · Parking Urgences · non renseigné », et l'Exécution est sous la ligne de flottaison ;
- un intitulé est coupé (« Phase suppl : agrandissement… ») sans aucun moyen d'en lire la fin.

## MAN-02 · Où ça dépasse chez moi (point A), et ce qui va dépasser

**But** : voir les dépassements de mon bassin, et les projets tout près du seuil avant qu'ils ne dépassent.

**Étapes**
1. Pilotage, Total HELORA : cliquer « A · Engagé supérieur au budget ». `[capture]`
2. Dans le tableau de gauche, qui compte alors le point A par hôpital, cliquer « Bassin Est ». Regarder le fil d'Ariane.
   `[capture]`
3. Cliquer la ligne 000068 et lire la vue du projet. `[capture]`
4. Cliquer « ‹ » pour revenir à la liste, puis la croix × du panneau.
5. Cliquer « Jolimont », puis l'en-tête « Engagé / budget » de la liste du panneau : je veux trier par taux. `[capture]`
6. Faire la même chose sur « Nivelles ».

**Ce que je m'attends à voir**
- Étape 2 : le point A **et** le bassin se combinent (« Bassin Est · point A »). Il reste 1 projet : 000068 Tubize « Remise
  aux normes alim. ELEC. QOP », budget 80 000 €, engagé 108 140 €, soit +28 140 € (+35,2 %).
- Étape 3 :
  - le facturé, 80 886 €, au-delà du budget lui aussi ;
  - le suivi au 08/12/2026 et le N° FM 25/22404006 ;
  - une phrase qui dit ce qui est dépassé, et depuis quand (le dernier suivi).
- Étape 4 : « ‹ » me ramène exactement où j'étais (Bassin Est · point A). Ensuite, × ramène au total sans laisser de filtre
  accroché.
- Étapes 5 et 6 : je trouve en haut 000149 Jolimont (engagé à 97,2 %) et 000175 Nivelles (92,7 %), ou j'ai au moins un moyen
  de voir les projets engagés au-delà de 90 %.

**Ça me dérange si**
- cliquer « Bassin Est » retire le point A sans le dire, ou l'inverse ;
- je n'ai aucun moyen de voir les projets entre 90 et 100 %. Le seuil A est « engagé > budget + 0 % » : je ne vois le
  dépassement qu'une fois qu'il est arrivé. Ainsi, 000202 Kennedy, engagé à 100,0 %, n'apparaît nulle part ;
- les en-têtes de colonnes ne trient pas, et rien ne le dit ;
- la vue du projet ne dit pas à qui m'adresser (chef de projet, gestionnaire).

## MAN-03 · Les écarts : vrai dérapage ou donnée à corriger ?

**But** : comprendre les estimations revues au-delà du budget dans mon bassin, retrouver la seule baisse, et savoir qui règle
le seuil.

**Étapes**
1. Total : cliquer « B · Estimation revue au-delà du budget », puis « Bassin Est » (j'attends 8 projets). `[capture]`
2. Cliquer 000180 (Nivelles, « Salles CORO : étude de faisabilité ») et lire les montants, le pourcentage et la phase.
   `[capture]`
3. Cliquer « suivant › » sept fois, jusqu'au dernier projet (8/8), puis « ‹ précédent » une fois. `[capture du 8/8]`
4. Fermer le point (×). Dans le tableau de gauche, cliquer deux fois l'en-tête « Engagé / budget › », jusqu'à « Écart
   estimation ». Lire la ligne Bassin Est et ses hôpitaux. `[capture]`
5. Chercher la baisse de Lobbes : 000165 « URGENCES B0 », budget 1 362 800 €, estimation 892 100 €. D'abord dans le pilotage
   (Lobbes), puis par la barre « File de travail » → onglet « Écarts » → Hôpital « Lobbes ». `[capture]`
6. Cliquer l'icône Paramètres (en haut à droite) et lire le seuil du point B. **Ne rien changer.** Revenir. `[capture]`

**Ce que je m'attends à voir**
- Point B sur Bassin Est : 8 projets triés par ampleur en euros, 000180 en tête avec +2 925 300 €.
- Sur 000180, je comprends tout de suite que 15 000 € est un budget d'étude et 2 940 300 € une estimation de travaux. À défaut,
  je vois au moins que l'écart de 19 502 % est une donnée à vérifier plutôt qu'un dérapage.
- « suivant » va de 1/8 à 8/8 sans sortir de mon filtre (Bassin Est · point B) : jamais vers les 10 projets du groupe.
- La colonne « Écart estimation » donne l'écart net par hôpital en euros :
  - Bassin Est : environ +4,92 M€ ;
  - Jolimont : environ +1,91 M€ ;
  - Lobbes : environ −208 k€ (une baisse et une hausse) ;
  - Nivelles : environ +3,23 M€.
- 000165 est retrouvé, avec « écart −470 700 € », en bas de la liste des écarts.
- Le seuil se lit ; il est en lecture seule pour moi, ou un avertissement dit qu'un changement vaut pour tout le groupe. Le
  panneau dit qui le règle.

**Ça me dérange si**
- « +19 502,0 % » s'affiche comme un chiffre normal, et la phase « Exécution » d'une « étude de faisabilité » ne déclenche
  aucun signal ;
- le pilotage dit « B 10 » et la file dit « Écarts 12 », sans onglet B : je ne sais pas lequel citer en réunion ;
- la baisse n'est visible nulle part dans le pilotage ;
- « suivant » sort de mon bassin ou de mon point ;
- je peux changer le seuil du groupe sans le moindre avertissement, ou au contraire je ne peux même pas le lire.

## MAN-04 · Qu'est-ce qui a bougé depuis lundi dernier ?

**But** : voir les projets qui ont changé (montant, phase, dates) depuis ma dernière réunion, sans ouvrir 58 projets.

**Étapes**
1. Pilotage, Total : lire le pied du panneau (« Aucune modification enregistrée dans MIHA à ce jour… » ou « n mises à jour…
   la dernière le … »), puis cliquer dessus. `[capture]`
2. Sur Bassin Est, chercher une mention du type « modifiés depuis le … ». Puis ouvrir la File de travail et y chercher un onglet
   « Modifiés » ou « Récents ».
3. Ouvrir 000021 (Jolimont), onglet « Journal ». `[capture]`
4. Si EXP ou BEA ont déjà fait leurs saisies sur « TEST MIHA – essai de nuit, à supprimer » et qu'il est encore dans la liste :
   - le retrouver par File de travail → « Tous », et noter dans quel hôpital et quel bassin il est compté ;
   - l'ouvrir, onglet « Journal » : lire l'avant et l'après, la nature, le motif, qui a écrit et quand. `[capture]`
   - revenir au Pilotage : le pied doit dire « n mises à jour enregistrées dans MIHA, la dernière le … ». `[capture]`
5. Après que l'arbitre a remis TEST MIHA à la corbeille : cliquer « Relire » et vérifier que TEST n'est plus compté. Le Total
   doit revenir à 119, et mon bassin à 58 si TEST y était. `[capture]`

**Ce que je m'attends à voir**
- Un seul endroit qui dit « ce qui a changé depuis le … » pour mon périmètre. À défaut, une liste des projets mis à jour dans
  MIHA, triée par date.
- La distinction entre ce qui vient du fichier de contrôle (« suivi au … ») et ce qui a été modifié dans MIHA.
- Le projet de test marqué comme tel sur tous les écrans où il apparaît.

**Ça me dérange si**
- je dois ouvrir les projets un par un pour lire leur journal ;
- rien ne me montre ce qui a changé depuis ma dernière visite ;
- le pied du panneau n'est pas cliquable ;
- TEST MIHA est compté dans un vrai hôpital sans marque visible : mes totaux bougent pendant la nuit sans que je sache pourquoi ;
- « Relire » ne remet pas les totaux à jour.

## MAN-05 · Mes échéances (Planning), puis le bassin Ouest pendant le remplacement

**But** : savoir, bassin par bassin, ce qui finit bientôt et ce qui a dépassé sa date.

**Étapes**
1. Dans la barre des vues, cliquer « Planning ». `[capture]`
2. Dans la liste « Hôpital », choisir la ligne « Bassin Est » (le bassin, pas un hôpital) et lire le bandeau. `[capture]`
3. « Regrouper par » : choisir « Hôpital ».
4. Dans la liste « Hôpital », choisir « Bassin Ouest ». Cliquer la case « Fin dépassée · à vérifier » du bandeau. `[capture]`
5. Cliquer 000210 (Kennedy, « Complément urgences ») et ouvrir l'onglet « Dates et suivi ». `[capture]`
6. Cliquer « ‹ Planning » et vérifier que Bassin Ouest est toujours choisi et le regroupement par hôpital gardé. `[capture]`
7. Cliquer « Pilotage » dans la barre. `[capture]`

**Ce que je m'attends à voir**
- Bassin Est :
  - 9 projets datés sur 58 ;
  - Fin dépassée 0 ; Fin d'ici au 31/12 0 ; Fin en T1 2027 5 ; Fin en T2 2027 4 ;
  - Sans dates 49. Je veux que ces 49 projets sans dates me sautent aux yeux comme un problème de mon bassin.
- Bassin Ouest : 3 fins dépassées (000210 Kennedy au 30/10/2026 ; 000231 et 000103 Constantinople au 01/11/2026). La case du
  bandeau filtre la liste.
- 000210 : de combien de jours la fin est dépassée (41 jours au 10/12), et qui doit vérifier.
- Le retour garde mes choix. « Pilotage » montre le même périmètre (Bassin Ouest), ou me dit clairement que j'en change.

**Ça me dérange si**
- le bassin ne se choisit pas dans le planning et que je dois prendre les hôpitaux un par un ;
- les cases du bandeau ne sont pas cliquables ;
- en ouvrant 000210 depuis le planning, je tombe sur le tableau des montants du pilotage à gauche, et je ne sais plus où je suis ;
- « date à vérifier » ne dit ni qui doit vérifier ni depuis combien de jours ;
- le retour remet « Tous les hôpitaux » ou le regroupement par échéance.

## MAN-06 · Le filtre oublié

**But** : vérifier qu'un filtre posé sur un écran ne me trompe pas sur l'écran suivant.

**Étapes**
1. Pilotage : cliquer « Tubize », puis l'onglet de phase « Exécution ». `[capture]`
2. Dans la barre, aller sur « Atlas » `[capture]`, puis « Planning » `[capture]`, puis « File de travail » `[capture]`. Sur
   chaque écran, lire le fil d'Ariane, le sous-titre et le compte.
3. Revenir au « Pilotage » et cliquer « Total HELORA » dans le tableau. Regarder si l'onglet « Exécution » est encore actif.
   `[capture]`
4. Pilotage : ouvrir le point « D · En exécution sans aucun montant ». Aller sur « File de travail », puis « Planning »
   `[capture]`, et y chercher le point D. S'il y a une puce avec ×, cliquer la croix. Revenir au Pilotage. `[capture]`

**Ce que je m'attends à voir**
- Tubize · Exécution donne 4 projets sur les quatre écrans, avec le même nombre et les mêmes mots.
- Le filtre est visible en haut de chaque écran (fil, puce), et un seul clic le retire en entier.
- Le point D suit d'un écran à l'autre de façon visible, ou il est clairement retiré. La croix le retire partout.

**Ça me dérange si**
- un filtre suit sans se montrer, et je lis « 4 projets » en croyant voir tout le groupe ;
- le même filtre donne des comptes différents selon l'écran ;
- la phase reste sur « Exécution » quand je reviens sur Total HELORA, sans que je le voie ;
- la file n'a pas d'onglet D, et le filtre D y disparaît ou y reste invisible.

## MAN-07 · Double clic, mauvais clic, et sortie sans rien écrire

**But** : un utilisateur pressé ne doit rien casser ni rien écrire.

**Étapes**
1. Pilotage, Total : double-cliquer vite sur « Jolimont » `[capture]`, puis sur la ligne « B » des points d'attention.
   `[capture]`
2. Atlas : cliquer deux fois la bulle « CHJ ». `[capture]`
3. Pilotage → Jolimont : double-cliquer sur 000021. `[capture]`
4. Dans la vue de 000021, cliquer « Mettre à jour » par erreur. `[capture]` Taper par maladresse `1,2 M` dans « Engagé » si le
   champ est là. **Ne rien enregistrer.** Sortir par « Annuler », par le retour, ou par « Projets » dans le fil. `[capture]`
   Si l'arbitre préfère ne pas ouvrir le formulaire d'un vrai projet, faire cette étape sur TEST MIHA, toujours sans enregistrer.
5. Vérifier dans la vue de 000021 : Journal 0, Engagé toujours à 595 226 €, « Mise à jour dans MIHA : aucune ».
6. Cliquer « Déposer un justificatif » par erreur, lire, fermer. Cliquer deux fois « Exporter le classeur · bientôt », puis
   fermer le panneau avec Échap, puis avec ×.

**Ce que je m'attends à voir**
- Un double clic agit comme un clic : rien ne s'ouvre en double, rien ne revient au total. Dans le pilotage, le second clic
  n'annule pas le premier. Le comportement est le même que dans l'atlas ; s'il diffère, l'écran le dit (« un second clic
  retire le filtre »).
- En sortant de « Mettre à jour » sans enregistrer :
  - rien n'est écrit ;
  - si j'ai tapé quelque chose, un avertissement le dit (« vos saisies ne sont pas enregistrées ») ;
  - je reviens sur 000021 avec mon filtre Jolimont.
- Avec un compte qui n'a pas le droit d'écrire (mon vrai compte), « Mettre à jour » n'est pas proposé, et la vue dit pourquoi
  en une ligne.

**Ça me dérange si**
- un double clic ouvre puis referme, ou remet le Total ;
- « Annuler » me renvoie au pilotage Total et je perds mon contexte ;
- `1,2 M` est accepté en silence (comme 1,2 € ou 1 200 000 €) sans que je l'aie validé ;
- le panneau d'export ne se ferme pas avec Échap.

## MAN-08 · Retrouver vite un projet dont on me parle

**But** : la Haute direction me cite « le dossier CORO de Nivelles » ou « le 180 ». Je dois l'ouvrir en 10 secondes.

**Étapes**
1. Depuis le Pilotage, taper `000180` dans la recherche du bandeau « Aller à », puis Entrée. `[capture]`
2. Effacer, taper `CORO`, Entrée. `[capture]`
3. Effacer, taper `00018O` (faute de frappe : la lettre O à la fin), Entrée. `[capture]`
4. Effacer, taper `ascenseurs jolimont`, Entrée.
5. Chercher une zone de recherche dans le module Projets lui-même (pilotage, atlas, file). S'il n'y en a pas, prendre le chemin
   le plus court jusqu'à 000180 sans recherche, et noter le nombre de clics. `[capture]`

**Ce que je m'attends à voir**
- Le projet se trouve par son numéro ou par un mot de l'intitulé, et s'ouvre sur sa vue.
- La faute de frappe donne « aucun projet 00018O », et si possible une proposition (« 000180 ? »).
- `ascenseurs jolimont` trouve 000194 « Remplacement de 4 ascenseurs… ».

**Ça me dérange si**
- « Aller à » ne connaît que les locaux et ne répond rien à un numéro de projet ;
- le module Projets n'a aucune recherche ;
- il faut plus de 3 clics pour ouvrir un projet dont je connais le numéro.

## MAN-09 · Lobbes ne me dit rien : qu'est-ce qui manque, et à qui le demander ?

**But** : Lobbes affiche « non calculable ». Je veux savoir ce qui manque et qui doit le remplir.

**Étapes**
1. Pilotage : cliquer « Lobbes ». `[capture]`
2. File de travail : dans la liste « Hôpital », choisir « Lobbes ». Ouvrir les onglets « Budget à encoder » `[capture]`,
   « Jamais suivi » et « Sans dates ».
3. Pilotage → point D → Lobbes (2 projets). Ouvrir 000035 « Masterplan Lobbes 2021 Ph.I : HDJ Onco… », en Exécution.
   `[capture]`
4. Chercher un moyen de transmettre à Lobbes la liste de ce qui manque (export, copie, impression).

**Ce que je m'attends à voir**
- Une phrase qui résume Lobbes : « 13 projets, 3 budgets renseignés, aucun engagé, 8 jamais suivis ».
- La liste de ce qui manque.
- Le nom, ou au moins le rôle, de qui doit compléter.
- Un moyen d'envoyer cette liste.

**Ça me dérange si**
- « non calculable » s'affiche partout sans aucune étape suivante ;
- aucun responsable n'est nommé ;
- je ne peux pas exporter la liste d'un seul hôpital ;
- un masterplan en Exécution sans aucun montant ne ressort pas plus qu'une borne électrique.

## MAN-10 · Préparer la réunion de Département : projecteur (thème clair) et export

**But** : montrer mon bassin à l'équipe sur le projecteur, et repartir avec un document.

**Étapes**
1. Pilotage → Bassin Est, puis cliquer « Thème clair ». `[capture]` Lire de loin, comme sur le projecteur : Tubize, les lettres
   A et B, les « non renseigné » en gris.
2. Ouvrir le point B en thème clair. `[capture]`
3. Cliquer « Exporter le classeur · bientôt ». `[capture]` Lire, puis fermer.
4. Chercher un moyen d'obtenir mon bassin seul (export filtré, impression de l'écran).
5. Revenir en « Vert sombre » et vérifier que Bassin Est et le point B sont toujours posés. `[capture]`

**Ce que je m'attends à voir**
- Le thème clair est lisible : bons contrastes, et les marques A et B se voient sans compter sur la seule couleur.
- Le message d'export est clair et dit quand l'export sera disponible. Idéalement, je peux « exporter Bassin Est ».
- Changer de thème ne touche pas à mes filtres.

**Ça me dérange si**
- l'export ne se fait que « pour tout le groupe » ;
- « à votre nom » ne dit pas où je retrouverai le fichier ;
- le gris est trop pâle en thème clair ;
- je perds mon filtre en changeant de thème ;
- je n'ai rien à imprimer.

## MAN-11 · Clavier seul (ordinateur posé sur la table)

**But** : piloter sans souris.

**Étapes** (au départ : Total HELORA, focus dans la page)
1. Appuyer sur Tab jusqu'au tableau des hôpitaux, en comptant les Tab. `[capture du focus]`
2. Aller sur « Bassin Est » (flèches ou Tab), puis Entrée. `[capture]`
3. Tab jusqu'à la liste du panneau, puis Entrée sur 000021 ou sur le premier projet. `[capture]`
4. Tab jusqu'à « suivant › », Entrée deux fois. Puis Échap (ou Tab jusqu'à « ‹ » et Entrée) pour revenir à la liste.
   `[capture : où est le focus ?]`
5. Tab jusqu'à « Planning » dans la barre, Entrée. Tab jusqu'à la liste « Hôpital », Entrée, flèche bas jusqu'à « Kennedy »,
   Entrée. `[capture]`
6. Maj+Tab pour revenir trois crans en arrière.

**Ce que je m'attends à voir**
- Le focus est visible partout, avec le même cadre que sur Kennedy dans les maquettes.
- L'ordre est logique : haut de page, filtres, tableau, panneau, pied.
- Entrée ouvre, Échap ferme une liste ou un panneau.
- Après la fermeture d'un projet, le focus revient sur la ligne d'où je venais.
- La liste « Hôpital » se parcourt aux flèches.

**Ça me dérange si**
- le focus est invisible, ou passe par des contrôles cachés ;
- il faut plus de 15 Tab pour atteindre le tableau ;
- la liste « Hôpital » est inutilisable au clavier ;
- Échap ne fait rien ;
- le focus repart en haut de la page après chaque action.

## MAN-12 · Les chiffres disent-ils la même chose partout ? (avant de répondre à la Haute direction)

**But** : quand je cite un chiffre, il doit être le même sur tous les écrans.

**Étapes**
1. Regarder Jolimont dans les quatre vues :
   - Pilotage : 25 projets, Budget 7,79 M€ 13/25, B 5 `[capture]` ;
   - Atlas : bulle CHJ `[capture]` ;
   - Planning : Hôpital = Jolimont `[capture]` ;
   - File de travail : Hôpital = Jolimont, onglets « Tous » et « Écarts » `[capture]`.
2. Lire l'écart de 000180 dans le point B du Pilotage, le point B de l'Atlas et l'onglet « Écarts » de la File. `[captures]`
3. Noter « Liste lue le … » sur chaque écran. Sur l'Atlas, cliquer « Relire », puis revenir sur Pilotage et Planning : l'heure
   a-t-elle changé ? `[capture]`
4. Noter le nom du total sur chaque écran (« Total HELORA », « Tous les hôpitaux »…).

**Ce que je m'attends à voir**
- Jolimont : 25 projets partout et B 5 partout (avec 5 écarts pour Jolimont dans la file).
- 000180 écrit de la même façon partout : +2 925 300 €.
- Une seule heure de lecture pour toute l'appli après « Relire ».
- Un seul nom pour le total.

**Ça me dérange si**
- je lis « +2,93 M€ » sur un écran et « +2 925 300 € » sur l'autre ;
- un écran dit « Liste lue le … 23:30 » et un autre « 23:40 » ;
- le total s'appelle « Tous les hôpitaux » ici et « Total HELORA » là ;
- un compte change d'un écran à l'autre sans explication.

---

## Résumé (5 lignes)

1. MAN est directeur de Département. Il suit le bassin Est, et le bassin Ouest pendant un remplacement. Il lit et n'encode pas,
   sur un portable 1366 × 768, parfois sur le projecteur, parfois au clavier seul.
2. 12 scénarios : le bassin en 30 s, les dépassements et presque-dépassements (A), les écarts et la baisse (B), ce qui a bougé,
   les échéances, le filtre oublié, les maladresses, la recherche, les manques de Lobbes, la réunion, le clavier, la cohérence.
3. Ce que j'attends : les points A à D par bassin, l'écart en euros d'abord, une vue « ce qui a changé depuis … », le bassin
   choisissable partout et un filtre toujours visible.
4. Ce qui me dérangerait le plus : un filtre qui suit sans se montrer, un chiffre écrit autrement d'un écran à l'autre, aucune
   recherche de projet, aucun responsable nommé, un export pour le groupe entier seulement.
5. Je n'écris rien : on sort de « Mettre à jour » sans enregistrer, TEST MIHA est seulement regardé, les Paramètres seulement lus.
