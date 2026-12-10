# T21, table B, tour 3 — Confrontation avec A et les experts

10 décembre 2026, vers 01 h 45. Ce document part de quatre lectures :
- `X/ARBITRAGE_2.md` (essai réel dans Studio et 9 décisions) ;
- `X/AVIS_FINANCE_2.md` (F16 à F24) et `X/AVIS_DIRECTION_2.md` (D22 à D30) ;
- `A/REVUE_DE_B.md` (B1 à B9) ;
- `A/PROPOSITION.md` §4 et `A/t21_a.py` dans sa version 3 en cours : `ProjEcartTexte`, `ProjFraicheur` court, `ProjFraicheurDetail`,
  `ProjMajTexte(t)`, `ProjTableau.Retrait`, `ProjPorteeNom`.

Tout ce que je reprends est dans `t21_b.py` version 3 et vérifié par `essai_b.py`, avec le vrai A.

## 1. Accords (appliqués dans la version 3)

| Sujet | Qui le demande | Ce que fait B |
|---|---|---|
| Montant d'un projet en euros entiers partout, atlas compris | Arbitrage 2.1, B1, D25, F19 | `ProjMontant` dans l'atlas (plus aucun k€ ni M€ par projet, testé) ; `ProjCourt` n'est plus employé par B, qui n'affiche aucun agrégat. |
| Une seule écriture de l'écart d'un projet (€ et %) | Arbitrage 2.1, D25, F24 | `ProjEcartTexte(v, budget)` de A : note des Écarts de la File (« écart +2 925 300 € · +19 502 % »), note du point A, colonne de l'atlas sous les points A et B (colonne élargie à 214 px). |
| Sous-titre court, le même sur les quatre écrans | Arbitrage 2.3, D24 | Le sous-titre est `ProjFraicheur(t)` de A, et rien d'autre : « suivi budgétaire au 08/12/2026 · 70/119 suivis ». `t` = projets affichés. Le détail (`ProjFraicheurDetail`) et l'origine des dates (`ProjFraicheurAide`) sont au survol. « montants TVAC » passe au pied de la File. |
| Fraîcheur par portée | Arbitrage 2.4, F18 | Rien à changer : B passait déjà `t`. A filtre maintenant le journal sur `t`. |
| « Total HELORA » | Arbitrage 2.8, D28 | Le fil et le titre de l'atlas viennent de `ProjPorteeNom(site, bassin, "")` (A). Le premier choix de la liste « Hôpital » est le nom de la ligne « total » de `ProjTableau`. « Tous les hôpitaux » a disparu. |
| « non calculé » en toutes lettres ; « n. c. » seulement dans une case de moins de 60 px, avec info-bulle | Arbitrage 2.7, D29 | Textes, puces et listes disent « non calculé ». « n. c. » reste dans les comptes de 40 à 48 px : onglets de phase et de la File, liste « Hôpital », case du bandeau. Chacun a l'info-bulle « … : non calculé », et son nom accessible dit « non calculé » (testé). |
| `gProj` défini une seule fois, par A | B2 | B appelle `ProjetsCharger(false)` (qui crée `gProj`), puis pose seulement `Vue`. Plus aucun `Set(gProj, {…})` dans B (testé). |
| Un seul voile `gCharge` | B5 | `LIRE = ProjetsCharger(true)`, `LIRE_SI = ProjetsCharger(false)`. |
| Liste « Hôpital » au clavier | B3, arbitrage (consigne du tour 3) | Le nom accessible du bouton dit « liste ouverte … » ou « liste fermée … ». Après un choix, `SetFocus` rend le focus au bouton (testé). La galerie a `TabIndex 0`. |
| Mêmes mots que A | B4 | « aucun suivi budgétaire » dans les cellules, onglet « Aucun suivi » ; « Bassin Est » ; « HEL · hors bassin : 1 projet, hors carte ». « 9 sites » a disparu avec l'ancien sous-titre. |
| Retrait de la liste « Hôpital » | B6 | `ProjTableau.Retrait` (A). |
| Survol des bulles | B7 | `miha.SURVOL`, comme les autres boutons. |
| Ordre de tabulation des bulles | B8 | Les bulles sont dessinées et parcourues dans l'ordre de `ProjSites` : CHJ, CHL, CHN, CHT, KEN, CON, CHW, LNI. CON et LNI, voisines de KEN, viennent après lui, donc au-dessus. Le nom accessible commence par le bassin. |
| L'essai ne recopie plus les textes de A | B9 | Motif de C, écarts, fraîcheur, nom de HEL : l'essai évalue la fonction de A et compare. Plus aucun texte de A recopié. |
| 000209 (budget à 0 €) n'est pas dans « Budget à encoder » | D30, F24 | Définition de l'onglet : « … · budget à 0 € avec une estimation : 000209 (point C). » Le n° est calculé. |

