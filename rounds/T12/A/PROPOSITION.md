# T12 — Table A, « l'expérience d'abord » : proposition

Sièges : Léa (design), Marc (Power Fx), Sofia (SharePoint), Paul (patrimoine), Inès (accessibilité). Formules en-US, comme les YAML d'écran. Code complet : `annexe_formules.md`. Emblèmes : `emblemes.md`, `emblemes_apercu.png`, `garde_apercu.png`.

## Débat : les trois désaccords les plus nets
1. **Emblèmes de la garde.** Léa voulait une couleur vive par métier, comme les conteneurs de Melina. Paul et Inès : cinq teintes sortent de la charte, et la couleur ne doit pas être le seul indice (« un technicien reconnaît un extincteur, pas un rouge »).
   *Tranché* : la forme d'abord, une seule famille de couleurs, et **un détail chaud par emblème** (#E39A4B) comme signature. Léa obtient la plaque pleine et le tracé animé.
2. **Fil d'Ariane.** Léa proposait un HtmlText, au texte fluide. Marc et Inès : ses marges et sa police sont imprévisibles, et un segment ne reçoit ni clic ni focus.
   *Tranché* : des Labels placés par une UDF `LargeurTexte`, avec une tolérance de ±4 px.
3. **Journal.** Sofia : « les 50 versions de HEL-ISE suffisent ». Marc : réutiliser Heloise. Paul : il faut lire *qui, quoi, pourquoi* dans l'appli, historique V2 compris.
   *Tranché* : une petite liste `MIHA - Journal des locaux` pour les champs ; les changements d'utilisation restent dans Heloise, comme en V2 ; l'onglet Journal fusionne les deux ; les versions restent le filet de sécurité. Sofia obtient qu'aucune colonne ne soit ajoutée aux listes existantes.

## Les 19 remarques

### 1. Page de garde : les logos
- **Diagnostic** : `garde_svg()` (miha.py:122-142) dessine des poubelles multicolores. C'est hors charte, et le sens est faux.
- **Solution** :
  - On garde la composition de Melina : le sigle H au centre, les anneaux.
  - Cinq **plaques** sont posées sur l'anneau r 285, à −58°, −29°, 0°, 29° et 58°. Chacune : disque #0A2A33, anneau #009E99, emblème 48 px, libellé 16 semibold. Un rayon pointillé la relie au sigle.
  - Les plaques sont **cliquables** (`gar_btnM1..5`, `TabIndex 0`) : `Set(gNav, Patch(gNav, {Metier: "incendie"})); If(gC1 && gC2 && gC3 && gGardeMin, Navigate(Scr_Pole, ScreenTransition.Fade))`. Sans clic, la garde part seule.
- **Test** : à 1366 px, « Sécurité incendie » (16 px) finit vers x 1300. Tab atteint les cinq plaques.

### 2. Symbole du métier dans l'en-tête
- **Solution** :
  - UDF `EmbSvg(cle, encre, chaud)`, qui lit la formule nommée `Emblemes`.
  - Après la marque, une **pastille métier** : emblème blanc 24 px, titre 11 semibold, trait chaud de 2 px dessous. Un clic ramène au choix du pôle.
  - Sur l'en-tête vert, le détail reste #E39A4B dans les deux thèmes (4,56:1, contre 2,41:1 pour #B8610F). Nouveau jeton : `ChaudSurMarque`.
  - Le même emblème sert dans le menu, sur Scr_Pole et sur la garde.

### 3. Menu élargi
- **Diagnostic** : `rail()` élargit les galeries (`If(gRail, 232, 56)`), mais leurs enfants ont été collés dans un modèle de 56 px, où Studio les a ramenés : les libellés se posent sur les icônes.
- **Solution** : deux couches de largeur fixe.
  - Un rail replié de 56 px, avec une seule galerie de 7 entrées ; l'entrée active est en accent et garde son détail chaud.
  - Un panneau ouvert de 248 px (`Visible = gRail`), posé au-dessus du contenu :
    - libellé `Width = Parent.TemplateWidth - 68`, `Wrap false` ;
    - « En préparation » et un carré chaud pour les métiers non prêts ;
    - un voile `gPal.Scrim` qui referme le panneau au clic.
- **Test** : ouvrir et fermer le menu ; « Sécurité incendie » tient sur une ligne.

### 4. Thème vert sombre
- **Diagnostic** : la palette est juste. Trois choses empêchent de l'obtenir :
  - `gPal` n'est posé que dans `Scr_Garde.OnVisible` : un aperçu lancé ailleurs n'a aucune couleur ;
  - la bascule est une icône muette ;
  - chaque bascule lève « division par zéro ». Les seules divisions par une variable (`247 / n`, `860 / n`) sont en principe protégées par `If(IsEmpty(b), …)` : la cause reste à nommer.
