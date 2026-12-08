# T12, table B : « la fiabilité d'abord »

Annexes du dossier : `formules.md` (formules exactes A1 à A11), `emblemes.md` (cinq emblèmes, tracés SVG 24 × 24, garde), `emblemes.py` et ses rendus `garde_proposee.png`, `emblemes_planche.png`, `verif_style.py` (recette de style, lecture seule). Base lue : `miha.py` validé (commit `fada197`) et la copie de travail de 21 h 01, qui corrige déjà les divisions, `Existe?` et la galerie des tours.

## Compte rendu du débat

1. **La fiche complète : sur l'écran étage ou à part ?** Karim veut tout au même endroit. Jean : `Scr_Etage` a déjà 89 contrôles (budget 80) et quarante champs ne tiennent pas dans 360 px. **Tranché** : un écran `Scr_Local`, ouvert d'un clic sur la ligne, avec la liste de l'étage à gauche pour passer d'un local à l'autre. L'étage reçoit les Services. Karim accepte : « A +1 12 » mène droit à la fiche.
2. **Le journal.** Nadia : versions SharePoint et flux côté serveur. Hélène : « les versions disent qui et quoi, jamais pourquoi ». Jean refuse le flux, qui peut casser sans bruit. **Tranché** : une liste « MIHA - Journal des locaux » écrite par l'appli dans la même action, en ajout seul ; les 50 versions de HEL-ISE restent la preuve côté serveur ; un flux seulement si on constate des écritures hors appli.
3. **L'édition.** Karim : « je corrige une surface sans motif ». Hélène veut un motif partout. **Tranché** : un onglet à la fois, relecture Avant → Après toujours, motif choisi dans une liste avec valeur par défaut, précision écrite exigée seulement pour les champs de sécurité ; nom et service seulement par « Changer l'utilisation » (circuit Heloise).

Petits arbitrages : emblèmes d'une couleur plus l'accent chaud (Tom contre Karim : la forme suffit) ; fil d'Ariane par `LargeurTexte` plutôt que `HtmlText` (Jean contre Tom : pas de nouveau type de contrôle).

## Principes de la table
- **Une seule source** : `GeoCoupe` (coupe), `Emblemes`, une liste Python des champs ; le local courant se déduit de `gNav`, jamais stocké.
- **Géométrie fixe** : aucune galerie ne change de largeur ; ce qui s'ouvre est une couche de plus.
- **Écrire, c'est relire** : droits (`DataSourceInfo`), `Modified` inchangé, `IfError` par étape, cache corrigé, journal.
- Aucune division sans `Max(…, 1)` ; `verif_style.py` à zéro avant chaque collage.

## Les 19 remarques

### 1. Page de garde : logos
- **Diagnostic** : `garde_svg()` reprend les poubelles de Melina, multicolores et hors charte.
- **Solution** : l'idée de Melina, sigle au centre relié aux métiers. Cinq **nœuds circulaires** sur l'orbite de rayon 285 (de −60° à +60°), reliés par des rayons en pointillé : disque `#0B2C33`, contour `#5FD0CA`, emblème au trait `#E4EEEE` avec un seul détail chaud `#E39A4B`, nom dessous. Sigle sur disque plat `#009E99`, trait de cote chaud en tête, `#3DDBAE` remplacé par les jetons sombres. Détail : `emblemes.md`.
- **Test** : lancement, puis mode animation réduite.

### 2. Symbole du métier dans le bandeau
- **Diagnostic** : `entete()` n'en a pas.
- **Solution** : `P_imgMetier` (28 px, X 140) = `EmblemeSvg(gNav.Metier, "#FFFFFF", gPal.HxChaud)` (A1, A3), décoratif ; le même emblème sert au menu.
- **Test** : changer de métier depuis le menu : l'emblème suit sur les cinq écrans.

### 3. Menu élargi
- **Diagnostic** : la galerie passe de 56 à 232 px. Au collage, Studio a ramené les libellés dans le modèle replié.
- **Solution** (A4) : deux couches de largeur fixe : icônes 56 px toujours visibles ; galerie ouverte 232 px au premier plan (libellés 167 px, `Wrap false`) avec un voile transparent qui referme. Une galerie au lieu de deux par couche.
- **Test** : sur chaque écran, « Sécurité incendie » tient sur une ligne ; un clic hors du menu le referme.

