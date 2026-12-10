# T22, table ronde 2 : avis de l'expert « gestion financière » sur les TR1 de A et B

10 décembre 2026. Lus : `JOURNAL.md`, les six `R_*.md`, les captures C01, C08, C09 et C14 (regardées), `A/TR1.md`, `B/TR1.md`,
la sortie de `A/textes_t22.py`, `docs/T12_journal_sharepoint.md` (état de TEST). Formules relues : `ProjFraicheur`,
`ProjErreurSaisie`, `ProjEurExact`, `ProjRegleMotif`, `NOTES`, `JOURNAL_PIED` (`t21_a.py`) ; `FIL`, `FilCharger` (`t21_b.py`).

Recalcul : script jetable dans `/tmp`, sur `rounds/T17/data/` et sur les valeurs saisies sur TEST d'après `JOURNAL.md`. Aucun seuil
nouveau n'est proposé comme acquis : ce qui en demanderait un est renvoyé à Anand.

## 1. Recalculs

| Valeur | Attendu (recalcul) | Vu | Verdict |
|---|---|---|---|
| Total sans TEST (C01) | 119 ; 38,48 M€ 57/119 ; écart +5,74 M€ sur 12 ; 57,5 % sur 41 ; 15,5 % sur 45 ; A 3, B 10, D 13 | identique | accord |
| Point C (C01, liste réelle) | 2 d'après `T17/data` (000209, 000249) | **3** (Kennedy C 1, Warquignies C 2) | **écart** (F3) |
| Avec TEST (C09) | 120 ; 38 633 768 € 58/120 ; Bassin Est 12 517 467 € 26/59 ; Jolimont 7 938 828 € 14/26 | 38,63 M€ 58/120 ; 12,52 M€ 26/59 ; 7,94 M€ 14/26 | accord |
| Écart net avec TEST | +5 595 952,56 € sur 13 (base 9 385 510 €, +59,6 %) ; 11 hausses +6 215 418 € ; 2 baisses −619 465,44 € | panneau non capturé | calculé (F1) |
| Constat avant enregistrement (C08 rejoué sur 000021) | estimation 1 234,56 € pour 150 000 € : −148 765,44 €, −99,2 % ; engagé 595 226 € > 150 000 € → A | « écart −148 765 € · −99,2 % · points … A (avant : aucun) » | accord |
| Sous-titre de Jolimont | 18 suivis sur 25 | « 18/25 suivis » | accord |

## 2. Remarques, par gravité

### F1. TEST et ses 4 lignes de journal sont encore dans les listes — bloquant (arbitre, puis A)
- **Constat.** `docs/T12_journal_sharepoint.md` note 281 (TEST) et les lignes de journal ID 3 à 6 « à mettre à la corbeille en fin
  d'essais ». Rien n'indique que c'est fait. Tant qu'ils restent :
  - le groupe compte 120 projets et 38,63 M€ 58/120 ;
  - l'écart net passe à +5,60 M€ sur 13, avec 2 baisses ;
  - le sous-titre dit « mise à jour dans MIHA le 10/12/2026 » ;
  - après le collage de T22, TEST entre aussi au point C (fin avant le début).
- **Recommandation (arbitre, avant toute lecture de chiffres ce matin).**
  1. Mettre 281 et les lignes 3 à 6 à la corbeille, et l'écrire dans le journal SharePoint du dossier.
  2. Faire « Relire ».
  3. Contrôler et capturer les valeurs de C01 : 119 ; 38,48 M€ 57/119 ; 19,56 M€ 24/119 ; 18,16 M€ 41/119 ; 5,12 M€ 45/119 ;
     écart +5,74 M€ sur 12 (11 hausses, 1 baisse) ; 57,5 % sur 41 ; 15,5 % sur 45 ; A 3, B 10, C 3, D 13 ; pied « Aucune
     modification enregistrée dans MIHA » (2 lignes fictives).
