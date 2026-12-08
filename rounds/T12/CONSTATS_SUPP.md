# Constats supplémentaires de l'architecte (21 h 10, aperçu de chaque pôle)

- **Cause de « division par zéro »** : la fonction nommée `CoupeSvg` calcule `RoundDown(860 / n, 0)` avec `n = CountRows(b)` sans garde. Quand `gBlocs` est vide (aucun site choisi, ou site sans bloc), l'image de la coupe lève l'erreur ; Studio la réévalue à chaque changement de `gSombre`, d'où le bandeau à chaque bascule de thème, et aussi au clic sur le menu.
- **Fil d'Ariane** : largeur estimée `Len(texte) * 8,4 + 6` ; en réalité Segoe UI 11 pt fait environ 6,2 px par caractère (« Pôle hospitalier » occupe ≈ 100 px, la formule en donne 140) : d'où les blancs.
- **Menu élargi** : dans `rail()`, les libellés de la galerie ont X = 53 et Width = 170 avec `Visible = gRail` ; à l'écran ils s'affichent à X ≈ 0 et sur ≈ 50 px de large. Hypothèse : au collage, Studio a ramené les enfants du modèle dans la largeur du modèle (56 px, menu replié en conception). À vérifier dans Studio.
- **Pôle Seniors (11 sites)** : silhouettes minuscules (même échelle pour tous : 8 px par niveau) ; sites sans bloc = carte vide avec « Pas de coupe ».
- **Pôle Prélèvements - Laboratoire (55 sites, aucun bloc)** : noms « CENTRE DE PRELEVEMENT HELORA - Beaumont » en majuscules, coupés sur deux lignes et rognés (`NomCourt` ne retire que « … - Site ») ; 55 cartes vides, très longue page pour rien. Même chose pour Dispensaire (16 sites, aucun bloc).
- **Coupe d'un petit site (Les Buissonnets, 3 blocs, S-1 à N02)** : dessin minuscule en haut (36 px par niveau, fixe), grand vide dessous.
- **Coupe, bloc choisi** : le libellé du bloc choisi (« A ») a un fond sombre carré peu lisible sur la tour turquoise.
- **Données d'essai** dans HEL-ISE à CHJ/A/N00 : 001 « test » (87,1 m²), 001.1 et 002 « TEST ».
