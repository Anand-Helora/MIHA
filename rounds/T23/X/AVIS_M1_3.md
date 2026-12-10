# T23, tour 3 : avis de l'expert métier M1

Profil : responsable technique de site hospitalier (facility manager) et conseiller en prévention : amiante,
rayonnements X, produits dangereux, compartimentage et protection incendie. Question de fond : **puis-je me fier à ce
tableau pour agir** ? Agir veut dire, par exemple, préparer une visite, répondre à la direction, alimenter un dossier
d'intervention incendie ou dire à une équipe de maintenance où elle met les pieds.

## Ce que j'ai lu
- `rounds/T23/CONSIGNE.md` ; `rounds/T19/CONSIGNE.md` ;
- T19 : A (`PROPOSITION.md`, `CONFRONTATION.md`), B (`PROPOSITION.md`, `CONFRONTATION.md`), C (`PROPOSITION_v2.md`) ;
- captures v2 regardées : B1, B2, B2c, B2d, B4, B5, B6, B7, B8, B8b, B9, B9d, B12, B12b ; A6, A7, A8 ; C4 ;
- pour vérifier des faits : `docs/T12_journal_sharepoint.md` (colonnes du journal, locaux sans BU), `docs/FLUX_RECALCUL_BU.md`
  (règle et contrôle du flux), `docs/T13_journal_sharepoint.md` (Index de recherche), `tools/miha_t12.py` (libellés des champs).

## Sources des chiffres
| Repère | Fichier | Contenu |
|---|---|---|
| [BU] | `rounds/T23/data/bu_par_bloc.txt` | 402 lignes « Helora - Business Units » sommées par bloc ; calcul du flux `MIHA_CalculeLe` = 2026-12-09T23:00:15Z |
| [T19] | `rounds/T19/data/locaux_agregats.json` | relevé HEL-ISE du 09/12/2026, 20 h 40 |
| [J12] | `docs/T12_journal_sharepoint.md` | calcul de 21 h 08, locaux sans BU, colonnes du journal |
| [FLUX] | `docs/FLUX_RECALCUL_BU.md` | règle du flux, contrôle du 9/12 à 21 h 08 |

Je n'utilise aucun autre chiffre. Les sommes de [BU] ont été refaites à partir du fichier.

## Les risques du groupe aujourd'hui, d'après [BU]
Lecture : « Non » = renseigné − Oui ; « non renseigné » = locaux − renseigné.

| Rubrique | Oui | Non | Non renseigné | Couverture | Où sont les réponses |
|---|---:|---:|---:|---:|---|
| Amiante | 3 | 31 | 10 385 | 34 / 10 419 (0,3 %) | CHJ seul : bloc A 2 réponses (dont 1 Oui) sur 823 locaux ; bloc D 32 réponses (dont 2 Oui) sur 207 |
| Produits dangereux | 1 | 382 | 10 036 | 383 / 10 419 (3,7 %) | CHJ bloc A : 1 réponse (Oui) ; CON : 382 réponses (A 234, P 66, T 82), toutes « Non » |
| RX | 1 | 382 | 10 036 | 383 / 10 419 (3,7 %) | idem : CHJ bloc A 1 (Oui) ; CON 382 |
| Protection incendie (RF) | 449 avec un degré | — | 9 970 sans valeur | 449 / 10 419 (4,3 %) | CHJ 67 (A 36, D 31) ; CON 382 (A 234, P 66, T 82) |

Cinq sites, **4 573 locaux** (CHL 1 009, CHN 1 436, CHT 517, CHW 719, KEN 892), n'ont aucune réponse dans aucune de
ces quatre rubriques. Les 17 sites sans local existant n'ont, par construction, aucune donnée.

---

## Remarques

### 1. Bandeau et panneau d'un site : risques additionnés, RF rangé « à risque »
- **Où** : bandeau v2_B1, tuile « Réponses Oui à risque : 5 amiante, produits, RX » ; panneau d'un site (v2_B2, B4,
  B5), tuile « À risque : 69 RF · 5 Oui ».
- **Ce que je vois** : trois dangers sans rapport entre eux sont additionnés. La protection incendie est rangée dans la même
  tuile « à risque ».
