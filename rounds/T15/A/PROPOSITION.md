# T15 — Table A (architecte + design) : historique de l'étage

Livrables : `historique_001.json`, `t15_a.py` (post-traitement après `optim.py`), `essai_a.py` (Résultat : OK),
`yaml/` (les 6 écrans changés, générés par l'essai, à relire ou coller).

## 1. Ce que voit Anand

Coupe → tuile **Locaux** → Scr_Etage : la zone sous le plan (x 1000–1340, y 372–744) devient « Historique de l'étage ».
Coupe → tuile **Services** → la même zone qu'aujourd'hui, sans aucun changement.
Retour depuis la fiche, fil d'Ariane, « Aller à » : dernier choix gardé (`gEtageVue`), Locaux par défaut (variable vide).

Mise en forme (même grammaire que la colonne : Segoe UI, marges 1010/1330, séparateur `eta_rectServSepH` gardé) :

```
Historique de l'étage                                  (13 semibold, Encre, titre H2 existant réutilisé)
14 changements · dernier le 18/11/2026 · un clic ouvre la fiche          (10, Encre2)
 o  001  Nom et service                               18/11/2026
 |       Dégagement · Circulations → test · test
 |       Demande Heloise 0102 (V2)                              (10, italique, Encre2)
 o  001  RX                                           17/03/2026
 |       Non → Oui
 |       Relevé sur place : passage du mobile de radiologie…
```

- Frise : fil vertical 2 px `gPal.Trait`, point en anneau (`HxAccentTexte` sur `HxFond`, SVG en ligne, s'adapte clair/sombre).
- N° du local en gouttière, accent semibold : c'est l'information qui distingue les lignes d'un étage.
- Avant barré en Encre2 (sauf « vide »), flèche, Après en Encre semibold : le changement se lit d'un coup d'œil ;
  largeur de l'Avant mesurée par `LargeurTexte` (plafonnée à 120 px), le reste coupé avec info-bulle complète.
- Motif en petit italique : « Changement d'utilisation · » ajouté seulement pour ce cas ; « demande 0102 » si présente.
- Ligne de 62 px : 5 changements visibles sans défiler ; survol et appui identiques aux services (`SURVOL`, `APPUI`),
  focus visible, `AccessibleLabel` complet (« Local 001, 17/03/2026, RX : Non devient Oui… Ouvrir la fiche »).
- Clic : `Set(gNav, Patch(gNav, {Local: ThisItem.Num})); Navigate(Scr_Local, …)` — exactement comme la liste.
- Vide : « Aucun changement enregistré pour cet étage. » ; échec des deux lectures : « Historique non lu · Actualiser pour
  réessayer » ; une seule des deux lue : « · lecture incomplète ».
- « Tout afficher » (filtre de service venu de « Aller à ») reste visible dans les deux modes : sinon, en mode Locaux, le
  filtre ne pourrait plus être retiré.

## 2. Données et performance

| Étape | Choix | Pourquoi |
|---|---|---|
| Lecture | `Filter('MIHA - Journal des locaux', StartsWith(Title, k))` et `Filter('Heloise - Room Change Request Details', StartsWith(Room_Number, k))` | délégables ; Title est indexé (T12) |
| Quand | dans le **même `Concurrent`** que la lecture d'étage (OnVisible, `eta_btnVoir`, `eta_btnCharger`) ; 1re branche = étage inchangé | aucun temps ajouté en série |
| Si | `gEtageVue <> "services"` et (`gHistCle` ≠ étage ou plus de 10 min) → `gHistLire` posé avant le `Concurrent` | mode Services : zéro lecture |
| Préparation | `colHistEtage` une fois (journal + Heloise V2 hors « M », comme `colHist` de la fiche), triée par `Tri` décroissant | la galerie ne parcourt rien : essai vérifie 0 LookUp/Filter/Count par ligne |
| Cache | `gHistCle` / `gHistQuand`, posé seulement si les deux lectures ont réussi | un échec est relu au prochain passage |
| Invalidation | `Set(gHistCle, "")` à l'entrée de Scr_Relire et de Scr_Utilisation (à côté des invalidations T14), après « Réécrire le journal » (fiche et influences), au début d'Actualiser | même règle que T14 ; limite 10 min pour les changements faits par d'autres |

Concurrent : branches disjointes (étage : colTmp, colLocaux, gMsg… ; journal : colJourEt, gHistJ ; Heloise : colHelEt, gHistH),
pas d'UpdateContext. IfError : chaque branche rend un booléen. **Correction faite au passage** : dans la lecture d'étage, la
branche normale finissait par `Clear(colTmp)` (table) et la branche d'erreur par `Set(gMsg…)` (booléen), le même défaut que
l'incident T14 ; puisqu'elle entre dans un `Concurrent`, elle finit maintenant par `; true`. Le même motif reste dans les 3
copies de Scr_Local (non touchées, fonctionnent en aperçu) : à aligner au prochain passage.

Coût hors lecture : un `SortByColumns` sur quelques dizaines de lignes par lecture. Non mesuré (pas d'aperçu ici).

## 3. Code (`t15_a.py`)
`ecran(nom, yaml)` : Scr_Etage (3 lectures, titre et sous-titre selon le mode, `Visible` sur `eta_galServices`, 12 contrôles
insérés après la galerie des services), Scr_Coupe (`Set(gEtageVue, ThisItem.k)` dans `cou_btnAcces`), Scr_Relire,
Scr_Utilisation, Scr_Local, Scr_Influences (invalidation). Chaque remplacement est compté (`assert`). Nouveaux noms :
gEtageVue, gHistLire, gHistCle, gHistQuand, gHistJ, gHistH, colJourEt, colHelEt, colTmpH, colHistEtage (libres dans App.Formulas).

Intégration : dans `tools/miha_t14.py` (ou un `miha_t15.py`), `y2 = bloc(types_iferror(nom, T15.ecran(nom, O.ecran(nom, y))))`.

`essai_a.py` vérifie : YAML (`safe_load`), aucune ligne simple avec « : » ou « # », fxcheck, `to_fr`, types des IfError,
Concurrent, les 3 lectures parallèles et leur ordre, services inchangés (Items, sous-titre en branche « services »),
aucune autre propriété de Scr_Etage changée, invalidations (×1 par écran), 6 écrans identiques, et l'historique fictif.

## 4. Historique fictif de CHJ/A/N00/001 (`historique_001.json`)
14 lignes (12 journal + 2 détails Heloise) + 2 en-têtes de demande (`liste: "heloise_demande"`), mars 2023 → nov. 2026.
Récit : relevé laser 2023 (surface 84,6 → 87,1 ; périmètre 36,9 → 37,6), faux plafond (HSP 3 → 2,7), demande V2 **0101**
(« Salle d'attente consultations / Consultations externes » → « Dégagement / Circulations », projet BIM-000001), fin de travaux
2024 (Salle d'attente → Couloir, fauteuils 12 → 0), parquet (Carrelage → Bois), inventaire amiante (Non → Oui), RGIE
(AD3 · Humide (IPX3) → AD1 · Négligeable (IPX0)), schémas HVAC (groupe d'extraction vide → 07.1), contrôle incendie (vide → 30 min),
AH2 · Moyennes → AH1 · Faibles, RX (Non → Oui), demande V2 **0102** « Phase de test » (→ test / test, BIM-000000).
L'essai vérifie que chaque chaîne Avant → Après aboutit aux valeurs actuelles et que les motifs sont ceux de Scr_Relire
(catégorie, « : », précision ; précision présente pour tous les champs de sécurité).

Choix à connaître avant l'écriture :
1. **Demandes V2 sans lignes de journal** : V2 n'écrivait pas le journal MIHA, et `colHist` (fiche) comme `colHistEtage`
   lisent déjà les demandes non « M » dans Heloise ; des lignes journal en plus apparaîtraient en double.
2. Numéros **0101 / 0102** (hors 0001–0024 et M0001–M0061, comme demandé). Id des détails : « 101 », « 102 ».
3. **LocalID = 171** et Lot `aaaammjj-hhmmss-171` (`-I171` pour les influences) : ID HEL-ISE de 001 relevé dans
   `docs/T12_journal_sharepoint.md`. À remplacer si ce n'est plus le bon.
4. **« Créé » doit être écrit** (champ système) : par l'API REST `ValidateUpdateListItem` avec `bNewDocumentUpdate: true`
   et `Created` dans `formValues` (format du site, ex. « 14/05/2024 10:32 »). Sans cela, toutes les lignes seraient datées
   du jour de l'écriture et la frise perdrait son sens. « Créé par » reste Anand (pas de faux noms).
5. Raison de 0101 (« Réaménagement du rez-de-chaussée, bloc A ») : texte libre ; à aligner sur la description du projet
   000001 si on veut la cohérence avec V2 (qui y mettait la description du projet).
6. Les champs sans ligne (Personnes, Lits, Climatisé, Pulsion, Groupe de pulsion, Produits dangereux, Contrôle d'accès,
   Intrusion, Protection électrique, 15 influences) sont réputés inchangés depuis le premier relevé.
7. Effacement après test : journal par `Lot` se terminant par `171` et `cree` < 2026-12 (les 12 lignes de test de déc. 2026
   restent), Heloise par ID_Request 0101 et 0102.

## 5. Non retenu (à juger)
- Lien « Voir les services / Voir l'historique » dans l'en-tête de zone : pratique, mais la consigne dit « rien d'autre ne
  change » ; il tiendrait en x 1240, sauf quand « Tout afficher » est visible.
- Regrouper les lignes d'un même lot (surface + périmètre) en un seul événement : plus lisible, mais un GroupBy et une
  ligne de hauteur variable ; la date et le motif répétés suffisent.
- En mode Locaux, `eta_galServices` (masquée) garde son calcul actuel : ni gain ni perte ; un `If(gEtageVue = "services", …)`
  dans ses Items l'économiserait, au prix d'une formule visuelle de plus à relire.
