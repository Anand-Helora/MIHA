# T22 — Avis de la direction sur les TR1 des tables A et B (`AVIS_DIR_2.md`)

10 décembre 2026, table ronde 2. Lecteur : Haute direction ou directeur de Département, qui a 30 secondes.
Lu : `JOURNAL.md`, les six `R_*.md` (surtout TOP et MAN), `A/TR1.md`, `B/TR1.md`, les captures C01 et C14, `docs/T12_journal_sharepoint.md`
et `docs/T13_journal_sharepoint.md`, `rounds/T20/F/t20.py` (colonne Modifiable). Rien n'est inventé ; aucun changement graphique proposé,
seulement des textes ou des données. Référence : C01 (03 h 20, avant TEST) : 119 projets, A 3, B 10, C 3, D 13, 38,48 M€ (57/119), 70/119 suivis.

## 1. Verdict

- **Les TR1 règlent les défauts communs aux six personas** : recherche des projets, fin avant début, messages de saisie, onglet vide,
  groupe fantôme du planning, mêmes nombres A à D dans la File et au pilotage, lenteur de la File.
- **Ce qui bloque la publication de ce matin ne relève pas du code** : le projet TEST est encore dans la liste (D9) ; les seuils et le
  journal sont modifiables par tous (D10). C'est à l'arbitre et à Anand de les régler.
- **Ce qui manque à la direction** : le pilotage dit où l'on en est et ce qui dérape, jamais qui doit agir. Les deux tables disent qu'aucune
  colonne de gestionnaire n'existe ; les documents disent le contraire (D3).

## 2. Le pilotage répond-il en 30 secondes ?

**D1 — Où en sommes-nous : le total cité en comité ne dit pas qu'il porte sur la moitié des projets (TOP R5)**
- **Constat.** C01 : « Budget TVAC 38,48 M€ », « 57/119 » en petit gris, et dans la case des rapports « montant de référence des
  rapports », un mot de méthode. A classe ce point « plus tard ». C'est mon avis de T21 (D22) qui avait fait retirer « 62 sans budget » ;
  le texte mis à la place est moins clair.
- **Gravité** : gênant. **Recommandation (A, texte seul)** : la même case dit « sur 57 des 119 projets · 62 sans budget (voir la file) ».

**D2 — Qu'est-ce qui dérape : A à D ne se lisent qu'au total et par hôpital (MAN R1)**
- **Constat.** Pas de marqueurs sur les lignes de bassin ni de total ; A dit qu'ils ne tiennent pas dans la colonne. Le panneau d'un
  bassin ou d'un hôpital ne donne pas ses comptes A à D : un manager additionne de tête.
- **Gravité** : gênant, ne bloque pas. **Recommandation (A, tour 3 ou lot suivant)** : ajouter au sous-titre du panneau d'un bassin ou
  d'un hôpital un texte calculé, « Points : A 1 · B 2 · C 1 · D 3 », sans toucher au tableau.

**D3 — Qui doit agir : la réponse existe dans les données, et les deux tables l'ont classée à tort**
- **Constat.** A (MAN R12, BEA R4, TOP R12) et B (BEA R4) écrivent « aucune colonne de gestionnaire dans « Liste des projets » ». Or
  `docs/T13_journal_sharepoint.md` dit « gestionnaire dans « Projet Par » », `rounds/T17/CONSIGNE.md` compte « ProjetPar 57/119 »,
  `rounds/T21/CONSIGNE.md` cite la colonne, et TEST porte « Projet Par » = « MIHA essai de nuit ».
- **Gravité** : gênant (la File dit ce qui manque, pas à qui le demander), sans bloquer. **Recommandation** : A et B corrigent leur
  classement au TR2. Plus tard, A ajoute `Par` à `colProj` et à `TProj` (cela touche le contrat avec B) et l'affiche dans l'identité de la
  vue projet ; « Mes projets » attend qu'Anand dise ce que contient la colonne. Pas ce matin : changer le type ajoute un risque au collage.

**D4 — Un seuil peut changer sans que le pilotage le dise (TOP R2)**
- **Constat.** Chaque point affiche « seuil réglable ». C14 dit « 1 diffère de sa valeur par défaut » et « Modifié par … le … », mais le
  pilotage ne le dit pas. `colParam` contient déjà `Defaut`, `Le` et `Par`.
- **Gravité** : important tant que D10 n'est pas réglé (contrôle compensatoire). **Recommandation (A, `ProjRegleTexte`)** : « valeur
  par défaut » quand la valeur égale le défaut, sinon « modifié le jj/mm/aaaa par <nom>, défaut 10 % ».

## 3. « Aller à »

