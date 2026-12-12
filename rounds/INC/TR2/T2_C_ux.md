# INC · TR2 · T2 · Table C — Réponses au challenge (12/12/2026)
Relu : CHALLENGE ; T1_A §6 ; T1_B §6 ; `ENV/CODE/sortie/Scr_EnvCoupe.yaml`, `Scr_EnvTdb.yaml` ; `env_coupe.py` ; `gen_env.py` ; ENV capture 02 ; TRAME_DECISION Env. Les 5 lignes sont recalculées en Python (`chj_etages.json`).

## 1. Réponses aux objections
- **C1 · Format retenu : le chiffre seul**, c'est-à-dire le nombre à traiter (disparus + Nok). Une case dont tous les extincteurs sont Ok affiche « Ok » en gris. Le total relevé
  passe dans l'infobulle, le nom accessible et le panneau (« 15 à traiter sur 19 »). Raisons : 1) deux chiffres tiennent en 37 px, quelle que soit l'unité de `Size`. « 15/19 » à 11 pt ferait environ 38 px
  (estimation, non vérifiée) ; 2) il n'y a plus de lecture en date ni en note ; 3) c'est la même règle que la coupe Env, un chiffre par case (capture 02 : « chiffre = nombre de flux de la BU ») ;
  4) l'objection de TR1 A tombe : CU/S-1 et E/N00 n'affichent plus tous deux « 6 » mais 6 et 1. Ce qu'on perd : la proportion (6 sur 6 contre 6 sur 12), qui passe au panneau.
  Rejetés : « 15·19 », parce que le point médian est déjà le séparateur de MIHA (« Disparus · 22 ») ; deux lignes, parce qu'il faudrait des cases plus hautes, hors de GeoCoupe.
- **C2 · Un tri lexicographique, sans poids ni somme** : disparus, puis Nok expirés, puis Nok autre motif, tous décroissants, puis code d'étage. C'est l'ordre de la liste d'étage
  (TR1 ; AVIS_SIPP l.63), pas un score. Le titre devient neutre : « Étages triés : disparus, puis Nok expirés ». Les 5 lignes de CHJ :
  1. EC/N00 · 9 disparus, 1 Nok expiré, sur 11 · 2. EBT/N00 · 4 disparus, 1 Nok expiré, sur 7 · 3. A/S-3 · 2 disparus, 13 Nok expirés, sur 19 ·
  4. CH/N00 · 1 disparu, 3 Nok expirés, sur 5 · 5. D/N03 · 1 disparu, 2 Nok expirés, sur 3. Puis « 5 autres étages avec un disparu » (filtre Disparus). Pas d'égalité au 5e rang
  (AdG/S-1 : 1 Nok expiré). C/S-1 (12 Nok, aucun disparu) n'y figure pas : filtre « Nok expirés ».
- **C3 · Un seul jeu de signes, celui de l'Env** (décision 8, TRAME_DECISION l.22-23) : hachures et tirets pour une surface (case, cadre photo) ; bandeau pour un site ou un écran ;
  texte gris #8FA3A5 pour un mot ; « — » pour « sans objet ». L'appli Env collée applique cette règle : « non renseigné » y est du texte, et il ne reste qu'un seul encadré en tirets,
  « non calculable » (`Scr_EnvTdb.yaml` l.1300-1326). C'est donc la maquette INC qui ajoute un 2e signe, avec ses 13 encadrés du badge « gris » sur Main (gen_inc.py l.55).
- **C4 · Vérifié, l'affirmation est gardée.** Capture 02, rangée du bas : « A Add AdG B … ZL ». `Scr_EnvCoupe.yaml` : tri Power Fx `Sort(…, Bloc)` (l.6) ;
  étiquette de bloc `Y: =gEnvGeo.YN`, en pied (l.365) ; « blocs par ordre alphabétique … Cliquez une case » (l.98). `env_coupe.py` l.91 : la coupe Env réutilise `CoupeSvg` et `GeoCoupe`, comme Locaux.
  L'écart vient de la liste Python écrite à la main (gen_inc.py l.24, où « AdG » passe avant « Add »). À ne pas copier : `Size: =9` des blocs Env (l.370), sous le minimum de C.3.
