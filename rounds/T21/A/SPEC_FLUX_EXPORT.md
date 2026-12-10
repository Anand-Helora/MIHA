# Spécification du flux d'export `MIHA_Projets_ExportExcel` (T21, table A)

10 décembre 2026, tour 2. **Ce flux n'existe pas.** Ce lot ne l'appelle donc nulle part. Le bouton du pilotage dit « Exporter le
classeur · bientôt » et le panneau « L'export du classeur n'est pas encore disponible dans MIHA » (arbitrage 11, D13 : le mot
« flux » et le nom « Journal des exports » ne sont pas montrés à l'écran) ; MIHA lit seulement « Journal des exports » (0 ligne
aujourd'hui). Ce document décrit le flux à construire et ce que l'arbitre devra coller dans MIHA le jour où il existera.

Changements du tour 2 : F6 (une règle non calculable n'est jamais envoyée comme 0), F8 (données relues avant l'envoi, date des données
affichée, détail des dates de suivi, statut décidé par un nombre), D13 (textes de l'écran).
Tour 3 (arbitrage 2, décision 6 ; F20) : `ProjControle` ne compare **que ce que le modèle v2 contient** (le modèle reste tel quel,
décision d'Anand). Les six indicateurs proposés au tour 2 (bases des taux, hausses, baisses, estimations sans budget comparable) sont
retirés : ils attendent une v3 du modèle, à décider par Anand (§9).

Sources : `rounds/T17/ARBITRAGE.md` §8, `rounds/T18/C/PROPOSITION.md` §9 et §10 (classeur v2, Office Script
`RemplirClasseurProjets` v2), `rounds/T18/C/SCHEMA_SHAREPOINT.md` §1 et §2, `rounds/T18/A/CONFRONTATION.md` §4.4 (cinq états).
Décisions d'Anand reprises : **un seul export**, sans choix de portée ; le classeur Excel et son PDF sortent du même bouton ;
le nom du lanceur figure sur la page de garde ; aucune purge.

## 1. Rôle

Produire, à la demande d'un utilisateur de MIHA, un classeur Excel A4 (modèle `MIHA_Projets_Modele_v2.xlsx`, inchangé) et
son PDF, à partir des projets en cours lus par MIHA. Le flux contrôle le classeur contre les valeurs de MIHA. Il range les deux
fichiers dans `Exports MIHA/Exports/<aaaa>/` et suit son avancement dans « Journal des exports ». MIHA lit cet avancement.

## 2. Déclencheur : Power Apps (V2)

| Entrée | Type V2 | Obligatoire | Contenu envoyé par MIHA |
|---|---|---|---|
| Projets | Texte | oui | `ProjExportLignes(t)` (texte JSON) : une ligne par projet en cours (§6) |
| Surveiller | Texte | oui | `ProjSurveiller(t)` (texte JSON) : `{regle, no}` pour les points d'attention A à D |
| Controle | Texte | oui | `ProjControle(t)` (texte JSON) : `{Indicateur, Valeur}` calculés par MIHA |
| Ids | Texte | oui | `";" & Concat(t, ID & ";")` : ID SharePoint des projets exportés, pour lire leur journal |
| SuiviAu | Texte | non | date du suivi le plus récent, `aaaa-mm-jj` (vide si aucun suivi daté) |
| SuiviDetail | Texte | non | `ProjSuiviTexte(t)` (F8) : « suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 », imprimé sur la garde |
| DonneesLuesLe | Texte | oui | `Text(gProjLu, "yyyy-mm-ddThh:mm:ss")` |
| SeuilEstimation | Nombre | non | `ProjSeuil("Projets.SeuilEstimation")` : vide si illisible (le classeur écrit alors « illisible ») |
| SeuilEngage | Nombre | non | `ProjSeuil("Projets.SeuilEngage")` |
| Mail | Oui/Non | oui | case « M'envoyer le lien par mail » |

`t` = `Filter(colProj, ProjEnCours(Phase))`. Le nom et l'adresse du lanceur ne sont pas des entrées. Le flux les lit dans les
en-têtes de l'appel (`triggerOutputs()?['headers']?['x-ms-user-name']` et `['x-ms-user-email']`). Personne ne peut donc lancer un
export au nom d'un autre.

## 3. Connexions (connecteurs standard)

| Connecteur | Compte | Usage |
|---|---|---|
| SharePoint | compte de service « MIHA » (à créer, `SCHEMA_SHAREPOINT.md` §0) | « Journal des exports » (créer, mettre à jour) ; « Journal des modifications des projets » (lire) ; « Exports MIHA » (créer les fichiers, poser leurs propriétés) ; « Modèles MIHA » (lire le modèle) |
| Excel Online (Business) | compte de service | « Exécuter un script » : `RemplirClasseurProjets` v2 |
| OneDrive Entreprise | compte de service | « Convertir un fichier » en PDF : copie de travail dans son OneDrive, supprimée ensuite |
| Office 365 Outlook | compte de service | mail facultatif, seulement si le statut final est **Prêt** |

Si le compte de service n'existe pas le jour de la construction, aucune connexion personnelle ne le remplace. Décision prudente :
les fichiers d'un export ne doivent pas appartenir à une personne.

## 4. Étapes

1. **Déclencheur** Power Apps (V2), entrées du §2.
2. **Créer un élément** dans « Journal des exports » : Titre = `Projets_HELORA_<aaaa-mm-jj_hhmm>` (heure belge) ;
   Statut = En cours ; Étape = `1/6 Lecture du journal` ; Lancé par = x-ms-user-name ; Adresse du lanceur = x-ms-user-email ;
   Projets exportés = nombre d'éléments de Projets ; Suivi budgétaire au ; Données lues le ; Seuil estimation ; Seuil engagé ;
   Méthode = Office Script ; Version du modèle = `MIHA_Projets_Modele_v2`.
3. **Répondre à une application ou à un flux PowerApp** : sortie `idexport` (nombre) = ID de l'élément créé. Le flux est
   asynchrone. MIHA récupère tout de suite la main et suit l'avancement dans la liste.
4. **Étendue « Essayer »** :
   - a. Étape `1/6`. Obtenir les éléments du journal dont `Projet` est dans Ids et `Donnée fictive` = non, puis « Sélectionner »
     `{evt, no, site, champ, nature, avant, apres, motif, fichier, auteur, justificatif}`. Le justificatif est le nom du fichier
     d'« Exports MIHA » dont la colonne « Mise à jour » est égale à celle de la ligne, ou vide.
   - b. Compter les lignes `Donnée fictive` = oui (2 aujourd'hui). Elles sont exclues et leur nombre est imprimé.
   - c. Étape `2/6`. Copier le modèle v2 dans `Exports MIHA/Exports/<aaaa>/Projets_HELORA_<aaaa-mm-jj_hhmm>_e<ID>.xlsx`.
   - d. Composer `Parametres` (`rounds/T18/C/PROPOSITION.md` §9 d, avec Seuil engagé en plus).
   - e. Étape `3/6`. Exécuter le script `RemplirClasseurProjets` v2 (projets, surveiller, journal, parametres, controle). Il
     renvoie le texte du contrôle.
   - f. Étape `4/6`. Poser les propriétés du classeur : Type de fichier = Classeur Excel ; Export n° = ID ; Suivi budgétaire
     au ; Version du modèle ; Contrôle.
   - g. Étape `5/6`. Copier le classeur dans le OneDrive du compte de service, le convertir en PDF, créer le PDF à côté du
     classeur (Type de fichier = PDF, Export n° = ID), puis supprimer la copie de travail.
   - h. Étape `6/6`. Mettre à jour « Journal des exports » : Statut = **Prêt** si le **nombre** d'indicateurs en écart renvoyé par
     le script vaut 0, sinon **À vérifier** (F8 : le statut ne dépend plus d'un libellé ; le texte du contrôle reste pour l'affichage) ;
     Classeur et PDF = liens des deux fichiers ; Contrôle ; Lignes de journal réelles ; Lignes fictives exclues ; Durée (s). Le script
     `RemplirClasseurProjets` v2 doit donc renvoyer `{ecarts: nombre, texte: texte}` (à ajouter au script de T18 C).
   - i. Si Mail = oui **et** Statut = Prêt : envoyer au lanceur les deux liens. Rien n'est envoyé dans les autres cas.
5. **Étendue « Intercepter »** (exécutée si « Essayer » a échoué ou expiré) : Statut = **Erreur** ; Message = message de l'action en
   échec ; supprimer le classeur à moitié rempli s'il existe. Rien n'est envoyé.

Les durées ne sont pas mesurées. Les « 120 s » de T18 sont une limite de réponse, pas une durée. La mesure se fera au premier
essai, sur une copie (P20 de T17).

## 5. Ce que MIHA lit (déjà en place, ce lot)

`ProjExportLire()` lit la dernière ligne de « Journal des exports » dont « Adresse du lanceur » = `User().Email`. Ce filtre est
délégable (colonne indexée) ; le tri se fait sur ID décroissant. Le bouton et le panneau affichent les cinq états
(`rounds/T18/A/CONFRONTATION.md` §4.4) :

| Statut de la ligne | Bouton (si l'export est d'aujourd'hui) | Panneau |
|---|---|---|
| aucune ligne | « Exporter le classeur · bientôt » | « L'export du classeur n'est pas encore disponible dans MIHA. Quand il le sera, ce bouton produira en une fois le classeur A4 et son PDF, pour tout le groupe, à votre nom. » ; « Aucun export lancé à votre nom. » |
| En cours | « Export en cours » | Étape, lanceur, heure ; minuteur de 5 s qui relit la ligne tant que le panneau est ouvert |
| Prêt | « Classeur prêt » | « Données lues le … · suivi budgétaire au … », contrôle, lanceur ; liens « Ouvrir le classeur Excel » et « Ouvrir le PDF » ; si des lignes réelles du journal sont plus récentes que les données lues : « Des montants ont changé depuis cet export (n changements) : relancez avant de diffuser. » (F8) |
| À vérifier | « Classeur à vérifier » (Alerte) | données lues le …, écart du contrôle, « À ne pas diffuser avant vérification par un administrateur du module. » (D13, question 4 à Anand) ; lien vers le classeur, pas le PDF |
| Erreur | « Export en erreur » (Danger) | « L'export n'a pas abouti : rien n'a été diffusé. » et le message |

`ProjExportLire()` lit aussi « Données lues le » (colonne `DonneesLuesLe` du schéma T18 C §2) ; si elle est vide, l'heure de création
de la ligne la remplace.

Un export daté d'un autre jour ne change pas le libellé du bouton. Le panneau l'indique seulement : « Dernier export :
jj/mm/aaaa à hh:mm (prêt) ». Un « Classeur prêt » de la semaine passée ne doit pas laisser croire que les chiffres du jour sont
exportés.

## 6. À coller dans MIHA quand le flux existera (l'arbitre, dans cet ordre)

1. Studio > Power Automate > ajouter `MIHA_Projets_ExportExcel`.
2. App.Formulas : ajouter les trois fonctions ci-dessous, en en-US ici. `T.to_fr` les convertit. Elles n'utilisent que la couche
   de la table A. Les libellés de `ProjControle` doivent être **exactement** ceux de la colonne Indicateur de `tControle` dans
   le modèle v2. Ce document reprend ceux de `rounds/T18/C/gen_classeur.py` (`miha()`, 23 indicateurs). Le texte de T18 C parle
   de 19 lignes : il faut vérifier sur le modèle avant de coller.

```
ProjExportLignes(t: TProjs): Text = JSON(ForAll(t As p, {no: p.Num, hopital: ProjSiteNom(p.Site), site: p.Site, bassin: p.Bassin,
  ville: LookUp(ProjSites, Code = p.Site, Ville), pole: Blank(), titre: p.Intitule, phase: p.Phase, fm: p.FM, debut: ProjBrutDate(p.Debut),
  fin: ProjBrutDate(p.Fin), budget: p.Budget, revue: p.Estim, engage: p.Engage, facture: p.Facture, suivi: ProjBrutDate(p.SuiviAu)}), JSONFormat.Compact);
ProjSurveiller(t: TProjs): Text = JSON(Ungroup(ForAll(Filter(ProjRegles, ProjRegleOk(Lettre)) As r, {L: ForAll(Filter(t, ProjRegle(r.Lettre, ThisRecord)) As p,
  {regle: r.Lettre, no: p.Num})}), "L"), JSONFormat.Compact);   // F6 : seulement les règles calculables
ProjControle(t: TProjs): Text = JSON(Table(
  {Indicateur: "Projets en cours", Valeur: CountRows(t)},
  {Indicateur: "Budget TVAC : somme", Valeur: ProjSomme(t, "Budget")}, {Indicateur: "Budget TVAC : renseignés", Valeur: ProjNb(t, "Budget")},
  {Indicateur: "Estimation revue TVAC : somme", Valeur: ProjSomme(t, "Estim")}, {Indicateur: "Estimation revue TVAC : renseignés", Valeur: ProjNb(t, "Estim")},
  {Indicateur: "Engagé TVAC : somme", Valeur: ProjSomme(t, "Engage")}, {Indicateur: "Engagé TVAC : renseignés", Valeur: ProjNb(t, "Engage")},
  {Indicateur: "Facturé TVAC : somme", Valeur: ProjSomme(t, "Facture")}, {Indicateur: "Facturé TVAC : renseignés", Valeur: ProjNb(t, "Facture")},
  {Indicateur: "Écart estimation − budget", Valeur: ProjEcart(t)}, {Indicateur: "Écart : projets comparables", Valeur: ProjNbComp(t, "Estim")},
  {Indicateur: "Taux d'engagement", Valeur: ProjTaux(t, "Engage")}, {Indicateur: "Taux d'engagement : projets", Valeur: ProjNbComp(t, "Engage")},
  {Indicateur: "Taux de facturation", Valeur: ProjTaux(t, "Facture")}, {Indicateur: "Taux de facturation : projets", Valeur: ProjNbComp(t, "Facture")},
  {Indicateur: "Règle A : engagé > budget", Valeur: If(ProjRegleOk("A"), CountIf(t, ProjRegle("A", ThisRecord)), Blank())},
  {Indicateur: "Règle B : estimation > budget + seuil", Valeur: If(ProjRegleOk("B"), CountIf(t, ProjRegle("B", ThisRecord)), Blank())},
  {Indicateur: "Règle C : données à vérifier", Valeur: If(ProjRegleOk("C"), CountIf(t, ProjRegle("C", ThisRecord)), Blank())},
  {Indicateur: "Règle D : exécution sans montant", Valeur: If(ProjRegleOk("D"), CountIf(t, ProjRegle("D", ThisRecord)), Blank())},
  {Indicateur: "Projets datés", Valeur: CountIf(t, !IsBlank(Debut))}, {Indicateur: "Projets avec une Fin", Valeur: CountIf(t, !IsBlank(Fin))},
  {Indicateur: "Fins dépassées", Valeur: CountIf(t, ProjFinDepassee(ThisRecord))},
  {Indicateur: "Lignes du tableau des échéances", Valeur: CountIf(t, !IsBlank(Debut))}), JSONFormat.Compact);
```

   Une somme sans montant renseigné reste vide (`null` en JSON). Le script l'écrit vide, jamais 0. Une règle non calculable part
   vide aussi (F6) : le modèle doit imprimer « non calculé » pour une valeur vide de règle (à vérifier dans le script v2, et à
   ajouter si besoin, au script seulement). Les 23 indicateurs ci-dessus sont ceux du modèle v2 (`gen_classeur.py`, `miha()`) : un
   indicateur que le modèle n'a pas ferait passer chaque export en « À vérifier » (F20). Le « pôle » n'est pas dans `colProj` (contrat
   commun) : il part vide.
3. Scr_Projets, panneau d'export : ajouter le bouton « Lancer l'export » (`prj_btnExLancer`, x 952, y 246, 150 × 36, plein),
   la case « M'envoyer le lien par mail » (`prj_chkExMail`) et le texte de la case du bas. Le bouton est **absent** pendant un
   export « En cours ». Sa formule (en-US) :

```
=ProjetsCharger(true);                                          // F8 : les données envoyées sont celles de maintenant
If(gProjEtat <> "pret", Set(gProjExportErreur, "La liste n'a pas pu être relue : l'export n'est pas lancé."),
 With({t: Filter(colProj, ProjEnCours(Phase))}, Set(gCharge, "Lancement de l'export…");
  IfError(MIHA_Projets_ExportExcel.Run(ProjExportLignes(t), ProjSurveiller(t), ProjControle(t), ";" & Concat(t, ID & ";"),
      If(CountIf(t, !IsBlank(SuiviAu)) = 0, "", Text(Max(t, SuiviAu), "yyyy-mm-dd")), ProjSuiviTexte(t), Text(gProjLu, "yyyy-mm-ddThh:mm:ss"),
      ProjSeuil("Projets.SeuilEstimation"), ProjSeuil("Projets.SeuilEngage"), prj_chkExMail.Value); ProjExportLire(); true,
    Set(gProjExportErreur, "L'export n'a pas pu démarrer : " & FirstError.Message); false); Set(gCharge, "")))
```

4. Bouton du pilotage : retirer « · bientôt » (`prj_lblExport`, cas par défaut : « Exporter le classeur ») ; panneau : remplacer le
   texte par défaut de `prj_lblExTexte` par « Un seul classeur : tout le groupe, A4 imprimable, avec son PDF, à votre nom. » et celui de
   `prj_lblExApres` par « Un export à la fois ; vous pouvez continuer à travailler pendant qu'il tourne. »
5. Relancer `essai_a.py` (ou celui de la fusion) : le contrôle 6 ne permet aucune écriture SharePoint ; l'appel d'un flux n'en est
   pas une.

## 7. Droits et sécurité

- Le flux écrit avec le compte de service. Les utilisateurs du module ont seulement le droit de lire sur `Exports` et sur
  « Journal des exports » (`SCHEMA_SHAREPOINT.md` §1, §2).
- Le classeur est un document de lecture. Une donnée se corrige dans MIHA, jamais dans le classeur. Le panneau le dit déjà.
- Aucune purge (Anand, 20 h 09).

## 8. Essais à faire à la construction (sur une copie, hors production)

1. Export réel : la ligne du journal passe En cours (1/6 à 6/6), puis Prêt ; le classeur et le PDF existent ; « Contrôle réussi :
   les n indicateurs sont identiques ».
2. Contrôle en écart, forcé sur une copie du modèle : À vérifier ; aucun mail ; le classeur est gardé.
3. Panne, par exemple un modèle renommé : Erreur et message ; aucun fichier partiel.
4. Lancement par un utilisateur en lecture seule : la ligne porte son nom (en-têtes), pas celui du compte de service.
5. Durée mesurée et notée dans « Durée (s) ».

## 9. Ce qui attend une v3 du modèle (question à Anand, F20)

Le papier v2 imprime « 57,5 % sur 41 » sans sa base, alors que l'écran du pilotage la montre (arbitrage 9). Si Anand accepte une v3 du
modèle, ajouter à `tControle` et à la page « L'essentiel » :
```
  {Indicateur: "Taux d'engagement : budget de référence", Valeur: ProjBase(t, "Engage")},
  {Indicateur: "Taux de facturation : budget de référence", Valeur: ProjBase(t, "Facture")},
  {Indicateur: "Écart : hausses", Valeur: ProjHausse(t)}, {Indicateur: "Écart : baisses", Valeur: ProjBaisse(t)},
  {Indicateur: "Estimations sans budget comparable : somme", Valeur: With({h: ProjEstimHors(t)}, If(IsEmpty(h), Blank(), Sum(h, Estim)))},
  {Indicateur: "Estimations sans budget comparable : projets", Valeur: CountRows(ProjEstimHors(t))},
```
et l'impression de « non calculé » pour une règle dont la valeur est vide. Sans v3, rien de cela n'est envoyé.

## 10. T22 (10/12/2026, tour 2) : le point C a trois conditions
Depuis la T22, `ProjRegle("C", p)` compte aussi une **fin avant le début** (`ProjDatesKo`, règle fixe), en plus de « budget à 0 € avec
une estimation » et de « facturé > engagé » (réglable). La page Méthode du modèle de classeur v2 n'en décrit que deux : à ajouter le
jour où le flux d'export est construit (remarque F10 de l'avis financier). Les motifs (`ProjRegleMotif`) sont écrits au centime quand
le montant en a (`ProjEurExact`, décision 1 de `rounds/T22/X/ARBITRE_2.md` : 000121, facturé 6 740,31 € > engagé 6 740,30 €).
