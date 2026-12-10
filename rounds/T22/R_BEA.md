# T22 — Remarques du persona BEA (chef du bureau d'études architecture, gestionnaire de projet)

Lu : `JOURNAL.md`, les captures C01 à C16, et mes scénarios `S_BEA.md`. Les deux défauts que l'arbitre a déjà corrigés
(clic sur une ligne d'hôpital, erreur « Char ») ne sont pas comptés. Je n'ai vu aucun effet restant : en C03, le clic sur
Jolimont ouvre la liste, et en C07 l'erreur Char a disparu.

## 1. Mes scénarios : joués ou non

| Scénario | Joué ? | Captures | Ce que j'en retiens |
|---|---|---|---|
| S1 Retrouver mes projets | en partie | C03, C15, C16 | Le clic sur Jolimont ouvre la liste (C03). La recherche « 000151 » ne trouve rien (C16). Non joués : Kennedy, suivant et précédent (« 3 / 26 » en C04, « 1 / 26 » en C09, sans clic), double-clic. |
| S2 Échéances du trimestre | en partie | C12 | Planning de Jolimont, groupé par échéance, avec le bandeau. Aucun bouton d'export sur le planning. Non joués : Kennedy, clic sur une case du bandeau, survol d'une barre, regroupement par hôpital. |
| S3 Fin dépassée de 000210 | non | — | Jolimont n'a aucune fin dépassée, et 000210 n'a pas été ouvert. |
| S4 Poser Début et Fin (saisie juste) | non, tel quel | C11, C12 | Les seules dates enregistrées sont les dates fausses de S5 d. Le bloc du journal de cette mise à jour n'est pas capturé. |
| S5 Erreurs de dates | en partie | C07, C11 | Essai d (Fin avant Début) : **accepté** (C11). Date impossible « 31/02/2026 » dans la date de l'événement : refusée (C07). Non joués : b, c, e à i. |
| S6 Phase et Début ensemble | en partie | C10, C12 | Refusé (C10). La phase n'a pas été enregistrée seule ensuite : TEST est toujours en Faisabilité (C12). Non joués : recul de phase, « Annulé ». |
| S7 Avenant | en partie | C05, C08, C09 | « Révision de montant » avec des décimales (1 234,56). Dépôt « pas encore disponible », journal « sans justificatif ». Le Total HELORA bouge. Non joués : « 285.000 », Engagé. |
| S8 Contrôle budgétaire, double clic | non | C08 | Fichier et date remplis, mais sous la nature « Révision de montant ». Non joué : le double clic. C10 puis C11 laissent penser que dates et motif restent quand on change de nature, sans que je puisse en être sûr. |
| S9 Quitter un formulaire, mauvais clics | non | C14 | Seul l'écran Paramètres a été ouvert. L'abandon d'une saisie n'a pas été essayé. |
| S10 Filtre oublié | en partie | C12, C13 | Le filtre « Jolimont » suit du pilotage au planning et à la file, et il est dit dans le fil d'Ariane et dans la liste « Hôpital ». Non joués : filtre de phase, sortie du module. |
| S11 Clavier, thème clair | en partie | C10, C14, C15 | Tab depuis le motif remonte au Budget (C10, JOURNAL). Thème clair vu sur Paramètres et Pilotage seulement, lisible. Planning et formulaire en thème clair : non vus. |
| S12 Journal, conflit | en partie | C09 | Le bloc du journal est lisible. Non joués : conflit, ligne fictive, relecture. |

## 2. Ce qui me dérange

### R1 · Une Fin avant le Début est acceptée, puis dessinée sans alerte
- **Écran** : Mettre à jour (C11), Planning (C12), File de travail (C13).
- **Ce que je vois** :
  - C11 : nature « Dates du projet », Début 01/01/2027, Fin 31/12/2026, puis « Prêt à enregistrer » en vert.
  - C12 : TEST est rangé dans « Fin d'ici au 31/12/2026 » du planning de Jolimont et compte dans la case « Fin d'ici au 31/12 · 1 ».
    On ne voit qu'un trait de fin, aucune alerte, alors que le projet est en Faisabilité et qu'il « commence » en 2027.
  - C13 : la file de Jolimont affiche « C · Donnée à vérifier 0 ».
- **Pourquoi ça me gêne** :
  - C'est l'erreur de frappe la plus courante sur une date (année ou jour inversés).
  - Une fois enregistrée, elle part dans le planning de tout le monde comme une échéance réelle.
  - Rien ne la rattrape ensuite : ni le planning, ni la file.
- **Gravité** : bloquant.
- **Proposition** :
  - Dans « À compléter », un blocage « la Fin (31/12/2026) est avant le Début (01/01/2027) ». Quand un seul des deux champs
    change, il faut comparer avec la valeur actuelle de l'autre.
  - Pour les données déjà dans la liste : un signal « dates incohérentes » au planning (groupe à part, en tête, comme « Fin
    dépassée ») et dans la file (point C, ou un onglet « Dates à vérifier »).

### R2 · Je ne peux pas passer de phase et poser la date dans la même mise à jour
- **Écran** : Mettre à jour (C10).
- **Ce que je vois** : Phase Faisabilité → Programmation, Début et Fin remplis, nature « Changement de phase ». En bas :
  « 3 changements · 3 lignes de journal » en blanc, puis « À compléter : la nature « Changement de phase » ne couvre que la
  phase ». « Enregistrer » est grisé.
- **Pourquoi ça me gêne** :
  - Pour moi, c'est un seul événement : à l'ordre de commencer, la phase change et le Début est fixé le même jour.
  - Je dois faire deux enregistrements, avec deux motifs, ce qui donne deux blocs au journal.
  - « À compléter » laisse croire qu'il manque quelque chose, alors que c'est une contradiction.
- **Gravité** : gênant (c'est mon geste le plus fréquent).
- **Proposition** :
  - La nature « Changement de phase » couvre aussi Début et Fin, ou bien on ajoute une nature « Phase et dates ».
  - À défaut, un message « Contradiction : … » avec deux boutons : « Retirer Début et Fin » et « Passer en Dates du
    projet ».

### R3 · La recherche du haut ne trouve pas un numéro de projet
- **Écran** : en-tête, champ « Aller à » (C15, C16).
- **Ce que je vois** :
  - C16 : « 000151 » donne « Rien trouvé pour « 000151 » dans les services ». L'aide « Entrée : chercher … dans les services
    de tous les sites » chevauche la barre Pilotage / Atlas / Planning / File de travail.
  - C15 : « CHN reva » trouve un service de Locaux, pas un projet.
- **Pourquoi ça me gêne** :
  - Je connais mes projets par leur numéro ou par un mot du titre (« urgences »).
  - Aujourd'hui, je dois passer par l'hôpital, puis faire défiler une liste de 25 lignes.
- **Gravité** : gênant (tous les jours).
- **Proposition** :
  - Dans le module Projets, « Aller à » cherche d'abord dans les projets (n°, mots de l'intitulé, N° FM) et ouvre la vue
    projet.
  - Sinon, le champ dit « les projets se cherchent ici : … ».
  - L'aide ne doit pas recouvrir la barre des vues.

### R4 · Aucun moyen de voir « mes projets »
- **Écran** : Pilotage (C01, C03, C15), Planning (C12), File (C13).
- **Ce que je vois** : la seule entrée est l'hôpital (et le bassin, la phase). Aucune capture ne montre de colonne de
  gestionnaire, de favori ou de filtre par personne.
- **Pourquoi ça me gêne** :
  - Mes projets sont répartis entre Kennedy, Jolimont et Constantinople.
  - Pour préparer ma réunion, je dois ouvrir trois hôpitaux et retenir mes numéros de tête.
  - Je ne sais pas depuis les captures si la liste SharePoint a une colonne de gestionnaire ; l'appli n'en montre aucune.
- **Gravité** : gênant.
- **Proposition** :
  - Une colonne « Gestionnaire de projet » (personne) dans « Liste des projets ».
  - Un filtre « Mes projets » à côté de « Hôpital », valable sur les quatre vues.
  - À défaut, des favoris gardés par utilisateur.

### R5 · Planning : un groupe « Fin en T2 2024 · 1 projet » sans aucune ligne
- **Écran** : Planning, Jolimont (C12).
- **Ce que je vois** : sous « Fin en T2 2027 », un en-tête « Fin en T2 2024 · 1 projet », puis une zone vide. Le bandeau n'a
  pas de case « Fin en T2 2024 » ni de case « Fin dépassée ».
- **Pourquoi ça me gêne** :
  - Un projet de « mon » hôpital est compté, mais je ne peux ni le voir ni l'ouvrir.
  - Une fin en 2024 sur un projet en cours devrait plutôt être une fin dépassée.
  - Je ne peux pas dire depuis la capture de quel projet il s'agit, ni pourquoi il est rangé là (l'arbitre a la même
    question).
