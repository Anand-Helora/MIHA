# T21 — Avis de la Haute direction, tour 2 (`AVIS_DIRECTION_2.md`)

10 décembre 2026. Même lecteur qu'au tour 1 : un directeur qui ouvre le module entre deux réunions.
Lu : `X/ARBITRAGE_1.md`, `A/PROPOSITION.md` (§2 et §3), les 21 maquettes `A/v2_*.png`, `B/PROPOSITION.md` et les 17 maquettes
`B/v2_*.png`, toutes regardées. Pour un point précis : `A/t21_a.py` (l. 545 à 563, règle de l’orange). Rien n'est inventé : chaque
nombre cité est lu sur une maquette v2. Ce document est court. Il ne contient que ce qui reste à faire, par ordre de priorité.

---

## 1. Test des 10 secondes sur les v2

| Maquettes | Ce que je retiens | Ce qui gêne encore |
|---|---|---|
| `v2_a1`, `v2_a1b` Pilotage | En haut du panneau : A 3, B 10, C 2, D 13 ; puis 38,48 M€ (57/119) et un écart net de +5,74 M€. La décision vient bien en premier. | Le panneau compte environ 25 lignes de texte, contre 20 au tour 1. Le sous-titre fait environ 150 caractères. Kennedy (68,8 %) et Constantinople (92,1 %) sont en orange : on croit que ce taux est l'alerte (D23). |
| `v2_a2`, `v2_a7` Jolimont, Kennedy | Projets groupés par phase, crans et mot | Intitulés coupés vers 30 caractères (« Phase suppl : agrandissement… », entier au tour 1). « non renseigné non renseigné » côte à côte sur la plupart des lignes (D26). |
| `v2_a2b` à `v2_a2e` Points A, B, C, D | On voit chez qui (B : Jolimont 5, Lobbes 1, Nivelles 2, Kennedy 2) et pourquoi (écart par projet). La remarque D4 est réglée. | La colonne de droite du tableau reste « Engagé / budget », sans rapport avec B. En C et en D, deux colonnes « non renseigné » et « non calculable » sur 12 lignes (D27). |
| `v2_a3` à `v2_a3e` Vue projet | Vue plus légère ; l'écran d'origine est dit (« Planning · projet 000210 ») et une seule ligne est marquée. | Sous le titre « Planning », le bouton d'export reste visible, alors que l'écran Planning n'en a pas (D30). |
| `v2_a4`, `v2_a4b`, `v2_a5` à `v2_a5c` | Formulaire en ordre (nature d'abord) ; export et dépôt honnêtes, sans « flux » | Rien de bloquant. |
| `v2_a6`, `v2_a6b` Lecture, erreur | Aucun chiffre pendant la lecture ni en erreur | Pendant la lecture, les « … » de Tubize, Kennedy et Constantinople sont **en orange** : un signal s'affiche avant que les données soient lues (D23). |
| `v2_1` à `v2_8` Planning | « Fin dépassée 3 · à vérifier », 82 « non dessinés », bandeau allégé, liste des hôpitaux juste | Le sous-titre long parle de suivi budgétaire sur un écran sans montant (D24). Le fil dit « Tous les hôpitaux » quand le pilotage dit « Total HELORA » (D28). « n.c. » répété cinq fois dans `v2_7` (D29). |
| `v2_9` à `v2_12` Atlas | Bulles, couverture ; point B trié par écart | Montant **compact** (000138 « 398 k€ ») quand le pilotage écrit **en euros entiers** (« 398 000 € ») ; « 9 sites » quand le pilotage dit « 9 hôpitaux et entités » (D25, D28). |
| `v2_13` à `v2_17` File | « aucun des quatre montants renseigné » : le mur de « non renseigné » est parti ; onglets « A · Engagé > budget » et « C · Donnée à vérifier » | Écart écrit sans pourcentage (« écart +2 925 300 € »), alors que le pilotage écrit « +2 925 300 € · +19 502,0 % » (D25). |

## 2. Suivi des remarques du tour 1

| # | État | La réponse tient-elle ? |
|---|---|---|
| D1 Décision en tête | fait | Oui. Mais le panneau s'est alourdi ailleurs (D22). |
| D2 Phrases de méthode | en partie | Il reste trois endroits de méthode (en-tête des points, en-tête des montants, pied de deux lignes) et une légende de deux lignes sous le tableau (D22). |
| D3 Rouge à 100 % | en partie | Le seuil en dur a disparu (bien). Mais l'orange colore le **taux agrégé**, qui n'est pas en cause, et la légende ne dit pas qu'il dépend de la colonne choisie : Jolimont, qui a 5 projets au point B, reste neutre. L'orange apparaît aussi pendant la lecture (D23). |
| D4 Point ouvert | fait pour la liste | Oui pour la liste. La colonne du tableau ne suit pas le point (D27). |
| D5 « Groupe HELORA » | fait | Oui pour HEL. La portée reste nommée de deux façons selon la table (D28). |
| D6 Ordre des phases | remplacée (arbitrage 4) | Les deux tables sont maintenant cohérentes. À Jolimont, l'Exécution reste sous la ligne de flottaison : la question reste ouverte pour Anand. |
| D7 Un montant, un format | **non fait entre les tables** | Le désaccord s'est inversé : A est passé aux euros entiers dans ses listes, B est passé au compact « comme le pilotage » (D25). |
| D8 Noms de la File | en grande partie | Oui pour les onglets. Le lien « écart net » vers l'onglet Écarts est reporté au lot suivant : accepté. |
| D9 File pour tous | fait | Oui. |
| D10 Haut commun | fait | Oui (pas d'export dans les vues de B, par l'arbitrage 11). |
| D11 Date du suivi | fait | Oui, mais la phrase est trop longue (D24). |
| D12 Vue ouverte depuis B | fait | Oui ; reste un détail (D30). |
| D13 Export | fait | Oui. |
| D14, D15, D16, D17, D20, D21 | faits | Oui. |
| D18 Mur de « non renseigné » | fait dans la File | Pas fait dans les listes du pilotage, où il est apparu (D26). |
| D19 Note des écarts | fait dans la File | La File n'a plus de pourcentage, le pilotage en a un (D25). |

---

## 3. Ce qui reste à faire, par ordre de priorité

### D25 — Un même montant de projet s'écrit encore de trois façons (suite de D7)
- **Écran et zone** : listes du pilotage (`v2_a2`, `v2_a2b`, `v2_a2c`), liste de l'atlas (`v2_9`, `v2_10`, `v2_11`), notes de la File
  (`v2_14`, `v2_16`).
- **Ce qui gêne** :
  - 000138 s'écrit « 398 000 € » au pilotage et « 398 k€ » dans l'atlas.
  - L'écart de 000180 s'écrit « +2 925 300 € · +19 502,0 % » au pilotage, « +2,93 M€ » dans l'atlas et « écart +2 925 300 € » dans la
    File.
  - L'écart de 000199 s'écrit « +90 502 € · +3,9 % » au pilotage et « engagé − budget : +90 502 € » dans la File.
- **Pourquoi** : c'est le critère « mêmes nombres, mêmes mots ». L'arbitrage 3 demande une seule fonction de montant pour tous les
  écrans. En réunion, trois écritures d'un même projet font croire à trois chiffres.
- **Proposition** : une règle, écrite une fois par A. **Montant d'un projet : euros entiers** (`ProjMontant`), partout, atlas compris.
  **Agrégat : M€ ou k€ avec n/N** (`ProjCourt`). **Écart d'un projet** : une seule fonction de A (par exemple `ProjEcartTexte(p)`),
  employée par la liste du pilotage, la note de la File et la liste de l'atlas. Avec ou sans pourcentage, c'est à trancher avec
  l'expert finance (F4 demandait le pourcentage dans la liste du point B), mais ce sera le même partout.
- **Priorité** : important (point 1 du tour 3). **Table** : A (fonction), B (atlas, File).

### D23 — L'orange colore un taux qui n'est pas en cause (suite de D3)
- **Écran et zone** : tableau des hôpitaux, colonne comparée et sa jauge ; légende sous le tableau (`v2_a1`, `v2_a6`).
- **Ce qui gêne** :
  - Kennedy 68,8 % et Constantinople 92,1 % sont en orange, Nivelles 64,1 % est neutre. L'orange vient d'un seul projet au point A
    dans chacun de ces hôpitaux, pas du taux (`t21_a.py` l. 559).
  - La légende « point A (engagé) ou B (écart) » ne dit pas que la couleur dépend de la colonne choisie. Jolimont, qui a 5 projets au
    point B (`v2_a2c`), reste neutre.
  - Pendant la lecture (`v2_a6`), trois « … » sont déjà orange.
- **Pourquoi** : un directeur lit « Kennedy, 68,8 %, en alerte », ce qui est faux : c'est un projet de Kennedy qui est en cause. Un
  signal affiché avant la lecture contredit la règle « rien hors de l'état prêt ».
- **Proposition** : taux et jauge **neutres**. Le signal devient une **lettre et un nombre** à droite du nom de l'hôpital
  (« A 1 »), selon la même règle (`ProjRegle`, seuil lu), avec la même couleur que les lettres du panneau. Rien n'est affiché hors de
  l'état prêt. La légende devient « A 1 : un projet au point A ». Cela respecte l'arbitrage 6 (la couleur suit la règle paramétrée)
  sans l'attacher à un chiffre qu'elle ne qualifie pas.
- **Priorité** : important (point 2 du tour 3). **Table** : A.

### D22 et D24 — Le pilotage est redevenu dense (suite de D2 et D11)
- **Écran et zone** : panneau Total HELORA (`v2_a1`) ; sous-titre des quatre écrans (72, 102) ; légende sous le tableau.
- **Ce qui gêne** :
  - Panneau : environ 25 lignes de texte, contre 20 au tour 1. Trois endroits de méthode : « seuils lus dans… », « les quatre sommes
    portent sur des projets différents (n/N) : ne pas les soustraire », et le pied de deux lignes. S'y ajoutent « 62 projets en cours
    sans budget TVAC », qui répète 57/119, et une légende de deux lignes sous le tableau.
  - Sous-titre, sur les quatre écrans : « … suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 ·
    aucune mise à jour dans MIHA ». Sur le planning, cette phrase parle de montants que l'écran n'affiche pas.
- **Pourquoi** : « un peu dense » est le premier reproche d'Anand. Les bases des taux (arbitrage 9) sont utiles et restent ; c'est le
  reste qui doit céder la place.
- **Proposition** (dans le cadre de l'arbitrage) :
  1. Une seule ligne de méthode au pied, qui fusionne les deux : « Sommes des seuls montants renseignés, sur des projets différents
     (n/N) : ne pas les soustraire · rapports si les deux montants existent et budget > 0 € ».
  2. Retirer « 62 projets en cours sans budget TVAC » (déjà dit par 57/119, et listé dans la File).
  3. Légende du tableau en une ligne (avec D23 : « A 1 : un projet au point A · M€ arrondis, montant exact au survol »).
  4. Sous-titre court, la même fonction sur les quatre écrans : « dernier suivi le 08/12/2026 · 70/119 suivis ». Le détail (69, plus
     ancien 1, aucun 49, mises à jour dans MIHA) passe dans l'info-bulle (`ProjFraicheurAide`) et dans le nom accessible. Il reste au
     pied du panneau et dans la vue projet.
- **Priorité** : important (point 3 du tour 3). **Table** : A (`ProjFraicheur`, panneau), B (emploi).

### D26 — Listes du pilotage : intitulés coupés et « non renseigné » en double (suite de D18)
- **Écran et zone** : listes d'un hôpital ou d'un point (`v2_a2`, `v2_a2c`, `v2_a7`) ; colonne Intitulé.
- **Ce qui gêne** : l'intitulé est coupé vers 30 caractères (« Salles CORO : étude de … », « Extension urgences - E… »). Les euros
  entiers et la nouvelle colonne « Engagé / budget » ont pris sa place. « non renseigné non renseigné » se répète sur la plupart des
  lignes de Jolimont et de Kennedy.
- **Pourquoi** : un directeur reconnaît un projet par son nom, pas par son numéro. La File de B a déjà réglé le même mur.
- **Proposition** : retirer de la liste d'un hôpital la colonne « Engagé / budget » par projet (elle est dans la vue projet). Si
  Budget et Engagé sont tous deux vides, écrire une seule mention sur les deux colonnes, « budget et engagé non renseignés », comme
  la File. But : au moins 45 caractères d'intitulé lisibles.
- **Priorité** : important. **Table** : A.

### D27 — Point ouvert : la colonne du tableau ne suit pas le point (suite de D4)
- **Écran et zone** : tableau des hôpitaux en mode point (`v2_a2c`, `v2_a2d`, `v2_a2e`).
- **Ce qui gêne** :
  - Point B : la colonne reste « Engagé / budget » (Jolimont 3,2 %).
  - Points C et D : les colonnes Budget et Engagé / budget ne disent que « non renseigné » et « non calculable », sur 12 lignes en D.
- **Pourquoi** : la colonne principale ne montre rien d'utile pour le point ouvert, et le mur de mots revient.
- **Proposition** : en mode point, la colonne comparée suit le point : A, engagé / budget ; B, écart (le mode « écart » existe déjà).
  En C et en D, seule la colonne du nombre de projets du point reste ; les deux autres sont masquées.
- **Priorité** : important. **Table** : A.

### D28 — Une même portée a deux noms (suite de D5)
- **Écran et zone** : fil d'Ariane et titre du panneau de l'atlas (« Tous les hôpitaux ») contre le fil et le panneau du pilotage
  (« Total HELORA ») ; sous-titre de l'atlas « 9 sites » contre « 9 hôpitaux et entités ».
- **Proposition** : « Total HELORA » dans les fils et les titres de B quand aucun filtre n'est posé. « Tous les hôpitaux » peut rester
  comme choix de la liste déroulante. Atlas : « 9 hôpitaux et entités ».
- **Priorité** : confort. **Table** : B.

### D29 — « n.c. » au lieu de « non calculé »
- **Écran et zone** : onglets de phase et de la File chez B (`v2_7`, `v2_17`).
- **Proposition** : « non calculé » partout, comme le demande l'arbitrage 6. Dans les onglets trop étroits, un tiret, avec « non
  calculé » dans le nom accessible et dans la phrase d'aide qui est déjà affichée.
- **Priorité** : confort. **Table** : B.

### D30 — Détails de parcours
- Sous un titre « Planning · projet 000210 » (`v2_a3c`, `v2_a3e`), masquer le bouton d'export pour être cohérent avec l'écran
  d'origine (arbitrage 11). Table A.
- « Estimations sans budget comparable : 12 … Voir la file » mène à « Budget à encoder : 62 projets, dont 11 avec une estimation ». Le
  12e (000209, budget 0 €) est au point C. Ajouter à la définition de l'onglet : « le 12e, à 0 €, est au point C ». Table B.
- **Priorité** : confort.

---

## 4. Les 3 points à régler au tour 3

1. **D25 — Une seule écriture par montant entre les tables** : euros entiers pour un projet partout (atlas compris), M€ ou k€ avec n/N
   pour un agrégat, et une seule fonction pour l'écart d'un projet (pourcentage ou non : à trancher une fois, avec l'expert finance).
   Tables A et B.
2. **D23 — Signal par hôpital** : une lettre et un nombre (« A 1 ») à côté du nom, taux et jauge neutres, rien pendant la lecture.
   Table A.
3. **D22 et D24 — Densité** : sous-titre court sur les quatre écrans (détail au survol), une seule ligne de méthode, légende en une
   ligne, « 62 sans budget » retiré du panneau. Tables A et B.

Ensuite : D26 (intitulés lisibles), D27 (colonne du tableau en mode point), puis les remarques « confort » D28 à D30.
