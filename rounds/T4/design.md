# T4 — Siège design visuel / UI

**Direction : « feuille technique cotée »**. Chaque écran de travail devient une feuille : liste dense à gauche, fiche à droite, un libellé sur chaque filtre, et un seul signe graphique, le trait de cote chaud (sélection, chargement, échéance). Aucun autre ornement.

## 1. Diagnostic
- **03_inventaire_clair, barre de filtres (y 175–235)** : trois listes sans libellé ni invite, la quatrième coupée au bord droit ; bandeau `Marque` de 60 px qui ne porte rien.
- **03 / 03b, tableau** : 5 colonnes sur 15 (Pôle, Site, Bloc, Étage, BU) répètent le filtre sur chaque ligne ; en-têtes centrés, valeurs décalées (ligne `…/006` glissée de 12 px), « Hs » tronqué : débordement horizontal.
- **03 / 03b, bas (y 620–750)** : fiche réduite à 130 px à faire défiler, champs gris en lecture, carte « Hydraulique 0 éléments » accolée, icône agrandir posée sur le tableau.
- **04_extincteurs, liste et « Résumé »** : « Nok » en texte brut, dates vides, « jours restant » sans nombre, code concaténé `PO1-CHJ-A-N00-CHJ/A/00/004` ; encadré Résumé à bandeau = carte dans une carte.
- **05_documents, 02_recherche** : neuf filtres en 8–9 px sur deux rangées, nom de site répété et coupé sur chaque ligne, 60 % d'écran vide, ni aperçu ni indice ; en recherche, résultats sans en-têtes de colonnes.

