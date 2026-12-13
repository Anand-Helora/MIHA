# INC TR5 · T1 · Table A — Terrain : modifier et ajouter un extincteur dans MIHA (13/12/2026)

## 1. Profils ECC appliqués et sièges
- Grilles (contenu tiers, lues comme grilles) : `silent-failure-hunter` (aucune écriture ratée prise pour faite), `click-path-audit` (le bouton fait ce qu'il dit),
  `quality-nonconformance` (constat, preuve, clôture vérifiée), `council` (quatre voix, dont un contradicteur).
- **Responsable SIPP** : « La fiche doit dire ce qui a été constaté, pas ce que la liste met par défaut ; et un appareil retiré ne doit pas rester à vérifier. »
- **Technicien de maintenance incendie** : « Je reporte ma feuille ligne par ligne : mêmes colonnes, même ordre, sans 15 s d'attente entre deux appareils. »
- **Conseiller en prévention** : « Si le code est aussi sur l'appareil (non vérifié), MIHA ne le change jamais sans le dire, et ne crée pas un doublon d'un disparu. »
- **Contradicteur** (gardien du « truc simple ») : « Avertir, oui ; bloquer, seulement sur le code. Et la règle de numérotation dite par Anand n'est pas celle des données. »

## 2. Avis sur Q1 à Q8
**Q1 · Entrées.** Modifier : bouton « Modifier la fiche » dans le volet de la fiche, à côté de « Consulter dans SharePoint (hors MIHA) » (Scr_IncEtage l.1059-1086).
Ajouter : « Ajouter un extincteur dans ce local » dans le volet du local, sous « Extincteurs du local · n fiches » ou « … : aucune fiche » (l.790-798) ; c'est là
que se reportent les lignes « Trouvé sur place, absent de la liste » de la feuille (P5_Tournee). Un étage sans fiche s'ouvre déjà (« Ouvrir l'étage », Scr_IncCoupe
l.1289) : c'est le cas d'ajout le plus probable (56 étages de CHJ sans fiche, DONNEES_MAQUETTE l.31). Pas de bouton par ligne de la liste (budget, Q8).
Non désigné : rien de plus qu'aujourd'hui, pas de bouton grisé ; seul le bandeau change (Q6). **Question Anand** : ajout à CHJ seul ou sur tout site (toute tuile
mène à la coupe incendie, Scr_Site l.310 ; aucune fiche hors CHJ, DONNEES l.15) ? Encodage au bureau après la tournée, ou sur un portable (PC seul, DECISIONS G.7) ?

**Q2 · Formulaire.** Modifier, dans l'ordre de la feuille (P5_Tournee) : en tête fixe le code complet, le local, le type, le statut encodé (6 fiches dans A/S-3 local 8 : la ligne voisine est l'erreur probable) ;
puis Statut en 3 boutons (V Ok, X Nok, ? Disparu), les défauts dans l'ordre de la feuille (Expiré, État physique, Benor, Cartouche ; N.2), Date dernier contrôle, Commentaire ; « Identité » repliée en dessous.
Ajouter : identité d'abord (local du volet, code proposé, type) puis constat ; obligatoires : local, code, type (« Inconnu » existe, COLONNES l.12), statut ; boutons pour 2 à 5 choix (COLONNES l.12-21, RadioSvg l.285).
Local pris dans l'étage, autre numéro averti (3 fiches du bloc A en local « Existe = Non », DONNEES_MAQUETTE l.79-80). Constat jamais pré-rempli : 22 disparus « Valide » sans signification (DONNEES l.23 ; Defaults, §3).
Avertir sans corriger (DONNEES l.19-22) : Ok avec Expiré Oui, Percuté, Coup, Illisible (aucun des 124 Ok) ; Nok sans motif (IncMotif l.669) ; X ou ? → V sans remarque. Bloquer : forme du code, code pris. Dates (RELEVE l.16) : rien d'office.
**Question Anand** : précision de chaque date (jj/mm/aaaa comme Scr_Utilisation l.706, mois/année, année ; aucun Expiré calculé, AVIS_SIPP l.60) ; « Faite le » → « Date dernier contrôle » ? les 3 types « mixtes » (DONNEES l.24) ?

