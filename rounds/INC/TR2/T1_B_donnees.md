# INC TR2 · Tour 1 · Table B : données, fiabilité et faisabilité Power Apps (12/12/2026)

## 1. Profils ECC appliqués et sièges
Profils lus comme grilles, transposés à Power Fx et SharePoint (sans leurs seuils web) : `silent-failure-hunter` (replis trompeurs, erreurs avalées), `code-architect` (motifs déjà en place, flux de données, ordre de construction), `performance-optimizer` (chemin critique, requêtes, cache, lectures parallèles), `database-reviewer` (types, clés, intégrité, index).
Lu : CONSIGNE TR2, 5 captures, gen_inc.py, DECISIONS_TR1, CONTROLE, P1_B, P2_*, DONNEES, DONNEES_MAQUETTE, AVIS_SIPP, DECISIONS (G, J, K, L, M), REPRISE, T23/CONSIGNE, T7/socle, T21/CONSIGNE, T25 ; chiffres recalculés en Python sur chj_etages.json et chn_plans.json.
Tour de table (ouverture de chaque siège) :
- **S1 Chasseur d'échecs silencieux** : la maquette n'a aucun état « non lu » ; toute panne s'y lirait comme un fait de terrain, et plusieurs chiffres sont des constantes présentées comme lues.
- **S2 Architecte Power Apps** : tout chiffre d'extincteur et de RF se calcule sans écrire avec trois collections (colBU, colExt, colLocaux) ; les plans non ; l'étage à deux onglets ne tient pas en 80 contrôles.
- **S3 Performance** : le module n'ajoute que deux attentes (entrée du module : Extincteurs, 296 fiches, non mesuré ; étage : HEL-ISE, 1,1 s mesuré) ; tout le reste se calcule en mémoire ; mesurer dans le lecteur publié avant d'optimiser (REPRISE §6).
- **S4 Modèle de données** : clés faibles (numéro de local en nombre contre texte, Titre « 00 » contre BU « N00 »), dates en texte, valeurs par défaut prises pour des données, fiches sans ligne d'étage, données d'essai dans les listes de production.

