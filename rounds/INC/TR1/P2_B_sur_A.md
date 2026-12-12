# INC TR1, passe 2 : équipe B (données, Power Apps) sur l'avis A — vérifié contre DONNEES, DONNEES_MAQUETTE, json (Python), AVIS_SIPP
## 1. Chiffres : valeur juste et définition
- **Étages** : le json a 119 lignes BU dont 2 pseudo-étages (NA, TOUS), soit **117 étages réels**. Avec au moins une fiche extincteur : **63 sur 117** ;
  sans fiche : **54 sur 117** (48 dans les blocs non relevés, 1 532 locaux ; 6 dans des blocs relevés). « 56 sur 119 » et « 63 sur 119 » : à corriger.
- **Blocs non relevés : 12**, pas 10 : ajouter Add et EG (DONNEES.md les omet, DONNEES_MAQUETTE les cite). EG, P, S, V, ZL n'ont en plus aucun local existant.
- **RF** : **69** = fiches HEL-ISE « Existe = Oui » avec RF, 3 fiches de test comprises ; **67** = somme MIHA_RF des BU de CHJ (tests 001 et 002 compris) ;
  **65** = 67 hors tests, locaux RF réels de la coupe ; 69 − 67 = 001.1 (test sans BU) + 1 fiche non localisée. A/N00 : **34** hors tests (36 bruts),
  D/N01 : 31. Là où A écrit « A/N00 36 », écrire « 34 (2 fiches de test exclues) ».
- **Extincteurs, exacts** : 296 = 124 Ok + 121 Nok expirés + 29 Nok autre motif + 22 disparus ; 9 disparus à EC/N00 ; détail des 29 ; Inconnu 22,
  À vérifier 18 ; dates vides 295 sur 296 ; 294 jamais modifiées ; HEL-Element 1 sur 296 ; plans CHN 68 (A 30, B 12, S 9, D 8, C 7, E 2), CHW 37,
  Péronnes 4, Régie 6, CHJ 39 journaux AutoCAD. À préciser : 296 sont des **fiches** (22 sans extincteur en place) ; 11 des 121 expirés sont aussi
  percutés : afficher tous les motifs ; le Nok « motif non encodé » a tous ses champs remplis : « aucun motif dans la fiche ». EXTIN03 (A/08) : compté
  (sinon 295 partout), badge « valeurs d'essai », dates et commentaire masqués ; ne pas l'exclure comme les 2 hydrants.
## 2. Faisabilité en lecture seule (≤ 80 contrôles, une source lourde par écran)
- **E1 coupe** : oui. Source lourde Extincteurs (296, une lecture par session) ; MIHA_RF et Liste des sites déjà en mémoire ; pas Scr_EnvCoupe (111).
- **E2 étage et E3** : oui. HEL-ISE par `StartsWith(Title; …)`, délégable ; tri disparus, Nok par motif, Ok sur la collection locale. E3 en panneau
  de E2 (environ 14 contrôles, photos lues à l'ouverture). « Date de saisie RF » : aucune colonne, afficher « fiche modifiée le … ».
- **E4 et plans de l'étage : pas en V1.** Interne (249 327 éléments) donne une liste tronquée sans alerte si non délégué. V1 : bouton « Ouvrir le dossier
  Évacuation » (Launch) par site, sur E1 ou la carte d'identité. Liste par bloc et PDF en un clic : V2 (flux de lecture ou index de nuit, accord d'Anand, G.6).
- **Imprimer** : `Print()`, déjà employé (Scr_Bordereau, Scr_HistA4). **Exporter** : rien de natif en canevas ; un flux qui écrit un fichier sort de M.1 ;
  V1 possible : lien vers la liste SharePoint (export Excel de SharePoint) ou `Copy()` d'un texte. À valider par Anand.
## 3. Mentions R contre AVIS_SIPP
- **R appuyés** (commentaire SPF) : contrôle par une personne compétente (livre IX, titre 1er), sans fréquence ; plan d'évacuation et plan de localisation
  des équipements du dossier d'intervention. **Passent en BP** : afficher le local des centrales dans MIHA ; le plan d'urgence hospitalier au signal 5 (l'AVIS
  ne cite que son approbation et ses exercices, rien sur les plans) ; Disparu « fond R, art. III.3-4 » (l'AVIS nomme l'article, sans lien aux extincteurs).
## 4. Direction en 10 secondes : texte corrigé (103 = Liste des sites, statut Actif, calculé au chargement ; 97 de L.2 = périmètre Environnement : question à Anand)
- « Extincteurs : 1 site relevé sur 103 actifs (CHJ, 11 blocs sur 23, juin 2026) ».
- « CHJ, 296 fiches d'extincteurs au relevé de juin 2026 : 22 disparus, 150 Nok dont 121 expirés, 124 Ok au relevé ».
- « Plans d'évacuation dans la Documentation (relevé du 12/12/2026) : CHN, CHW, Péronnes, Régie ; CHJ : aucun plan PDF ».
- « Hydrants, produits dangereux, RX : aucune donnée réelle, fiches d'essai seulement ; centrales incendie : aucune source ».
