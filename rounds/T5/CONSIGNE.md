# Table ronde 5 — Exploration : une NoraH vraiment moderne

## Pourquoi cette table
Anand a vu la maquette de la table 4 et répond : « je pense que tu peux mieux faire ». Il demande trois nouvelles tables rondes avec ECC (Everything Claude Code), puis une nouvelle proposition. Il valide le **Data Grid** moderne, les **contrôles modernes**, et la création d'**UDF, UDT et composants**. L'ordre de mise en œuvre sera proposé par la table 7.

Cette table 5 est la table de **divergence** : elle doit produire des idées nettement plus fortes que la table 4. La table 6 évaluera et fera converger ; la table 7 planifiera.

## Ce que la maquette T4 avait de faible (autocritique de l'architecte)
- C'est une **V2 nettoyée** : en-tête, barre de filtres, tableau, panneau latéral. Un gabarit d'administration générique, propre mais sans idée.
- L'accueil reste un **menu de tuiles** ; rien ne dit à l'utilisateur ce qui demande son attention aujourd'hui.
- La navigation dans le bâtiment (pôle › site › bloc › étage › local) reste une suite de **listes déroulantes** ; rien de spatial alors que c'est une appli de patrimoine immobilier et de BIM.
- Peu de **visualisation** : aucune vue d'ensemble d'un site, d'un étage, d'un parc d'extincteurs.
- La **signature** (trait de cote) est timide ; les boutons SVG animés demandés par Anand sont absents des écrans de travail.
- Thème sombre montré sur un seul écran ; rien sur le mouvement réel (entrées, transitions, sélection).

## Pièces
- Maquette T4 (HTML des 6 planches) : `/home/claude/norah/maquette/project/*.dc.html` ; ses notes : `/home/claude/norah/maquette/project/canvas.json`.
- Propositions et arbitrage T4 : `/home/claude/norah/rounds/T4/ux.md`, `design.md`, `architecte.md`, `ARBITRAGE.md`.
- Captures de la V3 actuelle : `/home/claude/norah/rounds/T4/captures/*.jpg` (outil Read).
- Contexte, contraintes, décisions antérieures : `/home/claude/norah/rounds/CONTEXTE.md`, `/home/claude/norah/rounds/DECISIONS.md` (§ G prioritaire), `/home/claude/norah/rounds/REPONSES_ANAND.md`.
- Comportements fonctionnels de l'appli : `/home/claude/norah/analysis/digest.md` ; résumé des écrans et sources : `/home/claude/norah/analysis/summary.json`.
- ECC : agents `/home/claude/ecc/repo/agents/*.md`, skills `/home/claude/ecc/repo/skills/*/SKILL.md`. **Ton siège t'indique l'agent ou le skill ECC à lire d'abord et à appliquer.**

## Données réelles (n'invente pas d'autres sources)
- HEL-ISE : 57 244 locaux (Titre = code `CHJ/A/N00/003`, Pôle, Site, Bloc, Etage, Numéro, Nom local, Service, Nom du Département, BU `CHJ/A/N00`, Surface, Périmètre, Hauteur Sous plafond, Type de Sol, Type de local, Degré de protection incendie/électrique, Amiante, Produit dangereux?, RX?, Contrôlé?, Surveillé?, Climatisé?, Nombre de personnes?). Index : Titre, Bloc, Item_ID, Créé, Modifié.
- Helora - Extincteurs : 296 éléments (Titre, BU, Local, Type d'extincteur, Statut, Date installation, Date de péremption, Date dernier contrôle, Etat Physique, Benor, Cartouche, Sous catégorie, Expiré?, Picture, Photo_Benor, Commentaire).
- HEL-Element (éléments techniques par local : type, GMAO, garantie, entretien, fiche BIM, photo), PRISME (plans diffusés, phases), Helora - Document Management System + Documents Indice Management (documents et indices), Heloise - Room Change Request (demandes de modification de locaux), TETRIS (import de mise à jour), Liste des sites / pôles, Helora - Business Units (sites › blocs › étages), Office 365 (utilisateur courant).
- Utilisateurs : direction (vue d'ensemble, consultation) et équipe BIM (mise à jour, contrôle de données, documents). PC uniquement (1366 × 768 à 1920 × 1080). Tout en français.

## Contraintes qui restent
Power Apps canevas (YAML d'écran collé dans Studio, UDF/UDT/formules nommées, composants permis), SVG en contrôle Image pour toute visualisation ou bouton animé (pas de survol dans le SVG, animation CSS/SMIL interne jouée à l'affichage), délégation SharePoint (seuil 2 000 hors délégation), charte Helora (`#044550`, `#009E99`, accent chaud `#B8610F`), Segoe UI, clair + sombre, animations niveau 4 sans boucle infinie, 0 emoji, aucun chiffre inventé (tout nombre affiché vient d'une source réelle). Aucune modification de liste SharePoint sans l'accord d'Anand.

## Ce que tu rends
`/home/claude/norah/rounds/T5/<siege>.md`, français, **900 mots maximum** :
1. **L'ECC appliqué** : quel agent/skill tu as lu et les 3 principes que tu en tires pour NoraH.
2. **Idées fortes** `[I1]…` (4 à 6) : chacune = le problème utilisateur, l'idée, ce que l'utilisateur voit et fait (écran, geste, état), la donnée réelle qui l'alimente, comment Power Apps le fait (contrôles, UDF/SVG, composant), le risque.
3. **Un concept d'ensemble** nommé, qui assemble tes meilleures idées : accueil, navigation, écrans de travail, signature visuelle et mouvement.
4. **Ce que la table 4 a eu raison de faire** et qu'il faut garder (3 puces maximum).

Lecture seule hors de `/home/claude/norah/rounds/T5/`. Budget ~20 appels d'outils. Message final de 60 mots au plus.
