# INC TR5 — Contrôle de la maquette P6 : extincteurs modifiables et ajoutables (13/12/2026)

Contrôle indépendant. Lu : CONSIGNE, DECISIONS_TR5 (14 décisions, 11 questions), RELEVE_CODES, T1_A, T1_B, T1_C, `maquette/inc/gen_inc6.py`,
texte des 10 planches `P6_*.dc.html`, notes p6 de `canvas.json`, les 10 captures. Recoupé avec `chj_blocA_extincteurs.json`, `chj_etages.json`,
`COLONNES_EXTINCTEURS.md`, `DONNEES_MAQUETTE.md`, `P5_EtageFiche` et `P5_Tournee`. Aucun fichier modifié hormis celui-ci.

Gravité : **bloquant** = à corriger avant de montrer P6 à Anand ; **à corriger** = écart avec une règle du projet ou une décision ;
**mineur** = lisibilité ou finition.

## Défauts

1. **EtageSucces · bloquant.** Le message annonce « 3 changements écrits », mais la fiche affichée garde « Installation, péremption, dernier
   contrôle : non renseignés ». La date du dernier contrôle 12/12/2026, écrite dans FicheRelire, n'apparaît pas : la planche montre une écriture
   qui semble ne pas avoir eu lieu. Cause : `cles_fiche` (gen_inc6.py l.94) écrit les dates en dur.
   Correction : lire les dates dans la fiche ; après l'écriture, « Installation, péremption : non renseignées · dernier contrôle : 12/12/2026 ».

2. **FicheAjoutErreur · bloquant.** « Ce qui sera écrit » liste Étage, Local, Code, Type, Statut, mais pas « Cartouche : Illisible ». Ce champ
   est pourtant choisi, et cité sous « À relire » : il serait écrit sans être annoncé. La décision 5 écrit aussi toutes les autres colonnes à vide,
   et rien ne le dit. Correction : lister chaque champ renseigné (Cartouche, et la date de péremption marquée en erreur), puis une ligne « Autres
   champs : écrits vides (non renseigné) ». Pour un ajout, mettre des colonnes « Champ / Valeur » plutôt que « — → ».

3. **FicheAjout, FicheAjoutErreur · bloquant.** Le parcours d'ajout s'arrête sur « Relire l'ajout » inactif. Aucune planche ne montre : la relecture
   de l'ajout, le bouton « Ajouter CHJ/A/08/02/EXTIN04 » (décision 9), le code relu dans la liste juste avant d'écrire (décision 6), le retour au
   local avec « … ajoutée dans MIHA » et le local 002 qui compte 1 fiche. Anand ne peut donc pas valider l'écriture d'un ajout.
   Correction : ajouter une planche P6_FicheAjoutRelire avec la saisie figée, Champ / Valeur, « Ajouter CHJ/A/08/02/EXTIN04 », « Revenir à la
   saisie » et le texte « Si ce code a été pris entre-temps, rien n'est écrit ». Ajouter aussi une vignette du succès dans le volet du local 002.

4. **EtageSucces · à corriger.** « EXTIN02 modifiée : 3 changements écrits le 13/12/2026 à 21 h 05. Chiffres de l'étage, de la coupe et du pôle
   refaits. » La décision 10 dit « CHJ/A/08/09/EXTIN02 modifiée dans MIHA : … », et l'accueil est aussi recalculé.
   Correction : code complet, « modifiée dans MIHA », « … de la coupe, du pôle et de l'accueil refaits ».

5. **EtageFiche, EtageLecture, EtageSucces · à corriger.** La fiche affiche « modifiée le 10/06/2026 par RECKEM Anand », alors que la question 11
   demande s'il faut afficher ce nom. La décision 10 l'a déjà adopté : décision et question se contredisent. Le nom n'est pas non plus lu fiche par
   fiche : le json n'a pas de colonne « modifié par », et RELEVE_CODES ne donne qu'un total (RECKEM 295, BONILLA-CRUZ 1, fiche non identifiée).
   Correction : soit retirer la question 11, soit afficher « par ‹ Modifié par › » avec la mention « question 11 ». Relever « Modifié par » de
   EXTIN02 avant d'écrire le nom en clair.

