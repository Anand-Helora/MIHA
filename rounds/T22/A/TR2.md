# T22, table ronde 2, équipe A : revue de B, réponses aux experts, changements

10 décembre 2026, de 04 h 20 à 04 h 45.

Lus :
- `rounds/T22/B/TR1.md` (04 h 02) ;
- `rounds/T21/B/t21_b.py` de 04 h 00, puis de 04 h 36 ;
- `rounds/T22/B/gen/diff_v10.json` ;
- `rounds/T22/X/AVIS_FIN_2.md` (F1 à F12) et `AVIS_DIR_2.md` (D1 à D15) ;
- `rounds/T22/X/ARBITRE_2.md` (décisions 1 à 9).

Code : `rounds/T21/A/t21_a.py` et `rounds/T21/A/essai_a.py`. Je n'ai rien écrit hors de `rounds/T21/A/` et `rounds/T22/A/`.

## 1. Revue croisée de B

**Rien ne casse.** `essai_a.py`, avec le `t21_b.py` de B de 04 h 36, donne « Résultat : OK ». `essai_b.py --avec-a` donne OK.
`tools/verif_studio.py` donne OK sur les six écrans Projets et App.Formulas, régénérés dans `rounds/T22/A/sortie/`.

| Sujet | Constat | Suite |
|---|---|---|
| Noms et contrat | B emploie `ProjDatesKo`, `ProjDatesTexte`, `ProjCherche`, `aller_projets` et `poser_dates` tels que publiés. B ne redéfinit aucun nom de A : l'essai d'intégration le vérifie. | aucune |
| `aller_projets` | B l'appelle sur ses trois écrans avec `onglet='"dates"'` (décision 3), et vide `colProjRech` dans le OnHidden de ses écrans. Le défaut de A est maintenant aussi « dates » : le paramètre de B devient redondant, sans effet. | aucune |
| Sous-titre | B affiche `ProjFraicheur` de sa portée. La nouvelle phrase de A (§3, F6) passe telle quelle sur ses écrans, sous sa limite de 110 caractères. L'essai d'intégration compare les quatre écrans : identiques. | aucune |
| `ProjDatesKo` et `ProjDatesTexte` | Planning : ligne marquée. File : onglet C, avec le motif de A. Les deux sont cohérents avec le point C de A. D7 demande d'écrire « 31/12/2026 · avant le début » dans la colonne Fin. | B (D7) |
| Onglets A, B, C, D de la File | Les comptes viennent de `ProjRegle`, les mêmes qu'au pilotage. Avec les centimes réels, C vaut 3 des deux côtés (décision 2). | B ajoute le cas 000121 à ses données |
| `colFil` (calcul unique) | Rempli par `FilCharger` à l'ouverture de la File et après « Relire ». Il reprend les fonctions de A : `ProjRegle`, `ProjRegleMotif` et `ProjEcartTexte`, désormais au centime. Après une mise à jour ou un changement de seuil, le retour sur la File repasse par l'OnVisible : `colFil` est relu. | aucune |
| Barre des vues (C13) | B l'avait diagnostiquée. Le correctif est maintenant dans `barre_vues` de A, pour les quatre écrans. La boucle de B qui fait la même chose est en double, sans effet. | B peut la retirer (facultatif) |
| Régression F4 : baisses plus listées | L'onglet « Écarts » est devenu « B ». 000165 (−470 700 €) n'est plus dans aucune liste. | B tranche (décision 9). Si B ajoute un filtre « écarts calculables », A rend « 1 baisse » cliquable vers lui au tour 3. |
| « Projet Par » (D3, décision 7) | A et B avaient écrit à tort qu'aucune colonne de gestionnaire n'existe. La colonne existe (docs/T13, T17). Mon classement de MAN R12, BEA R4 et TOP R12 est corrigé ici : la colonne existe, l'affichage est « plus tard » (`TProj` est partagé). | lot suivant |

## 2. Points tranchés avec B

