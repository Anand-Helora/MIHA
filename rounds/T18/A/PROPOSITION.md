# T18 — Équipe A « Pilotage et projet » — proposition (tour 1)

> **Version 2 (tour 2)** : voir `CONFRONTATION.md`. Elle a été faite après les réponses d'Anand de 20 h 03, 20 h 08 et 20 h 09 et après lecture des équipes B et C. Les changements :
> - crans de phase de B ;
> - points d'attention A à D de C ;
> - tableau à 4 colonnes ;
> - export unique avec ses états (classeur et PDF) ;
> - vue projet ouverte depuis le planning ;
> - « Mise à jour du … » au lieu de « Lot » ;
> - justificatif déposable par tous et jamais bloquant ;
> - administrateurs désignés.
>
> Les PNG `v2_*` et `maquette_A.html` sont la v2. Les PNG `A1…A9` et `maquette_A_v1.html` sont la v1 décrite ci-dessous.

9 décembre 2026. Module Projets de MIHA, maquette seulement. Données réelles : `rounds/T17/data/` (119 projets en cours,
70 dates de suivi, 37 projets datés). Chaque chiffre affiché est calculé dans la page à partir de ces fichiers ; aucun
montant n'est saisi à la main, aucune valeur « exemple » n'apparaît dans une case de montant.

## Livrables (dans `rounds/T18/A/`)

| Fichier | Contenu |
|---|---|
| `gen_a.py` | Générateur : lit le JSON, écrit `maquette_A.html` (une page interactive, tous les états). |
| `maquette_A.html` | Maquette 1366 × 768 cliquable. États par l'URL : `?site=CHJ`, `?bassin=Ouest`, `?regle=est`, `?projet=000021`, `&maj`, `&fictif`, `&onglet=justif`, `?ecran=parametres&groupe=journal&role=admin`, `?phase=Exécution`, `?mesure=invoiced`, `?role=direction`, `?etat=chargement`, `&etat=erreur`, `?clair`. |
| `rendu_a.py` | Rendu Playwright des 15 états en PNG, plus un test de clic et un test clavier. |
| `A1_pilotage_sombre.png` | Pilotage sans sélection (portée Groupe HELORA). |
| `A2_pilotage_jolimont_sombre.png`, `A2b_…_clair.png` | Clic sur Jolimont : ses 25 projets groupés par phase. Thème clair. |
| `A2c_pilotage_bassin_ouest_execution_facture.png` | Clic sur un bassin, phase Exécution, colonne comparée « Facturé / budget ». |
| `A2d_pilotage_regle_estimation.png` | Clic sur une règle « À surveiller » : les 10 projets concernés. |
| `A3_vue_projet_000021_sombre.png` | Vue projet (remplace la fiche), journal vide, ligne fictive masquée. |
| `A3b_vue_projet_000021_fictif_affiche.png` | Même vue, ligne fictive affichée : colonnes Nature et Justificatif du journal. |
| `A3c_vue_projet_000033_justificatifs_clair.png` | Onglet Justificatifs (vide), signal « estimation au-delà du budget », thème clair. |
| `A4_mise_a_jour_000021_sombre.png` | Mise à jour (encodeur) : nature, motif, justificatif. |
| `A5_parametres_signaux_sombre.png`, `A5b_parametres_journal_clair.png` | Paramètres du module, vue administrateur. |
| `A5c_parametres_suivi_lecture_seule.png` | Paramètres en lecture seule (non-administrateur). |
| `A6_etat_chargement.png`, `A7_etat_erreur_justificatifs.png` | États chargement et erreur. |
| `A8_direction_lecture_seule_000208.png` | Rôle direction : pas de mise à jour, pas de File de travail. |
| `A9_clavier_kennedy_focus.png` | Test clavier : focus visible sur la ligne activée. |
| `preuves_rendu.json` | Registre de preuves du skill frontend-design-direction. |

Tous les PNG ont été regardés. Le rendu utilise Inter à la place de Segoe UI, absente du conteneur : les largeurs de
texte seront un peu plus étroites sous Windows.

---

## 1. Profils ECC appliqués

### 1.1 Skill `frontend-design-direction` : le contrat de conception

| Question du skill | Réponse pour cet écran |
|---|---|
| Rôle de l'interface | Comparer les hôpitaux et descendre jusqu'au projet sans changer d'écran. |
| Public, ce qu'il lit d'abord | Haute direction : le panneau Groupe HELORA. Direction de Département : sa ligne d'hôpital, puis ses projets. Encodeur : le projet et le bouton « Mettre à jour ». |
| Ton | Outil de bureau d'études : calme, technique, une idée par zone. C'est la direction « dense mais lisible » que le skill recommande pour un outil d'usage répété, avec un tiers d'éléments en moins qu'en T17. |
| Le détail qui fait la signature | La **jauge de phase** : 4 cases, allumées jusqu'à la phase du projet (Faisabilité 1 case, Exécution 4). Elle est la même dans les onglets de phase, sur chaque ligne de projet, dans les en-têtes de groupe et dans la vue projet. La position porte l'information, la couleur la confirme. |
| Contraintes | Power Apps canevas, 1366 × 768, Segoe UI, palette `tools/design.py` (sombre et clair), icônes trait 1,5, en-tête « +\| MIHA », fil d'Ariane à cotes orange, rail 56 px, icône grue. |
| Action principale | Clic sur une ligne d'hôpital (ou de bassin). |

