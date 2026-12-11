# TR-A « Type de BU » — Tour 1 — Membre métier environnement hospitalier (11/12/2026)

Point de vue : responsable environnement / hygiène d'un réseau hospitalier wallon. Statuts : **R** = règle (texte cité),
**BP** = bonne pratique ou présomption de terrain, **AV** = à valider (Anand ou responsable environnement).
Rien n'est écrit dans SharePoint : tout ce qui suit est proposé.

## Sources utilisées
- S1. AGW du 30/06/1994 relatif aux déchets d'activités hospitalières et de soins de santé, Wallex, version en vigueur
  au 08/04/2020 : https://wallex.wallonie.be/eli/arrete/1994/06/30/1111111111/2020/04/08 (lu ce 11/12/2026 au moyen d'un
  outil de résumé ; le téléchargement du PDF est bloqué sur ce poste : **libellés exacts à relire sur Wallex**).
  - art. 1, 3° : champ = hôpitaux (dont psychiatriques), maisons de soins psychiatriques, maisons de repos et MRS,
    laboratoires médicaux, dispensaires, cabinets, soins à domicile ;
  - art. 1, 4° : classe A = déchets hôteliers ou d'hébergement produits hors zones d'hospitalisation et de soins, cuisine
    et restauration collective, locaux administratifs ;
  - art. 1, 5° : classe B1 = autres déchets d'activités de soins, « notamment » unités de soins, consultations, services
    médico-techniques, laboratoires (hors radioactifs) ;
  - art. 1, 6° : classe B2 = infectieux de patients en isolement, déchets de labo contaminés, sang et dérivés, objets
    contondants, cytostatiques, anatomiques et pathologiques, animaux d'expérience ;
  - art. 2 : A et B1 suivent la législation des déchets ménagers ; art. 3 : mélange contenant du B2 = règles B2 ;
    art. 4 : classes séparées à la collecte et au transport ; annexe, point 2 : stockage B2 en local étanche, 24 h max.
- S2. `rounds/ENV/TR3/DONNEES_TR3.md` (relevé REST de ce soir) ; S3. `rounds/ENV/DONNEES.md` ; S4. `TRAME_DECISION.md`,
  `P1_A_metier.md`, `P2_B_sur_A.md` ; S5. `rounds/DONNEES_REELLES.md` ; S6. `rounds/T13/DONNEES.md` (services HEL-ISE) ;
  S7. code `env_tdb.py` (tuile « non calculable »), `env_fiches.py` (ligne « Usage : non renseigné »).

## Constat
1. La loi classe les déchets **par zone d'activité**, pas par étage : A = hors zones d'hospitalisation et de soins,
   cuisine, administratif ; B1 = unités de soins, consultations, médico-technique, labos (S1, art. 1, 4° et 5°).
2. Une BU est un étage d'un bloc (S2). CHJ/A/N00 compte 201 locaux, dont une USI, un déchocage, des circulations, un
   « utility propre » (S5) : un étage hospitalier est presque toujours **mixte**.
3. Helora - Business Units n'a aucune colonne d'usage (S2). HEL-ISE a `Service` (field_9) et `Nom du Département`
   (field_10), en texte libre : 104 services distincts au CHJ, 490 paires étage × service, variantes d'écriture à CHN
   (« Imagerie/radiologie » / « Imagerie/Radio »…) ; seuls CHJ, CHN, CHL, KEN, CHT ont des locaux (S5, S6).
4. Melina-Type n'a **aucun type B1** : « Déchets résiduels assimilés ménagers » (RES) sert peut-être au B1 des unités de
   soins (S2). Sans ce point, un attendu B1 est inexprimable.
5. Les pôles 2 (Seniors), 6 (Dispensaire) et 7 (Prélèvements - Laboratoire) sont dans le champ de l'AGW (art. 1, 3°),
   mais leurs sites n'ont pas de locaux dans HEL-ISE (S5, S6).

## Avis
Oui, il faut un type, mais **pas une valeur unique par BU** saisie à la main : un « usage dominant » (proposé en P1_A)
masquerait l'étage mixte (objection déjà relevée par P1_A et P2_B). Je propose deux niveaux :
- **niveau local (source)** : un type de zone déduit du `Service` HEL-ISE par une **table de correspondance**
  Service → type de zone (aucune colonne ajoutée à HEL-ISE) ;
- **niveau BU (calculé par MIHA)** : le **profil** de l'étage = l'ensemble des types de zone présents (ex. « soins +
  administratif »), avec le nombre de locaux par type ; une colonne saisie dans Business Units n'est utile qu'en
  **repli** pour les sites sans locaux dans HEL-ISE (pôles 2 à 7).
- Le **bloc** est trop grossier (un bloc A de S-3 à N08 mêle parking, technique, soins) : non retenu.

## Propositions
P1. Liste fermée de types de zone (AV, à valider ligne à ligne ; colonne « base » = rattachement au texte) :

