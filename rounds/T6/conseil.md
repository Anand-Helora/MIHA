# T6 — Siège conseil

## 1. L'ECC appliqué
`council` : position de l'Architecte écrite d'abord, puis Sceptique, Pragmatique, Critique sur la seule question (sans sous-agent ici : anti-ancrage partiel).

## 2. Évaluation

**Architecte** (position initiale) : assembler Relevé ; Vigie à l'accueil, coupe dans un cartouche de 120 px, code partout, fiche 360. La coupe remplace deux listes, la file se mesure, le BIM parle en codes. Risque : trois signes concurrents.

**Sceptique** : sans géométrie, la coupe est un sélecteur d'étage déguisé ; le BIM tape un code, la direction veut ce qui coince. Plus simple : Vigie + Repère, Combobox conservées.

**Pragmatique** : livrer ce qui se mesure (Vigie, 296 lignes ; Repère, `Titre` indexé), Data Grid partout, cartouche de 64 px : 56 + 120 px mangent 23 % des 768 px. Risque admis : la V2 nettoyée refusée.

**Critique** : huit niveaux dans 120 px font des dalles de 13 px (cibles de 40) ; un extincteur sous `CHJ/A/00` manque sur la dalle `CHJ/A/N00`, qui passe pour conforme ; rien n'assure qu'une cellule de Data Grid porte marque ou photo ; un « traité » non enregistré simule l'avancement.

**Verdict**
- Consensus : Vigie à l'accueil, Repère dans l'en-tête, fiche 360 à bandeau, quatre niveaux, écriture relue.
- Dissidence la plus forte : le Sceptique conteste la prémisse spatiale. Rejetée : « rien de spatial » est le premier grief contre T4.
- Changé par les voix : coupe en **volet** à grandes dalles (Critique), cartouche 72 px (Pragmatique), galeries là où la ligne porte marque ou photo (Critique).

G gain, M modernité, F faisabilité, S sûreté, A accessibilité.

|Idée (siège)|G|M|F|S|A|Coût|Verdict|
|---|---|---|---|---|---|---|---|
|File Vigie, À traiter (E1, P1)|5|3|5|5|4|S|**Retenir** : accueil|
|Règle du parc (DA4, C3)|4|5|4|5|3|S|**Retenir** ; traits groupés par jour|
|Quatre niveaux (E2)|4|4|5|5|5|S|**Retenir** ; correspondances par Anand|
|Repère, code = adresse (P2, C4)|5|4|4|5|4|M|**Retenir**|
|Coupe navigable (DA2, P3, C1)|4|5|3|5|3|M|**Adapter** : volet, dalles ≥ 40 × 28|
|Calques (DA3)|3|5|3|3|3|M|**Adapter** : Extincteurs seul, « n non rattachés »|
|Cartouche 120 px (DA1)|3|5|4|5|4|S|**Adapter** : 72 px|
|Fiche 360 + bandeau (P4, E3)|5|4|4|5|4|M|**Retenir**, fusionnés|
|Écrire, c'est relire (E4)|4|3|4|5|5|M|**Retenir**|
|Contrôle de l'étage (P5)|4|4|4|5|4|M|**Adapter** : onglet, champs à valider|
|File Suivant (C5)|4|3|5|4|4|S|**Retenir**, session seulement|
|Boutons tracés (DA5)|2|5|3|5|3|M|**Adapter** : navigation et actions primaires|
|Traceur, espace objet (DA6)|2|5|4|5|3|S|**Retenir** ; contrastes à mesurer|
|Damier d'étage (C2)|2|4|3|3|3|M|**Rejeter** : faux plan|
|Import en trois piles (E5)|4|2|3|5|4|L|**Adapter** : lot ultérieur|
|Bascule Direction/BIM (C)|2|2|4|5|4|S|**Rejeter** : un accueil|
|Concepts Coupe, Coupe AA|3|5|2|4|3|L|**Adapter** : signature, pas accueil|

