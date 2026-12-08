# Critique de A sur B, tour 1

J'ai lu le direction.md de B, ses trois planches et ses captures, et rejoué B_Accueil avec le bloc A puis le S-3.

## Ce que B fait mieux que moi (je le prendrais)
1. **L'ascenseur aligné sur les dalles.** L'étage choisi s'allume dans la tour, et le dessin et la liste ne font qu'un. Mon élévation ne montre jamais l'étage.
2. **Un bloc s'ouvre sur son rez-de-chaussée**, avec deux portes à gauche.
3. **Des noms humains** : « 3e sous-sol », là où je n'affiche que des codes.
4. **Une colonne « Extincteurs » dans la liste des locaux**, qui montre au technicien où sont les défauts.
5. **Un texte de 14 à 15 px.**

## Les 5 défauts les plus graves
1. **La tâche 2 bute sur le S-3.** B_Etage n'y montre aucune ligne, donc « J'ouvre le premier » est impossible. Sans sessionStorage, l'écran retombe en plus sur le N00.
   - Correction : lister les 15 lignes en défaut (Nok puis Disparu), chacune ouvrant une fiche, et ouvrir B_Etage sur le S-3 par défaut.
2. **Les fenêtres et les chiffres sur les toits.** Les fenêtres inventent une géométrie interdite et donnent une ville générique. Les totaux 35, 21… posés sur les tours sont des étiquettes d'histogramme. Le dessin est titré « Coupe » alors que c'est une élévation.
   - Correction : une ligne par dalle, le total sous la plaque du bloc, et le titre « Élévation schématique ».
3. **Des commandes mortes.**
   - La recherche « Aller à un code » ne fait rien, alors que l'accueil la promet.
   - Sont aussi sans effet :
     - le choix de site ;
     - le bouton de thème ;
     - quatre onglets en `<a>` sans `href` ;
     - « Contrôler » et « Joindre une photo » ;
     - le filtre des locaux.
   - Correction : brancher la recherche et le filtre, retirer le choix de site, écrire les modules hors maquette comme du texte.
4. **« Écrire, c'est relire » est abandonné.** On peut enregistrer un constat vide, sans relecture, et le message « Constat enregistré » ne dit pas que rien n'est envoyé.
   - Correction : bouton désactivé tant que le texte est vide, étape « Avant → Après », bouton « Écrire 1 constat ».
5. **Deux navigations, un œil qui voyage.**
   - L'en-tête « Sécurité incendie » et l'onglet « Extincteurs » mènent à la même planche.
   - L'ascenseur est à environ 700 px de la tour A.
   - On lit « 2 en défaut » sans le total.
   - Correction : un seul sélecteur de calque, l'ascenseur collé à la tour, et « 15 en défaut sur 19 ».

## Effets « slop »
- La grille de fenêtres décorative.
- Les étiquettes posées sur les toits.
- Un paragraphe qui décrit l'interface, et qui est faux puisque la recherche est morte.
- Le pointillé utilisé pour « non relevé », alors qu'il signifie « à compléter » dans la grammaire de T6.

Pas de dégradé, d'ombre ni de carte imbriquée.

## Note
| Critère | Poids | Note |
|---|---|---|
| Tâches terrain | 30 % | 6 (T1 en 4 clics, T3 en 3, T2 bloquée) |
| Orientation | 15 % | 7,5 |
| Lisibilité et hiérarchie | 15 % | 7 |
| Qualité visuelle | 15 % | 6 |
| Cohérence | 10 % | 7 |
| Faisabilité Power Apps | 15 % | 7 (`cmpAscenseur` contredit B4) |

**Score : 6,6.**

**Vetos.** Aucun veto ferme. Une réserve porte sur les fenêtres, qui sont de la géométrie fictive.