- **Gravité** : gênant.
- **Proposition** :
  - Afficher la ligne, ou ne pas afficher le groupe.
  - Si le projet est hors de l'horizon dessiné, le dire : « 1 projet hors de l'horizon affiché : n°, fin le … · afficher ».

### R6 · Planning de mon hôpital presque vide, et aucun chemin court pour poser les dates
- **Écran** : Planning, Jolimont (C12) ; File, onglet « Sans dates 21 » (C13).
- **Ce que je vois** :
  - C12 : 5 projets dessinés sur 26 et « Sans dates : 21 projets sans Début du projet, comptés, jamais dessinés ». Le pied
    dit « Phase : celle d'aujourd'hui, la liste n'a aucune date de phase ».
  - Pour poser une date, il faut passer par la vue projet, « Mettre à jour », la nature « Dates du projet », la date de
    l'événement et le motif, un projet à la fois (C05, C11).
- **Pourquoi ça me gêne** :
  - C'est moi qui devrai remplir ces 21 projets, et le geste est long.
  - Avec seulement Début et Fin, je ne peux pas dire si une fin est celle des études ou celle des travaux.
- **Gravité** : gênant.
- **Proposition** :
  - Depuis « Afficher la liste » (planning) et l'onglet « Sans dates » (file), un bouton « Poser les dates » sur chaque
    ligne. Il ouvre le formulaire avec la nature « Dates du projet » déjà choisie.
  - Plus tard, des jalons : fin des études, permis, adjudication, ordre de commencer, réception provisoire.

