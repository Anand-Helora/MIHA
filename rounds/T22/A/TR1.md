# T22, table ronde 1, équipe A : remarques des six personas

10 décembre 2026, de 03 h 45 à 04 h 15. Lus : `CONSIGNE_DEV.md`, `JOURNAL.md`, `R_EXP.md`, `R_MAN.md`, `R_TOP.md`, `R_ASM.md`,
`R_BIM.md`, `R_BEA.md` et les captures C05, C07, C08, C09, C16. B : `rounds/T22/B/TR1.md` de 04 h 02 et `t21_b.py` de 04 h 00.

Code de travail : `rounds/T21/A/t21_a.py`. Les corrections de l'arbitre de cette nuit sont gardées : Tooltip de `prj_lblVuSig`
avec « = », `UniChar(8239)` dans `ProjLitMontant`, `locMsgErr` posé dans le OnVisible de `Scr_Projets`.

Périmètre de A : couche de calcul, Pilotage (`Scr_Projets`), vue projet, Mise à jour (`Scr_ProjMaj`). Je n'ai rien écrit hors de
`rounds/T21/A/` et `rounds/T22/A/`.

Deux outils sont dans `rounds/T22/A/` :
- `genere_a.py` régénère l'appli dans `rounds/T22/A/sortie/`, jamais dans v10. Il passe `tools/verif_studio.py` sur les écrans Projets
  et App.Formulas, puis liste ce qui a changé depuis v10.
- `textes_t22.py` affiche les vrais textes des nouveaux messages, calculés par l'interprète de l'essai.

## 1. Les huit remarques communes de la nuit

### (1) Une Fin avant le Début acceptée (C11) : refusée, et exposée pour B
**Saisie.** La mise à jour est refusée avec ce message :
« À corriger : Fin (31/12/2026) avant le Début (01/01/2027). »
- Le titre devient « 1 saisie à corriger · 2 changements valables ».
- Le contrôle joue aussi quand une seule date change : l'autre date est prise dans la liste. Essai sur 000210 : Fin 01/05/2026 contre
  un Début au 01/06/2026, refusé.
- Il ne joue que si Début ou Fin change. Une incohérence déjà présente ne bloque donc pas une mise à jour de montants (option prudente).

**Règle exposée pour B.** Le nom a été convenu avec B par l'arbitre, et B l'emploie déjà dans `t21_b.py` de 04 h 00 :
- `ProjDatesKo(p: TProj): Boolean`, vrai si Début et Fin sont renseignés et que Fin < Début ;
- `ProjDatesTexte(p: TProj): Text`, qui rend « fin 31/12/2026 avant le début 01/01/2027 », ou "".

**Point C.** La règle entre au point C, en règle fixe comme « budget à 0 € avec une estimation » :
- `ProjRegle("C", p)` et `ProjRegleMotif("C", p)` la portent ;
- `ProjRegleTexte("C")` dit « budget à 0 € avec une estimation, ou facturé > engagé, ou fin avant le début ».

L'onglet C de la File la montre donc sans changement chez B. Dans les données de T17, aucun projet n'a une fin avant le début : la
règle ne change aucun compte. Comptes de référence : A 3, B 10, C 3, D 13 (C = 3 avec les centimes réels de la liste, décision 2 de
`X/ARBITRE_2.md` : 000121, facturé 6 740,31 € > engagé 6 740,30 € ; « C 2 » au moment du TR1, sur les données arrondies de T17).

**Vue projet.** Dans « Dates et suivi », la ligne Échéance devient « Fin avant le début : dates à vérifier (point C) », en alerte.

### (2) « Aller à » ne trouve pas un projet (C16) : les écrans Projets cherchent d'abord dans colProj
**`ProjCherche(q: Text): TProjs`** cherche :
- un n° avec ou sans zéros (« 151 » trouve 000151, « TEST » aussi) ;
- un N° FM complet ou partiel, sans tenir compte de « / », « - » ni des espaces (4 caractères au moins) ;
- les mots de l'intitulé, sans accents ni majuscules ;
- tous les projets, clôturés compris, les projets en cours d'abord.

