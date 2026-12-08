# Critique de B sur A, tour 1

## Ce que A fait mieux que moi (je le prendrais)
1. **Le classement « À traiter, étage par étage »** : « Bloc A · S-3, 15 en défaut sur 19 » se lit avant tout clic. Chez moi, il faut d'abord choisir le bloc.
2. **Le Repère fonctionne** : « 013 » propose CHJ/A/N00/013. Mon champ est inerte.
3. **La relecture avant écriture est jouée** (observation, relecture, écriture). Mon constat s'enregistre en un clic.
4. **Locaux et Extincteurs sont des calques d'un même écran** : l'étage ne peut pas se perdre.
5. **Le plan de repérage du site** est dans chaque cartouche.

## Les 5 défauts les plus graves
1. **L'élévation reste un graphique.** On voit des rectangles blancs au trait fin sur un axe gradué de N08 à S-3, et le bloc choisi (#E6F4F3 sur blanc) se distingue à peine.
   *Correction* : retirer l'axe ; donner une masse aux blocs, avec un sous-sol plus foncé ; remplir le bloc choisi en teal plein.
2. **Les liens « À traiter » trompent.** Les lignes 172, 121 et 295 ouvrent toutes Bloc A · S-3 (`versPire`, 19 extincteurs). La ligne « Locaux modifiés » a le même aspect mais n'est pas cliquable.
   *Correction* : des listes filtrées sur tout le site, ou pas de lien ; même comportement pour chaque ligne.
3. **Des lignes fantômes au S-3** : 15 lignes « ■ Nok · N° 1 sur 15 », sans code ni local, qui s'ajoutent aux 10 carrés rouges de la coupe. Le rouge envahit à nouveau l'écran, et la fiche affiche « Code — ».
   *Correction* : une ligne de synthèse (13 Nok, 2 disparus, 4 Ok) et une note.
4. **Texte de 11 px, densité de tableur.** Les étiquettes sont en majuscules espacées (À TRAITER, OBJET, RELEVÉ, CALQUE, REPÉRAGE, FICHE), et les plages et compteurs sous les blocs aussi en 11 px.
   *Correction* : 12 px au minimum, 14 px pour les compteurs, titres en casse normale.
5. **Modules cachés, bloc changeant.** Les modules sont dans « Modules ▾ », sur l'accueil seulement, alors qu'Anand veut les garder visibles. Le bloc prend trois formes : bulle, menu déroulant, barre de repérage. Il y a aussi deux coupes différentes du même bloc (panneau de l'accueil, écrans de travail).
   *Correction* : une navigation visible sur tous les écrans, un seul signe de bloc et un seul composant de coupe.

**Risque partagé** : à 25 blocs (32 px chacun), bulle, plage et compteur ne tiennent plus.

## « Slop » relevé
- **Majuscules espacées en 11 px** sur chaque section : un tic de gabarit.
- **Cases OBJET et RELEVÉ** : un pastiche de cartouche qui redit le dessin ; une ligne suffirait.
- **Lignes de remplissage au S-3.**
- Pas de dégradé, d'ombre, de coins ronds ni d'emoji : bon point.

## Note (grille `eval-rubric.md`)
| Critère | Poids | Note | Pourquoi |
|---|---|---|---|
| Tâches terrain | 30 % | 8 | Repère, T2 et T3 rapides ; liens « À traiter » trompeurs |
| Orientation | 15 % | 6,5 | Élévation lue comme un graphique, choix pâle |
| Lisibilité | 15 % | 6 | Texte en 11 px, rouge répété |
| Qualité visuelle | 15 % | 6,5 | Trait sobre, cartouche pastiche |
| Cohérence | 10 % | 7 | L'accueil parle un autre langage |
| Faisabilité | 15 % | 7,5 | Tout se construit ; densité à 25 blocs non résolue |

**Score : 7,1.** Aucun veto : contrastes ≥ 4,5:1, noms accessibles présents, aucun chiffre inventé.

**À garder absolument** : le classement des étages, le Repère, la relecture, les calques dans un même écran.
