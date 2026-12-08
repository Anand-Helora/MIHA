# T5 — Direction artistique et mouvement

## 1. L'ECC appliqué
Lus : `frontend-design-direction` (principal), `make-interfaces-feel-better`, et de `motion-foundations` et `motion-patterns` ce qui sert un SVG joué une fois.
1. **Un détail mémorable tiré du métier.** NoraH parle dessin de bâtiment : coupe, niveaux, cotes, cartouche, calques.
2. **Le mouvement guide, dit un état ou garde la continuité spatiale ; sinon on l'enlève.** Jetons en formule nommée `Mvt = {Presse: 180; Trace: 240; Entree: 320; Sortie: 150; Pas: 60}` ; seulement `transform`, `opacity`, `stroke-dashoffset` ; une lecture, 8 éléments décalés au plus.
3. **Les détails s'additionnent.** Chiffres tabulaires, cibles de 40 px, bordures plutôt qu'ombres, six états par écran (chargement, vide, erreur, partiel, succès, droits).

## 2. Idées fortes

**[I1] Cartouche : l'écran porte le nom du lieu.**
- Problème : localisation éparpillée dans quatre listes.
- Idée : la bande de contexte devient un cartouche de plan (120 px, repliable). Titre 28 semibold : le lieu (« Jolimont, bloc A, N00 »), étiquettes 11 en capitales. Le fil d'Ariane est coté : chaque segment entre deux attaches d'une cote chaude, retracé quand il change.
- Donnée : `gCtx`, Business Units, locaux de l'étage par `StartsWith(Titre)` (indexé).
- Power Apps : composant `cmpCartouche` (remplace `cmpContexte`), UDF `CoteSvg`, Combobox Site avec recherche.
- Risque : comptage plafonné à 2 000, au-delà état « partiel ».

**[I2] Coupe de site navigable.**
- Problème : rien de spatial.
- Idée : dans le cartouche, une coupe schématique : une colonne par bloc, une dalle par étage, ligne de sol, repère de niveau sur l'étage actif. Un clic sur une dalle choisit bloc et étage ; les listes Bloc et Étage disparaissent.
- Donnée : Helora - Business Units seulement (aucune hauteur ni surface dessinée).
- Power Apps : galerie des blocs, galerie imbriquée des étages ; dalle = Image `DalleSvg(TNiveau; sel; calque)` dont `OnSelect` écrit `gCtx`.
- Risque : rang des étages (sous-sols) à valider avec Anand ; défilement si beaucoup de blocs.

**[I3] Calques sur la coupe.**
- Problème : aucune vue d'ensemble d'un parc.
- Idée : la coupe reçoit un calque, comme en DAO. Extincteurs : un trait par appareil dans sa dalle, turquoise conforme, chaud sous 90 jours de péremption, `Danger` échu. Demandes : étages modifiés via Heloise récemment. Documents : étages ayant un nouvel indice. Le clic filtre la liste.
- Donnée : Extincteurs (296, chargés en entier), Room Change Request (Créé), Documents Indice Management (Modifié).
- Power Apps : paramètre `calque`, Tab list moderne.
- Risque : seuils à valider ; BU à normaliser (`CHJ/A/00` contre `CHJ/A/N00`, vu en V3).

**[I4] Accueil « Échéancier ».**
- Problème : l'accueil est un menu.
- Idée : à gauche, modules en liste compacte (« En préparation » en trait interrompu, convention du dessin pour l'inexistant) ; au centre, une règle graduée d'« échu » à 90 jours où chaque extincteur concerné tombe à sa date, puis les lignes à traiter ; à droite, « Reprendre » le dernier étage, demandes et indices de la semaine.
- Donnée : mêmes listes, plus Office 365.
- Power Apps : UDF `RegleSvg`, galerie moderne, filtres de date délégables.
- Risque : rien à traiter = état vide assumé, sans remplissage.

**[I5] Boutons tracés.**
- Problème : les boutons SVG animés manquent aux écrans de travail.
- Idée : une famille `BoutonSvg(picto; libelle; etat; variante)` (primaire, secondaire, outil). Repos : le picto se trace, le libellé suit. Pressé : contenu à 0,96 et cote chaude sous le libellé. Occupé : trait avançant une fois jusqu'à 80 %. Fait : coche tracée. Erreur : trait `Danger`.
- Power Apps : Image ; `OnSelect` pose `gBtn`, un Timer de 180 ms navigue ; survol et focus par `HoverFill`, `FocusedBorderColor`.
- Risque : latence perçue ; coût des Image, donc Button modernes dans les formulaires.

**[I6] Mouvement « traceur ».**
- Problème : aucun mouvement défini.
- Idée : tout entre comme sous la plume d'un traceur : traits, puis aplats, puis texte. Descendre vers le local : `Cover` ; remonter : `UnCoverRight` ; changer de module : `Fade`. Sélection dans le Data Grid : seule la cote de la fiche se retrace.
- Power Apps : `@keyframes` à une itération dans les SVG ; `prefers-reduced-motion` dans le SVG et bascule `gAnim` dans l'en-tête.
- Risque : média query en image à vérifier sous Edge ; jamais de conteneur animé par Timer.

## 3. Concept d'ensemble : « Coupe AA »
NoraH se lit comme une planche. **Accueil** : l'Échéancier [I4]. **Navigation** : le cartouche [I1] porte le lieu ; la coupe [I2] remplace Bloc et Étage, composant unique où chaque module allume son calque [I3]. **Travail** : liste + fiche, Data Grid à lignes de 32 px, tête de fiche avec repère de niveau et cote. **Signature** : quatre signes de dessin : cote chaude (sélection, progression), repère de niveau (étage actif), trait interrompu (en préparation, partiel), coupe (navigation). Segoe UI en 28, 15, 13 et 11. **Thèmes** : clair « espace papier » (jetons T4) ; sombre « espace objet », comme l'espace modèle d'AutoCAD : fond `#0E1B1D`, traits `#26393C`, coupe `#5FD0CA`, chaud `#E39A4B`. **Mouvement** : traceur [I6], boutons tracés [I5]. Bannis : dégradés, verre dépoli, ombres, cartes imbriquées, chiffres sans source.

## 4. Ce que la table 4 a eu raison de faire
- Gabarit liste + fiche (902 / 400 px), zéro défilement horizontal.
- Une seule couleur chaude réservée aux traits ; chargement par cote tracée une fois.
- Socle composants, UDT, UDF et palette `gPal`.