**Python, pour B : `aller_projets(P, ch, retour)`.** Il modifie l'en-tête d'un écran Projets :
- `{P}_txtAller` : OnChange, HintText « Aller à : n° de projet, N° FM, intitulé, ou un local », AccessibleLabel ;
- `{P}_lblIndice` et `{P}_rectIndice`.

Il ajoute aussi `{P}_rectProjRes`, `{P}_lblProjResT`, `{P}_lblProjResFermer` et `{P}_galProjRes` (collection `colProjRech`, 40 au
plus), avec la surface cliquable en dernier enfant (leçon 3).

**Comportement :**
- **un seul projet** : il s'ouvre. Sur le pilotage, `gProj.Site` est posé sur son hôpital. Depuis la mise à jour, Navigate vers le
  pilotage. Depuis un écran de B, `locRetour` = la vue de B ;
- **plusieurs projets** : une liste « 11 projets pour « urgences » », avec n° · intitulé et hôpital · phase · N° FM. Rien ne s'ouvre en
  silence ;
- **aucun projet** : la recherche de Locaux, inchangée. L'indice commence par « Aucun projet. » et le message « Rien trouvé » devient
  « Aucun projet ni résultat pour … ».

L'aide sous le champ fait maintenant 52 px de haut. Elle couvre la barre des vues en entier au lieu de la chevaucher à moitié (C16).

A l'applique sur `Scr_Projets` et `Scr_ProjMaj`. B l'applique déjà sur ses trois écrans (`retour=` sa vue).

### (3) Messages de saisie (C07, C08, C10)
**« À corriger » est séparé de « À compléter ».** « À corriger » = ce qui est faux, case par case, avec les libellés du formulaire.
Vrai texte, calculé par l'interprète :

> 3 saisies à corriger
> À corriger : Budget TVAC : montant attendu en euros, par exemple 1 167 650 ou 1167650,50 ; Estimation revue : montant négatif refusé ;
> Date de l'événement : le 31/02/2026 n'existe pas. À compléter : motif.

- `ProjErreurSaisie(s, typ)` donne la raison en clair (montant négatif refusé, date impossible, format attendu). Le mot « illisible »
  n'apparaît plus.
- Le titre compte les saisies à corriger. Il n'affiche plus « Aucun changement » quand des cases sont remplies.
- « au moins un changement » n'est demandé que si aucune case n'est remplie. Une case égale à la valeur actuelle donne « au moins une
  valeur différente de la valeur actuelle ».

**Couleurs.**
- « Prêt à enregistrer. » est toujours en vert, seul sur sa ligne (`pmj_lblManque`).
- « À savoir : … » est à part, en couleur neutre (`pmj_lblSavoir`, nouveau).

**Ordre de tabulation.** TabIndex 1 à 16 : nature, fichier, date du fichier, date de l'événement, « Reprendre le suivi », Budget,
Estimation, Engagé, Facturé, Phase, Début, Fin, Motif, Réessayer, Annuler, Enregistrer. Le motif vient après les champs.
À vérifier au clavier dans Studio (§5).

**Lenteur (leçon 7).** Le message bloquant et les notes sont calculés une fois, dans deux étiquettes cachées : `pmj_lblCalcBloque` et
`pmj_lblCalcNotes`. Le message, « À savoir » et Enregistrer les lisent ensuite. Les grosses formules de `Scr_ProjMaj` passent d'environ
33 000 à 26 000 caractères, alors qu'elles font plus de choses.

### (4) Le sous-titre du pilotage ne suivait pas la sélection (C09 : 70/120 ; C12 : 18/26)
Le sous-titre est désormais `ProjFraicheur(t)` sur la portée affichée : hôpital, bassin ou point, et phase. C'est la même phrase que le
planning et la file pour la même portée. Jolimont : « suivi budgétaire au 08/12/2026 · 18/25 suivis » sur les données de T17. Le détail
au survol suit la même portée.

### (5) Centimes : valeur exacte au journal, format unique
**Format du journal.** Il est brut, et seul MIHA l'écrit : « 1234.56 », « 2026-12-31 », « » pour une valeur vide. C'était déjà le cas,
et l'essai le vérifie (`Nouvelle valeur` = « 1234.56 »).

