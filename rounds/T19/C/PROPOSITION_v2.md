# T19 — Équipe C, v2 (tour 2) : les totaux dans « Helora - Business Units »

9 décembre 2026, après les décisions d'Anand de 21 h 02 à 21 h 08.
Ce fichier remplace `PROPOSITION.md` (v1) là où ils diffèrent. La confrontation avec A, B et la spécification du flux est dans `CONFRONTATION.md`.
**EST.** marque une estimation. Aucun essai réel n'a été fait ici : ni Power Apps, ni SharePoint.

## 0. Ce qui a changé ce soir (faits, sources)

| Fait | Source |
|---|---|
| 13 colonnes `MIHA_*` créées dans « Helora - Business Units » et remplies sur les 402 lignes à 21 h 08 : NbLocaux, M2, NbSurface, ChampsRenseignes, ChampsApplicables, AmianteOui/Renseigne, DangereuxOui/Renseigne, RXOui/Renseigne, RF, CalculeLe | `docs/T12_journal_sharepoint.md`, dernière section |
| HEL-ISE : **57 419 lignes, 10 214 « Oui »**. Aucune ligne CHM : CON compte 3 475 lignes, dont 175 nouvelles. Clé de rattachement : colonne BU (`field_11`), « CHM/ » lu « CON/ » | idem |
| 10 212 locaux rattachés à une BU. **2 locaux sans BU** : Id 59004 « TEST » (BU « 29 ») et Id 59006 « Compacteur 1 » (BU « CHJ/PKG/S-2 ») | idem |
| Calcul de 21 h 08 : 112 539 m², remplissage 15,5 % (30 261 / 195 153), RF 244, amiante 3 sur 35 | `docs/FLUX_RECALCUL_BU.md` |
| **Le filtre `field_7 eq 'Oui'` est refusé par SharePoint** (seuil de 5 000, colonne non indexée) | idem |
| Flux de recalcul chaque nuit à minuit, spécifié | `docs/FLUX_RECALCUL_BU.md` |
| CHM = Constantinople (CON) ; budgets acceptés : 15 s à l'ouverture, 2 s ensuite ; pour un flux de plus : « on va voir, normalement pas besoin » | Anand, 21 h 06 |
| MIHA n'écrit HEL-ISE qu'en deux endroits, `Patch` dans `Scr_Relire` et dans `Scr_Utilisation`. Il ne supprime **jamais** un local (0 `Remove` sur HEL-ISE) | `v8/screens/*.yaml` (grep) |

