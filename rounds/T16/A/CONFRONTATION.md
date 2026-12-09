# T16 : confrontation de la table A avec la proposition de la table B

## Méthode
- J'ai lu en entier `rounds/T16/B/PROPOSITION.md` et `t16_b.py` (593 lignes), et j'ai regardé les cinq maquettes de B.
- J'ai lancé `python3 -B rounds/T16/B/essai_b.py`. Il finit par « Résultat : OK », avec 1 318 noms uniques ; Scr_Historique a
  126 contrôles et Scr_HistA4 64.
- J'ai mesuré les textes avec la même estimation que `LargeurTexte`, et j'ai vérifié dans
  `v7/App.Formulas.en.pfx` les clés d'`IcoTab`.
- Je n'ai modifié aucun fichier de B.
- La confrontation a montré trois défauts chez moi. Je les ai corrigés dans `rounds/T16/A/` (voir §5), puis j'ai relancé
  `essai_a.py` : il donne toujours « Résultat : OK ».

Dans l'ensemble, B est solide. Je n'ai trouvé chez B **aucun défaut bloquant** : la syntaxe, les types de l'IfError, le
`Concurrent`, la délégation, le cache et l'invalidation sont justes. Les défauts ci-dessous sont des défauts d'affichage ou de
choix.

## 1. Défauts trouvés dans B

### Important
1. **Le résumé affiche « Historique non lu » en Chaud pendant chaque lecture normale.**
   - Code : `RESUME = 'With({n: …, jo: gJourCle = gCleLocal, ho: gHelCle = gCleLocal, …}, If(!jo && !ho, "Historique non lu" & Char(10) & "Rouvrez le local pour relire", …`.
   - Le chemin lent de la fiche commence par `Set(gJourCle, ""); Set(gHelCle, "")`, puis lit les deux sources dans le
     `Concurrent`. Pendant toute la lecture, `jo` et `ho` sont faux : la palette dit « Historique non lu, rouvrez le local », en
     couleur d'alerte, alors que la lecture est en cours.
   - Le voile de chargement ne couvre l'écran qu'au bout de 0,25 s et n'est opaque qu'à 55 %. Le message reste donc lisible.
   - Vérifié en relisant la formule et l'OnVisible de v7 (ligne 6 de `Scr_Local.yaml`) : `RESUME` ne teste jamais `gCharge`.
   - Correctif : celui de la table A, `If(IsBlank(gCharge), "Historique non lu…", "Lecture de l'historique…")`, avec une couleur
     Chaud seulement si `IsBlank(gCharge)`.
2. **Le plan perd 68 px (232 → 164, soit 29 %).**
   - Code : `PLAN_H, LIEN_Y, SEP_Y = 164, 370, 406`.
   - C'est le seul élément visuel qui sert sur le terrain, et Anand a dit « on ne change rien au graphisme ». Un plan en
     portrait tombe à environ 116 px de large à l'affichage.
   - Vérifié par le calcul : en mode Fit sur 302 × 164, une feuille A3 portrait (rapport 1,41) mesure 116 × 164.
   - La table A garde 192 px ; je propose 184 px en fusion (§3).
3. **Une ligne d'origine MIHA quitte sa rubrique.**
   - Code : `J_RUB = '… j.Origine = "Changement d'utilisation", "Nom et service Heloise", …'`.
   - « Nom du local » et « Service » écrits par Scr_Utilisation vont dans la rubrique Heloise, et non dans Identité. Avec le
     filtre « Identité », on ne voit donc pas les changements de nom faits par le circuit de MIHA.
   - Ce n'est pas faux, puisque ces changements passent par une demande Heloise « M… ». Mais le résultat surprend.
   - Vérifié en simulant : aucune ligne de test n'a cette origine. Le cas est réel en production (le circuit Utilisation).
   - En fusion, je retiens pourtant le choix de B et je le dis à Anand (§3, colHist), parce que le filtre Source distingue
     MIHA de V2.

### Mineur
4. **Le contexte « Autre » perd la précision saisie.**
   - Code : `J_CONTEXTE = '… !IsBlank(j.Motif), First(Split(j.Motif, " : ")).Value, …'`.
   - Pour « Autre : panneau acoustique ajouté », la palette affiche « Autre ». La table A affiche la précision, limitée à
     36 caractères.
