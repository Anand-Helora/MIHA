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

## Journal Studio (19/12/2026)
- 09 h 00 : Scr_EnvCoupe, code de Studio relevé avant suppression : mêmes 103 contrôles que app_genere (aucune retouche à la main).
- Étape 1 (rail unique) collée : Scr_EnvCoupe 337 -> 306.
- Étape 1b (fond, barre du métier actuel et séparateur hors du modèle de la galerie) collée : Scr_EnvCoupe sous 300,
  plus signalé. Vérificateur : 9 avertissements (les 9 autres écrans), aucune erreur de formule. Enregistré (Ctrl+S), pas publié.
- Constat : un contrôle dans le modèle d'une galerie coûte environ 5 à 10 points, un contrôle hors galerie environ 1 à 2.
- Rail unique (étapes 1+1b) collé sur Scr_Historique (358 -> 315) et Scr_Coupe (445 -> 402).
- Composants : un composant se colle dans l'onglet Composants en sélectionnant un composant existant puis Ctrl+V
  (YAML « ComponentDefinitions », AccessAppScope: true) ; l'accès à l'appli (variables globales, collections,
  formules nommées, Navigate) fonctionne dans le composant. Instance dans un écran : Control: CanvasComponent,
  ComponentName: <nom>.
- Étape 2 (Cmp_Rail) collée : Scr_Historique sous 300 ; Scr_Coupe 402 -> 361.
- Étape 3 préparée : Cmp_Res et Cmp_ProjRes (panneaux de résultats de recherche), OnSelect restés dans l'écran
  (événements de l'instance).
