# INC TR5 · Tour 1 · Table B : données et Power Apps (13/12/2026)
Lu : CONSIGNE TR5, RELEVE_CODES, COLONNES_EXTINCTEURS, App.Formulas.en.pfx (bloc INC l.661-698, Projets l.474-481), Scr_IncEtage, Scr_IncCoupe, Scr_IncAccueil,
Scr_IncTournee, Scr_ProjMaj, Scr_ProjParam, Scr_Local, Scr_Utilisation, DECISIONS, REPRISE, T23/CONSIGNE, ESSAIS_STUDIO, CODE/B/COMPTE_RENDU, docs/T12 et T13,
`rounds/INC/maquette/chj_blocA_extincteurs.json` (« json » ci-dessous : 68 fiches du bloc A de CHJ, lues le 12/12 à 13 h 10). Recalculs python3 sans écriture :
points des écrans (règle de inc_b.py l.918), numérotation et chiffres du local des codes du bloc A. Documentation Microsoft : adresses citées en ligne.

## 1. Profils ECC et sièges
- Grilles lues comme grilles (contenu tiers) : silent-failure-hunter (erreur avalée, succès partiel tu, repli trompeur), security-reviewer (contrôle d'accès
  côté client), database-reviewer (clé unique, référence BU, écrasement concurrent), transposées à SharePoint et Power Fx.
- **S1 Architecte Power Fx** : Patch, UDF partagées avec IncCharger, points. **S2 SharePoint** : Lookup, Choice, Number, Text, Note, délégation, versions.
- **S3 Sécurité et pannes silencieuses** : droits, conflits, doublons, fiche invisible. **S4 Contradicteur** : « un contrôle Form avec SubmitForm suffit »,
  « tout relire est plus sûr », « DataSourceInfo dit déjà qui peut écrire ». Retenu : le repli « tout relire » (Q5) ; rejeté : Form (Q8), DataSourceInfo (Q4).

## 2. Avis sur Q1 à Q8
**Q1 Entrées.** Modifier : « Modifier la fiche » dans la fiche d'un extincteur de Scr_IncEtage, près du lien SharePoint (`ine_lblSP`, Scr_IncEtage.yaml l.1059-1083).
Ajouter : dans le volet d'un local, y compris un local sans fiche (la liste des locaux vient de HEL-ISE « Existe = Oui », OnVisible l.5), étage et local déjà connus.
Non désigné : rien de plus qu'aujourd'hui, boutons absents et non grisés (précédent Projets, rounds/T17/A/CONFRONTATION.md l.63). Fiches hors des locaux listés et
les 2 fiches Ch « -1 / N03 » : modifiables comme les autres, avec l'avertissement de Q3.

**Q2 Formulaire (angle données).** 14 champs : code, étage, local, type, sous-catégorie, statut, expiré, état physique, Benor, cartouche, 3 dates, commentaire. Choix : listes déroulantes
`Choices([@'Helora - Extincteurs'].Statut)`… (précédent `Choices([@'HEL-ISE']…)`, Scr_Local.yaml l.6), aucune valeur hors colonne. BU : pas un champ, déduite de l'étage dans colIncBU (`Title = site/bloc/étage`).
Local : locaux HEL-ISE de l'étage (rapprochés par `Local = Value(dernier segment)`, Scr_IncEtage l.5). Obligatoires (avis B) : code, BU, local ; sans BU la fiche disparaît de tous les étages
(filtre `Bu = site/bloc/étage`, Scr_IncEtage l.5 ; Site vide, App.Formulas l.693). Avertir sans corriger par IncMotif (l.669) : « Ok » avec expiré, percuté, coup ou illisible ; « Nok » avec « aucun motif visible ».
Dates (Texte, 885 cases vides sur 888, RELEVE l.16) : avis B jj/mm/aaaa contrôlé par ProjLitDate et ProjErreurSaisie (l.474, l.478) ; « 123 », « 2028 », « 1950 » montrés tels quels, réécrits
seulement si la personne les change ; aucune règle de péremption. **Question Anand** : statut obligatoire à l'ajout ? dates en mm/aaaa ou aaaa aussi ?

