# INC TR4 — Contrôle indépendant de la proposition 5 (12/12/2026)
Lu : DECISIONS_TR4, CONSIGNE (Règles), T1_A, T1_B, T1_C ; 14 captures P5 (zones agrandies), `P5_*.dc.html`, `gen_inc5.py` (« l. » sans fichier), gen_inc4, gen_inc3, anime.py,
PictosInc.fr.pfx ; DONNEES, DONNEES_MAQUETTE, les 3 JSON, n_commun l.92-101, DONNEES_REELLES l.88-104 ; v10 App.Formulas, Scr_Pole, Scr_Site, Scr_HistA4. Recalculs python3 dans /tmp, supprimés.

## Verdict : accepté avec corrections
Tous les chiffres recalculés sont exacts. Sur les 14 décisions, 10 sont appliquées et 4 en partie. Restent 5 écarts majeurs, tous de texte ou d'état, sans reprise de mise en page :
une panne encore lue comme un fait (PoleNonLu, accueil), « 0 » dans 56 infobulles, un filtre qui reprend une inférence et tait la fiche d'essai, « aucune à vérifier » sur la feuille.

## Chiffres recalculés : exacts
- Coupe : 117 étages, 63 cases (10 ?, 41 X, 12 V, priorité ? puis X), 54 façades nues ; nombres des ? : EC/N00 9, EBT/N00 4, A/S-3 2, sept fois 1, somme 22 ; étoile sur A/N08 seule,
  cadre sur A/S-3 seul ; mêmes résultats en clair. 296 = 22 + 121 + 29 + 124 ; 150 = 121 + 29 ; 172 = 22 + 150 ; fiches dans 11 blocs sur 23 ; 10 étages avec un disparu.
