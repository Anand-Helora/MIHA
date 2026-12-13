# INC-1, table A : changements hors de rounds/INC/CODE/A/ (à appliquer par le coordinateur)

Rien n'a été écrit hors de ce dossier. Les trois changements de fichiers ci-dessous ont été appliqués et essayés sur une copie
(`/tmp/inc_a_essai`) par `correctifs_inc_a.py` (mêmes textes, remplacements exacts, une occurrence) et `essai_inc_a.py`.
Syntaxe : générateurs en-US ; `t25_assemble` produit App.Formulas.fr.pfx par `to_fr` (règle F01 du contrôleur).
Après arbitrage (13/12, 01 h) : §1 à §3 inchangés ; le bloc de A se place avant le §2 de B (rail -> Scr_IncAccueil, « juste avant `return app` ») ; §6 mis à jour. Essai croisé A + B sur copie /tmp/inc_ab : chaîne, barrière (0 bloquant), verif_studio, 7 essais : OK.
Après relecture (13/12, 01 h 45) : §1 à §3 déjà appliqués par le coordinateur ; constats 3, 4, 7, 8, 9 dans inc_a.py seul, rien d'autre à changer hors de A/. Essai sur copie /tmp/inc_a_essai : 326 constats, 0 bloquant, verif_studio et 7 essais OK.
Après collage Studio (13/12, 02 h 34) : coupe en galeries imbriquées (WrapCount plafonne à 10), IncBoite prend un 10e paramètre n, lignes d'état en une étiquette ; dans inc_a.py seul, rien à changer hors de A/. Essai sur copie : 326 constats, 0 bloquant, verif_studio et 7 essais OK.

## 1. rounds/T25/CODE/t25_assemble.py, fonction assemble(), fin (l.161-164)
Le module A est branché comme l'Environnement : avant la passe finale (TabIndex, DisplayMode, ChaudTexte posés par elle).

Avant :
```python
        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    return app
```
Après :
```python
        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    # Sécurité incendie, lot INC-1, table A (rounds/INC/CODE/A/inc_a.py) : App.Formulas (MenuMetiers, emblème et icône flamme, bloc INC),
    # Scr_Pole et Scr_Site en métier « incendie », écran Scr_IncCoupe ; avant la passe finale, comme l'Environnement
    s = importlib.util.spec_from_file_location('inc_a', racine / 'rounds/INC/CODE/A/inc_a.py')
    mi = importlib.util.module_from_spec(s)
    s.loader.exec_module(mi)
    (app / 'screens' / f'{mi.ECRAN}.yaml').write_text(mi.scr(), encoding='utf-8')
    for nom, fn in (('Scr_Pole', mi.pole), ('Scr_Site', mi.site)):
        f = app / 'screens' / f'{nom}.yaml'
        f.write_text(fn(f.read_text(encoding='utf-8')), encoding='utf-8')
    en = (app / 'App.Formulas.en.pfx').read_text(encoding='utf-8')
    assert mi.to_fr(en) == (app / 'App.Formulas.fr.pfx').read_text(encoding='utf-8'), 'App.Formulas.fr.pfx ne suit plus .en.pfx'
    en = mi.formules(en)
    (app / 'App.Formulas.en.pfx').write_text(en, encoding='utf-8')
    (app / 'App.Formulas.fr.pfx').write_text(mi.to_fr(en), encoding='utf-8')
    return app
```