1. **Onglet ouvert.** Décision 3 de l'arbitre, appliquée : « Dates et suivi » depuis « Aller à » et depuis toutes les listes (pilotage,
   points, planning, atlas, File). Après une mise à jour, on revient sur « Journal », pour voir ce qui vient d'être écrit. J'avais
   d'abord proposé une règle par origine du clic (`ProjOnglet`) ; elle est retirée.
2. **« Poser les dates ».** A en est propriétaire.
   - Signature Python : `poser_dates(num_fx, retour)`, qui rend `Navigate(Scr_ProjMaj, ScreenTransition.None, {locMajProjet: <n°>,
     locMajMode: "maj", locMajRetour: "<vue>", locMajNatureInit: "Dates du projet"})`.
   - `Scr_ProjMaj` pose et lit `locMajNatureInit` dans son OnVisible (leçon 6). Une valeur qui n'est pas une nature est ignorée, et la
     variable est vidée ensuite.
   - B montre le lien seulement si `gProjDroit`, et pas dans la liste des clôturés. Testé par A et par B.
3. **Libellé « 70/119 suivis » (TOP R5, F6).** A en est propriétaire, dans `ProjFraicheur(t: TProjs): Text` (signature inchangée, une
   seule formule pour les quatre écrans) :
   - groupe : « suivi budgétaire du 07/12/2026 au 08/12/2026 pour 70/119 projets » ;
   - Jolimont : « suivi budgétaire au 08/12/2026 pour 18/25 projets ».

## 3. Réponses aux experts et à l'arbitre

Classement : **Fait** (cette nuit, par A), **B**, **Plus tard**, **Refusé**, **Arbitre / Anand**.

### Expert finance (AVIS_FIN_2)
| # | Remarque | Réponse |
|---|---|---|
| F1 | TEST encore dans la liste ; pied du journal qui compterait des lignes hors liste | **Fait (A)** : le pied du journal ne compte que les lignes des projets lus (`ProjetId in colProj.ID`, comme `ProjMajTexte`). Testé avec une ligne d'un projet absent. Corbeille de TEST et de ses lignes : **arbitre** (décision 5). Pas de valeur « Essai » : retiré de mes rappels. |
| F2 | Journal et seuils modifiables | **Anand** (décision 6). |
| F3 | Point C à 3, centimes réels | **Fait** (décisions 1 et 2). Motifs A, B, C et écart d'un projet (`ProjEcartTexte`) au centime quand il y en a : « facturé 6 740,31 € > engagé 6 740,30 € ». L'essai applique les centimes relevés par l'arbitre (000121, 000249) ; point C de référence = 3 ; marqueur CHW « C 2 · D 3 », comme C01. |
| F4 | Baisses plus listées | **B** (décision 9). A suivra au tour 3 (lien depuis « 1 baisse »). |
| F5 | −99 % encore « Prêt » en vert, points nommés sans cause | **Fait** : « À savoir, sans blocage : estimation 1 234,56 € pour 150 000 € de budget (écart −148 765,44 € · −99,2 %) · après enregistrement : point A (engagé 595 226 € pour 150 000 € de budget). » En couleur d'alerte quand le projet entre à un point. Seuil de baisse : **Anand**. |
| F6 | Une seule date pour 70 projets | **Fait** : `ProjFraicheur` donne la plage « du … au … », et « pour n/N projets » (§2.3). |
| F7 | « montant de référence des rapports » | **Fait** : « sur 57 des 119 projets · 62 sans budget » (calculé ; cas 0 et « tous » prévus). |
| F8 | Vue projet arrondie | **Fait** : les quatre cases en `ProjEurExact` (même texte pour un montant en euros entiers) ; exact aussi au survol. |
| F9 | Seuil modifié non dit | **Fait** : `ProjSeuilTexte(cle)`. Exemples : « …, seuil par défaut » ; « estimation revue > budget + 50 %, seuil modifié le 10/12/2026 par …, défaut 10 % ». La date et l'auteur sont ceux de la dernière modification de la ligne (colonnes Modifié et Modifié par de « MIHA - Paramètres »). |
| F10 | Négatif : « saisissez le nouveau cumul » ; point C à trois conditions dans la méthode du classeur | **Fait** : « montant négatif refusé : saisissez le nouveau cumul » (proposé ; **Anand** confirme). Note ajoutée dans `rounds/T21/A/SPEC_FLUX_EXPORT.md` §10. |
| F11 | Justificatif impossible à déposer | **Fait** : le bouton dit « Justificatif · bientôt », avec le nom accessible complet. L'aide du motif devient « Pourquoi ? Citez la pièce : n° d'avenant, devis ou facture, et sa date ». |
| F12 | Ne pas réécrire les lignes fictives | **D'accord** (décision 4) : ma recommandation du TR1 est retirée. Le format brut vaut pour les lignes écrites par MIHA. |

