# Évaluation terrain, tour 3 (T8)

Mode : code et captures `tour3_*`, clics suivis dans `renderVals()`. Tâche 2 : grille corrigée.

## Notes

| | A t1 | **A t3** | B t1 | **B t3** |
|---|---|---|---|---|
| T1 Technicien | 7 | **8** | 6 | **7** |
| T2 SIPP (modifiée) | 8 | **8** | 4 | **8** |
| T3 Anand | 8 | **8** | 7 | **8** |
| **Tâches terrain** | 7 | **8** | 5 | **7,5** |
| **Orientation** | 7 | **8** | 7 | **7** |
| Part du score (sur 4,5) | 3,15 | **3,6** | 2,55 | **3,3** |

## Chemins rejoués

- **T1** : 4 clics jusqu'au constat et 6 jusqu'à l'écriture, chez A comme chez B.
  - A passe par « Ouvrir les 201 locaux du rez-de-chaussée » puis « Noter un constat sur 013 ».
  - B passe par « Locaux 201 ».
  - Recherche : « 013 » ouvre la fiche si un étage est choisi ; sinon, un message demande « A/N00/013 ».
- **T2** : « Bloc A · S-3, 15 en défaut sur 19 » se lit sans clic, puis 3 clics jusqu'à EXTIN01, chez A comme chez B. Le S-3 n'invente plus de ligne et renvoie au N00.
- **T3** : 3 clics, l'étage est gardé.
  - B est plus clair : ses onglets d'étage sont collés au titre.
  - A bascule par la barre d'en-tête, qui ressemble à une navigation entre modules.

## Réellement corrigé

- **Les deux**
  - La recherche réagit.
  - Écrire, c'est relire : bouton grisé, puis Avant → Après.
  - Le rouge est réservé au compteur, au statut et à la colonne dédiée.
  - Les 23 blocs tiennent sans défilement.
  - Le S-3 est présenté honnêtement.
- **A**
  - Le jargon a disparu.
  - Les étages sont écrits en clair partout, coupe comprise.
  - Les boutons nomment leur cible.
  - Chaque ligne « À traiter » ouvre sa propre vue.
  - Un trait de niveau relie le bloc à ses étages.
- **B**
  - Plus de fenêtres.
  - Le classement occupe la colonne vide.
  - La mini-élévation est sur les écrans de travail.
  - « Contrôler » et « Demander un changement » agissent.

## Pas corrigé ou nouveau

- **Les deux**
  - Les 23 boîtes blanches, lettres dessous, se lisent encore comme un graphique en barres. Chez B, la rangée « En défaut » sous les lettres accentue l'effet.
  - « Marqués expirés » reste opaque.
  - Les menus de modules affichent des noms non cliquables, comme « Constat ».
- **A**
  - Trois zones à suivre : le bloc, les étages à droite, puis le bouton en bas à gauche.
  - Depuis l'accueil sans bloc choisi, « Extincteurs » ouvre le S-3 du bloc A.
- **B**
  - Les boutons « Locaux » et « Extincteurs », en contour, sont à environ 900 px du bloc A, sans trait qui les relie.
  - Les titres et l'ascenseur de travail n'affichent que des codes (« Bloc A · N00 »).
  - Un clic dans le classement choisit l'étage sans ouvrir sa liste.
  - Ouvert par Modules, l'écran Locaux arrive avec 013 déjà ouvert.

## Impasses restantes

Aucune impasse bloquante dans les trois tâches. Seuls les modules hors maquette mènent nulle part, et c'est signalé.

## Verdict

Je donne **A** à un technicien demain matin.
- Il lit son étage en mots : « Bloc A · rez-de-chaussée ».
- Un seul bouton plein lui dit ce qu'il va faire.
- Le trait de niveau relie le bloc à ses étages.

B est devenu solide, mais le technicien y lit des codes et cherche un bouton discret à l'autre bout de l'écran.

À reprendre de B dans A : les onglets « Locaux / Extincteurs » sous le titre de l'étage.