## 2. rounds/T25/data/colonnes_sources.txt, à la fin du fichier
La liste lue par le module (colonnes de rounds/INC/CODE/COLONNES_EXTINCTEURS.md), pour que le contrôleur connaisse ses colonnes.
Ajouter :
```
# Liste lue par le module Sécurité incendie (REST, lecture seule, 12/12/2026 23 h 40 ; rounds/INC/CODE/COLONNES_EXTINCTEURS.md ; aucune colonne indexée)
## Helora - Extincteurs|296|vtrue
Title|Titre|Text||
BU|BU|Lookup||
Local|Local|Number||
Typedextincteur|Type d'extincteur|Choice||Inconnu~À vérifier~Mousse~CO2~Poudre
Statut|Statut|Choice||Ok~Nok~Disparu
Dateinstallation|Date installation|Text||
Datedep_x00e9_remption|Date de péremption|Text||
Datederniercontr_x00f4_le|Date dernier contrôle|Text||
EtatPhysique|Etat Physique|Choice||Valide~Coup~Percuté
Benor|Benor|Choice||Lisible~Illisible~Inconnu
Cartouche|Cartouche|Choice||Lisible~Illisible~Inconnu
Souscat_x00e9_gorie|Sous catégorie|Choice||Standard~50 Kg~Anti-Magnétique~Fury
Expir_x00e9__x003f_|Expiré?|Choice||Non~Oui
Picture|Picture|Thumbnail||
Photo_Benor|Photo_Benor|Thumbnail||
Commentaire|Commentaire|Note||
_x00c9_quipement_x0020_patrimoni|Équipement patrimonial|Lookup||
ID|ID|Counter|L|
Modified|Modifié|DateTime|L|
Created|Créé|DateTime|L|
```

## 3. rounds/T25/CODE/controle_complet.py, l.87 (INUTILISES_STUDIO)
La liste devient une source de l'appli (SPEC §2) : elle n'est plus « déclarée inutilisée » (sinon règle D04, bloquante).

Avant : `'Helora - Document Management System', 'Helora - Documents Indice Management', 'Helora - Extincteurs',`

Après : `'Helora - Document Management System', 'Helora - Documents Indice Management',`

