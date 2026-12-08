# T12 — Remarques d'Anand sur MIHA (8 décembre 2026, 20 h 47) : tables rondes doublées

Deux tables (A et B) travaillent séparément, puis chacune critique le travail de l'autre. L'architecte arbitre. Anand a donné **carte blanche**, y compris pour des changements dans SharePoint (il veut un rapport de ce qui y est changé).

## Les remarques d'Anand (verbatim, numérotées)
1. Page de garde : « les logos ne correspondent pas à l'idée ».
2. Général : « le bandeau en haut devrait montrer le symbole du métier actuel ».
3. « Problème d'affichage du menu quand il est élargi. »
4. « Impossibilité de prendre le thème vert sombre (celui dont on a discuté). »
5. Page sélection du site : « problème d'affichage de la coupe pour les grands sites ».
6. « Quand on a sélectionné un site ou un étage et qu'on change de métier, faire une message box qui demande si on reste sur cette BU ou si on revient à l'autre écran. »
7. Page des locaux : « il manque des informations ». Section locaux : « afficher toutes les informations du local ».
8. « Rajouter une carte qui permet de voir les influences externes (plusieurs listes SharePoint à disposition). »
9. « Pour les locaux, aucun constat. »
10. « Mettre en place un moyen d'édition des informations du local. »
11. « + mettre en place une modification d'utilisation de locaux. »
12. « Trouver le moyen d'afficher une vignette ou la possibilité d'afficher le plan archi dernier indice de PRISME de l'étage. »
13. « Rendre la barre de recherche en haut plus user friendly. Si le site est Jolimont, taper A +1 devrait fonctionner, ou A/01/12. Trouve un moyen. »
14. « Pour la modification de locaux, trouver un moyen de tenir un journal. »
15. « Menu de navigation a des espaces trop grands en fonction de où on est » (capture : fil d'Ariane de l'en-tête « Locaux ⊢ Pôle hospitalier      ⊢ Jolimont », écarts inégaux).
16. « En cas de création de nouveaux écrans, garder le style défini par l'application. »
17. « Passer sur tous les écrans, sélectionner une fois chaque pôle, analyser le rendu et améliorer en restant fidèle au thème. »
18. Page locaux : « changer préparation locaux en services, et trouver un bel intérêt à propos des services (ex : total m², nb de locaux, etc.) ».
19. « Bien débugger l'appli : graphiquement et au niveau du code (formules, accessibilité et tout le reste). »

## Constats de l'architecte en aperçu (20 h 55, Studio, thème sombre)
- **Garde (1)** : `garde_svg()` dans `tools/miha.py` dessine les cinq métiers sous forme de **poubelles** (reprises telles quelles de la page de garde de Melina, `../T9/reference/melina_page_de_garde.png`, où ce sont des conteneurs de déchets). Pour MIHA, l'idée de Melina est « le sigle au centre, relié aux métiers » ; un local, un extincteur ou une clé dans une poubelle ne correspond pas à l'idée.
- **En-tête (2, 15)** : `entete()` : sigle + « MIHA » + fil d'Ariane fait de libellés **à largeur fixe** séparés par l'image du trait de cote : d'où les grands blancs. Aucun symbole du métier.
- **Menu élargi (3)** : `rail()` : quand `gRail` est vrai, le panneau s'élargit (≈ 230 px) mais les libellés des entrées restent dans la largeur repliée : « Sécurité incendie » se coupe en « Sécurit/é/incendi », les libellés chevauchent les icônes.
- **Thème (4)** : la palette sombre (`PAL_SOMBRE` de `tools/design.py`) est bien les jetons validés en T9 (`../T9/CONSIGNE.md`, capture `../T9/captures/V2f_Accueil.png`). L'appli démarre en sombre (`Scr_Garde.OnVisible` : `If(!gInit, Set(gSombre, true) ...)`). La seule bascule est une petite icône soleil sans libellé, et **chaque bascule fait apparaître « Opération non valide : division par zéro »** (bandeau d'erreur rouge), ce qui fait croire qu'elle a échoué. Dans Studio, l'aperçu lancé depuis un autre écran que la garde ne passe pas par `OnVisible` de la garde : `gPal` est alors vide.
- **Sélection du site (5)** : silhouettes `SilhouetteSvg` : Jolimont (23 blocs) et Kennedy (13) tassés, sous-sols en morceaux, tours qui touchent le haut.
- **Coupe (5)** : pour Jolimont (23 blocs), les libellés des blocs ne s'affichent que pour 10 blocs, à un pas 2,3 fois trop large (A, Add, AdG, B… E), et les zones cliquables sont décalées : `galTours` est une galerie verticale avec `WrapCount = CountRows(gBlocs)` ; Studio plafonne visiblement le nombre de colonnes (10 par rangée), les autres partent sur une 2e rangée hors cadre. Le dessin SVG, lui, est juste.
- **Coupe, panneau de droite (18)** : `galAcces` affiche « Locaux · liste de l'étage » puis une **deuxième tuile « Locaux · en préparation »** (bogue du filtre `k = "locaux" || gNav.Metier <> "locaux"`). C'est cette tuile qu'Anand veut remplacer par « Services ».
- **Étage / fiche (7, 9, 10, 11)** : la fiche n'a que 6 champs (Surface, Périmètre, Département, « Dans l'inventaire » = `Existe?`, Code, Service) et deux boutons « Noter un constat » (en préparation) et « Demander un changement » (en préparation). Données d'essai visibles : CHJ/A/N00/001 « test », 001.1 et 002 « TEST ».
- **Recherche (13)** : champ « Aller à : CHJ/A/N00/013 » dans l'en-tête ; il ne comprend que des codes complets.

