# T24 — Table ronde 1 : tri des remarques d'usage du tableau de bord des locaux (10/12/2026)

Appli MIHA, écran `Scr_LocauxTB` (phase 1, collé dans Studio, non publié). Une seule équipe ECC, cinq membres. Les six
profils ont été lus en tête et sont tous présents : `agents/healthcare-reviewer.md`, `agents/a11y-architect.md`,
`agents/code-reviewer.md`, `skills/product-lens/SKILL.md`, `skills/dashboard-builder/SKILL.md`,
`skills/click-path-audit/SKILL.md`.

| Membre | Profil ECC | Regarde surtout |
|---|---|---|
| PL | `product-lens` | valeur pour l'utilisateur, ordre des priorités |
| HC | `healthcare-reviewer` | usage hospitalier, risques (amiante, RX, produits dangereux, incendie), prudence des messages |
| AX | `a11y-architect` | lisibilité, accessibilité, sombre / clair, libellés |
| DB | `dashboard-builder` + `click-path-audit` | parcours, clics, états vides |
| CR | `code-reviewer` | faisabilité Power Apps, régressions, leçons de Studio (`rounds/T23/CONSIGNE.md`) |

**Entrées lues.** `CONSIGNE_TR.md`, `CONSIGNE.md` ; les trois rapports : `chef_service.md` (CS), `responsable_site.md`
(RS), `bim_support.md` (BIM) ; les 18 captures, ouvertes une à une ; le code F1 : `Scr_LocauxTB.yaml`, `Scr_Pole.yaml`,
`Scr_Coupe.yaml`, section T23 de `App.Formulas.fr.pfx` ; les générateurs `t23_a.py`, `t23_b.py` et `tools/t23_phase1.py`.
Pour vérifier certains points, j'ai aussi lu `v10/screens/Scr_Etage.yaml`, `v10/screens/Scr_Garde.yaml`,
`docs/FLUX_RECALCUL_BU.md`, `rounds/DECISIONS.md` et `rounds/T21/CONSIGNE.md`. Arrivés en cours de table ronde : les
décisions d'Anand ajoutées en fin de `CONSIGNE_TR.md` et `rounds/T24/ENQUETE_CON_382.md`.

**Renvois.** « CS 2 » désigne le point 2 de la partie « Ce qui me dérange » du chef de service (même principe pour RS et
BIM). « T » renvoie à une tâche, « M » à « Ce qui manque ». Les numéros de ligne renvoient à
`rounds/T23/F1/screens/Scr_LocauxTB.yaml`, sauf mention d'un autre fichier.

**Conventions du tableau.**
- **Gravité.**
  - Bloquant : à régler avant la publication (chiffre de risque ou compte qui se lit de travers, contradiction visible
    sans explication).
  - Gênant : ralentit ou fait douter, mais on peut contourner.
  - Confort.
- **Faisable sans toucher au rendu.**
  - Oui : on change du texte, une formule ou l'action d'un contrôle existant.
  - Partiel : une partie est faisable, ou le texte risque d'être coupé (largeur fixe, sans retour à la ligne, à essayer
    dans Studio), ou il faut ajouter un contrôle.
  - Non : il faut une liste SharePoint, un flux, recoller un écran commun ou changer le rendu.
- **Coût.**
  - S : quelques propriétés dans un générateur.
  - M : plusieurs contrôles ou fonctions, ou un écran commun.
  - L : liste SharePoint, flux ou refonte.

**Faits nouveaux pris en compte** (CONSIGNE_TR) :
- la division par zéro est close ;
- `Scr_Etage` compte les fiches « Existe = Non » ;
- liste SharePoint, historique, export Excel et modification du flux sont à faire plus tard, ou sont des questions à
  Anand ;
- `Print()` et une copie de texte sont faisables.

**Décisions d'Anand (10/12, 08 h 18)**, appliquées ici. Ce ne sont plus des questions :
- les droits sur le journal et sur les seuils reviennent à Anand seul ;
- l'origine des 382 réponses de Constantinople est inconnue et reste à investiguer ; le « à confirmer » reste ;
- les fiches « test » de CHJ/A/N00 sont gardées pour l'instant et passeront en « Existe = Non » à la fin (on n'écrit
  rien) ;
- « Projet Par » = gestionnaire : concerne le module Projets, hors de cette table ronde.

**Enquête du 10/12, 08 h 25** (`rounds/T24/ENQUETE_CON_382.md`, lecture seule de HEL-ISE). Les 382 fiches au motif
uniforme de Constantinople sont exactement les 382 fiches créées le 09/12/2026 entre 20 h 51 et 21 h 24 :
- ID 59007 à 59388 ;
- jamais modifiées ;
- Produit dangereux « Non », RX « Non », protection incendie « 30 », amiante vide ;
- répartition : bloc A 234, P 66, T 82.

Les 1 038 autres fiches existantes de Constantinople n'ont aucune de ces valeurs. Le motif vient donc d'une création
en lot. Une seule question reste ouverte : ces valeurs viennent-elles du fichier source ou du modèle d'import ?

---

## 1. Tableau de tri

### A. Sens des chiffres de risque et des réponses « à confirmer »

