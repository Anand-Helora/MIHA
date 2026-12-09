# T20, tour 2 — Revue du code et des maquettes de la table B par la table A

Lu : `rounds/T20/B/PROPOSITION.md`, `patch_tools.py`, `t20_b.py` (état de 22 h 28, v2 de B, citée ligne par ligne),
`essai_b.py`, `donnees_b.py`, `REVUE_DE_A.md`, et les maquettes 1, 4, 5, 8, 10 et 15. Je n'ai pas lancé `essai_b.py` : il écrit
dans `rounds/T20/B/sortie/`, et je n'écris que dans `rounds/T20/A/`. Profils appliqués :
- **code-architect** : motifs existants respectés ? invariants tenus par construction ou par compensation ? coût pour le lot 2 ?
- **a11y-architect** : arbre d'accessibilité, focus, erreurs annoncées, cibles, contrastes (WCAG 2.2 AA).

Réponses d'Anand de 22 h 17 (fin de `rounds/T20/CONSIGNE.md`) prises en compte dans les deux tables : retour au choix du pôle,
Justificatif en règle fixe, adresse de MIHA non modifiable.

## 1. Défauts trouvés chez B

| # | Gravité | Endroit | Constat (entrée, état, effet) | Correction |
|---|---|---|---|---|
| B1 | moyenne | `t20_b.py:358` | `Patch(…, f, {Valeur: If(IsBlank(v), Blank(), v)})`. Pour vider « Suivi ancien » (vide = désactivé), B écrit `Blank()`. Sur une colonne SharePoint, `Blank()` dans un `Patch` est **ignoré** si le réglage « gestion des erreurs au niveau de la formule » de l'appli est coupé. Nous ne connaissons pas ce réglage dans MIHA. Si l'écriture est ignorée, `p.Valeur` revient avec l'ancienne valeur et l'écran dit « Enregistré : … = 30 jours (avant : 30 jours) ». C'est un succès affiché sans écriture : l'erreur silencieuse même que le profil de B chasse. | Écrire le texte vide : `{Valeur: v}` (v vaut "" quand la saisie est vide). Une colonne texte accepte "" quel que soit ce réglage. C'est ce que fait A depuis le tour 1. |
| B2 | moyenne (a11y) | `t20_b.py:335`, `:410-413`, `:362` | « Modifier » se cache au clic (`Visible … && locPrmEdit = 0`), et rien ne reçoit le focus. À chaque ouverture d'une ligne, le clavier et le lecteur d'écran perdent leur place (2.4.3). Même chose à la fin : `locPrmEdit: 0` cache Annuler et Enregistrer. A a la même faiblesse, une seule fois : après Enregistrer (risque 4 de ma PROPOSITION). Chez B, elle revient au début de chaque modification. | `SetFocus` n'atteint pas un contrôle de galerie de façon fiable. Mieux vaut laisser à la place de « Modifier » un contrôle focalisable qui reste visible : le champ, ou un « Annuler » à la même position. Dans tous les cas, à vérifier au clavier en aperçu. |
| B3 | faible | `t20_b.py:68` (`ParamNombre`), utilisé par `ParamErreur` `:84` | La saisie est lue après suppression de toutes les espaces et des « % » : « 1 5 » est lu 15, « 10 %% » est lu 10. `Value` accepte aussi « 1e3 » (1 000 jours). C'est une valeur devinée au lieu d'être refusée. | Motif ancré, comme chez A (`[0-9]{1,3}(?:[.,][0-9]{1,2})?`, `[0-9]{1,4}`), en acceptant au besoin un « % » final explicite. |
| B4 | faible | `t20_b.py:96-97` (`ParamIdem`) | `Value(a, "en-US")` sur une valeur **stockée** qui contient une virgule : « 1,000 » est lu 1 000. `ParamAffiche` et `ParamSaisie` disent au contraire « illisible » et vident le champ. Un administrateur qui ressaisit 1000 obtient « valeur inchangée, rien n'a été écrit », et la valeur illisible ne peut pas être corrigée par ce chiffre. | Même lecture partout : une virgule dans la valeur stockée la rend illisible, et la comparaison se fait alors en texte (chez A : `ParamLu`). |
| B5 | faible (a11y) | `t20_b.py:431-434` | Le lien « Rétablir la valeur par défaut » fait 22 px de haut. Il passe le critère 2.5.8 par l'exception d'espacement, mais pas la règle des 24 px que les deux tables se sont donnée (`lien()` de B dit « 24 px au moins »). | Hauteur 24 (y 104). |
| B6 | faible (a11y) | `t20_b.py:415-418`, `:429`, maquette 5 | Saisie refusée (150 %) : l'erreur est lue une fois (`lblAide` en `Live` poli). Quand on revient dans le champ, le lecteur dit « Engagé supérieur au budget : seuil, en pour cent », sans l'erreur, et le bord du champ reste neutre. | Ajouter l'erreur au libellé accessible du champ (« … . Erreur : Entre 0 et 100 %. », comme A) ; bord `Danger` en plus du texte. |
| B7 | faible | `t20_b.py:74-78` (`ParamAffiche`) | « % » et l'unité sont collés par une espace ordinaire. Dans les comptes rendus du pied (3 lignes, « … = 15 % (avant : 10 %) »), le « % » peut passer seul à la ligne. | `Char(160)`, comme pour les guillemets (`insecables`). |
| B8 | faible | `t20_b.py:538-543`, maquette 10 | L'échec d'écriture et le conflit ne sont dits que dans le pied du panneau, à 450 px de la ligne. La ligne revient à son état de lecture, sans trace. Le message nomme bien le réglage (3.3.1 tenu), mais on le cherche. | Garder le pied et marquer aussi la ligne (chez A : message `Danger` dans la ligne, qui reste jusqu'à la saisie suivante). |
| B9 | partagé | `t20_b.py:408-409` ; chez A `prm_lblFixe` | La raison du verrou (`NoteAide`, « Options de ce choix non définies… ») est dans une info-bulle d'étiquette. Une étiquette ne reçoit pas le focus : le clavier et le lecteur d'écran n'y ont pas accès. | Le texte visible suffit pour « règle fixe ». Pour « type inconnu » et « choix sans options », mettre la raison dans le libellé accessible d'un contrôle focalisable de la ligne (Historique). À faire chez les deux. |
| B10 | cosmétique | maquettes 1 à 15 | Dans toutes les maquettes de B, « Thème clair » / « Vert sombre » passe sur deux lignes, et le champ « Aller à » est grisé en clair (maquette 8). L'en-tête est commun à tous les écrans et tient sur une ligne dans v8 et chez A : c'est la mesure du texte du rendu de B, pas l'appli. La maquette montre un défaut qui n'existe pas. | Rendu seulement : même police et même estimation que `LargeurTexte`. |

Pas un défaut : la garde de B ne remet pas `gGardeProjets` à faux dans `Scr_Garde.OnVisible`. L'avance automatique n'a lieu
qu'une fois par session (`gGardeAuto` n'est jamais remis à faux), et chaque clic sur un nœud réécrit la variable : une valeur
périmée ne peut pas servir. J'avais ajouté cette remise à zéro au tour 1. Je la retire en v2, ce qui fait un remplacement de moins
dans les outils et une garde patchée de la même façon chez les deux tables.

