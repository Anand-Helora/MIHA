# INC TR3 · Contrôle indépendant de la proposition 3 (12/12/2026)
Contrôlé : captures `captures_P3/P3_*.png`, `project/P3_*.dc.html`, `gen_inc3.py` (« l. » sans fichier), `base.py`, `icones.py`, `IconesInc.fr.pfx`, contre DECISIONS_TR3, CONSIGNE et T1_A/B/C.
Recalculs python3 sur les 3 JSON ; App.Formulas l.4-160, 197, 229-263, 279 ; Scr_EnvCoupe (sortie), Scr_Coupe, Scr_Site, Scr_HistA4 ; contrastes WCAG ; captures agrandies.

**Verdict : accepté avec corrections.** Tous les chiffres sont exacts et la coupe est un portage fidèle du code. 16 écarts (6 majeurs, 10 mineurs) : la fiche d'essai
n'est pas nommée sur la coupe ; les décisions 1, 6, 7 et 9 ne sont appliquées qu'en partie.

## Écarts (du plus grave au moins grave)
1. [majeure] P3_Coupe, P3_CoupeClair · Fiche d'essai comptée, ni nommée ni marquée : dans « Disparus · 22 » (l.367), « 172 à traiter » (l.397), la case A/N08 « ⊘2 » orange sans signe
   (l.324-326), « bloc A · 35 » (l.382) ; « EXTIN03 » : 0 occurrence dans P3_Coupe.dc.html ; seules traces : infobulle (l.323) et « dont A/N08 : valeurs d'essai » (l.386). Règle :
   DECISIONS_TR3 l.11-12, AVIS_SIPP l.65. Correction : « Disparus · 22, dont 1 d'essai » ; marque sur la case A/N08 et légende « CHJ/A/08/09/EXTIN03 : valeurs d'essai ».
2. [majeure] P3_Coupe, P3_CoupeClair · L'étage choisi A/S-3 (case disparu) ne se verra pas dans l'appli : la maquette pose un anneau hors de la case (box-shadow, l.331-332), l'appli
   trace `BorderColor = gPal.Chaud`, épaisseur 2, dans la case (Scr_EnvCoupe.yaml l.474-476) : Chaud sur fond Chaud, 1,00:1 (sombre), 1,25:1 (clair). Dans la maquette même, anneau à
   2,44:1 (sombre) et 2,53:1 (clair) contre la façade, sous 3:1. Correction : rectangle de sélection posé autour de la case, en Encre sur une case orange (4,82:1 et 8,64:1) ; amende la décision 1.
3. [majeure] P3_Main · Décision 6 non tenue contre le faux calme : titre « Sans fiche d'extincteur · 7 sites », « État des extincteurs inconnu » en note grise (l.266-268), alors que
   la décision le veut en titre, pas en note (DECISIONS_TR3 l.36) ; « Autres couches » redit « Plans d'évacuation », déjà dans la tuile et sur chaque site (l.287), contre l.35.
   Correction : « État inconnu · 7 sites sans fiche d'extincteur » ; retirer la ligne Plans du panneau.
4. [majeure] P3_MainNonLu · Décision 7 (« l'orange n'y est pas ») non tenue : icône 32 px du cadre et triangle de la bande en `Alerte` #E0A84A (l.156, l.242), à 1,10:1 de `Chaud`
   #E39A4B (App.Formulas l.93, l.111) : la panne reprend la couleur du disparu, défaut relevé par A. Correction : icône en Encre2, cadre `Bouton` gardé.
5. [majeure] Toutes · Décision 9 en partie (l.43-45 de DECISIONS_TR3). Échelle C.3 (24, 18, 15, 13, 11) : 12 px employé 218 fois (Icônes 54, Coupe et CoupeClair 34 chacune, Main 25,
   MainNonLu 24, Étage 23, EtageFiche 10, PlansCHN 9, Tournée 3, PlansCHJ 2), titre de tournée à 22 px. Icônes hors 16/20/32 : 11 px (cases et légende de la coupe), 14 px (pastilles),
   13, 14 et 28 px (tournée), 80 px (PlansCHJ). « Disparu » à 11 px dans les cases : tirets soudés, lu ⊘ (capture agrandie, EBT/N00, EC/N00) ; la règle dit lisible à 13 px.
   Correction : 12 px → 13 ou 11 ; icônes 16/20/32 ; ⊘ à 13 px au moins dans la case (13 + 2 + 15 px tiennent dans 31).
