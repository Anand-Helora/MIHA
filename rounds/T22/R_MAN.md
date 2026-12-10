# T22 — Remarques du persona MAN (Manager, directeur de Département)

Étape 4 de `PERSONAS.md`. Je suis toujours le directeur de Département qui suit le bassin Est (Jolimont, Lobbes, Nivelles,
Tubize), et le bassin Ouest pendant un remplacement. Je lis, je n'encode pas.

J'ai lu, dans cet ordre, `JOURNAL.md`, les captures C01 à C16 et mon `S_MAN.md`. Je ne compte pas les deux défauts déjà
corrigés par l'arbitre (clic sur une ligne d'hôpital ; erreur `Char` à la saisie d'un montant) : je n'en vois aucun effet
restant sur les captures prises après correction.

---

## 1. Mes scénarios : joués ou non

| Scénario | Joué ? | Captures | Ce qu'on en voit |
|---|---|---|---|
| MAN-01 Mon bassin en 30 s | en partie | C01, C03, C15 | Arrivée sur Total HELORA, points A à D en tête, marqueurs par hôpital. Le clic sur « Bassin Est » n'a pas été capturé : je n'ai pas vu le panneau du bassin. Le sous-titre et l'ordre de la liste se voient sur Jolimont. |
| MAN-02 Dépassements (point A) et presque-dépassements | non | (C01) | On voit seulement « A 3 » et les marqueurs A1 (Tubize, Kennedy, Constantinople). Ni le point A ouvert, ni le filtre « Bassin Est · point A », ni 000068, ni le tri par taux. |
| MAN-03 Écarts (point B), baisse, seuil | en partie | C09, C13, C14 | Le point B ouvert, 000180 et la colonne « Écart estimation » n'ont pas été joués. La baisse 000165 non plus, mais TEST en donne un cas proche (−99,2 %, C09). Les Paramètres ont été lus (C14). |
| MAN-04 Ce qui a bougé | en partie | C04, C09, C12, C15 | TEST mis à jour : journal du projet (C09), mention « mise à jour dans MIHA le 10/12/2026 » dans le sous-titre, TEST compté dans Jolimont. Pas de capture après la remise à la corbeille et « Relire ». |
| MAN-05 Échéances (Planning) par bassin, 000210 | en partie | C12 | Planning filtré sur Jolimont seulement : ni bassin Est ou Ouest, ni case « Fin dépassée », ni 000210, ni retour. |
| MAN-06 Filtre oublié | en partie | C03, C12, C13 | Le filtre Jolimont suit du Pilotage au Planning et à la File (fil d'Ariane, liste « Hôpital », 26 partout). Ni filtre de phase, ni point D, ni retour au total. |
| MAN-07 Double clic, mauvais clic, sortie sans écrire | non | (C05) | On voit seulement que « Annuler » et « Revenir au projet » existent. Pas de double clic, pas de sortie après une saisie, pas de panneau d'export. |
| MAN-08 Retrouver un projet | oui, en partie | C15, C16 | « CHN reva » donne un service de Locaux, « 000151 » ne donne rien. Ni `CORO`, ni la faute de frappe, ni `ascenseurs jolimont`, mais la conclusion est claire. |
| MAN-09 Ce qui manque, et à qui le demander | en partie (Jolimont au lieu de Lobbes) | C13 | File « Budget à encoder » pour Jolimont, 12 projets. Lobbes n'a pas été ouvert. |
| MAN-10 Réunion : thème clair, export | en partie | C14, C15, C01 | Thème clair vu sur Paramètres et Pilotage. Export : seulement le bouton « bientôt », le panneau n'a pas été ouvert. |
| MAN-11 Clavier seul | non | — | Seul constat de l'arbitre : l'ordre de tabulation du formulaire de mise à jour (C10), qui n'est pas mon parcours. |
| MAN-12 Mêmes chiffres partout | en partie | C09, C12, C13, C15 | Jolimont : 26 partout, « Liste lue le 10/12/2026 à 03:25 » partout. Le sous-titre et le compte des écarts diffèrent (R2, R11). 000180 n'a pas été comparé. |

---

## 2. Ce qui me convient déjà (pour ne pas le perdre)

- **Les marqueurs remplacent l'orange** : « Jolimont B5·D4 », « Tubize A1·D3 » (C01). Je vois enfin combien de projets posent
  problème, sans qu'un taux en couleur me fasse croire que tout l'hôpital dépasse.
- **Le filtre Jolimont me suit** du Pilotage au Planning et à la File de travail, et le fil d'Ariane le dit (« Projets ⊢ Planning
  ⊢ Jolimont », C12). Le compte reste à 26 et l'heure de lecture est la même partout (C12, C13).