### Direction (AVIS_DIR_2)
| # | Remarque | Réponse |
|---|---|---|
| D1 | Couverture du budget | **Fait** (comme F7). |
| D2 | Points A à D d'un bassin ou d'un hôpital | **Fait (texte seul)** : sous-titre de la liste, « CHJ · La Louvière · Bassin Est · 25 projets · points B 5 · D 4 » (`ProjMarques` de la portée). Le tableau ne change pas. |
| D3 | « Projet Par » existe | **Corrigé** au §1. Affichage : **plus tard** (`TProj` est partagé avec B ; décision 7). |
| D4 | Seuil par défaut ou modifié | **Fait** (comme F9). |
| D5 | Recherche ouverte sur « Journal » ; hôpital posé en silence | **Fait** : « Dates et suivi » (décision 3). Quand la recherche change d'hôpital, la vue dit « Projet ouvert dans Jolimont : le tableau et les autres vues suivent cet hôpital ; « Total HELORA » pour revenir au groupe. » Même chose depuis la mise à jour. |
| D6 | Phrase lourde | **Fait** : « À savoir, sans blocage : … ». « après enregistrement » n'est dit qu'une fois, et seulement quand un point change. |
| D7, D8 | Planning, onglet D | **B**. |
| D9 | TEST dans la liste | **Arbitre**. |
| D10, D11 | Droits ; mesures de lenteur | **Anand / arbitre**. Côté A, les formules lourdes de `Scr_ProjMaj` sont calculées une fois (étiquettes cachées) : environ 28 700 caractères pour les grosses formules, contre 32 900 en v10. |
| D12 | `Patch` d'une ligne de colProj, non vérifié | **Repli prêt** (décision 8). Les points après enregistrement sont seuls dans l'étiquette cachée `pmj_lblCalcPoints`. Si Studio refuse la formule, l'arbitre remplace **seulement** `pmj_lblCalcPoints.Text` par `=""`. Le constat d'écart, les messages et Enregistrer ne changent pas : l'essai le joue. |
| D13 | « Aucun suivi » après un report MIHA | **Anand** (question 1), puis A. |
| D14 | « Déposer un justificatif » | **Fait** (comme F11). |
| D15 | Reprise de 70 projets | **Plus tard** (saisie en série, après la mesure de D11). |

## 4. Changements du tour 2 (en plus de TR1 §4)
**App.Formulas**
- Nouvelle : `ProjSeuilTexte`.
- Modifiées en plus : `ProjFraicheur`, `ProjEcartTexte`, `ProjRegleMotif` (A, B, C au centime), `ProjRegleTexte` (A, B),
  `ProjErreurSaisie` (texte du négatif).

**Scr_Projets** (modifié depuis le TR1)

| Contrôle | Propriété | Changement |
|---|---|---|
| `prj_btnLiLigne` | OnSelect | onglet « dates » |
| `prj_txtAller` | OnChange | onglet « dates », hôpital dit |
| `prj_galMontants` | Items | couverture du budget |
| `prj_lblGrPied` | Text | F1 |
| `prj_lblLiSous` | Text | D2 |
| `prj_lblVuMV` | Text | F8 |
| `prj_lblVuDepot` | Text | |
| `prj_btnVuDepot` | AccessibleLabel | |

