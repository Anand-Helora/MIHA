# T16 : confrontation de la table B avec la proposition de la table A

J'ai lu en entier `rounds/T16/A/PROPOSITION.md`, `t16_a.py` et `essai_a.py`, et j'ai regardé les quatre maquettes de A. Je n'ai modifié aucun fichier de A.

J'ai vérifié par trois moyens :
- j'ai lancé `python3 -B rounds/T16/A/essai_a.py`, qui finit par **Résultat : OK** ;
- j'ai appliqué `t16_a.ecran` et `t16_a.nouveaux` à la chaîne de `tools/miha_t15.py` puis lu les propriétés produites, avec le lecteur `controles` de l'essai T14 ;
- j'ai simulé les largeurs avec la copie Python de `LargeurTexte` (de `essai_b.py`) et les hauteurs avec la règle « taille × 4/3 × 1,2 à 1,3 par ligne, plus la marge haute de 5 px d'une étiquette ».

## 1. Défauts réels dans la proposition A

Je n'ai trouvé **aucun défaut bloquant**. Toutes les formules de A sont équilibrées. Les types des IfError concordent. Les `Concurrent` sont intacts et aucune lecture SharePoint n'est ajoutée. Le cache de la fiche n'est pas touché, l'invalidation est conservée, et les colonnes de colHist sont identiques dans les trois copies. Je ne vois pas non plus d'erreur de type Power Fx qui ferait refuser le collage. Ni l'essai de A ni le mien ne peuvent toutefois remplacer un collage dans Studio.

### Importants

**I1. Le résumé de la palette perd sa troisième ligne, celle du contexte.**
- Code : `PAL_RESUME_H = 56`. Après traitement, `loc_lblNHist` est à Y 682, Height 56, VerticalAlign Top, sans `PaddingTop`, donc avec la marge de 5 px par défaut.
- Trois lignes de taille 11 demandent 5 + 3 × 17,6 à 19,5 px, soit 57,8 à 62,2 px, pour 56 disponibles. La ligne « Demande Heloise 0102 », qui répond précisément à « le projet ou autre », est donc coupée en bas.
- L'essai de A vérifie la largeur de chaque ligne (215 px), mais pas la hauteur. Sa maquette dessine les lignes à un interligne plus serré, ce qui cache le défaut.
- Vérification : lecture des propriétés produites et calcul.

**I2. Le défaut T15 « N… » pour « Non » reste sur Scr_Etage, là où il a été constaté.**
- Code : `TRAITE = {'Scr_Local': _local}`.
- Après `t16_a.ecran`, Scr_Etage contient toujours six fois `LargeurTexte(a, 10, false) + 4`.
- A corrige la largeur de l'ancienne valeur sur la nouvelle page seulement. La consigne demandait de corriger le défaut T15.
- Vérification : comptage dans le YAML produit.

**I3. Sur la fiche A4, les cases de deux lignes sont coupées.**
- Code : `R4, Y4, HL4 = 15, 278, 28`, avec des étiquettes `Wrap = true`, `Height = 28` et `PaddingTop = 0` (`hia_lblC3` en taille 10, `hia_lblC6` en taille 9).
- Deux lignes de taille 10 demandent 32 à 34,7 px et deux lignes de taille 9 demandent 28,8 à 31,2 px. La seconde ligne est donc coupée en bas. Cela touche 12 motifs sur 14 dans les données de test, ainsi que l'ancienne valeur « Salle d'attente consultations · Consultations externes ».
- La maquette de A montre d'ailleurs ce texte qui déborde sur le séparateur (ligne du 08/11/2023), et plusieurs motifs collés à la ligne suivante.
- C'est le point le plus important pour la lisibilité à l'impression. La proposition promet « deux lignes de texte au plus par case », mais la hauteur ne les permet pas.

**I4. Un nom d'auteur long fait disparaître le contexte.**
- Code : la ligne 2 est `d.Jour & " par " & d.Qui`, sans coupe.
- « 18/11/2026 par Marie-Christine Vandenberghe » demande 332 px estimés pour 215. Elle passe sur deux lignes, et la troisième ligne, déjà coupée par I1, sort du cadre.
- A le cite parmi ses risques, mais ne le traite pas.

### Mineurs

