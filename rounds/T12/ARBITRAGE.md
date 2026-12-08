# T12 — Arbitrage de l'architecte (8 décembre 2026, 21 h 45)

Deux tours ont suffi : propositions séparées (A « l'expérience d'abord », B « la fiabilité d'abord »), puis confrontation croisée (`A/CONFRONTATION.md`, `B/CONFRONTATION.md`). Après le 2e tour, il ne restait qu'une divergence (droits du journal), tranchée ici sans 3e tour.

## Retenu (les deux tables d'accord après confrontation)
1. **Garde** : composition de B (`B/garde_proposee.png`) : sigle au centre, cinq nœuds sur l'orbite, emblème au trait d'une couleur et un détail chaud, nom sous le nœud ; plaques cliquables (A) qui choisissent le métier.
2. **Emblèmes** : tracés de B (`B/formules.md` A1), table `Emblemes` et `EmblemeSvg` ; jeton `ChaudSurMarque` #E39A4B sur l'en-tête dans les deux thèmes (A).
3. **En-tête** : emblème du métier (28 px) après la marque ; fil d'Ariane placé par `LargeurTexte`, 8 px de part et d'autre de la cote ; segments cliquables portés par des rectangles ; bouton de thème libellé ; recherche « Aller à » avec indice d'interprétation sous le champ.
4. **Menu** : deux couches de largeur fixe (rail 56 px toujours visible, panneau 232 px au premier plan avec voile qui referme).
5. **Thème** : divisions gardées ; `gPal` initialisé par `App.OnStart` et en tête de chaque `OnVisible` ; sombre par défaut ; `App.OnError` collecte les erreurs (plafonnées) et affiche un message calme.
6. **Coupe et silhouettes** : `GeoCoupe` unique (largeur P, hauteur R ≤ 64, centrage) pour le dessin et les zones cliquables ; tours en galerie horizontale ; étage choisi en contour chaud ; silhouettes ajustées à la tuile ; sites sans bloc en colonne compacte (liste seule si aucun site du pôle n'a de bloc) ; avertissement « code partagé » (CHA).
7. **Dialogue de changement de métier** quand un site est choisi : « Rester sur … », « Choisir un autre site », « Annuler » ; focus limité au dialogue.
8. **Étage** : la liste des locaux au centre ; panneau de droite = plan d'architecture PRISME du dernier indice (vignette, indice, date, ouverture) puis **Services de l'étage** (locaux, m², part en barre, filtre de la liste au clic) ; « Noter un constat » retiré ; un clic sur un local ouvre sa fiche ; mode sélection pour « Changer l'utilisation ».
9. **Fiche du local (Scr_Local)** : toutes les informations en **trois colonnes** (A), « à compléter » pour les vides ; liste des locaux de l'étage à gauche ; à droite plan de l'étage et carte **Influences externes (RGIE)** (17 familles, hors valeur normale en chaud) ; onglet Journal (journal MIHA + détails Heloise de V2).
10. **Édition** de toute la fiche sur une copie figée (`colEdit`) ; « Relire » montre Avant → Après et demande un motif (liste) ; on n'écrit que les champs modifiés ; relecture de la ligne avant écriture (arrêt si `Modified` a bougé) ; cache corrigé ; journal ; « Réécrire le journal » si le journal échoue. Code, bloc, étage, numéro, BU, Item_ID figés ; **nom et service réservés au circuit d'utilisation**.
11. **Changer l'utilisation (Scr_Utilisation)** : un ou plusieurs locaux ; nom et service Avant → Après ; raison et dossier ; écrit la demande Heloise (numéro « M » tiré de l'ID), les locaux, les détails Heloise au format V2 et le journal ; résultat ligne par ligne. Mail et PDF : plus tard.
12. **Recherche** : fonction `Cible` (A +1, A -1, A S-1, A/01/12, 12, CHJ/A/N00/013, CHJ) avec contrôle de plage ; le métier n'est plus forcé à Locaux.

## Tranché par l'architecte
- **Droits du journal** : héritage **conservé** (A) et **historique des versions activé** sur la liste (réponse à l'argument de B : toute réécriture laisse une trace). Casser l'héritage et créer un niveau d'autorisation sont des changements de sécurité du site : je les propose à Anand dans le rapport, je ne les fais pas.
- **Constats** (remarque 9) : lu comme « pas de constat dans le module Locaux » ; signalé dans le rapport avec l'autre lecture possible.
- **Écritures d'essai** : uniquement sur les locaux d'essai déjà marqués « test » / « TEST » (CHJ/A/N00/001, 001.1, 002), remis dans leur état d'origine après l'essai, et consignées ; jamais TETRIS.
- **Seul changement de schéma SharePoint** : création de la liste « MIHA - Journal des locaux » (colonnes texte et nombre, Title et LocalID indexés, versions activées).
