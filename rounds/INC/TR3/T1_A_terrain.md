# INC TR3 · T1 · Table A — Terrain et métier, sur la proposition 2 illustrée (12/12/2026)

## 1. Profils ECC appliqués et sièges
- Grilles (contenu tiers, lues comme grilles) : `quality-nonconformance` (qui a constaté, où, preuve de clôture), `healthcare-reviewer` (essai jamais
  pris pour réel, ni faux calme ni fausse alarme), `click-path-audit` (le bouton fait ce qu'il dit), `product-lens` (parcours réel), `council` (4 voix).
- **SIPP** : « Je vois constats et motifs ; mais je compte un disparu d'essai, et rien ne me revient de la tournée. »
- **Site et direction** : « La coupe se lit en 10 s ; mais une panne de lecture a la couleur d'un disparu. »
- **Technicien de tournée** : « La feuille saute deux étages et le sous-type ; je ne peux ni noter ce que je trouve, ni taper le code de l'appareil. »
- **Contradicteur** (architecte sceptique) : « La feuille est dessinée dans un format que l'appli n'imprime pas ; H2 promet trois couches qu'aucun site n'a. »

## 2. Ce qui tient (à garder)
1. Bande de source sur chaque écran (« fiches créées le 10/06/2026, date de la visite non encodée ») et « Statut encodé · motif » (captures, y 60-80).
2. Coupe : chiffre seul = à traiter ; 10 fonds orange, 41 contours, 12 « Ok », 54 hachures sur 117 étages (recalculé, chj_etages.json sans les lignes NA et
   TOUS) ; listes « Disparus » et « Nok expirés » qui font voir C/S-1 (capture Coupe, panneau).
3. Liste non lue : le bandeau remplace la grille et l'impression est désactivée (capture CoupeNonLue) : ni faux calme, ni feuille partielle.
4. Étage A/S-3 : motif sur chaque ligne, local à côté, « — (sans objet : appareil disparu) » pour l'état d'un disparu (capture Étage, panneau).
5. Tournée : code complet, ordre écrit en tête, « expiré, percuté » et local « Existe = Non » visibles (capture Tournée, lignes N02, N04/039, S-1/058).

## 3. Constats (du plus grave au moins grave)
- [critique] Tournée, Coupe, Choix du site · Une fiche aux valeurs d'essai est comptée et imprimée comme un disparu réel : CHJ/A/08/09/EXTIN03 (Disparu,
  modifiée le 20/10/2026 ; dates « 123 », « 2028 », « 1950 », commentaire « test de commentaires ») est dans « 22 disparus », les 4 disparus du bloc A,
  la case A/N08 « ⊘2 », « 7 étages avec 1 disparu » et la ligne N08 de la feuille, sans marque · chj_blocA_extincteurs.json ; DONNEES l.27-28 ; AVIS_SIPP
  l.65 (« jamais montrées comme réelles ») ; CONTROLE_P2 l.38, restée sans suite · règle L.9 : comptée et nommée (« 22 disparus, dont 1 fiche aux valeurs
  d'essai ») ; sur la feuille : « valeurs d'essai : voir sur place si l'appareil existe ». (SIPP, technicien)
- [majeure] Tournée · La feuille ne rapporte rien : une case « à cocher sur place » sans sens (vu ? traité ?), aucune colonne pour ce qui est trouvé, ni
  « faite le … par … ». MIHA n'écrit rien (M) : ce papier est la seule trace de la visite et la seule base d'une correction dans SharePoint · gen_inc2.py
  l.403, l.441 ; grille quality-nonconformance (qui a constaté, preuve de clôture) ; TR2 T1_A §5.4 (« qui reporte » : ouvert) · en-tête à remplir à la
  main « Tournée faite le … · par … · visa » ; colonnes « Trouvé : présent · absent · remplacé » (à entourer) et « Remarque ». MIHA imprime des cases
  vides, il n'écrit rien. (SIPP, technicien)
- [majeure] Tournée · « 12 étages » annoncés, 10 imprimés : A/N05 (4 Ok) et A/N06 (3 Ok) absents ; aucun des 33 Ok, encodés il y a six mois, n'est à revoir ·
  recalculé (chj_blocA) ; gen_inc2.py l.429 · une ligne-titre par étage du périmètre, même sans ligne à traiter (« N06 · 3 fiches Ok ») ; portée au choix
  « à traiter (35) » ou « toutes (68) », Ok en gris ; défaut fixé par le SIPP (BP). (Technicien)
- [majeure] Tournée · Le sous-type disparaît du papier : 7 lignes sur 35 perdent « Fury » (6) ou « 50 Kg » (CHJ/A/-3/27/EXTIN09), que l'écran montre ·
  recalculé (chj_blocA) ; gen_inc2.py l.302 (écran) contre l.407 (feuille : type seul) · colonne « Type · sous-catégorie » hors Standard. (Technicien)
- [majeure] Tournée · La planche est un A4 portrait de 794 × 1123 qui tient 35 lignes en une page ; l'appli est en 1366 × 768, et son modèle d'impression,
  Scr_HistA4, fait 1366 de large et pagine 9 lignes de 48 px, un Print() par page · gen_inc2.py l.426 ; v10/screens/Scr_HistA4.yaml l.534, l.539, l.839 ·
  dessiner la feuille dans le cadre réel, pages comptées après mesure dans Studio ; portrait réduit par le navigateur : non vérifié. (Contradicteur)
- [majeure] Toutes · « Aller à : site, étage, local, extincteur » promet ce que Cible refuse : le motif complet n'admet pas « /EXTIN03 » (« Saisie non
  comprise ») ; taper le code lu sur l'appareil échoue · v10/App.Formulas.fr.pfx l.250 (MatchOptions.Complete) ; codes en 3 formes dans le bloc A :
  35 « A/08/09 », 29 « A/-3/08 », 4 « A/00/004 » (recalculé) · Cible ôte un suffixe « /EXTINnn » (le reste se lit déjà : « 08 », « -3 », EtageSaisi
  l.248) et ouvre l'étage avec la fiche choisie ; sinon retirer « extincteur » du libellé. Code porté par l'appareil : non vérifié. (Technicien)
