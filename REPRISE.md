# REPRISE — Appli MIHA (Helora), état au 10/12/2026 09 h 30

À lire en premier par toute nouvelle conversation. Français, sans emoji, rien d'inventé.

## 1. L'appli
- **MIHA** (Management de l'Information Héloise Augmenté), appli canevas Power Apps d'Anand Reckem (BIM Support, Helora).
  Environnement Helora.be (default) `Default-c05b1ea9-1362-43c8-b571-dd0326f7914a`, app-id `8f3705c5-5d9d-4b9c-909c-e1e930d3e29c`.
  Données : SharePoint `https://helorabe.sharepoint.com/sites/masterplan` (HEL-ISE = inventaire des locaux, 57 626 fiches ;
  « Helora - Business Units » = 402 étages avec les totaux MIHA_* écrits chaque nuit par le flux d'Anand ; « Liste des projets »,
  « MIHA - Journal des locaux », « MIHA - Index de recherche », « MIHA - Paramètres », etc.).
- **Publié** : 10/12/2026 06:51 (module Projets, lot T22) puis **09:21:27** (tableau de bord des locaux, T23 phase 1 + T24).
- Écrans clés : Scr_Garde (accueil), Scr_Pole (choix du pôle, tuile « Tableau de bord des locaux »), Scr_LocauxTB (tableau
  de bord), Scr_Coupe (coupe d'un site, bouton « Tableau de bord » de retour), Scr_Etage, écrans Projets (Scr_Projets,
  Scr_ProjMaj, Scr_ProjPlanning, Scr_ProjAtlas, Scr_ProjFile, Scr_ProjParam).

## 2. Règles d'Anand toujours en vigueur
- Tout en français, sans emoji, sans remplissage ; **rien d'inventé** (chiffres réels ou « non renseigné ») ; jamais « 0 » pour un
  vide ; couverture n/N ; « Lot » jamais affiché.
- **Aucune écriture dans HEL-ISE** sans demande explicite d'Anand (exceptions faites : vidages des 382 fiches CON, 10/12 08 h 40 et 09 h 50).
- **Ne rien modifier dans les fichiers Excel.** La **V2 reste intacte.** On ne change ni le graphisme ni le rendu sauf demande.
- SharePoint : minimal, réversible, consigné dans `docs/T12_journal_sharepoint.md` (avec retour arrière). Essais d'écriture
  seulement sur des éléments de test, remis en état et consignés.
- Ne pas republier le code de l'appli comme artefact. Ne jamais cliquer « Publier » par erreur dans Studio.

## 3. Où est quoi dans ce dépôt
- `rounds/PLAN_NUIT.md` : journal de la nuit du 9 au 10/12 (tout ce qui a été fait, dans l'ordre).
- `rounds/DECISIONS.md` : décisions d'Anand (sections A à J ; J = 10/12 matin).
- `rounds/A_FAIRE/PLUS_TARD.md` : notes d'Anand à traiter plus tard (ex. panneau « Influences externes » coupé, avec capture).
- `docs/T12_journal_sharepoint.md` : toutes les écritures SharePoint, avec retour arrière. `docs/sauvegardes/` : sauvegardes.
- Module Projets : générateur `tools/miha_t21.py` (sortie `v10/`), règles T21/T22 dans `rounds/T21/`, `rounds/T22/`.
- Tableau de bord des locaux : générateurs `rounds/T23/A/t23_a.py` (fonctions Loc*), `rounds/T23/B/t23_b.py` (écran),
  `rounds/T23/C/t23_c.py` (assemblage, sortie `rounds/T23/C/sortie/`), `tools/t23_phase1.py` (phase 1 + correctifs Studio,
  sortie **`rounds/T23/F1/`** = ce qui est collé dans Studio). Essais : `rounds/T23/A/essai_t23a.py`,
  `rounds/T23/B/controle_t23b.py`, `rounds/T23/C/essai_t23.py --autotest`, `tools/verif_studio.py rounds/T23/F1`.
- Essais d'usage et tables rondes T24 : `rounds/T24/` (3 profils, TR1, TR2 = 12 changements appliqués ; §5 « plus tard » et
  §6 questions), enquête Constantinople `rounds/T24/ENQUETE_CON_382.md`.
- **Leçons de Studio** (obligatoires) : `rounds/T23/CONSIGNE.md` (1 à 14).

## 4. Méthode de travail avec Studio (navigateur Chrome d'Anand, Claude in Chrome)
- Écrans collés en YAML : sélectionner un écran dans l'arborescence, écrire le YAML dans le presse-papiers (JavaScript), Ctrl+V.
  Un écran du même nom doit d'abord être supprimé (clic droit, Supprimer). App.Formulas : App, propriété Formulas, barre de
  formule, Ctrl+A, Ctrl+V, clic sur le canevas. Studio en français : `;` entre arguments, `;;` pour enchaîner.
- Transfert vers la page : gzip + base64 par morceaux de 10 000 caractères ; différences ligne à ligne avec `tools/patch_ops.py`.
- Vérifier : vérificateur (Revérifier tout, 0 erreur attendue, 65 avertissements connus) ; aperçu (Échap pour sortir, jamais F5) ;
  collection `colErreurs` (App.OnError) dans le panneau Variables pour les erreurs d'exécution ; contrôle par l'API REST
  SharePoint (onglet SharePoint, `/_api/contextinfo` pour le jeton).
- Enregistrer (Ctrl+S) au moins une fois par heure ; publier seulement à la fin d'une étape, sur décision.

## 5. Questions ouvertes pour Anand
1. (Tranché 09 h 47 : personnes, lits et fauteuils des 382 fiches de Constantinople vidés dans HEL-ISE, journal T12.) Voir DECISIONS K.
2. Après le calcul de la nuit du 10 au 11/12, garder ou retirer le constat de Constantinople dans « Données à vérifier » ?
3. m² et nombre de locaux par service calculés par le flux de nuit ?
4. Export Excel des listes de locaux, historique quotidien, contrôle du flux et bouton « Recalculer », qui corrige une fiche.
5. Fiches « test » de CHJ/A/N00 : passer en « Existe = Non » à la fin (décision prise, à faire quand Anand le dira).

## 6. Plus tard (déjà décidé ou demandé)
- Retour au tableau depuis l'écran de l'étage ; entrée « Tableau de bord » dans le menu latéral (phase 2, 14 écrans).
- Tailles de texte minimum 11 (charte §C.3). Essai d'impression dans les deux thèmes.
- Module Projets : « Projet Par » = gestionnaire du projet (décision d'Anand du 10/12).
- Panneau « Influences externes » : titre et valeurs coupés (`rounds/A_FAIRE/`).
- Onglet Services lent (~1 min dans Studio) : mesurer dans le lecteur publié avant d'optimiser.
