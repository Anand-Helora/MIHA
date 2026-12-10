# T22 — Scénarios du persona ASM (assistant manager)

Qui je suis : assistant(e) du directeur de Département. Je ne suis pas encodeur ni expert finance. J'ouvre le module Projets
quelques fois par semaine, souvent juste avant une réunion, avec peu de temps : retrouver un projet dont on me donne un bout de
nom ou un n° FM lu dans un courriel, vérifier une date, sortir le classeur pour la réunion, retrouver le justificatif qu'on me
demande. Je recopie des chiffres et des numéros dans des courriels, des ordres du jour et des diapositives. En salle de réunion,
l'écran est projeté (thème clair). Je travaille sur un portable 1366 × 768, souris ou clavier.

Ce que j'ai lu avant : les maquettes v2 de A (pilotage, vue projet, justificatifs, export) et de B (planning, atlas, file de
travail), sur les données réelles (119 projets en cours).

Consignes pour l'arbitre qui exécute : je n'écris rien dans les projets réels. La seule écriture possible est au scénario 11,
et seulement sur le projet de test « TEST MIHA – essai de nuit, à supprimer » ; même là, mon but est de **ne pas** enregistrer.
Au scénario 10, j'ouvre les Paramètres par erreur : ne rien y modifier. Capture à chaque étape numérotée
(`ASM_<n>_<étape>.png`).

---

## 1. Retrouver un projet par son numéro (on me dicte « le 208 »)

**But** : le directeur me dit au téléphone « ouvre-moi le 208 ». Je veux y arriver en une saisie, sans savoir qu'il faut six
chiffres.

**Étapes**
1. Ouvrir le module Projets (rail, icône Projets). J'arrive sur « Pilotage par hôpital ».
2. Cliquer dans « Aller à » (en haut à droite), taper `208`, Entrée.
3. Effacer, taper `000208`, Entrée.
4. Effacer, taper `0208`, puis `000 208` (avec une espace), Entrée à chaque fois.
5. Effacer, taper `000999` (numéro qui n'existe pas), Entrée.
6. Taper `000208` et, au lieu d'Entrée, cliquer la suggestion si une liste apparaît.

**Ce que j'attends**
- `208`, `0208`, `000208` et `000 208` ouvrent tous le projet 000208 « Extension urgences - EXECUTION (tetris) », Kennedy, dans
  la vue projet du pilotage, avec Kennedy marqué dans le tableau de gauche.
- Avant d'ouvrir, une suggestion lisible : n°, intitulé, hôpital, phase.
- `000999` : un message clair (« aucun projet 000999 »), pas un écran vide, pas un résultat de l'onglet Locaux.

**Ça me dérange si**
- il faut taper exactement six chiffres pour que ça marche ;
- Entrée ne fait rien, ou m'envoie dans un autre module (Locaux, fiche d'un local) parce que l'indice du champ parle de
  « A +1, CHN reva, CHJ/A/N00/… » ;
- le numéro inexistant ne donne aucun retour.

---

## 2. Retrouver un projet avec un bout de nom ou un N° FM recopié d'un courriel

**But** : on me donne rarement le n° du projet. J'ai un N° FM dans la signature d'un bon de commande, ou un mot (« le scanner »,
« les lave-endoscopes »). Je veux tomber sur le bon projet, et voir quand il y en a plusieurs.

