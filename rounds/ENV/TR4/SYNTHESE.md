# TR4 · Tour 2 · Synthèse — écran Scr_EnvCircuits « Circuits logistiques » (préfixe evl_) : spécification finale
Nuit du 11 au 12/12/2026, carte blanche d'Anand, cadre du chef de projet appliqué. Lu : TR4/CONSIGNE, DONNEES_TR4, T1_logistique, T1_donnees, T1_ecrans ; vérifié dans
CODE/env_tdb.py (FLUX l. 69-74, CHIFFRES l. 84-103, LIRE l. 107-113, circuits() l. 279-297 dans la version de 23 h 09), env_points, env_etage, env_fiches, env_qualite
(clé « autre ») ; premier niveau recompté sur le code de 23 h 09 : Points 78 dont 51 communs, TdB 114, fiche flux 92, fiche BU 100. Syntaxe en-US. Lecture seule : ni
Patch ni écriture SharePoint ; aucun nom de personne cité dans une formule ni affiché.
## 1. Décisions tranchées
D1. Une ligne de la liste = une ligne de Melina-Routing (= une révision). Étapes et affectations sont jointes par l'ID de ligne, jamais par le code (deux
    révisions ont le même code). Pas de regroupement par code ni de choix de révision en V1 ; « n révisions » est signalé.
D2. LIRE et FLUX inchangés (cadre 1) : trois collections locales (colEnvEt, colEnvCircAff, colEnvCirc) construites depuis colEnvRout, colEnvEtape, colEnvFluxSrc,
    colEnvBU, avec colEnvType lue pour le nom et la classe du type (même calcul que FLUX). Le trajet n'est pas une collection : Items calculé.
D3. Colonnes : les déclarées + les 6 actualisées cette nuit dans Studio (cadre 2). Jamais citées : InterSiteApprovedBy, Team, Constraints, OpsNotes, Frequency,
    CollectionDays, Schedule, ContainerType. Hors liste autorisée, donc non citées : InterSiteApprovedOn, InterSiteJustification, RoutingVersionKey, StepKey, GroupingPoint.
D4. Filtre par défaut « Actifs » = Actif : même définition que la ligne « Circuits » du tableau de bord (le nombre cliqué = le nombre affiché). D5. État de conformité = valeur de Melina en toutes lettres sous le titre « Contrôle du trajet (Melina) » ; Conforme en pastille neutre (TRAME, décision 6),
    Non conforme en Chaud. Les écarts sont des constats de MIHA, à part, « à vérifier dans Melina ». 8 règles (§ 5), type comparé par ID.
