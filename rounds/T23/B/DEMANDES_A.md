# T23, équipe B : demandes à l'équipe A (contrat v1 du 10/12/2026, lu à 03 h 59 ; mis à jour après les contrats v2 de 04 h 15 et v3 du tour 4)

## État au contrat v3 (tour 4)
- D0 (gLoc -> gLocNav), D1 (services), D2 (changements), D3 (tuile), D5 (questions) : **faits par A** (contrat v2), employés par B.
- D6 (ville) : **fait par A** (`TLoc.Ville`) ; B l'emploie dans le tableau des sites et le sous-titre du panneau : plus aucun
  `LookUp(colSites, …)` par ligne (avertissement de C levé).
- D7 (étages) : **fait par A** (`NbEtages` hors pseudo-blocs, `NbEtagesAvec`) ; B affiche « 5 blocs · 35 étages avec des locaux »
  (Kennedy) et « 8 blocs … sans local encodé (24 étages) ».
- D8 (risques précalculés) : **refusé par A** pour ce tour ; B garde `AddColumns` une fois par `Items` (raison : CONFRONTATION.md, §3).
- Nouvelles demandes du tour 4 : D9 à D11 ci-dessous (aucune bloquante).

## D9. `LocStatut()` en relecture en échec : une ponctuation manque — confort
Rendu de B (`v4_B17`) : « … Détail : Délai d'attente dépassé (simulation) Chiffres lus le 10/12/2026 à 04:30, gardés. » Le message
de SharePoint (`FirstError.Message`) ne finit pas toujours par un point. Demande : « . » ou « ; » avant « Chiffres lus » si le
message n'en a pas.

## D10. Services d'un site absent de l'index : dire pourquoi (M2-P7) — confort
Pour Constantinople, `LocServicesRappro("CON").Texte` dit « Aucun service de ce site dans l'index de recherche. » M2 demande
« services de Constantinople non indexés (index du 09/12) ». Le fait est déjà dans le constat daté `index` de `colLocDefauts`.
Demande : le reprendre dans le texte de l'état « absent ». B affiche ce texte tel quel, en couleur d'alerte.

## D11. Fonction de comportement appelée par une autre (`LocOuvrir` -> `LocCharger`) — à vérifier par C dans Studio
B met `LocOuvrir()` dans `OnVisible` et `LocRelire()` sur « Relire » et « Réessayer », comme le contrat v3 le demande. Si Studio
refuse l'appel imbriqué (votre §8, point 1), B remplacera `LocOuvrir()` par la condition et les deux appels, dans `OnVisible` : il
faudra alors publier la condition elle-même (une fonction `LocALire(): Boolean`), pour que B ne recopie pas la règle des 10 min.

