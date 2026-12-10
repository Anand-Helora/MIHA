# T22 — Scénarios de l'expert du suivi budgétaire (EXP)

## Qui je suis, ce que je fais du module
Je tiens le fichier de contrôle budgétaire (aujourd'hui « CB_P1 7 sites_TR 2026 3.xlsx », daté du 08/12/2026) et je reporte
ses chiffres dans la « Liste des projets » : Budget TVAC, Estimation revue, Engagé, Facturé. Je change aussi la phase et les dates
quand le gestionnaire me les donne. Une reprise, c'est environ 70 projets d'affilée, site par site, en suivant le N° FM. Mon Excel
affiche les montants avec les centimes, au format belge (« 1.167.650,00 € »).

Ce qui compte pour moi :
- ne pas me tromper de projet ;
- ne confondre ni « non renseigné » et 0 €, ni HTVA et TVAC ;
- prouver d'où vient chaque chiffre : fichier, date, mon nom ;
- ne pas y passer la journée.

J'ai lu les deux propositions T21 (A et B) et regardé les maquettes v2 : pilotage, vue projet 000021, mise à jour, dépôt de
justificatif, file de travail (Budget à encoder, Écarts).

## Conditions de l'essai (pour l'arbitre)
- **Projet de test** : n° TEST, intitulé « TEST MIHA – essai de nuit, à supprimer ». Je suppose qu'il est créé à **Jolimont (CHJ)**,
  en phase **Faisabilité**, avec un N° FM vide, sans montant, sans date et sans suivi. Si l'arbitre l'a créé autrement, garder
  l'ordre des scénarios, adapter les chiffres attendus et le noter dans `JOURNAL.md`.
- **Écritures uniquement sur TEST** : 12 enregistrements dans MIHA, 1 essai refusé (conflit) et 1 modification directe de TEST dans
  SharePoint (scénario 11). Sur 000021 et 000033, j'ouvre seulement le formulaire pour regarder, puis j'annule. **Ne jamais cliquer
  « Enregistrer » sur un vrai projet.**
- **Ordre** : les scénarios se suivent ; chacun part de l'état laissé par le précédent (tableau ci-dessous).
- **Captures** : `EXP_<n>_<étape>.png`. Pour chaque enregistrement, deux captures : le formulaire rempli juste avant « Enregistrer »,
  puis la vue projet (onglet Journal) juste après.
- **Chiffres de départ** (données réelles, à vérifier sur la première capture) :
  - Total HELORA : 119 projets en cours, dont 26 en Faisabilité ; Jolimont : 25 projets.
  - Points d'attention : A 3, B 10, C 2, D 13.
  - File de travail : Budget à encoder 62, Jamais suivi 49, Écarts 12, Sans dates 82.
  - Planning : Fin dépassée 3.

### État attendu de TEST après chaque scénario
| Après | Budget TVAC | Estimation revue | Engagé | Facturé | Phase, dates | Points attendus |
|---|---|---|---|---|---|---|
| départ (2) | non renseigné | non renseigné | non renseigné | non renseigné | Faisabilité, aucune date | aucun |
| 3 | 125 000 | 131 250 | 48 312,40 | 12 090 | idem | aucun (écart +5 %, sous le seuil) |
| 4 | 125 000 | 131 250 | 52 480,15 | 12 090 | idem | aucun |
| 5, erreur | 103 305,79 | 131 250 | 52 480,15 | 12 090 | idem | B |
| 5, corrigé | 125 000 | 131 250 | 52 480,15 | 12 090 | idem | aucun |
| 6 | 0 | 131 250 | 52 480,15 | non renseigné | idem | C (budget à 0 €) |
| 7 | 125 000 | 150 000 | 140 000 | 150 000 | idem | A, B, C |
| 8 | idem | idem | idem | idem | Exécution, du 15/09/2026 au 30/11/2026 | A, B, C ; fin dépassée |
| 10 | idem | idem | 140 000 | 145 000 | idem | A, B, C |
| 11 | idem | idem | 141 000 (139 000 hors MIHA entre-temps) | 145 000 | idem | A, B, C |
| 12 | idem | idem | 141 000 | 146 500 | idem | A, B, C ; puis TEST à la corbeille |

---

## Scénario 1 — Retrouver un projet comme dans mon fichier (lecture seule)
**But** : dans mon Excel, je pars du N° FM ou du n° de projet. Je veux tomber sur la bonne fiche en quelques secondes, même avec un
filtre oublié.

**Étapes**
1. Pilotage par hôpital : cliquer l'onglet de phase « Exécution 49 » et le laisser actif, comme un utilisateur qui l'oublie.
2. Cliquer sur Jolimont et chercher TEST dans la liste de droite. TEST est en Faisabilité : il ne doit pas y être.
3. Dans la barre « Aller à » du haut, taper `TEST`, puis Entrée.
4. Effacer, taper `24/3001202` (N° FM de 000021), puis Entrée.
5. Effacer, taper `21`, puis `000021`.
6. Taper `3001202` : le N° FM sans l'année, comme je le tape souvent.
7. Taper `202622407015` : N° FM long de Kennedy (000208).
8. Revenir à la liste de Jolimont et double-cliquer sur la ligne 000021.
9. Dans la vue de 000021 : « › », puis « ‹ », puis la flèche « ← Jolimont ».

**Je m'attends à voir**
- Étape 2 : le filtre de phase est visible (onglet « Exécution » marqué) et la liste ne montre que l'Exécution.
- Étapes 3 à 7 : la recherche propose le projet (n°, intitulé, hôpital) quel que soit le filtre de phase, et l'ouvre. Elle trouve le
  N° FM court et le long.
- Étape 8 : une seule vue projet s'ouvre.
- Étape 9 : je reviens sur la même ligne de la liste, avec le filtre conservé.

**Ça me dérange si**
- « Aller à » ne cherche que les locaux et pas les projets.
- Le N° FM n'est pas cherchable : c'est ma clé de rapprochement avec le fichier.
- Le filtre oublié cache TEST sans le dire.
- Le double clic ouvre deux fois ou fait autre chose.
- Je perds ma place dans la liste en revenant.

## Scénario 2 — État de départ de TEST et où il apparaît (lecture seule)
**But** : avant de saisir, je photographie le point de départ pour comparer ensuite.

**Étapes**
1. Remettre l'onglet de phase « Toutes ». Ouvrir TEST (par Jolimont ou par la recherche).
2. Dans la vue projet, lire les quatre montants, la ligne des rapports et les onglets Journal, Justificatifs, Dates et suivi.
3. File de travail : chercher TEST dans les onglets « Budget à encoder », « Jamais suivi », « Sans dates » et « FM provisoire ».
4. Pilotage, Total HELORA : relever les comptes.
5. Chercher dans la vue projet où l'on corrige le N° FM (TEST n'en a pas).

