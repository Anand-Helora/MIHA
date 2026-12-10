# T22 — Remarques du persona ASM (assistant manager) : « qu'est-ce qui vous dérange ? »

Je suis l'assistant(e) du directeur de Département. Je prépare les réunions : retrouver un projet, vérifier une date, sortir le
classeur, retrouver un justificatif, recopier des chiffres dans une note. J'ai lu `JOURNAL.md`, regardé les captures C01 à C16
et relu mes scénarios (`S_ASM.md`).

Je ne compte pas les deux défauts déjà corrigés par l'arbitre : le clic sur une ligne d'hôpital, et l'erreur « Char » montrée
par C06. Je ne vois aucun effet restant de ces deux défauts sur les captures suivantes.

---

## 1. Mes scénarios : joués ou non

| # | Scénario | Joué ? | Captures | Ce qu'on peut en dire |
|---|---|---|---|---|
| 1 | Retrouver un projet par son numéro | en partie | C16, C15 | Une seule saisie, « 000151 », a été essayée. Réponse : « Rien trouvé pour « 000151 » dans les services ». La recherche est celle des Locaux. Les variantes « 208 », « 0208 », « 000 208 » et le numéro inexistant n'ont pas été essayées : inutile tant que la recherche ignore les projets. |
| 2 | Retrouver par N° FM ou bout de nom | non | C15 | « CHN reva » trouve un service de Locaux (« SP revalidation »). Le FM partagé, « scanner », « pedia » et les fautes de frappe n'ont pas été essayés. |
| 3 | Parcourir les projets de Kennedy, copier des chiffres | en partie | C04, C09, C02 | La vue projet et son compteur sont vus sur TEST seulement (« 3 / 26 », puis « 1 / 26 » avec « précédent » grisé). Non joués : Kennedy, la copie d'un N° FM, 25 / 25, le retour à la liste et la comparaison avec l'atlas. L'atlas (C02) affiche les montants en euros entiers, comme le pilotage : bien. |
| 4 | Vérifier une date | en partie | C12, C01 | Seul le planning de Jolimont a été vu, avec les dates de TEST (incohérentes). Non joués : 000081, 000210, l'onglet « Dates et suivi » et la recherche du suivi « plus ancien ». Le sous-titre a changé : « suivi budgétaire au 08/12/2026 · 70/119 suivis ». |
| 5 | Filtre oublié | en partie | C12, C13, C15 | Le filtre Jolimont suit du pilotage au planning et à la file. Il se voit dans le fil d'Ariane, la case « Hôpital » et les comptes (« Toutes 26 »). Non joués : le filtre de phase, la bulle de l'atlas, « Aller à » vers un projet caché par le filtre, la remise à zéro. |
| 6 | Chiffres pour la note de réunion | en partie | C01, C03, C13 | Points A 3, B 10, C 3, D 13. Jolimont marqué « B 5 » au pilotage, « Écarts 6 » dans la file. Pas d'onglet D dans la file. Le montant exact au survol et au clavier ne peut pas être jugé sur des captures. |
| 7 | Lancer l'export | non | C01, C12, C13 | Le bouton « Exporter le classeur · bientôt » est au pilotage, absent du planning et de la file. Le panneau qu'il ouvre n'a pas été capturé. |
| 8 | Chercher un justificatif | en partie | C04, C05, C09 | Onglet « Justificatifs 0 » et bouton « Déposer un justificatif » visibles. Texte « Le dépôt de fichiers depuis MIHA n'est pas encore disponible » (C05). « sans justificatif » sur la ligne du journal (C09). Le contenu de l'onglet et l'écran de dépôt n'ont pas été capturés. |
| 9 | Clavier seul, thème clair | en partie | C14, C15, C10 | Thème clair vu sur les Paramètres et le pilotage : lisible. Le clavier n'a pas été essayé dans les vues que j'utilise. Seul constat clavier : l'ordre de tabulation de la mise à jour (C10, Tab depuis Motif remonte au Budget). |
| 10 | Mauvais clics et retour arrière | en partie | C14, C16, C13 | Paramètres ouverts (C14). L'aide de recherche cache la barre des vues (C16). L'onglet actif de la file est vide (C13). Non joués : double clic, retour avec onglet et défilement, chevron de l'en-tête, « Relire » avec un projet ouvert. |
| 11 | Fausse manœuvre sur « Mettre à jour » (TEST) | en partie | C04 à C11, C15 | Saisie vide, fausse, juste, puis enregistrée sur TEST. Quitter sans enregistrer (Annuler, Revenir, fil, rail) n'a pas été capturé. Le projet TEST est compté dans tous les totaux. |
| 12 | Relire juste avant la réunion | non | C01, C04 | Seule constatation : l'heure « Liste lue le » passe de 03:06 (C01) à 03:25 (C04). Le journal note 20 à 60 s d'attente après « Relire » dans l'aperçu Studio. |

