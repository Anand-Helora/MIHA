# INC · TR2 · T1 · Table C — Ergonomie, accessibilité et design (12/12/2026)
Lu : CONSIGNE TR2, 5 captures, `project/*.dc.html`, `gen_inc.py` (« l. » sans fichier = ce générateur), `base.py`, TR1, DONNEES_MAQUETTE, DECISIONS, T24, ENV/TR6, ENV capture 02.
Recalculé par script : contrastes WCAG des couleurs de `base.py` l.10, cases de la coupe depuis `chj_etages.json`, mots visibles et signes d'absence des 5 HTML.

## 1. Profils ECC appliqués et sièges
- a11y-architect et accessibility : 4,5:1 texte, 3:1 signes, couleur jamais seule, nom accessible, ordre et anneau de focus, cible de 24 px. frontend-design-direction,
  make-interfaces-feel-better : hiérarchie, états vide et partiel, cartes dans des cartes, l'écran ne décrit pas ce que les contrôles disent ; dashboard-builder : chaque bloc répond à une question.
- Sièges : S1 Accessibilité · S2 Direction artistique · S3 Tableau de bord opérateur (SIPP, technicien de site) · S4 Contradicteur (premier usage, sans explication).

## 2. Ce qui tient dans la proposition 1
1. Coupe sans couleur seule : fond plein, contour 2 px, contour fin et « Ok/ », hachures et tirets. Mesuré : chiffre sur orange 7,93 ; « Ok/n » 5,86 ; contour orange 7,53 ;
   tirets 3,91 (au-dessus de 3:1). Chaque case a un nom accessible complet, avec les bons accords (`gen_inc.py` l.185-188). (S1)
2. Une seule bande de fraîcheur, avec un verbe par source, et « Lecture seule » toujours à droite (5 captures, y 56-86). Ni pourcentage, ni échéance, ni vert. (S3, S4)
3. Gabarit MIHA tenu : en-tête, rail, fil à traits de cote, panneau de 276 px. Palette identique à l'Environnement (`gen_env.py` l.9 = `base.py` l.10). Liste à gauche
   et fiche à droite, sans écran de plus (Étage, Locaux) : c'est le style Projets qu'Anand aime (T23/CONSIGNE l.20-21). (S2)
4. Étage : disparus, Nok expirés, autres motifs, Ok ; motif en mots et picto ; lien extincteur ↔ local dans les deux sens : parcours SIPP entier (AVIS_SIPP l.49, 63). (S3)
5. Plans V2 : fichiers regroupés par bloc avec leurs comptes, « déposés le 11/12/2024 · date des plans inconnue », doublons signalés. C'est honnête et utile. (S3)

## 3. Constats (du plus grave au moins grave)
- [majeure] Coupe · Le pire cas ne se lit pas. L'orange plein dit « au moins un disparu », pas combien : EC/N00 (9 disparus sur 11) ressemble à A/N08 (1 sur 3).
  Le chiffre mêle disparus et Nok (« 10/11 », « 2/3 »). Le SIPP veut le disparu en tête et le nombre de disparus par étage (AVIS_SIPP l.63 ; P1_A l.7). Le panneau montre A/S-3
  (2 disparus) · recalcul : 10 étages avec un disparu (EC/N00 9, EBT/N00 4, A/S-3 2, sept à 1) ; Coupe.png ; l.177-183 · si aucune case n'est choisie, le panneau
  affiche « Étages à voir d'abord » : 5 lignes cliquables, dans l'ordre de la liste de l'étage (l.271). Dessiner aussi le filtre « Disparus · 22 », où la case porte le nombre de disparus (P1_C l.33-34). (S3)
- [majeure] Coupe · « 15/19 » ne se lit pas sans légende. La clé « chiffre = à traiter (disparus + Nok) / relevés » vient en dernier, en bas (y ≈ 665). 49 des 51
  chiffres « a/n » forment une date jj/mm valable (« 6/12 », « 10/11 ») sur des écrans pleins de dates. 14 cases « n/n » (tous à traiter : « 4/4 », « 6/6 ») ressemblent à une note
  pleine, et la légende prend « 6/6 » comme exemple de Nok. Précédent : « 1 sur 1 » lu comme 100 % (T24/TR1.md l.76) · recalcul `chj_etages.json` ; l.183, 234, 237 · clé en tête
  de grille, au-dessus des niveaux (« Dans chaque case : à traiter / relevés ») ; exemple « 1/6 » ; essai de 5 secondes avec Anand avant de figer (lecture non vérifiée). (S4)
