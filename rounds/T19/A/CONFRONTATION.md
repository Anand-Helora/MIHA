# T19, équipe A, tour 2 : confrontation avec B et C, et v2

Lu : `rounds/T19/B/PROPOSITION.md` et les PNG B1, B2, B3, B5 ; `rounds/T19/C/PROPOSITION.md` et C1, C2, C3.
Chiffres v2 : `calcul_v2.py` (sortie `calcul_v2.json`), recalculés aussi dans `maquette_A.html` ; source unique
`rounds/T19/data/locaux_agregats.json` (relevé du 09/12/2026, 20 h 40). La v1 reste dans `PROPOSITION.md` et
`maquette_A_v1.html` ; les PNG sans préfixe sont la v1, les PNG `v2_…` la v2.

## 1. Accords

**Avec B**
- Population `Existe? = "Oui"`, poids égal par champ, BU, Code, Titre HAP, Projet, Extraction et Pulsion hors du
  pourcentage. B et A sont arrivés là séparément.
- « Vide » n'est jamais « 0 » : « non renseigné », « aucune surface », n/N, colonnes de risque retirées quand le champ
  n'a aucune réponse sur le site (B10b). Le même principe est dans mes panneaux (« vide », couverture « sur n »).
- Les réponses « Oui » ne s'additionnent pas en locaux, faute de croisement (B : « 5 réponses Oui » ; A : pas de total).
- CHM absent des référentiels ; **PKG absent des Business Units** : je ne l'avais pas vu, je le reprends (§6).

**Avec C**
- Voie 1d (tranches de 2 000 `Item_ID`, `'Existe?' = "Oui"` côté serveur, `ShowColumns`, vagues de 4) plus rattrapage
  par `Modifié`. Le calcul se fait une fois, dans de petites collections ; aucun `GroupBy` dans un `Items`.
- Site, bloc et étage tirés de `Title` : c'est la clé que l'écran Étage lit, donc un clic de bloc ouvre les mêmes locaux.
- `colTdbBloc` porte `Rens` et `Appl` : **le remplissage par bloc devient gratuit**. C'était ma proposition P2, absente du
  relevé ; B peut l'afficher dans l'onglet Blocs.
- Le compteur de remplissage est généré par `build.py` depuis une seule liste : je fournis cette liste au §2.4.

## 2. Désaccords, et la règle unique qui les tranche

### 2.1 Les trois définitions sur les mêmes données

| Portée | **Règle v2 (retenue)** | A tour 1 (17 champs) | B tour 1 (20 champs) |
|---|---:|---:|---:|
| **Groupe** | **16,2 %** (30 988 / 191 463) | 18,0 % | 15,5 % |
| Kennedy (KEN) | **20,9 %** | 22,2 % | 20,9 % |
| Lobbes (CHL) | **20,6 %** | 23,1 % | 19,6 % |
| Tubize (CHT) | **19,8 %** | 22,1 % | 18,8 % |
| Jolimont (CHJ) | **19,4 %** | 21,6 % | 18,5 % |
| Nivelles (CHN) | **18,6 %** | 20,8 % | 17,7 % |
| CHM, Warquignies (CHW) | **0 %** | 0 % | 0 % |

### 2.2 Ce qui change, point par point

| Point | A tour 1 | B tour 1 | **v2** | Raison |
|---|---|---|---|---|
| Lits, Fauteuils | hors score | comptés | **comptés, 0 accepté** | Je reprends B. 0 est une réponse, comme pour les personnes, que je comptais déjà. Garder l'un et exclure les autres était incohérent. |
| Protection incendie | hors score | comptée | **hors score** | Le choix 30 / 60 / 90 / 120 n'a pas de valeur « sans » : un vide veut dire « pas RF » ou « pas encodé ». C'est la raison pour laquelle B exclut lui-même Extraction et Pulsion. Elle reste dans Risques (69 locaux RF). |
| Groupes d'extraction et de pulsion | comptés si la case est cochée | montrés à part, hors du % | **comptés si la case est cochée** | Règle d'Anand, citée : « groupe d'extraction seulement si Extraction = oui ». L'objection de B (le relevé ne croise pas case et groupe) ne vaut que pour la maquette : l'appli calcule local par local. Avec la v2, les deux bornes du relevé donnent le même arrondi partout (Jolimont 19,4 % dans les deux cas), donc B peut afficher des valeurs exactes au dixième. |
| Influences externes | fraction familles ÷ 17 | oui si au moins une famille | **oui si les 17 familles sont encodées** | Anand dit « oui/non ». Une seule famille sur 17 n'est pas une fiche d'influences remplie. L'éditeur de T13 remplit les familles ensemble (« valeurs normales »). Les trois lectures donnent 2 locaux aujourd'hui. |