5. **Le détail de la case « Dernier changement » de la page est coupé.**
   - Code : `s: … d.Qui & " · " & d.Contexte`, dans une étiquette de 230 px en taille 10.
   - « Anand Reckem · demande Heloise 0102 (V2) » mesure 262 px estimés. Le texte finit en « … » sur les données de test
     elles-mêmes. L'info-bulle le rattrape.
6. **Le bouton « Imprimer » n'est pas à la place de « Listing A4 ».**
   - Code : `bouton(1194, 74, 156, 40, …)`, alors que `ele_btnListing` est à x 1178 (`W - 32 - 156`), vérifié dans v7.
   - Les deux pages « sur le modèle de Scr_Elements » ont donc 16 px d'écart.
7. **Le titre de la palette et l'icône ne sont plus alignés comme avant.**
   - Code : icône à +18 et titre à +10 (avant : +18 et +14). Le centre de l'icône est maintenant 9 px sous celui du titre, au
     lieu de 5 px.
   - L'écart se voit sur les trois palettes. La table A garde 5 px (icône à +12, titre à +8).
8. **Pied de l'A4.** La phrase « Généré par MIHA. » perd « sans valeur contractuelle », que portent Scr_Bordereau et
   Scr_FicheInfl. C'est un détail de cohérence.

### Vérifié chez B et juste
- La préparation de `colHist` est faite une fois, avec un texte identique dans les trois copies ; la branche « cache » n'est
  pas touchée.
- Le défaut IfError de l'étage est corrigé dans les trois copies.
- `Patch(r, {N, Fin, AvantW})` sur un enregistrement fusionne les champs, et `Index(v, Value)` porte sur moins de 60 lignes :
  c'est correct.
- La pagination A4 est vérifiée pour 0, 1, 13, 14 et 59 lignes.
- Les noms sont libres. La fiche A4 n'a pas de voile de chargement, et son préfixe `ha4` évite le doublon avec `his`, ce qui
  est plus simple que mon ajout à `chargement.SANS`.

## 2. Ce que B fait mieux que la table A
1. **Icônes vides.** B a vu que `IcoSvg("rapports")` et `IcoSvg("pdf")` n'existent pas dans `IcoTab`. Je les avais utilisées
   sur mes deux boutons « Imprimer », qui s'affichaient donc vides. C'était un défaut réel chez moi, corrigé avec `x_imprimer`
   de B.
2. **Le « N… » de T15 corrigé là où il est né, sur Scr_Etage.** La consigne le demandait. Je ne l'avais évité que sur ma
   nouvelle page ; c'est corrigé chez moi, avec ma règle et le même périmètre que B (6 occurrences et `PaddingRight = 0`).
3. **La date de lecture au pied de l'A4.** B écrit « lues le » avec `gFicheQuand`, l'heure réelle de lecture du journal, cache
   compris. J'écrivais l'heure d'édition, ce qui est faux quand la fiche sort du cache. Corrigé chez moi.
4. **La fiche A4 est plus lisible et plus sûre une fois imprimée.**
   - Les lignes font 34 px, avec une sous-ligne : date et heure, champ et rubrique, source et référence.
   - Une colonne N° continue d'une page à l'autre permet de recoller des pages imprimées séparément.
   - L'identification contient « Changements imprimés » et « Filtre ».
   - Mes lignes de 28 px, en une seule ligne de texte, se lisent moins bien sur papier.
5. **Les périodes fixes** (toute la période, 12 derniers mois, 3 dernières années). Elles ne débordent jamais, alors que mes
   puces d'année débordent au-delà de 7 ans (mon risque 6).
6. **La vue filtrée est construite sans `Patch` sur une recherche de ligne.** `Fin = (i = CountRows(v))` est juste même avec
   deux lignes identiques. J'avais dû ajouter la colonne `Id` pour m'en protéger.
7. **La note « journal en attente »** sur la page : les changements écrits dans HEL-ISE sans leur ligne de journal sont
   signalés au lieu d'être tus. Je l'ai reprise.
