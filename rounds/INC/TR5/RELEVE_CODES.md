# Helora - Extincteurs : relevé des codes (API REST, lecture seule, 13/12/2026 vers 19 h 55)

Liste f7975f2d-b746-458d-a97a-7976e8e370ba, 296 fiches. Créées toutes par RECKEM Anand ; dernière modification : RECKEM Anand (295),
BONILLA-CRUZ Juan (1).

## Forme du code (Titre)
- 5 segments `Site/Bloc/Étage/Local/EXTINnn` pour les 296 fiches ; numéro `EXTIN` + 2 chiffres pour les 296.
- Étage : `N00`..`N08` -> `00`..`08` ; `S-1`..`S-3` -> `-1`..`-3` (comptes : 00:58, 01:33, 02:21, 03:25, 04:7, 05:8, 06:6, 07:9,
  08:5, -1:65, -2:37, -3:20). Écart : 2 fiches codées `-1` dont la BU est `CHJ/CH/N03` (CHJ/Ch/-1/08/EXTIN02, CHJ/Ch/-1/12/EXTIN01).
- Local : 2 chiffres (258 fiches) ou 3 chiffres (38) ; le segment vaut toujours la colonne Local (aucun écart).
- Bloc : le code garde une autre graphie que la BU pour 4 blocs : `Ad.G` (BU `AdG`, 14), `Ch` (`CH`, 13), `Cu` (`CU`, 18), `Ec` (`EC`, 14).
  Autres blocs identiques : A 68, B 52, C 37, CR 9, D 21, E 24, EBT 26.
- Fiches par local : 1 (182 locaux), 2 (47), 3 (2), 4 (2), 6 (1).

## Dates (colonnes Texte)
- Date installation, Date de péremption, Date dernier contrôle : 885 cases vides sur 888 ; 3 remplies, formats `999` et `9999`
  (valeurs d'essai de la fiche CHJ/A/08/09/EXTIN03 : « 123 », « 2028 », « 1950 »).

## Numéro EXTIN : suit l'étage, pas le local (vérifié sur les 296 fiches, 13/12 vers 20 h 40)
- 64 étages (site/bloc/étage) : 56 numérotés de 01 à n sans doublon ni trou ; 6 avec un numéro porté deux fois (dans deux locaux
  différents) : CHJ/A/01 (02), CHJ/A/03 (06), CHJ/C/00 (05), CHJ/C/01 (01), CHJ/EBT/00 (01), CHJ/Ec/00 (04, 05, 06) ; 3 avec un trou :
  CHJ/A/04 (03), CHJ/C/00 (06), CHJ/EBT/-3 (01 à 08).
- 234 locaux : 65 seulement commencent à EXTIN01 ; aucun numéro porté deux fois dans un même local (les codes complets sont uniques).
- Conséquence : « numéro suivant du local » donnerait des numéros déjà portés sur l'étage ; « numéro suivant de l'étage » (plus grand + 1)
  suit la pratique de 56 étages sur 64. Question pour Anand.