## 2. Désaccords ou réserves qui restent

1. **Le pourcentage dans les listes.** J'applique `ProjEcartTexte` (arbitrage 2.1). La réserve de D19 au tour 1 reste vraie :
   « +19 502 % » sur 000180 (budget 15 000 €) est le texte le plus voyant de la ligne. Il ne sert pas à décider, puisque le tri se
   fait sur l'écart en euros. Je le garde, parce qu'une seule écriture vaut mieux que deux. **Question 1 à Anand.**
2. **Un sous-titre de suivi budgétaire sur le planning**, écran sans montant. D24 le relève, mais l'arbitrage veut la même phrase sur
   les quatre écrans : je suis l'arbitrage.
3. **« n. c. » ou un tiret dans les cases étroites.** D29 proposait un tiret ; l'arbitrage 2.7 tolère « n. c. » avec info-bulle. Je
   suis l'arbitrage : un tiret peut se lire « zéro » ou « rien ».
4. **L'ordre des phases.** L'ordre du cycle s'applique partout (arbitrage 4 du tour 1). D6 reste ouvert : à Jolimont, l'Exécution
   est sous la ligne de flottaison. **Question 2 à Anand.**
5. **Libellé « Écarts » court** (D8 proposait « Écarts estimation − budget »). La barre fait 1 337 px sur 1 348. La définition
   écrite sous l'onglet dit ce que l'onglet compte.
6. **N° FM partagé** (F12, F24). F24 propose de l'écrire dans la vue projet : c'est l'écran de A. B n'ajoute pas d'onglet, faute de
   place.
7. **Revue de A par B** :
   - R9 (« 00-0000000 » n'est pas provisoire) reste ouvert ; A l'a mis dans ses questions à Anand.
   - R7 et R11 n'ont pas été revus de mon côté.
   - Aucun désaccord sur le reste.
8. **Clôturés avec un filtre d'hôpital.** Les maquettes affichent « aucun clôturé », parce que les données d'essai ne connaissent pas
   le site de 52 clôturés. MIHA comptera les vrais. Ce n'est pas un défaut du code.

Je n'ai aucun désaccord avec la revue de A : les neuf constats sont repris.

## 3. Ce que je reprends de A sans le recalculer

Les fonctions de A employées par B, au contrat (26) :
- lecture : `ProjetsCharger` ;
- phases et sites : `ProjEnCours`, `ProjSiteNom`, `ProjSiteSous`, `ProjBassin`, `ProjPorteeNom`, `ProjCransSvg`, `ProjCransTexte` ;
- règles : `ProjRegle`, `ProjRegleOk`, `ProjRegleTitre`, `ProjRegleTexte`, `ProjRegleMotif`, `ProjAmpleur` ;
- ordre : `ProjOrdre`, `ProjOrdreRegle` ;
- montants et dates : `ProjMontant`, `ProjEurSigne`, `ProjEcartTexte`, `ProjCouv`, `ProjDate`, `ProjFinDepassee`, `ProjFmProvisoire` ;
- fraîcheur : `ProjFraicheur`, `ProjFraicheurDetail`, `ProjFraicheurAide`.

Les tables `ProjSites`, `ProjTableau` (avec `Retrait`) et `ProjRegles`. Les variables `gProj`, `gProjEtat`, `gProjDroit`,
`gProjParamErreur`, `gProjLu`. En Python : `barre_vues`, `lue_relire` et `SITES`.

## 4. Ouvert pour Anand (questions courtes)

1. Faut-il garder le pourcentage de l'écart dans les listes (« +19 502 % » pour un budget de 15 000 €), ou le réserver à la vue
   projet ?
2. Dans les listes, faut-il l'Exécution d'abord, ou l'ordre du cycle (aujourd'hui) ?
3. Le sous-titre « suivi budgétaire au … » sur le planning, qui n'affiche aucun montant : faut-il le garder pour l'uniformité ?
4. Un N° FM porté par deux projets (24/3001202 : 000021 et 000139) : faut-il le signaler, et où ?
5. « 00-0000000 » (000000, HEL) : est-ce un N° FM provisoire ?
6. L'atlas : utile tel quel (couverture par champ), ou à retirer de la barre au lot suivant (D20) ?
