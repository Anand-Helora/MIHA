# T16 — Revue indépendante ECC du module fusionné F

Périmètre : `rounds/T16/F/t16.py` (palette « Historique du local », Scr_Historique, Scr_HistA4, colonne Projet du journal),
appliqué après `rounds/T15/F/t15.py` dans la chaîne de `tools/miha_t15.py`. Contrôlé contre `CONSIGNE.md`, `ARBITRAGE.md`,
`docs/T12_journal_sharepoint.md` (§ T16, colonne Projet) et v7. Aucun fichier hors de `rounds/T16/REVUE/` modifié.

## 1. Ce qui a été exécuté
- `python3 -B rounds/T16/F/essai.py` : « Résultat : OK » (12/12 écrans régénérés identiques à v7, 14 écrans, 1322 noms).
- `python3 -B rounds/T16/REVUE/compose.py` : v7 + t16 générés en mémoire puis écrits dans `rounds/T16/REVUE/out/`
  (App.Formulas et 14 écrans). `cmp` contre v7 : changés Scr_Local, Scr_Etage, Scr_Elements, Scr_Bordereau, Scr_Relire,
  Scr_Utilisation ; identiques Scr_Garde, Scr_Pole, Scr_Site, Scr_Coupe, Scr_Influences, Scr_FicheInfl (conforme à NOTES §5).
- `python3 -B rounds/T16/REVUE/mesures.py` : largeurs des lignes du résumé, du motif et des valeurs A4 avec le modèle de l'essai.
- Contrôles indépendants sur `out/` : aucun nom de contrôle en double ; aucune référence à `locVue`, `loc_galHist`,
  `loc_lblHistVide`, `loc_btnVueJournal`, `loc_lblVueJournal`, `loc_rectOnglet`, `loc_btnVueFiche`, `loc_lblHQuand` ;
  toutes les cibles de `Navigate` existent ; tous les champs `gPal.*` utilisés existent dans la palette ; seules propriétés
  nouvelles pour l'app : `ShowNavigation`, `NavigationStep` (propriétés documentées de la galerie classique).

## 2. Vérifié sans défaut
- **colHist** : texte identique dans les 3 copies (OnVisible, `loc_btnExtra`, `loc_btnVoir`), 21 colonnes, mêmes types côté
  journal et Heloise (Tri DateTime, Id/Champ/Avant/Apres/Demande/Lot/Projet texte), triée par `SortByColumns(…, "Tri", …)` comme
  `colHistTmp` de v7. Préparée après le `Concurrent`, avant `Set(gFicheQuand, Now())` ; aucune lecture SharePoint ajoutée.
  Pas de LookUp par ligne de galerie (les 2 LookUp sur colFiche sont dans la préparation, une fois par ligne de journal).
- **Cache** : la branche `If(gFicheCle = CleLocal(gNav) && …)` est inchangée ; aucune préparation ajoutée dans la branche rapide.
- **Invalidation** : Relire et Utilisation gardent `O.INVALIDE` ; « Réécrire le journal » sur Scr_Local relance `loc_btnExtra`
  (relit le journal et reconstruit colHist) ; Scr_Influences remet `gFicheCle` à vide.
- **IfError de la lecture d'étage** (3 copies) : les deux branches finissent par `true` / `false`.
- **colJournalAttente** : construite seulement dans Scr_Relire (2 endroits), les deux avec `Projet` en dernier champ ;
  Scr_Local et Scr_Influences la réécrivent telle quelle : même schéma partout.
- **Scr_Utilisation** : `r` (local renvoyé par le Patch) est bien en portée de la ligne de journal, branche « r non vide ».
- **Vue filtrée** : `Patch(r, {N, Fin, AvantW})` sur un enregistrement (précédent v7 : `Patch(x, {Prem: …})`), `Sequence(0)`
  sans erreur, une seule condition `COND`, `gHistF` toujours posé en entier (6 `Set`).
- **Scr_HistA4** : `UpdateContext({locImpr: true}); Print()`, minuterie et barre masquée comme Scr_Bordereau, fond blanc, Visa et
  « sans valeur contractuelle » présents dans les deux modèles, pagination `LastN(FirstN(…))` correcte (1 à 59 lignes).
- **Correctif « N… »** : `AvantW` ≥ 1,1 × largeur + 6 px avec `PaddingLeft = 0` et `PaddingRight = 0` (page et étage).
- **Icônes vides** : `rapports` et `pdf` absentes de `IcoTab` en v7 (vérifié) ; remplacées par `x_imprimer`.

