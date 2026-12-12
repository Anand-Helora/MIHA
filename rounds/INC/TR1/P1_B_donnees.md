# INC TR1, passe 1 : équipe B (données et Power Apps), 12/12/2026
Lu : fichiers INC (json recalculé en Python), REPRISE, DECISIONS, CONSIGNE T23, TRAME ENV, T23/F1, v10/Scr_Etage, T25/data, T7/socle.

## 1. Couches : source, jointure, chargement
- **Extincteurs** : `Helora - Extincteurs` (296). Noms internes non relevés (liste retirée des sources le 10/12) : à relever au codage.
  Étage : `BU.Value` = Title de la BU. Local : `Value(field_5)` = `Local`, dans la même BU. ClearCollect une fois par session
  (296 < 2 000, garde « limite atteinte »), comptes par BU calculés une fois ; au-delà, `StartsWith(Title; "CHJ/")`, délégable.
  Ne marche pas : aucune date, aucun total de nuit (pas de MIHA_Ext*), HEL-Element 1/296, délégation de `StartsWith(BU.Value…)` (V2) non garantie.
- **Hydrants** : `HEL-Hydrants` (2), tout en texte, **pas de colonne BU** (emplacement par le Titre seul). Lecture entière, puis exclusion
  des 2 essais du 04/11/2026 : « aucune donnée réelle ». **Centrales** : aucune liste ni colonne, couche « aucune source ».
  **Plans** : bibliothèque `Interne` (**249 327 éléments**, relevé T25 ; retirée des sources le 10/12), voir le §3.
- **Locaux RF** : HEL-ISE `Degr_x00e9_deprotectionincendie` (30/60/90/120). Coupe : `MIHA_RF` (BU déjà en mémoire). Étage :
  `Filter('HEL-ISE'; StartsWith(Title; "CHJ/A/N00/"))`, délégable (Title indexé), déjà dans Scr_Etage (A/N00 : environ 201 fiches en
  1,1 s, mesure T7). MIHA_RF n'a pas de « renseigné » : 0 s'affiche « non renseigné ». Sens du degré inconnu.
- **Produits dangereux / RX** : `ProduitDangereux_x003f_`, `RX_x003f_` ; coupe : `MIHA_DangereuxOui/Renseigne`, `MIHA_RXOui/Renseigne`.
  **Carte d'identité** : `Liste des sites` (déjà chargée), 3 colonnes de responsables, `StatutEvac`, `DatestatutEvac`.
- Interdits : HEL-ISE au niveau bloc ou site (bloc A tronqué à 2 000 fiches en 7,3 s, T7) ; CountRows, GroupBy, `in` sur une source.

## 2. Pièges et règle d'affichage
- **Fiches de test** A/N00/001, 002, 001.1 (seuls Oui produits dangereux et RX, RF 30) : exclues de toutes les couches, mention
  « 3 fiches de test exclues ». Liste nommée `IncEssais` dans App.Formulas. Coupe : leur part retirée par 3 LookUp sur Title.
  Après Existe = Non (J.3), la règle ne retire plus rien. Produits dangereux et RX : « aucune donnée réelle » dans tout le groupe.
- **Journaux AutoCAD** (39 fichiers dans Évacuation CHJ) : seuls les .pdf comptent ; CHJ « dossier présent, aucun plan PDF ».
- **Dates des extincteurs** (texte, 295/296 vides, la seule remplie est un essai : A/N08 EXTIN03) : jamais lues, aucune échéance ;
  seulement « Expiré ? » au relevé. EXTIN03 compté, marqué « valeurs d'essai dans la fiche », commentaire masqué.
- **« Statut Evac »** (Ok 5 du 06/04/2025, NOk 35 sans date, 63 vides) : non affiché, ni couleur ni pastille, tant que le sens manque.
  CHL vaut « Ok » dans DONNEES.md et « vide » dans DONNEES_MAQUETTE.md : à relire.
- **Titre « CHJ/A/00/004/EXTIN01 »** (00 au lieu de N00) : jointure par `BU.Value`, jamais par le Titre ; la recherche accepte 00 et N00.
- **Totaux de nuit / lecture directe** : coupe « Totaux calculés le … » (MIHA_CalculeLe), étage « Lu le … ». Un écart s'explique en une
  ligne (A/N00 : 68 fiches « Oui » lues, 67 dans les totaux, la 68e sans BU). Extincteurs : toujours en lecture directe.
- **2 locaux « Oui » sans BU** : 001.1 (test) et un second, non localisé dans les fichiers. Absents de la coupe, « sans BU » à l'étage.
- **Disparus** : « Valide » et « Expiré ? = Non » sont des défauts, affichés « — ». **Nok sans motif** (1) : « motif non renseigné ».
  Extincteurs sur un étage sans local existant (AdG/S-2 4, EC/N01 1) : « local introuvable dans HEL-ISE ».
