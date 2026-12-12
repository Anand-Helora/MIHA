# INC TR2 · T1 · Table A — Terrain et métier, sur la proposition 1 (12/12/2026)

## 1. Profils ECC appliqués et sièges
- Grilles (contenu tiers) : `quality-nonconformance` (constat, périmètre, responsable, échéance, preuve de clôture), `healthcare-reviewer` (pas de
  faux négatif, essai jamais pris pour réel), `product-lens` (question de chaque écran), `click-path-audit`, `council` (4 voix).
- **SIPP** : « Je vois les constats et leur motif ; je ne vois ni qui agit, ni ce qui a bougé depuis juin. »
- **Site et direction** : « La page dit où l'on sait ; mais l'orange, seul sur CHJ, dit que CHJ est le pire site. »
- **Technicien de tournée** : « Je ne peux pas imprimer la tournée de mon bloc, et l'étage qui s'ouvre n'est pas celui que j'ai choisi. »
- **Contradicteur** (architecte, sceptique, pragmatique, critique) : « La démo contourne les deux impasses du site de démo : ses plans, son étage chargé. »
- Réponses courtes. 10 s : choix du site oui, coupe non (pas de titre, unité dans la légende), étage oui · tournée : non · couches vides :
  honnêtes mais redites, cas CHJ caché derrière CHN · SIPP : « qui » et « depuis quand » manquent · direction : à moitié.

## 2. Ce qui tient
1. Aucun verdict, aucun « 0 », aucune échéance ; une bande de fraîcheur par écran, avec ses verbes (CONTROLE l.17-19 ; captures, bande y 56-86).
2. Coupe : une couche, orange plein réservé au disparu, hachures « aucune fiche » ; 117 cases et totaux recalculés justes (CONTROLE l.9-12).
3. Étage : statut et motif en tête, local à côté, disparus avant Nok (AVIS_SIPP l.49, l.58-63) ; le motif remplace le « Nok » nu.
4. Fiches de test exclues et nommées (A/N00/001, 002, 001.1) ; produits dangereux et RX : « aucun « Oui » réel » (DONNEES_MAQUETTE l.25-28).
5. Plans : V1 et V2 séparées ; date de dépôt distincte de la date du plan ; doublons possibles signalés à CHN (capture Plans, y 342-382).

## 3. Constats (aucun critique : aucune donnée fausse, aucun verdict)
- [majeure] Coupe, Étage · **Pas de tournée** : « Imprimer la liste à traiter » (coupe) ne dit pas son périmètre (site : 172 lignes ?), « Imprimer
  la liste » (étage) donne 4 lignes ; rien par bloc · gen_inc.py l.223-227, l.302 ; AVIS_SIPP l.54 (« par site ou par bloc ») ; bloc A recalculé
  (chj_etages.json) : 35 à traiter (4 disparus, 31 Nok) sur 68, 12 étages · bouton qui suit la sélection : « Imprimer la tournée du bloc A ». (Technicien)
- [majeure] Impression · `Print()` imprime l'écran affiché ; l'historique A4 de MIHA pagine à la main (9 lignes, page suivante puis `Print()`, page
  par page), alors que Locaux met « 65 lignes, défilement » sous un bouton Imprimer · v8/screens/Scr_HistA4.yaml l.6, l.534, l.1058 ; gen_inc.py l.335,
  l.348 · écran A4 dédié ; à ce rythme : 20 impressions pour le site, 4 pour le bloc A ; galerie qui défile tronquée ou non : non vérifié. (Critique)
- [majeure] Choix du site · **Faux négatif** : le seul site relevé est le seul en orange ; CHJ paraît le pire, les 7 autres calmes alors qu'ils ne
  sont pas mesurés · capture Main (orange sur la seule tuile CHJ) ; couverture au 2e rang du panneau, gen_inc.py l.144 · au-dessus des tuiles :
  « Extincteurs relevés sur 1 site sur 8 (CHJ, juin 2026) ; sans fiche, l'état des 7 autres est inconnu ». (Direction, critique)
- [majeure] Choix du site · « 68 PDF le 12/12/2026 » se lit « plans du 12/12/2026 » ; c'est la date de lecture (dépôt 11/12/2024, date des plans
  inconnue) · capture Main, tuiles CHN et CHW ; gen_inc.py l.107-108 ; DONNEES_MAQUETTE l.65 ; DECISIONS_TR1 déc. 7 · « 68 PDF · lus le 12/12/2026 ».
