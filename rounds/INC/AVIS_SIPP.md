# Sécurité incendie — l'angle du responsable SIPP (12/12/2026)

Point de départ du module Sécurité incendie de MIHA, comme l'avis du conseiller en environnement l'a été pour l'Environnement
(`rounds/ENV/AVIS_CONSEILLER.md`). Données : `rounds/INC/DONNEES.md` (relevé du 12/12). Rien n'est encore décidé ni codé.

## 1. Ce que le responsable SIPP doit pouvoir montrer
Cadre vérifié (sources en fin de fichier) :
- Code du bien-être au travail, livre III, titre 3 : analyse des risques d'incendie (art. III.3-3), mesures de prévention
  (III.3-4), document soumis pour avis au Comité (III.3-5), service de lutte contre l'incendie (III.3-7 et III.3-8). Selon le
  commentaire du SPF Emploi : dossier de prévention incendie tenu à jour, dossier d'intervention avec plan d'évacuation et plan
  de localisation des équipements, exercice d'évacuation au moins une fois par an, contrôle et entretien des équipements selon
  le livre IX, titre 1er, par une personne compétente, consultation de la zone de secours.
- Hôpitaux wallons : normes « incendie et panique » de l'arrêté royal propre aux hôpitaux (dérogation : AViQ) en plus des normes
  de base de l'AR du 7 juillet 1994 (dérogation : SPF Intérieur) ; plan d'urgence hospitalier approuvé, avec un plan quinquennal
  d'exercices comprenant au moins un exercice par an.
- Maisons de repos (pôle Seniors) : normes incendie wallonnes propres, qui complètent les normes fédérales. Texte non relu ici :
  à confirmer avant d'en tirer une règle.
- Aucune fréquence de contrôle des extincteurs n'est reprise dans MIHA tant qu'Anand ou le SIPP ne l'a pas fixée (le commentaire
  du SPF ne donne pas de fréquence).

Les sept questions que le SIPP se pose, site par site :
1. Mes moyens de première intervention sont-ils en place et utilisables ? (extincteurs, dévidoirs)
2. Où sont les locaux à risque et le compartimentage ? (produits dangereux, degré de protection)
3. Combien de personnes faut-il évacuer, et où ? (lits, fauteuils, personnes par étage)
4. Les plans d'évacuation existent-ils, et sont-ils à jour ?
5. Qui est responsable sur chaque site ? (prévention, sécurité, signalisation)
6. Quels contrôles sont faits, et quelles remarques restent ouvertes ? (détection, éclairage de sécurité, portes RF, zone de secours)
7. Quand a eu lieu le dernier exercice d'évacuation ?

## 2. Ce que les données permettent aujourd'hui
| Question | Donnée réelle | Utilisable ? |
|---|---|---|
| 1 Extincteurs | 296 fiches, CHJ seul, 11 blocs (F, G, H, M, N, P, S, T, V, ZL sans fiche), relevé de juin 2026, sans aucune date | Oui, pour CHJ, en « état au relevé » |
| 1 Dévidoirs | HEL-Hydrants : 2 fiches d'essai | Non |
| 2 Risques | Degré de protection : 69 locaux (CHJ) ; produits dangereux : 3 réponses | Très partiel, sens à confirmer |
| 3 Évacuation | Lits et fauteuils : KEN complet (169 lits), ailleurs rien ; personnes : 2 fiches | KEN seulement |
| 4 Plans | Dossiers « Evacuation » pour 5 sites ; aucun type PRISME ; « Statut Evac » au sens inconnu | Lien vers dossier seulement |
| 5 Responsables | 39 sites actifs sur 103 renseignés | Oui, avec « non renseigné » |
| 6 Contrôles | Rien (détection, éclairage, portes RF, rapports) | Non |
| 7 Exercices | Rien | Non |

Conclusion du SIPP : aujourd'hui, MIHA peut porter **l'état des extincteurs de Jolimont**, **la charge d'évacuation de Kennedy**
et **les responsables par site**. Tout le reste s'affiche comme « non renseigné », pour montrer le chantier, pas pour l'habiller.