### 4. Thème vert sombre
- **Diagnostic** :
  - `CoupeSvg` divise par `n` sans garde : l'erreur reparaît à chaque bascule de `gSombre`.
  - `gPal` est vide si l'aperçu part d'un autre écran que la garde.
  - La bascule est une icône sans libellé.
- **Solution** (A2) : divisions gardées (`Max(n, 1)`, fait en copie de travail) ; en tête de chaque `OnVisible` : `If(IsBlank(gPal.Fond), Set(gSombre, true); Set(gPal, PalSombre))` ; bouton libellé « Thème clair » / « Thème sombre » comme sur la planche T9 ; sombre par défaut.
- **Test** : dix bascules sur chaque écran, zéro bandeau rouge ; aperçu lancé depuis `Scr_Etage` : l'écran est déjà en sombre.

### 5. Silhouettes et coupe des grands sites
- **Diagnostic** : silhouettes à échelle fixe (8 px par niveau), sous-sols coupés par des traits « de terre » pleine largeur ; coupe figée à 36 px par niveau, tours dans une galerie enroulée (`WrapCount`).
- **Solution** (A6) : `GeoCoupe` calcule une fois par site largeur `P`, hauteur `R ≤ 64` et centrage, pour le dessin et les zones cliquables ; tours en galerie horizontale ; silhouettes ajustées à la tuile (`w ≤ 40`, `h ≤ 14`), niveaux des sous-sols bloc par bloc ; étage choisi en contour chaud ; sites sans bloc en colonne compacte.
- **Test** : Jolimont, 23 libellés sous leurs tours ; Les Buissonnets (3 blocs) centrés ; Pôle 7, 55 noms, aucune carte vide.

### 6. Changer de métier avec un site choisi
- **Solution** (A5) : sur la coupe, l'étage et le local, un dialogue (voile, panneau, emblème visé) à trois boutons classiques : « Rester sur Bloc A · N00 », « Choisir un autre site », « Annuler ». Sans site choisi, le métier change directement. « Rester » sur la coupe ne navigue pas (les formules lisent `gNav.Metier`).
- **Risque** : le focus clavier n'est pas piégé dans le dialogue.
- **Test** : aller de Locaux à Incendie depuis `CHJ/A/N00`, puis depuis la coupe.

### 7. Toutes les informations du local
- **Diagnostic** : 6 champs, dont « Dans l'inventaire » toujours faux, parce que `Existe?` est un texte « Oui » ou « Non ».
- **Solution** : `Scr_Local` (A8) : en-tête (code, « 004 · sas ascenseur », service, QR), repères (incendie, électrique, amiante, RX, produit dangereux), vignette du plan, onglets Identité, Surfaces et usage, Technique, Sécurité, Projet, Influences externes, Historique, chacun avec « remplis/total ». Vide = « à compléter » en encre 2 (l'échantillon de 1 028 locaux est surtout vide : c'est une information). Aucune requête : `colLocaux` a les lignes entières.
- **Test** : `CHJ/A/N00/003` montre Incendie 90, G2, Ascenseur, Carrelage.

### 8. Carte des influences externes
- **Solution** : onglet « Influences externes » (A8) : `HEL-ISE_Influences_Externes` (34) et référentiel RGIE (68) lus une fois ; une puce par famille (code, famille, valeur), marque chaude hors valeur normale, résumé « n hors valeur normale sur 17 ». Lecture seule.
- **Risque** : seuls 001 et 002 en ont, et ce sont des locaux d'essai. Au-delà de 2 000 lignes, il faudra un filtre délégué.
- **Test** : 001 montre 17 familles, toutes normales ; 003 affiche « aucune encodée ».

### 9. « Pour les locaux, aucun constat »
- **Lecture retenue** : le constat appartient à Entretien (liste « Remarques Entretien », hors site masterplan).
- **Solution** : le bouton « Noter un constat » disparaît du module Locaux.
- **Risque** : Anand voulait peut-être *afficher* les constats. On garde alors un onglet réservé, branché plus tard sur la source Entretien.