- [majeure] Plans CHN · Les 68 PDF portent tous bloc et étage dans leur nom (55 « CHN_EV(E)AC_A_+3… », 13 « Hôpitaux-CHN Nivelles-A+3… ») : 26 couples
  bloc-étage ; la planche les range par bloc en ordre de texte (« +4 vue2 » avant « +4_vue1 », « -1 » après « +5 »), sans étage · recalculé
  (chn_plans.json, 68 sur 68) ; capture PlansCHN · grouper par étage avec EtageSaisi (« +3 », « -1 », « 00 », « +02 ») : « A · N03 · 6 PDF (2 séries ×
  3 vues) » ; correspondance avec les étages de CHN dans les BU : non vérifiée. (Technicien)
- [mineure] Coupe, Étage · Deux portées, un bouton, aucun bloc : la coupe montre « Tournée : choisir un étage » en tirets (signe de l'absence, décision 9),
  l'étage « Tournée : étage ou bloc A » sans dire lequel sort · gen_inc2.py l.259, l.340 · clic sur le nom du bloc en pied : « Imprimer la tournée du
  bloc A · 35 à traiter » ; à l'étage, deux choix avec leur nombre (« cet étage · 15 », « bloc A · 35 ») ; bouton inactif grisé, sans tirets.
- [mineure] Coupe · 14 des 54 cases « aucune fiche » sont des étages où le flux de nuit ne compte aucun local existant (B/S-3, E/N04, G/N06, V/N00…), dont
  B/S-3 et E/N04 dans des blocs avec fiches : « à vérifier sur place » y envoie le technicien · recalculé (chj_etages.json) · « aucun local encodé » en
  infobulle et sur la feuille, hachure gardée. (Technicien, direction)
- [mineure] Coupe non lue · Le cadre « non lus » prend la couleur du disparu : Alerte #E0A84A contre Chaud #E39A4B en sombre, #9A5B00 contre #B8610F en
  clair · App.Formulas.fr.pfx l.15, l.33, l.93, l.111 ; capture CoupeNonLue · contour gris et icône Alerte ; l'orange réservé aux statuts. (Direction)
- [mineure] Étage · Colonne « créée le 10/06/2026 » répétée 19 fois : même valeur sur les 296 fiches ; seules 3 ont été modifiées après leur création ·
  gen_inc2.py l.312 ; DONNEES_MAQUETTE l.75-77 · retirer la colonne ; « modifiée le … » sur la ligne quand la date diffère ; dans la bande, « 3 modifiées
  depuis leur création » cliquable (« jamais modifiées depuis » reste sans complément, gen_inc2.py l.103). (SIPP)
- [mineure] Coupe, Tournée · « Carte d'identité » mène à « # » alors qu'elle existe (Scr_Coupe.yaml l.751 ; gen_inc2.py l.258) : la dessiner (décision 8) ;
  un étage en trois notations (« S-3 », « -3 » du code, « 3e sous-sol » absent, EtageHumain l.233) : ligne-titre « S-3 · 3e sous-sol (code -3) ».

## 4. Verdict sur H1 à H4
- **H1 amendée.** Pour : même coupe que Locaux, sol et sous-sols ; la grille cliquable posée sur le dessin existe déjà (Scr_Coupe.yaml l.65-112 : galerie
  des blocs › niveaux, demi-case pour les « b ») : un statut par case coûte peu ; à CHJ, P = 37 px (23 blocs), R = 35 px (12 niveaux), GeoCoupe l.242,
  recalculé : le chiffre tient (case P2 : 37 × 28, CHALLENGE l.18). Contre, côté terrain : elle ne repère pas le technicien : blocs de même largeur
  « par ordre alphabétique » (Scr_Coupe l.82), aucune position réelle (aucune donnée) ; 12 blocs sur 23 sans fiche, 52 % de la largeur hachurée.
  Amendement : statuts dans les cases ; sous-titre « coupe schématique, blocs par ordre alphabétique » ; ne pas activer le cadre orange de 2 px que
  CoupeSvg prévoit pour l'étage choisi (l.243, paramètre `et`, vide dans Scr_Coupe l.56) : c'est le signe Nok de la P2 ; sélection en turquoise.
- **H2 retenue, amendée.** Le technicien marche local par local : liste groupée par local (en-tête RF, produits dangereux, RX ; dessous ses extincteurs),
  l'ordre de la feuille. A/S-3 : 33 locaux, 7 avec extincteurs (19 fiches), aucun RF → 7 groupes ; A/N00 : filtre par défaut « avec extincteur ou RF »,
  39 lignes sur 68 (37 RF, plus 013 et 028), le reste sur demande. Conditions : (a) groupe « extincteurs sans local existant » : 3 du
  bloc A (« Existe = Non »), 4 à AdG/S-2 et 1 à EC/N01 où le flux ne compte aucun local existant (recalculé) ; sans lui, 8 appareils sortent de l'écran ;
  (b) filtres de gravité en tête (« Disparus · 2 », « Nok · 13 ») pour le SIPP ; (c) contradicteur : aucun site n'a les trois couches (CHJ : extincteurs
  et RF, pas de plan ; CHN : plans, ni fiche ni RF ; DONNEES_MAQUETTE l.6-9, l.60-62) : deux planches, une par cas, sans habiller le vide.
