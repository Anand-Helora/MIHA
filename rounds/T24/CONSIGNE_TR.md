# T24 — Deux tables rondes d'une équipe ECC sur les remarques d'usage du tableau de bord des locaux

Appli MIHA, dossier `/home/claude/norah`. Français, sans emoji, rien d'inventé.

## Équipe ECC (une seule équipe, profils lus en tête : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`)
- `product-lens` (skill) : valeur pour l'utilisateur, ce qui compte vraiment.
- `healthcare-reviewer` (agent) : usage en milieu hospitalier, risques (amiante, RX), prudence des messages.
- `a11y-architect` (agent) : lisibilité, accessibilité, sombre/clair, libellés.
- `dashboard-builder` et `click-path-audit` (skills) : parcours, clics, états vides.
- `code-reviewer` (agent) : faisabilité Power Apps, risque de régression, leçons de Studio (`rounds/T23/CONSIGNE.md`).

## Entrées
- Remarques des trois profils : `rounds/T24/chef_service.md`, `rounds/T24/responsable_site.md`, `rounds/T24/bim_support.md`.
- Consigne des essais : `rounds/T24/CONSIGNE.md` ; captures `rounds/T24/captures/`.
- Code en place (collé dans Studio, non publié) : `rounds/T23/F1/screens/Scr_LocauxTB.yaml`, `Scr_Pole.yaml`, `Scr_Coupe.yaml`,
  `rounds/T23/F1/App.Formulas.fr.pfx` (section T23). Générateurs : `rounds/T23/A/t23_a.py` (fonctions Loc*),
  `rounds/T23/B/t23_b.py` (écran), `rounds/T23/C/t23_c.py` (assemblage), `tools/t23_phase1.py` (phase 1 + correctifs Studio).
- Contraintes d'Anand : rien d'inventé ; jamais « 0 » pour un vide ; couverture n/N ; on ne change pas le graphisme ni le
  rendu sauf demande ; aucune écriture dans HEL-ISE ; rien dans les fichiers Excel ; la V2 reste intacte ; « Lot » jamais
  affiché. Les décisions qui reviennent à Anand (droits, origine des valeurs de Constantinople, règle du flux) restent des
  questions, pas des choix.

## Table ronde 1 (`rounds/T24/TR1.md`)
Trier toutes les remarques (dédoublonner entre profils) : pour chacune, gravité (bloquant / gênant / confort), vrai ou
faux (vérifier dans le code et les captures), faisable maintenant dans Power Apps sans toucher au rendu (oui / non /
partiel), coût (S, M, L), et décision proposée (faire maintenant / plus tard / question à Anand / refuser, avec raison).
Chaque membre de l'équipe donne son avis sur les points qui le concernent ; noter les désaccords.

## Table ronde 2 (`rounds/T24/TR2.md`)
Relire TR1 avec un œil neuf ; trancher les désaccords ; produire la **liste finale des changements à faire maintenant**
(au plus 12, du plus utile au moins utile), chacun avec : contrôle ou fonction concernés, texte exact avant / après ou
formule avant / après (syntaxe invariante en-US, virgules, comme dans les générateurs), essai qui prouve le changement, risque.
Les changements doivent tenir dans les générateurs existants (`t23_a.py`, `t23_b.py`, ou un correctif localisé dans
`tools/t23_phase1.py`) et respecter les leçons de Studio. Lister à part : plus tard, et questions à Anand.

## Faits nouveaux depuis les essais (10/12, 08 h)
- Division par zéro trouvée (collection `colErreurs` de App.OnError) : `ltb_rectServCote.Width` et `ltb_rectServA2.X`
  (onglet Services) quand la liste des services du site est vide (Studio évalue le modèle de galerie avec un ThisItem vide) ;
  corrigé par `Max(ThisItem.Mx, 1)`, aussi sur `ltb_rectCorB` (dans `t23_b.py`, à recoller). Ne plus en débattre.
- `Scr_Etage` (écran existant de la V10, hors T23) compte toutes les fiches de l'étage, « Existe = Non » comprises (201 pour
  CHJ/A/N00 contre 67 locaux existants au tableau). Toucher à Scr_Etage veut dire le recoller : possible, mais c'est un écran
  commun à tous les métiers ; préférer un libellé clair côté tableau, ou une phrase dans l'étage, au moindre coût.
- Les fiches « test » de CHJ/A/N00 : non vérifiées (la liste HEL-ISE dépasse le seuil de requête SharePoint) ; question à Anand.
- Tout ce qui demande une nouvelle liste SharePoint, un historique quotidien, un export Excel ou une modification du flux
  est « plus tard » ou « question à Anand » cette nuit ; une impression par `Print()` ou une copie de texte sont faisables.

## Décisions d'Anand (10/12, 08 h 18) — à appliquer dans les tables rondes
- Droits sur le journal et les seuils : Anand seul (plus une question).
- Origine des 382 réponses de Constantinople : à investiguer ; le « à confirmer » reste.
- Fiches « test » de CHJ/A/N00 : gardées pour l'instant, « Existe = Non » à la fin (plus une question ; ne rien écrire).
- « Projet Par » = gestionnaire (module Projets, hors de ces tables rondes).
- Origine des 382 réponses de Constantinople : trouvée (rounds/T24/ENQUETE_CON_382.md) : création en lot de 382 fiches le
  09/12/2026 entre 20 h 51 et 21 h 24 (ID 59007 à 59388), toutes Non / Non / 30, amiante vide. Une seule question reste
  pour Anand : ces valeurs viennent-elles du fichier source ou du modèle d'import ?
- Tuile alimentée par colBU (R42 de TR1) : impossible. Vérifié dans Studio ce matin : Power Apps ne demande à SharePoint que
  les colonnes qu'il voit utilisées ; colBU (Scr_Garde) n'a pas les colonnes des totaux (la tuile affichait « 01/01/1970 »).
  La tuile utilise la dernière lecture du tableau, sinon son texte de repli. Pour l'avoir sans ouvrir le tableau, il
  faudrait recoller Scr_Garde (ShowColumns avec les colonnes MIHA_*) : coût M, écran commun, plus tard.

## Décisions d'Anand (10/12, 08 h 30 - 08 h 33) — s'imposent à TR2
- Bouton de retour au tableau sur la **coupe** : oui (visible quand on vient du tableau ; l'étage plus tard).
- Bouton **Imprimer** (Print) sur le tableau : oui. « Copier le résumé » : non.
- Tailles de texte minimum 11 : plus tard (rendu inchangé cette fois).
- Constantinople : les 382 valeurs (Non / Non / 30) sont **vidées dans HEL-ISE** (fait à 08 h 40). Jusqu'au calcul de la nuit
  prochaine, la liste BU montre encore les anciens totaux (382 « à confirmer ») ; le constat daté du tableau doit le dire
  (« vidées le 10/12 à la demande du responsable ; les totaux en tiendront compte au prochain calcul ») ; après le calcul, le
  drapeau « motif uniforme » tombe de lui-même (aucune réponse sur ces fiches).