**Ce qui tombe** :
- **Voie 1 améliorée (1d)** : son filtre serveur est refusé. Elle est sans objet pour le tableau, qui lit `colBU`.
- **États C1 à C3** de la maquette (lecture par tranches à l'ouverture) : dépassés.
- **Lignes en contexte** : les comptes de lignes et la note « hors périmètre » cessent d'être un problème de lecture. Le flux lit toutes les lignes ; la question devient où stocker ces chiffres (§2).

## 1. Avis d'architecte sur la voie des Business Units

- **Pour** :
  - l'ouverture du tableau ne lit plus HEL-ISE (402 lignes au lieu de 57 419) ;
  - des comptes, et aucun pourcentage : les sommes par bloc, site et groupe restent justes ;
  - `colBU` est déjà en mémoire depuis la garde ;
  - le calcul lourd se fait côté serveur, la nuit.
- **Contre** :
  - un stock de chiffres peut dériver : il faut le tenir à jour (§3) ;
  - les totaux vivent dans un référentiel. Écrire 402 lignes chaque nuit brouille son historique (« Modifié », versions) et expose le référentiel à des écritures automatiques (§3.2, remarque R2).
- **Décision** : je la retiens comme voie principale, avec quatre conditions :
  1. **MIHA corrige la ligne BU** à chaque écriture d'un local (§3.1) ;
  2. **le flux n'écrit que les lignes qui changent** ;
  3. **le tableau signale à l'ouverture les écritures faites hors de MIHA** (§3.3) ;
  4. **MIHA et le flux appliquent une seule règle, au caractère près** (CONFRONTATION §B).

## 2. Colonnes : les 13 créées, et ce qu'il manque pour les panneaux de A et B

| Panneau | Ce qu'il affiche | Colonnes déjà là | Manque |
|---|---|---|---|
| B, sites, blocs, bandeau | locaux existants, m² (n/N), remplissage % | NbLocaux, M2, NbSurface, ChampsRenseignes, ChampsApplicables | rien |
| A et B, risques | Oui, avec leur couverture « sur n renseignés » ; RF | AmianteOui/Renseigne, DangereuxOui/Renseigne, RXOui/Renseigne, RF | **MIHA_Risque** (P2) : nombre de locaux distincts à risque. Sans lui, on garde « réponses Oui » (B) |
| A, détail champ par champ (sa P1, ICE 25) | renseignés par champ, au groupe et par site | aucune | **MIHA_Champs** (P1), texte d'une ligne : 21 comptes de champs renseignés + 2 comptes applicables (Extraction et Pulsion cochées), préfixés de la version de la règle. Exemple de forme : `F1:n1;…;n21;e;p`. Ce sont des comptes : leur somme est juste. Une colonne au lieu de 23, pour ne pas charger le référentiel |
| B, « sur n lignes », sites sans local existant | lignes de toute la BU | aucune | **MIHA_Lignes** (P2), toutes lignes, « Non » comprises : le flux les lit déjà. Sert aussi à planifier une lecture à la demande (§5) |
| A, « BU seul » (locaux sans aucun champ) | locaux à 0 champ | aucune | **MIHA_SansChamp** (P2) |
| Honnêteté de l'affichage, et concurrence avec le flux | « corrigé par MIHA le … » | CalculeLe | **MIHA_MajLe** (P1), date de la dernière correction faite par MIHA (§3.1, §3.2) |
| Groupe : date du calcul, statut, contrôle, locaux sans BU, note « hors périmètre » (1 amiante, RF et surfaces sur des lignes non « Oui ») | une valeur pour tout le groupe | aucune | **Clés de `MIHA - Paramètres`** (la liste existe depuis 20 h 25), module « Locaux », non modifiables : `Locaux.TotauxCalculesLe`, `Locaux.TotauxStatut` (étape en cours, OK, Écart, Échec), `Locaux.TotauxControle`, `Locaux.SansBU`, `Locaux.HorsPerimetre`, `Locaux.EcartsCorriges` (lignes BU changées par le dernier recalcul : la mesure de la dérive) |
| B, surface par service | m² par service d'un site | aucune (pas dans la BU) | liste « par BU et service », §5 |

Toutes ces colonnes sont des comptes ou des dates. Elles demandent l'accord d'Anand (DECISIONS G.6), comme les 13 premières.

## 3. Maintien à jour

### 3.1 (a) MIHA écrit un local : correction de la ligne BU par différence

MIHA connaît l'avant et l'après :
- `Scr_Relire` : `frais`, relu juste avant l'écriture, et `r`, rendu par le `Patch` ;
- `Scr_Utilisation` : nom et service, avant et après, pour chaque local.

La part d'un local dans sa BU (`Contrib`) se calcule avec la règle du flux (§6.1). La ligne BU reçoit `après − avant`, champ par champ. Elle est relue juste avant le `Patch`. Puis `colBU` est corrigée en mémoire : l'utilisateur voit le bon chiffre tout de suite. Le flux de minuit reste le juge de paix.

**Le cas d'Anand : un local passé à `Existe = Non` dans MIHA** (le cas normal)
- `Contrib(avant)` = {1 local, sa surface, ses champs, ses risques} ; `Contrib(après)` = 0 partout, puisqu'un local « Non » ne compte pas.
- La ligne BU perd **immédiatement** 1 local, sa surface, ses champs et ses réponses de risque, et prend `MIHA_MajLe = maintenant`.
- Le tableau de la même session le montre aussitôt. Les autres utilisateurs le voient à leur prochaine ouverture : la BU est relue (§4).
- **Non → Oui** fonctionne de même dans l'autre sens.
- MIHA ne modifie pas la colonne BU d'un local : elle n'est pas éditable dans la fiche (`tools/miha_t12.py:858`, `COLS`, « bu »). La ligne touchée est donc toujours la même.

**Pourquoi une différence plutôt qu'un recalcul de l'étage** : une seule lecture (la ligne BU), aucune relecture de HEL-ISE. La faiblesse est connue : deux écritures sur la même BU à la même seconde peuvent perdre une différence. C'est le schéma qu'utilise déjà la tenue de l'index de recherche dans `Scr_Relire`. La nuit corrige, et `Locaux.EcartsCorriges` dira si cela arrive.

**Échec** :
- si la correction de la BU échoue après une fiche bien écrite, rien n'est bloqué ;
- message : « Fiche enregistrée. Les totaux du tableau de bord seront corrigés cette nuit. » ;
- le contrôle de l'ouverture (§3.3) retrouve le local.

**Droits** : la correction exige le droit d'écrire dans la liste BU pour chaque utilisateur qui modifie des fiches. S'il ne l'a pas (`DataSourceInfo(…, EditPermission)`), MIHA ne tente rien et la nuit corrige (question Q5).

### 3.2 (b) Recalcul complet

- **Chaque nuit à minuit** : le flux de `docs/FLUX_RECALCUL_BU.md`. Mes compléments sont dans `CONFRONTATION.md` §B.
- Les trois principaux :
  - n'écrire que les lignes qui changent ;
  - une seule règle, au caractère près, avec MIHA ;
  - ne pas écraser une ligne corrigée par MIHA après la lecture du flux (`MIHA_MajLe` > début de lecture → ligne laissée).
- **« Recalculer » (administrateurs)** = le même flux, lancé à la demande. Un flux n'a qu'un déclencheur : il faut donc :
  - soit un **flux enfant** dans une solution, appelé par le flux de minuit et par un flux « Power Apps (V2) » ;
  - soit deux flux identiques.
- Le flux appelé par MIHA répond tout de suite (limite de 120 s), puis continue, comme l'export de T17 C. Il écrit son étape dans `Locaux.TotauxStatut`. L'écran la relit toutes les 15 s (état C5). Les chiffres affichés restent ceux d'avant jusqu'à la fin.
- **Durée** (spécification, EST.) : lecture 15 à 60 s, calcul moins de 10 s, écriture 1 à 3 min pour 402 lignes. En n'écrivant que les lignes changées, l'écriture tombe à quelques secondes les nuits calmes (EST.).

### 3.3 (c) Écritures qui contournent MIHA

| Source | Exemple | Vue par la date « Modifié » ? | Rattrapage |
|---|---|---|---|
| NoraH V2 (production) | Heloise V2, écran de modification | oui | ouverture du tableau (affichage), puis nuit (stock) |
| Saisie directe dans SharePoint | vue grille, édition rapide | oui | idem |
| Import ou création en masse | aujourd'hui vers TETRIS, Q1 de T10 ouverte ; ce soir, 175 lignes CON ajoutées | oui ; plus de 2 000 lignes, et la requête est tronquée | idem ; au-delà de 2 000 : « Recalculer » |
| Script ou flux (API REST) | le remplissage du 9/12 | oui | idem |
| **Suppression d'un local** | corbeille SharePoint | **non** | nuit (24 h au plus) ou « Recalculer » (§3.4) |
| Local déplacé (colonne BU changée hors MIHA) | correction de BU | oui pour la nouvelle BU, non pour l'ancienne | nuit |
| Liste des influences modifiée hors MIHA | | sa propre date « Modifié » | ouverture (34 lignes relues) |
| Liste BU modifiée (ligne ajoutée ou renommée) | nouvelle BU | ligne sans `MIHA_CalculeLe` : « non calculée » | nuit |

**Contrôle à l'ouverture** : une requête, `Filter('HEL-ISE', 'Modifié' > date du calcul)`. La colonne est indexée, la requête délégable. On compare avec le journal MIHA : un local modifié sans ligne de journal à ±2 min a été écrit hors de MIHA.
- Les étages concernés sont relus, une requête par étage (`StartsWith(Title, …)`, colonne indexée), et recalculés **pour l'affichage seulement**. Au plus 8 étages, en vagues de 4 (EST. 1 à 2,5 s).
- Ils portent la mention « recalculé à l'ouverture ». La nuit enregistre.
- Au-delà de 8 étages, ou si la requête atteint 2 000 lignes : « n étages modifiés hors MIHA depuis la nuit : chiffres à vérifier, ou Recalculer ».

### 3.4 La suppression d'un local, et l'hésitation d'Anand

1. **Le cas normal ne supprime pas** : on passe le local à « Non ». MIHA le fait (§3.1), et la BU est à jour immédiatement. MIHA n'a aucun bouton de suppression.
2. **Une vraie suppression vient forcément de l'extérieur** : SharePoint, un script. Exemple : la ligne « TEST » Id 59004 serait un bon candidat. Elle sort des totaux à minuit (24 h au plus), ou tout de suite par « Recalculer ».
3. **Si Anand veut plus vite sans cliquer** : un petit flux horaire lit la corbeille du site, filtrée sur HEL-ISE et sur la date du dernier calcul (API REST `_api/web/RecycleBin`, action standard « Envoyer une requête HTTP à SharePoint »). S'il trouve une suppression, il lance le recalcul. Je ne le recommande pas avant d'avoir vu, dans `Locaux.EcartsCorriges`, que des suppressions arrivent vraiment.

## 4. Ouverture du tableau (budget accepté : 15 s, puis 2 s)

1. **Une vague en `Concurrent`** :
   - les BU relues (402 lignes, `ShowColumns` : Title, Pôle, Site, Bloc, Etage et les colonnes `MIHA_*`) ;
   - le contrôle « Modifié » ;
   - le journal MIHA (0), Heloise (24 + 14), les influences (34), le référentiel RGIE (68, s'il n'est pas lu) ;
   - les clés « Locaux » des Paramètres.
   
   EST. ≈ 2 s : 402 lignes ≈ 1,8 s par le modèle de v1, qui est prudent (lignes HEL-ISE complètes).
2. **Si besoin** : les étages modifiés hors MIHA (§3.3), EST. 0 à 2,5 s.
3. **Calcul unique** des agrégats pour B (§6.3) : environ 402 lignes, EST. bien sous 0,5 s (à mesurer).

**Total EST.** : 2 à 4,5 s à la première ouverture.
- Dans la session, si la dernière lecture date de moins de 10 min (règle T14), pas de relecture des BU : contrôle et petites listes seulement, EST. ≈ 1 s.
- La garde ne change pas : elle lit déjà `colBU` entière, colonnes `MIHA_*` comprises. Elle pourrait les exclure par `ShowColumns`, puisque le tableau les relit ; gain non mesuré.

## 5. Surface par service (pas dans la BU)

| Solution | Comment | Coût **EST.** | Avis |
|---|---|---|---|
| **Petite liste « MIHA - Surfaces par BU et service »** (Title = BU, Service, NbLocaux, NbSurface, M2, CalculeLe) | Le flux de minuit l'écrit (seconde sortie de l'Office Script ; lignes changées seulement). MIHA la corrige par différence quand le service, la surface ou `Existe` d'un local change, comme il le fait déjà pour l'index de recherche. Le tableau la lit au premier clic sur l'onglet, `StartsWith(Title, site & "/")` | 490 lignes au plus : les paires (étage, service) étaient 490 toutes lignes confondues (`T13/DONNEES.md`). Une requête par site, ≈ 1 à 1,5 s | **Recommandée** |
| Lecture à la demande d'un seul site dans HEL-ISE, **sans** filtre `Existe` (refusé) | `StartsWith(Title, "CHJ/")` est refusé au-delà de 5 000 lignes (CHN/ 7 200 l'est déjà) ; le bloc A de Jolimont dépasse 2 000 lignes (lecture tronquée en T10). Il faut donc **une requête par étage** (`StartsWith(Title, bu & "/")`), seulement pour les BU où `MIHA_NbLocaux > 0` (connu par `colBU`), en vagues de 4, puis le tri sur « Oui » dans l'appli. Avec `MIHA_Lignes`, on grouperait par bloc quand le bloc fait moins de 2 000 lignes | Au plus : Jolimont 117 étages → environ 30 vagues ≈ 33 s ; Kennedy 59 → ≈ 16 s ; Nivelles 45 → ≈ 13 s ; Tubize 8 → ≈ 3 s (environ 1,1 s par vague, d'après les 201 lignes lues en 1 090 ms) | Repli seulement : trop long pour Jolimont |

