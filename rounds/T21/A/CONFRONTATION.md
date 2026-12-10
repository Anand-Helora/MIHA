# T21, table A, tour 3 : confrontation avec B et les experts

10 décembre 2026, vers 02 h. Lus : `X/ARBITRAGE_2.md` (essai réel dans Studio et décisions 1 à 9), `X/AVIS_FINANCE_2.md` (F16 à F24),
`X/AVIS_DIRECTION_2.md` (D22 à D30), `B/REVUE_DE_A.md` (§5, suivi de R1 à R11), `B/PROPOSITION.md` (v2 puis v3), `B/CONFRONTATION.md`
(01 h 42) et `B/t21_b.py` (01 h 42). Ce que A a changé est dans `t21_a.py` v3 et vérifié par `essai_a.py` (« Résultat : OK », avec le
dernier code de B : §4).

## 1. Accords (appliqués des deux côtés, vérifiés par l'essai)

| Sujet | Source | A | B |
|---|---|---|---|
| Colonne « Description du justificatif » | essai de Studio | `x.'Description du justificatif'` (lecture et SPEC) ; `Description` native jamais employée | sans objet |
| Montant d'un projet en euros entiers partout | décision 1, D25, F19, B1 | `ProjMontant` | atlas passé de `ProjCourt` à `ProjMontant` (essai de A : aucun `ProjCourt` dans les écrans de B) |
| Une seule écriture de l'écart d'un projet (€ et %) | décision 1, F24 | `ProjEcartTexte(v, budget)` publié : liste des points A et B, vue projet | même fonction : file (Écarts), note du point A, atlas |
| Pas de couleur d'alerte ; « A 1 » à côté du nom | décision 2, D23, F16, F23 | `ProjMarques(t)` ; taux et jauges neutres ; rien pendant la lecture ni avec un point ouvert | sans objet (fonction offerte, facultative) |
| Sous-titre court, identique sur les quatre écrans | décision 3, D22, D24 | `ProjFraicheur(t)` seul ; « TVAC » au panneau et à la légende ; détail au survol | `ProjFraicheur(t)` seul ; « montants TVAC » au pied de la file. **Essai : même texte sur les quatre écrans** |
| Fraîcheur par portée | décision 4, F18 | `ProjMajTexte(t)`, `ProjFraicheur(t)` ne lisent que le journal des projets de `t` | passait déjà `t` |
| Rapprochement nuancé | décision 5, F17 | « À noter : … probablement reprise du fichier de contrôle du … (hors MIHA) » ; « cas ambigu » le même jour ; deux comptes au pied | sans objet |
| Contrôle d'export sur le modèle v2 | décision 6, F20 | `ProjControle` limité aux 23 indicateurs v2 ; les 6 autres attendent une v3 (`SPEC_FLUX_EXPORT.md` §9) | sans objet |
| « non calculé » en toutes lettres | décision 7, D29 | partout (panneau, liste, vue) | partout ; « n. c. » seulement dans les cases de 40 à 48 px, avec info-bulle et nom accessible « non calculé » |
| « Total HELORA », « 9 hôpitaux et entités » | décision 8, D28 | déjà le cas ; `ProjPorteeNom` publié (ajouté au contrat) | fil, titre et liste « Hôpital » par `ProjPorteeNom` et `ProjTableau` ; « Tous les hôpitaux » absent (essai) |
| D26, D27 | décision 9 | intitulés sur deux lignes ; plus de colonne de rapport sans point ; une mention « budget et engagé non renseignés » ; colonne du tableau qui suit le point ; C et D : le nombre seul | sans objet |
| `gProj` défini une seule fois | B2 (revue de B par A) | `ProjetsCharger(false)` crée `gProj` | plus aucun `Set(gProj, {…})` (essai) |
| Bouton d'export masqué sous « Planning · projet … » | D30 | fait (essai) | sans objet |
| 000209 (budget à 0 €) expliqué | D30, F24 | « 1 à 0 € : point C » dans la ligne des estimations sans budget comparable | définition de l'onglet « Budget à encoder » |
| N° FM porté par deux projets | F12, F24 | vue projet : « N° FM 24/3001202 · aussi porté par 000139 » (hors provisoires) | pas d'onglet, faute de place |
| Revue croisée | R1 à R10 ; B1 à B9 | R1 à R6, R8, R10 traités et vérifiés par B ; R7 sans objet (plus de couleur) | B1 à B9 repris (B/CONFRONTATION §1) |

## 2. Désaccords ou réserves qui restent

Entre A et B, **aucun désaccord ouvert** : les points du tour 2 (format de l'atlas, forme de `gProj`, sous-titre, nom de la portée,
« n. c. ») sont réglés par l'arbitrage 2 et appliqués des deux côtés. Restent des réserves partagées, que nous renvoyons à Anand :

