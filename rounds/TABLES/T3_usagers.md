# Table ronde 3 — Expérience utilisateur et adoption (MIHA)

Participants : un designer UX (UX), une utilisatrice novice du service administratif (NOV), un formateur et responsable du changement (FOR).
Matériel lu : `TESTS/CARTE.md`, `TESTS/SYNTHESE.md`, `TESTS/agents/06_novice.md`, `TESTS2/RAPPORT.md`, `DECISIONS.md`, captures `01_garde.png`, `22_local_fiche.png`, code `T25/app_genere/screens/*.yaml` (recherche par grep).

## Débat (bref)
- NOV : « On m'a demandé les m² de mon service. Par le menu, il faut connaître bloc et étage ; seule la case de recherche m'a aidée, et j'ai additionné trois lignes moi-même » (NOV01, R29, capture 35).
- UX : la carte de navigation compte 32 écrans reliés par `Navigate`, et la plupart mènent à 6 à 13 autres (CARTE.md). Le problème n'est pas le nombre d'écrans mais l'absence de point d'entrée par question. La recherche est déjà le meilleur parcours : il faut en faire la porte principale.
- FOR : pour former 30 personnes, ce qui coûte, ce sont les mots. « BU » veut dire étage, « Relire » a deux sens, le vide se dit de huit façons (NOV06, NOV09, NOV13, R95, R97). Sans lexique, chaque session de formation répète les mêmes explications.
- UX : d'accord, mais DECISIONS C.7 garde les sigles métier ; on n'efface pas les sigles, on les explique (info-bulle) et on remplace seulement les mots ambigus à l'écran.
- NOV : « Pendant la lecture, la fiche dit 0 sur 0 renseignés : j'ai cru le local vide » (NOV08, R34). Les attentes de 10 à 25 s (TESTS2) sont acceptables si on sait ce qui se passe.
- FOR : la tablette pour le terrain est demandée par le brief (I.6) mais G.7 dit « PC uniquement » ; la table ne propose pas de mise en page téléphone, seulement une vérification tablette paysage en option, signalée comme conflit.
- Arbitrage : on classe d'abord ce qui débloque une utilisatrice non technicienne dès le premier jour, puis ce qui réduit le coût de formation, puis le confort.

## Propositions classées