D6. Accès sans contrôle ajouté (§ 8) ; étage d'un lieu du trajet ouvert sans présélection (cadre 5). D7. 88 contrôles : lien Melina sans icône, cas vides dans les titres.
## 2. Fichiers et variables
Nouveau rounds/ENV/CODE/env_circuits.py sur le modèle d'env_points.py : P = 'evl', ECRANS = {'Scr_EnvCircuits': circuits}, F.ecran('Scr_EnvCircuits', P, tete + filt + liste
+ circ + ctrl + aff + pied, fil, PREP) ; import dans T25/CODE/t25_assemble.py ; retouches § 8 livrées avec l'écran. gEnvCirc = ID de la ligne Melina-Routing choisie ;
gEnvCircFiltre = actifs | ecart | brouillon | archive | tous (vide = défaut).
## 3. Collections (PREP = If(gEnvEtat <> "pret", LIRE); colEnvEt; colEnvCircAff; colEnvCirc; CHOIX — dans cet ordre)
```
ClearCollect(colEnvEt, ForAll(colEnvEtape As e, With({lieu: Coalesce(e.'Local intermédiaire'.Value, e.'Code du local intermédiaire (historique)')}, {Id: e.ID,
  CircId: e.'Circuit logistique'.Id, Ordre: e.'Ordre de passage', Nom: e.'Nom de l''étape', TypeEt: e.'Type d''étape', LieuId: e.'Local intermédiaire'.Id, Lieu: lieu,
  Site: First(Split(lieu, "/")).Value, Desc: e.Description})));
ClearCollect(colEnvCircAff, ForAll(Filter(colEnvFluxSrc, Actif) As f, With({x: LookUp(colEnvRout As z, z.ID = f.'Circuit logistique'.Id), bu: LookUp(colEnvBU As b,
  b.Id = f.'BU d''origine'.Id), ty: LookUp(colEnvType As t, t.ID = f.'Type de déchet'.Id)}, With({autre: !IsBlank(x.'Type de déchet'.Id) && f.'Type de déchet'.Id <>
  x.'Type de déchet'.Id, cl: ty.'Classe réglementaire'.Value}, {CircId: f.'Circuit logistique'.Id, CircOk: !IsBlank(x.ID), BuId: f.'BU d''origine'.Id,
  BU: Coalesce(bu.Title, f.'BU d''origine'.Value), Site: Coalesce(bu.Site, First(Split(f.'BU d''origine'.Value, "/")).Value), TypeId: f.'Type de déchet'.Id,
  TypeNom: Coalesce(ty.Title, f.'Type de déchet'.Value), Classe: cl, PointId: f.'Point de dépôt'.Id, Point: f.'Point de dépôt'.Value, Autre: autre,
  Rang: If(autre && cl = "B2", 0, autre, 1, 2)}))));
ClearCollect(colEnvCirc, ForAll(colEnvRout As r, With({e: Filter(colEnvEt, CircId = r.ID), a: Filter(colEnvCircAff, CircId = r.ID), act: Coalesce(r.Actif, false),
  dep: Coalesce(r.'Point de départ du circuit'.Value, r.'Code du point de départ (historique)'), enl: Coalesce(r.'Zone d''enlèvement'.Value,
  r.'Code du local d''enlèvement (historique)'), st: r.'Statut du circuit'.Value, ct: r.'État de conformité'.Value, it: Coalesce(r.'Transfert intersites', false),
  ito: Coalesce(r.'Transfert intersites approuvé', false), pa: CountRows(Filter(colEnvRout As z, z.'Code du circuit' = r.'Code du circuit' &&
  z.'Statut du circuit'.Value = "Publié" && z.Actif))}, With({s0: First(Split(dep, "/")).Value, s1: First(Split(enl, "/")).Value},
 With({e1: !IsEmpty(Filter(a, Autre)), e2: ct = "Non conforme" || (act && st = "Publié" && (IsBlank(ct) || ct = "Non vérifié")),
  e3: (act && !IsBlank(r.'Date de fin de validité') && r.'Date de fin de validité' < Today()) || (!IsEmpty(a) && !IsBlank(r.'Date de début de validité') &&
      r.'Date de début de validité' > Today()), e4: !IsEmpty(a) && (!act || st <> "Publié"), e5: pa > 1, e7: CountRows(Distinct(e, Ordre)) < CountRows(e),
  e6: IsBlank(r.'Point de départ du circuit'.Id) || IsBlank(r.'Zone d''enlèvement'.Id) || !IsEmpty(Filter(e, IsBlank(LieuId))),
  e8: (it && !ito) || (!it && !IsBlank(s0) && ((!IsBlank(s1) && s1 <> s0) || !IsEmpty(Filter(e, !IsBlank(Site) && Site <> s0)) ||
      !IsEmpty(Filter(a, !IsBlank(Site) && Site <> s0))))},
 {Id: r.ID, Code: Coalesce(r.'Code du circuit', "sans code"), Nom: r.'Nom du circuit', Rev: r.'Numéro de révision', Statut: Coalesce(st, "statut non renseigné"),
  Actif: act, TypeId: r.'Type de déchet'.Id, TypeNom: r.'Type de déchet'.Value, Debut: r.'Date de début de validité', Fin: r.'Date de fin de validité',
  DepId: r.'Point de départ du circuit'.Id, Dep: dep, EnlId: r.'Zone d''enlèvement'.Id, Enl: enl, Site: s0, Desc: r.Description, Ctrl: ct,
  CtrlLe: r.'Date du contrôle de conformité', CtrlDet: r.'Détails du contrôle de conformité', Inter: it, InterOk: ito, NbPubAct: pa, NbEt: CountRows(e),
  NbRev: CountRows(Filter(colEnvRout As z, z.'Code du circuit' = r.'Code du circuit')), NbAff: CountRows(a), NbAutre: CountRows(Filter(a, Autre)),
  NbAutreB2: CountRows(Filter(a, Rang = 0)), NbBu: CountRows(Distinct(a, BuId)), NbPts: CountRows(Distinct(Filter(a, !IsBlank(PointId)), PointId)),
  E1: e1, E2: e2, E3: e3, E4: e4, E5: e5, E6: e6, E7: e7, E8: e8,
  NbEc: If(e1,1,0) + If(e2,1,0) + If(e3,1,0) + If(e4,1,0) + If(e5,1,0) + If(e6,1,0) + If(e7,1,0) + If(e8,1,0)})))))
```
Aucun SortByColumns sur colEnvRout/colEnvEtape (il exigerait les noms internes) : seules les collections locales sont triées. 30 × 10 = 300 étapes ≪ 2000.
## 4. Filtres, liste, choix
FILTRE = Switch(gEnvCircFiltre, "ecart", Filter(colEnvCirc, NbEc > 0), "brouillon", Filter(colEnvCirc, Statut = "Brouillon"), "archive", Filter(colEnvCirc,
  Statut = "Archivé"), "tous", colEnvCirc, Filter(colEnvCirc, Actif)) ; CI = LookUp(colEnvCirc, Id = gEnvCirc) ; LISTE = SortByColumns(FILTRE, "Site", SortOrder.Ascending, "Code", SortOrder.Ascending, "Rev", SortOrder.Descending)
