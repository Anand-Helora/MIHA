# ALLEG — complexité estimée par le vérificateur de Studio (relevé du 19/12/2026, 08 h 50)

Seuil recommandé : 300. Valeurs lues dans Studio (Performances > Trop de contrôles sur un écran > détail).

| Écran | Avant |
|---|---|
| Scr_LocauxTB | 842 |
| Scr_Projets | 763 |
| Scr_ProjPlanning | 480 |
| Scr_ProjParam | 447 |
| Scr_Coupe | 445 |
| Scr_ProjFile | 405 |
| Scr_Etage | 395 |
| Scr_Historique | 358 |
| Scr_ProjAtlas | 344 |
| Scr_EnvCoupe | 337 |

Le barème n'est pas un simple nombre de contrôles (Scr_ProjMaj, 175 contrôles, n'est pas signalé ; Scr_EnvCoupe,
103 contrôles, l'est) : il pèse surtout les galeries et les formules de leurs modèles. On mesure donc dans Studio après
chaque étape.

Étape 1 (allege.py) : un seul rail (galerie du menu fermée et ouverte fusionnées), -6 contrôles et -1 galerie par écran.