**Lignes fictives.** Les deux lignes fictives (« 210 000 € ») ont été écrites à la main. MIHA les affiche telles quelles. Pour un seul
format dans la colonne SharePoint, l'arbitre les réécrit au format brut (c'est une donnée, pas du code).

**Affichage au centime.** `ProjEurExact(v)` rend « 1 234,56 € » quand il y a des centimes, sinon les euros entiers. Il sert :
- au journal affiché (`ProjValJournal`) ;
- à la colonne « Valeur actuelle » du formulaire ;
- au survol des quatre montants de la vue.

La vue reste en euros entiers (« 1 235 € »).

**Dates au journal (EXP 7).** L'en-tête de chaque mise à jour du journal dit aussi « du jj/mm/aaaa » (date du fichier) et
« · événement du jj/mm/aaaa ».

### (6) Estimation très éloignée du budget : un constat avant d'enregistrer, sans seuil en dur
« À savoir » dit le résultat avant l'enregistrement, et remplace « les points A et B seront recalculés ». Vrai texte, C08 rejoué sur
000021 :

> À savoir : après enregistrement : estimation revue 1 234,56 € pour 150 000 € de budget, écart −148 765 € · −99,2 % · points d'attention
> après enregistrement : A (avant : aucun).

- L'état « après » est un `Patch` de la ligne de colProj par les saisies. Les points viennent de `ProjSignaux` : mêmes seuils, lus dans
  les Paramètres.
- Aucun nouveau seuil. Un seuil de baisse demanderait une ligne de « MIHA - Paramètres » (SharePoint) : plus tard, avec Anand.

### (7) Marqueurs A–D qui disparaissaient quand un projet est ouvert
La ligne reste « Jolimont » avec « B 5 · D 4 ». « projet ouvert » passe sur la ligne du dessous : « CHJ · projet ouvert ». La barre
verticale de sélection ne change pas.

### (8) Phase et dates dans la même mise à jour : autorisé
La nature « Changement de phase » couvre la phase, Début et Fin : un passage de phase fixe souvent ses dates (BEA R2, EXP 8).

Garde-fous :
- elle demande une nouvelle phase (« la nature « Changement de phase » demande une nouvelle phase ») ;
- un montant y reste hors nature : « À corriger : Budget TVAC : hors de la nature « Changement de phase », qui ne couvre que la phase,
  Début et Fin (videz ces cases ou changez de nature) » ;
- « Dates du projet » ne couvre toujours que Début et Fin.

L'aide de la nature dit maintenant « passage d'une phase à l'autre, avec ses dates de Début et de Fin s'il y a lieu ». Une contradiction
est « À corriger », plus « À compléter ».

### Constat de B repris : onglet actif vide dans la barre des vues (C13)
`barre_vues` pose `HoverFill = miha.SURVOL` et `PressedFill = miha.APPUI` (translucides) sur les quatre surfaces. Au pilotage, seule
`prj_btnVue3` change. B fait de même sur ses écrans.

## 2. Pour B (contrat, App.Formulas, syntaxe en-US)
- `ProjDatesKo(p: TProj): Boolean` et `ProjDatesTexte(p: TProj): Text` : planning et file. Le point C les compte déjà.
- `ProjCherche(q: Text): TProjs`, et en Python `aller_projets(P, ch, retour)`, `retour` ∈ {`"planning"`, `"atlas"`, `"file"`}.
  À appeler avant `emit_screen`. Collection `colProjRech`, à vider dans le OnHidden de l'écran.
- `ProjEurExact(v: Number): Text` : un montant au centime.
- `ProjFmProvisoire` est inchangé : un FM vide reste provisoire pour l'onglet de B. Chez A seulement, un FM vide s'écrit « N° FM non
  renseigné », sans badge.

Le contrat compte 40 noms (`CONTRAT_B`) ; l'essai d'intégration vérifie qu'ils sont définis.