- **Le bloc du journal** est exactement ce que j'attends pour un projet. Il donne la date, l'heure, le nombre de changements,
  la nature, l'auteur, le fichier, le justificatif, puis l'avant et l'après de chaque champ avec le motif (C09).
- **Les Paramètres** (C14) disent honnêtement qui peut modifier quoi, et gardent l'historique de chaque réglage.
- **Le thème clair** se lit bien sur le Pilotage, marqueurs compris (C15).

---

## 3. Ce qui me dérange

### R1. Pas de marqueurs sur les lignes de bassin ni sur le total
- **Écran** : Pilotage, tableau de gauche.
- **Ce que je vois** (C01) :
  - les hôpitaux ont leurs marqueurs : Jolimont B5·D4, Lobbes B1·D2, Nivelles B2, Tubize A1·D3 ;
  - la ligne « Bassin Est » n'en a aucun : seulement 58, 12,37 M€ 25/58 et 45,8 % sur 17. La ligne « Total HELORA » non plus ;
  - quand un projet est ouvert, le marqueur de l'hôpital est remplacé par « Jolimont · projet ouvert » (C04, C09) : je perds les
    marqueurs de l'hôpital où je suis.
- **Pourquoi ça me gêne** : ma première question est « combien de points dans mon bassin ? ». Je dois additionner de tête
  B5 + B1 + B2 = B8, puis A1, puis D9. En réunion, c'est là que je me trompe. Je n'ai pas vu le panneau du bassin (pas de
  capture) : je ne peux pas dire s'il donne ces comptes.
- **Gravité** : gênant.
- **Proposition** :
  - mêmes marqueurs sur les lignes de bassin et de total (« A1 · B8 · D9 ») ;
  - en tête du panneau d'un bassin ou d'un hôpital, les quatre points comme au total ;
  - garder le marqueur quand un projet est ouvert, par exemple « Jolimont B5·D4 · projet ouvert » sur deux lignes.

### R2. Le sous-titre du Pilotage ne suit pas ce que je regarde
- **Écran** : Pilotage, comparé au Planning et à la File.
- **Ce que je vois** :
  - Pilotage, panneau Jolimont ouvert : « suivi budgétaire au 08/12/2026 · 70/119 suivis » (C03), puis « 70/120 suivis » (C09, C15) ;
  - Planning et File, même filtre Jolimont : « suivi budgétaire au 08/12/2026 · 18/26 suivis · mise à jour dans MIHA le
    10/12/2026 » (C12, C13).
- **Pourquoi ça me gêne** : le même hôpital donne deux phrases selon l'écran. Si je lis « 70 suivis » en regardant Jolimont, je
  cite un chiffre faux.
- **Gravité** : gênant.
- **Proposition** : sur le Pilotage aussi, le sous-titre suit la portée du panneau (« Jolimont : 18/26 suivis »). S'il doit
  rester sur le groupe, l'écrire : « Total HELORA : 70/120 suivis ».

