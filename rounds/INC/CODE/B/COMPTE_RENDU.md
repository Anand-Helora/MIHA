# INC-1, table B : compte rendu (13/12/2026, 00 h 40 ; « Après arbitrage » : 01 h 00)

## Fait
- `inc_b.py` : Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee, sur les briques de l'Environnement (en-tête, rail, message, voile). Lecture seule
  (aucun Patch, Remove ni SubmitForm vers une source). `lance_b.py` génère dans une copie /tmp et rapporte `sortie/*.yaml` ; `essai_b.py`
  (contrôles, chiffres, essai croisé avec A) ; `essai_assemblage.py` (PATCH dans la chaîne réelle, sur copie).
- Accueil : 4 tuiles (Extincteurs active ; Plans « lot suivant », Hydrants « aucune donnée réelle », Détection « section à venir », sans lien,
  en galerie), IncPicto, cases ?, X, V par IncSym ; états lu, lecture, non lu ; bande Locaux.
- Étage : locaux lus comme Scr_Etage (`ClearCollect(colTmp, Filter('HEL-ISE', StartsWith(Title, clé)))`), calculés une fois (colIncLoc) ;
  résumé ?, X, V par ligne ; RF, produits dangereux, RX ; 4 filtres ; panneau du local, extincteurs, fiche ; `Launch(Lien)` ; 3 tournées.
- Tournée : gabarit Scr_HistA4, identifiant (portée, heure de lecture), page n sur N, cases V, X, ? et 5 défauts, 2 lignes « trouvé sur
  place », Faite le, Visa, Par ; trois portées calculées une fois à l'ouverture.

## Budget (règle REVUE_P2 §2, après passe finale) : inchangé après arbitrage
Scr_IncAccueil 96 contrôles, 72 de 1er niveau, 212 points ; Scr_IncEtage 117, 82, 287 ; Scr_IncTournee 32, 23, 73 (1er niveau < 84, seuil P03).

## Chiffres recalculés (`essai_b.py`, JSON et DONNEES ; P5 entre crochets) : tous égaux, avant et après arbitrage
- Accueil : 296 fiches [296] ; 22 disparus, dont 1 d'essai [22, 1] ; 150 en défaut [150] ; 124 Ok [124] ; CHJ 67 locaux RF sur 2 étages [67].
- A/S-3 : 33 locaux ; 19 fiches dans 7 locaux, 15 à vérifier [33, 19, 7, 15] ; ordre 008, 019, 020, 001, 018, 027, 015 ; boutons 15, 35, 68.
- A/N00 : 68 locaux, 3 fiches de test [68, 3] ; 4 fiches dans 3 locaux [4, 3] ; RF 37.
- Feuilles : bloc A 35 lignes, 5 pages ; S-3 15 lignes, 2 pages ; bloc A toutes 68 lignes, 8 pages [35/5, 15/2, 68/8] ; TOUR-CHJ-A-VERIF-20261212-1310.

## Écarts voulus à la maquette (acceptés, arbitrage 15)
- Tuile Plans sans lien ; ni « Plans d'évacuation » ni « Sources et définitions » sur l'étage ; photos « à voir dans SharePoint ».
- Feuille : titres d'étage à 34 px (même nombre de lignes et de pages, autre répartition après la page 1).
- Bande Locaux : constat daté « non recalculé » pour les fiches de test (CHJ/A/N00/001 et 002).

## Après arbitrage
Décisions appliquées dans `inc_b.py` (rien écrit dans A/) :
- 1 : ancien PATCH §2 retiré ; `ine_lblSP` lance `colIncExt.Lien` de A (adresse construite, présente dans la sortie de A).
- 2 : bande Locaux sur `colIncBU` (RF, PdO, PdR, RxO, RxR, Calc) et `gIncBuEtat`, plus de `colBU` ; « Lecture des totaux de la nuit… »,
  « Totaux de la nuit lus en partie : non montrés. », « Totaux de la nuit non lus. » (vide, date absente ou avant 2000) ; date par IncHeure ;
  ajout « sur n renseignés » (PdR, RxR).
