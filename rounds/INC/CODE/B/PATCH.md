# INC-1, table B : changements à faire hors de `rounds/INC/CODE/B/` (le coordinateur les applique)

Les trois écrans sont produits par `rounds/INC/CODE/B/inc_b.py` (`ECRANS = {nom: fonction}`, comme les modules `rounds/ENV/CODE/env_*.py`).
`B/sortie/*.yaml` = sortie du générateur AVANT la passe finale T25 ; l'appli collée doit passer par `t25_assemble.py` (§1).
Essai de ce PATCH dans la chaîne réelle, sur copie : `python3 -B rounds/INC/CODE/B/essai_assemblage.py` (enveloppe `assemble()`
comme décrit ici, plus un bouchon du contrat A) : chaîne OK, barrière OK, verif_studio OK, 7 essais existants OK (13/12, 00 h 50,
après arbitrage). §1 et §2 déjà intégrés par le coordinateur (01 h 02) ; avec les corrections de la relecture, chaîne réelle sur copie OK (01 h 40). Ancien §2 (colonne `Lien` demandée à A) retiré : arbitrage 1, A construit `Lien` lui-même.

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

## 2. Rail de tous les écrans : « Sécurité incendie » ouvre `Scr_IncAccueil` (retenu, arbitrage 7)
Appliqué au YAML assemblé, pas au générateur `tools/miha_t12.py` : essayé au générateur, il casse `rounds/T21/B/essai_b.py` et
`rounds/T23/C/essai_t23.py` (Navigate vers un écran absent des chaînes v9/v10). Dans `assemble()`, tout à la fin (après les blocs
de A et de B), juste avant `return app` :
```python
    for p in sorted((app / 'screens').glob('*.yaml')):
        if p.stem not in mb.ECRANS:
            p.write_text(mb.rail_vers_accueil(p.read_text(encoding='utf-8'))[0], encoding='utf-8')
```
Effet (`inc_b.rail_vers_accueil`, 56 formules dans 28 écrans ; lignes qui ne mènent pas déjà à Scr_IncAccueil) :
- 26 écrans, 52 formules (inchangé, identiques à l'appli assemblée de 01 h 07) : avant `, !ThisItem.Site, Set(gMsg, ThisItem.Titre & `,
  après `, ThisItem.Cle = "incendie" && ThisItem.Pret, Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None), !ThisItem.Site, Set(gMsg, ThisItem.Titre & `.
- Scr_Pole et Scr_Site, 2 formules chacun (relecture, constat 6 ; écrans collés en entier) : avant
  `, ThisItem.Cle = gNav.Metier, false, !ThisItem.Site, Set(gMsg, ThisItem.Titre & `, après
  `, ThisItem.Cle = "incendie" && ThisItem.Pret, Set(gNav, Patch(gNav, {Metier: "incendie"})); Set(gMsg, ""); Navigate(Scr_IncAccueil, ScreenTransition.None), ThisItem.Cle = gNav.Metier, false, !ThisItem.Site, Set(gMsg, ThisItem.Titre & `
  (la branche passe avant le test du métier : en métier incendie, « Sécurité incendie » y ouvre l'accueil). L'écran est lu dans le YAML
  («   Scr_xxx: ») : l'appel de `t25_assemble.py` ne change pas.
Tant que `MenuMetiers` garde `Pret: false` pour « incendie », rien ne change.
Rail des écrans de B (dans `inc_b.py`, rien à faire ici) : mode « coupe » de `miha_t12.rail`, comme Scr_IncCoupe ; « Sécurité
incendie » mène à l'accueil (sur l'accueil : rien) ; un autre métier sans site choisi ouvre Scr_Pole.

## 3. Dans Studio (coordinateur)
Coller Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee après App.Formulas de A et après la source `Helora - Extincteurs` (PATCH de A).
Noms de A lus par B : `TInc`, `IncVide`, `IncOuvrir`, `IncHeure`, `IncSym`, `IncPicto`, `gInc`, `gIncBuEtat`, `colIncExt` (Id, Code,
Bu, Site, Bloc, Etage, Local, Type, Souscat, Statut, Expire, Etat, Benor, Cartouche, Commentaire, Cree, Modifie, Nature, Motif,
MotifEncode, Essai, Installation, Peremption, Controle, Lien), `colIncBU` (Site, RF, PdO, PdR, RxO, RxR, Calc). Aucune autre source
pour B : HEL-ISE (déjà là). B ne lit plus `colBU` (arbitrage 2).

## 4. Noms posés par B (pour la revue croisée)
Préfixes `ina_` (accueil), `ine_` (étage), `int_` (tournée). Collections : `colIncLoc` (locaux de l'étage), `colIncTour` (lignes
des trois feuilles) ; `colTmp` réemployée comme dans Scr_Etage (enregistrements HEL-ISE, vidée après usage). Variables globales :
`gIncCle`, `gIncCleB` (clés des lectures HEL-ISE). `gIncVu` et `gIncLocVoulu` retirés (arbitrage 5 : `gInc.Local` posé par
l'appelant, 0 = aucun). Contexte : `locFiltre`, `locErrLoc`, `locLuLoc` (étage) ; `locImpr`, `locErrNoms` (tournée). Aucune
collision avec la sortie de A (relevé du 13/12, 00 h 50). Rien à changer dans `tools/miha.py`.
`inc_b.ALLER_INC` (mêmes cibles chez A, `inc_a.INC_ALLER` l.370, Scr_Pole et Scr_Site, arbitrage 6 ; relu identique) : site seul → `Bloc: "", Etage: "", Local: 0, Fiche: 0`
puis Scr_IncCoupe ; étage → `Bloc, Etage, Local` (0 si aucun), `Fiche: 0`, puis Scr_IncEtage.
