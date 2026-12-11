# Revue P3 : Scr_EnvFicheBU (evb_) et Scr_EnvFicheFlux (evf_), 11/12/2026

Fichiers relus : `env_fiches.py` (G), avec `env_tdb.py` (LIRE, FLUX, CHIFFRES) et `env_coupe.py` ; YAML assemblés
`Scr_EnvFicheBU.yaml` (YB, 2258 lignes) et `Scr_EnvFicheFlux.yaml` (YF, 2067 lignes) ; `rapport_genere.txt` ;
`TRAME_DECISION.md`, `DONNEES.md`, `colonnes_sources.txt`, `AVIS_CONSEILLER.md`, `P2_A_sur_C.md`. Aucun fichier du dépôt modifié.

## 1. Erreurs de formule probables dans Studio : aucune attendue
Vérifié, sans erreur probable :
- Champs de colEnvFlux (BuId, BU, Site, TypeId, TypeNom, Classe, PointId, Point, CircuitType, CircuitCode) : tous définis par FLUX.
- Choix : `'Classe réglementaire'.Value`, `'Catégorie'.Value` (Category, Choice), `PropStatus.Value` ; `BUID` est un nombre, comme gEnvSel.
- `Concat(Distinct(..., Point), Value, ", ")`, `Distinct(..., Coalesce(CircuitType, "aucun"))`, `PointId in colEnvPtsMix.Value` : justes.
- `LookUp(...).Champ` sur vide donne Blank, sans erreur ; Coalesce sur texte et sur `.Value` : juste.
- `Text(gEnv.CircCtrlLe, ...)` : protégé par IsBlank sur la fiche BU. Sur la fiche flux (YF 779), il ne l'est pas : pas d'erreur, mais « … le » pendant (point 3.6).
- Char(10) dans une étiquette (YF evf_lblOblTxt) : rendu en saut de ligne, 4 lignes dans 90 px.
- SVG des tuiles : `Index([...], Value).Value` dans ForAll(Sequence(4)) est juste ; gPal.HxLigne, HxTraitFort, HxEncre2 existent.
- Pas de « == », pas d'ImagePosition.TopLeft (Fit partout), pas de WrapCount. Dans les deux galeries, le rectangle cliquable est le dernier enfant (evb_btnAff, evf_btnBu).
- R06 LaunchTarget (YB 1028, YF 892) : faux positifs connus.

Cas limite, sans erreur : `Coalesce(BU.Bloc & "/" & BU.Etage, "BU")` (YB 1472-1473, G 170). La concaténation n'est jamais vide, donc le repli « BU » ne sert jamais : le fil affiche « / » si la BU est introuvable.
Correction : `If(IsBlank(LookUp(colEnvBU, Id = gEnvSel).Id), "BU", Bloc & "/" & Etage)`.

## 2. Vérificateur d'application
- Complexité (règle mesurée) recalculée sur le YAML :
  - FicheBU **228** = 72 contrôles de 1er niveau + 4 galeries × 6 + 22 enfants × 5 ;
  - FicheFlux **215**.
  - Tes chiffres sont justes et sous 300 : pas d'avertissement de performance attendu. Le P03 de la barrière (98 et 90 contrôles) est l'ancienne règle, à ignorer.
- Performances : pas de nouvelle collection (colEnvPtsMix existe déjà, remplie sur la coupe), pas de ForAll qui écrit, pas d'AllItems, pas de requête directe sur une liste hors en-tête. Attendu : 9, inchangé.
- Accessibilité : gabarit identique à la page 1 (étiquettes Disabled, TabIndex 0, focus 2, AccessibleLabel sur images, galeries et rectangles). Attendu : 0.
  - Seule exception : evb_lblAffClasse (YB 269) reste active pour son info-bulle (TabIndex 0, focus visible), comme evc_lblFxClasse : pas d'avertissement attendu.
  - Défaut fonctionnel : evb_btnAff est posé par-dessus, donc l'info-bulle n'apparaît jamais à la souris, et chaque ligne a 2 taquets de tabulation.
  - Correction : passer evb_lblAffClasse en `DisplayMode.Disabled` et ajouter la classe au libellé du bouton : `AccessibleLabel = "Fiche du flux " & ThisItem.TypeNom & ", classe " & Coalesce(ThisItem.Classe, "non classé")`.
- Mineur, hors vérificateur : evb_btnReessayer et evf_btnReessayer exécutent LIRE, puis PREP. Si la lecture échoue, LIRE repart une 2e fois (R22 compté en double, YB 1153, YF 1016). Correction : dans `etats()`, passer MIX seul au lieu de PREP.

