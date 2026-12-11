# TR-B, tour 1 — membre « données Melina et MIHA » (11/12/2026, soir)

Sources lues : TR3/CONSIGNE.md, TR3/DONNEES_TR3.md (relevé REST 18 h 40), DONNEES.md, AVIS_CONSEILLER.md, TRAME_DECISION.md,
P1_A/B/C, P2_*, code CODE/env_tdb.py, env_coupe.py, env_fiches.py, env_points.py, env_qualite.py. Rien n'a été écrit dans SharePoint.
Statuts : **R** règle citée, **BP** bonne pratique, **AD** à décider (Anand ou responsable environnement), « à valider » si non vérifié.

## 1. Constat : ce que Melina contient et ce que MIHA en fait (lu dans le code)
- Melina-Type a désormais ClasseReg (« Classe réglementaire », choix unique A / B1 / B2 / Hors AGW 1994). Renseignée sur 2 types
  sur 12 : DASRI (ID 7) et cytotoxiques (ID 8) = B2 ; 10 vides. Le code de liste du DASRI est « B2 » (WasteCode), homonyme de la classe.
- Lecture : env_tdb.py, FLUX, `Classe: ty.'Classe réglementaire'.Value` ; colEnvType charge **tous** les types, actifs ou non
  (`Filter('Melina-Type', StartsWith(Title, ""))`) ; seules les affectations Flow actives sont gardées (`Filter(colEnvFluxSrc, Actif)`).
- « Avec un flux B2 » : `Filter(colEnvFlux, Classe = "B2")` (tableau de bord : NbBuB2, BuB2 ; coupe : drapeau B2 par BU ; points : NbB2).
- Points mixtes : point recevant au moins un flux `Classe = "B2"` et un flux `Classe <> "B2"`. Une classe vide ou « Hors AGW 1994 »
  compte donc comme « autre flux » (en Power Fx, vide <> "B2" est vrai) : comportement prudent, à garder.
- Contrôle « classe vide » (env_qualite.py) : `Filter(colEnvType, Actif && IsBlank('Classe réglementaire'.Value))`, avec le nombre
  d'affectations. Écart avec DONNEES_TR3 : le code liste les types **actifs** sans classe (affectés ou non), pas seulement les affectés.
  Aujourd'hui : 10 lignes.
- Puce de classe (env_fiches.py, puce_classe) : « Hors AGW 1994 » → « hors », vide → « n.c. » ; orange seulement pour B2.
- Textes figés qui deviendront faux dès qu'une autre classe sera saisie :
  a) env_qualite.py, REGLES « classe » : « Seuls DASRI et cytotoxiques sont classés (B2). » ;
  b) env_tdb.py, pied : « renseignée seulement pour les types que l'AGW [...] range en B2 (DASRI, cytotoxiques) » ;
  c) env_fiches.py, fiche flux, lblOblNote : « Type non classé B2 dans Melina-Type » affiché aussi pour un type classé A ou hors AGW ;
  d) env_coupe.py, infobulle lblFxClasse : « Classe Hors AGW 1994 » (lourd).
- Aucun historique de classe : MIHA lit la valeur courante du type ; un changement de classe modifie rétroactivement tous les écrans.
- Non géré : affectation active sur un type désactivé (le type est retrouvé, sa classe compte, aucun signalement).

## 2. Modèle de données de la classe
Base réglementaire : AGW du 30/06/1994, art. 1, 4° à 6° (classes A, B1, B2), lu sur Wallex par l'équipe A (version au 08/04/2020).
Codes européens : liste des déchets, décision 2000/532/CE modifiée par la décision 2014/955/UE (JO L 370 du 30/12/2014), vérifiée ce
soir sur une copie publiée par SEPA : 18 01 03* (déchets dont la collecte et l'élimination font l'objet de prescriptions particulières
vis-à-vis des risques d'infection), 18 01 06*, 18 01 07, 18 01 08* (médicaments cytotoxiques et cytostatiques), 18 01 09 (autres
médicaments). L'astérisque marque un déchet dangereux dans cette liste. Transposition wallonne du catalogue : **à valider** (non lue).

Avis : **ClasseReg seule ne suffit pas, mais une seule colonne de plus suffit pour l'instant.**
- La classe AGW 1994 répond à « comment le gérer à l'hôpital » ; le code LER/EURAL répond à « comment le déclarer et l'enlever »
  (registre, collecteur). Ce sont deux axes, pas des doublons : un DEEE est « Hors AGW 1994 » et a pourtant un code LER.
- La catégorie de danger se lit dans l'astérisque du code LER : une colonne « dangereux oui/non » séparée ferait double saisie
  et risque de diverger. À ne pas créer tant que le code LER n'est pas rempli.
- Limite du niveau « type » : certains types n'ont pas une seule classe ni un seul code. Équipe A : résiduels = A hors zone de soins,
  B1 en zone de soins (art. 1, 4° et 5°) ; médicaments = 18 01 08* ou 18 01 09 selon leur nature. Un choix unique sur le type ne
  peut pas l'exprimer.

## 3. Propositions (numérotées)
**Dans Melina (à faire par son propriétaire ; MIHA reste en lecture seule)**
1. Garder ClasseReg en choix unique, valeurs A / B1 / B2 / Hors AGW 1994, et **laisser vide** tant que la classe n'est pas validée :
   vide = « non classé », jamais une classe par défaut (AD pour le remplissage, R pour les valeurs).