## Données disponibles : voir `SHAREPOINT.md` (noms internes, comptes, exemples réels)
Points clés : HEL-ISE a 40 colonnes utiles (techniques, sécurité, projet, QR) ; versions activées (50) ; influences externes RGIE (référentiel 68 valeurs, 17 familles, saisies pour 2 locaux seulement) ; PRISME a un plan d'architecture « dernier indice » par étage (ARC-PAR) pour tout le bloc A de Jolimont ; le circuit Heloise de V2 (Room Change Request + Details) trace les changements de nom et de service.

## Règles qui ne changent pas
- Power Apps canevas, locale FR, **PC 1366 × 768 uniquement**. Style de l'appli (`tools/design.py`, `PAL`, `PAL_SOMBRE`, Segoe UI, trait de cote, accent chaud) ; zéro emoji ; zéro « slop » (pas de dégradés hors garde, d'ombres, de lueurs, de verre) ; aucun chiffre inventé ; tout en français.
- Ce que Studio refuse au collage : `Radius*`, `HoverBorderColor` sur Rectangle ; `AccessibleLabel` sur Label ; `Value` sur Classic/DropDown. Le dernier enfant est au premier plan. Un `Timer` déjà démarré à l'ouverture ne part pas. `GroupBy` non reconnu dans les fonctions nommées. Galerie : `AllItems` ne contient que les éléments chargés.
- **V2 reste intacte** ; aucune écriture d'essai dans TETRIS ; **jamais de publication**.
- SharePoint : carte blanche, mais tout changement doit être **réversible, minimal et consigné**. Ne pas modifier le schéma d'une liste utilisée par V2 sans raison forte.
- Délégation SharePoint : `StartsWith(Title, var)`, `=` sur colonnes texte et numériques ; `in` et `Search` non délégués.

## Ce qu'on attend de chaque table (fichier `PROPOSITION.md` dans ton dossier, ≤ 2 500 mots)
Pour **chaque remarque 1 à 19** :
- le diagnostic (cause probable si c'est un défaut) ;
- **la solution concrète** : écrans, contrôles, formules Power Fx clés (FR ou en-US, mais exactes), données lues et écrites, changements SharePoint s'il y en a ;
- le risque principal et comment le tester en aperçu.
Puis : l'ordre de mise en œuvre, et **la liste exacte des changements SharePoint** proposés (liste, colonnes, types, index), avec la raison de chacun.
Sois précis et réaliste pour Power Apps canevas : une solution qui ne passe pas dans Studio ne vaut rien.
