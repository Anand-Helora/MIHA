# T7 — Plan et ordre de mise en œuvre de « Relevé »

## 1. L'ECC appliqué
`blueprint` : une étape = un collage (écran ou bloc App.Formulas), exécutable à froid (entrées, livrable, test, retour), graphe et parallélisme.
`planner` : socle avant écrans, chaque étape livrable seule, risque avec parade.

## 2. L'ordre proposé

**Invariants** :
- avant : V3 enregistrée « T7-Ek », retour = restaurer cette version ; V2 et listes intactes ;
- après : « Tout mettre à jour », Vérificateur à 0 erreur, copie de l'écran passée à `verif_collage.py` (0 écart : noms, `ThisItem.*`, contextes `Navigate`) ;
- au plus 80 contrôles, 12 SVG animés, 1 Timer, noms préfixés par écran, requêtes comptées au Moniteur.

**0. Correctifs et essai** (dépend : rien). Objectif : un bug visible corrigé, la Data Grid tranchée.
- Livrable : `rch_galExt.Items` filtre `Titre` **ou** `BU.Value` (`Scr_Recherche.pa.yaml:391`), R1 (`F_Room_2` neutralisé), lien mort `GalVersions` (R3), `tools/verif_collage.py`, Data Grid sur `Scr_EssaiGrille` jetable.
- Accepté si : « CHJ/A/N00 » rend 4 extincteurs (0 avant) ; l'outil retrouve les 15 colonnes réattribuées ; essai mesuré (sombre, clavier, sélection, plafond, durée).
- Risque faible. Essai négatif : galerie `TColonne` en 4, 6, 7.

**1. Socle App.Formulas** (dépend : rien). Objectif : fonctions communes sans effet.
- Livrable : UDT activés, `TLoc`, `TAlerte`, UDF pures `Repere`, `NiveauSecurite`, `DalleSvg`, `SilhouetteSvg`, `CoteSvg`, `PalSombre` corrigée, `colExt`. Ajouts seulement.
- Accepté si : `Repere("CHJ/A/00/004/EXTIN01")` = BU `CHJ/A/N00`, Local 4 ; `colExt` : 296, Défaut 172, Expiré 121 (8/12) ; SVG ≤ 3 ko.
- Risque faible. Retour : recoller l'ancien `App.Formulas.fr.pfx`.

**2. Composants** (dépend : 1). Objectif : en-tête et bandeau uniques.
- Livrable : `cmpEntete` 56 px (omnibox, thème, Event `OnRepere`), `cmpCartouche` 64 px, `cmpBandeauLocal`, coquilles créées dans Studio.
- Accepté si : Entrée sur « CHJ/A/N00 » pose `gCtx` ; la bascule change `gPal` ; omnibox au premier Tab. Risque moyen. Repli : conteneurs YAML, contenu en UDF.

**3. Accueil « À traiter »** (`Scr_Menu` ; dépend : 1, 2). Objectif : premier gain visible.
- Livrable : rail conservé, files Défaut, Expiré, À compléter, Modifiés 7 j, bande « Dates de péremption : 1 sur 296 », Reprendre, Mes sites.
- Accepté si : effectifs = vues SharePoint du jour ; 0 avertissement de délégation ; 2 requêtes ; « Liste non lue » si échec. Risque faible. Contexte `{File}` recommité en 5.

**4. Recherche** (`Scr_Recherche` ; dépend : 0, 1, 2). Objectif : trouver par code.
- Livrable : Tab list Locaux, Extincteurs, Documents à effectifs, Data Grid.
- Accepté si : résultat unique + Entrée ouvre la cible ; 1 requête par saisie (2 aujourd'hui). Risque faible.

**5. Extincteurs et coupe** (`Scr_SIPP_Extincteur` ; dépend : 1, 2, 3). Objectif : éprouver la coupe sur 296 lignes en mémoire.
- Livrable : coupe 264/48 (silhouette, Combobox Bloc, rangées 40 px), galerie, fiche 400 ; édition V3 reprise telle quelle, avec R3 (`Ic_Mail`).
- Accepté si : rangée A/N00 nommée « Étage N00, 4 extincteurs dont 4 en défaut » ; A/S-3 : 15 sur 19 ; 0 requête ; 109 → 60 contrôles.
- Risque moyen : écriture déplacée, non modifiée.

**6. Inventaire et fiche 360** (`Scr_ISE` ; dépend : 0, 2, 5). Objectif : l'écran central, allégé.
- Livrable : coupe reprise, Data Grid sur `StartsWith(Titre; BU & "/")`, fiche 400 à quatre onglets ; « Modifier » ouvre le formulaire V3.
- Accepté si : CHJ/A/N00 = effectif de la vue SharePoint ; Sécurité de `CHJ/A/N00/004` montre son extincteur ; 1 requête par étage ; 142 → 80 contrôles. Risque élevé (cas des 15 colonnes).

**7. Documents** (`Scr_Doc_Mngt` ; dépend : 0, 1, 2). Objectif : même gabarit.
- Livrable : Combobox, Data Grid, versions ; écritures V3 avec R3 (indice perdu).
- Accepté si : ancien indice retiré seulement après succès ; 140 → 90 contrôles. Risque moyen.

**8. Écrire, c'est relire** (`Scr_ISE`, puis Extincteurs ; dépend : 5, 6). Objectif : écritures sûres.
- Livrable : Avant → Après, bouton désactivé pendant l'écriture, relecture de `Modifié`, `Patch().ID`, Label `Live`.
- Accepté si, sur le local témoin : 3 champs = 3 lignes relues ; modification concurrente = conflit, rien écrit ; double clic = 1 écriture.
- Risque élevé. Retour : Avant → Après inverse.

**9. Écrans isolés** (Import, Heloise, Création en masse, Constat, Screen1, Screen2 ; dépend : 2, 8). Objectif : tout rattacher.
- Livrable : en-tête commun, R2, R4, R5, un écran par collage, `Scr_EssaiGrille` supprimé.
- Accepté si (fiches TEST ou accord d'Anand, TETRIS étant HEL-ISE) : Titre inconnu rejeté et listé ; numéro Heloise supérieur à tout Item_ID. Risque élevé.

**Pourquoi cet ordre** : valeur tôt (0, puis 3 et 4 en lecture). Socle d'abord, donc aucun écran recollé deux fois. Coupe éprouvée sur 296 extincteurs avant 57 244 locaux. Écritures nouvelles en dernier, sur écrans stables.

## 3. Graphe de dépendances
```
0 ──────────────► 4, 6, 7   (verdict Data Grid)
1 ─► 2 ─┬─► 3 ─► 5 ─► 6 ─► 8 ─► 9
        ├─► 4
        └─► 7
```
- Parallèle : 0 et 1, YAML de 3, 4 et 7, puis 7 pendant 5 et 6.
- Collage en série : une seule session d'édition.
- Chemin critique : 1-2-3-5-6-8-9.

## 4. Décisions attendues d'Anand
- Repli galerie si l'essai échoue : bloque 4, 6, 7.
- Document et local témoins, accord d'écrire dans HEL-ISE : bloquent les recettes de 7 et 8.
- Colonne Motif : bloque le seul motif en 8.
- Non bloquants : champs du contrôle d'étage (onglet après 6), seuil 60 ou 90 jours (295 dates manquent), alignement des Titres `00`/`N00` (BU + Local suffit).
