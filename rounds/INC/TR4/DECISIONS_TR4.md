# INC TR4 — Arbitrage des trois tables sur la proposition 4 (12/12/2026, 18 h 30)

Anand (18 h) : « tu peux y aller, tu as carte blanche ». Claude tranche donc les points ouverts Q1 à Q5 ; ce qui ne peut être tranché sans
lui (process du SIPP, unité de l'échelle) devient une question, sans bloquer la proposition 5.
Avis : `T1_A_terrain.md`, `T1_B_donnees.md`, `T1_C_ux.md`. Tous les chiffres de P4 ont été recalculés par B : exacts. Les défauts sont dans
les mots, les états de panne et ce que les boutons promettent.

## Ce que les trois tables disent ensemble
- Q5 est une régression : « aucune fiche d'extincteur » en gris sur 7 sites et 7 pôles, « état inconnu » relégué en note (décision 6 de TR3, écart 3 du contrôle P3).
- Q3 : seul mécanisme documenté sans écriture : ouvrir le dossier dans SharePoint, puis Télécharger, qui fait le zip
  (support.microsoft.com/en-US/onedrive/download-files-and-folders-from-onedrive-or-sharepoint). `Download()` prend une adresse, ne s'authentifie pas
  auprès de SharePoint (learn.microsoft.com/en-us/power-platform/power-fx/reference/function-download). Aucune adresse de zip groupé documentée.
- Q1 : la feuille de tournée est la bonne lecture ; elle n'est pas encore prête pour un scan (même glyphe imprimé et coché, page sans total, identifiant
  non unique, défauts seulement en remarque libre, « rien à vérifier » inventé).
- Q4 : hors MIHA ; aucune source sur le process : questions pour Anand.
- Un seul code de statut : l'étage et la fiche disent encore ⊘, ⌛, ⊗ et « Nok » (8 et 4 fois), un clic après la coupe à symboles.

## Décisions
1. **Un seul code ?, X, V dans tout le module (B, C).** Coupe, accueil, site, étage, fiche, feuille. Mots : ? « disparu », X « en défaut » (statut encodé
   Nok : expiré ou autre motif), V « Ok ». « Nok » ne reste que comme valeur encodée (« Statut encodé : Nok »).
2. **Un nombre, un mot (B, C).** « À vérifier » = disparus et en défaut : 172 sur la coupe, 15 à A/S-3, 35 au bloc A, les nombres des boutons de tournée.
   « À traiter » disparaît (il valait 150 ici, 172 là). Panneau : « X 13 en défaut, dont 13 expirés » (juste aussi sur les 23 étages qui ont un autre motif).
   Critère : chaque nombre égal à la somme de ses parties (172 = 22 + 150 ; 19 = 2 + 13 + 4).
3. **Aucun faux calme (A, B, C).** Sur chaque tuile de site et chaque ligne de pôle sans fiche : « État inconnu · aucune fiche lue », en Encre semi-gras,
   sans orange ni « ? » (réservés au disparu), avec les locaux existants comptés (CHN 1 436, CON 1 420, CHL 1 009, KEN 892, CHW 719, CHT 517 ; HDN aucun).
   En tête du choix du pôle : « Fiches d'extincteurs : 1 site sur 103 ». Sur la coupe : « fiches dans 11 blocs sur 23 ; 12 blocs : état inconnu ».
4. **Une panne n'est jamais lue comme un fait (B, critique).** « Aucune fiche » n'est écrit qu'après une lecture réussie ; sinon « non lu », sans orange,
   avec Réessayer, sur l'accueil, le choix du pôle et le choix du site (planche P5_PoleNonLu ajoutée).
5. **Écrans partagés (B).** Les écrans Pôle et Site restent ceux de l'appli : variable `gCouche` (texte) posée par la tuile de l'accueil, plutôt qu'un champ de
   TNav ; la ligne « aucun bloc encodé : pas de coupe » (Scr_Pole l.118) est gardée pour PO6, PO7 et HEL ; l'alerte « Code … commun à n sites » aussi.
   Budget estimé par B : Scr_Pole environ 210 points, Scr_Site environ 245, sous 300.
