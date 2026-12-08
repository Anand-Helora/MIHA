# T2 — Siège métier (intendance, SIPP, BIM/GED)

## 1. Votes

- fiabilité [P1] Import sûr — **POUR** : `StartsWith` écrase `…/0010-0019`.
- fiabilité [P2][P4] Création en masse, Heloise — **POUR SI** Anand confirme que ces écrans servent (Q1), sinon archivage.
- ux [P1] Contexte persistant — **POUR** : locaux puis extincteurs du même étage sans ressaisir.
- ux [P5] Recherche globale — **POUR SI** `Titre` est indexé : aucun avertissement de délégation. Remplace mon [P1].
- architecte [P2] Menu unique et relais — **POUR** : profondeur 2 au lieu de 4.
- contradicteur [P3] Garder les 7 menus — **CONTRE** : on garde 13 clics vers un extincteur.
- performance [P5] Extincteurs par étage — **POUR SI** le site seul les liste aussi (tournée SIPP par site).
- performance [P6] `IndiceLettre` — **POUR** : « BZ » au lieu de « AZ » fausse un indice.
- accessibilité [P1] — **POUR SI** le texte dit « En préparation » (aucune date promise).

## 2. Conflits à trancher

1. **Modules non prêts : retirés (ux [P3]) ou tuiles grises (design [P4]) ?** Une ligne non cliquable « En préparation : … » en bas du groupe, pilotée par `Modules`. *Critère* : 0 contrôle cliquable ou focalisable vers un module non prêt ; chaque groupe nomme ses modules à venir.
2. **Correctifs d'écriture ou refonte d'abord ?** Les correctifs, en étape 0. *Critère* : les tests de R1 passent sur un élément TEST avant le premier écran redessiné.
3. **Clic animé différé (design [P3]) ou double écriture (contradicteur [P6]) ?** Animation réservée à la navigation ; un bouton qui écrit se désactive à l'appui, sans `Timer`. *Critère* : double clic sur « Importer » → N lignes, pas 2N.

## 3. Liste révisée

**R1 — Écritures sûres** (P1 ; mes [P2][P3][P4], fiabilité [P1][P3][P5]). *Critère* : import `…/001` → 1 enregistrement ; échec de `Form4` → l'ancien indice reste « dernier » ; aucun « effectuée correctement » sans écriture réussie.

**R2 — Carte des modules** (P1 ; mon [P5] sans `Back()`, remplacé par le rail). Prêt = livré en V3.

| Groupe du rail | Prêt | En préparation |
|---|---|---|
| Locaux | Rechercher un local, Inventaire par étage, Documents du local | Demande de modification (Q1) |
| Sécurité incendie | Extincteurs, Plans d'évacuation (vue PRISME) | Hydrants, Centraux incendie |
| Entretien et technique | Constats (consultation), Encodage des locaux et sols | Saisie de constat, Parc machines, Maintenance, Environnement, Rapports |
| Documents et BIM | PRISME, Mise à jour des locaux (réservé BIM) | Création en masse (Q1), Export documentaire |
| Référentiels (ouvre SharePoint) | Éléments, Types d'éléments, Types de documents, Phases, Disciplines, Bibliothèque PRISME | — |
| Pilotage | hors rail tant que vide | Tableaux de bord, Facturation |

*Critère* : `Modules` = cette carte ; 0 libellé anglais.

**R3 — Trois parcours chronométrés** (P1). Clics depuis l'accueil, saisie non comptée.

| Parcours | V2 | Cible V3 |
|---|---|---|
| Fiche d'un local par son code (tous) | 11 | 2 + saisie : Rechercher → résultat |
| Extincteurs d'un site, périmés et ≤ 30 j en tête (SIPP) | 13 | 3 : Sécurité incendie → Extincteurs → site (2 si site en contexte) |
| Dernier indice d'un document d'un local (BIM/GED) | 11 | 2 depuis la fiche : Documents → document |

*Critère* : recette sur la V3 publiée.

**R4 — Constats avec photo** (P2, mon [P6]). *Critère* : constat avec photo en 3 clics depuis la fiche ; un échec garde la saisie.

## 4. Questions pour Anand

1. Heloise (5 écrans orphelins) et Création en masse servent-ils encore ? Si oui, une demande modifie-t-elle HEL-ISE tout de suite ou après approbation SIPP ?
2. TETRIS est-elle la liste de production, et qui peut importer ?
