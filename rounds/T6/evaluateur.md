# T6 — Évaluateur

## 1. L'ECC appliqué
`gan-evaluator` : grille fixe, notes sévères, correction actionnable. `santa-method` : mêmes critères pour tous ; retenu seulement sans critère sous 3, sinon adapté (correction nommée) ou rejeté.

## 2. Évaluation
**Vérifié** (code V3, digest, captures) :
- Extincteur : Titre `CHJ/A/00/004/EXTIN01`, BU `CHJ/A/N00`, Local `4` (capture 04) ; local `CHJ/A/N00/004`, N° 4 (capture 03). Lien sûr : BU + Local. `Scr_Recherche.pa.yaml:391` cherche par `StartsWith(Titre…)` : « CHJ/A/N00 » rend 0 extincteur au lieu de 4, faux zéro repris par la maquette T4.
- Colonnes Responsable (Liste des sites) et `Est_le_dernier` confirmées (digest).
- HEL-ISE > 5 000 : hors Titre, Bloc, Créé, Modifié, un filtre risque le seuil ; `CountRows` plafonne (« 2 000 et plus »).
- E-I4 cite la V2 : la V3 quitte l'édition en `OnSuccess` (`Scr_ISE.pa.yaml:1427`) ; Heloise numérote par ID max + 1 (`Scr_Preview.pa.yaml:6`), toujours concurrent.
- Sombre de D : Danger `#B3261E` sur `#0E1B1D` = 2,69:1 ; traits `#26393C` = 1,45:1, admis en séparateur seulement.

G gain, M modernité, F faisabilité, S sûreté, A accessibilité (sur 5), C coût.

| Idée (siège) | G | M | F | S | A | C | Verdict |
|---|---|---|---|---|---|---|---|
| File « À traiter », Mes sites (P-I1, E-I1) | 5 | 4 | 4 | 5 | 4 | M | **Retenir** : effectif = lignes ouvertes. |
| Règle du parc (D-I4, C-I3) | 3 | 5 | 3 | 5 | 2 | S | **Adapter** : bande d'Extincteurs par semaine (296 traits > 3 ko), onglets en équivalent texte. |
| Coupe de site (D-I2, P-I3, C-I1) | 4 | 5 | 3 | 5 | 3 | M | **Adapter** : un seul SVG + Buttons transparents (P) ; une Image par dalle dépasse 12 SVG. |
| Calques demandes, documents (D-I3) | 2 | 4 | 2 | 4 | 3 | M | **Adapter** : calque Extincteurs seul ; normaliser les BU = écriture interdite. |
| Damier d'étage (C-I2) | 2 | 3 | 2 | 5 | 2 | M | **Rejeter** : cases rangées par N° = faux plan. |
| Cartouche, fil coté (D-I1) | 3 | 4 | 4 | 5 | 4 | S | **Adapter** : 64 px, pas 120 (16 % de 768). |
| Code = adresse (P-I2, C-I4) | 5 | 3 | 4 | 5 | 4 | M | **Retenir** : extincteurs par BU, jamais par Titre. |
| Fiche 360, bandeau (P-I4, E-I3) | 5 | 4 | 3 | 4 | 4 | M | **Adapter** : 4 onglets en 400 px ; Historique reporté. |
| Contrôle de l'étage (P-I5) | 4 | 3 | 4 | 5 | 4 | S | **Retenir** : lecture seule ; champs requis par Anand. |
| Quatre niveaux (E-I2) | 4 | 4 | 5 | 5 | 5 | S | **Retenir** : défaut « À compléter ». |
| Écrire, c'est relire (E-I4) | 4 | 3 | 4 | 4 | 4 | M | **Adapter** : avant → après, conflit `Modifié`, `Patch().ID` ; motif reporté (colonne absente). |
| Import en trois piles (E-I5) | 4 | 3 | 3 | 5 | 4 | M | **Retenir** : Titre déjà indexé, LookUp exact par lots. |
| Boutons tracés (D-I5) | 2 | 4 | 3 | 2 | 3 | M | **Adapter** : navigation seulement ; « trait jusqu'à 80 % » = fausse progression. |
| Mouvement traceur (D-I6) | 3 | 5 | 4 | 5 | 4 | S | **Retenir** : une lecture, `gAnim`. |
| File « Suivant » (C-I5) | 4 | 3 | 5 | 5 | 4 | S | **Retenir** (session). |
| Concept Coupe AA (D) | 3 | 5 | 3 | 4 | 3 | L | **Adapter** : accueil trop pauvre. |
| Concept Relevé (P) | 5 | 4 | 3 | 5 | 3 | L | **Adapter** : base ; coupe en panneau, pas en 3ᵉ colonne. |
| Concept Vigie (E) | 5 | 3 | 4 | 5 | 5 | M | **Retenir** : accueil et grammaire. |
| Concepts A, B, C (C) | 3 | 4 | 3 | 5 | 3 | L | A rejeté (damier) ; B = Vigie sans bascule de rôle (aucune source) ; C en champ d'en-tête. |

## 3. Synthèse : « Relevé »
**Socle** : `cmpEntete` 56 px (fil coté, champ `cmpRepere` 320 px, thème, animations) ; `cmpCartouche` 64 px (lieu, « Changer de lieu ») ; zone utile 1366 × 648 ; `NiveauSecurite` (marque + mot) ; Data Grid après essai. États communs : chargement = cote tracée une fois ; vide = phrase avec effectif lu ; erreur « Liste non lue » en Danger ; partiel « 2 000 et plus » ; sombre par `gPal`, Danger éclairci. Mouvement : entrée ≤ 300 ms ; `Cover` en descendant, `UnCoverRight` en remontant ; `gAnim` faux = état final.

**Accueil** (`Scr_Menu`) : rail 232, entrée « À traiter » d'abord, tuiles ailleurs. File 718 (galerie groupée `TAlerte` : marque, code, lieu, « échu depuis 12 j ») ; colonne 384 : Reprendre (`gCtx`), Mes sites, liens « 7 jours ». Données : `colExt` (296), `Modifié` ≥ J-7. Clic = cible + file, Suivant.

**Recherche** : `Repere()` ; Tab list Locaux / Extincteurs / Documents / Projets à effectifs ; Data Grid 902 + aperçu 400 ; Entrée ouvre un résultat unique.

**Inventaire + fiche** : coupe en surimpression 560 × 420, calque Extincteurs, Combobox dessous (clavier). Tab list Locaux / Contrôle ; Data Grid 902 ; fiche 400 : bandeau 88 px + Identité / Éléments / Sécurité / Documents ; Modifier → avant → après ; la cote suit la ligne choisie. Données : `StartsWith(Titre; BU)`, HEL-Element, `colExt` BU + Local, DMS.

**Extincteurs** : règle 48 px ; onglets Défaut / Échéance / À compléter / Ok ; galerie 902 + fiche 400 (photo, Benor) ; Button désactivé pendant l'écriture.

**Documents** : filtres 240 (phase libre) ; liste 662 (indice en badge, puces du code) ; fiche 400 (aperçu, indices).

**Import TETRIS** : simulation, trois piles, provenance.

## 4. Désaccords
1. Échéance : 60 j (C, T4) ou 90 j (D) ? Valeur du SIPP.
2. Coupe : surimpression ou colonne permanente (P) ?
3. Motif de sécurité : nouvelle colonne HEL-ISE (accord d'Anand) ?
4. Extincteur ↔ local : BU + Local côté client, ou Titres `00`/`N00` alignés (Anand) ?
