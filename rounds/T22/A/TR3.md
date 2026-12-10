# T22, table ronde 3 (finale), équipe A : à coller

10 décembre 2026, 06 h 00 à 06 h 10. Lu : `rounds/T22/B/TR2.md` (04 h 40).

Code figé :
- `rounds/T21/A/t21_a.py` ;
- `rounds/T21/A/essai_a.py` ;
- avec `rounds/T21/B/t21_b.py` de B, du 10/12 à 04 h 36.

Contrôles, à 06 h 03 :
- `python3 -B rounds/T21/A/essai_a.py` donne **Résultat : OK**. Il contient l'intégration avec B et `essai_b.py --avec-a`, qui donne
  **Résultat : OK**.
- `tools/verif_studio.py` donne **OK** sur les écrans Projets et App.Formulas, régénérés dans `rounds/T22/A/sortie/` par
  `python3 -B rounds/T22/A/genere_a.py`.
- La liste brute des changements est dans `rounds/T22/A/sortie/changements_v10.txt`.

## 1. Points ouverts du tour 2 : fermés
| Point | Fait | Où |
|---|---|---|
| Retour d'Annuler ou de « Revenir au projet » sur l'onglet d'origine | Fait, local à A. La vue passe `locMajOnglet: locOnglet` à `Scr_ProjMaj`. Son OnVisible le pose ; il vaut « dates » après « Poser les dates » ou s'il est inconnu. Annuler, « Revenir au projet » et le fil d'Ariane y reviennent. Après Enregistrer, on revient toujours sur « Journal ». `poser_dates` ne change pas : l'essai de B reste vert. | `Scr_ProjMaj` (OnVisible ; OnSelect de `pmj_btnAnnuler`, `pmj_btnRetour`, `pmj_btnDeRetour`, `pmj_btnFil0`, `pmj_btnFil1`) ; `Scr_Projets` (`prj_btnVuMaj`, `prj_btnVuDepot` : OnSelect) |
| TR1 l. 36 « C 2 » | Corrigé : A 3, B 10, C 3, D 13 (centimes réels, décision 2) | `rounds/T22/A/TR1.md` |
| « 1 baisse » cliquable (F4) | Fait. Dans la ligne « Estimation revue » du panneau Total HELORA, la ligne « 12 projets, budget … · 11 hausses … · 1 baisse … » ouvre `Navigate(Scr_ProjFile, ScreenTransition.None, {locFilOnglet: "ecart", locFilEcarts: true})`, avec `gProj.Vue = "file"`. C'est l'entrée de B. Surface transparente, dernier enfant de la galerie (leçon 3), survol translucide, nom accessible, info-bulle. | `Scr_Projets` : nouveau `prj_btnGrMEcarts` (dans `prj_galMontants`) |
| « Projet Par » | Lot suivant (décision 7). `TProj` ne change pas. | — |

Essais ajoutés pour ces points :
- le lien n'existe que sur la ligne Estimation, et il navigue avec le bon contexte ;
- Annuler revient sur « justif », « dates » et « journal » selon l'onglet de départ ;
- « Revenir au projet » après « Poser les dates » revient sur « dates », avec `locRetour = planning`.

## 2. Écrans à recoller (v10 → T22)
| Écran | Changé | Par |
|---|---|---|
| `Scr_Projets` | oui | A |
| `Scr_ProjMaj` | oui | A |
| `Scr_ProjPlanning` | oui | B |
| `Scr_ProjAtlas` | oui | B |
| `Scr_ProjFile` | oui | B |
| `Scr_ProjParam` | **non** | — |
| Écrans de v9 (Locaux, etc.) | **non** | — |

**App.Formulas** : à recoller en entier, en français (`App.Formulas.fr.pfx` régénéré).

## 3. App.Formulas : formules nommées changées depuis v10
**Nouvelles (A)**

| Formule | Rôle |
|---|---|
| `ProjDatesKo(p: TProj): Boolean` | dates incohérentes |
| `ProjDatesTexte(p: TProj): Text` | texte des dates incohérentes |
| `ProjCherche(q: Text): TProjs` | recherche « Aller à » |
| `ProjErreurSaisie(s: Text, typ: Text): Text` | erreur d'une case, en clair |
| `ProjEurExact(v: Number): Text` | montant au centime |
| `ProjSeuilTexte(cle: Text): Text` | seuil par défaut ou modifié |

**Modifiées (A)**

| Formule | Changement |
|---|---|
| `ProjRegle` | C : fin avant le début |
| `ProjRegleMotif` | A, B, C au centime ; motif des dates |
| `ProjRegleTexte` | C : « ou fin avant le début » ; A, B : `ProjSeuilTexte` |
| `ProjEcartTexte` | au centime |
| `ProjFraicheur` | « du … au … pour n/N projets » |
| `ProjValJournal` | au centime |
| `ProjNatures` | aide de « Changement de phase » |