### R7 · Messages de saisie : le mot « illisible » ne dit pas quoi corriger, et les couleurs se contredisent
- **Écran** : Mettre à jour (C07, C08, C11).
- **Ce que je vois** :
  - C07, montants : « -5 » donne « Estimation revue TVAC illisible ».
  - C07, date : « 31/02/2026 » n'est pas dit faux. Il apparaît seulement comme « date de l'événement (jj/mm/aaaa) » dans la
    liste à compléter, comme si le champ était vide.
  - C07, titre : « Aucun changement », alors que j'ai tapé dans trois champs.
  - C08 : « Prêt à enregistrer. À savoir : budget de référence modifié … » s'affiche tout en orange.
  - C11 : « Prêt à enregistrer » s'affiche en vert.
- **Pourquoi ça me gêne** :
  - Pressé, je lis le titre et la couleur, pas la longue phrase.
  - « Aucun changement » et l'orange me font croire que ma saisie est perdue ou fausse.
  - « Illisible » ne me dit pas qu'un montant négatif est refusé.
- **Gravité** : gênant.
- **Proposition** :
  - Un message court sous chaque champ fautif : « montant négatif refusé », « le 31/02/2026 n'existe pas », « format
    attendu jj/mm/aaaa ».
  - Un titre qui compte : « 2 saisies à corriger ».
  - « Prêt à enregistrer » toujours en vert sur sa propre ligne, et « À savoir » à part, en couleur neutre.

### R8 · La date de l'événement est à taper à chaque fois, sans calendrier
- **Écran** : Mettre à jour (C05, C08, C10, C11).
- **Ce que je vois** : le champ « Date de l'événement requise » est vide (« jj/mm/aaaa ») à chaque ouverture, et je ne vois
  pas de sélecteur de date.
- **Pourquoi ça me gêne** :
  - Pour une correction de date ou un passage de phase constaté le jour même, c'est une saisie de plus.
  - C'est aussi une erreur de plus possible (C07).
- **Gravité** : confort.
- **Proposition** : proposer la date du jour, modifiable, et un calendrier à côté du champ. La saisie au clavier reste
  possible.

### R9 · Tab depuis le motif remonte au Budget TVAC
- **Écran** : Mettre à jour (C10, constat du JOURNAL).
- **Ce que je vois** : en C10, le focus est sur le champ Budget TVAC après la saisie du motif.
- **Pourquoi ça me gêne** :
  - Au clavier, après le motif, j'attends « Annuler » ou « Enregistrer ».
  - Revenir au Budget, c'est risquer de taper un montant par mégarde.
- **Gravité** : gênant (pour qui travaille au clavier, en réunion sur un portable).
- **Proposition** : l'ordre de tabulation suit l'ordre de lecture : nature, fichier et dates, champs, motif, Annuler,
  Enregistrer.

### R10 · Un montant avec des centimes est arrondi dans la vue et dans le journal
- **Écran** : Mettre à jour (C08), puis vue projet et journal (C09).
- **Ce que je vois** :
  - Saisie : « 1 234,56 ».
  - Affichage : « Estimation revue 1 235 € » et, au journal, « Estimation revue TVAC : non renseigné → 1 235 € ».
  - Le JOURNAL dit que SharePoint a bien gardé 1234.56.
- **Pourquoi ça me gêne** :
  - Un avenant ou une facture se lit au centime.
  - Si je montre le journal en réunion, il ne correspond pas à la pièce.
  - Je ne sais pas, à l'écran, ce qui a vraiment été écrit.
