# T18 — Module Projets, seconde passe : trois équipes ECC, deux tables rondes — 9 décembre 2026 (19 h 30)

Appli Power Apps MIHA, dossier `/home/claude/norah`. Français, sans emoji. Lire d'abord `rounds/CONTEXTE.md`,
`rounds/T17/CONSIGNE.md` (données réelles, ajouts Gantt et export), `rounds/T17/ARBITRAGE.md` (décisions de T17).
Les écrans de T17 (rendus) : `rounds/T18/ref/*.png`. Sources de T17 : `rounds/T17/A|B|C|F/` (HTML, générateurs).
Données réelles : `rounds/T17/data/` (projets_actifs.json, suivi_au.json, dates_projets.json, positions.json,
carte_gpt.svg). **Livrable : maquette seulement.** Pas de Power Apps, pas de SharePoint, pas de navigateur réel.

## Retour d'Anand sur la maquette T17 (cité, 19 h 29)
« de mon points de vue ca m'a l'air pas mal. mais également un peu dense. Ne rien inventer en terme de financier. je ne
suis pas fan de la fiche projets. Pilotage par hopital j'aime vraiment bien. mais j'aimerais que si je clique sur un site
par exemple, les projets de ce site s'affiche. de même si "Toutes" est selectionné, comment savoir quel projet est en
faisabilité ou Exécution? le Gantt est pas mal mais je ne sais pas, il y quelque chose de dérangeant, je n'arrive pas a
l'expliquer. L'export excel doit être un classeur imprimable. de préférence en A4, avec page de garde, pour les infos ils
doivent être soit en paysage ou en portrait. toujours avec une mise en page "Helora". 1 seul export par contre. revoir
entièrement le style du fichier. »

Réponses d'Anand aux questions de T17 :
1. Budget 0 € de 000209 : « je ne sais pas » → reste « À vérifier », sans interprétation.
2. Seuil +10 % : « oui mais ça doit être réglable dans un paramétrage » → un écran ou panneau **Paramètres du module**.
3. Périodicité du fichier de contrôle : inconnue (une tâche Claude plus tard) → pas de règle d'ancienneté figée.
4. Début et Fin viennent « normalement » du même fichier que les montants.
5. « Journal des exports » et bibliothèque « Exports MIHA » : accord, **la bibliothèque contiendra aussi les fichiers
   justificatifs** téléversés quand il faut justifier un montant en plus ou en moins.
