# INC-1, table B : compte rendu (13/12/2026, 00 h 40)

## Fait
- `inc_b.py` : Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee, sur les briques de l'Environnement (en-tête, rail, message, voile). Lecture seule :
  aucun Patch, Remove ni SubmitForm vers une source. `lance_b.py` génère dans une copie /tmp (`/home/claude/norah` absent ici) et rapporte
  `sortie/*.yaml` ; `essai_b.py` (contrôles, chiffres, essai croisé avec A) ; `essai_assemblage.py` (PATCH dans la chaîne réelle, sur copie).
- Accueil : 4 tuiles (Extincteurs active ; Plans « lot suivant », Hydrants « aucune donnée réelle », Détection « section à venir », sans lien,
  en galerie), IncPicto, cases ?, X, V par IncSym ; états lu, lecture, non lu (bande, puce, Réessayer) ; bande Locaux lue dans colBU.
- Étage : locaux lus comme Scr_Etage (`ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, clé)))`), calculés une fois (colIncLoc) ;
  résumé ?, X, V dessiné par ligne ; RF, produits dangereux, RX ; 4 filtres (« : aucun » quand vide) ; panneau du local et de ses
  extincteurs ; fiche (type, statut encodé, expiré, état, Benor, cartouche, dates, commentaire, photos) ; `Launch` vers SharePoint ;
  boutons de tournée étage / bloc / bloc toutes ; fiches hors des locaux existants montrées et nommées ; fiches de test nommées sous la liste.
- Tournée : gabarit Scr_HistA4 (outils masqués à l'impression, Print, une page par impression), identifiant avec portée et heure de lecture,
  page n sur N en haut et en bas, cases V, X, ? et 5 défauts, 2 lignes « trouvé sur place », Faite le, Visa, Par, « Scan à remettre à » vide.
  Les trois portées sont calculées une fois à l'ouverture (changer de portée ne relit rien).

## Budget (règle REVUE_P2 §2, comptée sur le YAML après la passe finale ; socle commun environ 150 points)
| Écran | Contrôles | 1er niveau | Points |
|---|---|---|---|
| Scr_IncAccueil | 96 | 72 | 212 |
| Scr_IncEtage | 117 | 82 | 287 |
| Scr_IncTournee | 32 | 23 | 73 |
Le 1er niveau reste sous 84 (seuil P03 du contrôleur, déduit de Studio) : sinon 2 alertes « trop de contrôles » de plus.

## Contrôleurs
- `tools/verif_studio.py` sur `sortie/` : OK ; sur l'appli augmentée (écrans + App.Formulas) : OK ; dans l'assemblage réel : OK.
- `controle_complet.py`, copie de `app_genere` + écrans B (passe finale) + bouchon du contrat A : code 0, aucun bloquant ; nouveaux constats :
  11, tous P05b info « au moins une colonne indexée » (recherche de l'en-tête commun, lecture HEL-ISE par Title). Rien d'autre.
- Avec la vraie sortie de A (App.Formulas, Scr_IncCoupe, Scr_Pole, Scr_Site) : sur les écrans de B, les mêmes 11 P05b seulement ;
  restent D01 et D04 de A (`Helora - Extincteurs` absente des 22 listes relevées, à ajouter dans Studio).
- `t25_assemble.py` avec PATCH §1 et §3 (copie) : chaîne OK, barrière OK, verif_studio OK, 7 essais existants OK.

## Chiffres recalculés (`essai_b.py`, JSON et DONNEES ; P5 entre crochets) : tous égaux
- Accueil : 296 fiches, à CHJ seulement [296] ; 22 disparus, dont 1 d'essai [22, 1] ; 150 en défaut [150] ; 124 Ok [124] ; CHJ 67 locaux RF sur 2 étages [67].
- A/S-3 : 33 locaux [33] ; 19 fiches dans 7 locaux, dont 15 à vérifier [19, 7, 15] ; filtres 7, 33, disparu 1, RF aucun ; ordre 008, 019, 020, 001,
  018, 027, 015 ; local 008 : EXTIN03 ?, EXTIN06 ?, EXTIN02 X, EXTIN04 X, EXTIN01 V, EXTIN05 V ; boutons 15, 35, 68 [15, 35, 68].
- A/N00 : 68 locaux, dont 3 fiches de test (1 sans ligne d'étage) [68, 3] ; 4 fiches dans 3 locaux [4, 3] ; RF 37 ; EXTIN01 « Benor et cartouche inconnus ».
- Feuilles : bloc A à vérifier 35 lignes, 5 pages [35, 5] ; S-3 15 lignes, 2 pages [15, 2] ; bloc A toutes 68 lignes, 8 pages [68, 8] ;
  « 4 disparus, dont 1 aux valeurs d'essai et 31 en défaut » ; TOUR-CHJ-A-VERIF-20261212-1310 (lecture de 13 h 10).

## Écarts voulus à la maquette
- Tuile Plans sans lien (SPEC §1) ; pas de lien « Plans d'évacuation » ni « Sources et définitions » (aucune cible) sur l'étage.
- Feuille : galerie à hauteur fixe, titres d'étage à 34 px au lieu de 26 : mêmes nombres de lignes et de pages, page 1 identique, autre
  répartition ensuite (bloc A : 6, 7, 7, 10, 5 au lieu de 6, 8, 8, 10, 3). Signes de la consigne en caractères (✓, ✕, ?).
- Bande Locaux : totaux de la nuit (colBU) + constat daté « non recalculé » pour les fiches de test (seule source de ce fait).
- Photos : « non lues par MIHA ; à voir dans SharePoint » (A ne lit pas Picture ni Photo_Benor).

## Reste
- Table A : colonne `Lien` de colIncExt (PATCH §2), sinon le bouton SharePoint ne compile pas. Coordinateur : PATCH §1, §3 (arbitrage), collage.
- Mesures dans Studio : points, alertes du vérificateur, temps d'ouverture de l'étage (1 requête) et de la tournée (bloc A : 12 requêtes).

## Non vérifié
- Compilation et rendu Studio (aucun accès) ; rendu des SVG à texte (résumés, pastilles, fond de la feuille : Segoe UI dans une image ;
  positions par LargeurTexte, estimation) ; `Patch(enregistrement, {champs nouveaux})` qui ajoute I, Por, Page, Num, Suite.
- Délégation de `Filter('HEL-ISE', StartsWith(Title, b.Value & "/"))` dans ForAll ; colonnes de colBU (RF, Oui) bien demandées par Studio
  (leçon 10 ; si absentes, « Totaux de la nuit non lus », jamais 0) ; `'Lien vers l’élément'` sur une liste (vu sur PRISME seulement).
- 33 locaux de A/S-3 = totaux BU (HEL-ISE non relu ici) ; règle « fiche de test » = nom « test » (3 à N00, DONNEES_MAQUETTE) : à confirmer.
- Impression A4 (Ajuster à la page), cases de 22 px, lecture d'un scan ; animation unique des icônes (PictosInc de A).
- Hors dossier : `tools/__pycache__/fx_fr.cpython-313.pyc` (12/12, 23 h 51) venait d'un essai de B lancé sans -B ; retiré à 00 h 40 avec
  son dossier vide. Rien d'autre écrit hors de B/ et de /tmp.