1. **Pied de la fiche A4 trop long et date inexacte.** Le texte du pied demande environ 1 050 px dans une étiquette de 900 px en `Wrap = false`, donc « sans valeur contractuelle » est coupé. De plus, « lues le » affiche `locEdite`, la date d'édition, et non la date de lecture (`gFicheQuand`). Avec le cache de 10 min, les deux dates peuvent différer.
2. **Icônes vides.** `IcoSvg("rapports")` (bouton Imprimer de la page) et `IcoSvg("pdf")` (fiche A4) visent des clés absentes de `IcoTab`. Les deux nouveaux boutons Imprimer auraient donc une icône vide. C'est le défaut existant de Scr_Elements et Scr_Bordereau, recopié.
3. **Libellé de rubrique coupé.** « Nom, service Heloise » demande 137 px (estimation + 10 %) pour 136 px dans `his_lblRub`.
4. **Heloise V2 sans valeur par défaut par morceau.** `H_AVANT` concatène sans `Coalesce` sur chaque morceau. Un `Room_Name` vide donne « · Circulations » au lieu de « vide · Circulations ». Si ni le nom ni le service ne changent, la ligne affiche « X → X ».
5. **Demande répétée.** `J_POURQUOI` se termine par « · demande M0012 », alors que `Ref` affiche aussi « demande M0012 » juste en dessous (page) ou dans la colonne voisine (A4).
6. **Écarts inégaux dans la colonne.** Il y a 12 px avant la première palette et 8 px entre les palettes. Avant T16, l'écart entre palettes était de 12 px.
7. **Années trop nombreuses.** Au-delà de 7 années, les puces « Année » sortent de la galerie, qui n'a pas de barre de défilement. A le cite.
8. **Un même circuit sur deux filtres.** Les changements d'utilisation (circuit Heloise de MIHA, demandes « M… ») sont classés en Identité, alors que les demandes Heloise V2 sont en « Nom et service Heloise ». Deux changements de même nature tombent ainsi sous deux filtres différents.

## 2. Ce que A fait mieux que moi

1. **Une colonne `Id`** (« J » & ID, « H » & ID) rend chaque ligne unique. Ma vue numérotée (`Sequence`, `Index`) est sûre aussi, mais l'Id est plus simple et sert de référence stable.
2. **Une liste des rubriques au même dessin que les disciplines de Scr_Elements** : icône `Ico2C`, compte, barre de part de 3 px, chaude quand elle est choisie. C'est plus fidèle à « même dessin » que mes lignes de texte.
3. **Des en-têtes de colonnes au-dessus de la frise** (« Date », « Champ · rubrique », « Avant → après · motif », « Par · demande ou lot »). Ma frise n'en a pas, et cinq colonnes se lisent mieux avec des titres.
4. **Un filtre par année** : un clic, des valeurs présentes dans les données, et un titre parlant à l'impression (« année 2024 »). Mes périodes relatives (12 mois, 3 ans) changent de sens d'un jour à l'autre sur un document imprimé.
5. **Un état « Lecture de l'historique… »** pendant `gCharge`, au lieu de « non lu », pendant la première lecture.
6. **Un plan plus grand** : 192 px au lieu de 164.
7. **Un essai plus exigeant sur la conformité** : il compare 629 propriétés de l'en-tête et du rail à celles de Scr_Elements, et il compte les sources SharePoint de chaque écran.
8. **Un contexte plus riche** : pour le motif « Autre », A prend la précision saisie, qui est plus parlante.
9. **Une page qui dit ce qu'elle filtre.** Le sous-titre passe en orange si la lecture est incomplète et donne « n changements affichés sur m ». Le message de vue vide écrit les filtres en clair.
10. **Une fiche A4 plus complète.** L'identification ajoute le type de local et les auteurs, et la ligne de synthèse écrit les filtres en clair.
11. **« vide » en italique**, qui se distingue d'une vraie valeur.

À mon avantage, j'ai :
- corrigé Scr_Etage ;
- dimensionné le résumé à 64 px et la fiche A4 avec la marge voulue ;
- protégé le résumé avec `CoupeTexte` ;
- daté la lecture avec `gFicheQuand` ;
- créé une icône d'impression propre (`x_imprimer`) ;
- ajouté l'avertissement « journal en attente » (`colJournalAttente`) ;
- ajouté une colonne N° à la fiche A4, pour recoller les pages ;
- vérifié dans l'essai que les textes fixes tiennent dans leurs étiquettes.

**Correction de mon côté après lecture de A.** Ma fiche A4 avait des lignes de 34 px, ce qui était juste pour deux lignes de taille 10 (32 à 34,7 px). Je suis passé à **12 lignes de 36 px**, de y 270 à y 702 ; 59 lignes font toujours 5 pages. J'ai ajouté à `essai_b.py` deux contrôles de hauteur (lignes A4 et résumé de la palette). `essai_b.py` donne de nouveau **Résultat : OK**, et les maquettes sont régénérées.

## 3. Recommandation de fusion, élément par élément

