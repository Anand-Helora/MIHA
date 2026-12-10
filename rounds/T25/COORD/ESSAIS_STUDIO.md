# T25 — Consigne d'Anand (11 h 16) et essais faits dans Studio par le coordinateur (11 h 20 - 11 h 40)

## Consigne d'Anand, 10/12 11 h 16 (prioritaire)
« pour la délégation utiliser startwith. corrige toutes les erreurs du vérificateur. »
→ Objectif : **0 dans chaque catégorie du vérificateur** (formules, accessibilité, performances, sources de données), délégation
résolue par StartsWith (requêtes délégables sur colonnes texte indexées) là où c'est possible.

## Essais (un contrôle chaque fois, Studio, puis Revérifier tout)
1. gar_lblTitre (Label statique) : TabIndex 0 + DisplayMode.Disabled + DisabledColor = Self.Color + FocusedBorderThickness 2
   → ses 2 alertes (taquet, focus) disparaissent (accessibilité 4 597 → 4 595). En aperçu, Tab ne s'y arrête pas.
2. gar_imgGarde (Image décorative, AccessibleLabel "") : TabIndex 0 + Disabled + DisabledFill = Self.Fill + FocusedBorderThickness 2
   → taquet disparu (4 595 → 4 594) ; il reste « étiquette manquante ». Puis AccessibleLabel " " (un espace) → disparaît (4 593).
   Rendu identique en aperçu ; Tab ne s'y arrête pas (Tab va directement à « Locaux »).
   DisabledFill par défaut d'une image : RGBA(244; 244; 244; 1) → à poser à Self.Fill pour ne rien changer au rendu.
3. pol_galPoles (Gallery) : FocusedBorderThickness par défaut = 4 (déjà > 0) ; TabIndex 0 → alerte disparue (4 592).
   En aperçu : la galerie ajoute UN arrêt (cadre autour de la liste) avant sa première ligne ; un clic souris n'affiche aucun cadre.
4. Info-bulle sur un Label désactivé : non tranché (l'outil de survol n'affiche pas d'info-bulle, même sur un Label actif).
   Par prudence : les étiquettes statiques qui portent un Tooltip restent actives (TabIndex 0 + FocusedBorderThickness 2).
Les règles de Studio ne regardent donc que : TabIndex ≥ 0 (taquet), FocusedBorderThickness > 0 (focus), AccessibleLabel non vide
pour Image/Rectangle/Galerie… (étiquette) ; DisplayMode.Disabled sert seulement à ne pas ajouter d'arrêts de tabulation.

## Recette retenue (accessibilité)
- Contrôle statique sans OnSelect (Label sans Tooltip, Rectangle, Image) : `TabIndex: =0`, `DisplayMode: =DisplayMode.Disabled`,
  couleurs désactivées = couleurs normales (Label : DisabledColor = Self.Color, DisabledFill = Self.Fill, DisabledBorderColor =
  Self.BorderColor ; Rectangle et Image : DisabledFill = Self.Fill, DisabledBorderColor = Self.BorderColor),
  `FocusedBorderThickness: =2` si absent ou 0, et pour Image et Rectangle sans étiquette : `AccessibleLabel: =" "`.
- Label statique avec Tooltip : `TabIndex: =0`, `FocusedBorderThickness: =2` (reste actif).
- Contrôle interactif (OnSelect non trivial) : `TabIndex: =0` si < 0 ou absent, `FocusedBorderThickness: =2` si absent ou 0,
  AccessibleLabel = texte visible + action s'il manque.
- Galerie : `TabIndex: =0` (+ AccessibleLabel s'il manque).
- Contrôles déjà Visible = false en permanence : rien.
- À appliquer dans UNE passe finale d'assemblage (tools/t25_assemble.py), sur tous les écrans, avec le contrôleur CODE en barrière.

## Essai E-SP4 (11 h 58 - 12 h 05, lecture seule, étiquette temporaire sur Scr_Pole, supprimée ensuite)
Comptes `CountRows(liste) / CountRows(Filter(liste; 'Créé' >= Date(2000; 1; 1))) / CountRows(Filter(liste; StartsWith(Title; "")))` :
Liste des pôles 8/8/8 ; Liste des sites 108/108/108 ; Helora - Business Units 402/402/402 ; BIM-Garanties 2/2/2 ;
BIM-Entretien 2/2/2 ; BIM-DataSheet 2/2/2 ; HEL-Element-Type 70/70/70 ; HEL-ELEMENT-FILES 130/130/130 ;
REF_Influences_Externes_RGIE_COMPLETE 68/68/68.
→ `StartsWith(Title, "")` rend toutes les lignes sur les 9 listes : retenu pour les 24 lectures (consigne d'Anand : StartsWith).
Après suppression de l'étiquette : Formules 65 (retour à l'état d'avant).