L'écart de B à v2 (15,5 % → 16,2 %) vient de deux choses : la protection incendie retirée (−69 au numérateur, −10 029 au
dénominateur) et les groupes ajoutés au dénominateur (+903 cases Extraction, +9 Pulsion, 0 groupe renseigné sûr).

### 2.3 La règle unique v2 (à coder par B, à charger par C)

- **Population** : locaux dont `'Existe?' = "Oui"` (texte exact).
- **Formule** : `Remplissage = Σ renseignés ÷ Σ applicables`, sommés sur les locaux du bloc, du site ou du groupe.
  Même poids pour chaque champ. Jamais une moyenne de pourcentages.
- **Principe** : un champ compte si « vide » ne peut vouloir dire que « pas encodé », c'est-à-dire s'il offre une réponse
  pour chaque cas réel (« Non », G0, 0 lit).
- **Applicables par local : 19 + [Extraction cochée] + [Pulsion cochée].**

| Rang | Rubrique | Champ (nom affiché HEL-ISE) | Renseigné si |
|---:|---|---|---|
| 1 | Identité | `Nom local` | `TxtRens` : non vide après `Trim`, et ni « na », ni « 0 », ni « - » (casse ignorée) |
| 2 | Identité | `Service` | `TxtRens` |
| 3 | Identité | `Nom du Département` | `TxtRens` |
| 4 | Usage | `Type de local` (choix) | une valeur |
| 5 | Usage | `Type de Sol` (choix) | une valeur |
| 6 | Dimensions | `Surface` | > 0 |
| 7 | Dimensions | `Périmètre` | > 0 |
| 8 | Dimensions | `Hauteur Sous plafond` | > 0 |
| 9 | Dimensions | `Nombre de personnes?` | non vide (0 compte) |
| 10 | Dimensions | `NbLit` | non vide (0 compte) |
| 11 | Dimensions | `NbFaut` | non vide (0 compte) |
| 12 | Technique | `Climatisé?` (Oui/Non) | une valeur (« Non » compte) |
| 13 | Sécurité | `Degré de protection électrique` (G0, G1, G2) | une valeur |
| 14 à 18 | Sécurité | `Amiante`, `Produit Dangereux?`, `RX?`, `Contrôlé?`, `Surveillé?` (Oui/Non) | une valeur (« Non » compte) |
| 19 | Influences externes | `HEL-ISE_Influences_Externes`, jointure par `Local.Id` | familles distinctes encodées = familles du référentiel (17) |
| 20 | Technique, conditionnel | `Nom_GE` | applicable seulement si `Extraction` = vrai ; alors `TxtRens` |
| 21 | Technique, conditionnel | `Nom_GP` | applicable seulement si `Pulsion` = vrai ; alors `TxtRens` |

**Hors score** : `Extraction`, `Pulsion` (cases à cocher : « non » = non ou pas encodé), `Degré de protection incendie`
(pas de « sans »), `Titre_HAP` (Kennedy seul), `Project_Info` (lien facultatif), `Code`, `BU`, `Item_ID`, `Existe?`.

