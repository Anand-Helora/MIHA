# T20, table A — Module Projets, lot 1 : garde à 6 nœuds, menus, Scr_Projets, Scr_ProjParam

Table A, 9 décembre 2026. Livré dans `rounds/T20/A/` seulement ; `tools/` et `v8/` ne sont pas modifiés (l'essai le vérifie
par empreinte avant et après). Rien n'est collé dans Studio, rien n'est publié.

## Profils ECC appliqués

**code-architect** (`/home/claude/ecc/repo/agents/code-architect.md`), appliqué dans cet ordre :
1. *Analyse des motifs existants* : chaîne du générateur (`miha_t13` → optim T14 → IfError → t15_c → t15 → t16 → `bloc |-`),
   post-traitements exacts avec `assert` (`optim.rep`, `t16.remplace_prop`), émission par `miha.emit_screen` (nettoyage des
   propriétés refusées, `_premier_plan` qui remonte les surfaces de clic), voile de chargement de T13 C (`chargement.installe`),
   paramètres partagés du générateur (`METIERS`, `EMBLEMES`, `garde_svg`, `noeuds_garde`, `rail`, `choix_metier`).
2. *Architecture la plus simple qui tienne dans ces motifs* : ce qui est un paramètre partagé (menus, emblèmes, garde, rail) est
   changé **à la source** par `patch_tools.py` (une seule vérité : les rails de 10 écrans, la garde et App.Formulas suivent) ; ce qui est propre
   au module vit dans `t20_a.py` (deux écrans, un bloc App.Formulas). Aucune abstraction nouvelle hors de ce besoin : trois aides
   locales (`entete_module`, `rail_module`, `lien`), réutilisables au lot 2.
3. *Plan d'exécution* : fichiers, interfaces, flux de données et ordre de construction : §2 et §8.

**a11y-architect** (`/home/claude/ecc/repo/agents/a11y-architect.md`) : plateforme Power Apps canevas (rendu web) ; arbre
d'accessibilité et ordre du focus décrits pour chaque écran (§5) ; correspondance WCAG 2.2 AA (§5.4) ; deux décisions écrites
au format ADR (§5.5) : bouton plein contrasté dans les deux thèmes, liens texte avec une vraie surface de focus. L'essai vérifie
libellés, ordre de tabulation, focus visible, cibles de 24 px, titres, contrastes mesurés et textes sans débordement.

## 1. Ce qui est livré

