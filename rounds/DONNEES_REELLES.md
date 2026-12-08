# Données réelles relevées le 8 décembre 2026 (API SharePoint, lecture seule)

## HEL-ISE
- 57 244 locaux. Index : Titre, Bloc (field_3), Item_ID (field_14), Créé, Modifié.
- Noms internes : Pôle field_1, Site field_2, Bloc field_3, Etage field_4, Numéro field_5, Code field_6, Existe? field_7, Nom local field_8, Service field_9, Nom du Département field_10, BU field_11, Surface field_12, Périmètre field_13, Item_ID field_14.

## Helora - Business Units (structure des sites)
- 402 lignes (Title = `SITE/BLOC/ETAGE`, Pôle, Site, Bloc, Etage).
- 24 sites. Jolimont (CHJ) : 25 blocs, 119 étages. Kennedy (KEN) : 14 blocs, 60 étages. Nivelles (CHN) : 11 blocs, 47 étages. Lobbes (CHL) : 11 blocs, 36 étages. Les maisons de repos : 1 à 5 blocs.
- Étages de Jolimont : `S-3`, `S-2`, `S-1`, `N00` à `N08`, plus des niveaux intermédiaires (`N01b`, `N02b` au bloc N) et des valeurs non spatiales (`NA`, `TOUS`).
  - Bloc A : S-3 à N08.
  - Bloc B : S-3 à N08.
  - Bloc G : S-3 à N06.
  - Bloc C : S-1 à N03.
  - Bloc D : S-2 à N04.
  - Bloc E : S-1 à N04.
  - Bloc H : S-3 à N03.

## Helora - Extincteurs
- 296 éléments, **tous à Jolimont (CHJ)**.
- Statut : Nok 150, Ok 124, Disparu 22.
- Expiré? : Oui 121, Non 175.
- Type : Mousse 138, Poudre 62, CO2 53, Inconnu 22, À vérifier 18, mixtes 3.
- État physique : Valide 283, Percuté 12, Coup 1.
- **Dates : 295 sur 296 sans date de péremption ni date de dernier contrôle** (colonnes de type texte). Une échéance « dans n jours » ne peut donc pas être calculée aujourd'hui : le signal réel est le champ `Expiré?` et le statut.
- Codes : `CHJ/A/00/004/EXTIN01` (étage écrit `00`, pas `N00`) ; le lien vers le local passe par BU (`CHJ/A/N00`, lookup) + Local (nombre).
- Exemples par étage (total / Nok / Disparu / Expiré) :
  - `CHJ/A/N00` : 4 / 4 / 0 / 2
  - `CHJ/A/S-3` : 19 / 13 / 2 / 13
  - `CHJ/C/S-1` : 15 / 12 / 0 / 11
  - `CHJ/EC/N00` : 11 / 1 / 9 / 1
  - `CHJ/B/S-1` : 12 / 6 / 0 / 2
- Détail Jolimont, blocs A à E (total / Nok / Disparu / Expiré) :
  - **A** :
    - N00 4/4/0/2 · N01 6/3/0/2 · N02 4/1/0/1 · N03 7/1/1/0 · N04 3/2/0/0 · N05 4/0/0/0
    - N06 3/0/0/0 · N07 5/2/0/1 · N08 3/1/1/1
    - S-1 4/2/0/2 · S-2 6/2/0/1 · S-3 19/13/2/13
  - **B** :
    - N00 6/2/1/1 · N01 4/0/0/0 · N02 3/0/0/0 · N03 4/1/0/0 · N04 4/2/0/0 · N05 4/3/0/2
    - N06 3/0/0/0 · N07 4/0/0/0 · N08 2/2/0/2
    - S-1 12/6/0/2 · S-2 6/4/0/3
  - **C** :
    - N00 9/4/0/3 · N01 5/1/1/0 · N02 4/0/0/0 · N03 4/2/0/2
    - S-1 15/12/0/11
  - **D** :
    - N00 2/1/0/0 · N01 4/3/0/3 · N02 3/3/0/3 · N03 3/2/1/2
    - S-1 6/5/0/4 · S-2 3/3/0/3
  - **E** :
    - N00 6/1/0/1 · N01 3/0/0/0 · N02 3/0/0/0 · N03 6/5/0/4
    - S-1 6/3/0/3
