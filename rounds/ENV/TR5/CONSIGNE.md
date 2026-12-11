# ENV — TR5 « Tests d'utilisation par 4 personas » (nuit du 11 au 12/12/2026, plan accepté par Anand, étape N5)

But : faire essayer tout le module Environnement de MIHA (lecture seule des listes Melina) par 4 utilisateurs types, et noter
ce qui les gêne, les trompe, leur manque ou leur fait perdre du temps. Ce n'est pas une revue de code : on juge l'usage.

Règles : français, sans emoji ; rien d'inventé (chaque remarque cite l'écran et ce qu'on y voit, ou la ligne de code) ;
aucune écriture SharePoint ; aucun nom de personne ne doit apparaître dans l'appli ; les données sont des données de test
(fictives, un seul site renseigné : CHJ). Ne pas proposer de refonte graphique : MIHA garde son style ; proposer des
corrections ciblées (texte, lien, ordre, info manquante, contrôle de trop).

## Matériel
- Captures de l'aperçu Studio (thème sombre, 1456 x 819), dans `rounds/ENV/TR5/captures/` :
  01 tableau de bord · 02 coupe CHJ · 03 coupe avec volet de la BU A/N03 · 04 fiche BU A/N03 · 05 fiche du flux cytotoxiques ·
  06 points de dépôt (filtre B2 et autres) · 07 propositions du terrain · 08 qualité des données · 09 étage A/N04 ·
  10 types de déchets · 11 circuits logistiques · 12 historique Melina.
  Lire les images avec l'outil Read.
- Code des écrans (Power Fx en anglais, textes en français) : `rounds/ENV/CODE/env_tdb.py` (tableau de bord), `env_coupe.py`,
  `env_fiches.py` (fiche BU, fiche flux), `env_points.py`, `env_props.py`, `env_qualite.py`, `env_etage.py`, `env_types.py`,
  `env_circuits.py`, `env_histo.py`. Le code dit ce que fait chaque lien (OnSelect) et chaque filtre.
- Contexte : `rounds/ENV/DONNEES.md`, `rounds/ENV/TRAME_DECISION.md`, `rounds/ENV/TR3/DECISIONS_TR3.md`, `rounds/ENV/TR4/SYNTHESE.md`.
- Fait mesuré pendant le parcours : revenir au tableau de bord relit toutes les listes Melina (voile gris d'environ 20 à 25 s
  dans l'aperçu) ; les autres écrans s'ouvrent en 2 à 6 s.

## Parcours à faire (en lisant captures et code)
1. Ouvrir le module, lire le tableau de bord : que comprend-on en 10 secondes ? Que cherche-t-on et ne trouve-t-on pas ?
2. Trouver les BU qui ont du B2, puis les points qui reçoivent du B2 et d'autres flux ; aller jusqu'au local dans l'étage.
3. Suivre un flux (fiche du flux), son circuit, le trajet, le contrôle du trajet, l'historique Melina.
4. Traiter les écarts (qualité des données) : savoir quoi faire, et où le faire.
5. Les propositions du terrain : savoir lesquelles attendent, depuis quand, où décider.
6. Revenir en arrière, changer de chemin : le fil d'Ariane, « Retour à l'écran précédent », les liens « Ouvrir Melina ».

## Livrable : un fichier par persona `rounds/ENV/TR5/P_<persona>.md` (≤ 90 lignes)
- Qui je suis et ce que je viens chercher (3 lignes).
- Mon parcours, écran par écran : ce qui marche, ce qui gêne (avec capture n° et texte exact ou contrôle evX_…).
- Mes 5 gênes les plus fortes, classées (gravité : bloquant / gênant / détail), avec une correction précise et petite.
- Ce qui me manque vraiment (au plus 3), en disant si c'est faisable avec les listes actuelles (colonnes de DONNEES.md) ou non.
- Ce que je ne veux surtout pas qu'on change.
