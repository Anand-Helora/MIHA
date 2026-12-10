# T21, avis de l'expert « gestion financière », tour 2

10 décembre 2026. Documents lus :
- `X/ARBITRAGE_1.md` ;
- table A : `PROPOSITION.md` (§2 et §3), `REVUE_DE_B.md`, `SPEC_FLUX_EXPORT.md`, `SPEC_FLUX_JUSTIFICATIF.md` ;
- table B : `PROPOSITION.md`, `REVUE_DE_A.md`.

J'ai regardé une à une les 21 maquettes `v2_*` de A et les 17 de B. J'ai vérifié dans `t21_a.py` les formules nouvelles :
`ProjBase`, `ProjHausse`, `ProjBaisse`, `ProjEstimHors`, `ProjHorsJournal`, `ProjMajTexte`, `ProjOrdreRegle`, `AVANT_F`, `MANQUE`,
`NOTES` et `Alerte`.

Recalcul : script indépendant, dans `/tmp/finx/` uniquement, à partir de `rounds/T17/data/` (relevé du 9/12). Le jour de référence
du planning est le 09/12/2026.

## 1. Recalculs sur ce que montrent les v2

| Indicateur | Valeur attendue | Affiché | Verdict |
|---|---|---|---|
| Base du taux d'engagement | 31 580 111 € (41 projets) ; 57,5 % | « 18,16 M€ engagés sur 31,58 M€ de budget, 41 projets qui ont les deux » (v2_a1) | accord |
| Base du taux de facturation | 33 113 111 € (45) ; 15,5 % | « 5,12 M€ facturés sur 33,11 M€ de budget, 45 projets » | accord |
| Écart décomposé | net +5 744 718 € ; base 9 235 510 € (+62,2 %) ; 11 hausses +6 215 418 € ; 1 baisse −470 700 € | « +5,74 M€ · +62,2 % » ; « budget 9,24 M€ · 11 hausses +6,22 M€ · 1 baisse −471 k€ » | accord ; arrondi (F21) |
| Estimations sans budget comparable | 12 projets, 4 578 700 € (11 sans budget, 1 à 0 €) ; 62 projets sans budget | identique ; « 62 projets en cours sans budget TVAC » | accord |
| File « Budget à encoder » | 11 estimations en tête : 000151 (1 052 700 €) … 000167 (40 000 €) | même ordre (v2_13, liste défilée) | accord |
| Point A | 3 ; 4,77 M€ 3/3 · non renseigné 0/3 · 4,90 M€ 3/3 · 1,54 M€ 3/3 ; Tubize, Kennedy, Constantinople 1 chacun ; 102,7 % sur 3 | identique (v2_a2b, v2_16) | accord |
| Point B par hôpital | Jolimont 5 (2,33 M€, engagé / budget 3,2 % sur 4) ; Lobbes 1 (100 k€) ; Nivelles 2 (115 k€, 58,1 % sur 1) ; Kennedy 2 (830 k€, 65,0 % sur 2) ; Bassin Est 8 (2,54 M€, 3,6 % sur 5) ; total 10 (3,37 M€, 22,0 % sur 7) | identique (v2_a2c) ; atlas : CHJ 5, CHN 2, KEN 2, CHL 1 (v2_11) | accord |
| Point B, ordre | 000180 (+2 925 300 €), 000033, 000202, 000145, 000146, 000138, 000182, 000168, 000206, 000148 | identique, A et B | accord |
| Point C | Kennedy 1 (budget 0 €), Warquignies 1 (250 k€, 27,4 % sur 1) ; ampleurs 550 000 € puis 6 752 € | identique (v2_a2d, v2_15) | accord |
| Point D | Jolimont 4, Lobbes 2, Tubize 3, Warquignies 3, HEL 1 ; Est 9, Ouest 3 | identique (v2_a2e) | accord |
| Fraîcheur | tous : 69 au 08/12, 1 plus ancien, 49 sans suivi ; Kennedy : 20 / 5 ; Faisabilité : 4 / 22 ; point B : 10 | identique sur les 4 écrans | accord |

Aucune valeur affichée n'est fausse. Ce qui suit porte sur la lecture et la piste d'audit.

## 2. Suivi des remarques F1 à F15

