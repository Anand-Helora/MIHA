# T24 — Essai d'usage du tableau de bord des locaux : profil « Chef de service hospitalier »

Profil joué : chef d'un service de soins à Jolimont (réseau Helora). J'ai peu de temps, je travaille sur un écran de PC de
bureau et je ne connais pas les codes des blocs par cœur. Je veux savoir où sont mes locaux, quelle surface ils font, ce qui
manque dans les fiches et quels risques ils portent (amiante, RX). Je dois aussi pouvoir en parler à la direction.

Matériel : les captures 01 à 18 de `rounds/T24/captures/`, ouvertes une par une, et le code de `rounds/T23/F1/`
(écran Scr_LocauxTB, fonctions Loc* et Ltb* de la section T23, tuile de Scr_Pole). Pour les écrans voisins (coupe, étage,
fiche du local), j'ai seulement vérifié dans le code ce qu'ils affichent. Quand un état ne figure sur aucune capture et que
je le déduis du code, je l'écris « d'après le code ». Les chiffres cités viennent tous des captures. Les temps du tableau
sont mes propres estimations d'utilisateur, pas des mesures.

Comme service d'exemple, j'ai pris « gériatrie » à Jolimont, l'un des services de la capture 09.

---

## 1. Tâches jouées

| # | Tâche | Chemin suivi | Réussie | Temps estimé | Gêne principale |
|---|---|---|---|---|---|
| 1 | Trouver les m² de mon service | Locaux, puis tuile « Tableau de bord des locaux » (18), Jolimont dans la liste de gauche (07), onglet Services (09), « gériatrie · 4 étages · 3 088 m² » | Partiel | 2 à 3 min la première fois, dont environ 1 min de chargement de l'onglet (déjà connu) | Ce chiffre ne vient pas de la même source que les totaux du site. En tête de l'onglet, un bandeau orange annonce 60 116 m² pour l'index contre 54 661 m² pour les Business Units, soit un écart de +5 455 m². Je ne sais donc pas quel chiffre donner. Il n'y a ni nombre de locaux par service ni recherche dans la liste, et les lignes ne sont pas cliquables. |
| 2 | Savoir dans quels blocs et à quels étages sont mes locaux | Services : la ligne « gériatrie » ne mène nulle part. J'utilise donc la recherche de l'en-tête (« CHJ gériatrie », sur le modèle de l'exemple « CHN reva »). D'après le code, on obtient une liste « Site · Bloc · Étage · n locaux · m² » et un clic ouvre l'étage filtré sur le service. | Partiel (pas de capture de la recherche) | 1 à 2 min | Il faut deviner qu'on passe par la recherche. L'exemple « A +1, CHN reva, CHJ/A/N00/013 » est incompréhensible pour moi. |
| 3 | Savoir si mes locaux contiennent de l'amiante | Jolimont, onglet Risques (10) : « Amiante 3 sur 34 ». Clic sur la ligne (panneau des étages qui ont au moins un Oui, d'après le code), clic sur un étage, puis écran de l'étage (16) : la liste des locaux n'a pas de colonne amiante et ne se filtre pas sur l'amiante. Il faudrait ouvrir les fiches une par une. | Non pour « mes » locaux | Plus de 5 min, sans réponse | On ne peut pas croiser un service et un risque. Pour 4 392 locaux de Jolimont, il n'y a « aucune réponse ». La case dit « vide », un mot que je lis d'abord comme « rien à signaler ». |
| 4 | Voir s'il y a du RX chez moi | Jolimont, Blocs (07) : bloc A, RX « 1 sur 1 ». Lien « Étages » (08) : N00 « 1 sur 1 ». Clic sur l'étage : écran de l'étage (16). | Partiel | 2 min | « 1 sur 1 » se lit comme « 100 % ». Je ne trouve pas quel local est concerné ni s'il appartient à mon service. |
| 5 | Voir ce qui manque dans les fiches | Jolimont, À corriger : tri par bloc, nombre de locaux sans surface, remplissage champ par champ (Surface, Amiante, Produits dangereux, RX, « Autres champs comptés ») | Partiel | 2 min | Rien n'est donné par service. « Autres champs comptés » ne dit pas quels champs manquent. Les mots « chantier » et « métré » ne me parlent pas. Un clic sur un bloc fait sortir du tableau. |
| 6 | Savoir qui corrige une fiche fausse | Tableau : rien. Méthode : rien. D'après le code, la « Carte d'identité » de la coupe donne « Responsable de site », « Prévention » et « BIM », et la fiche du local a un mode de modification (droits à vérifier). | Non sur le tableau | Je ne trouve pas seul | Le tableau désigne des erreurs (« Données à vérifier 20 », « à confirmer ») sans dire qui les corrige. Il ne cite qu'un prénom (« décision d'Anand », « question pour Anand ») que je ne connais pas. |
| 7 | Préparer une réunion avec la direction (chiffres de Jolimont) | Panneau Jolimont (07) : 4 426 locaux existants, 54 661 m² (3 624 / 4 426 locaux mesurés), 17,6 %, calcul du 10/12/2026 à 00:00, puis Risques (10) | Partiel | 5 min, plus le temps de faire et recadrer des captures d'écran | Rien pour imprimer ni exporter. Une capture d'écran embarque « Données à vérifier 20 », des constats techniques et le mot « Business Units ». |
| 8 | Comparer avec un autre site (Lobbes) | Liste de gauche : Lobbes 1 009 locaux, 14 976 m² connus (988 / 1 009), 20,6 %. Onglet Sites du groupe (01) : CHL « vide » dans toutes les colonnes de risques. | Oui pour les totaux, partiel pour les services | 1 min | La comparaison se fait bien d'un coup d'œil. Les services, eux, ne se comparent pas : il faut ouvrir l'onglet Services de chaque site et retenir les chiffres de tête. D'après le code et le constat de la nuit, Constantinople n'a aucun service dans l'index. |
| 9 | Imprimer ou exporter | Je cherche un bouton dans l'en-tête, dans le panneau de site et dans les onglets : il n'y en a aucun (le code ne contient ni impression, ni export, ni copie) | Non | — | Je dois tout recopier à la main ou faire une capture d'écran. |
| 10 | Comprendre un « à confirmer » (Constantinople) | Clic sur Constantinople (11) : bandeau rouge « Erreur : Opération non valide : division par zéro » (déjà connu). Onglet Risques : « 382 à confirmer » trois fois, la note de bas et le constat daté. | Partiel | 3 min | Je comprends qu'il ne faut pas se fier à ces réponses, mais pas pourquoi en mots simples, ni qui confirme, ni quand. L'en-tête annonce « dont 764 à confirmer » alors que les risques disent 382. La ligne « 382 Non » est suivie de « 0 / 1 420 renseignés ». |
| 11 | Savoir si les chiffres sont à jour | Sous-titre « Totaux calculés le 10/12/2026 à 00:00 par le flux de nuit », vignette « Calcul des totaux », lien « Relire », panneau Méthode (06) | Oui, avec effort | 1 min | La phrase utile (« une fiche modifiée après le calcul n'est comptée qu'au calcul suivant ») n'apparaît que dans Méthode. L'onglet Services date de la veille (index du 09/12/2026). « Liste lue à 07:30 » et « Relire » ne me disent pas grand-chose. |
| 12 | Voir le plan de mon étage puis revenir au tableau | Bloc A, Étages (08), N00, écran de l'étage (16) : plan d'architecte (« Indice B · 22/04/2014 », « Ouvrir le plan (PDF) »). Retour avec « ← Jolimont » vers la coupe, puis plus de retour. Je passe par « Locaux », puis la tuile, et me retrouve sur Total HELORA. | Partiel | 1 min pour le plan, 1 à 2 min pour retrouver ma place | Je perds le site, le bloc et l'onglet où j'étais. L'étage annonce « 201 locaux » alors que le tableau en comptait 67 pour le même étage (08). |
| 13 | Savoir ce qui a changé chez moi depuis hier | Onglet Changements (04) : « Aucun changement enregistré par MIHA depuis le calcul. Journal des locaux vide. NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal. » Pied : « Demandes Heloise : pas encore dans le tableau. » | Non | 30 s | L'onglet m'apprend surtout qu'il ne voit pas tout, ce qui ne m'avance à rien. |

