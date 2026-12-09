# T20, tour 2 — Revue du code et des maquettes de la table A par la table B

Profils appliqués : **code-reviewer** (un constat = un endroit, un scénario, une gravité défendable, confiance > 80 % ; pas de
remarque de style) et **silent-failure-hunter** (erreurs avalées, valeurs de repli qui cachent un problème, état affiché sans
avoir été vérifié). Réponses d'Anand de 22 h 17 prises en compte.

## Portée : deux lectures, parce que A a refait son code pendant ce tour

1. **Livraison du tour 1 de A**, lue au début du tour 2 : `PROPOSITION.md`, `patch_tools.py`, `t20_a.py`, `essai_a.py`,
   `generation_a.py`, maquettes m1 à m10. `essai_a.py` relancé tel quel : « Résultat : OK ». Les constats du §1 viennent de cette lecture.
2. **Relecture à 22 h 40**, après la reprise : A était en train de livrer sa v2 (`t20_a.py` et `patch_tools.py` de 22 h 37,
   `essai_a.py` de 22 h 35, maquettes m1 à m13 de 22 h 32 ; `PROPOSITION.md` encore celle de 22 h 03). J'ai relu `t20_a.py` en entier
   et `patch_tools.py`, et regardé m4, m11 et m12. Le fichier du tour 1 a été remplacé : les constats du tour 1 sont donc situés
   par fonction ou constante. Les numéros de ligne cités sont ceux de la v2 de A, vérifiés à 22 h 40 ; A peut encore les déplacer.

## 1. Défauts trouvés chez A (tour 1), et leur état dans la v2 de A

