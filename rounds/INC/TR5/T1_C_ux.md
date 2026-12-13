# INC · TR5 · T1 · Table C — Ergonomie : modifier et ajouter un extincteur (13/12/2026)
Lu : CONSIGNE TR5, RELEVE_CODES, COLONNES_EXTINCTEURS, DONNEES l.10-28, DECISIONS (A.1, C.2, D, G.6, M, N), DECISIONS_TR4, SPEC_INC1, B/COMPTE_RENDU ; captures
P5_Etage et P5_EtageFiche ; YAML collés (rounds/T25/app_genere) : Scr_IncEtage, Scr_IncAccueil, Scr_IncCoupe, Scr_IncTournee, Scr_Pole, Scr_Site, Scr_Relire, Scr_Local,
Scr_ProjMaj, Scr_ProjParam, App.Formulas.en.pfx ; `rounds/INC/maquette/chj_blocA_extincteurs.json` (68 fiches du bloc A).
Recalculé (python3, aucun fichier écrit) : points par écran (règle de `B/inc_b.py` l.918) ; contrastes WCAG des jetons PalClair et PalSombre ; largeurs de texte
(formule LargeurTexte, App.Formulas l.239) ; numérotation EXTIN du bloc A. Documentation Microsoft lue : function-errors, function-defaults,
accessible-apps-structure. Lecture refusée (non lues) : function-datasourceinfo, controls/properties-accessibility.

## 1. Profils ECC et sièges
- a11y-architect, accessibility, frontend-a11y : cibles de 24 px (SC 2.5.8), erreur qui dit quoi corriger (SC 3.3.3), pas de double saisie (SC 3.3.7), étiquette et erreur
  liées au champ. silent-failure-hunter : aucune écriture ratée sans message. make-interfaces-feel-better : jetons existants, une action principale par état.
- Sièges : S1 designer d'interfaces métier · S2 spécialiste accessibilité · S3 rédacteur d'interface · S4 contradicteur (un désigné qui reporte une tournée de 35 fiches).

## 2. Avis sur Q1 à Q8
- **Q1 · Entrées.** Modifier : dans la fiche du volet (P5_EtageFiche), « Modifier la fiche » sur la rangée d'actions existante (Y 658), 150 px (texte 96 px en Size 10),
  et « Consulter dans SharePoint (hors MIHA) » ramené de 300 à 256 px (texte 232 px) : 920 + 150 + 8 + 256 = 1 334, bord intérieur du volet (ine_rectPan l.565, ine_lblSP l.1059).
  Ajouter : à droite du titre « Extincteurs du local · n fiches » (ine_lblExtT l.790, Y 322 ; titre de 205 px au plus en Size 11 gras, 238 pour « aucune fiche ») ; étage sans
  aucune fiche : titre de 380 px, le bouton passe dessous, la liste étant vide. Écarté : un bouton par ligne de la liste des locaux (×5 points en galerie, inc_b.py l.919).
  Non désigné : rien de plus qu'aujourd'hui, pas de bouton grisé ; seul le bandeau change (Q6). Désigné sans droit : « Modifier : droit absent » inactif (fond Inactif, comme
  ine_lblSP sans lien, l.1075-1089). Coût : 2 contrôles, 288 → 290 points sur 300 (recompté). S4 : les lignes « Trouvé sur place, absent de la liste » de la feuille (DECISIONS_TR4 l.44) entrent par « Ajouter ».
- **Q2 · Formulaire.** Rangées de deux, ordre de la fiche du volet (ine_galKv l.707) après l'emplacement : Étage | Local ; Code ; Type | Sous-catégorie ; Statut encodé | Expiré ;
  État physique | Benor ; Cartouche | Date du dernier contrôle ; Date d'installation | Date de péremption ; Commentaire. Contrôles déjà employés (seuls de l'appli : 7 et 50) :
  Classic/DropDown@2.3.1 pour l'étage (BU du site) et les 7 colonnes Choice, leurs seules valeurs (COLONNES l.12-21) plus « non renseigné » ; Classic/TextInput@2.3.2 pour code, local, dates, commentaire.
  Ajout : étage, local, code pré-remplis, le reste vide, aucune valeur choisie à la place de la personne ; obligatoires : étage, local, code, et statut (proposé, Question Anand).
  Modification : seuls les champs changés sont contrôlés et écrits (Scr_Relire l.38) : les « 123 », « 2028 », « 1950 » de l'essai ne bloquent rien (RELEVE l.16-17). Avertir sans corriger, sous « À relire » (jamais « à vérifier ») :
  Ok avec expiré, coup, percuté ou illisible (aucun des 124 Ok, DONNEES l.22) ; Nok sans motif visible (IncMotif l.669) ; code qui ne dit plus l'étage ou le local ; local absent de HEL-ISE.
