# INC · TR3 · T1 · Table C — Ergonomie, accessibilité et design (12/12/2026)
Lu : CONSIGNE TR3 ; les 10 captures P2 ; `gen_inc2.py` (« l. » sans fichier = ce générateur), `base.py`, `icones.py` ; TR2 (DECISIONS_TR2, CHALLENGE, T1_C, T2_C) ;
`v10/App.Formulas.fr.pfx`, `Scr_Coupe`, `Scr_Etage`, `Scr_Site` ; `ENV/CODE/sortie/Scr_EnvCoupe.yaml`, `env_coupe.py`, captures ENV TR5 02 et 03 ; `ENV/TRAME_DECISION.md` (Env 8) ; DECISIONS C, G, I, L, M ; AVIS_SIPP.
Recalculé par script python3 : contrastes WCAG, part d'orange de la coupe (`chj_etages.json`), `GeoCoupe`, accents orange par planche (SVG des HTML), tailles et traits
d'icônes, écart des tirets de « disparu ». Icônes rendues à 10-18 px avec rsvg-convert (fichiers temporaires hors du dépôt, supprimés).

## 1. Profils ECC appliqués et sièges
- a11y-architect, accessibility : 4,5:1 texte, 3:1 signes, couleur jamais seule, nom, focus, 24 px. frontend-design-direction, make-interfaces-feel-better : une idée par écran,
  jetons de l'appli d'abord, pas de cartes dans des cartes, tailles d'icônes. dashboard-builder : chaque bloc répond à une question, couleur de statut qui hiérarchise.
- Sièges : S1 Accessibilité · S2 Direction artistique · S3 Tableau de bord opérateur (SIPP, technicien, direction) · S4 Contradicteur (premier usage, sans explication).

## 2. Ce qui tient dans la proposition 2
1. Chiffre seul dans la case ; aucun sens porté par la seule couleur (⊘ et chiffre, chiffre, « Ok », hachures) ; noms accessibles accordés (l.200-201). Tout texte ≥ 4,5:1
   (minimum recalculé : #8FA3A5 sur #12393B = 4,75 ; #1A1206 sur orange = 7,93). (S1)
2. « Étages triés » : deux listes courtes, ordre écrit, lignes cliquables. C'est le seul bloc qui répond en 10 s à « par où commencer ». (S3)
3. État « non lue » : bandeau à la place de la grille, Réessayer en action primaire (8,34:1), Imprimer coupé. État d'erreur avec chemin de reprise. (S1, S4)
4. Feuille de tournée : noir sur blanc (18,88:1 ; gris 8,86:1), ordre écrit en tête, statut en mot et en icône, code complet. C'est la planche la plus juste. (S3)
5. Bande de fraîcheur d'une ligne, « Lecture seule » toujours à droite, verbes tenus ; annotations sorties en notes du canevas. (S2)

## 3. Constats (du plus grave au moins grave)
- [majeure] Coupe · L'orange ne hiérarchise plus. 51 cases sur 63 sont orange (10 fonds, 41 contours de 2 px), soit 81 %. L'œil ne trouve pas les 10 étages avec un disparu :
  c'est le panneau qui les trouve · recalcul `chj_etages.json` (10/41/12) ; P2_Coupe.png y 230-615 ; l.191-196 · orange plein pour les seuls disparus ; Nok = chiffre en encre
  claire dans un contour turquoise (signe Env « des données », `Scr_EnvCoupe.yaml` l.421-424) ; « Ok » gris. Le Nok reste distinct sans couleur (chiffre contre « Ok »). (S3, S2)
- [majeure] Coupe · Les signes contredisent l'appli. Contour orange 2 px = « étage choisi » dans `CoupeSvg` (App.Formulas l.243 : `ch`, `stroke-width='2'`) et dans la coupe
  Env (`Scr_EnvCoupe.yaml` l.424-425) ; fond orange = case choisie dans Scr_Coupe (`CaseSel` sombre = #E39A4B, App.Formulas l.147 ; Scr_Coupe l.143-145). Ici ces signes
  veulent dire Nok et disparu : venu de Locaux ou de l'Env, on lit « choisi » · sélection = contour Chaud 2 px, comme l'Env ; aucun statut ne reprend ce signe. (S4, S1)
- [majeure] Coupe · Ce n'est pas le bâtiment de MIHA : grille plate de 14 rangées, dont N02b et N01b (58 px) pour 2 cases du bloc N ; cases de 37 × 26. `GeoCoupe` (l.242)
  donne 37 × 35 pour 12 niveaux (P = 37, R = 35, recalculé), des demi-cases pour les mezzanines, le sol et les sous-sols, comme Locaux et l'Env (`env_coupe.py` l.91 ;
  capture ENV 02) · H1, section 4. (S2)
- [majeure] Coupe · Un clic change d'écran (l.202). En Locaux et en Env, un clic choisit l'étage et le panneau le détaille (Scr_Coupe l.113-114 ; `Scr_EnvCoupe.yaml` l.440).
  Du coup « Tournée : choisir un étage » reste mort (l.259) : on ne peut rien choisir · clic = choisir ; panneau = résumé de l'étage (A/S-3 : « 2 disparus, 13 Nok expirés,
  4 Ok sur 19 fiches · 7 locaux sur 33 avec un extincteur »), « Ouvrir l'étage », « Tournée » actif ; une ligne des « Étages triés » fait la même chose. (S4, S3)
