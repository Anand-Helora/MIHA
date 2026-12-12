# TR1 / P1 — Équipe A (métier) : le responsable SIPP sur la maquette incendie en lecture seule
Cadre : DECISIONS M.1, M.2, H.2. Chiffres : `DONNEES.md`, `DONNEES_MAQUETTE.md` (12/12/2026). **R** = réglementaire (source de
`AVIS_SIPP.md`) ; **BP** = bonne pratique ou règle interne, à valider par le SIPP et Anand. Aucun seuil, aucun nom de personne.

## 1. Écrans, par ordre d'importance pour le SIPP
**E1 Coupe du site, vue incendie** — où manque-t-il des moyens, où sont les défauts, qu'est-ce qui n'a jamais été relevé ?
- En premier : bandeau « Extincteurs : état au relevé de juin 2026 » ; par étage, nombre de disparus, de Nok, d'Ok ; cases grises
  « non relevé » (CHJ : blocs F, G, H, M, N, P, S, T, V, ZL ; 56 étages sur 119) ; « 63 étages sur 119 avec un extincteur relevé ».
- Un clic : couche Locaux RF (A/N00 36, D/N01 31), couche Plans, carte d'identité (H.9), impression et export de la liste à traiter (BP).
**E2 Étage** — que faut-il retrouver ou remplacer ici, et dans quel local ?
- En premier : liste « à traiter » : disparus, puis Nok groupés par motif, puis Ok ; local de chaque extincteur.
- Un clic : locaux de l'étage (RF, produits dangereux, RX : colonnes toujours présentes, M.2) ; plans de l'étage s'ils sont identifiables.
**E3 Fiche extincteur / fiche local** — que dit exactement la fiche, et de quand date-t-elle ?
- Extincteur : code, local, type, sous-catégorie, statut et motif, Benor, cartouche, photos, « fiche modifiée le … ».
  Local : nom, RF et date de saisie, produits dangereux, RX, extincteurs du local. Un clic : photo en grand, commentaire.
**E4 Plans d'évacuation du site** — le plan existe-t-il, et où l'ouvrir ?
- En premier : liste par bloc (CHN : A 30, B 12, C 7, D 8, S 9, E 2), nom du fichier tel quel. Un clic : le PDF dans SharePoint.
**E5 Choix du site, ligne de couverture par site** — lecture direction (§ 5) ; le tableau de bord reste « plus tard » (H.3).

## 2. Les six couches : donnée présente / donnée absente
- **Extincteurs.** Présente (CHJ, 296) : statut et motif, « état au relevé de juin 2026 » ; types « Inconnu » (22) et « À vérifier »
  (18) tels qu'encodés ; état physique des 22 disparus masqué (« Valide » = valeur par défaut). Absente : « non relevé » gris
  (autres sites, blocs, étages) ; dates « non renseignée » (295 sur 296) ; dates de CHJ/A/08/09/EXTIN03 = essai, non affichées.
- **Hydrants.** Aujourd'hui : « aucune donnée réelle » ; 2 fiches d'essai (CHJ/D/N01, locaux 03 et 14) non montrées ; hydrant ou
  dévidoir : à confirmer par Anand. Plus tard : champs tels qu'encodés, « état au contrôle du … » si une date est encodée.
- **Centrales.** Aujourd'hui : tuile « En préparation — aucune source » (G.3), jamais un calque vide. Plus tard, au minimum leur
  local : R, plan de localisation des équipements du dossier d'intervention (commentaire SPF, CBE livre III, titre 3).
- **Plans d'évacuation.** CHN 68 PDF, CHW 37 (par zone, pas par étage), Péronnes 4, Régie 6 : « déposé le 11/12/2024, date du plan
  inconnue ». CHJ : « dossier présent, aucun plan lisible (39 journaux AutoCAD) ». Ailleurs : « aucun plan trouvé dans la Documentation »
  (il en existe dans des dossiers de projets). « Statut Evac » masqué, sens inconnu (CHT Ok sans dossier ; CHW 37 plans, statut vide).
- **Locaux RF.** Présents (CHJ) : « RF 30 / 60 / 90 / 120 — sens à confirmer (paroi, porte, compartiment ?) » et date de saisie
  (036 à 067 : 17/03/2025). Absents : « RF non renseigné », jamais « RF 0 » : les colonnes MIHA_* valent 0 sur les autres sites.
  Écart à expliquer : 69 locaux existants (DONNEES) contre 67 (totaux BU, dont les fiches de test 001 et 002 de A/N00).