**Je m'attends à voir**
- Les quatre montants à « non renseigné » (jamais « 0 € »), les rapports « non calculable », Journal 0, Justificatifs 0.
- Dans « Dates et suivi » : Début et Fin « non renseignée », Suivi budgétaire au « non renseigné », Mise à jour dans MIHA « aucune ».
- Dans la file : Budget à encoder 63, Jamais suivi 50, Sans dates 83 ; « FM non renseigné ».
- Au pilotage : 120 projets en cours, Faisabilité 27, Jolimont 26. Les montants sont inchangés, mais les comptes renseignés passent
  de « /119 » à « /120 » (57/120).

**Ça me dérange si**
- TEST n'apparaît pas au pilotage (site non reconnu).
- Un montant vide est affiché « 0 € ».
- Je ne trouve nulle part où corriger le N° FM. C'est la colonne qui relie MIHA à mon fichier : si elle est fausse ou provisoire, je ne
  peux pas rapprocher.

## Scénario 3 — Reporter un contrôle budgétaire complet (écrit sur TEST, enregistrement 1)
**But** : le geste de chaque reprise, à la souris, en thème sombre.

**Étapes**
1. Vue TEST, puis « Mettre à jour ».
2. Nature : « Contrôle budgétaire ».
3. Fichier de contrôle : `CB_P1 7 sites_TR 2026 3.xlsx`. Date du fichier : `08/12/2026`. Date de l'événement : `10/12/2026`.
4. Budget TVAC `125000` ; Estimation revue `131 250` ; Engagé `48 312,40` ; Facturé `12090`. Phase, Début et Fin : inchangés.
5. Motif : `Report du contrôle budgétaire du 08/12/2026 (essai T22)`.
6. Lire le pied, puis « Enregistrer ».
7. Regarder la vue TEST (montants, rapports, Journal), le pilotage (Jolimont et Total HELORA), puis la file de travail.