- [majeure] Toutes · L'orange décore autant qu'il alerte. Icônes du corps à accent orange hors statut (script, hors en-tête et rail qui en ont 7) : Main 9, Coupe 7, Étage 6,
  Locaux 12 contre 4 marques de statut, Plans CHN 17. La flamme orange des puces « RF 90 », « RF 120 » (l.349-351) fait lire une résistance au feu comme une alerte ·
  dans le corps des écrans incendie, accents en `Picto` #8FD6D1 (App.Formulas l.95 ; 9,37:1) ou en gris ; orange = statut ; le trait de cote du fil (G.1) reste. (S2)
- [majeure] Étage, Locaux · Focus et sélection ont le même signe, `outline 2px #5FD0CA` (base.py l.59 ; l.306, 355). La note promet un focus blanc de 3 px (l.635) :
  non dessiné. L'appli sélectionne par un fond `Actif`, sans anneau (Scr_Etage l.213, 478 ; focus l.103-104). La P2 a 4 signes de sélection : anneau de ligne, barre gauche
  (l.482), soulignement (l.68), bord de tuile (l.147) · sélection = fond Actif et barre 3 px ; l'anneau 2 px `Focus` = focus seul, comme l'appli. (S1)
- [majeure] Coupe, Étage · Des onglets qui changent de niveau : sur la coupe, « Locaux » ouvre l'étage A/N00 (l.262) ; sur l'étage, « Plans d'évacuation » ouvre la page du site
  et le fil perd l'étage (l.343, 471). Le constat du TR2 tient encore · H2, section 4. (S4)
- [majeure] Main · L'écran parle surtout de ce qui manque : 7 tuiles sur 8 pour « aucune fiche » ; 20 mentions d'absence (« aucune fiche » 8, « non renseigné » 7, « aucun
  dossier connu » 5) et 11 cadres en tirets ; le panneau redit la tuile (22, 150, 124 ; « CHJ seulement » 2 fois ; « 10/06/2026 » 2 fois avec la bande). Scr_Site a déjà la
  réponse : silhouette du site (l.69, `SilhouetteSvg` App.Formulas l.239) et liste latérale de 304 px des sites sans bloc (l.44-48, 155-175) · CHJ en grande tuile avec sa
  silhouette ; « Sans fiche d'extincteur · 7 sites » en liste latérale (locaux, plans) ; panneau réduit à ce qui n'est pas ailleurs (hydrants, centrales, PD et RX). (S3, S2)
- [majeure] Icônes · au moins 12 tailles rendues (10 à 56 px), trait rendu de 0,88 à 3,03 px (script sur les appels `ico`). « Disparu » : tirets soudés à 10 px (écart 0,18 px, l.199)
  et à 13 px (0,45 px), on lit ⊘. « Poudre » à 16 px : anneau de points, lu comme un indicateur de chargement. « Coupe » à 18-19 px : silhouette de véhicule. Le filtre
  « Nok · 13 » porte ⊗ (l.321) quand ses 13 lignes portent le sablier (l.290-292) · trois tailles (16, 20, 32) ; « disparu » en 4 tirets épais ou en trait plein, validé à 13 px ;
  icônes d'agent retirées des listes (le mot suffit) ; une icône par ensemble. (S2, S1)