### R3. La liste d'un hôpital commence par ce qui ne demande aucune décision
- **Écran** : Pilotage, liste du panneau (Jolimont).
- **Ce que je vois** : dans l'écran visible, Faisabilité vient d'abord (TEST, 000022, 000026), puis Programmation (cinq lignes
  sur six « budget et engagé non renseignés »), puis le début de « Projet » (C03, C15). L'Exécution, où sont l'argent engagé et
  les dépassements, ne se voit qu'en défilant.
- **Pourquoi ça me gêne** : je viens voir ce qui coûte et ce qui dérape. Les dix premières lignes ne me disent rien.
- **Gravité** : gênant.
- **Proposition** : l'Exécution d'abord (c'est la question 3 posée à Anand), ou un choix « ordre du cycle / ce qui demande une
  décision d'abord » que l'appli retient. Au minimum, replier les phases sans aucun montant.

### R4. La recherche ne trouve pas un projet
- **Écran** : recherche de l'en-tête (« Aller à … »).
- **Ce que je vois** :
  - « CHN reva » donne « SP revalidation · Service » : c'est un local (C15) ;
  - « 000151 » donne « Rien trouvé pour « 000151 » dans les services. Pour chercher aussi dans les noms de locaux, commencez
    par le site… » (C16) ;
  - l'aide « Entrée : chercher « 000151 »… » passe par-dessus les boutons Planning et File de travail (C16).
- **Pourquoi ça me gêne** : quand la Haute direction me cite « le 151 », je ne sais pas toujours dans quel hôpital il est. Sans
  recherche, je dois deviner l'hôpital puis faire défiler. Le module ne propose aucune autre zone de recherche sur les captures.
- **Gravité** : gênant (c'est la première chose que je fais quand on m'appelle).
- **Proposition** :
  - dans le module Projets, la recherche reconnaît un n° de projet (six chiffres, ou « TEST ») et des mots de l'intitulé, et
    ouvre la vue du projet ;
  - sinon, elle dit clairement « les projets ne se cherchent pas ici » ;
  - l'aide ne doit pas recouvrir la barre des vues.

### R5. « Ce qui a bougé » tient en une date, sans dire quoi
- **Écran** : sous-titre des quatre vues ; vue projet, onglet Journal.
- **Ce que je vois** : la seule trace d'un changement est « mise à jour dans MIHA le 10/12/2026 » (C09, C12, C13). Elle ne dit
  ni quel projet, ni combien de projets. Le détail n'existe que projet par projet, dans l'onglet Journal (C09, très bien fait).
- **Pourquoi ça me gêne** : le lundi, je veux la liste de ce qui a changé dans mon bassin depuis la dernière réunion, sans ouvrir
  59 projets. Je n'ai pas pu vérifier si cette mention est cliquable : pas de capture.
- **Gravité** : gênant.
- **Proposition** :
  - rendre la mention cliquable ; elle ouvre la liste des mises à jour de la portée (date, projet, hôpital, champ, avant → après,
    nature, auteur), la plus récente en tête ;
  - ou bien un onglet « Modifiés depuis le … » dans la File de travail, avec une date réglable (par défaut : il y a 7 jours).

### R6. Le projet d'essai entre dans les vrais totaux
- **Écran** : Pilotage, Planning, File.
- **Ce que je vois** :
  - Pilotage : avec TEST, Jolimont passe à 26, Bassin Est à 59, Total HELORA à 120 et Faisabilité à 27 (C04). Après la saisie,
    le budget passe à 12,52 M€ 26/59 pour le bassin et à 38,63 M€ 58/120 pour le total (C09). TEST est la première ligne de
    Jolimont (C15) ;
  - Planning : TEST est le seul projet de Jolimont dans « Fin d'ici au 31/12 » (C12) ;
  - File : « Écarts 6 » pour Jolimont compte TEST (sans lui : 5) (C13) ;
  - la mention « mise à jour dans MIHA le 10/12/2026 » vient de lui ;
  - seul l'intitulé dit que c'est un essai.
- **Pourquoi ça me gêne** : si j'ouvre l'appli pendant ou après un essai, mes chiffres de bassin sont faux, sans marque. Je ne
  peux pas vérifier sur les captures qu'il a bien disparu après la corbeille et « Relire » : aucune capture après.
- **Gravité** : gênant ; bloquant s'il restait dans la liste.
- **Proposition** :
  - un projet d'essai porte une marque « fictif », il est exclu de tous les totaux et comptes, et il s'affiche avec une étiquette
    ESSAI. C'est déjà le cas pour les lignes fictives du journal (« 2 lignes fictives d'essai, exclues », C01) ;
  - après chaque essai, une capture de contrôle des totaux.

