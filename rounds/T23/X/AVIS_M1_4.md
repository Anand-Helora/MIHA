# T23, tour 4 : avis M1 (responsable technique, conseiller en prévention) sur les v3

**Lu :** A `PROPOSITION_v3.md`, `CONTRAT.md`, `t23_a.py` (`LocRisque`, `Unif`, `LocCalcEtat`, `NonCalc`) ; B
`PROPOSITION_v3.md`, maquettes v3_B1, B2, B3, B4, B5, B5b, B6, B7, B9, B10, B12, B13, B14b, B15 ; C `PROPOSITION_v3.md`,
`DEMANDES.md`, `essai_resultat.txt`. **Chiffres :** `rounds/T23/data/bu_par_bloc.txt` [BU] et maquettes, rien d'autre.

## 1. Mes 17 remarques du tour 3 : est-ce que la réponse tient ?

| # | Sujet | Verdict | Preuve, et ce qui reste |
|---|---|---|---|
| 1 | Dangers séparés, RF à part | tient | v3_B2 : 3 dangers, bouclier « une protection, pas un danger », tuile-somme retirée. Reste : R7 |
| 2 | Oui / Non / non renseigné | tient | v3_B2 « 3 Oui · 31 Non · 10 385 non renseigné » ; v3_B5b CON « 0 Oui · 382 Non · 1 038 non renseigné » |
| 3 | Tiret trompeur | tient | v3_B3 : bloc A « 1 sur 2 », D « 2 sur 32 », B « vide » ; « — » réservé à « aucun local ». Reste : R4, R5 |
| 4 | Couverture par site, phrase calculée | tient | v3_B1 : 4 colonnes de risque par site ; phrase « 2 sites sur 24 : CHJ, CON … (4 573 locaux) » |
| 5 | CON à confirmer | tient à l'écran | v3_B4, B5b, B9 : « 0 sur 382 · à confirmer », défaut « sécurité ». Restent : R7, R8 |
| 6 | Fraîcheur | en partie | Date en tête, dans la tuile et dans Risques (v3_B1, B2) ; alerte (v3_B13). Restent : R1 à R4 |
| 7 | Locaux sans BU | en partie | Constat daté dans « Données à vérifier » seulement. Reste : R9 |
| 8 | Risques par étage | non vérifiable | Aucune vue d'étage n'est rendue (le fichier ne donne que des sommes par bloc). Reste : R11 |
| 9 | Liste des locaux d'un risque | plus tard, avec une régression | Le filtre de T19 (clic Amiante → blocs A et D) a disparu. Reste : R6 |
| 10 | « Ce n'est pas l'inventaire » | tient | v3_B2, B5 et v3_B10, mot pour mot |
| 11 | Contrôlé, Surveillé | tient (texte) | v3_B10 : « non comptés, sens à confirmer » |
| 12 | Valeur « Sans » du RF | refus justifié | C'est une modification de liste (accord d'Anand). « avec un degré / sans valeur » tient |
| 13 | Blocs sans local | tient | v3_B7 : « 8 blocs … F, G, H, L, P, Q, R, U » ; v3_B3 : « 5 blocs … EG, P, S, V, ZL » |
| 14 | Changements de sécurité d'abord | en partie | Seul l'état vide est rendu (v3_B12, journal vide). Reste : R10 |
| 15 | Surfaces | tient | « m² connus », n/N, « surface non renseignée ». L'onglet Services n'est pas vérifiable (index non lu dans les maquettes) |
| 16 | Pistes de visite | plus tard, accepté | ICE faible tant que l'index n'est pas lu |
| 17 | Données à vérifier, Méthode | tient | v3_B9 « calculé à l'ouverture » ; v3_B10 « règle du flux, mot pour mot ». Reste : R12 |

Bilan : 11 remarques tiennent (dont le refus justifié de la 12), 3 tiennent en partie, 1 n'est pas vérifiable, 2 sont
remises à plus tard (la 9 avec une régression). Le saut depuis T19
est net : je peux maintenant lire un risque sans le confondre avec un vide.

