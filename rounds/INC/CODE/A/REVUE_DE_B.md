# Revue de la table B par la table A (INC-1, 13/12/2026, vers 00 h 55)

Lu : B/inc_b.py, B/sortie/*.yaml, B/PATCH.md, B/COMPTE_RENDU.md, contre SPEC_INC1 (§3, §5), T23/CONSIGNE (leçons 1 à 14) et A/sortie.
Essai croisé sur copie (/tmp/inc_ab : PATCH de A + PATCH de B §1 et §3, vraie sortie de A, sans bouchon) : chaîne OK, barrière OK, 0 bloquant,
328 constats (A seul 319 ; +11 P05b des lectures HEL-ISE de B), verif_studio OK. Points : Accueil 212, Étage 287, Tournée 73, IncCoupe 253,
Pole 233, Site 260. Le contrôleur ne voit pas un champ absent d'une collection : les constats ci-dessous viennent de la lecture.

## Constats
- [bloquant] Étage · `colIncExt.Lien` lu dans 6 formules de ine_lblSP, colonne que A ne fournit pas : erreur de nom dans Studio ·
  inc_b.py:582, B/PATCH.md:30-32 · accepté côté A (changement 1) ; rien à changer chez B.
- [bloquant] Accueil · bande Locaux calculée sur colBU de Scr_Garde ('Locaux RF', 'Totaux calculés le', 'Produits dangereux Oui', 'RX Oui') :
  Studio ne charge pas ces colonnes dans colBU (la tuile affichait « 01/01/1970 ») ; IsBlank(le) ne joue pas et l'écran écrirait « Totaux de la
  nuit du 01/01/1970 : aucun local RF encodé … » : une panne lue comme un fait · inc_b.py:281-287, rounds/T24/CONSIGNE_TR.md:55-56 ·
  lire colIncBU (lu dans IncCharger) et gIncBuEtat, « Totaux de la nuit non lus » sinon ; A ajoute les colonnes (changement 2).
- [majeur] Accueil, Étage, Tournée · `Text(x, "mm")` seul rend le MOIS (« mm » n'est la minute qu'après « hh » ou avant « ss ») : « lus le
  12/12/2026 à 13 h 12 » pour 13 h 10 · inc_b.py:201 (LECT), :86 (dt), :451 (locLuLoc) · `Substitute(Text(x, "hh:mm"), ":", " h ")` ou
  IncHeure(x) de A. L'identifiant de la feuille (l.774, « yyyymmdd-hhmm ») est juste.
- [majeur] Tournée · 16 textes de 11 px dans le fond de la feuille (« Une seule case », mots des cases et des défauts, en-tête, pied), sous le
  minimum de 12 px (N.3, SPEC §5) · inc_b.py:630-677 (fond_svg), Scr_IncTournee.yaml font-size='11' x16 · 12 px (vérifier « Cartouche illisible »).
- [majeur] Étage · le local demandé par la recherche de Scr_IncCoupe est perdu : A pose gInc.Local, PREP_E le remplace par gIncLocVoulu (vide)
  quand l'étage change · inc_b.py:385-387 · corrigé côté A (changement 3).
- [mineur] Étage, Tournée · images posées après l'étiquette cliquable (glyphe des filtres, imprimante) : un clic sur l'icône ne fait rien (leçon 3)
  · inc_b.py:419, :849 · image avant l'étiquette, étiquette transparente, ou rectangle cliquable en dernier.
- [mineur] Accueil · relecture après 15 min, A après 10 (LocRelireMinutes) ; CHARGER ne relit jamais une lecture ancienne · inc_b.py:311, :198 ·
  appeler IncOuvrir() de A.
- [mineur] Étage, Tournée · « à vérifier » = Nature <> "V" chez B (sans statut compris), Dis + Expi + Aut chez A : coupe et feuilles divergeraient
  dès une fiche sans statut (0 aujourd'hui) · inc_b.py:444, :729 · A s'aligne sur B (changement 4).
- [mineur] Étage · fil d'Ariane du site = NomCourt (« Jolimont ») ; P5_Etage et la coupe de A disent « CHJ » · inc_b.py:197 · FIL_SITE = gNav.Site.
- [mineur] Accueil, Étage · « Aller à » un site garde gInc.Bloc et gInc.Etage de l'ancien site : la coupe choisirait un étage de même code
  ailleurs · inc_b.py:135 · `Set(gInc, Patch(gInc, {Bloc: "", Etage: ""}))` avant Navigate(Scr_IncCoupe), comme la tuile de Scr_Site.
- [mineur] Tous · rail : un autre métier mène au choix du pôle sur les écrans de B (env_tdb.rail), au Scr_Coupe du même site sur Scr_IncCoupe
  (mode « coupe », H.2) · inc_b.py:170-182 · une seule règle : « coupe » sur l'étage, choix du pôle sur l'accueil.
- [mineur] Tous · PATCH §3 de B change aussi Scr_Coupe des Locaux : le dialogue « Rester sur … » (H.2) n'est plus proposé pour l'incendie ·
  inc_b.py:871-889, appli assemblée Scr_Coupe x2 · à arbitrer ; compatible avec la retouche du rail de Scr_Pole et Scr_Site par A.
- [mineur] Étage, Tournée · Patch(a, {I: …}) et Patch(…, {Por, Page, Num, Suite}) ajoutent des champs (fusion d'enregistrements documentée,
  non essayée) ; HEL-ISE filtré par StartsWith dans un ForAll (12 requêtes au bloc A), délégation non vérifiée · inc_b.py:753, :322 · essai au
  collage ; repli : AddColumns(it0, I, …).
- [mineur] Étage · résumés et pastilles en <text> dans des SVG (hors règle C.4 ; le libellé de ine_btnLoc et ine_btnExt redit tout) · inc_b.py:327-340, :395-404.
- Sans écart : contrat (gInc modifié par Patch seulement ; Local et Fiche vides ou 0 = aucun), colonnes HEL-ISE conformes à colonnes_sources,
  colIncExt.Site et Bu, préfixes et noms (colIncLoc de B ; celle de A s'appelle colIncSiteLoc), mots interdits absents, chiffres égaux aux miens
  (296, 22 dont 1, 150, 124, 15, 35, 68 ; pages 5, 2, 8), navigation A -> B (accueil, étage, tournée) et B -> A (pôle, site, coupe), budget < 300.

## Changements à faire côté A (non faits)
1. inc_a.py EXT : `Lien: s.'Lien vers l’élément'` dans colIncExt (texte de B/PATCH.md:32 ; colonne vue sur PRISME seulement).
2. inc_a.py IncCharger, colIncBU : `RF: b.'Locaux RF', PdO: b.'Produits dangereux Oui', PdR: b.'Produits dangereux renseigné', RxO: b.'RX Oui',
   RxR: b.'RX renseigné'`, pour la bande Locaux de B.
3. inc_a.py entete() : la recherche de Scr_IncCoupe pose gIncLocVoulu (variable de B) au lieu de gInc.Local avant Navigate(Scr_IncEtage).
4. inc_a.py CASE : `Verif: nd + nx + na + ns` (fiche sans statut à vérifier, comme la feuille de B).
5. Rail de Scr_IncCoupe : « Sécurité incendie » (métier actuel) -> Scr_IncAccueil, comme B ; mode « coupe » gardé pour les autres métiers.
6. Si le PATCH §3 de B est retenu : retirer _rail_lit (Scr_Pole, Scr_Site), devenu inutile.
