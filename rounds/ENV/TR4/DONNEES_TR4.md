# Relevé REST du 11/12/2026, 23 h (lecture seule) — circuits, étapes, historique

## Listes Melina (nombre de lignes)
Melina-Exports 5, Melina-Flow 16, Melina-History 19, Melina-Propositions 29, Melina-Roles 4, Melina-Routing 1,
Melina-Routing-Step 1, Melina-Type 12, Melina-UserPrefs 1. Données de test (fictives).

## Melina-Routing (nom interne = nom affiché ; * = indexée)
Title=Nom du circuit | CollectionPoint=Point de départ du circuit* (recherche HEL-ISE) | GroupingPoint=Point de regroupement
(obsolète)* | WasteType=Type de déchet* (recherche Melina-Type) | RemovalPoint=Zone d'enlèvement* (recherche HEL-ISE) |
Description | Active=Actif | RoutingCode=Code du circuit* | RevisionNumber=Numéro de révision | RoutingVersionKey=Clé unique de
révision* | ValidFrom / ValidTo=Date de début / fin de validité | RoutingStatus=Statut du circuit (Brouillon, Publié, Archivé) |
InterSite=Transfert intersites | InterSiteJustification | InterSiteApproved | InterSiteApprovedBy (PERSONNE : ne jamais
afficher) | InterSiteApprovedOn | CollectionLocalID/Code, CollectionSiteCode (historique) | RemovalLocalID/Code,
RemovalSiteCode (historique) | IntegrityCheckedOn=Date du contrôle de conformité | IntegrityDetails=Détails du contrôle |
IntegrityStatus=État de conformité* (Non vérifié, Conforme, Non conforme) | Frequency, CollectionDays, Schedule,
ContainerType, Team, Constraints (texte), OpsNotes (note) — ces 7 derniers ne sont pas encore dans l'appli MIHA.

Ligne 1 : « PMC – CHJ regroupement A/N02/004 », CIR-CHJ-PMC-001 rév. 1, Publié, actif, type PMC, valide depuis le
03/12/2026, départ CHJ/A/N02/004 (ID 574), enlèvement CHJ/PKG/S-2/011 (ID 59006, compacteur 1), non intersites,
contrôle Conforme le 04/12/2026 (détails : départ ok, terminus ok, arrêt 10 CHJ/CU/S-1/001 ok, dépôt…).
Description : regroupement CHJ/A/N02/004 → local poubelle CHJ/CU/S-1/001 → compacteur 1 CHJ/PKG/S-2/011 (camions de la ville).

## Melina-Routing-Step
Title=Nom de l'étape | WasteRouting=Circuit logistique* | StepOrder=Ordre de passage | StepType=Type d'étape (texte) |
Location=Local intermédiaire* (HEL-ISE) | Description | StepKey* | LocationLocalID/Code, LocationSiteCode (historique).
Ligne 1 : « Arrêt 10 – local poubelle CHJ/CU/S-1/001 », circuit 1, ordre 10, type « Local poubelle », local 9121.

## Melina-History (pas encore une source de l'appli MIHA)
Title=Libellé | EventKey* | OperationID* | OccurredOn=Date et heure de l'événement* | EffectiveOn | ActorIdentifier,
ActorDisplayName (PERSONNES : ne jamais afficher) | SourceListGuid | RoutingCode* | RevisionNumber | FlowKey* |
ChangeReason=Motif | BeforeSnapshot / AfterSnapshot (JSON) | EventType (Circuit publié, Circuit archivé, Affectation
créée / modifiée / désactivée / réactivée, Référence invalidée / rétablie, Opération démarrée / terminée / en échec,
Brouillon enregistré, Trajet modifié / vérifié, Transfert déclaré / approuvé / retiré) | SourceItemID.
19 lignes du 03/12/2026 : opération de mise en place de l'exemple PMC CHJ, références HEL-ISE rétablies, circuit publié,
affectations créées (FlowKey « BU:50|TYPE:1 »)…

## Ce que MIHA lit déjà (env_tdb.py, LIRE)
colEnvRout (Melina-Routing), colEnvEtape (Melina-Routing-Step), colEnvFlux (affectations avec CircuitCode, CircuitType),
colEnvType, colEnvProp, colEnvBU. Tableau de bord : une ligne « Circuits » (premier circuit actif seulement).
Fiche flux et points : circuit de chaque affectation ; contrôle qualité « circuit d'un autre type ».