**Scr_ProjMaj**
- Nouveau : `pmj_lblCalcPoints`, caché.
- Modifiés :

| Contrôle | Propriété | Changement |
|---|---|---|
| écran | OnVisible | `locMajNatureInit` |
| `pmj_lblCalcNotes` | Text | |
| `pmj_lblSavoir` | Text, Color, Width | |
| `pmj_txtMotif` | HintText | |
| `pmj_txtAller` | OnChange | |

**Python** : `poser_dates(num_fx, retour)` ; `aller_projets(…, onglet=None)`, avec « dates » par défaut.

La liste complète depuis v10 vient de `python3 -B rounds/T22/A/genere_a.py`, qui lance aussi `verif_studio`.

**Essais ajoutés** (`essai_a.py`, fonction `t22`) :
- motifs et écarts au centime (000121 réel) ;
- couverture du budget ;
- seuil par défaut, et seuil modifié avec sa date et son auteur ;
- pied du journal sans ligne hors liste ;
- points de la portée dans le sous-titre ;
- bouton « bientôt » ;
- onglet « dates » depuis une liste et depuis la recherche ;
- hôpital posé, dit, depuis le pilotage et depuis la mise à jour ;
- « À savoir, sans blocage » : neutre, puis en alerte avec le motif du point ;
- « À savoir » qui tient dans son cadre ;
- repli D12 ;
- `locMajNatureInit`, pris puis oublié.

Les attendus des sous-titres sont recalculés en Python (plage des dates, n/N).

## 5. Encore ouvert pour le tour 3
1. **Lien « 1 baisse » → liste des écarts calculables** : seulement si B garde un filtre pour les baisses (F4, décision 9).
2. **À vérifier dans Studio par l'arbitre :**
   - le `Patch` de `pmj_lblCalcPoints` (repli D12 prêt) ;
   - `ProjCherche` qui rend un `TProjs` ;
   - TabIndex > 0 : Tab depuis le motif doit aller à Annuler.
3. **« Projet Par »** (gestionnaire) : à ajouter à `colProj` et `TProj` au lot suivant, avec B (contrat).
4. **Questions pour Anand :**
   - le texte du montant négatif ;
   - un seuil de baisse ;
   - l'écriture de « Suivi budgétaire au » par MIHA (D13) ;
   - les droits du journal et des seuils (décision 6).

## Résumé (10 lignes)
1. Revue de B : rien ne casse. Noms, contrat, `aller_projets`, `poser_dates` et `ProjDatesKo`/`Texte` sont employés tels que publiés ; essais A et B OK, `verif_studio` OK.
2. Onglet unique (décision 3) : « Dates et suivi » depuis la recherche et les listes, « Journal » après une mise à jour ; `ProjOnglet` retiré.
3. « Poser les dates » : A en est propriétaire (`poser_dates`, `locMajNatureInit` lu dans l'OnVisible) ; B l'emploie.
4. `ProjFraicheur` (A) : « suivi budgétaire du 07/12/2026 au 08/12/2026 pour 70/119 projets », même phrase sur les quatre écrans.
5. Centimes réels (décisions 1 et 2) : motifs, écarts et vue au centime ; essai avec 000121 et 000249 ; point C de référence 3.
6. Pilotage : « sur 57 des 119 projets · 62 sans budget » ; seuil « par défaut » ou « modifié le … par … » ; points de la portée en texte.
7. Mise à jour : « À savoir, sans blocage », point nouveau dit avec son motif et en alerte ; « saisissez le nouveau cumul ».
8. Repli D12 prêt : les points après enregistrement sont seuls dans `pmj_lblCalcPoints` ; une seule propriété à vider si Studio refuse.
9. F1 : le pied du journal ne compte que les projets lus ; lignes fictives non réécrites ; « Projet Par » existe (classement corrigé).
10. Ouvert au tour 3 : lien « 1 baisse » (selon B), vérifications Studio (Patch, TProjs, TabIndex), questions pour Anand.