| Code | Type de zone | Exemples (Service HEL-ISE) | Classe dominante attendue | Base |
|---|---|---|---|---|
| SOI | Unité d'hospitalisation | unités de soins, revalidation | B1 + B2 (piquants) | art. 1, 5° et 6° |
| CRI | Soins critiques / isolement | USI, urgences, déchocage | B1 + B2 | art. 1, 5° et 6° (isolement) |
| CON | Consultation / hôpital de jour | polyclinique, HJ | B1 + B2 (piquants) | art. 1, 5° |
| MTE | Médico-technique | bloc op., stérilisation, imagerie, dialyse | B1 + B2 | art. 1, 5° et 6° |
| LAB | Laboratoire | biologie clinique, prélèvements | B1 + B2 + chimiques | art. 1, 5° et 6° |
| PHA | Pharmacie | pharmacie, préparation cytostatiques | médicaments + B2 si cytostatiques | art. 1, 6° ; médicaments AV |
| HEB | Hébergement (MR / MRS) | chambres de résidents | A ou B1 selon soins : AV | art. 1, 3° et 4° |
| CUI | Cuisine / restauration | cuisine, cafétéria | A | art. 1, 4° |
| ADM | Administratif / accueil | bureaux, admissions | A | art. 1, 4° |
| TEC | Technique / logistique | ateliers, locaux techniques, magasins | hors AGW 1994 surtout | AV |
| CIR | Circulation / sanitaires communs | couloirs, ascenseurs, sas | neutre (pas d'attendu) | BP |
| NSP | Non spatial | étages NA, TOUS | sans objet | S5 |

« Mixte » n'est pas une valeur : c'est le profil calculé d'une BU qui porte plusieurs types.

P2. Flux attendus par type (Melina-Type actuel ; R si le flux découle d'une classe du texte, BP sinon ; tout AV) :

| Type | Attendus forts | Attendus habituels (BP) |
|---|---|---|
| SOI, CRI, CON | DASRI (B2, piquants : R, art. 1, 6°) ; B1 (type absent, voir Q2) | PMC, papier-carton, résiduels |
| MTE | DASRI (R) ; cytotoxiques si oncologie (R si présent) | DEEE, papier-carton |
| LAB | DASRI (labo contaminé, R) ; chimiques de labo (BP) | papier-carton, PMC |
| PHA | médicaments périmés (BP, régime AV) ; cytotoxiques si préparation (R) | papier-carton |
| HEB | AV (soins infirmiers en MRS : piquants donc B2 probable) | résiduels, PMC, papier-carton |
| CUI | organiques de cuisine, PMC, verre (BP) | résiduels |
| ADM | papier-carton, papiers confidentiels (BP) | PMC, piles, DEEE, résiduels |
| TEC | DEEE, piles (BP) | résiduels |

P3. Ce que MIHA en fait (lecture seule, sans alourdir Scr_EnvTdb, 114 contrôles sur 121) :
- tableau de bord : **aucun contrôle ajouté** ; la tuile actuelle « couverture attendue : non calculable » change
  seulement de texte quand des types existent (« x BU typées sur y ») ;
- fiche BU : profil (types et nombre de locaux), puis « flux attendus : n présents sur m », en nombre, jamais en %,
  jamais « conforme » ; type vide = gris « non typé » ;
- coupe : un filtre de plus dans le contrôle segmenté existant (« soins sans flux B2 ») si la place le permet ;
- alertes, toutes au statut « à examiner », jamais « non conforme » :
  A1. BU avec zone SOI/CRI/CON/MTE/LAB et aucun flux de classe B2 (BP : la loi n'oblige pas chaque étage à avoir un
      point B2 ; un étage peut renvoyer vers un point voisin) ;
  A2. BU sans zone de soins (profil ADM/CUI/TEC seul) qui a un flux B2 (BP : erreur d'affectation probable) ;
  A3. LAB sans chimiques de labo ; PHA sans médicaments (BP) ;
  A4. Point de dépôt B2 partagé avec d'autres flux : déjà en place, inchangé (art. 3 et 4, interprétation AV).
- Aucune alerte sur un étage non typé, non déployé ou dans les données de test (bandeau existant maintenu).

P4. Remplissage : la table Service → type de zone est une petite liste de référence (environ 490 paires, moins après
regroupement sur `Lower(Trim(Service))`, méthode déjà utilisée par MIHA en T19) tenue par le responsable
environnement ; pré-remplissage proposé par Claude **en fichier de travail** pour validation, jamais écrit dans
SharePoint. Premier test : les 8 étages du CHJ qui ont des flux.

P5. Repli pour les sites sans locaux : colonne « Type de zone (repli) » dans Helora - Business Units, multi-choix sur
la même liste, remplie par le responsable des Business Units ; défaut possible par pôle (PO2 → HEB, PO6 → CON,
PO7 → LAB) **à valider**, jamais appliqué sans validation.

## Questions pour Anand
Q1. Accepte-t-on un type au **niveau local via Service** (calcul MIHA) plutôt qu'une saisie unique par BU ?
Q2. Quel type Melina représente le **B1** ? RES (résiduels) en zone de soins, ou faut-il un type B1 dans Melina ?
    (question partagée avec TR-B)
Q3. Qui tient la table Service → type de zone : responsable environnement, BIM support, ou les deux ?
Q4. Les 12 valeurs de P1 conviennent-elles ? HEB (maisons de repos) : A ou B1 ? Faut-il distinguer CRI de SOI ?
Q5. A1 doit-il viser la BU ou le **point de dépôt** (étages qui partagent un point B2 d'un étage voisin) ?
Q6. Le repli P5 par pôle est-il acceptable, ou chaque BU des pôles 2 à 7 doit-elle être saisie ?
Q7. Le régime des médicaments, piles et DEEE (hors AGW 1994) reste à confirmer avec le responsable environnement
    (non vérifié ici) : MIHA doit-il les compter dans les « attendus » ?

## Limites
Texte de l'AGW lu par résumé automatique (pas de copie intégrale) : chaque article cité est à relire sur Wallex avant
affichage. AGW du 05/03/2015 (tri) non vérifié, donc non cité. Liste des 104 services du CHJ non relue un à un :
les exemples de P1 sont illustratifs.
