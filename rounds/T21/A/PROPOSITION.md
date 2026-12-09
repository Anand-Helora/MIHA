# T21, table A : module Projets, lot 2 (Pilotage, vue projet, mise à jour, export), tour 1

10 décembre 2026, nuit. Appli MIHA, dossier `/home/claude/norah`. Rien n'a été collé dans Studio, rien n'a été publié, aucune
écriture SharePoint n'a été faite. Les données affichées dans les maquettes viennent de `rounds/T17/data/` : tout chiffre est
calculé par les formules du YAML. Aucun montant n'est saisi à la main.

## 0. Livrables (`rounds/T21/A/`)

| Fichier | Contenu |
|---|---|
| `t21_a.py` | `formules(en)` (couche de données et de calcul, lectures), `ecran(nom, yaml)` (deux textes de `Scr_ProjParam`), `nouveaux()` (`Scr_Projets` remplacé, `Scr_ProjMaj` ajouté), `barre_vues(P, active)` (barre des vues commune, pour la table B) |
| `essai_a.py` | essai complet, qui finit par « Résultat : OK » (§9). `--maquettes` rend en plus les PNG depuis le YAML |
| `SPEC_FLUX_EXPORT.md` | flux `MIHA_Projets_ExportExcel` : déclencheur, entrées, étapes, connexions, réponse, ce qu'il faudra coller |
| `SPEC_FLUX_JUSTIFICATIF.md` | flux `MIHA_Projets_Justificatif`, même plan |
| `a1…a7*.png` | 17 maquettes 1366 × 768 rendues depuis le YAML (12 sombres, 5 claires), toutes regardées (§9.2) |

Commande : `python3 -B rounds/T21/A/essai_a.py` (environ 1 min 30 s) ; `--maquettes` ajoute environ 1 min.

---

## 1. Profils et regards appliqués

### 1.1 Agent `code-architect` : s'insérer dans ce qui existe

| Étape du profil | Ce que j'en fais |
|---|---|
| Analyse des motifs | J'ai repris la chaîne de génération telle qu'elle est (`tools/miha_t20.py`, puis `t21_a.formules/ecran/nouveaux`, puis `bloc`), les aides de `tools/miha.py`, et l'en-tête, le rail, le voile et les `insecables` de `rounds/T20/F/t20.py`, importé par chemin (`_charge`). J'ai aussi repris le motif « source lue entière puis collection propre » de T20 (`colParamSrc` vers `colParam`), les UDF pures d'App.Formulas (`BlocsDe` lit déjà une collection), les types (`TNav := Type(…)`), et `bouton` + libellé + fond. |
| Architecture la plus simple | Une seule couche de calcul en App.Formulas, faite de fonctions pures sur `colProj`. Aucun total n'est stocké : chaque écran recalcule sur la collection (au plus 500 lignes), donc pas de cache à tenir à jour. Trois fonctions de comportement seulement (`ProjetsCharger`, `ProjOuvrir`, `ProjExportLire`). Ce sont les seules à lire SharePoint. |
| Plan d'implémentation | Types (`TProj`, `TProjs`), puis tables fixes, calculs (R1 à R6, A à D), lectures, `Scr_Projets` (lecture seule de bout en bout), puis `Scr_ProjMaj` (seul écran qui écrit), puis essai et maquettes. |
| Frontières | **Lecture** : `App.Formulas` (couche A). **Écriture** : `Scr_ProjMaj` seulement, deux listes seulement. **Dessin** : chaque écran. La table B consomme la couche sans la redéfinir (§3). |

Décision d'architecture forcée par la mesure : le premier `Scr_Projets` complet comptait **502 contrôles** (le plus gros écran
de v9 en compte 160). J'ai donc mis les rangées répétées en galeries (phases, montants, règles, dates, natures) et déplacé la
mise à jour et le dépôt sur un écran à part, `Scr_ProjMaj` (préfixe `pmj`, prévu par le contrat). Résultat : `Scr_Projets` a
317 contrôles et `Scr_ProjMaj` 160.

### 1.2 Agent `a11y-architect` : WCAG 2.2 AA dans Power Apps canevas

- **Nom, rôle, valeur** : chaque surface cliquable (`bouton`) porte un `AccessibleLabel` qui dit l'objet, l'état et l'effet
  (« Jolimont, 25 projets, affiché à droite », « Point d'attention B, Estimation revue au-delà du budget : 10 projets. Voir la
  liste »). Chaque champ porte un libellé qui dit le format attendu (« Budget TVAC, nouvelle valeur, en euros TVAC. Laissé vide :
  inchangé ; le mot vide efface la valeur. »). Chaque galerie a son `AccessibleLabel`. Les crans de phase sont des images, avec
  « Phase Exécution, 4 sur 4 » (`ProjCransTexte`). L'essai le vérifie (§9, point 8).
- **Titres** : un `Heading1` par écran, des `Heading2` pour le panneau, la vue projet, le formulaire et l'export.
- **Statut annoncé** (4.1.3) : `Live = Polite` sur le titre du panneau, le sous-titre et les messages ; `Assertive` sur le
  compte rendu d'enregistrement.
- **Focus** (2.4.7, 2.4.11) : `FocusedBorderThickness` 2 (3 sur les boutons pleins), couleur `Focus` de la palette. Rendu dans
  `a7_clavier_focus_kennedy_sombre.png` depuis les propriétés du YAML. Ordre : en-tête, rail, vues, export, paramètres, phases,
  colonne comparée, hôpitaux, panneau.
- **Cibles** (2.5.8) : lignes de 31 à 52 px, boutons de 30 à 36 px de haut, icônes cliquables de 32 × 32.
- **La couleur n'est jamais seule** (1.4.1) : une phase se lit par la position des crans **et** par le mot ; un point
  d'attention par sa lettre (A à D) **et** sa couleur ; « vide » est un mot en italique ; un taux au-delà de 100 % est en rouge
  **et** chiffré ; une fin dépassée a une icône **et** une phrase.
- **Saisie** (3.3.1, 3.3.3) : un champ illisible a un bord Danger **et** est nommé dans « À compléter : Budget TVAC
  illisible » ; rien n'est deviné. 3.3.7 (pas de double saisie) : la nature, le motif et le fichier sont saisis une fois pour toute
  la mise à jour.
- **Pas de bouton grisé quand une action est interdite** : sans droit, « Mettre à jour » est **absent** et une phrase dit
  pourquoi (convention de T20). Un bouton grisé ne sert que quand il manque une saisie (« Enregistrer »), avec la liste de ce qui
  manque.

