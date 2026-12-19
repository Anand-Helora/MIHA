# Table ronde 2 — Architecture et performance (MIHA, 19/12/2026)

Rôles : architecte Power Platform (AR), expert SharePoint et délégation (SP), sécurité et gouvernance des données (SG).
Sources lues : TESTS/CARTE.md, TESTS/SYNTHESE.md, TESTS2/RAPPORT.md, DECISIONS.md, ALLEG/MESURES.md, grep dans T25/app_genere.

## Débat (bref)
- AR : les écrans sont passés sous le seuil de complexité (MESURES : 0 avertissement), mais l'attente reste : étage 10,5 à 25,6 s, fiche environ 10 s, Changer l'utilisation 40 à 50 s (TESTS2). Le goulot n'est plus le rendu, c'est la lecture.
- SP : l'étage lit `Filter('HEL-ISE', StartsWith(Title, gCleEtage))` (Scr_Etage, 3 fois) : délégable, mais tout l'étage arrive, et Scr_Etage relit aussi le journal des locaux et les détails Heloise (6 Filter chacun). Scr_EnvEtage fait 7 Filter sur chacune de 6 listes Melina/BU. Le journal est relu par `Lot`, colonne non indexée (R02) : au-delà de 5 000 lignes la relecture échoue.
- SG : le journal et les seuils sont modifiables par tout éditeur du site (R09) alors que la décision J.1 dit « Anand seul ». Aucun SaveData dans l'appli (grep : 0) : si le journal échoue, la trace est perdue à la fermeture (R03).
- AR : la complexité a été réglée par composants (Cmp_Rail, Cmp_Res, galeries) ; 39 écrans, rail et recherche encore dupliqués sur 34 écrans (correctif de la recherche appliqué « sur les 34 écrans »). La maintenance coûte autant que la performance.
- SP, contre AR : pas de Dataverse ; on reste canevas + SharePoint, aucune licence premium nécessaire pour ce qui suit.
- SG, contre SP : toute création d'index ou de colonne touche les listes : interdit sans demande (DECISIONS A.6/B.6, J.8). Ces points sont posés comme questions, pas comme faits.

## Propositions classées

### 1. Lecture en deux temps : le local d'abord, l'étage ensuite
- Problème : un saut par code lit tout l'étage et jusqu'à six listes (R23) ; étage 10,5 à 25,6 s, fiche environ 10 s (TESTS2).
- Solution : `LookUp('HEL-ISE', Title = code)` pour ouvrir la fiche immédiatement ; étage lu ensuite en tâche de fond (`Concurrent` + colonnes limitées via `ShowColumns`), journal et Heloise chargés seulement à l'ouverture de l'onglet qui les montre (chargement paresseux).
- Écrans : Scr_Local, Scr_Etage, Scr_Coupe, recherche en en-tête.
- Effort : M. Gain : fiche visible en quelques secondes au lieu de 10 à 20 s (à mesurer) ; moins d'appels par visite.

### 2. Cache de session par étage et relecture ciblée après écriture
- Problème : Changer l'utilisation relit l'étage complet avant et après écriture : 40 à 50 s (TESTS2, non réparé) ; conflit d'écriture en boucle (R07) ; Projets jamais relus seuls (R18).
- Solution : collection `colEtage` clé par `gCleEtage` avec horodatage ; après Patch, remplacer seulement les lignes écrites par la valeur renvoyée par Patch (pas de relecture complète) ; en conflit, `LookUp` du seul élément et mise à jour du cache. Même règle d'âge (10 min) pour Projets.
- Écrans : Scr_Utilisation, Scr_Relire, Scr_Influences, Scr_Local, Scr_Projets, Scr_ProjMaj.
- Effort : M. Gain : écriture ramenée vers le temps des autres parcours (15 à 25 s mesurés) ; fin des conflits en boucle.

### 3. Journal fiable : écrire la trace d'abord, la garder si le réseau tombe
- Problème : HEL-ISE et Liste des projets écrits avant le journal ; aucun SaveData (R03) ; relecture par `Lot` non indexé (R02).
- Solution : ligne de journal « en cours » créée avant le Patch métier puis confirmée ; lignes en attente gardées par `SaveData` et renvoyées au démarrage (Scr_Garde) ; relire par `Title` (indexé) en y encodant le lot, au lieu de `Lot`. Fonction nommée partagée (UDF à comportement ou composant) au lieu de 6 copies.
- Écrans : tous ceux qui écrivent (Fiche du local, Relire, Influences, Utilisation, ProjMaj, ProjParam).
- Effort : M. Gain : plus de modification sans trace ; aucun mur des 5 000 lignes.

### 4. Droits réels sur le journal et les seuils
- Problème : tout éditeur du masterplan peut modifier les seuils A et B et effacer le journal (R09) ; contraire à J.1.
- Solution : listes « MIHA - Journal… » et paramètres avec autorisations propres : journal en ajout seul pour les utilisateurs (Ajouter, pas Modifier/Supprimer), seuils en écriture pour le seul propriétaire ; l'appli masque les boutons selon un groupe lu au démarrage (Office 365 Groupes, connecteur standard). La sécurité est dans SharePoint, l'appli ne fait qu'afficher.
- Écrans : Scr_ProjParam, Scr_Garde (lecture du rôle), tous les écrans qui écrivent le journal.
- Effort : S (côté appli) + action du propriétaire du site. Gain : J.1 enfin appliquée ; journal opposable.
- Conflit : changement d'autorisations sur des listes : demande explicite requise (DECISIONS J.8).