- A/S-3 : 19 = 2 + 13 + 4, 15 à vérifier, 7 locaux sur 33 ; les 7 lignes (ordre, noms, comptes) et les 6 fiches du local 008 = chj_blocA. EtageFiche : 68 locaux, 3 de test, RF 37, EXTIN01 exact.
- « Modifiées … · 2 » : 2 fiches modifiées après juin (EXTIN03 d'essai le 20/10, A/00/004/EXTIN01 le 09/12) ; 3 après le 10/06 (DONNEES_MAQUETTE l.77).
- Sites : blocs et étendues = n_commun ; locaux CHJ 4 426, CHN 1 436, CON 1 420, CHL 1 009, KEN 892, CHW 719, CHT 517 (5 993 hors CHJ), HDN aucun. Pôles : 8, 11, 6, 3, 3, 16, 55, 1 = 103 ;
  sites avec blocs : 8 (tous), 6, 5, 2, 2, aucun pour PO6, PO7, HEL (DONNEES_REELLES l.100-104). Accueil : 67 RF = 36 (A/N00) + 31 (D/N01).
- Feuille : 35 lignes (4 disparus, 31 Nok) ; page 1 = lignes 01 à 06, codes, locaux, types, statuts encodés exacts ; comptes N08 3/2/1, N07 5/2/3, N06 3/0/3, N05 4/0/4, N04 3/2/1 (fiches, à vérifier, Ok) ;
  5 pages (6, 8, 8, 10, 3 lignes) avec la géométrie de l.349-367, d'où « page 1 sur 5 ».
- Plans CHN : 68 = 30 + 12 + 9 + 8 + 7 + 2 ; bloc A par étage 1, 6, 6, 2, 3, 6, 6 ; les 6 PDF de +4 et leurs tailles ; bloc S en 4 dossiers d'étage.

## Contrôles sans écart
- « conforme », « état actuel », « à jour », « à traiter », « rien à vérifier », « lisible par une IA » : absents des textes et attributs des 14 HTML ; « Nok » seulement en statut encodé (EtageFiche, feuille).
- Contrastes : chiffre et glyphe des cases ? 7,53:1 (sombre), 5,54:1 (clair) ; axes en gras 14,89:1 et 13,88:1 ; « État inconnu » 13,1:1 (tuile) et 14,89:1 (ligne) ; feuille : encre et bord des cases 15,52:1, gris 6,42:1.
- Aucun « infinite » dans les pages P5 ni dans les 8 data URI ; après la boucle, retour au dessin complet (remplissage backwards, opacités de « réduire les animations »).

## Écarts, du plus grave au moins grave
- [majeure] P5_PoleNonLu · sous la bande « Extincteurs non lus », le panneau affirme « Seul CHJ a des fiches ; ailleurs, l'état est inconnu : aucune fiche n'est encodée » : une panne lue comme un fait,
  sur la planche ajoutée pour la décision 4 · l.199-200 (même texte en mode ext et nonlu), capture, panneau droit y 208-282 · en mode nonlu, un texte qui n'affirme rien des fiches.
- [majeure] P5_Accueil · décision 4 absente de l'accueil : ni planche ni branche « non lu » dans p_accueil (l.274-296), alors que la note p5_spec0 du canevas l'annonce · tuile Extincteurs
  « non lus », sans 296, 22, 150, 124, avec Réessayer (planche P5_AccueilNonLu).
- [majeure] P5_Coupe, P5_CoupeClair · « 0 » pour un vide dans 56 infobulles sur 63 (title et nom accessible), là où la légende envoie pour le détail : A/N05 « 4 fiches, 0 à vérifier · 0 disparus ·
  0 en défaut, dont 0 expiré · 4 Ok » · l.71-74 · n'écrire que les parties non vides (« 4 fiches, toutes Ok »), ou « aucun disparu ».
- [majeure] P5_Coupe, P5_CoupeClair · « Modifiées après le relevé de juin · 2 » (texte de la décision 8) : « relevé de juin » est l'inférence que DONNEES_MAQUETTE l.76 remplace par « fiches créées
  le 10/06/2026 », contraire à la bande du même écran ; l'une des 2 est CHJ/A/08/09/EXTIN03, non nommée · l.123, l.516 · « Modifiées après juin 2026 · 2, dont 1 d'essai ».
- [majeure] P5_Tournee · « aucune à vérifier » (N06, N05) redit le « rien à vérifier » retiré par la décision 9 ; l'assertion de l.473 ne cherche que la forme exacte · l.384, capture y 437 et 463 ·
  « 3 fiches, toutes Ok à l'encodage, non imprimées (portée : à vérifier) ».
- [mineure] P5_Coupe, P5_CoupeClair · glyphe ? de 15 px dans les 10 cases et la légende (11 svg par planche), hors 16, 20, 32 (décision 14) · l.79, l.110 · 16 px : 16 + 1 + 8 tiennent dans 27 px utiles.
- [mineure] P5_Tournee · cases de défaut de 20 px au lieu de 22 (décision 9) ; identifiant en 17 px, hors 24, 18, 15, 13, 11 ; « introuvable » touche le trait de 2 px du cadre « Une seule case »
  (capture x 808-870, y 215-232) · l.378, l.440, COLS l.348 · 22 px, 18 px, colonne élargie.
- [mineure] P5_Tournee · mots des cases « présent, défaut, introuvable », autres que ceux de la décision 1 (« Ok », « en défaut », « disparu ») · l.408 · à arbitrer et à noter dans DECISIONS.
- [mineure] P5_Site · tuile CHJ « ? 22 » sans « dont 1 d'essai », alors que l'accueil, la coupe et la feuille nomment la fiche d'essai · l.236-238 · « 22, dont 1 d'essai ».
- [mineure] P5_Site, P5_SiteNonLu · le nom accessible des tuiles omet la ligne d'état (« État inconnu · aucune fiche lue », nombres de CHJ, « non lus ») · l.242 · y ajouter le texte de `bas`.
- [mineure] P5_SiteNonLu · « extincteurs non lus : rien n'est compté », alors que les tuiles montrent les locaux comptés ; « compté » est le verbe du flux de nuit · l.253 · « aucun chiffre d'extincteur ».
- [mineure] P5_Site, P5_SiteNonLu · les 7 tuiles sans fiche (et les 8 en non lu) mènent à la coupe de CHJ et à ses chiffres lus · l.234, l.241 · lien vide, ou coupe sans fiche.
- [mineure] P5_Coupe, P5_Etage · « cet étage · 15 » et « bloc A, toutes les fiches · 68 » ouvrent la feuille « à vérifier · 35 » ; ces portées (identifiant, pages) ne sont ni dessinées ni décrites · l.140-141 · une note par portée.
- [mineure] PictosInc, P5_Accueil, P5_Pole · la boucle dure de 3,9 à 5,6 s, mais le mouvement finit 5,2 à 6,9 s après l'ouverture (tracé de 1,3 s compris ; hydrant j2, j3 : 8 × 0,7 s, nombre calculé
  sur 0,6 s) ; WCAG 2.2.2 compte tout le mouvement · anime.py l.56, l.82 · n = (5 s − début de la boucle) // durée réelle, et revoir « bougent environ 5 secondes » (l.292).