- **La valeur « Essai » de « Nature de ligne » (proposée par A et B) ne suffit pas.**
  - `ProjetsCharger` ne lit que « Projet ». Un projet « Essai » serait donc invisible dans MIHA, et on ne pourrait plus y tester
    l'encodage.
  - `JOURNAL_PIED` compte toutes les lignes réelles du journal, sans regarder le projet : les lignes d'un projet « Essai » y seraient
    comptées.
  - **A, ce tour** : ajouter `&& ProjetId in colProj.ID` au filtre `r` de `JOURNAL_PIED`, comme le fait déjà `ProjMajTexte`.
  - **Anand** : charger les lignes « Essai » avec une marque qui les exclut de tout agrégat (c'est du code), ou garder la procédure
    corbeille + contrôle ci-dessus.

### F2. Journal et seuils modifiables par tous — bloquant pour les encodeurs, pas pour une lecture (Anand)
- **Constat.** Inchangé depuis T21 (EXP 12, MAN R14, TOP R2) : C05 et C14.
- **Recommandation.**
  - Droits « Ajouter et lire » sur le journal pour les encodeurs, et « MIHA - Paramètres » aux seuls administrateurs, avant la
    première saisie réelle.
  - Une consultation de direction ce matin n'en dépend pas.

### F3. Point C : 3 dans la liste réelle, 2 dans les données de référence — gênant, à vérifier (arbitre, A)
- **Constat.**
  - C01 et C09 montrent Warquignies « C 2 » et 3 au total, avec la règle d'avant T22 (texte : « budget à 0 € avec une estimation,
    ou facturé > engagé »).
  - Les essais de A et B valident « C 2 » sur `T17/data`, dont tous les montants sont en euros entiers.
  - **Hypothèse, non vérifiée** : des centimes dans SharePoint. Dans le json, 000121 (CHW) a engagé = facturé = 6 740 €.
- **Conséquence.** `ProjRegleMotif` écrit les montants par `ProjEur` (euros entiers). Si l'hypothèse est juste, la File et la vue
  afficheraient « facturé 6 740 € > engagé 6 740 € ».
- **Recommandation.** Arbitre : ouvrir le point C dans Studio (lecture seule), relever le 3e projet, corriger la référence des essais
  (C 3). A : `ProjRegleMotif` (A, B, C) en `ProjEurExact`. A et B : un cas à centimes réels dans les jeux d'essai.

### F4. Les baisses ne sont plus listées nulle part — gênant (B)
- **Constat.**
  - L'onglet « Écarts » (les 12 écarts calculables) est devenu « B · Estimation » (`FIL`, clé `ecart`).
  - 000165 (−470 700 €) n'est plus que dans « 1 baisse −471 k€ » du panneau. Une saisie à −99 % le serait aussi, sans liste où la
    retrouver.
  - C'est la moitié de l'écart décomposé (arbitrage 9 de T21).
- **Recommandation (B).**
  - Dans la définition de l'onglet B, un lien « voir les 12 écarts calculables (hausses et baisses) ».
  - Il filtre `colFil` sur `!IsBlank(Estim) && !IsBlank(Budget) && Budget > 0` et trie par écart décroissant.
  - **A**, au choix : rendre « 1 baisse » cliquable vers ce même filtre (`locFilOnglet: "ecart"` et le drapeau).

### F5. Une estimation à −99 % reste « Prêt à enregistrer » en vert — gênant (A ; seuil : Anand)
- **Constat.**
  - Le constat chiffré de A est juste (§1). Il s'affiche en couleur neutre, à côté de « Prêt » en vert.
  - Les points qui apparaissent sont nommés sans leur cause : « A (avant : aucun) ».
- **Recommandation (A, sans nouveau seuil).** Dans `NOTES`, faire suivre chaque nouvelle lettre de `ProjRegleMotif(l, p2)` (« A :
  engagé 595 226 € pour 150 000 € de budget ») ; « À savoir » en couleur Alerte quand `s2 <> s1`.
- **Anand.** Un seuil de baisse serait une ligne de « MIHA - Paramètres ». Les personas proposent 50 % (EXP) ou « < 10 % du budget,
  > 10 fois » (TOP) : c'est à décider, pas à coder cette nuit. La liste des baisses (F4) est le contrôle de rattrapage.

### F6. Fraîcheur : une seule date pour 70 projets — gênant (A)
- **Constat.** « suivi budgétaire au 08/12/2026 · 70/119 suivis » (C01). Or 000110 est au 07/12/2026, et la portée Warquignies a les
  deux dates (ASM R7). Le détail exact n'existe qu'au survol (`ProjFraicheurDetail`).
- **Recommandation.** Dans `ProjFraicheur`, si `Min(s, SuiviAu) <> Max(s, SuiviAu)`, écrire « suivi budgétaire du 07/12/2026 au
  08/12/2026 · 70/119 suivis ». C'est une seule formule, commune aux quatre écrans.

### F7. Couverture du budget dite par un mot de méthode — gênant (A)
- **Constat.** « Budget TVAC 38,48 M€ 57/119 » est suivi de « montant de référence des rapports » (C01, TOP R5). Rien ne dit que
  62 projets n'ont pas de budget.