| # | Remarque (dédoublonnée) | Portée par | Gravité | Vrai / faux, preuve | Faisable sans toucher au rendu | Coût | Décision proposée, raison |
|---|---|---|---|---|---|---|---|
| R1 | Dans les cases de risque, « 382 » s'affiche seul, avec « à confirmer » en dessous (produits dangereux, RX, protection incendie de Constantinople ; ligne CON au groupe). On lit « 382 locaux à risque ». | RS 2a, CS 9 | Bloquant | **Vrai.** Capture 01, ligne CON. Quand rep − u = 0, `LocRisque` produit la cellule `LocNb(u) & " à confirmer"`. `ltb_lblLieuPd` en garde le premier morceau (l. 1666). Quand RepNet = 0, `ltb_lblLieuPdC` n'affiche que « à confirmer » (l. 1691). Le nombre de réponses à confirmer passe donc à la place du nombre de Oui. Selon l'enquête du 10/12, ces 382 réponses valent toutes « Non » et viennent d'une création en lot. | Oui : texte des deux contrôles existants, couleur d'alerte déjà prévue | S | **Faire maintenant.** C'est un chiffre de risque visible dès l'arrivée. Le « à confirmer » reste (décision d'Anand). Le texte exact est à trancher en TR2 (désaccord D1). |
| R2 | « 3 sur 34 », « 1 sur 1 », « 1 sur 2 » se lisent comme une proportion de locaux (« 1 sur 1 » comme « 100 % »). Les profils demandent « 3 Oui sur 34 réponses ». | CS 2c, CS 6, RS 5 | Gênant | **Vrai.** La cellule vaut `LocNb(o) & " sur " & LocNb(rep - u)`. La seule légende est le pied, en taille 9 (« Risques : Oui sur réponses », l. 1933). L'annonce pour lecteur d'écran dit déjà « 3 Oui sur 34 réponses » (`LocRisque.Annonce`). | Partiel. Vue Risques : `ltb_lblRisqC` fait 278 px en taille 15, la forme longue tient. Cases des listes : 72 px en taille 10 sans retour à la ligne, « 3 Oui sur 34 » risque d'être coupé. | S | **Faire maintenant dans la vue Risques.** Pour les cases : plus tard, après un essai de largeur dans Studio. |
| R3 | Le mot « vide » se lit « rien à signaler ». La même chose porte deux mots : « vide » dans les cases, « non renseigné » dans le détail. | CS 2c, CS 6, RS 5 ; BIM « À garder » (« vide » distinct de 0) | Gênant | **Vrai.** Cellule « vide » ; détail « vide : aucune réponse sur… » et « non renseigné » (captures 10 et 11). Légende en pied seulement. | Partiel : oui pour la grande valeur de la vue Risques ; dans les cases (72 px), un mot plus long risque d'être coupé | S | **Faire maintenant pour la vue Risques.** Pour les cases : TR2 (désaccord D2). |
| R4 | « aucun degré » affirme qu'il n'y a pas de protection incendie. Or la Méthode dit qu'une case vide veut dire « pas de degré » ou « pas encodé ». | CS 6, RS 5 | Gênant | **Vrai.** La cellule RF vaut « aucun degré » (`LocRisque`). `LocMethode`, rubrique 7, dit le contraire. Captures 01, 07, 08 et 12. | Oui : « non encodé » tient dans 80 px | S | **Faire maintenant.** Message de sécurité inexact. |
| R5 | Dans « À corriger », produits dangereux et RX affichent 3,7 %, réponses à confirmer comprises, sans le dire. | RS 2c, BIM 4 | Gênant | **Vrai.** `LocChamps` prend `Ren: a.PdR` et `a.RxR`. 383 / 10 419 = 3,7 % (capture 03). La Méthode (rubrique 3) dit pourtant que ces réponses « y sont comptées et dites à côté » : ici, elles ne sont pas dites. | Oui pour la mention (texte ou infobulle). Partiel pour un taux hors réponses à confirmer (140 px). | S | **Faire maintenant la mention**, conforme à la Méthode. Le taux hors réponses à confirmer touche une règle de calcul : question à Anand (désaccord D3). |
| R6 | La vignette Remplissage dit « dont 764 à confirmer », les Risques disent « 382 à confirmer ». Le taux hors réponses à confirmer n'est écrit nulle part. | CS 9a, RS 2d, RS T1 | Gênant | **Vrai.** `LocRemplCouv` écrit « dont 764 réponses à confirmer » (2 champs × 382). La vignette retire le mot « réponses » par `Substitute` (l. 1098) : l'unité disparaît. | Oui pour rendre l'unité (largeur de 178 px à essayer). Partiel pour une ligne « hors réponses à confirmer » (deux lignes de 30 px). | S | **Faire maintenant : rendre l'unité.** Le taux hors réponses à confirmer va avec R5 (question à Anand). |
| R7 | Constantinople, vue Risques : « 382 Non, dont 382 à confirmer » au-dessus, « 0 / 1 420 renseignés » sous la barre. Les deux se contredisent à l'œil. | CS 9, BIM 5 | Gênant | **Vrai.** `ltb_lblRisqN` = `First(Split(ThisItem.Couv, " · "))` (l. 2168) coupe « + 382 à confirmer » (capture 11). | Partiel : couverture limitée à 150 px, détail à 420 px | S | **Faire maintenant.** La forme est à choisir en TR2. |
| R8 | Produits dangereux et RX (« 382 à confirmer ») ne s'ouvrent pas, alors que Protection incendie s'ouvre. | RS 2b, RS T4 | Gênant | **Vrai.** `ltb_btnRisq` a `DisplayMode: If(ThisItem.Oui > 0, …)` (l. 2213) et le chevron suit la même règle. Pour RF, Oui = RF = 382. | Oui. On touche les propriétés de contrôles existants : Items de `ltb_galRE`, `DisplayMode`, chevron, sous-titre et texte vide du panneau. | M | **Plus tard.** Le même aspect donne deux comportements (DB), mais le constat précisé par R10 donne déjà les blocs (A 234, P 66, T 82) et la plage d'ID. Le gain ne justifie pas un coût M cette nuit. |
| R9 | « Non » est calculé comme « renseigné moins Oui ». Si la liste de choix contient d'autres valeurs, l'écran appelle « Non » ce qui n'en est pas. | BIM 5 | Gênant | **Vrai pour le code** (`Non: rep - o`, détail « … Non » ; le flux compte « renseigné = non vide »). **Faux dans les faits pour les produits dangereux et les RX** : sur 383 réponses du groupe, 1 est « Oui » (capture 02) et les 382 de Constantinople valent « Non » (enquête du 10/12). Pour l'amiante, les 31 réponses autres que « Oui » n'ont pas été vérifiées. | — | — | **Refuser le changement.** Le libellé « Non » est exact pour les produits dangereux et les RX. Pour l'amiante : plus tard, à vérifier à la prochaine lecture de HEL-ISE. |
| R10 | Le marquage « à confirmer » tombe dès qu'une réponse de l'étage change, et le compteur baisse alors que rien n'a été confirmé. RS demande un compteur figé au constat du 10/12. | RS 2e, RS prio 3 | Gênant | **Vrai.** `Unif` est recalculé à chaque lecture, par étage (`LocCharger`). La Méthode le dit (rubrique 8). Le constat daté (point 2 de `LocCharger`) ne nomme que les blocs A, P et T. L'enquête du 10/12 donne maintenant une liste fixe : création du 09/12/2026 de 20 h 51 à 21 h 24, ID 59007 à 59388, valeurs « Non / Non / 30 », amiante vide. | Oui pour réécrire le constat en clair : date, plage d'ID, valeurs, « création en lot », sans le nom du compte (voir R32). Non pour un compteur figé calculé (il faudrait relire HEL-ISE ou passer par le flux). | S (constat) / L (compteur) | **Faire maintenant le constat en clair.** Le « à confirmer » reste (décision d'Anand). Compteur figé : plus tard. Seule question restante : les valeurs viennent-elles du fichier source ou du modèle d'import ? |
| R11 | Voir les 382 locaux, avec la valeur posée, l'auteur et la date (vue HEL-ISE filtrée). BIM : « rien pour trancher ». | BIM 5, BIM T9, RS 4 | Gênant | **Vrai pour l'écran** : le tableau ne lit que des sommes par étage. **Réglé sur le fond** par l'enquête du 10/12 (valeurs, date, plage d'ID, fiches jamais modifiées). | Le constat en clair (R10) répond sans vue nouvelle. La vue HEL-ISE reste non faisable cette nuit (modification de liste, DECISIONS G.6 ; seuil de 5 000 lignes, `docs/FLUX` l. 13). | S (via R10) | **Faire maintenant par R10.** La vue HEL-ISE filtrée : plus tard. |

