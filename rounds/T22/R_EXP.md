# T22 — Remarques de l'expert du suivi budgétaire (EXP) sur les essais de la nuit

Je suis l'encodeur qui reporte le fichier de contrôle budgétaire dans MIHA. J'ai lu `JOURNAL.md`, regardé les captures C01 à C16
et relu mes scénarios (`S_EXP.md`). Je ne compte pas les deux défauts déjà corrigés par l'arbitre (clic sur une ligne d'hôpital,
erreur « Char ») : je n'en vois plus d'effet sur les captures prises après la correction (C03, C07).

## 1. Mes scénarios : joués ou non

| # | Scénario | Joué ? | Captures | Ce que j'en retiens |
|---|---|---|---|---|
| 1 | Retrouver un projet (n°, N° FM, filtre oublié) | en partie | C15, C16 ; C03-C04 (ouverture par la liste de Jolimont) | La recherche ne trouve pas un n° de projet. Recherche par N° FM, filtre oublié, double clic, « ‹ › » : non joués. |
| 2 | État de départ de TEST | oui, presque tout | C04, C05 | « non renseigné » partout, Journal 0, 120 projets, Faisabilité 27, Jolimont 26, 57/120. Le formulaire n'a pas de case N° FM. File de départ non capturée. |
| 3 | Report d'un contrôle budgétaire | en partie | C08, C09, C15 | Joué en « Révision de montant » et non en « Contrôle budgétaire », avec 2 montants (150 000 ; 1 234,56). Engagé et Facturé non saisis. |
| 4 | Formats copiés d'Excel, saisies fausses | en partie | C07, C08 | « abc », « -5 », « 150 000 », « 1 234,56 ». Point des milliers, point décimal, « € », « EUR », valeur inchangée : non joués. |
| 5 | Erreur HTVA, clavier seul, thème clair | non | (C10 : ordre de tabulation ; C14-C16 : thème clair hors formulaire) | Le formulaire en thème clair n'est pas capturé, la saisie au clavier seul n'est pas jouée. |
| 6 | Vide, 0 €, effacement | non | — | — |
| 7 | Points A, B, C sur TEST | non | (C09 : aucun point, l'estimation est sous le budget) | — |
| 8 | Phase et dates | en partie | C07, C10, C11, C12, C13 | Nature exclusive refusée, 31/02 refusé, fin avant début **acceptée**. Clôture et formats de date (ISO, court) : non joués. |
| 9 | Fichier, pièce, justificatif | très peu | C05, C09 | Encadré « dépôt pas encore disponible » et « sans justificatif » au journal. Je ne vois pas de lien « Reprendre le suivi » sur TEST, qui n'a aucun suivi. Pas d'essai sur 000021. |
| 10 | Maladresses (Annuler, retour, double clic) | non | — | — |
| 11 | Conflit, modification hors MIHA | non | — | — |
| 12 | Enchaîner en série | non | (JOURNAL : environ 40 s après « Enregistrer » ; C04 → C09 : TEST passe de 3/26 à 1/26) | Retour à l'état de départ après la corbeille : non capturé. |

**Ce qui va bien et que je ne veux pas perdre** :
- Les totaux suivent ma saisie, juste à l'euro. J'ai recalculé :
  - Jolimont : 7,79 M€ 13/26 avant, 7,94 M€ 14/26 après ; estimation 6,41 M€ 11/26 ;
  - Bassin Est : 12,52 M€ 26/59 ;
  - Total HELORA : 38,63 M€ 58/120 ;
  - écart du projet : −148 765 € · −99,2 %.
- « non renseigné » reste distinct partout.
- Le journal donne une ligne par champ, avec la nature, mon nom et le fichier, et le message vert confirme l'écriture.
- Le refus d'une nature qui ne couvre pas tous les champs changés est clair (C10).

## 2. Ce qui me dérange

### 1. La recherche « Aller à » ne trouve pas les projets
- **Écran** : en-tête de tous les écrans Projets (pilotage, planning, file).
- **Ce que je vois** :
  - C16 : « 000151 » donne « Rien trouvé pour « 000151 » dans les services. Pour chercher aussi dans les noms de locaux, commencez par
    le site… », alors que 000151 est à l'écran dans la liste de Jolimont, juste en dessous.
  - C15 : « CHN reva » donne un service de Locaux.
  - L'aide « Entrée : chercher … dans les services de tous les sites » recouvre la barre Pilotage / Atlas / Planning.
- **Pourquoi ça me gêne** :
  - Une reprise part toujours du n° ou du N° FM écrit dans mon fichier. Sans recherche, je dois savoir à quel hôpital appartient le
    projet, l'ouvrir, puis parcourir jusqu'à 26 lignes, et cela 70 fois.
  - C'est la seule case de recherche de l'écran : je l'essaierai d'abord, et elle me répond « rien ».
- **Gravité** : gênant. C'est le geste le plus coûteux d'une reprise.
- **Proposition** :
  - Sur les écrans Projets, la recherche cherche d'abord dans les projets :
    - par n°, avec ou sans zéros (« 151 » trouve 000151) ;
    - par N° FM, complet (« 24/3001202 ») ou partiel (« 3001202 ») ;
    - par mot de l'intitulé.
  - Une ligne de résultat donne « 000151 · Parking personnel : extension en hauteur · Jolimont · Programmation », et Entrée ouvre la vue
    projet. Les résultats de Locaux viennent ensuite, dans un second groupe.
  - L'aide ne doit plus recouvrir la barre.

### 2. Les centimes disparaissent, y compris dans le journal
- **Écran** : mise à jour, vue projet, onglet Journal.
- **Ce que je vois** :
  - C08 : j'ai saisi « 1 234,56 » dans Estimation revue.
  - C09 : la vue affiche « 1 235 € » et le journal « Estimation revue TVAC : non renseigné → 1 235 € ».
  - D'après `JOURNAL.md`, la liste garde 1234.56, et la ligne de journal SharePoint est écrite « 1234.56 » brut, alors que les lignes
    fictives sont écrites « 210 000 € ».
- **Pourquoi ça me gêne** :
  - Mon fichier de contrôle a des centimes, et le journal est ma preuve.
  - Avec « 1 235 € », je ne peux plus dire si j'ai tapé 1 234,56 ou 1 235 : le rapprochement au centime avec l'Excel est impossible.
  - La vue affiche une valeur qui n'est pas celle de la liste.
  - Avec deux formats dans la même colonne du journal SharePoint, un filtre ou un export de ce journal sera faux.
- **Gravité** : gênant.
- **Proposition** :
  - Garder les euros entiers dans les listes et les agrégats.
  - Dans les quatre cases de la vue projet et dans le journal, écrire le montant exact quand il a des centimes (« 1 234,56 € »).
  - Dans le formulaire, relire chaque montant sous sa case avant l'enregistrement (« lu : 1 234,56 € »).
  - Dans le journal SharePoint, un seul format pour « Ancienne valeur » et « Nouvelle valeur », lignes fictives comprises.

### 3. Une estimation à −99 % du budget passe sans un mot, et le « À savoir » ne dit pas le résultat
- **Écran** : mise à jour.
- **Ce que je vois** :
  - C08 : Budget 150 000, Estimation 1 234,56, puis « 2 changements · 2 lignes de journal · Prêt à enregistrer. À savoir : budget de
    référence modifié : les points A et B de ce projet seront recalculés. »
  - C09, après l'enregistrement : « Écart estimation − budget −148 765 € · −99,2 % », sans aucun signal.
- **Pourquoi ça me gêne** :
  - Une estimation à 0,8 % du budget, c'est presque toujours une faute de frappe (chiffres oubliés, mauvaise colonne copiée).
  - Le « À savoir » me dit que des points « seront recalculés », mais pas ce qui va se passer. Je veux voir, avant d'enregistrer, chaque
    ancien → nouveau et l'effet sur le projet.
- **Gravité** : gênant.
- **Proposition** :
  - Avant « Enregistrer », un récapitulatif d'une ligne par champ : « Budget TVAC : non renseigné → 150 000 € ; Estimation revue : non
    renseigné → 1 234,56 € (−99,2 % du budget) ».
  - Un « À savoir » non bloquant quand l'écart dépasse un seuil des Paramètres (par exemple 50 %, dans un sens ou dans l'autre) :
    « estimation très inférieure au budget : vérifiez la saisie ».
  - Remplacer « seront recalculés » par le résultat : « ce projet relèvera du point B » ou « aucun point d'attention ».