- [mineure] Main · Barre de CHJ : segment Ok #4A6366 sur #12393B = 1,95:1 (< 3:1) · `Barre` #2C8A85 (3,04:1). Nom de la tuile « Site CHJ, ouvrir sa coupe » (l.155) :
  il remplace le contenu, le lecteur d'écran ne dit ni 296 ni 22 · C.4 : libellé visible, chiffres, action. (S1)
- [mineure] Toutes · Bord des boutons #35504F à 1,78:1 sur #15272A (base.py l.78 ; puce RF l.350), demandé au TR2 (T1_C l.61), non fait · `gPal.Bouton` sombre #5E7C7F
  (App.Formulas l.135 ; 3,44:1). Contrôles désactivés dessinés avec le signe d'absence (tirets, l.259, 274-275), contre la décision 9 · `Inactif` #1B2E31, texte Encre2 (6,83:1). (S1, S2)
- [mineure] Étage · Colonne « Fiche » : 19 fois « créée le 10/06/2026 » (l.312), déjà dans la bande ; deux cadres photo vides de 205 × 84 en tête de fiche (l.323-326) ;
  « Tournée : étage ou bloc A » met deux portées dans un bouton (l.340) · colonne retirée ; local en tête de fiche, photos plus bas ; deux actions nommées. (S3, S4)
- [mineure] Typographie · 8 tailles (11, 12, 13, 14, 15, 17, 19, 24), dont 12 et 17 hors de l'échelle C.3 (24/18/15/13/11) ; 12 px y sert 91 fois sur la coupe · échelle C.3. (S2)
- [mineure] Plans · CHN : 12 fichiers sur 30, sans indice de défilement (l.486), alors qu'Étage et Locaux en ont un (l.319, 365). CHJ : trois niveaux de cadres (hachures,
  carré en tirets, puces) contre C.8 ; les puces « plot.log » ont l'air de fichiers à ouvrir (l.454-458) · barre de défilement ; exemples en texte gris. (S1, S4)
- [mineure] Coupe · Ordre clavier : « Étages triés » vient après les 63 cases dans le source (l.263), ce n'est pas un raccourci · panneau avant la grille dans l'arbre (ordre
  réel dans Studio : non vérifié). Tournée : « à cocher sur place » ne dit pas ce que la case atteste (l.441) · légende « vu sur place ». (S1, S4)