| Élément | Retenir | Détail |
|---|---|---|
| Suppression de l'onglet, titre « Fiche · n sur m » | A = B | Identiques. Garder ma largeur de 340 et `Wrap = false`, que A n'ajoute pas. |
| Géométrie de la colonne | **A**, avec mes décalages internes corrigés | Plan 302 × 192, lien à 398, séparateur à 428, palettes de 96 px à 440, 544 et 648 (fin à 744). Dans chaque palette : icône +12, titre +6 (h 26), **résumé +30, h 64** (3 lignes, fin à +94), chevron +40. On garde le grand plan de A sans couper la troisième ligne (corrige I1). |
| Texte du résumé | Voir §4 | Compte dans le titre, trois lignes coupées par `CoupeTexte` (corrige I4), projet du local en ligne 3. |
| Couleur et cas « non lu » | A + B | Ajouter l'état « Lecture de l'historique… » de A (gCharge) à mes cas : rien de lu, aucun changement, lecture incomplète. Orange si une lecture a échoué. |
| colHist | Base B, plus `Id` de A | Mes `Coalesce` par morceau pour Heloise (corrige le mineur 4). « Changement d'utilisation » en « Nom et service Heloise ». `Pourquoi` sans la demande (la demande va dans `Ref`). Ajouter `Id` et `An` de A. `AvantW`, `N` et `Fin` sont calculées par la vue, pas à l'ouverture de la fiche (les deux tables le font). |
| Vue `colHistVue` | A (`AddColumns` + `Patch` sur `Last`, rendu sûr par `Id`) | Garder une seule condition de filtre, comme dans les deux propositions. |
| Page : en-tête, rail, retour, synthèse | A | Contrôle des 629 propriétés gardé dans l'essai. Synthèse en 4 cases de A, ou mes 5 cases si l'on veut séparer « premier » et « dernier ». |
| Page : rubriques | A | Icône, compte, barre de part. Libellé « Heloise (nom, service) » (146 px) au lieu de « Nom, service Heloise » (corrige le mineur 3). |
| Page : source, période | Source identique ; **année de A** | Limiter aux 5 dernières années, plus une puce « Avant », ou laisser la galerie défiler avec une barre (corrige le mineur 7). |
| Page : frise | A (en-têtes de colonnes) + B | Garder ma colonne Réf. à 204 px (le lot de 23 caractères tient), mon avertissement « journal en attente » et ma ligne d'état sous les filtres. |
| Fiche A4 : modèle, en-tête, identification | A | Type de local, Auteurs, filtres en clair dans la synthèse. |
| Fiche A4 : tableau | **B** | 12 lignes de 36 px, colonne N°, Avant et Après à 190 px sur deux lignes, motif en taille 9 sur deux lignes (corrige I3). |
| Fiche A4 : pied | B | « …lues le » & `Text(gFicheQuand, …)` & « . Généré par MIHA. », qui tient dans 900 px (corrige le mineur 1). Pas de signature, comme les autres fiches. |
| Icônes | B pour l'impression, A pour Heloise | `x_historique` (les deux sont presque identiques ; garder celle de A, dont l'aiguille est plus courte) ; `x_imprimer` (B) sur les deux boutons Imprimer (corrige le mineur 2) ; `x_heloise` (A) pour la rubrique. Signaler à Anand que `rapports` et `pdf` manquent dans `IcoTab`. |
| IfError de la lecture d'étage (Scr_Local, 3 copies) | A = B | Même correctif. |
| « N… » pour « Non » | **B** | Page et Scr_Etage (6 occurrences, `PaddingRight = 0`) (corrige I2). |
| Intégration | A | `nouveaux()` passe par l'émission du générateur et complète `CH.SANS` en mémoire. C'est plus simple pour l'architecte que mon `_emet`. |

## 4. « Le projet ou autre » : réexamen

Anand a écrit : « pour le resumé ca serait bien de savoir qui a modifié. ainsi que le projet ou autre ».

La lecture littérale est : **le projet, et à défaut autre chose**. A et moi avons écarté le projet du local pour une raison juste : le journal n'enregistre pas de projet, et coller le projet actuel du local à un changement passé crée un lien que rien n'écrit. Mais cette raison justifie seulement de **ne pas présenter le projet comme celui du changement**. Elle ne justifie pas de le retirer : Anand l'a demandé nommément.

Je recommande donc de montrer les deux, en séparant les deux sens :
- le contexte appartient au changement : il suit la date et l'auteur ;
- le projet appartient au local : il occupe sa propre ligne, avec le mot « Projet » de la rubrique de la fiche.

Il y a cinq informations (nombre, date, qui, contexte, projet) pour quatre places (le titre et trois lignes). Le nombre passe donc dans le titre, sur le modèle de l'ancien onglet « Journal · n » que la palette remplace.

**Titre (`loc_lblTHist.Text`)** : la largeur passe de 200 à 214 (1090 à 1304, avant le chevron), car « Historique du local · 14 » demande 205 px.
```
If(gJourCle = gCleLocal && gHelCle = gCleLocal && !IsEmpty(colHist), "Historique du local · " & CountRows(colHist), "Historique du local")
```