| # | État | La réponse tient ? | Ce qui reste |
|---|---|---|---|
| F1 | en partie | Oui. MIHA ne fait qu'ajouter des lignes, et « Journal non protégé » s'affiche dans `Scr_ProjMaj`. | Droits « Ajouter et lire » et historique des versions : tâche d'Anand (§12 étape 1). Toujours **bloquant pour la mise en service**, pas pour le collage. L'avertissement dans `Scr_ProjParam` est renvoyé au lot suivant : acceptable. |
| F2 | faite | oui | — |
| F3 | faite | oui | arrondi des composantes (F21) |
| F4 | faite (A et B) | oui | — |
| F5 | faite, sauf l'écriture de « Suivi budgétaire au » | Oui : c'est la question 1 à Anand, et l'option prudente est tenue. | « Reprendre le suivi » remplit aussi la date (F22) |
| F6 | faite (A, B, SPEC) | oui (v2_7, v2_17) | conséquence sur le modèle du classeur (F20) |
| F7 | faite | Oui, techniquement. | Elle signalera chaque reprise d'un fichier de contrôle hors MIHA (F17). |
| F8 | faite (panneau, SPEC) | oui | F20 |
| F9 | faite | oui | — |
| F10 | faite | oui | — |
| F11 | faite (compte au pied) | oui | « Déposé par » : question 2 à Anand |
| F12 | en partie | En partie. La note « suivi … sans aucun montant repris » est faite. L'onglet « N° FM partagé » n'est pas fait, faute de place. « 00-0000000 » est renvoyé à Anand. | une autre place possible (F24) |
| F13 | en partie | **Non pour B** (F19) | atlas en k€ / M€ |
| F14 | faite (`AVANT_F`) | oui | — |
| F15 | faite (v2_6) | oui | — |

## 3. Ce qui reste à faire, par priorité

### F16. La couleur d'alerte colore un taux agrégé qui n'est pas en alerte (introduit par la v2)
- **Écran et zone** : `Scr_Projets`, tableau des hôpitaux, colonne comparée « Engagé / budget » : chiffre et jauge (v2_a1, v2_a2,
  v2_a3).
- **Ce qui gêne** :
  - Kennedy 68,8 %, Constantinople 92,1 % et Tubize 135,2 % sont en orange, parce que chacun a un projet au point A.
  - Nivelles 64,1 % reste neutre.
  - Jolimont, qui compte 5 projets au point B, reste neutre lui aussi, puisque la couleur suit A pour l'engagé.
  - Les lignes de bassin ne sont jamais colorées.
  - `Alerte` est calculée au niveau du projet (`ProjRegle`), mais elle est posée sur le **taux de l'hôpital**, qui mélange 15
    projets pour Kennedy.
- **Pourquoi** : le lecteur comprend « 68,8 % dépasse un seuil » et « 64,1 % non ». C'est une règle de projet appliquée à un
  agrégat, donc deux populations mêlées dans une seule cellule. La légende ne suffit pas à corriger cette lecture.
- **Proposition** :
  - laisser le taux et la jauge neutres ;
  - porter le signal sur un marqueur à part, sur la ligne de l'hôpital : la lettre et le nombre, « A 1 », déjà calculés par
    `Alerte` et déjà dans le nom accessible ;
  - légende : « A 1 : un projet de l'hôpital au point A ».
  - Cela respecte l'arbitrage 6 : la couleur suit toujours la règle et son seuil.
- **Priorité** : important. **Table** : A.

### F17. Le rapprochement journal / liste (F7) va signaler chaque reprise d'un fichier de contrôle faite hors MIHA
- **Écran et zone** : vue projet, « À vérifier : … la liste diffère du dernier changement inscrit au journal » ; pied du panneau
  Total.
- **Ce qui gêne** :
  - Les montants entrent aujourd'hui par la reprise du fichier de contrôle : 69 projets au 08/12, « CB_P1 7 sites_TR 2026 3.xlsx ».
    Cette reprise ne passe pas par MIHA et n'écrit rien au journal. La saisie en série journalisée (T17 ARBITRAGE, décision 5,
    priorité P1) n'est pas dans ce lot.
  - Dès qu'un projet aura une mise à jour faite dans MIHA, la reprise suivante du fichier le fera apparaître en « modifié hors MIHA,
    ou ligne de journal manquante ».
  - Le contrôle est juste, mais il donnera l'alerte pour chaque reprise, et le message n'aide pas à trier.
  - Pour l'audit, la conséquence est plus grave : le journal ne couvre aujourd'hui **aucun** des 70 suivis.
