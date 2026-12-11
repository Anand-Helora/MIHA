# ENV — Table ronde TR4 « Écran Circuits logistiques » (nuit du 11 au 12/12/2026, plan accepté par Anand)

But : définir l'écran MIHA Scr_EnvCircuits (lecture seule) qui montre les circuits logistiques de Melina.
Règles : français, sans emoji ; rien d'inventé (sources citées) ; aucune écriture SharePoint ; aucun nom de personne
(InterSiteApprovedBy, ActorDisplayName ne s'affichent jamais) ; style MIHA identique aux autres écrans Environnement
(lire rounds/ENV/CODE/env_points.py, env_etage.py, env_fiches.py) ; écran ≤ 90 contrôles de premier niveau ; ne pas toucher au
tableau de bord (114 contrôles) sauf changer le lien existant de la ligne « Circuits ». Données de test : 1 circuit, 1 étape,
mais l'écran doit tenir avec 30 circuits et 10 étapes par circuit.
À lire : rounds/ENV/TR4/DONNEES_TR4.md, rounds/ENV/DONNEES.md, rounds/ENV/TRAME_DECISION.md, rounds/ENV/TR3/DECISIONS_TR3.md,
le code rounds/ENV/CODE/env_*.py.
Tour 1 : un fichier par membre `rounds/ENV/TR4/T1_<membre>.md` (≤ 100 lignes) : contenu de l'écran (zones, colonnes, filtres,
détail d'un circuit, trajet départ → étapes → enlèvement, contrôle de conformité, BU et affectations desservies, écarts à
signaler), accès depuis les autres écrans, ce qui est hors champ, questions.
Tour 2 : `rounds/ENV/TR4/SYNTHESE.md` : spécification finale précise et unique, prête à coder (zones avec positions
approximatives, formules de principe, textes), décisions tranchées (carte blanche d'Anand), points laissés pour plus tard.
