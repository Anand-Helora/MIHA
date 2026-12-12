# INC-1, table A : compte rendu (13/12/2026, vers 00 h 10)

## Fait (rounds/INC/CODE/A/)
- `inc_a.py` : générateur. `formules(en)` (App.Formulas), `pole(y)`, `site(y)` (retouches de Scr_Pole, Scr_Site), `scr()` (Scr_IncCoupe,
  préfixe icp_). Sorties dans `sortie/` (YAML des trois écrans, App.Formulas en et fr complets, bloc INC seul en fr).
- App.Formulas : « Sécurité incendie » prête (Pret: true, Ico « flamme », Desc « Extincteurs, en lecture seule. Plans d'évacuation,
  hydrants et détection : lot suivant. ») ; emblème du rail et de l'en-tête = flamme de la maquette ; « flamme » dans IcoTab ;
  TInc, IncVide, IncCharger, IncOuvrir, IncSym, IncBoite, IncPuce, PictosInc et IncPicto (4 icônes, animées une fois), IncNature,
  IncMotif, IncHeure, IncLocauxTexte ; résumés colIncEtages, colIncSites, colIncPoles, colIncSiteLoc ; IncCoupe (cases de la coupe).
- Lecture seule : listes lues entières dans IncCharger (BU 402, extincteurs 296 < 2 000), une fois par visite (relue après 10 min) ;
  panne = « non lus », collections vidées, jamais « aucune fiche » ; aucun Patch de source, Remove ni SubmitForm.
- Scr_Pole (incendie) : bande « Extincteurs : lus le … », fil « Sécurité incendie › Extincteurs », « Fiches d'extincteurs : 1 site sur
  103 ; ailleurs, l'état est inconnu », ligne d'état de chaque pôle, non lus + Réessayer, couche Extincteurs (icône 48) et
  « Changer de couche » ; le rail lit les extincteurs quand on passe au métier incendie sur l'écran.
- Scr_Site (incendie) : bande, fil à trois niveaux, sous-titre (« … à CHJ seulement, dont 1 disparu aux valeurs d'essai ; sur les
  7 autres sites, l'état est inconnu »), locaux comptés, ?, X, V et nombres ou « État inconnu · aucune fiche lue », non lus +
  Réessayer ; tout site avec blocs ouvre Scr_IncCoupe (coupe sans fiche pour les 7 autres) ; alerte « Code … commun » gardée.
- Scr_IncCoupe : bande, titre et sous-titre, filtres (dont « Modifiées après le 10/06 · 3, dont 1 d'essai », libellé calculé),
  coupe CoupeSvg + une galerie de cases à plat (?, X, V, nombre de disparus, astérisque d'essai, hors filtre en retrait), façades
  nues avec infobulle « état inconnu », axes avec l'étage choisi en gras, légende et note, panneau de l'étage, tournées (étage,
  bloc, toutes), fil complet, recherche qui reste dans le module, sombre et clair par gPal.
- Essais : `essai_inc_a.py` (copie /tmp, PATCH appliqué), `chiffres_inc_a.py` (41 chiffres, 0 écart), `correctifs_inc_a.py`.

## Budget (règle mesurée : 1 par contrôle, 6 par galerie, x5 dans une galerie)
- Scr_IncCoupe 253 points (135 contrôles) ; Scr_Pole 200 -> 233 ; Scr_Site 213 -> 260. Tous sous 300 ; non mesuré dans Studio.

## Contrôleurs
- `tools/verif_studio.py` sur sortie/ (3 écrans + App.Formulas.en) : OK.
- `controle_complet.py` sur la copie assemblée (avec PATCH, écrans de B remplacés par des écrans minimaux) : barrière OK, 0 bloquant ;
  307 -> 319 constats, 16 nouveaux, tous info ou mineurs : P03 x1 (113 contrôles de 1er niveau : « règle ancienne », Studio n'a pas
  compté EnvTdb à 112, ENV/CODE/SURVEILLANCE_VERIF.md l.12), P04a x2 (listes entières dans IncCharger, voulu), P05b x3 et P06 x1
  (recherche de l'en-tête, comme chaque écran), R13b x5 (collections lues dans des UDF), R14 x1 (IncSym, pour la table B).
- verif_studio sur l'appli assemblée : OK ; les 7 essais existants : OK.

## Écarts à la maquette (voulus, à arbitrer)
- Niveaux N01b et N02b (bloc N, aucune fiche) comptés dans la case de leur rang : 52 façades nues au lieu de 54 ; l'infobulle
  nomme les deux niveaux.
- Panneau : « 19 fiches, dans 7 locaux. Locaux existants à l'étage : 33. » au lieu de « dans 7 des 33 locaux » (un local
  d'extincteur peut être « Existe = Non » : N04/039, N07/086, S-1/058).
- Absents faute de cible : « Sources et définitions », « Carte d'identité » (carte = variable de contexte de Scr_Coupe) ;
  « Plans d'évacuation · lot suivant » en texte. Gras partiels simplifiés (« 1 site sur 103 », « 124 sur 296 »).
- Clic sur une case = choisir l'étage (décision 8 de TR3) ; « Ouvrir l'étage » mène à Scr_IncEtage.
- Pas de gCouche (décision 5) : une seule couche dans ce lot.

## Reste
- Écrans de B (navigation vers Scr_IncAccueil, Scr_IncEtage, Scr_IncTournee) ; source `Helora - Extincteurs` à ajouter dans Studio
  avant App.Formulas. Noms lus dans la sortie de B (00 h 15) : gInc (champs du contrat), colIncExt (dont Site), IncCharger, IncSym, IncPicto ;
  colIncLoc existe chez B : la collection de A s'appelle colIncSiteLoc. Écrans de B non assemblés avec A (écrans minimaux à l'essai).
- Scr_Coupe (Locaux) : la carte du métier dit encore « Incendie · en préparation » ; avec Pret: true, sa phrase cou_lblRien1 devient
  celle des métiers prêts. Recherche de Scr_Pole et Scr_Site : mène encore aux écrans Locaux. Page de garde : nœud extincteur.

## Non vérifié
- Rendu et compilation dans Studio (UDF de comportement avec GroupBy et With imbriqués, champ « Type », Blank() de IncVide),
  noms affichés des colonnes (`'Expiré?'`, `'Type d''extincteur'`, BU.Id), ordre des blocs (A, Add, AdG), largeurs de texte (estimées
  par LargeurTexte), durée de IncCoupe (276 cases) et de IncCharger.
- La 3e fiche « modifiée après le 10/06 » (11/06, hors bloc A) : chiffre de DONNEES_MAQUETTE l.77, non recalculé ; jour de création et
  de modification comptés à l'heure locale de l'appareil.
- Incident : un premier lancement dans le dépôt réel a créé /home/claude/norah/v3 et v4 (dossiers vides, import de tools/miha.py) ;
  supprimés aussitôt ; depuis, tout tourne dans une copie /tmp. tools/__pycache__/fx_fr.cpython-313.pyc (23 h 51) : pas écrit par A (lancements en -B), laissé en place.