---

## 2. Ce qui me dérange (du plus grave au moins grave)

**1. Les m² de mon service ne sont ni sûrs ni exploitables (capture 09 ; ltb_lblServH, ltb_galServ, ltb_lblServPied).**
- Ce que je vois : « Services de l'index : 60 116 m² ; surfaces des Business Units : 54 661 m² ; écart +5 455 m² ; 11 étages avec des locaux absents de l'index », en orange au-dessus de la liste. La colonne est titrée « m² de l'index ». Le pied de liste précise que l'index a été créé le 09/12/2026 à 04:06, qu'il compte les lignes « Existe = Non » et que « ses m² ne sont pas ceux des Business Units ». Les libellés sont repris tels qu'encodés (« Laboratoire » avec majuscule, « hopital de jour oncologie » sans accent). Aucune ligne n'est cliquable et le nombre de locaux n'est pas indiqué. L'onglet n'existe qu'au niveau du site, pas au niveau du bloc. Le panneau Méthode affirme pourtant que la règle du flux est « la seule source des chiffres du tableau », alors que cet onglet repose sur une autre source. C'est inexact.
- Pourquoi ça me gêne : c'est ma première question, et la réponse obtenue (3 088 m² pour gériatrie) n'est pas défendable devant la direction. Elle peut compter des locaux qui n'existent plus, ou en oublier sur les 11 étages absents de l'index. Si un même service est encodé sous deux orthographes, il apparaît sur deux lignes (à vérifier).
- Ce que je voudrais :
  - (a) Pour chaque service : son nombre de locaux, ses m² et, entre parenthèses, la part des locaux sans surface.
  - (b) Une ligne cliquable qui ouvre la liste des étages du service (bloc, étage, locaux, m²), puis l'étage filtré sur ce service. C'est déjà ce que font les résultats de la recherche de l'en-tête.
  - (c) Un champ « Chercher un service » au-dessus de la liste.
  - (d) Un titre de colonne en clair, par exemple « m² (inventaire de recherche du 09/12) », et une phrase dans Méthode sur cette source.
  - (e) À plus long terme, si Anand le décide : que le flux de nuit écrive aussi les m² par service des seuls locaux existants, sur la même base que les totaux.

