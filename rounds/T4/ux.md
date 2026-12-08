# T4 — Siège UX / parcours utilisateurs

## 1. Diagnostic
- **03/03b, filtres** : trois listes vides sans libellé, Étage hors écran. Le tableau reste vide tant que les 4 niveaux ne sont pas choisis (`G_room` filtre `BU` exact). Ouvrir un local depuis le menu coûte **10 clics**.
- **03, bas** : la fiche et « Hydraulique 0 élements » tiennent dans 150 px. L'icône Agrandir recouvre la ligne 011 et **bascule aussi `var_Edit`** : édition à l'insu.
- **04, liste** : le titre de 50 caractères répète la localisation déjà filtrée. « Nok » est en texte brut, « jours restant » s'affiche sans nombre. Colonne droite coupée. Le chevron de « Nok 4 » ne filtre rien.
- **05, filtres** : 9 listes, indices de 10 px fautifs, dernière coupée. Titres tronqués, sans indice ni aperçu.
- **02, recherche sombre** : saisie illisible, colonnes sans en-têtes. Une ligne extincteur ouvre l'écran **sans contexte**.

## 2. Propositions
- **[P1] Bandeau de localisation commun** (ISE, Extincteurs, Documents) : 4 ComboBox libellées. Site cherchable, Pôle et Étage facultatifs (`StartsWith(Titre, …)`, Titre indexé), contexte gardé dans `gCtx`. Gain : liste visible dès le bloc, 10 clics deviennent 6. Coût M. Risque : seuil de 5 000 éléments à tester.
- **[P2] Menu, ligne « Reprendre »** : Text « Dernière localisation : CHJ › A › N00 » et Button « Ouvrir l'inventaire », selon `gCtx`. Gain : 2 clics au lieu de 10. Coût S.
- **[P3] Inventaire** : Table moderne à 7 colonnes triables. Fiche en panneau latéral, TabList Identité / Technique / Éléments (n) / Documents (n). Button « Modifier », puis Enregistrer et Annuler fixés en bas. Coût L. Risque : Table en préversion, repli sur une galerie.
- **[P4] Extincteurs** : statut en Badge (Ok en Succès, Nok en Danger). Péremption « dans 94 j » : Alerte à 60 j ou moins, Danger si expiré, « Date non renseignée » si vide. Le résumé `GroupBy` devient un TabList qui filtre. Gain : les Nok en 1 clic. Coût M.
- **[P5] Documents** : localisation dans le bandeau, 5 ComboBox libellées, Button « Effacer les filtres (n) ». Liste et volet côte à côte (TabList Aperçu / Indices). Coût M. Risque : aperçu PDF, sinon `getpreview.ashx`.
- **[P6] Recherche** : TabList « Locaux (n) | Extincteurs (n) », Table à en-têtes, Entrée ouvre un résultat unique, extincteurs avec `gCtx`, champ clair. Coût S.

## 3. Spécification de maquette (1366 × 768)
Communs : en-tête 56 px, marges 16, largeur utile 1334. Sections 18 semibold, corps 13, libellés 11 Encre 2. Lignes 32 px, en-tête de tableau 36. Aucun défilement horizontal.

**Menu** : rail de 220 px. Titre 24 semibold. Ligne « Reprendre » de 48 px, masquée si `gCtx` est vide. Tuiles 320 × 144 sur 3 colonnes, écart 16.

**Inventaire** : bandeau de 64 px : Pôle 180, Site 300, Bloc 120, Étage 120, compteur « n locaux » et Effacer. Tableau de 870 px : Code 130, N° 48, Nom 220, Service 180, Type 150, m² 64, Amiante 78. Le tableau prend 1334 px sans sélection ; sinon, panneau fiche de 448 px. Fiche : code en 18 semibold, TabList 40, actions 56 en bas. États :
- sans bloc : « Choisissez un site puis un bloc. » ;
- vide : « Aucun local pour CHJ › A › N05. » ;
- chargement : Spinner.

**Extincteurs** : bandeau, puis rangée de 40 px avec TabList de statuts et Button « Envoyer la liste ». Tableau de 870 px : Code 150, Local 70, Type 140, Statut 90, Péremption 170, Contrôle 110, Modifié 140. Panneau de 448 px : photo 400 × 225, vignette Benor 96, DatePicker en édition.

**Documents** : bandeau, filtres sur 56 px. Liste de 560 px, lignes de 56 px : type et niveau en 13 semibold, code en 11, Badge d'indice. Volet de 758 px : TabList Aperçu / Indices, Button « Ouvrir dans SharePoint ». Vide : « Sélectionnez un document. »

**Recherche** : TextInput 640 × 40, aide en 11, TabList, Table de 1334 px : Code 160, Nom 260, Service 240, Type 200, Localisation 400, m² 74.

## 4. À ne pas faire
- Aucun compteur décoratif à l'accueil (« 57 244 locaux »).
- Ne jamais tronquer le code du local : c'est la clé des parcours BIM.
- Pas d'édition derrière une icône ambiguë, ni 9 filtres visibles à la fois.
