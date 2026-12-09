# T19 — Équipe B « Tableau de bord groupe » — proposition (tour 1)

> **Version 2 (tour 2)** : voir `CONFRONTATION.md`. Faite après lecture de A (règle v2) et de C (chargement), et après les
> messages d'Anand de 21 h 02 (totaux par étage dans « Helora - Business Units ») et de 21 h 06 (CHM = Constantinople,
> CON ; 15 s puis 2 s acceptés si la voie Business Units n'est pas retenue). Les changements :
> - remplissage selon la règle v2 de A (19 champs + 2 liés), identique à `A/calcul_v2.json` : groupe 16,2 % ; « provisoire » retiré ;
> - couverture sur chaque risque, « Données à vérifier » (12 défauts), plus de nombres de lignes ;
> - « calculé le 09/12/2026 à 20:40 », « Recalculer » réservé aux administrateurs avec l'avancement de C ;
> - clic sur un bloc = ses étages, puis la coupe ou l'étage ;
> - Constantinople, CON (CHM), avec alias dans les deux sens.
>
> Les PNG `v2_*` et `maquette_B.html` sont la v2. Les PNG `B1…B11` et `maquette_B_v1.html` sont la v1 décrite ci-dessous
> (ses chiffres de remplissage, 20 champs, sont remplacés par ceux de A).

9 décembre 2026. Module Locaux de MIHA, maquette seulement (ni Power Apps, ni SharePoint, ni navigateur réel).
Données : `rounds/T19/data/locaux_agregats.json` (relevé HEL-ISE du 9/12/2026 à 20 h 40, lecture seule). Chaque chiffre
affiché est calculé dans la page à partir de ce fichier. Trois faits viennent d'un relevé antérieur, cités comme tels :
influences externes saisies pour 2 locaux (CHJ/A/N00/001 et 002, `T12/SHAREPOINT.md`), demandes Heloise « site CHJ ou
vide » et détails des demandes 0002 à 0005, 0011, 0020 (même source). Aucune autre valeur n'est saisie à la main.

Structure reprise du **pilotage par hôpital de T18** (`rounds/T18/A/gen_a.py`) : en-tête MIHA, rail, tableau à 4 colonnes à
gauche avec ligne Total, détail à droite ; clic sur une ligne = détail, Échap = retour au groupe, focus conservé.

## Livrables (dans `rounds/T19/B/`)

| Fichier | Contenu |
|---|---|
| `gen_b.py` | Générateur : lit le JSON, écrit `maquette_B.html`. |
| `maquette_B.html` | Maquette 1366 × 768 cliquable. États par l'URL : `?site=CHJ`, `&onglet=services\|remplissage\|changements`, `&risque=amiante\|pd\|rx\|rf`, `?autres`, `?methode`, `?etat=chargement`, `?erreur=heloise`, `?ecran=pole`, `?clair`. |
| `rendu_b.py` | Rendu Playwright des 17 états, détection des débordements de texte, tests souris et clavier. |
| `B1_groupe_sombre.png`, `B1b_groupe_clair.png` | Groupe sans sélection. |
| `B2_jolimont_blocs_sombre.png`, `B2b_jolimont_blocs_clair.png` | Clic sur Jolimont : ses 19 blocs (la maquette en clair demandée). |
| `B3_site_vide_buissonnets_sombre.png` | État vide : site sans local existant. |
| `B4_…services`, `B4b_tubize…`, `B4c_warquignies…` | Surface par service ; service « 0 » ; site sans surface. |
| `B5_kennedy_remplissage_sombre.png` | Remplissage d'un site, champ par champ. |
| `B6_jolimont_changements_sombre.png` | Changements d'un site. |
| `B7_risque_amiante_sombre.png`, `B7b_risque_rf_clair.png` | Clic sur un risque : blocs concernés. |
| `B8_methode_sombre.png` | Fenêtre « Méthode ». |
| `B9_chargement_sombre.png`, `B9b_heloise_non_lu_sombre.png` | Chargement ; erreur partielle (Heloise non lu). |
| `B10_point_entree_choix_du_pole.png` | Point d'entrée : tuile active sur le choix du pôle, sous-entrée du rail. |
| `B10b_nivelles_blocs_sombre.png` | Site sans aucun champ de risque : colonnes retirées. |
| `B11_clavier_kennedy_focus.png` | Test clavier : focus sur la ligne activée. |
| `preuves_rendu.json` | Registre de preuves du skill frontend-design-direction (vérifié par `check-evidence.js` : complet). |

