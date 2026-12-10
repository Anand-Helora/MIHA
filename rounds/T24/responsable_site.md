# T24 — Profil « Responsable de site » — essais du tableau de bord des locaux (10/12/2026)

Je joue le responsable de **Constantinople** (CON, Mons). Je réponds de l'inventaire, du métré et des risques du site
devant la direction, et je suis l'avancement. J'ai aussi joué **Warquignies** (CHW, Boussu) pour le cas d'un inventaire
entier à faire, et **Jolimont** (CHJ) quand mes sites ne montrent pas un état : beaucoup de blocs, services, étages,
coupe, écran de l'étage.

Matériel : captures 01 à 18 de `rounds/T24/captures/`. Pour les états non capturés, j'ai lu le code : écran
`Scr_LocauxTB` et fonctions `Loc*` de `rounds/T23/F1`, tuile de `Scr_Pole`, et écran de l'étage de `v10/screens/Scr_Etage.yaml`
(pour savoir ce qu'il compte). Quand un état vient du code et non d'une capture, je le dis. Les chiffres cités viennent
des captures. Les temps sont mes estimations de testeur.

---

## 1. Tâches jouées

| # | Tâche | Chemin suivi | Réussie | Temps estimé | Gêne |
|---|---|---|---|---|---|
| 1 | Avancement du remplissage de Constantinople, pour le site puis pour chaque bloc | Écran des pôles, tuile (18) → « Total HELORA » (01) → clic sur Constantinople dans la liste de gauche (11) → chiffres en tête → onglet Blocs (A, P, T : lu dans le code, non capturé) | Partiel | 1 min | Bandeau rouge « division par zéro » dès l'arrivée (11, déjà su). « 11,6 % · 3 168 / 27 362 champs dont 764 à confirmer » : le taux sans ces 764 réponses n'est pas donné, et c'est celui que je dois montrer. Aucune comparaison : ni hier, ni le mois dernier, ni un objectif. |
| 2 | Même question pour Warquignies (inventaire à démarrer) | Clic sur Warquignies (12) → Blocs A, B, C, D | Oui | 20 s | Juste, mais il n'y a rien à comparer : un mur de « non renseignée », « 0 % », « vide », « aucun degré ». « Aucun degré » se lit comme « pas de protection incendie ». |
| 3 | Liste des locaux sans surface à faire mesurer (Constantinople) | Constantinople → À corriger (blocs triés par nombre de locaux sans surface ; au niveau du groupe, CON bloc T 768, P 356, A 296, capture 03) → clic sur un bloc → coupe (15) → clic sur un étage → écran de l'étage (16) | Non pour la liste des locaux, oui par bloc et par étage | Plusieurs minutes par étage, impossible pour 1 420 locaux | Le tableau s'arrête à l'étage. L'écran de l'étage montre tout l'étage, sans filtre « sans surface ». Pas d'export. Pas de retour au tableau. |
| 4 | Risques « à confirmer » de Constantinople : ce que c'est, où c'est, qui tranche | Constantinople → Risques (11) → seule la ligne Protection incendie s'ouvre (liste des étages) → « Données à vérifier » (05) pour la répartition A 234, P 66, T 82 | Partiel | 3 min | Produits dangereux et RX affichent aussi « 382 à confirmer », mais ces lignes ne s'ouvrent pas. Aucune liste de locaux. « Jusqu'à la décision d'Anand » : je ne peux rien faire moi-même. La règle du marquage se défait à la première correction (point 2). |
| 5 | Comparer mes blocs | Site → onglet Blocs (07 pour Jolimont, 12 pour Warquignies) | Partiel | 1 à 2 min | Pas de tri par colonne, pas de ligne de total. Un clic sur la ligne d'un bloc quitte le tableau (vers la coupe). « 1 sur 2 » et « 382 » sont ambigus. Les codes de bloc n'ont pas de nom. |
| 6 | Savoir ce qui a changé depuis hier | Site → Changements (04) | Non | 20 s | « Journal des locaux vide ». Les modifications faites dans la V2 ou dans SharePoint ne sont pas journalisées. Aucune comparaison des totaux d'une nuit à l'autre. Pourtant, l'écran de l'étage (16) affiche un historique de « Demande Heloise … (V2) ». |
| 7 | Trouver les sites sans local | Groupe → « 17 sites sans local existant », Afficher (13) → clic sur un site (panneau « Aucun local existant », lu dans le code) | Oui | 30 s | « 24 sites structurés dans les Business Units » contre « 103 sites actifs » : les autres n'apparaissent nulle part. « Question pour Anand » : je ne peux pas marquer « hors périmètre ». |
| 8 | Justifier un chiffre devant la direction (11,6 % pour CON, 54 661 m² pour CHJ) | Panneau Méthode (06), infobulles des chiffres en tête (code), onglet Services (09) | Partiel | 5 min de lecture | Méthode dense, écrite pour l'équipe (T19, v2, Anand, flux, portée). Pas de définition courte par chiffre. Services donne un autre total pour le même site : 60 116 m² contre 54 661 m² (09). |
| 9 | Envoyer la liste à un prestataire (métré à CON, inventaire à CHW) | Aucun bouton Exporter, Imprimer ni Copier sur l'écran | Non | — | Je dois repasser par SharePoint. |
| 10 | Vérifier la date du calcul | Sous-titre « Totaux calculés le 10/12/2026 à 00:00 par le flux de nuit », case « Calcul des totaux », « Liste lue à 07:30 · Relire », tuile (18) | Oui | 5 s | Seulement les mots : « Relire » (l'écran de l'étage dit « Actualiser »), « flux de nuit ». |
| 11 | Repérer les incohérences de mon site | « Données à vérifier » (05) : 20 points de tous les sites, à faire défiler → clic sur un point de CON → À corriger de CON. Puis comparaison à la main avec l'écran de l'étage | Partiel | 3 min | Pas de filtre par site, lignes « L'écran affiche : … », personne pour agir. Les incohérences que j'ai trouvées moi-même n'y sont pas (67 contre 201 locaux ; 3,7 % contre 1 / 10 419). |
| 12 | Revenir au tableau après avoir ouvert un étage | Écran de l'étage (16), « ← Jolimont » → coupe (15) → fil « Locaux » → écran des pôles → tuile → « Total HELORA » | Partiel | 30 s, plus tous les clics à refaire | À chaque aller-retour, je perds mon site et mon onglet : la tuile remet le tableau sur le groupe (code de `pol_btnTdb`). |
| 13 | Préparer le point mensuel avec la direction (une page sur mon site) | Site → chiffres en tête, Blocs, Risques ; captures d'écran à la main | Non | 10 min | Pas d'impression. Bandeau rouge sur CON. Textes en petite taille. |
| 14 | Lire en thème sombre | Bouton « Vert sombre » (14) | Oui | 5 s | Lisible. Les petits textes gris (taille 9) se lisent encore moins bien qu'en clair. |

---

## 2. Ce qui me dérange (du plus grave au moins grave)

### 1. Le même étage compte 67 locaux dans le tableau et 201 sur l'écran de l'étage
- **Où** : capture 08 (bloc A de Jolimont, ligne N00 : 67 locaux, 773 m² connus) ; capture 16 (même étage : « 201 locaux · lus à 07:31 », et « 201 » dans la colonne des étages).
  Le code de l'écran de l'étage lit toutes les fiches HEL-ISE de l'étage et grise celles qui ont « Existe = Non ».
  Le tableau, lui, ne compte que « Existe = Oui ».
- **Ce que je vois aussi** : la liste de l'étage commence par « 001 test · test · 87,1 », « 001.1 TEST · TEST », « 002 TEST · TEST · 6,5 ».
  Ce sont des fiches d'essai dans un inventaire de production. Si elles sont « Existe = Oui », leurs m² entrent dans
  mes totaux (à vérifier).
- **Pourquoi ça me gêne** : je donne 67 à la direction, on ouvre l'étage et on lit 201. Ma crédibilité s'arrête là.
- **Ce que je voudrais** : sur l'écran de l'étage, le même compte que le tableau en titre (« 67 locaux existants »),
  et les fiches « Existe = Non » derrière une case « montrer aussi les fiches supprimées », décochée par défaut. Dans
  « Données à vérifier », un point « fiches nommées test ». Faisable dans le filtre de la galerie et le libellé
  de l'écran de l'étage.

### 2. « À confirmer » : l'affichage trompe et le compteur n'est pas fiable
- **(a) Nombre seul.** Capture 01, ligne CON : colonne Produits dangereux « 382 », avec « à confirmer » en dessous. Même
  chose pour RX et Protection incendie. Un directeur lit « 382 locaux à produits dangereux ». D'après le code, les
  lignes des blocs A, P et T auront le même format.
- **(b) Clic incohérent.** Capture 11 : Produits dangereux, RX et Protection incendie affichent tous « 382 à confirmer ».
  Seule Protection incendie porte la flèche et s'ouvre. Les deux autres ne réagissent pas, parce qu'elles n'ont aucun Oui.
- **(c) Mélange.** Capture 03 (À corriger, groupe) : Produits dangereux 3,7 %, RX 3,7 %. Capture 02 (Risques) :
  « 1 / 10 419 renseignés + 382 à confirmer ». 3,7 % ne correspond que si l'on compte les 382 comme des réponses
  (383 sur 10 419), et le code le confirme. L'écran mélange donc ce qu'il promet de ne jamais mélanger. Sur
  l'onglet À corriger de mon site, le pourcentage sera gonflé de la même façon (à vérifier dans Studio).
- **(d) Taux « sûr » absent.** Capture 11 : « 11,6 % · 3 168 / 27 362 champs dont 764 à confirmer ». Le taux sans ces
  réponses n'est écrit nulle part. Je dois le calculer moi-même avant chaque réunion.
- **(e) Un marquage qui se défait.** Méthode (06, § « À confirmer ») et constat de la capture 05 : le marquage « tombe
  dès qu'une réponse change sur un étage ». Si mon équipe corrige une seule fiche d'un étage, toutes les autres
  réponses de cet étage passent dans « renseigné ». Le compteur « à confirmer » baisse alors sans que rien n'ait été
  confirmé. Le constat daté reste affiché en texte, mais les chiffres bougent, et mon avancement devient faux.
- **Ce que je voudrais** :
  - une cellule « 0 Oui · 382 à conf. », jamais un nombre seul ;
  - les trois lignes cliquables vers leurs étages ;
  - dans À corriger, des pourcentages hors « à confirmer », avec « + n à confirmer » à côté ;
  - dans les chiffres en tête, une ligne « hors à confirmer : x % » ;
  - les locaux marqués au constat du 10/12 figés dans une petite liste (création de liste : accord d'Anand). Le
    compteur ne baisse que quand une de ces fiches est modifiée après cette date.

### 3. Aucun suivi dans le temps : ni avancement, ni « depuis hier »
- **Où** : capture 04, onglet Changements : « Aucun changement enregistré par MIHA depuis le calcul. Journal des locaux
  vide. NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal. » Et Méthode (06) : le flux
  réécrit chaque nuit les mêmes colonnes.
- **Pourquoi ça me gêne** : mon travail, c'est de montrer la progression. Le tableau ne garde que la dernière nuit. La
  V2 est encore en production et ne journalise rien : l'onglet ne répondra donc jamais à « qu'est-ce qui a changé
  depuis hier ? ». En plus, l'écran de l'étage (16) affiche un historique (« 8 changements · dernier le 20/03/2025 »,
  « Demande Heloise 0011 (V2) »), alors que l'onglet du tableau dit « Demandes Heloise : pas encore dans le tableau ».
  L'information existe dans l'appli, mais pas là où je la cherche.
- **Ce que je voudrais** : chaque nuit, le flux ajoute une ligne par site et par bloc dans une liste d'historique :
  date, locaux, locaux mesurés, m², champs remplis et applicables, Oui et réponses par risque, « à confirmer ». Une
  liste à créer, avec l'accord d'Anand. Le tableau afficherait les écarts « depuis hier », « 7 jours » et « 30 jours »
  (exemple : « + n locaux mesurés », « + x points de remplissage ») et une petite courbe par site. Côté flux, c'est une
  action « Créer un élément » de plus. Côté appli, une lecture filtrée par site.

### 4. Je ne peux rien sortir : pas de liste de locaux, pas d'export, pas d'impression
- **Où** : captures 03, 15 et 16. Le code ne contient aucun bouton Exporter, Imprimer ni Copier.
- **Pourquoi ça me gêne** : le prestataire de métré a besoin des numéros de locaux. CON a 1 420 locaux sans surface
  (11) et CHW 719 sans aucun champ (12). Le tableau s'arrête à l'étage, et l'écran de l'étage montre tout l'étage
  sans filtre « sans surface ». Pour la direction, je fais des captures d'écran.
- **Ce que je voudrais** :
  - sur l'onglet À corriger (site ou bloc), un bouton « Liste pour le prestataire ». Il lance un flux qui lit les
    locaux existants sans surface du site ou du bloc (au choix : ou les réponses « à confirmer »), crée un fichier
    Excel ou CSV dans une bibliothèque SharePoint et m'envoie le lien ;
  - un bouton « Imprimer » sur le panneau de droite (Power Apps sait imprimer l'écran) ;
  - sur l'écran de l'étage, un filtre « sans surface ».

### 5. Des cases qui se lisent de travers sans la légende
- « 1 sur 2 » (08, amiante N00 du bloc A) veut dire 1 Oui sur 2 réponses, pour 67 locaux. Les locaux sans réponse
  n'apparaissent qu'en infobulle. En réunion, on comprend « un local sur deux ».
- « aucun degré » (01, 07, 08, 12) : pour la protection incendie, la Méthode dit que le vide signifie « pas de degré
  ou pas encodé ». La case affirme pourtant « aucun degré », et on lit « pas de protection ».
- « vide » dans les cases, « non renseigné » dans les détails : deux mots pour la même chose.
- « 756 m² » à côté de « 828 m² connus » (08) : un seul mot sépare un étage entièrement mesuré d'un étage incomplet.
- **Ce que je voudrais** :
  - « 1 Oui / 2 réponses », avec en deuxième ligne le nombre de locaux sans réponse ;
  - « non encodé » au lieu de « aucun degré » ;
  - un seul mot, « non renseigné », partout ;
  - une marque « complet » quand les locaux mesurés égalent les locaux.

### 6. Je perds ma place à chaque aller-retour
- **Où** : tuile (18) et son code. Elle remet toujours le tableau sur « Total HELORA », même si j'ai déjà choisi
  Constantinople sur l'écran des pôles. Captures 15 et 16 : pas de retour vers le tableau (déjà su). Captures 07 et 12 :
  un clic sur la ligne d'un bloc ouvre la coupe et quitte le tableau, alors que le petit lien « Étages » reste dans le
  tableau.
- **Pourquoi ça me gêne** : en réunion, je fais bloc → étage → retour cinq fois de suite. Chaque retour, c'est
  Locaux → pôle → tuile → mon site → mon onglet, et un clic de travers sur une ligne m'envoie ailleurs.
- **Ce que je voudrais** :
  - la tuile ouvre le site déjà choisi, ou à défaut le dernier site vu, et ne remet plus le tableau à zéro ;
  - un bouton « Tableau de bord » sur la coupe et sur l'écran de l'étage, qui revient au même site, au même bloc et
    au même onglet ;
  - un clic sur la ligne d'un bloc ouvre ses étages dans le tableau, et un lien « Coupe » à part mène à la coupe.

### 7. « Données à vérifier » n'est pas fait pour un responsable de site
- **Où** : capture 05. 20 points, tous sites mêlés. Le bouton affiche 20 même quand Constantinople est ouvert.
- **Ce que je vois** :
  - des lignes « L'écran affiche : … », qui décrivent l'écran au lieu des données ;
  - des étiquettes « calculé à l'ouverture » et « constat du 10/12/2026, non recalculé » ;
  - aucun nom de personne ni action attendue ;
  - un clic mène toujours à « À corriger », même pour un point de sécurité.
- **Pourquoi ça me gêne** : je dois trier moi-même ce qui me concerne, sans savoir si c'est à moi d'agir.
- **Ce que je voudrais** :
  - sur un site, le bouton devient « À vérifier pour Constantinople : n » et ne montre que ses points, avec un lien
    « tout le groupe » ;
  - une colonne « Qui agit » : responsable de site, BIM support ou prestataire ;
  - le nom du responsable du site, tiré de la Liste des sites, déjà chargée pour la carte d'identité ;
  - les lignes « L'écran affiche » déplacées dans Méthode ;
  - un point de sécurité qui ouvre l'onglet Risques.

### 8. Textes qui ne parlent pas à un non-informaticien

| Texte à l'écran (capture) | Ce que je voudrais lire |
|---|---|
| « Remplissage · champs r / a » (01, en-tête de la liste de gauche) | « champs remplis / à remplir » |
| « Surface connue · mesurés / locaux » (01, 07) | « locaux mesurés / locaux » |
| « locaux « Existe = Oui » de HEL-ISE » (sous-titre, 01) | « locaux existants de l'inventaire (HEL-ISE) » |
| « par le flux de nuit », « flux de nuit » (01) | « par le calcul automatique de la nuit » |
| « Business Units », « ligne BU » (01, 05, 07) | « référentiel des étages » (le sigle entre parenthèses la première fois seulement) |
| « Pseudo-blocs NA, TOUS : hors comptes. » (07, 12) | « Locaux rattachés au site sans bloc précis (NA, TOUS) : non comptés. » |
| « Relire » (01) | « Actualiser », comme sur l'écran de l'étage (16) |
| « Constat du 10/12/2026, non recalculé » (05, 07, 10, 11) | « Relevé fait le 10/12/2026 (ne se met pas à jour) » |
| « calculé à l'ouverture » (05) | « calculé maintenant » |
| « motif uniforme » (02, 11, 06) | « réponses identiques posées en masse » |
| « Le drapeau calculé tombe dès qu'une réponse change sur un étage » (05, 11) | « Ce marquage disparaît dès qu'une réponse de l'étage est modifiée » (et corriger la règle, point 2) |
| « question pour Anand », « décision d'Anand », « question à Anand », « la règle v2 de T19 » (05, 06, 11, panneau d'un site sans local) | Retirer « T19 » et « v2 ». « À trancher par le BIM support. » |
| « NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal » (04) | « Les modifications faites dans l'ancienne application ou directement dans SharePoint n'apparaissent pas ici. » |
| « Demandes Heloise : pas encore dans le tableau » (04) | « Demandes de modification de local : pas encore dans le tableau. » |
| « Services de l'index », « m² de l'index », « index de recherche » (09) | « m² par service (base de recherche du 09/12, différente des totaux) » |
| « Service, tel qu'encodé » (09) | « Service (libellé saisi) » |
| « Risques : Oui sur réponses » (légende, 07, 08) | « Oui / réponses reçues » |
| « Hors score » (06) | « Champs non comptés dans le remplissage » |
| « sommés sur les locaux de la portée » (06) | « du site, du bloc ou de l'étage affiché » |
| « Aller à : A +1, CHN reva, CHJ/A/N00/013 » (en-tête) | Des exemples parlants : un site (CON), un étage (CON/A/N01), un service (revalidation) |
| « Vert sombre » (bouton de thème) | « Thème sombre » |

### 9. Services : deux surfaces pour un même site, et rien pour Constantinople
- **Où** : capture 09 (Jolimont) : « Services de l'index : 60 116 m² ; surfaces des Business Units : 54 661 m² ; écart
  +5 455 m² ; 11 étages avec des locaux absents de l'index. » Le pied précise que l'index compte les fiches
  « Existe = Non ». Pour Constantinople, le code affichera seulement « Aucun service de ce site dans l'index de
  recherche. » La raison (l'index a été calculé quand mon site était codé CHM) n'est donnée que dans
  « Données à vérifier ».
- **Pourquoi ça me gêne** : la direction me demande les m² de la gériatrie. Je ne peux pas répondre avec une base
  différente de celle des totaux, sur le même écran.
- **Ce que je voudrais** : que le flux de nuit recalcule les m² par service sur les mêmes locaux existants (déjà
  demandé par l'expert M2 en T23). En attendant, l'onglet de CON doit dire « Services de Constantinople non indexés
  (index du 09/12, avant le passage de CHM à CON) ».

### 10. Textes trop petits
- **Où** : le code compte 61 libellés en taille 9 fixe : en-têtes de colonnes, sous-lignes des chiffres, pieds de page,
  tous les « à confirmer », détails des chiffres en tête, textes de « Données à vérifier ». La charte (DECISIONS, C.3)
  fixe le minimum à 11. Sur les captures 01 et 05, les pieds gris se lisent mal ; en thème sombre (14), encore moins.
- **Ce que je voudrais** : 10 au minimum pour les sous-lignes de chiffres, 11 pour les phrases. Une seule ligne de
  légende en pied, et le reste dans Méthode.

### 11. Le tableau des blocs ne se prête pas à la comparaison
- **Où** : captures 07 et 12.
- **Ce que je vois** : tri alphabétique seulement, pas de ligne « total du site » sous les blocs, « 738 / 823 » sans
  pourcentage de locaux mesurés, des codes (Add, AdG, CH, CR…) sans nom en clair.
- **Ce que je voudrais** :
  - des en-têtes cliquables pour trier par locaux, par locaux sans surface ou par remplissage ;
  - une ligne de total du site ;
  - le pourcentage de locaux mesurés ;
  - le nom long du bloc en sous-ligne, si le référentiel en a un (à vérifier).

### 12. Périmètre : on me renvoie à quelqu'un d'autre pour ce que je sais
- **Où** : captures 01 et 13 : « 24 sites structurés dans les Business Units, dont 7 avec des locaux existants ; 88 blocs,
  dont 46 avec des locaux ; Liste des sites : 103 sites actifs. » Capture 07 : « 5 blocs des Business Units sans local
  encodé (8 étages) : EG, P, S, V, ZL (à inventorier ou hors périmètre). » Code du panneau d'un site sans local :
  « À inventorier, ou hors périmètre : question pour Anand. »
- **Pourquoi ça me gêne** : c'est moi qui sais si un bloc est hors périmètre, mais l'écran ne me laisse pas le dire.
  L'écart entre 24 et 103 sites n'est expliqué nulle part.
- **Ce que je voudrais** :
  - une case « hors périmètre / à inventorier » par bloc et par site, posée par le responsable de site (colonne à
    ajouter au référentiel, accord d'Anand) ;
  - sous les 17 sites sans local, une ligne repliée « sites actifs absents du référentiel ».

### 13. La coupe ouverte depuis le tableau ne montre rien du tableau
- **Où** : captures 15 et 17. Le panneau de droite est générique (« Inventaire des locaux, recherche et demandes de
  modification. »). Sur la coupe de Jolimont, les blocs sans local (EG, P, S, V, ZL) ressemblent aux autres.
- **Ce que je voudrais** :
  - les cases teintées selon le remplissage ou les locaux sans surface, avec une légende (c'est le « calque métier »
    prévu en DECISIONS §H.2) ;
  - les chiffres de l'étage choisi (locaux, m² connus, remplissage) dans le panneau de droite. Ils sont déjà chargés.

### 14. Déjà su, mon jugement
- **Bandeau rouge « division par zéro » sur Constantinople (11)** : pour moi, c'est **bloquant avant publication**.
  C'est la première chose que voit le responsable de Constantinople, et c'est celle que la direction retiendra.
- **Onglet Services : environ une minute la première fois** : acceptable si l'écran le dit. Le chargement affiche
  seulement « Lecture de l'index des services… », sans durée. Je voudrais « Première lecture : environ une minute ».
- **Pas de retour depuis la coupe** : aggravé par le point 6 (la tuile remet le tableau à zéro).

---

## 3. Ce qui manque pour mon métier

- Un historique quotidien par site et par bloc, avec les écarts depuis hier, 7 jours et 30 jours, et un objectif (taux
  et date).
- La liste des locaux à traiter, au niveau du local (sans surface, « à confirmer », risque Oui), exportable.
- L'impression ou un PDF d'une page de synthèse du site pour la direction.
- Le statut de confirmation des réponses posées en masse (qui, quand), local par local.
- Le droit de marquer un bloc ou un site « hors périmètre » ou « à inventorier ».
- Un responsable et une échéance pour chaque point de « Données à vérifier », filtrés sur mon site.
- Les m² par service sur la même base que les totaux.
- L'ouverture directe sur mon site.

## 4. À garder

- La date du calcul partout : sous-titre, case « Calcul des totaux », « Liste lue à », tuile (18). D'après le code,
  l'écran prévient si le calcul de la nuit manque (« Le calcul de cette nuit manque : chiffres du … ») et n'affiche
  rien, pas même zéro, si aucun total n'a été calculé.
- L'honnêteté des cases : « surface non renseignée » et jamais 0 m², « m² connus » avec le nombre de locaux mesurés,
  « vide » qui ne veut pas dire « sans risque », « sans objet » pour un site sans local.
- Les risques en « Oui sur réponses » avec la couverture (« 34 / 10 419 renseignés », 02), la phrase du groupe qui nomme
  les sites sans aucune réponse (CHL, CHN, CHT, CHW, KEN) et la mise en garde (« Il ne remplace ni l'inventaire
  amiante… »). Ils me protègent devant la direction.
- L'onglet À corriger, trié par locaux sans surface, avec le type de travail : « métré », « inventaire entier (aucun
  champ) », « métré, et réponses à confirmer » (03). C'est directement ma feuille de route pour CON et CHW.
- La navigation groupe → site → bloc → étage dans un seul écran, avec fil d'Ariane et croix de retour ; « Ouvrir la
  coupe » avec le bloc et l'étage déjà choisis (15).
- La liste repliée des sites sans local (13), cliquable.
- Le thème sombre (14), propre.

## 5. Mes trois demandes prioritaires

1. **Des chiffres qui se tiennent d'un écran à l'autre, et « à confirmer » jamais mélangé**
   - Ce que je demande :
     - l'écran de l'étage compte comme le tableau (67 locaux existants pour CHJ A N00, les fiches « Existe = Non »
       à part) ;
     - les pourcentages de À corriger ne comptent pas les réponses « à confirmer » ;
     - les cellules disent « 0 Oui · 382 à conf. » ;
     - les m² par service sont recalculés sur les mêmes locaux ;
     - la division par zéro de Constantinople est corrigée avant publication.
   - Critère : même nombre de locaux pour CHJ A N00 dans le tableau et sur l'écran de l'étage ; aucun bandeau rouge
     sur CON ; même valeur pour les produits dangereux du groupe dans Risques et dans À corriger.
2. **Sortir la liste des locaux à traiter**
   - Ce que je demande : un bouton sur À corriger (site ou bloc) qui produit un fichier Excel des locaux existants sans
     surface (numéro, nom, service, étage) et un autre pour les réponses « à confirmer », lien envoyé par e-mail ; un
     bouton « Imprimer » sur le panneau de droite.
   - Critère : pour CHW bloc A, le fichier contient les 25 locaux de la capture 12.
3. **Suivre l'avancement**
   - Ce que je demande : un historique quotidien par site et par bloc, écrit par le flux de nuit ; les écarts depuis
     hier, 7 jours et 30 jours sur le panneau du site ; un compteur « à confirmer » figé au constat du 10/12, qui ne
     baisse qu'à une vraie modification de fiche.
   - Critère : le lendemain de la saisie de surfaces sur des locaux de CON, l'écran affiche « + n locaux mesurés depuis
     hier », et le compteur « à confirmer » ne bouge que pour les fiches modifiées.
