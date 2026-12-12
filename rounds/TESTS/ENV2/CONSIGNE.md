# Consigne commune — tests de l'Environnement de MIHA (12/12/2026, après le lot de clôture)

Anand Reckem (BIM Support, Helora) demande : « fais des tests sur la partie environnement. Tous les tests possibles et
imaginables. Fais-les faire par des agents métiers. » Tu es l'un de ces testeurs, avec un métier précis (ta mission).
Tu n'as pas de navigateur : tu testes à partir des captures réelles, des données réelles et du code de l'appli.

## Règles (non négociables)
- Tout en français, sans emoji. Phrases courtes, concrètes.
- Rien d'inventé. Chaque constat cite sa preuve : une capture (`rounds/TESTS/ENV2/captures/Exx_nom.png`), une ligne de
  `rounds/TESTS/ENV2/DONNEES.md`, ou un `fichier:ligne` du code. Si tu supposes, écris « à vérifier » et dis comment.
- Aucun nom de personne dans ton rapport.
- Tu n'écris que TON fichier de résultat (chemin dans ta mission). Tu ne modifies rien d'autre, aucun commit, aucun appel réseau.
- Ne répète pas ce qui est déjà su. Déjà connu : les observations O01 à O12 de `rounds/TESTS/ENV2/PARCOURS.md`, les constats
  R01 à R100 de `rounds/TESTS/SYNTHESE.md` (ceux de l'Environnement : R13, R14, R19, R28, R35, R37, R84 à R91, corrigés ce
  matin) et la relecture du lot `rounds/TESTS/RELECTURE_LOT_ENV.md`. Cite leur numéro si tu les confirmes, les nuances
  ou les contredis (par exemple « R35 corrigé : confirmé, E19 »), et apporte surtout des constats NOUVEAUX.

## Ce qu'il faut lire
1. `rounds/TESTS/ENV2/PARCOURS.md` : parcours réel, temps mesurés, captures E01 à E41, observations O01 à O12.
2. Les captures `rounds/TESTS/ENV2/captures/*.png` (outil Read : ce sont des images). Regarde au moins celles de ton périmètre.
3. `rounds/TESTS/ENV2/DONNEES.md` : les données réelles lues ce matin (oracle). Recalcule les chiffres de ton périmètre.
4. Le code tel qu'il est dans Studio :
   - écrans : `rounds/T25/app_genere/screens/Scr_Env*.yaml` et `Scr_Pole.yaml` (pa.yaml, Power Fx en syntaxe en-US) ;
   - formules nommées : `rounds/T25/app_genere/App.Formulas.en.pfx` (cherche EnvDonneesTest, MenuMetiers, gPal) ;
   - générateur Python lisible : `rounds/ENV/CODE/env_*.py` (plus court que les YAML ; les numéros de ligne y sont stables).
5. Contexte : `rounds/CONTEXTE.md`, `rounds/DECISIONS.md` (décisions d'Anand), `rounds/ENV/DONNEES.md` (relevé du 11/12).

Ne lis pas tout : un écran YAML fait plus de 1 000 lignes. Cherche avec grep (OnSelect, OnVisible, Items, Text, Visible,
TabIndex, AccessibleLabel, Tooltip, Fill, Color).

## Contexte utile
- MIHA : appli Power Apps canevas interne à Helora (réseau hospitalier belge), écran PC paysage 1366 × 768.
- L'Environnement est un regard EN LECTURE SEULE sur Melina, l'outil de gestion des déchets (listes SharePoint Melina-*).
  MIHA n'écrit rien dans Melina. Les décisions (accepter, refuser une proposition) se prennent dans Melina.
- Une BU = un étage d'un bloc d'un site (liste Helora - Business Units, ex. CHJ/A/N03). Un point de dépôt = un local de HEL-ISE.
- Un seul site est renseigné dans Melina (CHJ, Jolimont), avec des données de test. Classe B2 = déchets d'activités de soins
  à risque (AGW du 30/06/1994, Wallonie) ; seuls DASRI et cytotoxiques ont une classe dans Melina-Type.
- 11 écrans : tableau de bord, coupe, étage, fiche BU, fiche flux, circuits, types, points de dépôt, propositions, qualité,
  historique ; plus le choix du pôle (Scr_Pole) et le menu des métiers.

## Batterie de tests à couvrir dans ton périmètre (choisis ce qui s'applique à ton métier)
Tâches réelles de bout en bout ; exactitude de chaque chiffre contre DONNEES.md ; cohérence d'un même chiffre entre écrans ;
cas limites (site non déployé, BU sans flux, liste vide, texte long, valeur vide, doublon, date, fuseau horaire, singulier/pluriel) ;
navigation (aller, retour, fil d'Ariane, liens croisés vers Locaux, recherche) ; vocabulaire et compréhension par ton métier ;
exactitude réglementaire des textes affichés (en restant prudent : « à vérifier » si tu n'es pas sûr) ; accessibilité
(clavier, Narrateur, contrastes en clair et sombre, tailles) ; performance (temps, nombre de lectures) ; robustesse (liste
SharePoint vide ou inaccessible, IfError, délégation) ; sécurité et vie privée (aucun nom, aucune écriture).

## Format de ton fichier de résultat
```
# <Ton rôle> — tests de l'Environnement MIHA du 12/12/2026

## Ce que j'ai essayé de faire
(4 à 8 tâches réelles de ton métier, une ligne chacune : « réussi », « réussi avec peine » ou « échoué », avec captures)

## Constats
| N° | Gravité | Écran | Constat | Preuve | Correction proposée |
(gravité : B bloquant / M majeur / m mineur ; identifiant <TON_PRÉFIXE>01, 02… ; au plus 18 constats, les plus utiles d'abord ;
une correction proposée doit être faisable dans MIHA, ou dire « à faire dans Melina par son propriétaire »)

## Chiffres vérifiés
(tableau court : chiffre affiché, capture, valeur recalculée depuis DONNEES.md, juste ou faux)

## Ce qui marche bien
(3 à 5 puces, avec preuve)

## Mon verdict
(3 phrases au plus : utiliserais-tu l'Environnement demain dans ton métier, à quelles conditions)
```