**Je m'attends à voir**
- **Avant l'enregistrement** :
  - chaque montant relu à côté de sa case (« 48 312,40 € ») ;
  - pied « Prêt à enregistrer », avec 4 changements ;
  - le rappel du justificatif, sans blocage.
- **Vue TEST après l'enregistrement** :
  - retour sur la vue de TEST, avec un message de réussite ;
  - montants : 125 000 € · 131 250 € · 48 312 € · 12 090 €, et 48 312,40 € au moins au survol ou au journal ;
  - rapports : Engagé / budget 38,6 % ; Facturé / budget 9,7 % ; écart estimation − budget +6 250 € (+5,0 %) ;
  - aucun point d'attention : 5 % est sous le seuil de 10 % ;
  - journal : 4 lignes d'une même mise à jour, avec mon nom, la nature, le fichier, sa date, la date de l'événement, le motif, et
    « non renseigné → 125 000 € », etc.
- **Jolimont** : budget 7,91 M€ 14/26 ; estimation 6,54 M€ 11/26 ; engagé 2,86 M€ 12/26 ; facturé 654 k€ 12/26. L'engagé / budget reste
  à 39,3 %, mais « sur 12 » au lieu de « sur 11 ».
- **Total HELORA** :
  - budget 38,61 M€ 58/120 ; estimation 19,69 M€ 25/120 ; engagé 18,21 M€ 42/120 ; facturé 5,14 M€ 46/120 ;
  - engagement 57,4 % sur 42 ;
  - écart net +5,75 M€ · +61,4 % sur 13 projets, avec 12 hausses (+6,22 M€) ;
  - sous-titre « dernière mise à jour dans MIHA le 10/12/2026 ».
- **File de travail** : Budget à encoder revient à 62 (TEST en sort) ; Écarts passe à 13, TEST en bas avec « écart +6 250 € ».

**Ça me dérange si**
- Les centimes disparaissent sans que rien ne le dise.
- Je dois remplir deux dates (fichier, événement) sans comprendre laquelle compte pour un contrôle budgétaire.
- Après mon report, TEST garde « Suivi budgétaire au : non renseigné » et reste dans « Jamais suivi » (50). Pour moi, c'est faux à
  l'écran : je viens justement de reporter un suivi.
- Il faut cliquer « Relire » pour voir les totaux bouger.
- L'enregistrement me renvoie ailleurs que sur le projet.

## Scénario 4 — Formats copiés d'Excel et saisies fausses (écrit sur TEST, enregistrement 2)
**But** : je copie-colle depuis Excel ou je tape vite. Aucun format ne doit être mal lu en silence.

**Étapes** : mise à jour de TEST, nature « Correction d'encodage », motif `Essai des formats de saisie (T22)`. Dans la case Engagé,
taper les valeurs suivantes l'une après l'autre, en effaçant entre chaque. À chaque fois, capturer le message de la case et le pied.

| | Saisie | Ce que c'est |
|---|---|---|
| a | `52.480,15` | format belge, point des milliers |
| b | `52 480,15 €` | collé d'une cellule Excel (espace insécable, symbole) |
| c | `52480.15` | point décimal, pavé numérique anglais |
| d | `52,480.15` | format anglais |
| e | `5248015` | virgule oubliée |
| f | `-52480,15` | montant négatif |
| g | `52 480,15 EUR` | code de devise |
| h | `abc` | texte |
| i | trois espaces | rien d'utile |
| j | `48312,4` | valeur actuelle, donc pas un changement |
| k | `52.480,15` | valeur finale : « Enregistrer » |

