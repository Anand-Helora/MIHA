# N6 · Écrans à coller dans Studio (corrections TR6-A et TR6-B), état au 12/12/2026, 00 h 45

Pourquoi ce fichier : la liaison avec Chrome (Studio) s'est coupée vers 00 h 12. Les corrections de N6 sont codées, générées et
poussées sur GitHub, mais pas encore dans Studio. La version enregistrée dans Studio est celle de 23 h 45 (N1 Circuits, N2 Types,
N3 Historique), vérifiée : vérificateur 0/0/0/9/0, aperçu de chaque nouvel écran fait. Elle peut être publiée telle quelle.

## Les 11 écrans à remplacer (rounds/T25/app_genere/screens, identiques à rounds/ENV/CODE/sortie)
| Écran | sha256 (16) | Contrôles de 1er niveau |
|---|---|---|
| Scr_EnvTdb | 996ede557f45bf1a | 112 |
| Scr_EnvCoupe | d1d0ad5205be25fd | 77 |
| Scr_EnvFicheBU | 6e5555a52e121fc6 | 97 |
| Scr_EnvFicheFlux | 2ab8ea8f3fa6d542 | 91 |
| Scr_EnvPoints | e46afb3e5e38eab8 | 77 |
| Scr_EnvProps | 3b9a8f8455ed3b31 | 83 |
| Scr_EnvQualite | 56e86ccd77cc1f6e | 72 |
| Scr_EnvEtage | 0a5582664e6adc2c | 81 |
| Scr_EnvTypes | f540d8126246adcd | 84 |
| Scr_EnvCircuits | 03ad188a209ba0ce | 90 |
| Scr_EnvHisto | dbb6cc0f6c184588 | 83 |

## Façon de faire (celle de la nuit)
1. Arborescence filtrée sur « Scr_Env ». Pour chaque écran : clic droit sur l'écran, Supprimer, puis coller le YAML du fichier
   (sélection d'un écran voisin, Ctrl+V ; environ 55 s). Les erreurs de formule passagères pendant les remplacements disparaissent
   quand tous les écrans sont collés (références croisées : gEnvLocVoulu, gEnvCirc, CircId, Autre).
2. « Revérifier tout » : attendu 0 / 0 / 0 / 9 / 0. Puis Ctrl+S.
3. Aperçu, points à voir (synthèses A et B, fin de fichier) : retour au tableau de bord sans voile gris avant 15 min ; « relire › »
   dans le bandeau ; codes d'étage dans les cases de la coupe ; BU gardée au retour sur la coupe ; puce B2 orange partout ; lien
   « 3 affectations » du tableau de bord vers Circuits ; Qualité « 12 (dont 3 de classe B2) », B2 en tête ; ligne « Existe = Non »
   vers l'étage A/N04, local /057 choisi ; étage « 33 locaux existants » ; textes AGW « résumé, à relire » ; Retour en Back() sur
   Points, Propositions, Qualité ; liens « Ouvrir Melina ».
4. Ne pas publier : Anand publie.

## Relecture
Relecture indépendante des formules (sans Studio) : rounds/ENV/TR6/RELECTURE_N6.md, aucune erreur bloquante ni probable. Suites données
(00 h 55) : C1 (contrôle du circuit de la fiche BU comparé par ID), C2 (accord « rattachée »), docstring de la coupe, arguments
AccessibleLabel morts retirés des Label (Studio les refuse ; Text et Tooltip lus). E3 gardé tel quel : la liste où corriger est donnée
par « À vérifier dans … » sous le titre, pour ne pas la répéter deux fois.
