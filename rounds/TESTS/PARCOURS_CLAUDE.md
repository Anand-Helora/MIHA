# Parcours réel de MIHA en aperçu Studio — 12/12/2026, 01 h 14 à 01 h 33

Fait par Claude dans l'aperçu de Power Apps Studio (version enregistrée à 01 h 12, non publiée), avec les vraies listes SharePoint.
Aucune écriture : chaque saisie de test a été annulée (« Annuler », « Revenir à la saisie ») ; aucun bouton « Écrire », « Enregistrer » ou « Relire et écrire » n'a été pressé ; aucune impression lancée.
Captures : `rounds/TESTS/captures/NN_nom.png` (71 fichiers, zone de l'appli seulement). Deux vues ne sont pas jointes parce qu'elles montrent des personnes : la carte d'identité du site (noms des responsables) et la photo d'un évier où l'on voit un visage dans un miroir.

Limite : dans Studio, l'aperçu garde les variables de la session ouverte la veille ; certaines dates « lues le 11/12 à 18 h 38 » viennent de là.

## Écrans parcourus

Garde ; choix du pôle (Locaux, Sécurité incendie, Environnement) ; site (Pôle Assuétudes) ; menu de gauche déplié ; tableau de bord des locaux (Sites, Risques, À corriger, Changements, Données à vérifier, Méthode, site Jolimont) ; coupe de Jolimont, carte d'identité ; étage A/N04 et A/N00 (filtre, services, sélection) ; fiche du local (lecture, Modifier, Relire, Annuler) ; Relire avant d'écrire ; influences externes et fiche A4 ; éléments (vide et avec 4 éléments) ; bordereau des éléments ; historique du local (vide, plein) et page A4 ; changer l'utilisation ; recherche « Aller à » (code, « A +1 », « urgences », « zzz ») ; Projets : pilotage, atlas, vue projet, journal, mettre à jour (sans enregistrer), planning, file de travail, paramètres ; Environnement : tableau de bord, coupe, volet, fiche BU, fiche flux, propositions, qualité ; thème clair ; clavier (Tab, Entrée).

## Temps mesurés (aperçu Studio, réseau Helora)

| Action | Temps |
| --- | --- |
| Ouvrir le tableau de bord des locaux | entre 10 et 20 s (voile gris) |
| Liste de l'étage A/N04 (200 locaux) | 18,5 s affichées (« lecture en 18506 ms ») |
| Étage A/N00 rouvert par « Services » (201 locaux) | 28,7 s affichées (« lecture en 28744 ms ») |
| Fiche du local | 10 à 16 s avant que les rubriques se remplissent |
| Saut par la recherche vers un local | environ 20 s |
| Tableau de bord environnement (première ouverture) | environ 20 s |
| Retour au tableau de bord environnement | immédiat (correction N6 vérifiée) |

## Constats du parcours

Gravité : B = bloquant, M = majeur, m = mineur, OK = vérifié sans défaut.

| N° | Gr. | Écran | Constat | Preuve |
| --- | --- | --- | --- | --- |
| P01 | M | Choix du pôle (Locaux) | La tuile dit « totaux du 11/12/2026 à 00:00 · calcul de la nuit manquant » alors que le tableau de bord, ouvert juste après, affiche les totaux du 12/12/2026 à 00:00. La tuile accuse le flux au lieu de proposer de relire (la Méthode promet l'inverse). | captures 05, 06, 11 ; `App.Formulas.en.pfx:631` (LocTuile) |
| P02 | M | Locaux | Lectures longues : étage 18 à 29 s, fiche 10 à 16 s, tableau de bord 10 à 20 s. Un étage déjà lu est relu en entier quand on y revient par « Services ». | captures 17, 41 |
| P03 | M | Étage, filtre | Le filtre ignore la casse mais pas les accents : « chirurgie orthopedique » donne 0 local. | captures 19, 20 |
| P04 | m | Étage, filtre | Sans résultat, la liste reste vide ; seul le sous-titre dit « 0 correspondent au filtre ». | capture 18 |
| P05 | m | Étage A/N04, fiche | Cadre « Plan d'architecture » vide pour A/N04 (indice D) alors que A/N00 montre l'aperçu. | captures 17, 22, 31 |
| P06 | m | Coupe, volet des étages | Le nombre de locaux ne s'affiche que pour les étages déjà ouverts (N00 201, N04 200), les autres n'ont rien. | capture 16 et vue suivante |
| P07 | m | Fiche, Modifier | « abc » accepté dans Surface et compté « 1 changement » ; le refus n'arrive qu'au clic sur Relire (« Nombre non compris : Surface. Exemple : 41,2 »). | captures 24, 25 |
| P08 | m | Changer l'utilisation | Titre « Changer l'utilisation · 2 localaux ». | capture 43 ; `Scr_Utilisation.yaml:83` |
| P09 | m | Changer l'utilisation | « Même service pour tous » montre d'emblée « chirurgie orthopédique » (premier service de la liste, lu sur un autre étage) sans que personne l'ait choisi ; il ne s'applique qu'après « Appliquer à tous ». | capture 43 ; `Scr_Utilisation.yaml:233` |
| P10 | M | Recherche « Aller à » | Après un saut vers un local, la case réaffiche l'ancien terme « urgences » avec sa liste ouverte ; en mode Modifier, cette liste recouvre le lien « Annuler ». Reproduit deux fois. | captures 37, 66 |
| P11 | M | Relire avant d'écrire | Le motif est pré-choisi (« Correction d'une erreur », premier choix de la liste déroulante classique) : on peut écrire sans avoir choisi de motif. | capture 67 ; `Scr_Relire.yaml:305-308` |
| P12 | m | Fiche après Relire | Au retour de Relire vers la saisie, la tuile Influences dit « influences non lues : rouvrez le local ». | capture 68 |
| P13 | m | Fiches A4 | Nom du site tronqué (« CHU HELORA - Hôpital de La Louvière - Site ... ») et familles d'influence tronquées sur la fiche A4 des influences et l'historique A4. | captures 27, 39 |
| P14 | m | Carte d'identité du site | « Site parent : NA » affiché brut (ailleurs l'appli écrit « non renseigné »). | vue non jointe (noms de personnes) |
| P15 | m | Services de l'étage | « NA » listé comme un service (143 locaux, 0 m²) ; « TEST » et « test », « Circulation verticale » et « circulation » séparés. Donnée source, mais l'appli pourrait regrouper ou afficher « service non renseigné ». | capture 41 |
| P16 | M | Bordereau des éléments | En-tête « tous les types ont un code OmniClass » alors que le code affiché est « xx-xx xx xx », une valeur bouche-trou. | capture 40 |
| P17 | m | Données à vérifier (locaux) | Deux constats « du 10/12/2026, non recalculé … les totaux en tiendront compte au prochain calcul » restent affichés le 12/12 après deux calculs de nuit : ces textes sont écrits en dur dans les formules de l'appli. | capture 10 ; `App.Formulas.en.pfx` (« Constat du 10/12/2026 ») |
| P18 | M | Projets | « Liste lue le 11/12/2026 à 18:38 » encore affichée à 01 h 30 : pas de relecture automatique (les Locaux relisent après 10 min). | captures 44 à 53 |
| P19 | à vérifier | Projets | Suivi budgétaire « au 08/12/2026 » partout, alors qu'une mise à jour quotidienne à minuit est prévue. À vérifier hors de l'appli (tâche planifiée). | captures 44, 47 |
| P20 | m | Vue projet | « N° FM XX/XXXXXXX » (bouche-trou) affiché comme une valeur, avec « provisoire ». | capture 47 |
| P21 | m | Mettre à jour un projet | Bloc Fraîcheur : la ligne « Aucune mise à jour dans MIHA » est recouverte par le paragraphe suivant. | capture 50 |
| P22 | m | Paramètres Projets | La case de recherche montre l'exemple des Locaux (« A +1, CHN reva… ») au lieu de celui des projets. | capture 53 |
| P23 | m | Garde | « Sécurité incendie » (en préparation) mène au choix du pôle puis du site, jusqu'aux coupes, sans contenu métier. | captures 02, 03 |
| P24 | m | Menu, pôle Environnement | Environnement porte le point orange « en préparation » dans le menu ; le volet du pôle dit « Compteurs : en préparation » alors que le tableau de bord existe. | captures 04, 54 |
| P25 | M | Environnement, qualité | Pendant quelques secondes après l'ouverture, les compteurs valent 0, le titre dit « 3 sur 8 avec des écarts » et le volet droit est vide (« : », « À vérifier dans . ») ; ensuite 12 et « 4 sur 8 ». | captures 61, 62 |
| P26 | m | Éléments | Depuis une fiche sans élément : « 10 locaux ont des éléments », sans moyen de les trouver ; l'entrée Éléments du menu est « en préparation ». | captures 28, 29 |
| P27 | m | Historique du local | Valeurs Avant → Après tronquées (« AD2 · Temporairemen… »). | capture 38 |
| P28 | m | Influences | « Etat du corps humain » sans accent (libellé du référentiel). | capture 26 |
| P29 | OK | Thème clair | Rendu lisible sur la fiche, Projets et Environnement. | captures 69, 70, 71 |
| P30 | OK | Clavier | Focus visible, ordre logique (garde, pilotage), Entrée active le bouton. | captures 64, 65 |
| P31 | OK | Saisies spéciales | « l'%*" » dans le filtre : aucune erreur ; « zzz » dans la recherche : proposition claire. | captures 18, 32 |
| P32 | OK | Garde-fous d'écriture | Annuler remet les valeurs ; Relire montre Avant → Après ; « Enregistrer » d'un projet reste grisé tant que nature, date et motif manquent. | captures 23, 49, 67 |
