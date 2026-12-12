# NoraH V3 — Décisions après les tables 1 et 2 (arbitrage de l'architecte IA)

Sources : `T1/*.md`, `T2/*.md`, `REPONSES_ANAND.md`. Les réponses d'Anand priment.

## A. Périmètre et ordre
1. **Écritures sûres d'abord, dans le même collage que le design.** Chaque écran qui écrit reçoit les correctifs de `T2/fiabilite_formules.yaml` (R1 à R5) dans son nouveau YAML ; aucun écran d'écriture n'est collé sans ses correctifs. Boutons qui écrivent : jamais de délai animé, désactivés pendant l'exécution.
2. **Contrôles modernes : pas de mise à jour de version dans cette passe** (on garde les versions exportées : Text@0.0.51, Button@0.0.45, Image@2.2.3…). Raison : sorties renommées non documentées (contradicteur). À refaire écran par écran plus tard, avec ré-export.
3. **Tous les écrans isolés sont rattachés** (Anand) : circuit Heloise, Création en masse, Constat d'entretien, Screen1 (fiche des sites), Screen2 (vue documents/indices, marquée « essai »). Screen4 (vide) supprimé.
4. **Heloise modifie HEL-ISE tout de suite** (Anand) : le mail ne dit plus « en attente d'approbation » ; les écritures quittent `Scr_Loading.OnVisible` pour une action explicite sous `IfError`.
5. **TETRIS** : Anand (8 décembre) « ce qui porte le nom de Tetris, en fait c'est HEL-ISE ». Vérifié dans Studio : la source `TETRIS` pointe vers la liste SharePoint TETRIS (6 037 éléments), distincte de HEL-ISE. Libellés inchangés et aucune écriture d'essai en attendant sa réponse : l'import et la création en masse doivent-ils écrire dans HEL-ISE ?
6. **PRISME** : la liste des phases n'est plus figée sur PO1.

## B. Architecture
1. **Socle App.Formulas** (locale FR) : palette `Pal…` (une seule source, `ColorValue`), hex `Hx…` pour les SVG, catalogue d'icônes `Ico…` (grille 24, trait 1,5), UDF `TuileSvg`, `IcoSvg`, `IndiceLettre`, table `Menu` unique (sections + entrées), référentiels en formules nommées là où c'est sûr.
2. **`Scr_Menu` unique** remplace les 7 écrans-menus (228 → ~40 contrôles) : rail de sections à gauche + tuiles de la section + fil d'Ariane. Un sous-menu = `Set(gMenu; …)`, jamais `Back()` dans `Scr_Menu`. Les anciens `Navigate` vers les menus sont réécrits dans les YAML des autres écrans (`Navigate(Scr_Menu, …, {})` + `Set(gMenu, "…")`).
3. **Écrans de travail : en-tête commun, pas de rail** (le rail de 200 px tronque Scr_ISE à 1366 px — test du contradicteur). L'en-tête porte Accueil, fil d'Ariane cliquable (section → `Scr_Menu`), recherche, bascule des animations. Tout module reste à ≤ 2 clics de n'importe quel écran.
4. **Plus aucune référence à un contrôle d'un autre écran** (16 aujourd'hui) ; contexte passé par `Navigate(…, {…})` ou variables globales.
5. **Contexte de localisation persistant `gCtx`** {Pole, Site, Bloc, Etage} là où les écrans le permettent sans refonte de la logique (Default des listes = `gCtx`, `OnChange` met `gCtx` à jour, plus de `Reset` en `OnVisible`).
6. **Recherche par code** (`Scr_Recherche`) : `StartsWith(Titre, …)` sur HEL-ISE, Extincteurs, PRISME, 3 caractères minimum, saisie différée. ⚠ dépend de l'indexation de `Titre` (> 5 000 éléments) : question à Anand.