1. **Pourcentage de l'écart dans les listes** (D19 au tour 1, réserve de B). Une seule écriture (décision 1) donne « +2 925 300 € ·
   +19 502,0 % » pour 000180 (budget 15 000 €). Le tri se fait sur les euros ; le pourcentage n'aide pas à décider pour un petit
   budget. A et B appliquent l'arbitrage ; si Anand préfère, une seule fonction change (`ProjEcartTexte`), pour les deux tables.
2. **Ordre des phases** (D6). L'ordre du cycle s'applique partout (arbitrage 4 du tour 1) ; à Jolimont l'Exécution est sous la ligne
   de flottaison. A et B n'ont pas changé.
3. **Sous-titre de suivi budgétaire sur le planning** (D24), écran sans montant : B suit l'arbitrage (même phrase partout), A aussi.
4. **Champs non journalisés** (F17, F5) : MIHA ne touche pas « Suivi budgétaire au » ni « Source du suivi » (option prudente) ; le
   journal ne couvre aujourd'hui aucun des 70 suivis. Le message est nuancé (décision 5), le fond reste une décision d'Anand.
5. **R9** (« 00-0000000 » n'est pas reconnu comme provisoire) : A garde la règle « XX » ; question à Anand.
6. **R11** (le Patch réécrit les colonnes inchangées avec la valeur relue) : non changé, à vérifier sur l'historique des versions
   d'un projet de test ; B ne l'a pas revu.
7. **F1** (journal en ajout seul) : MIHA ne fait qu'ajouter et affiche « Journal non protégé » ; les droits SharePoint restent une
   tâche d'Anand, **bloquante avant l'ouverture aux encodeurs**.
8. **F20** : les 6 indicateurs (bases, hausses et baisses, « non calculé ») ne seront contrôlés que si le modèle passe en v3 ;
   l'arbitre indique que le modèle reste tel quel : l'écran montre donc plus que le papier.

## 3. Ce que A reprend

- **De B** : le sous-titre réduit à la seule fraîcheur (B l'avait fait le premier ; A l'aligne, et l'essai compare les quatre
  écrans) ; « TVAC » déplacé hors du sous-titre (A : panneau et légende) ; le besoin de `ProjPorteeNom` et de `ProjTableau.Retrait`
  au contrat (36 noms, signatures dans `PROPOSITION.md` §4.3) ; les questions 1, 3, 4 et 6 de B, fusionnées ci-dessous.
- **De la finance** : F16 à F24 pour A (marqueurs, rapprochement nuancé, fraîcheur par portée, contrôle limité au modèle v2, montants
  exacts au survol, « pièce reprise du dernier suivi » après « Reprendre le suivi », une seule écriture de l'écart, « 1 à 0 € :
  point C », N° FM partagé dans la vue).
- **De la direction** : D22 à D27 et D30 pour A (allègement, marqueurs, euros entiers, intitulés lisibles, colonne du tableau qui suit
  le point, export masqué sous un titre de B).
- **Laissé** : D8 (lien de l'écart net vers la file) ; « Voir la file » mène toujours à « Budget à encoder ».

## 4. Intégration finale avec B

Dernier passage : 10/12/2026, de 02 h 07 à 02 h 08 (avec `--maquettes`) : `essai_a.py` avec `B/t21_b.py` du 10/12 à 01 h 42 : B
s'applique après A (20 écrans), 6 110 formules de B contrôlées, noms uniques, navigation, barre de vues et contrat ; totaux de A
inchangés ; même sous-titre sur `Scr_Projets` et les trois écrans de B ; `B/essai_b.py --avec-a` : « Résultat : OK ».

## 5. Ouvert pour Anand (questions courtes)

1. Montants : par quel canal entrent-ils (saisie dans MIHA journalisée, ou reprise hors MIHA qui écrit aussi au journal) ? Et MIHA
   doit-il écrire « Suivi budgétaire au » et « Source du suivi » lors d'un « Contrôle budgétaire » ? (F5, F17)
2. Journal : quand créer le niveau « Ajouter et lire » pour les encodeurs, et vérifier l'historique des versions ? (F1, R11 ; bloquant
   avant l'ouverture aux encodeurs)
3. Écart d'un projet dans les listes : garder le pourcentage (« +19 502,0 % » pour 15 000 €) ou le réserver à la vue projet ? (D19, B)
4. Listes : Exécution d'abord, ou l'ordre du cycle (aujourd'hui) ? (D6)
5. Modèle du classeur : une v3 avec les bases, hausses et baisses et « non calculé », ou le contrôle reste limité au v2 ? (F20)
6. « 00-0000000 » (000000, HEL) : N° FM provisoire ? (F12, R9)
7. Justificatifs : une colonne « Déposé par » dans « Exports MIHA » ? Qui supprime un fichier déposé par erreur ? (F11)
8. Un classeur « à vérifier » peut-il servir en réunion ? (D13 ; aujourd'hui : « À ne pas diffuser avant vérification »)
9. N° FM porté par deux projets : la mention dans la vue projet suffit-elle ? (F12, F24)
10. Planning : garder le sous-titre « suivi budgétaire au … » pour l'uniformité ? Atlas : le garder dans la barre ? (D24, D20, B)