- **Produits dangereux et RX.** Seul Oui de chacun : la fiche « test » CHJ/A/N00/001 ; colonnes gardées en « non renseigné » gris,
  en-tête « aucune donnée réelle dans le groupe ». Rien déduit d'un nom (local 048 « … machine RX », RX vide : question à Anand).
- Hors M.2 : exercices, contrôles (détection, éclairage, portes RF), lits (KEN, 169) : rien à l'écran sans accord d'Anand.

## 3. Signaux, dans l'ordre d'affichage
1. **Disparu** (22, dont 9 à EC/N00) : moyen manquant, en tête. Ordre BP ; fond R : mesures de prévention (CBE art. III.3-4).
2. **Nok avec son motif** : expiré 121 ; autres 29 (Benor illisible 13, cartouche illisible 12, Benor illisible et coup 1, percuté 1,
   Benor et cartouche inconnus 1, motif non encodé 1). BP.
3. **Expiré** : « Expiré ? » tel qu'encodé, jamais recalculé ; aucune échéance (pas de date réelle ; fréquence non fixée, le
   commentaire SPF n'en donne pas). BP. Contrôle par une personne compétente : R (livre IX, titre 1er), hors MIHA.
4. **Non relevé** (site, bloc, étage) et **fraîcheur** (294 fiches jamais modifiées depuis juin 2026). BP.
5. **Plan non trouvé ou illisible** : constat documentaire. Besoin R : plan d'évacuation du dossier d'intervention (commentaire
   SPF) ; plan d'urgence hospitalier (wallonie.be). Maisons de repos : texte non relu, aucune règle.
6. **Qualité des données**, volet à part : types Inconnu / À vérifier, Nok sans motif, 1 lien HEL-Element sur 296, écart RF, tests. BP.

## 4. Vocabulaire
- À employer : « état au relevé de juin 2026 », « fiche modifiée le … », « Disparu », « Nok — expiré », « Nok — Benor illisible »,
  « Nok — motif non encodé », « Ok au relevé », « non relevé » (lieu sans fiche), « non renseigné » (champ vide), « type inconnu »,
  « RF 60 — sens à confirmer », « fiche de test », « aucune donnée réelle », « aucune source », « En préparation »,
  « date du plan inconnue », « aucun plan lisible », « 1 site relevé sur 103 ».
- À éviter : « conforme », « non conforme », « en ordre », « à jour », « état actuel », « 0 extincteur », « sans extincteur »,
  « RF 0 », « aucun local RF », « bientôt échu », « dans n jours », « prochain contrôle », « Hydrants : 2 », « Statut Evac NOk »
  brut, pourcentage groupe, score de risque, Ok en vert, noms de membres d'équipe d'intervention (RGPD).

## 5. La direction en 10 secondes (bandeau du choix du pôle, BP ; ni vert, ni pourcentage)
- « Extincteurs : 1 site relevé sur 103 actifs (CHJ, juin 2026) » — 103 ou 97 (L.2) : écart à trancher.
- « CHJ, 296 extincteurs au relevé : 22 disparus, 150 Nok dont 121 expirés, 124 Ok ».
- « Plans d'évacuation trouvés : CHN, CHW, Péronnes, Régie ; CHJ : aucun plan lisible ».
- « Hydrants, centrales, produits dangereux, RX : aucune donnée réelle ».

## 6. Mes trois objections
1. **À CHJ, quatre couches sur six sans donnée réelle** (hydrants, centrales, plans, produits dangereux et RX) : des calques vides
   ou à 0 font croire à un outil complet qui « ne trouve rien ». Une couche par défaut, les absentes en une ligne, aucun 0 affiché.
2. **« Ok » sans date vaut verdict** : 124 Ok d'un relevé de juin 2026, aucune date de contrôle, un Statut Evac Ok au sens inconnu,
   des plans datés du dépôt : tout se lirait « conforme et à jour ». Fraîcheur sur chaque écran, Ok neutre, Statut Evac masqué.
3. **L'étage de démonstration contient des tests** : CHJ/A/N00 porte 3 fiches de test, dont les seuls Oui produits dangereux et RX
   du groupe : un essai montré comme un risque réel. Badge ou exclusion ; même règle pour les 2 hydrants et l'EXTIN03 de A/08.