2. Pour un type dont la classe dépend du lieu (résiduels, peut-être chimiques de labo) : ne pas forcer une valeur ; deux options
   pour Anand (question 3) : valeur de choix « Selon le local (A ou B1) », ou classe portée par l'affectation (Melina-Flow).
3. Ajouter à Melina-Type une colonne texte « Code LER » (format « 18 01 03* »), optionnelle, remplie par le responsable environnement
   à partir de la liste européenne et des documents du collecteur ; plusieurs codes séparés par « ; » si le type en couvre plusieurs (AD).
4. Renommer le code de liste du DASRI (WasteCode « B2 ») pour éviter la confusion avec la classe B2 (AD, effet sur Melina à vérifier).
5. Historique : vérifier que l'historique des versions SharePoint est actif sur Melina-Type (à valider, non relevé ce soir) ; c'est
   la trace la plus simple d'un changement de classe. Ajouter au besoin une colonne date « Classe valable depuis » (AD). Pas de liste
   d'historique dédiée tant qu'il n'y a qu'un site et des données de test.
6. Statut de validation : la décision ENV n° 3 dit « table proposée, non validée ». Puisque la classe est maintenant saisie dans Melina,
   soit la saisie vaut validation (règle à écrire), soit une colonne oui/non « Classe validée » (sans nom de personne) (question 2).

**Dans MIHA (lecture seule, sans contrôle de plus sur Scr_EnvTdb : 114 sur 121)**
7. Corriger les textes figés a) à d) du §1 : formulations qui ne citent plus de types en dur, p. ex. « Type actif de Melina-Type sans
   classe réglementaire » ; pied : « classe lue dans Melina-Type » ; fiche flux hors B2 : « Classe A, B1 ou hors AGW : pas de rappel
   d'obligation affiché dans MIHA » ; infobulle : « Hors AGW 1994 (autre régime, à vérifier) ». Changement de texte seulement.
8. Classe vide : garder « n.c. » gris, la compter comme « autre flux » aux points mixtes, et la garder dans le contrôle « classe vide ».
   Sur la coupe, le filtre « Avec flux, sans B2 » doit dire « sans flux classé B2 » : une BU dont les flux sont non classés n'est pas
   « sans B2 » au sens du texte, seulement au sens des données.
9. Restreindre le contrôle « classe vide » aux types actifs **affectés** (comme l'écrit DONNEES_TR3), ou garder tous les actifs en
   triant les affectés en tête : AD (question 5). Le nombre d'affectations est déjà dans la note.
10. Nouveau contrôle qualité, sur Scr_EnvQualite seulement : « affectation active sur un type désactivé dans Melina-Type ».
    Coût : une ligne de plus dans REGLES et un ForAll dans LIGNES ; la galerie des règles est dimensionnée à 6 × 78 : passer
    à 7 lignes ou activer le défilement (à vérifier au codage, aucun contrôle de premier niveau ajouté au tableau de bord).
11. Type désactivé sans affectation : ignoré partout (déjà le cas pour NbTypesTot, TypesAbsents et le contrôle « classe vide »).
12. « Hors AGW 1994 » : jamais orange, jamais compté comme B2 ; puce « hors » ; fiche flux : « autre régime, non vérifié dans MIHA »
    (le régime des médicaments, piles et DEEE n'a pas été vérifié, P1_A).
13. Si la colonne Code LER est créée : l'afficher sur la fiche flux (volet de droite, liste dl, une ligne de plus) et, avec
    l'astérisque, la mention « dangereux (liste 2000/532/CE) » ; rien sur le tableau de bord.
14. Changement de classe : MIHA affiche la classe courante avec la date de dernière modification du type (colonne Modified, déjà
    lisible) sur la fiche flux ; pas de reconstitution historique dans MIHA.
15. Une classe « B1 » ou « A » ne déclenche aucune alerte nouvelle : pas de pastille « classe la plus sensible » par étage tant que
    la table n'est pas validée et que le type de BU manque (décision ENV n° 4, TR-A).

## 4. Qui remplit la classe
Le responsable environnement (contenu, avec texte cité) ; le propriétaire de Melina (Anand) saisit ou délègue. MIHA ne remplit rien.
Ordre proposé : DASRI et cytotoxiques (fait, R), puis les types « Hors AGW 1994 » s'ils sont confirmés (médicaments, piles, DEEE,
P1_A : AD), puis les types A, enfin les cas « selon le lieu ». Données actuelles : de test, un seul site (CHJ).

## 5. Questions pour Anand
1. Qui saisit ClasseReg dans Melina : vous, le responsable environnement, ou un autre rôle (sans nom affiché dans MIHA) ?
2. La saisie de ClasseReg vaut-elle validation, ou faut-il une colonne « Classe validée » (proposition 6) ?
3. Résiduels et chimiques de labo (classe selon le lieu) : valeur « Selon le local », classe sur l'affectation, ou vide ?
4. Voulez-vous une colonne « Code LER » dans Melina-Type, et qui la remplit (responsable environnement, collecteur) ?
5. Contrôle « classe vide » : tous les types actifs, ou seulement ceux qui ont au moins une affectation ?
6. L'historique des versions est-il actif sur Melina-Type ? Faut-il une date « Classe valable depuis » ?
7. Peut-on renommer le code de liste « B2 » du DASRI dans Melina-Type ?
8. Une affectation sur un type désactivé : erreur à corriger dans Melina, ou cas normal (fin d'un flux) à ignorer ?
