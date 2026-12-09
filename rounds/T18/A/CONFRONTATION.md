# T18 — Équipe A — Confrontation (tour 2) et version 2

9 décembre 2026, après lecture de `B/PROPOSITION.md` (avec `planning_*.png` et `diagnostic_T17_annote.png`), de
`C/PROPOSITION.md` (avec `pages/planche_16_pages.png` et les pages 2 et 8), et des réponses d'Anand de 20 h 03, 20 h 08 et
20 h 09. Version 2 : `maquette_A.html` régénérée par `gen_a.py`, 23 PNG préfixés `v2_`, tous regardés. La version 1 reste
disponible : `maquette_A_v1.html` et les PNG `A1…A9` sans préfixe.

## 1. Ce qu'Anand a tranché, et ce qu'en fait la v2

| Réponse d'Anand | Dans la v2 |
|---|---|
| Administrateurs du module : Top direction, directeur financier, chef du bureau d'études (20 h 03), **et Anand Reckem** (20 h 08) | Paramètres, colonne « Qui, où, quand » : ces quatre administrateurs, réunis dans le groupe SharePoint « MIHA Projets - Administrateurs ». Ce groupe est le seul à avoir le droit de modifier la liste « MIHA - Paramètres ». MIHA lit ce droit par `DataSourceInfo('MIHA - Paramètres'; DataSourceInfo.EditPermission)`. Les autres utilisateurs voient l'écran en lecture seule (v2_A5c). |
| Justificatif seulement **demandé**, jamais bloquant | Ce n'est plus un réglage : c'est une règle fixe (v2_A5b). Le formulaire dit « demandé si un montant monte ou baisse, jamais exigé » (v2_A4). |
| Liste « MIHA - Paramètres » et colonne Lot : accord ; le mot doit se comprendre seul ou être remplacé | Le mot « Lot » n'apparaît plus nulle part à l'écran (vérifié par script sur 11 états). Le journal s'affiche par blocs « Mise à jour du jj/mm/aaaa à hh:mm · n changements », avec nature, auteur et justificatif (§4.3). |
| **Tout le monde** peut déposer un justificatif ; la mise à jour des montants reste aux encodeurs (20 h 09) | Bouton « Déposer un justificatif » dans la vue projet, aussi en lecture seule (v2_A8), et panneau de dépôt (v2_A4b). |
| Le classeur porte le nom de la personne qui l'a lancé ; le même bouton produit aussi un **PDF** | Export « prêt » : deux liens, classeur Excel et PDF, avec « Lancé par Anand Reckem, dont le nom figure sur la page de garde » (v2_A6c). |

