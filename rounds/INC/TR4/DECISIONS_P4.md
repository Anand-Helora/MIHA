# Proposition 4 : retours d'Anand du 12/12/2026 sur la proposition 3

Publiée sur le canevas (page « Proposition 4 », version 1797094248-6f52). La proposition 3 reste en place pour comparer.
Générateur : maquette/inc/gen_inc4.py (reprend gen_inc3, qui n'écrit plus rien quand on l'importe).

## Demandes et réponses

| Demande | Réponse dans P4 |
|---|---|
| Choisir un site : toujours passer par le choix du pôle, puis l'écran Site, comme Locaux | P4_Pole puis P4_Site (Extincteurs), P4_PolePlans puis P4_SitePlans (Plans), sur le modèle de Scr_Pole et Scr_Site : mêmes pictogrammes PO1 à PO7 (PolesImg de l'appli), mêmes tuiles avec silhouette |
| Coupe : pas de « Ok / Nok », un symbole V, X ou ? | Une case = un symbole. ? au moins un disparu, X à traiter (expiré ou autre motif), V tout est Ok. Priorité ? puis X puis V. Les nombres sont dans l'infobulle et dans le panneau |
| Panneau de droite trop dense | Réduit à : étage choisi, ses trois nombres avec symbole, « Ouvrir l'étage », tournée, un lien « étages avec un disparu ». Liste « Étages triés » retirée |
| Fil d'Ariane : Sécurité incendie puis la couche | Sécurité incendie › Extincteurs ou Plans d'évacuation › Pôle hospitalier › CHJ › étage. Chaque maillon renvoie à son écran |
| Paquets de plans à télécharger | CHN : par étage, par bloc, tout le dossier (68 PDF). Mécanisme à valider (voir plus bas) |
| Lance incendie à revoir | Raccord carré, cône anguleux, levier de vanne, eau en éventail ; même dessin dans IconesInc (24) et PictosInc (48) |
| Fiche des éléments : simple, lisible par une IA sur un scan, des cases à cocher | Feuille de tournée refaite : une seule case par ligne (V présent sans défaut, X présent avec un défaut, ? introuvable), remarque en majuscules, repères aux quatre coins, identifiant de feuille en haut et en bas, numéro de ligne et code complet |
| Pas encore de section détecteurs de fumée | Tuile « Détection incendie · section à venir », sans lien |
| Feuilles A/S-3, A/N00, plans : appréciées | Inchangées (P4_Etage, P4_EtageFiche, P4_PlansCHJ), fil d'Ariane mis à jour |

## Points à valider

- Lecture de la fiche des éléments : comprise comme la feuille de tournée imprimée. À corriger si Anand pensait à la fiche d'un extincteur à l'écran.
- Symboles seuls dans la coupe : les nombres par case ont disparu de la vue. On peut remettre un petit nombre à côté du symbole si la lecture d'ensemble en souffre.
- Paquets de plans : le zip que SharePoint fabrique quand on télécharge plusieurs fichiers n'écrit rien. Un flux qui fabriquerait un zip écrirait un fichier, ce qui va contre la lecture seule. Faisabilité depuis Power Apps (Launch vers l'URL de téléchargement groupé) à vérifier.
- Feuille scannée : qui lit le scan, et où va le résultat. MIHA imprime et n'écrit rien.

## Contrôle

Chiffres revérifiés contre les sources le 12/12/2026 : 8 sites PO1 identiques à maquette/gen/n_commun.py (blocs et rangs), 8 pôles identiques à rounds/DONNEES_REELLES.md, 296 fiches = 22 disparus + 150 à traiter (121 expirés + 29 autre motif) + 124 Ok, A/S-3 = 2 + 13 + 4 sur 19, bloc A = 35 à vérifier sur 68.
