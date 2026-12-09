# T19 — Équipe C : confrontation (tour 2)

9 décembre 2026. Lu : `A/PROPOSITION.md` et `B/PROPOSITION.md`. PNG regardés : A1, B1, B2, B4, B6, B9.
A n'a pas encore publié de `CONFRONTATION.md`. Je pars donc de la liste de colonnes du §6 de A. Si A la modifie, un seul endroit change (§1 de `PROPOSITION_v2.md`).
Ma v2 est dans `PROPOSITION_v2.md`, `maquette_C_v2.html` et `v2_C1…`, `v2_C2…`, `v2_C3….png`.

## 1. Accords

- **Avec A** :
  - population `Existe? = « Oui »` exactement ;
  - la formule « somme des champs renseignés ÷ somme des champs applicables », jamais une moyenne de pourcentages ;
  - les champs conditionnels Nom_GE et Nom_GP ;
  - bouche-trous « NA », « 0 », « - » comptés vides ;
  - jointure des influences par `Local.Id`, jamais par le titre ;
  - « vide » plutôt que 0 ;
  - aucun filtre non délégable sur HEL-ISE.
  
  Ma v2 applique la définition de A ligne par ligne (masque de 20 caractères, §4 de la v2).
- **Avec B** :
  - un seul jeu d'agrégats calculé au chargement, et l'écran ne lit rien d'autre ;
  - aucun total partiel pendant la lecture ;
  - « Recalculer » ;
  - le clic sur un bloc ouvre la coupe ;
  - les libellés de service gardés tels quels ;
  - PKG et CHM « hors coupe ».
  
  Ma maquette v2 reprend son cadre au pixel près : en-tête, rail avec sous-entrée, bandeau, tableau de 472 px, panneau de 790 px.
- **Point commun aux trois équipes** : CHM (HEL-ISE) = CON (référentiels) ? C'est la même question à Anand. B y ajoute un indice : les projets « CHM - … » sont rangés sous CON.

## 2. Ce que la voie retenue (tranches + `Existe = Oui` côté serveur) empêche, et la solution

La voie 1d ne fait jamais passer les 47 214 lignes « Non » par Power Apps : c'est d'ailleurs son gain (5,7 fois moins de lignes). Tout chiffre qui a besoin de ces lignes devient donc impossible tel quel.

| Ce que l'écran voulait | Équipe | Pourquoi c'est impossible | Solution v2 |
|---|---|---|---|
| Note « hors périmètre » : 1 amiante = Oui, 41 degrés RF sur des lignes non existantes ([A8]) | A | Ces lignes ne sont pas lues | **Résolu par le filtre élargi** : chaque tranche lit `Existe = Oui` **ou** `Surface > 0` **ou** `Amiante = Oui` **ou** un degré RF. Seules les lignes « Non » qui portent une donnée arrivent, ≤ 648 lignes (606 + 41 + 1, recoupements inconnus), soit +6,5 %. Le tri se fait dans l'appli : `colTdbLoc` pour les existants, `colTdbHors` pour la note |
| D7 : 606 lignes avec surface, 7 082 m² | A | idem | Résolu, même filtre (`Surface > 0`) |
| « 10 029 **sur 57 244 lignes** » (bandeau, total) | B | Le total des lignes n'est jamais lu | **Retiré par défaut** : « 10 029 locaux existants », sans le total. Pour le garder, il faut l'une des deux voies du bas de ce tableau |
| « sur 19 952 » par site, CHM « sur 3 300 » | B | idem | idem |
| « 16 sites sans local existant · 16 200 lignes Non » ; B3 « Les 2 200 lignes de ce site… » | A et B | On ne sait pas qu'un site a des lignes « Non » sans les lire | Liste tirée des Business Units : sites avec structure et sans local existant. Au relevé, cela fait **18** : les 16 des pôles 2 à 5, plus CON et HDN, qui n'ont aucune ligne dans HEL-ISE ; 17 si CHM = CON. B3 devient « Aucun local existant dans HEL-ISE pour ce site », sans nombre de lignes |
| « 23 sites dans HEL-ISE » | B | idem | « 7 sites avec des locaux existants » (calculé) |
| « 1 ligne sans valeur dans Existe ? » (Méthode) | A et B | Ligne sans donnée, donc non lue | Retiré : c'est un constat du relevé, pas un chiffre calculé au chargement |

**Rétablir les comptes de lignes, si Anand y tient (question Q5)** :
- **S-b, passe légère** : lecture des lignes « Non » avec la seule colonne `Title`, lancée **après** l'affichage des chiffres. Les comptes de lignes s'affichent alors à part, avec leur propre « … ».
  - Coût selon la mesure M1b : environ 6 à 25 s (EST.) si une ligne à une colonne coûte autant qu'en REST (0,25 ms).
  - Environ 44 à 176 s si elle coûte autant qu'une ligne complète (3,46 ms) : la passe est alors rejetée.
- **Voie 2 (flux)** : le flux lit toutes les lignes côté serveur. Il renvoie les comptes par site presque sans coût de plus (une boucle sur 23 sites). C'est le seul vrai argument nouveau pour la voie 2. Si les comptes de lignes deviennent une exigence et que S-b est trop lente, la bascule vers le flux est justifiée.

## 3. Corrections demandées à B

