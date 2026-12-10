# T23, équipe A : contrat de la couche de calcul « Locaux » (pour B et C)

**Version 3, 10/12/2026, tour 4** (v2 de 04 h 15 remplacée ; détail des changements : `CONFRONTATION.md`). Ce qui change pour B et C :
- **`LocOuvrir()`** à mettre dans `OnVisible` (au lieu de `If(gLocEtat <> "pret", LocCharger())`) ; **`LocRelire()`** pour le bouton
  « Relire ». Les deux lisent les BU puis le journal.
- **Nouvel état de fraîcheur `"relire"`** (la lecture de l'appli est plus ancienne que le calcul attendu) ; `"manque"` est jugé sur une
  durée (24 h + marge provisoire de 30 min), plus sur le jour du calendrier.
- **« non calculé »** : nouvel `Etat` `"noncalc"` des risques ; `LocSurface`, `LocRemplissage`, `Cellule`… disent « non calculé » avant
  toute absence ; `LocSitesAvec` et `LocBlocs` gardent les lieux non calculés, `LocSitesSans` et `LocBlocsSans` ne les comptent plus.
- **Réponses « à confirmer » séparées** : `Cellule` = « 1 sur 1 · + 382 à confirmer » (groupe), « 382 à confirmer » (CON) ; nouveau
  champ `RepNet` (réponses hors « à confirmer ») pour le grand chiffre et la barre.
- **Lecture en échec** : si des chiffres ont déjà été lus, ils sont **gardés** (`gLocGarde` = true, `gLocEtat` = "erreur",
  `gLocLu` inchangé) ; B les montre estompés avec `LocStatut()`.
- `TLoc` gagne `Ville` et `NbEtagesAvec` ; `NbEtages` ne compte plus les pseudo-blocs. `TLocJournal` gagne `Depuis`.
- Nouveaux : `LocChantier`, `LocSecuDepuis`, `LocNonCalc`, `LocCalcAttendu`, `colLocJourLieux`, `gLocMs`, `gLocIdxMs` (T25 : durées et lignes de la lecture de l'index des services, lue par Trace), `gLocJourPartiel`,
  constantes `LocFluxPeriodeHeures`, `LocFluxMargeMinutes`, `LocRelireMinutes`, `LocUnifChamps`. `ESSAI` publié dans `t23_a.py`.

Code : `rounds/T23/A/t23_a.py`, `formules(fx) -> fx` (section « T23 A » ajoutée à la fin d'App.Formulas, en-US) ; `ecran()` rend
l'écran inchangé, `nouveaux()` = [] ; `ESSAI` (dictionnaire pour l'essai de C). Essai : `python3 -B rounds/T23/A/essai_t23a.py`.

## 1. Sources et lectures (fonctions de comportement)
| Fonction | Source (nom affiché) | Requête | Quand |
|---|---|---|---|
| `LocCharger(): Void` | `'Helora - Business Units'` (402 lignes) | `ShowColumns` de 18 colonnes, aucun filtre | appelée par `LocOuvrir` et `LocRelire` |
| `LocJournalCharger(): Void` | `'MIHA - Journal des locaux'` | `Sort(…, ID, SortOrder.Descending)` (tout le journal, limite contrôlée) | appelée par `LocOuvrir` et `LocRelire` |
| `LocOuvrir(): Void` | les deux ci-dessus | seulement si rien n'est prêt ou si la lecture a plus de `LocRelireMinutes` | `OnVisible` de l'écran |
| `LocRelire(): Void` | les deux ci-dessus | toujours | bouton « Relire » |
| `LocServicesCharger(): Void` | `'MIHA - Index de recherche'` | `Filter(…, Nature = "Service")` (colonne indexée), `ShowColumns` | premier clic sur « Services » |

- Les trois sources sont déjà connectées dans v10. Les 13 colonnes `MIHA_*` des BU ont été créées après la connexion :
  **dans Studio, actualiser la source « Helora - Business Units »**. Noms lus : `Title, Pôle, Site, Bloc, Etage, 'Locaux existants',
  'Surface renseignée (m²)', 'Locaux avec surface', 'Champs renseignés', 'Champs applicables', 'Amiante Oui', 'Amiante renseigné',
  'Produits dangereux Oui', 'Produits dangereux renseigné', 'RX Oui', 'RX renseigné', 'Locaux RF', 'Totaux calculés le'`. Les six noms
  de risque ne sont relevés dans aucun fichier : à relever dans Studio ; en cas d'écart, seul `COLONNES` de `t23_a.py` change.
- `LocCharger` ne touche pas à `gLocNav` s'il est déjà posé (entrée depuis Scr_Pole avec un site).
- États : `gLocEtat` / `gLocIdxEtat` / `gLocJourEtat` = `"lecture"` | `"pret"` | `"erreur"` ; messages `gLocErreur`, `gLocIdxErreur`,
  `gLocJourErreur` ; `gLocLu` = date-heure de la dernière lecture des BU réussie ; `gLocGarde` = true si la dernière lecture a échoué
  et que les chiffres d'une lecture précédente sont gardés ; `gLocJourPartiel` = journal lu jusqu'à la limite de l'appli.
  Sans lecture réussie auparavant, un échec ne laisse **aucun total** (collections vidées, `gLocGroupe` vide).
- Mesure (D-A4) : `gLocMs` = `{Lecture, Calcul, Lignes, Le}` (millisecondes, lignes, début) ; `Trace("MIHA Locaux : lecture des
  Business Units", TraceSeverity.Information, {etat, lignes, msLecture, msCalcul, garde})` à chaque `LocCharger`.

## 2. Collections et variables
| Nom | Contenu | Au 10/12 |
|---|---|---|
| `colLocBU` | `TLoc`, une ligne par étage BU (`Niveau` = "etage") | 402 |
| `colLocBloc` | `TLoc`, une ligne par bloc (NA et TOUS compris, `Pseudo` = true) | 114 |
| `colLocSite` | `TLoc`, une ligne par site des BU | 24 |
| `colLocPole` | `TLoc`, une ligne par pôle | 5 |
| `gLocGroupe` | `TLoc`, le total (`Niveau` = "groupe", `Nom` = « Total HELORA ») | 1 |
| `colLocDefauts` | `TLocDefaut`, défauts calculés + constats datés, **déjà dans l'ordre d'affichage** (sécurité d'abord) | 20 |
| `colLocServ` | `TLocServ` = `{Site, Service, M2, NbEtages}` (index, étages des BU seulement) | après `LocServicesCharger` |
| `colLocIdxEt` | `{Site, Etage, M2, DansBU}` : m² de l'index par étage (rapprochement) | idem |
| `colLocJournal` | `TLocJournal` = `{Local, Site, Bloc, Etage, Champ, Avant, Apres, Motif, Origine, Par, Le, Depuis, Securite}` (`Depuis` = après le calcul, pas encore compté) | après `LocJournalCharger` |
| `colLocJourLieux` | `{Site, Bloc, Nb, NbDepuis, NbSecu, Locaux, Dernier}` : changements regroupés par site et bloc | idem |
| `gLocNav` | `TLocNav` = `{Site, Bloc, Vue}`, initialisé par `LocNav0()`. **Les valeurs de `Vue` appartiennent à B** | |
| `gLocIdxDates` | `{Cree, Modifie}` lues dans l'index | |
| `colLocSrc`, `colLocIdxSrc`, `colLocJourSrc` | temporaires de lecture, vidées après le calcul | 0 |

**`TLoc`** : `Niveau` ("etage"|"bloc"|"site"|"pole"|"groupe") · `Cle` · `Nom` · `Pole` · `Site` · `Bloc` · `Etage` · `SiteId` (site
et bloc ; étage : 0, prendre `LocSite(Site).SiteId`) · `Ville` (site et bloc, de la Liste des sites ; "" sinon) · `Rang` · `Pseudo` ·
`NbEtages` (étages des blocs réels ; un pseudo-bloc : ses lignes ; une ligne d'étage : 1) · `NbEtagesAvec` (étages des blocs réels qui
ont des locaux ; une ligne d'étage : 1 si elle a des locaux) · `NbBlocs` · `NbBlocsAvec` · `NbSites` · `NbSitesAvec` · `N` · `M2` ·
`NSurf` · `CR` · `CA` · `AmO` `AmR` · `PdO` `PdR` · `RxO` `RxR` · `RF` · `Unif` · `NonCalc` · `Ancien` · `CalcMin` · `CalcMax`.

## 3. Fonctions (signatures exactes)
**Portées** : `LocGroupe(): TLoc` · `LocPole(pole: Text): TLoc` · `LocSite(site: Text): TLoc` · `LocBloc(site: Text, bloc: Text): TLoc`
· `LocEtage(cle: Text): TLoc` · `LocPortee(): TLoc` (selon `gLocNav`).
**Listes** (`TLocs`) : `LocPoles()` · `LocSitesAvec(pole: Text)` (des locaux, ou des étages non calculés ; du plus grand) ·
`LocSitesSans(pole: Text)` (calculés et sans local) · `LocBlocs(site: Text)` (blocs réels avec locaux ou non calculés) ·
`LocBlocsSans(site: Text)` (blocs réels calculés et sans local) · `LocPseudos(site: Text)` · `LocEtages(site: Text, bloc: Text)` ·
`LocACorriger(site: Text, bloc: Text)` · `LocBlocsACorriger()` (38 blocs au 10/12) · `LocEtagesAvec(r: Text, oui: Boolean)`.
**Textes** : `LocNb(x)` · `LocM2(x)` · `LocSigneM2(x)` · `LocPluriel(n, un, plusieurs)` · `LocPct(r, a)` · `LocFraction(r, a)` ·
`LocSurface(a: TLoc)` (« non calculé » | « aucun local existant » | « surface non renseignée » | « x m² connus » | « x m² ») ·
`LocSurfaceCouv(a)` · `LocRemplissage(a)` (« non calculé » | « sans objet » | %) · `LocRemplCouv(a)` (« 3 168 / 27 362 champs · dont 764
réponses à confirmer ») · `LocCases(a): Number` · `LocChantier(a: TLoc): Text` (« inventaire entier (aucun champ) » | « métré, et réponses
à confirmer » | « métré » | « réponses à confirmer » | « champs à compléter » | "") · `LocNonCalc(a: TLoc): Boolean` · `LocLibelle(a)`.
**Risques** : `LocRisque(a: TLoc, r: Text): TLocRisque` (r = "amiante" | "dangereux" | "rx" | "rf") · `LocRisques(a)` (3 dangers) ·
`LocRF(a)`. `TLocRisque` = `{Cle, Titre, Oui, Non, NonRens, Rep, RepNet, N, AConf, Etat, Cellule, Detail, Couv, Annonce}` ;
`Etat` : "noncalc" | "sansobjet" | "vide" | "non" | "oui" ; RF : "noncalc" | "sansobjet" | "aucun" | "degre".
`Cellule` : « non calculé » | « — » (aucun local) | « vide » | « 1 sur 2 » | « 1 sur 1 · + 382 à confirmer » | « 382 à confirmer » ;
RF : « aucun degré » | « 67 » | « 67 · + 382 à confirmer ». `Couv` : « 1 / 10 419 renseignés · + 382 à confirmer ».
`Detail` : « 1 Oui · 382 Non, dont 382 à confirmer · 10 036 non renseigné ». `Annonce` : phrase complète pour `AccessibleLabel`.
**Champs** : `LocChamps(a: TLoc): TLocChamps` (`{Ordre, Champ, Unite, Ren, App, Pct, Annonce}`).
**Fraîcheur** : `LocCalcEtat(): Text` ("jamais" | "relire" | "manque" | "ecart" | "ok") · `LocCalcAttendu(d: DateTime): DateTime`
(heure à laquelle le calcul suivant devrait exister) · `LocCalcTexte()` · `LocCalcAlerte()` ("" si "ok") · `LocCalcPortee(a)`.
**Phrases** : `LocRisquesPhrase()` · `LocPerimetre()` · `LocStatut()` (aucun nombre de locaux si rien n'est calculé ; « au moins »
si des étages ne le sont pas ; « Relecture impossible… gardés » si `gLocGarde`).
**Services** : `LocServices(site)` · `LocServicesRappro(site): TLocRappro` · `LocServicesSource()`.
**Changements** : `LocChangements(site: Text, bloc: Text): TLocJournaux` (tout le journal lu ; sécurité d'abord, puis du plus récent) ·
`LocChangementsTexte(site: Text): Text` · `LocSecuDepuis(site: Text): Text` (en tête des Risques : « Au moins n changements de sécurité
ou d'existence depuis le calcul : chiffres à revoir (voir Changements). » ; "" sinon).
**Tuile** : `LocTuile(): Text` (« 10 419 locaux existants · totaux du 10/12/2026 à 00:00 », plus « · calcul de la nuit manquant » s'il
manque ; "" si `colBU` n'a pas de date : rien plutôt qu'une phrase fausse).
**Formules nommées** : `LocChampsFixes` (19) · `LocUnifChamps` (2) · `LocFluxPeriodeHeures` (24) · `LocFluxMargeMinutes` (30,
**provisoire, à confirmer par Anand**) · `LocRelireMinutes` (10, règle T14) · `LocPseudoBlocs` · `LocAvertRisques` · `LocMethode` ·
`LocRisquesDef` · `LocChampsSecurite` · `LocNav0()`.

## 4. Règles (ce que B ne recalcule pas)
- Remplissage = Σ CR ÷ Σ CA ; m² sommés bruts, arrondis à l'affichage.
- « non calculé » avant toute absence ; « — » = aucun local ; « vide » = aucune réponse ; « 0 sur r » = r réponses, aucun Oui.
- RF : « avec un degré » / « sans valeur », jamais « non RF » ni de couverture en %.
- « à confirmer » : compté à part (`AConf`), jamais mêlé au grand chiffre (`RepNet`).
- Fraîcheur : « manque » si `LocCalcAttendu(CalcMax) < Now()` et que la lecture est postérieure ; « relire » si la lecture est
  antérieure à ce moment.
- Blocs NA et TOUS : hors des listes et des comptes de blocs et d'étages ; signalés seulement s'ils ont des locaux.

## 5. `colLocDefauts` (`TLocDefaut` = `{Ordre, Code, Famille, Portee, Site, Bloc, Nb, Texte, Affiche, Le}`)
Ordre d'affichage (déjà celui de la collection) : `unif` (1), `unif-constat` (2, daté), `risques-vide` (3), `sansbu` (4, daté, Site
« CHJ »), `surface-site` (5), `surface-bloc` (6), `champs0` (7), `cases` (8), `blocs-sans` (9), `sites-sans` (10), `pseudo` (11),
`hors-liste` (12), `doublon-liste` (13), `jamais` (14), `ancien` (15), `incoherent` (16), `dept` (17, daté), `regle` (18, daté),
`index` (19, daté). Un constat daté commence par « Constat du jj/mm/aaaa, non recalculé : » ; `Le` = sa date. B peut afficher en pied
des blocs et des risques d'un site : `Filter(colLocDefauts, Site = s && !IsBlank(Le))`.

## 6. Réponses aux demandes de B (D6 à D8)
- D6 ville : **fait**, champ `Ville` (site et bloc), calculé une fois.
- D7 étages : **fait**, `NbEtages` hors pseudo-blocs (KEN 59, BUI 11, CHJ 117) et `NbEtagesAvec` (KEN 35, CHJ 109).
- D8 risques précalculés par ligne : **refusé pour ce tour** : `AddColumns(…, LocRisque(ThisRecord, …))` sur 18 lignes au plus coûte
  peu ; un type de ligne à 4 risques imbriqués doublerait le contrat. À revoir si C mesure une lenteur.
