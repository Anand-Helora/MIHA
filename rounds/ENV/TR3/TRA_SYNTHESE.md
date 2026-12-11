# TR-A « Type de BU » — Tour 2, synthèse et confrontation (11/12/2026)

Base : CONSIGNE.md, DONNEES_TR3.md, TRA_T1_metier.md (M), TRA_T1_donnees.md (D), TRA_T1_ecrans.md (E). Rien n'est écrit
dans SharePoint ni dans Excel : tout ce qui suit est proposé, Anand décide. R = règle citée, BP = bonne pratique, AV = à valider.

## 0. Vérifications faites dans le dépôt avant reprise
- Confirmé : 402 BU, 24 sites, une BU = un étage (ENV/DONNEES.md) ; aucune colonne de type ou d'usage (DONNEES_TR3.md).
- Confirmé : contrôles de premier niveau recomptés dans `ENV/CODE/sortie/*.yaml` : Tdb 114, FicheBU 98, FicheFlux 90,
  Props 84, Points 78, Coupe 76, Qualite 73.
- Confirmé : ligne « Usage » = `evb_lblV5` avec `"non renseigné"` et note `evb_lblUsageNote` (env_fiches.py, l. 151-158) ;
  ligne « NC » « non calculable » du tableau de bord (env_tdb.py, l. 240) ; `BU0` lit `colEnvBUSrc` (env_tdb.py, l. 68).
- Confirmé : HEL-ISE `Service` = field_9, BU = field_11 non indexé, index = Titre, Bloc, Item_ID, Créé, Modifié
  (DONNEES_REELLES.md) ; 490 paires étage × service, CHJ 104 services, seuls 5 sites ont des locaux (T13/DONNEES.md) ;
  « Nom du Département » vide partout (T19/CONSIGNE.md) ; CHJ/A/N00 = 201 locaux, USI, déchocage, circulations.
- Confirmé : coupe, 4 filtres de 150, 116, 180, 130 px à partir de x = 72 (fin à 660), liste des sites à x = 772
  (env_coupe.py) ; qualité, 6 règles, galerie 6 × 78 px sans barre de défilement (env_qualite.py).