- **C5 · Chaque note change de support, mot pour mot.** a) Une note « Spécification » à côté de chaque planche (notes de `canvas.json`, gen_inc.py l.415-433) : Main, « un clic
  sur un site ouvre sa coupe » ; Étage, ordre de la liste, jointure par BU + n° de local, photos lues à l'ouverture ; Locaux, groupe de test replié, 65 lignes en défilement,
  colonnes PD et RX toujours présentes ; Plans, « V1 : bouton seul », « V2 : si flux ou index (TR1, q. 2) ». b) Titres de planche (l.408-410) : « Plans · CHJ (V1) »,
  « Plans · CHN (V2) ». c) Dans l'appli, un panneau « Sources et définitions » : sources, fiches de test, sens de « non relevé ».

## 2. Position sur les changements des tables A et B
- **A1 tournée · amendé.** Le besoin est réel (AVIS_SIPP l.54 : « par site ou par bloc »). Mais un seul écran « Liste à traiter » suffit : il imprime l'étage ou le bloc choisi,
  reprend le modèle Scr_HistA4 (déjà construit) et passe sur fond clair pour l'impression. Pas de portée « site » : 172 lignes, environ 20 pages de 9 lignes.
- **A2 parcours vrai · accepté, amendé sur deux points.** L'étage A/S-3 ne s'ouvre qu'après relevé de ses 19 fiches (il n'y a qu'un extrait, DONNEES_MAQUETTE l.55-57) ; sinon, A/N00.
  « lus le » ne s'écrit pour les PDF qu'en V2. Titre de coupe : « 172 à traiter sur 296 fiches », dans la même unité que les cases (C1).
- **A3 qui et depuis quand · amendé.** La ligne de couverture au-dessus des tuiles est acceptée. Chaque tuile garde « non relevé » en texte gris : une tuile doit se lire seule, lecteur d'écran compris.
  « état inconnu » devient « aucune fiche d'extincteur » ; « modifiées depuis le relevé » devient « 2 fiches sur 296 modifiées après juin 2026 (correction ou terrain, non distingués) ».
  Le panneau montre les fonctions (l'Env n'affiche « aucun nom de personne », gen_env.py l.408). Noms et contacts vont sur la carte d'identité (H.9). Règle RGPD : non tranchée ici.
- **B1 état par source · amendé : pas de 4e signe par case.** L'Env masque la grille tant que la lecture n'est pas finie (`Scr_EnvCoupe.yaml` l.352-353) et affiche à sa place un message
  et Réessayer (l.901, 936). Décision Env 8 : « indisponible = bandeau d'écran ». « Lu en partie » suit la même règle : un étage manquant se lirait « aucune fiche ». La planche est acceptée.
- **B2 dates et chiffres · accepté, un mot refusé.** « relevé hors MIHA » reprend le verbe du terrain (TR1 déc. 7). En V1, aucun nombre de PDF, ni sur la tuile ni sur l'écran Plans :
  l'argument S1 de B vaut aussi pour cet écran. « juin 2026 » devient « fiches créées en juin 2026 · date de visite non encodée » (objection B3).
- **B3 fiches de test, listes · accepté.** Sur la tuile, la règle L.9 (« 4 426 locaux existants ») ; l'exclusion seulement là où elle joue (« Locaux RF : 65, hors 2 fiches de test »).
  La page « Modifications de listes proposées » est une planche de canevas pour Anand (comme la note des questions, gen_inc.py l.425), jamais un écran de l'appli.

## 3. Ce que la table retire ou corrige
- Retiré : la clé en tête de grille et l'exemple « 1/6 » (remplacés par C1) ; le titre « Étages à voir d'abord », qui donnait un conseil (C2).
- Corrigé : « toute absence en texte gris sans cadre » ne vaut ni pour les surfaces (hachures) ni pour « non calculable » (C3) ; « 68 PDF · lus le 12/12/2026 » : V2 seulement.
  Nuancé : point 2 de « Ce qui tient » ; « relevé de juin 2026 » repose sur la date de création des fiches, c'est une inférence (B3).

## 4. Nos 3 changements, version finale
1. **Séparer l'appli de la maquette** : notes par planche (C5), page des listes en planche ; Plans CHJ (V1, sans nombre) et CHN (V2), onglets et fil de leur site ; étage ouvert = étage choisi.
2. **Coupe lisible sans explication** : titre « Coupe de CHJ · extincteurs : 172 à traiter sur 296 fiches » et consigne de clic ; chiffre seul ; panneau par défaut « Étages triés »
   (5 lignes, qui servent aussi de chemin clavier) ; `CoupeSvg` et `GeoCoupe` de l'Env ; grille masquée et bandeau quand la source n'est pas lue.
3. **Signes d'absence de l'Env, moins de texte** : décision Env 8 ; « Sans donnée réelle » sans cadre ; « fiche de test » seul ; onglets avec unité ; sources en panneau ; focus blanc.
