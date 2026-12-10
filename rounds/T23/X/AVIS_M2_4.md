# T23, tour 4 : avis de l'expert métier M2 (patrimoine, planification des espaces, qualité des données)

**Lu** : `A/PROPOSITION_v3.md`, `A/CONTRAT.md`, extraits de `A/t23_a.py` (défauts, `LocSitesSans`, `LocTuile`, `LocMethode`) ;
`B/PROPOSITION_v3.md` et les maquettes `v3_B1`, `B3`, `B4`, `B6`, `B6b`, `B7`, `B8`, `B9`, `B10`, `B11`, `B12`, `B13`, `B14b`,
`B15` ; `C/PROPOSITION_v3.md`, `C/DEMANDES.md`, `C/essai_resultat.txt`. Chaque chiffre des maquettes cité ci-dessous a été
recalculé sur `rounds/T23/data/bu_par_bloc.txt`. Les autres viennent des fichiers cités.

## 1. Suivi de mes 18 remarques du tour 3
| N° | Sujet | Réponse | Vérifié sur maquette ou calcul | Reste (point du §2) |
|---|---|---|---|---|
| 1 | Vide n'est pas 0 | fait | `v3_B1`, `B4` : « surface non renseignée · 0 / 719 », « 0 / 1 420 » ; « vide » ; BUI « sans objet » (`B8`) ; Total « — » (`B14b`) | états anormaux (P1), troncature (P2) |
| 2 | Phrases figées | fait | `B9` calculé (CON 1 420, 382 ; A 234, P 66, T 82) ; plus aucune phrase de T19 | constats datés (P11) |
| 3 | Liste « À corriger » | fait | `B6` juste : CON/T 768 et 13 886 champs, CHJ/N 197 et 3 649, en-tête 3 171 · 167 116 · 10 385 ; `B6b` juste (CHJ/N, B, A, CH…) | nature de la correction (P4) |
| 4 | CHW et CON | en partie | n/N partout ; `B9` sépare inventaire entier (CHW) et métré (CON) ; barre de couverture refusée | refus accepté : n/N est écrit |
| 5 | n/N et % par bloc | fait | `B3`, `B4`, `B7` : 738 / 823, 19,1 % pour CHJ/A ; 336 / 337 pour KEN/D | nombre d'étages (P8) |
| 6 | NA et TOUS | fait | pieds de `B3`, `B4`, `B7` ; 46 blocs avec locaux au Total | — |
| 7 | Blocs sans local | fait | `B7` : F, G, H, L, P, Q, R, U ; `B3` : EG, P, S, V, ZL | non calculé lu comme « sans local » (P1) |
| 8 | 2 locaux sans BU | en partie | constat daté dans « Données à vérifier » | accord d'Anand ; P11 |
| 9 | Méthode = règle du flux | fait | `B10` : règle mot pour mot ; « un local sans lit ni fauteuil ne peut pas atteindre 100 % » ; rubrique Surfaces (arrondi) dans `LocMethode` | — |
| 10 | Détail par champ | calcul fait, écran plus tard | `LocChamps` existe (A) ; absent des maquettes | P6 |
| 11 | Valeurs posées en masse | fait sur les risques | « à confirmer » sur les risques de CON (`B4`, `B9`) | remplissage non marqué (P5) |
| 12 | Index rapproché des BU | calcul fait | `B11` montre seulement « pas encore lu » ; jamais vu sur l'index réel | P7 |
| 13 | Dictionnaire des libellés | plus tard | — | accepté pour ce tour |
| 14 | 24 sites sur 103 | fait | phrase sous le tableau des sites (`B1`) | Pôle Seniors (P10) |
| 15 | Fraîcheur et changements | en partie | sous-titre « Totaux calculés le 10/12/2026 à 00:00 », « Liste lue à 04:30 », alerte (`B13`), journal (`B12`) | P3, P9 |
| 16 | Arrondis | fait | sites arrondis : 54 661 + 16 876 + 14 976 + 20 515 + 5 512 = 112 540, Total 112 539, et la Méthode le dit | — |
| 17 | Ordre des étages | calcul fait | aucune vue d'étage rendue (sommes par bloc seulement) | P8 |
| 18 | Atouts à garder | gardés | n/N, fraction, « sans objet », couverture, parcours jusqu'à l'étage | — |