- **Pourquoi** : une alerte qui sonne à chaque reprise normale n'est plus lue. Et le principal canal d'entrée des montants échappe
  à la piste d'audit.
- **Proposition** :
  1. Tour 3, table A : nuancer le message par la date du suivi. Si « Suivi budgétaire au » est postérieur au jour du dernier
     changement journalisé, afficher « valeur probablement reprise du fichier de contrôle du jj/mm/aaaa (hors MIHA) » (proposé).
     Sinon, garder le message actuel. Le même jour, le cas reste ambigu : garder le message actuel et le dire.
  2. Anand : décider le canal d'entrée des montants. Soit la saisie en série par fichier dans MIHA, journalisée (décision 5 de
     T17), soit une reprise hors MIHA qui écrit elle aussi une ligne de journal par champ. Cette question va avec sa question 1
     (« Suivi budgétaire au »).
- **Priorité** : important. **Table** : A, et Anand.

### F18. La fraîcheur « dernière mise à jour dans MIHA » vaut pour tout le groupe, même sous une portée
- **Écran et zone** : sous-titre des écrans de B (« Kennedy : 25 projets en cours · suivi budgétaire au … pour 20 projets, aucun
  pour 5 · aucune mise à jour dans MIHA », v2_10, v2_11, v2_12) ; `ProjFraicheur(t)`.
- **Ce qui gêne** :
  - `ProjSuiviTexte(t)` porte bien sur la portée. Mais `ProjMajTexte()` lit tout le journal, sans tenir compte de la portée.
  - Après une mise à jour à Jolimont, l'atlas filtré sur Kennedy affichera « dernière mise à jour dans MIHA le … ».
  - La même phrase mêle donc deux populations.
- **Pourquoi** : c'est le repère de confiance de chaque écran. Un directeur qui regarde Kennedy conclura que les chiffres de
  Kennedy ont bougé.
- **Proposition** :
  - `ProjMajTexte(t: TProjs)`, filtré sur les projets de `t` (`ProjetId in t.ID`) ;
  - `ProjFraicheur(t)` l'appelle ;
  - le pilotage garde `t` = tous les projets en cours ;
  - B n'a rien à changer : il passe déjà `t`.
- **Priorité** : important. **Table** : A (contrat), puis vérification par B.

### F19. L'atlas écrit encore les montants d'un projet en k€ / M€ (arbitrage 3 non appliqué)
- **Écran et zone** : `Scr_ProjAtlas`, liste de droite (v2_9, v2_10, v2_11).
- **Ce qui gêne** :
  - Même projet, trois écritures différentes : 000033 donne « +681 k€ · budget 169 k€ » dans l'atlas, mais « +681 078 € » et
    « 168 922 € » au pilotage et dans la file.
  - 000216 donne « 1,36 M€ » dans l'atlas et « 1 358 000 € » au pilotage.
  - B justifie ce choix « comme les listes du pilotage (D7) ». Ce n'est plus vrai : A est passé aux euros entiers (arbitrage 3).
- **Pourquoi** : on rapproche ligne à ligne avec le fichier de contrôle, qui est en euros. L'arbitrage dit « une seule fonction de
  montant pour tous les écrans ».
- **Proposition** : `ProjMontant` et `ProjEurSigne` pour tout montant d'un projet (B1 de la revue de A) ; `ProjCourt` reste pour
  les agrégats.
- **Priorité** : important. **Table** : B.

### F20. Le contrôle de l'export (F2, F3, F6) suppose un modèle de classeur modifié
- **Écran et zone** : `SPEC_FLUX_EXPORT.md` §6, `ProjControle` (6 indicateurs ajoutés) et note « à ajouter au modèle ».
- **Ce qui gêne** :
  - Mes remarques F2 et F3 ont fait ajouter 6 indicateurs à `ProjControle`.
  - Le modèle v2 ne les a pas, et la consigne dit « le classeur v2 reste tel quel ».
  - Collée telle quelle avec le modèle v2, la SPEC donnerait **« À vérifier » à chaque export**.
  - Le papier montrerait par ailleurs « 57,5 % sur 41 » sans sa base, alors que l'écran la montre.
  - Même chose pour « non calculé » (F6), que le script v2 n'imprime peut-être pas.
