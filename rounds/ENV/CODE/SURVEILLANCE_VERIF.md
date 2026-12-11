# Surveillance du vérificateur Studio : Scr_EnvTdb (11/12/2026)

Référence 12 h 36 : Formules 0, Runtime 0, Accessibilité 0, Sources 0, Performances 9.

## 1. Complexité (règle mesurée)
- 129 contrôles, aucun composant, aucune galerie imbriquée
- hors galerie : 104 contrôles, soit 104
- galeries : 4 (env_galPoles, env_galRes, env_galRail, env_galRailOuvert), soit 4 × 6 = 24
- dans une galerie : 21, soit 21 × 5 = 105
- **total 233, marge 67 sous 300** : pas d'avertissement « trop de contrôles »

La barrière (P03, règle ancienne « 1er niveau ≥ 84 ») compte 108 contrôles et le signale. La règle mesurée l'emporte.

## 2. verif_studio.py
`verif_studio : OK` (code retour 0). Aucune erreur, aucun avertissement.

## 3. Recherche dans le YAML
- Délégation : aucun Filter/LookUp/CountRows/Sum sur une source entre apostrophes. Exception : `Filter('MIHA - Index de recherche', Site = … && Lot = …)` et `Nature = "Service"`, des égalités délégables, comme dans Scr_Coupe.
- ForAll qui écrit : aucun.
- Collection remplie et jamais lue : aucune.
- Étiquette accessible : **env_galPoles (galerie) sans AccessibleLabel**. env_txtAller en a une.
- TabIndex > 0 : aucun.
- Listes entières copiées : `ClearCollect(colEnvBU, 'Helora - Business Units')` (402 éléments, non réécrit par 5a) et `ClearCollect(colEnv…, 'Melina-…')` sur 5 listes. Ces copies sont faites deux fois : dans OnVisible et dans env_btnReessayer.

## 4. /tmp/env_ass.log (« Résultat : OK » présent)
- 5b : passe finale, 2777 actions. Une saisie avait une étiquette vide possible, corrigée.
- 6 : barrière **KO**, 201 constats. Sur Scr_EnvTdb : R06 ×18 (Melina-*, PropStatus, CapturedOn, Circuit logistique inconnus), D01 ×10 (listes Melina absentes des 22 relevées), S01 ×1, P03 ×1, P04 ×2, P06 ×1.
- 6b : verif_studio sur l'appli assemblée : OK.
- 7 : verif_studio v10 OK ; essai_a.py « Résultat : OK ».

## Tableau

| Catégorie | Hausse prévue | Preuve |
|---|---|---|
| Formules | à voir dans Studio | Si les 5 listes Melina-* ne sont pas ajoutées comme sources, il y aura des erreurs (R06/D01). Les colonnes PropStatus, CapturedOn et Circuit logistique ne sont pas vérifiées. |
| Runtime | non | Lectures sous IfError, aucune écriture |
| Accessibilité | **oui (+1)** | env_galPoles sans AccessibleLabel (S01) |
| Sources | à voir dans Studio | Dépend de l'ajout des listes Melina-* |
| Performances | **oui probable** | « Lignes récupérées » : colEnvBU copiée entière ×2 (P04), plus 5 copies Melina ×2, que la barrière ne mesure pas. Trop de contrôles : non (233). |
