# T3 — siège ux (ECC frontend-patterns)

## 1. Verdict
GO AVEC CORRECTIONS : menu clair, mais arrivée sur Scr_ISE et état vide de la recherche à reprendre avant collage.

## 2. Défauts

1. **Bloquant — arrivée Scr_ISE.** `Scr_Recherche:329` pose `gCtx` sans `Pole` ; `Scr_ISE:5-9` réinitialise les listes, met `varPole` à blanc et vide `gCtx`. Or `Dropdown_Site` filtre sur `varPole` (l.199) : filtres vides, contexte B5 perdu. Correction : ajouter `Pole: LookUp(colSites, GetCodeDuSite('nom complèt') = ThisItem.Site).Pôle.Value` ; dans Scr_ISE `varPole: gCtx.Pole`, `Default` des 4 listes depuis `gCtx`, `Set(gCtx, Patch(gCtx, {Titre: Blank()}))` ; `Set(gSelTitre, Blank())` dans la branche sans titre (sinon `G_room.Default` l.327 garde l'ancien local).
2. **Important — recherche en-tête.** `Scr_Menu:77-104` sans `DelayOutput` (`rch_txtCode` l'a) : départ « dès 3 caractères » non garanti ; s'il part, Scr_Recherche n'a pas d'`OnVisible`, le focus est perdu. Correction : `DelayOutput: =true` (le `useDebounce` d'ECC), `Scr_Recherche.OnVisible: =SetFocus(rch_txtCode)`, `Reset(mnu_txtRecherche)` dans `Scr_Menu.OnVisible`. Aucun des 15 écrans de travail n'a la recherche (B3) : ajouter une icône « Rechercher » dans `transform.py`.
3. **Important — état vide.** `Scr_Recherche:193` affiche « 0 local(aux), 0 extincteur(s) » sur deux cadres vides, sans consigne ; le même « 0 » pendant le chargement. Extincteurs non cliquables (l.345), PRISME absent (B6). Correction : si les deux galeries sont vides, « Aucun local ni extincteur ne commence par « X ». Vérifiez le préfixe du site ou raccourcissez le code. » ; masquer cadres et titres vides ; cible sur `rch_galExt` vers `Scr_SIPP_Extincteur`.
4. **Important — fil d'Ariane.** `*_lblFil` : Label `Heading1` non cliquable sur 17 écrans, doublé du titre Heading1. Correction : segment section `Set(gMenu, "<clé>"); Navigate(Scr_Menu, ScreenTransition.None)` ; `Role` par défaut.
5. **Finition — tuiles.** `menu_locaux.png`, 3e tuile : « (Heloise) » chevauche la cote (y≈287). `Desc = "Nom ou service d'un local (Heloise)"` (`App.Formulas.en.pfx:164`). Tailles 10/9 (`Scr_Menu:322, 338, 238`) → 11 (C3). « Tableaux de bord », « Facturation » (l.186-187) ne sont pas des référentiels.
6. **Finition — bascules.** Libellés sans état (`Scr_Menu:127, 155`), lune aussi en sombre. Correction : `If(gAnim, "Réduire les animations", "Activer les animations")`, `If(gSombre, "Passer au thème clair", "Passer au thème sombre")`, icône selon `gSombre`.

## 3. Slop
- « Module en préparation » sous la pastille « En préparation » : afficher le `Desc` futur. Pastille grise, pas le marqueur chaud de G3.
- « Ouvre la liste correspondante », « Ouvre SharePoint » : descriptions creuses.
- Cote du rail coupée au bord gauche (x 0-8).
- Notification de 1,5 s à chaque bascule d'animation : du bruit.

## 4. À garder
- Clic : un seul `Timer` de 180 ms, `locClic` par tuile, double clic ignoré, `Launch` immédiat et annoncé pour SharePoint, `locClic` remis à blanc en `OnVisible`.
- Accueil sur chaque écran vers `Scr_Menu`, `gMenu` conservé, sans `Back()` ; coche au clic nette.
