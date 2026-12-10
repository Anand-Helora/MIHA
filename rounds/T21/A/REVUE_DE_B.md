# T21, tour 2 : revue du code de la table B par la table A

Relu : `rounds/T21/B/t21_b.py`, version du 10/12 à 01 h 02 (87 874 octets, 1 054 lignes ; les numéros de ligne s'y rapportent),
`B/PROPOSITION.md` (01 h 05), les PNG de B (tour 1 `t21b_*`, tour 2 `v2_*`, regardés : planning, atlas, file).
Profils appliqués :
- **`code-architect`** : s'insérer dans ce qui existe, une seule source pour chaque donnée et chaque mot, contrat explicite, pas de
  duplication qui divergera.
- **`a11y-architect`** : WCAG 2.2 AA dans Power Apps canevas (nom accessible, état annoncé, ordre et retour du focus, cibles, contraste).

Chaque constat donne : où (ligne), ce qui se passe, la gravité, la correction proposée. Je ne corrige pas le code de B (consigne).

## 0. Essai d'intégration (le dernier `t21_b.py` appliqué après A)

`python3 -B rounds/T21/A/essai_a.py`, étape 10, refait sur la version de 01 h 02 (la dernière au moment de la revue) :
- `B.formules(A.formules(v9))`, `B.ecran(n, A.ecran(n, y))` sur les 16 écrans existants, `A.nouveaux()` puis `B.nouveaux()` : **s'applique
  sans erreur** ; 20 écrans, YAML valides, noms de contrôles uniques, 6 080 formules de B passées à `fxcheck`, `to_fr` sur App.Formulas A + B,
  toutes les cibles de `Navigate` existent.
- Barre de vues : sur les trois écrans de B, les contrôles de `barre_vues` de A sont présents avec les mêmes propriétés (seuls `HoverFill` et
  `PressedFill` sont réécrits à l'émission, chez A comme chez B).
- Contrat : B emploie `ProjFinDepassee`, `ProjFmProvisoire`, `ProjRegleOk`, `ProjMontant`, `ProjOrdre`, `ProjOrdreRegle`, `ProjFraicheur`,
  `ProjSiteNom` ; « Groupe HELORA » absent ; aucun recalcul « FM commence par XX » ; aucune table d'hôpitaux propre à B.
- Simulation de A avec les formules de B ajoutées : totaux de référence inchangés ; la barre du pilotage mène aux trois écrans de B.
- `python3 -B rounds/T21/B/essai_b.py --avec-a` (l'essai de B avec la vraie couche A) : **Résultat : OK**.

Un seul accroc, réglé : pendant le tour, j'avais raccourci le motif du point C (`ProjRegleMotif`) en « estimation 550 000 €, budget à 0 € ».
L'essai de B, qui compare au texte exact, a échoué. J'ai remis « budget à 0 € avec une estimation de 550 000 € » (mêmes mots que
`ProjRegleTexte("C")`, arbitrage 3) et réglé ma colonne. Voir B9 : un essai ne devrait pas recopier un texte produit par l'autre table.

**Aucun échec dû à B.** Les constats ci-dessous ne cassent rien ; ils touchent l'arbitrage 3 (mêmes mots, même format), le contrat et
l'accessibilité.

## 1. Constats

### B1 — MEDIUM — Atlas : montants d'un projet en k€ / M€, alors que le pilotage et la file les écrivent en euros
- **Où** : `scr_atlas`, l. 879-884 (`val` : `ProjCourt(ThisItem.Budget)`, `ProjCourt(ThisItem.Estim)`, `"+" & ProjCourt(ThisItem.R)`).
- **Ce qui se passe** : 000138 s'affiche « 398 k€ » dans l'atlas (v2_9), « 398 000 € » dans la liste du pilotage et dans la file. C'est le
  cas 000074 « 573 k€ / 572 748 € » relevé par D7, inversé.
- **Pourquoi** : arbitrage 3 (« une seule fonction de montant pour tous les écrans ») et F13 (montant d'un projet : `ProjMontant`, en euros
  entiers ; agrégat : `ProjCourt` avec n/N). Au tour 2, A écrit tout montant de projet avec `ProjMontant` (liste, vue projet, mise à jour).
- **Correction** : `val` en `ProjMontant(…)` et `ProjEurSigne(ThisItem.R)` (signe et « − » de A) ; la colonne fait 124 px, « 1 167 650 € »
  y tient.

### B2 — MEDIUM — `INIT_GPROJ` redéfinit la forme de `gProj` à côté de celle de A
- **Où** : l. 92, `If(IsBlank(gProj), Set(gProj, {Site: "", Bassin: "", Phase: "", Regle: "", Vue: "…"}))`, appelé dans `OnVisible` avant
  `LIRE_SI` (l. 299).
- **Ce qui se passe** : deux définitions de la même variable globale, l'une dans `ProjetsCharger` (A, `GPROJ0`), l'autre ici. Aujourd'hui,
  elles ont les mêmes champs. Si le contrat ajoute un champ à `gProj` (A le possède), Studio refusera l'une des deux (types de
  l'enregistrement incompatibles), ou l'écran de B créera un `gProj` sans ce champ.
- **Correction** : appeler `ProjetsCharger(false)` d'abord (il crée `gProj` s'il n'existe pas : contrat §3.1), puis seulement
  `Set(gProj, Patch(gProj, {Vue: "…"}))`. Retirer le `Set(gProj, {…})` de B.

### B3 — MEDIUM (a11y) — Liste « Hôpital » : état ouvert / fermé non annoncé, focus perdu après un choix
- **Où** : `perimetre`, l. 217-219 (`btnPerim`), l. 224-226 (`btnPerimL`), l. 235-236 (voile).
- **Ce qui se passe** :
  - le nom accessible de `btnPerim` dit « Ouvrir la liste des choix » que la liste soit ouverte ou non (WCAG 4.1.2, état) ;
  - après un choix, la galerie disparaît avec le contrôle qui a le focus : le lecteur d'écran repart en haut de l'écran (WCAG 2.4.3) ;
  - le voile de fermeture est une étiquette `TabIndex -1` : au clavier, la seule façon de fermer sans choisir est de revenir sur
    `btnPerim`.
- **Correction** : `AccessibleLabel` de `btnPerim` : `… & If(locFilPerim, ", liste ouverte : choisir, ou appuyer ici pour la fermer",
  ", liste fermée")` (de même `locPlaPerim`) ; dans `btnPerimL.OnSelect`, ajouter `SetFocus(fil_btnPerim)` (resp. `pla_btnPerim`)
  après `UpdateContext` ; donner `TabIndex: =0` à `galPerim` (la galerie ne le reçoit pas de `gal()`, l. 123-127).

### B4 — LOW — Mots qui diffèrent de ceux de A pour la même chose (arbitrage 3, D7)
- **Où et quoi** :
  - l. 624 et l. 1020 : « jamais suivi » ; A écrit « aucun suivi budgétaire » (vue projet, `ProjRegleMotif("D", p)`, mise à jour) ;
  - l. 792 : « 119 projets en cours sur 9 sites » ; A écrit « 9 hôpitaux et entités » (D5, classeur v2) ;
  - l. 850 : « · bassin Est · » ; A écrit « Bassin Est » partout ;
  - l. 841 : lien « HEL · hors bassin, hors carte : 1 » (deux « hors ») ; proposé : « HEL · hors bassin : 1 projet, hors carte ».
- **Correction** : reprendre les mots de A (ou `ProjRegleMotif("D", p)` pour la colonne de suivi, qui donne « aucun suivi budgétaire » ou
  « suivi budgétaire au jj/mm/aaaa »).

### B5 — LOW — `LIRE` enveloppe `ProjetsCharger` d'un second `gCharge`
- **Où** : l. 93-94.
- **Ce qui se passe** : `ProjetsCharger` pose `gCharge` et le remet à "" à la fin, dans tous les cas. Le second `Set(gCharge, "")` de B est
  sans effet ; le premier écrase le texte de A pendant une fraction de seconde. Aucun défaut visible, mais deux sources pour le même voile.
- **Correction** : `LIRE = 'ProjetsCharger(true)'`, `LIRE_SI = 'ProjetsCharger(false)'` (A ne relit que si `gProjEtat <> "pret"`).

### B6 — LOW — Liste « Hôpital » : retrait recalculé au lieu de `ProjTableau.Retrait`
- **Où** : l. 212, `Niv: If(l.Type = "site" && !IsBlank(ProjBassin(l.Code)), 1, 0)`.
- **Ce qui se passe** : le résultat est juste (D16 et F15 sont corrigés : Est puis ses quatre hôpitaux, Ouest puis les siens, HEL sans
  retrait). Mais A publie maintenant la colonne `Retrait` dans `ProjTableau` pour que l'ordre et le retrait aient une seule source.
- **Correction** : `Niv: If(l.Retrait, 1, 0)`.

### B7 — LOW — Couleur de survol des bulles écrite en dur
- **Où** : l. 784, `HoverFill='=RGBA(227, 154, 75, 0.16)'`.
- **Ce qui se passe** : seule couleur hors palette de l'écran ; elle ne suit pas le thème clair / sombre.
- **Correction** : `=ColorFade(gPal.Chaud, 0.84)`, ou le survol commun `miha.SURVOL`, comme les autres boutons.

### B8 — LOW (a11y) — Ordre de tabulation des bulles différent de l'ordre de lecture
- **Où** : `_bulles`, l. 771 (`ordre = ['CHW', 'KEN', 'CON', 'CHJ', …]`, choisi pour que les petites bulles passent au-dessus).
- **Ce qui se passe** : au clavier, les hôpitaux défilent dans l'ordre CHW, KEN, CON, CHJ… ; la liste de droite, le tableau du pilotage et la
  liste « Hôpital » suivent `ProjSites` (Jolimont d'abord). WCAG 2.4.3 demande un ordre qui garde le sens.
- **Correction** : l'ordre de dessin ne peut pas changer (chevauchement) ; donner aux bulles un `AccessibleLabel` qui commence par le
  bassin (« Bassin Ouest, Warquignies, 20 projets en cours… ») pour que l'ordre se comprenne ; ou bien placer les bulles des petites
  entités en dernier dans `ordre`, si le chevauchement le permet (CON et LNI ne se recouvrent plus depuis le décalage D20).

### B9 — LOW (essai) — `essai_b.py` compare au texte exact produit par A
- **Où** : `essai_b.py`, contrôle du motif du point C (sortie « ÉCARTS : - C : … » lors de mon premier essai d'intégration).
- **Ce qui se passe** : un changement de mot chez A casse l'essai de B, sans défaut chez l'un ou l'autre.
- **Correction** : comparer à `ProjRegleMotif("C", p)` évalué par l'interprète, ou seulement vérifier que la note commence par le motif
  attendu de la règle (budget à 0 €, facturé > engagé).

## 2. Ce que B doit encore changer pour employer la couche et la barre de A

Déjà fait par B (vérifié par l'essai d'intégration) : `barre_vues` et `lue_relire` de A importées ; `ProjSites`, `ProjSiteNom`,
`ProjTableau` ; `ProjFinDepassee`, `ProjFmProvisoire`, `ProjRegleOk`, `ProjRegleTitre`, `ProjRegleTexte`, `ProjRegleMotif`, `ProjAmpleur`,
`ProjOrdre`, `ProjOrdreRegle`, `ProjFraicheur`, `ProjFraicheurAide`, `ProjMontant`, `ProjCourt`, `ProjEurSigne`, `ProjDate`, `ProjCransSvg`,
`ProjCransTexte` ; « HEL · hors bassin » ; « non calculé » / « n.c. » au lieu de 0 ; ouverture de la vue projet sur « Dates et suivi » ;
`locFilOnglet` accepté à l'entrée (A l'emploie : « Voir la file » mène à « Budget à encoder »).

Reste à faire (dans l'ordre) :
1. B1 : `ProjMontant` pour tout montant d'un projet dans l'atlas.
2. B2 : laisser `ProjetsCharger` créer `gProj`.
3. B3 : état annoncé et retour du focus de la liste « Hôpital ».
4. B4 : mêmes mots (« aucun suivi budgétaire », « hôpitaux et entités », « Bassin Est »).
5. B5, B6, B7 : une seule source (`gCharge`, `Retrait`, palette).
6. Pour l'onglet « Écarts » (D8), A propose `locFilOnglet: "ecart"` depuis le pilotage : B l'accepte déjà (`FilOnglets`), A ne l'a pas
   encore posé (la ligne « écart net » du panneau n'est pas un lien dans ce tour ; seul « Voir la file » mène à « Budget à encoder »).

## 3. Ce qui est bon (à garder)

- Le haut d'écran commun (D10) : barre de A, « Liste lue le … · Relire » de A au même endroit, Paramètres à la même place ; pas d'export
  hors du pilotage (arbitrage 11).
- `nc()` et `ONG_NC` : un point d'attention non calculable donne « n.c. » partout, jamais 0, et aucune liste à sa place (arbitrage 6, F6).
- La file « Budget à encoder » met en tête les 11 estimations sans budget, de la plus forte à la plus faible (F3) ; la définition est
  calculée, avec ses comptes.
- D18 : une seule mention « aucun des quatre montants renseigné » au lieu de quatre « non renseigné ».
- D19 : la note de l'écart se place sous les colonnes comparées.
- `_rail_b` vérifie par `assert` le nombre de remplacements (2) au lieu de remplacer en silence.

## 4. Synthèse

| Gravité | Nombre | Constats |
|---|---|---|
| CRITICAL | 0 | |
| HIGH | 0 | |
| MEDIUM | 3 | B1 (format d'un montant de projet), B2 (forme de `gProj` dupliquée), B3 (liste « Hôpital » au clavier) |
| LOW | 6 | B4 à B9 |

Verdict : **APPROUVÉ avec réserves**. Le code de B s'applique après A sans erreur, emploie la couche et la barre de A, et l'essai de B passe
avec la vraie couche A. B1 et B4 sont à faire avant de montrer les écrans à Anand (« mêmes nombres, mêmes mots »).

## 5. Tour 3 : essai d'intégration final

10/12/2026, 02 h 07 : `essai_a.py` avec le dernier `t21_b.py` de B (10/12, 01 h 42) : B s'applique après A (20 écrans), 6 110 formules de
B contrôlées, noms uniques, navigation, barre de vues, contrat (36 noms) ; même sous-titre sur `Scr_Projets` et les trois écrans de B
(« suivi budgétaire au 08/12/2026 · 70/119 suivis ») ; `essai_b.py --avec-a` : « Résultat : OK ». Aucun échec dû à B. B1 à B9 sont
repris par B (`B/CONFRONTATION.md` §1) ; l'essai de A le vérifie sur le code de B : B1 et décision 1 (aucun `ProjCourt` dans les écrans
de B, `ProjEcartTexte` employé), B2 (aucun `Set(gProj, {…})`), décision 8 (« Tous les hôpitaux » absent), B4 (« Groupe HELORA » absent).