- **H3 écartée comme remplacement de la feuille ; amendée en « l'appli telle quelle sur tablette, en paysage ».** MIHA n'écrit rien (M) : sur tablette, la
  coche meurt avec l'écran, le papier reste la trace ; une saisie sur place existe déjà hors MIHA (formulaire, photo, SubmitForm :
  src/screens/Scr_SIPP_Extincteur.pa.yaml l.816, l.1384, l.1438) ; l'appli est en 1366 × 768 : un portrait = une mise en page de plus par écran (coût
  non vérifié) ; 15 des 35 lignes du bloc A sont au 3e sous-sol : réseau non vérifié, aucune lecture hors ligne (ni SaveData ni LoadData dans v10).
  Seuls apports propres : photo de l'appareil (non vérifiée), recherche par code. Essai avec un technicien avant tout écran dédié.
- **H4 amendée.** Pas un parti, une obligation : le module suit gSombre comme les autres (PalClair, App.Formulas l.4 ; sombre par défaut, Scr_Coupe l.6).
  Les 10 planches sont sombres : la tenue des signes en clair n'est pas montrée (hachure #5E7C7F mesurée sur fond sombre, DECISIONS_TR2 l.57 ; Chaud
  #B8610F proche d'Alerte #9A5B00). Exiger la coupe en thème clair dans la P3, contrastes mesurés. Réunion de direction au projecteur : clair (BP).
