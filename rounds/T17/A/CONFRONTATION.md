# T17, table A, tour 2 : confrontation avec B (consultation, direction) et C (intégration, faisabilité)

Lu : `B/PROPOSITION.md`, `C/PROPOSITION.md` ; PNG regardés : `B/atlas_sombre.png`, `B/gantt_sombre.png`, `B/export_panneau_pret.png`, `C/garde_6_noeuds.png`, `C/maquette_atlas_sombre.png`. Données nouvelles recoupées avec `data/suivi_au.json` et `data/dates_projets.json`. Mes maquettes ne sont pas modifiées.

## Un fait nouveau qui sert les trois tables
En croisant `suivi_au.json` avec `projets_actifs.json` :
- les **49 projets sans `SuiviBudgetAu`** sont tous parmi les 51 qui n'ont **aucun montant**. À l'inverse, seuls 2 projets suivis n'ont aucun montant : 000110 et 000251. Les « sans suivi » ne sont donc pas des projets en retard de mise à jour : ce sont des projets **absents du fichier de contrôle**. Pour l'encodeur, ce n'est pas la même action (chercher la ligne dans le fichier, ou acter qu'il n'y en a pas) ;
- les **37 projets datés ont tous un suivi au 07 ou 08/12/2026**. Hypothèse à confirmer par Anand : Début et Fin viennent du même fichier de contrôle que les montants. Si c'est le cas, ils s'encodent dans le même geste (voir §4).