**De B** : `FilCharger` (nouvelle), `FilOnglets` (modifiée).

`TProj` et `TProjs` ne changent pas.

## 4. Contrôles changés depuis v10 (écrans de A)

### Scr_Projets
- **Nouveaux** :
  - `prj_rectProjRes`, `prj_lblProjResT`, `prj_lblProjResFermer` ;
  - `prj_galProjRes`, avec `prj_rectProjResSep`, `prj_lblProjResV`, `prj_lblProjResL`, `prj_btnProjRes` ;
  - `prj_btnGrMEcarts`, dans `prj_galMontants`.
- **Modifiés** :

| Contrôle | Propriétés |
|---|---|
| écran | OnHidden |
| `prj_txtAller` | OnChange, HintText, AccessibleLabel |
| `prj_lblIndice` | Text, Color, Height, Visible |
| `prj_rectIndice` | Height, Visible |
| `prj_lblSous` | Text, Tooltip |
| `prj_lblTabNom` | Text |
| `prj_lblTabSous` | Text |
| `prj_lblTabMarq` | Visible |
| `prj_btnVue3` | HoverFill, PressedFill |
| `prj_galMontants` | Items |
| `prj_lblGrPied` | Text |
| `prj_lblLiSous` | Text |
| `prj_btnLiLigne` | OnSelect |
| `prj_lblVuFM` | Width |
| `prj_rectVuProv` | Visible |
| `prj_lblVuProv` | Visible |
| `prj_lblVuMV` | Text, Tooltip |
| `prj_galDates` | Items |
| `prj_galJournal` | Items |
| `prj_lblJoEnt2` | Text, Tooltip |
| `prj_btnVuMaj` | OnSelect |
| `prj_btnVuDepot` | OnSelect, AccessibleLabel |
| `prj_lblVuDepot` | Text |

### Scr_ProjMaj
- **Nouveaux** :
  - `pmj_lblCalcBloque`, `pmj_lblCalcNotes`, `pmj_lblCalcPoints` (cachés) ;
  - `pmj_lblSavoir` ;
  - `pmj_rectProjRes`, `pmj_lblProjResT`, `pmj_lblProjResFermer`, `pmj_galProjRes` (avec `pmj_rectProjResSep`, `pmj_lblProjResV`,
    `pmj_lblProjResL`, `pmj_btnProjRes`).
- **Modifiés** :

| Contrôle | Propriétés |
|---|---|
| écran | OnVisible, OnHidden (nouvelle propriété) |
| `pmj_txtAller` | OnChange, HintText, AccessibleLabel |
| `pmj_lblIndice` | Text, Color, Height, Visible |
| `pmj_rectIndice` | Height, Visible |
| `pmj_lblRes` | Text |
| `pmj_lblManque` | Text, Color |
| `pmj_btnEnregistrer` | OnSelect, DisplayMode, TabIndex |
| `pmj_fondEnregistrer` | Fill |
| `pmj_lblEnregistrer` | Color |
| `pmj_btnAnnuler` | OnSelect, TabIndex |
| `pmj_btnRetour` | OnSelect |
| `pmj_btnDeRetour` | OnSelect |
| `pmj_btnFil0` | OnSelect |
| `pmj_btnFil1` | OnSelect |
| `pmj_lblA0` à `pmj_lblA3` | Text |
| `pmj_lblCaPhase` | Text |
| `pmj_txtMotif` | HintText, TabIndex |
| `pmj_galNat`, `pmj_txtFichier`, `pmj_txtDateF`, `pmj_txtEvt`, `pmj_btnRepris`, `pmj_txtBudget`, `pmj_txtEstim`, `pmj_txtEngage`, `pmj_txtFacture`, `pmj_ddPhase`, `pmj_txtDebut`, `pmj_txtFin`, `pmj_btnRejouer` | TabIndex seulement |

Les écrans de B : voir `rounds/T22/B/TR2.md` §3 (et `changements_v10.txt`).

## 5. À vérifier en aperçu dans Studio, après le collage
1. **`pmj_lblCalcPoints.Text`** : pas d'erreur. La formule passe à `ProjRegle` un `Patch` d'une ligne de colProj, de type TProj. Repli au
   §6.
2. **`ProjCherche`** : pas d'erreur de type (rend un `TProjs` trié).
3. **Aller à, dans le pilotage :**
   - « 151 » ouvre 000151 sur « Dates et suivi », avec le message « Projet ouvert dans Jolimont … » ;
   - « urgences » donne une liste de 11 projets ;
   - « 24/3001202 » donne 000021 et 000139 ;
   - « zzzz » donne l'indice « Aucun projet. … » ;
   - l'aide sous le champ couvre la barre des vues sans la chevaucher.
