# MIHA (ex-NoraH V3) — dossier commun des tables rondes

> Depuis le 8 décembre 2026 au soir, l'application s'appelle **MIHA** (Management de l'Information Hélora Augmenté). Les tables rondes T1 à T10 parlent encore de NoraH : ce sont des archives, on ne les réécrit pas. Les noms techniques (listes, écrans, dossiers) restent ceux d'origine. Voir `DECISIONS.md` §I.

## La mission (demande d'Anand Reckem, BIM Support, Helora)
- NoraH V2 est une application **Power Apps canevas** interne à Helora (réseau hospitalier belge : sites Jolimont, Kennedy, Lobbes, Nivelles, etc.).
- Une copie **NoraH V3** a été créée. La V2 reste intacte. Tout le travail porte sur la V3.
- Objectifs : **optimiser** l'appli (performance, fiabilité, code), **revoir le design** en profondeur, améliorer **UX** et **fonctionnalités**.
- Boutons : Anand préfère des **SVG cliquables et animés**, personnalisés (pas les boutons par défaut).
- Éviter les visuels « slop » : pas de dégradés gratuits, pas d'emojis en guise d'icônes, pas de clip-art multicolore, pas de cartes génériques toutes identiques, pas de texte décoratif vide.
- **Écran de PC** (paysage, bureau), pas mobile.
- Carte blanche sur le reste ; les questions qui engagent Anand lui sont renvoyées.

## Où lire
- Code de chaque écran (format pa.yaml exporté de Studio, formules en syntaxe invariante en-US, séparateur `,`) : `/home/claude/norah/src/screens/*.pa.yaml`
- Formules nommées / fonctions de l'App (copiées depuis la barre de formule **en locale FR** : séparateur `;`, chaînage `;;`) : `/home/claude/norah/src/App.Formulas.fr.pfx`, `App.OnStart.fr.pfx`
- Digest fonctionnel (comportements seulement, sans mise en page) : `/home/claude/norah/analysis/digest.md`
- Résumé (contrôles par écran, graphe de navigation, sources de données) : `/home/claude/norah/analysis/summary.json`
- Agents et skills ECC (Everything Claude Code) : `/home/claude/ecc/repo/agents/*.md`, `/home/claude/ecc/repo/skills/*/SKILL.md`
- Réponses d'Anand au questionnaire : `/home/claude/norah/rounds/REPONSES_ANAND.md` (si le fichier existe)

## Ce que l'on sait de l'appli (repères)
- 24 écrans dont des menus à tuiles (Scr_Select, Scr_Select_Building_info_modeling, Scr_Select_File_Type_management, Scr_Intendance, Scr_SIPP_Main, Scr_Entretien choix, Scr_BioTech_Choix), des écrans de données (Scr_ISE ~135 contrôles, Scr_Doc_Mngt ~133, Scr_SIPP_Extincteur ~107, Scr_Creation_Bulk, Scr_Entretien_constat, Scr_Import, Scr_Prisme, Scr_Home, Scr_modification, Screen1…), des écrans de chargement, et des écrans de test (Screen2, Screen4 vide).
- Sources : listes SharePoint du site masterplan (HEL-ISE ~20 000 locaux, PRISME, Helora - Extincteurs, Liste des sites, Liste des pôles, Helora - Business Units/Phases/Types de documents/Disciplines et Techniques, Heloise - Room Change Request, Liste des projets, Helora - Document Management System, Helora - Documents Indice Management…), Office 365 Users/Outlook/Groups.
- Charte Helora connue : vert foncé `#044550`, turquoise `#009E99`, police de marque Gotham Rounded (non disponible dans Power Apps ; Nunito en substitut web, mais Power Apps n'accepte que ses polices système : Segoe UI, Open Sans, Lato…). Logos en média : `HELORA_logo+baseline_neg`, `HELORA_logo_sigle_neg`, `Logo`.
- Constats visuels V2 : en-tête vert avec « Nora » et logo, tuiles blanches avec images clip-art hétérogènes (SVG multicolores, base64, emojis dans les descriptions), bandeaux rouges `Color.Red` pour les modules non prêts, textes mêlant anglais et français.

## Contraintes techniques de mise en œuvre (à respecter dans toute proposition)
1. **Canal d'écriture** : Claude modifie la V3 en collant du **YAML d'écran** dans Studio (copier-coller via le presse-papiers). Un écran se remplace en bloc : on supprime l'ancien, on colle le nouveau (même nom → les `Navigate()` des autres écrans restent valides). Les noms de contrôles doivent être **uniques dans toute l'appli**.
2. **App.Formulas** (formules nommées et fonctions utilisateur UDF) : modifiable en collant le texte dans la barre de formule, **syntaxe FR** (`;` et `;;`). Idéal pour centraliser la palette, les icônes SVG et les fonctions qui génèrent les boutons.
3. **Boutons SVG animés** : contrôle `Image` avec `Image = "data:image/svg+xml;utf8," & EncodeUrl(svg)`. Dans un `<img>`, les animations **CSS @keyframes et SMIL** internes au SVG fonctionnent (entrée, boucle discrète), mais **pas `:hover` ni les événements** (le SVG ne reçoit pas la souris). Le survol se fait avec les propriétés du contrôle Image classique (`HoverFill`, `HoverBorderColor`, `PressedFill`, `RadiusTopLeft`…), ou en changeant l'image selon une variable. Un clic animé est possible : `OnSelect` pose une variable qui change le SVG (onde, coche), puis un `Timer` court déclenche la navigation. Chaque changement de chaîne SVG relance ses animations.
4. **Composants** : la création de composants passe par l'interface Studio, coûteuse ici ; préférer UDF + YAML.
5. **Polices** : celles de Power Apps (Segoe UI conseillée sur PC Windows). Dans les SVG, `font-family` dépend des polices du poste.
6. **Contrôles modernes** (Text@, Button@, TextInput@, ComboBox@…) et classiques coexistent. Studio propose une mise à jour des contrôles modernes (12 à 49 par écran).
7. **Délégation SharePoint** : limite 500/2000 lignes hors délégation ; HEL-ISE ~20 000 lignes.
8. Pas de changement des **listes SharePoint** sans accord d'Anand ; la V3 ne doit rien casser dans les données.
9. Format cible : PC 16:9 (1366×768 à 1920×1080), écran de conception actuel à vérifier dans le YAML (Width/Height des conteneurs).

## Format de chaque contribution
- Français, concret, preuves à l'appui : `fichier:ligne` ou nom de contrôle + propriété, mesure.
- Pas de généralités. Chaque proposition : identifiant `[P1]`…, priorité (P1 indispensable / P2 utile / P3 bonus), **critère d'acceptation vérifiable**, coût S/M/L, risque.