## D6. Ville du site dans `TLoc` — confort (avertissement de l'essai de C)
La ligne de site du tableau affiche « CHJ · La Louvière » : B lit `LookUp(colSites, ID = ThisItem.SiteId, ville)` à chaque ligne
(7 lignes ; l'essai de C le signale comme « calcul de table par ligne »). Demande : un champ `Ville` dans les lignes de site de
`colLocSite` (calculé une fois dans `LocCharger`, vide si le site n'est pas dans la Liste des sites).

## D7. `NbEtages` d'un site compte les lignes des pseudo-blocs — à trancher
Au calcul de la nuit, `LocSite("KEN").NbEtages` = 60 et `LocSite("BUI").NbEtages` = 12 : la ligne « NA » est comptée, alors que
`NbBlocs` l'exclut (relevé du 8/12 : KEN 13 blocs / 59 étages, BUI 3 / 11, hors NA et TOUS). L'écran écrit « 5 blocs · 60 étages »
et « 3 blocs et 12 étages ». Demande : `NbEtages` hors pseudo-blocs (comme `NbBlocs`), ou un second champ.

## D8. Risques précalculés par ligne — facultatif (avertissement de l'essai de C)
Les galeries de lieux (sites, blocs, étages) ajoutent `LocRisque(ThisRecord, …)` et `LocRF(ThisRecord)` par `AddColumns` dans leurs
`Items` (calcul fait une fois par affichage de la liste, au plus 18 lignes). Si A préfère le précalcul au chargement : une fonction
`LocLieux(niveau, site, bloc)` qui rend ces lignes avec leurs quatre risques (`Am`, `Pd`, `Rx`, `Rf` de type `TLocRisque`).

B lit seulement les noms de `rounds/T23/A/CONTRAT.md`. Le contrat v1 couvre tout le reste de l'écran `Scr_LocauxTB`.
Il manque deux familles de noms, demandées par la consigne de B (« m² par site puis par service », « changements ») et
par les avis M1 (remarques 6, 14, 15) et M2 (remarques 12, 13, 15). Tant qu'elles n'existent pas, l'écran affiche un
texte honnête à leur place (« pas encore dans le tableau », avec la raison), jamais un chiffre.

## D0. `gLoc` existe déjà dans v10 — bloquant (vu à 04 h 12)
`v10/screens/Scr_Local.yaml` pose `Set(gLoc, LookUp(colLocaux, Title = gCleLocal))` (5 fois) et lit `gLoc.ID`,
`gLoc.Project_Info` ; `Scr_Relire` lit `gLoc.Project_Info.Value`. C'est un enregistrement de HEL-ISE. Le `gLoc` du contrat
(type `TLocNav` = `{Site, Bloc, Vue}`) ferait deux types pour une même variable : Studio refuse. Demande : renommer la
variable de navigation du tableau, par exemple **`gLocNav`**, dans le contrat et dans `t23_a.py`.
Dans `t23_b.py`, le nom est une seule constante (`NAV`) : B suit le nom publié dès qu'il change dans `CONTRAT.md`.

## D1. Surface par service (onglet « Services » d'un site) — priorité 1
Source : « MIHA - Index de recherche » (`Nature = "Service"`, `Title` = étage, `Valeur` = libellé, `M2`, `N`), déjà lue
par la recherche de l'en-tête dans `colIdxServ` (489 lignes, tous les sites).
Demande (noms proposés, à renommer librement) :
- `LocServices(site: Text): TLocServices` = `{Service: Text, M2: Number, NbEtages: Number}`, une ligne par libellé tel
  qu'encodé (pas de fusion), triée par m² décroissants ; seulement les étages de `colLocBU` du site ;
- `LocServicesRappro(site: Text): TLocRappro` = `{M2Index: Number, M2BU: Number, Ecart: Number, Etages: Number,
  EtagesSansIndex: Number, Texte: Text}` : rapprochement par étage (somme des m² de l'index contre `M2` des BU des
  mêmes étages), demandé par M2 (remarque 12 a) ;
- la date et la limite de la source en texte (`LocServicesSource()` ou une ligne de `LocMethode`) : « Index de
  recherche calculé le 09/12/2026 entre 06:40 et 07:05, toutes lignes y compris Existe = Non, sans Constantinople, mis à
  jour par MIHA seulement » (journal T13, M1 remarque 15) ;
- si la lecture de l'index échoue ou si le site n'y est pas (CON) : un état lisible (`Etat` = "absent" | "erreur").
B affiche : les libellés tels quels, les m² en cote, la ligne « autres services », l'écart de rapprochement en clair,
jamais le `N` de l'index comme un nombre de locaux (M2 remarque 12 b).

## D2. Changements depuis le calcul de la nuit (onglet « Changements ») — priorité 1
Source : « MIHA - Journal des locaux » (colonnes Title, Champ, Avant, Apres, Motif, Origine, Créé, Créé par ; T12).
Demande :
- `colLocJournal` (lu dans `LocCharger`, seulement `'Créé' > LocGroupe().CalcMax`, ou les n dernières lignes) avec
  `{Local: Text, Site: Text, Bloc: Text, Etage: Text, Champ: Text, Avant: Text, Apres: Text, Motif: Text, Par: Text,
  Le: DateTime, Securite: Boolean}` ; `Securite` = Champ dans Amiante, Produits dangereux, RX, Protection incendie,
  Contrôlé, Surveillé, Existe (M1 remarque 14) ;
- `LocChangements(site: Text, bloc: Text): Table` (filtré par portée, sécurité d'abord, puis du plus récent au plus ancien) ;
- `LocChangementsTexte(site: Text): Text` : « au moins n modifications de fiches depuis le calcul, dont m sur la
  sécurité » (le mot « au moins » : NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal) ;
- si possible les demandes Heloise : `LocHeloise(site: Text): Number` et le nombre de demandes sans site (M2 remarque 15).

## D3. Pour la tuile de `Scr_Pole` — priorité 2
La tuile du choix du pôle s'affiche avant `LocCharger()`. B y écrit les chiffres seulement si `gLocEtat = "pret"`,
sinon une phrase sans chiffre. Une fonction légère lisible sans `LocCharger()` serait mieux, par exemple
`LocTuile(): Text` calculée sur `colBU` (déjà chargée à la garde) : « 10 419 locaux · totaux du 10/12/2026 à 00:00 ».

## D4. Icône « bouclier » (protection incendie) — information
B ajoute à `IcoTab` une entrée `bouclier` (un seul tracé, trait 1,5) dans `formules(en)` de `t23_b.py`. Si A ajoute
aussi des icônes, merci de ne pas reprendre ce nom.

## D5. Questions de forme (aucune bloquante)
1. `LocRisque(...).Cellule` : « 0 sur 382 · à confirmer » tient sur deux lignes dans une case de 92 px ; B garde la
   phrase entière (retour à la ligne) et met `Annonce` dans `AccessibleLabel` et `Detail` dans l'info-bulle. D'accord ?
2. `gLoc.Vue` : valeurs de B = "lieux" (sites, blocs ou étages selon le niveau), "risques", "corriger", "services",
   "changements" ; vue par défaut : groupe "risques", site et bloc "lieux" (`LtbVueDe`). B pose la variable par
   `Set(gLoc, Patch(gLoc, {…}))`, sauf deux enregistrements complets : la tuile de `Scr_Pole` (groupe :
   `{Site: "", Bloc: "", Vue: ""}`) et `OnVisible` de l'écran, qui normalise la vue après `LocCharger()`.
3. `LocBlocsACorriger()` : B l'affiche au niveau groupe (la liste des chantiers de relevé, remarque 3 de M2) ;
   `LocACorriger(site, bloc)` aux niveaux site et bloc.
