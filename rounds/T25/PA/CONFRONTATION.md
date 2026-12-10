# T25 — Tour 2 (confrontation) — rôle PA (Power Apps)

Lu : `SP/CONSTATS.md` (+ `SP/correctifs_source.py` dans son état de 11 h 44), `AP/CONSTATS.md`, `CODE/CONSTATS.md`
(+ `rapport_controle.txt`, `controle_complet.py`), `COORD/CONSTATS.md`, `COORD/ESSAIS_STUDIO.md`, `data/STUDIO_VERIFICATEUR.md`
(mis à jour), et le complément du coordinateur (consigne d'Anand, 11 h 16 : « pour la délégation utiliser startwith. corrige
toutes les erreurs du vérificateur »).

## 0. Ce qui prouve ce document (rien n'est écrit hors de `rounds/T25/PA/`)

- `PA/pa_correctifs.py` : les correctifs de la liste A sous forme de remplacements de texte EXACTS dans les générateurs
  (identifiant, fichier, texte avant, texte après, nombre d'occurrences imposé). Il applique d'abord la liste de SP
  (`SP/correctifs_source.py`, lue telle qu'elle est), puis la mienne ; il refuse de toucher le dépôt réel.
- `PA/regen_pa.sh` (variante de `SP/regen_sp.sh` et `CODE/regen_copie.sh`) : copie du dépôt dans `PA/regen/depot`, correctifs,
  chaîne complète (`tools/miha_t21.py` → v10 ; `t23_c.py` ; `tools/t23_phase1.py` → F1), assemblage v10 + F1 dans `PA/regen/app`
  (comme `rounds/T25/app`), puis contrôleurs et essais. Journal : `PA/regen.log`.
- Résultat (dernier passage, 11 h 55) : tous les remplacements trouvés une fois ; la chaîne tourne sans erreur ;
  `verif_studio : OK` ; contrôleur CODE : **P09 (les 65 avertissements « Formules » de Studio, règle calée sur le relevé) 65 → 0**,
  R10 (leçon 6) 3 → 0, R24 (leçon 13) 1 → 0, R23 (leçon 12) 15 → 13, P05b 70 → 62 ; aucune règle bloquante.
  Essais : T14 F, T15 F, T23 A, T23 B, T23 C OK. Échecs attendus : `T21/A/essai_a.py` et `T21/B/essai_b.py` (comparaison
  avec les écrans v9 figés : « Scr_X régénéré différent » pour les seuls écrans modifiés) ; `T16/F/essai.py:457` cherche
  `Collect('MIHA - Journal des locaux'` dans uti_btnGo, que SP-2/SP-5 remplace : attente à mettre à jour (SP).

## 1. Point (1) — PA-1 contre SP-10 : les 65 avertissements, d'où ils viennent, et la réécriture de chacun

### 1.1 La règle, et pourquoi SP-10 (« toutes les requêtes délégables ») ne suffit pas
SP-10 a raison sur SharePoint : chaque prédicat, pris seul, est d'une forme que la documentation déclare délégable
(`=` sur ID ou sur un texte, `StartsWith` sur un texte). Mais Studio ne juge pas le prédicat seul : il juge aussi
**d'où vient la valeur comparée et où la requête est écrite**. Les témoins du relevé (mêmes listes, mêmes colonnes, aucun
avertissement) le montrent (`PA/deleg_studio_65.txt`, produit par `pa_deleg2.py`) :
- signalé : `Sort(Filter('MIHA - Journal des locaux', StartsWith(Title, k)), …)` avec `k` posé par `With` (Scr_Etage) ;
  non signalé dans la MÊME formule : `Filter('HEL-ISE', StartsWith(Title, gCleEtage))` (globale) ;
- signalé : `LookUp('MIHA - Paramètres', ID = r.Id)` et `LookUp('Liste des projets', ID = b.ID)` (champ d'un enregistrement
  `With`), `Filter(…, Projet.Id = idSp)` (paramètre d'UDF), et tout `LookUp` d'une liste écrit dans un `With` ou un `ForAll`
  (règle (a) du contrôleur CODE, P09, qui reproduit exactement les 65 et l'historique T20-T23 : c'est elle qui explique les
  12 de Relire, dont `With({frais: LookUp('HEL-ISE', ID = gLocalID)})`) ;
- non signalé : `LookUp('Liste des projets', ID = gProjetID)`, `LookUp('Liste des sites', ID = gNav.SiteId)` (globales, hors
  With), `First(Sort(Filter('Journal des exports', …)))` dans un `With` (ProjExportLire), `Filter(index, Site = ks && Lot = 1)`.
Conséquence pratique : ces avertissements ne sont pas tous du bruit. Studio signale qu'il **n'envoie pas** la requête telle
quelle ; quand il ne l'envoie pas, il lit les 2 000 premières lignes et filtre en local. Sur les listes de moins de 2 000 lignes
(journal des locaux 0, détails Heloise 14, paramètres 10, projets 276, journal des projets 2, exports 4), c'est sans effet
aujourd'hui ; sur l'index (6 051 lignes) et HEL-ISE (57 626), c'est un vrai risque : ligne d'index non trouvée → doublon et m²
comptés deux fois ; local d'ID lointain non trouvé dans Utilisation → « non modifié ». Je maintiens donc PA-1, corrigé et
fusionné (§2), et je maintiens mon désaccord avec le classement « bruit » de SP-10 pour Relire et Utilisation.
Rien de grave ne s'est produit : le journal des locaux a 0 ligne (aucune écriture par MIHA à ce jour).

### 1.2 Les 65, groupe par groupe : cause, réécriture délégable (texte exact dans `pa_correctifs.py`, annexe), test
Principe appliqué partout (consigne d'Anand) : **lecture délégable par `StartsWith(Title, <globale>)`** sur une colonne texte
indexée (Title), la forme déjà prouvée sans avertissement dans l'appli ; quand la clé exacte est un ID, `=` sur une globale ;
jamais de valeur de portée (With, As, paramètre) dans un prédicat envoyé à SharePoint ; jamais de `LookUp` d'une liste dans
un `With`/`ForAll` ; le reste se fait en local sur la collection lue.

| Groupe (Studio) | Cause exacte | Réécriture | Correctifs |
|---|---|---|---|
| Scr_Etage 24 (OnVisible, eta_btnCharger, eta_btnVoir : 3 × 4 requêtes × 2) | `lire_j(k)`, `lire_d(k)` : `Sort(Filter(journal / détails Heloise, StartsWith(…, k)), ID, Desc)` avec `k` de `With` | `StartsWith(Title, gEtageVu)` / `StartsWith(Room_Number, gEtageVu)` (POST) et `gCleEtage` (lecture d'étage), globales posées juste avant (vérifié dans la sortie : `Set(gCleEtage, k)` précède les 3 lectures) | PA-1e-a/b/c (`rounds/T15/F/t15.py` l. 85 et 96, essai T15 l. 194) |
| Scr_Relire 12 (rel_btnEcrire) | 5 `LookUp(index, Title = f && … Valeur = Trim(r.…))` dans des `With` + `With({frais: LookUp('HEL-ISE', ID = gLocalID)})` | index : une lecture `ClearCollect(colIdxEt, Filter(index, StartsWith(Title, gIdxCle)))`, puis tout en local ; fiche : `Set(gIseFrais, LookUp(…))` avant le With | PA-1i (idx_maj), A6b de SP (= CODE-A6b, accord) |
| Scr_Utilisation 12 (uti_btnGo) | `LookUp('HEL-ISE', ID = u.ID)` + 5 LookUp de l'index, dans le `ForAll` | avant le ForAll : `Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu)))` (SP-5a) et lecture de l'index de l'étage `StartsWith(Title, gIdxCle)` ; dans le ForAll : `LookUp(gIseUti, …)`, `LookUp(colIdxEt, …)` (locaux) | SP-5a, PA-1u-a, PA-1u-c, PA-1i |
| Scr_ProjParam 2 (prm_btnEnregistrer) | `With({f: LookUp('MIHA - Paramètres', ID = r.Id)})` | `Set(gPrmId, r.Id); … With({f: First(Filter('MIHA - Paramètres', ID = gPrmId))})` | PA-D1 (`rounds/T20/F/t20.py` l. 351-352) |
| Scr_ProjMaj 4 (pmj_btnEnregistrer ×2+, pmj_btnRejouer) | `With({f: LookUp('Liste des projets', ID = b.ID)})` ; appels `ProjOuvrir(b.ID)`, `ProjOuvrir(d.Value)` | `Set(gProjMajId, b.ID); IfError(With({f: First(Filter(…, ID = gProjMajId))})` ; ProjOuvrir corrigé (ligne suivante) | PA-D2 + PA-D3/4/5 |
| App 4 (ProjOuvrir) | `Filter(journal des projets / Exports MIHA, Projet.Id = idSp)` : paramètre d'UDF | `Set(gProjOuvreId, idSp)` en tête de l'UDF de comportement, puis `Projet.Id = gProjOuvreId` | PA-D3, PA-D4, PA-D5 (`rounds/T21/F/t21_a.py` l. 357-362) |
| App 1 (« prédicat valeur littérale ») | `ProjCherche` : `Filter(colProj, false)` | `FirstN(colProj, 0)` (même type, table vide) | PA-D6 (`t21_a.py` l. 242) |
| Scr_Projets 6 (OnVisible, prj_btnLiLigne, prj_btnVuPrec, prj_btnVuSuiv) | appels de ProjOuvrir (paramètre dans le prédicat) | disparaissent avec PA-D3/4/5 (plus de paramètre dans les prédicats de l'UDF) | idem |

Pourquoi pas `StartsWith` pour les projets : le journal des projets a bien un Title `Num & " · " & Champ`
(`Scr_ProjMaj.yaml:1650`), mais les 2 lignes existantes n'ont pas été vérifiées et « Exports MIHA » est une bibliothèque
remplie par un flux (Title non garanti) ; la clé exacte est l'ID du projet : `Projet.Id = <globale>` est la bonne forme
délégable ici. Variante StartsWith possible pour le journal seulement (`StartsWith(Title, num & " · ")`), à décider si le
test Studio montrait encore un avertissement.

**Test qui tranche (dans Studio, après collage, lecture seule)** : Vérificateur d'application > Revérifier tout >
Formules = **0** (aujourd'hui 65). Puis, par groupe :
1. Étage : ouvrir CHJ/A/N00 avec « Historique » : la frise montre les mêmes changements qu'avant (34 au relevé T15) ;
   eta_btnCharger, eta_btnVoir : idem.
2. Projets : ouvrir un projet ayant du journal (les 2 lignes de test) : le journal et les justificatifs s'affichent ; « Vue
   précédente/suivante » ; « Mise à jour » puis « Annuler » ; ProjParam : ouvrir un réglage et « Annuler ».
3. Relire et Utilisation (écritures) : par Anand seulement, sur un local de test choisi par lui ; contrôle avant/après par
   une étiquette temporaire `CountRows(Filter(colIdxEt, Title = gIdxCle))` et la lecture REST de l'index (rôle SP) :
   aucune ligne en double, N et M2 cohérents.
Contrôle statique déjà fait : P09 du contrôleur CODE = 0 sur `PA/regen/app`.

## 2. Point (2) — Fusion PA-1 / PA-2 / PA-3 / SP-4 (index de recherche) : un seul correctif

Accord sur le fond avec SP-4 (retrait avec la surface d'AVANT, report d'une surface seule changée, échec signalé), et avec
la structure de SP-4b/SP-4c (`locIdxOk`, message) et SP-5 (contrôle « Modifié », note par local, journal en attente). Le
correctif unique = SP-4a, SP-4b, SP-4c, SP-5a, SP-5b **avec deux amendements PA** (appliqués par `pa_correctifs.py` après SP) :
1. **PA-1i** : la fonction `idx_maj` de SP (`With({idxEt: Filter(index, Title = f)})`, puis `LookUp(idxEt, Lower(Valeur) = …)`)
   est remplacée par la version PA (texte complet : `IDX_MAJ_PA` dans `pa_correctifs.py`). Raisons : (a) `f` est une valeur
   de portée dans un prédicat envoyé à SharePoint, et la consigne d'Anand demande `StartsWith` ; (b) dans un `With`, rien ne
   garantit que `idxEt` soit une table déjà lue : si Studio recompose la requête, `Lower(Valeur)` la rend non délégable
   (avertissement de plus). Version PA : `Set(gIdxCle, <étage>); Set(gIdxLu, IfError(ClearCollect(colIdxEt,
   Filter(index, StartsWith(Title, gIdxCle))); true, Clear(colIdxEt); false))`, recherche locale `LookUp(colIdxEt, Title = f &&
   Nature = … && Lower(Valeur) = Lower(Trim(v)))`, chaque `Patch`/`Remove`/création répété dans `colIdxEt` (plusieurs locaux du
   même étage dans un ForAll), garde `If(!gIdxLu || <étage du code> <> gIdxCle, false, …)` : si la lecture a échoué ou si le
   local n'est pas de l'étage lu, **rien n'est écrit** et la fonction rend false (→ « index non mis à jour »), au lieu de créer
   des doublons. Signature inchangée + `lire=True` (False quand la lecture est faite avant un ForAll, où `Set` est interdit).
2. **PA-1u-a / PA-1u-c** (Utilisation) : lecture de l'index de l'étage avant le ForAll, à côté de la lecture `gIseUti` de
   SP-5a, et appel `idx_maj(…, lire=False)`.
Les m² par service (PA-3) sont justes par construction (retrait avec `sav`, ajout avec `surf`, report d'écart), le message
(PA-2) vient de SP-4c / SP-5b. Effet visible : un message seulement en cas d'échec. Test : celui du §1.2 (3).

## 3. Point (3) — COORD-1 : panneau des influences coupé (correctif précis, rendu inchangé pour un titre court)

Preuve que Studio accepte les deux mécanismes au collage : son propre export `src/screens/Screen2.pa.yaml` l. 5-6 et 23-24
(`Control: Gallery@2.15.0` / `Variant: VariableHeight`) et `src/screens/Scr_Doc_Mngt.pa.yaml` l. 1586 (`AutoHeight: =true` sur
Label@2.5.1). Correctif dans `rounds/T13/A/a_t13.py` (scr_influences), 11 remplacements COORD-1a à COORD-1k :
- titre `inf_lblFeuilleT` : `AutoHeight='=true'` (une ligne : hauteur naturelle ≈ 30 px < 48, rien ne bouge ensuite) ;
- `inf_lblFeuilleS` : Y = `Max(202, inf_lblFeuilleT.Y + inf_lblFeuilleT.Height + 2)` → 202 pour un titre d'une ligne (inchangé),
  descend sous un titre de deux lignes (AM : 468 px pour 380 disponibles, mesuré par `AP/largeur.py`) ;
- `inf_galVal` : Y = `inf_lblFeuilleS.Y + 26` (= 228 inchangé), Height = `500 - inf_lblFeuilleS.Y - 26` (= 272 inchangé),
  variante `VariableHeight`, `ShowScrollbar` true (visible seulement si les valeurs dépassent : à vérifier en aperçu) ;
- ligne de valeur : `inf_lblVLib` en `AutoHeight` avec Y = `Max(0, (34 - Self.Height) / 2)` (une ligne : centré comme
  aujourd'hui) ; `inf_lblVCode`, `inf_lblVTag`, `inf_btnV` : Height = `Max(34, inf_lblVLib.Height)` ; `inf_imgRadio` :
  Y = `(Max(34, inf_lblVLib.Height) - 20) / 2` (= 7 aujourd'hui). Une valeur d'une ligne garde 34 px ; AM1 (3 lignes) prend
  ≈ 63 px sans chevauchement ;
- COORD-1k : `val_tpl = val_tpl[1:] + val_tpl[:1]` : avec une hauteur calculée, `tools/miha.py` `_premier_plan` ne remonte plus
  le bouton de ligne (il ne lit que des ordonnées numériques) ; le mettre dernier à la source redonne l'ordre actuel
  (`inf_btnV` dernier enfant). Sans cela, `verif_studio` signale « rectangle de ligne inf_btnV sous 4 décors » (constaté au
  premier passage).
`rounds/T14/F/optim.py:243-244` (Text de FeuilleT/FeuilleS) reste valable (remplacement par propriété). Effet visible : seulement
pour les titres et libellés longs (c'est la correction). Repli si Studio refusait la variante au collage : garder 'Vertical'
et `TemplateSize = With({n: Max(ForAll(Filter(colRefInfl, CodeFamille = locFam), RoundUp(LargeurTexte('LibelléCourt', 11, false) / 216, 0)), Value)}, If(n <= 1, 34, 14 + 19 * n))`
(hauteur de la plus longue valeur de la famille ; `LargeurTexte` existe dans App.Formulas).
Test : Studio, aperçu, CHJ/D/N01/037, thème sombre, famille AM (cas de la capture) puis une famille courte (rendu identique
à aujourd'hui, à comparer en capture), puis clic sur AM1 (la ligne entière est cliquable).

## 4. Point (4) — Cadres de focus après un clic souris (AP-3, CODE-2)

Je retire mon avis du tour 1 (« le cadre apparaît aussi au clic ») : non vérifié, et l'essai 3 du coordinateur dans Studio
(`COORD/ESSAIS_STUDIO.md`) montre, pour une galerie, qu'**un clic souris n'affiche aucun cadre** ; seul Tab le montre. Pour
une étiquette cliquable, le comportement n'a pas été essayé : le cadre apparaît au moins au clavier (changement visible pour
les utilisateurs du clavier seulement si le clic n'en montre pas). L'accessibilité est désormais traitée par la passe finale
d'assemblage (recette retenue dans `ESSAIS_STUDIO.md`) : je ne la reprends pas.

## 5. Réponses aux autres experts

**SP**
- SP-1 : accord, A (effet visible = la correction : la bascule d'Extraction et de Pulsion n'a plus d'état « vide », les
  données n'en ont aucune, 56 341 faux + 903 vrais). SP-1c (Blank écrit si vide) : accord.
- SP-2 : accord, A (journal ligne par ligne, rien d'effacé avant écriture). PA-14 (journal non rejouable dans Utilisation)
  y est fusionné ; je n'y ajoute que le renommage de la demande Heloise (PA-14a/b).
- SP-3 : accord, A. « Protection électrique » éventuelle : B (Anand).
- SP-4, SP-5 : fusionnés avec PA-1/2/3 (§2), A ; contrôle « Modifié » avant écriture dans Utilisation : A (correction).
- SP-6 (= PA-13) : accord, A.
- SP-7 : désaccord sur l'urgence : aucun lot 3 n'existe (aucune lecture « tronquée » possible aujourd'hui) ; C, à rouvrir avec
  le relevé du nombre de lignes par site et lot (rôle SP, REST).
- SP-8 : C/D (données, proposition seulement). SP-9 : information. SP-11 (= AP-20) : accord, bruit ; mais la consigne
  « 0 partout » visera aussi les 24 « lignes récupérées » : hors de mon rôle (performances), à trancher par Anand (B).
- SP-10 : désaccord argumenté (§1.1) : la forme est délégable, la valeur de portée ne l'est pas pour Studio ; vrai risque
  sur l'index et HEL-ISE. Correctif : §1.2.
- SP-12 : accord, B (Anand). SP-13 : accord.

**AP**
- AP-1 : A (couleur de focus en sombre : correction). AP-2, AP-4, AP-18 : B (couleurs de la charte, Anand).
- AP-3, AP-7, AP-8, AP-9, AP-17, AP-19 : passe finale d'accessibilité (consigne du coordinateur) : je n'en juge plus.
- AP-5 : accord pour mesurer d'abord (C tant que non mesuré). AP-6 : A. AP-12 : C (garder DelayOutput faux : les 6 champs
  servent au calcul en direct) ; si Anand exige 0 en performances, B. AP-13 (= CODE-5) : A. AP-14 : D (plus tard).
  AP-15 (= CODE-6) : accord. AP-20, AP-21, AP-22 : accord (bruit ; les 6 ForAll écrivent par nature).
- COORD-1 (question posée à PA et AP) : ma proposition est au §3 ; AP peut confirmer le rendu par `AP/largeur.py`.

**CODE**
- CODE-1 : accord, A (assemblage écrit + contrôleur en barrière ; mes correctifs et ceux de SP s'y appliquent avant la passe
  finale). CODE-3, CODE-4, CODE-5 : A. CODE-7 (= PA-20) : A (PA-20 dans le script). CODE-8 : accord, A (dans le script).
- CODE-9, CODE-10 : accord sur le constat ; C (lenteur mesurée nulle part comme gênante) sauf avis d'AP.
- CODE-12 : désaccord partiel : « aucun défaut » est faux pour R23 (Ungroup) : `ele_galDet` et `his_galAn` montrent une ligne
  vide (PA-8, preuve `Scr_Elements.yaml:476`, `Scr_Historique.yaml:483`) ; les 13 autres Ungroup restent du bruit.
- Règle P09 de CODE : je l'adopte comme barrière (elle reproduit les 65 et l'historique) ; elle m'a fait corriger ma règle
  du tour 1 (un LookUp de liste dans un With est signalé même avec une globale).

**COORD** : COORD-1 au §3.

## 6. LISTE FINALE

### A — à appliquer maintenant (bug ou risque réel ; aucun effet visible, ou un effet qui EST la correction)
Remplacements exacts : annexe (générée depuis `pa_correctifs.py`) et `SP/correctifs_source.py` pour les items SP.
Ordre d'application : liste SP, puis liste PA (deux amendements PA portent sur le texte produit par SP-5).

| Id | Défaut | Fichier(s) | Effet visible | Test |
|---|---|---|---|---|
| PA-1e (a,b,c) | 24 avertissements Étage ; historique d'étage tronqué au-delà de 2 000 lignes de journal | `rounds/T15/F/t15.py`, `rounds/T15/F/essai.py` | aucun | Formules Scr_Etage = 0 ; frise de CHJ/A/N00 identique ; essai T15 OK (fait) |
| PA-1i + PA-1u (a,c) + SP-4a/b/c + SP-5a/b + A6b | index : doublons, m² faux, échec muet ; Utilisation : local lointain non trouvé, pas de contrôle de conflit ; 24 avertissements | `tools/miha_t12.py`, `rounds/T13/A/a_t13.py` | message en cas d'échec seulement | Formules Relire = Utilisation = 0 ; §1.2 (3) |
| PA-D1 à PA-D6 | 17 avertissements du module Projets ; journal d'un projet tronqué au-delà de 2 000 lignes | `rounds/T20/F/t20.py`, `rounds/T21/F/t21_a.py` | aucun | Formules ProjParam = ProjMaj = Projets = App = 0 ; §1.2 (2) |
| PA-4 (a-d) | fiche : « Aucun élément », « aucune encodée » après une lecture en échec ; projet du local précédent | `rounds/T14/F/optim.py`, `rounds/T14/F/essai.py`, `rounds/T13/A/a_t13.py` | en cas d'échec : « Éléments non lus : rouvrez le local », « Influences non lues… », rubrique Projet vide | hors ligne (outils du navigateur), ouvrir un local ; en ligne : rendu inchangé |
| PA-5 | local inexistant : fiche vide « à compléter » sans explication | `rounds/T13/A/a_t13.py` | titre « 999 · absent de HEL-ISE » dans ce seul cas | « Aller à » 999 sur CHJ/A/N00 ; un local réel : titre inchangé |
| PA-6 (a-f) | rail des 5 sous-écrans (Éléments, Historique, Influences, Relire, Utilisation) : un autre métier ne change que l'étiquette | `tools/miha_t12.py`, `rounds/T13/A/a_t13.py`, `rounds/T13/B/t13b.py`, `rounds/T16/F/t16.py` | le clic ouvre la coupe du site avec ce métier (comme « Rester sur » ailleurs) : correction, à signaler | Influences → rail « Sécurité incendie » : la coupe s'ouvre |
| PA-7 | garde qui repart seule vers le choix du pôle au retour par la marque | `tools/miha_t12.py` | la garde reste au retour (intention écrite l. 454) | cliquer « Locaux » dès « PRÊT », revenir par la marque : la garde reste |
| PA-8 (a-d) | ligne vide « à compléter » dans le détail d'un élément ; puce vide dans « Année » (leçon 12) | `rounds/T13/B/t13b.py`, `rounds/T16/F/t16.py` | les lignes vides disparaissent | élément sans PDF ni listing ; local sans historique |
| PA-14 (a,b) | renommage de la demande Heloise (M00xx) avalé | `tools/miha_t12.py` (après SP-5) | message seulement en cas d'échec | relecture du message ; essai réel par Anand |
| PA-17 | « 0 locaux ont des éléments » si la liste n'a pas été lue | `rounds/T13/B/t13b.py` | texte « Liste des locaux ayant des éléments non lue. » en cas d'échec | hors ligne, ouvrir Éléments d'un local sans élément |
| PA-20 (= CODE-7) | variables de contexte de Scr_ProjMaj posées seulement par Navigate (leçon 6) | `rounds/T21/F/t21_a.py` | aucun | collage sans « nom inconnu » ; R10 = 0 (fait) |
| CODE-8 | division par `Total` vide dans une galerie vide (leçon 13) | `rounds/T21/F/t21_a.py` | aucun | R24 = 0 (fait) |
| COORD-1 (a-k) | titre et valeurs du panneau des influences coupés | `rounds/T13/A/a_t13.py` | seulement pour les textes longs : c'est la correction | §3 |
| SP-1, SP-2, SP-3, SP-6 | voir SP | voir `SP/correctifs_source.py` | SP-1 : bascule à deux états (correction) | `SP/controle_sp.py` OK sur ma régénération |
| CODE-1, CODE-3, CODE-4, CODE-5 (= AP-13), AP-1, AP-6 | voir CODE / AP | voir leurs dossiers | voir eux | contrôleur CODE |

### B — effet visible discutable : accord d'Anand nécessaire
- PA-9 : griser recherche, fil, marque et rail pendant une modification (perte silencieuse de saisie aujourd'hui).
- PA-15 : marquer « Locaux » dans le rail du tableau de bord (ou rétablir l'entrée « tdblocaux », cf. CODE-3).
- PA-16 : remettre le mode « Locaux » de l'étage hors de la tuile Services (ou bouton Locaux/Services).
- AP-2, AP-4, AP-18 (couleurs), SP-12 (retirer 18 sources et 7 flux), SP-3 « Protection électrique », AP-12 si l'objectif
  « 0 en performances » s'applique aussi aux 6 « entrées de texte inefficaces ».

### C — bruit ou à vérifier avant tout changement (raison)
- PA-10 : absorbé par PA-D3/4/5 (plus rien à faire si Formules = 0).
- PA-11 : lectures plafonnées sans contrôle : toutes sous 2 000 aujourd'hui (étage 201, BU 402) ; garde à ajouter quand SP aura
  relevé les volumes par site et lot (avec SP-7).
- PA-12 (étages absents des BU), PA-18 (valeur normale absente), PA-21 (colBU.Bloc) : à vérifier dans Studio, manipulations au
  tour 1 (`CONSTATS.md`), pas de correctif sans constat.
- PA-19 (délais des chargements), PA-22 (drapeau du retour au tableau), PA-23 (8 variables non lues : décision coordinateur,
  avec CODE-6/AP-15), PA-24 (relire `colErreurs` : méthode).
- SP-7, SP-8, SP-11 / AP-20, AP-21, AP-22, CODE-9, CODE-10, et les 13 Ungroup sans ligne vide possible (CODE-12).

### D — plus tard (déjà décidé par Anand)
- Tailles de texte minimum 11. AP-14 (lectures successives du module Projets). Accessibilité : passe finale d'assemblage
  (recette `COORD/ESSAIS_STUDIO.md`), dont AP-3/CODE-2.

## 7. Risques et points à vérifier dans Studio (honnêtement)
- La règle « valeur de portée / LookUp dans un With » est déduite (témoins + calage CODE), non publiée : seul « Revérifier
  tout » prouve le 0. Si un avertissement restait sur `First(Filter(…, ID = <globale>))`, remplacer par
  `Set(g…, LookUp(…))` placé hors de tout With (forme A6b), puis `With({f: g…}, …)`.
- `Patch(liste, x, …)` avec `x` lu dans une collection (colIdxEt, gIseUti) : forme courante (ID conservé), déjà utilisée par
  l'appli (`Patch('HEL-ISE', frais, …)`) ; à confirmer par le premier essai d'écriture d'Anand.
- COORD-1 : `ShowScrollbar` (visible seulement en cas de débordement ?) et hauteur naturelle d'un titre d'une ligne (≈ 30 px
  supposés < 48) : à regarder en aperçu ; repli décrit au §3.
- Essais T21 A/B (instantanés v9) et T16 F l. 457 à remettre à jour après application (ils comparent à l'ancien texte).

## Annexe — remplacements exacts de la liste PA (générée depuis `pa_correctifs.py` ; chaque « avant » est trouvé exactement une fois)

À appliquer APRÈS `SP/correctifs_source.py` (PA-1u-a et PA-1u-c portent sur le texte écrit par SP-5a). PA-1i remplace la
fonction `idx_maj` écrite par SP-4a (`IDX_MAJ_APRES` de SP) par le texte ci-dessous (sans SP : remplacer la fonction
d'origine `tools/miha_t12.py` l. 1182-1195, texte `IDX_MAJ_AVANT` de SP, par ce même texte).

### PA-1i — `tools/miha_t12.py`, nouvelle fonction idx_maj
```python
def idx_maj(code, av_nom, ap_nom, av_serv, ap_serv, surf, surf_av=None, lire=True):
    """Tient à jour l'index de recherche pour un local dont le nom, le service ou la surface change (T25 : SP-4, PA-1 à PA-3 ;
    consigne du 10/12 11 h 16 « pour la délégation utiliser startwith »). UNE lecture délégable des lignes de l'étage :
    Filter(index, StartsWith(Title, gIdxCle)) avec une variable GLOBALE (forme de Filter('HEL-ISE', StartsWith(Title, gCleEtage)),
    sans avertissement), dans la collection colIdxEt ; recherche locale sans casse (comme SharePoint) ; chaque écriture est
    répétée dans colIdxEt (plusieurs locaux du même étage dans un ForAll). Retrait avec la surface d'avant (surf_av), ajout avec
    celle d'après (surf) ; surface seule changée : l'écart est reporté. lire=False : l'appelant a fait la lecture hors du ForAll
    (Set(gIdxCle, …) ; Set(gIdxLu, IfError(ClearCollect(colIdxEt, …); true, …))). Rend true si tout s'est écrit, false sinon."""
    sav = surf_av or surf

    def un(nature, av, ap):
        def cherche(v):
            return f'LookUp(colIdxEt, Title = f && Nature = "{nature}" && Lower(Valeur) = Lower(Trim({v})))'

        def ecrit(chg):
            return f'Patch({IDX}, x, {chg}); Patch(colIdxEt, x, {chg})'
        seule = '' if surf_av is None else (
            f', Coalesce({surf}, 0) <> Coalesce({sav}, 0) && !IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", '
            f'With({{x: {cherche(ap)}}}, If(!IsBlank(x), ' + ecrit(f'{{M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0) - Coalesce({sav}, 0)}}') + '))')
        return (f'If(Lower(Trim({av})) <> Lower(Trim({ap})), '
                f'If(!IsBlank(Trim({av})) && Upper(Trim({av})) <> "NA", With({{x: {cherche(av)}}}, If(!IsBlank(x), If(x.N <= 1, Remove({IDX}, x); Remove(colIdxEt, x), '
                + ecrit(f'{{N: x.N - 1, M2: Coalesce(x.M2, 0) - Coalesce({sav}, 0)}}') + ')))); '
                f'If(!IsBlank(Trim({ap})) && Upper(Trim({ap})) <> "NA", With({{x: {cherche(ap)}}}, If(IsBlank(x), '
                f'Collect(colIdxEt, Patch({IDX}, Defaults({IDX}), {{Title: f, Site: Index(p, 1).Value, Bloc: Index(p, 2).Value, Etage: Index(p, 3).Value, '
                f'Nature: "{nature}", Valeur: Trim({ap}), N: 1, M2: Coalesce({surf}, 0), Lot: lot}})), '
                + ecrit(f'{{N: x.N + 1, M2: Coalesce(x.M2, 0) + Coalesce({surf}, 0)}}') + f'))){seule})')
    cle = f'Left({code}, Len({code}) - Len(Last(Split({code}, "/")).Value) - 1)'
    lecture = (f'Set(gIdxCle, {cle}); Set(gIdxLu, IfError(ClearCollect(colIdxEt, Filter({IDX}, StartsWith(Title, gIdxCle))); true, '
               'Clear(colIdxEt); false)); ') if lire else ''
    return (lecture + f'If(!gIdxLu || {cle} <> gIdxCle, false, IfError(With({{f: gIdxCle}}, '
            f'With({{p: Split(f, "/"), lot: Coalesce(First(Filter(colIdxEt, Title = f)).Lot, 1)}}, '
            + un('Service', av_serv, ap_serv) + '; ' + un('Nom', av_nom, ap_nom) + ')); '
            f'RemoveIf(colIdx, Site = First(Split({code}, "/")).Value); RemoveIf(colIdxLus, Value = First(Split({code}, "/")).Value || Value = "*"); true, false))')
```

### PA-1e-a — `rounds/T15/F/t15.py` (1 occurrence)
Avant :
```
Concurrent(' + lire_j('k') + ', ' + lire_d('k') + ')); '
```
Après :
```
Concurrent(' + lire_j('gEtageVu') + ', ' + lire_d('gEtageVu') + ')); '
```

### PA-1e-b — `rounds/T15/F/t15.py` (1 occurrence)
Avant :
```
If(gHistLire, {lire_j("k")}), If(gHistLire, {lire_d("k")})); '
```
Après :
```
If(gHistLire, {lire_j("gCleEtage")}), If(gHistLire, {lire_d("gCleEtage")})); '
```

### PA-1e-c — `rounds/T15/F/essai.py` (1 occurrence)
Avant :
```
fx.count("StartsWith(Title, k)), ID, SortOrder.Descending)); Set(gHistE1") == 2
```
Après :
```
fx.count("StartsWith(Title, gEtageVu)), ID, SortOrder.Descending)); Set(gHistE1") == 1 and fx.count("StartsWith(Title, gCleEtage)), ID, SortOrder.Descending)); Set(gHistE1") == 1
```

### PA-1u-a — `tools/miha_t12.py` (1 occurrence)
Avant :
```
"Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu))); "
```
Après :
```
"Set(gIseUti, Filter('HEL-ISE', StartsWith(Title, gEtageVu))); Set(gIdxCle, Left(gEtageVu, Len(gEtageVu) - 1)); Set(gIdxLu, IfError(ClearCollect(colIdxEt, Filter('MIHA - Index de recherche', StartsWith(Title, gIdxCle))); true, Clear(colIdxEt); false)); "
```

### PA-1u-c — `tools/miha_t12.py` (1 occurrence)
Avant :
```
'u.ServApres', 'r.Surface') + ', ' +
```
Après :
```
'u.ServApres', 'r.Surface', lire=False) + ', ' +
```

### PA-14a — `tools/miha_t12.py` (1 occurrence)
Avant :
```
"IfError(Patch('Heloise - Room Change Request', dem, {Item_ID: num}), false); "
```
Après :
```
"UpdateContext({locRenOk: IfError(Patch('Heloise - Room Change Request', dem, {Item_ID: num}); true, false)}); "
```

### PA-14b — `tools/miha_t12.py` (1 occurrence)
Avant :
```
" Journal incomplet : « Réécrire le journal » sur la fiche du local.")
```
Après :
```
" Journal incomplet : « Réécrire le journal » sur la fiche du local.") & If(locRenOk, "", " Demande Heloise restée « MIHA » : à renommer " & num & ".")
```

### PA-4a — `rounds/T14/F/optim.py` (1 occurrence)
Avant :
```
Set(gProjCle, gCleLocal), Set(gProjCle, \"\")), "
```
Après :
```
Set(gProjCle, gCleLocal), Set(gProjet, Blank()); Set(gProjCle, \"\")), "
```

### PA-4b — `rounds/T14/F/essai.py` (1 occurrence)
Avant :
```
l1.count('Set(gProjCle, gCleLocal), Set(gProjCle, ""))') == 3
```
Après :
```
l1.count('Set(gProjCle, gCleLocal), Set(gProjet, Blank()); Set(gProjCle, ""))') == 3
```

### PA-4c — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
t_elem = ('If(IsEmpty(colElem), "Aucun élément dans HEL-Element", 
```
Après :
```
t_elem = ('If(gElemCle <> gCleLocal && IsBlank(gCharge), "Éléments non lus : rouvrez le local", IsEmpty(colElem), "Aucun élément dans HEL-Element", 
```

### PA-4d — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
t_infl = f'If(!gInflLu, "Lecture du référentiel…", {INFL_RESUME})'
```
Après :
```
t_infl = f'If(!gInflLu, "Lecture du référentiel…", gInflCle <> gCleLocal && IsBlank(gCharge), "Influences non lues : rouvrez le local", {INFL_RESUME})'
```

### PA-5 — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
lbl(f'=gNav.Local & " · " & Coalesce({LOCAL}.\'Nom local\', "sans nom")'
```
Après :
```
lbl(f'=gNav.Local & " · " & With({{l: {LOCAL}}}, If(IsBlank(l) && IsBlank(gCharge), "absent de HEL-ISE", Coalesce(l.\'Nom local\', "sans nom")))'
```

### PA-6a — `tools/miha_t12.py` (1 occurrence)
Avant :
```
    fin = 'Set(gDlgMetier, ThisItem.Cle)' if dialogue else 'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle}))'
```
Après :
```
    # T25 PA-6 : mode 'coupe' pour les sous-écrans d'un local (site choisi, pas de dialogue) : on va à la coupe du site
    fin = ('Set(gDlgMetier, ThisItem.Cle)' if dialogue is True else
           'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); Set(gMsg, ""); Navigate(Scr_Coupe, ScreenTransition.None)' if dialogue == 'coupe' else
           'Set(gNav, Patch(gNav, {Metier: ThisItem.Cle}))')
```

### PA-6b — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
('"Influences externes"', None)]) + rail(P, 'true', False)
```
Après :
```
('"Influences externes"', None)]) + rail(P, 'true', 'coupe')
```

### PA-6c — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
('"Relire"', None)]) + rail(P, 'true', False)
```
Après :
```
('"Relire"', None)]) + rail(P, 'true', 'coupe')
```

### PA-6d — `rounds/T13/B/t13b.py` (1 occurrence)
Avant :
```
('"Éléments"', None)]) + T.rail(P, 'true', False)
```
Après :
```
('"Éléments"', None)]) + T.rail(P, 'true', 'coupe')
```

### PA-6e — `rounds/T16/F/t16.py` (1 occurrence)
Avant :
```
T.entete(P, _fil()) + T.rail(P, 'true', False)
```
Après :
```
T.entete(P, _fil()) + T.rail(P, 'true', 'coupe')
```

### PA-6f — `tools/miha_t12.py` (1 occurrence)
Avant :
```
('"Changer l\'utilisation"', None)]) + rail(P, 'true', False)
```
Après :
```
('"Changer l\'utilisation"', None)]) + rail(P, 'true', 'coupe')
```

### PA-7 — `tools/miha_t12.py` (1 occurrence)
Avant :
```
Set(gNav, Patch(gNav, {{Metier: "{k}"}})); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))')
```
Après :
```
Set(gNav, Patch(gNav, {{Metier: "{k}"}})); If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))')
```

### PA-8a — `rounds/T13/B/t13b.py` (1 occurrence)
Avant :
```
        'Ungroup(Table('

```
Après :
```
        'Ungroup(Filter(Table('

```

### PA-8b — `rounds/T13/B/t13b.py` (1 occurrence)
Avant :
```
        '), r))))')
```
Après :
```
        '), !IsEmpty(r)), r))))')
```

### PA-8c — `rounds/T16/F/t16.py` (1 occurrence)
Avant :
```
an_items = ('=Ungroup(Table({r: Table({k: "", L: "Toutes"})}, '
```
Après :
```
an_items = ('=Ungroup(Filter(Table({r: Table({k: "", L: "Toutes"})}, '
```

### PA-8d — `rounds/T16/F/t16.py` (1 occurrence)
Avant :
```
CountIf(colHist, An = a.Value)})}), r)')
```
Après :
```
CountIf(colHist, An = a.Value)})}), !IsEmpty(r)), r)')
```

### PA-17 — `rounds/T13/B/t13b.py` (1 occurrence)
Avant :
```
f'CountRows(Distinct(colElCodes, Code)) & " locaux ont des éléments" & {sites_el} & "." & '
```
Après :
```
f'If(gElCodesLu, CountRows(Distinct(colElCodes, Code)) & " locaux ont des éléments" & {sites_el} & ".", '
                f'"Liste des locaux ayant des éléments non lue.") & '
