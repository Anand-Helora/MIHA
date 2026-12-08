# T1 — Siège architecte (ECC architect + planner)

## 1. Constat

- **35 % de code mort** : depuis `Ecran de Démarrage`, 15 écrans sur 24 sont atteignables (`summary.json`). Les 9 autres (414 contrôles sur 1 179) n'ont aucun `Navigate` entrant : `Screen1`, `Screen2`, `Scr_Entretien_constat`, `Scr_Creation_Bulk` et la boucle RCR (`SCR_chargement`, `Scr_Home`, `Scr_modification`, `Scr_Preview`, `Scr_Loading`).
- **7 menus clonés** : 228 contrôles et 3 135 lignes YAML pour un même arbre. Dans 5 tuiles sur 29, l'image et le bouton mènent ailleurs (`Scr_Intendance` : `Image51_2`→`Scr_BioTech_Choix`, `FeatureItemButton21_1`→`Scr_ISE`).
- **Couplage entre écrans** : 16 références vers des contrôles d'autres écrans (dont 10 de `Scr_Loading` vers `Scr_modification`). **Bug** : dans `Scr_Entretien_Encodage`, `F_Room_2` a `DataSource='HEL-ISE'` mais `Item=G_extincteurs.Selected` (galerie Extincteurs d'un autre écran), puis `SubmitForm`.
- **État dispersé** : 15 variables globales et 44 de contexte. `Set(My_Site,"")…` est copié dans 12 écrans (`Icon9_*`) et doublé par `varPole/varSite/varBloc/varEtage` dans 6 écrans. Retours codés en dur : `Scr_Doc_Mngt`, ouvert depuis `Scr_ISE`, renvoie à `Scr_SIPP_Main`.
- **Démarrage fragile** : les UDF `Get*` dépendent de 6 `ClearCollect` lancés à la suite dans `Ecran de Démarrage.OnVisible` (`App.OnStart` est commenté). L'entrée passe par un clic sur `Image4`. `SCR_chargement` envoie 35 `Filter('HEL-ISE',Item_ID…)`.
- **Nommage** : 56 % des contrôles gardent un nom par défaut ; noms d'écran avec espaces ; 321 littéraux `RGBA` (dont 26 fois #044550).

## 2. Propositions

**[P1] Socle App.Formulas** (P1, M), en syntaxe FR : palette `PalHex`/`Pal` (hex pour SVG, `ColorValue` pour contrôles), tracés `Ico`, UDF `SvgTuile(t: Text; ic: Text; actif: Boolean): Text`, listes de référence en formules nommées (les `Get*` s'y rebranchent) et table `Menu` (Id, Parent, Ordre, Titre, Desc, Ico, Type, Cible, Pret) dont les cibles sont des clés texte. Acceptation : 0 erreur au Vérificateur ; `GetCodeDuSite()` fonctionne sans l'écran de démarrage ; aucun `RGBA(` dans les écrans V3. Risque : confusion entre `;` et `,`.

**[P2] `Scr_Menu` unique piloté par les données** (P1, M). Galerie `Filter(Menu,Parent=gMenu)` de tuiles Image SVG, fil d'Ariane, un seul `Switch(ThisItem.Cible,"ISE",Scr_ISE,…)` pour naviguer (`Launch` pour les URL). Modules non prêts désactivés (plus de `Color.Red`). Les 7 anciens noms restent des **relais** (`OnVisible: Set(gMenu,"sipp");Navigate(Scr_Menu,ScreenTransition.None)`) jusqu'à la migration de leurs appelants. Acceptation : 29 tuiles à cible unique, environ 25 contrôles au lieu de 228. Risque : flash des relais, temporaire.

**[P3] Remplacement progressif sous filet** (P1, S). Pour chaque écran : version annotée (restaurable par Détails > Versions), YAML V2 de `src/screens` gardé pour revenir en arrière, puis suppression, collage sous le même nom, 0 erreur et test sur un élément TEST. Contrôles préfixés par écran (`mnu_`, `ise_`…).

Ordre : Formulas → `Scr_Menu` et relais → `Scr_Prisme` (valide le gabarit) → `Scr_Constat` et `Scr_Entretien_Encodage` → `Scr_SIPP_Extincteur` → `Scr_Import` → `Scr_ISE` → `Scr_Doc_Mngt` → le lot RCR en bloc → la purge. Acceptation : une version nommée et une checklist par étape. Risque : écritures en production.

**[P4] Plus aucune référence entre écrans** (P1, S). Corriger `F_Room_2` et faire passer le contexte par `Navigate(…,{…})`. Acceptation : 0 référence croisée détectée par grep (16 aujourd'hui). Risque : faible.

**[P5] Conventions** (P2, S). Préfixes `g…` pour les variables globales, `loc…` pour le contexte, `col…` pour les collections. `My_Pole/Site/Bloc/Level` deviennent la seule source de localisation (elles alimentent déjà `Active_BU`). Contrôles nommés `<écran>_<type>_<rôle>`. Acceptation : aucun nom par défaut dans la V3. Risque : faible.

**[P6] Purge** (P2, S). Supprimer `Screen1`, `Screen2`, `Scr_Entretien_constat`, `Ecran de Démarrage` (après P1) et `SCR_chargement`. Acceptation : StartScreen = `Scr_Menu`, avec 0 référence restante. Risque : lien profond non vu ; vérifier App.StartScreen d'abord.

**Cible V3 (8 à 11 écrans)** : `Scr_Menu` (accueil et menus), `Scr_ISE` (inventaire, filtre délégable), `Scr_Import`, `Scr_Doc_Mngt`, `Scr_Prisme`, `Scr_SIPP_Extincteur`, `Scr_Constat`, `Scr_Entretien_Encodage` (paramètre `mode`). Si le lot RCR est conservé : `Scr_RCR_Edition` (Home + modification) et `Scr_RCR_Recu` (Preview A4 + étapes de Loading). `Scr_Creation_Bulk` est à rattacher ou à archiver.

## 3. Questions pour Anand

1. Le lot Room Change Request (5 écrans) et `Scr_Creation_Bulk` ne sont reliés à aucun menu : sont-ils encore utilisés ? Faut-il les rattacher au menu BIM ou les archiver ?
2. Pour tester les écritures, préférez-vous un élément « TEST » dans chaque liste de production, ou des listes de recette séparées ?

## 4. Contestation anticipée

Je refuserai une refonte des 24 écrans d'un coup et les composants Studio : avec un collage YAML par écran et des écritures en production, seul un remplacement progressif et versionné est réversible.
