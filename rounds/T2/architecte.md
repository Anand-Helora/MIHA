# T2 — Siège architecte

## 1. Votes

- contradicteur [P1] collage sous garde : **POUR**. Lister les noms pris évite les conflits.
- contradicteur [P3] fusionner le code, pas les écrans : **CONTRE**. 7 écrans = 7 jeux de noms et 7 collages par retouche ; les relais (C1) gardent déjà les `Navigate` valides.
- contradicteur [P4] contrôles modernes d'abord : **POUR**. Tout YAML part du ré-export à jour.
- contradicteur [P5] UDF pures : **POUR**. C'est mon [P1].
- contradicteur [P6] imports en dernier : **POUR**. `Scr_Import` passe après `Scr_Doc_Mngt`.
- ux [P1] `gCtx` : **POUR SI** `gCtx` remplace `My_*` et `varPole…varEtage` (grep `Set(My_Site` et `Set(varSite` = 0).
- ux [P2] rail latéral : **POUR SI** il lit la même table que `Scr_Menu`, arrive écran par écran, et son `OnSelect` est identique dans chaque copie (diff = 0).
- métier [P5] `Modules` et `Back()` : **POUR SI** `Modules`, `NavItems` et `Menu` ne font qu'une table et `Back()` ne remonte jamais un niveau de menu.
- performance [P4] démarrage parallèle : **POUR SI** aucun `OnVisible` ne charge de référentiel (Moniteur : ≤ 6 appels par session).
- design [P3] clic animé : **POUR SI** l'état de clic est propre à la tuile (`gClic = ThisItem.Id`), un `Timer` par écran, cible désactivée pendant l'attente, aucun clic différé sur un bouton qui écrit.

## 2. Conflits à trancher

**C1 — Un écran de menus ou 7 gabarits.** Je maintiens `Scr_Menu`. Les 7 écrans vivants qui mènent à un menu (`summary.json` : ISE, Prisme, Constat, Entretien_Encodage, SIPP_Extincteur, Doc_Mngt, Import) seront tous recollés pour le design : y changer le `Navigate` ne coûte rien. D'ici là, les relais les servent. Un sous-menu = `Set(gMenu, …)`, jamais `Navigate` vers soi : l'objection sur `OnVisible` tombe. Vraie faille : `Back()` depuis `Scr_Menu` boucle via un relais ; donc aucun `Back()` dans `Scr_Menu`, remontée par le fil d'Ariane. *Critère* : après l'étape 2, graphe hors menus inchangé ; navigation 228 → ≤ 60 contrôles ; 0 relais en fin de migration.

**C2 — Rail ou tuiles.** Les deux, sur la table `Menu` : le rail porte le niveau 1, `Scr_Menu` sert de hub de section. *Critère* : profondeur ≤ 2 ; à la fin, 0 `Navigate` vers un ancien menu.

**C3 — Écritures avant design.** Fiabilité, métier et contradicteur ont raison : lot 0 à design constant (formules corrigées dans Studio, sans recollage), puis refonte depuis le ré-export. Le découplage entre écrans y entre aussi, car les préfixes renommeront `G_extincteurs`. *Critère* : avant le premier écran redessiné, import `…/001` = 1 ligne, `F_Room` en échec affiche un message, 0 référence croisée (16 aujourd'hui).

## 3. Liste révisée

1. **[R1] Lot 0, sécuriser** (mon [P4], fiabilité [P1][P3], contradicteur [P4]) : contrôles modernes à jour, écritures corrigées, découplage, ré-export. *Acceptation* : critère C3, 0 erreur au vérificateur.
2. **[R2] Socle App.Formulas** : `Th`, `Ico`, table `Menu` unique, référentiels sans collection d'écran. *Acceptation* : `GetCodeDuSite()` juste sur `Screen2` sans démarrage ; 0 `RGBA(` en V3.
3. **[R3] `Scr_Menu`, rail, relais.** *Acceptation* : C1 et C2.
4. **[R4] Remplacement progressif** : Prisme → Constat, SIPP_Extincteur, Entretien_Encodage → ISE → Doc_Mngt → Import → Heloise (si conservé) → purge. *Acceptation* : par étape, version nommée, checklist, ré-export, diff du graphe sans surprise.
5. **[R5] Conventions et purge** (avec ux [P1]) : `gCtx` seule localisation, préfixes, suppression de `Screen1`, `Screen2`, `Ecran de Démarrage` et des relais. *Acceptation* : 0 nom par défaut ; StartScreen = `Scr_Menu`.

## 4. Questions pour Anand

1. Le lot Heloise (5 écrans) et `Scr_Creation_Bulk`, hors de tout menu : à rattacher au rail (quelle section ?) ou à archiver ?
2. Pour tester le lot 0 : copies de recette (TETRIS, HEL-ISE, Heloise) ou élément « TEST » en production ?