- **Solution** :
  - `App.OnStart : Set(gSombre, true); Set(gPal, PalSombre)`, et `If(IsBlank(gPal), …)` dans chaque `OnVisible`.
  - `Max(n, 1)` aux deux diviseurs.
  - `App.OnError` pour nommer la source (voir 19).
  - Un bouton libellé « Thème clair » ou « Thème sombre ».
- **Test** : un aperçu lancé depuis Scr_Etage est vert sombre ; après 10 bascules, `colErreurs` est vide.

### 5. Coupe des grands sites
- **Diagnostic** :
  - Silhouette : 10 px par bloc à Jolimont, un pas fixe de 8 px, et des traits pleine largeur (miha.py:303) qui découpent les sous-sols.
  - Coupe : `cou_galTours` (verticale, `WrapCount 23`) ne pose que 10 colonnes.
- **Solution** :
  - Silhouette : interstice de 1 px dès 10 blocs, pas `Min(8, RoundDown(64 / (H0 + 1), 1))`, plus de traits pleine largeur.
  - Coupe : `cou_galTours` devient **horizontale** (`TemplateSize = locGeo.P`, sans `WrapCount`). Hauteur d'étage : `R = Min(36, RoundDown(440 / (H0 - L0 + 1), 0))`.
- **Test** : Jolimont (23 libellés alignés, un clic sur EBT choisit EBT), Kennedy (13), HDN (1).

### 6. Changer de métier quand un site est choisi
- **Solution** : un dialogue `dialogue(P)` de 11 contrôles, sur la coupe et l'étage. Il s'ouvre si `!IsBlank(gNav.Site)` et que le métier change.
  - Titre « Ouvrir Sécurité incendie » (Heading2), puis « Vous êtes sur Jolimont, bloc A, rez-de-chaussée ».
  - **Rester ici** (action primaire, reçoit le focus) : `Set(gNav, Patch(gNav, {Metier: gDlg.Cle}))`. Un métier sans vue d'étage ouvre la coupe, bloc et étage gardés.
  - **Choisir un autre site** vide le site, le bloc et l'étage, puis `Navigate(Scr_Site)`.
  - **Annuler**, et une case « Toujours garder l'emplacement pendant cette session ».
  - Pendant le dialogue, les autres `TabIndex` valent `If(IsBlank(gDlg.Cle), 0, -1)`.
- **Risque** : `SetFocus` vise un contrôle qui devient visible dans la même formule.

### 7. Toutes les informations du local
- **Diagnostic** : 6 champs affichés sur une quarantaine. `If(l.'Existe?', …)` traite un texte comme un booléen (miha.py:759).
- **Solution** :
  - Le panneau de Scr_Etage devient un **résumé** de 8 champs, avec un bouton « Fiche complète ».
  - Nouvel écran **Scr_Local** :
    - une galerie `WrapCount 3`, rangée en colonnes : Identité et Dimensions | Usage et Sécurité | Techniques et Projet ;
    - les champs viennent de la table `ChampsLocal` {k, lib, sec, typ, edit, col, rg} : 31 champs, plus le QR ;
    - un champ vide affiche « à compléter » ;
    - le projet se lit par `LookUp('Liste des projets', ID = gLocal.Project_Info.Id)`, seule lecture ajoutée.
- **Test** : CHJ/A/N00/003 et 004 ; type réel des colonnes Oui/Non.

### 8. Carte des influences externes
- **Solution** : sur Scr_Local, une carte « Influences externes (RGIE) ».
  - 17 cases, une par famille, triées par `OrdreAffichage` : code, famille, libellé court.
  - Une valeur hors normale reçoit une barre chaude ; une famille non saisie, un « — ».
  - Un clic sur une case montre les conditions, les exemples et les références RGIE dans un Label `Live`.
  - Lecture : `Filter('HEL-ISE_Influences_Externes', StartsWith(Title, CleInfl(gLocal.Title)))`, puis `Local.Value = gLocal.Title`, car le titre omet le bloc.
  - Si le local n'a rien : « Saisies pour 2 locaux seulement (CHJ/A/N00/001 et 002) ».

### 9. Aucun constat pour les locaux
- **Solution** : retirer `eta_btnConstat`. Les constats restent au métier Entretien, et « Fiche complète » devient l'action primaire.
- **Question à Anand** : s'il voulait dire « on n'en voit aucun », il faut brancher la source « Remarques Entretien ».