### R7. Une baisse de 99 % passe sans aucun signal
- **Écran** : vue projet ; formulaire de mise à jour.
- **Ce que je vois** :
  - TEST : budget 150 000 €, estimation revue 1 235 €, donc « Écart estimation − budget −148 765 € · −99,2 % », sans aucune
    lettre de point (C09) ;
  - à la saisie, le seul avertissement était « budget de référence modifié : les points A et B de ce projet seront recalculés »
    (C08).
- **Pourquoi ça me gêne** : une estimation à 1 % du budget est soit une faute de frappe (1 234,56 au lieu de 1 234 560), soit
  une nouvelle majeure. Dans les deux cas, je dois la voir, et elle pèse sur l'écart net du bassin. Le point B ne compte que les
  hausses. Je ne peux pas voir sur les captures si l'écart net du total a changé.
- **Gravité** : gênant.
- **Proposition** :
  - à la saisie, une question de vraisemblance (« l'estimation vaut 1 % du budget : confirmer ? ») ;
  - au pilotage, les fortes baisses visibles : un point « baisse » réglable, ou un classement en C « à vérifier » au-delà d'un
    rapport de 1 à 10.

### R8. Une fin avant le début est acceptée, et elle entre dans mon planning
- **Écran** : mise à jour, puis Planning et File.
- **Ce que je vois** :
  - mise à jour : Début 01/01/2027, Fin 31/12/2026, et le formulaire dit « 2 changements · 2 lignes de journal · Prêt à
    enregistrer. » (C11) ;
  - Planning : TEST est rangé dans « Fin d'ici au 31/12/2026 », avec une marque de fin au 31/12/2026 et aucune alerte (C12) ;
  - File : « C · Donnée à vérifier 0 » (C13).
- **Pourquoi ça me gêne** : mes échéances de bassin peuvent compter un projet dont les dates sont impossibles, et rien ne me le
  dit.
- **Gravité** : gênant.
- **Proposition** :
  - refuser la saisie d'une fin avant le début, ou exiger une confirmation explicite ;
  - si de telles dates arrivent par le fichier de contrôle, classer le projet en C « à vérifier » et le marquer dans le planning.

### R9. Le bandeau du Planning cache ses cases vides et montre un groupe vide
- **Écran** : Planning, Jolimont.
- **Ce que je vois** (C12) :
  - le bandeau n'a que quatre cases : « Fin d'ici au 31/12 1 », « Fin en T2 2027 4 », « Sans dates 21 », « Clôturés depuis
    peu 0 · 16 clôturés, 1 daté ». « Fin dépassée » et « Fin en T1 2027 » n'apparaissent pas ;
  - plus bas, un groupe « Fin en T2 2024 · 1 projet » n'a aucune ligne visible sous son en-tête.
- **Pourquoi ça me gêne** : « Fin dépassée 0 » est l'information qui me rassure. Si la case disparaît, je ne sais pas si c'est
  zéro, non calculé ou un oubli. Le groupe vide me fait chercher un projet que je ne vois pas.
- **Gravité** : gênant.
- **Proposition** :
  - garder les cases à 0, au moins « Fin dépassée » ;
  - pour le groupe 2024, montrer la ligne ou écrire pourquoi elle n'est pas là (par exemple « clôturé, hors horizon »).

### R10. La barre du taux s'arrête à 100 %
- **Écran** : Pilotage, colonne « Engagé / budget ».
- **Ce que je vois** (C01, détail agrandi) : Tubize (135,2 %) et Constantinople (92,1 %) ont la même barre pleine.
- **Pourquoi ça me gêne** : d'un coup d'œil, je ne distingue pas un hôpital à 92 % d'un hôpital qui a dépassé. Je dois lire
  chaque chiffre.
- **Gravité** : confort.
- **Proposition** : un trait à 100 % et la part au-delà dessinée autrement (hachures ou prolongement), ou pas de barre au-delà de
  100 % mais le chiffre en gras.

### R11. File de travail : je ne vois pas où je suis, et je ne sais pas quel chiffre citer
- **Écran** : File de travail.
- **Ce que je vois** (C13) :
  - dans la barre « Pilotage | Atlas | Planning | … », le bouton actif est **vide**, sans libellé ;
  - les onglets sont « Budget à encoder 12 · Aucun suivi 8 · Écarts 6 · A · Engagé > budget 0 · C · Donnée à vérifier 0 ·
    Sans dates 21 · FM provisoire 10 · Tous 26 ». Il n'y a pas d'onglet B ni d'onglet D, alors que le Pilotage marque Jolimont
    « B5·D4 » (C03) ;
  - la définition de l'onglet Écarts, qui devait expliquer l'écart entre 6 et 5, n'est pas sur la capture (l'onglet actif est
    « Budget à encoder »).
