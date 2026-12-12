# INC · TR1 · P1 — Équipe C : expérience utilisateur et design (12/12/2026)
Lu : AVIS_SIPP, DONNEES_MAQUETTE, DONNEES, chj_etages.json, DECISIONS C à M, ENV/TRAME_DECISION, gen_env.py. [O] observé ou calculé ; [P] à prouver.

## Gabarit (repris de la maquette Environnement)
- En-tête 0–56 (#073A43) : MIHA, fil « Sécurité incendie › PO1 › CHJ › A/N00 », recherche « Aller à : local, BU, extincteur » ; rail
  56 px, Sécurité incendie actif ; bande d'état y 56–86 (§4) ; h1 y 98 ; travail x 72–1062 (990 px) ; panneau x 1074–1350 (276 px).

## 1. Quatre écrans (le choix du pôle reste l'écran commun)
**É1 · Choix du site, vue incendie** (PO1) — 7 tuiles CHU 320 × 144 (C.4), 3 par ligne (x 72, 404, 736 ; y 150, 306, 462).
- Tuile : code et nom, puis 3 lignes 12 px : « Extincteurs : 296, relevé de juin 2026 » ou « non relevé » ; « Plans : 68 PDF »
  (CHN), « 37 PDF » (CHW), « dossier sans plan utilisable » (CHJ) ou « aucun dossier » ; « Locaux RF : 65 » (67 moins 2 d'essai) ou « non renseigné ».
- Panneau droit : « 1 site relevé sur N » (N lu dans la Liste des sites) ; aucun pourcentage.
**É2 · Coupe du site** (CHJ) — y 98–134 onglets ; y 142–170 filtres ; y 178–678 grille ; y 690–756 légende.
- Grille [O] : 23 blocs × 14 niveaux (S-3 à N08, plus N01b et N02b du bloc N) = 322 cases, dont 117 BU ; NA et TOUS hors grille.
  Colonne des niveaux 48 px, cases 37 × 30 au pas de 39 × 32, en-tête des blocs 20 px, N08 en haut.
- Panneau : sans choix, résumé du site pour la couche ; case choisie : détail et « Ouvrir l'étage » ; en pied « Carte d'identité »
  (H.9) et « Plans d'évacuation ».
**É3 · Étage** (CHJ/A/N00, étage de démonstration) — titre, sous-titre « 67 locaux · 4 extincteurs relevés », onglets y 142–178.
- Liste x 72–892 (820 px), y 186–700, lignes 40 px (12 visibles) ; fiche x 904–1350 (446 px, gabarit de la fiche flux Env).
- Pied y 712–744 : légende courte et « Imprimer la liste » (`Print()`).
**É4 · Plans d'évacuation du site** (CHN) — gauche x 72–312 : sous-dossiers comptés (Tous 68 ; A 30, B 12, S 9, D 8, C 7, E 2).
- Centre x 324–1062 : galerie des PDF (nom tel quel, dossier, « déposé le 11/12/2024 », « Ouvrir »), lignes 36 px. Droite : chemin,
  « Ouvrir le dossier dans SharePoint », « Statut Evac » avec « sens à confirmer », « type PRISME : absent ».
- CHJ : zone hachurée « Aucun plan utilisable : 39 fichiers, tous des journaux AutoCAD (plot.log, debug.log, acad.err) ».

## 2. Six couches : des onglets, une seule active
- Pas de cases à cocher : une case de 37 × 30 ne porte qu'un état lisible ; chaque couche a sa source, sa date, sa légende ;
  une variable `gIncCouche` (gardée de É2 à É3) au lieu de 64 combinaisons. Pas de panneaux : ils mangeraient la grille.
- Ordre de la donnée réelle, nombre dans le libellé : Extincteurs 296 · Locaux RF 65 · Plans d'évacuation · Produits dangereux
  et RX (essai) · Hydrants (essai) · Centrales (aucune source : visible, non cliquable comme G.3, sans marqueur chaud).
- Extincteurs : nombre relevé (1 à 19, jamais 0) ; bande gauche 4 px orange plein si au moins un disparu (10 étages [O]) ;
  contour 1 px orange si au moins un Nok (51 étages [O]) ; hachures et tirets si aucune fiche (56 étages) ; rien si le niveau
  n'existe pas dans le bloc. Filtres : Tous · Disparus 22 · Nok expirés 121 · Nok autre motif 29 · Non relevés 56 ; sous un
  filtre, la case porte le nombre filtré et les autres s'atténuent, sans « 0 ».
- Locaux RF : A/N00 34 réels + 2 fiches d'essai (coin pointillé), D/N01 31 ; ailleurs « non renseigné ».
- Produits dangereux et RX : tout hachuré, A/N00 en pointillés « essai ». Hydrants : idem, D/N01 « essai ».
- Plans : cases neutres « — » (rattachement à l'étage inconnu) ; nombre de PDF dans l'en-tête de bloc si le dossier est par bloc.

## 3. États visuels [O : script WCAG ; contrastes sur fond #0E1B1D / panneau #15272A]
| État | Signe | Texte | Contrastes |
|---|---|---|---|
| Disparu | fond orange plein #E39A4B, cercle barré #1A1206 | « Disparu » #1A1206, 600 | texte 7,93 ; orange 7,53 / 6,63 |
| Nok expiré | contour 1 px #E39A4B, sablier orange | « Nok · expiré » #F1D3B0 | texte 12,31 / 10,83 ; picto 7,53 / 6,63 |
| Nok autre motif | contour 1 px #E39A4B, croix orange | « Nok · Benor illisible » (motif lu ; sinon « motif non visible ») | idem |
| Ok | contour 1 px #4A6366, coche #5FD0CA | « Ok au relevé » #E4EEEE | texte 14,89 / 13,10 ; coche 9,52 / 8,38 |
| Non relevé | hachures #15272A/#1E3235, tirets 1 px #5E7C7F | « non relevé » #8FA3A5 | 6,66 / 5,86 (5,09 sur hachure) ; tirets 3,91 / 3,44 |
| Donnée d'essai | pointillés 1 px #8FA3A5, valeur masquée | « essai, non compté » #8FA3A5 | 6,66 / 5,86 |
| Aucune source | sans cadre, tiret long « — » | « aucune source » #8FA3A5 | 6,66 / 5,86 |
| Sens à confirmer | valeur normale, « ? » cerclé #8FA3A5 | « 60 » #E4EEEE + « sens à confirmer » #8FA3A5 | 14,89 / 13,10 et 6,66 / 5,86 |
- Orange plein pour Disparu seul (L.5 ; « moyen manquant », SIPP). Nok expiré et autre motif : même contour, mot et picto distincts.
- Écarts : tirets Env #3E5659 = 2,25 / 1,98 et hachure contre panneau = 1,15, sous 3:1 ; d'où #5E7C7F, la hachure n'étant qu'une
  texture. Bord Ok #4A6366 = 2,74 : décoratif, le mot porte le sens. Sélection : fond #12393B, contour 2 px #5FD0CA (gris : 4,75).

## 4. Légende, fraîcheur, lecture seule
- Bande d'état y 56–86, x 56–1366, fond #15272A, filet bas #26393C, 13 px #A3B8BA (valeurs #E4EEEE 600), texte selon la couche :
  Extincteurs « État au relevé de juin 2026 · 294 fiches sur 296 jamais modifiées depuis · aucune date de contrôle encodée · lu le
  12/12/2026 à 12 h 30 » ; Locaux RF « Totaux des étages calculés le 12/12/2026 à 00 h · degrés saisis surtout en mars et avril
  2025 · sens à confirmer » ; Plans « Fichiers déposés le 11/12/2024 dans SharePoint · date des plans inconnue ».
- À droite de la même bande, toujours : « Lecture seule : MIHA consulte, n'écrit rien ». Pas de second bandeau (30 px gagnés).
- Variante essai (bandeau Env : fond #2A2216, filet #E39A4B, titre #FFFFFF 15,69, texte #F1D3B0 10,97) : « Données d'essai ·
  HEL-Hydrants : 2 fiches d'essai (CHJ/D/N01, 04/11/2026) ; aucun hydrant ni dévidoir réel » ; « Données d'essai · le seul Oui
  produits dangereux et le seul Oui RX du groupe sont sur la fiche de test CHJ/A/N00/001 » (couches PD-RX et étage A/N00).
- Légende y 690–756, 12 px #A3B8BA, seulement les signes de la couche active, échantillons 22 × 14 dessinés comme les cases ;
  ligne fixe « Ok = statut encodé au relevé, pas un verdict de conformité. » Jamais « dans n jours » ni « état actuel ».

## 5. Au clic (canevas, sans survol)
- Case de la coupe : un clic sélectionne (il remplace le survol) ; panneau « CHJ/A/S-3 · 19 relevés : 2 disparus, 13 Nok expirés,
  4 Ok » et « Ouvrir l'étage » ; une action par case (D). [P] Galerie plate, `WrapCount` = nombre de blocs ; modèle : Rectangle
  (`BorderStyle` tirets ou pointillés natifs), Label, bande orange, Image de hachure (un SVG fixe), bouton transparent avec
  `AccessibleLabel` « CHJ/A/S-3, 19 extincteurs, 2 disparus, 13 Nok expirés ». Pas de galerie imbriquée.
- Ligne extincteur (É3, ordre : disparus, Nok avec motif, Ok) : fiche dans le panneau, sans `Navigate` : code, statut et motif,
  Photo et Photo Benor (Image 200 × 150 ; vide = cadre hachuré « pas de photo »), type, sous-catégorie, état physique (« — » pour
  un disparu : « Valide » y est une valeur par défaut), Benor, cartouche, trois dates « non renseignée », commentaire, « fiche
  modifiée le 09/12/2026 », local (lien), « Ouvrir dans SharePoint » (`Launch`, nouvel onglet).
- Ligne local, même panneau : code, nom tel quel, surface, RF « 60 » + « sens à confirmer », PD, RX (048 « bureau archives et
  machine RX » reste « non renseigné » : rien n'est déduit du nom), extincteurs du local, date ; fiche de test en pointillés.
- Plans : É4, PDF ouverts par `Launch` dans SharePoint, pas de visionneuse intégrée. Recherche par code : É3, fiche déjà choisie.
- [P] Lien extincteur → local par numéro (Titre « CHJ/A/00/004 » contre « N00 » et « 001.1 » dans HEL-ISE) ; filtre par dossier
  délégable ; colonnes Picture lisibles en Image ; `WrapCount` calculé. Zéro `Patch`, `SubmitForm`, `Remove`, `Update`, `Collect`
  vers une source : recherche dans les YAML avant chaque version (méthode Env).

## 6. Objections
1. **Trois couches sur six sans donnée réelle** (hydrants, PD et RX, centrales), plans inutilisables au CHJ : la maquette montre
   surtout des hachures. Question à Anand : construire ces onglets maintenant, ou les garder « aucune source » non cliquables.
2. **Les totaux de nuit comptent les fiches d'essai** (RF de A/N00 = 36 avec 001 et 002 ; seul Oui PD et RX sur 001). Sans règle
   « essai » (nom, colonne, ou « Existe = Non », J.3), l'état n'est pas calculable et la maquette l'écrit en dur : décision d'Anand.
3. **Le signe « non renseigné » de l'Environnement échoue à 3:1** (tirets 2,25, hachure 1,15) ; le corriger pour l'incendie seul
   donnerait deux signes dans MIHA : changer les deux modules (accord d'Anand, décision Env 8).
À relire : « Statut Evac » de CHL (Ok dans `DONNEES.md`, vide dans `DONNEES_MAQUETTE.md`) ; blocs sans extincteur : 12 dans le
JSON (dont Add et EG), 10 dans `DONNEES.md`.