6. **Notes p6_spec3, DECISIONS · à corriger.** La décision 13 demande de montrer « fiche suivante » comme question, mais aucune des 11 questions
   n'en parle. Correction : ajouter une question 12 : « Pour reporter une tournée, voulez-vous un bouton « Écrire et passer à la fiche
   suivante » ? »

7. **Notes, FicheAjout · à corriger.** Une question manque : le code des étages « b » (N01b, 26 locaux ; N02b, 33 locaux ; bloc N, `chj_etages.json`).
   Les tables A et B l'avaient posée, mais elle s'est perdue dans DECISIONS, et la décision 6 ne traite que N0x et S-x. Pourtant, on peut ajouter
   un extincteur à ces étages (locaux sans fiche). Correction : ajouter une question 13 ; d'ici là, écrire « graphie à confirmer » sous le code,
   comme pour un bloc sans précédent.

8. **Planches Fiche, note p6_spec2 · à corriger.** Les trois dates sont libellées « · jj/mm/aaaa », et « 31/02/2027 n'existe pas » bloque
   l'ajout, alors que le format des dates est encore la question 3. De plus, p6_spec2 compte « date impossible » parmi les blocages, alors que la
   décision 6 n'en retient que deux (forme du code, code déjà pris). Correction : écrire « format à confirmer (question 3) » dans la note et dans
   le titre de FicheAjoutErreur ; inscrire le blocage de date dans les décisions, lié à la question 3.

9. **Toutes les planches · à corriger.** « extincteurs lus le 13/12/2026 à 19 h 23, locaux lus dans HEL-ISE le 13/12/2026 à 19 h 23 » et
   « Fiche … lue le 13/12/2026 à 19 h 23 » : cette heure n'existe que dans gen_inc6.py (l.23). Les fiches montrées viennent de
   `chj_blocA_extincteurs.json`, « lus le 12/12/2026 à 13 h 10 », comme P5 l'affichait. Les noms des locaux 001 à 012 de A/N08 (« plateforme
   techni… », « NA », « hvac »…) ne sont notés dans aucun fichier de données (DONNEES_MAQUETTE ne donne que A/N00). Correction : afficher
   « lus le 12/12/2026 à 13 h 10 », ou marquer l'heure « exemple » dans p6_spec1 ; noter les 12 noms, avec date et source, dans DONNEES_MAQUETTE.md.

10. **EtageFiche, EtageLecture, EtageSucces · à corriger.** « Photo et photo Benor : à voir et à changer dans SharePoint » remplace le texte de P5,
    « présence non relevée ; lues à l'ouverture de la fiche ». « À voir » affirme qu'il y a des photos, alors que leur présence n'a pas été relevée
    (DONNEES_MAQUETTE l.21-22). Pour un non-désigné, la fiche change donc plus que le bandeau (décision 2), et la phrase l'invite à modifier dans
    SharePoint. Correction : pour un désigné, « présence non relevée ; à changer dans SharePoint » ; pour un non-désigné, le texte de P5 sans
    changement.

11. **Planches « désigné », FicheConflit · à corriger.** Le bandeau dit « Extincteurs modifiables par ce compte », mais MIHA ne vérifie pas le
    droit d'écrire : décision 11, la désignation n'est pas le droit SharePoint. La vignette « SharePoint a refusé l'écriture » s'affiche d'ailleurs
    sous ce même bandeau. Le texte ne dit pas non plus qu'on peut ajouter. Correction : « Compte désigné : modification et ajout » (longueur proche,
    à recompter pour 244 px en Size 9) ; modifier la décision 12 en conséquence.

12. **FicheAjout, FicheAjoutErreur · à corriger.** Il n'y a pas de bouton « Annuler », seulement « Relire l'ajout » (inactif). Saisie, Conflit et
    Déplacer en ont un. Correction : mettre « Annuler » à côté, avec retour à P6_EtageLocal.

13. **Planches Fiche · à corriger.** Le libellé du champ est « Étage (BU) », et FicheDeplacer dit « la BU n'est jamais saisie » : on choisit
    pourtant l'étage dans une liste qui porte le nom BU. « BU » est un nom de colonne SharePoint, inutile pour un responsable SIPP.
    Correction : libellé « Étage » ; dans FicheDeplacer, « Même étage : la fiche reste rangée à A/N08. Un autre étage la rangerait au nouvel étage. »

