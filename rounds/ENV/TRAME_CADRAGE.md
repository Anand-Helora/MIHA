# TRAME — Maquette Environnement MIHA (mission ENV-M1, 11/12/2026)

Méthode : TRAME (Knowledge Center d'Anand, mandat du 11/12/2026). Orchestrateur : Claude (session principale).

## T · Décision à éclairer
Quel contenu et quelle mise en page pour trois écrans de maquette de la partie Environnement de MIHA — tableau de bord
groupe, coupe du site (vue environnement), fiche BU et fiche flux — en lecture seule sur les listes Melina, dans le style
MIHA, utiles au conseiller en environnement et à la direction, sans rien inventer ?
- Livrable : maquette (artefact Design) avec les données réelles du 11/12 (rounds/ENV/DONNEES.md) + règles de calcul.
- Référence : l'avis du premier agent « conseiller en environnement » (rounds/ENV/AVIS_CONSEILLER.md), pris tel quel.
- Contraintes : règles d'Anand (français, sans emoji, rien d'inventé, gris = pas de donnée, jamais 0 pour un vide) ;
  aucune écriture SharePoint pour la maquette ; Power Apps canevas (délégation, HEL-ISE 57 626 lignes, seuil 300 du
  vérificateur par écran) ; navigation MIHA pôle → site → coupe → étage ; thème vert sombre.
- Erreurs les plus coûteuses : chiffre inventé ou trompeur ; couverture « attendue » fondée sur une donnée absente ;
  seuil interne présenté comme réglementaire ; écran infaisable dans Power Apps ; incohérences de Melina affichées comme
  vérité ; doublon fonctionnel avec Melina.
- Critères de choix (fixés avant les essais) : 1 zéro chiffre inventé ; 2 répond aux questions du conseiller (où en est le
  déploiement, où sont les risques, quoi faire) ; 3 faisable sous les seuils du vérificateur ; 4 cohérent avec MIHA ;
  5 lisible par la direction.
- Arrêt : une décision par écran, objections critiques traitées ou marquées en réserve.

## R · Composition et audit
- Composition préparée par l'orchestrateur avant l'audit : A métier environnement (avec lecture direction) ; B données et
  Power Apps ; contrôle distinct des chiffres.
- Audit indépendant (agent séparé, sans voir la composition) : 11 modes d'échec (C1 à C11). Ajouts retenus par rapport à
  la composition préparée : séparer le développement Power Apps (délégation, complexité, lecture seule garantie) et l'UX
  (lisibilité direction, contraste, tâche du conseiller) de l'équipe données ; RGPD (pas de nom de demandeur) ; vocabulaire
  wallon (classes A/B1/B2, « DASRI » n'est que le libellé de Melina) ; date de fraîcheur sur chaque écran ; « 1 site
  renseigné sur 24 ».
- Vérifications de données déjà faites (DONNEES.md) : une BU = un étage, pas de type de BU ; pas de classe dans
  Melina-Type ; clés Flow = recherches (BU → Title, point → HEL-ISE) ; circuit avec révision, validité et date de contrôle ;
  les 16 affectations pointent toutes vers le circuit PMC.

| Risque (gravité) | Compétence | Responsable | Contrôle distinct | Preuve attendue | Couverture |
|---|---|---|---|---|---|
| C1 règle inventée (critique) | Réglementation déchets wallonne | Équipe A | Contrôleur de traçabilité | Chaque alerte → colonne + texte cité ou « à définir » | couvert |
| C2 groupe vide / faux zéros (critique) | Analyse de données | Équipe B | Contrôleur | « 1 site renseigné sur 24 », gris ≠ 0 | couvert |
| C3 jointures (critique) | Données | Équipe B | Contrôleur | Taux d'appariement des clés | couvert |
| C4 délégation (critique) | Power Apps | Équipe C | Équipe B (passe 2) + vérificateur Studio au codage | Formules déléguées | partiel (preuve au codage) |
| C5 complexité > 300 (majeure) | Power Apps | Équipe C | Agents de surveillance du vérificateur | Compte par écran | partiel (preuve au codage) |
| C6 lecture seule (majeure) | Power Apps | Équipe C | Contrôleur | Aucune écriture dans les formules | couvert |
| C7 vide = 0 (majeure) | Données | Équipe B | Contrôleur | Jeu de cas vides | couvert |
| C8 fraîcheur (majeure) | Données | Équipe B | Contrôleur | Date de dernière modification affichée | couvert |
| C9 vue ≠ tâche (majeure) | UX / métier | Équipes C et A | Équipe B (passe 2) | Parcours « trouver les étages sans flux B2 » | couvert |
| C10 contraste (mineure) | UX | Équipe C | Contrôleur | Contrastes ≥ 4,5:1 | couvert |
| C11 RGPD (mineure) | Métier | Équipe A | Contrôleur | Aucun nom affiché | couvert |
Risques critiques avec responsable et contrôle distinct : 4/4 (C4 prouvé seulement au codage).
