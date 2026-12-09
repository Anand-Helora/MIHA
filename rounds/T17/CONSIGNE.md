# T17 — Table ronde « module Projets » (maquette seulement) — 9 décembre 2026

Appli Power Apps MIHA, dossier `/home/claude/norah`. Tout en français, sans emoji, sans chiffre inventé. Lire d'abord
`rounds/CONTEXTE.md` (mission, contraintes Power Apps) et `tools/design.py` (palette sombre et claire, icônes).

## Demande d'Anand (18 h 34), citée
« voici une maquette réalisée avec gpt. les informations viennent de la liste des projets, il y a aussi une liste qui sert de
journal pour les projets. a la page de garde ainsi que dans les menus, rajoute un bouton "Projets", icone et tout. Inspire toi
de cette maquette garde impérativement le systeme de carte interactive. améliore cette maquette en gardant le style de
l'application. [...] ce module sera encoder et utiliser par et pour le suivi budgétaire. et sera aussi consulté par la
direction de Département et la Haute direction. (Top Management). fais moi une maquette de ce module on décidera apres. »

**Livrable de la table : une maquette, rien d'autre.** Pas de Power Apps, pas de SharePoint, pas de publication.
On décidera ensuite.

## Références (lire / regarder)
- Maquette GPT : `/mnt/user-data/uploads/4e1baf56-HELORA_Atlas_des_projets_2026-12-09.html`, rendu `rounds/T17/ref/atlas_gpt.png`.
  Thème clair générique (en-tête « HELORA Patrimoine »), KPI, **carte SVG interactive des communes** (bulles par ville,
  clic = filtre), répartition Bassins / Pôles / Hôpitaux, phases actives, registre paginé.
