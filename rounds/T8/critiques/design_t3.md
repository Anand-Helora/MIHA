# Critique design — tour 3 (T8)

Les cadres bleus des captures `tour3_*` sont des sélections de l'éditeur, absentes des fichiers.

## Notes

| Critère (poids) | A t1 | A t3 | B t1 | B t3 |
|---|---|---|---|---|
| Lisibilité et hiérarchie (15 %) | 5 | **7** | 6,5 | **7** |
| Qualité visuelle (15 %) | 6 | **6,5** | 5,5 | **6** |
| Cohérence (10 %) | 7 | **8** | 6,5 | **7,5** |
| Sous-total (40 %) | 5,9 | **7,1** | 6,1 | **6,8** |

Progrès réels : 13-15 px, rouge rare, noms en clair, ni fenêtres ni lignes inventées.

## L'élévation est-elle encore un histogramme ?

**Oui, chez les deux** : 23 colonnes de même largeur, ordre alphabétique, hauteur égale à un effectif, étiquette sous chaque colonne, base commune. Les sous-sols en font un graphique divergent. B l'accentue : un étage par case, et la rangée « En défaut 35 · 9 · 21… » sert de table de données.

Pour lire Jolimont sans inventer de géométrie :
1. **Une silhouette, pas des barres.** Un seul contour de 2 px #0F2A2F pour l'ensemble. Joints entre blocs à 1 px #B5C4C6. Dalles à 0,75 px #E6EDEE, ou sur le bloc choisi seulement. Pas d'acrotère.
2. **Les lettres dans les bâtiments**, juste au-dessus du sol, en 13 px semi-gras, comme une signalétique. Supprimer la rangée de lettres sous la base : c'est elle qui fait l'axe.
3. **Le dessin dit où.** Six repères rouges de 6 px aux étages du classement (A S-3, C S-1, EC N00, B S-1, CU S-1, CU S-2). Le classement dit combien. Aucun autre chiffre dans le dessin.

À garder : les demi-traits N01b et N02b du bloc N, et les blocs M, P et ZL qui flottent dans la terre (A).

## Les deux accueils

**A est le plus abouti** :
- fond blanc, trait fin, hachures seulement dans la terre ;
- détails réels (N01b, N02b, blocs enterrés) ;
- au choix d'un bloc, deux boutons qui nomment leur cible.

**B garde un avantage** : sa colonne de droite n'est jamais vide. « À traiter » répond sans clic, puis cède la place aux étages alignés. Chez A, avant tout choix, elle n'est qu'une consigne sur 270 px.

Ce qui les distingue encore : chez A, les défauts sont hors du dessin, sur une planche blanche ; chez B, ils sont en chiffres sous les lettres, sur fond teinté.

## Slop restant

**A**
- *Accueil* :
  - deux consignes et une colonne vide ;
  - un double trait d'acrotère sur 23 toits ;
  - bloc choisi : le trait de niveau traverse les 22 autres blocs, 13 px au-dessus du sol, et forme une double ligne.
- *Local* : un sous-titre explicatif de deux lignes.
- *Étage S-3* : une fiche « Rien à ouvrir » ; 60 % de l'écran vide.

**B**
- *Accueil* :
  - la rangée de chiffres, qui reprend les chiffres des toits déplacés ;
  - la grille de cases ;
  - un surlignage de colonne sous la lettre choisie, comme dans un tableur.
- *Étage / Local* : une tour pleine #044550 de 32 px, la masse la plus lourde de l'écran.

## Les 3 dernières corrections

**A**
1. Élévation : appliquer les points 1 à 3.
2. Accueil :
   - classement des étages dans la colonne de droite tant qu'aucun bloc n'est choisi ;
   - une seule consigne ;
   - trait de niveau arrêté au bord du bloc.
3. S-3 sans fiche possible : masquer la colonne fiche. Local : un sous-titre d'une ligne au plus.

**B**
1. Élévation : appliquer les points 1 à 3, sur fond blanc.
2. Supprimer la rangée de chiffres et le surlignage de colonne.
3. Tour de travail : cases blanches, contour de 1,5 px #0F2A2F, étage choisi seul en #044550. Retirer « rez ».

## Verdict

**Écrans de travail : oui, Anand verra un vrai progrès « design »**, surtout chez A : coupe dessinée, noms en clair, rouge rare.

**Accueil : pas encore.** C'est l'écran qu'il a commenté. Il y reconnaîtra un graphique, plus propre que P2, mais un graphique. Les trois points sur l'élévation sont la dernière marche, et A la franchit plus vite.
