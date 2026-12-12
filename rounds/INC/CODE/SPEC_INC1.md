# INC-1 — Codage du module Sécurité incendie dans MIHA : couche Extincteurs (12/12/2026, 23 h 45)

Demande d'Anand (23 h 28) : « tu peux coder », après ses réponses N.1 à N.4 (`rounds/DECISIONS.md`, section N).
Méthode habituelle : deux tables codent en parallèle (A et B, partage ci-dessous), revue croisée, arbitrage du coordinateur,
relecture indépendante, puis collage dans Studio par le coordinateur. **Pas de publication.**

## 1. Ce que l'on code (lot INC-1)
La couche **Extincteurs** de bout en bout, en **lecture seule** (décision M.1 : aucune écriture, aucun Patch, aucun formulaire).
Cible visuelle et textes : proposition 5 de la maquette, `maquette/inc/project/P5_*.dc.html`, captures
`rounds/INC/TR4/captures_P5/P5_*.png`, arbitrage `rounds/INC/TR4/DECISIONS_TR4.md` (décisions 1 à 14 et contrôle), notes du canevas
dans `maquette/inc/gen_inc5.py` (fin du fichier). Les écrans de l'appli priment sur la maquette pour le cadre (rail, en-tête, fil
d'Ariane, bandes, palettes gPal, boutons, survol translucide) : on reprend les briques existantes.

| Écran | Rôle | Planches de référence |
|---|---|---|
| Menu (App.Formulas, MenuMetiers) | « Sécurité incendie » prête (Pret: true), icône flamme, Desc à jour | P5_Accueil (emblème) |
| Scr_IncAccueil (nouveau) | 4 tuiles : Extincteurs (active), Plans d'évacuation (« lot suivant », sans lien), Hydrants (« aucune donnée réelle »), Détection (« section à venir ») ; bande Locaux (RF, produits dangereux, RX) ; états lu, lecture, non lu | P5_Accueil, P5_AccueilNonLu |
| Scr_Pole, Scr_Site (existants, partagés) | métier « incendie » : texte du métier, ligne d'état de chaque pôle et de chaque site (« État inconnu · aucune fiche lue », « 296 fiches d'extincteurs, toutes à CHJ », non lus), « 1 site sur 103 » ; site choisi → Scr_IncCoupe | P5_Pole, P5_PoleNonLu, P5_Site, P5_SiteNonLu |
| Scr_IncCoupe (nouveau) | coupe du site : cases ?, X, V et nombre de disparus, façades nues « état inconnu », étage choisi, filtres, panneau de l'étage, tournée | P5_Coupe, P5_CoupeClair |
| Scr_IncEtage (nouveau) | locaux de l'étage (HEL-ISE) avec extincteurs, degré RF, produits dangereux, RX ; extincteurs du local ; fiche d'un extincteur ; « Consulter dans SharePoint (hors MIHA) » (Launch) | P5_Etage, P5_EtageFiche |
| Scr_IncTournee (nouveau) | feuille de tournée à imprimer (Print, 1366 × 768, comme Scr_HistA4), portées étage / bloc à vérifier / bloc toutes, pages | P5_Tournee |

