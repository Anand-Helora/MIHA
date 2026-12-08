# Critique design — tour 1 (T8)

Sur les 6 captures, plus 4 états cliqués rendus dans le même visualiseur. Seuil : 7.

## Notes

| Critère (poids) | A « Planche » | B « Ascenseur » |
|---|---|---|
| Lisibilité et hiérarchie (15 %) | **5** : 11 px omniprésent, deux « À traiter », 15 lignes rouges identiques, fiche vide | **6,5** : 14-15 px, navigation en mots, fiche finie par une action ; rouge sur 11 étages sur 12 |
| Qualité visuelle (15 %) | **6** : trait net et architectural, mais élévation = histogramme au trait (largeurs égales, axe Y) | **5,5** : écrans de travail propres, mais ville à fausses fenêtres en aplats pâles (#DCE5E6 sur #F3F6F6) |
| Cohérence (10 %) | **7** : sol, hachures, ▼ et repérage partout ; « Modules » disparaît hors accueil | **6,5** : même ascenseur sur Étage et Local ; barre et onglets s'allument ensemble |
| Sous-total (40 %) | 5,9 | 6,1 |

## Slop relevé

Aucun dégradé, ombre, verre, violet, emoji ni tuile KPI ; rayons de 2 à 4 px.

**A**
1. *A_Etage* : 15 lignes de remplissage « ■ Nok · N° x sur 15 », chacune avec son badge rouge ; la fiche affiche « Code — ».
2. *A_Accueil*, bloc choisi : une cote orange sans dimension, qui ne mesure rien.
3. *Les trois planches* : 8 sur-titres en capitales espacées (OBJET, RELEVÉ, CALQUE, FICHE…), décoratifs.
4. *A_Local* : « à compléter » en pointillé sur 9 lignes sur 10, le « — » répété que A dit avoir retiré.
5. *A_Accueil*, panneau du bloc : le lien « Locaux » répété 12 fois.

**B**
1. *B_Accueil* : **les fenêtres**. Quatre par étage, calculées d'après la largeur (`n = floor((w-16)/18)`), identiques partout, même sur le bloc sélectionné : illustration vide.
2. *B_Accueil* : « ■ 35 », « ■ 21 »… sur les toits, comme des étiquettes de barres : le dessin redevient un graphique.
3. *B_Accueil* : quatre textes d'instruction ; l'interface se décrit elle-même.
4. *B_Etage / B_Local* : la tuile « A » façon icône d'application, en double (titre, combobox).
5. *B_Etage* : rouge sur 11 étages sur 12 et sur chaque ligne d'une liste déjà filtrée « En défaut » : le « rouge partout » de P2.
6. *B_Accueil* : chevrons en fin de ligne (« Locaux 201 › »).

## Les 5 corrections de A

1. **Élévation.** Supprimer l'axe N08…S-3 (56 px, 12 libellés à 11 px) et la ligne « S-3 à N08 » ; garder seulement ▼ N00. Murs à 2 px #0F2A2F. Dalles à 1 px #D6E0E1 au lieu de #9DB0B2, qui fait grille de graphique. Pour la cote : y écrire « 12 niveaux », ou la retirer.
2. **Texte.** Rien sous 12 px ; « 35 en défaut » en 13 px semi-gras ; deux sur-titres au plus. OBJET et RELEVÉ deviennent une ligne de 12 px sous le dessin, qui gagne 100 px.
3. **Un seul « À traiter ».** Les 4 totaux en tête de la colonne de droite, dans son vide de 190 px. Supprimer « du plus touché au moins touché ».
4. **S-3.** Sous le filtre « En défaut », pas de carré ni de « Nok » par ligne : lignes en gris, 13 px. Dans la fiche, aucun champ « — ».
5. **Coupe des écrans de travail.** La dessiner comme le bloc de l'accueil, sans cadre par rangée. Chiffres en encre grasse, sans carré ; le rouge seulement dans le titre et l'onglet. Pas de 11 cases vides en calque Locaux. « Modules » sur les trois en-têtes.

## Les 5 corrections de B

1. **Retirer toutes les fenêtres.** Blocs blancs, contour 1,5 px #0F2A2F, dalles 1 px #D6E0E1, terre #E6EDEE.
2. **Descendre les chiffres des toits** : « ■ 35 en défaut » en 13 px, sous la lettre du bloc.
3. **Accueil.** Supprimer le paragraphe d'instruction et le texte de remplacement « Étages ». Sans bloc choisi, la colonne de 240 px montre le classement (« Bloc A · S-3 — 15 en défaut sur 19 »).
4. **Rouge.** Pas de carré sur les rangées de l'ascenseur (« 2 en défaut » en encre, 13 px) ni sur les lignes filtrées ; seulement dans l'en-tête, le statut de la fiche et la colonne Extincteurs.
5. **Une seule navigation active** : la barre ne s'allume pas quand l'onglet dit la même chose. Tuile « A » dans le titre seulement. Boutons de la fiche à 24 px sous les champs, pas 300 px plus bas.

## À garder absolument

- **A.** Le trait qui informe (sol de 2 px avec ▼, hachures sans sous-sol, bulles de repère). Le plan « Repérage · Jolimont ». Le classement en toutes lettres. Les deux portes par étage. La discipline monochrome.
- **B.** Les étages alignés sur le dessin, la meilleure idée du tour. Le texte de 14-15 px. La navigation en mots. La fiche qui finit sur « Noter un constat ». La colonne Extincteurs des locaux, rouge seulement où il informe.

## Anand y verrait-il un progrès ?

- **A : l'accueil oui, le reste non.** L'accueil montre un ensemble bâti, sans rouge dans le dessin. Les écrans de travail gardent le squelette de `P2_inventaire` : coupe en liste encadrée, texte de 11 à 13 px, rouge presque partout. Verdict probable : « plus propre, toujours un relevé ».
- **B : « orienté utilisateur », oui ; « design », pas encore.** Lisible, le parcours finit sur une action, les étages se touchent à côté du bâtiment. Mais la ville à fenêtres fait illustration de jeu, pas Jolimont. Sans fenêtres et avec le trait sobre de A, B serait le progrès le plus net.
