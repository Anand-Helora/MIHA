# T8 — Redessiner la coupe : duel de designers, évaluateurs opposés

## Le verdict d'Anand sur la proposition 2 « Relevé »
« J'aime bien l'idée d'avoir une coupe du site, mais sincèrement ce n'est pas très design ni orienté utilisateur. J'aime l'idée, pas le design. »

On garde le fond : se repérer dans le bâtiment, les files « À traiter », « Écrire, c'est relire », la grammaire forme + mot. On refait le dessin et l'expérience de la coupe, et la façon dont l'accueil et les écrans de travail s'en servent.

Diagnostic de départ (à contredire si vous voyez mieux) :
- la coupe actuelle ressemble à un histogramme rangé dans une liste, pas à un bâtiment ;
- le rouge est partout, donc plus rien n'alerte ;
- « 2 / 3 » doit être décodé ; texte petit, densité de tableur ;
- c'est un outil de données déguisé en navigation : on ne reconnaît pas Jolimont.

Captures de ce qui est rejeté : `T8/avant/` (P2_accueil, P2_inventaire, P2_extincteurs, P2_inventaire_sombre). Écrans V3 actuels : `rounds/T4/captures/`.

## Qui utilise NoraH (réponse d'Anand, 8 décembre)
- **Les techniciens** : leurs écrans (Entretien, Constat, Intendance, BioTech, inventaire des locaux).
- **Le SIPP** (prévention) : ses écrans (Extincteurs, SIPP).
- **Anand** (BIM Support) : ouvre tout, y compris Import, Heloise, Création en masse, Documents, Prisme, BIM.
- **Aucun droit ni profil pour le moment** : l'appli ne sait pas qui l'ouvre. L'accueil sert les trois publics sans connexion de rôle. Pas de préférences stockées (aucune nouvelle liste SharePoint sans l'accord d'Anand).
- PC seulement (1366 × 768 au minimum), pas de mode téléphone.

## Données
Uniquement `rounds/DONNEES_REELLES.md`. Aucun chiffre inventé. Jolimont (CHJ) : 25 blocs, 119 étages ; étages par bloc dans ce fichier. On n'a **pas** la géométrie des bâtiments (ni emprise, ni hauteur, ni plan) : toute vue du site est **schématique** et doit le dire, construite à partir des blocs et de leurs étages. Pas de photo de bâtiment.

## Contraintes Power Apps (canevas) — non négociables
- Un dessin = un SVG dans un contrôle Image (URI `data:`), idéalement ≤ 4 ko. Pas de WebGL, pas de 3D réelle, pas de canvas HTML.
- Une Image n'a qu'un seul `OnSelect` : chaque zone cliquable (bloc, étage) doit être une ligne de galerie ou un bouton transparent posé dessus. Le survol n'existe que sur les boutons.
- Le texte dans un SVG n'est pas lu par les lecteurs d'écran : chaque information doit aussi exister en Label ou en nom accessible.
- Contrôles modernes disponibles : Button, Text input, Combobox, Tab list, Data Grid (sur collection), Info button, conteneurs. Police Segoe UI.
- Animation : CSS dans le SVG, jouée une fois (aucune boucle infinie), désactivable (`gAnim`).
- 296 extincteurs en mémoire, sans souci ; les locaux se chargent par étage (57 244 au total).

## Marque et goût
- Helora : teal `#044550` (marque), `#007A75` (lien), encre `#0F2A2F`, encre 2 `#4A6166`, fond `#F3F6F6`, trait `#D6E0E1`, accent chaud `#B8610F`, danger `#B3261E`. Vous pouvez faire évoluer la palette, pas la quitter.
- Thème clair et sombre.
- Zéro emoji. Pas de « slop » : pas de dégradés décoratifs, de verre dépoli, d'ombres partout, de cartes dans des cartes, de chiffres sans source, d'icônes génériques empilées.
- Boutons de navigation en SVG animés et cliquables, sobres.

## Livrables de chaque designer (dossier `T8/A/` ou `T8/B/`, rien ailleurs)
1. `direction.md` (≤ 500 mots) : l'idée en une phrase, pourquoi elle sert les trois publics, ce que vous rejetez de la proposition 2, la traduction Power Apps (quels contrôles, quels SVG, combien).
2. Trois planches 1366 × 768, au format des fichiers `maquette/project/R_*.dc.html` (même structure `x-dc`, `helmet`, `sc-for`, `sc-if`, `DCLogic`, styles en ligne) :
   - `X_Accueil.dc.html` : l'entrée commune (techniciens, SIPP, Anand), avec le site Jolimont et ses blocs ;
   - `X_Etage.dc.html` : choisir un étage d'un bloc et travailler dessus, vu par le SIPP (extincteurs du bloc A) ;
   - `X_Local.dc.html` : le même repère dans un écran de technicien, jusqu'au local CHJ/A/N00/013.
   (`X` = `A` ou `B`.) Les liens entre planches utilisent ces noms de fichiers.
3. Les planches doivent marcher : clics réels (choisir un bloc, un étage), états visibles.

## Déroulé
- Tour 1 : chaque designer produit sa direction et ses planches, sans voir l'autre.
- Tour 2 : chaque designer critique la proposition de l'autre ; l'évaluateur terrain et le critique design notent selon `eval-rubric.md` ; l'accessibilité et la faisabilité Power Apps posent leurs vetos.
- Tour 3 : révision, nouvelle note, 2 ou 3 finalistes présentés à Anand. C'est lui qui choisit.

Rédaction en français. Ne touchez ni à Studio, ni à SharePoint, ni aux fichiers hors de votre dossier.
