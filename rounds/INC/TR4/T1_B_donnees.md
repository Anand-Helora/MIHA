# INC TR4 · Tour 1 · Table B : données et faisabilité (12/12/2026)
Lu : CONSIGNE TR4, DECISIONS_P4, DECISIONS_TR3, CONTROLE_P3, T1_B de TR3, les 14 captures et sources P4, gen_inc4.py (« l. » sans fichier), gen_inc3.py, PictosInc, les 3 JSON, DONNEES, DONNEES_MAQUETTE, DONNEES_REELLES, n_commun.py, v10 (App.Formulas, Scr_Pole, Scr_Site, Scr_Garde, Scr_HistA4, Scr_Coupe), REVUE_P2 (ENV), T7/socle.
Recalculs python3 : 63 cases, 296 fiches, tournée, plans CHN, sites et pôles ; points par la règle mesurée dans Studio (1 par contrôle, 6 par galerie, ×5 dans une galerie, ×25 imbriquée), qui redonne Scr_Coupe 431, Scr_Etage 395, Scr_HistA4 117, Scr_EnvCoupe 337. Pages Microsoft lues le 12/12/2026.

## 1. Profils ECC et sièges
- Grilles lues comme grilles (contenu tiers), transposées à SharePoint et Power Fx : database-reviewer (types, choix, intégrité d'un report), architect (réemploi des écrans partagés, type TNav),
  performance-optimizer (budget en points, lectures, limite de lignes), code-reviewer (une formule par libellé, cas limites).
- **S1 Données SharePoint** : chaque chiffre des 14 planches refait depuis les JSON ; ce que la feuille de tournée peut rapporter dans les colonnes de choix.
- **S2 Power Apps** : Scr_Pole et Scr_Site sont partagés par tous les métiers ; ce que P4 y change, et ce que Power Apps et SharePoint savent faire pour les plans et les scans (doc publique).
- **S3 Performance** : points par écran (socle recalculé sur Scr_Pole : 144), lecture neuve de colExt (296 lignes, sous la limite par défaut de 500 : learn.microsoft.com/en-us/power-apps/maker/canvas-apps/delegation-overview).
- **S4 Contradicteur** : « aucune fiche » est exact ; le symbole seul suffit ; le zip existe déjà dans SharePoint. Retenu en partie (Q2, Q3, Q5).

## 2. Ce qui tient dans la proposition 4 (ne pas perdre)
1. Coupe : les 63 cases recalculées une à une, symbole juste partout (10 ?, 41 X, 12 V, priorité ? puis X), 54 façades nues dont 2 demi-cases 31 × 15 (N01b, N02b), cases 31 × 33 ; 296 = 22 + 121 + 29 + 124 ;
   A/S-3 = 2 + 13 + 4 sur 19, 7 locaux sur 33, tournée 15 et 35, « 10 étages avec un disparu », fiche d'essai A/N08 marquée et nommée.
2. Pôles et sites tirés des sources : 8, 11, 6, 3, 3, 16, 55, 1 = 103 sites actifs (DONNEES_REELLES l.91-98, DONNEES l.44) ; 8 tuiles PO1 identiques à n_commun (blocs, étendue au format EtenduTexte) ;
   tuiles 300 × 256 au pas de 316 = Scr_Site (TemplateSize 272, WrapCount 4, largeur 1262) ; pictogrammes PO1 à HEL repris tels quels de PolesImg (l.134).
3. État « extincteurs non lus » sur le choix du site, avec « un site sans chiffre ne veut pas dire aucune fiche » et Réessayer (P4_SiteNonLu) : le bon motif, à étendre (constat 1).
4. Tournée : chaque ligne porte le code complet, le local et le statut encodé ; les 9 lignes de la page 1 sont exactes (chj_blocA). Le scan se suffit : MIHA n'a rien à garder de ce qu'il imprime (M.1).
5. Plans CHN exacts : 68 = 30 + 12 + 9 + 8 + 7 + 2 ; bloc A par étage 1, 6, 6, 2, 3, 6, 6 ; les 6 PDF de +4 et leurs tailles ; V2 dite ; « date des plans inconnue ».

## 3. Constats (du plus grave au moins grave)
- [Gravité critique] P4_Pole, P4_Accueil · Une panne de lecture se lirait comme un fait : seul l'écran Site a un état non lu (l.208-209, 233-239) ; la ligne des pôles dit « aucune fiche d'extincteur » dès que le compte est vide (l.162),
  donc aussi pour PO1 si colExt n'a pas été lue ; l'accueil (296, 22, 150, 124 ; l.249-253) n'a pas de variante. colExt n'existe pas dans v10 (aucune occurrence d'« Extincteur » dans screens) : lecture neuve ·
  Scr_Garde l.11-13 (IfError et drapeaux gC/gE) · état par source {lu à hh h mm, non lu} sur l'accueil et le choix du pôle ; « aucune fiche » écrit seulement après une lecture réussie ; planche « Pôle, non lus ».
- [Gravité majeure] P4_PlansCHN · Paquets en un clic sans mécanisme documenté : « Télécharger le bloc A · 30 PDF », 7 liens « étage », « Télécharger tout · 68 PDF » (l.278, 302, 308) · Download() prend une adresse ; sur le web un PDF
  s'ouvre dans un nouvel onglet selon le bloqueur de fenêtres, et Power Apps n'authentifie pas la requête (learn.microsoft.com/en-us/power-platform/power-fx/reference/function-download) ; le zip n'est fait par SharePoint
  que dans la bibliothèque, après sélection de fichiers ou d'un dossier (support.microsoft.com/en-US/onedrive/download-files-and-folders-from-onedrive-or-sharepoint) ; « Launch vers l'URL de téléchargement groupé »
  (DECISIONS_P4 l.24) : aucune adresse publique trouvée, non vérifié ; Graph ne télécharge pas un dossier (réponse Microsoft Q&A, pas une documentation : learn.microsoft.com/en-us/answers/questions/2201182) ·
  « Ouvrir le dossier du bloc », « Ouvrir le dossier du site » (Launch), puis Télécharger dans SharePoint ; étage = PDF ouverts un par un, sauf au bloc S (Q3) ; « le zip est fait par SharePoint, MIHA n'écrit rien ».
- [Gravité majeure] P4_Accueil, P4_Coupe, P4_Etage · « à traiter » a deux sens : 150 sur l'accueil (« ✕ 150 à traiter », l.252) et dans la légende (« X à traiter : expiré ou autre motif », l.94), mais 172 = 150 + 22 dans le titre
  de la coupe et 15 = 13 + 2 sur l'étage A/S-3 ; la tournée dit « à vérifier » pour 35 = 31 + 4 · « à vérifier » = Nok + disparus partout (172, 15, 35 : les nombres des boutons de tournée) ; X = « Nok · 150 ».
- [Gravité majeure] P4_Coupe (panneau) · La ligne X s'appelle « expirés » et reçoit nok_expire seul (l.119) : juste pour A/S-3, fausse sur 23 des 63 étages qui ont un autre motif, où les trois nombres ne font plus le total
  (B/N00 : 1 + 1 + 3 = 5 sur 6, recalculé) · « Nok · n, dont m expirés », comme l'infobulle des cases (l.77-78).
- [Gravité majeure] P4_Pole, P4_Site · Ce sont les écrans partagés de l'appli, et P4 en change le contenu sans dire comment : la couche (Extincteurs ou Plans) n'est pas dans TNav (App.Formulas l.224) ; la tuile mène toujours
  à Scr_Coupe (Scr_Site l.146) ; la ligne « aucun bloc encodé : pas de coupe » (Scr_Pole l.118) disparaît alors que PO6, PO7 et HEL n'ont aucun site avec blocs (n_commun l.87-89) ; l'alerte « Code … commun à n sites »
  (Scr_Site l.122, 130) n'est plus prévue · variable gCouche (texte) plutôt qu'un champ de TNav (Cible, RechCle, 20 écrans) ; Navigate selon gNav.Metier et gCouche ; garder la ligne des blocs et l'alerte.
  Budget (estimation, règle mesurée) : Scr_Pole 198 → environ 210 (bande +7, fil +2) ; Scr_Site 213 → environ 245 (ligne de CHJ : 1 image et 4 étiquettes dans le modèle, +20 ; bande +7 ; fil +3). Sous 300.
- [Gravité majeure] P4_Tournee · La feuille ne rapporte que le Statut : trois cases = Ok, Nok ou Disparu ; Expiré ?, État physique (Valide, Coup, Percuté), Benor et Cartouche (Lisible, Illisible, Inconnu), qui font
  un Nok (DONNEES l.12-13, 18-21), ne passent que par la remarque libre. Case 18 px (l.325), remarque 20 px (l.345) : 1366 px sur un A4 paysage de 277 mm utiles = 0,203 mm/px, soit 3,7 et 4,1 mm (calcul ;
  mise à l'échelle du navigateur non vérifiée) ; la colonne « Statut encodé » imprime les mêmes signes ✕ et ? que les cases (l.342) ; « page 1 » sans total (l.374, 387) alors que le bloc A fait 4 pages
  (9, 11, 14, 1 lignes, même règle de 470 px) ; identifiant TOUR-CHJ-A-20261212 identique pour une tournée d'étage le même jour (l.352) · voir Q1 et changement 3.
- [Gravité mineure] P4_Accueil · « CHJ : 67 locaux RF sur 2 étages » compte A/N00/001 « test » et 002 « TEST » (RF 30, DONNEES_MAQUETTE l.38-40) ; P3 disait « dont 2 fiches de test connues » (gen_inc3 l.267),
  P4 l'a perdu (l.266) · le remettre (AVIS_SIPP : données d'essai jamais montrées comme réelles).
- [Gravité mineure] P4_Etage, P4_EtageFiche · Un statut, deux signes : disparu = ? sur la coupe, le site, l'accueil et la feuille, mais ⊘ (« ⊘ 2 », « Disparu ») sur l'étage ; Nok = X sur la coupe, sablier et ⊗ sur l'étage
  (captures, colonne Extincteurs et panneau) · les trois mêmes signes dans tout le module.
- [Gravité mineure] P4_Site · « 9 blocs » (CHN) et « 8 blocs » (CHL) suivent n_commun l.95, 97 ; DONNEES_REELLES l.100 dit CHN 10/45, CHL 10/30, et les plages de KEN font 60 étages pour 59 · l'appli affichera
  EtenduTexte(BlocsDe), qui ne garde que les étages lus par RangEtage : écart de source à vérifier dans colBU, non vérifié.
- [Gravité mineure] Bandes de P4_Pole, P4_Site, P4_PolePlans, P4_SitePlans · « pôles et sites lus le 8/12/2026 » : l'appli lit colPoles, colSites et colBU à chaque ouverture (Scr_Garde l.11-13) · « lus à l'ouverture, à hh h mm ».
- [Gravité mineure] P4_Accueil (Hydrants) · « modification P3 proposée » désigne la proposition de liste P3 de TR2 (TR2/T1_B_donnees l.57), lue « proposition 3 » sur une proposition 4 · « modification de HEL-Hydrants proposée ».
- [Gravité mineure] PictosInc.fr.pfx · 3 des 4 pictos animés dépassent 3 ko décodés (3 153, 3 232, 3 262 octets ; C.5) ; « infinite » dans les 8 data URI (C.5, G.5 : aucune boucle) · inscrire la boucle demandée
  par Anand à 17 h 26 comme dérogation dans DECISIONS ; alléger les tracés.

## 4. Avis sur Q1 à Q5
**Q1 Fiche des éléments : les deux, chacune à sa place.** La tournée reste la feuille : une ligne par appareil avec son code complet (le scan se suffit, MIHA ne garde rien) ; mais trois cases ne remplissent que le Statut.
Il faut une case par valeur que le SIPP réencode après la tournée (Expiré ?, État physique, Benor, Cartouche ?) : lesquelles, question pour Anand. La fiche d'un extincteur reste à l'écran (P4_EtageFiche) ;
l'imprimer seule demande un 2e écran d'impression (Scr_HistA4 : 64 contrôles, 117 points recalculés) et un Print() par appareil (35 pour le bloc A) : utile pour un appareil, pas pour une tournée.
**Q2 Case : symbole et nombre.** Coût (galerie de cases à plat, REVUE_P2 l.85-99) : symbole seul = image (fond, bord, symbole) + rectangle cliquable en dernier = 2 × 5 = 10 points ; avec le nombre = 1 étiquette de plus,
15 (pas de texte dans le SVG, C.4) ; « * » d'essai = +5 ou un tracé ; écran estimé 261 à 271 points, sous 300, à mesurer dans Studio ; un champ NbVerif de plus dans la table de cases calculée une fois. Le symbole seul cache
27 Nok dans les 10 cases ? et rend pareils des X de 1 à 12 et des ? de 2 à 15 fiches à vérifier : nombre « à vérifier » sur ? et X (somme 172, A/S-3 = 15), V sans nombre ; 3 cases à deux chiffres, 11 px tient dans 31.
**Q3 Paquets : ouvrir le dossier, télécharger dans SharePoint.** Documenté et sans écriture : Launch vers le dossier, puis Télécharger dans la bibliothèque ; SharePoint fait le zip (page support ci-dessus ; Edge ou Chrome ;
68 PDF = 15 032 Ko, loin de la limite de 10 Go par zip). Bloc = dossier existant (CHN_EVAC_BLOC_A…) ; tout = « 09 - Evacuation » ; étage = dossier seulement au bloc S (S_00 3, S_+2 2, S-+1 2, S-1 2), ailleurs sélection à la main.
Download() : un fichier par appel ; plusieurs à la suite, non vérifié (bloqueur) ; adresse de zip groupé : non documentée ; flux qui fabrique un zip : écrit un fichier (M.1). Lecture directe de la bibliothèque par l'appli : page Microsoft non consultée, non vérifié.
**Q4 Lecture du scan : hors MIHA, par AI Builder, résultat écrit là où un flux l'écrit.** Modèle de traitement de documents (PDF, JPG, PNG ; champs, tableaux, cases, écriture manuscrite ; chaque page consomme des crédits AI Builder
à acheter : learn.microsoft.com/en-us/ai-builder/form-processing-faq), lancé par l'action « Process documents » d'un flux : valeurs en texte avec une confiance de 0 à 1, cases en vrai ou faux (learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow) ;
ou prompt avec image ou PDF (< 25 Mo, < 50 pages, 100 s : learn.microsoft.com/en-us/ai-builder/add-inputs-prompt). Exemples Microsoft : Teams, Excel, table Dataverse ; une liste SharePoint = écriture, accord d'Anand (G.6). Non vérifié : cases
dans les lignes d'un tableau (la doc traite les cases comme des champs, les tableaux comme du texte). Questions pour Anand : qui scanne et où dépose le scan, qui valide les valeurs peu sûres, quelle liste reçoit le résultat, qui paie les crédits.
**Q5 « aucune fiche » : régression partielle.** Exact si la lecture a réussi (296 fiches, toutes à CHJ : DONNEES l.15 ; avis du contradicteur), mais la décision 6 (DECISIONS_TR3 l.36) et l'écart 3 (CONTROLE_P3 l.15-17) veulent
« état inconnu » en titre : P4 l'écrit une fois par écran, en note (l.177, 228), contre 7 « aucune fiche » (l.162, 216), sur 95 sites hors PO1. Correction : « état inconnu · aucune fiche lue » sur chaque ligne de pôle et
chaque tuile de site ; « non lus » si la lecture a échoué (constat critique) ; ligne « aucun bloc encodé » gardée pour PO6, PO7 et HEL.

## 5. Les 3 changements exigés pour la proposition 5 (classés)
1. **Un nombre, un mot, et aucune panne lue comme un fait** : « à vérifier » = Nok + disparus, « Nok » = 150 ; panneau « Nok · n, dont m expirés » ; état non lu sur l'accueil et le choix du pôle ; « état inconnu »
   sur les lignes et tuiles sans fiche ; « 67 locaux RF, dont 2 fiches de test connues ». Critère : chaque nombre affiché recalculé par script et égal à la somme de ses parties (172 = 22 + 150 ; 19 = 2 + 13 + 4 ; B/N00 6 = 1 + 2 + 3).
2. **Plans : seulement ce qui est documenté** : ouvrir le dossier (bloc, site, étages du bloc S) et télécharger dans SharePoint ; ailleurs, PDF un par un ; aucun « Télécharger l'étage » en un clic tant qu'un mécanisme n'est pas vérifié.
   Critère : chaque bouton = un Launch vers un dossier ou un fichier présent dans chn_plans.json ; l'adresse de la page support citée dans la spécification.
3. **Feuille de tournée lisible par AI Builder, sans écriture par MIHA** : une case par valeur à réencoder (colonnes à fixer avec Anand) ; cases et remarque agrandies (BP, tailles à fixer par un essai de scan) ; aucun signe de réponse
   dans les colonnes imprimées ; « page n sur N » ; identifiant unique (site, bloc, étage, date, page). Critère : un écran d'impression au gabarit Scr_HistA4 sous 300 points, compté sur le YAML ; une feuille d'essai scannée par Anand.
