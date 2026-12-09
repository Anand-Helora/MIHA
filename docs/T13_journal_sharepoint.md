# Changements SharePoint du 9 décembre 2026 (T13, site masterplan)

## Liste « MIHA - Index de recherche » (nouvelle)
- 6 h 20 : création (ID 026d1ab1-4f9d-47e5-823b-9ac8bb9f939e). Colonnes : Title (étage SITE/BLOC/ETAGE, indexé), Site (indexé), Bloc, Etage, Nature (nom interne TypeIdx, indexé : « Service » ou « Nom »), Valeur, N, M2 (nom interne _x004d_2), Lot.
- Incident : un premier envoi d'éléments mal formé (colonne M2 mal nommée) a été refusé 3 600 fois ; SharePoint a limité temporairement les requêtes du compte (page « Throttle »). Aucun élément écrit.
- 6 h 40 à 7 h 05 : remplissage par paquets de 100 ($batch), 6 051 éléments (489 services et 5 562 noms de locaux par étage), calculés depuis HEL-ISE (53 943 locaux des 402 BU). Zéro échec.
- Retour arrière : supprimer la liste. Rien d'autre n'y renvoie hors MIHA.

## Liste des projets
- Versions déjà activées (aucun changement).
- 7 h 10 : six colonnes ajoutées : Budget TVAC, Estimation revue TVAC, Engagé réel TVAC, Facturé TVAC (devise), Suivi budgétaire au (date), Source du suivi (texte : classeur, feuille, ligne).
- Source lue (lecture seule, aucune modification des classeurs) : Interne/Projets/Suivi budgétaire global/CB_P1 7 sites_TR 2026 3.xlsx, feuilles Bassin Est et Bassin ouest, mises à jour le 8/12/2026.
- Règles : statut I Idée, F Faisabilité, B Programmation, P Projet, E Exécution, C Clôturé, A Annulé ; dates reprises seulement si jour/mois/an ; gestionnaire dans « Projet Par » ; Budget TVAC = montant budget avec révisions, sinon estimation ; appariement par n° de chantier (NumFM), sinon par description sur le même site.
- 36 projets mis à jour (34 après corrections, plus le 19) ; 132 créés (000137 à 000268), 1 doublon supprimé (000263, « Parking Labo Nimy », reporté sur le 77), 3 créés en correction (000269 à 000271) ; 6 lignes ignorées (« inclus dans » / « repris dans »).
- Corrections d'appariement à 7 h 20 : 18, 77, 107, 119 remis à leurs valeurs d'avant ; la ligne « Rénovation unités - Ph. 2 à 5 » reportée sur le 19.
- Retour arrière : historique des versions de chaque élément ; éléments créés : Project_ID 000137 à 000271 (sauf 000263 supprimé).
