# INC TR2 — Contrôle de traçabilité de la proposition 2 (contrôleur indépendant, 12/12/2026)

**Verdict : accepté avec corrections.** Les chiffres de fond sont exacts. Restent 20 écarts de texte, de source ou de décision, à corriger avant de montrer les planches à Anand.

## Recalculé avec Python et exact (chj_etages.json, chj_blocA_extincteurs.json, chn_plans.json)
- Coupe : 296 = 124 Ok + 121 Nok expirés + 29 Nok autre motif + 22 disparus ; 172 à traiter ; 63 cases dont le chiffre vaut disparus + Nok ; 10 à fond orange, 41 à contour 2 px, 12 « Ok » en gris ; 54 hachures sur 117 étages ; positions et 23 blocs dans l'ordre Sort(Bloc) ; locaux des info-bulles.
- Panneau : Disparus, 10 étages (EC/N00 9 sur 11, EBT/N00 4 sur 7, A/S-3 2 sur 19, 7 étages à 1) ; Nok expirés, 44 étages (A/S-3 13, C/S-1 11, CU/S-1 6, 41 autres).
- A/S-3 : 19 fiches, ordre disparus › Nok expirés › Ok, puis local › code ; codes, locaux, types et sous-catégories ; 6 extincteurs au local 008 ; filtres 2/13/4 ; fiche EXTIN03 exacts.
- Tournée bloc A : 35 lignes (4 disparus, 31 Nok, 33 Ok non imprimés, 12 étages) ; tri étage › local › code ; 35 codes complets ; 2 locaux « Existe = Non » (N04/039, S-1/058 ; le 3e, N07/086, ne porte qu'un Ok) ; le tableau tient sur l'A4 (rendu Chrome : 1 054 px, pied à 1 064 px).
- A/N00 : 68 locaux, 37 avec RF, 3 avec extincteur ; noms 003 à 014 ; fiche 004 exacts. Choix du site : 4 426 locaux, 67 RF (36 + 31, 2 étages), nombre de locaux des 6 autres sites exacts. CHN : 68 PDF (A 30, B 12, S 9, D 8, C 7, E 2), séries 17 et 13, noms et tailles des 12 PDF affichés exacts.
- Aucune occurrence de « conforme », « état actuel », « à jour » ni « relevé de juin » ; aucun « 0 » pour un vide ; aucun nom de personne.

## Écarts à corriger (planche · texte fautif → valeur juste · source)
1. Choix du site, Coupe, Étage (bandeau) · « 294 fiches sur 296 jamais modifiées depuis » (le 10/06) → « 293 fiches sur 296 » (1 modifiée le 11/06, 1 le 20/10, 1 le 09/12) · DONNEES_MAQUETTE l.77.
2. Tournée · CHJ/A/02/01/EXTIN01 et CHJ/A/-2/01/EXTIN01, « Nok · expiré » → « Nok · expiré, percuté » (motif() masque l'état Percuté dès qu'une fiche est expirée) · chj_blocA_extincteurs.json.
3. Tournée · CHJ/A/-2/24/EXTIN06, « Nok · motif non renseigné » → « Nok · aucun motif visible » · DONNEES.md l.21, DONNEES_MAQUETTE l.79.
4. Locaux (bandeau) · « lus dans HEL-ISE le 12/12/2026 à 12 h 20 » : 12 h 20 est la fin du relevé de DONNEES.md ; le détail de A/N00 a été lu entre 12 h 15 et 12 h 45, les noms à 13 h 05 → « lus le 12/12/2026 » · DONNEES_MAQUETTE l.1 et l.11.
5. Plans CHN (bandeau et panneau) · « lus le 12/12/2026 à 12 h 40 » → « lus le 12/12/2026 » (aucune heure dans la source) · chn_plans.json, champ « source ».
6. Choix du site · villes Boussu, Lobbes, Tubize, Mons (CON et KEN), et « PO1 · 8 sites » : absentes des sources autorisées, qui ne donnent que La Louvière et Nivelles → les sourcer ou les retirer · DONNEES_MAQUETTE l.23 et l.81.
7. Choix du site (panneau direction) · « produits dangereux, RX : aucune donnée réelle » → « aucun « Oui » hors fiches de test » (le Non/Non du Compacteur 1 reste à confirmer) · décision 4, DONNEES_MAQUETTE l.12-15.
8. Choix du site (tuile CHJ) · « dossier sans plan » → « dossier sans plan, constaté le 12/12/2026 hors MIHA » ; Locaux · « (constaté le 12/12/2026) » → ajouter « hors MIHA » · décision 5.
9. Plans CHJ (V1) · « contient 39 fichiers » : un nombre en V1 alors que MIHA ne lit pas le dossier (note p2_spec3 : « aucun nombre affiché ») → « seulement des journaux AutoCAD », sans nombre · décision 5.
10. Locaux (titre) · « 68 locaux existants, dont 3 fiches de test » → ajouter « (1 sans ligne d'étage) » · décision 4.
11. Coupe, Étage, Plans CHJ · 58 encadrés en tirets (54 cases sans fiche et l'exemple de la légende, 2 cadres photo, la section V1) → hachures sans tirets · décision 9.
12. Étage · cadres « Photo » et « Photo Benor » hachurés : les photos n'ont pas été lues, la hachure affirme une absence → « photo non lue » en texte gris · DONNEES_MAQUETTE l.22.
13. Coupe (sous-titre) · « cliquez une case : l'étage s'affiche à droite » contredit le panneau (« Un clic ouvre l'étage ») et le lien vers l'écran Étage → « cliquez une case pour ouvrir l'étage » · décisions 1 et 6.
14. Étage et Locaux · l'onglet Locaux de A/S-3 mène à A/N00, et l'onglet Extincteurs de A/N00 (« 4 fiches ») mène à A/S-3 (19 fiches) : changer d'onglet change d'étage → lien neutre, et le dire dans la note du canevas · décision 6.
15. Plans CHJ, Plans CHN, Tournée · « première version : … », « deuxième version : … », « Lignes par page à mesurer dans Studio » → à déplacer dans les notes du canevas · décision 10.
16. Tournée (pied) · « Constats à reporter dans SharePoint, hors MIHA » : écriture suggérée → retirer.
17. Tournée · « Page 1 sur 1 » : le nombre de pages n'est pas établi (lignes par page à mesurer ; Scr_HistA4 en met 9) → « Page 1 » · décision 7.
18. Listes · « au-delà de l'état d'aujourd'hui » (équivaut à « état actuel ») → « au-delà des données lues le 12/12/2026 » ; P1 « 295 dates vides sur 296 » → « 295 fiches sur 296 sans aucune date » · DONNEES.md l.27.
19. Onglets · Locaux et Plans sans unité ; Plans CHN : « Extincteurs » sans unité alors que CHN n'a aucune fiche → « aucune fiche » en gris · décision 10.
20. Coupe non lue · « dernière tentative à 13 h 10 » : la lecture de 13 h 10 a réussi, c'est une heure de scénario → la présenter comme exemple dans la note du canevas.

## Remarques (pas de correction obligatoire)
- Coupe (décision 8) : la carte cite prévention, sécurité et signalisation ; à CHJ, les responsables de site (2) et le responsable maintenance sont aussi renseignés (DONNEES_MAQUETTE l.81-82). Confirmer que cette minimisation est voulue.
- Choix du site (panneau direction) : Péronnes et Régie sont au Pôle 5, hors PO1 ; préciser « (Pôle 5) ».
- Tournée : CHJ/A/08/09/EXTIN03 (disparu, modifiée le 20/10/2026) porte des valeurs d'essai (DONNEES.md l.27-28), et rien ne le signale.
- Coupe : « 54 sur 117 » suit la décision 1 ; DONNEES_MAQUETTE donne 56 sur 119, en comptant les lignes NA et TOUS.