## 2. Ce qui reste faux, trompeur ou inutilisable pour agir

**R1. Fuseau de la date du calcul non vérifié** — bloquant avant collage, pour C.
- Constat : toute la fraîcheur repose sur une hypothèse. Le flux écrit 23:00:15Z ; l'essai suppose que Power Apps lit
  « 10/12 à 00:00 ». Si la colonne est « indépendante du fuseau », l'écran affichera « 09/12 à 23:00 ». L'alerte « le
  calcul de cette nuit manque » serait alors allumée **toute la journée, tous les jours**. Une alerte toujours allumée,
  plus personne ne la lit, et le jour où le flux tombe vraiment, personne ne le voit.
- Recommandation à C : faire l'étape 3 de C §4.4 (lire « Totaux calculés le » dans Studio) **avant** de coller. Écrire dans
  la marche à suivre : si l'aperçu montre « 09/12 à 23:00 », ne pas publier avant la correction de A (une ligne dans
  `LocCharger`, déjà prévue).

**R2. Fausse alerte chaque nuit à minuit (D-A1)** — gênant, pour A (l'essai échoue).
- Constat : de 00:00 à la fin du flux, « le calcul de cette nuit manque ». Des techniciens travaillent la nuit.
- Recommandation à A : `LocFluxMinutes`, comme C le propose. 30 min est une valeur provisoire, qui doit être fixée par la
  mesure M5 (historique du flux). C rejoue ensuite le scénario « bord de minuit ».

**R3. Une lecture ancienne est présentée comme un calcul manquant** — gênant, pour A et B.
- Constat : `LocCharger` ne relit pas une fois l'état « prêt » (essai : 0 relecture à +15 min). Si MIHA reste ouvert de
  la veille au matin, `CalcMax` vaut la veille et l'alerte dit « le calcul de cette nuit manque ». Or le flux a peut-être
  tourné : c'est l'appli qui n'a pas relu. Le message accuse alors le flux à tort.
- Recommandation : à A, adopter D-A3 (relecture après 10 min) et deux messages : si `gLocLu` date d'un jour précédent,
  « Chiffres lus le … à hh:mm : Relire » ; sinon, si `CalcMax` est ancien, « Le calcul de cette nuit manque ». À B,
  afficher le premier à la place de l'alerte, avec le lien « Relire » déjà présent.

**R4. Un zéro et un tiret qui affirment quelque chose quand rien n'est calculé** — bloquant, pour A et B.
- Constat :
  - `LocStatut()` dit encore « 0 local existant » quand rien n'est calculé (D-A2 ; l'essai échoue) ;
  - dans v3_B14b, la ligne Total HELORA affiche « — ». Or l'ADR-ACC-002 de A réserve « — » à « aucun local existant ».
    Dans un cas comme dans l'autre, un lecteur d'écran ou un œil lit « rien ici ».
- Recommandation : à A, aucun nombre de locaux dans l'état « jamais » (texte de C) ; à B, « non calculé » sur le Total.

**R5. Un étage jamais calculé s'affiche « aucun local existant »** — gênant (aucun cas au 10/12), pour A et C.
- Constat : une ligne sans date devient 0 avec `NonCalc` = 1 (`t23_a.py`, l. 244-253). Mais `LocSurface` et `LocRisque`
  testent `a.N = 0` avant `NonCalc`. Les cellules disent « — », « aucun local existant », même si `LocCalcPortee`
  ajoute « étage jamais calculé » sur la ligne : la ligne se contredit, et l'étage peut avoir des locaux à risque.
- Recommandation : à A, tester `NonCalc > 0` en premier dans `LocSurface`, `LocRisque`, `LocLibelle` (« non calculé ») ;
  à C, faire porter le scénario « 3 étages sans date » sur les cellules d'étage, pas seulement sur le total.