Bilan : la v3 tient pour l'état normal (calcul de la nuit présent), chiffres justes partout où je les ai recalculés. Reste :
les états anormaux, ce qui n'a jamais été vu sur des données réelles (services, étages), la façon de lire les listes.

## 2. Ce qui reste faux, trompeur ou inutilisable
**P1. Calcul absent ou partiel : le vide redevient 0 ou « sans local » (A, bloquant).**
Constat : l'essai de C échoue encore. `LocStatut()` dit « Totaux lus : 402 étages, 0 local existant. Totaux jamais
calculés. » (D-A2, ouvert). Le code de `LocSitesSans`, `LocBlocsSans` et des défauts `sites-sans` et `blocs-sans` filtre
`N = 0` sans regarder `NonCalc`. Un étage jamais calculé vaut N = 0, donc sans aucun calcul « Données à vérifier » annonce
probablement 24 sites « sans aucun local existant » (`v3_B14b` affiche « Données à vérifier 7 » alors que rien n'est calculé),
et avec des dates mêlées un bloc entier non calculé devient « bloc sans local encodé : à inventorier ».
Recommandation à A : « sans local » = `N = 0 && NonCalc = 0` ; sinon « non calculé », dans une famille « calcul » ;
`LocStatut` sans aucun nombre de locaux si `LocCalcEtat() = "jamais"`. À C : un scénario d'essai « un bloc entier sans
date » et « rien de calculé » qui vérifie que la liste des défauts ne contient ni « sites sans local » ni « blocs sans
local ».

**P2. L'état le plus important est coupé : « surface non renseig… » (B, gênant).**
Constat : onglet Sites du panneau (`v3_B1`, lignes CON et CHW) et blocs de Constantinople (`v3_B4`, A, P, T). Le
« 0 débordement » de B compte les points de suspension comme un succès.
Recommandation à B : retour à la ligne, ou « non renseignée » seul, puisque l'en-tête de colonne dit déjà « Surface
connue ». Texte complet dans `AccessibleLabel`. Ajouter au contrôle de B : aucune troncature sur le texte de `LocSurface`.

**P3. Fraîcheur jugée au jour du calendrier (A et C, bloquant tant que l'étape 3 de C n'est pas faite).**
Constat : `LocCalcEtat` rend « manque » si `Date(CalcMax) < Today()`. D'où une fausse alerte de 00:00 à la fin du flux
(D-A1, ouvert). Et si Studio lit 2026-12-09T23:00:15Z comme le 09/12 à 23:00 (cas signalé par A et C), l'alerte « le calcul
de cette nuit manque » s'affiche toute la journée, tous les jours : le référent apprend alors à l'ignorer.
Recommandation à A : juger sur une durée, pas sur un jour : « manque » si `DateDiff(CalcMax, Now(), TimeUnit.Minutes)`
dépasse 24 h plus la marge du flux (`LocFluxMinutes`, à régler par la mesure M5). Cette règle résiste au passage de minuit
et à un décalage d'une heure. À C : faire l'étape 3 (lecture de « Totaux calculés le » dans Studio) avant tout collage, et
ajouter à l'essai un scénario « date lue en UTC ».

**P4. « À corriger » est juste, mais ne dit pas quel chantier ouvrir (A et B, gênant).**
Constat (`v3_B6`) : toutes les lignes se lisent pareil, alors que les chantiers diffèrent : CHW/C et CHW/B, inventaire
entier (aucun des 19 champs) ; CON/T, P et A, métré et réponses à confirmer ; CHJ/N, métré dans un site déjà mesuré. La colonne « Amiante sans réponse » égale la colonne Locaux sur 9 des 10 lignes (seul CHJ/A diffère : 821 sur 823) : elle
n'apprend rien au référent. Rien ne dit non plus que 38 blocs ont des locaux sans surface et que 10 seulement sont visibles.

Recommandation à A : un champ `Nature` par ligne, tiré des règles existantes (« inventaire entier » si CR = 0, « métré » si
NSurf < N, « à confirmer » si Unif > 0). À B : ce mot sous le nom du bloc, et un pied « 38 blocs avec des locaux sans
surface ; faire défiler ». Garder la colonne amiante seulement si M1 la demande à ce niveau.

**P5. Le remplissage de Constantinople reste présenté comme un fait (A et B, gênant).**
Constat (`v3_B4`) : CON/A affiche 30,3 %, le meilleur bloc du groupe, sans un seul m² et sans réserve. Ses champs
renseignés comptent les réponses produits dangereux et RX du motif uniforme, soit 2 × 382 = 764 à CON (A 468, P 132,
T 164).
Recommandation à A : `LocRemplCouv` ajoute « dont n réponses à confirmer » (n = 2 × Unif) quand Unif > 0. À B : mettre ce
texte sous le pourcentage, au site et au bloc. Rien n'est retiré du calcul.

**P6. Le détail par champ est calculé mais invisible (B, gênant).**
Constat : `LocChamps` donne, pour CON, surface 0 %, produits dangereux et RX 26,9 %, autres champs 11,1 % ; aucune
maquette ne le montre.
Recommandation à B : dès maintenant dans l'info-bulle et le nom accessible de la tuile « Remplissage des fiches » ; au
tour 4, cinq lignes sous l'en-tête de « À corriger » d'un site (la ligne de `v3_B6b` en laisse la place).

**P7. Surfaces par service : jamais vues sur l'index réel (C et B, bloquant pour l'onglet Services seulement).**
Constat : `v3_B11` montre l'état « pas encore lu ». Le rapprochement de A n'a tourné que sur des lignes simulées. L'index
date du 09/12 et compte les lignes « Existe = Non », sans Constantinople (constat `index` de A).
Recommandation à C : dans l'aperçu de Studio, lire l'index pour CHJ et CON, relever m² de l'index, m² des BU et l'écart,
capturer. À B : écart non nul en tête, en couleur d'alerte, et aucune ligne de total des services ; pour CON (état
« absent »), « services de Constantinople non indexés (index du 09/12) ». Tant que ce n'est pas vérifié, l'onglet reste
marqué « à vérifier ». Le reste de l'écran peut partir.