- **Recommandation.** Remplacer ce texte par « pour 57 projets sur 119 · 62 sans budget », à partir de `ProjNb(t, "Budget")` et
  `CountRows(t) - ProjNb(t, "Budget")`. Une seule étiquette change.

### F8. Centimes : le journal est juste, la vue projet ne l'est pas — gênant (A)
- **Constat.**
  - Le journal est brut et exact (« 1234.56 »). Le journal affiché et la valeur actuelle passent par `ProjEurExact`.
  - Les quatre cases de la vue restent à « 1 235 € », alors que la liste contient 1 234,56 (EXP 2, BEA R10).
- **Recommandation.** `ProjEurExact` dans les quatre cases de la vue. Il donne le même texte que `ProjEur` pour un montant en euros
  entiers : aucun des 119 projets ne change d'aspect. Les agrégats restent en `ProjCourt`.

### F9. Seuil modifié : le pilotage ne le dit pas — gênant (A, ce tour si simple, sinon plus tard)
- **Constat.** C14 indique « 1 diffère de sa valeur par défaut ». Les quatre réglages visibles sont à leur valeur par défaut, donc
  l'écart est ailleurs. Le pilotage affiche la valeur lue (« + 10 % »), sans dire qu'elle a été changée, ni par qui (TOP R2).
- **Recommandation.** `colParam` porte déjà `Defaut`, `Le` et `Par` (T20). `ProjRegleTexte` peut ajouter « (valeur par défaut) » ou
  « (modifié le jj/mm/aaaa par Nom) ».

### F10. Contrôles de saisie : faits et justes, deux précisions — confort (A)
- **Fait et juste.** Fin avant le Début refusée, même quand une seule date change ; incohérence déjà présente signalée au point C,
  sans bloquer une saisie de montants ; montant négatif refusé ; « vide » n'efface qu'avec une correction ou une révision ; 0 €
  distinct de « non renseigné ».
- **Précision 1 (proposé, à confirmer par Anand).** Les quatre colonnes sont des cumuls TVAC : une note de crédit fait baisser le
  cumul, elle ne le rend pas négatif. Message proposé : « montant négatif refusé : saisissez le nouveau cumul ». La question de la
  note de crédit serait alors close.
- **Précision 2.** Le point C a maintenant trois conditions. La page Méthode du modèle de classeur v2 n'en décrit que deux : à noter
  dans `SPEC_FLUX_EXPORT.md`, pour le jour du flux.

### F11. Justificatif demandé mais impossible à déposer — confort (A)
- **Constat.** La règle est tenue : demandé, jamais obligatoire. Mais le dépôt n'existe pas, et « Déposer un justificatif » reste
  actif (ASM R9). Toute mise à jour de montant sera donc « sans justificatif ».
- **Recommandation.** Le bouton passe à « bientôt » (déjà prévu par A). L'aide du motif devient « citez la pièce : n° d'avenant,
  devis ou facture, et sa date » : c'est aujourd'hui le seul endroit où écrire la référence, sans nouvelle colonne.

### F12. Ne pas réécrire les deux lignes fictives du journal — confort (arbitre)
- **Constat.** A propose que l'arbitre les remette au format brut.
- **Recommandation.** Ne pas le faire. On ne modifie pas une ligne du journal, même d'essai. Elles sont exclues des calculs,
  `ProjValJournal` les affiche telles quelles, et la spécification d'export filtre « Donnée fictive = non ». Il suffit d'écrire que
  le format brut s'applique aux lignes réelles.

## 3. Ce matin, et ce qui attend

**Pour un contrôle de gestion crédible ce matin :**
1. F1 : TEST retiré, et les valeurs de C01 retrouvées, capture à l'appui.
2. F3 : le 3e projet du point C identifié.
3. F6 et F7 : la date des chiffres et la couverture du budget dites sans ambiguïté.
4. F4 : une liste des baisses.
5. Avant toute saisie réelle : F2.

**Ce qui doit attendre (décision d'Anand ou lot suivant), sans bricolage cette nuit :** l'écriture de « Suivi budgétaire au » par
MIHA (EXP 11 : les « n/N suivis » ne bougent pas avec une saisie MIHA, la date de mise à jour MIHA le dit à part) ; le seuil de
baisse ; le N° FM journalisé ; la nature « Avenant » ; la saisie en série ; la liste « ce qui a bougé » ; l'export ; « Mes projets ».