### 10. Modifier les informations du local
- **Solution** :
  - Un bouton « Modifier », visible si `DataSourceInfo('HEL-ISE', DataSourceInfo.EditPermission)`.
  - En mode édition, la même galerie montre un `TextInput`, un `DropDown` (`Choices('HEL-ISE'.'Type de Sol')`…) ou un choix Oui/Non. Le code, l'étage et Item_ID restent figés.
  - « Vérifier » affiche `colDiff` (avant → après) et exige un motif : « écrire, c'est relire ».
  - « Enregistrer » :
    1. relit la ligne par `ID`, et refuse si `Modified` a changé ;
    2. fait un seul `Patch` ;
    3. corrige `colLocaux` ;
    4. écrit le journal.

    Le bouton est désactivé pendant l'écriture, sous `IfError`.
  - Les influences se modifient dans leur carte.
- **Risque** : écriture réelle. Les essais se font sur CHJ/A/N00/001, 001.1 et 002 (déjà « test »), avec l'accord d'Anand.

### 11. Modifier l'utilisation des locaux
- **Solution** : Heloise, ouvert depuis l'étage chargé, sans `alldata`.
  - Sur Scr_Etage, « Sélectionner » coche des locaux (`colSel`), puis « Changer l'utilisation ».
  - Nouvel écran **Scr_Usage**, une ligne par local : nouveau nom, nouveau service (ComboBox ou texte libre), type de local facultatif. S'y ajoutent « Même service pour tous » et le projet en exécution (comme V2).
  - « Enregistrer » écrit 1 Request (`Text(dernier ID + 1, "0000")`), n Details, n `Patch` dans HEL-ISE et le journal.
  - Le récépissé PDF et le mail suivront, quand l'écran Heloise de V3 sera libéré de ses références croisées.
- **Test** : le format reste celui de V2 (`Room_Number` = code complet), et V2 relit la demande.

### 12. Plan d'architecture PRISME de l'étage
- **Solution** :
  - `colPrisme` (`'Est le dernier' = true`, 288 documents) est lu une fois, en parallèle du premier étage.
  - Plan de l'étage : `BU.Value = site/bloc/étage` et `Disc_Type.Value` dans `ARC-PAR` ou `ARC-SER`, ARC-PAR en tête.
  - Sans local choisi, le panneau de droite montre **l'étage** : la vignette `Thumbnail.Large`, « Plan d'architecture · indice B · 22 avril 2014 » et « Ouvrir le PDF » (`Launch`).
  - Sans plan, un texte le dit.
- **Risque** : vignette PDF absente ; un texte la remplace. Tester CHJ/A/N00.

### 13. Recherche plus simple
- **Solution** : `Cible(saisie, gNav)` découpe la saisie en jetons, séparés par une espace ou « / ».
  - Site facultatif ; bloc sans casse ; étage `+1`, `01`, `N01`, `-2`, `S-2`, `RDC`, `1b` ; local complété à 3 chiffres.
  - Un jeton seul de 3 chiffres désigne un local de l'étage courant. La plage est contrôlée (« le bloc C va de S-1 à N03 »).
  - Des **suggestions** en clair apparaissent sous le champ (« Jolimont · bloc A · 1er étage (N01) · local 012 »), avec les blocs qui commencent par la saisie.
- **Test** : `A +1`, `a/01/12`, `adg 0`, `KEN/B/+7`, `Z +1`. Une pause après « A » ne doit pas naviguer.

### 14. Journal des modifications
- **Solution** :
  - Chaque enregistrement écrit une ligne par champ modifié : `Collect` de `colDiff` dans la liste journal (annexe L).
  - L'onglet Journal fusionne `Title = gLocal.Title` (journal) et `Room_Number = gLocal.Title` (Heloise Details, ce qui inclut l'historique V2).
  - Chaque ligne donne la date, l'auteur, « Type de sol : Tapis → Carrelage » et le motif.
- **Risque** : si le Patch réussit et que le journal échoue, un bouton « Reprendre » apparaît (`colDiff` est gardé).

### 15. Espaces du fil d'Ariane
- **Diagnostic** : `Len(txt) * 8.4 + 6` (miha.py:363) surestime la largeur : environ 140 px pour 100 px réels.
- **Solution** :
  - `LargeurTexte` additionne la chasse Segoe UI de chaque caractère par classe (étroites 0,25 em ; f r t espace 0,36 ; m w 0,84 ; majuscules 0,64 ; chiffres 0,56 ; autres 0,53).
  - Mise en page : `Width = LargeurTexte + 4`, puis 8 px, le trait de cote, 8 px.
  - Au-delà de 220 px, le texte finit par « … ».