Ouvert au tour 2 :
- « Poser les dates » depuis « Sans dates » (BEA R6) demande que `Scr_ProjMaj` accepte une nature passée par Navigate.
- La portée dans le titre (TOP R6) : B l'a mise dans ses titres. Au pilotage, le titre du panneau la nomme déjà ; je ne change pas
  « Pilotage par hôpital ».

## 3. Classement des remarques des six personas
Légende :
- **Nuit A** : fait cette nuit par A ;
- **Nuit B** : chez B (voir `B/TR1.md`) ;
- **Plus tard** : avec la raison ;
- **Refusée** : avec la raison ;
- **Anand** : SharePoint ou décision.

### EXP (expert, encodeur)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| 1 | « Aller à » ne trouve pas les projets | Nuit A + B | §1 (2) |
| 2 | Centimes perdus | Nuit A | §1 (5). Pas de « lu : … » sous chaque case : il n'y a pas la place, et le constat redit budget et estimation au centime. |
| 3 | Estimation à −99 % sans un mot ; « seront recalculés » | Nuit A | §1 (6). Seuil de baisse : plus tard, Anand. |
| 4 | Fin avant le début acceptée | Nuit A + B | §1 (1) |
| 5 | Messages qui ne disent pas quoi corriger | Nuit A | §1 (3). Un montant négatif est refusé (option prudente) ; une note de crédit « à confirmer » : question à Anand. Pas de message sous chaque case : la place manque, mais la case fautive a son cadre rouge et le message la nomme. |
| 6 | N° FM non corrigeable ; « non renseigné (provisoire) » | Nuit A (libellé) / Plus tard (saisie) | Libellé corrigé (vue, formulaire). La saisie du N° FM journalisée demande un champ et une nature : décision d'Anand. |
| 7 | Dates du fichier et de l'événement absentes du journal | Nuit A (relecture) / Plus tard (aide) | §1 (5). Aide selon la nature et date du jour proposée : plus tard. La date requise est saisie volontairement : une date proposée serait acceptée sans être lue. |
| 8 | Phase et dates : deux mises à jour | Nuit A | §1 (8) |
| 9 | Tab du motif vers le Budget | Nuit A | §1 (3). Entrée dans le motif (multiligne) n'enregistre pas. |
| 10 | Reprise de 70 projets trop longue | En partie | La recherche supprime le parcours de liste. Après Enregistrer, seul le projet est relu (déjà le cas : `UpdateIf` sur colProj ; les 40 s viennent de l'aperçu Studio, à mesurer). Garder fichier et dates d'un projet au suivant, saisie en série : plus tard. |
| 11 | TEST « Aucun suivi » après un report | Anand | MIHA n'écrit ni « Suivi budgétaire au » ni « Source du suivi » (décision prudente, question 1). La mise à jour MIHA est dite dans « Dates et suivi » et dans la fraîcheur. |
| 12 | Journal et réglages modifiables par tous | Anand | Rappel : droits SharePoint. L'avertissement n'apparaît déjà qu'aux comptes qui peuvent modifier le journal. |

### MAN (manager)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | Marqueurs sur bassins et total ; perdus avec un projet ouvert | Nuit A (projet ouvert) / Plus tard (bassin, total) | « Bassin Ouest A 2 · B 2 · C 1 · D 3 » ne tient pas dans la colonne. Les points du total sont en tête du panneau. |
| R2 | Sous-titre qui ne suit pas | Nuit A | §1 (4) |
| R3 | Exécution d'abord | Refusée ce soir | Ordre du cycle (arbitrage 4) ; question à Anand déjà posée. |
| R4 | Recherche | Nuit A + B | §1 (2) |
| R5 | Liste « ce qui a bougé » | Plus tard | Nouvelle vue (ou onglet de la File, chez B) ; à convenir au tour 2. |
| R6 | Projet d'essai dans les totaux | Anand | TEST va à la corbeille (consigne : pas d'exclusion codée). colProj ne lit que « Nature de ligne » = « Projet » : une valeur « Essai » créée dans SharePoint exclurait un projet d'essai sans code. |
| R7 | Baisse de 99 % sans signal | Nuit A (saisie) / Plus tard (pilotage) | §1 (6). Un point « baisse » réglable : réglage à créer (Anand). |
| R8 | Fin avant le début | Nuit A + B | §1 (1) |
| R9 | Bandeau du planning, groupe vide | Nuit B | |
| R10 | Barre du taux arrêtée à 100 % | Plus tard | Changement graphique non demandé cette nuit. |
| R11 | Onglet actif vide ; onglets B et D dans la File | Nuit A + B | Barre des vues (§1) ; onglets : B. |
| R12 | Responsable du projet | Plus tard, Anand | Aucune colonne de gestionnaire dans « Liste des projets ». |
| R13 | Export de la portée | Plus tard | Export non installé (arbitrage 11). |
| R14 | Journal et seuils protégés ; date du changement de seuil | Anand / Plus tard | Droits SharePoint. « seuil modifié le … par … » au pilotage : plus tard. |
| R15 | Lenteurs | À mesurer | Appli publiée. A ne calcule rien de plus à l'arrivée ; formulaire allégé (§1 (3)). |

