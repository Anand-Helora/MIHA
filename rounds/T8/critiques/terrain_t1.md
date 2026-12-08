# Évaluation terrain, tour 1 (T8)

Mode : code et captures, chaque clic suivi dans `renderVals()`. Aucune explication aux personas.

## Notes

| | A « Planche » | B « Ascenseur » |
|---|---|---|
| T1 Technicien | 7 | 6 |
| T2 SIPP | 8 | 4 |
| T3 Anand | 8 | 7 |
| **Tâches terrain (30 %)** | **7** | **5** |
| **Orientation (15 %)** | **7** | **7** |
| Part du score (sur 4,5) | 3,15 | 2,55 |

## En 5 secondes

- **A** : « Jolimont, des blocs et leurs étages ; à droite, les étages à traiter, bloc A · S-3 en tête. »
  - Le SIPP a sa réponse sans cliquer.
  - Le technicien ne voit que des extincteurs, et la consigne « Choisissez un bloc » (13 px) est loin du dessin.
  - L'élévation (boîtes blanches, axe en 11 px) ressemble à un graphique.
- **B** : « Jolimont, des immeubles A à H ; je choisis un bloc puis un étage. »
  - Fenêtres au-dessus du sol, aucune dessous : les sous-sols se comprennent.
  - Le « ■ 35 » au-dessus des tours n'a pas d'unité.

## Tâche 1 : technicien, local 013, constat

- **A** : bloc A → « Locaux » (ligne N00) → 013 → « Noter un constat » = **4 clics**, puis « Relire » et « Écrire » (6 clics).
  - Par la recherche : « 013 » → suggestion → « Noter un constat » = **2 clics**.
  - Hésitations : jargon (« Repère », « CALQUE », « REPÉRAGE ») ; douze liens « Locaux » identiques ; N00 jamais dit « rez-de-chaussée ».
- **B** : tour A (N00 choisi d'office) → « Locaux 201 » → 013 → « Noter un constat dans ce local » = **4 clics**, puis « Enregistrer » (5 clics).
  - Hésitation : « puis un étage » envoie l'œil vers l'ascenseur à droite ; l'action est à gauche.
  - Impasse : la recherche et le filtre des locaux sont inertes sur les trois planches (aucun `onChange`).
  - Risque : « Enregistrer » accepte un constat vide, sans relecture.

## Tâche 2 : SIPP, S-3 du bloc A, ouvrir le premier

- **A** : « 15 en défaut sur 19 » se lit **sans clic** (1re ligne du classement).
  - Clic sur la ligne, puis sur « N° 1 sur 15 » = **2 clics**.
  - Fiche, « Contrôler » et « Suivant » marchent ; l'absence de code est signalée.
- **B** : tour A → S-3 → la réponse « 15 sur 19 » arrive en **2 clics** (la ligne de l'ascenseur ne dit pas « sur 19 »).
  - « Extincteurs » (3e clic) mène à un cadre pointillé « non relevé », **sans ligne à ouvrir** : la tâche est impossible.
  - Piège : « 172 extincteurs en défaut » ouvre le N00 du bloc A, « 4 sur 4 ».

## Tâche 3 : Anand, N00, de l'inventaire aux extincteurs

- **A** : bloc A → Locaux N00 → onglet « Extincteurs » = **3 clics**, étage gardé. Ses outils (Import, Heloise, Prisme) sont nommés dans « Modules ».
- **B** : tour A → Locaux → onglet Extincteurs = **3 clics**, étage gardé.
  - Même écran, deux noms : « Sécurité incendie » (en-tête) et « Extincteurs » (onglet).
  - Import, Heloise et Prisme sont introuvables ; « Référentiels » et « Pilotage » sont inertes.

## Autres impasses

- **A**
  - Toutes les lignes « À traiter » du bas mènent au S-3 du bloc A (`versPire`), même « Sans date de péremption ».
  - Le bloc reste en `localStorage` : la personne suivante ne voit plus le classement.
- **B** : « Contrôler », « Demander un changement », « Joindre une photo », le thème et le site n'ont pas d'`onClick`.

## Orientation

- **A, 7** : fil d'Ariane, titre, coupe avec triangle et mini-élévation du site disent toujours où est le bloc dans Jolimont. En moins : étages en codes seuls, texte de 11 px.
- **B, 7** : tours lisibles comme des bâtiments, « Rez-de-chaussée » et « 3e sous-sol » en clair, même ascenseur sur les trois écrans. En moins : le site disparaît des écrans de travail ; un carré rouge à chaque étage, même dans Locaux.

## Corrections urgentes

**A**
1. Retirer le jargon :
   - supprimer le libellé « CALQUE » ;
   - remplacer le texte d'aide de la recherche par « Aller à un local, un étage, un extincteur » ;
   - écrire « rez-de-chaussée » et « 3e sous-sol » sous le titre et dans la coupe.
2. Donner sa destination à chaque ligne « À traiter » :
   - 172 → le classement ;
   - 121 → l'onglet Expirés ;
   - 295 → texte non cliquable ;
   - 4 → les locaux modifiés.
3. Pour le technicien :
   - consigne en 15 px au-dessus du dessin ;
   - textes sous les blocs à 13 px ;
   - contexte en `sessionStorage`.

**B**
1. Rendre la tâche du SIPP faisable :
   - écrire « 35 en défaut » sur les tours ;
   - écrire « 15 en défaut sur 19 » dans l'ascenseur ;
   - afficher au S-3 15 lignes provisoires qu'on peut ouvrir.
2. Brancher la recherche (des suggestions qui mènent à la fiche) et le filtre des locaux.
3. Écrire, c'est relire :
   - griser « Enregistrer » tant que le constat est vide ;
   - ajouter une étape de relecture ;
   - brancher « Contrôler » ;
   - faire porter le lieu aux liens « À traiter ».

## À garder

- **A** : le classement qui répond sans clic, la recherche qui ouvre la fiche, la relecture en trois temps, la mini-élévation du site, les onglets qui gardent l'étage.
- **B** : les tours à fenêtres, les étages en clair, le N00 choisi d'office, les modules visibles, le texte de 14 à 15 px, les boutons qui nomment leur cible (« Enregistrer le constat du local 013 »).
