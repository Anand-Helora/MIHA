# T16, fusion F : palette « Historique du local », page Scr_Historique, fiche A4 Scr_HistA4

Livrables dans `rounds/T16/F/` :
- `t16.py` : module fusionné. Il expose `ecran(nom, yaml)`, `formules(en)` et `nouveaux()` et s'applique après t15, dans la chaîne
  de `tools/miha_t15.py`.
- `essai.py` : réunit les contrôles des essais A et B. Il finit par « Résultat : OK ».
- `rendu.py` : reprend `rendu_a.py` et produit les maquettes :
  - `maquette_1_local_palettes.png` : la fiche avec ses trois palettes ;
  - `maquette_2_palette_cas.png` : les cas du résumé ;
  - `maquette_3_historique.png` : la page Historique ;
  - `maquette_4_fiche_a4.png` : la fiche A4.

Rien n'a été modifié hors de `rounds/T16/F/`.

Intégration, à faire par l'architecte dans `tools/miha_t15.py` ou dans un `miha_t16.py` qui écrirait dans v8/ :
```
en = T16.formules(F.formules(C.formules(O.formules(M.formulas()))))
y2 = bloc(T16.ecran(nom, F.ecran(nom, C.ecran(nom, types_iferror(nom, O.ecran(nom, y))))))
puis, après la boucle des écrans : for nom, y in T16.nouveaux(): écrire bloc(y)
```
`nouveaux()` doit être appelée après `M.ecrans()`. Elle installe au besoin l'émission de T13 C, qui pose le voile de chargement, et
ajoute Scr_HistA4 à `chargement.SANS` en mémoire. Le fichier `chargement.py` n'est pas modifié.

## 1. Ce qui est retenu

### De A
- **Liste des contrôles supprimés** (10) : `loc_btnVueFiche`, `loc_lblVueJournal`, `loc_rectOnglet`, `loc_btnVueJournal`,
  `loc_lblHistVide`, ainsi que `loc_galHist` et ses quatre enfants (`loc_rectHSep`, `loc_lblHQuand`, `loc_lblHQuoi`,
  `loc_lblHPourquoi`).
- **Palette Historique** : copie textuelle du bloc Éléments, pour avoir le même dessin.
- **Géométrie de la colonne** : plan de 192 px, lien vers le PDF à 4 px sous l'image, séparateur à 428. Dans chaque palette, l'icône
  est à +12 et le titre à +8 : leurs centres restent à 5 px l'un de l'autre, comme dans v7.
- **Texte du résumé** : « n changements · projet », puis « date · auteur », puis le contexte. Pendant une lecture, la palette affiche
  « Lecture de l'historique… » au lieu de « non lu ». Pour un motif « Autre », c'est la précision saisie qui s'affiche.
- **Colonnes `Id` et `An`** de colHist.
- **Gabarit de la page**, copié de Scr_Elements :
  - même en-tête, même rail, même bouton retour « Local 001 » ;
  - l'essai compare 648 propriétés à celles de Scr_Elements ;
  - liste des rubriques au même dessin que les disciplines (icône, libellé, compte, barre de part de 3 px) ;
  - puces Source et Année ;
  - en-têtes de colonnes au-dessus de la frise ;
  - états vides, avec le lien « Retirer les filtres ».
- **Filtre Période** : par année (« Toutes », puis les années présentes, de la plus récente à la plus ancienne).
- **Fiche A4, en-tête** :
  - identification : Site, Adresse, Bloc · niveau, Local, Service, Type de local, Projet · N° FM, Auteurs ;
  - ligne de résumé avec les filtres en clair.
- **Icônes** `x_historique` et `x_heloise` (icône de la rubrique « Nom, service Heloise »).
- **Émission** des nouveaux écrans par le générateur.
- **Essai** :
  - conformité de l'en-tête et du rail à Scr_Elements ;
  - aucune lecture SharePoint nouvelle, compté liste par liste ;
  - clés d'icônes ;
  - liste fermée des propriétés changées.

### De B
- **Préparation de colHist** :
  - 18 colonnes, triée du plus récent au plus ancien, texte identique dans les trois copies ;
  - valeurs Heloise remplacées par « vide » morceau par morceau ;
  - pour Heloise, seul ce qui change est affiché ;
  - la demande n'est pas répétée entre le motif et la référence.
- **Vue filtrée `colHistVue`**, construite par une seule formule (`VUE`, condition `COND`) :
  - `N` : numéro, continu sur l'A4 ;
  - `Fin` : fin de la frise, juste même si deux lignes sont identiques ;
  - `AvantW` : largeur de l'ancienne valeur, calculée dans la vue et non à l'ouverture de la fiche.