```

### PA-20 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le}})',
```
Après :
```
f'locMajMsg: "", locMajErr: false, locMajFichier: "", locMajDateF: "", locMajEtape: "", locMajLe: {QJ}.Le, '
                      f'locMajMode: Coalesce(locMajMode, "maj"), locMajRetour: locMajRetour, locMajProjet: locMajProjet}})',
```

### CODE-8 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
'If(ThisItem.Total = 0, 0, RoundDown(36 * ThisItem.N / ThisItem.Total, 0))'
```
Après :
```
'RoundDown(36 * ThisItem.N / Max(ThisItem.Total, 1), 0)'
```

### PA-D1 — `rounds/T20/F/t20.py` (1 occurrence)
Avant :
```
'Set(gCharge, "Enregistrement du réglage…"); '
    f'IfError(With({{f: LookUp({LISTE}, ID = r.Id)}}, '
```
Après :
```
'Set(gCharge, "Enregistrement du réglage…"); Set(gPrmId, r.Id); '
    f'IfError(With({{f: First(Filter({LISTE}, ID = gPrmId))}}, '
```

### PA-D2 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
'IfError(With({f: LookUp(‹LP›, ID = b.ID)}, If(IsBlank(f), 
```
Après :
```
'Set(gProjMajId, b.ID); IfError(With({f: First(Filter(‹LP›, ID = gProjMajId))}, If(IsBlank(f), 
```