- Style MIHA : `rounds/T17/ref/garde_actuelle.png` (page de garde : orbite de 5 métiers autour du sigle H, nœuds
  ronds avec icône trait + détail chaud, libellé dessous) ; `rounds/T17/ref/maquette_3_historique.png` (écran type :
  en-tête marque « +| MIHA », fil d'Ariane avec séparateurs cotes ⊢—⊣ orange, champ « Aller à », bouton thème ;
  rail gauche 56 px d'icônes avec barre active ; bandeau de chiffres ; filtres en onglets soulignés ; frise).
  `rounds/T17/ref/maquette_1_local_palettes.png` (palettes de droite).
- Écran 1366 × 768, PC. Thème sombre par défaut, thème clair disponible (palettes `PAL_SOMBRE` / `PAL` de `tools/design.py`).
  Police Segoe UI. Icônes : grille 24, trait 1,5, arrondi, un seul détail dans l'accent chaud (`rounds/T13/A/icones.md`).
  Pas de dégradé gratuit, pas d'emoji, pas de cartes génériques toutes identiques.
- Menus : garde `tools/miha_t12.py` (`EMBLEMES`, `noeuds_garde`, orbite de -60° à +60° par pas de 30°, 5 nœuds) ; rail
  (`rail()`, galerie `MenuMetiers` triée par `Ordre`, séparateur avant l'ordre 6).

## Données réelles (relevées le 9/12/2026, lecture seule)
- **« Liste des projets »** : 276 lignes. Champs : Title (n° 000001…), field_3 (N° FM, ex. « 23/3001715 », parfois
  « XX/XXXXXXX »), field_4 (intitulé), field_5 = statut [Idée 74 / Faisabilité 26 / Programmation 18 / Projet 26 /
  Exécution 49 / Clôturé 53 / Annulé 12 / Suspendu 1 / vide 17], Site (lookup « Liste des sites »), ProjectIdeaTeam,
  ProjectDesignTeam, ProjectProgrammationTeam, ProjectBuildTeam (personnes), Début, Fin, Montantinitial, MontantFinal
  (vides partout), Budget (choix BIM / Bureau d'études / Maintenance / Cellule travaux / Bureau extérieur ; 4 renseignés),
  ProjetPar (texte), BudgetTVAC, EstimationRevueTVAC, EngageTVAC, FactureTVAC (monnaie), SuiviBudgetAu (date),
  SourceSuivi (texte, ex. « CB_P1 7 sites_TR 2026 3.xlsx · Bassin Est · ligne 9 »), Naturedeligne [Projet 267 /
  Sous-total site 8 / Total bassin 1].
- **Projets en cours** (Faisabilité + Programmation + Projet + Exécution, nature Projet) : **119**. Par site : CHJ 25,
  KEN 25, CHW 20, CON 14, CHL 13, CHN 13, CHT 7, HEL 1, LNI 1. Montants renseignés (nb / somme) : Budget TVAC 57 /
  38 483 768 € ; Estimation revue 24 / 19 558 928 € ; Engagé 41 / 18 159 750 € ; Facturé 45 / 5 123 562 €.
  Dernier suivi : 8/12/2026, fichiers « CB_P1 7 sites_TR 2026 3.xlsx » ; 100 lignes sans suivi.
- Les 119 projets (id, site, ville, intitulé, phase, N° FM, bassin, pôle, budget, révisé, engagé, facturé) :
  `rounds/T17/data/projets_actifs.json` (repris de la maquette GPT, totaux vérifiés égaux à SharePoint).
  Villes : Mons 39 (KEN 25 + CON 14), La Louvière 25 (CHJ), Boussu 20 (CHW), Lobbes 13, Nivelles 13, Tubize 7, Nimy 1, vide 1.
  Bassin Est 58, Ouest 60, non ventilé 1.
- Carte : `rounds/T17/data/carte_gpt.svg` (contours des communes, viewBox 720 × 430) et positions des villes
  `rounds/T17/data/positions.json`.
- **« Journal des modifications des projets »** (le journal) : 2 lignes, toutes deux fictives. Champs : Title, Projet
  (lookup), Date du fichier de contrôle budgétaire, Date de l'événement, Site (texte), Champ modifié, Ancienne valeur,
  Nouvelle valeur, Motif (note), Fichier de contrôle budgétaire (texte), Donnée fictive (oui/non), Créé, Créé par.
  Exemple : « FICTIF – CHJ – Révision de l'estimation des urgences », projet 000021, Estimation revue TVAC
  120 000 € → 135 000 €, motif « Simulation de révision après adaptation du phasage des travaux », fichier
  « DEMO_CHJ_Controle_budgetaire_2026-12-03.xlsx », Anand Reckem.
- « Liste des sites » : Title, CodeSIte, ville, rue, CP, Pôle (lookup), nom complet… ; « Liste des pôles » : 8.

## Ce qu'il faut concevoir
1. **Bouton « Projets »** sur la page de garde (6e nœud de l'orbite, icône de la famille, même dessin) et dans les menus
   (rail, panneau ouvert, « Aller à » si pertinent). Icône : proposez le tracé SVG exact (grille 24, trait 1,5, un détail chaud).
2. **Le module** pour trois publics :
   - **Suivi budgétaire (encodage)** : mettre à jour budget, estimation revue, engagé, facturé, phase, depuis le fichier de
     contrôle budgétaire ; chaque changement écrit une ligne du journal (motif obligatoire, fichier, date de l'événement) ;
     voir ce qui manque (montants non renseignés), ce qui n'a pas de suivi récent.
   - **Direction de Département** : son périmètre (bassin, site), écarts, avancement, projets à risque.
   - **Haute direction** : lecture en 10 secondes, chiffres consolidés, couverture des données (n/119 renseignés),
     tendance depuis le journal, impression ou export d'une synthèse.
3. **Carte interactive obligatoire** (garder le système de la maquette GPT : communes, bulles, clic = filtre) et
   l'améliorer (ex. Mons regroupe deux hôpitaux : bulle par hôpital ?).
4. Écrans à prévoir (à vous de proposer la liste) : atlas / synthèse, registre, fiche projet avec journal, encodage d'une
   mise à jour, synthèse imprimable A4. Chaque écran dans le style MIHA (en-tête, fil d'Ariane, rail, thème sombre et clair).
5. Faisabilité Power Apps (CONTEXTE.md §contraintes) : la carte sera un SVG généré par une fonction Power Fx (comme la coupe
   `CoupeSvg`) avec des boutons transparents posés sur les bulles ; délégation (276 lignes : sous 500, chargement unique
   possible) ; écriture du journal à chaque modification.

## Livrables (dans `rounds/T17/<lettre>/` uniquement)
- `PROPOSITION.md` : identifiants `[P1]`…, priorité P1/P2/P3, critère d'acceptation vérifiable, coût S/M/L, risque.
  Liste des écrans, contenu de chaque zone (x, y, w, h sur 1366 × 768), textes exacts, cas vides (montant non renseigné,
  aucun suivi), règles de calcul (écart = estimation revue − budget ; taux d'engagement = engagé / budget ; seulement sur
  les projets où les deux montants existent, et le dire).
- Maquettes : une page HTML autonome par écran clé, 1366 × 768, thème sombre (et clair pour au moins un), avec les vraies
  données de `projets_actifs.json` (lire le JSON et l'intégrer ; aucun montant inventé). La carte doit être cliquable dans
  la maquette. Rendre chaque page en PNG (Playwright est installé : `python3 -c "from playwright.sync_api import ..."`) et
  **regarder** le PNG avant de livrer.
- Tour 2 : `CONFRONTATION.md` après lecture des deux autres tables.

## Interdits
Ne modifier que `rounds/T17/<lettre>/`. Pas de navigateur réel, pas de Power Apps, pas de SharePoint, pas de publication,
pas de modification de `tools/`, `v8/`, `src/`. Ne pas reproduire l'en-tête « HELORA Patrimoine » de GPT : c'est MIHA.

## Complément (relevé 9/12/2026 19 h)
- `rounds/T17/data/suivi_au.json` : date `SuiviBudgetAu` des 70 projets en cours qui en ont une (69 au 8/12/2026, 1 au
  7/12/2026, projet 000110). Les 49 autres n'ont ni date de suivi ni `SourceSuivi`. Début renseigné 37/119, Fin 32/119,
  ProjetPar 57/119.

## Ajout d'Anand (18 h 50), cité
« ho avoir un gantt ca pourrait vraiment être cool »
- Un **Gantt des projets** fait partie du module. Données réelles : Début renseigné pour 37/119 projets, Fin pour 32/119
  (champs `D_x00e9_but`, `Fin` de « Liste des projets »). Le Gantt doit donc montrer honnêtement les projets sans dates
  (rangée « dates non renseignées », compteur n/119) et ne rien inventer. Proposez : regroupement (site, bassin, phase),
  échelle (trimestres / mois), repère « aujourd'hui », couleur par phase, lien carte ↔ Gantt (le filtre de la carte
  s'applique), clic sur une barre = fiche projet, faisabilité Power Apps (barres = galerie ou SVG généré).
- `rounds/T17/data/dates_projets.json` : Début et Fin réels des 37 projets en cours qui ont une date (32 avec Fin ;
  5 avec Début seul). Le Gantt utilise ces dates, pas d'autres.

## Ajout d'Anand (18 h 52), cité
« tant que j'y pense il y aura aussi un module d'export excel (vraiment excel, power automate et tout le toutime). »
- **Export Excel réel** (.xlsx), via **Power Automate** appelé depuis Power Apps. À concevoir dans la maquette :
  - le panneau d'export dans le module (portée : sélection en cours carte / filtres, registre entier, un projet avec son
    journal, synthèse direction ; colonnes ; format montants TVAC) ;
  - le parcours : bouton → flux Power Automate (paramètres reçus de l'appli : filtres, liste d'id, modèle) → copie d'un
    **modèle .xlsx** stocké sur SharePoint → remplissage de tableaux Excel nommés (connecteur Excel Online « Ajouter une
    ligne dans un tableau », ou Graph pour aller plus vite) → fichier déposé dans une bibliothèque, lien renvoyé à
    l'appli (`Respond to a PowerApp`) et/ou envoyé par mail ;
  - les feuilles du classeur (ex. Synthèse, Projets, Journal, Couverture des données, Paramètres de l'export : date,
    auteur, filtres) ;
  - les états à l'écran : en cours (durée), prêt (lien Ouvrir dans Excel), erreur (réessayer), historique des exports ;
  - limites et risques : durée du flux pour 119 à 276 lignes, licences (connecteurs standard), droits sur la bibliothèque,
    trace de l'export dans un journal.
- Précision d'Anand (18 h 52) : l'export est **« orienté direction »**. Le classeur est d'abord un document de lecture
  pour la direction de Département et la Haute direction, pas un vidage de liste : première feuille « Synthèse » prête à
  lire ou imprimer (chiffres consolidés avec couverture n/119, écarts, engagement, phases, par bassin et par hôpital,
  projets à surveiller, graphiques Excel natifs du modèle), puis le détail (Projets, Journal, Couverture, Paramètres).
  Portées prioritaires : Haute direction (tout le groupe) et Direction de Département (un bassin ou un hôpital).