6. **Coupe (Q2) : symbole, et le nombre de disparus dans les cases ? seulement (C).** A et B voulaient aussi le nombre dans les X : écarté, Anand a demandé
   un symbole ; les X vont de 1 à 12 et « 12 » ne tient pas à côté d'un glyphe de 16 px ; l'infobulle et le panneau donnent le détail. Le ? n'est plus muet :
   EC/N00 (9 disparus) ne ressemble plus à A/N08 (1, l'essai).
7. **Étage choisi visible sur toute case (C).** Cadre Encre 2 px dans la case, et le bloc et le niveau choisis en Encre gras sur les axes ; la légende montre
   le cadre sur une case X. Le lien du panneau devient le filtre « Disparus », sous les trois nombres.
8. **Retour de tournée lisible sans écriture (A).** Filtre « Modifiées après le 10/06 · 3, dont 1 d'essai » sur la coupe (libellé corrigé au contrôle) : MIHA relit la date « modifiée le » des
   fiches ; c'est ainsi qu'une tournée reportée se verra.
9. **Feuille de tournée (Q1, A, B, C).**
   - Statut encodé en mots seuls ; V, X, ? n'apparaissent que comme cases à cocher, avec leur mot en tête de colonne.
   - Pour un X, le défaut se coche aussi (pas « à entourer » : une IA lit mieux une case) : Expiré, Percuté, Coup, Benor illisible, Cartouche illisible,
     les valeurs que le SIPP réencode (DONNEES l.12-13) ; la remarque libre pour le reste, sur toute la hauteur de la ligne.
   - « Rien à vérifier » retiré : « 3 fiches Ok à l'encodage, non imprimées (portée : à vérifier) » ; portée « bloc A, toutes · 68 » offerte au panneau.
   - Deux lignes « Trouvé sur place, absent de la liste » par page.
   - Identifiant unique avec site, bloc, portée, date et heure de lecture (« TOUR-CHJ-A-VERIF-20261212-1310 »), « page 1 sur N » en haut et en bas.
   - Par (majuscules), visa ; « Scan à remettre à : » laissé vide jusqu'à la réponse d'Anand ; règle « une seule case : une erreur se noircit
     entièrement, puis on coche la bonne » (BP).
   - En-tête : « fiches créées le 10/06/2026, date de la visite non encodée » remis (A).
   - Cases de 22 px (4,5 mm si 1 366 px tiennent 277 mm, calcul ; impression non vérifiée). « Lisible par une IA » n'est pas écrit tant
     qu'un essai d'impression et de scan n'est pas fait.
10. **Plans (Q3) : seulement ce qui est documenté (A, B, C).** « Ouvrir le dossier du bloc A » et « Ouvrir le dossier du site » (Launch), puis Télécharger
    dans SharePoint, qui fait le zip, MIHA n'écrit rien. Les liens « Télécharger l'étage » disparaissent : un étage n'est un dossier qu'au bloc S ; ailleurs,
    les PDF s'ouvrent un par un.
11. **Lecture du scan (Q4) : hors MIHA.** Possible et documenté : un modèle AI Builder (traitement de documents, cases lues en vrai ou faux, crédits payants)
    lancé par un flux (learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow) ; son résultat est écrit là où le flux l'écrit : une écriture
    hors MIHA, qui demande l'accord d'Anand (G.6). MIHA relit les fiches modifiées (décision 8).
12. **Accueil.** « 67 locaux RF, dont 2 fiches de test connues » (B) ; « à ajouter à HEL-Hydrants (proposé) » au lieu de « modification P3 proposée » (B, C) ;
    mots de la décision 1.
13. **Animations (C).** WCAG 2.2.2 (R) : un mouvement de plus de 5 s doit pouvoir s'arrêter ; C.5 veut une animation jouée une fois. Les icônes gardent le
    tracé et leur mouvement, mais la boucle s'arrête au bout de 5 s environ, sur le dessin complet. Retour à la boucle sans fin si Anand le préfère, avec un
    bouton pause.
14. **Icônes en 16, 20, 32 (C)** : mini-cases de 15 px passées à 16, glyphes de la feuille à 16 et 20, pictos du panneau Pôle à 48 (format PolesImg).

## Écarté ou reporté
- Fiche d'un extincteur imprimable seule (B) : Print() imprime tout l'écran ; il faudrait un écran d'impression et un Print() par appareil (35 au bloc A).
  Reporté, à faire seulement si Anand la demande.
- Nombre dans les cases X (A, B) : écarté (décision 6).
- PictosInc au-dessus de 3 ko pour 3 icônes sur 4 (B, C.5) : à alléger au portage.
- Écart de sources sur le nombre de blocs (CHN 9 dans n_commun, 10 dans DONNEES_REELLES l.100 ; CHL 8 et 10) : l'appli affichera ce que lit `BlocsDe` ;
  non vérifié.

## Questions pour Anand
1. Le scan : qui scanne, où dépose-t-il le scan, qui le lit (une personne, ou AI Builder, qui consomme des crédits payants), qui modifie les fiches et en
   quel délai, et la date « Faite le » va-t-elle dans « Date dernier contrôle » ?
2. Les défauts à cocher sur la feuille (Expiré, Percuté, Coup, Benor illisible, Cartouche illisible) sont-ils ceux que le SIPP réencode ?
3. Échelle de texte (C.3 : 24, 18, 15, 13, 11) : en Size de Power Apps ou en pixels de maquette ? L'appli compte Size × 4/3 px (App.Formulas l.235) ;
   lue en Size, le corps de 13 px des maquettes serait trop petit. Valable pour tous les modules, pas seulement l'incendie.
4. Les icônes animées : boucle de 5 s (choix de P5), ou boucle sans fin avec un bouton pause ?

## Contrôle distinct (CONTROLE_P5.md) : accepté avec corrections, appliquées le 12/12/2026 vers 18 h 50 ; publiée (version 1797097525-5b54)
Tous les chiffres recalculés sont exacts ; 10 décisions appliquées, 4 en partie (4, 5, 9, 14). Corrections :
- Panne lue comme un fait : le panneau de P5_PoleNonLu n'affirme plus rien des fiches ; planche P5_AccueilNonLu ajoutée (tuile Extincteurs « non lus », Réessayer).
- Infobulles de la coupe sans « 0 » : seules les parties non vides (« 4 fiches, toutes Ok »).
- Filtre « Modifiées après le 10/06 · 3, dont 1 d'essai » : « relevé de juin » était l'inférence remplacée par DONNEES_MAQUETTE l.76 ; 3 fiches modifiées après
  le jour de création (11/06, 20/10 : CHJ/A/08/09/EXTIN03 d'essai, 09/12).
- Feuille : « 3 fiches, toutes Ok à l'encodage, non imprimées (portée : à vérifier) » au lieu de « aucune à vérifier » ; cases de défaut en 22 px ; identifiant en 18 px ;
  colonne « introuvable » élargie. Les mots des cases (présent, défaut, introuvable) décrivent ce que le technicien constate, pas le statut encodé : gardés.
- Trois portées de feuille décrites (note du canevas) : bloc A à vérifier 35 lignes, 5 pages ; étage S-3 15 lignes, 2 pages ; bloc A, toutes 68 lignes, 8 pages.
- Glyphe ? en 16 px dans les cases et la légende. Tuile CHJ : la fiche d'essai est nommée dans le sous-titre de l'écran ; nom accessible des tuiles avec la ligne d'état ;
  tuiles sans fiche sans lien vers la coupe de CHJ ; « aucun chiffre d'extincteur » au lieu de « rien n'est compté ».
- Animations : tout le mouvement tient en 5 s (début de boucle, décalages et durée la plus longue comptés) ; note « 5 secondes au plus ».
- « Les dossiers Évacuation » (celui de CHW s'appelle « 06 - Evacuation ») ; décision 5 décrite dans la note du canevas (gCouche, alerte « Code … commun »).
- Non vérifié, comme au contrôle : rendu Studio, budget en points, impression et scan.