Tous les PNG ont été regardés. Le conteneur n'a pas Segoe UI : le rendu utilise Inter, un peu plus large.

---

## 1. Profils ECC appliqués

### 1.1 Skill `frontend-design-direction` : le contrat

| Question du skill | Réponse pour cet écran |
|---|---|
| Rôle | Voir le parc de locaux du groupe en une page, puis descendre au site, au bloc, et ouvrir la coupe existante. |
| Publics et ce qu'ils lisent d'abord | Direction : le bandeau et la colonne Surface. BIM : le remplissage par rubrique et champ par champ. Techniciens : les risques et la liste des blocs. |
| Ton | Outil de bureau d'études, calme ; même grammaire que le pilotage par hôpital (une idée par zone), moins dense : 4 colonnes à gauche, 3 zones à droite, le reste dans des onglets. |
| Détail qui fait la signature | **La cote de surface** : chaque m² de bloc ou de service est dessiné comme une cote de plan (trait de 2 px, deux attaches), sa longueur proportionnelle à la surface. C'est le trait de cote de la charte (DECISIONS C.1), devenu la marque de donnée. |
| Contraintes | Power Apps canevas, 1366 × 768, palette `tools/design.py` sombre et clair, icônes trait 1,5, en-tête « +\| MIHA », fil d'Ariane à cotes, rail 56 px. |
| Action principale | Clic sur un site (tableau) ou sur un risque (panneau) ; puis clic sur un bloc. |

États (tableau du skill) :

| État | Déclencheur | Ce qui s'affiche | Action suivante | Rendu |
|---|---|---|---|---|
| Chargement | entrée dans l'écran, « Recalculer » | structure stable, noms des sites, « … », aucun total partiel | attendre | B9 (progression par lots : équipe C, tour 2) |
| Vide | site sans local existant ; site sans surface | explication + nombre de lignes « Non » | ouvrir la coupe, revenir au groupe | B3, B4c |
| Erreur | une source ne répond pas | ligne en alerte, le reste affiché | Réessayer | B9b |
| Partiel | champs peu renseignés | n/N, « aucune surface », « non renseigné », « < 0,1 % » | Méthode | B1, B2, B6 |
| Succès | sans objet : écran en lecture seule | | | |
| Droits | sans objet aujourd'hui : mêmes agrégats pour tous | | | question 6 |

Finish gate : 17 états rendus et regardés ; débordements de texte mesurés automatiquement : aucun ; `check-evidence.js` :
« Evidence record complete ».

### 1.2 Skill `dashboard-builder` : partir des questions, couper le reste

| Question d'Anand (20 h 19 – 20 h 28) | Panneau qui y répond |
|---|---|
| m² par site, par service, par département | Colonne Surface du tableau (avec n/N) ; onglet « Surface par service » d'un site ; département : dit vide, partout où on l'attendrait. |
| Fiches incomplètes : « un niveau de complètement » | Colonne Remplissage ; zone « Remplissage des fiches » par rubrique ; onglet Remplissage champ par champ. |
| Changements récents, « essentiellement par site/bloc » | Zone et onglet « Changements » : journal MIHA et Heloise, sans délai, rangés par bloc. |
| Locaux à risque | 4 lignes cliquables (Amiante, Produits dangereux, RX = Oui ; locaux RF tout degré) qui filtrent les blocs. |
| « Tout le groupe », clic pour filtrer | Groupe par défaut, clic sur un site ou un risque. |

