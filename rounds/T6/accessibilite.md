# T6 — Siège accessibilité et lisibilité

## 1. L'ECC appliqué
**a11y-architect**, **accessibility**, **frontend-a11y** (WCAG 2.2 AA) transposés : aria-label → `AccessibleLabel`, aria-live → `Live`, heading → `Role`, `TabIndex` 0 ou -1, prefers-reduced-motion → `gAnim`.
Règle maîtresse : un SVG dans une Image est muet ; il est décoratif (`AccessibleLabel ""`, `TabIndex -1`) près d'un texte visible, ou posé sous un Button dont le nom dit tout.

## 2. Évaluation
Notes : gain · signature · faisabilité · sûreté · accessibilité · coût.

|Idée (source)|Notes|Verdict et condition|
|---|---|---|
|Coupe navigable (DA I2, P I3, C I1)|5·5·4·5·3·M|**Adapter** : Buttons transparents 40 × 40 sur `DalleSvg` décorative, nommés « Bloc A, étage N00, 2 en défaut, sélectionné » ; hors du cartouche.|
|Calques (DA I3)|4·4·4·5·2·M|**Adapter** : forme de niveau et effectif écrit (Label 11), légende visible.|
|Cartouche (DA I1)|3·5·5·5·4·S|**Retenir** : lieu en `Heading1`, fil en Buttons texte, cote décorative.|
|Mini-coupe d'en-tête (C)|2·4·3·5·1·S|**Rejeter** : dalles sous 24 px (SC 2.5.8).|
|File « À traiter » (P I1, E I1)|5·3·5·5·5·M|**Retenir** : Data Grid, motif en clair, vide et échec écrits.|
|Règle d'échéance (DA I4, C I3)|4·5·4·5·3·M|**Adapter** : décorative, résumé chiffré visible ; la file dessous est l'équivalent clavier ; la position double la couleur.|
|Marques de niveau (E I2)|4·4·5·5·5·S|**Retenir** : plein, demi, pointillé, losange, toujours suivis du mot.|
|Le code est l'adresse (P I2, C I4)|5·4·4·5·5·M|**Retenir** : meilleur chemin clavier ; erreur avec suggestion (SC 3.3.3).|
|Fiche 360 et bandeau (P I4, E I3)|5·3·4·5·4·M|**Retenir** : Tab list moderne, effectifs dans les noms, « non renseigné » écrit.|
|Écrire, c'est relire (E I4)|4·2·4·5·5·M|**Retenir** : résultat en `Live`, `SetFocus` sur le champ fautif.|
|Contrôle de l'étage (P I5)|3·3·4·5·3·M|**Adapter** : pourcentage écrit sur chaque barre.|
|Import en trois piles (E I5)|4·2·3·5·4·L|**Retenir** : provenance écrite, case nommée par sa ligne.|
|Damier d'étage (C I2)|2·4·3·5·1·L|**Rejeter** : 150 arrêts de tabulation, couleur seule, pris pour un plan.|
|File « Suivant » (C I5)|4·2·5·5·5·S|**Retenir** : « 3 sur 12 » en `Live`, focus gardé.|
|Boutons tracés (DA I5)|2·4·3·5·2·M|**Adapter** : Button moderne dans les formulaires ; nom = libellé visible (SC 2.5.3).|
|Mouvement traceur (DA I6)|2·5·4·5·3·S|**Adapter** : media query non garantie dans une Image ; `gAnim` faux = SVG sans `<style>`, `ScreenTransition.None`.|
|Data Grid à 32 px|4·3·5·5·4·S|**Retenir** : ligne ≥ 24 px, aucune action dans la ligne.|
|Sombre « espace objet »|3·5·5·5·3·S|**Adapter** : corrections ci-dessous.|

**Contrastes** (`tools/design.py`, simulation Machado) :
- Clair : `Chaud` en texte 4,42:1 (mots en `Alerte`, 5,43) ; `Accent` sur `Selection` 2,93 (trait en `Picto`, 9,43) ; contour `Trait` 1,35 (→ `Encre2`, 6,58) ; pointillé `Chaud` à 60 % 2,32 (le mot « En préparation » porte le sens).
- Sombre : losange `Marque` 1,25 (→ `Picto`, 9,37) ; `Trait` 1,45 ; `Selection` 1,24 (jamais seule) ; `Chaud`, `Danger`, `Accent` entre eux 1,02 à 1,08 ; en deutéranopie, ΔE `Chaud`/`Danger` 14,6 : la forme est obligatoire.
- Tenus : focus 10,65 et 8,38 ; `Encre2` à 11 : 6,58 et 7,47.

## 3. Synthèse : « Relevé lisible »
**Socle** : en-tête 56 px (omnibox 360 px à Label visible, bascules Thème et Mouvement nommées par leur état). Tabulation = ordre des conteneurs. Focus 3 px `gPal.Focus` (anneau moderne à recetter en sombre). Un Label `Live` par écran. Cibles 40 px, texte ≥ 11. Chargement = cote tracée une fois et « Lecture de… » ; échec = « Liste non lue » et Réessayer.

**Accueil** : rail 232 | centre 774 | droite 360. H1 « À traiter, {site} », Combobox Site, Tab list Direction / BIM, règle décorative et Label « 4 défauts, 7 échéances, 3 à compléter, lus à 10 h 42 », Data Grid de la file (niveau, code, local, motif, Modifié par). Droite : « Reprendre : Jolimont, bloc A, N00 », demandes et indices de 7 jours (`colExt`, `Modifié`, Room Change Request, Indice Management).

**Recherche** : Entrée ouvre un résultat unique ; sinon Tab list par source avec effectifs, Data Grid, suggestion « CHJ/A/N00 ? » en Button.

**Inventaire et fiche** : cartouche 72 px (H1 lieu, fil) ; rail 64 | coupe 240 | Data Grid 662 | fiche 400.
- Coupe : Dropdown « Calque », un Button par bloc ; seules les dalles du bloc choisi ont `TabIndex 0` (tabulation itinérante) ; sélection = repère de niveau, cote et fond ; légende écrite.
- Data Grid 32 px ; flèches et Entrée à recetter.
- Fiche : bandeau (code en H2, repères en mots), onglets Identité, Éléments (n), Sécurité (n), Documents (n), Historique. Écriture : Avant → Après, motif étiqueté, « Écrire 3 changements dans HEL-ISE » désactivé pendant l'écriture.
- États : partiel « 2 000 premiers locaux : précisez le code » ; vide « Aucun local pour CHJ/A/N09 ».
- Mouvement : cote retracée 240 ms, une fois.

**Extincteurs** : rail 64 | liste 902 | fiche 400. Règle et résumé ; onglets Défaut (n), Échéance (n), À compléter (n), Tous ; Data Grid (« échue depuis 12 j »). Fiche : photo nommée, Benor ; Contrôler, Suivant.

**Documents** : même gabarit. Segments du code en Combobox étiquetées ; indices « B → C » écrits ; aperçu nommé ; « Ouvrir le PDF (nouvel onglet) ».

**Import** : onglets Prêtes, À vérifier, Rejetées avec effectifs.

## 4. Points de désaccord
1. **Coupe dans le cartouche (DA)** : non, colonne de 240 px pour des dalles de 40 px.
2. **Listes Bloc et Étage supprimées (DA)** : seulement si omnibox et coupe passent au clavier.
3. **Boutons tracés partout (DA)** : Button moderne dans les formulaires.
4. **Damier d'étage (concepteur)** : rejeté en première version.