6. [majeure] Toutes (en-tête) · « Aller à : site, étage, local, extincteur » (base.py l.15) promet ce que `Cible` refuse (App.Formulas l.250, MatchOptions.Complete), fonction écartée
   (DECISIONS_TR3 l.52) : libellé non sourcé. Correction : indice de l'appli « Aller à : A +1, CHN reva, CHJ/A/N00/013 » (Scr_Coupe l.1049).
7. [mineure] P3_PlansCHN · « 68 PDF lus le 12/12/2026 » (l.640, 643) contredit « non lu par MIHA » de P3_Main (l.228) sans dire que c'est la V2 (flux, DECISIONS_TR2 l.26-28) ; titre de
   planche sans « (V2) » (l.710 ; P2 l'avait). Tri par texte dans l'étage : « +4 vue2 », « +4 vue3 », puis « +4_vue1 » (l.622, constat de A resté). Correction : « V2 · liste lue
   par un flux » dans la bande et le titre ; tri par numéro de vue.
8. [mineure] P3_Tournee · Gabarit HistA4 en partie : lignes de 25-26 px (l.519-528) contre 9 de 48 px (Scr_HistA4 l.534) ; #111111, #4A4A4A, #BDBDBD hors palettes et hors HistA4
   (#14272A, #4F6266, #C9D3D4, l.39, 57) ; « Page 1 » sans total ; bouton d'export CSV prévu sur la tournée (DECISIONS_TR3 l.53) absent. Correction : couleurs de HistA4,
   « lignes par page à mesurer dans Studio » sur la planche, « Page 1 sur n », bouton « Exporter (CSV) » inactif.
9. [mineure] P3_Coupe, P3_CoupeClair · Cases de 31 × 29 décalées de 3 px (l.311-312) ; coupe Env codée : 31 × 33 décalées de 1 px (Scr_EnvCoupe.yaml l.456-458). Correction : y + 1, R − 2.
10. [mineure] Toutes (en-tête) · #2E5A60 (séparateur, bord du bouton Thème, repris de la maquette Projets) hors palettes ; l'appli met RGBA(255; 255; 255; 0,35) (Scr_Coupe l.1082).
   En clair, « Thème sombre » au lieu de « Vert sombre » (Scr_Coupe l.1099). Correction : reprendre ces deux valeurs.
11. [mineure] P3_Etage · Panneau du local 008 sans sous-catégorie : EXTIN02 et EXTIN04 sont « Poudre · Fury » (chj_blocA), affichés « Poudre » (l.451) ; la feuille la garde (l.535).
12. [mineure] P3_MainNonLu · « Extincteurs non lus · 8 sites » au-dessus de 7 lignes (CHJ est dans la tuile, l.266). Correction : « 7 autres sites ».
13. [mineure] P3_EtageFiche · Bande « totaux comptés à 00 h » sans date (l.507 ; décision 7 : « comptés le 12/12/2026 à 00 h ») ; « Fiches de test · 3 (comptées, …) » (l.488) pour des
   fiches lues dans HEL-ISE (68 lues, 67 comptées par le flux). Correction : date complète ; « incluses dans les 68 lues ».
14. [mineure] P3_Main, P3_EtageFiche · Non sourcé : « 4 426 locaux existants, dont 2 fiches de test » (l.256) : les sources ne nomment que A/N00/001 et 002, sans inventaire pour CHJ
   (→ « dont 2 fiches de test connues ») ; « Photo et photo Benor : lues à l'ouverture » (l.504) : présence non relevée (DONNEES_MAQUETTE l.21-22) (→ « non relevées »).
15. [mineure] P3_CoupeClair · Contour `AccentTexte` #007A75 contre la façade #B7C7C9 : 2,98:1 (< 3:1) → `Picto` #044550 (6,10:1). Bords `Bouton` clairs #8DA3A6 : 2,44:1 sur Fond,
   2,65:1 sur Surface : valeur de PalClair (l.57), limite de la palette de l'appli, à signaler à Anand.
16. [mineure] IconesInc.fr.pfx l.38 · `ep` n'atteint pas les 13 reprises (Ico2C, EmblemeSvg, IcoSvg tracent à 1,5 : App.Formulas l.197, 262, 279) : le ⊗ « Nok » des pastilles,
   dessiné à 2 (l.202), sortira à 1,5. Correction : l'admettre, ou ajouter `i_nok` à IconesInc.

## Vérifié exact
- Totaux (chj_etages.json, 117 étages hors NA et TOUS) : 296 = 124 Ok + 121 Nok expirés + 29 Nok autre motif + 22 disparus ; 150 Nok ; 172 à traiter ; 63 étages avec fiche, 54 sans,
  dont 14 sans local existant compté (14 infobulles le disent). Les 63 cases recalculées une à une (10 disparu, 41 Nok, 12 Ok), chiffre et type identiques sur les deux captures.
- Étages triés : disparus 10 étages (EC/N00 9 sur 11, EBT/N00 4 sur 7, A/S-3 2 sur 19, puis 7 à 1 dont A/N08) ; Nok expirés 44 (13 sur 19, 11 sur 15, 6 sur 6, et 41) ; 296 sur 296 placées.
- Portage : BlocsDe (23 blocs, NA et TOUS exclus par RangEtage, ordre A, Add, AdG), GeoCoupe (n 23, P 37, R 35, H0 8, L0 −3, T0 15, X0 80), CoupeSvg avec sel = "" et SilhouetteSvg :
  tracés, formules et couleurs des deux thèmes identiques à App.Formulas l.239 et l.243 ; arrondis Python et Power Fx sans écart ici.
- Couleurs : hors en-tête (#2E5A60) et tournée, toutes dans PalSombre, PalClair, CoupeSvg ou SilhouetteSvg ; aucune couleur sombre visible en clair ; orange du corps réservé aux statuts.
- A/S-3 : 33 locaux, 19 fiches dans 7 locaux (008, 019, 020, 001, 018, 027, 015), 2 disparus, 13 Nok expirés, 4 Ok, 15 à traiter, toutes dans un local existant ; local 008 et ses 6 fiches.
- A/N00 : 68 lus dont 3 fiches de test, 37 RF, 3 locaux avec extincteur, noms tels qu'encodés ; CHJ/A/00/004/EXTIN01 : Mousse, Standard, Nok non expiré, Benor et cartouche inconnus,
  créée le 10/06/2026, modifiée le 09/12/2026.
- Tournée page 1 : en-tête (35 sur 68, 4 disparus dont 1 d'essai, 31 Nok, N06 et N05 toutes Ok), 11 lignes N08 à N01 (codes, locaux, types, motifs, N04/039 « Existe = Non »).
- Plans : CHN 68 PDF (A 30, B 12, S 9, D 8, C 7, E 2) ; bloc A +5 1, +4 6, +3 6, +2 2, +1 3, 00 6, −1 6 ; séries 17 et 13, mêmes numéros de vue ; CHJ 39 journaux AutoCAD.
- Sites : villes et locaux (1 436, 719, 1 009, 517, 1 420, 892, HDN aucun compté), dossiers connus ; CHJ 4 426 locaux, 67 RF sur 2 étages, 23 blocs de S-3 à N08. Heures : 12 h 30
  (chj_etages.json), 13 h 10 (chj_blocA, relevé 2), 00 h (MIHA_*, DONNEES_MAQUETTE l.5), chacune sur la bonne source.
- Règles : aucun « 0 » pour un vide ; aucun mot interdit (texte et attributs) ; aucun verdict ; verbes bien placés hors écarts 7 et 13 ; fiche d'essai nommée sur l'accueil et la feuille.
- Décisions 2, 3, 4, 5, 8, 10, 11 appliquées ; 1, 6, 7, 9 en partie. Budget de 300 points : non vérifiable sans YAML. Ligne « hors des locaux listés » : aucun des deux étages n'en a.
- IconesInc : 33 entrées, `;` et `;;`, guillemets doubles (Power Fx) et simples (SVG), EncodeUrl, Nb(ep), accent vide omis ; repli Ico2C puis IcoMetier (EmblemeSvg, IcoSvg), clés présentes
  dans v10 ; 13 reprises identiques au caractère près ; noms libres dans v10.
- Captures : aucun texte tronqué ni chevauchement ; texte ≥ 4,5:1 partout (minimum 5,20:1 en clair, 5,93:1 en sombre) ; barre Ok 3,75:1 ; bords `Bouton` sombres 3,44:1.