CHOIX = If(IsBlank(gEnvCircFiltre), Set(gEnvCircFiltre, If(IsEmpty(Filter(colEnvCirc, Actif)), "tous", "actifs"))); If(!IsBlank(gEnvCirc) && gEnvCirc in colEnvCirc.Id &&
  !(gEnvCirc in FILTRE.Id), Set(gEnvCircFiltre, "tous")); If(IsBlank(gEnvCirc) || !(gEnvCirc in FILTRE.Id), Set(gEnvCirc, First(LISTE).Id)) — Back() garde filtre et choix.
Puces (dessin des evp_lblF*), y 148, 142 × 26, x = 72 + 150 × i, OnSelect = Set(gEnvCircFiltre, "<clé>"); Set(gEnvCirc, First(LISTE).Id) : evl_lblFactifs « Actifs (n) »
Actif · evl_lblFecart « Avec écart (n) » NbEc > 0 · evl_lblFbrouillon « Brouillons (n) » Statut = "Brouillon" · evl_lblFarchive « Archivés (n) » Statut = "Archivé" ·
evl_lblFtous « Tous (n) » CountRows(colEnvCirc). Test : 1 · 1 · 0 · 0 · 1.
## 5. Écarts retenus (par révision ; texte de evl_lblEcarts ; valeur attendue sur les données de test du 11/12)
| # | Règle (§ 3) | Texte affiché (• …) | Test |
|---|---|---|---|
| E1 autre type | NbAutre > 0 | « 12 affectations sur 16 d'un autre type que PMC (dont 3 de classe B2) : le contrôle du trajet ne vaut que pour PMC. » | vrai : 12/16 ; 3 B2 (DASRI A/N00, A/N05, cytotoxiques A/N03) si la classe est saisie dans Melina-Type |
| E2 contrôle | Non conforme ; ou publié, actif, état vide ou Non vérifié | « Contrôle du trajet enregistré « Non conforme » dans Melina. » / « Circuit publié et actif, trajet non vérifié dans Melina. » | faux (Conforme) |
| E3 validité | actif et fin < aujourd'hui ; ou affectations et début > aujourd'hui | « Validité terminée le jj/mm/aaaa, circuit encore actif. » / « Validité à partir du jj/mm/aaaa, affectations déjà rattachées. » | faux (début 03/12) |
| E4 révision hors service | affectations actives et (inactif ou statut ≠ Publié) | « n affectations actives sur une révision brouillon / archivée / inactive. » | faux |
| E5 révisions concurrentes | NbPubAct > 1 | « n révisions publiées et actives pour le code … » | faux (1 ligne) |
| E6 lien HEL-ISE | départ, enlèvement ou local d'étape sans ID | « Lieu du trajet sans lien HEL-ISE : code historique ou nom de l'étape affiché. » | faux (574, 59006, 9121) |
| E7 ordre en double | Distinct(Ordre) < NbEt | « Plusieurs étapes au même ordre de passage. » | faux |
| E8 intersites | déclaré non approuvé ; ou sites (1er segment : départ, enlèvement, étapes, BU) différents non déclaré | « Transfert intersites déclaré, non approuvé dans Melina. » / « Trajet ou BU sur plusieurs sites, transfert intersites non déclaré. » | faux (tout CHJ) |
Formule : "Écarts relevés par MIHA (constats sur les colonnes lues, à vérifier dans Melina) :" & Char(10) & If(CI.NbEc = 0, "aucun écart sur cette révision.",
Concat(Filter(Table({k: CI.E1, t: …}, …, {k: CI.E8, t: …}), k), "• " & t, Char(10))) ; pluriels par If(n > 1, …). Test : NbEc = 1 (E1). Informations, pas des écarts : « trajet direct, aucune étape » (NbEt = 0), « aucune affectation active », « n révisions de ce code » (NbRev > 1).
## 6. Grille et contrôles de premier niveau (V = gEnvEtat = "pret" ; W = V && !IsBlank(CI.Id) ; tailles en points, couleurs gPal)
| Contrôle | x, y, w, h | Style | Texte / formule (test) |
|---|---|---|---|
| evl_lblTitre | 72, 92, 760, 34 | 18 semi-gras, Heading1 | « Environnement · circuits logistiques » |
| evl_lblSous | 72, 124, 1278, 20 | 10 Encre2 | "Lecture seule de Melina-Routing (une ligne = une révision) et Melina-Routing-Step. Les points de dépôt des BU ne sont pas des étapes du trajet. Affectations actives sans circuit : " & CountRows(Filter(colEnvCircAff, !CircOk)) & "." & If(Max(CountRows(colEnvRout), CountRows(colEnvEtape)) >= ProjLimiteLignes, " Attention : limite de lecture atteinte, liste peut-être incomplète.", "") (test : 0) |
| A · F.section 'Liste' | 72, 184, 352, 494 | rect + titre, V | "Circuits · " & CountRows(FILTRE) & " sur " & CountRows(colEnvCirc) (« Circuits · 1 sur 1 ») |
| evl_galCirc | 88, 226, 320, 440 | ligne 66 (6,7 visibles) | LISTE ; AccessibleLabel « Circuits logistiques » (§ 7) |
| evl_lblCircVide | 88, 230, 320, 40 | 10 Encre2, V && IsEmpty(FILTRE) | If(IsEmpty(colEnvCirc), "Aucune ligne dans Melina-Routing.", "Aucun circuit pour ce filtre.") |
| B · F.section 'Circ' | 436, 184, 400, 494 | rect + titre, V | If(IsBlank(CI.Id), "Aucun circuit à afficher", "Circuit " & CI.Code & " · révision " & CI.Rev) |
| evl_lblNom | 452, 218, 368, 22 | 10 semi-gras, W, info-bulle | CI.Nom (« PMC – CHJ regroupement A/N02/004 ») |
| evl_lblInfo | 452, 242, 368, 34 | 9 Encre2, 2 lignes, W | CI.Statut & If(CI.Actif, " · actif", " · inactif") & " · " & If(IsBlank(CI.Debut), "début de validité non renseigné", IsBlank(CI.Fin), "valide depuis le " & Text(CI.Debut, "dd/mm/yyyy"), "valide du " & Text(CI.Debut, "dd/mm/yyyy") & " au " & Text(CI.Fin, "dd/mm/yyyy")) & Char(10) & If(!CI.Inter, "Pas de transfert intersites", CI.InterOk, "Transfert intersites approuvé dans Melina", "Transfert intersites déclaré, non approuvé dans Melina") & If(CI.NbRev > 1, " · " & CI.NbRev & " révisions de ce code (filtre Tous)", "") |
| evl_lblType | 452, 278, 368, 22 | 10, lien si CI.TypeId (AccentTexte, souligné, TabIndex 0) | "Type de déchet du circuit : " & Coalesce(CI.TypeNom, "non renseigné") & If(IsBlank(CI.TypeId), "", " · fiche du flux") ; OnSelect If(!IsBlank(CI.TypeId), Set(gEnvType, CI.TypeId); Navigate(Scr_EnvFicheFlux, ScreenTransition.None)) |
| evl_lblDesc | 452, 302, 368, 36 | 9 Encre2, 2 lignes, info-bulle = texte entier | If(IsBlank(CI.Desc), "Description : non renseignée dans Melina.", "Description (Melina) : " & CI.Desc) |
| evl_lblTrajT | 452, 344, 368, 20 | 10 semi-gras, W | "Trajet dans l'ordre de passage · " & If(CI.NbEt = 0, "trajet direct, aucune étape", CI.NbEt & If(CI.NbEt > 1, " étapes", " étape")) |
| evl_galTrajet | 452, 368, 368, 258 | ligne 40 (6,5 visibles ; 12 au défilement) | § 7 ; AccessibleLabel "Trajet du circuit " & CI.Code |
| F.lien 'Melina', sans icône | 446, 636, 160 | evl_lblMelina, evl_btnMelina, V | « Ouvrir Melina » ; Launch(MELINA, {}, LaunchTarget.New) (aucun paramètre lu par Melina) |
| F.lien 'Retour' | 616, 636, 210 | evl_lblRetour, evl_btnRetour, V | « Retour à l'écran précédent » ; Back(ScreenTransition.None) |
| C1 · F.section 'Ctrl' | 848, 184, 502, 240 | rect + titre, W | « Contrôle du trajet (Melina) » |
| evl_lblCtrlEtat | 864, 222, 150, 26 | 10 semi-gras centré, bord 1 | Coalesce(CI.Ctrl, "Non renseigné") ; Conforme : Encre, bord TraitFort ; Non conforme : fond Chaud, encre RGBA(26, 18, 6, 1) ; Non vérifié / Non renseigné : Encre2, bord TraitFort tireté (« Conforme ») |
| evl_lblCtrlLe | 1024, 224, 310, 22 | 9 | If(IsBlank(CI.CtrlLe), "aucune date de contrôle dans Melina", "enregistré le " & Text(CI.CtrlLe, "dd/mm/yyyy")) & If(IsBlank(CI.TypeNom), "", " · vaut pour le type " & CI.TypeNom) |
| evl_lblCtrlDet | 864, 254, 470, 48 | 9 Encre2, 3 lignes, info-bulle | If(IsBlank(CI.CtrlDet), "Détails du contrôle : non renseignés dans Melina.", "Détails (Melina) : " & CI.CtrlDet) |
| evl_lblEcarts | 864, 306, 470, 84 | 9, haut, Overflow.Scroll, PaddingLeft 8, bord 1 Chaud si NbEc > 0, sinon Trait | § 5 |
| evl_lblQual | 864, 394, 470, 22 | 10 lien, W && CI.E1 | « Affectations d'un autre type que leur circuit : qualité des données › » ; Set(gEnvQual, "autre"); Navigate(Scr_EnvQualite, ScreenTransition.None) |
| C2 · F.section 'Aff' | 848, 436, 502, 242 | rect + titre, W | If(CI.NbAff = 0, "Desservi (Melina-Flow) · aucune affectation active sur cette révision", "Desservi (Melina-Flow) · " & CI.NbAff & " affectations · " & CI.NbBu & " BU · " & CI.NbPts & " points de dépôt") |
| evl_lblH0 / H1 / H2 | 864 / 950 / 1238, 472, 80 / 282 / 96, 18 | 9 Encre2, W && CI.NbAff > 0 | « BU (fiche) » / « Type de déchet (≠ : autre type que le circuit) » / « Point de dépôt » |
| evl_galAff | 864, 492, 470, 178 | ligne 34 (5 visibles) | SortByColumns(Filter(colEnvCircAff, CircId = gEnvCirc), "Rang", SortOrder.Ascending, "BU", SortOrder.Ascending, "TypeNom", SortOrder.Ascending) |
| evl_lblPied | 72, 690, 1278, 20 | 9 Encre2, V | « Sources : Melina-Routing, Melina-Routing-Step, Melina-Flow, Melina-Type (classe), Helora - Business Units. MIHA n'écrit rien dans Melina ; l'état du contrôle est celui de Melina. Aucun nom de personne n'est affiché. » |
Fil d'Ariane : F.FIL0 + [('"Circuits logistiques"', None)] → « Environnement › Tableau de bord › Circuits logistiques » (3 éléments, comme Points). Communs de F.ecran : bandeau « Données Melina de test », états lecture/erreur, Réessayer (LIRE puis PREP), en-tête, rail, chargement.
## 7. Modèles de galeries (enfants, hors compte de premier niveau)
- evl_galCirc (320) : evl_rectCircSel 0,0,320,62 (sélection comme evp_rectPtSel, ThisItem.Id = gEnvCirc) ; evl_lblCircCode 12,4,196,22 (11 semi-gras) Code & " · rév. " &
  Rev ; evl_lblCircEc 212,6,96,20 (9 semi-gras centré, bord Chaud si NbEc > 0, sinon TraitFort) If(NbEc = 0, "aucun écart", NbEc & " écart(s)") ; evl_lblCircDet 12,27,296,18
  (9 Encre2) Coalesce(TypeNom, "type non renseigné") & " · " & Statut & If(Actif, " · actif", " · inactif") & " · " & NbEt & " étape(s) · " & NbAff & " affectation(s)" ;
  evl_lblCircCtrl 12,44,296,18 (9 Encre2) "Contrôle du trajet : " & Coalesce(Ctrl, "Non renseigné") & If(IsBlank(CtrlLe), "", " le " & Text(CtrlLe, "dd/mm/yyyy")) &
  If(NbRev > 1, " · " & NbRev & " révisions", "") ; evl_btnCirc 0,0,320,62 Set(gEnvCirc, ThisItem.Id), libellé : code, révision, statut, contrôle du trajet, écarts.