### B. Cohérence entre écrans

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R12 | CHJ, bloc A, N00 : 67 locaux au tableau, 201 sur l'écran de l'étage, avec les mêmes 773 m². | CS 3, RS 1, BIM 3 (les trois profils) | Bloquant (crédibilité) | **Vrai.** Captures 08 et 16. Fait nouveau : `Scr_Etage` compte toutes les fiches. En v10, il grise les fiches « Existe? = Non » (`Scr_Etage.yaml` l. 536) et affiche `e.N` locaux. | Oui côté tableau : texte de `ltb_lblLieuxPied1` au niveau du bloc (754 px, deux lignes). Côté étage : non, il faudrait recoller un écran commun. | S | **Faire maintenant côté tableau**, avec un libellé clair, comme le recommande la consigne. L'écran de l'étage : plus tard. |
| R13 | Des fiches « test » / « TEST » (001, 001.1, 002) figurent dans l'inventaire réel. | CS 3, RS 1, BIM 3 | Gênant | **Vrai pour l'affichage** (capture 16). La valeur d'« Existe » n'a pas été vérifiée : la liste dépasse le seuil de requête. | Rien à faire dans l'appli | — | **Refuser toute action ici.** Anand a décidé : fiches gardées pour l'instant, passées en « Existe = Non » à la fin, sans rien écrire cette nuit. Pas de point « fiches d'essai » dans « Données à vérifier » (proposé par RS et BIM). |
| R14 | Services : les m² de l'index ne sont pas ceux des BU (60 116 contre 54 661 m², +5 455 m², 11 étages absents). La Méthode affirme pourtant être « la seule source des chiffres du tableau ». | CS 1, RS 9, RS T8, BIM 7 | Gênant | **Vrai.** Capture 09, `LocServicesRappro`, `LocServicesSource`. `ltb_lblOvS` (l. 3288) dit « elle est la seule source des chiffres du tableau » : c'est inexact, car Services lit l'index et Changements lit le journal. | Oui pour le texte : sous-titre de Méthode, phrase de Méthode sur l'index, en-tête « m² de l'index » daté (100 px, à essayer). Non pour des m² sur la même base (flux). | S / L | **Faire maintenant les textes.** Des m² par service calculés par le flux de nuit : question à Anand. |

### C. Navigation

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R15 | La tuile remet toujours le tableau sur « Total HELORA » : on perd son site, son bloc et son onglet. | CS 4b, RS 6, RS T12, BIM 8, BIM T12 | Gênant | **Vrai.** `pol_btnTdb.OnSelect` = `Set(gLocNav, LocNav0()); …` (`Scr_Pole.yaml` l. 320). `Scr_LocauxTB.OnVisible` garderait la place (`Coalesce(gLocNav.Site, "")`, l. 6). | Oui : on retire la remise à zéro et on adapte le libellé accessible (« tout le groupe ») | S | **Faire maintenant.** Combiné à R16, le retour depuis la coupe se fait en deux clics et retrouve la place. |
| R16 | Aucun retour au tableau depuis la coupe ni depuis l'écran de l'étage. | CS 4a, RS 6, BIM 8 ; consigne T24 (déjà connu) | Gênant | **Vrai.** Le fil de la coupe mène à `Scr_Pole` puis à `Scr_Site` (`Scr_Coupe.yaml` l. 986, 1028). L'étage mène à la coupe par « ← Jolimont » (capture 16). | Partiel. Avec R15, le chemin coupe → « Locaux » → tuile rend la place sans rien ajouter. Un bouton « Tableau de bord » sur la coupe ajoute un contrôle à un écran commun. L'écran de l'étage (v10) n'est pas dans les générateurs. | S (coupe) | **Question à Anand** pour le bouton sur la coupe, qui change le rendu. En attendant : R15. |
| R17 | Un clic sur la ligne d'un bloc ouvre la coupe et sort du tableau, alors que le clic sur un site reste dans le tableau. C'est pareil dans « À corriger ». | CS 4c, RS 6, RS T5, BIM 8 | Gênant | **Vrai.** `ltb_btnLieu`, branche « bloc » : `Navigate(Scr_Coupe…)` (l. 1855). Seul le lien « Étages » (`ltb_btnLieuEt`, l. 1872) reste dans le tableau. `ltb_btnCor`, branche « bloc » : vers la coupe (l. 2616). Les pieds le disent (l. 1933, 2624). | Oui. On échange les deux actions, le lien « Étages » devient « Coupe », on revoit les pieds et les libellés accessibles. « Ouvrir la coupe » existe déjà en tête du panneau au niveau du bloc (l. 1055). | S | **Faire maintenant.** Le même geste doit produire le même effet à tous les niveaux. |

### D. « Données à vérifier » et constats

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R18 | « Données à vérifier 20 » montre tout le groupe, même quand un site est ouvert. | CS 7, RS 7, RS T11 ; BIM « À garder » (le compte) | Gênant | **Vrai.** `ltb_galVer.Items` = `Sort(colLocDefauts, Ordre)` (l. 3354). Le compte est `CountRows(colLocDefauts)` (l. 149). | Oui (filtre et compte). Point d'attention : le point « risques-vide » n'a pas de site mais nomme CHL, CHN, CHT, CHW et KEN. | S | **Faire maintenant** : filtré au site ouvert, tout le groupe au niveau du groupe. Voir le désaccord D9. |
| R19 | Les lignes « L'écran affiche : … » décrivent l'écran au lieu des données. | CS 7, RS 7, BIM 9 | Gênant | **Vrai** (l. 3431 ; capture 05). | Oui : masquer le libellé `ltb_lblVerAff` | S | **Faire maintenant.** Les textes « Affiche » restent dans le code pour les essais. |
| R20 | Un clic sur un point mène toujours à « À corriger », même pour un point de sécurité. Les deux locaux sans BU n'apparaissent pas dans l'onglet « À corriger » de CHJ. | RS 7, BIM 6, BIM T4 | Gênant | **Vrai.** `ltb_btnVer` impose `Vue: "corriger"` (l. 3487). | Oui : un point de sécurité ouvre Risques ; un constat daté ouvre Blocs, où `ltb_lblConst` l'affiche | S | **Faire maintenant.** |
| R21 | Les constats sont écrits dans le code, sans statut ni responsable. BIM demande une liste « MIHA - Constats », RS une colonne « Qui agit ». | BIM 2, BIM prio 2, RS 7 | Gênant (BIM) | **Vrai.** Points 2, 4, 17, 18 et 19, posés dans `LocCharger` avec des dates fixes. | Non : il faut une nouvelle liste. Le texte du constat de Constantinople peut être précisé maintenant (R10). | L | **Plus tard.** Créer la liste et désigner qui agit relèvent d'Anand. Les droits sur le journal et les seuils sont à Anand seul (décision de 08 h 18). |
| R22 | Locaux sans ligne BU : ni identifiant ni accès à la fiche. | BIM 6 | Confort | **Vrai.** Le constat 4 nomme « TEST » et « Compacteur 1 ». `docs/FLUX_RECALCUL_BU.md`, l. 54, donne les identifiants 59004 et 59006. | Oui pour ajouter les identifiants au texte. Lien vers la fiche : à vérifier (la BU « 29 » est inexistante). | S | **Faire maintenant les identifiants.** Le lien : plus tard. |

