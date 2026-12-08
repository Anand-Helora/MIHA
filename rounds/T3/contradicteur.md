# Contradicteur — table ronde 3

## 1. Verdict
GO AVEC CORRECTIONS : le socle se colle, mais un contrôle non vérifié et une conversion RGBA fausse peuvent bloquer le collage ou noircir des écrans.

## 2. Défauts constatés
1. **Bloquant (à vérifier)** — `v3/screens/Scr_Menu.pa.yaml:376` `Timer@2.1.0` : absent des 24 écrans `src`, c'est le seul contrôle sans version de référence ; une version inconnue fait rejeter tout l'écran. *Correction* : insérer un Minuteur dans Studio, « Copier le code », reporter sa version dans `build.py`. *Test* : Scr_Menu se colle sans erreur de type.
2. **Bloquant** — `tools/transform.py:109` : RGBA(a<1) → `ColorFade(gPal.k, a-1)`. Un ColorFade négatif assombrit et reste opaque : les voiles 0,4 de `Scr_Doc_Mngt.pa.yaml:863,996` deviennent des plaques presque noires (grises en sombre) ; `Scr_Preview.pa.yaml:57` pareil. *Correction* : `ColorValue(gPal.HxEncre & "66")` (alpha en hexadécimal). *Test* : `grep -c "ColorFade(gPal"` = 0 ; contenu lisible sous le voile.
3. **Important** — `gPal` n'est posé que dans Scr_Menu.OnVisible (l. 8) ; ni OnStart ni StartScreen livrés, et Scr_Loading est gardé : si l'appli démarre ailleurs, les couleurs sont vides. *Correction* : `StartScreen = Scr_Menu` ; OnStart `Set(gAnim; true);; Set(gSombre; false);; Set(gPal; PalClair)` ; coller Formulas → Scr_Menu → le reste. *Test* : l'appli publiée, ouverte dans une session neuve, s'affiche en couleurs et le Vérificateur indique 0 erreur.
4. **Important** — `Scr_Menu.pa.yaml:383` : PLANS envoie `{varMode: false, mode: "Vues"}`, PRISME `{varMode: true}`, mais Scr_Prisme v3 ne lit ni `varMode` ni `mode` (0 occurrence) : deux tuiles ouvrent la même vue. *Correction* : brancher le filtre de Scr_Prisme sur `mode`, sinon `plans` en `Pret: false`. *Test* : les deux clics affichent des vues différentes.
5. **Important** — `Classic/Icon` restés sans `Color` : `Scr_ISE.pa.yaml:2233`, `Scr_SIPP_Extincteur.pa.yaml:494`. Leur bleu par défaut est illisible en sombre, et cela contredit le rapport. *Correction* : `icon_to_image` ou `Color: =gPal.Picto`. *Test* : `grep -c Classic/Icon` = 0.
6. **Finition** — deux `TextRole.Heading1` par écran (`Scr_Menu:75` et `:252` ; `Scr_Recherche:61` et `:161`) : le fil d'Ariane n'est pas un titre. *Correction* : `TextRole.Default` aux lignes 75 et 61. *Test* : avec le Narrateur (touche H), un seul titre de niveau 1.

## 3. Slop détecté
- Fil d'Ariane non cliquable qui répète le titre affiché juste dessous.
- Tuile non prête qui l'annonce deux fois (badge « En préparation » et « Module en préparation ») : vider la description.
- `Notify` à chaque bascule d'animation : du bruit.

## 4. Ce qui est réussi et doit rester
- Vérifié sans défaut : `Role`, `Live`, `DelayOutput`, `HoverBorderColor`, `DisabledFill`, `Tooltip` et `WrapCount` existent sur ces contrôles ; les écrans sont en en-US comme `src` ; `fx_fr.py` laisse les chaînes intactes ; l'UDF à 8 paramètres avec `With`, `Set(gPal, If(…))` et `Switch`/`Navigate` sont valides ; aucune référence orpheline.
- SVG pilotés par `gPal.Hx*` avec repli `prefers-reduced-motion`.