### PA-D3 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, ""); '
```
Après :
```
'ProjOuvrir(idSp: Number): Void = {Set(gProjVueErreur, ""); Set(gProjOuvreId, idSp); '
```

### PA-D4 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
Filter(‹LJ›, Projet.Id = idSp)
```
Après :
```
Filter(‹LJ›, Projet.Id = gProjOuvreId)
```

### PA-D5 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
Filter(‹BX›, Projet.Id = idSp)
```
Après :
```
Filter(‹BX›, Projet.Id = gProjOuvreId)
```

### PA-D6 — `rounds/T21/F/t21_a.py` (1 occurrence)
Avant :
```
Filter(colProj, false)
```
Après :
```
FirstN(colProj, 0)
```

### COORD-1a — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
VerticalAlign='=VerticalAlign.Top', Role='=TextRole.Heading2')},
```
Après :
```
VerticalAlign='=VerticalAlign.Top', Role='=TextRole.Heading2', AutoHeight='=true')},
```

### COORD-1b — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
916, 202, 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},
```
Après :
```
916, f'Max(202, {P}_lblFeuilleT.Y + {P}_lblFeuilleT.Height + 2)', 418, 20, 10, '=gPal.Encre2', Visible=fv, Wrap='=false')},
```

### COORD-1c — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
'X': '=916', 'Y': '=228',
```
Après :
```
'X': '=916', 'Y': f'={P}_lblFeuilleS.Y + 26',
```

