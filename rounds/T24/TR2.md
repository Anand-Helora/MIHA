# T24 — Table ronde 2 : désaccords tranchés et liste finale des changements (10/12/2026)

Appli MIHA, écran `Scr_LocauxTB` (phase 1, collé dans Studio, non publié). Même équipe ECC que TR1, cinq membres :
`product-lens` (PL), `healthcare-reviewer` (HC), `a11y-architect` (AX), `dashboard-builder` et `click-path-audit` (DB),
`code-reviewer` (CR).

**Lu pour cette table ronde.**
- `rounds/T24/CONSIGNE_TR.md` en entier, dont les décisions d'Anand de 08 h 18, l'enquête sur Constantinople,
  l'impossibilité de lire les totaux dans colBU (R42 de TR1 est faux sur ce point) et les décisions de 08 h 30 - 08 h 33.
- `rounds/T24/TR1.md` et `rounds/T24/ENQUETE_CON_382.md`.
- Le code F1 (`Scr_LocauxTB.yaml`, `Scr_Pole.yaml`, `Scr_Coupe.yaml`, section T23 de `App.Formulas.fr.pfx`).
- Les générateurs dans leur état de 08 h 31 : `rounds/T23/A/t23_a.py` (md5 `eef9f0ad…`), `rounds/T23/B/t23_b.py`
  (`d61da319…`), `tools/t23_phase1.py` (`76c5f875…`). Toutes les chaînes « avant » ci-dessous viennent de cet état.
- Les leçons de Studio de `rounds/T23/CONSIGNE.md` (1 à 8), plus les deux nouvelles : un modèle de galerie vide est
  évalué avec un ThisItem vide (toute division par une colonne de ThisItem se protège par `Max(…, 1)`) ; un enregistrement
  enrichi par AddColumns n'est pas accepté par un paramètre de type TLoc.

**Fait hors TR2 par le coordinateur (08 h 31), cité seulement.**
- Bouton Imprimer : `btn_cadre('Imprimer', 870, 62, 122, 36, …)` dans `haut()` de `t23_b.py`, `Print()`, icône `x_imprimer`.
- Retour au tableau depuis la coupe : `cou_fondTdb`, `cou_imgTdb`, `cou_lblTdb` et `cou_btnTdb`, ajoutés à `Scr_Coupe`
  par `tools/t23_phase1.py`, à gauche de « Carte d'identité » (X 660, Y 78, 170 × 40). Ils sont visibles si
  `gLocDepuisTB && gNav.Site = gLocNav.Site` ; `gLocDepuisTB` est posé dans `vers_coupe()`.

**À signaler au coordinateur sur ce travail.** Constaté en rejouant les essais sur des copies, avant tout changement de TR2.
- Le contrôle de B (`controle_t23b.py`) a 2 échecs et l'essai de C (`essai_t23.py`) en a 1 : `gLocDepuisTB` commence par
  `gLoc`, préfixe réservé à A, et n'est pas dans son contrat.
- Correction essayée : renommer en `gLtbDepuisTB` dans `t23_b.py` (2 fois, `vers_coupe()`) et `tools/t23_phase1.py`
  (5 fois). Avec les changements de TR2, le contrôle de B et l'essai de C disent alors « Résultat : OK ».
- Le drapeau n'est posé ni par `vers_etage()` ni par la recherche de l'en-tête (`ltb_txtAller`). Une coupe atteinte par
  l'étage ne montre donc pas le bouton. C'est cohérent avec « l'étage plus tard ».

**Comment la liste a été vérifiée (aucun fichier du dépôt modifié, sauf ce TR2).** Les 69 remplacements ont été appliqués
à des copies dans `/tmp/t24tr2/`. Chaque chaîne « avant » y est trouvée exactement le nombre de fois indiqué. Sur les
copies :
- **Essai de A** (`essai_t23a.py`) :
  - syntaxe, analyse par l'interpréteur (81/81), contrôle Studio, contrat et règle « aucun nombre en dur » : OK ;
  - 14 attentes de texte changent, toutes voulues (section 4).
- **Contrôle de B** : OK une fois mises à jour 5 attentes (section 4) et le nom du drapeau corrigé.
- **Essai de C** : OK une fois sa règle des dates élargie à « Constat du » et le nom du drapeau corrigé.
- **Phase 1** (`t23_phase1.py`, rejouée vers `/tmp`) : `galerie_loc` passe (9 et 3 appels réécrits, comme avant) ;
  `tools/verif_studio.py` sur les trois écrans et `App.Formulas.en.pfx` : OK.
- **Nombre de contrôles et écrans touchés** : `Scr_LocauxTB` garde 291 contrôles, aucun n'est ajouté. `Scr_Coupe` n'est
  pas touché par TR2. Dans `Scr_Pole`, seules 2 propriétés changent.
- **Rendu mesuré** (`rendu_t23b.py`, Chromium, police Inter un peu plus large que Segoe UI) : 28 maquettes v4 et 4
  ajoutées (bloc A de Jolimont, « Données à vérifier » de Jolimont et de Constantinople, Kennedy). Résultat : 0 texte
  coupé. Trois premières formulations débordaient ; elles ont été écartées (changements 2, 8 et 10).

---

## 1. Ce qui change depuis TR1

**Décisions d'Anand de 08 h 30 - 08 h 33.**
- Bouton de retour sur la coupe : oui (D8). Il est fait.
- Imprimer : oui ; « Copier le résumé » : non (D5). Imprimer est fait.
- Tailles de texte à 11 au minimum : plus tard (R40).

**Constantinople : les 382 réponses sont vidées dans HEL-ISE (08 h 40).**
- **Jusqu'au calcul de cette nuit**, la liste BU garde les anciens totaux : « 382 » et « à confirmer » restent affichés.
  D'où les changements 1 et 2.
- **Après ce calcul**, Constantinople n'a plus de réponse en produits dangereux, RX et protection incendie. Le point
  calculé « à confirmer » tombe de lui-même, et Constantinople rejoint les sites « aucune réponse ».
- **Ce qui devient sans objet** : R5 et R6 (« dont 382 / 764 à confirmer » dans « À corriger » et dans la vignette), R8
  (lignes non cliquables), le compteur figé de R10 et la vue HEL-ISE de R11. Ils passent en « plus tard », à rouvrir
  seulement si un autre import uniforme apparaît.
- **Ce qui reste utile** : R1 et R7. Ils comptent aujourd'hui, et pour tout futur import uniforme.

**R42 (tuile).** Ce n'est pas faisable comme TR1 le proposait. `LocTuile()` lit déjà la dernière lecture du tableau
(`t23_a.py` l. 490-495). Seul le commentaire de `t23_b.py` (l. 219) est encore faux ; il est corrigé dans le changement 5.
Lire les totaux sans ouvrir le tableau demanderait de recoller `Scr_Garde` : c'est pour plus tard.

**Mesures qui ont tranché des choix de texte.** Les cases de risque font 70 px de large (RX) ou 72 px (amiante,
produits dangereux).
- « à confirmer » en 1re ligne mesure 73 px.
- « 382 réponses » en 2e ligne mesure 78 px.
- « 3 Oui sur 34 » et « aucune réponse » ne tiennent pas non plus.
- « 382 locaux » tient.

---

## 2. Désaccords de TR1 tranchés

| # | Sujet | Décision | Raison |
|---|---|---|---|
| D1 | Texte de la case « 382 » (R1) | **« 382 locaux », puis « à confirmer »** en couleur d'alerte (2e ligne inchangée). Dans la vue Risques : « 382 locaux à confirmer ». Sous la barre : « 382 / 1 420 à confirmer ». Pas de « 0 Oui ». | Plus aucun nombre seul (PL). Pas de fausse assurance par « 0 Oui » (HC). L'ordre choisi par HC (« à confirmer » en tête) ne tient pas en largeur : 73 px pour 70 (AX, mesuré). « 382 locaux à confirmer » se lit comme une phrase et n'affirme aucun risque. |
| D2 | Le mot « vide » (R3) | **Les cases gardent « vide »**, expliqué par la légende du pied. **Vue Risques** : « aucune réponse ». **Détails** : « aucune réponse sur N locaux » ; « sans réponse » remplace « non renseigné ». Même mot pour le lecteur d'écran. Protection incendie : « non encodé ». | « aucune réponse » ne tient pas dans 72 px. BIM accepte « vide » distinct de 0. Un seul mot partout ailleurs (RS). « non encodé » ne dit plus « pas de protection » (HC, RS). |
| D3 | Réponses « à confirmer » dans « À corriger » et dans la vignette (R5, R6) | **Ni mention ni second taux.** | Les 382 réponses sont vidées : après le calcul de cette nuit, il n'y a plus rien à confirmer. Si un autre import uniforme revient, la mention prévue par la Méthode sera à faire (plus tard). |
| D4 | Où rouvre la tuile (R15) | **À la dernière place du tableau** (`gLocNav`). Changement 5. | `gNav.Site` peut venir d'un autre métier. Le bouton de la coupe (Anand) revient déjà à `gLocNav` : la tuile fait de même. |
| D5 | Imprimer et copier (R28) | Tranché par Anand : Imprimer oui (fait), Copier non. | — |
| D6 | Jargon (R31) | **Nom clair à l'écran, sigle une fois.** « l'inventaire (HEL-ISE) » ; « Business Units (référentiel des étages) » dans le périmètre, visible à l'arrivée, et dans la Méthode. « calcul automatique de la nuit » à l'écran ; « flux » seulement dans la Méthode, où il est expliqué. « le BIM support » à la place du prénom. Changements 8 à 10. | Consensus de TR1, appliqué aux textes les plus vus. Les états rares passent en « plus tard ». |
| D7 | Onglet Changements (R35) | **Gardé, texte clair.** Changement 10. | Il dit maintenant ce qu'il ne voit pas, sans « NoraH V2 » ni « Heloise ». |
| D8 | Retour depuis la coupe (R16) | Tranché par Anand : bouton sur la coupe (fait) ; sur l'étage, plus tard. La tuile (R15) reste à faire. | Le chemin « Locaux » puis tuile, et celui de l'étage, doivent aussi retrouver la place. |
| D9 | « Données à vérifier » filtrées (R18) | **Au groupe : tous les points. Sur un site ou un bloc : ses points et ceux de tout le groupe.** Le sous-titre le dit. Changement 7. | Les points de tout le groupe (département vide, règle des 0, index) concernent chaque site. Le point « risques vides » (sans site) reste visible (piège 6 de CR). |
| D10 | Nombre de locaux par service (R23) | **Plus tard.** | L'index compte les fiches « Existe = Non » ; un nombre sur cette base contredirait les totaux (PL, HC). Question à Anand : calcul par le flux. |

