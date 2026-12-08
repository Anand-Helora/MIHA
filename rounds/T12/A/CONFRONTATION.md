# T12 — Table A face à la table B

La copie de travail de `miha.py` (non commitée) contient déjà `Max(n, 1)`, `Existe?` affiché brut, la galerie des tours horizontale et `LargeurTexte`. Nos points 4, 5, 7 et 15 décrivent donc en partie du code déjà fait.

## 1. Ce que B fait mieux, et que nous adoptons
- **Numéro Heloise** : `"M" & Text(dem.ID, "0000")` et un résultat ligne par ligne. Notre « dernier ID + 1 » pouvait rencontrer le `CountRows + 1` de V2. Nous retenons aussi que V2 n'écrit plus ses Details depuis la demande 0012 : l'historique V2 fusionné est incomplet, il faut l'afficher.
- **Édition sur une copie figée `colEdit`** (voir §3).
- **Motif** : une liste avec valeur par défaut ; une précision n'est exigée que pour les champs de sécurité.
- **`GeoCoupe`** : une seule géométrie pour le dessin et les clics, avec un centrage `T0` et un contour chaud pour l'étage choisi.
- **Garde** : sigle sur disque plat #009E99, #3DDBAE remplacé par les jetons sombres, cote chaude au-dessus de HELORA, noms sous les nœuds, `Heading1` transparent. Emblème **Locaux** de B (la cote est la signature de l'appli). Nous gardons notre Entretien (ligne de sol plutôt que le « + », proche du clip-art) et notre Environnement (compteur à aiguille-feuille).
- **Scr_Site** : sites sans bloc dans une colonne à droite, et avertissement « code CHA partagé ».
- **Recherche** : un nombre seul désigne un local de l'étage ouvert ; le code complet est testé d'abord.
- **Navigation** : un clic sur la ligne ouvre Scr_Local.
- **Journal** : `LocalID` indexé et versions activées.
- **Contrôle de style** : `verif_style.py` au lieu de notre `lint_miha.py`.

## 2. Les six divergences
**(a) Trois colonnes : nous maintenons.**
- Anand demande « toutes les informations ». Les 31 champs tiennent en une vue : 15 rangées × 32 px, soit 480 px.
- Six onglets cachent cinq sixièmes de la fiche, et le canevas ne capte pas les flèches : un onglet n'a pas de comportement clavier.
- Nous prenons les compteurs « remplis/total » de B comme en-têtes de section, et ajoutons « local précédent / suivant ».

**(b) Services : nous cédons.**
- Puisqu'un clic ouvre Scr_Local, le panneau droit de l'étage est libre. Les Services y filtrent une liste qui reste visible : le retour est immédiat.
- Le plan PRISME va en tête de ce panneau et dans l'en-tête de Scr_Local.

**(c) Droits du journal : nous maintenons l'héritage.**
- Un niveau « Lecture + Ajouter » se crée au niveau du **site** et demande un propriétaire de collection : ce n'est pas un changement minimal.
- Une liste à héritage cassé ne suit plus les groupes ajoutés au site plus tard : c'est un piège de maintenance.
- La preuve reste les 50 versions de HEL-ISE. Avec les versions du journal, toute retouche se voit. Le niveau de B reste l'étape suivante si Anand la veut.

**(d) Toute la fiche avec un différentiel : nous maintenons.**
- Une visite change souvent le sol, l'incendie et la surface. Il faut une relecture, un motif, et surtout **un seul Patch, donc une seule version** sur les 50 de HEL-ISE. Onglet par onglet, une visite en consomme jusqu'à cinq et éparpille le journal.
- Accord avec B : le nom et le service ne changent que par « Changer l'utilisation » (déjà `edit: false`).

**(e) Plaques cliquables : nous maintenons, sans promesse.**
- Le coût : cinq rectangles transparents, aucun délai changé.
- Le gain : l'idée de Melina devient réelle ; les cinq métiers sont nommés pour le lecteur d'écran ; un technicien de la sécurité incendie économise deux clics.
- Limite reconnue : la fenêtre ne dure parfois que 2 s. Si l'arbitre juge l'affordance trompeuse, on retire le survol et on garde les libellés.

**(f) `App.OnError` : nous maintenons.**
- La « division par zéro » n'apparaît qu'à l'exécution. B l'attribue à `CoupeSvg`, dont le `n` était pourtant déjà sous `If(IsEmpty(b), …)` : la cause n'est pas prouvée.
- Le vérificateur d'application est statique, et Monitor exige une session de débogage. `FirstError.Source` et `.Observed` nomment le fautif dans **chaque** session, y compris celle d'Anand.
- `App.OnError` remplace aussi le bandeau rouge par un message calme. `colErreurs` et `Param("diag")` empêchent de masquer les erreurs.

## 3. Risques Studio
**Sous-estimé par B : la liste des services de Scr_Utilisation.**
- Elle vient de `Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & "/")), Service)`. Or `colLocaux` ne contient que les étages déjà lus, souvent un seul, et se vide au-delà de 3 000 lignes.
- C'est silencieux : une collection ne déclenche aucun avertissement de délégation. On se rabat sur « Autre service », et les variantes d'orthographe reviennent.
- Remède : le libellé « services des étages lus », ou un référentiel des services (question pour Anand).

**Sous-estimé par nous : la saisie dans une galerie calculée.**
- Nos champs vivaient dans `loc_galFiche`, dont `Items` est un `AddColumns` sur `gLocal` et `gProjet`. Or `gProjet` arrive par `Concurrent` après l'ouverture.
- Tout recalcul remet les champs à leur `Default` : la saisie est perdue sans un mot.
- Remède : une copie figée `colEdit` à l'entrée en édition, pour tous les champs modifiables.