**Rendered finish gate.** 15 états rendus et regardés. Test de clic : Jolimont affiche 25 projets, 000021 ouvre « URGENCES
Rénovation », Échap revient aux 25 projets. Test clavier : 29 tabulations jusqu'à Kennedy, Entrée affiche 25 projets et le
focus reste sur la ligne (A9). Le vérificateur du skill (`node scripts/check-evidence.js preuves_rendu.json`) **échoue sur un
seul point**, l'état « succès ». Il est décrit (§5.4) mais pas rendu : le montrer obligerait à taper un montant fictif dans
une case, ce que la règle « rien d'inventé en financier » interdit. Ce point est laissé ouvert, sans fausse preuve.

| État | Déclencheur | Ce qui s'affiche | Rendu |
|---|---|---|---|
| Chargement | entrée dans le module, lecture des lignes « Projet » | structure fixe, noms d'hôpitaux, « … » à la place des chiffres, barre de lecture ; aucun total partiel | A6 |
| Vide | journal sans ligne réelle, pas de justificatif, portée sans projet | ce qui manque et ce qui s'écrira ici | A3, A3c |
| Erreur | bibliothèque Exports MIHA injoignable | message précis, ce qui reste à jour, « Réessayer » | A7 |
| Partiel | montants manquants | « non renseigné », « vide », n/N, « non calculable · 0 comparable » | A1, A2 |
| Succès | enregistrement d'une mise à jour | spécifié (§5.4), non rendu | — |
| Droits | compte sans droit d'écriture | boutons absents, mention « Lecture seule » | A8, A5c |

### 1.2 Skill `product-lens` : diagnostic des trois publics

| Question | Réponse |
|---|---|
| Pour qui | (1) l'encodeur du suivi budgétaire, qui reporte le fichier de contrôle ; (2) la direction de Département, qui suit un bassin ou un hôpital ; (3) la Haute direction, qui veut le groupe en dix secondes. |
| La douleur, mesurée sur T17 | 11 colonnes sur l'écran Pilotage (`ref/07_direction.png`) ; aucun moyen de voir la liste des projets d'un hôpital sans changer d'écran ; avec « Toutes », la phase d'un projet ne se lit nulle part dans le pilotage ; une fiche projet sur un écran entier, avec un panneau de 480 px par-dessus. |
| Pourquoi maintenant | Le module va être construit, et les données sont très incomplètes : budget renseigné pour 57 projets sur 119, estimation revue pour 24. L'écran doit le dire partout, sans combler les trous. |
| La version idéale | Lien direct avec le fichier de contrôle, journal réel alimenté, évolution dans le temps calculée depuis le journal, hors corrections d'encodage. |
| Le minimum utile | Pilotage à gauche, projets de la portée à droite, regroupés par phase ; vue projet au même endroit ; mise à jour avec Nature ; paramètres du seuil. |
| Ce qu'on ne fait pas | Aucune prévision, aucune tendance, aucun « message clé », aucune note de santé de projet. Pas de carte sur cet écran : l'Atlas existe. Pas de second export. |
| Comment savoir que ça marche | Question type : « quels projets de Jolimont sont en exécution, et combien est engagé ? ». Avec la maquette : **un clic** (Jolimont), puis lecture du groupe Exécution (11 projets) et de « Engagé 2,81 M€ 11/25 ». En T17, il fallait filtrer l'atlas puis ouvrir le registre. |

**Priorités (ICE : impact × confiance ÷ effort, de 1 à 5)**

| Fonction | I | C | E | ICE |
|---|---|---|---|---|
| Colonne Nature au journal | 4 | 5 | 1 | 20,0 |
| Jauge de phase partout | 4 | 4 | 1 | 16,0 |
| Clic hôpital → projets groupés par phase | 5 | 5 | 2 | 12,5 |
| Bassin et règles « À surveiller » cliquables | 3 | 4 | 1 | 12,0 |
| Précédent / suivant dans la vue projet | 3 | 4 | 1 | 12,0 |
| Colonne comparée au choix (engagé, facturé, écart) | 3 | 3 | 1 | 9,0 |
| Vue projet dans le panneau (remplace la fiche) | 5 | 4 | 3 | 6,7 |
| Justificatifs (flux de téléversement, lot) | 4 | 3 | 3 | 4,0 |
| Paramètres du module (liste et écran) | 3 | 4 | 3 | 4,0 |

### 1.3 Agent `a11y-architect` : WCAG 2.2 AA