**R6. Plus de passage du compte au lieu** — gênant, inutilisable pour agir, pour B.
- Constat :
  - v3_B2 et v3_B5 disent « Amiante 3 sur 34 », puis « Détail par bloc : onglet Blocs ». Les lignes de risque ne sont pas
    cliquables ;
  - le filtre de T19 (clic sur Amiante → blocs concernés) a disparu ;
  - la liste des locaux est remise à plus tard.
  Pour savoir où sont les 3 « Oui », il faut parcourir les blocs à la main.
- Recommandation à B : un clic sur un danger ouvre la liste des **étages** donnée par `LocEtagesAvec(r, true)`. A la
  publie déjà ; elle se calcule sur la seule BU, sans lire HEL-ISE. Aujourd'hui : amiante, étages des blocs A et D de
  Jolimont ; produits dangereux et RX, bloc A de Jolimont. Chaque ligne ouvre `Scr_Etage`. La lecture des locaux (C,
  chiffrée : une requête par étage) reste pour plus tard.

**R7. Les réponses « à confirmer » gonflent les grands chiffres et les barres** — gênant, pour A et B.
- Constat ([BU], v3_B2) :
  - produits dangereux et RX affichent « 1 sur 383 », avec une barre « 383 / 10 419 renseignés ». Or 382 de ces 383
    réponses sont à confirmer ;
  - la protection incendie affiche « 449 » en grand, dont 382 à confirmer.
  La mention « à confirmer » est petite. Le grand chiffre et la barre sont ce qu'on recopie dans un rapport.
- Recommandation : à A, publier dans `TLocRisque` les comptes hors « à confirmer » (`Rep − AConf`) ; à B, grand chiffre
  « 1 sur 1 », puis « + 382 réponses à confirmer » en dessous ; barre en deux segments (réponses ; à confirmer, hachuré et
  nommé) ; RF : « 67 avec un degré · + 382 à confirmer ».

**R8. Le drapeau « à confirmer » n'est pas durable** — gênant, pour A.
- Constat : `Unif` est recalculé chaque nuit, étage par étage. La condition est : produits dangereux, RX et RF renseignés
  autant de fois, aucun Oui, aucune réponse amiante (`t23_a.py`, l. 252). Il suffit d'**une seule** réponse sur un étage
  de CON (un « Non » amiante, un Oui, un RF effacé) pour que le drapeau tombe sur tout l'étage. Les autres valeurs posées
  en masse redeviennent alors des « réponses » ordinaires, sans que personne ait rien confirmé.
- Recommandation à A : garder la règle comme **détecteur**, et ajouter un constat **daté du 10/12** qui liste les étages
  CON marqués ce jour-là (une ligne de constat, comme `sansbu`), levé seulement sur décision d'Anand. « Méthode » dit que
  le drapeau ne disparaît pas tout seul.

**R9. Le compacteur hors BU reste invisible là où on le cherche** — gênant, pour A et B.
- Constat : Jolimont affiche « 18 blocs avec des locaux sur 23 » (v3_B3) ; PKG n'apparaît nulle part. Le local
  « Compacteur 1 » (BU « CHJ/PKG/S-2 », hors liste) n'est cité que dans les constats datés de « Données à vérifier ».
- Recommandation : à A, `Site` = « CHJ » sur le constat `sansbu` ; à B, en pied des onglets Blocs et Risques du site,
  `Filter(colLocDefauts, Code = "sansbu" && Site = s)` : « 1 local existant sans ligne BU, non compté (constat du 10/12) ».

**R10. Des changements de sécurité qui ne s'annoncent pas dans Risques** — gênant, pour A, B et C.
- Constat : le journal n'est lu qu'au premier clic sur « Changements ». L'onglet Risques ne dit donc jamais si un champ de
  sécurité a changé depuis la nuit, alors que ses chiffres datent de minuit. Seul l'état vide est rendu (v3_B12).