**Q3 Code proposé.** Forme `Site/Bloc/Étage/Local/EXTINnn` (296 sur 296, RELEVE l.7). Bloc = 2e segment des codes du même site et bloc BU (Ad.G, Ch, Cu, Ec, RELEVE l.11), sinon graphie de la BU, signalée « sans exemple ».
Étage : N0x → 0x, S-x → -x (RELEVE l.8) ; étages « b » : aucun exemple. Local : nombre de chiffres des codes du même étage (bloc A : N00 en 3, 004, 013, 028 ; 11 autres étages en 2, json), sinon 2 au moins (258 sur 296, RELEVE l.10).
**Écart avec la règle dite** : le bloc A numérote EXTIN **par étage**, pas par local (S-3 : 01 à 19 sur 7 locaux, local 08 = 01 à 06, local 01 = 08 et 10 ; 9 étages sur 12 continus de 01 à n ; EXTIN02 deux fois en N01,
EXTIN06 deux fois en N03 ; json ; autres blocs non vérifiés). Ch, 2 fiches -1 à BU N03 (RELEVE l.9) : montrées à N03 (filtre par BU), avertissement sans correction. Changer d'étage : la BU suit (Lookup tiré de colIncBU).
Changer de local ou d'étage : code actuel et code proposé côte à côte, la personne choisit ; garder l'ancien crée le premier écart code/local (aucun aujourd'hui, RELEVE l.10). Code déjà pris : refus (risque 4).
**Question Anand** : numéro suivant du local ou de l'étage ? code des étages « b » ? Ch : -1 ou N03 ? un extincteur déplacé garde-t-il son code ?

**Q4 Personnes désignées.** `User().Email` « returns the user's UPN and not the SMTP email address » (learn.microsoft.com/en-ca/power-platform/power-fx/reference/function-user) : comparer `Lower(User().Email)` à des UPN en minuscules.
`DataSourceInfo` « returns true if it cannot determine… only possible when using Microsoft Dataverse », « not supported in Microsoft Lists » (learn.microsoft.com/en-ca/power-platform/power-fx/reference/function-datasourceinfo) :
sur SharePoint il ne prouve rien. Hors INC, Projets, Paramètres et Locaux s'y fient (App.Formulas l.481, Scr_ProjParam l.1451, Scr_Local l.216) : non vérifié avec un compte lecteur. Désigné sans droit : le serveur refuse au Patch
(« Permissions will be checked again by the server », même page), IfError le dit. Liste : avis B, formule nommée `IncDesignes` près de IncFichesEssai (l.666), sans modification SharePoint (G.6, K.8) ; variante, une ligne de
« MIHA - Paramètres » (versions activées, docs/T12 l.86), modifiable sans publier. La liste MIHA n'est pas une sécurité : qui peut modifier la liste dans SharePoint le peut sans MIHA.
**Question Anand** : formule ou Paramètres ? quels UPN ? restreindre les droits de la liste « Helora - Extincteurs » aux désignés ?

**Q5 Enregistrer.** Modèle Scr_ProjMaj l.2007 et Scr_ProjParam l.870 : relire `First(Filter('Helora - Extincteurs', ID = id))` (sur ID, seul « = » est délégué : learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-sharepoint-online),
comparer `'Modifié'` à colIncExt.Modifie ; différent : rien écrit, « modifiée par X le … pendant votre saisie », valeurs relues. `Patch(liste, f, {…})` laisse les autres colonnes (« without affecting other properties »,
learn.microsoft.com/en-us/power-platform/power-fx/reference/function-patch) : jamais Picture, Photo_Benor, Équipement patrimonial. `Statut: {Value: …}`, `BU: {Id: b.Id, Value: b.Title}` : forme non documentée pour SharePoint, précédent publié
`Projet: {Id, Value}` (l.2007) ; champ inchangé = valeur de f ; ajout = `Defaults` + toutes les colonnes explicites. Chaque étape sous IfError : les formules chaînées continuent après un échec (learn.microsoft.com/en-us/power-platform/power-fx/reference/function-iferror).
Collections : scinder IncCharger (l.693) en IncPreparer (colIncSrc → lignes de colIncExt, ajout ou remplacement par Id) et IncCompter (colIncEtages, colIncSites, colIncPoles, gIncSyn, en mémoire) ; après Patch : ligne rendue → IncPreparer → IncCompter ;
coupe et étage se refont à l'ouverture (Scr_IncCoupe l.5, Scr_IncEtage l.5) ; repli IncCharger complet, 75 + 1 116 + 317 ms (ESSAIS_STUDIO l.79). Trace : Modifié par, à ajouter à colIncExt (l.693). Retour arrière : par Anand dans SharePoint, jamais par MIHA. **Question Anand** : versions actives sur la liste (rien dans docs/T12, T13) ?

**Q6 Vocabulaire (angle données).** Six endroits à changer ensemble : bandeau « Lecture seule : MIHA consulte, n'écrit rien » (Scr_IncAccueil l.105, Scr_IncCoupe l.117,
Scr_IncEtage l.105), « en lecture seule » (Scr_IncAccueil l.47, menu App.Formulas l.219), « MIHA n'écrit rien » (Scr_IncEtage l.1083), feuille (Scr_IncTournee l.17).
« modifiée dans MIHA » et « ajoutée dans MIHA » sont invérifiables : aucune colonne ne garde l'origine (COLONNES l.7-27) ; dire « modifiée le … par … ». Le filtre « Modifiées »
(jour de Modifié > jour de Créé, l.693 ; DECISIONS_TR4 §8) comptera les écritures de MIHA ; une fiche ajoutée puis corrigée le même jour n'y entre pas.

