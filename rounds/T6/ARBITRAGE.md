# Table ronde 6 — Arbitrage de l'architecte : concept « Relevé »

Sources : `conseil.md`, `evaluateur.md`, `accessibilite.md`, `faisabilite.md`, et le relevé `/home/claude/norah/rounds/DONNEES_REELLES.md` (lecture des listes SharePoint du 8/12).

## Faits nouveaux qui pèsent sur l'arbitrage
- **Les 296 extincteurs sont tous à Jolimont.** Statut : Nok 150, Disparu 22, Ok 124. Expiré? = Oui pour 121.
- **295 sur 296 n'ont ni date de péremption ni date de dernier contrôle.** Une règle d'échéance « dans n jours » serait vide aujourd'hui. Le signal réel, ce sont le Statut et `Expiré?` ; l'absence de date est elle-même une alerte « À compléter ».
- **Jolimont, c'est 25 blocs et 119 étages** (de S-3 à N08, avec des niveaux `N01b`, `NA` et `TOUS`). Une coupe de tout le site en 240 px ne donne pas des cibles de 40 px.
- **Bug V3 relevé par l'évaluateur.** La recherche d'extincteurs filtre par Titre (`CHJ/A/00/…`). « CHJ/A/N00 » rend 0 au lieu de 4. Le correctif est de filtrer aussi par BU. Il est rapide et sera traité dès l'étape 0.

## Retenu
1. **Concept « Relevé »** : on relève le bâtiment, on cote ce qui appelle une action. Il garde trois signes de dessin, pas un de plus :
   - la cote chaude (sélection, attention) ;
   - le repère de niveau (étage actif) ;
   - le trait interrompu (à compléter, en préparation).
2. **Accueil « À traiter »** (Vigie). Il propose des files réelles, chacune avec son effectif lu en direct et ouvrant sa liste déjà filtrée :
   - Défaut : Nok et Disparu ;
   - Expiré : `Expiré?` = Oui ;
   - À compléter : date de péremption manquante ;
   - Locaux modifiés depuis 7 jours.

   La règle d'échéance est **reportée** jusqu'à ce que les dates existent. À sa place vient une **bande de complétude** honnête, par exemple « Dates de péremption : 1 sur 296 ». À droite figurent Reprendre (`gCtx`) et Mes sites. Le rail des modules est conservé.
3. **Coupe en colonne (264 px, repliable à 48)** sur Inventaire et Extincteurs, pas dans le cartouche :
   - en tête, la **silhouette du site** : une colonne par bloc, hauteur réelle en nombre d'étages. Elle est décorative et nommée ;
   - dessous, un **Combobox Bloc** (clavier) ;
   - puis la **coupe du bloc choisi** : un étage par rangée de 40 px, de S-3 en bas à N08 en haut. Chaque rangée est un Button transparent sur une `DalleSvg`, nommé par exemple « Étage N00, 4 extincteurs dont 4 en défaut » ;
   - le seul calque est Extincteurs, avec la forme du niveau et l'effectif écrit.
4. **Cartouche de 64 px** : le lieu en H1 24, le fil coté cliquable, « Changer de lieu ».
5. **En-tête de 56 px** avec l'omnibox « Repère » (UDF `Repere(texte) : TLoc`). Entrée ouvre la cible ; les extincteurs sont trouvés par BU + Local.
6. **Data Grid sur collection** (Items = collection chargée par `StartsWith(Titre; BU & "/")`, indexé ; « 2 000 et plus » au plafond) pour Recherche, Inventaire et Documents. **Galeries** là où la ligne porte une marque ou une photo (files de l'accueil, Extincteurs).
7. **Fiche 360 en conteneur** de 400 px, avec le bandeau de sécurité `cmpBandeauLocal` (composant) et une Tab list :
   - Identité ;
   - Éléments (n) ;
   - Sécurité (n), qui regroupe extincteurs et repères ;
   - Documents (n).

   Historique est reporté.
8. **Écrire, c'est relire.** Le panneau « Avant → Après » montre les seuls champs changés. Le bouton dit l'acte (« Écrire 3 changements dans HEL-ISE ») et reste désactivé pendant l'écriture. Avant l'envoi, l'appli relit `Modifié` pour détecter un conflit. Le numéro de demande vient de `Patch().ID`. Le **motif reste en question pour Anand**, car il faudrait une colonne.
9. **Grammaire à quatre niveaux** : Défaut (Danger, marque pleine), Échéance (Chaud, demi-marque), À compléter (Encre 2, pointillé), Repère (Picto, losange). Toujours forme + mot, car en sombre les couleurs sont trop proches.
10. **Mouvement « traceur »** joué une fois : transitions `Cover` en descendant, `UnCoverRight` en remontant, `Fade` entre modules. Quand `gAnim` est faux, le SVG n'a pas de `<style>` et l'écran passe sans transition. Les **boutons tracés servent à la navigation seulement** ; les formulaires gardent des Buttons modernes.
11. **Thème sombre « espace objet »** avec les corrections d'accessibilité :
    - losange en `Picto` ;
    - Danger éclairci en texte ;
    - séparateurs `Trait` jamais seuls.

## Rejeté ou reporté
- Damier d'étage : rejeté, ce serait un faux plan.
- Bascule Direction / BIM : rejetée, un seul accueil.
- Mini-coupe d'en-tête : rejetée, cibles trop petites.
- Calques demandes et documents : reportés.
- Règle d'échéance : reportée, faute de dates.
- Historique : reporté.
- Import en trois piles : lot ultérieur.
- Motif : question à Anand.

## Questions pour Anand
1. Seuil « échéance proche » (`SeuilEcheance`) : 60 ou 90 jours, à fixer par le SIPP.
2. Motif des modifications de sécurité : faut-il une colonne dans HEL-ISE ?
3. Champs obligatoires du contrôle d'étage.
