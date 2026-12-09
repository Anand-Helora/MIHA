# T14 — Table ronde « optimisation » (9 décembre 2026)

MIHA est une appli Power Apps canvas d'Helora (gestion des locaux hospitaliers). Dossier : `/home/claude/norah`. Tout en français, sans emoji, sans chiffres inventés : une durée ou un gain se mesure ou se dit « non mesuré ».

## Remarques d'Anand (9 décembre, 11 h 07 et 11 h 12), citées
« feuille influence externe, quand on ferme le panneau a droite, on quitte d'office le mode edition. il faudrait revoir le code. ca mets vraiment beaucoup de temps a charger certaines choses. notament le onVisible de la page locaux. Même chose pour les Elements. j'aimerais optimiser les chargements ainsi que les codes pour qu'il y a ait moins de calcul dans la fenêtre en elle même. »
« On ne change rien au graphisme / rendu. ta mission ; optimiser au maximum. »

## Règle d'or
**Aucun changement visible** : mêmes contrôles, mêmes positions, mêmes textes, mêmes couleurs, même comportement pour l'utilisateur (sauf le panneau de droite, voir plus bas, et la vitesse). Toute écriture SharePoint garde exactement les mêmes garde-fous (relecture Avant → Après, arrêt si `Modified` a bougé, journal).

## Ce qui est généré, où
- Générateur : `tools/miha_t13.py` (écrit `v5/App.Formulas.*.pfx` et `v5/screens/*.yaml`). Il assemble `tools/miha_t12.py` (T), `rounds/T13/A/a_t13.py` (A : Scr_Local, Scr_Influences, Scr_Relire), `rounds/T13/B/t13b.py` (Scr_Coupe, Scr_Elements), `rounds/T13/C/*.py` (animation de chargement, bordereau, fiche A4). Les formules sont écrites en syntaxe en-US ; `T.to_fr` les convertit (`;`, `;;`).
- Lancer : `cd /home/claude/norah && python3 tools/miha_t13.py` (affiche, par écran, nombre de contrôles, taille, doublons, formules déséquilibrées). `tools/fxcheck.py` vérifie l'équilibre des parenthèses.
- Le YAML produit est la vérité de ce qui est collé dans Studio : lisez `v5/screens/Scr_Local.yaml`, `Scr_Elements.yaml`, `Scr_Influences.yaml`, `Scr_Etage.yaml`, `Scr_Coupe.yaml`, `Scr_Relire.yaml`, et `v5/App.Formulas.en.pfx` (fonctions nommées : `CleLocal`, `BlocsDe`, `NbFr`, `DiscCle`, `IcoSvg`, `ChargeSvg`…).