### 4. Une fin avant le début est acceptée, puis dessinée au planning sans alerte
- **Écran** : mise à jour (nature « Dates du projet »), planning, file de travail.
- **Ce que je vois** :
  - C11 : Début 01/01/2027, Fin 31/12/2026, puis « Prêt à enregistrer ». C'est enregistré.
  - C12 : TEST est rangé dans « Fin d'ici au 31/12/2026 », avec un repère dessiné fin 2026 et aucune alerte.
  - C13 et `JOURNAL.md` : le point C ne le signale pas.
- **Pourquoi ça me gêne** :
  - C'est la faute de frappe type (année inversée).
  - Une fois enregistrée, plus rien ne la montre : le planning annonce une échéance fausse aux managers, et je ne la retrouverai que
    par hasard.
- **Gravité** : bloquant avant l'ouverture aux encodeurs (une donnée impossible est écrite en silence).
- **Proposition** :
  - Refuser dans le formulaire : « Fin (31/12/2026) avant le Début (01/01/2027) ».
  - Le contrôle vaut aussi quand je ne change qu'une des deux dates : comparer avec la valeur actuelle de l'autre.
  - Pour les données déjà présentes, ajouter « fin avant début » au point C (donnée à vérifier).

### 5. Les messages d'erreur ne disent pas quoi corriger
- **Écran** : mise à jour.
- **Ce que je vois** (C07) :
  - « -5 » donne « Estimation revue TVAC illisible » ;
  - 31/02/2026 est seulement rangé dans « À compléter : date de l'événement (jj/mm/aaaa) », comme si la case était vide ;
  - « au moins un changement » est demandé alors que j'ai tapé deux valeurs ;
  - tout tient dans une seule phrase rouge, qui mêle ce qui manque et ce qui est faux ;
  - le message dit « Estimation revue TVAC », la case dit « Estimation revue ».