8. **La largeur sûre des lignes du résumé (195 px)** et l'UDF `CoupeTexte`. Un nom très long finit en « … » au lieu de faire
   passer le contexte à une quatrième ligne cachée, qui était mon risque 1.
9. **La synthèse de la page en cinq cases** : le premier et le dernier changement séparés, le statut du projet sous le projet.

## 3. Recommandation de fusion, élément par élément

| Élément | Retenu | Raison |
|---|---|---|
| Palette (contrôles, dessin) | A et B sont équivalents ; on garde les décalages de A (icône +12, titre +8, résumé +34, chevron +40) | L'alignement icône et titre reste celui de v7 |
| Désactivation | `If(locEdit, …)`, chez les deux | |
| Géométrie de la colonne | **Compromis** : palettes de 96 px avec **12 px** d'écart, comme v7 | Les deux exigences d'Anand : écart d'origine et plan le moins réduit |
| Texte du résumé | Lignes de B coupées par `CoupeTexte` à 195 px, plus l'état « Lecture… » de A, plus le projet (§4) | |
| colHist | Colonnes de B, plus `An` (si l'on garde les années) ; règle de rubrique de B (changement d'utilisation → « Nom et service Heloise »), à confirmer par Anand ; contexte « Autre » de A (la précision) ; `N`, `Fin` et `AvantW` calculés dans la vue (B) | La vue de B est plus robuste et numérote pour l'A4 |
| Page | Gabarit A (liste des rubriques à 40 px avec icônes et barre de part, Imprimer à x 1178 comme Scr_Elements) ; synthèse en 5 cases de B ; ligne de compte et avertissement « lecture incomplète » de B ; note « journal en attente » | La liste de A copie celle des disciplines ; les informations de B sont plus complètes |
| Filtres | Rubrique : liste de A ; Source : B ou A (identiques) ; Période : **périodes fixes de B** | Pas de débordement, texte d'impression stable |
| Variable des filtres | `gHistF = {Rub, Src, Per}` de B | Un seul `Set` par clic, une seule variable à lire pour l'A4 |
| Fiche A4 | **B** (13 lignes de 34 px, N°, identification « Changements imprimés » et « Filtre », date de lecture `gFicheQuand`), avec « sans valeur contractuelle » rétabli au pied | Lisibilité à l'impression |
| IfError de l'étage (Scr_Local) | Identique chez A et B ; un seul des deux textes | |
| « N… » (Scr_Etage et page) | Correctif sur Scr_Etage, 6 occurrences et `PaddingRight = 0` ; règle « + 8 % + 12 px, court ≤ 72 px » de A, ou « + 10 % + 6 px, court ≤ 92 » de B | Les deux protègent « Non », « Oui » et « 30 min » ; la règle de B garde entières des valeurs un peu plus longues, à préférer |
| Icônes | `x_historique` (dessins presque identiques), `x_imprimer` de B, `x_heloise` de A si l'on garde l'icône par rubrique | |
| Hors T16, à signaler à l'architecte | `ele_imgListing` (Scr_Elements) et `bor_imgImprimer` (Scr_Bordereau) affichent aussi des icônes vides en v7 | Une ligne chacun : `Ico2C("x_imprimer", …)` |

**Géométrie du compromis (x, y, w, h).**

| Élément | Position |
|---|---|
| Plan | 1032, 202, 302, **184** |
| Lien vers le PDF | 1032, **390**, 160, 24 |
| Séparateur | 1032, **420**, 302, 1 |
| Palette Influences | 1032, **432**, 302, 96 |
| Palette Éléments | 1032, **540**, 302, 96 |
| Palette Historique | 1032, **648**, 302, 96 (fin à 744) |

Les écarts entre palettes sont de 12 px, comme dans v7. Le plan perd 48 px : c'est 20 px de plus que chez A et 20 px de moins
que chez B.

## 4. « Le projet ou autre » : réexamen
Anand écrit : « ça serait bien de savoir qui a modifié, ainsi que le projet ou autre ». Les deux tables ont remplacé le projet par
le contexte du dernier changement. Cela répond à « ou autre » mais pas à « le projet », qu'il nomme en premier. Je propose
d'afficher **les deux**, chacun là où il est vrai :
- le projet est une donnée **du local** : je l'accole au nombre de changements, sur la ligne qui décrit le local ;
- le contexte est une donnée **du dernier changement** : je le place sous la date et l'auteur.