- evl_galTrajet, Items :
```
With({c: CI, e: SortByColumns(Filter(colEnvEt, CircId = gEnvCirc), "Ordre", SortOrder.Ascending, "Id", SortOrder.Ascending)}, With({n: CountRows(e) + 2},
 ForAll(Sequence(n) As k, With({s: If(k.Value > 1 && k.Value < n, Index(e, k.Value - 1))},
 With({lieu: Switch(k.Value, 1, c.Dep, n, c.Enl, s.Lieu), lien: Switch(k.Value, 1, !IsBlank(c.DepId), n, !IsBlank(c.EnlId), !IsBlank(s.LieuId))},
 With({cle: Concat(FirstN(Split(lieu, "/"), 3), Value, "/")},
 {N: k.Value, Dernier: k.Value = n, Lien: lien, Lieu: Coalesce(lieu, s.Nom, "lieu"), Note: If(lien, "", IsBlank(lieu), " (non renseigné)", " (code historique)"),
  Role: Switch(k.Value, 1, "Départ · point de départ du circuit", n, "Enlèvement · zone d'enlèvement", "Étape · ordre " & s.Ordre & " · " & Coalesce(s.TypeEt, "type non renseigné")),
  Info: If(k.Value > 1 && k.Value < n, s.Nom & If(IsBlank(s.Desc), "", " · " & s.Desc), ""), Cle: cle, BuId: LookUp(colEnvBU, Title = cle).Id}))))))
```
  evl_lblTrN 0,6,28,28 (10 semi-gras centré, bord TraitFort, fond Selection au départ et à l'enlèvement) N ; evl_rectTrFil 13,34,2,6 (TraitFort, si !Dernier) ; evl_lblTrLieu
  40,0,328,22 (10 semi-gras) Lieu & Note, couleur If(!Lien, Chaud, IsBlank(BuId), Encre, AccentTexte), souligné et TabIndex 0 si BuId, OnSelect If(!IsBlank(ThisItem.BuId),
  Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvEtage, ScreenTransition.None)), info-bulle If(IsBlank(BuId), "Étage " & Cle & " absent de la liste des BU", "Ouvrir l'étage "
  & Cle) ; evl_lblTrRole 40,21,328,18 (9 Encre2) Role, info-bulle Info (nom et Description de l'étape).
- evl_galAff (470) : evl_lblAffBu 0,0,80,34 (10 semi-gras, lien) BU → Set(gEnvSel, ThisItem.BuId); Navigate(Scr_EnvFicheBU, …) ; evl_lblAffType 86,0,230,34 (9, 2 lignes,
  lien) If(Autre, "≠ ", "") & TypeNom, Chaud si Autre sinon AccentTexte → Set(gEnvType, ThisItem.TypeId); Navigate(Scr_EnvFicheFlux, …), info-bulle « type différent de celui
  du circuit : à vérifier dans Melina » ; F.puce_classe('evl_lblAffClasse', 322, 8) ; evl_lblAffPt 374,0,96,34 (9, lien) Coalesce(Point, "—") → Set(gEnvPtFiltre, "tout");
  Set(gEnvPoint, ThisItem.PointId); Navigate(Scr_EnvPoints, …).
## 8. Accès depuis les autres écrans (aucun contrôle ajouté ; comptes inchangés)
ALLER (ligne d'une galerie sur colEnvFlux) = If(!IsBlank(ThisItem.CircuitCode), Set(gEnvCirc, LookUp(colEnvFluxSrc As f, f.Actif && f.'BU d''origine'.Id = ThisItem.BuId &&
f.'Type de déchet'.Id = ThisItem.TypeId && f.'Point de dépôt'.Id = ThisItem.PointId).'Circuit logistique'.Id); Set(gEnvCircFiltre, Blank()); Navigate(Scr_EnvCircuits, ScreenTransition.None)) : révision exacte, FLUX intact.
- env_tdb.py, circuits() : env_lblCircM passe de txt() à lbl(), même texte et même place (116, 626, 380, 24) ; Color AccentTexte, Underline, TabIndex 0, HoverFill Survol,
  PressedFill Actif, AccessibleLabel « Ouvrir l'écran des circuits logistiques », OnSelect = Set(gEnvCirc, First(Filter(colEnvRout, Actif)).ID); Set(gEnvCircFiltre, Blank());
  Navigate(Scr_EnvCircuits, ScreenTransition.None). Pas de « › » (le texte remplit les 380 px). TdB : 114 ; LIRE et FLUX intacts.