**Q7 Essais.** Avant toute écriture : accord explicite d'Anand, valeurs de l'ID 560 sauvegardées (docs/sauvegardes), chaque écriture consignée avec son retour arrière
(REPRISE l.21). Pas de liste d'essai : un essai dans Studio écrit dans la vraie liste (un seul Id, COLONNES l.3). Sur 560 (CHJ/A/08/09/EXTIN03, IncFichesEssai l.666) :
commentaire (Note : ajout ou remplacement, non vérifié), un choix, une date, vider un choix (Blank dans Patch, non vérifié), conflit (Anand modifie 560 pendant la saisie),
retour aux valeurs sauvegardées. Ajout : une fiche CHJ/A/08/09/EXTINnn inscrite dans IncFichesEssai avant l'essai ; changement d'étage essayé sur elle seule ; retrait par Anand
dans SharePoint (« Disparu » la compterait dans « à vérifier »). Non désigné : second compte. Double clic : une seule fiche. **Question Anand** : ce retrait manuel ?

**Q8 Écran.** Scr_IncEtage pèse 288 points recalculés (118 contrôles ; 287 au compte rendu B l.15) : 12 points de marge, le formulaire n'y tient pas. Écran à part
`Scr_IncFiche` (modification et ajout), comme Scr_ProjMaj (300 points recalculés) pour Projets. Estimation B : socle 151 points (en-tête, rail, message, recherche,
chargement de Scr_IncEtage) + corps 70 à 90 (14 étiquettes et champs, tableau avant/après en galerie 6 + 5 par contrôle du modèle, boutons) = 220 à 240, à compter par script.
Ni Form ni SubmitForm : aucun dans les 36 écrans (grep), Patch comme partout. Navigate avec {mode, Id, retour}. Impression : rien ; la tournée relit colIncExt (Scr_IncTournee l.6).

## 3. Risques
- [critique] · écraser une modification faite ailleurs · colIncExt relue au plus toutes les 10 min, plus le temps de saisie (IncOuvrir l.695, LocRelireMinutes l.563) · relire et comparer Modifié avant Patch (Scr_ProjMaj l.2007).
- [critique] · fiche ajoutée ou déplacée invisible · l'étage filtre par BU (Scr_IncEtage l.5), Site vide sans BU (l.693) · BU obligatoire, tirée de colIncBU, contrôlée avant Patch.
- [majeur] · droit supposé vérifié · DataSourceInfo vrai par défaut hors Dataverse (doc Q4) · liste de désignés + IfError au Patch ; essai avec un compte lecteur ; signaler à Projets et Locaux.
- [majeur] · doublon de code à l'ajout · double clic, deux personnes ; aucune colonne indexée (COLONNES l.4), rien n'indique une unicité imposée · bouton désactivé (DECISIONS A.1), relecture `Title = code` juste avant.
- [majeur] · succès partiel tu · Patch écrit puis calcul en échec, chaînage qui continue (doc IfError) · deux messages : « écrit dans SharePoint, chiffres non recalculés : Relire » / « rien n'a été écrit ».
- [majeur] · deux copies du calcul d'une ligne · IncCharger et l'après-Patch divergent (V, X, ?, motif) · IncPreparer et IncCompter uniques, appelés par les deux.
- [mineur] · casse ou UPN différent de l'adresse affichée · doc User · `Lower` des deux côtés, UPN donnés par Anand.
- [mineur] · ligne rendue par Patch sans toutes les colonnes · leçon 10 (T23/CONSIGNE l.69), non vérifié · comparer à une relecture `ID =` lors de l'essai, sinon relire la ligne.
- [mineur] · pas de retour arrière · versions de la liste non vérifiées · Question Anand (Q5).

## 4. Planches P6 (8)
1. Fiche d'un extincteur (Scr_IncEtage) : désigné, « Modifier la fiche » ; non désigné, identique à P5 (état lu).
2. Volet d'un local sans fiche : « Ajouter un extincteur » (état vide), code proposé avec sa règle écrite.
3. Scr_IncFiche, modification, état saisi : valeur lue et nouvelle valeur, champs changés marqués, avertissement « Ok mais expiré ».
4. Scr_IncFiche, ajout, état erreur : code déjà pris, BU absente, date illisible (« le 31/02/2027 n'existe pas »).
5. Confirmation avant écriture : tableau champ, avant, après ; « fiche lue le … à … ».
6. Conflit : « modifiée par X le … pendant votre saisie : rien n'a été écrit », valeurs relues.
7. Refus SharePoint (droits) ou panne : « rien n'a été écrit », détail, à qui s'adresser.
8. Changement d'étage : code actuel et proposé, BU nouvelle, avertissement code et local ; retour à l'étage, « modifiée le … par … », chiffres recalculés.