**2. Je ne peux pas savoir si MES locaux ont de l'amiante ou du RX (captures 07, 08, 10, 16 ; ltb_galRisq, ltb_galRE, écran de l'étage).**
- Ce que je vois : à Jolimont, « Amiante 3 sur 34 », soit « 3 Oui · 31 Non · 4 392 non renseigné ». D'après le code, un clic sur la ligne ouvre la liste des étages qui comptent au moins un Oui, et un clic sur un étage ouvre l'écran de l'étage. Cet écran (16) liste 201 locaux avec seulement N°, Nom, Service et m². Il n'a ni colonne amiante ni filtre sur l'amiante : on ne filtre que sur le numéro, le nom ou le service. Dans le tableau, la case dit « vide » quand personne n'a répondu. Pour un bloc ou un étage, la colonne affiche « 1 sur 1 ».
- Pourquoi ça me gêne : c'est une question de sécurité pour mon personnel. La chaîne s'arrête juste avant le local. Ni le site, ni le bloc, ni l'étage ne croisent le risque avec le service. « 1 sur 1 » sonne comme « tout est contaminé », alors qu'il s'agit d'une seule réponse. « vide » sonne comme « rien », alors que cela veut dire « on ne sait pas ».
- Ce que je voudrais :
  - (a) Sur l'écran de l'étage, des colonnes Amiante, Produits dangereux et RX, plus un filtre « Amiante = Oui ». L'écran lit déjà tous les locaux de l'étage, donc aucune nouvelle lecture n'est nécessaire.
  - (b) Que le panneau des étages concernés ouvre l'étage déjà filtré sur ce risque.
  - (c) Dans les cases, « 1 Oui sur 1 réponse » au lieu de « 1 sur 1 », et « pas de réponse » au lieu de « vide ».
  - (d) Sous la mise en garde « Il ne remplace ni l'inventaire amiante… », le nom du conseiller en prévention du site, tiré de la Liste des sites comme dans la carte d'identité de la coupe.