**Le principe de la « mise à jour », en simple (demande d'Anand).** Quand un encodeur clique sur Enregistrer, tous les champs
qu'il a changés à ce moment forment **une** mise à jour. MIHA leur donne un même numéro, que personne ne voit (c'est la colonne
Lot de la liste). Le justificatif déposé dans le même formulaire reçoit ce numéro. En ouvrant le projet, on voit donc un bloc
« Mise à jour du 08/12/2026 à 14:32 · 3 changements » (libellé d'exemple), avec ses trois lignes et son fichier. Le classeur
peut ainsi écrire le nom du justificatif en face de chacune de ces lignes.

## 2. Accords

### Avec B (planning)
1. **Diagnostic** : la phase d'aujourd'hui peinte sur toute une durée (hypothèse 1) et la rampe de 4 tons dont le bout clair
   échoue au contraste (hypothèse 6). Ma v1 utilisait cette rampe dans la colonne Phases du tableau et dans la barre du
   panneau Groupe. **La v2 retire la rampe de l'écran.**
2. **Crans de phase d'une seule teinte**, repris au pixel près : 4 rectangles de 7 × 8 px, au pas de 10 px, 37 × 8 au total,
   `AccentTexte` allumés, `TraitFort` éteints (j'ai aligné mon `TraitFort` sombre sur `#35504F`). Ils sont toujours suivis du
   mot de la phase, sur chaque ligne de projet, dans les en-têtes de groupe, la vue projet et le panneau Groupe.
3. **Aucun montant dans le planning** ; les montants sont dans la vue projet. La vue projet a l'onglet « Dates et suivi »
   que vise le clic du planning (v2_A3c, v2_A3d).
4. **« Fin dépassée » est un fait, pas un retard** : même mot, même couleur Danger, avec l'icône et la phrase « date à
   vérifier, ce n'est pas forcément un retard » (000210, v2_A3c). L'échéance affichée reprend la clé calendaire de B (PL3 à PL7) :
   000074 « Fin en T2 2027 », 000210 « Fin dépassée ».
5. **Filtre partagé** `gProj` : l'onglet Planning de ma barre de vues ouvre le planning sur la même portée. Testé :
   `?site=KEN`, puis clic sur Planning, ouvre `B/planning.html?site=KEN`.
6. Ma **barre de vues** (Pilotage · Atlas · Planning · File de travail) remplace le bouton « Atlas » de B, comme B le propose.
7. **Horizon du planning** ([P13] de B) : ajouté aux Paramètres, groupe « Suivi et planning », marqué « proposé par l'équipe B ».
   Par défaut, il est calé sur les dates. Effet calculé : tout le groupe, du 01/07/2024 au 31/12/2027, comme PL7.

### Avec C (classeur)
1. **Un seul export, sans portée.** Le bouton « Exporter le classeur » reprend les statuts de la liste « Journal des exports »
   de C : en cours, prêt, à vérifier, erreur (§4.4).
2. **Un compte par règle, sans total mélangé.** C a raison : ma colonne « À surveiller » (13) additionnait deux règles. Elle
   disparaît. Le panneau Groupe liste maintenant les **règles A à D** de C, avec les mêmes lettres et les mêmes définitions :
   A 3, B 10, C 2, D 13. La règle D (« en exécution sans aucun montant ») est ajoutée à l'écran et cliquable (v2_A2c). L'écran
   et le papier comptent désormais la même chose.
3. **La phase se lit par la position**, sur papier (échelle F / Pg / Pj / E) comme à l'écran (crans). Le texte la double partout.
4. **Lien du classeur vers la vue projet** ([P8] de C) : `?projet=000021` (§4.2).
5. **Vide ≠ 0 €, n/N, seuil lu dans les paramètres** : mêmes règles. La page Méthode imprime les valeurs de « MIHA - Paramètres ».

## 3. Désaccords et propositions

| # | Avec | Point | Ma position | Proposition |
|---|---|---|---|---|
| 1 | C | Bibliothèque Exports MIHA : `LigneJournal` en **recherche multiple** vers le journal | Une recherche multiple n'est pas délégable (C le note) et elle est lourde à écrire depuis Power Apps. Anand a accepté la colonne Lot, qui fait le même travail avec un texte. | Remplacer `LigneJournal` par une colonne texte **`MiseAJour`** (le même numéro que la colonne Lot du journal) ; le filtre `MiseAJour eq '…'` est délégable. Garder `Projet` en recherche (C). `ChampConcerne` et `Sens` deviennent redondants avec les lignes de la même mise à jour : à retirer ou à garder pour information. La vue « Justificatifs à rattacher » devient « MiseAJour vide », ce qui est normal pour un dépôt fait hors mise à jour (décision de 20 h 09). |
| 2 | C | Droits du dossier Justificatifs : « collaboration pour le suivi budgétaire, lecture pour les directions » | C'est contraire à la décision de 20 h 09 : tout le monde dépose. | Droit **Ajouter** pour les trois publics du module. Modifier et supprimer restent au suivi budgétaire. Si le dépôt passe par un flux avec la connexion de l'appelant, c'est ce droit qui compte. |
| 3 | C | Tri dans un hôpital : registre par phase puis par n° ; mon écran par phase puis budget décroissant | Ce n'est pas bloquant : le papier sert à retrouver une ligne (le n°), l'écran à lire ce qui pèse (le budget). | On garde les deux, et chacun l'écrit dans son en-tête. |
| 4 | C | Échelle F / Pg / Pj / E avec **un seul point**, contre les crans **cumulés** à l'écran (A et B) | Nuance acceptée : les deux disent « position = phase ». | Garder le point sur papier, mais avec le même ordre et les mêmes mots. |
| 5 | B | Clic du planning : B passe `ThisItem.ID` (ID SharePoint) | La vue projet et le lien du classeur s'appuient sur le **n° de projet** (Title, ex. 000210). Deux clés différentes finissent toujours par diverger. | Passer `ThisItem.Title` (§4.2). |

## 4. Version 2 livrée

### 4.1 Moins dense
- Tableau des hôpitaux à **4 colonnes** : Hôpital, Projets, Budget TVAC (n/N), colonne comparée au choix. On était à 11 en
  T17 et à 6 en v1. Le tableau passe de 588 à 472 px ; le panneau de droite passe de 674 à 790 px.
- Plus de rampe, plus de légende ; onglets de phase sans pictogramme ; un seul rang de filtres.
- Panneau Groupe en trois zones, une idée chacune : 4 cases de phase (crans, nombre, mot, clic = filtre), 4 montants avec
  n/119, 4 points d'attention A à D.

### 4.2 Ouvrir la vue projet depuis le planning (B) et le classeur (C)
- **Maquette** : `../A/maquette_A.html?projet=<n°>&depuis=planning` (ajouter `&clair` pour le thème clair). L'onglet « Dates et
  suivi » s'ouvre par défaut, le fil d'Ariane devient « Projets ⊢⊣ Planning ⊢⊣ <n°> », le lien de retour « ‹ Planning »
  ramène au planning, et l'hôpital du projet est marqué à gauche. Exemples rendus : `?projet=000210&depuis=planning` (v2_A3c),
  `?projet=000074&depuis=planning&clair` (v2_A3d).
- **Power Apps (planning de B)**, sur le bouton de ligne :
  `Navigate(Scr_Projets; ScreenTransition.None; {locProjet: ThisItem.Title; locOnglet: "dates"; locRetour: "planning"})`.
  Retour : `If(locRetour = "planning"; Navigate(Scr_Planning); UpdateContext({locProjet: Blank()}))`. `gProj` étant global, B
  retrouve ses filtres.
- **Classeur (C)** : `HYPERLINK(<adresse de l'appli> & "?projet=" & [@N°])`. Dans MIHA :
  `App.StartScreen = If(!IsBlank(Param("projet")); Scr_Projets; …)`, et dans `Scr_Projets.OnVisible` :
  `If(!IsBlank(Param("projet")) && IsBlank(locProjet); UpdateContext({locProjet: Param("projet"); locOnglet: "journal"; locRetour: "classeur"}))`.

- **Correctif (demande de B)** : le retour depuis la vue projet reprend exactement l'état d'arrivée du planning, sans imposer
  l'hôpital du projet.
  - Dans la maquette, le planning transmet ses filtres par `&pl=site:KEN;phase:Projet`, que `retourPlanning()` rend tels quels.
    Sans `pl`, le retour se fait vers `planning.html` sans filtre. Testé : planning non filtré, 37 projets datés ; clic sur
    000210 ; « ‹ Planning » ; de nouveau 37 projets datés.
  - L'hôpital du projet est seulement marqué à gauche (barre et « · projet ouvert ») : `siteMarque()` dans la maquette,
    `locSiteMarque` en Power Apps. Il ne passe jamais par le filtre partagé `gProj`.
  - Échap fait le même retour.
  - Rendus : v2_A3c, v2_A3d, v2_A3f.


- Journal en **blocs de mise à jour** : en-tête « Mise à jour du jj/mm/aaaa à hh:mm · n changements », puis nature et auteur ;
  le justificatif à droite (ou « sans justificatif ») ; puis une ligne par champ changé. La ligne fictive s'affiche « Ligne
  fictive · fichier du 03/12/2026 · 1 changement », badge FICTIF, sans justificatif, exclue des calculs (v2_A3b).
- **Déposer un justificatif** (tout le monde) : fichier, « Rattacher à : ce projet / une de ses mises à jour », description
  facultative, puis le rappel « ne change aucun montant et n'écrit rien au journal » (v2_A4b). Dans le formulaire de mise à jour,
  le justificatif est rattaché automatiquement à la mise à jour en cours.

### 4.4 L'export unique et ses états
Le bouton reste à sa place (1132, 68, 174, 36). Son libellé suit l'état, et un clic ouvre un panneau de 416 px sous le bouton
(Échap le ferme).

| État | Bouton | Panneau | Rendu |
|---|---|---|---|
| prêt à lancer | « Exporter le classeur » | 119 projets, suivi au 08/12/2026, « un classeur Excel et son PDF, à votre nom » ; case « M'envoyer le lien par mail » ; « Lancer l'export » | v2_A6 |
| en cours | « Export en cours · 3/6 » | barre d'étapes, « Étape 3/6 · remplissage du classeur · lancé par Anand Reckem », « vous pouvez continuer à travailler » ; aucune durée affichée (non mesurée) | v2_A6b |
| prêt | « Classeur prêt » (coche) | « Contrôle réussi : les 19 indicateurs sont identiques. » ; deux liens, Classeur Excel et PDF ; lanceur ; « Copier les liens » | v2_A6c |
| à vérifier | « Classeur à vérifier » (alerte) | le contrôle de C trouve un écart ; ni classeur ni PDF envoyés par mail ; « Ouvrir la page Méthode », « Relancer l'export » | v2_A6d |
| erreur | « Export en erreur » (Danger) | le flux n'a pas pu démarrer ; rien n'a été diffusé ; « Réessayer » | v2_A6e (clair) |

Variables Power Apps : `gExportEtat` (`""`, `"cours"`, `"pret"`, `"verifier"`, `"erreur"`), lue dans « Journal des exports »
(Statut, Étape, Lien, LienPDF, ControleResultat) par un minuteur de quelques secondes tant que l'état est « cours ».

### 4.5 Paramètres
Groupes : Points d'attention (A à D, seuils 0 % et 10 % ; effets du jour 3 sur 41 et 10 sur 12 ; C : 000209 et 000249 ;
D : 13), Suivi et planning (suivi ancien désactivé ; horizon du planning), Journal et justificatifs (6 natures ; justificatif
demandé et jamais bloquant, dépôt ouvert à tous ; principe de la mise à jour ; lignes fictives), Périmètre et calculs.

### 4.6 Vérifications
- 22 états rendus, plus le test clavier, et tous regardés. Pas d'erreur de console. Test de clic : Jolimont donne 25 projets, 000021
  s'ouvre, Échap revient à la liste. Test clavier : 29 tabulations jusqu'à Kennedy, puis Entrée affiche 25 projets, et le focus
  reste sur la ligne.
- Liens testés : Planning conduit à `B/planning.html?site=KEN` ; `?projet=000210&depuis=planning` ouvre « Dates et suivi » avec
  le retour « Planning » ; « Lancer l'export » fait passer le bouton à « Export en cours · 3/6 ».
- Le mot « Lot » est absent des 11 états contrôlés. Aucun montant n'est saisi dans un champ.
- Vérificateur frontend-design-direction (`preuves_rendu.json`) : « Evidence record complete ». L'état succès est
  maintenant l'export prêt ; le succès d'une mise à jour de montants reste décrit mais pas rendu, pour ne pas taper de montant.

## 5. Ce qui reste ouvert
- Qui peut supprimer un justificatif déposé par erreur : proposition, le déposant pendant 24 h, puis le suivi budgétaire.
- L'adresse de l'appli pour le lien du classeur (C, [P8]).
- Le stockage de l'horizon du planning (B, [P13]) : à valider par Anand.

## Résumé (8 lignes)
1. La v2 reprend les crans de phase de B au pixel près et retire la rampe de 4 tons, qui échouait au contraste.
2. Elle reprend les points d'attention A à D de C : un compte par règle, plus de « 13 à surveiller » mélangé.
3. Le tableau des hôpitaux passe à 4 colonnes et le panneau de droite à 790 px : l'écran est encore moins dense.
4. Le planning de B ouvre la vue projet par `?projet=<n°>&depuis=planning`, sur l'onglet « Dates et suivi », avec retour au planning.
5. L'export unique a cinq états à l'écran (lancer, en cours, prêt avec classeur et PDF, à vérifier, erreur), sans choix de portée.
6. Le journal se lit par blocs « Mise à jour du … · n changements » ; le mot « Lot » n'apparaît plus.
7. Tout le monde peut déposer un justificatif. Il est demandé, jamais bloquant. Seuls les encodeurs changent les montants.
8. Administrateurs des paramètres : Top direction, directeur financier, chef du bureau d'études et Anand Reckem. Désaccord avec C : le Lot plutôt qu'une recherche multiple.
