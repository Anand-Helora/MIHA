# T22 — journal des essais d'utilisation (arbitre : Claude), nuit du 9 au 10/12/2026

Appli : MIHA, aperçu Studio (lecture et écriture réelles) sur la version enregistrée de 03 h 18 + corrections ci-dessous.
Projet d'essai : « Liste des projets » ID 281, n° TEST, CHJ, Faisabilité (créé 03 h 21, `docs/T12_journal_sharepoint.md`).
Captures : `captures/Cnn_*.jpg` (1536 × 777). Les écritures ne portent que sur TEST.

## Défauts trouvés par l'arbitre avant les personas (corrigés à la source et dans Studio)
| # | Écran | Constat | Correction |
|---|---|---|---|
| 1 | Pilotage | Un clic sur une ligne d'hôpital ne faisait rien : les étiquettes de la ligne étaient au-dessus du rectangle cliquable | `prj_btnTab` mis au premier plan (Studio : Réorganiser) ; `miha_t21.premier_plan` le fait à la génération |
| 2 | Mise à jour | Toute saisie de montant : « Erreur : le premier argument de Char doit être entre 1 et 255 » (Char(8239)) | `UniChar(8239)` ; l'interpréteur d'essai refuse désormais Char > 255 |

## Parcours et constats (captures)
- C01 Pilotage, Total HELORA : lisible, 119 projets, points A–D, montants n/N.
- C02 Atlas, Total HELORA : carte, bulles, liste à droite.
- C03 Pilotage, Jolimont (après correction 1) : liste par phase, budget décroissant.
- C04 Vue projet TEST : « non renseigné » partout, onglets Journal / Justificatifs / Dates et suivi, boutons Mettre à jour /
  Déposer un justificatif.
- C05 Mise à jour, vide : la nature, la date d'événement et le motif sont requis ; message « Aucun changement ».
- C06 Erreur Char (défaut 2, avant correction).
- C07 Saisies fausses (après correction) : « abc » et « -5 » → « Budget TVAC illisible », « Estimation revue TVAC illisible » ;
  31/02/2026 refusé (rangé dans « date de l'événement (jj/mm/aaaa) » à compléter). Constat : un montant négatif est dit
  « illisible » (le mot ne dit pas pourquoi).
- C08 Saisies justes : « 2 changements · 2 lignes de journal · Prêt à enregistrer. À savoir : budget de référence modifié :
  les points A et B de ce projet seront recalculés. »
- C09 Après « Enregistrer » (≈ 40 s d'attente, Studio occupé pendant la relecture) : vue projet, journal 2 lignes, message
  vert ; Total HELORA passe à 38,63 M€ 58/120. Estimation 1 234,56 affichée 1 235 € (euros entiers, décision D).
  SharePoint : 281 modifié ; journal ID 3 et 4 (valeurs brutes « 150000 », « 1234.56 » alors que les lignes fictives
  1 et 2 sont écrites « 210 000 € » : format du journal à unifier).
- C10 Phase + dates dans la même mise à jour : refus « la nature Changement de phase ne couvre que la phase » (libellé
  « À compléter » pour une contradiction). Constat : la touche Tab depuis Motif remonte au Budget TVAC (ordre de tabulation).
- C11 Nature « Dates du projet », Début 01/01/2027, Fin 31/12/2026 : **accepté** (« Prêt à enregistrer ») — fin avant le
  début n'est pas contrôlée. Enregistré sur TEST pour voir l'effet sur Planning et File.
- C12 Planning, Jolimont : TEST (début 01/01/2027, fin 31/12/2026) rangé « Fin d'ici au 31/12/2026 », barre dessinée de
  T4 2026 à fin 2026 alors que le début est après la fin : aucune alerte. Groupe « Fin en T2 2024 · 1 projet » affiché sans
  ligne visible sous l'en-tête (à vérifier : projet hors horizon ?). 21 projets sans dates « comptés, jamais dessinés ».
- C13 File de travail, Jolimont : onglets Budget à encoder 12, Aucun suivi 8, Écarts 6, A 0, C 0, Sans dates 21, FM
  provisoire 10, Tous 26. Constat : dans la barre Pilotage / Atlas / Planning / File de travail, l'onglet actif « File de
  travail » est **vide** (libellé invisible). C ne signale pas les dates incohérentes de TEST.
- C14 Paramètres, thème clair : 10 réglages, 4 groupes, « Qui, où, quand » ; texte « Utilisé par » à jour.
- C15 Pilotage, thème clair, Jolimont : lisible. Recherche « CHN reva » : un service de Locaux (la recherche de l'en-tête
  est celle de Locaux).
- C16 Recherche « 000151 » (n° de projet) : « Rien trouvé dans les services » — **la recherche ne trouve pas les projets** ;
  l'aide « Entrée : chercher … » chevauche la barre d'onglets.
- Lenteurs : après « Enregistrer », après « Relire » et en arrivant sur Planning / File / Pilotage depuis Paramètres, le
  navigateur est occupé 20 à 60 s (aperçu Studio ; à mesurer dans l'appli publiée). Le collage de la File dans Studio a
  pris 9 min (galerie ForAll/Sequence/Index sur colProj).
