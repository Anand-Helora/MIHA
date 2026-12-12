# Revue croisée INC-1 : la table B relit la table A (13/12/2026, 01 h)

Lu : A/inc_a.py, A/sortie (App.Formulas.INC.fr.pfx, App.Formulas.en.pfx, Scr_IncCoupe, Scr_Pole, Scr_Site), A/PATCH.md, A/COMPTE_RENDU.md,
contre SPEC_INC1 (§3), COLONNES_EXTINCTEURS, leçons 1-14 et la sortie de B. Essai croisé (B/essai_b.py, étape 5 ; copie /tmp) : appli
d'origine + App.Formulas et 3 écrans de A + 3 écrans de B, passe finale, rail de B : verif_studio OK ; sur les écrans de B, 11 P05b info
seulement ; restent D01, D04, R06 « Helora - Extincteurs » (levés par PATCH A §2 et §3).

## Constats (du plus grave au moins grave)
- [bloquant] Scr_IncEtage · `colIncExt` n'a pas de colonne `Lien` ; le bouton « Consulter dans SharePoint (hors MIHA) » de B lit
  `LookUp(colIncExt, Id = gInc.Fiche).Lien` : ne compile pas · A/inc_a.py:101 ; A/sortie/App.Formulas.en.pfx:689 ·
  ajouter `Lien: s.'Lien vers l’élément'` avant `Modif:` (B/PATCH.md §2).
- [majeur] Scr_IncCoupe -> Scr_IncEtage · la recherche de A demande un local par `gInc.Local` (numéro) ; B le vide quand l'étage change
  (gIncVu, gIncLocVoulu) : le local demandé n'est pas choisi · A/sortie/Scr_IncCoupe.yaml:1555 ; B/inc_b.py (PREP_E) · correction côté B.
- [majeur] Scr_Pole, Scr_Site · « Aller à » en métier incendie mène encore à Scr_Coupe et Scr_Etage des Locaux (A le note, « Reste ») :
  la coupe des Locaux s'ouvre en métier incendie · A/sortie/Scr_Pole.yaml (pol_txtAller.OnChange, fin `gNav.Metier <> "locaux",
  Navigate(Scr_Coupe…)`) · même remplacement que env_tdb.aller_texte, avec les cibles du module : B fournit `inc_b.ALLER_INC`.
- [majeur] Rail · choisir « Sécurité incendie » depuis un écran Locaux ou Environnement reste sur l'écran ; l'accueil n'est atteint que par
  le fil d'Ariane du module · tools/miha_t12.py choix_metier · B/PATCH.md §3 (au YAML assemblé ; chaîne, barrière, 7 essais OK). Compatible
  avec l'IncOuvrir que A ajoute au rail de Scr_Pole (A/sortie/Scr_Pole.yaml, pol_btnRailM) : le Navigate part, l'accueil ne relit pas.
- [mineur] Scr_IncCoupe / feuille · « à vérifier » de A = Dis + Expi + Aut, sans les fiches sans statut ; la feuille de B imprime
  `Nature <> "V"` (statut vide compris) : boutons « bloc A · n » et feuille divergeraient s'il existait une fiche sans statut (aucune le
  12/12 : 22 + 150 + 124 = 296) · A/sortie/App.Formulas.INC.fr.pfx:34 (`Verif: nd + nx + na`) · une seule règle : `Verif` compte `ns`.
- [mineur] Scr_IncCoupe -> Scr_IncEtage · une case peut réunir N0x et N0xb (`Dans: d || mi`, `Etage: If(d; c; cb)`) ; l'étage de B ne lit
  que la BU …/N0x · App.Formulas.INC.fr.pfx:34 · aucune fiche à un niveau « b » aujourd'hui ; A passe le niveau exact ou B lit les deux.
- [mineur] IncCharger · colIncSrc (296 fiches entières) et colIncBUSrc (402) restent en mémoire après le calcul (R13b) ·
  App.Formulas.INC.fr.pfx:29 · `Clear(colIncSrc);; Clear(colIncBUSrc)` après colIncPoles.
- [mineur] Scr_IncCoupe · icp_txtAller sans DelayOutput : constat P06 nouveau · rapport de l'essai croisé (/tmp/inc_b/rapport_ab.txt) ·
  `DelayOutput: =true`, comme les écrans de B.
- [mineur] Scr_IncCoupe · 113 contrôles de premier niveau (P03 ≥ 84) ; Studio n'a pas signalé EnvTdb à 108 (ENV/CODE/SURVEILLANCE_VERIF.md
  l.12) ; 113 non mesuré · à relever au collage ; budget 253 points, sous 300.
- [mineur] Scr_IncCoupe · une image `IncBoite` (EncodeUrl) par case, recalculée à chaque filtre et thème, 276 cases (leçon 7) ·
  Scr_IncCoupe.yaml:556 · si Studio rame, calculer l'URI une fois dans colIncCases (sombre et clair), comme B le fait pour l'étage.

## Vu sans écart
- IncCharger : colonnes telles que COLONNES_EXTINCTEURS les nomme (Choice `.Value`, Lookup `BU.Id`/`BU.Value`, `'Expiré?'`, `'Type d''extincteur'`,
  `'Créé'`, `'Modifié'`) ; IfError à chaque lecture ; panne = Etat « erreur », collections vidées, jamais « aucune fiche » ; liste ≥ 2 000
  refusée ; ForAll et GroupBy dans une UDF de comportement : même forme que LocCharger, déjà collé ; IncVide (Local 0, Fiche 0) compris par B.
- Scr_Pole, Scr_Site : 24 propriétés changées et 40 contrôles ajoutés, tous gardés par `gNav.Metier = "incendie"` ; Locaux et Environnement
  inchangés (comparaison avec rounds/T25/app_genere). Navigation de A vers B : case, « Ouvrir l'étage », 3 tournées (Portee, Page = 1),
  fil « Sécurité incendie » -> Scr_IncAccueil : suivent le §3. Mots interdits : aucun ; « Nok » seulement encodé ; Size ≥ 9 ;
  budgets 253, 233, 260.

## Changements de mon côté (B), non faits
1. Local demandé : retirer gIncVu et gIncLocVoulu ; garder `gInc.Local` posé par l'appelant (0 = aucun) ; la recherche de B pose `gInc.Local`.
2. Vider avec 0 comme IncVide (`Local: 0, Fiche: 0`) et tester `gInc.Fiche > 0` au lieu de `!IsBlank(gInc.Fiche)`.
3. Lecture : `IncOuvrir()` de A partout (règle LocRelireMinutes = 10) au lieu de ma règle de 15 min et de `If(gInc.Etat <> "lu", IncCharger())`.
4. Fil d'Ariane de l'étage : le site par son code (`gNav.Site`, « CHJ »), comme la coupe de A et la maquette, au lieu de NomCourt.
5. Selon l'arbitrage : règle « à vérifier » commune (fiches sans statut) ; lecture des deux BU N0x et N0xb si A garde la case réunie.
6. Retirer PATCH B §2 dès que A a ajouté `Lien` ; proposer `inc_b.ALLER_INC` à A pour la recherche de Scr_Pole et Scr_Site.
