# Accessibilité, tour 4 (arbitre)

## B « L'ascenseur » : PASSE (veto levé)

- Les trois planches n'ont plus aucun `tabindex` ni gestion des flèches : chaque bloc et chaque étage est un bouton atteignable à la tabulation.
- Après un choix, le focus va sur « Locaux » ou « Extincteurs », hors galerie (et à garder hors conteneur).

## A « Planche » : PASSE (aucune régression bloquante)

- **Textes** : lettre du bloc choisi à 10,65:1 (blanc sur `#044550`, ou `#044550` sur le repère blanc).
- **Cibles et clavier** : colonnes de 42 × 478 px, étages de 38 px, tous atteignables à la tabulation.

## Nouveaux traits, communs à A et B

- **Repères rouges de 6 px** : `#B3261E` sur blanc 6,54:1. Sur le bloc choisi, le rouge seul ferait 1,63:1, mais le liseré blanc atteint 10,65:1.
  - Pas la couleur seule : légende écrite, liste « À traiter », nom accessible. Conseil : 8 px.
- **Joints `#B5C4C6`** : 1,80:1, c'est la seule frontière entre deux blocs mitoyens. Non bloquant, car chaque bloc porte sa lettre et son nom. Conseil : `#6F878A` (3,81:1).
- **Décors** : dalles `#E6EDEE` (1,19:1) et hachure ; étages écrits ailleurs.

## Reste chez A, non bloquant

- **Repérage d'A_Etage** : les autres blocs passent en `#C9D6D7` sans contour (1,49:1, contre 6,58:1 au tour 3). Le lieu reste écrit dans le titre et dans le nom du lien.
- **Focus dans Power Apps** : `SetFocus` vers l'étage est impossible, car il est dans une galerie. Viser le bouton « Ouvrir les locaux ».
