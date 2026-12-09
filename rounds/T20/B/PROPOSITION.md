# T20 — Table B — Module Projets, lot 1 : garde, menus, Scr_Projets, Scr_ProjParam (v2, tour 2)

9 décembre 2026. Rien n'est collé dans Studio, rien n'est publié, aucune lecture ni écriture SharePoint. `tools/` et `v8/` sont
lus seulement. Essai : `python3 -B rounds/T20/B/essai_b.py` finit par « Résultat : OK » (13 familles de contrôles, 908 vérifications
de simulation, 13 paires de contraste, 6 mutations volontaires détectées ; environ 5 min 20 s). Revue de la table A : `REVUE_DE_A.md`.

## v2 : ce qui change depuis le tour 1

- **Réponses d'Anand (22 h 17)** : (1) quitter Projets pour un métier patrimonial ramène au **choix du pôle** (`Scr_Pole`, métier posé
  dans `gNav.Metier`), plus à la coupe du site ; (2) Justificatif : **règle fixe** (Modifiable = Non dans la liste, options retirées de
  `ParamTextes`), affiché avec le cadenas « règle fixe » ; (3) Adresse de MIHA : renseignée par l'arbitre, **non modifiable** (cadenas
  « fixé dans la liste », info-bulle « Renseigné dans la liste SharePoint par l'administrateur de MIHA : non modifiable ici. ») ; plus de
  saisie libre ni de contrôle https. Rien de tout cela ne crée de chemin de code : le verrou vient de la colonne Modifiable.
- **Repris de A** (détail et raisons : `REVUE_DE_A.md` §2) : texte et anneau de focus d'Enregistrer en `Blanc` (clair) / `SurAccent`
  (sombre), focus 3 px ; bords de champs et pastilles en `Encre2` (clair) ; erreurs en `Danger` ; `IfError` autour de `DataSourceInfo` ;
  « Lue le … · Relire » (caché pendant une saisie) ; sous-titre « tous à leur valeur par défaut / n diffèrent… » ; noms de colonnes
  rassemblés (`COL`, variante `COL_VARIANTE`) ; étiquette de test dans Studio avant collage ; liens texte avec vraie surface de clic ;
  guillemets « » liés par des espaces insécables ; contrastes et mutations dans l'essai.