### 1.3 Skill `frontend-design-direction` : contrat de conception et finition rendue

| Question | Réponse |
|---|---|
| Rôle | Comparer les hôpitaux, descendre au projet, mettre à jour, sans perdre la vue d'ensemble |
| Public, ce qu'il lit d'abord | Haute direction : le panneau Groupe (phases, 4 montants n/N, points A à D). Direction de Département : sa ligne d'hôpital, puis ses projets. Encodeur : la vue projet et « Mettre à jour ». |
| Ton | outil de bureau d'études : calme, dense mais lisible, une idée par zone ; le style MIHA tel qu'il est (`gPal`, icônes trait, en-tête et rail communs), rien de neuf « en plus » |
| Détail qui fait la signature | les **crans de phase** (4 cases de 7 × 8 au pas de 10, `AccentTexte` allumés, `TraitFort` éteints, suivis du mot), partout : onglets du panneau, listes, vue projet, formulaire |
| Contraintes | Power Apps canevas, 1366 × 768, Segoe UI, YAML collé dans Studio, App.Formulas en FR |
| Action principale | clic sur une ligne d'hôpital ou de bassin |

Le tableau des états (chargement, vide, erreur, partiel, succès, droits) est au §6, avec la maquette qui montre chacun. **Limite
assumée** : le skill demande un fichier JSON de preuves et son vérificateur. La consigne limite les livrables de ce dossier à une
liste fermée. Je n'ai donc pas écrit ce fichier : les preuves sont le tableau du §6 et les 17 PNG. Les maquettes sont rendues
avec Inter, un peu plus large que Segoe UI : un texte qui tient ici tient dans Studio.

### 1.4 Regard du contrôleur de gestion (gestion financière hospitalière)

- **Règles de calcul** : R1 à R6 de T17 et points A à D de T18 C, écrits une fois (`ProjSomme`, `ProjNb`, `ProjComp`,
  `ProjTaux`, `ProjEcart`, `ProjRegle`), et rendus identiques aux totaux de référence (§7).
- **Couverture n/N partout** : chaque somme est suivie de son n/N, chaque taux de « sur n ». « 0 comparable » est écrit en toutes
  lettres.
- **Vide différent de 0 €** : une somme sans montant renseigné vaut « non renseigné », jamais « 0 € ». Le 0 € de 000209
  s'affiche « 0 € » et déclenche C (`a7`).
- **Aucun total mélangé** : un compte par règle, jamais additionnés (« un compte par règle, jamais additionnés ; un projet peut
  relever de plusieurs règles »).
- **Piste d'audit** : une ligne de journal par champ changé, avec qui (« Créé par », non falsifiable), quand, avant **relu au
  moment d'écrire**, après, motif, nature, fichier de contrôle et sa date, date de l'événement, et le même numéro de « Mise à
  jour » sur toutes les lignes d'un enregistrement. Les valeurs sont écrites brutes (`1167650`, `2026-12-08`) pour qu'une
  évolution puisse se recalculer plus tard. Une correction d'encodage ne sera jamais comptée comme une évolution (nature).
- **Séparation des tâches** : l'encodeur a le droit de modifier « Liste des projets » **et** de créer dans le journal (sinon :
  lecture seule). L'administrateur change les seuils dans « MIHA - Paramètres ». Ce sont deux listes et deux droits.
  Aujourd'hui, les groupes n'existent pas et les droits sont ceux du site : c'est écrit à l'écran (`Scr_ProjMaj`, colonne de
  gauche).
- **Un seuil douteux n'est jamais deviné** : une valeur illisible, hors limites ou ambiguë (« 10 % » : 0,1 ou 10 ?) donne
  « non calculé » et « — » (essai, état « seuil illisible »).

### 1.5 Regard de la Haute direction

- **Lecture en 10 secondes** (`a1`) : à gauche, les hôpitaux. À droite, trois zones : où en sont les projets (4 cases), combien
  (4 montants avec n/119), ce qui demande une décision (points A à D, chacun avec son nombre et sa règle).
- **Ce qui demande une décision** : les points d'attention sont cliquables et mènent à la liste des projets concernés.
- **Mots compris sans jargon** : « non renseigné », « non calculable », « montant de référence », « rapport au budget, si les
  deux existent et budget > 0 € ». Pas de sigle d'interface, et le mot « Lot » n'apparaît jamais.
- **Confiance** : sous le titre, « 119 projets en cours · montants TVAC · dernier suivi le 08/12/2026 (70/119 suivis) ». Au pied,
  « Lu le 09/12/2026 à 23:40 · Relire » et « Journal des modifications : 0 ligne réelle, 2 lignes fictives exclues des calculs ».

---

## 2. Ce qui est construit