- **Pourquoi ça me gêne** : en réunion, je dis « 5 écarts » d'après le Pilotage, et un collègue lit « 6 » dans la File. Pour
  les projets D (en exécution sans aucun montant), je n'ai pas de liste dans la File.
- **Gravité** : gênant.
- **Proposition** :
  - rétablir le libellé du bouton actif ;
  - ajouter les onglets « B » et « D » avec les lettres du Pilotage ;
  - ou, dans « Écarts », écrire en tête « 6 écarts, dont 5 au point B (seuil 10 %) ».

### R12. Personne n'est nommé : je ne sais pas qui appeler
- **Écran** : File de travail ; vue projet.
- **Ce que je vois** :
  - la File « Budget à encoder » de Jolimont liste 12 projets à compléter, avec les colonnes N° et N° FM, Intitulé, Hôpital et
    phase, les quatre montants et le suivi : aucune colonne de responsable (C13) ;
  - la vue projet donne la phase, le N° FM et le lieu, mais aucun chef de projet ni gestionnaire (C04, C09). Le bloc « Qui
    écrit » du formulaire parle des droits, pas du responsable du projet (C05).
- **Pourquoi ça me gêne** : la File me dit ce qui manque, mais pas à qui le demander. C'est pourtant ce que je fais après l'avoir
  lue.
- **Gravité** : gênant.
- **Proposition** : une colonne « Chef de projet / gestionnaire » dans la vue projet et dans la File, avec un filtre par
  personne. Je ne sais pas si « Liste des projets » a déjà cette colonne : c'est une question pour Anand.