### E. Services

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R23 | Onglet Services : pas de nombre de locaux, lignes non cliquables, pas de recherche, onglet seulement au niveau du site, pas de comparaison d'un service entre sites. Libellés repris tels qu'encodés. | CS 1, CS T1, CS T2, CS M | Gênant | **Vrai.** `TLocServ` = {Site, Service, M2, NbEtages}. `ltb_galServ` n'a pas de bouton. Les onglets Services n'existent qu'au niveau « site » (`LtbOnglets`). Libellés vus en capture 09. L'index a une colonne N, mais elle compte les fiches « Existe = Non » (`LocServicesSource`). Les doublons d'orthographe sont à vérifier dans les données. | Partiel. Un clic sur un service pourrait remplir `colRech`, déjà utilisée par la recherche, qui ouvre l'étage filtré. Il faut un rectangle cliquable en dernier enfant (leçon 3) et garder les lignes de l'index après lecture. | M | **Plus tard.** Ajouter des nombres sur une base que l'écran déclare différente des totaux aggrave R14. Des m² et des locaux par service calculés par le flux : question à Anand. |
| R24 | Constantinople : « Aucun service de ce site dans l'index de recherche. », sans la raison. | RS 9 | Confort | **Vrai.** Texte « absent » de `LocServicesRappro`. La raison (index calculé quand le site était codé CHM) n'apparaît qu'au point 19 de « Données à vérifier ». | Oui (texte générique daté, sans cas écrit en dur) | S | **Faire maintenant.** |
| R25 | Écart index / BU non découpé ; les 11 étages ne sont pas nommés ; les deux dates ne sont pas côte à côte. | BIM 7, BIM T3 | Confort | **Vrai.** `LocServicesRappro` ne garde que des nombres. | Partiel. La liste des étages peut aller en infobulle (S). La part due aux fiches « Existe = Non » ne peut pas être isolée : l'index ne les distingue pas. | S / — | **Plus tard.** |
| R26 | Risque de lecture tronquée si le réglage de limite de lignes est inférieur à 2 000. | BIM 7 | — | **Faux.** Le réglage est relevé à 2 000 dans Studio (`rounds/T21/CONSIGNE.md` l. 142, `PLAN_NUIT.md` l. 64). `ProjLimiteLignes = 2000` (App.Formulas, l. 400). Les contrôles `>= ProjLimiteLignes` sont présents dans `LocCharger` et `LocServicesCharger`. | — | — | **Refuser** : déjà couvert. Il faudra revérifier le réglage à chaque copie de l'appli. |
| R27 | L'onglet Services est lent. La fonction de rapprochement est appelée 6 fois. RS demande « Première lecture : environ une minute ». | BIM 13, RS 14 | Confort | **Vrai : 6 appels** dans l'écran. Mais chacun filtre des collections déjà en mémoire (colLocIdxEt, colLocBU de 402 lignes). La minute observée dans Studio n'est pas mesurée hors Studio. | Oui (variable calculée une fois), avec un risque de valeur périmée à chaque changement de site | S / M | **Plus tard**, après une mesure. Annoncer une durée non mesurée : refusé (rien d'inventé). |

### F. Sortir les chiffres

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R28 | Pas de bouton pour imprimer ni pour copier un résumé (réunion de direction). | CS 5a, CS 5b, CS prio 3, RS 4, RS 13, BIM 10, BIM M | Gênant | **Vrai.** Aucune occurrence de `Print(`, `Copy(`, `Launch(`, `Download(` ni « Export » dans `Scr_LocauxTB.yaml` (0). | Partiel : `Print()` et la copie sont faisables (fait nouveau), mais il faut un bouton de plus | S | **Question à Anand** (bouton de plus). Recommandé en premier dès son accord (désaccord D5). |
| R29 | Exporter des listes de locaux (sans surface, à confirmer) pour un prestataire. | CS 5c, RS 4, RS prio 2, BIM M | Gênant | **Vrai** : rien. Le tableau ne lit pas les locaux, seulement des sommes par étage. | Non (flux et fichier ; rien dans les fichiers Excel) | L | **Plus tard**, question à Anand. |
| R30 | Écran de l'étage : pas de colonnes de risque, pas de filtres « Oui » ni « sans surface ». Le panneau des étages à risque n'ouvre pas l'étage filtré. | CS 2a, CS 2b, CS prio 2, RS 4, BIM M | Gênant (sécurité) | **Vrai.** Capture 16 : colonnes N°, Nom, Service et m². Le filtre ne porte que sur le numéro, le nom ou le service. `ltb_btnRE` ouvre `Scr_Etage` sans filtre (l. 3634). | Non : il faudrait recoller un écran commun (v10) et changer son rendu | M / L | **Plus tard**, avec Anand (écran commun). |

### G. Textes

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R31 | Jargon visible : « flux de nuit », « Existe = Oui », « HEL-ISE », « Business Units », « ligne BU », « champs r / a », « motif uniforme », « drapeau calculé », « Hors score », « portée », « chantier », « métré », « non recalculé », « calculé à l'ouverture ». | CS 6, RS 8, BIM 9 | Gênant | **Vrai.** Vérifié dans `ltb_lblSous` (l. 41), `ltb_lblTabH4` (l. 305), `LocMethode`, `LocCharger`, `LocChantier` et `ltb_lblOvS` (l. 3288). | Oui pour la plupart. Partiel pour les en-têtes à largeur fixe (100 px pour « champs r / a »). | S / M | **Faire maintenant une passe ciblée sur les textes les plus vus** : sous-titre, en-têtes, pieds, sous-titres des panneaux. Le reste : plus tard. Voir le désaccord D6. |
| R32 | Renvois internes et prénom : « T12 », « T13, T19 C », « T19 », « règle v2 de T19 », « NoraH V2 », « décision d'Anand », « question pour Anand ». | CS 6, RS 8, BIM 9 | Gênant | **Vrai.** Points 17, 18 et 19 de `LocCharger` ; `LocMethode` rubriques 2, 4 et 8 ; `LocChangementsTexte` ; points 9 et 10. | Oui (texte, `t23_a.py`) | S | **Faire maintenant** : écrire « le BIM support » et retirer les numéros de travail. Les décisions restent celles d'Anand. |
| R33 | Codes à la place des noms : « CON · bloc T » dans « À corriger » ; code en gros dans l'onglet Sites du groupe ; « Pôle 1 » au tableau contre « Pôle hospitalier » sur la coupe. | CS 6 | Confort | **Vrai.** `ltb_lblCorLieu` (Site & " · bloc ") ; `ltb_lblLieu1` (code au niveau du site) ; `ltb_lblPanS` utilise `NomPole()` = « Pôle » & Mid(c, 3), alors que la coupe prend `colPoles.Description`. | Oui pour « À corriger » (230 px) et le pôle (`colPoles` est chargée à la garde). Partiel pour l'onglet Sites : « Constantinople » ne tient pas dans 90 px. | S | **Faire maintenant** pour « À corriger » et le pôle. L'onglet Sites : plus tard. |
| R34 | La Méthode est longue et écrite pour l'équipe. CS demande un « En bref » en tête. | CS 15, RS 8, BIM T8 | Confort | **Vrai** : 12 rubriques (`LocMethode`) ; capture 06. | Oui : une rubrique de plus en tête, tirée de phrases déjà vraies de la Méthode | S | **Faire maintenant.** |
| R35 | Onglet Changements : le message dit surtout ce qu'il ne voit pas (« NoraH V2… », « Demandes Heloise : pas encore dans le tableau »). CS propose de le masquer ou de le renommer. | CS 12, RS 3, BIM 12 | Gênant (CS) / confort | **Vrai** (capture 04 ; `LocChangementsTexte` ; `ltb_lblChgPied`, l. 3100). | Oui pour le texte. Masquer l'onglet change le rendu. | S | **Faire maintenant le texte en clair.** Masquer l'onglet : refusé (désaccord D7). |
| R36 | « Pseudo-blocs NA, TOUS : hors comptes » ne dit pas combien de locaux y sont rattachés. | BIM T5, RS 8 | Confort | **Vrai** (`ltb_lblLieuxPied1`, l. 1914). Le point 11 n'apparaît que si N > 0 : il est absent des 20 points. Le relevé T23 donne 0. | Oui (« aucun local » quand la somme vaut 0, en clair) | S | **Faire maintenant**, avec R31. |
| R37 | L'exemple de recherche « Aller à : A +1, CHN reva, CHJ/A/N00/013 » ne parle pas. | CS 6, CS T2, RS 8 | Confort | **Vrai.** Même `HintText` sur 11 écrans v10 et sur le tableau. | Oui techniquement, mais incohérent si un seul écran change | S | **Plus tard** : harmoniser tous les écrans. |
| R38 | Bouton de thème : « Vert sombre » en clair, « Thème clair » en sombre. | CS 6, RS 8 | Confort | **Vrai** (captures 01 et 14). Même libellé sur 16 écrans v10 (charte commune). | Non sans recoller 16 écrans | M | **Refuser ici.** Question à Anand s'il veut harmoniser partout. |
| R39 | « Relire » au tableau, « Actualiser » sur l'étage ; « lecture en 982 ms » sur l'étage. | CS 6, CS 11, RS 8, RS T10 | Confort | **Vrai.** Le module Projets dit déjà « Relire » (6 écrans) ; `Scr_Etage` et `Scr_Projets` disent « Actualiser ». La durée est affichée par `Scr_Etage` (v10, capture 16). | Oui pour le tableau (S), mais l'appli mélange déjà les deux mots ; `Scr_Etage` est hors T23 | S | **Plus tard** : harmoniser toute l'appli. |