- **H5 (table) : la feuille de tournée est un formulaire de retour, pas une liste** : sans elle, « ce qui a bougé » reste vide (MIHA n'écrit rien ; 293/296 jamais modifiées).

## 5. Ce qui manque pour l'utilisateur visé
- Technicien, où est le local dans l'étage : aucune donnée aujourd'hui (aucune géométrie ; dossier Évacuation de CHJ : journaux AutoCAD seulement,
  constaté le 12/12/2026 hors MIHA). Ordre de passage : aucune donnée. Titre = étiquette, photos (DONNEES_MAQUETTE l.21-22) : non vérifiés.
- SIPP, qui a fait la visite et quand : « Créé par » non vérifié (T2_B l.7) ; date de visite : aucune donnée (P1 proposée). Qui reporte la feuille dans
  SharePoint : question ouverte. Action par motif (remplacer, recharger, rechercher) : fixée par le SIPP (BP), aucune donnée.
- SIPP, échéances : aucune donnée (295 fiches sur 296 sans date ; la 296e porte les valeurs d'essai).
- Direction : détection, éclairage de sécurité, portes RF, exercices, rapports de la zone de secours : aucune donnée aujourd'hui (AVIS_SIPP §2).
- Plans par étage à CHN : étages de CHN dans les BU à lire pour rapprocher les 26 couples bloc-étage des noms de PDF.

## 6. Les 3 changements exigés pour la proposition 3 (classés)
1. **Rien d'essai pris pour réel, aucun signe qui trompe.** EXTIN03 de A/N08 compté et nommé partout (tuile CHJ, coupe, panneau, étage, feuille) ;
   « non lu » hors de l'orange des statuts ; « aucun local encodé » distingué de « aucune fiche » ; pas de sélection en orange 2 px. Règle AVIS_SIPP l.65.
2. **Une feuille de tournée qui revient (H5), dans le cadre réel 1366 × 768.** En-tête « faite le … par … visa » ; une ligne-titre par étage du périmètre
   (EtageHumain), Ok comptés ; lignes groupées par local ; « Type · sous-catégorie » ; « Trouvé : présent · absent · remplacé » et « Remarque » ; portée
   « à traiter » ou « toutes » ; bloc choisi sur la coupe, deux portées nommées avec leur nombre ; pages comptées après mesure dans Studio.
3. **Le parcours du technicien, de la coupe au local.** Coupe sur la géométrie et la grille cliquable de Scr_Coupe (H1 amendée, « par ordre alphabétique »
   écrit) ; Étage groupé par local, groupe « sans local existant », filtres de gravité (H2 amendée), en deux planches (CHJ A/S-3, un étage de CHN avec
   ses PDF) ; Plans CHN groupés par étage ; « Aller à » qui accepte le code d'un extincteur.