**Étapes** (dans « Aller à », Entrée après chaque saisie, puis noter ce qui s'ouvre)
1. `24/3001202` (ce N° FM est porté par deux projets : 000021 « URGENCES Rénovation » et 000139 « URGENCES ABORDS/PARKINGS »,
   tous deux à Jolimont).
2. `24-3001202`, puis `243001202` (le même FM écrit comme on le recopie à la main).
3. `2024-225-011` (FM du 000081, au format différent des autres).
4. `scanner` (une dizaine de projets, sur sept hôpitaux : 000065, 000081, 000093, 000115, 000153 « CT SCAN 2027 », 000160,
   000168, 000181, 000250, 000251).
5. `lave endoscope` (sans trait d'union ; deux projets : 000033 Jolimont et 000103 Constantinople).
6. `pedia` (sans accent ; 000138 « Phase suppl : agrandissement urgences Pédia »).
7. `Kenedy` (faute de frappe), puis `Mons` (ville de Kennedy et de Constantinople), puis `CHM` (préfixe que l'on voit dans les
   intitulés de Constantinople).

**Ce que j'attends**
- Quand plusieurs projets correspondent : une liste de choix (n°, intitulé, hôpital, phase), jamais l'ouverture silencieuse du
  premier trouvé.
- Le FM partagé par 000021 et 000139 montre les deux.
- Majuscules, accents, traits d'union et espaces n'empêchent pas de trouver.
- Un nom d'hôpital ou une ville me mène au pilotage filtré sur cet hôpital (ou me propose Kennedy et Constantinople pour Mons).

**Ça me dérange si**
- le premier résultat s'ouvre sans me dire qu'il y en avait d'autres (je prépare la réunion sur le mauvais projet) ;
- `pedia` ne trouve rien à cause de l'accent, ou `24-3001202` ne trouve rien à cause du tiret ;
- la liste de choix ne dit pas l'hôpital (dix « scanner » impossibles à distinguer) ;
- « Aller à » ne connaît pas du tout les projets (seulement les locaux).

---

## 3. Préparer la réunion de Kennedy : parcourir ses projets un par un et noter des chiffres

**But** : jeudi, réunion de suivi à Kennedy. Je veux passer les 25 projets en revue, noter pour quelques-uns la phase, le budget,
l'engagé, la fin, et les recopier dans l'ordre du jour.

**Étapes**
1. Pilotage, cliquer la ligne « Kennedy » du tableau. La liste des 25 projets s'affiche à droite.
2. Cliquer le premier projet (000216 « Isolateurs médecine nucléaire… »). La vue projet s'ouvre : « 1 / 25 ».
3. Cliquer « suivant » (›) jusqu'à 000208. Noter le budget (4 500 250 €), l'engagé (2 237 982 €), le N° FM (202622407015).
4. Essayer de sélectionner le N° FM « 202622407015 » à la souris et de le copier (Ctrl+C), puis de le coller dans le Bloc-notes.
   Même chose avec l'intitulé et le montant « 4 500 250 € ».
5. Continuer « suivant » jusqu'à « 25 / 25 », puis cliquer encore « suivant ». Puis « précédent » sur « 1 / 25 ».
6. Cliquer « ‹ Kennedy · 25 projets » (retour à la liste).
7. Comparer avec l'atlas : vue « Atlas », bulle KEN (25 attendu), et la liste de droite de l'atlas pour Kennedy.

**Ce que j'attends**
- L'ordre de « suivant » est celui de la liste que je viens de voir (phase, puis budget décroissant).
- En 25 / 25, « suivant » est grisé ou dit clairement que c'est le dernier ; il ne repart pas en silence au premier.
- Le retour me remet sur la liste de Kennedy, à l'endroit où j'étais (pas tout en haut, pas sur Total HELORA).
- Je peux copier un n°, un FM, un intitulé, un montant.
- Le même projet porte le même montant dans le pilotage, l'atlas et la file (euros entiers d'un côté, « 4,50 M€ » de l'autre me
  ferait hésiter sur le chiffre à écrire).

**Ça me dérange si**
- je ne peux rien copier et dois tout retaper (risque d'erreur dans un N° FM à 12 chiffres) ;
- je perds ma position en revenant à la liste ;
- l'intitulé est coupé (« Isolateurs médecine nucléaire… ») sans moyen de lire la fin sans ouvrir le projet ;
- le compteur « 16 / 25 » change de sens selon l'écran d'où je viens.

---

## 4. Vérifier une date (fin d'un projet, date du suivi)

**But** : trois questions qu'on me pose souvent, auxquelles je dois répondre en une minute.
- « Le 3ème scanner de Kennedy (000081) est-il fini avant Noël ? »
- « Qu'est-ce qui se termine d'ici la fin de l'année ? »
- « Le suivi budgétaire est-il à jour pour tout le monde ? Lequel est en retard ? »

**Étapes**
1. Vue « Planning ». Lire le bandeau : « Fin d'ici au 31/12 7 ». Cliquer cette case.
2. Repérer 000081 « 3ème SCANNER - R-1 » : fin attendue 20/12/2026. Cliquer la ligne : la vue projet s'ouvre sur « Dates et
   suivi ».
3. Revenir (« ‹ Planning »). Cliquer la case « Fin dépassée 3 à vérifier ». Ouvrir 000210 : fin 30/10/2026, message « date à
   vérifier, ce n'est pas forcément un retard ».
4. Ouvrir 000021 « URGENCES Rénovation » par « Aller à » (pas de dates dans la liste) : onglet « Dates et suivi ».
5. Revenir au pilotage. Le sous-titre dit « suivi budgétaire au 08/12/2026 pour 69 projets, plus ancien pour 1, aucun pour 49 ».
   Chercher **lequel** est « plus ancien » (je sais par ailleurs que c'est 000110, Warquignies, suivi au 07/12/2026) : survol du
   sous-titre, clic dessus, file de travail.
6. File de travail, onglet « Jamais suivi » : vérifier qu'il compte 49, comme le sous-titre.

**Ce que j'attends**
- Toutes les dates au format 20/12/2026, partout pareil.
- Une date absente écrite « non renseignée », jamais une case vide ni « 01/01/1900 ».
- Je retrouve en deux clics le projet « plus ancien », et les 49 jamais suivis.
- « Fin dépassée » ne fait pas peur pour rien : je comprends que c'est une date à vérifier avec le gestionnaire de projet.

**Ça me dérange si**
- « plus ancien pour 1 » n'est cliquable nulle part et ne dit pas quel projet ;
- la case du bandeau ne filtre pas la liste, ou le filtre n'est pas visible ensuite ;
- le planning et la vue projet n'affichent pas la même date de fin ;
- je ne sais pas quelle date citer en réunion : « Liste lue le 09/12/2026 à 23:40 » ou « suivi budgétaire au 08/12/2026 ».

---

## 5. Le filtre oublié

**But** : je filtre pour une chose, je passe à autre chose, et j'oublie le filtre. Je veux que l'appli me le rappelle avant que
je recopie un chiffre faux.

**Étapes**
1. Pilotage, onglet de phase « Exécution 49 ». Cliquer Kennedy.
2. Passer à « Atlas », puis à « Planning », puis à « File de travail » par la barre des vues. À chaque écran, noter : la phase
   soulignée, le fil d'Ariane, le premier mot du sous-titre, les nombres affichés.
3. Dans l'atlas, cliquer la bulle CON (Constantinople), puis aller à « File de travail » : quel hôpital est appliqué ?
4. Revenir au pilotage. Sans retirer le filtre « Exécution », taper `000216` dans « Aller à » (projet de Kennedy en
   Faisabilité, donc caché par mon filtre).
5. Chercher comment tout remettre à zéro (Toutes les phases, Total HELORA) : compter les clics.

**Ce que j'attends**
- Sur chaque écran, le filtre en cours se voit sans chercher (phase soulignée, hôpital dans le fil et dans le sous-titre).
- Le compte affiché dit qu'il est filtré (« 13 projets en Exécution à Kennedy », pas « 119 »).
- `000216` s'ouvre quand même, avec un mot qui dit qu'il est hors du filtre, ou le filtre se retire et me le dit.
- Un seul geste pour retirer tous les filtres.

**Ça me dérange si**
- un filtre posé sur un écran s'applique en silence sur un autre ;
- `000216` ne s'ouvre pas, ou s'ouvre sans être marqué dans le tableau ;
- je dois retirer la phase, puis l'hôpital, puis le point d'attention, chacun à un endroit différent.

---

## 6. Quels chiffres recopier dans la note de réunion ?

**But** : je prépare une note d'une demi-page pour la Haute direction. Je dois recopier les bons nombres, avec les bons mots.

**Étapes**
1. Pilotage, Total HELORA (toutes phases, aucun hôpital). Noter : 119 projets en cours ; points A 3, B 10, C 2, D 13 ;
   Budget TVAC 38,48 M€ (57/119) ; Engagé 18,16 M€ ; écart net +5,74 M€.
2. Survoler « 38,48 M€ » pour lire le montant exact (38 483 768 € attendu). Faire la même chose au clavier (Tab jusqu'à la ligne)
   : le montant exact est-il lisible sans souris ?
3. Aller à « File de travail » : onglet « Écarts 12 », puis « A · Engagé > budget 3 », puis « C · Donnée à vérifier 2 ».
   Chercher un onglet pour le point D (13).
4. Revenir au pilotage, cliquer la ligne « B · Estimation revue au-delà du budget 10 » : la liste s'ouvre. Comparer avec « Écarts
   12 » de la file.
5. Cliquer « Voir la file » (sous « Estimations sans budget comparable : 12 ») : où j'arrive ?

**Ce que j'attends**
- Un même nombre porte le même nom sur tous les écrans.
- Quand deux nombres proches diffèrent (B 10 et Écarts 12), une phrase visible dit pourquoi, et lequel citer.
- Le montant exact est accessible au clavier, pas seulement au survol.
- Je retrouve la liste des 13 projets D quelque part (pilotage ou file).

**Ça me dérange si**
- « 10 » et « 12 » semblent parler de la même chose et que je dois deviner ;
- « 12 » apparaît deux fois sur le panneau pour deux choses différentes (12 projets de l'écart net et 12 estimations sans budget) ;
- le point D n'a pas de liste dans la file ;
- « ne pas les soustraire » est la seule aide et je ne sais pas quoi en faire.

---

## 7. Lancer l'export pour la réunion

**But** : la réunion est dans 30 minutes, il me faut le classeur (Excel et PDF) à joindre à l'invitation.

**Étapes**
1. Pilotage, cliquer « Exporter le classeur · bientôt ».
2. Lire le panneau. Cliquer « Actualiser ». Fermer par la croix.
3. Double-cliquer le bouton d'export (geste pressé). Puis Échap pour fermer le panneau.
4. Aller à « File de travail » ou « Planning » : chercher le bouton d'export (je suis souvent là quand on me le demande).
5. Avec le filtre Kennedy posé, rouvrir l'export : le classeur serait-il pour Kennedy seul ou pour tout le groupe ?

**Ce que j'attends**
- Tant que l'export n'existe pas : le bouton ne ressemble pas à un bouton qui marche, et le panneau me dit quoi faire à la place
  (qui contacter, où est le dernier classeur, ou comment imprimer l'écran).
- Double clic : un seul panneau, aucun export lancé deux fois.
- Échap ferme le panneau.
- Quand il existera : je sais si le classeur suit mon filtre (Kennedy) ou s'il est toujours pour tout le groupe, avec la date des
  données dedans.

**Ça me dérange si**
- je découvre « bientôt » à 30 minutes de la réunion sans solution de rechange ;
- l'export n'est que sur le pilotage et je dois changer d'écran pour le trouver ;
- l'export ne peut pas être limité à un hôpital (réunion de site) ;
- « Actualiser » ne change rien de visible et je ne sais pas s'il a fait quelque chose.

---

## 8. Chercher un justificatif

**But** : le directeur me demande « retrouve-moi l'avenant du 208 » ; ensuite, un fournisseur m'envoie un PDF que je voudrais
ranger avec le projet.

**Étapes**
1. `000208` dans « Aller à ». Onglet « Justificatifs ».
2. Lire le message (« Aucun justificatif pour ce projet. … rangé dans Exports MIHA › Justificatifs… »). Chercher un lien vers ce
   dossier SharePoint.
3. Cliquer « Déposer un justificatif ». Lire l'écran. Cliquer « Revenir au projet » : sur quel onglet je reviens ?
4. Ouvrir 000021, onglet « Journal », activer « Afficher la ligne fictive (essai) » : lire la ligne FICTIF et son « sans
   justificatif ». Désactiver.
5. Taper le nom du fichier source vu dans « Dates et suivi » (`CB_P1 7 sites_TR 2026 3.xlsx`) dans « Aller à ».

**Ce que j'attends**
- Un lien direct vers le dossier du projet dans « Exports MIHA › Justificatifs », même s'il est vide.
- « Revenir au projet » me ramène sur l'onglet que j'avais ouvert.
- La ligne fictive est clairement une ligne d'essai, que je ne citerai jamais.
- Je comprends qui peut déposer (« Tout le monde ») et ce que ça change (rien aux montants).

**Ça me dérange si**
- je ne trouve aucun chemin vers le dossier SharePoint depuis l'appli ;
- « Déposer un justificatif » est un bouton actif qui mène à un écran « pas encore disponible » ;
- je ne peux pas chercher un justificatif par son nom de fichier ;
- la ligne fictive est affichée par défaut ou ressemble à une vraie modification.

---

## 9. Clavier seul, puis thème clair pour le projecteur

**But** : en réunion, je pilote souvent au clavier (le portable est loin, la souris n'est pas là) et l'écran projeté est en thème
clair.

**Étapes**
1. Pilotage, Total HELORA, thème sombre. Ne plus toucher la souris.
2. Tab depuis le haut : noter l'ordre (Aller à, thème, barre des vues, export, Paramètres, phases, tableau, panneau).
3. Atteindre « Kennedy » dans le tableau, Entrée. Tab jusqu'à 000208 dans la liste, Entrée.
4. Tab jusqu'à « Justificatifs », Entrée ; Tab jusqu'à « suivant » (›), Entrée deux fois.
5. Maj+Tab pour revenir en arrière ; Échap pour fermer la vue projet.
6. Atteindre le bouton « Thème clair », Entrée. Vérifier que le projet ouvert reste ouvert.
7. En clair : lire l'orange (Tubize 135,2 %, Kennedy 68,8 %), les « non renseigné » en gris italique, les lettres A à D.

**Ce que j'attends**
- Un contour de focus bien visible à chaque pas, dans les deux thèmes.
- Un ordre qui suit l'écran (haut, gauche, droite), sans saut dans les éléments invisibles.
- Entrée ouvre, Échap ferme, je ne reste jamais coincé dans une liste.
- Changer de thème ne ferme ni le projet, ni le filtre.
- En clair projeté, l'orange et le gris restent lisibles.

**Ça me dérange si**
- je dois prendre la souris pour « suivant » ou pour l'onglet « Justificatifs » ;
- le focus disparaît (je ne sais plus où je suis) ;
- le changement de thème me renvoie sur Total HELORA ;
- les montants « non renseigné » deviennent illisibles en clair sur un projecteur.

---

## 10. Mauvais clics et retour arrière

**But** : je clique vite et parfois à côté. Je veux toujours pouvoir revenir là où j'étais.

**Étapes**
1. File de travail, onglet « Écarts 12 », faire défiler jusqu'à 000208 (dernière ligne visible). Double-cliquer la ligne.
   Noter ce que le second clic a touché dans la vue projet qui vient de s'ouvrir.
2. Cliquer « ‹ File de travail » (ou le retour) : suis-je sur l'onglet « Écarts », à la même hauteur ?
3. Pilotage : cliquer par erreur la ligne « C · Donnée à vérifier » au lieu de « B ». Revenir.
4. Cliquer l'en-tête « Engagé / budget › » du tableau (le chevron fait croire à un menu).
5. Cliquer l'icône Paramètres (en haut à droite) par erreur. **Ne rien modifier.** Chercher comment sortir.
6. Depuis une vue projet ouverte, cliquer « Projets » dans le fil d'Ariane, puis « Pilotage » ; puis l'icône Projets du rail.
7. Cliquer « Relire » par erreur alors qu'un projet est ouvert.

**Ce que j'attends**
- Le double clic ouvre le projet une seule fois et ne déclenche rien d'autre (ni « Mettre à jour », ni un onglet).
- Le retour garde l'onglet, le défilement et le filtre.
- Le chevron de l'en-tête fait ce qu'il promet, ou il n'est pas là.
- Les Paramètres me disent tout de suite s'ils sont en lecture seule pour moi, avec un retour évident.
- « Relire » ne ferme pas le projet ouvert.

**Ça me dérange si**
- un double clic m'emmène dans « Mettre à jour » ;
- le retour me remet sur « Budget à encoder », en haut de la liste ;
- je peux modifier un seuil dans les Paramètres sans le vouloir ;
- le fil d'Ariane et le rail mènent à des endroits différents pour le même mot « Projets ».

---

## 11. Fausse manœuvre sur « Mettre à jour » (projet TEST MIHA seulement)

**But** : vérifier qu'une fausse manœuvre ne s'enregistre pas, et que le projet de test ne pollue pas mes chiffres de réunion.
**Seulement sur le projet « TEST MIHA – essai de nuit, à supprimer ».**

**Étapes**
1. Avant d'ouvrir quoi que ce soit : noter le nombre de projets en cours au pilotage (119 attendu sans le projet de test) et à
   l'atlas. Le projet de test est-il compté ? Dans quel hôpital apparaît-il ?
2. Taper `TEST` dans « Aller à ». Ouvrir le projet de test.
3. Si « Mettre à jour » est visible (compte de l'arbitre) : le cliquer « par erreur ».
4. Taper `1000` dans Budget TVAC, sans choisir de nature ni de motif.
5. Quitter sans enregistrer, successivement par : « Revenir » ou retour de l'écran, puis (en recommençant les étapes 3 et 4) par le
   fil d'Ariane, puis par le rail.
6. Rouvrir le projet de test : onglet « Journal » (0 attendu), montant de Budget TVAC inchangé.

**Ce que j'attends**
- En quittant avec une saisie non enregistrée : une question claire (« Abandonner la saisie ? »), et rien d'écrit.
- Aucune ligne de journal créée.
- Le projet de test est soit invisible dans les totaux, soit clairement marqué (nom, hôpital) pour que je ne le cite pas.

**Ça me dérange si**
- la saisie est perdue ou gardée en silence (je ne sais pas si j'ai modifié quelque chose) ;
- le bouton « Enregistrer » est le plus visible et le plus proche de mon clic ;
- le projet de test fait passer 119 à 120 sans que rien ne le signale.

---

## 12. Relire juste avant la réunion

**But** : 8 h 30, réunion à 9 h. Je veux être sûr que les chiffres sont ceux du jour, sans perdre ce que j'ai préparé.

**Étapes**
1. Pilotage, filtre Kennedy, projet 000208 ouvert, onglet « Dates et suivi ».
2. Cliquer « Relire » (sous la barre des vues). Pendant « Lecture en cours… », cliquer de nouveau « Relire ».
3. Après la lecture : « Liste lue le … » a-t-il changé ? Kennedy et 000208 sont-ils toujours ouverts, sur le même onglet ?
4. Comparer les chiffres avant et après (25 projets, 16,92 M€, 68,8 %).
5. Aller à « Planning » : la même heure « Liste lue le » y est-elle affichée ?

**Ce que j'attends**
- L'heure de lecture change et se voit ; un second clic pendant la lecture ne lance rien de plus.
- Le filtre, le projet ouvert et l'onglet restent en place.
- Les chiffres ne bougent que s'ils ont changé dans la liste, et rien ne clignote en « 0 » pendant la lecture.
- La même heure sur les quatre vues.

**Ça me dérange si**
- « Relire » me renvoie sur Total HELORA ;
- pendant la lecture, des « 0 » ou des cases vides s'affichent (j'aurais pu les recopier) ;
- je ne sais toujours pas laquelle des deux dates (lecture de la liste, ou suivi budgétaire) mettre en bas de ma note.

---

## Résumé (5 lignes)

1. Mon usage est court et pressé : retrouver un projet (n°, FM, bout de nom), vérifier une date, recopier des chiffres, sortir le
   classeur, retrouver un justificatif.
2. Les points qui me font peur : « Aller à » qui ne connaît pas les projets ou ouvre le premier résultat en silence (FM partagé,
   « scanner », accents), et l'impossibilité de copier un n° ou un montant.
3. Je teste les filtres oubliés d'un écran à l'autre, les retours arrière (onglet, défilement), le double clic, les Paramètres
   ouverts par erreur, et une saisie abandonnée sur TEST MIHA seulement.
4. Je vérifie que les nombres à citer sont uniques et expliqués (B 10 et Écarts 12, « plus ancien pour 1 », D sans liste, date à
   mettre en bas de la note) et lisibles au clavier et en thème clair projeté.
5. Export « bientôt » et dépôt « pas encore disponible » : je veux savoir quoi faire à la place, un lien vers le dossier des
   justificatifs, et un export possible pour un seul hôpital.