La lecture par étage reste utile pour **la liste des locaux d'un risque**. B l'affiche au clic : seuls les étages dont la BU a `MIHA_AmianteOui`, `MIHA_RF`… supérieur à 0 sont lus.

## 6. Code Power Fx (en-US, comme les YAML ; `build.py` produit la version FR d'App.Formulas)

### 6.1 La règle, une seule fois : celle du flux de 21 h 08
```
TxtRens(t: Text): Boolean = !IsBlank(Trim(t)) && !(Lower(Trim(t)) in ["na", "0", "-"]);  // le flux doit ignorer la casse comme ici (CONFRONTATION §B, R4)
CleBU(t: Text): Text = With({c: Trim(t)}, If(StartsWith(c, "CHM/"), "CON/" & Mid(c, 5), c));
```
`<CONTRIB(x, f)>`, généré par `build.py` (x = une ligne de HEL-ISE, f = nombre de familles d'influences du local) :
```
With({ok: x.'Existe?' = "Oui", ext: x.Extraction = true, pul: x.Pulsion = true},
 If(!ok, {N: 0, M2: 0, NS: 0, CR: 0, CA: 0, AmO: 0, AmR: 0, PdO: 0, PdR: 0, RxO: 0, RxR: 0, RF: 0},
  {N: 1, M2: If(x.Surface > 0, x.Surface, 0), NS: If(x.Surface > 0, 1, 0),
   CR: If(TxtRens(x.'Nom local'), 1, 0) + If(TxtRens(x.Service), 1, 0) + If(TxtRens(x.'Nom du Département'), 1, 0)
     + If(IsBlank(x.'Type de local'.Value), 0, 1) + If(IsBlank(x.'Type de Sol'.Value), 0, 1)
     + If(x.Surface > 0, 1, 0) + If(x.Périmètre > 0, 1, 0) + If(x.'Hauteur Sous plafond' > 0, 1, 0)
     + If(x.'Nombre de personnes?' > 0, 1, 0) + If(x.NbLit > 0, 1, 0) + If(x.NbFaut > 0, 1, 0)      // règle du flux : > 0
     + If(IsBlank(x.'Climatisé?'.Value), 0, 1) + If(IsBlank(x.'Degré de protection électrique'.Value), 0, 1)
     + If(IsBlank(x.Amiante.Value), 0, 1) + If(IsBlank(x.'Produit Dangereux?'.Value), 0, 1) + If(IsBlank(x.'RX?'.Value), 0, 1)
     + If(IsBlank(x.'Contrôlé?'.Value), 0, 1) + If(IsBlank(x.'Surveillé?'.Value), 0, 1)
     + If(f >= 17, 1, 0) + If(ext && TxtRens(x.Nom_GE), 1, 0) + If(pul && TxtRens(x.Nom_GP), 1, 0),
   CA: 19 + If(ext, 1, 0) + If(pul, 1, 0),
   AmO: If(x.Amiante.Value = "Oui", 1, 0), AmR: If(IsBlank(x.Amiante.Value), 0, 1),
   PdO: If(x.'Produit Dangereux?'.Value = "Oui", 1, 0), PdR: If(IsBlank(x.'Produit Dangereux?'.Value), 0, 1),
   RxO: If(x.'RX?'.Value = "Oui", 1, 0), RxR: If(IsBlank(x.'RX?'.Value), 0, 1),
   RF: If(IsBlank(x.'Degré de protection incendie'.Value), 0, 1)}))
```

### 6.2 Correction de la BU dans `Scr_Relire`, après un `Patch('HEL-ISE', frais, …)` réussi (`r` = ligne écrite)
```
If(DataSourceInfo('Helora - Business Units', DataSourceInfo.EditPermission),
 IfError(
  With({k: CleBU(r.BU), f: CountRows(Distinct(Filter(colInfl, !IsBlank(InfluenceSelectionnee.Id)), CodeInfluence))},
   With({cb: <CONTRIB(frais, f)>, ca: <CONTRIB(r, f)>, b: LookUp('Helora - Business Units', Title = k)},   // relue juste avant
    If(!IsBlank(b),
     With({n: Patch('Helora - Business Units', b, {
        MIHA_NbLocaux: Coalesce(b.MIHA_NbLocaux, 0) + ca.N - cb.N, MIHA_M2: Coalesce(b.MIHA_M2, 0) + ca.M2 - cb.M2,
        MIHA_NbSurface: Coalesce(b.MIHA_NbSurface, 0) + ca.NS - cb.NS,
        MIHA_ChampsRenseignes: Coalesce(b.MIHA_ChampsRenseignes, 0) + ca.CR - cb.CR,
        MIHA_ChampsApplicables: Coalesce(b.MIHA_ChampsApplicables, 0) + ca.CA - cb.CA,
        MIHA_AmianteOui: Coalesce(b.MIHA_AmianteOui, 0) + ca.AmO - cb.AmO, MIHA_AmianteRenseigne: Coalesce(b.MIHA_AmianteRenseigne, 0) + ca.AmR - cb.AmR,
        MIHA_DangereuxOui: Coalesce(b.MIHA_DangereuxOui, 0) + ca.PdO - cb.PdO, MIHA_DangereuxRenseigne: Coalesce(b.MIHA_DangereuxRenseigne, 0) + ca.PdR - cb.PdR,
        MIHA_RXOui: Coalesce(b.MIHA_RXOui, 0) + ca.RxO - cb.RxO, MIHA_RXRenseigne: Coalesce(b.MIHA_RXRenseigne, 0) + ca.RxR - cb.RxR,
        MIHA_RF: Coalesce(b.MIHA_RF, 0) + ca.RF - cb.RF, MIHA_MajLe: Now()})},       // MIHA_MajLe : si Anand crée la colonne
      Patch(colBU, LookUp(colBU, Title = k), n))))),
  Set(gMsg, "Fiche enregistrée. Les totaux du tableau de bord seront corrigés cette nuit.")))
```
- **`Scr_Utilisation`** (plusieurs locaux à la fois) : la même différence, cumulée par BU avant d'écrire (une écriture par BU).
- **Influences** (`Scr_Influences`, `Scr_FicheInfl`) : seul `CR` peut changer, de ±1 quand le local franchit les 17 familles, et seulement si le local est « Oui ».
- Le `Patch` en mémoire de `colBU` garde la session juste.

### 6.3 Agrégats pour B, une seule fois à l'ouverture (sur `colBU` relue)
```
ClearCollect(colTdbBloc, ForAll(GroupBy(colBU, Pôle, Site, Bloc, E) As g,
  {Pole: g.Pôle, Site: g.Site, Bloc: g.Bloc,
   N: Sum(g.E, Coalesce(MIHA_NbLocaux, 0)), M2: Sum(g.E, Coalesce(MIHA_M2, 0)), NSurf: Sum(g.E, Coalesce(MIHA_NbSurface, 0)),
   Ren: Sum(g.E, Coalesce(MIHA_ChampsRenseignes, 0)), App: Sum(g.E, Coalesce(MIHA_ChampsApplicables, 0)),
   AmOui: Sum(g.E, Coalesce(MIHA_AmianteOui, 0)), AmRep: Sum(g.E, Coalesce(MIHA_AmianteRenseigne, 0)),
   PDOui: Sum(g.E, Coalesce(MIHA_DangereuxOui, 0)), PDRep: Sum(g.E, Coalesce(MIHA_DangereuxRenseigne, 0)),
   RXOui: Sum(g.E, Coalesce(MIHA_RXOui, 0)), RXRep: Sum(g.E, Coalesce(MIHA_RXRenseigne, 0)), RF: Sum(g.E, Coalesce(MIHA_RF, 0)),
   NonCalcule: CountIf(g.E, IsBlank(MIHA_CalculeLe)), Recalcule: CountIf(g.E, Title in colTdbRecalc.Etage)}));
ClearCollect(colTdbSite, ForAll(GroupBy(colTdbBloc, Pole, Site, B) As g,
  With({si: LookUp(colSites, Pôle.Value = g.Pole && Nom = g.Site && Statut.Value = "Actif")},
   {Pole: g.Pole, Site: g.Site, SiteId: Coalesce(si.ID, 0), NomSite: Coalesce(si.'nom complèt', g.Site),
    NBlocs: CountIf(g.B, N > 0), N: Sum(g.B, N), M2: Sum(g.B, M2), NSurf: Sum(g.B, NSurf), Ren: Sum(g.B, Ren), App: Sum(g.B, App),
    AmOui: Sum(g.B, AmOui), AmRep: Sum(g.B, AmRep), PDOui: Sum(g.B, PDOui), PDRep: Sum(g.B, PDRep),
    RXOui: Sum(g.B, RXOui), RXRep: Sum(g.B, RXRep), RF: Sum(g.B, RF), Recalcule: Sum(g.B, Recalcule)})));
Set(gTdbG, {N: Sum(colTdbSite, N), M2: Sum(colTdbSite, M2), NSurf: Sum(colTdbSite, NSurf), Ren: Sum(colTdbSite, Ren),
  App: Sum(colTdbSite, App), OuiRisque: Sum(colTdbSite, AmOui) + Sum(colTdbSite, PDOui) + Sum(colTdbSite, RXOui),
  RF: Sum(colTdbSite, RF), NSitesAvecLocaux: CountIf(colTdbSite, N > 0),
  CalculeLe: DateTimeValue(LookUp(colTdbParam, Title = "Locaux.TotauxCalculesLe", Valeur)),
  SansBU: LookUp(colTdbParam, Title = "Locaux.SansBU", Valeur)});
```
- **Ce que B lit** :
  - les sites : `Sort(Filter(colTdbSite, N > 0), N, Descending)` ;
  - les sites sans local existant : `Filter(colTdbSite, N = 0)`, soit 18 sites par le référentiel (16 des pôles 2 à 5, plus CON et HDN avant ce soir ; CON a maintenant ses locaux) ;
  - les blocs d'un site : `Filter(colTdbBloc, Pole = p && Site = s && N > 0)` ;
  - le remplissage : `Ren / App`, avec les règles d'affichage de A ;
  - les risques avec leur couverture : `AmOui` sur `AmRep`.
- Le `SiteId` vient de `colTdbSite` (pôle, nom, actif), et non de `LookUp(colSites, Nom = …)`, ambigu pour CHT et CHA (T10, décision 4).
- **Aucun `GroupBy` dans un `Items`** : les galeries filtrent ces petites collections, environ 47 blocs et une dizaine de sites.

### 6.4 Contrôle à l'ouverture (§3.3)
```
Concurrent(
  ClearCollect(colBU, ShowColumns('Helora - Business Units', Title, Pôle, Site, Bloc, Etage, MIHA_NbLocaux, MIHA_M2, MIHA_NbSurface,
    MIHA_ChampsRenseignes, MIHA_ChampsApplicables, MIHA_AmianteOui, MIHA_AmianteRenseigne, MIHA_DangereuxOui,
    MIHA_DangereuxRenseigne, MIHA_RXOui, MIHA_RXRenseigne, MIHA_RF, MIHA_CalculeLe)),
  ClearCollect(colTdbModif, ShowColumns(Filter('HEL-ISE', 'Modifié' > gTotCalc), ID, Title, BU, 'Modifié')),
  ClearCollect(colTdbJournal, ShowColumns('MIHA - Journal des locaux', Title, Champ, 'Créé')),
  ClearCollect(colTdbParam, Filter('MIHA - Paramètres', Module = "Locaux")) /* , Heloise, influences, RGIE */);
ClearCollect(colTdbHorsMiha, Filter(colTdbModif As m,
  IsBlank(LookUp(colTdbJournal, Title = m.Title && Abs(DateDiff('Créé', m.'Modifié', TimeUnit.Minutes)) <= 2))));
ClearCollect(colTdbRecalc, ForAll(Distinct(colTdbHorsMiha, CleBU(BU)) As e, {Etage: e.Value}));
```
- `gTotCalc` est la date du calcul de la nuit, prise dans `colBU` de la garde ou dans `Locaux.TotauxCalculesLe`.
- Si `CountRows(colTdbRecalc) <= 8`, chaque étage est relu en vagues de 4 :
  ```
  Filter('HEL-ISE', StartsWith(Title, Left(e, …) & "/"))
  ```
  On garde ensuite les lignes dont `CleBU(BU) = e`. On somme les `<CONTRIB>`, puis `Patch(colBU, …)` en mémoire seulement. Sinon, bandeau « à vérifier ».
- `TdbPlein(CountRows(colTdbModif))` déclenche « plus de 2 000 locaux modifiés depuis la nuit : Recalculer ».

## 7. Voie 1 (tranches d'`Item_ID`) : ce qu'il en reste
- **Pour le tableau** : sans objet, le tableau lit `colBU`.
- **Le refus mesuré** concerne `field_7 eq 'Oui'` seul. Combiné à une tranche d'`Item_ID` indexée, il n'a pas été essayé, et ce n'est plus utile.
- **Repli** : si le flux ne peut pas tourner (compte, DLP), MIHA peut faire le recalcul complet lui-même. Il lit toutes les lignes par tranches, sans filtre `Existe`, additionne par BU vague par vague, puis écrit les lignes changées. EST. 55 à 210 s de lecture (v1, variante 1b), plus l'écriture. Le code des tranches de la v1 (§6.3) s'applique tel quel, sans le filtre.

## 8. Maquette (1366 × 768, cadre de B, `maquette_C_v2.html`, tous les PNG regardés, 0 erreur, 0 débordement)

| PNG | État | Statut |
|---|---|---|
| `v2_C4_ouverture_totaux_bu_sombre.png` | **Ouverture** : bandeau gardé de la garde et estompé (10 212 + 2 sans BU, 112 539 m², 15,5 % soit 30 261 / 195 153, 244 RF : calcul de 21 h 08) ; étapes BU relues → petites listes → contrôle « Modifié » → étages recalculés pour l'affichage → sommes ; note sur les suppressions ; budget 15 s / 2 s | **retenu** |
| `v2_C5_recalculer_par_le_flux_sombre.png` | **« Recalculer »** (administrateurs) : le flux lancé à la demande, étapes lues dans `MIHA - Paramètres` toutes les 15 s, chiffres gardés jusqu'à la fin | **retenu** |
| `v2_C1…`, `v2_C2…`, `v2_C3…` | Lecture par tranches avec filtre élargi | dépassés (filtre refusé) ; C3 (tranche en échec) vaut pour le repli §7 |

- **Une grille de tranches n'a plus sa place à l'ouverture** : l'ouverture dure 2 à 4,5 s (EST.). Un bandeau estompé et une ligne d'étape suffisent, et le panneau d'étapes peut tenir dans le panneau de droite de B.
- **Le tableau des sites garde « … »** : les valeurs par site du calcul de 21 h 08 ne sont pas dans nos fichiers. L'écran réel les montrerait, estompées, depuis `colBU`.

## 9. Plan de mesure (appli publiée, Edge, 5 essais à froid et 5 à chaud ; Moniteur ; `colMesures`)
- **M1, ouverture** : médiane ≤ 15 s et réouverture ≤ 2 s (budgets acceptés) ; attendu (EST.) 2 à 4,5 s et environ 1 s.
- **M2, correction par MIHA** sur le local de test convenu (CHJ/A/N00/001, ID 171, rétabli après) :
  - temps ajouté à l'enregistrement (EST. ≈ 1 s) ;
  - la ligne CHJ/A/N00 change du bon écart ;
  - la nuit suivante, `Locaux.EcartsCorriges` ne compte pas cette BU.
- **M3, cas d'Anand** : même local passé à « Non » puis rétabli → `MIHA_NbLocaux` de CHJ/A/N00 baisse de 1 puis remonte, tout de suite, dans le tableau de la session.
- **M4, écriture hors MIHA** (saisie directe sur le local de test) → à l'ouverture, l'étage est marqué « recalculé à l'ouverture » ; la nuit l'enregistre.
- **M5, flux** :
  - durée par étape ;
  - actions par exécution ;
  - aucune erreur 429 ;
  - contrôle « répartis + sans BU = Oui » ;
  - lignes BU changées ;
  - premier passage comparé au calcul de 21 h 08.
- **M6, suppression** : une ligne de test créée pour l'occasion, avec l'accord d'Anand, puis supprimée → elle sort des totaux après « Recalculer ».
- **M7, surface par service** : liste par BU et service (une requête, ≤ 1,5 s), ou, en repli, lecture par étages de Tubize, puis de Jolimont.

## 10. Questions pour Anand
- **Q1** : une seule règle pour « Personnes, Lits, Fauteuils ».
  - Le flux les compte s'ils sont > 0 : les 175 nouveaux locaux CON ont 0 par défaut d'import.
  - A dit « 0 compte ».
  - MIHA et le flux doivent faire pareil. Je propose « > 0 », celui du calcul de 21 h 08.
- **Q2** : accord pour `MIHA_MajLe` et `MIHA_Champs` (P1), `MIHA_Lignes`, `MIHA_SansChamp`, `MIHA_Risque` (P2), les clés « Locaux.* » de `MIHA - Paramètres`, et la petite liste « Surfaces par BU et service » ?
- **Q3** : le flux n'écrit que les lignes BU qui changent, et la date du calcul va dans `Locaux.TotauxCalculesLe` ?
- **Q4** : une suppression vue en 24 h au plus, ou plus tôt par « Recalculer » : est-ce suffisant ? Le flux horaire sur la corbeille n'est à créer que si des suppressions arrivent vraiment.
- **Q5** : tous ceux qui modifient des fiches ont-ils le droit d'écrire dans la liste BU ? Sinon, seule la nuit corrige.
- **Q6** : les 2 locaux sans BU. « TEST » (BU « 29 ») : supprimer ou corriger ? « CHJ/PKG/S-2 » : ajouter cette BU ?

## 11. Résumé (8 lignes)
1. La voie retenue lit les 13 totaux `MIHA_*` des Business Units : l'ouverture ne lit plus HEL-ISE, EST. 2 à 4,5 s pour un budget de 15 s.
2. MIHA corrige la ligne BU à chaque écriture (après − avant) : un local passé à « Non » sort des totaux tout de suite.
3. Le flux de minuit recalcule tout. Je demande qu'il n'écrive que les lignes changées et n'écrase pas une correction faite par MIHA après sa lecture.
4. Les écritures hors MIHA sont vues à l'ouverture par « Modifié » (indexée) et recalculées pour l'affichage. Les suppressions attendent la nuit ou « Recalculer ».
5. Pour A et B, il manque `MIHA_Champs` (champ par champ, P1) et `MIHA_MajLe` (P1) ; en P2, `MIHA_Lignes`, `MIHA_SansChamp`, `MIHA_Risque`, plus des clés « Locaux.* » dans les Paramètres.
6. Surface par service : une petite liste par BU et service, écrite par le même flux. Lire un site à la demande prendrait jusqu'à 33 s pour Jolimont (EST.).
7. La voie 1 est sans objet pour le tableau (filtre `Existe` refusé) ; elle reste le repli si le flux ne peut pas tourner.
8. Maquette : ouverture sur les chiffres de la garde estompés (C4) et « Recalculer » par le flux (C5) ; les états par tranches sont dépassés.