- [majeure] Coupe · Ni titre visible ni consigne de clic : le h1 est masqué (1 px). La coupe Environnement, elle, affiche « Coupe de CHJ · vue environnement » et « Cliquez
  une case : ses flux s'ouvrent à droite » (ENV capture 02, haut). Ce qui est cliquable doit se voir (ENV/TR6/A_T1_ergonomie l.50) · l.241 ; Coupe.png y 86-98 · titre
  « Coupe de CHJ · vue incendie » (24 px, C.3) et « Cliquez une case : l'étage s'ouvre à droite », placés comme sur l'Étage. Les 32 px se prennent sur la légende. (S4, S2)
- [majeure] Toutes · Des annotations de maquette sont dans l'écran : c'est ce qui fait « maquette d'ingénieur ». « Un clic sur CHJ ouvre sa coupe » (l.154) ; « non relevée
  pour la maquette » (l.282) ; « Ordre de la liste : … » (l.271) ; « Le lien … passe par l'étage (BU) … » (l.301) ; « (groupe replié, fin de liste) » (l.328) ; « colonnes toujours
  présentes … défilement » (l.334-335) ; « Ce que fait l'appli », « Si Anand accepte… » (l.359, 377) ; « (défilement) » (l.383) ; « Exemple de Nivelles… » (l.396). Un développeur
  les recopierait · chacune passe en note du canevas, à côté de sa planche (`canvas.json` notes, l.415). La planche ne garde que ce que l'appli afficherait. (S2, S4)
- [majeure] Plans, onglets · Un clic fait changer de lieu sans prévenir. L'onglet Plans de CHJ ouvre CHN, sans onglets, et « Retour à la coupe » ramène à CHJ. L'onglet Locaux de la
  coupe ouvre l'étage A/N00 au lieu d'une couche de la coupe. « Ouvrir l'étage » de A/S-3 ouvre A/N00 · l.72-74, l.160 et 222, l.397 ; Plans.png (fil « PO1 › CHN ») · faire deux
  planches Plans, avec les onglets, le fil et le retour du site : V1 = CHJ (dossier sans plan, bouton), V2 = CHN (liste). Choisir A/N00 sur la coupe. Dessiner la couche Locaux RF. (S4)
- [majeure] Main, Coupe, Locaux · Trop de texte. Main : 440 mots visibles hors en-tête, dont 91 de sources en pied. Coupe : 64 mots sous la légende. Locaux : note de 57 mots,
  dont une phrase déjà sur la ligne des filtres (l.332 et 334), et 33 « non renseigné ». La remarque est déjà faite (T24/TR1.md l.149, R40). « Ok/Nok pas des verdicts » arrive en
  5e phrase · comptage par script ; l.152-156, 238-240, 333-335 · deux phrases restent visibles sur une ligne (« Non relevé = aucune fiche, pas « aucun extincteur » » ;
  « Ok, Nok : statuts encodés au relevé, pas des verdicts de conformité »). Le reste va dans un panneau « Sources et définitions », comme la Méthode (T24/TR2.md l.89). (S2, S1)
- [majeure] Main · L'absence se voit plus que la donnée : 13 encadrés en tirets (« non relevé » ×7, « aucun plan… » ×5, « dossier sans plan ») contre 5 pastilles de données.
  Ces encadrés ont la forme des filtres. Dans une même tuile, « non relevé » est encadré mais « non renseigné » est en texte gris · Main.png ; l.55, 104, 126 contre l.128 · toute
  absence en texte gris sans cadre ; le cadre est réservé aux données et aux contrôles. (S2, S1)