- **Pourquoi ça me gêne** :
  - « illisible » pour un nombre négatif me fera essayer d'autres séparateurs, alors que c'est le signe qui pose problème.
  - Pour une date impossible, je chercherai un problème de format.
  - Je perds du temps à deviner, à chaque projet.
- **Gravité** : gênant.
- **Proposition** :
  - Un message par case, à côté de la case : « montant négatif : non accepté » (ou « à confirmer », si une note de crédit doit
    pouvoir passer : à décider), « 31/02/2026 : date impossible ».
  - Séparer « À compléter » (ce qui manque) et « À corriger » (ce qui est faux).
  - « au moins un changement » seulement si toutes les cases sont « inchangé ».
  - Les mêmes libellés que les cases.

### 6. Le N° FM ne se corrige pas dans MIHA, et il est « non renseigné (provisoire) »
- **Écran** : vue projet, mise à jour.
- **Ce que je vois** :
  - C04 : « N° FM non renseigné » avec le badge « provisoire ».
  - C05 : « N° FM non renseigné (provisoire) » à gauche. Le formulaire n'a que les quatre montants, la phase, le début et la fin.
  - C13 : 10 projets de Jolimont en « FM provisoire ».
- **Pourquoi ça me gêne** :
  - Le N° FM est ma clé entre le fichier de contrôle et MIHA.
  - Quand la Finance attribue un N° FM, je ne peux pas l'inscrire dans MIHA avec une ligne de journal : je dois passer par SharePoint,
    hors journal.
  - « non renseigné » et « provisoire » ensemble se contredisent : je ne sais pas si le numéro existe.
- **Gravité** : gênant.
- **Proposition** :
  - Ajouter le N° FM au formulaire, journalisé, avec la nature « Correction d'encodage » ou une nature « N° FM attribué ».
  - Afficher soit « N° FM non renseigné », soit « N° FM provisoire (00-0000000) », jamais les deux.

### 7. Les dates que je dois saisir ne se retrouvent pas au journal
- **Écran** : mise à jour, onglet Journal.
- **Ce que je vois** :
  - C08 : la date du fichier (09/12/2026) et la date de l'événement (10/12/2026) sont saisies ; la seconde est « requise ».
  - C09 : l'en-tête du journal montre « Mise à jour du 10/12/2026 à 03:30 · Nature : Révision de montant · RECKEM Anand ·
    TEST-controle-budgetaire.xlsx », mais ni la date du fichier ni la date de l'événement. Elles sont peut-être au survol : je ne
    peux pas le savoir depuis la capture.
