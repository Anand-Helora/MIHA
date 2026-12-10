# T21 — Arbitrage avant le tour 3 (10/12, 01 h 45)

Lus : `AVIS_FINANCE_2.md` (tout concorde au recalcul ; F16 à F24), `AVIS_DIRECTION_2.md` (14 faites, D22 à D30),
`A/REVUE_DE_B.md`, `B/REVUE_DE_A.md`.

## Essai réel dans Studio (01 h 35) : App.Formulas du tour 2 collé
- Résultat **après corrections de l'arbitre : 0 erreur**, 54 avertissements (50 avant ; délégation).
- Erreurs trouvées et corrigées côté données, à intégrer par les tables :
  1. « Liste des projets » : schéma périmé dans l'appli (« Nature de ligne » et « Description » inconnus) → **source actualisée**
     par l'arbitre. Rien à changer dans le code.
  2. « Exports MIHA » : **deux colonnes affichées « Description »** (la description native de la bibliothèque,
     `_ExtendedDescription`, et `DescriptionDoc`). Studio refusait `x.Description`. L'arbitre a renommé l'affichage de
     `DescriptionDoc` en **« Description du justificatif »** (SharePoint, journalisé). Désormais : le motif court du
     justificatif = `'Description du justificatif'` ; `Description` = la description native (ne pas l'employer). **Table A :
     remplace `x.Description` par `x.'Description du justificatif'`** (lecture et spécification du flux de dépôt).
- Les sources « Journal des modifications des projets », « Exports MIHA », « Journal des exports » sont maintenant dans
  l'appli. Types, fonctions `Void`, fonctions sans paramètre : acceptés.

## Décisions pour le tour 3 (l'arbitre ; questions pour Anand demain)
1. **Une seule écriture par montant** (D25, F19) : un montant de projet en **euros entiers partout** (atlas compris) ; un
   agrégat en M€ ou k€, toujours avec n/N ; une seule fonction pour l'écart d'un projet (€ et %), employée par A et B.
2. **Marqueur au lieu de l'orange** (D23, F16, F23) : taux et jauge neutres ; à côté du nom de l'hôpital, la lettre du point
   et le nombre de projets (« A 1 », « B 5 ») ; rien pendant la lecture.
3. **Alléger** (D22, D24) : sous-titre court et identique sur les quatre écrans (date du suivi + couverture), détail au
   survol ou dans une seule ligne de méthode ; légende du tableau sur une ligne ; retirer les répétitions (« 62 sans budget »
   quand 57/119 le dit déjà) ; en mode point C ou D, pas de colonnes pleines de « non renseigné » / « non calculable ».
4. **Fraîcheur par portée** (F18) : `ProjMajTexte(t)` sur les projets affichés.
5. **Rapprochement journal / liste** (F17) : message nuancé par la date du suivi (« repris du fichier de contrôle le … »
   n'est pas une anomalie) ; question à Anand sur le canal d'entrée des montants.
6. **Contrôle d'export** (F20) : `ProjControle` ne compare que ce que le modèle de classeur v2 contient (le modèle reste tel
   quel, décision d'Anand).
7. **« non calculé »** en toutes lettres (pas « n.c. ») là où la place le permet ; « n. c. » toléré seulement dans une case de
   moins de 60 px, avec l'info-bulle « non calculé ».
8. **Même nom de portée** : « Total HELORA » partout (B remplace « Tous les hôpitaux ») ; « 9 hôpitaux et entités » partout.
9. D26 (intitulés lisibles : deux lignes plutôt que coupés à 30 caractères), D27 (la colonne du tableau suit le point ouvert) :
   à faire si la place le permet.