- 3 : `IncHeure` partout (bandes accueil, étage, feuille) ; plus aucun `Text(x, "mm")` dans la sortie ; identifiant `yyyymmdd-hhmm` gardé.
- 4 : feuille : tous les textes du fond en 12 ou 13 px (10 passés de 11 à 12) ; « Cartouche » 58 px estimés dans 64, « introuvable » 63 dans 72,
  pied 275 px avant 310 : pas de chevauchement estimé ; libellés de la feuille en Size 9 ou plus.
- 5 : `gIncVu`, `gIncLocVoulu` retirés ; local choisi = `gInc.Local` de l'appelant, sinon première ligne (`Coalesce(First(liste).N, 0)`) ;
  vidage par 0 ; tests `gInc.Fiche > 0`.
- 6 (part B) : ALLER_INC et résultat de recherche : `Bloc: "", Etage: "", Local: 0, Fiche: 0` avant Scr_IncCoupe ; même texte que INC_ALLER de A.
- 7 : rail de mes écrans en mode « coupe » (comme A) ; « Sécurité incendie » → Scr_IncAccueil (sur l'accueil : rien) ; autre métier sans site
  → Scr_Pole. PATCH §2 (ex-§3) retenu, inchangé (56 formules).
- 8 : `IncOuvrir()` partout (ouvertures, Réessayer, feuille) ; règle des 15 min et appels directs à IncCharger retirés.
- 10 : fil d'Ariane : site par `gNav.Site`. 11 : `ine_imgF2` (filtre « ? ») et `int_imgImprimer` posés avant leur étiquette, portent le fond
  et le signe (marges) ; étiquettes transparentes.
Essais après arbitrage (bouchon d'essai remis au contrat réel de A : IncVide à 0, IncOuvrir, IncHeure, colIncBU, gIncBuEtat, Lien) :
- verif_studio : OK (sortie, copie augmentée, assemblage). controle_complet sur copie augmentée : code 0, 11 constats nouveaux, tous P05b info.
- Chaîne réelle, PATCH de A et de B déjà intégrés par le coordinateur (01 h 02), sur copie /tmp/inc_b/integre : 36 écrans, barrière OK
  (D01 et D04 à 0), verif_studio OK, 7 essais existants OK ; écrans de B : P05b info seulement (3, 7, 1). `essai_assemblage.py` (00 h 50,
  avant intégration) : même résultat ; ne plus le lancer, il appliquerait les PATCH une seconde fois.
- Essai croisé A + B à jour (A fini, 01 h 05 ; sortie de A sans bouchon, copie /tmp/inc_b/app_ab) : verif_studio OK ; sur les écrans de B,
  11 P05b info seulement ; reste hors B un D04 (« Helora - Extincteurs » nommée dans IncCharger), traité par le PATCH controle_complet de A.

## Reste
- Collage ; mesures Studio : points, alertes, temps d'ouverture (étage 1 requête, tournée bloc A 12).
## Non vérifié
- Compilation et rendu Studio ; SVG à texte (positions par LargeurTexte, estimation) ; Image avec Fill et marges (propriétés relevées dans
  les YAML du dépôt, rendu non vu) ; `Patch(enregistrement, {champs nouveaux})` de la feuille ; délégation du StartsWith HEL-ISE dans ForAll.
- Nombres « renseignés » (PdR, RxR) : absents des données de la maquette, non recalculés. 33 locaux de A/S-3 = totaux BU (HEL-ISE non relu).
- Impression A4, lecture d'un scan ; animation unique des icônes (de A).
- Hors dossier : `tools/__pycache__/fx_fr.cpython-313.pyc` (12/12, 23 h 51, essai lancé sans -B) retiré à 00 h 40. Rien d'autre hors de B/ et /tmp.