- **Pourquoi ça me gêne** :
  - La date du fichier dit de quelle version du contrôle viennent les chiffres : c'est la moitié de la preuve.
  - On m'oblige à saisir une date de l'événement sans m'expliquer ce que c'est pour un report de contrôle budgétaire, puis je ne la
    revois pas.
- **Gravité** : gênant.
- **Proposition** :
  - Sous l'en-tête de chaque mise à jour : « Fichier TEST-controle-budgetaire.xlsx du 09/12/2026 · événement du 10/12/2026 ».
  - Sous « Date de l'événement », une aide selon la nature (contrôle budgétaire : jour du report ; avenant : date de signature ;
    phase : date du passage), et le jour même proposé par défaut pour « Contrôle budgétaire ».

### 8. Un même appel du gestionnaire (phase et dates) demande deux mises à jour
- **Écran** : mise à jour.
- **Ce que je vois** :
  - C10 : Programmation, Début et Fin dans la même mise à jour, refusés : « À compléter : la nature « Changement de phase » ne couvre
    que la phase ».
  - C11, nature « Dates du projet » : la phase est revenue à « inchangée » (je ne sais pas si c'est MIHA ou l'arbitre), mais le motif
    garde « passage en programmation ». Il décrira au journal un changement qui n'y est pas.
- **Pourquoi ça me gêne** :
  - Le gestionnaire me donne la phase et les dates ensemble. Il me faut deux enregistrements, deux motifs et deux attentes.
  - Le motif d'avant reste et peut mentir.
  - « À compléter » pour une contradiction m'envoie chercher une case vide.
- **Gravité** : confort.
- **Proposition** :
  - Laisser « Changement de phase » couvrir aussi Début et Fin : un passage de phase déplace souvent les dates.
  - Quand la nature change, dire quelles saisies sortent de son champ (« Début, Fin : hors de cette nature, ne seront pas
    enregistrées ») au lieu de « À compléter ».

### 9. La touche Tab remonte du motif au Budget
- **Écran** : mise à jour.
- **Ce que je vois** : C10 et `JOURNAL.md` : depuis le motif, Tab ramène au Budget TVAC (le focus est dans Budget sur C10). La saisie
  au clavier seul n'a pas été jouée : je ne sais pas si on atteint « Enregistrer » sans souris.
- **Pourquoi ça me gêne** : j'encode au clavier, les montants, puis le motif, puis j'enregistre. Si Tab tourne en rond, je reprends la
  souris à chaque projet, 70 fois.
- **Gravité** : gênant.
- **Proposition** :
  - Ordre de tabulation : nature, fichier, date du fichier, date de l'événement, Budget, Estimation, Engagé, Facturé, Phase, Début,
    Fin, motif, Enregistrer, Annuler.
  - Entrée dans le motif n'enregistre pas.
  - Faire jouer mon scénario 5 (clavier seul, thème clair) au prochain essai.

### 10. Une reprise de 70 projets reste trop longue avec ce formulaire
- **Écran** : vue projet et mise à jour, d'un projet à l'autre.
- **Ce que je vois** :
  - `JOURNAL.md` : environ 40 s d'attente après « Enregistrer », 20 à 60 s après « Relire » (mesuré dans l'aperçu Studio).
  - C04 → C09 : après l'enregistrement, TEST passe de « 3 / 26 » à « 1 / 26 » ; la liste se retrie.
  - Mon scénario 12 (série) n'a pas été joué.
- **Pourquoi ça me gêne** :
  - 70 projets × 40 s, c'est près de 47 minutes d'attente, sans compter la recherche (remarque 1).
  - Comme la liste se retrie après chaque enregistrement, « suivant » ne suit plus l'ordre dans lequel j'ai commencé.
  - Je ne peux pas juger le temps réel dans l'appli publiée.