- **Pourquoi** : un contrôle qui échoue à chaque fois ne contrôle plus rien. Et l'écran ne dit plus la même chose que le papier.
- **Proposition** :
  - tant que le modèle n'est pas changé, retirer ces 6 indicateurs de `ProjControle`, et écrire dans la SPEC qu'ils attendent une
    v3 du modèle ;
  - question à Anand : accepte-t-il une v3 du modèle, avec les bases, les hausses et baisses, et « non calculé » ?
- **Priorité** : important, avant la construction du flux. **Table** : A (SPEC), Anand.

### F21. Arrondis du panneau : les composantes ne refont pas le total affiché (confort)
- **Écran et zone** : panneau Total, ligne de l'estimation revue.
- **Ce qui gêne** : +6,22 M€ − 471 k€ = 5,749 M€, alors que l'écart net affiché est +5,74 M€. Le tableau des hôpitaux a une note
  d'arrondi, le panneau n'en a pas.
- **Proposition** : ajouter « (arrondis ; montants exacts au survol) » à la ligne de méthode du pied, et mettre les montants exacts
  dans l'info-bulle de la ligne.
- **Priorité** : confort. **Table** : A.

### F22. « Reprendre le suivi » remplit le fichier et sa date : le contrôle de date devient automatique (confort)
- **Écran et zone** : `Scr_ProjMaj` (v2_a4).
- **Ce qui gêne** : un seul clic remplit les deux champs obligatoires avec la pièce précédente. L'alerte « fichier plus ancien »
  ne peut alors jamais se déclencher. Une nouvelle valeur peut être attribuée à l'ancien fichier sans y penser.
- **Proposition** (proposé) : quand le suivi est repris, le pied le dit : « pièce reprise du dernier suivi (fichier du 08/12/2026) :
  à n'employer que si les nouvelles valeurs viennent de ce fichier ».
- **Priorité** : confort. **Table** : A.

### F23. Pendant la lecture, la couleur d'alerte apparaît sur les « … » (confort)
- **Écran et zone** : tableau, état chargement (v2_a6) : les « … » de Tubize, Kennedy et Constantinople sont en orange.
- **Ce qui gêne** : la couleur est calculée sur l'ancienne `colProj` alors que les chiffres sont masqués. C'est un signal sans
  donnée.
- **Proposition** : ne poser la couleur que si `gProjEtat = "pret"` (`lblTabMes`, `rectTabJaugeV`).
- **Priorité** : confort. **Table** : A.

### F24. Petites incohérences entre les écrans (confort)
- **Écart en pourcentage** : il est affiché au point B de A (« +19 502,0 % ») et retiré de la file de B (D19). Choisir une seule
  façon de présenter l'écart d'un projet.
- **« Voir la file »** : le lien part de « 12 estimations sans budget comparable » et ouvre une file qui n'en montre que 11.
  000209, budget à 0 €, est dans C. Ajouter à la ligne « (000209 : point C) ».
- **N° FM partagé** (F12) : faute de place dans la barre, l'écrire dans la vue projet, sur la ligne d'identité : « N° FM
  24/3001202 · aussi porté par 000139 » (calculé : `Filter(colProj, FM = p.FM && Num <> p.Num)`, hors provisoires).
- **Tables** : A et B.

## 4. Les 3 points à régler au tour 3

1. **F16** : ne plus colorer un taux d'hôpital. Le signal du point A ou B devient un marqueur « A n » sur la ligne de l'hôpital,
   et le taux reste neutre. (A)
2. **F18** : fraîcheur par portée. `ProjMajTexte(t)` ne parle que des projets affichés, sur les quatre écrans. (A, puis B)
3. **F17** : message du rapprochement nuancé par la date du suivi (« valeur probablement reprise du fichier de contrôle du … »),
   et question à Anand sur le canal d'entrée des montants. Aujourd'hui, le journal ne couvre aucun des 70 suivis. (A, Anand)

À faire aussi au tour 3, sans débat : F19 (euros entiers dans l'atlas, B) et F20 (retirer de `ProjControle` ce que le modèle v2 ne
contient pas, A).

Reste hors des tables : les droits « Ajouter et lire » du journal (F1). Ils sont toujours bloquants pour la mise en service auprès
des encodeurs.