## 3. Défauts

**BLOQUANT D1 — Collage : la source « MIHA - Journal des locaux » doit être actualisée dans Studio avant tout collage**
- Preuve : la colonne Projet a été créée le 9/12 à 16 h 50 (`docs/T12_journal_sharepoint.md`, § T16). Le schéma d'une liste
  SharePoint est mis en cache dans l'app ; tant que la source n'est pas actualisée, `Projet` est un nom inconnu.
- Formules touchées (extraits de `out/`) :
  - Scr_Local, 3 copies : `…, Projet: j.Projet.Value})))` dans `ClearCollect(colHistBrut, …)` ;
  - Scr_Relire, 2 lignes : `…, Demande: "", Projet: If(IsBlank(gProjetID), Blank(), {Id: gProjetID, Value: gLoc.Project_Info.Value})}` ;
  - Scr_Utilisation, 2 lignes : `…, Demande: num, Projet: If(IsBlank(r.Project_Info.Id), Blank(), {…})}`.
- Conséquence : une formule en erreur ne s'exécute pas du tout. `Scr_Local.OnVisible`, `loc_btnExtra` et `loc_btnVoir` ne lisent
  plus la fiche (fiche vide), et l'écriture de Relire / Utilisation est bloquée.
- NOTES §5 « Ordre de collage » commence par App.Formulas et ne cite pas cette étape.
- Correction :
  - ajouter en tête de l'ordre de collage : « 0. Données → MIHA - Journal des locaux → … → Actualiser ; vérifier que
    `First('MIHA - Journal des locaux').Projet.Value` est accepté dans la barre de formule » ;
  - garder le risque 2 de NOTES (écriture `{Id, Value}`) : à valider au premier enregistrement réel.

**IMPORTANT D2 — Palette pendant la lecture : données du local précédent et « incomplet » affichés à tort**
- Preuve, déroulé de `loc_btnExtra` / OnVisible hors cache (out/Scr_Local.yaml) :
  1. `Set(gJourCle, ""); Set(gHelCle, "")`, puis `Concurrent(…)` ;
  2. dans le `Concurrent`, chaque branche pose sa clé dès qu'elle finit : `Set(gJourCle, gCleLocal)` peut précéder
     `Set(gHelCle, gCleLocal)` ;
  3. `colHist` n'est reconstruite qu'après le `Concurrent`, après colFiche, colRub, colFamRef et colInflAff.
- Avec `RESUME`, la garde « Lecture de l'historique… » ne couvre que `!jl && !hl` :
  - **entre 2 et la fin du Concurrent** (`jl` vrai, `hl` faux) : la palette montre
    « n changements · projet … / date · auteur / incomplet : Heloise V2 non lu », avec le `colHist` du local précédent ;
  - **après le Concurrent, jusqu'à la reconstruction** (`jl` et `hl` vrais) : le résumé complet du local précédent.
- Le voile `loc_imgCharge` est transparent pendant 250 ms, puis voilé à 55 % (`ChargeSvg`) : le texte reste lisible.
- Cela contredit l'arbitrage, décision 3 (« pas d'alerte pendant une lecture normale »). `essai.py` ne simule que
  `resume(h, False, False, True)` et ne teste pas les états intermédiaires.
