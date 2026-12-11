# TR4 « Circuits logistiques » — Tour 1, membre « données Melina et Power Fx » (11/12/2026)

Base : CONSIGNE.md, DONNEES_TR4.md (REST 23 h), ENV/DONNEES.md, TRAME_DECISION.md, TR3/DECISIONS_TR3.md, T25/data/colonnes_sources.txt
(REST 14 h 20), env_tdb.py (FLUX l. 69-74, CHIFFRES l. 84-103, LIRE l. 107-113), env_points/etage/fiches/qualite.py, PLAN_NUIT.md.
Syntaxe en-US. Tout est proposé ; rien n'est écrit dans Melina ni dans SharePoint.

## 1. Ce que MIHA lit déjà (observé dans le code)
- LIRE charge Melina-Routing et Melina-Routing-Step **entières** (StartsWith(Title, ""), délégable, limite ProjLimiteLignes = 2000) : toutes
  révisions, tous statuts. `Tronque` (CHIFFRES) ne compte pas ces deux listes.
- FLUX : `CircuitCode`, `CircuitType` = LookUp(colEnvRout, r.ID = f.'Circuit logistique'.Id). L'affectation vise **une ligne** de Melina-Routing
  (= une révision) mais colEnvFlux ne garde pas cet ID : regrouper par CircuitCode mélange les révisions. CircuitCode vide = recherche vide
  **ou** ligne introuvable (le contrôle qualité « sanscirc » confond les deux).
- Tableau de bord : First(Filter(colEnvRout, Actif)) ; NbCirc compte des révisions actives. Étapes : 'Circuit logistique'.Id = ID (l. 102).
  Fiche BU (lblCtrlCirc) et fiche flux (« Contrôle ») montrent le contrôle de gEnv.CircCode (premier circuit) : faux dès 2 circuits (plus tard).
- Déjà passées dans Studio sans erreur (PLAN_NUIT 14 h 50) : Actif, code, révision, statut, type, début de validité, date et état du contrôle,
  les deux codes historiques ; étapes : Circuit logistique.
## 2. Colonnes sûres et colonnes à actualiser
- Déclarées Routing : Title, 'Point de départ du circuit' et 'Zone d''enlèvement' (recherches HEL-ISE), 'Type de déchet', Actif, 'Code du
  circuit', 'Numéro de révision', 'Date de début/de fin de validité', 'Statut du circuit' (Brouillon, Publié, Archivé), codes historiques,
  'Date du contrôle de conformité', 'État de conformité' (choix sans valeurs au relevé ; Non vérifié, Conforme, Non conforme selon DONNEES_TR4).
  Step : Title, 'Circuit logistique', 'Ordre de passage', 'Type d''étape' (texte). Flow, en plus de FLUX : 'Date d''effet de l''affectation',
  RoutingChecked (sens inconnu).
- Absentes Routing : Description, RoutingVersionKey, InterSite, InterSiteJustification, InterSiteApproved, InterSiteApprovedOn,
  **InterSiteApprovedBy (personne : jamais citée dans une formule)**, Collection/RemovalLocalID et SiteCode, GroupingPoint (obsolète),
  IntegrityDetails, Frequency, CollectionDays, Schedule, ContainerType, Team, Constraints, OpsNotes. Modified/Created : standard, à voir.
- Absentes Step : **Location (« Local intermédiaire », recherche HEL-ISE)**, Description, StepKey, LocationLocalID/Code, LocationSiteCode.
  Sans Location, le lieu d'une étape n'est connu que par son nom (« Arrêt 10 – local poubelle CHJ/CU/S-1/001 »).
- Pour les lire : Studio, Données > Melina-Routing et Melina-Routing-Step > « Actualiser » (fait pour Melina-Type, PLAN_NUIT 15 h 20 ; aucune
  écriture SharePoint), puis vérificateur ; si First(colEnvRout).Frequency est déjà proposé, rien à faire. Team, Constraints, OpsNotes : texte
  libre, un nom peut s'y trouver. V1 = colonnes déclarées ; V2 après actualisation (lieu des étapes, description, détail du contrôle,
  intersites sans approbateur, fréquence, jours, horaire, contenant).
