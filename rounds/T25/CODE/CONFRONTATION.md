# T25 — Rôle CODE — Tour 2 : confrontation, outil d'assemblage, liste finale

Tout est vérifiable dans `rounds/T25/CODE/` : `controle_complet.py` (contrôleur), `t25_assemble.py` (chaîne + passe finale +
barrière + essais), `correctifs_A.py` (correctifs de la liste A, remplacements exacts comptés). Rien n'a été écrit hors de
`rounds/T25/CODE/` et de `/tmp` ; aucun générateur du dépôt n'a été modifié ; aucune liste, aucun fichier Excel, rien dans Studio.

## 0. Résultat en bref

Le contrôleur reproduit à l'unité les comptes de Studio du 10/12 sur `rounds/T25/app` (règles déduites, calées) :

| Catégorie de Studio (relevé 10/12) | Studio | Contrôleur, appli actuelle | Contrôleur, appli produite par `t25_assemble.py` avec `correctifs_A.py` et passe finale |
|---|---|---|---|
| Formules (délégation + prédicat littéral) | 65 | P09 65 (Étage 24, Relire 12, Utilisation 12, Projets 6, App 5, ProjMaj 4, ProjParam 2) | **0** (règle calée ; à confirmer par « Revérifier tout ») |
| Étiquette accessible manquante | 1 037 | S01 1 037 | **0** |
| Taquet de tabulation manquant | 2 340 | S02 2 340 | **0** |
| Le focus n'est pas visible | 1 204 | S03 1 204 | **0** |
| Conseil « ordre des éléments » | 16 | S04 16 | **0** |
| Variable non utilisée | 8 | R09 8 | **0** |
| Utilisez AllItemsCount | 16 | P01 16 | **0** |
| Entrée de texte inefficace | 6 | P02 6 | **0** |
| Trop de contrôles sur un écran | 9 | P03 9 (seuil recalé : contrôles de 1er niveau ≥ 84) | 9 (classe D, §5) |
| « Les lignes récupérées… » | 24 | P04 24 | 20 (−4 : déclencheurs morts retirés) ; 0 possible après l'essai E8 (§6) |
| Groupe de 6 (titre non relu) | 6 | P07 6 | 6 (titre à relire, §6) |
| Collection initialisée mais jamais utilisée | 7 | non reproduit (hypothèse §6 : 6 sur 7) | colServSite retirée (A10) ; reste à relire dans Studio |
| Médias 22, sources 18, flux 7 | 47 | D02/D04 0 (aucun n'est nommé dans le code) | retirés par le coordinateur dans Studio |

Exécution complète (copie `/tmp/t25_corrC`, journal `/tmp/t25_corrC.out`) : chaîne OK, barrière OK (0 règle bloquante),
`verif_studio` sur l'appli assemblée OK, **6 essais existants OK** (essai_a 126 s, essai_b 29 s, essai_t23a 15 s, controle_t23b 17 s,
essai_t23 298 s). Sans correctif, la sortie de la chaîne est **identique octet par octet** à `rounds/T25/app` (`/tmp/t25_baseC.out`).

## 1. `t25_assemble.py` (point 1)

```
python3 -B rounds/T25/CODE/t25_assemble.py --copie /tmp/t25_x                                   # référence + passe finale
python3 -B rounds/T25/CODE/t25_assemble.py --copie /tmp/t25_x --correctifs rounds/T25/CODE/correctifs_A.py
options : --sans-passe-finale, --sans-essais, --reference DIR ; --depot (coordinateur seulement, refusé avec --correctifs)
```
Étapes : copie du dépôt sans images (chemins `/home/claude/norah` et `/home/claude/miha` réécrits vers la copie) ; correctifs
appliqués aux GÉNÉRATEURS de la copie (chaque remplacement compté, arrêt si le texte « avant » n'est pas trouvé le nombre de fois
attendu) ; chaîne `tools/miha_t20.py`, `tools/miha_t21.py`, `rounds/T23/C/t23_c.py`, `tools/t23_phase1.py` ; assemblage v10 + F1
dans `rounds/T25/app_genere` ; comparaison octet par octet avec `rounds/T25/app` (**avant** passe finale) ; passe finale ;
barrière `controle_complet.py` (sortie 0 exigée) ; `verif_studio.py` sur les 21 écrans + App.Formulas ; les 6 essais.
La passe finale est idempotente (relancée sur sa propre sortie : 0 changement, vérifié). Tous ces tests ne prouvent que la
chaîne et le code ; aucun ne remplace l'aperçu dans Studio pour le comportement.

**Où vivent les correctifs** (décision CODE) :
- correctifs de logique, de délégation, de variables, AllItemsCount, DelayOutput, ordre de tabulation : **dans les générateurs
  d'origine** (ce sont des bugs ou des choix d'écriture locaux ; `correctifs_A.py` prouve que 46 remplacements exacts + 1 ajout
  passent toute la chaîne et les 6 essais). À reporter dans le dépôt par le coordinateur, revus un par un ;
- recette d'accessibilité (2 653 actions, 21 écrans) : **passe finale** de `t25_assemble.py`. Raison : les
  briques `lbl()`, `rect()`, `img()` (`tools/miha.py`) sont suivies d'une quinzaine de couches de remplacements textuels à compte
  exact (`rep()`) ; changer les valeurs par défaut des briques (proposition AP-3) modifierait du texte que ces couches attendent
  et ferait échouer des `assert` en cascade. La passe finale ne touche que des lignes de propriétés, après tout le reste.