**Je m'attends à voir**
- a, b, g : lus 52 480,15 € et affichés ainsi avant l'enregistrement.
- c, d : lus 52 480,15 € avec l'interprétation écrite, ou refusés comme ambigus ; jamais 5 248 015 ni 52,48 en silence.
- e : accepté, puisque c'est un nombre, mais avec l'ancien et le nouveau montant bien visibles. Idéalement : « À savoir : Engagé
  multiplié par 108 ».
- f : refusé, ou « À savoir : montant négatif ». Chez nous, un engagé négatif ne se voit que pour une note de crédit.
- h, i : « illisible », « Enregistrer » grisé, et le message nomme la case.
- j : « inchangé », sans ligne de journal.
- k : journal « 48 312,40 € → 52 480,15 € » ; la vue affiche 52 480 €.

**Ça me dérange si**
- Un seul de ces formats est mal lu sans message.
- Le message ne dit pas quelle case est en cause.
- La saisie j crée une ligne « 48 312,40 € → 48 312,40 € ».

## Scénario 5 — Erreur HTVA puis correction, au clavier seul, en thème clair (écrit sur TEST, enregistrements 3 et 4)
**But** : l'erreur la plus fréquente chez nous est de reporter le HTVA au lieu du TVAC. Je veux aussi savoir si l'écran se manie
sans souris et se lit en thème clair.

**Étapes**
1. Bouton « Thème clair » en haut à droite. Ensuite, plus de souris jusqu'à la fin de l'étape 6.
2. Vue TEST : Tab jusqu'à « Mettre à jour », puis Entrée.
3. Dans le formulaire, avancer par Tab :
   - nature : choisir « Contrôle budgétaire » avec les flèches et Espace ;
   - fichier `CB_P1 7 sites_TR 2026 3.xlsx`, date du fichier `08/12/2026`, date de l'événement `10/12/2026` ;
   - Budget TVAC `103305,79` (le HTVA de 125 000) ;
   - motif `Report du contrôle budgétaire (essai T22, HTVA par erreur)` ;
   - Tab jusqu'à « Enregistrer », puis Entrée.
4. Lire la vue TEST, puis aller au pilotage et ouvrir le point B, toujours au clavier.
5. Nouvelle mise à jour au clavier : nature « Correction d'encodage », Budget TVAC `125000`, motif
   `Correction : montant HTVA encodé au lieu de TVAC`, puis Enregistrer.
6. Ouvrir le journal de TEST.

**Je m'attends à voir**
- **Clavier et thème clair** :
  - l'ordre de tabulation suit la lecture : nature, fichier, dates, puis les montants dans l'ordre de mon fichier (Budget, Estimation,
    Engagé, Facturé), puis phase, dates, motif, Enregistrer ;
  - le focus reste toujours visible en thème clair ;
  - Entrée dans une case n'enregistre pas.
- **Avant l'enregistrement 3** : « À savoir : budget de référence modifié », avec l'ancien et le nouveau montant
  (125 000 € → 103 305,79 €, soit −17,4 %).
- **Après l'enregistrement 3** :
  - TEST est au point B (estimation 131 250 € au-delà du budget 103 306 € + 10 %), avec « +27 944 € · +27,0 % » ;
  - B passe de 10 à 11, Jolimont de 5 à 6 au point B ;
  - TEST est le dernier de la liste B, puisque c'est la plus petite ampleur.
- **Après la correction** : B revient à 10. Le journal montre 125 000 → 103 305,79 → 125 000 en deux mises à jour séparées, la
  correction avec sa nature et son motif.

**Ça me dérange si**
- Un budget qui baisse de 17 % passe sans aucun « À savoir ». Le rapport 1 / 1,21 est justement le signe du HTVA : MIHA pourrait le
  repérer.
- Le focus disparaît en thème clair, ou part dans le rail ou dans le panneau de gauche.
- Il faut la souris pour les boutons de nature ou la liste de phase.
- Rien ne relie la correction à la ligne fautive dans le journal.
- Le point B reste allumé après la correction, tant qu'on n'a pas cliqué « Relire ».