## 3. Concept retenu : « Relevé »
On relève le bâtiment, on cote ce qui appelle une action. Signes : cote chaude (échéance, sélection), repère de niveau, trait interrompu (à compléter).

**Commun.** En-tête 56 (`cmpEntete`) : marque 160, champ Repère 360 (Text input, UDF `Repere(texte): TLoc`, Entrée ouvre la cible), thème, animations. Cartouche 72 (`cmpCartouche`) : étiquettes 11 capitales, lieu 24 semibold, fil coté, mini-coupe 96 × 56 « Changer de lieu ». Volet coupe 320 (`cmpCoupe`) : galeries blocs › étages, `DalleSvg` sous Button transparent (`AccessibleLabel` « Bloc A, N00, 2 défauts »), calque Extincteurs. Chargement : cote tracée une fois ; erreur : Label `Live` « liste non lue », jamais « rien à signaler » ; sombre : `gPal` espace objet ; `gAnim` faux = état final.

**Accueil (Scr_Menu).** Rail 232 (autres sections = tuiles G3) ; centre 758 : règle du parc 758 × 112 (`RegleSvg`, seuil `JoursEcheance` du SIPP), Tab list Défaut / Échéance / À compléter à effectifs, galerie 40 px (marque, code, local, motif, Modifié par) ; droite 344 : Reprendre (`gCtx`), Mes sites, locaux modifiés 7 j (« 2 000 et plus »). Données : `colExt`, formule `Alertes` (UDT `TAlerte`). Vide : « Aucun défaut sur {site}, {n} lus à {heure} ». Clic : Extincteurs avec `{File}`. Mouvement : aiguille, traits, 8 lignes décalées de 40 ms.

**Recherche.** Code incomplet. Tab list Locaux / Extincteurs / Documents à effectifs ; Data Grid 902 + aperçu 400. `StartsWith(Titre)` délégable ; nom cherché dans le bloc courant, signalé. Vide : « Aucun code ne commence par {saisie} ».

**Inventaire + fiche local.** Barre 40 (Locaux (n) / Contrôle ; puces Amiante, RX ?, Produit dangereux ?). Data Grid 902, lignes 32 (Numéro 80, Nom 240, Service 200, Type 170, Surface 88, État 112), 17 lignes visibles. Fiche 400 (`cmpFicheLocal`) : bandeau 96 (code, nom, service, repères en losange, extincteurs au pire niveau, « non renseigné » visible), onglets Identité / Éléments (n) / Sécurité (n) / Documents (n) / Historique ; Modifier, Demander un changement (Heloise préremplie). Données : `StartsWith(Titre; gCtx.BU)`. Écriture : Avant → Après, motif pour un champ de sécurité, « Écrire {n} changements dans HEL-ISE », conflit sur `Modifié`, numéro par `Patch().ID`. Contrôle : complétude en barres SVG, anomalies en Data Grid. Mouvement : étages posés de bas en haut, fiche en 240 ms.

**Extincteurs.** Règle 1334 × 96 filtrée au lieu ; Tab list par niveau ; galerie 902 (vignette, marque, code, local, motif, échéance) ; fiche 400 : photo, Benor, Cartouche, cote contrôle → péremption, Contrôler, Suivant. Statut relu ; écarts BU + Local en À compléter.

**Documents.** Galerie 902 de l'étage (DMS par BU) : code, titre, indice ancien → nouveau, date ; fiche 400 : aperçu `getpreview.ashx`, indices, plans PRISME. Vide : « Aucun document diffusé pour {BU} ».

**Aucun écran nouveau** : la coupe est un volet, le contrôle un onglet.

## 4. Désaccords à arbitrer
1. **Coupe** : volet, permanente (DA, Concepteur) ou supprimée (Sceptique).
2. **Cartouche** : 72 ou 120 px (DA).
3. **Data Grid** : tabulaire seulement ou partout ; l'essai T4 tranche.
4. **Boutons tracés** : Timer de 180 ms partout, ou navigation seulement.
