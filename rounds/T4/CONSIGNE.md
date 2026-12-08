# Table ronde 4 — Moderniser NoraH (propositions pour une maquette)

## Demande d'Anand (8 décembre)
« Si un de tes agents (design / utilisateur / UI-UX…) a de meilleures propositions, fais-moi une maquette. Le but est de rendre cette app moderne. Tu peux changer les contrôles pour des contrôles modernes. »

La V3 actuelle est fonctionnelle (menu à rail + tuiles, recherche par code, écrans de travail repris de la V2 avec en-tête commun et palette `gPal` claire/sombre). Elle reste **visuellement datée sur les écrans de travail** : barres de filtres sans libellés, tableaux bricolés en galerie (en-têtes positionnés à la main), formulaires classiques, débordement horizontal sous 1366 px, beaucoup d'espace perdu.

## Pièces
- Captures de la V3 actuelle (1024 × 769, aperçu Studio) : `/home/claude/norah/rounds/T4/captures/` — `01_menu_clair.jpg`, `02_recherche_sombre.jpg`, `03_inventaire_clair.jpg`, `03b_inventaire_sombre.jpg`, `04_extincteurs_clair.jpg`, `05_documents_clair.jpg`. Ouvre-les avec l'outil Read.
- Contexte commun, contraintes, décisions antérieures : `/home/claude/norah/rounds/CONTEXTE.md`, `/home/claude/norah/rounds/DECISIONS.md` (§ G prioritaire), réponses d'Anand `/home/claude/norah/rounds/REPONSES_ANAND.md`.
- Code V3 (YAML d'écran, formules en-US) : `/home/claude/norah/v3/screens/*.pa.yaml` ; socle palette/icônes : `/home/claude/norah/v3/App.Formulas.en.pfx`, jetons `/home/claude/norah/tools/design.py`.
- Comportements fonctionnels : `/home/claude/norah/analysis/digest.md`.

## Données réelles utiles
- HEL-ISE : 57 244 locaux ; colonnes Titre (code `CHJ/A/N00/003`), Pôle, Site, Bloc, Etage, Numéro, Nom local, Service, Nom du Département, BU (`CHJ/A/N00`), Surface, Périmètre, Hauteur Sous plafond, Type de Sol, Type de local, Degré de protection incendie/électrique, Amiante (choix). Index : Titre, Bloc, Item_ID, Créé, Modifié.
- Helora - Extincteurs : 296 éléments ; Titre, BU, Local, Type d'extincteur, Statut (Ok/Nok…), Date installation, Date de péremption, Date dernier contrôle, Etat Physique, Benor, Cartouche, Sous catégorie, Expiré?, Picture, Photo_Benor, Commentaire.
- Utilisateurs : direction et équipe BIM, sur **PC uniquement** (1366 × 768 à 1920 × 1080). Tout en français.

## Écrans à repenser en priorité (ce que la maquette montrera)
1. **Accueil / Menu** (`Scr_Menu`)
2. **Inventaire des locaux** (`Scr_ISE`) : filtres Pôle › Site › Bloc › Étage, tableau des locaux, fiche du local, éléments techniques du local
3. **Extincteurs** (`Scr_SIPP_Extincteur`) : liste, statut, échéances, fiche + photo
4. **Documents du local** (`Scr_Doc_Mngt`) : liste filtrée, versions/indices, aperçu PDF
5. **Recherche** (`Scr_Recherche`)

## Règles du jeu
- Réaliste dans **Power Apps canevas** : chaque proposition dit **avec quels contrôles** (modernes de préférence : Table, Header, TabList, Dropdown, ComboBox, TextInput, DatePicker, Toggle, Badge, InfoButton, Spinner, Button, Text…) ou SVG en contrôle Image (`gPal`, `IcoSvg`).
- Garder l'identité déjà validée par Anand : charte Helora (marque `#044550`, turquoise `#009E99`, accent chaud `#B8610F` pour le trait de cote), Segoe UI, clair/sombre, animations niveau 4 sans boucle infinie, boutons SVG animés, 0 emoji.
- **Anti-slop** : pas de dégradés gratuits, d'ombres lourdes, de verre dépoli, de cartes dans des cartes, de KPI inventés ni de chiffres décoratifs ; chaque élément affiché a une source de données réelle.
- Pas de modification de listes SharePoint (sinon : proposition marquée « nécessite l'accord d'Anand »).

## Format de ta contribution
Écris `/home/claude/norah/rounds/T4/<siege>.md` (700 mots maximum, français) :
1. **Diagnostic** des captures (5 puces maximum, chacune avec la capture et la zone).
2. **Propositions** `[P1]…` par écran prioritaire : quoi, avec quels contrôles, pourquoi (gain mesurable pour l'utilisateur), coût S/M/L, risque.
3. **Spécification de maquette** : pour chacun des 5 écrans, une description précise de la mise en page (zones, largeurs en px sur une base 1366 × 768, hiérarchie typographique, états), que le maquettiste pourra dessiner sans deviner.
4. **À ne pas faire** (3 puces).

Lecture seule hors de `/home/claude/norah/rounds/T4/`. Budget ~20 appels d'outils. Message final de 60 mots au plus.
