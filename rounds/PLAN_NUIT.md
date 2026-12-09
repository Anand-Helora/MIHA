# Plan de nuit du 9 au 10 décembre 2026 (instructions d'Anand, 22 h 28) — à relire après chaque reprise

Citation : « colle le direct. et sauvegarde. ne publie pas encore. ensuite, sans me redemander, tu passe à la suite du plan
d'action. je compte aller me coucher, mais pas toi. tu n'auras plus de réponses de ma part. applique tout ce qu'on a dit à
propos de la maquette. N'oublie pas les 3 tours de tables des 2 ECC (enrichie les par des agents experts en gestion
financière et top management). et leur confrontation. une fois tout les modules implémenter. tu effectue tout les tests
d'encodage et utilisation possible. pour ca tu prends des agents d'orientation différentes. l'expert, le manager, le top
manager, l'assistant manager, le bim manager ainsi que le chef de bureau d'études architecture (gestionnaire de projet) et
tu les fais utiliser l'application projet dans tout les sens. tu notes leurs remarques en leur demandant ce qui les
dérange et tu relance les 2 teams d'agent développement pour un round de 3 table ronde. tu applique directement les
recommendation et la tu sauvegarde puis publie. par securité, sauvegarde 1 x par heure. tu as tes instructions, Quand
tout est terminé, tu relance le travail sur la dash board locaux. meme combat, tu relance les tables rondes depuis le
dernier point. mais tu en fais 2 autres elles aussi enrichie par d'autres profils plus orienté métier. tu t'assure que le
flux a bien fonctionné et que les sommes soient disponible dans la table BU. une fois fait, prends 3 agents, un chef de
service hospitalier, un responsable de site et un BIM support, tu les fais utiliser dans tout les sens la dashboard tu
notes leurs remarques et tu relance 2 table ronde d'une seule equipe ECC. tu appliques les modifs. sauvegarde et publie. »

## Étapes (cocher en avançant ; noter l'heure)
- [ ] E1. T20 (lot 1 : garde 6 nœuds, menus, Scr_Projets, Scr_ProjParam) : fin du tour 2 A/B, arbitrage, fusion
      `tools/miha_t20.py` → `v9/`, essais. Studio : ajouter la source « MIHA - Paramètres », coller App.Formulas, écrans
      nouveaux et modifiés, **enregistrer**, ne pas publier. Relever l'adresse web de l'appli → `Projets.AdresseMIHA`
      (Modifiable = Non).
- [ ] E2. T21 (reste du module Projets, d'après les maquettes T17/T18 et toutes les décisions d'Anand) : 2 équipes ECC de
      développement, enrichies par un expert en gestion financière et un expert Top management ; **3 tours** + confrontation.
      Fusion, essais, collage dans Studio, enregistrement (pas de publication à ce stade).
- [ ] E3. Tests d'utilisation et d'encodage par 6 personas (expert, manager, top manager, assistant manager, BIM manager,
      chef du bureau d'études architecture / gestionnaire de projet) : « dans tous les sens », noter ce qui les dérange.
      Écritures d'essai : uniquement sur un projet de test créé pour l'occasion, puis remis à la corbeille, journalisé.
- [ ] E4. T22 : les 2 équipes de développement, 3 tables rondes sur les remarques ; appliquer ; **enregistrer puis publier**.
- [ ] E5. Tableau de bord Locaux : reprendre T19 au dernier point (tour 2 de A et B livré, C interrompu) ; 2 tables rondes de
      plus, enrichies de profils métier ; vérifier que le flux de nuit a tourné (`MIHA_CalculeLe` après minuit dans
      « Helora - Business Units ») et que les sommes sont là ; sinon construire le flux (`docs/FLUX_RECALCUL_BU.md`).
- [ ] E6. 3 personas (chef de service hospitalier, responsable de site, BIM support) utilisent le tableau de bord ;
      remarques ; 2 tables rondes d'une seule équipe ECC ; appliquer ; enregistrer et publier.

## Règles qui restent vraies
- Rien d'inventé en financier ; couverture n/N ; vide ≠ 0 €. Style MIHA ; pas de changement graphique non demandé.
- **Enregistrer dans Studio au moins une fois par heure** (Ctrl+S) ; noter chaque enregistrement ici.
- Aucune écriture d'essai dans TETRIS / HEL-ISE ; écritures d'essai Projets seulement sur le projet de test ; tout
  journaliser dans `docs/T12_journal_sharepoint.md` ; rien dans les fichiers Excel d'Anand.
- V2 intacte. Ne pas republier l'artefact de code. Publication : seulement aux étapes E4 et E6.
- Frame Studio : ne jamais cliquer près de « Publier » sans le vouloir (voir notes de session).

## Journal de la nuit
- 22 h 28 : instructions reçues ; T20 tour 2 en cours (A et B relancés après un redémarrage du serveur).
- 22 h 33 : Anand : « le flux a été créé et est fonctionnel » (recalcul nocturne des totaux BU). À l'étape E5 : seulement
  vérifier MIHA_CalculeLe et les sommes dans « Helora - Business Units », ne pas reconstruire le flux.
- 23 h 07 : E1 dans Studio : source « MIHA - Paramètres » ajoutée ; App.Formulas (v9) collé ; Scr_Garde remplacé ;
  Scr_Projets et Scr_ProjParam collés. Reste : rail des 10 écrans (recherche/remplacement), vérificateur, essai, Ctrl+S.
- 23 h 15 : E1 terminé. Rail des 10 écrans : Ordre 6 → 7 (20), OnSelect projets (20), hauteur 336 → 384 (20 ; les deux
  exceptions ele_lblVideTexte.Y et his_galSrc.Width laissées à 336). Vérificateur : 0 erreur, 50 avertissements
  (48 anciens + 2 délégation sur prm_btnEnregistrer, liste de 10 lignes). Essai en lecture : garde → Projets →
  Paramètres → rail Locaux → choix du pôle → rail Projets : OK. Clé lue comme Title : OK.
  **Enregistré 23 h 12** (Ctrl+S, pas de publication). AdresseMIHA renseignée (ligne 9, non modifiable).