- **Blocs non relevés : 12, et non 10** (Add et EG manquent dans DONNEES.md et l'avis SIPP) : gris « bloc non relevé ». 6 étages sans
  fiche dans des blocs relevés (AdG/N02, B/S-3, CH/S-1 41 locaux, D/N04, E/N04, EC/S-2 16 locaux) : gris « aucune fiche », jamais « 0 ».
- **RF** : 69 fiches existantes (DONNEES) contre 67 (totaux) + 001.1 = 68 : une non localisée. Local 048 « … machine RX », RX vide :
  « non renseigné », rien n'est déduit du nom ; question pour le SIPP.

## 3. Plans d'évacuation (lecture seule)
- `Interne` dépasse le seuil SharePoint de 5 000 (filtrage seulement sur colonne indexée). Délégation de `Folder path` non garantie (à
  vérifier dans Studio). Non délégué = 2 000 premiers éléments, liste fausse sans alerte. **Ne pas lister depuis la source.**
- **V1, sûre** : bouton « Ouvrir le dossier Évacuation » (Launch de l'URL) par site ; table site → chemin dans App.Formulas
  (« 09 - Evacuation » CHJ et CHN, « 06 - Evacuation » CHW, Péronnes et Régie à relever). Aucun nombre de PDF, faute de lecture.
- **V2, avec l'accord d'Anand** : flux de lecture limité au dossier (filtre .pdf), ou index de nuit dans une nouvelle liste (G.6, K.8).
- **Par étage** : seul CHN se rattache (« CHN_EVAC_C_+1 vue1 » → C/N01), mention « déduit du nom du fichier » ; CHW par zone, donc au
  site seulement ; CHJ aucun plan ; noms de Péronnes et Régie non relevés.
- **Maquette honnête** : CHJ « aucun plan PDF » ; CHN 68 (A 30, B 12, S 9, D 8, C 7, E 2), CHW 37, Péronnes 4, Régie 6, « relevé du
  12/12/2026 » et « déposé le 11/12/2024, date du plan inconnue ». Pas de visionneuse sur CHJ.

## 4. Chiffres (totaux du 12/12 à 00 h, extincteurs lus le 12/12 à 12 h 30)
- **Coupe CHJ** : 23 blocs dessinés, 117 étages (NA et TOUS exclus, comme LocPseudoBlocs), 4 426 locaux existants.
  - Extincteurs 296 : Ok 124, Nok 150 (121 expirés, 29 autre motif), disparus 22. 63 étages avec fiche (2 834 locaux) : 12 tout Ok,
    51 avec un à traiter (10 avec disparu, 44 avec Nok expiré). 54 sans fiche : 48 en blocs non relevés (1 532 locaux), 6 en blocs relevés.
  - Par bloc (total / à traiter) : A 68/35, B 52/21, C 37/20, EBT 26/16, E 24/9, D 21/18, CU 18/16, AdG 14/9, EC 14/12, CH 13/11,
    CR 9/5. En tête : A/S-3 19 (13 Nok expirés, 2 disparus), C/S-1 15 (11 Nok expirés, 1 autre), EC/N00 11 (9 disparus).
  - RF : A/N00 34 hors test (36 bruts), D/N01 31, CHJ 65 (67 bruts), ailleurs « non renseigné ». Le reste : rien de réel.
- **Étage CHJ/A/N00** : 65 locaux hors test (68 « Oui » lus, 67 dans les totaux).
  - RF 34 : 32 à 60 (036-067, 17/03/2025), 003 à 90 et 004 à 120 (12/05/2026) ; 31 sans RF (005-035). Produits dangereux et RX : 0 sur 65.
  - Extincteurs 4, tous Nok : expirés EXTIN03 (013, CO2) et EXTIN04 (028, CO2) ; autre motif EXTIN01 (004, Mousse, Benor et cartouche
    inconnus) et EXTIN02 (004, Mousse, Benor illisible). Le local 004 est le sas ascenseur, RF 120.
- **Fraîcheur** : BU « Totaux calculés le 12/12/2026 à 00 h » (LocCalcTexte existe) ; extincteurs « État au relevé de juin 2026 » et
  modification par fiche (EXTIN01 09/12/2026, les autres 10/06/2026) ; HEL-ISE « Lu le … » ; plans « déposé le 11/12/2024 ».

## 5. Budget et lecture seule
- **80 contrôles au plus** (E). Scr_EnvTdb en a 129 : ne pas refaire. Étage estimé à 60 environ : en-tête 8, fraîcheur 3, couches 4,
  « à traiter » 7, locaux 7, fiche en panneau 14, plans 4, chargement 3, impression 1.
- **Une source lourde par écran** : coupe = Extincteurs (296 lignes, une fois par session, réutilisées à l'étage) ; étage = HEL-ISE.
  Photos (Picture, Photo_Benor) lues seulement à l'ouverture d'une fiche. Comptes et jointures calculés une fois au chargement (leçon 7).
- **Lecture seule contrôlable** : aucun Patch, Collect, Remove, RemoveIf, UpdateIf ou Update dont le 1er argument est une source ;
  aucun SubmitForm, EditForm, NewForm, formulaire, AddPicture, flux qui écrit ni mail. `Patch(gNav; …)` sur variable reste permis
  (12 dans Scr_EnvCoupe) : contrôle par regex sur le 1er argument dans verif_studio.py. Les droits SharePoint ne changent pas.
- **Risques** : noms internes inconnus (leçons 9-10) ; type de « Expiré ? » non vérifié (T7) ; 2 sources à rajouter, donc hausse de
  l'onglet Sources du vérificateur (départ 0) ; galeries vides (leçon 13).

## 6. Mes 3 objections
1. **4 couches sur 7 sans donnée réelle** (hydrants, centrales, produits dangereux, RX), et RF sur 2 étages sur 117, sens inconnu : un
   seul encadré « non renseigné / sans source » plutôt que 4 couches grises qui laissent lire « aucun risque ».
2. **Plans : zéro sur le site de démonstration** (CHJ), 249 327 éléments non listables sans flux, noms non normalisés : lien en V1, CHN en démo.
3. **Extincteurs = instantané de juin 2026** (294 fiches jamais modifiées, aucune date) : un « Ok » de juin n'est pas un « Ok » de
   décembre. Jamais de vert, toujours « au relevé de juin 2026 » ; et la coupe exige une 2e lecture, faute de totaux de nuit.
