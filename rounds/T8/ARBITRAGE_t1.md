# T8 — Bilan du tour 2 et consignes du tour 3

## Notes (grille `eval-rubric.md`)

| Critère (poids) | A « Planche » | B « Ascenseur » | Source |
|---|---|---|---|
| Tâches terrain (30 %) | 7 | 5 | terrain |
| Orientation (15 %) | 7 | 7 | terrain |
| Lisibilité et hiérarchie (15 %) | 5 | 6,5 | design |
| Qualité visuelle (15 %) | 6 | 5,5 | design |
| Cohérence (10 %) | 7 | 6,5 | design |
| Faisabilité Power Apps (15 %) | 6 | 7 | faisabilité |
| **Score pondéré** | **6,4** | **6,1** | |
| Veto accessibilité | passe | passe | accessibilité |
| Veto faisabilité | levable (3 motifs) | levable (2 motifs) | faisabilité |
| Note de l'adversaire | 7,1 (par B) | 6,6 (par A) | critiques croisées |

Personne n'atteint 7. Le critique design : « Sans fenêtres et avec le trait sobre de A, B serait le progrès le plus net. » Les deux adversaires se sont mutuellement emprunté leurs meilleures idées : on garde deux finalistes distincts, mais chacun intègre ce que l'autre fait mieux.

## Corrections de fait
- « 4 locaux modifiés depuis le 1er décembre » vaut **tous sites confondus** (DONNEES_REELLES.md corrigé). B avait raison ; A doit le corriger.
- **25 blocs, pas 7** : l'appli dessinera tous les blocs de Jolimont. Le tableau complet (23 blocs dessinables, défauts par bloc) est maintenant dans DONNEES_REELLES.md.
- **S-3 du bloc A** : le relevé n'a que les effectifs, pas les lignes. Aucune ligne de remplissage (« N° 1 sur 15 » est du slop). On affiche « 15 en défaut sur 19 » et une phrase discrète « codes non relevés pour la maquette ». La tâche 2 se termine en ouvrant le premier extincteur en défaut du N00, seul étage détaillé (grille mise à jour).

## Obligatoire pour les deux
1. **Accueil à 23 blocs dessinés** (25 nommés) sur 1366 px, beau et lisible, sans défilement qui cache des blocs. C'est le cœur du tour.
2. **Le dessin informe ou disparaît.** Interdits :
   - les fenêtres ;
   - un axe gradué ;
   - les chiffres sur les toits en étiquettes de barres ;
   - une cote qui ne mesure rien ;
   - les sur-titres en capitales décoratifs (deux au plus par écran).
3. **Rouge rare.** Seulement dans :
   - le titre ou le compteur ;
   - le statut d'une fiche ;
   - une colonne dédiée.

   Pas de carré rouge sur chaque rangée ni sur chaque ligne d'une liste déjà filtrée « En défaut ».
4. **Texte** : rien sous 12 px ; corps à 13-15 px.
5. **Rien d'inerte.** Chaque bouton visible a un effet dans la maquette, ou n'est pas affiché. La recherche réagit.
6. **Écrire, c'est relire** pour toute écriture (constat compris) : bouton grisé tant que rien n'a changé, étape Avant → Après.
7. **Accessibilité** :
   - focus visible à 3:1 sur l'en-tête teal ;
   - état « choisi » dans les noms accessibles ;
   - chemin clavier court vers le premier étage.
8. **Faisabilité** :
   - Buttons + Rectangle au lieu de marques dans une Tab list ;
   - galerie si une cellule doit être stylée ;
   - un seul SVG animé par écran ;
   - garder `gCtx` et `cmpCoupe` du socle T7 ;
   - la recherche accepte « 013 » seulement quand un étage est en contexte, sinon `A/N00/013` ou le code complet.

## Pour A (« Planche »)
Prendre à B :
- l'étage aligné à côté du dessin ;
- les noms humains (« rez-de-chaussée », « 3e sous-sol ») ;
- le N00 choisi d'office ;
- les modules visibles en mots ;
- le texte de 14-15 px ;
- les boutons qui nomment leur cible.

Retirer le jargon : « calque », « repère » en texte d'aide, « objet », « relevé ». Chaque ligne « À traiter » mène à sa vraie destination. Un seul bloc « À traiter ». Coupe des écrans de travail dessinée comme le bloc de l'accueil, sans cadre par rangée.

## Pour B (« Ascenseur »)
Prendre à A :
- le trait architectural sobre (sol de 2 px avec ▼, hachures de terre, contours nets) ;
- le classement « À traiter » qui répond sans clic, dans la colonne vide de l'accueil ;
- la recherche qui ouvre la fiche ;
- la mini-élévation du site sur les écrans de travail (on ne perd pas Jolimont).

Retirer les fenêtres et les tuiles « A » en double. Une seule navigation active (barre ou onglet). Pas de chevrons décoratifs. Les boutons de fiche juste sous les champs.
