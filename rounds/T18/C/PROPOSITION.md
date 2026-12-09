# T18, équipe C : le classeur Excel Helora (export unique, imprimable A4)

Équipe C, tour 1, 9 décembre 2026. Livrable : maquette seulement. Rien n'est publié, rien n'est écrit dans SharePoint ni dans Power Apps.

## Profils appliqués (et ce qu'ils ont changé dans le fichier)

| Profil | Ce que j'en ai retenu | Où cela se voit |
|---|---|---|
| Skill Anthropic `xlsx` (`/mnt/skills/public/xlsx/SKILL.md`) | Le fichier est construit avec openpyxl. Les calculs sont des **formules**, pas des valeurs : 1 328 formules, recalculées par `recalc.py`, avec **0 erreur**. Aucune fonction interdite (pas de XLOOKUP, FILTER, SORT, UNIQUE). Chaque format numérique est posé à la main. Les graphiques ont `roundedCorners = False`, des axes non supprimés et une légende hors du tracé. Toute valeur saisie est documentée (page Méthode). | Page Méthode, tableau `tControle` |
| Skill ECC `design-system` | Jetons Helora de `tools/design.py` (`#044550`, `#009E99`, `#007A75`, `#B8610F`, encres `#0F2A2F` / `#4A6166`, trait `#D6E0E1`). Une seule police, une échelle de corps fixe, une grille par feuille. Contrôle « anti-slop » : pas de dégradé, pas d'ombre, pas de carte arrondie, pas d'emoji. | Section 3 |
| Skill ECC `competitive-report-structure` | Document de décision : **la décision d'abord** (page L'essentiel), puis le paysage (phases), puis la matrice (par hôpital), puis le détail (points d'attention, registre), et la méthode **en annexe**, vérifiable. Pas de colonne « total mélangé » : le « 13 à risque » de T17, qui additionnait deux règles, est remplacé par un compte **par règle**. | Ordre des feuilles, page Écarts |
| Agent ECC `a11y-architect` | Lisibilité imprimée : contrastes WCAG 2.2 mesurés, corps de 8 pt au minimum, aucune information portée par la seule couleur, texte de remplacement sur les 10 images et le graphique, pas de cellule fusionnée dans un tableau, en-têtes répétés, langue du document fr-BE. | Section 6 |
| Références dataviz (`choosing-a-form`, `anti-patterns`, `marks-and-anatomy`, `color-formula`) | Les chiffres de tête sont des tuiles, pas des graphiques. Un seul graphique natif, là où il apporte quelque chose (phases par hôpital), avec une **rampe ordinale d'une seule teinte** validée (pas OKLab ≥ 12,5, clair à 2,06:1 sur blanc), l'écart de surface de 1,5 pt entre segments, une grille en filet plein et **son tableau jumeau** juste au-dessus. | Page Phases |

---

## 1. Le retour d'Anand, point par point

| Demande (19 h 29) | Réponse dans le classeur |
|---|---|
| « un classeur imprimable » | Chaque feuille a sa zone d'impression, son orientation, son échelle et ses sauts de page. Imprimer tout le classeur donne **16 pages A4** numérotées « page n / 16 » (`Projets_HELORA_modele.pdf`). |
| « de préférence en A4 » | Les 9 feuilles sont en A4 (`paperSize = 9`). |
| « avec page de garde » | Feuille **Garde** : sigle et mot-symbole HELORA, titre, date du suivi, nombre de projets, sommaire cliquable, périmètre, source, export, résultat du contrôle, version du modèle. |
| « soit en paysage soit en portrait » | **Portrait** pour les pages de lecture étroites : Garde, L'essentiel, Phases, Méthode. **Paysage** pour les tableaux larges : Montants, Écarts, Points d'attention, Registre, Journal. |
| « toujours avec une mise en page Helora » | Le même gabarit sur chaque page : en-tête « **HELORA** Projets en cours » et date du suivi, cote orange MIHA, titre vert Helora, chapeau d'une phrase, filets fins, pied « MIHA · export du … », nom de la section, « page n / N ». |
| « 1 seul export » | Un seul classeur, toujours le groupe entier (119 projets en cours). **Plus de choix de portée ni de feuilles.** Une direction de Département lit son bassin dans les lignes « Bassin Est / Ouest » de chaque tableau, et ses hôpitaux dans le registre, où un hôpital n'est jamais coupé entre deux pages. |
| « revoir entièrement le style du fichier » | Rien n'est repris de `ref/09_excel_synthese.png`, ni bandeaux d'en-tête pleins, ni grille Excel, ni synthèse unique dense. Le nouveau style est éditorial : page blanche, une idée par page, filets d'un trait, chiffres de tête en tuiles, couleur réservée à la marque et à l'ordre des phases (section 3). |
| « Ne rien inventer en terme de financier » | Tout chiffre est une formule sur le registre (`tProjets`). Le classeur recalcule les 19 indicateurs de MIHA et les compare (section 4). Les phrases de L'essentiel sont des concaténations de calculs. Aucune tendance, aucune prévision, aucun « message clé ». |
| « comment savoir quel projet est en faisabilité ou Exécution ? » (sur l'écran, repris pour le papier) | Le registre est trié par hôpital **puis par phase**. Il a une colonne Phase en toutes lettres et une **échelle de phase** (4 colonnes F, Pg, Pj, E) où un point marque la phase actuelle. La position dit la phase, la teinte la redouble, et le texte la dit encore. |

---

## 2. Le classeur, page par page (données réelles, 9 décembre 2026)

| Page | Feuille | Orientation | Une idée | Contenu | D'où viennent les chiffres |
|---|---|---|---|---|---|
| 1 | Garde | portrait, 1 page | De quoi parle ce document | Marque, titre « Projets en cours », suivi au **8 décembre 2026**, **119 projets en cours**, sommaire des 8 sections (liens `HYPERLINK("#'Feuille'!A1")`), périmètre, montants TVAC, source, export, contrôle, modèle. Bandeau vert « MIHA · Management de l'Information Hélora Augmenté · Les données se corrigent dans MIHA, pas dans ce classeur. » | `pSuiviAu`, `pExportLe`, `pAuteur`, `pVersion`, total de la page Phases, `pControle` |
| 2 | Essentiel | portrait, 1 page | Ce qu'un directeur lit en 10 secondes | 6 phrases calculées. 4 tuiles de montants : Budget **38 483 768 €** (57 / 119), Estimation revue **19 558 928 €** (24 / 119), Engagé **18 159 750 €** (41 / 119), Facturé **5 123 562 €** (45 / 119). 3 tuiles de comparaison : écart **+5 744 718 €** sur 12 projets, engagement **57,5 %** sur 41, facturation **15,5 %** sur 45. 4 tuiles de phase : 26 / 18 / 26 / 49. Les 4 règles avec leur compte : A 3, B 10, C 2, D 13. Pied : « Contrôle réussi : les 19 indicateurs sont identiques. » | Lignes Total des pages Montants, Écarts et Phases ; `COUNTIF(tSurveiller[Règle])` |
| 3 | Phases | portrait, 1 page | Où en sont les projets | Tableau bassin / hôpital × 4 phases, avec sous-totaux de bassin et total. Graphique natif en barres empilées (9 hôpitaux). Contrôle : « Tous les projets du registre sont rattachés à un hôpital de la liste. » | `SUMPRODUCT((tProjets[Site]=code)*(tProjets[Phase]="…"))` |
| 4 | Montants | paysage, 1 page | Ce qui est renseigné | Pour chaque montant : la somme et « n / N renseignés », par hôpital, bassin et total. « non renseigné » en italique quand n = 0, jamais 0 €. | `SUMPRODUCT(masque*ISNUMBER(champ),champ)` et `SUMPRODUCT(masque*ISNUMBER(champ))` |
| 5 | Écarts | paysage, 1 page | Ce que l'on peut comparer | Écart estimation − budget « sur n », taux d'engagement et de facturation « sur n » (règles R2 et R3 : deux montants présents et budget > 0), puis le nombre de projets des règles A, B et C. Un taux supérieur à 100 % est en rouge et en gras, et la note de bas de page le dit (Tubize 135,2 % et 101,1 %). | Colonne calculée `tProjets[Écart si comparable]`, `SUMPRODUCT`, `COUNTIFS(tSurveiller…)` |
| 6–7 | Attention | paysage, 2 pages | Quels projets répondent à quelle règle | Les 4 règles écrites avec le **seuil lu dans les paramètres** (« plus de 10 % »), puis la liste `tSurveiller` : 28 lignes, A 3, B 10 (triées par écart), C 2, D 13. Le saut de page tombe avant la règle D. | Règle et n° envoyés par MIHA ; intitulé, phase et montants **relus dans le registre** par `INDEX/MATCH` |
| 8–13 | Registre | paysage, 6 pages, 95 % | Un projet par ligne | `tProjets` : hôpital, n°, intitulé, phase, échelle F / Pg / Pj / E, N° FM, début, fin, 4 montants. Ligne de titre répétée. Pages : Jolimont (25) · Lobbes et Nivelles (26) · Tubize (7) · Kennedy (25) · Constantinople (14) · Warquignies, Labo de Nimy et Groupe HELORA (22). | Données écrites par le flux |
| 14 | Journal | paysage, 1 page | Ce qui a changé | `tJournal`, avec les colonnes Nature et Justificatif. Aujourd'hui : « Aucune modification réelle enregistrée à ce jour. » et « Lignes « Donnée fictive » exclues : 2. » | Données écrites par le flux |
| 15–16 | Méthode | portrait, 2 pages | Vérifier le document | Paramètres de l'export (`tParametres`), couverture des 9 données (budget 57, estimation 24, engagé 41, facturé 45, au moins un montant 68, début 37, fin 32, N° FM définitif 73, suivi daté 70, chacune sur 119), règles R1 à R6, **contrôle MIHA contre classeur** (`tControle`, 19 lignes), sources. | Formules sur `tProjets` |

Rendu de chaque page : `pages/Projets_HELORA_modele_p-01.png` à `p-16.png`, et la planche `pages/planche_16_pages.png`. Le modèle vide que copie le flux (`MIHA_Projets_Modele_v2.xlsx`, 10 pages, `pages/modele_vide/`) se dégrade proprement : « non renseigné », « – », « date à venir », « Contrôle : 0 écart(s), 19 en attente ». Il ne contient aucun zéro inventé et aucune formule en erreur (495 formules, 0 erreur).

---

## 3. Mise en page Helora

**Marque.** Le sigle est redessiné en PNG ×4 à partir de la géométrie exacte de `garde_actuelle.svg` : cercle `#009E99`, le + et la barre blancs (traits 9/124 du diamètre, bouts ronds). Le mot-symbole « HELORA » est en capitales grasses très espacées, couleur `#044550`. Les deux sont réunis dans `img/marque_helora.png`, posé sur la garde. Sur les autres pages, la marque est **typographique**, dans l'en-tête : « **HELORA** Projets en cours ». La cote orange MIHA (|—|, `#B8610F`, `img/cote_chaude.png`) marque chaque titre de page. `gen_marque.py` régénère les trois images.

**Police.** Calibri, disponible dans Excel sur tous les postes. Je l'ai choisie plutôt que Segoe UI parce que son clone métrique Carlito permet de vérifier ici les sauts de page au point près ; Segoe UI rendrait la vérification fausse. Échelle des corps : titre de garde 36 pt, titre de page 20 pt, chiffre de tuile 18 pt, phrase 10,5 pt, corps 10 pt, tableau 9 pt, note 8,5 pt, en-tête et pied 8 pt.

**Couleur.** Le vert Helora (`#044550`) sert aux titres, aux totaux, aux filets d'en-tête de tableau et aux débuts de groupe. Le turquoise texte (`#007A75`) sert aux libellés de section et à « identique ». Le turquoise vif (`#009E99`) ne sert qu'aux marques graphiques, jamais au texte (3,31:1). L'orange (`#B8610F`) ne sert qu'à la cote. Le rouge (`#B3261E`) ne sert qu'à un taux supérieur à 100 % et à « ÉCART ». Les fonds se limitent au gris `#F3F6F6` des lignes de bassin et au bandeau de la garde. Il n'y a **aucun** dégradé.

**Ordre des phases.** Une rampe d'une seule teinte, du clair au foncé : `#6CC3BE` Faisabilité, `#239F99` Programmation, `#0B6E6C` Projet, `#044550` Exécution. Elle est utilisée partout : filet au-dessus des colonnes de phase, tuiles de phase, graphique, points du registre.

**Grille.** Chaque feuille a des largeurs de colonne calculées en pixels pour tenir dans la largeur utile A4 : 698 px en portrait (marges 0,5 po), 1 036 à 1 055 px en paysage (marges 0,45 ou 0,35 po). Les pages d'une seule page sont en « ajuster à 1 × 1 », comme filet de sécurité. Le Registre, les Points d'attention et le Journal ont une échelle fixe, parce qu'Excel ignore les sauts manuels en mode « ajuster ».

**Ce qui change par rapport à T17** (`ref/09_excel_synthese.png`) :

| T17 | T18 |
|---|---|
| Synthèse unique très dense : indicateurs, bassins, à surveiller et deux graphiques sur une page | Une idée par page, en 5 pages de lecture |
| Bandeaux d'en-tête pleins vert foncé, grille Excel visible | En-têtes en petites capitales grises, un filet vert, pas de quadrillage |
| Valeurs écrites par le script dans 9 tableaux | Formules sur 3 tableaux de données, plus 2 tableaux à clés fixes |
| « À risque 13 » (somme de deux règles) | Un compte par règle (A 3, B 10, C 2, D 13), sans total mélangé |
| Pas de page de garde, pas d'en-tête ni de pied | Garde, en-tête, pied et « page n / N » partout |
| 5 portées et feuilles au choix | Un seul export |

---

## 4. Rien d'inventé : comment chaque chiffre est produit, et comment on le vérifie

1. Le flux écrit **seulement des données** : les lignes de `tProjets`, de `tSurveiller` (règle et n°) et de `tJournal`, la colonne « Valeur » de `tParametres` et la colonne « Valeur MIHA » de `tControle`. Il n'écrit aucun chiffre de synthèse.
2. Toutes les pages de lecture sont des **formules** sur ces tableaux, avec les règles R1 à R6 de T17 : un vide n'est jamais un 0 ; écart et taux seulement si les deux montants existent et que le budget est > 0 ; le seuil est lu dans `pSeuil`, jamais écrit en dur.
3. **Contrôle croisé** (page Méthode, `tControle`) : pour 19 indicateurs (nombre de projets, 4 sommes et 4 couvertures, écart et n, 2 taux et leurs n, 4 règles), le classeur recalcule ce que MIHA a envoyé et affiche « identique » ou « ÉCART ». La cellule nommée `pControle` résume : « Contrôle réussi : les 19 indicateurs sont identiques. » Ce résultat est repris sur la garde, sur L'essentiel, puis renvoyé au flux, qui l'écrit dans « Journal des exports ». On a donc deux implémentations qui se surveillent l'une l'autre, au lieu de deux qui pourraient diverger sans que personne le voie (c'était le risque de la synthèse en formules proposée en T17).
4. **Phrases.** Elles sont construites avec `FIXED()`, qui suit les séparateurs du poste, et jamais avec `TEXT()`, dont le code de format dépend de la langue d'Excel. Les dates sont des cellules formatées (`[$-80C]d mmmm yyyy`) ou un `CHOOSE(MONTH(…))`.
5. **Ce qui est une règle reste une règle.** La page Points d'attention écrit chaque règle avec la valeur de son paramètre et précise : « Aucune autre appréciation n'est portée. »
6. **Le budget à 0 € de 000209** apparaît sans interprétation : règle C, « Donnée à vérifier ». Il est exclu des écarts et des taux, comme le dit la note de la page Écarts.

Vérifié dans ce tour : les 19 valeurs du classeur sont égales à celles du calcul indépendant en Python (le même que celui d'App.Formulas), à savoir 38 483 768 / 57, 19 558 928 / 24, 18 159 750 / 41, 5 123 562 / 45, +5 744 718 / 12, 57,5 % / 41, 15,5 % / 45, et A 3, B 10, C 2, D 13 (`tControle`, page 16).

---

## 5. Réglages d'impression

| Feuille | Orientation | Échelle | Zone | Lignes répétées | Sauts manuels | Vue à l'ouverture |
|---|---|---|---|---|---|---|
| Garde | portrait | ajuster 1 × 1 | A1:F28 | – | – | Mise en page |
| Essentiel | portrait | ajuster 1 × 1 | A1:G36 | – | – | Mise en page |
| Phases | portrait | ajuster 1 × 1 | A1:G39 (données du graphique en I:M, masquées) | – | – | Mise en page |
| Montants | paysage | ajuster 1 × 1 | A1:K19 | – | – | Mise en page |
| Écarts | paysage | ajuster 1 × 1 | A1:K20 | – | – | Mise en page |
| Attention | paysage | 100 % | A1:J(dernière) | ligne 11 | avant la règle D (ligne 27) | Mise en page |
| Registre | paysage | 95 % | A1:O(dernière) : colonnes P à U (bassin, site, ville, pôle, suivi au, écart) hors impression | ligne 4 | avant les lignes 30, 56, 63, 88, 102 | Normale, volets figés |
| Journal | paysage | 100 % | A1:K8 | ligne 5 | – | Mise en page |
| Méthode | portrait | 100 % | A1:F67 | – | avant le contrôle (ligne 40) | Mise en page |

En-tête : à gauche « **HELORA** Projets en cours », à droite « Suivi budgétaire au jj/mm/aaaa ». Pied : à gauche « MIHA · export du jj/mm/aaaa à hh:mm », au centre le nom de la section, à droite « page &P / &N ». La garde n'a ni en-tête ni pied. Quand on imprime tout le classeur, la numérotation continue d'une feuille à l'autre : c'est le premier numéro de page « Automatique » d'Excel, et LibreOffice fait de même (vérifié : « page 2 / 16 » à « page 16 / 16 »).

**Sauts de page « propres ».** Un hôpital (ou une règle) n'est jamais coupé s'il tient sur une page. Un groupe plus haut qu'une page est coupé à la page pleine. C'est la fonction `paginer()` du générateur, et la même que celle de l'Office Script (section 10), qui mesure les hauteurs réelles avec `Range.getHeight()`.

---

## 6. Lisibilité imprimée (agent a11y-architect, WCAG 2.2 appliqué au papier et au fichier)

| Critère | Mesure | Statut |
|---|---|---|
| 1.4.3 Contraste du texte, 4,5:1 | Encre 15,08 ; vert Helora 10,65 ; Encre2 6,58 ; rouge 6,54 ; turquoise texte 5,20 ; texte sur bandeau `#D6E0E1`/`#044550` 7,9 | conforme |
| 1.4.11 Contraste des éléments graphiques, 3:1 | Teinte claire de la rampe 2,06:1 : toujours doublée par le texte de la phase et par la position (règle de « relief » de dataviz) ; turquoise 3,31:1 seulement en filet | conforme par redondance |
| 1.4.1 Pas d'information par la seule couleur | Phase = texte + colonne + teinte ; taux > 100 % = rouge + **gras** + note ; règle = lettre + libellé ; début de groupe = gras + filet | conforme |
| 1.1.1 Texte de remplacement | 10 images (marque, cotes) et le graphique ont un `descr` (posé dans le XML par `poser_alt()`). Le graphique dit qu'il double le tableau au-dessus. | conforme |
| 1.3.1 Structure | 5 tableaux nommés avec ligne d'en-tête, **aucune cellule fusionnée dans un tableau** (vérifié), en-têtes de colonne répétés à l'impression, feuilles aux noms parlants | conforme |
| 2.4.4 Liens explicites | Les liens du sommaire portent le titre de la section | conforme |
| 3.1.1 Langue | Propriété du document : fr-BE | conforme |
| Taille de texte imprimé | 9 pt au minimum dans les tableaux, 8 pt seulement pour l'en-tête et le pied | conforme |

À faire au premier essai dans Excel : « Révision > Vérifier l'accessibilité » doit afficher 0 erreur ([P7]).

---

## 7. Graphiques (dataviz)

- **Un seul graphique natif**, page Phases : barres horizontales empilées, une barre par hôpital dans l'ordre du tableau (`orientation = maxMin`), 4 séries dans la rampe ordinale. Légende en bas, parce que les 4 séries sont adjacentes. Écart blanc de 1,5 pt entre segments. Grille et axes en filet plein `#D6E0E1`, sans graduations. Pas d'étiquettes de valeur : le tableau jumeau est juste au-dessus. Les données du graphique sont liées par formules dans les colonnes I:M, masquées, avec `plotVisOnly = 0` pour que le graphique les lise quand même. Le script n'a donc **plus de `setData`** à faire.
- **Les chiffres de tête sont des tuiles** (filet de 2,25 pt au-dessus, libellé, valeur de 18 pt, base « n / N »), pas des graphiques à une barre.
- **Écartés** (anti-patterns) : un histogramme « budget et engagé par hôpital » qui comparerait des sommes de couvertures différentes (13 / 25 contre 19 / 25) ; des anneaux ; des barres de données Excel, qu'Excel dessine en dégradé sans l'extension x14.

---

## 8. Ce que le flux remplit : tableaux nommés et noms définis

| Objet | Feuille | Écrit par le flux | Colonnes calculées par le modèle |
|---|---|---|---|
| `tProjets` | Registre | Hôpital, N° (texte), Intitulé, Phase, N° FM, Début, Fin, Budget TVAC, Estimation revue TVAC, Engagé TVAC, Facturé TVAC, Bassin, Site, Ville, Pôle, Suivi au | F, Pg, Pj, E (`=IF([@Phase]="…",1,"")`, format `"●";;;`), Écart si comparable |
| `tSurveiller` | Attention | Règle (A, B, C, D), N° | Site, Intitulé, Phase, Budget, Estimation, Écart, Engagé, Facturé, Bassin (`INDEX/MATCH` sur `tProjets`, vide reste vide) |
| `tJournal` | Journal | 11 colonnes (date de l'événement, n°, site, champ, nature, avant, après, motif, fichier, auteur, justificatif) | – |
| `tParametres` | Méthode | colonne Valeur, par clé (11 clés fixes) | – |
| `tControle` | Méthode | colonne Valeur MIHA, par indicateur (19 lignes fixes) | Valeur du classeur, Écart, Résultat |
| Noms | – | – | `pExportLe`, `pAuteur`, `pSuiviAu`, `pFichierSuivi`, `pLuesLe`, `pSeuil`, `pFictives`, `pVersion`, `pControle` |

Chaque tableau du modèle a **une seule ligne vide**, qui garde les formules des colonnes calculées.

---

## 9. Flux Power Automate `MIHA_Projets_ExportExcel` : ce qui change par rapport à T17 C (CONFRONTATION §3)

| Élément | T17 | T18 (un seul export) |
|---|---|---|
| Panneau d'export dans l'appli | Portée (4 choix), cases de feuilles, livraison, bouton, état | **Un bouton « Exporter le classeur »** dans l'en-tête du module, une case « M'envoyer le lien », l'état (en cours / prêt / à vérifier / erreur / attente) et l'historique. Plus de portée, plus de feuilles. |
| Paramètres du déclencheur | Portee, PorteeLibelle, Filtres, Projets, Synthese, Ids, SuiviAu, DonneesLuesLe, Mail | **Projets**, **Surveiller** (nouveau), **Controle** (nouveau), Ids, SuiviAu, DonneesLuesLe, **Seuil** (nouveau, issu des Paramètres du module), **FichierSuivi** (nouveau), Mail. Supprimés : Portee, PorteeLibelle, Filtres, Synthese. Il faut retirer le flux de l'appli puis l'y rajouter (consigne Microsoft déjà citée en T17). |
| Calcul côté appli | `ProjSynthese()` (bassins, sites, phases, à surveiller, couverture) | `ProjSurveiller(t; gSeuil)` (règle + n°) et `ProjControle(t; gSeuil)` (table Indicateur / Valeur, 19 lignes, mêmes libellés que `tControle`). `ProjExportLignes(t)` est inchangé, avec en plus les colonnes hôpital et pôle. |
| Journal des modifications | lignes réelles des Ids | Idem, plus **Nature** et **Justificatif**, plus un second « Obtenir des éléments » filtré sur `DonneeFictive eq 1` pour compter les lignes exclues (`pFictives`, aujourd'hui 2) |
| Modèle | `MIHA_Projets_Modele_v1.xlsx` | **`MIHA_Projets_Modele_v2.xlsx`** (livré ici, vide), bibliothèque « Modèles MIHA » en lecture seule |
| Nom du fichier | `Projets_<portée>_<date>_e<ID>.xlsx` | **`Projets_HELORA_<aaaa-mm-jj_hhmm>_e<ID>.xlsx`**, dans `Exports MIHA/Exports/<aaaa>/` |
| Script | `RemplirExportProjets` : 9 tableaux en valeurs, puis `setData` des graphiques | **`RemplirClasseurProjets` v2** : 3 tableaux de données et 2 colonnes à clés ; en-têtes et pieds datés ; ajustement des lignes ; sauts de page par groupe ; zones d'impression. Il renvoie le résultat du contrôle. |
| Statut final | Prêt / Erreur | **Prêt** si `controle` commence par « Contrôle réussi », sinon **À vérifier** (le fichier est gardé pour le diagnostic et le mail n'est pas envoyé), et Erreur en cas d'échec technique |
| PDF | option P3 | option P2, sur le même fichier : 16 pages déjà réglées ([P6]) |

Étapes (Essayer / Intercepter comme en T17 §3.7) :
1. Déclencheur Power Apps (V2).
2. « Journal des exports » : créer un élément (Statut En cours, Étape « 1/6 Lecture du journal »).
3. Répondre à Power Apps (`idexport`), car le flux est asynchrone (délai de 120 s).
4. Étendue Essayer :
   - a. Lire le journal réel des Ids, puis « Sélectionner » des colonnes plates.
   - b. Compter les lignes fictives.
   - c. Copier le modèle v2 (« Obtenir le contenu du fichier » puis « Créer un fichier »).
   - d. Composer `Parametres` : `{"Export le": heure belge ISO, "Auteur de l'export": x-ms-user-name, "Suivi budgétaire au": SuiviAu, "Fichier de contrôle du dernier suivi": FichierSuivi, "Données lues dans MIHA le": DonneesLuesLe, "Seuil estimation > budget": Seuil, "Lignes fictives exclues du journal": n, "Identifiant de l'export": ID}`.
   - e. Exécuter le script v2 (5 paramètres texte).
   - f. Lire les propriétés du fichier pour obtenir le lien.
   - g. Mettre à jour « Journal des exports » : Statut, Lien, NbProjets, ControleResultat, DureeS.
   - h. Envoyer le mail facultatif, seulement si le statut est Prêt.
5. Étendue Intercepter : statut Erreur, message, suppression du fichier à moitié rempli.

Les durées restent des **estimations non mesurées** ([P20] de T17 garde sa place). Le script écrit maintenant moins de tableaux (3 au lieu de 9), mais il ajuste les lignes et mesure 15 hauteurs de groupe.

Appel dans l'appli (FR) :
```
Set(gExportDebut; Now());; Set(gExportEtat; "cours");; Set(gExportMsg; "");;
With({t: Filter(colProj; EnCours)};
  IfError(
    Set(gExport; MIHA_Projets_ExportExcel.Run(
        JSON(ProjExportLignes(t); JSONFormat.Compact); JSON(ProjSurveiller(t; gSeuil); JSONFormat.Compact);
        JSON(ProjControle(t; gSeuil); JSONFormat.Compact); ";" & Concat(t; ID & ";");
        gSuiviMax; Text(gProjLu; "yyyy-mm-ddThh:mm:ss"); gSeuil; gFichierSuivi; prj_chkMail.Value));
    Set(gExportEtat; "erreur");; Set(gExportMsg; "Le flux n'a pas pu démarrer : " & FirstError.Message)))
```

---

## 10. Office Script `RemplirClasseurProjets` v2 (à relire et à essayer sur une copie du modèle avant usage)

```ts
/** MIHA, module Projets (T18 C). Le flux copie MIHA_Projets_Modele_v2.xlsx puis appelle ce script une fois.
 *  Le script n'écrit que des données ; les pages de lecture sont des formules du modèle. */
interface Projet { hopital: string; no: string; titre: string; phase: string; fm: string | null; debut: string | null; fin: string | null;
  budget: number | null; revue: number | null; engage: number | null; facture: number | null;
  bassin: string; site: string; ville: string | null; pole: string | null; suivi: string | null; }
interface Surv { regle: string; no: string; }
interface Ligne { evt: string | null; no: string; site: string; champ: string; nature: string | null; avant: string; apres: string;
  motif: string; fichier: string; auteur: string; justificatif: string | null; }
interface Indic { Indicateur: string; Valeur: number; }
type Cellule = string | number | boolean;

const SITES = ["CHJ", "CHL", "CHN", "CHT", "KEN", "CON", "CHW", "LNI", "HEL"];
const PHASES = ["Faisabilité", "Programmation", "Projet", "Exécution"];
const REGLES = ["A", "B", "C", "D"];

function main(workbook: ExcelScript.Workbook, projets: string, surveiller: string, journal: string,
              parametres: string, controle: string): string {
  const serie = (s: string | null): Cellule => {                       // date ISO -> numéro de série Excel (vraie date)
    if (!s) return "";
    const t = Date.parse(s.length === 10 ? s + "T00:00:00Z" : s + "Z");  // le flux envoie l'heure belge sans fuseau
    return (t - Date.UTC(1899, 11, 30)) / 86400000;
  };
  const val = (x: number | null): Cellule => (x === null || x === undefined) ? "" : x;   // vide reste vide, 0 reste 0
  const rang = (liste: string[], v: string): number => { const i = liste.indexOf(v); return i < 0 ? 99 : i; };
  const P: Projet[] = JSON.parse(projets);
  const S: Surv[] = JSON.parse(surveiller);
  const J: Ligne[] = JSON.parse(journal);
  const K: { [cle: string]: Cellule } = JSON.parse(parametres);
  const C: Indic[] = JSON.parse(controle);

  P.sort((a, b) => rang(SITES, a.site) - rang(SITES, b.site) || rang(PHASES, a.phase) - rang(PHASES, b.phase) || a.no.localeCompare(b.no));
  S.sort((a, b) => rang(REGLES, a.regle) - rang(REGLES, b.regle));     // tri stable : l'ordre de MIHA dans une règle est gardé

  remplir(workbook, "tProjets", P.map(p => [p.hopital, p.no, p.titre, p.phase, null, null, null, null, p.fm ?? "", serie(p.debut),
    serie(p.fin), val(p.budget), val(p.revue), val(p.engage), val(p.facture), p.bassin, p.site, p.ville ?? "", p.pole ?? "",
    serie(p.suivi), null]));
  remplir(workbook, "tSurveiller", S.map(s => [s.regle, s.no, null, null, null, null, null, null, null, null, null]));
  remplir(workbook, "tJournal", J.length
    ? J.map(j => [serie(j.evt), j.no, j.site, j.champ, j.nature ?? "", j.avant, j.apres, j.motif, j.fichier, j.auteur, j.justificatif ?? ""])
    : [["Aucune modification réelle enregistrée à ce jour.", "", "", "", "", "", "", "", "", "", ""]]);

  const k2: { [cle: string]: Cellule } = {};
  for (const cle of Object.keys(K)) {
    k2[cle] = (cle === "Export le" || cle === "Suivi budgétaire au") ? serie(String(K[cle])) : K[cle];
  }
  ecrireParCle(workbook, "tParametres", "Clé", "Valeur", k2);
  const c2: { [cle: string]: Cellule } = {};
  for (const x of C) { c2[x.Indicateur] = x.Valeur; }
  ecrireParCle(workbook, "tControle", "Indicateur", "Valeur MIHA", c2);
  workbook.getApplication().calculate(ExcelScript.CalculationType.full);

  // en-têtes et pieds datés (la section et « page &P / &N » sont déjà dans le modèle)
  const iso = (x: Cellule): string => String(x ?? "");
  const jma = (s: string): string => s.length >= 10 ? `${s.substring(8, 10)}/${s.substring(5, 7)}/${s.substring(0, 4)}` : "";
  const hf = '&"Calibri,Regular"&8&K4A6166';
  const exp = iso(K["Export le"]);
  for (const ws of workbook.getWorksheets()) {
    if (ws.getName() === "Garde") continue;
    const h = ws.getPageLayout().getHeadersFooters().getDefaultForAllPages();
    h.setRightHeader(`${hf}Suivi budgétaire au ${jma(iso(K["Suivi budgétaire au"]))}`);
    h.setLeftFooter(`${hf}MIHA · export du ${jma(exp)} à ${exp.substring(11, 16)}`);
  }
  paginer(workbook, "Registre", "tProjets", "Hôpital", "O", 0.95);
  paginer(workbook, "Attention", "tSurveiller", "Règle", "J", 1);
  const tj = workbook.getTable("tJournal");
  workbook.getWorksheet("Journal").getPageLayout().setPrintArea(`A1:K${tj.getRange().getRowIndex() + tj.getRowCount() + 3}`);

  return JSON.stringify({ projets: P.length, surveiller: S.length, journal: J.length,
                          controle: workbook.getNamedItem("pControle").getRange().getText() });
}

/** Remplit un tableau du modèle (une seule ligne vide) ; null = garder la formule de la colonne calculée du modèle. */
function remplir(workbook: ExcelScript.Workbook, nom: string, lignes: (Cellule | null)[][]) {
  const t = workbook.getTable(nom);
  if (!t) throw new Error(`Tableau ${nom} absent du modèle`);
  const corps = t.getRangeBetweenHeaderAndTotal();
  if (corps.getRowCount() !== 1) throw new Error(`${nom} : le modèle doit avoir une seule ligne`);
  const modele = corps.getFormulas()[0] as string[];
  const source = lignes.length ? lignes : [modele.map((): Cellule | null => null)];
  const L: Cellule[][] = source.map(l => l.map((v, j) => v === null ? modele[j] : v));
  corps.setValues([L[0]]);
  if (L.length > 1) t.addRows(-1, L.slice(1));
}

/** Tableaux à clés fixes : on n'écrit que la colonne de valeur ; une clé absente garde la valeur du modèle. */
function ecrireParCle(workbook: ExcelScript.Workbook, nom: string, colCle: string, colVal: string, source: { [cle: string]: Cellule }) {
  const t = workbook.getTable(nom);
  const cles = t.getColumnByName(colCle).getRangeBetweenHeaderAndTotal().getValues();
  const plage = t.getColumnByName(colVal).getRangeBetweenHeaderAndTotal();
  const avant = plage.getValues();
  plage.setValues(cles.map((c, i) => [source[String(c[0])] ?? avant[i][0]]));
}

/** Sauts de page : un groupe (hôpital, règle) n'est jamais coupé s'il tient sur une page ; sinon coupé à la page pleine. */
function paginer(workbook: ExcelScript.Workbook, feuille: string, nom: string, colGroupe: string, derniereCol: string, echelle: number) {
  const ws = workbook.getWorksheet(feuille);
  const t = workbook.getTable(nom);
  const corps = t.getRangeBetweenHeaderAndTotal();
  corps.getFormat().autofitRows();
  const entete = t.getHeaderRowRange();
  const r0 = entete.getRowIndex() + 1;                                   // première ligne de données (index 0)
  const n = corps.getRowCount();
  const cles = t.getColumnByName(colGroupe).getRangeBetweenHeaderAndTotal().getValues().map(v => String(v[0]));
  const pl = ws.getPageLayout();
  const pageH = (595.3 - pl.getTopMargin() - pl.getBottomMargin()) / echelle - 6;   // A4 paysage, en points
  const hdrH = entete.getHeight();
  let reste = pageH - ws.getRangeByIndexes(0, 0, r0 - 1, 1).getHeight() - hdrH;
  let contenu = false;
  ws.removeAllHorizontalPageBreaks();
  let i = 0;
  while (i < n) {
    let f = i;
    while (f + 1 < n && cles[f + 1] === cles[i]) f++;
    const h = ws.getRangeByIndexes(r0 + i, 0, f - i + 1, 1).getHeight();
    if (h > reste && contenu && h <= pageH - hdrH) {
      ws.addHorizontalPageBreak(ws.getRangeByIndexes(r0 + i, 0, 1, 1));
      reste = pageH - hdrH; contenu = false;
    }
    if (h <= reste) { reste -= h; }
    else {
      for (let k = i; k <= f; k++) {                                     // groupe plus haut qu'une page
        const x = ws.getRangeByIndexes(r0 + k, 0, 1, 1).getHeight();
        if (x > reste) { ws.addHorizontalPageBreak(ws.getRangeByIndexes(r0 + k, 0, 1, 1)); reste = pageH - hdrH; }
        reste -= x;
      }
    }
    contenu = true;
    i = f + 1;
  }
  pl.setPrintArea(`A1:${derniereCol}${r0 + n}`);
}
```
Noms d'API vérifiés dans la documentation Microsoft d'Office Scripts : `addHorizontalPageBreak`, `removeAllHorizontalPageBreaks`, `getPageLayout`, `setPrintArea`, `getHeadersFooters().getDefaultForAllPages()` ([Worksheet](https://learn.microsoft.com/en-us/javascript/api/office-scripts/excelscript/excelscript.worksheet), [PageLayout](https://learn.microsoft.com/en-us/javascript/api/office-scripts/excelscript/excelscript.pagelayout), [HeaderFooterGroup](https://learn.microsoft.com/en-us/javascript/api/office-scripts/excelscript/excelscript.headerfootergroup)). Je ne les ai **pas exécutés** : il n'y a pas d'Excel ici.

Un texte de données qui commencerait par « = » serait pris pour une formule par `setValues`. Aucun intitulé réel n'est dans ce cas. Si cela arrivait, `ProjExportLignes` le préfixerait d'une apostrophe.

---

## 11. Bibliothèque « Exports MIHA » : exports et justificatifs (à créer avec l'accord d'Anand)

Dossiers : `Exports/<aaaa>/` (écrit par le flux) et `Justificatifs/<aaaa>/` (déposé depuis MIHA, dans le panneau projet de l'équipe A). Le même site masterplan permet les colonnes de recherche.

| Colonne (nom interne) | Type | Obligatoire | Export | Justificatif | Rôle |
|---|---|---|---|---|---|
| Nom (FileLeafRef) | natif | oui | `Projets_HELORA_2026-12-09_1942_e12.xlsx` | nom d'origine du fichier | |
| TypeDocument | Choix : Export classeur, Export PDF, Justificatif | oui | Export classeur / Export PDF | Justificatif | sépare les deux usages ; vues |
| Projet | Recherche → « Liste des projets » (Title = n°, plus Intitulé et Site affichés) | si justificatif | – | 000021 | lien projet → fichiers (panneau projet de A) |
| LigneJournal | Recherche **multiple** → « Journal des modifications des projets » | si justificatif | – | ligne(s) justifiée(s) | « justifier un montant en plus ou en moins » |
| ChampConcerne | Choix : Budget TVAC, Estimation revue TVAC, Engagé TVAC, Facturé TVAC, Début, Fin, Phase | non | – | copié de la ligne de journal | filtre |
| Sens | Choix : En plus, En moins, Sans montant | non | – | calculé par l'appli (nouvelle − ancienne valeur) | demande d'Anand (réponse 5) |
| DateDocument | Date | non | – | date du devis, avenant, facture | |
| FichierControle | Texte | non | – | fichier de contrôle budgétaire concerné | rapprochement avec SuiviBudgetAu / SourceSuivi |
| Description | Plusieurs lignes, texte brut | non | – | motif court | |
| ExportJournal | Recherche → « Journal des exports » (ID) | si export | n° de l'export | – | historique |
| SuiviAu | Date | si export | 08/12/2026 | – | |
| VersionModele | Texte | si export | MIHA_Projets_Modele_v2 | – | |
| ControleResultat | Texte | si export | « Contrôle réussi : … » | – | |
| Conservation | Choix : 12 mois, Permanent | oui | 12 mois (à décider) | Permanent | purge : flux planifié ou étiquette de rétention |
| Créé, Créé par, Modifié | natifs | – | utilisateur (connexions de l'appelant) | encodeur | traçabilité |

Vues :
- « Exports » : TypeDocument = Export*, triés par Créé, du plus récent au plus ancien.
- « Justificatifs par projet » : groupés par Projet.
- « Justificatifs à rattacher » : LigneJournal vide.

Droits, sans permission unique par élément :
- dossier Exports : ajout pour les trois publics du module (le flux tourne avec la connexion de l'utilisateur) ;
- dossier Justificatifs : collaboration pour le suivi budgétaire, lecture pour les directions ;
- bibliothèque « Modèles MIHA » : lecture seule.

Délégation : le filtre `Projet/Id eq x` est délégable. La recherche multiple LigneJournal ne l'est pas : on filtre d'abord par Projet (quelques fichiers).

## 12. Liste « Journal des exports » (à créer avec l'accord d'Anand)

| Colonne | Type | Exemple | Changement par rapport à T17 |
|---|---|---|---|
| Title | Texte | `Projets_HELORA_2026-12-09_1942_e12.xlsx` | |
| Statut | Choix : En cours, Prêt, À vérifier, Erreur | Prêt | **À vérifier** ajouté (contrôle en écart) |
| Etape | Texte | « 5/6 Remplissage du classeur » | |
| Lien | Lien hypertexte | lien vers l'élément de la bibliothèque | |
| Fichier | Recherche → « Exports MIHA » | | nouveau |
| NbProjets | Nombre | 119 | |
| SuiviAu | Date | 08/12/2026 | |
| DonneesLuesLe | Date et heure | | |
| Seuil | Nombre (pourcentage) | 10 % | nouveau |
| LignesJournal, LignesFictivesExclues | Nombre | 0 ; 2 | nouveau |
| ControleResultat | Texte | « Contrôle réussi : les 19 indicateurs sont identiques. » | nouveau |
| VersionModele | Texte | MIHA_Projets_Modele_v2 | |
| Methode | Choix : script, lignes | script | |
| DureeS | Nombre | (mesurée) | |
| Message | Plusieurs lignes | message d'erreur | |
| AuteurEmail | Texte | `x-ms-user-email` | |
| PDF | Lien hypertexte | (si [P6]) | nouveau, facultatif |
| ~~Portee, PorteeLibelle, Filtres~~ | | | **supprimées** (un seul export) |

Historique dans l'appli, inchangé : les 10 derniers éléments de l'utilisateur, avec un filtre texte et un tri par ID délégables.

---

## 13. Propositions

| Id | Prio | Proposition | Critère d'acceptation vérifiable | Coût | Risque |
|---|---|---|---|---|---|
| [P1] | P1 | Export unique : le classeur « Projets en cours », 9 feuilles A4 avec garde, une orientation par feuille | Ouvert dans Excel bureau et Excel en ligne sans message de réparation. « Fichier > Imprimer > Imprimer tout le classeur » donne 16 pages avec les orientations de la section 5, « page n / 16 », et aucun « ### ». | M (fait en maquette) | Hauteurs de ligne et sauts calculés ici avec LibreOffice (Carlito) : un écart de quelques points est possible dans Excel ; le script refait la pagination avec les hauteurs réelles |
| [P2] | P1 | Modèle v2 en formules ; le flux n'écrit que des données ; contrôle MIHA contre classeur | Sur l'export réel : page Méthode « Contrôle réussi : les 19 indicateurs sont identiques » ; Budget 38 483 768 € · 57 / 119 ; écart +5 744 718 € sur 12. Dans une copie, modifier un budget de `tProjets` : le contrôle passe à « 1 écart(s) » et le statut à « À vérifier ». | S (fait) | Deux implémentations des règles : c'est voulu, puisque l'écart est détecté et bloque la diffusion |
| [P3] | P1 | Office Script `RemplirClasseurProjets` v2 (section 10) | Avec les JSON de cette maquette, le fichier produit a 119 lignes dans `tProjets` et 28 dans `tSurveiller`, des sauts avant les mêmes hôpitaux, et la date du suivi dans l'en-tête de chaque page. Le script renvoie `{"projets":119,…}`. | M | Office Scripts désactivé dans le tenant (repli T17 : méthode A, plus lente) ; API non exécutée ici |
| [P4] | P1 | Flux simplifié (section 9) et panneau d'export réduit à un bouton | L'appli n'a plus de choix de portée. Le flux a 9 paramètres. Un export « Prêt » apparaît dans l'historique avec ControleResultat. | S | Il faut retirer le flux de l'appli puis l'y rajouter après le changement de paramètres |
| [P5] | P1 | Bibliothèque « Exports MIHA » (exports et justificatifs) et liste « Journal des exports » (sections 11 et 12) | Un justificatif déposé depuis le panneau projet apparaît dans la vue « Justificatifs par projet » et dans la colonne Justificatif du Journal du classeur suivant | S | Création SharePoint : accord d'Anand ; rétention à décider |
| [P6] | P2 | PDF du même classeur par le même flux (OneDrive « Convertir le fichier », sur une copie) | Le PDF a 16 pages, identiques au classeur imprimé | S | « 1 seul export » : Anand décide si un PDF à côté du classeur reste « un » export |
| [P7] | P2 | Vérification d'accessibilité Excel au premier essai | « Vérifier l'accessibilité » : 0 erreur ; le graphique et les images annoncent leur texte de remplacement | S | Les avertissements sur les cellules fusionnées (paragraphes de texte, hors tableaux) peuvent rester : ils sont voulus |
| [P8] | P2 | Tour 2 : le n° du registre et des points d'attention ouvre la vue projet de l'équipe A (`HYPERLINK` vers l'appli avec `?projet=000021`, base dans `tParametres`) | Un clic sur 000021 dans Excel ouvre MIHA sur la vue projet 000021 | S | Adresse de l'appli à confirmer ; le lien profond doit être lu par `Param("projet")` |
| [P9] | P3 | Tour 2 : page « Dates renseignées » (37 débuts, 32 fins) d'après le planning retenu avec l'équipe B, sans rien inventer | 37 lignes, 82 projets « sans dates » comptés, aucune barre déduite | M | Dépend du diagnostic du Gantt par B |

---

## 14. Vérifications faites dans ce tour, et limites

- `recalc.py` (LibreOffice, locale fr) : classeur rempli, 1 328 formules, **0 erreur** ; modèle vide, 495 formules, 0 erreur.
- Structure vérifiée par script : 5 tableaux, en-têtes égaux aux noms de colonnes, **aucune fusion dans un tableau**, 9 noms définis, zones d'impression, lignes répétées et sauts de page conformes à la section 5, textes de remplacement présents dans les 9 dessins.
- PDF par `soffice --headless --convert-to pdf` (profil fr-FR) : 16 pages A4, **chaque page regardée** (`pages/`). Corrigé en route :
  - dates en « ### » sur la garde ;
  - Jolimont coupé sur 3 lignes ;
  - N° FM longs de Kennedy qui débordaient sur les dates ;
  - séparateurs anglais dans les phrases calculées ;
  - collision des en-têtes « sur » ;
  - lien bleu souligné du sommaire, remplacé par `HYPERLINK()`.
- **Non vérifié** : le rendu dans Excel lui-même (police Calibri réelle, hauteur automatique des lignes, vue « Mise en page ») et l'exécution du flux et de l'Office Script. Ce sont les premiers essais de [P1] à [P3].
- Les séparateurs affichés dépendent du poste Windows : le PDF montre le format fr-FR (« 38 483 768 € ») ; un poste fr-BE peut afficher « 38.483.768 € ». Le fichier ne fige aucun séparateur.

## 15. Questions pour Anand

1. **Registre** : un hôpital ne doit jamais être coupé, ce qui donne 6 pages, dont Tubize seul sur une page (7 projets). Préférez-vous un registre continu, en 4 pages, où un hôpital peut passer d'une page à l'autre ?
2. **Rétention** : faut-il purger les exports après 12 mois et garder les justificatifs sans limite ?
3. **PDF** : un PDF à côté du classeur, produit par le même bouton, est-il souhaité ([P6]) ?
4. **Justificatifs** : qui peut en déposer ? Le suivi budgétaire seulement, ou aussi les directions ?
5. **Garde** : le nom de la personne qui lance l'export doit-il y figurer (aujourd'hui : « Export : date, par <nom> ») ?

## 16. Fichiers livrés (`rounds/T18/C/`)

| Fichier | Contenu |
|---|---|
| `PROPOSITION.md` | ce document |
| `Projets_HELORA_modele.xlsx` | le classeur rempli avec les données réelles (119 projets, 28 lignes de points d'attention, journal : 0 ligne réelle, 2 fictives exclues) |
| `Projets_HELORA_modele.pdf` | son impression complète, 16 pages A4 |
| `MIHA_Projets_Modele_v2.xlsx` / `.pdf` | le modèle vide que copie le flux (une ligne vide par tableau) |
| `pages/Projets_HELORA_modele_p-01.png` … `p-16.png`, `pages/planche_16_pages.png` | une image par page, et la planche |
| `pages/modele_vide/` | les 10 pages du modèle vide |
| `gen_classeur.py` | générateur (`--vide` pour le modèle) |
| `gen_marque.py`, `img/` | sigle, mot-symbole et cote en PNG ×4 |
| `rendu.py` | recalcul en locale fr, PDF, PNG |