1. **Couche de données et de calcul** (App.Formulas, +18,5 Ko en-US) : types, tables fixes (hôpitaux, phases, statuts, natures,
   points d'attention, lignes du tableau), calculs et formats, et trois lectures :
   - `ProjetsCharger(relire)` : ne fait rien si les données sont prêtes et que `relire` est faux. Sinon, elle lit « Liste des
     projets » (lignes « Projet »), le journal, les justificatifs et « MIHA - Paramètres », chaque lecture sous `IfError`. Elle
     pose ensuite les droits, l'heure de lecture et l'état.
   - `ProjOuvrir(id)` : relit le journal et les justificatifs **d'un** projet (filtres délégables), à chaque ouverture de vue.
   - `ProjExportLire()` : relit le dernier export de l'utilisateur.
2. **`Scr_Projets` = le Pilotage** (remplace l'accueil du lot 1) : titre et confiance ; barre de vues active ; export ;
   Paramètres ; onglets de phase ; tableau des hôpitaux à 4 colonnes (Hôpital, Projets, Budget TVAC n/N, colonne comparée au
   choix : engagé / budget, facturé / budget, écart d'estimation) ; panneau de droite à 3 modes :
   - **Groupe HELORA**, quand rien n'est choisi ;
   - **projets d'une portée**, groupés par phase : hôpital, bassin ou point d'attention ;
   - **vue projet** : identité, 4 montants avec leur état, rapports, points d'attention du projet, onglets Journal,
     Justificatifs, Dates et suivi, précédent et suivant, retour vers l'écran d'origine.
3. **`Scr_ProjMaj`** (nouveau, `pmj`) : mise à jour par l'encodeur, ou dépôt de justificatif (honnête : flux absent). À gauche,
   le projet tel qu'il est dans la liste ; à droite, le formulaire.
4. **Export** : bouton à l'état du jour et panneau aux 5 états, lus dans « Journal des exports ». Aucun flux n'est appelé.
5. **`Scr_ProjParam`** retouché : le texte « Utilisé par » disait « Aucun écran ne lit encore ces valeurs ». Il dit maintenant
   « Lus par le pilotage et la vue projet (points d'attention A à C) et par le planning (horizon, clôturés depuis peu). Le classeur
   exporté les imprimera quand son flux sera installé. ». Le bouton retour s'annonce « Revenir au pilotage du module Projets ».

---

## 3. Contrat pour B (signatures exactes ; syntaxe en-US)

**Règle d'usage** : B lit ces noms et ne les redéfinit pas. B n'écrit dans aucune collection ni variable de A, sauf `gProj`, par
`Set(gProj, Patch(gProj, {…}))`. Tout nom ajouté par B commence par `Pla`, `Atl` ou `Fil`.

### 3.1 Données

| Nom | Type | Contenu |
|---|---|---|
| `colProj` | table de `TProj` | une ligne par ligne « Projet » de la liste (267 dans SharePoint ; toutes phases, clôturés compris) : `{ID: Number (ID SharePoint), Num: Text (n°, Title), FM: Text, Intitule: Text, Phase: Text (valeur de Statut), Site: Text (code), Bassin: Text ("Est", "Ouest", "" pour HEL), Budget, Estim, Engage, Facture: Number (Blank si vide, jamais 0), Debut, Fin, SuiviAu: Date, Source: Text, Le: DateTime ('Modifié')}` |
| `colProjJournal` | table | `{ID, ProjetId, Titre, Champ, Avant, Apres, Motif, Nature, MiseAJour, Fictif: Boolean, DateFichier: Date, DateEvt: Date, Fichier, Site, Le: DateTime, Par}` ; les 500 dernières lignes, complétées par projet à l'ouverture d'une vue |
| `colProjJustif` | table | `{ID, ProjetId, Nom, Titre, Lien, MiseAJour, Nature, DateDoc: Date, Desc, Le, Par}` ; justificatifs seulement, sans dossiers |
| `colParam` | table | la même que `Scr_ProjParam` (T20) : `{Id, Cle, Lib, Desc, Valeur, Defaut, Typ, …}` ; lire avec `ProjSeuil` et `ProjOui` |
| `gProj` | enregistrement | `{Site: Text, Bassin: Text, Phase: Text, Regle: Text, Vue: Text}` ; `""` = pas de filtre ; `Vue` ∈ `"pilotage"`, `"atlas"`, `"planning"`, `"file"` |
| `gProjEtat` | Text | `""` (jamais lu), `"lecture"`, `"pret"`, `"erreur"` ; **aucun chiffre hors de `"pret"`** |
| `gProjLu` | DateTime | heure de la dernière lecture réussie |
| `gProjErreur` | Text | raison de l'état `"erreur"`, y compris le cas d'une lecture qui atteint la limite de 500 lignes |
| `gProjDroit` | Boolean | droit de modifier « Liste des projets » **et** de créer dans le journal |
| `gProjJournalErreur`, `gProjJustifErreur`, `gProjParamErreur` | Text | `""` ou raison ; ces erreurs ne bloquent pas les montants |
| `gProjJournalPartiel`, `gProjJustifPartiel` | Boolean | lecture limitée aux 500 dernières lignes |

### 3.2 Fonctions

```
ProjetsCharger(relire: Boolean): Void          // à appeler dans OnVisible de chaque écran du module (false) ; « Relire » : true
ProjOuvrir(idSp: Number): Void                 // relit journal et justificatifs d'un projet (A l'appelle ; B n'en a pas besoin)
ProjExportLire(): Void
ProjPhaseRang(phase: Text): Number             // Faisabilité 1, Programmation 2, Projet 3, Exécution 4, Clôturé 5, autre 0
ProjCrans(phase: Text): Number                 // 0 à 4 (Clôturé : 4)
ProjEnCours(phase: Text): Boolean              // rang 1 à 4 (R6)
ProjCransSvg(phase: Text, allume: Text, eteint: Text): Text   // image 37 x 8 ; appel type : ProjCransSvg(p.Phase, gPal.HxAccentTexte, gPal.HxTraitFort)
ProjCransTexte(phase: Text): Text              // AccessibleLabel : « Phase Exécution, 4 sur 4 »
ProjBassin(site: Text): Text                   // "Est", "Ouest" ou ""
ProjSiteNom(site: Text): Text                  // « Jolimont »
ProjSiteSous(site: Text): Text                 // « CHJ · La Louvière », « HEL · hors bassin »
ProjMontant(v: Number): Text                   // « 1 167 650 € » ou « non renseigné »
ProjEur(v: Number): Text                       // « 1 167 650 € » (v non vide)
ProjCourt(v: Number): Text                     // « 38,48 M€ », « 642 k€ », « 541 € », « non renseigné »
ProjSigne(v: Number): Text                     // « +5,74 M€ » ou « non calculable »
ProjPct(x: Number): Text                       // 0,575 -> « 57,5 % » ; vide -> « non calculable »
ProjCouv(n: Number, total: Number): Text       // « 13/25 renseignés », « 1/7 renseigné »
ProjDate(d: Date): Text                        // « 30/10/2026 » ou « non renseignée »
ProjNb(t: TProjs, champ: Text): Number         // champ : "Budget", "Estim", "Engage", "Facture"
ProjSomme(t: TProjs, champ: Text): Number      // somme des renseignés ; Blank si aucun (jamais 0)
ProjComp(t: TProjs, champ: Text): TProjs       // comparables : budget > 0 et champ renseigné
ProjNbComp(t: TProjs, champ: Text): Number
ProjTaux(t: TProjs, champ: Text): Number       // Σ champ / Σ budget sur les comparables ; Blank si aucun
ProjEcart(t: TProjs): Number                   // Σ (estimation − budget) sur les comparables
ProjSeuil(cle: Text): Number                   // seuil lu dans colParam ; Blank si illisible, ambigu ou hors limites
ProjOui(cle: Text): Boolean
ProjRegleOk(lettre: Text): Boolean             // le point d'attention est calculable (réglages lisibles)
ProjRegle(lettre: Text, p: TProj): Boolean     // "A" à "D"
ProjSignaux(p: TProj): Text                    // « A B »
ProjRegleTitre(lettre: Text): Text
ProjRegleTexte(lettre: Text): Text             // « estimation revue > budget + 10 %, seuil réglable »
ProjFinDepassee(p: TProj): Boolean             // Fin < aujourd'hui et projet en cours : « date à vérifier, ce n'est pas forcément un retard »
ProjFmProvisoire(fm: Text): Boolean
ProjOrdre(t: TProjs): TProjs                   // phase du cycle, budget décroissant, puis vides par n°
ProjPorteeNom(site: Text, bassin: Text, regle: Text): Text
```

Tables fixes : `ProjSites {Ordre, Code, Nom, Ville, Bassin}`, `ProjPhases {Rang, Nom}` (5 lignes, Clôturé compris),
`ProjStatuts {Ordre, Value}`, `ProjNatures {Ordre, Nom, Aide}`, `ProjRegles {Lettre, Titre}`, `ProjTableau {Type, Code, Nom}`.
Constante : `ProjLimiteLignes = 500`.

**À passer tel quel** : un paramètre `TProj` reçoit un enregistrement de `colProj` sans colonne ajoutée (par exemple `ThisRecord`
dans `Filter(colProj, …)`). Un enregistrement venu d'`AddColumns` risque d'être refusé par le type. Pour une galerie enrichie,
passer `LookUp(colProj, ID = ThisItem.ID)`.

**Écarts avec le bouchon de B** (`rounds/T21/B/bouchon_a.py`) : `ProjPhases` a les champs `{Rang, Nom}` (pas `Phase`) ;
`ProjCouv` accorde « renseigné » au singulier ; `ProjSeuil` rend vide une valeur ambiguë au lieu de la lire ; `colParam` a la forme
complète de T20. `gProj` est posé par `ProjetsCharger` s'il est vide.

### 3.3 Navigation et barre de vues

- Ouvrir un projet depuis B : `Navigate(Scr_Projets, ScreenTransition.None, {locProjet: ThisItem.Num, locOnglet: "dates", locRetour: "planning"})`
  (`locOnglet` : `"dates"` ou `"journal"` ; `locRetour` : `"planning"`, `"atlas"` ou `"file"`). La vue s'ouvre sur l'onglet
  demandé. Le retour mène à l'écran de B. Précédent et suivant ne s'affichent pas : ils n'auraient pas de sens hors de la liste
  d'origine. `gProj` n'est pas touché. Rendu : `a3c`.
- **Barre de vues : fonction partagée** (décision du tour 1), dans le générateur : `t21_a.barre_vues(P, active)`, où `P` est le
  préfixe de l'écran (`pla`, `atl`, `fil`) et `active` ∈ `"pilotage"`, `"atlas"`, `"planning"`, `"file"`. Elle rend 330 × 36 à
  (732, 68), avec les contrôles `{P}_rectVues`, `{P}_rectVueSep1..3`, `{P}_rectVueActive`, `{P}_rectVueBarre`, `{P}_lblVue0..3` et
  `{P}_btnVue0..3`. Un clic pose `gProj.Vue` puis navigue ; la vue active n'a pas d'action. B l'importe au tour 2 ; au tour 1, B
  peut la copier à l'identique.

---

## 4. Géométrie (x, y, l, h sur 1366 × 768)

### 4.1 `Scr_Projets`

| Zone | Position | Contenu |
|---|---|---|
| En-tête, rail | 0, 0, 1366, 56 ; 0, 56, 56, 712 | communs (T20) ; fil « Projets ⊢ Pilotage ⊢ <portée> » ou « … ⊢ <portée> · <n°> » ; portée courte pour un point d'attention : « Point B » |
| Titre | 72, 62, 600, 36 | « Pilotage par hôpital » (21 pt, Heading1) |
| Sous-titre | 72, 98, 650, 22 | « 119 projets en cours · montants TVAC · dernier suivi le 08/12/2026 (70/119 suivis) » |
| Vues | 732, 68, 330, 36 | Pilotage 78 · Atlas 58 · Planning 82 · File de travail 112 |
| Export | 1092, 68, 214, 36 | icône et libellé selon l'état du jour |
| Paramètres | 1314, 68, 36, 36 | icône réglages, vers `Scr_ProjParam` |
| Phases | 72, 122 ; onglets à 120 (92), 212 (124), 336 (150), 486 (92), 578 (118), h 30 | « Toutes 119 », « Faisabilité 26 »… ; soulignement 2 px |
| Tableau | 72, 160, 472, 592 | en-tête 40 ; 12 lignes de 44 ; colonnes : nom 16 ou 30 à 188 ; projets 186 à 234 ; budget 236 à 346 ; jauge 356 (36 × 4) ; taux 394 à 466 |
| Panneau | 560, 160, 790, 592 | un seul des modes ci-dessous |
| Groupe | titre (578, 172) ; phases : galerie horizontale (578, 260, 760, 52), cases de 182 au pas de 190 ; montants : galerie (578, 374, 754, 128), lignes de 32 ; points d'attention : galerie (578, 538, 754, 160), lignes de 40 ; pied (578, 706) |
| Liste | titre (578, 172) ; bandeau 4 montants (560, 230, 790, 58) ; en-têtes (560, 292) ; galerie (560, 317, 790, 433), lignes de 31 : crans 16, n° 64, site 118, intitulé 118 ou 160, budget 524 à 620, colonne comparée 624 à 720, règles 730 |
| Vue projet | barre 0 à 44 (retour, « 16 / 25 », précédent, suivant) ; identité 50 à 120 ; montants (578, 288, 754, 62), cases de 188 ; rapports (578, 352) ; points d'attention (578, 372) ; onglets 396 à 430 ; contenu (578, 438, 754, 224) ; message (578, 666) ; pied 700 à 744 (« Mettre à jour » 150, « Déposer un justificatif » 210, suivi à droite) |
| Export | 934, 110, 416, 300 | au-dessus du panneau ; voile transparent derrière (une image : `emit_screen` ne réordonne pas une image) |

### 4.2 `Scr_ProjMaj`

| Zone | Position | Contenu |
|---|---|---|
| Titre | 72, 62, 900, 36 | « Mettre à jour · projet 000021 » ou « Déposer un justificatif · projet 000208 » ; intitulé dessous |
| Retour | 1132, 68, 218, 36 | « Revenir au projet » (sans enregistrer) |
| Projet (gauche) | 72, 160, 472, 592 | n°, intitulé, crans, phase, N° FM, lieu ; « Valeurs actuelles dans la « Liste des projets » » (7 lignes de 32) ; relecture ; qui écrit |
| Formulaire | 560, 160, 790, 592 | fichier (578, 230, 300) ; date du fichier (890, 230, 130) ; date de l'événement (1032, 230, 140) ; « Reprendre le fichier » (1182, 230) ; natures : galerie 3 × 2 (578, 288, 756, 68) ; champs : 7 lignes de 34 dès y 380 (libellé 578, actuelle 710 à 830, nouvelle 842, 170) ; motif (1032, 380, 300, 72) ; justificatif (1032, 454 à 558) ; rappels (1032, 562, 300, 82) ; pied dès y 646 (résumé, manques, « Réessayer le journal », « Annuler » 92, « Enregistrer » 108) |
| Dépôt | 560, 160, 790, 592 | cadre pointillé (578, 220, 560, 96) : « Le flux de dépôt n'est pas encore installé… » ; « Quand il sera installé » ; « Revenir au projet » |

---

## 5. Textes exacts (principaux)

- Groupe : « Où en sont les projets · phase actuelle · cliquez pour filtrer » ; « Montants TVAC · somme des seuls montants
  renseignés ; un vide n'est jamais compté 0 € » ; colonnes « Montant · Somme · Renseignés · Rapport au budget, si les deux
  existent et budget > 0 € » ; rapports « montant de référence », « écart +5,74 M€ sur 12 projets », « 57,5 % du budget, sur 41
  projets » ; « Points d'attention · un compte par règle, jamais additionnés ; un projet peut relever de plusieurs règles » ;
  règles « Engagé supérieur au budget / engagé > budget + 0 %, seuil réglable », « Estimation revue au-delà du budget /
  estimation revue > budget + 10 %, seuil réglable », « Donnée à vérifier / budget à 0 € avec une estimation, ou facturé >
  engagé », « En exécution sans aucun montant / aucun des quatre montants renseigné » ; réglage illisible : « non calculé : réglage
  illisible ou absent dans « MIHA - Paramètres » » et « — ».
- Liste : « Intitulé · groupés par phase, budget décroissant » ; en-tête de groupe « Exécution   11 projets » ; montant vide
  « vide » ; « Aucun projet en cours pour cette portée en Exécution. »
- Vue projet : « non renseigné » / « renseigné » sous chaque montant ; « Engagé / budget 51,0 %    Facturé / budget 30,9 %
  Écart estimation − budget non calculable » ; journal vide : « Aucune modification réelle enregistrée pour ce projet. », puis
  « Chaque mise à jour s'inscrira ici, en un bloc « Mise à jour du jj/mm/aaaa à hh:mm · n changements » : sa nature, son auteur,
  son motif, ses changements (avant → après) et son justificatif. La liste contient 1 ligne fictive pour ce projet : masquée,
  exclue des calculs. » ; bloc fictif « Ligne fictive · fichier du 03/12/2026 · 1 changement » + FICTIF, « Nature : vide · Anand
  Reckem · DEMO_CHJ_Controle_budgetaire_2026-12-03.xlsx », « Estimation revue TVAC : 120 000 € → 135 000 € », « … · exclue de tout
  calcul » ; échéance « Fin dépassée : date à vérifier, ce n'est pas forcément un retard » ; lecture seule « Lecture seule : mise à
  jour réservée à ceux qui peuvent modifier la liste et écrire au journal. »
- Formulaire : « Nature du changement  requise · une seule pour toute la mise à jour » ; « Justificatif · demandé si un montant
  monte ou baisse, jamais exigé » ; « Le dépôt depuis MIHA n'est pas encore installé (flux absent) : aucun fichier n'est joint.
  L'enregistrement n'en dépend pas. » ; « L'« avant » est relu dans la liste au moment d'enregistrer. Un vide reste vide : il n'est
  jamais écrit 0 €. Chaque changement est inscrit au journal à votre nom. Tapez « vide » pour effacer une valeur. Quitter cet écran
  abandonne la saisie. » ; pied « 2 changements · 2 lignes de journal » / « À compléter : … » / « Prêt à enregistrer. ».
- Comptes rendus : succès « Mise à jour enregistrée : 2 changements, inscrits au journal (Mise à jour du 09/12/2026 à 23:40). »
  (affiché dans la vue projet) ; conflit « Ce projet a été modifié par <nom> le <date> pendant votre saisie : rien n'a été écrit. La
  colonne « Valeur actuelle » montre maintenant la liste ; vérifiez vos saisies, puis enregistrez de nouveau. » ; échec
  « Enregistrement impossible : rien n'a été écrit dans la liste. Détail : … » ; journal incomplet « Montants enregistrés dans la
  liste, mais n ligne(s) de journal sur m n'ont pas pu être écrites : le journal est incomplet. « Réessayer le journal » les écrit
  de nouveau. »
- Export : « Lancer un export depuis MIHA n'est pas encore possible : le flux d'export n'est pas installé. Ce panneau montre l'état
  du dernier export lancé à votre nom (en cours, prêt, à vérifier, erreur), lu dans le « Journal des exports ». » ; « Aucun export
  lancé à votre nom. »

---

## 6. États

| État | Déclencheur | Ce qui s'affiche | Maquette |
|---|---|---|---|
| Chargement | entrée dans le module (`gProjEtat = "lecture"`) | structure fixe, noms des hôpitaux, « … » à la place des chiffres, onglets sans nombre, panneau « lecture de la « Liste des projets »… » et sa barre ; voile de T13 C pendant la lecture | `a6` |
| Erreur de lecture | liste absente, refus, ou **lecture qui atteint 500 lignes** | « Lecture impossible », raison, « Aucun montant ni aucun compte n'est affiché : rien n'est supposé à leur place. », « Réessayer » ; « — » au tableau | `a6b` (clair) |
| Lecture partielle | journal ou justificatifs illisibles ; réglages illisibles | les montants restent ; « journal illisible : … » au pied ; « Justificatifs illisibles : … » dans l'onglet ; règle « non calculée » et « — » | essai |
| Vide | journal sans ligne réelle ; aucun justificatif ; portée sans projet | ce qui manque et ce qui s'écrira ici | `a3`, `a3d` |
| Partiel (données) | montants vides | « non renseigné », « vide », n/N, « non calculable · 0 comparable » | `a1`, `a2`, `a3c` |
| Lecture seule | pas de droit de modifier la liste ou de créer au journal | « Mettre à jour » absent, cadenas et phrase ; dépôt présent (tout le monde) ; formulaire remplacé par une explication | `a3d`, `a4b` |
| Saisie incomplète | nature, date de l'événement, motif, fichier (Contrôle budgétaire), changement manquant ; valeur illisible | « À compléter : … » en Danger ; « Enregistrer » inactif | `a4` |
| Conflit | « Modifié » de l'élément ≠ celui de l'ouverture | rien n'est écrit ; valeurs actuelles relues ; message | essai |
| Erreur d'écriture | Patch du projet refusé | rien n'est écrit ; message avec le détail | essai |
| Journal incomplet | une ligne de journal refusée après le Patch du projet | lignes gardées (instantané complet) ; « Réessayer le journal » ; aucun nouvel enregistrement tant que le journal n'est pas complet | essai |
| Succès | enregistrement complet | retour à la vue projet, message vert, journal relu, nouveau bloc en tête | essai (le succès n'est pas rendu : il faudrait taper un montant) |
| Export | 0 ligne / En cours / Prêt / À vérifier / Erreur | §5 de `SPEC_FLUX_EXPORT.md` | `a5`, `a5b` (SIMULÉ), `a5c` (SIMULÉ) |

---

## 7. Calculs (formule et résultat sur `rounds/T17/data/`)

Périmètre `t = Filter(colProj, ProjEnCours(Phase))` : **119** projets. L'essai lit les totaux de référence dans
`rounds/T17/CONSIGNE.md` et `rounds/T21/CONSIGNE.md` (il ne les écrit pas), les recalcule en Python, puis les fait calculer par les
formules du YAML. Les trois séries sont identiques.

| Indicateur | Formule | MIHA |
|---|---|---|
| Budget TVAC | `ProjSomme(t, "Budget")`, `ProjNb(t, "Budget")` | 38 483 768 € · 57/119 (affiché « 38,48 M€ 57/119 ») |
| Estimation revue | idem `"Estim"` | 19 558 928 € · 24/119 |
| Engagé | idem `"Engage"` | 18 159 750 € · 41/119 |
| Facturé | idem `"Facture"` | 5 123 562 € · 45/119 |
| Écart (R2) | `ProjEcart(t)` sur `ProjComp(t, "Estim")` | +5 744 718 € sur 12 |
| Engagement (R3) | `ProjTaux(t, "Engage")` | 57,5 % sur 41 |
| Facturation (R3) | `ProjTaux(t, "Facture")` | 15,5 % sur 45 |
| A, B, C, D | `CountIf(t, ProjRegle(l, ThisRecord))`, seuils 0 et 0,10 lus dans `colParam` | 3, 10, 2, 13 |

Autres résultats relus à l'écran : Bassin Est 58 projets, 12,37 M€ 25/58, 45,8 % sur 17 ; Jolimont 7,79 M€ 13/25, 39,3 % sur 11,
groupes 2 / 6 / 6 / 11 ; Tubize 135,2 % sur 1 (rouge) ; Bassin Ouest en Exécution, facturé / budget : 25 projets, 19,4 % sur 21,
Tubize 101,1 % ; 000021 : 51,0 % et 30,9 %, écart non calculable, rang 16 / 25 ; point B : 10 projets ; 000209 : budget « 0 € »
et C. Ce sont les valeurs de T18 (v2_A1 à A3), retrouvées par le code. Les lignes « Sous-total site » ajoutées à l'essai n'entrent
jamais dans `colProj`.

---

## 8. Écritures (seulement `Scr_ProjMaj`, bouton « Enregistrer »)

1. Contrôles : droit ; aucune ligne de journal en attente ; « À compléter » vide.
2. Relecture de l'élément (`LookUp('Liste des projets', ID = …)`). S'il a disparu, rien n'est écrit. Si son « Modifié » diffère de
   celui de l'ouverture : conflit, rien n'est écrit, `colProj` est mis à jour depuis l'élément relu.
3. `Patch('Liste des projets', f, {…})` : les champs changés prennent la nouvelle valeur (`Blank()` pour « vide ») ; les autres
   reprennent la valeur relue (`f`). Statut écrit `{Value: …}`.
4. Pour chaque champ changé, `Patch('Journal des modifications des projets', Defaults(…), {…})` sous `IfError`. Ancienne valeur =
   valeur **relue** (`f`), écrite brute. Toutes les lignes portent le même « Mise à jour » `Text(Now(), "yyyymmdd-hhmmss-fff")`,
   la même nature, le même motif, le même fichier et sa date, la date de l'événement, « Donnée fictive » = non. Une ligne refusée
   est gardée dans `colProjAttente`, avec tout ce qu'il faut pour la réécrire.
5. `colProj` est mis à jour depuis l'élément renvoyé par le Patch ; `ProjOuvrir` relit le journal du projet.

Ordre choisi : projet d'abord, journal ensuite (T17 C). SharePoint n'a pas de transaction, et supprimer serait une autre
écriture. L'écart possible (projet changé, journal incomplet) est donc visible, réparable, et bloque la mise à jour suivante.

---

## 9. Essai et maquettes

### 9.1 `essai_a.py` (« Résultat : OK »)

0. v9 régénéré en mémoire : 16 écrans et App.Formulas (en, fr) identiques à `v9/`.
1. Module appliqué : 17 écrans, YAML valides.
2. fxcheck et `to_fr` sur 4 955 formules nouvelles ou modifiées et sur les 119 blocs d'App.Formulas ; bloc `|-` respecté.
3. 1 919 noms de contrôles uniques ; préfixes `prj` et `pmj` seulement ; contrat (14 noms réservés, champs de `colProj`, forme
   de `gProj`, états de `gProjEtat`) ; aucun nom `Pla`, `Atl`, `Fil` ; noms ajoutés préfixés `Proj` ; fonctions et icônes connues.
4. IfError de comportement : 14 paires de même type (écrans et fonctions `Void`).
5. Navigation : cibles existantes. Les trois écrans de B (`Scr_ProjPlanning`, `Scr_ProjAtlas`, `Scr_ProjFile`) sont admis parce
   que le contrat les nomme.
6. Écritures : 3 Patch, tous dans `Scr_ProjMaj`, sur les deux listes permises ; aucune autre écriture sur une source ; écritures
   existantes des autres écrans inchangées.
7. Aucun des 32 nombres de référence (sommes, écart, taux, nombre de projets, sous plusieurs formes) dans `t21_a.py` ni dans les
   formules produites.
8. Accessibilité : un Heading1 par écran ; `AccessibleLabel` sur ce qui se clique, chaque champ et chaque galerie ; focus visible.
9. Simulation : l'interprète de T20 B (`rounds/T20/B/pfx.py`) est importé tel quel et complété en mémoire (fonctions `Void`,
   dates, `Ungroup`, `Defaults`, `Max` et `Min` sur une table, contexte par écran, liste déroulante). Il exécute les formules
   produites sur les listes simulées à partir des données réelles et contrôle :
   - totaux de référence, tableau, groupes de Jolimont et ordre de tri ;
   - vue 000021, ligne fictive masquée puis affichée, retour, point D ;
   - ouverture depuis le planning (000210 : fin dépassée, retour vers `Scr_ProjPlanning`) ;
   - erreur de lecture, lecture seule, seuil illisible, export (aucune ligne, puis 4 états) ;
   - mise à jour : refus sans nature ni motif, montant illisible, date impossible, « vide » sur un vide, conflit, échec
     d'écriture, journal incomplet puis complété, succès et retour ;
   - textes qui tiennent dans leur cadre, sur les 17 états.

Ce que l'essai ne prouve pas : le comportement réel de Studio (types des UDF, délégation, rendu Segoe UI). L'interprète est un
modèle, pas Power Apps.

### 9.2 Maquettes (regardées une à une)

| Fichier | Ce qu'elle montre |
|---|---|
| `a1_pilotage_groupe_sombre` | panneau Groupe HELORA : phases, 4 montants n/119, A 3, B 10, C 2, D 13, pied journal, « Lu le … · Relire » |
| `a2_pilotage_jolimont_sombre`, `a2b_…_clair` | clic sur Jolimont : bandeau 7,79 M€ 13/25 · 6,41 M€ 10/25 · 2,81 M€ 11/25 · 642 k€ 11/25, groupes par phase, signal B |
| `a2c_point_attention_B_sombre` | liste des 10 projets du point B, colonne Site, fil « Point B » |
| `a2d_bassin_ouest_execution_facture_sombre` | onglet Exécution, colonne comparée « Facturé / budget », Bassin Ouest (25 projets), Labo de Nimy grisé à 0 |
| `a3_vue_projet_000021_sombre` | vue projet : montants, « vide », rapports, 16 / 25, journal vide expliqué, « Jolimont · projet ouvert » |
| `a3b_vue_projet_000021_fictif_clair` | lignes fictives affichées : bloc FICTIF, 120 000 € → 135 000 €, « exclue de tout calcul » |
| `a3c_depuis_planning_000210_dates_sombre` | ouvert depuis le planning : « ‹ Planning », Dates et suivi, Fin en rouge, « Fin dépassée : date à vérifier, ce n'est pas forcément un retard », N° FM provisoire |
| `a3d_justificatifs_000033_lecture_seule_clair` | depuis le point B (9 / 10), signal B, onglet Justificatifs vide, lecture seule |
| `a4_mise_a_jour_000021_formulaire_sombre` | formulaire : nature « Contrôle budgétaire » choisie, fichier requis, valeurs actuelles, « À compléter » (aucun montant tapé) |
| `a4b_depot_justificatif_000208_lecture_seule_sombre` | dépôt honnête, flux absent, compte sans droit d'écriture |
| `a5_export_aucun_flux_sombre` | panneau d'export avec 0 ligne : ce qui sera exporté, flux non installé |
| `a5b_export_pret_SIMULE_clair`, `a5c_export_a_verifier_SIMULE_sombre` | états lus dans une ligne **simulée** de « Journal des exports » (textes « renvoyé par le flux », liens `exemple.invalid`) : seulement pour montrer le rendu |
| `a6_etat_lecture_sombre`, `a6b_etat_erreur_lecture_clair` | chargement (« … ») ; lecture impossible (« — », raison, Réessayer) |
| `a7_clavier_focus_kennedy_sombre` | focus clavier sur la ligne Kennedy (contour `Focus` du YAML), 000209 « 0 € » et C |

---

## 10. Risques

| Risque | Effet | Mesure |
|---|---|---|
| Types d'UDF (`TProj`, `TProjs`, paramètres enregistrement et table) | Studio peut refuser un enregistrement qui a une colonne de plus, ou un type Date ou DateTime inattendu | `colProj` construit champ par champ, dates normalisées par `ProjJourDe` ; règle « passer tel quel » donnée à B ; si Studio refuse, retirer le type de `p` et passer les montants un par un (même logique) |
| Fonctions de comportement (`: Void = {…}`) | elles demandent le nouveau moteur d'analyse (UDF disponibles pour tous depuis la version 2508.3) | à vérifier dans Paramètres > Mises à jour ; sans elles, il faudrait recopier `ProjetsCharger` dans chaque écran |
| Noms affichés SharePoint | « Engagé réel TVAC », « Date de l’événement » (apostrophe typographique), `'{FilenameWithExtension}'`, `'{Link}'`, `'{IsFolder}'`, « Étape », « Contrôle » | tous dans `SP` (`t21_a.py`), à un seul endroit ; corriger là puis régénérer |
| Délégation | `ClearCollect` limité à la limite de lignes de l'appli | lecture ≥ 500 = erreur, aucun total (projets) ; 500 dernières lignes + relecture par projet (journal, justificatifs) ; filtres délégables sur colonnes indexées (Type de fichier, Projet, Adresse du lanceur) ; `ProjLimiteLignes` à aligner sur le réglage de l'appli |
| Performance | tableau de 12 lignes qui agrège à chaque changement de phase ; listes groupées ; `LookUp(colProj, Num = locProjet)` répété | au plus 267 lignes en mémoire, aucun appel réseau ; à mesurer dans Studio (moniteur) |
| Nombre de contrôles | `Scr_Projets` 317, `Scr_ProjMaj` 160 (v9 : 160 au plus) | galeries au lieu de rangées ; tour 2 : mesurer le temps d'ouverture et, s'il le faut, mettre l'export sur `Scr_ProjMaj` |
| Taille | `Scr_Projets` 195 Ko de YAML, `Scr_ProjMaj` 119 Ko ; App.Formulas +18,5 Ko | formules longues répétées (portée) ; tour 2 : une UDF `ProjPortee(site, bassin, phase, regle)` raccourcirait le YAML |
| SVG | crans : 37 × 8, 4 rectangles, coordonnées entières (aucun décimal écrit en FR) | négligeable |
| Effacer un montant | `Patch` avec `Blank()` ne vide une colonne SharePoint que si la gestion des erreurs au niveau des formules est active | à vérifier dans Paramètres ; l'essai le simule |
| Journal non transactionnel | projet écrit, journal refusé | lignes gardées, « Réessayer le journal », blocage de la mise à jour suivante ; les lignes en attente sont perdues si l'appli est fermée (le message le dit) |
| Navigation vers B | `Navigate(Scr_ProjAtlas…)` est en erreur tant que l'écran n'existe pas | coller les écrans de B avant `Scr_Projets` |

---

## 11. Ce que l'arbitre doit faire dans Studio (après fusion avec B)

1. Générateur `tools/miha_t21.py` (à écrire par l'arbitre) : formules `B.formules(A.formules(M20.formules()))` ; écrans
   `bloc(B.ecran(n, A.ecran(n, y)))` pour v9, puis `A.nouveaux()` et `B.nouveaux()`, passés par `bloc`.
2. Paramètres de l'appli : nouveau moteur d'analyse (UDF) actif ; gestion des erreurs au niveau des formules active ; limite de
   lignes notée et reportée dans `ProjLimiteLignes`.
3. Sources à ajouter : « Journal des modifications des projets », « Exports MIHA » (bibliothèque), « Journal des exports ».
   « Liste des projets » et « MIHA - Paramètres » y sont déjà. Vérifier les noms affichés du §10.
4. Coller App.Formulas (FR, `T.to_fr`). Aucune erreur ne doit rester dans la barre de formule.
5. Coller les écrans de B, puis `Scr_ProjMaj`, puis `Scr_Projets` (qui remplace celui du lot 1), puis `Scr_ProjParam` retouché.
6. Essais à faire avec deux comptes, un encodeur et un lecteur : ouverture, Jolimont, 000021, point B, une mise à jour sur un
   projet de test, conflit (deux sessions), lecture seule.
7. Plus tard : les flux, selon `SPEC_FLUX_EXPORT.md` §6 et `SPEC_FLUX_JUSTIFICATIF.md` §6.

---

## 12. Décisions prises sans Anand (option la plus prudente)

1. **Mise à jour sur un écran à part** (`Scr_ProjMaj`) plutôt que dans le panneau. Le contrat le permet (« ou écran pmj »). Un
   seul écran ferait 502 contrôles. La colonne de gauche garde le projet sous les yeux.
2. **Droit d'écriture** = modifier « Liste des projets » **et** créer dans le journal. Sinon, la piste d'audit pourrait manquer :
   lecture seule.
3. **Lecture de la liste qui atteint 500 lignes = erreur**, et aucun total. Un total peut-être tronqué n'est pas montré.
4. **Seuil illisible, ambigu ou hors limites** : point d'attention « non calculé », jamais une valeur par défaut supposée.
   Budget 0 € avec une estimation reste toujours actif (règle fixe d'Anand).
5. **Saisie stricte** des montants (`1 167 650`, `1167650,50`) et des dates (`jj/mm/aaaa`) ; `1.167.650` et `31/02/2027` sont
   refusés ; « vide » efface explicitement ; un champ laissé vide ne change rien.
6. **Fichier de contrôle requis** si la nature est « Contrôle budgétaire » ; facultatif sinon.
7. **MIHA ne touche ni « Suivi budgétaire au » ni « Source du suivi »** : le fichier et sa date vont au journal. Ces deux colonnes
   restent alimentées par leur source actuelle. C'est à confirmer.
8. **Projet écrit d'abord, journal ensuite**. Les lignes refusées sont gardées et réessayées. Aucune nouvelle mise à jour tant que
   le journal est incomplet.
9. **Valeurs du journal en brut** (point décimal, date ISO) ; champ « Statut » journalisé sous le nom de la colonne.
10. **Libellé du bouton d'export** : il ne montre que l'état d'un export du jour. Un ancien export est seulement cité dans le
    panneau.
11. **« File de travail » visible par tous** dans la barre de vues : lire n'exige aucun droit. T18 la réservait aux encodeurs ;
    le choix est à confirmer.
12. **Seconde ligne fictive du journal** : comptée (« 2 lignes fictives »), contenu non relevé, jamais affichée.
13. **Dépôt de justificatif** : aucun faux contrôle de dépôt. Le déposant sera écrit dans Description (aucune colonne n'est
    ajoutée). Aucune suppression depuis MIHA.
14. **Aucun lien profond `?projet=`** dans ce lot : il faudrait changer `App.StartScreen`, ce qui n'est pas un écran collé.
15. **Hôpitaux nommés** comme dans T18 C (Jolimont, Lobbes…) et villes de `projets_actifs.json` : référentiel, pas une donnée
    financière.

## 13. Questions à poser à Anand demain (rien n'est bloqué)

1. MIHA doit-il mettre à jour « Suivi budgétaire au » quand un encodeur reporte un nouveau fichier de contrôle (décision 7) ?
2. Une colonne « Déposé par » dans « Exports MIHA » (le compte de service apparaît dans « Créé par ») ?
3. Qui peut supprimer un justificatif déposé par erreur ?
4. La « File de travail » : pour tous, ou pour les encodeurs seulement ?

---

## Résumé (10 lignes)

1. Livré : `t21_a.py` (couche de données et de calcul, `Scr_Projets` Pilotage, `Scr_ProjMaj`), `essai_a.py`, deux spécifications de flux, 17 maquettes regardées.
2. Essai : « Résultat : OK ». v9 régénéré identique ; fxcheck, to_fr, noms, IfError, navigation, écritures, accessibilité et absence de chiffre en dur sont contrôlés.
3. Les formules du YAML retrouvent les totaux de référence : 38 483 768 € 57/119, écart +5 744 718 € sur 12, 57,5 % sur 41, 15,5 % sur 45, A 3, B 10, C 2, D 13.
4. Pilotage : 4 colonnes, panneau Groupe en 3 zones, portée groupée par phase (crans + mot), vue projet dans le panneau avec Journal, Justificatifs, Dates et suivi.
5. Mise à jour : nature obligatoire, avant relu, conflit détecté, une ligne de journal par champ, même « Mise à jour », journal incomplet réparable.
6. Export et dépôt honnêtes : aucun flux n'est appelé ; cinq états lus dans « Journal des exports » ; spécifications prêtes à construire.
7. Contrat pour B : 14 noms réservés, 45 fonctions (dont 3 de comportement) avec signatures, `gProj`, navigation `locProjet/locOnglet/locRetour`, barre de vues partagée.
8. Décisions prudentes : écran pmj, double droit, lecture tronquée = erreur, seuil douteux = non calculé, pas d'écriture du suivi.
9. Risques : types d'UDF et fonctions `Void` à confirmer dans Studio, noms affichés SharePoint, 317 contrôles, Blank() à l'écriture.
10. À faire par l'arbitre : trois sources à ajouter, réglages UDF et erreurs, B collé avant `Scr_Projets`, essais avec deux comptes.