- [majeure] Coupe → Plans · L'onglet Plans ouvert depuis CHJ montre CHN (fil PO1 › CHN, « Retour à la coupe » vers CHJ) ; le cas du site de démo
  (V1 vers 39 journaux AutoCAD) n'a pas d'écran, seulement un sous-titre · gen_inc.py l.74, l.396-399 ; DONNEES_MAQUETTE l.60-61 · planche
  « Plans · CHJ » (« dossier présent, sans plan : 39 journaux AutoCAD, lu le 12/12/2026 ») ; CHN depuis sa tuile. (Technicien, contradicteur)
- [majeure] Coupe → Étage · A/S-3 est sélectionné (15 à traiter sur 19, 2 disparus), mais toute case et « Ouvrir l'étage » mènent à A/N00 (4 Nok) ;
  l'étage qui éprouverait l'ordre et le regroupement par local (local 8 : 6 extincteurs) n'est pas montré · gen_inc.py l.160, l.188, l.222 ;
  DONNEES_MAQUETTE l.55-57 (extrait) · étage ouvert = étage choisi ; relever la liste complète d'A/S-3. (Technicien)
- [majeure] Coupe · **Ni responsable, ni suivi** : « Carte d'identité du site » est un lien vide ; la seule trace de mouvement (2 fiches sur 296
  modifiées après juin) n'est que dans la bande · gen_inc.py l.226 ; DONNEES_MAQUETTE l.68 (responsables renseignés pour les 7 CHU) ; DONNEES l.17 ·
  panneau du site : responsables prévention, sécurité, signalisation (fonctions, AVIS_SIPP l.69) ; « modifiées depuis le relevé : 2 sur 296 ». (SIPP)
- [mineure] Coupe · Aucun titre visible ; le total dans l'unité des cases (172 à traiter sur 296) n'est écrit nulle part · gen_inc.py l.241 (h1
  masqué), l.237 ; 22 + 150 = 172 · titre « CHJ · extincteurs à traiter par étage · 172 sur 296 relevés ». (Direction, technicien)