---

## 2. Ce qui me dérange

### R1. « Aller à » ne trouve pas les projets

- **Écran** : en-tête de tous les écrans du module Projets.
- **Ce que je vois** :
  - C16 : je tape « 000151 », un projet qui est pourtant affiché juste en dessous dans la liste de Jolimont. Réponse : « Rien
    trouvé pour « 000151 » dans les services. Pour chercher aussi dans les noms de locaux, commencez par le site : CHN chambre. »
  - C15 : « CHN reva » donne un service de Locaux.
  - L'indice du champ reste « Aller à : A +1, CHN reva, CHJ/A/N00/013 », même dans les Projets.
  - En C16, l'aide « Entrée : chercher … dans les services de tous les sites » recouvre « Planning » et « File de travail ».
- **Pourquoi ça me gêne** : c'est mon premier geste. On me dit « le 151 » ou on me donne un N° FM, et je n'ai aucun moyen d'y
  aller directement. Je dois deviner l'hôpital, l'ouvrir, puis chercher dans une liste de 25 lignes. À 10 minutes d'une réunion,
  c'est là que je perds le plus de temps. En plus, la réponse me parle de services et de locaux, ce qui me fait croire que je
  me suis trompé de module.
- **Gravité** : bloquant (pour mon rôle).
- **Proposition** :
  - Dans le module Projets, « Aller à » cherche d'abord les projets :
    - n° avec ou sans les zéros (« 151 » = « 000151 ») ;
    - N° FM sans tenir compte de « / », « - » et des espaces ;
    - intitulé sans tenir compte des accents ni des majuscules.
  - Résultats en liste « n° · intitulé · hôpital · phase », sans ouvrir le premier en silence quand il y en a plusieurs.
  - Entrée ouvre la vue projet, avec l'hôpital marqué.
  - Les locaux viennent ensuite, dans une section à part.
  - Indice du champ dans ce module : « Aller à : n° de projet, N° FM, intitulé ».
  - L'aide s'affiche sous le champ, sans couvrir la barre des vues.

### R2. Le classeur ne sort pas, et rien ne le remplace

- **Écran** : pilotage (bouton « Exporter le classeur · bientôt ») ; planning et file (pas de bouton).
- **Ce que je vois** : C01, le bouton dit « bientôt ». C12 et C13, aucun bouton d'export. Le panneau qui s'ouvre au clic n'a pas
  été capturé : je ne peux pas juger son texte.
- **Pourquoi ça me gêne** : « lancer l'export » fait partie de ma fonction. Le jour de la réunion, il me faut un document à
  joindre ou à projeter. « Bientôt » sans solution de rechange me renvoie aux captures d'écran à la main, avec le risque de
  recopier des chiffres faux.
- **Gravité** : bloquant (pour ma tâche d'export ; je sais que c'est prévu).
- **Proposition** : en attendant le classeur, mettre sur chaque vue (pilotage, planning, file) un bouton « Imprimer cette vue »
  qui imprime l'écran affiché en thème clair (fonction d'impression de Power Apps, à vérifier par l'équipe). Ce bouton écrit
  au pied la date du suivi et l'heure de lecture. Dans le panneau « bientôt », dire où se trouve le dernier classeur diffusé
  (lien vers le dossier) et à qui le demander.

### R3. Le projet d'essai est compté dans les totaux

- **Écran** : pilotage, planning.
- **Ce que je vois** :
  - Pilotage (C04, C09, C15) :
    - « Toutes 120 », « Faisabilité 27 » ;
    - Bassin Est 59, Jolimont 26 ;
    - Total HELORA 120, puis « 38,63 M€ 58/120 » après la saisie de TEST.
  - TEST arrive en tête de la Faisabilité de Jolimont avec 150 000 € (C15, C16).
  - Au planning de Jolimont, TEST est le seul projet de « Fin d'ici au 31/12 » (C12).
  - Rien, dans les totaux, ne dit qu'un projet d'essai y est compté.