**Résumé (`loc_lblNHist.Text`)** :
```
With({n: CountRows(colHist), jo: gJourCle = gCleLocal, ho: gHelCle = gCleLocal, d: First(colHist), p: LookUp(colFiche, k = "pid", v)},
 If(!jo && !ho, If(IsBlank(gCharge), "Historique non lu" & Char(10) & "Rouvrez le local pour relire", "Lecture de l'historique…"),
  n = 0, If(jo && ho, "Aucun changement" & Char(10) & "ni dans le journal MIHA" & Char(10) & "ni dans Heloise V2",
            "Aucun changement lu" & Char(10) & If(jo, "Heloise V2 non lu", "Journal MIHA non lu")),
  CoupeTexte("Dernier : " & d.Jour & " · " & d.Qui, 11, 195) & Char(10) &
  CoupeTexte(d.Contexte, 11, 195) & Char(10) &
  If(!jo, "Journal MIHA non lu", !ho, "Heloise V2 non lu", IsBlank(p), "Aucun projet lié au local", CoupeTexte("Projet " & p, 11, 195))))
```

Exemples (le titre, puis les lignes ; largeurs estimées) :

| Cas | Titre | Ligne 1 | Ligne 2 | Ligne 3 |
|---|---|---|---|---|
| Données de test, sans projet | Historique du local · 14 | Dernier : 18/11/2026 · Anand Re… | demande Heloise 0102 (V2) | Aucun projet lié au local |
| Local avec projet | Historique du local · 14 | Dernier : 17/03/2026 · Anand Re… | Relevé sur place | Projet 000001 · FM 2024-012 (191 px) |
| Heloise non lu | Historique du local | Dernier : 17/03/2026 · Anand Re… | Relevé sur place | Heloise V2 non lu (orange) |
| Rien de lu, aucun changement | inchangé | inchangé | inchangé | inchangé |

- « Dernier : 18/11/2026 · Anand Reckem » demande 242 px. `CoupeTexte` le ramène à 195 et coupe donc le nom.
- Si l'on préfère garder le nom entier, il faut écrire la ligne 1 sans « Dernier : », soit « 18/11/2026 · Anand Reckem » (184 px). Le sens « dernier » se lit alors par le compte du titre et par l'infobulle.
- Je recommande cette seconde forme. Ligne 1 : `CoupeTexte(d.Jour & " · " & d.Qui, 11, 195)`.
- Le libellé accessible du bouton dit tout en clair : « Historique du local : 14 changements, dernier le 18/11/2026 par Anand Reckem, demande Heloise 0102 (V2). Projet du local : aucun. Ouvrir l'historique ».
- Les autres places où l'on voit le projet ne changent pas : la case « Projet du local » de la page et l'identification de la fiche A4.
- La question pour Anand reste ouverte : une colonne « Projet » dans « MIHA - Journal des locaux » permettrait d'enregistrer le projet au moment de chaque changement. C'est une modification de liste, donc il faut son accord.

Je n'ai pas codé ce texte dans `t16_b.py`. C'est une recommandation pour la fusion, et le titre avec le compte est un choix que l'architecte doit valider. Les largeurs ci-dessus sont calculées avec la copie de `LargeurTexte` de `essai_b.py`.

## Résumé en 10 lignes
1. A est solide : son essai passe (OK), et je n'y trouve aucun défaut bloquant ni d'erreur de cache, d'invalidation ou de colonnes.
2. Important : le résumé de A fait 56 px pour 3 lignes qui en demandent 58 à 62, donc la ligne du contexte est coupée.
3. Important : le défaut « N… » reste sur Scr_Etage chez A (6 occurrences non corrigées).
4. Important : les lignes A4 de 28 px coupent la seconde ligne des cases sur deux lignes (12 motifs sur 14).
5. Important : un nom d'auteur long n'est pas coupé chez A et chasse le contexte. Viennent ensuite huit défauts mineurs (pied A4 trop long et mal daté, icônes vides…).
6. A fait mieux : Id unique, rubriques au dessin de Scr_Elements, en-têtes de colonnes, filtre par année, état « lecture en cours », plan de 192 px, essai de conformité de l'en-tête.
7. J'ai corrigé un défaut chez moi : lignes A4 passées de 34 à 36 px (12 par page), contrôles de hauteur ajoutés, essai_b de nouveau OK.
8. Fusion : géométrie de A avec un résumé à +30 et h 64, colHist de B plus `Id` et `An`, page de A avec ma colonne Réf. et l'avertissement « journal en attente ».
9. Fusion, suite : fiche A4 de A pour l'en-tête, de B pour le tableau et le pied ; icône `x_imprimer` ; correctifs IfError et « N… » sur les deux écrans.
10. Projet : je recommande de montrer le contexte du changement et le projet du local sur deux lignes distinctes, le compte passant dans le titre (« Historique du local · 14 »).