**Q3 · Code proposé.** Recalcul sur les 68 fiches du bloc A (chj_blocA_extincteurs.json ; 228 autres non examinées ici) : **le numéro suit l'étage, pas le local**. 9 étages sur 12 vont de 01 à n sans trou ; 32 locaux sur 44
commencent après 01 (A/N00 : local 4 EXTIN01-02, local 13 EXTIN03, local 28 EXTIN04) ; 2 doublons (A/N01 EXTIN02, locaux 20 et 56 ; A/N03 EXTIN06, locaux 11 et 27), 1 trou (A/N04 sans 03). « Suivant du local » : A/S-3 local 15
→ CHJ/A/-3/15/EXTIN08, numéro déjà porté par CHJ/A/-3/01/EXTIN08 ; « suivant de l'étage » → EXTIN20. **Question Anand** : par local ou par étage ? Segments : bloc = graphie des codes du bloc (Ad.G, Ch, Cu, Ec, RELEVE l.11),
sinon celle de la BU, dite « sans précédent » ; étage N0x → 0x, S-x → -x (RELEVE l.8), N01b et N02b du bloc N (chj_etages.json) : **Question Anand** ; local à la largeur des codes de l'étage (A/N00 : 004, 013, 028 ; ailleurs 2 chiffres).
Ch -1 avec BU N03 (RELEVE l.9) : MIHA place par la BU (App.Formulas l.693, filtre `Bu` de Scr_IncEtage l.6), donc à N03 ; écart dit, pas corrigé (**Question Anand** : lequel est juste ?). Changer de local ou d'étage : la BU suit
l'étage choisi (sinon la fiche reste à l'ancien) ; nouveau code proposé, ancien gardé tant qu'on ne valide pas. **Question Anand** : le code est-il sur l'appareil (la feuille demande « le code lu sur l'appareil », P5_Tournee) ?

**Q4 · Personnes désignées.** `DataSourceInfo` ne vérifie les droits qu'avec Dataverse, renvoie true s'il ne peut pas les déterminer, et le serveur revérifie à
l'écriture (learn.microsoft.com/en-my/power-platform/power-fx/reference/function-datasourceinfo) : les gardes de Scr_Local l.216 et App.Formulas l.481 ne filtrent
donc rien sur SharePoint (déduit de la page, non essayé). `User().Email` renvoie l'UPN, pas l'adresse SMTP (learn.microsoft.com/en-my/power-platform/power-fx/
reference/function-user) : comparer en minuscules. Pour quelques personnes, une formule nommée comme IncFichesEssai (l.666) suffit ; chaque changement = collage par
Anand ; une liste SharePoint l'éviterait mais c'est une liste nouvelle (G.6). Désigné sans droit : refus au Patch, dit tel quel, saisie gardée.
**Question Anand** : noms, UPN, et droit de modifier « Helora - Extincteurs » vérifié pour chacun ?

**Q5 · Enregistrer.** Modèle Scr_Relire l.433 : relire la fiche par ID, comparer « Modifié », sinon « modifiée par … à … pendant votre saisie ; rien n'a été écrit ».
À éviter, la V2 : SubmitForm puis sortie du mode édition sans regarder le résultat (src/screens/Scr_SIPP_Extincteur.pa.yaml l.1438), aucun champ requis (l.832-1354).
Confirmation avant écriture : champs changés seuls, avant → après ; Patch des seuls champs changés (photos et Équipement patrimonial, 1 fiche liée, DONNEES l.29,
intacts). Après : IncCharger (1,1 s de lecture et 0,3 s de calcul, ESSAIS_STUDIO l.79), pas HEL-ISE ; « enregistrée » seulement après relecture réussie.
Trace : Créé par et Modifié par montrés (la V2 le faisait, l.338). **Question Anand** : historique des versions activé sur la liste ? Retour arrière hors MIHA, par lui.

**Q6 · Vocabulaire.** « Lecture seule » est écrit à 7 endroits : Scr_IncAccueil l.47 et l.105, Scr_IncCoupe l.117, Scr_IncEtage l.105 et l.1083 (nom accessible), feuille Scr_IncTournee l.17, menu App.Formulas l.219.
Non désigné : « Consultation · les fiches d'extincteurs sont modifiées par des personnes désignées ». Désigné : « Vous pouvez modifier et ajouter des fiches d'extincteurs ; MIHA écrit dans Helora - Extincteurs ».
Plans, hydrants, détection : « consultation ». Feuille : retirer « lecture seule » (elle dit déjà « Statuts encodés, pas des verdicts »). « Modifiée / ajoutée dans MIHA » : seulement dans le message qui suit l'écriture ;
relue, MIHA ne sait plus d'où vient la modification (colIncExt n'a que Créé et Modifié, l.693) : sur la fiche, « modifiée le … par … ». « Fiche d'essai » : toute fiche de IncFichesEssai, toujours nommée.
**Question Anand** : un retiré passé « Disparu » reste « à vérifier » (DECISIONS_TR4 2) et revient sur chaque feuille : comment le distinguer ? Un appareil remplacé : même fiche modifiée, ou nouvelle fiche
et l'ancienne « Disparu » ?