- Confirmé : DECISIONS.md, K, point 5 : le flux de nuit ajoutera m² et nombre de locaux par service.
- **Corrigé (M, P4)** : le regroupement `Lower(Trim(Service))` n'est pas « déjà utilisé par MIHA en T19 » : proposé par C
  (T19/C/PROPOSITION.md, D5) puis abandonné (T19/C/CONFRONTATION.md, l. 72 : services gardés tels qu'encodés).
- Nuancé : T13/DONNEES.md donne 38 services à CHN (l. 22) puis 39 (l. 23) ; HEL-ISE compte 57 244 locaux (T13, 08/12)
  ou 57 626 (T25) selon la date. Sans effet sur la recommandation.
- Nuancé (E, Q5) : P2_B, critique 4, écartait une table de **classes** codée en dur ; E l'étend, à juste titre, à la matrice.

## 1. Accords (les trois membres)
1. Il faut une donnée de type, mais **pas une valeur unique « usage dominant »** (proposée en P1_A) : un étage est souvent
   mixte (CHJ/A/N00 : USI et circulations). On retient des **« usages présents »** (plusieurs par BU) ; « mixte » n'est pas
   une valeur.
2. La question utile pour l'alerte est « l'étage **contient-il** une zone de soins », pas « quelle est sa part ».
3. Granularité : l'**étage** suffit pour l'alerte « BU de soins sans B2 ». Le local ou le point de dépôt (PMC en A ou B1
   selon le lieu, P1_A) est un **autre chantier**.
4. MIHA reste en lecture seule : aucun formulaire, aucun `Patch` ; la saisie se fait hors MIHA, par le responsable désigné.
5. Tableau de bord : **0 contrôle ajouté**, Scr_EnvTdb reste à 114 ; la ligne « NC » existante change seulement de formules.
6. Affichage honnête : pas de vert, pas de « conforme », pas de pourcentage de groupe ; dénominateur toujours écrit ; BU
   sans type = gris « non renseigné », exclue des calculs, jamais comptée « sans soins » ; alertes au statut « à examiner ».
7. Seule attente affichée au départ : « BU de soins → au moins un flux B2 », marquée **BP, à valider** (l'AGW du 30/06/1994,
   art. 1, classe par origine ; aucun texte cité n'impose un flux B2 par étage). Le reste de la matrice attend sa validation.
8. Pilote : les 8 étages du CHJ qui ont des flux, puis les 119 étages du CHJ.
9. Ne jamais lire HEL-ISE (57 000 lignes) depuis le tableau de bord.

## 2. Désaccords
**D1. Où vit la donnée : services HEL-ISE (M), liste séparée côté Melina (D), colonne dans Business Units (E, repli de D).**
- HEL-ISE comme **source** : écarté. Raisons vérifiées : 5 sites sur 24 seulement, libellés hétérogènes (casse, « 0 »,
  variantes à CHN), Département vide, filtre sur Service ou BU non indexé, et une table service → usage serait à écrire de
  toute façon. HEL-ISE (ou mieux l'index de recherche, `Nature = "Service"`, colonne indexée) reste une **aide à la
  pré-proposition**, jamais la vérité. M rejoint D sur ce point en pratique (sa table de correspondance est validée à la main).
- Liste séparée vs colonne : **laissé à Anand** (création d'une liste SharePoint). Recommandation : **liste séparée**
  (nom indicatif « Melina-UsageBU », une ligne par BU et usage, avec Statut, Source, date de validation). Raisons : elle
  porte la validation (seules les lignes « Validé » déclenchent une alerte), couvre les 402 BU (le « repli par pôle » de M,
  P5, devient inutile), laisse intacte la liste de structure commune où le flux de nuit écrit les MIHA_*, et coûte à MIHA
  une seule lecture de plus, sans contrôle. Repli acceptable : colonne Choix **multiple** « Usages présents » + date
  « Usages validés le » dans Helora - Business Units (plus simple, sans statut ni source).
**D2. Liste des valeurs : 12 codes (M) contre 4 à 6 (P1_A, D, E).** Laissé au responsable environnement via Anand.
  Proposition de synthèse (AV) : SOI soins (hospitalisation, soins critiques, consultation fusionnés : la distinction CRI
  n'ajoute aucune attente utilisable aujourd'hui), MTE médico-technique, LAB laboratoire, PHA pharmacie, HEB hébergement
  seniors, CUI cuisine, ADM administratif/accueil, TEC technique/logistique. Écartés : CIR (aucune attente) et NSP (déjà
  traité : étages NA et TOUS sont « hors coupe »).
**D3. Alerte A1 sur la BU ou sur le point de dépôt (M, Q5).** Tranché : **BU**. Melina-Flow rattache chaque affectation à
  sa BU d'origine, le point pouvant être sur un autre étage (ENV/DONNEES.md : Piles de CHJ/A/N01 vers le point /063) ; un
  étage qui utilise le point B2 voisin a donc bien son affectation B2 et n'est pas signalé à tort.
**D4. Filtre « Soins sans B2 » sur la coupe (E : +1 contrôle ; M : « si la place le permet »).** Tranché : **oui**, avec
  libellés raccourcis (vérifié : un 5e bouton de 150 px dépasserait x = 772 ; les largeurs de E finissent vers 678).
**D5. Indice « Services des locaux » sur la fiche BU (E, P8, +1 contrôle).** Tranché : **pas maintenant**. Risque de seuil
  sur HEL-ISE (field_11 non indexé) ; si on le veut plus tard, lire l'index de recherche (`Nature = "Service"`, indexé).
**D6. Attentes autres que soins → B2 (M : A3 labo sans chimiques, pharmacie sans médicaments ; matrice P2).** Tranché :
  **hors MIHA tant que la matrice n'est pas validée et stockée** (pas de table codée en dur). A2 « B2 sur BU sans soins »
  est retenue (M et E d'accord) : c'est un indice d'erreur de saisie, pas une attente.
**D7. Contrôles qualité de D (doublon, BU introuvable, lignes « Proposé », validation de plus de 12 mois).** Retenus les
  deux premiers, regroupés en une règle ; « Proposé » compté sur la tuile, pas en règle ; seuil de 12 mois reporté
  (seuil interne, à décider).

## 3. Recommandation unique
Créer, hors MIHA, une petite liste « usages présents par BU » (plusieurs usages par étage, statut Proposé / Validé), validée
par le responsable environnement, pilote sur les 8 étages du CHJ avec flux. MIHA la lit une fois, calcule « contient soins »,
et affiche dans ses contrôles existants : la ligne « NC » du tableau de bord devient « BU de soins avec un flux B2 : x sur y
(BP, à valider) », la fiche BU montre les usages, la coupe gagne un filtre, la qualité gagne trois règles. Tant que rien
n'est validé, tout reste gris « non calculable ». Coût : +1 contrôle sur la coupe, 0 ailleurs.

## 4. Liste finale des changements
### 4.1 MIHA (code, après décision d'Anand et création de la donnée ; rien avant : une colonne inconnue casse la formule)
| # | Écran | Contrôle | Changement | Contrôles |
|---|---|---|---|---|
| 1 | chargement Env (env_tdb.py) | aucun | `ClearCollect(colEnvUsage, …)` dans le bloc Melina-*, garde-fou `gEnv.Tronque` étendu ; `BU0` reçoit `Usages` = `Concat` des lignes Validé de la BU (ou la colonne, si repli) | 0 |
| 2 | Scr_EnvTdb | 5 contrôles `env_*SNC*` | puce `If(NbTypees = 0, "non calculable", SoinsB2 & " sur " & NbSoins)`, gris puis « verif », jamais vert ; détail « n à examiner · n BU sans usage validé, exclues · n proposés · poids, coûts, permis : non calculables » ; clic vers la coupe filtrée | 114 → 114 |
| 3 | Scr_EnvTdb | `env_lblTBUD` | détail « dont n sans usage validé » | 114 → 114 |
| 4 | Scr_EnvCoupe | nouveau bouton de filtre | « Soins sans B2 (n) » ; libellés des 4 autres raccourcis ; `gEnvC` reçoit `SoinsSansB2`, `SansType` | 76 → 77 |
| 5 | Scr_EnvCoupe | `evc_lblCase`, `evc_lblBuRes` | usages dans `Tooltip`, `AccessibleLabel` et texte du volet ; pas de couleur par type | 0 |
| 6 | Scr_EnvFicheBU | `evb_lblV5`, `evb_lblUsageNote` | usages validés ou « non renseigné » gris ; note conditionnelle (non renseigné / à examiner soins sans B2 / à examiner B2 hors soins) | 98 → 98 |
| 7 | Scr_EnvQualite | table `REGLES` | + `sanstype` (BU avec flux, sans usage validé), `soinssansb2`, `b2horssoins`, `usageinvalide` (BU introuvable ou doublon, liste séparée seulement) ; galerie `ShowScrollbar = true` ou modèle à 52 px, lisibilité à vérifier en 1366×768 | 73 → 73 |
| 8 | Scr_EnvFicheFlux, Points, Props | aucun | rien | 90, 78, 84 inchangés |
Garde-fous : en-tête d'env_tdb.py « 114, ne plus rien ajouter » ; recompter les contrôles et relancer le vérificateur
(départ 0/0/0/9/0, aucune hausse) ; alertes seulement si site déployé, usage Validé, et bandeau « données de test » maintenu.

### 4.2 Hors MIHA, par leurs responsables (propositions, aucune écriture faite)
- Propriétaire de Melina (Anand) : créer la liste « usages présents par BU » (BU, Usage Choix, Statut, Source, date de
  validation, commentaire) ; ou, en repli, le responsable des Business Units ajoute la colonne Choix multiple + date.
- Responsable environnement : valider la liste des valeurs (D2), puis les usages des 8 étages pilotes du CHJ.
- Option : Claude prépare une pré-proposition depuis l'index de recherche (services par étage), **en fichier de travail**,
  à valider ligne à ligne ; rien n'est importé sans validation.
- Vérifier : historique des versions activé ; flux de nuit qui n'écrase pas les colonnes qu'il ne gère pas (si repli).

## 5. Questions pour Anand (réponse recommandée entre crochets)
1. Emplacement : liste séparée côté Melina ou colonne dans Helora - Business Units ?
   [Liste séparée, une ligne par BU et usage, avec statut ; colonne Choix multiple seulement si tu veux le plus simple.]
2. « Usages présents » (plusieurs par étage, sans valeur « mixte ») plutôt qu'« usage dominant » ? [Oui.]
3. Liste des valeurs ? [Les 8 de D2 (SOI, MTE, LAB, PHA, HEB, CUI, ADM, TEC), à faire valider par le responsable
   environnement ; HEB en A ou B1 reste AV.]
4. Qui valide, et sur quel périmètre d'abord ? [Le responsable environnement valide ; pilote = 8 étages du CHJ avec flux,
   puis 119 ; saisie en grille SharePoint tant que Melina n'a pas d'écran pour cela.]
5. La règle « une BU de soins devrait avoir au moins un flux B2 » est-elle retenue comme bonne pratique, et la tuile
   s'affiche-t-elle dès le premier étage validé ? [Oui, marquée BP « à examiner », dénominateur écrit, dès le premier
   étage ; plus l'alerte « B2 sur BU sans soins ».]
6. Pré-proposition à partir des services (index de recherche) ? [Oui, hors MIHA, en fichier de travail à valider ; pas
   d'indice HEL-ISE sur la fiche BU pour l'instant.]
7. Les autres attentes (matrice type × flux, dont le B1, absent de Melina-Type) ? [Hors MIHA tant qu'elles ne sont pas
   validées et stockées dans une liste ; la question du type B1 est tranchée en TR-B.]
8. Vérifications SharePoint : historique des versions sur les listes concernées, et flux de nuit sans effet sur les autres
   colonnes de Business Units ? [À vérifier par toi avant création ; sans objet pour le flux si liste séparée.]

## Limites
AGW du 30/06/1994 cité d'après P1_A et M (Wallex, version au 08/04/2020, lu par résumé : libellés à relire). Les comptes
de contrôles sont ceux des YAML générés du 11/12 ; le placement du 5e filtre et la galerie qualité restent à vérifier au
codage. Données Melina de test, CHJ seul.

## Résumé
1. Accord : un type est utile, mais en « usages présents » par étage (plusieurs), pas en « usage dominant » ni « mixte ».
2. HEL-ISE ne peut pas être la source (5 sites, libellés hétérogènes) : seulement une aide à la pré-proposition.
3. Recommandé : liste séparée validée côté Melina (statut, source) ; repli : colonne Choix multiple dans Business Units.
4. MIHA : ligne « NC » réutilisée (Tdb reste à 114), fiche BU 98, qualité 73 (3 ou 4 règles), coupe 76 → 77.
5. Seules alertes : « BU de soins sans flux B2 » (BP, à valider) et « B2 sur BU sans soins », au statut « à examiner ».
6. Huit questions pour Anand, chacune avec réponse recommandée ; une correction factuelle (T19, `Lower(Trim(Service))`).