- **Trouvé en v2** : texte de la pastille choisie en `AccentTexte` sur `Actif` = 4,45:1 en clair (sous 4,5) : texte en `Encre`, bord
  `AccentTexte` 2 px. Lecteur : le pied et « Vos droits » disent la même chose (« MIHA ne vous trouve pas de droit d'écriture »,
  « modification réservée aux personnes qui ont le droit d'écrire… »).

## 0. Profils ECC appliqués (code-reviewer, silent-failure-hunter)

Lus dans `/home/claude/ecc/repo/agents/`. Appliqués à mon propre code pendant le tour 1, comme ils le seront au code de A au tour 2 :
- **silent-failure-hunter** : chaque chemin où une erreur ou une valeur douteuse pourrait passer sans bruit (lecture qui échoue, écriture
  refusée, valeur mal saisie dans la liste, droit inconnu, clic perdu, message coupé) a un état visible et un test qui l'exécute.
- **code-reviewer** : seuil de confiance > 80 %, une ligne et un scénario par constat, pas de remarque de style. Chaque constat ci-dessous
  a été trouvé sur le code ou par l'essai, puis corrigé ; le test qui le prouve est dans `essai_b.py` (section 9).

| # | Profil, gravité | Endroit | Constat (entrée, état, effet) | Correction |
|---|---|---|---|---|
| 1 | SFH, élevée | garde, `gar_btnM_projets` | Un clic sur Projets pendant le chargement (2,6 s minimum au premier lancement) était perdu : le départ automatique allait à Scr_Pole. | `gGardeProjets` : le dernier nœud cliqué gagne ; départ vers Scr_Projets s'il s'agit de Projets. |
| 2 | SFH, élevée | `prm_lblQuiTexte0` | Liste illisible : « Lecture seule : vous n'avez pas le droit… » s'affichait alors que le droit n'avait jamais été lu (vide = faux). | « Connus quand la liste « MIHA - Paramètres » aura été lue. » tant que la lecture n'a pas réussi. |
| 3 | SFH, moyenne | compte rendu d'Enregistrer | Dans `gMsg` (étiquette 420 × 44), un échec long était coupé sans « … » : la fin (« rien n'a été écrit ») disparaissait. | Pied du panneau sur 3 lignes, l'essentiel d'abord, détail technique à la fin, « … » et info-bulle complète. |
| 4 | SFH, moyenne | `ParamAffiche`, `ParamSaisie` | « 0,15 » saisi à la main dans SharePoint est lu 15 en en-US (virgule = milliers) : « 1 500 % » affiché sans alerte. | « illisible : 0,15 » ; pourcentage hors 0–1 : « hors limites : 10 » ; champ de saisie vide, à ressaisir. |
| 5 | SFH, moyenne | `prm_btnEnregistrer` | Deux administrateurs : le second écrasait en silence la valeur du premier. | Relecture de la ligne par ID juste avant le Patch ; si « Modifié » a changé : rien n'est écrit, la ligne relue s'affiche, le message nomme qui et quand. |
| 6 | CR, moyenne | `prm_btnModifier` | Cliquer « Modifier » sur une autre ligne abandonnait la saisie en cours sans le dire. | Une ligne à la fois : les autres « Modifier » sont cachés pendant une saisie ; le pied dit ce qui l'abandonne. |
| 7 | CR, élevée | `CHARGE`, `ENREGISTRER` | Une parenthèse manquante dans chacune (détectées par fxcheck et par l'interpréteur). | Corrigées ; l'essai lit et exécute les deux. |
| 8 | CR, faible | `ENREGISTRER` | « (avant : …) » doit venir de l'enregistrement lu au clic, pas de la collection déjà mise à jour. | `r` (With) est une valeur ; l'essai vérifie « 12,5 % (avant : 10 %) ». |
| 9 | SFH, faible | `prm_btnEnregistrer` | Double clic pendant l'écriture. | Inactif tant que `gCharge` n'est pas vide. |
| 10 | SFH, faible | `prm_txtValeur` | Avec `DelayOutput` vrai, `.Text` peut avoir 0,5 s de retard au moment du clic. | `DelayOutput: false`. |
| 11 | SFH, faible | lecture | Ligne imprévue (clé sans libellé, groupe vide, type inconnu, Choix sans options) : risque de la cacher. | Toujours affichée (« Sans groupe », clé en libellé, lecture seule avec la raison en info-bulle). |
| 12 | CR, faible | voile de T13 C | Le préfixe automatique (`nom[4:7]`) donnait « pro » aux deux écrans : `pro_imgCharge` en double. | Voile posé par le module, préfixes `prj` et `prm`. |

Revue finale (format code-reviewer) : CRITICAL 0, HIGH 0 ouvert, MEDIUM 0 ouvert, LOW 2 ouverts (§8 : saisie abandonnée en quittant
l'écran ; nom `Title` ou `'Clé'` à confirmer dans Studio). Verdict : APPROVE pour la revue croisée.

## 1. Fichiers

| Fichier | Rôle |
|---|---|
| `patch_tools.py` | 9 remplacements exacts (comptés) dans `tools/miha.py` et `tools/miha_t12.py` ; `installe()` les charge en mémoire, `--ecrire` les écrit (pour l'arbitre seulement). |
| `t20_b.py` | `formules(en)`, `ecran(nom, yaml)`, `nouveaux()` : icônes, tables (`ParamTextes`, `ParamGroupes`, `ParamVersions`) et fonctions des paramètres, Scr_Projets, Scr_ProjParam. |
| `essai_b.py` | Essai complet (§6). `--ecrire` : écrit `sortie/` ; `--base` : base sans T20 (appelé par l'essai). |
| `pfx.py` | Petit interpréteur Power Fx (sous-ensemble en-US) : exécute les formules générées pour la simulation et les maquettes. |
| `donnees_b.py` | La liste « MIHA - Paramètres » décrite (10 lignes, verrous d'Anand compris) et 6 lignes d'essai imprévues. |
| `rendu_b.py` | Maquettes PNG rendues **depuis le YAML généré** (formules exécutées, positions du YAML, Chromium). |
| `sortie/` | App.Formulas (en, fr) et les 13 écrans nouveaux ou changés, prêts à coller. |
| `maquette_*.png` | 15 états (§7). |
| `REVUE_DE_A.md` | Revue du code et des maquettes de A (tour 2), reprises, positions sur les désaccords. |

## 2. Choix

1. **Les outils portent la garde, le menu et le rail** (`patch_tools.py`), parce que ce sont des données et des fonctions du générateur :
   ligne Projets dans `METIERS` (ordre 6, groupe 1, `Site: false`, `Pret: true`, Documents 7, Éléments 8) ; grue de A dans `EMBLEMES` ;
   orbite `A0, PAS = -75, 30` dans `garde_svg` et `noeuds_garde` ; points chauds `[.58, .38, .30, .30, .46, .50]` ; séparateur
   `ThisItem.Ordre = 7` ; galeries 384 ; branche Projets dans `choix_metier` ; nœud Projets dans `scr_garde`. La garde régénérée est
   **identique octet pour octet** à `rounds/T17/C/garde_6_noeuds_pas30.svg` (vérifié). `t20_b.ecran()` ne retouche donc aucun écran
   existant : il vérifie seulement (assert) que le rail, le choix Projets et la garde viennent bien des outils modifiés.
2. **Entrer dans Projets ne touche pas `gNav`, pas même `Metier`.** Ni le rail, ni le panneau ouvert, ni la garde n'écrivent dans `gNav`.
   Raison : si `gNav.Metier` valait « projets », la recherche « Aller à » de l'en-tête (commune) mènerait à une coupe ou un étage avec le
   métier Projets (fil « Projets › Pôle… », tuile « Projets… en préparation » dans Scr_Coupe, emblème grue sur Scr_Etage), et le départ
   automatique de la garde aurait ouvert Scr_Pole sur Projets. Les deux écrans du module affichent donc eux-mêmes l'emblème Projets
   (`IcoMetier("projets", …)`) et marquent Projets dans leur rail (`ThisItem.Cle = "projets"`). Invariant vérifié : aucune formule de
   l'appli ne pose `Metier: "projets"`, `"documents"` ou `"elements"`.
3. **Retour aux métiers depuis le module** (rail de Scr_Projets et Scr_ProjParam) : le métier choisi est posé dans `gNav.Metier`, rien
   d'autre, puis **le choix du pôle** (`Scr_Pole`), comme l'a demandé Anand (22 h 17), quel que soit l'écran quitté avant Projets.
   Projets depuis Scr_ProjParam ramène à Scr_Projets ; depuis Scr_Projets, ne fait rien. Documents et BIM, Éléments : le message
   « en préparation » habituel.
4. **Emblème du métier courant, écrans vérifiés** : en-tête (`*_imgMetier`) de 12 écrans, lignes du rail de 12 écrans, dialogue de
   Scr_Coupe, Scr_Etage, Scr_Local (`dlgImg`), panneau de Scr_Pole et de Scr_Coupe (`METIER.Titre/Desc`), garde. Les écrans existants
   gardent l'emblème de `gNav.Metier` (jamais Projets) ; la ligne Projets du rail montre la grue partout (table `Emblemes`, 6 lignes) ;
   la grue est aussi dans `IcoTab` (repli d'`IcoMetier`). Simulé sur 6 rails et 4 en-têtes.
5. **Scr_Projets, minimal et honnête** : barre des vues en pointillés (même code que « Tableau de bord, en préparation » de Scr_Pole),
   ni clic ni tabulation, marquée « au lot 2 » ; Paramètres (icône réglages, 36 × 36) ; un panneau dit ce qui est prêt, ce qui vient et
   que la « Liste des projets » n'est pas lue. Aucune lecture de données sur cet écran (hors recherche de l'en-tête).
6. **Scr_ProjParam** :
   - Lecture à l'ouverture : `Filter('MIHA - Paramètres', Module.Value = "Projets")` dans `colParamSrc` (enregistrements entiers, comme
     le reste de l'appli : un `ForAll` direct sur la source a rendu des colonnes vides le 08/12), puis une collection propre `colParam`
     (Id, Cle, Lib, Desc, Valeur, Defaut, Typ, Unite, Groupe, Modif, Edit, Note, NoteAide, Options, Vide, Zero, Ordre, Aff, AffDef, Le,
     Par, Histo). **C'est la seule formule qui cite les colonnes SharePoint.**
   - Libellés lisibles, ordre et textes « vide » / « 0 » : table `ParamTextes` d'App.Formulas (clé inconnue : clé sans « Projets. » et
     « Réglage sans libellé dans MIHA. »). Groupes : colonne Groupe, ordre de `ParamGroupes`, seulement ceux qui ont des lignes.
   - Une ligne : libellé, description (3 lignes, « … » et info-bulle au-delà), valeur affichée (« 10 % », « 12 mois », « désactivé »,
     « calé sur les dates », « à renseigner »), défaut (« valeur par défaut » ou « par défaut : 10 % »), « Modifié par … le … », lien
     « Historique ».
   - Édition, une ligne à la fois, si `DataSourceInfo('MIHA - Paramètres', DataSourceInfo.EditPermission)` **et** Modifiable :
     Pourcentage et Nombre : champ + unité ; Texte : champ large (255 caractères) ; Oui/Non et Choix : pastilles (options du Choix dans
     `ParamTextes` ; aucun réglage Choix n'est modifiable aujourd'hui, le chemin reste testé sur une ligne d'essai). Contrôle à la saisie
     (`ParamErreur`) : pourcentage 0–100, une décimale ; nombre entier ≥ 0 ; vide permis **seulement si la valeur par défaut est vide**
     (SuiviAncienJours). Les 7 réglages modifiables : les deux seuils, FactureSupEngage, SuiviAncienJours, PlanningHorizonMois,
     ClotureRecenteMois ; les 3 autres sont verrouillés (Budget0AVerifier et Justificatif « règle fixe », LignesFictives et AdresseMIHA
     « fixé dans la liste »). Écriture
     (`ParamEcrit`) : point décimal, pourcentage en fraction (« 10 » → « 0.10 », « 12,5 » → « 0.125 »).
   - Enregistrer : refus si rien ne change (« 12.5 » = « 0.125 » : comparaison en nombre, `ParamIdem`) ; relecture de la ligne par ID ;
     conflit si « Modifié » a bougé ; sinon `Patch('MIHA - Paramètres', f, {Valeur: …})`, **la seule écriture du lot** ; dans `IfError`
     (branches booléennes) ; la ligne se met à jour depuis l'enregistrement renvoyé (valeur, date, auteur). En cas d'échec : rien
     d'écrit, éditeur fermé, la ligne réaffiche la valeur de la liste (valeur précédente rétablie), compte rendu en couleur d'alerte.
   - « Rétablir la valeur par défaut » remet le défaut **dans le champ** ; on enregistre ensuite. Rien n'est écrit sans « Enregistrer ».
   - Lecture seule : mêmes valeurs, aucun contrôle d'édition (rien de grisé), cadenas et phrase au pied. Verrous : « règle fixe »
     (Oui/Non, Choix, nombres), « fixé dans la liste » (Texte).
   - Droit : `IfError(DataSourceInfo('MIHA - Paramètres', DataSourceInfo.EditPermission), false)`, lu après une lecture réussie ; tant
     que la liste n'est pas lue, « Vos droits » dit « Connus quand la liste … aura été lue. » (jamais « lecture seule » supposé).
   - « Lue le jj/mm/aaaa à hh:mm · Relire » en bas de la colonne de droite ; Relire est caché pendant une saisie (il effacerait la saisie).
   - Historique : page des versions de la ligne, adresse exacte (§5).
7. **Noms de colonnes** : `COL = {'cle': 'Title', 'def': "'Valeur par défaut'", 'typ': "'Type'", 'unite': "'Unité'"}` dans
   `t20_b.py`, cité seulement par `lecture(c)` (la lecture et la relecture avant Patch). Power Apps accepte le nom interne `Title`
   (l'appli l'emploie déjà pour des listes dont le titre s'affiche « Titre »). Variante prête, reprise de A : `COL_VARIANTE`
   (`'Clé'`, `ValeurParDefaut`, `TypeValeur`, `Unite`) ; l'essai vérifie qu'elle est valide et ne change que ces noms. `'Type'` entre
   apostrophes : `Type` est aussi un mot de Power Fx (types nommés d'App.Formulas).

## 3. Géométrie (1366 × 768)

**Communs aux deux écrans** : en-tête 0, 0, 1366, 56 (grue 146, 14, 28, 28 ; fil à 184) ; rail 0, 56, 56, 712, galeries 0, 120, 56
(ouvert 232), 384 : Projets 6e ligne (y 360), séparateur en haut de la 7e (y 408) ; voile de chargement 0, 0, 1366, 768.

**Scr_Projets** (préfixe `prj`, 86 contrôles)

| Élément | x, y, w, h |
|---|---|
| Titre « Projets » (21 pt, niveau 1) | 72, 62, 600, 36 |
| Sous-titre | 72, 98, 640, 22 |
| Barre des vues (pointillés) | 732, 68, 330, 36 : Pilotage 78, Atlas 58, Planning 82, File de travail 112 |
| « au lot 2 » | point 1074, 82, 8, 8 ; texte 1088, 68, 70, 36 |
| Paramètres (icône) | 1314, 68, 36, 36 ; icône 1323, 77, 18, 18 |
| Panneau « Ce module se construit par lots » | 72, 156, 760, 252 ; titre 96, 172, 600, 26 |
| Trois lignes (y = 212, 276, 340) | icône 96, y + 4, 22, 22 ; titre 132, y, 460, 22 ; texte 132, y + 22, 460, 36 |
| Ouvrir les paramètres | 596, 216, 214, 40 |
| Message (`gMsg`) | 814, 128, 520, 56 |

**Scr_ProjParam** (préfixe `prm`, 133 contrôles)

| Élément | x, y, w, h |
|---|---|
| Retour « Projets » | 72, 72, 101, 40 (`LargeurTexte("Projets") + 54`, gabarit de Scr_Historique) |
| Titre « Paramètres du module Projets » | 193, 62, 700, 36 |
| Sous-titre | 193, 98, 900, 22 |
| Message de la recherche (`gMsg`) | 814, 72, 520, 56 |
| Groupes | 72, 140, 236, n × 44 |
| Panneau central | 324, 140, 660, 612 |
| Réglages (4 lignes de 134) | 348, 148, 612, 536 |
| Pied (trait, compte rendu 3 lignes) | trait 348, 688 ; texte 348, 692, 612, 56 (lecture seule : cadenas 348, 712 et texte 372, 588) |
| États lecture / erreur / vide | titre 348, 180, 612, 30 ; texte 348, 214, 560, 90 ; « Réessayer » ou « Relire la liste » 348, 310, 160, 32 (étiquette et bouton transparent) |
| Qui, où, quand | 1000, 140, 350, 612 ; titre 1018, 154 ; sections à y 202, 284, 384, 484, 566 ; « Lue le … » 1018, 708, 220, 28 ; Relire 1272, 708, 60, 28 |

Ligne de réglage (612 × 134) : libellé 0, 10, 420, 24 (13 pt) ; description 0, 34, 420, 54 (36 pendant la saisie d'un texte) ; méta 0, 92,
330, 20 ; Historique 334, 90, 86, 24 ; valeur 436, 8, 176, 30 (15 pt, à droite) ; défaut 436, 38, 176, 20 ; verrou 420, 66, 192, 24 ;
Modifier 516, 66, 96, 32. Saisie : champ nombre 452, 8, 104, 36 et unité 562, 8, 50, 36 ; champ texte 0, 72, 420, 28 ; pastilles
612 − n × 84, 8, n × 84, 36 ; aide 420, 48, 192, 44 ; Rétablir 0, 106, 300, 22 ; Annuler 412, 96, 92, 32 ; Enregistrer 512, 96, 100, 32.

## 4. Textes exacts (principaux)

- Scr_Projets : « Projets » ; « Module en construction · lot 1 : les paramètres du module. » ; « au lot 2 » ; « Ce module se construit
  par lots » ; « Prêt : les paramètres du module » / « Seuils des points d'attention, suivi et planning, journal et export, lus dans la
  liste « MIHA - Paramètres ». » ; « Au lot 2 : les vues du module » / « Pilotage par hôpital, Atlas, Planning et File de travail. Leur
  barre est en place, inactive. » ; « Aucune donnée de projet lue » / « La « Liste des projets » n'est pas lue dans ce lot : aucun montant
  ni aucun nombre de projets n'est affiché. » ; « Ouvrir les paramètres ».
- Scr_ProjParam : fil « Projets ⊢ Paramètres » ; sous-titre « Liste « MIHA - Paramètres » · 10 réglages du module Projets · tous à leur
  valeur par défaut » (ou « 1 diffère de sa valeur par défaut », « n diffèrent… ») ; pied : « « Modifier » sur un réglage : chaque réglage
  s'enregistre seul, avec son historique dans SharePoint. », « Modification en cours : rien n'est écrit avant « Enregistrer » ; changer
  de groupe ou quitter l'écran l'abandonne. », « Lecture seule : modification réservée aux personnes qui ont le droit d'écrire dans la
  liste « MIHA - Paramètres ». » ; verrous « règle fixe », « fixé dans la liste ».
- Qui, où, quand : Vos droits (trois cas : « Vous pouvez modifier ces réglages : vous avez le droit d'écrire dans la liste … »,
  « Lecture seule : MIHA ne vous trouve pas de droit d'écriture sur la liste … », « Connus quand la liste … aura été lue. ») ; Administrateurs prévus : « La Top direction,
  le directeur financier, le chef du bureau d'études et Anand Reckem, réunis dans le groupe SharePoint « MIHA Projets -
  Administrateurs ». » ; Aujourd'hui (couleur d'alerte) : « Ce groupe n'est pas encore créé : la liste hérite des droits du site
  masterplan. Toute personne qui peut modifier le site peut donc modifier ces réglages. » (point chaud, texte en Encre) ; Historique ; Utilisé par : « Aucun écran ne
  lit encore ces valeurs : le pilotage, le planning, la vue projet et le classeur exporté arrivent au lot 2. »
- Comptes rendus : « Enregistré : « Estimation revue au-delà du budget : seuil » = 12,5 % (avant : 10 %). » ; « « … » : valeur inchangée,
  rien n'a été écrit. » ; « « … » a été modifié entre-temps par X le jj/mm/aaaa à hh:mm : rien n'a été écrit, la ligne affiche maintenant
  la valeur de la liste. » ; « « … » : enregistrement impossible, rien n'a été écrit ; la ligne garde 10 %. Détail : <message> ».
- Aide sous le champ : « Valeur actuelle. », « Nouvelle valeur : 15 % », « Entre 0 et 100 %. », « Une décimale au plus. », « Entrez un
  pourcentage, par exemple 10. », « Entrez un nombre entier. », « Nombre positif ou nul. », « Nombre entier attendu. », « Une valeur est
  requise pour ce réglage. », « 255 caractères au plus. ».

## 5. Historique des modifications (adresse)

Les versions sont activées sur la liste. Adresse exacte de la page des versions d'une ligne (GUID relevé par l'arbitre à 21 h 35,
`rounds/T20/CONSIGNE.md`), rangée une seule fois dans App.Formulas (`ParamVersions`) :
`https://helorabe.sharepoint.com/sites/masterplan/_layouts/15/Versions.aspx?list=%7Bdf75c11e-d590-465a-b2d6-6dd74c130ed9%7D&ID=<ID>`
(ID 1 à 10 : SeuilEstimation, SeuilEngage, FactureSupEngage, Budget0AVerifier, SuiviAncienJours, PlanningHorizonMois, Justificatif,
LignesFictives, AdresseMIHA, ClotureRecenteMois). Le lien « Historique » de chaque ligne ouvre `ParamVersions & ID` (`Launch`).
Ma première version tirait le GUID du lien de l'élément ; l'adresse relevée est plus sûre (une colonne de moins à deviner). Si la liste
était recréée, seule `ParamVersions` change.

## 6. Vérifications (`essai_b.py`)

0. Sans T20, régénération en mémoire identique à v8 (14 écrans, App.Formulas en et fr), dans un processus à part. 1. Remplacements de
`patch_tools` comptés ; garde identique au rendu de référence ; nœuds (943, 108) … (943, 658). 2. YAML valide, fxcheck, `to_fr` sur 2 196
formules nouvelles ou modifiées et App.Formulas, aucune formule sur une ligne avec « : ». 3. 1 544 noms uniques ; noms nouveaux libres ;
fonctions appelées connues ; variables lues toutes posées ; icônes présentes. 4. 13 `IfError` de même type ; pas de `Concurrent`.
5. Écrans existants : seuls 6 propriétés du rail (10 écrans) et la garde changent ; App.Formulas : GardeImg, 3 lignes de MenuMetiers,
Emblemes, IcoTab, section T20. 6. 8 entrées, séparateur à l'ordre 7 sur 12 écrans. 7. Aucune navigation vers un écran absent ; Projets
ne touche pas `gNav` ; une seule écriture SharePoint (Patch de Valeur) ; aucune lecture des projets. 8. Libellés accessibles, tabulation,
focus visible, un titre de niveau 1 par écran, rien de grisé hors Enregistrer. 9. Simulation (pfx.py exécute les formules générées) :
lecture (une seule), 10 affichages exacts, groupes, droits, chaque type en saisie, 10 refus, enregistrements, conflit, échec d'écriture,
échec de lecture puis Réessayer, liste vide, 5 lignes imprévues, rail des deux écrans du module (8 entrées × 2), rail de 3 écrans
existants, garde (chargée, pendant le chargement, dernier clic), emblèmes ; verrous d'Anand (Justificatif, AdresseMIHA) ; retour au
choix du pôle ; Relire (et caché pendant une saisie) ; chaque texte visible tient dans son cadre (estimation LargeurTexte, marge 10 %),
dans tous les états. 10. Noms de colonnes : cités seulement par `lecture()` ; la variante `'Clé'`, `ValeurParDefaut`, `TypeValeur`,
`Unite` est valide et ne change que ces noms. 11. Contrastes calculés sur `PalSombre` et `PalClair` : 13 paires (texte 4,5:1 ; bords,
focus, points 3:1). 12. Mutations volontaires, chacune doit faire échouer l'essai : contrôle de conflit retiré, seuil 1000, Reset
oublié, Projets qui pose `gNav.Metier`, retour vers la coupe, navigation vers un écran absent : 6 / 6 détectées.

## 7. Maquettes (rendues depuis le YAML, regardées)

`rendu_b.py` lit le YAML de `sortie/`, exécute ses formules (palettes, icônes, textes, visibilités, galeries) avec un état donné, pose
chaque contrôle à ses coordonnées et photographie la page (Chromium). Police Inter à la place de Segoe UI, un peu plus large : « Thème
clair » de l'en-tête commun passe sur deux lignes ici, pas dans Studio. Descriptions des réglages : textes de T18 A (la liste a les siennes).

1 accueil sombre · 2 accueil clair, rail ouvert (8 entrées, séparateur sous Projets) · 3 paramètres, administrateur · 4 saisie 15 % ·
5 saisie refusée (150) · 6 enregistré (Suivi ancien = 45 jours), clair · 7 Oui/Non (FactureSupEngage, Non choisi) · 8 lecture seule,
clair · 9 erreur de lecture · 10 échec d'écriture (ClotureRecenteMois) · 11 chargement · 12 garde à 6 nœuds (identique à la référence) ·
13 liste vide, clair · 14 Journal : deux règles fixes, clair · 15 Export : adresse de MIHA fixée dans la liste.

## 8. Risques et limites

- `Title` ou `'Clé'` : à confirmer à l'ajout de la source (§2.7, §9.2). Colonnes citées : `Valeur`, `'Valeur par défaut'`, `'Type'`, `'Unité'`,
  `Groupe`, `Module`, `Modifiable`, `Description`, `'Modifié'`, `'Modifié par'`.
- Délégation : le filtre sur la colonne Choix `Module` devrait être délégué ; s'il ne l'est pas, Studio avertit, sans effet à 10 lignes.
- Droits : `EditPermission` dit le droit sur la liste, aujourd'hui celui du site (groupes non créés) : dit à l'écran.
- Quitter l'écran, ou changer de groupe, abandonne une saisie non enregistrée (dit au pied ; pas de garde sur le rail ni la marque).
- « Aller à » des écrans du module reste la recherche des locaux (la recherche de projets viendra au lot 2) ; elle fonctionne.
- `pfx.py` est un modèle du langage, pas Power Apps : il prouve la logique des formules, pas leur acceptation par Studio.
- Les points chauds de Maintenance et Environnement bougent un peu (valeurs du rendu de référence).

## 9. Ce que l'arbitre fait dans Studio

1. Outils : `python3 -B rounds/T20/B/patch_tools.py --ecrire`, puis un `tools/miha_t20.py` qui enchaîne comme `essai_b.genere()`
   (chaîne de miha_t16, puis `t20_b.formules / ecran / nouveaux`, puis `bloc`) vers `v9/`. Ou directement `sortie/`.
2. Données : ajouter la liste SharePoint « MIHA - Paramètres » (site masterplan). **Avant tout collage** (repris de A) : une étiquette
   de test sur un écran vide, `First('MIHA - Paramètres').Title & First('MIHA - Paramètres').'Valeur par défaut' & First('MIHA -
   Paramètres').'Type'.Value & First('MIHA - Paramètres').'Unité'` ; si un nom est souligné, essayer la variante (§2.7), changer
   `COL` dans `t20_b.py`, régénérer ; supprimer l'étiquette.
   Renseigner l'adresse de MIHA dans la ligne AdresseMIHA (ID 9), et passer Justificatif (ID 7) et AdresseMIHA à Modifiable = Non
   (réponses d'Anand ; à noter dans `docs/T12_journal_sharepoint.md`).
3. App.Formulas : coller le texte français entier (`sortie/App.Formulas.fr.pfx`).
4. Coller **Scr_Projets puis Scr_ProjParam** (nouveaux), avant les écrans existants qui naviguent vers Scr_Projets.
5. Remplacer Scr_Garde et les 10 écrans à rail (Pole, Site, Coupe, Etage, Local, Influences, Relire, Elements, Utilisation,
   Historique) : supprimer, coller, même nom. Bordereau, FicheInfl, HistA4 : inchangés.
6. Aperçu : rail Projets depuis Scr_Etage (gNav gardé), retour Locaux (choix du pôle), nœud Projets de la garde, une valeur modifiée
   puis rétablie (à noter dans `docs/T12_journal_sharepoint.md`), un « Historique ». Publication : seulement avec l'accord d'Anand.

## 10. Questions pour Anand : réponses (22 h 17), appliquées en v2

1. Retour de Projets vers un métier patrimonial : le choix du pôle (`Scr_Pole`). Appliqué (rail des deux écrans du module).
2. Justificatif : pas de réglage, règle fixe (Modifiable = Non, affichée verrouillée). Appliqué (options retirées, verrou « règle fixe »).
3. Adresse de MIHA : renseignée par l'arbitre, non modifiable. Appliqué (verrou « fixé dans la liste », plus de saisie ni de contrôle).

Aucune question nouvelle.

## Résumé (10 lignes)

1. La garde, le menu et le rail viennent des outils modifiés par `patch_tools.py` (9 remplacements comptés), appliqués en mémoire.
2. La garde a 6 nœuds de −75° à +75°, Projets en (943, 658) ; elle est identique octet pour octet au rendu de référence de T17.
3. Projets est l'entrée 6 du rail (8 entrées, séparateur avant l'ordre 7, galeries de 384) et s'ouvre sans dialogue.
4. Entrer dans Projets ne touche pas `gNav` ; en sortir vers un métier patrimonial ramène au choix du pôle (Anand, 22 h 17).
5. Scr_Projets est minimal et honnête : vues « au lot 2 » inactives, Paramètres, aucune donnée de projet lue.
6. Scr_ProjParam lit « MIHA - Paramètres » une fois ; 7 réglages modifiables, Justificatif et adresse verrouillés comme demandé.
7. Enregistrer relit la ligne, détecte le conflit et ne patche que Valeur ; échecs et droits inconnus sont dits, jamais supposés.
8. Repris de A : contrastes du bouton, du focus, des bords et des erreurs, Lue le · Relire, colonnes rassemblées, test des noms dans Studio.
9. `essai_b.py` finit par « Résultat : OK » : base identique à v8, contrastes, variante des colonnes, 6 mutations détectées.
10. Quinze maquettes PNG rendues depuis le YAML réel et regardées ; `sortie/` régénérée : App.Formulas et 13 écrans (2 nouveaux, 11 changés).