**P8. Nombre d'étages trompeur, vue d'étage jamais vue (A, B, C, gênant).**
Constat : Kennedy « 5 blocs · 60 étages » (`v3_B7`), alors que ses 5 blocs habités ont 35 étages (A 7, AB 1, B 9, C 8,
D 10) ; les 8 blocs sans local en ont 24, plus la ligne NA. Même biais à Jolimont (« 18 blocs · 119 étages » : 109 dans
les blocs habités) et aux Buissonnets (« 3 blocs et 12 étages », `v3_B8` : 11, plus la ligne NA).
Recommandation à A : `NbEtages` hors pseudo-blocs (D7 de B) et `NbEtagesAvec` (étages des blocs habités). À B : « 5 blocs ·
35 étages » et, en pied, « 8 blocs sans local (24 étages) ». À C : dans Studio, ouvrir les étages de CHJ/N (ordre N01b,
N02b ; étage sans local « aucun local existant ») : aucune maquette ne les montre.

**P9. Changements : le matin, on ne voit plus rien de la veille (A et B, gênant).**
Constat : le journal n'est lu qu'à partir du calcul (`Créé > CalcMax`, `v3_B12`). À 8 h, les corrections de la veille sont
dans les totaux, mais plus aucune liste ne les montre : le suivi d'une campagne de corrections par site et bloc est
perdu. Anand demandait les changements récents « essentiellement par site/bloc », sans délai réglable. Les 24 demandes
Heloise visibles en v2 ont disparu (« pas encore dans le tableau »).
Recommandation à A : lire tout le journal tant qu'il reste petit (0 ligne au 09/12), avec le contrôle de la limite de 2 000
lignes dit à l'écran ; marquer « pas encore compté » ce qui suit le calcul ; regrouper par site et bloc. Heloise : une
lecture au premier clic (24 demandes), le nombre par site et « n demandes sans site ».