14. **FicheAjout, FicheAjoutErreur, FicheDeplacer · à corriger.** Le numéro de local s'écrit de quatre façons :
    - dans les champs : « 002 · sas », « 011 · couloir vestiaire » ;
    - dans la colonne de droite : « 2 · sas », « 9 · couloir → 11 · couloir vestiaire » ;
    - dans le sous-titre : « local 009 couloir » ;
    - sous « À relire » : « le code dit le local 09, le local choisi est 002 ».

    Correction : toujours trois chiffres, comme la liste de l'étage (002, 009, 011) ; pour le code, écrire « le code porte « 09 » ».

15. **FicheDeplacer · à corriger.** Pour un déplacement dans le même étage, « Reprendre le code proposé : CHJ/A/08/11/EXTIN04 » prend un nouveau
    numéro et laisse un trou à EXTIN01. Or, avec une numérotation par étage, EXTIN01 reste unique à A/N08, et RELEVE_CODES compte les trous comme
    des écarts. Correction : dans le même étage, proposer CHJ/A/08/11/EXTIN01 (seul le segment du local change) ; ajouter cette règle à la
    décision 7 ou à la question 2.

16. **Notes p6_spec3 · à corriger.** Les questions sont tellement abrégées qu'elles perdent leur sens :
    - question 1 : il manque « faut-il aussi réserver aux désignés le droit d'écrire dans la liste SharePoint ? », qui est le seul vrai verrou ;
    - question 2 : elle ne rappelle pas qu'Anand a répondu « suivant du local » à 19 h 55, alors que les données montrent un numéro par étage ;
    - question 3 : il manque « « Faite le » va-t-il dans « Date dernier contrôle » ? » ;
    - question 5 : « Retiré ou disparu ; appareil remplacé. » ne se comprend pas seule ;
    - question 9 : il manque « l'ID 560 est-il un vrai appareil disparu ? ».

    Correction : reprendre le texte complet de DECISIONS, une question par ligne, en indiquant si elle bloque le code (voir plus bas).

17. **Liens des planches · à corriger.** Le fil d'Ariane mène à P5_Accueil, P5_Coupe, P5_Pole et P5_Site, qui affichent encore « Lecture seule :
    MIHA consulte, n'écrit rien ». « Tournée à imprimer » mène à P5_Tournee, qui affiche « Extincteurs · lecture seule ». La décision 12 retire ces
    textes. Le menu de la décision 12 n'est montré nulle part. Correction : soit une note « bandeaux des autres écrans, menu et feuille : décision 12,
    non redessinés en P6 », soit des copies P6 avec les nouveaux bandeaux.

18. **FicheAjout · à corriger.** Le bloc « Avant d'ajouter, est-ce l'un d'eux ? » n'a pas été arbitré : il vient d'un risque relevé par la table A,
    absent des 14 décisions. La phrase « Un appareil retrouvé se corrige sur sa propre fiche ; il ne s'ajoute pas. » impose une pratique au SIPP
    (la CONSIGNE interdit de supposer un processus du SIPP) et touche à la question 5. Correction : en faire une décision 15 ; écrire plutôt « Si
    c'est l'un d'eux, sa fiche existe déjà : « Modifier la fiche ». »

19. **FicheAjout, FicheAjoutErreur · à corriger.** La décision 4 (« rien de sélectionné = « non renseigné » ») ne se voit pas. Quand rien n'est
    choisi dans Sous-catégorie, Expiré, État physique, Benor ou Cartouche, rien n'est affiché, alors que ces champs seront écrits vides.
    Correction : afficher « non renseigné » en gris à droite de l'étiquette tant que rien n'est choisi.

20. **FicheConflit · mineur.** Certains libellés ne suivent pas la série : « Relire de nouveau » (ailleurs « Relire · 3 changements »), « Réessayer »
    (ailleurs « Écrire 3 changements »), et deux « Annuler » dans la même colonne. La colonne « Avant (relu) » mêle des valeurs affirmées (Nok, Oui)
    et « ‹ valeur relue › » ; « Relu à l'instant » n'a pas d'heure. Correction : « Relire · 3 changements » ; dans la vignette, « Écrire de
    nouveau », sans second « Annuler » ; toutes les valeurs relues entre ‹ ›, ou la note « exemple : la date a été encodée par quelqu'un
    d'autre » ; « relue le ‹ date, heure › ».