## C. Design
1. **Ton** : tableau de bord technique hospitalier, sobre et précis, façon plan coté. **Détail mémorable : le trait de cote** (deux attaches + ligne) qui se trace sous la tuile à l'entrée et se ferme en coche au clic ; il marque aussi l'entrée active.
2. **Palette** (contrastes vérifiés, `T2/accessibilite_contrastes.py`) : Marque `#044550` (en-tête, primaire), Accent `#009E99` (traits et pictos uniquement, jamais texte), Accent texte `#007A75`, Encre `#0F2A2F`, Encre 2 `#4A6166`, Fond `#F3F6F6`, Surface `#FFFFFF`, Trait `#D6E0E1` (séparateurs, pas bordures de champ), Bordure de champ = Encre 2, Sélection `#E6F4F3` (jamais seule), Succès `#1E7B4A`, Alerte `#9A5B00`, Danger `#B3261E`, survol en-tête `#06363F`, appui `#022E36`. Focus : 3 px Marque sur fond clair, blanc sur en-tête.
3. **Typo Segoe UI** : 24 semibold (titre), 18 semibold (section), 15 semibold (tuile), 13 (corps), 11 (minimum). Pas de Size 8.
4. **Tuile** : 320 × 144 ; pile conteneur → Label (libellé + description, Segoe UI) → Image SVG transparente pleine tuile, **seule cible** (`OnSelect`, `TabIndex 0`, `AccessibleLabel` = libellé visible + action, `HoverFill`/`PressedFill` voiles marine 6 %/12 %). **Aucun `<text>` dans les SVG.**
5. **Animation** : entrée ≤ 300 ms, échelonnée par rang (40 ms), jouée une fois ; clic = cote qui s'étend puis coche, **par tuile** (`ThisItem.Cle = locClic`), double clic ignoré ; un seul `Timer` par écran, **180 ms**, seulement sur `Scr_Menu` ; `gAnim` faux → SVG sans `<style>`, navigation immédiate ; `prefers-reduced-motion` dans chaque SVG ; **0 `infinite`**. SVG ≤ 3 ko avant encodage.
6. **Modules non prêts** : ni rouge ni tuile cliquable ; une ligne calme « En préparation : … » sous la section.
7. **Langue** : tout en français ; nom unique **NoraH** ; 0 emoji ; sigles métier conservés (BIM, GMAO, PRISME, SIPP).
8. **Slop banni** : emojis-icônes, clip-art multicolore, rouge « pas prêt », dégradés, ombres, verre dépoli, rebonds, boucles décoratives, cartes dans des cartes, descriptions creuses, franglais.

## D. Accessibilité (critères de recette)
0 « Élément proposé » ; 0 Image/Icon avec `OnSelect` sans `AccessibleLabel` ; une action par tuile ; titre d'écran en Label `Role = Heading1` ; erreurs de formulaire dans un Label `Live` ; texte ≥ 4,5:1, pictos ≥ 3:1.

## E. Performance (budget par écran)
≤ 80 contrôles (hors écrans de données existants, réduits si possible), ≤ 12 SVG animés, ≤ 1 `Timer` ; référentiels chargés une fois (`Concurrent`) ; import : 1 recherche par ligne (`LookUp` exact) ; `IndiceLettre(52) = "AZ"`.

## F. Questions encore ouvertes pour Anand
- Indexer la colonne `Titre` de HEL-ISE (et le site/BU des Extincteurs) pour la recherche ? (modification de liste SharePoint → son accord)
- Questionnaire design (charte, thème, animations, contrôles modernes) : défauts ci-dessus en attendant.