6. Office Scripts : autorisés.
7. Périmètre des directions : inconnu.
8. Colonne « Nature » au journal (révision, correction d'encodage…) : accord.

## Règles absolues
- **Rien d'inventé en financier** : aucun montant, taux, tendance, prévision, durée, « message clé » ou jugement qui ne
  sort pas mot pour mot d'un calcul sur les données réelles. Pas de valeur « exemple » dans une case de montant. Une
  règle (seuil, catégorie « à surveiller ») est affichée comme règle avec sa valeur de paramètre.
- Moins dense : une idée par zone, de l'air, la hiérarchie avant le détail. Garder le style MIHA (palette sombre et
  claire de `tools/design.py`, icônes trait, en-tête, fil d'Ariane, rail ; Projets = grue).
- Couverture toujours visible (n/N renseignés), vide ≠ 0 €, règles de calcul de T17 (ARBITRAGE §4).
- PC 1366 × 768. Faisable en Power Apps canevas (ou Excel/Office Script pour l'équipe C).

## Les trois équipes (chaque équipe lit et APPLIQUE ses profils ECC et l'écrit en tête de sa proposition)
ECC : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`. Visualisation :
`/tmp/skills/dataviz/references/*.md`. Interface : `/mnt/skills/public/frontend-design/SKILL.md`.

### Équipe A — « Pilotage et projet » (`rounds/T18/A/`)
Profils : skill `frontend-design-direction`, skill `product-lens` (diagnostic du besoin des trois publics), agent
`a11y-architect`, références dataviz `choosing-a-form.md`, `anti-patterns.md`.
Mission :
1. **Pilotage par hôpital** devient l'écran central (Anand l'aime). Clic sur un hôpital (ou un bassin) → **les projets de
   ce site s'affichent** (liste ou panneau, à vous de choisir), triés lisiblement. Avec la phase « Toutes », **la phase de
   chaque projet doit se lire** (colonne, regroupement par phase, pastille…). Moins dense que `ref/07_direction.png`.
2. **Remplacer la fiche projet** (`ref/04_fiche_encodage.png`, Anand n'est pas fan) : proposez autre chose (panneau
   latéral depuis la liste, vue compacte…), avec l'essentiel : identité (n°, intitulé, site, phase, N° FM), les quatre
   montants avec leur état (renseigné / vide), le journal du projet, les **justificatifs** (fichiers de la bibliothèque
   « Exports MIHA » liés au projet et à la ligne de journal), l'accès à la mise à jour (encodeur seulement).
3. **Paramètres du module** : seuil « estimation au-delà du budget » (10 % par défaut), et ce qui doit être réglable.
   Où c'est stocké (proposition), qui peut le changer.
4. Journal : colonne **Nature** (valeurs proposées), lien vers un justificatif.
Livrables : `PROPOSITION.md` + maquettes HTML 1366 × 768 (sombre, et une en clair) rendues en PNG (Playwright) et
regardées avant de livrer : pilotage (sans sélection), pilotage avec un hôpital cliqué (projets visibles), vue projet,
paramètres. Vraies données.

### Équipe B — « Planning » (`rounds/T18/B/`)
Profils : agent `gan-evaluator` (grille de critique, notée), skill `frontend-design-direction`, skill
`production-scheduling` (lecture d'un planning, jalons, retards), références dataviz (`choosing-a-form.md`,
`anti-patterns.md`, `color-formula.md`).
Mission : **diagnostiquer ce qui dérange dans le Gantt de T17** (`ref/06_gantt.png`, source `rounds/T17/B/gantt.html`)
— Anand ne sait pas l'expliquer : mettez-le en mots, preuves à l'appui (au moins 5 hypothèses classées, avec ce que le
lecteur croit voir et ce qui est vrai). Pistes possibles, à vérifier : une seule couleur de phase actuelle peinte sur toute
la durée (on croit que le projet est en exécution depuis 2024) ; traits de résumé de groupe flottants ; prolongement
« fin ? » ; nuances de phases trop proches ; échelle qui commence sur du vide ; repère « aujourd'hui » qui chevauche
l'en-tête ; colonne de droite qui concurrence ; 82 projets absents sans place. Puis **proposez un nouveau planning**
fidèle aux données (37 début, 32 fin sur 119 ; aucune date de phase n'existe dans la liste), moins dense, filtrable comme
l'atlas, clic = vue projet de l'équipe A. Faisabilité Power Apps (galerie + petit SVG par ligne, T17 C).
Livrables : `PROPOSITION.md` (diagnostic, note gan-evaluator avant/après) + maquettes HTML/PNG (sombre et clair).

### Équipe C — « Classeur Excel Helora » (`rounds/T18/C/`)
Profils : skill Anthropic `/mnt/skills/public/xlsx/SKILL.md` (à suivre pour construire le fichier), skill ECC
`design-system` (jetons Helora : `#044550`, `#009E99`, accent chaud `#B8610F`, encres de `tools/design.py`), skill ECC
`competitive-report-structure` (structure d'un document de décision), agent `a11y-architect` (lisibilité imprimée),
références dataviz pour les graphiques.
Mission : **un seul export**, un **classeur imprimable A4**, **page de garde**, chaque feuille réglée en portrait **ou**
paysage selon son contenu, **mise en page Helora**, style entièrement revu (pas l'imitation de T17,
`ref/09_excel_synthese.png`). Construisez le **vrai modèle .xlsx** avec openpyxl, rempli avec les vraies données
(119 projets, journal : 0 ligne réelle, 2 fictives exclues), avec : zones d'impression, orientation, ajustement à la
largeur, lignes de titre répétées, en-têtes et pieds de page (titre, date du suivi, « page n / N »), sauts de page
propres, tableaux nommés (pour l'Office Script du flux), graphiques natifs si utiles, aucune formule cassée. La marque :
mot-symbole « HELORA » typographique et sigle (le + et la barre qui forment un H, voir `rounds/T17/ref/garde_actuelle.png`)
redessiné en image PNG si besoin ; police disponible dans Excel (Segoe UI, Calibri ou Aptos). Convertissez en PDF avec
LibreOffice (`soffice --headless --convert-to pdf`), rendez les pages en PNG et **regardez chaque page**. Indiquez ce que
le flux Power Automate et l'Office Script de T17 (`rounds/T17/C/CONFRONTATION.md` §3) doivent changer (un seul export :
plus de choix de portée ni de feuilles). Proposez aussi le schéma de la bibliothèque « Exports MIHA » (exports +
justificatifs : colonnes) et de la liste « Journal des exports ».
Livrables : `PROPOSITION.md`, `Projets_HELORA_modele.xlsx` (rempli), le PDF, les PNG de chaque page, le générateur.

## Tour 2
Chaque équipe lit les deux autres, écrit `CONFRONTATION.md` (accords, désaccords, ce qu'elle reprend) **et livre sa
version 2** (maquettes ou classeur corrigés) en tenant compte des autres (ex. : la vue projet de A est celle qu'ouvrent
le planning de B et les liens du classeur de C ; le classeur reprend la lecture des phases de A).

## Interdits
Écrire seulement dans `rounds/T18/<lettre>/`. Pas de SharePoint, pas de Power Apps, pas de publication, pas de
modification de `tools/`, `v8/`, `src/`, `rounds/T17/`. Termine par un résumé de 10 lignes.

## Réponses d'Anand (20 h 03) aux questions de l'équipe A
1. **Administrateurs du module** (Paramètres) : la Top direction, le directeur financier, le chef du bureau d'études.
2. **Justificatif** : seulement **demandé**, jamais obligatoire (pas de blocage à l'enregistrement).
3. Liste **« MIHA - Paramètres »** : accord. Colonne **« Lot »** au journal : accord (Anand demande une explication
   simple du principe ; à l'écran, le mot doit se comprendre seul ou être remplacé par un libellé clair, par ex.
   « Mise à jour n° … »).
- Ajout d'Anand (20 h 08) : **Anand Reckem est aussi administrateur** du module (avec la Top direction, le directeur
  financier et le chef du bureau d'études).

## Réponses d'Anand (20 h 09) aux questions de l'équipe C
1. Registre : **continu** (4 pages), plus un hôpital par bloc. Un hôpital peut être coupé entre deux pages (ligne de
   titre répétée, et l'hôpital rappelé dans chaque ligne).
2. Rétention : **on garde tout** (exports et justificatifs), pas de purge.
3. PDF à côté du classeur : question d'Anand « est-ce utile ? ». Avis donné : oui pour la direction (lecture sur
   téléphone, pièce jointe d'un mail, version figée que personne ne modifie) ; même bouton, aucun choix en plus ;
   conversion par l'action OneDrive Entreprise « Convertir un fichier » (connecteur standard), à vérifier au premier
   essai. À prévoir dans le flux comme étape incluse, en attendant la confirmation d'Anand.
4. Justificatif : **tout le monde peut en déposer** (pas seulement les encodeurs).
5. Nom de la personne qui lance l'export : **oui, sur la page de garde**.
- Anand (20 h 16) : **ok pour le PDF** (même bouton, produit avec le classeur).

## Réponses d'Anand (20 h 49) aux questions de l'équipe B, et retour sur le classeur
1. Début et Fin couvrent **tout le projet**. 2. Fin dépassée : **juste la signaler**. 3. Projets **clôturés depuis peu :
oui**, à montrer. 4. Dates de phase dans la liste : **non**.
Classeur : « l'idée est bonne mais le fichier en lui-même ça ne va pas. 1re page de garde en 2 pages… tableau en A3 sur
deux pages. Essentiellement de la mise en page. Par contre le PDF est nickel. »
- Relevé (20 h 55) pour « clôturés depuis peu » : 53 projets Clôturé (nature Projet) ; **un seul a une Fin**
  (000011 CHJ « A +3 : HDJ MED/CHIRURGICAL », début 31/12/2024, fin 01/03/2025) ; les 52 autres n'ont ni Fin ni date de
  clôture, et tous ont été modifiés en décembre 2026 (mise à jour en masse) : la date de « Modifié » ne dit pas quand le
  projet a été clôturé. Aujourd'hui, « clôturé depuis peu » n'est donc mesurable que par la Fin (1 projet) ; à l'avenir,
  par le journal (ligne Nature « Changement de phase », nouvelle valeur Clôturé, date de l'événement).
- Anand (20 h 51) : « non c'est bon ne change pas l'excel alors » : classeur v2 conservé tel quel (v3 annulée).