## 4. Ce que formules() change dans App.Formulas (fait par l'assemblage, rien à recopier à la main)
Trois remplacements exacts dans l'en-US, puis le bloc INC ajouté à la fin (en FR : `sortie/App.Formulas.INC.fr.pfx`, 16 définitions).
- MenuMetiers, avant : `{Cle: "incendie", Titre: "Sécurité incendie", Ico: "extincteur", Desc: "Extincteurs ; plans d'évacuation, hydrants et centraux à venir. En préparation.", Site: true, Pret: false, Groupe: 1, Ordre: 2}`
- après : `{Cle: "incendie", Titre: "Sécurité incendie", Ico: "flamme", Desc: "Extincteurs, en lecture seule. Plans d'évacuation, hydrants et détection : lot suivant.", Site: true, Pret: true, Groupe: 1, Ordre: 2}`
- Emblemes (emblème du rail et de l'en-tête), avant : `{k: "incendie", d: "M9 21V11a3 3 0 0 1 6 0v10zM12 8V5M10 5h6l1.5 1.5M10 5a3.5 3.5 0 0 0-3.5 3.5V14", a: "M9 15h6"}`
- après : la flamme de la maquette (`maquette/inc/icones.py` l.41, d = contour, a = flamme intérieure en accent) :
  `{k: "incendie", d: "M12 21.5c-3.9 0-6.8-2.7-6.8-6.4 0-2.6 1.3-4.4 2.7-6.1.3 1.5 1 2.6 2.1 3.2-.2-3.7 1.4-6.9 4.2-9.2.3 2.6 1.6 4.3 3 6 1.4 1.7 2.6 3.5 2.6 6.1 0 3.7-3 6.4-7.8 6.4z", a: "M12 21.5c-1.9 0-3.2-1.3-3.2-3 0-1.9 1.5-3 2.2-4.8 1 .8 1.6 1.6 1.8 2.6.5-.6.8-1.3.9-2.1 1.2 1 2.2 2.3 2.2 4.2 0 1.8-1.5 3.1-3.9 3.1z"}`
- IcoTab : une ligne `{k: "flamme", d: …contour…}` insérée après `{k: "extincteur", d: "M9 9a3 3 0 0 1 6 0v12H9zM12 6V4h4l2 3M10 4h2M9 13h6"},`.
- Bloc INC : TInc, IncVide, IncFichesEssai, IncNature, IncMotif, IncSymD, IncSym, IncBoite, IncPuce, PictosInc (copie de
  `maquette/inc/icones/PictosInc.fr.pfx`, TOURS = 1), IncPicto, IncHeure, IncLocauxTexte, IncCharger, IncOuvrir, IncCoupe.
Non changé : GardeImg (la page de garde garde l'extincteur sur son nœud « Sécurité incendie ») ; tools/miha.py (METIERS) et
tools/miha_t12.py (EMBLEMES) : la chaîne v4-v10 et ses 7 essais restent identiques.

## 5. Dans Studio (coordinateur), dans cet ordre
1. Ajouter la source de données SharePoint `Helora - Extincteurs` (site masterplan). Sans elle, IncCharger ne compile pas et
   tout App.Formulas est refusé.
2. Coller App.Formulas.fr.pfx de l'appli assemblée, puis Scr_Pole, Scr_Site, Scr_IncCoupe, et les trois écrans de la table B
   (Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee : Scr_Pole, Scr_Site et Scr_IncCoupe y naviguent).
3. Relever le vérificateur (départ 0/0/0/9/0) et la complexité de Scr_IncCoupe, Scr_Pole, Scr_Site.

## 6. Pour la table B (ce que A fournit, au-delà du contrat §3 ; état après l'arbitrage du 13/12)
- colIncExt : colonnes du contrat, plus Site, Modif (modifiée après le jour de sa création), Installation, Peremption, Controle (textes de
  la liste) et Lien (arbitrage 1 : `"https://helorabe.sharepoint.com/sites/masterplan/Lists/Helora%20%20Extincteurs/DispForm.aspx?ID=" & s.ID`).
- colIncBU (arbitrage 2) : une ligne par BU, Id, Title, Pole, Site, Bloc, Etage, N (locaux existants), Calc (date des totaux de la nuit),
  RF, PdO, PdR, RxO, RxR ; gIncBuEtat « lecture », « lu », « partiel » (limite de lignes) ou « erreur » (colIncBU vidée). Lire colIncBU,
  jamais colBU ; sans « lu » : « Totaux de la nuit non lus ».
- IncOuvrir() (relit après LocRelireMinutes = 10, arbitrage 8), IncHeure(x) (« 12/12/2026 à 13 h 10 », arbitrage 3), IncMotif(statut,
  expire, etat, benor, cart), IncBoite(k, w, h, gx, fond, bord, ep, coul, etoile, n) (n > 0 : nombre dessiné après le glyphe ; 0 sinon) ; colIncEtages (Site, Bloc, Etage, Tot, Dis, Expi, Aut,
  Ok, Sans, Modif, Ess, EssDis, Locaux), colIncSites, colIncPoles, colIncSiteLoc ; gIncErreur. colIncSrc et colIncBUSrc sont vidées.
- « À vérifier » (arbitrage 9) : toute fiche dont la nature n'est pas V, sans statut comprise (Verif des cases de la coupe).
- Avant Navigate(Scr_IncEtage), A pose gNav.Bloc, gNav.Etage, gInc.Bloc, gInc.Etage (niveau exact, « N01b » si la case n'a que lui,
  arbitrage 13), gInc.Local (0 = aucun ; le local tapé dans « Aller à »), gInc.Fiche = 0 ; avant Navigate(Scr_IncTournee), gInc.Portee
  (« etage », « bloc », « toutes ») et gInc.Page = 1 ; avant Navigate(Scr_IncCoupe) d'un autre site : Filtre "tout", Bloc "", Etage "", Local 0, Fiche 0.
- Rail de Scr_IncCoupe : « Sécurité incendie » -> Scr_IncAccueil, autres métiers -> Scr_Coupe du même site (arbitrage 7). Le PATCH §3
  de B s'applique après le bloc de A (il ne touche pas aux lignes qui mènent déjà à Scr_IncAccueil).