- **Q3 · Code proposé.** Dans le champ, modifiable, avec sa raison dessous ; changer d'étage ou de local ne réécrit pas le code : avertissement et « Reprendre le code proposé » (un clic de la personne).
  Recompté sur le bloc A : 32 locaux sur 44 ne commencent pas à EXTIN01 ; A/S-3 numérote EXTIN01 à EXTIN19 sur 7 locaux, sans doublon. « Suivant du local » donne CHJ/A/-3/08/EXTIN07,
  alors que CHJ/A/-3/15/EXTIN07 existe au même étage. Question Anand : numéro suivant du local (EXTIN07) ou de l'étage (EXTIN20) ?
  Segment local : « 08 » à A/S-3, « 004 » à A/N00 : la proposition copie le préfixe des codes de l'étage ; bloc sans code : « graphie du bloc à confirmer » sous le champ.
  BU = le champ Étage. Les 2 fiches Ch codées -1 avec une BU N03 (RELEVE l.9) : avertissement à l'ouverture, rien n'est corrigé sans la personne. Code déjà pris : écriture refusée (Question Anand).
- **Q4 · Désignés.** Désigné = Lower(User().Email) dans la liste et DataSourceInfo(…, EditPermission) vrai (CreatePermission pour l'ajout), comme gProjDroit (App.Formulas l.481) et
  Scr_Local l.216 ; page Microsoft non relue (lecture refusée). Formule nommée : une modification dans Studio par changement ; liste SharePoint : accord d'Anand (G.6). Question Anand.
  À lui dire : la désignation dans MIHA n'est pas un verrou ; qui a le droit d'écrire dans la liste modifie dans SharePoint (1 fiche déjà modifiée par une autre personne, RELEVE l.3-4).
  Droit non lu (erreur) = lecture seule, jamais un bouton actif.
- **Q5 · Enregistrer.** Comme les locaux (Scr_Local l.185, Scr_Relire l.17-38) : « Relire · n changements » fige la saisie et montre Champ / Avant / Après ; « Écrire n changements »
  (ajout : « Ajouter CHJ/A/-3/08/EXTIN07 ») ; « Revenir à la saisie ». Bouton inactif et « Écriture… » pendant l'écriture (A.1) : un double clic n'ajoute pas deux fiches.
  Conflit : relire la fiche avant Patch, comparer Modifié à colIncExt.Modifie (l.693) ; s'il diffère, rien n'est écrit, les saisies restent, Avant est relu (Scr_ProjMaj l.2007, qui garde
  les saisies, pas Scr_Relire qui fait recommencer) ; ErrorKind.Conflict existe aussi (function-errors). Erreur : IfError, FirstError.Message, saisies gardées.
  Succès : retour à l'étage, fiche ouverte, message dans ine_lblMsg (l.1132, Live poli) ; le bandeau ne date jamais « lus le » plus tard que la lecture des autres fiches.
  Retour arrière : pas de bouton ; l'Avant est dans la relecture. Question Anand : journal MIHA (liste à créer) ou historique des versions SharePoint seul (activé ? non vérifié) ?
- **Q6 · Mots.** 9 textes deviennent faux : bandeau « Lecture seule : MIHA consulte, n'écrit rien » (Scr_IncAccueil l.105, Scr_IncCoupe l.117, Scr_IncEtage l.105, Scr_Pole l.434, Scr_Site l.570),
  Scr_Pole l.587, Scr_IncAccueil l.47, menu « Extincteurs, en lecture seule » (App.Formulas l.219), feuille imprimée « Extincteurs · lecture seule » (Scr_IncTournee l.17). L'infobulle de ine_lblSP (l.1083) reste juste.
  Bandeau (Size 9, place de 244 px) : désigné « Extincteurs modifiables par ce compte » (206 px) ; désigné sans droit « Lecture seule : droit SharePoint absent » (209) ; autres « Lecture seule : modification
  réservée » (199, comme Scr_ProjParam l.1024) ; droits non lus « Lecture seule : droits non lus ». Menu : « Extincteurs : consultation, modification par les personnes désignées ». Feuille : « lecture seule » retiré.
  Messages : « CHJ/A/-3/08/EXTIN03 modifiée dans MIHA : 3 changements écrits le 13/12/2026 à 20 h 05 » ; « … EXTIN07 ajoutée dans MIHA au local 008 … » ; « Rien n'a été écrit : cette fiche a été modifiée par … le …
  pendant votre saisie. La colonne Avant montre la liste ; vos saisies sont gardées. » « Modifiée dans MIHA » dans le message seul (la liste ne garde pas par où l'on a écrit) ; la fiche garde « créée le …, modifiée le … » ; « lu » = lecture par MIHA ; « relevé » plus employé (DECISIONS_TR4 l.84). Nom de la personne sur la fiche : Question Anand.
- **Q7 · Essais.** Écritures seulement sur CHJ/A/08/09/EXTIN03 (ID 560, IncFichesEssai l.666) : modification, conflit (Anand modifie la fiche dans SharePoint entre lecture et écriture), refus (compte sans droit) ;
  ses dates d'essai ne changent pas si on ne les touche pas. Formulaire de cette fiche : sous-titre « Fiche d'essai ». Ajout d'essai : code inscrit d'abord dans IncFichesEssai (nommé et compté
  « d'essai » partout), puis retiré par Anand dans SharePoint, MIHA ne supprimant pas. Question Anand avant toute écriture réelle : la liste des désignés, l'accord pour l'ID 560 et pour la
  fiche d'ajout (quel local, qui la retire, quand), le format des dates, le statut d'un extincteur retiré (risque 3).
- **Q8 · Écran.** Écran à part (nom proposé Scr_IncFiche), pas le volet : Scr_IncEtage compte 288 points sur 300 (118 contrôles), dont 151 pour le cadre commun ; le formulaire en coûte environ 56
  (26 étiquettes et champs, 3 lignes d'aide, 2 titres, liste des changements 16 + 2, 2 boutons de 3, 1 message) : nouvel écran ≈ 207. Et 8 rangées × 72 px (étiquette 22, champ 40, 10) = 576 px
  pour un volet de 578 px, titre et boutons non compris. Mise en page 1 366 × 768 : champs à gauche (X 72 à 872, deux colonnes de 392), à droite la colonne du volet (X 904, 446 px) :
  « Ce qui changera · n », puis « À relire », boutons à Y 682 comme Scr_Relire. Pas d'impression : Print() imprime tout l'écran (DECISIONS_TR4 l.65).
  S4 : 35 fiches de tournée = 35 fois Modifier, Relire, Écrire ; retour sur la fiche écrite, sans « fiche suivante » tant qu'Anand ne la demande pas.

## 3. Risques (du plus grave au moins grave)
- [critique] · Écriture sur une lecture ancienne, qui efface la modification d'un autre · la liste se modifie aussi dans SharePoint (RELEVE l.3-4) · relire et comparer Modifié juste avant Patch, saisies gardées (Q5).
- [critique] · Nouvelle fiche « Ok » sans que personne l'ait choisi (faux calme, DECISIONS_TR4 3) · Defaults() rend les valeurs par défaut des colonnes (function-defaults) ; défauts des colonnes Choice non relevés
  (COLONNES) · écrire les champs explicitement, statut obligatoire sans présélection ; relever les défauts en lecture avant le code.
- [majeur] · Un extincteur retiré compte pour toujours « à vérifier » · retiré = « Disparu » (CONSIGNE l.13) ; « à vérifier » = disparus et en défaut (DECISIONS_TR4 2) ; il reste « ? » orange sur la coupe et
  sur la feuille · Question Anand avant le code : comment distinguer un retrait d'une disparition.
- [majeur] · Ordre du clavier en zigzag · Microsoft : ordre par position, de gauche à droite puis de haut en bas en « Z », TabIndex > 0 traité comme 0 (accessible-apps-structure) ; aucun conteneur dans l'appli · champs par rangées
  de deux à Y identique, dans l'ordre voulu ; aucun arrêt du clavier dans la colonne de droite ; boutons sous le dernier champ (Y 682 > 666).
- [majeur] · Bord des champs illisible en clair · gPal.Bouton #8DA3A6 sur blanc : 2,65:1 (Scr_Relire l.318), sous 3:1 (WCAG 1.4.11), et le champ blanc sur surface blanche n'a que ce bord · If(gPal.Sombre, gPal.Bouton,
  gPal.Encre2) comme Scr_ProjParam l.543 (6,58:1 ; sombre 3,44:1 et champ #DCE6E7 sur surface 12,18:1) ; Encre2 est la bordure de champ de C.2.
- [majeur] · Désignation prise pour un verrou · « Consulter dans SharePoint » mène à la liste, où écrit qui en a le droit · le dire à Anand ; le verrou réel est le droit SharePoint (Q4).
- [majeur] · Formulaire dans le volet · 288 + 56 > 300 ; 576 px de champs pour 578 px · écran à part (Q8).
- [mineur] · Erreurs en orange, couleur du disparu (DECISIONS_TR4 l.24) · le rouge Danger n'est employé nulle part dans le module · triangle 16 px et texte Encre semi-gras, comme le bandeau en erreur (ine_imgBande l.24-33) ;
  erreurs dans un Label Live (D), focus sur le premier champ fautif (SetFocus sur un champ, leçon 5).
- [mineur] · Étiquettes muettes au lecteur d'écran · le libellé visible est un Label à part · AccessibleLabel = texte visible exact, plus « obligatoire » et l'erreur ; titre Heading1, groupes Heading3 (ine_lblExtT).
- [mineur] · Format de date caché · HintText disparaît à la saisie ; contraste du HintText classique non vérifié · format dans l'étiquette ; contrôle de ProjErreurSaisie (l.477 : « date attendue jj/mm/aaaa »)
  si Anand retient le jour complet ; « Expiré » toujours choisi à la main, jamais déduit d'une date.
- [mineur] · « Modifiée dans MIHA » lu comme un fait durable · la liste ne garde pas par où l'on a écrit · le mot seulement dans le message de succès (Q6).
- [mineur] · Feuille imprimée plus ancienne que la fiche · une écriture après l'impression · l'identifiant porte l'heure de lecture (DECISIONS_TR4 9) ; « lecture seule » retiré de la feuille.
- [mineur] · Tailles · N.3 · étiquettes Size 10, champs et boutons Size 11, titre 18, rien sous 9 ; champs de 40 px, boutons de 36 à 48 px (au moins 24 px, SC 2.5.8).

## 4. Planches P6 (8)
1. P6_EtageFiche — fiche EXTIN01 d'A/N00/004 avec « Modifier la fiche » et « Consulter dans SharePoint », bandeau « Extincteurs modifiables par ce compte » (état : désigné).
2. P6_EtageLocal — volet du local 008 d'A/S-3 avec « Ajouter un extincteur » ; vignette : local sans fiche par « Tous les locaux » (état : désigné, local sans fiche).
3. P6_EtageLecture — même fiche sans bouton, bandeau « Lecture seule : modification réservée » ; vignette « Modifier : droit absent » (états : non désigné, désigné sans droit).
4. P6_FicheSaisie — EXTIN03 du local 008 (disparu), saisie d'exemple : statut Ok, Benor et cartouche lisibles, date du dernier contrôle ; « Ce qui changera · 4 » (état : saisi).
5. P6_FicheRelire — la même, champs figés, Champ / Avant / Après, « Écrire 4 changements » et « Revenir à la saisie » (état : confirmation).
6. P6_FicheAjout — ajout au local 008 : étage, local, code proposé pré-remplis, statut vide signalé obligatoire, « À relire : Ok avec cartouche illisible » (états : vide, erreur, avertissement).
7. P6_FicheConflit — « Rien n'a été écrit : modifiée par … pendant votre saisie », Avant relu, saisies gardées ; vignette refus de SharePoint (états : conflit, erreur d'écriture).
8. P6_EtageSucces — retour à l'étage, message « … modifiée dans MIHA : 4 changements écrits … », ligne du local recalculée, thème clair (état : succès).
