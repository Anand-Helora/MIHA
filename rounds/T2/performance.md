# T2 — Siège performance

## 1. Votes

- **design [P3] `BtnSvg`** — POUR SI `Timer` ≤ 150 ms et entrée complète ≤ 400 ms : le délai fixe coûte, pas la chaîne (360 ms × 13 clics = 4,7 s).
- **design [P2] `IcoSvg`** — POUR SI les icônes de galerie sont des constantes déjà encodées (formule nommée) : ni UDF ni `EncodeUrl` par ligne.
- **contradicteur [P2]** — POUR : une image redécodée par clic.
- **accessibilité [P3]** — POUR : 0 `infinite` = 0 repeinture continue.
- **UX [P5] recherche** — POUR SI saisie différée (`DelayOutput`/`TriggerOutput`), `StartsWith` sans `Search()` ni `in`, Titre indexé : sinon HEL-ISE (20 000 > 5 000) risque l'erreur de seuil.
- **métier [P1] UDF de recherche** — POUR SI elle ne produit aucun triangle sur Screen2 ; sinon formule en ligne.
- **métier [P6] extincteurs par site** — POUR SI le filtre porte sur une colonne texte, pas `BU.Value` (tronqué à 2 000).
- **métier [P2] / fiabilité [P4] ID tiré du `Patch`** — POUR : remplace mon `Sort` descendant, sans lecture complète.
- **fiabilité [P1] / métier [P3] import exact** — POUR SI aperçu et écriture partagent la recherche par ligne : ≤ 2N appels.
- **architecte [P2] `Scr_Menu`** — POUR : 228 → ~25 contrôles ; changer de menu = refiltrer une galerie.
- **contradicteur [P3] sept gabarits** — CONTRE : sept montages pour un seul arbre.
- **architecte [P1] référentiels nommés** — POUR SI le Moniteur montre 1 appel par liste et par session.

## 2. Conflits à trancher

1. **Clic animé vs latence** (design P3, contradicteur P6). L'animation masque une attente sans en créer : `UpdateContext({locClic: ThisItem.Cle})`, préchargement éventuel, `Navigate`. `Timer` réservé aux tuiles de menu, ≤ 150 ms, hors galerie ; bouton qui écrit : aucun délai, désactivé pendant l'exécution. *Critère* : clic → écran suivant ≤ chargement + 150 ms ; double-clic = 1 navigation.
2. **État de clic global ou par tuile** (design `varClic`, contradicteur P2). Variable de contexte comparée par tuile (`If(locClic = ThisItem.Cle; "clic"; "repos")`). *Critère* : après un clic, une seule tuile rejoue son animation.
3. **Collections ou formules nommées** (mon P4, architecte P1, contradicteur P5). Formules nommées ; repli `Concurrent` en `App.OnStart` si le Moniteur montre des rappels. *Critère* : 1 appel par liste et par session.
4. **Un écran de menus ou sept** (architecte P2, contradicteur P3). Un seul, relais temporaires ; le retour remonte `gMenu` via le fil d'Ariane. *Critère* : changement de menu sans appel réseau ni transition.

## 3. Liste révisée

1. **[R1] Import : une recherche par ligne** (P2 + fiabilité P1 + métier P3) — P1, S. *Critère* : N lignes → ≤ 2N appels ; `…/001` modifie 1 ligne.
2. **[R2] Budget V3** (P6 promu) — P1, S. Par écran : ≤ 80 contrôles, ≤ 12 SVG animés, ≤ 1 `Timer` ; SVG ≤ 3 ko avant encodage ; 0 `infinite` hors chargement ; aucune animation sur les lignes de données. *Critère* : grep sur chaque YAML avant collage.
3. **[R3] Référentiels et calculs faits une fois** (P4 + `IndiceLettre` + architecte P1) — P1, S. *Critère* : conflit 3 ; `IndiceLettre(52) = "AZ"` ; plus de `Sequence(702)` en `OnVisible`.
4. **[R4] Galeries et recherche délégables** (P5 + UX P5 + métier P1) — P2, S. *Critère* : 0 triangle ; une saisie validée = 1 requête par source.
5. **[R5] Lot RCR** (P1 `alldata` + P3 par ID de `Patch`) — P1 si conservé, sinon abandonné. *Critère* : 0 appel HEL-ISE avant le choix d'étage ; N locaux → ≤ N+3 appels.

## 4. Questions pour Anand

1. Accord pour indexer HEL-ISE (Titre, BU), Extincteurs (site) et HEL-Element (n° GMAO) ? La recherche en dépend.
2. Le lot Room Change Request est-il conservé ?
