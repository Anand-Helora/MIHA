# T21 — Arbitrage après le tour 1 et les avis des experts (10/12, 00 h 50)

Lus : `A/PROPOSITION.md`, `B/PROPOSITION.md`, `X/AVIS_FINANCE_1.md` (15 remarques, recalculs : tout concorde),
`X/AVIS_DIRECTION_1.md` (21 remarques). Les deux tables appliquent ces décisions au tour 2. Ce qui n'est pas tranché ici
reste au choix des tables, qui le règlent entre elles (revue croisée) et l'écrivent.

## Décisions (l'arbitre, en l'absence d'Anand ; chacune est une question pour Anand demain)
1. **File de travail visible par tous**, en lecture (D9, F10). Seules les actions d'écriture restent aux encodeurs. Une seule
   règle dans la barre de vues.
2. **Une seule barre de vues** : `barre_vues` de A, importée par B (B retire la sienne). Une seule table des hôpitaux :
   `ProjSites` de A (codes, noms, villes, bassins, ordre) ; B garde seulement ses positions de carte (`AtlPositions`, clé =
   code) et lit les noms dans `ProjSites`. `ProjFinDepassee`, `ProjFmProvisoire`, `gProjDroit` et les autres fonctions de A
   entrent au contrat : B les utilise au lieu de recalculer.
3. **Mots et formats uniques** (D7, F-formats) : une seule fonction de montant (A) pour tous les écrans ; « non renseigné »
   partout (jamais « vide ») ; mêmes libellés de colonnes partout : Budget TVAC, Estimation revue, Engagé, Facturé ; même
   arrondi (le total affiché doit être la somme exacte arrondie une fois, et une ligne de bassin ne doit pas contredire le
   total : afficher le même niveau de précision, ou dire « arrondi »).
4. **Ordre des phases** : l'ordre du cycle de vie partout (Faisabilité, Programmation, Projet, Exécution), comme les crans
   (D6). B s'aligne.
5. **Entité HEL** : libellé « HEL · hors bassin » (jamais « Groupe HELORA », réservé au total « Total HELORA ») (D5).
6. **Aucun seuil en dur** (D3, F6) : la couleur d'alerte d'un taux suit la règle paramétrée (`ProjRegle`), pas 100 % écrit
   dans le code ; un point d'attention non calculable s'affiche « non calculé » partout (pilotage, file, export), jamais 0.
7. **Hiérarchie du panneau Groupe** (D1) : points d'attention en tête, puis montants, puis phases compactes.
8. **Point d'attention ouvert** (D4, F4) : la liste montre le montant de sa règle (estimation et écart pour B, engagé et
   budget pour A, etc.), triée par ampleur, et le tableau de gauche montre chez qui (nombre par hôpital).
9. **Bases des taux** (F2) : chaque taux affiche sa base (« 57,5 % · 18,16 M€ engagés sur 31,58 M€ de budget, 41 projets »).
   **Écart net décomposé** (F3) : hausses, baisses, et estimations sans budget comparable (nombre et somme), sans jugement.
10. **Date du suivi** sur tous les écrans du module (D11), même texte (fonction de A).
11. **Export** : bouton seulement au Pilotage ce lot ; libellé honnête tant qu'aucun flux n'existe : « Exporter le classeur ·
    bientôt » ou équivalent, panneau qui dit en clair que l'export n'est pas encore installé, sans le mot « flux » (D13).
12. **Vue projet ouverte depuis le planning, l'atlas ou la file** : titre, fil d'Ariane et barre de vues disent l'écran
    d'origine, une seule ligne marquée (D12).
13. **Journal en ajout seul** (F1) : MIHA ne modifie ni ne supprime jamais une ligne du journal (déjà le cas) ; les droits
    SharePoint « ajout seul » pour les encodeurs sont une tâche pour Anand (écrite dans la proposition, pas faisable cette nuit).
14. **Saisie** (F5) : date du fichier de contrôle obligatoire quand la nature est « Contrôle budgétaire » ; la date « dernier
    suivi » affichée dit d'où elle vient (colonne « Suivi budgétaire au ») ; une mise à jour faite dans MIHA est datée par
    le journal (« dernière mise à jour dans MIHA le … »).
15. Relevés de Studio (fin de `CONSIGNE.md`) : `ProjLimiteLignes = 2000` ; types et fonctions `Void` acceptés.
