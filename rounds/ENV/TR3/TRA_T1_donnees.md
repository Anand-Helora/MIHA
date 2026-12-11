# TR-A « Type de BU » — Tour 1, membre « données et SharePoint » (11/12/2026)

Base : CONSIGNE.md, DONNEES_TR3.md, ENV/DONNEES.md, TRAME_CADRAGE/DECISION, AVIS_CONSEILLER, P1_*, P2_*,
DONNEES_REELLES.md, T13/DONNEES.md, T19/CONSIGNE.md, T25 (constats SP/PA), DECISIONS.md, ENV/CODE/env_fiches.py et
env_tdb.py. Aucune écriture SharePoint ni Excel : tout ce qui suit est proposé, Anand décide.

## 1. Ce qui existe (observé)
- Une BU = un étage d'un bloc (Title SITE/BLOC/ETAGE), 402 lignes, 24 sites. Colonnes : Pôle, Site, Bloc, Etage et
  totaux MIHA_* du flux de nuit. **Aucune colonne de type, d'usage ou de service** (DONNEES_TR3.md).
- HEL-ISE (57 244 locaux au 08/12, 57 626 selon T25) : `Service` (field_9) et `Nom du Département` (field_10).
  - Nom du Département : **vide partout** (T19/CONSIGNE.md).
  - Service : « très hétérogène (casse, « 0 », « circulation ») » (T19) ; à CHN, variantes « Imagerie/radiologie » et
    « Imagerie/Radio », « Services technique » et « Services Techniques » (T13/DONNEES.md).
  - 490 paires (étage, service) ; CHJ 104 services distincts, CHN 38, CHL 45, KEN 34, CHT 1 (T13).
  - Seuls CHJ, CHN, CHL, KEN, CHT ont des locaux dans HEL-ISE (T13) : ailleurs, rien à déduire.
  - Filtre sur Service : colonne non indexée, refusé au-delà de 5 000 lignes (T13).
- « MIHA - Index de recherche » (6 051 lignes, T25/SP) porte déjà des lignes `Nature = "Service"` par étage (Title).
  Anand a décidé que le flux de nuit calculera m² et nombre de locaux par service (DECISIONS.md, K.5), noms à confirmer.
- Étage de démonstration CHJ/A/N00 : locaux d'unité de soins intensifs (lits, déchocage, sas USI) **et** circulations,
  ascenseur (DONNEES_REELLES.md). C'est un étage mixte typique ; il a un flux DASRI (ENV/DONNEES.md).
- MIHA : fiche BU, ligne « Usage » = « non renseigné » + note « colonne pas encore créée » (env_fiches.py, l. 151-158) ;
  tableau de bord : carte « non calculable — pas de type de BU » (env_tdb.py, l. 240). Scr_EnvTdb : 114 contrôles, alerte à 121.

## 2. Ce que la donnée doit permettre (et seulement cela)
Deux usages cités par le conseiller (AVIS_CONSEILLER.md) : la couverture attendue (matrice type de BU × flux) et
l'alerte « BU de soins sans B2 ». Pour cette alerte, la question utile n'est pas « quel est l'usage **dominant** » mais
« l'étage **contient-il** une zone de soins ». Un étage à 80 % de bureaux avec une salle de soins produit du B1/B2
(AGW 30/06/1994, art. 1, 5° et 6°, cité par P1_A). L'« usage dominant » proposé en P1_A perd cette information.

## 3. Les trois emplacements comparés
| Critère | A. Colonne Choix dans Helora - Business Units | B. Déduit des services HEL-ISE | C. Liste séparée côté Melina |
|---|---|---|---|
| Étage mixte | Choix multiple possible, sans part ni date par usage | Naturel (plusieurs services) | Une ligne par (BU, usage) |
| Fiabilité | Celle de la personne qui saisit | Faible : libellés hétérogènes, « 0 », table service → usage à écrire de toute façon | Celle du valideur, avec statut |
| Couverture | 402 BU | 5 sites seulement | 402 BU |
| Traçabilité | Historique de versions SharePoint, si activé (à vérifier) | Aucune (calcul) | Colonnes source, statut, date |
| Propriétaire | Liste commune à tous les modules MIHA | Personne (dérivé) | Environnement (Melina) |
| Effet sur le reste | Touche une liste lue partout ; le flux de nuit y écrit les MIHA_* | Charge HEL-ISE / index | Aucun sur les autres modules |
| Lecture MIHA | Déjà collectée (colBU) : 0 requête de plus | Index par étage ou flux | 1 petite liste (≤ quelques centaines de lignes) |

Avis : B ne peut pas être la source. Il peut servir d'**aide à la saisie** (pré-proposition), jamais de vérité, car il
faudrait d'abord une table de correspondance service → usage pour 104 libellés au seul CHJ, et il ne couvre que 5 sites.
A est le plus simple pour MIHA mais mélange une donnée environnementale validée par un métier dans la liste de structure
commune, et ne trace ni la source ni la validation. C sépare les responsabilités et gère l'étage mixte proprement.

## 4. Propositions
1. **Liste de correspondance séparée** (nom indicatif « Melina-UsageBU », à valider), une ligne par (BU, usage) :
   BU (recherche vers Helora - Business Units, ou texte = Title si Anand préfère éviter une recherche) ; Usage (Choix) ;
   Statut (Choix : Proposé, Validé, Refusé) ; Source (Choix : Services HEL-ISE, Visite, Plan, Déclaration du service) ;
   Date de validation ; Commentaire. Le créateur et le modificateur restent ceux de SharePoint, **jamais affichés dans MIHA**.