## 2. Propositions
- **[P1] Gabarit « liste + fiche »** (Inventaire, Extincteurs, Documents) : barre de contexte libellée, liste 902 px, fiche 400 px. Contrôles : conteneurs, Dropdown/ComboBox, Text, Button modernes. Gain : 0 défilement horizontal à 1366 px, 15 lignes visibles au lieu de ~9, fiche lisible sans défiler. Coût L (correctifs R1–R5 inclus). Risque : refonte YAML d'écrans de 107–135 contrôles.
- **[P2] Colonnes jetonnées** : formules nommées `ColsISE`, `ColsExt`, `ColsDoc` (champ, libellé, largeur, alignement, largeur d'écran minimale) partagées par l'en-tête et la galerie ; colonnes de localisation retirées. Gain : alignement exact, −5 colonnes. Coût M, risque faible. La Table moderne (préversion) est écartée : ni jetons sombres ni Badge en cellule.
- **[P3] Repère de cote = sélection** : un SVG 8 × 36 (trait 2 px `Chaud`, deux attaches) pour la ligne active, l'indice courant et le rail du menu. Coût S.
- **[P4] Fiche à onglets** : TabList « Fiche · Éléments techniques (n) » ; lecture en texte, édition dans le même panneau via « Modifier ». Gain : un seul endroit pour lire et corriger. Coût M. Risque : couleurs de la TabList en sombre à vérifier après mise à jour.
- **[P5] Extincteurs lisibles** : Badge de statut, colonne Échéance calculée (« dans 43 j », « échu depuis 12 j »), TabList de statuts avec effectifs réels (remplace le Résumé), règle d'échéance SVG dans la fiche. Coût M. Risque : Badge limité aux `ThemeColor` Fluent ; repli pastille SVG `gPal` + Text.
- **[P6] Documents en trois colonnes** : localisation dans la barre, filtres documentaires empilés et libellés, liste sur deux lignes sans le site, aperçu et indices à droite. Coût M. Risque : aperçu `getpreview.ashx` (déjà utilisé).
- **[P7] Recherche** : champ 40 px, TabList par source avec effectifs, en-têtes de colonnes, clic → Inventaire positionné (`gCtx` + sélection). Coût S.
- **[P8] Menu** : rendu T3 conservé + bouton « Reprendre : CHJ › A › N00 » si `gCtx` est rempli. Coût S.
- **[P9] États sans boucle** : chargement = cote `Chaud` tracée une fois en 1,2 s + texte ; état vide = picto tracé + phrase d'action. Coût S.

## 3. Spécification de maquette
**Gabarit G (1366 × 768, unité 8)** : marges 24, gouttière 16 ; rayons 4 (champs, boutons) et 8 (liste, fiche) ; bordures 1 px `gPal.Trait` ; aucune ombre. Échelle Segoe UI : 24 / 18 / 15 / 13 / 11. Sombre : mêmes jetons, aucune couleur en dur, champs `gPal.Champ`.
- **En-tête E** (y 0–56) : V3 inchangé.
- **Barre de contexte B** (y 56–128) : Fill `gPal.Surface`, trait bas `Trait`. x 24 : titre 18 semibold `gPal.Encre` (Heading1, y 68), sous-ligne 11 `gPal.Encre2` (y 96) = effectif réel. x 320 : chaîne Pôle › Site › Bloc › Étage ; filtre = libellé 11 semibold `Encre2` (y 66) + Dropdown 32 px (y 84) ; largeurs 120 / 260 (ComboBox avec recherche) / 88 / 88 ; picto `suivant` 16 px `Encre2` entre deux (pas 32). Enfant désactivé (`gPal.Inactif`) tant que le parent est vide. Actions alignées à droite (fin x 1342) : Button « Subtle » 32 px, picto 20 + libellé 13.
- **Zone de travail** (y 144–744) : liste x 24, l 902 ; fiche x 942, l 400 ; Fill `Surface`, bordure `Trait`, rayon 8.
- **Tableau** : en-tête 36, Fill `gPal.Fond`, 11 semibold `Encre2`, unité dans l'en-tête ; lignes 36, 13 `Encre`, marge de cellule 12, nombres à droite, séparateur `Trait`. Survol `gPal.Voile` ; sélection `gPal.Selection` + repère de cote à x 0 + code semibold ; focus 2 px `gPal.Focus` intérieur.
- **Fiche** : tête 96 — code 18 semibold (y 16), nom 13 `Encre2` (y 44), cote SVG 360 × 12 `Chaud` (y 70) tracée en 240 ms à chaque sélection ; TabList 40 px, indicateur `Marque` ; corps défilant : intertitre 13 semibold + trait, paires libellé 11 semibold `Encre2` / valeur 13 `Encre`, deux colonnes de 172, pas 48 ; pied 64 : « Modifier » (secondaire) à droite ; en édition « Annuler » (subtle) + « Enregistrer » (primaire `Marque`, désactivé pendant l'écriture).
- **États** : vide = picto 48 `Encre2` tracé, titre 15 semibold, aide 13, centrés ; chargement = cote 2 px `Chaud` à y 127 ; erreur = bandeau 40 px en tête de liste, trait gauche 3 px `gPal.Danger`, texte 13 en `Live`.

**1. Menu** : rendu T3 inchangé. Ajout y 140 : Button subtle 32 « Reprendre : CHJ › A › N00 · Inventaire », visible si `gCtx.Etage` non vide ; tuiles décalées de 48.

**2. Inventaire** : G. Titre « Inventaire des locaux », sous-ligne « {n} locaux · CHJ/A/N00 » ; actions « Documents de l'étage », « Effacer ». Colonnes : Code 136 · N° 48 (droite) · Nom du local 212 · Service 176 · Type de local 152 · Surface m² 80 (droite) · Amiante 74 (Badge) ; dès 1600 px : + Périmètre m 80, HSP m 72, Type de sol 140. Onglet Fiche : sections Identification, Dimensions, Protection (toutes les colonnes HEL-ISE retirées du tableau). Onglet Éléments techniques : lignes 64, vignette 48 × 48 rayon 4 sur `Fond`, type 13 semibold, GMAO 11, « garantie jusqu'au … » 11, picto `lien` 20 → Launch.

**3. Extincteurs** : G. Actions « Envoyer la liste » (`mail`), « Effacer ». Haut de liste : TabList 44 px « Tous (n) · Nok (n) · Ok (n)… » (GroupBy réel). Colonnes : Statut 88 (Badge : Ok `Succes`, Nok `Danger`, autre contour `Encre2`) · Code 220 · Local 64 (droite) · Type 160 · Dernier contrôle 112 · Péremption 112 · Échéance 122 (≤ 60 j `gPal.Alerte` semibold, échu `Danger` semibold, vide « non renseignée » `Encre2`). Fiche : TabList « Photo · Benor », image 360 × 202 sur `Fond`, rayon 4, Fit ; sans photo : picto 32 + « Pas de photo » 11. Code 18 + Badge. Règle d'échéance SVG 360 × 28 : ligne 1,5 `Trait`, points 6 px `Marque` aux dates d'installation, de contrôle et de péremption, aujourd'hui = cote verticale 2 px `Chaud`, tracé 300 ms ; dessous trois colonnes de 120 (libellé 11 `Encre2`, date 13). Puis Type, Benor, Cartouche, État physique, Sous-catégorie, Commentaire (pleine largeur).

**4. Documents** : G. Facettes x 24, l 232, posées sur `gPal.Fond` sans cadre : Type de document, Discipline, Technique, Phase, Projet (libellé 11 + Dropdown 32, pas 64), puis « Effacer les filtres » (subtle). Liste x 272, l 598 : en-tête « Document · Indice » ; lignes 56 : l1 « Schéma · Sécurité – Évacuation » 13 semibold, l2 code sans le site 11 `Encre2` ; colonne droite 72 : Badge indice (contour `Marque`) + date 11. Fiche x 886, l 456 : titre 15 semibold (2 lignes max), code 11 ; TabList « Aperçu · Indices (n) · Vues (n) » ; aperçu 424 × 300 (A3) sur `Fond`, bordure `Trait`, Fit ; « Ouvrir le PDF » (primaire) + « Ouvrir toutes les vues » (secondaire). Indices : lignes 48, Badge lettre, date 13, description 11 ; indice courant marqué du repère de cote.

**5. Recherche** : E + B sans chaîne (« Rechercher par code »). TextInput 640 × 40, police 15, y 144, invite « Code d'un local ou d'un extincteur, ex. CHJ/A/N00/003 » ; aide 11 `Encre2` y 192 « 3 caractères minimum · codes qui commencent par la saisie ». TabList y 216 : « Locaux (n) · Extincteurs (n) · PRISME (n) ». Tableau y 264–744, l 1318 : Code 160 · Nom du local 340 · Service 300 · Type de local 220 · BU 140 · Surface m² 96 (droite) · picto `suivant` 48. Clic = Inventaire positionné. États : moins de 3 caractères → picto `recherche` 48 tracé ; aucun résultat → « Aucun code ne commence par « … » » 15 semibold.

**Mouvement** : tracés joués une fois (barre 320 ms décalés de 40 ms, sélection 240 ms, règle 300 ms, chargement 1,2 s) ; `gAnim` faux → statique ; 0 `infinite`. Nouveaux pictos : `photo`, `calendrier`, `plan`.

## 4. À ne pas faire
- Pas de Spinner ni de squelette clignotant : ce sont des boucles infinies.
- Pas de cadre, d'ombre ni de bandeau coloré dans la fiche : sections séparées par un trait, jamais de carte dans une carte.
- Pas de compteurs en vitrine en tête d'écran : un nombre n'apparaît que comme effectif d'un filtre ou d'un résultat.