### TOP (haute direction)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | Projet d'essai dans les chiffres | Anand | Comme MAN R6. |
| R2 | Seuils et journal ; seuil différent du défaut | Anand / Plus tard | Droits. L'affichage du seuil changé et la confirmation de « Modifier » : plus tard. |
| R3 | Saisie fausse non signalée | Nuit A + B | Fin avant le début refusée et au point C ; constat d'écart. Pas d'avertissement pour des centimes : ils sont légitimes (factures), et le journal les garde. |
| R4 | Recherche | Nuit A + B | §1 (2) |
| R5 | « montant de référence des rapports », « 70/119 suivis » | Plus tard | « 62 sans budget » a été retiré par l'arbitrage 2 (décision 3) ; le remettre est à trancher au tour 2 avec la direction. La formule de `ProjFraicheur` est commune à A et B : on ne la change pas seul. |
| R6 | Portée dans le titre | Nuit B / Refusée au pilotage | Le titre du panneau nomme la portée en grand. |
| R7 | Onglet actif vide | Nuit A + B | §1 |
| R8 | Planning (groupe 2024, bandeau) | Nuit B | |
| R9 | Temps d'attente | À mesurer | |
| R10 | Rien à emporter ; bouton « bientôt » | Plus tard | Export (arbitrage 11). Aspect du bouton : changement graphique non demandé. |
| R11 | Derniers changements | Plus tard | Comme MAN R5. |
| R12 | « Mettre à jour » vert pour tous | Plus tard, Anand | Les groupes SharePoint n'existent pas ; MIHA ne peut pas distinguer un encodeur. |
| R13 | Bouton de thème | Plus tard | En-tête commun (`tools/`), hors module. |