Bilan : 0 critique, 2 moyens (B1 écriture du vide, B2 focus), 7 faibles ou partagés, 1 cosmétique. B1 est à corriger avant
collage : c'est une ligne.

## 2. Ce que B fait mieux, et que je reprends dans ma v2

| Reprise | Chez B | Chez A v2 (où) |
|---|---|---|
| **gNav intact** pour entrer dans Projets | `CHOIX_PROJETS`, garde `gGardeProjets`, `entete_module` et `rail_module` qui forcent l'emblème et l'entrée active | `patch_tools.py` (`BTN_GARDE`, `NAV_AUTO`, `CHOIX`), `t20_a.py` `EMBLEME_AP`, `rail_module` ; essai §10 |
| **Conflit d'écriture** : ligne relue avant `Patch`, `'Modifié'` comparé | `ENREGISTRER` `:353-357` | `enregistrer_fx` ; essai §12 « conflit », maquette m11 |
| Ligne supprimée entre lecture et écriture | `IsBlank(f)` `:353` | idem ; essai « ligne absente » |
| **Lecture en deux temps** (enregistrements entiers, puis collection propre) | `CHARGE_T` `:304-312` | `charge_fx` (`colPrmSrc`) |
| Valeur stockée **dite, jamais devinée** (« illisible : 0,15 », « hors limites : 10 »), champ vide à ressaisir | `ParamAffiche`, `ParamSaisie` | `ParamLu`, `ParamConforme`, `ParamAff`, `ParamTexte` ; message de ligne ; m13 |
| Type inconnu, Choix sans options : **lecture seule**, avec la raison | `Edit`, `Note` `:290-296` | `Ed = "aucun"`, `lblFixe` (« type inconnu », « choix sans options ») |
| « Sans groupe » : aucune ligne cachée | `GROUPES_FX` | `charge_fx` |
| Droits **inconnus avant la lecture** ; phrase exacte pour un lecteur | `DROITS` `:452-454` | « Connu après la lecture… » ; « Lecture seule : MIHA ne vous trouve pas de droit de modification sur la liste… » |
| Texte du zéro (« calé sur les dates ») | `ParamTextes.Zero` | `ParamLibelles.z`, UDF `ParamVu` |
| « vide » quand une valeur est attendue, au lieu de « désactivé » | `Vide` par réglage | `ParamVu` ; message « Valeur vide dans la liste… » |
| « Relire » caché pendant une saisie non enregistrée | `:562-563` | lien `prm_btnRelire` |
| Voile « Enregistrement du réglage… » pendant l'écriture (pas de double clic) | `Set(gCharge, …)` `:351` | `enregistrer_fx` |
| `'Type'` entre apostrophes (`Type(…)` est un mot de Power Fx) | `COL` `:39` | `COL` |
| GUID de la liste, lien Historique toujours actif | `ParamVersions` | `ParamListe.Id` (GUID du relevé de 21 h 35) |