**D5 — Bonne réponse au geste quotidien ; deux réglages avant publication**
- **Constat.** `ProjCherche` trouve un n° avec ou sans zéros, un N° FM ou des mots de l'intitulé, clôturés compris : un résultat ouvre le
  projet, plusieurs donnent une liste, aucun renvoie aux Locaux. Mais la recherche ouvre la vue sur « Journal » (B TR1 §5), vide pour
  presque tous les projets, alors que les listes ouvrent « Dates et suivi » (D14 de T21). Et au pilotage, un résultat unique pose aussi
  `gProj.Site` : ce filtre suit dans le planning et la File sans que rien le dise.
- **Gravité** : confort pour l'onglet ; gênant pour le filtre posé en silence.
- **Recommandation (A).** `locOnglet: "dates"` dans `aller_projets`. Quand la recherche pose un hôpital, le message le dit : « ouvert dans
  Jolimont ; Total HELORA pour revenir au groupe ». B garde la portée dans ses titres (fait au TR1).

## 4. Lisibilité des messages

**D6 — Saisie : nettement mieux ; une phrase reste lourde**
- **Constat.** « À corriger » séparé de « À compléter », raisons en clair, plus de « illisible » : un non-spécialiste comprend. Mais « À
  savoir : après enregistrement : … · points d'attention après enregistrement : A (avant : aucun) » dit deux fois « après enregistrement »
  et ne dit pas que cela n'empêche pas d'enregistrer.
- **Gravité** : confort. **Recommandation (A)** : « À savoir, sans blocage : estimation revue 1 234,56 € pour un budget de 150 000 € (écart
  −99,2 %). Après enregistrement, ce projet entrera au point A. »

**D7 — Planning : une fin avant le début a l'air d'une fin dépassée**
- **Constat.** B marque ces lignes « comme une fin dépassée » (icône, date de fin en rouge) ; l'explication n'est que dans l'info-bulle.
  TEST (fin au 31/12/2026) s'afficherait en rouge dans « Fin d'ici au 31/12 », alors que la date n'est pas passée.
- **Gravité** : gênant (un même code visuel pour deux sens, le sens exact seulement au survol).
- **Recommandation (B, texte seul).** Colonne Fin : « 31/12/2026 · avant le début » (`ProjDatesTexte` de A), comme la vue projet.

**D8 — File : « D · Sans montant » se confond avec « Budget à encoder »** (confort, B) : « D · Exécution sans montant » si la largeur le
permet ; sinon commencer la définition de l'onglet par « En exécution, aucun des quatre montants ».

## 5. Risques à la publication

**D9 — TEST est toujours dans la liste et fausse les chiffres du groupe (TOP R1, MAN R6)**
- **Constat.** Dans `docs/T12_journal_sharepoint.md`, le projet ID 281 et les lignes de journal 3 à 6 sont « à mettre à la corbeille en
  fin d'essais », sans entrée de clôture. Tant qu'il existe : 120 projets, 38,63 M€ (58/120), « mise à jour dans MIHA le 10/12/2026 » au
  groupe. Avec la règle de A, il entre en plus au point C.
- **Gravité** : bloquant pour la publication.
- **Recommandation (arbitre, dans cet ordre).** (1) Essais d'écriture dans Studio sur TEST (fin avant début, « À corriger »,
  « Changement de phase » avec dates). (2) TEST et lignes 3 à 6 à la corbeille, noté au journal SharePoint. (3) Relire et retrouver C01 :
  119, A 3, B 10, D 13, 38,48 M€ (57/119), « Aucune modification enregistrée dans MIHA ». (4) Si C n'est plus à 3, ouvrir le point C :
  c'est un vrai projet aux dates incohérentes (règle nouvelle), pas un défaut. Ensuite, Anand crée la valeur « Essai » de « Nature de
  ligne » proposée par A : `colProj` exclut déjà tout ce qui n'est pas « Projet ».

**D10 — Seuils et journal modifiables par tout contributeur du site (TOP R2, MAN R14, EXP 12)**
- **Constat.** Publier ne change aucun droit SharePoint. Mais cela montre les boutons « Modifier » des Paramètres et « Mettre à jour » à
  tous ceux qui ont l'appli et les droits du site. MIHA ne fait qu'ajouter des lignes au journal, mais le journal reste modifiable
  directement dans SharePoint.
