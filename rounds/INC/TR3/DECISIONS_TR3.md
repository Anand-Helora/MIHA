# INC TR3 — Arbitrage des trois tables ECC et contenu de la proposition 3 (Claude, 12/12/2026, 15 h)

Sources : `T1_A_terrain.md`, `T1_B_donnees.md`, `T1_C_ux.md`. Pas de second tour : Anand a choisi « trois tables analysent, puis
Claude dessine ce qu'elles retiennent ». Les désaccords sont tranchés ci-dessous, sur preuve.

## Ce que les trois tables disent ensemble
- **H1 retenue** : la coupe est celle de l'appli (`BlocsDe`, `GeoCoupe`, `CoupeSvg` avec `sel = ""`, comme l'Environnement codé).
  Pour CHJ : 23 blocs, 12 rangs (S-3 à N08), cases de 37 × 35 (recalculé). Niveaux intermédiaires en demi-case (bloc N : aucune fiche).
- **H3 écartée pour la V1** : G.7 (PC uniquement), M.1 (une coche sur tablette ne s'enregistre nulle part). Question à Anand (I.6).
- **H4 obligatoire** : le module suit `gSombre` ; la coupe est dessinée aussi en thème clair, couleurs prises dans `PalClair`.
- **Fiche d'essai** : CHJ/A/08/09/EXTIN03 (disparu, valeurs « 123 », « 2028 », « 1950 », « test de commentaires ») est comptée et
  nommée partout (L.9, AVIS_SIPP l.65). Erreur de la proposition 2, signalée par CONTROLE_P2 l.38 et restée sans suite : corrigée.
- **Tournée** : l'A4 portrait est impossible (taille d'écran commune 1366 × 768, Scr_HistA4 l.534-539) ; feuille au gabarit HistA4.

## Désaccords tranchés
1. **Sélection : contour Chaud 2 px (C), et non turquoise (A, B).** Le code tranche : Scr_EnvCoupe (sortie du 12/12) met
   `BorderColor = gPal.Chaud`, épaisseur 2, sur la case choisie ; Scr_Coupe fait de même (cou_lblCase). A et B voulaient le turquoise
   parce que l'orange 2 px était le signe Nok de la P2 : ce signe disparaît (décision 2), le conflit avec.
2. **Un seul orange (C, H5).** Orange plein et ⊘ = au moins un disparu (10 étages). Fiches à traiter sans disparu = chiffre en encre
   dans un contour `AccentTexte` 1 px, le signe « des données » de la coupe Env (41 étages). « Ok » en `Encre2` (12). Le chiffre seul
   distingue Nok et Ok sans la couleur. Les accents des icônes du corps passent en `Picto` ; l'orange du fil (cote, G.1) reste.
3. **Aucune fiche = façade nue, sans hachure (C, B).** La coupe Env codée laisse la façade nue (« sans couleur : aucun flux ») et
   l'appli n'a aucun motif de hachure (B). La légende le dit ; l'infobulle distingue « aucune fiche » de « aucun local existant compté »
   (14 étages sur 54, A). La décision 9 de TR2 (hachures) ne vaut plus que hors coupe (tuiles sans fiche).
4. **Feuille de tournée qui revient (A, H5), sans process inventé.** MIHA imprime des cases vides, n'écrit rien : en-tête « Tournée
   faite le … par … », colonne « Vu sur place » (case) et « Remarque » (ligne vide). Pas de « présent / absent / remplacé » : qui
   reporte la feuille dans SharePoint reste une question à Anand. Lignes-titres par étage, Ok compris (« N06 · 3 fiches, toutes Ok ») ;
   « Type · sous-catégorie » ; fiche d'essai marquée « valeurs d'essai : voir sur place si l'appareil existe ».
5. **Étage sans onglets (H2), version plate de C, sous le budget de B.** Une galerie des locaux (RF, produits dangereux, RX, résumé
   des extincteurs en texte : « ⊘ 2 · 2 Nok · 2 Ok »), filtre par défaut « Avec un extincteur » ; le panneau montre le local et ses
   extincteurs, puis la fiche d'un extincteur avec retour au local. Pas de liste imbriquée (×25 points, B). Budget : 300 points, à
   compter sur le YAML ; estimation de B 306 à 337 avant coupe : galerie du panneau, sans sélecteur d'étage. Ligne « n extincteurs
   hors des locaux listés » quand l'étage en a (bloc A : N04/039, N07/086, S-1/058).
6. **Choix du site sur Scr_Site (C, H6)** : CHJ en grande tuile avec sa silhouette (`SilhouetteSvg`) ; « Sans fiche d'extincteur ·
   7 sites » en liste latérale ; panneau limité à ce qui n'est nulle part ailleurs (hydrants, centrales, produits dangereux et RX).
   Contre le faux calme (A) : la liste latérale porte « état inconnu » en titre, pas en note.
7. **Fraîcheur par source (B)** : extincteurs « lus le 12/12/2026 à 12 h 30 » (coupe, accueil : chj_etages.json) ou « à 13 h 10 »
   (étage, tournée : bloc A) ; totaux de locaux et RF « comptés le 12/12/2026 à 00 h ». État « non lu » sur l'accueil, avec un cadre
   neutre (contour `Bouton`, icône Alerte) : l'orange n'y est pas (A).
8. **Clic sur la coupe = choisir (C)** : le panneau résume l'étage choisi (A/S-3 : 2 disparus, 13 Nok expirés, 4 Ok sur 19 fiches ;
   7 locaux sur 33 avec un extincteur), « Ouvrir l'étage », deux tournées nommées avec leur nombre (« cet étage · 15 », « bloc A · 35 »).
   Les « Étages triés » restent dessous (seule réponse en 10 s, C) et font la même chose.
