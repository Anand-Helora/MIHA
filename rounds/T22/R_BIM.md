# T22 · Remarques du BIM manager (code BIM) sur les essais de la nuit

Lu : `JOURNAL.md`, captures C01 à C16, mon `S_BIM.md`. Je ne compte pas les deux défauts déjà corrigés par l'arbitre (clic sur
une ligne d'hôpital, erreur Char). C03 montre que le clic sur Jolimont marche, et C07 que la saisie d'un montant ne plante plus :
aucun effet ne reste.

## 1. Mes scénarios : joués ou non

| # | Scénario | Joué ? | Captures | Ce que j'en tire |
|---|---|---|---|---|
| 1 | « Jolimont B2 », de l'étage au projet | en partie | C12 | La partie Locaux (écran Étage, fiche du local) n'a pas été jouée. 000140 « B+2 : chambres/palier et ACU/Poubelles » se voit dans le Planning de Jolimont (Exécution, fin 01/05/2027), mais n'a pas été ouvert. La vue d'un projet (TEST, C04) ne montre ni bloc, ni étage, ni local. |
| 2 | Du projet à la coupe, puis retour | en partie | C04, C09 | Les onglets sont Journal, Justificatifs, Dates et suivi : aucun lien vers Locaux. Les allers-retours par le rail et par « ‹ Atlas » n'ont pas été joués. |
| 3 | Bloc et étage dans l'intitulé (Warquignies) | non | — | Warquignies n'a pas été ouvert. À Jolimont, le bloc n'est que dans le texte de l'intitulé : « B+2 », « Toiture du C2 » (C12, C15), « Déplacement Anapat au H-2 » (C03). |
| 4 | Un seul référentiel des sites | en partie | C01 | Codes et sous-titres vus dans Projets. La comparaison avec Locaux (pôles, Liste des sites, Carte d'identité) n'a pas été jouée. |
| 5 | Comptes d'une vue à l'autre, filtre oublié | en partie | C01, C02, C04, C09, C12, C13, C15 | Les sommes se tiennent : 58 + 60 + 1 = 119, puis 59 + 60 + 1 = 120 avec TEST. Bulles de l'Atlas : 119. Jolimont fait 26 au Pilotage, au Planning et dans la File, et le filtre Jolimont suit d'une vue à l'autre. Le filtre de phase oublié n'a pas été joué. Les compteurs de phase diffèrent (remarque 5). |
| 6 | Projets multisites, mauvais clic | non | — | Seul le lien « HEL · hors bassin : 1 projet hors carte » se voit (C02). |
| 7 | Doublons et N° FM | en partie | C04, C13 | Pas d'onglet « N° FM partagé ». Un N° FM vide est compté comme « provisoire » (TEST). |
| 8 | Clôturés et archive | en partie | C12 | Le bandeau affiche « 0 · 16 clôturés, 1 daté » pour Jolimont. Je m'attendais à « aucun clôturé » : ils sont comptés, mais ne sont listés nulle part. Le clic sur la case n'a pas été joué. |
| 9 | « Aller à » depuis Projets | en partie | C15, C16 | `000151` ne donne rien ; `CHN reva` trouve un service. Les autres saisies (`B+2`, `CHJ/B/N02`, fautes de frappe, `TEST`) n'ont pas été jouées. |
| 10 | Paramètres | en partie | C14 | Thème clair et groupe Points d'attention lus. Le texte « Utilisé par » est à jour. Les saisies fausses, la sortie avec une saisie en cours, le clavier seul et le lien Historique n'ont pas été joués. L'écran a changé depuis les maquettes : un bouton « Modifier » par réglage. |
| 11 | Projet TEST | en partie | C04, C05, C07, C09, C11, C12, C13 | TEST est compté une seule fois et la somme des lignes fait le total. 31/02/2026 est refusé (dans la date de l'événement, pas dans Début). Une fin avant le début est acceptée. Le formulaire n'a aucun champ Site, Bloc ou Locaux. Le double clic sur « Relire », l'Atlas avec TEST et le retour à 119 après la corbeille n'ont pas été vus. |
| 12 | Atlas en thème clair, clavier, double clic | non | — | Je n'ai vu le thème clair que sur le Pilotage (C15) et sur Paramètres (C14). Les deux sont lisibles. |

---

## 2. Qu'est-ce qui me dérange ?

### 1. La vue d'un projet ne dit pas « où » il se passe
- **Écran** : vue projet du Pilotage.
- **Ce que je vois** (C04, C09) : la seule localisation est « Jolimont · La Louvière · Bassin Est ». Il n'y a ni bloc, ni étage, ni local, ni m². Les onglets sont seulement « Journal », « Justificatifs », « Dates et suivi », sans lien vers la coupe du site.
- **Pourquoi ça me gêne** :
  - Anand a demandé, pour la fiche d'un projet, les locaux concernés (`Project_Info` de HEL-ISE) avec leur nombre et leurs m², et la coupe du site avec les étages touchés.
  - Le lien existe déjà dans les données : HEL-ISE a la colonne `Project_Info`, et le Journal des locaux a une colonne Projet.
  - Sans cette information, je ne peux pas répondre au « Où ? » de « Quoi ? Où ? Combien ? ».
- **Gravité** : bloquant (pour mon usage).
- **Proposition** :
  - Un 4e onglet « Locaux », en lecture seule : les locaux de HEL-ISE dont `Project_Info` est ce projet, avec leur nombre, leur surface totale et la liste des BU touchées (forme « CHJ/B/N02 · n locaux · s m² », comme la ligne de résultat d'un service en C15).
  - Si aucun local n'est rattaché : « Aucun local rattaché dans HEL-ISE ».
  - Un lien « Voir sur la coupe » qui ouvre la coupe du site du projet, sans repasser par le choix du pôle.
  - Lecture filtrée sur `Project_Info` : à vérifier dans Studio (délégation, la liste dépasse 57 000 lignes).

### 2. Rien ne permet de rattacher un projet à des locaux, ni de corriger son site
- **Écran** : Mettre à jour.
- **Ce que je vois** (C05, C08, C11) : sept champs, Budget TVAC, Estimation revue, Engagé, Facturé, Phase (statut), Début, Fin. Le site est affiché à gauche (« Jolimont · La Louvière · Bassin Est ») et ne se change pas.
- **Pourquoi ça me gêne** :
  - Anand a prévu de « rattacher ou détacher des locaux d'un projet ».
  - Un projet mal placé ne peut pas être corrigé dans MIHA. Par exemple, 000077 « Parking LABO NIMY » est rangé à Kennedy.
- **Gravité** : gênant (c'est pour le lot suivant, mais il faut le décider).
- **Proposition** : faire le rattachement depuis Locaux, là où se trouvent les locaux. Sur l'écran Étage, une sélection multiple puis « Rattacher au projet… » écrirait `Project_Info` dans HEL-ISE, avec une ligne au Journal des locaux (colonne Projet), comme le fait déjà la fiche du local. Depuis la vue projet, « Rattacher des locaux » ouvrirait la coupe du site. Toute écriture dans HEL-ISE se fait avec l'accord d'Anand, et le site d'un projet se corrige dans SharePoint en attendant.

### 3. Le bloc n'existe que dans le texte de l'intitulé
- **Écran** : Pilotage (liste d'un hôpital), Planning, File.
- **Ce que je vois** (C12, C13, C15, C03) : « B+2 : chambres/palier… », « Toiture du C2 », « Bloc op : marché des sources… », « Déplacement Anapat au H-2 ». Aucun filtre ni regroupement par bloc à côté de « Hôpital ».
- **Pourquoi ça me gêne** :
  - Je ne peux pas demander « quels projets touchent le bloc B de Jolimont ? ».
  - L'écriture des étages ne suit pas celle de Locaux : « B+2 » et « H-2 » ici, N02 et S-2 dans les Business Units.
- **Gravité** : gênant.
- **Proposition** :
  - Ne pas créer de colonne. Tirer les blocs et les étages des locaux rattachés (remarque 1), écrits comme dans Locaux, sous l'intitulé de chaque ligne : « B · N02 ».
  - Quand un seul hôpital est choisi, ajouter un filtre « Bloc » dans le Planning et dans la File, rempli depuis les Business Units du site.
  - Pour un projet sans local rattaché, afficher « bloc non rattaché ». C'est le signal dont j'ai besoin pour compléter HEL-ISE.

### 4. « Aller à » ne trouve pas un projet, alors qu'il sait localiser un service
- **Écran** : en-tête de toutes les vues Projets.
- **Ce que je vois** :
  - C16 : `000151` donne « Rien trouvé pour « 000151 » dans les services. Pour chercher aussi dans les noms de locaux, commencez par le site : CHN chambre. ». L'aide « Entrée : chercher « 000151 » dans les services de tous les sites » recouvre « Planning · File de travail ».
  - C15 : `CHN reva` donne « SP revalidation · CHN · Bloc F · N01 (1er étage) · 55 locaux · 528 m² ».
- **Pourquoi ça me gêne** :
  - Anand a demandé que « Aller à » trouve un projet.
  - Dans le module Projets, un numéro de projet est la première chose que je tape.
  - Le message me renvoie aux locaux (« CHN chambre ») alors que je suis dans Projets.
  - La ligne de résultat d'un service montre exactement le « où » qui manque aux projets.
- **Gravité** : gênant.
- **Proposition** :
  - Six chiffres, ou un n° présent dans la liste des projets (TEST compris), ouvrent la vue du projet (`locProjet`, onglet Dates et suivi).
  - Dans les écrans Projets, chercher aussi dans les intitulés.
  - Une ligne de résultat « Projet 000151 · Parking personnel : extension en hauteur · Jolimont · Programmation », puis le « où » quand la remarque 1 existera.
  - Placer l'aide sous le champ, sans recouvrir la barre des vues.

### 5. Le même filtre « Jolimont » ne donne pas les mêmes compteurs selon la vue
- **Écran** : Pilotage, comparé au Planning et à la File.
- **Ce que je vois** :
  - Pilotage avec Jolimont choisi (C15, C09) : onglets « Toutes 120 · Faisabilité 27 · Programmation 18 · Projet 26 · Exécution 49 », sous-titre « 70/120 suivis ».
  - Planning avec Hôpital = Jolimont (C12) : « Toutes 26 · Faisabilité 3 · Programmation 6 · Projet 6 · Exécution 11 », sous-titre « 18/26 suivis ». La File (C13) fait de même.
- **Pourquoi ça me gêne** : la même portée donne deux jeux de nombres. Je ne sais pas si « Faisabilité 27 » est Jolimont ou le groupe. Je l'avais mis comme critère dans le scénario 5.
- **Gravité** : gênant.
- **Proposition** : quand un hôpital est choisi au Pilotage, les onglets de phase et le sous-titre comptent pour cet hôpital, comme au Planning et dans la File (fraîcheur par portée, arbitrage 2, point 4). Le total du groupe reste dans le tableau de gauche.

### 6. Le projet d'essai entre dans les totaux du groupe, sans marque
- **Écran** : Pilotage.
- **Ce que je vois** :
  - C04 : Total HELORA 120, Bassin Est 59, Jolimont 26, Faisabilité 27.
  - C09 : « Total HELORA 120 · 38,63 M€ 58/120 » une fois le budget de TEST enregistré.
  - TEST n'est reconnaissable que par son intitulé.
- **Pourquoi ça me gêne** : pendant un essai, n'importe quel lecteur voit des totaux faux. Le Journal a un drapeau « Donnée fictive », mais pas la Liste des projets.
- **Gravité** : gênant (les essais reviendront à chaque lot).
- **Proposition** : `colProj` lit seulement `'Nature de ligne' = "Projet"`. Il suffirait d'une valeur « Essai » dans cette colonne (changement de liste, à valider par Anand). TEST serait exclu de tous les comptes, et une ligne de pied l'annoncerait : « 1 projet d'essai, exclu ».

### 7. Une fin avant le début est acceptée, dessinée et non signalée
- **Écran** : Mettre à jour, Planning, File.
- **Ce que je vois** :
  - C11 : nature « Dates du projet », Début 01/01/2027, Fin 31/12/2026, et le message « Prêt à enregistrer ».
  - C12 : TEST est rangé dans « Fin d'ici au 31/12/2026 », avec une barre, sans aucune alerte.
  - C13 : « C · Donnée à vérifier 0 » pour Jolimont.
- **Pourquoi ça me gêne** :
  - Une règle de cohérence de base manque, à la saisie et dans les points d'attention.
  - Les dates qui viennent de SharePoint ou du fichier de contrôle peuvent avoir la même erreur sans passer par ce formulaire.
- **Gravité** : gênant.
- **Proposition** :
  - À la saisie : refuser, avec « Fin du projet avant le Début : à corriger ».
  - Pour la liste : ajouter au point C le motif « fin avant le début », en règle fixe comme « Budget 0 € avec une estimation ».
  - Dans Paramètres, une ligne verrouillée « règle fixe » pour que la règle se lise.

### 8. Les projets clôturés sont comptés, mais introuvables
- **Écran** : Planning, Jolimont.
- **Ce que je vois** (C12) : case « Clôturés depuis peu 0 · 16 clôturés, 1 daté », et un groupe « Fin en T2 2024 · 1 projet » sans aucune ligne dessous.
- **Pourquoi ça me gêne** :
  - Anand veut « tous, terminés compris (archive) ».
  - Un local peut rester rattaché à un projet clôturé. Le relevé de HEL-ISE du 8/12 (`rounds/T12/SHAREPOINT.md`) compte 32 locaux avec un projet, dont 31 vers le même. Sans archive, je ne peux pas vérifier ce projet dans Projets.
  - Un en-tête de groupe sans ligne laisse croire qu'un projet a disparu.
- **Gravité** : gênant.
- **Proposition** :
  - Un onglet « Clôturés n », en lecture seule, après les quatre phases, dans la File (ou au Pilotage), qui liste les 16 projets de Jolimont avec leur fin.
  - Supprimer l'en-tête quand sa ligne n'est pas dessinée, ou dire pourquoi : « 1 projet clôturé, hors de l'horizon affiché ».

### 9. Paramètres : le point D n'a pas de ligne, et l'effet n'est pas dit réglage par réglage
- **Écran** : Paramètres, groupe Points d'attention.
- **Ce que je vois** :
  - C14 : quatre lignes, « Engagé supérieur au budget : seuil 0 % », « Estimation revue au-delà du budget : seuil 10 % », « Facturé supérieur à l'engagé : à vérifier · Oui », « Budget 0 € avec une estimation · règle fixe ». L'effet est donné en un seul bloc, à droite : « Utilisé par : lus par le pilotage, la vue projet, la file (points A à C) et le planning… ».
  - C01 : le Pilotage affiche quatre points, dont « D · En exécution sans aucun montant · 13 ».
  - Encadré « Aujourd'hui » de C14 : toute personne qui peut modifier le site masterplan peut modifier ces réglages.
- **Pourquoi ça me gêne** :
  - Une règle affichée au Pilotage (D) n'existe pas dans l'écran des règles.
  - Je ne vois pas, sous un réglage, quel écran il change.
  - Aucune règle ne porte sur le patrimoine, par exemple un projet en Exécution sans aucun local rattaché.
  - Le groupe des administrateurs n'existe pas encore : c'est la tâche d'Anand, déjà connue, et l'effet reste tant qu'elle n'est pas faite.
- **Gravité** : gênant.
- **Proposition** :
  - Ajouter une ligne « En exécution sans aucun montant · règle fixe » pour le point D.
  - Sous chaque réglage : « Agit sur : Pilotage (point A), File (onglet A) ».
  - Après la remarque 1, une règle « projet en Exécution sans local rattaché » (oui / non, réglable).
  - Créer le groupe « MIHA Projets - Administrateurs » avant l'ouverture.

### 10. « Hôpital » et la table des sites : un labo compté comme hôpital, une table à part de celle de Locaux
- **Écran** : Pilotage, tableau de gauche.
- **Ce que je vois** (C01) :
  - « Bassin Ouest · 4 hôpitaux » regroupe Kennedy, Constantinople, Warquignies et « Labo de Nimy · LNI · Nimy ».
  - « HEL · hors bassin · entité du groupe ».
  - Le titre est « Pilotage par hôpital ».
  - Les codes CHJ, CHL, CHN, CHT, KEN, CON, CHW, LNI et HEL sont justes, et c'est bien CON, pas CHM.
- **Pourquoi ça me gêne** :
  - Labo de Nimy est un site du pôle Prélèvements - Laboratoire, pas un hôpital.
  - D'après la proposition A, les noms et les villes viennent d'une table écrite dans le module (`ProjSites`), pas de la « Liste des sites » que Locaux emploie.
  - Le jour où un site change de nom, ou qu'un projet arrive sur un site absent de cette table (HDN, un site d'un autre pôle), les deux modules divergeront.
  - Je n'ai pas pu comparer avec Locaux : aucune capture de la Liste des sites ni de la Carte d'identité.
- **Gravité** : gênant.
- **Proposition** :
  - Dire « 4 sites » et « Pilotage par site », ou garder « hôpital » seulement pour les sites du pôle hospitalier.
  - Au chargement, vérifier chaque code de `ProjSites` contre la Liste des sites (code présent, nom identique). En cas d'écart, afficher « site absent de la Liste des sites » plutôt qu'un nom figé.
  - À rejouer : mon scénario 4, côté Locaux.

### 11. Dans la barre des vues, l'onglet actif « File de travail » est vide
- **Écran** : File de travail.
- **Ce que je vois** (C13) : la barre affiche « Pilotage · Atlas · Planning · » suivi d'une case vide. L'arbitre l'a relevé, sans le corriger.
- **Pourquoi ça me gêne** : la barre est le repère commun des quatre vues. Sur cet écran, je ne vois pas où je suis, sauf par le titre.
- **Gravité** : gênant.
- **Proposition** : corriger la couleur du libellé actif (texte sur fond actif). Contrôler les quatre vues dans les deux thèmes.

### 12. Doublons et N° FM partagés : rien ne les signale
- **Écran** : File de travail.
- **Ce que je vois** (C13) : les onglets sont « Budget à encoder 12 · Aucun suivi 8 · Écarts 6 · A · Engagé > budget 0 · C · Donnée à vérifier 0 · Sans dates 21 · FM provisoire 10 · Tous 26 ». Aucun ne porte sur les N° FM partagés.
- **Pourquoi ça me gêne** :
  - À Jolimont même, 000021 « URGENCES Rénovation » et 000139 « URGENCES ABORDS/PARKINGS » ont le même N° FM, 24/3001202 (données T17).
  - Ailleurs, 000095 et 000231 portent le même intitulé (Constantinople).
  - Avant de rattacher des locaux, je dois savoir quel est le bon projet.
  - Les lignes elles-mêmes ne sont pas visibles dans les captures : je juge sur les onglets et sur les données.
- **Gravité** : gênant.
- **Proposition** : sans nouvel onglet, ajouter au point C le motif « même N° FM que 000139 » (hors N° FM provisoires). Les deux projets ressortiraient ensemble dans « C · Donnée à vérifier ».

### 13. Un N° FM vide est appelé à la fois « non renseigné » et « provisoire »
- **Écran** : vue projet, Mettre à jour, File.
- **Ce que je vois** :
  - C04 : « N° FM non renseigné » avec la pastille « provisoire ».
  - C05 : « N° FM non renseigné (provisoire) ».
  - C13 : « FM provisoire 10 » à Jolimont, soit les 9 « XX/XXXXXXX » plus TEST, dont le N° FM est vide.
- **Pourquoi ça me gêne** : « provisoire » veut dire qu'un numéro d'attente a été écrit. Un champ vide est un oubli. Les deux se mélangent dans le même compte.
- **Gravité** : confort.
- **Proposition** : sur la vue, « N° FM non renseigné » sans la pastille. Dans la File, « FM provisoire ou absent », avec le détail au survol (« 9 provisoires, 1 absent »).

### 14. Les marqueurs des points d'attention disparaissent quand un projet est ouvert
- **Écran** : Pilotage, tableau de gauche.
- **Ce que je vois** : en C03, la ligne affiche « Jolimont B5 · D4 ». En C04, une fois TEST ouvert, elle affiche « Jolimont · projet ouvert », sans les marqueurs.
- **Pourquoi ça me gêne** : en passant d'un projet à l'autre (« 3 / 26 »), je perds de vue combien de projets de l'hôpital sont aux points B et D.
- **Gravité** : confort.
- **Proposition** : garder les marqueurs, et dire « projet ouvert » par la barre verticale et le nom accessible seulement.

---

## 3. Ce que je ne peux pas juger depuis les captures
- Tout le côté Locaux : l'écran Étage (y a-t-il des « projets de l'étage » ?), la rubrique Projet de la fiche du local et son lien vers Projets, le rail Projets ↔ Locaux, la Carte d'identité du site.
- L'Atlas avec TEST (bulle CHJ à 26 ?), les projets multisites, le thème clair de l'Atlas, le clavier seul.
- Paramètres : les saisies fausses, la sortie avec une saisie en cours, le lien Historique.
- Les lenteurs de 20 à 60 s relevées dans le JOURNAL : à mesurer dans l'appli publiée. Si elles restent, passer de Locaux à Projets à chaque question deviendra pénible.

## 4. Mes 3 priorités
1. **Le « Où » d'un projet** (remarques 1 et 3) : un onglet « Locaux » en lecture seule, tiré de `Project_Info` de HEL-ISE (nombre, m², BU touchées écrites comme dans Locaux), le lien « Voir sur la coupe », et les blocs sous l'intitulé. C'est la demande d'Anand, et le lien existe déjà dans les données.
2. **« Aller à » trouve un projet** (remarque 4) : un numéro ou un intitulé ouvre la vue du projet, et l'aide ne recouvre plus la barre. Ensuite, jouer le sens inverse, de la fiche du local au projet (scénarios 1 et 9 à rejouer).
3. **Des règles de cohérence complètes et lisibles** (remarques 7, 9 et 12) : fin avant le début refusée et signalée au point C, N° FM partagé signalé au point C, une ligne pour le point D dans Paramètres, et l'effet dit sous chaque réglage.