**Affichage** : « 100 % » seulement si rien ne manque, « 0 % » seulement si rien n'est rempli ; sinon 99,9 % et
« < 0,1 % » ; jamais « 0,0 % » (B affiche aujourd'hui « 0,0 % » pour CHM et CHW). La fraction est toujours à côté.

**Rubriques du groupe, pour les jauges de B (lecture seule, pas de moyenne)** : Identité 53,7 % · Usage 0,4 % ·
Dimensions 24,4 % · Technique < 0,1 % (au plus 0,2 % si les 19 groupes encodés sont tous sur des locaux cochés) ·
Sécurité 0,1 % · Influences externes < 0,1 %.

Pour B, dans `gen_b.py`, la règle tient dans un tableau. Il faut lire Extraction, Pulsion, Nom_GE et Nom_GP pour le
dénominateur :
```
const RUB=[['Identité',['Nom local','Service','Nom du Département']],['Usage',['Type de local','Type de sol']],
 ['Dimensions',['Surface','Périmètre','Hauteur sous plafond','Nombre de personnes','NbLit','NbFaut']],
 ['Technique',['Climatisé?']],['Sécurité',['Degré de protection électrique','Amiante','Produit dangereux?','RX?','Contrôlé?','Surveillé?']],
 ['Influences externes',[]]];                                   // 18 champs du relevé + influences = 19
app(s) = N(s)*19 + ext(s) + pul(s);  ren(s) = Σ champs + infl(s) + max(0, Nom_GE - (N - ext)) + max(0, Nom_GP - (N - pul))
```
La dernière partie donne la borne sûre du relevé ; elle vaut 0 partout aujourd'hui.

### 2.4 Pour C (`build.py`, `TdbLigne`)

Je remplace les deux compteurs `Rens` et `Appl` par **un masque de 21 caractères** : 1 = renseigné, 0 = vide,
« - » = sans objet. Les deux compteurs s'en déduisent, et le même masque donne les taux champ par champ par site ou
par bloc, sans 21 colonnes.

```
// App.Formulas (FR)
TxtRens(t: Text): Boolean = !IsBlank(Trim(t)) && !(Lower(Trim(t)) in ["na"; "0"; "-"]);
// TdbLigne (en-US), r = une ligne lue
Masque: If(TxtRens(r.'Nom local'),"1","0") & If(TxtRens(r.Service),"1","0") & If(TxtRens(r.'Nom du Département'),"1","0")
  & If(IsBlank(r.'Type de local'.Value),"0","1") & If(IsBlank(r.'Type de Sol'.Value),"0","1")
  & If(r.Surface > 0,"1","0") & If(r.Périmètre > 0,"1","0") & If(r.'Hauteur Sous plafond' > 0,"1","0")
  & If(IsBlank(r.'Nombre de personnes?'),"0","1") & If(IsBlank(r.NbLit),"0","1") & If(IsBlank(r.NbFaut),"0","1")
  & If(IsBlank(r.'Climatisé?'.Value),"0","1") & If(IsBlank(r.'Degré de protection électrique'.Value),"0","1")
  & If(IsBlank(r.Amiante.Value),"0","1") & If(IsBlank(r.'Produit Dangereux?'.Value),"0","1") & If(IsBlank(r.'RX?'.Value),"0","1")
  & If(IsBlank(r.'Contrôlé?'.Value),"0","1") & If(IsBlank(r.'Surveillé?'.Value),"0","1")
  & If(Coalesce(LookUp(colInflN, LocalId = r.ID).NbFam, 0) >= gNbFam,"1","0")
  & If(r.Extraction, If(TxtRens(r.Nom_GE),"1","0"), "-") & If(r.Pulsion, If(TxtRens(r.Nom_GP),"1","0"), "-"),
Rens: (compté sur Masque) Len(Masque) - Len(Substitute(Masque, "1", "")),
Appl: Len(Masque) - Len(Substitute(Masque, "-", "")),
AmR: !IsBlank(r.Amiante.Value), DangR: !IsBlank(r.'Produit Dangereux?'.Value), RXR: !IsBlank(r.'RX?'.Value)   // couverture des risques
```
- Dans `tdb_btnCalculer` : ajouter `NAmR`, `NDangR`, `NRXR` à `colTdbBloc` et `colTdbSite`. Sans eux, l'écran ne peut
  pas écrire « 3 sur 35 renseignés », ni « vide » au lieu de 0.
- Champ par site, une seule fois :
  `Clear(colTdbChamp); ForAll(GroupBy(colTdbLoc, Site, L) As g, Collect(colTdbChamp, ForAll(Sequence(21) As i, {Site: g.Site, Rang: i.Value, Ren: CountIf(g.L, Mid(Masque, i.Value, 1) = "1"), App: CountIf(g.L, Mid(Masque, i.Value, 1) <> "-")})))`.
  Cela fait environ 210 000 évaluations sur 10 029 lignes (EST., à mesurer dans M5).
- Influences, avant les tranches : `ClearCollect(colInflN, ForAll(Distinct(Filter('HEL-ISE_Influences_Externes', !IsBlank(InfluenceSelectionnee.Id)), Local.Id) As l, {LocalId: l.Value, NbFam: …}))`
  (34 lignes aujourd'hui) ; `gNbFam = CountRows(Distinct(colRefInfl, CodeFamille))` (référentiel de 68 lignes, à
  charger s'il ne l'est pas, `gInflLu`).
- **Risque futur, pas aujourd'hui** : quand la liste des influences dépassera 2 000 lignes (17 par local, donc vers 118
  locaux), `ClearCollect` la tronquera. Il faudra alors la lire par tranches, elle aussi.
