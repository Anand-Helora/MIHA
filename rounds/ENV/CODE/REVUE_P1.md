# Revue indépendante P1 — Scr_EnvTdb et tuile de Scr_Pole (TRAME, contradiction, 11/12/2026)

Contrôles faits : YAML valide, `verif_studio.py` OK, chaque propriété commence par « = », parenthèses et guillemets équilibrés (OnVisible compris), `''` correctement échappé, noms env_/colEnv/gEnv uniques dans l'appli, aucune écriture (ni Patch de source, ni SubmitForm, ni Remove). Recalcul à la main sur DONNEES.md : 1/24, 8/119, 111, 16, 11/12 (absent Chimiques de labo), 9 points, 12/29, 6 à 8 jours, 3 BU B2, 3 affectations B2 sur PMC, 3 points mixtes, 12/16, 1 circuit, 1 étape : **tous justes**, si les valeurs des recherches sont bien celles supposées (voir 2). Pôle et Site sont du **texte** (App.Formulas lit `Trim(s.Pôle)`, `Trim(s.Site)`).

## Bloquant
Aucun défaut certain de collage.

## À corriger
1. **SITES0 (env_tdb.py l. 68)** : `GroupBy(colEnvBU, Pôle, Site, Lignes)` sur les noms affichés d'une collection SharePoint, sans Trim. LocCharger projette d'abord. Correction : `ForAll(colEnvBU As b, {Pole: Trim(b.Pôle), Site: Trim(b.Site), Cle: Trim(b.Title)})`, puis GroupBy sur Pole et Site. Sinon, une espace finale crée un 25e site.
2. **FLUX (l. 65-67)** : les appariements se font sur le texte affiché des recherches (`'BU d''origine'.Value` contre `Title`, type contre `Title`, Point par `.Value`). Si la colonne affichée n'est pas Title ou le code complet, l'écran montrera « 0 site sur 24 » ou moins de 9 points. Correction : garder `BuId`, `TypeId`, `PointId`, `CircId` (`.Id`) et apparier par ID. Distinct sur PointId.
3. **AffAutreType / AffB2Autre (l. 84, 86)** : avec un circuit introuvable, `CircuitType` est vide, et l'affectation compte comme « autre type ». Ajouter `!IsBlank(CircuitType) &&`.
4. **gEnv.Circ (l. 87, contrôles env_lblCircM/C/D)** : les colonnes du circuit ne sont lues qu'à travers une variable globale. Risque de règle 10 : colonne non demandée à SharePoint, donc « révision » vide et un faux « contrôle non renseigné ». Correction : extraire les champs dans CHIFFRES (`Circ: With({c: First(rout)}, {Code: c.'Code du circuit', Rev: …, Statut: c.'Statut du circuit'.Value, Etat: …, Le: …, Type: …, Depart: …, Enlev: …, Debut: …})`).
5. **Limite de lignes** : aucun contrôle `CountRows >= ProjLimiteLignes` (2000), contrairement à LocCharger. Une liste coupée donnerait des chiffres faux sans le dire. Ajouter ce contrôle dans LIRE, au moins pour BU, Flow et Propositions.
6. **env_lblTProp D (l. 132)** : `DateValue(gEnv.AttMax)` reçoit une date-heure, convertie en texte puis relue selon la langue. Remplacer par `DateDiff(gEnv.AttMax, Now(), TimeUnit.Days)`. Vérifier aussi que CapturedOn est bien une colonne date, et non du texte, sinon Min et Max sont refusés.
7. **Rail de Scr_EnvTdb (galRail OnSelect)** : il vient de `T.rail` (T12). Choisir un autre métier change gNav.Metier mais laisse l'écran environnement affiché. Reprendre la variante de Scr_LocauxTB : `Navigate(Scr_Pole)`.
8. **Scr_Pole** : la tuile est active pour l'environnement, mais `pol_rectTdb.Height` (76/64) et `pol_imgTdb.Y` (707/701) restent conditionnés sur « locaux ». Le sous-titre (Y 709, hauteur 46) déborde donc du cadre de 64. Ajouter ces deux propriétés à `rep`. Autre défaut : `AccessibleLabel` perd son `Coalesce(…, " ")`. Repasser par `t25_assemble.passe_ecran`, qui ajoute aussi les AccessibleLabel et TabIndex des 19 images de Scr_EnvTdb.
9. **MenuMetiers (App.Formulas l. 219)** : la description de l'environnement reste « Consommations et relevés de compteurs. En préparation. ». Elle s'affiche sur Scr_Pole à côté de la tuile active. Mettre à jour Desc.
10. **Décision 10 et maquette** : les boutons « Ouvrir dans Melina », « Ouvrir la coupe du CHJ » et « Fiche du flux DASRI » manquent. Les ajouter, ou écrire noir sur blanc qu'ils sont reportés aux pages 2 et 3.

## Remarques
- Les textes s'écartent de la maquette. Bandeau : la maquette dit « saisies du 3 au 5/12/2026 sur un seul site (CHJ) ». Autres écarts : « absent : Chimiques de labo » (majuscule), « 3/12 au 5/12 », BU B2 en « CHJ/A/N00 » contre « A/N00 », « circuit d'un autre type » contre « circuit PMC », « 1 circuit actif · … · Publié » contre « 1 circuit publié ». Pour le BU, « avec au moins un flux » et « BU des sites renseignés » au lieu de « au CHJ ». Aucun chiffre faux.
- La carte 12/16 garde la bordure chaude ; le contrôle distinct la voulait grise « à confirmer ».
- env_lblCircM fait 340 px, sans retour à la ligne : le texte risque d'être tronqué. Prévoir 420 px ou Wrap.
- env_galPoles n'a pas d'AccessibleLabel (« Déploiement par pôle »).
- NbCirc compte les circuits Actif, pas les circuits Publié.
- Scr_Pole est recopié depuis T25/app_genere : vérifier qu'il n'a pas changé dans Studio depuis T25.
- Délégation : aucune requête filtrée sur une source, tout passe par des collections. Pas de division par zéro (Max partout). Galerie vide sans risque (Max(ThisItem.NbBU, 1)). Règles 1 à 14 : respectées, sauf 10 (point 4).