- **Ordre du focus** : Thème → rail → vues du module → Exporter → Paramètres → onglets de phase → sélecteur de la colonne
  comparée → lignes d'hôpitaux (du Bassin Est au Total) → panneau de droite (fermer, puis zones ou liste) → pied (Mettre à jour).
  Après un clic ou une touche Entrée, le focus reste sur la ligne activée (2.4.3, testé, A9). L'ouverture d'un projet place
  le focus sur le lien de retour. Échap remonte d'un niveau.
- **Arbre d'accessibilité** : ligne d'hôpital = bouton, « Jolimont, 25 projets », état pressé ; jauge = image, « Phase
  Exécution, 4 sur 4 » ; barre de phases = image, « Faisabilité 2, Programmation 6, Projet 6, Exécution 11 » ; panneau de
  droite = région `aria-live` polie, qui annonce la portée choisie ; onglets de phase = `tablist` ; Nature = `radiogroup`.
- **Couleur jamais seule** (1.4.1) : la phase se lit par la position des cases et par le libellé du groupe ; un signal = une
  icône, un nombre et une phrase ; « vide » est un mot.
- **Contrastes mesurés** (1.4.3, 1.4.11) : texte secondaire 7,47:1 (sombre) et 6,58:1 (clair) ; « vide » au moins 4,85:1 ;
  accent 8,38:1 et 5,2:1. Gris « vide » : sombre `#8FA4A7`, de 4,8:1 (sur la ligne choisie) à 5,93:1 ; clair `#56696D`, de
  5,11:1 à 5,77:1 (celui de T17, `#6B7F83`, faisait 4,21:1 sur blanc). Les nombres de la barre haute des phases sont écrits
  sous la barre et non dessus : en blanc sur le 2e ton, ils tombaient à 2,49:1. Exception assumée : la case Faisabilité de la
  rampe claire est à 2,84:1 sur blanc (3,14:1 en sombre), information doublée par le texte.
- **Cibles** (2.5.8) : lignes de 31 à 48 px, boutons de 32 à 36 px, interrupteur avec son libellé cliquable.
- **Power Apps** : `AccessibleLabel` sur chaque image de jauge et chaque bouton icône (Paramètres, Fermer, Précédent,
  Suivant) ; `Live = Polite` sur l'étiquette de titre du panneau de droite ; `TabIndex = 0` sur les galeries ;
  `FocusedBorderThickness = 2`, couleur `Focus` de la palette.

### 1.4 Références dataviz : `choosing-a-form.md` et `anti-patterns.md`

| Donnée | Forme retenue | Pourquoi (référence) |
|---|---|---|
| Répartition par phase d'un hôpital, en ligne de tableau | barre segmentée fine, sans texte, une légende sous le tableau | « Read the split beside its figures… down the rows of a table → thin segmented bar » |
| Répartition des 119 projets dans le panneau Groupe | barre segmentée haute, nombre et nom sous chaque segment | « One whole split into ≤ 6 parts, read at a glance » ; pas de donut ; nombres sous la barre pour le contraste |
| Couverture n/N d'un montant | jauge (une piste, un remplissage) | « A single ratio against a limit → meter » |
| Taux engagé / budget par hôpital | jauge de 36 px et pourcentage, rouge au-delà de 100 % | liste de jauges alignées |
| Phase filtrée | les autres segments passent à 28 % d'opacité | emphase : on garde le contexte, une seule série en avant |

Anti-motifs évités : couleur de phase attachée à la phase et non au rang (aucun recoloriage au filtrage) ; rampe ordinale à
un seul ton pour des catégories ordonnées ; aucun nombre sur chaque point ; un seul rang de filtres (les onglets de phase)
au-dessus de tout ce qu'il filtre ; chaque valeur a son équivalent texte (aria-label, title, liste) ; au rechargement, on ne
fait pas clignoter un squelette : la structure reste en place.

---

## 2. Ce que dit Anand, ce que nous changeons