**Q7 · Essais.** Seulement l'ID 560, puis une fiche créée pour l'essai. Avant : relever ses valeurs (Disparu, Mousse, Standard, Expiré Non, Valide, Benor et cartouche Lisible, local 9 : chj_blocA ; « 123 », « 2028 », « 1950 »,
« test de commentaires » : DONNEES l.27-28, champ par champ). Ordre : commentaire seul (aucun chiffre ne bouge) ; Disparu → Ok (la case A/N08 « ?1 * » et « 172 à vérifier » doivent changer, DECISIONS_TR4 l.20) ; restauration
à l'identique, vérifiée par relecture. Ajout : code mis d'abord dans IncFichesEssai (l.666), A/N08 local 9, EXTIN04 proposé puis changé en EXTIN99 (code modifiable, aucun numéro réel pris), commentaire « FICHE D'ESSAI MIHA » ;
suppression par Anand dans SharePoint (MIHA ne supprime pas ; comme J.3). Conflit : Anand modifie l'ID 560 dans SharePoint pendant une saisie. **Question Anand**, avant toute écriture : accord écrit ; l'ID 560 est-il
un vrai appareil disparu (alors retour à Disparu) ? qui supprime la fiche d'essai, et quand ? un compte sans droit pour essayer le refus ?

**Q8 · Écran.** Écran à part : Scr_IncEtage était à 287 points sur 300 (117 contrôles, rounds/INC/CODE/B/COMPTE_RENDU.md l.15, avant les corrections du 13/12) ;
les 12 champs cités par Anand, le code, les avertissements et la confirmation n'y tiennent pas. Condition : revenir à l'étage sans relire HEL-ISE ; l'OnVisible relit l'étage à chaque visite
(Scr_IncEtage l.6), 15 s (ESSAIS_STUDIO l.27-28) : reporter les 35 lignes du bloc A, c'est près de 9 min d'attente (35 × 15 s, calcul). « Enregistrer et fiche
suivante » dans l'ordre de la feuille (étage du haut vers le bas, puis local, pied de P5_Tournee) : à montrer, à garder si Anand le veut. Rien à imprimer :
la feuille reste l'outil du terrain.

