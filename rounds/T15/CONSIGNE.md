# T15 — Table ronde « historique sur l'écran Étage » (9 décembre 2026, dernier chantier du jour)

Appli Power Apps MIHA, dossier `/home/claude/norah`. Tout en français, sans emoji, sans chiffre inventé (sauf l'historique
fictif demandé, voir plus bas).

## Demande d'Anand (14 h 20 – 14 h 23), citée
« quand on clique sur local. (pas en mode service). en bas a droite on a la meme vignette que les services. je préfèrerais voir
l'historique du local. invente un historique pour le CHJ/A/N00/001 et une mise en forme de cet zone. »
« quand on est sur la coupe et qu'on clique sur service » ; « mettre l'historique dans les listes prévues du sharepoint. comme si
c'était vrai. on effacera apres test » ; capture : la zone visée est « Services de l'étage » de Scr_Etage (colonne de droite, sous
le plan : contrôles `eta_rectServSepH`, `eta_lblServT`, `eta_lblServEff`, `eta_lblServS`, `eta_galServices`, zone x 1000–1340,
y 372–744 ; écran 1366 × 768).

## Lecture retenue par l'architecte (à respecter)
- Sur Scr_Coupe, la galerie `cou_galAcces` propose deux tuiles qui ouvrent toutes deux Scr_Etage : « Locaux » et « Services ».
- Arrivé par **Locaux** : la zone affiche l'**historique des locaux de l'étage** (dernières modifications d'abord, chaque ligne
  nomme son local ; un clic sur une ligne ouvre la fiche de ce local comme le fait la liste). S'il n'y a aucun historique : un
  message sobre (« Aucun changement enregistré pour cet étage »).
- Arrivé par **Services** : la zone affiche les services **comme aujourd'hui** (aucun changement).
- Les autres chemins vers Scr_Etage (retour depuis la fiche, fil d'Ariane, recherche « Aller à ») gardent le dernier choix ;
  par défaut : Locaux.
- Rien d'autre ne change à l'écran (liste centrale, plan, sélection, Changer l'utilisation).

## Sources de l'historique (listes existantes, aucune nouvelle liste)
- « MIHA - Journal des locaux » : Title (code local CHJ/A/N00/001), LocalID, Site, Champ, Avant, Apres, Motif, Origine
  (« Modification », « Changement d'utilisation »), Lot, Demande, Créé, Créé par.
- « Heloise - Room Change Request Details » : Id, ID_Request, Room_Number, Room_Name, Service_Name, Room_Projete,
  'Service_Projeté', Site ; et « Heloise - Room Change Request » (Item_ID, Date…) pour la demande.
- Format déjà utilisé par la fiche du local (Scr_Local, `colHist`, voir `rounds/T13/A/a_t13.py` lignes ~208-216) : Tri, Quand,
  Qui, Quoi, Pourquoi. Réutilisez-le.
- Lecture délégable : `Filter('MIHA - Journal des locaux', StartsWith(Title, gCleEtage))` (gCleEtage = « CHJ/A/N00/ ») ; pour
  Heloise, `StartsWith(Room_Number, gCleEtage)`. Mettez en cache par étage comme T14 (clé + 10 min), lecture en parallèle avec
  la lecture d'étage si possible, invalidée par les écritures (Relire, Utilisation) comme les autres caches T14.

## Performance (T14 vient d'être fait : ne rien ralentir)
Lire `rounds/T14/ARBITRAGE.md` et `rounds/T14/MESURES.md`. Pas de LookUp/Filter par ligne de galerie sur une grosse collection ;
préparer `colHistEtage` une fois.

## Code
Générateur : `python3 tools/miha_t14.py` (écrit v6/, applique `rounds/T14/F/optim.py`). Pour T15, livrez un module
`rounds/T15/<lettre>/t15_<lettre>.py` exposant `ecran(nom, yaml) -> yaml` (post-traitement exact, `assert`), appliqué après
optim.py ; plus un `essai_<lettre>.py` qui régénère, applique, vérifie YAML valide (`yaml.safe_load`), fxcheck, que la
branche d'erreur d'un IfError rend le même type que la branche normale (erreur réelle rencontrée en T14), et pas de
`UpdateContext` ni double affectation dans un `Concurrent`. Une formule sur une seule ligne YAML ne doit pas contenir « : »
(miha_t14 la passe en bloc, mais vérifiez). Syntaxe en-US dans le générateur.

## L'historique fictif de CHJ/A/N00/001 (« comme si c'était vrai »)
À écrire plus tard par l'architecte dans les listes SharePoint, puis effacé après test. Valeurs **actuelles** du local (la
chaîne Avant → Après de chaque champ doit aboutir à ces valeurs) : Nom « test », Service « test », Type de local « Couloir »,
Type de sol « Bois », Personnes 3, Lits 0, Fauteuils 0, Surface 87,1 m², Périmètre 37,6 m, Hauteur sous plafond 2,7 m,
Protection incendie « 30 min », électrique « G0 », Amiante Oui, Produits dangereux Oui, RX Oui, Contrôle d'accès Non,
Intrusion Non, Climatisé Non, Extraction Oui, Groupe d'extraction 07.1, Pulsion Oui, Groupe de pulsion 07.3, Projet 000001.
Influences : 17 familles, toutes à la valeur normale (ex. AA4, AD1…). Site CHJ (CHU Helora, hôpital de La Louvière, Jolimont).
Période : mars 2023 à novembre 2026, 10 à 14 lignes réalistes pour un hôpital (réaménagements, correction d'erreurs de relevé,
changement d'utilisation avec demande Heloise, mise à jour après travaux, contrôle incendie…). Motifs pris dans la liste de
l'appli (voir le générateur : liste des motifs de Scr_Relire). « Créé par » sera Anand (on ne peut pas usurper d'autres
personnes) : ne mettez pas de faux noms de personnes.

## Interdits
Ne modifier que `rounds/T15/<lettre>/`. Pas de navigateur, pas de Power Apps, pas de SharePoint.

## Mise en place Studio (09/12/2026, 15:15)
- Insertions Set(gHistCle; "") : Local, Influences, Relire, Utilisation (4 trouvées par recherche).
- Scr_Coupe et Scr_Etage collés depuis v7 (sha 16 : bc1d9de5580b86a3 et f3f82da19488d3d1). Studio a planté pendant le collage d'Étage ; après rechargement, l'Étage v7 était présent. Enregistré.
- Vérificateur : 48 avertissements de délégation, aucune erreur.
- Aperçu : N01b / N02b visibles et cliquables ; tuile Locaux -> historique (34 changements) ; clic sur une ligne -> fiche 001 ; tuile Services -> services. Lecture de l'étage A N00 : 7,5 s (session Studio froide).
- À reprendre : valeur « Avant » trop tronquée (« N… » pour « Non »).