### H. Lisibilité

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R40 | Textes trop petits : 61 libellés en taille 9 et 27 en taille 10, alors que la charte fixe 11 au minimum. Le gris italique est difficile à lire, surtout en sombre. Les pieds sont chargés (trois paragraphes sous les blocs de Jolimont). | CS 14, RS 10, RS T14, BIM 10 | Gênant | **Vrai pour la taille** : `grep "Size: =9"` = 61, `"Size: =10"` = 27 ; DECISIONS §C.3 « 11 (minimum) ». Pieds : capture 07. **Faux pour le contraste** : Encre 2 sur Surface donne 7,47:1 en sombre (#A3B8BA sur #15272A) et 6,58:1 en clair (#4A6166 sur #FFFFFF), au-dessus de 4,5:1. Le problème est la taille et l'italique, pas la couleur. | Non : hauteurs fixes de 16 à 20 px, c'est un changement de rendu. Raccourcir les pieds : oui (avec R31). | M / L | **Question à Anand** : appliquer §C.3, c'est changer le rendu. Raccourcir les pieds : avec R31. |

### I. Fraîcheur et flux

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R41 | Le tableau donne une date, pas le résultat du flux (locaux lus, répartis, sans BU, durée, statut). Pas de bouton « Recalculer ». La marge de 30 min est provisoire. | BIM 1, BIM prio 1, BIM M | Gênant (BIM) | **Vrai.** Le tableau lit seulement « Totaux calculés le » (`LocCalcEtat` : jamais, manque, relire, écart, ok). `docs/FLUX` prévoit en étape 6 un contrôle avec e-mail à Anand ; reste à vérifier qu'il est construit. | Non (liste ou colonnes, flux) | L | **Question à Anand** pour le contrôle publié et « Recalculer ». La marge de 30 min est un seuil : Anand seul la fixe (décision de 08 h 18), après mesure de la durée du flux. |
| R42 | La tuile n'affiche la date qu'après une première ouverture du tableau. | BIM 11, BIM T1 | Confort | **Vrai.** `LocTuile` renvoie "" tant que `gLocEtat <> "pret"`. Le commentaire de `t23_b.py` (l. 219) annonçait une lecture de colBU « de la garde » qui n'est pas faite. colBU, c'est la liste BU entière, chargée par `Scr_Garde` (l. 13). | Oui : un repli de `LocTuile` sur colBU, sans nouvelle lecture. Les colonnes de colBU sont à vérifier dans Studio. | S | **Faire maintenant**, sous réserve de l'essai. |
| R43 | La règle « une fiche corrigée aujourd'hui sera comptée au calcul suivant » n'est que dans la Méthode. La date de l'index n'apparaît qu'en pied de Services. | CS 11, CS T11 | Confort | **Vrai** : `LocMethode` rubrique 1 ; `ltb_lblServPied`. | Partiel : le sous-titre fait 960 px sans retour à la ligne | S | **Faire maintenant par R34** (« En bref ») et par R14 (en-tête daté). Le sous-titre : TR2. |

### J. Suivi dans le temps

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R44 | Historique quotidien par site et par bloc, écarts depuis hier, 7 jours et 30 jours, objectif. | RS 3, RS prio 3, RS M, CS T13 | Gênant (RS) | **Vrai** : absent. Le flux réécrit les mêmes colonnes chaque nuit (Méthode, rubrique 1). | Non (nouvelle liste et flux) | L | **Question à Anand.** |
| R45 | Nombre de fiches HEL-ISE modifiées depuis le calcul, toutes sources confondues. | BIM 12 | Confort | **Vrai** : absent. HEL-ISE compte environ 57 400 lignes (seuil de 5 000, `docs/FLUX` l. 13). | Non : il faudrait indexer la colonne « Modifié » (modification de liste) | M | **Question à Anand.** |
| R46 | Les demandes Heloise apparaissent sur l'étage mais pas dans le tableau. | RS 3, RS T6 | Confort | **Vrai.** Capture 16 (« Demande Heloise 0011 (V2) ») ; `ltb_lblChgPied`. | Non pour l'instant (lecture à ajouter, volume inconnu) | M | **Plus tard.** |

### K. Responsables, périmètre, référentiel

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R47 | Le tableau ne dit jamais qui corrige une fiche fausse ni qui contacter (responsable de site, conseiller en prévention). | CS 2d, CS 8, CS T6, RS 7, BIM M | Gênant | **Vrai** : rien sur le tableau. Les noms sont dans la Carte d'identité de la coupe (Responsable de site, Prévention, BIM : `Scr_Coupe.yaml` l. 765, lecture `LookUp('Liste des sites')`). | Partiel : une ligne de texte de plus ; les colonnes de `colSites` sont à vérifier | M | **Question à Anand** (qui corrige quoi : organisation, droits). Ensuite plus tard. |
| R48 | Le responsable de site veut marquer « hors périmètre » ou « à inventorier ». L'écart entre 24 sites structurés et 103 sites actifs n'est pas expliqué. | RS 12, RS T7, BIM M | Confort | **Vrai** : `LocPerimetre` ; points 9 et 10 (« question pour Anand »). | Non pour la colonne. La liste des sites actifs absents des BU se calcule, mais demande une ligne de plus. | M | **Question à Anand** (colonne et droits). La liste des absents : plus tard. |
| R49 | Codes de bloc sans nom (A, Add, AdG, CH…). | CS 13, RS 11 | Confort | **Vrai.** L'appli ne lit aucune colonne de nom de bloc (`BlocsDe` et colBU : pôle, site, bloc, étage). | Non | — | **Question à Anand** : existe-t-il un nom usuel des blocs quelque part ? |

### L. Coupe, comparaison, mise en page

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R50 | La coupe ouverte depuis le tableau ne montre rien du tableau : panneau générique, aucune teinte, blocs sans local pareils aux autres. | RS 13 | Confort | **Vrai** (capture 17 ; la capture 15 montre le panneau du bloc). | Non (rendu ; calque métier, DECISIONS §H.2) | M / L | **Plus tard.** |
| R51 | Les blocs se comparent mal : pas de tri par colonne, pas de ligne de total, pas de % de locaux mesurés. | RS 11, RS T5 | Confort | **Vrai** : `LocBlocs` trie par bloc. Les totaux du site sont dans les vignettes en tête, pas sous la liste. | Partiel (en-têtes cliquables) ; non pour la ligne de total (rendu) | M | **Plus tard.** |
| R52 | Une marque « complet » distinguerait « 756 m² » de « 828 m² connus ». | RS 5 | Confort | **Vrai mais déjà distingué** : « connus » quand il manque des surfaces, plus la fraction 80 / 80 (capture 08). | — | — | **Refuser** : déjà dit. |
| R53 | Le groupe montre deux fois les mêmes colonnes (liste de gauche et onglet Sites). | CS 16 | Confort | **Vrai** (capture 01). | Non (mise en page) | M | **Refuser pour l'instant** ; à revoir avec Anand. |

### M. Divers et constats de l'équipe

| # | Remarque | Portée par | Gravité | Vrai / faux, preuve | Faisable | Coût | Décision |
|---|---|---|---|---|---|---|---|
| R54 | Le menu latéral n'a pas d'entrée active sur le tableau. | BIM 14 | Confort | **Vrai** : phase 1, `tdblocaux` est retiré de `MenuMetiers` (`tools/t23_phase1.py`). | Non (14 écrans à recoller) | M | **Plus tard** : phase 2 du rail. |
| R55 | Bandeau rouge « division par zéro » sur Constantinople. | CS 10, RS 14, BIM 6 | Bloquant | **Vrai, cause trouvée** (fait nouveau). Le correctif `Max(ThisItem.Mx, 1)` est présent dans F1 (l. 2573, 2846, 2860) et dans `t23_b.py` (l. 776, 825). | — | — | **Clos.** À recoller ; on n'en débat plus. |
| R56 | La Méthode affiche deux fois « Mise en garde ». | Équipe (CR) | Confort | **Vrai.** `LocMethode` a déjà une rubrique 12 « Mise en garde » = `LocAvertRisques`, et `ltb_lblMet` ajoute encore « Mise en garde » & `LocAvertRisques` (l. 3496). | Oui | S | **Faire maintenant.** |

---

## 2. Avis par membre

### product-lens (PL)
- **Pour qui, quelle douleur.** Chaque profil bute d'abord sur sa propre question :
  - chef de service : « mes m², mes risques » ;
  - responsable de site : « des chiffres qui se tiennent, que je peux sortir » ;
  - BIM support : « le flux a-t-il bien tourné ? ».

  Le tableau répond bien au niveau du site. Il déçoit dès qu'on descend au service ou au local, ou qu'on veut sortir
  les chiffres.
- **Ce qui compte vraiment cette nuit**, sans toucher au rendu :
  1. aucun chiffre de risque qui se lise de travers (R1, R4, R7), et le constat de Constantinople dit en clair d'où
     viennent les 382 réponses (R10, R11, enquête du 10/12) ;
  2. un même compte d'un écran à l'autre (R12, R5, R6) ;
  3. ne plus perdre sa place (R15, R17) ;
  4. « Données à vérifier » utile au site ouvert (R18 à R20) ;
  5. moins de jargon (R31, R32, R34).
- **Ce qui aurait le plus de valeur mais dépasse cette nuit** : imprimer et copier (R28, demande d'Anand nécessaire), un
  historique (R44), les m² par service sur la même base (R14, R23).
- **Anti-objectif.** Ne pas ajouter de nombres tirés de l'index (R23) tant que l'écran les déclare différents des
  totaux. Ne pas multiplier les phrases d'avertissement.
- **Mesure du succès**, à reprendre en TR2 :
  - sur CHJ A N00, le tableau explique l'écart entre 67 et 201 ;
  - aucune case CON n'affiche un nombre seul ;
  - la même valeur pour les produits dangereux du groupe dans Risques et dans « À corriger », ou la mention à côté ;
  - aller-retour tableau → coupe → tableau sans perdre le site ni l'onglet.
- **Désaccords.** D5 : imprimer et copier dès l'accord d'Anand. D1 : neutre sur le texte, mais aucun nombre seul.

### healthcare-reviewer (HC)
- **Impact sur la sécurité des patients : faible à moyen.** Le tableau ne porte ni logique clinique ni donnée de
  patient. Les noms de responsables (Carte d'identité) ne sont pas des données de santé. Le risque réel est une
  **fausse assurance** ou une **fausse alarme** sur l'amiante, les rayons X, les produits dangereux ou l'incendie.
- **À corriger avant publication :**
  - R1 : un nombre seul dans une colonne de risque, c'est une fausse alarme sur 1 420 locaux ;
  - R4 : « aucun degré » affirme une absence de protection ;
  - R7 : « 382 Non » au-dessus de « 0 renseignés » ;
  - R3 dans la vue Risques : « vide » peut se lire « rien ».
- **Ce que l'enquête du 10/12 change :**
  - R9 : le libellé « Non » est exact pour les produits dangereux et les RX ; reste à vérifier les 31 réponses amiante
    autres que « Oui ».
  - R10, R11 : les 382 réponses viennent d'une création en lot (mêmes valeurs partout, fiches jamais modifiées).
    « Rien ne dit qu'elles sont fausses ; rien ne dit qu'elles ont été relevées. » Le « à confirmer » doit donc
    rester, et c'est la décision d'Anand. Le constat doit le dire en clair.
  - Un compteur de sécurité qui baisse sans confirmation reste un risque (R10, plus tard). La plage d'ID 59007 à 59388
    permet au moins de savoir ce qui a été revu.
- **R13 (fiches d'essai).** Anand a tranché : gardées, puis passées en « Existe = Non » à la fin. Rien à faire ici.
- **Ce qu'il faut garder tel quel.** La mise en garde (« Il ne remplace ni l'inventaire amiante… »), les « Oui sur
  réponses » avec couverture, la protection incendie montrée à part. Pour le risque au niveau du local (R30), le
  tableau doit continuer à renvoyer à l'inventaire officiel et, quand Anand aura décidé (R47), au conseiller en
  prévention.
- **Refus.** Calculer un risque par service à partir de l'index : l'index n'a aucune colonne de risque.
- **Désaccords.** D1 : pas de « 0 Oui » en tête sur des réponses non confirmées ; l'enquête renforce ce point, car ces
  « Non » sont des valeurs posées en lot, pas un relevé. D2 : préférer « aucune réponse » ou
  « sans réponse » à « vide ». D3 : le taux hors réponses à confirmer est le plus prudent, mais il touche la règle :
  à Anand.
- **Verdict : à corriger** (R1, R3 vue Risques, R4, R7) avant publication.

### a11y-architect (AX)
- **Contraste mesuré : conforme AA** (7,47:1 en sombre, 6,58:1 en clair pour Encre 2). La gêne en sombre vient de la
  **taille 9** et de l'**italique**, pas de la couleur. Le tableau compte 61 libellés en taille 9 alors que la charte
  §C.3 fixe un minimum de 11 (R40). Corriger cela change le rendu : la décision revient à Anand.
- **Lecteur d'écran.** L'annonce de chaque risque dit déjà « 3 Oui sur 34 réponses » (`LocRisque.Annonce`). C'est la
  forme visuelle qui est en retard (R2). On peut réutiliser les mêmes mots à l'écran là où la place le permet (vue
  Risques).
- **Largeurs.** Tous les textes changés doivent tenir dans des largeurs fixes sans retour à la ligne : cases de 72 px,
  protection incendie 80 px, en-têtes 100 px, couverture 150 px, vignettes 178 px. Il faut un essai visuel dans
  Studio, à 1366 × 768, dans les deux thèmes, pour R1, R2, R3, R4, R6 et R7.
- **Libellés accessibles.** Ils doivent suivre chaque changement d'action :
  - R17 : « Ouvrir la coupe, bloc … choisi » devient « Voir ses étages », et le lien « Coupe » reçoit son propre
    libellé ;
  - R15 : le libellé de la tuile ne doit plus dire « tout le groupe ».
- **Plus tard.** Le libellé du bouton de thème est incohérent (« Vert sombre » / « Thème clair »), mais il est commun à
  16 écrans (R38). Les zones « Live » existent déjà (sous-titre, titre du panneau) : à garder.
- **Désaccords.** D2 : « vide » se change d'abord dans la vue Risques, puis dans les cases seulement si l'essai de
  largeur passe.

### dashboard-builder et click-path-audit (DB)
- **Les quatre questions d'un tableau de bord :**
  - Est-ce sain ? La date est là, mais pas le résultat du flux (R41).
  - Où est le goulet ? « À corriger » y répond bien.
  - Qu'est-ce qui a changé ? Mal : pas d'historique (R44, R45), et Changements ne voit que MIHA.
  - Quelle action, et qui la fait ? Absent (R47, R21).
- **Panneau en double.** L'onglet Sites du groupe répète la liste de gauche (R53). On l'accepte pour l'instant.
- **Parcours tracés** (contrôle par contrôle) :
  - CP-1 `pol_btnTdb` : `Set(gLocNav, LocNav0())` défait la place que `OnVisible` conserve. C'est une remise à zéro
    involontaire (R15).
  - CP-2 `ltb_btnLieu` : le même geste (clic sur une ligne) reste dans le tableau pour un site et en sort pour un bloc.
    Même chose pour `ltb_btnCor` (R17).
  - CP-3 `ltb_btnRisq` : `DisplayMode` dépend de Oui > 0. Les lignes « 382 à confirmer » des produits dangereux et des
    RX sont mortes, celle de la protection incendie est active (R8). L'incohérence est réelle ; elle passe en « plus
    tard » parce que le constat précisé (R10) répond à la même question.
  - CP-4 `ltb_btnVer` : `Vue: "corriger"` pour tous les points. Un point de sécurité ou un constat sans BU mène là où il
    n'est pas montré (R20).
  - CP-5 `ltb_btnRE` : on arrive sur l'étage sans le risque qui a motivé le clic (R30).
  - CP-6 Retour : étage → coupe → « Locaux » → écran des pôles → tuile (CP-1) → groupe. Quatre clics et la place perdue
    (R15, R16).
  - CP-7 `LocOuvrir` relit après 10 min et garde `gLocNav` : pas de remise à zéro. Vérifié, rien à corriger.
- **États vides.** Ils sont bien traités : « vide », « sans objet », « non calculé », « Tous les étages du bloc ont des
  locaux », jamais 0. Deux exceptions :
  - Constantinople dans Services : le message ne donne pas la raison (R24) ;
  - le journal vide de Changements parle surtout de ce qu'il ne voit pas (R35).
- **Désaccords.**
  - D4 : la tuile rouvre la dernière place du tableau (`gLocNav`), pas `gNav.Site`.
  - D7 : garder l'onglet Changements avec un texte clair.
  - D8 : voudrait le bouton de retour sur la coupe, mais accepte R15 d'abord.

### code-reviewer (CR)
- **Où se fait chaque changement « faire maintenant »** (tout tient dans les générateurs) :
  - `t23_a.py` :
    - `LocRisque` : textes des cellules (R1, R3, R4) ;
    - `LocChamps` et son annonce (R5) ;
    - `LocRemplCouv` (R6) ;
    - `LocMethode` (R14, R32, R34) ;
    - textes de `LocCharger` (R22, R32), dont le constat 2 de Constantinople réécrit d'après l'enquête : date, plage
      d'ID, valeurs, sans nom de compte (R10, R11). Le type `TLocDefaut` ne change pas : seul le texte du constat
      change ;
    - `LocChangementsTexte` (R35) ;
    - texte de `LocServicesRappro` (R24) ;
    - `LocTuile` (R42).
  - `t23_b.py` :
    - cases et vue Risques (R1, R2, R3, R7) ;
    - vignette D (R6) ;
    - `ltb_btnLieu`, `ltb_btnLieuEt`, `ltb_lblLieuEt`, `ltb_btnCor` et les pieds (R17) ;
    - `ltb_galVer`, `ltb_lblVerifier`, `ltb_btnVer`, `ltb_lblVerAff` (R18 à R20) ;
    - `ltb_lblOvS` (R14) ;
    - `ltb_lblLieuxPied1` (R12, R36) ;
    - `ltb_lblCorLieu` et `ltb_lblPanS` (R33) ;
    - `ltb_lblMet` (R56) ;
    - `pol_btnTdb` dans `ecran()` (R15).
  - R8 (`ltb_galRE`, `ltb_btnRisq`) passe en « plus tard ».
- **Pièges de régression :**
  1. `tools/t23_phase1.galerie_loc` exige un seul `AddColumns` de forme fixe dans `ltb_galLieux` et `ltb_galCor`, et
     réécrit `Loc*(ThisItem)` en `Loc*(ThisItem.Loc)`. Toute modification de ces deux galeries doit garder ces motifs.
     Sinon, l'assertion échoue (bruyamment, ce qui vaut mieux qu'un échec muet).
  2. Ne changer que les **textes** de `TLocRisque` et de `TLocChamp`, jamais leurs champs. On a déjà eu une erreur de
     type au collage (« Type d'argument non valide »).
  3. Leçons de Studio :
     - 1 : chaque propriété commence par « = » ;
     - 3 : un rectangle cliquable est le dernier enfant ; ne concerne que R23 et le bouton de la coupe, tous deux reportés ;
     - 7 : `ltb_galRE.Items` reste un seul `Filter` ;
     - 6 : pas de nouvelle variable de contexte lue sans être posée sur l'écran.
  4. Toucher `Scr_Pole` (R15) oblige à recoller cet écran. `Scr_Etage` n'est dans aucun générateur T23.
  5. R42 : vérifier dans Studio que colBU ramène bien « Totaux calculés le » et « Locaux existants » quand seule
     `LocTuile` les lit. C'est une collection chargée à la garde, avec sélection explicite des colonnes.
  6. R18 : le filtre au site ne doit pas cacher le point « risques-vide » (sans site, mais qui nomme cinq sites).
  7. Chaque texte allongé passe l'essai visuel d'AX.
- **Avis sur les remarques techniques :**
  - R26 est faux : la limite est vérifiée à 2 000.
  - R27 : les 6 appels travaillent en mémoire. Rien ne prouve qu'ils coûtent : on mesure avant de toucher.
  - R55 est clos.
  - R56 (« Mise en garde » en double) : constat sûr, ligne citée.
- **Désaccords.**
  - D5 : `Print()` imprime l'écran tel qu'il est rendu (rail, panneaux ouverts), sans essai à ce jour. Ajouter un bouton
    change le rendu : la décision revient à Anand.
  - D8 : le bouton de la coupe ajoute un contrôle à un écran commun aux métiers : à Anand.
  - D3 : la Méthode dit « comptées et dites à côté ». La mention suit la règle ; un autre taux change la règle.

---

## 3. Désaccords

| # | Sujet | Positions | Suite |
|---|---|---|---|
| D1 | Texte de la case « 382 » (R1) | RS : « 0 Oui · 382 à conf. ». HC : pas de « 0 Oui » en tête sur des réponses non confirmées (fausse assurance) ; « à confirmer » en tête, « 382 réponses » dessous. L'enquête renforce HC : ces « Non » sont des valeurs d'un import, et le « à confirmer » reste (Anand). AX : doit tenir en 72 px, couleur d'alerte déjà prévue. PL : peu importe la forme, pourvu qu'aucun nombre seul ne se lise comme un compte de risques. | TR2 tranche. |
| D2 | Le mot « vide » (R3) | CS : « pas de réponse ». RS : « non renseigné » partout. BIM tient au principe « vide » distinct de 0 (le mot lui va). HC : « aucune réponse » ou « sans réponse ». AX : vue Risques d'abord, cases seulement si l'essai de largeur passe. | TR2 tranche (mot et périmètre). |
| D3 | Réponses à confirmer dans « À corriger » et dans la vignette (R5, R6) | BIM : la mention « dont 382 à confirmer » suffit. RS : des taux hors réponses à confirmer. HC : le taux hors réponses à confirmer est le plus prudent. CR : la mention suit la Méthode ; un autre taux est une règle. PL : deux taux sur le même écran embrouillent. | La mention maintenant. Le taux : question à Anand. |
| D4 | Où rouvre la tuile (R15) | CS, BIM, DB : là où on a laissé le tableau. RS : sur le site choisi sur l'écran des pôles, ou à défaut sur le dernier vu. DB et CR : `gNav.Site` peut venir d'un autre métier ou d'une ancienne visite ; garder `gLocNav` ne surprend personne. | TR2 tranche ; l'équipe penche pour `gLocNav`. |
| D5 | Imprimer et copier (R28) | PL et DB : à faire maintenant, c'est l'usage le plus probable du chef de service. CR : un bouton de plus (rendu) et `Print()` pas encore essayé. HC : neutre, à condition que la mise en garde soit imprimée avec les risques. | Question à Anand, à présenter comme prioritaire. |
| D6 | Jargon (R31) | CS : plus de « HEL-ISE » ni de « Business Units » à l'écran. BIM : garder les sigles dans la Méthode et les infobulles ; « Business Units (liste des étages) ». RS : le nom clair, avec le sigle entre parenthèses la première fois. | Consensus proposé : nom clair à l'écran, sigle une fois, technique dans la Méthode. Textes exacts en TR2. |
| D7 | Onglet Changements (R35) | CS : le masquer. BIM et RS : le garder (message honnête, base d'un futur suivi). DB : garder un onglet qui dit ce qu'il voit. | Texte maintenant ; masquage refusé. |
| D8 | Retour depuis la coupe (R16) | PL et DB : un bouton tout de suite. CR : R15 rend la place en deux clics sans toucher au rendu ; le bouton touche un écran commun. | R15 maintenant ; le bouton : question à Anand. |
| D9 | « Données à vérifier » filtrées (R18) | CS et RS : seulement les points du site ouvert. BIM : garder le compte de tout le groupe (dans « À garder »). | Consensus : filtré sur un site, tout le groupe au niveau du groupe. |
| D10 | Nombre de locaux par service (R23) | CS : le vouloir tout de suite. PL et HC : pas sur une base d'index qui compte les fiches « Existe = Non ». | Plus tard. Question à Anand sur un calcul par le flux. |

**Questions à Anand relevées**, pour TR2. Ne sont plus des questions, décidées le 10/12 à 08 h 18 : droits sur le
journal et les seuils, « à confirmer » de Constantinople, fiches « test ».
- import du 09/12 au soir (ID 59007 à 59388) : les valeurs « Non / Non / 30 » viennent-elles du fichier source ou du
  modèle d'import ? (R10, enquête) ;
- m² et locaux par service calculés par le flux (R14, R23) ;
- bouton de retour sur la coupe (R16) ;
- qui corriger ou contacter pour une fiche fausse (R47) ; une liste des constats, plus tard (R21) ;
- bouton imprimer / copier (R28) ;
- export (R29) ;
- application de la charte §C.3 (R40) ;
- contrôle du flux publié et bouton « Recalculer » (R41 ; la marge de 30 min est un seuil, donc décidée par Anand
  seul) ;
- historique quotidien (R44) ;
- index de la colonne « Modifié » de HEL-ISE (R45) ;
- marquage « hors périmètre » (R48) ;
- noms usuels des blocs (R49) ;
- harmonisation du bouton de thème (R38) ;
- taux hors réponses à confirmer (R5, R6).

---

## Résumé : points « faire maintenant » proposés (sans toucher au rendu)
1. R1, R7 : plus de « 382 » seul dans les cases de risque ; la couverture de Constantinople dit « à confirmer ».
2. R10, R11 : le constat de Constantinople en clair (lot du 09/12, ID 59007 à 59388, « Non / Non / 30 ») ; « à confirmer » reste.
3. R12 : le bloc dit « locaux existants », et que l'écran de l'étage liste aussi les fiches « Existe = Non ».
4. R15 : la tuile ne remet plus le tableau à zéro ; retour depuis la coupe en deux clics, à la même place.
5. R17 : un clic sur un bloc montre ses étages (Blocs, « À corriger ») ; « Coupe » devient le lien.
6. R5, R6 : « À corriger » dit « dont 382 à confirmer » ; la vignette rend l'unité « réponses » à 764.
7. R4, R2, R3 : « non encodé » au lieu d'« aucun degré » ; vue Risques : « Oui sur réponses », « aucune réponse ».
8. R18, R19, R20 : « Données à vérifier » filtrées au site, sans « L'écran affiche », clic vers le bon onglet.
9. R14, R24 : la Méthode n'est plus « seule source » ; en-tête de Services daté ; Constantinople sans service expliqué.
10. R31, R32, R35, R36 : passe de textes (jargon, renvois internes, prénom, Changements, pseudo-blocs).
11. R34, R56 : « En bref » en tête de la Méthode, sans « Mise en garde » en double ; R42 : date sur la tuile via colBU.
12. S'il reste de la place en TR2 : R33 (noms de sites, pôle), R22 (ID 59004, 59006). R8 passe en « plus tard ».
