# Spécification du flux de dépôt `MIHA_Projets_Justificatif` (T21, table A)

10 décembre 2026, tour 2. **Ce flux n'existe pas.** Une appli canevas n'écrit pas directement un fichier dans une bibliothèque
de documents : il faut un flux. Ce lot ne contient donc aucun contrôle de dépôt. Le bouton « Déposer un justificatif » de la vue
projet ouvre `Scr_ProjMaj` en mode dépôt. Ce mode dit honnêtement « Le dépôt de fichiers depuis MIHA n'est pas encore disponible.
Rien n'a été déposé. » (D13 : le mot « flux » n'est pas montré à l'écran), explique ce qui se passera, et ne propose aucune fausse
zone de dépôt. Le formulaire de mise à jour rappelle « justificatif demandé, jamais exigé ». L'enregistrement des montants ne dépend
jamais d'un justificatif.

Changements du tour 2 : F11 (« Déposé par » recommandé ; mises à jour de montants sans justificatif comptées au pilotage), D13 (textes).
Tour 3 : MIHA lit le motif court dans `'Description du justificatif'` (essai réel dans Studio, arbitrage 2) ; jamais `Description`.

Sources : `rounds/T18/A/PROPOSITION.md` §8, `rounds/T18/A/CONFRONTATION.md` §3 (n° 1 et 2) et §4.3,
`rounds/T18/C/SCHEMA_SHAREPOINT.md` §1 (bibliothèque « Exports MIHA », colonnes, droits, niveau « MIHA - Déposer »).
Décisions d'Anand : **tout le monde** dépose ; le justificatif est **demandé, jamais obligatoire** (règle fixe, 22 h 17) ;
seuls ceux qui peuvent écrire dans « Liste des projets » changent les montants ; aucune purge.

## 1. Rôle

Recevoir un fichier déposé depuis MIHA (vue projet, ou formulaire de mise à jour), le ranger dans
`Exports MIHA/Justificatifs/<n° du projet>/`, poser ses propriétés et renvoyer à MIHA le lien et l'ID créés. Déposer un
justificatif **ne change aucun montant et n'écrit rien au journal** des modifications.

## 2. Déclencheur : Power Apps (V2)