## 3. Collections (Scr_EnvCircuits.OnVisible, après `If(gEnvEtat <> "pret", LIRE)`)
Ne pas modifier FLUX ni LIRE : LIRE est copié dans l'OnVisible de tous les écrans ENV (deux formes de colEnvFlux selon l'écran lu en premier
casseraient le schéma) et le tableau de bord est gelé. 4 collections locales, jointures par .Id seulement, noms simples comme BU0 (SortByColumns
sur une collection brute SharePoint exige le nom interne en texte : "RevisionNumber", "StepOrder").
```
ClearCollect(colEnvCirc, ForAll(colEnvRout As r, With({dep: Coalesce(r.'Point de départ du circuit'.Value, r.'Code du point de départ (historique)'),
  enl: Coalesce(r.'Zone d''enlèvement'.Value, r.'Code du local d''enlèvement (historique)')}, {Id: r.ID, Code: Coalesce(r.'Code du circuit', "sans code"),
  Rev: r.'Numéro de révision', Nom: r.Title, Statut: r.'Statut du circuit'.Value, Actif: Coalesce(r.Actif, false), Type: r.'Type de déchet'.Value,
  Debut: r.'Date de début de validité', Fin: r.'Date de fin de validité', DepId: r.'Point de départ du circuit'.Id, Dep: dep,
  DepHist: r.'Code du point de départ (historique)', EnlId: r.'Zone d''enlèvement'.Id, Enl: enl, EnlHist: r.'Code du local d''enlèvement (historique)',
  Site: First(Split(dep, "/")).Value, SiteEnl: First(Split(enl, "/")).Value, CtrlLe: r.'Date du contrôle de conformité',
  CtrlEtat: r.'État de conformité'.Value, NbEt: CountRows(Filter(colEnvEtape As e, e.'Circuit logistique'.Id = r.ID))})));
ClearCollect(colEnvEt, ForAll(colEnvEtape As e, {Id: e.ID, CircId: e.'Circuit logistique'.Id, Ordre: e.'Ordre de passage', Nom: e.Title, Type: e.'Type d''étape'}));
ClearCollect(colEnvCircAff, ForAll(Filter(colEnvFluxSrc, Actif) As f, <champs de FLUX> + {CircId: f.'Circuit logistique'.Id, Effet: f.'Date d''effet de l''affectation'}));
ClearCollect(colEnvCircCode, ForAll(GroupBy(colEnvCirc, Code, Revs) As g, With({pa: Filter(g.Revs, Statut = "Publié" && Actif)},
  With({c: If(IsEmpty(pa), First(SortByColumns(g.Revs, "Rev", SortOrder.Descending)), First(SortByColumns(pa, "Rev", SortOrder.Descending)))},
  {Code: g.Code, Id: c.Id, Rev: c.Rev, Nom: c.Nom, Statut: c.Statut, Actif: c.Actif, Type: c.Type, Site: c.Site, Dep: c.Dep, Enl: c.Enl,
   NbEt: c.NbEt, NbRev: CountRows(g.Revs), NbPubAct: CountRows(pa), CtrlEtat: c.CtrlEtat, CtrlLe: c.CtrlLe,
   NbAff: CountRows(Filter(colEnvCircAff, CircId in g.Revs.Id)), NbBu: CountRows(Distinct(Filter(colEnvCircAff, CircId in g.Revs.Id), BuId))}))))
```
- Trajet de la révision choisie (gEnvCirc = Id, gEnvCircCode = code), recalculé à la sélection : `ClearCollect(colEnvTrajet, {Rang: -1, Role:
  "Départ", Lieu: c.Dep}); Collect(colEnvTrajet, ForAll(SortByColumns(Filter(colEnvEt, CircId = gEnvCirc), "Ordre") As e, {Rang: e.Ordre,
  Role: e.Type, Lieu: e.Nom})); Collect(colEnvTrajet, {Rang: 1000000, Role: "Enlèvement", Lieu: c.Enl})` ; V2 : Lieu = 'Local intermédiaire'.Value.