### 10. Modifier les informations
- **Solution** (A9) : « Modifier cet onglet » (texte, nombre, liste issue de `Choices`, oui/non) → « Relire » (seuls les changements) → « Écrire n changements dans HEL-ISE ». Relecture de la ligne avant écriture : si `Modified` a bougé, arrêt « Modifié par X à hh:mm » ; `Patch` sous `IfError`, cache, journal. Bouton grisé sans droit (`DataSourceInfo(…EditPermission)`). Code, bloc, étage, numéro, BU non modifiables (extincteurs, influences, PRISME s'y rattachent).
- **Test** : local d'essai avec l'accord d'Anand, jamais TETRIS ; écriture concurrente depuis une deuxième session ; « 41.2 » et « 41,2 » donnent 41,2.

### 11. Modifier l'utilisation des locaux
- **Diagnostic** : c'est le circuit Heloise de V2 (nom et service). Depuis la demande 0012, V2 n'écrit plus ses détails : c'est signalé, on n'y touche pas.
- **Solution** (A10) : écran `Scr_Utilisation`, depuis un local ou plusieurs cochés sur l'étage ; Avant → Après par ligne, service choisi parmi ceux du site (pas de variantes d'orthographe), raison, dossier ; écritures : demande (numéro tiré de l'ID, préfixe M, fini `CountRows + 1`), puis chaque local, son détail, le journal ; résultat ligne par ligne ; mail « changement appliqué ».
- **Risque** : échec à mi-parcours, visible ligne par ligne, jamais annoncé comme réussi.
- **Test** : deux locaux d'essai ; `Room Change Request` et `Details` remplis, V2 toujours lisible.

### 12. Plan d'architecture du dernier indice (PRISME)
- **Solution** (A8) : PRISME « Est le dernier = Oui » (288 des 294 documents) lu une fois ; pour l'étage, ARC-PAR sinon ARC-SER, le plus récent ; vignette `Thumbnail.Large` sur l'étage et la fiche, « indice B · 22/04/2014 », ouverture `Launch('Link to item')` ; sinon message clair.
- **Test** : tous les étages du bloc A de Jolimont ont une vignette ; un étage de Kennedy affiche « pas de plan ».

### 13. Recherche plus simple
- **Solution** (A7) : fonction pure `Cible(saisie, gNav)` : « A +1 » = bloc A, N01 ; « A -1 » ou « A S-1 » = S-1 ; « A/01/12 » = local 012 ; « 12 » = local 012 de l'étage ouvert ; le code complet marche toujours. Sous le champ, un indice dit l'interprétation avant Entrée (« Entrée : Bloc A · N01 · local 012 ») ou l'erreur (« le bloc G va de S-3 à N06 »). Le métier n'est plus forcé à Locaux.
- **Risque** : les expressions régulières de Power Fx (groupes nommés acceptés).
- **Test** : 15 saisies de la grille A7 dans une étiquette d'essai.

### 14. Journal des modifications
- **Solution** : liste « MIHA - Journal des locaux » : une ligne par champ changé (code, ID, champ, avant, après, motif, catégorie, demande, lot) ; auteur et date = Créé par et Créé de SharePoint, non saisissables. L'onglet Historique fusionne journal et détails Heloise de V2.
- **Risque** : HEL-ISE est écrite mais le journal échoue. Le message le dit et « Réécrire le journal » rejoue les lignes en attente.
- **Test** : couper le droit d'ajout sur le journal et vérifier le message.

### 15. Fil d'Ariane, espaces inégaux
- **Diagnostic** : `Len × 8,4` donne 140 px pour « Pôle hospitalier » qui en occupe ≈ 100.
- **Solution** (A3) : `LargeurTexte` (définie en copie de travail, encore inutilisée : 13 largeurs relevées par `verif_style`) ; 8 px de chaque côté de la cote ; clic porté par des rectangles transparents.
- **Test** : capture des quatre segments de l'étage ; écarts égaux à ±3 px.

### 16. Garder le style sur les nouveaux écrans
- **Solution** : `Scr_Local` et `Scr_Utilisation` générés uniquement par les aides de `miha.py` (`entete`, `rail`, `statut`, `bouton`, `lbl`, `pn`, `dialogue`) ; `verif_style.py` (à copier dans `tools/`) bloque couleur en dur, emoji, `Radius` sur rectangle, cible sans `AccessibleLabel` ou hors tabulation, `Len × 8,4`, `Heading1` absent.
- **Test** : zéro constat bloquant avant collage.

### 17. Chaque pôle, chaque écran
Recette dans les deux thèmes, avec les sites tirés des données :

| Pôle | Sites à tester | Attendu |
|---|---|---|
| PO1 | CHJ (23 blocs), KEN (13), HDN (1) | coupe alignée et centrée |
| PO2 | BUI (3 blocs), VIS (1), CHA | CHA existe deux fois et partage les mêmes Business Units : avertissement « code partagé », pas de coupe fausse sans le dire |
| PO3 | CAN, NIV (1 étage) | silhouette lisible |
| PO4 | ESP (4 blocs) | CDS dans la colonne sans bloc |
| PO5 | REG, PER | PER : un seul niveau |
| PO6, PO7, HEL | aucun bloc | colonne seule, message clair |

### 18. « Préparation locaux » devient Services
- **Diagnostic** : le filtre `k = "locaux" || …` dédouble la tuile.
- **Solution** (A11) : tuiles Locaux, Services, plus le métier s'il n'est pas Locaux ; sur l'étage, l'ancien panneau fiche devient « Services de l'étage » : locaux, m², part de l'étage en barre, « n sans surface » ; un clic filtre la liste.
- **Test** : `CHJ/A/N00` : la somme des m² des services égale le pied de liste.

### 19. Déboguer
`verif_style.py` sur `v4/screens` (21 h 01) relève : 37 textes sous la taille 11 (minimum C.3) ; 13 libellés cliquables sans rôle de bouton ; 2 couleurs en dur ; 13 largeurs `Len × 8,4` ; `Scr_Etage` à 89 contrôles ; pas de `Heading1` sur la garde. Corrections : taille 11 (sauf libellés de blocs), rectangles cliquables, `gPal`, `Heading1` transparent « MIHA » sur la garde. Puis vérificateur d'application de Studio (zéro erreur) et Monitor pendant la recette du point 17.

## Ordre de mise en œuvre
Chaque étape est enregistrée dans une version nommée, jamais publiée.
0. Version « avant-T12 ». Créer la liste du journal.
1. Correctifs sûrs : divisions, `Existe?`, initialisation de `gPal`, tuiles de la coupe, couleurs, tailles.
2. Socle : `Emblemes`, `GeoCoupe`, `Cible`, `CleLocal`, en-tête (emblème, fil, thème, recherche).
3. Menu en deux couches et dialogue du métier.
4. Garde.
5. Silhouettes, coupe, colonne des sites sans bloc.
6. Étage : Services, plan PRISME, retrait du constat.
7. `Scr_Local` en lecture : onglets, influences, historique.
8. Édition et journal.
9. `Scr_Utilisation`.
10. Recette par pôle, vérificateur d'application, Monitor.

## Changements SharePoint (exhaustifs)
1. **Création de la liste `MIHA - Journal des locaux`** (site masterplan). C'est le seul changement de schéma.

   | Colonne | Type | Index | Rôle |
   |---|---|---|---|
   | `Title` | texte | oui | code du local, recherche par `StartsWith` |
   | `LocalID` | nombre, 0 décimale | oui | ID HEL-ISE, filtre délégué de l'historique |
   | `Champ` | texte 255 | | |
   | `Avant` | texte 255 | | |
   | `Apres` | texte 255 | | |
   | `Motif` | texte 255 | | |
   | `Categorie` | choix : Correction, Utilisation, Sécurité | | |
   | `Demande` | texte | | numéro Heloise |
   | `Lot` | texte | | une écriture |
   | `Créé` | système | oui | « derniers changements » |

   - Historique des versions activé.
   - L'héritage des autorisations est cassé **sur cette seule liste** : les membres reçoivent un niveau personnalisé « Lecture + Ajouter des éléments », sans modifier ni supprimer ; les propriétaires gardent le contrôle total.
   - Réversible : rétablir l'héritage, supprimer le niveau, exporter puis supprimer la liste.
2. **HEL-ISE** : aucun changement de schéma, versions laissées à 50. Les écritures passent par la fiche ; les données d'essai (001 « test », 001.1, 002 « TEST ») sont signalées et non supprimées.
3. **Heloise - Room Change Request et Details** : aucun changement de schéma ; on ajoute seulement des lignes, au format de V2.
4. **Influences, référentiel RGIE, PRISME, Liste des projets** : lecture seule.

**Question pour Anand** : peut-on écrire sur les locaux d'essai 001 et 002 de `CHJ/A/N00` pour la recette des points 10, 11 et 14 ?