| Fichier | Rôle |
|---|---|
| `patch_tools.py` | 9 remplacements exacts (assert sur le nombre d'occurrences) dans `tools/miha.py` (1) et `tools/miha_t12.py` (8). `installe()` les applique en mémoire ; `--ecrire` (pour l'arbitre seulement) réécrit les deux fichiers. |
| `t20_a.py` | `formules(en)`, `ecran(nom, yaml)`, `nouveaux()` selon le contrat T16. |
| `generation_a.py` | Chaîne de génération en mémoire, dans un processus neuf : `base` (= v8), `outils`, `t20` (+ variante des noms de colonnes). C'est aussi le modèle de `tools/miha_t20.py`. |
| `essai_a.py` | 15 groupes de vérifications ; finit par « Résultat : OK ». `--liste` imprime, pour l'arbitre, les propriétés à remplacer dans Studio (syntaxe française). |
| `fxmini.py` | Interprète partiel de Power Fx : l'essai et les maquettes **évaluent les formules du YAML et les UDF d'App.Formulas** au lieu de les recopier en Python. |
| `rendu_a.py` | Simulation des écrans (états, saisies, échec d'écriture) et maquettes SVG/PNG dessinées à partir du YAML généré (Chrome). |
| `m1_…` à `m10_….png/.svg` | Dix maquettes regardées (§7). |

Résultat de `python3 -B rounds/T20/A/essai_a.py` : **« Résultat : OK »** ; la régénération sans T20 redonne exactement `v8/`
(App.Formulas en et fr, 14 écrans). Trois mutations volontaires (cible de navigation inexistante, seuil de validation faussé,
`Reset` oublié après un échec) sont toutes détectées.

## 2. Architecture

### Décisions
- **D1. Menus, emblèmes, garde et rail changés à la source** (`patch_tools.py`). Un post-traitement aurait dû réécrire 20 galeries
  de rail et recopier `garde_svg` (50 lignes, comme `rounds/T17/C/garde6.py`). `t20_a.formules()` et `t20_a.ecran()` **vérifient**
  l'état patché (assert) au lieu de le refaire : appliquer `t20_a` sans le patch échoue tout de suite.
- **D2. Projets ne change que `gNav.Metier`.** Rail (réduit et ouvert), garde (clic et avance automatique) et `Scr_Projets.OnVisible`
  posent `Patch(gNav, {Metier: "projets"})` ; site, bloc, étage et local restent. Les filtres du module iront dans `gProj` (lot 2).
- **D3. Sortie du module** : depuis Scr_Projets ou Scr_ProjParam, un métier patrimonial ouvre la coupe du site gardé (`Scr_Coupe`)
  ou, sans site, le choix du pôle (`Scr_Pole`). Sans cela, le rail commun changerait le métier en restant sur l'écran Projets.
  « Aller à » (en-tête commun) repasse au métier Locaux depuis le module (sinon la coupe s'ouvrirait sur le métier Projets).
- **D4. Une seule lecture, une seule écriture.** `Filter('MIHA - Paramètres', Module.Value = "Projets")` (délégable) à l'ouverture
  de Scr_ProjParam ; `Patch('MIHA - Paramètres', LookUp(…, ID = r.ID), {Valeur: v})` par ligne. Aucune lecture de « Liste des
  projets ». Les mises à jour locales passent par `UpdateIf(colPrm, …)` : tout `Patch` des deux écrans vise la liste (ou `gNav`).
- **D5. Noms de colonnes à un seul endroit** (`t20_a.COL`) : seules la lecture (deux copies identiques) et l'écriture (`Valeur`)
  citent la liste. Variante prête et vérifiée : `COL_VARIANTE` (`'Clé'`, `ValeurParDefaut`, `TypeValeur`, `Unite`).
- **D6. Conversions dans des UDF** (App.Formulas) : stockage `0.10` (point) ↔ affichage « 10 », validation, égalité numérique,
  texte lisible avec unité. Testables (21 cas dans l'essai) et réutilisables par le lot 2 (`gParamProjets`).
- **D7. Libellés lisibles dans App.Formulas** (`ParamLibelles`) : la liste n'a pas de colonne libellé. Une clé inconnue s'affiche
  sans le préfixe « Projets. » (rien ne disparaît) ; la clé exacte reste dans l'info-bulle du libellé.

### Fichiers à modifier (par l'arbitre)
| Fichier | Changement |
|---|---|
| `tools/miha.py` | `METIERS` : `('projets', 'Projets', 'pilotage', 'Projets du groupe : paramètres du module ; pilotage, atlas, planning et file de travail au lot 2.', False, True, 1)` après Environnement → Projets ordre 6, Documents et BIM 7, Éléments 8. L'icône de repli `pilotage` n'est jamais affichée (`IcoMetier` lit d'abord `Emblemes`). |
| `tools/miha_t12.py` | `EMBLEMES` + grue `M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5`, charge `M15 11.5h4V15h-4z` ; angle `-75 + i * 30` (garde et boutons) ; points chauds `[.58, .38, .30, .30, .46, .50]` ; bouton Projets de la garde → `Scr_Projets` ; avance automatique : `If(gNav.Metier = "projets", Navigate(Scr_Projets, …), Navigate(Scr_Pole, …))` (2 endroits) ; rail : `ThisItem.Ordre = 7` (2), galeries `384` ; `choix_metier` : branche `ThisItem.Cle = "projets"` en tête. |
| `tools/miha_t20.py` (nouveau) | Comme `generation_a.genere('t20')` sans le patch en mémoire : `t20.formules(…)` après `T16.formules`, `t20.ecran(nom, …)` après `resume_unique`, `t20.nouveaux()` après `T16.nouveaux()`, puis `bloc`. Écrit `v9/`. |

### Flux de données
`'MIHA - Paramètres'` → (OnVisible ou Relire/Réessayer : `prm_btnCharger`) → `colPrm` (une ligne par réglage : ID, Cle, Lib, Ordre,
Typ, Ed, Opts, Val, Def, Vide, Unite, Groupe, Modif, Desc, Quand, Par, Aff, Saisie, Msg, Err) et `colPrmGr` (Groupe, N, Fixes, O)
→ galeries. Saisie : `prm_txtValeur.Text` (texte, pourcentage, nombre) ou `colPrm.Saisie` (bascule, liste) → Enregistrer :
`ParamSto` → `Patch` → la ligne de `colPrm` reprend la valeur renvoyée par SharePoint (Valeur, Modifié, Modifié par).
Droit : `gPrmEdit = IfError(DataSourceInfo('MIHA - Paramètres', DataSourceInfo.EditPermission), false)` (en cas de doute,
lecture seule). Variables : `gPrmEtat` ("" lecture, "lu", "erreur"), `gPrmErr`, `gPrmQuand`, `gPrmEdit`, `locPrmGroupe`
(noms vérifiés libres ; aucune variable n'est à la fois globale et de contexte).

## 3. Garde et menus
- **Garde** : 6 nœuds de −75° à +75° par pas de 30°, Projets en dernier. Boutons 88 × 112 (x, y) : Locaux (899, 68),
  Sécurité incendie (1027, 141), Entretien (1100, 269), Maintenance (1100, 417), Environnement (1027, 545), **Projets (899, 618)**,
  centre (943, 658). Pas de coche. `GardeImg` est **identique octet pour octet** à `rounds/T17/C/garde_6_noeuds_pas30.svg`.
  Libellé accessible du nouveau bouton : « Projets : ouvrir le module Projets ». Clic : `Set(gNav, Patch(gNav, {Metier: "projets"}))`
  puis `Scr_Projets` si les trois listes sont lues ; un clic pendant le chargement est suivi par l'avance automatique.
- **Rail** (10 écrans à rail + les 2 nouveaux) : 8 entrées, séparateur au-dessus de Documents et BIM (ordre 7), galeries de
  120 à 504. Projets : pas de pastille « en préparation » (`Pret: true`), libellé accessible « Projets » ou « Projets, métier actuel ».
  Sur Scr_ProjParam, l'entrée Projets ramène à l'accueil du module ; sur Scr_Projets, elle ne fait rien (comme Locaux sur Locaux).
- **Emblème courant** : vérifié dans tous les écrans. Seuls l'en-tête (`{P}_imgMetier`), le rail et le dialogue lisent le métier
  courant, tous par `IcoMetier` (Emblemes d'abord). `gNav.Metier = "projets"` n'existe que sur les deux écrans du module :
  tout chemin qui en sort repose un autre métier (rail, garde, résultats de recherche, « Aller à »). Le dialogue « Rester sur cette
  BU » n'est jamais proposé pour Projets (la branche Projets précède celle du dialogue).

## 4. Écrans

### 4.1 Scr_Projets (81 contrôles, dont en-tête, rail, message et voile communs) — maquettes m2, m3
| Contrôle | x, y, l, h | Contenu exact |
|---|---|---|
| En-tête | 0, 0, 1366, 56 | emblème grue, fil « Projets » |
| `prj_lblTitre` (titre 1) | 72, 62, 600, 36 | « Projets » (21, semi-gras) |
| `prj_lblSous` | 72, 98, 700, 22 | « Module en construction · lot 1 : accès au module, menus et paramètres » |
| `prj_rectLot`, `prj_lblLot` | 843, 82, 8, 8 ; 857, 68, 90, 36 | pastille chaude, « Vues au lot 2 » |
| `prj_rectVues` + 4 étiquettes | 953, 68, 345, 36 (pointillé `TraitFort`) | « Pilotage » (81) · « Atlas » (62) · « Planning » (84) · « File de travail » (118), en `Encre2` ; **rien de cliquable ni de focalisable** |
| `prj_btnParam` + `prj_imgParam` | 1314, 68, 36, 36 ; icône 1322, 76, 20, 20 | icône réglages `x_reglages` ; libellé accessible « Paramètres du module Projets », info-bulle « Paramètres du module » |
| `prj_rectLieuBord` | 56, 128, 1310, 1 | filet |
| `prj_lblPretT` (titre 2) | 72, 156, 400, 24 | « Disponible dans ce lot » |
| palette (`prj_fondTParam`, `…btnTParam`) | 72, 188, 460, 96 | dessin des palettes de Scr_Local : icône 28 (88, 200), « Paramètres du module » (130, 196), résumé (130, 218, 378, 64) « Points d'attention, suivi et planning, journal, export. » / « Liste « MIHA - Paramètres », lecture pour tous. », chevron (506, 228) |
| `prj_lblLot2T` (titre 2) | 72, 316, 400, 24 | « Au lot 2 » |
| `prj_lblLot2` | 72, 344, 640, 48 | « Pilotage par hôpital, Atlas, Planning et File de travail. Tant que ces vues ne sont pas construites et vérifiées, le module n'affiche aucun montant. » |
| message d'état | 814, 128, 520, 56 | `gMsg` (ex. « Documents et BIM s'ouvrira directement… En préparation. ») |

Aucune lecture : pas d'état de chargement ni d'erreur. `OnVisible` : thème, menu refermé, métier Projets. Aucun chiffre.

### 4.2 Scr_ProjParam (125 contrôles) — maquettes m4 à m10
| Zone | x, y, l, h | Contenu |
|---|---|---|
| Retour | 72, 72, `LargeurTexte("Projets") + 54`, 40 | « ← Projets » → Scr_Projets (modèle de Scr_Historique) |
| Titre 1 | après le retour + 20, 62, 700, 36 | « Paramètres du module Projets » |
| Sous-titre (`Live` poli) | id., 98, 860, 22 | « 10 réglages · tous à leur valeur par défaut » / « … · 1 diffère de sa valeur par défaut » / « … · n diffèrent de leur valeur par défaut », suivi de « · lecture seule » sans droit ; avant lecture : « Liste « MIHA - Paramètres » du site masterplan » |
| Groupes (`prm_galGr`) | 72, 144, 236, n × 44 | nom (16, 176 px) et nombre (196, 28 px, droite) ; choisi : fond `Actif`, barre chaude 3 px, semi-gras. Ordre fixe : Points d'attention 4, Suivi et planning 3, Journal 2, Calculs, Export 1 (un groupe sans ligne n'est pas montré ; un groupe inconnu va à la fin, « Autres » si vide). |
| Panneau central | 324, 144, 660, 608 | titre 2 = groupe (344, 156) ; « 4 réglages · 1 règle fixe » (344, 180) ; à droite (728…964, 156) pastille chaude + « n modification(s) non enregistrée(s) » |
| Réglages (`prm_galReglages`) | 325, 204, 658, 544, ligne de 128 | voir ci-dessous ; défilement au-delà de 4 lignes |
| Qui, où, quand | 1000, 144, 350, 608 | titre 2 « Qui, où, quand » puis sections (légende 10 semi-gras, texte 10) |

**Ligne de réglage** (coordonnées dans la ligne) : libellé lisible, titre 3 (20, 12, 420, 24 ; info-bulle « libellé (clé) ») ;
description de la liste (20, 38, 420, 38 ; deux lignes au plus, « … » au-delà, texte entier en info-bulle) ; « Modifié le
jj/mm/aaaa à hh:mm par Nom » (20, 78, 336, 22) ; lien « Historique » (360, 77, 76, 24) ; message de la ligne (20, 104, 618, 20,
`Live` poli). Colonne droite (452…646) : éditeur (y 12, h 36), « par défaut : 10 % » ou cadenas + « règle fixe » (y 52),
actions (y 76, h 26).

| Type | Administrateur | Lecture seule |
|---|---|---|
| Pourcentage | champ 110 px + « % » ; saisie « 10 », « 12,5 » ou « 12.5 » | « 10 % » (13 semi-gras) |
| Nombre | champ 110 px + unité (« jours », « mois ») ; vide affiché « désactivé » si le défaut est vide | « 12 mois », « désactivé » |
| Oui/Non | bascule `BasculeSvg` 52 × 36 (zone de clic) + « Oui »/« Non » écrit ; Oui ↔ Non (vide seulement si le défaut est vide) | « Oui » |
| Choix | liste déroulante (options de `ParamLibelles.opts`, ex. « Demandé ; Désactivé ») | « Demandé » |
| Texte | champ 194 px | « non renseigné » si vide |
| Règle fixe (Modifiable = Non) | valeur + cadenas « règle fixe », aucun éditeur | idem |

Actions d'une ligne (administrateur, réglage modifiable) : **Enregistrer** (452, 76, 104, 26, plein) si la saisie diffère de la
valeur et est valide ; **Annuler** (564, 76, 82, 26) si la saisie diffère ; **Rétablir la valeur par défaut** (452, 76, 194, 26)
si rien n'est saisi et que la valeur diffère du défaut (remet le défaut dans le champ ; on enregistre ensuite). Sans droit :
aucun éditeur ni bouton (absents, pas grisés).

**Validation** (`ParamErreur`, message dans la ligne, bordure `Danger` 2 px, erreur ajoutée au libellé accessible du champ) :
« Une valeur est attendue : ce réglage ne peut pas être vide. » (vide permis seulement si le défaut est vide : SuiviAncienJours,
AdresseMIHA) ; « Pourcentage attendu : un nombre de 0 à 100, deux décimales au plus. » ; « Pourcentage attendu entre 0 et 100. » ;
« Nombre entier attendu, 0 ou plus. » ; « 255 caractères au plus. ». Stockage : pourcentage `Text(n / 100, "0.00##", "en-US")`
(10 → `0.10`, 12,5 → `0.125`), nombre `Text(n, "0", "en-US")`. Égalité numérique : « 0,00 » ne modifie pas `0`.

**Panneau « Qui, où, quand »** (textes exacts) :
- Votre accès : « Modification permise : vous avez le droit de modifier la liste « MIHA - Paramètres ». » / « Lecture seule : seuls
  les administrateurs du module peuvent modifier ces réglages. »
- Administrateurs prévus : « La Top direction, le directeur financier, le chef du bureau d'études et Anand Reckem. »
- Aujourd'hui (administrateur seulement) : « Les groupes SharePoint du module ne sont pas encore créés : toute personne qui peut
  modifier le site masterplan peut modifier ces réglages. »
- Stockage : « Liste SharePoint « MIHA - Paramètres » du site masterplan, une ligne par réglage. »
- Historique : « SharePoint garde chaque version (qui, quand, valeur) : lien « Historique » sous chaque réglage. » (sans GUID :
  « … : ouvrez la liste, puis l'historique des versions de la ligne. »)
- Effet aujourd'hui : « Aucun écran ne lit encore ces valeurs : pilotage, planning, vue projet et classeur exporté les liront au lot 2. »
- Pied : « Lue le 09/12/2026 à 21:30 » (ou « Lecture en cours… », « Dernière lecture impossible ») et lien « Relire ».

**Historique** : `Launch(ParamListe.Site & "/_layouts/15/Versions.aspx?list=%7B" & ParamListe.Id & "%7D&ID=" & ThisItem.ID)`,
soit `https://helorabe.sharepoint.com/sites/masterplan/_layouts/15/Versions.aspx?list=%7B<GUID de la liste>%7D&ID=<ID>`.
`ParamListe.Id` est vide dans ce lot (GUID non relevé : pas d'accès SharePoint pendant la table) : le lien est **masqué** tant
qu'il est vide, et le panneau dit où trouver l'historique.

### 4.3 États de Scr_ProjParam
| État | Ce qui s'affiche | Maquette |
|---|---|---|
| Lecture en cours | voile de T13 C « Lecture des paramètres… » après 0,25 s ; panneau central « Lecture des paramètres… » | m10 |
| Lu | groupes, réglages, sous-titre | m4, m5 |
| Liste sans ligne Projets | « Aucun réglage pour le module Projets » / « La liste « MIHA - Paramètres » ne contient aucune ligne dont la colonne Module vaut « Projets ». » | m9 |
| Lecture impossible | « Lecture impossible » (Danger) / « La liste « MIHA - Paramètres » n'a pas pu être lue. Vérifiez la connexion, puis réessayez. Détail : <message> » ; bouton « Réessayer » (594, 410, 120, 36) | m8 |
| Saisie invalide | message dans la ligne, bordure Danger, pas d'Enregistrer, Annuler | m4 |
| Enregistré | « Enregistré à 21:30 : 6 mois. » dans la ligne ; « Modifié le … par … » mis à jour ; « Rétablir » proposé | m5 |
| Échec d'écriture | valeur précédente remise dans le champ (et dans la liste déroulante) ; ligne : « Échec de l'enregistrement : valeur précédente rétablie (Demandé). Détail : <message> » ; message d'état (814, 72) : « <libellé> : échec de l'enregistrement. <message SharePoint> » (deux lignes au plus) | m7 |
| Lecture seule | mêmes valeurs, aucun contrôle d'édition, section « Aujourd'hui » masquée, sous-titre « · lecture seule » | m6 |

## 5. Accessibilité (a11y-architect)

### 5.1 Arbre d'accessibilité (ce que lit un lecteur d'écran)
- Scr_Projets : titre 1 « Projets » ; texte « Vues au lot 2 », « Pilotage », « Atlas », « Planning », « File de travail » (texte, pas de
  bouton) ; bouton « Paramètres du module Projets » ; titre 2 « Disponible dans ce lot » ; bouton « Paramètres du module : Points
  d'attention, suivi et planning, journal, export. Liste « MIHA - Paramètres », lecture pour tous. Ouvrir » ; titre 2 « Au lot 2 ».
- Scr_ProjParam : bouton « Revenir à l'accueil du module Projets » ; titre 1 ; liste « Groupes de réglages » (boutons « Points
  d'attention, 4 réglages, affiché ») ; titre 2 du groupe ; liste « Réglages du groupe … » ; par ligne : titre 3 (libellé), champ
  « Estimation revue au-delà du budget : seuil, en % » (+ « . Erreur : … » si invalide), bascule « … : Oui. Changer », liste
  déroulante nommée par le libellé, boutons « Enregistrer <libellé> : 15 % », « Annuler la saisie de <libellé> et revenir à 10 % »,
  « Rétablir la valeur par défaut de <libellé> : 10 % », « Historique des modifications de <libellé>, page SharePoint ».
  Annonces polies : sous-titre, message de la ligne, état de lecture, nombre de modifications non enregistrées, message d'état.

### 5.2 Ordre du focus
En-tête (marque, fil, Aller à, thème) → rail → Retour « Projets » → message d'état (Fermer) → groupes → pour chaque ligne :
éditeur, Enregistrer, Annuler ou Rétablir, Historique (Y des actions 76 < Y de l'historique 77 : l'ordre visuel de Power Apps
donne bien éditeur puis actions) → Réessayer → Relire. Scr_Projets : en-tête → rail → Paramètres (icône) → palette.

### 5.3 Contrastes mesurés (sombre / clair)
Encre sur Surface 13,10 / 15,08 ; Encre2 sur Surface 7,47 / 6,58 ; liens AccentTexte 8,38 / 5,20 ; Danger 6,26 / 6,54 ;
texte du bouton Enregistrer 9,52 / 5,20 ; focus sur Surface 8,38 / 10,65 ; bord des champs 3,44 / 6,58 ; pastilles chaudes
(non textuelles) 6,63 / 4,42. Barre des vues en pointillé `TraitFort` : composant inactif (exempté par 1.4.11).

### 5.4 Correspondance WCAG 2.2 AA
1.3.1 titres 1, 2 et 3, listes nommées ; 1.4.1 la couleur ne porte jamais seule l'état (« Oui »/« Non » écrits, « règle fixe »
écrit, erreur écrite) ; 1.4.3 et 1.4.11 §5.3 ; 2.1.1 tout au clavier (bascule = image focalisable, Entrée) ; 2.4.3 §5.2 ;
2.4.6 libellés explicites ; 2.4.7 et 2.4.11 focus 2 px (3 px sur le bouton plein) jamais masqué ; 2.5.3 le nom accessible
commence par le texte visible ; 2.5.8 cibles de 24 px au moins (bascule 52 × 36, liens 24 à 26 px de haut) ; 3.2.3 et 3.2.4
en-tête, rail et retours identiques aux autres écrans ; 3.3.1 et 3.3.3 erreur nommée et corrigeable dans la ligne ; 4.1.2 rôle et
valeur exposés par les contrôles natifs ; 4.1.3 messages en `Live` poli.

### 5.5 Décisions (format ADR)
- **ADR-ACC-001, bouton plein « Enregistrer »** (1.4.3, 2.4.11). Le modèle existant (`SurAccent` sur `AccentTexte`, comme
  « Changer l'utilisation ») fait 2,90:1 en thème clair et son focus `Focus` sur `AccentTexte` est invisible en sombre (même
  couleur). Décision : texte et anneau de focus `If(gPal.Sombre, gPal.SurAccent, gPal.Blanc)`, anneau de 3 px : 9,52:1 et 5,20:1.
  À reporter sur les autres boutons pleins de MIHA (hors de ce lot).
- **ADR-ACC-002, liens texte** (2.4.7, 2.5.8). Une étiquette cliquable n'a pas de focus visible garanti. Les liens du lot
  (Annuler, Rétablir, Historique, Relire) sont une étiquette **sous** un rectangle `bouton()` (dernier enfant, survol translucide),
  avec `FocusedBorderColor = gPal.Focus`, 2 px, 24 px de haut au moins. Le bord des champs passe à `Encre2` en clair (Bouton :
  2,65:1 sur blanc).

## 6. Vérifications de l'essai (`essai_a.py`)
0 base = v8 (en, fr, 14 écrans) ; 1 YAML ; 2 noms uniques (1 531), pas de variable globale et de contexte à la fois ; 3 fxcheck
partout, to_fr sur les 2 128 propriétés nouvelles ou modifiées et sur App.Formulas ; 4 IfError de même type ; 5 Concurrent ;
6 blocs `|-` ; 7 effet du patch limité (rails : 6 propriétés par écran ; garde ; MenuMetiers, Emblemes, GardeImg), `t20_a` ne
touche aucun écran existant ; 8 garde (positions, image de référence, pas de coche, Projets → module) ; 9 menus évalués dans
12 écrans ; 10 navigation (cibles existantes, Select dans l'écran, gNav intact, sorties) ; 11 une seule écriture
`Patch('MIHA - Paramètres', …, {Valeur: v})`, rien d'autre ; 12 simulation sur les 10 lignes (21 cas de validation,
enregistrement, Rétablir, Annuler, échec, règles fixes, vide permis, Historique, lecture seule, lecture impossible, liste vide) ;
13 accessibilité et textes sans débordement (marge de 10 %) dans les 10 états ; 14 icônes ; 15 variante des noms de colonnes.

## 7. Maquettes (rendues depuis le YAML, regardées)
`m1_garde_6_noeuds` (focus clavier sur Projets) ; `m2_projets_accueil_sombre` ; `m3_projets_menu_ouvert_clair` (8 entrées,
séparateur) ; `m4_parametres_admin_saisies_sombre` (15 % valide, 120 % refusé, bascule à Non, focus sur Enregistrer) ;
`m5_parametres_admin_enregistre_clair` (6 mois enregistré, Rétablir, liens Historique avec un GUID de maquette) ;
`m6_parametres_lecture_seule` ; `m7_parametres_echec_ecriture` ; `m8_parametres_lecture_impossible` ;
`m9_parametres_liste_vide_clair` ; `m10_parametres_lecture_en_cours`.
Données : les 10 lignes décrites dans `docs/T12_journal_sharepoint.md` et le schéma T18 C. **Textes de maquette, non lus dans
SharePoint** : les descriptions (reprises des maquettes et du schéma T18), l'auteur « Anand Reckem » et l'heure 20:25 de
« Modifié ». Police : Inter, largeurs ramenées à l'estimation Segoe UI de `LargeurTexte`.

## 8. Ce que l'arbitre doit faire
1. Outils : `python3 -B rounds/T20/A/patch_tools.py --ecrire`, puis `tools/miha_t20.py` (modèle : `generation_a.genere('t20')`)
   → `v9/`. Vérifier que `v9` = sortie `t20` de l'essai.
2. Studio, **avant tout collage** : Données → ajouter la liste SharePoint « MIHA - Paramètres » (site masterplan). Dans une
   étiquette de test : `First('MIHA - Paramètres').Title` et `.'Clé'` ; `'Valeur par défaut'` ou `ValeurParDefaut` ; `Type` ou
   `TypeValeur` ; `'Unité'` ou `Unite` ; `'Modifié par'.DisplayName`. Si un nom est souligné, changer `t20_a.COL` (un seul endroit)
   et régénérer ; la variante complète est déjà vérifiée par l'essai.
3. GUID de la liste (`/sites/masterplan/_api/web/lists/GetByTitle('MIHA - Paramètres')?$select=Id`) → `ParamListe.Id` ; sinon
   laisser vide (lien masqué).
4. App.Formulas (français) : remplacer `MenuMetiers`, `Emblemes`, `GardeImg`, `Icones2C` (+ `x_reglages`) ; coller le bloc T20 à
   la fin (`ParamLibelles`, `ParamGroupes`, `ParamListe`, 7 UDF).
5. Écrans nouveaux : Scr_ProjParam, puis Scr_Projets (références croisées) ; rouvrir `prm_btnRetour.OnSelect` si Studio le marque.
6. Scr_Garde : coller l'écran entier (un bouton ajouté). Rails des 10 écrans (Pole, Site, Coupe, Etage, Local, Influences, Relire,
   Elements, Utilisation, Historique) : 6 propriétés chacun, listées par `essai_a.py --liste`.
7. Vérificateur, puis aperçu : garde → Projets ; rail Projets depuis un étage (le site reste) puis Locaux (coupe du même site) ;
   Paramètres : 10 → 15 → Enregistrer, contrôle dans la liste, Rétablir → Enregistrer (10) ; une saisie 120 ; lecture seule avec
   un compte sans droit si possible. Enregistrer sans publier (accord d'Anand).

## 9. Risques
1. **Noms exposés par Power Apps** pour « Clé » (Title), « Type », « Unité », « Valeur par défaut » : non vérifiables hors Studio
   (§8.2) ; « Type » pourrait aussi entrer en conflit avec une colonne système : un seul endroit à changer.
2. **`DataSourceInfo(…, EditPermission)`** reflète le droit sur la liste : aujourd'hui, quiconque peut modifier le site masterplan
   peut modifier les réglages (dit à l'écran). Les groupes SharePoint restent à créer avec Anand.
3. **Deux administrateurs en même temps** : le dernier `Patch` gagne (pas de contrôle de version côté Power Apps) ; l'historique
   SharePoint garde les deux.
4. **Focus après Enregistrer** : le bouton disparaît une fois l'écriture faite ; Power Apps replace le focus (pas de `SetFocus`
   dans une galerie). À vérifier au clavier en aperçu.
5. **Formats** : `Text(x, "0.00##", "en-US")` et `IsMatch` avec `(?:…)` suivent les précédents de MIHA (`Nb`, `Cible`), à
   confirmer au premier collage. Le texte du bouton plein en clair (blanc) s'écarte du modèle existant (ADR-ACC-001).
6. **Simulation partielle** : `fxmini` couvre le sous-ensemble utilisé (vide = None, « = » sensible à la casse) ; Studio reste juge.
7. **Description** coupée à deux lignes (« … », texte entier en info-bulle) : une description longue dans la liste se lit mal ;
   à écrire en une ou deux phrases.
8. **Effet nul dans ce lot** : aucun calcul ne lit encore ces valeurs ; c'est écrit à l'écran pour éviter une fausse attente.
9. **Voile de chargement** : `chargement.installe` nomme ses contrôles d'après `nom[4:7]` (« pro » pour les deux écrans) ;
   `t20_a.renomme_voile` les renomme `prj_…` et `prm_…` (assert).