**Hors lot** (dire « lot suivant » à l'écran, sans lien) : plans d'évacuation (liste des PDF), hydrants, détection. Rien sur le scan (N.1).

## 2. Données (lecture seule)
- **Helora - Extincteurs** : colonnes et noms internes dans `rounds/INC/CODE/COLONNES_EXTINCTEURS.md`. 296 fiches, toutes à CHJ.
  À ajouter comme source de données dans Studio par le coordinateur (nom de la source : `'Helora - Extincteurs'`).
  Lecture complète (296 < 2 000) dans une collection **une fois par visite du module**, jamais par contrôle.
- Chiffres attendus (contrôle de vos essais) : `rounds/INC/DONNEES.md`, `rounds/INC/DONNEES_MAQUETTE.md`, JSON de `rounds/INC/maquette/`.
  296 = 22 disparus + 150 Nok (121 expirés + 29 autre motif) + 124 Ok ; fiche d'essai CHJ/A/08/09/EXTIN03 (comptée, toujours nommée).
- Locaux, blocs, étages, Business Units, HEL-ISE (degré RF, produits dangereux, RX) : **comme les écrans existants les lisent**
  (Scr_Coupe, Scr_Etage, et l'Environnement : `rounds/ENV/CODE/env_coupe.py`, `env_etage.py`). Ne pas inventer un autre chemin.

## 3. Contrat entre les tables (noms imposés, pour coder en parallèle)
- Collection **`colIncExt`** (une ligne par fiche, colonnes typées) : `Id` (Number), `Code` (Text, Title), `BuId` (Number),
  `Bu` (Text, titre de la BU), `Bloc` (Text), `Etage` (Text, code d'étage comme dans l'appli), `Local` (Number), `Type`, `Souscat`,
  `Statut`, `Expire`, `Etat`, `Benor`, `Cartouche` (Text), `Commentaire` (Text), `Cree`, `Modifie` (DateTime),
  `Nature` (Text : "?" disparu, "X" Nok, "V" Ok), `Motif` (Text : "disparu", "expiré", "expiré, percuté", "Benor illisible"… ;
  « Ok » pour Ok), `MotifEncode` (Text : libellé encodé complet, « Nok · expiré »… pour la feuille), `Essai` (Boolean).
- Variable **`gInc`** (enregistrement, type `TInc` déclaré dans App.Formulas) : `Etat` ("lecture" | "lu" | "erreur"),
  `Lu` (DateTime), `Filtre` ("tout" | "dis" | "exp" | "autre" | "ok" | "modif"), `Bloc`, `Etage` (Text, étage choisi),
  `Local` (Number), `Fiche` (Number, Id de la fiche ouverte), `Portee` ("etage" | "bloc" | "toutes"), `Page` (Number).
- Fonctions (App.Formulas, table A) : `IncCharger(): Void` (lit la liste, remplit colIncExt, pose gInc.Etat et gInc.Lu ; IfError →
  « erreur », jamais un faux « aucune fiche ») ; `IncSym(k: Text; coul: Text; t: Number): Text` (data URI SVG du ?, X, V, trait
  2,4 sur 24, comme `maquette/inc/gen_inc4.py` SYM) ; `IncPicto(cle: Text; sombre: Boolean): Text` (4 icônes animées, une seule
  fois : `maquette/inc/icones/PictosInc.fr.pfx`, régénéré par le coordinateur avec `anime.TOURS = 1`) ; `IncNature`, `IncMotif` si
  utiles ; résumés par étage pour la coupe et le panneau.
- Navigation : Scr_Pole et Scr_Site existants, `gNav.Metier = "incendie"` ; site choisi → `Navigate(Scr_IncCoupe)` ;
  case de la coupe → `Scr_IncEtage` ; boutons de tournée → `Scr_IncTournee` ; fil d'Ariane « Sécurité incendie › Extincteurs ›
  pôle › site › étage » (Sécurité incendie → Scr_IncAccueil ; Extincteurs → Scr_Pole).

## 4. Partage
- **Table A** (`rounds/INC/CODE/A/`) : App.Formulas (MenuMetiers, icône flamme dans la table d'icônes, TInc, IncCharger,
  IncSym, IncPicto, résumés), modifications de **Scr_Pole** et **Scr_Site** pour le métier incendie, écran **Scr_IncCoupe**.
- **Table B** (`rounds/INC/CODE/B/`) : écrans **Scr_IncAccueil**, **Scr_IncEtage**, **Scr_IncTournee**.
- Chacune écrit un générateur Python (modèle : `rounds/ENV/CODE/env_*.py` et leurs briques `tools/miha.py`) qui produit le YAML
  dans `rounds/INC/CODE/<A|B>/sortie/`, et une note `PATCH.md` disant exactement ce qu'il faut changer hors de son dossier
  (ex. `tools/miha.py`, `rounds/T25/CODE/t25_assemble.py`) : le coordinateur l'applique. **N'écrire que dans votre dossier.**
- La table B s'appuie sur le contrat (§3) sans attendre A ; si elle a besoin d'une fonction de plus, elle la décrit dans PATCH.md.

## 5. Règles (non négociables)
- Français, sans emoji ; rien d'inventé ; jamais « 0 » pour un vide ; vocabulaire de `DECISIONS_TR4.md` (disparu, en défaut,
  Ok, à vérifier, état inconnu, non lus ; « Nok » seulement comme valeur encodée ; jamais « conforme », « à jour », « état actuel »,
  « à traiter », « rien à vérifier »).
- Lecture seule (M.1). Aucune écriture SharePoint, aucun Patch, Remove, SubmitForm.
- Tailles (N.3) : Size 10 et 11 pour le corps, 15, 18, 21 pour les titres, **jamais sous 9**. Icônes 16, 20, 32, 48.
- Animation (N.4) : une seule fois.
- Leçons de Studio `rounds/T23/CONSIGNE.md` (1 à 14), règles de `rounds/T25/CONSIGNE.md` ; syntaxe des écrans YAML comme les
  écrans existants (`rounds/T25/app_genere/screens/*.yaml`, séparateur `,` dans le YAML, App.Formulas en `.fr.pfx` avec `;`).
- Budget : 300 points par écran (DECISIONS_TR3 l.31) ; une source lourde par écran ; zones cliquables avec TabIndex,
  AccessibleLabel, survol et appui translucides (miha.SURVOL, miha.APPUI) ; thème sombre et clair par gPal.
- Interdits : navigateur, SharePoint, Power Apps, publication, git. Profils ECC (`/home/claude/ecc/repo/agents/`) : grilles de lecture.

## 6. Essais attendus de chaque table (dans votre dossier)
- Le générateur tourne sans erreur ; `python3 tools/verif_studio.py <votre sortie>` passe ; le contrôleur
  `rounds/T25/CODE/controle_complet.py` (sur une copie de `rounds/T25/app_genere` augmentée de vos écrans) ne signale rien de neuf.
- Un tableau des chiffres que chaque écran affichera sur les données réelles, recalculé par script depuis les JSON, égal à la P5.
- `COMPTE_RENDU.md` (60 lignes au plus) : ce qui est fait, ce qui reste, ce qui n'est pas vérifié, le budget estimé par écran.