2. **Valeurs d'Usage** : partir de la liste de P1_A (soins, médico-technique, administratif, technique) **sans « mixte »**
   puisque l'étage mixte = plusieurs lignes. Ajouts éventuels (cuisine, laboratoire, hébergement seniors, circulation
   seule…) : à décider par le conseiller, non tranché ici. La liste doit coller aux colonnes de la matrice du conseiller.
3. **Étage mixte** : plusieurs lignes ; MIHA lit « contient soins » = au moins une ligne Validé d'usage soins. Pas de
   pourcentage de surface tant qu'il n'existe pas de source fiable (la surface par service n'est pas encore calculée).
4. **Granularité** : l'étage suffit pour l'alerte « soins sans B2 ». Si le conseiller veut classer chaque point de dépôt
   (cas de défaut de P1_A : PMC en A ou B1 selon le local), la bonne granularité devient le local, ce qui est une autre
   donnée (sur HEL-ISE ou sur le point de dépôt) : à ne pas mélanger avec le type de BU.
5. **Remplissage** : le conseiller (ou la personne qu'Anand désigne) valide ; le pilote = les 8 étages du CHJ qui ont
   déjà des flux, puis les 119 étages du CHJ. Saisie dans Melina ou en grille SharePoint, **pas dans MIHA**.
6. **Pré-proposition (option)** : un flux (côté Anand, pas MIHA) lit les services de l'étage dans l'index de recherche et
   crée des lignes « Proposé, source Services HEL-ISE » à partir d'une table service → usage que le conseiller écrit une
   fois. Utile seulement pour les 5 sites qui ont des locaux. À décider ; sans cette table, ne rien pré-remplir.
7. **Repli si Anand préfère A** : colonne Choix **multiple** « Usages présents » dans Helora - Business Units, plus une
   colonne date « Usages validés le ». Vérifier que le flux de nuit n'écrase pas les colonnes qu'il ne gère pas.

## 5. Qualité et traçabilité (contrôles lus par MIHA, sans écriture)
- Q-U1 : BU d'un site déployé sans aucune ligne Validé → « usage non renseigné » (gris, jamais « aucun soin »).
- Q-U2 : ligne dont la BU n'existe pas (appariement BU → Title) → volet « Qualité des données ».
- Q-U3 : doublon (même BU, même usage) → qualité.
- Q-U4 : lignes encore « Proposé » → comptées à part, jamais utilisées pour une alerte.
- Q-U5 : validation ancienne (seuil interne, par exemple 12 mois, **marqué seuil interne**, à décider).
- Fraîcheur : max(Modified) de la liste affichée avec les autres dates Melina.

## 6. Impact pour MIHA
- **Lecture** : `ClearCollect` une fois à l'entrée Environnement, comme les autres Melina-* (P1_C). Garde-fou
  « liste tronquée » si la collection atteint la limite de lignes. Filtre local sur Statut = Validé ; égalité sur une
  colonne Choix et recherche sur BU : délégation **à vérifier au codage**, sans objet si la liste est collectée entière.
- **Colonnes affichées** : fiche BU, la ligne « Usage » existante reçoit la liste des usages validés (même contrôle,
  formule changée) et la note change de texte. Coupe : état « étage avec soins, sans flux B2 identifié » ajouté au calque
  SVG (1 contrôle Image, pas de contrôle en plus).
- **Tableau de bord** : la carte « non calculable » existante devient « X étages qualifiés sur Y » puis, quand la matrice
  est validée, la couverture attendue, **dans les mêmes contrôles** : aucune hausse au-delà de 114 sur Scr_EnvTdb.
- **Alerte « soins sans B2 »** : seulement si (a) l'étage a un usage soins Validé, (b) la table des classes est validée
  (TRAME_DECISION, décision 3), (c) le site est déployé. Sinon gris « non calculable », avec la raison.
- **Limites** : un usage déclaré ne prouve pas la production réelle de B2 ; données Melina encore de test (CHJ seul) ;
  aucune date ni personne de validation affichée nominativement (règle d'Anand) ; MIHA ne corrige rien, bouton « Ouvrir
  dans Melina » seulement.

## 7. Questions pour Anand
1. Emplacement : liste séparée côté Melina (proposition 1) ou colonne dans Helora - Business Units (proposition 7) ?
2. Qui remplit et valide : le conseiller en environnement, les responsables de site, toi ?
3. Liste des valeurs d'usage : celle du conseiller (matrice type de BU × flux) ? Laquelle exactement ?
4. Étage mixte : « usages présents » (plusieurs) te convient-il à la place d'« usage dominant » ?
5. Faut-il un jour descendre au local ou au point de dépôt (classe A ou B1 selon le lieu) ? Si oui, c'est un autre chantier.
6. Pré-proposition depuis les services HEL-ISE (proposition 6) : utile, ou trop fragile vu l'hétérogénéité des libellés ?
7. L'historique des versions est-il activé sur Helora - Business Units et sur les listes Melina-* ?
8. Melina (application) aura-t-elle un écran pour cette liste, ou la saisie se fait-elle en grille SharePoint ?
9. Le flux de nuit qui écrit les MIHA_* dans Helora - Business Units laisse-t-il intactes les autres colonnes ?

## Sources citées
DONNEES_TR3.md ; ENV/DONNEES.md ; AVIS_CONSEILLER.md ; P1_A_metier.md (AGW 30/06/1994 art. 1, via Wallex, version au
08/04/2020) ; P1_C_powerapps_ux.md ; TRAME_DECISION.md ; DONNEES_REELLES.md ; T13/DONNEES.md ; T19/CONSIGNE.md ;
T25/SP/CONSTATS.md ; DECISIONS.md (K.5) ; ENV/CODE/env_fiches.py ; ENV/CODE/env_tdb.py.
