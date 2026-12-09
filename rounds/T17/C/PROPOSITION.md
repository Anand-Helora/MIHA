# T17, table C : module Projets, intégration dans MIHA et faisabilité Power Apps

> Tour 2 : les arbitrages de la confrontation (`CONFRONTATION.md`) modifient quatre points de ce document : orbite −75° à +75° par pas de 30° (`garde_6_noeuds_pas30.png`), séparateur du rail après Projets (`Ordre = 7`), icône = tracé de la table A, écart sur budget > 0 (maquette atlas régénérée). Le reste est inchangé.

Angle de la table : comment le module entre dans MIHA (garde, rail, fil d'Ariane, « Aller à »), comment la carte tient en Power Fx, comment les données se chargent et s'écrivent, quels écrans. Maquette seulement : rien n'est collé dans Studio, rien n'est écrit dans SharePoint.

## Fichiers livrés (`rounds/T17/C/`)

| Fichier | Contenu |
|---|---|
| `garde_6_noeuds.svg` / `.png` | page de garde avec Projets en 6e nœud (rendu Playwright après 4 s d'animation) |
| `icone_projets.svg`, `icone_projets_clair.svg` | emblème Projets, 24 × 24, sombre et clair |
| `maquette_atlas.html` | écran atlas autonome 1366 × 768, carte cliquable, bascule de thème, données de `projets_actifs.json` calculées dans la page |
| `maquette_atlas_sombre.png` | état initial (119 projets), thème sombre |
| `maquette_atlas_clair_mons.png` | thème clair, commune de Mons cliquée (39 projets, KEN + CON) |
| `maquette_atlas_sombre_chj_execution.png` | bulle CHJ et onglet Exécution (11 projets) |
| `CarteProjetsSvg.fr.pfx` | formules nommées et fonction de la carte, syntaxe FR (`;`, `;;`), prêtes à relire |
| `carte.py`, `garde6.py`, `atlas.py` | générateurs (simplification de la carte, garde, maquette) ; `carte_simplifiee.json`, `carte_mesures.txt` |

Tous les chiffres des maquettes sont calculés à partir de `rounds/T17/data/projets_actifs.json` : aucun n'est saisi à la main.

---

## 1. Le bouton « Projets »

### [P1] Emblème Projets : une grue à tour (P1, coût S, risque faible)
Une grue dit « travaux, projet en cours » à 22 px, et ne ressemble à aucun des cinq emblèmes existants (plan, extincteur, seau, clé, feuille). La rubrique `r_projet` de T13 (planning) reste pour la fiche du local ; elle ne fait pas double emploi : l'une est un module, l'autre une rubrique.

Tracé (grille 24, marge 3, trait 1,5, bouts et angles arrondis, sans remplissage, aucun `<text>`) :
- **trait** (mât, flèche, deux tirants, socle, câble) : `M7 20.5V3.5M3.5 6.5h17M7 3.5 3.5 6.5M7 3.5l9.5 3M4 20.5h6M17 6.5v4`
- **détail chaud** (la charge suspendue) : `M15.5 10.5h3v3h-3z`

```svg
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M7 20.5V3.5M3.5 6.5h17M7 3.5 3.5 6.5M7 3.5l9.5 3M4 20.5h6M17 6.5v4' stroke='#E4EEEE'/><path d='M15.5 10.5h3v3h-3z' stroke='#E39A4B'/></svg>
```
Clair : trait `#044550`, accent `#B8610F`. Poids : 286 octets avant encodage (dans la fourchette 243 à 351 de T13).

Mise en œuvre : une ligne de plus dans `EMBLEMES` (`tools/miha_t12.py:19`), donc dans la table `Emblemes` d'App.Formulas ; `EmblemeSvg` et `IcoMetier` la trouvent sans autre changement (rail, en-tête, dialogue).
**Critère** : `CountRows(Emblemes) = 6` ; `IcoMetier("projets"; ""; gPal.HxEncre2; gPal.HxChaud)` rend une grue avec la charge orange, dans le rail et dans l'en-tête.

### [P2] Page de garde à 6 nœuds (P1, coût S, risque faible)
Voir `garde_6_noeuds.png`.
- Même enveloppe que T16 (-60° à +60°), pas de **24°** au lieu de 30° : -60, -36, -12, +12, +36, +60. L'axe horizontal (0°) n'a plus de nœud : le sigle H garde un dégagement à sa droite.
- **Projets en dernier** (+60°, en bas), dans le même ordre que le rail : les cinq métiers patrimoniaux d'abord, Projets ensuite.
- Projets se distingue sans changer de dessin : une **coche orange** posée sur l'orbite intérieure (r = 190, à +48°), entre le lien d'Environnement et celui de Projets. C'est le pendant du séparateur du rail avant l'ordre 6. Première version testée sur l'orbite des nœuds (r = 285) : la coche tombait sous le libellé « Environnement » (vu au rendu), d'où l'orbite intérieure.
- Les six points chauds des liens : `PD = [.58, .38, .30, .30, .46, .62]`.
- Rien ne descend plus bas que le libellé « Projets » (y = 688) ; le bas de la garde (barre de chargement y = 596 à 666, signature y = 706) est à gauche, x < 660 : pas de chevauchement.

Centres des nœuds (cercle r = 34) et boutons transparents `gar_btnM_<clé>` (88 × 104, `X = nx - 44`, `Y = ny - 40`) :

| Clé | Angle | nx, ny | Bouton X, Y |
|---|---|---|---|
| locaux | -60° | 1012, 136 | 968, 96 |
| incendie | -36° | 1100, 215 | 1056, 175 |
| entretien | -12° | 1148, 324 | 1104, 284 |
| maintenance | +12° | 1148, 442 | 1104, 402 |
| environnement | +36° | 1100, 551 | 1056, 511 |
| projets | +60° | 1012, 630 | 968, 590 |

Avec le pas de 24°, deux boîtes de 88 × 112 se recouvrent de 3 px (incendie, bas à y = 287, et entretien, haut à y = 284 ; de même maintenance / environnement). Hauteur des boutons ramenée à **104** (`Y = ny − 40`, bas à `ny + 64`, sous le libellé qui finit vers `ny + 62`) : plus aucun recouvrement. Locaux / incendie : boîtes bord à bord en x (968 + 88 = 1056).

Changements dans `garde_svg()` et `noeuds_garde()` : remplacer `-60 + i * 30` par `-60 + i * 120 / (n - 1)` avec `n = len(EMBLEMES)` ; la liste `pd` passe à 6 valeurs ; ajouter la coche. Le nœud Projets ne va **pas** vers `Scr_Pole` :
`OnSelect = Set(gNav; Patch(gNav; {Metier: "projets"}));; If(<chargé> = 3; Navigate(Scr_Projets; ScreenTransition.Fade))`.
**Critère** : six nœuds, aucun libellé ne touche un cercle voisin (vérifié sur le PNG) ; clic sur Projets → `Scr_Projets` sans passer par le choix du pôle.

### [P3] Rail et panneau ouvert (P1, coût S, risque faible)
Ligne ajoutée dans `METIERS` (`tools/miha.py:214`) et donc dans `MenuMetiers`, en **ordre 6, groupe 2** ; Documents et BIM passe à 7, Éléments à 8 :

```
{Cle: "projets"; Titre: "Projets"; Ico: "pilotage"; Desc: "Atlas, registre et suivi budgétaire des projets."; Site: false; Pret: true; Groupe: 2; Ordre: 6}
```
- La règle du séparateur (`Visible = ThisItem.Ordre = 6`, `rail()` de `miha_t12.py:350` et `:357`) **ne change pas** : le trait passe au-dessus de Projets, qui ouvre le groupe des modules sans site (Projets, Documents et BIM, Éléments). C'est le sens du groupe 2 aujourd'hui (`Site: false`).
- `galRail` et `galRailOuvert` : `Height` 336 → **384** (8 × 48) ; le bas du rail passe de y = 456 à y = 504.
- `Ico: "pilotage"` ne sert que de repli : `IcoMetier` lit d'abord `Emblemes` (la grue).
- `choix_metier()` : aujourd'hui un module `Site = false` affiche « s'ouvrira directement… En préparation ». Ajouter une branche **avant** celle-là :
  `ThisItem.Cle = "projets"; Set(gRail; false);; Set(gNav; Patch(gNav; {Metier: "projets"}));; Navigate(Scr_Projets; ScreenTransition.None)`.
  Le dialogue « Rester sur la BU / Choisir un autre site » ne s'ouvre pas pour Projets : il n'y a pas de BU à garder.
- `gNav.Pole`, `gNav.Site`, `Bloc`, `Etage`, `Local` **ne sont pas vidés** : en revenant à Locaux par le rail, l'utilisateur retrouve son étage.

**Critère** : rail de 8 icônes, séparateur entre Environnement et Projets ; depuis `Scr_Etage` (CHJ/A/N01), clic Projets → atlas, puis clic Locaux → retour sur CHJ/A/N01.

### [P4] Fil d'Ariane du module (P1, coût S, risque faible)
Projets n'a ni pôle ni site obligatoire : le fil commence au module, puis l'écran, puis le filtre ou le projet. On réutilise `entete(P, fil)` tel quel (cotes ⊢—⊣, largeurs `LargeurTexte`, `Min(280; …)`), avec l'emblème du module à x = 146.

| Écran | Fil (le dernier élément est l'écran actuel, en gras) |
|---|---|
| Atlas, sans filtre | Projets ⊢—⊣ **Atlas** |
| Atlas, filtré | Projets ⊢—⊣ Atlas ⊢—⊣ **CHJ Jolimont · Exécution** (texte = `LibSelProj(gProj)`) |
| Registre | Projets ⊢—⊣ **Registre** [⊢—⊣ filtre] |
| Fiche | Projets ⊢—⊣ Registre ⊢—⊣ **000021 URGENCES Rénovation** |
| Mise à jour (panneau de la fiche) | Projets ⊢—⊣ 000021 ⊢—⊣ **Mise à jour** |
| Synthèse A4 | Projets ⊢—⊣ **Synthèse** |

« Projets » ramène à l'atlas en gardant le filtre (`gProj`) ; « Atlas » aussi ; l'élément filtre n'est pas cliquable (c'est l'état actuel). Les filtres vivent dans une variable à part, `gProj = {Site; Ville; Bassin; Phase; Id}`, jamais dans `gNav`.

### [P5] « Aller à » dans le module (P2, coût S, risque moyen)
Quand `gNav.Metier = "projets"`, le champ accepte un numéro de projet (`000021`, ou `21`) ou un N° FM (`23/3001715`) et ouvre la fiche ; un code site (`CHJ`) filtre l'atlas. Indice : `"Aller à : 000021, 23/3001715, CHJ"`.
Branche à mettre **avant** `Cible()` dans `OnChange` de `<P>_txtAller` : `If(gNav.Metier = "projets" && IsMatch(Trim(Self.Text); "\d{1,6}|\d{2}/\d{7}"); …)`.
Risque : dans Locaux, `12` veut dire « local 12 de l'étage ouvert » ; la branche ne joue que dans le module Projets. **Critère** : dans l'atlas, `23/3001715` puis Entrée → fiche 000006.

---

## 2. La carte en Power Apps

### [P6] Deux couches : un fond constant, une couche vivante légère (P1, coût M, risque moyen)
Mesures (`carte_mesures.txt`, `maquette_atlas.html` variable `mesure`) :

| | Octets |
|---|---|
| SVG source de la maquette GPT (`carte_gpt.svg`, 97 communes) | 74 999 (dont 68 870 de tracés) |
| Fond simplifié : 91 communes sans projet, fusionnées en **un seul `<path>`**, Douglas-Peucker 1,1 px, coordonnées entières relatives | 17 190 (tracé) · 17 391 (SVG) · **25 869 après `EncodeUrl`** |
| 6 communes à projets (Tubize, Nivelles, La Louvière, Mons, Boussu, Lobbes) | 1 549 |
| Couche vivante produite par `CarteProjetsSvg` (6 communes + 8 bulles + libellés), état initial | **4 326** · 6 092 après `EncodeUrl` |
| Fichier `CarteProjetsSvg.fr.pfx` complet (fond compris) | 22 359 |

Tolérances essayées : 0,6 px → 21 389 octets ; 0,9 → 19 336 ; 1,1 → 17 190 ; 1,5 → 14 057. Retenu 1,1 : à l'échelle 1 (720 × 430) l'écart de contour reste sous le pixel arrondi, et les fissures entre communes voisines sont couvertes par le trait de 0,8.

Principe :
1. `imgProjCarteFond` : `Image = If(gSombre; CarteFondSombre; CarteFondClair)`. Formules nommées constantes : encodées une fois, puis en cache. Elles ne changent qu'avec le thème.
2. `imgProjCarte`, même X/Y/W/H, fond transparent : `Image = CarteProjetsSvg(<comptes>; gProj.Site; gProj.Ville; gSombre)`. À chaque clic, Power Apps ne refait que ~4 Ko de texte, au lieu de 75 Ko si l'on reprenait le SVG GPT d'un bloc.

Signature (comme `CoupeSvg` : tout passe en paramètres, aucune variable lue dans la fonction) :
```
CarteProjetsSvg(t: TCarte; selSite: Text; selVille: Text; sombre: Boolean): Text
TCarte := Type([{Site: Text; N: Number}]);;
```
Appel dans la propriété `Image` (comptes selon les filtres phase et bassin, **pas** selon le site : les autres bulles restent visibles, atténuées) :
```
CarteProjetsSvg(ForAll(SitesCarte As c; {Site: c.Site; N: CountRows(Filter(colProj; SiteCode = c.Site && (IsBlank(gProj.Phase) || Phase = gProj.Phase) && (IsBlank(gProj.Bassin) || Bassin = gProj.Bassin)))}); gProj.Site; gProj.Ville; gSombre)
```
Règles du dessin : rayon `Round(9 + 2,2 * Sqrt(n); 0)` (1 projet → 11 px, 25 → 20 px) ; bulle turquoise pour le bassin Est, bleu acier pour l'Ouest (`#2BB5AF` / `#8FB3E0` en sombre, `#007A75` / `#3F6FA8` en clair) ; le nombre est écrit dans la bulle et le code du site à côté, la couleur ne porte jamais seule le sens ; sélection = contour orange `Chaud` de 3 px, les autres bulles à 50 % d'opacité ; commune choisie = contour orange de 2 px, les autres à 45 %.

### [P7] Une bulle par hôpital, pas par ville (P1, coût S, risque faible)
Mons a deux hôpitaux (KEN 25, CON 14) : deux bulles, Kennedy à gauche (libellé à gauche), Constantinople à droite ; Nimy (LNI, 1) a sa petite bulle au nord. Les positions dans la commune sont **schématiques** (table `SitesCarte`, à corriger si Anand fournit des coordonnées). Le projet HEL (000000, sans ville) n'est pas placé ; la légende le dit : « 1 sans lieu (HEL), compté ».
Cliquer la **commune** de Mons filtre `Ville = "Mons"` (KEN + CON = 39, conforme au relevé) ; cliquer une **bulle** filtre le site. Un second clic sur la même cible retire le filtre.

### [P8] Boutons transparents (P1, coût S, risque faible)
La carte est fixe : les zones se calculent à la génération du YAML, pas dans l'appli. Carte posée à X = 72, Y = 240 (720 × 430). Ordre Z : communes d'abord, bulles ensuite (au-dessus).

| Contrôle | X, Y, W, H (écran) | OnSelect |
|---|---|---|
| `prj_btnCom_Tubize` | 437, 252, 80, 83 | `Set(gProj; Patch(gProj; {Ville: If(gProj.Ville = "Tubize"; ""; "Tubize"); Site: ""}))` |
| `prj_btnCom_Nivelles` | 516, 353, 111, 99 | idem, « Nivelles » |
| `prj_btnCom_LaLouviere` | 395, 472, 110, 99 | idem, « La Louvière » |
| `prj_btnCom_Mons` | 247, 484, 159, 147 | idem, « Mons » |
| `prj_btnCom_Boussu` | 181, 551, 58, 62 | idem, « Boussu » |
| `prj_btnCom_Lobbes` | 474, 619, 82, 51 | idem, « Lobbes » |
| `prj_btnBul_<site>` × 8 | (72 + x − 24, 240 + y − 24, 48, 48), x, y de `SitesCarte` | `Set(gProj; Patch(gProj; {Site: If(gProj.Site = "CHJ"; ""; "CHJ"); Ville: ""}))` |

Chaque bouton : `Fill = Transparent`, `HoverFill = RGBA(227; 154; 75; 0,16)`, `BorderColor` orange en pointillé au focus, `Tooltip` = « Mons · 39 projets », `AccessibleLabel` = « Filtrer sur Mons, 39 projets », `Visible = n > 0` pour les bulles.
Limite connue : les rectangles englobants de Mons et de La Louvière se recouvrent de 10 px (x 323 à 333) ; la zone de La Louvière, posée après, gagne. Sans effet pratique.
**Critère** : dans `maquette_atlas.html`, clic en (575, 404) → fil « Projets ⊢ Atlas ⊢ CHN Nivelles », bandeau 13 projets ; second clic → filtre retiré ; clic en (502, 490) → La Louvière, 25 projets (vérifié par script Playwright).

---

## 3. Données

### [P9] Chargement unique de « Liste des projets » (P1, coût S, risque moyen)
276 lignes, sous la limite de 500 lignes non déléguées : une seule lecture, puis tout se calcule en local (filtres, sommes, carte), sans avertissement de délégation dans les écrans.
Au `OnVisible` de `Scr_Projets`, seulement si la collection est vide (bouton « Actualiser » pour forcer) :
```
If(IsEmpty(colProjets);
  IfError(
    ClearCollect(colProjets; ShowColumns('Liste des projets'; ID; Title; field_3; field_4; field_5; Site; Budget; ProjetPar;
      BudgetTVAC; EstimationRevueTVAC; EngageTVAC; FactureTVAC; SuiviBudgetAu; SourceSuivi; Naturedeligne; 'Début'; Fin));;
    ClearCollect(colProj; AddColumns(Filter(colProjets; Naturedeligne.Value = "Projet");
      SiteCode; LookUp(colSites; ID = Site.Id; Nom);
      Ville; LookUp(colSites; ID = Site.Id; ville);
      Bassin; BassinDe(LookUp(colSites; ID = Site.Id; Nom); SourceSuivi);
      Phase; field_5.Value;
      EnCours; field_5.Value in ["Faisabilité"; "Programmation"; "Projet"; "Exécution"]));;
    Set(gProjLu; Now());
    true;
    Set(gMsg; "La liste des projets n'a pas pu être lue.")))
```
- Les colonnes Personne (`ProjectIdeaTeam`… `ProjectBuildTeam`) ne sont **pas** chargées ici (lourdes, inutiles à l'atlas) : la fiche les lit pour un seul projet, `LookUp('Liste des projets'; ID = gProj.Id)` (délégable).
- `Naturedeligne` : seules les 267 lignes « Projet » entrent dans `colProj` ; « Sous-total site » (8) et « Total bassin » (1) sont des lignes de tableur, jamais additionnées avec les projets (sinon double compte).
- Noms internes à vérifier dans Studio avant collage (`ShowColumns` exige les noms internes) ; `colSites` est déjà chargée par la garde.
- **Bassin** : aucune liste ne le porte (Liste des sites : Title, CodeSIte, ville, Pôle…). Deux sources possibles : la table de la maquette GPT (CHJ, CHL, CHN, CHT = Est ; KEN, CON, CHW, LNI = Ouest ; HEL = non ventilé), ou le texte de `SourceSuivi` (« … · Bassin Est · ligne 9 »). Proposé : `BassinDe(site; source)` lit `SourceSuivi` s'il contient « Bassin », sinon la table `BassinSite` d'App.Formulas. **Question à Anand** : faut-il plutôt une colonne Bassin dans « Liste des sites » ?
- **Critère** : `CountRows(colProjets) = 276`, `CountRows(Filter(colProj; EnCours)) = 119` ; si `CountRows(colProjets) = 500` (limite atteinte), message « Liste des projets : plus de 500 lignes, relever la limite de l'appli à 2000 ». Risque : la liste grossit au-delà de 2000 (aujourd'hui 276) ; alors lecture par tranches d'ID.

### [P10] Règles de calcul (P1, coût S, risque faible)
Toujours sur la sélection affichée, et **toujours avec le nombre de projets sur lequel le calcul porte** :

| Indicateur | Règle | Sur les 119 projets en cours |
|---|---|---|
| Somme d'un montant | somme des valeurs non vides ; afficher « k / n renseignés » | Budget 38 483 768 € (57 / 119) ; Estimation revue 19 558 928 € (24) ; Engagé 18 159 750 € (41) ; Facturé 5 123 562 € (45) |
| Écart | Σ (estimation revue − budget) sur les projets où **les deux** montants existent **et budget > 0** (révisé au tour 2, règle R2 de la table B ; tour 1 : 0 € compté, +6 294 718 € sur 13) | +5 744 718 € sur 12 projets ; 11 au-dessus du budget ; 000209 (budget 0 €) listé à part, « à vérifier » |
| Taux d'engagement | Σ engagé / Σ budget, sur les projets où engagé existe et budget > 0 | 57,5 % sur 41 projets |
| Engagé au-dessus du budget | engagé > budget, mêmes projets | 3 (000068 CHT, 000199 KEN, 000234 CON) |
| À compléter | montant vide | Budget 62, Estimation 95, Engagé 78, Facturé 74 ; 51 projets sans aucun montant |
| Sans suivi récent | `IsBlank(SuiviBudgetAu)` ou `SuiviBudgetAu < Today() − 45` | non calculable dans la maquette : `projets_actifs.json` ne porte pas `SuiviBudgetAu` (le relevé dit 100 lignes sans suivi sur les 276) |

Cas particuliers : 000209 (KEN, Révisions barrières et parkings) a un budget de **0 €** et une estimation revue de 550 000 € : au tour 1 il entrait dans l'écart ; depuis le tour 2 il en sort (même base que le taux : budget > 0) et il est signalé « à vérifier ». 000180 (CHN, Salles CORO : étude de faisabilité) : budget 15 000 €, estimation 2 940 300 € ; l'écart brut (+2 925 300 €) domine la liste « À surveiller » ; le budget renseigné est peut-être celui de l'étude seule : **à confirmer** par le suivi budgétaire, la maquette ne l'interprète pas.
Un montant vide s'affiche « non renseigné » en italique `Encre2`, jamais « 0 € ». Une somme sur zéro projet renseigné s'affiche « non renseigné », pas « 0,00 M€ ».

### [P11] Écriture : un Patch du projet, puis une ligne de journal par champ modifié (P1, coût M, risque moyen)
Le panneau de mise à jour garde l'état d'avant (`gAvant`, lu à l'ouverture) et compare champ par champ. Champs suivis : Budget TVAC, Estimation revue TVAC, Engagé TVAC, Facturé TVAC, Statut (phase).
```
With({ch: Filter(Table(
    {c: "Budget TVAC"; a: gAvant.BudgetTVAC; n: Value(prj_txtBudget.Text)};
    {c: "Estimation revue TVAC"; a: gAvant.EstimationRevueTVAC; n: Value(prj_txtRevue.Text)};
    {c: "Engagé TVAC"; a: gAvant.EngageTVAC; n: Value(prj_txtEngage.Text)};
    {c: "Facturé TVAC"; a: gAvant.FactureTVAC; n: Value(prj_txtFacture.Text)});
    Coalesce(Text(a); "") <> Coalesce(Text(n); ""))};
  If(IsEmpty(ch) && prj_ddPhase.Selected.Value = gAvant.Phase; Notify("Aucun changement."; NotificationType.Information);
  IsBlank(Trim(prj_txtMotif.Text)); Set(gMsgMaj; "Le motif est obligatoire.");
  IfError(
    Patch('Liste des projets'; LookUp('Liste des projets'; ID = gAvant.ID);
      {BudgetTVAC: Value(prj_txtBudget.Text); EstimationRevueTVAC: …; EngageTVAC: …; FactureTVAC: …;
       field_5: {Value: prj_ddPhase.Selected.Value}; SuiviBudgetAu: prj_dpFichier.SelectedDate; SourceSuivi: prj_txtFichier.Text});;
    Patch('Journal des modifications des projets';
      ForAll(ch As x; {Title: gAvant.SiteCode & " – " & gAvant.Title & " – " & x.c;
        Projet: {Id: gAvant.ID; Value: gAvant.Title}; 'Champ modifié': x.c;
        'Ancienne valeur': Coalesce(Text(x.a; "0"); "vide"); 'Nouvelle valeur': Coalesce(Text(x.n; "0"); "vide");
        Motif: prj_txtMotif.Text; 'Date de l''événement': prj_dpEvenement.SelectedDate;
        'Date du fichier de contrôle budgétaire': prj_dpFichier.SelectedDate; 'Fichier de contrôle budgétaire': prj_txtFichier.Text;
        Site: gAvant.SiteCode; 'Donnée fictive': false}));;
    (+ une ligne « Statut » si la phase change) ;;
    Refresh / mise à jour locale de colProj (Patch de la ligne en mémoire) ;; Notify(CountRows(ch) & " changements enregistrés et journalisés.");
    Set(gMsgMaj; "Échec de l'enregistrement : " & FirstError.Message)))))
```
- Le `Patch` d'une **table** sur le journal écrit toutes les lignes en un seul appel.
- Valeurs anciennes et nouvelles stockées **sans format** (`135000`, point décimal) : la tendance se recalcule depuis le journal sans analyser « 135 000 € ». Les 2 lignes fictives actuelles utilisent un autre format : à aligner (elles sont marquées `Donnée fictive = oui` et exclues des calculs).
- Ordre : projet d'abord, journal ensuite. Si le journal échoue après le projet, l'erreur le dit (« projet mis à jour, journal non écrit ») et les lignes restent dans `colJournalAttente` avec un bouton « Réessayer » : SharePoint n'a pas de transaction.
- Avant l'enregistrement, le panneau montre l'aperçu exact des lignes qui seront écrites : « 3 changements seront journalisés : Engagé TVAC 595 226 → 640 000 ; … ».
- **Critère** : modifier deux montants et la phase d'un projet de test → 1 ligne modifiée dans « Liste des projets », 3 lignes dans le journal, même motif, même fichier ; motif vide → rien n'est écrit.

### [P12] Droits : SharePoint décide, l'appli suit (P1, coût S, risque faible)
- `Set(gProjEdit; DataSourceInfo('Liste des projets'; DataSourceInfo.EditPermission))` au premier chargement.
- **Encodent** (suivi budgétaire) : ceux qui ont le droit de modifier la liste (groupe SharePoint à créer par Anand, p. ex. « Suivi budgétaire »). Pour eux seulement : bouton « Mettre à jour », panneau d'encodage, préréglage « À compléter » du registre.
- **Consultent** (direction de Département, Haute direction) : lecture seule sur les deux listes. Le bouton « Mettre à jour » est **absent** (pas grisé) ; « Synthèse A4 » reste.
- Le journal : écriture pour le groupe d'encodage, lecture pour tous ; `Créé par` donne l'auteur, l'appli ne demande pas de nom.
- Le périmètre d'une direction de Département (bassin, site) est un **filtre par défaut**, pas une barrière : rien dans les listes ne relie une personne à un bassin. **Question à Anand** : faut-il une liste « Périmètres » (personne → bassin/sites), ou suffit-il de mémoriser le dernier filtre ?
- **Critère** : avec un compte en lecture, `Scr_Projets` n'affiche pas « Mettre à jour » et aucune formule `Patch` n'est atteignable.

---

## 4. Écrans du module et navigation

### [P13] Cinq vues, quatre écrans (P1, coût L, risque moyen)

| Écran | Rôle | Public |
|---|---|---|
| `Scr_Projets` (atlas) | lecture en 10 secondes, carte, filtres | tous ; écran d'entrée |
| `Scr_ProjRegistre` | liste triable et filtrée, préréglage « À compléter » | suivi budgétaire, directions |
| `Scr_ProjFiche` + panneau « Mise à jour » | identité, montants, équipes, journal ; encodage dans un panneau de droite (480 px) au-dessus de la fiche | tous ; panneau = encodeurs |
| `Scr_ProjSynthese` | synthèse A4 paysage imprimable (`Print()`) | Haute direction |

L'encodage est un **panneau de la fiche**, pas un écran : l'encodeur voit les valeurs actuelles et le journal pendant qu'il saisit, et il y a un écran de moins à coller.

Navigation :
```
Garde (nœud Projets) ─┐
Rail (Projets) ───────┴─> Scr_Projets ──(bulle, commune, onglet : filtre sur place)
                              ├─ « Registre · n » / « À compléter » ─> Scr_ProjRegistre ─(ligne)─> Scr_ProjFiche ─(Mettre à jour)─> panneau
                              ├─ « Synthèse A4 » ─> Scr_ProjSynthese ─(Imprimer : Print())
                              └─ « Mettre à jour » (encodeurs) ─> Scr_ProjRegistre préréglé « À compléter », tri par plus ancien suivi
« Aller à » 000021 ou 23/3001715 ─> Scr_ProjFiche
```
Les filtres de l'atlas (`gProj`) suivent dans le registre et la synthèse : ce que l'on voit sur la carte est ce que l'on imprime.

### Scr_Projets : zones (1366 × 768, voir `maquette_atlas_sombre.png`)

| Zone | x, y, w, h | Contenu exact |
|---|---|---|
| En-tête | 0, 0, 1366, 56 | `entete()` : « +| MIHA », emblème grue, fil, « Aller à : 000021, 23/3001715, CHJ », bouton thème |
| Rail | 0, 56, 56, 712 | 8 icônes, Projets actif (barre 3 px `AccentTexte`, fond `Actif`), séparateur au-dessus |
| Titre | 72, 64, 800, 54 | « Atlas des projets » (26 px semi-gras) ; « 119 projets en cours (faisabilité, programmation, projet, exécution) · suivi budgétaire au 08/12/2026 · montants TVAC » |
| Boutons | droite à 1350, y 70, h 40 | « Registre · n » ; « Synthèse A4 » ; « Mettre à jour » (plein, encodeurs seulement) |
| Bandeau | 72, 124, 1278, 62 | 5 cases : Projets en cours (n, nb de sites) ; Budget, Estimation revue, Engagé, Facturé : somme en M€, « k / n renseignés », jauge de couverture orange |
| Onglets | 72, 196, ~880, 36 | Phase : Toutes, Faisabilité, Programmation, Projet, Exécution (avec effectifs) ; Bassin : Tous, Est, Ouest |
| Carte | 72, 240, 720, 430 | deux images + 14 boutons transparents |
| Légende | 72, 676, 720, 22 | « Bassin Est », « Bassin Ouest », « une bulle par hôpital, surface = nombre de projets », « 1 sans lieu (HEL), compté » |
| Aide / sélection | 72, 704, 720, 52 | sans filtre : « Cliquez une bulle pour un hôpital, une commune pour tous ses hôpitaux. Un second clic retire le filtre. » ; avec : « Sélection : CHJ Jolimont · Exécution · 11 projets » + « Effacer la sélection » |
| Par hôpital | 808, 240, 542, 300 | 9 lignes (galerie, `TemplateSize` 26) : code, nom, projets, barre des 4 phases, budget TVAC, « k / n » ; clic = filtre |
| À surveiller | 808, 548, 542, 120 | écart (sur n projets), taux d'engagement (sur n), « estimation au-dessus · engagé au-dessus », 2 plus gros écarts |
| À compléter | 808, 678, 542, 82 | 4 compteurs de montants manquants, jauge ; clic = registre préréglé |

Cas vides : sélection sans aucun montant → « non renseigné » dans la case, jauge vide ; sélection sans projet comparable → « aucun projet comparable » ; sélection vide (bassin Est + site KEN) impossible : choisir un bassin vide le site et la ville.

### [P14] Scr_ProjRegistre (P1, coût M, risque faible)
En-tête + rail ; titre « Registre des projets » 72, 64 ; onglets de phase et bassin (comme l'atlas) 72, 128 ; préréglages à droite « Tous · À compléter · Sans suivi récent · À surveiller » ; galerie 72, 176, 1278, 584, ligne 44 : N°, N° FM (« XX/XXXXXXX » affiché « N° FM à attribuer »), intitulé (2 lignes max), site, phase, budget, estimation, engagé, facturé, suivi au ; tri par en-tête de colonne. Pas de pagination : 119 lignes en local défilent.

### [P15] Scr_ProjFiche (P1, coût M, risque moyen)
Bandeau d'identité (N°, N° FM, site, ville, bassin, phase, Projet par) ; 4 cases montants avec écart et taux propres au projet ; les quatre équipes (personnes) ; frise du journal, même dessin que `Historique du local` (`maquette_3_historique.png`) : date, champ, ancien barré → nouveau, motif en italique, fichier, auteur. Journal vide : « Aucune modification journalisée depuis la mise en service du journal. »

### [P16] Scr_ProjSynthese (P2, coût M, risque faible : rendu de Print() selon le navigateur)
1366 × 768 sans rail, mis en page pour A4 paysage ; titre « Synthèse des projets en cours · <sélection> · au <date du dernier suivi> » ; les cinq chiffres avec couverture ; carte (mêmes deux couches, thème clair forcé) ; tableau par hôpital ; tendance du journal (somme des variations d'estimation et d'engagé par mois, lignes `Donnée fictive = non`) ; pied « MIHA · Anand Reckem - BIM Support · imprimé le … ». Le bouton « Imprimer » se masque (`Visible = !gImpr`) avant `Print()`.

---

## Risques et questions à Anand
1. **Bassin** : pas de colonne dans les listes (voir §3). Décision demandée.
2. **Périmètre des directions** : filtre mémorisé ou liste « Périmètres » ?
3. **Seuil « sans suivi récent »** : 45 jours proposé ; le fichier « CB_P1 7 sites_TR 2026 3.xlsx » semble mensuel ou trimestriel.
4. **Positions de KEN et CON** dans Mons : schématiques ; coordonnées réelles bienvenues.
5. **000180 et 000209** : budget renseigné à 15 000 € et à 0 € pour des estimations de 2,9 M€ et 550 000 € : le suivi budgétaire doit dire si c'est un budget d'étude ou un oubli ; l'atlas affiche l'écart brut.
6. Poids : `GardeImg` passe de 8 135 à 9 136 octets de SVG (6e nœud) ; la carte ajoute ~26 Ko encodés une seule fois.
