# T22 — note de l'arbitre pour la table ronde 2 (10/12/2026, 04 h 30)

## F3 (point C à 3) : vérifié par lecture REST de « Liste des projets » (lecture seule, 04 h 28)
Hypothèse du financier confirmée : la liste réelle a des centimes, `rounds/T17/data` les a perdus.
Projets « Nature de ligne = Projet » qui remplissent C (règle d'avant T22) :
| ID | N° | Statut | SiteId | Budget | Estimation | Engagé | Facturé |
|---|---|---|---|---|---|---|---|
| 121 | 000121 | Exécution | 5 | 250000 | — | 6740.30 | 6740.31 |
| 211 | 000209 | Projet | 7 | 0 | 550000 | — | — |
| 251 | 000249 | Exécution | 5 | 250000 | — | 68456.17 | 75207.97 |
| 256 | 000254 | Idée | 5 | 0 | 500000 | — | — |
| 268 | 000266 | Idée | 46 | 0 | 5000 | — | — |
(+ 4 clôturés : 000009, 000190, 000232, 000242.) Les 3 de C01 sont 000121, 000209, 000249.
000121 : facturé dépasse engagé de 0,01 €. Avec `ProjEur` le motif s'écrirait « facturé 6 740 € > engagé 6 740 € ».

## Décisions de l'arbitre (à appliquer au tour 2)
1. Motifs A, B, C et ampleurs : montants au centime (`ProjEurExact`) dès que la valeur a des centimes (A ; B pour la File).
2. Jeux d'essai : ajouter le cas 000121 réel (6740.30 / 6740.31) ; point C de référence = 3 (A et B).
3. Vue ouverte depuis « Aller à » et depuis les listes : « Dates et suivi » (D5 de la direction ; B le fait déjà).
4. Lignes fictives du journal : on ne les réécrit pas (F12) ; retirer ce rappel des notes pour Anand.
5. Pas de valeur « Essai » ni d'exclusion codée : TEST et ses lignes 3 à 6 vont à la corbeille avant publication (arbitre).
6. Seuils et journal (D10, F2) : décision d'Anand, rien dans l'appli cette nuit ; l'arbitre le met en tête du rapport.
7. « Projet Par » contient le gestionnaire (docs/T13, T17) : afficher « qui doit agir » = plus tard (type partagé), sauf
   si A et B l'ajoutent au tour 3 sans toucher TProj (sinon : noté pour le lot suivant).
8. D12 : A prépare un repli sans la formule « points d'attention après enregistrement » (même écran, une seule propriété à
   recoller) au cas où Studio la refuse.
9. Régression F4 (B) : les baisses doivent rester listées quelque part (File ou point B) — B tranche et le dit dans TR2.