## Faits utiles
- Sources : HEL-ISE ~20 000 lignes (lues par étage, filtre `StartsWith(Title, …)` délégable) ; HEL-Element 124 lignes ; HEL-Element-Type 70 ; HEL-ELEMENT-FILES 130 fichiers ; référentiel RGIE `REF_Influences_Externes_RGIE_COMPLETE` (statique) ; PRISME ; « MIHA - Journal des locaux » ; « Heloise - Room Change Request Details » ; « Liste des projets » ; BIM-Garanties, BIM-Entretien, BIM-DataSheet. Limite hors délégation : 500/2000 lignes.
- Écrans : Pôle → Site → Coupe → Étage → Local (fiche) → Influences / Éléments → Relire. On passe souvent Local → Influences → Local → Éléments → Local, et d'un local à l'autre du même étage (liste de gauche de Scr_Local).
- Constats de départ (relevés par l'architecte dans le YAML) :
  - `Scr_Local.OnVisible` (~10 000 caractères) : PRISME (une fois), étage HEL-ISE (cache 10 min), puis **séquentiellement** `LookUp('Liste des projets', …)` ; puis `Concurrent` de 5 lectures (RGIE si pas lu, influences, éléments, journal, Heloise) ; puis `colFiche` (39 cellules, `Choices(...)` concaténés 4 fois à chaque visite) ; puis `colInflAff` (ForAll sur les familles avec Filter/LookUp/Min imbriqués sur colRefInfl) ; puis `colHist`.
  - `Scr_Elements.OnVisible` : relit `colElem` (déjà lu par Scr_Local pour le même local), puis la première fois **séquentiellement** 5 listes entières (garanties, entretien, datasheet, types, fichiers), puis `ForAll('HEL-Element', …)` (lecture de toute la liste pour les codes), puis `colElAff`.
  - `Scr_Influences.OnVisible` : relit `colInfl` et recalcule `colInflAff`, déjà faits par Scr_Local juste avant.
  - Les contrôles contiennent beaucoup de calcul répété : Scr_Local ≈ 41 `LookUp(`, 27 `CountRows(` ; Scr_Elements ≈ 22 `LookUp(` ; galeries avec `Filter`/`LookUp` dans les modèles.
- Bug à corriger (seul changement de comportement voulu) : sur Scr_Influences, en modification, fermer le panneau de droite (`inf_btnFermer`, `UpdateContext({locFam: ""})`) fait sortir du mode modification. Attendu : on reste en modification, les changements en cours sont gardés, seul le panneau se ferme. Trouvez la cause dans le YAML.

## Interdits
Modifier `tools/`, `v4/`, `v5/`, les modules de T12/T13 ; ouvrir un navigateur ; toucher à Power Apps ou SharePoint. Vous écrivez seulement dans votre dossier `rounds/T14/<lettre>/`.

## Livrable : du code, pas seulement des idées (programmation doublée)
Chaque table livre dans `rounds/T14/<lettre>/` :
1. `optim_<lettre>.py` : un module de post-traitement **exécutable** qui expose
   - `ecran(nom, yaml_txt) -> yaml_txt` : remplacements de formules dans le YAML d'un écran ;
   - `formules(en_txt) -> en_txt` : ajouts ou remplacements dans App.Formulas (en-US) ;
   Chaque remplacement est **exact et vérifié** (`assert ancien in txt` et nombre d'occurrences attendu), pour casser net si le générateur change. Pas de regex floues.
2. `essai_<lettre>.py` : régénère en mémoire (importez `miha_t13`, appelez `formulas()` et `ecrans()`, appliquez votre module), puis vérifie : mêmes noms de contrôles et mêmes propriétés visuelles (X, Y, Width, Height, Fill, Color, Text des libellés hors formules modifiées) qu'avant ; `fxcheck` à « ok » sur toutes les formules ; et imprime, écran par écran, le nombre de `LookUp(`, `Filter(`, `CountRows(`, `ForAll(` avant / après, et la taille de chaque OnVisible.
3. `PROPOSITION.md` (≤ 200 lignes) : chaque optimisation, pourquoi elle est plus rapide (nombre d'appels réseau, séquentiel → parallèle, calcul déplacé du contrôle vers une collection précalculée…), le risque, le test à faire en aperçu. Classez par gain attendu.

## Pistes (non exhaustives, à juger)
Lectures en parallèle (`Concurrent`) quand elles sont indépendantes ; caches par session ou par local (ne pas relire ce qui vient d'être lu pour le même local ; référentiels lus une fois) ; colonnes précalculées dans les collections pour que galeries et libellés ne fassent plus de `LookUp`/`Filter`/`CountRows` ; `With` pour ne pas répéter un calcul dans une même formule ; options de choix (`Choices`) calculées une fois ; éviter `ForAll` sur une source SharePoint entière ; fonctions nommées (App.Formulas, recalcul à la demande) quand elles évitent la répétition. Attention : une formule nommée qui dépend d'une collection se recalcule quand la collection change ; une variable globale ne se met pas à jour seule (fraîcheur après écriture : Relire écrit puis revient ; vérifiez que les écrans relisent bien ce qui a changé).
