# INC · TR4 · T1 · Table C — Ergonomie, accessibilité et design (12/12/2026)
Lu : CONSIGNE TR4, DECISIONS_P4, DECISIONS_TR3, CONTROLE_P3, T1_C de TR3 ; les 14 captures P4 (zones agrandies × 2 et × 4), `P4_*.dc.html`, `gen_inc4.py` (« l. » sans fichier),
`gen_inc3.py`, `anime.py` ; `v10/App.Formulas.fr.pfx` (palettes l.4-160, LargeurTexte l.235), `Scr_Pole.yaml`, `Scr_Site.yaml` ; DECISIONS C.3, C.5 ; documentation Microsoft (Q3).
Recalculé (python3, fichiers dans /tmp, supprimés) : contrastes WCAG ; simulation protanopie, deutéranopie, tritanopie (matrices de Machado) ; tailles de texte et d'icônes
des 14 HTML ; comptes par case de `chj_etages.json` (63 cases : 10 ?, 41 X, 12 V).

## 1. Profils ECC appliqués et sièges
- a11y-architect, accessibility : 4,5:1 texte, 3:1 signes, couleur jamais seule, focus, cibles 24 px, mouvement (WCAG 2.2.2). frontend-design-direction, make-interfaces-feel-better :
  jetons de l'appli, une idée par écran, pas de cartes dans des cartes, une échelle. dashboard-builder : chaque signe répond à « où aller d'abord » et « combien ».
