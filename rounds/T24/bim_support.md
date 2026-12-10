# T24 — Essais d'usage du tableau de bord « Locaux » — profil BIM support

Profil : celui qui entretient HEL-ISE, la liste « Helora - Business Units », le flux de nuit « MIHA - Recalcul des totaux BU »
et l'appli MIHA. Essais faits sur les 18 captures de `rounds/T24/captures/` et sur le code
`rounds/T23/F1/screens/Scr_LocauxTB.yaml`, `Scr_Pole.yaml`, `Scr_Coupe.yaml`, `rounds/T23/F1/App.Formulas.fr.pfx` (section T23),
comparés à `docs/FLUX_RECALCUL_BU.md`. Les temps sont des estimations de l'essai, pas des mesures. Les chiffres cités
viennent des captures, de la consigne T24 (contrôle API) ou des documents du dépôt, avec leur source.

## 1. Tâches jouées

| # | Tâche | Chemin suivi | Réussie | Temps estimé | Gêne principale |
|---|---|---|---|---|---|
| 1 | Vérifier le matin que le flux a tourné | Choix du pôle, tuile (18) → tableau, groupe (01) : sous-titre « Totaux calculés le 10/12/2026 à 00:00 », case « Calcul des totaux », « Liste lue à 07:30 » | partiel | 1 min | La tuile n'affiche la date qu'après une première ouverture du tableau dans la session. Le tableau donne une date, pas un résultat du flux : ni le nombre de locaux lus, ni la durée, ni le statut de l'exécution. |
| 2 | Vérifier que les sommes sont justes | Groupe (01, 02), Jolimont (07), bloc A (08), comparés au contrôle API de la consigne | oui | 3 min | Tout concorde : 10 419 locaux, 112 539 m², 7 248 mesurés, 32 138 / 199 254 (16,1 %), Jolimont 4 426, amiante 3 sur 34, RF 67, bloc A 823, amiante 1 sur 2, RF 36. Mais il faut l'API pour le savoir : l'écran n'affiche aucun total de contrôle. |
| 3 | Diagnostiquer un écart entre l'index de recherche et les BU | Jolimont → onglet Services (09) | partiel | 2 min, plus environ 1 min de chargement dans Studio (déjà connu) | « écart +5 455 m² ; 11 étages avec des locaux absents de l'index » : l'écart n'est pas découpé et les 11 étages ne sont pas nommés. |
| 4 | Trouver les locaux sans ligne BU | « Données à vérifier » (05), point « référentiel » ; pied de Jolimont, Blocs (07) et Risques (10) | partiel | 1 min | Constat figé, sans identifiant de fiche. Le clic ouvre « À corriger » de Jolimont, où ces deux locaux n'apparaissent pas. |
| 5 | Contrôler les pseudo-blocs NA / TOUS | Pieds de Jolimont (07) et de Warquignies (12) | partiel | 30 s | « Pseudo-blocs NA, TOUS : hors comptes » ne dit pas combien de locaux y sont rattachés. Le relevé T23 (`rounds/T23/data/bu_par_bloc.txt`) donne 0 partout, mais l'écran ne le dit pas. |
| 6 | Traiter « Données à vérifier » | Bouton « Données à vérifier 20 » (05), défilement, clic sur les points | partiel | 5 min | Pas de statut (à traiter, en cours, clos), pas de responsable. Les constats datés sont écrits dans App.Formulas, et le texte renvoie à des numéros de travail internes. |
| 7 | Repérer une fiche à corriger et l'ouvrir | À corriger (03) → bloc → « Étages » (08) → étage → écran de l'étage (16) → local | partiel | 2 min | Pour A N00, le tableau affiche 67 locaux (08) et l'écran de l'étage 201 locaux (16), avec les mêmes 773 m². L'écran de l'étage n'a pas de filtre « sans surface ». On y voit aussi des lignes « test » / « TEST ». |
| 8 | Vérifier la méthode de calcul | Panneau « Méthode » (06) relu contre `docs/FLUX_RECALCUL_BU.md` | oui | 5 min | Fidèle à la spécification du flux, mais long, en petit corps, avec des renvois internes (« règle v2 de T19 ») et mon prénom dans les règles. |
| 9 | Voir le motif uniforme de Constantinople | Sites (01), Risques du groupe (02), Constantinople, Risques (11), « Données à vérifier » (05), À corriger (03) | oui pour le voir, non pour trancher | 2 min | On ne voit ni les 382 locaux concernés, ni la valeur encodée, ni qui l'a posée. Sous la barre, « 0 / 1 420 renseignés » contredit à l'œil « 382 Non » écrit juste au-dessus. |
| 10 | Préparer une relance des gestionnaires de site | Pied des Sites (01), À corriger (03), Warquignies (12), sites sans local (13) | non | 10 min de recopie | Pas d'export, pas de copie, pas de responsable de site affiché, pas d'e-mail préparé. |
| 11 | Thème sombre et lisibilité | Bascule « Vert sombre » / « Thème clair » (14) | partiel | 1 min | Beaucoup de petits textes gris en italique. 61 libellés en taille 9 et 27 en taille 10 dans l'écran, alors que DECISIONS §C.3 fixe un minimum de 11. |
| 12 | Aller à la coupe et à l'étage depuis le tableau | Jolimont bloc A → « Ouvrir la coupe » (15, N00 choisi) → Locaux → étage (16) ; Warquignies → coupe (17) | oui à l'aller, non au retour | 1 min | Aucun retour au tableau. Le clic sur une ligne de bloc quitte le tableau. Revenir par la tuile remet le tableau sur « Total HELORA ». |
| 13 | Savoir ce qui a changé depuis le calcul | Warquignies → Changements (04) | partiel | 30 s | Le message est honnête (« NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal »), mais l'onglet ne voit rien de ce qui se saisit par ces deux voies, encore les principales aujourd'hui. |