- Blocs sans extincteur enregistré : F, G, H, M, N, P, S, T, V, ZL.

## Étage de démonstration : Jolimont, bloc A, N00 (CHJ/A/N00)
- 201 locaux. La plupart n'ont ni type de local, ni amiante, ni degré de protection renseignés : seuls 001 à 004 en ont.
  - 003 : incendie 90, électrique G2, Ascenseur, Carrelage.
  - 004 : incendie 120, Couloir, Tapis.
- Exemples de locaux :
  - 003 asc, Circulation verticale, 6,5 m² ;
  - 004 sas ascenseur, circulation, 41,2 m² ;
  - 013 couloir, unité soins intensifs, 68,4 m² ;
  - 015 salle d'attente USI, 13,1 m² ;
  - 017 lits, USI, 66,7 m² ;
  - 022 sas accès USI, 12,6 m² ;
  - 027 utility propre, 15,3 m² ;
  - 028 couloir, USI, 44,2 m² ;
  - 030 déchocage, 29 m² ;
  - 032 lits, USI, 42,2 m².
- Extincteurs de l'étage (4, tous Nok) :
  - EXTIN01 (local 4, Mousse, Benor inconnu, Expiré Non) ;
  - EXTIN02 (local 4, Mousse, Benor illisible, Expiré Non) ;
  - EXTIN03 (local 13, CO2, Expiré Oui) ;
  - EXTIN04 (local 28, CO2, Expiré Oui).
- HEL-ISE : 4 locaux modifiés depuis le 1er décembre 2026, **tous sites confondus** (dont CHJ/A/N02/004, PER/A/N00/200, CHJ/A/N00/001.1). Ce chiffre ne concerne ni Jolimont seul ni l'étage CHJ/A/N00.

## Jolimont : tous les blocs (Helora - Business Units) — ajouté pour T8
- 25 blocs au total. 23 ont des étages spatiaux ; les 2 autres n'apparaissent qu'avec des valeurs non spatiales (NA, TOUS) et ne se dessinent pas.
- Étages par bloc (sans NA ni TOUS) :
  - A : S-3 à N08 · B : S-3 à N08 · G : S-3 à N06 · H : S-3 à N03 · N : S-2 à N04 · D : S-2 à N04 · E : S-1 à N04
  - C : S-1 à N03 · CH : S-1 à N03 · AdG : S-2 à N02 · CR : S-1 à N02 · Add : S-2 à N01 · CU : S-2 à N01 · EC : S-2 à N01
  - EBT : S-3 à N01 · T : S-3 à N01 · V : S-1 à N01 · F : S-3 à N00 · EG : S-1 à N00 · S : N00 seul
  - M : S-3 seul · P : S-1 seul · ZL : S-2 seul
  - (le bloc N a aussi N01b et N02b, niveaux intermédiaires)
- Extincteurs en défaut (Nok + Disparu) par bloc, total 172 : A 35 · CU 16 · EBT 16 · B 21 · C 20 · D 18 · EC 12 · CH 11 · E 9 · AdG 9 · CR 5. Aucun défaut dans les 12 autres blocs ; parmi eux, F, G, H, M, N, P, S, T, V et ZL n'ont aucun extincteur enregistré.
  - Détail par étage des 6 derniers : CH N00 4, N01 3, N02 1, N03 3 · AdG N00 2, N01 2, S-1 3, S-2 2 · CR N01 2, N02 2, S-1 1 · CU N00 2, N01 2, S-1 6, S-2 6 · EBT N00 5, N01 1, S-1 5, S-2 5 · EC N00 10, S-1 2.
- Le relevé ne contient **pas** les codes des extincteurs hors de CHJ/A/N00 : au S-3 du bloc A, on connaît les effectifs (19, dont 15 en défaut : 13 Nok, 2 disparus ; 13 expirés), pas les lignes.