- Risque de la passe : elle doit rester la dernière étape ; tout nouvel écran passe par elle (la barrière le vérifie : S01–S04 = 0).

**Recette appliquée** (COORD/ESSAIS_STUDIO.md), avec trois écarts justifiés :
1. `DisabledBorderColor` n'est **pas** posé sur les Rectangle : les formes n'ont pas les couleurs de bordure par état
   (`HoverBorderColor` refusé au collage, PA2108, `tools/miha.py:13`) ; un refus ferait échouer le collage de l'écran. Il n'est
   posé sur Label et Image que s'il y a une bordure : aucun Label ni Image statique n'en a, donc 0 ligne émise. **Essai E-R** :
   recoller d'abord un seul écran et regarder un rectangle bordé statique (180 sont dans ce cas) en aperçu.
2. Contrôle statique avec Tooltip, quel que soit son type (98 Label, 2 Image, 3 Rectangle) : reste actif (TabIndex 0 + cadre 2),
   comme la recette le dit pour les Label ; Rectangle et Image avec Tooltip reçoivent `AccessibleLabel: =Self.Tooltip` s'ils n'en ont pas.
3. Étiquette « peut être vide » au sens de Studio (absente, `""`, `ThisItem.x`, If de tête avec un résultat `""`) : on n'invente
   pas de texte, on enveloppe : `=Coalesce(<formule>, " ")` (2 saisies concernées ; 0 Rectangle/Image interactif). Pas d'AccessibleLabel
   sur les Label (refusé au collage : `tools/miha.py:14`).
Déclencheurs cachés 1 × 1 : 3 jamais appelés par `Select()` retirés (`gar_btnCharger`, `loc_btnCharger`, `inf_btnVoir`, avec leurs
4 lectures de listes) ; 7 appelés passent `Visible: =false` (**essai E3** : `Select()` d'un contrôle masqué ; la documentation de
Select ne pose aucune condition de visibilité, non vérifié dans cette appli).

Coût : YAML +25 % (43 168 → 54 030 lignes ; Scr_Projets 233 → 282 ko ; limite de collage non connue, non vérifié).
Arrêts de tabulation ajoutés : 104 galeries (un arrêt chacune, cadre absent au clic d'après l'essai 3), 103 contrôles statiques
à info-bulle (100 nouveaux arrêts ; 59 sont dans des galeries : un arrêt par ligne), 20 voiles de fermeture + `prj_imgExVoile` + `fil_/pla_lblPerimVoile`,
et `cou_lblCase`/`cou_lblCaseB` (un 2e arrêt par case de la coupe : le rectangle dessous en a déjà un — point B5).
Les 2 101 contrôles statiques ne deviennent **pas** des arrêts (Disabled).

## 2. Cadre de focus après un clic souris (point 2 : CODE-2 contre AP-3)

- Faits : les rectangles-boutons actuels montrent leur cadre après un clic (AP-1, AP-3) ; la galerie `pol_galPoles` n'en montre pas
  (essai 3 du coordinateur) ; pour une étiquette cliquable, non vérifié. Les contrôles classiques n'ont pas de distinction « focus
  clavier seulement » connue : si l'étiquette prend le focus au clic, le cadre s'affiche (hypothèse).
- 0 alerte « focus » exige `FocusedBorderThickness > 0` sur les 58 étiquettes cliquables : la propriété est donc en **A**.
  Je retiens 2 px `gPal.Focus`, comme les 314 boutons qui l'ont déjà (cohérence, WCAG 2.4.7). Forme moins visible possible :
  1 px ; je la déconseille (focus peu visible sur fond sombre). Mettre la couleur du fond ferait taire Studio sans rendre le focus
  visible : rejeté (ce serait tromper le vérificateur).