### ASM (assistant manager)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | « Aller à » | Nuit A + B | §1 (2) : n° avec ou sans zéros, N° FM sans « / - », intitulé sans accents ni majuscules, liste sans ouvrir en silence, indice du champ, aide qui ne chevauche plus. Les locaux ne sont cherchés que si aucun projet n'est trouvé. |
| R2 | « Imprimer cette vue » | Plus tard | Hors export ; à étudier (fonction d'impression de Power Apps non vérifiée cette nuit). |
| R3 | Projet d'essai | Anand | Comme MAN R6. |
| R4 | Fin avant le début | Nuit A + B | §1 (1) |
| R5 | Groupe sans ligne au planning | Nuit B | |
| R6 | Nombres différents (Écarts 6 / B 5, deux « 12 », pas de D) | Nuit B / Plus tard (A) | Côté A : « 12 projets comparés » a été essayé mais ne tient pas sur la ligne du panneau (essai de texte) ; laissé. |
| R7 | Date des chiffres (« 1 au 07/12 ») | Plus tard | Le détail est au survol (`ProjFraicheurDetail`) ; la phrase courte est commune à A et B (arbitrage 2.3). |
| R8 | Onglet actif vide | Nuit A + B | §1 |
| R9 | « Déposer un justificatif » actif | Plus tard | Le lien du dossier « Exports MIHA › Justificatifs » n'est pas connu du code : rien d'inventé. Le marquer « bientôt » : tour 2. |
| R10 | Droits | Anand | |
| R11 | Attentes | À mesurer | « Lecture en cours… » existe déjà. |
| R12 | Centimes | Nuit A | §1 (5) |
| R13 | Repères perdus avec un projet ouvert | Nuit A | §1 (7) |
| R14 | « non renseigné » + « provisoire » | Nuit A | Vue et formulaire ; la File : B. |

### BIM (BIM manager)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| 1 | Onglet « Locaux » de la vue | Plus tard | Lot suivant : lecture de `Project_Info` dans HEL-ISE (plus de 57 000 lignes, délégation à vérifier). |
| 2 | Rattacher des locaux ; corriger le site | Plus tard | Locaux (écriture HEL-ISE) ; le site dans le formulaire : décision d'Anand. |
| 3 | Bloc et étage | Plus tard | Dépend du 1. |
| 4 | « Aller à » | Nuit A + B | §1 (2), TEST compris. |
| 5 | Compteurs différents pour Jolimont | Nuit A (sous-titre) / Refusée (onglets de phase) | Au pilotage, les onglets de phase filtrent tout l'écran, tableau du groupe compris : ils comptent ce tableau. |
| 6 | Projet d'essai | Anand | Valeur « Essai » de « Nature de ligne » (colProj l'exclut déjà). |
| 7 | Fin avant le début ; ligne « règle fixe » dans Paramètres | Nuit A + B / Plus tard | Point C, règle fixe dite au pilotage. La ligne dans Paramètres vient de la liste « MIHA - Paramètres » (donnée SharePoint). |
| 8 | Clôturés introuvables | Nuit B / Nuit A (recherche) | La recherche trouve aussi les clôturés (« hors projets en cours »). |
| 9 | Paramètres : point D, effet par réglage | Plus tard | Lignes de la liste « MIHA - Paramètres ». |
| 10 | « hôpital » contre « site » ; ProjSites contre Liste des sites | Plus tard | Contrôle au chargement à concevoir ; « Pilotage par hôpital » vient de l'arbitrage. |
| 11 | Onglet actif vide | Nuit A + B | §1 |
| 12 | N° FM partagé au point C | Plus tard, Anand | La vue dit « aussi porté par 000139 » (F24). Le compter en C changerait les comptes : question à Anand. |
| 13 | FM vide « provisoire » | Nuit A (vue, formulaire) / Nuit B (File) | |
| 14 | Marqueurs perdus | Nuit A | §1 (7) |

### BEA (bureau d'études architecture)
| # | Remarque | Classement | Raison ou ce qui est fait |
|---|---|---|---|
| R1 | Fin avant le début | Nuit A + B | §1 (1) |
| R2 | Phase et dates ensemble | Nuit A | §1 (8) |
| R3 | Recherche | Nuit A + B | §1 (2) |
| R4 | « Mes projets » | Plus tard, Anand | Aucune colonne de gestionnaire. |
| R5 | Groupe 2024 sans ligne | Nuit B | |
| R6 | « Poser les dates » ; jalons | Plus tard | Tour 2 avec B (nature passée par Navigate) ; jalons : lot suivant. |
| R7 | Messages, titre, couleurs | Nuit A | §1 (3) |
| R8 | Date du jour, calendrier | Plus tard | Date requise saisie volontairement (comme EXP 7). Le calendrier change le contrôle : graphique non demandé. |
| R9 | Tab depuis le motif | Nuit A | §1 (3) |
| R10 | Centimes | Nuit A | §1 (5) |
| R11 | Nature « Avenant », pièce | Plus tard, Anand | Une nature est une valeur de la colonne Choix du journal (SharePoint). |
| R12 | Onglet actif vide | Nuit A + B | §1 |
| R13 | Projet d'essai | Anand | Comme MAN R6. |
| R14 | Lenteur, double clic | Déjà / à mesurer | Enregistrer est grisé pendant l'écriture (`gCharge`) et le voile dit « Enregistrement de la mise à jour… » ; à rejouer. |