## Scénario 6 — Vide, 0 € et effacement (écrit sur TEST, enregistrements 5 et 6)
**But** : chez nous, « non renseigné » et 0 € n'ont pas le même sens. On ne doit pas pouvoir les confondre par maladresse.

**Étapes**
1. Mise à jour de TEST, nature « Contrôle budgétaire » (fichier et dates comme au scénario 3). Dans Facturé, taper `12090`, puis tout
   sélectionner et supprimer : la case est vide.
2. Lire ce que disent la case et le pied.
3. Taper `vide` dans Facturé, comme le dit la puce. Lire le pied.
4. Passer la nature à « Correction d'encodage », motif `Facturé repris par erreur : effacé (essai T22)`, puis Enregistrer.
5. Nouvelle mise à jour : nature « Révision de montant », Budget TVAC `0`, motif `Budget remis à 0 € (essai T22)`, puis Enregistrer.
6. Regarder la vue TEST, le point C au pilotage, et les onglets « C · Donnée à vérifier » et « Budget à encoder » de la file.

**Je m'attends à voir**
- Étapes 1 et 2 : une case vidée affiche clairement « inchangé », pas « effacé ».
- Étape 3 : refusé avec la nature « Contrôle budgétaire » (« effacement seulement par Correction d'encodage ou Révision de montant »).
- Étape 4 : « À savoir : 1 valeur effacée (Facturé TVAC) : non renseigné, jamais 0 € » ; journal « 12 090 € → non renseigné ».
- Étapes 5 et 6 :
  - Budget affiché « 0 € » et Facturé « non renseigné » ; Engagé / budget « non calculable » ;
  - TEST au point C, motif « budget à 0 € avec une estimation de 131 250 € » ; ni A ni B, car un budget à 0 € n'est pas comparable ;
    C passe de 2 à 3 ;
  - TEST ne revient pas dans « Budget à encoder » : son budget est renseigné, à 0 ;
  - Jolimont : budget 7,79 M€ 14/26 (0 € compte comme renseigné) ; engagé / budget 39,3 % sur 11.

**Ça me dérange si**
- Vider une case ne fait rien, mais laisse croire que j'ai effacé.
- Il faut connaître le mot « vide » pour effacer : personne ne le devinera.
- 0 est traité comme vide, ou l'inverse.
- TEST apparaît en A et en C pour la même cause.

## Scénario 7 — Faire réagir les points A, B et C (écrit sur TEST, enregistrement 7)
**But** : vérifier qu'une saisie normale allume les bons points, au bon rang, tout de suite.

**Étapes**
1. Mise à jour de TEST, nature « Révision de montant », date de l'événement `10/12/2026`.
2. Budget TVAC `125 000`, Estimation revue `150 000`, Engagé `140 000`, Facturé `150 000`.
3. Motif `Avenant 1 (essai T22) : points A, B, C`, puis Enregistrer.
4. Regarder la vue TEST, puis le panneau Total HELORA, puis ouvrir les points A, B et C l'un après l'autre.

**Je m'attends à voir**
- Vue TEST : « A B C » ; Engagé / budget 112,0 % ; écart +25 000 € (+20,0 %).
- Point A (3 → 4) : TEST est 3e sur 4 avec +15 000 €, après 000199 (+90 502 €) et 000068 (+28 140 €), avant 000234 (+10 812 €).
  Jolimont prend la marque du point A.
- Point B (10 → 11) : TEST est 11e et dernier, avec +25 000 €.
- Point C (toujours 3) : le motif de TEST devient « facturé 150 000 € > engagé 140 000 € » ; l'ancien motif « budget à 0 € » disparaît.

**Ça me dérange si**
- Les comptes ne bougent qu'après « Relire ».
- TEST n'est pas à sa place dans le tri.
- Le formulaire ne me prévient pas, avant l'enregistrement, que ma saisie va allumer trois points. J'aimerais un « À savoir : ce projet
  relèvera des points A, B, C ».

## Scénario 8 — Phase et dates, avec des mauvais clics (écrit sur TEST, enregistrements 8 et 9)
**But** : le gestionnaire m'appelle : « le projet passe en exécution, début le 15/09, fin le 30/11 ». Je veux qu'on ne puisse pas
mélanger ça avec les montants, et que les dates fausses soient refusées.

**Étapes**
1. Mise à jour de TEST, nature « Révision de montant », Engagé `141 000`. Puis, par mauvais clic, choisir la nature « Changement de
   phase ». Lire le pied.
2. Effacer la case Engagé pour qu'elle revienne à « inchangé ». Phase (statut) `Exécution`, motif `Passage en exécution (essai T22)`,
   puis Enregistrer (8).
3. Mise à jour, nature « Dates du projet ». Saisir l'un après l'autre :
   - Début `01/02/2027`, Fin `31/01/2027` (fin avant le début) ;
   - Fin `31/02/2027` ;
   - Fin `2027-03-01` ;
   - Fin `1/3/27` ;
   - enfin Début `15/09/2026`, Fin `30/11/2026`.
   Motif `Dates données par le gestionnaire (essai T22)`, puis Enregistrer (9).
4. Mise à jour, nature « Changement de phase », Phase `Clôturé`. Lire le pied, puis **Annuler** (ne pas enregistrer).
5. Regarder l'onglet « Dates et suivi » de TEST, puis le bandeau du planning (« Fin dépassée »).

**Je m'attends à voir**
- Étape 1 : « À compléter : la nature Changement de phase ne couvre que la phase ». Le montant saisi n'est pas jeté en silence.
- Étape 3 : la fin avant le début est refusée, le 31/02 aussi. `2027-03-01` et `1/3/27` sont soit lus 01/03/2027 et écrits ainsi,
  soit refusés avec le format attendu (jj/mm/aaaa).
- Après l'enregistrement 9 :
  - Début 15/09/2026, Fin 30/11/2026, « Fin dépassée · à vérifier » ;
  - planning : Fin dépassée passe de 3 à 4, avec TEST dans le groupe ; Sans dates repasse de 83 à 82.
- Étape 4 : « À savoir : TEST sortira des projets en cours », affiché avant l'enregistrement.
- Le point D (« En exécution sans aucun montant ») ne s'allume pas, puisque TEST a ses montants.

**Ça me dérange si**
- Changer de nature efface mes saisies sans prévenir.
- Une date impossible est acceptée.
- On peut clôturer sans avertissement.
- La phase change sans que la date du changement soit gardée quelque part.

## Scénario 9 — Fichier de contrôle, pièce et justificatif (sans écriture)
**But** : la preuve. Je veux savoir d'où vient chaque chiffre, et où mettre la pièce.

**Étapes**
1. Mise à jour de TEST, nature « Contrôle budgétaire », puis clic sur « Reprendre le suivi » (TEST n'a aucun suivi).
2. Date du fichier `15/12/2026` (dans le futur), puis `08/12/2025` (un an trop tôt). Date de l'événement `01/12/2026`, avant la date
   du fichier.
3. Fichier `CB_P1 7 sites_TR 2026 3` (sans « .xlsx »), puis fichier vide.
4. Annuler.
5. Ouvrir 000021, puis « Mettre à jour », nature « Contrôle budgétaire », « Reprendre le suivi ». Lire, puis saisir la date du
   fichier `01/12/2026`. **Annuler, ne pas enregistrer.**
6. Vue TEST, « Déposer un justificatif », puis l'onglet « Justificatifs ».

**Je m'attends à voir**
- Étape 1 : « aucun suivi à reprendre pour ce projet », et non des cases remplies de rien.
- Étape 2 : la date future est refusée ou signalée ; 2025 est signalée ; un événement antérieur au fichier est au moins signalé.
- Étape 3 : le nom sans extension est accepté ou signalé ; le fichier vide bloque, pour « Contrôle budgétaire ».
- Étape 5 :
  - les cases se remplissent avec `CB_P1 7 sites_TR 2026 3.xlsx` et `08/12/2026`, et le pied dit que la pièce est reprise du dernier
    suivi ;
  - avec le 01/12 : « Fichier plus ancien que le dernier suivi du projet (08/12/2026) : vérifiez la pièce ».
- Étape 6 : « pas encore disponible », rien n'est déposé, et l'onglet dit où ranger la pièce en attendant.

**Ça me dérange si**
- Je dois retaper ce long nom de fichier pour chaque projet. Une liste des derniers fichiers employés éviterait les fautes de frappe.
- « Reprendre le suivi » remplit la pièce précédente sans prévenir : je risque d'attribuer un chiffre neuf à l'ancien fichier.
- Le formulaire me demande un justificatif que je ne peux déposer nulle part, sans me dire où le mettre en attendant.

## Scénario 10 — Maladresses : mauvais projet, retour, Annuler, double clic (écrit sur TEST, enregistrement 10)
**Étapes**
1. Ouvrir 000021 (vrai projet), « Mettre à jour », Engagé `600 000`. Je m'aperçois que ce n'est pas TEST : clic sur « Revenir au
   projet », en haut à droite. **Ne pas enregistrer.**
2. Rouvrir la mise à jour de 000021 : la case Engagé est-elle encore remplie ? Puis « Annuler ». Vérifier que le journal de 000021
   est à 0.
3. Mise à jour de TEST, nature « Correction d'encodage », Facturé `145 000`, motif `Double clic (essai T22)`. Pendant la saisie du
   motif, cliquer par erreur sur « Projets » dans le fil d'Ariane, puis revenir.
4. Remplir à nouveau si besoin, puis double-cliquer vite sur « Enregistrer ».
5. Appuyer sur Échap dans le formulaire, puis sur Retour arrière en dehors d'une case.
6. Ouvrir le journal de TEST.

**Je m'attends à voir**
- Étape 1 : « 1 changement non enregistré : quitter ? », ou au moins rien d'écrit. Le titre dit en grand « 000021 ».
- Étape 2 : formulaire propre (la saisie est oubliée) ; journal de 000021 à 0.
- Étape 3 : soit on me prévient, soit ma saisie est retrouvée.
- Étape 4 : une seule mise à jour au journal (1 ligne, Facturé 150 000 → 145 000) ; bouton grisé pendant l'écriture.
- Étape 5 : rien ne se passe, ou un retour sans perte.

**Ça me dérange si**
- On peut quitter un formulaire rempli sans avertissement, et je ne sais plus si j'ai enregistré.
- Le double clic crée deux lignes de journal.
- Une valeur tapée sur 000021 réapparaît plus tard.
- Rien ne distingue, dans le formulaire, un vrai projet de TEST (le n° et l'intitulé doivent être impossibles à rater).

## Scénario 11 — Conflit et modification faite hors MIHA (l'arbitre modifie TEST dans SharePoint ; enregistrement 11)
**But** : aujourd'hui, la reprise du fichier se fait hors MIHA. Je veux voir ce que MIHA dit quand la liste a changé derrière moi.

**Étapes**
1. Mise à jour de TEST, nature « Correction d'encodage », Engagé `141 000`, motif `Conflit (essai T22)`. Ne pas encore enregistrer.
2. L'arbitre change l'Engagé de TEST à 139 000 directement dans « Liste des projets » (SharePoint), et le note dans
   `docs/T12_journal_sharepoint.md`.
3. Enregistrer dans MIHA.
4. Regarder la vue TEST.
5. Refaire la mise à jour : Engagé `141 000`, « Correction d'encodage », motif
   `Valeur du fichier de contrôle confirmée (essai T22)`, puis Enregistrer.

**Je m'attends à voir**
- Étape 3 : « rien n'est écrit », avec la valeur trouvée (139 000 €) et la mienne (141 000 €) côte à côte, et ma saisie gardée pour
  réessayer.
- Étape 4 :
  - Engagé 139 000 € ;
  - « À vérifier : Engagé — la liste diffère du dernier changement inscrit au journal » ;
  - au pied du pilotage : « 1 projet dont la liste diffère du journal ».
  La date du suivi n'a pas changé : ce ne doit pas être présenté comme une reprise du fichier de contrôle.
- Étape 5 : journal « 139 000 € → 141 000 € », et l'avertissement « À vérifier » disparaît.

**Ça me dérange si**
- MIHA écrase la valeur faite hors MIHA sans rien dire.
- Le conflit vide mon formulaire.
- Le message ne dit pas quelle valeur est dans la liste maintenant.
- L'avertissement reste après ma correction.

## Scénario 12 — Enchaîner en série, comme un vrai jour de reprise (enregistrement 12 sur TEST ; 000033 et 000021 sans enregistrer)
**But** : mon vrai travail, c'est 70 projets d'affilée. Je compte les clics.

**Étapes**
1. Pilotage, Jolimont, TEST, « Mettre à jour ».
   - Nature « Contrôle budgétaire », fichier `CB_P1 7 sites_TR 2026 4.xlsx`, date du fichier `10/12/2026`, date de l'événement
     `10/12/2026`.
   - Facturé `146 500`, motif `Contrôle budgétaire du 10/12/2026 (essai T22)`, puis Enregistrer.
   - Compter les clics et les saisies depuis le pilotage.
2. Sans repasser par le pilotage, aller au projet suivant de Jolimont dans l'ordre de mon fichier (par exemple 000033), puis
   « Mettre à jour ». La nature, le fichier et les dates de ma mise à jour précédente sont-ils proposés ? **Annuler.**
3. Même chose vers 000021, en passant par la recherche « Aller à » avec son N° FM. **Annuler.**
4. Fin de séance : quand l'arbitre a mis TEST et ses lignes de journal à la corbeille, cliquer « Relire » et capturer le pilotage, la
   file et le planning.

**Je m'attends à voir**
- Étape 1 : au plus 12 gestes (clics et saisies) pour un projet ; Facturé 146 500 € ; TEST toujours au point C (146 500 > 141 000).
- Étapes 2 et 3 : un « projet suivant » depuis la vue ou le formulaire, ou au moins la position dans la liste conservée. La nature, le
  fichier et les dates de ma dernière saisie de la séance sont repris, et je n'ai qu'à les confirmer.
- Étape 4 : retour exact à l'état de départ :
  - 119 projets, Faisabilité 26, Jolimont 25 ;
  - A 3, B 10, C 2, D 13 ;
  - Budget à encoder 62, Jamais suivi 49, Écarts 12, Sans dates 82, Fin dépassée 3 ;
  - « aucune mise à jour dans MIHA ».

**Ça me dérange si**
- Chaque projet coûte plus de 6 clics de navigation, en plus de la saisie.
- Je dois retaper le fichier et les dates à chaque projet : 70 fois le même nom.
- Après « Enregistrer », je suis renvoyé loin de ma liste.
- Il n'existe pas de saisie en série : un tableau de mes projets avec les quatre colonnes, rempli depuis le fichier. C'est ce que
  j'attends le plus : la mise à jour projet par projet ne remplacera pas la reprise du fichier.
- Après la corbeille, il reste une trace de TEST (compte, journal, sous-titre « dernière mise à jour dans MIHA »).

---

## Résumé (5 lignes)
1. Douze scénarios dans l'ordre d'une vraie reprise : retrouver le projet (N° FM, filtre oublié), lire l'état de départ, reporter un contrôle budgétaire, puis le corriger.
2. Écritures seulement sur TEST (12 enregistrements, 1 conflit, 1 modification hors MIHA par l'arbitre) ; 000021 et 000033 ouverts puis annulés.
3. Erreurs volontaires : formats d'Excel (point, virgule, €, négatif, texte), HTVA au lieu du TVAC, case vidée contre « vide » contre 0 €, dates impossibles, nature exclusive, double clic, retour sans enregistrer.
4. Contrôles chiffrés après chaque enregistrement : totaux de Jolimont et du Total HELORA, points A, B et C et leur rang, file de travail, planning, journal (avant → après, nature, fichier, motif), puis retour exact à l'état de départ après la corbeille.
5. Mes craintes : le suivi reporté qui ne met pas à jour « Suivi budgétaire au », le N° FM introuvable ou non modifiable, un justificatif demandé mais impossible à déposer, et l'absence de saisie en série pour mes 70 projets.