## 4. Verdict sur les hypothèses
- **H1 · retenue, amendée.** Même `CoupeSvg` que Locaux et l'Env, cases plus hautes (35 px au lieu de 26), mezzanines en demi-cases, sol et sous-sols : le site se lit
  comme un bâtiment. Quatre conditions mesurées : (a) Nok sans contour orange (2e constat) ; (b) appeler `CoupeSvg` avec `sel = ""`, comme l'Env (`CoupeSvg(gEnvBlocs,
  gEnvGeo, "", "", gSombre)`) : avec un bloc choisi, sa face passe en #5FD0CA et l'orange n'y fait que 1,26:1 ; (c) sur la face `lf` #4D6C6E, l'orange ne fait que 2,44:1
  et le gris Encre2 des étiquettes 2,75:1 (`Scr_EnvCoupe.yaml` l.412) : liseré #0E1B1D de 1 px autour des cases orange (7,53:1), codes de niveau en Encre (4,82:1) ;
  (d) étage sans fiche = volume nu avec son code de niveau, comme la coupe Env codée (l.421-422 : `Transparent` sans donnée ; capture 02 : « sans couleur : aucun flux »).
  Les hachures de la décision 9 ne servent plus sur la coupe : à arbitrer, car Env 8 écrit « hachures » mais la coupe Env codée n'en a pas.
- **H2 · retenue, amendée.** A/S-3 : 19 fiches dans 7 locaux sur 33 (recalcul `chj_blocA_extincteurs.json`). Le panneau de la P2 range déjà les extincteurs sous le local
  (l.381-384). Une seule liste des locaux (RF, produits dangereux, RX : M.2), colonne « Extincteurs » en texte (« ⊘ 2 · 2 Nok · 2 Ok »), tri disparus › Nok expirés › code,
  filtre « Avec un extincteur · 7 » ; panneau : local › ses extincteurs › fiche de l'extincteur, avec retour au local. Plus d'onglets (7e constat). Plans : une ligne du
  panneau (aucun plan par étage dans les données). La liste par extincteur reste sur la feuille de tournée. Contrôles : une galerie et un panneau, compte Studio non vérifié.
- **H3 · écartée pour la P3.** G.7 « PC uniquement » est en vigueur (I.6 : conflit ouvert). M.1 : MIHA n'écrit rien, une case cochée sur tablette serait perdue, le
  papier la garde. AVIS_SIPP l.54 demande une liste imprimable et exportable, pas une tablette. Question à poser à Anand avec I.6.
- **H4 · amendée.** Pas d'autre parti : le problème est l'orange et la densité, pas le fond sombre. Le bouton « Thème clair » est sur chaque planche, la P3 doit donc tenir
  dans les deux thèmes : dessiner la coupe et l'étage en clair (deux planches), car trois couleurs y changent. Disparu en `ChaudTexte` #A4520B (texte blanc 5,54:1 ;
  `Chaud` #B8610F ne donne que 4,42, L.8) ; tirets et étiquettes en Encre2 #4A6166 (6,58:1 ; `Discret` #8DA3A6 = 2,65:1) ; étiquettes sur la face claire en Encre
  (8,64:1 ; Encre2 = 3,77). La feuille de tournée est déjà claire.
- **H5 (table C) · Un seul orange.** Orange plein réservé aux disparus dans le corps des écrans incendie ; sélection en contour Chaud 2 px comme l'Env ; accents d'icônes
  en `Picto`. Preuve : 1er, 2e et 5e constats ; L.5 de l'Env (« orange plein réservé au B2 »).
- **H6 (table C) · Choix du site sur le modèle de Scr_Site** (8e constat) : silhouette de CHJ, liste latérale des 7 sites sans fiche.

## 5. Ce qui manque pour l'utilisateur visé
- Résumé de l'étage choisi sur la coupe : `chj_etages.json` (totaux par statut) et HEL-ISE (locaux) le permettent.
- Export CSV ou Excel de la liste à traiter (AVIS_SIPP l.54 ; L.7 pour l'Env) : données lues, aucun bouton dessiné.
- Qui appeler : bouton « Carte d'identité » dessiné, planche absente ; données dans la Liste des sites (DONNEES_MAQUETTE l.68).
- Coupe et étage en thème clair : contrastes calculés ici, rendu non dessiné.
- Essai de 5 secondes avec Anand (trouver les disparus, dire ce que veut le chiffre) : non fait, lecture réelle non vérifiée.
- Place de l'extincteur sur un plan, plan par étage, hydrants, centrales : aucune donnée aujourd'hui.

## 6. Les 3 changements exigés pour la proposition 3 (classés)
1. **La coupe est le bâtiment de MIHA, avec un seul orange** (H1, H5) : `CoupeSvg` et `GeoCoupe` avec `sel = ""` ; orange plein et ⊘ = disparu (10 cases au lieu
   de 51 orange) ; chiffre dans un contour turquoise = à traiter ; « Ok » gris ; volume nu avec son code de niveau = aucune fiche ; contour Chaud 2 px = étage choisi ;
   clic = choisir, panneau = résumé de l'étage, « Ouvrir l'étage », « Tournée » ; liseré sombre autour de l'orange, étiquettes en Encre.
2. **Les signes de l'appli, pas ceux de la maquette** : orange = statut (accents du corps en `Picto`, puce RF sans flamme orange) ; sélection = fond `Actif` et barre,
   focus = anneau `Focus` 2 px seul ; trois tailles d'icône, « disparu » lisible à 13 px, pas d'icône d'agent en liste ; bord `Bouton` #5E7C7F ; désactivé = `Inactif`,
   jamais des tirets ; échelle C.3 ; coupe et étage dessinés aussi en clair (`ChaudTexte`, Encre2).
3. **Moins de cadres, une réponse par écran** : étage sans onglets (H2 : locaux avec le résumé de leurs extincteurs, panneau local › extincteur) ; choix du site sur
   Scr_Site (CHJ avec sa silhouette, 7 sites en liste latérale, panneau sans redites) ; colonne « Fiche » et cadres photo vides retirés ; tournée avec deux portées nommées
   et l'export.
