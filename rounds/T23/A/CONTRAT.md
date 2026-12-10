# T23, équipe A : contrat de la couche de calcul « Locaux » (pour B et C)

Version 1, 10/12/2026, tour 3. Source du code : `rounds/T23/A/t23_a.py`, fonction `formules(fx) -> fx` (section
« T23 A » ajoutée à la fin d'App.Formulas, syntaxe en-US, après T21 B). Essai : `rounds/T23/A/essai_t23a.py`.
Si un nom change, je le change ici d'abord. Tout ce qui suit est **défini dans App.Formulas** : B l'emploie sans le
recalculer, C l'appelle et le vérifie.

## 1. Source et chargement
- Source SharePoint **déjà connectée** dans v10 : `'Helora - Business Units'` (Scr_Garde la lit entière dans `colBU`).
  Les 13 colonnes `MIHA_*` ont été créées après la connexion : **dans Studio, actualiser la source** (Données,
  « Helora - Business Units », Actualiser), sinon `'Locaux existants'` & co sont soulignés. Noms d'affichage lus :
  `Title, Pôle, Site, Bloc, Etage, 'Locaux existants', 'Surface renseignée (m²)', 'Locaux avec surface',
  'Champs renseignés', 'Champs applicables', 'Amiante Oui', 'Amiante renseigné', 'Produits dangereux Oui',
  'Produits dangereux renseigné', 'RX Oui', 'RX renseigné', 'Locaux RF', 'Totaux calculés le'`.
- **`LocCharger(): Void`** (fonction de comportement) : une seule lecture (`ShowColumns`, 18 colonnes, 402 lignes,
  sous la limite `ProjLimiteLignes`), puis calcul unique de toutes les collections ci-dessous. À appeler dans
  `OnVisible` de l'écran (`If(gLocEtat <> "pret", LocCharger())`) et par un bouton « Relire ». Ne touche pas à `gLoc`
  s'il est déjà posé (entrée depuis Scr_Pole avec un site choisi).
- États : `gLocEtat` = `"lecture"` | `"pret"` | `"erreur"` ; `gLocErreur` (texte, vide si tout va bien) ; `gLocLu`
  (date-heure de la lecture réussie). En erreur ou lecture tronquée : **aucun total** (collections vidées).

## 2. Collections et variables (toutes de type `TLoc`, sauf mention)
| Nom | Contenu | Lignes au 10/12 |
|---|---|---|
| `colLocBU` | une ligne par étage BU (`Niveau` = "etage") | 402 |
| `colLocBloc` | une ligne par bloc (pseudo-blocs NA et TOUS compris, `Pseudo` = true) | 114 |
| `colLocSite` | une ligne par site des BU | 24 |
| `colLocPole` | une ligne par pôle | 5 |
| `gLocGroupe` | variable : le total du groupe (`Niveau` = "groupe", `Nom` = « Total HELORA ») | 1 |
| `colLocDefauts` | type `TLocDefaut` : défauts de données calculés à l'ouverture + constats datés | voir §5 |
| `gLoc` | type `TLocNav` = `{Site: Text, Bloc: Text, Vue: Text}` ; initialisé à `{Site: "", Bloc: "", Vue: ""}` si vide. **Les valeurs de `Vue` appartiennent à B.** | |
| `colLocSrc` | temporaire de lecture, vidée après le calcul | 0 |

**`TLoc`** (même forme à tous les niveaux) :
`Niveau` ("etage"|"bloc"|"site"|"pole"|"groupe") · `Cle` (étage « CHJ/A/N00 », bloc « CHJ/A », site « CHJ », pôle « PO1 »,
groupe "") · `Nom` (étage : code d'étage ; bloc : code ; site : nom court de la Liste des sites, sinon le code ; pôle :
`NomPole` ; groupe : « Total HELORA ») · `Pole` · `Site` · `Bloc` · `Etage` · `SiteId` (site et bloc : ID de la Liste
des sites par pôle + code + Actif, 0 si absent, ex. MAU ; étage : 0, prendre `LocSite(Site).SiteId`) · `Rang` (étage :
`RangEtage(Etage)`, vide si illisible) · `Pseudo` (bloc NA ou TOUS) · `NbEtages` · `NbBlocs` (blocs réels, hors NA/TOUS)
· `NbBlocsAvec` (blocs réels avec au moins un local) · `NbSites` · `NbSitesAvec` · `N` (locaux existants) · `M2` ·
`NSurf` (locaux avec surface) · `CR` · `CA` (champs renseignés / applicables) · `AmO` `AmR` · `PdO` `PdR` · `RxO` `RxR`
(Oui / renseignés) · `RF` (locaux avec un degré) · `Unif` (réponses d'un motif uniforme, à confirmer, §4) · `NonCalc`
(étages sans date de calcul) · `Ancien` (étages calculés avant le dernier calcul de la portée) · `CalcMin` `CalcMax`.
Types aussi définis : `TLocs`, `TLocNav`, `TLocRisque(s)`, `TLocChamp(s)`, `TLocDefaut(s)`.

## 3. Fonctions (signatures exactes)
**Portées** (lecture des collections, aucune requête) :
`LocGroupe(): TLoc` · `LocPole(pole: Text): TLoc` · `LocSite(site: Text): TLoc` · `LocBloc(site: Text, bloc: Text): TLoc` ·
`LocEtage(cle: Text): TLoc` · `LocPortee(): TLoc` (selon `gLoc` : bloc, sinon site, sinon groupe).
**Listes** (`TLocs`) : `LocPoles()` · `LocSitesAvec(pole: Text)` (N > 0, du plus grand au plus petit ; pole "" = tous) ·
`LocSitesSans(pole: Text)` (sites des BU sans local) · `LocBlocs(site: Text)` (blocs réels avec locaux, ordre alphabétique
comme la coupe) · `LocBlocsSans(site: Text)` (blocs réels sans local : trou d'inventaire) · `LocPseudos(site: Text)`
(NA, TOUS) · `LocEtages(site: Text, bloc: Text)` (du plus haut au plus bas, comme la coupe ; illisibles à la fin) ·
`LocACorriger(site: Text, bloc: Text)` (groupe → sites, site → blocs, bloc → étages ; triés par locaux sans surface)
· `LocBlocsACorriger()` (tous les blocs du groupe avec des locaux sans surface, triés) · `LocEtagesAvec(r: Text, oui: Boolean)`
(étages dont la ligne BU a au moins un Oui, ou une réponse si `oui` = false ; r = "amiante" | "dangereux" | "rx" | "rf") :
les seuls étages à relire dans HEL-ISE pour la liste des locaux d'un risque (M1-9, lecture à faire par C).
**Navigation** : `LocNav0(): TLocNav` = `{Site: "", Bloc: "", Vue: ""}` (valeur initiale de `gLoc` ; B fait
`Set(gLoc, Patch(gLoc, {Site: …}))`).
**Textes** (règle d'affichage v2 de T19 A, table de vérité de M2) :
`LocNb(x: Number): Text` (« 10 419 », espace insécable) · `LocM2(x: Number): Text` (« 112 539 m² », arrondi à l'affichage
seulement) · `LocPluriel(n: Number, un: Text, plusieurs: Text): Text` (« 1 local », « 719 locaux ») ·
`LocCases(a: TLoc): Number` (cases Extraction ou Pulsion cochées = CA − 19 × N) · `LocPct(r: Number, a: Number): Text` (« 16,1 % » ; « 0 % » si r = 0 ; « 100 % » si r = a ; « < 0,1 % » ;
« 99,9 % » ; « sans objet » si a = 0 ; jamais « 0,0 % ») · `LocFraction(r: Number, a: Number): Text` (« 32 138 / 199 254 ») ·
`LocSurface(a: TLoc): Text` (« aucun local existant » | « surface non renseignée » | « 54 661 m² connus » | « 20 515 m² »)
· `LocSurfaceCouv(a: TLoc): Text` (« 3 624 / 4 426 locaux mesurés » ; "" si N = 0) · `LocRemplissage(a: TLoc): Text`
· `LocRemplCouv(a: TLoc): Text` (« 32 138 / 199 254 champs » ; « aucun des 19 champs » si CR = 0) · `LocLibelle(a: TLoc): Text`
(nom accessible d'une ligne : nom, locaux, surface, remplissage, risques en mots).
**Risques** (`TLocRisque` = `{Cle, Titre, Oui, Non, NonRens, Rep, N, AConf, Etat, Cellule, Detail, Annonce}`) :
`LocRisque(a: TLoc, r: Text): TLocRisque` avec r = "amiante" | "dangereux" | "rx" | "rf" · `LocRisques(a: TLoc): TLocRisques`
(les 3 dangers, sans RF) · `LocRF(a: TLoc): TLocRisque` (protection incendie, à part : ce n'est pas un danger).
`Etat` : "sansobjet" (N = 0) | "vide" (aucune réponse) | "non" (réponses, aucun Oui) | "oui" ; RF : "sansobjet" | "aucun" | "degre".
`Cellule` : « — » | « vide » | « 0 sur 382 · à confirmer » | « 1 sur 2 » ; RF : « aucun degré » | « 449 ».
`Detail` : « 3 Oui · 31 Non · 10 385 non renseigné » ; `Annonce` : phrase complète pour `AccessibleLabel`.
**Champs** : `LocChamps(a: TLoc): TLocChamps` = Surface, Amiante, Produits dangereux, RX (connus un par un), puis
« Autres champs comptés » = CR − (somme des 4) sur CA − (somme des 4) ; `{Ordre, Champ, Ren, App, Pct, Annonce}`.
**Fraîcheur** : `LocCalcEtat(): Text` ("jamais" | "manque" | "ecart" | "ok") · `LocCalcTexte(): Text` (« Totaux calculés
le 10/12/2026 à 00:00 », heure locale) · `LocCalcAlerte(): Text` ("" si tout va bien, sinon la phrase d'alerte) ·
`LocCalcPortee(a: TLoc): Text` ("" ou « calcul plus ancien que le reste : … »).
**Phrases calculées** : `LocRisquesPhrase(): Text` (sites où les risques sont renseignés, sites sans aucune réponse) ·
`LocPerimetre(): Text` (« 24 sites structurés dans les Business Units, sur n sites actifs de la Liste des sites ») ·
`LocStatut(): Text` (message d'état pour un `Live.Polite`).
**Formules nommées** : `LocChampsFixes` (19, règle du flux) · `LocPseudoBlocs` (["NA", "TOUS"]) · `LocAvertRisques`
(mise en garde M1-10) · `LocMethode` (table `{Ordre, Titre, Texte}` : la règle du flux, mot pour mot) · `LocRisquesDef`
(table `{Ordre, Cle, Titre}`) · `LocChampsSecurite` (libellés exacts du champ « Champ » du journal des locaux qui touchent la
sécurité ou l'existence : Amiante, Produits dangereux, RX, Protection incendie, Contrôlé, Surveillé, Existe ; pour
`Filter(journal, Champ in LocChampsSecurite)`, M1-14).

## 4. Règles (ce que B ne recalcule pas)
- Remplissage = Σ CR ÷ Σ CA (jamais une moyenne de pourcentages) ; m² sommés bruts, arrondis à l'affichage.
- « vide » = personne n'a répondu ; « 0 sur r » = r réponses, aucun Oui ; « — » = aucun local (sans objet).
- RF : « avec un degré » / « sans valeur », jamais « non RF » ni de couverture en %.
- `Unif` (« à confirmer ») : sur un étage, produits dangereux, RX et protection incendie renseignés le même nombre de
  fois, sans aucun Oui. Aujourd'hui : CON (A, P, T). Calculé, jamais écrit en dur.
- Blocs NA et TOUS : hors des listes et des comptes de blocs ; signalés seulement s'ils ont des locaux.

## 5. `colLocDefauts` (`TLocDefaut` = `{Ordre, Code, Famille, Portee, Site, Bloc, Nb, Texte, Affiche, Le}`)
`Le` vide = calculé à l'ouverture sur les totaux de la nuit ; sinon date du constat (relevé daté). Codes : `surface-site`,
`surface-bloc`, `champs0`, `unif`, `cases`, `risques-vide`, `blocs-sans`, `pseudo`, `hors-liste`, `jamais`, `ancien`,
`dept`, `sansbu`, `regle`. `Famille` : « référentiel » | « métré » | « identification » | « sécurité » | « calcul ».