---

## 3. Liste finale : 12 changements à faire maintenant (du plus utile au moins utile)

**Règles communes.**
- Aucun graphisme ni rendu changé : pas de nouveau contrôle, ni taille, ni couleur, ni position.
- Syntaxe invariante en-US : le texte des générateurs est déjà en-US, `T.to_fr` convertit.
- Chaque remplacement est un `str.replace` exact dans le fichier indiqué. Le nombre d'occurrences est 1, sauf mention.
- **Ordre d'application.**
  1. Remplacements de `t23_a.py`, puis de `t23_b.py`.
  2. Mises à jour des essais (section 4).
  3. `python3 -B rounds/T23/C/t23_c.py` (sortie par défaut `rounds/T23/C/sortie/`), puis `python3 -B tools/t23_phase1.py`.
  4. Recoller dans Studio `App.Formulas` (fr), `Scr_LocauxTB` et `Scr_Pole` (changement 5). `Scr_Coupe` ne change pas
     avec TR2.
- **Leçons de Studio.**
  - Aucune division ajoutée, donc pas de `Max(…, 1)` à prévoir.
  - Aucun nouvel appel `Loc*(ThisItem)` dans `ltb_galLieux` ni `ltb_galCor` (les formes fixes exigées par `galerie_loc`
    sont gardées). Les seules fonctions de A ajoutées dans une galerie prennent un texte ou un nombre (`LocSite(…Site)`,
    `LocNb`, `LocPluriel`, `LocFraction`).
  - Aucune variable de contexte nouvelle ; aucun rectangle cliquable nouveau.

### 1. Constantinople : le constat dit en clair que les 382 réponses ont été vidées

**Pourquoi.** Décision d'Anand (08 h 33) ; R10, R11 ; RS 2e, BIM 5, CS 9. Le constat actuel parle de « motif uniforme », de « drapeau calculé » et de « la décision d'Anand » ; il doit dire ce qui a été trouvé (enquête du 10/12) et fait (vidage à 08 h 40).

**À l'écran, avant → après.**