21. **FicheRelire, notes · mineur.** L'état « Écriture… » (bouton inactif pendant l'écriture, décision 9) n'est montré nulle part. Correction :
    une vignette, ou une phrase dans p6_spec1.

22. **FicheAjoutErreur · mineur.** « Pris par la fiche CO2 du local 009 (X expiré). » : le X est une lettre dans une phrase, et non le symbole.
    Correction : « (Nok, expiré) », ou le symbole X dessiné.

23. **Planches Fiche · mineur.** Le type « À vérifier » est une vraie valeur de la colonne (COLONNES l.12), mais c'est aussi le mot du compte
    « à vérifier » (disparus et en défaut). Correction : garder la valeur et l'expliquer dans « Sources et définitions », ou en faire une question
    pour Anand.

24. **EtageFiche, EtageLecture, EtageLocal, EtageSucces · mineur.** Le bandeau est tronqué dans les captures (« … sens à … »). Correction :
    « Extincteurs et locaux lus le … · fiches créées le 10/06/2026 », et déplacer « degrés RF … » (aucun degré RF à A/N08).

25. **Planches Fiche, note p6_spec2 · mineur.** En modification, Type et Statut n'ont ni « Effacer » ni « · obligatoire » : la règle reste implicite.
    La note dit « Type et statut obligatoires (à confirmer) », alors que la question 4 ne porte que sur le statut (le type obligatoire vient de la
    seule table A). Correction : afficher « · obligatoire » aussi en modification ; faire porter la question 4 sur le type et le statut.

26. **Lisibilité · mineur.** Termes techniques inutiles pour un responsable SIPP : « HEL-ISE (« existe » = oui) » (EtageLocal), « équipement
    patrimonial » (FicheRelire), « 288 points sur 300 » et « chiffres refaits en mémoire » (p6_spec1 ; acceptables pour Anand). Correction :
    « Les locaux viennent de la liste des locaux (HEL-ISE) » ; « le lien vers l'équipement » ; garder les points dans DECISIONS seulement.

27. **Couverture · mineur.** Plusieurs cas ne sont montrés par aucune planche ou fonctionnent mal :
    - volet d'un local vu par un non-désigné (sans « Ajouter ») ;
    - volet d'un local qui a déjà des fiches, avec « Ajouter » ;
    - formulaire en thème clair (bord Encre2 de la décision 4) ;
    - dans FicheDeplacer, « Relire · 1 changement » est actif mais n'a pas de lien, et « Annuler » ramène à la fiche EXTIN02 au lieu d'EXTIN01 ;
    - dans FicheSaisie, « Annuler » ne dit pas que la saisie sera perdue ;
    - les valeurs d'exemple (12/12/2026, 21 h 05, local 002, Poudre, 31/02/2027) ne sont nommées « exemple » que dans le titre de FicheSaisie
      et dans p6_spec1.

    Correction : ajouter les vignettes manquantes et mettre « (exemple) » dans les titres de planche concernés.

## Les 11 questions à Anand : bloquent-elles le code ?
| N° | Clarté, utilité | Bloque le code ? |
|---|---|---|
| 1 | Utile ; trois questions en une, à séparer | **Oui** : formule nommée ou « MIHA - Paramètres » donnent deux codes différents, et les noms sont nécessaires aux essais |
| 2 | Utile ; rappeler qu'il a répondu « du local » à 19 h 55 | **Oui** : c'est la règle du code proposé |
| 3 | Utile ; deux questions, à séparer | **Oui** : contrôle des dates, blocage « date impossible », libellés |
| 4 | Claire | Non : le choix prudent (obligatoire) est déjà retenu ; changer d'avis ne touche qu'une condition |
| 5 | Utile ; deux questions, à séparer | Non pour le code ; à trancher avant la mise en service, sinon chaque retrait gonfle « à vérifier » |
| 6 | Claire | Non : le code est gardé par défaut, « Reprendre » se fait en un clic ; seul l'avertissement change |
| 7 | Claire mais trop courte dans la note | Non : MIHA avertit et ne corrige rien |
| 8 | Claire | Non pour le code ; à savoir avant les essais (pour pouvoir revenir en arrière) |
| 9 | Utile ; deux questions | Non pour le code, mais **elle bloque les essais** (décision 14) |
| 10 | Claire | Non, si l'on part sur CHJ seul par défaut (aucune fiche hors CHJ) ; à dire |
| 11 | Doublon : déjà tranchée par la décision 10 et affichée | Non ; à retirer ou à rouvrir (défaut 5) |

