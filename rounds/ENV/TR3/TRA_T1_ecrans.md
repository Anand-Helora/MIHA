# TR-A « Type de BU » — Tour 1 — membre « Power Apps et ergonomie » (11/12/2026)

Question : si un type de BU existe, où et comment MIHA l'affiche, comment montrer son absence sans mentir, quels contrôles
qualité, et comment rester sous les limites de Studio. [O] observé dans le code ou les relevés ; [P] prévision à prouver au codage.

## 1. Point de départ (observé)
- [O] « Helora - Business Units » n'a aucune colonne de type, d'usage ou de service ; une BU = un étage d'un bloc (DONNEES_TR3.md).
- [O] Contrôles de premier niveau, comptés dans `CODE/sortie/*.yaml` : Scr_EnvTdb 114, Scr_EnvFicheBU 98, Scr_EnvFicheFlux 90,
  Scr_EnvProps 84, Scr_EnvPoints 78, Scr_EnvCoupe 76, Scr_EnvQualite 73. Limite constatée : 121 sur le tableau de bord (CONSIGNE.md).
- [O] Ce qui attend déjà le type : ligne « NC » de `surveiller()` (env_tdb.py : puce « non calculable », « couverture attendue,
  poids, coûts, permis ») ; ligne « Usage : non renseigné » et note `evb_lblUsageNote` du volet de la fiche BU (env_fiches.py).
- [O] La liste des BU est déjà lue entière (`colEnvBUSrc`, filtre délégable `StartsWith(Title, "")`, garde-fou `gEnv.Tronque`) :
  ajouter une colonne ne change ni le nombre de lignes (402) ni la délégation.
- [O] Objection de l'équipe A (P1_A) : un étage est souvent mixte (soins + bureaux). Exemple CHJ/A/N00 : locaux USI et
  circulations (DONNEES_REELLES.md). Un type unique par BU risque d'être faux ; d'où la question 1.

## 2. Principe d'affichage : quatre états du type, jamais deux
| État | Condition | Affichage | Effet sur les calculs |
|---|---|---|---|
| Renseigné | valeur présente | libellé de la valeur, texte normal | entre dans le calcul |
| Non renseigné | colonne présente, valeur vide | « type non renseigné », gris #8FA3A5 (6,66:1, P1_C) | exclu du calcul, compté à part |
| Sans objet | étage non spatial (NA, TOUS) | « — » | exclu (déjà « hors coupe ») |
| Colonne absente | avant création de la colonne | état actuel « non calculable » | aucun calcul |
Règles : pas de pourcentage de groupe (décision 2) ; pas de vert ; une BU sans type n'est jamais comptée « sans B2 attendu » ;
une BU de soins **sans aucun flux** est « non renseignée », pas « en défaut » (sinon 111 BU du CHJ passeraient pour des manques).
Le dénominateur est toujours écrit : « 3 BU de soins sur 5 typées ; 111 BU sans type, exclues ».

## 3. Propositions numérotées

**P1 — Lecture (aucun contrôle ajouté).** Dans `BU0` (env_tdb.py), ajouter le champ lu, par exemple
`Usages: Concat(b.'<colonne>', Value, ";")` si choix multiple, ou `Type: b.'<colonne>'.Value` si choix simple. Nom interne
à relever au codage (comme Pôle = field_1). Tant que la colonne n'existe pas, le code ne change pas (une colonne inconnue
est une erreur de formule dans Studio).