- Sièges : S1 Accessibilité · S2 Direction artistique · S3 Tableau de bord opérateur (SIPP, technicien) · S4 Contradicteur (découvre l'écran sans explication).

## 2. Ce qui tient dans la proposition 4 (à garder)
1. Coupe : une case, un symbole. Le ? se voit par son fond, pas par la teinte seule : 5,37:1 contre une case X ou V en sombre, 4,97:1 en clair, 4,38 à 5,95:1 dans les trois
   simulations de daltonisme. Glyphes de 5,54 à 13,36:1. Fini le chiffre soudé au glyphe de 13 px (P3 : « ⊘15 » bord à bord dans la case A/S-3). (S1, S2)
2. Choix du pôle puis du site copié de Scr_Pole et Scr_Site : pictos PolesImg, tuiles avec silhouette, titre Size 21 = 28 px ; fil d'Ariane cliquable maillon par maillon. (S4)
3. Mêmes mini-cases ?, X, V sur l'accueil, la tuile CHJ et la coupe (l.214, 251). Icônes animées : une par couche, l'état réel écrit dessous, figées par « réduire les animations ». (S2)
4. Feuille de tournée : repères aux coins, identifiant en haut et en bas, numéro de ligne, code complet en 15 px, règle écrite « une seule case par ligne » ; 15,52:1 et 6,42:1. (S3)
5. Fiche d'essai nommée partout (filtre, titre, « * », légende, ligne 02 de la feuille) ; plus aucun 12 px (218 emplois relevés au contrôle P3, aucun en P4). (S2)

## 3. Constats (du plus grave au moins grave)
- [majeure] Étage, EtageFiche · Deux jeux de signes pour les trois mêmes états. La coupe dit ?, X, V ; un clic plus loin, l'étage dit ⊘ « Disparu » en orange, ⌛ « Nok · expiré »,
  ⊙ « Ok », la fiche ⊗ « Nok » : 8 « Nok » visibles sur P4_Etage, 4 sur P4_EtageFiche, alors qu'Anand a retiré « Ok / Nok » (DECISIONS_P4 l.11) · gen_inc3 l.414-424, 473, 541 ;
  décision 9 de TR3 (« une icône par ensemble ») · mêmes ?, X, V dans les pastilles, le filtre et la colonne « Extincteurs » (« ? 2 · X 2 expirés · V 2 »), mise en page validée
  inchangée ; « Nok » ne reste que comme valeur encodée (« Statut encodé : Nok »). (S2, S4)
- [majeure] Accueil, Site, Coupe · « À traiter » vaut 150 ici, 172 là. Accueil et légende : « X 150 à traiter », « X à traiter : expiré ou autre motif » (l.252, l.94) ; titre de la
  même coupe : « 172 à traiter sur 296 fiches » (gen_inc3 l.408) ; la feuille dit « 35 fiches à vérifier » pour le même ensemble · « à traiter » = 172 partout (disparus, expirés,
  autre motif) ; X = « expirés ou autre motif · 150 » ; « à vérifier » réservé à la feuille. (S3, S4)
- [majeure] Site, Pole · Faux calme revenu (Q5). 7 tuiles et 7 lignes disent « aucune fiche d'extincteur » en Encre2 (l.162, l.216) ; « inconnu » n'apparaît qu'une fois par écran,
  en sous-titre gris de 13 px (l.228) ou dans le panneau (l.177). S4 lit « Nivelles n'a pas d'extincteur » · « État inconnu · aucune fiche » sur chaque tuile et ligne, « État
  inconnu » en Encre semi-gras ; ni orange, ni « ? », déjà pris par « disparu ». (S4, S3)
- [majeure] Coupe, CoupeClair · L'étage choisi ne se voit bien que sur une case ?. Sur les 53 cases X ou V, choisir fait passer le bord de 1 px Contour à 2 px Encre : 1,56:1 entre
  les deux états en sombre (#5FD0CA → #E4EEEE), 1,42:1 en clair (#044550 → #0F2A2F) ; dans la légende claire, « étage choisi » et « à traiter » ne diffèrent que par le glyphe et 1 px de bord.
  La planche choisit A/S-3, une case ?, et cache le cas · cadre Encre 2 px gardé, plus le bloc et le niveau en Encre gras sur les axes (« A », « S-3 ») ; pas d'anneau hors
  de la case : 2 px seulement entre deux cases superposées (y + 1, hauteur R − 2). (S1)
- [majeure] Tournée · Le même glyphe dit deux choses sur une ligne (Q1). « Statut encodé » imprime × et ? en gris (l.342) à côté des colonnes ✓ ✗ ? de ce qui est relevé ; les
  en-têtes de réponse n'ont que le glyphe (l.347) ; « Croix nette » fait mettre une croix dans la colonne ✓ (l.381). Chaque ligne porte un glyphe imprimé que le lecteur, humain
  ou machine, doit savoir ignorer · statut encodé en mots seuls ; en-têtes « ✓ présent », « ✗ défaut », « ? introuvable » ; « une marque dans une seule case » ; les trois cases
  encadrées en bloc. (S3, S1)
- [majeure] Toutes · Unité de l'échelle non dite. Pole et Site mettent le titre à 28 px : Size 21 de Scr_Pole et Scr_Site (l.18) × 1,3333, le facteur de LargeurTexte (App.Formulas
  l.235) ; les 9 autres planches mettent 24 px, C.3 lue en pixels. Si C.3 est en Size, comme « Pas de Size 8 » le laisse lire, 11 px (89 emplois) = Size 8,25 et 13 px (339)
  = Size 9,75 dans Studio, sous le minimum 11. Rendu Studio : non vérifié · table sur la planche « px de maquette = Size × 4/3 » (13 px = Size 10, 15 = 11, 24 = 18) ; un seul
  titre d'écran ; question à Anand : C.3 en Size ou en pixels de maquette. (S2)
- [mineure] Toutes · Icônes hors 16, 20, 32 (écart 5 du contrôle P3) : 44 dans le corps. 15 px × 28 (mini-cases de légende, filtres, accueil, tuile CHJ : `ech`, l.87-88),
  13 px × 9 et 18 px × 3 (feuille, l.342, 347), 24 et 64 px × 2 (panneaux de P4_Pole et P4_PolePlans, l.180-182). En-tête hérité (14 et 19 px, icônes 22 et 26) hors compte, comme au contrôle
  · 15 → 16 (tient dans 20 × 18), 13 → 16, 18 → 20, 64 → 48 (format PolesImg), 24 → 20.
- [mineure] Tournée · Identifiant « TOUR-CHJ-A-20261212 · page 1 » (l.352) : le même pour deux impressions du même jour, sans portée (« cet étage · 15 » non dessinée), sans total
  de pages (écart 8 du contrôle P3, resté ouvert). Remarque dans un cadre de 230 × 20 px (l.345), environ 47 × 4 mm si Print() remplit la largeur d'un A4 paysage (0,2 mm par
  pixel, non vérifié) : trop bas pour écrire à la main (BP) · portée et heure dans l'identifiant, « page 1 sur N » ; remarque sur toute la hauteur de la ligne (29 px).
- [mineure] Coupe · Les nombres ne sont plus que dans l'infobulle `title` (l.83), au survol ; le nom accessible les porte. Infobulle au clavier ou au toucher dans Power Apps :
  non vérifié. « Montrer les 10 étages avec un disparu » flotte en bas du panneau (y 677, 170 px de vide) sans dire ce qu'il fait · voir Q2 ; ce lien = le filtre « Disparus »,
  posé sous les trois nombres. (S4)
- [mineure] Accueil, Pole · Boucles `infinite` (anime.py l.55-66) sans arrêt dans l'appli : `gAnim` (C.5) n'existe pas dans App.Formulas ni dans les écrans v10. WCAG 2.2.2 (R) : un
  mouvement automatique de plus de 5 s à côté d'autre contenu doit pouvoir s'arrêter ; « réduire les animations » du poste suffit-il : non vérifié. C.5 dit « 0 infinite »,
  Anand a demandé une boucle discrète · garder le dessin et la boucle, arrêter la boucle après 5 s ; à valider par Anand. (S1)