Ce que je **ne** reprends **pas**, avec la raison :
- **Une ligne à la fois** (« Modifier » puis édition) : je garde la saisie directe sur toutes les lignes, avec le compteur
  « n modifications non enregistrées ». C'est plus proche de la maquette T18 A5, et cela évite B2. Les saisies survivent au
  changement de groupe (elles sont dans `colPrm`), et « Relire », le seul geste qui les perdait, est caché pendant qu'il en reste.
- **Comptes rendus au pied du panneau** : je garde le message dans la ligne, plus le message d'état commun (voir B8).
- **« fixé dans la liste » pour un Texte verrouillé** : la consigne dit « règle fixe ». « Lignes fictives : Exclues » est une
  règle, alors que B l'afficherait « fixé dans la liste ».
- **Descriptions sur trois lignes** : ma ligne n'a pas la place sans grandir. Le texte entier reste dans l'info-bulle.

## 3. Désaccords : ma position

### 3.1 `gNav.Metier = "projets"` (A, tour 1) ou gNav intact (B) : je passe à la position de B
J'ai relu tous les écrans qui lisent `gNav.Metier` dans v8 : en-tête (`{P}_imgMetier`), rail (entrée active, dialogue « Rester
sur cette BU »), Scr_Coupe (`acces_items`, fil, titre du panneau), Scr_Pole et la recherche « Aller à ». Cette recherche ouvre la
coupe dès que `gNav.Metier <> "locaux"`. En tour 1, il me fallait trois compensations : `SORTIE` dans le rail du module,
`RECH_AP` qui forçait Locaux dans « Aller à », et `METIER_FIX` dans `OnVisible`. Chaque sortie nouvelle du module au lot 2
(Atlas vers un site, projet vers ses locaux) en aurait demandé une quatrième. Un seul oubli, et la coupe se serait ouverte sur le
« métier » Projets. Avec gNav intact, l'invariant tient **par construction** :
- aucune formule de l'appli ne pose `Metier: "projets"`. L'essai le cherche dans les 16 écrans et dans App.Formulas, et la
  mutation qui l'ajoute au rail est détectée (30 échecs) ;