Coupé, faute de question ou de donnée : une colonne risque par site (zéro partout sauf Jolimont : elle aurait dit « sans
risque » là où c'est « non renseigné ») ; un graphique de m² par site (le tableau le donne déjà) ; un top des services
au niveau groupe (le relevé ne donne que le top 5 par site, et additionner des top 5 ne donne pas le top du groupe) ; un
sélecteur de période (Anand : « pas de délai réglable ») ; des seuils colorés sur le remplissage (aucun seuil fixé par
Anand : la jauge reste d'une seule teinte). Chaque zone a un titre et une unité (m², locaux, lignes, demandes, %).

### 1.3 Agent `a11y-architect` (WCAG 2.2 AA)

Contrastes mesurés (formule WCAG, couleurs de `tools/design.py` et de T18) :

| Paire | Sombre | Clair |
|---|---|---|
| Encre sur Surface | 13,10:1 | 15,08:1 |
| Encre2 sur Surface / Sélection / Inactif | 7,47 / 6,05 / 6,83:1 | 6,58 / 5,83 / 5,83:1 |
| « vide » (italique) sur Surface | 5,93:1 | 5,77:1 |
| AT : cote, jauge (graphique, 3:1 exigé) | 8,38:1 | 5,20:1 |
| Alerte : icône de risque | 7,28:1 | 5,43:1 |
| Chaud : texte de l'étiquette « provisoire » | 6,63:1 | **4,42:1, refusé** → texte en Alerte 5,43:1, bordure Chaud |

- **Focus** (2.4.7, 2.4.11) : anneau 2 px Focus sur toute cible ; après un clic ou Entrée, le focus reste sur la ligne
  activée (test : 18 tabulations jusqu'à Kennedy, Entrée, focus sur KEN, B11). Échap ferme dans l'ordre : Méthode, filtre
  de risque, site.
- **Cibles** (2.5.8) : plus petite cible mesurée 788 × 30 px (ligne de bloc) ; boutons 36 px ; onglets 34 px.
- **Couleur seule** (1.4.1) : amiante = icône triangle + nombre ; RF = icône bouclier + nombre ; « provisoire » écrit ;
  tiret expliqué en pied de liste ; jauges toujours doublées de leur pourcentage.
- **Nom, rôle, valeur** (4.1.2) : lignes de site `button` + `aria-pressed` et un `aria-label` complet (« Jolimont, 4428 locaux
  existants, 54660 mètres carrés, remplissage 18,5 % ») ; « 16 sites sans local existant » `aria-expanded` ; onglets
  `role=tab` + `aria-selected` ; fil d'Ariane `aria-current=page` ; rail : sous-entrée « Tableau de bord des locaux »
  `aria-current=page`.
- **Messages d'état** (4.1.3) : panneau de droite `aria-live=polite` ; filtre de risque `role=status` ; Heloise non lu
  `role=alert` ; « Méthode » `role=dialog`.
- **Arbre lu par un lecteur d'écran (groupe)** : « Tableau de bord des locaux, titre 1 » → « Le groupe en bref » (6 chiffres
  avec leur libellé) → « Locaux par site » : en-têtes, « Pôle hospitalier », 7 boutons de site, « 16 sites sans local
  existant, réduit », Total → panneau : « Groupe HELORA », « Remplissage des fiches », 4 boutons de risque, 2 lignes de
  changements.

### 1.4 Références dataviz (`/tmp/skills/dataviz/references`)

- **Forme** (`choosing-a-form.md`) : bandeau = rangée de stat tiles sans sparkline (aucune série temporelle) ; remplissage
  = *meter list* (un nom, une jauge, un chiffre par rubrique) ; m² par bloc et par service = barres horizontales d'une
  seule teinte, dessinées en cote ; plus de 7 sites ou blocs = un tableau, pas des couleurs.
- **« Autres »** : la queue des services (103 à Jolimont, 65,4 % de la surface) est repliée en une ligne de texte, pas en
  barre : sa barre écraserait les 5 autres.
- **Couleur** : une teinte (AT) pour toutes les mesures ; Alerte réservée aux réponses « Oui » à risque, toujours avec icône
  (`palette.md`, statut jamais seul) ; le texte ne prend jamais la couleur de la donnée (le nombre d'amiante est écrit en
  Encre à côté de l'icône).
- **Chiffres** : `tabular-nums` dans les colonnes seulement ; chiffres proportionnels dans le bandeau ; un seul nombre au bout
  d'une cote ; un 0 jamais montré quand le champ n'est pas renseigné.
- **Interaction** (`interaction.md`) : un seul filtre (site ou risque) qui porte sur tout le panneau ; aucune valeur
  réservée au survol (tout est écrit ou dans l'`aria-label`).

---

## 2. L'écran

### 2.1 En-tête, rail, point d'entrée
- Fil d'Ariane : « Locaux › Tableau de bord › Jolimont ». Recherche « Aller à » et bascule de thème inchangées.
- **Choix du pôle** (B10) : la tuile en pointillés « Tableau de bord · En préparation » de `Scr_Pole` (contrôles
  `pol_rectTdb`, `pol_imgTdb`, `pol_lblTdb`, `pol_rectTdbPrep`, `pol_lblTdbPrep`, `tools/miha.py`) devient un bouton actif :
  « Tableau de bord · tout le groupe · 10 029 locaux existants dans 7 sites ».
- **Rail** : sous-entrée de 40 px sous l'icône Locaux, icône « pilotage » de `design.py`. La barre turquoise marque la page
  en cours ; l'icône Locaux garde la couleur du métier en cours.

### 2.2 Titre, Méthode, Recalculer
« Tout le groupe · locaux existants de HEL-ISE · calculé au chargement le 09/12/2026 à 20:40 ». « Recalculer » relit les
sources (« à jour, calculés au chargement »). « Méthode » ouvre les définitions (B8) au lieu de les répéter dans l'écran.

### 2.3 Bandeau du groupe (toujours au niveau groupe, même quand un site est ouvert)

| Locaux existants | Surface renseignée | Remplissage des fiches | Réponses Oui à risque | Locaux RF | Changements |
|---|---|---|---|---|---|
| 10 029 sur 57 244 lignes | 112 541 m², 7 248/10 029 | 15,5 % provisoire | 5 (amiante, produits, RX) | 69, tout degré | 0 MIHA · 24 Heloise V2 |

« Réponses Oui » et non « locaux » : un local peut cumuler amiante, produits et RX ; le relevé ne dit pas s'ils se
recouvrent, donc on n'additionne pas en locaux.

### 2.4 Tableau des sites (gauche, 4 colonnes)

| Site | Lignes | Locaux existants | Blocs | Surface | n/N | Remplissage (provisoire) |
|---|---|---|---|---|---|---|
| Jolimont (CHJ) | 19 952 | 4 428 | 19 | 54 660 m² | 3 624/4 428 | 18,5 % |
| Nivelles (CHN) | 7 200 | 1 436 | 8 | 16 877 m² | 1 269/1 436 | 17,7 % |
| CHM | 3 300 | 1 028 | 3 | aucune surface | 0/1 028 | 0,0 % |
| Lobbes (CHL) | 4 800 | 1 009 | 7 | 14 977 m² | 988/1 009 | 19,6 % |
| Kennedy (KEN) | 892 | 892 | 5 | 20 515 m² | 891/892 | 20,9 % |
| Warquignies (CHW) | 3 500 | 719 | 4 | aucune surface | 0/719 | 0,0 % |
| Tubize (CHT) | 1 400 | 517 | 1 | 5 512 m² | 476/517 | 18,8 % |
| **Total HELORA** (23 sites dans HEL-ISE) | 57 244 | **10 029** | 47 | **112 541 m²** | 7 248/10 029 | **15,5 %** |

- Tri par nombre de locaux existants. Les 7 sites sont tous du Pôle hospitalier ; le groupe de pôle est un intertitre sans
  chiffres (il répéterait le total).
- **16 sites sans local existant** (pôles 2 à 5, 16 200 lignes « Non ») : une ligne repliée ; dépliée, ils sont rangés par
  pôle, avec leur nombre de lignes. Clic = état vide (2.7).
- Sous le tableau : « Nom du Département est vide sur les 10 029 locaux existants : la surface se lit par site, par bloc
  et par service, pas encore par département. »
- La surface vient de la somme par bloc des locaux existants ; n/N = locaux existants qui ont une surface.
- Noms : ceux connus dans le dépôt (T17, T12, T13). Les codes sans nom connu (CHA, VIS…) s'affichent en code ; l'écran réel
  lit la Liste des sites.

### 2.5 Panneau de droite, groupe (B1)
1. **Remplissage des fiches**, par rubrique (jauges) : Identité 53,7 %, Usage 0,4 %, Dimensions 24,4 %, Technique
   < 0,1 %, Sécurité 0,2 %, Influences externes < 0,1 %. Étiquette « définition provisoire ».
2. **Locaux à risque**, 4 lignes cliquables : Amiante = Oui 3 (Jolimont, blocs A 1, D 2) ; Produits dangereux = Oui 1
   (Jolimont) ; RX = Oui 1 (Jolimont) ; Locaux RF 69 (Jolimont, blocs A 37, D 31, PKG 1, degrés 30, 60, 90, 120). Phrase
   d'honnêteté : « Ces quatre champs ne sont renseignés qu'à Jolimont. Ailleurs, aucun Oui veut dire non renseigné, pas
   sans risque. »
3. **Changements** : Journal MIHA 0 ligne ; Demandes Heloise (V2) 24, d'avril 2024 à décembre 2026, site CHJ ou vide,
   14 locaux détaillés.

### 2.6 Panneau de droite, un site (B2) : 4 chiffres et 4 onglets
- Chiffres : locaux existants (sur n lignes), surface (n/N), remplissage, à risque (RF et nombre de Oui, ou « non
  renseigné »).
- **Blocs** (par défaut) : par ordre alphabétique, comme la coupe. Colonnes : bloc, locaux existants, surface en cote,
  locaux RF, amiante Oui, chevron. Les deux colonnes de risque disparaissent quand le champ n'est renseigné sur aucun local
  du site (Nivelles, Kennedy… B10b) ; le pied de liste le dit. Un tiret = aucun Oui parmi les fiches renseignées.
- **Surface par service** : « Par département : non calculable » en tête ; 5 plus grands services en cotes, libellés tels
  quels ; la queue en une ligne (« 103 autres services · 65,4 % de la surface · 35 746 m² ») ; locaux sans surface comptés
  (804 à Jolimont). Tubize : toute la surface sous un service « 0 », signalé.
- **Remplissage** : une ligne par rubrique, jauge, % et le nombre de fiches renseignées pour chaque champ ; champs liés à
  part ; champs non comptés.
- **Changements** : les deux sources du site, puis « Par bloc, le plus récent d'abord ».
- Clic sur un risque du groupe : le site s'ouvre, liste filtrée (Amiante : blocs A et D ; RF : A, D, PKG), filtre
  retirable (B7, B7b).

### 2.7 Clic sur un bloc : la coupe existante
`OnSelect` de la ligne de bloc (même forme que `Scr_Site`, `tools/miha.py:543`) :
`Set(gNav, Patch(gNav, {Metier: "locaux", Pole: ThisItem.Pole, Site: ThisItem.Site, SiteId: LookUp(colSites, Nom = ThisItem.Site, ID), Bloc: ThisItem.Bloc, Etage: "", Local: ""})); Navigate(Scr_Coupe, ScreenTransition.None)`.
La coupe s'ouvre avec la tour du bloc choisie, ses étages à droite (maquette T13). Deux cas réels sans coupe, marqués
« hors coupe » et sans chevron : **PKG** à Jolimont (1 local, absent des 23 blocs de Helora - Business Units) et tout
**CHM** (absent de Business Units).

### 2.8 Site sans local existant (B3)
« Aucun local existant aux Buissonnets. Les 2 200 lignes de ce site sont toutes Existe ? = Non : ce sont des lignes
préparées, pas des locaux. » Actions : « Ouvrir la coupe du site », « Revenir au groupe ». Rappel : 16 sites dans ce cas.

---

## 3. Remplissage : définition provisoire de B (l'équipe A la remplace au tour 2)

Proposition de départ d'Anand appliquée littéralement, en ne gardant que ce que le relevé permet de calculer exactement :

- Population : locaux Existe ? = Oui. Poids égal par champ.
- **20 champs comptés** : Identité (Nom du local, Service, Département), Usage (Type de local, Type de sol), Dimensions
  (Surface, Périmètre, Hauteur sous plafond, Personnes, Lits, Fauteuils), Technique (Climatisé), Sécurité (Protection
  incendie, Protection électrique, Amiante, Produits dangereux, RX, Contrôlé, Surveillé), Influences externes (au moins
  une influence saisie : oui/non).
- **Non comptés** : BU (toujours rempli), Code (vide partout), Titre HAP (propre à Kennedy), Projet (un lien, pas une
  donnée du local), Extraction et Pulsion (booléens : faux = non ou non renseigné, indiscernables).
- **Champs liés** (groupe d'extraction si Extraction = oui, groupe de pulsion si Pulsion = oui) : montrés à part, hors du %.
  Raison : le relevé donne des totaux par champ, pas le croisement « coché ET groupe renseigné » ; Jolimont a 10 groupes
  de pulsion pour 9 cases cochées, la règle « seulement quand ils s'appliquent » ne peut donc pas être calculée exactement
  ici. Kennedy : Extraction cochée sur 892 locaux, groupe d'extraction sur 0.
- Formule : remplissage = Σ fiches renseignées des 20 champs / (locaux existants × 20). Groupe : 31 057 / 200 580 = 15,5 %.

Résultats par rubrique (même calcul) :

| Site | Identité | Usage | Dimensions | Technique | Sécurité | Influences | Total |
|---|---|---|---|---|---|---|---|
| CHJ | 66,7 % | 0,8 % | 27,4 % | 0,1 % | 0,5 % | < 0,1 % | 18,5 % |
| CHN | 58,9 % | < 0,1 % | 29,5 % | 0,0 % | 0,0 % | 0,0 % | 17,7 % |
| CHL | 65,4 % | 0,0 % | 32,6 % | 0,0 % | 0,0 % | 0,0 % | 19,6 % |
| KEN | 66,7 % | 0,0 % | 36,2 % | 0,0 % | 0,0 % | 0,0 % | 20,9 % |
| CHT | 63,8 % | 0,0 % | 30,7 % | 0,0 % | 0,0 % | 0,0 % | 18,8 % |
| CHM, CHW | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Groupe | 53,7 % | 0,4 % | 24,4 % | < 0,1 % | 0,2 % | < 0,1 % | 15,5 % |

Dans la maquette, la définition tient dans un seul tableau JS (`RUB`, `gen_b.py`) : la remplacer par celle de A change
tous les panneaux d'un coup.

## 4. Défauts de données que l'écran dit (au lieu de les cacher)

| Défaut | Où l'écran le dit |
|---|---|
| Nom du Département vide sur les 10 029 locaux | sous le tableau, en tête de « Surface par service », dans Méthode |
| CHW (719) et CHM (1 028) : aucune surface, aucun service, seul BU rempli | « aucune surface » en italique, 0/N ; onglet Services vide expliqué (B4c) |
| Services hétérogènes : « circulation », « zone technique », « Vide ventilé », casse variable ; Tubize : un service « 0 » | sous les cotes de services |
| Risques renseignés seulement à Jolimont (amiante 35 fiches, incendie 69, produits et RX 3) | phrase sous les risques ; « non renseigné » au lieu de 0 ailleurs ; colonnes retirées |
| CHM absent de la Liste des sites et de Business Units | « hors Liste des sites » ; blocs « hors coupe » |
| PKG (Jolimont) absent de Business Units | « hors coupe » sur la ligne |
| Heloise : seules les demandes 0002 à 0005, 0011, 0020 ont un détail par local | ligne Heloise du panneau groupe |
| Amiante = Oui sur 4 lignes, dont 3 existantes ; 1 ligne avec Existe ? vide | Méthode (périmètre) |

## 5. Ce que la maquette ne sait pas, et le dit

- Répartition par bloc des **demandes Heloise** et bloc du local « Produits dangereux » et du local « RX » : absents du
  relevé du 9/12. Les deux endroits portent l'étiquette « maquette » (B6, clic sur Produits dangereux). L'écran réel les
  calcule au chargement à partir du n° de local (`Room_Number`, `Title`).
- **Remplissage par bloc** : non relevé ; l'onglet Blocs ne l'affiche donc pas. Même calcul possible au chargement si
  l'équipe C le chiffre.
- Écran réel d'un risque : la liste des locaux concernés (n°, nom, bloc, étage), chacun ouvrant sa fiche. La maquette
  s'arrête aux blocs, faute de n° dans le relevé.

## 6. Mise en œuvre Power Apps (esquisse, à confirmer avec C)

- Un écran `Scr_TdbLocaux` ; en-tête et rail communs (fonctions `entete`, `rail` de `tools/miha_t12.py`).
- Galeries : `tdb_galSites` (7 sites + ligne repliée), `tdb_galBlocs`, `tdb_galServices`, `tdb_galRub` ; bandeau en 6 paires
  de libellés. **Estimation** : 60 à 75 contrôles, sous le budget de 80 (DECISIONS E).
- La cote se dessine avec 3 rectangles par ligne (trait + 2 attaches, largeur `ThisItem.m2 / Max(...) * 250`), pas avec un
  SVG par ligne : pas d'encodage d'URL à chaque rendu.
- Les agrégats viennent d'une seule collection calculée au chargement (`colTdbSites`, `colTdbBlocs`, `colTdbServices`) ; la
  voie (lots de 2 000, Graph, index) est celle que l'équipe C retiendra. L'écran ne lit rien d'autre.
- Thème : toutes les couleurs par `gPal.*` ; la variante clair de l'étiquette « provisoire » demande une couleur de texte
  Alerte (pas Chaud).

## 7. Propositions

| Id | Proposition | Priorité | Critère d'acceptation | Coût | Risque |
|---|---|---|---|---|---|
| [P1] | Écran `Scr_TdbLocaux` sur la structure du pilotage T18 : bandeau, tableau des sites 4 colonnes + Total, détail à droite | P1 | À 1366 × 768 : 7 sites et Total visibles sans défilement ; clic sur Jolimont → 19 blocs ; Échap → groupe | M | faible |
| [P2] | Clic sur un bloc → `Scr_Coupe` avec `gNav.Bloc` posé ; PKG et CHM marqués « hors coupe » | P1 | Clic sur CHJ/A ouvre la coupe de Jolimont, tour A choisie ; PKG n'ouvre rien et le dit | S | faible |
| [P3] | Point d'entrée : tuile active sur `Scr_Pole` + sous-entrée du rail | P1 | Depuis le choix du pôle, 1 clic ; depuis tout écran, 1 clic par le rail | S | faible |
| [P4] | Vide ≠ 0 : « non renseigné », « aucune surface », n/N, colonnes de risque retirées quand le champ est vide sur le site | P1 | Aucun « 0 » de risque affiché pour un site où le champ n'est renseigné sur aucun local | S | faible |
| [P5] | Risques cliquables (Amiante, Produits dangereux, RX = Oui ; RF tout degré) → blocs, puis liste des locaux | P1 | Clic Amiante → Jolimont, blocs A et D, 3 locaux | M | moyen (liste des locaux à lire) |
| [P6] | Onglet Surface par service : top 5 + « autres », département dit vide | P2 | Jolimont : 5 cotes, « 103 autres services », 35 746 m² | S | faible |
| [P7] | Fenêtre Méthode (définitions, défauts connus) | P2 | Ouverte par le bouton, fermée par Échap ; mêmes nombres que l'écran | S | faible |
| [P8] | Changements par site et bloc, journal MIHA + Heloise, sans délai, calculés au chargement | P2 | Une modification faite dans MIHA apparaît sous son bloc au chargement suivant | M | dépend de C |

## 8. Questions pour Anand

1. **CHM est-il Constantinople (CON, Mons) ?** Indices : mêmes blocs A, P, T dans Business Units (CON) et dans HEL-ISE
   (CHM) ; les projets « CHM - Parking », « CHM - USI (ARA1) »… sont rangés sous CON dans la Liste des projets. Si oui,
   l'écran affiche « Constantinople » et la coupe de CON s'ouvre.
2. Remplissage : la définition de l'équipe A vous convient-elle (tour 2) ?
3. Changements : faut-il aussi compter la date « Modifié » de HEL-ISE (colonne indexée), qui trace toute écriture,
   même hors MIHA ?
4. Le bloc PKG de Jolimont doit-il entrer dans Business Units (aucune modification de liste sans votre accord) ?
5. Les noms de sites : l'écran lit la Liste des sites ; CHA, VIS, ECA… n'y ont-ils pas de nom court ?
6. Accès : tout utilisateur de MIHA voit-il ce tableau, ou seulement certains publics ?

## 9. Pour le tour 2
Intégrer la définition de A (un tableau à remplacer) et l'état de chargement de C (zone déjà réservée : B9) ; recalculer
les PNG ; garder la structure.

---

## Résumé (10 lignes)
1. Écran « Tableau de bord des locaux » sur la structure du pilotage T18 : bandeau, tableau des sites, détail à droite.
2. Bandeau groupe : 10 029 locaux existants sur 57 244 lignes, 112 541 m² (7 248/10 029), 15,5 %, 5 Oui, 69 RF, 0 + 24.
3. Tableau : 7 sites à locaux existants (tous PO1) ; 16 sites sans local repliés ; Total ; département dit vide.
4. Clic sur un site : 4 chiffres et onglets Blocs, Surface par service, Remplissage, Changements.
5. Signature : la cote de surface, trait de cote de la charte devenu marque de donnée (m² par bloc et par service).
6. Clic sur un bloc → `Scr_Coupe`, bloc choisi ; PKG et CHM « hors coupe » (absents de Business Units).
7. Risques cliquables, mais « non renseigné » partout hors Jolimont : jamais un faux zéro, colonnes retirées.
8. Remplissage provisoire (20 champs, poids égal) en un tableau remplaçable par la définition de A au tour 2.
9. Point d'entrée : tuile active sur le choix du pôle et sous-entrée du rail ; 17 états rendus et regardés, clavier testé.
10. Question clé : CHM = Constantinople (CON) ? Mêmes blocs A, P, T et projets « CHM - … » rangés sous CON.