### COORD-1d — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
'Width': '=418', 'Height': '=272', 'TemplateSize': '=34', 'TemplatePadding': '=0', 'ShowScrollbar': '=false',
```
Après :
```
'Width': '=418', 'Height': f'=500 - {P}_lblFeuilleS.Y - 26', 'TemplateSize': '=34', 'TemplatePadding': '=0', 'ShowScrollbar': '=true',
```

### COORD-1e — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
}, val_tpl, 'Vertical')},
```
Après :
```
}, val_tpl, 'VariableHeight')},
```

### COORD-1f — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
{f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', 34,
```
Après :
```
{f'{P}_btnV': bouton(0, 0, 'Parent.TemplateWidth', f'Max(34, {P}_lblVLib.Height)',
```

### COORD-1g — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
gPal.HxAccentTexte, gPal.HxBouton)', 10, 7, 20, 20)},
```
Après :
```
gPal.HxAccentTexte, gPal.HxBouton)', 10, f'(Max(34, {P}_lblVLib.Height) - 20) / 2', 20, 20)},
```

### COORD-1h — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
lbl('=ThisItem.CodeComplet', 38, 0, 46, 34, 11,
```
Après :
```
lbl('=ThisItem.CodeComplet', 38, 0, 46, f'Max(34, {P}_lblVLib.Height)', 11,
```

### COORD-1i — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
lbl("=ThisItem.'LibelléCourt'", 86, 0, 216, 34, 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'")},
```
Après :
```
lbl("=ThisItem.'LibelléCourt'", 86, 'Max(0, (34 - Self.Height) / 2)', 216, 34, 11, '=gPal.Encre', Tooltip="=ThisItem.'LibelléCourt'", AutoHeight='=true')},
```

### COORD-1j — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
, 304, 0, 112, 34, 10, '=gPal.Encre2', Align='=Align.Right')},
```
Après :
```
, 304, 0, 112, f'Max(34, {P}_lblVLib.Height)', 10, '=gPal.Encre2', Align='=Align.Right')},
```

### COORD-1k — `rounds/T13/A/a_t13.py` (1 occurrence)
Avant :
```
    ]
    relire = ('Set(gMsg, ""); ClearCollect(colDiff
```
Après :
```
    ]
    val_tpl = val_tpl[1:] + val_tpl[:1]  # T25 COORD-1 : bouton de ligne au premier plan (hauteur calculée)
    relire = ('Set(gMsg, ""); ClearCollect(colDiff
```
