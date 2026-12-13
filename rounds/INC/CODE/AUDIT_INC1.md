# INC-1 : audit indépendant après collage dans Studio (13/12/2026)
Lu : diff `633fcb2..HEAD` de `rounds/T25/app_genere` (App.Formulas.fr.pfx, Scr_Pole, Scr_Site, rails des 26 autres écrans), les 4 écrans Inc,
Scr_Garde, SPEC, ARBITRAGE, RELECTURE, ESSAIS_STUDIO, comptes rendus A et B, T23/CONSIGNE, DECISIONS (H, K, M, N), DECISIONS_TR4. Scripts dans /tmp.

## Verdict : rien de cassé dans l'appli existante d'après le code ; 3 défauts et des essais manquants
Locaux, Environnement et les autres métiers : chaque formule changée de Scr_Pole (13) et de Scr_Site (16) rend sa valeur d'avant dès que
`gNav.Metier <> "incendie"` ; les 37 contrôles ajoutés sont tous gardés par `gNav.Metier = "incendie"` ; ordre des contrôles conservé, bouton
cliquable toujours dernier enfant de chaque galerie ; aucune lecture ajoutée au OnVisible hors incendie. Rail : même branche sur les 56 formules
des 28 écrans, sans effet pour toute clé autre que "incendie". App.Formulas : hors du bloc INC, seules la ligne incendie de MenuMetiers (l.219),
l'emblème incendie (l.260) et la clé "flamme" d'IcoTab (l.170) changent ; 280 définitions, aucun nom en double, aucun conflit avec un contrôle.
À corriger : l'entrée par la garde, la hausse du vérificateur, les textes coupés de la table B. Non essayé : thème clair, impression, lien SharePoint, RF.

