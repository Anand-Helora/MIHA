# T16 — Arbitrage après deux tours de table (9 décembre 2026, 16 h 35)

Sources : `A/PROPOSITION.md`, `A/CONFRONTATION.md`, `B/PROPOSITION.md`, `B/CONFRONTATION.md`. Les deux essais finissent par
« Résultat : OK ». Aucun défaut bloquant d'un côté ni de l'autre.

## Décisions
1. **Onglet Journal** : supprimé (6 à 10 contrôles selon A/B ; reprendre la liste de A, plus complète), `locVue` disparaît,
   « Fiche · n sur m renseignés » devient un titre simple à la même place, « Réécrire le journal » ne bouge pas.
2. **Géométrie de la colonne de droite** : base A avec la correction de B. Plan 1032, 202, 302 × 192 ; lien PDF et
   séparateur comme A ; palettes 302 × 96 à y 440, 544, 648 (fin 744). Résumé de chaque palette : hauteur portée à 64 px
   (B : 3 lignes de taille 11 demandent 58 à 62 px), remonté en conséquence ; vérifier que les palettes Influences et
   Éléments gardent leurs textes actuels entiers. Icône et titre décalés comme dans v7 (A : 5 px, pas 9).
3. **Résumé de la palette Historique** (le projet et le contexte, chacun là où il est vrai), texte de A :
   - ligne 1 : « 14 changements · projet 000001 » (sans projet : « 14 changements · sans projet ») ;
   - ligne 2 : « 18/11/2026 · Anand Reckem » (nom coupé proprement s'il est trop long, jamais le contexte chassé) ;
   - ligne 3 : contexte du dernier changement (demande Heloise, sinon catégorie du motif ; motif « Autre » : garder la
     précision saisie).
   - Les cas « Lecture de l'historique… » (pendant `gCharge`, pas d'alerte pendant une lecture normale : défaut de B relevé
     par A), « Aucun changement enregistré », « Historique non lu… » et « incomplet : Heloise V2 non lu » (couleur chaude).
   - Le titre reste « Historique du local » (pas de compte dans le titre).
4. **colHist** : préparation de B (18 colonnes, triée, identique dans les 3 copies) plus `Id` et `An` de A. Les
   changements d'utilisation faits dans MIHA (nom, service) restent dans la rubrique **Identité** ; la rubrique « Nom et
   service Heloise » ne contient que les lignes Heloise V2. Valeurs Heloise remplacées par « vide » morceau par morceau,
   demande non répétée entre motif et référence.
5. **Page Scr_Historique** : gabarit A (copie de Scr_Elements, rubriques au dessin exact avec icône, compte et barre,
   en-têtes de colonnes), synthèse en 5 cases de B (sans texte coupé : la case « Dernier changement » de B débordait),
   compteur de lignes, avertissements « lecture incomplète » et « journal en attente ». Vue filtrée de B (numéro, fin de
   frise, largeur d'Avant calculés dans la vue), variable unique `gHistF`. Bouton Imprimer à la place de « Listing A4 »
   (x 1178).
6. **Filtres** : rubrique, source (MIHA, Heloise V2), période. Période : les années (A) — plus parlantes à l'impression —
   avec « Toutes » ; pas de puces qui débordent : au-delà de ce qui tient, une liste déroulante ou un défilement visible.
7. **Fiche A4 Scr_HistA4** : en-tête d'identification de A (type de local, auteurs, filtres en clair), tableau et pied de B
   (lignes de 36 px, 12 par page, N° continu), pied daté de la lecture (`gFicheQuand`), « sans valeur contractuelle » si
   les autres fiches l'ont. Pas de signature ajoutée (les autres fiches ne l'ont pas).
8. **Icônes** : `x_historique` (A), `x_imprimer` (B) sur les deux boutons Imprimer de T16. Les icônes vides existantes
   (`IcoSvg("rapports")` sur Scr_Elements, `IcoSvg("pdf")` sur Scr_Bordereau) : les remplacer par `x_imprimer` (correction
   d'un défaut visible, sans autre changement).
9. **Correctifs annexes** : IfError de la lecture d'étage de Scr_Local (3 copies, identique chez A et B) ; « N… » pour
   « Non » corrigé partout, Scr_Etage compris, avec la règle de B.
10. **Garde** : le logo est déjà décalé de 5 px à gauche dans `tools/miha_t12.py` (x0 = cx - 39), fait par l'architecte.

## Question laissée à Anand
Projet au moment du changement : il faudrait une colonne Projet dans le journal (accord d'Anand). Pour l'instant, la palette
montre le projet **actuel** du local.

## Mise en place Studio (9 décembre 2026, 17 h 05 - 17 h 35)
- Source « MIHA - Journal des locaux » actualisée (colonne Projet).
- App.Formulas : logo (remplacement), 3 icônes dans Icones2C (remplacement), HistRubriques et CoupeTexte collés en fin.
- Remplacements : Scr_Etage AvantW (6), Scr_Relire Projet (2), Scr_Utilisation Projet (2), Scr_Elements et Scr_Bordereau icône Imprimer (1 + 1).
- Collés depuis v8 : Scr_HistA4 (sha 2f65df1175b0112c), Scr_Historique (3114ec6a3fd235d6), Scr_Local (a6204240702c55ca, ancien supprimé).
- Non reporté : PaddingRight = 0 de eta_lblHistAvant (sans effet visible : la largeur a déjà 10 % + 6 px de marge).
- Vérificateur : 48 avertissements de délégation, aucune erreur. Enregistré, non publié.
- Aperçu : logo décalé ; fiche 001 sans onglet Journal, 3 palettes, résumé « 28 changements · 000001 / 09/12/2026 · RECKEM Anand / phase de test » ;
  page Historique (synthèse, filtres, frise, projet par ligne) ; filtre 2025 -> 4 lignes ; fiche A4 « 4 changements sur 28 … filtres : année 2025 », page 1/1.
- Non testé : écriture réelle d'une ligne de journal avec Projet (pas d'écriture de test faite) ; impression papier (Print()).

## Corrections après le test et publication (9 décembre 2026, 18 h 10 - 18 h 30, demande d'Anand)
- Résumé de la palette calculé une fois en fin de lecture de la fiche (gHistResume {k, t}), dans les 3 copies et dans le chemin rapide
  du cache ; le libellé et l'AccessibleLabel ne font plus d'appel à LargeurTexte. Générateur : tools/miha_t16.py (resume_unique, rounds/T16/F/fix_resume.json).
- Message « n changement(s) écrit(s)… » effacé quand on quitte la fiche par une des trois palettes (Set(gMsg, "")).
- Mesures : dans l'aperçu Studio (après une journée de collages), étage 13 à 43 s de blocage, fiche 6 à 13 s : Studio lui-même, la lecture
  d'étage en cache bloquait autant. Dans l'appli publiée : étage lu en 856 ms, première fiche prête en ~5 s, écriture + retour à la fiche ~4-5 s.
- Publiée le 9/12/2026 à 18:24 (demande d'Anand, 18:06). Vérificateur : 48 avertissements de délégation, aucune erreur.