- [mineure] Étage · Vide redit trois fois (onglets, encadré hachuré de 80 px au milieu de la liste, fiche du local) ; note de développeur à l'écran
  (« Le lien… passe par l'étage (BU) ») ; « EXTIN01 » seul, alors que le code complet est la clé sur papier · capture Étage y 440-520 ; gen_inc.py
  l.263, l.272-275, l.300-301 · un seul encadré ; note sortie de l'écran ; code complet à l'impression (code porté par l'appareil : non vérifié).
- [mineure] Locaux · L'onglet promet produits dangereux et RX : 65 lignes × 2 colonnes « non renseigné » · gen_inc.py l.322 · colonnes gardées (M.2),
  état dit une fois en en-tête (« aucun renseigné sur cet étage ») ; forme de la cellule vide : question 6 de TR1.
- [mineure] Choix du site · Ce qu'ouvre un site sans donnée (H.2 : site, puis coupe) n'est pas montré ; les 7 tuiles ne sont pas cliquables ·
  gen_inc.py l.135 · montrer CHL : « aucune donnée incendie relevée » et ses responsables, seule donnée utile.

## 4. Ce qui manque pour l'utilisateur visé
- Technicien : 6 étages sans fiche dans des blocs relevés, à vérifier sur place (AdG/N02, B/S-3, CH/S-1 41 locaux, D/N04, E/N04, EC/S-2 16 locaux) ·
  chj_etages.json (recalculé). Plan pour trouver le local à CHJ : aucune donnée aujourd'hui dans 00 - Documentation (un plan dans un dossier de
  projet, DONNEES l.53-54). Ordre physique entre blocs (coupe alphabétique, gen_inc.py l.24) : aucune donnée aujourd'hui.
- SIPP, qui agit : Liste des sites (7 CHU renseignés ; 39 sites actifs sur 103 ; noms non relevés, DONNEES l.45).
- SIPP, ce qui a bougé : « Modifié » de SharePoint (2 sur 296 après juin, DONNEES l.17) ; historique des versions : non vérifié. Échéance : aucune
  donnée aujourd'hui (dates en texte, vides ; fréquence non fixée ; R : contrôle par une personne compétente, livre IX, sans fréquence).
- SIPP : les 172 regroupés par motif et par type, pour une demande au prestataire · DONNEES l.18-24 ; l'action par motif est fixée par le SIPP (BP).
- SIPP : « Données à vérifier » incendie : types Inconnu 22 et À vérifier 18, Nok sans motif 1, HEL-Element 1 sur 296, local 048 « … machine RX »
  sans RX, CHJ/PKG/S-2/011 hors coupe · DONNEES l.21-29 ; DONNEES_MAQUETTE l.12-15, l.48.
- Direction : exercices, contrôles (détection, éclairage, portes RF), rapports de la zone de secours : aucune donnée aujourd'hui (AVIS_SIPP §2).
  Charge d'évacuation de KEN (169 lits, DONNEES l.39) : donnée présente, hors M.2, accord d'Anand. Hydrants, centrales : aucune donnée réelle.

## 5. Désaccords
1. **Ordre de la liste** : SIPP par gravité (AVIS_SIPP l.49), technicien local par local. Tranché : écran par gravité (TR1) ; feuille par étage puis
   local, signe de gravité en 1re colonne, disparus comptés en tête. Raison : l'écran sert à décider, le papier à marcher.
2. **Plans** : direction veut CHN (ce que l'appli apporte), contradicteur CHJ (ce que le site de démo donne). Tranché : les deux, chacune depuis son
   site. Raison : une planche que le parcours n'atteint pas promet ce que l'utilisateur ne recevra pas.
3. **Produits dangereux et RX** : direction veut replier les colonnes vides, SIPP s'y oppose. Tranché pour le SIPP (M.2) ; forme de la cellule
   vide laissée ouverte (TR1, question 6).
4. **« Ouvrir la fiche dans SharePoint »** : critique : porte d'écriture qui contourne la lecture seule, et le papier crée un second registre ;
   SIPP : seule boucle de correction après la tournée. Tranché : gardé (MIHA n'écrit rien, SharePoint applique ses droits), libellé « consulter ou
   corriger dans SharePoint, hors MIHA ». Ouvert : qui reporte la feuille dans SharePoint (question au SIPP).
5. **Panneau « En 10 secondes »** : sceptique : la direction n'entre pas par « choisir un site » (tableau de bord, H.3, plus tard) ; direction :
   seule vue du pôle en attendant. Ouvert à Anand ; accord pour y ajouter « modifiées depuis le relevé : 2 sur 296 ».
6. **Site sans donnée** : sceptique : ne pas ouvrir une coupe toute hachurée ; architecte : même navigation pour tous les métiers (H.2). Tranché :
   coupe ouverte, une ligne « aucune donnée incendie relevée » et les responsables. Ouvert : onglet Plans par défaut à CHN, refusé par le
   pragmatique (un onglet ne change pas de place selon le site).

## 6. Les 3 changements exigés pour la proposition 2
1. **Une feuille de tournée par bloc.** Bloc ou étage choisi sur la coupe → « Imprimer la tournée du bloc A : 35 à traiter, 12 étages » ; écran A4
   paginé (modèle Scr_HistA4, nombre de pages annoncé), trié étage puis local ; code complet, type, statut et motif, « fiche modifiée le » ; bande
   de fraîcheur reprise (P2_C l.28) ; en fin de feuille, étages du bloc sans fiche « à vérifier sur place ». Lit la collection de la coupe (P2_B
   l.15), aucune source de plus. Planche ajoutée.
2. **Un parcours vrai sur le site de démo.** Étage ouvert = étage choisi (A/S-3, liste complète à relever) ; Plans depuis CHJ = planche CHJ, CHN
   depuis sa tuile ; titre de coupe « 172 à traiter sur 296 relevés » ; « lus le » pour les PDF ; un seul rappel du vide par écran.
3. **Dire qui, depuis quand, et ce qui n'est pas mesuré.** Couverture au-dessus des tuiles (« 7 sites sur 8 : aucune fiche, état inconnu ») ;
   panneau du site avec responsables (fonctions) et « modifiées depuis le relevé : 2 sur 296 » ; carte d'identité dessinée ; « Données à vérifier ».