## 3. Ce que le SIPP attend de l'écran (proposition, à arbitrer)
Dans la navigation déjà validée (pôle, site, coupe, étage, objet) :
- **Coupe du site, vue incendie** : par étage, extincteurs relevés, Nok, disparus, expirés ; case grise « non relevé » pour les
  blocs sans fiche ; lits et fauteuils quand ils existent ; lien vers le dossier « Evacuation » du site s'il existe.
- **Étage** : liste « à traiter » en tête (disparus, puis Nok avec leur motif), puis les autres ; local de chaque extincteur ;
  charge d'évacuation de l'étage.
- **Fiche extincteur** : identité, photo et photo Benor, type, sous-catégorie, statut et motif, commentaire, date de dernière
  modification de la fiche.
- **Carte d'identité du site** : responsables (prévention, sécurité, signalisation), « Statut Evac » une fois son sens connu.
- **Liste de tournée** imprimable et exportable (CSV ou Excel), par site ou par bloc, comme pour l'Environnement.
- **Tableau de bord groupe** : plus tard (H.3), et seulement avec la couverture en tête (« 1 site relevé sur 103 »).

## 4. Pièges que le SIPP refuserait de voir
- **Nok n'est pas expiré** : 150 Nok = 121 expirés + 29 pour un autre motif (Benor ou cartouche illisible, percuté, coup, un sans
  motif visible). Afficher le motif, pas seulement « Nok ».
- **Pas d'échéance inventée** : aucune date réelle ; jamais « dans n jours » ni « bientôt échu » (la V2 l'affichait).
- **Fraîcheur** : « état au relevé de juin 2026 », jamais « état actuel » ; date de dernière modification visible.
- **Non relevé n'est pas conforme** : bloc ou site sans fiche en gris « non relevé », jamais vert, jamais « 0 extincteur ».
- **Disparu = moyen manquant** : en tête de liste, avant les Nok.
- **Degré de protection** : pas de lecture « conforme / non conforme » tant que son sens n'est pas fixé.
- **Données d'essai** (HEL-Hydrants, influences externes, fiche EXTIN03 de A/N08) : jamais montrées comme réelles.
- **Aucun verdict de conformité** : MIHA montre ce qui est encodé ; la conformité reste au SIPP, à la zone de secours et aux
  organismes de contrôle. Tout seuil interne (nombre d'extincteurs par surface, délai de remplacement) est fixé par le SIPP et
  marqué comme règle interne.
- **RGPD** : responsables de site affichés (fonction de contact) ; aucun nom de membre d'équipe d'intervention sans accord.

## 5. Ce qui manque au SIPP (à décider, pas à inventer)
- Vraies dates de contrôle et de péremption (colonnes texte vides ; passer en date = modification de liste, accord d'Anand).
- Liste réelle des dévidoirs et hydrants.
- Détection et centraux, éclairage de sécurité, portes RF, clapets, exutoires.
- Exercices d'évacuation par site (date, constats).
- Rapports de prévention de la zone de secours et remarques ouvertes.
- Types PRISME « Plan d'évacuation » et « Rapport de prévention ».

## Sources
- Code du bien-être au travail, livre III, titre 3 (SPF Emploi, texte PDF) et commentaire :
  https://emploi.belgique.be/fr/themes/bien-etre-au-travail/lieux-de-travail/prevention-incendie-sur-le-lieu-de-travail/commentaire
- Dérogations incendie des hôpitaux wallons (AViQ, SPF Intérieur) :
  https://wallonie.be/fr/demarches/demander-une-derogation-aux-normes-de-protection-contre-lincendie-et-la-panique
- Plan d'urgence hospitalier en Wallonie : https://wallonie.be/fr/demarches/demander-lapprobation-dun-plan-durgence-hospitalier
- Décret wallon sur les maisons de repos (normes incendie qui complètent le fédéral) : https://wallex.wallonie.be/contents/acts/11/11246/3.html
