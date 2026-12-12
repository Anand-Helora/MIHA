# Lot 1 de l'Environnement (navigation) : collage et essais en aperçu, 12/12/2026

Accord d'Anand au questionnaire de 09 h 11 : « Oui, le lot 1 seul ». Constats du rapport de tests traités : S01 (bloquant),
S02, S28, et la partie « carte » de S03. Reportés : le fil d'Ariane de S03, S04, et les points n° 10, B3, B4 des relectures.

## Code

- `rounds/ENV/CODE/env_tdb.py` : `vers_coupe`, `vers_etage`, recherche « Aller à » en métier Environnement
  (`aller_env`, `aller_texte`, `res_neuf`), carte du site (`site`) et carte « Environnement · points de dépôt » de la coupe
  des Locaux (`coupe_locaux`).
- `env_fiches.py`, `env_coupe.py`, `env_etage.py`, `env_circuits.py` (S28), `rounds/T25/CODE/t25_assemble.py`.
- Relectures : `RELECTURE_LOT1.md` (12 points, 10 corrigés), `RELECTURE_LOT1_BIS.md` (verdict « collable », B1, B2, B5, B6
  corrigés ; B3 et B4 notés).
- Générateur : « Résultat : OK », verif_studio OK. 14 écrans changent : les 11 écrans Environnement, Scr_Site, Scr_Coupe,
  Scr_Pole. App.Formulas inchangé.

## Écart trouvé au collage, corrigé

Studio refuse `Navigate` dans le OnVisible de Scr_EnvEtage : « La fonction Naviguer ne peut pas être utilisée ici, car elle
conduit systématiquement à quitter cet écran. » (erreur de formule, alors que l'appel était sous condition). Il servait au cas
« étage absent de Helora - Business Units » (relecture n° 5). Correction : l'écran ne repart plus vers la coupe ; il se vide
(liste des locaux, compteurs, local choisi), affiche le message « L'étage … n'est pas dans Helora - Business Units : pas de
vue environnement pour cet étage. La coupe du site reste accessible par le fil d'Ariane. », la liste dit « Pas de vue
environnement : cet étage n'est pas dans Helora - Business Units. », et le fil « Coupe · site » reste juste (site tiré du code
tapé). 12 opérations sur Scr_EnvEtage, rejouées hors ligne (résultat identique au YAML généré), puis écran remplacé.

Incident sans suite : un premier collage de Scr_EnvEtage a trouvé le presse-papiers vide (« Le Presse-papiers ne contient
aucun code YAML à coller ») ; le contenu a été recopié et vérifié avant chaque collage suivant.

## Dans Studio

Pour chaque écran : code copié depuis Studio, opérations par propriété appliquées dans le navigateur (aucun écart), contrôle
du presse-papiers, ancien écran supprimé, nouvel écran collé, Formules revenu à « Aucune erreur détectée ».
Ordre : Scr_Coupe, Scr_Site, Scr_Pole, Scr_EnvQualite, Scr_EnvTdb, Scr_EnvCoupe, Scr_EnvEtage, Scr_EnvFicheBU,
Scr_EnvFicheFlux, Scr_EnvTypes, Scr_EnvPoints, Scr_EnvHisto, Scr_EnvCircuits, Scr_EnvProps.
Vérificateur après « Revérifier tout » : 0 erreur de formule, Performances (10), comme avant le lot.
Enregistré vers 10 h 47 (état intermédiaire) et vers 11 h 15 (lot complet). **Pas de publication.**

## Essais en aperçu (vers 11 h 15 à 11 h 25, aucune écriture)

| N° | Parcours | Attendu | Résultat | Capture |
|----|----------|---------|----------|---------|
| 1 | Garde, Environnement, Pôle hospitalier, carte Jolimont | coupe environnement du site | « Coupe de Jolimont (CHJ) · vue environnement » | L1_01 |
| 2 | Depuis la coupe CHJ, recherche « CHJ/A/N04/057 » | étage environnement, local présélectionné | Étage CHJ/A/N04, local 057 choisi (2 flux) | L1_02 |
| 3 | Depuis l'étage, recherche « KEN/A/N05 » (absent de Business Units) | message, pas de faux contenu | écran vidé, message, fil « Coupe · KEN » | L1_03 |
| 4 | Clic sur « Coupe · KEN » du fil | coupe environnement de Kennedy | Kennedy, case A/N05 absente de la coupe, message effacé | L1_04 |
| 5 | Depuis la coupe KEN, recherche « B/N02 » | étage environnement | Étage KEN/B/N02, 29 locaux relus | L1_05 |
| 6 | Recherche « cuisine » | liste de résultats du site | 5 résultats à KEN | L1_06 |
| 7 | Clic sur « Cuisine · bloc C · N01 » | étage environnement | Étage KEN/C/N01 (premier local choisi, voir remarque) | L1_07 |
| 8 | Locaux : Jolimont, case A/N04, rail Environnement, « Rester sur CHJ/A/N04 » | carte « Environnement · points de dépôt » | carte prête (n'est plus « en préparation ») | L1_08 |
| 9 | Clic sur cette carte | étage environnement de la BU | Étage CHJ/A/N04 | L1_09 |
| 10 | « Ouvrir l'étage dans Locaux » | étage des Locaux | Bloc A · N04, 200 locaux | L1_10 |
| 11 | En métier Locaux, recherche « CHJ/A/N04/057 » | comportement inchangé | fiche du local 057 | L1_11 |
| 12 | Environnement, Pôle hospitalier (choix du site), recherche « CHN » | coupe environnement | « Coupe de Nivelles (CHN) · vue environnement » | L1_12 |

Remarques :
- Essai 7 : un résultat de l'index ouvre l'étage sans présélectionner le local (le code passé est vide). Amélioration possible
  plus tard : passer le local quand le résultat n'en compte qu'un.
- Une recherche partielle « N04/057 » depuis la coupe KEN répond « Rien trouvé … à KEN » : la recherche porte sur le site
  affiché, comme dans les Locaux.
- Toujours reportés : n° 10 (libellé du Narrateur), fil d'Ariane de S03, S04, B3 (codes en double CHA, CHT dans gNav),
  B4 (le message de redirection reste si l'on quitte l'écran autrement que par le fil).