| # | Gravité | Endroit (tour 1) | Constat (entrée, état, effet) | Correction | v2 de A (22 h 40) |
|---|---|---|---|---|---|
| A1 | moyenne | `enregistrer_fx` | Aucun contrôle de conflit. Deux administrateurs modifient la même ligne : le second écrase le premier sans le savoir (quatre sont prévus, et aujourd'hui tout éditeur du site peut modifier). | Relire la ligne par ID (déjà faite pour le `Patch`) ; si `'Modifié'` a changé, ne rien écrire et dire qui, quand. | **corrigé**, l. 371-397 (ligne absente l. 381, conflit l. 383-388) |
| A2 | moyenne | `charge_fx` | `ForAll` posé directement sur la liste. Le 08/12, dans cette appli, un `ForAll` sur une liste SharePoint a rendu des colonnes vides (`tools/miha.py`, garde). Une `Valeur` vide se serait affichée « désactivé » : erreur silencieuse. | Lire des enregistrements entiers dans une collection, puis `ForAll` sur la collection. | **corrigé**, l. 329-337 (`colPrmSrc`) |
| A3 | moyenne | `charge_fx` | Type inconnu, ou Choix sans options : l'éditeur devenait un champ texte libre. Un administrateur pouvait écrire « oui » dans un réglage que les lecteurs du lot 2 ne reconnaîtraient pas. | Lecture seule, avec la raison. | **corrigé**, l. 341-343 (`Ed: "aucun"`) et l. 550-554. Retiré de mon constat : un Type vide pris pour « Texte » (l. 338) suit le défaut de la colonne, qui est obligatoire (schéma T18 C, l. 108). |
| A4 | moyenne | `_qui`, lien Relire | Relire était visible pendant des saisies non enregistrées. `ClearCollect` les effaçait toutes sans un mot. | Cacher Relire tant qu'une saisie est en cours. | **corrigé**, l. 475 |
| A5 | faible | `ParamNum`, `ParamTexte` | « 0,15 » saisi à la main dans SharePoint s'affichait « 15 % ». Or le flux d'export et le lot 2, qui lisent `Value(x, "en-US")`, y voient 15. Aucune borne : « 10 » pour un pourcentage donnait « 1 000 % ». | Signaler au lieu de corriger : « illisible : 0,15 », « hors limites : 10 ». | **corrigé**, l. 105-108 (`ParamLu`, `ParamConforme`), l. 123, l. 347-350 |
| A6 | faible | `ParamTexte` | Valeur vide → « désactivé », même quand la valeur par défaut n'est pas vide : une valeur invalide passait pour un choix. | « désactivé » seulement si le défaut est vide. | **corrigé**, l. 127-128 (« vide »), l. 348 |
| A7 | faible | « Votre accès » | Lecture impossible : le panneau affirmait « Lecture seule » pour un droit jamais lu. | « Connu après lecture ». | **corrigé**, l. 428 |
| A8 | faible | `enregistrer_fx` | Ligne supprimée entre la lecture et l'écriture : un `LookUp` vide servait de base au `Patch`, et le message d'échec ne disait pas pourquoi. | Tester `IsBlank(f)`. | **corrigé**, l. 381 |
| A9 | faible | horizon du planning | « 0 mois » se lit « aucun horizon », alors que 0 veut dire « calé sur les dates ». | Un texte du zéro pour chaque réglage. | **corrigé**, l. 83, 91, 128 |
| A10 | faible | `ParamListe` | GUID vide : le lien Historique était masqué partout, alors qu'il est connu depuis 21 h 35. | Le renseigner. | **corrigé**, l. 99, 147, 403 |
| A11 | cosmétique | `DESC_W2` | Description coupée à deux lignes alors que la ligne a la place d'une troisième (m4 : « …et que le b… »). | Trois lignes. | **ouvert**, l. 411-412 ; visible en m4 et m11 |
| A12 | très faible | `OnVisible` de Scr_Projets | Le `Patch` de `gNav` faisait passer le voile « Ouverture du module Projets… » sans rien lire. | Sans objet si `gNav` n'est pas touché. | **sans objet** (l. 197-206) |
| A13 | à reprendre | rail du module | Réponse d'Anand 1 : retour au choix du pôle. | `Navigate(Scr_Pole, …)`. | **fait**, l. 204-206 |
| A14 | à reprendre | `LIBELLES` | Réponses 2 et 3 : Justificatif devient règle fixe, adresse non modifiable. | Retirer les options du Justificatif. | **fait**, l. 93, 95 |
| A15 | cosmétique | `_qui` | Hauteurs prises sur le pire des textes : un trou sous « Aujourd'hui » et sous « Historique ». | Hauteur selon le texte affiché. | **ouvert**, l. 452-470 ; visible en m4, m11, m12 |

### Constats nouveaux sur la v2 de A

| # | Gravité | Endroit (v2) | Constat | Correction |
|---|---|---|---|---|
| N1 | faible (SFH) | l. 419-420, 570, 611-613 | La saisie est directe sur toutes les lignes : m4 montre « 3 modifications non enregistrées ». Le retour « Projets », le fil d'Ariane ou le rail quittent pourtant l'écran sans prévenir. Au retour, l'`OnVisible` relit la liste (`ClearCollect(colPrm…)`) : les saisies disparaissent sans un mot. Rien de faux n'est écrit, mais c'est une perte silencieuse, d'autant plus probable que plusieurs saisies peuvent attendre. | Le plus simple : compléter le compteur (« … non enregistrées : quitter l'écran les abandonne »), comme mon pied de panneau. Ou ne pas relire à l'`OnVisible` tant que des saisies attendent. |
| N2 | cosmétique | l. 550-554 | Une ligne Texte verrouillée affiche « règle fixe » : c'est le cas de l'adresse de MIHA, qui n'est pas une règle (réponse d'Anand 3 : « la ligne devient non modifiable »). | « fixé dans la liste » pour un Texte, comme chez moi. |

Note : la `PROPOSITION.md` de A date encore de 22 h 03. Elle décrit la v1 (Projets pose `gNav.Metier`, pas de contrôle de
conflit, options du Justificatif). A est sans doute en train de la mettre à jour.

Verdict (format code-reviewer). Tour 1 : CRITICAL 0, HIGH 0, MEDIUM 4 (A1 à A4), LOW 6, cosmétiques 3 → **WARNING**.
v2 de A à 22 h 40 : CRITICAL 0, HIGH 0, MEDIUM 0, LOW 1 (N1), cosmétiques 3 (A11, A15, N2) → **APPROVE**, avec N1 recommandé.

## 2. Ce que A fait mieux, et que je reprends dans ma v2

| Reprise | Chez A | Chez moi en v1 | v2 |
|---|---|---|---|
| Bouton plein lisible (ADR-ACC-001 de A) | texte et anneau de focus `If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)`, focus 3 px | `SurAccent` sur `AccentTexte` : **2,90:1 en clair** ; focus `Focus` = `AccentTexte` en sombre : **invisible** | repris (`SUR_PLEIN`) ; vérifié par l'essai (§11) |
| Bord des champs (WCAG 1.4.11) | `Encre2` en clair | `Bouton` : 2,44:1 sur `Fond` en clair | repris (`BORD`), champs et pastilles |
| Texte d'erreur | `Danger` | `Chaud` : 4,42:1 sur `Surface` en clair (texte de 10 pt) | `Danger` pour les erreurs ; « Aujourd'hui » et « modification en cours » en `Encre`, avec un point chaud |
| Droit lu sans bloquer | `IfError(DataSourceInfo(…), false)` | `DataSourceInfo` nu dans la lecture | repris |
| « Lue le … · Relire » | pied de la colonne de droite | relecture seulement après une erreur | repris, **caché pendant une saisie** (A4) |
| Sous-titre utile | « tous à leur valeur par défaut » / « n diffèrent… » | « lus le … » | repris |
| Noms de colonnes | dictionnaire `COL` et variante complète (`'Clé'`, `ValeurParDefaut`, `TypeValeur`, `Unite`) | seule la clé était variable | repris (`COL`, `COL_VARIANTE`, `lecture(c)`), vérifié par l'essai (§10) |
| Contrôle préalable dans Studio | étiquette de test des noms avant tout collage | absent | repris dans ma PROPOSITION, §9.2 |
| Liens texte | surface de clic `bouton()` avec focus (ADR-ACC-002 de A) | « Réessayer » était une étiquette cliquable | repris (`lien()`) |
| Guillemets | `«` et `»` liés par des espaces insécables | « » seul en début de ligne (vu en v1, maquette 3) | repris (`insecables()`) |
| Essai | mutations volontaires, contrastes mesurés | absents | repris : 6 mutations, 13 paires de contraste. En mesurant, j'ai trouvé chez moi la pastille choisie, `AccentTexte` sur `Actif` = 4,45:1 en clair : texte désormais en `Encre`, bord de 2 px |

Ce que A fait autrement et que je **ne** reprends **pas** :
- **Saisie directe sur toutes les lignes**, avec un compteur. C'est plus proche de la maquette T18 A5, avec un clic de moins. Je garde
  une ligne à la fois : il n'y a jamais plusieurs saisies en attente que Relire, un changement de groupe ou la sortie de l'écran
  pourraient perdre (A4, N1), et le focus reste simple. Les deux tiennent ; l'arbitre choisit.
- **Bascule `BasculeSvg`** pour Oui/Non et **liste déroulante** pour Choix : c'est équivalent à mes pastilles, qui servent aux deux types.

## 3. Désaccords : ma position

Les trois points sont réglés : A a repris ma position sur les deux premiers dans sa v2, et nous étions d'accord sur le troisième.
Voici les raisons, pour l'arbitre.

### 3.1 Entrer dans Projets sans toucher `gNav` (A posait `gNav.Metier = "projets"`)
Je garde mon choix ; A l'a repris (v2, l. 197-206 de `t20_a.py` ; l. 49-63 de son `patch_tools.py`, avec la même `gGardeProjets`).
1. **L'invariant tient par construction, pas par compensation.** `gNav.Metier` vaut toujours un métier à site. Aucune formule
   de l'appli ne pose `Metier: "projets"`, et mon essai le vérifie : une mutation qui le pose dans Scr_Etage est détectée.
   Au tour 1, A devait remettre un métier à chaque sortie du module (rail, « Aller à », `OnVisible`), et la garde lisait le métier.
2. **Le lot 2 ajoutera des sorties du module vers des lieux** (site d'un projet depuis l'Atlas, locaux d'un projet). Avec
   `Metier = "projets"`, chaque nouvelle sortie oubliée ouvrirait Scr_Coupe sur le métier Projets. Le fil afficherait alors
   « Projets › Pôle… » et la tuile d'accès « Projets… en préparation ». Cette erreur ne se verrait qu'à l'aperçu.
3. **Le coût est faible** : deux remplacements (emblème de l'en-tête, entrée active du rail) et une variable de garde.

### 3.2 Contrôle de conflit avant `Patch` (absent chez A au tour 1)
Je le garde ; A l'a ajouté dans sa v2 (l. 380-388). Il ne coûte rien : la ligne est de toute façon relue par ID pour servir de base
au `Patch`. Le risque est réel : quatre administrateurs sont prévus, et aujourd'hui tous les éditeurs du site peuvent modifier la
liste. Sans contrôle, l'écrasement est silencieux, ce qui est la définition même d'une erreur silencieuse. Avec le contrôle, rien
n'est écrit, la ligne relue s'affiche et le message dit qui a modifié la ligne, et quand. La comparaison porte sur `'Modifié'`, lu
par la même source au même format. Les deux essais simulent le cas.

### 3.3 `Title` ou `'Clé'`
Accord : `Title` par défaut, que Power Apps accepte. L'appli emploie déjà ce nom interne pour des listes dont le titre s'affiche
« Titre ». La variante est prête des deux côtés, avec les mêmes noms (`COL_VARIANTE`), et la vérification se fait dans Studio avant
tout collage (étiquette de test, procédure de A). Les deux écrivent `'Type'` entre apostrophes : `Type` est aussi un mot de Power Fx
(types nommés d'App.Formulas).

## 4. Ma v2 (mêmes fichiers)

- Reprises du §2 et réponses d'Anand de 22 h 17. Le rail du module ramène au choix du pôle. Justificatif devient une règle fixe
  (options retirées, cadenas « règle fixe »). L'adresse de MIHA n'est plus modifiable : cadenas « fixé dans la liste », avec en
  info-bulle « Renseigné dans la liste SharePoint par l'administrateur de MIHA : non modifiable ici. ». Aucun chemin de code
  nouveau : le verrou vient de la colonne Modifiable.
- Essai : sections 10 (variante des colonnes), 11 (contrastes) et 12 (6 mutations, toutes détectées) ; « Résultat : OK ».
- `sortie/` régénérée ; 15 maquettes refaites et regardées (7 : Oui/Non ; 10 : échec d'écriture sur ClotureRecenteMois ;
  14 et 15 : lignes verrouillées par les réponses d'Anand).

## Résumé (8 lignes)

1. A a refait son code pendant ce tour : j'ai relu son tour 1, puis sa v2 à 22 h 40 (t20_a.py en entier, patch_tools, m4, m11, m12).
2. Tour 1 de A : 4 défauts moyens (pas de contrôle de conflit, `ForAll` direct, éditeur libre pour un type inconnu, Relire qui perd les saisies).
3. Six défauts faibles sur des valeurs supposées : « 0,15 » lu 15 %, vide affiché « désactivé », droit affirmé sans lecture, « 0 mois »…
4. La v2 de A corrige les 4 défauts moyens et les 6 faibles. Il reste N1 (sortie de l'écran qui perd les saisies sans le dire) et 3 cosmétiques.
5. Je reprends de A : contrastes du bouton, du focus, des bords et des erreurs, IfError sur le droit, « Lue le · Relire », colonnes rassemblées.
6. Je reprends aussi : test des noms dans Studio, liens avec une vraie surface de clic, guillemets insécables, mutations et contrastes dans l'essai.
7. Désaccords réglés : `gNav` non touché et contrôle de conflit, repris par A en v2 ; `Title` par défaut, avec variante prête des deux côtés.
8. Ma v2 intègre les réponses d'Anand (choix du pôle, Justificatif fixe, adresse fixe) ; essai « Résultat : OK », `sortie/` régénérée.