## 4. Formules et contrôles changés depuis v10 (A seulement ; la liste vient de `genere_a.py`)

**App.Formulas**
- Nouvelles : `ProjDatesKo`, `ProjDatesTexte`, `ProjCherche`, `ProjErreurSaisie`, `ProjEurExact`.
- Modifiées : `ProjRegle` (C), `ProjRegleMotif` (C), `ProjRegleTexte` (C), `ProjValJournal`, `ProjNatures` (aide de « Changement de
  phase »).
- `FilCharger` et `FilOnglets` sont de B.

**Scr_Projets**
- Contrôles nouveaux : `prj_rectProjRes`, `prj_lblProjResT`, `prj_lblProjResFermer`, `prj_galProjRes` et, dans la galerie,
  `prj_rectProjResSep`, `prj_lblProjResV`, `prj_lblProjResL`, `prj_btnProjRes`.
- Modifiés :

| Contrôle | Propriétés |
|---|---|
| écran | OnHidden |
| `prj_txtAller` | OnChange, HintText, AccessibleLabel |
| `prj_lblIndice` | Text, Color, Height, Visible |
| `prj_rectIndice` | Height, Visible |
| `prj_lblSous` | Text, Tooltip |
| `prj_lblTabNom` | Text |
| `prj_lblTabSous` | Text |
| `prj_lblTabMarq` | Visible |
| `prj_btnVue3` | HoverFill, PressedFill |
| `prj_lblVuFM` | Width |
| `prj_rectVuProv` | Visible |
| `prj_lblVuProv` | Visible |
| `prj_lblVuMV` | Tooltip |
| `prj_galDates` | Items |
| `prj_galJournal` | Items |
| `prj_lblJoEnt2` | Text, Tooltip |

**Scr_ProjMaj**
- Contrôles nouveaux :
  - `pmj_lblCalcBloque` et `pmj_lblCalcNotes` (cachés) ;
  - `pmj_lblSavoir` ;
  - les mêmes 8 contrôles de recherche (`pmj_…ProjRes…`).
- Modifiés :

| Contrôle | Propriétés |
|---|---|
| écran | OnHidden (nouvelle propriété) |
| `pmj_txtAller` | OnChange, HintText, AccessibleLabel |
| `pmj_lblIndice` | Text, Color, Height, Visible |
| `pmj_rectIndice` | Height, Visible |
| `pmj_lblRes` | Text |
| `pmj_lblManque` | Text, Color |
| `pmj_btnEnregistrer` | OnSelect, DisplayMode, TabIndex |
| `pmj_fondEnregistrer` | Fill |
| `pmj_lblEnregistrer` | Color |
| `pmj_lblA0` à `pmj_lblA3` | Text |
| `pmj_lblCaPhase` | Text |
| `pmj_galNat`, `pmj_txtFichier`, `pmj_txtDateF`, `pmj_txtEvt`, `pmj_btnRepris`, `pmj_txtBudget`, `pmj_txtEstim`, `pmj_txtEngage`, `pmj_txtFacture`, `pmj_ddPhase`, `pmj_txtDebut`, `pmj_txtFin`, `pmj_txtMotif`, `pmj_btnRejouer`, `pmj_btnAnnuler` | TabIndex seulement |

`Scr_ProjParam` n'est pas changé : un texte sur la règle fixe du point C a été essayé, mais il ne tenait pas, donc il est retiré.

## 5. Essais
**`essai_a.py`** : « Résultat : OK » à 04 h 14, avec le `t21_b.py` de B de 04 h 00. `essai_b.py --avec-a` : OK.

Les attentes du tour précédent ont été mises aux nouveaux mots : « À corriger », « À compléter », libellés des cases, « Prêt à
enregistrer. » seul. La nouvelle fonction `t22()` contrôle :
- `ProjEurExact`, `ProjErreurSaisie` (7 cas) et `ProjCherche` (« 151 », « 000151 », « 24/3001202 », « 3001202 », « urgences »,
  « URGENCES », « renovation urgences », « a », « zzzz »). Les attendus sont calculés en Python sur les données ;