- **Variable unique `gHistF`**, toujours posée en entier.
- **Synthèse de la page en 5 cases**, ligne de compte, avertissements « lecture incomplète » et « journal en attente ».
- **Titre « Fiche · n sur m renseignés »** : largeur 340 et `Wrap = false`.
- **Fiche A4** :
  - tableau de 12 lignes de 36 px avec colonne N° ;
  - Avant et Après sur deux lignes ;
  - légende ;
  - pied daté de la lecture (`gFicheQuand`).
- **UDF `CoupeTexte`**, icône `x_imprimer`.
- **Correctif « N… » sur Scr_Etage** avec la règle de B : 6 occurrences, `PaddingRight = 0`.
- **IfError de la lecture d'étage** : variante de B, les deux branches finissent par true ou false.
- **Essai** :
  - régénération identique à v7 ;
  - clés des enregistrements de colHist ;
  - branche du cache ;
  - hauteurs de texte ;
  - textes fixes qui tiennent ;
  - pagination ;
  - aucune couleur de thème sur la feuille A4.

### Nouveau dans la fusion
- **Résumé à +30, hauteur 64** : trois lignes de taille 11 demandent 58 à 62 px, la marge haute comprise. Le résumé finit à +94 dans une
  palette de 96. `PaddingRight = 0` sur le résumé de la palette Historique seulement, pour que la ligne 1 (210 px estimés) tienne.
- **Rubriques** : un changement d'utilisation fait dans MIHA (« Nom du local », « Service ») reste en Identité. La rubrique « Nom et
  service Heloise » ne contient que les lignes Heloise V2.
- **Synthèse** :
  - la case « Dernier changement » montre l'auteur seul, sans texte coupé (défaut de B) ;
  - les noms longs et la liste des auteurs sont coupés proprement par `CoupeTexte`, avec le texte entier dans l'info-bulle ;
  - la case 5 s'intitule « Projet du local · N° FM ».
- **Puces des années** :
  - au-delà de 7 puces, la galerie montre ses flèches de défilement (`ShowNavigation`) ;
  - la puce « Toutes » ne porte pas de compte, sinon elle serait coupée à 80 px ; le compte est déjà sur la puce Source « Toutes · n ».
- **Icônes vides corrigées** :
  - `ele_imgListing` (Scr_Elements) : `Ico2C("x_imprimer", gPal.HxAccentTexte, gPal.HxChaud)` ;
  - `bor_imgImprimer` (Scr_Bordereau) : `Ico2C("x_imprimer", gPal.HxMarque, gPal.HxChaud)`.
