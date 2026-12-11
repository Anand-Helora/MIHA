# TR4 · Tour 1 · Membre « logistique des déchets » (collectes, locaux de regroupement, compacteurs, tournées)

Lu : TR4/CONSIGNE.md, TR4/DONNEES_TR4.md, DONNEES.md, TRAME_DECISION.md, TR3/DECISIONS_TR3.md, TR3/TRB_T1_terrain.md § 6-8,
CODE/env_tdb.py, env_points.py, env_etage.py, env_fiches.py, env_qualite.py. Chiffres : relevé du 11/12 (test), à recalculer.

## 1. Besoin du terrain
Trois questions : par où passe le circuit (départ, arrêts, compacteur) ; est-il en règle dans Melina (publié, en vigueur,
contrôlé) ; qui l'alimente (BU, points, types) et est-ce le bon type. Horaires réels, pesées, collecteur : absents (DONNEES.md l. 35).
## 2. Zones (grille de Scr_EnvPoints : titre y 92, sous-titre 124, filtres 148, panneaux 184 à 678, pied 690)
- Bandeau « données de test », en-tête, rail, fil « Environnement › Tableau de bord › Circuits » : repris de F.ecran().
- Sous-titre : « n circuits lus · n en vigueur · n avec écart · points de dépôt sans circuit : n » (dernier terme : lien Qualité).
- Filtres (dessin evp_lblF*) : En vigueur (n) · Avec écart (n) · Brouillons (n) · Archivés (n) · Tous (n). En vigueur = Statut
  « Publié » et Actif et début ≤ Today() et (fin vide ou ≥ Today()). Défaut : En vigueur, sinon Tous.
- A. Liste x 72 w 440 (section, galerie 58 px, texte vide). B. Détail x 524 w 826 : B1 en-tête (h ≈ 110), B2 trajet (gauche,
  w ≈ 390), B3 desserte (droite, w ≈ 400), B4 ligne d'écarts, liens « Ouvrir Melina », « Qualité des données », « Retour ».
- Pied : « Sources : Melina-Routing, Melina-Routing-Step, Melina-Flow, Melina-Type, Helora - Business Units. MIHA n'écrit rien
  dans Melina. Aucun nom de personne n'est affiché. » Budget : enveloppe de Scr_EnvPoints plus une galerie.
## 3. Liste des circuits (A)
Ligne 1 : code en gras (« CIR-CHJ-PMC-001 »), pastille de statut neutre (Publié / Brouillon / Archivé), pastille « n écarts »
bord Chaud si n > 0. Ligne 2 : « PMC · rév. 1 · 1 étape · 8 BU · CHJ/A/N02/004 → CHJ/PKG/S-2/011 ». Tri : écarts, puis code.
PREP : ClearCollect(colEnvCirc, ForAll(colEnvRout As r, With({e: Filter(colEnvEtape, 'Circuit logistique'.Id = r.ID),
a: Filter(colEnvFlux, CircuitId = r.ID)}, {Id, Code, Nom, Type, Statut, Rev, Actif, Debut, Fin, Ctrl, CtrlLe, Inter, InterOk,
NbEt: CountRows(e), NbAff: CountRows(a), NbAutre: CountRows(Filter(a, TypeNom <> r.'Type de déchet'.Value)), NbBu, NbPts, NbEc}))).
CircuitId manque dans colEnvFlux : l'ajouter à FLUX (f.'Circuit logistique'.Id). Le code seul ne suffit pas : deux révisions
ont le même RoutingCode ; seule la ligne (ID, RoutingVersionKey) dit quelle révision est affectée.

## 4. En-tête du circuit (B1)
- « Circuit CIR-CHJ-PMC-001 · PMC – CHJ regroupement A/N02/004 » ; « Révision 1 · Publié · actif · valide depuis le 03/12/2026 »
  + « sans date de fin » si ValidTo vide (non cité dans le relevé : à lire).