- Recommandation : à A et B, lire le journal à l'ouverture (une requête filtrée sur « Créé », petite liste) et mettre en
  tête de Risques « au moins m changements de sécurité depuis le calcul : chiffres à revoir », avec un lien vers
  Changements. À C, vérifier dans l'aperçu, avec une modification d'amiante sur le local de test CHJ/A/N00/001 (rétablie
  ensuite), que la ligne sort en tête, avec avant → après, motif et auteur.

**R11. Parcours site → bloc → coupe → étage non prouvé** — gênant, pour C.
- Constat :
  - le clic sur un bloc ouvre `Scr_Coupe` (contrôle de B) ;
  - mais `verif_studio` signale dans `cou_galEtages` deux rectangles de ligne sous leurs étiquettes, un défaut hérité de
    v10 (leçon 3). Le clic sur un étage de la coupe risque d'être pris par les étiquettes ;
  - la vue « Étages » de B n'est pas rendue.
- Recommandation à C : corriger `cou_galEtages` par `AU_PREMIER_PLAN`, ou l'éprouver dans l'aperçu avant de déclarer le
  parcours bon. Après collage, sur Jolimont, bloc A : la somme des RF des étages doit faire 36 [BU], celle des réponses
  amiante 2, dont 1 Oui [BU], et les étages sans réponse doivent afficher « vide ».

**R12. « Données à vérifier » range la sécurité après le métré** — confort, pour A.
- Constat : dans v3_B9, l'entrée CON « sécurité » arrive en 5e position, après trois entrées « métré » et une entrée
  « identification ».
- Recommandation à A : `Ordre` avec la famille « sécurité » d'abord (`unif`, `risques-vide`, puis `sansbu`).

**R13. La tuile de `Scr_Pole` ne dit pas si le calcul manque** — confort, pour A et C.
- Constat : v3_B15 affiche « totaux du 10/12/2026 à 00:00 », lus dans `colBU` de la garde. C n'a pas vérifié que les
  colonnes `MIHA_*` y arrivent (§4.5).
- Recommandation : à A, `LocTuile()` ajoute « calcul manquant » (même règle que R1, R2) ; à C, mesure M2 au Moniteur.

**Pour que je me fie au tableau, dans l'ordre :** R1-R3 (fuseau, alerte juste) ; R4-R5 (aucun 0 ni « — » sans calcul) ;
R6 (du danger à l'étage) ; R7-R8 (« à confirmer » séparé et durable) ; R9-R10 (compacteur, changements dans Risques).

## Résumé (10 lignes)
1. 11 de mes 17 remarques tiennent sur les maquettes et dans le calcul : trois états, « vide », plus de tiret, RF à part, phrase calculée, mise en garde.
2. 3 tiennent en partie (fraîcheur, locaux sans BU, changements), 1 n'est pas vérifiable (étages), 2 sont pour plus tard (liste des locaux, avec régression ; pistes).
3. Bloquant (C) : vérifier dans Studio, avant collage, que la date du calcul se lit 10/12 00:00 et non 09/12 23:00 ; sinon l'alerte reste allumée tous les jours.
4. Bloquant (A, B) : plus de « 0 local existant » ni de « — » quand rien n'est calculé (D-A2, v3_B14b).
5. Gênant (A) : marge de minuit (D-A1), et un message distinct quand c'est la lecture qui date de la veille, pas le calcul.
6. Gênant (A) : un étage jamais calculé s'affiche « aucun local existant » : tester `NonCalc` avant `N = 0`.
7. Gênant (B) : les risques ne mènent plus au lieu ; clic sur un danger → étages par `LocEtagesAvec`, puis `Scr_Etage`.
8. Gênant (A, B) : « 1 sur 383 » et « 449 » cachent 382 réponses à confirmer ; séparer les chiffres, barre en deux segments.
9. Gênant (A) : le drapeau CON tombe à la première réponse saisie sur un étage ; constat daté durable, levé par Anand seulement.
10. Gênant (A, B, C) : compacteur hors BU absent de Jolimont, changements de sécurité absents de Risques, coupe héritée de v10 à éprouver.