- **Gravité** : gênant (le chiffre est à confirmer dans l'appli publiée).
- **Proposition** :
  - Mesurer l'attente dans l'appli publiée.
  - Après « Enregistrer », relire le seul projet, pas toute la liste, et garder la position de départ.
  - Garder dans la séance la nature, le fichier et les dates de ma dernière mise à jour, proposés pour le projet suivant.
  - La vraie réponse reste une saisie en série : un tableau des projets d'un hôpital, avec les quatre colonnes, un fichier et une date
    pour tout le lot, et une ligne de journal par champ changé.

### 11. TEST reste « Aucun suivi budgétaire » après une mise à jour qui cite un fichier de contrôle
- **Écran** : vue projet (pied), sous-titres, file de travail.
- **Ce que je vois** :
  - C09 : le pied dit « Aucun suivi budgétaire », alors que le journal cite TEST-controle-budgetaire.xlsx.
  - Les sous-titres disent « 70/120 suivis » (C09) et « 18/26 suivis » (C13).
  - C13 : « Aucun suivi 8 ». Jolimont a 18 projets suivis sur 26, donc TEST est dans ces 8.
  - L'essai a été fait en « Révision de montant » : je ne sais pas ce que donne un vrai « Contrôle budgétaire ».
- **Pourquoi ça me gêne** : si un report « Contrôle budgétaire » fait dans MIHA laisse le projet en « Aucun suivi », l'écran contredit
  mon travail, et les compteurs « n/N suivis » ne bougeront jamais avec les saisies faites dans MIHA.
- **Gravité** : gênant, à vérifier.
- **Proposition** :
  - Rejouer une fois mon scénario 3 avec la nature « Contrôle budgétaire » sur TEST.
  - Si TEST reste « Aucun suivi » : pour cette nature, MIHA écrit « Suivi budgétaire au » (date du fichier) et « Source du suivi »
    (nom du fichier). C'est la question 1 posée à Anand.
  - À défaut, afficher à part « contrôle reporté dans MIHA le … ».

### 12. Journal non protégé et réglages modifiables par tous
- **Écran** : mise à jour (panneau gauche), Paramètres.
- **Ce que je vois** :
  - C05 à C11 : sur chaque formulaire, « Journal non protégé : ce compte peut modifier ou supprimer des lignes du journal… ».
  - C14 : « Vous pouvez modifier ces réglages… Toute personne qui peut modifier le site peut donc modifier ces réglages. »
- **Pourquoi ça me gêne** :
  - En tant qu'encodeur, je ne peux rien faire de ce message : il s'adresse aux administrateurs.
  - Il dit surtout que la preuve de mes saisies peut être modifiée.
  - Les seuils qui classent mes projets (A, B) peuvent être changés par n'importe quel encodeur.
- **Gravité** : bloquant pour l'ouverture aux encodeurs (déjà connu : F1, tâche d'Anand).
- **Proposition** :
  - Poser les droits SharePoint avant l'ouverture : « Ajouter et lire » sur le journal pour les encodeurs, Paramètres aux seuls
    administrateurs.
  - Ensuite, n'afficher l'avertissement qu'aux comptes concernés, et aux encodeurs une seule ligne : « journal en ajout seul ».

## 3. Ce que je ne peux pas juger depuis les captures
- Le formulaire en thème clair, la saisie au clavier seul, le double clic sur « Enregistrer », « Annuler », le retour sans
  enregistrer, le conflit : aucune capture.
- « Reprendre le suivi » sur un projet suivi (000021), l'alerte « fichier plus ancien », l'effacement d'un montant (mot « vide »),
  0 € contre « non renseigné » après une saisie, les points A, B et C déclenchés par une saisie : non joués.
- Le groupe « Fin en T2 2024 · 1 projet » sans ligne visible (C12) : je ne sais pas de quel projet il s'agit.
- L'onglet actif vide dans la barre de vues (C13) est noté au journal ; je le vois aussi, mais il ne touche pas mon travail d'encodage.

## 4. Mes 3 priorités
1. **Ne pas laisser passer une saisie fausse en silence** (remarques 4, 3 et 5) :
   - refuser une fin avant le début ;
   - avertir d'un écart énorme avec le budget et montrer l'ancien → nouveau avant l'enregistrement ;
   - un message par case qui dit quoi corriger.
2. **Une preuve exacte** (remarques 2, 7 et 12) :
   - le montant exact, avec ses centimes, et la date du fichier au journal ;
   - un seul format de valeur dans le journal ;
   - le journal en ajout seul avant d'ouvrir l'appli aux encodeurs.
3. **Pouvoir faire une reprise de 70 projets** (remarques 1, 10 et 9) :
   - trouver un projet par n° ou N° FM ;
   - garder le fichier et les dates d'un projet au suivant ;
   - un ordre de tabulation propre ;
   - puis la saisie en série.