- Conformité : « Conforme le 04/12/2026 » en pastille NEUTRE (contrôle distinct, TRAME_DECISION) ; « Non conforme » Chaud ;
  « Non vérifié » ou vide : gris bordé Chaud. Mention « vaut pour les flux PMC » (décision 6). IntegrityDetails tel quel, 2 lignes.
- Intersites : « non » ; sinon « oui · approuvé le jj/mm/aaaa » ou « oui · non approuvé » (Chaud) + justification ;
  InterSiteApprovedBy jamais lu ni affiché. Description : 1 ligne, infobulle pour la suite.

## 5. Trajet départ → étapes → enlèvement (B2)
Galerie verticale (une frise ne tient pas 12 codes de 15 caractères), lignes de 34 px, trait vertical entre pastilles :
  [Départ]  CHJ/A/N02/004    point de départ du circuit            site CHJ
  [10]      CHJ/CU/S-1/001   Local poubelle (StepType, texte brut)  site CHJ
  [Enlèv.]  CHJ/PKG/S-2/011  zone d'enlèvement                     site CHJ
Collection : Table({Ordre: -1, Role: "Départ", Code: CollectionPoint.Value}, étapes triées par StepOrder, {Ordre: 1E6,
Role: "Enlèvement", Code: RemovalPoint.Value}). Recherche HEL-ISE vide : code historique + « (code historique) » en Chaud.
GroupingPoint (obsolète) jamais affiché. Clic sur un nœud : Scr_EnvEtage si la BU SITE/BLOC/ETAGE du code existe dans colEnvBU.
Phrase fixe : « Les points de dépôt des BU ne sont pas des étapes du circuit dans Melina : le trajet commence au point de
départ. » Constat : CHJ/A/N02/004 n'est aucun des 9 points de dépôt (DONNEES.md l. 19-21, 40) ; la collecte d'étage vers le
regroupement n'est pas décrite. « Compacteur 1 » n'apparaît que dans la Description (DONNEES_TR4 l. 19-21).