## 3. Mise en page et textes tronqués
Libellés réels de Melina-Type (DONNEES.md) : DASRI = « Déchets d'activités de soins à risque infectieux (DASRI) » (56 car.).
1. **evb_lblAffType** (YB 250, G 103) : 330 px, taille 10, sans retour à la ligne. Le libellé DASRI fait environ 370 px : « (DASRI) » est coupé, sur 2 BU.
   Correction : `Wrap = true`, `Size = 9`, `VerticalAlign = Middle` (2 lignes dans 34 px).
2. **evb_lblV4 « Classe B2 »** (YB 867, G 151) : 154 × 36 px, environ 23 caractères par ligne.
   « oui (Déchets d'activités… (DASRI)) » prend 3 lignes et la 3e est coupée (A/N00, A/N05).
   Correction : `"oui : " & CountRows(Distinct(b2, TypeId)) & " type(s), voir les affectations"`. Ne pas utiliser Code : celui de DASRI vaut « B2 » (point 4.2).
3. **evb_lblCtrlNa** (YB 565, G 140) : avec le libellé DASRI, environ 150 caractères, soit 3 lignes pour 40 px, et evb_lblCtrlProp commence 8 px plus bas.
   Correction : texte court sans la liste (voir 4.1), ou Height 56 et décalage de Prop (Y 574) et Rgpd (Y 622).
4. **evf_lblType** (YF 506, G 232) : 414 px, taille 13, sans retour à la ligne. Le libellé DASRI fait environ 480 px : coupé.
   Correction : Size 11, Wrap true, Height 36. Les lignes K/V commencent alors à y + 54 au lieu de y + 48 (il reste 20 px avant l'alerte).
5. **evf_lblAlerte** (YF 793, G 237) : environ 135 caractères dans 404 px utiles, soit 3 lignes (environ 54 px) + PaddingTop 6, pour une hauteur de 50 : la dernière ligne est coupée.
   Correction : Height 64. Le bas passe à 532, les liens sont à 598.
6. **evf_lblV5** (YF 779, G 230) : « … le » pendant si la date de contrôle est vide.
   Correction : `& If(IsBlank(gEnv.CircCtrlLe), "", " le " & Text(...))`, comme sur la fiche BU.
7. **evf_galBus** (YF 208) : 106 px pour des lignes de 30 px, soit 3,5 lignes. PMC a 4 BU : la 4e ligne est coupée à mi-hauteur.
   Correction : rectBus Height 186 et galerie 120 (4 lignes), puis décaler Obl de 14 px (Y 350) et réduire sa hauteur à 200 : la place suffit (lblOblNote finit à 538).
8. **evb_lblAffClasse** (G 45) : 46 px en taille 8. La valeur de choix « Hors AGW 1994 » (colonnes_sources) ne tient pas.
   Correction : `If(ThisItem.Classe = "Hors AGW 1994", "hors", Coalesce(ThisItem.Classe, "n.c."))`, avec l'info-bulle déplacée au bouton.
9. Mineurs :
   - evb_lblTitre et evb_lblSous (YB 64, 86) n'ont pas de Visible. Si la BU est introuvable ou pendant la lecture, on lit « BU  · environnement » et « bloc , étage  du site ). ». Ajouter le Visible `vis`.
   - evb_lblPtNoms (YB 416) : 2 lignes en taille 12 semi-gras dans 40 px, c'est juste. Mettre 44.
- Vérifié sans chevauchement :
  - colonnes des en-têtes et des galeries alignées (88/424/512/692 sur la fiche BU, 88/268/458 sur la fiche flux) ;
  - sections BU : 152–414, 426–678, volet 152–678 ;
  - sections flux : 152–324, 336–550, 562–678 ;
  - pied à 690 ;
  - lblIntrouvable / lblBu (ou lblType) exclusifs ;
  - tuiles SVG : 4 × 197 = 778 px dans 788.

## 4. Fidélité
- Lecture seule : confirmée. Aucun Patch ni Collect vers une liste ; ClearCollect sur des collections locales seulement ; Launch sans paramètre.
- Classe B2 : tous les tests passent par Classe ou `'Classe réglementaire'.Value`, jamais par le code. Les obligations ne s'affichent que pour B2.
- Sources des obligations :
  - art. 1, 6° et art. 3/4 : décisions 3 et 7 ;
  - art. 11 et 14 : P2_A_sur_C, AVIS_CONSEILLER ;
  - annexe 24 h « application à confirmer » : contrôleur.
  - Rien d'inventé ; « Usage » et « Adéquation du local » sont bien « non renseigné ».
1. **MAJEUR, décision 6 : contrôle « Conforme » montré hors PMC** (YB 543, G 136-139).
   - evb_lblCtrlCirc s'affiche dès qu'un flux de la BU est rattaché au circuit PMC. Or les 16 affectations le sont toutes.
   - A/N01 (verre, piles), A/N04 (papier, DEEE), A/N05 (DASRI, organiques) et A/N06 lisent donc « Contrôle du circuit CIR-CHJ-PMC-001 (type PMC) : conforme le 04/12/2026 ».
   - De plus, evb_lblCtrlNa ne couvre que les types B2.
   - La fiche flux applique déjà la bonne règle (YF 779 : `CircuitType = TypeNom`).
   - Correction : Visible de lblCtrlCirc = `gEnv.NbCirc = 0 || !IsEmpty(Filter(FXB, CircuitCode = gEnv.CircCode && CircuitType = TypeNom))`.
   - lblCtrlNa, pour tout type : Visible `!IsEmpty(Filter(FXB, !IsBlank(CircuitType) && CircuitType <> TypeNom))`.
   - Texte : `"Contrôle non applicable à " & CountRows(Distinct(Filter(...), TypeId)) & " type(s) de cette BU : leur circuit est d'un autre type."`.
2. **MAJEUR : « B2 » affiché comme code dans le fil d'Ariane** (YF 1289-1293, G 248). Le Code du déchet de DASRI vaut « B2 » (DONNEES.md).
   - Le fil de la fiche DASRI affiche donc « Flux · B2 » sans dire que c'est un code. Cela contredit le contrôleur (« DASRI affiché DASRI, B2 réservé à la classe »).
   - Correction : `"Flux · " & Coalesce(LookUp(colEnvType, ID = gEnvType).Title, "")`. LargeurTexte borne déjà la largeur à 280 px.
   - evf_lblSous et evf_lblV0 disent « Code Melina « B2 » … distinct de la classe » : c'est acceptable.
   - DEEE n'a pas de code : `Coalesce('Code du déchet', "aucun")` évite « «  » ».
3. Mineur : evf_lblOblNote cite le mot « conforme » en le niant. Pour ne pas l'afficher du tout : « Rappel du texte : MIHA ne vérifie pas ces obligations ; à vérifier hors MIHA. »
4. Mineur, documentation : la docstring (G 6) dit « pas de date d'effet (colonnes absentes) ». Or DONNEES.md relève des dates d'effet sur 2 lignes de Melina-Flow. Écrire « date d'effet non affichée (2 lignes sur 16 renseignées) ».
5. Hypothèse non vérifiable ici : le choix ClasseReg vaut bien B2 pour DASRI et Cytotoxiques. DONNEES.md (13 h 30) ne relève pas encore cette colonne. Le test P2 en aperçu (A/N00, A/N03, A/N05 en B2) va dans ce sens.

## Verdict : prêt avec corrections mineures
Aucune erreur de formule ni aucun avertissement attendu. Deux écarts de fidélité sont à corriger avant de montrer l'écran.

Corrections, par ordre :
1. evb_lblCtrlCirc / evb_lblCtrlNa : contrôle « conforme » seulement si `CircuitType = TypeNom` ; « non applicable » pour tous les types mal rattachés, avec un texte court (4.1 et 3.3).
2. Fil d'Ariane de la fiche flux : le nom du type, pas le code (« Flux · B2 » pour DASRI) (4.2).
3. Textes coupés : evb_lblAffType (Wrap, taille 9), evb_lblV4 (compte au lieu de la liste), evf_lblType (taille 11, Wrap), evf_lblAlerte (Height 64), evf_galBus (4 lignes) (3.1 à 3.5, 3.7).
4. evb_lblAffClasse : Disabled, classe dans l'AccessibleLabel de evb_btnAff, « hors » pour « Hors AGW 1994 » (2 et 3.8).
5. Mineurs :
   - « le » pendant dans evf_lblV5 ;
   - Visible sur evb_lblTitre et evb_lblSous ;
   - repli « BU » du fil ;
   - Réessayer sans 2e LIRE ;
   - libellé de evf_lblOblNote ;
   - docstring sur la date d'effet ;
   - lblPtNoms 44 px.

## Suite donnée
- « conforme » limité aux flux du type du circuit ; sinon « Contrôle non applicable à … ».
- Fil d'Ariane de la fiche flux sur le Title du type ; repli BU corrigé.
- Retours à la ligne corrigés, puce de classe en lecture seule (« hors » pour Hors AGW 1994).
- Note des obligations : « MIHA ne juge pas le respect de ces obligations ».
- Vérifié en aperçu le 11/12/2026.