### 1. « Ma question » : une page d'accueil par tâche, avant le choix du métier
- Problème : la garde ne propose que des métiers (`01_garde.png`) ; trouver « mon service » exige pôle, site, coupe, bloc, étage (NOV01, R29, DIR05 « trois chemins et trois attentes »). La recherche marche mais elle est cachée dans l'en-tête et limitée au site courant (NOV12, R26).
- Solution : sous la garde, un bandeau de 4 à 6 tâches fréquentes en tuiles (« Surface de mon service », « Trouver un local », « Qui a changé quoi », « Mes projets », « Imprimer pour un comité »), chacune lançant un parcours existant avec ses filtres posés (`Navigate(…, {…})`, comme B.4). Une grande case de recherche au centre, cherchant dans tous les sites par défaut.
- Écrans : Scr_Garde (ou Scr_Pole), Scr_LocauxTB (onglet posé), Scr_Etage (filtre posé), Scr_Projets.
- Effort : M. Gain : élevé ; supprime 3 à 5 clics et le besoin de connaître la structure du bâtiment.
- Conflit : H.5 et H.7 (garde animée « dans l'esprit de Melina », liens vers les métiers) : la proposition ajoute, elle ne retire pas les métiers. À valider par la décision du propriétaire.

### 2. Total par service en tête des résultats de recherche, résultat unique ouvert sur la fiche
- Problème : la recherche « urgences » donne des m² par étage sans total (capture 35, NOV01) ; un résultat unique ouvre l'étage au lieu de la fiche (R26) ; « chirurgie orthopedique » sans accent donne 0 à l'étage (R25).
- Solution : ligne « Service X : n locaux existants, m² total » en tête (règle de comptage unique L.9 : « Existe = Oui ») ; un seul résultat : ouverture directe de la fiche ; comparaison sans accents partout ; bouton « chercher dans tous les sites ».
- Écrans : Scr_Recherche (case d'en-tête des 34 écrans), Scr_Etage, Scr_Local.
- Effort : S à M (calcul en mémoire sur la collection déjà lue ; les colonnes par service du flux de nuit, K.5, le remplaceront quand elles existeront). Gain : élevé, c'est la tâche n°1 de la novice.

### 3. Lexique unique et vocabulaire sans ambiguïté
- Problème : aucune aide ni lexique (R32, NOV05) ; « BU · Item_ID », code « CHJ/A/04/01/0 » différent du titre (`22_local_fiche.png`) ; « Relire » = recharger et vérifier (R95, NOV09) ; « n.c. » à deux sens et huit façons de dire vide (R97, NOV13) ; noms de listes sur les A4 (NOV10).
- Solution : table nommée `Lexique` dans App.Formulas (sigle, sens, exemple), lue par une info-bulle (icône « ? » à côté de chaque sigle) et par un panneau « Lexique » ouvert depuis l'en-tête. Mots fixés : « Actualiser » (recharger), « Vérifier avant d'enregistrer » (ex-Relire), « Enregistrer n changements » ; « étage » à l'écran au lieu de « BU » hors Environnement ; vide = « non renseigné » partout. Détails techniques (Item_ID, ms, noms de listes) regroupés dans un pli « Détails techniques ».
- Écrans : en-tête commun (cmpMenu ou composant en-tête), Scr_Local, Scr_Relire, Scr_LocauxTB, Scr_Env*, Scr_Proj*, Scr_FicheInfl, Scr_HistA4.
- Effort : M (textes surtout). Gain : élevé pour l'adoption ; base du support de formation.
- Conflit : C.7 « sigles métier conservés » : respecté (expliqués, pas retirés). I.3 (noms des listes inchangés) : seuls les libellés visibles changent.

### 4. Attente lisible : voile honnête, durée indicative, Réessayer
- Problème : fiche « 0 sur 0 renseignés » sans voile pendant la lecture (NOV08, R34, capture 21) ; voile sans durée qui disparaît après 60 s ; lectures encore de 10 à 25 s (TESTS2 : étage 10,5 à 25,6 s, Changer l'utilisation environ 20 s) ; chargement annoncé dans une image seulement (R38).
- Solution : un composant « Lecture en cours » unique : texte « Lecture de l'étage, environ 15 s », Label en annonce Live, cibles en dessous hors tabulation, bouton « Réessayer » après 60 s ; les compteurs restent masqués tant que la lecture n'est pas finie (même logique que R13 pour Qualité).
- Écrans : Scr_Local, Scr_Etage, Scr_LocauxTB, Scr_Utilisation, Scr_EnvQualite, Scr_EnvTdb.
- Effort : S à M. Gain : moyen à élevé (évite le faux « local vide » et les abandons).

### 5. Sortie protégée d'une saisie en cours
- Problème : quitter par fil d'Ariane, menu ou recherche pendant une modification perd la saisie sans prévenir (R05, CAS05, TEC06) ; la liste de recherche recouvrait « Annuler » (R24).
- Solution : variable `gSaisieEnCours` posée par Modifier ; en-tête, menu et recherche grisés ou ouvrant une confirmation « Abandonner les modifications ? » ; message unique, même position sur tous les écrans d'écriture.
- Écrans : Scr_Local, Scr_Influences, Scr_Utilisation, Scr_ProjMaj, Scr_ProjParam, composant d'en-tête.
- Effort : S. Gain : moyen ; confiance des utilisateurs qui écrivent.

### 6. Parcours « Comité » : imprimer et exporter en un geste
- Problème : rien n'est prêt pour un comité (R30, DIR03) ; impression des Locaux = écran sombre coupé ; export Projets « bientôt ».
- Solution : un bouton « Imprimer pour un comité » par tableau de bord, ouvrant un écran A4 clair (sur le modèle de Scr_HistA4 et Scr_FicheInfl, qui existent) ; export CSV des listes affichées (décision L.7). Pas de nouvelle liste SharePoint.
- Écrans : Scr_LocauxTB, Scr_Projets, Scr_EnvTdb, + 1 à 3 écrans A4.
- Effort : M. Gain : moyen ; usage direction, visibilité de l'appli.

### 7. Prise en main guidée et aide en contexte
- Problème : aucune aide (R32) ; messages écrits pour l'administrateur vus par tous (R96, NOV11) ; modules en préparation annoncés comme ouvrables (R98).
- Solution : à la première ouverture (drapeau `SaveData` local, sans liste SharePoint), trois écrans d'accueil : « chercher », « lire une fiche », « corriger et vérifier » ; puis un lien « Comment faire ? » par écran qui ouvre un panneau de 3 à 5 lignes. Messages d'administration affichés seulement aux administrateurs (J.1 : le propriétaire seul) ; tuiles « En préparation » non cliquables (G.3).
- Écrans : Scr_Garde, en-tête commun, Scr_ProjParam, Scr_ProjMaj, Scr_Relire, Scr_Pole.
- Effort : M. Gain : moyen ; réduit la formation en salle à une démonstration courte.
- Remarque : le drapeau local `SaveData` ne fonctionne pas dans le lecteur web ; à défaut, le lien « Comment faire ? » reste toujours disponible.

### 8. Accessibilité et clavier : finir les points ouverts
- Problème : case « Aller à » sans anneau de focus sur 28 écrans (R36) ; tuiles de l'Environnement au texte vide pour le Narrateur (R37) ; focus sous le menu déplié (R38) ; Labels cliquables (R41) ; anneau de 2 px au lieu de 3 (R100).
- Solution : FocusedBorderColor et épaisseur 3 px dans le composant d'en-tête ; AccessibleLabel avec site, étage, B2 et état ; SetFocus à l'ouverture du menu ; boutons transparents à la place des Labels cliquables ; Tab ne déclenche pas le saut (R40).
- Écrans : en-tête des 34 écrans, Scr_EnvTdb, Scr_EnvCoupe, Scr_Coupe, Scr_Local.
- Effort : S à M. Gain : conformité aux critères D, utile aussi aux utilisateurs clavier.

Hors classement (conflit) : tablette paysage pour le terrain (brief MIHA, I.6) contre G.7 « PC uniquement » : non proposé tant que le propriétaire n'a pas tranché.

## Architecture cible (pour diagramme)
Points d'entrée
- E1 Garde -> « Ma question » (tuiles de tâches + grande recherche tous sites).
- E2 Recherche d'en-tête (présente partout) -> résultat unique : fiche ; plusieurs : liste avec total par service.
- E3 Menu de gauche (métiers) -> parcours métier H.2 inchangé.
- E4 Lien « Comment faire ? » et Lexique (en-tête, tous écrans).

Parcours principaux
- P1 Surface de mon service : E1 ou E2 -> Résultats (total service) -> Étage filtré -> Fiche du local.
- P2 Trouver et lire un local : E2 -> Fiche du local -> Historique / Influences / Éléments / Plan.
- P3 Corriger un local : Fiche -> Modifier (sortie protégée) -> Vérifier avant d'enregistrer -> Enregistrer -> retour Fiche (message).
- P4 Changer l'utilisation : Étage (sélection) -> Changer l'utilisation -> Vérifier -> Enregistrer -> retour Étage.
- P5 Qui a changé quoi : E1 -> Tableau de bord des locaux, onglet Changements (filtres champ, période) -> Historique du local.
- P6 Suivre un projet : E1 ou menu Projets -> Pilotage -> Fiche projet -> Mettre à jour / Planning / Atlas.
- P7 Comité : Tableau de bord (Locaux, Projets, Environnement) -> Imprimer pour un comité (A4 clair) ou Exporter CSV.
- P8 Environnement (lecture seule) : menu -> Pôle -> Site -> Coupe env. -> Étage env. -> Fiche BU / Fiche flux.

Écrans (regroupés)
- Accueil : Scr_Garde (+ bandeau « Ma question »), Scr_Pole, Scr_Site.
- Navigation bâtiment : Scr_Coupe, Scr_Etage, Scr_Local.
- Écriture locaux : Scr_Relire (« Vérifier »), Scr_Influences, Scr_Utilisation.
- Consultation locaux : Scr_Historique, Scr_Elements, Scr_Bordereau, Scr_LocauxTB.
- Impression : Scr_HistA4, Scr_FicheInfl, + A4 Comité (nouveau, 1 à 3).
- Projets : Scr_Projets, Scr_ProjFile, Scr_ProjMaj, Scr_ProjParam, Scr_ProjPlanning, Scr_ProjAtlas.
- Environnement : Scr_EnvTdb, Scr_EnvCoupe, Scr_EnvEtage, Scr_EnvFicheBU, Scr_EnvFicheFlux, Scr_EnvCircuits, Scr_EnvPoints, Scr_EnvQualite, Scr_EnvProps, Scr_EnvTypes, Scr_EnvHisto.
- Transversal : composant en-tête (recherche, Lexique, Comment faire, sortie protégée), composant « Lecture en cours », table `Lexique`.

## Conflits avec DECISIONS.md
- H.5 / H.7 (garde orientée métiers) : la proposition 1 ajoute des tâches sur la garde ; à valider.
- C.7 (sigles conservés) : respecté, sigles expliqués et non retirés.
- G.7 (PC uniquement) contre brief I.6 (tablette, téléphone) : aucune proposition mobile.
- G.6 / K.8 (aucune modification de liste SharePoint) : aucune proposition n'en demande ; le total par service se calcule en mémoire en attendant K.5.
- B.3 (« pas de rail » sur les écrans de travail) a été remplacé dans les faits par H.1 / H.10 (menu à gauche, cmpMenu) ; la table s'aligne sur H.