- [mineure] Accueil · « (modification P3 proposée) » sur la tuile Hydrants (l.257) : jargon de maquette, S4 ne sait pas ce qu'est P3 · « à ajouter à HEL-Hydrants (proposé) ».

## 4. Avis sur Q1 à Q5
- **Q1 · La feuille de tournée, pas la fiche.** Elle seule a des cases et se scanne par lot : 35 lignes sur 4 pages (estimé à 470 px de corps ; 9 sur la page 1) contre 35 fiches ; Print() imprime
  tout l'écran 1366 × 768, donc la fiche de P4_EtageFiche sortirait avec la liste des locaux. Humain : lisible (15,52:1, codes en 15 px). Machine : à corriger (constats 5 et 8),
  puis essai réel d'impression et de scan avant d'écrire « lisible par une IA » : aujourd'hui non vérifié.
- **Q2 · Symbole seul pour X et V, symbole et chiffre pour les 10 cases ?.** Perdu sans nombre : EC/N00 (9 disparus sur 11) ressemble à A/N08 (1, l'essai) ; 27 Nok sont cachés
  sous les ? ; les X vont de 1 à 12 fiches. Le chiffre des disparus (1 à 9, un seul chiffre) tient : 16 + 2 + 8 px dans 29 utiles ; « 12 » ne tiendrait pas. X et V ne se
  distinguent que par la forme et un gris plus clair (1,75:1 sombre, 2,29:1 clair) : suffisant pour du non urgent, sans couleur ajoutée ; le point du ? fait 1,7 px à 16 px.
- **Q3 · Ouvrir le dossier, SharePoint fait le zip.** `Download(adresse)` prend une adresse, dépend du navigateur, ouvre souvent les PDF dans un onglet, ne s'authentifie pas
  auprès de SharePoint (https://learn.microsoft.com/en-us/power-platform/power-fx/reference/function-download). Le zip vient de « Télécharger » dans un dossier ou sur plusieurs
  fichiers (https://support.microsoft.com/en-US/onedrive/download-files-and-folders-from-onedrive-or-sharepoint) : bloc (dossier CHN_EVAC_BLOC_x) et tout = Launch vers le dossier,
  puis Télécharger ; l'étage (étage lu dans le nom, pas de dossier) n'a pas d'action unique documentée. Libellé « Ouvrir le dossier du bloc A », pas « Télécharger ».
- **Q4 · Inconnu, à demander à Anand.** Qui scanne, où va le scan, qui lit, qui modifie la fiche : aucune source. MIHA ne peut montrer un résultat que s'il est dans une liste
  qu'il lit, avec « relevé le … » ; sinon l'écran n'en dit rien. La feuille doit se suffire à elle-même : identifiant unique, page n sur N, numéro de ligne, code complet.
- **Q5 · Régression du message, pas de la mise en page.** Les tuiles de Scr_Site sont validées ; le mot ne l'est pas : 14 « aucune fiche » gris contre 2 « inconnu » en note
  (constat 3), à rebours de la décision 6 et de l'écart 3. « État inconnu » doit être lu en premier, sans « ? » : ce signe veut déjà dire « disparu » sur la coupe et la feuille.

## 5. Les 3 changements que la table exige pour la proposition 5 (classés)
1. **Un seul code de statut dans tout le module** : ?, X, V sur la coupe, l'accueil, le site, l'étage, la fiche et la feuille ; « à traiter » = 172 partout, X = « expirés ou autre
   motif · 150 » ; « Nok » seulement comme valeur encodée ; « État inconnu · aucune fiche » en Encre sur 7 sites et 7 pôles, jamais avec ? ni orange.
2. **Coupe lisible sans survol** : chiffre des disparus dans les 10 cases ? (glyphe 16 px et un chiffre de 13 px), X et V sans nombre ; étage choisi visible sur toute case (cadre
   Encre 2 px et bloc et niveau en gras sur les axes) ; lien du panneau = filtre « Disparus », sous les trois nombres ; icônes en 16, 20, 32 (44 écarts) et unité px/Size écrite.
3. **Feuille prête pour un essai de scan** : V, X, ? seulement dans les trois colonnes de réponse (statut encodé en mots), en-têtes glyphe et mot, « une marque dans une seule
   case », remarque sur toute la hauteur de la ligne, identifiant avec portée et heure, « page n sur N » ; essai d'impression et de scan avec Anand avant de la dire lisible.
