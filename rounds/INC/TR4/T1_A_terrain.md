# INC TR4 · T1 · Table A — Terrain et métier, sur la proposition 4 (12/12/2026)

## 1. Profils ECC appliqués et sièges
- Grilles (contenu tiers, lues comme grilles) : `quality-nonconformance` (constat, preuve, clôture vérifiée), `healthcare-reviewer` (ni faux calme ni essai pris
  pour réel), `click-path-audit` (le bouton fait ce qu'il dit), `product-lens` (pour qui, plus petit produit utile), `council` (quatre voix, dont un contradicteur).
- **Responsable SIPP** : « Une case par ligne, c'est un statut par ligne ; mais un X sans motif ne me dit pas quelle colonne corriger, ni où va le scan. »
- **Technicien de tournée** : « Je coche vite ; mais "rien à vérifier" me fait passer devant 33 appareils sans les regarder, et je n'ai pas où noter celui que je
  trouve en plus. »
- **Direction de site** : « La coupe se lit d'un coup d'œil ; mais 9 disparus et 1 disparu ont le même signe, et les 7 autres sites ont l'air calmes. »
- **Contradicteur** (gardien du « truc simple » d'Anand) : « Chaque case ajoutée est une erreur de plus, au stylo comme pour l'IA ; imprimer les Ok, c'est
  6 pages au lieu de 4 pour le bloc A. Et personne n'a désigné qui lit le scan. »

## 2. Ce qui tient (à garder)
1. Trois cases qui répondent chacune à une valeur de la colonne Statut : V Ok, X Nok, ? Disparu (DONNEES l.11) ; le report n'a rien à interpréter sur ce point.
2. Repères aux quatre coins, identifiant en haut et en bas, n° de ligne, code complet, local et type sur chaque ligne, « Croix nette au stylo noir » (P4_Tournee).
3. Fiche d'essai nommée partout : ligne 02 « disparu · valeurs d'essai », « Disparus · 22, dont 1 d'essai », astérisque A/N08, tuile de l'accueil.
4. Pôle puis site comme Locaux, fil d'Ariane, bande de source avec l'heure de chaque source, « Lecture seule : MIHA consulte, n'écrit rien » sur chaque écran.
5. Non lu sans orange, et la phrase juste : « Un site sans chiffre ne veut pas dire « aucune fiche » » (P4_SiteNonLu, gen_inc4 l.239) ; à reprendre sur P4_Site.

## 3. Constats (du plus grave au moins grave)
- [critique] P4_Tournee · « N06 · 3 fiches, toutes Ok, rien à vérifier » : une règle inventée, imprimée sur la feuille de terrain (gen_inc4 l.332 ; P3 disait
  « rien à imprimer », gen_inc3 l.537). Au bloc A, 33 Ok sur 68 ne sont sur aucune ligne ; leurs fiches sont créées le 10/06/2026 (66 sur 68 jamais modifiées
  depuis) ; l'une, CHJ/A/07/86/EXTIN01, est Ok dans un local « Existe = Non » (recalculé, chj_blocA). Un Ok disparu depuis juin ne peut pas être signalé ·
  « toutes Ok à l'encodage, non imprimées » ; portée au choix « à traiter · 35 » ou « toutes · 68 » (4 ou 6 pages, simulation de gen_inc4 l.326-335),
  portée par défaut fixée par le SIPP (BP). (Technicien, SIPP)
- [majeure] P4_Site, P4_Pole · Q5, régression : P3 titrait « État inconnu · 7 sites » (gen_inc3 l.276 ; CONTROLE_P3 écart 3) ; P4 écrit « aucune fiche
  d'extincteur » en gris sous 7 tuiles (gen_inc4 l.216) et 7 pôles (l.162, couleur Encre2 l.170) ; « l'état est inconnu » ne reste qu'en sous-titre de 13 px
  (l.228) et dans le panneau (l.177). Le seul site qui a des fiches porte tout l'orange ; les 7 autres, 5 993 locaux existants comptés le 12/12/2026 à 00 h
  (contre 4 426 à CHJ, DONNEES_MAQUETTE l.8), paraissent calmes ; P3 donnait les locaux de chaque site, P4 les a perdus · bas de tuile « État inconnu · aucune
  fiche · 1 436 locaux existants » en Encre, icône neutre, sans orange ; pôles « État inconnu · aucune fiche » ; en tête de P4_Pole « fiches d'extincteurs :
  1 site sur 103 » (AVIS_SIPP l.55 et l.62). (Direction, SIPP)
- [majeure] P4_Tournee · Le X ne dit pas quoi corriger : « présent, avec un défaut » couvre expiré, percuté, coup, Benor ou cartouche illisible, des choix fermés
  (DONNEES l.12-13). Le motif s'écrit à la main dans 230 × 20 px (l.345), soit 47 à 50 × 4 mm sur un A4 paysage (calcul ; impression non vérifiée) : la partie
  qu'une IA lit le moins bien · colonne « défaut, à entourer » : EXPIRÉ · PERCUTÉ · COUP · BENOR · CARTOUCHE, la remarque libre pour le reste (largeur à mesurer) ;
  règle imprimée : un V ou un ? sur une ligne encodée X ou ? demande une remarque (remplacé ? retrouvé ?) (BP). (SIPP, technicien)
- [majeure] P4_Tournee · Aucune ligne pour un appareil trouvé sur place et absent de la feuille ; avec les Ok non imprimés, le technicien croise au bloc A
  33 appareils qu'il ne distingue pas d'un appareil jamais encodé · 2 ou 3 lignes vierges par page : étage, local, type, « trouvé, non listé » (BP) ; code porté
  par l'appareil : non vérifié (déjà noté en TR3). (Technicien)
- [majeure] P4_Tournee · Q4 sans chemin sur le papier : la note dit « qui lit le scan et où va le résultat reste à décider » (gen_inc4 l.449) ; la feuille n'a ni
  visa ni destinataire. L'écran d'encodage de la V2 n'est pas repris (DECISIONS M.1) et son formulaire (export src/, date non vérifiée) n'a que Titre, BU, Local,
  Type, Statut, trois dates, Firme, Capture : ni état physique, ni Benor, ni cartouche, ni expiré (src/screens/Scr_SIPP_Extincteur.pa.yaml l.828-1351) ·
  « Par (majuscules) … · Visa … » ; pied « Scan à remettre à : … » laissé vide jusqu'à la réponse d'Anand. (SIPP)
- [mineure] P4_Tournee · Identifiant figé « TOUR-CHJ-A-20261212 » (l.352) pour les deux portées (« cet étage · 15 » et « bloc A · 35 » mènent à la même feuille,
  l.123) et pour toute réimpression du jour ; « page 1 » sans total (l.374, l.387), déjà demandé (CONTROLE_P3 écart 8) : une page perdue au scan ne se voit pas ·
  identifiant avec portée et heure (« TOUR-CHJ-A-S-3-20261212-1330 »), « page 1 sur 4 » ; l'IA rattache une case au code imprimé, pas au n° de ligne.
- [mineure] P4_Tournee · Taille sur papier non vérifiée : case de 18 px = 3,7 à 3,9 mm, ligne de 31 px = 6,3 à 6,7 mm, texte de 13 px = 7,5 à 8 pt, pied gris de
  11 px = 6,3 à 6,8 pt, si 1 366 px tiennent 277 à 297 mm (Print() imprime l'écran, CONSIGNE) ; aucune règle pour une case cochée par erreur · essai sur papier
  puis scan avec un technicien avant de figer ; « case fausse : la noircir, cocher la bonne » (BP).
- [mineure] P4_Tournee · En-tête appauvri : « Fiches créées le 10/06/2026, date de la visite non encodée » et « 4 disparus, dont 1 aux valeurs d'essai ; 31 Nok »
  (gen_inc3 l.570-571) ont disparu (gen_inc4 l.372) · les remettre : le technicien doit savoir que le statut imprimé date de juin.
- [mineure] P4_PlansCHN · « Télécharger le bloc A · 30 PDF » promet un clic qui télécharge (click-path) ; documenté : Launch ouvre une page web
  (learn.microsoft.com/power-platform/power-fx/reference/function-param) et SharePoint fait un .zip quand on télécharge un dossier ou plusieurs fichiers
  (support.microsoft.com/en-US/onedrive/download-files-and-folders-from-onedrive-or-sharepoint) · « Ouvrir le dossier du bloc A, puis Télécharger ».
- [mineure] P4_Coupe · Couverture absente dans CHJ même : 11 blocs sur 23 ont des fiches ; les 54 étages sans fiche comptent 1 592 des 4 426 locaux existants
  (recalculé, chj_etages.json) ; le titre ne dit que « 172 à traiter sur 296 fiches » · sous-titre « fiches dans 11 blocs sur 23 ; 12 blocs : état inconnu ».

## 4. Avis sur Q1 à Q5
- **Q1 · La feuille de tournée, oui ; la fiche d'un extincteur seulement si Anand la veut.** Le technicien marche avec une liste, pas avec 35 fiches. Utilisable
  à trois conditions (motif à entourer, lignes « trouvé, non listé », Ok en option) ; lisible par une IA : plausible pour les cases (coins, position, code), faible
  pour la remarque manuscrite ; non essayé. Une fiche seule a déjà un modèle (Scr_FicheInfl, Print() l.868). « Éléments » vise-t-il HEL-Element (DONNEES l.29) ?
- **Q2 · Symbole et nombre pour ? et X, symbole seul pour V.** Seul, « ? » met au même rang EC/N00 (9 disparus sur 11) et 7 étages à 1 disparu ; « X » va de 1
  (7 étages) à 12 à traiter (C/S-1, sur 15), recalculé. La demande d'Anand visait « Ok / Nok » (DECISIONS_P4 l.11) ; retirer les nombres est un choix de P4
  laissé à valider (l.23) ; icône de 13 px et chiffre tiennent dans 31 px (CONTROLE_P3 l.23).
- **Q3 · Par les dossiers, pas par un zip fabriqué.** À CHN, un bloc est un sous-dossier (6 dossiers de bloc, dont S en 4 sous-dossiers d'étage ; chn_plans.json) :
  Launch vers le dossier, puis Télécharger dans SharePoint, qui fait le .zip sans rien écrire (pages citées au §3). Étage hors bloc S : sélection à la main ;
  une adresse de téléchargement groupé appelée par Launch : non vérifié.
- **Q4 · Hors MIHA, par une personne ; MIHA relit.** Le scan devient une liste « code · case · défaut · remarque » (lue par une personne ou une IA hors MIHA) ;
  une personne modifie les fiches de Helora - Extincteurs ; MIHA lit « modifiée le … » et filtre « modifiées depuis la feuille du … » (lecture, clôture visible).
  Pour Anand : qui lit, avec quel outil, où classer le scan (preuve), qui modifie et en quel délai ; « Faite le » va-t-il dans « Date dernier contrôle » (AVIS_SIPP l.12) ?
- **Q5 · Régression, oui.** « État inconnu » est redescendu du titre (P3) au sous-titre gris, et chaque tuile dit « aucune fiche » en gris (constat 2). 102 sites
  sur 103 n'ont aucune fiche (gen_inc4 l.139) ; au pôle 1, 5 993 locaux existants comptés. « État inconnu » en tête de tuile et de ligne, sans orange, avec les locaux.

## 5. Les 3 changements exigés pour la proposition 5 (classés)
1. **Aucune règle ni aucun calme inventés.** Retirer « rien à vérifier » (« toutes Ok à l'encodage, non imprimées ») et offrir la portée « toutes · 68 » ;
   « État inconnu » en tête des 7 tuiles de site et des 7 lignes de pôle, avec les locaux existants et « 1 site sur 103 » ; « 11 blocs sur 23 » sur la coupe.
2. **Une feuille que l'on reporte sans deviner.** Défaut à entourer pour X (EXPIRÉ, PERCUTÉ, COUP, BENOR, CARTOUCHE) ; lignes « trouvé, non listé » ; « Par · Visa » ;
   identifiant avec portée et heure, « page n sur N », règle de correction, en-tête « fiches créées le 10/06/2026 » ; essai papier et scan avec un technicien (BP).
3. **Le retour du scan, dessiné sans écriture MIHA.** Pied « Scan à remettre à : … » (vide jusqu'à la réponse d'Anand) ; filtre « modifiées depuis le … » à l'étage
   et sur la coupe, pour voir la tournée reportée ; les cinq questions de Q4 envoyées à Anand.