### 5. En-tête et recherche en un seul composant
- Problème : la même case de recherche existe sur 34 écrans (correctif répété 34 fois, TESTS2) ; 28 cases et une liste commune causaient R24 ; écran le plus lourd 842 avant allègement (MESURES).
- Solution : `Cmp_EnTete` (AccessAppScope: true, déjà prouvé par Cmp_Rail) portant recherche, fil d'Ariane, bandeau gMsg, bouton retour ; état dans des variables globales. Une correction = un endroit.
- Écrans : les 34 écrans avec en-tête.
- Effort : M. Gain : maintenance divisée, comportement identique partout, -10 à -20 points de complexité par écran (estimation d'après le barème de MESURES).

### 6. Environnement : lire une fois par site, filtrer en mémoire
- Problème : Scr_EnvEtage fait 7 Filter sur chacune de 6 listes (Melina-Flow, -Routing, -Routing-Step, -Type, -Propositions, Business Units) ; tableau de bord environnement 5 à 15 s (TESTS2) ; compteurs d'une visite précédente affichés (R13).
- Solution : chargement des référentiels Melina (petits, stables) une seule fois en `Concurrent` à l'entrée du module, puis filtres locaux ; variable « prêt » qui conditionne l'affichage.
- Écrans : Scr_EnvTdb, Scr_EnvEtage, Scr_EnvCoupe, Scr_EnvFicheBU, Scr_EnvFicheFlux, Scr_EnvQualite.
- Effort : S. Gain : navigation instantanée dans le module après la première lecture ; fin des chiffres fantômes.

### 7. Totaux et index préparés par le flux de nuit, pas par l'appli
- Problème : index de recherche tenu par MIHA seul (R26) ; trois règles de comptage (R11) ; tableau de bord des locaux 3 à 8 s.
- Solution : le flux de nuit existant (Anand l'étend déjà pour les services, DECISIONS J.5) produit aussi l'index de recherche et les totaux selon une seule règle « Existe = Oui » ; l'appli affiche la date du calcul.
- Écrans : Scr_LocauxTB, Scr_Pole, Scr_EnvTdb, recherche.
- Effort : M (flux). Gain : une seule vérité chiffrée, recherche complète.
- Conflit : DECISIONS ligne 91 « aucun flux » dans ce chantier et J.8 (pas de modification de liste) : à soumettre à Anand ; le flux de nuit est hors MIHA.

### 8. Garde-fous de délégation et de saisie centralisés
- Problème : bornes de saisie ajoutées écran par écran (TESTS2 : lits 2,5, -1e308, nom vide, date 01/01/1900 encore acceptée) ; risques de délégation silencieuse sur les listes > 5 000 (HEL-ISE, TETRIS 6 037 éléments).
- Solution : UDF de validation dans App.Formulas (`NbValide`, `DateVraisemblable`, `TexteNonVide`) ; règle d'équipe : toute lecture d'une liste > 2 000 éléments par colonne indexée uniquement (Title, ID) ; vérificateur Studio avec avertissements de délégation traités comme erreurs avant publication.
- Écrans : Scr_Local, Scr_Utilisation, Scr_ProjMaj, Scr_ProjParam, Scr_Relire.
- Effort : S. Gain : mêmes règles partout ; plus de résultat tronqué sans avertissement.

## Architecture cible (pour diagramme)
- Couche présentation : Scr_Garde (démarrage, rôle, renvoi des journaux en attente) -> Scr_Menu -> écrans métier Locaux, Projets, Environnement.
- Composants partagés : Cmp_EnTete (recherche, fil d'Ariane, bandeau), Cmp_Rail, Cmp_Res / Cmp_ProjRes, galeries en composants (Cmp_LtbGalVer, Cmp_PrjGal…).
- Socle logique App.Formulas : palette et icônes, NavVide/gNav, UDF de format (NbFr, EtageHumain), UDF de validation, fonction d'écriture journalisée.
- Couche données en mémoire : colEtage (cache par étage, horodaté), colRef Melina (une fois par session), colJournalAttente (SaveData/LoadData).
- Sources SharePoint (masterplan) : HEL-ISE, Liste des projets, MIHA - Journal des locaux, journal des projets, paramètres, Heloise (demandes et détails), Melina-*, Helora - Business Units, Liste des sites, TETRIS (lecture seule).
- Flux de lecture : recherche -> LookUp par Title -> fiche ; puis étage en fond (Filter StartsWith Title) ; onglets journal et Heloise à la demande ; Environnement : référentiels une fois puis filtres locaux ; totaux lus dans les colonnes du flux de nuit.
- Flux d'écriture : validation UDF -> ligne journal « en cours » -> Patch métier (IfError) -> confirmation journal -> mise à jour du cache par la valeur renvoyée ; en échec réseau : SaveData et reprise au démarrage.
- Sécurité : autorisations SharePoint par liste (journal en ajout seul, seuils propriétaire seul) ; l'appli lit le rôle via Office 365 Groupes pour afficher ou masquer.
- Hors appli : flux de nuit (totaux, index de recherche, totaux par service), propriété d'Anand.

## Conflits avec DECISIONS.md
- Propositions 3 (si indexation de Lot), 4 et 7 : touchent des listes ou leurs droits, contraire à « aucune modification de liste SharePoint sans demande » (A.6, J.8). Variantes sans modification proposées (relecture par Title).
- Proposition 7 : DECISIONS (ligne 91) exclut tout flux de ce chantier ; à arbitrer, le flux de nuit étant hors MIHA.
- Proposition 5 : compatible B.3/B.4 (en-tête commun, plus de référence à un contrôle d'un autre écran).
