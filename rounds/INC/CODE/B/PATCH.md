# INC-1, table B : changements à faire hors de `rounds/INC/CODE/B/` (le coordinateur les applique)

Les trois écrans sont produits par `rounds/INC/CODE/B/inc_b.py` (`ECRANS = {nom: fonction}`, comme les modules `rounds/ENV/CODE/env_*.py`).
`B/sortie/*.yaml` = sortie du générateur AVANT la passe finale T25 ; l'appli collée doit passer par `t25_assemble.py` (§1).
Essai de ce PATCH dans la chaîne réelle, sur copie : `python3 -B rounds/INC/CODE/B/essai_assemblage.py` (enveloppe `assemble()`
comme décrit ici, plus un bouchon du contrat A) : chaîne OK, barrière OK, verif_studio OK, 7 essais existants OK (13/12, 00 h 30).

## 1. `rounds/T25/CODE/t25_assemble.py`, fonction `assemble()` (obligatoire)
Avant (fin du bloc `env_qualite`) :
```python
    for nom, f in mq.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    pole = app / 'screens' / 'Scr_Pole.yaml'
```
Après :
```python
    for nom, f in mq.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mf.E.bloc(f()), encoding='utf-8')
    # Sécurité incendie, lot INC-1, table B : Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee (avant la passe finale)
    s = importlib.util.spec_from_file_location('inc_b', racine / 'rounds/INC/CODE/B/inc_b.py')
    mb = importlib.util.module_from_spec(s)
    s.loader.exec_module(mb)
    for nom, f in mb.ECRANS.items():
        (app / 'screens' / f'{nom}.yaml').write_text(mb.E.bloc(f()), encoding='utf-8')
    pole = app / 'screens' / 'Scr_Pole.yaml'
```
Effet : 3 écrans de plus. L'étape 5 (comparaison à `rounds/T25/app`) les liste « présent d'un seul côté » (déjà 34 écarts sans B).

## 2. Table A, `rounds/INC/CODE/A/inc_a.py` l.101, enregistrement de `colIncExt` dans `IncCharger` (obligatoire)
B lit `colIncExt.Lien` (bouton « Consulter dans SharePoint (hors MIHA) », `Launch`). Sans cette colonne, `ine_lblSP` ne compile pas.
Avant : `"Controle: s.'Date dernier contrôle', Modif: ProjJourDe(s.'Modifié') > ProjJourDe(s.'Créé')}))")`
Après : `"Controle: s.'Date dernier contrôle', Lien: s.'Lien vers l’élément', Modif: ProjJourDe(s.'Modifié') > ProjJourDe(s.'Créé')}))")`
(apostrophe typographique ’, comme `gPlan.'Lien vers l’élément'` de Scr_Etage ; colonne système d'un élément SharePoint, non vérifiée
sur cette liste). Champs de A déjà lus par B, tels que A les écrit : Bu, Local, Type, Souscat, Statut, Expire, Etat, Benor, Cartouche,
Commentaire, Cree, Modifie, Nature, Motif, MotifEncode, Essai, Installation, Peremption, Controle, Id, Code. B suppose, comme A :
`gInc` est un enregistrement complet après `IncCharger()` (même en erreur), `gInc.Etat` vaut « lu » ou « erreur » à la fin,
`gInc.Local = 0` et `gInc.Fiche = 0` veulent dire « aucun » (B les traite ainsi).

## 3. Rail de tous les écrans : « Sécurité incendie » ouvre `Scr_IncAccueil` (proposé, à arbitrer)
Sans ce point, l'accueil n'est atteint que par les écrans du module (fil d'Ariane de A et de B). Appliqué au YAML assemblé, pas au
générateur `tools/miha_t12.py` : essayé au générateur, il casse `rounds/T21/B/essai_b.py` et `rounds/T23/C/essai_t23.py` (Navigate
vers un écran absent des chaînes v9/v10). Dans `assemble()`, tout à la fin (après les blocs de A et de B), juste avant `return app` :
```python
    for p in sorted((app / 'screens').glob('*.yaml')):
        if p.stem not in mb.ECRANS:
            p.write_text(mb.rail_vers_accueil(p.read_text(encoding='utf-8'))[0], encoding='utf-8')
```
Effet (`inc_b.rail_vers_accueil`) : dans 28 écrans (56 formules, rails `choix_metier` et `choix_module`), la branche
`ThisItem.Cle = "incendie" && ThisItem.Pret, Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None), `
est posée juste avant `!ThisItem.Site, Set(gMsg, ThisItem.Titre & ` (lignes qui ne mènent pas déjà à Scr_IncAccueil). Tant que
`MenuMetiers` garde `Pret: false` pour « incendie », rien ne change. Sur un écran déjà en métier « incendie », la branche
`ThisItem.Cle = gNav.Metier, false` passe avant : sans effet.

## 4. Dans Studio (coordinateur)
Coller Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee après App.Formulas de A (IncCharger, IncSym, IncPicto, TInc) et après la source
`Helora - Extincteurs` (PATCH de A §5). Aucune autre source pour B : HEL-ISE (déjà là) et `colBU` (Scr_Garde).

## 5. Noms posés par B (pour la revue croisée)
Préfixes `ina_` (accueil), `ine_` (étage), `int_` (tournée). Collections : `colIncLoc` (locaux de l'étage), `colIncTour` (lignes
des trois feuilles) ; `colTmp` réemployée comme dans Scr_Etage (enregistrements HEL-ISE, vidée après usage). Variables globales :
`gIncCle`, `gIncCleB` (clés des lectures HEL-ISE), `gIncVu` (étage affiché), `gIncLocVoulu` (local demandé par la recherche).
Contexte : `locFiltre`, `locErrLoc`, `locLuLoc` (étage) ; `locImpr`, `locErrNoms` (tournée). Aucune collision avec la sortie de A
(relevé du 13/12, 00 h 20). Rien à changer dans `tools/miha.py`.