- env_fiches.py, fiche flux : evf_lblBuCirc reçoit OnSelect = ALLER, souligné et TabIndex 0 si CircuitCode, couleur If(AUTRE, Chaud, AccentTexte) ; evf_btnBu passe de 788
  à 360 de large (ne couvre plus la colonne Circuit, x 370). Fiche flux : 92 inchangé. env_points.py : evp_lblFCirc, même retouche (evp_btnF couvre 0-300, Circuit à 528) ; 78.
- Inchangés : fiche BU (evb_btnAff couvre la ligne ; 100 contrôles), Scr_EnvEtage (eve_lblFCirc reste du texte), ligne « À surveiller » des circuits (→ Qualité).
## 9. Compte et recette sur les données de test
Communs 51 (Scr_EnvPoints : 78 − 27 propres) + tête 2 + puces 5 + A 4 + B 12 (section 2, nom, info, type, description, titre du trajet, galerie, Melina 2, Retour 2)
+ C1 7 + C2 6 (section 2, en-têtes 3, galerie) + pied 1 = 88 ≤ 90. Enfants : 6 + 4 + 4.
Attendu : liste « CIR-CHJ-PMC-001 · rév. 1 » [1 écart] / « PMC · Publié · actif · 1 étape · 16 affectations » / « Contrôle du trajet : Conforme le 04/12/2026 ».
B : « Publié · actif · valide depuis le 03/12/2026 » / « Pas de transfert intersites » ; trajet 1 CHJ/A/N02/004 « Départ · point de départ du circuit » (lien
étage CHJ/A/N02), 2 CHJ/CU/S-1/001 « Étape · ordre 10 · Local poubelle », 3 CHJ/PKG/S-2/011 « Enlèvement · zone d'enlèvement ». C1 : « Conforme » ·
« enregistré le 04/12/2026 · vaut pour le type PMC » ; écart E1 seul ; lien Qualité visible. C2 : « 16 affectations · 8 BU · 9 points de dépôt » ; d'abord
3 B2 d'un autre type (A/N00 DASRI, A/N03 cytotoxiques, A/N05 DASRI), puis 9 d'un autre type, puis 4 PMC (A/N00, A/N02, A/N03, B/N02). Sans circuit : 0. Charge : 30 lignes Routing × 10 étapes (liste et trajet au défilement, aucune délégation, aucun appel SharePoint par ligne).
## 10. À vérifier au codage, reporté, rejeté
À vérifier en Studio après l'actualisation : noms affichés exacts des 6 colonnes (DONNEES_TR4 l. 14 écrit « Détails du contrôle », le cadre 'Détails du contrôle de
conformité' : un seul endroit à corriger, colEnvCirc.CtrlDet) ; valeur affichée des recherches HEL-ISE = Title (574, 59006, 9121) ; date de fin vide sur la ligne de test ;
BU CHJ/CU/S-1 et CHJ/PKG/S-2 dans Helora - Business Units (sinon texte simple) ; colonnes nouvelles non vides dans colEnvRout/colEnvEtape (sélection explicite des colonnes).
Reporté : Melina-History (trajet modifié ou vérifié, révisions ; jamais ActorIdentifier ni ActorDisplayName) ; date et justification intersites ; colonnes d'exploitation et
Team/Constraints/OpsNotes ; nom HEL-ISE des lieux (« compacteur 1 ») ; choix de révision par code ; présélection du local dans l'étage ; lien circuit de la fiche BU et de
l'étage ; contrôle du « premier circuit » (gEnv.CircCode) dans les fiches BU et flux, NbCirc du TdB qui compte des révisions, « Tronque » sans Routing ni Step (TdB gelé) ;
lien Melina avec code du circuit. Au propriétaire de Melina : un Brouillon peut-il être actif ? les étapes et affectations suivent-elles une nouvelle révision ?
Rejeté : « contrôle antérieur au début de validité » (contrôler avant la mise en service est normal) ; date d'effet des affectations (2 lignes sur 16) ; « point absent du
trajet » (Melina n'y met pas les points : 9 fausses alertes sur 9) ; Statut et Actif discordants (sens non confirmé) ; « circuit sans affectation » (information) ; carte du
trajet, recherche texte, toute écriture.
## Résumé
1. Scr_EnvCircuits (evl_) : 5 puces (Actifs par défaut), liste des révisions (A), circuit et trajet (B), contrôle et écarts (C1), BU desservies (C2) ; 88 contrôles.
2. Trois collections locales (colEnvEt, colEnvCircAff, colEnvCirc), jointes par ID de ligne ; LIRE et FLUX intacts ; trajet calculé dans Items.
3. Trajet Départ → étapes ('Local intermédiaire', ordre de passage) → Enlèvement ; chaque lieu ouvre son étage si la BU existe, sans présélection.
4. « Contrôle du trajet (Melina) » : état en toutes lettres (Conforme neutre), date, détails ; 8 écarts de MIHA à part ; test : 1 écart (12/16, dont 3 B2).
5. Accès sans contrôle ajouté : env_lblCircM du TdB, evf_lblBuCirc (evf_btnBu réduit à 360), evp_lblFCirc ; fiche BU et étage inchangés.
6. Reporté : Melina-History, colonnes d'exploitation et Team/Constraints/OpsNotes, date et justification intersites, choix de révision, présélection d'étage.