- **Pourquoi c'est un problème** :
  - Amiante, rayonnements X et produits dangereux ne relèvent ni des mêmes acteurs, ni des mêmes registres, ni des mêmes
    actions. « 5 » ne déclenche aucune action et ne se compare à rien.
  - Un degré RF est une **mesure de protection passive** (parois, portes) : ce n'est pas un danger. Le ranger dans « à
    risque » brouille la lecture de quelqu'un qui prépare une intervention.
  - B a raison de ne pas dire « locaux » (un local peut cumuler), mais la somme reste sans usage.
- **Gravité** : gênant.
- **Proposition** :
  - remplacer la tuile par trois chiffres séparés, chacun avec sa couverture : « Amiante Oui 3 · sur 34 réponses »,
    « Produits dangereux Oui 1 · sur 383 », « RX Oui 1 · sur 383 » ;
  - mettre la protection incendie dans une tuile à part, intitulée « Protection incendie », avec le bouclier déjà dessiné
    par A et B : « 449 locaux avec un degré · 9 970 sans valeur » ;
  - colonnes [BU] : `MIHA_AmianteOui/Renseigne`, `MIHA_DangereuxOui/Renseigne`, `MIHA_RXOui/Renseigne`, `MIHA_RF`.

### 2. Les trois états Oui / Non / non renseigné : un atout chez A, perdu chez B
- **Où** : v2_A7 (panneau Risques de A) contre v2_B1 (panneau groupe de B, l'écran retenu).
- **Ce que je vois** :
  - A écrit « Oui 3 · Non 32 · non renseigné 9 994 », avec une barre de couverture. C'est exactement ce dont j'ai besoin.
  - B n'écrit que « réponse sur 35 des 10 029 » : le nombre de « Non » n'apparaît nulle part.
- **Pourquoi c'est important** :
  - un « Non » est une affirmation : quelqu'un a répondu « pas d'amiante ». Un vide n'affirme rien ;
  - mélanger les deux, c'est soit inventer une sécurité, soit cacher un travail fait.
  - C'est la question que pose la consigne : « non renseigné » contre « non ».
- **Gravité** : bloquant (l'écran retenu ne fait pas cette distinction).
- **Proposition** :
  - les trois états se calculent avec [BU], sans rien lire d'autre : `Non = Renseigne − Oui` et `NonRens = NbLocaux − Renseigne` ;
  - les afficher **à chaque niveau** (groupe, site, bloc, étage) pour l'amiante, les produits dangereux et le RX ;
  - pour la protection incendie, deux états seulement (« avec un degré » et « sans valeur »), puisque la liste de choix n'a
    pas de valeur « sans » (remarque 12). Les deux équipes écrivent déjà « sans valeur », jamais « non RF » : à garder.
  ```
  // syntaxe en-US ; o = Oui, r = renseignés, n = locaux existants
  LocRisqueTxt(o, r, n) = If(n = 0, "aucun local existant",
                            r = 0, "vide : aucune réponse sur " & n,
                            o & " Oui · " & (r - o) & " Non · " & (n - r) & " non renseigné")
  ```

### 3. Tableau des blocs : un « Oui » sans sa couverture, et un tiret trompeur
- **Où** : v2_B2 (blocs de Jolimont), v2_B7 (filtre amiante), v2_A8 (blocs A et D).
- **Ce que je vois** :
  - le bloc A affiche, dans la colonne « Amiante Oui », l'icône d'alerte et « 1 », sans couverture. D'après [BU], le bloc A n'a que **2 réponses amiante sur
    823 locaux** ; le bloc D en a 32 sur 207 ;
  - le pied de liste dit : « Tiret : aucun Oui parmi les fiches renseignées ». Or le même tiret s'affiche sur les blocs
    où **aucune** fiche n'est renseignée (B : 736 locaux, C : 407, G : 546… 0 réponse amiante).
- **Pourquoi c'est un problème** :
  - le tiret dit « vérifié, rien trouvé » là où personne n'a regardé ;
  - un « 1 » sans couverture laisse croire que le bloc A est inventorié.
  - Si une équipe de maintenance perce une gaine dans le bloc B en se fiant au tiret, c'est l'erreur que ce tableau doit
    empêcher.
- **Gravité** : bloquant.
- **Proposition** :
  - cellule de risque d'un bloc ou d'un étage : `If(r = 0, "vide", o = 0, "0 sur " & r, o & " sur " & r)`, en italique
    « vide » comme le fait déjà A ;
  - réserver le tiret au cas `r > 0 && o = 0`, ou le supprimer ;
  - `AccessibleLabel` : « Amiante : 1 Oui sur 2 réponses, 821 locaux non renseignés » ;
  - données : colonnes `*Oui` et `*Renseigne` des lignes [BU] de chaque bloc.

### 4. Couverture n/N des rubriques de risque par site : la vue de A doit entrer dans l'écran de B
- **Où** : v2_A7 (tableau sites × risques, avec « sur n » et « vide ») ; absent de B, dont le panneau groupe ne cite que
  Jolimont.
- **Ce que je vois** : A montre d'un coup d'œil que **seul un site** a des réponses (au relevé T19). B a abandonné cette
  vue. Ses phrases sont écrites en dur (« Ces quatre champs ne sont renseignés qu'à Jolimont ») et elles sont
  **fausses depuis la nuit** : CON a 382 réponses [BU].
- **Pourquoi c'est important** : avant de lire un « Oui », un responsable technique doit savoir sur quels sites la
  question a été posée. Aujourd'hui, 5 sites sur 7 (4 573 locaux) et les 17 sites sans local n'ont aucune réponse.
- **Gravité** : bloquant (une phrase fausse sur l'écran des risques coûte la confiance dans tout le reste).
- **Proposition** :
  - un onglet ou une vue « Risques » dans le panneau de droite : une ligne par site, quatre colonnes (Amiante, Produits
    dangereux, RX, RF) ;
  - chaque cellule « o sur r » ou « vide » (règle de la remarque 3), avec la ligne Groupe en tête, comme dans v2_A7 ;
  - en pied, phrase **calculée** : « Réponses dans 2 sites sur 24 : CHJ, CON. Aucune réponse dans 5 sites qui ont des
    locaux (4 573 locaux) ni dans les 17 sites sans local. »
  - données : `colLocSite`, sommes de [BU] par site.

### 5. Constantinople : 382 « Non » dont l'origine est à confirmer avant de les montrer comme des réponses
- **Où** : v2_B12 (Constantinople : « À risque : non renseigné »), à recalculer avec [BU].
- **Ce que je vois** ([BU]) :
  - CON a exactement le même nombre de réponses, par bloc, dans **trois champs indépendants** : produits dangereux, RX et
    protection incendie (A 234, P 66, T 82). Toutes les réponses produits dangereux et RX sont « Non ».
  - Aucune réponse amiante. Aucune surface (1 420 locaux, 0 m²).
  - Le compte RF du groupe a beaucoup bougé en une soirée : 69 au relevé de 20 h 40 [T19] (Jolimont seul), 244 au calcul
    de 21 h 08 [FLUX], 449 au calcul de la nuit [BU].
  - [J12] note que les 175 locaux CON ajoutés le 9/12 portent « 0 partout : valeur par défaut d'import » sur personnes,
    lits et fauteuils.
- **Pourquoi c'est un problème** :
  - si ces réponses viennent d'un import avec des valeurs par défaut, l'écran affichera « Non » sur 382 locaux. Ce serait
    une fausse assurance sur les produits dangereux et les rayonnements X d'un site hospitalier.
  - Un degré RF posé par défaut fausserait aussi un dossier d'intervention.
  - Côté chiffres : 382 des 383 réponses produits dangereux et RX du groupe viennent de CON. La couverture du groupe
    (3,7 %) est donc presque entièrement due à ce lot.
- **Gravité** : bloquant pour les chiffres de risque de CON, tant que l'origine n'est pas confirmée.
- **Proposition** :
  - question à Anand : d'où viennent ces valeurs (import, relevé de terrain, valeur par défaut d'une colonne) ? Je ne
    peux pas le trancher à partir des fichiers ;
  - en attendant, ajouter dans « Données à vérifier » une entrée datée : « CON : produits dangereux, RX et protection
    incendie renseignés sur les mêmes 382 locaux (A 234, P 66, T 82), amiante sur aucun, surface sur aucun : origine à
    confirmer » ;
  - sur les cellules de CON, écrire « 0 sur 382 · à confirmer » ;
  - toutes les phrases du panneau des risques doivent être **calculées** à partir de [BU], jamais écrites en dur
    (remarque 4).

### 6. Date du calcul et fraîcheur : visibles, contrôlées, et honnêtes sur ce qui n'est pas compris
- **Où** : sous-titre v2_B1 (« calculé le 09/12/2026 à 20:40 », petit, gris) ; v2_B9 et C4 (états de recalcul).
- **Ce que je vois** :
  - la date existe (atout), mais elle est loin des chiffres de risque et rien ne dit si elle est en retard ;
  - le calcul réel est `MIHA_CalculeLe` = 2026-12-09T23:00:15Z, soit 00:00 à Bruxelles (le flux démarre à 00:00,
    [FLUX]) ;
  - une fiche modifiée dans la journée (par exemple un local passé à « Amiante = Oui ») n'apparaît qu'après le calcul de
    la nuit suivante. La correction immédiate par MIHA proposée par C (§3.1) n'est pas construite.
- **Pourquoi c'est important** : quand je cite un chiffre de risque à la direction ou à un service externe, je dois
  pouvoir dire « au … à … ». Un tableau qui ne dit pas qu'il est en retard est pire qu'un tableau vide.
- **Gravité** : bloquant.
- **Proposition** :
  - à l'ouverture : `gLoc.CalcMin = Min(colBU, MIHA_CalculeLe)`, `gLoc.CalcMax = Max(colBU, MIHA_CalculeLe)`, affichées
    en heure locale (à vérifier dans Studio : 00:00 le 10/12, pas 23:00 le 09/12) ;
  - si `gLoc.CalcMax < Today()` : bandeau « Le calcul de cette nuit n'a pas eu lieu : chiffres du … ». Prévoir une marge
    pour la durée du flux, à fixer après sa mesure ;
  - si `gLoc.CalcMin <> gLoc.CalcMax` : « lignes calculées à des dates différentes ». C'est déjà la règle de B ;
  - à côté du titre du panneau des risques : « Chiffres de la nuit du … » ;
  - une ligne tirée du journal : « au moins n modifications de fiches depuis ce calcul, dont m sur des champs de
    sécurité ». Formule : `Filter('MIHA - Journal des locaux', 'Créé' > gLoc.CalcMax)`, puis `Champ` (remarque 14).
    Il faut écrire « au moins », parce que NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal
    (C, §3.3).

### 7. Contrôle de cohérence : des locaux existants qui ne sont comptés nulle part
- **Où** : v2_B2d (bloc PKG « hors BU ») et v2_A8 (« PKG hors coupe »), dans la version v2 ; dans [BU], PKG de Jolimont
  n'existe plus du tout.
- **Ce que je vois** :
  - [BU] somme 10 419 locaux ; HEL-ISE compte 10 421 locaux « Existe = Oui » (consigne T23). Il manque donc **2 locaux** ;
  - [J12] les nomme : Id 59004 « TEST » (BU « 29 ») et Id 59006 « Compacteur 1 » (BU « CHJ/PKG/S-2 », absente de la liste
    des BU) ;
  - au relevé T19, le seul local du bloc PKG portait un degré RF. Selon toute vraisemblance c'est ce compacteur, mais
    c'est à vérifier ;
  - d'autres écarts à Jolimont entre [T19] et [BU] : RF 69 → 67, amiante renseigné 35 → 34, produits dangereux et RX
    renseignés 3 → 1. Une partie tient aux locaux sans BU ; pour le reste, une fiche modifiée entre-temps est une
    hypothèse, pas un fait.
- **Pourquoi c'est un problème** : un local qui porte une information de sécurité incendie sort des totaux sans
  qu'aucun écran ne le dise. Le tableau ne peut pas prouver qu'il compte tout.
- **Gravité** : gênant.
- **Proposition** :
  - le flux calcule déjà ce contrôle (« somme des NbLocaux + locaux sans BU = nombre de Oui », [FLUX] étape 6) ;
  - lui demander d'écrire le nombre et les Id des locaux sans BU dans « MIHA - Paramètres » (clé `Locaux.SansBU`,
    proposée par C). Cela demande l'accord d'Anand ;
  - l'écran affiche alors : « 10 419 locaux comptés · 2 locaux existants sans ligne BU, non comptés (voir Données à
    vérifier) » ;
  - en attendant, une entrée datée au 10/12 dans « Données à vérifier ».

### 8. Liste des étages d'un bloc : il manque les colonnes de risque
- **Où** : v2_B2c (Jolimont, bloc A, 12 étages) et v2_B12b (CON, bloc T) : les colonnes sont vides et marquées
  « maquette », sans aucune colonne de risque.
- **Ce que je vois** : la maquette a été faite avant le flux. Aujourd'hui, chaque ligne [BU] est un étage et porte déjà
  locaux, m², amiante, produits dangereux, RX et RF.
- **Pourquoi c'est important** : l'étage est l'échelle à laquelle on prépare une intervention, on organise un
  compartiment et on délimite une zone de travaux. Savoir que le bloc A a 36 locaux RF ne dit pas à quel étage ils sont.
- **Gravité** : gênant.
- **Proposition** :
  - colonnes par étage : locaux, m² (n/N), RF, Amiante (o sur r ou « vide »), Produits dangereux, RX, avec la règle de la
    remarque 3 ;
  - un étage qui a au moins un « Oui » porte l'icône et le mot (jamais la couleur seule) ;
  - donnée : `Filter(colBU, Site = s && Bloc = b)`, aucune lecture de HEL-ISE.

### 9. Du compte au local : la liste des locaux concernés, au clic
- **Où** : v2_B7 (filtre « Amiante = Oui · 3 locaux dans 2 blocs ») : le filtre s'arrête aux blocs. B le prévoyait dans
  sa proposition P5.
- **Ce que je vois** : le tableau donne un compte, mais aucun numéro de local.
- **Pourquoi c'est important** : « 3 locaux amiante à Jolimont » ne permet ni de baliser une zone, ni de prévenir un
  sous-traitant, ni de vérifier la fiche. Pour l'amiante, je veux aussi voir **qui a répondu « Non »** : ce sont les
  réponses qui méritent qu'on vérifie leur source.
- **Gravité** : gênant.
- **Proposition** :
  - au clic sur un risque, lire HEL-ISE **seulement pour les étages dont la ligne [BU] a `Oui > 0`** (ou `Renseigne > 0`
    pour la liste complète). La requête est `StartsWith(Title, étage & "/")`, sur une colonne indexée, comme l'a chiffré C
    (§5) ;
  - aujourd'hui, cela fait : pour l'amiante, au plus 3 étages (blocs A et D de Jolimont) ; pour les produits dangereux et
    le RX, au plus 2 étages du bloc A ;
  - afficher le n° du local, son nom, l'étage et la valeur ; pour RF, le degré (30, 60, 90 ou 120), absent de [BU] ;
  - chaque ligne ouvre la fiche existante.

### 10. Ce tableau n'est ni l'inventaire amiante, ni un registre : il doit le dire
- **Où** : phrase de v2_A7 « Non renseigné ne veut pas dire sans risque » (atout) et phrase équivalente de v2_B1.
- **Ce que je vois** : la mise en garde porte sur le vide. Rien ne dit qu'un « Non » vaut ce que vaut sa source.
- **Pourquoi c'est important** :
  - à ma connaissance, la réglementation belge du bien-être au travail impose à l'employeur un inventaire de l'amiante
    tenu à jour. Le texte exact et son contenu sont **à vérifier** avec le SIPP ;
  - les rayonnements X relèvent de la réglementation de radioprotection et de l'organisation interne de l'hôpital, **à
    vérifier** aussi ;
  - si quelqu'un présente ce tableau comme l'inventaire, l'employeur s'expose : il compte des fiches HEL-ISE, pas des
    constats.
- **Gravité** : gênant.
- **Proposition** :
  - une phrase fixe sous le panneau des risques et dans « Méthode » : « Ce tableau compte les réponses encodées dans
    HEL-ISE. Il ne remplace ni l'inventaire amiante, ni les documents de radioprotection, ni le dossier de prévention
    incendie du site. Un « Non » vaut ce que vaut sa source. » ;
  - si Anand indique où se trouvent les documents officiels, y mettre un lien. Je n'en connais pas l'emplacement : il
    n'est pas dans les fichiers.

### 11. « Contrôlé » et « Surveillé » : peut-être des zones de radioprotection, absentes des risques
- **Où** : v2_B5, rubrique Sécurité du remplissage (« Contrôlé 3 · Surveillé 3 ») ; question ouverte de A (§4).
- **Ce que je vois** : ces deux champs Oui/Non ne sont comptés que dans le remplissage. [BU] n'a pas de colonne pour
  eux.
- **Pourquoi c'est important** : dans le vocabulaire de la radioprotection, on parle de « zone contrôlée » et de « zone
  surveillée ». Si c'est le sens de ces champs (**à confirmer** par Anand ou le service de radioprotection), un local RX
  sans son zonage ne donne qu'une information partielle.
- **Gravité** : gênant.
- **Proposition** :
  - aujourd'hui, avec les données existantes : « Méthode » dit « RX = champ “RX?” seul ; “Contrôlé” et “Surveillé” ne sont
    pas comptés dans les risques, leur sens est à confirmer » ;
  - plus tard, si le sens est confirmé : deux paires de colonnes `MIHA_*` (Oui, Renseigne) dans [BU], que le flux
    remplit. Cela demande l'accord d'Anand.

### 12. Protection incendie : il manque la valeur « sans »
- **Où** : v2_B8b et v2_A6, entrée « Protection incendie sans valeur “sans” » (atout : le défaut est dit).
- **Ce que je vois** : la liste de choix offre 30 / 60 / 90 / 120, sans valeur pour « pas d'exigence ». Les 9 970 vides
  [BU] mélangent « pas RF » et « pas encodé ».
- **Pourquoi c'est important** : pour un dossier d'intervention ou un contrôle du compartimentage, un vide n'apprend
  rien. La couverture RF ne pourra jamais atteindre 100 %, puisque les locaux sans exigence n'ont pas de réponse
  possible.
- **Gravité** : gênant (structurel, pas un défaut de l'écran).
- **Proposition** :
  - j'appuie la proposition A9 de A : ajouter une valeur « Sans » au choix. C'est une modification de liste, donc il faut
    l'accord d'Anand ;
  - d'ici là, l'écran garde « avec un degré / sans valeur » et ne parle jamais de couverture RF en pourcentage de
    « réponses ».

### 13. Blocs et étages sans aucun local encodé : un trou de couverture, pas un bâtiment sans risque
- **Où** : v2_B2 (« 19 blocs ») et listes de blocs : seuls les blocs qui ont des locaux sont affichés.
- **Ce que je vois** ([BU], lignes à 0 local) :
  - Kennedy : 8 blocs sans aucun local (F, G, H, L, P, Q, R, U ; 24 étages), pour 5 blocs encodés ;
  - Jolimont : 5 blocs (EG, P, S, V, ZL ; 8 étages) ;
  - Lobbes : ADL, PKG ; Nivelles : PKG ; Tubize : E ;
  - en plus, chacun des 7 sites qui ont des locaux a une ligne de bloc « NA », et CHJ, CHL, CHN ont une ligne « TOUS »
    (CHN : 9 étages).
- **Pourquoi c'est important** : un site paraît « couvert » alors que des bâtiments entiers n'ont aucune fiche. Pour la
  maintenance et la prévention, c'est la première chose à savoir avant de lire un pourcentage.
- **Gravité** : gênant.
- **Proposition** :
  - sous la liste des blocs d'un site, une ligne repliée « n blocs des Business Units sans local encodé », dépliable, en
    italique « aucun local encodé » ;
  - les mettre à part, sans zéro de risque ;
  - demander à Anand ce que sont « NA » et « TOUS », et les masquer avec une mention tant que ce n'est pas tranché ;
  - donnée : `Filter(colLocBloc, N = 0)`.

### 14. Changements : montrer d'abord ceux qui touchent la sécurité
- **Où** : v2_B6 (onglet Changements de Jolimont) et la ligne « Journal MIHA » du panneau groupe.
- **Ce que je vois** : l'onglet compte les lignes du journal et les demandes Heloise, sans les trier par nature.
- **Pourquoi c'est important** :
  - qu'un local passe de « Amiante = Oui » à « Non », ou qu'un degré RF disparaisse, je dois le savoir, et savoir qui l'a
    fait et pourquoi ;
  - un local passé à « Existe = Non » sort aussi des totaux de risque sans bruit.
- **Gravité** : gênant.
- **Proposition** :
  - le journal a les colonnes utiles : Champ, Avant, Apres, Motif, Origine, Créé, Créé par [J12]. `Champ` reçoit le
    libellé de la fiche (`tools/miha_t12.py`, COLS) ;
  - en tête de l'onglet, mettre « Changements sur la sécurité » :
    `Filter(colLocJournal, Champ in ["Amiante", "Produits dangereux", "RX", "Protection incendie", "Contrôlé", "Surveillé", "Existe"])`.
    Afficher le local, Avant → Après, le motif, l'auteur et la date ;
  - le journal est vide aujourd'hui (0 ligne) : l'écran l'écrit.
  - Rappel en pied : les modifications faites dans NoraH V2 ou directement dans SharePoint n'y sont pas.

### 15. Surfaces : la bonne prudence chez B, à garder pour l'Index par service
- **Où** : tableau des sites (v2_B1 : « Surface renseignée n/N », « aucune surface ») ; v2_B4 (surface par service,
  « source à trancher »).
- **Ce que je vois** :
  - atout : jamais « surface du site », toujours « renseignée » avec n/N ;
  - [BU] : 3 171 locaux sans surface, dont tout CHW (719) et tout CON (1 420), ainsi que le bloc N de Jolimont (197) ;
  - pour les services, la consigne désigne « MIHA - Index de recherche ». Or C a établi que cet index a été calculé le
    9/12 entre 6 h 40 et 7 h 05 **sans filtre Existe**, et qu'il n'est tenu à jour que par MIHA. Au relevé [T19], les
    lignes qui ne sont pas « Oui » portaient 7 082 m² (606 lignes, défaut D7 de A).
- **Pourquoi c'est important** : les m² servent à des contrats de nettoyage et d'entretien et à des estimations de
  maintenance. Une surface gonflée par des locaux qui n'existent pas, ou présentée comme la surface du site, fausse ces
  usages.
- **Gravité** : confort pour les sites ; gênant pour les services si l'Index est affiché sans mention.
- **Proposition** :
  - garder la règle de B ;
  - sous les surfaces par service, écrire la source et sa limite : « Index de recherche, calculé le 09/12, toutes lignes y
    compris Existe = Non, mis à jour par MIHA seulement » ;
  - ou attendre une source filtrée sur « Oui » (la petite liste proposée par C, §5).

### 16. Aide à la priorisation : croiser l'Index par service avec les réponses de risque, comme une piste de visite
- **Où** : nouvel encart possible dans l'onglet Risques d'un site.
- **Ce que je vois dans les données** :
  - Nivelles a des services « Imagerie/radiologie » et « Imagerie/Radio » (relevé T13, cité par A, D4), et aucune réponse
    RX [BU] ;
  - Lobbes a 1 816 m² en « zone technique » [T19], Kennedy 2 906 m² en « Service technique » [T19], et aucun de ces deux
    sites n'a de local avec un degré RF [BU].
- **Pourquoi c'est utile** : je ne peux pas visiter 10 419 locaux. Je veux commencer par les étages où une question de
  sécurité est probable et où personne n'a encore répondu.
- **Gravité** : confort.
- **Proposition** :
  - par site, une liste « étages à vérifier en priorité » : les étages dont l'Index porte un service dont le nom contient
    « imagerie » ou « radio », alors que la ligne [BU] a `RXRenseigne = 0` ; de même « technique » avec `RF = 0` ;
  - libellé obligatoire « piste de visite, d'après le nom du service », **jamais** « à risque » ;
  - les mots-clés se règlent dans une formule nommée ;
  - données : Index (`Title` = étage, `Nature` = « Service », `Valeur`) et `colBU`.

### 17. « Données à vérifier » et « Méthode » sont figés au relevé T19
- **Où** : v2_B8b (12 défauts, « relevé du 09/12/2026, 20:40 ») et v2_B8 (« Méthode » : « lecture de HEL-ISE en 34
  tranches de 2 000 Item_ID »).
- **Ce que je vois** :
  - les textes citent 10 029 locaux et le code CHM, alors que le défaut CHM est réglé et que [BU] compte 10 419 locaux ;
  - « Méthode » décrit une lecture par tranches que le flux de nuit a remplacée.
- **Pourquoi c'est un problème** : une seule phrase périmée sur une page de méthode suffit pour que je mette en doute
  les chiffres de risque à côté.
- **Gravité** : gênant.
- **Proposition** :
  - séparer deux listes :
    - **les défauts calculés à chaque ouverture** depuis [BU] : sites sans surface, blocs avec locaux mais 0 m², sites sans
      aucune réponse de risque, blocs sans local, cas de CON (remarque 5), écart de dates de calcul ;
    - **les constats datés**, chacun avec sa date : 606 lignes « Non » avec surface, 1 amiante = Oui hors périmètre,
      locaux sans BU tant que le flux ne les écrit pas ;
  - « Méthode » décrit le flux réel [FLUX] :
    - minuit, lecture complète, locaux « Oui » ;
    - règle de risque « renseigné = non vide » ;
    - RF = degré non vide ;
    - écart connu sur personnes, lits et fauteuils, comptés si > 0 [J12].

---

## Ce qui manque pour qu'un responsable technique se fie au tableau
1. **La date du calcul, à côté des risques**, une alerte si le calcul de la nuit manque, et « au moins n modifications
   depuis » (remarque 6).
2. **Oui / Non / non renseigné** pour chaque rubrique de risque, à chaque niveau (groupe, site, bloc, étage), et
   « vide » quand personne n'a répondu (remarques 2 et 3).
3. **La couverture n/N par site et par rubrique**, avec des phrases calculées (remarque 4).
4. **L'origine des réponses en masse** (CON) confirmée avant qu'un « Non » soit montré comme une réponse (remarque 5).
5. **Un contrôle de complétude** : locaux comptés contre locaux existants (2 sans BU aujourd'hui), blocs sans local
   listés (remarques 7 et 13).
6. **Une page Méthode à jour** et une mise en garde claire : ce n'est pas l'inventaire amiante (remarques 10 et 17).

## Résumé (10 lignes)
1. Les chiffres de risque existent par étage dans [BU] : amiante 3 Oui sur 34 réponses, produits dangereux et RX 1 Oui sur 383, RF 449.
2. 5 sites sur 7 (4 573 locaux) et les 17 sites sans local n'ont aucune réponse de risque.
3. B, l'écran retenu, a perdu les trois états Oui / Non / non renseigné de A : à rétablir partout (bloquant).
4. Le tiret des blocs dit « rien trouvé » là où personne n'a répondu, et le « 1 » du bloc A n'a que 2 réponses sur 823 (bloquant).
5. CON : 382 réponses identiques en nombre sur trois champs, aucune sur l'amiante ; origine à confirmer avant de montrer des « Non » (bloquant).
6. La date du calcul (10/12 00:00, heure de Bruxelles) doit être près des risques, avec une alerte de retard et les modifications non comprises (bloquant).
7. Risques séparés, RF à part comme protection ; colonnes de risque par étage ; liste des locaux au clic, par lecture des seuls étages concernés.
8. 2 locaux existants hors BU, dont un compacteur qui portait un degré RF : le tableau doit montrer son contrôle de complétude.
9. Changements : d'abord ceux qui touchent l'amiante, le RX, les produits, le RF et Existe, avec l'auteur et le motif (le journal a ces colonnes).
10. Mise en garde « pas l'inventaire amiante » ; Contrôlé et Surveillé, et la valeur « Sans » du RF, sont des questions pour Anand.

## Mes 5 priorités
1. **Trois états et couverture partout** : Oui / Non / non renseigné, et « vide » quand il n'y a aucune réponse, au groupe,
   par site, par bloc et par étage. Plus de tiret ambigu. La vue sites × risques de A entre dans l'écran de B, avec des
   phrases calculées (remarques 2, 3, 4).
2. **Fraîcheur affichée et contrôlée** : la date de `MIHA_CalculeLe` en heure locale près des risques, une alerte si le
   calcul de la nuit manque ou si les dates diffèrent, et « au moins n modifications depuis » tiré du journal (remarque 6).
3. **CON à confirmer** : l'entrée « Données à vérifier » et « à confirmer » sur les « Non » de CON, tant qu'Anand n'a pas
   donné l'origine des 382 réponses (remarque 5).
4. **Du compte au local** :
   - risques séparés, avec la protection incendie à part ;
   - colonnes de risque par étage, depuis [BU] ;
   - liste des locaux au clic, en lisant seulement les étages dont la ligne BU a un « Oui » (remarques 1, 8, 9).
5. **Complétude et traçabilité** :
   - « locaux comptés / locaux existants », avec les 2 locaux sans BU ;
   - blocs sans local listés à part ;
   - changements sur les champs de sécurité en tête de l'onglet Changements ;
   - mise en garde « ce n'est pas l'inventaire » (remarques 7, 10, 13, 14).
