# Tests complets MIHA après allègement — 19/12/2026, 10 h 33 à 10 h 50

Aperçu Studio (version enregistrée, non publiée), vraies listes SharePoint, local CHJ/A/N00/002 « TEST » et projet 000000 « Miha - Mise à jour ».

## Lecture et temps mesurés
| Action | 19/12 | 12/12 |
| --- | --- | --- |
| Choix du pôle | < 3 s | - |
| Tableau de bord des locaux | 3 à 8 s | 10 à 20 s |
| Recherche « Aller à » (test) | environ 14 s | environ 20 s |
| Étage A/N00 (201 locaux) | 10,5 s affichées | 18,5 à 28,7 s |
| Fiche du local | environ 10 s | 10 à 16 s |
| Pilotage projets | environ 5 s | - |
| Planning, Atlas, File de travail, Paramètres | < 3 s | - |
| Tableau de bord environnement | 5 à 15 s | environ 20 s |

Rail (ouvrir/fermer), onglets du tableau de bord, groupes des paramètres, galeries en composants : affichage correct.

## Écritures (toutes réussies, valeurs remises ensuite)
| Parcours | Aller | Retour | Temps |
| --- | --- | --- | --- |
| Fiche local, Lits | 0 -> 1 | 1 -> 0 | 5 s puis 25 à 30 s |
| Influences, AA | AA4 -> AA5 | AA5 -> AA4 | 15 à 20 s |
| Changer l'utilisation, nom | TEST -> TEST2 (M0067) | TEST2 -> TEST (M0068) | 40 à 50 s |
| Projet 000000, Budget TVAC | vide -> 1 000 € | 1 000 € -> vide | 20 à 25 s |
| Paramètres, seuil règle B | 10 % -> 11 % | 11 % -> 10 % | < 8 s |

## Nettoyage
- Valeurs actuelles comparées à la version d'avant le test : identiques (HEL-ISE 172, influences 19, paramètres 1, index 64, liste des projets 134).
- Mis à la corbeille du site : journal des locaux 46 à 51, demandes Heloise 67 et 68 (M0067, M0068), détails 65 et 66, journal des projets 16 et 17.
- Restent : les versions SharePoint créées par le test (historique des éléments) et la date « Modifié le 19/12 » sur les éléments touchés.

## Constats
- m : la liste de la recherche « Aller à » garde les résultats du terme précédent tant qu'on n'a pas appuyé sur Entrée.
- m : le message « 1 influence écrite » reste affiché en passant à l'étage.
- m : projet 000000, l'en-tête du journal dit 10 h 45 et le message vert dit 10 h 46 pour la même mise à jour.
- m : Changer l'utilisation est l'écriture la plus lente (40 à 50 s pour un local).

## Réparations (19/12, 11 h 30)
- Heure de mise à jour projet : le message vert et l'en-tête du journal prennent tous deux l'heure du lot (début de l'enregistrement) ; corrigé dans Studio (pmj_btnEnregistrer, Cmp_PrjGalJournal : lblJoEnt.Text, rectJoFic.X, lblJoFic.X) et dans les sources. Vérificateur : 0 erreur, 0 avertissement. Enregistré, non publié.
- Non réparé ici : liste « Aller à » non rafraîchie avant Entrée (visibilité à changer sur 34 écrans) ; message « influence écrite » qui reste (bandeau global gMsg fermé à la main, choix de conception) ; lenteur de Changer l'utilisation (relecture complète de l'étage avant et après écriture, contrôle de concurrence).