- **Gravité** : gênant.
- **Proposition** :
  - Le journal affiche la valeur exacte écrite, avec ses centimes s'il y en a. La vue peut arrondir, avec la valeur exacte
    au survol.
  - Ou bien refuser les centimes à la saisie (« euros entiers ») : ce que je tape doit être ce que je relis.

### R11 · Rien n'est prévu pour un avenant ni pour sa pièce
- **Écran** : Mettre à jour (C05), vue projet (C09).
- **Ce que je vois** :
  - C05 : six natures (Contrôle budgétaire, Révision de montant, Correction d'encodage, Changement de phase, Dates du projet,
    Autre), aucune « Avenant ».
  - C05 : l'encart « Le dépôt de fichiers depuis MIHA n'est pas encore disponible ».
  - C09 : « sans justificatif » et « Justificatifs 0 ».
- **Pourquoi ça me gêne** :
  - Mes changements de montant viennent surtout des avenants.
  - Sans numéro d'avenant ni pièce, le journal ne permet pas de retrouver ce qui justifie une hausse, ni de faire le total
    des avenants face au budget initial.
  - Le message est honnête, mais le manque reste.
- **Gravité** : gênant.
- **Proposition** :
  - Une nature « Avenant », avec n° d'avenant et montant (en précisant HTVA ou TVAC), ou au moins un champ « Référence de la
    pièce ».
  - Quand le dépôt existera, la pièce est rattachée au bloc de cette mise à jour.

### R12 · Dans la barre des vues, l'onglet actif « File de travail » est vide
- **Écran** : File de travail (C13).
- **Ce que je vois** : Pilotage, Atlas et Planning sont écrits ; le quatrième onglet, l'onglet actif, est une case vide.
  L'arbitre le note comme un constat ; il ne figure pas parmi les défauts corrigés.
- **Pourquoi ça me gêne** : je ne vois pas dans quelle vue je suis. Le fil d'Ariane le dit, mais la barre est là pour ça.
- **Gravité** : gênant.
- **Proposition** : rendre lisible le libellé de l'onglet actif (couleur du texte sur le fond actif), comme sur les trois
  autres écrans (C12 : « Planning » actif lisible).

### R13 · Le projet d'essai compte dans les chiffres du groupe
- **Écran** : Pilotage (C04, C09, C15), Planning (C12).
- **Ce que je vois** :
  - Total HELORA passe de 119 à 120 projets, puis à 38,63 M€ et 58/120 (C09).
  - Jolimont compte 26 projets, Faisabilité 27.
  - Au planning, « Fin d'ici au 31/12 · 1 », c'est TEST.
  - Seul l'intitulé dit « à supprimer ».
- **Pourquoi ça me gêne** :
  - Si l'on teste sur les vraies listes, un directeur qui ouvre l'appli au même moment voit de faux totaux.
  - Et une fausse échéance dans mon hôpital.
- **Gravité** : gênant (pendant chaque essai).
- **Proposition** : une colonne « Projet d'essai » (oui ou non) dans la liste. Les projets d'essai sont exclus de tous les
  totaux, bandeaux et points d'attention, et marqués « ESSAI » dans les listes, comme « Donnée fictive » au journal.

### R14 · Lenteur après « Enregistrer » et « Relire » (non jugeable depuis les captures)
- **Écran** : Mettre à jour puis vue projet ; « Relire » ; arrivée sur Planning, File et Pilotage.
- **Ce que je vois** : rien sur les captures. Le JOURNAL note 20 à 60 s d'attente (environ 40 s après « Enregistrer »), dans
  l'aperçu Studio.
- **Pourquoi ça me gêne** :
  - Si c'est pareil dans l'appli publiée, je ne peux pas corriger une date pendant une réunion de chantier.
  - Sans indication d'attente, je risque aussi de cliquer deux fois (mon scénario S8, non joué).
- **Gravité** : à mesurer dans l'appli publiée. Bloquant si l'attente se confirme.
- **Proposition** :
  - Mesurer dans l'appli publiée.
  - Pendant l'écriture, montrer « Enregistrement en cours… » et désactiver « Enregistrer ».
  - Rejouer le double clic de S8 à ce moment-là.

## 3. Mes trois priorités
1. **Contrôler les dates** : refuser une Fin avant le Début à la saisie (R1), et signaler au planning et dans la file les
   dates incohérentes déjà présentes. Sinon, le planning, qui est ma vue de travail, ment à tout le monde.
2. **Retrouver mes projets en un geste** : « Aller à » qui trouve un n° ou un mot de l'intitulé (R3), et un filtre
   « Mes projets » (R4).
3. **Faire mon geste principal en une fois** : passer de phase avec sa date dans la même mise à jour (R2), avec la date de
   l'événement proposée à aujourd'hui (R8) et un chemin direct « Poser les dates » depuis les projets sans dates (R6).