On évite ainsi de faire croire que l'auteur a agi « dans le projet », puisque le journal n'enregistre pas de projet.

**Texte exact proposé** (trois lignes, chaque ligne coupée par `CoupeTexte` de B à 205 px) :

```
14 changements · projet 000001
18/11/2026 · Anand Reckem
Demande Heloise 0102
```

**Formule**, avec `p` = le numéro de projet seul :

```
With({jl: gJourCle = gCleLocal, hl: gHelCle = gCleLocal, n: CountRows(colHist), d: First(colHist),
      p: LookUp(colLocaux, Title = gCleLocal).Project_Info.Value},
 If(!jl && !hl, If(IsBlank(gCharge), "Historique non lu" & Char(10) & "Rouvrez le local pour relire", "Lecture de l'historique…"),
  With({x: If(!jl, "Journal MIHA non lu", !hl, "Heloise V2 non lu", "")},
   CoupeTexte(If(n = 0, "Aucun changement", n & If(n > 1, " changements", " changement")) &
              If(IsBlank(p), " · sans projet", " · projet " & p), 11, 205) & Char(10) &
   If(n = 0, Coalesce(x, "journal MIHA et Heloise V2"),
      CoupeTexte(d.Jour & " · " & d.Qui, 11, 205) & Char(10) & CoupeTexte(Coalesce(x, d.Contexte), 11, 205)))))
```

Dans la formule, `p` peut aussi être lu par `gLoc.Project_Info.Value`, déjà en mémoire. Le numéro FM et le statut restent sur la
page et sur l'A4.

**Les cas**
- Local sans projet : « 14 changements · sans projet ».
- Aucun changement : « Aucun changement · projet 000001 », puis « journal MIHA et Heloise V2 ».
- Lecture incomplète : la troisième ligne devient « Heloise V2 non lu », en Chaud.
- Rien de lu : « Historique non lu », « Rouvrez le local pour relire », en Chaud.
- Lecture en cours : « Lecture de l'historique… ».

**Place.** « 14 changements · projet 000001 » mesure 210 px estimés et « 18/11/2026 · Anand Reckem » 184 px. Les deux tiennent
dans l'étiquette de 220 px moins sa marge de 5. Pour un code de projet plus long, `CoupeTexte` coupe en « … ».

**Libellé accessible.** Il dit la phrase entière : « Historique du local : 14 changements, projet 000001. Dernier changement le
18/11/2026 par Anand Reckem : demande Heloise 0102. Ouvrir l'historique ». La date est ainsi rattachée sans ambiguïté au
dernier changement.

**Ce qui reste ouvert pour Anand :** s'il veut le projet **au moment du changement**, il faut une colonne Projet dans « MIHA -
Journal des locaux ». C'est une modification de liste, donc avec son accord.

## 5. Corrections faites chez la table A après cette lecture
- **Icônes** : `x_imprimer` a été ajoutée à `Icones2C`, qui passe à 12 lignes. Les deux boutons Imprimer l'utilisent.
  L'essai vérifie maintenant que chaque clé d'`IcoSvg` et d'`Ico2C` des écrans touchés existe.
- **Scr_Etage** : le correctif « N… » est appliqué aux 6 occurrences, avec `PaddingRight = 0`. L'essai contrôle que seules ces
  propriétés changent et que « Non », « Oui », « vide », « 30 min », « AD1 » et « G0 » ne sont plus coupés.
- **Pied de l'A4** : il affiche `gFicheQuand`.
- **Page** : la note « journal en attente » a été ajoutée (`his_lblAttente`, 72, 628, 196 × 112).
- **Maquettes et documentation** : régénérées avec l'icône `x_imprimer` ; `PROPOSITION.md` a une section 11.
- **Résultat** : `python3 -B rounds/T16/A/essai_a.py` donne « Résultat : OK ». Il y a 1 301 noms uniques et Scr_Historique a 126
  contrôles.