## G. Révisions après le questionnaire d'Anand (prioritaires sur A–F)
1. **Accent chaud** ajouté à la charte : `Chaud #B8610F` (≥ 3:1 sur blanc, pour traits et marqueurs, pas pour du texte courant) ; le **trait de cote** se dessine dans l'accent chaud ; le turquoise garde survol, focus et entrée active.
2. **Thème clair/sombre avec bascule** : la palette n'est plus en formules nommées constantes mais dans une variable globale `gPal` (enregistrement), posée au démarrage et par la bascule de l'en-tête (`gSombre`). Les deux palettes (`PalClair`, `PalSombre`) sont des formules nommées. Toutes les couleurs des écrans pointent vers `gPal.*` ; les contrôles modernes sans couleur explicite reçoivent `FontColor`/`Fill` pour rester lisibles en sombre ; les champs de saisie modernes restent clairs.
3. **Modules non prêts conservés en tuiles** (Anand) : tuile visible, non cliquable, libellé « En préparation », marqueur chaud — plus jamais de bandeau rouge.
4. **Contrôles modernes mis à jour** (Anand) : « Tout mettre à jour » sur chaque écran après collage, puis contrôle d'erreurs.
5. **Animations niveau 4** : entrée avec tracé des pictogrammes (pas seulement un fondu), clic animé (cote + coche), rail animé ; toujours aucune boucle infinie et respect du mode réduit.
6. **Aucune modification de liste SharePoint sans demande** (index de `Titre` compris).
7. **PC uniquement**, aucune mise en page téléphone.

## H. Architecture de navigation (Anand, 8 décembre 2026, prioritaire sur l'ordre T7)
Tableau blanc : https://claude.ai/artifact/N2sa2YHhJABHzA3Chw2Nft
1. **Menu à gauche** : Locaux, Sécurité incendie, Entretien, Maintenance, Environnement (métiers), puis Documents et BIM, Éléments (transversal). La page Référentiels disparaît : types de documents, phases et disciplines vont dans Documents ; éléments et types d'éléments dans Éléments (entrée à part).
2. **Chaque métier, Environnement compris** : écran 1 choix du pôle, écran 2 choix du site (deux écrans), puis coupe du site avec les informations du métier, puis étage, puis local ou objet. Le site reste choisi quand on change de métier.
3. **Tableau de bord par métier** : bouton sur l'écran du choix du pôle, **plus tard**.
4. **Menu réduit à ses icônes**. Le vrai survol n'existe pas dans Power Apps sans composant PCF tiers (activation par l'administrateur) : par défaut, info-bulle au survol et clic pour ouvrir, refermé après un choix. Question posée sur le tableau blanc.
5. **Page de garde animée** au lancement, « comme Melina », qui couvre le chargement des référentiels. Capture de celle de Melina demandée.
6. Recherche par code gardée en en-tête : va droit au local sans passer par pôle et site.
7. **Page de garde dans l'esprit de Melina** (capture d'Anand, `T9/reference/melina_page_de_garde.png`) : HELORA + NoraH, sigle au centre de cercles, liens vers les cinq métiers, barre « CHARGEMENT », signature « Anand Reckem - BIM Support ».
8. **Choix du pôle** : un pictogramme animé par pôle (tracé une fois).
9. **Coupe** : bouton « Carte d'identité » qui ouvre les informations de la Liste des sites (code, catégorie, adresse, responsables, contacts, évacuation).
10. **Menu** : composant `cmpMenu` (ouverture et fermeture au clic). L'ouverture au survol seul demanderait un composant de code (PCF) autorisé par l'administrateur.