- Correction, dans `RESUME` (et la copie de l'AccessibleLabel, qui en dérive) :
  - entourer la formule : `If(!IsBlank(gCharge) && gFicheCle <> gCleLocal, "Lecture de l'historique…", <RESUME actuel>)` ;
  - `gFicheCle` est vidée avant le `Concurrent` et reposée juste avant `Set(gCharge, "")` ;
  - dans la branche du cache, `gFicheCle = gCleLocal` : pas de clignotement ;
  - aucune formule de lecture n'est modifiée ;
  - `RESUME_CHAUD` ne change pas : il rend déjà Encre2 tant que `gCharge` est posé.
  - Dans l'essai, ajouter les cas `resume(h_ancien, True, False, charge=True)` et `resume(h_ancien, True, True, charge=True)`,
    qui doivent rendre « Lecture de l'historique… ».

**IMPORTANT D3 — Résumé de la palette : marge d'estimation absente, le contexte peut sortir du cadre**
- Preuve :
  - `LARGE = 212` pour une étiquette de 220 px (`PaddingRight = 0`) ;
  - l'essai vérifie `largeur(l, 11) <= F.LARGE` (essai.py, l. 687), alors que tous les autres textes de l'essai doivent tenir
    avec 10 % de marge (`math.ceil(1.1 * largeur(...)) <= dispo`, l. 396, 611 et 625).
- Mesures (`mesures.py`), largeur estimée puis avec la marge de 10 % :

  | Texte | Estimée | Avec marge | Place |
  |---|---|---|---|
  | « 14 changements · projet 000001 » (cas nominal, ligne 1) | 210 | 231 | 220 |
  | « incomplet : journal MIHA non lu » (ligne 3) | 201 | 221 | 220 |

- Conséquence :
  - si la ligne 1 passe à la ligne, le texte fait 4 lignes ; le cadre de 64 px n'en montre que 3 ;
  - la ligne 3, qui porte le contexte (« le projet ou autre » demandé par Anand), est poussée hors du cadre dans le cas nominal ;
  - NOTES le reconnaît (risque 1) mais livre sans repli.
- Correction :
  - `LARGE = 200` (200 × 1,1 = 220) ;
  - ligne 1 : `With({l1: n & If(n > 1, " changements", " changement") & " · " & pj}, If(LargeurTexte(l1, 11, false) <= 200, l1,
    n & If(n > 1, " changements", " changement") & " · " & If(IsBlank(p), "sans projet", p)))`. Le repli « 14 changements · 000001 »
    mesure 168 (185 avec la marge). Le repli proposé par NOTES (risque 1) est donc appliqué automatiquement.
  - texte d'état : « incomplet : journal non lu » (162, 178 avec la marge) au lieu de « incomplet : journal MIHA non lu ».
  - dans l'essai : `math.ceil(1.1 * largeur(l, 11)) <= 220` pour chaque ligne.

**MINEUR D4 — Heloise V2 : lignes « sans changement » comptées comme changements**
- Preuve :
  - `H_CHAMP = If(dn = ds, "Nom et service", …)` : quand ni le nom ni le service ne changent (`dn = ds = false`), la ligne
    affiche « Nom et service : X · Y → X · Y » ;
  - cette ligne est comptée dans « n changements » (palette, synthèse, A4) ;
  - la légende A4 dit pourtant « seuls le nom et le service qui changent sont indiqués » ;
  - défaut déjà relevé en T15 (F-3), non corrigé en v7.
- Correction, dans HIST_NOUVEAU : `Filter(colHelDet, !StartsWith(ID_Request, "M") && (Coalesce(Room_Name, "") <> Coalesce(Room_Projete, "")
  || Coalesce(Service_Name, "") <> Coalesce('Service_Projeté', "")))`. Le cas `dn = ds` ne reste alors vrai que si les deux changent.

**MINEUR D5 — Page vide : phrase fausse quand une seule source est lue**
- Preuve (`his_lblVideTexte`) : si `colHist` est vide et que le journal n'est pas lu (Heloise lue), la page affiche « Ni le
  journal MIHA ni les demandes Heloise V2 ne citent le local … ». Le journal n'a pourtant pas été consulté. Le bandeau
  `his_lblIncomplet` dit l'inverse sur le même écran.
- Correction :
  - `vide_t` : insérer le cas `!(jo && ho) && IsEmpty(colHist)` → « Aucun changement trouvé, lecture incomplète » ;
  - `vide_txt` : même cas → « Une des deux sources n'a pas pu être lue (voir ci-dessus). Revenez à la fiche du local : elle sera relue. ».

**MINEUR D6 — Projet de la palette différent de celui de la page et de l'A4, sous le même mot « projet »**
- Preuve :
  - palette : `p: Coalesce(d.Projet, gLoc.Project_Info.Value)`, c'est-à-dire le projet du dernier changement, sinon le projet actuel ;
  - synthèse (case 5) et en-tête A4 : `LookUp(colFiche, k = "pid", v)`, c'est-à-dire le projet actuel ;
  - l'arbitrage disait « pour l'instant, le projet actuel ».
- Conséquence : après un changement de projet, la palette peut dire « projet 000002 » et la page « 000001 ». Sur une ligne
  Heloise ou ancienne (Projet vide), le repli présente le projet actuel comme celui du changement.
- Correction : choix à faire confirmer par Anand. Recommandation : garder la lecture de F, qui suit sa demande (« qui a modifié …
  ainsi que le projet »), et l'écrire dans PROPOSITION / NOTES. Le repli sur le projet actuel n'est acceptable que tant que les
  lignes d'avant le 9/12 existent.

**MINEUR D7 — Graphisme : icône des deux nouveaux boutons Imprimer à 20 px au lieu de 16 px**
- Preuve (comparaison propriété par propriété) :
  - `ele_imgListing` : 1192, 86, 16 × 16, `Ico2C("x_imprimer", gPal.HxAccentTexte, …)` ;
  - `his_imgImprimer` : 1190, 84, 20 × 20, avec une autre couleur ;
  - `bor_imgImprimer` : 1210, 14, 16 × 16 ;
  - `ha4_imgImprimer` : 1208, 12, 20 × 20.
- Cela contredit la règle d'Anand (« on ne change rien au graphisme ») et l'annonce de NOTES (« même dessin que Listing A4 »).
- Correction :
  - `his_imgImprimer` = `img('=Ico2C("x_imprimer", gPal.HxAccentTexte, gPal.HxChaud)', 1192, 86, 16, 16, …)` ;
  - `ha4_imgImprimer` = `img(…, 1210, 14, 16, 16, …)`.

**MINEUR D8 — Fiche A4 : Avant, Après et Motif coupés sans signe au-delà de 2 lignes**
- Preuve : cellules de 36 px, `PaddingTop = PaddingBottom = 0`, `Wrap = true`, sans `Overflow`. « Salle d'attente consultations ·
  Consultations externes » occupe déjà 2 lignes sur 182 px (`mesures.py`). Un service plus long, ou un motif « Changement
  d'utilisation · <raison libre> », perd la fin sur le papier ; l'info-bulle de l'écran n'est pas imprimée.
- Correction, au choix :
  - `HL4 = 48`, `R4 = 9` (le tableau reste de 270 à 702) et taille 9 pour Avant, Après et Motif : 3 lignes tiennent ;
  - ou `CoupeTexte` à 2 lignes avec « … » dans la vue, pour que la coupe soit visible.

## 4. Points à confirmer dans Studio (non bloquants, hors défaut)
- Écriture de `{Id, Value}` dans la colonne de recherche Projet via `Collect(…, colJournalAttente)` : premier enregistrement réel
  sur CHJ/A/N00/001, puis vérifier `Projet` dans la vue SharePoint.
- `ShowNavigation` sur `his_galAn` : flèches visibles seulement au-delà de 7 années (non atteint sur les données de test).

## 5. Synthèse
| Réf | Gravité | Cible |
|---|---|---|
| D1 | BLOQUANT (collage) | Actualiser la source « MIHA - Journal des locaux » avant de coller (NOTES §5) |
| D2 | IMPORTANT | `RESUME` : « Lecture… » tant que `gCharge` est posé et `gFicheCle <> gCleLocal` |
| D3 | IMPORTANT | `LARGE = 200`, repli « n changements · 000001 », « incomplet : journal non lu », marge de 10 % dans l'essai |
| D4 | MINEUR | Filtrer les lignes Heloise sans changement |
| D5 | MINEUR | Texte de page vide quand une seule source est lue |
| D6 | MINEUR | Projet du dernier changement / projet actuel : écrire le choix |
| D7 | MINEUR | Icônes Imprimer 16 px, comme les modèles |
| D8 | MINEUR | A4 : 3 lignes ou coupe visible |

Verdict : APPROUVÉ SOUS RÉSERVE de D1 (procédure), D2 et D3. Aucun défaut de type Power Fx, de schéma de collection, de
délégation, de nom en double ou de navigation trouvé. Le cache de la fiche est intact.

Défauts bloquants et importants :
1. D1 (bloquant) : sans actualisation de la source du journal dans Studio, `j.Projet` et `Projet:` sont en erreur. La lecture de la fiche (3 copies) et les écritures Relire / Utilisation tombent. Ajouter l'étape 0 à l'ordre de collage.
2. D2 (important) : pendant une lecture hors cache, la palette montre l'historique du local précédent et « incomplet : Heloise V2 non lu ». Il faut afficher « Lecture… » si `!IsBlank(gCharge) && gFicheCle <> gCleLocal`.
3. D3 (important) : la ligne 1 nominale (231 px avec la marge, pour 220) peut passer à la ligne et chasser le contexte demandé par Anand. Passer `LARGE` à 200, avec repli sans « projet » et un texte d'état plus court.
