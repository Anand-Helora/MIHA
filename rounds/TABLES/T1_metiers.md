# Table ronde 1 — Terrain et métiers (19/12/2026)

Participants (rôles) : gestionnaire technique de site (GT), conseillère en prévention incendie (PI), chef de projet travaux (CP).
Sources lues : `rounds/TESTS/CARTE.md`, `rounds/TESTS/SYNTHESE.md` (R01 à R100), `rounds/TESTS2/RAPPORT.md`, `rounds/DECISIONS.md`, `rounds/CONTEXTE.md`, `rounds/ALLEG/MESURES.md`, écrans `rounds/T25/app_genere/screens/`.

## Débat (résumé)
- GT : « Sur le terrain, je pars d'un local, pas d'un pôle. La recherche ouvre l'étage au lieu de la fiche (R26), le saut prend 14 s (TESTS2), et on compte les locaux de trois façons (R11). Je veux une seule porte d'entrée et un seul chiffre. »
- PI : « Mon module est en lecture seule (M.1), très bien. Mais la fiche du local ne montre pas les risques correctement (R21 : Amiante Oui de la même couleur que Intrusion Non), aucun A4 ne les porte (R22), la liste de l'étage n'a aucun signe de risque (R60). Je fais ma tournée avec la feuille A4 de Scr_IncTournee : elle doit porter ces risques. »
- CP : « Ce qui me fait peur, c'est l'écriture : si le journal échoue, la trace est perdue (R03, aucun SaveData dans l'appli, vérifié par grep). Et "Toutes 119" sur 267 projets (R15), "A : 0" alors que rien n'est comparable (R10) : un directeur lit "pas de dépassement". »
- GT contre CP : refondre toute la navigation ? Non : DECISIONS H.2 impose pôle → site → coupe → étage → local ; on garde ce chemin et on ajoute un raccourci direct (déjà prévu en H.6).
- PI contre GT : une vue « par service » (R29) ? Utile, mais dépend des colonnes que le flux de nuit doit fournir (K.5) : on la classe plus bas.
- Accord : priorité à ce qui fiabilise les écritures et à ce qui sert la visite d'un local ; pas de nouvelle liste SharePoint sans accord (G.6, K.8).

## Propositions classées

### 1. Écriture traçable même en cas d'échec
- Problème : le journal est écrit après HEL-ISE et la Liste des projets ; en cas d'échec, ses lignes restent en mémoire seulement (R03, B/M). Aucun `SaveData` dans `screens/*.yaml` ni `App.Formulas.en.pfx` (grep du 19/12). Relecture du journal par la colonne « Lot » non indexée, refusée au-delà de 5 000 lignes (R02, bloquant à terme).
- Solution : une UDF commune `EcrireAvecJournal` : ligne de journal « en cours » d'abord, puis Patch métier sous `IfError`, puis confirmation ; lignes en échec gardées par `SaveData` et proposées au démarrage (bandeau « n écritures à confirmer ») ; relecture du journal par Title (déjà indexé) au lieu de Lot.
- Écrans : Scr_Local, Scr_Relire, Scr_Influences/Scr_FicheInfl, Scr_Utilisation, Scr_ProjMaj, Scr_ProjParam, Scr_Garde (rappel).
- Effort : M. Gain : aucune modification sans trace ; supprime le blocage annoncé à 5 000 lignes.

### 2. « Mode saisie » verrouillé et motifs explicites
- Problème : une saisie part sans prévenir si l'on sort par le fil d'Ariane, le menu ou la recherche (R05) ; « Existe » passe à Non sans précision alors qu'il retire le local des totaux, motif pré-choisi (R04) ; journal rattaché d'office au projet du local (R08) ; demande Heloise créée avant l'écriture (R06).
- Solution : variable `gSaisie` ; quand elle est vraie, rail (`Cmp_Rail`), fil d'Ariane et « Aller à » demandent confirmation ; « Existe » dans les champs sensibles, motif vide par défaut ; dossier choisi (vide par défaut) écrit au journal ; demande Heloise créée après l'écriture réussie.
- Écrans : Scr_Local, Scr_Relire, Scr_Utilisation, Scr_ProjMaj, Cmp_Rail.
- Effort : M. Gain : plus de perte de saisie ni de local sorti des totaux par erreur.

### 3. La fiche du local comme poste de travail du terrain (risques visibles et imprimables)
- Problème : risques mal colorés et vides affichés « à compléter » alors que plus de 99 % sont sans réponse (R21) ; aucun A4 avec amiante, produits dangereux, RX, et pas de bouton d'impression sur la fiche (R22) ; pas de signe de risque dans la liste de l'étage (R60) ; le plan PDF ne repère pas le local (R62).
- Solution : bloc « Risques » unique (amiante, produits dangereux, RX, degré RF) : Oui en couleur d'alerte, vide « inconnu », rappel de l'avertissement du tableau de bord ; pastille de risque dans la galerie de l'étage ; bouton « Fiche A4 » (pattern `Print()` déjà présent dans Scr_FicheInfl, Scr_HistA4, Scr_IncTournee) ; la feuille de tournée incendie reprend ce bloc pour les locaux visités.
- Écrans : Scr_Local, Scr_Etage, Scr_FicheInfl (A4 étendu), Scr_IncFiche, Scr_IncTournee.
- Effort : M. Gain : la conseillère en prévention et le gestionnaire voient et emportent les risques ; lecture seule de l'incendie respectée (M.1).

### 4. Aller droit au local, en une lecture
- Problème : recherche par index tenu par MIHA seul, limitée au site courant, qui ouvre l'étage (R26) ; saut par code lit tout l'étage et jusqu'à six listes (R23), environ 14 s (TESTS2) ; filtre de l'étage sensible aux accents (R25) ; formats « rdc », « N01 », « A 13 » mal lus (R92).
- Solution : un résultat unique ouvre Scr_Local directement (LookUp du seul local par Title, étage lu ensuite en arrière-plan) ; normalisation commune des termes (accents, rdc, espaces) dans une UDF ; option « tous les sites » ; date de l'index affichée. Conforme à H.6 ; l'index de Title reste une question à Anand (F, G.6).
- Écrans : en-tête de tous les écrans (case « Aller à », Cmp_Res, Cmp_ProjRes), Scr_Local, Scr_Etage.
- Effort : M. Gain : de 14 s environ à une lecture de fiche (environ 10 s mesurés) ; moins de clics pour le terrain.

### 5. Chiffres honnêtes : une règle de comptage, des zéros qui disent « non calculable »
- Problème : trois règles de comptage des locaux (R11, tranché en L.9 mais à appliquer partout) ; « A : 0 » sans aucun engagé (R10) ; « Toutes 119 » sur 267 projets (R15) ; « 3 BU avec un flux B2 » présenté comme complet (R19) ; tuile qui accuse le flux (R12) ; sites comptés différemment entre Locaux et Environnement (R14).
- Solution : formule nommée `LocauxExistants` (Existe = Oui) employée par Scr_Etage, Scr_LocauxTB, Scr_Env* ; « non calculable · 0/N » quand la base manque ; « En cours » + « Hors cycle : n » + file « Statut à renseigner » ; compte des sites par nom distinct dans Scr_Pole.
- Écrans : Scr_Etage, Scr_LocauxTB, Scr_Pole, Scr_Projets, Scr_ProjFile, Scr_EnvTdb, Scr_EnvQualite.
- Effort : S à M. Gain : un directeur ou un chef de projet ne lit plus un faux « tout va bien ».

### 6. Projets : « mes projets », fraîcheur et garde-fous de montants
- Problème : pas de vue « mes projets » (R81, « Projet Par » = gestionnaire, J.4) ; les Projets ne se relisent pas seuls (R18) ; « Suivi budgétaire au » figé (R17) ; réglage « Suivi ancien » non branché (R16) ; aucune alerte d'ordre de grandeur (R76) ; trois cas de dérive sans point (R77) ; fin sans début non comptée (R78).
- Solution : filtre « Mes projets » (User().Email contre « Projet Par ») par défaut dans Scr_ProjFile ; relecture après 10 min comme les Locaux ; branchement du réglage ; avertissement (non bloquant) si un montant varie de plus d'un facteur 10 ; règles de dérive complétées.
- Écrans : Scr_Projets, Scr_ProjFile, Scr_ProjMaj, Scr_ProjParam.
- Effort : M. Gain : le chef de projet arrive sur sa file, avec des chiffres à jour ; moins d'erreurs de saisie.

### 7. Dossier « comité » : impression et export par module
- Problème : rien n'est prêt pour un comité (R30) ; export Projets « bientôt » ; demandé par Anand (K.6 export Excel, L.7 impression et export CSV/Excel).
- Solution : page A4 claire du tableau de bord des locaux (Print déjà présent dans Scr_LocauxTB, à mettre en thème clair et sans listes coupées) ; impression de la file des projets ; export CSV par texte à copier (fonction de canevas, sans licence premium) des listes filtrées.
- Écrans : Scr_LocauxTB, Scr_ProjFile, Scr_EnvTdb, nouvel écran A4 Scr_ProjA4 (même modèle que Scr_HistA4).
- Effort : M. Gain : réunion préparée depuis MIHA, sans recopie.

### 8. Lexique et langage du terrain
- Problème : sigles jamais expliqués, « BU » pour « étage », textes techniques (« lecture en 18506 ms ») (R32) ; vide dit de huit façons, « n.c. » à deux sens (R97) ; « Relire », « Écrire », « Enregistrer » pour le même geste (R95) ; métiers en préparation annoncés « ouvrir MIHA sur ce métier » (R98, vérifié dans Scr_Garde).
- Solution : table nommée `Lexique` (sigle, définition) lue par les info-bulles ; libellés unifiés (« Vérifier puis enregistrer ») ; un seul mot pour le vide (« non renseigné ») ; garde conforme à G.3 (tuile « En préparation », non cliquable).
- Écrans : tous (en-tête, info-bulles), Scr_Garde.
- Effort : S. Gain : un nouvel agent technique ou un auditeur comprend l'écran sans formation.

Non retenu ici, signalé : photo hebdomadaire (R31) et vue par service (R29) supposent une nouvelle liste ou de nouvelles colonnes du flux de nuit (K.5, K.8, G.6) : accord d'Anand requis. Aucune proposition ne contredit DECISIONS.md.

## Architecture cible (pour diagramme)

### Modules
- Socle : App.Formulas (palette gPal, Lexique, LocauxExistants, normalisation de recherche, EcrireAvecJournal), Cmp_Rail, en-tête commun avec « Aller à », file d'écritures en attente (SaveData).
- Locaux (lecture + écriture).
- Sécurité incendie (lecture seule, M.1).
- Environnement (lecture seule sur Melina-*, K 11/12).
- Projets (lecture + écriture).
- Impressions et exports (transversal).
- Entretien, Maintenance, Documents et BIM, Éléments : tuiles « En préparation » (G.3, H.1).

### Écrans
- Inchangés : Scr_Garde, Scr_Pole, Scr_Site, Scr_Coupe, Scr_Etage, Scr_Historique, Scr_HistA4, Scr_Bordereau, Scr_Elements, Scr_Inc* et Scr_Hyd*, Scr_Env*, Scr_ProjAtlas, Scr_ProjPlanning.
- Renforcés : Scr_Local (bloc Risques, bouton A4, mode saisie), Scr_Relire, Scr_Utilisation, Scr_ProjMaj, Scr_ProjParam (écriture journalisée), Scr_ProjFile (Mes projets, impression), Scr_LocauxTB (A4 clair, export).
- Fusionné : Scr_FicheInfl devient la « Fiche A4 du local » (influences + risques).
- Nouveau : Scr_ProjA4 (file des projets imprimable).
- Supprimé : aucun.

### Flux principaux
1. Garde → Pôle → Site → Coupe → Étage → Local (H.2), Site gardé entre métiers.
2. « Aller à » (en-tête) → Local directement (un résultat) ou liste de résultats (plusieurs, tous sites possibles).
3. Local → Modifier (mode saisie verrouillé) → Relire → EcrireAvecJournal (journal « en cours » → HEL-ISE → confirmation) → Local ; échec → file SaveData → rappel à l'ouverture (Garde).
4. Local → Changer l'utilisation → écriture → demande Heloise créée après succès.
5. Local → Fiche A4 (influences + risques) → impression ; Incendie → Tournée A4 avec risques des locaux.
6. Projets → Mes projets (File) → Mise à jour (garde-fous) → journal des projets ; Paramètres (seuils, Anand seul, J.1).
7. Tableaux de bord (Locaux, Projets, Environnement) → Impression A4 / export CSV.

### Sources de données (sans nouvelle liste)
- SharePoint masterplan : HEL-ISE (locaux), journal des locaux, index de recherche, Heloise - Room Change Request (+ détails), Liste des sites, Liste des pôles, Liste des projets, journal des projets, paramètres projets, listes Melina-* (lecture), listes incendie (extincteurs, hydrants, centrales ; lecture).
- Local à l'appli : SaveData des écritures en attente (aucune licence premium).
- Flux de nuit (existant) : totaux par étage ; colonnes par service à venir (K.5).