### R13. Rien à emporter pour ma réunion de Département
- **Écran** : Pilotage (bouton d'export) ; Planning et File (pas de bouton).
- **Ce que je vois** : « Exporter le classeur · bientôt » (C01). Le panneau d'export n'a pas été ouvert : pas de capture. Le
  Planning et la File n'ont pas d'export (C12, C13). D'après la proposition de la table A, le futur export portera sur tout le
  groupe.
- **Pourquoi ça me gêne** : je présente mon bassin, pas le groupe. Aujourd'hui, je n'ai ni fichier, ni impression, ni copie de
  la liste filtrée.
- **Gravité** : gênant.
- **Proposition** :
  - un export de la portée affichée (bassin ou hôpital), au moins la liste visible en tableur ;
  - en attendant le classeur, une vue imprimable du panneau du bassin.

### R14. Le journal et les seuils, sur lesquels je m'appuie, sont modifiables par tous
- **Écran** : Mise à jour (panneau de gauche) ; Paramètres.
- **Ce que je vois** :
  - mise à jour : « Journal non protégé : ce compte peut modifier ou supprimer des lignes du journal », et « Les groupes
    SharePoint ne sont pas encore créés : ces droits sont aujourd'hui ceux du site masterplan » (C05) ;
  - Paramètres : « Ce groupe n'est pas encore créé […]. Toute personne qui peut modifier le site peut donc modifier ces
    réglages. », avec un bouton « Modifier » sur chaque seuil (C14).
- **Pourquoi ça me gêne** : le journal est ma preuve de qui a changé quoi. Les seuils décident des comptes A et B que je
  rapporte. Si n'importe quel éditeur du site peut les changer (moi compris), mon « B 8 » de lundi peut devenir « B 3 » mardi
  sans que personne ne l'ait voulu.
- **Gravité** : bloquant pour la mise en service (pas pour l'essai de nuit). C'est déjà dans les tâches d'Anand.
- **Proposition** :
  - créer les groupes avant d'ouvrir le module ;
  - au Pilotage, à côté de « seuil réglable », dire quand un seuil a été changé pour la dernière fois et par qui (« seuil B
    modifié le … par … »).

### R15. Lenteurs (relevées par l'arbitre, invisibles sur les captures)
- **Écran** : après « Enregistrer » et « Relire », et en arrivant sur Planning, File ou Pilotage depuis les Paramètres.
- **Ce que je vois** : rien sur les captures. Le journal note 20 à 60 s d'attente dans l'aperçu Studio, à mesurer dans l'appli
  publiée.
- **Pourquoi ça me gêne** : entre deux réunions, je passe d'une vue à l'autre en cinq minutes. À 60 s par vue, je n'ouvrirai
  plus le module et je redemanderai le fichier Excel.
- **Gravité** : bloquant si c'est confirmé dans l'appli publiée ; je ne peux pas en juger ici.
- **Proposition** : mesurer sur un portable ordinaire, appli publiée. Objectif : moins de 5 s pour changer de vue, et un
  « Lecture en cours… » visible pendant l'attente.

---

## 4. Ce que je ne peux pas juger depuis les captures

- Le panneau d'un bassin (Bassin Est ou Ouest) : ses montants, ses points, son sous-titre.
- Les points A et B ouverts (listes, tri par ampleur, « suivant » qui reste dans mon filtre), 000180 et la baisse 000165, la
  colonne « Écart estimation » du tableau.
- Le Planning filtré sur un bassin, la case « Fin dépassée » cliquable, l'ouverture de 000210 et le retour.
- Le double clic, la sortie de « Mettre à jour » après une saisie, et ce que voit un compte en lecture seule.
- Le parcours au clavier dans le Pilotage, le Planning et la File.
- Le panneau d'export, et le maintien des filtres au changement de thème.
- La disparition de TEST des totaux après la corbeille et « Relire ».

---

## 5. Mes 3 priorités

1. **Lire mon bassin à la bonne portée, d'un coup d'œil.** Des marqueurs A à D sur les lignes de bassin et de total, un
   sous-titre qui suit ce que je regarde, l'Exécution en tête des listes (R1, R2, R3).
2. **Trouver un projet par son numéro ou un mot de son intitulé** depuis la recherche, en moins de 10 secondes (R4).
3. **Voir ce qui a bougé dans mon périmètre, sur des chiffres auxquels je peux me fier.** Une liste des mises à jour ouverte
   depuis « mise à jour dans MIHA le … », des projets d'essai exclus des totaux, des contrôles de vraisemblance (baisse de 99 %,
   fin avant début), un journal et des seuils protégés (R5, R6, R7, R8, R14).