## 3. Risques (du plus grave au moins grave)
- [critique] · Numéro « suivant du local » : deux appareils de même numéro sur un étage · chj_blocA recalculé (32 locaux sur 44 ; A/S-3 local 15 → EXTIN08 déjà pris)
  · trancher la règle avec Anand avant le code ; numéros pris à l'étage visibles.
- [critique] · Écriture refusée ou perdue lue comme faite (droits, réseau, conflit) · V2 l.1438 ; DataSourceInfo sans effet sur SharePoint (page citée) ; 122 fiches
  aux sous-sols (RELEVE l.8), réseau non vérifié · IfError sur chaque Patch, saisie gardée, « rien n'a été écrit », « enregistrée » après relecture seulement.
- [majeur] · Fiche déplacée qui reste à l'ancien étage ou sort de l'écran · placement par BU (App.Formulas l.693, Scr_IncEtage l.6) · BU déduite de l'étage, jamais saisie.
- [majeur] · Doublon : ajout d'un appareil déjà encodé (disparu retrouvé, local « Existe = Non », Ch -1/N03) · 22 disparus dont 9 à EC/N00 (DONNEES l.18,
  DECISIONS_TR4 6) · avant de créer, montrer les fiches du local et les disparus de l'étage : « est-ce l'un d'eux ? ».
- [majeur] · Constat inventé par une valeur par défaut (« Valide », « Non ») · DONNEES l.23 ; `Defaults` renvoie les valeurs par défaut de la liste (learn.microsoft.com/en-au/power-platform/
  power-fx/reference/function-defaults) · rien de pré-rempli, vide écrit vide, « non renseigné » affiché.
- [majeur] · Retiré passé « Disparu » : à vérifier pour toujours, imprimé à chaque tournée · CONSIGNE l.13 ; DECISIONS_TR4 2 et 9 · Question Anand (Q6).
- [majeur] · Erreur de ligne au report, aggravée par 9 min d'attente · A/S-3 local 8 (6 fiches) ; ESSAIS_STUDIO l.27-28 · code complet et type en tête, retour sans
  relecture de HEL-ISE, confirmation avant → après.
- [mineur] · Date libre (« 123 ») comptée « date de contrôle encodée » · Scr_IncCoupe l.57 (Ctrl, App.Formulas l.693) · forme validée selon la réponse d'Anand.
- [mineur] · Code changé dans la liste, pas sur l'appareil · P5_Tournee (« code lu sur l'appareil ») · ancien code gardé par défaut, avertissement.
- [mineur] · Fiche d'essai comptée comme réelle, ou oubliée · IncFichesEssai l.666 ; MIHA ne supprime pas · code ajouté avant l'essai, suppression datée par Anand.
- [mineur] · « Lecture seule » affiché à côté d'un bouton Modifier · 7 endroits (Q6) · textes de Q6.

## 4. Planches P6 proposées (8)
1. P6_FicheNonDesigne · fiche vue par une personne non désignée : rien de plus qu'en P5, bandeau « Consultation » · état lu.
2. P6_Modifier · CHJ/A/08/09/EXTIN02 (Nok, expiré) en modification, ordre de la feuille, X → V saisi, avertissement « Ok avec Expiré = Oui » · état saisi.
3. P6_AjoutLocal · local sans fiche d'un étage de CHJ : code proposé, numéros pris à l'étage, fiches du local et disparus de l'étage · état vide.
4. P6_AjoutErreur · même ajout : code déjà pris, forme du code fausse, statut manquant · état erreur.
5. P6_Confirmer · avant → après, champ par champ, « rien n'est encore écrit » · état confirmation.
6. P6_Conflit · fiche modifiée dans SharePoint pendant la saisie : qui, quand, rien écrit, saisie gardée · état conflit.
7. P6_Refus · écriture refusée (droits ou réseau) : message, saisie gardée, Réessayer · état erreur d'écriture.
8. P6_Deplacer · changement de local et d'étage : BU qui suit, nouveau code proposé, ancien gardé ; écart Ch -1/N03 montré · état écart.