- Desservis : Filter(colEnvCircAff, CircId in Filter(colEnvCirc, Code = gEnvCircCode).Id) par BU ; points : Distinct(..., Point). Test : 16
  affectations, 8 BU, 9 points, 11 types (ENV/DONNEES.md). Valeur affichée des recherches HEL-ISE supposée = Title du local (comme 'Point de
  dépôt' de Melina-Flow) : à vérifier en Studio sur 574 → CHJ/A/N02/004 et 59006 → CHJ/PKG/S-2/011.
## 4. Valeurs vides
Type vide : « type non renseigné », pas d'écart de type (règle de FLUX). Début vide : « début non renseigné » ; fin vide : « sans date de fin ».
Départ/enlèvement : recherche vide et code historique → code + « (lien HEL-ISE absent) » ; les deux vides → « non renseigné ». Contrôle : date
vide → « contrôle non renseigné » (texte du tableau de bord), état vide → « non renseigné » ; dates : If(IsBlank(d), …, Text(d, "dd/mm/yyyy")).
Obligatoires de Melina (statut, révision, ordre, type et nom d'étape) : Coalesce(…, "—"). Circuit sans étape : « trajet direct » (information).
## 5. Révisions multiples d'un même code
Une révision = une ligne (même code, autre numéro ; RoutingVersionKey non déclarée) ; étapes et affectations visent une révision. Liste : une
ligne par code, révision courante = la plus haute « Publié » et active, sinon la plus haute ; repère « n révisions » si NbRev > 1. Détail : choix
de la révision (Rev décroissant), trajet et contrôle par révision, affectations de tout le code marquées « sur la rév. n (statut) » si CircId
<> Id courant. Tableau de bord gelé : NbCirc et « premier circuit » portent sur des révisions (plus tard : Distinct sur 'Code du circuit').
## 6. Écarts calculables (colonnes déclarées ; tous « à vérifier dans Melina », sauf « Non conforme » qui est l'état écrit par Melina)
| # | Écart | Principe | Test attendu |
|---|---|---|---|
| E1 | affectations d'un autre type que le circuit | CircId = c.Id && !IsBlank(c.Type) && TypeNom <> c.Type (règle AffAutreType) | 12 sur 16, dont 3 B2 |
| E2 | circuit actif sans affectation active | Actif && NbAff = 0 | 0 |
| E3 | plusieurs révisions publiées et actives | NbPubAct > 1 | 0 |
| E4 | statut et Actif discordants (sens à confirmer) | (Statut = "Archivé" && Actif) ou (Statut = "Publié" && !Actif) | 0 |
| E5 | validité (date vide = pas d'écart : Blank() < date vaut vrai) | Debut > Today() ; !IsBlank(Fin) && (Fin < Today() ou Fin < Debut) | 0 |
| E6 | contrôle | état Non conforme, vide ou Non vérifié ; !IsBlank(CtrlLe) && CtrlLe < Debut (contrôle d'avant la révision) | 0 (Conforme 04/12) |
| E7 | lien HEL-ISE | IsBlank(DepId) ; Dep <> DepHist si les deux existent ; idem enlèvement | à vérifier |
| E8 | étapes | ordre en double : CountRows(Distinct(étapes, Ordre)) < NbEt ; orpheline : !(CircId in colEnvCirc.Id) | 0 |
| E9 | affectation sur révision non courante ou introuvable | CircId <> Id courant ; !(CircId in colEnvCirc.Id) | 0 |
| E10 | sites | BU d'un autre site que le départ ; Site <> SiteEnl (InterSite non déclaré) | 0 |
| E11 | date d'effet antérieure à la révision | !IsBlank(Effet) && Effet < c.Debut | 0 (2 dates = 03/12) |

Colonne « Écarts » : nombre de règles déclenchées par code, détail au volet. Non calculables en V1 : fréquence, équipe, contenant, intersites,
lieu des étapes, local d'étape « Existe = Non » (Location puis 1 LookUp HEL-ISE par local comme PTNON, circuit choisi seulement), historique
(Melina-History n'est pas une source). Points de dépôt ≠ point de départ (aucun des 9 n'est le 574) : information, pas écart.
## 7. Délégation et volume
Lecture inchangée. 30 circuits × quelques révisions et 300 étapes ≪ 2000 ; le reste porte sur des collections : aucune délégation, aucun appel
SharePoint par ligne, calcul négligeable. Bandeau si CountRows(colEnvRout) ou CountRows(colEnvEtape) >= ProjLimiteLignes. Pas de ShowColumns.
## 8. Questions (propriétaire de Melina)
Q1. À la publication d'une révision, Melina recopie-t-il les étapes et repointe-t-il les affectations (E9) ? Q2. Actif et Statut indépendants
(E4) ? Q3. Sens de RoutingChecked ? Q4. Actualiser ce soir les deux sources (V2) ou V1 ? Q5. Team, Constraints, OpsNotes : des noms ?
## Résumé
1. V1 sans actualiser : circuits, révisions, type, statut, validité, départ, enlèvement, contrôle, étapes (nom, ordre, type) sont déclarés.
2. Lieu des étapes (Location), description, détail du contrôle, intersites, Frequency, Team… : « Actualiser » les 2 sources dans Studio.
3. FLUX et LIRE intacts : 4 collections locales (colEnvCirc, colEnvEt, colEnvCircAff avec CircId, colEnvCircCode), jointures par .Id.
4. Une ligne par code (révision courante = plus haute publiée active), révisions au détail ; NbCirc du tableau de bord compte des révisions.
5. 11 écarts calculables avec chiffres de test (E1 = 12 sur 16) ; fiches BU et flux liées au seul premier circuit, à corriger plus tard.