**3. Le nombre de locaux change d'un écran à l'autre pour un même étage, Jolimont bloc A N00 (captures 08 et 16).**
- Ce que je vois : le tableau compte 67 locaux à N00 et 773 m² connus. L'écran de l'étage annonce « 201 locaux » et « Surface : 773 m² pour l'étage ». D'après le code, cet écran grise les locaux « Existe = Non » mais les compte dans son total (à vérifier). Les premières lignes s'appellent « test » ou « TEST », avec le service « test » ou « TEST » (001, 001.1, 002).
- Pourquoi ça me gêne : je ne sais pas lequel des deux chiffres est le bon, et des fiches d'essai au milieu de l'inventaire réel me font douter de tout le reste.
- Ce que je voudrais : sur l'écran de l'étage, le même compte que le tableau en titre (« 67 locaux existants »), puis le nombre total de fiches entre parenthèses, si l'écart vient bien des fiches « Existe = Non » (à vérifier). Les locaux non existants seraient repliés par défaut. Les fiches « test » doivent sortir de l'inventaire. C'est à décider par le gestionnaire de l'inventaire, pas dans l'écran.

**4. Je sors du tableau sans le vouloir et je perds ma place (captures 07, 15, 16, 18 ; ltb_btnLieu, ltb_btnCor, ltb_btnCoupe, tuile pol_btnTdb).**
- Ce que je vois :
  - Au niveau du groupe, un clic sur un site reste dans le tableau. Dans la liste des blocs d'un site, un clic sur la ligne d'un bloc ouvre la coupe, c'est-à-dire un autre écran. Seul le petit lien « Étages » à droite reste dans le tableau. Il en va de même dans l'onglet À corriger, où un clic sur un bloc ouvre la coupe.
  - Sur la coupe (15), le fil d'Ariane indique « Locaux > Pôle hospitalier > Jolimont », sans le tableau de bord (déjà connu). Sur l'étage (16), « ← Jolimont » ramène à la coupe.
  - Pour revenir, je passe par « Locaux » puis par la tuile. Celle-ci remet le tableau sur « Total HELORA » (le code repart d'une navigation vide) : je dois recliquer Jolimont, le bloc et l'onglet.
- Pourquoi ça me gêne : avec peu de temps, chaque aller-retour me coûte quatre ou cinq clics. Le même geste, cliquer sur une ligne, donne deux résultats différents selon le niveau.
- Ce que je voudrais :
  - (a) Un bouton « Retour au tableau de bord » sur la coupe et sur l'étage quand on y est arrivé depuis le tableau, qui ramène au même site, au même bloc et au même onglet.
  - (b) Une tuile qui rouvre le tableau là où je l'ai laissé. Le fil d'Ariane « Tableau de bord » permet déjà de revenir au groupe.
  - (c) Un clic sur la ligne d'un bloc qui montre ses étages dans le tableau, comme pour un site, et un petit lien « Coupe » séparé pour sortir.

**5. Rien pour imprimer, exporter ou copier (tous les écrans du tableau).**
- Ce que je vois : il n'y a aucun bouton de ce type. Le code ne contient ni impression, ni export, ni copie.
- Pourquoi ça me gêne : préparer une réunion avec la direction est l'usage le plus probable pour moi, et je finis avec des captures d'écran recadrées.
- Ce que je voudrais :
  - (a) Un bouton « Imprimer » dans le panneau du site ou du bloc, qui utilise l'impression de Power Apps sur l'écran courant, avec les panneaux techniques fermés.
  - (b) Un bouton « Copier le résumé » qui place dans le presse-papiers un texte prêt pour un courriel : site, date du calcul, locaux, m² connus et locaux mesurés, remplissage, risques sous la forme « Oui sur réponses » et mise en garde.
  - (c) Plus tard, « Exporter la liste (Excel) » des blocs, des étages et des services par un flux.

**6. Beaucoup de textes ne parlent pas à un non-informaticien (toutes les captures).**
- Ce que je vois, avec ce que je proposerais à la place :

| Où | Texte actuel | Ce que je comprendrais |
|---|---|---|
| Sous le titre (01) | « par le flux de nuit · locaux « Existe = Oui » de HEL-ISE » | « calcul automatique de la nuit · locaux en service de l'inventaire » |
| En-tête de colonne (01) | « Remplissage champs r / a » | « Fiches remplies · champs remplis / à remplir » |
| En-tête de colonne (01) | « Surface connue mesurés / locaux » | « Surface connue · locaux mesurés / tous les locaux » |
| Cases de risque (01, 07, 08) | « vide » | « pas de réponse » |
| Cases de risque (01, 07, 08) | « 3 sur 34 », « 1 sur 1 » | « 3 Oui sur 34 réponses », « 1 Oui sur 1 réponse » |
| Protection incendie (01, 07, 08) | « aucun degré » | « pas de degré encodé » |
| Panneau du site (07) | « 18 blocs avec des locaux sur 23 dans les Business Units » | « 18 blocs sur 23 ont des locaux » |
| Panneau du site (07) | « Pôle 1 » ; la coupe (15) dit « Pôle hospitalier » | le même nom partout : « Pôle hospitalier » |
| Pied des blocs (07, 12) | « Pseudo-blocs NA, TOUS : hors comptes » ; constat « TEST » et « Compacteur 1 » sans ligne BU | à réserver aux gestionnaires (voir le point 7) |
| À corriger (03) | « chantier », « métré », « inventaire entier (aucun champ) » | « à faire », « à mesurer », « fiches à remplir entièrement » |
| À corriger (03) | « CON · bloc T », « CHW · bloc C » | « Constantinople · bloc T », « Warquignies · bloc C » |
| Onglet Sites du groupe (01) | codes en gros (« CHJ »), nom en petit (« Jolimont ») ; la liste de gauche fait l'inverse | le nom d'abord partout, le code ensuite |
| Services (09) | « Services de l'index », « m² de l'index » | « m² selon l'inventaire de recherche du 09/12 » |
| Changements (04) | « Aucun changement enregistré par MIHA… NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal. » ; « Demandes Heloise : pas encore dans le tableau. » | « Les modifications faites ailleurs que dans cette appli n'apparaissent pas ici. » |
| Plusieurs endroits (05, 10, 11, site sans local) | « décision d'Anand », « question pour Anand », « à confirmer par Anand » | une fonction : « le BIM support » ou « le gestionnaire de l'inventaire » |
| Données à vérifier (05) | « drapeau calculé », « motif uniforme », « valeur posée en masse », « ligne BU », « L'écran affiche : … jamais 0 ni tiret » | à réserver aux gestionnaires |
| Panneau des étages à risque (code) | « Étages dont la ligne BU compte au moins un Oui » | « Étages où au moins un local est déclaré avec ce risque » |
| Recherche (en-tête) | « Aller à : A +1, CHN reva, CHJ/A/N00/013 » | « Chercher un service, un local ou un étage (ex. : gériatrie) » |
| Bouton de thème | « Vert sombre » en clair, « Thème clair » en sombre | « Thème sombre » et « Thème clair » |
| Écran de l'étage (16) | « lecture en 982 ms » ; « Actualiser », alors que le tableau dit « Relire » | supprimer la durée ; un seul mot pour les deux écrans |

- Pourquoi ça me gêne : je passe mon temps à décoder, et je ne peux pas montrer ces écrans à la direction tels quels.
- Ce que je voudrais : un relevé des textes visibles, réécrits en clair. Les termes techniques peuvent rester dans les infobulles et dans Méthode.

**7. « Données à vérifier 20 » m'inquiète sans me concerner (bouton présent sur toutes les vues du tableau, panneau en capture 05 ; ltb_btnVerifier, ltb_galVer).**
- Ce que je vois : un triangle orange et « 20 » en haut de chaque vue, même sur Jolimont. Le panneau mêle des points de calcul, de référentiel et de sécurité sur tout le groupe, avec des phrases du type « L'écran affiche : … ».
- Pourquoi ça me gêne : je ne sais pas si mon service est touché. Le seul effet est que je doute de tous les chiffres.
- Ce que je voudrais : quand un site est affiché, que le compteur et la liste ne retiennent que les points de ce site (par exemple « Jolimont : 2 points »). Les points du groupe resteraient dans un panneau « Qualité des données » pour les gestionnaires. Il faudrait aussi retirer les lignes « L'écran affiche » de la vue courante.

**8. Le tableau ne dit jamais qui corrige une fiche fausse (tout le tableau ; carte d'identité de la coupe d'après le code).**
- Ce que je vois : aucune mention d'un responsable ni d'une démarche. Les noms utiles (« Responsable de site », « Prévention », « BIM ») sont dans la carte d'identité de la coupe, deux écrans plus loin.
- Pourquoi ça me gêne : si je repère une erreur dans mes locaux, je ne sais pas à qui m'adresser.
- Ce que je voudrais : dans le panneau du site, une ligne « Une fiche fausse ? Ouvrez l'étage puis la fiche du local, ou contactez le responsable de site : [nom] ». Les données viennent de la Liste des sites, déjà lue pour la carte d'identité.

**9. Les « à confirmer » sont ambigus (captures 01, 02, 11 ; ltb_galKpi, ltb_lblRisqN).**
- Ce que je vois : la vignette Remplissage dit « dont 764 à confirmer » alors que les risques disent « 382 à confirmer ». Pour Constantinople, la ligne « 0 Oui · 382 Non, dont 382 à confirmer · 1 038 non renseigné » est suivie, sous la barre, de « 0 / 1 420 renseignés ». La note parle de « motif uniforme ».
- Pourquoi ça me gêne : deux nombres différents pour la même chose, et « 382 Non » posé à côté de « 0 renseignés ». Je ne sais pas non plus qui confirme ni quand.
- Ce que je voudrais :
  - (a) Le même nombre partout, avec l'unité : « 382 locaux à confirmer (764 réponses) ».
  - (b) Une phrase simple : « Ces 382 locaux portent tous la même réponse « Non », peut-être posée en une seule fois pour tous : ne pas s'y fier tant qu'elle n'est pas vérifiée. »
  - (c) Qui vérifie, désigné par sa fonction.

**10. Le bandeau rouge « Erreur : Opération non valide : division par zéro » (capture 11, déjà connu).**
- Mon avis : du point de vue d'un utilisateur, ce bandeau bloque la publication. Un message rouge en haut de l'écran fait croire que les chiffres affichés dessous sont faux.

**11. La fraîcheur est bien dite, mais en trop d'endroits et avec deux dates (captures 01, 06, 09, 16).**
- Ce que je vois :
  - « Totaux calculés le 10/12/2026 à 00:00 », « Liste lue à 07:30 », « Relire » et la vignette « Calcul des totaux ».
  - L'onglet Services repose sur un index modifié le 09/12/2026 à 06:20.
  - L'écran de l'étage dit « lus à 07:31 » et « Actualiser ».
  - La règle utile pour moi ne figure que dans Méthode.
- Pourquoi ça me gêne : je ne sais pas si cliquer sur « Relire » change quelque chose. Je ne sais pas non plus si ma correction d'aujourd'hui sera visible.
- Ce que je voudrais :
  - sous la date du calcul, une phrase en clair : « Chiffres de cette nuit. Une fiche corrigée aujourd'hui sera comptée demain matin. » ;
  - la date de l'index affichée dans le titre de l'onglet Services ;
  - un seul mot, « Actualiser » ou « Relire », sur tous les écrans.

**12. L'onglet Changements ne m'est d'aucune aide (capture 04).**
- Ce que je vois : un journal vide et l'aveu qu'il ne voit ni les modifications faites dans la V2, ni la saisie directe, ni les demandes Heloise.
- Pourquoi ça me gêne : un onglet qui dit surtout ce qu'il ne sait pas occupe de la place pour rien.
- Ce que je voudrais : le masquer tant que le journal ne couvre pas les principales façons de modifier une fiche. Sinon, le renommer « Modifications faites dans MIHA » et ajouter la date de la dernière.

**13. Les blocs sont désignés par des codes que je ne connais pas (captures 07, 15).**
- Ce que je vois : les blocs s'appellent A, Add, AdG, B, C, CH, CR, CU, EBT, EC, ZL… sans aucune description.
- Pourquoi ça me gêne : je ne sais pas dans quel bloc se trouve mon service. Les tâches 3 à 5 passent toutes par ces codes.
- Ce que je voudrais : sous le code de chaque bloc, ses deux ou trois principaux services d'après l'index, ou le nom usuel du bloc s'il existe dans les référentiels (à vérifier).

**14. Les textes sont petits et les pieds de liste chargés (toutes les captures).**
- Ce que je vois : d'après le code, 61 libellés sont en taille 9, dont tous les pieds de liste, les constats et la mise en garde sur les risques. Sous les blocs de Jolimont (07), trois paragraphes se suivent.
- Pourquoi ça me gêne : sur un écran de bureau, je ne lis pas ces lignes. Or c'est souvent là que se trouve l'explication.
- Ce que je voudrais : au plus une phrase utile en taille 10 ou plus. Le reste irait dans une infobulle ou dans Méthode.

**15. Méthode est longue et rédigée pour l'équipe technique (capture 06).**
- Ce que je vois : douze rubriques, avec des formules comme « règle v2 de T19 », « Item_ID », « Titre HAP » ou « Le tableau dit qu'il manque 24 h et 30 min après le dernier calcul ».
- Pourquoi ça me gêne : je n'y trouve pas en trente secondes ce que je cherche.
- Ce que je voudrais : en tête, trois lignes « En bref » :
  - « Chiffres de la nuit, locaux en service seulement. »
  - « Vide = personne n'a répondu, pas « sans risque ». »
  - « Ce tableau ne remplace pas l'inventaire amiante ni les documents de radioprotection. »

  Le détail viendrait ensuite.

**16. Le groupe affiche deux fois les mêmes colonnes (capture 01).**
- Ce que je vois : la liste de gauche et l'onglet Sites répètent les mêmes colonnes (locaux, surface, remplissage).
- Ce que je voudrais : au niveau du groupe, que l'onglet Sites ne garde que les risques, ou qu'il ouvre directement l'onglet Risques. C'est un point mineur.

---

## 3. Ce qui manque pour mon métier

- Une vue « mon service » : locaux, m² sur la même base que les totaux, emplacement (bloc et étage), risques et champs manquants.
- Les risques jusqu'au local, avec un filtre par risque sur l'écran de l'étage.
- Un retour au tableau depuis la coupe et l'étage, en gardant la position.
- L'impression, la copie d'un résumé et l'export.
- Qui contacter pour une fiche fausse et pour l'amiante : responsable de site, prévention.
- Une version des textes en langage courant, avec les noms de sites plutôt que les codes.
- La comparaison d'un même service entre sites. La recherche « gériatrie » dans tous les sites existe d'après le code, mais sans total par site.

## 4. À garder

- L'honnêteté des chiffres : « surface non renseignée » plutôt que 0 m², « m² connus » accompagné de « mesurés / locaux », un risque sans réponse qui n'est jamais affiché comme 0.
- La mise en garde « Ce tableau compte les réponses encodées dans HEL-ISE. Il ne remplace ni l'inventaire amiante… ».
- La date du calcul visible partout : sous-titre, vignette, tuile (« 10 419 locaux existants · totaux du 10/12/2026 à 00:00 »).
- La liste des sites toujours visible à gauche, avec un total HELORA en bas, pour comparer d'un coup d'œil.
- La protection incendie mise à part (« une protection, pas un danger »).
- Le clic sur un risque qui a des Oui pour obtenir les étages concernés.
- Le fil d'Ariane interne au tableau et la croix pour remonter d'un niveau.
- Sur l'écran de l'étage : le plan d'architecte en PDF avec son indice et sa date, l'historique de l'étage, le filtre par service.
- La coupe, avec le bloc choisi mis en évidence.
- Le thème sombre, lisible (14).

## 5. Mes trois demandes prioritaires

1. **Une vraie réponse à « combien de m² et où sont les locaux de mon service »**. Dans l'onglet Services : nombre de locaux et m² par service, sur une base claire et datée ; un champ de recherche ; un clic sur un service pour voir ses étages (bloc, étage, locaux, m², risques de l'étage), puis l'étage filtré sur ce service. Le dernier pas existe déjà pour la recherche.
2. **Les risques jusqu'au local**. Sur l'écran de l'étage, des colonnes Amiante, Produits dangereux et RX avec un filtre « Oui ». Depuis le panneau d'un risque, l'étage s'ouvre déjà filtré. Dans les cases, « 1 Oui sur 1 réponse » et « pas de réponse » au lieu de « 1 sur 1 » et « vide ». Le nom du conseiller en prévention du site figure sous la mise en garde.
3. **Sortir les chiffres pour une réunion, sans jargon**. Des boutons « Imprimer » et « Copier le résumé » dans le panneau du site. Les textes visibles réécrits en clair (pas de « Business Units », « HEL-ISE », « flux », « Anand », ni de codes de site seuls). « Données à vérifier » limité au site affiché. Juste après ces trois demandes : un bouton « Retour au tableau de bord » sur la coupe et l'étage, qui garde ma place.