## 2. Ce qui me dérange (du plus grave au moins grave)

1. **Le tableau ne dit pas si le flux a réussi, seulement quand il a écrit.**
   - Où : case « Calcul des totaux » (`ltb_galKpi`), sous-titre `ltb_lblSous`, tuile (18).
   - Ce que je vois : « 10/12/2026, à 00:00 · flux de nuit ». C'est la date la plus récente de « Totaux calculés le ». Le tableau repère bien des étages calculés à des dates différentes (« dates mêlées »), mais ne voit pas une lecture incomplète de HEL-ISE (pagination arrêtée) : la date serait juste et les sommes fausses.
   - Pourquoi ça gêne : les locaux sans BU (2 au contrôle : 10 421 « Oui » dans HEL-ISE selon `rounds/T23/CONSIGNE.md`, 10 419 répartis) ne sont connus que par un constat écrit à la main. Le contrôle « locaux lus = locaux répartis + locaux sans BU » existe déjà dans le flux (étape 6 de `docs/FLUX_RECALCUL_BU.md`) mais n'est publié nulle part. Chaque matin, je dois ouvrir l'historique du flux et l'API pour savoir si les chiffres sont bons.
   - Ce que je voudrais : le flux écrit à chaque passage une ligne de contrôle dans une petite liste (par exemple « MIHA - Contrôle du flux »). Cette ligne contient : date, durée, locaux « Oui » lus, locaux répartis, locaux sans BU et leurs identifiants, statut OK ou écart. Le tableau lit cette seule ligne et l'affiche sous « Calcul des totaux » (« 10 421 lus · 10 419 répartis · 2 sans BU · OK »), avec une alerte si la somme ne tombe pas juste. La durée mesurée permettra aussi de fixer la marge de 30 min, encore provisoire dans la Méthode. C'est une création de liste : je la décide, à noter dans `docs/T12_journal_sharepoint.md`.