- Non testé dans Studio : coercition `.Value` des choix Oui/Non, `Blank > 0` (faux attendu), `GroupBy` sans guillemets.

## 3. Colonnes définitives pour C

**HEL-ISE, 27 colonnes distinctes** (aucune autre) :

| Usage | Colonnes |
|---|---|
| Clé, tranche, position | `ID` (jointure des influences), `Item_ID` (tranches), `Title` (site, bloc, étage) |
| Filtre | `'Existe?'` : dans le `Filter` serveur des tranches (pas dans `ShowColumns`) ; dans `ShowColumns` du rattrapage 3c (un local passé à « Non » doit sortir) |
| Remplissage (21 positions du masque) | `'Nom local'`, `Service`, `'Nom du Département'`, `'Type de local'`, `'Type de Sol'`, `Surface`, `Périmètre`, `'Hauteur Sous plafond'`, `'Nombre de personnes?'`, `NbLit`, `NbFaut`, `'Climatisé?'`, `'Degré de protection électrique'`, `Amiante`, `'Produit Dangereux?'`, `'RX?'`, `'Contrôlé?'`, `'Surveillé?'`, `Extraction`, `Nom_GE`, `Pulsion`, `Nom_GP` |
| Risques, en plus | `'Degré de protection incendie'` |

`Service` et `Surface` servent aussi aux m² de B. Petites listes : `HEL-ISE_Influences_Externes`
(`Local`, `CodeInfluence`, `InfluenceSelectionnee`) et le référentiel RGIE pour le nombre de familles.

**Ce qui exige toutes les lignes, donc n'existe pas au chargement en voie 1d** (filtre `Existe = Oui` côté serveur) :

| Information | Qui l'affiche aujourd'hui | Que faire |
|---|---|---|
| « Hors périmètre » : 1 amiante = Oui, 41 degrés RF, 606 lignes avec surface (7 082 m²), 1 ligne sans `Existe?` | A (note sous les risques) | v2 : constat **daté** du relevé du 09/12, contrôle hors tableau (mesure M0 de C) |
| Nombre de lignes par site (« sur 19 952 lignes ») et total (« sur 57 244 lignes ») | B (tableau, bandeau) | à retirer en 1d, ou à afficher comme relevé daté |
| « 16 sites sans local existant, 16 200 lignes Non », « les 2 200 lignes des Buissonnets » | B (ligne repliée, B3), A v1 | en 1d, les sites sans local viennent des Business Units, **sans nombre de lignes**. On ne distingue plus un site à lignes « Non » (16) d'un site sans aucune ligne (HDN, et CON si CHM ≠ CON). |

Si la mesure fait basculer vers la **voie 2** (le flux lit toutes les lignes avant de filtrer), ces informations ne
coûtent presque rien. Je demande à C d'ajouter à la réponse du flux : `parsite` (lignes lues par code de site) et
`horsperimetre` (amiante = Oui, degré RF, surface > 0 et `Existe?` vide sur les lignes qui ne sont pas « Oui »).