## I. Nouveau nom : MIHA (Anand, 8 décembre 2026, 18 h 16)
Source : `rounds/T11/BRIEF_MIHA.md` (copie du brief d'Anand).
1. **Nom** : MIHA, Management de l'Information Hélora Augmenté. **Signature** : « BIM, numérique et intelligence artificielle au service du patrimoine. » Le périmètre n'est plus seulement hospitalier : tous les pôles et tous les métiers d'Helora.
2. **Ce qui change** : le nom affiché, en V3 seulement. Il est rangé dans la formule nommée `Appli` ({Nom, Developpe, Signature, Editeur}), et tout texte visible la lit. Un prochain changement de nom tient donc en une ligne. Également renommés : le nom et la description de l'appli dans Power Apps, et les maquettes (page de garde reprise).
3. **Ce qui ne change pas** : V2 (production) ; noms des listes, des colonnes, des écrans, des contrôles et des flux ; identifiant de l'appli ; dossiers du dépôt (`/home/claude/norah`) ; clés techniques (`norahN` dans les maquettes).
4. **Page de garde** : HELORA, puis MIHA, puis le nom développé (initiales M, I, H, A en vert), puis la signature sur deux lignes. Le H centré reste : c'est le H d'Hélora, présent dans MIHA.
5. **Pas de fonction nouvelle** sur la seule base du brief : les ambitions (IA, langage naturel, tablette et téléphone, nouveaux métiers) vont dans la feuille de route.
6. **Conflit relevé** : le brief demande ordinateur, tablette et smartphone, alors que G.7 dit « PC uniquement ». G.7 reste en vigueur tant qu'Anand n'a pas tranché.

## J. Réponses d'Anand (10 décembre 2026, 08 h 18)
1. Droits sur le journal et sur les seuils : Anand seul.
2. Origine des 382 réponses identiques de Constantinople (produits dangereux, RX, protection incendie) : inconnue, à investiguer ;
   le marquage « à confirmer » reste en place tant que l'origine n'est pas connue.
3. Fiches « test » de Jolimont A N00 : gardées pour l'instant ; passées en « Existe = Non » à la fin (par Anand ou sur son
   accord explicite, jamais par MIHA de sa propre initiative).
4. « Projet Par » désigne le gestionnaire du projet (module Projets, prochain lot).
5. (08 h 33) Constantinople : les valeurs Non / Non / 30 des 382 fiches créées le 09/12 au soir sont **vidées dans HEL-ISE**
   (fait à 08 h 40, journal T12, sauvegarde docs/sauvegardes/). Les totaux BU en tiennent compte au calcul de la nuit suivante.
6. (08 h 30) Tableau de bord des locaux : bouton de retour au tableau sur la coupe (oui, coupe seulement) ; bouton Imprimer
   (oui) ; tailles de texte minimum 11 : plus tard.

## K. Réponses d'Anand au questionnaire (10 décembre 2026, 09 h 45)
1. Constantinople, 382 fiches (ID 59007 à 59388) : personnes, lits et fauteuils **vidés dans HEL-ISE** (Anand, 09 h 47 : « oui vide dans Hel-ise » ;
   fait 09 h 48 - 09 h 50, journal T12). La première réponse « garder les 0 » est remplacée.
2. (Corrigé par Anand, 09 h 51) Un 0 encodé (personnes, lits, fauteuils) **est une réponse** : 0 = personne (ou aucun lit, aucun fauteuil) ;
   vide = non renseigné. Aucun changement du calcul de MIHA.
3. Après le calcul de la nuit du 10 au 11/12, le constat de Constantinople **reste** dans « Données à vérifier », comme trace.
4. Origine des « Non / Non / 30 » de l'import du 09/12 : information pas encore connue ; Anand : « tout doit être vide ».
   Le marquage « à confirmer » reste (J.2).
5. Services : Anand **ajoute au flux de nuit** les m² et le nombre de locaux par service ; MIHA lira ces colonnes quand elles existeront
   (noms et emplacement à confirmer par Anand).
6. Fonctions demandées pour le tableau de bord des locaux : export Excel des listes, historique quotidien, contrôle du flux avec
   bouton « Recalculer », qui corrige une fiche et qui contacter.
7. Fiches « test » de CHJ/A/N00 : passage en « Existe = Non » **plus tard** (J.3 inchangé).
8. Modifications de liste SharePoint (index de « Modifié », marquage « hors périmètre », noms usuels des blocs) : **aucune pour l'instant**.

## K. 11/12/2026 — Module Environnement
- Pas de refonte de Melina : la partie Environnement de MIHA est un regard en lecture seule sur les listes Melina-* (tableaux de bord…).
- Écrans de la maquette : tableau de bord groupe, coupe du site, fiche BU et fiche flux ; avis d'un agent « conseiller en
  environnement » demandé avant la maquette ; maquette d'abord, code ensuite.