- L'apparition éventuelle du cadre après un clic sur « Fermer », « Actualiser »… est l'effet visible discutable : **B1**
  (accord d'Anand), essai E-F : cliquer `eta_lblActualiser` en aperçu. Si Anand refuse le cadre au clic, aucune alternative à
  0 alerte ne garde un focus clavier visible : il faudrait alors garder ces 58 alertes (documentées).
- Accord avec AP-3 sur le fond ; désaccord sur le lieu : la brique `lbl()` serait plus propre en théorie, mais la passe finale
  évite de casser les couches `rep()` (§1).

## 3. Délégation (point 3 : PA-1 contre SP-10) et consigne d'Anand « utiliser StartsWith »

**Qui a raison** : les deux, sur des points différents. SP-10 a raison sur les opérateurs (`=`, `StartsWith`, `ID =`, `.Value =`
sont délégables d'après la documentation). PA-1 a raison de prendre l'avertissement au sérieux : Studio signale bien rel/uti. Le
calage fait par le contrôleur (règle P09, exacte écran par écran **et** cohérente avec l'historique : 48 avant T20, +2 à T20,
+12 à T21, +3 à T22, +0 à T23) montre que Studio ne juge pas l'opérateur mais le **contexte** :

| Motif (P09) | Poids | Où | Compte |
|---|---|---|---|
| (a) LookUp sur une liste écrite dans un With ou un ForAll | 2 | rel_btnEcrire 6 LookUp (index + `LookUp('HEL-ISE', ID = gLocalID)`) ; uti_btnGo 6 (dont `LookUp('HEL-ISE', ID = u.ID)`) ; prm 1 ; pmj 1 | 12 + 12 + 2 + 2 |
| (b) Sort/SortByColumns de Filter(liste, prédicat citant un nom de With/ForAll/As) | 2 | Scr_Etage : journal et Heloise × 2 × 3 propriétés | 24 |
| (c) Filter/LookUp sur liste avec paramètre d'UDF | 2 | ProjOuvrir (`Projet.Id = idSp` × 2) | App 4 |
| (d) appel d'une telle UDF | 1 | Projets 6, ProjMaj 2 | 8 |
| (e) prédicat littéral | 1 | `ProjCherche` : `Filter(colProj, false)` (App.Formulas.en.pfx:450, source `rounds/T21/F/t21_a.py:242`) | App 1 |

Un Filter simple contenant un nom de With n'est pas signalé (précédent : 34 Filter avec `ks` dans txtAller) ; `Sort(source, ID)`
non plus (T23 : +0). Effet réel à l'exécution : **non vérifié** (Studio peut être prudent). Si l'avertissement est réel, la LookUp de
l'index (6 051 lignes) ne verrait que 2 000 lignes (doublons, scénario PA-1) et `LookUp('HEL-ISE', ID = …)` (57 626 lignes)
rendrait vide (écriture comptée en échec). Comme la correction est sans effet visible, je corrige (A6), à la manière d'Anand :
requête délégable **sortie du With/ForAll** et rangée dans une variable (`StartsWith(Title, étage)` sur Title indexé pour l'index et
HEL-ISE, `ID =` pour une ligne), puis LookUp dans la variable. Essai facultatif en lecture seule pour trancher l'effet réel :
bouton d'essai `With({x: 1}, Set(gTest, LookUp('HEL-ISE', ID = <ID > 2 000>).Title))` contre le même hors With, en aperçu.

## 4. Réponses aux constats des autres rôles

**PA** — PA-1 : accord sur le risque, correctif A6a (même principe que le sien : lignes de l'étage lues une fois, `Lower` des deux
côtés ; je lis par `StartsWith(Title, f)` selon la consigne d'Anand, `Title = f` irait aussi). PA-2/PA-3 (= SP-4) : accord, A
(correctif à écrire par PA/SP, non encore en remplacement exact chez CODE). PA-4, PA-5, PA-17 : accord, A (idem). PA-6 : B (effet
visible). PA-7 : accord, A, dans `correctifs_A.py`. PA-8 : accord, A, dans `correctifs_A.py` (4 Ungroup ; R23 15 → 13 ; les 13 autres
non revus un par un : C provisoire). PA-9 : B. PA-10 : traité par A6g. PA-11 : D. PA-12, PA-13 (= SP-6 dans
`correctifs_A.py`), PA-14, PA-16, PA-18, PA-19, PA-21, PA-22 : hors périmètre CODE, pas de désaccord. PA-20 = CODE A3, accord.
PA-23 = A5 + A9. PA-24 : accord (App.OnError à verser au dépôt). PA-25 : voir §3.

**SP** — SP-1 : accord, A, dans `correctifs_A.py`. SP-2, SP-3, SP-5 : accord sur la gravité ; correctifs à écrire par SP (A pour
SP-2 et SP-3, SP-5 contrôle de conflit A, grisé B). SP-6 : A, dans `correctifs_A.py`. SP-7 : D. SP-8, SP-12, SP-13 : C. SP-10 : voir §3
(accord sur les opérateurs, désaccord sur « aucun correctif »). SP-11 (24 « lignes récupérées ») : accord « bruit » (listes de 2 à
402 lignes) ; Anand veut 0 : voie sans effet en §6 (E8).

**AP** — AP-1 : accord, A (couleur de focus des boutons en mode sombre ; correctif AP). AP-2, AP-4, AP-18 : B (couleurs). AP-3 : §2.
AP-5 : A pour les parties sans effet visible (correctif AP). AP-6 : A8 (TabIndex 1 à 16 retirés à la source ; l'ordre suit la
position à l'écran ; essai_a reste vert). AP-7 : je me range à l'essai du coordinateur (Disabled ne crée pas d'arrêt, rendu
identique) : la « dégradation du clavier » qu'AP craignait n'a pas lieu pour les statiques. AP-8 : l'essai rend inutile le
changement de type des rectangles proposé (`AccessibleLabel " "` suffit) ; AP craignait F39 (alternative non vide sur un décor) :
un espace seul n'est pas annoncé d'après l'essai du coordinateur (non vérifié au Narrateur) — **E-N** au Narrateur conseillé.
AP-9, AP-10 : accord, faits par la passe finale (E3 pour les 7). AP-11 : accord (mêmes comptes, seuil 84–90) ; §5. AP-12 = A7,
AP-13 = A2, AP-15 = A5 + A9, AP-16 : §6. AP-17 : couvert (FocusedBorderColor posé si absent). AP-19 : A (texte d'AccessibleLabel
des boutons ; correctif AP). AP-20 : §6. AP-21 : §6. AP-22, AP-23 : accord.

**COORD** — COORD-1 (panneau des influences tronqué) : correctif d'interface, effet visible voulu (c'est le bug) : A côté AP/PA ;
rien dans `correctifs_A.py`.

## 5. « Trop de contrôles sur un écran » : seuil et voies

- **Seuil** : Studio compte les contrôles de 1er niveau (hors modèles de galerie). Seul ce compte sépare 9 écrans des autres :
  Projets 238, ProjAtlas 174, LocauxTB 172, ProjFile 165, ProjPlanning 160, ProjMaj 150, Local 115, Étage 110, Coupe 90, puis
  Historique et Influences 83 → seuil entre 84 et 90 (le compte total, modèles compris, ne donne pas 9 : Coupe et ProjParam
  sont à égalité à 133). Seuil exact non publié (non vérifié). Contrôleur : P03 à 84 (prudent).
- **Sans changer le rendu** : (1) composant d'en-tête + rail (47 contrôles de 1er niveau par écran → 1) : Local 69, Étage 64,
  Coupe 44 passent dessous ; les 6 écrans de données restent au-dessus (192, 128, 126, 119, 114, 104). Coût : 1 à 2 jours, collage
  YAML d'un composant et décompte de ses enfants par Studio non vérifiés, rail animé à reproduire. (2) Fusion des décors statiques
  (rectangles et images sans texte) d'un écran en une image SVG calculée : sur Projets, 29 décors toujours visibles et 55 à
  visibilité calculée (à reporter dans la formule SVG) ; rendu quasi identique
  (lissage des bords à vérifier, thème clair/sombre dans la formule), maintenance plus lourde. (3) Rail et en-tête en galeries :
  déjà des galeries pour les entrées du rail ; le reste (fil, recherche, marque) n'est pas répétitif : gain faible.
  Même avec (1) + (2), Projets reste entre 108 et 163 : **0 impose de scinder les écrans de données** (panneaux en écrans
  séparés ou en galeries de tables fixes) : **D**, à planifier avec Anand.

## 6. Variables, formules nommées, collections, « lignes récupérées », groupe de 6

- **Variables non utilisées (8 → 0)** : `gAnim` et `gProjExportLu` retirés (A5, sans rôle) ; les mesures `gMsCharge`, `gMsCarte`,
  `gMsEtage`, `gMsEl` sont **lues par `Trace(…, TraceSeverity.Information, {ms: …})`** (A9) : visibles dans le Moniteur, aucun
  contrôle ajouté (une étiquette cachée ajouterait un contrôle et des alertes d'accessibilité : rejetée) ; `gEtageOk` remplacé par
  le booléen qu'il portait (A9, l'`assert` de `t15.py` adapté) ; `gProjJustifPartiel` affiché à côté de `gProjJournalPartiel` dans
  l'aide de fraîcheur (A9 : **effet visible**, une phrase « Justificatifs lus en partie (N premiers). » seulement quand la lecture
  est tronquée ; c'est l'information que la variable devait porter : A, à signaler à Anand).
- **Formules nommées / UDF / types non utilisés (R14 : 5)** : Studio n'a pas de catégorie pour elles (ses 8 « Variable non
  utilisée » sont exactement les 8 globales de R09). `LocEtage`, `LocPole`, `LocPoles` sont exigées par `rounds/T23/A/CONTRAT.md`
  et `essai_t23a.py` : garder (C). `EtageNorme` est encore émise par une brique (`tools/miha.py:385`) : garder (C). `TLocDefauts`
  (`rounds/T23/A/t23_a.py:76`) : retirable sans effet (C, à faire avec le lot suivant de T23).
- **Collections jamais utilisées (7, non reproduit)** : `colServSite` (loc_btnAction, lue seulement dans la formule qui la
  remplit) devient un `With` (A10). Hypothèse pour les autres : Studio juge par portée (écran ou App) : `colUtil` posée sur Étage et
  lue sur Utilisation, `colFil`, `colLocDefauts`, `colLocJourLieux`, `colProjJustif` posées dans App.Formulas et lues sur un écran →
  6 sur 7, App ×4 au lieu de ×3 : non calé. Toutes sont réellement lues (Items de galeries, CountRows…) : bruit (C) tant que
  le coordinateur n'a pas relu les 7 noms. Si Anand veut 0 : relire les 7 noms dans Studio, puis B : une lecture `Trace` dans la
  même portée, essai sur une seule d'abord.
- **« Les lignes récupérées… » (24 → 20)** : listes de 2 à 402 lignes, aucune troncature possible (accord SP-11, AP-20). Le calage
  montre que Studio ne compte pas la même lecture faite dans une UDF de comportement d'App.Formulas (`LocCharger`, P04a). Voie sans
  effet : déplacer chaque `ClearCollect(col, liste)` **avec son IfError et ses Set** dans une UDF `: Void` (ex. `ChargePoles(): Void =
  {IfError(ClearCollect(colPoles, 'Liste des pôles'); Set(gC1, true), Set(gE1, true))};`) appelée au même endroit (Concurrent
  accepte les appels). **A après l'essai E8** (une seule : `colRefInfl`, 4 sites ; Revérifier tout : −4 attendu).
- **Groupe de 6 (titre non relu)** : uti_btnGo, inf_lblNormales, rel_btnEcrire, Scr_Bordereau, pmj_btnEnregistrer, pmj_btnRejouer =
  exactement les 6 ForAll qui écrivent (P07). Si le titre est « utiliser Patch avec une table plutôt que ForAll », la réécriture
  perdrait le compte des échecs ligne par ligne (`With({r: IfError(Patch(…), Blank())}, …)`) qui sert aux messages : **C** tant
  que le titre n'est pas relu ; B si Anand accepte un message global d'échec.

## 7. Liste finale

Classes : **A** appliquer maintenant (bug ou risque réel ; aucun effet visible, ou l'effet visible est la correction) ;
**B** effet visible discutable : accord d'Anand ; **C** bruit (pourquoi) ; **D** plus tard. Les items A de CODE sont tous dans
`correctifs_A.py` (texte avant / après exact, compté, unique) ou dans la passe finale ; test commun : `t25_assemble.py --correctifs
correctifs_A.py` (chaîne, barrière, verif_studio, 6 essais : OK) ; test propre à chaque item dans la colonne « test ».

### A (CODE, testés)
| Code | Objet | Test |
|---|---|---|
| A1 | prédicat littéral `Filter(colProj, false)` → `FirstN(colProj, 0)` (même table vide, même schéma) | P09 App 5 → 4 → 0 ; essai_t23 |
| A2 | 7 `CountRows(gal.AllItems)` → `gal.AllItemsCount` | P01 16 → 0 |
| A3 | (= PA-20) variables de contexte de Scr_ProjMaj posées sur l'écran | R10 3 → 0 ; essai_a, essai_b |
| A4 | rail des 3 écrans de F1 : 432 → 384 (8 entrées) | R29 6 → 0 |
| A5 | `gAnim`, `gProjExportLu` retirés | R09 −2 |
| A6a–g | délégation : requêtes sorties des With/ForAll (StartsWith / ID =), ProjOuvrir par `gProjOuvreId` | P09 65 → 0 |
| A7 | DelayOutput vrai sur les 6 saisies de Scr_ProjMaj | P02 6 → 0 |
| A8 | (= AP-6) TabIndex 1 à 16 retirés | S04 16 → 0 ; essai_a |
| A9 | mesures lues par Trace, gEtageOk retiré, gProjJustifPartiel affiché (**effet visible voulu**) | R09 → 0 |
| A10 | colServSite → With | R13b 25 → 24 |
| SP-1 | « vide » n'écrit plus « Non » (Oui/Non) | sortie : `If(IsBlank(d.Apres), Blank(), d.Apres = "Oui")` dans rel_btnEcrire ; Studio : vider Extraction puis écrire → colonne vide (pas d'essai automatique propre) |
| SP-6 = PA-13 | Dossier : projets seulement | sortie : `Filter('Liste des projets', 'Nature de ligne'.Value = "Projet")` dans uti_ddDossier ; aperçu : 9 lignes de moins |
| PA-7 | garde maintenue au retour par la marque | sortie : `Set(gGardeAuto, true); Navigate(Scr_Pole` ; aperçu : retour par la marque, la garde reste |
| PA-8 | 4 Ungroup filtrés `!IsEmpty(r)` | R23 15 → 13 |
| PF | passe finale (recette, §1) : S01, S02, S03 → 0, déclencheurs morts retirés, 7 masqués (E3) | barrière S01–S04 = 0 ; idempotence |

### A (autres rôles, correctif source à écrire en remplacement exact au tour suivant)
SP-2, SP-3, SP-4 = PA-2 + PA-3, SP-5 (contrôle de conflit), PA-4, PA-5, PA-17, AP-1, AP-5 (parties sans effet), AP-19, COORD-1,
PA-24 (App.OnError versé au dépôt). Ils s'ajouteront à `correctifs_A.py` (même forme) pour passer par la même barrière.

### A après un essai Studio (aucun effet visible attendu)
- E3 : `Select()` sur un contrôle `Visible = false` (si échec : retirer `Visible` des 7 ; 14 alertes restent).
- E8 : lectures entières dans des UDF de comportement (P04 20 → 0).
- E-R : coller d'abord un seul écran (Scr_Garde puis Scr_Coupe) : propriétés acceptées, rectangle bordé statique inchangé.

### B (accord d'Anand)
- B1 : cadre de focus 2 px `gPal.Focus` sur les 58 étiquettes cliquables, visible au clavier et peut-être après un clic (§2).
- B2 : 103 contrôles statiques à info-bulle deviennent des arrêts de tabulation (recette) ; alternative : Disabled si E4 montre que
  l'info-bulle reste sur un Label désactivé (alors 0 arrêt ajouté).
- B3 : voiles de fermeture (23) : arrêt de tabulation « Fermer le menu / Annuler » quand le panneau est ouvert, cadre autour du voile.
- B4 : 104 galeries : un arrêt chacune (cadre autour de la liste au clavier).
- B5 : `cou_lblCase`/`cou_lblCaseB` : 2e arrêt par case de la coupe (rectangle + étiquette) ; alternative : garder -1 (4 alertes).
- B6 : P07 (groupe de 6) si le titre demande Patch par table (perte du détail des échecs).
- AP-2, AP-4, AP-18 (couleurs), PA-6, PA-9, SP-5 (grisé), collections par Trace (§6).

### C (bruit, avec la raison)
- R14 (5 UDF/types inutilisés) : Studio ne les compte pas ; 3 exigées par le contrat T23.
- R23 restants (13) : non revus un par un (C provisoire ; à relire avec la leçon 12).
- P05b (61) : filtres sur listes de plus de 2 000 lignes, tous sur colonnes indexées (SP-10).
- R13b (24) : collections de travail lues en comportement : usage normal.
- SP-8, SP-12, SP-13 ; médias, sources et flux (retirés par le coordinateur dans Studio).
- CODE-8 (`prj_rectGrMB`) : aucune ligne dans colErreurs.

### D (plus tard)
- « Trop de contrôles » 9 → 0 : composant d'en-tête/rail puis scission des écrans de données (§5).
- AP-7 E5 au Narrateur pour les Label désactivés (annonce « indisponible » ?), AP-9 parcours clavier complet, AP-11, AP-14, PA-11
  (plafond 2 000 contrôlé), SP-7, R22 (8 ForAll(Sequence…) lents), tailles de texte ≥ 11 (décidé « plus tard »).

## 8. Essais Studio proposés (coordinateur ; un contrôle à la fois, sur copie de l'appli)
E3 Select sur contrôle masqué (`uti_btnGo`) ; E8 UDF de lecture (`colRefInfl`) ; E-R collage d'un écran passé par la recette ;
E-F clic souris sur `eta_lblActualiser` (cadre ?) ; E4 info-bulle sur Label désactivé ; E-N Narrateur sur une image `AccessibleLabel " "` ;
essai de délégation en lecture seule (§3) ; clic sur une ligne de galerie dont les étiquettes sont désactivées (le clic doit
toujours choisir la ligne : non vérifié).

## 9. Correctifs A de CODE : textes exacts (extraits de `correctifs_A.py`, chacun présent exactement une fois)
Texte tel qu'il figure dans le fichier Python du générateur (guillemets et barres obliques compris). Ordre d'application = ordre
de la liste ; chaque texte « avant » est présent exactement une fois dans le dépôt du 10/12 (vérifié, application séquentielle).

**A1** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : Filter(colProj, false)
après : FirstN(colProj, 0)
```
**A2** — `tools/miha_t12.py` (1 occurrence)
```
avant : CountRows(cou_galCarte.AllItems)
après : cou_galCarte.AllItemsCount
```
**A2** — `tools/miha_t12.py` (1 occurrence)
```
avant : CountRows({P}_galServices.AllItems)
après : {P}_galServices.AllItemsCount
```
**A2** — `rounds/T23/B/t23_b.py` (1 occurrence)
```
avant : CountRows({P}_galSites.AllItems)
après : {P}_galSites.AllItemsCount
```
**A2** — `rounds/T23/B/t23_b.py` (1 occurrence)
```
avant : CountRows({P}_galCor.AllItems)
après : {P}_galCor.AllItemsCount
```
**A2** — `rounds/T23/B/t23_b.py` (1 occurrence)
```
avant : CountRows({P}_galRE.AllItems)
après : {P}_galRE.AllItemsCount
```
**A2** — `rounds/T21/F/t21_b.py` (1 occurrence)
```
avant : 'CountRows(' + f'{P}_galPerim.AllItems) * 30 + 8'
après : f'{P}_galPerim.AllItemsCount * 30 + 8'
```
**A2** — `rounds/T21/F/t21_b.py` (1 occurrence)
```
avant : CountRows({P}_galProjets.AllItems)
après : {P}_galProjets.AllItemsCount
```
**A3** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le}})',
après : f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le, '
                              f'locMajMode: Coalesce(locMajMode, "maj"), locMajProjet: Coalesce(locMajProjet, ""), locMajRetour: Coalesce(locMajRetour, "")}})',
```
**A5** — `tools/miha_t12.py` (1 occurrence)
```
avant : Set(gPal, PalSombre); Set(gAnim, true); If(IsBlank(gNav.Metier)
après : Set(gPal, PalSombre); If(IsBlank(gNav.Metier)
```
**A5** — `tools/miha_t12.py` (1 occurrence)
```
avant : Set(gPal, PalSombre); Set(gAnim, true); Set(gRail, false); Set(gNav, NavVide())
après : Set(gPal, PalSombre); Set(gRail, false); Set(gNav, NavVide())
```
**A5** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : Set(gProjExportErreur, FirstError.Message); false); '
            'Set(gProjExportLu, Now())};')
