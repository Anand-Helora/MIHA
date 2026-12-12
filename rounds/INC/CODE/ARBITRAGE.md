# INC-1 — Arbitrage de la revue croisée (13/12/2026, vers 01 h)

Revues : `A/REVUE_DE_B.md`, `B/REVUE_DE_A.md`. Les deux essais croisés (A + B réels, PATCH des deux tables, copie /tmp) passent :
chaîne, barrière, verif_studio, 7 essais existants ; budgets 212 à 287 points. Les constats viennent de la lecture.
Fait dans Studio (01 h 05, coordinateur) : source `Helora - Extincteurs` ajoutée à l'appli (connexion SharePoint d'Anand, site
masterplan) ; seule cette liste ajoutée (vérifié) ; non enregistré à ce stade.

## Décisions (chaque table corrige dans SON dossier)
1. **Lien vers la fiche (bloquant, A)** : pas de colonne « Lien vers l'élément » (vue sur PRISME seulement). Lien construit :
   `"https://helorabe.sharepoint.com/sites/masterplan/Lists/Helora%20%20Extincteurs/DispForm.aspx?ID=" & s.ID`
   (adresse relevée par l'API REST : `/sites/masterplan/Lists/Helora  Extincteurs`, deux espaces ; fiche d'essai ID 560).
   Colonne `Lien` (Text) de colIncExt. B retire son PATCH §2.
2. **Bande Locaux de l'accueil (bloquant, A + B)** : A ajoute à colIncBU, lue dans IncCharger, `RF`, `PdO`, `PdR`, `RxO`, `RxR`
   (colonnes « Locaux RF », « Produits dangereux Oui », « Produits dangereux renseigné », « RX Oui », « RX renseigné » de
   Business Units, demandées par la fonction) et la date des totaux ; B lit colIncBU et gIncBuEtat, jamais colBU ; sans lecture :
   « Totaux de la nuit non lus », jamais 0 ni 1970.
3. **Heure (majeur, B)** : jamais `Text(x, "mm")` seul ; `IncHeure(x)` de A partout.
4. **Feuille (majeur, B)** : aucun texte sous 12 px (N.3) ; « Cartouche illisible » sur deux lignes si besoin.
5. **Local demandé (majeur)** : le contrat gagne : `gInc.Local` posé par l'appelant, 0 = aucun. B retire gIncVu et gIncLocVoulu ;
   A ne change rien. Vider avec 0 (comme IncVide) ; tester `gInc.Fiche > 0`.
6. **« Aller à » de Scr_Pole et Scr_Site en métier incendie (majeur, A)** : cibles du module (Scr_IncCoupe, Scr_IncEtage avec
   gInc.Bloc, Etage, Local), à partir de `inc_b.ALLER_INC` ; avant tout Navigate vers un autre site : `Bloc: "", Etage: "", Local: 0`.
7. **Rail (majeur)** : PATCH §3 de B retenu (« Sécurité incendie » mène à Scr_IncAccueil depuis tout écran). Le dialogue « Rester sur
   CHJ/A/N00 » (H.2) ne s'applique pas à l'incendie : le module a son accueil. A retire `_rail_lit` ; dans le rail de Scr_IncCoupe,
   « Sécurité incendie » mène à l'accueil, les autres métiers gardent le mode « coupe » ; B fait de même sur ses écrans.
8. **Lecture** : `IncOuvrir()` de A partout (relecture après LocRelireMinutes = 10) ; B retire sa règle de 15 min.
9. **« À vérifier »** : une seule règle, toute fiche dont la nature n'est pas V (fiches sans statut comprises) ; A : `Verif` compte ns.
10. **Fil d'Ariane** : le site par son code (`gNav.Site`, « CHJ ») partout (B).
11. **Clic sur une icône posée sur une étiquette cliquable (B)** : image avant l'étiquette, étiquette transparente (leçon 3).
12. **Mémoire (A)** : `Clear(colIncSrc);; Clear(colIncBUSrc)` après les résumés. `DelayOutput: =true` sur icp_txtAller.
13. **Niveaux N0xb** : aucune fiche aujourd'hui. A passe à l'étage le niveau exact quand la case n'en a qu'un ; sinon le niveau de base.
    Limite connue, notée.
14. **À mesurer au collage, sans rien changer maintenant** : 113 contrôles de premier niveau sur Scr_IncCoupe (alerte « trop de
    contrôles » attendue), image IncBoite par case (276), Patch d'enregistrement qui ajoute des champs (repli prévu : AddColumns),
    StartsWith sur HEL-ISE dans un ForAll (délégation), SVG à texte.
15. **Écarts voulus à la maquette, acceptés** : 52 façades nues (N01b, N02b réunis), phrase du panneau « 19 fiches, dans 7 locaux.
    Locaux existants à l'étage : 33. », pas de « Sources et définitions » ni de « Carte d'identité », répartition des pages de la
    feuille après la page 1 (titres d'étage de 34 px), photos « à voir dans SharePoint ».

## Ensuite
Chaque table corrige, relance ses essais et l'essai croisé (A + B à jour), met à jour PATCH.md et COMPTE_RENDU.md. Puis : relecture
indépendante, intégration dans la chaîne (`t25_assemble.py`), collage dans Studio, essais en aperçu, enregistrement. Pas de publication.