- Au moment de coder : des agents surveillent le nombre d'alertes du vérificateur d'application (Formules, Runtime,
  Accessibilité, Performances, Sources) et signalent toute hausse par rapport au relevé de départ (au 11/12 : 0/0/0/9/0).

## L. Réponses d'Anand au questionnaire des tests de l'Environnement (12 décembre 2026, 09 h 20)
1. Lot 1 (navigation, constats S01 à S04 et S28) : **à lancer maintenant, seul**.
2. Périmètre de l'Environnement (S29) : **les 97 sites actifs** de la Liste des sites (dispensaires et prélèvements compris),
   pas seulement les 24 sites qui ont des BU.
3. Commentaire libre des propositions (S14) : **un indice seulement** (« commentaire dans Melina »), sans le texte.
4. « Qui doit agir » (S09) : **rien pour l'instant**.
5. Orange (S10) : **orange plein réservé au B2** ; « à vérifier » et « en attente » passent en contour ou en gris
   (changement de graphisme accepté pour ce point).
6. Colonnes de tournée de Melina-Routing (S34) : **à afficher**, avec « non renseigné » quand elles sont vides.
7. Comité (S36, R30) : **impression du tableau de bord** et **export des listes (CSV ou Excel)** ; pas de phrase à copier.
8. Contraste en thème clair (S26, R39) : **foncer l'orange du thème clair** jusqu'à 4,5:1 ; le thème sombre ne change pas.
9. Comptage des locaux (R11) : **une seule règle partout** : locaux existants = « Existe = Oui » ; à part, les fiches vides
   et les pièces nommées marquées « Non ».

## M. Sécurité incendie (Anand, 12 décembre 2026, 12 h 09 et 12 h 10)
Source : `rounds/INC/AVIS_SIPP.md`, `rounds/INC/DONNEES.md`.
1. **Lecture seule** : MIHA consulte, n'écrit rien (aucun formulaire, aucune écriture SharePoint). L'écran d'encodage des
   extincteurs de la V2 n'est pas repris.
2. Contenu : plans d'évacuation, hydrants, extincteurs, centrales incendie ; et toujours les locaux, avec le degré de
   protection RF, les produits dangereux et les RX.
3. Méthode : table ronde pour savoir ce qui serait bien, puis maquette.

## N. Réponses d'Anand sur la proposition 5 de la Sécurité incendie (12 décembre 2026, 23 h 28)
- N.1 Lecture du scan de la feuille de tournée : « pas ici ». MIHA imprime la feuille ; qui scanne, qui lit et qui reporte reste
  hors de MIHA et hors de ce chantier. Aucun flux, aucun AI Builder.
- N.2 Les cinq défauts à cocher (Expiré, Percuté, Coup, Benor illisible, Cartouche illisible) sont bien ceux que le SIPP réencode : oui.
- N.3 Échelle de texte : « ça doit être lisible et propre à l'affichage ». Relevé : l'appli emploie Size 10 et 11 pour le corps
  (13,3 et 14,7 px, App.Formulas l.238 : px = Size × 4/3), 15, 18, 21 pour les titres. Les pixels des maquettes valent donc ceux
  de l'écran. Règle de codage : Size = px de maquette × 3/4 arrondi aux tailles déjà employées (13 px → 10, 15 → 11, 18 → 13,
  24 → 18, 28 → 21) ; jamais sous Size 9 (12 px) : les textes de 11 px des maquettes passent à Size 9.
- N.4 Icônes animées : « on fait 1 fois l'animation » : tracé, puis un seul tour de chaque mouvement, puis le dessin reste complet.
- N.5 « tu peux coder » : codage du module dans l'appli (lot INC-1), selon la méthode habituelle (deux tables en parallèle, revue
  croisée, arbitrage), collage dans Studio et enregistrement ; pas de publication sans décision d'Anand.