- « Aller à » :
  - un résultat ouvre 000151 et pose Jolimont ;
  - plusieurs donnent une liste, et un clic ouvre 000139 ;
  - aucun donne « Aucun projet. » ;
  - depuis la mise à jour, Navigate vers 000210 et Kennedy ;
- le sous-titre de Jolimont, comparé à `ProjFraicheur` de la portée et au compte Python ;
- les marqueurs avec 000021 ouvert ;
- le FM vide et le FM « XX » ;
- la fin avant le début (point C à 3, motif, « Dates et suivi ») ;
- le refus à la saisie : les deux dates, ou une seule contre la liste ; rien n'est écrit ;
- la phase et les dates sous « Changement de phase » (acceptées ; nouvelle phase exigée ; budget hors nature) ;
- C07 rejoué (3 saisies à corriger, messages exacts, pas « illisible ») ;
- le constat et les points après enregistrement (« aucun (inchangés) », puis « B (avant : aucun) ») ;
- les centimes : journal brut « 1234.56 », journal affiché « 1 234,56 € », vue « 1 235 € » et survol exact ;
- la date de l'événement à l'en-tête du journal ;
- l'ordre de tabulation ;
- la barre des vues translucide.

**`tools/verif_studio.py`** : OK sur les six écrans Projets et App.Formulas régénérés dans `rounds/T22/A/sortie/`.

**À vérifier dans Studio** (l'essai ne peut pas le dire) :
1. **Tabulation.** TabIndex > 0 : si l'appli a l'« index de tabulation simplifié », ces valeurs comptent comme 0 et l'ordre reste visuel.
   Contrôle : Tab depuis le motif doit aller à Annuler. Sinon, au tour 2, le motif et les champs passent dans un conteneur.
2. **`Patch` d'un enregistrement de colProj** passé à `ProjSignaux` (type TProj).
3. **`ProjCherche` rend `TProjs`**, une table de colProj triée.

## 6. Rappels pour Anand (côté SharePoint seulement)
- Journal en ajout seul, et seuils réservés aux administrateurs : avant l'ouverture aux encodeurs (F1).
- Une valeur « Essai » dans « Nature de ligne », pour les essais suivants : colProj ne lit que « Projet ».
- Les deux lignes fictives du journal, à réécrire au format brut (« 210000 »).

## Résumé (10 lignes)
1. Fin avant le Début refusée à la saisie, même si une seule date change. `ProjDatesKo` et `ProjDatesTexte` sont au point C et partagés avec B, qui les emploie.
2. « Aller à » cherche d'abord les projets (`ProjCherche` : n° avec ou sans zéros, N° FM, intitulé). Un résultat s'ouvre, plusieurs donnent une liste. `aller_projets` sert aussi à B.
3. Messages : « À corriger » (montant négatif, date impossible, hors nature) est séparé de « À compléter » ; le titre compte ; « Prêt » est en vert, « À savoir » est neutre.
4. Ordre de tabulation : le motif après les champs, puis Annuler et Enregistrer (TabIndex 1 à 16, à vérifier au clavier).
5. Le sous-titre du pilotage suit la portée (Jolimont 18/25) ; les marqueurs restent avec un projet ouvert (« CHJ · projet ouvert »).
6. Centimes : journal brut exact, journal affiché, valeur actuelle et survol au centime ; dates du fichier et de l'événement au journal.
7. Avant d'enregistrer : un constat d'écart chiffré et les points d'attention après enregistrement, sans nouveau seuil.
8. « Changement de phase » couvre la phase, Début et Fin ; un montant y reste refusé ; il faut une nouvelle phase.
9. App.Formulas : 5 nouvelles (`ProjDatesKo`, `ProjDatesTexte`, `ProjCherche`, `ProjErreurSaisie`, `ProjEurExact`), 5 modifiées (`ProjRegle`, `ProjRegleMotif`, `ProjRegleTexte`, `ProjValJournal`, `ProjNatures`). Contrôles changés : §4.
10. `essai_a.py` « Résultat : OK » (04 h 14, avec B de 04 h 00) ; `verif_studio` OK ; rappels pour Anand : journal, seuils, valeur « Essai ».