- [mineure] P5_PolePlans · « Les dossiers « 09 - Evacuation » » : celui de CHW s'appelle « 06 - Evacuation » · l.199, DONNEES_MAQUETTE l.63 · « Les dossiers Évacuation ».
- [mineure] P5_Pole, P5_Site · décision 5 : gCouche et l'alerte « Code … commun à n sites » ne sont ni dessinées ni notées ; la tuile P5 n'a plus la ligne de Scr_Site l.122 qui porte l'alerte
  · l.242-248 · note de spécification (aucun code partagé au pôle 1 : rien à dessiner).

## Décisions
1. Appliquée : ?, X, V sur la coupe, l'accueil, le site, l'étage (pastilles, filtre, colonne, panneau), la fiche et la feuille ; « Nok » seulement comme statut encodé.
2. Appliquée : 172, 15, 35 « à vérifier » ; « à traiter » absent ; panneau « 13 en défaut, dont 13 expirés », formule générale (l.134) ; zéros des infobulles à corriger.
3. Appliquée : « État inconnu · aucune fiche lue » en Encre semi-gras, sans orange ni ?, locaux sur les tuiles, « 1 site sur 103 », « 11 blocs sur 23 » au titre et en légende.
4. En partie : pôle et site non lus, sans orange, avec Réessayer ; accueil non dessiné et panneau de PoleNonLu qui affirme (écarts 1 et 2).
5. En partie : « aucun bloc encodé : pas de coupe » (PO6, PO7, HEL) et « n avec blocs encodés » = Scr_Pole l.118 ; gCouche et alerte absentes ; budget non vérifié.
6. Appliquée : nombre de disparus dans les 10 cases ?, X et V sans nombre ; EC/N00 « 9 » ne ressemble plus à A/N08 « 1 * ».
7. Appliquée : cadre Encre 2 px, S-3 et A en gras 13 px (A souligné), légende sur une case X, lien « Montrer les 10 étages avec un disparu » sous les nombres.
8. Appliquée, libellé à corriger (écart 4).
9. En partie : statut en mots, défauts à cocher, deux lignes « trouvé », identifiant, page 1 sur 5 en haut et en bas, Par, Visa, « Scan à remettre à » vide, règle d'erreur, en-tête du 10/06 ; écarts 5, 7, 8.
10. Appliquée : « Ouvrir le dossier du bloc A », « Ouvrir le dossier du site », zip fait par SharePoint, aucun « Télécharger l'étage ».
11. Appliquée : note p5_spec2 (hors MIHA, AI Builder dans un flux, accord d'Anand) ; relecture par le filtre de la décision 8.
12. Appliquée : « 67 locaux RF sur 2 étages, dont 2 fiches de test connues », « à ajouter à HEL-Hydrants (proposé) », « 150 en défaut ».
13. Appliquée : boucle finie, arrêt sur le dessin complet ; durée totale au-delà de 5 s (écart 14, en comptant les écarts dans l'ordre). PictosInc de 2 990 à 3 255 octets décodés, report déjà décidé.
14. En partie : mini-cases et glyphes de la feuille en 16 et 20, pictos et icône animée du panneau Pôle en 48, emblème en 20 ; glyphe ? des cases en 15.

## Non vérifié
- Rendu Studio (Size × 4/3, infobulle au clavier), budget en points (décision 5), taille imprimée des cases et lecture d'un scan : aucune source ici.
- Titres de 28 px des planches Pôle et Site (Size 21 de Scr_Pole) : hors échelle si C.3 est en pixels (question 3 à Anand), non compté. En-tête hérité (14, 19 px ; icônes 22, 26) et illustrations de 128 px hors compte.