1. **Squelette de chargement (B9)** : B9 montre les 7 sites qui ont des locaux existants, triés, CHM compris, « 16 200 lignes » et « 23 sites dans HEL-ISE ». Avant la lecture, l'appli ne connaît rien de cela, et en voie 1d elle ne connaîtra jamais les 16 200.
   - Squelette proposé (v2_C1) : les 8 sites du pôle 1 qui ont une structure dans les Business Units (déjà en mémoire), par ordre alphabétique, puis « Autres pôles · 16 sites avec structure ».
   - À la fin, le tableau passe à l'ordre de B et ajoute CHM. Ce saut de mise en page n'arrive qu'au premier chargement.
   - « Recalculer » garde, lui, les chiffres précédents, estompés (règle « Refetch keeps the frame » de `dataviz/interaction.md`).
2. **`SiteId` du clic sur un bloc (B §2.7)** : `LookUp(colSites, Nom = ThisItem.Site, ID)` est ambigu. CHT existe dans PO1 et dans PO7, CHA deux fois dans PO2 (T10, décision 4). Il faut lire `colTdbSite.SiteId`, calculé une fois avec `Pôle.Value`, `Nom` et `Statut.Value = "Actif"`. `Pole` vient de la colonne `Pôle` de HEL-ISE, qui existe aussi pour CHM, absent des BU.
3. **« Hors coupe »** : il n'est plus écrit à la main. `colTdbBloc.HorsCoupe` le calcule : bloc absent de `colBU` pour ce pôle et ce site. Au relevé, il vaut vrai pour PKG et pour les 3 blocs de CHM.
4. **Remplissage** : 15,5 % (définition provisoire de B, 20 champs) devient 18,0 % (définition de A). Mon calcul fournit `Ren` et `App` par site et par bloc, et `colTdbChamp` champ par champ : B n'a qu'un tableau à remplacer.
5. **Remplissage par bloc** (B §5, « si C le chiffre ») : il est chiffré. `colTdbBloc.Ren / App` ne coûte aucune requête.
6. **Question 3 de B (date « Modifié »)** : je lis `Modifié` (+1 colonne). `colTdbBloc.DerModif` et `colTdbSite.DerModif` donnent la dernière modification connue par bloc et par site. L'afficher ou non reste à B et à Anand.

## 4. Corrections demandées à A

1. **Calcul dans les contrôles (A §6)** : `Sum(Filter(colRemp, Site = s), Ren)` et `CountIf(Filter(colRemp, Site = s), TxtRens(Service))` (17 × 8) placés dans des `Items` sont recalculés à chaque rendu et à chaque sélection. C'est la cause des 55 s de gel mesurées en T14.
   - Proposition : tout est précalculé une fois dans `colTdbChamp` (168 lignes : 21 lignes par portée × 7 sites + groupe) et `colTdbSite`. Les galeries ne filtrent que ces petites collections.
2. **`colRemp = AddColumns(colLocEx, …)`** garde les 25 colonnes brutes : enregistrements de choix, booléens, textes. Ma v2 réduit chaque local à 19 champs, dont un masque texte de 20 caractères. Le comptage par champ se fait par `Mid(Masque, i, 1)`, piloté par une seule table `ChampsRempl`, qui porte la définition de A.
3. **Surface « renseignée si > 0 »** : B affiche n/N avec « avec surface », soit 7 248, compté non vide dans le relevé. Les deux équipes doivent prendre la même règle, celle de A (> 0). Une surface à 0 ferait baisser n sous 7 248 : écart non relevé, c'est M4.
4. **Locaux à risque distincts** : A borne le nombre entre 69 et 74. `CountRows(colTdbRisque)` le donne exactement au chargement.
5. **« 16 sites… 16 200 lignes préparées »** (pied du panneau A1) : même limite que pour B (§2).

## 5. Ce que je change chez moi
- **Libellés de service** : j'abandonne le regroupement `Lower(Trim(Service))` de ma v1. A (D4) et B veulent les services tels qu'encodés.
- **Filtre des tranches** : il passe de `Existe = Oui` au filtre élargi (§2). Il reste délégable en principe, à vérifier (mesure M2b).
- **Colonnes** : celles de A, plus `Title` (n° de local, étage, liste des risques), `Pôle` (clic vers la coupe, CHM) et `Modifié`. Cela fait **28 colonnes**. Je ne lis pas `Item_ID` : la tranche est connue par la requête.
- **Petites listes** : j'ajoute `HEL-ISE_Influences_Externes` (34 lignes) et le référentiel RGIE (68 lignes, s'il n'est pas déjà lu) pour les influences de A.
- **Tranche en échec** : la v1 calculait quand même et marquait « partiel ». Désormais, le calcul attend. On propose « Relire la tranche n » ou « Afficher sans elle (chiffres incomplets) » (v2_C3). Pour la direction, un total qui manque une tranche ne doit jamais avoir l'air complet.

## 6. Nouvelle question pour Anand
- **Q5** : faut-il garder les **nombres de lignes préparées** (« sur 57 244 lignes », « 16 200 lignes Non ») ? Ils ne répondent à aucune des quatre questions de 20 h 19. Les garder coûte soit une seconde lecture (S-b, selon M1b), soit le flux (voie 2).
