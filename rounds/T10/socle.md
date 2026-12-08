# T10 — Socle : UDT, UDF, composants, écrans (révise T7)

## 0. ECC appliqué
`type-design-analyzer` : un producteur par type ; pôle déduit (`PoleDe`) ; `Local` en texte (« 001.1 » existe, le `Number` de T7 le cassait).
`code-architect` : on garde `colPôles`, `colSites`, `colBU`, `gPal`, `IcoSvg`. Ordre : types, UDF, chargeurs, composants, écrans, tests.

**Statut** : UDT, UDF et composants avancés sont en GA depuis mai 2026 (réglage « Types définis par l'utilisateur » à activer). Non documenté : `ClearCollect`, `Concurrent` ou `Navigate` dans une UDF `Void`, et l'entrée de composant typée UDT. Repli : `build.py` met le code en ligne ; entrée `Record`.

## 1. UDT
```
TNav := Type({Metier: Text, Pole: Text, Site: Text, Bloc: Text, Etage: Text, Local: Text, Objet: Text});
TEtage := Type({BU: Text, Etage: Text, Rang: Number, Humain: Text});  TEtages := Type([TEtage]);
TBloc := Type({Bloc: Text, RangMin: Number, RangMax: Number, Etages: TEtages});  TBlocs := Type([TBloc]);
TSite := Type({Code: Text, Nom: Text, Ville: Text, Pole: Text, NbBlocs: Number});  TSites := Type([TSite]);
TCalque := Type({BU: Text, Total: Number, NbDefaut: Number, NbExpire: Number});  TCalques := Type([TCalque]);
TLigneId := Type({Rubrique: Text, Libelle: Text, Valeur: Text, Renseigne: Boolean, Groupe: Number});  TCarteId := Type([TLigneId]);
TFil := Type([{Niveau: Text, Libelle: Text}]);
```
Type | Invariants | Producteur | Consommateurs
---|---|---|---
TNav | Bloc ⇒ Site, Etage ⇒ Bloc, Local ⇒ Etage ; `Pole = PoleDe(Site)` ; étage écrit `N00`, jamais `00` | `NavVers`, `Repere` | `gNav`, cmpEntete, chargeurs
TEtage | NA et TOUS exclus ; `BU = Site/Bloc/Etage` | `EtagesDe` | cmpCoupe
TBloc | `RangMin ≤ RangMax` ; étages du haut vers le bas | `BlocsDe` | `CoupeSvg`
TSite | `NbBlocs = 0` : pas de coupe | `SitesDuPole` | Scr_Site
TCalque | `NbDefaut` (Nok + Disparu) ≤ `Total` | `CalqueIncendie` | cmpCoupe
TLigneId | `Renseigne` faux ⇔ « Non renseigné » | `CarteId` | cmpCarteId

`build.py` refuse `{Metier:` hors App.Formulas, ainsi que `Mes_Plateau`.

## 2. Fonctions
**Pures** (0 requête)

Signature | Exemple
---|---
`EtageCanon(e: Text): Text` | `"00"` → `"N00"`
`RangEtage(e: Text): Number`, `CodeEtage(r: Number): Text`, `EtageHumain(e: Text): Text` | `"N01b"` → 1.5 ; -2 → `"S-2"` ; `"S-1"` → « 1er sous-sol »
`PoleDe(site: Text): Text` | `"KEN"` → `"PO1"`
`NavVide(): TNav`, `NavValide(n: TNav): Boolean`, `Prefixe(n: TNav): Text` | `"CHJ/A/N00/"`
`NavVers(n: TNav, niveau: Text, v: Text): TNav` | `Metier` ne touche pas au reste ; `Site` pose `Pole` et vide les niveaux en dessous
`Repere(code: Text): TNav` | `"CHJ/A/00/004/EXTIN01"` → N00, 004, EXTIN01
`FilAriane(n: TNav): TFil` | métier › pôle › site › bloc › étage
`SitesDuPole(p: Text): TSites`, `BlocsDe(site: Text): TBlocs`, `EtagesDe(site: Text, bloc: Text): TEtages` | à partir de `colBU`
`CalqueIncendie(site: Text): TCalques` | `colExt` par BU ; vide hors CHJ
`CarteId(site: Text): TCarteId` | 17 lignes, 5 groupes (N_Coupe)
`CoupeSvg(site: Text, bloc: Text, etage: Text, c: TCalques, anim: Boolean, sombre: Boolean): Text`, `SilhouetteSvg`, `PictoPoleSvg` | `anim` faux : pas de `<style>`

Les colonnes de la Liste des sites absentes de Screen1 sont relevées à l'étape 0.

**À effets (`Void`)**, mesurés dans `colMesures {Etape, Ms}`
- `ChargerReferentiels()` : 6 `ClearCollect` en `Concurrent`, avec `ShowColumns`, depuis Scr_Garde (plus depuis Scr_Menu). Budget estimé : 3 000 ms, sous les 2,6 s d'animation.
- `ChargerExt()` : si `colExt` est vide.
- `ChargerEtage()` : `Filter('HEL-ISE', StartsWith(Titre, Prefixe(gNav)))`, seulement si le préfixe a changé. Mesuré : 201 lignes en 1 090 ms ; budget 1 500 ms. Jamais par bloc (7 321 ms, tronqué).
- `ChoisirMetier(m: Text)` va à Scr_Pole, ou à Scr_Coupe si le site est connu. `Aller(n: TNav)`, `BasculerTheme()`.
- `PoserAnciens()` : seul écrivain de `varSite`, `varBloc`, `varEtage`, `varPole` (137 références) ; retiré écran par écran.

**Formules nommées** : `MenuMetiers` (7 lignes), `PagesDirectes`, `PalClair`, `PalSombre`, `IcoTab` (+ 8 pôles), `NonSpatial`, `Mvt`. `MenuSections` disparaît.

## 3. Composants (`AccessAppScope = true`)
Composant | Entrées | Sorties | Événements
---|---|---|---
cmpMenu | Metier, Anim | Largeur (56 ou 232) | OnChoisir(Cle: Text), OnBascule ; info-bulle par `Tooltip`
cmpEntete | Fil (TFil), Titre | Saisie | OnFil(Niveau: Text), OnRecherche(Code: Text), OnTheme
cmpCoupe | Site, Bloc, Etage, Calque, Anim | Hauteur | OnBloc(Bloc: Text), OnEtage(Etage: Text)
cmpCarteId | Site, Visible | — | OnFermer, OnModifier (ouvre Screen1)

## 4. Écrans
Nouveaux : Scr_Garde (`StartScreen`), Scr_Pole, Scr_Site, Scr_Coupe (commune ; l'aside montre le calque du métier).

Actuel | Devient
---|---
Scr_Menu | page Documents et BIM / Éléments
Scr_ISE ; Scr_SIPP_Extincteur | Locaux ; Incendie (étage, puis local ou objet)
Scr_Constat, Scr_Entretien_Encodage, Scr_Entretien_constat | Entretien ; `Mes_Plateau` (402 lignes à chaque ouverture) remplacé par `colBU`
Scr_Recherche | conservé (cmpEntete)
Scr_Doc_Mngt, Scr_Prisme, Scr_Import, Scr_Creation_Bulk | tuiles Documents
Screen1, Screen2, circuit Heloise (5) | hors menu ; Screen1 depuis la carte, Heloise depuis un local

## 5. Tests (en-US, attendu `true`)
1. `CountRows(colPôles) = 8 && CountRows(colSites) = 108 && CountRows(colBU) = 402`
2. `RangEtage("S-3") = -3 && RangEtage("N01b") = 1.5 && IsBlank(RangEtage("TOUS"))`
3. `CountRows(BlocsDe("CHJ")) = 23 && Sum(BlocsDe("CHJ"), CountRows(Etages)) = 117`
4. `With({b: LookUp(BlocsDe("CHJ"), Bloc = "A")}, b.RangMin = -3 && b.RangMax = 8 && First(b.Etages).Etage = "N08")`
5. `CountRows(EtagesDe("CHJ", "N")) = 9`
6. `LookUp(SitesDuPole("PO1"), Code = "KEN").NbBlocs = 13 && IsEmpty(Filter(SitesDuPole("PO6"), NbBlocs > 0))`
7. `Repere("CHJ/A/00/004/EXTIN01").Local = "004" && Repere("CHJ/A/N00/001.1").Local = "001.1"`
8. `NavVers(Repere("CHJ/A/N00/003"), "Metier", "locaux").Site = "CHJ"`
9. `IsBlank(NavVers(Repere("CHJ/A/N00/003"), "Site", "KEN").Bloc) && !NavValide(Patch(NavVide(), {Etage: "N00"}))`
10. `CountRows(FilAriane(NavVers(Repere("CHJ/A/N00"), "Metier", "incendie"))) = 5`
11. `With({c: CalqueIncendie("CHJ")}, Sum(c, Total) = 296 && Sum(c, NbDefaut) = 172 && Sum(c, NbExpire) = 121 && LookUp(c, BU = "CHJ/A/S-3").NbDefaut = 15)`
12. `LookUp(CarteId("CHJ"), Rubrique = "adresse").Valeur = "Rue Ferrer, 159"`
13. `IsBlank(Find("%3Cstyle", CoupeSvg("CHJ", "A", "N00", CalqueIncendie("CHJ"), false, false)))`
14. `LookUp(colMesures, Etape = "referentiels").Ms <= 3000`
15. Locaux → CHJ/A/N00 → Incendie → Locaux : `CountRows(colLocaux) = 201 && CountRows(Filter(colMesures, Etape = "etage")) = 1`
