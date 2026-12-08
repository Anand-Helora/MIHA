# T6 — Siège faisabilité Power Apps et performance

## 1. L'ECC appliqué
`architect` : chaque choix porte son compromis et son alternative. `performance-optimizer` : par écran, on compte contrôles, SVG régénérés et requêtes, et on supprime le calcul répété.

## 2. Évaluation

**Constats Power Apps, déc. 2026**
- **Data Grid** : `Items` accepte Dataverse, une collection ou une table en ligne, pas SharePoint. Pas d'`OnSelect`, pas de couleur par colonne. En sombre, seuls `BasePaletteColor` et `Color` agissent. Donc : collection, et sélection par formules réactives.
- **Délégation** : `StartsWith` sur Titre et `>=` sur `Modifié` sont délégués. `StartsWith` sur Choix ne l'est pas : `Scr_SIPP_Extincteur.pa.yaml:374` ne tient que parce que 296 < limite. `CountRows` n'est pas garanti : on affiche « 2 000 et plus » au plafond.
- **UDF, UDT** : GA en mai 2026. UDT à activer dans la V3. UDF à effets non annoncées GA : essai d'abord.
- **Composants** : les propriétés Event et Action sont GA. Un composant ne va **ni dans une galerie, ni dans un formulaire**. Sa définition se crée dans Studio.
- **SVG** : toute nouvelle chaîne se ré-encode et rejoue son animation. Couche statique et couche de sélection séparées. `prefers-reduced-motion` est à vérifier dans le lecteur Windows ; `gAnim` reste le garde-fou.
- **Galeries imbriquées** : blocs × étages instances. On préfère une galerie plate en `WrapCount`.
- **Mouvement** : `Cover`, `UnCoverRight` et `Fade` sont natifs. Un conteneur ne s'anime pas sans Timer. `SetFocus` marche déjà (Scr_Recherche) ; aucun raccourci clavier global.

Notes sur 5 : gain·modernité·faisabilité·sûreté·accessibilité. PA : F faisable, R avec réserve.

Idée T5 | Notes | Coût | PA | Verdict et budget
---|---|---|---|---
Coupe (DA-I2, P-I3, C-I1) | 5·5·4·5·4 | M | R | **Retenir** : SVG statique, zones transparentes, Image de cote ; 0 requête.
Calques (DA-I3) | 4·5·4·5·4 | M | R | **Adapter**. Une marque par dalle, +2 requêtes.
Cartouche (DA-I1) | 3·5·4·5·4 | M | R | **Adapter**. 64 px, sans la coupe.
À traiter / Vigie (P-I1, E-I1) | 5·4·5·5·5 | M | F | **Retenir** : `colExt` en 1 requête, galerie (pas composant).
Règle du parc (DA-I4, C-I3) | 4·5·4·5·3 | S | R | **Retenir**, en regroupant par jour (4 ko au plus).
Code = adresse (P-I2, C-I4) | 5·4·4·5·4 | M | R | **Retenir**. UDF `Repere`, `StartsWith` délégué.
Fiche 360 (P-I4) | 5·4·3·4·4 | M | R | **Adapter** : conteneur, pas composant (formulaire).
Bandeau (E-I3) | 4·4·5·5·5 | S | F | **Retenir**. Un composant `TLoc`, 0 requête.
Contrôle d'étage (P-I5) | 4·3·5·5·4 | S | F | **Retenir**, en onglet.
Quatre niveaux (E-I2) | 4·4·5·5·5 | S | F | **Retenir**.
Écrire, c'est relire (E-I4) | 5·3·4·5·5 | M | R | **Retenir**. On relit `Modifié` avant d'écrire (+1 requête).
Import en piles (E-I5) | 4·3·4·5·4 | M | R | **Adapter**. Une requête par étage, pas par ligne.
Damier (C-I2) | 3·5·2·5·3 | L | R | **Reporter** : ~300 SVG, faux plan.
Suivant (C-I5) | 4·3·5·5·4 | S | F | **Retenir**.
Boutons tracés (DA-I5) | 3·5·4·5·4 | M | R | **Adapter** : navigation seulement ; Enregistrer immédiat.
Traceur (DA-I6) | 3·5·3·5·4 | S | R | **Adapter**. `Fade` sur les écrans lourds, pas de fiche qui glisse.

## 3. Synthèse : « Relevé coté »
Sur une base 1366 × 768 : en-tête de 56 px avec l'omnibox (UDF `Repere`), cartouche de 64 px (lieu, fil d'Ariane coté et cliquable). Par écran : 80 contrôles, 12 SVG animés, 1 Timer au plus ; sombre par `gPal`.

- **Accueil** : modules 264 | À traiter 686 (règle 686 × 96, quatre files, liste) | Reprendre 352. Environ 45 contrôles, 4 requêtes en `Concurrent`. Chargement : règle en pointillé. Vide : « {n} lus à {heure} ». Erreur : « Liste non lue », en Danger. Une file ouvre son écran filtré ; l'aiguille se trace une fois.
- **Recherche** : Tab list Locaux | Extincteurs | Documents, puis une Data Grid de 1334 sur collection. Seul l'onglet actif interroge (la V3 interroge deux listes à chaque saisie) ; Extincteurs lit `colExt`. Vide sous 3 caractères. Environ 30 contrôles.
- **Inventaire et fiche** : coupe 264 (repliable à 48) | Data Grid 638 | fiche 400 (bandeau, Tab list, lecture, puis Modifier et relecture). `colLocaux` se charge par `StartsWith(Titre)`, indexé, plutôt que par `BU`, qui ne l'est pas : 1 requête par étage. 1 requête par onglet au plus. 134 → 80 contrôles. Au-delà de 2 000 lignes, l'état est « partiel ». Sombre de la grille : essai T4-P1. À la sélection, seule la cote de la fiche se retrace.
- **Extincteurs** : coupe avec calque 264 | galerie 638 (Badge, marque) | fiche 400. 0 requête pour la liste, 1 pour la photo à la sélection. 105 → 60 contrôles.
- **Documents** : Combobox 56 | Data Grid 902 | versions 400. 1 requête par étage et 1 par sélection ; les écritures ne changent pas. 135 → 90 contrôles.
- **Aucun nouvel écran**, sauf `Scr_EssaiGrille`, jetable.

## 4. Désaccords
1. La coupe : dans le cartouche (DA) ou en colonne ? Je tiens la colonne, pour garder des cibles de 40 px.
2. Les UDF à effets : dès le socle, ou après essai ?
3. `colExt` : en collection ou en formule nommée ? Je tiens la collection.
4. Le damier : reporté ou abandonné ?

## Sources
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-data-grid
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-sharepoint-online
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/delegation-overview
- https://www.microsoft.com/power-platform/blog/2026/05/13/power-fx-user-defined-types-generally-available/
- https://learn.microsoft.com/power-apps/maker/canvas-apps/component-properties
- https://learn.microsoft.com/power-apps/maker/canvas-apps/create-component
