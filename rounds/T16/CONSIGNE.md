# T16 — Table ronde « palette Historique du local + page Historique imprimable » (9 décembre 2026)

Appli Power Apps MIHA, dossier `/home/claude/norah`. Tout en français, sans emoji, sans chiffre inventé.

## Demande d'Anand (16 h 00 – 16 h 03), citée
« dans la page local, la ou il y a les palettes inflences externes et elements. une autre palette qui appelée "Historique du
local" serait cool. avec la page en plus qui va bien ainsi que la possibilité de l'imprimer. un peu comme les deux autres :
influences externes et élements. »
« Remplacer l'onglet par la palette.. pour le resumé ca serait bien de savoir qui a modifié. ainsi que le projet ou autre. »

## Lecture retenue par l'architecte (à respecter)
1. **Scr_Local** : l'onglet « Journal · n » (à côté de « Fiche ») disparaît. La zone centrale ne montre plus que la fiche.
   - Contrôles concernés : `loc_lblVueJournal`, `loc_btnVueJournal`, `loc_galHist`, `loc_lblHistVide`, la valeur
     `locVue = "journal"`, le texte de `loc_lblNote` en mode journal, l'onglet « Fiche » (`loc_lblVueFiche`,
     `loc_btnVueFiche`, `loc_rectOnglet`) qui n'a plus de raison d'être un onglet (à vous de proposer : titre simple
     « Fiche · 28 sur 30 renseignés » à la même place, sans changer le reste du rendu).
   - Le bouton « Réécrire le journal (n) » (`loc_lblRejouer`, visible seulement si `colJournalAttente` n'est pas vide) doit
     rester accessible sur la fiche (c'est une reprise après erreur d'écriture). Gardez-le à sa place ou proposez mieux.
2. **Palette « Historique du local »** dans la colonne de droite, avec « Influences externes » et « Éléments », même dessin
   (fond, icône, titre, résumé, chevron, bouton plein cadre). Géométrie actuelle (écran 1366 × 768) : colonne
   `loc_rectDroite` x 1016 y 144 w 334 h 608 ; plan `loc_imgPlan` y 202 h 232 ; séparateur y 484 ; palette Influences
   y 500 h 116 ; Éléments y 628 h 116 (fin 744). Trois palettes ne tiennent pas telles quelles : proposez une répartition
   (palettes plus basses, plan plus petit…) qui garde le style. Anand : « on ne change rien au graphisme » hors de ce qu'il
   demande ; il faut donc rester sobre et identique en style.
   - **Résumé** de la palette : nombre de changements, date du dernier, **qui** a fait le dernier changement, **et le projet
     ou autre contexte** (Anand : « le projet ou autre »). Proposez une lecture : par exemple le projet du local
     (`gProjet` / `Project_Info`, N° FM), ou le contexte de la dernière ligne (demande Heloise, lot, motif). Justifiez.
   - Icône : même famille que les autres (SVG trait, voir `rounds/T13/A/icones.md`, `tools/design.py`).
3. **Page Scr_Historique** (nouvelle), sur le modèle de Scr_Elements / Scr_Influences : même en-tête (marque, fil d'Ariane
   avec « Local 001 » puis « Historique », « Aller à », thème), même rail, même bouton retour « Local 001 » vers la fiche.
   - Frise complète du local, la plus récente en haut. Par ligne : champ, avant (barré) → après, qui, date (et heure pour
     MIHA), motif / origine, demande Heloise ou lot s'il y en a.
   - Filtres simples : rubrique (Identité, Dimensions, Usage, Technique, Sécurité, Projet, Influences externes, Nom et
     service Heloise), source (MIHA, Heloise V2), période. Sans filtre : tout.
   - En-tête de page : résumé (n changements, premier et dernier, auteurs, projet).
   - Bouton « Imprimer » → **Scr_HistA4** (nouvelle), fiche A4 imprimable sur le modèle de `Scr_FicheInfl`
     (`rounds/T13/C/fiche_infl.py`) et `Scr_Bordereau` (`rounds/T13/C/bordereau.py`) : `UpdateContext({locImpr: true});
     Print()`, fond blanc, encre, en-tête d'identification (site, adresse, bloc · niveau, local, service, projet), tableau
     de l'historique **filtré comme à l'écran**, pied « Anand Reckem - BIM Support » comme les autres fiches si elles l'ont.
     Pagination : regardez comment Bordereau gère une liste longue ; l'historique d'un local reste court (< 60 lignes).
   - Point d'entrée : la palette, et le rail / la recherche si Scr_Elements le fait aussi (suivez le modèle).
4. **Données** : aucune nouvelle lecture SharePoint. Scr_Local lit déjà `colJournal` (journal MIHA filtré sur le local) et
   `colHelDet` (Heloise V2) en `Concurrent`, et prépare `colHist` (Tri, Quand, Qui, Quoi, Pourquoi) — voir
   `v7/screens/Scr_Local.yaml` ligne 6 (OnVisible) et les deux copies dans `loc_btnExtra` / `loc_btnVoir` (lignes ~1029,
   ~1045). Enrichissez `colHist` **une seule fois** à cet endroit (les trois copies) avec les colonnes utiles à la page,
   à la palette et à l'impression (Champ, Avant, Apres, Rubrique, Source, Motif, Origine, Demande, Lot, Jour…). Pas de
   LookUp par ligne de galerie. Inspirez-vous de `colHistEtage` (T15, `rounds/T15/F/t15.py`) : mêmes règles d'affichage
   (Avant barré sauf « vide », Heloise ne montre que ce qui change, origine écrite seulement pour « Changement
   d'utilisation »). Corrigez au passage le défaut T15 : valeur Avant trop tronquée (« N… » pour « Non ») — une valeur
   courte ne doit jamais être coupée.
   - Champs des listes : « MIHA - Journal des locaux » : Title, LocalID, Site, Champ, Avant, Apres, Motif, Origine
     (« Modification », « Changement d'utilisation »), Lot, Demande, Créé, Créé par. « Heloise - Room Change Request
     Details » : ID_Request, Room_Number, Room_Name, Service_Name, Room_Projete, 'Service_Projeté', Créé, Créé par.
   - Le champ « Champ » du journal porte le libellé de la fiche (« Personnes », « Protection incendie »…) ou
     « Influence AH » pour les influences : la rubrique se déduit du libellé via `colFiche` (lib → rub) ou du préfixe
     « Influence ».
5. **Performance** (T14) : rien ne doit ralentir l'ouverture de la fiche. Lire `rounds/T14/ARBITRAGE.md`,
   `rounds/T14/MESURES.md`. Le cache de la fiche (`gFicheCle`, 10 min) doit continuer à éviter toute relecture.
6. **Invalidation** : après une écriture (Relire, Utilisation, Réécrire le journal), l'historique du local doit se mettre à
   jour comme aujourd'hui (le journal est relu avec la fiche).

## Code
Générateur actuel : `python3 tools/miha_t15.py` (écrit v7/). Ordre : miha_t13 → optim T14 → types IfError → t15_c → t15 →
bloc `|-`. Pour T16, livrez dans `rounds/T16/<lettre>/` :
- `t16_<lettre>.py` exposant `ecran(nom, yaml) -> yaml` (post-traitement exact des écrans existants, avec `assert` sur
  chaque remplacement), `formules(en) -> en` (ajouts App.Formulas : icône, fonctions éventuelles, en vérifiant que les noms
  sont libres), et `nouveaux() -> [(nom, yaml)]` pour Scr_Historique et Scr_HistA4, construits avec les aides du
  générateur (`tools/miha.py` : `C`, `lbl`, `img`, `rect`, `bouton`, `emit_screen` ; en-tête et rail : voir comment
  `rounds/T13/B/t13b.py` construit Scr_Elements et `rounds/T13/C/fiche_infl.py` construit Scr_FicheInfl).
- `essai_<lettre>.py` qui régénère v7 en mémoire (comme `tools/miha_t15.py`), applique votre module après t15, puis vérifie :
  YAML valide (`yaml.safe_load`), `fxcheck` sur toutes les formules, noms de contrôles uniques dans l'app, la branche
  d'erreur d'un IfError rend le même type que la branche normale, pas d'`UpdateContext` ni double affectation dans un
  `Concurrent`, aucune formule sur une ligne YAML contenant « : » sans bloc (`bloc()` de miha_t14 s'en charge, vérifiez),
  plus vos propres contrôles (contrôles supprimés réellement absents, plus aucune référence à `locVue = "journal"`,
  `loc_galHist`… ; colonnes de `colHist` identiques dans les trois copies).
- Syntaxe en-US dans le générateur (`T.to_fr` convertit).
- `PROPOSITION.md` : choix, géométrie exacte (x, y, w, h) des trois palettes et du plan, maquette texte de la page et de la
  fiche A4, texte exact du résumé de la palette (cas : aucun changement, journal non lu, lecture incomplète), risques.
  Une maquette SVG/PNG est bienvenue (voir `rounds/T13/A/rendu.py`).

## Interdits
Ne modifier que `rounds/T16/<lettre>/`. Pas de navigateur, pas de Power Apps, pas de SharePoint. Ne pas toucher `tools/`
ni `v7/` (lire seulement). Ne pas publier quoi que ce soit.