## 1. Points d'accord (A, B, C)
- **Périmètre « en cours »** : 119 projets, nature Projet. Les lignes « Sous-total site » et « Total bassin » ne sont jamais additionnées.
- **Chargement** : une seule lecture des 276 lignes, sous la limite de 500 (B [P11], C [P9]), puis tout se calcule en local.
- **Couverture** : une somme ne s'affiche jamais sans son « n / N renseignés ». Un vide n'est pas 0, et 0 est une valeur : il y a 13 projets avec Facturé à 0, et 000209 a un budget à 0. Le texte des vides est « non renseigné ».
- **Taux d'engagement** : 57,5 % sur 41 projets, budget > 0 (les trois tables arrivent au même chiffre).
- **Carte** : on garde le système GPT (communes, bulles, clic = filtre, second clic = retrait), avec **une bulle par hôpital**. KEN et CON sont séparés à Mons, LNI a sa bulle à Nimy, HEL est hors carte mais compté. En Power Apps, une galerie de boutons transparents est posée sur les bulles.
- **Journal** : **une ligne par champ changé**, motif obligatoire, fichier, date du fichier, date de l'événement, `Donnée fictive = Non` (A [P1-c], B [P9], C [P11]). Ordre d'écriture : projet d'abord, journal ensuite, avec une collection d'attente et un bouton « Réessayer » (A et C, à l'identique). Les lignes fictives sont exclues des calculs (B R5).
- **Rail** : Projets prend l'ordre 6, juste sous Environnement (A, B, C).
- **Fiche projet** : frise du journal sur le modèle de Scr_Historique (A, B, C).

## 2. Désaccords à trancher, et ma recommandation

### 2.1 Icône Projets : grue (A, C) ou plan plié à fanion (B)
**Recommandation : la grue, avec le tracé de C**, à reprendre tel quel :
- trait : `M7 20.5V3.5M3.5 6.5h17M7 3.5 3.5 6.5M7 3.5l9.5 3M4 20.5h6M17 6.5v4` ;
- détail chaud : `M15.5 10.5h3v3h-3z`.

Pourquoi :
1. **Le plan plié se confond avec ce qui existe déjà.** Le plan est déjà le signe de Locaux (un plan coté). L'épingle de `ICO.sites` dit déjà « lieu ». Une carte pliée dirait « atlas », c'est-à-dire un écran du module, pas le module lui-même. Or pour le suivi budgétaire et pour la Haute direction, ce module parle de travaux, pas de géographie.
2. **La grue se lit à 22 px dans le rail** (vu sur `C/garde_6_noeuds.png` et dans mes trois maquettes). Aucune autre icône de MIHA n'a cette forme en potence.
3. **Entre les deux grues, je prends celle de C.** Elle garde la marge de 3,5 des emblèmes, ses haubans s'arrêtent avant le bout de la flèche, son poids est mesuré (286 o) et elle est déjà rendue sur la garde. La mienne (`M8 21V4…`) touche y = 21 et x = 20 : elle est moins sûre dans le cercle de 34 px.

### 2.2 Orbite de la garde : −75/+75 par pas de 30 (A, B) ou −60/+60 par pas de 24 (C)
**Recommandation : −75° à +75° par pas de 30°**, et je reprends la coche orange de C comme séparateur entre Environnement et Projets.

Pourquoi :
1. **Les zones cliquables gardent leur taille.** Avec un pas de 30°, les nœuds voisins sont à 2 × 285 × sin 15° = 148 px les uns des autres, comme aujourd'hui. Les zones de 88 × 112 ne se touchent pas. Avec un pas de 24°, l'écart tombe à 118 px : C a dû ramener les boutons à 104 px de haut pour éviter un recouvrement de 3 px. On perd de la cible pour gagner une enveloppe.
2. **Le rythme reste celui de la garde actuelle** (30°), seule l'ouverture change.
3. **Le dégagement à 0° que C recherche existe aussi** avec −75/+75 : les nœuds sont à −15° et +15°, rien n'est sur l'axe.
4. **Aucun chevauchement en bas.** Le bas du libellé « Projets » est à y = 716 < 768. Le nœud est à x = 943, à droite de la zone de chargement et de signature (x < 660, d'après C).

Le risque est le nœud du haut (cercle à y = 74). Il est à vérifier au rendu, que je n'ai pas fait : c'est le seul point qui donnerait raison à C.

### 2.3 Calcul de l'écart : 13 projets dont 000209 (C, +6 294 718 €) ou 12 hors 000209 (B, +5 744 718 €)
**Recommandation : le chiffre consolidé est celui de B, +5 744 718 € sur 12 projets (budget > 0). 000209 est sorti du calcul et affiché à part comme « incohérence à vérifier ». Il reste aussi dans la file de travail de l'encodeur.**

Pourquoi :
1. **Ce n'est pas un écart.** Un budget de 0 € face à une estimation de 550 000 € signale, selon toute vraisemblance, un budget non encodé (question 2 de B). L'additionner gonfle l'écart du groupe de 9,6 % (550 000 / 5 744 718) et met en tête des « dépassements » un projet qui n'a peut-être aucun dépassement.
2. **C'est cohérent avec le taux.** Les trois tables excluent déjà le budget 0 du taux d'engagement. Garder 000209 dans l'écart, c'est appliquer deux règles différentes au même budget.
3. **Côté encodeur, 000209 est exactement un cas à traiter.** Je corrige donc mon onglet « Écarts 13 » en « Écarts 12 » plus un onglet ou une puce « À vérifier 2 » (000209 budget 0, 000249 facturé > engagé), comme la catégorie « Données incohérentes » de B.

La règle commune proposée : écart = Σ (estimation revue − budget) sur les projets où les deux sont renseignés **et** budget > 0, toujours affiché avec « sur n projets comparables ».

### 2.4 Encodage : panneau de la fiche (C) ou écran à part
**Recommandation : les deux, chacun pour son cas.**
- **Un projet : panneau de droite de 480 px** (C, et ma maquette 2). L'encodeur voit les valeurs actuelles et le journal pendant qu'il saisit, et il y a un écran de moins à coller. J'ajoute que **le même panneau s'ouvre depuis la file de travail**, sans passer par la fiche. C'est le cas courant : on enchaîne 10 projets du même fichier. Le fichier, l'onglet et la date du fichier restent remplis d'un projet à l'autre (une variable `gSource`), et seuls les montants et le motif se vident.
- **Un onglet entier du fichier (25 à 60 lignes) : écran à part** `Scr_ProjSerie` (ma maquette 3). Une grille ne tient pas dans 480 px. Le collage depuis Excel et le motif commun n'ont de sens qu'en série.
- C propose que le bouton « Mettre à jour » de l'atlas ouvre le registre préréglé sur « À compléter ». **Je suis d'accord** : ce registre préréglé est ma file de travail. Ce doit être un seul écran, `Scr_ProjRegistre`, dont les onglets de préréglage sont ceux de ma maquette 1.

## 3. Ce que je reprends des autres

**De C**
- La variable `gProj` séparée de `gNav` : la carte, le registre, le Gantt et l'export lisent le même filtre.
- Les **droits par `DataSourceInfo(…; EditPermission)`** : pour un compte en lecture seule, le bouton « Mettre à jour » est **absent**, pas grisé, et aucun `Patch` n'est atteignable. C'est indispensable à mon angle, et je ne l'avais pas.
- Les **valeurs du journal enregistrées sans format** (`135000`, point décimal ; « vide » pour un champ vide) : la tendance se recalcule sans analyser « 135 000 € ».
- Le `Patch` d'une **table** sur le journal, pour écrire toutes les lignes en un seul appel.
- La carte en deux couches : fond constant d'environ 26 Ko encodé une seule fois, couche vivante d'environ 4 Ko.
- La branche « Aller à » pour les numéros de projet et les N° FM.

**De B**
- Les règles R1 à R6, dont l'écart à budget > 0 et le seuil de risque « estimation > budget + 10 % » (à valider par Anand).
- Le texte « 0 modification réelle · 2 lignes fictives exclues ».
- Le cercle en pointillé « non renseigné » pour un hôpital sans montant.
- La palette Est / Ouest, validée en daltonisme (ΔE 10,6 / 15,0), plutôt que mon lavande non vérifié.
- Les règles du Gantt G1 à G5 et les états de l'export (en cours, prêt, erreur, historique).

**Ce que je retire de ma proposition**
- L'onglet « Suivi ancien · n.c. » devient **« Jamais suivi · 49 »** (calculable maintenant).
- Le seuil d'ancienneté se cale sur la périodicité du fichier de contrôle : C propose 45 jours, moi 30. Question à Anand : le fichier est-il mensuel, ou « TR 2026 3 » veut-il dire « trimestre 3 » ?

## 4. Ce que l'encodeur attend du Gantt et de l'export

### Gantt
- **Oui, Début et Fin s'encodent dans le panneau**, dans la section 2, sous la phase : deux sélecteurs de date, journalisés comme les montants (« Champ modifié = Début », valeurs ISO `2026-09-01`). Sans encodage, le Gantt reste à 37/119 : 82 projets n'ont pas de début, dont **22 en exécution**.
- **Trois préréglages de plus dans la file de travail**, tous calculables aujourd'hui :
  - « Sans dates · 82 » ;
  - « Début sans fin · 5 » : 000096, 000198, 000204, 000234, 000235 ;
  - « Fin dépassée · 3 » : 000103 (01/11/2026), 000210 (30/10/2026), 000231 (01/11/2026).
- **Une alerte dans le panneau, sans blocage**, quand la Fin est passée et que la phase n'est pas Clôturé : « Fin dépassée le 01/11/2026 : mettez la Fin à jour ou passez le projet en Clôturé. » C'est ma réponse à la question 6 de B : **ne pas rendre Début et Fin obligatoires** à partir de la phase Projet. Un champ obligatoire pousse l'encodeur à inventer une date, et le Gantt cesserait d'être honnête. Je préfère un rappel et le compteur « Sans dates ».
- **Pas de glisser-déposer des barres.** Power Apps ne le permet pas proprement, et toute date doit passer par un motif. Un clic sur une barre ouvre la fiche, ou directement le panneau pour un compte qui encode. Un clic sur la ligne « Dates non renseignées » ouvre le registre préréglé « Sans dates ».

### Export
- **Oui, un export de la file de travail, mais pas avec le classeur de la direction.** Il faut un second modèle, « Relevé à compléter » : une seule feuille aux colonnes du fichier de contrôle (n° projet, N° FM, site, bassin, intitulé, phase, les 4 montants actuels et Début/Fin, puis les mêmes colonnes « nouveau » vides), plus la feuille Paramètres. La portée est l'onglet de file affiché (par exemple « Budget à encoder · 62 » filtré sur CHW).
- **L'aller-retour sans flux d'import** : on exporte le relevé, on le remplit dans Excel (ou un collègue le remplit), puis on copie les colonnes et on les colle dans la saisie en série (ma maquette 3, bouton « Coller les colonnes depuis Excel »). L'ordre des colonnes du relevé est **celui qu'attend le collage**. C'est un seul flux Power Automate, celui de C, avec un paramètre `modele` en plus.
- **Une portée « un fichier de contrôle »** pour la feuille Journal : toutes les lignes écrites avec, par exemple, `CB_P1 7 sites_TR 2026 3.xlsx`. C'est la preuve de la séance d'encodage, à joindre au contrôle budgétaire.
- **Garde-fou** : si `colJournalAttente` n'est pas vide (un journal non écrit), l'export direction affiche « Journal incomplet : n lignes en attente » sur la feuille Paramètres. Il n'est pas bloqué.
- **Durée** : « Ajouter une ligne dans un tableau » fait un appel par ligne, soit 119 à 276 appels. L'action « Exécuter un script » d'Excel Online (Business), avec un script Office qui reçoit tout le JSON, écrit tout en un appel. Il faut que les scripts Office soient autorisés sur le tenant : à vérifier par Anand ou l'IT.

## Résumé (8 lignes)
1. **Fait nouveau** : les 49 projets sans suivi sont tous sans montant (ils sont absents du fichier de contrôle), et les 37 projets datés ont tous un suivi. Début et Fin semblent venir du même fichier.
2. **Icône** : la grue, avec le tracé de C (marge 3,5, déjà rendu) ; le plan plié de B se confond avec Locaux et ne dit pas « travaux ».
3. **Garde** : −75/+75 par pas de 30, pour garder des zones cliquables de 88 × 112 sans recouvrement ; la coche orange de C sert de séparateur.
4. **Écart** : +5 744 718 € sur 12 projets (règle de B, budget > 0) ; 000209 va dans « À vérifier », comme pour le taux.
5. **Encodage** : panneau de 480 px ouvert depuis la fiche **et** depuis la file de travail, avec la source gardée d'un projet à l'autre ; écran à part pour la saisie en série.
6. **Repris** : droits `DataSourceInfo`, journal sans format, `Patch` de table et `gProj` (de C) ; règles R1 à R6, palette et Gantt G1 à G5 (de B).
7. **Gantt** : Début et Fin encodables et journalisés, non obligatoires ; préréglages Sans dates 82, Début sans fin 5, Fin dépassée 3.
8. **Export** : un modèle « Relevé à compléter » dont les colonnes suivent l'ordre du collage de la saisie en série ; une portée « un fichier de contrôle » pour le journal ; écriture en un seul appel par l'action « Exécuter un script ».