2. **Les constats datés sont écrits dans le code et n'ont pas de statut.**
   - Où : « Données à vérifier » (05), points « constat du 10/12/2026 » et « constat du 09/12/2026 ». Ils reviennent en pied de page (`ltb_lblConst`, `ltb_lblRisqConst`, captures 07, 10, 11).
   - Ce que je vois : ces textes sont posés dans `LocCharger` (App.Formulas, section T23).
   - Pourquoi ça gêne : pour clore le constat de Constantinople après ma décision, ou celui des locaux sans BU quand ils seront rattachés, je dois modifier App.Formulas, recoller et republier. Personne ne voit qui traite quoi, ni depuis quand.
   - Ce que je voudrais : une liste SharePoint « MIHA - Constats » (texte, famille, site, bloc, statut à traiter / en cours / clos, responsable, date, décision), lue à l'ouverture. Le panneau affiche le statut et un filtre « à traiter ». Les points calculés à l'ouverture restent calculés.

3. **Deux comptes différents pour le même étage.**
   - Où : capture 08, ligne N00 du bloc A : 67 locaux, 773 m² connus. Capture 16, écran de l'étage A N00 : « 201 locaux », « Surface : 773 m² pour l'étage ».
   - Pourquoi ça gêne : un gestionnaire conclura que l'un des deux est faux. Probablement, l'écran de l'étage liste toutes les lignes de HEL-ISE, « Existe = Non » comprises (à vérifier).
   - Autre point sur la même capture 16 : les lignes 001 « test » (87,1 m²), 001.1 « TEST » et 002 « TEST » (6,5 m²) sont visibles. Si elles sont « Existe = Oui », leurs m² entrent dans les 773 m² de l'étage et dans les 112 539 m² du groupe (à vérifier).
   - Ce que je voudrais : sur l'écran de l'étage, « 201 lignes, dont 67 existantes » et un filtre « existants seulement ». Dans « Données à vérifier », un point « fiches d'essai » : le flux peut compter les noms « test » dans le même script et le publier avec le contrôle du point 1.

4. **« À corriger » compte comme remplies les réponses « à confirmer ».**
   - Où : groupe, À corriger (03), `ltb_galCorCh`.
   - Ce que je vois : « Produits dangereux 3,7 % », « RX 3,7 % », sans autre mention. D'après les Risques (02), ces réponses sont « 1 Oui · 382 Non, dont 382 à confirmer » : le taux tient presque entièrement aux réponses de Constantinople à confirmer.
   - Pourquoi ça gêne : la case « Remplissage » le dit (« dont 764 à confirmer ») et le panneau Risques aussi, mais pas cet onglet. L'avancement paraît meilleur qu'il n'est.
   - Ce que je voudrais : sous Produits dangereux et RX, la même mention « dont 382 à confirmer », ou le taux sans ces réponses.

5. **Motif uniforme de Constantinople : visible, mais rien pour décider.**
   - Où : Constantinople, Risques (11), `ltb_lblRisqN` et `ltb_lblRisqD`.
   - Ce que je vois : sous la barre, « 0 / 1 420 renseignés » ; au-dessus, « 0 Oui · 382 Non, dont 382 à confirmer ». Le texte sous la barre coupe la partie « + 382 à confirmer ». Autre problème : le « Non » est calculé comme « renseigné moins Oui ». Le flux ne compte pas les « Non » en tant que tels (renseigné = non vide).
   - Pourquoi ça gêne : si la liste de choix de HEL-ISE contient autre chose que Oui et Non, l'écran appelle « Non » ce qui n'en est pas (liste des choix à vérifier). Surtout, pour décider de l'origine de ces valeurs, je dois voir les fiches, la valeur posée, l'auteur et la date. Le tableau ne donne que des sommes par étage.
   - Ce que je voudrais :
     - sous la barre, « 0 / 1 420 renseignés, hors 382 à confirmer » ;
     - dans le détail, « 382 réponses autres que Oui », sauf si les choix ne sont que Oui et Non ;
     - un lien « Voir ces locaux dans HEL-ISE » qui ouvre une vue SharePoint de HEL-ISE filtrée sur Constantinople, avec ces colonnes, « Créé par » et « Créé ». La vue est à créer une fois, puis à ouvrir par un lien.

