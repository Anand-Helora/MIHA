# INC TR5 — Arbitrage : extincteurs modifiables et ajoutables (13/12/2026, 21 h)

Sources : demande d'Anand (19 h 29) et réponses (19 h 55, CONSIGNE.md) ; avis T1_A_terrain.md, T1_B_donnees.md, T1_C_ux.md ;
RELEVE_CODES.md (codes et numérotation vérifiés sur les 296 fiches). Ce qui suit vaut pour la maquette P6 ; le code attend la validation
d'Anand et ses réponses aux questions (fin du fichier). Les trois tables sont d'accord sur les décisions 1, 2, 5, 6, 8, 9, 10, 11.

## Décisions
1. **Écran à part `Scr_IncFiche`** (modification et ajout). Scr_IncEtage pèse 288 points sur 300 et le volet fait 578 px de haut
   pour 576 px de champs (B, C). Le volet de l'étage ne gagne que deux boutons (+2 points).
2. **Entrées.** « Modifier la fiche » sur la rangée d'actions de la fiche d'un extincteur, à gauche de « Consulter dans SharePoint
   (hors MIHA) » ramené à 256 px. « Ajouter un extincteur » à droite du titre « Extincteurs du local · n fiches » du volet d'un local,
   y compris un local sans fiche (cas le plus fréquent : la plupart des étages de CHJ n'ont aucune fiche). Pas de bouton par ligne de la liste.
   Personne non désignée : rien de plus qu'aujourd'hui, aucun bouton grisé ; seul le bandeau change.
3. **Formulaire** en rangées de deux à même hauteur (l'ordre du clavier suit un Z, documentation Microsoft citée par C), à gauche
   (X 72 à 872) : Étage | Local ; Code ; Type | Sous-catégorie ; Statut encodé | Expiré ; État physique | Benor ; Cartouche | Date du
   dernier contrôle ; Date d'installation | Date de péremption ; Commentaire. L'identité vient d'abord : elle sert aussi à vérifier qu'on
   reporte la bonne ligne (A). À droite (X 904, 446 px) : « Ce qui changera · n », puis « À relire », puis les boutons.
4. **Choix** : boutons côte à côte avec les seules valeurs de la colonne SharePoint (statut avec V, X, ?) ; rien de sélectionné =
   « non renseigné » ; « Effacer » à côté de l'étiquette quand une valeur facultative est choisie. Étage : liste des étages du site (BU).
   Local : locaux HEL-ISE de l'étage choisi. Code, dates, commentaire : champs de texte. Bord des champs : Encre2 en thème clair
   (Bouton = 2,65:1, sous 3:1, C).
5. **Ajout : rien n'est choisi à la place de la personne.** Étage, local et code pré-remplis ; tout le reste vide. Obligatoires : étage,
   local, code, type, statut (statut : question 4). L'écriture passe toutes les colonnes explicitement (vide = vide) : `Defaults` reprendrait
   les valeurs par défaut des colonnes Choice, non relevées (A, C) ; elles seront relevées en lecture avant le code.
6. **Code proposé** (dans le champ, modifiable, raison écrite dessous) : `Site/Bloc/Étage/Local/EXTINnn` ; bloc écrit comme dans les
   codes existants du même bloc (Ad.G, Ch, Cu, Ec), sinon comme la BU, avec « graphie à confirmer » ; étage N0x -> 0x, S-x -> -x ; local
   au nombre de chiffres des codes de l'étage (3 à A/N00, sinon 2) ; **numéro = plus grand numéro du local + 1, EXTIN01 dans un local sans fiche** (réponse d'Anand, 13/12/2026 20 h 46 ; avant : de l'étage) (pratique de 56
   étages sur 64 ; « suivant du local » donnerait des numéros déjà portés : question 2) ; « Numéros pris à l'étage » affiché.
   Bloquant : forme du code fausse, code déjà pris (relu dans la liste juste avant d'écrire) ; date impossible, selon le format retenu (question 3).
7. **Changer d'étage ou de local** : la BU suit l'étage (jamais saisie) ; le code n'est pas réécrit en silence : avertissement « le code
   ne dit plus l'étage ou le local » et « Reprendre le code proposé » (un clic) ; dans le même étage, le code proposé garde le numéro et ne change
   que le local (CHJ/A/08/11/EXTIN01, question 13). Les 2 fiches Ch codées -1 à BU N03 : avertissement à
   l'ouverture, rien n'est corrigé (question 7).
8. **Avertir sans corriger**, sous « À relire » (jamais « à vérifier ») : Ok avec expiré, coup, percuté ou illisible ; Nok sans motif
   visible ; code qui ne dit plus l'étage ou le local ; local absent de HEL-ISE. Erreurs : triangle et texte Encre semi-gras, pas
   d'orange (couleur du disparu).
9. **Enregistrer en deux temps**, comme les locaux (Scr_Relire) : « Relire · n changements » fige la saisie et montre Champ / Avant /
   Après ; « Écrire n changements » (ajout : « Ajouter CHJ/A/08/01/EXTIN04 ») ou « Revenir à la saisie ». Juste avant d'écrire : relire la
   fiche par son ID et comparer « Modifié » ; s'il a changé, rien n'est écrit, saisies gardées, Avant relu (modèle Scr_ProjMaj). Seuls les
   champs changés sont écrits ; photos et équipement patrimonial jamais touchés. Bouton inactif et « Écriture… » pendant l'écriture.
   Chaque étape sous IfError ; refus de SharePoint (droits, réseau) : « Rien n'a été écrit », détail, saisies gardées.
10. **Après l'écriture** : retour à l'étage, fiche ouverte, message « CHJ/A/08/09/EXTIN02 modifiée dans MIHA : 3 changements écrits le
    13/12/2026 à 21 h 05 » ; chiffres de l'étage, de la coupe, du pôle et de l'accueil refaits en mémoire, **sans relire HEL-ISE**
    (15 s par retour, A) ; « modifiée dans MIHA » seulement dans ce message (la liste ne garde pas par où l'on écrit) ; sur la fiche :
    « créée le …, modifiée le … par … » (colonne Modifié par ajoutée à la lecture ; non relevée fiche par fiche, montrée ‹ Modifié par › en P6).
11. **Personnes désignées** : comparaison de `Lower(User().Email)` (UPN, documentation Microsoft) à une liste. `DataSourceInfo` n'est pas
    employé : il répond « vrai » quand il ne sait pas, et ne vérifie les droits qu'avec Dataverse (A, B). Le vrai verrou reste le droit
    d'écrire dans la liste SharePoint : un désigné sans droit est refusé à l'écriture (décision 9). Liste tenue dans une formule nommée
    `IncDesignes` (aucune modification SharePoint) sauf choix contraire d'Anand (question 1).
12. **Bandeaux** (Size 9, 244 px) : désigné « Compte désigné : modification et ajout » (contrôle P6, défaut 11) ; autres « Lecture seule : modification réservée ».
    Menu : « Extincteurs : consultation, modification par les personnes désignées ». Feuille de tournée : « lecture seule » retiré.
    Plans, hydrants, détection : inchangés.
13. **Pas de « fiche suivante »** tant qu'Anand ne la demande pas (C) ; posée en question 11 (A).
14. **Essais** : aucune écriture sans l'accord d'Anand. Seulement la fiche d'essai CHJ/A/08/09/EXTIN03 (ID 560), valeurs sauvegardées puis
    restaurées, et une fiche ajoutée dont le code est d'abord inscrit dans `IncFichesEssai`, retirée par Anand dans SharePoint.
15. **Avant d'ajouter** : le volet rappelle les fiches du local et les disparus de l'étage ; « Si c'est l'un d'eux, sa fiche existe déjà :
    « Modifier la fiche » » (risque de doublon relevé par A ; aucune pratique imposée au SIPP). Ajout relu avant écriture (P6_FicheAjoutRelire).

Après le contrôle P6 (CONTROLE_P6.md) : 27 défauts, tous traités dans gen_inc6.py ; 12 planches.

## Questions pour Anand
1. Qui sont les personnes désignées (noms et adresses Helora) ? Liste dans l'appli (changer = modifier l'appli) ou dans « MIHA - Paramètres »
   (changer sans republier) ? Faut-il aussi réserver à ces personnes le droit d'écrire dans la liste SharePoint ?
2. Numéro EXTIN : vous avez répondu « suivant du local » (19 h 55) ; les fiches sont numérotées par **étage** (56 étages sur 64). Lequel ?
3. Format des dates : jour complet (jj/mm/aaaa), mois et année, ou année seule ? « Faite le » de la feuille de tournée va-t-il dans « Date
   dernier contrôle » ?
4. Type et statut obligatoires à l'ajout ?
5. Un extincteur retiré passé « Disparu » reste « à vérifier » pour toujours : comment le distinguer ? Un appareil remplacé : même fiche
   modifiée, ou nouvelle fiche et l'ancienne « Disparu » ?
6. Le code est-il écrit sur l'appareil (alors un extincteur déplacé garde son code) ?
7. Les 2 fiches Ch codées « -1 » avec une BU N03 : lequel est juste ?
8. L'historique des versions est-il actif sur la liste (pour revenir en arrière dans SharePoint) ?
9. Accord pour les essais (ID 560, fiche d'essai d'ajout que tu supprimeras) ; l'ID 560 est-il un vrai appareil disparu ?
10. Ajout à CHJ seulement, ou sur tout site ?
11. Pour reporter une tournée : un bouton « Écrire et passer à la fiche suivante » ? (décision 13)
12. Code des étages N01b et N02b du bloc N (26 et 33 locaux, aucune fiche) ?
13. Changer de local dans le même étage : garder le numéro (CHJ/A/08/11/EXTIN01) ?

Bloquent le code : 1, 2, 3. Bloque les essais : 9. (L'ancienne question 11, nom de qui a modifié, est tranchée par la décision 10.)

## Réponses d'Anand (13/12/2026, 20 h 46)
- Question 1 : désignés = Anand, le SIPP et la maintenance (adresses, lieu de la liste et droit SharePoint : encore ouverts).
- Question 2 : numéro suivant du local.
- Question 3 : dates au jour près, jj/mm/aaaa (« Faite le » : encore ouvert).
- Question 13 : tranchée par la question 2 (en changeant de local, code proposé = suivant du nouveau local).
- Question 1, suite (20 h 48) : la liste des accès sera une liste SharePoint commune avec Melina (à faire ensemble, pas encore créée) ;
  les personnes désignées doivent avoir le droit d'écrire dans Helora - Extincteurs. La plupart des fiches seront encodées par l'agent de
  maintenance depuis une appli mobile : MIHA n'est pas le seul à écrire, d'où la relecture avant écriture (décision 9) qui reste nécessaire.

## Melina-Roles, relevé du 13/12/2026 vers 20 h 55 (lecture seule, API REST)
- Liste ID 91beef32-b0bb-4818-8602-48bedc2ddb09, adresse /Lists/HELWasteRoles, 4 lignes.
- Colonnes : Titre (adresse, obligatoire) ; Role (choix obligatoire : User, Environment Manager, BIM Support, Logistics) ; Sites (texte, « * »
  = tous) ; Active (oui/non) ; Note.
- Lignes : Anand (BIM Support) sous deux adresses, @helora.be et @jolimont.be (alias de connexion Power Apps) ; Thibaut Fraiteur
  (Environment Manager) de même. Conséquence pour MIHA : User().Email peut rendre l'adresse @jolimont.be ; la liste doit porter les deux.
- Décision d'Anand (20 h 50) : renommer cette liste pour la rendre commune, ajouter une colonne Application et une colonne des droits.
  Rien n'est encore modifié.