4. **Mise à jour** (sur TEST, avant sa corbeille) :
   - Début 01/01/2027 et Fin 31/12/2026 : refusés, avec « À corriger : Fin (31/12/2026) avant le Début (01/01/2027). » ;
   - « abc », « -5 » et 31/02 : « 3 saisies à corriger » ;
   - phase et dates sous « Changement de phase » : « Prêt à enregistrer. » en vert ;
   - « À savoir, sans blocage » neutre, en alerte si le projet entre à un point.
5. **Clavier** : Tab depuis le motif va à Annuler (TabIndex 1 à 16). Si l'appli traite les TabIndex > 0 comme 0, l'ordre reste visuel :
   le noter pour le lot suivant (conteneur).
6. **Annuler** depuis la mise à jour revient sur l'onglet de départ. Après Enregistrer : « Journal », avec la ligne écrite au centime
   (« 1 234,56 € ») et « · événement du … » à l'en-tête.
7. **Pilotage :**
   - sous-titre « suivi budgétaire du 07/12/2026 au 08/12/2026 pour 70/119 projets » ;
   - Jolimont : « … pour 18/25 projets » et « · points B 5 · D 4 » ;
   - Budget : « sur 57 des 119 projets · 62 sans budget » ;
   - point C = 3, avec « facturé 6 740,31 € > engagé 6 740,30 € » ;
   - un clic sur « … · 1 baisse … » ouvre les 12 écarts de la File ;
   - les marqueurs restent avec un projet ouvert (« CHJ · projet ouvert »).
8. **Lenteur** (leçon 7) : relever le temps d'analyse au collage de `Scr_ProjMaj`. Les formules lourdes sont calculées une fois, dans
   des étiquettes cachées : environ 28 700 caractères pour les grosses formules, contre 32 900 en v10.

## 6. Repli D12 (si le point 5.1 est en erreur)
Remplacer **seulement** `pmj_lblCalcPoints.Text` par `=""`.

Effet :
- « À savoir » garde le constat d'écart, l'effacement et la pièce reprise ;
- les messages, « Prêt à enregistrer » et Enregistrer ne changent pas ;
- la phrase « après enregistrement : point … » disparaît, et « À savoir » reste en couleur neutre.

L'essai joue ce repli (test « repli D12 »).

## 7. Questions pour Anand (rien ne bloque la publication)
1. **Droits** : journal en ajout seul (« Ajouter et lire ») et « MIHA - Paramètres » aux administrateurs, avant toute annonce aux
   encodeurs (décision 6, F2, D10).
2. **« Suivi budgétaire au » et « Source du suivi »** : MIHA les écrit-il lors d'un « Contrôle budgétaire » ? Sinon, « Aucun suivi »
   reste après un report fait dans MIHA (D13, EXP 11).
3. **Montant négatif** : le texte « montant négatif refusé : saisissez le nouveau cumul » convient-il ? Cela réglerait la question de la
   note de crédit (F10).
4. **Seuil de baisse** : en faut-il un ? Ce serait une ligne de « MIHA - Paramètres » ; aucun n'est codé (F5, MAN R7).
5. **« Projet Par »** : que contient la colonne ? Afficher le gestionnaire et « Mes projets » au lot suivant (décision 7).
6. **Nature « Avenant »** et sa référence de pièce (BEA R11) ; **N° FM** journalisé dans MIHA (EXP 6).

## Résumé (10 lignes)
1. Tour 3 fermé : retour sur l'onglet d'origine après Annuler ou « Revenir au projet », « 1 baisse » cliquable, TR1 corrigé (C = 3).
2. Écrans à recoller : `Scr_Projets` et `Scr_ProjMaj` (A) ; Planning, Atlas, File (B) ; `Scr_ProjParam` et les écrans de v9 inchangés.
3. App.Formulas (A) : 6 nouvelles (`ProjDatesKo`, `ProjDatesTexte`, `ProjCherche`, `ProjErreurSaisie`, `ProjEurExact`, `ProjSeuilTexte`).
4. App.Formulas (A) : 7 modifiées (`ProjRegle`, `ProjRegleMotif`, `ProjRegleTexte`, `ProjEcartTexte`, `ProjFraicheur`, `ProjValJournal`, `ProjNatures`) ; `TProj` inchangé.
5. `Scr_Projets` : 9 contrôles nouveaux (recherche, lien des écarts) et 23 modifiés ; liste exacte au §4.
6. `Scr_ProjMaj` : 12 contrôles nouveaux (3 étiquettes cachées, « À savoir », recherche) et 33 modifiés (dont 13 par leur seul TabIndex).
7. Essais : `essai_a.py` OK, `essai_b.py --avec-a` OK, `verif_studio` OK (06 h 03, avec B de 04 h 36).
8. À vérifier en aperçu : le `Patch` de `pmj_lblCalcPoints`, `ProjCherche`, Tab depuis le motif, les textes du §5.
9. Repli D12 : vider seulement `pmj_lblCalcPoints.Text` (`=""`).
10. Questions pour Anand : droits, écriture de « Suivi budgétaire au », montant négatif, seuil de baisse, « Projet Par », avenant et N° FM.