## Scr_Pole et Scr_Site : diff formule par formule (633fcb2 -> HEAD)
- Sans effet hors incendie (forme `If(gNav.Metier = "incendie", nouveau, ancien)`, branche incendie ajoutée, ou ajout en fin de OnVisible) :
  Scr_Pole : OnVisible (l.6), pol_lblTitre.Y, pol_lblSous.Y, pol_lblAvec.Text/X/Y (l.153), pol_btnPole.AccessibleLabel (l.229),
  pol_lblFil0.Color/FontWeight (l.905), pol_txtAller.OnChange (l.1012 : 2 branches insérées après les 2 branches environnement, avant
  `IsBlank(c.Bloc) || gNav.Metier <> "locaux"`), pol_btnRes.OnSelect (l.1317 : If extérieur, l'ancienne formule entière en sinon), rails (l.1480, l.1734).
  Scr_Site : OnVisible (l.6), sit_lblTitre.Y, sit_lblSous.Text/Y, sit_lblL2.Text (l.138), sit_lblBas.Text/Color (l.157), sit_lblBas.FontWeight
  ajouté (Normal hors incendie, comme le défaut du Label classique), sit_btnTuile.OnSelect/AccessibleLabel (l.297), sit_imgCote1.X (l.805),
  sit_btnFil0.OnSelect (l.820), sit_txtAller.OnChange (l.942), sit_btnRes.OnSelect (l.1230), rails (l.1393, l.1647).
- Avec effet hors incendie : aucun. Cibles inchangées : Scr_Site ; Scr_EnvCoupe, Scr_EnvEtage (environnement) ; Scr_Coupe, Scr_Etage, Scr_Local.
- Budget (règle de A : 1 par contrôle, 6 par galerie, x5 dedans) : Scr_Pole 200 -> 223 (80 -> 99 contrôles, +1 par ligne de pôle) ; Scr_Site
  213 -> 255 (76 -> 94, +6 par tuile) ; sous 300. Ces contrôles existent aussi en Locaux, cachés : coût de rendu à mesurer, pas à supposer.

## Constats, du plus grave au moins grave
1. [défaut] screens/Scr_Garde.yaml:219 (et :149, :184) · « Sécurité incendie » de la garde, et la navigation de fin de chargement, mènent à Scr_Pole ; le rail (56 formules), le fil (Scr_Pole:928, Scr_Site:820) et « Changer de couche » (Scr_Pole:598) mènent à Scr_IncAccueil · P5 : accueil, puis couche, puis pôle (gen_inc5.py:522, couche « posée par la tuile de l'accueil ») ; MenuMetiers (Site: true) ne départage pas, l'arbitrage 7 (« depuis tout écran ») si · cible Scr_IncAccueil ; à la source tools/miha_t12.py:466, pour k = "incendie" : `Navigate(Scr_IncAccueil, ScreenTransition.Fade)` ; :440 et :460 : `If(gGardeProjets, Navigate(Scr_Projets, …), gNav.Metier = "incendie", Navigate(Scr_IncAccueil, …), Navigate(Scr_Pole, …))`.
2. [défaut] ESSAIS_STUDIO.md:13 · vérificateur Performances 10 -> 13 au premier collage ; ni la valeur après le second collage ni l'Accessibilité ne sont relevées · DECISIONS K : toute hausse se signale · relever les alertes dans Studio et dire d'où elles viennent (Scr_IncCoupe : 112 contrôles de 1er niveau, 276 images imbriquées).
3. [défaut] screens/Scr_IncAccueil.yaml:390 (ina_lblEX) · « 150 en défaut » coupé (vu en aperçu) · Width = LargeurTexte + 4 = 86 px, PaddingRight absent donc 5 : 81 px utiles pour 82 estimés ; même motif sur ina_lblBandeF:39, ina_lblCta0:482, Scr_IncEtage ine_lblBandeF:39, ine_lblPanT:608 (marge +6, gras) ; tous de la table B, ceux de A ont PaddingRight 0 · dans inc_b.py:107, :248, :253 (et ine_lblPanT) : `PaddingRight='=0'` et marge +8.
4. [fragile] Scr_Pole.yaml:1480, :1734 ; Scr_Site.yaml:1393, :1647 · le Rechercher/Remplacer du rail (62 trouvées = les 62 occurrences de HEAD, 6 décochées, 56 remplacées) a aussi touché Scr_Pole et Scr_Site, déjà collés avec leur branche : branche incendie en double jusqu'au second collage, qui a remis les fichiers de HEAD (empreintes 3ea521…, 6d67…) · sans effet (la première branche prend tout) · vérifier dans Studio une seule occurrence ; sur les 26 autres écrans, le texte remplacé dans Studio n'a jamais été comparé au YAML.
5. [fragile] screens/Scr_IncEtage.yaml:6 · étage ouvert en 15 s (ESSAIS:27) : IncOuvrir (relit BU et Extincteurs si la lecture a plus de 10 min), HEL-ISE de l'étage, puis 2 SVG par local (sombre et clair, 86 locaux) · leçon 7 · mesurer chaque part (Monitor) ; si les SVG dominent, ne calculer que le thème courant.
6. [fragile] App.Formulas.fr.pfx:679 · le fichier passe de 156 à 200 ko (+28 %), dont PictosInc 28,6 ko · constantes et UDF de comportement (IncCharger:692) : rien n'y lit une source au démarrage ; seul le texte à analyser grossit · mesurer l'ouverture de l'appli avant et après ; alléger PictosInc (TR4, « à alléger au portage »).
7. [fragile] screens/Scr_IncAccueil.yaml:748 (ina_lblLocTx) · bande Locaux : environ 2 200 px de texte (LargeurTexte) dans 920 x 54 px avec PaddingTop/Bottom 5 : 3 lignes pour 44 px utiles ; chaque site RF de plus ajoute un segment · Height 72, ou PaddingTop/Bottom 0.
8. [fragile] screens/Scr_IncAccueil.yaml:748, :547 · textes figés : « Constat du 12/12/2026 … 2 locaux RF … fiches de test (CHJ/A/N00/001 et 002) » ajouté à chaque lecture ; Plans et Hydrants « relevé du 12/12/2026 » · faux dès que ces fiches passent à « Existe = Non » (J.3, K.7) · n'afficher le constat que si les RF de CHJ/A/N00 dans colIncBU sont > 0.
9. [fragile] Scr_IncEtage.yaml:1034 (ine_lblSP), App.Formulas.fr.pfx:692 (Lien) · DispForm « Helora%20%20Extincteurs » jamais ouvert · essai sur l'ID 560.
10. [fragile] screens/Scr_IncEtage.yaml:6 · RF, produits dangereux, RX lus via `x.L.'Degré de protection incendie'.Value` (enregistrement imbriqué, leçon 10) ; ESSAIS:27 ne dit rien des RF · si la colonne n'est pas demandée : « non renseigné » partout, sans erreur · essai sur CHJ/A (36 locaux RF).
11. [mineur] screens/Scr_IncTournee.yaml:512, :544 · « toutes Ok ou aucune fiche » mêle deux états alors que colIncExt est lue · distinguer « aucune fiche » et « n fiches, toutes Ok ».
12. [mineur] Scr_Pole.yaml:1012, :1317 ; Scr_Site.yaml:942, :1230 ; Scr_IncAccueil.yaml:1012 · « Aller à » vers un étage d'un autre site garde gInc.Filtre (« dis ») ; seule la branche site le remet à "tout" · ajouter `Filtre: "tout"` à la branche étage.
13. [mineur] screens/Scr_IncAccueil.yaml:1481, :1735 · depuis l'accueil, Environnement avec un site -> Scr_Coupe (coupe des Locaux) en mode environnement, alors que Scr_Site mène l'Environnement à Scr_EnvCoupe · état déjà prévu par H.2 (« Rester sur ») : accepter, ou viser Scr_EnvCoupe.
14. [mineur] App.Formulas.fr.pfx:201 (GardeImg) · la garde dessine encore l'extincteur, le rail et le menu la flamme (l.260) · hors lot (A/COMPTE_RENDU:53).
15. [mineur] screens/Scr_Coupe.yaml:453, :556 · carte « Incendie · en préparation » devenue injoignable (toute entrée incendie mène au module) · code mort, à retirer.
16. [mineur] screens/Scr_IncCoupe.yaml:1813 · `Value(c.Local)` sans "en-US" (ailleurs avec) · aligner.
17. [mineur] arbitrage 7 contre H.2 : depuis la coupe des Locaux de CHJ, « Sécurité incendie » mène à l'accueil et fait rechoisir pôle et site · écart accepté, à confirmer avec Anand.

## Vérifié sans écart
- 4 écrans Inc : chaque contrôle à OnSelect a TabIndex 0 et, hors Label, un AccessibleLabel ; un Heading1 par écran ; Size 9 au plus petit (12 px),
  SVG à 12 px au moins ; couleurs par gPal (feuille de tournée claire fixe, voulu) ; animations « 1 », aucune infinite, mode réduit présent.
- Mots : aucun « conforme », « à jour », « état actuel », « à traiter », « rien à vérifier » dans les écrans Inc, Scr_Pole, Scr_Site ; « Nok »
  seulement dans MotifEncode (App.Formulas:692). Aperçu (ESSAIS:17, :24, :39) : 296 = 22 + 150 + 124 ; 172 = 22 + 150 ; 19 = 2 + 13 + 4 ;
  « 1 site sur 97 » calculé (L.2 ; la P5 disait 103).
- Panne : IncCharger (l.692) pose « erreur », vide les collections, refuse 2 000 lignes et plus ; Réessayer sur pôle, site et accueil.

## Essais à faire dans Studio
1. Sans entrer dans l'incendie, en Locaux puis en Environnement : garde -> pôle -> site -> coupe -> étage -> local ; « Aller à » (A +1, CHJ/A/N00/013,
   CHN reva) depuis Scr_Pole et Scr_Site ; rail vers chaque métier. Monitor : aucune requête vers « Helora - Extincteurs », temps de Scr_Site.
2. Rail de Scr_Pole, Scr_Site et de 2 autres écrans : la branche Scr_IncAccueil présente une seule fois, texte égal au YAML.
3. Vérificateur : Performances et Accessibilité, liste des alertes nouvelles.
4. Ouverture de l'appli : trace « MIHA mesure : chargement de la garde » et Monitor, à comparer au relevé d'avant la nuit.
5. Après correction : garde -> « Sécurité incendie » -> Scr_IncAccueil ; clic avant la fin du chargement compris.
6. « 150 en défaut », bandes de l'accueil et de l'étage, bande Locaux : lus en entier, en sombre et en clair.
7. Thème clair sur l'accueil, la coupe, l'étage, Scr_Pole et Scr_Site en incendie.
8. Étage CHJ/A/N08 et un étage de CHJ/A avec RF : RF, produits dangereux, RX affichés ; temps d'ouverture avec lecture fraîche et après 10 min.
9. « Consulter dans SharePoint » sur la fiche d'essai (ID 560).
10. Feuille de tournée : « Imprimer », A4 paysage, une page ; boutons cachés à l'impression.