**P10. Point d'entrée et rail : trois vérifications avant collage (C et A, gênant).**
La tuile de `v3_B15` est juste (« 10 419 locaux existants · totaux du 10/12/2026 à 00:00 »). Restent trois points :
- `LocTuile` lit le `colBU` de la garde, lu sans `ShowColumns`. Si les colonnes `MIHA_*` n'y arrivent pas (risque non
  vérifié, C §4.5), la tuile dit « totaux pas encore calculés », ce qui est faux. À C : vérifier au Moniteur (M2). À A :
  dans ce cas, ne rien afficher plutôt qu'une phrase fausse.
- Rail : les 16 écrans sont à coller ensemble. Un écran oublié cache Éléments, et son « Tableau de bord » dit « en
  préparation » (B). À C : coller en un seul lot et contrôler chaque rail dans l'aperçu.
- `Scr_Pole` affiche « Pôle Seniors · 11 sites · 7 avec blocs encodés ». Or les BU n'ont que 6 sites du pôle 2 (BUI, CHA,
  ECA, NDF, RAM, VIS), et la Liste des sites porte CHA deux fois dans ce pôle (`DONNEES_REELLES.md`) : c'est la cause
  probable, à vérifier. À A : un défaut « doublon dans la Liste des sites » (même code, même pôle, actif), dans la
  famille référentiel. Le `SiteId` de CHA est ambigu.

**P11. Constats datés figés (A, confort).**
Constat : `sansbu` nomme « TEST » et « Compacteur 1 » dans le texte des formules. Une fois ces locaux corrigés, le tableau
continuera de les annoncer. Recommandation à A : chaque constat affiche « constat du jj/mm, non recalculé » ; on le
retire à la version qui suit la réponse d'Anand.

**P12. Finitions (B, confort).** En-tête : « Thème clair » sur deux lignes, fil d'Ariane « Tableau de bo… » (toutes les
maquettes). `v3_B9` : sur la ligne de CON, le texte touche « L'écran affiche ». Relecture en échec (D-A7) : je préfère
garder les chiffres, estompés, avec « lus à hh:mm ; relecture impossible ».

## 3. Mes priorités pour la v4

1. P1 et P3 : aucun 0, aucun « sans local » ni aucune alerte de fraîcheur fausse dans les états anormaux. L'essai de C
   doit finir OK.
2. P7 : services vus sur l'index réel avant d'ouvrir l'onglet.
3. P4 et P5 : « À corriger » qui dit le chantier ; remplissage de CON marqué « à confirmer ».
4. P9 : changements par site et bloc au-delà de la nuit, et Heloise.
5. P8 et P10 : étages comptés juste, entrée et rail vérifiés dans Studio, doublon CHA signalé.

## Résumé (10 lignes)

1. La v3 tient pour l'état normal : chiffres justes partout où je les ai recalculés (sites, blocs, « À corriger »).
2. Table de vérité appliquée : « surface non renseignée · 0 / n », « vide », « sans objet », « — » ; méthode = flux.
3. Bloquant : sans calcul, « 0 local existant » (D-A2) et des sites ou blocs « sans local » qui sont seulement non calculés.
4. Bloquant tant que non vérifié : fraîcheur au jour du calendrier, fausse alerte à minuit ou toute la journée si UTC.
5. Gênant : « surface non renseig… » tronqué dans le panneau (CON, CHW).
6. « À corriger » ne dit pas le chantier (inventaire, métré, à confirmer) ; 38 blocs, 10 visibles.
7. CON/A à 30,3 % sans réserve : 764 réponses du motif uniforme comptées dans le remplissage de CON.
8. Services : rapprochement jamais vu sur l'index réel ; l'onglet reste « à vérifier » jusque-là.
9. Étages : « 5 blocs · 60 étages » à Kennedy pour 35 étages habités ; vue d'étage jamais rendue.
10. Changements limités à la nuit, Heloise absente ; tuile, rail et doublon CHA à vérifier avant collage.