Questions manquantes : « fiche suivante » (décision 13, défaut 6) ; code des étages « b » (défaut 7) ; règle du code pour un déplacement dans
le même étage (défaut 15).

## Points vérifiés sans défaut
- Vocabulaire : dans les 10 planches et les notes p6, aucun « conforme », « à jour », « état actuel », « à traiter » ni « rien à vérifier ». Le
  vide s'écrit « — », « aucune fiche » ou « non renseigné(e) », jamais « 0 ». Le statut garde V, X et ? ; « À relire » n'est jamais « à vérifier ».
- Non-désigné (EtageLecture) : aucun bouton d'écriture ni bouton grisé ; seulement « Consulter dans SharePoint (hors MIHA) » et le bandeau
  « Lecture seule : modification réservée » (décisions 2 et 12). Le générateur ne met « Ajouter » que pour un désigné.
- Entrées (décision 2) : « Modifier la fiche » (150 px) est à gauche de « Consulter… » (256 px) ; « Ajouter un extincteur » est à droite du titre
  d'un local sans fiche ; il n'y a pas de bouton par ligne.
- Formulaire (décisions 3 et 4) : ordre en rangées de deux identique à la décision ; champs de X 72 à 872, colonne de droite à X 904 sur 446 px ;
  valeurs de choix identiques à COLONNES_EXTINCTEURS (5, 4, 3, 2, 3, 3, 3) ; « Effacer » seulement sur un champ facultatif renseigné.
- Ajout (décisions 5 et 6) : rien n'est présélectionné hors étage, local et code ; les champs obligatoires sont marqués ; CHJ/A/08/02/EXTIN04
  suit la règle (local sur 2 chiffres comme les codes de A/N08, numéro le plus haut + 1), avec la raison et les numéros pris affichés.
- Modification en deux temps (décision 9) : « Relire · 3 changements », puis saisie figée avec Champ / Avant / Après, puis « Écrire 3
  changements » ou « Revenir à la saisie ». La fiche est relue avant d'écrire, seuls les 3 champs changés sont écrits, et les photos comme
  l'équipement ne sont pas touchés.
- Conflit et refus : « Rien n'a été écrit », saisies gardées, colonne Avant relue. Les valeurs inconnues sont entre ‹ › (rien d'inventé). La
  désignation n'est pas présentée comme le droit SharePoint.
- Erreurs (décision 8) : triangle et texte Encre semi-gras, pas d'orange ; avertissements sans blocage pour « Ok avec cartouche illisible » et
  pour un code qui ne dit plus le local.
- Changement de local (décision 7) : le code n'est pas réécrit en silence ; « Reprendre le code proposé » est présent ; la vignette
  CHJ/Ch/-1/08/EXTIN02 avec la BU CHJ/CH/N03 est exacte (RELEVE l.9).
- Données de A/N08 : 3 fiches au local 9 (EXTIN01 CO2 Ok, EXTIN02 CO2 Nok expiré, EXTIN03 Mousse Disparu, fiche d'essai), 86 locaux, « dont 2 à
  vérifier » qui passe à « dont 1 » après l'écriture, résumé « ?1 X1 V1 » qui passe à « ?1 V2 », boutons de tournée 2 / 35 / 68, lignes « +1 » et
  « +2 » de la feuille : tout correspond aux sources.
- Libellés d'action : « Modifier la fiche », « Ajouter un extincteur », « Relire · n changements », « Écrire n changements », « Relire l'ajout »
  et « Annuler » (là où il existe) sont identiques d'une planche à l'autre, hors FicheConflit (défaut 20).