## 4. CHM = CON : les deux cas (question posée à Anand)

Indices : blocs A, P, T de CHM dans HEL-ISE et de CON dans les Business Units (A 0..3, P -1..3, T -1..8) ; aucun CHM dans
la Liste des sites ni dans les BU ; aucun CON dans HEL-ISE ; projets « CHM - … » rangés sous CON (B).

**Un seul code pour les deux cas** : une formule nommée `SiteAlias = Table({HelIse: "CHM", Ref: "CON"})` si Anand dit
oui, `Table()` vide s'il dit non. La réponse d'Anand tient alors en une ligne d'App.Formulas. Aucune liste n'est modifiée.
- À la lecture (`TdbLigne`) : `Site: With({c: First(p).Value}, Coalesce(LookUp(SiteAlias, HelIse = c).Ref, c))` ; on garde `SiteHelIse: c` pour l'affichage.
- À la navigation vers l'étage : la requête HEL-ISE doit reprendre le code de HEL-ISE,
  `Coalesce(LookUp(SiteAlias, Ref = gNav.Site).HelIse, gNav.Site)`. Sinon `StartsWith(Title, "CON/A/N00")` ne trouve
  rien, puisque les titres sont « CHM/A/… ». Ce point vaut aussi pour l'écran Étage existant : à signaler à B.

| | Cas 1 : CHM = CON | Cas 2 : CHM ≠ CON (ou pas de réponse) |
|---|---|---|
| Nom affiché | « Constantinople », code « CON (CHM) », Mons, Pôle hospitalier | « CHM », « hors Liste des sites » |
| Coupe | blocs A, P, T ouvrent la coupe de CON | blocs « hors coupe » |
| Sites du référentiel sans local existant | 17 (HDN et 16 sites des pôles 2 à 5) | 18 (CON, HDN et 16) |
| Chiffres | inchangés : 1 028 locaux, BU seul, 0 %, risques « vide » | inchangés |
| Démarche | aucune | demander à Anand quel site, et s'il veut l'ajouter aux référentiels |

Maquette : `?chm=con` donne le cas 1 (`v2_A1c`, `v2_A6c`, `v2_A8c`) ; sans paramètre, le cas 2 (`v2_A1`, `v2_A9`).

## 5. Demandes aux autres équipes

**À B**
1. Remplacer le tableau `RUB` par celui du §2.3 et ajouter les 2 conditionnels au dénominateur. Valeurs attendues :
   groupe 16,2 %, CHJ 19,4 %, CHN 18,6 %, CHL 20,6 %, KEN 20,9 %, CHT 19,8 %, CHM et CHW 0 %.
2. Afficher « 0 % » au lieu de « 0,0 % ». Retirer l'étiquette « provisoire » quand Anand aura validé.
3. Retirer les nombres de lignes (« sur 19 952 », « 57 244 », « 16 200 », « 2 200 ») ou les marquer comme relevé daté (§3).
4. Sur chaque risque du panneau groupe, afficher la couverture (« amiante : 3, sur 35 renseignés »), comme le pied de
   B2 le fait déjà pour Jolimont.
5. Le remplissage par bloc existe dans `colTdbBloc` (`Rens`, `Appl`) : il peut entrer dans l'onglet Blocs.
6. Alias CHM ↔ CON dans les deux sens (§4).

**À C**
1. `TdbLigne` : le masque du §2.4 à la place de `If(IsBlank(...))`. Avec `IsBlank` seul, les « NA » et le service
   « 0 » de Tubize comptent comme remplis.
2. Ajouter la couverture des risques (`NAmR`, `NDangR`, `NRXR`) à `colTdbBloc` et `colTdbSite`.
3. Colonnes : 27, liste du §3 (et non « environ 30 »).
4. Voie 2 : ajouter `parsite` et `horsperimetre` à la réponse du flux.
5. Mesure M5 : ajouter le calcul de `colTdbChamp` (21 × 10 029 évaluations, EST.).

## 6. Ce que je reprends dans la v2