### 16. Garder le style dans les nouveaux écrans
- **Solution** : tout écran passe par `ecran_travail(P, titre, fil, enfants)`. Un `tools/lint_miha.py` vérifie : couleurs en dur hors garde, tailles de la charte (11 au minimum), `AccessibleLabel` et `TabIndex 0` sur chaque cible, emojis, propriétés refusées au collage, budget de contrôles.

### 17. Passer sur chaque pôle
- **Solution** : une recette de 8 pôles × 4 écrans × 2 thèmes. Ce que les données laissent prévoir :
  - **Pôles sans bloc** : PO6, PO7 et HEL n'en ont aucun, et PO7 aurait 14 rangées de tuiles vides. Scr_Site passe donc en **liste compacte**, et un site sans coupe ouvre sa carte d'identité.
  - **Ordre** : les sites qui ont des blocs passent en premier.
  - **À signaler** : deux sites CHA au pôle 2, et MAU absent de la Liste des sites.

### 18. « Services » à la place de « Locaux · en préparation »
- **Diagnostic** : `k = "locaux" || gNav.Metier <> "locaux"` (miha.py:626) crée la tuile en double.
- **Solution** :
  - Des tuiles explicites : Locaux, Services, et le métier s'il n'est pas Locaux.
  - « Services » ouvre l'onglet « Services · n » de Scr_Etage : `GroupBy(lignes, Service, L)`, puis le nombre de locaux, la somme des m², la part de l'étage (barre) et la surface moyenne.
  - Un clic sur un service filtre les locaux.
- **Test** : sur CHJ/A/N00, la somme des m² égale la surface totale.

### 19. Débogage complet
- **Solution** :
  - **Erreurs** : `App.OnError` collecte `FirstError.Source`, `.Observed` et `.Message` dans `colErreurs`, et affiche un message calme (annexe B).
  - **Corrections** : `Existe?`, tuile en double, `WrapCount`, diviseurs ; `"# ##0"` devient `Text(x, "#,##0", "fr-BE")` ; `cou_galEtages.Height` ne lit plus `Self.AllItems` ; le minuteur de garde passe de `AutoStart` à `Start = gGardeGo`.
  - **Accessibilité** : tailles 9 et 10 portées à 11, focus de 3 px, titres de section en Heading2, suggestions en `Live`.
- **Test** : Monitor pendant la recette 17, et Narrateur sur Scr_Local.

## Ordre de mise en œuvre
Chaque étape est une version nommée, jamais publiée.
1. Version « avant-T12 ».
2. Socle App.Formulas, éprouvé sur un écran témoin : `OnStart`, `Max(n,1)`, `OnError`, jetons, `Emblemes`, `LargeurTexte`, `Cible`, `ChampsLocal`.
3. Générateur : `entete`, `rail`, `dialogue`, `ecran_travail` et le lint. On régénère les quatre écrans.
4. Garde (1).
5. Site et coupe (5, 17, 18).
6. Étage : Services, plan, sélection, retrait du constat (18, 12, 9).
7. Scr_Local en lecture (7, 8, 14).
8. Liste journal, puis édition (10, 14).
9. Scr_Usage (11).
10. Recette des pôles (17, 19).

## Changements SharePoint (liste exacte)
**1. Créer la liste `MIHA - Journal des locaux`** (site masterplan), pour le journal (14) :

| Colonne | Type | Index | Raison |
|---|---|---|---|
| Titre (Title) | texte : code complet du local | **oui** | lecture `Title = code` déléguée au-delà de 5 000 lignes |
| ItemIdLocal | nombre entier | non | lien qui survit à un changement de code |
| Champ | texte | non | libellé lisible du champ |
| Avant, Apres | texte multiligne brut | non | valeurs longues |
| Motif | texte | non | le pourquoi |
| Origine | choix : Modification ; Changement d'utilisation ; Influences externes | non | filtrer par type |
| Lot | texte (GUID) | non | regroupe un enregistrement |
| Demande | texte | non | numéro Heloise |

Versions désactivées (ajout seul), permissions héritées. Retour arrière : supprimer la liste ; rien ne s'y réfère.

**2. Aucun autre schéma touché.** HEL-ISE, Influences, REF, Heloise, PRISME et projets restent tels quels. Aucun index ajouté : Title de HEL-ISE l'est déjà.

**3. Nouvelles écritures de données, toutes journalisées** : HEL-ISE ; Heloise (format V2) ; Influences (titre `SITE/ETAGE/NUM - FAM` existant).

Le rapport à Anand se lit par `Created >= date` sur le journal. Rien n'est écrit dans TETRIS.