| Retour d'Anand | Réponse de A |
|---|---|
| « un peu dense » | Tableau passé de 11 à 6 colonnes ; graphique des écarts et panneau de couverture retirés (la couverture est dans chaque cellule, n/N) ; une idée par zone dans le panneau de droite ; plus de « Synthèse A4 » à côté de l'export. |
| « Pilotage par hôpital j'aime vraiment bien » | Il devient l'écran central du module (vue « Pilotage », premier onglet). |
| « si je clique sur un site, les projets de ce site s'affichent » | Clic sur un hôpital ou un bassin : le panneau de droite liste ses projets. Second clic ou croix : retour au groupe. |
| « si Toutes est sélectionné, comment savoir quel projet est en faisabilité ou exécution ? » | Projets **groupés par phase** (Faisabilité → Exécution), en-tête de groupe avec le nombre, et la jauge de phase **sur chaque ligne** : elle reste lisible même quand l'en-tête de groupe a défilé (une galerie Power Apps n'a pas d'en-tête collant). |
| « pas fan de la fiche projets » | Plus d'écran fiche. La **vue projet** s'ouvre dans le panneau de droite, le tableau des hôpitaux reste visible, précédent / suivant dans la liste. |
| « Ne rien inventer en terme de financier » | Tout chiffre est un calcul sur les données ; les règles affichent leur seuil ; le formulaire de mise à jour ne contient aucune valeur tapée ; la ligne fictive du journal est masquée par défaut. |
| Seuil +10 % « réglable dans un paramétrage » | Écran Paramètres du module (§6), seuil 10 % par défaut, effet du jour calculé. |
| Périodicité du fichier inconnue | « Suivi ancien » existe dans les paramètres mais il est **désactivé**, sans délai par défaut. |
| Bibliothèque Exports MIHA avec justificatifs | Onglet Justificatifs de la vue projet, dépôt dans le formulaire de mise à jour, lien par numéro de lot (§7). |
| Colonne Nature au journal | 6 valeurs proposées (§7), obligatoire à chaque mise à jour. |
| Budget 0 € de 000209 : « je ne sais pas » | Reste « Données à vérifier », règle fixe, sans interprétation (A9 : 000209 affiche « 0 € » et l'icône de vérification). |

---

## 3. Écran central : Pilotage par hôpital

### 3.1 Zones (x, y, l, h sur 1366 × 768)

| Zone | Position | Contenu |
|---|---|---|
| En-tête | 0, 0, 1366, 56 | « +\| MIHA », grue, fil « Projets ⊢⊣ Pilotage par hôpital » ; avec une portée : « Projets ⊢⊣ Pilotage ⊢⊣ Jolimont » ; avec un projet : « … ⊢⊣ 000021 ». Aller à, Thème. |
| Rail | 0, 56, 56, 712 | inchangé, Projets actif. |
| Titre | 72, 62 | « Pilotage par hôpital » (24 px) ; « 119 projets en cours · suivi budgétaire au 08/12/2026 · montants TVAC ». |
| Vues du module | 732, 68, ≈ 330, 36 | Pilotage · Atlas · Planning · File de travail (encodeurs seulement). Remplace les boutons « Atlas » et « Synthèse A4 » de T17. |
| Exporter | 1132, 68, 174, 36 | « Exporter le classeur » : l'export unique de l'équipe C, sans choix de portée. |
| Paramètres | 1314, 68, 36, 36 | icône réglages, libellé accessible « Paramètres du module ». |
| Onglets de phase | 72, 116, h 32 | Phase : Toutes 119 · Faisabilité 26 · Programmation 18 · Projet 26 · Exécution 49, chacun précédé de sa jauge. |
| Hôpitaux | 72, 156, 588, 596 | tableau, §3.2. |
| Portée | 676, 156, 674, 596 | panneau de droite, §3.3 et §4. |

### 3.2 Le tableau des hôpitaux

Colonnes (156 / 50 / 100 / 104 / 122 / 54 px) : **Hôpital** (nom, puis « code · ville ») ; **Projets** ; **Phases** (barre
segmentée fine) ; **Budget TVAC** (somme, puis n/N) ; **colonne comparée**, au choix dans son en-tête : « Engagé / budget »
(par défaut), « Facturé / budget » ou « Écart estimation » (valeur, puis « sur n ») ; **À surveiller** (nombre de projets
« engagé au-delà du budget » ou « estimation au-delà du budget + seuil »).

Lignes dans l'ordre fixe de T17 (Bassin Est, CHJ, CHL, CHN, CHT, Bassin Ouest, KEN, CON, CHW, LNI, HEL, Total HELORA).
L'ordre ne change pas avec le filtre de phase : une ligne ne saute pas sous le doigt. Un hôpital à 0 projet pour la phase
choisie reste en gris (A2c : Labo de Nimy en Exécution). Ligne choisie : fond `Selection` et barre gauche de 3 px.
Sans sélection, c'est le Total HELORA qui est marqué : le panneau de droite montre toujours la portée de la ligne marquée.

Valeurs relues dans A1 (identiques à ARBITRAGE T17 §4) : Total 38,48 M€ 57/119, engagé / budget 57,5 % sur 41,
13 à surveiller ; Jolimont 7,79 M€ 13/25, 39,3 % sur 11, 5 ; Tubize 135,2 % sur 1 (jauge rouge) ; Lobbes « non calculable,
0 comparable ».

### 3.3 Panneau de droite sans sélection : Groupe HELORA (A1)

Trois zones, une idée chacune, pour la Haute direction :
1. **Où en sont les projets** : barre haute, sous chaque segment son nombre et son nom (26 Faisabilité, 18 Programmation,
   26 Projet, 49 Exécution). Clic sur un segment = filtre de phase ; les autres segments s'estompent.
2. **Montants TVAC** : 4 lignes « montant · somme · renseignés n/119 · rapport au budget ». Budget 38,48 M€ 57/119 (montant de
   référence) ; Estimation revue 19,56 M€ 24/119, écart +5,74 M€ sur 12 projets ; Engagé 18,16 M€ 41/119, 57,5 % du budget sur
   41 projets ; Facturé 5,12 M€ 45/119, 15,5 % sur 45 projets.
3. **À surveiller** : trois règles cliquables, chacune avec sa formule et son seuil : Engagé supérieur au budget (engagé >
   budget + 0 %) **3** ; Estimation revue au-delà du budget (> budget + 10 %) **10** ; Données à vérifier (budget 0 € avec une
   estimation ; facturé > engagé) **2**. Un clic liste les projets (A2d).

Pied : « Journal des modifications : 0 ligne réelle, 2 lignes fictives exclues des calculs. »

### 3.4 Panneau de droite avec une portée : projets (A2, A2b, A2c, A2d)

- En-tête (62 px) : nom de la portée (Jolimont, Bassin Ouest, ou le nom de la règle), « CHJ · La Louvière · Bassin Est ·
  25 projets », croix « Revenir au groupe ».
- Bandeau de 4 chiffres (58 px) : Budget TVAC 7,79 M€ 13/25 · Estimation revue 6,41 M€ 10/25 · Engagé 2,81 M€ 11/25 ·
  Facturé 642 k€ 11/25.
- Liste (lignes de 31 px) : jauge · N° · (site, si la portée couvre plusieurs hôpitaux) · intitulé · Budget TVAC · montant de
  la colonne comparée · signal. **Groupée par phase dans l'ordre du cycle** (Faisabilité, Programmation, Projet, Exécution),
  qui est aussi l'ordre des onglets et de la jauge. **Dans un groupe : budget décroissant, puis les budgets vides par numéro.**
  L'en-tête de colonne le dit : « Intitulé · groupés par phase, budget décroissant ».
- Signal en fin de ligne : triangle (engagé ou estimation au-delà du seuil), rond « ? » (à vérifier). Le libellé de la règle est
  dans l'info-bulle et dans la vue projet.
- Jolimont (A2) : Faisabilité 2, Programmation 6, Projet 6, Exécution 11. 000138 et 000146 portent le triangle.

---

## 4. Vue projet (remplace la fiche) — A3, A3b, A3c, A8

Elle s'ouvre **dans le panneau de droite** (676, 156, 674, 596), au clic sur une ligne de projet, depuis le planning de
l'équipe B, depuis un lien du classeur de l'équipe C ou depuis « Aller à ». Le tableau des hôpitaux reste visible à gauche, avec
l'hôpital du projet marqué.

| Zone (y relatif au panneau) | Contenu |
|---|---|
| Barre 0–44 | « ‹ Jolimont · 25 projets » (retour à la liste) ; « 16 / 25 » avec précédent et suivant dans l'ordre de la liste. |
| Identité 54–130 | « Projet 000021 » ; intitulé (20 px) ; jauge et phase « Exécution » ; « N° FM 24/3001202 » (badge « provisoire » si XX/…) ; « Jolimont · La Louvière · Bassin Est ». |
| Montants 148–226 | 4 cases : Budget TVAC **1 167 650 €** renseigné ; Estimation revue TVAC **vide**, non renseigné ; Engagé TVAC **595 226 €** ; Facturé TVAC **361 199 €**. Point plein = renseigné, cercle vide = non renseigné. |
| Rapports 236 | Engagé / budget **51,0 %** · Facturé / budget **30,9 %** · Écart estimation − budget « non calculable ». Un rapport n'est calculé que si ses deux montants existent et que le budget est supérieur à 0 €. |
| Onglets 270–304 | Journal (nombre de lignes réelles) · Justificatifs (nombre) · Dates et suivi. À droite, interrupteur « Lignes fictives (1) », éteint par défaut. |
| Contenu 312–536 | Journal : colonnes Date du fichier · Nature · Changement et motif · Justificatif et auteur. Vide : « Aucune modification réelle enregistrée pour ce projet », avec ce qui s'écrira. Ligne fictive (A3b) : badge FICTIF, Nature « vide, colonne à créer », Justificatif « aucun », et la remarque de T17 : son « avant » (120 000 €) ne correspond pas à la liste, où l'estimation revue de 000021 est vide. |
| Pied 536–596 | Encodeurs : « Mettre à jour » (principal), « Joindre un justificatif ». Lecture seule (A8) : cadenas et « la mise à jour est réservée aux encodeurs du suivi budgétaire ». À droite : « Suivi budgétaire au 08/12/2026 » et, s'il y a lieu, les signaux en couleur Alerte (A3c : « Estimation revue au-delà du budget + 10 % »). |

Retirés par rapport à T17 : la barre de consommation, la frise Idée → Clôturé (les 119 projets sont tous dans les 4 phases
de la jauge), le panneau d'encodage de 480 px posé par-dessus.

---

## 5. Mise à jour (encodeur) — A4

### 5.1 Disposition
Même panneau, la vue projet est remplacée par le formulaire. Barre « ‹ Projet 000021 · Mettre à jour · intitulé ».
- Ligne 1 : Fichier de contrôle budgétaire (liste, dernier utilisé : « CB_P1 7 sites_TR 2026 3.xlsx ») · Date du fichier ·
  Date de l'événement (requise).
- Ligne 2 : **Nature du changement** (requise), 6 boutons radio sur 3 colonnes. Une seule nature par mise à jour, reportée sur
  chaque ligne de journal écrite.
- Colonne gauche : Champ · Valeur actuelle (relue) · Nouvelle valeur (« inchangé » par défaut) pour Budget, Estimation revue,
  Engagé, Facturé, Phase, Début, Fin.
- Colonne droite : Motif (requis), Justificatif (zone de dépôt, « demandé si un montant monte ou baisse (paramètre) », rangé
  dans Exports MIHA › Justificatifs › n° du projet), rappel « L'avant est relu dans la liste au moment d'enregistrer. Un vide
  reste vide : il n'est jamais écrit 0 €. »
- Pied : « 0 champ changé · 0 ligne de journal », ce qui manque en rouge, Annuler, Enregistrer (inactif tant qu'il manque
  quelque chose).

### 5.2 Règles d'écriture (reprises de T17, plus Nature et Lot)
Un champ changé = une ligne de journal (Projet, Site, Champ modifié, Ancienne valeur relue, Nouvelle valeur, Motif, Fichier,
Date du fichier, Date de l'événement, Donnée fictive = non), plus **Nature** et **Lot**. Le Lot est un identifiant de
l'enregistrement (`aaaammjj-hhmmss-nnn`, comme les lots de l'historique des locaux) : toutes les lignes d'une même mise à
jour et le justificatif éventuel portent le même Lot.

### 5.3 Justificatif
Selon le paramètre (§6) : demandé (par défaut proposé, non bloquant), obligatoire, ou jamais demandé. « Demandé » veut dire :
si un montant monte ou baisse et qu'aucun fichier n'est déposé, le pied affiche « Sans justificatif » en couleur Alerte, et
l'enregistrement reste possible.

### 5.4 Succès (spécifié, non rendu)
Après l'enregistrement : retour à la vue projet, bandeau « 2 lignes de journal écrites (lot 20261209-…) », les nouvelles lignes
en tête du journal, nombre de l'onglet mis à jour, totaux du tableau recalculés. Ce n'est pas rendu, pour ne pas taper de
montant fictif.

---

## 6. Paramètres du module — A5, A5b, A5c

Accès : icône Réglages à droite de l'export ; fil « Projets ⊢⊣ Paramètres du module ». Navigation à gauche (4 groupes),
réglages au centre (660 px), « Où, qui, quand » à droite (350 px).

| Groupe | Réglage | Défaut | Effet aujourd'hui (calculé) | Modifiable |
|---|---|---|---|---|
| Signaux | Estimation revue au-delà du budget : seuil | 10 % | 10 projets sur 12 comparables | oui |
| Signaux | Engagé au-delà du budget : seuil | 0 % | 3 projets sur 41 comparables | oui |
| Signaux | Facturé supérieur à l'engagé → À vérifier | activé | 1 projet (000249) | oui |
| Signaux | Budget 0 € avec une estimation → À vérifier | règle fixe | 1 projet (000209) | non (réponse d'Anand) |
| Suivi | Suivi ancien : signaler après N jours | désactivé | fait relevé, sans délai : 49 projets sans aucune date de suivi | oui, quand la périodicité sera connue |
| Journal | Natures du changement | 6 valeurs (§7) | — | dans SharePoint (colonne Choix), par le propriétaire de la liste |
| Journal | Justificatif | demandé, non bloquant | — | oui, **à valider par Anand** |
| Journal | Lignes fictives | exclues, masquées | — | règle fixe |
| Calculs | Projets en cours, vide ≠ 0 €, écart et taux | R1 à R6 de T17 | 119 projets | règles fixes |

Sensibilité du seuil d'estimation, pour aider Anand à choisir (calcul sur les 12 projets comparables) : 0 % → 11 projets,
5 % → 10, 10 % → 10, 20 % → 10, 50 % → 7, 100 % → 6. Seuil d'engagement : 0 % → 3, 5 % → 1, 10 % → 1, 20 % → 1.

**Stockage proposé** : liste SharePoint « MIHA - Paramètres » sur le site masterplan, une ligne par réglage : Title (clé,
ex. `Projets.SeuilEstimation`), Valeur (texte), ValeurParDefaut, Unite, Module, Description. Création à faire avec l'accord
d'Anand. Si la liste est absente, l'appli applique la formule nommée `ParamProjetsDefaut`.
**Qui peut changer** : les administrateurs du module (à désigner), qui ont le droit d'écrire dans cette liste. MIHA le lit par
`DataSourceInfo('MIHA - Paramètres'; DataSourceInfo.EditPermission)`. Pour les autres, l'écran est en lecture seule (A5c),
sans bouton Enregistrer.
**Historique** : versions de la liste (qui, quand, ancienne valeur). Le classeur exporté imprime les valeurs en vigueur sur sa
feuille Paramètres (équipe C).

---

## 7. Journal : colonne Nature et lien vers un justificatif

**Nature** (colonne Choix, obligatoire dans MIHA, vide pour les 2 lignes fictives existantes) :

| Valeur | Sens | Effet sur les calculs |
|---|---|---|
| Contrôle budgétaire | report d'un fichier de contrôle, sans décision nouvelle | compte dans une future évolution |
| Révision de montant | le montant change vraiment : nouvelle estimation, budget revu | compte |
| Correction d'encodage | faute de frappe ou mauvaise ligne | **exclue** de toute évolution future |
| Changement de phase | passage d'une phase à l'autre | aucun montant |
| Dates du projet | Début ou Fin saisis ou modifiés | aucun montant |
| Autre | à préciser dans le motif | compte |

Aucune évolution n'est affichée aujourd'hui (0 ligne réelle). La Nature sert à ce que la première évolution calculée, plus
tard, ne mélange pas une correction de frappe avec une révision.

**Lien vers un justificatif** : colonne **Lot** (texte) dans le journal, et colonnes **Projet** (texte, n°), **Lot**, **Nature**
et **TypeFichier** (Export / Justificatif) dans la bibliothèque Exports MIHA. La vue projet affiche, pour une ligne de
journal, le fichier dont le Lot est égal au sien (`LookUp('Exports MIHA'; Lot = ThisItem.Lot)`, égalité de texte, filtre
délégable). Un justificatif peut couvrir plusieurs lignes d'une même mise à jour sans colonne de recherche à valeurs
multiples. Le schéma complet de la bibliothèque revient à l'équipe C ; A n'a besoin que de ces quatre colonnes.

---

## 8. Faisabilité Power Apps

- **Un écran** `Scr_Projets`, variables d'écran : `locPortee` ({Type: "groupe" | "site" | "bassin" | "regle"; Cle}), `locPhase`,
  `locMesure`, `locProjet`, `locMaj`. Le panneau de droite = 4 conteneurs, dont un seul est visible : Groupe, Liste, Vue projet,
  Mise à jour. Planning (B) et classeur (C) ouvrent la vue projet par `Navigate(Scr_Projets; …; {locProjet: "000021"})`, la
  portée se déduit du site du projet.
- **Données** : `colProj` chargé une fois à l'entrée du module (T17 C, lignes « Projet », sous la limite de 500). Tous les
  calculs portent sur cette collection locale : pas de délégation en jeu.
- **Tableau des hôpitaux** : galerie sur une table fixe de 12 lignes (ordre, code, nom, sous-titre, type) ; chaque cellule
  calcule sur `Filter(colProj; …)`. Cela fait 12 lignes × quelques agrégats sur 119 projets.
- **Liste groupée** : galerie sur une collection aplatie. Les projets de la portée reçoivent `Ordre = indice de phase × 1000 + 1`
  et `BudgetTri = Coalesce(Budget; -1)`. Une ligne d'en-tête `{Ligne: "entete"; Ordre: indice × 1000}` est ajoutée par phase
  non vide. Tri par Ordre puis BudgetTri décroissant ; le gabarit (31 px) affiche l'en-tête si `ThisItem.Ligne = "entete"`.
  L'en-tête ne colle pas en haut de la galerie : c'est pourquoi la jauge est sur chaque ligne.
- **Jauge** : fonction `JaugePhase(i: Number; clair: Boolean): Text` (App.Formulas, syntaxe FR) qui renvoie un SVG de
  38 × 10 (4 rectangles), dans une Image. Coordonnées entières seulement, car un nombre décimal converti en texte s'écrirait
  « 0,75 » en locale FR et casserait le SVG. Barre de phases : `BarrePhases(n1; n2; n3; n4; largeur)`, même principe.
- **Journal** : `Filter('Journal des modifications des projets'; Projet.Id = …; 'Donnée fictive' = false)` ;
  l'interrupteur retire la seconde condition.
- **Justificatifs** : une appli canevas n'écrit pas directement dans une bibliothèque de documents. Flux
  `MIHA_Projets_Justificatif` (déclencheur Power Apps V2 avec entrée Fichier, connecteurs standard) : il crée le fichier dans
  Exports MIHA › Justificatifs › n°, puis renseigne Projet, Lot, Nature et TypeFichier. La pièce vient d'un contrôle Pièces
  jointes. La limite de taille est à mesurer.
- **Paramètres** : `ClearCollect(colParam; Filter('MIHA - Paramètres'; Module = "Projets"))` à l'entrée du module, puis
  `Set(gParamProjets; Patch(ParamProjetsDefaut; {SeuilEstimation: Coalesce(Value(LookUp(colParam; Title = "Projets.SeuilEstimation").Valeur); ParamProjetsDefaut.SeuilEstimation)}))`
  (une entrée par réglage). Les règles lisent `gParamProjets`, jamais une constante.
- **Droits** : `gProjEdit` de T17 C (droit d'écriture sur la Liste des projets) pour Mettre à jour et la File de travail ;
  droit d'écriture sur « MIHA - Paramètres » pour l'enregistrement des paramètres. Un bouton sans droit est **absent**, pas grisé.

---

## 9. Propositions

| Id | Prio | Proposition | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [P1] | P1 | Pilotage par hôpital = écran central, 6 colonnes, colonne comparée au choix | À 1366 × 768, aucun texte coupé dans le tableau ; Total 38,48 M€ 57/119, 57,5 % sur 41, 13 à surveiller | M | Faible |
| [P2] | P1 | Clic hôpital ou bassin → projets de la portée dans le panneau de droite ; second clic ou croix → groupe | Clic Jolimont : 25 projets ; clic Bassin Ouest + Exécution : 25 projets ; Échap : retour | M | Faible |
| [P3] | P1 | Projets groupés par phase (ordre du cycle), budget décroissant puis vides par n° ; jauge sur chaque ligne | Jolimont : groupes 2 / 6 / 6 / 11 ; avec « Toutes », chaque ligne indique sa phase sans en-tête visible | S | Faible |
| [P4] | P1 | Vue projet dans le panneau, à la place de la fiche ; précédent / suivant ; ouverte aussi par le planning, le classeur et Aller à | 000021 : 51,0 % et 30,9 %, écart « non calculable » ; 16 / 25 ; le tableau des hôpitaux reste visible | M | Faible |
| [P5] | P1 | Colonne Nature (Choix, 6 valeurs) et colonne Lot au journal | Une mise à jour de 2 champs écrit 2 lignes avec la même Nature et le même Lot ; Enregistrer inactif sans Nature | S | Moyen : modification de liste (accord donné pour Nature, à confirmer pour Lot) |
| [P6] | P1 | Paramètres du module : seuils lus dans `gParamProjets`, liste « MIHA - Paramètres », écran en lecture seule sans droit | Seuil passé à 50 % : la règle « estimation au-delà » compte 7 projets partout (pilotage, vue projet, classeur) | M | Moyen : création de liste |
| [P7] | P2 | Justificatifs : dépôt dans la mise à jour ou depuis la vue projet, flux de téléversement, lien par Lot | Un fichier déposé apparaît dans l'onglet Justificatifs et sur les lignes de journal du même Lot | M | Moyen : flux, taille des fichiers |
| [P8] | P2 | Règles « À surveiller » cliquables (liste des projets de la règle) | « Estimation revue au-delà du budget » liste 10 projets, dont 000180 et 000033 | S | Faible |
| [P9] | P2 | États chargement, vide, erreur, lecture seule comme dans A3, A6, A7, A8 | Aucun total partiel pendant le chargement ; bouton absent sans droit | S | Faible |
| [P10] | P3 | Ligne fictive affichable à la demande, masquée par défaut | Interrupteur éteint : 0 ligne et la phrase « 1 ligne fictive… masquée » | S | Faible |

## 10. Questions pour Anand
1. Qui sont les administrateurs du module (ceux qui changent les seuils) ?
2. Justificatif : « demandé » (proposé) ou « obligatoire » quand un montant monte ou baisse ?
3. Accord pour la liste « MIHA - Paramètres » et pour la colonne Lot du journal (en plus de Nature) ?
4. Les 6 natures vous conviennent-elles ?
5. Les vues du module (Pilotage, Atlas, Planning, File de travail) en barre d'onglets en haut à droite : d'accord ?

## 11. Pour le tour 2 (équipes B et C)
- **B** : un clic sur une barre ou une ligne du planning ouvre `Scr_Projets` avec `locProjet`. Le planning peut reprendre la
  jauge de phase et l'ordre de groupement (Faisabilité → Exécution) pour que la phase se lise pareil sur les deux vues.
- **C** : le classeur peut écrire la phase sous la forme « Exécution (4/4) » ou avec la même rampe de 4 tons ; la feuille
  Paramètres imprime les valeurs de `gParamProjets` ; la bibliothèque Exports MIHA a besoin des colonnes Projet, Lot, Nature
  et TypeFichier pour les justificatifs ; un lien du classeur vers un projet ouvre la vue projet.

## Résumé (10 lignes)
1. Le Pilotage par hôpital devient l'écran central : tableau de 6 colonnes au lieu de 11, colonne comparée au choix.
2. Clic sur un hôpital, un bassin ou une règle « À surveiller » : ses projets s'affichent dans le panneau de droite.
3. Projets groupés par phase (Faisabilité → Exécution), budget décroissant ; la jauge à 4 cases donne la phase sur chaque ligne.
4. Sans sélection, le panneau Groupe HELORA a 3 zones : phases, montants avec n/119, règles avec leur seuil.
5. La fiche projet est remplacée par une vue projet dans le même panneau, avec précédent / suivant ; les hôpitaux restent visibles.
6. Vue projet : identité, 4 montants renseignés ou vides, rapports seulement s'ils sont calculables, journal, justificatifs.
7. Mise à jour : Nature obligatoire (6 valeurs), motif, justificatif lié par un Lot ; aucune valeur tapée dans la maquette.
8. Paramètres du module : seuil 10 % (10 projets aujourd'hui), engagé 0 % (3), suivi ancien désactivé ; liste « MIHA - Paramètres ».
9. États rendus : chargement, vide, erreur, lecture seule ; clavier testé ; l'état succès est spécifié mais pas rendu (pas de montant fictif).
10. À Anand : administrateurs du module, justificatif demandé ou obligatoire, accord pour la liste Paramètres et la colonne Lot.