9. **Signes de l'appli (C)** : sélection de ligne = fond `Actif` et barre 3 px ; anneau `Focus` 2 px pour le seul focus ; bords
   `Bouton` #5E7C7F ; désactivé = `Inactif`, jamais des tirets ; échelle C.3 (24, 18, 15, 13, 11) ; icônes en 16, 20 et 32 px ;
   « disparu » dessiné en 4 tirets épais, lisible à 13 px ; pas d'icône d'agent dans les listes (le mot suffit) ; une icône par ensemble.
10. **Plans** : CHN rangé par étage lu dans le nom du fichier (bloc A : 30 PDF, 7 étages : +5 1, +4 6, +3 6, +2 2, +1 3, 00 6, -1 6 ;
    correspondance avec les étages des BU non vérifiée) ; CHJ allégé (un cadre, exemples de noms en texte).
11. **Icônes dans l'appli (B)** : `IcoInc(cle; trait; accent; ep)` avec épaisseur, tracé d'accent omis s'il est vide, repli sur Ico2C,
    EmblemeSvg et IcoSvg pour les reprises (comme IcoMetier) ; couleurs dans gPal.

## Écarté ou reporté
- « Aller à » qui accepte le code d'un extincteur (A) : change la fonction `Cible` de toute l'appli ; noté pour Anand, non dessiné.
- Export CSV de la liste à traiter (C) : bouton dessiné sur la tournée, export non spécifié (AVIS_SIPP l.54).
- Carte d'identité du site (A) : l'écran existe (Scr_Coupe l.751) ; lien vers lui, pas de planche.

## Planches de la proposition 3 (page « Proposition 3 » du même canevas)
P3_Main (choix du site), P3_MainNonLu, P3_Coupe (sombre), P3_CoupeClair, P3_Etage (A/S-3, local 008), P3_EtageFiche (A/N00,
fiche CHJ/A/00/004/EXTIN01), P3_Tournee (1366 × 768, page 1, bloc A), P3_PlansCHJ, P3_PlansCHN, P3_Icones.

## Questions pour Anand (s'ajoutent à celles de TR2)
1. Tablette sur le terrain : une seconde appli, ou jamais (I.6) ?
2. Qui reporte la feuille de tournée dans SharePoint, et dans quel délai ?
3. « Aller à » : accepter le code d'un extincteur, dans toute l'appli ?

## Contrôle distinct (CONTROLE_P3.md) : accepté avec corrections, appliquées le 12/12/2026 vers 15 h 20
- Chiffres, portage de BlocsDe, GeoCoupe, CoupeSvg et SilhouetteSvg, heures par source : vérifiés exacts.
- **Décision 1 amendée** : l'étage choisi est un cadre Encre de 2 px dans la case. Le contour Chaud de l'appli serait invisible sur une
  case orange (1,00:1) et sous 3:1 contre la façade ; l'orange reste aux seuls statuts. À signaler pour la coupe Env (même cas avec B2).
- Fiche d'essai nommée sur la coupe : « Disparus · 22, dont 1 d'essai », « 172 à traiter …, dont 1 aux valeurs d'essai », case A/N08
  marquée « * » et légendée avec son code.
- Accueil : titre « État inconnu · 7 sites » ; ligne Plans retirée du panneau (redite) ; non lu sans couleur Alerte (trop proche de Chaud).
- Échelle C.3 : 13 px au lieu de 12 (11 px pour la bande) ; icônes en 16, 20 et 32 ; « disparu » à 13 px dans les cases (31 × 33, décalées de 1 px).
- En-tête : indice de recherche de l'appli (« A +1, CHN reva, CHJ/A/N00/013 ») ; séparateurs RGBA(255, 255, 255, 0,35) ; « Vert sombre » en clair.
- Contour des cases en clair : Picto #044550 (AccentTexte à 2,98:1 contre la façade claire).
- CHN marqué V2 (liste lue par un flux), PDF triés par numéro de vue ; tournée aux couleurs de Scr_HistA4 ; sous-catégorie dans le panneau
  du local ; « 2 fiches de test connues » ; photos « présence non relevée » ; date complète des totaux de nuit ; `i_nok` recopiée dans IconesInc.
- Restent pour Anand : bords `Bouton` du thème clair (#8DA3A6) à 2,44:1 et 2,65:1, sous 3:1 (valeur de PalClair) ; nombre de pages de la
  tournée et budget en points, à mesurer dans Studio.

## Demandes d'Anand du 12/12/2026 à 17 h 21 et 17 h 26
- Emblème du menu : une flamme (même format que Emblemes ; à coller : clé « incendie », d et a de `i_flamme`).
- Un clic sur le menu ouvre un accueil : quatre couches avec une icône animée chacune (extincteur, plan, hydrant, détecteur de fumée),
  au format des pictogrammes PO1 à PO7 (48 × 48, tracé qui se dessine, prefers-reduced-motion), plus une boucle discrète.
  Chaque tuile dit son état réel ; hydrants et détection disent qu'ils n'ont pas de donnée. Les locaux restent en bandeau (décision M).
- « Hydrant » = la lance à incendie (dévidoir mural et sa lance), pas la borne : icône fixe et icône animée redessinées ; l'icône
  « dévidoir » séparée est retirée (un objet, une icône).
- Fichiers : maquette/inc/anime.py, icones/PictosInc.fr.pfx (4 data URI par thème, vérifiées en image), icones/anime/*.svg. Non collé dans Studio.