après : Set(gProjExportErreur, FirstError.Message); false)};')
```
**A5** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : 'gProjExportErreur', 'gProjExportLu', 'gProjJournalLibre')
après : 'gProjExportErreur', 'gProjJournalLibre', 'gProjOuvreId')
```
**SP-1** — `rounds/T13/A/a_t13.py` (1 occurrence)
```
avant : 'bool': 'd.Apres = "Oui"'}
après : 'bool': 'If(IsBlank(d.Apres), Blank(), d.Apres = "Oui")'}
```
**SP-6** — `tools/miha_t12.py` (1 occurrence)
```
avant : "=ForAll(Sort('Liste des projets', Title, SortOrder.Descending), 
après : "=ForAll(Sort(Filter('Liste des projets', 'Nature de ligne'.Value = \"Projet\"), Title, SortOrder.Descending), 
```
**PA-7** — `tools/miha_t12.py` (1 occurrence)
```
avant : If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))')
après : If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))')
```
**PA-8** — `rounds/T13/B/t13b.py` (1 occurrence)
```
avant :         'Ungroup(Table('
        
après :         'Ungroup(Filter(Table('
        
```
**PA-8** — `rounds/T13/B/t13b.py` (1 occurrence)
```
avant :         '), r))))')
        
après :         '), !IsEmpty(r)), r))))')
        
```
**PA-8** — `rounds/T16/F/t16.py` (1 occurrence)
```
avant : an_items = ('=Ungroup(Table({r: Table({k: "", L: "Toutes"})}, '
après : an_items = ('=Ungroup(Filter(Table({r: Table({k: "", L: "Toutes"})}, '
```
**PA-8** — `rounds/T16/F/t16.py` (1 occurrence)
```
avant : SortOrder.Descending) As a, {k: a.Value, L: a.Value & " · " & CountIf(colHist, An = a.Value)})}), r)')
après : SortOrder.Descending) As a, {k: a.Value, L: a.Value & " · " & CountIf(colHist, An = a.Value)})}), !IsEmpty(r)), r)')
```
**A6a** — `tools/miha_t12.py` (1 occurrence)
```
avant : cle = f'{IDX}, Title = f && Nature = "{nature}" && Valeur = '
après : cle = f'gIdxLignes, Title = f && Nature = "{nature}" && Lower(Valeur) = '
```
**A6a** — `tools/miha_t12.py` (1 occurrence)
```
avant : LookUp({cle}Trim({av}))
après : LookUp({cle}Lower(Trim({av})))
```
**A6a** — `tools/miha_t12.py` (1 occurrence)
```
avant : LookUp({cle}Trim({ap}))
après : LookUp({cle}Lower(Trim({ap})))
```
**A6a** — `tools/miha_t12.py` (1 occurrence)
```
avant : - 1)}}, With({{p: Split(f, "/"), lot: Coalesce(LookUp({IDX}, Title = f).Lot, 1)}}, '
après : - 1)}}, Set(gIdxLignes, Filter({IDX}, StartsWith(Title, f))); With({{p: Split(f, "/"), lot: Coalesce(LookUp(gIdxLignes, Title = f).Lot, 1)}}, '
```
**A6b** — `rounds/T13/A/a_t13.py` (1 occurrence)
```
avant : "With({frais: LookUp('HEL-ISE', ID = gLocalID), lot: 
après : "Set(gIseFrais, LookUp('HEL-ISE', ID = gLocalID)); With({frais: gIseFrais, lot: 
```
**A6c** — `tools/miha_t12.py` (1 occurrence)
```
avant : "ForAll(colUtilApres As u, With({r: IfError(Patch('HEL-ISE', LookUp('HEL-ISE', ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres}), Blank())}, "
après : "Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, Coalesce(gEtageVu, \"?\")))); ForAll(colUtilApres As u, With({r: If(IsBlank(LookUp(gIseUti, ID = u.ID)), Blank(), IfError(Patch('HEL-ISE', LookUp(gIseUti, ID = u.ID), {'Nom local': u.NomApres, Service: u.ServApres}), Blank()))}, "
```
**A6d** — `rounds/T20/F/t20.py` (1 occurrence)
```
avant : f'IfError(With({{f: LookUp({LISTE}, ID = r.Id)}}, '
après : f'IfError(Set(gPrmFrais, Filter({LISTE}, ID = r.Id)); With({{f: First(gPrmFrais)}}, '
```
**A6e** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : 'IfError(With({f: LookUp(‹LP›, ID = b.ID)}, If(IsBlank(f), 
après : 'IfError(Set(gPmjFrais, Filter(‹LP›, ID = b.ID)); With({f: First(gPmjFrais)}, If(IsBlank(f), 
```
**A6f** — `rounds/T15/F/t15.py` (1 occurrence)
```
avant : Concurrent(' + lire_j('k') + ', ' + lire_d('k') + ')
après : Concurrent(' + lire_j('gEtageVu') + ', ' + lire_d('gEtageVu') + ')
```
**A6f** — `rounds/T15/F/t15.py` (1 occurrence)
```
avant : If(gHistLire, {lire_j("k")}), If(gHistLire, {lire_d("k")})
après : If(gHistLire, {lire_j("gCleEtage")}), If(gHistLire, {lire_d("gCleEtage")})
```
**A6g** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : 'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, ""); '
après : 'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, ""); Set(gProjOuvreId, idSp); '
```
**A6g** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : Filter(‹LJ›, Projet.Id = idSp)
après : Filter(‹LJ›, Projet.Id = gProjOuvreId)
```
**A6g** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : Filter(‹BX›, Projet.Id = idSp)
après : Filter(‹BX›, Projet.Id = gProjOuvreId)
```
**A7** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : PaddingRight='=10', BorderColor=f'=If(ProjEtatSaisie(Self.Text, "{typ}") = "illisible", gPal.Danger, {BORD_CHAMP})'))
après : PaddingRight='=10', DelayOutput='=true', BorderColor=f'=If(ProjEtatSaisie(Self.Text, "{typ}") = "illisible", gPal.Danger, {BORD_CHAMP})'))
```
**A8** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant :     for nom, c in _tous(ch):
                if nom[len(Q) + 1:] in ORDRE_TAB:
                    c['Properties']['TabIndex'] = f'={ORDRE_TAB.index(nom[len(Q) + 1:]) + 1}'
        
après :     # T25 : plus de TabIndex > 0 (Studio, « Vérifier l'ordre des éléments ») : l'ordre suit la position à l'écran
        
```
**A9** — `tools/miha_t12.py` (1 occurrence)
```
avant : 'Set(gMsCharge, DateDiff(gT0, Now(), TimeUnit.Milliseconds))')
après : 'Set(gMsCharge, DateDiff(gT0, Now(), TimeUnit.Milliseconds)); Trace("MIHA mesure : chargement de la garde", TraceSeverity.Information, {ms: gMsCharge})')
```
**A9** — `tools/miha_t12.py` (1 occurrence)
```
avant : Set(gMsCarte, DateDiff(gT2, Now(), TimeUnit.Milliseconds))"
après : Set(gMsCarte, DateDiff(gT2, Now(), TimeUnit.Milliseconds)); Trace(\"MIHA mesure : carte du site\", TraceSeverity.Information, {ms: gMsCarte})"
```
**A9** — `tools/miha_t12.py` (1 occurrence)
```
avant : 'Set(gMsEtage, DateDiff(gT1, Now(), TimeUnit.Milliseconds)); Set(gChargeEtage, false)
après : 'Set(gMsEtage, DateDiff(gT1, Now(), TimeUnit.Milliseconds)); Trace("MIHA mesure : lecture d un étage", TraceSeverity.Information, {ms: gMsEtage}); Set(gChargeEtage, false)
```
**A9** — `rounds/T13/B/t13b.py` (1 occurrence)
```
avant : 'Set(gElLecture, false); Set(gMsEl, DateDiff(gT3, Now(), TimeUnit.Milliseconds))')
après : 'Set(gElLecture, false); Set(gMsEl, DateDiff(gT3, Now(), TimeUnit.Milliseconds)); Trace("MIHA mesure : éléments du local", TraceSeverity.Information, {ms: gMsEl})')
```
**A9** — `rounds/T15/F/t15.py` (1 occurrence)
```
avant : 'Clear(colTmp); Set(gEtageOk, true), Set(gMsg,')
après : 'Clear(colTmp); true, Set(gMsg,')
```
**A9** — `rounds/T15/F/t15.py` (1 occurrence)
```
avant : 'Réessayez avec Actualiser."); Set(gEtageOk, false))'))
après : 'Réessayez avec Actualiser."); false)'))
```
**A9** — `rounds/T15/F/t15.py` (1 occurrence)
```
avant : assert ETAGE_LIT_OK.count('gEtageOk') == 2
après : assert ETAGE_LIT_OK.count('; true, Set(gMsg,') == 1 and ETAGE_LIT_OK.count('Actualiser."); false)') == 1
```
**A9** — `rounds/T21/F/t21_a.py` (1 occurrence)
```
avant : '" dernières lignes).", "");',
après : '" dernières lignes).", "") & If(gProjJustifPartiel, " Justificatifs lus en partie (" & ProjLimiteLignes & " premiers).", "");',
```
**A10** — `rounds/T13/A/a_t13.py` (1 occurrence)
```
avant : 'Set(gMsg, ""); ClearCollect(colServSite, Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & "/")), Service)); '
après : 'Set(gMsg, ""); With({servSite: Distinct(Filter(colLocaux, StartsWith(Title, gNav.Site & "/")), Service)}, '
```
**A10** — `rounds/T13/A/a_t13.py` (1 occurrence)
```
avant : !(ap exactin colServSite.Value)
après : !(ap exactin servSite.Value)
```
**A10** — `rounds/T13/A/a_t13.py` (1 occurrence)
```
avant : 'IsBlank(ap), "le champ sera vidé", "")}))); '
après : 'IsBlank(ap), "le champ sera vidé", "")})))); '
```
**A4** — `tools/t23_phase1.py` : ajout en fin de fichier (le texte « avant » est la fin du fichier) :
```python
# T25 (CODE-A4) : MenuMetiers n'a plus « tdblocaux » (8 entrées) : rail de 8 x 48 = 384 sur les écrans pris dans T23/C/sortie,
# où rounds/T23/B/t23_b.py l'avait porté à 432 pour 9 entrées. Seule la hauteur propre des deux galeries change.
def rail_384(nom, pre):
    p = f'{D}/screens/{nom}.yaml'
    t = open(p, encoding='utf-8').read()
    for g in (f'{pre}_galRail', f'{pre}_galRailOuvert'):
        i = t.index(f'      - {g}:\n')
        k = t.index('Children:', i)
        assert t.count('Height: =432', i, k) == 1, (nom, g)
        t = t[:i] + t[i:k].replace('Height: =432', 'Height: =384') + t[k:]
    open(p, 'w', encoding='utf-8').write(t)
for nom, pre in (('Scr_Pole', 'pol'), ('Scr_Coupe', 'cou'), ('Scr_LocauxTB', 'ltb')):
    rail_384(nom, pre)
print('rail ramené à 384 sur Scr_Pole, Scr_Coupe, Scr_LocauxTB')
```