**P2 — Tableau de bord, ligne « NC » réutilisée (0 contrôle de plus, 114 reste 114).** Les 5 contrôles `env_*SNC*` gardent
leur place ; seules leurs formules changent. Compteurs à ajouter dans `CHIFFRES` (gEnv), sur les sites déployés :
`Soins: Filter(colEnvBU, Site in dep.Site && "Soins" in Split(Usages, ";").Value)`, `NbSoins`, `SoinsB2` (avec un flux B2),
`SoinsFluxSansB2` (≥ 1 flux et aucun B2), `SoinsSansFlux`, `BuSansType`, `NbTypees` (BU typées).
- Puce : `If(NbTypees = 0, "non calculable", SoinsB2 & " sur " & NbSoins)` ; style « gris » si 0, sinon « verif » (jamais vert).
- Ligne : « BU de soins avec un flux B2 · attendu : bonne pratique, à valider » (aucun texte cité n'impose un flux B2 par
  BU de soins : l'AGW du 30/06/1994, art. 1, classe les déchets par origine ; à confirmer par le conseiller).
- Détail : `SoinsFluxSansB2 & " à examiner · " & BuSansType & " BU sans type, exclues · poids, coûts, permis : non calculables"`.
- Clic : la ligne passe de `txt` à `lbl` avec `OnSelect` (même contrôle, comme B2/Circ/Pts/Qual) → coupe filtrée « soinssansb2 ».
- Tuile « BU » : détail complété « dont n sans type » (même étiquette `env_lblTBUD`).

**P3 — Coupe : un filtre de plus (+1 contrôle, 76 → 77).** Filtre « Soins sans B2 (n) » = `Nb > 0 && !B2 && "Soins" in Usages`.
Ajouter au calcul `gEnvC` les champs `SoinsSansB2` et `SansType`. Place [P] : les 4 filtres actuels occupent x = 72 à 664 et la
liste des sites commence à 772 ; un 5e filtre de 150 px déborde. Libellés raccourcis : « Toutes (119) » 110, « Avec B2 » 100,
« Flux sans B2 » 130, « Sans flux » 120, « Soins sans B2 » 130 → fin vers 678. Pas de couleur par type sur les cases (déjà
3 signes : orange B2, sélection, vide ; la case fait environ 34 px) : le type passe dans `Tooltip` et `AccessibleLabel`
de `evc_lblCase` et dans le texte de `evc_lblBuRes` du volet (0 contrôle).

**P4 — Fiche BU (0 contrôle de plus, 98 reste 98).** Ligne « Usage » du volet (`evb_lblV5`) : valeur ou « non renseigné » gris.
`evb_lblUsageNote` devient conditionnelle : vide → « Type non renseigné dans la liste des BU : couverture attendue non
calculée » ; soins avec flux sans B2 → « À examiner : BU de soins sans flux B2 (bonne pratique, à valider) » ; non-soins
avec B2 → « À examiner : flux B2 sur une BU sans soins (type ou flux à vérifier) ». Libellé de ligne : « Type » ou « Usages »
selon la réponse à Q1. Aucun score, aucun classement (AVIS_CONSEILLER).

**P5 — Fiche flux : rien.** Le type de BU n'y apporte rien ; ne pas toucher (90).

**P6 — Qualité des données (0 contrôle de plus, 73 reste 73).** L'écran est piloté par la table `REGLES` et la collection
`colEnvQualL` : ajouter des règles = ajouter des lignes de données, pas des contrôles.
- `sanstype` : BU d'un site renseigné **avec au moins un flux** et sans type (`BuId in colEnvFlux.BuId && IsBlank(Usages)`).
  Limité aux BU avec flux pour ne pas noyer la liste (111 BU vides au CHJ) ; le total sans type reste sur la tuile.
- `soinssansb2` : BU de soins avec flux, sans flux B2 — libellé « à examiner », pas « non conforme ».
- `b2horssoins` : BU typée sans soins (administratif, technique…) avec un flux B2 — erreur possible du type ou du flux.
- `typeinconnu` : seulement si la colonne est du texte libre (valeur hors liste) ; inutile si c'est un choix (recommandé).
- Galerie `evq_galReg` : 6 lignes de 78 px aujourd'hui (468 px dans une section de 526) ; à 9 règles, passer le modèle à
  52 px (9 × 52 = 468) avec le détail sur 2 lignes, ou `ShowScrollbar = true`. [P] lisibilité à vérifier en 1366×768.

**P7 — Garde-fous Studio.**
- Tableau de bord : 0 contrôle ajouté ; règle à écrire dans l'en-tête d'env_tdb.py : « 114, ne plus rien ajouter ».
- Compter les contrôles de premier niveau après génération (même méthode que ci-dessus) et lancer le vérificateur
  (départ 0/0/0/9/0, aucune hausse, P1_C).
- Les calculs restent sur collections locales (402 BU) : `in`, `Split`, `Concat` ne posent pas de délégation.
- Ne pas lire HEL-ISE pour déduire le type sur le tableau de bord (57 244 lignes ; seuls Titre, Bloc, Item_ID, Créé, Modifié
  sont indexés, DONNEES_REELLES.md).

**P8 — Aide au remplissage, optionnelle (fiche BU seulement, +1 contrôle, 98 → 99).** Étiquette « Services des locaux
(HEL-ISE) : … » = services distincts (field_9) des locaux de l'étage, comme indice pour la personne qui renseigne le type,
jamais comme type. [P] le filtre sur BU (field_11) n'est pas indexé : risque de seuil sur une liste de plus de 5 000 éléments ;
filtrer d'abord sur Bloc (field_3, indexé). À écarter si le test de délégation échoue.

**P9 — Pas d'écriture.** MIHA ne propose pas de formulaire pour saisir le type : la colonne est remplie dans la liste
des BU par ses responsables (lien « Ouvrir la liste des BU » éventuel, à décider). Aucun `Patch` (P1_C, contrôle par recherche).

## 4. Ce que MIHA n'affiche pas, même avec le type
Pourcentage de couverture du groupe ; couleur verte ; « conforme » ; poids, coûts, permis (aucune donnée) ; attentes autres
que « soins → B2 » (matrice du conseiller non validée, R/BP à marquer) tant qu'elles ne sont pas validées.

## 5. Questions pour Anand
1. Type unique (« usage dominant ») ou choix multiple (« usages présents » : soins, médico-technique, administratif,
   technique, logistique-cuisine…) ? Le choix multiple traite les étages mixtes ; la liste des valeurs est à fixer avec le
   responsable environnement.
2. Colonne de type « Choix » (recommandé : pas de valeur hors liste) ou texte ? Nom de la colonne ?
3. Qui la remplit, et pour quel périmètre d'abord : les 8 BU avec flux du CHJ, ou les 119 BU du CHJ ?
4. La règle « une BU de soins devrait avoir un flux B2 » est-elle une bonne pratique retenue par le responsable
   environnement ? Sinon la ligne du tableau de bord affiche seulement le décompte par type, sans « attendu ».
5. Les autres attentes de la matrice du conseiller (type de BU × flux) seront-elles stockées quelque part (par exemple une
   colonne dans Melina-Type) ou restent-elles hors MIHA ? Une table codée en dur dans l'appli a été écartée (P2_B, critique 4).
6. La tuile doit-elle n'afficher la couverture qu'une fois tous les étages d'un site typés, ou dès le premier, avec le
   dénominateur écrit ?
7. P8 (indice HEL-ISE sur la fiche BU) : utile, ou hors sujet ?

## Sources
CONSIGNE.md et DONNEES_TR3.md (TR3) ; TRAME_DECISION.md (décisions 2, 4, 8, 9) ; P1_A_metier.md ; P1_C_powerapps_ux.md ;
P2_B_sur_A.md ; AVIS_CONSEILLER.md ; DONNEES_REELLES.md ; code env_tdb.py, env_coupe.py, env_fiches.py, env_qualite.py ;
comptes de contrôles relevés le 11/12/2026 dans CODE/sortie/*.yaml.
