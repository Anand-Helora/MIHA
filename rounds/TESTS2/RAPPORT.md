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

# Deuxième passe : tests complets et tentative de plantage — 19/12/2026, 11 h 35 à 12 h 05

## Ce qui a résisté (aucun plantage)
- Recherche « Aller à » : guillemets, apostrophes, %, <>, « ' or 1=1 », code de local inexistant, étage +999 : message « Rien trouvé », pas d'erreur.
- Fiche du local : texte avec guillemets, balises, émoji, point-virgule écrit et relu sans souci ; double et triple clic sur « Écrire » : une seule écriture ; clic sur le menu et Échap pendant l'écriture : écriture complète, pas de demi-état.
- Mettre à jour un projet : date 31/02, début 45/13, budget négatif, « abc », 1e20 : tous refusés avec un message clair.
- Paramètres : seuil -50 % refusé (entre 0 et 100 %).
- Clics rapides sur 7 modules du menu puis bascule de thème deux fois : l'appli suit.
- Temps : étage relu en 10,5 à 25,6 s selon le moment.

## Failles trouvées et réparées (Studio + sources, enregistré, non publié)
- Fiche du local : 2,5 lits, -3 fauteuils acceptés, et une surface « -1e308 » devenait 0 sans avertissement. Désormais : nombre positif, au plus 100 000, entier pour personnes, lits, fauteuils ; sinon message « Nombre non valable … » (loc_btnAction.OnSelect). Vérifié en aperçu.
- Changer l'utilisation : un nom ou un service vidé passait jusqu'à la confirmation (le local aurait perdu son nom). Désormais refusé avec le message « Nom et service ne peuvent pas être vides » (uti_btnEcrire.OnSelect). Vérifié en aperçu.

## Restent (mineurs, non réparés)
- Mettre à jour un projet : une fin au 01/01/1900 est acceptée (pas de borne de vraisemblance sur les dates).
- Changer l'utilisation : sans raison, le bouton est inactif mais rien ne dit pourquoi en dehors du libellé « Raison (obligatoire) ».
- Après des clics rapides sur le menu, « Revenir » de Changer l'utilisation a ramené à Sécurité incendie (le dernier module ouvert) au lieu de l'étage.

## Nettoyage
- Écritures de test : 2 (Département vers un texte piégé puis retour à vide). Local 002 identique à avant le test ; lignes 52 et 53 du journal des locaux mises à la corbeille.

# Troisième passe : tout corriger — 19/12/2026, 12 h 25 à 13 h 30

Toutes les corrections sont dans Studio (enregistré, non publié) et dans les sources (rounds/T25/app_genere, rounds/ALLEG/P1). Vérificateur : 0 erreur, 0 avertissement.

| Défaut | Correction | Vérifié en aperçu |
| --- | --- | --- |
| Recherche « Aller à » : ancienne liste affichée en tapant un nouveau terme | Cliquer dans la case vide la liste (OnSelect = Clear(colRech) ou Clear(colProjRech)) sur les 34 écrans | oui : la liste disparaît, l'aide montre le nouveau terme |
| Bandeau « influence écrite » qui suit jusqu'à l'étage | L'étage efface le bandeau à l'ouverture (Scr_Etage.OnVisible) ; la fiche du local le garde, pour voir le résultat d'une écriture | oui : retour à l'étage sans bandeau |
| Changer l'utilisation : bouton grisé sans explication si pas de raison | Bouton actif ; sans raison, message « Raison obligatoire … » | oui |
| Changer l'utilisation : « Revenir » pouvait mener ailleurs (Back) | « Revenir » ramène toujours à l'étage | oui |
| Changer l'utilisation lente (40 à 50 s) | Relecture limitée aux locaux choisis avant et après écriture, au lieu de tout l'étage | oui : environ 20 s, demande M0069 puis retour M0070 |
| Projet : date au 01/01/1900 acceptée | Dates refusées hors 1990-2100 (ProjErreurSaisie) | oui : « hors de la période 1990-2100 » |

Écritures de test : local 002 TEST -> TEST2 -> TEST ; valeurs identiques à avant ; journal 54 et 55, demandes M0069 et M0070 et leurs détails mis à la corbeille.