## 2. Ce qui tient dans la proposition 1
1. Chiffres justes (recalculés) : 296 = 124 Ok + 121 Nok expirés + 29 Nok autre motif + 22 disparus ; 117 étages (119 − NA, TOUS) ; cases 10 / 41 / 12 / 54 ; 63 étages relevés (2 834 locaux) ; 12 blocs non relevés (48 étages, 1 532 locaux) ; RF 67 − 2 = 65 sur A/N00 et D/N01 ; A/S-3 : 19 = 2 disparus + 13 Nok expirés + 4 Ok, aucun Nok autre motif.
2. Sources sous les seuils : Extincteurs 296 (limite de l'appli 2 000, T21/CONSIGNE l.142) ; BU 402 déjà en mémoire ; HEL-ISE seulement par étage sur Title indexé (201 lignes en 1,1 s, T7/socle l.73 ; T25/CODE l.26) ; Interne (249 327) jamais interrogée.
3. Jointure extincteur → étage par la recherche BU, jamais par le Titre (« CHJ/A/00/… », « A/08 » pour N08) : capture Étage, note du bas.
4. Lecture seule contrôlable : aucun formulaire ; filtres, Imprimer, liens SharePoint ; contrôle par expression régulière du 1er argument de Patch, Collect, Remove (P1_B l.69-71). Photos lues à l'ouverture de la fiche seulement, donc hors colExt (leçon 10, T23/CONSIGNE l.69-70).
5. Mots tenus : « non relevé » n'est pas « aucun extincteur », Ok et Nok ne sont pas des verdicts, aucune échéance, motif du Nok affiché (AVIS_SIPP §4).

## 3. Constats
Calculabilité de chaque chiffre (S2, S3) :
| Chiffre (écran) | Source et calcul en lecture seule | Verdict |
|---|---|---|
| 296, 22, 150 (121 + 29), 124 (Main, Coupe) | colExt = Extincteurs entière, une lecture par session | calculable ; garde 2 000 absente |
| 117 cases « à traiter / relevés », 10/41/12/54, panneau A/S-3 | colBU filtrée CHJ sans NA ni TOUS ; GroupBy sur colExt (collection, permis) ; jointure BU.Id ; calcul une fois (leçon 7) | calculable, aucune lecture de plus |
| 65 RF « sur 2 étages » (Main, Coupe) | Σ MIHA_RF (67) − part des fiches de test | calculable si la part est lue en direct ; figée aujourd'hui (gen l.30) |
| 4 424 locaux existants (Main) | Σ MIHA_NbLocaux (4 426) − 2 | calculable, mais contraire à L.9 |
| 65 / 34 / 3 et les 65 lignes (Étage, Locaux) | HEL-ISE `StartsWith(Title; "CHJ/A/N00/")`, délégable | calculable ; lecture directe, pas compte de nuit |
| « relevé de juin 2026 », « 294 sur 296 non modifiées » | Created, Modified de colExt | calculable ; écrit en dur (gen l.98), règle « depuis » non écrite |
| PD, RX « aucun Oui réel dans le groupe » | Σ MIHA_DangereuxOui, MIHA_RXOui − fiche 001 | calculable ; ne voit pas les fiches sans ligne BU |
| « une seule réponse Non (CHJ/PKG/S-2/011) » | HEL-ISE entière, colonne de choix non indexée | **non calculable** (57 626 fiches) |
| 68, 37, 4, 6 PDF ; « aucun plan » ; « 39 journaux » | Interne, 249 327 éléments | **non calculable en V1** : constantes du 12/12 |
| Hydrants « 2 fiches d'essai » | HEL-Hydrants (2 lignes) + liste des ID d'essai | calculable si la liste est lue |

- [critique] Main, Coupe, Étage · (S1) Aucun état « source non lue » : si Extincteurs ne répond pas (réseau, ou droit de lecture absent : non vérifié), colExt est vide et l'écran affiche « non relevé », 117 cases « aucune fiche », « Disparus · aucun » ; si HEL-ISE échoue à l'étage, « local introuvable » ; si un LookUp de test échoue, « fiches de test exclues » reste écrit au-dessus de 67 · gen_inc.py : aucune occurrence de « erreur », « réessayer », « chargement », « partie » ; légende Coupe « aucune fiche (54) » · `IfError` sur chaque lecture ; état par source {lu à hh h mm, erreur, lu en partie} ; 4e signe de case « non lu » (ni chiffre ni hachures) ; bande « Extincteurs non lus : la coupe ne montre rien » + Réessayer ; reprendre `gE1…` et le délai de la garde (T25/PA l.274-277).
- [majeure] Main, Étage, Locaux, Plans · (S1) Constantes des plans présentées comme lues : « 68 PDF le 12/12/2026 » et « 37 PDF » sur les tuiles, « aucun plan dans la Documentation » sans date, « dossiers lus le 12/12/2026 », « lu le 12/12/2026 » à l'étage ; en V1 MIHA ne lit pas ces dossiers et « lu » est réservé à MIHA (TR1 déc. 7) · gen l.104, 107-108, 274, 386, 398 ; captures Main (tuiles), Plans (bande, panneau) · « relevé hors MIHA le 12/12/2026, non relu » ; nombres retirés des tuiles.
- [majeure] Locaux · (S1, S4) Bande « comptés le 12/12/2026 à 00 h » au-dessus de compteurs et d'une liste lus en direct : un degré changé à 10 h change la liste, la date reste minuit · gen l.100-101 et l.349 ; capture Locaux, bande · à l'étage « lu le … à … » ; « comptés … à 00 h » seulement sur la coupe ; pastille de l'onglet tirée de la même lecture que la liste.
- [majeure] Main · (S4) « 4 424 locaux existants * » contredit L.9 (une seule règle : Existe = Oui) : le module Locaux affiche 4 426 pour le même site · gen l.106 (LOC − 2) ; DECISIONS l.117-118 · « 4 426 locaux existants, dont 2 fiches de test » ; exclusion gardée pour RF, PD, RX (un « Oui » d'essai serait un faux risque).
- [majeure] Toutes · (S1, S2) Règle des fiches de test tenable à court terme seulement : soustraction figée (`RF_REEL = RF_BRUT - 2`) ; le jour du passage en Existe = Non (J.3), le total de nuit les retire déjà et MIHA les retire une 2e fois ; une nouvelle fiche d'essai est comptée sans signe ; EXTIN03 de A/N08 est une exception champ par champ · gen l.30 ; DECISIONS l.76-77 ; TR1 déc. 4 · `IncEssais` = liste de Title ; part retirée lue par 3 LookUp(Title) en `Concurrent` (Existe, BU, RF, PD, RX), jamais une valeur écrite ; demander J.3 avant la mise en service.
- [majeure] Locaux · (S1, S4) « Dans le groupe … une seule réponse Non (CHJ/PKG/S-2/011) » n'est pas calculable, et « aucun Oui réel dans le groupe » ne voit pas les fiches sans ligne d'étage (10 421 « Oui » contre 10 419 dans les totaux au 10/12) · gen l.334 ; DONNEES_MAQUETTE l.12-15 ; T23/CONSIGNE l.15-16 · « dans les étages de Helora - Business Units » ; cas PKG/S-2 vers « Données à vérifier », hors écran d'étage.
- [majeure] Main, Coupe · (S1, S3) Plafond de 2 000 lignes muet : colExt lit toute la liste ; à la 2 001e fiche (autre CHU relevé), coupe et totaux faux sans alerte ; 4 chargements seulement comparent à `ProjLimiteLignes` · T25/PA l.198-204 · comparer CountRows(colExt) à `ProjLimiteLignes` → « liste lue en partie » ; au-delà, lecture par site `StartsWith(Title; "CHJ/")` ou totaux de nuit (P5).
- [majeure] Étage, Locaux · (S2) Deux onglets sur un écran dépassent 80 contrôles : Étage estimé à 60 sans l'onglet Locaux (P1_B l.65-66), qui ajoute environ 25 (galerie à 7 contrôles par ligne, panneau, groupe des tests ; estimation, non comptée dans Studio) ; Scr_Coupe actuel : 133 (T25/CODE l.35) · deux écrans partageant colExt et colLocaux, ou un seul panneau de droite ; coupe neuve = une galerie de cellules (gabarit ≤ 6 contrôles), pas une copie de Scr_Coupe.
- [mineure] Étage, Locaux · (S4) Jointure extincteur → local par `Value(field_5) = Local` (texte « 004 » contre nombre) : un numéro « 13a » donne vide et l'écran dira « local introuvable » alors que le local existe · P1_B l.6-7 ; DONNEES l.11 · « local non rapproché (n° tel qu'encodé) » ; colonne « Code local » proposée (P2).
- [mineure] Toutes · (S1) Bande « juin 2026 » et « 294 non modifiées depuis » en dur : fausses au prochain relevé · gen l.98-99 · mois tirés de Created (min, max) ; règle « modifiée après le relevé » à fixer par Anand (BP).
- [mineure] Coupe, Main · (S1, S4) Totaux de nuit d'âges mélangés : une date MIHA_CalculeLe par ligne ; montrer la plus récente masque un flux arrêté en route · T23/CONSIGNE l.10-14 · afficher la plus ancienne des lignes du site et « n étages non recalculés ».
- [mineure] Main, Coupe · (S1) « Hydrants : aucune donnée réelle » en texte fixe cacherait une vraie fiche ajoutée demain · DONNEES l.31-34 · lire HEL-Hydrants (2 lignes) et exclure les ID d'essai par liste nommée.
- [mineure] Plans · (S2) V1 = `Launch` d'une URL fixe : dossier renommé = page d'erreur que MIHA ne voit pas ; Péronnes, Régie « chemin à relever » ; à CHJ, le bouton ouvre 39 journaux AutoCAD · capture Plans ; DONNEES_MAQUETTE l.60-61 · formule nommée `IncPlansSites` (site, URL, date du relevé, nombre au relevé) ; CHJ sans bouton principal.

## 4. Ce qui manque pour l'utilisateur visé (SIPP, direction, technicien)
- État de lecture par source : aucune donnée nouvelle, du code (IfError, garde 2 000, MIHA_CalculeLe le plus ancien).
- Échéances de contrôle et de péremption : aucune donnée aujourd'hui (295 fiches sur 296 sans date ; la 296e est un essai) ; il faut P1, puis une saisie terrain.
- Plans par étage, et leur date : seuls les noms CHN se rattachent (« déduit du nom ») ; il faut P4 ou un index de nuit.
- Hydrants et dévidoirs : aucune donnée réelle aujourd'hui (P3). Centrales : aucune donnée aujourd'hui (aucune liste).
- Liste « à traiter » exportable : colExt suffit ; aucun export natif en canevas (question TR1 n° 7).
Modifications de listes à **proposer** à Anand (aucune faite ; G.6, K.8) :
- P1 Extincteurs : installation, péremption, dernier contrôle en colonnes Date (nouvelles colonnes ; 295 textes vides, seul l'essai d'EXTIN03 serait perdu).
- P2 Extincteurs : pas de valeur par défaut pour État physique, Benor, Cartouche (22 disparus « Valide » par défaut, DONNEES l.23) ; « Code local » = Title HEL-ISE.
- P3 HEL-Hydrants : BU (recherche vers Business Units), code local, type (dévidoir, borne, hydrant), dates en Date, statut en choix.
- P4 PRISME : types « Plan d'évacuation » et « Rapport de prévention », avec BU et date du plan : la V2 sans lire Interne (115 PDF à typer : 68 + 37 + 4 + 6).
- P5 Flux de nuit : MIHA_Ext* par étage (total, Ok, Nok expirés, Nok autre, disparus) et nombre de fiches « Oui » sans ligne BU par site.
- P6 HEL-ISE : J.3 (tests en Existe = Non) ou colonne « Fiche d'essai » lue par le flux et MIHA ; ligne BU CHJ/PKG/S-2.
- P7 Liste des sites : sens de « Statut Evac » écrit dans la description de la colonne, par le SIPP.

## 5. Désaccords entre sièges
- Fiches de test : S2 (IncEssais + 3 LookUp, tenable) contre S1 et S4 (trois vérités selon l'heure : nuit, direct, après J.3). **Tranché** : IncEssais lu en direct pour la V1, J.3 demandé ; locaux existants selon L.9. Raison : seule voie sans écriture ni changement de liste aujourd'hui.
- Extincteurs de la coupe : S3 veut MIHA_Ext* de nuit (BU seule, pas de 2e lecture) ; S1 refuse coupe à minuit et étage en direct, le défaut déjà vu sur RF. **Tranché** pour S1 tant que colExt < 2 000 (296) ; P5 pour le jour où la garde se déclenche.
- Nombres de plans sur les tuiles : S2 les garderait datés ; S1 les retire (une constante vieillit sans signe). **Tranché** pour S1 ; le nombre daté reste sur l'écran Plans, à côté du bouton.
- Onglet Plans en V1 : S2 le mettrait dans le panneau de coupe (un onglet promet une couche lue) ; S1 et S4 le gardent (TR1 déc. 1) s'il dit « MIHA ne lit pas ce dossier ». **Tranché** : gardé, V1 seule, V2 sur une planche à part. Il suffit comme accès (CHN, CHW), pas comme information : MIHA ne dit ni si un étage a un plan, ni sa date.
- Dessin de la coupe : S2 une galerie (clic et étiquette accessible par case) ; S3 une image SVG unique et des zones de clic. **Ouvert** : mesurer le rendu de 322 positions (23 blocs × 14 niveaux, 117 visibles) dans le lecteur publié.
- Plans V2 : S4 type PRISME (P4, réutilisable par le module Documents) ; S2 flux de lecture (pas de saisie). **Ouvert** : qui type 115 PDF ? Décision d'Anand.

## 6. Les 3 changements exigés pour la proposition 2
1. **Un état par source sur chaque écran** (lu à hh h mm ; non lu : erreur ; lu en partie : 2 000 lignes ; totaux d'âges différents), distinct de « non relevé » et des hachures, avec Réessayer ; une planche « Extincteurs non lus » dans la maquette.
2. **Des dates et des chiffres vrais** : « lu » seulement pour une lecture de MIHA ; plans « relevé hors MIHA le 12/12/2026 », retirés des tuiles ; bande de l'étage « lu le … » ; « juin 2026 » et « 294 » calculés ; « dans le groupe » restreint aux étages BU ; texte PKG/S-2 retiré de l'étage.
3. **Fiches de test et listes** : locaux existants selon L.9 (4 426 dont 2 de test) ; exclusion RF, PD, RX lue en direct (IncEssais, Existe vérifié) ; une page « Modifications de listes proposées à Anand » (P1 à P7), aucune faite.