- **Colonne « Projet » du journal** (ajout d'Anand, 16 h 45), voir le §4.
- **Mise en page de la page** :
  - colonne « Champ · rubrique · projet » de 236 px ;
  - zone Avant → Après de x 384 à 772 (388 px), au lieu de 372 à 772 ;
  - la ligne de compte (y 256) se place entre les filtres (y 216) et les en-têtes de colonnes (y 280).

## 2. Géométrie finale (écran 1366 × 768)

### Colonne de droite de Scr_Local (`loc_rectDroite` 1016, 144, 334 × 608, inchangée)

| Élément | v7 (x, y, w, h) | T16 (x, y, w, h) |
|---|---|---|
| Titre et indice du plan | 1032, 156 et 178 | inchangés |
| Plan `loc_imgPlan` | 1032, 202, 302, 232 | **1032, 202, 302, 192** |
| Lien `loc_lblPlanOuvrir` | 1032, 438, 160, 24 | **1032, 398, 160, 24** |
| Séparateur `loc_rectSepD` | 1032, 484, 302, 1 | **1032, 428, 302, 1** |
| Palette Influences (fond et bouton) | 1032, 500, 302, 116 | **1032, 440, 302, 96** |
| Palette Éléments (fond et bouton) | 1032, 628, 302, 116 | **1032, 544, 302, 96** |
| Palette Historique (fond et bouton) | absente | **1032, 648, 302, 96** (fin à 744) |

Les éléments d'une palette sont placés par rapport au haut Y de son cadre :

| Élément | v7 | T16 |
|---|---|---|
| Icône | 1048, Y+18, 28 × 28 | 1048, **Y+12**, 28 × 28 |
| Titre | 1090, Y+14, 200 × 26 | 1090, **Y+8**, 200 × 26 |
| Résumé | 1090, Y+42, 220 × 60 | 1090, **Y+30**, 220 × **64** |
| Chevron | 1308, Y+50, 16 × 16 | 1308, **Y+40**, 16 × 16 |

Les écarts entre palettes restent de 8 px. Les textes actuels d'Influences et d'Éléments tiennent en 3 lignes au plus ; l'essai le
vérifie.

### Ailleurs sur Scr_Local
- « Fiche · n sur m renseignés » reste à 332, 150, avec une hauteur de 38. Sa largeur passe à 340. Il est en Encre, semi-gras, avec le
  rôle Heading2 et `Wrap = false`.
- « Réécrire le journal (n) » ne bouge pas (760, 150, 230 × 38).

### Scr_Historique

| Élément | Position (x, y, w, h) |
|---|---|
| Retour « Local 001 » | 72, 72, largeur du texte + 54, 40 |
| Titre | y 62 ; sous-titre y 98, 760 × 22 |
| Imprimer | 1178, 74, 156 × 40 (place de « Listing A4 ») |
| Synthèse | 72, 140, 1278 × 64, 5 cases de 255 |
| Rubriques | 72, 216, 196 × n·40 |
| « Effacer les filtres » | sous la liste |
| Note « journal en attente » | 72, 656, 196 × 88 |
| Source | 284 (libellé) et 340, 216, 336 × 36 (puces de 112) |
| Année | 696 (libellé) et 748, 216, 602 × 36 (puces de 80) |
| Compte | 284, 256 |
| Lecture incomplète | 700, 256, 650 × 22, aligné à droite |
| En-têtes de colonnes | y 280 |
| Frise | 284, 302, 1066 × 450, lignes de 64 |

Dans une ligne de la frise, les positions sont relatives à la galerie :
- point à 14 ;
- date à 36 (96 px), puis « hh:mm · MIHA » ou « Heloise V2 » ;
- champ, puis « rubrique · projet 000001 », à 140 (236 px) ;
- Avant barré (largeur `AvantW`), flèche, Après en gras, à partir de 384 ; le motif en italique sur deux lignes dessous (388 px) ;
- auteur, puis demande ou lot, à 784 (256 px), alignés à droite.

### Scr_HistA4

| Élément | Position |
|---|---|
| Marque | y 54 |
| Titre | y 74 |
| Résumé de la vue et filtres | y 106 |
| Édition | 1000, 56, 326 × 66 |
| Trait | y 132 |
| Identification | 2 × 4 cases, y 142 et 186 |
| Trait | y 232 |
| En-tête du tableau | 40, 242, 1286 × 28 |
| Lignes | 12 × 36 px, de y 270 à 702 |
| Légende | y 704 |
| Pied | trait à 730 ; sources (950 px) et visa à 734 |

- **Colonnes** (x, w) : N° 40, 34 ; Date 74, 90 ; Champ · rubrique 164, 174 ; Avant 338, 190 ; Après 528, 190 ; Par 718, 120 ; Source · projet
  · réf. 838, 180 ; Motif · origine 1018, 308.
- **Pagination** : `LastN(FirstN(colHistVue, page × 12), …)`, comme le Bordereau. 14 lignes donnent 2 pages, 59 lignes en donnent 5.
- **Pas de signature** « Anand Reckem - BIM Support » : ni Scr_Bordereau ni Scr_FicheInfl ne l'ont.
- **Mention « sans valeur contractuelle »** : reprise de Scr_Bordereau.

## 3. Résumé de la palette : texte exact et cas
Titre : « Historique du local » (sans compte).

Formule `loc_lblNHist.Text` :
```
With({jl: gJourCle = gCleLocal, hl: gHelCle = gCleLocal, n: CountRows(colHist), d: First(colHist)}, With({p: Coalesce(d.Projet, gLoc.Project_Info.Value)},
 If(!jl && !hl, If(IsBlank(gCharge), "Historique non lu" & Char(10) & "Rouvrez le local pour relire", "Lecture de l'historique…"),
  With({x: If(!jl, "incomplet : journal MIHA non lu", !hl, "incomplet : Heloise V2 non lu", ""), pj: If(IsBlank(p), "sans projet", "projet " & p)},
   If(n = 0, "Aucun changement enregistré" & Char(10) & Coalesce(x, "journal MIHA et Heloise V2") & Char(10) & CoupeTexte(pj, 11, 212),
    CoupeTexte(n & If(n > 1, " changements", " changement") & " · " & pj, 11, 212) & Char(10) &
    CoupeTexte(d.Jour & " · " & d.Qui, 11, 212) & Char(10) & CoupeTexte(Coalesce(x, d.Contexte), 11, 212))))))
```

Couleur : `If((gJourCle = gCleLocal && gHelCle = gCleLocal) || !IsBlank(gCharge), gPal.Encre2, gPal.Chaud)`. Pendant une lecture
normale, il n'y a donc pas d'alerte.

**Projet affiché** : celui du dernier changement s'il est renseigné dans le journal, sinon le projet actuel du local
(`gLoc.Project_Info.Value`), sinon « sans projet ».

**Contexte** :
- la demande Heloise, sous la forme « Demande Heloise 0102 » ;
- sinon la catégorie du motif ;
- pour le motif « Autre », la précision saisie ;
- sinon l'origine.

Cas vérifiés mot pour mot par `essai.py` (simulation sur `rounds/T15/A/historique_001.json`) :

| Cas | Ligne 1 | Ligne 2 | Ligne 3 | Couleur |
|---|---|---|---|---|
| Normal | 14 changements · projet 000001 | 18/11/2026 · Anand Reckem | Demande Heloise 0102 | Encre2 |
| Local sans projet | 14 changements · sans projet | 18/11/2026 · Anand Reckem | Demande Heloise 0102 | Encre2 |
| Dernier changement avec projet (000002) | 12 changements · projet 000002 | 17/03/2026 · Anand Reckem | Relevé sur place | Encre2 |
| Un seul changement | 1 changement · projet 000001 | 14/03/2023 · Anand Reckem | Relevé sur place | Encre2 |
| Aucun changement | Aucun changement enregistré | journal MIHA et Heloise V2 | projet 000001 | Encre2 |
| Lecture en cours | Lecture de l'historique… | | | Encre2 |
| Journal et Heloise non lus | Historique non lu | Rouvrez le local pour relire | | Chaud |
| Heloise V2 non lu | 12 changements · projet 000001 | 17/03/2026 · Anand Reckem | incomplet : Heloise V2 non lu | Chaud |
| Journal MIHA non lu | 2 changements · projet 000001 | 18/11/2026 · Anand Reckem | incomplet : journal MIHA non lu | Chaud |
| Heloise non lu, rien dans le journal | Aucun changement enregistré | incomplet : Heloise V2 non lu | projet 000001 | Chaud |
| Nom très long | 14 changements · projet 000001 | 18/11/2026 · Marie-Christine … | Demande Heloise 0102 | Encre2 |

Le libellé accessible du bouton lit le même texte, lignes séparées par des virgules, suivi de « . Ouvrir l'historique ».

## 4. Colonne « Projet » du journal (ajout d'Anand, 16 h 45)

### Écriture
Toute ligne écrite dans le journal porte le projet du local au moment du changement. La valeur suit le format d'une colonne de
recherche : `{Id, Value}`, ou vide.

- **Scr_Relire** : les deux constructions de `colJournalAttente` (changements de la fiche et influences externes) reçoivent
  `Projet: If(IsBlank(gProjetID), Blank(), {Id: gProjetID, Value: gLoc.Project_Info.Value})`.
- **Scr_Utilisation** : les deux lignes (nom, service) écrites directement pour chaque local reçoivent
  `Projet: If(IsBlank(r.Project_Info.Id), Blank(), {Id: r.Project_Info.Id, Value: r.Project_Info.Value})`.
  - `r` est l'enregistrement HEL-ISE renvoyé par le Patch du local : c'est le projet de **ce** local, même si plusieurs locaux
    changent en une fois.
  - L'essai vérifie que `r` est bien en portée.
- **Scr_Local et Scr_Influences** (« Réécrire le journal ») réécrivent `colJournalAttente` telle quelle. Le projet y est donc déjà, et
  ces formules ne changent pas.
- **Schéma**, vérifié identique partout par l'essai (4 enregistrements construits, plus les 4 réécritures de la collection) :
  `Title, LocalID, Site, Champ, Avant, Apres, Motif, Origine, Lot, Demande, Projet`.
- **Générateurs d'origine** : ces formules viennent de `tools/` (miha_t13 et suivants), non modifiés. T16 les post-traite avec un
  `assert` sur le nombre de remplacements. À reporter dans le générateur lors de l'intégration si l'architecte le souhaite.

### Lecture et affichage
- **colHist** reçoit la colonne `Projet` : `j.Projet.Value` pour le journal, "" pour Heloise. Elle a 21 colonnes, dans le même ordre
  dans les trois copies.
- **Page** : la deuxième ligne de la colonne champ affiche « rubrique · projet 000001 » quand le projet est renseigné. L'en-tête de
  colonne devient « Champ · rubrique · projet ».
- **A4** : la colonne « Source · projet · réf. » affiche « MIHA · projet 000001 ».
- Il n'y a pas de filtre par projet (non demandé).

## 5. À coller dans Studio (par rapport à v7)

### Écrans modifiés (à remplacer)
1. **Scr_Local** :
   - onglet Journal supprimé et titre simple ;
   - colHist enrichie (3 copies) ;
   - IfError de la lecture d'étage ;
   - colonne de droite (plan et trois palettes) ;
   - 6 contrôles de palette ajoutés, 10 retirés : 151 → 147 contrôles.
2. **Scr_Etage** : défaut « N… » corrigé (6 `AvantW`, `PaddingRight = 0` sur `eta_lblHistAvant`).
3. **Scr_Elements** : icône « Listing A4 » (`ele_imgListing.Image`) seulement.
4. **Scr_Bordereau** : icône « Imprimer » (`bor_imgImprimer.Image`) seulement.
5. **Scr_Relire** : `Projet` dans les deux lignes mises en attente (`rel_btnEcrire.OnSelect`).
6. **Scr_Utilisation** : `Projet` dans les deux lignes de journal (`uti_btnGo.OnSelect`).

### Écrans nouveaux
- **Scr_Historique** (130 contrôles).
- **Scr_HistA4** (64 contrôles).

### Écrans inchangés
Scr_Garde, Scr_Pole, Scr_Site, Scr_Coupe, Scr_Influences, Scr_FicheInfl.

### App.Formulas (ajouts seulement)
- `Icones2C` : trois lignes après `cadenas` (`x_historique`, `x_heloise`, `x_imprimer`). La table passe de 9 à 12 lignes.
- À la fin :
  - `HistRubriques` (10 lignes : k, t, ico) ;
  - l'UDF `CoupeTexte(t, taille, w)`.
- Noms vérifiés libres : `HistRubriques`, `CoupeTexte`, `gHistF`, `colHistBrut`, `colHistVue`, `Scr_Historique`, `Scr_HistA4`.

### Ordre de collage
App.Formulas, puis Scr_Historique et Scr_HistA4 (cibles de navigation), puis Scr_Local, Scr_Relire, Scr_Utilisation, Scr_Etage,
Scr_Elements et Scr_Bordereau.

## 6. Risques
1. **Ligne 1 du résumé à la limite** : « 14 changements · projet 000001 » mesure 210 px estimés pour 220 disponibles.
   - Si le rendu réel est plus large, la ligne passe à la ligne et le contexte sort par le bas.
   - Le chevron (1308) touche la fin de la ligne dans la maquette. C'est déjà le cas des résumés Influences dans v7.
   - À vérifier en aperçu Studio. Repli possible : écrire « 14 changements · 000001 ».
2. **Colonne de recherche Projet** :
   - l'écriture `{Id, Value}` vers une colonne de recherche SharePoint est la forme admise par Power Apps ; Studio peut demander
     `{Id, Value}` sans autre champ ;
   - `Blank()` dans une branche de If : si Studio refuse le type, remplacer par une valeur vide de même schéma ;
   - à valider au premier collage de Scr_Relire et Scr_Utilisation ;
   - un `colJournalAttente` restée en mémoire d'une session antérieure (ancien schéma) n'existe pas après republication.
3. **Lecture de `j.Projet.Value` depuis `colJournal`** : comme `j.Lot` et `j.Demande` aujourd'hui, la colonne doit être rapatriée par
   la lecture du journal (sélection de colonnes de Power Apps). À vérifier en aperçu sur le local 001, dont les lignes 13 à 24 portent
   000001.
4. **Plan réduit** de 232 à 192 px : un plan en portrait perd environ 17 %. Le lien vers le PDF reste.
5. **Estimation des largeurs** (`LargeurTexte`, `CoupeTexte`) : approchée. Les valeurs courtes (« Non », « Oui », « 30 min ») ne sont
   jamais coupées selon l'essai, ce qui reste à vérifier en aperçu, sur la page comme sur l'étage.
6. **Rubrique déduite du libellé** : un libellé de fiche renommé fait passer les anciennes lignes en « Autre ». Elles restent visibles.
7. **Impression** : `Print()` imprime une page d'écran à la fois. Au-delà de 12 lignes, il faut imprimer page par page, comme pour le
   Bordereau.
8. **Non mesuré** : le coût ajouté à l'ouverture lente de la fiche, c'est-à-dire la préparation de colHist (2 LookUp sur colFiche par
   ligne de journal, puis un tri). Le cache de 10 min (`gFicheCle`) est intact. À mesurer avec la sonde T14.
9. **Fraîcheur** : un changement fait par un autre utilisateur peut apparaître jusqu'à 10 min plus tard (règle T14).
10. **Validation hors ligne seulement** : les essais `fxcheck` et `to_fr` ne remplacent pas un collage dans Studio.