- Constat, avant : « … au relevé des Business Units (calcul de la nuit), motif uniforme (à confirmer) sur les étages de Constantinople, blocs A, P et T. Le drapeau calculé tombe dès qu'une réponse change sur un étage ; ce constat reste jusqu'à la décision d'Anand sur l'origine de ces valeurs. »
- Constat, après (pied des onglets Blocs et Risques de Constantinople, « Données à vérifier ») : « Constat du 10/12/2026, non recalculé : à Constantinople, les locaux créés le 09/12/2026 (ID 59007 à 59388) avaient tous « Non » (produits dangereux, RX) et un même degré de protection incendie. Réponses vidées le 10/12/2026 à 08 h 40, à la demande du responsable ; les totaux en tiendront compte au prochain calcul. » (315 caractères : 4 lignes dans « Données à vérifier », comme l'actuel).
- Point calculé de Constantinople : « amiante : 0 réponse, surface : 0 local mesuré : possible valeur posée en masse, origine à confirmer » devient « amiante : aucune réponse, surface : aucun local mesuré : réponses identiques, peut-être posées d'office à la création des fiches ; à vérifier » (plus de « 0 » pour un vide).
- Ni « 382 » ni « 30 » ne sont écrits dans le constat : l'essai de A (règle 4) refuse tout nombre en dur hors dates et identifiants ; le compte vivant reste dans le point calculé, qui tombera de lui-même après le calcul de la nuit.

**Où.** `rounds/T23/A/t23_a.py` (2 remplacements, chaînes recopiées à l'identique depuis le générateur).

1.1 — `t23_a.py`, DEFAUTS, point 1 « unif » (calculé).

Avant :

```python
    '") ; amiante : " & LocPluriel(s.AmR, "réponse", "réponses") & ", surface : " & LocPluriel(s.NSurf, "local mesuré", "locaux mesurés") & '
    '" : possible valeur posée en masse, origine à confirmer", "« + n à confirmer » à côté des réponses, jamais mêlé aux autres", Blank())))',
```

Après :

```python
    '") ; amiante : " & If(s.AmR = 0, "aucune réponse", LocPluriel(s.AmR, "réponse", "réponses")) & ", surface : " & If(s.NSurf = 0, '
    '"aucun local mesuré", LocPluriel(s.NSurf, "local mesuré", "locaux mesurés")) & " : réponses identiques, peut-être posées d\'office à la '
    'création des fiches ; à vérifier", "« + n à confirmer » à côté des réponses, jamais mêlé aux autres", Blank())))',
```

1.2 — `t23_a.py`, DEFAUTS, point 2 « unif-constat » (_constat).

Avant :

```python
    _constat(2, 'unif-constat', 'sécurité', 'CON', 'DateTime(2026, 12, 10, 0, 0, 0)', '10/12/2026',
             'au relevé des Business Units (calcul de la nuit), motif uniforme (à confirmer) sur les étages de Constantinople, blocs A, P et '
             'T. Le drapeau calculé '
             'tombe dès qu\'une réponse change sur un étage ; ce constat reste jusqu\'à la décision d\'Anand sur l\'origine de ces valeurs.',
             'les réponses de ces étages restent à vérifier, même si le drapeau calculé disparaît'),
```

Après :

```python
    _constat(2, 'unif-constat', 'sécurité', 'CON', 'DateTime(2026, 12, 10, 8, 40, 0)', '10/12/2026',
             'à Constantinople, les locaux créés le 09/12/2026 (ID 59007 à 59388) avaient tous « Non » (produits dangereux, RX) et un même '
             'degré de protection incendie. Réponses vidées le 10/12/2026 à 08 h 40, à la demande du responsable ; les totaux en tiendront '
             'compte au prochain calcul.',
             '« à confirmer » jusqu\'au prochain calcul de la nuit, puis « vide »'),
```

**Essai qui le prouve.**

- `rounds/T23/A/essai_t23a.py` l. 227 : ajouter les identifiants cités, `.replace('ID 59007 à 59388', 'IDENT').replace('ID 59004', 'IDENT').replace('ID 59006', 'IDENT')` (sinon la règle 4 échoue) ; l. 637-638 : nouveau texte du point calculé (ci-dessus).
- `rounds/T23/C/essai_t23.py` l. 558 : `re.search(r'relevé|contrôle|Constat du', ch)` (le constat raccourci n'a plus « relevé » ; « Constat du » est la marque posée par `_constat`, déjà contrôlée par l'essai de A).
- Studio : Constantinople, onglets Blocs et Risques (constat en pied), puis « Données à vérifier » : texte entier sur 4 lignes.

**Risque.** Texte daté écrit à la main : il reste vrai après le calcul de la nuit (trace) ; le garder ou le retirer ensuite est la question 2. Le champ Le du constat passe à 08 h 40 (seule la date s'affiche).

### 2. Cases de risque : plus jamais « 382 » seul

**Pourquoi.** R1, R7 ; D1 ; RS 2a, CS 9, BIM 5 ; bloquant tant que la liste BU garde les anciens totaux (jusqu'au calcul de cette nuit), et vrai pour tout futur import uniforme.

**À l'écran, avant → après.**

- Cases (Sites du groupe, Blocs de CON) : « 382 » / « à confirmer » devient « 382 locaux » / « à confirmer » (2e ligne inchangée, couleur d'alerte déjà prévue). Groupe : « 1 sur 1 » / « + 382 à confirmer » inchangé.
- Vue Risques de CON : « 382 à confirmer » devient « 382 locaux à confirmer » ; sous la barre, « 0 / 1 420 renseignés » (qui contredisait la barre) devient « 382 / 1 420 à confirmer ».

**Où.** `rounds/T23/A/t23_a.py`, `rounds/T23/B/t23_b.py` (3 remplacements, chaînes recopiées à l'identique depuis le générateur).

2.1 — `t23_a.py`, LocRisque, branche « rf », Cellule.

Avant :

```python
o - u = 0, LocNb(u) & " à confirmer", 
```

Après :

```python
o - u = 0, LocPluriel(u, "local", "locaux") & " à confirmer", 
```

2.2 — `t23_a.py`, LocRisque, branche des dangers, Cellule.

Avant :

```python
rep - u = 0, LocNb(u) & " à confirmer", 
```

Après :

```python
rep - u = 0, LocPluriel(u, "local", "locaux") & " à confirmer", 
```

2.3 — `t23_b.py`, vue_risques(), contrôle ltb_lblRisqN (couverture sous la barre).

Avant :

```python
{f'{P}_lblRisqN': lbl('=First(Split(ThisItem.Couv, " · ")).Value', 
```

Après :

```python
{f'{P}_lblRisqN': lbl('=If(ThisItem.RepNet = 0 && ThisItem.AConf > 0, LocFraction(ThisItem.AConf, ThisItem.N) & " à confirmer", First(Split(ThisItem.Couv, " · ")).Value)', 
```

**Formule produite (en-US, YAML assemblé).**

- `ltb_lblRisqN.Text` :

```
=If(ThisItem.RepNet = 0 && ThisItem.AConf > 0, LocFraction(ThisItem.AConf, ThisItem.N) & " à confirmer", First(Split(ThisItem.Couv, " · ")).Value)
```

**Essai qui le prouve.**

- `essai_t23a.py` l. 532 et l. 538 : attendu `'382 locaux à confirmer'`.
- `rounds/T23/B/controle_t23b.py` l. 279 : `tx(E, 'ltb_lblLieuPd', t_) == '82 locaux'` (la 2e ligne reste `'à confirmer'`).
- Mesure de rendu (Chromium, police Inter plus large que Segoe UI) : « 382 locaux » tient dans 70 px ; « à confirmer » en 1re ligne (choix de HC) mesurait 73 px pour 70 dans la colonne RX, « 382 réponses » 78 px : écartés.
- Studio, 1366 × 768, sombre et clair : Total HELORA (ligne CON), Constantinople (Blocs, Risques).

**Risque.** Faible : texte d'une fonction, champs de TLocRisque inchangés. Au-delà de 999 locaux « à confirmer » sur une seule ligne, le texte pourrait déborder (aucun cas dans les données).

### 3. Mots des risques : « non encodé », « 3 Oui sur 34 réponses », « aucune réponse », « sans réponse »

**Pourquoi.** R4, R2 et R3 (vue Risques) ; D2 ; CS 2c et 6, RS 5 ; HC : « aucun degré » affirme une absence de protection.

**À l'écran, avant → après.**

- Protection incendie, cases et vue Risques : « aucun degré » devient « non encodé » (CHN, CHL, KEN, CHW, CHT ; et CON après le calcul de cette nuit).
- Vue Risques, grand chiffre : « 3 sur 34 » devient « 3 Oui sur 34 réponses » ; « vide » devient « aucune réponse ».
- Détail : « vide : aucune réponse sur 1 009 locaux » devient « aucune réponse sur 1 009 locaux » ; « 3 Oui · 31 Non · 4 392 non renseigné » devient « 3 Oui · 31 Non · 4 392 sans réponse ».
- Lecteur d'écran : « (motif uniforme) » devient « (réponses identiques par étage) », « locaux non renseignés » devient « locaux sans réponse ».
- Les cases gardent « vide » (72 px ; légende en pied « « vide » : aucune réponse »).

**Où.** `rounds/T23/A/t23_a.py`, `rounds/T23/B/t23_b.py` (6 remplacements, chaînes recopiées à l'identique depuis le générateur).

3.1 — `t23_a.py`, LocRisque, branche « rf », Cellule.

Avant :

```python
o = 0, "aucun degré", o - u
```

Après :

```python
o = 0, "non encodé", o - u
```

3.2 — `t23_a.py`, LocRisque, branche des dangers, Detail (pas de réponse).

Avant :

```python
rep = 0, "vide : aucune réponse sur " & 
```

Après :

```python
rep = 0, "aucune réponse sur " & 
```

3.3 — `t23_a.py`, LocRisque, branche des dangers, Detail (réponses).

Avant :

```python
    '" · " & LocNb(a.N - rep) & " non renseigné"), 
```

Après :

```python
    '" · " & LocNb(a.N - rep) & " sans réponse"), 
```

3.4 — `t23_a.py`, LocRisque, Annonce (deux fois : « rf » et dangers) (remplacer les 2 occurrences).

Avant :

```python
" à confirmer (motif uniforme)"
```

Après :

```python
" à confirmer (réponses identiques par étage)"
```

3.5 — `t23_a.py`, LocRisque, branche des dangers, Annonce (lecteur d'écran).

Avant :

```python
"local non renseigné", "locaux non renseignés"
```

Après :

```python
"local sans réponse", "locaux sans réponse"
```

3.6 — `t23_b.py`, vue_risques(), contrôle ltb_lblRisqC (grand chiffre).

Avant :

```python
{f'{P}_lblRisqC': lbl('=First(Split(ThisItem.Cellule, " · ")).Value', xr, 2,
```

Après :

```python
{f'{P}_lblRisqC': lbl('=If(ThisItem.Etat = "vide", "aucune réponse", ThisItem.Cle <> "rf" && ThisItem.RepNet > 0, LocNb(ThisItem.Oui) & " Oui sur " & LocPluriel(ThisItem.RepNet, "réponse", "réponses"), First(Split(ThisItem.Cellule, " · ")).Value)', xr, 2,
```

**Formule produite (en-US, YAML assemblé).**

- `ltb_lblRisqC.Text` :

```
=If(ThisItem.Etat = "vide", "aucune réponse", ThisItem.Cle <> "rf" && ThisItem.RepNet > 0, LocNb(ThisItem.Oui) & " Oui sur " & LocPluriel(ThisItem.RepNet, "réponse", "réponses"), First(Split(ThisItem.Cellule, " · ")).Value)
```

**Essai qui le prouve.**

- `essai_t23a.py` : l. 523 et 526 (`… sans réponse`), l. 533 (`'0 Oui · 382 Non, dont 382 à confirmer · 1 038 sans réponse'`), l. 534-535 (`… (réponses identiques par étage), 1 038 locaux sans réponse`), l. 540 (`'Amiante : 1 Oui sur 2 réponses, 821 locaux sans réponse'`), l. 544 (`'aucune réponse sur 736 locaux'`), l. 545 (`'non encodé'`).
- `controle_t23b.py` l. 262 : attendu `('1 Oui sur 1 réponse', '+ 382 à confirmer')`.
- Studio : Jolimont puis Lobbes, onglet Risques ; Total HELORA, colonne Protection incendie.

**Risque.** Faible : Etat inchangé, donc couleurs et italique inchangés ; « non encodé » (10 caractères) tient dans 80 px (mesuré).

### 4. CHJ, bloc A, N00 : 67 au tableau, 201 sur l'écran de l'étage, dit en clair

**Pourquoi.** R12 (les trois profils) ; fait nouveau : `Scr_Etage` compte toutes les fiches et grise celles dont « Existe? » vaut Non (`v10/screens/Scr_Etage.yaml` l. 536). Libellé côté tableau, sans toucher à l'écran commun.

**À l'écran, avant → après.**

- Pied de l'onglet Étages d'un bloc : « 11 étages sans local sur 12. » est suivi de « L'écran de l'étage liste toutes ses fiches, y compris celles marquées comme non existantes (nom en gris) : son nombre de locaux peut donc dépasser la colonne Locaux, qui ne compte que les locaux existants. » (deux lignes, mesuré sans coupure).

**Où.** `rounds/T23/B/t23_b.py` (1 remplacement, chaînes recopiées à l'identique depuis le générateur).

4.1 — `t23_b.py`, vue_lieux(), contrôle ltb_lblLieuxPied1, branche « bloc ».

Avant :

```python
                                   'CountRows(e) & "."))))',  # Studio 10/12
```

Après :

```python
                                   'CountRows(e) & ".") & " L\'écran de l\'étage liste toutes ses fiches, y compris celles marquées comme non existantes (nom en '
                                   'gris) : son nombre de locaux peut donc dépasser la colonne Locaux, qui ne compte que les locaux existants.")))',  # Studio 10/12
```

**Essai qui le prouve.**

- Rendu ajouté « Jolimont, bloc A, étages » : 0 texte coupé.
- Studio : Jolimont, clic sur la ligne du bloc A (changement 6), pied ; puis N00 : l'écran de l'étage dit 201.

**Risque.** Nul sur le code (texte d'un contrôle existant de deux lignes).

### 5. La tuile rouvre le tableau là où on l'a laissé

**Pourquoi.** R15 ; D4 ; CS 4b, RS 6, BIM 8. Le bouton de retour de la coupe (fait hors TR2) revient déjà à la même place ; la tuile doit faire de même pour le chemin « Locaux » puis tuile, et pour l'étage (son bouton est pour plus tard).

**À l'écran, avant → après.**

- Rien de visible ne change ; le nom accessible dit « Tableau de bord des locaux, rouvert sur CHJ bloc A : … » ou « tout le groupe » à la première ouverture.

**Où.** `rounds/T23/B/t23_b.py` (3 remplacements, chaînes recopiées à l'identique depuis le générateur).

5.1 — `t23_b.py`, commentaire de TUILE_SOUS.

Avant :

```python
# sous-titre de la tuile : LocTuile() de A, lue dans colBU de la garde (sans LocCharger) ; vide si colBU est vide
```

Après :

```python
# sous-titre de la tuile : LocTuile() de A, chiffres de la dernière lecture du tableau ; vide avant la première ouverture (colBU de la
# garde n'a pas les colonnes des totaux : CONSIGNE_TR T24, 08 h 18)
```

5.2 — `t23_b.py`, ecran(), Scr_Pole, contrôle pol_btnTdb, OnSelect.

Avant :

```python
{'pol_btnTdb': bouton(1062, 680, 284, 76, '=Set(gLoc, LocNav0()); Set(gMsg, ""); 
```

Après :

```python
{'pol_btnTdb': bouton(1062, 680, 284, 76, '=Set(gMsg, ""); 
```

5.3 — `t23_b.py`, ecran(), Scr_Pole, contrôle pol_btnTdb, AccessibleLabel.

Avant :

```python
'="Tableau de bord des locaux, tout le groupe : " & ' + TUILE_SOUS,
```

Après :

```python
'="Tableau de bord des locaux, " & If(IsBlank(gLoc.Site), "tout le groupe", "rouvert sur " & gLoc.Site & If(IsBlank(gLoc.Bloc), "", '
                                  '" bloc " & gLoc.Bloc)) & " : " & ' + TUILE_SOUS,
```

**Formule produite (en-US, YAML assemblé).**

- `pol_btnTdb.OnSelect` :

```
=Set(gMsg, ""); Navigate(Scr_LocauxTB, ScreenTransition.None)
```

**Essai qui le prouve.**

- `controle_t23b.py` l. 234-235 : poser `P.rt.glob['gLocNav'] = {'Site': 'CHJ', 'Bloc': 'A', 'Vue': 'risques'}` avant le clic sur la tuile et attendre `gLocNav` inchangé (au lieu de la remise à zéro).
- Studio : tuile, Jolimont, bloc A, onglet Risques ; fil « Locaux » ; tuile : retour sur « Jolimont · bloc A », onglet Risques. Première ouverture de la session : Total HELORA (LocCharger pose LocNav0).

**Risque.** Scr_Pole à recoller (il l'est déjà dans F1). Si la dernière place est un site devenu vide, l'état « Aucun local existant » s'affiche (état déjà prévu).

### 6. Un clic sur la ligne d'un bloc montre ses étages ; « Coupe » devient le lien

**Pourquoi.** R17 ; CS 4c, RS 6, BIM 8 : le même geste doit faire la même chose à tous les niveaux ; on ne sort du tableau que par un lien qui le dit.

**À l'écran, avant → après.**

- Onglet Blocs : le lien « Étages » devient « Coupe » ; pied « Clic sur un bloc : sa coupe, bloc choisi ; « Étages » : ses étages ici. » devient « Clic sur un bloc : ses étages ; « Coupe » : la coupe du site, bloc choisi. ».
- À corriger : un clic sur un bloc ouvre ses étages à corriger (plus la coupe) ; pied « Clic : la coupe du bloc. » devient « Clic : ses étages à corriger. ». « Ouvrir la coupe » reste en tête du panneau d'un site et d'un bloc.

**Où.** `rounds/T23/B/t23_b.py` (9 remplacements, chaînes recopiées à l'identique depuis le générateur).

6.1 — `t23_b.py`, CLIC_LIEU (ltb_btnLieu, OnSelect).

Avant :

```python
"bloc", {vers_coupe()}, "etage", {vers_etage()})')
```

Après :

```python
"bloc", {ALLER_BLOC.format(s="ThisItem.Site", b="ThisItem.Bloc")}, "etage", {vers_etage()})')
```

6.2 — `t23_b.py`, vue_lieux(), annonce (AccessibleLabel de ltb_btnLieu).

Avant :

```python
"bloc", "Ouvrir la coupe, bloc " & ThisItem.Bloc & " choisi", "Ouvrir l\'étage")')
```

Après :

```python
"bloc", "Voir ses étages", "Ouvrir l\'étage")')
```

6.3 — `t23_b.py`, vue_lieux(), contrôle ltb_lblLieuEt (texte du lien).

Avant :

```python
{f'{P}_lblLieuEt': lbl('="Étages"', 
```

Après :

```python
{f'{P}_lblLieuEt': lbl('="Coupe"', 
```

6.4 — `t23_b.py`, vue_lieux(), commentaire au-dessus de ltb_btnLieu.

Avant :

```python
        # surface de clic de la ligne : site -> ses blocs ; bloc -> la coupe (bloc choisi) ; étage -> l'écran Étage. Le lien « Étages »
        # d'un bloc (ses étages ici) a sa propre surface, après celle de la ligne (au premier plan) et hors de sa largeur.
```

Après :

```python
        # surface de clic de la ligne : site -> ses blocs ; bloc -> ses étages ici ; étage -> l'écran Étage (T24, R17). Le lien « Coupe »
        # d'un bloc (la coupe, bloc choisi) a sa propre surface, après celle de la ligne (au premier plan) et hors de sa largeur.
```

6.5 — `t23_b.py`, vue_lieux(), contrôle ltb_btnLieuEt (OnSelect et AccessibleLabel).

Avant :

```python
'=' + ALLER_BLOC.format(s='ThisItem.Site', b='ThisItem.Bloc'),
                                  '="Étages du bloc " & ThisItem.Bloc & " : locaux, surfaces, remplissage et risques par étage"',
```

Après :

```python
'=' + vers_coupe(),
                                  '="Ouvrir la coupe du site, bloc " & ThisItem.Bloc & " choisi"',
```

6.6 — `t23_b.py`, vue_lieux(), contrôle ltb_lblLieuxPied2, branche « site ».

Avant :

```python
"site", "Clic sur un bloc : sa coupe, bloc choisi ; '
                                   f'« Étages » : ses étages ici. ", 
```

Après :

```python
"site", "Clic sur un bloc : ses étages ; '
                                   f'« Coupe » : la coupe du site, bloc choisi. ", 
```

6.7 — `t23_b.py`, vue_corriger(), contrôle ltb_btnCor, OnSelect.

Avant :

```python
"bloc", {vers_coupe()}, {vers_etage()})',
```

Après :

```python
"bloc", {ALLER_BLOC.format(s="ThisItem.Site", b="ThisItem.Bloc")}, {vers_etage()})',
```

6.8 — `t23_b.py`, vue_corriger(), contrôle ltb_btnCor, AccessibleLabel.

Avant :

```python
"bloc", "Ouvrir la coupe", "Ouvrir l\'étage")',
```

Après :

```python
"bloc", "Voir ses étages à corriger", "Ouvrir l\'étage")',
```

6.9 — `t23_b.py`, vue_corriger(), contrôle ltb_lblCorPied.

Avant :

```python
'"la coupe du bloc."))', 
```

Après :

```python
'"ses étages à corriger."))', 
```

**Essai qui le prouve.**

- `controle_t23b.py` l. 209-214 : d'abord `E.clic('ltb_btnLieuEt', a)` (lien « Coupe ») : `Scr_Coupe`, gNav CHJ / A / N00, `gLocDepuisTB` vrai ; puis `E.clic('ltb_btnLieu', a)` : niveau bloc, Bloc = A, aucune navigation.
- `tools/t23_phase1.galerie_loc` : passe (9 et 3 appels réécrits, comme avant) ; le drapeau du coordinateur suit `vers_coupe()` : il est posé par `ltb_btnLieuEt` et `ltb_btnCoupe` (vérifié dans le YAML produit).
- Studio : Jolimont, clic sur la ligne A : ses étages ; « Coupe » : coupe avec le bouton « Tableau de bord » ; À corriger du groupe, clic sur « Constantinople · bloc T » : ses étages.

**Risque.** Faible : aucune nouvelle surface de clic ; l'ordre des contrôles de la galerie ne change pas (règle 3 respectée).

### 7. « Données à vérifier » : les points du site ouvert, sans « L'écran affiche », un clic vers le bon onglet

**Pourquoi.** R18, R19, R20 ; D9 ; CS 7, RS 7, BIM 6 et 9.

**À l'écran, avant → après.**

- Au groupe : 20 points (inchangé). Sur un site : ceux du site et ceux de tout le groupe (sonde : CHJ 8, CON 8, CHW 7, KEN 7) ; le bouton et le titre disent ce nombre ; sous-titre « Constantinople et points communs à tout le groupe. Clic sur un point : le lieu concerné. ».
- Les lignes « L'écran affiche : … » sont masquées (le texte reste dans les données, pour les essais) ; « calculé à l'ouverture » devient « d'après les totaux de la nuit ».
- Clic : un point de sécurité ouvre Risques, un constat daté ouvre Blocs (où il est affiché), les autres À corriger.

**Où.** `rounds/T23/B/t23_b.py` (9 remplacements, chaînes recopiées à l'identique depuis le générateur).

7.1 — `t23_b.py`, constante VERIF, sous CONSTATS.

Avant :

```python
CONSTATS = 'Filter(colLocDefauts, Site = gLoc.Site && !IsBlank(Le))'

```

Après :

```python
CONSTATS = 'Filter(colLocDefauts, Site = gLoc.Site && !IsBlank(Le))'
# « Données à vérifier » (T24, R18, D9) : au groupe, tous les points ; sur un site ou un bloc, ceux du site et ceux de tout le groupe
VERIF = 'Filter(colLocDefauts, IsBlank(gLoc.Site) || IsBlank(Site) || Site = gLoc.Site)'

```

7.2 — `t23_b.py`, haut(), nv (compte du bouton ltb_btnVerifier).

Avant :

```python
    nv = 'CountRows(colLocDefauts)'

```

Après :

```python
    nv = f'CountRows({VERIF})'

```

7.3 — `t23_b.py`, panneaux(), contrôle ltb_lblOvT.

Avant :

```python
"Données à vérifier · " & CountRows(colLocDefauts), {met}
```

Après :

```python
"Données à vérifier · " & CountRows({VERIF}), {met}
```

7.4 — `t23_b.py`, panneaux(), contrôle ltb_lblOvS, branche « verifier ».

Avant :

```python
f'=If({ver}, "Calculés à l\'ouverture sur les totaux de la nuit, puis constats datés. Clic : le lieu concerné.", {met}, 
```

Après :

```python
f'=If({ver}, If(IsBlank(gLoc.Site), "Tout le groupe", LocSite(gLoc.Site).Nom & " et points communs à tout le groupe") & ". Clic sur un point : le lieu concerné.", {met}, 
```

7.5 — `t23_b.py`, panneaux(), galerie ltb_galVer, Items.

Avant :

```python
gal(f'{P}_galVer', '=Sort(colLocDefauts, Ordre)', 
```

Après :

```python
gal(f'{P}_galVer', f'=Sort({VERIF}, Ordre)', 
```

7.6 — `t23_b.py`, panneaux(), contrôle ltb_lblVerLe.

Avant :

```python
"calculé à l\'ouverture"
```

Après :

```python
"d\'après les totaux de la nuit"
```

7.7 — `t23_b.py`, panneaux(), contrôle ltb_lblVerAff (masqué ; le texte reste pour les essais).

Avant :

```python
132, 78, 600, 30, 9, '=gPal.Encre2',
```

Après :

```python
132, 78, 600, 30, 9, '=gPal.Encre2', Visible='=false',
```

7.8 — `t23_b.py`, panneaux(), contrôle ltb_btnVer, OnSelect.

Avant :

```python
f'Vue: "corriger"}})); UpdateContext({{locLtbPanneau: ""}}))',
```

Après :

```python
f'Vue: If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")}})); '
                                            f'UpdateContext({{locLtbPanneau: ""}}))',
```

7.9 — `t23_b.py`, panneaux(), contrôle ltb_btnVer, AccessibleLabel.

Avant :

```python
'If(IsBlank(ThisItem.Bloc), "", " bloc " & ThisItem.Bloc))', HoverFill
```

Après :

```python
'If(IsBlank(ThisItem.Bloc), "", " bloc " & ThisItem.Bloc) & ", onglet " & If(ThisItem.Famille = "sécurité", "Risques", '
                               '!IsBlank(ThisItem.Le), "Blocs", "À corriger"))', HoverFill
```

**Formule produite (en-US, YAML assemblé).**

- `ltb_galVer.Items` :

```
=Sort(Filter(colLocDefauts, IsBlank(gLocNav.Site) || IsBlank(Site) || Site = gLocNav.Site), Ordre)
```
- `ltb_btnVer.OnSelect` :

```
=If(IsBlank(ThisItem.Site), false, Set(gLocNav, Patch(gLocNav, {Site: ThisItem.Site, Bloc: Coalesce(ThisItem.Bloc, ""), Vue: If(ThisItem.Famille = "sécurité", "risques", !IsBlank(ThisItem.Le), "lieux", "corriger")})); UpdateContext({locLtbPanneau: ""}))
```

**Essai qui le prouve.**

- Sonde (interpréteur, vraies sommes) : comptes ci-dessus. Rendus ajoutés « Jolimont » et « Constantinople, données à vérifier » : 0 texte coupé.
- Studio : Constantinople, « Données à vérifier 8 », clic sur le constat : onglet Risques, constat en pied ; Jolimont, clic sur le constat des locaux sans BU : onglet Blocs.

**Risque.** Les 5 points communs au groupe apparaissent sur chaque site (choix D9). Une bande vide de 30 px reste sous chaque point (rendu inchangé, voulu).

### 8. Textes les plus vus, sans jargon ni renvoi interne

**Pourquoi.** R31, R32, R36 ; D6 ; CS 6, RS 8, BIM 9. « Business Units » est expliqué une fois à l'arrivée (périmètre, sous la liste des sites) et dans la Méthode ; « flux » ne reste visible que dans la Méthode, où il est expliqué.

**À l'écran, avant → après.**

- Sous-titre : « … par le flux de nuit · locaux « Existe = Oui » de HEL-ISE » devient « … par le calcul automatique de la nuit · locaux existants de l'inventaire (HEL-ISE) ».
- En-tête « Remplissage / champs r / a » devient « Remplissage / remplis / total » ; « aucun local « Existe = Oui » dans HEL-ISE » devient « aucun local existant dans l'inventaire ».
- Périmètre : « 24 sites structurés dans les Business Units, dont 7 avec des locaux existants ; … » devient « 24 sites dans les Business Units (référentiel des étages), dont 7 avec des locaux ; … ».
- Panneau d'un site : « 18 blocs avec des locaux sur 23 dans les Business Units » devient « 18 sur 23 blocs ont des locaux » ; d'un bloc : « 12 étages dans les Business Units » devient « 12 étages ».
- Pied d'un site : « Pseudo-blocs NA, TOUS : hors comptes. » devient « Codes sans bloc réel (NA, TOUS) : aucun local rattaché. » (ou le nombre de locaux rattachés, comptés dans le site).
- Vignette « Calcul des totaux » : « à 00:00 · flux de nuit » devient « à 00:00 · calcul de la nuit ».
- Risques : « réponses encodées dans HEL-ISE » devient « … dans l'inventaire (HEL-ISE) » ; « réponses d'un motif uniforme … ; leur origine est à confirmer avant de s'y fier » devient « réponses identiques sur tout un étage …, à vérifier avant de s'y fier ».
- Étages d'un risque : « Étages dont la ligne BU compte au moins un Oui » devient « Étages où au moins un local est déclaré avec ce risque » (ou « a un degré de protection incendie ») ; « répartition des lignes BU, une par étage » devient « un total par étage ».
- Site sans local : « question pour Anand » devient « à trancher par le BIM support ».
- À corriger : « chantier » devient « à faire » ; « métré » devient « surfaces à mesurer » ; « inventaire entier (aucun champ) » devient « fiches entières à remplir » ; « métré, et réponses à confirmer » devient « à mesurer, réponses à confirmer » (« surfaces à mesurer, réponses à confirmer » mesurait 237 px pour 230).

**Où.** `rounds/T23/A/t23_a.py`, `rounds/T23/B/t23_b.py` (18 remplacements, chaînes recopiées à l'identique depuis le générateur).

8.1 — `t23_b.py`, haut(), contrôle ltb_lblSous (sous-titre).

Avant :

```python
'LocCalcTexte() & " par le flux de nuit · locaux « Existe = Oui » de HEL-ISE")',
```

Après :

```python
'LocCalcTexte() & " par le calcul automatique de la nuit · locaux existants de l\'inventaire (HEL-ISE)")',
```

8.2 — `t23_b.py`, tableau(), contrôle ltb_lblTabH4 (en-tête).

Avant :

```python
'="Remplissage" & Char(10) & "champs r / a"
```

Après :

```python
'="Remplissage" & Char(10) & "remplis / total"
```

8.3 — `t23_b.py`, tableau(), contrôle ltb_lblSansSous.

Avant :

```python
'="aucun local « Existe = Oui » dans HEL-ISE"
```

Après :

```python
'="aucun local existant dans l\'inventaire"
```

8.4 — `t23_a.py`, LocPerimetre (« Business Units » expliqué une fois, à l'arrivée).

Avant :

```python
LocPluriel(gLocGroupe.NbSites, "site structuré", "sites structurés") & '
    '" dans les Business Units, dont " & gLocGroupe.NbSitesAvec & " avec des locaux existants ; "
```

Après :

```python
LocPluriel(gLocGroupe.NbSites, "site", "sites") & '
    '" dans les Business Units (référentiel des étages), dont " & gLocGroupe.NbSitesAvec & " avec des locaux ; "
```

8.5 — `t23_b.py`, panneau_haut(), contrôle ltb_lblPanS, niveau « site ».

Avant :

```python
            '" · " & a.NbBlocsAvec & " blocs avec des locaux sur " & a.NbBlocs & " dans les Business Units", 
```

Après :

```python
            '" · " & LocNb(a.NbBlocsAvec) & " sur " & LocPluriel(a.NbBlocs, "bloc", "blocs") & If(a.NbBlocsAvec > 1, " ont", " a") & '
            '" des locaux", 
```

8.6 — `t23_b.py`, panneau_haut(), contrôle ltb_lblPanS, niveau « bloc ».

Avant :

```python
" étages dans les Business Units · clic sur un étage : l\'étage s\'ouvre"))')
```

Après :

```python
" étages · clic sur un étage : l\'étage s\'ouvre"))')
```

8.7 — `t23_b.py`, vue_lieux(), contrôle ltb_lblLieuxPied1, branche « site » : pseudo-blocs (R36).

Avant :

```python
If(IsEmpty(LocPseudos(gLoc.Site)), "", " Pseudo-blocs " & '
                                   f'Concat(LocPseudos(gLoc.Site), Bloc, ", ") & " : hors comptes."), {NIV} = "groupe", LocRisquesPhrase(), 
```

Après :

```python
If(IsEmpty(LocPseudos(gLoc.Site)), "", " Codes sans bloc réel (" & '
                                   f'Concat(LocPseudos(gLoc.Site), Bloc, ", ") & ") : " & With({{n: Sum(LocPseudos(gLoc.Site), N)}}, If(n = 0, '
                                   f'"aucun local rattaché.", LocPluriel(n, "local rattaché, compté", "locaux rattachés, comptés") & " dans le site, '
                                   f'pas dans les blocs."))), {NIV} = "groupe", LocRisquesPhrase(), 
```

8.8 — `t23_b.py`, vue_risques(), contrôle ltb_lblRisqH.

Avant :

```python
" · réponses encodées dans HEL-ISE, locaux existants"
```

Après :

```python
" · réponses encodées dans l\'inventaire (HEL-ISE), locaux existants"
```

8.9 — `t23_b.py`, vue_risques(), contrôle ltb_lblRisqPhrase.

Avant :

```python
" « à confirmer » : réponses d\'un motif uniforme (mêmes nombres pour produits '
                                   'dangereux, RX et protection incendie, aucun Oui) ; leur origine est à confirmer avant de s\'y fier.", ""))',
```

Après :

```python
" « à confirmer » : réponses identiques sur tout un étage (même nombre pour produits '
                                   'dangereux, RX et protection incendie, aucun Oui), à vérifier avant de s\'y fier.", ""))',
```

8.10 — `t23_b.py`, panneaux(), contrôle ltb_lblOvS, branche « risque ».

Avant :

```python
"Étages dont la ligne BU compte au moins " & '
                            'If(locLtbRisque = "rf", "un degré", "un Oui") & " (totaux de la nuit). Clic : l\'écran de l\'étage et ses locaux.")',
```

Après :

```python
"Étages où au moins un local " & '
                            'If(locLtbRisque = "rf", "a un degré de protection incendie", "est déclaré avec ce risque") & " (totaux de la nuit). '
                            'Clic : l\'écran de l\'étage.")',
```

8.11 — `t23_b.py`, panneaux(), contrôle ltb_lblREPied.

Avant :

```python
" · répartition des lignes BU, une par étage ; les locaux eux-mêmes sont sur 
```

Après :

```python
" · un total par étage ; les locaux eux-mêmes sont sur 
```

8.12 — `t23_b.py`, etats(), contrôle ltb_lblVideTx.

Avant :

```python
aucun local n\'y est encodé avec « Existe = Oui » dans HEL-ISE. Surfaces, remplissage et risques : '
                               f'sans objet, pas zéro. À inventorier, ou hors périmètre : question pour Anand.
```

Après :

```python
aucun local n\'y est encodé comme existant dans l\'inventaire (HEL-ISE). Surfaces, remplissage et risques : '
                               f'sans objet, pas zéro. À inventorier, ou hors périmètre : à trancher par le BIM support.
```

8.13 — `t23_b.py`, panneau_haut(), galerie ltb_galKpi, vignette « Calcul des totaux » (ligne D).

Avant :

```python
Switch(e, "ok", "flux de nuit", 
```

Après :

```python
Switch(e, "ok", "calcul de la nuit", 
```

8.14 — `t23_a.py`, DEFAUTS, point 5 « surface-site ».

Avant :

```python
" (d\'autres champs sont remplis : métré à faire)"
```

Après :

```python
" (d\'autres champs sont remplis : surfaces à mesurer)"
```

8.15 — `t23_a.py`, DEFAUTS, point 7 « champs0 ».

Avant :

```python
" : inventaire entier à faire (identification, puis métré)"
```

Après :

```python
" : fiches entières à remplir (identification, puis surfaces)"
```

8.16 — `t23_a.py`, LocChantier (colonne « à faire » de « À corriger »).

Avant :

```python
a.CR = 0, "inventaire entier (aucun champ)", a.NSurf < a.N && a.Unif > 0, '
    '"métré, et réponses à confirmer", a.NSurf < a.N, "métré", 
```

Après :

```python
a.CR = 0, "fiches entières à remplir", a.NSurf < a.N && a.Unif > 0, '
    '"à mesurer, réponses à confirmer", a.NSurf < a.N, "surfaces à mesurer", 
```

8.17 — `t23_b.py`, vue_corriger(), en-tête ltb_lblCHLieu.

Avant :

```python
"Étage") & " · chantier"
```

Après :

```python
"Étage") & " · à faire"
```

8.18 — `t23_b.py`, vue_corriger(), contrôle ltb_btnCor, AccessibleLabel.

Avant :

```python
", chantier : " & 
```

Après :

```python
", à faire : " & 
```

**Essai qui le prouve.**

- `essai_t23a.py` l. 584 : `['fiches entières à remplir', 'à mesurer, réponses à confirmer', 'surfaces à mesurer', 'surfaces à mesurer']` ; l. 604-605 : `'24 sites dans les Business Units (référentiel des étages), dont 7 avec des locaux ; 88 blocs, dont 46 avec des locaux ; Liste des sites : 103 sites actifs.'`.
- `controle_t23b.py` l. 286-287 : mêmes textes de chantier.
- Rendu des 28 maquettes v4 et des 4 ajoutées : 0 texte coupé.

**Risque.** Faible : textes seulement. « remplis / total » (15 caractères) tient dans l'en-tête de 100 px (mesuré).

### 9. Méthode : « En bref » en tête, plus de « seule source », une seule « Mise en garde », sans renvoi interne

**Pourquoi.** R34, R14, R56, R32, R43 ; CS 15, RS 8, BIM T8. La phrase « elle est la seule source des chiffres du tableau » est fausse (Services lit l'index, Changements lit le journal).

**À l'écran, avant → après.**

- Première rubrique « En bref » : « Les chiffres viennent des totaux par étage recalculés chaque nuit à partir de l'inventaire des locaux (HEL-ISE), pour les seuls locaux existants : une fiche corrigée aujourd'hui sera comptée au calcul de la nuit suivante. « vide » : personne n'a répondu, ce qui ne veut pas dire « sans risque ». « à confirmer » : réponses identiques à vérifier avant de s'y fier. « non calculé » : étage sans total. Les surfaces par service et les changements viennent d'autres listes, datées sur leur onglet. » (phrases déjà vraies de la Méthode).
- Sous-titre : « Comment les chiffres sont calculés. Services : index de recherche ; changements : journal des locaux. ».
- « Mise en garde » n'apparaît plus qu'une fois (13e rubrique) ; « Hors score » devient « Non comptés dans le remplissage » ; « reste à confirmer par Anand » devient « sera fixée par le BIM support » ; « la règle v2 de T19 … question à Anand » devient « une autre règle, qui compterait 0 comme une réponse, est à l'étude » ; « motif uniforme » et « la décision d'Anand » disparaissent de la rubrique « À confirmer ».

**Où.** `rounds/T23/A/t23_a.py`, `rounds/T23/B/t23_b.py` (9 remplacements, chaînes recopiées à l'identique depuis le générateur).

9.1 — `t23_a.py`, METHODE : rubrique « En bref » en tête.

Avant :

```python
METHODE = [  # (titre, texte Power Fx) : la règle du flux, mot pour mot (docs/FLUX_RECALCUL_BU.md)

```

Après :

```python
METHODE = [  # (titre, texte Power Fx) : la règle du flux, mot pour mot (docs/FLUX_RECALCUL_BU.md)
    ('En bref', '"Les chiffres viennent des totaux par étage recalculés chaque nuit à partir de l\'inventaire des locaux (HEL-ISE), pour les '
                'seuls locaux existants : une fiche corrigée aujourd\'hui sera comptée au calcul de la nuit suivante. « vide » : personne n\'a '
                'répondu, ce qui ne veut pas dire « sans risque ». « à confirmer » : réponses identiques à vérifier avant de s\'y fier. '
                '« non calculé » : étage sans total. Les surfaces par service et les changements viennent d\'autres listes, datées sur '
                'leur onglet."'),

```

9.2 — `t23_a.py`, METHODE : rubrique « Source » (« flux » et « Business Units » expliqués).

Avant :

```python
    ('Source', '"Totaux par étage écrits dans « Helora - Business Units » par le flux « MIHA - Recalcul des totaux BU », chaque nuit, 
```

Après :

```python
    ('Source', '"Totaux par étage écrits chaque nuit dans « Helora - Business Units » (la liste des étages du groupe) par un traitement '
               'automatique, le flux « MIHA - Recalcul des totaux BU », 
```

9.3 — `t23_a.py`, METHODE : rubrique « Fraîcheur ».

Avant :

```python
Elle est provisoire (durée du flux non mesurée) et reste à confirmer par Anand.
```

Après :

```python
Elle est provisoire (durée du flux non mesurée) et sera fixée par le BIM support.
```

9.4 — `t23_a.py`, METHODE : rubrique « Remplissage ».

Avant :

```python
« à confirmer » (produits dangereux et RX du motif uniforme)
```

Après :

```python
« à confirmer » (produits dangereux et RX identiques sur tout un étage)
```

9.5 — `t23_a.py`, METHODE : rubrique « Renseigné ».

Avant :

```python
(la règle v2 de T19 compte 0 comme une réponse : question à Anand). 
```

Après :

```python
(une autre règle, qui compterait 0 comme une réponse, est à l\'étude). 
```

9.6 — `t23_a.py`, METHODE : rubrique « Hors score » (titre).

Avant :

```python
    ('Hors score', 
```

Après :

```python
    ('Non comptés dans le remplissage', 
```

9.7 — `t23_a.py`, METHODE : rubrique « À confirmer ».

Avant :

```python
                    'ni aucune réponse amiante : motif uniforme, possible valeur posée en masse. Ces réponses sont comptées à part '
                    '(« + n à confirmer »). Le motif est recalculé chaque nuit et peut tomber dès qu\'une réponse change sur un étage ; '
                    'un constat daté garde la liste des étages marqués au premier calcul, jusqu\'à la décision d\'Anand. Le tableau ne '
                    'retire rien de lui-même."'),
```

Après :

```python
                    'ni aucune réponse amiante : réponses identiques, peut-être posées d\'office. Elles sont comptées à part '
                    '(« + n à confirmer »). Ce marquage est recalculé chaque nuit et disparaît dès qu\'une réponse de l\'étage change ; '
                    'un constat daté, dans « Données à vérifier », garde la trace de ce qui a été relevé et fait. Le tableau ne '
                    'retire rien de lui-même."'),
```

9.8 — `t23_b.py`, panneaux(), methode (texte de ltb_lblMet) : « Mise en garde » une seule fois.

Avant :

```python
    methode = ('=Concat(Sort(LocMethode, Ordre), Titre & Char(10) & Texte, Char(10) & Char(10)) & Char(10) & Char(10) & "Mise en garde" & Char(10) & '
               'LocAvertRisques')
```

Après :

```python
    methode = '=Concat(Sort(LocMethode, Ordre), Titre & Char(10) & Texte, Char(10) & Char(10))'  # « Mise en garde » : dernière rubrique (T24, R56)
```

9.9 — `t23_b.py`, panneaux(), contrôle ltb_lblOvS, branche « methode ».

Avant :

```python
'"Règle du flux de nuit, mot pour mot ; elle est la seule source des chiffres du tableau.", 
```

Après :

```python
'"Comment les chiffres sont calculés. Services : index de recherche ; changements : journal des locaux.", 
```

**Essai qui le prouve.**

- Sonde : titres « En bref / Source / Fraîcheur / Remplissage / Renseigné / Non comptés dans le remplissage / Risques / Protection incendie / À confirmer / Non calculé / Surfaces / Périmètre / Mise en garde ». Essai de A : règle 4 (aucun nombre) passe. Rendu « Méthode » : 0 texte coupé.
- Studio : panneau Méthode, défilement jusqu'à « Mise en garde » (une fois).

**Risque.** Faible ; la Méthode s'allonge d'une rubrique (le libellé défile déjà).

### 10. Onglet Changements et constats datés, en clair

**Pourquoi.** R35, R32, R22 ; D7 ; CS 12, RS 3, BIM 6, 9 et 12.

**À l'écran, avant → après.**

- Changements : « NoraH V2 et la saisie directe dans SharePoint n'écrivent pas dans ce journal. » devient « Les modifications faites ailleurs que dans MIHA n'apparaissent pas ici. » ; pied « Demandes Heloise : pas encore dans le tableau. » devient « Demandes de modification de local : pas encore dans le tableau. ».
- Constat des locaux sans BU : identifiants ajoutés (ID 59004 « TEST », ID 59006 « Compacteur 1 », source `docs/FLUX_RECALCUL_BU.md` l. 54), « ligne BU » et « flux » retirés (300 caractères).
- Constats du 09/12 : « (T19) », « la règle v2 de T19 », « (journal T12) », « Question à Anand », « (T13, T19 C) » retirés.

**Où.** `rounds/T23/A/t23_a.py`, `rounds/T23/B/t23_b.py` (6 remplacements, chaînes recopiées à l'identique depuis le générateur).

10.1 — `t23_a.py`, LocChangementsTexte.

Avant :

```python
'". NoraH V2 et la saisie directe dans SharePoint n\'écrivent pas dans ce journal.")), 
```

Après :

```python
'". Les modifications faites ailleurs que dans MIHA n\'apparaissent pas ici.")), 
```

10.2 — `t23_b.py`, vue_changements(), contrôle ltb_lblChgPied.

Avant :

```python
Demandes Heloise : pas encore dans le tableau."
```

Après :

```python
Demandes de modification de local : pas encore dans le tableau."
```

10.3 — `t23_a.py`, DEFAUTS, point 4 « sansbu » (_constat).

Avant :

```python
             'des locaux existants n\'ont pas de ligne BU et ne sont comptés nulle part : « TEST » (BU inexistante) et « Compacteur 1 » '
             '(BU « CHJ/PKG/S-2 », absente des Business Units), au contrôle du flux du 09/12/2026 et au relevé du 10/12/2026. Le flux ne '
             'publie pas encore ce compte.', 
```

Après :

```python
             'des locaux existants, rattachés à aucun étage des Business Units, ne sont comptés nulle part : ID 59004 « TEST » (BU '
             'inexistante) et ID 59006 « Compacteur 1 » (BU « CHJ/PKG/S-2 », absente des Business Units). Le calcul de la nuit ne publie '
             'pas encore ce compte.', 
```

10.4 — `t23_a.py`, DEFAUTS, point 17 « dept » (_constat).

Avant :

```python
au relevé HEL-ISE de 20 h 40 (T19).
```

Après :

```python
au relevé de l\'inventaire de 20 h 40.
```

10.5 — `t23_a.py`, DEFAUTS, point 18 « regle » (_constat).

Avant :

```python
             'personnes, lits et fauteuils comptés seulement s\'ils sont supérieurs à 0 (règle du flux) ; la règle v2 de T19 compte 0 comme '
             'une réponse. Les locaux de Constantinople ajoutés ce jour-là portent 0 par défaut d\'import (journal T12). Question à Anand.',
```

Après :

```python
             'personnes, lits et fauteuils ne comptent comme renseignés que s\'ils sont supérieurs à 0 ; une autre règle, qui compterait 0 '
             'comme une réponse, est à l\'étude. Les locaux de Constantinople créés ce jour-là portent 0 par défaut d\'import.',
```

10.6 — `t23_a.py`, DEFAUTS, point 19 « index » (_constat).

Avant :

```python
 il n\'est tenu à jour que par MIHA '
             '(T13, T19 C).', 
```

Après :

```python
 il n\'est tenu à jour que par MIHA.', 
```

**Essai qui le prouve.**

- `essai_t23a.py` l. 877-879 et l. 880-881 : la phrase finale devient « Les modifications faites ailleurs que dans MIHA n'apparaissent pas ici. » ; l. 227 : identifiants (voir changement 1).
- Rendu « groupe, changements, journal d'essai » : 0 texte coupé (la première phrase proposée, plus longue, débordait de 13 px en hauteur : raccourcie).

**Risque.** Faible. « BU « 29 » » n'est pas écrit (nombre refusé par la règle 4 ; « BU inexistante » suffit).

### 11. Services : un site absent de l'index dit pourquoi

**Pourquoi.** R24 ; RS 9. Texte générique, daté par l'index, sans cas écrit en dur.

**À l'écran, avant → après.**

- « Aucun service de ce site dans l'index de recherche. » devient « Aucun service de ce site dans l'index de recherche (mis à jour pour la dernière fois le jj/mm/aaaa à hh:mm) : un site ajouté ou recodé hors de MIHA n'y figure pas tant que l'index n'est pas recalculé. »

**Où.** `rounds/T23/A/t23_a.py` (1 remplacement, chaînes recopiées à l'identique depuis le générateur).

11.1 — `t23_a.py`, LocServicesRappro, Texte, cas « absent ».

Avant :

```python
'"Aucun service de ce site dans l\'index de recherche.", "Services de l\'index : " & 
```

Après :

```python
'"Aucun service de ce site dans l\'index de recherche" & If(IsBlank(gLocIdxDates.Modifie), "", " (mis à jour pour la dernière fois '
    'le " & ' + D('gLocIdxDates.Modifie') + ' & ")") & " : un site ajouté ou recodé hors de MIHA n\'y figure pas tant que l\'index n\'est pas '
    'recalculé.", "Services de l\'index : " & 
```

**Essai qui le prouve.**

- Sonde, avec les lignes d'index simulées de l'essai de A : état « absent » pour CON, texte ci-dessus avec la date de l'index simulé. Aucun essai existant ne fige ce texte.
- Studio : Constantinople, onglet Services, « Lire l'index ».

**Risque.** Le rendu ne mesure pas cet état (pas d'index dans les maquettes) : environ 200 caractères pour deux lignes de 634 px, à vérifier dans Studio.

### 12. Noms au lieu des codes : site dans « À corriger », pôle comme sur la coupe

**Pourquoi.** R33 ; CS 6.

**À l'écran, avant → après.**

- À corriger du groupe : « CON · bloc T » devient « Constantinople · bloc T » (sonde : Constantinople · bloc T, Constantinople · bloc P, Warquignies · bloc C).
- Panneau d'un site : « Pôle 1 » devient le nom de la Liste des pôles, comme sur la coupe (rendu : « Pôle hospitalier ») ; « Pôle 1 » reste en repli.

**Où.** `rounds/T23/B/t23_b.py` (2 remplacements, chaînes recopiées à l'identique depuis le générateur).

12.1 — `t23_b.py`, vue_corriger(), lieu (ltb_lblCorLieu et nom accessible de ltb_btnCor).

Avant :

```python
 = "groupe", ThisItem.Site & " · bloc " & ThisItem.Bloc, "Bloc " & ThisItem.Bloc), 
```

Après :

```python
 = "groupe", LocSite(ThisItem.Site).Nom & " · bloc " & ThisItem.Bloc, "Bloc " & ThisItem.Bloc), 
```

12.2 — `t23_b.py`, panneau_haut(), contrôle ltb_lblPanS, niveau « site » : nom du pôle comme sur la coupe.

Avant :

```python
            '" · " & NomPole(a.Pole) & 
```

Après :

```python
            '" · " & Coalesce(LookUp(colPoles, Title = a.Pole, Description), NomPole(a.Pole)) & 
```

**Essai qui le prouve.**

- Sonde et rendu « Constantinople, risques » ; Studio : Jolimont, sous-titre du panneau, puis la coupe : même nom du pôle.

**Risque.** Faible : `colPoles` (Title, Description) est déjà chargée par la garde et lue par la coupe ; un LookUp pour une seule étiquette, aucun calcul par ligne ajouté hors `LocSite` (LookUp dans 24 lignes).

---

## 4. Essais à mettre à jour (avec les changements, pas après)

**`rounds/T23/A/essai_t23a.py`** : 14 attentes à changer, et 1 liste d'identifiants. Chaque nouvelle valeur est celle que
produit l'essai sur les copies.

| Ligne | Nouvelle attente | Changement |
|---|---|---|
| 227 | Ajouter `.replace('ID 59007 à 59388', 'IDENT').replace('ID 59004', 'IDENT').replace('ID 59006', 'IDENT')` | 1, 10 |
| 523 | `'3 Oui · 31 Non · 10 385 sans réponse'` | 3 |
| 526 | `'1 Oui · 382 Non, dont 382 à confirmer · 10 036 sans réponse'` | 3 |
| 532 | `'382 locaux à confirmer'` | 2 |
| 533 | `'0 Oui · 382 Non, dont 382 à confirmer · 1 038 sans réponse'` | 3 |
| 534-535 | `'Produits dangereux : 0 Oui sur 382 réponses, dont 382 à confirmer (réponses identiques par étage), 1 038 locaux sans réponse'` | 3 |
| 538 | `'382 locaux à confirmer'` | 2 |
| 540 | `'Amiante : 1 Oui sur 2 réponses, 821 locaux sans réponse'` | 3 |
| 544 | `'aucune réponse sur 736 locaux'` | 3 |
| 545 | `'non encodé'` | 3 |
| 584 | `['fiches entières à remplir', 'à mesurer, réponses à confirmer', 'surfaces à mesurer', 'surfaces à mesurer']` | 8 |
| 604-605 | `'24 sites dans les Business Units (référentiel des étages), dont 7 avec des locaux ; 88 blocs, dont 46 avec des locaux ; Liste des sites : 103 sites actifs.'` | 8 |
| 637-638 | Le texte se termine par `… ; amiante : aucune réponse, surface : aucun local mesuré : réponses identiques, peut-être posées d'office à la création des fiches ; à vérifier` | 1 |
| 877-879, 880-881 | La phrase finale devient `Les modifications faites ailleurs que dans MIHA n'apparaissent pas ici.` | 10 |

**`rounds/T23/B/controle_t23b.py`** : 5 attentes et 1 commentaire.

| Ligne | Nouvelle attente | Changement |
|---|---|---|
| 209-214 | `E.clic('ltb_btnLieuEt', a)`, puis on attend `Scr_Coupe`, gNav CHJ / A / N00 et le drapeau du coordinateur vrai. Ensuite `E.clic('ltb_btnLieu', a)`, puis on attend le niveau « bloc », Bloc = A, et aucune navigation de plus. | 6 |
| 234-235 | Poser `gLocNav = {'Site': 'CHJ', 'Bloc': 'A', 'Vue': 'risques'}` avant le clic sur `pol_btnTdb` ; l'attendre inchangé après le clic. | 5 |
| 262 | `('1 Oui sur 1 réponse', '+ 382 à confirmer')` | 3 |
| 279 | `tx(E, 'ltb_lblLieuPd', t_) == '82 locaux'` (la 2e ligne reste `'à confirmer'`) | 2 |
| 286-287 | `'à mesurer, réponses à confirmer'`, `'fiches entières à remplir'`, `'surfaces à mesurer'` | 8 |
| en-tête (l. 17-19) | Docstring : « « 1 Oui sur 1 réponse » puis « + 382 à confirmer » ». Commentaire seulement. | 3 |

**`rounds/T23/C/essai_t23.py`.**
- l. 558 : `re.search(r'relevé|contrôle|Constat du', ch)` (changement 1).

**Maquettes.** Si on veut les garder à jour, relancer `rounds/T23/B/rendu_t23b.py`. Les 4 états ajoutés pour TR2 sont :
- bloc A de Jolimont ;
- « Données à vérifier » de Jolimont ;
- « Données à vérifier » de Constantinople ;
- Kennedy.

Ils se déclarent en une ligne chacun dans `ETATS`, plus une action `('bloc', 'A')` qui clique `ltb_btnLieu` sur la ligne du
bloc.

---

## 5. Plus tard

**Après le calcul de la nuit du 10 au 11/12, à contrôler.**
- Constantinople affiche « vide » (produits dangereux, RX) et « non encodé » (protection incendie).
- Le point calculé « à confirmer » a disparu.
- Constantinople figure parmi les sites sans réponse.

**Sans objet après ce calcul**, sauf nouvel import uniforme : R5, R6 (unité « réponses » dans la vignette), R8, le
compteur figé de R10, la vue HEL-ISE de R11.

**Navigation.**
- R16, l'étage : bouton de retour sur `Scr_Etage` (Anand : plus tard). Poser alors le drapeau dans `vers_etage()`, et
  dans la recherche de l'en-tête si on le veut.
- R42 : recoller `Scr_Garde` (ShowColumns avec les colonnes MIHA_*) pour une tuile chiffrée sans ouvrir le tableau
  (coût M, écran commun).

**Rendu et textes.**
- R40 : tailles 11 au minimum (Anand : plus tard). Ensuite, essayer « 3 Oui sur 34 » et « aucune réponse » dans les
  cases (R2, R3).
- Jargon des états rares, non traité ici :
  - « le flux de nuit n'a écrit aucune date » (`LocCalcAlerte`) ;
  - « premier passage du flux de nuit », « flux de recalcul » (`ltb_lblEtatTx`) ;
  - « Business Units lues » (`LocStatut`) ;
  - « surfaces des Business Units » (`LocServicesRappro`) ;
  - « Existe = Non » dans le constat de l'index.
  - la famille « métré » des points 5 et 6 de « Données à vérifier » (nom de catégorie, à renommer avec l'essai de A).
- Harmoniser l'exemple de recherche, le bouton de thème, « Relire » / « Actualiser » (R37, R38, R39). Ces textes sont
  communs à plusieurs écrans.
- « Données à vérifier » : une bande vide reste sous chaque point depuis que « L'écran affiche » est masqué (rendu
  inchangé, voulu).
- Imprimer : essayer l'impression dans les deux thèmes (le thème sombre imprime un fond foncé).

**Fonctions.**
- R23, R25 et D10 : services cliquables, nombre de locaux par service, sur une base calculée par le flux.
- R27 : mesurer avant d'optimiser.
- R29, export ; R30, risques sur l'écran de l'étage ; R44, historique ; R45, colonne « Modifié » ; R46, demandes Heloise ;
  R47, qui contacter ; R48, hors périmètre ; R49, noms des blocs ; R50, coupe teintée ; R51, tri et total des blocs ;
  R53, onglet Sites en double ; R54, entrée du rail (phase 2).

---

## 6. Questions à Anand (courtes)

1. Import du 09/12 (ID 59007 à 59388) : « Non / Non / 30 » venaient-ils du fichier source ou du modèle d'import ?
   Utile pour les prochains imports.
2. Après le calcul de cette nuit, le constat de Constantinople reste-t-il dans « Données à vérifier » (trace), ou on le
   retire ?
3. Ces 382 fiches portent aussi 0 en personnes, lits et fauteuils (défaut d'import). On les vide comme les trois
   réponses ? Et 0 compte-t-il comme une réponse ?
4. Des m² et un nombre de locaux par service calculés par le flux de nuit (R14, R23) ?
5. Qui corrige une fiche fausse, qui contacter (R47) ? Une liste des constats avec un responsable (R21) ?
6. Export des listes de locaux (R29), historique quotidien (R44) ?
7. Contrôle du flux publié et bouton « Recalculer » (R41) ? La marge de 30 min reste provisoire : c'est votre seuil.
8. Marquage « hors périmètre » (R48), noms usuels des blocs (R49), index de la colonne « Modifié » de HEL-ISE (R45) ?

---

## Résumé

1. D1 à D10 tranchés ; D5 et D8 l'ont été par Anand : Imprimer et le retour depuis la coupe sont faits hors TR2 (coordinateur).
2. Les 382 réponses de Constantinople sont vidées : R5, R6, R8, R10 (compteur) et R11 sont sans objet après le calcul de la nuit.
3. Changements 1 à 4 : constat de Constantinople en clair, « 382 locaux à confirmer », « non encodé » et « aucune réponse », 67 / 201 expliqué.
4. Changements 5 à 8 : tuile à la dernière place, clic sur un bloc vers ses étages, « Données à vérifier » au site, textes sans jargon.
5. Changements 9 à 12 : Méthode (« En bref », une seule mise en garde), Changements et constats en clair, Services, noms au lieu des codes.
6. 69 remplacements dans `t23_a.py` et `t23_b.py`, recopiés et vérifiés ; aucun contrôle, aucune taille, couleur ni position changés.
7. Sur copies, essais A, B, C et contrôle Studio OK après mise à jour de 19 attentes, d'une liste d'identifiants et d'une règle (section 4).
8. Rendu mesuré de 32 maquettes : 0 texte coupé ; trois premières formulations trop larges ont été écartées.
9. Trouvé : `gLocDepuisTB` casse les contrats de B et C ; le renommer en `gLtbDepuisTB` les rend OK. Huit questions courtes à Anand.