- **Gravité** : bloquant pour ouvrir le module aux encodeurs et aux lecteurs (l'annonce) ; pas bloquant pour publier une version que seul
  l'arbitre utilise.
- **Recommandation.** Anand crée le groupe d'administrateurs et le droit « Ajouter et lire » sur le journal avant toute annonce. D'ici
  là, sans code : « Modifiable » à Non sur les lignes de seuils de « MIHA - Paramètres » ; `Scr_ProjParam` les montre alors en « règle
  fixe », sans bouton (`t20.py`, l. 288 à 293). C'est réversible, et Anand garde l'accès par SharePoint. A : le texte de D4.

**D11 — Lenteurs : jamais mesurées dans l'appli publiée, et c'est le premier critère de la direction (TOP R9 : « plus de 5 s », il ne
l'ouvre plus)**
- **Constat.** Dans l'aperçu de Studio : 20 à 60 s après Enregistrer ou Relire, et 9 min pour analyser la File au collage. B calcule
  maintenant la File une fois (`FilCharger`) ; A dit ne rien calculer de plus à l'arrivée.
- **Gravité** : bloquant pour l'annonce si c'est confirmé ; à mesurer, pas à supposer.
- **Recommandation (arbitre).** Juste après la publication, mesurer trois fois chacun et noter dans `JOURNAL.md` : du clic sur Projets
  dans le rail aux premiers chiffres ; « Relire » ; l'arrivée sur la File, sur le Planning, et sur le Pilotage depuis les Paramètres.
  Si le collage d'un écran échoue ou fige (leçon 8), ne rien publier à moitié : la version enregistrée de 03 h 18 reste la référence.

**D12 — « Points après enregistrement » : un type non vérifié sur le seul chemin d'écriture**
- **Constat.** A passe à `ProjSignaux` le résultat d'un `Patch` sur une ligne de `colProj`, et note « à vérifier dans Studio ».
- **Gravité** : bloquant si Studio refuse la formule (`Scr_ProjMaj` serait en erreur pour tous les encodeurs).
- **Recommandation (A).** Préparer le repli dès maintenant : si la formule est en erreur au collage, retirer « points d'attention après
  enregistrement » et garder le constat d'écart, qui ne dépend pas de ce type.

## 6. Adoption par les encodeurs

**D13 — Un contrôle budgétaire reporté dans MIHA laisse le projet « Aucun suivi » (EXP 11)**
- **Constat.** MIHA n'écrit pas « Suivi budgétaire au » (question 1 à Anand). Les compteurs « n/119 suivis » et l'onglet « Aucun suivi » ne
  bougeront donc jamais avec le travail fait dans MIHA : l'écran contredit l'encodeur.
- **Gravité** : gênant ; c'est la première raison de revenir au classeur. **Recommandation (Anand, puis A)** : trancher la question 1 avant
  d'ouvrir aux encodeurs. Si c'est oui, A écrit ces deux colonnes pour la seule nature « Contrôle budgétaire » (date et nom du fichier, déjà
  saisis).

**D14 — « Déposer un justificatif » a le poids de « Mettre à jour », pour un dépôt qui n'existe pas (ASM R9)** (confort, A, texte seul) :
écrire « Déposer un justificatif · bientôt », comme l'export.

**D15 — Reprise de 70 projets (EXP 10)** (gênant) : la recherche supprime le parcours de liste, mais il reste environ 40 s par
enregistrement (aperçu Studio) et aucune saisie en série. Si la mesure de D11 confirme plus de quelques secondes, la saisie en série
passe en tête du lot suivant, avant les Locaux et « ce qui a bougé ».

## 7. Publier ce matin, ou attendre

| Ce matin, si les essais et verif_studio sont OK et D9 est fait | Peut attendre (lot suivant, ou décision d'Anand) |
|---|---|
| Recherche des projets (A et B), avec l'onglet de D5 | Gestionnaire « Projet Par », « Mes projets » (D3) |
| Fin avant le début refusée et comptée au point C ; texte de D7 | Comptes A à D des bassins et des panneaux (D2) |
| « À corriger » / « À compléter », Tab, centimes | Derniers changements (TOP R11, MAN R5) |
| Onglet actif lisible, groupe fantôme retiré, bandeau à 8 cases | Export, impression (TOP R10, ASM R2) |
| File calculée une fois, onglets A à D | Exécution en tête des listes (question 3 à Anand) |
| Sous-titre qui suit la portée ; phase et dates ensemble | Saisie en série (D15), « Poser les dates » |
| Textes de D1, D4, D6 et D14 (aucun contrôle ajouté) | Seuil de baisse réglable (nouvelle ligne de Paramètres) |

Annonce aux encodeurs et aux lecteurs : seulement après D10 (droits) et D11 (mesures), avec une réponse à D13.

## 8. Les 5 points à traiter en premier

1. **D9** (arbitre) : essais d'écriture sur TEST, puis TEST et ses lignes 3 à 6 à la corbeille, puis relecture qui retrouve C01.
2. **D10** (Anand, arbitre) : « Modifiable » à Non sur les seuils en attendant le groupe ; aucune annonce avant les droits.
3. **D12** (A) : repli prêt pour « points après enregistrement ».
4. **D7** et **D5** (B, A) : fin avant début écrite en toutes lettres ; recherche ouverte sur « Dates et suivi ».
5. **D1** et **D4** (A) : « sur 57 des 119 projets · 62 sans budget » ; seuil « par défaut » ou « modifié le … ».