| Entrée | Type V2 | Obligatoire | Contenu envoyé par MIHA |
|---|---|---|---|
| Fichier | Fichier | oui | le fichier choisi : contrôle « Pièces jointes » ou « Ajouter un fichier », `{contentBytes, name}` |
| ProjetId | Nombre | oui | ID SharePoint du projet (`colProj.ID`) |
| ProjetNum | Texte | oui | n° du projet (`colProj.Num`, ex. 000021) : nom du sous-dossier |
| MiseAJour | Texte | non | `aaaammjj-hhmmss-nnn` de la mise à jour en cours (formulaire) ; vide pour un dépôt hors mise à jour |
| Nature | Texte | non | nature de la mise à jour (6 valeurs) ; vide hors mise à jour |
| DateDocument | Texte | non | `aaaa-mm-jj` (date du devis, de l'avenant ou de la facture), saisie facultative |
| Description | Texte | non | ce que montre le document, 255 caractères au plus |

Comme pour l'export, le nom et l'adresse du déposant ne sont pas des entrées. Le flux les lit dans `x-ms-user-name` et
`x-ms-user-email`.

## 3. Connexions

| Connecteur | Compte | Usage |
|---|---|---|
| SharePoint | compte de service « MIHA » | « Créer un fichier » dans `Exports MIHA/Justificatifs/<n°>/`, puis « Mettre à jour les propriétés du fichier » |

Pourquoi le compte de service : le droit « Ajouter » (niveau « MIHA - Déposer ») ne permet pas de poser les propriétés après le
dépôt (`SCHEMA_SHAREPOINT.md` §1). Avec la connexion de service, personne ne peut renommer ni supprimer le fichier d'un autre.
Sans compte de service, le flux ne se construit pas avec une connexion personnelle (décision prudente).

## 4. Étapes

1. **Déclencheur** Power Apps (V2), entrées du §2.
2. **Composer** le nom rangé : `<aaaa-mm-jj_hhmmss>_<nom d'origine nettoyé>`. On garde le nom d'origine, on remplace les
   caractères interdits par SharePoint (`" * : < > ? / \ |` et `#`, `%`) par `_`, et on préfixe l'horodatage. Deux dépôts du même
   nom ne s'écrasent donc jamais.
3. **Contrôles** (avant toute écriture) :
   - taille : refus au-delà de la limite mesurée à la construction. La limite du connecteur et de l'appel depuis Power Apps est à
     mesurer : aucune valeur n'est supposée ici ;
   - type : refus des exécutables (`.exe`, `.bat`, `.cmd`, `.js`, `.vbs`, `.ps1`, `.msi`) ; tout le reste est accepté
     (devis, PDF, images, messages) ;
   - projet : `ProjetId` existe dans « Liste des projets » et son Title = `ProjetNum`. Sinon, refus : un justificatif n'est
     jamais rangé sous le mauvais n°.
4. **Créer un fichier** dans `/Exports MIHA/Justificatifs/<ProjetNum>/`. Le dossier est créé s'il manque.
5. **Mettre à jour les propriétés du fichier** : Titre = Description (ou le nom d'origine si elle est vide) ; Type de fichier =
   Justificatif ; Projet = ProjetId (recherche) ; Mise à jour = MiseAJour ; Nature = Nature ; Date du document = DateDocument ;
   **Description du justificatif** (colonne `DescriptionDoc`, nom affiché renommé par l'arbitre le 10/12 : la bibliothèque a aussi sa
   « Description » native, qu'il ne faut pas employer) = `Déposé par <x-ms-user-name> (<x-ms-user-email>). ` + Description.
6. **Répondre à une application ou à un flux PowerApp** : `statut` = « ok », `id` (nombre) = ID du fichier, `lien` (texte) = lien
   du fichier, `nom` (texte) = nom rangé.
7. **Étendue « Intercepter »** : si l'étape 5 échoue après l'étape 4, supprimer le fichier créé (aucun fichier sans
   propriétés). Répondre `statut` = « erreur » et `message` = la raison (taille, type, projet, autre).

Remarque pour l'audit (F11) : le déposant n'a pas de colonne à lui. Il est écrit au début de « Description du justificatif », parce
que « Créé par » sera le compte de service ; mais cette colonne reste modifiable par le groupe Suivi budgétaire (Collaboration sur `Justificatifs`).
**Recommandé** (expert finance, F11) : une colonne « Déposé par » (Texte), écrite par le flux seul (à l'étape 5, valeur
`x-ms-user-name (x-ms-user-email)`), non modifiable par le groupe Suivi budgétaire. Sa création est une décision d'Anand (question 2
de PROPOSITION.md) ; ce document ne l'invente pas dans le schéma.

## 5. Ce que MIHA lit (déjà en place, ce lot)

- `ProjetsCharger` lit les fichiers d'« Exports MIHA » dont « Type de fichier » = Justificatif, sans les dossiers, dans
  `colProjJustif` : `{ID, ProjetId, Nom, Titre, Lien, MiseAJour, Nature, DateDoc, Desc, Le, Par}` ; `Desc` = `'Description du justificatif'`.
- `ProjOuvrir(id)` relit, à l'ouverture d'une vue projet, les justificatifs de ce projet par `Projet.Id = id` (colonne indexée,
  filtre délégable).
- Onglet « Justificatifs » de la vue projet : un fichier par ligne (titre, nom, date de dépôt, « rattaché au projet » ou « à une
  mise à jour », description), lien qui ouvre le fichier ; liste vide expliquée ; lecture impossible signalée.
- Journal : en tête de chaque bloc « Mise à jour du … », le nom du justificatif dont la colonne « Mise à jour » est égale à celle
  du bloc, ou « sans justificatif ».
- Pilotage, pied du panneau (F11, tour 2) : « mises à jour de montants sans justificatif : n sur m » (blocs « Mise à jour » d'un
  champ montant, réels, sans fichier de même « Mise à jour » dans `colProjJustif`) ; rien de bloquant.

## 6. À coller dans MIHA quand le flux existera (l'arbitre)

1. Studio > Power Automate > ajouter `MIHA_Projets_Justificatif`.
2. `Scr_ProjMaj`, mode dépôt (`locMajMode = "depot"`) : remplacer le cadre « Le dépôt de fichiers depuis MIHA n'est pas encore
   disponible »
   (`pmj_rectDeZone`, `pmj_imgDeZone`, `pmj_lblDeZone`) par :
   - un contrôle « Pièces jointes » ou « Ajouter un fichier » (`pmj_attJustif`), à la place de `pmj_rectDeZone` (560 × 96) ;
   - « Rattacher à » : « ce projet » (par défaut) ou une de ses mises à jour, choisie dans
     `Distinct(Filter(colProjJournal, ProjetId = <id> && !Fictif && !IsBlank(MiseAJour)), MiseAJour)` (affichage « Mise à jour du
     jj/mm/aaaa à hh:mm ») ;
   - « Date du document » (jj/mm/aaaa, `ProjLitDate`) et « Description » (facultatives) ;
   - le bouton « Déposer » (plein) : présent pour tout le monde, inactif seulement tant qu'aucun fichier n'est choisi.
3. Formule de « Déposer » (en-US) :

```
=With({p: LookUp(colProj, Num = locMajProjet), f: First(pmj_attJustif.Attachments)}, Set(gCharge, "Dépôt du justificatif…");
  IfError(With({r: MIHA_Projets_Justificatif.Run({contentBytes: f.Value, name: f.Name}, p.ID, p.Num, Coalesce(locDepMiseAJour, ""),
        Coalesce(locDepNature, ""), ProjBrutDate(ProjLitDate(pmj_txtDepDate.Text)), Trim(pmj_txtDepDesc.Text))},
      If(r.statut = "ok", ProjOuvrir(p.ID); UpdateContext({locMajMsg: "Justificatif déposé : " & r.nom & ". Aucun montant n'a changé.", locMajErr: false}),
        UpdateContext({locMajMsg: "Dépôt refusé : " & r.message, locMajErr: true}))); true,
    UpdateContext({locMajMsg: "Dépôt impossible : rien n'a été déposé. Détail : " & FirstError.Message, locMajErr: true}); false);
  Set(gCharge, ""))
```

4. Dans le formulaire de mise à jour, le dépôt se fait **après** l'enregistrement. MIHA connaît alors la « Mise à jour » écrite.
   Décision prudente : un justificatif n'est jamais rattaché à une mise à jour qui n'a pas été écrite. Le message de succès du
   formulaire propose « Déposer un justificatif pour cette mise à jour », qui ouvre le mode dépôt avec `locDepMiseAJour` et
   `locDepNature` déjà posés.
5. Relancer l'essai de la fusion.

## 7. Qui peut supprimer un justificatif déposé par erreur

Rien n'est décidé (`rounds/T18/A/CONFRONTATION.md` §5). Dans ce lot, personne ne peut supprimer depuis MIHA. La suppression se
fait dans SharePoint par le groupe « Suivi budgétaire » (droit Collaboration sur `Justificatifs`). C'est l'option la plus
prudente : aucune suppression ne se fait en un clic depuis l'appli. Question pour Anand.

## 8. Essais à faire à la construction

1. Dépôt par un utilisateur sans droit sur « Liste des projets » : le fichier est dans `Justificatifs/<n°>/`, avec Projet,
   Description « Déposé par … » ; aucun montant ni aucune ligne de journal n'a changé.
2. Dépôt rattaché à une mise à jour : il apparaît sous le bloc « Mise à jour du … » de la vue projet.
3. Deux fichiers du même nom : deux fichiers distincts (horodatage).
4. Projet inexistant ou n° qui ne correspond pas à l'ID : refus, aucun fichier.
5. Fichier trop gros : refus clair. La limite mesurée est notée ici.