- **Pourquoi ça me gêne** : si je prépare une note pendant un essai, j'écris « 120 projets » et « 38,63 M€ ». Le n° « TEST »
  et l'intitulé « à supprimer » se voient dans la liste de Jolimont, mais pas dans le total que je recopie.
- **Gravité** : gênant (le projet sera supprimé, mais le cas se reproduira à chaque essai).
- **Proposition** :
  - Une marque « projet d'essai » sur la ligne de la liste, comme « Donnée fictive » pour le journal. Un projet marqué est
    exclu de tous les totaux et comptes, et affiché avec un badge FICTIF quand on l'ouvre.
  - À défaut : un pied « dont 1 projet d'essai » sous le total tant qu'il existe.

### R4. Une fin avant le début est acceptée, puis affichée comme une date normale

- **Écran** : mise à jour, puis planning.
- **Ce que je vois** :
  - C11 : Début 01/01/2027 et Fin 31/12/2026 donnent « Prêt à enregistrer ».
  - C12 : TEST est rangé « Fin d'ici au 31/12/2026 », sans alerte.
  - La liste du planning montre la fin, pas le début.
- **Pourquoi ça me gêne** : quand on me demande « ça se termine quand ? », je lis la colonne « Fin du projet » et je réponds
  « le 31/12 ». Rien ne me montre que le projet n'aura même pas commencé.
- **Gravité** : gênant.
- **Proposition** :
  - Refuser à l'enregistrement : « La fin (31/12/2026) est avant le début (01/01/2027). »
  - Pour les dates déjà dans la liste : un repère « dates incohérentes » au planning et dans « Dates et suivi », comme
    « Fin dépassée », et les compter dans « C · Donnée à vérifier ».

### R5. Un groupe du planning annonce un projet que je ne vois pas