- entrer dans Projets laisse gNav **identique**. C'est simulé sur les 20 rails des 10 écrans existants, sur la garde et sur
  l'avance automatique après des clics pendant le chargement ;
- les deux écrans du module posent eux-mêmes l'emblème grue et l'entrée active du rail. L'essai le vérifie avec
  `gNav.Metier = "entretien"` ;
- « Aller à » est **inchangé** : sa formule est identique, au préfixe près, à celle des autres écrans. Depuis le module, il garde
  le métier courant, comme partout ailleurs ;
- sortie vers un métier patrimonial : seul `Metier` change, puis `Scr_Pole` (réponse 1 d'Anand). La mutation « coupe si un site
  est connu » est détectée.

Le prix est une variable de garde, `gGardeProjets`, lue aux deux endroits de l'avance automatique. Mon `patch_tools.py` v2 fait
désormais la même chose que celui de B, en 9 remplacements.

### 3.2 Conflit d'écriture : B relit la ligne avant `Patch`. Je reprends, sans réserve sur le principe
Le coût est nul : le `LookUp(…, ID = r.ID)` sert de toute façon de base au `Patch`. Le risque est réel : quatre administrateurs
sont prévus, et aujourd'hui tout éditeur du site peut écrire. Chez A v2, si `f.'Modifié' <> r.Quand`, **rien n'est écrit**. La
ligne reprend la valeur de la liste, l'auteur et la date. Son message dit « Modifié entre-temps par Claire Dubois le 09/12 à
21:12 : votre saisie (45) n'a pas été écrite ; valeur actuelle : 30 jours. », et le message d'état reprend le nom du réglage.
La saisie suivante est écrite normalement, puisque `Quand` a été relu (essai et maquette m11).
Deux limites, dites dans la PROPOSITION :
1. il reste une fenêtre entre le `LookUp` et le `Patch` (Power Apps n'envoie pas d'ETag) ;
2. si le connecteur sert le `LookUp` depuis un cache de quelques secondes, un conflit très récent peut passer. `Refresh` avant le
   `LookUp` fermerait ce cas, au prix d'une relecture des 10 lignes. Je ne l'ajoute pas sans mesure dans Studio.

L'historique SharePoint garde de toute façon les deux versions.

### 3.3 `Title` ou `'Clé'` : accord, `Title` par défaut
Power Apps expose une colonne renommée sous son nom interne. L'appli le fait déjà : « HEL-ISE » a un titre affiché « Titre » et
est lue par `Title` (`rounds/DONNEES_REELLES.md:4`). La variante complète est prête et vérifiée par l'essai (§15) :
`COL_VARIANTE` = `'Clé'`, `ValeurParDefaut`, `TypeValeur`, `Unite`. Seules la lecture et l'écriture citent ces noms. Nous gardons
la même procédure : une étiquette de test dans Studio **avant** tout collage, pour voir quels noms sont soulignés. J'ai repris de
B les apostrophes autour de `'Type'`.

## 4. Réponses d'Anand de 22 h 17 (chez les deux tables)
1. **Retour au choix du pôle** : `RETOUR_METIER` = `Set(gNav, Patch(gNav, {Metier: ThisItem.Cle})); …; Navigate(Scr_Pole, …)`,
   identique chez A et B. L'essai l'exerce depuis les deux écrans, avec et sans site, et vérifie qu'aucune sortie du rail du module
   ne mène à la coupe.
2. **Justificatif, règle fixe** : les options sont retirées de `ParamLibelles` chez les deux. Si la liste disait encore
   `Modifiable = Oui`, la ligne resterait quand même en lecture seule chez A (Choix sans options).
3. **Adresse de MIHA** : jamais écrite par l'appli. Elle est affichée verrouillée, « non renseigné » tant que l'arbitre ne l'a pas
   saisie dans la liste (B : « à renseigner »).

Pour l'arbitre (dans les deux PROPOSITION) : passer les lignes 7 et 9 à `Modifiable = Non` et renseigner `Projets.AdresseMIHA`
dans la liste.

## 5. Constats de B sur A (REVUE_DE_A.md) : état en v2
| Constat de B | v2 de A |
|---|---|
| A1 conflit, A8 ligne supprimée | corrigés (§3.2) |
| A2 `ForAll` direct sur la liste | corrigé : `colPrmSrc` puis `colPrm` |
| A3 type inconnu, Choix sans options éditables | corrigé : lecture seule, raison affichée |
| A4 « Relire » perd les saisies | corrigé : caché tant qu'une saisie n'est pas enregistrée |
| A5 « 0,15 » lu 15 %, « 10 » lu 1 000 % | corrigé : « illisible » / « hors limites », champ vide, rien « en cours » |
| A6 vide pris pour « désactivé » | corrigé : « vide » et message si le défaut n'est pas vide |
| A7 droit affirmé sans lecture | corrigé : « Connu après la lecture… » ; phrase exacte pour un lecteur |
| A9 « 0 mois » | corrigé : « calé sur les dates » |
| A10 GUID | corrigé |
| A12 `METIER_FIX`, A13 retour au pôle, A14 Justificatif et adresse | corrigés |
| A11 descriptions à 2 lignes, A15 trous de la colonne de droite | non repris (cosmétique, place) |

## 6. Ma v2 (mêmes fichiers)
- `patch_tools.py` : 9 remplacements (miha.py 1, miha_t12.py 8), gNav intact, `gGardeProjets` (le dernier nœud cliqué gagne).
- `t20_a.py` : les reprises du §2. Ajouts propres : une valeur illisible ou un vide attendu ne compte pas comme « modification en
  cours » ; le message d'erreur de la ligne reste jusqu'à la saisie suivante ; « valeur par défaut / par défaut : … » suit la
  saisie.
- `essai_a.py` : « Résultat : OK ». Les sections 7, 8, 10 et 12 sont réécrites (invariant gNav, 20 rails, garde, sorties, conflit,
  ligne absente, valeurs hors convention, type inconnu, Choix sans options, Sans groupe, liste déroulante, droits avant lecture,
  4 règles fixes, voile d'écriture). Le contrôle des types d'`IfError` suit désormais `With` et `If` jusqu'à leurs branches.
  Quatre mutations, toutes détectées : conflit non vérifié (3 échecs), `Metier: "projets"` posé par le rail (30), sortie vers la
  coupe (8), valeur illisible comptée « en cours » (3).
- Maquettes refaites et regardées : m1 à m10, plus m11 (conflit), m12 (Journal : justificatif et lignes fictives en règles fixes)
  et m13 (valeur stockée illisible, « Rétablir la valeur par défaut » proposé).

## Résumé (8 lignes)
1. B est solide : lecture en deux temps, conflit vérifié, valeurs stockées jamais devinées, réponses d'Anand intégrées.
2. Deux défauts moyens chez B : `Blank()` écrit pour vider une valeur (succès affiché sans écriture possible), focus perdu au clic sur « Modifier ».
3. Sept défauts faibles : saisie « 1 5 » lue 15, `ParamIdem` qui lit « 1,000 », lien de 22 px, erreur absente du libellé du champ, « % » sécable, échec dit loin de la ligne, raison du verrou en info-bulle (partagé).
4. Je reprends de B : gNav intact, conflit, ligne absente, lecture en deux temps, lecture stricte, type inconnu en lecture seule, Sans groupe, droits avant lecture.
5. Je reprends aussi : texte du zéro, « vide » attendu, Relire caché pendant une saisie, voile pendant l'écriture, `'Type'` entre apostrophes, garde patchée comme B.
6. Désaccord 1 : je passe à gNav intact ; l'invariant tient par construction, « Aller à » reste celui des autres écrans, et le lot 2 n'aura rien à compenser.
7. Désaccord 2 : le contrôle de conflit est repris, avec ses limites dites ; désaccord 3 : `Title` par défaut, variante `'Clé'` prête et testée.
8. Ma v2 suit Anand (pôle, Justificatif et adresse fixes) ; l'essai finit par « Résultat : OK » et ses 4 mutations sont détectées.