6. **Locaux sans ligne BU : sans identifiant et sans accès à la fiche.**
   - Où : « Données à vérifier » (05), point « référentiel ».
   - Ce que je vois : « TEST » et « Compacteur 1 » sont nommés, sans leur identifiant. `docs/FLUX_RECALCUL_BU.md` donne 59004 et 59006. Le clic ouvre « À corriger » de Jolimont, où ils n'apparaissent pas.
   - Ce que je voudrais : l'identifiant et un lien vers chaque fiche (écran du local ou élément SharePoint). Le point disparaît quand le contrôle du flux (point 1) en compte 0.

7. **Écart entre l'index et les BU : non expliqué, et un risque de lecture tronquée.**
   - Où : Jolimont, Services (09), `ltb_lblServH`.
   - Ce que je vois : « Services de l'index : 60 116 m² ; surfaces des Business Units : 54 661 m² ; écart +5 455 m² ; 11 étages avec des locaux absents de l'index ». Le pied précise que l'index date du 09/12 et compte les lignes « Existe = Non ». Les deux côtés ne portent donc ni sur les mêmes locaux, ni sur la même date.
   - Ce que je voudrais :
     - l'écart découpé en trois parts : m² des lignes « Existe = Non » de l'index, m² des étages absents, reste ;
     - les 11 étages listés et cliquables ;
     - les deux dates côte à côte.
   - Risque à vérifier : le contrôle de « limite de lecture » compare le nombre de lignes reçues à 2 000 (`ProjLimiteLignes`). La lecture, elle, est plafonnée par le réglage « limite de lignes de données » de l'appli. Si ce réglage est inférieur à 2 000, une lecture tronquée de l'index, ou de la BU (402 lignes aujourd'hui), passerait sans alerte. Il faut vérifier ce réglage et faire comparer le contrôle à cette valeur.

8. **La navigation quitte le tableau sans chemin de retour.**
   - Où : capture 07, « Clic sur un bloc : sa coupe » (`ltb_btnLieu`) ; captures 15, 16 et 17 (fil d'Ariane « Locaux > Pôle hospitalier > … ») ; tuile `pol_btnTdb`, qui remet le tableau sur le groupe.
   - Ce que je voudrais :
     - le clic sur une ligne de bloc ouvre ses étages dans le tableau ; « Coupe » devient le lien secondaire ;
     - un bouton « ← Tableau de bord » sur la coupe et sur l'étage quand on vient du tableau, avec le site et le bloc retrouvés au retour.

9. **Des textes qui ne parlent qu'à l'équipe de développement.**
   - Où : « Données à vérifier » (05), « Méthode » (06), Changements (04), en-têtes de colonnes (01).
   - Ce que je vois :
     - renvois internes : « journal T12 », « (T13, T19 C) », « relevé HEL-ISE de 20 h 40 (T19) », « la règle v2 de T19 » ;
     - textes internes à l'écran : « L'écran affiche : … » sous chaque point ;
     - ancien nom : « NoraH V2 » ;
     - abréviations : « champs r / a », « BU », « pseudo-blocs », « motif uniforme » sans explication ;
     - mon prénom dans les règles : « question à Anand », « décision d'Anand ».
   - Ce que je voudrais :
     - des mots simples : « champs remplis / à remplir », « Business Units (liste des étages) » ;
     - retirer les numéros de travail et les lignes « L'écran affiche » ;
     - « BIM support » à la place de mon prénom, avec un contact, pour que les règles restent vraies si quelqu'un d'autre reprend l'appli.

10. **Lisibilité, surtout en sombre.**
    - Où : tout l'écran, capture 14.
    - Ce que je vois : dans `Scr_LocauxTB.yaml`, 61 libellés en taille 9 et 27 en taille 10, alors que DECISIONS §C.3 fixe 11 au minimum. En sombre, « non renseignée », « vide » et « aucun degré » sont en gris, en italique et en 9 ou 10 : difficiles à lire en 1366 × 768.
    - Ce que je voudrais : 11 au minimum pour les sous-lignes, les en-têtes de colonnes et les pieds, et un contraste vérifié pour le gris italique sur le fond sombre.

11. **La tuile ne renseigne pas sur la fraîcheur avant l'ouverture du tableau.**
    - Où : capture 18, `pol_lblTdbPrep`.
    - Ce que je vois : « 10 419 locaux existants · totaux du 10/12/2026 à 00:00 » ne s'affiche qu'après une lecture du tableau dans la session. Sinon, la tuile affiche un texte générique.
    - Ce que je voudrais : à l'ouverture de l'écran des pôles, lire la seule date de calcul la plus récente (une ligne) et afficher « calcul de la nuit fait à 00:00 » ou « calcul de la nuit manquant ».

12. **L'onglet Changements ne voit pas la plupart des saisies.**
    - Où : capture 04.
    - Ce que je voudrais : en plus du journal MIHA, le nombre de fiches HEL-ISE modifiées depuis le calcul, toutes sources confondues, par un filtre sur « Modifié ». La délégation et l'index de colonne sont à vérifier avant.

13. **L'onglet Services est lent, et le code y est pour quelque chose (à confirmer par une mesure).**
    - Où : onglet Services.
    - Ce que je vois : la lecture prend environ une minute la première fois (déjà connu). En plus, l'écran appelle 6 fois la fonction de rapprochement services / BU (texte et couleur du titre, lien « Lire l'index », bouton, visibilité de la galerie). Chaque appel refiltre l'index et les BU.
    - Ce que je voudrais : calculer le rapprochement une fois, après la lecture de l'index et à chaque changement de site, puis seulement l'afficher.

14. **Le menu latéral du tableau ne montre aucune entrée active** (capture 01). Dans la phase 1, on ne sait pas où l'on est dans le menu. Mineur.

## 3. Ce qui manque pour mon métier

- Le contrôle du flux (lus, répartis, sans BU avec identifiants, durée, statut) et un lien vers l'historique d'exécution du flux.
- Le bouton « Recalculer » réservé aux administrateurs, prévu par la spécification du flux (déclencheur manuel), absent en phase 1.
- Une liste des constats avec statut et responsable (point 2).
- Des liens vers HEL-ISE filtré : locaux à confirmer de Constantinople, locaux sans surface d'un bloc, locaux sans BU.
- La liste des locaux, et pas seulement des étages, pour les métrés à faire, ou un filtre « sans surface » sur l'écran de l'étage.
- Copier ou exporter :
  - une copie du résumé d'un site (fonction Copier de Power Apps) ;
  - un fichier de la liste « À corriger » ;
  - un e-mail préparé au responsable du site, tiré de la Liste des sites (Outlook est déjà connecté à l'appli).
- Le rapprochement inverse entre la Liste des sites et les BU. Le tableau dit « 24 sites structurés dans les Business Units » et « Liste des sites : 103 sites actifs » (01), mais ne liste pas les sites actifs absents des BU.
- Une alerte sur les fiches d'essai (« test », « TEST ») encore comptées.

## 4. À garder

- Les mots honnêtes : « surface non renseignée » jamais « 0 m² », « vide » distinct de 0, « sans objet », « non calculé ».
- Les fractions partout (« 3 624 / 4 426 mesurés », « 32 138 / 199 254 champs »).
- La date du calcul en tête, avec « Liste lue à … » et « Relire ». La détection des étages calculés à une autre date.
- Des chiffres qui concordent avec le contrôle API (tâche 2).
- La Méthode, qui reprend la règle du flux mot pour mot (tâche 8).
- Les réponses « à confirmer » toujours séparées des autres, et le constat de Constantinople qui reste même si le drapeau calculé tombe.
- La distinction « calculé à l'ouverture » / « constat du … » dans « Données à vérifier », et le compte (20) sur le bouton.
- « À corriger » trié par locaux sans surface, avec le type de chantier (« métré », « inventaire entier (aucun champ) »).
- Les services « tels qu'encodés », avec l'écart à la BU et la source datée.
- Les 17 sites sans local repliés, et la phrase de périmètre (sites et blocs des BU, sites actifs).
- La mise en garde sur les risques (« ne remplace ni l'inventaire amiante, ni… »).
- La coupe ouverte avec le bloc choisi et N00 présélectionné (15).

## 5. Mes trois demandes prioritaires

1. **Publier et afficher le contrôle du flux.** Le flux écrit une ligne de contrôle : locaux « Oui » lus, répartis, sans BU avec identifiants, durée, statut. Le tableau et la tuile l'affichent.
   - Critère : sous « Calcul des totaux », on lit les quatre nombres et le statut. Si lus ≠ répartis + sans BU, une alerte s'affiche. Le constat figé des locaux sans BU est remplacé par ce compte, avec un lien vers chaque fiche.
2. **Sortir les constats du code.** Ils passent dans une liste SharePoint avec statut, responsable, date et décision. Chaque point mène au bon endroit : fiche, ou vue HEL-ISE filtrée pour le motif de Constantinople.
   - Critère : je clos le constat de Constantinople depuis SharePoint, sans recoller App.Formulas. Le panneau ne montre plus que les points « à traiter ».
3. **Un même compte partout et un retour au tableau.** L'écran de l'étage distingue les lignes et les locaux existants (« 201 lignes, dont 67 existantes »). « À corriger » signale les réponses à confirmer. La coupe et l'étage ont un bouton de retour au tableau, avec le site et le bloc retrouvés.
   - Critère : sur A N00, les deux écrans donnent 67 locaux existants. Les deux trajets « tableau → coupe → retour » et « tableau → étage → retour » ramènent au même site et au même bloc.

## 6. Division par zéro : piste

La cause a été trouvée par la collection d'erreurs de App.OnError (information du coordinateur). Elle concorde avec ma lecture du code.
- **Contrôles :** `ltb_rectServCote`, propriété Width (Scr_LocauxTB.yaml, ligne 2846), et `ltb_rectServA2`, propriété X (ligne 2860), dans la galerie `ltb_galServ` (onglet Services).
- **Calcul :** les deux contrôles divisent la surface du service (M2) par une colonne Mx. Mx est ajoutée et protégée dans les Items de la galerie (ligne 2769), mais pas là où elle est utilisée.
- **Pourquoi Constantinople :** ce site n'a aucun service dans l'index de recherche, donc la liste est vide. Studio évalue alors le modèle de la galerie avec un ThisItem vide, donc Mx vide, d'où la division par zéro.
- **Même schéma ailleurs :** `ltb_rectCorB`, propriété Width (ligne 2573), avec Mx venant des Items de `ltb_galCor` (ligne 2476).
- **Correctif :** garde Max(ThisItem.Mx, 1) sur les trois propriétés.

Pour la recette :
- Les autres divisions de l'écran sont déjà protégées là où elles sont utilisées (lignes 487, 874, 2149, 2157, 2159).
- Scr_Coupe ne divise que par 2 et Scr_Pole ne divise rien.
- Les fonctions appelées (LocPct, GeoCoupe, SilhouetteSvg) ont leur garde.
- La section T23 n'utilise ni Average ni Mod.
- Règle à garder : toute division se protège là où elle est utilisée, pas seulement dans les Items. La collection d'erreurs de App.OnError reste active pendant la recette.