- [majeure] Main, Plans · « 68 PDF le 12/12/2026 » se lit « plans du 12/12/2026 ». Or les fichiers ont été déposés le 11/12/2024 et la date des plans est inconnue (DONNEES_MAQUETTE
  l.65). En V1, « MIHA ne lit pas ce dossier » : 68 et 37 seraient figés dans le code · l.107-108, 363 · en V2 : « 68 PDF · lus le 12/12/2026 ». En V1 : « Dossier Évacuation :
  ouvrir », sans compte, sur la tuile et sur la planche. Montrer les deux dessins à Anand avec la question 2 du TR1. (S4, S3)
- [majeure] Coupe · Clavier et lecteur d'écran : 63 cases à parcourir, bloc par bloc (l.204), avant d'atteindre le panneau. Le focus n'est pas envoyé vers « Ouvrir l'étage ». Pour trouver le pire
  étage, il faut parcourir les cases. Focus et sélection ont le même anneau (ACC 2 px) · l.184 ; `base.py` l.59 · la liste « à voir d'abord » sert de chemin court ; `SetFocus`
  sur le bouton (leçon Studio 5) ; focus blanc de 3 px (comme en C.2 sur l'en-tête) et sélection turquoise ; ordre de tabulation écrit. (S1)
- [mineure] Onglets · Le chiffre des onglets change d'unité : « Extincteurs 296 » compte des fiches ; « Locaux : RF, produits dangereux, RX » vaut 65 (locaux RF du site), puis 34 à l'étage,
  alors que la liste dit « Tous · 65 ». « 4 » apparaît trois fois sur l'Étage (onglet, filtre, sous-titre) · l.243, 254, 277, 304 · écrire l'unité : « 296 fiches », « 34 locaux RF »
  (à l'écran et pour le lecteur d'écran) ; retirer le chiffre du sous-titre. (S4, S1)
- [mineure] Coupe, Étage, Locaux · « Sans donnée réelle », en tirets dans la barre d'onglets, ressemble à un onglet désactivé, et seule une infobulle l'explique. On lit « 2 fiches d'essai »
  à côté de « 3 fiches de test ». L'encadré de l'Étage « Plans, hydrants, centrales » redit la même chose 300 px plus bas · l.82-84, 254, 272-275 · texte gris sans cadre (« Hydrants :
  aucune fiche réelle · Centrales incendie : aucune source ») ; un seul terme, « fiche de test » ; retirer l'encadré de l'Étage. (S4, S2)
- [mineure] Plans · Cartes dans des cartes (section V2 › encadré › liste), alors que C.8 les bannit. Le contour orange, signe du Nok, sert ici à « Doublons possibles ». Le lecteur d'écran
  lit « Ouvrir, lien » huit fois, sur une cible de 16 px de haut · l.374-383 · avertissement en gris avec picto ; ligne entière cliquable (leçon 3) ; nom « Ouvrir <fichier> dans SharePoint ». (S1, S2)
- [mineure] Coupe · Le dessin diffère de l'Environnement : ordre des blocs (A, AdG, Add ici ; A, Add, AdG en Env), blocs en tête ici et en pied en Env. Le sol est à 2,74:1 et passe sur le bas
  des cases N00. Seul un nom gris (écart 2,23:1) marque un bloc sans fiche · l.24, 201, 206-207 ; ENV capture 02 · même ordre et même géométrie que l'Env ; sol à 3:1 ou plus entre N00 et S-1. (S2)
- [mineure] Toutes · Finition. Le h1 fait 24 px sur Main mais 22 px sur Étage et Plans (C.3 : 24). Le bord des filtres et des boutons (#35504F) n'a que 2,02:1. On lit aussi « 4 424 locaux existants * »,
  « 65 locaux · sur 2 étages sur 117 » et « En 10 secondes », et des noms de listes à l'écran (« Helora - Business Units », « BU ») · l.96, 121, 128, 141, 150-151, 253, 395 ; `base.py` l.78 ·
  h1 à 24 px partout ; bord #5E7C7F (3,91) ; « (fiches de test retirées) » ; « 65 locaux RF, sur 2 étages » ; « Pour la direction » ; nom clair, sigle une seule fois (T24 D6). (S2)

## 4. Ce qui manque pour l'utilisateur visé (SIPP, technicien de site, direction)
- Le pire étage d'un coup d'œil : liste classée, donnée par `chj_etages.json` (EC/N00 9 disparus sur 11 ; EBT/N00 4 sur 7 ; A/S-3 2 disparus et 13 Nok expirés sur 19 ; C/S-1 12 Nok sur 15).
- États non dessinés : coupe sans case choisie, filtre « Disparus », couche Locaux RF (A/N00 34, D/N01 31, `chj_etages.json`). Thème clair : L.8 fonce l'orange, contrastes non vérifiés.
  Impression : `Print()` imprime l'écran tel quel, fond sombre compris ; aucune planche de « liste à traiter » imprimée (non vérifié).
- Carte d'identité du site : le bouton existe mais pas la planche. Données : Responsable Prévention, Responsable Sécurité et Référent Signalisation renseignés pour les 7 CHU (DONNEES_MAQUETTE l.68).
- Aucune donnée aujourd'hui : dernier contrôle et échéance ; place de l'extincteur sur un plan de CHJ (39 journaux AutoCAD) ; noms usuels des blocs EBT, EC, CU (K.8).
- Lecture de « 15/19 » par un utilisateur réel : non vérifiée. Taille minimale 11 : la maquette est en px, l'unité de `Size` est à confirmer dans Studio (non vérifié).

## 5. Désaccords entre sièges
1. Chiffre de la case (S3 contre S1 et S2). S3 veut le nombre de disparus dans les cases orange ; S1 et S2 refusent qu'un même chiffre ait deux sens sur une coupe. Tranché : un seul
   format (TR1, décision 2). Les disparus se lisent avec le filtre et la liste « à voir d'abord ». S4 doute encore de la barre oblique : laissé ouvert jusqu'à l'essai de 5 secondes.
2. Notes (S2 contre S1). S2 veut sortir tout le texte ; S1 et le SIPP gardent les deux phrases de sécurité. Tranché : ces deux phrases restent sur une ligne, le reste va dans « Sources et définitions ».
3. Colonnes PD et RX pleines de « non renseigné » (S2 contre S1). S2 propose une seule phrase en en-tête ; S1 garde le mot dans chaque cellule, pour la lecture ligne à ligne et
   l'impression, et M.2 impose ces colonnes. Tranché pour S1 : seule la note de 57 mots part.
4. « Sans donnée réelle » (S4 contre S1). S4 veut le sortir de la barre d'onglets ; S1 le garde près des onglets, car M.2 nomme hydrants et centrales. Tranché : même place, sans cadre.
5. Plans V1 ou V2 (S3 contre S2). Pour S3, une V1 sans compte laisse l'opérateur ouvrir à l'aveugle ; S2 veut montrer la V1 telle qu'elle est. Ouvert : Anand (TR1, question 2).
6. Trait de cote orange du fil d'Ariane (S4). C'est le premier orange vu sur chaque écran, alors qu'ici l'orange signale disparus et Nok. Ouvert : la décision G.1 d'Anand vaut pour tout MIHA.
7. Géométrie de la coupe (S2 contre S3, qui craint de perdre de la largeur). Tranché : ordre et sol de l'Env tout de suite ; géométrie Env si les chiffres tiennent en 37 px (non vérifié).

## 6. Les 3 changements exigés pour la proposition 2
1. **Séparer l'appli de la maquette** : toutes les annotations de maquette (4e constat) passent en notes du canevas. Plans en deux planches (V1 CHJ sans compte, V2 CHN), chacune avec
   les onglets, le fil et le retour de son site. « Ouvrir l'étage » mène à l'étage choisi (A/N00 sélectionné sur la coupe).
2. **Coupe lisible sans explication** : titre et consigne visibles ; clé du chiffre en tête de grille ; légende sur une ligne et les deux phrases de sécurité sur une autre ; panneau
   par défaut « Étages à voir d'abord » (5 lignes cliquables, qui servent aussi de chemin clavier) ; focus distinct de la sélection ; ordre des blocs et sol de l'Env ; état du filtre « Disparus » dessiné.
3. **Absence calme et texte allégé** : absences en texte gris sans cadre (Main, « Sans donnée réelle ») ; un seul terme, « fiche de test » ; chiffres des onglets avec leur unité ;
   « 68 PDF · lus le 12/12/2026 » en V2 seulement ; sources et définitions dans un panneau, hors des pieds de Main, Coupe et Locaux ; liens « Ouvrir » nommés.