- **Écran** : planning, Jolimont.
- **Ce que je vois** : C12, l'en-tête « Fin en T2 2024 · 1 projet », sans aucune ligne dessous. Le bandeau n'a pas de case
  « Fin dépassée ». Je ne peux pas savoir, d'après la capture, de quel projet il s'agit ni s'il est en cours ou clôturé
  (l'arbitre le note « à vérifier »).
- **Pourquoi ça me gêne** : un « 1 projet » que je ne trouve pas, c'est exactement la question qu'on me posera en réunion. Et
  une fin en 2024 sur un projet en cours devrait être une fin dépassée, pas un groupe ordinaire.
- **Gravité** : gênant.
- **Proposition** :
  - Un en-tête de groupe montre toujours ses lignes.
  - Si le projet est hors de l'horizon affiché : « 1 projet hors de la période affichée : 000xxx · Afficher ».
  - Un projet en cours dont la fin est passée va toujours dans « Fin dépassée ».

### R6. Le même sujet porte des nombres différents selon l'écran

- **Écran** : pilotage et file de travail.
- **Ce que je vois** :
  - Jolimont est marqué « B 5 » au pilotage (C01, C03), mais l'onglet de la file affiche « Écarts 6 » pour Jolimont (C13).
  - Sur le panneau Total HELORA (C01), deux « 12 » pour deux choses différentes : « 12 projets, budget 9,24 M€ » (écart net)
    et « Estimations sans budget comparable : 12 ».
  - Le point D (13, et « D 4 » à Jolimont) n'a pas d'onglet dans la file (C13), alors que A et C en ont un.
- **Pourquoi ça me gêne** : je recopie un nombre dans une note. Si le directeur ouvre l'autre écran et voit 6 au lieu de 5, c'est
  à moi qu'on demande pourquoi. La file explique peut-être la différence dans sa ligne de définition, mais l'onglet « Écarts »
  n'était pas ouvert sur la capture : je ne peux pas le vérifier.
- **Gravité** : gênant.
- **Proposition** :
  - Écrire la différence là où on la voit : onglet « Écarts 6 · dont B 5 ».
  - Écrire les deux « 12 » avec leur sujet : « 12 projets comparés », « 12 estimations sans budget ».
  - Ajouter un onglet « D · Sans aucun montant », ou rendre le repère « D 4 » cliquable vers la liste du point D.

### R7. Quelle date mettre en bas de ma note ?

- **Écran** : sous-titre des quatre vues.
- **Ce que je vois** :
  - C01 : « suivi budgétaire au 08/12/2026 · 70/119 suivis ».
  - Après une saisie (C09, C12, C13) : « … · mise à jour dans MIHA le 10/12/2026 », et à droite « Liste lue le 10/12/2026 à
    03:25 ». Trois dates.
  - La maquette disait « 69 projets au 08/12, plus ancien pour 1 ». La phrase actuelle met une seule date pour les 70. Or,
    d'après les données de T17, 000110 est suivi au 07/12/2026.
  - Si le détail est dans une info-bulle, la capture ne le montre pas.
- **Pourquoi ça me gêne** : j'écris « chiffres au 08/12/2026 pour 70 projets », et c'est faux pour l'un d'eux. Et je ne sais pas
  laquelle des trois dates est « la » date des chiffres.
- **Gravité** : gênant.
- **Proposition** :
  - Écrire « suivi budgétaire au 08/12/2026 (1 au 07/12) · 70/119 suivis », ou « dernier suivi le 08/12/2026 ».
  - À l'endroit où l'on copie les chiffres (le futur classeur, ou l'impression de R2), une seule ligne : « Chiffres du suivi
    budgétaire au …, liste lue le … à … ».

### R8. L'onglet actif « File de travail » est vide dans la barre des vues

- **Écran** : file de travail.
- **Ce que je vois** : C13, la barre montre « Pilotage | Atlas | Planning | (vide) ». Le libellé de l'onglet actif est invisible.
  Au planning (C12), l'onglet actif « Planning » est bien lisible.
- **Pourquoi ça me gêne** : projeté en réunion, ça fait appli cassée. Et c'est sur la barre des vues que je regarde où je suis.
- **Gravité** : gênant.
- **Proposition** : donner à l'onglet actif « File de travail » la même couleur de texte que « Planning » actif. Vérifier les
  quatre onglets actifs, dans les deux thèmes.

### R9. « Déposer un justificatif » est un bouton actif, et je ne trouve aucun chemin vers les justificatifs

- **Écran** : vue projet ; mise à jour.
- **Ce que je vois** :
  - C04 et C09 : à côté de « Mettre à jour », le bouton « Déposer un justificatif » a le même poids.
  - C05 : « Le dépôt de fichiers depuis MIHA n'est pas encore disponible : aucun fichier n'est joint. »
  - C09 : la ligne du journal dit « sans justificatif ».
  - Le contenu de l'onglet « Justificatifs » n'a pas été capturé : je ne sais pas s'il propose un lien vers le dossier.
- **Pourquoi ça me gêne** : quand on me demande « l'avenant du 208 », je cherche un lien vers le dossier du projet. Un bouton
  qui mène à « pas encore disponible » me fait perdre un clic et ne m'aide pas.
- **Gravité** : gênant.
- **Proposition** :
  - Tant que le dépôt n'existe pas, remplacer le bouton par « Ouvrir le dossier des justificatifs ». Il mène au dossier
    « Exports MIHA › Justificatifs » du projet (ou au dossier général s'il n'y en a pas encore).
  - Sinon, le marquer « bientôt », comme l'export.

### R10. Toute personne qui peut modifier le site peut aussi modifier les projets et les réglages

- **Écran** : vue projet, mise à jour, Paramètres.
- **Ce que je vois** :
  - C05, « Qui écrit » : « Les groupes SharePoint ne sont pas encore créés : ces droits sont aujourd'hui ceux du site
    masterplan. »
  - C14 : « Toute personne qui peut modifier le site peut donc modifier ces réglages », avec un bouton « Modifier » sur chaque
    seuil.
  - C04 et C09 : « Mettre à jour » est le bouton plein, le plus visible de la vue projet.
  - Je ne connais pas les droits de mon compte : je ne peux pas dire si je verrais ces boutons.
- **Pourquoi ça me gêne** : je dépose souvent des documents sur le site masterplan, donc j'y ai peut-être le droit d'écrire. Dans
  ce cas, un clic distrait sur l'icône des réglages, à côté de l'export, et je peux changer le seuil du point A pour tout le
  monde. Ou ouvrir « Mettre à jour » sur un vrai projet.
- **Gravité** : gênant (bloquant si les assistants ont les droits du site au moment de l'ouverture).
- **Proposition** :
  - Créer les groupes avant d'ouvrir le module (tâche déjà notée pour Anand).
  - Pour un compte qui n'est pas encodeur, « Mettre à jour » n'apparaît pas.
  - Dans les Paramètres, « Modifier » demande une confirmation : « Ce réglage change les chiffres de tout le monde. »

### R11. Attentes longues (à confirmer dans l'appli publiée)

- **Écran** : après « Relire », après « Enregistrer », en revenant des Paramètres.
- **Ce que je vois** : le journal note 20 à 60 s d'attente dans l'aperçu Studio. Aucune capture ne montre ce qui s'affiche
  pendant ce temps : je ne peux pas juger.
- **Pourquoi ça me gêne** : « Relire » est ce que je fais juste avant la réunion. Une minute sans savoir si ça avance, et je
  clique de nouveau ou je ferme.
- **Gravité** : gênant si c'est confirmé dans l'appli publiée ; sinon, rien.
- **Proposition** :
  - Mesurer dans l'appli publiée.
  - Pendant la lecture : « Lecture en cours… » à la place des chiffres, jamais d'anciens chiffres ni de « 0 ».
  - Ne pas relire la liste en revenant des Paramètres.

### R12. Un montant à centimes est accepté, puis affiché arrondi, journal compris

- **Écran** : mise à jour, vue projet.
- **Ce que je vois** : C08, « 1 234,56 » saisi pour l'estimation. C09, « 1 235 € » dans la vue et dans la ligne du journal
  (« non renseigné → 1 235 € »). D'après le journal de l'arbitre, la liste contient 1234.56.
- **Pourquoi ça me gêne** : la ligne du journal est ce que je recopierais pour dire « qui a changé quoi ». Elle n'affiche pas la
  valeur réellement encodée, et la comptabilité trouvera 1 234,56 €.
- **Gravité** : confort.
- **Proposition** : soit refuser les centimes à la saisie (« montants en euros entiers »), soit écrire la valeur exacte dans la
  ligne du journal.

### R13. Les repères « B 5 · D 4 » disparaissent quand un projet est ouvert

- **Écran** : pilotage, tableau des hôpitaux.
- **Ce que je vois** : C03, « Jolimont B 5 · D 4 ». C04 et C09, la même ligne devient « Jolimont · projet ouvert », sans repère.
  Les autres hôpitaux gardent les leurs.
- **Pourquoi ça me gêne** : en réunion, on passe d'un projet à l'autre en parlant de l'hôpital. Le repère de l'hôpital dont on
  parle est justement celui qui disparaît.
- **Gravité** : confort.
- **Proposition** : garder les repères et mettre « projet ouvert » sur la ligne du dessous (à la place de « CHJ · La
  Louvière »), ou le dire seulement par la barre verticale de sélection.

### R14. « N° FM non renseigné » suivi de « provisoire »

- **Écran** : vue projet, mise à jour.
- **Ce que je vois** : C04 et C09, « N° FM non renseigné » avec un cadre « provisoire ». C05, « N° FM non renseigné
  (provisoire) ».
- **Pourquoi ça me gêne** : un numéro absent ne peut pas être provisoire. Quand je recopie le FM dans un courriel, je ne sais pas
  s'il y a un numéro à demander ou un numéro à attendre.
- **Gravité** : confort.
- **Proposition** : écrire « N° FM non renseigné » seul quand le champ est vide. Garder « provisoire » pour « XX/XXXXXXX » (comme
  la file : « FM provisoire »).

---

## 3. Ce qui va dans le bon sens (vu sur les captures)

- Le filtre d'hôpital suit d'un écran à l'autre et se voit : fil « Planning ⊢ Jolimont », case « Hôpital Jolimont », comptes
  « Toutes 26 » (C12, C13).
- Après l'enregistrement, un message vert dit ce qui est fait et à quelle heure (C09).
- « précédent » est grisé en « 1 / 26 » (C09).
- Les montants de l'atlas sont en euros entiers, comme au pilotage (C02).
- Le thème clair est lisible (C14, C15).
- Les Paramètres ont un retour « ← Projets » bien visible (C14).

---

## Mes 3 priorités

1. **« Aller à » trouve les projets** (R1) : par n° avec ou sans zéros, par N° FM, par intitulé. Résultats avec l'hôpital, sans
   ouvrir le premier en silence. Sans cela, je ne peux pas faire mon travail dans le module.
2. **Une façon de sortir les chiffres pour la réunion dès maintenant** (R2) : imprimer la vue affichée, avec la date du suivi
   et l'heure de lecture, en attendant le classeur.
3. **Des chiffres et des dates que je peux recopier sans risque** (R3, R4, R6, R7) :
   - projet d'essai hors des totaux ;
   - fin avant début refusée ;
   - même nombre et même nom d'un écran à l'autre ;
   - une seule date des chiffres, juste.