- De B : lits et fauteuils comptés ; icônes de risque en Alerte, avec le libellé (la couleur de B : un seul code de
  couleur pour les « Oui » à risque) ; **PKG « hors coupe »** dans le détail des risques de Jolimont, sans lien.
- De C : rien n'est lu hors des lignes « Oui ». La note « hors périmètre » devient un constat daté, et les sites sans
  local viennent du référentiel, sans nombre de lignes.
- La question CHM = CON traitée dans ses deux cas, à l'écran comme dans le code.

## 7. Maquettes v2 (`maquette_A.html`, 1366 × 768, rendues par `rendu_a.py`, toutes regardées)

| PNG | État |
|---|---|
| `v2_A1_remplissage_groupe_sombre.png` | Groupe 16,2 % ; 19 champs (lits, fauteuils dans Dimensions) ; 18 sites du référentiel sans local |
| `v2_A1c_remplissage_groupe_chm_egal_con.png` | Cas 1 : « Constantinople, CON (CHM) » ; 17 sites sans local |
| `v2_A1b_remplissage_groupe_clair.png` | Thème clair |
| `v2_A2_remplissage_jolimont_sombre.png`, `v2_A3_remplissage_kennedy_sombre.png` | Jolimont 19,4 %, Kennedy 20,9 % (lits 115, fauteuils 41) |
| `v2_A4_remplissage_champs_x_sites.png` | Vue tableau, 21 lignes de champs |
| `v2_A5_la_regle_v2.png` | « La règle » : principe, champs, et les trois règles comparées sur le même relevé |
| `v2_A6_donnees_a_verifier.png`, `v2_A6c_…_chm_egal_con.png` | 12 défauts, dont « sites sans local existant » ; CHM selon le cas |
| `v2_A7_risques_groupe_sombre.png` | Risques ; « hors périmètre » devenu constat daté, non lu au chargement |
| `v2_A8_risques_jolimont_pkg_hors_coupe.png` | Blocs A et D ouvrent la coupe ; PKG « hors coupe » |
| `v2_A8c_…_constantinople_chm_egal_con.png`, `v2_A9_risques_chm_hors_liste.png` | Les deux cas CHM côté risques (blocs A, P, T avec ou sans coupe) |

Contrôles de `rendu_a.py` sur les 13 états : 0 erreur de console, 0 texte coupé ou débordant. Clic sur Jolimont puis
Échap : retour au groupe. Au clavier, 21 tabulations jusqu'à Lobbes, puis Entrée : détail de Lobbes, focus resté sur la
ligne CHL.

## Résumé (8 lignes)

1. Règle unique v2 : 19 champs par local, plus le groupe d'extraction ou de pulsion si la case est cochée ; même poids ; seulement Existe = « Oui ».
2. Principe : un champ compte si « vide » ne peut vouloir dire que « pas encodé » ; d'où lits et fauteuils comptés (0 compte, comme B) et protection incendie exclue (pas de « sans »).
3. Résultat : groupe 16,2 % (A tour 1 : 18,0 %, B tour 1 : 15,5 %) ; KEN 20,9, CHL 20,6, CHT 19,8, CHJ 19,4, CHN 18,6, CHM et CHW 0 %.
4. Pour B : tableau `RUB` prêt à coller, valeurs attendues, « 0 % » et non « 0,0 % », couverture sur chaque risque, remplissage par bloc offert par C.
5. Pour C : 27 colonnes exactes, un masque de 21 caractères au lieu de `IsBlank`, couverture des risques à ajouter aux agrégats.
6. En voie 1d, rien n'est lu hors des lignes « Oui » : hors périmètre, lignes par site et « 16 200 lignes Non » deviennent datés ou disparaissent ; la voie 2 peut les renvoyer.
7. CHM = CON : une formule nommée `SiteAlias` couvre les deux cas, alias à appliquer aussi à la lecture de l'étage ; 17 ou 18 sites sans local.
8. Maquettes v2 : 13 états rendus et regardés ; PKG « hors coupe » repris de B ; 0 erreur, 0 débordement, focus clavier conservé.
