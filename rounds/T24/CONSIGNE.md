# T24 — Essais d'usage du tableau de bord « Locaux » par trois profils métier — 10/12/2026 matin

Appli MIHA (Power Apps, Helora), dossier `/home/claude/norah`. Français, sans emoji, rien d'inventé.

## Ce qui est testé
Le tableau de bord des locaux (écran `Scr_LocauxTB`), collé dans Studio ce matin (phase 1, pas encore publié), avec :
- la tuile « Tableau de bord des locaux » sur l'écran du choix du pôle (`Scr_Pole`) ;
- le passage vers la coupe d'un site (`Scr_Coupe`) et l'écran d'un étage (`Scr_Etage`, existant).
Les chiffres viennent du flux de nuit d'Anand, qui écrit les sommes par étage dans la liste SharePoint
« Helora - Business Units » (402 étages). Calcul du 10/12/2026 à 00:00, vérifié par l'API SharePoint : 10 419 locaux
existants, 112 539 m² connus sur 7 248 locaux mesurés, remplissage 32 138 / 199 254 champs (16,1 %), Jolimont 4 426 locaux,
amiante 3 Oui sur 34 réponses, RF 67 ; Jolimont bloc A : 823 locaux, amiante 1 Oui sur 2, RF 36.

## Matériel
- Captures réelles de l'appli dans Studio (aperçu), `rounds/T24/captures/` :
  01 groupe, onglet Sites · 02 groupe, Risques · 03 groupe, À corriger · 04 site, Changements (journal vide) ·
  05 panneau « Données à vérifier » · 06 panneau « Méthode » · 07 Jolimont, Blocs · 08 Jolimont bloc A, Étages ·
  09 Jolimont, Services · 10 Jolimont, Risques · 11 Constantinople, Risques · 12 Warquignies, Blocs ·
  13 « 17 sites sans local » déplié · 14 thème sombre · 15 coupe de Jolimont, bloc A, N00 choisi ·
  16 écran de l'étage A N00 · 17 coupe de Warquignies (ouverte depuis le tableau) · 18 tuile sur l'écran des pôles.
  Ouvrir chaque image avec l'outil Read.
- Le code : `rounds/T23/F1/screens/Scr_LocauxTB.yaml` (écran), `rounds/T23/F1/App.Formulas.fr.pfx` (fonctions `Loc*`,
  section « T23 »), `rounds/T23/F1/screens/Scr_Pole.yaml` (tuile). Textes exacts : chercher dans ces fichiers.
- Contexte : `rounds/CONTEXTE.md`, `rounds/DECISIONS.md` (§H), `rounds/T23/CONSIGNE.md`, `docs/FLUX_RECALCUL_BU.md`.

## Ce qui est déjà su (ne pas le redécouvrir, le juger si besoin)
- Défauts relevés et corrigés ce matin : tuile « totaux du 01/01/1970 » (corrigée : chiffres de la dernière lecture, sinon
  texte de repli) ; lignes fantômes « vide → vide » dans Changements quand le journal est vide (corrigé) ; « 0 étages sans
  local sur 13 » sous la liste des étages (corrigé : « Tous les étages du bloc ont des locaux (12 étages). »).
- Encore ouvert : un message rouge « Erreur : Opération non valide : division par zéro » s'affiche dans Studio quand on choisit
  Constantinople (cause non trouvée) ; l'onglet Services met environ une minute à se remplir la première fois dans Studio.
- La coupe n'a pas de bouton de retour vers le tableau de bord (fil d'Ariane : Locaux > Pôle > Site).
- Phase 1 : pas d'entrée « Tableau de bord » dans le menu latéral (rail) ; on y arrive par la tuile de l'écran des pôles.

## Mission de chaque profil
Utiliser le tableau « dans tous les sens », pour son métier, en suivant les captures et le code (ce que fait chaque clic,
chaque texte, chaque état : groupe, site, bloc, étage ; onglets ; panneaux ; sombre ; coupe ; étage ; tuile).
Dérouler au moins 8 tâches réelles de son métier (exemples ci-dessous, à compléter), et pour chacune : ce qu'il fait,
ce qu'il trouve, ce qui le gêne, ce qui manque, ce qui est faux ou ambigu. Relever les textes qui ne parlent pas à un
non-informaticien. Dire ce qui est bien (à garder).

Sortie : `rounds/T24/<profil>.md`, structurée ainsi :
1. Tâches jouées (tableau : tâche · chemin suivi · réussie oui/non/partiel · temps estimé · gêne).
2. Ce qui me dérange (liste numérotée, du plus grave au moins grave ; pour chaque point : capture ou contrôle concerné,
   ce que je vois, pourquoi ça me gêne, ce que je voudrais à la place — concret, faisable dans Power Apps).
3. Ce qui manque pour mon métier (court).
4. À garder (court).
5. Mes trois demandes prioritaires.
Pas de code. Pas de chiffres inventés : citer ceux des captures ou dire « à vérifier ».

## Profils
- `chef_service` — Chef de service hospitalier (ex. chef d'un service de soins à Jolimont) : veut savoir où sont ses
  locaux, leur surface, ce qui manque dans les fiches, les risques (amiante, RX) dans son service ; peu de temps ; écran
  d'ordinateur de bureau ; ne connaît pas les codes de bloc par cœur. Tâches : trouver les m² de son service ; savoir si
  ses locaux ont de l'amiante ; savoir qui corrige une fiche fausse ; préparer une réunion avec la direction ; comparer
  avec un autre site ; imprimer ou exporter ; comprendre un « à confirmer » ; savoir si les chiffres sont à jour.
- `responsable_site` — Responsable de site (ex. Constantinople ou Warquignies) : répond de l'inventaire, du métré et des
  risques de son site devant la direction ; suit l'avancement. Tâches : avancement du remplissage de son site et de chaque
  bloc ; liste des locaux sans surface à faire mesurer ; risques à confirmer (motif uniforme) ; comparer ses blocs ;
  savoir ce qui a changé depuis hier ; trouver les sites sans local ; justifier un chiffre ; envoyer la liste à un
  prestataire ; vérifier la date du calcul ; repérer les incohérences.
- `bim_support` — BIM support (profil d'Anand) : entretient HEL-ISE, les Business Units, le flux de nuit et l'appli.
  Tâches : vérifier que le flux a tourné et que les sommes sont justes ; diagnostiquer un écart (index de recherche vs BU) ;
  trouver les locaux sans ligne BU ; pseudo-blocs NA / TOUS ; traiter « Données à vérifier » ; repérer une fiche à corriger
  et l'ouvrir ; vérifier la méthode de calcul ; voir le motif uniforme de Constantinople ; préparer une relance des
  gestionnaires de site ; thème sombre et lisibilité ; coupe et étage depuis le tableau.