## 6. BU et affectations desservies (B3)
« Desservi · 8 BU · 9 points · 16 affectations (4 PMC, 12 d'un autre type) » (DONNEES.md l. 18-22, 38). Galerie : BU (fiche BU)
· type (fiche flux) · classe (F.puce_classe) · point (Scr_EnvPoints) · « autre type · à vérifier dans Melina » en Chaud.
Tri : B2 sur circuit non B2 d'abord (3 si la classe est renseignée : DASRI A/N00 et A/N05, cytotoxiques A/N03), puis autre
type, puis BU. Pour la logistique c'est le pire cas (DASRI vers un compacteur de camions de la ville), mais le statut reste
« qualité des données » tant que données réelles et classes ne sont pas confirmées (décision 5 ; TRB_T1_terrain § 7.2).

## 7. Écarts (B4 et filtre « Avec écart ») — constats sur les colonnes lues, jamais un jugement
| Écart | Règle de principe | Test |
|---|---|---|
| Affectations d'un autre type | NbAutre > 0 | 12 / 16 |
| Sans étape | NbEt = 0 : « trajet direct », information neutre (un trajet direct est possible) | 0 |
| Non vérifié / Non conforme | Ctrl vide ou « Non vérifié » / Ctrl = « Non conforme » (Chaud) | 0 |
| Contrôle antérieur à la révision | CtrlLe < Debut | 0 |
| Validité expirée / pas en vigueur | Fin < Today() et (Actif ou NbAff > 0) / Debut > Today() et NbAff > 0 | 0 |
| Révision | 2 lignes « Publié » du même code ; affectation active sur un circuit archivé ou inactif | 0 |
| Intersites non approuvé | InterSite et InterSiteApproved non coché, ou justification vide | 0 |
| Intersites non déclaré | sites (1er segment des codes) départ, étapes, enlèvement, BU différents et InterSite = non | 0 |
| Étapes en double | deux étapes du même circuit au même StepOrder | 0 |
| Référence HEL-ISE manquante | recherche vide, code historique présent | 0 |
| Circuit sans affectation | publié, en vigueur, NbAff = 0 : information | 0 |
Point de dépôt non couvert (niveau écran) : point d'une affectation active dont le circuit est vide ou absent de colEnvRout ;
0 aujourd'hui (16/16 ont un circuit, DONNEES.md l. 40). Je refuse « point absent du trajet » : 9 points sur 9 marqués, alors
que Melina ne met pas les points dans le trajet. Variante utile : points ayant au moins une affectation sur un circuit d'un
autre type : 7 sur 9 (seuls A/N02/070 et B/N02/015 n'ont que du PMC ; calcul sur DONNEES.md l. 19-22, à refaire).
Pas de « trajet modifié après contrôle » en V1 : la date du 09/12 22 h 30, identique sur 5 listes (DONNEES.md l. 42), ressemble
à une opération groupée (fausse alerte) ; la bonne source est Melina-History (« Trajet modifié / vérifié »), plus tard.

## 8. Accès
- Tableau de bord : le bloc « Circuits » (env_tdb.py l. 274-292) n'a aucun contrôle cliquable ; le seul lien circuit est
  env_lblSCircL (→ Qualité « autre », l. 263), à garder. Proposition sans contrôle ajouté : env_lblCircM cliquable (OnSelect,
  TabIndex 0, souligné, « › ») : Set(gEnvCirc, First(Filter(colEnvRout, Actif)).ID); Navigate(Scr_EnvCircuits).
- Points et Étage : l'étiquette « Circuit » des galeries (hors bouton) reçoit OnSelect ; fiche BU (btnAff couvre la ligne) et
  fiche flux : plus tard. Sorties : fiches BU et flux, point, étage d'un nœud, Qualité (« sanscirc », « autre »), Melina, Back().

## 9. Hors champ
Tournées réelles (passages, enlèvements, tonnages), collecteurs, agréments, coûts, permis ; carte du trajet (aucune géométrie) ;
Melina-History en V1 ; Frequency, CollectionDays, Schedule, ContainerType, Team, Constraints, OpsNotes ; écriture ; noms.
## 10. Questions
1. CHJ/A/N02/004 est-il le regroupement de tout le bloc A et de B/N02 ? La collecte d'étage est-elle voulue hors Melina ?
2. Lire en V1 Frequency, CollectionDays, Schedule, ContainerType (« non renseigné » si vide) ? Team, Constraints, OpsNotes,
   Description, justification intersites : texte libre, risque de noms de personnes, à exclure ou relire ?
3. Un Brouillon peut-il être Actif, un Publié inactif ? À confirmer par le propriétaire de Melina avant d'en faire un écart.
4. Ajouter CircuitId à FLUX modifie la lecture d'env_tdb.py (pas ses contrôles) : autorisé ? Sinon calcul sur colEnvFluxSrc.
5. Ajouter Melina-Routing et Melina-Routing-Step au test « Tronque » (300 étapes à 30 × 10) ?
6. Nom HEL-ISE des nœuds (« compacteur 1 ») : 12 lectures par ID à la sélection, en V1 ou plus tard ?

## Résumé
1. Deux panneaux comme Points : liste des circuits (En vigueur / Avec écart / Brouillons / Archivés / Tous) et détail.
2. Trajet en galerie verticale Départ → étapes (StepOrder) → Enlèvement ; code historique en repli ; GroupingPoint masqué.
3. Conformité de Melina telle quelle (Conforme neutre), valable pour le seul type du circuit ; détails bruts.
4. Desserte : 8 BU, 9 points, 16 affectations dont 12 d'un autre type (B2 en tête), statut unique « à vérifier dans Melina ».
5. 11 règles d'écart ; point non couvert = affectation sans circuit (0) ; tableau de bord via env_lblCircM, sans contrôle ajouté.
